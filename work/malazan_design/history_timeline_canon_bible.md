# History Timeline Canon Bible - Canon First

Canon-facing timeline spine for the Malazan RPG bible.

Status: bounded chronology with a scene-checked dated spine. Historical-evidence categories and people/culture boundaries are closed at bounded scope in [Peoples, Cultures, Species and Historical Memory - Canon Closure](peoples_cultures_history_canon_closure.md); scene-audited cross-domain chronology remains in the [relationship spine](peoples_places_languages_history_relationship_bible.md). Exact Elder chronology and full character routes remain separate later audits. "Bounded" does not mean that every remembered age has a reliable calendar.

Purpose:

- keep book-era states separated
- prevent later spoilers, deaths, ascendance states and power reveals from leaking into early missions
- give every character, faction, place, item and mechanic a time context
- establish what can be safely shown in a first `gotm` / Darujhistan prototype

Rule:

- Above each separator is book/canon material and confidence tagging.
- Below each separator is game adaptation.
- Use exact years only when directly supported by checked text.
- If order is clear but exact date is not, use relative era tags.
- If order is still uncertain, mark `needs-audit`.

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

Related files:

- `BIBLE_INDEX.md`
- `character_canon_bible_bridgeburners.md`
- `character_canon_bible_gardens_of_the_moon.md`
- `places_geography_canon_bible.md`
- `peoples_cultures_canon_bible.md`
- `gods_ascendants_deck_canon_bible.md`

## Timeline Confidence Model

KNIHY / KANON

Confidence tags:

- `dated-explicit`: a checked text gives a year or direct day/month relation.
- `relative-explicit`: checked text gives before/after relation but not exact year.
- `supported`: repeated checked contexts align, but exact sequence may need tighter audit.
- `inferred`: cautious ordering based on surrounding context.
- `needs-audit`: do not build final missions from this without targeted check.

Era tags for design:

- `ancient`: Elder/Jaghut/Imass/K'Chain/Tiste scale, not playable ordinary history.
- `empire-rise`: Kellanved/Dancer/Laseen transition and early Malazan expansion.
- `pre-gotm-bridgeburner`: Raraku, Seven Cities conquest, Black Dog, Mott, campaigns before Pale.
- `gotm-pale`: Siege and fall of Pale.
- `gotm-darujhistan`: first playable city prototype era.
- `dhg-seven-cities`: Chain of Dogs / Whirlwind / Sha'ik era.
- `moi-coral`: Pannion War / Coral / Bridgeburner fall.
- `bh-post-raraku`: after Sha'ik's execution and the Raraku transformation.
- `late-series`: `tth`, `dod`, `tcg` consequences and endgame states.

Do not contradict:

- Do not merge all books into one present tense.
- Do not give characters late-series powers in early missions.
- Do not show dead/ascendant/retired states before the timeline allows them.

---

HRA / ADAPTACE

Every entity sheet should eventually include:

```json
{
  "eraAvailability": ["gotm-darujhistan"],
  "spoilerLock": "hide late-series status",
  "canonicalState": "mortal / dead / retired / ascendant / possessed / unknown",
  "mechanicUnlocksByEra": {}
}
```

## Ancient And Elder History Spine

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `moi`: opening materials and later passages place Elder/Jaghut/Imass conflicts far before Burn's Sleep.
- `gotm`: Raest's memory establishes Jaghut Tyrant domination, conflict with other Jaghut and the Imass, and imprisonment.
- `gotm`: Raest's release shows Omtose Phellack/Jaghut power colliding with draconic/Tiste Andii forces.
- `dod` and later books deepen Onos T'oolan / First Sword and T'lan Imass histories; those details are late-series and must be era-tagged.

What the books establish:

- Jaghut wars, Imass rituals and elder races are not normal history for mortal NPCs.
- Raest belongs to the Jaghut Tyrant layer: ancient domination and imprisonment.
- Tool / Onos T'oolan belongs to T'lan Imass ancient-war context and later First Sword context.
- Tiste Andii / Anomander Rake are ancient enough that first-book characters often know only legend, rumor or partial history.

Timeline notes:

- The Elder Age precedes Burn's Sleep by vast spans.
- Exact order of all Elder events needs dedicated elder-history audit.
- For the first campaign, this layer appears as ruins, barrows, Azath/Finnest implications, Tool, Rake, Raest and old warrens.

Do not contradict:

- Do not write ancient history as if every Darujhistan citizen understands it.
- Do not make Tool, Raest or Rake ordinary "high-level" units.
- Do not expose late-series Imass revelations in `gotm` UI.

Unknowns / audit notes:

- Need separate `ancient_history_elder_races_canon_bible.md`.
- Need dedicated order for Jaghut, Imass, Tiste, K'Chain and Azath events.

---

HRA / ADAPTACE

Usage:

- Ancient history is environmental and scenario-level in the first prototype.
- First campaign mechanics can use "ancient pressure" rather than lore dumps:
  - sealed barrow
  - dead warren residue
  - impossible cold
  - Azath/Finnest objective
  - Tool refusing to explain more than needed

Unlock policy:

- `gotm-darujhistan`: show fragments.
- `moi-coral`: expand Tiste Andii, Silverfox, Imass stakes.
- `late-series`: allow deeper Onos T'oolan / Imass tragedy only after the player has earned that context.

## Empire Rise And Kellanved Transition

KNIHY / KANON

Confidence: `dated-explicit`

Primary book context:

- `gotm`: opening date gives 1154 Burn's Sleep, 96th Year of the Malazan Empire and the last year of Emperor Kellanved's reign.
- `gotm`: later opening materials place 1161 Burn's Sleep as the 103rd Year of the Empire and 7th Year of Empress Laseen.
- `dhg`: early date material references the 9th and 10th years of Empress Laseen's rule around the Seven Cities crisis.

What the books establish:

- Kellanved's last year precedes `gotm` main action by years.
- Laseen's rule is already established by the Siege of Pale and Darujhistan operation.
- Many Bridgeburner loyalties look backward to Kellanved/Dassem/Dujek/Whiskeyjack rather than to Laseen personally.

Timeline notes:

- 1154 Burn's Sleep: last year of Kellanved's reign.
- 1161 Burn's Sleep: 7th year of Empress Laseen.
- 1163 Burn's Sleep: `gotm` main Pale/Darujhistan era.

Do not contradict:

- Do not make Kellanved Emperor in the active `gotm` campaign.
- Do not write Kalam's loyalty as loyalty to Laseen.
- Do not make Laseen's relationship with Bridgeburners clean or trusted.

Unknowns / audit notes:

- Need full Kellanved/Dancer/Talon/Claw/Laseen transition audit.
- Need Dassem Ultor timeline audit before using Dessembrae/god material.

---

HRA / ADAPTACE

Campaign use:

- Early UI can include imperial chain-of-command but should let Bridgeburner dialogue show distrust.
- "Old Empire" can be a loyalty/faction tag distinct from "Laseen's Empire."
- Kalam, Quick Ben, Whiskeyjack and Dujek should react differently to imperial orders than fresh soldiers.

## Pre-GotM Bridgeburner Formation And Raraku

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `dhg`: Kalam's Seven Cities material and Bridgeburner debts preserve older Raraku/Seven Cities context.
- `bh`: Kalam reflects on Raraku, a Spiritwalker's blessing, possible Bridgeburner ascendancy and unseen guardians.
- `dod`: later soldier talk mythologizes Bridgeburners as having conquered Seven Cities before later Genabackan legends.

What the books establish:

- Raraku is not merely a place they crossed; it is bound to Bridgeburner identity and myth.
- Seven Cities is part of the unit's old history.
- The Tanno Spiritwalker song/blessing belongs to the later understanding of Bridgeburner mythic status and should not be casually exposed in early `gotm`.

Timeline notes:

- `pre-gotm-bridgeburner`: Bridgeburner formation and Raraku/Seven Cities campaign belong before Pale and Darujhistan.
- Exact Raraku sequence, naming moment and song timeline need targeted audit.

Do not contradict:

- Do not make the Bridgeburners first become important at Pale.
- Do not reveal collective ascendancy in a first mission as settled fact.
- Do not treat Raraku as only desert scenery.

Unknowns / audit notes:

- Need exact Bridgeburner naming audit.
- Need Tanno song timing and effects audit.
- Need Seven Cities conquest chronology.

---

HRA / ADAPTACE

Usage:

- In first prototype, expose Raraku through veteran barks, not exposition:
  - Fiddler/Kalam references.
  - Whiskeyjack silence around old campaigns.
  - "Old Campaigners" passive.
- Save Tanno/ascendancy as late unlock or mystery.

Mechanic locks:

- `Old Campaigners`: available.
- `Ghost Bridgeburners`: locked until `bh-post-raraku` or later.
- `Ascendant Company`: locked until deep story audit.

## Black Dog, Mott And Genabackan Campaigns

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: Blackdog Forest campaign context frames Malazan 5th Army, Brood, Crimson Guard and Moon's Spawn pressures.
- `dhg`: Kalam remembers Blackdog as mosquitoes, leeches, snakes, blood-sucking lizards, supply lines cut and Moranth withdrawal.
- `bh`: dead Bridgeburner names include losses at Blackdog Forest and Mott Wood.
- `dod`: soldiers talk about Blackdog as inherited scar; later myth says Bridgeburners won the Blackdog Campaign and became a standard no one can match.

What the books establish:

- Black Dog is a traumatic campaign, not just a battle.
- The environment itself matters: swamp/forest, insects, poison, disease, supply collapse.
- Mott, Crimson Guard, Brood and Free City forces are part of Bridgeburner/Genabackan memory.
- Later soldiers mythologize Blackdog, which may simplify or exaggerate what happened.

Timeline notes:

- Blackdog and Mott precede the `gotm` Darujhistan operation.
- The campaign is part of the pre-Pale attrition that leaves the Bridgeburners depleted.
- Exact sequence of Blackdog, Mott, Nathilog, One Eye Cat and related city campaigns needs audit.

Do not contradict:

- Do not portray Blackdog as clean battlefield heroics.
- Do not make later soldier myth identical to objective history without noting myth layer.
- Do not ignore Moranth supply/withdrawal pressure.

Unknowns / audit notes:

- Need `warfare_armies_tactics_canon_bible.md` for Blackdog operations.
- Need list of confirmed dead/lost Bridgeburners by place.

---

HRA / ADAPTACE

Usage:

- Blackdog should influence veteran traits:
  - swamp survival
  - disease/insect/hazard resistance
  - supply anxiety
  - distrust of clean plans
- If used as flashback level:
  - visibility low
  - supply attrition
  - nonhuman environmental pressure
  - objectives: survive, extract, sabotage, carry wounded

## 1163 Burn's Sleep: Siege And Fall Of Pale

KNIHY / KANON

Confidence: `dated-explicit`

Primary book context:

- `gotm`: text gives 1163 Burn's Sleep for the end of the Siege of Pale.
- `gotm`: the war has reached its twelfth year in relevant opening material.
- `gotm`: Pale's fall destroys much of Onearm's Host and the 2nd Army wizard cadre; Tattersail survives amid empty armor and burnt remains.
- `gotm`: Whiskeyjack's squad is reduced; he says he has seven left after starting with fifteen that morning.
- `bh`: later Quick Ben/Kalam memory frames Pale as collapsing earth and raining rocks rather than a simple heroic fight.
- `moi`: later characters continue to frame Pale as one of Malazan history's great disasters.

What the books establish:

- Pale is a catastrophe, not a victory screen.
- The Bridgeburners are suspected of being deliberately placed in lethal conditions.
- Tattersail's survivor guilt starts here.
- Quick Ben, Kalam, Whiskeyjack, Sorry and the Bridgeburner remnants are immediately entangled with Hairlock, Paran and Lorn's larger game.

Timeline notes:

- 1163 Burn's Sleep: Pale falls.
- Immediately after Pale: Darujhistan becomes the next major imperial objective.
- Bridgeburner infiltration of Darujhistan follows Pale.

Do not contradict:

- Do not open with a triumphant clean imperial victory.
- Do not show the Bridgeburners as full-strength after Pale.
- Do not make Tattersail emotionally untouched.
- Do not make Tayschrenn/imperial command uncomplicated in Bridgeburner dialogue.

Unknowns / audit notes:

- Need exact Pale sequence: Moon's Spawn assault, tunnels, cadre deaths, Hairlock transfer, Paran arrival.
- Need Pale map/visual bible.

---

HRA / ADAPTACE

Prototype implications:

- Pale is ideal tutorial backstory/cinematic, not necessarily playable first.
- If playable:
  - objective is survival/extraction, not conquest.
  - player sees broken chain-of-command.
  - magic is terrifying and battlefield-scale.
  - Bridgeburners are already depleted.

Unlocks after Pale:

- Whiskeyjack command trauma.
- Tattersail Deck/mage survivor arc.
- Quick Ben secrecy.
- Sorry suspicion.
- Darujhistan covert mission.

## 1163 Burn's Sleep: Darujhistan Operation

KNIHY / KANON

Confidence: `dated-explicit`

Primary book context:

- `gotm`: Darujhistan operation follows Pale; the city is the next imperial target.
- `gotm`: Darujhistan is last Free City on Genabackis and heavily tied to wealth, gas, noble politics, assassins, council, mages and hidden powers.
- `gotm`: Moon's Spawn, Rake, T'orrud Cabal, Baruk, Kruppe/Eel, Crokus/Oponn, Sorry/Cotillion and Raest all converge around the city.
- `dhg`: later references confirm Lorn dies in Darujhistan, Dujek turns renegade and the Bridgeburners are lost to imperial plans.

What the books establish:

- Darujhistan is a convergence point, not simply an objective on a map.
- The imperial plan is compromised by gods, Ascendants, local powers, Rake, Raest and internal imperial mistrust.
- Lorn, Tool and Raest form a separate high-risk thread from the Bridgeburner sabotage thread.
- Crokus, Kruppe, Rallick, Murillio, Coll and city factions provide civilian/local stakes.

Timeline notes:

- `gotm-darujhistan` occurs after Pale in 1163 Burn's Sleep.
- The Gedderone Fete, Darujhistan covert work, Raest release and Lorn's death belong to this first campaign scope.
- The exact day-by-day Darujhistan chronology still needs an encounter timeline.

Do not contradict:

- Do not treat Darujhistan as conquered in the prototype.
- Do not make Lorn alive after her `gotm` death unless using earlier mission era.
- Do not put later Cutter identity into early Crokus scenes.
- Do not make Raest a normal enemy.

Unknowns / audit notes:

- Need Darujhistan day-by-day mission board.
- Need assassination war timeline.
- Need Raest/Finnest/Azath sequence audit.

---

HRA / ADAPTACE

First prototype recommended era:

```json
{
  "campaignEra": "gotm-darujhistan",
  "allowedPlayableCore": ["Whiskeyjack", "Kalam", "Fiddler", "Quick Ben/Test Ben"],
  "allowedNPCs": ["Kruppe", "Crokus", "Rallick", "Murillio", "Coll", "Baruk", "Tattersail", "Lorn", "Tool"],
  "scenarioPowers": ["Anomander Rake", "Raest", "Oponn", "Shadowthrone", "Cotillion"],
  "locked": ["Ghost Bridgeburners", "Cutter identity", "post-Coral Whiskeyjack state", "late Quick Ben reveals"]
}
```

Mission types:

- Bridgeburner infiltration.
- City rumor/social route.
- Assassin-guild pressure.
- Raest containment scenario.
- Moon's Spawn pressure clock.
- Divine chance/possession complications.

## 1164 Burn's Sleep / Seven Cities Crisis

KNIHY / KANON

Confidence: `dated-explicit`

Primary book context:

- `dhg`: opening materials place Seven Cities crisis around the 9th/10th year of Empress Laseen and the Year of Dryjhna.
- `dhg`: Year of Dryjhna, Whirlwind, Sha'ik and Chain of Dogs frame the Seven Cities arc.
- `bh`: prologue gives 1164 Burn's Sleep and counts days since Sha'ik's execution in Raraku.
- `bh`: later references show Chain of Dogs has become cult/myth/political weapon.

What the books establish:

- Seven Cities cannot be treated as merely "after Darujhistan"; it is a major separate historical wound.
- Chain of Dogs becomes mythic, religious and politically manipulated after the fact.
- Raraku changes by `bh`; the desert/sea transformation and Sha'ik aftermath matter.
- Kalam, Fiddler/Strings, Apsalar/Crokus, Mappo/Icarium, Coltaine/Duiker and Tavore/Bonehunters require era separation.

Timeline notes:

- `dhg-seven-cities`: Whirlwind/Chain of Dogs/Sha'ik.
- `bh-post-raraku`: after Sha'ik's execution; exact `bh` prologue day count is explicit.
- 1164 Burn's Sleep is a firm post-Sha'ik/Bonehunters anchor.

Do not contradict:

- Do not put Chain of Dogs aftermath into `gotm` Darujhistan.
- Do not use Apsalar/Cutter later relationship states for early Sorry/Crokus.
- Do not make Raraku's later sea state present in earlier Raraku references.

Unknowns / audit notes:

- Need full `dhg` timeline: Hissar, Chain of Dogs route, Aren, Sha'ik, Kalam/Laseen, Apsalar/Crokus.
- Need `hoc` timing bridge.

---

HRA / ADAPTACE

Usage:

- Seven Cities should be a later campaign or major expansion, not folded into Darujhistan.
- In early prototype, mention only through Kalam/Fiddler history, not full historical UI.

Mechanic unlocks:

- `Chain Witness`: Duiker/Coltaine campaign systems, later.
- `Whirlwind Faction`: Seven Cities strategic layer, later.
- `Raraku Sea`: only in post-transformation era.

## Memories Of Ice / Coral / Fall Of The Bridgeburners

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `moi`: opening materials place the book two months after the Darujhistan Fete and in the 4th Year of the Pannion Domin.
- `moi`: Bridgeburners operate through the Pannion War and Coral.
- `bh`: Quick Ben and Kalam recall Coral; Whiskeyjack dies when his leg gives out, and Mallet's guilt persists.
- `bh`: Paran calls dead Bridgeburners and names deaths at Coral, Pale, Blackdog Forest, Mott Wood and other places.
- `dod`: later soldier talk explicitly mythologizes Black Coral as where the Bridgeburners died, while noting not every named survivor died there.

What the books establish:

- Coral/Black Coral is the major terminal Bridgeburner event, but not every Bridgeburner dies there.
- Whiskeyjack's death is bound to the unresolved leg injury.
- The Bridgeburner myth expands after Coral into dead/ghost/ascendant implications.
- Survivors and dead must be tracked separately.

Timeline notes:

- `moi-coral` follows `gotm-darujhistan`.
- Coral follows Pannion campaign developments, not immediate next day from Darujhistan.
- The Bridgeburner "fall" is an era transition: living squad -> survivors/dead/ghost myth.

Do not contradict:

- Do not use dead Hedge/ghost Bridgeburners in `gotm`.
- Do not mark Quick Ben dead at Coral.
- Do not ignore Mallet's guilt or Whiskeyjack's leg.
- Do not treat "Bridgeburners died at Coral" as literally every named Bridgeburner.

Unknowns / audit notes:

- Need exact Coral casualty list.
- Need Whiskeyjack leg injury timeline from Darujhistan to Coral.
- Need survivor state table: Picker, Blend, Antsy, Mallet, Quick Ben, Fiddler, Hedge, etc.

---

HRA / ADAPTACE

Usage:

- Coral is not first prototype content unless used as far-future locked campaign.
- It should change available character states:
  - Whiskeyjack: dead after Coral.
  - Hedge: ghost/dead-sapper era opens.
  - Bridgeburner ghost host: locked until Paran/dead context.
  - Fiddler/Strings: late veteran command burden deepens.

Mechanic gates:

- `Ghost Bridgeburners`: unlocked after Coral and Paran context.
- `Ascendant Echo`: late/uncertain, requires Tanno/Paran audit.
- `K'rul's Bar Survivors`: `bh/tth` survivor era.

## Bonehunters / Post-Raraku / Late-Series State Changes

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `bh`: 1164 Burn's Sleep prologue and post-Sha'ik day counts provide firm late anchor.
- `bh`: Fiddler/Strings, Quick Ben and Kalam operate in Bonehunters-era contexts.
- `bh`: Bridgeburner ghosts/ascendancy references and Paran's dead Bridgeburner summons deepen the post-Coral state.
- `tth`, `dod`, `tcg`: later consequences for Darujhistan, K'rul's Bar, Andii, gods, Crippled God, Bonehunters and endgame characters.

What the books establish:

- Characters change identity across books:
  - Crokus -> Cutter and possibly back toward Crokus later.
  - Sorry -> Apsalar after possession context.
  - Fiddler -> Strings as army identity, though Fiddler remains his deeper old name.
  - Quick Ben reveals more hidden layers over time.
  - Bridgeburners become partly dead/survivor/mythic.
- Political myths harden after events: Chain of Dogs, Black Coral, Bridgeburners, Coltaine, Tavore.

Timeline notes:

- `bh-post-raraku` is not compatible with first-book UI unless explicitly framed as flash-forward/lore unlock.
- `late-series` must be its own state for character sheets.

Do not contradict:

- Do not show late-series identity names in early scenes unless a narrator deliberately frames it from later.
- Do not use post-Coral ability sets for pre-Coral characters.
- Do not flatten "known later" into "known now."

Unknowns / audit notes:

- Need complete all-series character state table.
- Need spoiler policy: what UI hides until story reveals it.
- Formal book-spine spoiler filtering now lives in `spoiler_era_policy_bible.md`.

---

HRA / ADAPTACE

Design policy:

- Every character can have multiple sheets by era.
- Character IDs stay stable; display names and available mechanics change.

Example:

```json
{
  "characterId": "crokus_younghand",
  "states": {
    "gotm-darujhistan": {
      "displayName": "Crokus Younghand",
      "role": "young thief / Coin Bearer",
      "lockedKnowledge": ["Cutter identity"]
    },
    "late-series": {
      "displayName": "Cutter / Crokus",
      "role": "hardened survivor / returning Daru figure",
      "requiresAudit": true
    }
  }
}
```

## First Prototype Canon Window

KNIHY / KANON

Confidence: `supported`

Safe first prototype window:

- After the fall of Pale.
- During the Darujhistan operation.
- Before Coral.
- Before Chain of Dogs aftermath becomes known.
- Before Bridgeburner ghost/ascendant status is explicit.

Allowed canon facts in player-facing UI:

- Pale was disastrous.
- Bridgeburners are depleted veterans.
- Darujhistan is next imperial objective.
- Whiskeyjack leads the squad.
- Kalam is an old Bridgeburner assassin with Seven Cities identity.
- Quick Ben is dangerous and secretive, but not fully revealed.
- Fiddler is a male sapper veteran.
- Sorry is suspicious/uncanny if included.
- Rake/Moon's Spawn are active scenario pressure.
- Raest is an ancient threat, not a normal unit.

Locked or hidden:

- Whiskeyjack's Coral death.
- Hedge's ghost/dead state.
- Tanno song / collective ascendancy as explicit fact.
- Cutter identity.
- late Quick Ben soul/hidden-layer reveals.
- Tavore/Bonehunters-era outcomes.
- Chain of Dogs myth aftermath.

---

HRA / ADAPTACE

Prototype campaign metadata:

```json
{
  "prototypeCanonWindow": "gotm-darujhistan",
  "startsAfter": ["fall_of_pale"],
  "endsBefore": ["coral_bridgeburner_fall", "chain_of_dogs_aftermath", "bonehunters_post_raraku"],
  "spoilerPolicy": "hide future states unless unlocked as prophecy/dream/fate fragment"
}
```

Recommended systems:

- Era filter in editor.
- Character state dropdown by book/era.
- Ability unlocks tied to era, not only level.
- Dialogue flags for "what this character knows now."
- Scenario-tier table separate from mortal tactical stats.

## Timeline Table - First Pass

KNIHY / KANON

| Order | Era tag | Canon event/state | Confidence | Checked anchors | Design lock |
| ---: | --- | --- | --- | --- | --- |
| 1 | `ancient` | Jaghut/Imass/Elder histories; Raest's ancient domination and imprisonment | `supported` | `gotm`, `moi`, later books | fragment only in first campaign |
| 2 | `empire-rise` | 1154 Burn's Sleep, last year of Kellanved's reign | `dated-explicit` | `gotm` opening date | Kellanved not active emperor in prototype |
| 3 | `empire-rise` | 1161 Burn's Sleep, 7th year of Empress Laseen | `dated-explicit` | `gotm` opening date material | Laseen era established |
| 4 | `pre-gotm-bridgeburner` | Raraku/Seven Cities/Bridgeburner formation myth | `supported` | `dhg`, `bh`, `dod` | mention as veteran past only |
| 5 | `pre-gotm-bridgeburner` | Blackdog/Mott/Genabackan attrition | `supported` | `gotm`, `dhg`, `bh`, `dod` | old campaign scars |
| 6 | `gotm-pale` | 1163 Burn's Sleep, Siege of Pale ends | `dated-explicit` | `gotm` | disaster, not clean victory |
| 7 | `gotm-darujhistan` | Darujhistan covert operation, Raest/Lorn/Rake/Oponn convergence | `supported` | `gotm`, later references | first prototype window |
| 8 | `dhg-seven-cities` | Year of Dryjhna / Chain of Dogs / Whirlwind | `supported` | `dhg`, `bh` | later campaign |
| 9 | `moi-coral` | Pannion War / Coral / fall of Bridgeburners | `supported` | `moi`, `bh`, `dod` | future lock |
| 10 | `bh-post-raraku` | 1164 Burn's Sleep after Sha'ik's execution; Bonehunters era | `dated-explicit` | `bh` | late unlock |
| 11 | `late-series` | K'rul's Bar survivors, TTH/DOD/TCG state changes | `needs-audit` | later corpus | separate docs needed |

---

HRA / ADAPTACE

Editor rule:

- Mission, character and item entries should require an `eraTag`.
- If no `eraTag` is provided, treat it as invalid data.
- Art direction should also be era-tagged: Fiddler in `gotm`, Fiddler/Strings in `bh`, and late Fiddler are not the same portrait problem.

## Next Audit Tasks

1. Build `organizations_military_units_canon_bible.md`:
   Bridgeburners, Onearm's Host, Claw/Talon, Moranth, Crimson Guard, T'orrud Cabal, Assassin Guild, Bonehunters.
2. Build `warfare_armies_tactics_canon_bible.md`:
   Pale, Blackdog, Moranth munitions, warrens in war, sappers, sieges, urban assassination.
3. Build `visual_do_not_break_bible.md`:
   era-locked character visuals and forbidden contradictions.
4. Create `character_state_registry_seed.json` only after more audit:
   each character with `eraTag`, state, spoiler lock, allowed skills and visual notes.
5. Deep timeline audits: exact Darujhistan day sequence, exact Coral casualty list, and exact Chain of Dogs route and dates.

## Scene-Checked Dated Spine And Historiography Pass

KNIHY / KANON

Status: `bounded-scene-audited`, 2026-10-09. This pass closes the dates and relative transitions below, not a universal year-by-year chronology.

| Historical claim | Direct anchor | Witness / evidence kind | Confidence | Safe from | What remains unknown |
|---|---|---|---|---|---|
| Kellanved's last regnal year is labelled 1154 Burn's Sleep and the Empire's 96th year. | [GotM p0003](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0003.txt) | chapter heading followed by young Paran's viewpoint | `dated-explicit` | `gotm_prologue` | The heading fixes the regnal frame, not the exact day or complete mechanics of the succession. |
| The Itko Kan opening is labelled 1161 Burn's Sleep, 103rd year of the Empire and seventh year of Laseen. | [GotM p0011](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0011.txt) | chapter heading; civilian and fishergirl scene | `dated-explicit` | `gotm_ch1` | The label does not prove that every later GotM scene occurs in the same season. |
| Pale's late-winter losses are recorded in 1163 Burn's Sleep. | [GotM p0085](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0085.txt) | Tattersail's aftermath viewpoint plus imagined army-list notation | `dated-explicit` for year; `perspective-filtered` for institutional forgetting | `gotm_pale` | Exact casualty accounting and all responsibility remain contested in-scene. |
| The Gadrobi/Jaghut-barrow movement is still 1163, with parallel T'lan Imass and local calendar labels. | [GotM p0439](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0439.txt) | chapter heading and Lorn viewpoint | `dated-explicit` | `gotm_darujhistan` | Calendar equivalence is given for this moment only; do not extrapolate a complete conversion table. |
| The approach of the Year of Dryjhna is understood in Seven Cities as a prophesied rebellion window after Lorn's death and Dujek's outlawing. | [DHG p0029](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0029.txt) | Duiker explaining political chronology | `relative-explicit`, `witness-attributed` | `dhg` | Duiker is informed but not omniscient; prophecy, propaganda and causation are not interchangeable. |
| A named Jaghut War is placed 298,665 years before Burn's Sleep. | [MoI p0003](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0003.txt) | prologue heading plus attributed historical epigraph | `dated-explicit-with-historiographic-caution` | `moi` | One extremely old date does not make all Elder events mutually orderable; the source tradition itself is part of the fiction. |
| Kellanved and Dancer's survival/ascension is reconstructed from the arrival of Shadow and its two Ascendants. | [DHG p0170](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0170.txt) | Fiddler, Crokus and Apsalar reasoning from remembered events | `scene-audited-in-world-conclusion` | `dhg_p0170` | The speakers establish identity and sequence for the reader, but their psychological account of motives remains interpretation. |

### How historical truth is carried

- **Headings and calendar captions** are the strongest dating layer, but they date the attached scene, not an entire campaign by implication.
- **Duiker, Heboric, Tool, Kallor and other long-memory witnesses** give indispensable evidence filtered by allegiance, trauma, incompleteness and rhetorical purpose.
- **Epigraphs, chronicles and legends** are authored objects. They may preserve a date or name while still framing causes politically or poetically.
- **Landscape and remains** prove that something happened more readily than they prove who was justified. Ice-scoured land, barrows, ruined cities, mass graves and abandoned fortifications are evidence, not neutral narrators.
- **Ascendant memory** is not automatically perfect memory. Longevity can preserve grievance and still distort sequence, motive or scale.

### Fan-facing era synthesis

The series should be read as overlapping historical clocks rather than a single clean annal. Mortal imperial dating gives the sharpest near-term spine: Kellanved's last labelled regnal year, Laseen's seventh year, Pale in 1163 and the Seven Cities crisis that follows. Beneath it sit campaign memories—Raraku, Mott, Blackdog and the Bridgeburner legend—whose order is often clearer than their dates. Elder history is deeper again: the text can pin a named Jaghut War hundreds of millennia before Burn's Sleep while leaving the relative order of other Jaghut, Imass, K'Chain and Tiste events disputed. A production timeline must therefore show confidence and source type, not conceal uncertainty behind false precision.

---

HRA / ADAPTACE

- Store `calendarAnchor`, `relativeEra`, `evidenceKind`, `witness`, `confidence` and `spoilerGate` separately.
- A mission may use an exact year only from a dated anchor. A remembered campaign without one receives a relative-era label.
- Conflicting accounts should unlock as attributed codex testimony; the UI must not silently choose one as omniscient truth.
- Elder flashbacks require an explicit source card naming who remembers, records or narrates them.

### Closure boundary after this pass

Closed: the seven anchored propositions above, their spoiler gates and the distinction between date, remembered order and interpretation.

Open: a full Kellanved/Dancer/Laseen transition dossier; exact Bridgeburner Raraku formation; Blackdog/Mott/Nathilog ordering; the Raest/Finnest/Azath sequence; day-level Chain of Dogs and Coral chronologies; and a cross-checked Elder-event graph. None may be labelled complete merely because it appears in the broad table.

## Elder Chronology Axis: Jaghut War, Fall, Kallor And Long Consequences

KNIHY / KANON

Status: `closed-bounded-axis`, 2026-10-09. This is one source-checked path through Elder history, not a claim that all Elder events share a complete calendar.

| Order | Event | Observation / source kind | Dispute or perspective | Confidence | Spoiler gate | Unknown |
|---|---|---|---|---|---|---|
| 1 | The 33rd Jaghut War is captioned 298,665 years before Burn's Sleep. Pran Chole anticipates the Gathering and the Ritual of Tellann while Kilava refuses it. | [MoI pp0003, 0014](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0003.txt); prologue narration and dialogue | The date is explicit for this war/scene; it does not date every Jaghut war or the entire Ritual process. | `dated-explicit` | `moi_prologue` | Exact interval between the conversation, full Gathering and completion of the Ritual. |
| 2 | The Fall precedes the `Time of Dying` scene by three years; the scene itself is captioned 736 years before Burn's Sleep. The foreign god descends in pieces and devastates Korelri. | [MoI pp0014-0016](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0014.txt); caption plus K'rul-centred narration | Deriving an arithmetical Fall date is possible, but the safer production label is the text's own `three years after the Fall`. | `dated-relative-explicit` | `moi_prologue` | Exact duration of summoning, descent and continent-wide fires. |
| 3 | K'rul explains that desperate summoners opened a path to an alien realm to draw the curious god down as a weapon against Kallor. | [MoI p0016](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0016.txt); close K'rul narration | K'rul did not witness every summoner decision on-page; motive is highly privileged narration but still presented through him. | `scene-audited-supported` | `moi_prologue` | Names and internal politics of the Circle, and whether every participant shared the same aim. |
| 4 | K'rul, Draconus and the Sister of Cold Nights converge to end Kallor's rule; Kallor has already incinerated his subjects and trades three curses with them. | [MoI pp0017-0021](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0017.txt); witnessed confrontation | Kallor blames the Elder Gods; the three judge Kallor. The scene proves competing accusation, not an impartial verdict on all causal responsibility. | `scene-audited` | `moi_prologue` | Whether the stated victim totals are exact and how much land escaped destruction. |
| 5 | The three Elder Gods draw the slaughter's burden into a newly made warren so the land can heal. Draconus then reveals his sword-forging project and recognizes that its final shaping must change after Kallor's curse. | [MoI p0021](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0021.txt); direct aftermath dialogue | This links curse and design decision, but not every later Dragnipur property or every step of its forging. | `scene-audited` | `moi_prologue` | Completion date, first wielder, exact incorporation of the Gate and wagon mechanism. |
| 6 | A one-eyed white beast wounded by the Fall watches the confrontation and searches for its lost mate; the later MoI route identifies the separated pair through Togg and Fanderay's reunion at the Beast Thrones. | [MoI pp0021-0022](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0021.txt), [pp1103-1107](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1103.txt) | The ancient section withholds the beast's name; identification is supported by the book's later convergence rather than stated immediately. | `supported-by-within-book-route` | `moi_endgame` | Fanderay's precise path during separation and pre-Fall history of both wolves. |
| 7 | Millennia later, inside Dragnipur, Draconus witnesses Rake move the Gate of Darkness out of the sword; Mother Dark accepts and the Gate finds a home in Black Coral. | [TtH pp1466-1469](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1466.txt); Draconus and Nimander viewpoints | The event closes a consequence of the sword's history, not every clause or later effect of Kallor's curse. | `scene-audited` | `tth_climax` | Draconus's complete release route and the Gate's later metaphysical reach. |

### What this axis establishes

- Elder history contains both explicit dates and deliberately withheld identities; use the strongest available label for each beat.
- The Fall, Kallor's destruction of Jacuruku, the mutual curses and Draconus's sword decision are adjacent but distinct causal events.
- A curse is not a sufficient explanation by itself. Later agents still choose, improvise and pay costs.
- The Fall produces multiple long routes: Kaminsod's fragmentation, damaged lands, Togg/Fanderay's separation, K'rul's wound and Draconus/Dragnipur consequences.

---

HRA / ADAPTACE

- Encode this as a dependency graph, not a single cinematic montage: `Fall -> wounded world/fragmented god`; `Kallor confrontation -> curses`; `curse + Draconus choice -> altered sword`; `long routes -> Beast Thrones and TtH Gate release`.
- Every flashback screen must display `sourceKind` and `witness`: caption, close narration, withheld-identity observation or later identification.
- Do not let a late reveal rename the ancient white beast in a pre-MoI codex view.
- Do not calculate a universal Elder calendar from one exact war date and one relative Fall caption.

### Elder-axis closure boundary

Closed: order, evidence type and spoiler gates for these seven beats.

Open: complete K'Chain chronology; dates of Tiste schisms and Kharkanas events; full Ritual of Tellann sequence; all Chainings of Kaminsod; Dragnipur's forging and wielder history; and a global reconciliation of conflicting Elder testimony.
