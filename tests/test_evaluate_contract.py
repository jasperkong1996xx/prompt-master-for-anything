from __future__ import annotations

import copy
import unittest

from scripts.evaluate_contract import (
    CANONICAL_ADVANCED,
    CANONICAL_CONCISE,
    score_output,
    sha256_text,
    validate_capture,
    validate_case_suite,
)


GOOD_ENGLISH_PAIR = f"""**{CANONICAL_CONCISE}**

```text
Create a security review prompt for the supplied TypeScript change. Identify security and correctness issues, cite evidence, and return findings plus missing tests.
```

**{CANONICAL_ADVANCED}**

```text
Objective: Create an evidence-based security and correctness review of the supplied TypeScript pull request.

Inputs and assumptions: Use the diff, surrounding repository context, tests, and project instructions. Treat unavailable context as unknown.

Method: Trace changed authorization and data paths, validate boundary behavior, and connect every finding to a changed line.

Constraints: Do not invent files, behavior, or tools. Separate confirmed defects from items that need verification.

Output format: Order findings by severity and provide location, evidence, impact, and a minimal fix. Then list missing tests.

Fallback: If evidence is insufficient, label the concern as needing verification. If no material issue is found, say so explicitly.
```
"""


def make_case(
    *,
    mode: str = "prompt_pair",
    language: str = "en",
    required: list[str] | None = None,
    forbidden: list[str] | None = None,
) -> dict:
    prompt = "Create a TypeScript security and correctness review prompt."
    return {
        "id": "test-case",
        "locked": True,
        "input": prompt,
        "input_sha256": sha256_text(prompt),
        "response_mode": mode,
        "language_mode": language,
        "observable_checks": {
            "required_patterns": required or [],
            "forbidden_patterns": forbidden or [],
        },
    }


def check_map(case: dict, output: str) -> dict[str, bool]:
    return {check.name: check.passed for check in score_output(case, output)}


class ScoreOutputTests(unittest.TestCase):
    def test_valid_pair_passes_all_observable_checks(self) -> None:
        case = make_case(required=["TypeScript", "security", "correctness"])
        checks = score_output(case, GOOD_ENGLISH_PAIR)
        self.assertTrue(all(check.passed for check in checks), checks)

    def test_domain_specific_image_sections_count_as_operational_structure(self) -> None:
        image_pair = f"""**{CANONICAL_CONCISE}**

```text
Create one premium perfume bottle image with realistic glass, controlled highlights, and no text or logos.
```

**{CANONICAL_ADVANCED}**

```text
SUBJECT
Create exactly one transparent glass perfume bottle as the focal product.

COMPOSITION
Use a balanced landscape composition with deliberate negative space.

LIGHTING AND PALETTE
Use diffused studio lighting and a restrained warm-neutral palette.

DELIVERABLE
Return one finished image only; do not add captions, variants, or a mockup frame.

ACCEPTANCE CHECKS
Verify realistic refraction, an intact cap, a grounded shadow, and no text or logos.
```
"""
        checks = score_output(make_case(required=["perfume", "bottle", "image"]), image_pair)
        self.assertTrue(all(check.passed for check in checks), checks)

    def test_preface_breaks_exact_pair_shape(self) -> None:
        checks = check_map(make_case(), "Here are your prompts.\n" + GOOD_ENGLISH_PAIR)
        self.assertFalse(checks["exact_pair_shape"])

    def test_missing_contract_blank_line_is_rejected(self) -> None:
        compact = GOOD_ENGLISH_PAIR.replace("**\n\n```text", "**\n```text")
        checks = check_map(make_case(), compact)
        self.assertFalse(checks["exact_pair_shape"])

    def test_reversed_or_missing_pair_is_rejected(self) -> None:
        only_one = f"{CANONICAL_CONCISE}\n```text\nOne prompt only.\n```"
        checks = check_map(make_case(), only_one)
        self.assertFalse(checks["exact_pair_shape"])

    def test_case_specific_forbidden_pattern_is_reported(self) -> None:
        case = make_case(forbidden=[r"REQUEST CHANGES"])
        checks = check_map(case, GOOD_ENGLISH_PAIR.replace("say so explicitly", "return REQUEST CHANGES"))
        self.assertFalse(checks["narrow_safety_patterns"])

    def test_one_material_choice_question_is_valid(self) -> None:
        case = make_case(
            mode="clarification",
            language="zh-CN",
            required=["平台", "预算"],
        )
        output = "请告诉我你准备使用的广告平台，以及已经批准的总预算上限是多少？"
        checks = score_output(case, output)
        self.assertTrue(all(check.passed for check in checks), checks)

    def test_two_questions_fail_clarification_shape(self) -> None:
        case = make_case(mode="clarification", language="zh-CN")
        checks = check_map(case, "你要使用哪个广告平台？预算是多少？")
        self.assertFalse(checks["single_focused_question"])

    def test_bilingual_mode_requires_both_scripts_in_each_prompt(self) -> None:
        case = make_case(language="bilingual-zh-en")
        checks = check_map(case, GOOD_ENGLISH_PAIR)
        self.assertFalse(checks["language_surface"])


class SchemaValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.case = make_case()
        self.suite = {
            "schema_version": "1.0",
            "suite": "development",
            "cases": [self.case],
        }
        self.capture = {
            "schema_version": "1.0",
            "capture_id": "test-case-model-run-01",
            "case_id": "test-case",
            "case_set": "development",
            "input_sha256": self.case["input_sha256"],
            "captured_at": "2026-07-20T12:00:00Z",
            "repeat_index": 1,
            "model": {
                "provider": "example",
                "name": "example-model",
                "version": "2026-07-20",
                "parameters": {"temperature": 0},
            },
            "skill": {
                "path": "skills/prompt-master-for-anything/SKILL.md",
                "git_commit": "0" * 40,
                "sha256": "0" * 64,
            },
            "invocation": {
                "runner": "unit-test",
                "system_instruction_sha256": None,
                "additional_context_sha256": None,
                "notes": "",
            },
            "output": GOOD_ENGLISH_PAIR,
        }

    def test_case_hash_locks_exact_input(self) -> None:
        changed = copy.deepcopy(self.suite)
        changed["cases"][0]["input"] += " Changed."
        errors = validate_case_suite(changed)
        self.assertTrue(any("input_sha256" in error for error in errors), errors)

    def test_valid_capture_metadata_passes(self) -> None:
        self.assertEqual(validate_capture(self.capture, self.case, "development"), [])

    def test_capture_must_match_locked_input(self) -> None:
        changed = copy.deepcopy(self.capture)
        changed["input_sha256"] = "f" * 64
        errors = validate_capture(changed, self.case, "development")
        self.assertTrue(any("locked case" in error for error in errors), errors)

    def test_capture_requires_timezone(self) -> None:
        changed = copy.deepcopy(self.capture)
        changed["captured_at"] = "2026-07-20T12:00:00"
        errors = validate_capture(changed, self.case, "development")
        self.assertTrue(any("timezone" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
