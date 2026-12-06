# Podklady k další obsahové prověrce

**Jde o kandidáty k četbě, nikoli o seznam prokázaných chyb.** Tento přehled a jeho počty vytváří stejný nástroj jako [strojovou frontu](profile-review-candidates.json).

Nástroj prošel 409 profilových oddílů v 82 dávkách. U 287 našel neznámé údaje bez výslovného rozsahu prověrky nebo závěr o osudu omezený na první výňatek. 282 takových oddílů pochází z dávek označených jako uzavřené. Počty se týkají podkladů, nikoli nezávisle znovu ověřených identit.

## Použití

V interním katalogu lze vybrat **Podklady k prověrce**. Karta uvádí konkrétní důvod i původní dokument a rozlišuje současný souvislý profil od jiného podkladu téže postavy. Upozornění není kanonickým tvrzením ani potvrzenou chybou. Chybějící upozornění není důkazem úplnosti nebo správnosti profilu.

1. Pokračovat otevřenými dávkami podle [aktuálního stavu](../CURRENT_STATUS.md); potom revidovat starší kandidáty podle rizika záměny identity, smrti/přežití, nositele vlastnosti a časového stavu.
2. Dočíst celé scény a relevantní pozdější výskyty. Rozlišit děj, promluvu, domněnku a redakční závěr. Nenalezeno v jednom výňatku neznamená neznámé ve všech knihách.
3. Upravit autoritativní profil, návazné registry, rozsah důkazů a prioritu katalogu. Zaznamenat neřešené rozpory.
4. Spustit `node tools/audit-profile-review-candidates.mjs`, potom `node tools/build-bible.mjs` a validace. Generátor odmítne screening, jehož zdrojové otisky už neodpovídají profilům.

Předchozí přímé revize: [B74/B75](b74-b75-evidence-review.json), [B76](b76-evidence-review.json), [B77](b77-evidence-review.json), [B78](b78-evidence-review.json). Samotný screening tyto audity nenahrazuje a žádný životopis automaticky nepřepisuje.
