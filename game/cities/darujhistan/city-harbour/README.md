# Darujhistan – město s členitým nábřežím

**HRA / ADAPTACE – NAVRH – 6. prosince 2026**

Navazuje na [hustší městskou zástavbu](../city-density/README.md). Její původní domy a dominanty zůstávají na svých místech. Nábřeží, mola a pobřežní sklady jsou již součástí společné scény.

![Celek města](city-harbour-overview.jpg)

![Pobřežní čtvrť](lakefront-district.jpg)

| Soubor | Použití |
| --- | --- |
| [Blenderová scéna](darujhistan-city-harbour.blend) | Celé město, sdílené sítě domů, upravený pobřežní terén a samostatné kolekce nábřeží, mol a skladů. |
| [Městský GLB](darujhistan-city-harbour.glb) | Viditelná geometrie celého města. GLB má +Y nahoru; autorský Blender má +Z nahoru a +Y na sever. |
| [Kolize nábřeží a mol](harbour-collision.glb) | Samostatná pevná tělesa pro kamenné nábřeží a paluby nepoškozených mol. Importovat do stejného počátku a měřítka jako město. |
| [Rozmístění a trasy](harbour-placements.json) | Přesné transformace, původní i členitější břeh, nové sklady a propojená síť pracovních navigačních bodů přístaviště. |
| [Výsledky kontroly](validation-report.json) | Kontrola skutečně importovaných GLB, průchodné osy nad kolizními plochami, odstupy od parcel a zachování mapových bodů. |

## Co přibylo

- 658 kamenných nábřežních modulů, natočených podle místní tečny břehu.
- 10 mol sestavených z 51 dřevěných dílů, s různými délkami a úhly. Délky v návrhovém měřítku jsou přibližně 17–46 jednotek.
- 40 otevřených člunů, 44 vyvazovacích pacholat, 20 svinutých lan a 6 schodišť k vodě.
- 34 pobřežních skladů, jejichž půdorysy sledují břeh, s rozdílnými rozměry, odstupy a dvěma nebo třemi podlažími. Nemají přidělenou obytnou kapacitu.

Základ obsahuje 3 206 běžných budov, tři modelované dominanty a čtyři provizorní hmoty významných sídel. Nová scéna s 34 sklady tedy obsahuje 3 247 stavebních objektů. Návrhové populační scénáře předchozí verze zůstávají beze změny; přístavní rekvizity ani sklady nepřidávají fiktivní obyvatele.

![Nábřeží a nestejně natočené stavby](harbour-detail.jpg)

## Mapa, natočení a nepravidelnost

Základní obrys stále vychází z [mapového podkladu](../MAPS.md). Všech 46 původních bodů pobřeží je uchováno přesně a samostatně od návrhových bodů. Natáčení nepoužívá zámek na světové osy X/Y. Každý úsek má vlastní směr; mola se od místní kolmice navíc odchylují o různé úhly a sklady mají různé odstupy od břehu.

Mezi původními mapovými body jsou kratší lomené úseky zdiva s boční odchylkou nejvýše 3,8 návrhové jednotky, tedy přibližně jeden pixel původního mapového přepisu. Tyto malé nerovnosti jsou **autorský detail adaptace**, nikoli nově vyčtené mapové informace. Pobřežní terén byl upraven ke stejné linii, aby za zdí nevznikaly mezery do vody. Původní přepis mapy není přepsán.

Vnitřní město zatím zachovává objemovou zástavbu předchozí etapy. Její opakující se bloky vyžadují další přizpůsobení konkrétním ulicím. Tato verze řeší zejména břeh a jeho bezprostřední okolí; nepředstírá dokončenou nepravidelnou parcelaci všech čtvrtí.

## Hranice herní připravenosti

Export kolizí obsahuje nábřeží a paluby, včetně spojů v lomech zdiva. Síť bodů propojuje celé nové nábřeží se všemi deseti moly. Kontrola ověřuje osy tras proti skutečně exportovaným kolizím; numerická tolerance spojů po exportu do float32 je 0,001 návrhové jednotky.

Nejde o hotový navmesh celého města ani test pohybu kapsle konkrétního enginu. Schodiště, čluny, rekvizity, vnitřní město a vstupy do domů ještě potřebují vlastní herní kolize a napojení. Čluny nemají animaci a sklady nemají interiéry. U celého města zůstávají otevřené terénní přechody, brány mezi úrovněmi a detailní vedení uliček.

Měřítko je návrhové, nikoli potvrzená metrická kalibrace knižní mapy. Přesná poloha jednotlivých mol, skladů a přístavních detailů je NAVRH. Rozlišení mapy a herní geometrie je závazné i pro další práci; viz [rozhodnutí](DECISIONS.md).

## Obnovení

Z kořene repozitáře, po vytvoření hustšího městského základu:

```sh
blender -b --python-exit-code 1 --python game/cities/darujhistan/city-harbour/build_harbour.py -- --render
blender -b --python-exit-code 1 --python game/cities/darujhistan/city-harbour/validate_harbour.py
```

Ověřeno v Blenderu 4.0.2. Generátor má pevné semeno a používá existující knihovnu nábřeží LOD1. Sken mapy ani text knih se do výstupů nepřibalují.
