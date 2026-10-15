# Helper Handoff Review Queue

Closure note, 2026-10-09: this is now a provenance archive, not an active queue. Material accepted into bounded canon is represented in the authoritative closures and catalogs. Every still-`pending-*` row below remains non-canon and is excluded from completion counts; it may support a future correction only after fresh scene review. No row below blocks the completed book bible.

Tento soubor je fronta pro prevzate vysledky pomocniku. Nejde o kanonickou bibli. Kazda davka zustava ve stavu `pending-scene-review`, dokud hlavni audit neprecte zdrojovou scenu, neoveri parafrazi, neroztridi duplicity a nezapise prijate tvrzeni do prislusne bible nebo evidence.

## QA Snapshot 2026-10-07

- Vsechny dohledane helper vystupy jsou zkopirovane do `research_packets/handoffs/`; externi cesty nize zustavaji jen jako zaznam puvodu.
- Lokalni intake obsahuje **51 adresaru**, kazdy s `findings.json` a `findings.md`; vsech 51 JSON souboru je syntakticky platnych.
- Obsahove jde o **48 unikatnich davek**. Tri dvojice jsou presne binarni shodne aliasy a pri review se zapocitaji pouze jednou:
  - preferovat `items-materials-batch-01`; `items-materials-batch-01-items-materials` je alias,
  - preferovat `languages-speech-batch-01`; `languages-speech-batch-01-languages-speech` je alias,
  - preferovat `geography-peoples-batch-01`; `geography-peoples-batch-01-geography-peoples` je alias.
- Aliasove adresare se nemazou, aby zustal zachovan puvod a nic se neztratilo. Nejsou druhym dukazem ani druhou nezavislou davkou.
- Zadny helper chat neni aktivnim vlastnikem. Vsechny davky jsou pouze lokalni kandidati pro vlastni scene review hlavniho chatu.

## Intake Rule

- `findings.json` / `findings.md` jsou kandidati, ne pravda.
- Kazdy kandidat musi mit zdrojovou knihu, stranu nebo page-text, spoiler gate a jasne oddelenou nejistotu.
- Pokud je finding smiseny, prilis obecny nebo stoji na nazoru postavy, musi byt oznacen jako `needs-correction`.
- Herni adaptace se nepridava pri tomto kroku. Pokud z nalezu plyne pozdejsi herni moznost, zapise se jen jako budouci navaznost, ne jako pravidlo.
- Kvalitni finding neni jen strohe tvrzeni. Ma zachytit vzhled/smyslovost, pouziti v konkretni scene, uzivatele nebo pozorovatele, socialni/kulturni/vojensky vyznam, limity, promeny stavu a nezname detaily. Co kniha nedava, zustava `unknown` / `not established`.
- Nove pomocnicke davky maji byt vetsi, pokud to tema unese: typicky 20-30 kvalitnich nalezu nebo vicetematicky vystup. Mensi davka je v poradku jen u korekce, velmi uzkeho tematu nebo kdyz zdrojova opora opravdu chybi; nesmi se doplnovat vymyslenymi nalezy.

## Historical Priority (Archived)

1. Items, materials, substances and object visuals.
2. Fauna, flora and ecology.
3. Languages, speech registers and geography/peoples.
4. Contracts, records, seals, Trygalle logistics and assassin-guild paperwork.
5. Zkopirovane starsi helper davky cekajici na vlastni scene review.

## Handoff Classification

| Handoff | Status | Primary Destination | Secondary Destination | Review Notes |
| --- | --- | --- | --- | --- |
| `items-materials-batch-01` | pending-scene-review | `item_canon_bible.md` | `item_material_visual_audit_seed.json`, `substance_status_effect_model_seed.json`, `moranth_munitions_canon_bible.md` | High priority. Split into physical item, material behavior, visual basis, substance/body effect. Verify otataral, durhang, blood-oil and Moranth munitions against existing records before adding anything. |
| `ecology-batch-03-fauna-forms-controls` | pending-scene-review | `ecology_canon_bible.md` | `ecology_life_culture_registry_seed.json`, `peoples_cultures_canon_bible.md` where use is cultural | Animal/creature entries need regional context and distinction between observation, report, mythic framing and battlefield encounter. |
| `ecology-batch-04-flora-material-plants` | pending-scene-review | `ecology_canon_bible.md` | `item_canon_bible.md`, `substance_status_effect_model_seed.json`, `item_material_visual_audit_seed.json` | Plant entries that become food, ink, drug, poison or material must be duplicated only by reference, not copied as separate contradictory facts. |
| `languages-speech-batch-01` | pending-scene-review | `languages_names_speech_registers_bible.md` | `dialogue_register_seed.json`, `name_generation_rules_bible.md` | Keep language facts separate from character voice. Avoid treating one speaker's accent judgement as objective culture rule. |
| `geography-peoples-batch-01` | pending-scene-review | `places_geography_canon_bible.md` | `peoples_cultures_canon_bible.md`, `history_timeline_canon_bible.md` | Place descriptions must keep book-context, era and observer angle. Political/cultural implications go to peoples/history only after source check. |
| `trygalle-batch-03-contracts-payments-records` | pending-scene-review | `everyday_life_law_class_religion_bible.md` | `item_canon_bible.md`, `organizations_military_units_canon_bible.md` | Classify as document, seal, debt, tax, order, public sign or legal authority. Do not merge with Trygalle unless transport/logistics are explicit. |
| `trygalle-batch-04-assassin-contracts-guild-records` | pending-scene-review | `assassin_tradecraft_kit_model_seed.json` | `organizations_military_units_canon_bible.md`, `everyday_life_law_class_religion_bible.md` | Strong candidate for Darujhistan social/legal texture, but every contract/guild claim needs scene-level language check. |
| `trygalle-batch-01` | pending-corrected-source-review | `organizations_military_units_canon_bible.md` | `food_supply_economy_model_seed.json`, `places_geography_canon_bible.md` | Use corrected external output if available. Original shared copy had schema/safeFromBook issues and should not be imported directly. |
| `ecology-batch-01` | pending-corrected-source-review | `ecology_canon_bible.md` | `ecology_life_culture_registry_seed.json` | Use corrected external output if available. Original shared copy had schema/safeFromBook issues and should not be imported directly. |

## Copied Locally, Pending Scene Review

Nasledujici externi cesty zaznamenavaji provenienci. Jejich `findings.json` a `findings.md` uz maji lokalni kopii v `research_packets/handoffs/`; stav ve sloupci popisuje hloubku obsahoveho review, nikoli stav kopirovani.

| Helper Output | Status | Planned Handoff | Destination |
| --- | --- | --- | --- |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-ecology-evidence/outputs/batch-05-domestication-animal-use/` | received-summary-only | `ecology-batch-05-domestication-animal-use` | `ecology_canon_bible.md`, `peoples_cultures_canon_bible.md`, `food_supply_economy_model_seed.json` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-trygalle-evidence/outputs/batch-05-writs-seals-messages/` | received-summary-only | `trygalle-batch-05-writs-seals-messages` | `everyday_life_law_class_religion_bible.md`, `item_canon_bible.md`, `organizations_military_units_canon_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-languages-speech/outputs/batch-02-titles-military-address/` | received-summary-only | `languages-speech-batch-02-titles-military-address` | `languages_names_speech_registers_bible.md`, `organizations_military_units_canon_bible.md`, `dialogue_register_seed.json` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-items-materials/outputs/batch-02-weapons-armor-materials/` | received-summary-only | `items-materials-batch-02-weapons-armor-materials` | `item_canon_bible.md`, `item_material_visual_audit_seed.json`, `character_visual_audit_schema_seed.json` where equipment affects silhouette |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-items-materials/outputs/batch-03-personal-tokens-small-objects/` | partial-scene-review-started | `items-materials-batch-03-personal-tokens-small-objects` | `item_canon_bible.md`, `identity_marker_model_seed.json`, `mundane_utility_kit_model_seed.json`, `ritual_ward_object_model_seed.json` where applicable |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-items-materials/outputs/batch-04-ritual-cult-funerary-objects/` | received-summary-only | `items-materials-batch-04-ritual-cult-funerary-objects` | `item_canon_bible.md`, `ritual_ward_object_model_seed.json`, `everyday_life_law_class_religion_bible.md`, `peoples_cultures_canon_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-languages-speech/outputs/batch-03-idioms-curses-catchphrases/` | received-summary-only | `languages-speech-batch-03-idioms-curses-catchphrases` | `languages_names_speech_registers_bible.md`, `dialogue_register_seed.json`, `narrative_voice_quality_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-languages-speech/outputs/batch-04-scripts-inscriptions-signs/` | received-summary-only | `languages-speech-batch-04-scripts-inscriptions-signs` | `languages_names_speech_registers_bible.md`, `item_material_visual_audit_seed.json`, `identity_marker_model_seed.json` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-languages-speech/outputs/batch-05-names-aliases-naming-customs/` | received-summary-only | `languages-speech-batch-05-names-aliases-naming-customs` | `languages_names_speech_registers_bible.md`, `name_generation_rules_bible.md`, `character_state_registry_seed.json` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-geography-peoples/outputs/batch-02-settlements-architecture/` | received-summary-only | `geography-peoples-batch-02-settlements-architecture` | `places_geography_canon_bible.md`, `level_design_darujhistan_bible.md` only as later adaptation source, `item_material_visual_audit_seed.json` for built objects |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-geography-peoples/outputs/batch-03-roads-routes-supply-nodes/` | received-summary-only | `geography-peoples-batch-03-roads-routes-supply-nodes` | `places_geography_canon_bible.md`, `food_supply_economy_model_seed.json`, `chain_of_dogs_route_sequence_seed.json` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-geography-peoples/outputs/batch-04-borders-provinces-political-space/` | received-summary-only | `geography-peoples-batch-04-borders-provinces-political-space` | `places_geography_canon_bible.md`, `peoples_cultures_canon_bible.md`, `history_timeline_canon_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-geography-peoples/outputs/batch-05-cities-power-nodes/` | received-summary-only | `geography-peoples-batch-05-cities-power-nodes` | `places_geography_canon_bible.md`, `organizations_military_units_canon_bible.md`, `everyday_life_law_class_religion_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-geography-peoples/outputs/batch-06-sacred-ruined-ancient-sites/` | received-summary-only | `geography-peoples-batch-06-sacred-ruined-ancient-sites` | `places_geography_canon_bible.md`, `history_timeline_canon_bible.md`, `peoples_cultures_canon_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-trygalle-evidence/outputs/batch-06-trade-supply-logistics/` | received-summary-only | `trygalle-batch-06-trade-supply-logistics` | `food_supply_economy_model_seed.json`, `organizations_military_units_canon_bible.md`, `places_geography_canon_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-trygalle-evidence/outputs/batch-07-crime-law-punishment/` | received-summary-only | `trygalle-batch-07-crime-law-punishment` | `everyday_life_law_class_religion_bible.md`, `organizations_military_units_canon_bible.md`, `peoples_cultures_canon_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-ecology-evidence/outputs/batch-06-climate-biomes-environment/` | received-summary-only | `ecology-batch-06-climate-biomes-environment` | `ecology_canon_bible.md`, `places_geography_canon_bible.md`, `ecology_life_culture_registry_seed.json` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-ecology-evidence/outputs/batch-07-water-hydrology-coasts/` | received-summary-only | `ecology-batch-07-water-hydrology-coasts` | `ecology_canon_bible.md`, `places_geography_canon_bible.md`, `food_supply_economy_model_seed.json` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-ecology-evidence/outputs/batch-08-mining-resources-extraction-landscapes/` | received-summary-only | `ecology-batch-08-mining-resources-extraction-landscapes` | `ecology_canon_bible.md`, `places_geography_canon_bible.md`, `item_canon_bible.md`, `item_material_visual_audit_seed.json` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-ecology-evidence/outputs/batch-09-food-crops-agriculture/` | received-summary-only | `ecology-batch-09-food-crops-agriculture` | `ecology_canon_bible.md`, `food_supply_economy_model_seed.json`, `everyday_life_law_class_religion_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-ecology-evidence/outputs/batch-10-illness-injury-bodily-states/` | received-summary-only | `ecology-batch-10-illness-injury-bodily-states` | `medicine_wounds_healing_death_bible.md`, `injury_state_model_seed.json`, `ecology_canon_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-ecology-evidence/outputs/batch-11-fire-smoke-ash-battlefield-environment/` | received-summary-only | `ecology-batch-11-fire-smoke-ash-battlefield-environment` | `ecology_canon_bible.md`, `places_geography_canon_bible.md`, `medicine_wounds_healing_death_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-ecology-evidence/outputs/batch-12-urban-camp-animals-plants/` | received-summary-only-final-handoff | `ecology-batch-12-animals-plants-in-urban-and-camp-life` | `ecology_canon_bible.md`, `places_geography_canon_bible.md`, `peoples_cultures_canon_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-trygalle-evidence/outputs/batch-08-labor-class-service-dependency/` | received-summary-only | `trygalle-batch-08-labor-class-service-dependency` | `everyday_life_law_class_religion_bible.md`, `peoples_cultures_canon_bible.md`, `organizations_military_units_canon_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-trygalle-evidence/outputs/batch-09-institutions-bureaucracy-authority/` | received-summary-only | `trygalle-batch-09-institutions-bureaucracy-and-authority-objects` | `everyday_life_law_class_religion_bible.md`, `organizations_military_units_canon_bible.md`, `item_canon_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-items-materials/outputs/batch-06-transport-containers-carriers/` | received-summary-only | `items-materials-batch-06-transport-containers-carriers` | `item_canon_bible.md`, `food_supply_economy_model_seed.json`, `places_geography_canon_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-items-materials/outputs/batch-07-art-tools-writing-records/` | received-summary-only | `items-materials-batch-07-art-tools-writing-records` | `item_canon_bible.md`, `languages_names_speech_registers_bible.md`, `places_geography_canon_bible.md`, `everyday_life_law_class_religion_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-items-materials/outputs/batch-08-medicine-healing-tools-body-care/` | received-summary-only | `items-materials-batch-08-medicine-healing-tools-body-care` | `item_canon_bible.md`, `medicine_wounds_healing_death_bible.md`, `mundane_utility_kit_model_seed.json`, `substance_status_effect_model_seed.json` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-items-materials/outputs/batch-09-food-drink-cooking-serving-storage-objects/` | received-summary-only-final-handoff | `items-materials-batch-09-food-drink-cooking-serving-storage-objects` | `item_canon_bible.md`, `food_supply_economy_model_seed.json`, `everyday_life_law_class_religion_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-languages-speech/outputs/batch-06-character-voice-dialogue-registers/` | received-summary-only | `languages-speech-batch-06-character-voice-dialogue-registers` | `languages_names_speech_registers_bible.md`, `dialogue_register_seed.json`, `narrative_voice_quality_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-languages-speech/outputs/batch-07-nonhuman-voices-and-registers/` | received-summary-only | `languages-speech-batch-07-nonhuman-voices-and-registers` | `languages_names_speech_registers_bible.md`, `dialogue_register_seed.json`, `peoples_cultures_canon_bible.md` |
| `C:/Users/morib/Documents/Codex/2026-10-06/malaz-clean-geography-peoples/outputs/batch-07-military-routes-fortifications-battlefields/` | received-summary-only-final-handoff | `geography-peoples-batch-07-military-routes-fortifications-battlefields` | `places_geography_canon_bible.md`, `chain_of_dogs_route_sequence_seed.json`, `history_timeline_canon_bible.md` |

## First Review Pass Checklist

- Confirm `sourcePath` exists and points to extracted corpus or page text.
- Open the source scene and inspect surrounding context, not just the helper paraphrase.
- Mark one of:
  - `accept-canon-fact`
  - `accept-as-character-claim`
  - `accept-as-scene-only`
  - `duplicate-existing`
  - `needs-correction`
  - `reject-unsupported`
- Assign exact target file and section.
- If accepted, add or update evidence id before changing prose bible.

## Scene Review Notes

### `items-materials-batch-01`

Status: `partial-scene-review-integrated`.

Reviewed source pages so far:

- `hoc` p0858-p0859, Kalam in the petrified forest with the otataral long-knife.
- `hoc` p0701, Scillara in Korbolo Dom's tent under heavy durhang exposure.
- `hoc` p0031, Karsa with bloodwood sword and blood-oil-hardened edge.
- `hoc` p0131, Karsa applying and tasting blood-oil from recovered Teblor gear.
- `dhg` p0762, Fiddler opening the Trygalle-delivered crate of munitions.
- `dhg` p0526, Chain of Dogs battle use of sharpers, burners and flamers.
- `bh` p0185, Leoman's wine-soaked durhang hookah observed by Corabb.
- `bh` p0034, tavern air with fires, oil lanterns, durhang, itralbe and rustleaf.
- `dhg` p0388 and p0393, fifty-five cussers at the ford and the later comment that engineers are out of cussers.

Initial classification:

| Finding | Decision | Destination | Notes |
| --- | --- | --- | --- |
| `items-materials-01-otataral-long-knife-metal` | accept-canon-fact | `item_canon_bible.md`, `item_material_visual_audit_seed.json` | Strong scene support. This should refine Kalam's otataral long-knife as rough-edged, maintenance-heavy and brittle over time. Do not generalize all otataral weapons without further anchors. |
| `items-materials-02-otataral-heat-munitions-risk` | accept-canon-fact-with-boundary | `moranth_munitions_canon_bible.md`, `warren_cost_residue_detection_bible.md` | Supported as Kalam's experienced inference. Keep exact reaction unknown. Safe gate is `hoc`, not earlier munition UI. |
| `items-materials-03-durhang-smoke-intoxicant` | accept-canon-fact | `substance_status_effect_model_seed.json`, `item_canon_bible.md` | Strong for heavy durhang use causing tolerance/numbness and dense bodily smoke effects in this scene. Must not become a clean buff. |
| `items-materials-04-durhang-social-mixtures-hookah` | accept-as-usage-texture | `item_canon_bible.md`, `item_material_visual_audit_seed.json` | BH hookah detail is strong. The combined tavern-smoke claim needs separate page check before importing the full mixed-substance list. |
| `items-materials-05-blood-oil-bloodwood-blade-repair` | accept-canon-fact | `item_canon_bible.md`, `item_material_visual_audit_seed.json`, `substance_status_effect_model_seed.json` | Strong visual and material support: deep red/almost black polish, translucent hardened edge, memory/repair phrasing. Keep tied to Teblor bloodwood. |
| `items-materials-06-blood-oil-body-effect-and-salve` | accept-canon-fact-with-physiology-boundary | `substance_status_effect_model_seed.json`, `item_canon_bible.md` | Strong for Karsa's immediate bodily/mental reaction and salve use. Non-Teblor universality remains unknown. |
| `items-materials-07-moranth-munitions-crate-types` | duplicate-plus-refinement | `moranth_munitions_canon_bible.md`, `item_material_visual_audit_seed.json` | Existing bible already has many munition types. Add only the exact crate count/handling texture if not present: seven cussers, thirteen masonry crackers, four flamers, gingerly handled crate. |
| `items-materials-08-moranth-munitions-battle-effects` | duplicate-plus-refinement | `moranth_munitions_canon_bible.md` | Existing battle-effect rules cover danger/friendly fire. Add the witnessed Chain of Dogs phrasing only as scene support; do not derive exact damage radius. |

Immediate corrections before import:

- `items-materials-04` combines BH p0185 with another tavern-air scene. Second page found: BH p0034. Accept the combination only if stored as two separate scene supports, not one continuous scene.
- `items-materials-07` cites earlier Chain of Dogs and GotM in the paraphrase, but the listed direct page is only DHG p0762. Treat added subtype lists outside p0762 as already-existing bible context unless separately sourced.
- `items-materials-08` mentions a later road/ford mass-cusser effect not present on DHG p0526. Additional pages found: DHG p0388 for the blast and trench claim, DHG p0393 for the later exhausted-cusser-stock comment.

Import shape after full pass:

- Otataral long-knife: add Kalam-specific material/weapon maintenance note and gate to `hoc`.
- Otataral + munitions: add as dangerous incompatibility/unknown reaction, not a formula.
- Durhang: split into body-effect, hookah use and smoky tavern-atmosphere evidence.
- Blood-oil: split into bloodwood maintenance/visual surface and bodily frenzy/risk.
- Moranth munitions: use as supporting scene records for existing munition bible; avoid creating duplicate subtype definitions.

Integrated on 2026-10-06:

- `item_canon_bible.md`: added scene-specific canon notes for durhang, blood-oil, otataral long-knife material limits, bloodwood and Karsa's bloodwood sword.
- `moranth_munitions_canon_bible.md`: added DHG support notes for Fiddler's crate count, massed cussers at the ford, Chain of Dogs thrown munition effects and scarcity after expenditure.
- `canon_evidence_index_seed.json`: expanded existing claims for otataral long-knife, Moranth munitions, durhang and blood-oil with direct page-text anchors rather than creating duplicate claims.
- Validation passed: `python -m json.tool work/malazan_design/canon_evidence_index_seed.json`, `python tools/canon_evidence_validator.py`, `python tools/substance_status_effect_model_validator.py`, and `python tools/item_material_visual_audit_validator.py`.
- Still not a full topic lock: item registries, visual records and substance models validate structurally, but many later item batches remain only received summaries or pending scene review.

### `items-materials-batch-02-weapons-armor-materials`

Status: `partial-scene-review-integrated-evidence`.

Reviewed source pages so far:

- `gotm` p0019, unnamed Malazan captain riding with Adjunct Lorn.
- `dhg` p0021, Icarium and Mappo campsite before searching for the waterhole.
- `mt` p0008, Scabandari after battle in leather harness and Matron-hide cape.
- `dod` p0085, Lostara Yil cleaning an iron knife/dagger.
- `hoc` p0131, Karsa finds old Sunyd bloodwood armour and uses blood-oil.
- `moi` p0971, Humbrall Taur thumps his coin-threaded hauberk.
- `moi` p0988, Kallor in rain with chain surcoat and great-helm.
- `rg` p0039, Awl rider inspects foreign dead soldier with wolf-head sigils on blackened bronze hauberk.

Initial classification:

| Finding | Decision | Destination | Notes |
| --- | --- | --- | --- |
| `weapons-armor-02-01-malazan-helm-fit-lobster-tail` | accept-as-scene-only | `item_canon_bible.md`, `item_material_visual_audit_seed.json`, later `character_visual_audit_schema_seed.json` for generic Malazan gear constraints | Strong for one captain's worn kit: hot wool cap, loose helm, mail lobster-tail pinching neck hair, sweat/raw forehead. Do not generalize as every Malazan helmet or every unit. |
| `weapons-armor-02-02-icarium-weapon-maintenance` | accept-canon-fact | `item_canon_bible.md`, `item_material_visual_audit_seed.json`, later Icarium character profile | Strong for Icarium's equipment and maintenance: hornwood longbow oiling against drying; ancient single-edged longsword, bronze-banded boiled-leather scabbard, notched edge, oiled whetstone. Do not turn into a generic Jhag weapon rule. |
| `weapons-armor-02-04-scabandari-harness-matron-hide` | accept-canon-fact-with-boundary | `item_canon_bible.md`, `item_material_visual_audit_seed.json`, `character_visual_audit_schema_seed.json` later | Strong scene visual: leather harness, two-handed sword, brace of long-knives, scaled Matron-hide cape glistening with natural oils, blood droplets. The Matron species/body source and cape function remain unknown. |
| `weapons-armor-02-08-lostara-iron-dagger-cleaning` | accept-canon-fact-with-psychological-boundary | `item_canon_bible.md`, `mundane_utility_kit_model_seed.json`, later Lostara profile | Strong maintenance scene: bowl of sand, topped gourd of pulp oil, iron blade, raw cracked fingers, repeated cleaning. Do not decide whether stains are physical, symbolic or trauma-filtered without more review. |
| `weapons-armor-02-03-bloodwood-teblor-armor` | accept-canon-fact | `item_canon_bible.md`, `item_material_visual_audit_seed.json`, later Karsa/Teblor profile | Strong for one old Sunyd set: large Teblor armour, sigils burned/marked into wooden plates, grey weathered bloodwood bleached by neglect, pungent blood-oil rubbed into starved wood. Fastening pattern remains unknown. |
| `weapons-armor-02-05-barghast-coin-threaded-hauberk` | accept-as-scene-only | `item_canon_bible.md`, later Barghast culture profile | Strong for Humbrall Taur wearing and thumping a coin-threaded hauberk during a wealth/trade exchange. Do not generalize as all White Face Barghast armour. |
| `weapons-armor-02-06-kallor-chain-surcoat-great-helm` | accept-canon-fact | `item_canon_bible.md`, `character_visual_audit_schema_seed.json` later | Strong atmospheric visual for Kallor: full-length chain surcoat, water streaming, dull grey great-helm, fixed slitted visor. Exact metal, maker and underlayers unknown. |
| `weapons-armor-02-07-grey-swords-blackened-bronze-hauberk-sigils` | accept-as-outsider-observation-with-identification-boundary | `item_canon_bible.md`, `identity_marker_model_seed.json` later | Strong for blackened bronze hauberk, paired wolf-head painted sigils and Awl outsider perspective. Do not label the force only from this page without supporting context; the observer does not recognize the sigil. |

Next checks:

- Keep equipment records scene-specific unless multiple sources support a wider cultural or unit rule.
- Import only scene-backed visual/material notes; broader faction/culture conclusions need separate support.

Integrated on 2026-10-06:

- `item_canon_bible.md`: scene-specific prose sections already exist for Malazan Marine Kit, Icarium's maintained weapons, Scabandari/Tiste Edur kit, Lostara's cleaned iron blade, Teblor bloodwood armour, Barghast coin-threaded hauberk and Kallor's rain-scene armour.
- `canon_evidence_index_seed.json`: added eight scene-audited claims for GotM Malazan field kit, DHG Icarium weapon maintenance, MT Scabandari harness/Matron-hide cape, DoD Lostara blade cleaning, HoC Teblor bloodwood armour, MoI Humbrall Taur coin-threaded hauberk, MoI Kallor chain surcoat/great-helm and RG outsider-observed blackened bronze wolf-sigil hauberk.
- Validation passed: `python -m json.tool work/malazan_design/canon_evidence_index_seed.json`, `python tools/canon_evidence_validator.py` and `python tools/item_material_visual_audit_validator.py`.
- Still not a topic lock: wider cultural armour norms, faction identity markers and character visual sheets need later full audits.

### `items-materials-batch-03-personal-tokens-small-objects`

Status: `partial-scene-review-started`.

Reviewed source pages so far:

- `gotm` p0004, Ganoes Paran recognizes a Bridgeburner commander by the silver burning-bridge brooch.
- `dhg` p0253, Felisin finds Baudin's concealed deer-hide packet and covert tools.
- `moi` p1144, Quick Ben places a small pebble before Whiskeyjack's dais.
- `rg` p0069, Fear retrieves keys and polished Merude-associated stones from a dead Edur warrior's belt pouch.

Initial classification:

| Finding | Decision | Destination | Notes |
| --- | --- | --- | --- |
| `personal-small-03-01-bridgeburner-silver-brooch` | accept-as-scene-only | `item_canon_bible.md`, `identity_marker_model_seed.json`, later Bridgeburner visual profile | Strong visual identity anchor: dark grey cloak, silver stone bridge, ruby flames. Do not infer universal issue/rank marker yet. |
| `personal-small-03-02-baudin-hidden-tool-packet` | accept-canon-fact-with-boundary | `item_canon_bible.md`, `mundane_utility_kit_model_seed.json`, later Baudin/Claw profile | Strong covert-kit scene. Contents are explicit; poison on the cat talon is Felisin's fear, not established. |
| `personal-small-03-06-quick-ben-small-pebble-marker` | accept-canon-fact-with-boundary | `item_canon_bible.md`, `ritual_ward_object_model_seed.json`, later Quick Ben profile | Strong for carried pebble and placed marker. Practical, symbolic or magical function remains unknown. |
| `personal-small-03-09-fear-sengar-keys-and-merude-stones` | accept-canon-fact-with-attributed-inference | `item_canon_bible.md`, `peoples_cultures_canon_bible.md` later | Keys are physical/practical; Merude-shore childhood reading belongs to Fear. Do not generalize as all Edur personal stones. |

Integrated on 2026-10-06:

- `item_canon_bible.md`: added scene anchors under Quick Ben pebbles and personal trinkets/small objects.
- `canon_evidence_index_seed.json`: added four scene-audited claims for the brooch, Baudin packet, Quick Ben pebble and Edur pouch/stone scene.
- Validation passed: `python -m json.tool work/malazan_design/canon_evidence_index_seed.json` and `python tools/canon_evidence_validator.py`.
- Remaining in this batch: Picker wax tablet, Mhybe bracelet, Itkovian barrow gifts, Bugg belt, Samar Dev tools and Onyx archer chain/rings still need scene review before import.
