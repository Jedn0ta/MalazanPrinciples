# Items, Materials And Substances - Canon Closure

Status: **closed at bounded ten-book inventory-and-description scope**.

This document closes the book-reference phase for objects, equipment, materials and substances in the ten supplied *Malazan Book of the Fallen* volumes. It does not claim that every unnamed cup, nail or garment in 12,673 pages has become a separate database record. The closed scope is:

- named, plot-bearing and identity-bearing objects;
- materials and substances whose behaviour matters to a scene;
- recurring military, ritual, medical, writing, travel, food and domestic object families;
- representative ordinary objects needed to keep environments and inventories materially credible;
- the object's directly supported appearance, handling, owner or institution, observed state and limitations;
- a source-linked scene catalog that samples all ten books and can be expanded without changing this architecture.

The source corpus remains the final authority. A new scene may correct an entry. "Closed" means the agreed reference structure, major families, high-risk distinctions, description standard, chronology rules and canonical unknowns are in place; it does not turn silence into fact.

## Authority And Coverage

The item reference now has three layers:

1. [This closure](item_material_substance_canon_closure.md) defines what may be asserted, how an object is described and where uncertainty belongs.
2. The [source-linked scene catalog](item_material_substance_scene_catalog.md) contains **109 scene records** and **127 direct page-text links** across all ten books. Each record preserves physical evidence, handling, user/context, observed state and unknowns.
3. The [legacy item bible](item_canon_bible.md), [57-item registry](item_registry_seed.json) and [57-record visual audit](item_material_visual_audit_seed.json) provide broad families and production data. They are subordinate to a direct scene and to this closure when wording differs.

The 57 registry records and 109 catalog records overlap. Their sum is not a count of unique objects: a named object may have several states, and one scene record may describe a family or a group of containers.

### Evidence states

- `scene-audited`: the page and surrounding scene were read for the asserted detail.
- `source-linked`: supplied page paths exist and the record is suitable for review, but mechanical link validation is not literary approval.
- `corpus-sampled`: repeated searches support the family, while exact universality remains unproven.
- `unknown`: the books do not safely establish the detail. It is not permission to invent one.

The catalog is deliberately more expansive than the central evidence index. Direct links remain beside each object instead of inflating one summary claim into hundreds of repeated references.

## Mandatory Description Contract

An object that can be seen, examined, carried, equipped, consumed, opened or recorded in the game needs a production description, not a label plus an effect. Write as much of the following as the books support:

1. **Silhouette and scale:** shape, mass and relation to a hand, belt, body, pack, room, wagon or ship.
2. **Construction:** material, joins, wrapping, fastenings, edge, mouth, lid, handle, suspension and visible repair.
3. **Surface and age:** roughness, polish, staining, soot, grease, corrosion, bleaching, dents, cracks, wax, dust or worn contact points.
4. **Handling:** how it is carried, worn, drawn, opened, maintained, lit, poured, read, deployed, repaired or discarded.
5. **Sensory behaviour:** only attested sound, smell, light, heat, cold, residue, weight and bodily sensation.
6. **Ownership and social meaning:** who uses it, who is allowed to use it, whether it marks rank, trade, cult, memory, debt, captivity or belonging.
7. **Scene state:** intact, depleted, sharpened, damaged, hidden, inherited, contaminated, active, broken, buried, consumed or abandoned.
8. **Limits:** what the text does not tell us, especially colour, ornament, dimensions, recipe, mechanism and universality.

A final inventory tooltip may be shorter, but must preserve the object's most distinctive material fact and its lived context. Do not replace them with rarity language such as "epic", a generic glowing outline, an invented maker's mark or an unexplained magical aura.

### Prose test

Weak: "An otataral dagger that blocks magic."

Canon-safe source prose: "A leather-gripped long-knife whose dull, slightly rough edge demands constant attention. Kalam judges the rust-coloured metal a poor blade material: it cuts raggedly, needs repeated sharpening and may grow brittle. Its relation to sorcery is real, but the knife is still an awkward physical tool, not a clean beam of anti-magic."

Weak: "Powerful tribal sword coated in berserker oil."

Canon-safe source prose: "A massive bloodwood blade polished to a deep red that is almost black. Blood-oil has hardened in the grain until the edge looks nearly translucent; old damage survives as slight rippling rather than bright chips. The painted warcrest seems to float over the glassy surface. When Karsa tastes the bitter oil, the scene records heat, a pounding heart and a red haze, not a tidy beneficial status."

## Divination, Fate And Knowledge Objects

### Deck of Dragons

The Deck is a handled and laid-out set of cards used for readings whose meanings depend on relations, roles and movement, not a stable collectible-card ruleset. The books privilege the danger and interpretation of the reading over a single universal card-back, border or illustration canon. A Deck may therefore look worn and repeatedly handled, but exact dimensions, stock, reverse design and complete iconography remain unknown unless a particular scene supplies them.

**Description lock:** show a physical reading in progress: hands, placement, hesitation, a surface and the reader's response. Do not make every card visibly emit magic. Do not expose later Houses, occupants or transformations before their book gate.

### Holds, Tiles and the Cedance

The Tiles belong to an older divinatory order than the Deck. The Cedance is architectural and spatial: its force comes from a chamber or floor whose marked positions are occupied and interpreted, not from treating it as a reskinned hand of tarot. Portable casting pieces can exist where supported, but must not collapse the full Cedance into a pocket Deck.

**Description lock:** stone weight, placement, abrasion and architecture take priority over colourful spell effects. Exact symbols are state- and scene-dependent.

### Bones, silt and knots

Knucklebones, burnt bones or scapulae, patterns in silt and apparently random knots demonstrate that divination is not owned by one standardized object. Their material poverty is important: a cracked bone, disturbed surface or tied cord becomes meaningful through practice and interpretation. They are not interchangeable crafting ingredients and do not automatically produce a true answer.

## Physical Materials

### Otataral

Otataral must be recorded by **form**, because ore, dust, weapons, the island environment and bodily exposure are not one item with one effect.

- Kalam's long-knife has leather-bound grips and a slightly rough edge. He regards otataral as poor weapon metal: ragged cutting, constant sharpening and later brittleness matter as much as magical suppression. [Scene](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0858.txt)
- His recollection links hot otataral dangerously with Moranth munitions, especially burners and flamers, and notes that dust enters weapon work only after the iron has cooled. The exact reaction is withheld. [Scene](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0859.txt)
- Lorn's sword changes state across the series; a later shattered, hide-wrapped rust-hued shard is not an intact sword variant and must not share one timeless asset or tooltip with the earlier weapon.

**Unknowns:** one universal colour under every light, exact alloying procedure, a numerical radius and a rule that every magical being reacts identically.

### Bloodwood and blood-oil

Bloodwood is not generic red timber. In Karsa's handled weapon it is deep red to almost black, glassily polished, marked with a painted warcrest and altered at the edge by hardened blood-oil. Neglected bloodwood armour can bleach grey and appear starved before oiling. The material, oil, Teblor scale and cultural practice belong together but should still be stored as distinct evidence fields.

Blood-oil can be a pungent salve in a small jar, rubbed into wood, armour and a blade. On Karsa, tasting the bitter oil produces pounding heart, bodily fire, lust or rage and red-hazed perception. Claims of repair or action on broken flesh remain scene-bound; the text does not license a clean healing potion or a universally safe berserk buff.

### Blackwood, jade, Omtose ice and Tellann ash

These are high-risk material families because ordinary visual shorthand can falsify their ontology.

- **Blackwood** remains tied to its Edur/Shadow-associated contexts; do not turn every dark wooden object into blackwood.
- **Jade** may be object, material and cosmological presence depending on scene. Scale and state are mandatory; "jade" is not a universal gem-loot tag.
- **Omtose ice** can function as made environment, imprisonment, barrier or residue of power. It is not ordinary blue ice with a glow shader.
- **Tellann ash** carries action, aftermath and preservation contexts. Loose ash, ritual consequence and a persistent object-state must not be conflated.

## Substances And Bodily Effects

### Durhang

Durhang is socially handled and bodily unpleasant. In heavy enclosed use its smoke is described as near-liquid, numbing and phlegm-producing; tolerance can blunt the desired effect while leaving the numbness. Elsewhere Leoman uses wine-soaked durhang in a hookah whose hard-wood mouthpiece is carved and stained magenta, while firelight catches dark red, glistening eyes. Tavern air can mix durhang with lamp smoke, rustleaf and itralbe. These observations do not prove one recipe or one pharmacological action for every preparation.

**Player-facing requirement:** a durhang entry must mention preparation and scene context. Never write only "+calm" or "+focus". Dependence, tolerance, dirt, cough, impaired judgement and social setting are part of the object.

### Rustleaf and itralbe

These are attested smoke/substance terms, but their exact botanical form and separated effects are less secure than durhang's scene evidence. Their entries should describe what is present in the air or vessel, attribute interpretation to the observer and preserve uncertainty over preparation. No invented leaf colour, flower, origin region or alchemical recipe.

### Carelbarra honey, fat root and the Eight Spices

These substances belong to particular scenes of ingestion, endurance, commerce or danger; none should become a generic fantasy consumable merely because it can affect a body. The item record must retain taste/texture, preparation, who administers it, why, and the cost or uncertainty observed in that scene. A bodily effect is not automatically medicine, and a culturally known use is not automatically safe for every species.

### Medical preparations

Herbs, poultices, salves, tinctures, bandages and emergency preparations remain physical care even where healers and Denul exist.

- Lorn cleans a wound and prepares herbs and a poultice from her saddlebag while fearing infection; the scene does not erase dirt, pain or time. [Scene](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0480.txt)
- Heboric's small, black, stoppered bottle contains a bitter tincture used one drop at a time on bloodfly wounds. Vessel, dose and parasite context matter. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0194.txt)
- Deadsmell's wooden death-keeper's box contains herbs, elixirs and knives, including a brain-scoop. It is occupational equipment, not a standardized red-cross kit. [Scene](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0531.txt)
- Splints may be improvised from available straight supports or bones. Their ugliness and scarcity are part of the scene, not an asset error.

**Description lock:** specify vessel, dose, smell/taste where attested, procedure and limits. Do not claim full healing, regeneration, resurrection or painless recovery without a direct scene.

## Moranth Munitions

Moranth munitions are dangerous physical ordnance. They are packed, carried, counted, depleted, thrown or emplaced; they are not spell icons.

Fiddler opens a crate gingerly after being warned against jostling it. Inside are seven cussers, thirteen masonry crackers and four flamers. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0762.txt) Elsewhere thrown munitions arc into formed troops; explosions, screams and the disintegration of a line are witnessed, while massed cussers can obliterate a road section. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0526.txt)

Keep the subtype distinctions and their evidence gates in [Moranth Munitions Canon Bible](moranth_munitions_canon_bible.md). Where casing shape, fuse, marking, payload chemistry or exact blast radius are not described, iconography must use conservative silhouette differences recorded as game design, never retroactively as book fact. Heat interaction with otataral remains specifically dangerous and incompletely explained.

## Fan-Depth Connected Material Dossiers

These dossiers promote five high-risk families from catalog entries into usable descriptions. They remain bounded observations, not complete recipes or universal specifications.

### Otataral: handled forms, labour and unsafe heat

**Recognizable identity and sensory/material form (`hoc`, `scene-audited`, high confidence):** Kalam's otataral long-knife has leather-bound grips, checked hilt and pommel fittings and a slightly rough edge. The metal cuts raggedly, needs sharpening even without recent use and tends to become brittle with age. The scene also remembers otataral as regulated material: Seven Cities highborn once used it chiefly in armour, and imperial control tightened access. [Blade inspection and social history](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0858.txt)

**Use, handling, limits and risk:** weapon work does not mean ordinary ironwork. Kalam knows weapons are quenched in otataral dust only late, once the iron has lost its glow. He links hot otataral to dangerous interaction with Moranth burners and flamers and to a still less disclosed reaction when magic is applied. Prolonged skin or lung exposure is described as variable and unpredictable, and Elder magic may defeat the expected suppression. [Heat and dust handling](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0859.txt) The text does not disclose ore texture, dust grain, forge dose, alloy ratio, safe exposure time or a single physiological outcome.

**Observer bias, book state and spoiler gate:** Kalam is an experienced user and surviving witness, not a metallurgist writing a controlled account; he and Quick Ben deliberately withheld detail from official reports. The physical blade and hazardous handling are safe from `hoc`; do not turn his guarded recollection into a public recipe or project one weapon's wear onto every otataral form.

**Game adaptation, separate:** use maintenance, brittleness, exposure and restricted supply as design constraints only after mechanics are authored. An anti-magic radius, elemental reaction table, crafting temperature and universal resistance values would be game inventions and must be labelled as such.

### Moranth munitions: packed ordnance and sapper logistics

**Recognizable identity and material logistics (`dhg`, `scene-audited`, high confidence):** munitions arrive as counted physical cargo. Karpolan carries a crate whose sender warned against jostling; Fiddler carries it inside, sets it down gingerly, prises off the lid and counts seven cussers, thirteen masonry crackers and four flamers nested within. Transit over rough ground creates a credible fear that contents have broken, even though Fiddler judges this consignment intact. [Crate, warning and count](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0762.txt)

**Use, behaviour and human relation:** in battle, sappers rush a formed line and throw their remaining grenades in visible arcs. Sharpers, burners and flamers produce rapid reports, screams and the collapse of disciplined heavy infantry before cavalry crosses the same ground. The scene binds ammunition scarcity, throwing distance, friendly movement and terrifying effect; it does not present abstract spell charges. [Battle deployment](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0526.txt) The handler culture is therefore expertise under fear: a non-sapper courier transmits the warning, while Fiddler's confidence comes from occupational knowledge.

**Limits, observer bias and book state:** the crate count and battlefield result are safe from `dhg`. Karpolan does not know manufacture, and Duiker witnesses consequences rather than casing construction. Exact casing, packing medium, fuse, ignition gesture, markings, chemistry, reliable radius and why Fiddler knows the crate survived remain unknown. Otataral/heat risk is a separate `hoc` disclosure, not knowledge every `dhg` soldier may voice. [Later handling boundary](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0859.txt)

**Game adaptation, separate:** subtype silhouettes, safety prompts, inventory limits, misfire rules and blast areas require explicit design records. Preserve crate-level danger, finite counts and trained handling; do not claim invented colour coding or fuse geometry as Moranth canon.

### Durhang: preparation, tolerance and contaminated breath

**Recognizable identity and sensory/material form (`hoc` / `bh`, `scene-audited`, high confidence):** durhang is encountered as prepared smoke, not as a securely described living plant. In Korbolo Dom's enclosed quarters, sustained intake leaves a layer of numbness while Scillara's throat fills with phlegm from smoke described as near-liquid. Her preparation is mixed with rustleaf and crushed bitter berries, so those symptoms cannot establish a chemically pure durhang profile. [Tolerance and numbness](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0701.txt) [Smoke and admixture](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0702.txt)

**Use, handling and social relation:** Leoman keeps wine-soaked durhang in a hookah beside him. He draws through a hard-wood mouthpiece carved into a sexualized form and stained magenta; firelight catches his lowered, dark-red glistening eyes. This is command-camp leisure or composure embedded in a strained retreat conversation, not proof of one standard vessel or social class of user. [Hookah preparation](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0185.txt)

**Limits, observer bias and book state:** Scillara's tolerance is produced by overwhelming repeated use and her bodily state is bound to coercion and other interventions; Leoman's eyes are a firelit observation, not a stable diagnostic sign. Heavy-use evidence is safe from `hoc`; the hookah form from `bh`. Plant colour, growing region, harvest, dose, universal effect and dependence timetable remain unknown.

**Game adaptation, separate:** intoxication, tolerance, cough, impaired judgement and social ritual may inform a system, but numerical status effects and a standardized consumable recipe would be adaptation. Do not market durhang as a clean focus or calmness buff.

### Bloodwood and blood-oil: maintained weapon, armour and dangerous ingestion

**Recognizable identity and sensory/material form (`hoc`, `scene-audited`, high confidence):** Karsa's bloodwood sword is a massive wood blade with leather-wrapped grip, deep-red-to-nearly-black colour and glassy polish. A painted warcrest appears to float above the surface. At the almost translucent edge, blood-oil has hardened into the grain; repaired damage survives as slight rippling rather than nicks. [Handled sword](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0031.txt)

**Use, maintenance and cultural relation:** neglected Teblor-scale bloodwood armour can bleach grey and look starved. Karsa finds a small jar of pungent blood-oil, removes the armour, rubs the salve into its wood and gives the last to the sword. The pairing joins material care, Teblor provenance, weapon memory and bodily danger without making wood, oil and wielder one substance. [Armour and oiling](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0131.txt)

**Body effect, limits and state:** after kissing the blade, Karsa tastes bitter oil; his heart pounds, fire runs through his muscles, lust and rage fill his mind, sensation in his legs vanishes and vision becomes a red haze. This is an acute, violent observed episode, not evidence of safe healing. The sword's narrator-described repair behaviour is supported for this maintained weapon; tree form, harvesting, oil recipe, quantity, storage life, universal Teblor practice and effect on other bodies remain unknown.

**Observer bias and spoiler gate:** the sword description sits close to Karsa's own material familiarity, while the subsequent perception is intoxicated and hostile. Both states are safe from `hoc`; later bearer or soul-history material must not be imported into this material record.

**Game adaptation, separate:** a repair cycle, maintenance action or loss-of-control state is permissible only as labelled adaptation. Exact durability recovery, damage multiplier, duration and safe dosage are not book facts.

### Dragnipur: exterior material presence only

**Recognizable identity and handling (`tth`, `scene-audited`, high confidence for the witnessed state):** in a damp raw-stone chamber, Dragnipur fits a sword-shaped indentation in a tapering basalt obelisk. Rake unsheathes it and sets it into the recess; the smoothed stone immediately beads with thick moisture and a thunder-like groan passes through the floor. Endest Silann reads this as the stone failing under a burden. [Obelisk rest](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0843.txt) Rake later reclaims the sword and slides it with familiar ease into the scabbard on his back, while Endest interprets the carried weight as enough to drive others to their knees. [Reclaiming the sword](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0846.txt)

**Exceptional active manifestation:** when Rake draws the black blade in Darujhistan, steam curls from it into ephemeral chains. The chains branch across streets and buildings, damage wood and masonry and exert pressure felt by magic users. The narration explicitly says he had not previously permitted such a manifestation, so this cannot define the sword's idle look. [Draw and first chains](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1305.txt) [Exceptional spread](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1306.txt) A later still image supports a winged cross-hilt and a gleaming, smoke-wreathed blade as he leans on it. [Cross-hilt witness](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1309.txt)

**Limits, observer bias and spoiler gate:** these are `tth`-gated exterior states seen through Endest or heightened narration. Exact blade length, normal surface reflectance, scabbard construction, ornament beyond the winged cross-hilt and any ordinary person's safe handling are unknown. “Burden” is materially expressed but its interior mechanism and cosmology belong exclusively to the [Dragnipur and Gate of Darkness dossier](magic_warrens_users_canon_bible.md#dragnipur-and-the-gate-of-darkness); do not duplicate or simplify them here.

**Game adaptation, separate:** Dragnipur must remain a chronology-locked unique object, not loot or craftable gear. Any weight animation, chain visual density, environmental breakage or interaction rule beyond these scenes is production design and must be stored separately from canon.

## Weapons, Armour And Maintenance

Equipment descriptions must include fit, discomfort and upkeep. A weapon is not defined only by its wielder or damage.

- A Malazan captain wears a hot wool cap under a loose helm whose mailed lobster-tail catches and pinches hair. The defect says more about issued equipment than ornamental engraving would. [Scene](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0019.txt)
- Icarium oils a hornwood bow and maintains an ancient single-edged sword kept in a bronze-banded boiled-leather scabbard. An oiled whetstone and the blade's notched edge keep age and care visible together. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0021.txt)
- Scabandari's leather harness carries a two-handed sword and long knives; his fresh scaled Matron-hide cape is glossy with oils. The hide's origin is a narrative fact, not permission to give all dragon-like armour the same surface. [Scene](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0008.txt)
- Lostara cleans an iron blade with pulp oil and sand using raw, cracked fingers. Stains perceived on the blade may belong to her mental state and must not be promoted into a permanent supernatural texture. [Scene](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0085.txt)
- Mail is repaired link by link. Tarr checks crimped links for spurs and uses a tugger; maintenance can injure the hand and occupies time. [Scene](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0556.txt)

Named weapons require a **state ledger**: name, bearer, book, intact/damaged state, visible form, known intervention and uncertainty. Chance, Vengeance/Grief, Rhulad's sword, Hust weapons, Dragnipur, Lorn's otataral sword and Karsa's bloodwood weapon must never be represented by one chronology-free record.

## Personal Identity And Memory Objects

Small objects often carry more reliable characterization than costume invention.

- The Bridgeburner brooch is silver and shows a stone bridge lit by ruby flames; it is worn on a dark grey shoulder-cloak. Its unit meaning belongs with the physical object, not as a floating modern badge. [Scene](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0004.txt)
- Itkovian's barrow receives a battered seashell on a leather thong, polished stones, helmet, sigils, diadems, rings and daggers. The mixture of humble keepsake, office and weapon is the point; do not normalize the offerings into equal treasure icons. [Scene](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1140.txt)
- Fear carries keys and polished Merude shore stones in a belt pouch. Their interpretation as childhood keepsakes is attributed to the scene's observer; polish, pouch and coastal origin are safer than inventing inscriptions. [Scene](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0069.txt)
- Fourteenth soldiers' fetishes include coloured cloth, bird bones, chain-links and finger bones. They belong to particular wearers, histories and anxieties, not a universal Malazan charm recipe. [Scene](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0420.txt)

Keys, rings, bracelets, torcs, clasps, buckles, coins, pebbles and pouches must therefore retain provenance and handling. "Small valuable" is not an adequate description.

## Ritual And Funerary Objects

Ritual assemblages must remain assemblages. Removing their placement and user turns them into generic props.

- Giant amphorae in a Hood temple contain the blood of executed murderers; priests smear it during the Season of Rot. The vessel, institution, source of blood and act are inseparable. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0003.txt)
- Olar Ethil's remembered and later object language includes a woven basket-mask without eyeholes, snakeskin webbing, holed pebbles, gems, bone tubes, hollowed-antler soul-catchers, birds and an obsidian knife. Individual functions are not all certain. Preserve density and strangeness without assigning every piece a game effect. [Scene](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0949.txt)
- Altars, idols, face paint, standing stones, death masks and funerary platforms require scene-specific culture, material and action. A skull or red pigment is not automatically the same rite in another people.

## Tools, Crafts And Service Gear

Ordinary tools establish competence, labour and scarcity.

- Mappo carries a hide tent, cooking utensils and bedding in a large drawstring leather bag over one shoulder. It is a load with volume and weight, not a weightless inventory category. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0022.txt)
- Harllo's small tin "pusher" lantern can mount on a pole. Its shutter admits a narrow gold light and its wick dims in bad air; he also carries rope, string and bone splints. It is simultaneously light, warning instrument and miner's survival kit. [Scene](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0622.txt)
- Writing, sewing, surgical, cooking and command-tent tools must be kept as role-specific kits only when the scene supports the grouping. A satchel of surgical instruments is not visually or functionally the same as a sapper's munition bag.

## Containers, Transport And Supply

Containers are evidence of bodies, labour and logistics.

- A rough turnip sack, a heavy head-carried basket and the posture required to bear them convey class and strain. [Scene](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0012.txt)
- Grey-wooded, high-prowed seagoing canoes can be as long as a coral-face whale and appear drawn up in undamaged rows. Record hull scale and formation before decorative motifs. [Scene](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0034.txt)
- Heavily burdened wagons use solid iron-rimmed wheels, leave wet tracks and can kill by crushing. A wagon is cargo, team, wheel construction, road condition and human coercion, not only a vehicle silhouette. [Scene](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0244.txt)
- Shipboard casks, an emergency food chest and a medic's kit become survival resources during wreck or abandonment. Their remaining contents and distribution are state, not static decoration. [Scene](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0299.txt)
- Refugees carry sacks, baskets, bundles and meagre provisions with mules and two-wheeled carts. Ownership, exhaustion and depletion matter more than prop variety. [Scene](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1545.txt)

Trygalle Trade Guild transport belongs in this category but is not reduced to an ordinary caravan. Near Pale, a huge carriage and six stamping horses appear on a trail that should not support even a two-wheeled cart. Its guards are heavily armed and nervous while carrying ten thousand councils; the money is then moved as wrapped columns of coin. The scene gives scale, animal team, impossible placement, defensive posture and cargo handling without explaining the transit as a clean visual effect. [Scene](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0061.txt)

The institution charges extreme fees because it promises delivery despite nightmarish logistics, and it discusses supply in tons per week rather than as an abstract quest reward. Haradas later seeks permission to move caravans through Tellann, acknowledges violence and risk, and says the Guild already possesses means to make such portals. Risk is priced, not erased. [Contract scene](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0187.txt) [Tellann scene](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0844.txt)

Each Trygalle record must therefore preserve route or warren, carriage state, horses or other motive force where observed, guards and crew, cargo, client/payment, damage or loss, and the knowledge of the current viewpoint. The Guild is a logistical institution moving through extraordinary danger, not a magical fast-travel vendor.

## Writing, Maps, Art And Records

Written objects require substrate, instrument, hand and institutional purpose.

- Aragan's enlistment work uses a writing tablet; the bureaucratic act is part of Sorry's entry into military life. [Scene](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0031.txt)
- A military map-table holds imperial vellum and receives charcoal annotations. Vellum, table and erasable field marks should remain visible as separate objects. [Scene](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0372.txt)
- Toc works with a thinned hide scroll, softened-wood brush and a sealed bowl of charcoal, marrow and gaenth-berry ink, carried in a satchel. This is an excellent material description because every component explains the resulting practice. [Scene](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1388.txt)
- Pores keeps a wax ledger later placed in a small box. Storage and survival of the record are part of its state. [Scene](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0586.txt)

Papyrus, parchment, vellum, hide, wax and painted boards must not be rendered as one universal paper scroll. Maps may be outdated, annotated, folded, mounted or institutionally controlled; text legibility and language belong to later language/spoiler gates.

## Food, Drink And Serving Objects

Food objects should describe service, scarcity and company rather than become a catalogue of buffs.

- A roadside repast may be carried and served through a jug and more refined drinking vessels, making status and interruption visible. [Scene](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0037.txt)
- Soldiers use blackened pots, tin plates, bowls, spoons, jugs and cups; soot, dents and communal handling should survive asset cleanup.
- Wrapped flatbread, preserved fruit, pine-nut paste, rice wine and regional drinkware need their own book gates and preparation contexts.
- Captured stores and refugee provisions must track possession and depletion. Food seen in a noble house is not evidence of universal availability.

## Situated Material Assemblages

These assemblages prevent ordinary props from being detached from labour, class and place. The complete cross-domain reading is in the [material-society dossiers](everyday_life_law_class_religion_bible.md#scene-audited-material-society-dossiers).

### Darujhistan market load (`gotm`)

- **Evidence, confidence and perspective:** `scene-audited`; Kruppe moves as thief and gourmand among wooden carts bearing cheeses, clay jugs of fermented milk, smoked fish with flies, dyed cloth bolts, bitter fruit, sweet tubers and stacked firewood. [Scene](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0367.txt)
- **Material lock:** preserve container, carrier and handling: jugs sit on carts, fish are borne overhead, cloth forms waist-high stacks, children cling to wood bundles and stolen food vanishes into sewn coat pockets. Do not turn this scene into a placeless item list or infer universal prices and availability.
- **Spoiler gate and unknowns:** safe from `gotm`; fish rig wording is textually damaged on the cached page, so only the overhead carried display is safe. Exact vessel volume, wood species, dairy preservation and vendor licensing are unknown.

### Letheras salvage, warehouse and punishment load (`mt`)

- **Evidence, confidence and perspective:** `scene-audited`; Tehol's comic-poor household contains a bed, stool, threadbare sheet, tarnished plate, fired-brick hearth, dried figs and a door latch considered for resale. [Roof and household](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0085.txt) [Hearth and scavenging](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0087.txt) [Latch and street](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0093.txt) Nearby high-stacked wooden crates embody warehouse overflow; at the Drownings, sacks of docks, ropes and bookmakers' payment tiles materialize law. [Punishment apparatus](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0184.txt)
- **Material lock:** distinguish subsistence salvage, commercial stock and legal apparatus. A latch has second-hand value, crates block passage, lamp oil scarcity changes household behaviour, and coin becomes lethal burden plus recoverable institutional property.
- **Spoiler gate and unknowns:** safe from `mt`; typical household furnishing, dock denominations beyond the scene, crate contents, oil container form, refuse collection and exact resale value are unknown.

### Seven Cities transit and camp load (`dhg` / `bh`)

- **Evidence, confidence and perspective:** `scene-audited`. Hissar's trader camp joins hide tents, painted symbols, carts, long iron food skewers, pots in which coins rattle, drink and smoke. [Camp](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0044.txt) Ehrlitan's weathered-board wagons audibly sift sand into their beds while stained linen protects travellers. [Gate](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0032.txt)
- **Material lock:** objects must carry weather and work: wet hide and mud at Hissar, dust in wagon boards and cloth at Ehrlitan, tack and strained mounts at the retreat well. [Well camp](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0056.txt) The tapu's goat-not-dog claim is vendor speech, not a verified recipe.
- **Spoiler gate and unknowns:** camp baseline safe from `dhg`, later retreat state from `bh`; tent ownership, cart loads, skewer portion, coin exchange, wagon construction beyond the boards and water containers remain unknown.

### Wave 04 lived-space assemblages

- **Malaz City (`gotm` -> `bh`, `scene-audited`):** rusted vane, pike, heaved cobbles, stable-reused Old Keep and harbour-facing citadel carry the old capital's material age; later cobbles, warehouses, docks, ship armour and explosive debris belong to the `bh` conflict state. [Old Hold](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0003.txt) [Dock aftermath](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1477.txt) Export cargo, ordinary dock gear and market goods remain unknown.
- **Unta (`gotm`/`dhg`, `scene-audited`):** courtyard walls, bell-chain, barred postern, furniture, casks and estate cats are elite-household objects; giant blood amphorae, guard ale flasks, prisoner restraints, cart, ropes and gaffs belong to the later Round/Season/Cull apparatus. [Estate](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0048.txt) [Ritual vessels](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0003.txt) [Custody and removal gear](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0008.txt) Amphora material, fountain use and Cull record media remain unknown.
- **Capustan (`moi`, `scene-audited`):** mud burial pillars with spiral cuts, stone urns, well sandpits and bright clothing encode older and newer layers. During siege, watered wine, coin, reused armour, sharpening work and repair tools become changing state, not static loot. [Burial and streets](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0270.txt) [Siege service](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0509.txt) [Reuse and repair](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0549.txt)
- **Black Coral (`tth`, `scene-audited`):** two-wheeled carts wait outside crowded lanes while porters hand-carry wrapped bundles; fishing shifts from nets to hooks and lines; the Scour combines carved game pieces/tiles, pitchers, flagons, spilled ale and reused architectural fragments. [Market/fishing](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0073.txt) [Tavern/game](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0078.txt) [Drink service](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0081.txt) Bundle contents, cart ownership, porter pay and freshwater containers remain unknown.
- **Refugee and army load (`gotm`/`dhg`/`rg`/`tcg`, `corpus-sampled`):** wounded carts, cutter tents, canopied wagons, cauldrons, sacks, baskets, bundles, armour heaps, bones, tent poles/stakes and a pot on embers are state-bearing assemblages. [Pale](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0085.txt) [Chain](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0446.txt) [Letherii flight](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1545.txt) [Bonehunters](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0158.txt) Do not infer standard issue, capacity or ration values.

## Legendary And Unique Objects

### Finnest

"Finnest" describes a power-bearing role or container whose physical form depends on the particular scene. Never produce one universal Finnest icon and back-project it onto every occurrence. Record maker/source, container form, bearer/location, active state and what the viewpoint actually understands.

### Dragnipur

Dragnipur is not ordinary equipment. Its exterior weapon presence, bearer relationship and the interior burden/process revealed by the narrative need separate, spoiler-gated records. It cannot enter normal loot, shop, crafting, upgrade or comparative weapon-stat surfaces. See the dedicated Dragnipur route material in the evidence system.

### Rhulad's sword and coins

Sword, coins, body and repeated states are chronologically linked. Coins are not detachable currency loot and the weapon is not merely a revival item. Each appearance must identify Rhulad's current bodily and narrative state, while visual descriptions avoid inventing precise hilt ornament where the scene does not provide it.

### Chance, Vengeance/Grief and Hust weapons

Names, bearers and changing identity are spoiler-bearing. Vengeance/Grief especially requires name-state and bearer chronology rather than two unrelated swords. Hust weapons have distinctive behaviour and history but must not all share one invented colour or voice visualization. Each named weapon receives a state ledger during the final character audit.

## Ownership, State And Spoiler Rules

Every production record must include:

- `objectId` or family id;
- `bookId` and scene locator;
- `ownerOrCustodian` at that moment;
- `physicalState` at that moment;
- `knowledgeState`: observed, reported, inferred or unknown;
- `safeVisibleFromBook`;
- direct source path where available;
- a fallback description that does not leak later identity, bearer, damage, curse or cosmological function.

An object changing hands is an event. An object being broken, emptied, sharpened, contaminated, buried or repurposed creates a new state, not an optional cosmetic skin. A later explanation may not rewrite what an earlier viewpoint could know.

## Canonical Unknowns

The following remain deliberately open unless a later targeted audit supplies direct evidence:

- complete universal card and Tile iconography;
- recipes and botanical appearance for many named smoke/drug preparations;
- exact casing, fuse, colour and chemistry of every Moranth munition subtype;
- one stable appearance for every Finnest;
- exact dimensions and decoration of many named weapons;
- universal metallurgy for otataral and universal physiology for exposure;
- a single visual effect for Hust weapons, jade manifestations, Omtose ice or Tellann ash;
- generic racial or national "kits" assembled from a few exceptional characters;
- shop price, rarity tier, crafting recipe, numerical damage, buff, debuff or cooldown for any object.

These are future research or game-design questions, not holes to fill with confident prose.

## Closure Matrix

| Area | Coverage | Closure decision |
| --- | --- | --- |
| Description standard | shape, construction, surface, handling, senses, ownership, state, limits | closed |
| Ten-book scene coverage | 109 records / 127 direct links / all ten books | closed at representative scene-catalog scope |
| Divination and fate objects | Deck, Holds/Tiles/Cedance, bones, silt, knots | closed at family scope; iconography remains gated |
| Materials | otataral forms, bloodwood/blood-oil, blackwood, jade, Omtose ice, Tellann ash | closed at major-family scope |
| Substances and medicine | intoxicants, risky preparations, salves, tinctures, poultices, field care | closed at observed-use scope |
| Moranth munitions | subtype family, handling, scarcity, battle consequences, visual unknowns | closed; exact game radii deferred |
| Weapons and armour | issued gear, named examples, maintenance, state-ledger rule | closed at reference scope |
| Personal and ritual objects | identity, memory, cult and funerary assemblages | closed at representative scope |
| Tools, transport and supply | camp, craft, service, carriers, vehicles, Trygalle boundary | closed at representative scope |
| Writing, maps and records | substrates, instruments, storage and institutions | closed at representative scope |
| Food and drink | serving, scarcity, containers and social setting | closed at representative scope |
| Legendary objects | production and chronology rules; high-risk examples | closed structurally; per-character ledgers deferred |
| Game mechanics and values | damage, armour, inventory slots, recipes, prices, rarity, buffs | deliberately deferred |

## Production Rule

No new item asset, inventory description, codex entry or prop variant becomes canon-approved unless it names its source scene, book gate, owner/context, state and unknowns. The item may be visually simple, but it may not be generic where the books are specific. Conversely, where the books are silent, restraint is more faithful than decoration.
