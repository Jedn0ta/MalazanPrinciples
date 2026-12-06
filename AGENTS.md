# Pravidla repozitáře

## Bible a hra jsou oddělené vrstvy

- `MALAZAN_PRINCIPLES.md`, kanonické autority v `work/malazan_design/` a odvozený `catalog/` slouží zdrojové práci. Nový herní obsah patří výhradně do `game/`.
- `game/` je tvůrčí prostor pro adaptaci, modely, mechaniky, dialogy, questy a domyšlené detaily. Ani uživatelem schválený herní návrh se nestává knižním faktem.
- Hra může odkazovat na bibli. Bible nesmí používat soubory hry, herní modely ani rozhodovací deník jako důkazy. Nový fakt zjištěný při vývoji hry musí projít samostatným ověřením původního knižního zdroje, než se zapíše do bible.
- Starší označené produkční volby a sekce HRA / ADAPTACE zůstávají historickým záznamem. Nerozšiřujte je o nový herní obsah; pokračujte v `game/`. Navigační odkaz na hru není důkazní odkaz.
- Při práci pouze na hře neměňte kanonická tvrzení ani Principles. Potřebná kanonická oprava má samostatný rozsah, důkazy a revizi.
- Nevkládejte celé knihy, naskenované knižní mapy ani textové cache do veřejného repozitáře. Uveďte knihu, edici, stránku a otisk dostupného zdroje; nedostupný zdroj nepředstírejte jako ověřený.
- Katalog se generuje pouze z jeho explicitních vstupů. Nepřidávejte rekurzivní import celého repozitáře. Při změnách generátoru spusťte `node --test tools/bible.test.mjs` a `node tools/check-bible.mjs`.
- V lokálním projektovém mirroru jsou synchronizované soubory a `sources/` pouze ke čtení. Úpravy připravujte v izolovaném checkoutu a před publikací ověřte aktuální vzdálenou větev.

## Knižní hranice podkladů pro hru

- Bible je úplná autorita všech knih. Její odvozené podklady slouží tvorbě hry, ne řízení četby uživatele. Každé zadání má explicitní cílovou knihu `targetBook`, konkrétní scénu a perspektivu či znalosti postavy.
- Příběh podle první knihy smí čerpat pouze z informací odhalených v první knize. Pozdější identita, vztah, schopnost, vzhled, stav nebo osud nesmí prosáknout do dialogů, questů, modelů, názvů, aliasů ani promptů. To platí i pro pozdější popis události, která se ve světě odehrála dávno před první knihou.
- Souhrn s několika knihami se konzervativně omezuje podle nejpozdějšího dokladu. Dřívější část lze uvolnit jen jako samostatně prověřené tvrzení. První výskyt jména neodemyká celý profil.
- `catalog/index.html` vybírá zdrojové kandidáty podle cílové knihy. `catalog/book-sources/<book>.json` je stejný výběr pro nástroje; není hotovým kontextem pro generování. Úplný `catalog/editor.html` zůstává jen redakční autoritou.
- Před generováním ověřte u každého použitého tvrzení zvlášť platnost v konkrétní scéně a dostupnost dané perspektivě. Knižní hranice nenahrazuje chronologii scény ani znalosti NPC. Použijte `tools/export-game-context.mjs --request ... --out game/...`; neodesílejte celý profil ani celý knižní soubor.
- Kontrola textu a hranice zůstává v `work/malazan_design/production/reader-claim-review.json`; název je historický. Otisky po změně zdroje neobnovujte bez nové obsahové kontroly. Neprověřené údaje zůstávají mimo herní kontext; chybějící detail lze označit za návrh adaptace, nikoli dohledat v budoucím dílu.
- Spusťte `node tools/build-bible.mjs`, `node --test tools/bible.test.mjs` a `node tools/check-bible.mjs`. Kontrolujte i chybějící hranici, neplatnou scénu, znalost NPC, budoucí alias a zastaralou revizi.
