# Darujhistan · chyty ve fasádách, balkony a okna

**HRA / ADAPTACE · NÁVRH · revize 1**

![Fasáda s vodítky úchopů od spodní římsy přes nároží až po výlez](wall-route.jpg)

Tyrkysová linie v ukázce představuje dráhu rukou při ručkování. Přerušovaný úsek ukazuje přehmat mezi sousedními moduly. Vodítka jsou v samostatné kolekci scény a lze je vypnout.

| Rodina | Samostatné moduly |
| --- | --- |
| Chyty | Dlouhá římsa 2,40 m, krátká římsa 0,98 m, vystouplý kámen, hluboký parapet, obloukový výklenek, vnější nároží a záchyt pro výlez na střechu. |
| Balkony | Kovaný 1,82 m, kamenný 2,32 m, dlouhý kovaný 3,42 m a široká lodžie 4,58 m s dekorativní clonou. |
| Vstup na balkon | Průchozí stěnové pole 2,40 × 2,80 m s volným otvorem 1,20 × 2,24 m. Modré dveřní křídlo je samostatný objekt s pivotem v pantu. |
| Okna | Otevřené okenice, jednoduchá kovaná mříž, obloukové ostění a dřevěná mřížka. Všechny čtyři vložky pasují do otvoru 0,96 × 1,52 m z dřívější [stavebnice fasád](../builder-kit/README.md). |
| Městské detaily | Nástěnné plynové svítidlo s měděným přívodem a střešní šňůra s prádlem. |

[Rozložený katalog dílů](facade-modules.jpg) · [Blenderová scéna](darujhistan-wall-grips.blend) · [Samostatné GLB bez textur](models/) · [Metadata úchopů, průchodů a kolizí](grips.json)

## Použití při stavbě

- Krátké a dlouhé římsy umísti přímo na fasádu. Výklenek a balkonový vstup vyměň za celé obyčejné stěnové pole. Výklenek má prostor uvnitř tloušťky zdi.
- Balkon připoj k soketu uprostřed prahu. Vnitřní podlahu srovnej s prahem a podlahou balkonu. Průchod při otevřených dveřích se navazuje z místnosti přímo na pochozí plochu balkonu. Dveřní křídlo se přidává zvlášť. Jeho kolizi v enginu řiď stavem dveří.
- Katalog otevři ve scéně **Darujhistan | katalog chytů**. Do městského modelu můžeš importovat jednotlivé GLB a přidat je do katalogu přes [editor mapy](../../city-foundation/README.md#úpravy-mapy-po-jednotlivých-objektech).
- Lokální souřadnice mají +Z nahoru a −Y směrem ven. V GLB odpovídají převodu (x, y, z) → (x, z, −y). AABB kolize převeď společně s transformací instance.

Při ručkování používá postava body hands a vektor ven ze zdi pro každý úsek. Koncový bod exitStand navádí výlez na pochozí střechu. Ukázka má 12 chytů. Návrhový limit mezi sousedními úchopy je 0,85 m vodorovně a 0,58 m vzhůru. Rozměry jsou prototypové a finální dosah určí animace. Export obsahuje geometrii a data. Ovládání a test kolize postavy ve hře zatím čekají na implementaci.

## Knižní podklady

V *Gardens of the Moon*, PDF str. 176–179, jsou střechy se šňůrami na prádlo, osvětlení plynem vedeným měděnými trubkami a popis lezení u balkonu D’Arlů. V *Toll the Hounds*, PDF str. 108 a 205, se popisují zdobené fasády a Torvaldův výlez k okenici pomocí říms a ozdob. Konkrétní modely, rozměry a trasa jsou herní návrh podle rozhodnutí GAME-017.

Obnovu výstupů provede `blender -b --python build_grips.py -- --render`. `python3 validate_grips.py` kontroluje exporty, průchod balkonového pole, přípojky a maximální vzdálenosti mezi úchopy.
