# Enemy AI Behavior Bible - Canon First

Canon-facing and game-facing rules for enemy behavior in the tactical RPG prototype.

Purpose:

- make enemies behave according to Malazan context, not like generic fantasy mobs
- support stealth, cones of sight, elevation, shadows, munitions, morale and warren risk
- separate book evidence from game AI implementation
- keep `gotm-darujhistan` enemies spoiler-safe while leaving room for later-book factions

Rule:

- Above every separator is book/canon material or cautious synthesis.
- Below every separator is game adaptation.
- Enemy AI may simplify behavior, but must not reverse a faction's nature.
- If a behavior depends on a later book, tag it with `visibleFromBook` or `missionEra`.

Related files:

- `warfare_armies_tactics_canon_bible.md`
- `organizations_military_units_canon_bible.md`
- `character_state_registry_seed.json`
- `spoiler_schema_seed.json`
- `moranth_munitions_canon_bible.md`
- `visual_do_not_break_bible.md`

## Global AI Doctrine

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Enemies in Malazan are shaped by organization, terrain, fear, training, politics and metaphysical risk.
- An assassin, soldier, mage, sapper, city thug, undead entity and ascendant force should not solve the same problem the same way.
- Small-unit survival often depends on patience, ambush, deception, retreat, secrecy and dirty leverage.
- Moranth munitions, warrens, otataral, darkness, rooftops, tunnels and crowd cover change tactical decisions.
- Named powers and ancient entities should distort rules rather than merely act as high-HP versions of normal enemies.

Do not contradict:

- Do not make every enemy rush the nearest hero.
- Do not make all enemies fearless.
- Do not make all assassins Claw.
- Do not make mages artillery turrets with no self-preservation.
- Do not let ordinary enemies correctly know hidden player information unless the fiction supports it.

Unknowns / audit notes:

- Exact Claw cell structures, Darujhistan Guild hierarchies and military rank behaviors need deeper audits.
- Later-book armies require separate doctrine passes before use.

---

HRA / ADAPTACE

Every AI profile should be built from five layers:

- `awareness`: what the enemy currently knows
- `doctrine`: how its faction teaches it to fight
- `role`: what it can actually do this turn
- `morale`: when it hesitates, flees, hides, calls help or panics
- `riskRead`: how well it understands bombs, magic, height, shadow and friendly fire

Core loop:

```json
{
  "aiTurnOrder": [
    "updateAwareness",
    "scoreThreats",
    "scoreTerrain",
    "scoreObjective",
    "chooseDoctrineAction",
    "reserveReactionIfBetter",
    "commitAction",
    "updateMorale"
  ]
}
```

Design target:

- A good enemy should sometimes do nothing obvious because waiting, guarding, listening or repositioning is the correct move.

## Awareness States

KNIHY / KANON

Confidence: `supported`

Canon basis:

- Stealth, ambush, shadowing, surveillance and false assumptions matter repeatedly.
- City and covert scenes often depend on partial knowledge rather than total battlefield awareness.
- Soldiers and assassins can misread events; mages may sense magical disturbances but not every mundane action.

Do not contradict:

- Do not give all enemies omniscient knowledge of hidden characters.
- Do not make shadow tiles cosmetic if stealth is active.
- Do not let smoke or darkness hide a loud explosion.

---

HRA / ADAPTACE

Awareness ladder:

```json
[
  {
    "state": "unaware",
    "knowsPlayer": false,
    "actions": ["patrol", "idle", "guardPoint", "talk"]
  },
  {
    "state": "suspicious",
    "knowsPlayer": "approximate",
    "actions": ["turnTowardNoise", "investigateTile", "callSoftAlert", "readyReaction"]
  },
  {
    "state": "alerted",
    "knowsPlayer": "lastSeenOrHeard",
    "actions": ["moveToCover", "scanCone", "callReinforcement", "guardExit"]
  },
  {
    "state": "engaged",
    "knowsPlayer": true,
    "actions": ["attack", "flank", "cast", "suppress", "throwItem", "retreatToCover"]
  },
  {
    "state": "broken",
    "knowsPlayer": true,
    "actions": ["flee", "surrender", "hide", "panicAttack"]
  }
]
```

Detection inputs:

- line of sight
- cone of sight
- tile light/shadow
- noise
- blood/body discovery
- warren residue
- explosion/smoke
- ally shout
- mission script knowledge

## Darujhistan Street Thugs And Local Toughs

KNIHY / KANON

Confidence: `inferred`

Canon basis:

- Darujhistan contains thieves, noble retainers, assassins, guards, guild interests and street violence.
- Ordinary city criminals should not behave like imperial commandos.
- Fear, greed, numbers and local familiarity should drive them.

Do not contradict:

- Do not make street thugs Claw-level assassins.
- Do not give them disciplined military retreats unless attached to a better organization.
- Do not make them fight to the last person over a minor objective.

---

HRA / ADAPTACE

AI profile:

```json
{
  "aiProfileId": "darujhistan_street_tough",
  "missionEra": "gotm-darujhistan",
  "role": "lowDisciplineMelee",
  "awarenessBias": "shortSighted",
  "preferredActions": ["surround", "threaten", "cheapShot", "callNearbyAlly"],
  "terrainUse": ["doorways", "alleys", "crowds"],
  "morale": {
    "breakAtHpPercent": 35,
    "breakIfLeaderDown": true,
    "fleeIfOutnumberedByVeterans": true
  },
  "riskRead": {
    "munitions": "poor",
    "warrens": "poor",
    "shadow": "medium"
  }
}
```

Use:

- first stealth tutorials
- alley ambushes
- social consequences
- nonlethal intimidation routes

## Darujhistan Assassin Guild

KNIHY / KANON

Confidence: `supported`

Canon basis:

- Darujhistan has assassin politics distinct from the Malazan Claw.
- Rallick Nom is a benchmark for city-assassin control, patience and personal networks.
- City assassins should know rooftops, gardens, walls, windows, contracts and local routes.

Do not contradict:

- Do not make Guild assassins a public army.
- Do not make them identical to Kalam or the Claw.
- Do not make them charge through open terrain when they could wait.

Unknowns / audit notes:

- Guild hierarchy, contract procedures and named assassin relationships need focused `gotm`/`tth` audit.

---

HRA / ADAPTACE

AI profile:

```json
{
  "aiProfileId": "darujhistan_guild_assassin",
  "missionEra": "gotm-darujhistan",
  "role": "urbanAmbusher",
  "preferredActions": ["holdShadow", "markTarget", "backstab", "disengage", "useRoofRoute"],
  "terrainUse": ["shadowTile", "highGround", "corner", "gardenWall"],
  "morale": {
    "breakAtHpPercent": 25,
    "retreatIfContractCompromised": true,
    "avoidFairFight": true
  },
  "riskRead": {
    "munitions": "medium",
    "warrens": "low",
    "shadow": "high"
  }
}
```

Special behavior:

- If not detected, prefer `markTarget` over immediate attack.
- If marked target becomes isolated, attack.
- If target reaches bright/open/guarded area, reposition rather than chase blindly.

## Malazan Claw

KNIHY / KANON

Confidence: `supported`

Canon basis:

- The Claw are imperial secret police, spies and assassins, tied to Laseen/Surly's apparatus.
- They are distinct from ordinary soldiers and distinct from local Darujhistan assassins.
- Claw behavior should imply secrecy, state purpose, coordinated killing, warren-enabled movement and political threat.

Do not contradict:

- Do not make the Claw an open infantry faction.
- Do not make Kalam loyal to the Claw as an organization.
- Do not make Claw fights honorable duels.
- Do not reveal hidden Claw presence before mission discovery unless the reader/mission state permits it.

Unknowns / audit notes:

- Hand structure, rank terminology, Topper/Pearl command links and exact operating doctrine need deeper book audit.

---

HRA / ADAPTACE

AI profile:

```json
{
  "aiProfileId": "malazan_claw_cell",
  "visibleFromBook": "gotm",
  "role": "covertKillTeam",
  "preferredActions": ["warrenEntry", "isolateMage", "poisonStrike", "garrote", "vanish", "destroyWitness"],
  "targetPriority": ["mage", "commander", "witness", "injuredUnit"],
  "terrainUse": ["shadowTile", "doorway", "behindLine", "warrenExit"],
  "morale": {
    "breakAtHpPercent": 20,
    "retreatIfMissionFailed": true,
    "selfPreservation": "high"
  },
  "riskRead": {
    "munitions": "medium",
    "warrens": "high",
    "otataral": "high",
    "shadow": "high"
  }
}
```

Encounter rule:

- A Claw cell should feel unfair but readable.
- The player must get signs: missing witness, wrong guard posture, sudden dark exit, suspicious silence, magical residue or Kalam/Quick Ben warning.

## Malazan Soldiers And Guards

KNIHY / KANON

Confidence: `supported`

Canon basis:

- Malazan soldiers are trained and often campaign-hardened, but not all soldiers are Bridgeburners.
- Discipline, chain of command, fear, orders and terrain matter.
- Guards in a city are not the same as veteran marines in later campaigns.

Do not contradict:

- Do not make ordinary soldiers as independent and brilliant as named veterans.
- Do not make them fearless unless formation, commander or fanatic context supports it.
- Do not let them ignore blast danger after seeing a munition detonate.

---

HRA / ADAPTACE

AI profile:

```json
{
  "aiProfileId": "malazan_regular_soldier",
  "role": "disciplinedInfantry",
  "preferredActions": ["holdLine", "protectMage", "advanceInPairs", "guardObjective", "fallBackToSergeant"],
  "targetPriority": ["exposedEnemy", "sapperWithMunition", "flanker"],
  "morale": {
    "breakAtHpPercent": 30,
    "bonusIfSergeantAlive": true,
    "penaltyIfFormationBroken": true
  },
  "riskRead": {
    "munitions": "medium",
    "warrens": "medium",
    "shadow": "medium"
  }
}
```

Formation hints:

- pairs cover each other
- shield or spear line blocks obvious path
- sergeant uses `callFocus`
- wounded soldiers move behind line if possible

## Sappers As Enemies

KNIHY / KANON

Confidence: `supported`

Canon basis:

- Sappers understand munitions, blast radius, terrain and panic better than ordinary soldiers.
- They are dangerous because they alter the map, not because they only deal direct damage.
- They should respect their own explosives.

Do not contradict:

- Do not make sappers throw explosives at point-blank range without desperation.
- Do not give them infinite munitions.
- Do not let them ignore friendly-fire risk.

---

HRA / ADAPTACE

AI profile:

```json
{
  "aiProfileId": "enemy_sapper",
  "role": "terrainController",
  "preferredActions": ["plantCharge", "retreatFromBlast", "throwSharper", "smokeEscape", "breachWall"],
  "targetPriority": ["clusteredEnemies", "doorway", "coverObject", "bridgeOrChokepoint"],
  "ammoLimits": {
    "sharper": 2,
    "cusser": 0,
    "smoker": 1
  },
  "morale": {
    "breakAtHpPercent": 25,
    "panicIfOwnChargeThreatensSelf": false,
    "retreatAfterPlanting": true
  },
  "riskRead": {
    "munitions": "high",
    "warrens": "medium",
    "shadow": "medium"
  }
}
```

Important test:

- Enemy sapper must move away from a planted blast if movement is available.

## Mages

KNIHY / KANON

Confidence: `supported`

Canon basis:

- Mages can sense, shape or respond to forces that ordinary soldiers cannot, but they are not invulnerable.
- Warrens can create power, travel, concealment or catastrophe depending on context.
- Otataral and assassin pressure matter against mages.
- Quick Ben is exceptional and should not define the average mage.

Do not contradict:

- Do not make every mage Quick Ben.
- Do not make all warren use free, silent and safe.
- Do not let mages ignore Kalam-like threats if discovered.
- Do not let a mage casually cast near unstable munitions without risk.

---

HRA / ADAPTACE

AI profile:

```json
{
  "aiProfileId": "enemy_cadre_mage",
  "role": "backlineCaster",
  "preferredActions": ["maintainRange", "castControl", "shieldAlly", "withdrawFromAssassin", "counterWarren"],
  "targetPriority": ["sapper", "enemyMage", "clusteredEnemies", "lowResolveUnit"],
  "morale": {
    "breakAtHpPercent": 35,
    "panicIfOtataralAdjacent": true,
    "retreatIfLineBroken": true
  },
  "riskRead": {
    "munitions": "medium",
    "warrens": "high",
    "otataral": "high",
    "shadow": "medium"
  }
}
```

Spell logic:

- Prefer control or defense if threatened by Kalam/Fiddler.
- Prefer area spells only if allies are clear.
- If `Warren Draw` risk is active near armed munitions, either avoid casting or knowingly trigger a high-risk event if desperate.

## Beasts, Undead, Ancient And Scenario Forces

KNIHY / KANON

Confidence: `supported`

Canon basis:

- Nonhuman, undead, ancient and ascendant-scale forces cannot all share ordinary morale.
- T'lan Imass, Jaghut Tyrants, demons, Soletaken/D'ivers, K'Chain Che'Malle and gods/Ascendants each need separate treatment.
- Some should be scenario systems before they are units.

Do not contradict:

- Do not make Raest, Rake, Tool or gods ordinary enemies with higher HP.
- Do not use later-book creature truths in early missions without spoiler gates.
- Do not make nonhuman behavior merely "human but bigger."

---

HRA / ADAPTACE

Base classes:

```json
[
  {
    "aiClass": "beast",
    "behavior": ["territorial", "fearFire", "attackWounded", "fleeIfOvermatched"],
    "moraleType": "instinct"
  },
  {
    "aiClass": "undeadAncient",
    "behavior": ["ignorePain", "objectiveBound", "slowRelentlessOrSudden"],
    "moraleType": "none_or_oath"
  },
  {
    "aiClass": "scenarioAscendant",
    "behavior": ["scriptedRuleBreak", "missionCondition", "auraPressure"],
    "moraleType": "scenario"
  }
]
```

First prototype:

- Avoid full ascendant AI.
- Use ordinary enemies plus one scripted high-threat sign at most.

## Terrain, Elevation And Shadows

KNIHY / KANON

Confidence: `supported`

Canon basis:

- Terrain is not decoration in Malazan: streets, tunnels, walls, rooftops, caves, forests, swamps and desert all change tactics.
- Shadow and concealment matter, especially in city and assassin play.
- Elevation affects approach, exposure and dominance.

Do not contradict:

- Do not let enemies ignore height differences.
- Do not let shadow only recolor tiles without affecting detection.
- Do not let large creatures stand on impossible footprints without rule support.

---

HRA / ADAPTACE

AI scoring:

```json
{
  "terrainScoreWeights": {
    "shadowTile": {
      "assassin": 8,
      "soldier": 3,
      "mage": 4,
      "beast": 1
    },
    "highGround": {
      "ranged": 7,
      "mage": 5,
      "melee": 3
    },
    "adjacentToBomb": {
      "sapper": -10,
      "soldier": -7,
      "thug": -3
    },
    "blockedByHeight3": {
      "allNormalUnits": -999
    }
  }
}
```

Movement constraints:

- height difference 1: normal climb cost
- height difference 2: expensive climb if unit allows it
- height difference 3: blocked for ordinary movement

## Prototype Enemy Set For Darujhistan

KNIHY / KANON

Confidence: `inferred`

Canon-safe first enemy families:

- local toughs / hired knives
- Darujhistan assassins
- guards / patrols
- imperial covert pressure
- one mage or alchemist-backed enemy only if the mission context supports it

Do not contradict:

- Do not use K'Chain Che'Malle as a default Darujhistan street opponent.
- Do not introduce late-series factions just because they are interesting.
- Do not make Sorry a generic enemy if her role is story/possession specific.

---

HRA / ADAPTACE

Recommended first prototype profiles:

```json
[
  "darujhistan_street_tough",
  "darujhistan_guild_assassin",
  "malazan_regular_soldier",
  "enemy_sapper",
  "enemy_cadre_mage",
  "malazan_claw_cell"
]
```

Minimum tests:

- An assassin should use shadow/high ground when available.
- A soldier should protect or regroup around a leader.
- A sapper should avoid its own blast radius.
- A mage should retreat from an adjacent assassin if possible.
- A thug should flee more readily than a Claw cell.
- Any AI should respect `heightDifference >= 3` as blocked unless special movement allows it.

## Combo-Aware Enemy Response

KNIHY / KANON

Confidence: `inferred`

Canon basis:

- Competent enemies learn from visible danger.
- Sappers, mages and assassins in particular should recognize patterns within limits.
- Ordinary thugs may panic or misunderstand.

Do not contradict:

- Do not make enemies instantly know hidden player combos.
- Do not make poor enemies coordinate like veterans.
- Do not remove surprise from Bridgeburner tricks after one use unless witnesses survive.

---

HRA / ADAPTACE

Enemy learning flags:

```json
{
  "observedThreats": {
    "fiddlerBombPlanted": false,
    "kalamBackstabSeen": false,
    "quickBenWarrenUsed": false,
    "whiskeyjackCommandReadUsed": false
  },
  "responseExamples": [
    {
      "ifObserved": "fiddlerBombPlanted",
      "qualifiedEnemies": ["sapper", "soldier", "claw"],
      "response": "spreadOutAndAvoidMarkedTile"
    },
    {
      "ifObserved": "kalamBackstabSeen",
      "qualifiedEnemies": ["claw", "guildAssassin", "soldier"],
      "response": "protectMageAndFaceShadowLane"
    },
    {
      "ifObserved": "quickBenWarrenUsed",
      "qualifiedEnemies": ["mage", "claw"],
      "response": "trackResidueOrCounterWarren"
    }
  ]
}
```

## Editor And Debug Requirements

KNIHY / KANON

Confidence: `inferred`

Canon does not define editor tooling, but tooling must preserve canon distinctions.

Do not contradict:

- Do not expose spoiler-heavy internal AI names to the player.
- Do not use later-book faction names in early missions unless discovery/spoiler state allows it.

---

HRA / ADAPTACE

Editor fields:

```json
{
  "aiProfileId": "malazan_claw_cell",
  "displayNameBySpoilerState": {
    "gotm": "Imperial assassin",
    "fullSpoilers": "Claw cell"
  },
  "missionEra": "gotm-darujhistan",
  "spoilerFields": [
    {
      "field": "displayNameBySpoilerState.fullSpoilers",
      "visibleFromBook": "gotm",
      "storyBeatGate": "claw_identity_revealed",
      "fallback": "Imperial assassin"
    }
  ],
  "debugSafeLabel": "covert_enemy_01"
}
```

Debug overlays should show:

- current awareness state
- last seen/heard tile
- chosen doctrine action
- morale state
- terrain score
- danger tiles avoided

Player-facing overlays should only show:

- visible cone of sight
- alert state if readable
- target intent if unlocked by a player skill such as Whiskeyjack's read

## Next Audit Tasks

KNIHY / KANON

Confidence: `needs-audit`

Priority audits:

1. Darujhistan Assassin Guild hierarchy and named contracts.
2. Claw Hand/cell structure, Topper/Pearl examples and warren-entry limits.
3. Ordinary city guard behavior in `gotm` and `tth`.
4. Mage self-preservation and counter-magic behavior across Pale/Darujhistan scenes.
5. Moranth/sapper blast literacy by army and era.

---

HRA / ADAPTACE

Next production steps:

1. Convert the six prototype profiles into `enemy_ai_profiles_seed.json`.
2. Add AI behavior tests to the playable prototype.
3. Wire AI cone-of-sight visualization to hover/selection rules.
4. Add `observedThreats` memory for combo-aware responses.
5. Gate enemy display names through `spoiler_schema_seed.json`.
