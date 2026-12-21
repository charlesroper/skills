"""Unit tests for the on-demand avoid-ai-writing upstream checker."""

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import update_tropes


class TestSnapshotHeader(unittest.TestCase):
    def test_reads_version_and_commit_from_header(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tropes.md"
            path.write_text(
                "# AI Writing Patterns to Avoid\n\n"
                "Adapted from [conorbronsdon/avoid-ai-writing](https://example.com) "
                "v3.42.0 at commit [`cbee1dd9326f958d48dd9586f89d07857842a598`], "
                "snapshot 21 December 2026.\n",
                encoding="utf-8",
            )
            version, commit = update_tropes.read_snapshot(path)
        self.assertEqual(version, "3.42.0")
        self.assertEqual(commit, "cbee1dd9326f958d48dd9586f89d07857842a598")

    def test_missing_header_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tropes.md"
            path.write_text("# No upstream header\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                update_tropes.read_snapshot(path)


class TestChangeClassification(unittest.TestCase):
    def test_reports_added_removed_and_changed_headings(self):
        old = "### Kept\nSame.\n\n### Changed\nOld.\n\n### Removed\nGone.\n"
        new = "### Kept\nSame.\n\n### Changed\nNew.\n\n### Added\nHere.\n"
        changes = update_tropes.classify_changes(old, new)
        self.assertEqual(changes["added"], ["### Added"])
        self.assertEqual(changes["removed"], ["### Removed"])
        self.assertEqual(changes["changed"], ["### Changed"])

    def test_save_review_files_writes_diff(self):
        files = {
            "SKILL.md": ("old\n", "new\n"),
            "references/patterns.md": ("### A\nold\n", "### A\nnew\n"),
        }
        out = update_tropes.save_review_files("a" * 40, files)
        try:
            self.assertTrue((out / "SKILL.md.diff").is_file())
            self.assertIn("+new", (out / "SKILL.md.diff").read_text(encoding="utf-8"))
            self.assertTrue((out / "references-patterns.md.new").is_file())
        finally:
            import shutil

            shutil.rmtree(out)


class TestMain(unittest.TestCase):
    def test_current_snapshot_exits_zero_without_fetching_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            ref = Path(tmp) / "tropes.md"
            ref.write_text(
                "conorbronsdon/avoid-ai-writing v3.42.0 commit "
                + "a" * 40
                + "\n",
                encoding="utf-8",
            )
            with mock.patch.object(update_tropes, "resolve_commit", return_value="a" * 40):
                with mock.patch.object(
                    update_tropes, "fetch_text", side_effect=AssertionError("fetch")
                ):
                    with mock.patch.object(
                        sys,
                        "argv",
                        ["update_tropes.py", "--reference", str(ref)],
                    ):
                        self.assertEqual(update_tropes.main(), 0)


if __name__ == "__main__":
    unittest.main()
