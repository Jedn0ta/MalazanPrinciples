# Střešní blok Darujhistanu

**HRA / ADAPTACE · NÁVRH · revize 1.0**

![Pohled na sedm budov](rooftops-overview.jpg)

Sedm vlastních obdélníkových domů má čtyři až šest podlaží. Sada je určená pro arkádový pohyb mezi ulicí a střechami. Výtvarná reference je přibližná míra stylizace a detailu architektury v *Neverwinter Nights 2*. Modely, textury a materiály vznikly pro tento projekt.

[Detail žebříku, říms a lanového přejezdu](rooftops-detail.jpg) · [Karty assetů](ASSETS.md) · [Blenderová scéna](darujhistan-rooftops.blend)

## Import

- **[models/](models/)** obsahuje sedm domů a dva lanové moduly v GLB 2.0 s vloženými texturami. Importuj po jednom nebo použij celou rozmístěnou scénu v Blenderu. Pivot domu je uprostřed půdorysu v úrovni ulice. Pivot lana je uprostřed rozpětí ve výšce nižší střechy. Uliční dlažba a osvětlení jsou součástí blenderové scény.
- **[traversal.json](traversal.json)** obsahuje lokální kolizní boxy, pochozí plochy, dráhy lezení a rozmístění modelů v ukázkovém bloku. Souřadnice jsou v Blenderu `+Z` nahoru. Pro souřadnice GLB převeď každý bod `(x, y, z)` na `(x, z, -y)`. U AABB po transformaci znovu seřaď minimum a maximum po osách.
- Rozměry jsou prototypové metry v měřítku postavy. Poloha staveb v ukázce je lokální návrh bez přiřazených knižních parcel. Podlaží se promítají do fasád a výšky střech. Interiérové podlahy a místnosti se nemodelovaly.
- Pro opakovaný export spusť `blender -b --python build_kit.py` v Blenderu 4.3. Přidej `-- --render` pro oba náhledy. `python3 validate_kit.py` ověří formát, materiály, rozměry skoků a návaznost tras na střechy.

## Pohyb

| Data | Význam při integraci |
| --- | --- |
| `colliders` | Lokální AABB pro hmotu budov, střešní desky, parapety, římsy a balkony. Průjezd do dvora je otevřený. Nad ním je pro kolizi zjednodušený strop. |
| `walkable` | Lokální plocha se zadanou výškou podlahy. Postava respektuje překážky a kolize uvnitř plochy. |
| `ladder`, `wall_climb` | Body pro nástup, vrchol a výlez. `facing` míří od postavy k ploše. Výška bodu odkazuje na chodidla. |
| `ledge`, `walk`, `mantle` | Linie po římse a průchozí nebo přelezové spojení. `clearWidth` popisuje šířku trasy. Úzká římsa vyžaduje režim pohybu u stěny. |
| `hand_over_hand` | Body prověšeného lana sledují ruce. Pole `entry` odkazuje na chodidla při nástupu a výstupu na střeše. |
| `sampleBlock.connections` | Čtyři přeskoky a dvě lanové trasy v ukázkovém rozmístění. Body přeskoků jsou v souřadnicích celého bloku. |

Z ulice vede žebřík na úzký dům. Odtud se dá přes lano pokračovat na obchodní dům, přeskokem na západní křídlo dvora, přes terasu a vyšší východní křídlo k druhému lanu a dál na nárožní dům. Z nárožní terasy vede stěnový výlez na šesté patro. Dílna, hostinec a činžovní dům se napojují přes zadní uličku. Další stěnové výlezy vedou po fasádách na římsy nebo z dvorních křídel na vyšší střechu.

Sada poskytuje geometrii a data tras. Herní vstup, animace, chování při pádu, skoková trajektorie a kolize hráče patří do budoucí integrace v enginu. Modely mají přibližně 8 až 19 tisíc trojúhelníků na budovu. Stav byl ověřen v Blenderu a statickým testem exportů a tras.

## Podklad

*Gardens of the Moon*, PDF str. 179, uvádí ploché střechy u K’rulova chrámu a jejich využití jako tras. Tento místní knižní detail je podkladem pro výtvarný a herní směr. [Návrh města](../../DESIGN.md) a [zadání modelu](../../MODEL_BRIEF.md) dávají kontext pro rodiny domů. [Rozhodnutí GAME-010 a GAME-011](../../../../DECISIONS.md) popisují směr a rozsah sady.
