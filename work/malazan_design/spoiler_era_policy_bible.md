# Spoiler And Era Policy Bible - Canon First

Canon-facing and game-facing policy for book-by-book spoiler filtering, era tags and reader-safe UI.

Purpose:

- let the player choose which Malazan books they have read
- hide spoilers from later books automatically
- keep character states, deaths, aliases, ascendance, faction changes, places and item meanings era-safe
- make all future bible entries compatible with interactive spoiler filtering

Core idea:

- In the game settings, show the ten book spines in order.
- The player selects the last book they consider read.
- The game treats every book up to and including that spine as visible.
- Facts first revealed in later books remain hidden, softened, renamed, or marked unknown.

Rule:

- Above every separator is canon/book-order policy.
- Below every separator is game/UI adaptation.
- Book order is the primary spoiler gate.
- Mission era and player read-state are separate. A mission can be set in `gotm`, while the player may have read only `gotm`, or all ten books.
- If in doubt, hide the later fact.

Related files:

- `history_timeline_canon_bible.md`
- `character_canon_bible_bridgeburners.md`
- `character_canon_bible_gardens_of_the_moon.md`
- `gods_ascendants_deck_canon_bible.md`
- `languages_names_speech_registers_bible.md`
- `visual_do_not_break_bible.md`
- `warfare_armies_tactics_canon_bible.md`

## Book Spine Order

KNIHY / KANON

Confidence: `explicit`

Canonical reading order used for spoiler settings:

| Order | Book ID | Title | Read-state value |
| ---: | --- | --- | --- |
| 0 | `none` | No book marked read | `none` |
| 1 | `gotm` | Gardens of the Moon | `read-through-gotm` |
| 2 | `dhg` | Deadhouse Gates | `read-through-dhg` |
| 3 | `moi` | Memories of Ice | `read-through-moi` |
| 4 | `hoc` | House of Chains | `read-through-hoc` |
| 5 | `mt` | Midnight Tides | `read-through-mt` |
| 6 | `bh` | The Bonehunters | `read-through-bh` |
| 7 | `rg` | Reaper's Gale | `read-through-rg` |
| 8 | `tth` | Toll the Hounds | `read-through-tth` |
| 9 | `dod` | Dust of Dreams | `read-through-dod` |
| 10 | `tcg` | The Crippled God | `read-through-tcg` |

Do not contradict:

- Do not sort by in-world chronology for spoiler settings.
- Do not unlock `moi` facts just because they concern ancient history if the reveal happens in `moi`.
- Do not expose a late-book identity/state because the event happened earlier in-world.

---

HRA / ADAPTACE

Settings UI:

- Show ten clickable book spines.
- Highlight all spines up to the selected one.
- Label: `Spoilers visible through: [selected title]`.
- Optional state: `I have not read the books yet` = only premise-safe material.
- Advanced option later: per-book toggles, but default should be contiguous read-through.

Example:

```json
{
  "readerSpoilerSetting": {
    "mode": "readThrough",
    "readThroughBook": "moi",
    "visibleBookIds": ["gotm", "dhg", "moi"],
    "hiddenBookIds": ["hoc", "mt", "bh", "rg", "tth", "dod", "tcg"]
  }
}
```

## Spoiler Gate Types

KNIHY / KANON

Confidence: `supported`

Major spoiler categories:

- `identity`: true name, alias, possession, hidden role, divine role, Deck role.
- `death`: death, survival, ghost state, resurrection-like state, post-death presence.
- `factionChange`: betrayal, alliance change, renegade status, hidden command structure.
- `powerReveal`: hidden warren, ascendance, god/Ascendant identity, Soletaken/D'ivers truth.
- `placeChange`: city destruction/transformation, Raraku transformation, Black Coral state, Lether occupation state.
- `relationshipReveal`: parentage, hidden allegiance, old companion bond, patronage.
- `itemMeaning`: object that seems mundane but later has deeper identity/function.
- `futureConsequence`: anything that reveals where a character/people/organization ends up.

Do not contradict:

- Do not hide basic first-book premise if it is necessary to play the first-book mission.
- Do not reveal future states through tooltips, portrait names, skill names, loading screens, achievements, file names or codex entries.
- Do not let data keys leak visible spoilers in debug-facing player UI.

---

HRA / ADAPTACE

Use spoiler gates on every lore-bearing record:

```json
{
  "entityId": "fiddler",
  "visibleName": {
    "gotm": "Fiddler",
    "bh": "Strings / Fiddler"
  },
  "spoilerGates": [
    {
      "type": "alias",
      "book": "bh",
      "field": "visibleName.Strings",
      "fallback": "Fiddler"
    }
  ]
}
```

UI must filter:

- character name
- portrait state
- status text
- skill names
- faction name
- item descriptions
- codex entries
- quest summaries
- achievements
- map labels
- loading tips
- dialogue barks

## Mission Era vs Reader Knowledge

KNIHY / KANON

Confidence: `supported`

Two independent axes:

- `missionEra`: when the mission takes place in-world.
- `readerSpoilerSetting`: which books the player has marked read.

Example:

- Mission era: `gotm-darujhistan`.
- Reader setting: `read-through-tcg`.
- The mission should still depict the world as `gotm`, but codex/tooltips may optionally reveal later commentary if the player allows it.

Do not contradict:

- Do not put post-Coral Whiskeyjack into a `gotm` mission just because the player read `moi`.
- Do not show future skills or states inside the mission unless the mission is explicitly a flashback/prophecy/later framing.
- Do not use a late portrait in an early mission unless the UI is explicitly out-of-era commentary.

---

HRA / ADAPTACE

Data model:

```json
{
  "missionId": "darujhistan_sapper_test",
  "missionEra": "gotm-darujhistan",
  "requiredVisibleBooks": ["gotm"],
  "optionalLoreVisibleThrough": "playerSetting",
  "forbiddenInEra": [
    "post-coral-whiskeyjack-state",
    "ghost-bridgeburners",
    "strings-nameplate",
    "late-quick-ben-reveals"
  ]
}
```

Rule:

- The battlefield uses `missionEra`.
- The codex uses `min(missionEra safe facts, player read setting)` unless opened in an explicit "full lore" tab.

## Spoiler-Safe Field Layers

KNIHY / KANON

Confidence: `supported`

Many Malazan entities need layered descriptions because what is true later may spoil earlier books.

Use these layers:

- `premiseSafe`: can be shown before reading or at the start of relevant book.
- `bookSafe`: visible after the relevant book.
- `laterCommentary`: visible only after later books.
- `fullSpoiler`: visible only after all relevant gates.

Do not contradict:

- Do not write one canonical paragraph and assume it is safe in every context.
- Do not reveal a future death in the stat block of an early mission.

---

HRA / ADAPTACE

Example, schematic only:

```json
{
  "entityId": "bridgeburners",
  "descriptions": {
    "premiseSafe": "A depleted veteran Malazan unit under Onearm's Host.",
    "gotm": "Whiskeyjack's squad is sent into Darujhistan after Pale.",
    "moi": "Later Coral-era Bridgeburner fate can be discussed here.",
    "bh": "Later mythic/dead Bridgeburner implications can be discussed here."
  }
}
```

## Character State Spoiler Rules

KNIHY / KANON

Confidence: `supported`

High-risk character spoiler fields:

- death/survival
- possession
- true patron
- hidden god/Ascendant role
- alias/name change
- faction shift
- romance/family reveal
- future trauma
- power ceiling
- post-book visual state

Do not contradict:

- Do not label Sorry/Apsalar with later clarity before the player has the relevant reveal.
- Do not show `Cutter` in `gotm` UI for Crokus unless reader setting and mission framing permit it.
- Do not show `Strings` as Fiddler's default name in early missions.
- Do not show post-Coral Whiskeyjack in early materials.
- Do not reveal late Quick Ben structure in early tooltips.

---

HRA / ADAPTACE

Character record schema:

```json
{
  "characterId": "crokus",
  "eraStates": [
    {
      "eraTag": "gotm-darujhistan",
      "displayName": "Crokus",
      "visibleThroughBook": "gotm",
      "portraitId": "crokus_gotm"
    },
    {
      "eraTag": "later",
      "displayName": "Cutter",
      "visibleFromBook": "hoc",
      "portraitId": "cutter_later"
    }
  ]
}
```

Fallback rule:

- If `visibleFromBook` is later than player setting, use nearest earlier safe state.

## Entity Registry Requirements

KNIHY / KANON

Confidence: `supported`

Every future registry entry must include:

- `entityId`
- `entityType`
- `firstAppearsBook`
- `firstMeaningfulRevealBook`
- `safeVisibleFromBook`
- `spoilerFields`
- `eraStates`
- `sourceConfidence`
- `auditNotes`

Do not contradict:

- Do not add final registry entries without spoiler metadata.
- Do not use `firstAppearsBook` as proof that all facts about that entity are safe.

---

HRA / ADAPTACE

Minimum schema:

```json
{
  "entityId": "quick_ben",
  "entityType": "character",
  "firstAppearsBook": "gotm",
  "safeVisibleFromBook": "gotm",
  "spoilerFields": [
    {
      "field": "hiddenPowerStructure",
      "visibleFromBook": "later-audit-required",
      "fallback": "A secretive Bridgeburner mage."
    }
  ],
  "eraStates": [
    {
      "eraTag": "gotm-darujhistan",
      "allowedInMission": true
    }
  ]
}
```

Validation:

- If a lore record lacks spoiler metadata, editor should warn.
- If a mission uses a later-only field, editor should warn.
- If UI tries to show a hidden field, fallback text must exist.

## Book Spine UI Design

KNIHY / KANON

Confidence: `inferred`

Book-facing basis:

- The spoiler filter is not from the books; it is a reader-respect system.
- It must preserve discovery.

Do not contradict:

- Do not show future cover/title summaries that spoil later events inside the selector.
- Do not mark books as read automatically.

---

HRA / ADAPTACE

UI concept:

- A row or shelf of ten book spines.
- Hover: title and spoiler range.
- Click spine: "I have read through this book."
- Current selected spine is lit/marked.
- Books after selection are dim/closed.
- Short explanation:
  - `The game will hide character states, deaths, names, places and lore first revealed after the selected book.`

Optional modes:

- `Strict`: hides even subtle future hints where possible.
- `Balanced`: allows symbolic/foreshadowing hints if they match the book's style.
- `Full Spoilers`: all codex data visible, mission eras still respected.

Default:

- `Strict`, `read-through-gotm` for a Gardens-era prototype.

## Interactive Read-State Rules

KNIHY / KANON

Confidence: `supported`

The selected book spine represents reader knowledge, not world chronology and not campaign progress.

Core rule:

- The game asks the player which book they have read through.
- The selected spine unlocks only facts revealed up to that book.
- Later-book facts stay hidden even if they describe older history.
- Earlier missions do not gain later character states just because the player has unlocked later commentary.

Do not contradict:

- Do not auto-mark a book read after the player completes a mission.
- Do not reveal later aliases, deaths, relationships, gods, Deck roles or power ceilings through UI labels.
- Do not use a later-book faction state in an earlier-book mission unless the mission is explicitly set later.
- Do not use file names, debug labels or editor previews visible to players as spoiler leaks.

---

HRA / ADAPTACE

Required implementation behavior:

- Store `readerSpoilerSetting` in save/settings data.
- Store `readThroughBook`, `visibleBookIds`, `hiddenBookIds`, `mode` and `confirmedByPlayer`.
- Every lore-facing lookup must call the spoiler resolver before rendering.
- If a field is hidden, render its fallback text, fallback portrait or earlier era state.
- If no fallback exists, hide the element and emit a content warning.
- All registry records need `visibleFromBook` or equivalent book gates on spoiler-prone fields.

Book-spine interaction:

- Click a spine to set it as the last read book.
- All earlier spines become lit/read.
- All later spines become dim/closed.
- Hover over a spine may show title and spoiler range, but not plot summaries.
- Provide an explicit `none` state for players who want premise-safe presentation only.

Surfaces that must obey this:

- character portraits and aliases
- character status sheets
- skills and skill tooltips
- items, substances and artifact meanings
- factions, peoples and locations
- codex entries
- dialogue barks and banter
- quest summaries and objectives
- loading tips, achievements and map labels
- editor previews visible in normal play

## Spoiler-Safe Quest Design

KNIHY / KANON

Confidence: `supported`

Canon basis:

- Malazan frequently uses foreshadowing, prophecy, Deck readings and partial truths.
- A hint is not always a spoiler if it is framed like the book frames it at that point.
- Exact future-state confirmation is the danger.

Do not contradict:

- Do not turn symbolic Deck readings into explicit future summaries.
- Do not let quest objectives reveal future survival/death.
- Do not let companion banter reference later book knowledge if player has not unlocked it.

---

HRA / ADAPTACE

Quest text layers:

```json
{
  "questId": "darujhistan_hidden_charges",
  "summaryByReadThrough": {
    "gotm": "The squad prepares a covert sabotage operation beneath Darujhistan's streets.",
    "moi": "Later Bridgeburner consequences may be referenced in codex commentary, not mission text.",
    "bh": "Mythic Bridgeburner commentary may be unlocked in historical notes."
  }
}
```

Rules:

- Mission title should be spoiler-safe.
- Objective text should be era-safe.
- Codex may reveal extra commentary only if unlocked.
- Loading screens use the same filter.

## Interaction With Existing Bibles

KNIHY / KANON

Confidence: `supported`

Existing documents already use:

- `eraTag`
- `spoilerLock`
- `locked`
- `allowedPlayableCore`
- `forbiddenInEra`

Do not contradict:

- Do not replace era tags with reader settings; both are needed.
- Do not leave old docs with vague spoiler notes forever; convert them gradually to the formal schema.

---

HRA / ADAPTACE

Retrofit plan:

1. Add `spoilerFields` to character records.
2. Add `visibleFromBook` to aliases, deaths and major power reveals.
3. Add `missionEra` to all mission/quest docs.
4. Add `readerSpoilerSetting` to settings save data.
5. Add validator warnings in editor/prototype.
6. Split codex text into `premiseSafe`, `bookSafe`, `laterCommentary`, `fullSpoiler`.

## Immediate Audit List

KNIHY / KANON

Confidence: `needs-audit`

Priority spoiler audits:

- Character alias transitions: Crokus/Cutter, Fiddler/Strings, Sorry/Apsalar and others.
- Bridgeburner death/survival/ghost/ascendancy states.
- Quick Ben hidden-power reveals.
- Kalam loadout and late relationships.
- Raraku transformation and Chain of Dogs aftermath.
- Darujhistan after `tth`.
- Lether/Edur state changes across `mt` and `rg`.
- Gods/Ascendants and Deck role reveals.

---

HRA / ADAPTACE

Next production task:

- Create `spoiler_schema_seed.json` after the first character-state registry exists.
- Update future registry files to require `visibleFromBook`.
