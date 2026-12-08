# Darujhistan · lávky a prkna nad uličkami

**HRA / ADAPTACE · NÁVRH · revize 1**

![Dřevěné přechody v různých výškách nad uličkou Darujhistanu](alley-crossings.jpg)

Třináct samostatných modulů bez textur. Náhled ukazuje uličku s prkny mezi dvěma nástěnnými ochozy, šikmou lávku mezi patry, širší lávku mezi střechami a ručkovací trám nad dvěma nástupy.

| Skupina | Díly |
| --- | --- |
| Položená prkna | Samostatné přes 2,20 m, svázaná dvojice přes 3,20 m a širší sestava tří nestejně položených prken přes 3,85 m. |
| Lávky | Servisní lávka s jednostranným madlem, oboustranně zábradlená lávka přes 4,60 m a šikmá lávka s výškovým rozdílem 0,46 m. |
| Uchycení | Dřevěná konzola, kamenný krakorec, železné sedlo a vysunutý pochozí ochoz. |
| Další díly | Ručkovací trám s příčkami, pruhované zastínění uličky a otevřený střešní poklop. |

[Samostatné GLB](models/) · [Blenderová scéna](darujhistan-roof-crossings.blend) · [Katalog dílů](crossing-modules.jpg) · [Uchycení, kolize a trasy](crossings.json)

## Použití při stavbě

- Prkno nebo lávku umísti podél lokální osy +X. Pivot leží u první styčné plochy. Dva montážní body určují světlou šířku uličky a výškový rozdíl. Například dvojice prken přes 3,20 m má na obou koncích dalších 0,22 m dosednutí. Stejné body fungují s římsami, ochozy nebo samostatnými konzolami.
- U šikmé lávky použij skloněnou pochozí plochu z katalogu. Zábradlí, madla a nástěnné podpěry mají vlastní údaje. Ručkovací trám používá výšku rukou a dva podlahové body pro nástup a výstup.
- Poklop osaď do skutečného otvoru střešní desky. V ukázce je otvor součástí střechy. Moduly importuj samostatně a v [editoru mapy](../../city-foundation/README.md#úpravy-mapy-po-jednotlivých-objektech) je můžeš dál přesouvat, otáčet a vyměňovat.
- V Blenderu míří +Z nahoru. Souřadnice GLB odpovídají převodu (x, y, z) → (x, z, −y). Rozpětí jsou prototypová. Animace balancování a ručkování a kolize postavy se budou nastavovat v cílovém enginu.

Knižní inspirací jsou střechy jako pohybové trasy, provazy, stísněné uličky a plynové světlo ve *Gardens of the Moon*, projektové PDF str. 176–179. Konkrétní lávky, jejich polohy a způsoby uchycení jsou herní návrh GAME-018.

Výstupy obnoví `blender -b --python build_crossings.py -- --render`. `python3 validate_crossings.py` ověří GLB, montážní body a návaznost čtyř ukázkových tras.
