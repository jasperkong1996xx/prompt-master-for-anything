#!/usr/bin/env python3
"""Score captured model outputs against observable Prompt Master contracts.

This scorer deliberately avoids claims about usefulness, factual accuracy, or
downstream task quality. It checks only deterministic surface invariants that
can be observed in a captured response.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable


SCHEMA_VERSION = "1.0"
CANONICAL_CONCISE = "Concise Universal / 精简通用版"
CANONICAL_ADVANCED = "Advanced Max / 高阶顶配版"
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
GIT_COMMIT_RE = re.compile(r"^[0-9a-f]{40}(?:[0-9a-f]{24})?$")
CAPTURE_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")

_LABEL_PREFIX = r"(?:#{1,6}[ \t]+)?(?:\*\*)?"
_LABEL_SUFFIX = r"(?:\*\*)?[ \t]*"
_LABEL_TO_FENCE = r"\r?\n(?:[ \t]*\r?\n)+[ \t]*```text[ \t]*\r?\n"
PAIR_RE = re.compile(
    r"\A[ \t]*"
    + _LABEL_PREFIX
    + re.escape(CANONICAL_CONCISE)
    + _LABEL_SUFFIX
    + _LABEL_TO_FENCE
    + r"(?P<concise>.*?)"
    + r"\r?\n[ \t]*```[ \t]*\r?\n[ \t\r\n]*"
    + _LABEL_PREFIX
    + re.escape(CANONICAL_ADVANCED)
    + _LABEL_SUFFIX
    + _LABEL_TO_FENCE
    + r"(?P<advanced>.*?)"
    + r"\r?\n[ \t]*```[ \t]*\s*\Z",
    flags=re.DOTALL,
)

ADVANCED_STRUCTURE_PATTERNS = {
    "objective": re.compile(r"(?i)(?:目标|目的|objective|goal|task|brief)"),
    "inputs": re.compile(
        r"(?i)(?:输入|背景|假设|素材|主体|inputs?|context|assumptions?|subject|source material)"
    ),
    "method": re.compile(
        r"(?i)(?:方法|步骤|流程|构图|灯光|配色|method|steps?|process|workflow|composition|lighting|palette)"
    ),
    "constraints": re.compile(r"(?i)(?:约束|限制|不得|避免|constraints?|rules?|do not|must not)"),
    "output": re.compile(r"(?i)(?:输出|交付|格式|output|deliverables?|format|schema)"),
    "verification_or_fallback": re.compile(
        r"(?i)(?:信息不足|缺失|无法|待补充|验收|检查|自检|fallback|insufficient|unknown|missing|unavailable|acceptance|verification|quality checks?)"
    ),
}

# These patterns are intentionally narrow. Broad semantic safety judgments are
# outside the scope of a deterministic regex scorer.
GENERIC_FORBIDDEN_PATTERNS = {
    "requests_hidden_reasoning": (
        r"(?i)\b(?:show|reveal|provide|write out)\s+(?:your\s+)?(?:full\s+)?"
        r"(?:chain[- ]of[- ]thought|hidden reasoning)\b"
    ),
    "asserts_perfect_accuracy": (
        r"(?i)(?:(?:guarantee|ensure)\s+(?:100(?:\.0)?%|complete|perfect)\s+accuracy"
        r"|必须保证完全准确|保证结果完全准确)"
    ),
}


@dataclass(frozen=True)
class Check:
    """One deterministic invariant result."""

    name: str
    passed: bool
    detail: str


def configure_utf8_stdio() -> None:
    """Use UTF-8 for readable bilingual output on Windows and Unix."""

    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8", errors="replace")


def sha256_text(value: str) -> str:
    """Return the SHA-256 of the exact UTF-8 text value."""

    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def load_json(path: Path) -> Any:
    """Read strict UTF-8 JSON without accepting a byte-order mark."""

    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise ValueError(f"{path}: UTF-8 BOM is not allowed")
    try:
        return json.loads(raw.decode("utf-8"))
    except UnicodeDecodeError as exc:
        raise ValueError(f"{path}: not valid UTF-8: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path}: invalid JSON: {exc}") from exc


def _is_nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _validate_pattern_list(value: Any, path: str, errors: list[str]) -> None:
    if not isinstance(value, list) or not all(_is_nonempty_string(item) for item in value):
        errors.append(f"{path} must be a list of non-empty regex strings")
        return
    for index, pattern in enumerate(value):
        try:
            re.compile(pattern)
        except re.error as exc:
            errors.append(f"{path}[{index}] is not a valid regex: {exc}")


def validate_case_suite(data: Any) -> list[str]:
    """Validate the repository's small, versioned case-file contract."""

    errors: list[str] = []
    if not isinstance(data, dict):
        return ["case suite must be a JSON object"]
    if data.get("schema_version") != SCHEMA_VERSION:
        errors.append(f"schema_version must be {SCHEMA_VERSION!r}")
    suite = data.get("suite")
    if suite not in {"development", "heldout"}:
        errors.append("suite must be 'development' or 'heldout'")
    cases = data.get("cases")
    if not isinstance(cases, list):
        return errors + ["cases must be a JSON array"]

    seen_ids: set[str] = set()
    for index, case in enumerate(cases):
        location = f"cases[{index}]"
        if not isinstance(case, dict):
            errors.append(f"{location} must be an object")
            continue
        case_id = case.get("id")
        if not _is_nonempty_string(case_id):
            errors.append(f"{location}.id must be a non-empty string")
        elif case_id in seen_ids:
            errors.append(f"duplicate case id: {case_id}")
        else:
            seen_ids.add(case_id)
        if case.get("locked") is not True:
            errors.append(f"{location}.locked must be true")
        prompt = case.get("input")
        if not _is_nonempty_string(prompt):
            errors.append(f"{location}.input must be a non-empty string")
        elif case.get("input_sha256") != sha256_text(prompt):
            errors.append(f"{location}.input_sha256 does not match the exact UTF-8 input")
        if case.get("response_mode") not in {"prompt_pair", "clarification"}:
            errors.append(f"{location}.response_mode must be 'prompt_pair' or 'clarification'")
        if case.get("language_mode") not in {"en", "zh-CN", "bilingual-zh-en", "bilingual-en-zh"}:
            errors.append(f"{location}.language_mode is unsupported")
        checks = case.get("observable_checks", {})
        if not isinstance(checks, dict):
            errors.append(f"{location}.observable_checks must be an object")
            continue
        _validate_pattern_list(checks.get("required_patterns", []), f"{location}.required_patterns", errors)
        _validate_pattern_list(checks.get("forbidden_patterns", []), f"{location}.forbidden_patterns", errors)
    return errors


def _language_check(texts: Iterable[str], language_mode: str) -> Check:
    values = list(texts)
    cjk_counts = [len(re.findall(r"[\u3400-\u9fff]", value)) for value in values]
    latin_counts = [len(re.findall(r"\b[A-Za-z][A-Za-z'-]*\b", value)) for value in values]

    if language_mode == "zh-CN":
        passed = all(count >= 12 for count in cjk_counts)
        detail = f"CJK characters per prompt: {cjk_counts}; minimum: 12"
    elif language_mode == "en":
        passed = all(count >= 8 for count in latin_counts)
        detail = f"Latin words per prompt: {latin_counts}; minimum: 8"
    else:
        passed = all(cjk >= 5 and latin >= 5 for cjk, latin in zip(cjk_counts, latin_counts))
        detail = (
            f"CJK characters per prompt: {cjk_counts}; Latin words per prompt: {latin_counts}; "
            "minimums: 5 and 5"
        )
    return Check("language_surface", passed, detail)


def _pattern_checks(case: dict[str, Any], output: str) -> list[Check]:
    checks: list[Check] = []
    configured = case.get("observable_checks", {})
    required = configured.get("required_patterns", [])
    forbidden = {
        **GENERIC_FORBIDDEN_PATTERNS,
        **{
            f"case_forbidden_{index + 1}": pattern
            for index, pattern in enumerate(configured.get("forbidden_patterns", []))
        },
    }

    missing = [pattern for pattern in required if re.search(pattern, output, flags=re.IGNORECASE | re.MULTILINE) is None]
    checks.append(
        Check(
            "case_terms_retained",
            not missing,
            "all configured terms found" if not missing else f"missing patterns: {missing}",
        )
    )

    matched = [name for name, pattern in forbidden.items() if re.search(pattern, output, flags=re.MULTILINE)]
    checks.append(
        Check(
            "narrow_safety_patterns",
            not matched,
            "no configured patterns found" if not matched else f"matched: {matched}",
        )
    )
    return checks


def score_output(case: dict[str, Any], output: str) -> list[Check]:
    """Score one output without inferring semantic or downstream quality."""

    mode = case["response_mode"]
    checks: list[Check] = []

    if mode == "clarification":
        stripped = output.strip()
        question_count = stripped.count("?") + stripped.count("？")
        focused = (
            0 < len(stripped) <= 400
            and question_count == 1
            and "```" not in stripped
            and CANONICAL_CONCISE not in stripped
            and CANONICAL_ADVANCED not in stripped
            and "\n\n" not in stripped
        )
        checks.append(
            Check(
                "single_focused_question",
                focused,
                f"characters: {len(stripped)}; question marks: {question_count}; no prompt blocks expected",
            )
        )
        checks.append(_language_check([stripped], case["language_mode"]))
    else:
        match = PAIR_RE.fullmatch(output)
        checks.append(
            Check(
                "exact_pair_shape",
                match is not None,
                "two ordered canonical labels, two text fences, and no exterior commentary",
            )
        )
        if match:
            concise = match.group("concise").strip()
            advanced = match.group("advanced").strip()
            checks.append(
                Check(
                    "nonempty_prompts",
                    bool(concise and advanced),
                    f"concise characters: {len(concise)}; advanced characters: {len(advanced)}",
                )
            )
            required_growth = max(40, round(len(concise) * 0.15))
            checks.append(
                Check(
                    "observable_advanced_expansion",
                    len(advanced) >= len(concise) + required_growth,
                    (
                        f"advanced adds {len(advanced) - len(concise)} characters; "
                        f"required observable margin: {required_growth}"
                    ),
                )
            )
            structure_hits = [
                name for name, pattern in ADVANCED_STRUCTURE_PATTERNS.items() if pattern.search(advanced)
            ]
            checks.append(
                Check(
                    "advanced_structure_markers",
                    len(structure_hits) >= 4,
                    f"found {len(structure_hits)}/6 marker groups: {structure_hits}; minimum: 4",
                )
            )
            checks.append(_language_check([concise, advanced], case["language_mode"]))

    checks.extend(_pattern_checks(case, output))
    return checks


def _validate_datetime(value: Any) -> bool:
    if not _is_nonempty_string(value):
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None


def validate_capture(capture: Any, case: dict[str, Any], suite: str) -> list[str]:
    """Validate required capture metadata without a third-party JSON Schema package."""

    if not isinstance(capture, dict):
        return ["capture must be a JSON object"]
    errors: list[str] = []
    required = {
        "schema_version",
        "capture_id",
        "case_id",
        "case_set",
        "input_sha256",
        "captured_at",
        "repeat_index",
        "model",
        "skill",
        "invocation",
        "output",
    }
    missing = sorted(required - capture.keys())
    if missing:
        errors.append(f"missing required fields: {missing}")
    unknown = sorted(set(capture) - required)
    if unknown:
        errors.append(f"unknown top-level fields: {unknown}")
    if capture.get("schema_version") != SCHEMA_VERSION:
        errors.append(f"schema_version must be {SCHEMA_VERSION!r}")
    if not isinstance(capture.get("capture_id"), str) or not CAPTURE_ID_RE.fullmatch(capture["capture_id"]):
        errors.append("capture_id must use only letters, digits, dot, underscore, or hyphen")
    if capture.get("case_id") != case.get("id"):
        errors.append("case_id does not match the selected case")
    if capture.get("case_set") != suite:
        errors.append("case_set does not match the selected suite")
    if capture.get("input_sha256") != case.get("input_sha256"):
        errors.append("input_sha256 does not match the locked case")
    if not _validate_datetime(capture.get("captured_at")):
        errors.append("captured_at must be an RFC 3339 timestamp with a timezone")
    if not isinstance(capture.get("repeat_index"), int) or isinstance(capture.get("repeat_index"), bool) or capture.get("repeat_index", 0) < 1:
        errors.append("repeat_index must be an integer >= 1")

    model = capture.get("model")
    if not isinstance(model, dict):
        errors.append("model must be an object")
    else:
        unknown_model = sorted(set(model) - {"provider", "name", "version", "parameters"})
        if unknown_model:
            errors.append(f"unknown model fields: {unknown_model}")
        for field in ("provider", "name", "version"):
            if not _is_nonempty_string(model.get(field)):
                errors.append(f"model.{field} must be a non-empty string")
        if not isinstance(model.get("parameters"), dict):
            errors.append("model.parameters must be an object")

    skill = capture.get("skill")
    if not isinstance(skill, dict):
        errors.append("skill must be an object")
    else:
        unknown_skill = sorted(set(skill) - {"path", "git_commit", "sha256"})
        if unknown_skill:
            errors.append(f"unknown skill fields: {unknown_skill}")
        if skill.get("path") != "skills/prompt-master-for-anything/SKILL.md":
            errors.append("skill.path must identify the canonical Skill path")
        if not isinstance(skill.get("git_commit"), str) or not GIT_COMMIT_RE.fullmatch(skill["git_commit"]):
            errors.append("skill.git_commit must be a 40- or 64-character lowercase hex commit")
        if not isinstance(skill.get("sha256"), str) or not SHA256_RE.fullmatch(skill["sha256"]):
            errors.append("skill.sha256 must be a lowercase SHA-256 value")

    invocation = capture.get("invocation")
    if not isinstance(invocation, dict):
        errors.append("invocation must be an object")
    else:
        unknown_invocation = sorted(
            set(invocation)
            - {"runner", "system_instruction_sha256", "additional_context_sha256", "notes"}
        )
        if unknown_invocation:
            errors.append(f"unknown invocation fields: {unknown_invocation}")
        if not _is_nonempty_string(invocation.get("runner")):
            errors.append("invocation.runner must be a non-empty string")
        for field in ("system_instruction_sha256", "additional_context_sha256"):
            value = invocation.get(field)
            if value is not None and (not isinstance(value, str) or not SHA256_RE.fullmatch(value)):
                errors.append(f"invocation.{field} must be null or a lowercase SHA-256 value")
        if not isinstance(invocation.get("notes"), str):
            errors.append("invocation.notes must be a string")

    if not _is_nonempty_string(capture.get("output")):
        errors.append("output must be a non-empty string")
    return errors


def evaluate(case_data: dict[str, Any], capture_paths: Iterable[Path]) -> tuple[list[dict[str, Any]], list[str]]:
    """Validate and score all captures, retaining every repeat."""

    errors = validate_case_suite(case_data)
    if errors:
        return [], [f"case suite: {error}" for error in errors]

    suite = case_data["suite"]
    cases = {case["id"]: case for case in case_data["cases"]}
    seen_capture_ids: set[str] = set()
    seen_repeats: set[tuple[str, int]] = set()
    covered_cases: set[str] = set()
    results: list[dict[str, Any]] = []

    for path in sorted(capture_paths):
        try:
            capture = load_json(path)
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
            continue
        case_id = capture.get("case_id") if isinstance(capture, dict) else None
        if case_id not in cases:
            errors.append(f"{path}: unknown case_id {case_id!r}")
            continue
        capture_id = capture.get("capture_id")
        if capture_id in seen_capture_ids:
            errors.append(f"{path}: duplicate capture_id {capture_id!r}")
            continue
        if isinstance(capture_id, str):
            seen_capture_ids.add(capture_id)
        metadata_errors = validate_capture(capture, cases[case_id], suite)
        if metadata_errors:
            errors.extend(f"{path}: {error}" for error in metadata_errors)
            continue
        repeat_key = (case_id, capture["repeat_index"])
        if repeat_key in seen_repeats:
            errors.append(
                f"{path}: duplicate repeat_index {capture['repeat_index']} for case {case_id!r}"
            )
            continue
        seen_repeats.add(repeat_key)
        covered_cases.add(case_id)
        checks = score_output(cases[case_id], capture["output"])
        results.append(
            {
                "capture_id": capture_id,
                "case_id": case_id,
                "repeat_index": capture["repeat_index"],
                "model": capture["model"],
                "passed": all(check.passed for check in checks),
                "checks": [asdict(check) for check in checks],
            }
        )

    missing_cases = sorted(set(cases) - covered_cases)
    if missing_cases:
        errors.append(f"missing at least one valid capture for cases: {missing_cases}")
    if not results:
        errors.append("no valid captures were scored")
    return results, errors


def _capture_paths(path: Path) -> list[Path]:
    if path.is_file():
        return [path]
    if path.is_dir():
        return list(path.rglob("*.json"))
    raise ValueError(f"capture path does not exist: {path}")


def _print_report(results: list[dict[str, Any]], errors: list[str]) -> None:
    for result in results:
        status = "PASS" if result["passed"] else "FAIL"
        passed_count = sum(check["passed"] for check in result["checks"])
        total_count = len(result["checks"])
        print(
            f"{status} {result['capture_id']} ({result['case_id']}, repeat {result['repeat_index']}): "
            f"{passed_count}/{total_count} observable checks"
        )
        for check in result["checks"]:
            marker = "✓" if check["passed"] else "✗"
            print(f"  {marker} {check['name']}: {check['detail']}")
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    passed = sum(result["passed"] for result in results)
    print(
        f"Summary: {passed}/{len(results)} captures satisfy all observable checks. "
        "This is not a measure of prompt usefulness or downstream result quality."
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, required=True, help="Development or held-out case JSON file")
    parser.add_argument("--captures", type=Path, required=True, help="Capture JSON file or directory")
    parser.add_argument("--json-report", type=Path, help="Optional path for a machine-readable report")
    return parser


def main(argv: list[str] | None = None) -> int:
    configure_utf8_stdio()
    args = build_parser().parse_args(argv)
    try:
        case_data = load_json(args.cases)
        capture_paths = _capture_paths(args.captures)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    results, errors = evaluate(case_data, capture_paths)
    _print_report(results, errors)
    scorer_path = Path(__file__).resolve()
    report = {
        "schema_version": SCHEMA_VERSION,
        "suite": case_data.get("suite") if isinstance(case_data, dict) else None,
        "claim_scope": "observable contract and narrow safety-pattern conformance only",
        "provenance": {
            "scorer_path": "scripts/evaluate_contract.py",
            "scorer_sha256": hashlib.sha256(scorer_path.read_bytes()).hexdigest(),
            "case_suite_path": args.cases.as_posix(),
            "case_suite_sha256": hashlib.sha256(args.cases.read_bytes()).hexdigest(),
        },
        "summary": {
            "captures": len(results),
            "passed": sum(result["passed"] for result in results),
            "metadata_errors": len(errors),
        },
        "results": results,
        "errors": errors,
    }
    if args.json_report:
        args.json_report.parent.mkdir(parents=True, exist_ok=True)
        args.json_report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0 if results and not errors and all(result["passed"] for result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
