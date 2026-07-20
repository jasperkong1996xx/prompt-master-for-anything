#!/usr/bin/env python3
"""Validate repository structure, UTF-8 text, links, and evaluation assets."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Iterable
from urllib.parse import unquote

try:  # Supports both direct execution and `import scripts.validate_repo`.
    from .evaluate_contract import configure_utf8_stdio, load_json, validate_case_suite
except ImportError:  # pragma: no cover - exercised by the public CLI invocation
    from evaluate_contract import configure_utf8_stdio, load_json, validate_case_suite


SKILL_RELATIVE = Path("skills/prompt-master-for-anything/SKILL.md")
REQUIRED_PATHS = (
    Path("README.md"),
    Path("README.zh-CN.md"),
    Path("LICENSE"),
    SKILL_RELATIVE,
    Path("skills/prompt-master-for-anything/agents/openai.yaml"),
    Path("skills/prompt-master-for-anything/references/examples.md"),
    Path("skills/prompt-master-for-anything/references/platform-adaptation.md"),
    Path("evals/README.md"),
    Path("evals/cases/development.json"),
    Path("evals/cases/heldout.json"),
    Path("evals/schema/capture.schema.json"),
    Path("scripts/evaluate_contract.py"),
    Path(".github/workflows/validate.yml"),
)
TEXT_SUFFIXES = {".json", ".md", ".py", ".txt", ".yaml", ".yml"}
SKIP_PARTS = {".git", ".superpowers", ".venv", "__pycache__", "node_modules"}
MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\((?P<target>[^)]+)\)")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(?P<body>.*?)\r?\n---\r?\n", flags=re.DOTALL)
EXPECTED_DEVELOPMENT_IDS = {
    "dev-01-xiaohongshu-launch",
    "dev-02-typescript-pr-review",
    "dev-03-contract-risk",
    "dev-04-perfume-hero-image",
    "dev-05-bilingual-investor-summary",
}


def iter_text_files(root: Path) -> Iterable[Path]:
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        relative_parts = path.relative_to(root).parts
        if any(part in SKIP_PARTS for part in relative_parts):
            continue
        yield path


def validate_utf8_files(root: Path) -> list[str]:
    errors: list[str] = []
    for path in iter_text_files(root):
        relative = path.relative_to(root).as_posix()
        try:
            raw = path.read_bytes()
        except OSError as exc:
            errors.append(f"{relative}: cannot read: {exc}")
            continue
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append(f"{relative}: UTF-8 BOM is not allowed")
            continue
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"{relative}: not valid UTF-8: {exc}")
    return errors


def _parse_frontmatter(text: str) -> dict[str, str] | None:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None
    values: dict[str, str] = {}
    for line in match.group("body").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, separator, value = line.partition(":")
        if separator:
            values[key.strip()] = value.strip().strip("\"'")
    return values


def validate_skill_metadata(root: Path) -> list[str]:
    skill_path = root / SKILL_RELATIVE
    if not skill_path.is_file():
        return [f"missing {SKILL_RELATIVE.as_posix()}"]
    try:
        text = skill_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return [f"{SKILL_RELATIVE.as_posix()}: cannot read: {exc}"]
    metadata = _parse_frontmatter(text)
    if metadata is None:
        return [f"{SKILL_RELATIVE.as_posix()}: missing opening YAML frontmatter"]
    errors: list[str] = []
    if metadata.get("name") != "prompt-master-for-anything":
        errors.append(f"{SKILL_RELATIVE.as_posix()}: unexpected or missing name")
    if not metadata.get("description"):
        errors.append(f"{SKILL_RELATIVE.as_posix()}: description is required")
    return errors


def validate_markdown_links(root: Path) -> list[str]:
    """Validate repository-local links in every Markdown document."""

    errors: list[str] = []
    root = root.resolve()
    for path in root.rglob("*.md"):
        relative_parts = path.relative_to(root).parts
        if any(part in SKIP_PARTS for part in relative_parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue
        for match in MARKDOWN_LINK_RE.finditer(text):
            raw_target = match.group("target").strip()
            if raw_target.startswith("<") and raw_target.endswith(">"):
                raw_target = raw_target[1:-1]
            if not raw_target or raw_target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            target_without_anchor = unquote(raw_target.split("#", 1)[0])
            resolved = (path.parent / target_without_anchor).resolve()
            try:
                resolved.relative_to(root)
            except ValueError:
                errors.append(
                    f"{path.relative_to(root).as_posix()}: local link escapes the repository: {raw_target}"
                )
                continue
            if not resolved.exists():
                errors.append(f"{path.relative_to(root).as_posix()}: broken local link: {raw_target}")
    return errors


def validate_evaluation_assets(root: Path) -> list[str]:
    errors: list[str] = []
    loaded: dict[str, dict] = {}
    for suite_name in ("development", "heldout"):
        relative = Path(f"evals/cases/{suite_name}.json")
        path = root / relative
        try:
            data = load_json(path)
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
            continue
        loaded[suite_name] = data
        errors.extend(f"{relative.as_posix()}: {error}" for error in validate_case_suite(data))
        if isinstance(data, dict) and data.get("suite") != suite_name:
            errors.append(f"{relative.as_posix()}: suite name does not match its filename")

    development = loaded.get("development", {}).get("cases", [])
    if isinstance(development, list):
        ids = {case.get("id") for case in development if isinstance(case, dict)}
        if len(development) != 5 or ids != EXPECTED_DEVELOPMENT_IDS:
            errors.append("evals/cases/development.json: the five locked development case IDs changed")
    heldout = loaded.get("heldout", {}).get("cases", [])
    if isinstance(heldout, list) and len(heldout) < 3:
        errors.append("evals/cases/heldout.json: at least three held-out cases are required")

    schema_path = root / "evals/schema/capture.schema.json"
    try:
        schema = load_json(schema_path)
        if not isinstance(schema, dict) or schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            errors.append("evals/schema/capture.schema.json: expected JSON Schema draft 2020-12")
    except (OSError, ValueError) as exc:
        errors.append(str(exc))
    return errors


def validate_workflow(root: Path) -> list[str]:
    relative = Path(".github/workflows/validate.yml")
    path = root / relative
    if not path.is_file():
        return [f"missing {relative.as_posix()}"]
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    for token in ("ubuntu-latest", "windows-latest", "scripts/validate_repo.py", "unittest", "-X utf8"):
        if token not in text:
            errors.append(f"{relative.as_posix()}: missing required CI token {token!r}")
    return errors


def validate_repository(root: Path) -> list[str]:
    root = root.resolve()
    errors: list[str] = []
    if (root / "skill").exists():
        errors.append("legacy singular skill/ directory must not exist; use skills/")
    for relative in REQUIRED_PATHS:
        if not (root / relative).is_file():
            errors.append(f"missing {relative.as_posix()}")
    errors.extend(validate_utf8_files(root))
    errors.extend(validate_skill_metadata(root))
    errors.extend(validate_markdown_links(root))
    errors.extend(validate_evaluation_assets(root))
    errors.extend(validate_workflow(root))
    return sorted(set(errors))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Repository root (defaults to the parent of scripts/)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    configure_utf8_stdio()
    args = build_parser().parse_args(argv)
    errors = validate_repository(args.root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"Repository validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print("Repository validation passed: structure, UTF-8, Markdown links, cases, schema, and CI surface.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
