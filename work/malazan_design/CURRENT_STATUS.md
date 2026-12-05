# Aktuální přehled bible

## Integrované zlepšení použitelnosti — 5. prosince 2026

Generátor z GitHub verze informačního katalogu načetl **1 275 postav a 23 položek inventáře míst**. U **641 postav** převzal dostupný souvislý oddíl; tento počet neznačí 641 nových nebo úplných auditů. Zbylé karty zpřístupňují dosavadní metadata a odkazy, bez dopisování neověřených detailů. [Manifest](production/catalog-manifest.json) obsahuje otisky podkladů.

Doplněny jsou tři konkrétní [produkční karty](production/briefs.json), úzce vymezená [kontrola scén Darujhistanu](production/DARUJHISTAN_SCENE_REVIEW.md) a automatická kontrola dopadu změn. Dvě karty jsou připravené v deklarovaném rozsahu; přesná mapová rekonstrukce má blokující požadavek na ověření mapy. Nevznikl nový obrázek ani 3D model. ULT-05 ani další knižní backlog tím není uzavřen.

Kontrola dokumentace: **5. prosince 2026**. Výchozí revize: `4a7182a6591bbc16f3141f8f6edf3d3a0b718c84`. Níže je porovnání stávajících záznamů, nikoli nový audit deseti knih ani nově spuštěná regrese.

| Oblast | Poslední shodně hlášený stav | Doklad a omezení |
| --- | --- | --- |
| Jmenné identity | 1 275 identit; 87 aliasových záznamů | [Úkoly](TASKS.md), [stav](STAV_A_PLAN.md), [index](BIBLE_INDEX.md). Počty převzaty, nikoli nově přepočteny z korpusu. |
| ULT-01 až ULT-04 | Dokumentováno jako uzavřené, s následnými opravami | Stejné tři přehledy; uzavírka se vztahuje k uvedenému rozsahu. |
| ULT-05 | 360/414 kompaktních profilů; zbývá 54 | [Úkoly](TASKS.md); otevřená dávka [B73](character_tier3_profile_batch_73.md). Rozdíl 54 není celkový počet všech úkolů bible. |
| ULT-06 až ULT-13 | Navazující rozšíření; stav každé větve je nutné ověřit | [Roadmapa](ULTIMATE_BIBLE_ROADMAP.md). Tato kontrola jejich dokončení nepotvrzuje. |
| Historická technická uzavírka | Existuje pro dřívější vymezený rozsah | [Předání](AGENT_HANDOFF_BIBLE.md). Historické výsledky validátorů nejsou výsledkem dnešního běhu. |
| Použití pro tvorbu | Doplněna karta a profily médií | [Podklad](PRODUCTION_BRIEF.md), [profily](VISUAL_PROFILES.md). Konkrétní assety stále potřebují vlastní kontrolu. |

## Jak vykazovat stav

Oddělujte čtyři otázky: existuje záznam; byl ověřen v kontextu; má použitelný souvislý popis; je připraven pro konkrétní výstup a scénu? Pro každou uvádějte rozsah, datum a doklad. Stav jedné se nepřenáší na ostatní.

Historické tabulky, počty a uzavírky zůstávají auditní stopou. Údaj „100 % vymezeného rozsahu“ se nesmí převyprávět jako „úplná bible bez otevřených úkolů“. Při další změně aktualizujte tento přehled a příslušný úkol společně; tento soubor se neaktualizuje automaticky.

## Opravy tohoto průchodu

- Zviditelněn historický rozsah předání s nulovou frontou, které odporovalo novějšímu ULT-05.
- Doplněn vstupní README a Principles z místních projektových podkladů, včetně dohledatelnosti a šíření oprav.
- Oddělen starší pixelartový profil od pohlednic, detailního 3D a RPG inspirovaného BG2.
- Rozlišeno neověřené, nedostupné, nenalezené ve vzorku a skutečně auditované neznámé.

Kanonická tvrzení ani jejich knižní opory se v tomto průchodu nemění. Kontrola odkazů se týká nově přidané navigace; původní lokální korpus a nástroje nejsou součástí tohoto veřejného stromu.
