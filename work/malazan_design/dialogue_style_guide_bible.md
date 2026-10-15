# Dialogue Style Guide Bible - Canon First

Canon-facing and game-facing guide for dialogue, barks, tooltips, quest text and character voice.

Purpose:

- prevent generic fantasy dialogue
- keep Malazan, Daru, Bridgeburner, assassin, mage, noble and ancient voices distinct
- preserve book-era spoiler gates in names, aliases, titles and implied knowledge
- give writers and future generators concrete do/do-not rules before quest writing begins
- separate canon speech evidence from game adaptation

Rule:

- Above every separator is book/canon material or cautious synthesis.
- Below every separator is game adaptation.
- Do not imitate long passages from the books.
- Do not invent full languages or dialects where the books do not support them.
- Use `term_glossary_seed.json` for spelling, protected original terms and spoiler gates.

Related files:

- `languages_names_speech_registers_bible.md`
- `term_glossary_seed.json`
- `character_canon_bible_bridgeburners.md`
- `character_canon_bible_gardens_of_the_moon.md`
- `spoiler_schema_seed.json`
- `character_state_registry_seed.json`

## Global Dialogue Policy

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Voice is social, historical and political. Origin, class, service, trauma, age, office and secrecy shape how a character speaks.
- Malazan soldiers and Bridgeburners use practical speech, black humor, rank familiarity and tactical shorthand.
- Darujhistan characters vary strongly by class and role: thief, noble, assassin, servant, alchemist, councilor, inn circle and hidden power do not share one voice.
- Kruppe is a special case: verbosity, appetite, absurdity and self-performance hide intelligence and control.
- Ancient figures and Ascendant-scale powers should not sound like ordinary quest NPCs.
- Silence can be a voice: Moranth, assassins, Claw and certain veterans may communicate more through timing, omission and gesture than exposition.

Do not contradict:

- Do not make everyone witty in the same way.
- Do not turn soldier dialogue into modern action-movie banter.
- Do not make every clever character sound like Kruppe.
- Do not make ancient characters all use the same archaic register.
- Do not reveal later aliases, deaths, power structures or divine roles through casual dialogue.
- Do not make tutorial text sound like a character suddenly explaining game systems out of character.

Unknowns / audit notes:

- Exact recurring phrases, curses, proverbs and rank slang need phrase-level audit before final UI lock.
- Official Czech translation choices must be audited before localization lock.

---

HRA / ADAPTACE

Dialogue writing workflow:

1. Write the functional line in plain terms.
2. Assign speaker profile and mission era.
3. Check `term_glossary_seed.json` for protected terms.
4. Check `spoiler_schema_seed.json` for visible names and hidden fields.
5. Do a register pass: rhythm, silence, rank familiarity, class, danger, humor.
6. Remove exposition the speaker would not say.

Dialogue line schema:

```json
{
  "lineId": "wj_darujhistan_001",
  "speakerId": "whiskeyjack",
  "missionEra": "gotm-darujhistan",
  "visibleFromBook": "gotm",
  "storyBeatGate": null,
  "registerTags": ["bridgeburner", "commander", "dry", "tactical"],
  "lineType": "bark / banter / quest / codex / tooltip",
  "text": "Draft line goes here.",
  "spoilerFields": []
}
```

## Spoiler-Safe Naming And Titles

KNIHY / KANON

Confidence: `supported`

Canon basis:

- Names, aliases and titles often reveal state changes, identity shifts, divine roles or later story position.
- Examples already tracked include Fiddler/Strings, Crokus/Cutter, Sorry/Apsalar, Deck roles and later Bridgeburner states.
- Some titles are not decorative: Adjunct, High Fist, Clawmaster, Master of the Deck, Destriant, Mortal Sword, Shield Anvil and similar roles carry power and context.

Do not contradict:

- Do not use later aliases before the era supports them.
- Do not turn hidden titles into casual labels.
- Do not let bark lines spoil future deaths or faction changes.
- Do not make debug-like internal IDs visible to the player.

---

HRA / ADAPTACE

Rules:

- In `gotm-darujhistan`, use `Fiddler`, not `Strings`.
- In `gotm-darujhistan`, use `Crokus`, not `Cutter`.
- In early `gotm`, use `Sorry` unless the current story beat allows more.
- For Claw identity, allow fallback labels such as `imperial assassin` until revealed.
- For hidden city powers, use mundane labels until discovered: `old ward`, `quiet contact`, `locked cellar`, `city killer`.

UI text must use:

- `preferredDisplay` from `term_glossary_seed.json`
- `visibleFromBook`
- `storyBeatGate`
- fallback text when hidden

## Bridgeburner Voice

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Bridgeburners are old campaign survivors shaped by attrition, ugly orders, Raraku, Blackdog, Pale and Darujhistan.
- Their humor is dry, fatalistic and often practical.
- They distrust authority but respect competence.
- Affection is usually understated rather than sentimental.
- They talk like soldiers who know the work, not like heroic adventurers.

Do not contradict:

- Do not make them clean heroic knights.
- Do not make them rebellious teenagers.
- Do not make every Bridgeburner equally crude or equally funny.
- Do not make every sapper identical.
- Do not expose late mythic/ghost/ascendant Bridgeburner implications in first-book dialogue.

---

HRA / ADAPTACE

Register tags:

```json
{
  "bridgeburner": ["dry", "practical", "rank-familiar", "tactical-shorthand", "old-campaign-memory"],
  "sapper": ["gallows-humor", "blast-risk-aware", "inventory-conscious", "understated-panic"],
  "commander": ["short", "weighs-cost", "calm-under-pressure"]
}
```

Good tendencies:

- Short tactical assessments.
- Humor after danger is understood, not before.
- Threats stated as logistics or odds.
- Emotion shown by action or terse concern.

Avoid:

- "For glory."
- modern sarcasm spam
- heroic monologues
- tutorial exposition in soldier voice

## Core Party Speech Profiles

KNIHY / KANON

Confidence: `supported`

Canon-facing profiles:

- Whiskeyjack: calm authority, quiet burden, reads people, avoids theatrical command.
- Kalam: controlled, direct, politically aware, Seven Cities identity, lethal without bragging.
- Fiddler: sapper fatalism, old soldier intuition, Moranth munition caution, humor under pressure.
- Quick Ben: evasive, layered, half-truths, hidden planning, refuses full disclosure.
- Mallet: soldier-healer, practical care, burden around wounds and responsibility.
- Trotts: Barghast identity and physical presence; not generic brute. Exact speech needs audit.
- Sorry: unsettling, not normal recruit; possession context must be story-gated.

Do not contradict:

- Do not make Whiskeyjack flashy.
- Do not make Kalam a ninja caricature.
- Do not make Fiddler a cheerful grenade clown.
- Do not let Quick Ben explain all his secrets.
- Do not make Mallet a temple priest voice.
- Do not make Sorry cute and harmless.

---

HRA / ADAPTACE

Speaker rules:

```json
{
  "whiskeyjack": {
    "lineLength": "short_to_medium",
    "tone": ["calm", "dry", "weighted"],
    "avoids": ["boasting", "big speeches", "clean hero rhetoric"]
  },
  "kalam_mekhar": {
    "lineLength": "short",
    "tone": ["controlled", "dangerous", "political"],
    "avoids": ["flashy assassin talk", "magic bragging", "cartoon menace"]
  },
  "fiddler": {
    "lineLength": "short_to_medium",
    "tone": ["sapper", "fatalistic", "old-soldier"],
    "avoids": ["slapstick explosives", "infinite grenade jokes"]
  },
  "quick_ben": {
    "lineLength": "medium",
    "tone": ["evasive", "clever", "calculated"],
    "avoids": ["full explanation", "generic wizard lecture"]
  },
  "mallet": {
    "lineLength": "short_to_medium",
    "tone": ["field-healer", "tired", "practical"],
    "avoids": ["holy priest sermon"]
  },
  "sorry": {
    "lineLength": "very_short",
    "tone": ["flat", "unsettling", "withheld"],
    "avoids": ["cute rogue", "open possession exposition"]
  }
}
```

Bark examples as functional patterns, not final lines:

- Whiskeyjack: identify risk, give a quiet order, keep squad steady.
- Kalam: name the opening, the exit, or the mistake.
- Fiddler: mention fuse, distance, blast, or bad odds.
- Quick Ben: imply he knows more; refuse the whole answer.
- Mallet: state what can be patched and what cannot.

## Daru And Darujhistan Registers

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Daru is a local identity, not just a city label.
- Written Daru exists and can be recognized by locals.
- Darujhistan has thieves, nobles, council politics, guilds, assassins, taverns, mages and servants.
- Darujhistan speech varies by class and role.

Do not contradict:

- Do not make every Daru NPC sound like Kruppe.
- Do not make Darujhistan generic medieval court speech.
- Do not use Daru script for every ancient inscription.
- Do not make all city NPCs equally informed about hidden powers.

---

HRA / ADAPTACE

Register map:

```json
{
  "daru_thief": ["local", "quick", "practical", "status-aware"],
  "daru_noble": ["polished", "indirect", "status-conscious", "performative-civility"],
  "daru_servant": ["observant", "careful", "indirect-knowledge"],
  "daru_guard": ["public-order", "underpaid-or-formal", "not-elite-army"],
  "daru_merchant": ["transactional", "rumor-aware", "risk-calculating"],
  "daru_assassin": ["sparse", "controlled", "contract-aware", "route-aware"],
  "daru_cabal_mage": ["precise", "guarded", "educated", "politically-careful"]
}
```

Use Daru flavor through:

- who knows which route
- who avoids which name
- who speaks around a fact
- who can read local signs
- who treats a noble, thief or mage as dangerous

Avoid:

- fake universal Daru slang
- apostrophe-heavy invented vocabulary
- making every tavern line comic

## Kruppe

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Kruppe weaponizes language, appetite, self-caricature, misdirection and dream logic.
- His foolishness is a mask, not weakness.
- He is verbose and comic, but his verbosity hides information and controls tempo.
- He is tied to Darujhistan hidden networks and dream/fate pressure.

Do not contradict:

- Do not make Kruppe a weak joke unit.
- Do not make his verbosity meaningless filler.
- Do not make every clever character sound like him.
- Do not reveal late K'rul or Eel context without era/story gates.

---

HRA / ADAPTACE

Kruppe line rules:

- Let him answer sideways.
- Let appetite and politeness conceal threat or knowledge.
- Let the useful information be embedded, not highlighted.
- Make his comedy change the room; it should not pause the story.
- Keep lines shorter in combat barks than in social scenes.

Structure:

```json
{
  "kruppeLineShape": [
    "self-reference or appetite mask",
    "apparently irrelevant turn",
    "buried useful warning",
    "deniable exit"
  ]
}
```

## Assassin, Claw And Covert Speech

KNIHY / KANON

Confidence: `supported`

Canon basis:

- Darujhistan assassins are not the same as Kalam or the Claw.
- The Claw are imperial secret police, spies and killers tied to Laseen's apparatus.
- Rallick is sparse, controlled and socially embedded in city revenge/politics.
- Kalam is imperial/Seven Cities/Bridgeburner-scale and should not be flattened into a city rogue.

Do not contradict:

- Do not make every assassin a hooded rogue.
- Do not make Claw operations honorable duels.
- Do not make Kalam loyal to the Claw as an organization.
- Do not identify a hidden Claw cell in player-facing text before the story permits it.

---

HRA / ADAPTACE

Speech and silence:

- Guild assassin: contract, route, patience, local knowledge.
- Claw: minimal, state-purpose, coded threat, little personality unless named.
- Kalam: fewer words, heavier implication, personal judgment.
- Rallick: direct, controlled, city-contextual.

Fallback labels:

- `Claw` hidden: `imperial assassin`
- `Assassins' Guild` hidden: `city killer` or `roof watcher`
- hidden target contract: `marked name`, not full political contract

## Mages, Warrens And Technical Magic Speech

KNIHY / KANON

Confidence: `supported`

Canon basis:

- Warrens are not generic mana.
- Mages vary widely by training, power and political role.
- Quick Ben is exceptional and must not define the average mage.
- Tattersail is a soldier-mage and Deck reader with Pale trauma.
- Baruk is precise, educated and politically careful.

Do not contradict:

- Do not have every mage explain magic in the same way.
- Do not make Warren use feel free, safe or purely technical.
- Do not reveal Quick Ben's hidden structure in casual lines.
- Do not turn Deck readings into a perfect scanner.

---

HRA / ADAPTACE

Magic dialogue should mention:

- cost
- residue
- risk
- uncertainty
- attention from others
- terrain or object interaction

UI/tooltips:

- Use clean functional language for the player.
- Use character voice only where the speaker is explicitly speaking.
- For `Warren Draw`, warn without overexplaining hidden metaphysics.

Example pattern:

```json
{
  "tooltip": "Warren Draw risk: casting here may interact with armed munitions.",
  "quickBenBarkShape": "short warning, evasive cause, immediate instruction"
}
```

## Moranth Communication

KNIHY / KANON

Confidence: `supported`

Canon basis:

- Moranth speech is difficult for outsiders.
- Clicked commands, silence, armor and social distance matter.
- Moranth color groups and communication are not cosmetic only.

Do not contradict:

- Do not give Moranth casual human banter.
- Do not invent a full Moranth vocabulary without audit.
- Do not make Moranth munitions labels necessarily original Moranth words; Malazan names may be in use.

---

HRA / ADAPTACE

Rules:

- Use silence, gesture and short translated lines.
- Tooltips may say `Moranth command clicks - not understood`.
- If translated, keep lines formal and compressed.
- Let Malazan characters misunderstand or only partially understand when appropriate.

## Ancient And Scenario-Scale Voices

KNIHY / KANON

Confidence: `supported`

Canon basis:

- Tool, Rake, Raest, gods, Ascendants and ancient powers should not sound like normal quest NPCs.
- Tool is sparse, literal and ancient, not comic undead.
- Rake should carry compressed authority, old grief and formal danger.
- Raest and similar forces should be scenario pressure, not ordinary villain banter.

Do not contradict:

- Do not make Rake a normal companion quipper.
- Do not make Tool a skeleton joke.
- Do not make Raest a monster with generic boss taunts.
- Do not use later emotional arcs before spoiler gates allow them.

---

HRA / ADAPTACE

Voice rules:

- Fewer lines, higher weight.
- Avoid explaining everything.
- Let environment, silence and other characters' reactions carry scale.
- Use scenario UI where needed instead of forcing casual banter.

Scenario text:

```json
{
  "scenarioForceLinePolicy": "one line should change the perceived rules of the scene",
  "avoid": ["loot threat", "boss arena taunt", "joke bark"]
}
```

## UI, Tutorial And Tooltip Voice

KNIHY / KANON

Confidence: `inferred`

Canon does not define UI, but UI can still contradict canon by leaking terms, aliases or simplified falsehoods.

Do not contradict:

- Do not use later aliases in tooltips.
- Do not present munitions as spells.
- Do not present Warrens as mana.
- Do not reveal hidden faction owners before discovery.

---

HRA / ADAPTACE

UI layers:

- `mechanical`: plain and short; e.g. movement cost, range, damage, line of sight.
- `speaker`: character voice, only when a character is actually speaking.
- `codex`: filtered by `readThroughBook`, `visibleFromBook` and `storyBeatGate`.
- `debug`: never player-visible if it contains spoilers.

Tooltip rules:

- Use glossary `preferredDisplay`.
- Explain only what the current reader/spoiler state permits.
- If exact lore is hidden, show functional fallback.
- Keep combat tooltips short enough for tactical use.

## Dialogue QA Checklist

KNIHY / KANON

Confidence: `inferred`

Canon-facing questions:

- Does this speaker know this fact in this era?
- Would this speaker use this title/name now?
- Does the line reveal a later death, alias, faction shift or power ceiling?
- Does the register fit culture, class, profession and relationship?
- Is silence more accurate than explanation?

---

HRA / ADAPTACE

Validation checklist:

```json
[
  {
    "ruleId": "line_missing_mission_era",
    "severity": "error"
  },
  {
    "ruleId": "later_alias_in_early_line",
    "severity": "error"
  },
  {
    "ruleId": "speaker_knows_hidden_fact",
    "severity": "error"
  },
  {
    "ruleId": "generic_fantasy_register",
    "severity": "warning"
  },
  {
    "ruleId": "kruppe_register_leak",
    "severity": "warning"
  },
  {
    "ruleId": "moranth_overtranslated",
    "severity": "warning"
  },
  {
    "ruleId": "warren_as_mana",
    "severity": "error"
  },
  {
    "ruleId": "munition_as_spell",
    "severity": "error"
  }
]
```

Next production steps:

1. Create `dialogue_register_seed.json` for structured speaker tags.
2. Add `dialogueProfileId` to `character_state_registry_seed.json`.
3. Create first Darujhistan mission barks for `darujhistan_alley_test_01`.
4. Build a spoiler-safe codex/tutorial text pass using `term_glossary_seed.json`.
