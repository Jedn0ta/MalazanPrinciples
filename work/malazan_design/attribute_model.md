# Malazan Attribute Model

Working design note for the tactical RPG prototype. The source PDFs currently indexed are:

- `sources/Malazan 1 - Gardens of the Moon.pdf`
- `sources/Malazan 2 - DeadHouse Gates.pdf`

The model must scale from mortal soldiers to mages, Ascendants, Elder beings, gods, and comic-dangerous outliers like Kruppe.

## Core Principle

Do not use generic RPG attributes like Strength, Dexterity, Intelligence.

Use Malazan-facing attributes that express battlefield function and narrative weight. A number is not a lore fact; it is a tactical translation of canonical role, reputation, demonstrated action, and how other characters treat the person.

## Progression Has Three Layers

Malazan progression cannot be one ladder.

Use three independent layers:

1. `Level`: RPG growth inside a character's current nature.
2. `Tier`: metaphysical/narrative class.
3. `Mantle`: Deck/House/Throne/God/Ascendant role that adds rule-breaking abilities.

A veteran can gain levels without ascending. A god can be weakened without becoming a Level 1 soldier. A mortal can briefly carry a Mantle and become more important than their normal stats imply.

## Level

Level is normal RPG progression. It is local, granular, and useful for party growth.

Recommended scale:

- `1-5`: recruit, novice, civilian survivor.
- `6-10`: trained soldier, thief, squad mage, city assassin.
- `11-15`: veteran, dangerous specialist, Bridgeburner-level field operator.
- `16-20`: elite mortal, Claw killer, cadre mage, named duelist.
- `21-25`: legendary mortal, High Mage, exceptional commander.
- `26-30`: mortal ceiling or pre-Ascendant pressure.

Level improves:

- HP and derived combat values.
- Skill unlocks.
- Cooldown reductions.
- Tactical options.
- Resistance checks inside the same Tier.

Level does not automatically grant Ascendant power, godhood, or Deck authority.

## Tier

### Tier

Tier is not level. It is narrative weight and metaphysical class.

- `0` Civilian, recruit, non-combatant.
- `1` Professional soldier, guard, assassin, cadre mage apprentice.
- `2` Elite mortal, Bridgeburner veteran, Claw-level killer, dangerous sapper.
- `3` Exceptional mortal or High Mage. This is where Quick Ben belongs mechanically before revealing deeper exceptions.
- `4` Ascendant-adjacent, Soletaken/D'ivers-scale threats, legendary champions.
- `5` Ascendant or God-touched. Rules begin to bend around the character.
- `6` God, Elder-level entity, throne-holder, major Ascendant.
- `7` Catastrophic outlier. Rake, Icarium when unleashed, and similar figures are not balanced tactical units.

Tier gates rules. A Tier 7 character is not just a unit with bigger HP; the scenario must be built around survival, delay, bargain, misdirection, or consequence.

## Mantle

Mantle is the Malazan layer: the role a character holds in the Deck, a House, a Warren, a Throne, or a divine/Ascendant game.

Mantle is not always permanent. It can be hidden, contested, half-formed, or imposed.

Example Mantle categories:

- `None`: no metaphysical office.
- `House Agent`: tied to a House but not a major card.
- `Deck Card`: formal role in the Deck of Dragons.
- `Knight / Soldier / Mason / Assassin / Magi / Herald / Priest`: House role. Exact naming must follow book evidence once that role appears.
- `Commander of the Deck`: not just a rank, but a strategic interface with the Deck's game logic.
- `Throne Claimant`: tied to a throne, realm, or Warren seat.
- `Ascendant`: self-standing Ascendant pressure.
- `God`: worship, aspect, divine agency, or active godhood.
- `Elder / Azathanai / Eleint / Jaghut-scale`: later-book classifications; do not assign casually from early evidence.

Mantle adds:

- Divine/Ascendant abilities.
- Scenario authority.
- Immunities or altered death rules.
- Faction reaction.
- Deck readings and prophecy pressure.
- Costs: attention from other powers, convergence, worship burden, loss of ordinary freedom.

## Ascension

Ascension should be a system, not just a story flag.

Track:

- `Renown`: who has heard of the character.
- `Convergence`: how strongly power gathers around them.
- `Aspect`: what concept clings to them: Shadow, Death, Chance, War, Stone, Fire, etc.
- `Witness`: whether gods/Ascendants/Deck readings have noticed.
- `Sacrifice`: what the character gave up.
- `Anchor`: what keeps them mortal: squad, name, guilt, oath, body, object, House.

Ascension unlocks:

- Tier increase.
- Mantle candidates.
- divine skill tree.
- altered death/fate mechanics.
- stronger passive aura.

Ascension risks:

- enemy Ascendant attention.
- loss of stealth/ordinary movement.
- narrative debt.
- corruption by Aspect.
- allies becoming pawns in a wider game.

## Divine / Mantle Skill Types

These sit above normal skills.

- `Edict`: impose a rule on a small area.
- `Aspect Aura`: passive pressure from the character's nature.
- `Intervention`: once-per-scenario intrusion into another character's fate.
- `Claim`: mark a unit, tile, object, or objective as belonging to a House/Throne.
- `Convergence Pulse`: attracts enemies, allies, omens, and power.
- `Refusal`: deny death, movement, spell, or command once under strict conditions.
- `Price`: every divine ability must create debt or consequence.

No divine skill should be "free big damage". Malazan power always has hooks.

### Tactical Ratings

Use `0-10` for normal tactical values. Values above 10 should be avoided inside regular combat and represented through Tier rules instead.

- `Grit`: endurance, pain tolerance, veteran durability.
- `Steel`: discipline under terror, sorcery, impossible odds.
- `Blade`: melee killing ability and direct violence.
- `Clawcraft`: stealth, assassination, infiltration, dirty positioning.
- `Sappercraft`: Moranth munitions, traps, demolition, field improvisation.
- `Command`: command presence, battlefield reading, squad coordination.
- `Warren`: magical capacity, Warren control, resistance to magical strain.
- `Oponn`: luck, gambler's margin, improbable survival, plans inside plans.

## Current Playable Baseline

These are prototype values, not final canon verdicts.

| Character | Level | Tier | Mantle | HP | Move | DMG | Grit | Steel | Blade | Clawcraft | Sappercraft | Command | Warren | Oponn |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Whiskeyjack | 17 | 2 | None | 18 | 3 | 5 | 7 | 9 | 5 | 1 | 1 | 9 | 0 | 3 |
| Kalam | 18 | 2 | Shaved Knuckle linked | 15 | 5 | 7 | 7 | 8 | 10 | 10 | 0 | 4 | 0 | 5 |
| Fiddler | 16 | 2 | None | 13 | 3 | 4 | 6 | 7 | 4 | 2 | 10 | 5 | 0 | 7 |
| Test Ben / Quick Ben baseline | 22 | 3 | Hidden Reserve | 10 | 3 | 3 | 3 | 6 | 1 | 2 | 0 | 6 | 9 | 8 |

## Why These Values

### Whiskeyjack

Whiskeyjack should not be the best killer on the board. His value is `Command`, `Steel`, and `Grit`. He is the squad's anchor, not the damage spike.

Mechanical identity:

- Creates `Marked`, `Prepared`, and defensive timing windows.
- Converts chaos into survivable formation.
- Should make nearby Bridgeburners better.

### Kalam

Kalam is the mortal close-kill ceiling for the early game. His `Blade` and `Clawcraft` should be near maximum for a non-Ascendant mortal.

Mechanical identity:

- Exploits `Marked`, `Exposed`, `Veiled`, and `Pinned`.
- Wins through positioning and target selection, not tanking.
- Must feel dangerous even when alone.

### Fiddler

Fiddler's body count should come from `Sappercraft`, not raw melee. He is a tactical problem solver, trapper, and catastrophe manager.

Mechanical identity:

- Places `Fuse`, `Shaken`, smoke/veil zones, and terrain damage.
- Creates problems enemies must path around.
- Gets stronger when the map has objects, choke points, and destructible terrain.

### Quick Ben / Test Ben

Quick Ben must remain an exception. Even in a prototype using Imperial Warren, his design should hint at hidden reserves, misdirection, and unfair contingency.

Mechanical identity:

- Has both skills and spells.
- Skills manipulate risk, strain, hidden responses, and target calculation.
- Spells manipulate space, line, fracture, and Warren movement.
- `Shaved Knuckle in the Hole` should be a reaction/contingency mechanic, not a normal attack.

## Reference Outliers

These are design anchors for future characters.

| Character | Level | Tier | Mantle | Grit | Steel | Blade | Clawcraft | Sappercraft | Command | Warren | Oponn | Notes |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Anomander Rake | 30 | 7 | Lord / Ascendant force | 10 | 10 | 10 | 3 | 0 | 10 | 10 | 4 | Not a normal controllable unit. Scenario force, duel boss, ally intervention, or victory condition pressure. |
| Kruppe | 20 | 3 | Dream/Deck-adjacent uncertainty | 2 | 8 | 0 | 4 | 0 | 6 | 7 | 10 | Avoid normal combat framing. Dream, misdirection, Deck/prophecy-adjacent manipulation, impossible survivability. |
| Tattersail | 18 | 3 | Deck reader / cadre mage | 4 | 6 | 1 | 0 | 0 | 4 | 8 | 4 | Cadre mage baseline; good reference for measuring Ben's weirdness. |
| Tayschrenn | 24 | 4 | Imperial High Mage | 5 | 8 | 1 | 1 | 0 | 7 | 10 | 3 | Imperial high mage power reference. |
| Sorry / Apsalar early | 16 | 3 | Possessed / Shadow-touched | 4 | 7 | 8 | 9 | 0 | 1 | 2 | 6 | Possession makes this more than a mortal assassin profile. |
| Crokus | 6 | 1 | Coin Bearer / Oponn-touched | 3 | 3 | 2 | 4 | 0 | 1 | 0 | 9 | Luck and thief movement, not combat strength. |
| Rallick Nom | 15 | 2 | Assassin | 6 | 7 | 8 | 8 | 0 | 2 | 0 | 4 | Assassin benchmark below Kalam but dangerous. |

## Example Progression

### Mortal Level Up

Whiskeyjack gains Level 17 -> 18:

- +1 HP or improved command aura.
- one skill improvement: `Sergeant's Eye` marks at longer range.
- no Tier change.
- no Mantle.

### Ascendant Pressure

Kalam survives impossible odds while repeatedly being the `Shaved Knuckle` of larger powers:

- `Renown` rises.
- `Witness` rises if Ascendants notice.
- possible Mantle candidate: Assassin, Mortal Knife, Shadow-adjacent tool.
- no automatic godhood.

### Deck/House Role

Crokus as Coin Bearer:

- Level remains low.
- Tier may stay 1.
- Mantle grants Oponn-style interventions.
- gameplay: rerolls, improbable dodges, bad luck displaced onto nearby units.

### God / Ascendant Play

A god should often act indirectly:

- Claims pawns.
- changes probability.
- opens/closes paths.
- imposes Edicts.
- creates debt.

Playable gods should be rare and scenario-bound.

## Future Roster Process

For every new character:

1. Extract all source hits from the working corpus.
2. Separate demonstrated ability from reputation.
3. Assign Tier first.
4. Assign ratings only inside that Tier.
5. Define one primary combat identity and one narrative exception.
6. Mark uncertain values with `needs_source`.

## Ability Naming Rules

Prefer book-facing language:

- Bridgeburner terms: `Sergeant's Eye`, `Bridgeburner Discipline`, `No Retreat Left`.
- Kalam terms: `Seven Cities Knife`, `Claw Memory`, `Shaved Knuckle Call`.
- Fiddler terms: `Sharper`, `Smoker`, `Cracker Work`, `Cusser Logic`.
- Quick Ben terms: `Warren Sense`, `Strain Control`, `Cadre Calculation`, `Shaved Knuckle in the Hole`.
- Imperial Warren spells for prototype: `Imperial Road`, `Imperial Seal`, `Dust Lance`, `Fracture Ground`, `Drag Through the Road`.

## Implementation Notes

Current prototype uses this model in the character sheet attributes:

- `tier`
- `grit`
- `steel`
- `blade`
- `clawcraft`
- `sappercraft`
- `command`
- `warren`
- `oponn`

Next step is to make these attributes mechanically active, not just displayed.
