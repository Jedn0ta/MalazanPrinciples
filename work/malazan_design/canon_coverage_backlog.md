# Canon Coverage Backlog - What Still Needs Recording

Working backlog for the Malazan canon/game bible set.

Current sequencing and progress: [Stav a plan bible Malazu](STAV_A_PLAN.md). The create-file lists below are historical gap notes; several named files now exist. Use the current index and inspect content before treating a historical item as absent or complete. The user's current order is points 3-8, then characters and full spoiler integration; validation continues throughout.

Purpose:

- track major knowledge areas not yet covered deeply enough
- prevent missing-world-detail problems when writing NPCs, quests, items, maps, dialogue and mechanics
- keep future work canon-first and spoiler-gated

Rule:

- Each topic needs `KNIHY / KANON` before `HRA / ADAPTACE`.
- Each topic needs book gates and spoiler-safe fallbacks.
- Anything not checked in the corpus stays `needs-audit`.
- This backlog is not proof of canon; it is a work queue.

## Highest Priority Missing Bibles

### 1. Evidence And Citation Map

KNIHY / KANON

Need a source-evidence index that maps claims to book, page/context and confidence.

Why it matters:

- prevents memory-based canon drift
- lets us upgrade entries from `needs-audit` to `scene-audited`
- makes fan-level review possible

---

HRA / ADAPTACE

Create:

- `canon_evidence_index_seed.json`
- fields: `claimId`, `entityId`, `bookId`, `sceneContext`, `summary`, `confidence`, `spoilerGate`, `linkedFiles`

### 2. Book-By-Book Event And Scene Timeline

KNIHY / KANON

Need a precise timeline by book, not just broad eras.

Track:

- chapter/scene sequence
- who knows what when
- deaths, identity shifts, faction changes
- first reveals of places, warrens, gods, titles and items
- Darujhistan/Pale sequence in `gotm`

---

HRA / ADAPTACE

Create:

- `book_event_timeline_seed.json`
- `sceneGateId` values for mission text, character states and codex unlocks

### 3. Everyday Life, Law, Class And Religion

KNIHY / KANON

Need social texture for NPC writing.

Track:

- family, servants, nobles, merchants, soldiers, priests, beggars, criminals
- law, punishment, bribery, courts, guild enforcement
- religious practice, cults, temples, taboos
- food, clothing, housing, taverns, markets, festivals, public rituals
- class speech and social gestures

---

HRA / ADAPTACE

Create:

- `everyday_life_law_class_religion_bible.md`
- NPC archetype seeds for Darujhistan, Seven Cities, Letheras and Malazan army camps

### 4. Quest And Mission Adaptation Rules

KNIHY / KANON

Need rules for turning book situations into playable missions without contradicting book events.

Track:

- what can be interactive
- what must remain fixed
- what can be optional
- what can be alternate-path without changing canon outcome
- when the player is witnessing, assisting, delaying, escaping or interpreting events

---

HRA / ADAPTACE

Create:

- `quest_and_mission_adaptation_bible.md`
- mission templates: covert entry, siege, pursuit, social infiltration, witness scene, extraction, survival, ritual pressure

### 5. Name Generation And Naming Rules

KNIHY / KANON

Need safe rules for new NPC names.

Track:

- Malazan imperial names
- Daru names
- Seven Cities names
- Tiste names
- Letherii names
- Barghast, Wickan, Fenn, Seguleh, Moranth, Jaghut, Imass
- titles vs names vs aliases

---

HRA / ADAPTACE

Create:

- `name_generation_rules_bible.md`
- `npc_name_pool_seed.json`
- forbidden rule: no random apostrophe "fantasy" names

## Major World Systems Still Thin

### Economy, Currency And Trade

KNIHY / KANON

Need book-grounded economy notes:

- coins, payment, debt, bribes
- trade goods, caravan routes, sea routes
- taxes, noble wealth, mercenary pay, army supply
- Lether debt economy as a separate later system

---

HRA / ADAPTACE

Use for:

- shop prices
- bribes
- quest rewards
- theft targets
- equipment scarcity

### Military Logistics, Ranks And Chain Of Command

KNIHY / KANON

Existing warfare notes need deeper logistics.

Track:

- ranks and command forms
- squads, marines, heavies, sappers, mages, officers
- army camp life
- supply, rations, marching, siege equipment
- morale, desertion, veterans, mustering

---

HRA / ADAPTACE

Use for:

- unit AI
- rank dialogue
- camp hubs
- squad management
- morale and exhaustion systems

### Medicine, Wounds, Healing And Death

KNIHY / KANON

Need separate treatment of:

- mundane wounds
- healer limits
- warren healing
- infection, exhaustion, scars, old injuries
- death rites, burial, ghosts and Hood-related language

---

HRA / ADAPTACE

Use for:

- injury states
- healing limits
- long-term wounds
- revive restrictions
- Mallet and healer skill design

### Materials, Craft, Architecture And Visual Culture

KNIHY / KANON

Need deeper visual object bible:

- masonry, wood, bronze/iron/steel, armor, weapons
- Darujhistan houses, roofs, streets, wells, courtyards
- Malazan army gear
- Seven Cities desert buildings
- Letheras urban material culture
- ancient ruins and elder inscriptions

---

HRA / ADAPTACE

Use for:

- level editor assets
- tile palettes
- item art
- destructible object rules
- faction visual identity

### Ships, Roads, Travel And Geography In Motion

KNIHY / KANON

Need travel systems:

- roads, caravans, ships, ports
- river crossings, desert routes, mountain passes
- magical travel vs mundane travel
- how distance affects campaign structure

---

HRA / ADAPTACE

Use for:

- world map
- travel time
- ambushes
- fatigue
- supply and encounter pacing

## Magic And Metaphysics Still Needing Deep Passes

### Warren Cost, Residue And Detection

KNIHY / KANON

Need exact treatment of:

- what casting feels like
- who can detect it
- residue, smell, pressure, attention
- interaction with otataral
- interaction with Moranth munitions
- danger of using power in public

---

HRA / ADAPTACE

Use for:

- stealth casting
- spell risk
- anti-magic zones
- mage AI
- Quick Ben/Test Ben limits

### Deck, Tiles, Holds, Prophecy And Dreams

KNIHY / KANON

Need a focused fate/divination bible:

- Deck readings
- Tiles
- Holds vs Warrens
- dreams
- prophecy ambiguity
- false certainty
- Kruppe, Tattersail, Paran, Letherii contexts

---

HRA / ADAPTACE

Use for:

- probability events
- omen UI
- Kruppe mechanics
- card/Deck-based quest hints
- spoiler-safe foreshadowing

### Ascendance, Gods, Souls And Afterlife Rules

KNIHY / KANON

Existing god bible needs deeper mechanics:

- Ascendants vs gods vs elder gods
- worship, power, debt, bargains
- souls, Hood, ghosts, possession
- Azath, Finnest, Dragnipur-like exceptions

---

HRA / ADAPTACE

Use for:

- tier scaling
- resurrection limits
- boss/scenario rules
- divine skills after ascendance

## Character/NPC Systems Missing

### All-Series Character State Expansion

KNIHY / KANON

Need records for all major characters across all ten books.

Fields:

- names/aliases by book
- visual state by era
- faction by era
- knowledge by era
- relationships
- death/survival/ascendance gates
- speech profile
- power tier

---

HRA / ADAPTACE

Use for:

- party availability
- codex filtering
- portrait state
- skill unlocks
- spoiler-safe UI

### NPC Archetypes By Place

KNIHY / KANON

Need place-specific NPC archetypes:

- Darujhistan guard, servant, noble, thief, assassin, merchant, mage
- Malazan soldier, sapper, marine, officer, healer, cadre mage
- Seven Cities rebel, priest, trader, desert guide, refugee, imperial occupier
- Letherii bureaucrat, creditor, Indebted, merchant, soldier

---

HRA / ADAPTACE

Use for:

- procedural NPC dialogue
- quest givers
- patrols
- social stealth
- city hubs

### Relationships, Loyalties And Emotional Arcs

KNIHY / KANON

Need a spoiler-gated relationship graph.

Track:

- trust
- rivalry
- command duty
- family
- romance
- betrayal
- patronage
- debts
- grief

---

HRA / ADAPTACE

Use for:

- companion banter
- combo skills
- morale
- loyalty missions
- party conflict

## Creature, Ecology And Environment Gaps

### Bestiary Deep Audit

KNIHY / KANON

Existing ecology bible is broad. Need creature sheets:

- K'Chain Che'Malle variants
- Hounds
- D'ivers and Soletaken cases
- demons
- Jaghut/T'lan Imass edge cases
- mundane regional animals

---

HRA / ADAPTACE

Use for:

- enemy size/footprint
- movement style
- AI
- weakness/resistance
- animation rules

### Weather, Light, Terrain And Hazards

KNIHY / KANON

Need environmental rules:

- desert heat
- rain, mud, cold, snow
- city gaslight/shadow
- ruins, warrens, pressure zones
- sea storms

---

HRA / ADAPTACE

Use for:

- visibility
- stealth
- fatigue
- elevation
- spell interaction
- level palette

## UI, Localization And Player-Facing Codex Gaps

### Czech Localization Policy

KNIHY / KANON

Need official-translation audit before locking Czech terms.

Track:

- which English terms stay original
- which Czech terms are accepted
- aliases by book
- title forms and capitalization

---

HRA / ADAPTACE

Use for:

- UI labels
- codex
- subtitles
- item names
- skill names

### Codex Structure

KNIHY / KANON

Need a spoiler-safe knowledge architecture:

- premise-safe entries
- book-safe entries
- later commentary
- full spoiler commentary

---

HRA / ADAPTACE

Create:

- `codex_schema_seed.json`
- `codex_entry_seed_gotm.json`
- must use book-spine selector

## Recommended Next Order

1. `canon_evidence_index_seed.json`
2. `book_event_timeline_seed.json`
3. `everyday_life_law_class_religion_bible.md`
4. `quest_and_mission_adaptation_bible.md`
5. `name_generation_rules_bible.md`
6. `npc_archetypes_darujhistan_seed.json`
7. `medicine_wounds_healing_death_bible.md`
8. `warren_cost_residue_detection_bible.md`
9. `deck_tiles_prophecy_dreams_bible.md`
10. `codex_schema_seed.json`

## Current Priority Judgment

The biggest structural gap is evidence tracking.

Reason:

- We now have many good first-pass bibles.
- The next quality jump is not more invention.
- The next quality jump is connecting claims to book evidence, scene gates and audit status.

Until that exists, all new text should remain `doc-crosschecked` or `corpus-sampled`, not `locked`.
