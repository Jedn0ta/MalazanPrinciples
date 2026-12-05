# Darujhistan — počáteční design pro hru

**HRA / ADAPTACE · návrh 0.1 · bez hotového 3D modelu**

Cílem je město rozpoznatelné podle knižního plánu, které lze postupně rozpracovat do detailního prostředí. Nejprve zachováme vztahy mezi pobřežím, hradbami, hlavními cestami a orientačními body. Herní potřeby řešíme ve vlastní vrstvě a každou odchylku zapisujeme.

## Dvě měřítka práce

**Model města:** celková silueta, pobřeží a záliv, obvod hradeb, hlavní komunikační síť, čtvrti a výškové dominanty. Prostorová osnova má vycházet z [mapového registru](MAPS.md). Zakrytý střed bude mít viditelný stav „neověřeno“, dokud se nedohledá nebo výslovně nenavrhne.

**Hratelný výřez:** jedna souvislá oblast pro pohyb, rozhovor, obchod a manipulaci s inventářem. Návrh výřezu obsahuje přístupovou ulici, místo pro zastavení jednoho vozu, obchodní průčelí, boční průchod a dvůr. Tyto funkce jsou naše herní zadání; zatím nemají přidělenou knižní parcelu. Vůz ani rozšířená ulice neopravňují k posunu doložené dominanty.

## Vrstvy města

| Vrstva | Co připravit | Jak oddělit doložené a domyšlené |
| --- | --- | --- |
| Terén a voda | Obrys pobřeží, záliv, místa označených kopců. | Mapový symbol kopce neurčuje jeho výšku v metrech; výškový profil je samostatný návrh. |
| Hradby a vstupy | Čitelný obvod a průchody podle mapy. | Skryté segmenty nezavírat „od oka“ bez štítku návrhu. |
| Ulice a veřejný prostor | Hlavní cesty, křižovatky, napojení čtvrtí. | Bílá linka ve schematické mapě nemusí mít doslovnou šířku ulice. |
| Orientační body | Phoenix Inn, K'rul's Hill a další spolehlivě přečtené značky. | Značka dovoluje přibližné umístění; neprokazuje obrys ani výšku budovy. |
| Běžná zástavba | Rodiny obdélníkových domů, různá podlažnost, dvory a střechy. | Námi vytvořené parcely a domy mají vlastní herní ID a status NÁVRH. |
| Herní obsah | Provozovny, obyvatelé, interiéry a úkoly. | Nová jména ani události nezapisovat do kanonického katalogu. |

## Architektura a čitelnost

První sada běžných domů bude modulární: úzký dům, širší dům s provozovnou a větší dům kolem dvora. Jde o návrhy typů, nikoli o tvrzení, že je takto katalogizují knihy. Výšky, rozestupy a detaily stanovíme až v kartě každého typu. Význačné budovy nebudou pouze zvětšenými běžnými domy.

Pro okolí K'rulova chrámu nabízí text GotM užitečné místní vazby: stoupající Old K'rul's Avenue, kruhové prostranství a chrám naproti; hranatá zvonice, čtyři růžové mramorové sloupy a šikmá střecha se zeleně zbarvenými bronzovými taškami; v okolí ploché střechy domů. Jde o pasáž na PDF straně 179 dostupného GotM (začátek odstavce „The D'Arle estate“), nikoli o průzkum celého města. Sladění této scény s pozdější mapou zůstává otevřené. Citovaná stránka není číslo z každého tištěného vydání.

Při testu kamery sledujeme čitelnost vstupů, postavy před fasádou a pohybu ulicí. Střechy nebo přední stěny lze pro hru dočasně skrývat; taková funkce patří do herní vrstvy, nikoli do rekonstrukce stavebního stavu.

## Co ještě neuzavíráme

Konkrétní čtvrť prvního výřezu, časové zasazení, přesné výšky, kompletní uliční síť, interiéry a technický engine. Další práce je v [zadání modelu](MODEL_BRIEF.md) a [frontě](../../BACKLOG.md).
