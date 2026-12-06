# Vegetace pro Darujhistan

Nově: [18 dalších variant vegetace](variants/README.md) a [23 modelů nábřeží a pobřeží](../waterfront/README.md).
Varianty doplňují základ na 10 siluet stromů a 6 keřů; obě nové sady mají samostatné GLB v ZIPu a dvě úrovně detailu.

Herní návrh. Modely nereprezentují ověřené botanické druhy ani konkrétní knižní dvůr.
Podle upřesnění zadání neobsahují jednotlivé listy. Koruny, keře a popínavky tvoří
nepravidelné objemy olistění s členitou siluetou, větvemi a barvami vrcholů.
Nejsou potřeba textury, průhlednost ani externí obrázky. Jeden model používá jeden
materiál a jeden mesh primitive; do počtu trojúhelníků je zahrnuta celá geometrie.

![Ukázkový dvůr](vegetation-courtyard.jpg)

## Modely

| Soubor v `models/` | Použití | Trojúhelníky LOD0 / LOD1 |
| --- | --- | ---: |
| `tree_broad_old.glb` | Rozložitý strom, kořenové náběhy a ulomená větev | 4376 / 2556 |
| `tree_crooked_silver.glb` | Křivý kmen a nízká světlá koruna | 3452 / 2028 |
| `tree_column_dark.glb` | Úzká tmavá silueta do dvora | 2780 / 1528 |
| `bush_dense.glb` | Hustý nízký keř | 1936 / 1012 |
| `bush_tall.glb` | Vyšší keř s rozdílně vysokými větvemi | 1936 / 1012 |
| `bush_spreading.glb` | Široký světlý keř | 2464 / 1288 |
| `wall_ivy_dense_240.glb` | Celá zeď s hustým porostem | 7992 / 5532 |
| `wall_ivy_patchy_240.glb` | Celá zeď s odkrytým zdivem | 5040 / 3828 |
| `ivy_overlay_240.glb` | Samostatný porost bez zdi | 5256 / 3084 |
| `ivy_hanging_240.glb` | Samostatný převis přes horní hranu | 2952 / 1704 |

Každý model má druhý soubor se suffixem `_lod1.glb`. Importujte jednu úroveň,
nikoli obě na stejné místo. Vzdálenost přepnutí zvolte podle kamery a rozlišení
v enginu. Žádné automatické přepínání LOD ani vítr zatím nejsou připojené.

## Skládání

- Blender: +Z nahoru, líc zdi -Y. GLB: +Y nahoru; převod souřadnic `(x,z,-y)`.
- Jednotky jsou návrhové a navazují na stavebnici. Nejde o kalibraci knižní mapy.
- Zdivo má šířku 2,4 jednotky; přípojky jsou v `vegetation.json`. Porost může
  přečnívat přes přípojky pro přirozenější návaznost sousedních modulů.
- Pivot stromů a keřů je u země. Kořeny místy zasahují nepatrně pod nulu.
- U samostatného porostu je rovina fasády Y=0, horní hrana přibližně Z=2,8.
  Posuňte jej podle líce stávající fasády. Geometrie porostu přesahuje na záporné Y.
- Kolize v manifestu jsou pouze návrh jednoduchých kolizních těles pro importér.
  Listnaté objemy, keře a samostatné popínavky nemají pevnou kolizi ani úchopy.
- Materiál enginu musí číst `COLOR_0`/vertex colors. Není nutná alpha maska.

`darujhistan-vegetation.blend` obsahuje ukázkový dvůr, katalog LOD0 a katalog LOD1.
Modely jsou označené pro Blender Asset Browser. Ukázka používá stejné meshe jako
exportované moduly. Nová sada doplňuje původní drobnou vegetaci; automaticky nemění
rozmístění města ani existující scény.

![Porostlá zeď](ivy-wall-detail.jpg)
![Přehled modelů](vegetation-catalog.jpg)

## Reprodukce a kontrola

```sh
blender -b -t 6 --python build_vegetation.py -- --render
python validate_vegetation.py
```

Generátor funguje samostatně v Blenderu 4.0+ a používá pevné seedy.
Validátor čte všech 20 GLB: kontroluje buffery, indexy, konečné souřadnice,
nedegenerované trojúhelníky, počty proti manifestu, lokální pivoty, osy,
jediný mesh/materiál, barvy vrcholů, absenci textur a úsporu LOD1.
Výsledek je v `validation-report.json`. Kontrola proběhla v Blenderu 4.0.2;
integrace do konkrétního herního enginu není součástí tohoto balíčku.
