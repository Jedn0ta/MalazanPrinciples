# Name Generation Rules Bible - Canon First

Canon-facing and game-facing rules for canon names, generated NPC names, aliases, titles, culture labels and spoiler-safe display names.

Purpose:

- prevent invented names from sounding like generic fantasy
- prevent random apostrophes, fake ethnic markers and one-size-fits-all naming
- keep canon names, aliases and titles book-gated
- let the game create unnamed or lightly named NPCs without pretending they are book canon
- define when to use a role label instead of an invented personal name

Rule:

- KNIHY / KANON records what the books establish or cautiously support.
- HRA / ADAPTACE defines safe naming procedures for generated game content.
- A generated NPC name is never canon unless it is a named book character.
- If a culture's naming pattern is not audited, use role/title labels before inventing personal names.

Related files:

- `languages_names_speech_registers_bible.md`
- `term_glossary_seed.json`
- `spoiler_era_policy_bible.md`
- `spoiler_schema_seed.json`
- `character_state_registry_seed.json`
- `dialogue_register_seed.json`
- `npc_archetypes_darujhistan_seed.json`

## Global Naming Policy

KNIHY / KANON

Confidence: `method`

The books use names, nicknames, titles, aliases, army roles, local titles and ancient designations as meaning-bearing signals. A name can imply:

- origin
- class
- army role
- hidden identity
- chosen alias
- cult or god relation
- Deck role
- political status
- local knowledge
- future transformation

Do not contradict:

- Do not rename canon characters.
- Do not use a later alias before its book or story gate.
- Do not make all names share one fantasy style.
- Do not add apostrophes, hard consonants or pseudo-ancient syllables as decoration.
- Do not treat title, alias, rank and personal name as interchangeable.

Unknowns / audit notes:

- Full culture-specific name pools are not yet audited.
- Official Czech translation choices for names/titles need later localization audit.

---

HRA / ADAPTACE

Naming decision ladder:

```json
[
  "use_canon_name_if_named_book_character",
  "use_spoiler_safe_alias_if_canon_name_is_gated",
  "use_role_or_title_label_if_culture_pool_is_not_audited",
  "use_audited_culture_name_pool_if_available",
  "use_internal_debug_id_only_if_player_never_sees_it"
]
```

Generated NPCs should start as:

- `Estate Servant`
- `Guild Watcher`
- `City Guard`
- `Inn Regular`
- `Cabal Observer`
- `Market Vendor`
- `Messenger`

Only promote them to personal names after a culture-specific audit.

## Canon Name Record Types

KNIHY / KANON

Confidence: `supported`

Name types used by the setting:

- personal name
- family or house-linked name
- nickname
- military nickname
- title/rank
- god/Ascendant role
- Deck role
- hidden alias
- outsider exonym
- local insult or political label

Do not contradict:

- Do not use a military nickname as if it were always a birth name.
- Do not expose a hidden role through the nameplate.
- Do not use a god or Deck title as a generic class name.

---

HRA / ADAPTACE

Name record schema:

```json
{
  "nameId": "fiddler_gotm_display",
  "entityId": "fiddler",
  "nameType": "militaryNickname",
  "displayName": "Fiddler",
  "cultureScope": "malazan_army",
  "safeVisibleFromBook": "gotm",
  "storyBeatGate": null,
  "fallbackName": null,
  "forbiddenBeforeBook": null,
  "canonStatus": "explicit",
  "auditStatus": "doc-crosschecked"
}
```

Generated-name record schema:

```json
{
  "generatedNameId": "daru_estate_servant_role_label",
  "displayName": "Estate Servant",
  "nameType": "roleLabel",
  "cultureScope": "darujhistan",
  "safeVisibleFromBook": "gotm",
  "canonStatus": "game-adaptation",
  "personalNameAllowed": false,
  "reason": "Daru servant personal name pool not audited yet."
}
```

## Darujhistan And Daru Names

KNIHY / KANON

Confidence: `corpus-sampled`

Evidence anchors:

- `gotm`: Cursive Daru script is explicitly recognizable to a local character.
- `gotm`: Darujhistan has distinct social voices and names across thief, noble, assassin, alchemist, priestly and council contexts.
- `gotm`: Kruppe, Crokus, Murillio, Rallick Nom, Coll, Lady Simtal, Turban Orr, Baruk and Mammot show that Daru/Darujhistan names are not one uniform pattern.

What the books establish:

- Daru identity is local and social, not merely a city label.
- Darujhistan naming varies by class, role and family/social position.
- Some identities should remain indirect or hidden until story gates.

Do not contradict:

- Do not make every Daru name ornate like Kruppe's speech.
- Do not make every Darujhistan noble name sound like Turban Orr.
- Do not put Tiste, Seven Cities or Letherii naming texture into Daru NPCs by default.
- Do not reveal hidden network roles through public nameplates.

Unknowns / audit notes:

- Need a Darujhistan name pool audit from GotM and TtH.
- Need estate servant/commoner names before personal generated Daru names are safe.
- Need title/address audit for nobles, councilors, priests and guild actors.

---

HRA / ADAPTACE

Prototype policy:

```json
{
  "cultureScope": "darujhistan",
  "personalNameGeneration": "locked_until_audit",
  "safeRoleLabels": [
    "Inn Regular",
    "Estate Servant",
    "City Guard",
    "Noble Agent",
    "Guild Watcher",
    "Cabal Observer",
    "Market Vendor",
    "Messenger",
    "Reveler",
    "Priest Contact"
  ],
  "doNotGenerate": [
    "Kruppe-like comic names",
    "apostrophe fantasy names",
    "Tiste-styled ancient names",
    "Letherii debt-bureaucracy names"
  ]
}
```

Darujhistan generated NPCs should use:

- role label in combat UI
- social layer label in editor
- personal name only after audit
- hidden owner fallback until discovery

Examples:

- Player-facing: `Guild Watcher`
- Editor-facing: `guild_roof_watcher_01`
- After story gate: `City Assassin`
- Not yet allowed: invented named assassin presented as canon-like Daru.

## Malazan Army And Bridgeburner Names

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Malazan armies mix origins, nicknames, ranks and hard-earned identities.
- Bridgeburner names include military nicknames and identities shaped by campaign history.
- Rank and nickname can carry more meaning than full personal history.
- Later aliases such as later Fiddler naming must be book-gated.

Do not contradict:

- Do not invent new Bridgeburners as if they were canon members.
- Do not use `Strings` for Fiddler in GotM-era UI.
- Do not make every Malazan soldier name a joke nickname.
- Do not make rank/title replace character voice.

---

HRA / ADAPTACE

Generated Malazan soldiers:

- Prefer rank plus role before personal name:
  - `Marine Scout`
  - `Sapper`
  - `Sergeant`
  - `Cadre Mage`
  - `Claw Agent` only after reveal gate
- Generated personal names require origin pool:
  - Genabackan, Seven Cities, Falari, Dal Honese, Kanese and others are not interchangeable.

Bridgeburner rule:

```json
{
  "bridgeburnerGeneration": "no_new_canon_members_without_design_approval",
  "safeGeneratedLabels": [
    "Bridgeburner Sapper",
    "Bridgeburner Marine",
    "Old Campaigner"
  ],
  "unsafeGeneratedLabels": [
    "legendary Bridgeburner ghost",
    "ascended Bridgeburner",
    "Strings"
  ]
}
```

## Seven Cities Names And Political Labels

KNIHY / KANON

Confidence: `supported`

Evidence anchors:

- `gotm`: Seven Cities accent can be recognized.
- `dhg` and later material: Seven Cities terms, identities and political labels are tied to rebellion, occupation, tribes, cities, religion and imperial perception.
- `bh`: `Mezla` appears in later context and must be gated by era/source audit before early use.

What the books establish:

- Seven Cities is not one naming block.
- Accent, tribal/city identity and political label can all matter.
- Kalam's naming and speech context should not be treated as generic imperial.

Do not contradict:

- Do not use one "desert name generator" for Seven Cities.
- Do not apply `Mezla` everywhere before contextual audit.
- Do not invent tribal labels that sound plausible but have no textual basis.
- Do not make Kalam's Seven Cities identity cosmetic.

Unknowns / audit notes:

- Need separate name pools for cities, tribes, rebels, priestly roles and imperial labels.
- Need exact book gates for political labels and insults.

---

HRA / ADAPTACE

Policy:

```json
{
  "cultureScope": "seven_cities",
  "personalNameGeneration": "locked_until_subculture_audit",
  "safeRoleLabels": [
    "Seven Cities Guide",
    "Desert Scout",
    "Rebel Lookout",
    "Imperial Informant"
  ],
  "requiresSubculture": true
}
```

Use Seven Cities labels only when the mission knows:

- city or tribe context
- imperial/rebel viewpoint
- reader spoiler gate
- speaker identity

## Moranth Names And Communication Labels

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Moranth communication is often opaque to outsiders.
- Color/group designations and silence matter.
- The alliance with Malazans does not make Moranth culturally transparent.

Do not contradict:

- Do not give Moranth casual personal names without source audit.
- Do not translate Moranth clicks into full chatty dialogue by default.
- Do not treat color groups as decorative.

Unknowns / audit notes:

- Moranth color-group naming, rank and personal-name evidence need focused audit.

---

HRA / ADAPTACE

Safe labels:

```json
{
  "cultureScope": "moranth",
  "personalNameGeneration": "locked",
  "safeRoleLabels": [
    "Moranth Contact",
    "Black Moranth Rider",
    "Green Moranth Handler",
    "Moranth Munition Bearer"
  ],
  "untranslatedAudioLabel": "Moranth command clicks"
}
```

If the player does not understand:

- show role and color group if visible/safe
- do not invent a personal name
- use partial translation only when a Malazan character plausibly understands

## Tiste, Jaghut, Imass And Elder Names

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Elder and ancient names are tied to deep history, warrens, people and metaphysical weight.
- Tiste Andii, Edur and Liosan names are not interchangeable.
- Jaghut and Imass names are not generic undead/ancient labels.

Do not contradict:

- Do not generate ancient names by adding apostrophes.
- Do not give early Darujhistan street NPCs Tiste-style names.
- Do not make T'lan Imass names a skeleton naming pool.
- Do not use Jaghut names for generic ice enemies.

Unknowns / audit notes:

- Separate audits needed for Tiste Andii, Edur, Liosan, Jaghut, Imass and K'Chain Che'Malle naming.

---

HRA / ADAPTACE

Policy:

```json
{
  "elderNameGeneration": "locked_until_deep_audit",
  "safeLabels": [
    "Tiste Andii Lord",
    "Jaghut Tyrant",
    "T'lan Imass Warrior",
    "K'Chain Che'Malle Hunter"
  ],
  "namedCanonOnly": true
}
```

Use canon names for canon entities. Use role labels for generated or scenario forces.

## Letherii And Later-Book Names

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Letherii names and titles sit inside a distinct debt, contract, class and bureaucracy culture.
- Edur, Nerek and other western peoples must not be folded into Letherii naming.
- These contexts are later-book material for a GotM prototype.

Do not contradict:

- Do not put Letherii naming in early Darujhistan unless a later-era mission justifies it.
- Do not make Letherii names simply "rich Daru".
- Do not expose later-book peoples through early UI.

---

HRA / ADAPTACE

Policy:

```json
{
  "cultureScope": "letherii",
  "safeVisibleFromBook": "mt",
  "useInGotmPrototype": false,
  "personalNameGeneration": "locked_until_mt_rg_audit"
}
```

## Alias And Spoiler Rules

KNIHY / KANON

Confidence: `supported`

Known high-risk alias/name cases include:

- Fiddler / later alias
- Crokus / Cutter
- Sorry / Apsalar
- god and Ascendant names
- Deck roles
- Claw/Talon identity
- hidden Darujhistan network roles

Do not contradict:

- Do not expose future alias through portrait filename, skill name, tooltip, quest title or save data visible to player.
- Do not let full-spoiler codex naming leak into mission-era UI.

---

HRA / ADAPTACE

Alias resolver:

```json
{
  "input": {
    "entityId": "crokus_younghand",
    "missionEra": "gotm-darujhistan",
    "readThroughBook": "gotm"
  },
  "output": {
    "displayName": "Crokus",
    "hiddenNames": ["Cutter"]
  }
}
```

Rules:

- Mission-era name wins inside active play.
- Reader spoiler setting may unlock codex commentary, not out-of-era battlefield labels.
- Debug IDs must not be player-facing.

## Generated Name Approval Workflow

KNIHY / KANON

Confidence: `method`

No generated personal name is canon by default.

Before a generated name pool is approved:

1. collect canon names from relevant books
2. separate by culture, class, era and source perspective
3. identify titles vs personal names vs nicknames
4. mark spoiler gates
5. build a small safe pool
6. fan-audit against known names

Do not contradict:

- Do not create a generator from a mixed all-series name list.
- Do not treat a single named character as a full culture pattern.
- Do not erase class or regional differences.

---

HRA / ADAPTACE

Approval states:

```json
[
  "locked",
  "role-label-only",
  "sampled-pool",
  "scene-audited-pool",
  "locked-pool"
]
```

Default by culture:

```json
{
  "darujhistan": "role-label-only",
  "malazan_army": "role-label-only",
  "seven_cities": "role-label-only",
  "moranth": "role-label-only",
  "tiste": "locked",
  "jaghut": "locked",
  "imass": "locked",
  "letherii": "locked"
}
```

## Do Not Generate List

KNIHY / KANON

Confidence: `method`

Do not generate:

- new canon Bridgeburners
- new gods or Ascendants presented as canon
- new Tiste/Jaghut/Imass ancient major figures
- new Deck roles
- new warrens or Holds
- new Moranth color groups
- new Seven Cities tribes
- new Darujhistan Cabal members
- new Assassins' Guild leaders

---

HRA / ADAPTACE

If design needs one of these:

- make it a role label
- mark it `game-adaptation`
- give it a spoiler-safe fallback
- require later canon audit before finalization

Example:

```json
{
  "displayName": "Cabal Observer",
  "not": "New named T'orrud Cabal member",
  "reason": "Cabal membership list not audited."
}
```

## First Prototype Name Rules

KNIHY / KANON

Confidence: `doc-crosschecked`

GotM Darujhistan prototype should safely display:

- canon Bridgeburner names already allowed in the mission
- role labels for Darujhistan NPCs
- spoiler-safe faction labels
- public place labels
- hidden owner fallbacks

Do not contradict:

- Do not use later Fiddler alias.
- Do not use Cutter for Crokus in GotM.
- Do not label the quiet contact network too explicitly before gate.
- Do not expose Claw, Cabal or Guild details through generic NPC names.

---

HRA / ADAPTACE

Allowed first prototype labels:

```json
[
  "Whiskeyjack",
  "Kalam",
  "Fiddler",
  "Quick Ben",
  "Test Ben",
  "City Guard",
  "Hired Knife",
  "Roof Watcher",
  "Guild Watcher",
  "Estate Servant",
  "Inn Regular",
  "Market Vendor",
  "Hidden City Mage",
  "Quiet Contact"
]
```

Forbidden first prototype labels:

```json
[
  "Strings",
  "Cutter",
  "ghost Bridgeburner",
  "new T'orrud Cabal member name",
  "new Moranth personal name",
  "new god name",
  "new Warren name"
]
```

## Next Production Steps

KNIHY / KANON

Confidence: `needs-audit`

Next canon audits:

1. Extract all Darujhistan named civilians, nobles, assassins, priests and mages from GotM.
2. Separate Daru personal names from titles, nicknames and role labels.
3. Audit Seven Cities political labels before using them in UI.
4. Audit Moranth color groups and whether personal names are ever safe.
5. Audit Tiste/Jaghut/Imass names separately, never as one ancient pool.

---

HRA / ADAPTACE

Next data steps:

1. Add resolver tests for mission display labels, witness lanes and discovered/undiscovered enemy labels.
2. Add alias resolver tests for Fiddler, Crokus, Sorry/Apsalar and hidden faction labels.
3. Extract Darujhistan name examples from GotM into an audited Daru pool.
4. Add `displayNameSource` conventions to future NPC, codex and dialogue records as they are created.
