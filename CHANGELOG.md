# Changelog

All notable changes to this repository are documented in this file.

## Unreleased

### Changed

- `writing-well`: Load `references/tropes.md` unconditionally in step 4, write
  rule prose in British English while keeping US trigger spellings in tables
  and quoted examples, restore upstream before/after pairs where they exist,
  restore the P2 hashtag-stuffing triage entry and remove the upstream
  rewrite-workflow section.
- Editorial Pipeline: Move AI writing pattern checks fully to Stage 1
  (`writing-well`) and remove them from the Stage 2 Sub-Editor Gate in
  `GLOSSARY.md`, `setup-writing-framework/SKILL.md` and its tests.
- `scripts/update_tropes.py`: Report every Markdown heading level, bundle
  version and commit in a `Snapshot` type, and verify the shipped MIT notice
  matches the recorded snapshot.
- `docs/agents/update-tropes.md`: Require British English rule prose, record
  the snapshot date, verify non-`main` refs with `--ref`, and check the README
  structure tree.
- `writing-well`: Replace the tropes.fyi catalogue with a concise reference
  adapted from `conorbronsdon/avoid-ai-writing` v3.42.0, record the snapshot
  commit, add MIT attribution in `writing-well/THIRD_PARTY_NOTICES.md`, and
  replace the weekly sync workflow with on-demand upstream fetch and review via
  `scripts/update_tropes.py` and `docs/agents/update-tropes.md`.
- `writing-well`: Remove the duplicated inline trope checklist from `SKILL.md`;
  step 4 now points to the P0/P1 triage and full catalogue in
  `references/tropes.md`.
- Docs: Correct `GLOSSARY.md` and ADR 0002 so `style-guardian` is the sole
  Sub-Editor Gate and AI writing patterns are described as a `writing-well`
  reference.
- `writing-well`: Move `update_tropes.py` to repo-level `scripts/update_tropes.py`
  and remove external catalogue-fetching instructions from the distributed
  skill bundle.
- `writing-well`: Route GitHub/web `README.md` overview and prose sections through
  `references/web-content-design.md` alongside `references/technical-docs.md`
  so screen-foraging structure (`Bite, Snack, Meal`) applies automatically.
- `alt-text`: Sharpen the `references/guidance.md` pointer, add per-use role
  classification, chart/diagram source-code inspection, no demographic/identity
  guessing for people, `<picture>` and `<input type="image">` handling,
  filename/placeholder detection and a `Severity` column in the audit table.
- `maintainable-css`: Upgrade to Modern MaintainableCSS (v3.0), restoring
  opt-in reuse (comma-delimited selectors, wrapper modules and mixins),
  three-tier JavaScript state (`.globalState-*`) and folder organisation from
  Adam Silver's guide while adding `@layer`, `:where()`, custom properties,
  co-located `@media`/`@container` queries, restricted native nesting and
  agent-specific guardrails.
- `style-guardian`: Treat a headword miss as a reason to search entry bodies,
  variant spellings and surname-first names, and prefer `rg` with `grep` and
  PowerShell `Select-String` fallbacks.
- `alt-text`: Require the audit to inventory every source type that emits an
  image, not only the built HTML.
- Project installation: Document excluding `.agents` from project formatters and
  handling the `.claude` symlinks.
- Rename `on-writing-well` to `writing-well` and `guardian-style-guide` to
  `style-guardian`. Behaviour is unchanged. Install the new IDs with
  `npx skills add -g charlesroper/skills --skill writing-well` or
  `--skill style-guardian`.
- `cbeams-git-commit-messages`: Add an explicit precedence order (user request,
  repository policy, lint configuration, skill defaults), define strict mode as
  an opt-in, and stop claiming strict adherence to Chris Beams' seven rules.
  Body wrapping now defaults to none.
- `cbeams-git-commit-messages`: Collapse formatting defaults into a single
  table, remove duplicated rules, and make running the repository linter part
  of verification.
- `cbeams-git-commit-messages`: Remove Conventional Commits from the skill.
  Typed commit styles now enter only through repository policy, keeping the
  skill limited to Chris Beams' rules.

### Added

- Tooling: Add `scripts/verify.sh` as the single local and CI verification
  command for tests, the Guardian self-test and the repository validator.
- Tests: Check relative links inside standalone installed skill bundles,
  require the `writing-well` MIT notice, and verify the repository reference
  and notice record the same upstream snapshot.
- Docs: Add `CODING_STANDARDS.md` for agent-facing judgement calls and ADR
  0003 for the adapted reference and on-demand updater decision.
- `maintainable-css`: Add a human-facing `README.md` explaining why Modern
  MaintainableCSS works well for humans and agents, linking core concepts to
  `maintainablecss.com` and documenting the five modern CSS augmentations.
- `alt-text`: Add a skill for writing, reviewing and auditing alt text for
  content images in web pages, documentation, CMS content and email, with W3C,
  WHATWG, WebAIM and GOV.UK guidance.
- `setup-writing-framework`: Add interactive scaffolding skill to configure
  the two-stage Editorial Pipeline in repository `AGENTS.md` or `CLAUDE.md`
  files, routing Stage 1 drafting (`on-writing-well`, `ste-80`,
  `project-narrative`, `cbeams-git-commit-messages`) and Stage 2 sub-editing
  (`guardian-style-guide`).

- `ste-80`: Add standalone skill for operational software documentation, runbooks,
  CLI specs, API guides and troubleshooting steps using an 80% implementation
  of ASD-STE100 (Simplified Technical English).
- `on-writing-well`: Add context-aware routing across four writing Surfaces with
  disclosed reference playbooks (`references/longform-prose.md`,
  `references/technical-docs.md`, `references/web-content-design.md` and
  `references/ux-microcopy.md`) blending William Zinsser's *On Writing Well* with
  *Content Design* (Sarah Winters), *Letting Go of the Words* (Janice Redish),
  *Strategic Writing for UX* (Torrey Podmajersky), *Writing Is Designing*
  (Michael J. Metts and Andy Welfle) and *Microcopy: The Complete Guide*
  (Kinneret Yifrah).
- `project-narrative`: Add skill for writing and maintaining evidence-linked
  project narratives (NARRATIVE.md) in human and agent-friendly blog post format.
- `on-writing-well`: Add the 49-pattern AI writing tropes catalogue from
  tropes.fyi as `references/tropes.md`, with a summary checklist in `SKILL.md`.
- `on-writing-well`: Add `update_tropes.py`, a standard-library script that
  reports upstream catalogue changes and refreshes the local copy on request.
  It runs on Windows, macOS and Linux.
- Workflows: Add scheduled weekly GitHub Action to sync Guardian reference
  volumes and open pull requests for upstream changes.
- Workflows: Add scheduled weekly GitHub Action to sync the tropes.fyi
  catalogue and open a pull request for upstream changes. A failed run opens a
  "Tropes sync failed" issue, unless one is already open.
- `guardian-style-guide`: Add Guardian and Observer style guide skill with four
  reference volumes and maintenance sync script.
- `maintainable-css`: Add skill and update `README.md` to include the new
  `maintainable-css` entry and repository structure diagram (see PR #2).

### Changed

- Repository instructions: Wire the two-stage Editorial Pipeline (`## Writing framework`)
  into `AGENTS.md`, routing Stage 1 drafting across `on-writing-well`, `ste-80`,
  `project-narrative`, and `cbeams-git-commit-messages` through the `guardian-style-guide`
  Stage 2 Sub-Editor Gate while preserving existing agent guidelines.

- `cbeams-git-commit-messages`: Structure into an ordered 5-step procedure with
  checkable completion criteria and deduplicate instructions, output formatting
  and quality checks into a unified reference checklist.
- `cbeams-git-commit-messages`: Add Conventional Commits compatibility for
  subject case, length counting, trailer syntax and hand-off to an executor
  skill.
- `guardian-style-guide`: Document role in the Editorial Pipeline as the Stage 2
  Sub-Editor Gate, add checkable completion criteria to every copy-editing step,
  and clarify preservation of spaced en-dashes (` – `) over unspaced em-dashes
  (`—`).
- `maintainable-css`: Rewrite `SKILL.md` around an explicit 4-step procedure with
  completion criteria, the `lowerCamelCase` delimiter grammar, a standalone
  module boundary test and ARIA/state pairing rules. Replace the duplicated
  manual summary with concrete before-and-after patterns in
  `references/maintainable-css-manual.md`.
- `on-writing-well`: Refactor `SKILL.md` using `writing-for-agents` principles
  (explicit 4-step procedure with completion criteria, context intake prompt when
  Surface or Reader Job is ambiguous, Universal Core Zinsser mechanics and
  progressive disclosure to `references/*.md`).
- `on-writing-well`: Replace unicode arrows in the examples with plain prose,
  matching the tropes guidance now included in the skill.
- `project-narrative`: Replace duplicated inline summaries of tropes and
  Guardian style rules in `## Style` with clean context pointers to
  `on-writing-well` and `guardian-style-guide` as single sources of truth.
