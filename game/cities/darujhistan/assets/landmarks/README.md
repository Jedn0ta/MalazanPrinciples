# Darujhistan · první dominanty a plán umístění

**HRA / ADAPTACE · NÁVRH · 6. prosince 2026**

![První tři modely](landmarks-overview.jpg)

První skutečné modely K’rulova chrámu se zvonicí, Phoenix Inn a Hinterovy věže. Každý má dvě úrovně detailu, vlastní geometrii bez textur a vazby na přečtené knižní pasáže. Rozměry, většina půdorysů a podrobnosti nedoložené textem jsou herní návrh. Jde o první verzi, nikoli dokončené hratelné interiéry.

## Soubory k použití

| Soubor | Obsah |
| --- | --- |
| [darujhistan-landmarks.blend](darujhistan-landmarks.blend) | Editovatelné modely LOD0/LOD1 a scény pro detailní náhledy. |
| [individual-models.zip](individual-models.zip) | Šest samostatných GLB, každý s lokálním počátkem u paty stavby. |
| [landmarks_lod0.glb](landmarks_lod0.glb) · [LOD1](landmarks_lod1.glb) | Katalogy se třemi pojmenovanými uzly. Katalogové posuny odstranit při instancování; ZIP je již nemá. |
| [Model města Blender](darujhistan-with-landmarks.blend) · [GLB](darujhistan-with-landmarks.glb) | Tři stavby vložené do existujícího základu, staré zástupné objekty nahrazené. |
| [Plán umístění](placement-plan.svg) · [placements.json](placements.json) | 14 položek: deset významných staveb a čtyři navazující oblasti. |
| [Přečtené popisy a důsledky](environment-reviewed.json) | 37 poznámek z 30 stran; oddělené pozorování, navržená úprava a stav zapracování. |
| [Pracovní index pasáží](environment-candidates.json) | 2 562 kandidátních stran z prohledání 12 673 stran deseti dostupných knih hlavní série. Obsahuje odkazy a metadata, ne text knih. |
| [Validace geometrie](validation-report.json) · [Zpětný import](import-report.json) · [Integrace](integration-report.json) | Výsledky kontroly skutečných výstupů. |

## Co je v první sadě

| Model | Použité knižní vodítko | LOD0 / LOD1 trojúhelníků |
| --- | --- | --- |
| K’rulův chrám | Vnitřní dvůr, čtvercová zvonice, točité schodiště, čtyři růžové mramorové podpěry a špičatá bronzová střecha. | 27 688 / 3 192 |
| Phoenix Inn | Vstupní schody, vývěsní štít s ptákem, galerie, podkrovní hmota se šikmou střechou. | 14 872 / 2 704 |
| Hinterova věž | Dveřmi neuzavřený oblouk, zarostlá cesta s nadzvednutými kameny, křovinaté duby, nižší terasa s lavicemi a jezírkem. | 24 848 / 10 060 |

Kulatý půdorys Hinterovy věže, podoba jejích vyšších pater, počet chrámových křídel a dispozice hostince jsou **NÁVRH**. U Phoenixu je podkroví opravené podle GotM 532: střecha stoupá k západu a okna jsou na obou krátkých koncích. Rozměry jsou návrh; okna jsou zatím povrchové detaily bez průhledu. Interiéry mají základní hmoty a schody, ne hotové místnosti, kolize či navmesh. Vegetace používá hmoty korun, nikoli jednotlivé listy.

## Umístění a jeho přesnost

![Plán dominant](placement-plan.svg)

Pozice navazují na vlastní přepis mapy z *Toll the Hounds* a doplňkovou registraci mapy bez vazby. Původní mapové souřadnice jsou zachované vedle souřadnic modelu. Značka kopce neudává půdorys chrámu nebo radnice. Parcely a rozměry jsou navržené. Natočení Phoenixu respektuje popsaný směr sklonu podkroví; ostatní natočení jsou navržená. Měřítko nebylo převedeno na metry; +Y znamená pracovní sever, +Z výšku. V GLB se používá převod `(x, y, z) → (x, z, −y)`.

K’rulův model je proti značce kopce posunut o `(0.5, −2)` pracovních jednotek, Hinter o `(1, 2)`, aby jejich parcely nezasahovaly do přepsaných cest. Phoenix leží na původním pracovním bodu. Posuny nejsou opravou knižní mapy. Při integraci se odstranily odpovídající staré zástupné modely a kolidující generované domy, nikoli mapové linie. Terén je lokálně snížen pod základy.

Další rezervace patří Barukovi, Simtal, Orrům, D’Arleům, Despotovu barbakanu, Majesty Hall a Quipovu baru. D’Arle má pouze provizorní parcelu: text určuje vztah k Old K’rul’s Avenue, kterou ještě nemáme spolehlivě geometricky přepsanou. U několika budoucích rezervací zůstává střet s cestou, výslovně uvedený v JSON. Nejde o schválené stavební parcely.

White Gold’s Round je podle textu okolím Hinterovy věže, nikoli další budovou na jejím místě. Městská scéna obsahuje první tři zlatnické krámy s markýzami; úplný prstenec a kruhová ulice vyžadují další úpravu bloku. Přístavní sklady, lakefrontské tržiště a dílny jsou rezervované oblasti, ne hotové budovy.

## Jak použít knižní prostředí při dalším modelování

Na uživatelovo zadání se popisy prostředí stávají povinným podkladem pro další podobu města. Každá nová geometrická volba musí mít buď konkrétní `evidenceId`, nebo označení **NÁVRH**. Popis materiálu neurčuje automaticky rozměr, vztah dvou ulic neurčuje jejich absolutní polohu a mapová značka neurčuje půdorys domu.

Prohledaný rozsah zahrnuje deset dostupných anglických korpusů *Malazan Book of the Fallen*. Nezahrnuje všechny další romány světa Malaz. Index využívá místní a osobní jména, tematické výrazy a sousední strany. Očekává falešné nálezy; nepřímé popisy nebo chyby OCR může vynechat. **Prohledání není dokončená revize všech pasáží.** Pouze položky v `environment-reviewed.json` byly v této etapě přečtené a rozpracované.

Odkaz na stranu používá číslování projektového textového korpusu; totožnost s tištěnou stránkou vydání není automaticky zaručena. Otisky celých stránkových korpusů jsou v indexu. Knižní texty ani naskenované mapy se zde nezveřejňují.

Nejbližší úpravy města vyplývající z textu:

1. Čtyři výškové úrovně, obchodní rampy a dvě soustavy bran. Dosavadní hladký reliéf tyto vztahy ještě nepředstavuje.
2. Hustá zastíněná síť ulic, rozdílná šířka cest a nesouvislé noční osvětlení; život a průchody po střechách.
3. Kruhové zlatnické okolí Hintera a kruhové prostranství s dolmeny před K’rulovým chrámem.
4. Majesty Hall s parkem a starými akáciemi; Despotův barbakan s mohutným rovným překladem.
5. Quipův bar přisazený k hradbě, chatrče z vyplaveného dřeva, skladové dvory a jezerní nábřeží.
6. Pozdější místní bloky: Twisty Alley–Purse Street, vyvýšená cesta od Two-Ox Gate, chudinské předměstí a znečištěné mělčiny Brownrun Bay.

Časové stavy zůstávají oddělené. Raný opuštěný K’rulův chrám a pozdější K’rul’s Bar jsou dvě varianty. Mapa z osmého dílu sama nedokládá totožnost města v prvním dílu. Popis čtvercové věže porostlé ze tří stran v TtH 1249–1250 se týká sídla Vidikas, ne Hinterovy věže.

## Reprodukce

Ve složce spusť `blender -b --python build_landmarks.py -- --render`, potom `python plan_placements.py`. Generátor používá společné geometrické funkce z `../vegetation/variants/meshkit.py`.

`python validate_landmarks.py` kontroluje GLB, skutečné trojúhelníky, normály, barvy, rozměry a obě úrovně detailu. `python ../vegetation/variants/split_libraries.py landmarks.json` obnoví ZIP. `blender -b --python check_imports.py` ověří oba katalogy, všech šest samostatných GLB i kombinovaný městský GLB skutečným importem, včetně pozic, natočení a odstranění původních zástupných modelů. Spusť jej až po integraci města.

`blender -b --python integrate_city.py -- --render` lokálně regeneruje původní základ města a vytvoří samostatný městský model s dominantami. Regeneruje při tom soubory v `../../city-foundation/`; používej pracovní kopii, ne ručně upravovaný městský soubor.

Index se obnoví příkazem `python index_environment.py CESTA_K_SOUKROMEMU_KORPUSU`, poté `python review_environment.py`. Korpus se do repozitáře nevkládá.

## Obnovení přerušené práce

Dokončení z 6. prosince 2026 zachovává tři rozpracované modely. Opravuje sklon a koncová okna podkroví Phoenixu a nahrazuje vzorkování parcel souvislou geometrickou kontrolou odstupu od cest. Všechny tři postavené parcely touto kontrolou prošly. U budoucích rezervací jsou konflikty nadále výslovně uvedeny.

Zpětný import odhalil také ignorované natočení K’rulova chrámu a Hinterovy věže: importované objekty používaly kvaterniony, zatímco integrátor nastavoval Eulerovy úhly. Integrátor nyní režim výslovně přepíná a validace porovnává celé výsledné transformační matice s plánem.

`python verify_sources.py CESTA_K_SOUKROMEMU_KORPUSU` kontroluje otisky všech deseti korpusů, existenci odkazovaných stran a vazby modelů i parcel. Výsledek je v [source-verification-report.json](source-verification-report.json). Ověření odkazů samo nepotvrzuje výklad pasáže.

Pořadí obnovy: index a poznámky → modely → plán parcel → samostatné GLB → integrace města → validace a zpětný import. Pro mapové transformace a společné geometrické funkce používej soubory ze stejné větve repozitáře.
