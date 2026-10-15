# Deck, Tiles, Prophecy And Dreams Bible - Canon First

Canon-facing and game-facing bounded audit for the Deck of Dragons, Tiles/Holds/Cedance, prophetic dreams, omens, symbolic knowledge and spoiler-safe divination. Physical media and selected operations are scene-checked; the complete card-role registry and origin cosmology remain open.

Purpose:

- prevent the Deck from becoming a normal tarot minigame
- prevent Tiles/Holds/Cedance from becoming a renamed Deck
- define how dreams, visions, readings and omens can inform gameplay without spoiling later books
- keep prophecy partial, symbolic, dangerous and interpretable
- separate book facts from game systems
- provide a safe basis for codex, quest hints, Deck UI and future campaign events

Rule:

- **KNIHY / KANON** records book-established or cautious synthesis.
- **HRA / ADAPTACE** translates that into rules.
- A reading is not an omniscient quest log.
- A dream is not automatically true, literal or safe.
- The selected read-through book controls what a reading is allowed to clarify.
- If a future event is only safe later, the UI must show symbol, omen or fallback text rather than explicit truth.

Related files:

- `gods_ascendants_deck_canon_bible.md`
- `magic_warrens_users_canon_bible.md`
- `spoiler_era_policy_bible.md`
- `spoiler_schema_seed.json`
- `book_event_timeline_seed.json`
- `canon_evidence_index_seed.json`
- `narrative_voice_quality_bible.md`
- `dialogue_style_guide_bible.md`
- `quest_and_mission_adaptation_bible.md`

## Core Principle

KNIHY / KANON

Confidence: `supported`

Evidence anchors:

- `bh`: repeated references to the Deck of Dragons and the Master of the Deck show that the Deck has cosmic and political force, not only card symbolism.
- `mt`, `dod`: Cedance, Tiles and Holds appear in Letherii/older-system contexts and must remain distinct from the Deck.
- Existing spoiler policy establishes that later-book truths must not leak through UI, quests, names, tooltips or codex entries.

What the books establish:

- The Deck of Dragons reflects, reveals and sometimes pressures High Houses, gods, Ascendants and roles.
- The Deck is not just a fortune-telling prop.
- The Master of the Deck is an office with frightening leverage, but not omniscience.
- Tiles/Holds/Cedance belong to older or parallel metaphysical systems, especially in Letherii context.
- Dreams, omens and visions can carry power or warning, but they are often symbolic, partial, manipulative or misread.
- Prophecy can be true without being complete.
- Characters often interpret patterns under uncertainty.

Do not contradict:

- Do not turn Deck readings into exact spoilers.
- Do not make every dream prophetic.
- Do not make Tiles/Holds a cosmetic Deck reskin.
- Do not expose future deaths, aliases, god roles or ascendant states through card labels.
- Do not give normal party members reliable divine omniscience.
- Do not use later-book Deck/Hold knowledge in GotM-era UI unless the player spoiler setting allows commentary.

Unknowns / audit notes:

- Need scene-level table for all GotM Deck/Oponn/Crokus readings and interventions.
- Need full Paran/Master of the Deck audit from `moi`, `bh` and later books.
- The bounded Letherii Tiles/Holds/Cedance audit is complete in `magic_warrens_users_canon_bible.md`; the complete role registry and origin cosmology remain open.
- Need Kruppe dream/aura/Eel-adjacent dream logic audit.

---

HRA / ADAPTACE

Use divination as:

- symbolic warning
- mission modifier
- campaign pressure
- codex hint
- optional spoiler-safe commentary
- rare character-specific power

Do not use divination as:

- exact objective list
- guaranteed future calendar
- lore dump
- normal combat spell
- spoiler bypass

## Deck Of Dragons

KNIHY / KANON

Confidence: `scene-audited` for the bounded `mt`, `rg` and `dod` scenes summarized below.

Primary book context:

- `bh`: Deck of Dragons references cluster around Paran, divine war, readings and pantheon pressure.
- `bh`: Master of the Deck references cluster around Paran's dangerous office.
- Earlier books establish the Deck as present before the later full political weight is explained.

What the books establish:

- The Deck can speak through cards, roles and Houses.
- It can reveal relations among gods, Ascendants and powers, but interpretation still matters.
- New or changed roles can matter.
- The Deck can become dangerous because it touches active powers, not because it is a neutral puzzle.

Do not contradict:

- Do not make a card role equal to a character class.
- Do not freeze the Deck as one complete stable card list for every book era.
- Do not make a Deck reading safe, precise or consequence-free.

---

HRA / ADAPTACE

Deck reading outputs:

```json
[
  "symbolic_card",
  "house_pressure",
  "role_shadow",
  "omen",
  "misleading_interpretation",
  "confirmed_role",
  "forbidden_spoiler_hidden"
]
```

Use cases:

- pre-mission omen
- post-mission consequence hint
- rare Paran/Deck-focused story power
- codex commentary when reader setting allows it
- faction pressure signal from gods or Ascendants

## Master Of The Deck

KNIHY / KANON

Confidence: `corpus-sampled`

Primary book context:

- `moi`: Paran's relation to the Deck begins to matter around major House/Chains events.
- `bh`: Master of the Deck is repeatedly named and treated as an office with leverage in divine conflict.

What the books establish:

- The Master of the Deck is not a normal mage subclass.
- Paran is not omniscient.
- The office can sanction, resist, order, reveal or complicate divine roles, but with danger and uncertainty.
- The role is late enough and serious enough that early GotM prototype UI must not casually use it.

Do not contradict:

- Do not give "Master of the Deck" powers to generic readers.
- Do not expose Paran's later role in GotM-era missions unless reader setting permits later commentary.
- Do not make the Master of the Deck a convenient hint dispenser.

---

HRA / ADAPTACE

Mechanic:

- campaign-level authority, not normal combat action
- can alter a mission rule, sanction a House interaction, expose a hidden role or deny an intervention
- always raises Attention/Convergence or story cost

Prototype rule:

- Darujhistan prototype can include Deck-like omens only as safe symbols.
- No explicit Master of the Deck UI before the relevant book gate.

## Tiles, Holds And Cedance

KNIHY / KANON

Confidence: `corpus-sampled`

Primary book context:

- `mt`: portable ceramic Tiles, Feather Witch's altered reading state, Kuru Qan's monumental chamber, Dolmen mind journey, missing Death Hold and prepared full-Cedance defence.
- `rg`: the Errant's claimed but limited control, changing arrangements and Feather Witch's blood-bound entanglement of Tiles with newly encountered warrens.
- `dod`: Quick Ben expects replacement or decay after the arrival of warrens and the Deck, but the Cedance remains alive and visibly active.
- Full evidence and visual boundaries: `magic_warrens_users_canon_bible.md`, section `Holds, Tiles And Cedance`.

What the books establish:

- A Hold, a material Tile, casting portable Tiles and Kuru Qan's monumental Cedance are related but not interchangeable terms.
- Feather Witch's inherited portable practice and Kuru Qan's large shifting floor are physically distinct instruments.
- Tile arrangements change. Readers distinguish current sign from prediction, interpret under uncertainty and can be injured by a reading.
- Even the Errant cannot always resolve or command the pattern he calls his own.
- The Cedance can mediate an exceptional mind journey and, when prepared and used by Kuru Qan, concentrate destructive force; neither event supplies a generic reader spell list.
- The transformed Cedance can map warrens, yet its later survival after the Deck and warrens reach Lether rejects both identity and simple replacement.

Do not contradict:

- Do not use Tiles in early GotM Darujhistan unless clearly framed as later/full-lore codex material.
- Do not give Letherii Hold mechanics to Malazan mages by default.
- Do not make the Errant a Deck card actor.
- Do not make him an omniscient administrator of the Cedance.
- Do not turn reader interpretation into guaranteed prophecy.
- Do not make Brys's Dolmen projection or Kuru Qan's final defence routine repeatable abilities.

---

HRA / ADAPTACE

Use Tiles/Holds for:

- Letherii campaign divination
- older fate logic
- environmental puzzle/ritual scenes
- Errant pressure
- archaic role systems less legible to Malazan characters

Design remains deferred: portable reading, chamber traversal, projected journey and prepared convergence are separate candidate interaction families, but their reliability, costs and combat values are not set by this canon pass.

Implementation difference from Deck:

```json
{
  "Deck": "card, House and role pressure around current pantheon order",
  "TilesHoldsCedance": "older/parallel tile and Hold logic, often Letherii and Errant-linked"
}
```

## Dreams, Visions And Symbolic Warning

KNIHY / KANON

Confidence: `supported`

Canon basis:

- The series uses dreams, visions, symbolic scenes, supernatural contact, prophetic dread and partial revelation.
- Kruppe's dream logic in GotM is a key early example of dream space carrying more than ordinary sleep.
- Dreams may be self, god, warren, place, Deck, memory, manipulation or narrative foreshadowing.

Do not contradict:

- Do not make every dream literal.
- Do not make every dream reliable.
- Do not make dream imagery explicit if the book only gives atmosphere and symbolic pressure.
- Do not use dream UI to reveal later identity, death or ascendance ahead of spoiler gates.

---

HRA / ADAPTACE

Dream/vision record:

```json
{
  "visionId": "gotm_kruppe_dream_safe_symbol",
  "sourceType": "dream",
  "literalness": "symbolic",
  "reliability": "partial",
  "visibleFromBook": "gotm",
  "hiddenFields": [
    {
      "field": "laterIdentityOrNetworkMeaning",
      "visibleFromBook": "later-audit-required",
      "fallback": "Kruppe's dream knows more than it explains."
    }
  ]
}
```

Dream reliability categories:

- `ordinary`: no supernatural claim
- `memory`: remembered or distorted past
- `symbolic`: meaningful but not literal
- `contact`: someone/something reaches the dreamer
- `prophetic`: future pressure, still partial
- `manipulated`: hostile or interested force may shape it
- `spoiler_locked`: cannot be clarified under current read setting

## Prophecy And Spoiler Safety

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Foreshadowing is part of the reading experience.
- Exact confirmation is different from symbolic hinting.
- Later meaning may recast an earlier symbol.
- Book order matters: a later explanation can spoil an earlier mystery even if the symbol appears early.

Do not contradict:

- Do not turn foreshadowing into explicit confirmation.
- Do not let card labels reveal future House roles.
- Do not let dreams or omens reveal future deaths.
- Do not reveal later aliases through prophetic UI.

---

HRA / ADAPTACE

Spoiler-safe display levels:

```json
[
  {
    "level": "symbol",
    "meaning": "A safe image or card without explanation."
  },
  {
    "level": "omen",
    "meaning": "A vague pressure statement."
  },
  {
    "level": "interpretation",
    "meaning": "What a character in this era can plausibly infer."
  },
  {
    "level": "commentary",
    "meaning": "Unlocked later-reader codex explanation."
  },
  {
    "level": "fullSpoiler",
    "meaning": "Only for full read-through or dev tools."
  }
]
```

Rule:

- Mission UI defaults to `symbol` or `omen`.
- Codex can show `interpretation` if era-safe.
- `commentary` is controlled by player book-spine setting.
- `fullSpoiler` never appears accidentally in mission text.

## Reading Ownership And Knowledge

KNIHY / KANON

Confidence: `supported`

What the books establish:

- A reading's meaning depends on who performs it, who witnesses it and who interprets it.
- Some characters are gifted, some are guessing, some are afraid, and some are manipulating.
- In-world uncertainty is a feature, not a bug.

Do not contradict:

- Do not make narrator-level truth available to all characters.
- Do not let a Bridgeburner tactical squad automatically understand Deck metaphysics.
- Do not make player UI more explicit than party knowledge unless marked as unlocked commentary.

---

HRA / ADAPTACE

Interpreter types:

| Interpreter | Can Show In UI | Risk |
| --- | --- | --- |
| `ordinary_witness` | image, dread, rumor | wrong interpretation |
| `local_seer` | symbol + local reading | superstition, bias |
| `deck_reader` | card/House/role hints | attracts attention |
| `master_of_deck` | role pressure and sanction | major Convergence |
| `tile_reader` | Hold/Tile relation | Letherii/Errant bias |
| `dreamer` | private symbol | unreliable memory |
| `narrator_commentary` | only if spoiler-safe | can overexplain |

## Quest And Mission Use

KNIHY / KANON

Confidence: `game-adaptation`

This section is game translation, not book fact.

Do not contradict:

- Do not let prophecy force canon outcomes to change.
- Do not use readings to railroad away player tactics.
- Do not reveal hidden book outcomes through quest text.

---

HRA / ADAPTACE

Allowed gameplay uses:

- show that a mission has spiritual/cosmic pressure
- hint that a witness or faction matters
- warn that a place is wrong
- add optional objective uncertainty
- change enemy morale or reinforcements through an omen
- unlock codex commentary after the player's read setting allows it

Forbidden gameplay uses:

- "This character will die in book X"
- "This companion is secretly later called Y"
- "This god is the final truth of this arc"
- exact route through a mystery that the book preserves

## Darujhistan Prototype Rules

KNIHY / KANON

Confidence: `doc-crosschecked`

Canon basis:

- GotM Darujhistan already has Oponn, Kruppe, Crokus, Sorry/Apsalar, Shadow and hidden city powers in play.
- The first tactical prototype should not try to explain the whole Deck or later divine war.

Do not contradict:

- Do not use full Paran/Master of the Deck mechanics in the first Bridgeburner Darujhistan test.
- Do not use Letherii Tiles/Cedance in GotM mission UI.
- Do not make Kruppe dream logic an objective marker unless it is framed as symbolic.

---

HRA / ADAPTACE

Prototype-safe omen examples:

```json
[
  {
    "omenId": "coin_edge_turns",
    "surfaceText": "A coin turns on edge.",
    "allowedReadThrough": "gotm",
    "meaningForGame": "luck pressure; one reroll may invert later"
  },
  {
    "omenId": "closed_card_shadow",
    "surfaceText": "A card lies face-down in shadow.",
    "allowedReadThrough": "gotm",
    "meaningForGame": "unknown hidden power; do not name future role"
  },
  {
    "omenId": "dream_room_too_large",
    "surfaceText": "The room in the dream has too many doors.",
    "allowedReadThrough": "gotm",
    "meaningForGame": "multiple factions or exits; no explicit spoiler"
  }
]
```

## Immediate Audit Queue

## Physical Media And Reading Operations: Scene-Audited Batch

KNIHY / KANON

Status: `scene-audited-bounded`, 2026-10-09. Page numbers are extracted-PDF pages. The entries describe witnessed operations; they do not infer a universal divination grammar.

| Operation / object | What is directly established | Anchor and witness | Confidence | Spoiler gate | Explicit unknown |
|---|---|---|---|---|---|
| Tattersail's Deck / Fatid | A personal Deck among her working possessions; lacquered wooden cards feel cold and carry an approaching-pressure sensation before use. | [GotM p0086](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0086.txt), [p0088](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0088.txt); Tattersail viewpoint | `scene-audited` | `gotm_pale` | Whether `Fatid` is regional vocabulary, an older name or an edition-level synonym is not resolved here. |
| Spiral field | Tattersail lays the whole Deck in a spiral and uses a final central card whose position can signify apex or epiphany. | [GotM p0142](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0142.txt); Tattersail conducting the reading | `scene-audited` | `gotm` | No claim that every reader uses this layout or assigns identical meanings. |
| Feather Witch's portable Tiles | Faded, battered and chipped ceramic pieces are cast physically; their history is tied to a gifted seer's grave and ancestral instruction. | [MT p0053](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0053.txt), [p0054](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0054.txt); Letherii/Edur observers around Feather Witch | `scene-audited` | `mt` | The full inherited teaching sequence and complete Tile inventory remain open. |
| Storage and inscribed working surface | Tiles are swept into a wooden box, leather-wrapped and hidden; a separate central paving stone takes an iron-stylus pattern in which mist gathers. | [RG p0461](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0461.txt), [p0464](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0464.txt); Feather Witch scene | `scene-audited` | `rg` | Portable Tiles, inscribed paving stone and the Cedance floor must not be collapsed into one prop. |
| Cedance | A stone puzzle floor of the Holds forms the foundation of the Errant's realm; its pattern continues beyond his ability to read or command fully. | [RG p0147](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0147.txt); Errant interior viewpoint | `scene-audited`, `perspective-attributed` | `rg` | The floor's origin and the agent or law moving the pattern are not identified in this scene. |
| Munug's crafted cards | An artisan delivers a book-sized package containing a stack of wooden cards to the Crippled God; crafting enters divine politics. | [MoI p0056](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0056.txt); Munug scene | `scene-audited` | `moi` | The page does not establish an ordinary reading, universal card manufacture or neutral authorship. |
| Bridgeburner fixed-Deck table | A concealed fixed Deck between table layers creates magical tension used in a cheating/detection contrivance; Spindle separately proposes copying a new unaligned card at Deck size. | [MoI p0144](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0144.txt), [p0146](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0146.txt); Hedge/Spindle barracks context | `scene-audited` | `moi` | Improvised contact with Deck power does not prove safe, standardized enchantment. |
| Fiddler's marking | Thrown cards move with abnormal force and strike people; Fiddler later distinguishes the act from a reading and says the participants were marked rather than found or claimed. | [DoD p0194](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0194.txt), [p0197](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0197.txt), [p0199](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0199.txt); Fiddler and room witnesses | `scene-audited` | `dod` | The later meaning of every mark must remain hidden until its own reveal. |

### Reader, medium, event and interpretation are separate

A usable entry must identify four things independently: who performs the act, what physical or dream medium is involved, what observers can actually see, and who supplies the meaning. Tattersail's felt pressure, the Errant's failure to master his own floor and Fiddler's distinction between reading and marking all demonstrate that proximity to the system does not equal omniscience. A result can be authentic while its interpretation remains partial.

Dreams and visions require the same discipline. Record sensory event and waking consequence first; then attribute any interpretation to the dreamer, visitor, god or later commentator. Recurrence, impossible knowledge or a material consequence can raise confidence that an event is more than an ordinary dream, but cannot by itself make every symbol literal.

---

HRA / ADAPTACE

- `reading`, `casting`, `marking`, `dream visitation`, `omen` and `realm traversal` are distinct event types.
- Each UI result needs `observerKnowledgeAtBook`, `interpretationOwner`, `literalTruthHiddenUntil`, and `misreadingAllowed`.
- Physical media retain handling: wooden cards, ceramic pieces, boxes, leather wraps, stylus and stone floor are not interchangeable glowing icons.
- Never expose the later identity of a card, mark, god or victim in early-book tooltip text.

### Closure boundary after this batch

Closed: the eight object/operation scenes above, their handling, witness filters and spoiler gates.

Open: card-by-card Deck registry, GotM Oponn/Crokus sequence, full Paran office history, DHG false-reader/competent-critic contrast, Kruppe dream logic, late TCG card manipulation/destruction, and the origin relationship among Holds, Deck and Houses. These are named gaps, not implied completions.

### Legacy queue retained for traceability

KNIHY / KANON

1. `gotm`: Tattersail readings, Oponn coin/luck, Kruppe dream, Crokus and Sorry/Apsalar symbolic pressure.
2. `moi`: Paran's emergence as Master of the Deck, House of Chains sanction and Pannion-era implications.
3. `bh`: Paran/Deck repeated scenes, pantheon discussion, war among gods.
4. `mt`: Tiles, Holds, Cedance and Letherii Ceda context.
5. `rg`: Errant, Cedance and Letherii continuation.
6. `tth`, `dod`, `tcg`: late Deck/role/Elder God consequences.

---

HRA / ADAPTACE

Next buildable artifacts:

1. `deck_prophecy_model_seed.json`
2. validator for Deck/prophecy model
3. safe omen registry for GotM Darujhistan prototype
4. codex schema fields for `symbol`, `interpretation`, `commentary` and `fullSpoiler`
5. mission text filter that refuses explicit prophecy spoilers

## Role Formation And Manifestation: Second Closed Batch

KNIHY / KANON

Status: `scene-audited-bounded`, 2026-10-09. These entries show roles changing or manifesting in specific scenes; they are not a complete Deck roster.

### House of Chains — request, refusal pressure and sanction

- **Observation:** Paran senses a new House seeking entry to the Deck and identifies it as the Crippled God's House of Chains. Other gods press him to refuse it, while his own judgement moves toward sanction. [MoI p0761](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0761.txt)
- **Unsettled state:** later in the same sequence he explicitly says he has not yet decided and rejects Quick Ben's pressure. [MoI p0765](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0765.txt)
- **Completed state:** by The Bonehunters Paran states that he has sanctioned the Crippled God and granted a House of Chains a place in the Deck. [BH p0316](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0316.txt)
- **Interpretation owner:** Paran describes the pressure and his decision; the pages demonstrate his office's leverage, not an unlimited right to invent or erase any card at will.
- **Confidence / spoiler gate:** `scene-audited`; `moi` for pending decision, `bh_p0316` for confirmed sanction.
- **Unknowns:** exact instant/ritual of sanction, complete initial occupants, whether entry legitimizes, constrains, reveals or merely formalizes the House in every respect.

---

HRA / ADAPTACE

Represent `seeking`, `withheld`, and `sanctioned` as different campaign states. Sanction is a unique narrative decision, not a player-facing deck-building action.

### Soldier of Death — person, office and partial recognition

- **Observation:** an undead armoured rider appears, speaks with Heboric and leaves a spear; Heboric identifies him to Cutter as the Soldier of Hood / Soldier of High House Death. [BH p0227](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0227.txt), [p0231](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0231.txt)
- **Knowledge boundary:** Heboric recognizes the role, while Cutter first encounters an individual with languages, attitude and purpose he does not understand. The title does not erase the person.
- **Confidence / spoiler gate:** role `scene-audited-attributed-by-Heboric`; manifestation `scene-audited`; `bh`.
- **Unknowns:** complete identity history at this gate, appointment mechanism, whether the discarded spear retains office-linked power and the exact distinction between `Soldier of Hood` and `Soldier of Death` after Hood's later abdication.

---

HRA / ADAPTACE

Display role and personal identity as separate fields. Do not make every undead rider a Death card or every abandoned weapon a Deck artefact.

### Knight of Death — office, disagreement and release from service

- **Observation:** the Seguleh Second calls himself Knight of Death and expects to lead Hood's army, but Hood assigns command elsewhere and reserves him for another task. [TtH pp1357-1358](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1357.txt)
- **Role transition:** after the Knight completes the last assigned passage, Hood tells him his service is at an end; Hood also declares that he is no longer god of death. [TtH p1433](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1433.txt)
- **Dispute:** the Knight's self-understanding, Hood's command authority and the tactical command of the dead are three distinct things. Card office does not guarantee supreme battlefield command.
- **Confidence / spoiler gate:** `scene-audited`; `tth_climax`.
- **Unknowns:** whether the office itself becomes vacant, persists under a changed Death structure or simply ceases to bind this individual.

---

HRA / ADAPTACE

Roles must support `holder`, `claim`, `recognizedBy`, `commander`, `serviceState` and `era`. Never infer combat hierarchy directly from card rank.

### Role-batch closure boundary

Closed: the House of Chains transition from pressure to confirmed sanction, the witnessed Soldier of Death manifestation and the Knight of Death's late service transition.

Open: full House of Chains roster by book; every High House Death office; post-Hood vacancies; card artwork changes; appointment/removal mechanics; and reconciliation of title variants across readers and regions.

## House And Role Registry: Third Closed Batch

KNIHY / KANON

Status: `scene-audited-event-registry`, 2026-10-09. The DoD entries below are labels assigned during one event. Fiddler explicitly says the people were **marked**, not found or claimed; therefore no row is promoted to permanent occupancy.

### Early explicit role: Knight of High House Darkness

- **Observation:** Kruppe's Deck image presents a half-man/half-dragon Knight of High House Darkness, also called the Son of Darkness, carrying a black sword with smoky chains; K'rul confirms the wielder's presence around Darujhistan. [GotM p0436](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0436.txt)
- **Interpretation / dispute:** the scene strongly associates the role with Anomander Rake and Dragnipur, but card image, titles and Rake's complete ontology are not interchangeable.
- **Book-state:** `gotm=active_Knight_of_Darkness_association`.
- **Confidence / spoiler gate:** `scene-audited`; `gotm_darujhistan`.
- **Unknowns:** how and when Rake acquired the role, whether `High House Darkness` and later `High House Dark` wording are perfectly stable synonyms, and whether the role changes after TtH.

---

HRA / ADAPTACE

Display this as a witnessed Deck association. Do not infer a complete House Dark roster or make the Knight card a literal anatomical portrait.

### Dust of Dreams marking event

Direct scene anchors: [DoD pp0194-0196](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0194.txt) for assignment and [p0199](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0199.txt) for Fiddler's `marked, not found or claimed` boundary.

| Mark label | Person struck / addressed | Direct observation | Witnessed response or dispute | Book-state | Confidence | Spoiler gate | Unknown |
|---|---|---|---|---|---|---|---|
| Spinner of Death | named by Fiddler before the throws; table-held grouping | Fiddler announces the label in the opening cluster. | The page does not identify a newly struck holder in that sentence. | `event-invoked` | `scene-audited-label` | `dod_marking` | Exact referent and whether this is a present person, card presence or event force. |
| Knight of Shadow | named in the same opening cluster | Announced alongside Spinner of Death and Master of the Deck. | No permanent claimant is established on the page. | `event-invoked` | `scene-audited-label` | `dod_marking` | Exact person/office state in this event. |
| Master of the Deck | Ganoes Paran, invoked rather than physically struck in the room | Fiddler later threatens the Errant with the Master's arrival and returns the Master card to the Deck. | Brys says the role did not feel vacant; this is perception, not proof of Paran's presence. | `recognized-office/absent-holder` | `scene-audited-with-witness-inference` | `dod_marking` | Range and mechanism of influence at distance. |
| Virgin of Death | Sinn | Card strikes and pins her high against the wall. | No interpretation from Sinn is available in the immediate scene. | `marked-not-claimed` | `scene-audited` | `dod_marking` | Whether the title predicts, describes or pressures a later state. |
| Sceptre | Grub | Card redirects to catch and pin him. | House affiliation is not spoken with the label. | `marked-not-claimed` | `scene-audited` | `dod_marking` | House/domain and whether `Sceptre` is an office or symbolic function. |
| Magus of Dark | Quick Ben | Card strikes with enough force to crack plaster. | Quick Ben later resists the meaning and asks what secret could make him Magus; anxiety is not confirmation. [DoD pp0218-0220](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0218.txt) | `marked-not-claimed` | `scene-audited` | Permanent occupancy, relation to Tiste Andii and timing of fulfilment. |
| Mason of Death | Hedge | Card hits his back and drives him face-first upward along the wall. | No stable office claim follows in this scene. | `marked-not-claimed` | `scene-audited` | `dod_marking` | Literal, metaphorical or mission-specific scope of `Mason`. |
| Queen of Dark | Sandalath Drukorlat | Mark assigned during the rapid sequence. | Sandalath explicitly rejects the label and argues the old throne is abandoned; her denial is character evidence, not cancellation of the mark. [DoD p0212](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0212.txt) | `marked-not-claimed/disputed` | `scene-audited` | Whether the mark names destiny, temporary function, lineage pressure or actual office. |
| Champion of Life | Lostara Yil | Mark assigned in the same sequence. | Immediate scene supplies no explanatory interpretation. | `marked-not-claimed` | `scene-audited` | House hierarchy and duration. |
| Obelisk | Bottle | Fiddler names the mark as the card strikes. | `Obelisk` must not be automatically merged with K'rul's older stated aspect without a dedicated link scene. | `marked-not-claimed` | `scene-audited` | Whether this is K'rul-linked, temporal, earth-associated or another role use. |
| Orb | Gesler | Mark assigned in the same sequence. | No House is spoken. | `marked-not-claimed` | `scene-audited` | Domain and later resolution. |
| Throne | Stormy | Mark assigned immediately before Brys. | No House is spoken; title alone does not identify which throne. | `marked-not-claimed` | `scene-audited` | Referent and whether paired with Gesler/Orb. |
| King of Life | Brys Beddict | Card hovers rather than striking; Fiddler says Brys is needed. | The altered physical behaviour distinguishes his mark but does not explain why. | `marked-not-claimed/needed` | `scene-audited` | Permanent office, House structure and duration. |
| Fool in Chains | Banaschar | Card throws him to the ceiling after Fiddler comments on his company. | Immediate wording suggests relation, not a complete job description. | `marked-not-claimed` | `scene-audited` | Exact link to House of Chains and later fulfilment. |
| No card / nothing | Tavore Paran | Fiddler addresses her and assigns nothing. | This negative result is emotionally central but is not proof that she lacks cosmic importance. | `explicit-no-card-in-event` | `scene-audited` | Meaning of absence and whether it protects, isolates or lies outside Deck categories. |

### Registry rules derived from the event

- A spoken role, physical card strike, current holder and permanent claim are distinct fields.
- A marked person's denial or confusion is preserved as perspective, not treated as proof against the event.
- A missing House label stays missing; do not fill it from fan inference.
- Physical differences—violent strike, hovering card, no card—are evidence, but their meanings remain scene-specific until resolved.

---

HRA / ADAPTACE

Store `eventLabel`, `person`, `physicalBehavior`, `readerStatement`, `subjectResponse`, `claimState`, `safeFromBook` and `resolutionUnknown`. The default runtime rendering at DoD is `Marked as …`, never `Permanent holder of …`.

### Third role-batch closure boundary

Closed: GotM's Knight of Darkness association and the complete set of labels visibly assigned or withheld in the DoD marking scene, with their claim-state restrictions.

Open: later resolution of each mark; complete Houses Dark, Death, Life and Chains rosters; unspoken House affiliations for Sceptre/Orb/Throne; relationship between Obelisk uses; and card art/state changes after TtH.

## Office And Claim Registry: Fourth Closed Batch

KNIHY / KANON

Status: `scene-audited-bounded`, 2026-10-09. This batch records appointment language and explicit acceptance/refusal. `depicted`, `marked`, `offered`, `claimed`, `recognized` and `exercised` are not synonyms.

### Ganoes Paran: Master of the Deck office route

| Book-state | Direct observation / testimony | Status | Dispute or limit | Confidence | Gate | Unknown |
|---|---|---|---|---|---|---|
| MoI, Finnest House descent | Raest tells Paran that the Azath has chosen him, calls him Master and says the choice cannot be undone; Paran immediately refuses the role. [MoI p0205](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0205.txt), [p0206](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0206.txt) | `selected-and-recognized/not-yet-accepted` | Raest is an informed Azath-bound witness, not an omniscient narrator; no card strikes Paran in this scene. | `scene-audited` | `moi_finnest_house` | Exact selector, predecessor and mechanics of irreversible choice. |
| MoI, internal confrontation | Paran conditionally accepts the responsibilities if he is given knowledge, while explicitly rejecting manipulation by Nightchill/Elder powers. [MoI p0662](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0662.txt), [p0664](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0664.txt) | `self-accepted-with-conditions` | His interior interpretation of who selected him is suspicion, not proven appointment history. | `scene-audited` | `moi_mid` | Full duties, jurisdiction and whether acceptance alters power. |
| MoI, Fener/Trake crisis | Paran names himself Master “today, right now” and enters a negotiation between competing religious powers. [MoI p0679](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0679.txt) | `office-exercised` | One intervention does not establish unlimited power to appoint gods or clergy. | `scene-audited` | `moi_capustan` | Formal limits and whether Deck consent is required action by action. |
| BH, conversation with Apsalar | Paran identifies himself as Master and says he sanctioned the Crippled God a place in the Deck as House of Chains. [BH p0313](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0313.txt), [p0316](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0316.txt) | `recognized-office/retrospective-action-claim` | This is Paran's own report of his action; HoC separately records readers observing the sanction's effect. | `scene-audited-with-self-testimony` | `bh` | Whether “sanction” creates, admits, binds, recognizes or some combination of these. |

The route supports a real office because selection, resistance, conditional acceptance, public self-identification and an exercised function appear in separate scenes. It does **not** support the simpler rule “a card marked Paran, therefore he permanently owns all Deck outcomes.”

---

HRA / ADAPTACE

Represent the office as a state route with provenance: `selected → resisted → conditionally accepted → exercised`. Never use `marked` for Paran's Finnest House appointment unless a separate marking scene is sourced.

### House of Chains: early office-state registry

| Role | Person | Direct evidence | Claim state | Witness / dispute | Confidence | Gate | Unknown |
|---|---|---|---|---|---|---|---|
| Herald | Gethol | The Crippled God displays newly made cards and identifies Herald as vacant; after a long silence Gethol says the House “has found its Herald.” [MoI p0327](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0327.txt), [p0328](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0328.txt) | `offered-and-accepted` | Direct exchange between creator/patron and candidate; acceptance still does not prove eternal tenure. | `scene-audited` | `moi_crippled_god_tent` | Removal rule, Deck-wide recognition timing and end of tenure. |
| High King / King in Chains | Kallor | Gethol says the position is vacant and describes it as requiring free assumption; Kallor questions the terms but does not accept in the cited exchange. [MoI p0500](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0500.txt), [p0501](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0501.txt) | `offered-not-claimed-in-scene` | Gethol is Herald and recruiter; his account of House autonomy is attributed testimony. | `scene-audited` | `moi_kallor_offer` | When/where Kallor later assumes or loses the role and how later kings relate to him. |
| Knight of Chains | Karsa Orlong | Silgar calls Karsa the chosen Knight; Karsa kills him and explicitly rejects any patron. L'oric later says he believes Toblakai has become the Knight. [HoC p0907](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0907.txt), [p0908](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0908.txt), [p0939](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0939.txt) | `attributed/recognized-by-readers/rejected-as-patronage` | Silgar is self-interested; L'oric states belief, while Karsa rejects service. None of these equals willing office acceptance. | `scene-audited-disputed` | `hoc_late` | Whether role can attach without consent, duration and exact powers. |
| Leper | Silgar | Silgar names himself the Leper while claiming brotherhood with Karsa, immediately before Karsa kills him. [HoC pp0907-0908](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0907.txt) | `self-claimed/terminal` | No independent reader or patron confirms the title in the cited scene. | `scene-audited-speaker-attributed` | `hoc_late` | Whether he truly occupied the office and whether it became vacant on death. |
| Magi | Bidithal | Silgar says Bidithal “has become the Magi,” but the sentence is interrupted and Bidithal is absent. [HoC p0908](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0908.txt) | `third-party-attributed` | No acceptance, card behaviour or direct divine confirmation is shown here. | `scene-audited-low-for-office` | `hoc_late` | Exact title form, tenure and whether death vacates it. |
| Late role constellation | persons not safely mapped here | The Unbound name Consort, two-faced Reaver, Knight, Seven of the Dead Fires, Cripple, Leper and Fool; they say the Knight is absent, the King has turned away, and all but Knight are among nearby mortals. [TCG pp0705-0706](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0705.txt) | `collective-testimony/not-individual-assignment` | Urugal/Beroke speak as involved House actors, but the passage does not name each mortal occupant. | `scene-audited-bounded` | `tcg_glass_desert` | Individual mappings, whether roles are current offices or mission functions, and post-battle persistence. |

### Registry rules reinforced by this batch

- `Offered` is not `claimed`: Kallor's questions do not complete an accession.
- `Self-claimed` and `third-party-attributed` remain weaker than a directly accepted exchange or exercised office.
- Rejection of patronage does not automatically disprove a reader's role association; it creates a recorded dispute.
- A collective list without names cannot be reverse-mapped from later outcomes merely because a pairing seems narratively elegant.

---

HRA / ADAPTACE

Each House-role UI record needs `label`, `person`, `evidenceEvent`, `assertingWitness`, `claimState`, `acceptanceState`, `officeExercise`, `safeFromBook` and `unresolved`. Display Karsa as `associated with Knight of Chains; rejects patronage`, not as a loyal divine knight. Do not assign unnamed TCG roles to party members until a direct naming scene is added.

### Fourth role-batch closure boundary

Closed: Paran's selection-to-exercise route and five bounded House of Chains role/claim records plus the unnamed late constellation.

Open: Paran's full power limits and predecessor history; later King/Herald succession; independent confirmation of Silgar/Bidithal; named mapping of the TCG constellation; complete Houses Dark, Death and Life; and permanent post-series occupancy.
