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

## Hranice čtenářské bible

- Úplná redakční bible zachovává všechny knihy. Výchozí `catalog/index.html` ukazuje pouze prověřené záznamy do poslední celé dočtené knihy; `catalog/editor.html` je výslovně neomezený editor.
- První výskyt postavy není hranice odhalení její identity, vztahů, podoby či osudu. Souhrn používající několik knih se konzervativně odemyká až po nejpozdější z nich. Dřívější část lze uvolnit jen jako samostatně prověřené tvrzení.
- Čtenářská projekce se nesmí plnit plnými profily, všemi aliasy, kanonickými názvy z census, redakčními poznámkami ani odkazy na úplné podklady. Hledání, počty i odkazy pracují jen s již dostupným textem.
- Přijetí do čtenářské projekce má v `production/reader-claim-review.json` otisk přesného zdrojového tvrzení a prověřený samostatný text. Změnu zdroje znovu posuďte; neobnovujte otisky mechanicky. Neprověřené údaje zůstávají jen v editoru.
- Po změně čtenářské projekce spusťte generátor, `node --test tools/bible.test.mjs` a `node tools/check-bible.mjs`. Testujte i návrat k dřívější knize, staré aliasové odkazy a doběhnutí opožděného načítání.
