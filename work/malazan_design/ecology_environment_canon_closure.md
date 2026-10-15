# Ecology And Environment - Canon Closure

Status: **closed at bounded ten-book ecology-and-environment reference scope**.

This document closes the agreed book-reference phase for fauna, flora and ecological environments in the ten supplied *Malazan Book of the Fallen* volumes. The closed scope includes:

- named and visually distinctive fauna and flora;
- predator, prey, scavenger, herd, pack and plant associations that matter in scenes;
- domestication, animal labour, hunting, fishing, fodder, crops and gathered materials;
- climate, water, soils, fire, ash, extraction, disease and battlefield aftermath as ecological pressures;
- representative urban, camp, market and refugee ecology;
- source-linked physical, sensory and behavioural descriptions;
- regional, observer and book boundaries plus explicit canonical unknowns.

It does not claim a modern scientific taxonomy, an exhaustive list of every ordinary bird or weed, complete seasonal models for every continent, or final game spawn tables. New evidence may refine a record. "Closed" means the reference architecture, major scene families, high-risk distinctions, production description contract and unknowns are in place.

## Authority And Coverage

The ecology reference has three layers:

1. [This closure](ecology_environment_canon_closure.md) is the authority for scope, attribution, description quality and production boundaries.
2. The [Ecology and Environment Scene Catalog](ecology_environment_scene_catalog.md) contains **131 unique source-linked records** and **146 direct page-text paths** across all ten books. The obsolete uncorrected batch 01 is excluded.
3. The [broad first-pass ecology bible](ecology_canon_bible.md) and [structured ecology registry](ecology_life_culture_registry_seed.json) remain useful inventories. Where they conflict with a direct scene or this closure, the direct scene and closure prevail.

The catalog includes organism records and ecological situations. Its count is not a species count: one species can appear in several relations, and one scene can describe an entire market, watershed or battlefield.

## Mandatory Description Contract

A creature, plant or environmental state intended for a bestiary, codex, level, animation, sound layer or prop set must record as much of the following as the books permit:

1. **Form and scale:** body plan, limbs, wings, hide, bark, leaf or fruit form, and scale relative to people, mounts, buildings, ships or terrain.
2. **Surface and senses:** observed colour, pattern, sheen, texture, smell, sound, heat, moisture, residue and tracks.
3. **Movement and behaviour:** gait, flight, swimming, hunting, feeding, nesting, swarming, herding, scavenging, migration, rest and response to danger.
4. **Habitat:** region, substrate, water, elevation, weather, season and scene condition. A creature seen in one place does not automatically belong everywhere similar.
5. **Ecological relations:** food, predator, prey, parasite, pollinator, competitor, carrion, disease and environmental engineering.
6. **Human or cultural relation:** domestication, labour, guard use, food, medicine, material harvesting, ritual meaning, fear, tolerance or extermination.
7. **Pressure and state:** drought, flood, fire, war, pollution, extraction, captivity, starvation, injury, contamination or local abundance.
8. **Evidence voice:** direct observation, narrator description, character expertise, folklore, insult, metaphor or inference.
9. **Unknowns:** anatomy, colour, range, life cycle, taxonomic identity or universality not established by the scene.

Final game prose may be shorter, but it must retain the organism's or place's distinctive relation. "Large desert monster" is not an adequate replacement for anatomy, movement and habitat. "Healing cactus" is not adequate when dose, numbness and lethal risk are known.

## Classification Boundaries

### Ordinary, extraordinary and intelligent life

The books do not provide a single modern biological taxonomy. Use production categories without pretending they are in-world scientific truth:

- `ordinary-or-near-mundane fauna/flora`: organisms treated as part of lived ecology, even when unfamiliar to the reader;
- `extraordinary natural threat`: organisms such as dhenrabi or enkar'al whose scale is exceptional but which are encountered as creatures;
- `domesticated or working animal`: record training and use separately from species identity;
- `supernatural manifestation`: Hounds, Deragoth, Soletaken and D'ivers forms require magic/entity records and must not become ordinary wildlife spawns;
- `intelligent people or engineered species`: K'Chain Che'Malle, Eleint and other speaking or institutional beings require species/people dossiers. Ecological facts such as food production, nests or body plan may cross-link here, but they are not bestiary animals.

An individual transformation form is not proof of a natural breeding population. A character's comparison ("like a bat", "like a dragon", "like a hawk") records perceived resemblance unless the narration supplies anatomy.

### Names and aliases

Spelling resemblance is not taxonomic proof. The catalog keeps **jegura cactus**, **jegura juice** and **Weeping Jegurra cactus** connected as candidates but not silently identical. Emrag cactus, generic cactus and other poisons remain negative controls where the scenes do not establish equivalence.

Regional common names may refer to one taxon, several related forms, a prepared product or a translated label. Store observed form and use before assigning a normalized species id.

## Fauna Dossiers

### Dhenrabi

A dhenrabi directly observed in the Kansu Sea is not a vague sea serpent. Fiddler's comparison gives a centipede-like length of roughly eighty paces; the surfaced animal has an immense head, a wide razor-like mouth, deep green segmented armour under barnacles and long chitinous limbs revealed between segments. It thrashes its head through flying fish. Characters state that dhenrabi wrap whales and ships, expel air beneath their armour and sink with prey, while Kalam calls them rare and normally absent from shallow water. Direct sight and sailor account must remain separable. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0033.txt)

**Production lock:** long segmented mass, armour, many limbs, immense mouth and maritime scale are supported. Eye form, exact limb count, juvenile form, universal colour and material yield are not fixed by this scene.

### Rhizan and capemoths

Rhizan are small batlike flying lizards seen hunting capemoths after daytime heat fades above a cracked, silver-lit basin and eroded ruins. The scene supports nocturnal predation and quick aerial movement, not a universal colour or a precise wing membrane design. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0022.txt)

Later, capemoths flit above exhausted riders while rhizan wheel among them "like miniature dragons"; armour crunch and thin metallic death-cries create a specific sound layer. The dragon phrase describes Corabb's impression, not draconic ancestry. [Scene](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0056.txt)

Capemoths also form a lethal water ecology. Drowned adults can overlap across a spring as a faintly phosphorescent grey carpet, while their larvae foul the water and are said to poison competitors. The scene makes thirst, parent bodies, larvae and water safety one system. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0255.txt)

### Bhok'arala

Bhok'arala emerge at night seeking rhizan. They are small, simian, bat-winged and tailless, with mottled tan-and-brown hides, long canines and remarkably human faces. Iskaral Pust's claims about usefulness and Servant's ancestry are character speech, not neutral taxonomy. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0089.txt)

Their production identity should preserve quick communal nuisance, climbing/flight silhouette and unsettling facial resemblance. Do not turn them into generic cute familiars, ordinary bats or a universal temple pet.

### Enkar'al

An enkar'al appears hovering beside ships with wings spanning ten paces, shimmering bright-yellow scales, a long reptilian head crowded with fangs and blinding reflection in new daylight. Its occurrence far from Raraku surprises Kalam, so this sighting is also a range exception rather than evidence that enkar'al commonly inhabit every coast. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0680.txt)

Bright yellow belongs to this observed individual. It must not become a forced species palette until broader evidence supports it.

### Bhederin

Bhederin are large herd animals with bulls and cows, hunted and managed for meat, hides and army supply. Their ecological role changes by scene: wild or semi-wild herd, Rhivi relationship, food source and mass logistical resource are not one universal domestication state. GotM observations and later Bonehunter references support scale and material importance, while exact horn form, coat and regional breed variation remain incomplete.

Asset and codex records must distinguish the living herd, carcass, processed hide, meat and metaphorical reference. A herd number or army ration calculation is a scene state, not a permanent species property.

## Fan-Depth Connected Fauna Dossiers

These five dossiers connect appearance and behaviour to habitat, food webs and human use. Character comparison and report remain attributed; no entry claims a modern taxonomy.

### Connected dossier - Rhizan and capemoths: night hunt and poisoned water

**Recognizable identity, habitat and behaviour (`dhg` / `bh`, `scene-audited`, high confidence):** after the heat and bloodflies recede, occasional capemoth swarms cross a silver-lit cracked basin while batlike rhizan lizards feed on them above eroded mudbrick ruins, windblown sand and brush. “Batlike” fixes a comparison and aerial silhouette, not exact anatomy or colour. [Odhan night ecology](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0022.txt) During Leoman's retreat, capemoths flit over exhausted riders and rhizan wheel among them; the audible layer is crunching carapace and thin metallic death-cries. Corabb's “miniature dragons” is battlefield-inflected perception, not ancestry. [Retreat well hunt](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0056.txt)

**Life-cycle risk and human relation:** at a desert spring, drowned adult capemoths overlap wing-to-wing into a faintly phosphorescent grey surface carpet. Baudin identifies larvae feeding on parent bodies and says their waste poisons the water against competitors for about a month. Felisin's thirst makes the danger immediate, while Baudin supplies the field claim. [Fouled spring](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0255.txt)

**Limits, observer bias and state gate:** nocturnal predation and the observed water state are safe from `dhg`; the retreat soundscape from `bh`. Baudin is competent but not a laboratory authority, and Corabb moralizes the hunt as an echo of war. Rhizan nest, reproduction, resting posture, exact wing plan and range are unknown; capemoth larval appearance, poison chemistry, normal lifespan and whether every swarm produces a lethal spring are unknown.

**Game adaptation, separate:** a dusk activity schedule, predator/prey ambient event and inspect-before-drinking hazard can be designed from these scenes. Spawn ratios, poison damage, water recovery timers and dragon-like visuals beyond the comparison are invented mechanics.

### Connected dossier - Dhenrabi: leviathan form and contested normality

**Recognizable identity and material form (`dhg`, `scene-audited`, high confidence for the individual):** a surfaced dhenrabi has an immense head, wide razor-like mouth, deep-green segmented armour beneath barnacles and long chitinous limbs exposed at each visible segment. It thrashes through arm-length flying fish and then cuts sinuously through waves toward a small vessel. [Surface sighting](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0033.txt) [Attack approach](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0034.txt)

**Habitat, predation and human relation:** Kalam expects dhenrabi in Seeker's Deep, calls them rare and says they are not seen in shallow Kansu water. Fiddler compares one to an eighty-pace centipede and reports that dhenrabi wrap whales or ships, expel air beneath armour and sink with prey. The directly observed individual appears larger than his estimate and is then recognized as a Soletaken form. This makes it strong visual evidence but unsafe as a normal specimen or natural-behaviour baseline.

**Limits, observer bias and state gate:** the encounter is safe from `dhg`. Fiddler and Kalam speak from sailor/campaign knowledge; size, ship attack and range partly remain report, while mouth, armour, barnacles, limbs and feeding are direct sight. Exact limb count, eye form, ordinary adult size, juvenile state, reproduction, depth tolerance and harvestable material are unknown.

**Game adaptation, separate:** use the scene for one high-risk encounter or lore silhouette, with the Soletaken status gated. A generic ocean population, crafting drops, fixed boss length or universal ship-sinking attack would require new design labels.

### Connected dossier - Bhok'arala: cliffside night foragers, not generic familiars

**Recognizable identity and behaviour (`dhg`, `scene-audited`, high confidence):** bhok'arala move from stone at night as rhizan emerge to feed. They are small and simian, bat-winged, tailless, mottled tan and brown, long-canined and unsettlingly human-faced. [Night emergence](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0089.txt) The scene supports agile climbing, flight and opportunistic presence around Iskaral Pust's tower; it does not prove a single formal domestication system.

**Habitat and cultural relation:** stone refuge, rope access and the surrounding rhizan hunt connect them to a nocturnal cliff/ruin niche. Iskaral says a few have proved useful and alleges a relationship between Servant and bhok'arala. Those statements belong to an unreliable, self-dramatizing High Priest and cannot establish ancestry, intelligence class, ownership or species-wide service behaviour.

**Limits, observer bias and state gate:** the physical description and emergence are safe from `dhg`; Pust's explanatory claims must remain quoted or attributed. Nest construction, diet beyond seeking rhizan, sex differences, vocalization, social hierarchy, geographic range and the relation between wild populations and later trade/Shadow contexts remain unknown.

**Game adaptation, separate:** communal scrambling, brief glides or flights and intrusive human-like faces can support ambient animation. Companion behaviour, taming, inventory use and comic “monkey” characterization must be authored as adaptation or specific-character state, never generalized from Pust.

### Connected dossier - Enkar'al: desert-associated aerial predator in an anomalous coast encounter

**Recognizable identity and active form (`dhg`, `scene-audited`, high confidence for the individual):** an enkar'al takes form hovering beside ships with a roughly ten-pace wingspan, bright-yellow shimmering scales and a long reptilian head crowded with fangs. Its talons crush through chain and helmets, its wings thunder while hovering, scale breaks Kalam's knife, and cut wing membrane disrupts flight. [Appearance](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0680.txt) [Close combat](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0681.txt)

**Habitat and human relation:** Kalam is startled to see it so far from Raraku, calls enkar'al rare even in their desert home and regards them as mortal but notoriously difficult to kill. The individual appears during an attack involving sorcery, so the scene does not establish ordinary coastal dispersal, hunting or a natural association with pirates.

**Limits, observer bias and state gate:** the encounter is safe from `dhg`. Wingspan is scene narration, while rarity, mortality and range come through Kalam's knowledge. Bright yellow may belong only to this individual or manifestation. Natural diet, nesting, reproduction, normal locomotion in desert terrain, summoning mechanism, stable population range and degree of intelligence remain unknown.

**Game adaptation, separate:** treat this as an exceptional encounter profile, not routine desert wildlife. Flight path, armour values, summoner control, loot and a universal yellow palette are adaptation unless another audited scene supports them.

### Connected dossier - Bhederin: herd mass, Rhivi mobility and full-carcass economy

**Recognizable identity and herd behaviour (`gotm` / `bh`, `scene-audited`, high confidence):** on the Genabackan plain, bhederin arrive as dust, regular earth-rumble and massive shapes. Paran sees huge shaggy bodies with humped, reddish-brown dust-caked backs in a herd said to reach immense numbers. [Herd arrival](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0493.txt) Rhivi figures rise from their backs with lances; the animals tolerate them as if they were tick-birds, and one warrior wears bhederin hide. [Rhivi relation](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0494.txt)

**Defence, hunting and material use:** Samar Dev warns that they are faster and more agile than they look. Bulls protect females and calves, while a separated female can knock down and trample horse and rider. Karsa wants meat and a hide; nearby hunters have driven at least two hundred over a cliff, strip them to bone and boil the bones. [Hunt reasoning](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0620.txt) [Herd defence](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0621.txt) Other observed states include sun-dried meat strips as monotonous travel food and dried dung used sparingly as desert fuel. [Travel ration](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0250.txt) [Dung fuel](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0817.txt)

**Cultural relation, observer bias and book-state gate:** the `gotm` encounter proves one Rhivi herd relationship but not ownership in a modern ranching sense. Paran begins from tales and danger; Samar's “fringe tribe” judgments around the later mass hunt are outsider speculation and must not define the hunters' history. Herd silhouette and Rhivi riding are safe from `gotm`; detailed hunt, ration and fuel uses require `bh` or `hoc` as linked.

**Limits and unknowns:** reddish-brown may combine coat and dust. Horn or antler form, sex differences, breeding season, migration route, ordinary herd size, Rhivi control method, slaughter frequency, hide processing and whether every region uses dung as fuel are not established.

**Game adaptation, separate:** a moving herd can be a navigational hazard, transport ecology and supply opportunity, but ownership rules, hunting minigame, carcass yields, route schedules and faction bonuses are new design. Keep live animal, mounted relationship, carcass, hide, ration and fuel as separate states.

### Tenag, okral and agkor

These names require separate records until scenes prove synonymy, sex/age stages or regional naming. Their burden, food or cultural roles may be supported without settling modern taxonomy. Never merge them merely because all are large unfamiliar animals.

### Dogs, horses, camels, oxen and working animals

Ordinary animals are not generic background loops:

- A Sialk Odhan trader camp combines horses, camels, carts and dogs within rain, mud, hides, smoke, food and commerce. The rain masks Duiker from the dogs; it does not prove every camp dog is formally trained. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0044.txt)
- Teblor riders wipe tired horses with wet moss and leave them unhobbled to walk and stretch. The scene establishes practical care but not a universal Teblor veterinary rule. [Scene](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0037.txt)
- Drene war-dogs, compact Awl herder dogs and larger dray dogs have distinct work histories and combat performance. Drays pull carts or sleds and are trained against wolves; handlers can recall war-dogs. [Scene](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0056.txt)
- A scarred, three-legged Uryd village dog lives near but outside the pack, avoids people and horses, and survives because elders call it god-touched. Scars, lithe movement and tolerated exile are observed; bitterness, sorrow and divine status are interpretations. [Scene](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0026.txt)

Training, fatigue, tack, feed, social tolerance and handler response therefore belong in the animal state record.

## Flora And Material Plants

### Leadwood

Leadwood is a living tree and stand, not only a material label. DHG supports green-leaved rows near vineyards and a dead, skeletal stand at marsh or old-oxbow terrain used as a tactical edge. Leaf shape, bark, height and normal seasonal appearance remain unknown. Living cultivated row, dead wetland stand and processed leadwood must be separate states.

### Bloodwood and blackwood

These plants cross into the item/material bible. Ecology records habitat, living form, harvesting and cultural relation; item records cover processed armour, weapon or timber state.

- Bloodwood must not be inferred from every red or hard wooden object. Teblor use and blood-oil treatment do not by themselves provide a complete natural tree description.
- Blackwood remains linked to Edur/Shadow contexts and should not become a generic black-barked forest biome without scene evidence.

### Jegura and Weeping Jegurra

Mappo carries a blade of jegura cactus and squeezes juice onto hot, septic punctures. Numbness permits movement, but use is limited to once a day because the effect may spread to heart and lungs; flies may be made thirstier. This is pain suppression with severe risk, not wound healing. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0083.txt)

Weeping Jegurra is prepared differently: beads sweated from prickly blades after days of saturation with water and the Eight Spices. Accidental contamination by a drowned venomous spider turns the preparation fatal. This supports cultivation/preparation, contamination and ritual-social use, but not automatic identity with Mappo's carried jegura blade. [Scene](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0887.txt)

**Production lock:** show blade, expressed liquid, prickles and preparation where supported. Plant height, flower, fruit, natural range and alias relationship remain unknown.

### Rustleaf, durhang and other processed plants

Processed substance and living plant are separate evidence layers.

- Rustleaf appears as smoke and tea; the tea is described through violent stimulation, vomiting and insect-killing use, while the living plant remains visually undescribed in the reviewed scene.
- Durhang has smoke, wine-soaked and other preparation contexts, but these do not reveal one complete plant morphology.
- D'bayang poppy, fat root, gaenth berries, cullan moss, bitter vine and blueleaf retain the scene's preparation, fodder, material or bodily use without invented botanical plates.

An inventory substance may be richly described from processing and handling even when the living plant must remain visually conservative.

### Black grain and gathered wetland food

The Anibar gather elongated mud-coloured grains from reed beds in lake shallows. Stalks are beaten so grain falls into long narrow boats amid webs, spiders and tiger-flies. Juniper branches are worn around the head against biting insects. Samar Dev's impulse toward more efficient exploitation is explicitly her viewpoint, contrasted with taking too little to scar the landscape. [Scene](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0873.txt)

This is a complete environmental production loop: lake, reeds, boats, beating sticks, insects, gathered grain, repellent practice and a moral contrast over extraction.

### Lightless fungi and plants

K'Chain city chambers contain vats of fungi and alien plants that appear not to need light, alongside orthen nests, food stores, frozen meat and manufactured goods. These are observed components of an engineered urban food/storage system. Species names, photosynthesis substitute, nutritional role and whether every vat holds food remain unknown. [Scene](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0497.txt)

## Domestication, Herds And Labour

Domestication must be stored as a relationship among species, people, task and scene, not as a permanent binary flag.

- horses can be riding mounts, captured remounts, exhausted campaign losses, armoured cavalry assets or animals under camp care;
- camels may appear in trader logistics without the scene specifying whether they carry riders, packs or carts;
- oxen can pull wagons, form corrals or structure camp placement;
- bhederin, myrid and rodara may be herd, food, captured supply or battlefield remains;
- dogs can guard, herd, pull, hunt wolves, fight, scavenge, warn, accompany or become feral under starvation.

Every state should retain tack, handler, fatigue, food/water access, injury and current ownership where the scene provides them.

## Agriculture, Food And Plant Labour

Edur village fields use rich black soil and a raised track. Trull expects roughly thirty plant types by midsummer for food, medicine, fibre and livestock feed; flowering plants draw bees whose honey and wax are harvested. Women oversee enslaved labour, men cut timber or hunt, and ships harvest sea and shoal resources. War has disrupted this system and brought hunger. [Scene](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0027.txt)

This scene forbids several simplifications: the fields are mixed rather than one crop, production is gendered and coerced, bees connect crop and material economy, and political violence alters food security.

Darujhistan's market joins smoked fish and flies, cheeses and fermented milk in clay jugs, bitter fruit, sweet tubers, apples, pastries, sweets, wood carts, farmers and thieves. It supports a multisource urban food ecology, not exact local origin for every sold product. [Scene](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0367.txt)

## Climate And Biomes

Biomes are scene states plus longer regional patterns, not fixed colour palettes.

- Hissar can receive heavy coastal rain that sends water down cobbled slopes, sags awnings and strips garden flowers, while its edge quickly becomes ochre leaf, broken pottery, desert scrub and dirty standing water. One storm is not a complete annual climate.
- Raraku and adjacent Odhans combine heat, night cold, wells, wind-blown sand, cracked pans, scrub, ruins and episodic water. "Desert" must not erase local hydrology or old settlement layers.
- prairie, marsh, oxbow, cedar/redwood valley, tundra, ice-field edge and coastal approach each require substrate, visibility, weather and movement consequences rather than colour alone.

Weather affects sound, scent, tracks, fatigue, animals, weapons, supply and visibility. Those effects should be authored together.

## Water, Hydrology And Coasts

Water is route, barrier, habitat, contamination risk and social resource.

- springs may be hidden, seasonal, fouled or lethally colonized;
- river fords change tactical frontage and may be modified or destroyed;
- oxbows, floodplains and marsh grasses create concealment and unstable footing;
- coastal water connects fishing, shipping, sea harvest and predators;
- urban canals can become viscid with dust and rubbish and host insects or other scavenging life.

Do not render every water body as clean blue navigable terrain. Record current, depth clues, bank, substrate, smell, visibility, drinking safety and who controls access.

## Extraction And Damaged Landscapes

Mining, quarrying and harvesting alter land and people.

- otataral mining requires its own island, labour, exposure and material records; magical suppression does not replace dust, heat, excavation and bodily cost;
- gravel, limestone and other quarries show cut faces, spoil, transport and coercive labour rather than a decorative rock pit;
- gathered food and timber can be described as low-impact, intensive or contested only where the viewpoint and visible scars support the claim;
- Samar Dev's resource calculations and the Anibar's light footprint are intentionally contrasted, but neither becomes a universal moral taxonomy for their peoples.

Extraction records require resource, method, labour relation, landscape scar, waste, transport and observer.

## Illness, Parasites And Bodily Ecology

Bodily ecology overlaps medicine but answers different questions: source, vector, symptoms, environment, transmission concern and community response.

Bloodflies, ordinary flies, insects, contaminated water, smoke, starvation, heat, cold, parasites and battlefield remains act on bodies. A healer's treatment belongs to the medicine bible; the organism or environmental pathway remains here. Character uncertainty must survive: a "stomach bug" may be suspected while trauma or food is another explanation.

Do not create named diseases from symptoms alone. Do not infer contagion, immunity or species-wide resistance without a scene.

## Fire, Smoke, Ash And Battlefield Ecology

Fire is process and aftermath, not an orange overlay:

- source and fuel determine flame and smoke;
- wind, enclosure, dry vegetation and built material change spread and survival;
- smoke changes breathing, vision, direction and animal behaviour;
- ash, char, rendered fat, corpses, flies, carrion birds and polluted water continue after flame;
- battle removes herds, creates scavenger opportunities and can convert camp or field into disease pressure.

The 25-record fire/ash batch spans all ten books and must remain scene-specific. Sorcerous fire, mundane combustion, munition fire and metaphorical descriptions are separate causes even where the resulting smoke or burn scar looks similar.

## Urban, Camp And Refugee Ecology

Human space contains food webs and animal labour.

- In Darujhistan, magic-induced disturbance can set dogs fighting, panic a cat, make horses shy, drive rats along gutters and fill a rider's face with flies. The animals' behaviour is observed; Spindle's role is the soldiers' experienced explanation. [Scene](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0131.txt)
- Markets support flies, rats, dogs, scraps and theft alongside crops and preserved food.
- Camps concentrate mounts, manure, fodder, cooking smoke, water demand, insects, carrion and guard animals.
- War-dog attacks and captured herds show ecology used as military force and prize.
- Refugee roads can lose livestock and produce huge packs of gaunt, fearless dogs. The scene does not establish whether they began wild, domestic or abandoned. [Scene](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0021.txt)
- A post-battle Bonehunter camp leaves slack tents and equipment among rodara bones, boiled myrid vertebrae and reeking vomit holes; animals are driven toward slaughter as soldiers debate illness and trauma. [Scene](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0157.txt)

Ambient life should react to food, water, waste, weather, violence and magic instead of looping without relation to the scene.

### Major lived-space ecology locks

- **Darujhistan (`gotm`, `scene-audited`):** smoked fish draw flies; carts bring dairy, crops and firewood; food theft and dense bodies move through the same market. At the wall, mud, beggars, dawn carts, dogs and ratters form another ecology. [Market](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0367.txt) [Wall edge](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0160.txt) Kruppe notices food and Gear notices animals that fear him, so neither scene measures ordinary abundance. Waste collection, pest density and seasonality remain unknown.
- **Letheras (`mt` to `dod`, `scene-audited`):** market leavings feed human scavenging, rats and dogs; rubbish and warehouse crates crowd Cul Street around people sleeping in a wall niche. [Leavings](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0087.txt) [Cul Street](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0093.txt) By `dod`, heat, stagnant opaque canal water, dust, rubbish, winged insects, crickets, water reek, bridge traffic and a night market create a later urban-water state. [Canal](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0048.txt) The scene does not establish toxicity, disease incidence, canal depth or a citywide sanitation regime.
- **Hissar and caravan edge (`dhg`, `scene-audited`):** exceptional rain turns cobbled slopes, gutters and the desert edge into fast water and dung-stained mud, while donkeys and sway-backed horses remain in sparse streets. [Hissar rain](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0043.txt) At the adjacent trader camp, horses, camels, carts and alert dogs concentrate with smoke, food, drink and human traffic. [Trader camp](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0044.txt) This supports a storm-state ecology, not a wet baseline for Seven Cities.
- **Ehrlitan and retreat route (`bh`, `scene-audited`):** red sandstone dust coats humans, goats, horses, oxen and wagon beds at the city gate. [Ehrlitan](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0032.txt) At a retreat well, repeated remount loss, exhausted horses, capemoths and hunting rhizan show water and animal depletion inside a mobile military ecology. [Well](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0056.txt) The pages do not establish fodder quantities, well recharge or whether the flying predator-prey display is seasonal.

The joined social interpretation and strictly separate adaptation limits are recorded in the [material-society dossiers](everyday_life_law_class_religion_bible.md#scene-audited-material-society-dossiers).

### Wave 04 city and mass-camp ecology locks

- **Malaz City:** `gotm` birds and bats occupy a reused fort stable above a silt-heavy urban river; smoke from the Mouse crosses the sea breeze. [Scene](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0003.txt) This is a riot-weather interaction, not a normal air-quality baseline. `bh` fire, corpses and death-reek are a separate violence state. [Scene](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1485.txt)
- **Unta:** `dhg` Season of Rot brings extraordinary flies from the capital toward bay salt marshes and sunken islands; execution blood, priestly procession, dog distress, abandoned mule and removal labour share Judgement's Round. [Season](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0003.txt) [Round](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0008.txt) Do not infer insect species, disease vector or normal recurrence from ritual naming alone.
- **Capustan:** `moi` wells, sandpits, farms and Catlin-side settlement form the pre-siege human ecology; a besieged inn shows food scent, mouse, cat, smoke and watered drink under depletion. [Urban water/farms](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0271.txt) [Inn](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0508.txt) The pages do not establish potable quality, harvest yield or citywide pest pressure.
- **Black Coral:** `tth` fish supply is altered by Nightwater: a trawler is lost, nets become dangerous, and terror drives cadaver eels to the surface for hook-and-line capture. [Scene](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0073.txt) Tavern salamanders among spilled ale are a separate indoor micro-ecology. [Scene](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0078.txt) Do not normalize Nightwater organisms outside the stated transformed water.
- **Refugee/army camps:** `corpus-sampled`. Blood-soaked mud, cattle, flies, birds, rhizan, capemoths, slaughter, marrow/oats, human illness, vomit holes, insects and animals driven to slaughter are consequences of concentrated bodies and supply under attrition. [Chain ford](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0358.txt) [Chain slaughter](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0446.txt) [Bonehunter aftermath](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0157.txt) Cause of the Bonehunters' sickness remains narrator inference, not diagnosis.

For perspective, political control, book-state routes, unknowns and separate adaptation rules, see the [Wave 04 dossiers](everyday_life_law_class_religion_bible.md#malaz-city-port-beneath-a-decaying-imperial-origin).

## Ten-Book Ecological Spine

| Book | Audited anchor | Production significance |
| --- | --- | --- |
| `gotm` | Darujhistan market food, flies, crops, dairy, timber and theft | urban ecology is supply, class and waste, not decoration |
| `dhg` | Odhan ruins with rhizan/capemoths; trader camp; dhenrabi; jegura; fouled spring | desert contains ruins, water cycles, caravans and highly specific organisms |
| `moi` | urban animals reacting around Spindle; caravan/camp animals and forest pressures | magic, transport and city fauna interact physically |
| `hoc` | horse care with wet moss; wet lowland paths, dogs and forest substrate | travel ecology includes care, tracking and footing |
| `mt` | Edur mixed fields, bees, livestock feed, forest and sea harvest | agriculture, coerced labour, politics and hunger form one system |
| `bh` | exhausted campaign horses beneath rhizan/capemoth predation; Anibar black grain | army attrition and low-impact gathering create contrasting pressures |
| `rg` | Drene war-dogs against Awl herder/dray dogs and captured herds | breeding and animal labour become military doctrine and conquest |
| `tth` | scarred three-legged Uryd dog tolerated as god-touched | observed body, social belief and animal status remain distinct |
| `dod` | starving refugee roads with gaunt dog packs; lightless K'Chain cultivation | collapse reshapes domestic animals while engineered ecology supports a city |
| `tcg` | traumatized army camp with animal remains, insects, slaughter and illness | aftermath ecology exposes supply, waste, trauma and bodily risk |

## State, Ownership And Spoiler Rules

Each production ecology record must carry:

- `entityOrSystemId`;
- `bookId`, scene and direct source path;
- region/place and present environmental state;
- direct physical and behavioural observation;
- observer or speaker and interpretation status;
- human/cultural use or pressure where applicable;
- `safeVisibleFromBook` and a non-spoiling fallback;
- canonical unknowns and forbidden generalizations.

A later revelation about a creature, transformed being, land or ecological catastrophe must not leak into an earlier bestiary entry. A dead animal, trained animal, wild herd and processed material are separate states or linked records, not cosmetic variants.

## Canonical Unknowns

The following remain deliberately unresolved:

- a complete modern taxonomy and evolutionary tree;
- universal colours, sexual dimorphism and juvenile forms for most named fauna;
- exact range and migration for many extraordinary animals;
- whether several similar common names are true aliases;
- full living morphology of plants mostly seen as processed substances;
- annual climate normals and seasons for every region;
- exact hydrological maps, water depths and reliable drinking-water tables;
- extraction totals, crop yields, herd conversion rates and population densities;
- universal behaviour of animals affected by warrens or supernatural beings;
- game spawn frequency, loot, harvest yield, damage, taming, crafting or respawn logic.

These are future targeted research or game-design questions, not permission to fill gaps with standard fantasy assumptions.

## Closure Matrix

| Area | Coverage | Closure decision |
| --- | --- | --- |
| Description and attribution standard | anatomy/form, senses, behaviour, habitat, relations, use, pressure, observer, unknowns | closed |
| Ten-book catalog | 131 unique records / 146 direct paths / all ten books | closed at representative source-linked scope |
| Named fauna | major mundane and extraordinary forms plus alias and range controls | closed at major-family scope |
| Flora and material plants | living form separated from processed substance/material | closed at major-family scope |
| Domestication and animal labour | mounts, packs, guards, herds, draught and care states | closed at relationship scope |
| Agriculture and gathered foods | crops, wetland gathering, bees, mixed production and labour | closed at representative scope |
| Climate and biomes | sensory scene states and movement/supply pressure | closed at representative scope |
| Water and coasts | route, habitat, contamination, ford, floodplain, canal and sea | closed at representative scope |
| Extraction | mining/quarry/gathering pressure, labour and scars | closed at representative scope |
| Illness and bodily ecology | environmental sources, vectors, symptoms and uncertainty | closed at representative scope |
| Fire/ash/battlefields | 25 source-linked scenes and cause-separation rules | closed at representative scope |
| Urban/camp ecology | 20 source-linked scenes and reactive-system rules | closed at representative scope |
| Intelligent species and character transformations | boundary and cross-links only | deferred to species/character audits |
| Game mechanics | spawning, taming, damage, yields, crafting, simulation values | deliberately deferred |

## Production Rule

No creature, plant, biome, farm, water feature, disease source or battlefield aftermath becomes canon-approved merely because it looks plausible. It needs a source scene, book gate, observer status, environmental relation and explicit unknowns. Simplicity of art is welcome; generic ecology where the books are specific is not.
