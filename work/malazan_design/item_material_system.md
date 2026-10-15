# Item, Equipment, Substance, And Material System

Working design catalog for turning Malazan items, substances, equipment, artifacts, and materials into game mechanics.

Source basis:

- Full ten-book extracted corpus in `work/malazan_corpus`.
- Term hits checked through `tools/search_malazan_corpus.py`.

This is a gameplay taxonomy. Exact item values must be audited per character and scene before final implementation.

## Core Rule

Items are not just stat sticks.

Most meaningful Malazan equipment should do one or more of these:

- change mental state
- alter Warren interaction
- carry faction identity
- create tactical risk
- impose a price
- bind a character to a story/Mantle
- change what the AI believes is possible

## Item Data Model

Every item should support:

- `name`
- `category`
- `source_status`: source-confirmed, inferred, placeholder
- `rarity`: common, military, rare, unique, legendary, divine
- `origin`: Malazan, Moranth, Teblor, Jaghut, Tiste Andii, Letherii, etc.
- `material`
- `slot`
- `weight`
- `charges`
- `tags`
- `active_effects`
- `passive_effects`
- `side_effects`
- `combo_hooks`
- `ai_reaction`
- `canon_notes`

## Mechanical Tags

- `mind_altering`
- `berserk`
- `addictive`
- `anti_magic`
- `warren_suppressing`
- `warren_resonant`
- `explosive`
- `smoke`
- `burning`
- `armor_piercing`
- `terrain_breaking`
- `healing`
- `ritual`
- `deck_related`
- `mantle_related`
- `ascendant`
- `unique`
- `cursed`
- `soul_binding`
- `stealth`
- `faction_locked`
- `sapper_tool`
- `divination`
- `omen`
- `tracker`
- `focus`
- `ward`
- `summoning`
- `memory_anchor`
- `trade_good`
- `social_signal`

## Item Categories

### Weapons

- swords, knives, spears, bloodwood blades, otataral weapons, named swords, crossbows.

### Armor And Clothing

- leather, mail, Teblor hide/leather, Malazan marine kit, Wickan kit, Tiste armor, Letherii armor.

### Ammunition And Munitions

- Moranth sharpers, cussers, crackers, burners, smokers, redbolts, quarrels, sapper charges.

### Substances

- durhang, blood-oil, rustleaf, itralbe, wine-soaked drugs, poisons, healing salves.

### Materials

- otataral, bloodwood, blackwood, iron, bronze, bone, jade, basalt, Jaghut ice, Tellann ash.

### Ritual / Magical Objects

- Finnest, Deck of Dragons, coins touched by Oponn, Warren gates, soul containers, wards.

### Small Personal Objects

- decks, tiles, pebbles, discs, buttons, knucklebones, trinkets, charms, trophies, rings, clasps, buckles, pouches.

### Tools And Field Gear

- whetstones, oilcloth, backpacks, satchels, rope, climbing gear, lanterns, maps, seals, scrolls, lockpicks, surgeon tools.

### Unique / Legendary Artifacts

- Dragnipur, Rhulad's sword, Otataral sword, Finnest acorn, major Mantle objects.

## Substances

### Durhang

Category:

- drug / inhaled substance

Observed flavor:

- smoke/fumes, hookah use, stupor, drugged insensate states, seduction of delusion or intoxication.

Gameplay properties:

- `mind_altering`
- `addictive`
- `sedative`
- `perception_distorting`

Possible effects:

- reduces `Steel` checks against fear for a short time, because the unit is dulled
- reduces perception and reaction
- increases vulnerability to manipulation/Mockra-like effects
- can hide trauma temporarily
- can make social infiltration easier in dens/camps where use is normal

Status:

- `Durhang Haze`: -sight, -reaction, +pain dulling
- `Durhang Dependence`: camp/rest penalty if abused

Game use:

- NPC behavior
- interrogation/social scenes
- Leoman/Pearl-style characterization
- drugged prisoners or cult influence

### Blood-Oil

Category:

- Teblor substance / weapon treatment / body stimulant

Observed flavor:

- rubbed into bloodwood weapons
- connected to Teblor warriors and horses
- associated with sexual/aggressive drive and warrior frenzy
- bloodwood appears to remember/repair shape when treated

Gameplay properties:

- `berserk`
- `weapon_treatment`
- `mind_altering`
- `material_resonant`

Possible effects:

- weapon maintenance: repairs bloodwood durability
- combat stimulant: temporary +Blade, +Grit
- drawback: -Control, -Command response, harder to disengage
- mount stimulant: temporary speed, fearlessness, risk of loss of control
- social drawback: taboo/fear among non-Teblor

Status:

- `Blood-Oil Heat`: +melee damage, +pain resistance, cannot use careful stance
- `Blood-Oil Frenzy`: must attack nearest hostile or pass Steel check

Combo hooks:

- Karsa / Teblor mechanics
- bloodwood weapons
- berserk mode, but not generic; it should feel culturally and materially specific

### Rustleaf

Category:

- drug / smoke / local intoxicant

Gameplay properties:

- `mind_altering`
- `social`

Possible effects:

- minor perception penalty
- lowers Attention in appropriate social spaces
- can be contraband/trade item

### Itralbe

Category:

- drug / smoke / intoxicant

Gameplay properties:

- `mind_altering`
- `social`

Possible effects:

- similar to rustleaf until stronger source audit
- use as ambient tavern/camp substance

### Poisons

Category:

- toxin

Gameplay properties:

- `damage_over_time`
- `clawcraft`
- `healing_counterplay`

Possible effects:

- HP bleed per round
- lower Grit/Steel
- Denul `Draw Poison` counters
- assassin/Nom/Vorcan/Claw skill trees

## Moranth Munitions

Moranth munitions should be tactical objects with strict handling rules. They are terrifying because their use changes map geometry and morale, not just HP.

### Sharper

Category:

- thrown explosive / quarrel-mounted explosive / sapper munition

Gameplay properties:

- `explosive`
- `sapper_tool`
- `ranged`

Effects:

- target hex full damage
- adjacent hexes partial damage
- applies `Shaken`
- can be attached to crossbow/quarrel where source supports usage

Risks:

- unsafe at close range
- mishandling can detonate

### Cusser

Category:

- heavy explosive / wall-breaker / catastrophic munition

Gameplay properties:

- `explosive`
- `terrain_breaking`
- `rare`
- `high_risk`

Effects:

- destroys walls/cover/doors
- high radius
- applies `Shaken`, `Deafened`, possibly `Knocked Down`
- raises Attention heavily

Risks:

- friendly fire
- mission objective damage
- map collapse
- sapper death if mishandled

Design note:

- Do not let cussers become routine grenades. They are event weapons.

### Cracker

Category:

- breaching charge / controlled explosive

Effects:

- breaks object, door, barricade, wall section
- smaller combat damage than cusser
- good for level interaction

Combo hooks:

- D'riss stone structures
- Imperial Seal/Grey Door interactions
- sapper objective play

### Burner

Category:

- fire munition

Effects:

- burning tile
- area denial
- clears soft cover/Veil-like smoke
- panics low-Steel enemies

Combo hooks:

- Telas `Ignite Fuse`
- Ruse counters

### Smoker

Category:

- smoke munition

Effects:

- creates `Veiled` area
- breaks line of sight
- lowers ranged accuracy
- can enable Kalam/Fiddler stealth routes

Combo hooks:

- Kalam `Claw Memory`
- Ben `Imperial Road`
- Whiskeyjack withdrawal commands

### Redbolt

Category:

- rare munition/projectile, exact final effect requires audit

Placeholder effects:

- anti-armor or high penetration projectile
- reserve until stronger source extraction

## Materials

### Otataral

Category:

- anti-magic ore/material

Observed flavor:

- "ore that kills magic"
- otataral sword suppresses or repels sorcery
- dangerous to mages and Warren effects

Gameplay properties:

- `anti_magic`
- `warren_suppressing`
- `rare`

Effects:

- suppresses spells in aura
- cancels Veiled/Fractured/Sealed states in radius
- prevents magical ambushes or Claw sorcery
- gives wielder magic resistance

Costs:

- blocks friendly magic
- repels/harms mage allies
- may disable healing
- can make magical objectives harder

Item examples:

- `Otataral Sword`
- `Otataral Knife`
- `Otataral Dust` or raw ore as later mechanic

### Bloodwood

Category:

- Teblor weapon material

Observed flavor:

- used in Teblor swords
- treated with blood-oil
- remembers/repairs shape or resists denting/scarring when treated

Gameplay properties:

- `living_material`
- `blood_oil_resonant`
- `heavy_weapon`

Effects:

- high durability if maintained with blood-oil
- lower metal detection / unusual interaction with magic
- can repair between encounters if oiled
- better in hands of Teblor/Karsa-like characters

Costs:

- requires maintenance
- culturally specific
- heavy/awkward for normal humans

### Blackwood

Category:

- dark/resonant wood material

Gameplay placeholder:

- stealth/Shadow/Darkness resonance
- Tiste/ancient forest material hooks

Needs source audit before exact rules.

### Jade

Category:

- magical/alien/ritual material

Gameplay placeholder:

- soul/voice/resonance
- anti-divine or divine-linked late game material

Needs careful late-series audit.

### Jaghut Ice / Omtose Ice

Category:

- Elder material/state

Effects:

- stasis
- time-like preservation
- blocks fire and movement
- resists normal breaking

### Tellann Ash

Category:

- Elder residue/material state

Effects:

- reveals ancient death/tracks
- suppresses moisture/Ruse
- increases T'lan Imass interaction

## Ritual And Magical Objects

### Finnest

Category:

- stored power / self-contained repository

Observed flavor:

- stores Jaghut Tyrant power
- can be disguised as something small, like an acorn
- otataral can deaden its aura, but not perfectly

Gameplay properties:

- `unique`
- `ritual`
- `warren_resonant`
- `dangerous_carry`

Effects:

- carries immense stored power
- creates Attention/Convergence over time
- can be hidden, planted, stolen, delivered
- suppressible by otataral but not safe

Mission design:

- escort/carry objective
- hidden artifact detection
- faction pursuit
- dangerous inventory item that changes encounter rules

### Deck of Dragons

Category:

- divination / Mantle interface

Gameplay properties:

- `deck_related`
- `mantle_related`
- `strategic`

Effects:

- reveals possible threats, Mantle pressure, convergence
- can identify `Claimed` units or Deck roles
- gives imperfect, symbolic info

Design:

- should not be a normal usable combat item every turn
- camp/mission planning UI
- Kruppe/Tattersail/Paran-style systems

### Oponn's Coin / Coin Bearer Token

Category:

- god-touched luck object

Gameplay properties:

- `oponn`
- `mantle_related`
- `luck`
- `cursed_blessing`

Effects:

- reroll death/crit/miss
- displace bad luck to nearby unit
- increases Convergence
- makes bearer a pawn

Costs:

- loss of control
- attention from Ascendants/gods
- "good luck" creates equal opposite trouble

### Warren Gate / Portal Key

Category:

- traversal / mission object

Effects:

- open extraction
- link locations
- expose party to Warren hazards
- can be sealed by Imperial Seal / disrupted by Otataral

### Tiles of the Holds / Cedance

Category:

- divination system / Elder-structure interface / ritual map

Source status:

- source-confirmed as a Letherii/Elder counterpart or predecessor to Deck-style divination

Gameplay properties:

- `divination`
- `ritual`
- `mantle_related`
- `warren_resonant`
- `strategic`

Effects:

- reveals Hold pressure rather than clean High House roles
- better at Elder, Letherii, Azath, Errant, sea/earth/debt/power readings than modern Deck logic
- can show structural instability in a region
- may react violently when Warrens, Holds, gods and Ascendants overlap

Game use:

- campaign-layer omen system in Letherii/Elder missions
- mage research table
- battlefield objective that can be occupied, sabotaged or read
- editor object: `ritual_floor_cedance`

Rule:

- The Deck maps active High House politics; the Cedance maps deeper, older structures. They can disagree, and that disagreement should be a useful warning.

### Tile Casting Set

Category:

- portable divination kit

Gameplay properties:

- `divination`
- `omen`
- `portable`
- `social_signal`

Effects:

- minor version of the Cedance
- works during camp/rest, not as precise combat targeting
- can generate hints about future threats, hidden gods, or unstable warrens

Design:

- useful for Letherii casters, Feather Witch-style readers and cult figures
- less readable to Malazan soldiers trained around Deck concepts

### Troughs Board And Pieces

Category:

- soldier game / morale object / symbolic tactical model

Source status:

- source-confirmed as a board game using pebbles, stone discs, clay buttons, straws and pieces

Gameplay properties:

- `social`
- `morale`
- `memory_anchor`
- `mundane`

Effects:

- camp morale recovery
- reduces Fear/Fray for squads that rest together
- can be used as a dialogue scene tool: a soldier reveals doctrine, trauma or suspicion while playing
- pieces can be improvised into decoys, fuse markers or sapper timing markers

Game use:

- Bridgeburner/Bonehunter camp UI
- squad bonding
- tutorial metaphor for flank, sacrifice, bait and retreat

Implementation:

- `troughs_board`
- `troughs_pebble`
- `troughs_stone_disc`
- `troughs_clay_button`
- `troughs_straw`

### Quick Ben's Tracker Pebbles

Category:

- small invested tracker / mage utility object

Source status:

- source-confirmed as Quick Ben's pebbles used through intermediaries

Gameplay properties:

- `tracker`
- `warren_resonant`
- `focus`
- `subtle_magic`

Effects:

- marks a carrier or location
- lets a mage sense rough position or status
- can be hidden inside trinkets or passed through another character
- may fail or become dangerous in otataral, chaos, Elder grounds or hostile wards

Costs:

- requires preparation
- can alert magically sensitive enemies
- can be used against the party if discovered

Game use:

- stealth missions
- rescue missions
- off-map squad tracking
- Quick Ben/Kalam coordination

### Holed Pebbles

Category:

- small ritual object / charm / offering component

Source status:

- source-confirmed as part of T'lan Imass-style carried objects

Gameplay properties:

- `ritual`
- `memory_anchor`
- `ward`
- `faction_locked`

Effects:

- weak ward against spirits or hostile attention
- ritual component for ancestor/death/Imass interactions
- can mark safe passage, oath, grief or binding

Design:

- not a generic magic amulet. Its value is cultural and ritual.

### Bone Tubes And Bone Whistles

Category:

- whistle / ritual tube / signal object / possible summoning focus

Source status:

- source-confirmed in several contexts, including Barghast/body use and demon-related use

Gameplay properties:

- `ritual`
- `summoning`
- `signal`
- `focus`
- `dangerous_use`

Effects:

- can call, bind or release entities if prepared for that purpose
- can serve as a body-stabilizing field surgery object in extreme cases
- can signal through nonstandard channels

Risks:

- unclear ownership
- wrong breath/ritual/context can do nothing or call the wrong thing
- social fear if seen by ordinary soldiers

### Soul-Catchers Of Hollowed Antler

Category:

- soul container / ritual trap

Source status:

- source-confirmed as carried among T'lan Imass ritual objects

Gameplay properties:

- `soul_binding`
- `ritual`
- `death`
- `unique_component`

Effects:

- captures residue, ghost, memory or soul-fragment
- can stabilize a haunting objective
- can power a ward or curse
- dangerous to carry after use

Design:

- rare, culturally specific, not normal loot.

### Curse-Trap Whistles

Category:

- curse object / ritual trap

Source status:

- source-confirmed as a possible reading of bone tubes among Imass objects

Gameplay properties:

- `ward`
- `curse`
- `trap`
- `ritual`

Effects:

- when triggered, applies Fear, Silence, Wither or Spirit Mark
- may punish looters
- can be disarmed by ritual knowledge rather than lockpicking

### Nuggets Of Uncut Gems

Category:

- raw gem / ritual component / trade good

Source status:

- source-confirmed as carried in ritual-object bundles

Gameplay properties:

- `trade_good`
- `ritual`
- `focus`

Effects:

- barter object
- socket/component for focus items
- can hold a minor ward or memory if prepared

Design:

- raw gems should not only mean money. In this world they can be offering, anchor, bait or proof.

### Trinkets, Charms, Trophies And Clasps

Category:

- personal charm / cultural identity object / minor focus

Source status:

- source-confirmed across soldiers, Barghast, Seti-associated characters, refugees, looted camps and offerings

Gameplay properties:

- `social_signal`
- `memory_anchor`
- `ward`
- `faction_locked`
- `trade_good`

Effects:

- identifies origin, clan, campaign, cult, oath or grief
- tiny morale bonuses when worn by the right character
- can provoke hostile reaction if worn in the wrong place
- can hide a tracker, poison needle, key sliver or minor ward

Examples:

- Barghast trophy strings
- Seti-style charms
- Bridgeburner keepsakes
- refugee clasps and buckles
- looted tomb trinkets that should create moral/political consequence

### Rings, Bracelets, Torcs And Armlets

Category:

- worn personal object / authority marker / potential focus

Source status:

- general source-confirmed object family; individual magic versions require per-scene audit

Gameplay properties:

- `social_signal`
- `focus`
- `ward`
- `trade_good`

Effects:

- rank marker, clan marker or noble status
- can carry a hidden seal, poison, oath, ward or tracker
- can be used in social infiltration

Design:

- do not make every ring magical. Most are status, memory or money; rare ones are invested.

### Coins And Marked Coins

Category:

- currency / luck token / god-touched object

Source status:

- source-confirmed broadly as currency and specifically important around Oponn and Rhulad

Gameplay properties:

- `trade_good`
- `oponn`
- `mantle_related`
- `cursed`
- `social_signal`

Effects:

- normal currency in settlements
- thrown coin can be a fate/luck tell
- Oponn-linked coin can carry rerolls and convergences
- Rhulad's coins are not currency in a gameplay sense; they are curse, status and horror

Implementation:

- `common_coin`
- `oponn_coin`
- `rhulad_coin_fragment`

### Knucklebones, Burnt Bones And Scapulae

Category:

- divination medium / ritual debris

Source status:

- source-confirmed as divination alternatives to Deck reading

Gameplay properties:

- `divination`
- `ritual`
- `omen`
- `bone`

Effects:

- local, rough, older or folk divination
- less structured than Deck/Cedance
- can be used by shamans, witches, priests or isolated communities

Game use:

- low-resource omen system
- NPC reader encounters
- procedural warning before ambush or supernatural encounter

### Silt Patterns And Random Knots

Category:

- improvised divination medium

Source status:

- source-confirmed as mentioned divination channels

Gameplay properties:

- `divination`
- `environmental`
- `ritual`

Effects:

- no inventory requirement if the right character has the skill
- tied to place, water, wind, dust, rope or travel
- good for wilderness scenes

### Scrolls, Sealed Orders And Letters

Category:

- information object / authority token / quest item

Gameplay properties:

- `quest`
- `social_signal`
- `faction_locked`
- `strategic`

Effects:

- unlocks routes, authority, supplies or command decisions
- can be forged, stolen, sealed, burned, decoded
- may carry magical warding

Game use:

- courier missions
- imperial command chain
- blackmail/evidence

### Maps, Route Marks And Soldier Sketches

Category:

- navigation object / planning tool

Gameplay properties:

- `strategic`
- `scouting`
- `quest`

Effects:

- reveals exits, hidden paths, water, elevation or patrol routes
- improves AI planning when owned by enemies
- can be incomplete, old or deliberately misleading

### Whetstones, Oilcloth And Maintenance Kit

Category:

- mundane maintenance tool

Source status:

- source-confirmed as common warrior/soldier equipment

Gameplay properties:

- `mundane`
- `camp`
- `weapon_maintenance`

Effects:

- restores weapon durability during camp
- reduces fumble risk for blades
- can reveal stress rituals: repeated sharpening as a character beat

Design:

- mundane does not mean useless. These should support campaign attrition.

### Pouches, Satchels, Backpacks And Hidden Compartments

Category:

- container / concealment item

Gameplay properties:

- `container`
- `stealth`
- `sapper_tool`
- `quest`

Effects:

- controls quick-slot capacity
- hides munitions, drugs, trackers, letters, poisons
- can be searched by guards
- can spill or detonate if hit

### Rope, Hooks And Climbing Gear

Category:

- traversal tool

Gameplay properties:

- `movement`
- `stealth`
- `environmental`

Effects:

- climb one elevation step for reduced cost
- enable wall/balcony routes
- bind prisoners
- create noise or exposure if used badly

### Lanterns, Hooded Lamps And Fire Kits

Category:

- light source / fire starter

Gameplay properties:

- `light`
- `stealth_risk`
- `fire`
- `camp`

Effects:

- reveals shadow tiles and hidden enemies
- increases visibility to enemies
- ignites oil, dry grass, sapper fuses
- can be hooded for stealth

### Seals, Tokens, Badges And Unit Marks

Category:

- authority marker / faction identity

Gameplay properties:

- `social_signal`
- `faction_locked`
- `quest`
- `morale`

Effects:

- grants command, passage or supply access
- changes dialogue reactions
- exposes disguise if worn incorrectly
- supports unit identity such as Bridgeburners, Claw, Fist, Adjunct, Wickan, Barghast, Tiste, Letherii

Design:

- visible marks are not cosmetic only; they should affect recognition, fear, trust and targeting.

### Lockpicks, Needles And Assassin Tools

Category:

- stealth kit

Gameplay properties:

- `stealth`
- `clawcraft`
- `poison`
- `utility`

Effects:

- open locks
- disarm small traps
- apply poison
- silent melee setup

Users:

- Kalam, Apsalar, Claw/Dancer-adjacent builds, thieves, infiltrators

### Field Surgery Kit

Category:

- healer tool / battlefield stabilization kit

Gameplay properties:

- `healing`
- `mundane`
- `camp`
- `risk`

Effects:

- stabilizes Bleeding, Crippled, Broken Limb
- improves Denul results when both healer and mage cooperate
- limited charges: bandages, clamps, salves, bone tubes in extreme cases

### Alchemical Devices

Category:

- mage/sorcerer equipment / laboratory objects

Source status:

- source-confirmed object family around mage rooms and alchemical clutter

Gameplay properties:

- `focus`
- `ritual`
- `consumable`
- `dangerous_use`

Effects:

- prepare bombs, powders, acids, scents, sleeping draughts, ward inks
- can explode or poison if damaged
- supports non-Warren magical preparation

### Wards, Ward Stones And Inscribed Objects

Category:

- prepared defensive magic

Gameplay properties:

- `ward`
- `warren_resonant`
- `ritual`
- `trap`

Effects:

- blocks entry, detects intrusion, delays demons, hides a room
- can be read, overloaded, bypassed with matching Warren, or suppressed by otataral

Implementation:

- as map objects and item components, not only spells

### Books, Tomes And Ritual Manuals

Category:

- knowledge object / dangerous text

Gameplay properties:

- `quest`
- `ritual`
- `strategic`
- `dangerous_knowledge`

Effects:

- unlocks skills, lore, recipes, warren techniques, old languages
- can attract cults, gods, historians or assassins
- reading may cost camp time or sanity/fray

Design:

- do not reduce books to generic lore pickups; some should change what the party can attempt.

## Unique And Legendary Artifacts

### Dragnipur

Category:

- unique sword / soul-binding artifact / Ascendant-scale

Gameplay properties:

- `legendary`
- `soul_binding`
- `ascendant`
- `cursed`

Effects:

- kills beyond ordinary death
- traps souls inside the sword
- creates scenario-scale consequence

Design:

- not a loot weapon
- Anomander Rake-specific scenario/Mantle artifact
- using it changes story state

### Rhulad's Sword

Category:

- cursed sword / resurrection engine / Crippled God-linked artifact

Gameplay properties:

- `cursed`
- `resurrection`
- `pain_growth`
- `mantle_related`

Effects:

- bearer returns after death
- each death increases power and madness/trauma
- gold/coin visual identity can be represented in UI

Costs:

- loss of agency
- mental deterioration
- faction/story corruption

Design:

- boss/antagonist system, not normal player equipment

### Otataral Sword

Category:

- anti-magic weapon

Properties:

- see Otataral material

Effects:

- melee weapon with anti-Warren aura
- suppresses hostile and friendly magic
- key counter to mage-heavy encounters

Costs:

- dangerous to carry near mage allies
- blocks beneficial magic

### Bloodwood Teblor Sword

Category:

- heavy weapon / living-material weapon

Properties:

- see Bloodwood + Blood-Oil

Effects:

- high melee damage
- durability restored through blood-oil
- unlocks Teblor Fighting Dance skills

Costs:

- heavy for non-Teblor
- blood-oil maintenance risk

### Karsa / Toblakai Stone And Bloodwood Weapons

Category:

- oversized cultural weapon / character-defining kit

Source status:

- source-confirmed object family; exact per-book weapon state must be audited when Karsa is implemented

Gameplay properties:

- `heavy`
- `faction_locked`
- `berserk`
- `fear`
- `material_resonant`

Effects:

- massive melee damage and pushback
- breaks shields, doors and light cover
- imposes handling penalty on non-Teblor/Toblakai characters
- reacts strongly with blood-oil if bloodwood

Design:

- not just a two-handed sword. It should change animations, tile threat, enemy morale and dialogue.

### Icarium's Sword And Bow

Category:

- ancient warrior equipment / restrained power kit

Source status:

- source-confirmed as Icarium-associated equipment; exact numerical values require character audit

Gameplay properties:

- `ancient`
- `precision`
- `dangerous_bearer`
- `memory_anchor`

Effects:

- high technical melee/ranged profile
- calm-state precision bonus
- rage-state catastrophic loss of control should come from Icarium, not the item alone

Design:

- these items should not explain Icarium's danger. They express his discipline until the discipline fails.

### Mappo's Trell Mace

Category:

- massive blunt weapon / protector weapon

Source status:

- source-confirmed as Mappo-associated equipment; exact name/material needs per-scene audit

Gameplay properties:

- `heavy`
- `guard`
- `stun`
- `protector`

Effects:

- high stagger
- guard/intercept bonus when adjacent to a protected ally
- can knock enemies off elevated tiles
- slow recovery

Design:

- should support Mappo's role as restrainer/protector, not only damage dealer.

### Chance

Category:

- named sword / Oponn-touched luck weapon

Source status:

- source-confirmed named object; exact bearer timeline must be audited

Gameplay properties:

- `oponn`
- `luck`
- `cursed_blessing`
- `unique`

Effects:

- increases unlikely survival, lucky parries or improbable strikes
- transfers misfortune into the encounter budget
- increases Convergence and divine attention

Design:

- every lucky outcome should create a future cost.

### Vengeance / Grief

Category:

- named sword / identity-shifting legendary weapon

Source status:

- source-confirmed named object; bearer/state timeline must be audited before implementation

Gameplay properties:

- `unique`
- `mantle_related`
- `memory_anchor`
- `legendary`

Effects:

- strong duelist weapon
- changes narrative meaning depending on name/state/bearer
- can be tied to oath, loss and identity

Design:

- should be implemented as a story-state artifact, not a normal stat upgrade.

### Hust Weapons

Category:

- ancient / semi-sentient or uncanny weapons

Source status:

- source-confirmed object family; exact mechanics need late-book audit

Gameplay properties:

- `unique`
- `cursed`
- `fear`
- `warren_resonant`
- `dangerous_use`

Effects:

- exceptional damage and morale pressure
- may create wielder strain, dreams, whispers or compulsion
- can frighten enemies and allies

Design:

- should feel wrong and old. Avoid making Hust gear a simple high-tier loot table.

### Letherii Champion / Court Weapons

Category:

- elite dueling and court equipment

Gameplay properties:

- `precision`
- `social_signal`
- `duelist`

Effects:

- bonus in single-combat or formal duel situations
- weak in mud, ambush and sapper chaos compared with Malazan kit
- interacts with status and law

### Edur Weapons And Sorcerous Sacks

Category:

- Tiste Edur martial kit / K'risnan ritual gear

Gameplay properties:

- `shadow`
- `ritual`
- `faction_locked`
- `warren_resonant`

Effects:

- shadow interaction
- warlock/K'risnan support
- morale pressure against Letherii civilians/soldiers

Design:

- separate Edur warrior equipment from Hannan Mosag/K'risnan ritual objects.

## Standard Equipment Systems

### Malazan Marine Kit

Possible contents:

- short sword / long knife
- crossbow or lobber variant
- armour/leather/mail by role
- sapper pouches
- field kit
- rations
- squad badge/insignia
- Troughs pieces / dice / camp objects
- whetstone and oilcloth
- rope, hooks or climbing cord depending mission

Properties:

- reliable
- modular
- supports squad tactics

### Malazan Sapper Kit

Possible contents:

- sharpers
- smokers
- crackers
- rare cussers
- fuse cord
- cutters, awls, wire, pitch, oil, waxed wrapping
- spare clay discs/buttons/markers for timing and misdirection
- reinforced pouch or satchel

Properties:

- explosive
- terrain_breaking
- high handlingRisk
- high Attention

Gameplay:

- Fiddler, Hedge, Cuttle and sapper-trained marines should feel different from ordinary ranged units.
- Sapper kit should support traps, delayed detonation, wall breaching, smoke, panic and squad combos.

### Claw Kit

Possible contents:

- knives
- poison
- garrote or silent kill tools
- climbing/infiltration tools
- disguise/seal papers
- Warren or mage support in high-level operations
- lockpicks, needles, wire, hidden pouches
- false authority tokens

Properties:

- stealth
- assassination
- deception

### Mage Kit

Possible contents:

- focus object
- small invested tracker
- alchemical devices
- chalk/ink for wards
- scrolls, notes, ritual scraps
- Deck, Tiles or other divination tools if appropriate to the character

Properties:

- warren_resonant
- preparation-heavy
- vulnerable to otataral

Design:

- most mages should not cast from a generic staff. Malazan magic is more often will, Warren, preparation, knowledge and cost.

### Healer / Denul Kit

Possible contents:

- field bandages
- salves
- clamps, needles, thread
- pain dullers
- ritual or Denul focus if the healer is a mage

Properties:

- healing
- stabilization
- trauma mitigation

Gameplay:

- separates mundane stabilization from Denul healing.
- Mallet-style healing should care about exhaustion, Warren strain and battlefield access.

### Wickan Kit

Possible contents:

- bow/lance/sabre depending role
- horse gear
- charms/spirit-linked items

Properties:

- mounted movement
- morale
- open terrain

### Bridgeburner Keepsake / Unit Mark

Category:

- unit identity object

Gameplay properties:

- `social_signal`
- `morale`
- `memory_anchor`
- `faction_locked`

Effects:

- morale bonus near other Bridgeburners
- recognition by Malazan veterans
- hostility/suspicion from enemies who know the name
- can act as a story trigger after losses

Design:

- visible insignia and keepsakes should matter even if they have no magical charge.

### Barghast Kit

Possible contents:

- trophies
- charms
- heavy melee weapons
- clan markers
- bone/ritual pieces

Properties:

- intimidation
- clan identity
- ritual interaction

### Teblor Kit

Possible contents:

- oversized blade or bloodwood weapon
- blood-oil
- hide/leather gear
- trophy/cultural markers

Properties:

- heavy melee
- blood-oil risk
- high fear/morale impact

### Letherii Soldier / Guard Kit

Possible contents:

- spear/sword/crossbow by role
- coin/pay token
- formal armour pieces
- orders, debt tokens, guild/court marks

Properties:

- disciplined in formation
- socially embedded in debt/law/economy systems

### Tiste Edur Kit

Possible contents:

- Edur blades/spears
- shadow-linked charms or ritual support objects
- tribe markers

Properties:

- shadow synergy
- raiding/terror identity
- K'risnan support hooks

### Tiste Andii Equipment

Possible contents:

- dark armor
- ancient blades
- Kurald Galain resonance

Properties:

- high Steel
- darkness synergy
- anti-mundane fear

### Daru Thief / Street Kit

Possible contents:

- small knives
- lockpicks
- city tokens
- disguises
- rope
- coin stash

Properties:

- urban stealth
- social manipulation
- escape routes

### Scholar / Historian Kit

Possible contents:

- scrolls
- wax tablets or notes
- maps
- seals
- translation references

Properties:

- lore unlocks
- dialogue unlocks
- faction memory

### Priest / Cult Kit

Possible contents:

- holy symbol or god-token
- incense/drugs
- ritual blade
- offering bowl
- bones/knots/cards depending cult

Properties:

- ritual
- social control
- spirit/god interaction

## Game Properties To Implement

### Item Stats

- `damage`
- `range`
- `radius`
- `armorPierce`
- `noise`
- `attention`
- `strain`
- `fray`
- `weight`
- `durability`
- `handlingRisk`
- `reloadCost`
- `setupCost`
- `concealment`
- `socialWeight`
- `omenStrength`
- `ritualDepth`
- `attentionProfile`
- `factionLegibility`
- `campUse`
- `inventorySlots`
- `quickSlotCost`
- `illegalInFaction`
- `lootConsequence`

### Object Interaction Stats

- `openable`
- `breakable`
- `searchable`
- `wearable`
- `readable`
- `castable`
- `placeable`
- `throwable`
- `concealable`
- `trackable`
- `warded`
- `cursed`

### Divination Stats

- `clarity`: how directly the omen can be read
- `scope`: personal, squad, mission, campaign, cosmic
- `tradition`: Deck, Holds, bones, silt, knots, dream, spirit
- `risk`: who notices the reading
- `misreadChance`: chance of symbolic or biased interpretation
- `convergencePull`: how much the act of reading attracts attention

### Substance Stats

- `duration`
- `addictionRisk`
- `clarityPenalty`
- `painSuppression`
- `frenzy`
- `socialCover`
- `withdrawal`

### Material Stats

- `magicConductivity`
- `magicSuppression`
- `durability`
- `repairMethod`
- `weightClass`
- `factionRecognition`
- `warrenResonance`

## Example Mechanics

### Blood-Oil Berserk Mode

Trigger:

- apply blood-oil to self/weapon/mount.

Effects:

- +2 Blade
- +2 Grit against pain/stun
- weapon durability restored if bloodwood
- cannot use stealth, careful aim, or defensive stance
- must pass Steel check to retreat

Failure:

- attacks nearest hostile
- if no hostile nearby, moves toward nearest enemy/noise

### Durhang Haze

Trigger:

- inhale/use durhang.

Effects:

- pain/fear dulling
- -2 perception
- -1 reaction
- vulnerable to Mockra/social manipulation
- can suppress trauma temporarily

Long-term:

- dependence
- reduced camp recovery
- dialogue/quest consequences

### Otataral Aura

Passive:

- cancels or weakens magic in radius.

Effects:

- enemy spells fail or lose depth
- friendly Denul/Imperial Road/Veil also fail
- Fractured tiles may become inert
- mage allies gain Strain if too close

### Cusser Wall-Breaker

Setup:

- 1 action to place/ready
- requires Sappercraft check

Effects:

- destroys cover/wall
- high radius damage
- massive Attention
- leaves Scarred terrain

Failure:

- premature detonation
- dropped charge
- morale shock

## First Implementation Priority

For the current prototype, implement these first:

1. `Sharper`
2. `Smoker`
3. `Cusser`
4. `Durhang`
5. `Blood-Oil`
6. `Otataral Sword`
7. `Finnest` as mission object
8. `Deck of Dragons` as camp/planning interface
9. `Troughs Board And Pieces` as camp morale object
10. `Quick Ben's Tracker Pebbles`
11. `Holed Pebbles` / `Bone Tubes` as ritual component family
12. `Whetstone And Maintenance Kit`
13. `Pouches / Satchels / Hidden Compartments`
14. `Rope / Hooks / Climbing Gear`
15. `Seals / Tokens / Unit Marks`
16. `Lockpicks / Assassin Tools`
17. `Field Surgery Kit`
18. `Tiles of the Holds / Cedance` as later campaign divination system

## Design Warnings

- Do not make Dragnipur loot.
- Do not make cussers normal grenades.
- Do not make otataral simply "magic resistance"; it should also block friendly magic.
- Do not make blood-oil a generic rage potion; tie it to Teblor/bloodwood/body heat/loss of control.
- Do not make durhang only cosmetic; it should affect mind, reaction and vulnerability.
- Do not turn Deck readings into exact spoilers; they should be useful but symbolic.
- Do not make every charm, ring or trinket magical. Most are social, cultural, sentimental or economic.
- Do not let small objects become clutter. Each object type needs at least one of: mechanic, story hook, faction signal, ritual use, or AI reaction.
- Do not make divination deterministic. It should reveal pressure, not scripts.
- Do not make soldier gear generic. Malazan marine, sapper, Claw, Wickan, Barghast, Teblor, Letherii and Tiste kits must play differently.
