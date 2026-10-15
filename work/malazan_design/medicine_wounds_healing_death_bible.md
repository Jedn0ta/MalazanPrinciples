# Medicine, Wounds, Healing And Death Bible - Canon First

Canon-facing and game-facing bounded audit for wounds, field medicine, Denul healing, triage, death, lasting injury and incapacitation. Mundane care and bodily-state evidence are scene-audited below; the complete Denul/High Denul practitioner map remains open.

Purpose:

- prevent combat from becoming generic HP loss and full-heal loops
- keep magical healing powerful but limited, costly and context-sensitive
- separate mundane care, Denul healing, priestly/cult healing and supernatural death states
- preserve lasting consequences such as Whiskeyjack's leg
- define game rules for downed, wounded, scarred, dying and dead states without contradicting the books

Rule:

- KNIHY / KANON records book-established or cautiously supported wound/healing facts.
- HRA / ADAPTACE translates them into playable health, injury and recovery systems.
- Healing may stabilize and restore function, but it must not automatically erase story wounds, trauma, resource shortage or death.
- If a wound, death or recovery is story-critical, mechanics must defer to book-era gates.

Related files:

- `character_canon_bible_bridgeburners.md`
- `character_state_registry_seed.json`
- `attribute_model.md`
- `item_canon_bible.md`
- `quest_and_mission_adaptation_bible.md`
- `darujhistan_mission_seed_gotm.json`
- `canon_evidence_index_seed.json`
- `spoiler_schema_seed.json`

## Core Healing Principle

KNIHY / KANON

Confidence: `corpus-sampled`

Evidence anchors:

- `gotm`: Mallet is identified as the squad's healer.
- `gotm`: Mallet's Denul skills are discussed in first-book scenes.
- `moi`: Denul is explicitly framed as a healing path.
- `bh`: healer shortages and High Denul references show that healing capacity, skill and availability matter.

What the books establish:

- Healing can be magical through Denul.
- Healing can also be mundane: cleaning, sealing, salves, treatment, rest and field care.
- Healers are specialists and limited resources.
- Healing does not make war clean.
- A healer may recognize danger, corruption, possession, wrongness or a wound's deeper nature.

Do not contradict:

- Do not treat healing as a universal potion button.
- Do not make every priest a healer.
- Do not make every mage capable of Denul healing.
- Do not let Denul erase all consequences without cost or story permission.

Unknowns / audit notes:

- Need full Denul user list and High Denul capability audit.
- Need exact Mallet wound scenes in GotM, MoI and later books.
- Need distinction among Denul, High Denul, mundane healers, witches, warlocks, priests and spirit/ritual healing.

---

HRA / ADAPTACE

Core model:

```json
{
  "healingKinds": [
    "mundaneStabilization",
    "fieldSurgery",
    "DenulHealing",
    "HighDenulHealing",
    "ritualOrSpiritHealing",
    "divineIntervention",
    "undeadOrAscendantRuleBreak"
  ],
  "defaultRule": "Healing restores tactical function before it erases consequences."
}
```

Game rules:

- Healing first stabilizes.
- Healing second reduces wound severity.
- Healing third restores action economy.
- Healing only rarely removes a scar, lost limb, poisoned warren damage or story wound.
- Severe wounds may become character-state flags.

## Wound State Ladder

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Soldiers keep fighting wounded.
- Some wounds are clean battlefield injuries; others are magical, poisoned, spiritual, ritual or metaphysical.
- Pain, blood loss, shock, exhaustion and infection-like consequences matter.
- War often continues even when healers are short or overwhelmed.

Do not contradict:

- Do not make a unit fully healthy the moment HP rises above zero.
- Do not make every downed unit dead.
- Do not make all injuries equal.
- Do not treat magical and mundane wounds identically.

---

HRA / ADAPTACE

Wound ladder:

```json
[
  {
    "state": "scratched",
    "combatEffect": "minor",
    "healingNeed": "none_or_rest"
  },
  {
    "state": "wounded",
    "combatEffect": "reduced_action_or_accuracy",
    "healingNeed": "fieldCare_or_minorDenul"
  },
  {
    "state": "bleeding",
    "combatEffect": "turn_timer_before_downed",
    "healingNeed": "stabilize"
  },
  {
    "state": "crippled",
    "combatEffect": "movement_or_skill_lock",
    "healingNeed": "Denul_or_long_rest"
  },
  {
    "state": "maimed",
    "combatEffect": "persistent_character_state",
    "healingNeed": "HighDenul_or_story_treatment"
  },
  {
    "state": "dying",
    "combatEffect": "cannot_act_death_timer",
    "healingNeed": "urgent_healer"
  },
  {
    "state": "dead",
    "combatEffect": "removed_unless_story_rule",
    "healingNeed": "not_normal_healing"
  }
]
```

Design target:

- A healer's job is often to prevent a wound from becoming a campaign consequence.
- Later campaign wounds can matter as much as combat HP.

## Denul And High Denul

KNIHY / KANON

Confidence: `corpus-sampled`

Evidence anchors:

- `gotm`: Denul is among named warrens in early contexts.
- `gotm`: Mallet's Denul skills are directly discussed.
- `dhg` p195: Heboric attributes scar removal to High Denul; this is an assurance, not a performed procedure.
- `moi`: Denul is explicitly tied to healing.
- `bh`: High Denul healers and treatments are discussed in later army contexts.

The maintained scene table, source links, visual details and spell boundaries are in [Denul in the magic bible](magic_warrens_users_canon_bible.md#denul). Keep detailed evidence there rather than duplicating the whole table here.

What the books establish:

- Denul is healing-associated.
- High Denul is a higher capability or stronger expression than ordinary healing.
- A Denul healer may fail, recoil, be exhausted or lack enough power for a situation.
- Other forces can resist, poison or complicate healing.
- Mallet's account in GotM pp152-153 separates already-begun bodily repair from dangerous unresolved shock; it does not make him Paran's resurrector.
- L'oric's BH pp764-765 treatment closes a wound but leaves a scar and uncertain survival. Infection protection is not a universal antidote or replacement for lost blood.
- BH p975 contemplates eye and forearm regeneration through High Denul. BH p637's dispute about poisoned dead flesh is specific to that case, not a universal prohibition on regeneration.

Do not contradict:

- Do not make Denul a generic white-magic school.
- Do not make Denul users common by default.
- Do not give Denul to Quick Ben/Test Ben unless a specific audit supports that usage.
- Do not use Denul as resurrection.

Unknowns / audit notes:

- Exact Denul mechanics need a warren cost/residue bible.
- Need audit of High Denul, Shedenul/Soliel and healer-priest distinctions.

---

HRA / ADAPTACE

Denul effect families:

```json
{
  "Denul": {
    "effects": [
      "stabilize",
      "close_clean_wound",
      "reduce_bleeding",
      "restore_limited_action",
      "sense_wound_wrongness"
    ],
    "limits": [
      "strain",
      "healer_exhaustion",
      "insufficient_skill",
      "warren_interference",
      "story_wound_lock"
    ]
  },
  "HighDenul": {
    "effects": [
      "major_repair",
      "save_eye_or_limb_when_story_allows",
      "purge_some_corruption",
      "mass_triage_support"
    ],
    "limits": [
      "rare",
      "high_cost",
      "cannot_override_major_spoiler_fate",
      "requires_specialist"
    ]
  }
}
```

Prototype rule:

- Mallet can use field Denul.
- Mallet cannot erase locked story wounds.
- High Denul is not available to the first Darujhistan prototype party by default.

## Mallet As Field Healer

KNIHY / KANON

Confidence: `corpus-sampled`

Evidence anchors:

- `gotm`: Mallet is explicitly named as Whiskeyjack's squad healer.
- `gotm`: scenes show him tending wounds and using or discussing Denul.
- `moi`: Mallet's healer role continues among Bridgeburners.
- `bh`: later references preserve Mallet as the one expected to handle healing tasks.

What the books establish:

- Mallet is a soldier-healer, not a temple-robed cleric.
- He is embedded in Bridgeburner banter, fatigue and field work.
- He can heal and assess wounds but cannot remove all consequence.
- His relationship to Whiskeyjack's leg is emotionally and mechanically important.

Do not contradict:

- Do not make Mallet a generic holy healer.
- Do not remove his soldier identity.
- Do not let his healing trivialize Whiskeyjack's leg or later guilt.
- Do not make him passive; he can operate under combat pressure.

Unknowns / audit notes:

- Exact full Mallet visual and Denul capability need deeper audit.
- Exact limits of Mallet's healing per scene need table extraction.

---

HRA / ADAPTACE

Mallet prototype role:

```json
{
  "characterId": "mallet",
  "healerType": "Bridgeburner field healer",
  "warren": "Denul",
  "healingRole": [
    "stabilize",
    "reduce_bleeding",
    "patch_wound",
    "sense_wrongness",
    "short_rest_recovery"
  ],
  "cannotDoByDefault": [
    "resurrect",
    "regrow_limb",
    "erase_story_wound",
    "cleanse_all_magic_corruption"
  ]
}
```

Suggested skills:

- `Field Stitch`: stop bleeding and restore limited action.
- `Denul Touch`: reduce one wound tier if no story lock blocks it.
- `Healer's Read`: reveal whether wound is mundane, poisoned, magical or wrong.
- `Shoulder The Guilt`: once per mission, save an ally from dying state; Mallet takes strain/stress.

Combo rules:

- With Whiskeyjack: can stabilize command aura if Whiskeyjack is wounded.
- With Fiddler: can treat blast trauma but not prevent munition consequences.
- With Quick Ben/Test Ben: can detect when a wound is warren-touched, but not necessarily solve it.

## Whiskeyjack's Leg And Lasting Consequence

KNIHY / KANON

Confidence: `corpus-sampled`

Evidence anchors:

- `gotm`: Mallet worries about Whiskeyjack's leg.
- `bh`: later text reflects that Whiskeyjack's leg failing mattered and that Mallet carries guilt.
- Existing Bridgeburner bible records the later Mallet/leg burden as a spoiler-gated consequence.

What the books establish:

- Whiskeyjack's damaged leg is not cosmetic.
- Healing attention does not erase it.
- Later consequences make it one of the clearest examples that wounds can become fate.

Do not contradict:

- Do not use a generic heal to fully remove Whiskeyjack's leg state.
- Do not apply later leg consequences as visible spoilers in early GotM UI unless gated.
- Do not ignore mobility penalties in later-era Whiskeyjack states.

Unknowns / audit notes:

- Need full scene table for injury cause, treatment, worsening and final consequence.
- Need exact mission-era state for early GotM prototype.

---

HRA / ADAPTACE

Character-state model:

```json
{
  "characterId": "whiskeyjack",
  "persistentWoundId": "whiskeyjack_leg",
  "visibleFromBook": "gotm",
  "laterConsequenceVisibleFromBook": "moi",
  "effectsByEra": {
    "gotm-darujhistan": [
      "minor_mobility_risk",
      "pain_event_possible"
    ],
    "moi-coral": [
      "major_story_lock",
      "do_not_clear_with_generic_heal"
    ]
  }
}
```

Rule:

- Early missions may show fatigue, old pain or risk without revealing later fate.
- Later missions must respect leg consequences.
- Healing can suppress symptoms temporarily, not remove the flag.

## Mundane Medicine And Field Care

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Mundane healers and ordinary treatment coexist with magical healing.
- Cleaning, sealing, salves, ointments, water, bandaging, rest and carrying wounded bodies matter.
- Healers can be overworked, absent or insufficiently skilled.

Do not contradict:

- Do not make magic the only form of medicine.
- Do not make a nonmagical healer useless.
- Do not make field care instantaneous.

---

HRA / ADAPTACE

Mundane care actions:

```json
[
  "bandage",
  "clean_wound",
  "seal_wound",
  "splint",
  "carry_wounded",
  "rest",
  "apply_salve",
  "remove_arrow_or_shrapnel",
  "stop_bleeding"
]
```

Gameplay:

- Any trained soldier can attempt `bandage`.
- Sappers and soldiers can carry wounded but lose movement.
- A mundane healer can stabilize but not solve magical wounds.
- Mundane care reduces death timers and infection risk.

## Death, Hood And Non-Normal Death States

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Death is not always simple absence in Malazan.
- Hood, souls, ghosts, ascendant interventions, Azath containment, Dragnipur, T'lan Imass, undead states and Deck roles can alter ordinary death rules.
- These are not generic resurrection systems.

Do not contradict:

- Do not make resurrection a normal healer skill.
- Do not make every death reversible.
- Do not reveal late Bridgeburner ghost/ascended implications in GotM missions.
- Do not turn Hood into a simple death-save mechanic without story gates.

Unknowns / audit notes:

- Needs separate `death_afterlife_ghosts_bible.md` later.
- Needs Dragnipur, Hood, Azath, T'lan Imass and Bridgeburner ghost rules by book.

---

HRA / ADAPTACE

Death rules:

```json
{
  "normalDeath": "removed_from_mission_and_story_state_updates",
  "dyingState": "time_limited_rescue_window",
  "storyDeath": "locked_by_book_event",
  "ghostOrAscendantState": "spoiler_gated_special_state",
  "containmentDeath": "Azath_or_Dragnipur_like_rule",
  "undeadState": "separate_entity_type"
}
```

Prototype:

- Player party uses `downed` and `dying` in tactical missions.
- Death should be rare in early prototype unless story mode allows it.
- Named canon character deaths are book-gated and cannot occur randomly in a prototype mission.

## Injury And Morale

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Pain, exhaustion and wounds affect judgment, courage, anger and fatigue.
- Veteran soldiers may keep functioning while badly hurt.
- Civilians, thugs, guards, assassins and ascendant-scale beings should react differently to wounds.

Do not contradict:

- Do not make all enemies ignore wounds.
- Do not make Bridgeburners immune to pain.
- Do not make morale unrelated to injury.

---

HRA / ADAPTACE

Injury-to-morale rules:

```json
{
  "wounded": {
    "ordinaryThug": "morale_penalty",
    "guard": "call_help_or_fall_back",
    "bridgeburner": "steel_check",
    "guildAssassin": "retreat_if_contract_compromised",
    "ascendantForce": "use_scenario_rule"
  }
}
```

Character attributes:

- `Grit`: pain endurance.
- `Steel`: discipline under terror and wounds.
- `Command`: keeps wounded allies coherent.
- `Warren`: risk and strain for healing magic.

## Prototype Health System

KNIHY / KANON

Confidence: `game-adaptation`

This section is game translation, not book fact.

Do not contradict:

- Do not call HP a canon measure of power.
- Do not rank gods and mortals only by HP.

---

HRA / ADAPTACE

Recommended tactical model:

```json
{
  "healthLayers": [
    "hp",
    "woundState",
    "strain",
    "persistentInjuryFlags",
    "storyDeathFlags"
  ],
  "hpMeaning": "short-term combat capacity",
  "woundStateMeaning": "what kind of harm remains after the exchange",
  "strainMeaning": "healer or mage cost",
  "persistentInjuryFlagsMeaning": "campaign or era consequence",
  "storyDeathFlagsMeaning": "book-gated state"
}
```

First prototype numbers:

- HP can remain for tactical clarity.
- Wound state should trigger at thresholds or special attacks.
- Critical hit can create `bleeding`, `crippled` or `maimed`.
- Mallet can reduce wound state but not locked story flags.

## Visual And UI Rules

KNIHY / KANON

Confidence: `inferred`

The books emphasize bodily cost, fatigue, blood, scars, pain and practical care more than clean heroic sparkle.

Do not contradict:

- Do not make healing glow pretty and harmless by default.
- Do not make wounds visually weightless.
- Do not use bright generic holy effects for Mallet unless a specific cult/holy healer is involved.

---

HRA / ADAPTACE

UI states:

```json
[
  "healthy",
  "wounded",
  "bleeding",
  "crippled",
  "dying",
  "dead",
  "story_locked_wound",
  "healer_strain"
]
```

Visual style:

- small red/brown wound ticks, not oversized floating text
- subtle Denul/field-healer effect, more practical than holy
- wound icons should be pixel-simple and readable
- persistent wounds need status sheet entries, not only combat effects

## Next Production Steps

## Mundane Care, Bodily Failure And Material Treatment: Scene-Audited Batch

KNIHY / KANON

Status: `scene-audited-bounded`, 2026-10-09. This batch deliberately does not convert nearby magic into medical causation.

| Patient / practice | Direct bodily and care evidence | Anchor / witness | Confidence | Safe from | Limits |
|---|---|---|---|---|---|
| Lorn, puncture wound | She cleans the shoulder wound, prepares herbs from a saddlebag as a poultice and binds it with cloth because infection is a threat without magical aid. | [GotM pp0480-0481](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0480.txt); Lorn self-treatment | `scene-audited` | `gotm` | Herb species, dose and cloth are unnamed. |
| Coll, contaminated wound | Crusted bandages, rot smell, deep probing and badly packed herbs establish failed prior care and contamination severe enough for Mallet to intervene. | [GotM p0538](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0538.txt); Coll as patient, Mallet as examiner | `scene-audited` | `gotm` | The scene's language is not a modern clinical diagnosis; do not invent a named pathogen. |
| Heboric's tincture used on Felisin | Drops from a small black bottle drive bloodfly larvae from bites; dark-brown plant juice stains yellow and produces racing pulse, chills, nausea and bitterness. | [DHG pp0194-0195](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0194.txt); Felisin sufferer, Heboric's preparation | `scene-audited` | `dhg` | Plant identity and safe general dosage are unknown. |
| Nawahl's salve | A wax-sealed white clay bowl in a wooden chest holds a cooling salve; application reduces pain and new skin forms under a colourless layer. | [DHG pp0549-0551](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0549.txt); Kulp applying it to Felisin | `scene-audited` | `dhg` | It is potent but not evidence that all salves regenerate skin. |
| Baudin and Fiddler, stabilization | Fingers are set, bandages and a medic's kit are fetched; elsewhere heavy ankle binding protects a numb injured foot while broken ribs and claw wounds remain. | [DHG pp0299-0300](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0299.txt), [p0312](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0312.txt); Gesler/Truth/Fiddler scenes | `scene-audited` | `dhg` | Dressing and stabilization are not full recovery. |
| Samar Dev, corpse examination | Four lanterns create a working field around a corpse; polished instruments are taken from a leather surgical satchel and tissue is cut back to inspect skull and brain. | [BH pp0268-0269](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0268.txt); Samar Dev as examiner | `scene-audited` | `bh` | Individual instrument names and a universal autopsy tradition are not supplied. |
| Deadsmell's death-keeper kit | A wooden box holds herbs, elixirs, knives and a brain-scoop when he goes to sit with a dying priest. | [DoD p0531](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0531.txt); young Deadsmell memory | `scene-audited`, `memory-attributed` | `dod` | One practitioner's kit does not define every healer or death ritual. |
| Black-gut stitchwork and feeding tube proposal | Stitching visibly seams multiple cuts on a corpse-like but living body; carers separately propose a tube to give wine and meat without choking. | [DoD p0616](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0616.txt); Watch and Pully | `scene-audited` | `dod` | The stitcher, tube construction and success of feeding are not established on the page. |
| Improvised splinting | Harllo understands straight supports and binding but lacks guarded wood, so he brings long bones, rope and string for shattered legs. | [TtH pp0619-0623](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0619.txt); Harllo and Bone Miner context | `scene-audited` | `tth` | Material improvisation is necessity, not proof of ideal practice. |
| Chain of Dogs camp hazard | Wounded fill wagons amid blood-soaked mud, flies, scavengers, cattle, refugees and swamp water; treatment occurs inside an environment that continually threatens bodies. | [DHG p0358](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0358.txt); Duiker/camp observation | `scene-audited` | `dhg` | The page supports exposure risk, not a quantified infection rate. |
| Feather Witch, gangrene | Damage at the feet and the temple's rotting-flesh smell make advanced tissue death sensorially explicit. | [RG p1612](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1612.txt); Errant as observer | `scene-audited`, `observer-filtered` | `rg` | The supernatural setting must not erase the physical condition or be simplified into a normal curable debuff. |

### What a healer actually confronts

Malazan medicine is a chain of constraints: access to clean water, time, light, transport, dressings, knowledge, medicines and a body still capable of surviving treatment. The scenes above distinguish cleaning from binding, binding from setting, numbing from recovery, tissue repair from removal of shock, and specialist examination from battlefield stabilization. They also establish iatrogenic failure: herbs and bandages can worsen a wound when handled badly.

Denul belongs above—not instead of—this material layer. A Denul user may stabilize or repair what ordinary care cannot, but the corpus repeatedly preserves scarcity, exhaustion, delayed treatment and story-bound consequences. `Mallet is a healer` does not imply every squad has a Mallet, every Mallet action is magical, or every injury is reversible.

Death must likewise retain multiple evidence states: apparently dead, clinically beyond available care, soul absent, body animated, spirit present, Hood-realm passage and confirmed irreversible death are not synonyms. The responsible entry names who judged the state and what later event confirmed or overturned it.

---

HRA / ADAPTACE

- Track `bleeding`, `contamination`, `pain`, `mobility`, `shock`, `consciousness` and `soulState` separately rather than hiding them in one HP value.
- Bandages, splints, salves, tinctures, light, clean water and transport solve different problems; none is a universal consumable heal.
- A supernatural restoration must name its source and era gate. It never grants a generic party resurrection ability.
- Descriptive symptoms may inform mechanics, but modern diagnoses cannot be back-written into canon unless the narrative supplies their equivalent.

### Closure boundary after this batch

Closed: the eleven scene records above and the distinctions among stabilization, pain control, wound closure, examination, environmental exposure and bodily/soul-state evidence.

Open: complete Denul and High Denul user/capability lists; Shedenul/Soliel and healer-priest distinctions; Mallet's later wound route; comprehensive poison/antidote catalogue; childbirth and long-term disability; and a character-by-character death confirmation register. These remain explicit research tasks.

### Legacy queue retained for traceability

KNIHY / KANON

Confidence: `needs-audit`

Next canon audits:

1. Full Mallet scene table in GotM, MoI and later references.
2. Full Whiskeyjack leg sequence and spoiler gates.
3. Denul vs High Denul vs mundane healer capability table.
4. Death/afterlife/ghost/Ascendant states by book.
5. Cult/priest healing and Shedenul/Soliel audit.

---

HRA / ADAPTACE

Next data tasks:

1. Reference `injury_state_model_seed.json` from `character_state_registry_seed.json`.
2. Add wound and healer strain output to mission resolution.
3. Add Mallet healing skills to character/skill registry when that registry exists.
4. Add mission validator checks for named-character death and story-locked wounds.
5. Add UI icons for wound states in the pixel HUD.

## Denul, High Denul And Religious Healing: Fan-Depth Capability Pass

KNIHY / KANON

Status: `scene-audited-bounded`, 2026-10-09. This pass maps only named users, treatments and claims in the cited scenes. It does not turn `High Denul` into a numeric spell tier or assign Denul to an unnamed healing act.

### What ordinary Denul demonstrably does

Mallet can accelerate repair already begun by another intervention, but he distinguishes closing flesh from unresolved bodily and mental shock and refuses to pretend that the whole patient is therefore restored. The scene makes him a Denul specialist and an evaluator of limits, not Paran's resurrector. [GotM pp0152-0153](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0152.txt)

L'oric explicitly says he does **not** possess High Denul. He can nevertheless clean and seal a severe wound and protect it against infection; the patient remains scarred, blood-depleted and of uncertain survival. [BH pp0764-0765](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0764.txt) A cutter in Darujhistan likewise uses ordinary Denul to knit some tissue and control bleeding, then still needs needle and gut while the patient remains badly impaired. [TtH p0864](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0864.txt)

These observations support `repair_assistance`, `bleeding_control` and `infection_risk_reduction`; they do not establish instant restoration, poison removal, blood replacement or resurrection.

### What High Denul supports—and what remains testimony

- Heboric tells Felisin that a High Denul healer can remove bloodfly scarring. This is informed assurance, not an observed procedure. [DHG p0195](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0195.txt)
- Karnadas allows Grey Swords to draw on their Destriant's High Denul, but the effort leaves him trembling, head-struck and expecting days of recovery. Distributed access is a cult/Destriant arrangement, not a general army network. [MoI pp0311-0313](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0311.txt)
- Brood is identified as an accomplished High Denul healer and later uses that capacity in the effort to sustain Korlat. These are exceptional character-state scenes, not the baseline for field cutters. [MoI p0723](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0723.txt), [pp1038-1047](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1038.txt)
- Later witnesses explicitly request and observe Mallet summoning High Denul. This supports a later capability state and must not be back-projected automatically into every GotM action. [TtH p0061](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0061.txt), [p0662](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0662.txt)
- Discussions of restoring a hand, eye or forearm show that regeneration is contemplated, but the cited BH conversations are proposals and disagreements rather than three completed cures. [BH p0530](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0530.txt), [p0637](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0637.txt), [p0975](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0975.txt)

High Denul therefore marks greater potential and, in some scenes, networked or restorative reach; it does not erase practitioner exhaustion, poisoned tissue, delay, missing blood or the need for mundane aftercare.

### Capability and user map

| Practitioner / access path | Direct scene-state | Witness and confidence | Spoiler gate | Limit / unknown |
|---|---|---|---|---|
| Mallet | Named Denul user in GotM; explicitly summons High Denul in TtH. | Squad dialogue and narrated later working; `scene-audited`. | `gotm` for Denul, `tth` for High Denul. | Exact progression, cost and intermediate-book ceiling remain open. |
| Karnadas / Grey Swords | Destriant supplies High Denul that fellow Grey Swords can draw upon. | Karnadas and Itkovian contexts; `scene-audited-cult-specific`. | `moi`. | Range, number of simultaneous users and whether other Destriants can duplicate it. |
| Caladan Brood | Called an accomplished High Denul healer; participates in exceptional preservation/healing pressure. | Korlat and allied witnesses; `scene-audited`, title partly `speaker-attributed`. | `moi_late`. | Whether his efficacy derives only from Denul or also his wider nature. |
| L'oric | Possesses useful Denul treatment but explicitly lacks High Denul. | L'oric treating a patient; `scene-audited-self-limited`. | `bh`. | Full spell range and training lineage. |
| Unnamed Darujhistan cutter | Uses Denul together with suturing. | Treatment scene; `scene-audited`. | `tth`. | Identity, formal rank and long-term outcome beyond the scene. |
| Army Denul healers | Fever ward loses its last available Denul healer to exhaustion while water care continues. | Ward staff; `scene-audited`. [DoD p0553](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0553.txt) | `dod`. | No universal healer-to-patient ratio follows. |
| High Denul preparations | Quell carries emergency preparations identified as High Denul without claiming to cast the warren. | Quell's own inventory statement; `scene-audited`. [TtH p1116](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1116.txt) | `tth`. | Maker, shelf life, dose and whether every preparation works without a practitioner. |

### Poliel, Soliel and Shedenul are not one healing channel

**Poliel:** a manifested goddess of pestilence whose plague continues through mortal transmission even when her divine protection is broken. Her final belief that suffering serves Burn's healing is Poliel's own justification, not a medical fact or proof that disease and healing are the same warren. [BH pp0961-0963](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0961.txt)

**Soliel:** named by Noto Boil's former priesthood as Mistress of Healing/Beneficence. Paran compels her manifestation through a card and orders a residue of power placed in Noto so that he and later arrivals can heal plague sufferers. Divine source, mortal vessel and duration are separate parts of this one intervention. [BH p0918](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0918.txt), [pp0964-0966](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0964.txt)

**Shedenul:** Tattersail invokes Shedenul for mercy during a desperate preservation/soul-transfer decision; this is an oath or prayer, not a witnessed healing act. [GotM p0328](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0328.txt) Much later Shedenul is addressed as one of several divine presences at an alien killing field. [TCG pp0324-0326](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0324.txt) These narrative scenes do not safely define Shedenul's portfolio, nor do they authorize silently merging Shedenul with Soliel. Any alias tradition or glossary ambiguity remains an explicit research question.

**Book-state and confidence:** Denul practices are `scene-audited` by cited book; Poliel/Soliel contrast is `bh_poliel_aftermath`; Shedenul identity is `name-and-manifestation-attested/portfolio-unknown`, with the manifestation gated to `tcg_endgame`.

**Open limits:** there is still no complete practitioner genealogy, standardized training curriculum, universal Denul visual grammar, measured cost scale, full prepared-remedy catalogue or demonstrated rule connecting Denul to Soliel/Shedenul worship.

---

HRA / ADAPTACE

- Store `sourceKind` separately as `warren_practice`, `high_denul_practice`, `cult_network`, `divine_intervention`, `prepared_remedy` or `mundane_care`.
- A capability unlock requires the character's era state; Mallet's TtH High Denul cannot appear in a GotM build merely because it is later confirmed.
- High Denul may widen the possible treatment but never guarantees supply, survival, regeneration or immediate combat readiness.
- Poliel, Soliel and Shedenul require separate entity records. Shedenul's gameplay effect remains unavailable until a direct functional scene is audited.

### Fourth-batch medicine boundary

Closed: the named capability/user map above, ordinary-versus-High Denul limits, prepared-remedy distinction and bounded Poliel/Soliel/Shedenul separation.

Open: full Mallet chronology, all unnamed practitioners, training and cost models, complete regeneration outcomes, poison/antidote interactions, every cult healer and a universal relationship—if any—between Denul and healing gods.
