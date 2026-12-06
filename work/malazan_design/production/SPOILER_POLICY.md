# Bible podle dočtené knihy

Úplná bible zachovává všechny podklady. Čtenářská projekce odemyká informace podle pořadí vydání deseti hlavních románů, nikoli podle chronologie událostí ve světě. Vybraná kniha musí být celá dočtená. Při čtení druhého dílu se proto používá hranice prvního. Kapitolové hranice tato verze neřeší.

Po stažení repozitáře otevřete [čtenářský prohlížeč](../../../catalog/index.html). Zpočátku se nenačítají žádná dějová data. Každá kniha má vlastní datový soubor; prohlížeč nečte úplnou redakční databázi. Počty, hledání, texty a odkazy vznikají pouze z dostupných tvrzení. Starý odkaz na kanonickou postavu ani alias se zde automaticky nepřesměruje a neodhalí identitu. Návrat k dřívější hranici okamžitě vymaže předchozí výsledky; opožděné načítání vyšší hranice je nemůže obnovit. Volba se neukládá mezi návštěvami.

[Úplný editor](../../../catalog/editor.html), Markdown indexy a zdrojové soubory obsahují spoilery celé série. Nejsou čtenářským výstupem. Veřejný repozitář zůstává veřejným zdrojem úplné bible; čtenářský filtr není kontrola přístupu k souborům.

## Hranice tvrzení

První výskyt jména není okamžik odhalení celé identity, příbuzenství, původu nebo osudu. U složeného tvrzení se použije nejpozdější z jeho explicitních hranic a všech citovaných knih. Původní časný fakt lze zpřístupnit samostatně až po oddělení a kontrole jeho textu i dokladů. Pozdější korekce nesmí přepsat tehdejší omezenou znalost postav na vševědoucí vysvětlení.

Do čtenářské projekce vstupují pouze výslovně přijatá tvrzení se stavem `scene-audited`. [Registr kontroly textů](reader-claim-review.json) váže samostatnou parafrázi na otisk přesného zdrojového tvrzení a knižní hranici. Změna zdroje zastaví generátor do nové obsahové kontroly. Automaticky se nepřebírají názvy z census, aliasy, celá dossier, redakční poznámky, náznaky budoucích odhalení, souhrnné počty ani odkazy na neomezené dokumenty. Čtenářské identifikátory jsou neprůhledné otisky; náhledy pocházejí jen z již zpřístupněného textu.

## Rozsah kontroly 6. prosince 2026

- U 102 složených tvrzení byla příliš časná hranice posunuta podle nejpozdějšího použitého dokladu. Tvrzení ani první výskyty nebyly vymazány; změny zachycuje [protokol hranic](spoiler-gate-review.json).
- Do první čtenářské projekce bylo přijato 268 již scénově auditovaných tvrzení. Kontrola se týkala jejich samostatného textu, knižních hranic a redakčních narážek, nikoli nové četby všech původních scén.
- Jde o neúplný výběr z úplné bible. V raných hranicích zůstává pokrytí řídké; chybějící výsledek není tvrzení o neexistenci postavy ani události. Další profily je nutné rozdělit a prověřit, nikoli mechanicky zveřejnit podle prvního výskytu postavy.
- Samostatné balíčky obsahují postupně 17, 34, 65, 92, 109, 141, 183, 203, 222 a 268 tvrzení. Úplný editor zachovává 1 271 postav a 23 míst včetně B78/B79.
- Prošlo 30 testů a kontrola 3 069 katalogových cest a odkazů. Testy zahrnují skutečná pozdní odhalení, budoucí doklady ve složených tvrzeních, změnu zdroje, hledání, neznámé i aliasové odkazy, návrat k první knize, chybu načítání a opožděnou odpověď. Technické testy nenahrazují obsahovou kontrolu zbývající bible.

Obnova: `node tools/build-bible.mjs`, `node --test tools/bible.test.mjs`, `node tools/check-bible.mjs`. Generátor úplného katalogu vytváří současně čtenářské balíčky. [Manifest](reader-manifest.json) umožňuje ověřit jejich aktuálnost.
