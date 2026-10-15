# Everyday Life, Law, Class And Religion Bible - Canon First

Status note, 2026-10-09: the older sections remain a broad first pass and preserved provisional design layer. The integrated material-society dossiers below supersede their generic wording for Darujhistan, Letheras and the sampled Seven Cities environments. Canon claims about institutions, economy, law, labour, authority and Trygalle still defer to the source-linked [institutional closure](institutions_economy_law_canon_closure.md) and its [112-record scene catalog](institutions_economy_law_scene_catalog.md) wherever wording or confidence differs.

Canon-facing and game-facing first pass for social texture, law, class, religion, everyday NPC behavior and civic life.

Purpose:

- prevent cities and camps from becoming generic fantasy hubs
- give NPCs believable social position, knowledge, risks and speech
- separate book lore from game adaptation
- make Darujhistan usable for quests without flattening its hidden power structure
- mark what still needs scene audit before implementation lock

Rule:

- KNIHY / KANON records what the books establish or cautiously support.
- HRA / ADAPTACE translates that into game rules, NPC roles and systems.
- If a social detail is plausible but not yet checked, mark it `needs-audit`.
- Do not let later-book civic facts leak into earlier missions unless the book-spine setting permits them.

Related files:

- `canon_evidence_index_seed.json`
- `book_event_timeline_seed.json`
- `languages_names_speech_registers_bible.md`
- `dialogue_register_seed.json`
- `level_design_darujhistan_bible.md`
- `organizations_military_units_canon_bible.md`
- `places_geography_canon_bible.md`
- `spoiler_schema_seed.json`

## Scope And Priority

KNIHY / KANON

Confidence: `method`

This first pass prioritizes:

- `gotm` Darujhistan
- first-prototype Bridgeburner covert work
- Daru civic life as seen through thieves, nobles, mages, assassins, inns and hidden powers

Later passes must cover:

- Seven Cities city/camp/refugee life
- Chain of Dogs social collapse and refugee order
- Letherii debt/class economy
- Malazan army camp life
- Black Coral/Tiste Andii civic mood
- late-series Darujhistan in `tth`

Do not contradict:

- Do not use Letherii debt logic in GotM Darujhistan by default.
- Do not make Seven Cities religion or rebellion texture generic desert color.
- Do not let TtH Darujhistan retroactively define first-book Darujhistan without a gate.

---

HRA / ADAPTACE

Implementation scope:

```json
{
  "firstPlayableSocialScope": "gotm-darujhistan",
  "lockedUntilAudit": [
    "letherii_debt_system",
    "seven_cities_rebellion_law",
    "late_tth_darujhistan_civic_state",
    "black_coral_andii_civic_life"
  ]
}
```

Use this bible for:

- NPC archetypes
- social stealth
- witness/alarm behavior
- quest rewards and bribes
- shop/tavern text
- estate and guild missions
- codex entries

## Darujhistan Social Layers

KNIHY / KANON

Confidence: `corpus-sampled`

Evidence anchors:

- `gotm`: Phoenix Inn appears repeatedly as a social node around Kruppe, Crokus, Rallick, Murillio and covert observers.
- `gotm`: Assassins' Guild is a real power base, not flavor.
- `gotm`: Turban Orr, Lady Simtal, Coll, Murillio and Rallick establish noble/estate/social revenge politics.
- `gotm`: Baruk and the T'orrud Cabal represent a hidden mage-power layer distinct from ordinary council politics.
- `gotm`: guards, house guards, named servants, gate duties, Gedderone Fete and contract payments ground the ordinary city layer.
- `bh`: later discussion confirms Darujhistan is ruled by a council and distinguishes the T'orrud Cabal from the council.

What the books establish:

- Darujhistan has visible civic structures and hidden power structures.
- Nobles, council members, guild assassins, thieves, alchemists, mages and inn circles overlap without being the same social class.
- City knowledge is uneven. A thief, noble, guard, mage and assassin do not know the same facts.
- Rumor, gossip, contracts, estate access, social invitations and hidden messages matter.

Do not contradict:

- Do not make Darujhistan a simple monarchy, military city or conquered imperial district in `gotm`.
- Do not make the T'orrud Cabal identical to the civic council.
- Do not make all Daru NPCs speak like Kruppe.
- Do not give ordinary citizens full knowledge of gods, Raest, Rake, the Cabal or imperial covert plans.

Unknowns / audit notes:

- Need direct GotM scene table for each social layer.
- Need exact council/cabal/member audit.
- Need official Czech term audit for "council", "guild", "cabal", "estate".

---

HRA / ADAPTACE

Social layer model:

```json
{
  "darujhistanSocialLayers": [
    {
      "layerId": "civic_public",
      "knows": ["streets", "rumors", "visible patrols", "fete gossip"],
      "doesNotKnowByDefault": ["cabal plans", "imperial sabotage", "late spoilers"]
    },
    {
      "layerId": "noble_estate",
      "knows": ["invitations", "debts", "reputation", "house rivalries"],
      "doesNotKnowByDefault": ["all assassin contracts", "all mage politics"]
    },
    {
      "layerId": "inn_circle",
      "knows": ["rumors", "thief movement", "social connections"],
      "doesNotKnowByDefault": ["full divine stakes"]
    },
    {
      "layerId": "assassins_guild",
      "knows": ["contracts", "routes", "targets", "counter-assassination pressure"],
      "doesNotKnowByDefault": ["full imperial strategy"]
    },
    {
      "layerId": "torrud_cabal",
      "knows": ["warren-scale city defense", "mage politics", "ancient threats"],
      "doesNotKnowByDefault": ["everything about imperial squad movements"]
    }
  ]
}
```

Quest rules:

- Every Darujhistan NPC should have `socialLayerId`.
- Social-layer knowledge gates dialogue choices.
- A quest can cross layers, but the NPC must not know beyond their layer without reason.
- Hidden owners in mission data should use fallback labels until discovered.

## Law, Order And Violence

KNIHY / KANON

Confidence: `supported`

Evidence anchors:

- `gotm`: Assassins' Guild contracts and attempts to contact/hire the Guild matter to city and imperial plots.
- `gotm`: Turban Orr's interaction with the Assassins' Guild shows formal/contractual violence embedded in power politics.
- `gotm`: Rallick operates inside city assassin structures while also tied to personal revenge and local social circles.
- `gotm`: Malazan plans include mines/sabotage and attempted contacts with the Assassins' Guild; this is covert work, not open legal warfare.

What the books establish:

- Violence in Darujhistan is often managed through hidden contracts, guild channels, estate politics and covert action.
- "Law" is not only guards and courts; power flows through council, nobles, guilds, mages and secret contacts.
- Witnesses matter because public knowledge changes pressure.
- The city can contain violence without publicly explaining it.

Do not contradict:

- Do not make every fight automatically summon a modern police-like response.
- Do not make assassination an honor-duel system.
- Do not treat city guards as omniscient.
- Do not make the Assassins' Guild merely a random enemy faction.

Unknowns / audit notes:

- Need exact city guard and civic law audit.
- Need Darujhistan punishment/court/legal procedure audit.
- Need contract economics audit.

---

HRA / ADAPTACE

Law/alarm model:

```json
{
  "darujhistanLawPressure": {
    "publicWitness": "raises alarm and rumor heat",
    "guildWitness": "may trigger assassin counter-contract",
    "nobleWitness": "may trigger estate lockout or reputation hit",
    "mageWitness": "may trigger warren-risk response",
    "imperialEvidence": "raises mission failure risk"
  }
}
```

Game rules:

- Alarm should be social as much as tactical.
- Killing a guard, being seen by a servant, and alerting a guild watcher should have different consequences.
- A mission can succeed tactically but worsen social heat.
- "Quiet success" should be more valuable than body count.

## Inns, Taverns And Rumor Networks

KNIHY / KANON

Confidence: `corpus-sampled`

Evidence anchors:

- `gotm`: Phoenix Inn repeatedly appears around Crokus, Rallick, Kruppe, Murillio, Sorry and covert observation.
- `gotm`: The inn functions as a meeting place, observation point, rumor node and entry into local social networks.

What the books establish:

- Inns/taverns are not neutral menus for quests; they are social crossroads.
- Who sits there, who watches the door and who is seen entering can matter.
- Rumor and social visibility are tactical facts in Darujhistan.

Do not contradict:

- Do not make Phoenix Inn merely a shop UI.
- Do not make tavern NPCs all comic.
- Do not make every rumor true or complete.

Unknowns / audit notes:

- Need Phoenix Inn scene map.
- Need tavern staff/regulars audit.
- Need food/drink/currency audit before economy lock.

---

HRA / ADAPTACE

Inn system:

```json
{
  "innNode": {
    "functions": [
      "rumor",
      "contact",
      "witness",
      "rest",
      "cover_identity",
      "social_heat"
    ],
    "risk": "Being seen matters."
  }
}
```

Quest uses:

- overhear a route
- meet a quiet contact
- misdirect a watcher
- identify a guild tail
- spend coin to lower suspicion
- trigger a personal/social quest

## Nobles, Estates And Reputation

KNIHY / KANON

Confidence: `corpus-sampled`

Evidence anchors:

- `gotm`: Turban Orr appears as a councilman and noble power actor.
- `gotm`: Lady Simtal, Coll and Murillio create an estate/reputation/revenge plot.
- `claim_coll_simtal_estate_council_reversal_gotm`: Coll/Simtal estate conflict is anchored in betrayal, council return, contract pressure and estate reversal.
- `bh`: later references confirm Coll as councilman and estate owner; this is later commentary and should be gated.

What the books establish:

- Noble standing, council access, estate space and reputation are active forces in Darujhistan.
- An estate can be a battlefield of social power before it becomes a physical combat site.
- Public title and private vulnerability can differ.

Do not contradict:

- Do not make nobles just rich quest givers.
- Do not make estates only loot locations.
- Do not expose later Coll status in early `gotm` UI unless story gate permits it.

Unknowns / audit notes:

- Need exact Lady Simtal/Coll/Turban Orr timeline.
- Need estate layout and servant behavior audit.
- Need social title and address audit.

---

HRA / ADAPTACE

Estate mission rules:

- Estate access should depend on invitation, disguise, servant routes, roof/balcony routes or social pressure.
- Reputation should change dialogue and patrol tolerance.
- Theft, assassination and public embarrassment should have different social consequences.

Suggested systems:

```json
{
  "estateSystems": [
    "invitation_gate",
    "servant_route",
    "balcony_entry",
    "reputation_heat",
    "contract_pressure",
    "quiet_blackmail"
  ]
}
```

## Mages, Cabal And Hidden City Power

KNIHY / KANON

Confidence: `corpus-sampled`

Evidence anchors:

- `gotm`: Baruk is a High Alchemist and tied to hidden city defense/power.
- `gotm`: T'orrud Cabal is directly tied to Darujhistan's hidden rulers/power structure in first-book contexts.
- `gotm`: Anomander Rake considers the T'orrud Cabal and Assassins' Guild relevant to city-level conflict.
- `bh`: later text distinguishes the civic council from the T'orrud Cabal.

What the books establish:

- Mage power in Darujhistan is political, civic and secretive.
- Baruk is not a generic shop alchemist.
- The Cabal is not just a combat mage guild.
- Ordinary NPCs should not automatically know Cabal details.

Do not contradict:

- Do not label every alchemist a Cabal member.
- Do not use Cabal details as early tutorial exposition.
- Do not treat Cabal magic as ordinary city utilities.

Unknowns / audit notes:

- Need full T'orrud Cabal membership and role audit.
- Need Baruk home/lab/social role visual audit.
- Need Cabal vs council terminology audit.

---

HRA / ADAPTACE

Hidden power rules:

- Use fallback label `hidden city power` before discovery.
- Cabal-related quests should be low-information until trust/story gates open.
- Mage NPCs should know more than they say.
- Warren events inside the city should raise hidden attention, not only public alarm.

Mechanic:

```json
{
  "hiddenPowerAttention": {
    "triggers": [
      "visible_warren_casting",
      "ancient_object_disturbed",
      "raest_related_pressure",
      "cabal_asset_threatened"
    ],
    "effects": [
      "new watcher",
      "codex hint",
      "route closed",
      "mage contact appears"
    ]
  }
}
```

## Thieves, Street Knowledge And Local Literacy

KNIHY / KANON

Confidence: `corpus-sampled`

Evidence anchors:

- `gotm`: Crokus is a young Darujhistan thief connected to Kruppe's circle.
- `gotm`: Crokus can recognize Daru script and distinguish it from unfamiliar writing.
- `bh`: later Crokus/Cutter reflections mention alleys, rooftops, taverns and estate balconies as part of his old city world.

What the books establish:

- Street knowledge is local and embodied: routes, roofs, alleys, marks, scripts, who watches whom.
- Thief knowledge does not equal divine or Cabal knowledge.
- Young Crokus should not be written as later Cutter.

Do not contradict:

- Do not make every thief a hardened assassin.
- Do not make Crokus globally knowledgeable in early scenes.
- Do not turn local literacy into universal ancient-script reading.

Unknowns / audit notes:

- Need thief tools/techniques audit.
- Need Daru script and signage visual rules.
- Need rooftops/balconies travel-route audit.

---

HRA / ADAPTACE

Street knowledge systems:

- rooftops reveal alternate routes
- alleys change line of sight and social heat
- Daru script unlocks local signs/marks
- thief contacts reveal rumors, not full truths
- young thief barks should mix bravado and uncertainty

NPC archetype seed:

```json
{
  "daru_young_thief": {
    "knows": ["rooftops", "marks", "taverns", "local names"],
    "doesNotKnow": ["cabal strategy", "ascendant stakes"],
    "risk": "talks too much when scared"
  }
}
```

## Servants, Guards And Ordinary Witnesses

KNIHY / KANON

Confidence: `corpus-sampled`

Evidence anchors:

- `claim_darujhistan_guards_law_and_private_security_gotm`
- `claim_darujhistan_servants_household_message_networks_gotm`

What the books establish:

- Darujhistan has gates, guards, house guards, servants, messengers, taverns, witnesses and social observers.
- Public and private spaces are watched by people below the visible power layer.
- Guards can observe, challenge, remember faces, shape access and follow civic/legal limits.
- House guards and private security control elite spaces during events.
- Servants can manage access, carry household messages, witness elite exchanges and connect to hidden networks.
- Ordinary witnesses can matter even when they do not understand the full stakes.

Do not overclaim:

- Do not invent detailed servant hierarchy before audit.
- Do not define exact guard law procedure before audit.
- Do not turn ordinary witnesses into omniscient alarm devices.
- Do not make every servant a member of the Eel's network.

Unknowns / audit notes:

- Need full servant hierarchy and role-title audit around estates.
- Need city guard rank, uniform and law-procedure audit.
- Need messenger/runner/porter market audit.

---

HRA / ADAPTACE

Witness model:

```json
{
  "witnessTypes": [
    {
      "type": "servant",
      "sees": ["estate movement", "uninvited guests", "blood", "open lock"],
      "response": "quiet report or rumor"
    },
    {
      "type": "guard",
      "sees": ["public violence", "weapons", "trespass"],
      "response": "challenge, pursuit or alarm"
    },
    {
      "type": "street_witness",
      "sees": ["noise", "bodies", "strangers"],
      "response": "rumor heat"
    },
    {
      "type": "guild_watcher",
      "sees": ["contract interference", "roof route use", "assassin movement"],
      "response": "counteraction"
    }
  ]
}
```

Game rule:

- Witnesses should often report later rather than instantly attack.
- Witness knowledge should be partial.
- Social heat can matter more than combat failure.

## Religion, Cults And Public Belief

KNIHY / KANON

Confidence: `supported`

Evidence anchors:

- `gotm`: Mammot is tied to priestly identity and later Cabal context.
- `gotm`: gods/Ascendants meddle in mortal affairs through Crokus/Oponn and Sorry/Cotillion context.
- `gotm`: Gedderone Fete and Darujhistan public life create civic/religious/social event texture.
- `claim_gedderone_fete_public_spring_city_event_gotm`
- `claim_mammot_high_priest_driss_torrud_cabal_gotm`

What the books establish:

- Religion is not a single church system.
- Gods, cults, priests, public festivals and private divine manipulation can coexist.
- Ordinary participants may not understand the true divine stakes.

Do not contradict:

- Do not turn every priest into a healer class.
- Do not make public festivals explain all gods openly.
- Do not reveal possession or Oponn mechanisms before story gates.

Unknowns / audit notes:

- Need Gedderone Fete detailed rite/iconography audit.
- Need D'riss/Mammot priest context beyond the identity reveal.
- Need public cult/temple list by city.

---

HRA / ADAPTACE

Religion systems:

- festivals can create crowd routes, cover, rumor and social risk
- priest NPCs may provide lore, refuge, manipulation or danger
- cult affiliation should affect dialogue and trust
- divine interference should be a scenario/fate system, not generic buff vendor logic

Spoiler rule:

- Public belief can appear early.
- True god/possession/Deck mechanics must obey `sceneGateId` and book spine.

## Coin, Debt, Payment And Reward

KNIHY / KANON

Confidence: `corpus-sampled`

Evidence anchors:

- `claim_darujhistan_currency_jakatas_coppers_contract_payments_gotm`

What is safe:

- Coin, payment, contracts, bribes/rewards and large sums appear in GotM and across the books.
- Darujhistan noble/guild politics uses money and contract pressure.
- GotM uses terms including gold jakatas, coppers and silver coins in relevant city/contract/payment contexts.
- Letherii debt economy is a later and distinct system; do not import it into GotM Darujhistan.

Do not overclaim:

- Do not create final price tables yet.
- Do not assume one universal currency scale.
- Do not use Letherii debt logic for Darujhistan unless explicitly gated.

Unknowns / audit notes:

- Need currency names and values audit: jakatas, crescents, imperial coinage, local coinage, exchange scale and region.
- Need contract prices and wage scale audit.
- Need shop/equipment economy bible.

---

HRA / ADAPTACE

Economy rules:

- Use provisional price tiers, not final numbers.
- Rewards should often be favors, access, silence or information, not just coin.
- Bribes should change risk, not guarantee success.

Provisional reward types:

```json
{
  "rewardTypes": [
    "coin",
    "favor",
    "safe_route",
    "quiet_contact",
    "estate_access",
    "guild_warning",
    "codex_hint"
  ]
}
```

## Scene-Audited Material Society Dossiers

These are bounded lived-space dossiers, not complete city atlases. Each joins geography, objects, labour, class, law and human ecology only where the same scene supports the connection. A market viewpoint does not establish the whole city's diet; an elite rooftop does not establish an ordinary household; a military observer does not become a neutral local ethnographer.

### Connected institutional life locks

The complete authority, procedure and adaptation treatment is in the [fan-depth institutional dossiers](institutions_economy_law_canon_closure.md#fan-depth-connected-institutional-dossiers). For lived-space writing, preserve these consequences:

- **Trygalle (`dhg` / `moi`, `scene-audited`):** rescue arrives as exhausted people, horses, carriage, containers and immediate unloading because donors have purchased a specific dangerous passage. Guild prestige never removes cost, casualties or cargo labour. [Arrival](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0743.txt) [Distribution](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0744.txt)
- **Letherii debt and law (`mt`, `scene-audited`):** inherited obligation controls work and movement, while payment can erase a criminal record and inability to pay turns a dock-denominated fine into drowning. Debt, slavery and penal custody remain distinct even where all restrict freedom. [Udinaas](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0044.txt) [Drownings](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0184.txt)
- **Patriotists (`rg`, `scene-audited`):** charter language, reports, officer weapon privilege, chains, cells, questioners and guard-made lists make coercion ordinary office work. Civilian life responds to visible privilege and disappearance, not only to combat patrols. [Detention](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0047.txt) [Office privilege](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0077.txt)
- **Darujhistan (`gotm`, `scene-audited`):** a daytime Council, estate power, Watch, nocturnal Guild routes and concealed Cabal influence create plural jurisdiction. Tavern intelligence or roof access reveals only one slice. [Guild roofs](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0179.txt) [Cabal security](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0563.txt)
- **Malazan administration (`gotm` -> `tcg`, `scene-audited`):** titles redirect roads and personnel; sealed orders can be disputed; lists, wax tablets, clerks and runners make authority travel imperfectly. [Recruit list](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0029.txt) [Failed wax message](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0441.txt)
- **Labour status (cross-book, `scene-audited`):** equipment and task do not reveal consent. A paid guard, hereditary Indebted, household slave, debt-servant and penal prisoner may all be skilled workers under different exit and enforcement rules. [Paid protection](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0027.txt) [Prisoner labour judgment](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0148.txt)
- **Camp supply (`moi` / `hoc` / `tcg`, `scene-audited`):** contribution, taxation, harbour control, animals, wagons, guard work, slaughter, waste and squad redistribution are one changing chain. Never represent camp economy as self-refilling stores. [Resupply finance](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0062.txt) [Attrited camp](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0157.txt)

**Game adaptation, separate:** social access, contract, debt, custody, message and supply mechanics must inherit the dossier's book gate and viewpoint limits. Exact prices, procedures, capacities and legal remedies remain design fields unless directly audited.

### Darujhistan: wall edge, market street and working roofscape

KNIHY / KANON

- **Confidence:** `scene-audited` for the cited scenes; `corpus-sampled` for the joined city portrait.
- **Spoiler gate:** `gotm` for the wall, market, Gadrobi approach and assassin roofscape; the domestic garden state is separately gated `tth`.
- **Perspective:** Gear supplies a predator's dawn passage through the wall-edge poor quarter; Kruppe supplies a thief and gourmand's crowded market route; the roofscape is narrated through an injured Guild Roamer; Thordy supplies a later poor-household perspective. None is a civic survey.
- **Built and sensory form:** Against the city wall, shanties and lean-tos form a maze around sunken stone houses, muddy ground and sprawled beggars. Mist and rain-cleansed dawn give way to lesser merchants pulling out their first carts. Beyond Two Ox Gate, a winding dirt street crosses Gadrobi Shantytown, a muddy well, cookfires and Maiten River bridge before dwindling herder camps and the open road. [Wall edge](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0160.txt) [Gadrobi approach](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0169.txt)
- **Work, supply and food:** The market brings together cheese and fermented milk in clay jugs, smoked fish already trailing flies, bright dyed cloth, bitter fruit, sweet tubers, pastries and sweets, plus wood wagons whose sellers force a path through the crowd while children cling to the load. Goods arrive with named regional sellers; this is movement, display, shouting and theft, not a clean row of permanent shop stalls. [Market](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0367.txt)
- **Class, access and movement:** Beggars and wall-edge residents share ground with small merchants; gentry occupy flat-roofed houses near Old K'rul's Avenue and the D'Arle estate. The same roofs are covert Guild infrastructure: Roamers patrol them for political work, House feuds and punishment while the public Council's authority is contrasted with nocturnal Guild rule. The belfry, estate roofs and temple wall therefore form both elite architecture and a hidden labour route. [Roofscape](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0179.txt)
- **Animals, waste and household survival:** Dogs and ratters withdraw from Gear, flies attend preserved fish, and muddy ground is ordinary at the wall. By `tth`, a small vegetable patch and a neighbour's watchdog are part of one household's survival and threat-reading; Thordy's labour supports both herself and Gaz, whose lost fingers are tied to dangerous net work on a fishing boat. This is one household, not a citywide gender or garden rule. [Household garden](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0223.txt)
- **State route:** `gotm` Darujhistan already contains sharp adjacency between poverty, commerce, landed status, public rule and covert violence. `tth` adds a later ground-level household in which hard work, bodily injury, drink and neighbourhood animals carry the city's costs. It does not retroactively replace the earlier city state.
- **Unknowns:** market opening hours, stall rents, drainage and refuse collection, household water allocation, ordinary fish prices, merchant licensing, precise Watch jurisdiction and how representative Thordy's garden is remain unestablished.

HRA / ADAPTACE

- Keep the wall edge, market, roofs and poor household as distinct access-and-knowledge layers. A delivery cart, Guild route and garden plot may cross the same district without becoming interchangeable gameplay services.
- Ambient sound and props may use only attested clusters: cart wheels and cries in the market, cookfires and a muddy well in Gadrobi, watchdog and worked soil at Thordy's home. Do not add sewers, universal street lighting, standard patrol intervals or a complete price economy without another audit.

### Letheras: vertical wealth, canal refuse and monetized punishment

KNIHY / KANON

- **Confidence:** `scene-audited` for the cited `mt`, `rg` and `dod` states; `corpus-sampled` for their synthesis.
- **Spoiler gate:** physical and fiscal city baseline `mt`; Patriotist state `rg`; later canal-night state `dod`.
- **Perspective:** Tehol's rooftop and street passages are comic, class-aware and deliberately provocative; Seren's debt reconstruction is explicitly suspicion; Brys views the Drownings from among privileged spectators; the later canal is read by pursuers looking for a fugitive. Preserve those interests.
- **Built and sensory form:** Heat sits on roofs and the south shore's Stink Flats reach Tehol as a faint reek. Towers and Third Height bridges frame the palace and its long-unfinished dome; expensive whale-derived lamp oil makes daylight a household economy. Below, Cul Street narrows to a rubbish-choked aisle near Quillas Canal, with a curtain for a door, a wall niche used as shelter, crates spilling from an overstocked warehouse and a watchman at the opening to Burl Square. [Rooftop](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0085.txt) [Cul Street](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0093.txt)
- **Work, materials and food:** Dome workers climb at distance; Bugg rebuilds a hearth from fired bricks and describes gravel-packed foundation shafts while Tehol lives with almost no furniture. Dried figs can come from market leavings contested by rats and dogs. A recovered door latch has resale value to a tinkerer, and stacked wooden crates make warehouse stock physically obstruct the street. The city joins monumental construction and skilled practical knowledge to salvage, scavenging and insecure shelter. [Hearth and foundations](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0087.txt) [Street and resale](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0093.txt)
- **Class, debt and law:** Letherii debt can extend across generations and make dangerous labour attractive when death clears obligations for descendants, but the reviewed seal-harvest scheme is Seren's inference rather than a disclosed contract. The Drownings are firmer: named offences carry coin weights; those who can pay erase the record, while those who cannot are sent into the canal burdened with the fine. Ropes recover the coin, bookmakers circulate payment tiles and privileged viewers watch from above. Fiscal penalty, execution, spectacle and gambling occupy the same canal space. [Debt inference](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0183.txt) [Drownings](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0184.txt)
- **Water, animals and waste:** Market scraps sustain rats, dogs and human scavenging. By `dod`, hot stone, opaque motionless canals, dust, rubbish, winged insects, crickets beneath a bridge, water reek, patrol torches and a nearby night market form one nocturnal ecology. The canal is simultaneously infrastructure, refuse-bearing water, hiding-place considered and rejected, and an enforcement corridor. [Market leavings](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0087.txt) [Canal night](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0048.txt)
- **State route:** `mt` shows royal construction, debt society and a city whose canal economy sorts bodies by wealth. `rg` adds occupation and the Patriotists' arrest/detention apparatus rather than a mere reskin of the same law. [Mass detention](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0047.txt) [West-gate surrender](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1691.txt) The new court in `rg` is only three weeks old and speaks of reforms; it does not prove rapid material improvement in every street. [New court](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1722.txt)
- **Unknowns:** canal flow and sanitation management, water sources for ordinary households, warehouse law, refuse labour, exact debt documentation, typical wages and prices, lamp-oil distribution, reform implementation and the frequency of street homelessness remain open.

HRA / ADAPTACE

- Treat height, canal access and ability to pay as different social filters. Do not reduce Letherii class to a single debt meter or use the Drownings as repeatable carnival colour without the bodies, money recovery and privileged spectatorship that make the scene legible.
- A pre-surrender, occupied and early-reform Letheras must keep separate law, patrol and dialogue states. Later cleaner or safer conditions may not be invented from the existence of reform proposals.

### Seven Cities: Hissar's coastal edge, caravan threshold and retreat well

KNIHY / KANON

- **Confidence:** `scene-audited` for Hissar, the Sialk trader camp, Ehrlitan gate and Leoman's well camp; `strong-bounded` for the joined regional pattern.
- **Spoiler gate:** Hissar and trader-camp material `dhg`; Ehrlitan and retreat-camp states `bh`.
- **Perspective:** Duiker reads Hissar as an Imperial historian able to use local language and disguise; Ehrlitan's guards initially read arrivals as routine traffic; Corabb experiences the retreat column from inside exhaustion and loyalty. These do not create one universal Seven Cities viewpoint.
- **Harbour, street and water:** Hissar's T-shaped Imperial quay compresses Wickan arrivals, frightened dock porters, short-tempered warhorses and an armed Hissar Guard into a bottleneck opening onto a cobbled half-round. In heavy rain, water runs ankle-deep down cobbled slopes and through gutters between alleys and causeways; tiny shops sit under sagging awnings opposite palace walls. The straight Dryjhna Colonnade, carriage track and admired estate gardens end abruptly in broken cobbles, pottery, desert scrub and dung-stained water. Salt on Duiker's lips marks the nearby sea even while he judges the city culturally turned inland. [Quay](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0028.txt) [Rain route](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0043.txt)
- **Trade, food and camp sound:** Just beyond Hissar's edge, a newly arrived Sialk Odhan camp knots hide tents, horses, camels and carts around mud-choked paths. Dogs guard by hearing; inside a large painted tent, hot wet air carries shouting, curses, laughter, durhang smoke, incense, roasted meat, sour wine and sweet ale. A tapu carries long skewers of meat and fruit while gamblers rattle coins in pots. The seller's claim that the meat is goat rather than dog is sales banter, not audited ingredient truth. [Trader camp](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0044.txt)
- **Language, class and authority:** Duiker enters by matching local appearance, merchant clothing and unaccented coastal Debrahl; social access is performed through language and expected price talk. At the quay, porters, local guards, mounted newcomers and senior observers occupy sharply different risk positions. The scene establishes an Imperial landing under political strain, not a settled ethnic hierarchy for the whole continent.
- **Transport, animals and bodily cost:** At Ehrlitan's inland gate, merchants, pilgrims, drovers and travellers emerge from sandstone dust with stained linen, rust-coated goats, drooping horses and oxen, weathered-board wagons and grit crusting eyes and nostrils; the guards think about baths, food and rest after watch. Later, Leoman's retreat reaches a well with exhausted rebels and mounts, many riders already on their second or third horse. They form a circle camp around water while capemoths and hunting rhizan fight overhead. [Ehrlitan gate](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0032.txt) [Retreat well](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0056.txt)
- **State route:** `dhg` Hissar joins port occupation, local guard tension, palace/estate space and caravan arrival at the edge of rebellion. The `bh` samples show another urban threshold under routine dust traffic and a mobile force whose water, remounts and morale are failing. They are different places and moments, linked only as evidence that movement depends on gates, animals, weather and water.
- **Unknowns:** normal rainfall frequency, Hissar drainage maintenance, camp sanitation, caravan ownership, fodder and water pricing, gate tolls, stable provision, porter organization, household diet and the legal standing of mobile traders remain unestablished.

HRA / ADAPTACE

- Build Seven Cities spaces from a local water-and-movement problem: quay bottleneck, rain gutter, caravan path, dusty gate or guarded well. Never use one generic sand-city kit as if these scenes described the same settlement.
- Preserve fatigue and labour in transport staging: porters, drovers, watch shifts, animal condition, carts and remount loss should shape what can move. Do not infer fixed encounter rates, toll tables or universal caravan law.

### Malaz City: port beneath a decaying imperial origin

KNIHY / KANON

- **Confidence:** `scene-audited` for the `gotm` promontory and `bh` harbour-night scenes; `strong-bounded` for the joined state route.
- **Spoiler gate:** former-capital baseline `gotm`; Centre Docks violence and the wounded Hold `bh`.
- **Perspective:** young noble Ganoes views the city from Mock's Hold during riots; later soldiers, killers and imperial insiders move through one catastrophic night. Neither supplies ordinary street life in peace.
- **Form, materials and senses:** Mock's Hold stands on a limestone cliff above a tattered port city. Its ragged wall, rusted squealing vane, heaved courtyard cobbles and Old Keep reused as a stable make imperial age physical; pigeons, swallows and bats occupy its upper floor. Below, the poor Mouse Quarter spreads in hovels and overgrown tiers around a silt-heavy river crawling toward the harbour. Smoke, sparks and magical concussions travel from the Mouse to the promontory. [Hold and administration](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0003.txt) [Mouse and harbour relation](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0004.txt)
- **Work, class and control:** The former capital is now a Fist's holding, but the citadel still houses island government and negotiations between a noble merchant house and harbour officials over export tithe. High officers pass through a port important to southern war. Ganoes' height, blood and access are elite; the riot below is visually distant and its participants are not granted voices in these pages.
- **Transport, water and waste:** Harbour, Centre Docks, warehouses, cobbled streets and ships structure movement. The river is visibly silt-heavy; its use for drinking, sewage or cargo is not stated. In `bh`, combat spreads between the harbourfront, warehouses, alleys, Centre Docks and ships offshore; fires, smoke, corpses and death-reek replace the older distant riot view. [Harbourfront route](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1470.txt) [Centre Docks aftermath](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1477.txt) [Smoke and reek](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1485.txt)
- **Food, animals and refuse:** The reviewed scenes establish stable animals only indirectly through the Old Keep, urban birds and offshore sharks mentioned by soldiers. They do not establish an ordinary diet, market, water distribution or refuse system. Those remain unknown rather than borrowed from Darujhistan or Unta.
- **State route:** `gotm` presents an old imperial centre demoted but still fiscally and militarily useful. By `bh`, a recent fissure runs from Mock's highest tower into its cellars, repairs are judged desultory and the harbour below is in violent political rupture. [Damaged Hold](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1528.txt)
- **Unknowns:** peaceful dock labour, exported goods, tithe rate, Mouse occupations, river management, ordinary housing beyond the Mouse, harbour law, markets, diet, sanitation and post-`bh` repair remain unestablished.

HRA / ADAPTACE

- Stage Malaz vertically: inaccessible citadel administration, reused old fort, working harbour and poor inland river quarter. Visibility from the Hold must not equal knowledge of life below.
- Separate the `gotm` riot and `bh` dock conflict as distinct historical states. Do not fill the peacetime city with permanent battle debris or invent a generic pirate-port economy.

### Unta: imperial crowd, purchased air and punitive spectacle

KNIHY / KANON

- **Confidence:** `scene-audited`; the city portrait is bounded to Paran's `gotm` route and Felisin's `dhg` Season of Rot/Cull viewpoint.
- **Spoiler gate:** Noble District route `gotm`; Judgement's Round, Cull prisoners and Season of Rot `dhg`.
- **Perspective:** Ganoes is a returning noble newly walking without family guards; Felisin is an arrested noble inside a prisoner compound. Their class recognition is direct but not socially neutral.
- **Form, smell and social gradient:** Unta's central streets are teeming and multilingual. Before Toll Ramp Gate they reek of sewage and rotting food; beyond it, Marble Slope Road opens among merchant and noble estates set behind courtyard walls and guarded arches. Gardens, painted walls, unseen fountains, blossom scent and reduced crowding make wealth an atmospheric boundary. [Crowd](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0045.txt) [Noble District](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0046.txt)
- **Work, goods and household:** Paran remembers old warrior families transformed into horsebreeders and merchants of wine, beer and cloth. At his estate, servants and groundskeepers work the yard, foals are cared for elsewhere, spare furniture and casks occupy a bedroom, and cats cross the feast hall. This establishes one elite household's labour and storage, not the conditions of its workers. [Estate](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0048.txt)
- **Class, law and political control:** Noble blood normally supplies distance, guards and connected-family intelligence; an imperial uniform gives Ganoes a different public identity. During the Cull, Judgement's Round contains chained or guarded prisoners across class lines while guards drink ale on duty. Felisin understands noble identity as both former protection and a target of imperial political violence. [Prison line](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0008.txt)
- **Religion, animals and waste:** At the Season of Rot, a Hood priest covered in stored execution blood and flies crosses cobbles into the Round. Flies obscure the grey-blue sky and move toward bay salt marshes and sunken islands; a dog yelps, an abandoned mule lies near the fountain and ash-smeared labourers arrive with cart, ropes and gaffs to remove it. Painted spires and domes rise beyond the compound. [Season and Round](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0003.txt) [Removal labour](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0008.txt)
- **Food and water:** Rotting food and sewage mark the crowded district; private fountains cool elite air; guards share ale. The sources do not establish drinking-water supply, common diet, market prices or whether the Round fountain is potable.
- **State route:** `gotm` shows imperial capital routine and durable inherited wealth. `dhg` shows the same capital under Cull and recurrent pestilential ritual pressure, with mass punishment and death processing made public. This is a later crisis state, not the whole city's timeless norm.
- **Unknowns:** sewer and refuse labour, waterworks, execution procedure before blood reaches the temple, Cull adjudication, servant status and wages, estate food supply, non-noble housing and linguistic distribution.

HRA / ADAPTACE

- Express class through crowd pressure, smell, guarded thresholds and labour visibility, not only richer façades. The gate changes social access and sensory density.
- Keep Season of Rot and Cull content behind `dhg`; do not turn Hood's rite into repeatable ambient gore or imply every capital day uses the Round this way.

### Aren: fortified refuge intake under failed high command

KNIHY / KANON

- **Confidence:** `scene-audited` for the Chain's arrival and immediate intake; `strong-bounded` as a crisis-state dossier only.
- **Spoiler gate:** `dhg` late-book; this dossier is not safe for an early Seven Cities overview.
- **Perspective:** Duiker arrives with the weakest rear of the refugee train; Nether supplies remote sight; Keneb speaks as City Garrison. The city's ordinary residents and household economy are largely absent.
- **Approach and material form:** Aren sits on a plain at the end of Aren Way's descending Ramp. Artificial cone-shaped mass-grave hills run close to the north wall; ruling families occupy the nearest large mound. The massively fortified north gate is flanked by solid towers and the walls are crowded with soldiers and elite spectators. [Approach and barrows](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0782.txt) [Closed gate and wall](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0783.txt)
- **Transport, bodies and labour:** A forced day-and-night pace leaves bodies unburied on the road. When the gate opens, the passage becomes a crush of running, climbing refugees. Wickan youths and City Garrison soldiers contain the flow, carry exhausted people and take charge of a lost child. [Gate crush](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0784.txt) [Garrison labour](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0785.txt)
- **Class, command and law:** Resplendently dressed observers occupy tower platforms while the High Fist's army remains on the walls under orders. Keneb distinguishes personal anger and duty to the city from permission to aid the Seventh. Authority is therefore split among High Fist, army, City Garrison and ruling elites; the scene shows command failure and constrained compassion, not a complete civic constitution.
- **Food, water, medicine and temporary shelter:** Inside the north gate, a broad concourse normally used for caravan staging is packed with refugees. Billeting is postponed while Blistig's garrison prioritizes food, water and medical attention. [Concourse intake](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0823.txt) The scene does not inventory rations, wells, latrines, healers or housing.
- **Animals, waste and sound:** Exhausted mounts and wagons belong to the approach route; the intake itself is dominated by crowd noise, dust and bodies. Enemy celebration carries over the walls into a sultry night. Waste accumulation and animal holding inside the concourse are not described.
- **State route:** Aren shifts from promised refuge with closed gates, to mass intake, to a garrison tending survivors while high command is morally shattered. A later claim that the walls are high and impregnated with Otataral is Duiker's strategic assessment during betrayal, not a material recipe for every block. [Residual defence](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0834.txt)
- **Unknowns:** ordinary markets, neighbourhoods, harbour work, caravan services, water sources, billeting outcome, medical organization, sanitation during intake and civilian governance.

HRA / ADAPTACE

- Use Aren here as an emergency intake system: road gradient, gate capacity, crowd pressure, garrison labour and contested orders. Do not manufacture a full explorable city from this evidence.
- Keep the late-`dhg` moral and political state locked; an earlier Aren mission needs separate evidence and cannot inherit the packed concourse automatically.

### Capustan: kin Camps, temple grid and siege conversion

KNIHY / KANON

- **Confidence:** `scene-audited` for pre-siege form, siege inn and repair labour; `corpus-sampled` for the joined route.
- **Spoiler gate:** `moi`.
- **Perspective:** Itkovian interprets urban history as scholar-soldier and outsider; Karnadas views defence; Gruntle reads siege behaviour from an inn and street; Paran sees the mourning city while departing.
- **Form, colour and water:** Capustan's districts are self-contained, usually circular Camps with private central grounds; wide uneven spaces between curved walls serve as streets. Only the Temple District around the old Daru Keep/Thrall imposes a grid. Well pools sit within sandpits, clay burial pillars stand among Daru stone urns, and plain architecture is animated by Capan family colours and varied Daru dress. [Cemetery](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0270.txt) [Camps and wells](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0271.txt)
- **Power and access:** Prince Jelarkan occupies an older alien, windowless palace with one main ramp and courtyard entrance; the Mask Council occupies the Thrall, Grey Swords hold an old keep/barracks and legal-political wrangling continues during defence preparation. The Main Gate receives caravan-road traffic and opens toward goat, cattle and sheep farms behind low stone walls. [Palace and gate](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0272.txt)
- **Food, drink, animals and siege scarcity:** After five days of encirclement, an Old Daru Street inn still has kitchen food, but wine is heavily watered. A mouse tracks food beneath tables, a cat sleeps in smoky rafters, stranded visitors nurse wine and ale, and night crowds spend coin with street workers in defiance of expected death. This is siege behaviour in one inn, not normal Capustan leisure. [Inn food and pests](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0508.txt) [Watered drink and night trade](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0509.txt)
- **Work, waste and material conversion:** Rubbish blocks a stair into Camp Ulden as streets empty for assault. After West Gate is ruined, Grey Swords, masons and ragtag labour crews work amid dust and sweat; weaponsmiths establish sharpening work outside Tular Camp. Dead soldiers' armour is stripped for reuse. [Ulden access](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0520.txt) [Repair and weaponsmiths](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0549.txt)
- **State route:** Before assault, wind moves from battlements through silent curving streets while palace, walls and council spaces are prepared. During siege, ordinary rooms become waiting sites, districts become defensive compartments and gates become labour zones. Afterward, walls are battered, East Watch is smoke-blackened and black paint on the palace marks mourning for the prince, expected to wash away in rain. [Pre-siege wall](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0260.txt) [Mourning state](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0860.txt)
- **Unknowns:** well ownership and potability, household food production, Camp leadership below city institutions, sewerage, ordinary waste removal, inn supply routes, labour payment during repair and civilian governance after liberation.

HRA / ADAPTACE

- Base navigation on curved Camp walls, private central grounds and the contrasting Temple District grid. Kin district, political institution and tactical sector are related but not identical tags.
- Let siege transform service spaces and inventories over time: diluted drink, disappearing food, closed streets, reused armour and gate repair. Do not freeze post-assault damage into the pre-siege map.

### Black Coral: human market under Night and sparse Andiian sociability

KNIHY / KANON

- **Confidence:** `scene-audited` for the `tth` market-to-Andiian-district walk and Scour Tavern; `strong-bounded` for civic synthesis.
- **Spoiler gate:** origin/transformation from Coral to Black Coral requires `moi`; lived-city state and details require `tth`.
- **Perspective:** Endest Silann is Andiian palace castellan arranging provisions; Spinnock and the Seerdomin interpret rule and human adaptation in companionship. Their melancholy and irony cannot be generalized to every inhabitant.
- **Form, light and movement:** Dragon Tower rises in black basalt and fractured obsidian above the New Andiian Palace; below lies a shadowy patchwork of buildings, alleys and streets. The fiercely lit Fish district and crowded Outwater Market give way south of treeless Grey Hill to scarcer lanterns and nearly empty Andiian streets. [Tower and market approach](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0072.txt) Humans leave two-wheeled carts at Cart Square while dawn-hired porters carry wrapped bundles through jammed lanes. [Porter flow](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0073.txt)
- **Food, work and sea risk:** Fishers work beyond Night and within Coral Bay's Nightwater. A threat to trawlers forces hooks and lines instead of nets; surface-driven cadaver eels can still be snagged in great numbers. Endest orders palace provisions through a new supplier after a crew is lost. Food supply thus joins paid fishing, palace service, dangerous water and market logistics.
- **Class, rule and social difference:** Humans remain under permanent gloom and sustain crowded commerce; rare Andii pedestrians move directly between private visits rather than lingering at stalls or tenement steps. Anomander's administration is described by Seerdomin as benign and effectively unchallengeable, but this is one resident's political judgment. Darujhistan's proposed embassy remains pending. [Diplomatic distance](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0068.txt) [Rule discussion](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0084.txt)
- **Tavern material life:** The Scour reuses fragments of the old palace and Moon's Spawn as rough pillars under smoke-dark rafters; cracked mortar, uneven flagstones, spilled ale and hard-backed salamanders make the room physically unstable and comic. Kef Tanar gaming, crowds, servers, winnings, pitchers and flagons create shared human-Andii practice without erasing their different relations to time and darkness. [Scour](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0078.txt) [Service and adaptation](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0081.txt)
- **Water, animals and waste:** Nightwater is a transformed marine environment, not merely dark ordinary sea. Market fish, eels, lost trawler crew, spilled ale and tavern salamanders are observed; drinking water, sewage, refuse collection and terrestrial livestock are not.
- **State route:** `moi` Coral is a stripped battlefield-city placed under manifest Darkness and Tiste Andii rule; `tth` Black Coral has developed markets, palace provisioning, tavern culture and human coping routes beyond the north gate or Outwater. Later poison rain is a separate late-`tth` crisis state, not baseline weather.
- **Unknowns:** ordinary human housing, market governance and fees, porter pay, fish prices and preservation, freshwater source, sewage, policing below Rake, Andii household labour and rebuilding ownership.

HRA / ADAPTACE

- Contrast dense human service economies with sparse Andiian street presence through schedule, sound and route use, not a species-wide emotion statistic.
- Make permanent Night affect navigation and provisioning while preserving escape to daylight beyond its edge. Do not colour-grade every interior identically or turn Nightwater creatures into routine fishing loot.

### Refugee columns and large army camps: routine under attrition

KNIHY / KANON

- **Confidence:** `scene-audited` for five distinct states; synthesis is `corpus-sampled`, not a universal camp template.
- **Spoiler gate:** Pale aftermath `gotm`; Chain of Dogs camp `dhg`; Letherii flight `rg`; post-battle Bonehunters `tcg`.
- **Perspective:** Tattersail and Whiskeyjack see post-siege military loss; Duiker is a self-conscious historian-witness among refugees; Bonehunters assess their own shattered camp; Keneb/Fiddler read Letherii flight as outsiders.
- **Camp form and authority:** Outside Pale, tent rows and narrow aisles lose precise order as horse-drawn wounded carts, cutter tents and a huge camp-followers' slum absorb casualties. Command still operates through the High Fist's tent and resupply orders, while an imperial aide far away will reduce nine thousand deaths to a red stroke on an active list. [Pale camp](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0084.txt) [Casualty apparatus](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0085.txt)
- **Refugee movement, class and shelter:** The Chain's camps use ragged tent rows, lean-tos and canopied wagons; military entrenchments and one roped road separate wounded wagons, cattle and a marsh crossing from tens of thousands of refugees. Nobles and people who call themselves mud-bloods remain socially divided within shared danger. [Oxbow encampment](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0358.txt) [Night camp](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0446.txt)
- **Food, water, slaughter and waste:** Cattle are butchered nightly into cauldrons of blood-stew, marrow and oats; killing stations draw rhizan, capemoths and flies, and the camp becomes an abattoir of sound. Children die despite the provisioning system. At the earlier oxbow, wagon wheels stand in blood-soaked mud and marsh pools gleam red. These scenes show emergency sustenance and contamination pressure, not a standardized ration recipe.
- **Animals and transport:** Refugees, wounded and possessions move by wagon; cattle are guarded as food stock, horses pull casualties and spare mounts are strategic. In `rg`, displaced Letherii carry meagre provisions in sacks and baskets, babies in bundles and possessions on mules and two-wheeled carts while an army column forces them to the roadside. [Letherii flight](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1545.txt)
- **Post-battle routine and trauma:** In `tcg`, missing squads leave gaps in circles; badly pegged tents sag; weapon belts, shields and armour lie among rodara bones and boiled myrid vertebrae; shallow vomit holes reek while insects turn and animals are driven to slaughter. A pot of alcoholic brew and squad reassignment continue amid silence and survivor shock. [Disordered camp](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0157.txt) [Slaughter and regrouping](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0158.txt)
- **Political and institutional control:** Camp form follows purpose and damage: headquarters issues orders, marines entrench, clan guards hold livestock, healers/cutters receive casualties, squad leaders rebuild units and refugee councils or elites generate their own rumours and demands. No one scene proves a single empire-wide camp code.
- **Unknowns:** normal latrine placement, tent issue and ownership, ration measures, water allocation, camp-followers' legal status, butcher teams, burial details, refugee registration, medical triage rules and wages remain incomplete.

HRA / ADAPTACE

- Camp state must be chronological inventory: arrivals, casualties, animal loss, food transformation, waste, missing squads and command decisions alter paths and sound. Do not use one tidy reusable army-camp layout.
- Refugees are households carrying bodies, food and possessions, not a crowd-density decoration. Social class may shape voice and access, but suffering does not erase individual knowledge or ownership.

## Darujhistan NPC Archetype Seeds

KNIHY / KANON

Confidence: `inferred`

These archetypes are derived from supported social layers, not final character lists.

Do not contradict:

- Do not treat an archetype as proof of a named canon NPC.
- Do not give archetypes hidden knowledge without a reason.

---

HRA / ADAPTACE

Initial archetypes:

```json
[
  {
    "npcArchetypeId": "daru_inn_regular",
    "socialLayerId": "inn_circle",
    "dialogueProfileId": "daru_thief_gotm",
    "knows": ["rumors", "who entered", "who is watched"],
    "doesNotKnow": ["cabal plan", "imperial strategy"],
    "questUse": ["rumor", "cover", "witness"]
  },
  {
    "npcArchetypeId": "daru_estate_servant",
    "socialLayerId": "noble_estate",
    "dialogueProfileId": "daru_servant_gotm_pending",
    "knows": ["doors", "guests", "house tension"],
    "doesNotKnow": ["full contract politics"],
    "questUse": ["route", "warning", "quiet report"]
  },
  {
    "npcArchetypeId": "daru_noble_agent",
    "socialLayerId": "noble_estate",
    "dialogueProfileId": "daru_noble_gotm",
    "knows": ["reputation", "debt", "invitation", "estate rivalries"],
    "doesNotKnow": ["all guild decisions"],
    "questUse": ["blackmail", "access", "social pressure"]
  },
  {
    "npcArchetypeId": "guild_roof_watcher",
    "socialLayerId": "assassins_guild",
    "dialogueProfileId": "guild_assassin_daru_gotm",
    "knows": ["routes", "contracts", "targets"],
    "doesNotKnow": ["full imperial command"],
    "questUse": ["ambush", "warning", "counter-contract"]
  },
  {
    "npcArchetypeId": "cabal_observer",
    "socialLayerId": "torrud_cabal",
    "dialogueProfileId": "daru_cabal_mage_pending",
    "knows": ["warren disturbance", "ancient pressure", "mage politics"],
    "doesNotKnow": ["every street rumor"],
    "questUse": ["hidden power response", "codex hint", "route lock"]
  }
]
```

Pending profiles:

- `daru_servant_gotm_pending`
- `daru_guard_gotm_pending`
- `daru_cabal_mage_pending`

These should be added to `dialogue_register_seed.json` after deeper audit.

## First Prototype Rules

KNIHY / KANON

Confidence: `supported`

GotM Darujhistan should feel like:

- wealth over old secrets
- civic pride over hidden fear
- inns and estates over social traps
- assassins and thieves as social structures, not random mobs
- mages and Cabal forces operating behind the visible city
- ordinary citizens seeing fragments, not the full convergence

Do not contradict:

- Do not make the first prototype a conquest map.
- Do not make every NPC an exposition device.
- Do not flatten the city into combat tiles.

---

HRA / ADAPTACE

Prototype requirements:

- Every NPC gets:
  - `socialLayerId`
  - `knowledgeScope`
  - `witnessType`
  - `dialogueProfileId`
  - `safeVisibleFromBook`
- Every social quest gets:
  - public face
  - hidden owner
  - witness consequence
  - noncombat route
  - spoiler fallback

Good first social systems:

```json
{
  "prototypeSocialSystems": [
    "social_heat",
    "witness_memory",
    "estate_access",
    "inn_rumors",
    "guild_contract_pressure",
    "hidden_power_attention",
    "local_script_check"
  ]
}
```

## Evidence Claims To Add

The next evidence-index pass should add claims for:

- Crokus/Daru script and local thief world fuller support.
- exact city guard ranks, uniforms and legal procedures.
- exact servant hierarchy, household titles and schedules.
- Gedderone Fete rite/iconography and priestly/public-belief detail.
- contract prices, wage scale and regional currency conversion.

## Next Production Steps

1. Add pending dialogue profiles for Daru servants, guards and Cabal mages.
2. Connect witness/social heat rules to `darujhistan_mission_seed_gotm.json`.
3. Add full city guard, servant hierarchy, Gedderone rite/iconography and economy scale audits.
4. Build a small validator for NPC archetype evidence references and forbidden hidden knowledge.
5. Create first production codex entries for Darujhistan social layers after the codex schema is wired.
