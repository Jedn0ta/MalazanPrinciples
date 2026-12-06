# Modulární dodávka — 6. prosince 2026

Hlavní výstup pro hru je soupis assetů a jejich instancí: city-streaming/assembly.json a world.json. Tabulky placements.csv a asset-usage.csv ukazují přesné transformace a opakované použití modelů. Samostatný ZIP releases/Darujhistan_Modular_v3.zip obsahuje všechny modelové závislosti a nepotřebuje celoměstský GLB ani Blender soubor. V3 označuje balíček; parcelace zůstává medina-map-frontage-2 a ID CITY-M2 se nemění.

Sestava má 6 432 instancí, 1 008 definic assetů v 55 GLB souborech a 3 024 stavebních objektů. Ověřena shoda s kanonickými soubory oblastí, úplnost modelů, LOD a zabalených textur. Nejde o nové rozmístění ani nové architektonické modely. Podrobný rozsah a postupy jsou v city-streaming/ASSEMBLY.md.

---

# Aktuální dokončené navázání — 6. prosince 2026

Revize medina-map-frontage-2: 2 845 běžných domů, 34 přízemních skladů, 9 dominant a 136 chatrčí. Dokončené sestavení, samostatné GLB, Blender, aktualizované rendery a prostorový export jsou v city-complete a city-streaming. Opraven pád na rozměrech skladů, detailní odkazy nižších variant, zachování střech v LOD a uvolňování textur načítače.

Na upozornění uživatele byla odstraněna posunutá pravoúhlá síť. Domy podél mapových ulic mají přednost; ostatní sledují nepravidelné navržené uličky. Každý dům uchovává určující úsek průčelí. Původní mapové linie ani kotvy dominant se nepřepisují. Neoznačovat doplněné parcely za knižní půdorysy. Nová ID CITY-M2 zabraňují záměně se starší parcelací.

Rozsah je exteriér; interiéry, herní navmesh, průchodné kolize podloubí, obyvatelé a UI integrace editoru zůstávají další prací. Aktuální údaje mají přednost před historickým stavem níže.

---

# Darúdžhistán — trvalé zadání a předání práce

HRA / ADAPTACE. Poslední potvrzení uživatelem: **6. prosince 2026**.
Tento záznam je závazný podklad pro pokračování herního modelu; není knižním důkazem.

## Potvrzený výtvarný směr

- **Tuniská medina / orientální město.** Uživatel výslovně potvrdil, že již vytvořené assety byly dobré a město má odpovídat jejich architektuře.
- Použít existující sady `assets/medina`, `assets/builder-kit` a podle vhodnosti `assets/rooftops`. Vápenná omítka, kámen, modré okenice, oblouková ostění, keramické pásy, arkýře, balkony, římsy, dvory a rozmanité ploché střechy. Nenahrazovat tuto práci generickými bloky s černými čtvercovými panely oken.
- Domy mají zachovat proporce assetů. Neprotahovat okna ani celou fasádu do rozměrů libovolné parcely. Výškovou pestrost a umístění vysokých domů řešit záměrně; samotný fakt, že sada obsahuje 4–7 podlaží, neopravňuje k jednotvárné vysoké zástavbě.
- Výřez města má mít **nepravidelný obrys**, přirozeně zahrnout přístav a blízkou vodu, podobně jako uživatelův růžově vyznačený obrys na snímku. Rozsáhlá obdélníková zemní a vodní deska není požadovaný výsledek.
- Reliéf má být čitelně členitý a vycházet z přečtených zdrojových poznámek: stoupání od přístavu, čtyři úrovně, vnitřní kopce, K'rulův vrch a Majesty Hill. Konkrétní výšky a tvary jsou návrh adaptace, nikoli nově doložená topografie.

## Požadavky hry a editoru

- Město je **popis + modelová knihovna + instance**, nikoli povinný jediný monolitický model.
- Stejné budovy a moduly sdílejí jeden model; instance mají stabilní ID a transformaci. Podrobnější metadata zahrnují čtvrť, blok, návrhovou funkci, vstup, podlaží, modelovou variantu a zdrojové vazby.
- Oblasti se načítají postupně. Celá Blender scéna je autorská/kontrolní sestava, ne podmínka běhu hry.
- Respektovat souběžně vyvíjený editor. Jeho starší přístavní scéna má 6 355 objektů a nepředstavuje nově dokončené město. Připravený modul `city-streaming/stream-city.mjs` používá Three.js a GLTFLoader; změny UI a formátu editoru nejsou automaticky součástí tohoto úkolu.
- Interiéry, obyvatelé, questy, vlastnictví domů a engine navmesh nejsou automaticky dokončené jen tím, že existuje exteriér. Nevyplňovat tyto údaje domněnkami.

## Kde navázat

| Cesta v repozitáři | Význam |
| --- | --- |
| `game/cities/darujhistan/assets/medina/README.md` | Šest domů, šest plášťů, pět modulů; popis tuniského směru. |
| `game/cities/darujhistan/assets/medina/medina-catalog.json` | Recepty, rozměry, podlaží, kolize a odkazy na společné moduly. |
| `game/cities/darujhistan/assets/builder-kit/builder-catalog.json` | Okna, dveře, fasády, balkony, římsy, uličky a další samostatné moduly. |
| `game/cities/darujhistan/assets/landmarks/environment-reviewed.json` | Přečtené zdrojové poznámky; zejména ENV-GOTM-175, 179 a 191 pro siluetu a terén. |
| `game/cities/darujhistan/city-complete/` | Generátory celoměstského exteriéru a jeho kontrolní výstupy. |
| `game/cities/darujhistan/city-streaming/` | Modelový katalog, prostorové oblasti, metadata a načítací modul. |

## Stav při změně zadání

První dokončená celoměstská sestava měla zachovanou mapovou parcelaci a funkční exporty, ale **nevyhovující generickou architekturu a příliš ploché rozsáhlé okolí**. Uživatel požádal o nápravu ještě před zveřejněním. Tuto podobu nepovažovat za výtvarně schválenou.

Modulární export byl otestován na původní sestavě: všechny reference a geometrie odpovídaly zdroji, fungovalo částečné načítání, sdílení sítí, uvolnění paměti a uchování editací. Po změně města je nutné exporty a kontroly obnovit.

Sada mediny byla nalezena v dostupném pracovním adresáři `tmp/malaz-assets/game/cities/darujhistan/assets/medina`. K okamžiku tohoto záznamu nebyla součástí výchozího commitu `018f9700dda2a2591a9f308b49a5c9360cf14e32` větve `assets/darujhistan-city`; při navázání ověřit aktuální větev a publikované soubory. Nezaměnit nepřítomnost sady ve starém checkoutu za neexistenci již vytvořených assetů.

Další chat má nejprve přečíst tento soubor, prohlédnout náhledy uvedených sad a ověřit aktuální stav výstupů. Záznam aktualizovat při dalším výslovném rozhodnutí uživatele.
