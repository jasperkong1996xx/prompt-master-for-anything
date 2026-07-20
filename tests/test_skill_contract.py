from __future__ import annotations

import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SKILL_PATH = REPOSITORY_ROOT / "skills" / "prompt-master-for-anything" / "SKILL.md"
EXAMPLES_PATH = SKILL_PATH.parent / "references" / "examples.md"
STANDALONE_PATH = REPOSITORY_ROOT / "standalone" / "prompt-master-for-anything.md"


class SkillContractTests(unittest.TestCase):
    def test_clarification_state_names_every_material_decision(self) -> None:
        text = SKILL_PATH.read_text(encoding="utf-8")
        self.assertIn("combine them into the single question", text)
        self.assertIn("allowed platform", text)
        self.assertIn("approved budget", text)

    def test_compilation_template_has_only_the_two_canonical_blocks(self) -> None:
        text = SKILL_PATH.read_text(encoding="utf-8")
        template_start = text.index("In State B, use this exact shape:")
        template_end = text.index("Return exactly these two labels", template_start)
        template = text[template_start:template_end]
        self.assertEqual(template.count("**Concise Universal / 精简通用版**"), 1)
        self.assertEqual(template.count("**Advanced Max / 高阶顶配版**"), 1)
        self.assertEqual(template.count("```text"), 2)

    def test_chinese_example_preserves_the_requested_six_items(self) -> None:
        text = EXAMPLES_PATH.read_text(encoding="utf-8")
        first_example = text.split("## Example 2", 1)[0]
        self.assertIn("恰好 6 个选题", first_example)
        self.assertNotIn("9 个选题", first_example)
        self.assertNotIn("UGC", first_example)

    def test_standalone_prompt_has_no_local_file_dependencies(self) -> None:
        text = STANDALONE_PATH.read_text(encoding="utf-8")
        self.assertNotIn("references/", text)
        self.assertNotIn("](../", text)
        self.assertIn("allowed platform", text)
        self.assertIn("允许使用的平台", text)


if __name__ == "__main__":
    unittest.main()
