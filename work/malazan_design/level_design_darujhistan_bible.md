# Darujhistan Level Design Bible - Canon First

Canon-facing and game-facing guide for the first playable Darujhistan tactical spaces.

Purpose:

- keep the first prototype rooted in `gotm-darujhistan`
- make Darujhistan feel like a layered city, not a flat combat board
- define tactical map rules for alleys, rooftops, estates, hidden routes, shadows, elevation and civic objects
- support the level editor without turning canon locations into generic tile themes
- keep later-book Darujhistan details spoiler-gated

Rule:

- Above every separator is book/canon material or cautious synthesis.
- Below every separator is game adaptation.
- Do not treat level-editor convenience as canon.
- If a district, faction or object depends on a later book, tag it and hide it from first-book missions.
- If a visual detail is not checked, mark it `needs-audit`.

Related files:

- `places_geography_canon_bible.md`
- `organizations_military_units_canon_bible.md`
- `character_canon_bible_gardens_of_the_moon.md`
- `enemy_ai_behavior_bible.md`
- `visual_do_not_break_bible.md`
- `spoiler_schema_seed.json`
- `character_state_registry_seed.json`

## City Design Principle

KNIHY / KANON

Confidence: `supported`

What Darujhistan is in the first campaign:

- A major Genabackan city under visible civic politics and hidden powers.
- A city of thieves, assassins, nobles, taverns, trade, mages, old temples, masked information networks and political fear.
- A place where Council, noble houses, T'orrud Cabal, Assassin Guild, Eel/Phoenix Inn network, Malazan infiltration, Rake/Moon's Spawn pressure and Raest/Tyrant history intersect.
- Not just a military target. The city has social life, humor, decadence, private grudges, fear, hidden defenses and older supernatural foundations.

Do not contradict:

- Do not make Darujhistan a simple battlefield.
- Do not make the public Council the city's only true power.
- Do not make the Assassin Guild, Cabal and Eel network interchangeable.
- Do not expose later `tth` city states in `gotm` missions.
- Do not make Phoenix Inn only a rest/heal menu.

Unknowns / audit notes:

- Exact street-by-street map requires targeted `gotm` and later `tth` audit.
- Exact architecture palette needs deeper description extraction.
- K'rul's Temple / K'rul's Bar state needs book-era audit.

---

HRA / ADAPTACE

Design pillars:

- `vertical city`: rooftops, balconies, walls, cellar stairs, raised courtyards
- `hidden city`: secret routes, message drops, shadowed alleys, Cabal wards
- `social city`: inn hub, nobles, servants, guards, crowds, witnesses
- `danger city`: assassins, imperial agents, munitions, old buried power
- `tactical city`: light/shadow, sound, patrol cones, destructible cover, climb routes

First prototype promise:

- The same map should support sneaking, fighting, setting a charge, fleeing through an alley, using height, hiding in shadow and triggering an objective.

## Book-Era And Spoiler Locks

KNIHY / KANON

Confidence: `supported`

`gotm-darujhistan` safe elements:

- Bridgeburner covert operation context.
- Darujhistan public politics, nobles and Council pressure.
- Assassin Guild conflict.
- T'orrud Cabal hidden magical pressure.
- Eel/Phoenix Inn network as a hidden social/intelligence layer.
- Moon's Spawn/Rake pressure above city events.
- Raest/Jaghut Tyrant danger as first-book scenario pressure.
- Old K'rul temple context in first-book supernatural city layer.

Later-book locked elements:

- Later Darujhistan aftermaths and changed city states.
- Later identity/fate states for characters such as Cutter, later Kruppe context, post-GotM consequences and late Bridgeburner myth.
- Finnest House and later Trygalle/late city conditions must be tagged by book before use.

Do not contradict:

- Do not show late-series Darujhistan as the default city in `gotm`.
- Do not reveal future fates through map labels, codex popups, object names or loading screens.

---

HRA / ADAPTACE

Every Darujhistan level file should include:

```json
{
  "locationId": "darujhistan_alley_test_01",
  "missionEra": "gotm-darujhistan",
  "readerSpoilerMax": "playerSetting",
  "districtTag": "needs-audit",
  "publicLayer": ["council", "noble_house", "city_guard"],
  "hiddenLayer": ["assassins_guild", "eel_network", "torrud_cabal"],
  "forbiddenLabels": ["cutter", "post_tth_darujhistan", "late_bridgeburner_state"],
  "storyBeatGates": []
}
```

UI rule:

- Map labels should be mundane until discovered: `quiet courtyard`, `locked cellar`, `old shrine`, `guild roof route`.
- After discovery, labels may become more precise: `Cabal warded cellar`, `Guild lookout`, `Circle Breaker drop`.

## Tactical Geometry

KNIHY / KANON

Confidence: `inferred`

Book-facing basis:

- Darujhistan has roofs, alleys, taverns, estates, hidden mage spaces, old temples and assassin routes.
- City conflict should allow vertical movement, surveillance, ambush and concealed movement.
- The books support layered urban play more than open field fighting in this location.

Do not contradict:

- Do not make every encounter a broad plaza.
- Do not make rooftops cosmetic if assassins and thieves are active.
- Do not make elevation ignore line of sight or access cost.

---

HRA / ADAPTACE

Hex grid rules:

- Use isometric hex tiles.
- Battlefield does not need to be one perfect giant hexagon; use irregular city-shaped playable areas.
- Grid lines should be almost invisible until hover/path mode.
- Characters and objects stand on the optical center of their tile, slightly lower than geometric center.
- Height levels:
  - `0`: street / ground
  - `1`: step, curb, low platform, small terrace; normal climb
  - `2`: balcony, wall ledge, roof edge; expensive climb or stairs/ladder route
  - `3`: roof/building mass; blocked unless route, stairs, rope, magic or special climb
  - `4+`: scenery / tower / Moon's Spawn pressure / unreachable without scenario rule

Movement rule:

```json
{
  "heightDeltaCost": {
    "0": 1,
    "1": 1,
    "2": 3,
    "3": "blockedForNormalMovement"
  },
  "specialAccess": ["stairs", "ladder", "rope", "roofRoute", "warrenStep", "scenarioOnly"]
}
```

Visibility:

- Higher tile extends sight but increases exposure.
- Low wall gives cover but not full concealment.
- Roof edge creates blind spots below.
- Smoke blocks line of sight but increases suspicion/noise.
- Shadow tiles reduce detection if the unit is still or sneaking.

## First Playable Map Slice

KNIHY / KANON

Confidence: `inferred`

Canon-safe first slice:

- A street/alley tactical space in `gotm-darujhistan`.
- Connected to Bridgeburner covert movement, Assassin Guild pressure and city watch/civilian risk.
- Should suggest a larger city: nearby tavern, old shrine, noble wall, roof route, cellar door, market object, drainage or alley split.

Do not contradict:

- Do not locate the first test in a late-book location.
- Do not make the Bridgeburners publicly march through the city as conquerors.
- Do not make the fight only about killing enemies if stealth/sabotage is available.

---

HRA / ADAPTACE

Prototype map `darujhistan_alley_test_01`:

- map size target: roughly 18-26 hexes wide by 14-20 hexes deep, irregular outline
- party start: shadowed service lane / rear courtyard
- enemy cluster: patrol or hired blades near a lit lane
- optional hazard: barrel, loose cart, locked door, climbable wall, narrow roof stair
- objective: reach/plant/recover/observe rather than only kill
- victory:
  - complete objective and extract
  - or defeat all hostile enemies if combat route is chosen
- failure:
  - all player characters incapacitated
  - alarm reaches forbidden threshold
  - story-critical witness/objective destroyed

Required tactical features:

- at least three shadow pockets
- at least two elevation levels
- at least one high route
- at least one blocked-by-height path
- at least one destructible object
- at least one interactable noncombat object
- at least two enemy patrol cones
- at least one escape path that opens after action

## District And Space Types

KNIHY / KANON

Confidence: `supported`

Darujhistan-safe space families:

- tavern / inn social hub
- noble estate / garden / wall
- alley / service lane / backstreet
- rooftop / balcony / wall route
- market / civic street
- old temple / shrine / cellar
- Cabal-linked private interior
- Assassin Guild route / hidden nest / catacomb-like space
- Council/noble public space

Do not contradict:

- Do not make all districts equally poor or equally rich.
- Do not make every hidden space supernatural.
- Do not give public city guard access to every secret network.

---

HRA / ADAPTACE

Level modules:

```json
[
  {
    "moduleId": "alley_service_lane",
    "use": "stealth movement, patrol evasion, ambush",
    "tiles": ["stoneStreet", "shadow", "doorway", "crate", "barrel"],
    "owners": ["city", "noble_house", "eel_network"]
  },
  {
    "moduleId": "roof_route",
    "use": "thief/assassin movement, sight advantage",
    "tiles": ["roof", "roofEdge", "ladder", "chimney"],
    "owners": ["assassins_guild", "thieves", "private"]
  },
  {
    "moduleId": "noble_garden_wall",
    "use": "social infiltration, guarded objective",
    "tiles": ["pavedCourt", "garden", "lowWall", "lockedGate"],
    "owners": ["noble_house", "city_guard"]
  },
  {
    "moduleId": "old_temple_cellar",
    "use": "supernatural pressure, hidden route",
    "tiles": ["oldStone", "stairs", "wardedDoor", "coldShadow"],
    "owners": ["old_god", "cabal", "unknown"]
  }
]
```

## Materials And Tile Palette

KNIHY / KANON

Confidence: `inferred`

Book-facing basis:

- Darujhistan is urban, wealthy and layered.
- It should not look like desert wilderness, grassland board, or generic dungeon unless the specific space demands it.
- Streets, roofs, cellars, old temple stone and noble gardens can coexist.

Do not contradict:

- Do not use one color for the whole city.
- Do not place grassy wilderness as default Darujhistan street terrain.
- Do not make every tile a repeated obvious stamp.

---

HRA / ADAPTACE

Initial editor materials:

```json
[
  {
    "materialId": "warm_city_stone",
    "use": "main streets/courtyards",
    "walkCost": 1,
    "visual": "muted ochre/grey stone, almost invisible seams"
  },
  {
    "materialId": "dark_alley_stone",
    "use": "shadow lanes",
    "walkCost": 1,
    "stealthBonus": 2,
    "visual": "cooler dark stone, no black rectangles"
  },
  {
    "materialId": "roof_tile",
    "use": "roof movement",
    "walkCost": 1,
    "heightDefault": 2,
    "visual": "muted red-brown or dark ceramic shapes"
  },
  {
    "materialId": "old_temple_stone",
    "use": "ancient shrine/cellar",
    "walkCost": 1,
    "warrenPressure": "low",
    "visual": "older colder stone, subtle cracks"
  },
  {
    "materialId": "noble_paving",
    "use": "estate/courtyard",
    "walkCost": 1,
    "visual": "cleaner fitted stone, restrained ornamental edge"
  },
  {
    "materialId": "market_ground",
    "use": "civic street/market",
    "walkCost": 1,
    "noiseModifier": 1,
    "visual": "stone with dust, scraps and worn traffic marks"
  },
  {
    "materialId": "cellar_floor",
    "use": "interior lower space",
    "walkCost": 1,
    "visibilityModifier": -1,
    "visual": "flat old slabs, damp dark edges"
  }
]
```

Visual lock:

- No random dots on tiles.
- No heavy grid.
- Tile variation should come from large texture patches, edge wear and light/shadow, not speckle noise.
- Hover/selection should color the tile subtly without turning the whole grid grey.

## Object Palette

KNIHY / KANON

Confidence: `inferred`

Canon-safe urban object categories:

- barrels, crates, chests, sacks and market goods
- doors, gates, shutters, ladders, stairs, wells and walls
- torches, lamps, brazier/fireplace objects where appropriate
- low garden walls, benches, noble screens and planters
- old shrine stones, broken statuary, cellar supports
- message drops, chalk signs, hidden marks
- munitions-related objects only where Bridgeburners/sappers justify them

Do not contradict:

- Do not scatter random fantasy relics everywhere.
- Do not make every object magical.
- Do not make objects visually float or cast large fake shadows.
- Do not give permanent outlines; outline only on hover/selection.

---

HRA / ADAPTACE

Initial object classes:

```json
[
  {
    "objectId": "barrel",
    "category": "breakable",
    "footprint": 1,
    "cover": "low",
    "interactions": ["break", "push_if_empty"],
    "visualRule": "grounded on optical center, no permanent outline"
  },
  {
    "objectId": "chest",
    "category": "openable",
    "footprint": 1,
    "interactions": ["open", "lockpick", "inspect"],
    "visualRule": "single chest, not fused with barrel, lock centered"
  },
  {
    "objectId": "stone_block",
    "category": "unbreakable",
    "footprint": 1,
    "cover": "medium",
    "interactions": ["inspect"],
    "visualRule": "angular rock, not oval blob"
  },
  {
    "objectId": "tree",
    "category": "unbreakable",
    "footprint": 1,
    "cover": "medium",
    "interactions": ["hideBehind"],
    "visualRule": "visible root and trunk, not oval/rectangle"
  },
  {
    "objectId": "low_wall",
    "category": "unbreakable",
    "footprint": "edge",
    "cover": "medium",
    "interactions": ["vault_if_height_allows"],
    "visualRule": "edge obstacle, not full block unless height says so"
  },
  {
    "objectId": "ladder",
    "category": "traversal",
    "footprint": "edge",
    "interactions": ["climb"],
    "visualRule": "attached to height change"
  },
  {
    "objectId": "well",
    "category": "interactable",
    "footprint": 1,
    "interactions": ["inspect", "hideItem", "noiseDrop"],
    "visualRule": "simple stone ring, clean silhouette"
  },
  {
    "objectId": "banner",
    "category": "readable",
    "footprint": 1,
    "interactions": ["inspect"],
    "visualRule": "small civic/noble marker, era-safe symbol"
  },
  {
    "objectId": "message_drop",
    "category": "quest",
    "footprint": 1,
    "interactions": ["collect", "leaveMessage"],
    "visualRule": "subtle mark, only readable when selected"
  },
  {
    "objectId": "old_shrine_stone",
    "category": "lore",
    "footprint": 1,
    "interactions": ["inspect", "senseWarren"],
    "visualRule": "ancient but not glowing unless story demands it"
  },
  {
    "objectId": "market_awning",
    "category": "cover",
    "footprint": 2,
    "interactions": ["duckUnder", "cutRope"],
    "visualRule": "thin cover with readable height"
  },
  {
    "objectId": "locked_door",
    "category": "gate",
    "footprint": "edge",
    "interactions": ["lockpick", "break", "key", "listen"],
    "visualRule": "clear door edge, no huge UI outline"
  }
]
```

Hover rule:

- On object hover, show white silhouette outline only around the object.
- Show object name in a small minimalist tooltip at top or near cursor, not as floating permanent label.

## Light, Shadow And Civilians

KNIHY / KANON

Confidence: `supported`

Book-facing basis:

- Darujhistan urban play involves watchers, informants, assassins and social consequences.
- Shadow and concealment matter in city movement.
- Civilians and witnesses should affect stealth and political consequences.

Do not contradict:

- Do not make stealth only a combat invisibility stat.
- Do not make witnesses irrelevant in a political city.
- Do not make every civilian a combatant.

---

HRA / ADAPTACE

Light states:

```json
[
  {
    "lightState": "lit",
    "stealthModifier": -2,
    "sightModifier": 2,
    "civilianWitnessChance": "high"
  },
  {
    "lightState": "dim",
    "stealthModifier": 0,
    "sightModifier": 0,
    "civilianWitnessChance": "medium"
  },
  {
    "lightState": "shadow",
    "stealthModifier": 2,
    "sightModifier": -1,
    "civilianWitnessChance": "low"
  },
  {
    "lightState": "smoke",
    "stealthModifier": 1,
    "sightModifier": -3,
    "noiseSuspicion": 2
  }
]
```

Civilian systems:

- `witness`: may raise suspicion or later rumor
- `servant`: may open estate route if social state allows
- `drunk`: noisy cover, unreliable witness
- `vendor`: blocks tile, can be moved by panic or bribe
- `runner`: carries alarm between zones

Prototype rule:

- Civilians do not need full simulation in the first combat prototype, but level data should reserve civilian lanes and alarm paths.

## Faction-Owned Spaces

KNIHY / KANON

Confidence: `supported`

Darujhistan power layers:

- Council/noble layer: public civic and estate spaces.
- T'orrud Cabal: hidden magical authority and warded spaces.
- Assassin Guild: contracts, hidden routes, assassination war and Guild politics.
- Eel/Phoenix Inn network: informal intelligence and social counter-power.
- Malazan infiltration: covert Bridgeburner/imperial pressure.

Do not contradict:

- Do not let one faction own the whole city.
- Do not let the player know every space owner by default.
- Do not make hidden factions public UI labels before discovery.

---

HRA / ADAPTACE

Ownership fields:

```json
{
  "spaceId": "rear_courtyard_01",
  "publicOwner": "noble_house",
  "hiddenOwner": "eel_network",
  "threatOwner": "assassins_guild",
  "discoveredByPlayer": false,
  "displayName": {
    "undiscovered": "Rear Courtyard",
    "discovered": "Eel Message Yard"
  }
}
```

Faction effects:

- Council/noble: guards, locked gates, servants, social access.
- Cabal: wards, magical alarms, hidden doors, high-risk truth.
- Guild: assassin routes, marked targets, roof ambushes.
- Eel/Phoenix: clues, rumors, hidden safe routes.
- Malazan: planted munitions, covert camps, extraction points.

## Mission Templates

KNIHY / KANON

Confidence: `inferred`

Canon-safe mission types for `gotm-darujhistan`:

- covert observation
- message interception
- sabotage preparation
- planted charge/extraction
- rooftop approach
- noble estate infiltration
- assassin-war complication
- Cabal ward discovery without full explanation
- Phoenix Inn social planning

Do not contradict:

- Do not make the first campaign a conquest of districts.
- Do not make Bridgeburners behave as public occupiers.
- Do not make every mission end in a kill-all fight.

---

HRA / ADAPTACE

Mission seeds:

```json
[
  {
    "missionId": "bb_observe_assassin_route",
    "type": "stealthRecon",
    "party": ["whiskeyjack", "kalam", "fiddler", "test_ben"],
    "mainObjective": "observe patrol/assassin route and exit unseen",
    "combatAllowed": true,
    "perfectOutcome": "no alarm and route mapped"
  },
  {
    "missionId": "bb_hidden_charge_lane",
    "type": "sapperSetup",
    "party": ["fiddler", "kalam"],
    "mainObjective": "plant charge or prepare object rig, then escape",
    "combatAllowed": true,
    "perfectOutcome": "charge placed, no civilian witness"
  },
  {
    "missionId": "phoenix_contact_drop",
    "type": "socialStealth",
    "party": ["crokus", "kruppe_or_contact"],
    "mainObjective": "retrieve message without exposing the network",
    "combatAllowed": false,
    "perfectOutcome": "message recovered and false trail planted"
  },
  {
    "missionId": "noble_wall_entry",
    "type": "infiltration",
    "party": ["kalam", "fiddler", "whiskeyjack"],
    "mainObjective": "enter estate perimeter and identify locked route",
    "combatAllowed": true,
    "perfectOutcome": "entry mapped, no guard death"
  }
]
```

## Level Editor Requirements

KNIHY / KANON

Confidence: `inferred`

Editor tooling is game-facing, but must protect canon:

- It should distinguish public and hidden faction ownership.
- It should tag era and spoiler gates.
- It should prevent late-book objects from appearing in early missions without warnings.

Do not contradict:

- Do not let editor presets silently introduce later-book spoilers.
- Do not label hidden powers openly in player-facing mode.

---

HRA / ADAPTACE

Editor modes:

- `terrain`: paint materials and height
- `light`: paint lit/dim/shadow/smoke-ready zones
- `objects`: place object palette entries
- `factions`: assign public/hidden owners
- `patrols`: draw patrol routes and cones of sight
- `alarms`: connect witnesses, runners, bells, guard posts and magical alarms
- `objectives`: place mission targets and extraction
- `spoilers`: validate mission era and player-facing labels

Required editor validation:

```json
[
  {
    "ruleId": "missing_mission_era",
    "severity": "error",
    "message": "Darujhistan level must declare missionEra."
  },
  {
    "ruleId": "late_book_label_in_gotm",
    "severity": "error",
    "message": "Player-facing label uses later-book term in gotm mission."
  },
  {
    "ruleId": "floating_object",
    "severity": "warning",
    "message": "Object optical footpoint is not aligned to tile."
  },
  {
    "ruleId": "unreachable_objective",
    "severity": "error",
    "message": "Objective cannot be reached by any legal path."
  },
  {
    "ruleId": "ai_without_patrol_or_guard",
    "severity": "warning",
    "message": "Enemy has no patrol, guard point or scripted reason to stand here."
  },
  {
    "ruleId": "shadowless_stealth_map",
    "severity": "warning",
    "message": "Stealth mission has too few shadow/concealment tiles."
  }
]
```

## Visual Production Locks

KNIHY / KANON

Confidence: `supported`

Canon-facing visual risks:

- Darujhistan must not become a generic dungeon, generic desert, or generic medieval town without hidden layers.
- Old gods, Cabal, assassins and city politics should be suggested by composition, not plastered as obvious labels.

Do not contradict:

- Do not use overly ornate AI fantasy backgrounds that overwhelm tactical clarity.
- Do not show faction symbols before the player could know them.
- Do not make every corner grim and abandoned; this is a living city.

---

HRA / ADAPTACE

Approved production direction:

- minimalist proportional pixel art
- warm stone and city dust as base, with restrained cool shadow
- almost invisible grid
- tile highlights only when tactical mode needs them
- no random dots on tiles
- no large fake shadows under objects or characters
- no rectangular hover boxes
- silhouettes and edge shapes must read at gameplay zoom
- objects grounded at optical center
- roofs and height levels drawn with consistent side faces; no broken lower edge geometry

Camera / composition:

- leave left HUD strip space for party busts
- keep battlefield shifted right enough not to overlap portraits
- do not place key hover tooltips under the left party strip
- large scenario entities should have scripted framing rather than ordinary tile placement

## Next Audit Tasks

KNIHY / KANON

Confidence: `needs-audit`

Priority audits:

1. Exact `gotm` Darujhistan street, roof, estate and tavern descriptions.
2. Phoenix Inn layout/function and social circle details.
3. K'rul's Temple first-book state versus later K'rul's Bar state.
4. Assassin Guild route/nest/catacomb details.
5. T'orrud Cabal member list, ward behavior and hidden spaces.
6. Council/noble house locations and social access points.
7. Darujhistan later `tth` visual state, kept separate from `gotm`.

---

HRA / ADAPTACE

Next production steps:

1. Create `darujhistan_level_palette_seed.json`.
2. Create `darujhistan_mission_seed_gotm.json`.
3. Convert first object palette into editor assets.
4. Build one playable irregular isometric hex map with two height levels, shadow zones and patrol cones.
5. Add editor validation for mission era, spoiler labels, unreachable objectives and missing shadow routes.
