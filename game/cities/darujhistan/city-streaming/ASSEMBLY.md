# Darúdžhistán — sestava assetů

**HRA / ADAPTACE.** Město je knihovna sdílených modelů a seznam jejich umístění. Každý dům má vlastní ID, polohu, natočení a měřítko. Stejný model lze použít opakovaně. Celoměstský GLB ani Blender soubor nejsou k načtení potřeba.

| Soubor | Obsah |
| --- | --- |
| `assembly.json` | Úplný soupis assetů a všech instancí na jednom místě, včetně transformací, metadat a otisků závislostí. |
| `placements.csv` | Tabulka umístění pro prohlížení a filtrování: ID, model, soubor, uzel, oblast, poloha, rotace, měřítko, podlaží a čtvrť. |
| `asset-usage.csv` | Každý sdílený asset, počet použití a odkazy na běžnou i detailní geometrii. |
| `world.json` | Vstup do dodaného postupného načítače pro Three.js. |
| `catalog.json` | Katalog modelů, hranice, úrovně detailu a kontrolní součty. |
| `chunks/*.json` | Rozmístění rozdělené do oblastí. Z těchto souborů se generuje úplný soupis. |
| `world-description.json` | Obrys, pobřeží, ulice, brány a zdrojové vazby; rozlišuje mapové linie a navrženou zástavbu. |

## Jak město složit

1. Načtěte `assembly.json`. Pro každou instanci vyhledejte její `asset` v tabulce `assets`.
2. Načtěte GLB uvedené v `pack` a vyberte uzel podle `extras.assetId == node`. Hodnota `$scene` označuje celý kořen modelu.
3. Vytvořte instanci se sdílenou geometrií a materiály. Použijte její úplnou světovou transformaci.
4. Pro blízký pohled lze použít položku `lods` s `level: 0`. Dodaný načítač ji vybírá přes `modelQuality: 'authored'`; automatický přechod podle vzdálenosti není součástí dodávky.
5. Záznamy `role: 'collision'` jsou neviditelná podkladová geometrie pro fyziku. Nevykreslujte je jako domy.

Souřadnice jsou pravotočivé, **Y nahoru, −Z sever**. Rotace je quaternion v pořadí **X, Y, Z, W**. Matice mají 16 hodnot po sloupcích. Transformace instancí již obsahují mapové měřítko; podruhé je nenásobte. Přesná metrická kalibrace mapy není potvrzená. Mapové linie v `world-description.json` zůstávají ve zdrojových XY souřadnicích a mají uveden převod.

Umístění v `chunks` jsou autoritativní pro runtime. `assembly.json` a CSV jsou jejich odvozený přehled pro přenos, kontrolu a další integraci. Po změně oblastí je obnovte příkazem `python build_assembly.py`. Samostatná kontrola `python validate_assembly.py` funguje i v rozbaleném modulárním ZIPu, bez Blenderu a bez celoměstského modelu.

## Obsah této verze

Sestava obsahuje **3 024 stavebních objektů**: 2 845 běžných domů, 34 přízemních skladů, 136 chatrčí a 9 dominant. Celkem je v soupisu **6 432 instancí**, včetně rozdělených povrchů a kolizí. Počet instancí tedy není počet domů. Přesné počty podle kategorií jsou v `assembly-build-report.json`.

Rozvržení `medina-map-frontage-2` zachovává pobřeží a mapové kotvy. 613 běžných domů přednostně sleduje mapové ulice; další domy navazují na navržené nepravidelné uličky. Domy zachovávají rovnoměrné měřítko v osách. Budovy jsou opakovaně použitelné celky; tento soupis nerozkládá jejich fasády na jednotlivá okna.

V ZIPu zachovejte strukturu složek: detailní modely leží také v `../assets/medina/models/` a `../city-complete/house-models/`. Ve složce `city-complete` jsou v tomto ZIPu pouze potřebné samostatné domy a náhledy. Hlavní vstup je `city-streaming/world.json` nebo úplný soupis `assembly.json`.

Rozsah je exteriér. Interiéry, obyvatelé, herní navmesh, průchodné kolize podloubí a přímé načtení tohoto formátu v UI editoru zůstávají samostatnou prací. Přesun domu vyžaduje upravit také jeho fyziku a příslušnost k oblasti; soupis sám tuto změnu neprovádí. Předložený model je herní adaptace, nikoli nově doložený knižní plán každého domu.
