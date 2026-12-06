# Darujhistan · základy městského modelu

Navazující [sada významných budov](../assets/landmarks/README.md) přidává K’rulův chrám se zvonicí, Phoenix Inn a Hinterovu věž, plán 14 míst a samostatný městský model s jejich osazením. Obsahuje také index knižních popisů prostředí a průběžně zpracované poznámky.

**HRA / ADAPTACE · NÁVRH · revize 2**

![Objemový celek města kolem zálivu](city-overview.jpg)

Základ pro stavbu čtvrtí, ulic a střech v měřítku města. Jednobarevné materiály odlišují terén, vodu, cesty, zástavbu a jednotlivé typy zástavby. Tvary jsou čitelné bez textur.

| Soubor | Obsah |
| --- | --- |
| [Mapa základu](map-plan.svg) | Přepis viditelné geometrie se severem nahoře, všech 13 očíslovaných bodů a umístění navrženého bazaru. |
| [Blenderová scéna](darujhistan-foundation.blend) | Tři scény pro městský celek, samostatný výřez bazaru a katalog modulů. Městská zástavba používá editovatelné objekty se sdílenými sítěmi. |
| [Městský GLB](darujhistan-city.glb) | Jedna scéna městského celku s oddělenými objekty, názvy a označením zdrojového stavu. |
| [Modulární GLB](darujhistan-modules.glb) | Samostatné uzly v jedné katalogové scéně. Lokální pivot je u paty objektu. Katalogový posun slouží k přehlednému rozložení v souboru. |
| [Přepis mapy](../maps/trace-tth-page06.json) · [Doplnění podle mapy bez vazby](../maps/trace-darujhistan-online.json) · [Návrhová geometrie](layout.json) · [Rozmístění](city-placements.json) | Stránkové souřadnice, pracovní transformace, návrhové spojky, moduly a jejich umístění pro map builder. |

## Závazné vazby pro tuto revizi

Podkladem je *Toll the Hounds*, fyzická strana 6 projektového PDF. Křivky pobřeží Daru Bay, Tender Island, molo, hlavní i vybrané vedlejší cesty a viditelné úseky hradeb jsou zjednodušené ruční odečty. Původní čísla orientačních bodů zůstala zachována. Na značkách v mapě stojí pracovní objemy. Půdorysy, výšky a vzhled věží, budov a kopců mají stav NÁVRH.

Ve druhé revizi je střed doplněný podle [úplné mapy bez vazby](https://www.malazanmaps.com/map/darujhistan/). Přibylo devět pozorovaných linií, včetně břehu Daru Bay, Second Tier Way, jižní hradby a uliček v Lakefront a Daru District. U jižní brány zůstává průchod. Původní tři oranžové spojky byly nahrazeny překreslenými úseky. Souřadnice z čisté mapy mají vlastní vrstvu a odkaz na zdroj. U napojení na dřívější přepis jsou přibližně srovnané podle společných orientačních bodů. [Registr mapového podkladu](../MAPS.md)

Transformace vychází z přibližné osy severky a používá +Y pro sever v Blenderu. Jednotka lišty 1m na mapě zůstává nepotvrzená. Rozměry jsou pracovní modelové jednotky. Převod souřadnic do GLB je (x, y, z) → (x, z, −y). Mapa je z osmého dílu. Dějové období hry zůstává otevřené.

## Zástavba a bazar

![Modulární bazar s obloukovými vstupy, úzkou uličkou a otevřeným dvorkem](bazaar.jpg)

Městské jádro kombinuje nízké dílny, vysoké řadové domy, slepé fasády, ustoupená patra, domy kolem dvora, obloukové střechy a věžové dominanty. Stěna a okenice jsou samostatné moduly. Výřez bazaru kombinuje dva obloukové vstupy, částečně krytou osu se stánky, otevřené místo s vodou, boční průchod a pracovní střešní spojku. Umístění bazaru u Gadrobi je herní rozhodnutí pro tuto ukázku.

## Úpravy mapy po jednotlivých objektech

Stáhni [doplněk Darujhistan Map Editor](darujhistan_map_editor.py). V Blenderu 4.3 otevři **Edit → Preferences → Add-ons → Install from Disk**, vyber soubor a doplněk povol. Otevři [městský model](darujhistan-foundation.blend) nebo jeho pracovní kopii. Ve scéně města nebo bazaru stiskni v 3D pohledu **N** a otevři panel **Darujhistan**.

| Akce | Co dělá |
| --- | --- |
| Přidat u 3D kurzoru | Vloží zvolený modul na pozici 3D kurzoru. Pak ho lze normálně posunout, otočit a škálovat. |
| Vyměnit vybraný objekt | Aktivní budova nebo předmět dostane novou geometrii. Zachová pozici, natočení a měřítko. |
| Osamostatnit geometrii | Vytvoří vlastní síť objektu, takže úpravy vrcholů v **Edit Mode** neovlivní jiné kopie. |
| Odebrat vybrané objekty | Odebere herní objekty v aktuální scéně. Mapové linie a katalog jsou před odebráním přes panel chráněné. |
| Zkopírovat výběr do katalogu | Vloží vybranou importovanou síť do katalogu pro další použití. Před kopírováním nastav patu objektu jako jeho pivot a aplikuj požadované natočení a měřítko. |

Ruční změny ukládej do pracovní kopie Blender souboru. Panel umí exportovat aktivní scénu do GLB i s upraveným rozmístěním. Soubor s výchozími rozmístěními slouží generátoru jako výstup jeho původního běhu. Ruční změny se do něj nezapisují. Pro jemnější členění použij samostatné fasádní a pouliční díly z [dřívější stavebnice](../assets/builder-kit/README.md).


Model pokrývá jádro u zálivu a vybrané vnější příjezdy. Hustota zástavby je pracovní a část předměstí zatím tvoří terén. Výsledek poskytuje vizuální geometrii a rozmístění. Navmesh, hráčské kolize a trasy se ladí v cílovém enginu po volbě měřítka.

V adresáři spusť `blender -b --python build_city.py -- --render` pro obnovu obou modelů a náhledů. `python3 draw_plan.py` obnoví SVG. `python3 validate_city.py` ověří přepis, vazby na mapové body a exporty.
