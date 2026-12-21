"""Tests for skill directories copied as standalone installed bundles."""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from check_skills import check_markdown_links


class TestInstalledSkillBundles(unittest.TestCase):
    def test_relative_links_resolve_inside_each_skill_bundle(self):
        skills = sorted(
            path
            for path in REPO_ROOT.iterdir()
            if path.is_dir() and (path / "SKILL.md").is_file()
        )
        self.assertGreaterEqual(len(skills), 1)

        for skill in skills:
            with self.subTest(skill=skill.name), tempfile.TemporaryDirectory() as tmp:
                bundle = Path(tmp) / skill.name
                shutil.copytree(skill, bundle)
                violations = []
                for markdown in sorted(bundle.rglob("*.md")):
                    violations.extend(check_markdown_links(markdown, bundle))
                self.assertEqual(violations, [])

    def test_writing_well_ships_the_upstream_mit_notice(self):
        notice = REPO_ROOT / "writing-well" / "THIRD_PARTY_NOTICES.md"
        self.assertTrue(notice.is_file())
        text = notice.read_text(encoding="utf-8")
        self.assertIn("Copyright (c) 2026 Conor Bronsdon", text)
        self.assertIn("MIT License", text)


if __name__ == "__main__":
    unittest.main()
