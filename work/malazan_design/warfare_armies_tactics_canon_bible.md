# Warfare, Armies And Tactics Canon Bible - Canon First

Canon-facing bounded bible for battlefield doctrine, small-unit tactics, sappers, Moranth munitions, assassins, terrain and tactical translation into the RPG prototype. Doctrine remains a synthesis; the terrain-control scenes added below are directly source-anchored.

Purpose:

- keep combat mechanics rooted in the books rather than generic fantasy tactics
- separate what the books establish from game systems
- define what the first Darujhistan / Bridgeburner prototype can safely use
- prevent late-book tactics, ascendant-scale events and special cases from leaking into early missions

Rule:

- Above every separator is book/canon material or cautious synthesis.
- Below every separator is game adaptation.
- Tactical mechanics may simplify, but must not reverse the logic of the books.
- If a doctrine changes by army, era, commander or location, tag it.
- Moranth munitions, warrens, otataral and assassins must never become cosmetic damage types only.

Related files:

- `history_timeline_canon_bible.md`
- `organizations_military_units_canon_bible.md`
- `character_canon_bible_bridgeburners.md`
- `character_canon_bible_gardens_of_the_moon.md`
- `magic_warrens_users_canon_bible.md`
- `item_canon_bible.md`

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

## Tactical Translation Policy

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Malazan warfare is an unstable mix of mundane discipline, veteran small-unit craft, sappers, alchemy, sorcery, spies, gods, terrain and morale.
- Ordinary soldiers matter, but battles can be distorted by High Mages, Elder forces, Ascendants, gods, warrens and catastrophic convergence.
- Malazan soldiers often survive through practical dirty work: digging, marching, ambush, night movement, breaching, sabotage, deception and improvisation.
- Command decisions are political as often as purely tactical.
- Terrain is never neutral: cities, tunnels, swamps, deserts, forests, warrens, rooftops and ruined streets all change what is possible.

Do not contradict:

- Do not make all combat equalized arena fighting.
- Do not let named gods, Ascendants or Elder powers become ordinary units on the same scale as soldiers.
- Do not treat Malazan tactics as clean heroic warfare.
- Do not make all mages artillery, all assassins rogues, or all sappers bomb throwers.

Unknowns / audit notes:

- This file is a bounded doctrine pass. It records tactical principles; individual battles still require mission-by-mission audits and must not inherit a universal doctrine by assumption.

---

HRA / ADAPTACE

Use layered tactical systems:

- `movement`: hex movement, elevation cost, terrain cost, climb limits.
- `visibility`: line of sight, cone of sight, shadows, concealment, hearing/noise.
- `action`: melee, ranged, skill, spell, item, interact, wait/reaction.
- `risk`: friendly fire, delayed detonation, warren attention, trap misfire, stress.
- `eraGate`: what mechanics and units are legal in a mission's book-era.

Prototype rule:

- The first prototype should feel like a small Bridgeburner problem, not a total war simulator.
- Tactical depth comes from movement, vision, terrain, explosives, limited magic and enemy behavior.

## Malazan Sapper Doctrine

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Bridgeburners are assigned to undermine Pale's ancient walls; multiple tunnels collapse and the surviving squad carries the trauma of that work.
- `gotm`: in Darujhistan, Bridgeburners tear up streets and conceal Moranth munitions under cobbles in fire-hardened clay.
- `gotm`: the old Malazan saboteur tradition is described as tunnel work and gate breaking before Moranth alchemy adds explosive power.
- `dhg`: Fiddler uses munitions mounted to crossbow quarrels; the weapons are devastating and morally ugly even to companions.
- `dhg`: Coltaine's engineers/sappers hoard cussers and run out of them; heavy munitions are not casual resources.
- `moi`: Hedge and other sappers use cussers/sharpers in breaching and desperate close-quarter situations.
- `bh`: Cuttle, Strings/Fiddler and other marines treat munitions with expertise, nervous respect and fatalistic humor.

What the books establish:

- Sappers are engineers, tunnelers, saboteurs, breach-makers and demolition specialists.
- Moranth munitions make them terrifying, but do not replace their craft.
- Sappers operate close to danger. Placing charges often means exposure under walls, in tunnels or inside streets.
- Sapper competence is rare enough to matter. Later armies worry about losing trained sappers.
- Sappers understand blast risk better than ordinary soldiers, but they are not immune to mistakes or bad luck.
- Sapper culture includes gallows humor and dangerous informal codes.

Do not contradict:

- Do not make Fiddler or Hedge generic grenade classes.
- Do not give every soldier equal access to Moranth munitions.
- Do not make planted explosives safe for allies.
- Do not make all explosives immediate attacks; delayed, prepared, concealed and misdirecting uses are central.

Unknowns / audit notes:

- Exact distinctions among every munition subtype need a deeper pass across `dhg`, `moi`, `bh`, `rg`, `dod` and `tcg`.
- "Sapper's Knuckle" and related sapper sayings need phrase-level audit before UI flavor text.

---

HRA / ADAPTACE

Core sapper actions:

- `Plant Charge`: place hidden explosive on current or adjacent hex; detonates at end of round or via trigger.
- `Throw Munition`: ranged special attack with minimum safe range and scatter risk.
- `Rig Object`: attach explosive to door, wall, crate, corpse, wagon, barricade or street tile.
- `Breach`: damage terrain/object and create passage, rubble, smoke and noise.
- `Disarm / Read Charge`: detect and neutralize explosive hazards.
- `Sapper's Nerve`: reduced panic near planted explosives, but not immunity.

Fiddler prototype lock:

- normal attack: close or short-ranged mundane weapon use
- special: Moranth munition throw / crossbow delivery
- throw range: at least 7 hexes for current prototype
- minimum range: disable tiles within 3 hexes for heavy throw
- impact: target hex 100% damage, adjacent splash 50% damage
- current prototype damage seed: 50 on direct hit, 25 splash
- after planting a bomb, movement may be doubled for escape, as a game-facing sapper mechanic

## Moranth Munitions

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Moranth munitions can be hidden under cobbles and linked to Darujhistan sabotage.
- `gotm`: a key supernatural warning says opened warrens can draw the explosive force of mundane Moranth munitions.
- `dhg`: Fiddler uses cusser quarrels and other munition quarrels during desert travel; the blast effect is extreme.
- `dhg`: cussers can be hoarded by military units and spent as decisive terrain-changing weapons.
- `moi`: Bridgeburner sappers use cussers and sharpers in breaching and massed enemy situations.
- `bh`: grenados are stored carefully in padded crates; soldiers keep distance from them; cussers, crackers, smokers and other types appear in marine operations.

Confirmed or strongly supported munition families:

- `cusser`: heavy, highly destructive munition; used for major blast, breach, anti-monster or desperate effect.
- `sharper`: common battlefield anti-personnel munition; associated with thrown or close tactical use.
- `burner / flamer`: incendiary family; audit naming by book before final item records.
- `cracker`: used in breach / demolition contexts; exact distinction needs audit.
- `smoker`: smoke / concealment role is strongly implied in later marine action, but exact behavior needs audit.
- `grenado`: general grenade-like munition term; may overlap with subtype naming.
- `munition quarrel`: munition mounted to crossbow quarrel; used by Fiddler and other sappers.

Material / metaphysical rules:

- Munitions are mundane weapons, not spells.
- Warrens can interact with their explosive force in dangerous ways.
- Otataral and heat / explosive alchemy require careful audit; notes elsewhere suggest volatile interactions, especially with burners/flamers.

Do not contradict:

- Do not make munitions infinite ammunition.
- Do not make all munitions interchangeable.
- Do not make explosives ignore walls, elevation, cover, water or magical interference.
- Do not make warren use near munitions consequence-free.
- Do not make sappers casual about crates of munitions; the books repeatedly frame them as dangerous even in expert hands.

Unknowns / audit notes:

- Build a dedicated `moranth_munitions_canon_bible.md` later with every named subtype, book contexts and visual handling.
- Confirm exact visual descriptions; many scenes emphasize effect and storage more than appearance.

---

HRA / ADAPTACE

Initial item stat families:

```json
[
  {
    "id": "munition_cusser",
    "role": "heavy_blast_breach",
    "directDamage": "very_high",
    "splashDamage": "high",
    "radius": 2,
    "minThrowRange": 3,
    "noise": "extreme",
    "friendlyFire": true,
    "terrainDamage": true,
    "rarity": "rare"
  },
  {
    "id": "munition_sharper",
    "role": "anti_personnel",
    "directDamage": "high",
    "splashDamage": "medium",
    "radius": 1,
    "minThrowRange": 2,
    "friendlyFire": true,
    "rarity": "limited"
  },
  {
    "id": "munition_smoker",
    "role": "concealment",
    "damage": "none_or_low",
    "radius": 2,
    "creates": ["smoke", "line_of_sight_block"],
    "rarity": "limited",
    "sourceStatus": "needs-audit"
  },
  {
    "id": "munition_burner",
    "role": "fire_area_denial",
    "damage": "fire_over_time",
    "radius": 1,
    "creates": ["burning_tile"],
    "otataralWarning": "needs-audit"
  }
]
```

UI rules:

- Show blast radius before confirmation.
- Show minimum unsafe throw radius.
- Warn when allies are in blast.
- If a caster opens a warren near armed munitions, add `Warren Draw` risk marker.

## Siege, Breaching And Fortified Positions

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Pale is a siege environment with ancient walls, failed tunnels, cadre sorcery and Moon's Spawn overhead.
- `gotm`: Bridgeburner losses in tunnels frame breaching as lethal, not a puzzle minigame.
- `dhg`: cussers can alter terrain at scale; engineer stocks are strategically precious.
- `moi`: breach-making and sappers are crucial against Pannion positions and K'Chain-related threats.
- `bh`: commanders discuss using Moranth munitions to punch through walls, but also worry about sappers surviving at a wall base and enemy mages detecting the attempt.

What the books establish:

- Breaching is both engineering and timing.
- Fortifications are not just hit points; walls create exposure zones, choke points, murder spaces and morale pressure.
- Night attacks help but do not solve magical detection.
- Sappers may need infantry, smoke, diversion, mage cover or darkness to reach targets.

Do not contradict:

- Do not let a single bomb automatically solve all fortified objectives.
- Do not ignore defenders' line of sight, height, missiles, mages or patrols.
- Do not make breach missions always stealth; some are desperate assault.

---

HRA / ADAPTACE

Fortification mechanics:

- `wallHeight`: controls climb and line of sight.
- `wallIntegrity`: breached by explosives, siege tools or high-tier magic.
- `baseExposure`: danger zone at wall foot.
- `defenderSight`: raised cone of sight from towers, rooftops and parapets.
- `breachNoise`: alerts enemies and may advance reinforcement clocks.
- `rubble`: creates new movement cost and cover.

Prototype:

- Use small objects first: barrels, walls, chests, rocks, gates, ruined masonry.
- Full wall breaching should wait until sapper systems and enemy AI are stable.

## Warrens In Battle

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Pale demonstrates battle magic at terrifying scale, with cadre sorcery, Moon's Spawn, Kurald Galain and chaotic aftermath.
- `gotm`: Imperial Warren travel compresses vast distance but has texture, danger and metaphysical cost.
- `gotm`: open warrens can interact dangerously with Moranth munitions.
- `dhg`: mages avoid otataral and are vulnerable to deprivation from warrens; warrens are not simply safe portals.
- `moi`: Quick Ben's breadth is exceptional; many mages are narrower.
- `bh`: mages can detect, ambush and interfere with battlefield plans; Claw and mage activity often move through warrens or warren-like concealment.

What the books establish:

- Warrens are tactical routes, power sources, senses, threats and wounds in reality.
- Using a warren may reveal the caster or attract attention.
- Magic can support stealth, travel, healing, attack, concealment and countermeasures.
- Most mages have limited access; Quick Ben is an exception, not the baseline.
- Elder magic and ordinary warrens do not follow a simple stronger/weaker school ladder.

Do not contradict:

- Do not make every spell a projectile.
- Do not make warren access a universal level-up reward.
- Do not allow casting without strain, attention or battlefield consequences.
- Do not let Test Ben use all of Quick Ben's hidden breadth in the early prototype.

---

HRA / ADAPTACE

Use the existing four meters:

- `Strain`: caster fatigue / injury / loss of control.
- `Attention`: who notices the opening.
- `Fray`: local reality damage / instability.
- `Convergence`: mission-level attraction of powers.

Prototype warren rules:

- Test Ben begins with `Imperial Warren` as a limited utility / force projection test kit, not full Quick Ben.
- Spells should interact with terrain, visibility and positioning.
- Casting near planted Moranth charges can add `Warren Draw` risk.
- Countermagic and otataral fields should matter more than resistance percentages.

Initial Test Ben spell hooks:

- `Imperial Step`: short reposition within line of sight; raises Attention.
- `Dust Gate`: create temporary obscuring grit / distortion; blocks or weakens sight cones.
- `Pressure Lash`: ranged single-target force strike; pushes or staggers.
- `Warren Snare`: mark a tile so an enemy entering it loses movement or becomes exposed.
- `Sapper's Thread`: carefully prime or delay a munition from short range; high risk near unstable magic.

## Otataral And Anti-Magic

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Lorn carries an otataral sword and is treated as anathema to sorcery; Raest and others respond to the otataral/T'lan Imass combination.
- `dhg`: Otataral mines, ore dust and the deprivation from warrens are associated with madness and danger for mages.
- `dhg`: Red Blades use otataral links in armour; otataral has military use beyond one famous sword.
- `hoc` / `bh`: Kalam's otataral long-knife and Tavore's otataral sword create tactical anti-magic effects, including preventing warren opening or forcing Claw ambushes into brutal physical combat.
- Late series: otataral's metaphysical origin and the Otataral Dragon expand the concept far beyond a simple anti-magic item.

What the books establish:

- Otataral suppresses, deadens, resists or disrupts magic, but not always in a simple universal way.
- It can be used in weapons, dust, links/armour and other forms.
- Its presence changes the entire tactical plan for mages and assassins.
- It does not automatically solve Elder or divine-level threats in all contexts.

Do not contradict:

- Do not make otataral just "+resist magic".
- Do not make otataral harmless equipment for every party member.
- Do not ignore its psychological and physical danger around mages.
- Do not use late-series Korabas implications in early prototype UI.

---

HRA / ADAPTACE

Mechanics:

- `AntiMagicField`: short range suppression around otataral weapon/dust.
- `WarrenLock`: caster cannot open or sustain a warren while holding strong otataral.
- `MageStress`: mages near strong otataral gain strain or lose spell options.
- `DispelByContact`: some magical effects end or weaken when touched by otataral.
- `NotUniversal`: Elder / divine / ascendant cases require scenario-specific logic.

Prototype:

- Kalam may eventually have an otataral long-knife as a high-value anti-mage tool, but only in the correct book-era/loadout.
- Early Darujhistan prototype should not casually hand out otataral unless mission-canon demands it.

## Assassination Tradecraft

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Claw agents are tied to Laseen, covert contact, poisoned daggers, garrotes, Warren movement and internal imperial operations.
- `gotm`: Darujhistan's local assassin war involves Guild assassins, Claw intrusion, rooftop movement and political assassination.
- `gotm`: Kalam works with Bridgeburners and differs from both Claw and Darujhistan Guild practice.
- `dhg`: Talons are described as an older external covert arm created by Dancer, while Surly/Laseen's Claw becomes an internal secret police / spy-assassin structure; Talons are hunted and hidden.
- `bh`: Claw cell structure, infiltration and massed assassination in Malaz City show their organization and vulnerability to corruption.

Tradecraft families:

- `Claw`: Imperial covert service, spies and assassins; secret cells, poisoned weapons, Warren movement, orders from Clawmaster / throne politics.
- `Talon`: old Dancer-linked covert military arm; hidden, hunted, not a public force in early prototype.
- `Darujhistan Guild`: city-based assassination economy and political underworld; rooftop movement, contracts, internal hierarchy.
- `Kalam / Bridgeburner assassin`: physically overwhelming, long-knives, battlefield pragmatism, loyalty conflicts, not merely silent stabbing.
- `Rallick Nom`: Guild assassin, patient, urban, poison/contact networks, deeply tied to Darujhistan politics.
- `Cotillion / Rope`: divine Patron of Assassins; scenario-tier, not ordinary skill tree.

Do not contradict:

- Do not merge Claw, Talon, Kalam and Guild assassins into one rogue class.
- Do not make every assassin invisible.
- Do not make poison standard for all assassins.
- Do not reveal Talon status freely in early missions.
- Do not use Cotillion as a normal recruitable assassin.

---

HRA / ADAPTACE

Enemy AI profiles:

```json
[
  {
    "aiProfile": "claw_cell",
    "behavior": ["ambush", "focus_target", "poison_blade", "warren_entry", "withdraw_if_exposed"],
    "weakness": ["otataral", "broken_sightline", "forced_melee_against_tank"],
    "eraUse": ["gotm", "bh"]
  },
  {
    "aiProfile": "guild_assassin",
    "behavior": ["rooftop_approach", "contract_target", "opportunistic_strike", "avoid_army_attention"],
    "weakness": ["local_contacts", "exposure", "countermark"],
    "eraUse": ["gotm-darujhistan"]
  },
  {
    "aiProfile": "street_thug",
    "behavior": ["surround", "intimidate", "flee_when_broken"],
    "weakness": ["morale", "discipline", "shock"]
  }
]
```

Player skill implications:

- Kalam should be a close-range duelist / ambusher / anti-assassin breaker.
- Fiddler should read traps, use munitions and improvise under pressure.
- Quick/Test Ben should expose and disrupt enemy positioning, not only deal damage.
- Whiskeyjack should stabilize the squad and convert chaos into coordinated action.

## Terrain And Battle Spaces

KNIHY / KANON

Confidence: `supported`

### Pale

Primary book context:

- `gotm`: siege of Pale, collapsed Bridgeburner tunnels, Moon's Spawn overhead, cadre sorcery and catastrophic magical engagement.

Tactical identity:

- tunnels, ancient walls, glacial / rocky difficulty, sorcerous devastation, flying fortress scale, political betrayal suspicion.

Do not contradict:

- Do not make Pale a clean introductory dungeon.
- Do not trivialize tunnel collapse or the scale of sorcery.

### Blackdog / Mott

Primary book context:

- `gotm`: the Fifth Army is bogged down in Blackdog against Brood and the Crimson Guard.
- Later references deepen Blackdog/Mott as hard country: forest, swamp, ambush, irregulars and attrition.

Tactical identity:

- forest/swamp attrition, supply pressure, ambush, poor visibility, disease/insects/wet ground, veterans shaped by miserable campaigns.

Do not contradict:

- Do not treat Blackdog as open field cavalry country.

### Darujhistan

Primary book context:

- `gotm`: rooftops, alleys, tiers, cobbled streets, gas-lit underworld, noble estates, assassin war and hidden Bridgeburner sabotage.
- `gotm`: Bridgeburners hide Moranth munitions beneath cobbles.

Tactical identity:

- vertical urban movement, rooftop approaches, alleys, shadow, crowds, politics, hidden charges, Guild/Claw presence, fragile civilian stakes.

Do not contradict:

- Do not turn Darujhistan into a generic medieval grid city.
- Do not ignore its verticality and underworld.

### Seven Cities / Chain Of Dogs

Primary book context:

- `dhg`: desert march, refugee column, Wickan tactics, rebellion, munitions scarcity, cavalry, ambush, starvation and impossible logistics.

Tactical identity:

- heat, dust, exhaustion, morale, refugees, supply, horse-warrior doctrine, rebel mass, brutal political pressure.

Do not contradict:

- Do not use Chain of Dogs as light skirmish content.

### Coral / Black Coral

Primary book context:

- `moi`: late campaign with Pannion Domin, K'Chain-related horror, Bridgeburner fate and Anomander Rake consequences.
- `tth`: later Black Coral state changes city identity.

Tactical identity:

- late-era lock; heavy spoilers; not legal for first prototype beyond distant references.

Do not contradict:

- Do not put post-Coral states into `gotm-darujhistan`.

---

HRA / ADAPTACE

Battlefield tags:

```json
{
  "terrainTags": [
    "urban_rooftop",
    "urban_alley",
    "cobbled_street",
    "hidden_charge",
    "tunnel",
    "swamp",
    "desert_heat",
    "high_wall",
    "shadow",
    "gaslight",
    "rubble"
  ]
}
```

First prototype terrain:

- hex grid with desert or packed-earth tiles
- elevation levels with climb costs: +1 easy, +2 costly, +3 blocked unless special ability
- shadows as hide-capable tiles
- high obstacles blocking line of sight
- destructible objects
- openable/searchable objects
- visible enemy cone of sight
- almost invisible grid; highlight only valid path/range/hover

## Enemy Intelligence Principles

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Competent enemies do not simply rush one by one.
- Claw and assassins seek priority targets, use stealth, timing and ambush.
- Soldiers respond to morale, command, terrain, terror and explosives.
- Mages and warlocks consider detection, countermeasures and range.
- Beasts, Soletaken, D'ivers and demons follow different instincts and metaphysical constraints.

Do not contradict:

- Do not make all enemies use the same AI.
- Do not make Claw behave like bandits.
- Do not make ordinary thugs fight to death when outclassed.
- Do not let mages stand still as artillery if threatened by otataral or assassins.

---

HRA / ADAPTACE

AI layers:

- `Goal`: kill target, delay, flee, defend point, protect caster, trigger alarm, retrieve item.
- `Awareness`: unaware, suspicious, alerted, engaged, panicked.
- `ThreatRead`: nearest enemy, wounded ally, mage, sapper with bomb, exposed leader.
- `TerrainUse`: seek cover, high ground, shadow, flank, avoid blast radius.
- `Morale`: breaks when leader dies, explosion hits, outnumbered, or cut off.
- `Coordination`: weak enemies act alone; trained cells coordinate focus fire or ambush.

Prototype AI:

- `street_enemy`: approaches if advantage, flees if badly wounded or allies dead.
- `guild_assassin`: uses shadows/rooftop-equivalent flank, targets isolated unit.
- `claw_test_enemy`: waits in cone/sight ambush, uses poison or short reposition if implemented.
- `mage_test_enemy`: maintains range, avoids Kalam/otataral zones, counters Ben if possible.

Victory / defeat:

- victory when all hostile combatants are dead, routed or objective complete.
- defeat when all active party members are dead/incapacitated or mission-critical unit lost.
- some missions should allow escape as success, because Malazan scenes often value survival over clean victory.

## Prototype Legal Scope

KNIHY / KANON

Confidence: `supported`

Canonical campaign window:

- after Pale
- during early Darujhistan infiltration
- before Coral and before later Bridgeburner myth states become active

Allowed in first prototype:

- Whiskeyjack, Kalam, Fiddler, Test Ben / Quick Ben prototype framing
- Darujhistan-style urban stealth and sabotage
- simple Bridgeburner small-unit action
- local enemies, Guild-like enemies, Claw-like enemies if mission setup supports it
- limited Imperial Warren test magic
- Moranth munitions as scarce, dangerous tools

Not allowed without era-gated scenario:

- ascended Bridgeburner mechanics
- post-Coral status
- Bonehunter-era full squad assumptions
- Anomander Rake or Raest as ordinary stattable enemies
- unrestricted Quick Ben multi-warren kit
- broad late-series otataral / Korabas mechanics

---

HRA / ADAPTACE

Current prototype checklist:

- selectable party members
- movement points consumed per hex, not one move per turn
- path preview based on remaining movement
- attack range preview
- magic range preview
- special range preview, including Fiddler minimum range
- object hover name and silhouette outline
- destructible, openable, pickup and blocking object tags
- visible enemy cones of sight
- elevation climb costs
- hidden/shadow tiles
- enemy turns with animated movement
- victory and defeat states
- UI skill icons, not text buttons
- character bust list on the left with status bars
- click selected bust to open inventory / skills / attributes

## Skill Combination Direction

KNIHY / KANON

Confidence: `inferred`

Canon basis:

- Bridgeburner competence comes from combined personalities and roles rather than isolated class kits.
- Sapper work, assassination, command discipline and magic often interlock.
- Quick Ben and Kalam often become dangerous because each understands the other's timing.
- Whiskeyjack's leadership is not raw damage; it lets others survive and act coherently.
- Fiddler's sapper experience turns terrain into a weapon.

Do not contradict:

- Do not invent flashy combo names that sound unlike Malazan unless they are clearly game-facing.
- Do not give every combo supernatural effects.
- Do not make magic mandatory for all tactical combinations.

---

HRA / ADAPTACE

Cross-party combo families:

- `Command Window`: Whiskeyjack spends command to let an ally move after acting.
- `Sapper Lane`: Fiddler marks a blast lane; Kalam can push/pull an enemy into it.
- `Dust And Knife`: Test Ben obscures sight; Kalam gains approach/ambush bonus.
- `Shaved Knuckle In The Hole`: hidden reserve action; a selected ally reveals a prepared fallback when a plan fails. Use carefully; phrase needs direct-context audit before final UI.
- `Bridgeburner Exit`: after a planted charge, squad gains emergency movement toward cover.
- `Warren Draw Trap`: Ben deliberately opens a small warren near a planted charge to create a risky amplified blast; should carry high Fray/Attention cost and possible misfire.
- `Old Sergeant's Timing`: Whiskeyjack delays enemy reaction, letting Fiddler plant or Kalam close.
- `No Clean War`: if target is wounded, exposed and in blast threat, squad gains morale penalty but tactical bonus; reflects the grim cost of Malazan methods.

## Next Audit Tasks

## Battlefield Space As Tactics: Scene-Audited Control Nodes

KNIHY / KANON

Status: `scene-audited-bounded`, 2026-10-09.

| Space | Tactical fact | Anchor / observer | Confidence | Spoiler gate | Unknown |
|---|---|---|---|---|---|
| Hissar Imperial Harbour | Quayside, gangplanks, entrance tower and parapet compress Coltaine's arrival into a landing and observation node. | [DHG p0026](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0026.txt); Duiker and Mallick Rel | `scene-audited` | `dhg` | Full harbour works and jurisdiction boundaries. |
| Hissar-to-Aren march | A proposed four-hundred-league movement exposes the trade between concentrating at walled Aren and abandoning eastern occupation presence. | [DHG p0055](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0055.txt); Bult arguing strategy | `scene-audited`, `speaker-attributed` | `dhg` | Water points, exact road and timings. |
| Capustan / Catlin | Control of the widest ford matters; a western alternative requires bridging, while improved walls support district-by-district defence. | [MoI pp0096-0098](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0096.txt); Brood/Dujek council | `scene-audited` | `moi` | Ford dimensions, gate and district plan. |
| Y'Ghatan | Palace route and barracks are immediate control nodes, while memory of an earlier city-burning shapes expectations before the new siege. | [BH pp0261-0262](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0261.txt), [p0290](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0290.txt); Leoman/Blistig/Keneb contexts | `scene-audited` | `bh` | Rebuilt street plan and exact relation of walls, barracks and palace. |
| Letheras west gate to Eternal Domicile | Formal surrender occurs inside the west gate, but palace corridors and throne approaches remain a distinct final objective for advance elements. | [RG pp1691-1695](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1691.txt); Tavore, Brys, marines and palace defenders | `scene-audited` | `rg` | Complete palace plan and every resisting force. |

These cases establish that Malazan battlefields are political spaces as well as geometry. A harbour landing tests recognition of command; a march abandons one population to protect another; law can constrain defenders to walls; remembered destruction changes morale; and a city's formal surrender does not guarantee every internal objective is secure.

---

HRA / ADAPTACE

- Mission maps must name `controlNode`, `accessRoute`, `observer`, `civilianCost`, `supplyDependency` and `unknownMapArea`.
- Do not infer exact ranges, unit counts or wall statistics from descriptive geography.
- A captured gate changes access and authority but does not automatically clear streets, palace or population response.

### Closure boundary

Closed: the five terrain-control records above and their production implications.

Open: mission-level audits of Pale, the Chain of Dogs engagements, Capustan's siege, Coral, Y'Ghatan's interior, Letheras and the final campaigns; complete Moranth munition distinctions; formal orders of battle; and faction-specific doctrine change through time.

### Legacy queue retained for traceability

KNIHY / KANON

Confidence: `needs-audit`

Priority audits:

- Moranth munition subtype table: cusser, sharper, cracker, burner, flamer, smoker, grenado, quarrel-mounted variants.
- Sapper sayings and UI flavor terms: "Sapper's Knuckle", "Who's holding the sharper?", "shaved knuckle in the hole" and similar phrases.
- Kalam loadouts by book: normal long-knives vs otataral long-knife timing.
- Claw / Talon deep doctrine: cell structure, hierarchy, training, magic access.
- Darujhistan tactical geography: rooftops, city tiers, gas caverns, Guild routes, noble estates.
- Pale tunnel timeline: exact losses, who knew what, who suspected betrayal.
- Blackdog / Mott terrain and irregular warfare.
- Wickan cavalry / Chain of Dogs battle doctrine.

---

HRA / ADAPTACE

Suggested next documents:

- `visual_do_not_break_bible.md`
- `moranth_munitions_canon_bible.md`
- `enemy_ai_behavior_bible.md`
- `level_design_darujhistan_bible.md`
- `skill_combo_system_bible.md`

## Doctrine And Battlefield Practice: Fourth Closed Batch

KNIHY / KANON

Status: `scene-audited-bounded`, 2026-10-09. These are observed operating patterns, not timeless faction perks.

### Wickan mobility inside the Chain of Dogs

- **Observation:** an early Tithansi contact is a Wickan ambush conducted while the refugee/army column continues moving. Horsewarrior mobility and misdirection buy route time rather than producing a pause for occupation or trophy-taking. [DHG pp0274-0275](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0274.txt)
- **Operational extension:** later raiding pressure is answered by a targeted night operation against a warleader; sapper munitions support the attack and extraction depends on a breach rather than a perfectly silent withdrawal. [DHG pp0445, 0451, 0455, 0461](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0445.txt)
- **Crossing constraint:** at Sekala, doctrine is inseparable from refugee control, Semk sorcery and the commitment of scarce Moranth munitions; after contact, the force must reform the column and resume movement. [DHG pp0370, 0375, 0388, 0391](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0370.txt)
- **Witness / dispute:** Duiker and other column witnesses see effects from within a survival march. These scenes support adaptive combined action, not a universal claim that every Wickan unit uses identical feints or that cavalry alone wins the battles.
- **Book-state / confidence / gate:** `dhg_chain_in_motion`; `scene-audited-bounded`; each tactic unlocks at its DHG engagement.
- **Unknowns:** exact clan allocation, remount system, signalling, formation depths, casualty counts and how doctrine changes as horses and warlocks are lost.

---

HRA / ADAPTACE

Chain missions must retain a moving column, refugees, livestock, fatigue and an extraction objective. Wickan mobility can create flank/feint windows, but holding ground is usually subordinate to preserving route momentum.

### Claw Hands and Talon inheritance are different doctrines

- **Claw observation:** Topper appears as senior Claw escort and describes lethal service around Unta; his rings, clothes, Tiste ancestry and Imperial Warren access are individual traits, not uniform issue. [GotM p0037](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0037.txt)
- **Institutional testimony:** Heboric distinguishes Dancer's campaign-facing Talons from Surly's internally directed Claw and describes the later hunt against Talon survivors. This is knowledgeable testimony, not a recovered charter. [DHG pp0414-0415](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0414.txt)
- **Talon survival:** Baudin's concealed sign and fine tools demonstrate hidden continuity at the individual level; they do not disclose a public surviving hierarchy. [DHG p0292](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0292.txt)
- **Claw Hand practice:** Laseen deploys Hands for an ambush while warning that Tavore's Otataral sword defeats reliance on sorcery. Pearl also selects non-mage operatives and a poison crossbow for a particular operation. [BH p1410](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1410.txt), [p1427](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1427.txt)
- **Contested Talon revival:** Kalam identifies a five-person formation, while Korbolo Dom claims the Master title; Kalam and Cotillion's suspicion prevents promotion of those assassins to an uncontested continuation of Dancer's Talons. [HoC p0902](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0902.txt), [p0906](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0906.txt)
- **Book-state / confidence / gate:** `gotm_claw=imperial_covert_service`; `dhg_talon=historical_and_hidden_survivors`; `hoc=contested_claim`; `bh_claw=Hand_ambush_under_anti-magic_constraint`. Scene facts are `high`; Heboric's history and Korbolo's legitimacy are `speaker-attributed/disputed`.
- **Unknowns:** recruitment, full ranks, training, safehouses, standardized kit, authentic post-Dancer succession, Tavore's precise authority and the representativeness of Pearl's selected cells.

---

HRA / ADAPTACE

Do not merge Claw, Talon, Kalam, Baudin and Guild assassins into one stealth class. A Claw Hand uses compartmentalized ambush and may include mage/non-mage role separation; a Talon reveal is historical and political evidence whose legitimacy must be tracked per claimant.

### Fourth-batch warfare boundary

Closed: three DHG examples of Chain/Wickan movement doctrine and the observed Claw/Talon distinction from GotM through BH.

Open: complete Wickan clan order of battle and remount/signalling system; phase-level casualty and unit-position audits for every Chain engagement; Claw recruitment/ranks and training; authentic Talon succession; Pale tunnel doctrine, Blackdog/Mott irregular warfare and other faction doctrine changes.

## Pale And Blackdog/Mott Doctrine: Fifth Closed Batch

KNIHY / KANON

Status: `scene-audited-bounded`, 2026-10-09. This pass separates what participants saw, what they were told and what later veterans remembered. It does not resolve every political accusation surrounding the campaigns.

### Pale tunnels — siege labour, impossible ground and casualty perspective

- **Assigned doctrine:** for roughly three years the Bridgeburners are kept underground trying to undermine Pale's massive ancient walls. Tattersail describes the valley as glacial rubble filling an extremely deep crevice and judges the capital's order cruel or ignorant. This is her informed assessment of terrain and command, not a recovered engineering survey. [GotM pp0056-0057](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0056.txt)
- **Catastrophe as reported:** Sorry tells Tattersail that the Bridgeburners numbered fourteen hundred that morning, that only roughly thirty to thirty-five remain, four of five tunnels collapsed completely and the fifth group dug itself out. Her account is immediate and specific, but remains a participant's report rather than an omniscient casualty ledger. [GotM p0057](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0057.txt)
- **Squad-level survival:** Kalam later says Fiddler's unexplained bad feeling saved their lives in the tunnel. This supports one warning-and-escape beat, not a reliable supernatural mine detector or proof that every survivor escaped the same way. [GotM p0133](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0133.txt)
- **Loss within loss:** Whiskeyjack says his own squad fell from fifteen to seven that morning, while Tattersail sees his response as a commander buckling under accumulated service. Squad count, reported formation count and the broader losses of Onearm's Host must remain different ledgers. [GotM p0056](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0056.txt)
- **Dispute and limit:** the pages establish terrain failure, burial and blocked rescue, but do not by themselves prove who knowingly caused the collapses, supply an exact tunnel map or reconcile every later rumour. Suspicion of Tayschrenn is character knowledge at this gate.
- **Book-state / confidence / gate:** `gotm_pale_aftermath`; tunnel assignment and observed survivor state `scene-audited`; total count `scene-audited-participant-report`; political causation `unresolved`; safe after the early Pale aftermath.
- **Unknowns:** tunnel geometry, support method, charge plan, exact dead/missing roster, rescue duration, command knowledge before collapse and later reinterpretations.

---

HRA / ADAPTACE

A Pale tunnel scenario is engineering under unstable geology, exhaustion and incomplete command information. Objectives are support, warning, extraction and casualty accounting; it cannot be a clean dungeon or an optimal blast-puzzle. Fiddler's warning is a unique story trigger, not a repeatable perfect-risk preview.

### Blackdog and Mott — terrain ownership through irregular endurance

- **Campaign scale:** Tattersail's account says the battered Malazan Fifth spent four years bogged down in Blackdog Forest against Brood and the Crimson Guard; siege and field fronts therefore grow out of long attrition rather than a single lost battle. [GotM p0060](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0060.txt)
- **Terrain and logistics:** Blackdog is seen under a stationary smoke pall; entrenched front lines sit at the forest edge and both supplies and wagons of dead/wounded move continuously. A storm from the Laederon Heights grounds Moranth quorls while Gold Moranth bog down in the forest. [GotM pp0330-0335](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0330.txt)
- **Mott origin testimony:** Whiskeyjack recounts that woodcutters and farmers outside Mott refused surrender, repeatedly circled Bridgeburners for a year and a half, bloodied them and Gold Moranth when choosing to stand, and were later drawn into Brood's army. This is veteran testimony coloured by respect and insult, not a neutral founding charter. [MoI p0970](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0970.txt)
- **Persistent intelligence practice:** Marshal Straw says Mott Irregulars keep people among Malazans even after alliance because knowing what the other side knows remains useful. His own group can also lose or ignore formal orders, underscoring loose authority rather than proving absence of organization. [MoI pp0963-0965](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0963.txt)
- **Reputation dispute:** Whiskeyjack calls the Irregulars the best of Brood's dubious replacement forces while still belittling the comparison. His judgement establishes grudging professional respect, not an objective global ranking. [MoI p0173](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0173.txt)
- **Book-state / confidence / gate:** `gotm=Blackdog_attrition/front`; `moi=Mott_allied_irregulars`; terrain/logistics `scene-audited`; origin and quality `veteran-attributed`; safe by cited scenes.
- **Unknowns:** exact command structure, patrol sizes, local settlement network, trap types, communications, supply ownership, casualty ledger and how Blackdog forest and swamp subregions differ tactically.

---

HRA / ADAPTACE

Blackdog/Mott missions reward local route knowledge, concealment, misleading contact, dispersed observation and withdrawal. Weather can ground airlift, wounded transport can choke routes and an alliance never removes counter-intelligence. Do not render Mott Irregulars as comic peasants with an automatic swamp bonus.

### Fifth-batch warfare boundary

Closed: Pale's witnessed tunnel assignment/collapse/survivor perspectives and Blackdog/Mott's bounded attrition, logistics, irregular origin and intelligence practices.

Open: Pale's exact tunnel map, engineering sequence, complete casualty reconciliation and political causation; Blackdog/Mott order of battle, local map, command hierarchy, trap catalogue and mission-by-mission campaign chronology.
