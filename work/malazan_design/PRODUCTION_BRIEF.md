# Podklad pro tvorbu z bible

Pracovní postup pro každý nový nebo revidovaný obraz, model, kartu či scénu. Knižní popisy se nemění podle vygenerovaného výsledku. Základ: [Principles](../../MALAZAN_PRINCIPLES.md), [pravidla zdrojů](canon_source_reference_policy.md), [vizuální profily](VISUAL_PROFILES.md).

## Jedna karta pro jeden výstup

Vyplněná karta je odvozený pohled na stávající autority, nikoli další nezávislá bible. Dlouhé profily a audity zůstávají zdroji. Nevyřešená podstatná identita, scéna nebo spoilerová hranice blokuje přijetí jako kanonicky věrného výstupu; nezásadní vizuální mezery lze vyplnit výslovně označeným produkčním návrhem.

| Pole | Co zaznamenat |
| --- | --- |
| ID, verze, účel | Stabilní ID karty, verze, cílový výstup a aktuální stav: návrh / připraveno / vytvořeno / zkontrolováno / vyžaduje revizi. |
| Entita a scéna | ID z registru, místo, období a konkrétní situace; cílová kniha herního příběhu a znalosti postav jsou oddělené. |
| Zdroje | Revize repozitáře, přesný dokument a oddíl, claimId pokud existuje; kniha, lokální strana a scéna. Kapitolu doplnit jen pokud byla ověřena. |
| Dostupnost | Zdroj přečten přímo / převzato z existujícího auditu / zdroj nyní nedostupný. Tyto stavy neměnit podle toho, zda funguje odkaz. |
| Doložené rysy | Každý rys má vlastní oporu, typ důkazu, perspektivu a časovou platnost. Oddělit stabilní vzhled od stavu jedné scény. |
| Neznámé | Detail dosud nekontrolován / nenalezen ve vymezených scénách / zdroje v rozporu / neznámé po popsaném úplném auditu. Zapsat rozsah kontroly. |
| Produkční volby | ID vizuálního profilu; uživatelem určené volby oddělit od nových návrhů. Žádná z nich se automaticky nestává kánonem. |
| Povinné prvky | Postavy, předměty, dominanty, vzájemné polohy a činnosti vyžadované zadáním. |
| Zakázané odchylky | Konkrétní rozpory se scénou, pozdějšími stavy, zdroji nebo schváleným směrem. |
| Výstup a kontrola | Odkaz na asset a verzi, posouzení jednotlivých povinných prvků, zjištěné vady a skutečně provedené opravy. |

## Knižní hranice při tvorbě hry

`targetBook` určuje nejpozdější povolený knižní zdroj, nikoli čtenářský postup. Pro příběh první knihy se nepoužívají žádná odhalení z dalších dílů, ani zpětně popsané dávné události. Pravidlo platí pro všechny podklady předané tvorbě, včetně názvů, identity, dialogů, questů, vzhledu a schopností.

[Výběr a export podkladů](production/SPOILER_POLICY.md) odděluje knižní soubor kandidátů od kontextu konkrétní scény. Export scény vyžaduje u každého vybraného tvrzení kontrolu jeho aktuálního textu, platnosti v dané scéně a dostupnosti dané perspektivě. Automatická kontrola ověří úplnost a shodu těchto záznamů; sémantické posouzení musí být skutečně provedeno. Do generování vstupují pouze schválené texty a jejich lokátory, bez celých profilů a redakčních poznámek.

## Před tvorbou

1. Načtěte relevantní autoritu a použijte pouze tvrzení platná pro zvolenou scénu. Knižní hranice sama nezaručuje správný stav uvnitř knihy.
2. Sestavte tabulku rysů: **rys — doklad — platnost — důkazní status**. Nespojujte více různě doložených rysů pod jeden obecný odkaz.
3. Vypište mezery a produkční volby. Nález jen v pozdější knize nepromítejte do dřívějšího zobrazení bez samostatného dokladu.
4. Zkontrolujte úplnost zadání. Do generování předejte relevantní kartu, nikoli celý spoilerový profil.

## Po tvorbě a při opravách

Porovnejte výsledek s každým povinným prvkem a doloženým rysem. Výsledek označte zkontrolováno jen po skutečném prohlédnutí; zaznamenejte i neověřitelné vlastnosti. Zamítnutou variantu neuvádějte jako schválenou referenci.

Když se změní zdrojové tvrzení, vyhledejte jeho ID či odkaz ve vyplněných kartách. Dotčené karty a jejich assety označte vyžaduje revizi, zaznamenejte důvod a novou verzi. Bez provedené kontroly netvrďte, že oprava již platí pro celou produkci.

## Praktické přejímací případy

| Zadání | Podmínka úspěchu | Co má kontrola zachytit |
| --- | --- | --- |
| Whiskeyjack při opravě ulic | Ověřená konkrétní scéna, její převlek, činnost a přítomné postavy; vzhled pouze z časově použitelných dokladů. | Pozdější výstroj či zranění přenesené zpět; úplný kostým odvozený jen z popisu vojenské hodnosti. |
| Darujhistanský městský blok | Každý převzatý mapový vztah má mapový doklad; rozměry, podlaží a vyplněné parcely mají uvedený původ. | Produkční obdélníkové budovy vydávané za přesnou rekonstrukci knižní mapy. |
| Darujhistanská pohlednice | Vybraný profil postcard-photoreal a seznam požadovaných postav a dominant; kontrola jejich přítomnosti i světla. | Vynechaná postava nebo dominanta; automatické použití pixelartového profilu. |

Tyto případy jsou přejímací kritéria, nikoli tvrzení, že příslušné obrazy či modely již prošly kontrolou.
