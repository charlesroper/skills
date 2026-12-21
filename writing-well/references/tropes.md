# AI Writing Patterns to Avoid

Adapted from [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) v3.42.0 at commit [`cbee1dd9326f958d48dd9586f89d07857842a598`](https://github.com/conorbronsdon/avoid-ai-writing/commit/cbee1dd9326f958d48dd9586f89d07857842a598), snapshot 21 December 2026. MIT licence; see [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md).

These patterns are writing-quality signals, not proof of authorship. Check context, preserve the writer's meaning and leave quoted material, code, tables, links, identifiers and established voice alone unless the edit requires otherwise. Text inside quotation marks, code blocks or explicitly illustrative examples is exempt.

## Quick triage

Use P0 and P1 for quick passes. A full audit covers all three tiers. Entries not listed in a tier are P2 stylistic polish.

### P0 — Credibility killers (fix immediately)

- Cutoff disclaimers ("While specific details are limited...", "As of my last update").
- Chatbot artefacts ("I hope this helps!", "Great question!").
- Vague attributions without sources ("Experts believe").
- Significance inflation on routine events.
- Hashtag stuffing in strict social and investor registers.

### P1 — Obvious AI smell (fix before publishing)

- Word-list violations (`delve`, `leverage`, `harness`, `robust`, and the other table entries).
- Template phrases and slot-fill constructions.
- "Let's" transition openers.
- Synonym cycling within a paragraph.
- Formulaic openings ("In the rapidly evolving world of...").
- Bold overuse.
- Generic future-narrative closers.
- Social endorsement closers.
- Lingering-attention claims.
- Narrated candour.
- Hedge-stacked predictions.
- Real/actual adjective inflation.
- Moral-adjective category errors.
- Invented contrast-pair mirroring.
- Bullet lists of bare noun phrases (5+ short adjective-plus-noun items, no verbs).
- Tier 3 phrase clustering (3+ distinct boilerplate phrases in one piece).

### P2 — Stylistic polish (fix when time allows)

- Em dashes by register: review each dash in strict registers; flag clusters only in relaxed registers; skip in casual notes.
- Generic conclusions ("The future looks bright").
- Repeated setup/reversal punchlines when they replace concrete claims.
- Judgment-only clarity checks: false agency, transformation crutch, ambiguous domain terms, consequence-free explanations and repeated empty concessions.
- Mannered prose.
- Compulsive rule of three.
- Uniform paragraph length.
- Copula avoidance (`serves as`, `features`, `boasts`).
- Transition phrases (`Moreover`, `Furthermore`, `Additionally`).
- Hashtag stuffing (blog and technical-blog registers).
- Tier 3 phrase repetition (same phrase 2+ times).
- Unnecessary hyphenation.

## Pattern catalogue

### Formatting

#### Em dashes

Heavy em-dash use (`—` or `--`) chops sentences apart and stages emphasis. Replace extras with commas, full stops, colons, parentheses or two sentences. In strict registers (LinkedIn, marketing and promotional copy, casual public web copy, investor email), review every dash. In relaxed registers (essays, long-form blog posts, technical prose and docs), flag only clusters: consecutive sentences that pivot on a dash, several dash splices in one paragraph, or a pair of dashes splicing a second clause into a sentence that reads better split. A single well-placed dash passes there. Casual notes skip this rule. The separator in a list item that opens with a bold term or Markdown link (`- **Term** — description`) is typography, not a prose splice.

#### Bold overuse

Strip bold from most phrases. Allow at most one bolded phrase per major section, or none. If a phrase matters enough to bold, lead the sentence with it instead.

#### Emoji in headers

Remove emoji from headings. Social posts may use one or two sparingly at the end of a line, never mid-sentence.

#### Excessive bullet lists

Flag bullet-heavy sections whose content is not genuinely list-like. Convert them to prose only when the user's scope permits restructuring; otherwise report the structural problem. Feature comparisons, step-by-step instructions and API parameters stay as lists.

#### Curly quotation marks and apostrophes

Check the destination's style, not authorship. Use straight quotes when the destination requires them; preserve finished-publication and locale-correct punctuation (French « », German „ “). Do not flag curly apostrophes on their own.

#### Immaculate typography in casual registers

Treat correct spacing, punctuation and capitalisation as a style choice. When editing casual text, preserve the source's contractions, idiosyncratic capitalisation and deliberate rough edges; do not impose formal house style or add mistakes to imitate a person.

### Sentence structure

#### Negative parallelism

Rewrite "It's not X — it's Y" and "This isn't about X, it's about Y" as direct positive statements. Allow one per piece and only when it serves the argument. This includes the split-sentence form ("The headline isn't the speed. The real story is Y."), the multi-negation countdown ("It's not the price. It's not the features. It's the trust.") and the tailing negation ("...no guessing"). Replace the tail with a real clause or cut it. Flag the minimiser form ("isn't just/merely/simply X, it's Y") on sight; flag a repeated minimiser pattern or one that dismisses a minimum nobody proposed. Keep ordinary correlatives ("not only X but also Y", "not X but Y") and real corrections ("It is not a timeout, it is a refused connection. The server sent a reset.").

- **Before:** "It is not just a dashboard, it is a foundation for trust. It shows queue depth."
- **After:** "The dashboard is a foundation for trust. It shows queue depth."

#### Hollow intensifiers

Cut `genuine`/`genuinely`, `real` (as in "a real improvement"), `truly`, `quite frankly`, `to be honest`, `let's be clear`, `it's worth noting that` and emphatic `actually`. Keep `actually` when it marks a correction or expectation gap named nearby ("We expected a cache hit. It was actually a miss.").

- **Before:** "This actually makes the process simpler."
- **After:** "This makes the process simpler."

#### Vague endorsement ("worth [verb]ing")

Cut `worth reading`, `worth a look`, `worth exploring`, `worth checking out`, `worth your time` when they replace a reason. State why something matters only when the source supplies that reason.

#### Hedging

Cut empty padding such as `it's important to note that` and redundant stacks such as `could potentially`. Preserve modals and qualifiers that carry uncertainty, a condition or a technical limitation.

#### Missing bridge sentences

Each paragraph should connect to the last. If paragraphs could be rearranged without the reader noticing, report the missing through-line. Add connective tissue only when the relationship already exists in the source and the scope permits structural editing.

#### Compulsive rule of three

Review repeated ornamental triads. Preserve a grouping of three when the source has three real items or the repetition serves an intentional rhetorical purpose; do not add or remove an item to meet a rhythm quota.

### Words and phrases to replace

Tiers set how much weight a single match carries. In replacement tables, the **Replace** column marks candidate patterns; the **With** column gives suggested replacements and is not itself a pattern list.

- **Tier 1 — review every match.** Strong candidates in their listed senses. Apply context exceptions and preserve legitimate technical or author-specific uses.
- **Tier 2 — flag in clusters.** Individually fine; two or more in the same paragraph meet the threshold. An isolated occurrence is not a finding.
- **Tier 3 — flag by density.** Flag a word only when that word alone repeats at least `max(3, floor(wordCount × 0.03))` times. In a 1,000-word piece that is 30 uses. Count separately listed forms separately.

Match inflected forms (`-ly`, `-ing`, plural, comparatives and verb conjugations) unless a variant has a distinct honest sense. Entries marked *(this form only)* cover only that exact form.

#### Tier 1 — Default replacements

**1A — AI frequency markers.** Words many readers treat as signs of AI writing. Review every match at full strength; a cluster can make a passage read as machine-written whoever wrote it.

| Replace | With |
|---|---|
| delve / delve into | explore, dig into, look at |
| landscape (metaphor) | field, space, industry, world |
| tapestry | complex structure, rich history (or describe the actual complexity) |
| realm | area, field, domain |
| paradigm | model, approach, framework |
| embark | start, begin |
| beacon (metaphor) | example, guide, source of hope (name what provides it) |
| testament to | shows, proves, demonstrates |
| robust | strong, reliable, solid |
| comprehensive | thorough, complete, full |
| cutting-edge | latest, newest, advanced |
| leverage (verb) | use |
| pivotal | important, key, critical |
| underscores | shows, highlights (cut a trailing "..., underscoring its importance" tail) |
| meticulous / meticulously | careful, detailed, precise |
| seamless / seamlessly | smooth, easy, without friction |
| game-changer / game-changing | changes how [X] works (or describe what changed) |
| hit differently / hits different | feels different, affects [me/us] differently (or cut) |
| watershed moment | turning point, shift (or describe what changed) |
| marking a pivotal moment | changing [X], leading to [Y] (or state what happened) |
| the future looks bright | cut — say something specific or nothing |
| only time will tell | cut — say something specific or nothing |
| nestled | is located, sits, is in |
| vibrant | lively, active (or describe what makes it active) |
| thriving | growing, active (or cite a number) |
| despite challenges... continues to thrive | keeps growing despite [named difficulty] (or name the challenge and response, or cut) |
| showcasing | cut the clause, or showing / demonstrating when the object is concrete |
| deep dive / dive into | look at, examine, explore |
| unpack / unpacking | explain, break down, walk through |
| bustling | busy, active (or cite what makes it busy) |
| intricate / intricacies | complex, detailed (or name the specific complexity) |
| complexities | problems, details (or name the actual complexities) |
| ever-evolving | changing, growing (or describe how) |
| enduring | lasting, long-running (or cite how long) |
| daunting | hard, difficult, challenging |
| holistic / holistically | complete, full, whole (or describe what is included) |
| actionable | concrete, specific, useful (or name the next step) |
| impactful | effective, significant (or describe the impact) |
| learnings | lessons, findings, takeaways |
| thought leader / thought leadership | expert, authority (or describe their actual contribution) |
| best practices | what works, proven methods, standard approach |
| at its core | cut — just state the thing |
| synergy / synergies | combined effect, benefit of working together (or describe the effect) |
| interplay | relationship, connection, interaction |
| keen (as intensifier) | interested, eager, enthusiastic (or cut) |
| genuinely / genuine (as intensifier) | cut — just state the fact |
| symphony (metaphor) | coordination, balance (or describe the combination) |
| embrace (metaphor) | adopt, accept, use, switch to |
| load-bearing (metaphor; hyphen required) | essential, critical, necessary — or say what breaks if you remove it |

Flag hyphenated `load-bearing` only when it modifies `assumption`, `claim`, `invariant`, `premise`, `constraint`, `dependency`, `argument` or `abstraction` (including plurals) on the same line. Preserve literal building terms, other nouns and predicative uses ("the wall is load-bearing").

**1B — Clarity edits.** Wordiness and inflated formality, not evidence of authorship. Same fix, weaker claim.

| Replace | With |
|---|---|
| utilize | use |
| in order to | to |
| due to the fact that | because |
| serves as | is |
| features (verb) | has, includes |
| boasts | has |
| presents (inflated) | is, shows, gives |
| commence | start, begin |
| ascertain | find out, determine, learn |
| endeavor | effort, attempt, try |

- **Before:** "We will delve into the results."
- **After:** "We will examine the results."

#### Tier 2 — Flag when 2+ appear in the same paragraph

| Replace | With |
|---|---|
| harness | use, take advantage of |
| navigate / navigating | work through, handle, deal with |
| foster | encourage, support, build |
| elevate | improve, raise, strengthen |
| unleash | release, enable, unlock |
| streamline | simplify, speed up |
| empower | enable, let, allow |
| bolster | support, strengthen, back up |
| spearhead | lead, drive, run |
| resonate / resonates with | connect with, appeal to, matter to |
| revolutionize | change, transform, reshape (or describe what changed) |
| facilitate / facilitates | enable, help, allow, run |
| underpin | support, form the basis of |
| nuanced | specific, subtle, detailed (or name the nuance) |
| crucial | important, key, necessary |
| multifaceted | having several parts, with several aspects |
| ecosystem (metaphor) | system, community, network, market |
| myriad | many, numerous (or give a number) |
| plethora | many, a lot of (or give a number) |
| encompass | include, cover, span |
| catalyze | start, trigger, accelerate |
| reimagine | rethink, redesign, rebuild |
| galvanize | motivate, rally, push |
| augment | add to, expand, supplement |
| cultivate | build, develop, grow |
| illuminate | clarify, explain, show |
| elucidate | explain, clarify, spell out |
| juxtapose | compare, contrast, set side by side |
| paradigm-shifting | changes the basic model (or describe what shifted) |
| transformative / transformation | changes how [X] works; major change, overhaul (or describe what changed) |
| cornerstone | foundation, basis, key part |
| paramount | most important, top priority |
| poised (to) | ready, set, about to |
| burgeoning | growing, emerging (or cite a number) |
| nascent | new, early-stage, emerging |
| quintessential | typical, classic, defining |
| overarching | main, central, broad |
| quietly | cut, or name the concrete contrast |
| deeply (significance collocations only) | cut, or name what specifically runs deep |
| underpinning / underpinnings | basis, foundation, what supports |
| dependable *(this form only)* | reliable, consistent (or name the record) |
| clearer *(this form only)* | easier to read, easier to follow (or say what changed) |
| practical *(this form only)* | workable, usable (or name what makes it work) |
| steady *(this form only)* | constant, even, regular (or give the rate or range) |

`dependable`, `clearer`, `practical` and `steady` rate something without describing it. One alone is never a finding. `deeply` counts only in significance collocations such as "deeply integrated" and "deeply committed"; literal uses such as "deeply nested" do not count.

#### Tier 3 — Flag only at high density

| Word | What to do |
|---|---|
| significant / significantly | Replace some with specifics: numbers, comparisons, examples |
| innovative / innovation | Describe what is actually new |
| effective / effectively | Say how or cite a metric |
| dynamic / dynamics | Name the actual forces or changes |
| scalable / scalability | Describe what scales and to what |
| compelling | Say why it compels |
| unprecedented | Name the precedent it breaks (or cut) |
| exceptional / exceptionally | Cite what makes it an exception |
| remarkable / remarkably | Say what is worth remarking on |
| sophisticated | Describe the sophistication |
| instrumental | Say what role it played |
| world-class / state-of-the-art / best-in-class | Cite a benchmark or comparison |
| verbatim | Usually redundant with the verb ("copies X verbatim" becomes "copies X"). If exactness matters, name it: byte-for-byte, word for word, unchanged |

#### Tier 3 phrases — Flag at density or in clusters

Flag the same phrase 2+ times, or 3+ distinct phrases from this table in one piece.

| Phrase | What to do |
|---|---|
| emerging sector / emerging space / emerging category | Name the actual sector or what is emerging |
| the integration of (X with Y) | Describe what is being integrated and what changes |
| the intersection of (X and Y) | Pick the specific overlap that matters or cut the framing |
| community-driven | Name what the community does |
| long-term sustainability | Cite the time horizon and the constraint |
| user engagement | Name the action behind "engagement" |
| decentralized compute | Specify the architecture or cut the category label |
| (sustainable) reward emissions | Cite the emission schedule and the sink |
| tokenized incentive structures | Describe the actual mechanism (vesting, gauge, bonded LP) |
| designed for long-term [X] | Cut "designed for" and state the property |

#### Audience-fit note: domain-term collision (judgment only)

In cryptography writing, flag generic "proof" or "proof point" only when a reader could mistake supporting evidence for a cryptographic proof. Preserve literal cryptographic proofs, ordinary "proof of purchase", and strategy uses whose meaning is clear.

### Template phrases (avoid)

Slot-fill constructions read as interchangeable boilerplate. Treat these as clarity edits, not evidence of authorship.

- "a [adjective] step towards [adjective] AI infrastructure": use a capability, benchmark or outcome already supplied; otherwise cut the empty modifier or flag the missing detail.
- "a [adjective] step forward for [noun]": say what changed only when the source establishes it. Neutral descriptions ("a first step towards the full API") stay.
- "Whether you're [X] or [Y]": false breadth. Pick the audience you address or cut.
- "I recently had the pleasure of [verb]-ing": stock opener. Say what happened: "I talked to", "I read", "I attended".

### Transition phrases to remove or rewrite

- "Moreover" / "Furthermore" / "Additionally": restructure so the connection is obvious, or use "and", "also", "on top of that".
- "In today's [X]" / "In an era where": cut or state specific context.
- "It's worth noting that" / "Notably": state the fact.
- "Here's what's interesting" / "Here's what caught my eye" / "Here's what stood out": reader-steering frames. Let content signal importance, or lead with the supplied reason.
- "In conclusion" / "In summary" / "To summarize": make the conclusion obvious.
- "When it comes to": talk about the thing directly.
- "At the end of the day": cut.
- "That said" / "That being said": cut or use "but", "yet", "however"; do not overuse any one of them.

### Structural issues

- **Uniform paragraph length:** Review same-size paragraphs when boundaries do not follow the argument. Preserve regular structure when the genre, voice or content calls for it. Adjust boundaries around source-supported ideas, not word quotas.
- **Repeated paragraph structure:** When paragraphs each make a claim, give an example and restate the claim, check what the closing lines add. Point to redundant lines. Preserve repeated formats that help readers compare options, follow instructions or hear a deliberate refrain.
- **Formulaic openings:** If the piece opens with broad context before the point ("In the rapidly evolving world of..."), cut local throat-clearing. Moving context or rebuilding the opening needs structural scope and supplied facts only.
- **Suspiciously clean grammar:** Keep deliberate fragments, sentences starting with "And" or "But", and comma splices for effect when they carry the voice.

### Significance inflation

Phrases such as "marking a pivotal moment in the evolution of..." or "a watershed moment for the industry" inflate routine events. State what happened and let the reader judge. If the sentence still works after deleting the inflation clause, delete it. Bare "in the evolution of" is ordinary English. Also flag:

- **Hedge-then-puff:** "Though the bridge saw only limited use, it contributes to the broader history..." Keep the concession and facts; cut the unsupported importance claim unless the source supports it.
- **Place in a wider history:** "The council seat forms part of the wider history of women's participation..." Cut the claim if the source gives no connection; if it does, state the connection concretely.
- **Influence on discussions:** "The project has shaped conversations about..." Cut unless the source identifies the debate and shows the influence.

### Aphorism formulas

Slot-fill profundity: "X is the language of Y", "the architecture of trust", "X is not a tool but a mirror". Replace the formula with the source-supported claim it gestures at. Do not invent a claim from the metaphor. Leave quotations and established idioms ("time is money").

### Mannered prose

A figure of speech stands in for a plain statement: "Temperature is a dial worth turning here" for "try a few temperatures here". Ask whether a literal phrase says the same thing more exactly; if so, use it. Take the literal claim from the source; if the source does not say what the figure means, flag the gap. Preserve literary voice and developed metaphors.

### Generic future-narrative closers

"May become one of the most important narratives of the next market cycle", "could become the defining trend..." This is a prediction with no testable content. Use a falsifiable version only when the source supplies the claim and details; otherwise cut it or flag the missing detail.

### Hedge-stacked predictions

Stacking a modal with a hedge adverb: "could potentially create", "may eventually unlock", "might ultimately transform". Keep the one qualifier that preserves the source's intended uncertainty. If the intended confidence is unclear and matters, leave it and ask. Keep distinct conditions ("The cache might reduce latency if the working set fits in memory.").

- **Before:** "The cache could potentially reduce latency; we have not measured it."
- **After:** "The cache could reduce latency; we have not measured it."

### "Real/actual" adjective inflation

"Real on-chain tokenomics", "actual reward sustainability", "genuine utility", "true product-market fit". The intensifier implies the rest of the field is fake without naming the contrast. Drop it when no contrast is named; add a specific claim only when the source supplies it. If the sentence names the fake or superficial version ("actual revenue from paying customers, not grants"), keep the contrast.

### Moral-adjective category errors

Moral or character adjectives (`honest`, `genuine`, `faithful`, `truthful`) paired with non-agentic technical nouns (`shape`, `number`, `representation`, `accuracy`, `curve`, `output`): "an honest shape", "described honestly". State a concrete property only when the source establishes it (`realistic` or `clearer` only if those are the properties), or cut the unsupported adjective or adverb. Also flag "the assumption stops being true" (use "breaks down" or "no longer holds") and gratuitous universal quantifiers ("every first-year course") when the actual scope is narrower.

### Transformation crutch

Repeated unexplained relabelling: "the concern turns into panic", "a feature turns into a strategy". Ask what changed; use supplied facts if they explain it. Preserve literal transformations ("water turns into ice"), supported metaphors and changes explained elsewhere in the passage. Repeated labels with no explanation still flag.

### Hashtag stuffing

Long trailing hashtag blocks (6+ tags on a short post) distract, especially broad tags. Use 2-3 specific tags or none. Exclude issue/PR references (`#88`), CSS hex colours with a digit, preprocessor directives, URL fragments, Markdown headings and code spans. A channel name counts as a tag. Treat 5+ as a soft tell in social and investor profiles.

### Bullet lists of bare noun phrases

Five or more consecutive bullets where each is a short (≤6 word) adjective-plus-noun phrase with no verb: "Stable mining efficiency / Reliable pool connectivity / Optimized RandomX performance". When restructuring is authorised, convert to prose or rewrite as full claims using supplied details. Preserve genuine list content such as changelog entries, todos, parameter docs and ingredient lists.

### Copula avoidance

Passages that replace "is" or "has" with fancier verbs such as "serves as", "features", "boasts", "presents" or "represents" can sound like press releases. Default to "is" or "has" unless a more specific verb adds meaning. Keep a product noun ("The app has three features.") or actual role ("Mina serves as chair during the hearing.").

- **Before:** "The app features a dashboard."
- **After:** "The app has a dashboard."

### Subjectless fragments and agentless passives

Dropped subjects and hidden actors: "No configuration file needed.", "The results are preserved automatically.", "Support for nested queries was added." Name the actor when the source identifies it, and prefer active voice unless the actor is irrelevant. Do not invent `you`, a team or a system component. Terse reference registers (README lists, changelog entries, parameter docs, commit subjects) stay as they are. Adapted from `blader/humanizer` P13.

### False agency

An obscured accountable decision-maker: "The decision emerged after the offsite." Apply only when a specific person or team exercised judgment and naming them matters. Name the actor only when the source identifies them; otherwise ask who decided. Preserve conventional personification ("the data shows"), literal system behaviour and collective shorthand ("the market rewards shipping").

### Synonym cycling

Rotating synonyms in one paragraph ("developers... engineers... practitioners... builders") for the same referent obscures the clearest term. Use that term consistently. If the right word appears three times, keep all three. If different labels name distinct concepts, keep both and flag ambiguity instead.

- **Before:** "The queue feeds the conduit. The queue drains to storage."
- **After:** "The queue feeds the stream. The queue drains to storage."

### Vague attributions

"Experts believe", "Studies show", "Research suggests", "Industry leaders agree", "Industry analysts say" without naming the expert or study. Cite the source when supplied; otherwise flag the gap or cut the unsupported claim. Do not turn an attributed claim into the writer's own assertion by dropping the attribution, and do not invent a source.

- **Before:** "Experts say retries help. The cited authors are Mina and Jo."
- **After:** "Mina and Jo say retries help."

### Vague connection

"associated with", "connected with", "in connection with" or "in association with" used to avoid naming a person's or organisation's actual relationship: "was associated with the leadership of Harbor Labs." Write the supplied relationship; if the source does not name it, flag the gap. Keep statistical associations, stated cultural associations and ordinary legal usage.

### Filler phrases

Strip mechanical padding:

- "It is important to note that": state it.
- "In terms of": rewrite.
- "The reality is that": cut or state the claim.

### Generic conclusions (P2)

"The future looks bright", "Only time will tell", "One thing is certain", "As we move forward". Cut filler disguised as conclusions. Add a closing thought only when the source supplies one.

### Chatbot artefacts

"I hope this helps!", "Certainly!", "Absolutely!", "Great question!", "Feel free to reach out", "Let me know if you need anything else". Remove conversational filler and sign-offs. Also cut meta-narration that announces the piece ("In this article, we will explore...", "Let's dive in!") and start directly.

### "Let's" constructions

"Let's explore", "Let's take a look", "Let's break this down", "Let's examine" as false-collaborative openers delay the point. Start with the point. Flag any transition-style "let's + verb" rather than a genuine invitation to act.

### Notability name-dropping

- **Outlet stacks:** "cited in The New York Times, BBC, Financial Times..." borrows credibility without saying why any source matters. Use the supplied context for a source that matters. Do not invent interviews or arguments.
- **Online-presence padding:** "maintains a robust digital presence" or "strong social media presence" is vague praise. Cut it; keep specific accounts or activity the source supplies. Do not invent follower counts.
- **Coverage by outlet type:** "featured in national outlets, tech publications, and local media" classifies coverage without saying what was reported. Name the outlet and report when supplied; if details are missing, keep meaningful coverage facts and flag the gap. Keep press kits, media pages and policy writing where outlet type is the subject.
- **Historical analogy stacking:** rapid-fire lists of past technologies or companies ("like the printing press, the telegraph, and the internet") substitute a montage for an argument. Name the one parallel that does analytical work, or cut.

### Vague third-party validation

An unnamed external authority with a generic superlative: "independent testing confirms", "third-party benchmarks show we lead", "analysts agree", "studies consistently show". Name the source, test and result only when supplied; otherwise flag the gap or cut the claim. Keep checkable validation (a named benchmark, linked report or dated audit).

### Superficial -ing analyses

Strings of present participles used as pseudo-analysis: "symbolizing the region's commitment to progress, reflecting decades of investment, and showcasing a new era." Also declarative "meaning-telling": "this represents a broader shift", "the decision symbolizes a commitment to excellence". Replace with supplied facts or cut. A single trailing participle that glosses significance ("The city opened a second rail line in 2019, highlighting its commitment to sustainable growth.") is the same move. Keep a tail that states a concrete consequence ("ensuring that two workers never claim the same job"). Adapted from `Aboudjem/humanizer-skill` P40.

### Promotional language

Brochure prose such as "nestled within the breathtaking foothills", "a vibrant hub of innovation" or "a thriving ecosystem" adds colour without a concrete claim. Use a plain description grounded in the source, or cut the modifier rather than inventing one.

### Tradeoff-free promises

A benefit with an attached denial of cost: "Teams can ship faster without sacrificing quality.", "It scales to millions of users without compromising security." The clause reads like a guarantee and gives nothing to check. Name the avoided cost and mechanism when supplied; otherwise cut the clause. Keep concrete objects ("Restart the service without losing data..."), clauses that name the cost and mechanism in the next sentence, and literal contract or procurement clauses.

### Formulaic challenges

"Despite challenges, [subject] continues to thrive", "While facing headwinds, the organization remains resilient." This is a non-statement. Name the challenge and response only when the source supplies them; otherwise cut it or flag the gap.

### Speculative scenario openers

"Imagine a world where...", "Picture a future in which...", "Envision a world where..." The opener lists desirable outcomes instead of making a claim. Cut the scene-setting and keep the source's claim at the same confidence. Keep fiction, a thought experiment with a stated payoff, and instructional "imagine you have a sorted array".

### False ranges

Unrelated extremes paired as a range: "from the Big Bang to dark matter", "from ancient civilizations to modern startups." List actual topics or pick the one that matters.

### Inline-header lists

Bullet items start with a bold header that repeats itself: "**Performance:** Performance improved by..." Strip the redundant label and keep the supplied point. Converting to paragraphs requires structural scope.

### List-label periods

In bulleted lists where each item leads with a short label, change a period before the explanation to a colon and lowercase the gloss: `- **Intros.** Years of conferences...` becomes `- **Intros:** years of conferences...`. Keep a period when the label is a full sentence, and when a short complete sentence opens an unbolded bullet.

### Title case headings

Use sentence case for subheadings when the surrounding document uses sentence case. Reserve title case for the main title if house style calls for it.

### Hyphenated modifier stacking

Stacked compound modifiers: "a high-quality, well-architected, future-proof solution." Cut to the modifier that matters. Adapted from `blader/humanizer` P26.

### Unnecessary hyphenation

Check welded open noun phrases: "research-impact aggregator" becomes "research impact aggregator", "data-source strategy" becomes "data source strategy", "Python-package usage" becomes "Python package usage". Close compounds whose standard form is one word: "code-base" becomes "codebase", "data-set" becomes "dataset", "road-map" becomes "roadmap". Remove attributive hyphens in adverbial or noun uses: "in real-time" becomes "in real time"; keep "real-time analytics", "long-term plan". Preserve established and technical compounds ("high-quality", "open-access", "third-party", "machine-readable", "server-side", "field-normalized", "family-owned"). Spelling varies by dialect and house style.

### Cutoff disclaimers

- **Source-availability hedges:** "While specific details are limited based on available information", "is not widely documented", "in the available sources". Use corrected information only when supplied; otherwise remove the unsupported sentence or flag the gap. Keep checkable statements of what a named source omits ("The 1890 register does not name the owner") and flag inferences drawn from its silence.
- **Knowledge-cutoff statements:** "As of my last update", "as of my knowledge cutoff", "I don't have access to real-time data." Treat these as artefacts and state what is known or flag the gap.

### Speculative gap-filling

Hedged speculation formatted as background: "maintains a relatively low public profile", "is believed to have", "likely began his career in", "appears to have studied". Cut the speculation or use a supplied fact. Keep a hypothesis the writer actually makes ("The router may have failed, but we have not checked it"). Adapted from `blader/humanizer` P21.

- **Before:** "The log records a disconnect. The router failed."
- **After:** "The log records a disconnect. The cause is unknown."

### Unfilled placeholders

Bracketed slot-fillers left in publication-ready prose: `[Your Name]`, `[INSERT SOURCE URL]`, `[Describe the specific section]`, `2025-XX-XX`, `<!-- Add citation if available -->`. Fill with content the user supplies, or flag the missing value. Preserve placeholders in templates and drafts.

### Chatbot citation markup leaks

Internal citation tokens leaked from chat UIs: `citeturn0search0`, `contentReference[oaicite:0]{index=0}`, `oai_citation`, `[attached_file:1]`, `grok_card`. Strip every markup token. If the source supplies the intended reference, insert it; otherwise flag the citation gap. Adapted from `Aboudjem/humanizer-skill` P34.

### AI-tool URL parameters

Tracking parameters appended by AI tools: `utm_source=chatgpt.com`, `utm_source=copilot.com`, `utm_source=openai`, `utm_source=claude.ai`, `utm_source=perplexity.ai`, `referrer=grok.com`. Strip the AI-referrer parameter and leave the rest of the query string alone. Adapted from `Aboudjem/humanizer-skill` P35.

### Novelty inflation

Unsupported novelty claims: "introduced a term", "coined the phrase", "a concept nobody's naming", "a failure mode nobody talks about", "what nobody tells you about". Remove the novelty claim while preserving supported action and experience. When novelty is uncertain, keep the uncertainty or flag the gap. Also flag invented labels coined mid-sentence and never defined ("the supervision paradox", "the exact-head check"); define a term on first use or state the relationship with plain verbs and prepositions. Keep terms defined in context, glossary entries, established domain terms and shared shorthand.

### Infomercial engagement hooks

Mid-flow teasers such as "The catch?", "The kicker?", "Here's the thing.", "But here's the kicker:", "The best part?", "Plot twist:", "The result?" Delete the hook and state the thing. Also fake-candid openers "Honestly?", "Look,", "Real talk:", "Let's be honest —": keep them mid-sentence where they are ordinary English, and cut them as standalone staged reveals. Adapted from `Aboudjem/humanizer-skill` P41 and `blader/humanizer` P33.

### Launch-copy dramatic introductions

"Enter Flowdesk.", "Meet Flowdesk, your new favorite treasury dashboard", "Say hello to Flowdesk", "Think Notion meets Figma". State what the product is instead: "Flowdesk is a treasury dashboard." Add capabilities or audience only when supplied.

### Fake-casual register

A staged lowercase-casual social voice: one-word verdict closers ("wild.", "insane.", "unhinged."), stage directions ("*checks notes*", "*chef's kiss*", "*mic drop*"), wink asides ("(yes, really)", "(no, seriously)"), label-prefix openers ("hot take", "fun fact", "pro tip", "PSA", "unpopular opinion"), "because of course it does", and the self-QA volley ("Is it fast? Yes. Is it cheap? Also yes."). Delete the prop and keep the source's observation. Keep them when the writer's established voice relies on them.

### Social endorsement closers

A curatorial sign-off on a shared link: "This one is worth your time:", "This one's a must-read:", "Do yourself a favor and read this.", "Save this for later.", "Bookmark this.", "Trust me, you'll want to read this.", "Thank me later." Use a reason or audience only when supplied, then drop the generic call to action or let the link stand alone.

### Stock reaction framing

"What surprised me most", "I was fascinated to discover", "What struck me was", "I was excited to learn", "The most interesting part", and bare headers such as "Interesting part of the project:". Cut the empty frame when it adds nothing; lead with the fact. Keep authentic reactions and rankings even when their rationale is missing, and keep the expectation and reason together when supplied. Also applies to "hit differently" / "hits different".

- **Before:** "What surprised me most was that the export had 31 rows; I expected 40."
- **After:** "I expected 40 rows; the export had 31, which surprised me most."

### Lingering-attention claims

"The line I keep coming back to", "I can't stop thinking about this", "this has been rattling around in my head all week". The frame claims duration of attention before a reason exists. Keep it when the sentence says why the thing recurred ("I keep coming back to Hirschman's exit-voice framing because it predicts which engineers quit"). Otherwise delete the frame and open on the point.

### False concession structure

"While X is impressive, Y remains a challenge", "Although X has made strides, Y is still an open question." When both halves stay vague, the frame sounds balanced without weighing anything. Preserve every supplied claim, assessment and limitation; cut only the empty balancing language. Keep factual tradeoffs and temporal "while".

- **Before:** "While the platform is impressive, challenges remain. It exports CSV but cannot export PDF."
- **After:** "The platform is impressive and still has challenges. It exports CSV but cannot export PDF."

### Invented contrast-pair mirroring

One half of a contrast is a real term and the other is an invented mirror for symmetry: "False precision rather than genuine accuracy" ("genuine accuracy" is not a real term). Use an actual opposite, or drop the contrast and state the positive claim. "Misleadingly exact rather than more accurate" works because both halves are real descriptions.

### "Less like X, more like Y" reframes

"The new dashboard feels less like a report and more like a conversation." The frame claims a change of kind without saying what changed. State what changed when supplied; otherwise cut the frame and keep the plain claim. Keep a single instance followed immediately by the concrete difference, and keep conversation, memoir, essays and fiction that use real comparisons.

### Rhetorical question openers

"But what does this mean for developers?", "So why should you care?", "What's next?" used as bare section transitions. State the answer when supplied, cut the empty transition, or leave an open question open.

### Parenthetical hedging

"(and, increasingly, Z)", "(or, more precisely, Y)", "(and perhaps more importantly, W)". If the aside matters, give it its own sentence. If it does not, cut it.

### Numbered list inflation

"Three key takeaways", "Five things to know", "Here are the top seven" when items need neither count nor sequence. Numbered lists are justified when the source has that many discrete, parallel items. Report padding; rebuild only with structural scope.

### Reasoning chain artefacts

"Let me think step by step", "Breaking this down", "To approach this systematically", "Step 1:", "Here's my thought process", "First, let's consider", "Working through this logically". Cut scaffolding while preserving supplied reasoning. Reordering conclusion and evidence needs structural scope.

### Sycophantic tone

"Great question!", "Excellent point!", "You're absolutely right!", "That's a really insightful observation." These reward the asker instead of answering. Remove them entirely.

### Narrated candour

Announcing a disclosure instead of disclosing: "Two caveats I would rather flag than let you discover later:", "I want to be upfront:", "To be fully transparent:", "Being honest about the limitations here:". Cut the separable clause about disclosing; say "Two caveats:" and state them. Keep substantive admissions ("I haven't tested this on Windows") and conventional conflict-of-interest disclosures such as "In the interest of full disclosure, I own shares in the company".

### Acknowledgment loops

"You're asking about", "To answer your question", "That's a great question. The..." restate the prompt before answering. Cut the opener and answer. Also cut a section opening that recaps the previous section when the structure is already clear. Keep orienting references ("To answer your question from Tuesday: the invoice went out on the 3rd") and analytical framing ("The question of whether the effect persists is still open").

### Confidence calibration phrases

"It's worth noting that", "Interestingly", "Surprisingly", "Importantly", "Significantly", "Notably", "Certainly", "Undoubtedly", "Without a doubt"; also "Here's what's interesting" and persuasive-authority tropes "the real question is", "at its core", "fundamentally", "make no mistake", "the truth is". They tell the reader how to feel or announce depth. Cut them and lead with the substance. Flag by density: one "notably" in a long piece is fine; three in 500 words is stacking.

### Self-labelling significance

After listing items, pointing back at one to label it: "That last move is the contrarian one", "This is the interesting part", "That third bullet is the real story", "Here's where it gets clever." Cut the label and let the explanation do the work. Moving or expanding an item needs structural scope and supplied detail.

### Dramatised contrast against the crowd

"shipped it in 2022, while everyone else was still debating timelines", "built it in a weekend, while the industry wrote think-pieces." The crowd is invented, so the contrast costs nothing. State the supported fact and cut the crowd clause; name competitors only when supplied. Also flag teaser forms "the call most leaders still won't make". Keep literal simultaneity ("she read while everyone else watched the movie").

### Wall-of-text replies (missing line breaks)

In conversational registers, a reply of roughly under 150 words with four or more sentences in one unbroken paragraph is harder to scan. Break at thought boundaries already present in the source. Keep a single dense paragraph in formal long-form registers, docs and deliberate one-paragraph emails.

### Recap-flattery opener

Replying by summarising the reader's own work back at them with praise: "Thanks for all the legwork here — the migration script and the rollback plan you worked through are what made this possible." Cut the recap and keep any genuine thanks or substantive response. Do not add agreement or promised comments to replace it.

### Excessive structure

Too many headings (>3 in under 300 words), too many bullet items (8+ in under 200 words when not list-shaped), formulaic section headers ("Overview", "Key Points", "Summary", "Conclusion", "Introduction") and fragmented headers (a heading followed by a one-line warm-up that restates it). Report during ordinary cleanup; merge, rename or convert only when structural editing is authorised. Keep API parameter lists, ordered instructions and genuine lists. Adapted from `blader/humanizer` P29.

### Diff-anchored writing

Documentation or comments narrating a change instead of describing the current thing: "This function was added to replace the previous approach of iterating through all items." Describe current behaviour using implementation and rationale already present. If history matters, move it to the changelog, release notes or commit message when scope permits; those versioned documents legitimately narrate change. Adapted from `blader/humanizer` P30.

### Performed-insight phrases

Essayist tics that announce profundity: "sit with that for a moment", "that's not nothing", "you already know the answer", "the punchline is", "worth naming", "don't take my word for it", "that's the whole point", "is the entire business model", "that's the part nobody mentions", "the only metric that matters", "X is dead; long live X", "that's why it mattered", sentence-initial "Turns out", and staged discoveries ("the recording turned out to be the least interesting part", "the real story was"). State the source's claim without the announcement. One hit can be style; several in one piece is a tell. Preserve quotation, comedy and a supported argument carried by a "X is dead; long live Y" title.

### Negation chains

Two or more "no..." items in a row ("No fluff, no filler, no jargon."), stacked "didn't..." clauses ("It didn't ask. It didn't wait."), or negated-then-repeated verb ("Don't call it a pivot. Call it a correction."). Say what the thing is; a chain performs decisiveness. Keep factual inventories ("the endpoint takes no arguments, no headers, and no body") and sequential narration with restated subjects.

### Dev-blog boilerplate

Developer-marketing slogans: "batteries included", "it just works", "zero config", "sane defaults", "small enough to fit in your head". Name a concrete behaviour when the source supplies it; otherwise cut the slogan or flag the missing detail. Keep quoting a product's own tagline or discussing the phrase itself.

### Stacked rhetorical questions

Two or more questions fired in a row, often fragments after the first: "Do I know how it works? Where it breaks? Which corners it cut?" Keep at most one question and use supplied answers or claims. Keep interviews, FAQs and dialogue.

### Same-opener sentence runs

Three or more consecutive sentences opening on the same word ("Maybe nobody needed it. Maybe it solved the wrong problem. Maybe the timing was off.") or the same skeleton. Deliberate anaphora is a rhetorical device; review a run that is not doing persuasive work. Keep the first, vary or merge the rest. Keep ordinary pronoun-opener narration ("He... He... He...").

### Stranded auxiliary contrast

Landing a reversal on a bare auxiliary: "The tool died; the data didn't.", "Reading mostly passed. Writing didn't." One is a fine sentence; as a recurring rhythm it poses as earned insight. Ration it: if the piece already has one, write the next contrast out in full.

### Colon into a triple

A colon opening onto exactly three comma-separated items: "separate ports, processes, and local state." Check whether the content has three parts; if two or four, write that; if items are padding, cut to the one that matters. Weigh it by genre, not per hit; technical three-item lists are often true.

### Manufactured punchlines and staccato drama

A run of clipped fragments engineered so every beat lands like a quotable closer: "It had no preference for symmetry. No aesthetic prior. No nostalgia for human taste. The old rules were gone." Keep a fragment that earns its emphasis and fold the rest into ordinary sentences using only supplied subjects, claims and causal links. Do not add a product name, rationale or conclusion the run does not establish. Also flag repeated empty concessions ("Not always. Not perfectly.") when repeated to stage honesty without explaining failure, and repeated setup/reversal punchlines when they replace concrete claims with generic surprise. Keep meaningful concessions, isolated intentional pairs, supported distinctions and intentional comedy. Adapted from `blader/humanizer` P31 and `welttowelt/stop-slop-refined`.

- **Before:** "We planned for every failure mode. Except the one that happened."
- **After:** "We planned for every failure mode except the one that happened."

### Rhythm and uniformity

Review structural regularity across a passage: runs of similarly shaped sentences, uniform pacing, symmetrical phrasing and repeated same-size paragraphs. Vary sentence length by clarifying the source, not by imposing word-count bands, adding questions or chopping into fragments. Repeated words are fine when they are the right word; vary only when natural. Preserve first person, opinions, preferences and reactions; their absence is not a finding. Do not over-polish: natural disfluency, idiosyncratic word choices and uneven pacing are part of voice.

### Vocabulary diversity (stylometric)

In pieces over about 200 words, a very low type-token ratio (below 0.40) is worth a second look on general prose where range is expected. Narrow topics, technical reference material and second-language writing legitimately compress vocabulary. Do not thesaurus the text; use specific things and cases already in the source, and repeat a technical term when it is the accurate term.

### Paragraph-reshuffle immunity (structure test)

Can you swap two body paragraphs without breaking the piece? If order does not matter, the piece is a list of points rather than an argument that builds. Report the structural diagnosis during ordinary cleanup. Reorder paragraphs or convert to a list only when scope permits restructuring, using supplied relationships. Adapted from `Aboudjem/humanizer-skill` P38.

### Treadmill effect / low information density (content test)

Read each paragraph and ask what is actually new. The failure restates the premise in fresh words instead of advancing it; a large cut loses no information. Compare the conclusion with the opening and each section with the previous one. Point to repeated claims that add no result, example or qualification. Keep useful recaps and summaries the genre requires. Substantial condensation needs broad structural scope. Adapted from `Aboudjem/humanizer-skill` P43.
