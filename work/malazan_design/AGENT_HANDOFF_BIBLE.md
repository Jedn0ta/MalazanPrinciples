# Historické předání knižní bible Malazanu

## Současný pracovní vstup

Pro nové úkoly použijte [katalog](../../catalog/INDEX.md), [produkční karty](production/briefs.json) a [návod k ověření a promítání oprav](production/README.md). Následující historická uzavírka nenahrazuje tento pracovní postup ani aktuální backlog.

> Oprava rozsahu, 5. prosince 2026: tento dokument zaznamenává uzavírku z 9. října 2026. **Není aktuálním stavem celé bible.** Novější index a úkoly vedou otevřené ULT-05: 360/414 profilů, dávka B73. Pro pokračování použijte [aktuální přehled](CURRENT_STATUS.md), [úkoly](TASKS.md) a [roadmapu](ULTIMATE_BIBLE_ROADMAP.md). Nulová fronta a výsledky validace níže patří pouze k historickému rozsahu; nejde o novou kontrolu.

## Stav

Knižní bible je k 9. říjnu 2026 uzavřena v definovaném, zdrojově ukotveném rozsahu deseti dodaných knih. Nejde o tvrzení, že lze doplnit fakta, která knihy neuvádějí: canonical unknowns zůstávají explicitně neznámé.

Otevřená knižní auditní fronta v tehdejším uzavíraném rozsahu: **0**. Pozdější Ultimate rozšíření tím není uzavřeno.

## Zdroje a neměnná pravidla

- `sources/` je pouze pro čtení.
- Knižní fakta a herní adaptace musí vždy zůstat oddělené.
- Kandidátní výskyt z indexu není důkaz.
- Každé pozitivní kanonické tvrzení potřebuje knihu a stránku/scénu, jistotu a spoiler gate.
- Neurčená přesná spoilerová brána je `later-audit-required` a vždy se chová fail-closed.
- Spoilerové výsledky se v běžné komunikaci nezobrazují.

## Dokončené oblasti

- magie a warreny;
- předměty, materiály a substance;
- ekologie a prostředí;
- instituce, ekonomika, právo a práce;
- národy, kultury a historická paměť;
- jazyky, písma, jména a řeč;
- geografie, sídla a trasy;
- organizace a vojenské jednotky;
- vypravěčský hlas a dialogové registry;
- postavová fronta 121/121;
- finální spoilerová integrace.

Postavy: deset dřívějších podrobných GotM auditů a 111 konzervativních zdrojových uzávěrek s 812 přímými stránkovými kotvami. Aliasové duplikáty, prototyp Test Ben a kolektivní entity jsou vyřešeny bez vytváření falešných postav.

Spoilery: 64 strukturovaných registrů, 2 440 knižních bran, všech 16 povinných UI povrchů a čtyři mission vrstvy. Všech 25 neurčených bran má bezpečný fallback a nesmí se zobrazit na základě odhadu.

## Autoritativní soubory

- `BIBLE_INDEX.md`
- `TASKS.md`
- `STAV_A_PLAN.md`
- `canon_quality_audit_log.md`
- `character_audit_master_queue.json`
- `character_audit_all_remaining_closure.md`
- `character_audit_all_remaining_closure.json`
- `spoiler_integration_canon_closure.md`
- `spoiler_integration_canon_closure.json`

## Validace

Závěrečná regrese: 67 validatorů, 0 selhání, 0 varování. Kontrola 62 hlavních Markdown souborů prošla přes 2 012 lokálních odkazů bez chybějícího cíle. Zdrojový cache obsahuje 10 knih a 12 673 stran.

## Tehdejší další krok (historické doporučení)

Následující odstavec zachovává tehdejší doporučení; novější Ultimate backlog znovu otevřel obsahový audit. V tehdy uzavřeném rozsahu další práce nebyla pokračováním knižního auditu. Je to samostatná herní produkce: výběr první kampaně, mise a levely, souboj, magie v pravidlech hry, atributy, damage, postup, AI, UI, art a lokalizace. Herní návrh musí bibli pouze konzumovat a nesmí zpětně měnit kanonická fakta nebo odemykat pozdější informace.

Historické helper handoffy zůstávají uložené jako nekanonické kandidáty pro případné budoucí opravy. Nejsou aktivním backlogem a jejich existence bibli znovu neotevírá.
