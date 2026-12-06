# Darúdžhistán — exteriér s architekturou mediny

**HRA / ADAPTACE — 6. prosince 2026.** Navázání na přerušené sestavení města. Domy používají dříve vytvořenou stavebnici mediny, členitý terén a nepravidelný výřez zahrnující přístav a ostrov. Původní mapové linie a polohy dominant zůstávají zachované; konkrétní rozměry, parcely, výšky a architektura jsou návrhem pro hru.

![Celé město](city-overview.jpg)

| Soubor | Obsah |
| --- | --- |
| [darujhistan-city.blend](darujhistan-city.blend) | Celá editovatelná scéna s vloženými materiály. |
| [darujhistan-city.glb](darujhistan-city.glb) | Samostatný vizuální exteriér, sdílené sítě a materiály. |
| [darujhistan-collision.glb](darujhistan-collision.glb) | Oddělené statické kolize; stejný počátek a měřítko. |
| [Postupně načítané město](../city-streaming/README.md) | Katalog modelů, instance, oblasti a načítač Three.js. |
| [city-layout.json](city-layout.json) | Mapové souřadnice, parcely, ulice, sklady a chatrče. |
| [scene-placements.json](scene-placements.json) | Výsledné transformace běžných domů. |
| [architecture-catalog.json](architecture-catalog.json) | Původ modelů, podlažnost a počty trojúhelníků. |
| [validation-report.json](validation-report.json) | Nezávislý zpětný import a geometrické kontroly. |

[Pohled shora](city-north.jpg) · [Čtvrť](city-district.jpg) · [Detail architektury](architecture-detail.jpg) · [Tržiště a chatrče](market-and-slums.jpg) · [Chrám](temple-district.jpg) · [Brána](tier-gate.jpg) · [Večer](city-blue-hour.jpg)

## Obsah sestavy

Celkem **3 024 stavebních objektů**: 2 845 běžných domů, 34 přízemních přístavních skladů, devět dominant a 136 chatrčí. Brány, hradební věže a stánky nejsou do tohoto součtu zahrnuté.

| Podlaží běžných domů | Počet |
| --- | ---: |
| 1 | 378 |
| 2 | 1 433 |
| 3 | 922 |
| 4 | 112 |

Nižší varianty vznikly odebráním celých podlaží a přesunutím původní střechy. Okna, dveře a výška podlaží se nesmáčknou. Dům má jednotné měřítko ve všech osách. Střešní konstrukce včetně podpěr pergol jsou zachované i v modelu pro vzdálenější pohled; detailní modely jsou dostupné samostatně.

Zůstávají K'rulův chrám se zvonicí, Phoenix Inn, Hinterova věž, Barukovo, Simtalino a Orrovo sídlo, Despotův barbakan, Majesty Hall a Quipův bar. Sestava obsahuje 24 otevřených bran mezi úrovněmi, pět navržených obchodních ramp, deset přístavních mol, mapový vlnolam, čluny, 141 stánků, 713 plynových lamp a 718 stromových instancí.

![Detail původních modelů mediny](architecture-detail.jpg)

Obrys je zaoblený nepravidelný výřez kolem města, přístavu a ostrova. Reliéf stoupá od přístavu přes čtyři úrovně a zvýrazňuje vnitřní kopce. Tvar výřezu ani konkrétní výšky nejsou novým knižním údajem. Návrhová kalibrace je worldXYScale = 0.65: původní mapové XY se uchovávají v popisu, výsledná scéna má XY již přepočtené. GLB převádí Blender [x,y,z] na [x,z,-y].

## Rozsah a kontrola

Dodávka je exteriérová sestava pro další herní práci. Neobsahuje zařízené interiéry, obyvatele, questy, animace bran ani hotový navmesh konkrétního enginu. Statické kolize používají u budov obalové bloky; podloubí tím ještě není připravené pro průchod herní postavy. Přesná topologie všech knižních bran a metrická kalibrace mapy zůstávají otevřené. Počet obyvatel se z počtu domů neodvozuje.

Kontroly ověřují mapové linie a kotvy, nulové průniky parcel domů, skladů a chatrčí, transformace a podlažnost exportů, jednotné měřítko fasád a podporu ulic na skutečném terénu. Úseky mapových os za břehem nebo mimo výřez jsou ve zprávě oddělené. Detailní render dočasně používá původní LOD0 assety; přehled a čtvrť používají skutečnou celoměstskou geometrii.

## Obnovení

Příkazy z tohoto adresáře, s existujícími podklady repozitáře:

    python plan_city.py
    blender -b --factory-startup --python-exit-code 1 --python build_city.py
    blender -b --factory-startup --python-exit-code 1 --python validate_city.py
    blender -b --factory-startup --python-exit-code 1 --python render_review.py -- --all
    blender -b --factory-startup --python-exit-code 1 --python render_dusk.py

Generátory využívají city-density, city-foundation, city-harbour a sady assets/medina a assets/builder-kit. Samostatné výsledné GLB a Blender scéna tyto podklady při otevření nevyžadují. Ověřeno v Blenderu 4.0.2. [Mapové zdroje](../MAPS.md), [zdrojové poznámky](../assets/landmarks/environment-reviewed.json) a [zadání pro pokračování](../DESIGN_CONTINUITY.md) jsou vedené odděleně od herního návrhu.

## Natočení podle ulic

![Stejný výřez před opravou a po opravě](orientation-comparison.png)

Původní posunutá pravoúhlá síť bloků byla odstraněna. Rozvržení nejprve rezervuje 613 domů podél zachovaných mapových ulic a poté doplní nepravidelné místní bloky bez preferovaného světového směru. Všech 2 845 běžných domů má zaznamenanou hranu ulice určující jeho průčelí; kontrola ověřuje shodu natočení s touto hranou. [Srovnávací údaje](orientation-report.json).

Revize parcel je medina-map-frontage-2 a domy mají nová ID CITY-M2. Editace ze staré parcelace nelze automaticky aplikovat na nové domy; načítač nesouhlasící revizi odmítne.
