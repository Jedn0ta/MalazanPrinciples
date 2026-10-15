# Warren Magic And Spell System

Working design for the tactical RPG magic system, now based on the full ten-book extracted corpus in `work/malazan_corpus`.

This is a gameplay model, not a lore encyclopedia. The goal is to make magic feel like Malazan: powerful, dangerous, contextual, political, and never just mana.

## Core Rule

Magic is not mana.

Magic is access.

A caster opens, tastes, walks, borrows, masks, wounds, or forces a path. Every cast changes at least one of these:

- the caster
- the battlefield
- enemy attention
- the local fabric of Warren/Hold/realm
- the interest of powers that can notice

## Four Magical Layers

### 1. Mortal Warrens

Commonly usable by mortal mages with training or talent.

Examples for gameplay:

- Thyr
- Denul
- Mockra
- Meanas
- Rashan
- Serc
- Telas
- Ruse
- D'riss

### 2. Elder Warrens

Older, heavier, more dangerous. These should not behave like normal spell schools.

Examples:

- Tellann
- Omtose Phellack
- Kurald Galain
- Kurald Emurlahn
- Kurald Liosan
- Starvald Demelain

### 3. Imperial Warren

Not a normal combat element school. It is road, breach, logistics, imperial intrusion, grey travel, and later a serious mystery.

For Test Ben, use it as a prototype Warren because it creates good tactical systems:

- movement
- extraction
- seals
- scouting
- forced reposition
- battlefield corridors

### 4. Holds / Deck / Mantle / Divine Power

Not ordinary spellcasting. These should be represented as `Mantle` powers, `Edicts`, `Claims`, `Interventions`, and scenario rules.

Examples:

- Deck roles
- High House roles
- Mortal Sword / Shield Anvil / Destriant
- God or Ascendant intervention
- Holds in Lether-related material

## Caster Profile

Each caster has:

- `Affinity`: natural alignment or training.
- `Access`: which Warren(s) can be opened.
- `Control`: ability to shape without backlash.
- `Masking`: ability to hide flavor/signature.
- `StrainLimit`: how much casting the body/mind can survive.
- `AspectDebt`: how much the Warren/House/God pushes back.
- `KnownForms`: learned techniques.
- `ForbiddenForms`: possible but dangerous techniques.

Normal mage:

- 1 primary Warren.
- A few forms.
- Low masking.
- Predictable flavor.

High mage:

- stronger forms
- better masking
- more control
- possible rituals

Quick Ben:

- exception by design
- hidden access
- masking
- contingency
- borrowed doors
- should not reveal the whole sheet early

## Casting Depth

Every spell can be cast at several depths.

### Thread

Light contact.

- low effect
- low Attention
- low Strain
- usually no Fray

### Gate

Combat opening.

- normal tactical effect
- moderate Attention
- Strain
- may leave residue

### Breach

Forcing the Warren wide.

- strong effect
- high Attention
- high Strain
- may create `Warren Scar`
- may create `Reality Fray`

### Ritual

Slow, prepared, strategic magic.

- requires setup
- can affect entire encounter or mission
- attracts power
- can change objectives

### Manifestation

Elder/Ascendant/God-scale event.

- not balanced as normal combat
- changes scenario rules
- should always have narrative consequence

## Encounter Meters

### Attention

Who notices.

Raised by:

- Gate/Breach casting
- Shadow/Chaos/Elder activity
- explosions
- divine or Mantle use

Effects:

- enemy AI targets mages
- Claw/cadre/cult detection
- Hounds, Ascendants, or local powers may respond

### Strain

What the caster pays.

Effects:

- movement penalty
- defense penalty
- miscast chance
- locked Breach
- shock/trauma

### Reality Fray

What the battlefield pays.

Effects:

- unstable hexes
- distorted line of sight
- unreliable stealth
- pathfinding anomalies
- future spells mutate

### Convergence

What the story pays.

Effects:

- more powers enter the mission
- Deck readings become volatile
- enemy reinforcements or omens appear
- Ascendant attention rises

## Spell Anatomy

Each spell should define:

- Warren
- Form
- Depth options
- Range
- Shape
- Requires sight?
- Status applied
- Combo tags
- Cost
- Backlash
- Who can learn it

Example:

```text
Name: Imperial Seal
Warren: Imperial Warren
Form: Road denial
Range: 5
Shape: edge or hex
Status: Sealed
Combo tags: Pinned, Fuse, Killbox
Thread: +1 movement cost through edge
Gate: edge blocked for 1 round
Breach: 3 connected edges blocked, Reality Fray +1
```

## Battlefield States

Magic should create and consume states.

- `Marked`: target is tactically read.
- `Exposed`: defense opened.
- `Pinned`: movement restricted.
- `Shaken`: damaged morale/reaction.
- `Veiled`: hidden or obscured.
- `Fractured`: Warren-damaged hex.
- `Sealed`: path blocked by magic.
- `Claimed`: tile/unit touched by Mantle/House/Ascendant authority.
- `Scarred`: terrain damaged by violence or Warren residue.
- `Cold-Iron`: anti-magic/otataral-like suppression placeholder.
- `Omtose Ice`: frozen/ancient obstruction.
- `Tellann Ash`: dry, ancient burn/death residue.

## Warren Catalog And Spells

### Thyr

Role:

- light
- revelation
- force
- wards
- direct battle sorcery

Spells:

- `Thyr Spark`: precise ranged damage.
- `Solar Pin`: light pressure pins a target in place.
- `Thyr Ward`: shield ally or tile.
- `Revealing Flare`: reveal Veiled, hidden, or illusion-marked units.
- `White Line`: straight line attack; stronger through Marked targets.
- `Solar Screen`: reduce ranged damage through a lit edge.
- `Burning Geometry`: create a line of dangerous illuminated tiles.
- `High Thyr Bulwark`: Breach ward zone, high Fray risk.

Combos:

- `Marked` + `White Line`
- `Veiled enemy` + `Revealing Flare`
- Whiskeyjack `Sergeant's Eye` + `Thyr Spark`

### Denul

Role:

- healing
- stabilization
- shock treatment
- trauma management

Spells:

- `Close Flesh`: restore HP.
- `Bind Shock`: remove Shaken/Stunned.
- `Hold Breath`: prevent death until end of round.
- `Draw Poison`: remove poison/venom/rot.
- `Knit Bone`: restore movement lost to injury.
- `Wake Nerve`: restore one spent reaction at Strain cost.
- `Merciless Mend`: large heal, leaves Trauma.
- `Battlefield Triage`: small area stabilization.

Combos:

- `Hold Breath` + Whiskeyjack `No Retreat Left`
- `Bind Shock` after Moranth splash
- `Merciless Mend` saves a unit but creates later camp consequence

### Mockra

Role:

- mind
- deception
- perception
- panic
- false certainty

Spells:

- `Daze`: reduce movement and action value.
- `False Opening`: AI sees a chosen tile as tactically attractive.
- `Borrowed Fear`: spread Shaken from one unit to another.
- `Still Thought`: block one reaction.
- `Murmur Screen`: protect ally from fear/possession.
- `Wrong Enemy`: target considers another unit higher priority.
- `Memory Snare`: target repeats last move if possible.
- `Mind's Door Ajar`: risky Breach; Exposed + high Attention.

Combos:

- `False Opening` + Fiddler `Tripwire`
- `Wrong Enemy` + Kalam flank
- `Memory Snare` + `Imperial Seal`

### Meanas

Role:

- illusion
- false texture
- misread terrain
- decoys

Spells:

- `Veil Texture`: create Veiled tiles.
- `False Squad`: decoy unit marker.
- `Soft Wall`: enemy pathfinding treats tile as blocked.
- `Open Door That Is Not`: enemy pathfinding treats blocked tile as open.
- `Mask Footfall`: reduce Attention from movement.
- `Borrowed Face`: disguise unit allegiance until action.
- `Split Image`: first attack against ally may miss.
- `Illusionary Rout`: Shaken enemies step away from false threat.

Combos:

- `False Squad` + enemy cone manipulation
- `Veil Texture` + Kalam `Claw Memory`
- `Soft Wall` + Fiddler `Plant Charge`

### Rashan

Role:

- shadow
- darkness
- obscurity
- absence

Spells:

- `Rashan Veil`: create true shadow hexes.
- `Blind Edge`: block line of sight across one edge.
- `Night Pocket`: hide one ally until they act.
- `Extinguish`: remove Thyr/light effects.
- `Cold Shade`: reduce enemy accuracy in area.
- `Shadow Hook`: pull a unit one tile into shadow.
- `Black Interval`: delay an enemy reaction.
- `Deep Shade`: Breach; area sight collapse, high Attention.

Combos:

- `Blind Edge` + retreat
- `Night Pocket` + Kalam `Seven Cities Knife`
- `Shadow Hook` + Fiddler `Fuse`

### Serc

Role:

- air
- pressure
- distance
- lift
- projectile alteration

Spells:

- `Crosswind`: redirect ranged line slightly.
- `Lift Dust`: create light obscure zone.
- `Breath Step`: ally ignores height cost for one move.
- `Pressure Cut`: ranged slice damage.
- `Gale Wall`: push units away from edge.
- `Thrown Farther`: increase thrown range, excellent for sapper combos.
- `Silence Gust`: reduce sound/Attention from movement.
- `Sky Hook`: pull unit off high ground, risky.

Combos:

- `Thrown Farther` + Fiddler `Sharper`
- `Breath Step` + climb/elevation maps
- `Gale Wall` + hazards

### Telas

Role:

- fire
- burn
- heat
- panic
- destruction

Spells:

- `Telas Tongue`: single target burn.
- `Coal Hex`: tile burns for one round.
- `Heat Haze`: light obscure plus ranged penalty.
- `Ignite Fuse`: trigger placed explosives early.
- `Burn Out Poison`: remove poison at HP cost.
- `Firebreak`: clear Veil/smoke/plant obstruction.
- `Cinder Mark`: target becomes easier to track.
- `Telas Bloom`: Breach fire area, high Fray.

Combos:

- `Ignite Fuse` + Fiddler `Plant Charge`
- `Heat Haze` + retreat
- `Cinder Mark` + ranged attacks

### Ruse

Role:

- sea
- water
- pressure
- flow
- drowning force

Spells:

- `Ruse Pull`: slide unit along low ground.
- `Slick Stone`: tile costs extra movement.
- `Drown Sound`: reduce noise/Attention in area.
- `Salt Sting`: small damage + Shaken.
- `Tide Step`: ally moves through occupied edge once.
- `Pressure Lung`: interrupt caster or archer.
- `Wash Blood`: remove tracking/scar clue.
- `Black Current`: Breach pull line, dangerous near pits/edges.

Combos:

- `Slick Stone` + `Imperial Seal`
- `Ruse Pull` + Fiddler trap
- `Drown Sound` + stealth objective

### D'riss

Role:

- earth
- stone
- weight
- petrification
- terrain

Spells:

- `Stone Lock`: Pinned.
- `Raise Slab`: create cover/height 1 obstruction.
- `Petrify Path`: tile becomes costly or blocked.
- `Weight of Earth`: reduce target movement.
- `Crack Flagstone`: create difficult terrain.
- `Anchor Ally`: ally cannot be pushed/pulled.
- `Stone Teeth`: line of low stone spikes.
- `D'riss Tomb`: Breach; encase target/area, severe Strain.

Combos:

- `Raise Slab` + line-of-sight play
- `Stone Lock` + Fiddler `Cusser Logic`
- `Anchor Ally` + Hold the Line

### Imperial Warren

Role:

- road
- logistics
- grey passage
- extraction
- seal/breach
- empire-scale intrusion

Spells for Test Ben:

- `Imperial Road`: move ally along a short grey path.
- `Grey Door`: open one temporary passage through obstruction.
- `Imperial Seal`: close one edge/tile.
- `Road Survey`: reveal connected paths, hidden breaches, and distant movement.
- `Drag Through the Road`: pull target toward chosen road point.
- `Dust Lance`: straight line grey force attack.
- `March Order`: allies on connected road tiles gain movement.
- `Dead Mile`: enemies crossing marked line take Strain/Shaken.
- `Return Route`: mark an extraction tile for later Slip.
- `Breach Audit`: reveal if area has K'Chain, Elder, or other alien residue.

Combos:

- `Imperial Seal` + Fiddler `Plant Charge`
- `Drag Through the Road` + `Tripwire`
- `Imperial Road` + Kalam assassination route
- `Breach Audit` + story/canon investigation

Quick Ben note:

Test Ben can use this as a single-Warren prototype. True Quick Ben should later reveal hidden access and masking, not simply become an Imperial Warren specialist.

### Tellann

Role:

- T'lan Imass
- ancient fire/dust
- ritual
- memory of time
- undeath pressure

Spells:

- `Tellann Ash`: create dry ash scar; stealth penalty.
- `Bone Dry`: remove water/rot/slime effects.
- `Ancient Heat`: slow burn that ignores normal cover.
- `Dust Memory`: reveal old tracks/deaths.
- `Imass Step`: T'lan-aligned movement only.
- `Ritual Wake`: raise ancient pressure; scenario effect.
- `Ashen Silence`: suppress sound but increase Convergence.
- `Tellann Claim`: Elder claim on tile; not for normal casters.

Use:

- story events
- Tool/T'lan Imass
- elder battlefield phenomena

### Omtose Phellack

Role:

- Jaghut ice
- stasis
- cold time
- sealing

Spells:

- `Phellack Rime`: freeze tile, movement penalty.
- `Ice Seal`: block edge.
- `Still Breath`: delay unit's next action.
- `Frozen Memory`: reveal ancient preserved event.
- `Cold Coffin`: trap unit, no damage but no action.
- `Shatter Rime`: break frozen cover for damage.
- `Omtose Wall`: large ice obstruction.
- `Jaghut Silence`: Breach; area stasis, huge consequence.

Use:

- Jaghut, Icarium/Mappo contexts, elder ruins, boss effects.

### Kurald Galain

Role:

- Elder Darkness
- Tiste Andii
- deep shadow
- weight of night

Spells:

- `True Dark`: extinguish light and normal sight.
- `Galain Mantle`: protect from lesser magic.
- `Night Weight`: reduce enemy movement and morale.
- `Dark Between Stars`: teleport/phase for Tiste Andii scale units.
- `Black Edge`: line attack that ignores mundane cover.
- `Silence of Moon's Spawn`: suppress Attention locally but raise Convergence.
- `Elder Dark Ward`: powerful anti-magic screen.
- `Galain Descent`: scenario-scale darkness.

Use:

- Anomander Rake
- Tiste Andii
- boss/scenario effects

### Kurald Emurlahn

Role:

- Shadow
- broken realm
- Tiste Edur/Shadow interactions
- fragmentation

Spells:

- `Broken Shadow`: create unstable Veiled tile.
- `Fragment Step`: short teleport with scatter risk.
- `Edge of Emurlahn`: cut line of sight and movement.
- `Shadow Rent`: damage plus Fractured.
- `Lost Door`: move unit but exit may drift.
- `Throne Echo`: Mantle/Shadowthrone interaction, scenario only.
- `Fragment Claim`: mark tile as Shadow-contested.
- `Emurlahn Breach`: high-risk area fracture.

Use:

- Shadow stories
- Edur
- Hounds
- Shadowthrone/Cotillion complications

### Kurald Liosan

Role:

- Elder Light
- harsh revelation
- burning certainty

Spells:

- `Liosan Glare`: reveal all Veiled units in cone.
- `White Brand`: Marked + damage over time.
- `Blade of Light`: straight line attack.
- `Purity Edict`: suppress illusion but increase fanatic AI behavior.
- `Glass Road`: visible path that cannot be hidden.
- `Light Without Mercy`: fear/Steel test.
- `Liosan Seal`: anti-shadow edge.
- `Elder Radiance`: scenario-scale reveal.

Use:

- rare
- Liosan units
- anti-shadow scenarios

### Starvald Demelain

Role:

- Eleint
- dragon fire/chaos/realm-scale force
- not normal spell list

Spells:

- `Dragon Breath Echo`: catastrophic line/area.
- `Scale Ward`: protect from mortal magic.
- `Wing Pressure`: push units, destroy light cover.
- `Eleint Claim`: mark area as dragon-aspected.
- `Starvald Rift`: open unstable draconic breach.
- `Blood of Dragons`: temporary Tier pressure, huge cost.

Use:

- scenario only
- Eleint-linked powers
- late game Mantle/Ascendant systems

### Hood's Path

Role:

- death
- passage
- refusal/acceptance

Spells:

- `Death's Door`: stabilize dying unit at terrible cost.
- `Hood's Touch`: mark target as near death.
- `Cold Passage`: move through death-marked tile.
- `Last Breath Claim`: prevent healing for one round.
- `Refuse the Gate`: once-per-scenario death denial.
- `Lord's Silence`: scenario-scale death pressure.

Use:

- priests, Hood-linked events, Dassem/Hood contexts, Mantle mechanics.

### Chaos / Between Warrens

Role:

- not a Warren to learn casually
- paths between
- tearing fabric
- Hairlock-style danger

Spells:

- `Between-Step`: teleport through blocked route, random Scar.
- `Torn Shortcut`: shortest path, Reality Fray +1.
- `Chaos Bite`: high damage, random backlash.
- `Wrong Door`: forced reposition with uncertain exit.
- `Flavor Mask`: hide Warren signature but add Suspicion.
- `Thread Theft`: borrow one minor form from another Warren.
- `Unstable Gate`: temporary passage that may harm all users.
- `The Space Between`: catastrophic Breach, story flag only.

Use:

- Quick Ben late reveal
- Hairlock
- rituals gone wrong
- very high risk

## Ben / Quick Ben Design

### Test Ben Starting Kit

For the prototype, Test Ben uses Imperial Warren.

Skills:

- `Warren Sense`: reveal Fractured, Sealed, Claimed, or magically dangerous tiles.
- `Strain Control`: reduce next Strain or convert Strain to Attention.
- `Cadre Calculation`: next spell gets bonus if target is Marked/Pinned/Fractured.
- `Shaved Knuckle in the Hole`: reaction contingency tied to Kalam.

Spells:

- `Imperial Road`
- `Imperial Seal`
- `Dust Lance`
- `Drag Through the Road`
- `Road Survey`

### True Quick Ben Unlocks

Later reveal:

- multiple Warren access
- hidden reserve
- masking
- between-Warren tricks
- borrowed forms
- reaction casting
- high Suspicion if overused

Unique mechanics:

- `Mask Flavor`: reduce Attention, increase Suspicion.
- `Borrowed Door`: use a different Warren once per mission.
- `Unpleasant Recognition`: enemy mages notice something wrong.
- `Too Many Threads`: if three Warren flavors appear, Convergence rises.
- `Old Debt`: powerful cast creates story debt.

## Combo Examples

### Three-Step Combos

- Whiskeyjack `Sergeant's Eye` -> Ben `Dust Lance` -> Kalam `Seven Cities Knife`.
- Ben `Imperial Seal` -> Kalam `Cut Tendons` -> Fiddler `Plant Charge`.
- Fiddler `Smoker` -> Kalam `Claw Memory` -> Ben `Imperial Road`.
- Mockra `False Opening` -> Fiddler `Tripwire` -> Ben `Drag Through the Road`.
- Thyr `Revealing Flare` -> Whiskeyjack `Old Soldier's Read` -> ranged kill.

### Four-Step Combos

- Ben `Imperial Seal` -> Fiddler `Plant Charge` -> Kalam `Cut Tendons` -> Whiskeyjack `No Retreat Left`.
- Meanas `False Squad` -> enemy shifts cone -> Kalam `Silent Step` -> Fiddler `Sharper`.
- D'riss `Stone Lock` -> Rashan `Blind Edge` -> Fiddler `Cusser Logic` -> Denul `Hold Breath` on exposed ally.
- Mockra `Memory Snare` -> Imperial `Dead Mile` -> Fiddler `Tripwire` -> Kalam `Seven Cities Knife`.

### Ascendant / Mantle Combos

These should be rare:

- Oponn-like Mantle: reroll or redirect catastrophe.
- Shield Anvil: absorb trauma from allies.
- Mortal Sword: convert worship/faith pressure into battlefield command.
- Destriant: widen healing or divine aspect effect.
- God: Edict, Claim, Intervention, Price.

## Design Rules

1. Every Warren must change tactics, not only damage type.
2. Every Breach has a cost.
3. Elder Warrens should feel older and heavier than mortal Warrens.
4. Imperial Warren should feel like road, grey logistics, breach and empire, not fireball magic.
5. Quick Ben must remain suspicious and exceptional.
6. Healing must treat flesh, shock and trauma.
7. Divine power must create debt.
8. Chaos/between-Warren use should never be routine.

## Implementation Order

### Phase 1: Prototype Combat

- Imperial Road
- Imperial Seal
- Dust Lance
- Drag Through the Road
- Road Survey

### Phase 2: Core Mortal Warrens

- Denul healing
- Meanas/Rashan stealth
- Thyr direct battle magic
- D'riss terrain control

### Phase 3: Sapper/Magic Combos

- Telas `Ignite Fuse`
- Serc `Thrown Farther`
- Mockra `False Opening`
- Ruse `Slick Stone`

### Phase 4: Elder/Scenario Magic

- Tellann
- Omtose Phellack
- Kurald Galain
- Kurald Emurlahn
- Starvald Demelain

### Phase 5: Mantle And Ascension

- Deck roles
- Mortal Sword / Shield Anvil / Destriant
- God/Ascendant Edicts
- Claims and Interventions
