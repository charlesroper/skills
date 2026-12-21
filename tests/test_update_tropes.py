"""Unit tests for the on-demand avoid-ai-writing upstream checker."""

import shutil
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
            snapshot = update_tropes.read_snapshot(path)
        self.assertEqual(
            snapshot,
            update_tropes.Snapshot(
                "3.42.0", "cbee1dd9326f958d48dd9586f89d07857842a598"
            ),
        )

    def test_missing_header_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tropes.md"
            path.write_text("# No upstream header\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                update_tropes.read_snapshot(path)

    def test_verify_notice_passes_when_matching_and_raises_on_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = Path(tmp) / "writing-well"
            ref = skill_dir / "references" / "tropes.md"
            ref.parent.mkdir(parents=True)
            notice = skill_dir / "THIRD_PARTY_NOTICES.md"
            snap = update_tropes.Snapshot("3.42.0", "a" * 40)
            notice.write_text(
                f"conorbronsdon/avoid-ai-writing v3.42.0 at commit `{snap.commit}`.\n",
                encoding="utf-8",
            )
            update_tropes.verify_notice(ref, snap)

            notice.write_text(
                f"conorbronsdon/avoid-ai-writing v3.41.0 at commit `{'b' * 40}`.\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                update_tropes.verify_notice(ref, snap)


class TestRepositorySnapshot(unittest.TestCase):
    def test_reference_and_notice_record_the_same_snapshot(self):
        reference = SCRIPTS_DIR.parent / "writing-well" / "references" / "tropes.md"
        snapshot = update_tropes.read_snapshot(reference)
        update_tropes.verify_notice(reference, snapshot)


class TestChangeClassification(unittest.TestCase):
    def test_reports_added_removed_and_changed_headings_across_levels(self):
        old = (
            "# Title\nOld intro.\n\n"
            "### Kept\nSame.\n\n"
            "##### Deep Removed\nGone.\n"
        )
        new = (
            "# Title\nNew intro.\n\n"
            "### Kept\nSame.\n\n"
            "##### Deep Added\nHere.\n"
        )
        changes = update_tropes.classify_changes(old, new)
        self.assertEqual(changes["added"], ["##### Deep Added"])
        self.assertEqual(changes["removed"], ["##### Deep Removed"])
        self.assertEqual(changes["changed"], ["# Title"])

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
