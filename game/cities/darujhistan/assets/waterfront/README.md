# Nábřeží a pobřeží

**HRA / ADAPTACE · NÁVRH · 6. 12. 2026**

23 modulů pro jezerní nábřeží Darujhistanu a obecné pobřežní prostředí.
Ukázka je vlastní návrh sestavy; neurčuje polohu přístavu, podobu konkrétní
knižní lokality ani mořské pobřeží u Darujhistanu.

![Ukázková sestava](waterfront-overview.jpg)

| Rodina | Modely |
| --- | --- |
| Kamenné nábřeží | Rovný díl, nároží, ukončení, díl se zábradlím, schody k vodě, skluz |
| Dřevěná mola | Rovný díl, rohová plošina, šikmý přístup, poškozený díl s mezerou |
| Břeh | Skalnatý, štěrkový, písčitý přechod do vody |
| Přístavní detaily | Svazek pilot, vyvazovací pachole, kruh do zdi, stočené lano |
| Pobřežní detaily | Naplavené dřevo, balvan, skupina kamenů, jezerní rákos, suché trsy |
| Plavidlo | Otevřený člun s lavičkami a vesly |

[Samostatné modely — ZIP](individual-models.zip) · [Blender](waterfront.blend)
· [Knihovna GLB LOD0](waterfront_lod0.glb) · [Knihovna GLB LOD1](waterfront_lod1.glb)

ZIP obsahuje **46 samostatných GLB** s lokálním počátkem. Knihovní GLB obsahují
stejné díly jako pojmenované objekty v katalogové mřížce; při instancování z nich
odstraňte katalogový posun. Přesná jména, počty trojúhelníků, rozměry a přípojky
jsou ve [waterfront.json](waterfront.json).

## Skládání

- Autorský prostor: +Z nahoru, voda před nábřežím v záporném Y.
- GLB používá +Y nahoru: `(x,y,z) → (x,z,-y)`.
- Nábřeží: pochozí hrana Z=0, referenční hladina Z=−1,05.
- Rovný kamenný díl má šířku 2,4. Navazuje posunutím o 2,4 v X.
- Rovné molo má délku 3,6 ve směru −Y, šířku 2,4 a palubu Z=−0,115.
- Roh mola má kromě vstupu a konce pravou přípojku `(1,2; −1,2; −0,115)`.
  Na ni lze navázat rovný díl otočený o 90° kolem Z.
- Schody a skluz mají horní přípojku Z=0 a sestupují pod referenční hladinu.
- Břehové díly mají shodné krajní profily a šířku 2,4. Kameny lze překrýt
  dalšími samostatnými balvany; geometrii přizpůsobte terénu konkrétní mapy.
- Člun má referenční lokální hladinu −0,38. Pro hladinu −1,05 leží jeho počátek
  v Z=−0,67. Změna ponoru může vyžadovat maskování vodní plochy uvnitř trupu.

Jednotky jsou návrhové, ne metrická rekonstrukce mapy. Přípojky jsou v autorském
prostoru. Každý model má jeden materiál s barvami vrcholů, bez textur. Oproti
LOD0 některé LOD1 ztrácejí zkosení hran a detail kovových obručí. Skluz už má
jen 36 trojúhelníků, proto jsou obě jeho úrovně geometricky stejné.

![Detail mola a člunu](waterfront-detail.jpg)

## Co obsahuje ukázka

Blenderová scéna sestavuje nábřeží, spojení mola do L, poškozené molo, schody,
skluz, oba přírodní břehy a vegetaci z [nových variant](../vegetation/variants/README.md).
Voda a zadní dlažba jsou pouze pomocná geometrie ukázky. Samostatné modely vody,
simulace vln, příliv, plavání člunu, navigační síť a automatické kolize nejsou
součástí tohoto assetového balíčku. Otvor poškozeného mola je skutečná mezera;
nezakrývejte jej jednotným boxovým koliderem přes celou palubu.

![Přehled dílů](waterfront-catalog.jpg)

## Obnovení a kontrola

Nejdříve v `../vegetation/variants` vytvořte vegetaci, pokud ji chcete v ukázce.
Samotné nábřežní modely lze vytvořit i bez jejího Blenderového souboru.

```sh
blender -b -t 6 --python build_waterfront.py -- --render
python ../vegetation/variants/validate_libraries.py waterfront.json
python ../vegetation/variants/split_libraries.py waterfront.json
```

Společná geometrická knihovna je `../vegetation/variants/meshkit.py`. Validace
kontroluje exportované modely včetně názvů, bufferů, barev, normál, degenerovaných
trojúhelníků, rozměrů, LOD a přípojek. [Výsledek](validation-report.json).
Testováno v Blenderu 4.0.2; herní integrace a herní kolize čekají na zvolený engine.
