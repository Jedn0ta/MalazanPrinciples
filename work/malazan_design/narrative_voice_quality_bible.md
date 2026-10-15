# Narrative Voice And Quality Audit Bible - Canon First

Canon-facing and game-facing rules for narration, scene text, dialogue review and fan-level canon quality control.

Purpose:

- define what "Malazan-feeling" narration means before quest text is written
- keep narrator voice separate from character voice
- prevent generic RPG exposition, heroic fantasy flattening and modern game banter
- create a repeatable audit process that catches contradictions before content is accepted
- make every later rewrite improve canon accuracy, spoiler safety and literary tone

Rule:

- Above every separator is book/canon synthesis or audit method.
- Below every separator is game adaptation.
- Do not imitate or quote long passages from the books.
- Do not treat memory, tone or fandom assumptions as proof; check against the corpus and mark uncertainty.
- When a contradiction is found, update the affected bible/registry and increment its audit status.

Related files:

- `dialogue_style_guide_bible.md`
- `languages_names_speech_registers_bible.md`
- `spoiler_era_policy_bible.md`
- `spoiler_schema_seed.json`
- `character_canon_bible_bridgeburners.md`
- `character_canon_bible_gardens_of_the_moon.md`
- `term_glossary_seed.json`

## Narrative Style Pillars

KNIHY / KANON

Confidence: `supported`

What the books establish:

- The narration is often close to a character's partial knowledge rather than clean omniscience.
- Large historical, divine and military forces are filtered through tired people, frightened people, compromised people and witnesses who may not understand the whole shape.
- Humor and horror can stand close together, especially among soldiers, sappers and survivors.
- Philosophical reflection matters, but it grows out of suffering, memory, witness, compassion, cruelty, duty, failure or exhaustion.
- The world feels layered: old ruins, older powers, buried crimes, broken empires, living cities and forgotten names press against the present.
- Power is rarely simple. Gods, Ascendants, mages, armies and ordinary mortals all act under limits, debts, ignorance and consequences.
- Mystery is often allowed to breathe. The books do not explain every force the moment it appears.

Do not contradict:

- Do not write a clean heroic quest narrator who explains everything.
- Do not make the narrator flatter than the characters.
- Do not turn every moral question into a simple good/evil prompt.
- Do not make gods or ancient beings ordinary villains with boss taunts.
- Do not turn military suffering into loot-flavored flavor text.
- Do not explain Warrens, Deck readings, possession or Ascendance with modern game-system metaphors in canon-facing narration.

Unknowns / audit notes:

- Each campaign region needs its own narrative register audit: Darujhistan, Seven Cities, Genabackis war zones, Letheras, Black Coral and late-series wastelands should not share one prose atmosphere.
- Czech localization must decide how much of the English term texture remains untouched.

---

HRA / ADAPTACE

Use three narration layers:

```json
{
  "narrationLayers": {
    "sceneClose": "limited viewpoint, sensory, uncertain, grounded in what the character can notice",
    "codex": "filtered historical/lore summary controlled by readerSpoilerSetting",
    "system": "short tactical UI, mechanically clear, never falsely omniscient about canon"
  }
}
```

Game writing rules:

- Mission openings should begin from place, pressure or immediate consequence, not lore lecture.
- Tactical prompts should be clear but dry; avoid cheerful tutorial voice.
- Codex text may be more reflective, but must still respect `readThroughBook`.
- Victory text should not celebrate massacre casually.
- Defeat text should feel like consequence, not arcade failure.
- Optional lore should be layered behind player curiosity, not forced through combat barks.

## Narrator vs Character Voice

KNIHY / KANON

Confidence: `supported`

Canon-facing distinction:

- Characters can be wrong, evasive, cruel, funny, naive or self-deceiving.
- Narration may stay close enough to them that the reader feels their limitation.
- Dialogue should not carry facts the speaker cannot know.
- Narration should not override a mystery that the book-era scene would preserve.

Do not contradict:

- Do not let Quick Ben's hidden knowledge leak through narrator certainty in early scenes.
- Do not let Sorry/Apsalar text name later clarity before the story gate permits it.
- Do not let a low-level Daru guard explain the secret structure of Darujhistan power.
- Do not let a tactical tooltip expose what only gods, Deck readers or late-book witnesses would know.

---

HRA / ADAPTACE

Text ownership tags:

```json
{
  "textOwnership": [
    "system",
    "missionNarrator",
    "closePovCharacter",
    "speakerDialogue",
    "codexHistorian",
    "editorOnly"
  ],
  "requiredChecks": [
    "whoKnowsThis",
    "whenDoTheyKnowThis",
    "isTheNameSpoilerSafe",
    "isThisNarratorAllowedToBeCertain"
  ]
}
```

Implementation rule:

- Every written line needs a `textOwnership` value.
- Every non-system line needs a `missionEra`.
- Any line that contains a hidden name, hidden role, death, survival, faction change, ascendance, possession, Deck role or god link needs `visibleFromBook`.

## Scene Text Rhythm

KNIHY / KANON

Confidence: `supported`

Malazan scene prose often moves through:

- concrete detail before full explanation
- pressure before history
- consequence before moral verdict
- silence before revelation
- human cost before spectacle
- layered memory rather than clean encyclopedia order

Do not contradict:

- Do not introduce a scene with a lore dump when fear, smell, rubble, heat, silence, movement or social tension would do the work.
- Do not reduce Darujhistan to "fantasy city" or Seven Cities to "desert level".
- Do not make every ancient location speak in the same solemn tone.

---

HRA / ADAPTACE

Preferred mission text shape:

```json
{
  "missionIntroShape": [
    "immediate sensory or tactical pressure",
    "who is present and what they can know",
    "short objective",
    "one implied larger tension",
    "no later-book explanation unless visibleFromBook allows it"
  ]
}
```

Use this for Darujhistan prototype:

- Start with alleys, rooftops, gaslight, civic wealth, hidden watchers, uncertain loyalties.
- Keep Bridgeburner text practical and tired.
- Keep city intrigue local unless story beats reveal deeper powers.
- Let Kruppe, Baruk, Rallick or Guild material shift the register when they enter.

## Character Speech Quality Rules

KNIHY / KANON

Confidence: `supported`

Quality target:

- Whiskeyjack should sound like quiet authority under cost.
- Kalam should sound controlled, observant and dangerous without performance.
- Fiddler should sound like an old sapper whose humor knows the blast radius.
- Quick Ben should sound clever and withheld, never like a tutorial wizard.
- Mallet should sound like a soldier-healer, not a priest.
- Sorry should feel wrong before she is explained.
- Kruppe should be ornate, comic and strategic, not random.
- Rallick should be sparse and local, not a Kalam copy.
- Crokus should begin young, local and not-yet-hardened.
- Baruk should be precise, educated and politically careful.
- Tool and Rake should be used sparingly; their speech should change the temperature of the scene.

Do not contradict:

- Do not make all Bridgeburners quip identically.
- Do not make every Daru NPC comic.
- Do not make Claw, Guild assassins and Kalam one interchangeable assassin voice.
- Do not make ancient beings pseudo-Shakespearean by default.

---

HRA / ADAPTACE

Every speaker profile needs:

```json
{
  "dialogueProfileFields": [
    "dialogueProfileId",
    "safeVisibleFromBook",
    "lineLength",
    "registerTags",
    "knowsByEra",
    "avoids",
    "silencePolicy",
    "spoilerRiskFields",
    "fanAuditStatus"
  ]
}
```

No final dialogue line is accepted until it passes:

- speaker knowledge check
- era/spoiler check
- register check
- generic fantasy removal
- UI clarity check if tactical
- fan-audit check

## Fan-Level Canon Audit

KNIHY / KANON

Confidence: `method`

Audit stance:

- Read every entry like an obsessive series reader trying to catch the mistake.
- Assume names, aliases, timing, power levels, visual details, wounds, affiliations and knowledge states are where mistakes hide.
- Treat "sounds plausible" as insufficient.
- Re-check against the relevant book context before upgrading any entry from `needs-audit`.

Audit questions:

- Is this true in this book, or only true later?
- Is this a fact from the text, or an inference?
- Did the speaker/POV know this at that moment?
- Does this flatten a complex character into a class archetype?
- Does this make a unique culture sound generic?
- Does this reveal a spoiler through name, portrait, tooltip, stat, skill or inventory item?
- Does the proposed game mechanic preserve the limit/cost/consequence from the books?
- Would a careful reader object to the visual, value, title, skill or relationship?

Do not contradict:

- Do not "fix" canon for gameplay above the separator.
- Do not promote an inferred note to `explicit`.
- Do not remove uncertainty just because a game system needs an answer.
- Do not use later-book corrections in early-book UI unless the selected book spine allows them.

---

HRA / ADAPTACE

Audit status ladder:

```json
{
  "auditStatus": {
    "seed": "initial design note; not canon locked",
    "doc-crosschecked": "checked against existing bible docs",
    "corpus-sampled": "checked with targeted corpus searches",
    "scene-audited": "checked against relevant scenes/book contexts",
    "fan-redteam-passed": "reviewed adversarially for contradictions, spoilers and flattening",
    "locked": "approved for implementation until new evidence appears"
  }
}
```

Versioning rule:

- Every bible/registry keeps a visible status in the index.
- When audit finds a contradiction, update the source file and note the fix in `auditNotes` or the index weak spots.
- Do not silently rewrite canon-facing fields without changing their confidence/status.
- Game-facing mechanics may remain provisional even when canon facts are locked.

Fan red-team checklist:

```json
[
  "book_order_spoiler_leak",
  "wrong_alias_for_era",
  "wrong_character_voice",
  "wrong_power_tier",
  "wrong_visual_detail",
  "generic_fantasy_language",
  "overexplained_mystery",
  "warren_as_mana",
  "munition_as_spell",
  "ascendant_as_normal_companion",
  "culture_flattened_to_one_trait",
  "combat_value_contradicts_story_role"
]
```

## First Audit Findings Applied

KNIHY / KANON

Confidence: `doc-crosschecked`

Initial quality decisions from current bibles and targeted corpus sampling:

- Kruppe must remain a special voice: comic surface, appetite, self-reference and misdirection conceal real strategic force.
- Bridgeburner speech must keep veteran exhaustion, old campaign memory, gallows humor and practical competence.
- Moranth communication should remain opaque, formal, clicked, silent or partially translated; do not over-humanize it.
- Whiskeyjack should carry restraint and burden, not heroic flourish.
- Fiddler/Sapper material should stay blast-aware and consequence-aware, not slapstick.
- Quick Ben/Test Ben must preserve withheld knowledge; Test Ben can simplify mechanics but cannot overwrite canon Quick Ben.

---

HRA / ADAPTACE

Immediate updates required:

1. Build `dialogue_register_seed.json` from the dialogue guide and this audit bible.
2. Add `textOwnership` to future mission, codex and bark records.
3. Add `fanAuditStatus` to future character/dialogue records.
4. Run fan red-team checks before any generated mission dialogue is marked implementation-ready.
