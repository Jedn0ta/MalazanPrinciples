# Darujhistan — vysoké domy mediny

**HRA / ADAPTACE · NÁVRH · revize 1.0**

![Šest nových domů a úzká ulice](medina-overview.jpg)

Šest dalších domů navazuje na [stavebnici fasád a ulic](../builder-kit/README.md). Vápenná omítka, kamenné přízemí, modré okenice, keramické pásy a dřevěné arkýře rozvíjejí uživatelem zvolenou inspiraci tuniskou medinou. Výšky, tvary a rozmístění jsou návrh pro hru, bez přiřazení ke konkrétním parcelám knižní mapy. Nejde o nové kanonické údaje ani o rekonstrukci konkrétní skutečné tuniské stavby.

[Pohled z ulice](medina-street.jpg) · [Detail teras](medina-terraces.jpg) · [Editovatelná scéna Blender](darujhistan-medina.blend) · [Modely GLB](models/) · [Katalog a recepty](medina-catalog.json)

## Nové domy

| Model | Podlaží | Půdorys | Výška hlavní střechy | Rozlišující prvky |
| --- | ---: | --- | ---: | --- |
| `medina_needle_house` | 7 | 4,8 × 4,8 | 19,6 | Úzká vysoká silueta, mřížované dřevěné arkýře. |
| `medina_merchant_house` | 5 | 9,6 × 7,2 | 14,0 | Balkony s malovaným rámem, zdobené římsy, teplejší omítka. |
| `medina_terrace_house` | 6 | 7,2 × 7,2 | 16,8 | Dvě ustupující horní podlaží, terasa ve výšce 11,2 a žebřík k horní střeše. |
| `medina_arcade_house` | 4 | 9,6 × 4,8 | 11,2 | Skutečně otevřené podloubí, průchod i z boků, výkladce v zadní stěně. |
| `medina_corner_house` | 6 | 7,2 × 7,2 | 16,8 | Nárožní armování, arkýře, balkony a střešní pergola. |
| `medina_storehouse` | 4 | 9,6 × 4,8 | 11,2 | Kamenná fasáda, méně otevřené přízemí a obytná patra. |

Rozměry jsou **prototypové metry pro měřítko postavy**, nikoli kalibrace knižní mapy. Ustupující patra mají menší půdorys. Výška střechy nezahrnuje parapet, pergolu ani nádoby.

## Samostatné díly

Pět nových GLB: `window_lattice_oriel`, `ladder_floor_280`, `roof_pergola_240`, `roof_water_jar` a `arcade_bay_240`. Mřížovina, vzpěry, příčky žebříku, ucha nádoby a obloukové ostění jsou geometrie. Díl podloubí má volný střed; nesmí dostat jeden neprůchozí box přes celý obrys.

Každý dům má **dva exporty**: hotový model s doplňky a soubor `_shell.glb` s pláštěm, střechou a parapety. Celkem je zde 17 GLB. Hotový dům zachovává doplňky jako jednotlivé pojmenované objekty pod společným kořenem; okna, balkony, římsy, arkýře, pergoly a nádoby lze vybírat a měnit. Samotný plášť ponechává okenní a dveřní otvory. Arkýř je volitelný kryt před základním oknem, nikoli nová místnost.

## Použití v map builderu

- Pivot domu leží ve středu půdorysu na zemi. Základní síť má 2,4 × 2,8; jednotlivé doplňky nejsou pevně svázané s jedním místem na fasádě.
- `medina-catalog.json` obsahuje recept každého domu, lokální polohy a otočení dílů, kolizní boxy pláště, pochozí střechy a trasy. Odkazy na starší díly se vyhodnocují v `../builder-kit/builder-catalog.json`; cesty k jejich modelům jsou relativní vůči tomuto staršímu katalogu. Nové díly jsou v `modules`.
- Pro sestavení použij **plášť a recept**, nebo přímo hotový GLB. Použití obojího zároveň by zdvojilo geometrii. Pro kolize slož boxy pláště a transformované boxy doplňků; nevytvářej jediný box přes celý dům.
- Souřadnice katalogu mají `+Z` nahoru a líc fasádního dílu míří ven po `-Y`. GLB používá převod `(x, y, z) → (x, z, -y)`. `quarterTurnsZ` se vyhodnocuje v autorských souřadnicích **před** tímto převodem. Při otočení boxu transformuj všech osm rohů a znovu spočítej minimum a maximum.
- Žebřík na ustupujícím domě používá jednu souvislou trasu `terrace_ladder` se skutečným výlezem otvorem v parapetu. Pro tuto sestavu ignoruj výstupy jednotlivých žebříkových dílů v polovině výšky. Samostatný žebřík vyžaduje doplnění nástupu a výstupu v mapě.
- Ukázková severojižní ulice má mezi hlavními fasádami 3,6 jednotky; katalog deklaruje užší průchozí koridor široký 2,0. Boční mezery rozdělují blok na šest domů. Jde o ukázkové rozmístění, nikoli geografický sever nebo doloženou ulici Darujhistanu.

V Blenderu jsou domy seskupené pomocí rodičovských objektů. Kopie modulů sdílejí mesh: pro úpravu jedné kopie použij **Make Single User**. Originály dílů jsou skryté v kolekci `Module library`. Katalogové originály lze použít v Asset Browseru.

## Ověření a opakovaný export

```text
blender -b --python ../builder-kit/build_modules.py
blender -b --python build_medina.py -- --render
blender -b --python validate_medina.py
```

Spouštěj ze složky `medina`. První příkaz obnoví závislou stavebnici; v existujícím checkoutu s její scénou a katalogem jej lze vynechat. Výstupy byly vytvořené v Blenderu 4.0.2. Skripty používají zabudované `bpy`, `mathutils` a NumPy dodávané s Blenderem.

[Výsledek kontrol](validation-report.json) zaznamenává zpětný import všech 17 GLB, počty objektů a trojúhelníků, UV, konečnost souřadnic, nedegenerovanou geometrii, odkazy receptů a statickou průchodnost ulice, podloubí a žebříku. Náhledy jsou rendery těchto modelů.

Interiérové místnosti, běžné vnitřní podlahy, LOD a herní ovladač zatím nejsou součástí sady. Průchod a lezení jsou ověřené geometricky; animace, dynamika hráče a finální kolize vyžadují test ve zvoleném enginu. Modely mají jednoduché vložené barevné textury; finální PBR materiály a rozpočty pro cílovou platformu zůstávají dalším krokem.
