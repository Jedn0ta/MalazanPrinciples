# Quest And Mission Adaptation Bible - Canon First

Canon-facing and game-facing rules for turning Malazan book situations into playable missions without mixing source lore and game mechanics.

Purpose:

- keep book events, social context and hidden knowledge separate from mission rules
- prevent missions from becoming generic combat boards
- make stealth, witnesses, social heat, faction pressure, magic risk and aftermath matter
- define what a quest can change and what it must not contradict
- give future mission files a consistent structure for spoiler-safe implementation

Rule:

- KNIHY / KANON records book context, known limits and uncertainty.
- HRA / ADAPTACE converts that context into objectives, systems and rewards.
- A mission may simplify timing or space, but must not invert character, faction or book-era truth.
- Any invented bridge tissue must be marked as adaptation, not canon.

Related files:

- `spoiler_era_policy_bible.md`
- `spoiler_schema_seed.json`
- `book_event_timeline_seed.json`
- `canon_evidence_index_seed.json`
- `darujhistan_mission_seed_gotm.json`
- `npc_archetypes_darujhistan_seed.json`
- `enemy_ai_behavior_bible.md`
- `mission_text_seed_darujhistan_gotm.json`
- `dialogue_register_seed.json`

## Mission Source Contract

KNIHY / KANON

Confidence: `method`

Every mission must declare which kind of source relationship it has:

- `book-scene`: directly adapts a known scene or sequence.
- `book-window`: occurs inside a canon time/place window but is not a directly described scene.
- `canon-compatible-insert`: invented playable event that supports known pressures without changing outcomes.
- `prototype-test`: gameplay test using canon-facing constraints but not final story placement.

Do not contradict:

- Do not present a prototype test as a book scene.
- Do not let a canon-compatible insert change named outcomes from the books.
- Do not move later-book knowledge into early-book characters.
- Do not make Bridgeburner work public when the mission premise is covert.

Unknowns / audit notes:

- Each future mission needs exact book window, day/order and source confidence.
- Darujhistan day-by-day sequence still needs deeper audit.

---

HRA / ADAPTACE

Mission metadata schema:

```json
{
  "missionId": "darujhistan_alley_test_01",
  "sourceRelationship": "prototype-test",
  "missionEra": "gotm-darujhistan",
  "readerSpoilerDefault": "read-through-gotm",
  "canonOutcomePolicy": "cannot_change_book_outcomes",
  "sourceConfidence": "doc-crosschecked",
  "bookLore": {},
  "gameAdaptation": {}
}
```

Implementation rule:

- `bookLore` describes why the mission is plausible.
- `gameAdaptation` describes how the player interacts with it.
- If the mission is not a direct scene, the UI must not imply it is one.

## Quest Shapes

KNIHY / KANON

Confidence: `supported`

Malazan conflict is rarely pure territory capture. Usable first-order mission shapes:

- covert observation
- sabotage
- extraction
- survival under bad information
- social infiltration
- witness control
- assassination pressure
- rescue or triage
- message recovery
- dangerous-object handling
- route mapping
- defensive delay
- magical contamination or warren attention

Do not contradict:

- Do not make every mission a conquest map.
- Do not make every victory a clean heroic success.
- Do not flatten moral, social and political cost into loot.
- Do not make named powers behave like ordinary quest dispensers.

---

HRA / ADAPTACE

Quest shape tags:

```json
[
  "recon",
  "sabotage",
  "extract",
  "stealth",
  "social_infiltration",
  "witness_control",
  "assassination_pressure",
  "triage",
  "message_recovery",
  "dangerous_object",
  "route_mapping",
  "defensive_delay",
  "warren_attention"
]
```

Each mission should combine at least two shapes.

For the Darujhistan prototype:

- primary: `recon`, `message_recovery`, `extract`
- secondary: `stealth`, `witness_control`, `sabotage`
- hidden pressure: `assassination_pressure`, `warren_attention`

## Public Face And Hidden Owner

KNIHY / KANON

Confidence: `supported`

What a mission appears to be may differ from who benefits:

- Darujhistan public space can hide noble, Guild, Cabal, imperial or local thief pressure.
- Ordinary witnesses may see effects without knowing owners.
- Hidden owners should not be explained before the story allows it.

Do not contradict:

- Do not label the T'orrud Cabal openly in early UI where the player has not discovered it.
- Do not reveal the Eel network or other hidden roles through objective text before gate.
- Do not let a market vendor explain the whole hidden power map.

---

HRA / ADAPTACE

Mission owner fields:

```json
{
  "publicFace": "estate errand",
  "hiddenOwners": [
    {
      "ownerId": "eel_network",
      "visibleFromBook": "later-audit-required",
      "storyBeatGate": "quiet_contact_revealed",
      "fallbackLabel": "quiet contact"
    }
  ],
  "ordinaryWitnessCanInferOwner": false
}
```

Rules:

- Player-facing objective uses the public face.
- Codex can show hidden owner only after spoiler and story gates pass.
- NPC knowledge uses `npc_archetypes_darujhistan_seed.json`, not mission omniscience.

## Witness And Social Heat

KNIHY / KANON

Confidence: `supported`

Darujhistan pressure is social as well as tactical. Violence, stealth, entry, rumor and reputation can all matter.

Witnesses are partial:

- a servant sees private movement
- a guard sees public breach
- an inn regular sees who came in or who watched
- a Guild watcher sees contract interference
- a Cabal observer notices magical or ancient pressure

Do not contradict:

- Do not make witnesses omniscient.
- Do not make all witnesses immediately attack.
- Do not make public alarm the only consequence.

---

HRA / ADAPTACE

Social heat tracks:

```json
{
  "socialHeat": {
    "public": 0,
    "estate": 0,
    "guild": 0,
    "hiddenPower": 0,
    "imperialExposure": 0
  }
}
```

Default effects:

- `public`: crowd panic, guard attention, rumor.
- `estate`: doors close, servants report, invitation fails.
- `guild`: counter-contract, roof watcher, ambush.
- `hiddenPower`: mage observer, route lock, codex hint.
- `imperialExposure`: mission failure risk or later command pressure.

Victory grading:

```json
[
  {
    "result": "quiet_success",
    "requires": ["primaryComplete", "extracted", "lowSocialHeat"]
  },
  {
    "result": "dirty_success",
    "requires": ["primaryComplete", "extracted", "mediumSocialHeat"]
  },
  {
    "result": "violent_success",
    "requires": ["primaryComplete", "survived"],
    "cost": "future heat or locked route"
  },
  {
    "result": "failure",
    "requiresAny": ["partyDown", "criticalObjectDestroyed", "exposureTooHigh"]
  }
]
```

## Objective Text Rules

KNIHY / KANON

Confidence: `method`

Objective text must describe what the party knows now, not what the author knows.

Do not contradict:

- Do not use later aliases such as later Fiddler names in GotM-era objective text.
- Do not call a hidden faction by its full true name before discovery.
- Do not explain future consequences in mission titles, tooltips, achievements or loading tips.
- Do not write objectives in generic heroic-fantasy phrasing.

---

HRA / ADAPTACE

Objective field layers:

```json
{
  "objectiveId": "recover_quiet_message",
  "playerText": "Recover the quiet contact mark.",
  "debugPurpose": "eel_network_message_recovery",
  "codexAfterGate": "A local hidden network used the mark as a contact point.",
  "visibleFromBook": "gotm",
  "storyBeatGate": "quiet_contact_revealed",
  "fallbackText": "Recover the mark."
}
```

Checklist before implementation:

- Does the speaker/mission owner know this?
- Is the label safe for selected book spine?
- Does the text preserve the mission-era state?
- Could this be from any fantasy RPG? If yes, rewrite.

## Encounter Design

KNIHY / KANON

Confidence: `supported`

Enemy choice must follow place, faction and era:

- Darujhistan street toughs are not Claw.
- Guild assassins are not Kalam.
- Guards are not omniscient.
- Mages are not generic turrets.
- Named ancient or ascendant forces are scenario-scale unless the mission is built around them.

Do not contradict:

- Do not use K'Chain Che'Malle as a random Darujhistan street enemy.
- Do not use late factions because they are visually interesting.
- Do not make every enemy fight to the death.

---

HRA / ADAPTACE

Encounter contract:

```json
{
  "enemyGroupId": "roof_watcher",
  "aiProfileId": "darujhistan_guild_assassin",
  "sourceStatus": "game-facing",
  "bookLoreJustification": "Darujhistan Guild pressure in an urban route.",
  "gamePurpose": "teach roof sightline and contract pressure",
  "retreatAllowed": true,
  "displayNameByGate": {
    "undiscovered": "Roof Watcher",
    "discovered": "City Assassin"
  }
}
```

Minimum mission tests:

- AI uses terrain according to profile.
- AI does not know hidden party position unless it has evidence.
- Morale/retreat can occur.
- Cone of sight, height and shadow affect decisions.

## Magic And Warren Risk In Missions

KNIHY / KANON

Confidence: `supported`

Warren use is not generic mana use. It can attract attention, create residue, clash with other forces or trigger hidden-power response.

Do not contradict:

- Do not let every character use warrens.
- Do not let Quick Ben prototype rules overwrite canon Quick Ben.
- Do not make magic free, silent and consequence-free by default.
- Do not make ordinary witnesses understand a warren in technical terms.

---

HRA / ADAPTACE

Mission magic fields:

```json
{
  "warrenRisk": {
    "visibleCastingInPublic": 1,
    "castingNearHiddenPowerSite": 2,
    "castingNearMunitions": "specialRisk",
    "ordinaryWitnessText": "Something moved wrong in the air.",
    "mageWitnessText": "Warren disturbance detected."
  }
}
```

Prototype rule:

- Test Ben may use Imperial Warren spells as a gameplay model.
- UI must label this as prototype/game adaptation.
- Later Quick Ben unlocks need separate canon audit.

## Rewards And Consequences

KNIHY / KANON

Confidence: `supported`

Malazan rewards are often survival, information, access, obligation, silence, debt, favor or avoided disaster rather than clean treasure.

Do not contradict:

- Do not make every quest reward a coin pile.
- Do not create fixed economy tables before currency audit.
- Do not remove cost from victory.

---

HRA / ADAPTACE

Reward types:

```json
[
  "coin_provisional",
  "favor",
  "safe_route",
  "quiet_contact",
  "estate_access",
  "guild_warning",
  "codex_hint",
  "lowered_social_heat",
  "item",
  "skill_xp",
  "relationship_shift"
]
```

Consequence types:

```json
[
  "route_closed",
  "witness_memory",
  "counter_contract",
  "hidden_power_attention",
  "public_alarm",
  "wounded_party_member",
  "damaged_reputation",
  "future_dialogue_changed"
]
```

Quest resolution must save both:

- `combatOutcome`
- `socialOutcome`

## Mission Template

KNIHY / KANON

Confidence: `method`

This is the required shape for future missions.

Do not contradict:

- Do not omit canon source status.
- Do not omit spoiler data.
- Do not omit hidden owner fallback if hidden owner exists.
- Do not put adaptation-only rules inside book lore.

---

HRA / ADAPTACE

Template:

```json
{
  "missionId": "",
  "status": "seed",
  "sourceRelationship": "book-window",
  "missionEra": "",
  "safeVisibleFromBook": "",
  "readerSpoilerDefault": "",
  "sourceConfidence": "needs-audit",
  "bookLore": {
    "bookContext": [],
    "canonLimits": [],
    "unknowns": [],
    "evidenceClaimIds": [],
    "timelineEventIds": []
  },
  "gameAdaptation": {
    "questShapes": [],
    "publicFace": "",
    "hiddenOwners": [],
    "objectives": [],
    "encounters": [],
    "npcArchetypeIds": [],
    "socialHeatTracks": [],
    "victoryGrades": [],
    "failureStates": [],
    "rewardTypes": [],
    "consequenceTypes": []
  },
  "spoilerRules": {
    "forbiddenPlayerFacingLabels": [],
    "fallbackLabels": {},
    "storyBeatGates": []
  },
  "fanAuditStatus": "needs-audit"
}
```

## Darujhistan Prototype Application

KNIHY / KANON

Confidence: `doc-crosschecked`

Current first mission is a prototype-test inside GotM Darujhistan pressure:

- Bridgeburner covert work after Pale.
- Darujhistan as a city of visible civic life and hidden powers.
- Guild, noble, inn and Cabal pressure are possible, but each must stay knowledge-gated.

Do not contradict:

- Do not treat the mission as a literal book scene unless later audit proves it.
- Do not reveal late Bridgeburner consequences.
- Do not use later Fiddler alias, later Darujhistan states or late Quick Ben reveals.

---

HRA / ADAPTACE

Immediate changes to apply to `darujhistan_mission_seed_gotm.json` in a later data pass:

- Add `sourceRelationship: "prototype-test"`.
- Add `bookLore` and `gameAdaptation` top-level objects or equivalent split.
- Replace one flat `alarmLevel` with social heat tracks:
  - `public`
  - `estate`
  - `guild`
  - `hiddenPower`
  - `imperialExposure`
- Add `npcArchetypeId` to civilian and witness lanes:
  - `daru_inn_regular`
  - `daru_estate_servant`
  - `guild_roof_watcher`
  - `cabal_observer`
- Add hidden owner fallback labels per spoiler gate.
- Add reward/consequence output separate from victory/failure.

## Next Production Steps

KNIHY / KANON

Confidence: `needs-audit`

Next canon audits:

1. Coll, Simtal, Murillio, Rallick and Turban Orr estate/political sequence.
2. Phoenix Inn scene map.
3. Darujhistan guard/public law references.
4. Gedderone Fete and public religion.
5. Currency/payment/contract terms.

---

HRA / ADAPTACE

Next implementation/design tasks:

1. Retrofit `darujhistan_mission_seed_gotm.json` to this mission template.
2. Create `quest_schema_seed.json` for validation.
3. Add social heat and witness results to mission resolution data.
4. Add dialogue text variants for quiet success, dirty success and violent success.
5. Add editor warnings for missions with missing `bookLore`, `gameAdaptation`, spoiler fallbacks or evidence links.
