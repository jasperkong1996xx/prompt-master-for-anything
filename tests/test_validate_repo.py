from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scripts.validate_repo import validate_markdown_links, validate_repository, validate_utf8_files


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


class RepositoryValidationTests(unittest.TestCase):
    def test_checked_out_repository_passes(self) -> None:
        self.assertEqual(validate_repository(REPOSITORY_ROOT), [])

    def test_invalid_utf8_is_reported_without_locale_dependency(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "broken.md").write_bytes(b"valid prefix\xff")
            errors = validate_utf8_files(root)
        self.assertEqual(len(errors), 1)
        self.assertIn("not valid UTF-8", errors[0])

    def test_utf8_bom_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "bom.md").write_bytes(b"\xef\xbb\xbf# heading\n")
            errors = validate_utf8_files(root)
        self.assertEqual(errors, ["bom.md: UTF-8 BOM is not allowed"])

    def test_broken_skill_reference_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill_dir = root / "skills" / "prompt-master-for-anything"
            skill_dir.mkdir(parents=True)
            (skill_dir / "SKILL.md").write_text(
                "[missing](references/not-there.md)\n",
                encoding="utf-8",
            )
            errors = validate_markdown_links(root)
        self.assertEqual(len(errors), 1)
        self.assertIn("broken local link", errors[0])

    def test_broken_repository_document_link_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            docs = root / "docs"
            docs.mkdir(parents=True)
            (docs / "guide.md").write_text("[missing](../README.md)\n", encoding="utf-8")
            errors = validate_markdown_links(root)
        self.assertEqual(len(errors), 1)
        self.assertIn("docs/guide.md: broken local link", errors[0])


if __name__ == "__main__":
    unittest.main()
