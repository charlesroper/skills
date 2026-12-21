#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Check avoid-ai-writing for upstream changes on demand.

Reads the recorded upstream version and commit from
writing-well/references/tropes.md, downloads upstream SKILL.md and
references/patterns.md at the recorded commit and at a target ref, and prints
what changed. Never edits our adapted reference.

Usage:
    python scripts/update_tropes.py
    python scripts/update_tropes.py --ref v3.43.0
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

REPO = "conorbronsdon/avoid-ai-writing"
FILES = ("SKILL.md", "references/patterns.md")
DEFAULT_REFERENCE = (
    Path(__file__).resolve().parent.parent
    / "writing-well"
    / "references"
    / "tropes.md"
)
HEADING = re.compile(r"^(#{2,4})\s+(.+?)\s*$")
VERSION = re.compile(r"^version:\s*[\"']?([^\"'\s]+)", re.MULTILINE)
COMMIT = re.compile(r"\b([0-9a-f]{40})\b")


def read_snapshot(path: Path) -> tuple[str, str]:
    """Return the upstream version and commit recorded in the reference."""
    text = path.read_text(encoding="utf-8")
    line = next((line for line in text.splitlines() if REPO in line), "")
    version_match = re.search(r"\bv([0-9][^\s,)]*)", line)
    commit_match = COMMIT.search(line)
    if not version_match or not commit_match:
        raise ValueError(f"{path}: cannot read upstream version and commit from header")
    return version_match.group(1), commit_match.group(1)


def fetch_text(url: str) -> str:
    """Fetch a URL as UTF-8 text."""
    headers = {"User-Agent": "charlesroper-skills-update-tropes"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if "api.github.com" in url and token:
        headers["Authorization"] = f"Bearer {token}"
    if "api.github.com" in url:
        headers["Accept"] = "application/vnd.github+json"
    request = Request(url, headers=headers)
    with urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8", errors="replace")


def resolve_commit(ref: str) -> str:
    """Return the full commit SHA for a branch, tag or SHA."""
    if re.fullmatch(r"[0-9a-f]{40}", ref):
        return ref
    url = f"https://api.github.com/repos/{REPO}/commits/{quote(ref, safe='/')}"
    payload = fetch_text(url)
    try:
        return json.loads(payload)["sha"]
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError(f"cannot resolve ref {ref!r} to a commit") from error


def raw_url(commit: str, path: str) -> str:
    return f"https://raw.githubusercontent.com/{REPO}/{commit}/{path}"


def skill_version(skill_text: str, fallback: str) -> str:
    match = VERSION.search(skill_text)
    return match.group(1) if match else fallback


def heading_sections(text: str) -> dict[str, str]:
    """Map each level-2 to level-4 heading to its body text."""
    sections: dict[str, str] = {}
    current: str | None = None
    lines: list[str] = []
    for line in text.splitlines():
        match = HEADING.match(line)
        if match:
            if current is not None:
                sections[current] = "\n".join(lines).strip()
            level = len(match.group(1))
            current = ("#" * level) + " " + match.group(2)
            lines = []
        elif current is not None:
            lines.append(line)
    if current is not None:
        sections[current] = "\n".join(lines).strip()
    return sections


def classify_changes(old: str, new: str) -> dict[str, list[str]]:
    """Return added, removed and changed headings between two catalogues."""
    old_sections = heading_sections(old)
    new_sections = heading_sections(new)
    added = sorted(set(new_sections) - set(old_sections))
    removed = sorted(set(old_sections) - set(new_sections))
    changed = sorted(
        heading
        for heading in set(old_sections) & set(new_sections)
        if hashlib.sha256(old_sections[heading].encode()).digest()
        != hashlib.sha256(new_sections[heading].encode()).digest()
    )
    return {"added": added, "removed": removed, "changed": changed}


def save_review_files(commit: str, files: dict[str, tuple[str, str]]) -> Path:
    """Write old and new upstream files and unified diffs to a temp directory."""
    out = Path(tempfile.mkdtemp(prefix=f"avoid-ai-writing-{commit[:7]}-"))
    for path, (old_text, new_text) in files.items():
        stem = path.replace("/", "-")
        (out / f"{stem}.old").write_text(old_text, encoding="utf-8")
        (out / f"{stem}.new").write_text(new_text, encoding="utf-8")
        diff = difflib.unified_diff(
            old_text.splitlines(keepends=True),
            new_text.splitlines(keepends=True),
            fromfile=f"old/{path}",
            tofile=f"new/{path}",
        )
        (out / f"{stem}.diff").write_text("".join(diff), encoding="utf-8")
    return out


def report(
    old_version: str,
    old_commit: str,
    target_version: str,
    target_commit: str,
    files: dict[str, tuple[str, str]],
) -> bool:
    """Print the upstream report. Return True when reference files changed."""
    changed_files = [path for path, (old, new) in files.items() if old != new]
    print(f"Snapshot: v{old_version} @ {old_commit}")
    print(f"Target:   v{target_version} @ {target_commit}")
    if not changed_files:
        print("Upstream files match the recorded snapshot.")
        print("No reference update needed.")
        return False
    for path in FILES:
        old_text, new_text = files[path]
        if old_text == new_text:
            print(f"{path}: unchanged")
            continue
        print(f"{path}: changed")
        if path == "references/patterns.md":
            changes = classify_changes(old_text, new_text)
            for label in ("added", "removed", "changed"):
                items = changes[label]
                print(f"  {label.capitalize()} headings: {len(items)}")
                for heading in items:
                    print(f"    - {heading}")
    out = save_review_files(target_commit, files)
    print(f"Files and diffs: {out}")
    print("Update writing-well/references/tropes.md after review, then record the")
    print("new version and commit in its header.")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check avoid-ai-writing for upstream changes on demand."
    )
    parser.add_argument(
        "--ref",
        default="main",
        help="upstream branch, tag or commit to compare (default: main)",
    )
    parser.add_argument(
        "--reference",
        type=Path,
        default=DEFAULT_REFERENCE,
        help="our adapted reference file (default: writing-well/references/tropes.md)",
    )
    args = parser.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    try:
        old_version, old_commit = read_snapshot(args.reference)
        target_commit = resolve_commit(args.ref)
        if target_commit == old_commit:
            print(f"Snapshot is current: v{old_version} @ {old_commit}")
            return 0
        files: dict[str, tuple[str, str]] = {}
        for path in FILES:
            old_text = fetch_text(raw_url(old_commit, path))
            new_text = fetch_text(raw_url(target_commit, path))
            files[path] = (old_text, new_text)
        new_version = skill_version(files["SKILL.md"][1], "unknown")
        changed = report(
            old_version, old_commit, new_version, target_commit, files
        )
        return 1 if changed else 0
    except (HTTPError, URLError, TimeoutError, ValueError, OSError) as error:
        print(f"Could not check upstream: {error}", file=sys.stderr)
        print("The reference file is unchanged.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
