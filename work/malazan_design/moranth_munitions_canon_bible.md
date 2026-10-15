# Moranth Munitions Canon Bible - Canon First

Canon-facing first-pass bible for Moranth munitions, sapper handling, named munition families, battlefield use, visual guidance and RPG-safe adaptation.

Purpose:

- distinguish cusser, sharper, cracker, burner/flamer, smoker, sparker, grenado and quarrel-mounted variants
- keep Moranth munitions scarce, frightening and tactically specific
- prevent Fiddler and other sappers from becoming generic grenade classes
- support skill design, object interactions, icon art, blast radius rules and level editor props
- separate book facts from game adaptation

Rule:

- Above every separator is book/canon material or cautious synthesis.
- Below every separator is game adaptation.
- Munition names are not interchangeable.
- A `grenado` can be a grenade-like body/carrier in some contexts; do not assume it is always its own payload type.
- If a munition effect is inferred from name only, mark it.
- Friendly fire and mishandling risk are core, not optional flavor.

Related files:

- `warfare_armies_tactics_canon_bible.md`
- `item_canon_bible.md`
- `item_visual_bible.md`
- `character_canon_bible_bridgeburners.md`
- `visual_do_not_break_bible.md`
- `spoiler_era_policy_bible.md`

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

## Core Munition Model

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Moranth alchemy changes imperial saboteur practice; Bridgeburners use munitions in Darujhistan street sabotage.
- `gotm`: mines are placed under cobbles in fire-hardened clay; Fiddler names Sparkers, Flamers and a Cusser in one Darujhistan mine plan.
- `gotm`: opened warrens can draw explosive force from mundane Moranth munitions.
- `dhg`: Fiddler uses quarrel-mounted Moranth munitions in Seven Cities; cussers, flamers, masonry crackers and other types appear as precious supplies.
- `moi`: Bridgeburner and marine/sapper use continues in war contexts.
- `hoc`: otataral does not go well with Moranth munitions, especially burners/flamers and heat/magic.
- `bh`: Cuttle, Strings/Fiddler and other marines handle crates, grenados, wall-breakers, cussers, sharpers, burners, smokers and crackers in urban/siege fighting.
- `dod`: later Bonehunter context keeps munitions as scarce, counted, emotionally important sapper tools.

What the books establish:

- Moranth munitions are alchemical/mundane weapons, not spells.
- They are strongly associated with Malazan sappers, marines and Bridgeburner/Bonehunter practical warfare.
- They can be thrown, planted, packed into walls, fitted to quarrels, loaded into specialized crossbow cradles, hidden under streets or used as mines.
- They are dangerous to enemies and allies.
- Experienced soldiers fear mishandling them.
- They are carried, hoarded, counted and packed carefully.
- Their use can be morally ugly even when tactically effective.

Do not contradict:

- Do not make munitions infinite.
- Do not make every munition a simple damage grenade.
- Do not make every soldier proficient with them.
- Do not treat Moranth munitions as spell effects.
- Do not remove friendly fire.
- Do not ignore warren and otataral interactions.

Unknowns / audit notes:

- Exact visual difference among named subtypes is often less explicit than their effect/use.
- Need later scene-by-scene audit for `rg`, `dod`, `tcg` marine/sapper usage.

---

HRA / ADAPTACE

Global RPG rules:

- Munitions are inventory-limited.
- Every munition has `handlingRisk`.
- Every damaging munition has `friendlyFire: true`.
- Heavy munitions have `minimumSafeRange`.
- Planted munitions need `armingTime`, `trigger`, `disarmDifficulty` and `blastPreview`.
- Throwing and planting should be separate actions.
- Munitions can damage terrain and objects.
- Sappers reduce risk, but never erase it.

Core data shape:

```json
{
  "munitionId": "munition_cusser",
  "family": "Moranth",
  "form": "grenado / quarrel / mine / wall-breaker / packet",
  "payloadType": "blast / shrapnel / fire / smoke / breach",
  "rarity": "common / limited / rare / scenario",
  "handlingRisk": "low / medium / high / extreme",
  "friendlyFire": true,
  "visibleFromBook": "gotm"
}
```

## Sapper Handling And Storage

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `bh`: grenados are packed in padded crates, compared visually to eggs in nests of padding.
- `bh`: other soldiers sit away nervously from opened crates.
- `bh`: Cuttle tosses a sharper casually enough to alarm others, reinforcing both familiarity and danger.
- `bh`: wall-breakers and munitions are set against walls under pressure, and mistakes can become catastrophic.
- `bh`: sappers running with cussers and crackers are treated as a distinct hazard.
- `dod`: later soldiers count sharpers, smokers, crackers and hidden cussers carefully.

What the books establish:

- Proper packing matters.
- Sappers understand the difference between carrying, arming, throwing and setting.
- Non-sappers are often nervous near armed or unpacked munitions.
- Expert confidence can look insane to everyone else.
- Munitions are not casual camp gear.

Do not contradict:

- Do not store munitions loose in ordinary backpack slots without risk.
- Do not let characters juggle or throw them safely unless they are experts and the scene supports it.
- Do not let heavy munitions be quick-swapped like arrows.

---

HRA / ADAPTACE

Handling rules:

- `packed`: safe inventory state; cannot detonate unless extreme event.
- `drawn`: held/readied; may restrict movement or trigger nervous barks.
- `armed`: dangerous; impact, fire, magic or mishandling can trigger.
- `planted`: can be triggered/detonated/disarmed.
- `unstable`: timer or mishap check active.

Skill checks:

- Sapper characters use `Sappercraft`.
- Non-sappers can carry packed munitions, but arming/planting gets high misfire risk.
- Panic, fire, warren backlash or falling can force handling checks.

## Cusser

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `gotm`: a Cusser is part of Fiddler's Darujhistan mine plan.
- `dhg`: Fiddler uses cusser quarrels; one cusser can radically change a mounted or monster encounter.
- `dhg`: cussers are hoarded by military engineers; running out is strategically painful.
- `dhg`: fifty-five cussers at the Sekala ford create a catastrophic blast; a witness later states the ford is now a trench and another scene notes the engineers are out of cussers.
- `bh`: cussers are used in wall-breakers, crossbow/lobber contexts, building demolition and desperate battle decisions.
- `bh`: multiple cussers or a wagon-load scale into battlefield/city-level devastation.
- `dod`: later sapper thinking treats a hidden cusser as a final terrible option.

What the books establish:

- A cusser is a heavy/high-yield munition.
- It can be carried, thrown, fitted to quarrel/cradle, planted or built into larger charges.
- It is suitable for walls, buildings, heavy mobs, monsters, desperate last stands and major breach effects.
- It is feared by allies as well as enemies.

Visual facts from books:

- It can appear as an oversized grenado/munition body in later scenes.
- It can fit into specialized crossbow cradles.
- DHG388: massed cussers can produce water eruption, concussion, bodily debris and a terrain-changing trench effect in a ford context. This is a specific mass-use scene, not a single-cusser damage formula.
- Exact color and markings require audit.

Do not contradict:

- Do not make cussers common.
- Do not allow casual point-blank use without self-destruction risk.
- Do not make cussers equivalent to sharpers.
- Do not use cussers for tiny precision damage.

---

HRA / ADAPTACE

Suggested mechanics:

```json
{
  "munitionId": "munition_cusser",
  "payloadType": "heavy_blast_breach",
  "rarity": "rare",
  "directDamage": 100,
  "splashDamage": 60,
  "radius": 2,
  "minimumSafeRange": 3,
  "terrainDamage": "high",
  "noise": "extreme",
  "handlingRisk": "extreme",
  "friendlyFire": true,
  "sapperOnlyRecommended": true
}
```

Use cases:

- Wall breach.
- Building collapse.
- Boss/monster emergency.
- Last-resort route clearing.
- Fiddler special throw or lobber shot, but limited ammo.

Visual:

- Larger clay/packed munition form, heavy silhouette, clear wax/plug detail.
- Do not use modern metal grenade shape.

## Sharper

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `dhg`: sharpers are named as remaining stock when cussers are gone.
- `dhg`: sharpers tear into bodies with iron slivers/shrapnel.
- `dhg`: sharpers are used to punch through enemy lines and massed infantry.
- `dhg`: at the Chain of Dogs, sharpers, burners and flamers thrown by sappers make a solid line of heavy infantry disintegrate.
- `bh`: sharpers can be held, thrown as grenados, fitted to quarrels and used in room/building clearing.
- `bh`: sharper detonations are recognizable by sound/effect.
- `bh`: specialized crossbow cradles can be configured to carry multiple sharpers.

What the books establish:

- A sharper is a fragmentation/anti-personnel munition.
- It is more common than cussers in many sapper contexts.
- It can be thrown or delivered by crossbow/quarrel/cradle.
- It is dangerous at close range and in confined spaces.

Visual facts from books:

- Can be a clay-ball grenado.
- Associated with small round munitions in later handling scenes.
- Exact markings/color require audit.

Do not contradict:

- Do not make sharpers harmless crowd-control.
- Do not use them as smoke bombs.
- Do not remove shrapnel/friendly-fire risk.

---

HRA / ADAPTACE

Suggested mechanics:

```json
{
  "munitionId": "munition_sharper",
  "payloadType": "fragmentation",
  "rarity": "limited",
  "directDamage": 50,
  "splashDamage": 25,
  "radius": 1,
  "minimumSafeRange": 2,
  "terrainDamage": "low",
  "noise": "high",
  "handlingRisk": "high",
  "friendlyFire": true
}
```

Use cases:

- Fiddler ranged special baseline.
- Anti-personnel splash.
- Doorway/room clearing.
- Enemy cluster punishment.

Prototype lock from current design:

- Fiddler's throw range should be at least 7 hexes.
- Tiles within radius 3 from Fiddler should be disabled for heavy throw mode when appropriate.
- Target hex takes full damage; adjacent splash takes 50% for current sharper-like throw tuning.

Visual:

- Small clay sphere/grenado, readable plug, simple pixel highlight.

## Cracker

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `dhg`: masonry crackers appear in Fiddler's supply crate.
- `dhg`: Fiddler's Trygalle-delivered crate contains seven cussers, thirteen masonry crackers and four flamers, after a warning not to jostle the package too much.
- `bh`: crackers are run with cussers for wall charges.
- `bh`: crackers appear as spike-shaped explosives fixed to wall-breaker bundles.
- `bh`: a cracker can be set into stone/foundation context and detonate in stone-chips/tile shards.
- `hoc`: Fiddler and Cuttle discuss angling crackers with a cusser deeper for a breach.

What the books establish:

- Crackers are breach/demolition munitions, strongly associated with stone, masonry, walls and foundations.
- Shape can be spike/wedge-like in checked `bh` context.
- They are not primarily a stun grenade.

Visual facts from books:

- Spike-shaped explosives in wall-breaker assemblage.
- Wedge-shaped copper-sheathed spike in one `bh` context.
- Exact subtype variation requires audit.

Do not contradict:

- Do not treat crackers as generic small firecrackers.
- Do not make crackers the default thrown anti-personnel munition.
- Do not ignore directional/placement logic.

---

HRA / ADAPTACE

Suggested mechanics:

```json
{
  "munitionId": "munition_cracker",
  "payloadType": "breach_directional",
  "rarity": "limited",
  "directDamage": 35,
  "splashDamage": 15,
  "radius": 1,
  "terrainDamage": "high_directional",
  "placementRequired": true,
  "handlingRisk": "high",
  "friendlyFire": true
}
```

Use cases:

- Crack a wall/floor/foundation.
- Combine with cusser to make wall-breaker.
- Destroy blocking stone object.
- Open alternate route in level editor mission.

Visual:

- Small spike/wedge, copper or clay/metal-sheathed, directional point.
- Icon should imply placement, not throwing.

## Burner

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `dhg`: burners are named as remaining engineer/sapper stock.
- `dhg`: sharpers, burners and flamers are thrown into massed infantry.
- `dhg`: after major cusser expenditure, only a crate or two of sharpers and burners remain, underscoring scarcity and engineer attachment to stores.
- `bh`: sacks of burners appear among wall munitions.
- `bh`: burner effect includes red flame through windows and burning victims.
- `bh`: a large number of burners among sapper kits contributes to fire.
- `hoc`: otataral reacts badly with Moranth munitions, particularly burners/flamers and heat/magic contexts.

What the books establish:

- Burners are incendiary munitions.
- They can create fire, area denial and severe burning.
- They are especially relevant to heat/otataral cautions.

Visual facts from books:

- Exact object form needs audit.
- Associated with clay/grenado family and sapper kits.

Do not contradict:

- Do not treat burners as simple damage-only grenades.
- Do not place them near otataral or magic without risk.
- Do not forget spreading fire and environmental danger.

---

HRA / ADAPTACE

Suggested mechanics:

```json
{
  "munitionId": "munition_burner",
  "payloadType": "incendiary_area",
  "rarity": "limited",
  "directDamage": 35,
  "damageOverTime": 15,
  "radius": 1,
  "creates": ["burning_tile", "smoke_light"],
  "terrainDamage": "medium_fire",
  "handlingRisk": "high",
  "friendlyFire": true,
  "otataralHeatRisk": true
}
```

Use cases:

- Area denial.
- Burn wooden obstacles.
- Force enemies out of cover.
- Dangerous in enclosed buildings.

Visual:

- Darker clay munition with soot/oil accent, red-orange burst only when active.

## Flamer

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `gotm`: Flamers are used in Darujhistan mines.
- `dhg`: Fiddler thinks of Moranth incendiaries and says a Flamer will burn shapeshifter threats like anyone else.
- `dhg`: Fiddler uses a flamer quarrel; it produces sheets of flame.
- `dhg`: Fiddler receives flamers in a supply cache.
- `dhg`: Fiddler counts four flamers in the crate delivered by Karpolan Demesand.
- `hoc`: flamers share the otataral/heat danger context with burners.

What the books establish:

- Flamers are explicitly incendiary.
- They can be mine payloads or quarrel-mounted munitions.
- They are effective against flesh/monsters and not just structures.

Visual facts from books:

- Exact form needs audit.
- In play, distinguish from burner only if useful; canon relation needs deeper subtype audit.

Do not contradict:

- Do not treat flamer as a weak torch effect.
- Do not merge with burner in canon sections without marking it as a game simplification.

---

HRA / ADAPTACE

Suggested mechanics:

```json
{
  "munitionId": "munition_flamer",
  "payloadType": "incendiary_burst",
  "rarity": "limited",
  "directDamage": 45,
  "splashDamage": 20,
  "radius": 1,
  "creates": ["flame_wash"],
  "terrainDamage": "medium_fire",
  "handlingRisk": "high",
  "friendlyFire": true,
  "otataralHeatRisk": true
}
```

Game simplification:

- For first prototype, `burner` and `flamer` may share an incendiary ruleset.
- Keep separate item IDs so later canon audit can split them.

Visual:

- Similar to burner but with stronger immediate flame flash icon.

## Smoker

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `bh`: smokers are named among sacks of munitions near a wall.
- `bh`: stolen grenados are identified as smokers and are considered perfect for a fast building assault.
- `dod`: sharpers, smokers, crackers and hidden cussers remain part of later sapper inventory logic.

What the books establish:

- Smokers are Moranth munitions.
- They are useful tactically in assault/entry contexts.
- The name and context strongly support smoke/concealment or obscuring effect, but exact mechanics require audit.

Do not contradict:

- Do not make smokers damaging explosives unless a checked scene supports it.
- Do not treat smokers as magical invisibility.

Unknowns / audit notes:

- Need exact scene audit to determine duration, color, density and whether any damage is involved.

---

HRA / ADAPTACE

Suggested mechanics:

```json
{
  "munitionId": "munition_smoker",
  "payloadType": "smoke_concealment",
  "rarity": "limited",
  "directDamage": 0,
  "radius": 2,
  "durationRounds": 2,
  "creates": ["smoke_cloud", "line_of_sight_block", "stealth_entry"],
  "handlingRisk": "medium",
  "friendlyFire": false,
  "sourceStatus": "supported-not-final"
}
```

Use cases:

- Block cone of sight.
- Cover Kalam approach.
- Cover Fiddler bomb-plant escape.
- Counter ranged enemies.

Visual:

- Grey clay munition, pale smoke bloom, not magical fog.

## Sparker

KNIHY / KANON

Confidence: `explicit but context-limited`

Primary book context:

- `gotm`: Fiddler names four Sparkers among seven planned mines in Darujhistan.
- `gotm`: non-munition sparkers also exist as gas-lamp lighting tools, so the term is context-sensitive.

What the books establish:

- In a munition plan, Sparkers are a mine payload/type.
- The same word can refer to mundane ignition/lighting devices elsewhere.

Do not contradict:

- Do not assume every `sparker` reference is Moranth munition.
- Do not finalize mechanical effect without deeper audit.

Unknowns / audit notes:

- Need focused `gotm` mine-plan audit to determine whether Sparkers are igniters, blast charges, fire-starting charges or another mine subtype.

---

HRA / ADAPTACE

Suggested provisional mechanics:

```json
{
  "munitionId": "munition_sparker",
  "payloadType": "mine_igniter_or_small_blast",
  "rarity": "scenario",
  "sourceStatus": "needs-audit",
  "useOnlyIn": ["gotm-darujhistan-mine-plan"]
}
```

Use cases:

- Do not expose as general inventory until audited.
- Use only in scripted Darujhistan mine setup if needed.

## Grenado

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `bh`: grenados are packed in crates.
- `bh`: a grenado can be identified as a sharper in one handling scene.
- `bh`: sharpers can be thrown as clay grenados.
- `bh`: a clay cusser-sized grenado shell can be modified to hold different payloads in a specialized launcher context.
- `dhg`: Fiddler throws a grenado that produces liquid fire effect in a dangerous close encounter.

What the books establish:

- `Grenado` can denote a grenade-like munition body or thrown munition form.
- A grenado may carry a sharper-like payload or other payload depending scene.
- It is not safe to treat `grenado` as one fixed payload family.

Do not contradict:

- Do not make `grenado` a separate damage type by default.
- Do not ignore the payload inside.

---

HRA / ADAPTACE

Data model:

```json
{
  "form": "grenado",
  "payload": "sharper / burner / flamer / cusser / smoker / custom",
  "delivery": "throw / lobber / cradle / mine"
}
```

UI:

- Display payload first: `Sharper Grenado`, `Smoker Grenado`, `Cusser Grenado`.
- If payload unknown, show `Unknown Grenado` and block casual use unless a sapper identifies it.

Visual:

- Clay ball/body with payload-specific small color/marking.

## Quarrel-Mounted And Crossbow Delivery

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `dhg`: Fiddler has quarrel-mounted Moranth munitions and counts remaining payloads, including cussers and flamers.
- `dhg`: cusser quarrels and flamer quarrels are used in mobile fights.
- `bh`: Strings/Fiddler uses a lobber crossbow with cusser and sharper payloads.
- `bh`: specialized later crossbow/cradle design can launch cusser-sized grenados and modular payload carriers without shafts.

What the books establish:

- Crossbow delivery is a real sapper method.
- Munition quarrels are different from ordinary bolts.
- Specialized weapons/cradles can improve range and handling.
- Such equipment is rare and character-specific.

Do not contradict:

- Do not give every crossbow user munition quarrels.
- Do not let ordinary bows fire cussers.
- Do not ignore weapon balance, range and payload size.

---

HRA / ADAPTACE

Weapon modules:

```json
[
  {
    "weaponId": "sapper_crossbow_quarrel",
    "allowedPayloads": ["sharper", "flamer", "cusser"],
    "requires": ["sapper_training"],
    "rangeBonus": 1
  },
  {
    "weaponId": "lobber_crossbow",
    "allowedPayloads": ["cusser", "sharper"],
    "requires": ["sapper_training", "heavy_payload_handling"],
    "rangeBonus": 2
  },
  {
    "weaponId": "tak_modular_cradle",
    "allowedPayloads": ["cusser", "five_sharpers", "three_burners"],
    "visibleFromBook": "bh",
    "spoilerGate": "late-equipment"
  }
]
```

Prototype:

- Fiddler can throw munitions now.
- Crossbow/lobber payloads can be added after range UI is stable.

## Mines And Hidden Charges

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `gotm`: Bridgeburners conceal munitions under cobbles in Darujhistan.
- `gotm`: mines are planned with Sparkers, Flamers and a Cusser.
- `gotm`: Fiddler says the mines can bring down buildings/block intersections.

What the books establish:

- Hidden charges and street sabotage are central to the Darujhistan operation.
- Munitions can be encased/hidden and triggered as mines.
- Structural consequences matter: blocked intersections, collapsed buildings, public panic.

Do not contradict:

- Do not make all munitions visible to enemies.
- Do not make mine placement risk-free.
- Do not forget civilian/urban consequences.

---

HRA / ADAPTACE

Mine mechanics:

- `hidden`: visible only to sapper/scan/detect.
- `armed`: trigger state active.
- `trigger`: proximity, remote, timed, scripted, warren-draw.
- `structuralEffect`: collapse, rubble, fire, blocked path, alarm.
- `civilianRisk`: mission score / moral consequence.

First prototype:

- Fiddler can plant a bomb on current tile or adjacent tile.
- Bomb detonates at end of round.
- After planting, Fiddler gains doubled movement for escape.
- Show blast radius and escape path before confirm.

## Warrens, Magic And Munitions

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `gotm`: Quick Ben explains that Moranth munitions are mundane weapons and opened warrens draw their explosive force.
- `gotm`: this interaction helps destroy/obliterate Raest's immediate threat in Darujhistan context.
- `warfare_armies_tactics_canon_bible.md`: broader warren tactical policy uses this as a high-risk rule, not routine combo.

What the books establish:

- Moranth munitions are not magic, but magic can interact with them violently.
- Open warrens near armed/exploding munitions are dangerous.
- This is powerful enough to matter against extreme threats, but should not be normalized.

Do not contradict:

- Do not make `Warren Draw` a safe damage multiplier.
- Do not let every mage deliberately amplify every bomb.
- Do not remove backlash, attention or fray risk.

---

HRA / ADAPTACE

Mechanic:

```json
{
  "status": "Warren Draw",
  "trigger": "open_warren_near_armed_munition",
  "effects": ["blast_amplification", "misfire_risk", "caster_strain", "attention_gain", "fray_gain"],
  "allowedUse": "rare_high_risk_combo"
}
```

Test Ben combo:

- `Warren Draw Trap`: deliberately open a controlled Imperial Warren thread near a planted charge.
- Cost: high Strain, high Attention, chance of misfire.
- Should be story/skill-gated, not default.

## Otataral, Heat And Munitions

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `hoc`: Kalam reflects that otataral reacts badly with Moranth munitions, especially burners/flamers; heat and magic around otataral are dangerous.
- `hoc`: reports were kept deliberately vague, implying the interaction is dangerous, politically/militarily sensitive or poorly understood.

What the books establish:

- Otataral is not simply anti-magic when explosives/fire are involved.
- Burners/flamers are especially risky in otataral contexts.
- Hot otataral plus magic is a serious unknown/danger.

Do not contradict:

- Do not let Kalam casually combine otataral long-knife, fire munitions and magic as a clean combo.
- Do not treat otataral as making munitions safer.
- Do not expose this mechanic in early `gotm` unless spoiler/era permits.

---

HRA / ADAPTACE

Mechanic:

```json
{
  "status": "Otataral Heat Risk",
  "trigger": "otataral_near_incendiary_munition_or_hot_magic",
  "effects": ["misfire", "anti_magic_burst", "uncontrolled_fire", "caster_lockout"],
  "visibleFromBook": "hoc"
}
```

Spoiler rule:

- If player has not read through `hoc`, hide exact explanation.
- Show only generic warning: `This interaction is poorly understood and dangerous.`

## Munition Availability By Era

KNIHY / KANON

Confidence: `supported`

Availability notes:

- `gotm`: Sparkers, Flamers, Cusser, hidden mines and general Moranth munitions are safe to show in Darujhistan-era sabotage.
- `dhg`: Fiddler's quarrel-mounted stock, cussers, flamers, masonry crackers and field scarcity are safe after `dhg`.
- `moi`: Bridgeburner/Pannion War sapper use needs deeper mission audit.
- `hoc`: otataral/munition danger becomes visible after `hoc`.
- `bh`: smokers, advanced wall-breakers, grenado handling, Cuttle/Strings procedures and modular cradle ideas become safe after `bh`.
- `dod`: later Bonehunter inventory culture and scarcity notes become safe after `dod`.

Do not contradict:

- Do not show `bh` modular cradle or `hoc` otataral interaction in a `gotm`-only UI.
- Do not use later Bonehunter logistics to explain early Bridgeburner supplies unless framed as later commentary.

---

HRA / ADAPTACE

Spoiler gates:

```json
{
  "munitionVisibility": {
    "gotm": ["sparker", "flamer", "cusser", "hidden_mine", "moranth_munitions_general"],
    "dhg": ["munition_quarrel", "masonry_cracker", "fiddler_field_stock"],
    "hoc": ["otataral_heat_risk"],
    "bh": ["smoker", "wall_breaker_bundle", "modular_cradle", "advanced_lobber"],
    "dod": ["late_bonehunter_inventory_culture"]
  }
}
```

## Visual Production Rules

KNIHY / KANON

Confidence: `supported`

Visual facts:

- Clay-ball/grenado forms are strongly supported.
- Munitions are packed in crates/padding.
- Some payloads are quarrel-mounted.
- Crackers can be spike/wedge-like.
- Crates and satchels matter visually.

Do not contradict:

- Do not make them modern grenades, bombs with blinking lights or glass mana orbs.
- Do not overdecorate with glowing runes unless the scene has an active magical interaction.
- Do not make every subtype identical if UI needs tactical distinction.

---

HRA / ADAPTACE

Icon rules:

- Use simple pixel icons.
- No text letters on icons.
- No permanent frames around individual icons unless active/hover.
- Use payload color accents, not full palette shifts:
  - cusser: dark clay/heavy plug
  - sharper: tan clay with metal sliver accent
  - cracker: copper/bronze spike
  - burner/flamer: soot clay with small red/orange mark
  - smoker: grey clay with pale smoke curl
  - sparker: small ignition/spark mark, only if audited

Prop rules:

- Crate with padding for stored munitions.
- Satchel/pack for sapper carry.
- Planted charge uses small object with tile marker only when discovered.
- Armed charge can pulse subtly, but not glow like magic.

## Initial Game Balance Table

HRA / ADAPTACE

Not canon. First prototype tuning only.

| Munition | Role | Range | Radius | Direct | Splash / DOT | Terrain | Risk | Notes |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| Sharper | anti-personnel throw | 7 | 1 | 50 | 25 | low | high | Fiddler's baseline special |
| Cusser | heavy blast/breach | 5-7 | 2 | 100 | 60 | high | extreme | rare; minimum safe range |
| Cracker | placed breach | adjacent/place | 1 directional | 35 | 15 | high directional | high | wall/floor/foundation |
| Burner | area fire | 5 | 1 | 35 | 15/round | medium fire | high | creates burning tile |
| Flamer | flame burst | 5-7 | 1 | 45 | 20 | medium fire | high | can be quarrel payload |
| Smoker | concealment | 5 | 2 | 0 | 0 | none | medium | blocks sight, needs audit |
| Sparker | mine/ignition | placed | audit | audit | audit | audit | audit | use only in `gotm` mines |

Rules:

- Fiddler can make a normal close attack separately from special throw.
- Planting a bomb and throwing a munition are different actions.
- Planting can unlock doubled escape movement in current prototype.
- Blast previews must display direct and splash zones.
- Friendly fire must be visible before confirming.

## Next Audit Tasks

KNIHY / KANON

Confidence: `needs-audit`

Priority audits:

- Per-book table of every named munition scene.
- Exact visual distinctions among cusser, sharper, flamer, burner, cracker, smoker and sparker.
- Relationship between `burner` and `flamer`.
- Full `moi` sapper usage at Coral/Pannion contexts.
- Full `rg/dod/tcg` later Bonehunter munition use.
- Moranth manufacturing / color group relationship to munition supply.
- Whether `sparker` is igniter, blast type, mine trigger or a distinct payload.
- Full safe/unsafe combinations with warrens and otataral.

---

HRA / ADAPTACE

Suggested next implementation-facing artifacts:

- `moranth_munitions_registry_seed.json`
- `sapper_skill_system_bible.md`
- `munition_icon_sheet_rules.md`
- `explosion_preview_ui_rules.md`
- `level_editor_object_tags_bible.md`

## Scene-Grounded Subtype Distinctions: Fifth Closed Batch

KNIHY / KANON

Status: `scene-audited-bounded`, 2026-10-09. Names identify payload or use categories only where scenes support them. `Grenado` remains a body/delivery form, and `sparker` remains context-sensitive.

| Label | Directly supported distinction | Scene and witness | Confidence / gate | Explicit limit |
|---|---|---|---|---|
| Cusser | Heavy, scarce blast/breach payload. Massed use can alter a ford; wall-breaker assemblies pair cussers with directional crackers. | Fiddler's counted cache [DHG p0762](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0762.txt); wall-breaker handling [BH p0429](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0429.txt). | `scene-audited`; `dhg` then `bh`. | Massed terrain effect is not a single-cusser formula; colour and standard casing remain open. |
| Sharper | Anti-personnel fragmentation payload delivered as a grenado or other configured munition; grouped use tears apart massed infantry. | Handled grenado named sharper [BH p0364](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0364.txt); combined volley [DHG p0526](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0526.txt). | `scene-audited`; `dhg`/`bh`. | Exact fragment count, radius and casing marks are unknown. |
| Masonry cracker / cracker | Placed breaching payload; spike-shaped crackers can be angled around/with a cusser and structural debris becomes part of the hazard. | Combined charge [HoC p0353](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0353.txt); BH wall assembly [BH p0429](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0429.txt). | `scene-audited`; `hoc`/`bh`. | Not every mention proves identical size; `masonry` does not authorize anti-personnel precision use. |
| Burner | Counted incendiary payload distinct in name from flamer and sharper; battlefield scenes associate it with spreading fire and combined volleys. | Remaining stock [DHG p0393](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0393.txt); separate BH stock [BH p0431](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0431.txt). | `scene-audited-label/effect-family`; `dhg`/`bh`. | Exact chemistry and a universal visual difference from flamer remain unknown. |
| Flamer | Incendiary label associated with a heavy whoosh, mine payloads and dangerous sealed dust/material; it remains textually distinct from burner. | Darujhistan mine plan [GotM p0360](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0360.txt); battle recognition [DHG p0455](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0455.txt); flamer dust [BH p0192](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0192.txt). | `scene-audited`; `gotm` onward. | The exact burner/flamer boundary is effect emphasis, not a proven recipe chart. |
| Smoker | A separately counted munition used in fast building assault contexts, strongly supporting obscuration/assault utility rather than fragmentation. | Stock and building assault [BH pp0431, 0451](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0451.txt); later careful inventory [DoD p1443](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1443.txt). | `scene-audited-bounded`; functional reading `supported`; `bh`/`dod`. | Smoke duration, toxicity, colour, radius and indoor safety are not fixed. |
| Sparker | Appears in Fiddler's GotM mine plan, but the same word also names mundane gas-lamp or fire-starting tools. Context must decide whether it is a payload, initiator or ordinary implement. | Mine plan [GotM p0360](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0360.txt); lamp-lighter counterexample [GotM p0594](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0594.txt). | `scene-audited-ambiguous`; `gotm`. | No general inventory explosive called `sparker` is justified by name alone. |
| Grenado | Physical carrier/form that can hold a named payload such as a sharper or cusser; not automatically an eighth effect family. | Sharper grenado [BH p0364](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0364.txt); cusser identified as grenado [TtH p0652](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0652.txt). | `scene-audited`; `bh`/`tth`. | Form varies; do not impose a modern metal hand-grenade silhouette. |

The strongest distinctions are therefore functional: `cusser=heavy blast/breach`, `sharper=fragmentation`, `cracker=placed masonry breach`, `burner/flamer=separate incendiary labels`, `smoker=assault obscuration`, while `grenado=form` and `sparker=context-dependent`. The books do not provide a standardized colour code, exact recipe or safe numeric radius.

---

HRA / ADAPTACE

- Inventory data must separate `payloadSubtype`, `deliveryForm`, `armingState`, `sceneGate` and `handlingRisk`.
- Burner and flamer may receive different gameplay emphasis, but UI must label the split as adaptation wherever the books do not define exact chemistry.
- A smoker affects sight/space; it is not a harmless stun cloud. A sharper retains friendly-fire fragments. A cracker requires placement/structure. A cusser remains rare and route-altering.
- Do not expose a generic sparker explosive outside the audited mine-plan context.

### Fifth-batch munition boundary

Closed: readable subtype/form distinctions and their strongest direct scenes.

Open: final casing sizes, colours and markings; exact burner/flamer chemistry; smoker toxicity/duration; fuse/trigger construction; full quarrel/cradle compatibility and chapter-level audit of every later use.
