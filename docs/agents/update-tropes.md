# Updating the AI writing pattern reference

Use this procedure when you refresh `writing-well/references/tropes.md` from
[`conorbronsdon/avoid-ai-writing`](https://github.com/conorbronsdon/avoid-ai-writing).
The reference is an adapted, condensed copy, not a vendored upstream skill.
Apply `writing-for-agents` when you edit the reference or any skill document.

## Scope

Port changes to the pattern catalogue only:

- the "What to remove or fix" headings, rules, word tables and examples;
- the writer-side tests at the end of the catalogue;
- severity tiers (`P0`, `P1`, `P2`) when upstream changes them.

Leave these upstream parts out of our copy:

- context and voice profiles, tolerance matrix and detector mode mapping;
- rewrite, detect, edit and structure modes, output contracts and editing
  contracts;
- detector source, regexes, score tuning, evidence citations and long
  rationale paragraphs.

Preserve our concise entry format, attribution and
`writing-well/THIRD_PARTY_NOTICES.md`.

## Procedure

1. **Run the upstream check.** From the repository root, run
   `python3 scripts/update_tropes.py`. Pass `--ref <branch|tag|sha>` to check a
   specific target. Read the version, commit and changed-file report.
   *Completion: you know the recorded snapshot, target snapshot, changed files
   and scratch directory, or the script reports the snapshot is current.*
2. **Account for every reported heading.** When the script reports differences,
   read the upstream files and diff in the scratch directory. Read the
   `SKILL.md` diff for severity-tier changes (`P0`, `P1`, `P2`) and the
   `references/patterns.md` diff for catalogue changes. Classify each added,
   changed or removed heading as **update**, **remove** or **ignore**, with a
   reason. Ignore mode, profile, detector and evidence-only changes.
   *Completion: every reported heading has a decision.*
3. **Update the reference.** Edit `writing-well/references/tropes.md` to apply
   the accepted changes in our format. Keep each rule positive and concise,
   write rule prose in British English (keeping US trigger spellings in
   replacement tables and quoted examples), co-locate examples with their rule,
   and keep each meaning in one place. Update the snapshot version, commit and
   date in the header. Remove entries whose upstream heading was removed.
   *Completion: every accepted change is present, every removed entry is gone,
   excluded upstream content is absent, rule prose is in British English, and
   the header matches the target version, commit and date.*
4. **Update metadata and pointers.** Update the version and commit in
   `writing-well/THIRD_PARTY_NOTICES.md` and add a `CHANGELOG.md` entry. Check
   the pointer in `writing-well/SKILL.md` step 4, the `writing-well` summary
   and the `Structure` tree in `README.md` still match the files on disk.
   *Completion: version, commit, changelog, README and pointers agree.*
5. **Verify.** Run the upstream check first, passing `--ref <target>` when
   verifying a non-`main` snapshot, then run the repository verification
   command:

   ```sh
   python3 scripts/update_tropes.py
   bash scripts/verify.sh
   ```

   *Completion: the update script reports the snapshot is current (with
   `writing-well/THIRD_PARTY_NOTICES.md` matching) and `scripts/verify.sh`
   passes.*
6. **Report.** State the old and new version and commit. List every added,
   removed and changed heading with its outcome and reason, the files changed,
   and the checks run. *Completion: every reported heading and changed file is
   accounted for.*
