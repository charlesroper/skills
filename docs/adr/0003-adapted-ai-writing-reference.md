# Adapted AI writing pattern reference with on-demand upstream review

The `writing-well` skill needs a current catalogue of AI writing patterns. Its
previous reference copied tropes.fyi, which has no declared licence and had a
slow update cadence. `conorbronsdon/avoid-ai-writing` is MIT licensed and
actively maintained, but its complete skill overlaps with `writing-well` and
`style-guardian` and adds modes, profiles, detector code and a large evidence
corpus.

Keep `writing-well` as the Stage 1 home. Adapt a condensed catalogue from
`avoid-ai-writing` into `writing-well/references/tropes.md`. Port pattern
rules, severity tiers and upstream edit pairs. Leave modes, voice and context
profiles, detector mechanics, evidence and eval material out. `style-guardian`
remains the sole Stage 2 Sub-Editor Gate.

Keep the updater outside the installed skill bundle at
`scripts/update_tropes.py`. It fetches upstream files at the recorded and target
refs, reports changed headings and writes review files to a temporary
directory. It never edits the adapted reference. `docs/agents/update-tropes.md`
gives agents the review and verification procedure.

Ship the upstream MIT notice inside `writing-well/THIRD_PARTY_NOTICES.md` so an
installed skill copy keeps its attribution and relative links resolve.

## Consequences

- Upstream changes require agent review and deliberate adaptation.
- The adapted reference can diverge from upstream wording while preserving its
  rules.
- British English rule prose coexists with US trigger spellings in tables and
  quoted examples.
- Repository tests check standalone bundle links, snapshot metadata and the
  update procedure without network access.
