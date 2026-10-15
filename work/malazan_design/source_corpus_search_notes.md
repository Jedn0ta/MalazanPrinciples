# Source Corpus Search Notes

Working notes from the ten-book page-text cache. These notes are not locked canon claims. They identify candidate source neighborhoods for future evidence records, ecology profiles, item/material profiles and visual locks.

Rules:

- Treat these entries as search leads, not final lore.
- Before promoting any entry to evidence, inspect the neighboring pages and decide the correct book gate.
- Keep book facts separate from game adaptation when promoting an entry.
- Do not quote long passages from the source texts in production data.

## 2026-10-06 - Food, Plant, Substance Candidates

Cache status:

- `source_cache_validator.py`: `books=10`, `totalPages=12673`, `warnings=0`, `errors=0`

Useful candidate clusters:

- `rustleaf`: candidate for substance/plant audit. Search neighborhoods include `work/source_cache/malazan_text_pages/malazan_5_midnight_tides/p0334.txt`, `work/source_cache/malazan_text_pages/malazan_5_midnight_tides/p0507.txt`, `work/source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0137.txt`, `work/source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0250.txt`, `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0989.txt`, `work/source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0366.txt`.
- `fat root`: candidate for Letherii/Tehol-era everyday item/substance audit. Search neighborhoods include `work/source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0156.txt`, `work/source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0157.txt`, `work/source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0159.txt`, `work/source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0162.txt`.
- `Carelbarra honey`: candidate for Y'Ghatan/BH-gated substance, healing and altered-state audit. Search neighborhoods include `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0519.txt`, `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0521.txt`, `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0523.txt`, `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0586.txt`.
- `Anibar black grain`: already promoted to ecology profile, but future visual/detail audit should use the stronger page neighborhoods `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0748.txt`, `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0872.txt`, `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0873.txt`.
- `rice wine / rice piss`: candidate for regional drink and food-trade audit. Search neighborhoods include `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0034.txt`, `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0045.txt`, `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0578.txt`, `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0582.txt`, `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0584.txt`, `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1490.txt`, `work/source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1229.txt`.
- `preserved/dried fruits`: candidate for travel ration, market and cargo audit. Search neighborhoods include `work/source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0249.txt`, `work/source_cache/malazan_text_pages/malazan_4_house_of_chains/p0984.txt`, `work/source_cache/malazan_text_pages/malazan_5_midnight_tides/p0019.txt`, `work/source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0335.txt`, `work/source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0245.txt`, `work/source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0284.txt`.
- `pine nut paste`: candidate for food/travel ration audit. Search neighborhood: `work/source_cache/malazan_text_pages/malazan_5_midnight_tides/p0769.txt`.
- `gaenth-berry ink`: candidate for material/ink/visual audit rather than food. Search neighborhood: `work/source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1388.txt`.
- `berries, spices and medicines`: candidate trade-goods cluster, but current hit appears in a narrated/ironic context and needs careful source-neighborhood review before evidence promotion. Search neighborhood: `work/source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0389.txt`.

## 2026-10-06 - Retrocheck Of Recent Flora/Crop Batches

Scope:

- checked recent Flora Material Batch 7 and Crop Food Batch 8 terms against `work/source_cache/malazan_text_pages`, which contains all 10 books;
- this is a search pass, not a final scene-audit lock.

Result:

- `leadwood`: confirmed in `gotm` and `dhg` neighborhoods; no late-series contradiction found in the quick pass.
- `cedar/redwood forest`: confirmed across `gotm`, `dhg`, `moi`, `hoc`, `mt`, `bh`, `rg`, `tth` and late hits; batch remains valid as a broad regional forest/material seed, but final art must stay region-specific.
- `kelp/sea grasses`: confirmed in `dhg`; `rg` dead-kelp shoreline hit also supports the coastal/wrack profile.
- `olives/olive oil`: confirmed in `moi`, `mt`, `bh` and `tth`; BH Y'Ghatan oil/groves remain the strongest tactical/siege source.
- `vineyards/grapes/wine`: confirmed in `gotm`, `dhg`, `hoc`, `mt`, `bh`, `tth` and late casual references; no reason to collapse these into one universal wine culture.
- `Anibar black grain`: confirmed as BH-specific in the quick pass; later ten-book search did not show a broader generic use.
- `Darujhistan market crops`: confirmed as GotM-specific market-supply support; later `root crops` hits should not retroactively rewrite the Darujhistan market profile.
- `irrigated/oasis crops`: confirmed in DHG/HoC/BH search neighborhoods; still needs scene-audited regional map locks before final tile art.

Correction found:

- `rustleaf` is not BH-first when treated alone. The old combined `rustleaf_itralbe` claim can remain BH-gated for the paired smoke/intoxicant context, but rustleaf itself needs a separate MT-gated claim and substance entry.

Immediate promotion candidates:

- `rustleaf`: likely belongs under item/substance and flora/material, with separate smoking/tea/social-use notes.
- `Carelbarra honey`: likely belongs under substance/healing/food, with BH spoiler gate and strong anti-generic-healing-honey guardrail.
- `fat root`: likely belongs under Letherii everyday item/substance, but exact usage should be handled carefully and mature-content UI policy may be needed.

Promoted in this pass:

- `rustleaf`: promoted to `claim_rustleaf_smoke_tea_social_substance_mt_bh_tth_dod_tcg`, `item_registry_seed.json`, `substance_status_effect_model_seed.json` and `item_material_visual_audit_seed.json`.
- `Carelbarra honey`: promoted to `claim_carelbarra_honey_yghatan_healing_vision_bh`, `item_registry_seed.json`, `substance_status_effect_model_seed.json` and `item_material_visual_audit_seed.json`; keep it BH/Y'Ghatan-gated and block ordinary-honey or shop-potion handling.
- `fat root`: promoted to `claim_fat_root_body_altering_letherii_trade_rg`, `item_registry_seed.json`, `substance_status_effect_model_seed.json` and `item_material_visual_audit_seed.json`; keep it RG/Lether/Tehol-gated with mature-content tooltip policy and no generic food/crafting use.
- `rice wine / rice piss`: promoted to `claim_rice_wine_kanese_itko_kan_social_drink_bh_dod`, `item_registry_seed.json` and `item_material_visual_audit_seed.json`; keep it as a regional/social drink and tavern prop, not a dangerous substance or generic wine skin.
- `preserved/dried fruits`: promoted to `claim_dried_preserved_fruit_travel_storage_dhg_hoc_mt_rg_tth`, `item_registry_seed.json` and `item_material_visual_audit_seed.json`; keep it as ordinary travel/storage food with exact fruit species left open until scene-specific audit.
- `pine nut paste`: promoted to `claim_pine_nut_paste_edur_field_ration_mt`, `item_registry_seed.json` and `item_material_visual_audit_seed.json`; keep it MT-gated and tied to Trull's company field-ration context until broader evidence exists.
- `gaenth-berry ink`: promoted to `claim_gaenth_berry_ink_awl_toc_writing_material_rg`, `item_registry_seed.json` and `item_material_visual_audit_seed.json`; keep it RG-gated and treat as charcoal/marrow/gaenth-berry writing material, not food or magical ink.
- `Eight Spices`: promoted to `claim_eight_spices_trell_jegurra_vision_concoction_bh`, `item_registry_seed.json`, `substance_status_effect_model_seed.json` and `item_material_visual_audit_seed.json`; keep it BH/Trell/Jegurra-gated and preserve preparation/contamination risk.
- `Trygalle Trade Guild`: promoted to `claim_trygalle_trade_guild_warren_logistics_supply_dhg_later` and `food_supply_economy_model_seed.json`; keep it DHG-gated as high-risk warren logistics, not normal merchant service, safe fast travel or repeatable resupply.

Not promoted:

- `berries, spices and medicines`: not promoted as a direct trade-goods claim because the current RG hit is Udinaas's ironic/hypothetical "evil lair" narration. Use it only as a reminder to audit stronger concrete subitems.

Open cautions:

- Some search terms produce many false positives, especially `sage` inside `passage`, and `root` in magical/Azath contexts.
- PDF extraction has OCR/text artifacts. Verify page neighborhoods before creating final evidence records.
- Page file numbers are PDF page indices, not necessarily printed page numbers.

## 2026-10-06 - Trygalle Logistics Reminder

Promotion source:

- User reminder to preserve the Trygalle trade/supply unit in the economy and supply model.
- DHG neighborhoods reviewed: `work/source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0742.txt`, `p0743.txt`, `p0744.txt`, `p0745.txt`, `p0760.txt`, `p0761.txt`.

Promoted:

- `claim_trygalle_trade_guild_warren_logistics_supply_dhg_later`
- `supply_trygalle_warren_logistics`

Canon guardrail:

- Trygalle is a dangerous, expensive, shareholder-guarded warren logistics organization. It may deliver food, water, goods, information, gifts, people and creatures in exceptional contexts, but it must not become a normal shop, free resupply system or safe fast-travel layer.

Open caution:

- Later Trygalle appearances and full carriage/personnel/route details still need their own all-book audit before production use outside DHG-gated delivery scenes.
