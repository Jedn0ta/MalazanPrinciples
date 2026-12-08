# Vegetace: varianty pro celé město

**HRA / ADAPTACE · NÁVRH · 6. 12. 2026**

18 nových modelů doplňuje původní sadu. Se základem má stavebnice 10 samostatných
siluet stromů a 6 keřů, navíc dva modely rostlin v nádobách. Olistění zůstává
tvořené nepravidelnými skupinami; žádné jednotlivé listy, textury ani alpha masky.
Varianty mají jiné větvení a siluety, nejde pouze o změnu měřítka nebo barvy.

![Sedm nových stromů](trees-variants.jpg)

| Rodina | Nové modely |
| --- | --- |
| Stromy | Mladý, široká plochá koruna, ohnutý větrem, prořezaný, částečně suchý, suchý, dvojkmen |
| Keře | Zastřižený dlouhý, řídký nepravidelný, suchý |
| Popínavky | Vnější nároží, okolí okna s volným otvorem, nepravidelný ostrůvek |
| Přízemní porost | Zelené trsy, suché trsy, ostrůvky mechu |
| Nádoby | Stromek a keř v hliněné nádobě |

[Samostatné modely — ZIP](individual-models.zip) · [Blender](vegetation-variants.blend)
· [Knihovna GLB LOD0](vegetation_variants_lod0.glb) · [Knihovna GLB LOD1](vegetation_variants_lod1.glb)

ZIP obsahuje **36 nezávislých GLB**, po dvou úrovních detailu pro každý model.
Soubory bez suffixu jsou LOD0; `_lod1` je jednodušší varianta. Pivota jsou lokální,
stromy a nádoby u země. Knihovní GLB obsahují stejné modely jako pojmenované objekty
rozložené v katalogové mřížce. Při instancování z knihovny zrušte katalogový posun;
samostatné soubory v ZIPu ho už nemají.

Jeden objekt používá jeden materiál s vertex colours (`COLOR_0`). V enginu materiál
musí tyto barvy číst. Rozměry jsou návrhové jednotky, nikoli kalibrace knižní mapy.
Blender má +Z nahoru; GLB +Y nahoru, převod `(x,y,z) → (x,z,-y)`.

![Keře, porosty a nádoby](shrubs-variants.jpg)
![Popínavky pro nároží a okno](climbers-variants.jpg)

## Rozmisťování

Všechny tvary jsou produkční návrhy, nikoli doložené botanické druhy. Používejte
menší lokální skupiny příbuzných variant, rozdílné natočení a střídmé změny měřítka.
Suché stromy a holé větve jsou samostatné modely. Okno popínavky má volnou oblast
X −0,6 až +0,6 a Z 0,8 až 2,0; model je před lícem stěny v záporném Y.
Nárožní porost obtáčí roh v počátku souřadnic. Není to univerzální automatický obal
libovolné stěny; rozměry je nutné přizpůsobit konkrétní fasádě.

Automatické kolize, LOD přepínání, vítr a herní interakce se nastavují v enginu.
Metadata uvádějí doporučený rozsah kolizí. Katalogové rozmístění není plán města.
Ukázka použití je v [nábřežní sadě](../../waterfront/README.md).

## Obnovení

```sh
blender -b -t 6 --python build_variants.py -- --render
python validate_libraries.py
python split_libraries.py
```

`meshkit.py` je společný zdroj geometrie pro tuto sadu a nábřeží. Validace čte
skutečné GLB: názvy objektů, buffery, indexy, normály, degenerované trojúhelníky,
barvy, lokální rozměry, katalogové posuny a počty polygonů. Extraktor navíc ověřuje
shodu všech bufferů samostatných modelů se zdrojovou knihovnou. Výsledek validace
je v [validation-report.json](validation-report.json). Ověřeno v Blenderu 4.0.2;
konkrétní herní engine zatím není zvolen.
