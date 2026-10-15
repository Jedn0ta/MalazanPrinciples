# Character Audit Closure: Remaining 111 Queue Records

Internal spoiler-controlled audit summary. Character outcomes and late identities stay in the linked JSON and are never repeated in ordinary status communication.

Status: structurally complete at bounded conservative source-audit scope, 2026-10-08; content-depth upgrades in progress from 2026-10-09.

## Result

- 111 previously open queue records processed in one continuous closure run.
- 104 individual-character records, three duplicate aliases, one non-canon prototype variant, one dual-name identity route and two collective/non-individual records.
- 812 selected direct page-neighbourhood anchors across the supplied ten-book cache.
- All 15 mandatory audit fields exist for every record and carry confidence, evidence IDs and a spoiler gate.
- Unsupported appearance, voice, relationship or final-state detail is explicitly recorded as unknown or scene-local rather than inferred.
- The master queue now contains 121 total records: ten earlier GotM scene-audited records, 111 records closed by this pass and zero open rows.

## Authority And Limits

The canonical machine-readable conservative result is `character_audit_all_remaining_closure.json`. It stores the selected scene excerpts internally so each evidence ID can be checked without treating the older source-hit matrix as proof. The matrix remains retrieval data only. Where a later scene-audited dossier exists, that dossier supersedes the generic field prose without deleting the conservative evidence record.

This closure is intentionally conservative. Exact-name attestation establishes a book/scene boundary, not a complete physical description, permanent allegiance, relationship, death, transformation or ascendance. Where a previously scene-audited named route exists, the record reconciles it; elsewhere the state route records attested book states and explicitly refuses a stronger conclusion. An unknown is a completed audit result, not permission to invent lore.

## Content-Depth Upgrade Ledger

- `character_audit_major_cross_series_batch_01.md` supersedes generic field prose for Anomander Rake, Icarium, Karsa Orlong and Beak with connected, source-linked dossiers across the audited book scenes.
- `character_audit_major_cross_series_batch_02.md` does the same for Tavore Paran, Tehol Beddict, Quick Ben and Fiddler.
- `character_audit_major_cross_series_batch_03.md` adds Bugg/Mael and Traveller/Dassem; the Bugg/Mael identity dossier is linked from both conservative queue records.
- `character_audit_major_cross_series_batch_04.md` adds Mappo Runt, Trull Sengar and Kallor.
- `character_audit_major_cross_series_batch_05.md` adds Kalam Mekhar, Dujek Onearm, Coltaine, Duiker, Hedge and Mallet with direct cross-book state, voice, visual and terminal-state checks.
- `character_audit_major_cross_series_batch_06.md` adds Apsalar/Sorry, Crokus/Cutter, Tool, Tayschrenn and Caladan Brood to the closure links and also supplies a standalone dossier for Onrack, who is absent from the 111-record queue.
- `character_audit_major_cross_series_batch_09a.md` adds Trotts, Antsy, Stormy, Gesler, Cuttle and Keneb, separating veteran reputation from witnessed action, dated ranks from later sacred offices, and near-Ascendant resilience from proven ascendance.
- `character_audit_major_cross_series_batch_10a.md` adds Bult, Smiles, Spindle, Sinn, Tarr and Grub, keeping witnessed present state separate from legend, viewpoint judgement and prophecy.
- `character_audit_major_cross_series_batch_11a.md` adds Hood, the Crippled God/Kaminsod, Baudin, Bluepearl, Coll and Kulp, separating divine office, manifestation/body, soul-state, worship, post-death service and mortal biography.
- `character_audit_major_cross_series_batch_11b.md` adds Murillio, High Fist Pormqual, Sormo E'nath, Brukhalian, Iron Bars and Nether, with rank, faith, Wickan soul-work and ordinary-versus-exceptional bodily states kept book-gated.
- `character_audit_major_cross_series_batch_11c.md` adds Nil, Pearl, Samar Dev, Skulldeath/Tribole Futan, Turban Orr and Badalle, separating alias, institutional role, witnessed skill, poetic voice and late survival state.
- `character_audit_major_cross_series_batch_12a.md`, `12b.md` and `12c.md` add the final fourteen actual characters: Adjunct Lorn, Fear Sengar, Gamet, Spinnock Durav, Truth, Bauchelain, Endest Silann, Karnadas, Karos Invictad, Korbal Broach, List, Nethpara, Serrat and Squint.
- `character_audit_entity_dispositions_final.md` resolves the final six non-character rows as three aliases, one non-canon prototype and two collectives, each with a canonical destination and misuse lock rather than a fabricated person-profile.
- These upgrades do not convert unaudited intervals into canon. The dossiers state their remaining route and visual gaps explicitly.
- All 111 records now link to their correct deep authority: 105 actual character rows have scene-audited content upgrades and six non-character rows have final entity-disposition audits. The 105 character rows represent 104 closure-profile dossiers because Bugg and Mael retain separate queue IDs for one gated identity dossier; Onrack's additional standalone profile restores the authored cross-series profile total to 105 without inventing a 112th closure row.

## Alias And Entity Dispositions

- `lorn` resolves to `adjunct_lorn`.
- `tavore` resolves to `tavore_paran`.
- `leoman` resolves to `leoman_of_the_flails`.
- `quick_ben_test_ben` is a non-canon prototype view of `quick_ben`, not another book character.
- `traveller_dassem` remains one deliberately book-gated dual-name identity route.
- `adjuncts_army_marines` is routed to military-unit design rather than counted as a person.
- `hounds_of_shadow` remains a named collective; individuals must not be collapsed into one interchangeable character.

## Validation Contract

`tools/remaining_character_audit_validator.py` checks the exact 111-record count, unique IDs, all mandatory fields, required confidence/gate keys, evidence-ID integrity, direct source-file existence, alias presence on each cited page and a zero-open-row queue. `tools/build_character_audit_queue.py` preserves both earlier scene-audited and new closed statuses during regeneration.

## Deferred Production Work

Game statistics, abilities, final portraits, animation sheets, UI wiring and Czech dialogue remain separate production phases. No closure row remains represented only by generic attestation prose: every actual character has a deeper dossier and every non-character row has a typed final disposition. Canonical unknowns recorded inside those dossiers remain limits, not unfinished licence to invent. Any positive design detail must respect the recorded book gates and explicit unknowns.
