# Darujhistan · stavebnice fasád a ulic

**HRA / ADAPTACE · NÁVRH · revize 1.0**

![Tržní ulice a vstup do úzké uličky mezi dvěma vysokými fasádami](facade-and-street.jpg)

Ukázka spojuje širší tržní ulici se zastíněnou uličkou mezi čtyř- a pětipodlažními domy. Ulička má průchozí kamenný oblouk a odbočuje přes čtyři stupně do vyvýšeného dvora. Šířka uličky mezi průčelími je 1,8 m v prototypovém měřítku. Těsnost se ještě zvýrazňuje v průchodu. [Pohled do uličky](alley-passage.jpg) · [Přechod z uličky do dvora](courtyard-steps.jpg)

## Knižní podklad

| Podklad | Co z něj přebírá návrh |
| --- | --- |
| *Gardens of the Moon*, PDF str. 176–179 a 191 | Hlavní a frekventované tržní trasy osvětluje modrý nebo modrozelený plyn, mnohé úzké uličky zůstávají ve stínu. Popis střech zahrnuje ploché střechy, obloukové štíty, věže, plošiny a šňůry na prádlo. Dům D’Arlů má balkony s vyřezávanými malovanými dřevěnými sloupy a obloukem. Pasáž o uspořádání města popisuje výškové terasy a dlážděné ulice. |
| *Toll the Hounds*, PDF str. 108, 205, 238 | Tesaný kámen, tvrdá omítka, trámy, římsy, obezděné zahrady a kašny. Torvald používá k lezení zdobenou fasádu s římsami, metopami a pletenými falešnými sloupy a končí u okenice. Jiná scéna ukazuje modré plynové lampy hlavních ulic a tmavší klikaté uličky. |

Strany odkazují na projektová PDF. Tvary konkrétních modulů, rozměry, materiálová skladba jednotlivých domů i ukázkové rozmístění jsou výtvarný návrh. Pozdější kniha pomáhá s charakterem města. Ukázka má vlastní herní parcelu a otevřené dějové zasazení. [Původní střešní blok](../rooftops/README.md) je sada hotových domů.

## Výtvarný směr

Tuniská medina je výtvarnou referencí pro měřítko uliček, uzavřené dvory, vápennou omítku, modře natřené dřevo a barevnou keramiku. Zdobené pásy, nýtované dveře, tmavé a světlé klenáky a dvorní kašna s květináči tvoří vlastní návrhy pro Darujhistan. Městská výška, plynová světla a hratelné střechy vycházejí z projektu a knižních mantinelů. [Medina of Tunis – UNESCO Urban Heritage Atlas](https://whc.unesco.org/en/urban-heritage-atlas/tunis/)

## Skládání v editoru

**[Modely GLB](models/) · [Blenderová scéna](darujhistan-builder-kit.blend) · [Katalog a rozmístění](builder-catalog.json)**

1. Polož fasádní panel po krocích 2,4 m vodorovně a 2,8 m mezi podlažími. Vyber plnou stěnu, panel s průchozím otvorem pro dveře nebo panel s okenním otvorem. Kámen a omítka mají shodnou přípojku.
2. Vlož okno nebo dveře do příslušného socketu. Na dveřní panel můžeš přidat balkon; na balkon lze přidat malovaný oblouk. Římsy a sloupy mají vlastní pivot a můžeš je umístit i ručně. Fasádní díly míří v Blenderu ven po ose `−Y`.
3. Doplň dlažbu, průchod, schody, plynové lampy, stánek, kašnu, bedny a sudy. Vyber obloukový štít nebo střešní šňůru s prádlem pro rozdílné střešní siluety. Průchod a schody mají vlastní herní data.

Příklad je v Blenderu sestavený ze samostatně vybratelných objektů. V **Asset Browseru** přepni knihovnu na **Current File** a přetahuj jednotlivé moduly do scény. Změnu tvaru sdíleného modulu lze provést jednou pro všechny jeho kopie, případně můžeš konkrétní kopii osamostatnit přes **Make Single User**. Originální objekty jsou v kolekci katalogu a v náhledu se nekreslí.

V `builder-catalog.json` má každý díl vlastní kartu, rozměry, pivot, materiálový podklad, přípojky, případné kolize a data pro pohyb. `examples.facade_and_street` obsahuje rozmístění ve scéně a linii průchodu mezi ulicí a dvorem. Převod souřadnic z Blenderu do GLB je `(x, y, z) → (x, z, −y)`. U otočených AABB znovu spočítej minimum a maximum po osách. Pro prázdný průchod použij samostatné pilíře a strop s volným středem. U schodů je `stairEnvelope` údaj pro stavbu rampy, nikoli jednolitý překážkový box. Připojování v cílovém map builderu využije katalog; žádný cílový engine v repozitáři zatím není.

Pro opakovaný export spusť ve složce stavebnice `blender -b --python build_modules.py -- --render`. Statická kontrola je `python3 validate_modules.py`.
