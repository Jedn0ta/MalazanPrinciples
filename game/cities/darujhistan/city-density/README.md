# Darujhistan — návrh hustšího města

Navazující [město s členitým nábřežím](../city-harbour/README.md) přidává natočené nábřeží, různá mola, pobřežní sklady a samostatné kolizní plochy přístaviště. Původní hustší základ je zachován v tomto adresáři.

**HRA / ADAPTACE · návrh objemů 0.1 · 6. prosince 2026**

Město s většími domy pro více domácností: **3 206 běžných staveb v 296 dvorových blocích**, tři dříve připravené dominanty a čtyři provizorní hmoty významných sídel. Celkem je tedy vykresleno **3 213 stavebních objektů**. Samostatné části zdí, stromy a prázdné rezervace míst nejsou budovy. Tento návrh nahrazuje představu deseti tisíc malých domů; pevný počet lidí na jeden dům nepoužívá.

![Celé město a Tender Island](city-density-overview.jpg)

![Detail dvorových bloků](city-density-detail.jpg)

[Pohled shora se severem nahoře](city-density-north.jpg) · [Blender](darujhistan-density.blend) · [GLB](darujhistan-density.glb) · [Přesné počty a scénáře](density-summary.json)

## Domy, obyvatelé a návštěvníci

Domy mají dvě až šest podlaží. Větší půdorysy, více bytů v patrech a společné dvory dovolují vysokou kapacitu bez velkého počtu samostatných staveb. Plocha skladů, dílen, obchodů a veřejných provozů se nepočítá jako bydlení. Z obytné části hrubé podlažní plochy ponechává model 72 % na čistou užitnou plochu; ostatní zabírají konstrukce a společné komunikace. **Všechny tyto podíly jsou návrhové předpoklady.**

Celkem vychází přibližně **2,55 milionu m² čisté obytné plochy** při zvoleném návrhovém měřítku.

| Návrhová čistá obytná plocha na osobu | Vypočtená kapacita bydlení |
| --- | ---: |
| 20 m² | 127 315 |
| 16 m² | 159 143 |
| 12 m² | 212 191 |
| 8 m², varianta vysoké obsazenosti | 318 287 |

Nejde o historické normy, doporučené bydlení ani doloženou demografii. Jednotlivé domy se kapacitou liší. K ubytování přesně 300 000 osob by při této podlažní ploše připadalo přibližně 8,49 m² na osobu.

V *Gardens of the Moon*, na straně 637 místního textového korpusu, Baruk během slavnosti mluví o třech stech tisících lidí v Darujhistanu a v ulicích. Pasáž **nerozděluje stálé obyvatele, hosty a příchozí**. Počet návštěvníků proto zůstává neznámý a nedopočítává se jako libovolný rozdíl do 300 000. Člověk, který právě chodí po městě, může být současně místním obyvatelem; při počítání přítomných se nesmí započítat dvakrát. Herní dav je samostatná vrstva, nikoli požadavek na jednu postavu v každé domácnosti.

## Prostorový návrh

| Pracovní oblast | Běžné stavby | Průměrná podlažnost |
| --- | ---: | ---: |
| Gadrobi | 1 017 | 3,90 |
| Marsh | 419 | 4,84 |
| Lakefront | 440 | 4,89 |
| Daru | 619 | 5,04 |
| Higher Estates | 711 | 2,99 |

Hranice těchto oblastí jsou návrhové, odvozené od orientačních bodů, nikoli administrativní hranice přečtené z mapy. Ploché střechy převažují; doplňují je obloukové, sedlové a pavilonové tvary. Typové fasády slouží k posouzení výšky a hustoty. Nejsou konečným výtvarným řešením jednotlivých domů.

Pobřeží, hlavní trasy a orientační body přebírají existující [mapový přepis](../MAPS.md). Čtyři terénní úrovně stoupají východním směrem; jejich přesné hranice, výšky 5/21/39/61 m i nájezdy jsou nově navržené. Měřítko **18 návrhových metrů na původní autorskou jednotku není ověřenou kalibrací knižní mapy**. Pracovní obvod má při tomto měřítku 3,145 km² a půdorysy běžných staveb pokrývají 38,7 %. Změna měřítka mění plochy i kapacitní výpočty.

Mapa pochází z *Toll the Hounds*, popis městské hustoty z *Gardens of the Moon*. Shodný stav města v obou dějových obdobích není doložen. Podklady a hranice jejich výkladu zachycuje [source-evidence.json](source-evidence.json); knižní text ani skeny nejsou součástí tohoto adresáře.

## Co je hotové a co návrh ještě neřeší

Hotový je reprodukovatelný objemový návrh, sdílené modely domů, rezervace dominant, export a tři náhledy. Kontroly ověřují nepřekrývání parcel, odstup běžných domů od tras převzatých z mapy, umístění uvnitř pracovního obvodu, numerickou platnost geometrie, výpočet ploch a skutečné transformace všech 3 206 domů po importu GLB. Viz [validation-report.json](validation-report.json) a [import-report.json](import-report.json).

Základní síť obsahuje 1 805 generovaných os průchodů. To **neznamená splnění knižní zmínky o více než 20 000 uličkách**. Část os se při vykreslení krátí u břehu a parcel. Ještě chybí dokončená nepravidelná síť drobných průchodů, ověření souvislé průchodnosti, pět obchodních přístupových tras a správné uspořádání dvanácti plus dvanácti bran mezi úrovněmi. Lokální terén, opěrné konstrukce a napojení vstupů vyžadují další průchod.

Interiéry, kolize pro engine, navigační síť, simulace davů, detailní přístav a finální vegetace nejsou součástí této verze. Současný model je určen pro rozhodnutí o hustotě a velikosti domů.

## Obnovení modelu

Z kořene repozitáře, s Pythonem 3.10+ a Blenderem 4.0:

```sh
python game/cities/darujhistan/city-density/plan_density.py
blender -b --python-exit-code 1 --python game/cities/darujhistan/city-density/build_density.py -- --render
python game/cities/darujhistan/city-density/validate_density.py
blender -b --python-exit-code 1 --python game/cities/darujhistan/city-density/check_density_import.py
```

Generování používá pevné náhodné semeno. Vyžaduje soubory existujícího mapového základu a tři modely v `assets/landmarks`; textový knižní korpus k sestavení modelu nepotřebuje.
