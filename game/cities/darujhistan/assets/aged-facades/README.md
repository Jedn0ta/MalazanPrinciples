# Darujhistan · stárnutí fasád a různé tvary domů

**HRA / ADAPTACE · NÁVRH · revize 1**

![Čtyři stavební profily s odhaleným zdivem, arkýřem a terasami](aged-street.jpg)

Ukázka spojuje čtyři samostatné objemy v jedné ulici. Každý dům má jiný půdorys, střešní siluetu a rozmístění otvorů. Detaily jsou samostatně vybratelné. Patinu vytvářejí plné barvy, členěná geometrie a stín z reliéfu.

| Celek | Variace |
| --- | --- |
| Čtyři domy | Úzký vysoký dům s ustoupeným patrem, dům s vysunutým dřevěným podlažím, nesouměrný terasový dům a dům s průchodem do dvora a různě vysokými křídly. |
| Opotřebení | Celé stěnové pole s chybějící částí omítky, samostatný reliéf odkrytého zdiva, lokální oprava omítky a zateklé pruhy pod římsou. |
| Členění | Nepravidelný parapet, kamenný opěrák, vysunutý arkýř, pergola, dvouúrovňová střešní nástavba a schody do dvora. |

[Samostatné GLB bez textur](models/) · [Blenderová scéna](darujhistan-aged-facades.blend) · [Katalog dílů](aged-facades-catalog.jpg) · [Rozměry, pivota a příklad rozmístění](aged-facades.json)

## Použití při stavbě

Modely domů mají pivot v půdorysném středu u země. Před výměnou hotového domu zkontroluj půdorysnou šířku, hloubku a výšku střech. Stěnové pole má rozměr 2,40 × 2,80 m a pivot dole uprostřed líce. Reliéfy patiny přilož k omítce a střídej je po jednotlivých domech. Arkýř, opěrák a střešní díly mění obrys domu i z větší vzdálenosti. Přesahy patří do fasád s volným prostorem nad chodníkem nebo dvorem.

V Blenderu použij scénu **Darujhistan | katalog opotřebených fasád** nebo importuj jednotlivé GLB do [editoru mapy](../../city-foundation/README.md#úpravy-mapy-po-jednotlivých-objektech). Patina a rozestavení jsou přidané stavební volby pro čtvrti a demonstrační ulici. Celoměstský základ zůstává pracovní sítí s vlastními půdorysy. Souřadnice GLB odpovídají převodu (x, y, z) → (x, z, −y). Pochozí výšky střech jsou návrhové. Kolize postavy a průchodnost v cílovém enginu vyžadují pozdější test.

Výtvarným podkladem je popis kamene, omítky a zdobených fasád v *Toll the Hounds*, projektové PDF str. 108 a 205. Konkrétní varianty, opotřebení a rozměry jsou vlastní návrh GAME-020.

Výstupy obnoví `blender -b --python build_aged_facades.py -- --render`. `python3 validate_aged_facades.py` zkontroluje texturovou nezávislost exportů a skládání ukázky.
