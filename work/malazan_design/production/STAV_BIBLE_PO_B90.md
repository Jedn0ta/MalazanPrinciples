# Stav malazské bible po B90

Datum: 6. prosince 2026. Posouzená zveřejněná verze: [`35196b1`](https://github.com/Jedn0ta/MalazanPrinciples/commit/35196b1436eaaf8dfc5edc41d5f0974251153230).

**Bible má rozsáhlý existující obsah. Hlavní měřitelné mezery jsou chybějící samostatné souhrny drobných postav, neúplné propojení existujících podkladů s katalogem a dosud nesjednocená evidence světa, událostí a vztahů.** B90 je pořadí dávky, ne procento dokončení.

Tato inventura porovnává registry, skutečné oddíly dokumentů, generovaný katalog, zdrojové cesty a plán. Neprovádí nové obsahové ověření každého tvrzení proti všem deseti románům. Stará označení „closed“ se vztahují k vymezeným seznamům; samotná neprokazují úplnost celé série.

## Postavy

| Oblast | Zjištěný stav | Zbývající práce |
| --- | --- | --- |
| Registr identit | 1 269 přijatých postav, 93 aliasů, 1 600 řádků provenience | Zachovat rozlišení jmen, titulů a doložených nejasností. |
| Významné postavy | 248 zařazených do hlubší úrovně; 231 má vybraný text v katalogu | U 15 dalších existuje obsáhlejší oddíl pod odlišným nadpisem; Mammot a Circle Breaker mají dohledané omezené poznámky. |
| Vedlejší opakující se postavy | **409 z 409 má profil** | Není důvod znovu plošně rozjíždět B01–B82. Počet profilů není záruka bezchybnosti všech tvrzení. |
| Drobné a zmíněné postavy | **308 z 612 má vlastní přesně pojmenovaný souhrn** | **304 záznamů vyžaduje doplnění nebo vyřešení návaznosti.** U 303 nebyl nalezen vlastní oddíl; Sin'b'alle má sdílený alias k jinému přijatému záznamu, který nelze automaticky převzít. |
| Zobrazení souhrnů | 640 postav má text přímo v katalogu | Všech 612 karet nejnižší úrovně má prázdné pole souvislého textu, přestože 308 souhrnů existuje. To je mezera zpřístupnění, nikoli 612 chybějících popisů. |

[Úplný seznam 304 záznamů](coverage-character-gaps-20261206.json) obsahuje identity, známé knihy a zdrojové kotvy. Vyhledání oddílu podle aliasu je kandidát na přiřazení, nikoli povolení sloučit identity.

## Svět a prostředí

V šesti starších scénových katalozích je **611 záznamů**:

| Oblast | Scénové záznamy |
| --- | ---: |
| Ekologie a prostředí | 131 |
| Místa a trasy | 90 |
| Instituce, hospodářství a právo | 112 |
| Předměty, materiály a látky | 109 |
| Jazyky, písmo a řeč | 105 |
| Organizace a vojenské jednotky | 64 |

Každý z těchto 611 záznamů má ID, knižní hranici a odkaz na lokálně dostupnou stránku. To potvrzuje strukturu a dostupnost podkladů, nikoli novou pravdivostní prověrku všech záznamů. Scénový záznam může popisovat stejné místo či jev jako jiný záznam. **611 tedy není počet jedinečných věcí a není jmenovatelem úplnosti.**

Samostatné bible už rozpracovávají magii, bohy, kultury, válčení, medicínu, dějiny, vzhled i řeč. Kulturní registr má 20 reprezentativních profilů; ekologický 30. Nový katalog nyní nabízí 33 karet míst a 24 témat světa. Šest starších scénových katalogů není přímo načítáno jako srovnatelná sada karet. Obsah je třeba sjednotit a zpřístupnit, nikoli znovu napsat od nuly.

Konkrétní nevyváženost: starší geografický katalog má 90 záznamů, ale žádný z jeho přímých zdrojových odkazů nevede do DoD nebo TCG. To neznamená nulovou geografii těchto knih v bibli: doplňky B84–B90 i jiné oborové texty ji obsahují. Je to důvod sjednotit pokrytí po knihách.

## Události, vztahy a zdroje

- Centrální index má **648 tvrzení o 334 entity ID** a 2 459 odkazů na důkazy. Velká část dalšího obsahu zůstává v textových autoritách.
- Nový katalog má **16 propojených vazeb**. Starší dávky popisují 44 dalších vztahových záznamů a 52 normalizovaných kotev; tato čísla nelze automaticky sečíst jako jeden ověřený graf.
- Základní strojová časová osa obsahuje **11 událostí ze čtyř knih** (GotM, DHG, MoI, BH). Historické podklady pro další knihy existují mimo tento soubor; celistvá strojová časová osa dosud chybí.
- **268 schválených zdrojových kandidátů pro hru** je zvláštní výběr. Není to počet všech faktů bible ani hotový kontext pro libovolnou scénu.
- Pět výslovně evidovaných nejasností se týká Toes, vlčího boha, Ulfase, Ursta/Pinosel a Bern/Beru. Evidované nejasnosti nejsou důvodem domýšlet řešení.

## Kontroly

Na stejné verzi nyní znovu prošlo **47 testů** a kontrola **3 163 katalogových cest a odkazů**. Šest scénových katalogů má 0 chybějících lokálních cest. To nejsou kontroly všech markdownových odkazů celého repozitáře ani obsahové potvrzení všech vět. 287 automatických podnětů k četbě jsou stylistické signály, nikoli 287 prokázaných chyb; do počtu zbývajících revizí se automaticky nezapočítávají.

## Pracovní odhad dalších dávek

| Práce | Dávek | Základ odhadu |
| --- | ---: | --- |
| Naplánovaná B91 | 1 | Již vymezená další obsahová dávka. |
| Zpřístupnění existujících profilů a souhrnů | 2–3 | 17 nezobrazených významných postav + existující souhrny. |
| Doplnění drobných postav | 21–31 | 304 záznamů při 10–15 stručných popisech na dávku. |
| Propojení šesti oborových katalogů | 6 | Jedna integrační dávka na katalog; opětovné využití obsahu. |
| Inventura pokrytí deseti knih | 10 | Jedna inventura na knihu; nové nálezy dostanou vlastní rozsah. |
| Sjednocení dosavadní časové osy, vztahů a kotev | 4 | Čtyři integrační balíky pro existující podklady. |
| Závěrečné kontroly a pravdivé uzavření rozsahu | 2 | Technické kontroly a kontrola skutečného pokrytí. |

**Celkem 46–57 dávek pro tuto konkrétní, vymezenou práci.** Jde o plánovací odhad podle velikosti pracovních balíků, nikoli naměřenou rychlost. Nejde o garantovaný počet do absolutně úplné bible: neobsahuje sepsání dosud neobjevených oborových témat ani úplně novou rekonstrukci všech událostí a znalostí všech postav. Tyto přírůstky musí vyčíslit inventura P5. Po ní lze rozsah uzavřít nebo výslovně rozšířit, místo dosavadního přidávání dalších dávek bez měřítka.

Doporučené pořadí: B91; oprava zpřístupnění existujícího obsahu; souběžné střídání nových stručných popisů s oborovou inventurou a integrací. Stávající kvalitní profily se nepřepisují. Herní modely, animace, mechaniky a vymyšlené detaily nejsou zahrnuty do dokončení knižní bible.

[Strojová evidence, přesná přiřazení a otisky podkladů](coverage-assessment-20261206.json).
