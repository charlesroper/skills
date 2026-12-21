# Coding standards

These rules cover judgement calls that repository checks cannot decide. Keep
mechanical rules in tests or CI instead of repeating them here.

## Agent-facing documents

- Apply `writing-for-agents` to skills, `AGENTS.md`, pointed-at docs and
  references an agent loads.
- Keep each meaning in one source of truth. Point to the owner instead of
  copying its rule.
- Give each step a checkable completion criterion.
- State the target behaviour positively. Use a prohibition only for a hard
  guardrail, and pair it with the positive action.

## AI writing pattern reference

- `writing-well` owns AI writing pattern checks during Stage 1.
- `style-guardian` is the sole Stage 2 Sub-Editor Gate. It checks house
  spelling, typography, capitalisation, number formatting and grammar.
- Write adapted rule prose in British English. Preserve US trigger spellings
  in replacement tables and quoted examples.
- Port pattern rules, severity tiers and upstream edit pairs. Leave upstream
  modes, profiles, detector mechanics, evidence and eval material out.
- Keep the upstream MIT notice inside the `writing-well` skill directory.

## Upstream snapshots

- Record the upstream version, commit and snapshot date in
  `writing-well/references/tropes.md`.
- Keep the same version and commit in
  `writing-well/THIRD_PARTY_NOTICES.md`.
- Refresh through `docs/agents/update-tropes.md`. The updater reports changes
  and never edits the adapted reference.
