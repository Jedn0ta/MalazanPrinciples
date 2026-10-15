# Languages, Names And Speech Registers Bible - Canon First

Canon-facing first-pass bible for languages, scripts, accents, naming patterns, speech registers and game dialogue style.

Status: broad first-pass language and register inventory. Canon language, script, title, name and register rules now defer to [Languages, Scripts, Names and Speech - Canon Closure](languages_scripts_names_speech_canon_closure.md) and its [105-record scene catalog](languages_scripts_names_speech_scene_catalog.md). Complete character voices and invented game dialogue remain deferred.

Purpose:

- prevent generic fantasy dialogue
- keep cultures, regions and peoples linguistically distinct without inventing unsupported full languages
- support NPC writing, UI terminology, inscriptions, quest text, item names and voice direction
- separate book facts from game-facing adaptation

Rule:

- Above every separator is book/canon material or cautious synthesis.
- Below every separator is game adaptation.
- Do not invent a complete language unless the books provide enough basis.
- Use unknown languages as texture, barrier, history or mystery; do not turn them into random apostrophe-heavy names.
- If a term is book-authentic but context is uncertain, mark it for phrase audit before UI use.

Related files:

- `peoples_cultures_canon_bible.md`
- `places_geography_canon_bible.md`
- `character_canon_bible_bridgeburners.md`
- `character_canon_bible_gardens_of_the_moon.md`
- `warfare_armies_tactics_canon_bible.md`
- `magic_warrens_users_canon_bible.md`

Book IDs:

- `gotm`: Gardens of the Moon
- `dhg`: Deadhouse Gates
- `moi`: Memories of Ice
- `hoc`: House of Chains
- `mt`: Midnight Tides
- `bh`: The Bonehunters
- `rg`: Reaper's Gale
- `tth`: Toll the Hounds
- `dod`: Dust of Dreams
- `tcg`: The Crippled God

## Global Language Policy

KNIHY / KANON

Confidence: `supported`

What the books establish:

- The world is multilingual. Characters notice accents, tongues, old scripts, trader speech, tribal languages, imperial speech and elder inscriptions.
- Language often signals origin, class, history, danger or deception.
- Characters can pass as locals through clothing, accent and cultural behavior, but imperfect accent can betray them.
- Some inscriptions and ancient languages are not understood by ordinary characters.
- Language can be social power: court speech, military slang, priestly language, assassin signals, trader terms and scholarly references all matter.
- Some scenes treat language as memory, culture or metaphysics rather than just communication.

Do not contradict:

- Do not give everyone effortless mutual comprehension in every context.
- Do not make all non-Malazan speech ornamental gibberish.
- Do not flatten accent into comedy.
- Do not use modern game banter for ancient, priestly, military or ascendant figures.
- Do not invent vocabulary that looks "Malazan" but has no textual basis.

Unknowns / audit notes:

- This pass maps known language functions, not complete grammars.
- A later pass should extract every named term, exonym, demonym, rank, curse, prayer and proverb into a glossary.

---

HRA / ADAPTACE

Use language as a gameplay and writing layer:

- `understood`: player fully reads/hears it.
- `accented`: understood, but origin/social signal is shown in prose or tooltip.
- `partial`: player gets gist; details require skill, companion or item.
- `unknown`: shown as unreadable mark/sound until decoded.
- `ancient`: not simply foreign; may require scholar, mage, Deck role, elder entity or specific context.

Do not build a full conlang now. Instead:

- Use book-authentic terms where confirmed.
- Use untranslated labels sparingly.
- Use tooltips for unknown scripts.
- Give each culture a writing/speech profile, not a fake dictionary.

## Malazan / Imperial Speech

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Malazan army speech functions across mixed-origin soldiers and imperial command.
- `gotm`: characters explicitly speak Malazan; accents can reveal Seven Cities or other origins.
- `dhg`: imperial occupation in Seven Cities creates code-switching between Malazan soldiers, locals and rebels.
- `bh`: imperial soldiers from many backgrounds share army slang, rank speech and marine/sapper idiom.

What the books establish:

- Malazan speech is a practical imperial/military lingua franca.
- It does not erase origin. Speakers retain Wickan, Seven Cities, Kanese, Falari, Dal Honese or other signals.
- Army slang and profanity are culturally important.
- Rank speech matters, but veteran familiarity often cuts through formal hierarchy.

Do not contradict:

- Do not write every Malazan soldier with the same voice.
- Do not make imperial speech overly polished.
- Do not make soldiers explain their own slang like tutorial text.

---

HRA / ADAPTACE

Dialogue rules:

- Malazan regulars: practical, clipped, profane when stressed, rank-aware but informal among veterans.
- Bridgeburners: dry humor, fatalism, understated affection, tactical shorthand.
- Officers: vary by character; Dujek/Whiskeyjack style should feel different from Tayschrenn/Tavore/Paran.

UI:

- Common commands can be plain: `Move`, `Attack`, `Wait`, `End Turn`.
- Character skills should use book-flavored labels only if the phrase is audited.
- Avoid pseudo-old English for Malazans.

## Seven Cities Languages And Accents

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Seven Cities accent is recognized in Malazan contexts.
- `dhg`: Fiddler and Kalam navigate Seven Cities through accent, disguise, local speech and cultural cues.
- `dhg`: terms such as `Mezla` and local/tribal identities operate as political language in rebellion context.
- `dhg`: Debrahl, Oral, Arak, Tano and other regional/cultural identifiers appear with distinct speech and customs.

What the books establish:

- Seven Cities is not one language/culture block.
- Local terms identify Malazans, tribes, rebels, priests, cities, deserts and social roles.
- Accent can expose or protect a character.
- Kalam's relationship to Seven Cities speech is deep; he is not an outsider tourist.
- Fiddler can imitate or use local speech, but not perfectly in every context.

Do not contradict:

- Do not make Seven Cities NPCs all sound the same.
- Do not write Kalam as generic imperial only.
- Do not use Seven Cities words without political context.

Unknowns / audit notes:

- Need glossary pass for `Mezla`, `Dosii/Dosu`, `Debrahl`, `Oral`, `Arak`, `Tano`, `Raraku`, `Whirlwind`, `Dryjhna`, `Sha'ik`, city demonyms and tribal identifiers.

---

HRA / ADAPTACE

Gameplay uses:

- Disguise checks may use `accentQuality`, `localKnowledge`, `clothing`, `gesture`, `tribalCustom`.
- Kalam gets strong bonuses in Seven Cities language/cultural reads.
- Fiddler can attempt soldier/sapper improvisation but risks accent exposure.
- Crokus/Cutter should be visibly weaker in Seven Cities linguistic situations early.

Writing:

- Use a few confirmed terms; let social reactions carry the rest.
- Avoid phonetically spelling accents unless the text directly supports a strong speech marker.

## Daru / Darujhistan Speech And Script

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Darujhistan has Daru districts and Daru people.
- `gotm`: cursive Daru is explicitly distinguished from an unknown lettering on an object.
- `gotm`: Kruppe, Crokus, Murillio, Rallick, Coll, Baruk and other Darujhistan characters occupy distinct social registers.
- `gotm`: Darujhistan is full of tiers, nobles, council politics, guilds, rooftops, assassins and underworld language.

What the books establish:

- Daru is a local cultural/linguistic identity, not just a city label.
- Written Daru exists and can be recognized by locals.
- Darujhistan speech varies by class and role: thief, noble, alchemist, assassin, priest, councilor, merchant, servant.
- Kruppe is a special speech case: verbose, self-performing, comic mask over intelligence.

Do not contradict:

- Do not make every Daru NPC speak like Kruppe.
- Do not make Darujhistan speech generic medieval courtly speech.
- Do not use Daru script for every ancient inscription.

---

HRA / ADAPTACE

Prototype uses:

- Daru script can appear on signs, guild marks, civic notices, wine labels, noble crests and shop ledgers.
- Unknown scripts should look visually different from Daru.
- Local thief/assassin paths can require Daru literacy or street vocabulary.

Speech registers:

- Kruppe: ornate, self-referential, evasive, comic and strategic.
- Crokus: young thief, local, impulsive; less polished than nobles.
- Rallick: sparse, controlled, lethal, city-assassin practical.
- Murillio: social, court-adjacent, smoother and warmer.
- Baruk: precise, educated, calm, politically careful.
- Coll: fallen noble register, grief and dignity under ruin.

## Moranth Language And Silence

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Paran experiences Moranth speech as incomprehensible.
- `gotm`: Moranth riders use clicked commands.
- `gotm`: Moranth often remain silent or give little away; helmets/armor and social distance reinforce mystery.
- `gotm`: Green/Black Moranth color and clan/legion distinctions matter.

What the books establish:

- Moranth communication is not easily readable to outsiders.
- Clicked commands are part of their audible tactical presence.
- Moranth speech and silence support their alien social distance from Malazans.
- The alliance with the Empire does not make them culturally transparent.

Do not contradict:

- Do not give Moranth casual human banter.
- Do not treat Moranth color groups as cosmetic only.
- Do not invent full Moranth vocabulary before audit.

---

HRA / ADAPTACE

Use:

- Moranth NPCs can communicate through brief translated lines, pauses, clicks and body orientation.
- Tooltips can say `Moranth command clicks - not understood` when appropriate.
- Moranth mission dialogue should feel formal, compressed and culturally opaque.
- Moranth munitions labels may be Malazan names, not necessarily Moranth original terms.

## Tiste Languages

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Tiste Andii are associated with Kurald Galain, Moon's Spawn and Anomander Rake; scholars reference Jaghut writings when discussing Tiste peoples.
- `dhg`: Gothos's Folly is used as a source about three Tiste peoples.
- `mt`: Tiste Edur dominate the early frame; Edur speech, prayer and cadence of grief appear; a "language of night" is close kin to Edur.
- `mt`: a line explicitly says an apparition speaks in the language of the Tiste.
- Later books expand Tiste Andii, Edur and Liosan metaphysical/cultural distinctions.

What the books establish:

- Tiste peoples are linguistically and metaphysically connected but not interchangeable.
- Edur, Andii and Liosan identity is tied to elder history and warrens/realms.
- Tiste speech can carry antiquity, ritual, grief and power.

Do not contradict:

- Do not make all Tiste sound identical.
- Do not use Edur phrasing for Andii without reason.
- Do not give early Darujhistan street NPCs fluent Tiste knowledge unless established.

Unknowns / audit notes:

- Tiste Liosan language/speech needs focused later audit.
- Exact relation among Andii/Edur/Liosan languages requires `mt`, `rg`, `tth`, `dod`, `tcg` pass.

---

HRA / ADAPTACE

Use:

- Tiste inscriptions and speech should be rare and high-signal.
- Andii speech: restrained, old, often formal or weary; not melodramatic.
- Edur speech: tribal/ritual/political registers, grief cadence, oath and blood language; audit per scene.
- Liosan speech: lock until deeper audit.

## Jaghut, Imass And Elder Scripts

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Gothos's Folly and Jaghut writings are ancient scholarly sources.
- `gotm`: menhir language can be unfamiliar yet communicates broadly in a supernatural or ancient context.
- `mt`: a Jaghut phrase is identified as Jaghut.
- `moi`: Imass / T'lan Imass / Tellann contexts tie language, memory, stone and ancient war.
- Multiple books: elder language often appears as inscription, ritual, scholarly fragment or ancient memory rather than everyday speech.

What the books establish:

- Jaghut language has textual/scholarly afterlife through Gothos and ancient writings.
- Imass/T'lan Imass language is tied to extreme age, ritual, memory and Tellann contexts.
- Ancient inscriptions may not be readable even to educated mortals.

Do not contradict:

- Do not make Jaghut a common tavern language.
- Do not use elder scripts as decorative wallpaper.
- Do not make Tool speak like a normal soldier.

---

HRA / ADAPTACE

Use:

- Jaghut inscriptions: cold, scholarly, ancient, dangerous; require Baruk/Mammot/Tattersail/Tool-like knowledge depending on context.
- Imass/Tellann marks: memory, bone, dust, stone, ritual and oath contexts.
- Tool speech: sparse, literal, ancient perspective, not robotic comedy.
- Elder inscriptions can become exploration gates: `unreadable`, `partially read`, `dangerous to read`.

## Letherii, Edur, Nerek And Western Context

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `mt`: Letherii and Tiste Edur contact creates translation, treaty, slave, debt and cultural misunderstanding layers.
- `mt`: Letherii civilization treats debt almost like a social language.
- `mt`: the Nerek are explicitly discussed as having language layers, including an old dialect with trader words; two languages are mentioned.
- `mt` / `rg`: Tehol/Bugg/Letheras speech is economically, socially and satirically distinct.

What the books establish:

- Lether is linguistically and socially different from Malazan-controlled regions.
- Letherii speech is tied to debt, contract, bureaucracy, trade and class.
- Edur and Letherii misread each other culturally and politically.
- Nerek language history shows that conquered/subjugated peoples can have layered, surviving speech traditions.

Do not contradict:

- Do not use Letherii speech in early Darujhistan prototype unless a character from that context appears.
- Do not make Letherii simply "rich city people."
- Do not erase Nerek language survival into generic slave speech.

---

HRA / ADAPTACE

Use later:

- Letherii NPCs: contract language, debt idioms, status anxiety, commerce as morality.
- Tehol: weaponized economic absurdity and verbal misdirection.
- Bugg: humble register masking cosmic depth.
- Nerek: oppressed/submerged language profile; do not reduce to broken speech.

## Name And Term Handling

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Names often carry region, class, people, history or chosen identity.
- Some characters have aliases or later names: Fiddler/Strings, Crokus/Cutter, Sorry/Apsalar.
- Titles can matter as much as names: Adjunct, High Fist, Clawmaster, Destriant, Mortal Sword, Shield Anvil, Master of the Deck.
- Epithets, god roles and Deck titles are not cosmetic.

Do not contradict:

- Do not freely rename canon characters.
- Do not use later aliases before the era supports them.
- Do not put all fantasy names through the same apostrophe-heavy style.
- Do not use Deck/God titles as class names unless the character truly has that role.

---

HRA / ADAPTACE

Data model:

```json
{
  "characterId": "fiddler",
  "displayNameByEra": {
    "gotm": "Fiddler",
    "bh": "Strings / Fiddler"
  },
  "trueName": "Fiddler",
  "aliases": ["Strings"],
  "doNotUseBeforeEra": {
    "Strings": "bonehunters-era"
  }
}
```

For generated NPCs:

- Use culture-specific name pools only after audit.
- If a culture's naming patterns are not audited, make fewer named NPCs and more titled/role NPCs.
- Never "Malazanize" names by random punctuation.

## Character Speech Register Seeds

KNIHY / KANON

Confidence: `supported`

Register seeds:

- Whiskeyjack: restrained commander; tired, practical, morally weighted; understated warmth.
- Kalam: terse, dangerous, dry; Seven Cities background and assassin pragmatism.
- Fiddler: sapper fatalism, old soldier humor, sudden moral clarity; not a clown.
- Quick Ben: evasive, clever, layered, often underplays knowledge; never fully transparent.
- Mallet: healer responsibility, guilt, soldier bluntness.
- Kruppe: verbose self-performance; appetite and absurdity used as mask.
- Rallick: sparse, controlled, lethal city-assassin register.
- Murillio: social, elegant, human; courtly without being foolish.
- Baruk: educated, measured, politically aware.
- Tattersail: soldier-mage, weary, observant, humane.
- Lorn: imperial authority, internal strain, restrained severity.
- Tool: ancient, economical, literal, not sentimental in modern terms.
- Anomander Rake: compressed authority, old grief, formal danger.
- Coltaine: harsh Wickan command presence; actions often speak before explanation.
- Duiker: historian register, reflective but grounded in witnessed suffering.
- Tehol: comic economic precision, deliberate social sabotage.
- Bugg: servant humility masking impossible knowledge.
- Karsa: direct, forceful, worldview-shattering declarations; avoid making him simple.
- Icarium: gentle, dangerous absence and memory tension.
- Mappo: protective, sorrowful, grounded Trell weight.

Do not contradict:

- Do not make every clever character sound like Kruppe.
- Do not make every ancient character archaic in the same way.
- Do not turn soldier dialogue into modern action-movie banter.

---

HRA / ADAPTACE

Dialogue tags:

```json
{
  "speechProfile": {
    "whiskeyjack": ["understated", "command", "weary_moral_weight"],
    "kalam": ["terse", "dry", "threat_read"],
    "fiddler": ["sapper", "fatalist", "plainspoken"],
    "quick_ben": ["evasive", "layered", "quietly_worried"],
    "kruppe": ["verbose", "performative", "misdirection"]
  }
}
```

Use in quests:

- Generate first draft normally.
- Then run a "register pass": remove generic fantasy phrases, adjust rhythm per speaker, ensure terms match era and culture.

## UI, Glossary And Player Comprehension

KNIHY / KANON

Confidence: `inferred`

Canon basis:

- The books often let unfamiliar terms stand, then clarify through context.
- Misunderstanding, partial knowledge and wrong assumptions are core Malazan experiences.
- Characters know different things based on origin, education, age, power and trauma.

Do not contradict:

- Do not over-explain every term in dialogue.
- Do not make all lore visible in the UI before discovery.
- Do not reveal secret identities through tooltips.

---

HRA / ADAPTACE

Glossary states:

- `unknown`: term appears, no definition yet.
- `rumor`: partial or possibly wrong meaning.
- `known`: stable player-facing definition.
- `secret`: hidden until story unlock.
- `spoilerLocked`: blocked by era/mission.

Example:

```json
{
  "term": "Talon",
  "state": "secret",
  "visibleDefinition": "An old word whispered around imperial assassinations.",
  "fullDefinitionUnlock": "dhg-talon-audit"
}
```

## Next Audit Tasks

KNIHY / KANON

Confidence: `needs-audit`

Priority audits:

- Build `term_glossary_seed.json` from confirmed book terms.
- Extract all named languages and scripts by book.
- Extract all accents/dialects explicitly described.
- Build culture-specific name pools with source contexts.
- Audit Seven Cities terms before using them in UI.
- Audit Daru script/use in Darujhistan props.
- Audit Moranth color groups and communication.
- Audit Tiste Andii/Edur/Liosan language relation.
- Audit Jaghut and Imass inscription contexts.
- Build character-by-character speech register sheets for playable and major NPCs.

---

HRA / ADAPTACE

Suggested next docs:

- `visual_do_not_break_bible.md`
- `term_glossary_seed.json`
- `dialogue_style_guide_bible.md`
- `name_generation_rules_bible.md`
- `inscriptions_and_scripts_visual_bible.md`
