# Organizations And Military Units Canon Bible - Canon First

Status note, 2026-10-07: this is a broad first-pass organization inventory. Institutional procedure, authority, contracts, labour, law, economy, messages and Trygalle now defer to the source-linked [institutional closure](institutions_economy_law_canon_closure.md) and [scene catalog](institutions_economy_law_scene_catalog.md). Military identity and unit-specific material remain here until their own deeper audit.

Canon-facing first-pass bible for military units, covert organizations and Darujhistan power structures relevant to the first tactical RPG prototype.

Purpose:

- assign characters to organizations without flattening those organizations into generic factions
- support AI behavior, dialogue, mission ownership and level-editor tags
- separate book-era facts from game systems
- prevent early `gotm` missions from using later organizational states without tags

Rule:

- Canon first, game adaptation below separators.
- If an organization changes by book/era, use `eraTag`.
- Do not use faction names as cosmetic labels only; each must imply doctrine, politics, and limits.

Related files:

- `history_timeline_canon_bible.md`
- `character_canon_bible_bridgeburners.md`
- `character_canon_bible_gardens_of_the_moon.md`
- `item_canon_bible.md`
- `warren_magic_system_full.md`

## Organization Tag Model

KNIHY / KANON

Confidence: `supported`

Core classification:

- `military-unit`: formal army, host, legion, squad, fleet.
- `covert-service`: assassins, spies, secret police, old imperial networks.
- `city-power`: councils, cabals, guilds, noble houses.
- `mercenary-alliance`: contracted forces, expeditionary allies.
- `religious/cult`: gods, temples, Destriants, Mortal Swords, Shield Anvils.
- `ethnic/political-people`: peoples and nations already covered more deeply in `peoples_cultures_canon_bible.md`.

Do not contradict:

- Do not treat every faction as conquest territory.
- Do not make all factions recruitable in one era.
- Do not make secret organizations public UI tabs before the player has discovered them.

---

HRA / ADAPTACE

Every mission and NPC should eventually carry tags:

```json
{
  "orgTags": ["bridgeburners", "onearms_host"],
  "eraTag": "gotm-darujhistan",
  "publicKnowledge": "rumor / known / secret / hidden",
  "hostilityProfile": "ally / enemy / conditional / unknown",
  "doctrine": ["sapper", "covert", "urban"]
}
```

## Bridgeburners

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Bridgeburners appear as the depleted legendary remnant in Onearm's Host; Whiskeyjack's squad drives the first playable military perspective.
- `dhg`: Fiddler is recognized as a Bridgeburner and soldier of Onearm's Host; Kalam carries the burning bridge sigil/debt context.
- `bh`: dead Bridgeburners, Tanno song/possible ascendancy and memories of Blackdog/Pale/Coral deepen the myth.
- `dod`: later soldiers mythologize the Bridgeburners as a nearly impossible standard.

What the books establish:

- They are old campaign survivors, not generic marines.
- They include sappers, mages, assassins, healers, infantry and command personalities.
- Their legend is built through Raraku, Seven Cities, Blackdog, Pale, Darujhistan and Coral.
- Later myth exaggerates and compresses history; a game bible must preserve both history and myth layer.

Organizational behavior:

- Small-unit competence.
- Gallows humor and resistance to authority.
- Dirty solutions over clean battlefield doctrine.
- Extraordinary internal trust, but not naivety.

Do not contradict:

- Do not make them a standard player "faction" that expands by territory.
- Do not give them clean uniforms and generic ranks without individual scars.
- Do not expose ghost/ascendant Bridgeburners in `gotm-darujhistan`.

Unknowns / audit notes:

- Exact old sigil/badge requires targeted visual audit.
- Full roster and casualty table still needed.

---

HRA / ADAPTACE

Suggested systems:

- `Old Campaigners`: morale/stress resistance when outnumbered or undersupplied.
- `Sapper Culture`: explosives, traps, breaching, and blast-risk literacy.
- `Bridgeburner Debt`: old contacts remember them, positively or with fear.
- `Legend Pressure`: later era soldiers get morale boost or intimidation when a true Bridgeburner is present.

Editor tags:

```json
{
  "orgId": "bridgeburners",
  "parentOrg": "onearms_host",
  "doctrine": ["covert", "sapper", "veteran", "improvised"],
  "prototypeEra": "gotm-darujhistan"
}
```

## Onearm's Host

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Dujek Onearm commands the Malazan forces on Genabackis; Onearm's Host is already legendary and strained.
- `gotm`: Pale's fall costs Onearm's Host heavily.
- `dhg`: Fiddler's Bridgeburner identity is linked to Onearm's Host.
- `hoc`, `bh`: later contexts reference Onearm's Host as campaign-scale force and post-Coral legacy.

What the books establish:

- Onearm's Host is broader than the Bridgeburners.
- It has Dujek as major command anchor.
- It is entangled with Laseen, Tayschrenn, Rake, Brood, Darujhistan and the Pannion alliance.
- Dujek's later outlawing/renegade positioning must be era-tagged.

Organizational behavior:

- Veteran army.
- Campaign-hardened.
- Politically endangered.
- Capable of alliance with former enemies under extreme threat.

Do not contradict:

- Do not equate Bridgeburners with all of Onearm's Host.
- Do not present Dujek as a simple rebel in early `gotm` without context.

Unknowns / audit notes:

- Need exact order and status of 2nd/5th Army elements, Pale garrison, Genabackan forces.

---

HRA / ADAPTACE

Suggested systems:

- Campaign-level ally/enemy state rather than direct party roster.
- Dujek command nodes can unlock strategic context, reinforcements or constraints.
- Onearm's Host morale should degrade after Pale and be reframed after outlawing/alliance.

## Malazan Claw

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `gotm`: Surly created the Claw, a power rivalled only by the Emperor; Topper assists Laseen and commands/represents the Claw apparatus.
- `gotm`: Claw agents hunt Pale's wizards and operate through secrecy, Warren travel and imperial access.
- `gotm`: Claw work is suspected around garroting/setup tactics against the Bridgeburners/Sorry situation.
- `bh`: Pearl is Claw; Kalam uses a gesture another Claw would understand; Tavore/Pearl conversations show Claw relevance after `gotm`.
- `dhg`: Heboric explains Claw as Surly's internal secret police/network of spies and assassins, contrasted with Dancer's Talons.

What the books establish:

- The Claw are not just assassins; they are imperial secret police, spies and killers.
- Surly/Laseen is central to their identity.
- They can be used in covert military operations, despite the original internal-police framing.
- Topper and Pearl are important named Claw figures.
- Kalam is not simply "a Claw"; his assassin identity intersects but his Bridgeburner/Seven Cities/emperor-era loyalties complicate him.

Visual description:

- `gotm`: Claw bodyguards appear tall, swathed in black, hands hidden in sleeves, hoods shadowing faces.
- Topper's black attire and sour formality are strong visual notes but need deeper audit before final portrait.

Organizational behavior:

- Secrecy.
- Assassination.
- State surveillance.
- Warren-enabled movement.
- Internal imperial political work.

Do not contradict:

- Do not make the Claw a public military regiment.
- Do not treat every assassin as Claw.
- Do not make Kalam loyal to the Claw as an organization.
- Do not make Claw operations honorable duels.

Unknowns / audit notes:

- Need full Topper, Pearl and Laseen/Claw command audit.
- Need Claw "Hand" structure and rank terminology audit.

---

HRA / ADAPTACE

Suggested systems:

- `Claw Suspicion`: hidden meter in imperial areas.
- `Claw Hand`: enemy squad archetype for coordinated assassins, not random mobs.
- `Internal Police`: Claw can appear as "ally" and "threat" in the same campaign.
- `Counter-Clawcraft`: Kalam can read Claw signs, but this should be rare information.

AI profile:

- Avoid open terrain.
- Use ambush, poisoned blades, hidden approach, warren exits, false evidence.
- Target mages, officers, witnesses and political assets.

## Talon

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `dhg`: Heboric explains that Dancer created the Talons as a covert arm for military campaigns; Surly used the model to create the Claw.
- `dhg`: Talons were external while the Claw were internal; Surly/Laseen's Claws hunted the Talons after the Kellanved/Dancer transition.
- `dhg`: Baudin is identified as Talon-linked and connected to Tavore's hidden protection of Felisin.
- Later texts complicate whether Talons are extinct, hidden, revived or misused by claimants.

What the books establish:

- Talon is Dancer/Cotillion legacy, not Laseen's normal apparatus.
- Talon and Claw are related by model but opposed by history.
- Talons are few/hidden by `dhg`, not an open faction.
- Tavore's use of Talon-linked protection is secret and politically dangerous.

Organizational behavior:

- External covert military arm in origin.
- Hidden survival/revival in later eras.
- Personal loyalties and inherited secrets.

Do not contradict:

- Do not use Talon as just another word for Claw.
- Do not reveal Talon identity early unless the scene supports it.
- Do not make the Talon a public recruitable guild.

Unknowns / audit notes:

- Need full Talon lineage audit: Dancer, Baudin, Tavore, later Talon claims.

---

HRA / ADAPTACE

Suggested systems:

- `Hidden Protector`: Talon NPC may be assigned to protect, not to obey player openly.
- `Old Emperor Network`: story tag for Kellanved/Dancer loyalist residue.
- `Claw-Talon Conflict`: covert rivalry mechanic in imperial storylines.

Use caution:

- In `gotm-darujhistan`, Talon should remain hidden or absent unless framing through later knowledge.
- In `dhg-seven-cities`, Baudin/Tavore/Felisin material can unlock Talon explanations.

## Moranth

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Moranth legions are present around Pale; Black Moranth and transport/war roles appear.
- `gotm`: Moranth are tied to Pale's fall and to Malazan military logistics.
- `bh`: Moranth munitions are repeatedly used for siege/breach/explosive warfare; crates of grenados/sharpers appear in sapper context.
- `bh`: Gold Moranth, Blue Moranth and other color groups appear in later contexts; these need separate audit.

What the books establish:

- Moranth are not simply item vendors. They are a people/military ally with their own armored/segmented presence and color-coded groups.
- Moranth munitions are feared because they break ordinary warfare expectations.
- Malazan sappers depend on Moranth munitions but do not manufacture/own the whole Moranth culture.

Organizational behavior:

- Military alliance/transport/logistics with Malazans in some contexts.
- Munitions supply.
- Aerial/transport role via quorls and Black Moranth in `gotm` context needs deeper audit.

Do not contradict:

- Do not make Moranth munitions infinite.
- Do not make every Moranth identical; color groups matter.
- Do not turn Moranth into comic bomb merchants.

Unknowns / audit notes:

- Need separate Moranth culture/color/munition audit.
- Need munitions taxonomy: sharper, cusser, smoker, cracker, burners/incendiaries, etc.

---

HRA / ADAPTACE

Suggested systems:

- `Munitions Supply`: limited inventory, mission-specific access.
- `Moranth Contract`: access depends on alliance state, not shop purchase.
- `Color Group`: item/transport/mission permissions by Moranth group after audit.
- `Blast Risk`: Moranth munitions always have minimum range, splash and mishandling consequences.

Editor tags:

```json
{
  "orgId": "moranth",
  "subgroups": ["black", "gold", "blue", "needs-audit"],
  "linkedItems": ["moranth_munition_sharper", "moranth_munition_cusser"],
  "doctrine": ["munitions", "transport", "allied-military"]
}
```

## Malazan Sappers

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Fiddler and Hedge are sabotage specialists; Whiskeyjack thinks of them as terrible soldiers but unmatched in sabotage.
- `bh`: Strings/Fiddler, Cuttle and others handle Moranth munitions; soldiers sit away nervously when munitions are unpacked.
- `bh`: siege logic explicitly proposes breaching walls with Moranth munitions and sappers.

What the books establish:

- Sappers are a doctrine/culture within Malazan forces, not a separate nation.
- They combine explosives, breaching, traps, fatalism and practical engineering.
- Other soldiers fear both enemy action and sapper enthusiasm.

Organizational behavior:

- Breach walls.
- Mine intersections.
- Set delayed explosives.
- Carry and improvise with dangerous materials.

Do not contradict:

- Do not make sappers safe artillery units.
- Do not make Fiddler ranged-only; sapper skill is battlefield state, not class weapon.
- Do not ignore friendly-fire and minimum-range risk.

Unknowns / audit notes:

- Need sapper doctrine bible in `warfare_armies_tactics_canon_bible.md`.

---

HRA / ADAPTACE

Suggested systems:

- `Sapper Kit`: finite munitions, fuse tools, breaching tools.
- `Minimum Safe Range`: required for throws.
- `End Of Round Detonation`: delayed bombs as requested for Fiddler.
- `Double Move After Plant`: prototype rule for bomb placement escape.

## T'orrud Cabal

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Baruk is tied to Darujhistan's hidden magical authority; K'rul names Rake as in league with Baruk and the T'orrud Cabal.
- `gotm`: Rake and Baruk discuss Cabal involvement against Raest and the threat of Laseen seeking Vorcan to kill the Cabal.
- `gotm`: Mammot, Derudan and others appear as Cabal-linked figures; spell defenses and high magic protect Darujhistan.
- `bh`: later Cutter references T'orrud Cabal names in Darujhistan context.

What the books establish:

- T'orrud Cabal is a hidden/secret magical power base in Darujhistan.
- It is not the same as the public city council.
- Baruk is central but not the only member.
- The Cabal's power is one reason Laseen may prefer assassination/contract methods.

Organizational behavior:

- Magical defense.
- Hidden rulership/influence.
- Cabal coordination.
- Alliance with Rake under threat conditions.

Do not contradict:

- Do not make Cabal a public mage guild.
- Do not make Baruk a simple merchant/alchemist vendor.
- Do not make every Cabal member equally combat-ready.

Unknowns / audit notes:

- Need full member list and exact spell domains.
- Need difference between T'orrud Cabal, Darujhistan Council and Baruk's private network.

---

HRA / ADAPTACE

Suggested systems:

- `Hidden Rulers`: unlocks only after investigation.
- `Cabal Ward`: city-scale magical defense state.
- `Cabal Vote`: some story decisions require member consensus or split.
- `Mage Target Contract`: Vorcan/Empire assassination branch.

## Darujhistan Council And Noble Houses

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Councilman Turban Orr, Lady Simtal, noble houses and public politics frame the visible civic layer.
- `gotm`: Darujhistan's army is mocked as weak/ornamental compared to serious military forces.
- `gotm`: public council politics intersect with neutrality, empire pressure, assassin contracts and Coll's dispossession.

What the books establish:

- Darujhistan has a public political face that is not the whole city power structure.
- Noble vanity, corruption, fear of empire and social maneuvering all matter.
- Coll, Murillio, Rallick and Kruppe network through this social layer.

Organizational behavior:

- Public votes/proclamations.
- Noble pressure.
- Social access gates.
- Contracts and scandals.

Do not contradict:

- Do not make the Council the true sole authority.
- Do not make noble politics irrelevant to tactical missions.
- Do not turn Coll's restoration into just a side joke.

Unknowns / audit notes:

- Need Darujhistan noble house registry.
- Need Turban Orr / Simtal / D'Arle / Coll lines audited.

---

HRA / ADAPTACE

Suggested systems:

- `Noble Access`: social disguise/standing opens areas.
- `Council Vote Clock`: mission timer for neutrality/surrender/proclamation.
- `Restoration Track`: Coll questline alters city politics.
- `Public vs Hidden Power`: UI should distinguish Council from Cabal/Eel/Guild.

## Darujhistan Assassins' Guild

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `gotm`: Vorcan is Master of Assassins / Guild Master; her mastery is recognized.
- `gotm`: Assassin war begins; outside killers threaten Guild members.
- `gotm`: Rallick Nom operates inside the Guild while serving city/personal loyalties.
- `gotm`: the Malazan Empire seeks to contract Vorcan against Darujhistan's true rulers, with enormous payment and rule/title promises.
- `gotm`: Vorcan is also a High Mage-level threat in later confrontation.

What the books establish:

- The Guild is a major city power, but not the city's true deepest power.
- Vorcan is formidable as both assassin and mage.
- The Guild can be contracted, but contract politics carry huge consequences.
- Rallick's loyalty is not identical to blind Guild obedience.

Organizational behavior:

- Contracts.
- Clan leaders.
- Hidden nests/catacombs.
- Assassin war response.
- Political bargaining with empire.

Do not contradict:

- Do not make Vorcan a low-level guild boss.
- Do not make Rallick a generic Guild minion.
- Do not make contracts consequence-free quest board items.

Unknowns / audit notes:

- Need Guild internal hierarchy audit: Clan Leaders, Ocelot, Vorcan, masks, catacombs.

---

HRA / ADAPTACE

Suggested systems:

- `Contract Ledger`: high-stakes kill contracts change city power map.
- `Guild War`: moving enemy/ally pressure in city districts.
- `Assassin Recognition`: Rallick/Kalam/Vorcan can identify tradecraft.
- `Vorcan Scenario`: boss/conditional ally/high-risk contract actor.

## Eel / Phoenix Inn / Kruppe Network

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Circle Breaker reports to the Eel; Baruk receives messages; Kruppe's network, Rallick, Murillio, Coll, Crokus and the Phoenix Inn circle intersect.
- `gotm`: Kruppe's dream/divination and city web position make him far more than an inn gossip.

What the books establish:

- The Eel is a hidden intelligence/political counter-power in Darujhistan.
- Phoenix Inn/social circle acts as a practical information and relationship hub.
- Kruppe's absurdity masks real influence.

Organizational behavior:

- Rumor.
- Hidden messages.
- Civilian intelligence.
- Soft power against nobles, empire and assassins.

Do not contradict:

- Do not make Kruppe's network a formal guild with uniforms.
- Do not make the Phoenix Inn just a rest UI.
- Do not reveal Eel identity casually.

Unknowns / audit notes:

- Need exact Eel/Circle Breaker/Kruppe network audit.

---

HRA / ADAPTACE

Suggested systems:

- `Rumor Web`: unlocks non-combat solutions.
- `Circle Breaker Drop`: mission message mechanic.
- `Phoenix Inn Hub`: social planning, gossip, contacts, not healing-only rest.
- `Kruppe Interference`: event mutator that appears absurd but changes state.

## Crimson Guard

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Free Cities contract mercenary armies to oppose the Malazan advance, prominently Crimson Guard under Prince K'azz D'Avore.
- `gotm`: Crimson Guard and Brood/Tiste Andii pressure the Malazan 5th Army around Blackdog.
- `dhg`: Fiddler lists K'azz among people with magnetic command quality.
- `bh`, `dod`: later references place Crimson Guard in Genabackan alliance and Blackdog memory.

What the books establish:

- Crimson Guard are major mercenary/political military force, not bandits.
- K'azz D'Avore is a command benchmark.
- Their relationship to Malazans changes with campaign needs and alliances.

Do not contradict:

- Do not make them random mercenary enemies.
- Do not treat them as identical to Brood's Rhivi/Barghast forces.

Unknowns / audit notes:

- Full Crimson Guard lore reaches beyond the ten main books and needs careful scope control.

---

HRA / ADAPTACE

Suggested systems:

- `Mercenary Contract Power`: scenario-level enemy/ally force.
- `Command Aura Benchmark`: K'azz as strategic comparison, not early unit.
- `Blackdog Opposition`: flashback enemy/pressure tag.

## Caladan Brood's Alliance / Rhivi / Barghast / Tiste Andii

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Brood, Tiste Andii, Crimson Guard and Free City forces oppose Malazan advance.
- `dhg`: Kalam recalls Brood, Rake, Rhivi and Crimson Guard opposing imperial conquest.
- `dhg`: Laseen says Dujek's plan required alliance with Darujhistan, Brood, Rhivi, Barghast, Rake and Tiste Andii against the Pannion threat.
- `hoc`, `bh`: later alliance breakup and post-Black Coral settlement references.

What the books establish:

- Brood's alliance is not one faction. It is a pragmatic alignment of powerful peoples and armies.
- Tiste Andii under Rake are distinct from Brood's command sphere but allied in context.
- Rhivi and Barghast are peoples with their own histories and should not be swallowed into "Brood troops."

Do not contradict:

- Do not make Brood command Rake as a subordinate.
- Do not make Rhivi/Barghast generic tribal auxiliaries.
- Do not simplify Genabackan politics into Malazans vs rebels.

Unknowns / audit notes:

- Need separate Brood/Rhivi/Barghast/Tiste Andii organization audits.

---

HRA / ADAPTACE

Suggested systems:

- `Pragmatic Alliance`: faction hostility can change based on larger threat.
- `Pannion Threat Override`: former enemies can become allies under scenario pressure.
- `Alliance Friction`: not all allied forces cooperate smoothly.

## Pannion Domin

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `moi`: Pannion Domin and Pannion Seer are central to the Coral/Pannion War era.
- `hoc`: later summary frames Genabackan alliance forming to deal with the Pannion Domin.

What the books establish:

- Pannion Domin is not first `gotm` prototype content.
- It belongs to `moi-coral`, after Darujhistan.
- It causes former enemies to align pragmatically.

Do not contradict:

- Do not include Pannion forces in first Darujhistan street prototype unless as later campaign preview.

Unknowns / audit notes:

- Need dedicated Pannion/Grey Swords/Capustan/Coral audit.

---

HRA / ADAPTACE

Suggested systems:

- Later campaign enemy organization.
- Enables alliance mechanic between Dujek, Brood, Rake and Darujhistan.

## Bonehunters

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `bh`: Fourteenth Army / Bonehunters emerge after Seven Cities/Raraku/Y'Ghatan pressures.
- `bh`: Bonehunters' badge echoes old Bridgeburner symbolism but is not identical.
- `dod`, `tcg`: Bonehunters become the late-series army of Tavore's endgame.

What the books establish:

- Bonehunters are later than the `gotm` prototype.
- They inherit and respond to Bridgeburner legend but are not the same unit.
- Tavore's opacity and command style are central.

Do not contradict:

- Do not give early Bridgeburners Bonehunter badges.
- Do not use Bonehunter command systems in first Darujhistan prototype.

Unknowns / audit notes:

- Need Bonehunters dedicated bible after `dhg/hoc/bh` timeline.

---

HRA / ADAPTACE

Suggested systems:

- Later campaign army layer.
- `Bridgeburner Legacy Pressure`: Bonehunter morale/identity mechanic.
- Tavore command opacity as strategic UI uncertainty.

## First Prototype Organization Scope

HRA / ADAPTACE

Allowed in `gotm-darujhistan` prototype:

- Bridgeburners
- Onearm's Host
- Malazan Claw as hidden/hostile/imperial pressure
- Moranth via transport/munitions context
- Malazan sappers
- T'orrud Cabal
- Darujhistan Council/nobles
- Assassins' Guild
- Eel/Phoenix Inn network
- Rake/Tiste Andii as scenario pressure

Locked or mostly hidden:

- Talon, except as later audit/hidden imperial history.
- Bonehunters.
- Pannion Domin.
- full Tanno/Bridgeburner ascendancy.
- late Claw/Talon revenge arcs.

Prototype faction graph:

```json
{
  "bridgeburners": {
    "publicAllegiance": "Malazan Empire / Onearm's Host",
    "truePressure": ["Dujek", "old emperor-era loyalties", "Laseen distrust"]
  },
  "claw": {
    "publicAllegiance": "Laseen",
    "role": "secret police / assassins / spies"
  },
  "torrud_cabal": {
    "publicAllegiance": "hidden Darujhistan power",
    "role": "magical defense / true rulers"
  },
  "assassins_guild": {
    "publicAllegiance": "contractual",
    "role": "city assassination power"
  },
  "eel_network": {
    "publicAllegiance": "hidden civic counterpower",
    "role": "rumor / intelligence / intervention"
  }
}
```

## Next Audit Tasks

1. `warfare_armies_tactics_canon_bible.md`:
   Clawcraft, Taloncraft, sappercraft, Moranth munitions, sieges, urban assassination.
2. `visual_do_not_break_bible.md`:
   organizational insignia, uniforms, badges, color rules, forbidden visual conflations.
3. Dedicated audits:
   Claw/Topper/Pearl, Talon/Baudin/Tavore, Moranth colors/munitions, T'orrud Cabal member list, Assassins' Guild hierarchy.
4. Structured registry:
   create `organization_registry_seed.json` only after at least one more audit pass.
