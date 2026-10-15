# Canon Source Reference Policy

Status: first pass

Purpose: define how canon bible records should point back to the local ten-book corpus without mixing book facts with game adaptation.

## Current Phase

The user's 2026-10-06 scope decision overrides older instructions below about developing gameplay in the same batch: book canon first, game design later. Preserve existing adaptation drafts, but do not add missions, combat/magic mechanics, damage, levels, combos or balancing. Update source-linked book facts and their visual/sensory descriptions only. The later game-design phase must use the completed reference material for decisions and checks.

When a discovery invalidates an old game assumption, record the conflict in the topic's existing notes without redesigning the mechanic now. Existing game drafts are not canon authority, and their counts are not canon completion metrics.

## Core Rule

Every new or re-audited canon claim should be traceable through:

- `claimId`: stable id in `canon_evidence_index_seed.json`.
- `bookId`: spoiler-gated book key.
- `page`: extracted PDF page index used by the local cache.
- `sceneContext`: short description of the source scene.
- `evidenceSummary`: paraphrased support, not a long quote.
- `searchQuery`: phrase that can find the passage again.
- `sourcePath`: corpus JSONL file used by validators.
- `pageTextPath`: optional direct page-cache file for fast human review.

Older claims may only have `sourcePath`. New batches should add `pageTextPath` whenever the page exists in `work/source_cache/malazan_text_pages`.

## Description Quality

The user's further clarification on 2026-10-06: accurate isolated sentences are evidence, not a finished usable profile. Important entries need a connected, source-supported account from which later art, narrative and interaction design can work. Richness means concrete distinctions and context, not invented decoration or longer repetition. Apply this during each substantive topic pass; do not interrupt research to cosmetically rewrite every old record.

For a substantial entry, cover the following where the novels supply evidence:

- **Recognizable identity:** what it is, what makes it distinctive, and what superficially similar thing it must not be confused with.
- **Appearance and sensory presence:** shape, proportions, materials, construction, colours, surfaces, wear, motion, sound, temperature and other described sensations. Separate normal appearance from exceptional manifestations and from a particular observer's perception.
- **Behaviour and use:** who handles or accesses it, what actually happens before/during/after use, what changes in the environment, and which interactions are observed rather than merely proposed.
- **Conditions and limits:** requirements, burdens, hazards, failure, resistance, exceptions and unconfirmed generalizations. Include constructive information first; warnings alone are not a description.
- **State and history:** ownership or access where relevant, altered condition, relative sequence and book-specific knowledge. Later revelations supplement rather than silently overwrite earlier understanding.
- **Human and cultural meaning:** supported reactions, motives, social use and symbolic or philosophical readings, with speaker/narrator/analyst distinguished. A thematic interpretation is not a physical law.
- **Remaining unknowns:** details not established by the reviewed scenes, so later design can identify its freedom without mistaking inventions for canon.

Write readable paragraphs supported by compact scene/state tables when useful. Link each claim-bearing paragraph or table row to its evidence; a bibliography alone is not sufficient. A new corroborating scene should enrich or qualify the relevant paragraph, not merely inflate a reference count. The structured evidence index remains a concise verification layer, not a substitute for the actual description.

Usability review: can a later designer distinguish stable identity, visible/audio cues, interactions, limitations and changing states without reopening every book? Does the entry also identify which details are still unknown or later-book knowledge? Missing evidence must remain explicit, not be filled with generic fantasy assumptions. This is reference preparation, not permission to add game statistics, skill mechanics, invented VFX or mission plans during the canon-only phase.

Canon-facing descriptions should include:

- what the book supports, in enough connected prose to become a later bible profile, not only a terse true sentence;
- physical appearance, material, scale, wear, colour, smell, sound, touch, atmosphere or other sensory details when the source gives them;
- behaviour or use in the scene: who handles it, how it is carried, worn, spoken, feared, traded, hidden, repaired, consumed, invoked or avoided;
- social, cultural, military, religious, economic or personal meaning when the scene supports it;
- limits, costs, risks, contradictions and speaker/observer bias;
- first safe book gate and any later spoiler boundary;
- changes of state over time when the source gives a route, damage, repair, transfer, death, awakening, corruption, forgetting or renaming;
- what the book does not prove yet, including unknowns that must not be silently filled by generic fantasy assumptions.

An evidence claim is not by itself a finished bible entry. A high-value profile should eventually read as a compact, source-linked description of what the thing/person/place/magic feels like in the books: look, use, context, limits, exceptions and unknowns. Do this incrementally for important records first rather than rewriting the whole corpus at once.

Helper batches should therefore avoid bare catalogue prose. A useful finding includes concrete scene detail and uncertainty: not "X is a weapon", but what kind of weapon, in whose hands, in what condition, what it looks or feels like, what action proves its use, and what remains unstated. If the book does not supply a detail, record `unknown` / `not established` instead of inventing.

Game-facing descriptions should stay below a separate `gameAdaptation` field or section and include:

- player-facing use;
- tactical/mechanical hook;
- risk/cost;
- UI rule;
- forbidden flattening.

## Link Discipline

Use local project paths, not web links, for book-derived evidence:

- corpus file example: `work/malazan_corpus/dhg_pages.jsonl`
- page-cache example: `work/source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0744.txt`

When a later audit finds a stronger source, do not overwrite the old anchor unless it was wrong. Add the new anchor and update the confidence/audit note.

## Quote Discipline

Do not store long direct passages from the novels. Store paraphrase, search anchors and local source paths. Short phrases are acceptable only as search anchors.

## Incremental Upgrade Plan

Search all ten books together for each topic batch. Reuse the extracted corpus; do not repeat PDF extraction or rewrite every bible on each pass. Upgrade references during natural work:

1. New claims must use this policy.
2. Re-audited claims should gain `pageTextPath`.
3. High-impact records get richer descriptions first: characters, warrens, items, cultures, missions and spoiler-sensitive identities.
4. Validator support should expand gradually without breaking older valid records.

## Batched Research Workflow

Use the existing search helper for multiple aliases/topics in one pass:

```powershell
python tools/search_malazan_corpus.py 'Imperial Warren' Denul Mockra Meanas Otataral Trygalle --limit 0 --context 140 --output work/malazan_design/research_packets/magic_logistics_next.json
```

The output name must be new, so previous packets remain available. Packets are research candidates, never canon authority. The helper scans every selected book before applying display limits; it reports omitted results and books with zero hits. It normalizes ligatures, apostrophes and whitespace, and finds phrases across page boundaries. Hit-page cache text is compared against the corpus before attaching page links.

1. Search a related batch once, including spelling variants; inspect the per-book counts and any truncation.
2. Read linked pages and enough neighbouring context to identify scene, speaker and qualifications. Check implicit references through additional targeted searches where needed. A zero-hit book does not prove absence.
3. Add or correct the claim and all affected descriptions together. Attach new support to an existing claim where appropriate; create another record only for a materially different or separately gated assertion.
4. Run validators affected by those edits. Re-run the source-cache check only when the corpus changes or a source-integrity concern appears; reserve a complete validator sweep for integration milestones.
5. Update the existing audit log once per completed batch and the progress report at meaningful milestones. Do not create a new bible or validator merely to record that a search happened.

Keep short normalized excerpts only in research packets as reading aids. Canon-facing descriptions remain paraphrases with direct source links. Search speed does not measure interpretation or canon-review speed.

### Keep Each Batch Bounded

- Prioritize findings that change a capability, visual brief, access rule or contradiction. Do not expand an entire character biography during a warren audit.
- Maintain detailed scene interpretation in one topic bible and stable claims in the evidence index. Other bibles link to that section; runtime/catalog fields contain only their necessary constraints.
- Distinguish observed outcome, proposed treatment, character belief and unknown. This catches overclaims without repeatedly reading every related chapter.
- Record unresolved leads in the existing topic backlog. Do not create a new document or validator for every lead, and do not call a whole topic complete after an exact-name search.
- Separate a bounded scene-batch completion from a full canon lock. Reopen checked material when new evidence conflicts, the source changes or a downstream design depends on an unresolved detail.

Further efficiency rule: finish related content, catalog and visual changes as one transaction-sized batch, then validate once and write one short checkpoint. Keep routine progress reports brief. Update overview counts mechanically from the registries at batch boundaries; do not repeatedly rewrite the full roadmap. Source context and counterexample checks remain mandatory.

### Content First Scheduling

Work in two passes within the agreed topic order, not two competing bibles. First establish the source-supported core of each topic, including exceptions that affect gameplay or visuals. Then deepen secondary examples and historical detail from the existing backlog. This does not remove any requested subject or certify the core as exhaustive.

- Finish already-read scenes before opening another broad search. Read neighbouring pages in scene-sized batches, not isolated repeated snippets.
- Use claim IDs and links instead of copying the same explanation into every file. Update downstream fields only when their current meaning becomes wrong, unsafe or incomplete for their actual use.
- Spend review effort first on contradictions, speaker attribution, changing item/character states, spoiler boundaries and exceptions. Repeated support for an unchanged claim needs an added reference, not a rewritten chapter.
- Keep new uncertain findings in the topic's existing open-audit section. Never fill a source gap from memory just to finish faster.
- Run affected structural checks once after the batch, plus regression checks for changed shared tools. No new infrastructure unless an observed recurring task justifies it.
- Report completed content and unresolved work, not repeated plans. Update percentage/time estimates only with new evidence about coverage or measured full-audit throughput; do not infer a speed multiplier from faster search.
