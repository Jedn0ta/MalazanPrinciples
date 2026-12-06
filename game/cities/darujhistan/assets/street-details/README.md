# Darujhistan · ztrouchnivělé dřevo, městské detaily a plynové vedení

**HRA / ADAPTACE · NÁVRH · revize 1**

![Dvůr s dřevěnými dveřmi, truhlami, zelení a plynovým vedením přes roh](courtyard-and-pipes.jpg)

| Rodina | Samostatné moduly |
| --- | --- |
| Staré dřevo | Zvětralé prkno, přelomený přechod s volnou mezerou, rozštípnutý trám, nalomená konzola, odřezky. |
| Dveře | Zvětralé, modré a úzké servisní křídlo. Každé má vlastní pivot v pantu. |
| Bedny a truhly | Otevřená a zavřená bedna, kupecká a široká kovaná truhla. Každá truhla má samostatné víko s pantem. |
| Zeleň | Byliny v květináči, dvorní strom v nádobě, popínavka, suché trsy u zdi a rákos pro břeh Lake Azur. |
| Plynové chyty | Dlouhá a krátká trubka, výškové koleno, vnější nároží a odbočka k lucerně. Objímky a měděná patina jsou součástí nízkopolygonové geometrie a barev. |
| Uzávěry | Malý uzávěr do potrubí a větší hlavní uzávěr na kamenné patce. Obě skříně a obě otočná kola jsou samostatné modely. |

[Samostatné GLB bez textur](models/) · [Blenderová scéna](darujhistan-street-details.blend) · [Katalog dílů](street-details-catalog.jpg) · [Data pro montáž, animaci a úchopy](details.json)

## Skládání a interakce

Dveřní křídlo otáčej kolem lokální osy +Z v pantu. Dvě širší varianty pasují do dveřního pole 1,20 × 2,24 m z [fasádní stavebnice](../wall-grips/README.md). U truhly nasaď její víko na zadní závěs podle soketu lid. Doléhání a stav otevřeno/zavřeno může řídit engine.

Plynové segmenty spojuj podle pipeSockets pro stejnou geometrii trubky. Pro pohyb po vybraných dílech použij gripEdges. Obsahují body rukou, normálu od zdi pro každý úsek a odlišení vodorovného ručkování od výškového přehmatu. Nástěnné a nárožní moduly tvoří v ukázce souvislou trasu z osmi dílů. Malý uzávěr používá stejné koncové přípojky jako odbočka k lucerně a jako prvek bez úchopu může trasu přerušit.

Každé kolo uzávěru se nasazuje na soket wheel a otáčí kolem vlastní osy +Y v autorském prostoru. Katalog rozlišuje domovní a hlavní uzávěr. Modely mají pivota a přípojky pro budoucí interakci. Otevření a zavření, změny osvětlení ani chování NPC zatím nejsou implementované.

Prop assets lze přes GLB vložit do městského [editoru mapy](../../city-foundation/README.md#úpravy-mapy-po-jednotlivých-objektech). Aktuální doplněk zachovává street_detail a wall_grips při kopírování a výměně. Lokální souřadnice mají +Z nahoru a −Y směrem ven. V GLB odpovídají převodu (x, y, z) → (x, z, −y). Obarvení je materiálové bez textur.

Knižní inspirací je měděné plynové vedení s armaturami ve *Gardens of the Moon*, PDF str. 176–178. Stejná kniha na PDF str. 191 zmiňuje akácie v parku u Majesty Hill. Typy zeleně, modely uzávěrů, trasy a rozměry jsou vlastní herní návrh GAME-019.

Výstupy obnoví `blender -b --python build_details.py -- --render`. `python3 validate_details.py` ověří GLB, pivota, víka, uzávěry i návaznost úchopů.
