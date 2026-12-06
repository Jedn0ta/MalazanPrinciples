# Malaz · Editor Darúdžhistánu 0.5

HRA / ADAPTACE. Editor pracuje se současným modelem města s přístavem. Geometrie, mapové souřadnice a metadata zdrojových modelů se nemění při importu; objekty dostávají samostatný editační pivot. Jednotky jsou návrhové, bez potvrzené metrické kalibrace mapy.

## Nejrychlejší spuštění

**Windows aplikace:** rozbalte `MalazEditor-Windows-x64.zip` a dvojklikem spusťte `MalazEditor.exe`. Přibalené DLL a složku `app` ponechte vedle EXE. Aplikace běží ve vlastním okně, má nativní dialog uložení a nevyžaduje Node.js ani HTTP server. Vyžaduje Windows 10/11 x64, .NET Framework 4.8 a WebView2 Runtime. Obě běhové součásti byly na cílovém počítači nalezeny.

Desktopový profil s místní zálohou se ukládá do `%LOCALAPPDATA%/MalazEditor/Profile`. Je oddělený od Chrome i Edge. Při zrušeném nebo selhaném uložení zůstává projekt označený jako neuložený. Zavření okna při neuložených změnách vyžaduje potvrzení.

Stáhněte `Malaz_Editor_Darujhistan.html` a otevřete jej v aktuálním Chrome nebo Edge. V souboru je celé město, knihovna i 3D engine. Není potřeba server, instalace ani internet. Soubor vytvoří `node build-standalone.mjs` do `release/`.

Pro vývoj spusťte v tomto adresáři `node server.mjs` a otevřete `http://127.0.0.1:4180`. Node.js 24; instalace balíčků není potřeba. Server poskytuje pouze `dist/` a naslouchá lokálně.

## Větší knihovny ve verzi 0.5

Pevný limit 200 assetů v jedné dávce ZIPu je odstraněn. Nebyl limitem celé knihovny ani počtu umístěných objektů. Nadále platí níže uvedené limity objemu dat a 10 000 souborů v jednom ZIPu; 1 000 assetů je velikost ověřovací sady, nikoli nový limit importu.

Modely se načítají postupně s průběhem a tlačítkem **Zrušit import**. Před dokončením celé dávky se knihovna nemění. Zrušení během čtení zastaví rozbalování; právě probíhající parsování GLB se může nejprve dokončit. Připravené modely se při zrušení nebo chybě uvolní. Úspěšný import lze vrátit jedním Ctrl+Z.

Knihovna zobrazuje stránky po 80 kartách a vyhledává v celé sadě. Náhledy se vytvářejí postupně pouze pro viditelné a blízké položky. Mezipaměť uchovává nejvýše 256 náhledů. Tato čísla omezují množství právě zobrazovaných karet a obrázků, nikoli počet assetů v knihovně.

Ověření: všech 23 automatických testů prošlo. Nativní Windows aplikace importovala 1 000 samostatných texturovaných testovacích assetů, vytvořila knihovnu s 1 061 položkami, ověřila náhled posledního modelu, undo/redo a uložení i opětovné otevření projektu. Zrušení druhé zkušební dávky po 250 modelech zachovalo scénu, knihovnu i historii. Sada obsahuje malé modely pro ověření počtu; nejde o měření výkonu tisíce detailních budov.

Zkušební ZIP vytvoří `node tests/make-bulk-fixture.mjs`. Kontrola běží pomocí `MalazEditor.exe --check-zip cesta-k-bulk-1000-test.zip`. Testovací archiv ani výstupní projekt se nepřibalují do aplikace.

## Import ZIP ve verzi 0.4

Tlačítko **Import ZIP** nabídne modely GLB a glTF včetně podsložek archivu. Režim **Celé město** načte jeden model místo současné scény; režim **Assety do knihovny** přidá vybrané modely jako samostatné položky. Celý import je jeden krok historie. Při chybě během načítání se rozpracovaná scéna nenahrazuje. GLB lze stále importovat samostatně.

U archivu Medina je předvybraný vizuální model `city-complete/darujhistan-city.glb`. Archiv obsahuje 73 modelů a 24 samostatných assetů. Kolize a části streamované scény jsou skryté, dokud uživatel nezaškrtne jejich zobrazení. Jednotlivé části streamovaného balíku se samy neskládají podle world.json; pro kompletní město se používá jeho samostatný GLB.

Import zůstává místní. GLB obsahuje své textury; u glTF editor najde BIN a obrázky podle relativních cest uvnitř ZIPu. Zdrojové Blender scény, skripty a dokumentace se neimportují ani nespouštějí. Model jen ve formátu .blend je třeba nejprve exportovat do GLB. Podporován je běžný ZIP32 s kompresí Store/Deflate a názvy UTF-8, bez hesla; ZIP64 a vícedílné archivy zatím nejsou podporovány. Limity: 512 MB ZIP, 250 MB na rozbalený soubor, 1 GB deklarovaný obsah a 500 MB vybraných modelů.

Reálný archiv Medina byl ověřen: 143 souborů, 73 modelů, 5 634 objektů města, 24 samostatných assetů. V nativním WebView2 prošlo rozbalení, načtení textur, vykreslení, undo/redo města i sady assetů, uložení a následné otevření skutečného uloženého projektu včetně textur. Tato podrobná scéna má při celkovém pohledu přibližně 29,6 milionu trojúhelníků a je náročnější než výchozí město.

Reprodukce kontroly: `node tests/check-zip.mjs cesta.zip` ověří geometrii a zdrojové transformace; obrazový dekodér je v tomto Node testu nahrazen, proto se skutečné textury ověřují v `MalazEditor.exe --check-zip cesta.zip`. Nativní test používá vlastní diagnostický profil, přesnou cestu k dodanému ZIPu a vlastní uložený projekt; nezpřístupňuje složku zdrojového archivu. Testovací soubory ani profily nejsou součástí distribučního ZIPu.

Celkem prošlo 19 automatických testů. Pět testů ZIPu ověřuje Store/Deflate, data descriptory, UTF-8, CRC, poškozené a nepodporované archivy, rozlišení hlavního modelu a pomocných souborů, glTF s externím BIN i relativní cesty textur.

## Náhledy assetů ve verzi 0.3

Knihovna používá rolovací karty, které se nesmršťují podle počtu modelů. Náhledy mají rozlišení 384 × 288, automatický záběr podle rozměrů modelu, vyvážené osvětlení a stín na podložce. Volba Velké náhledy přepne knihovnu na jeden široký sloupec.

Kliknutí na obrázek otevře samostatný 3D prohlížeč s otáčením myší, přiblížením kolečkem a pohledy zepředu, z boku a shora. Zobrazuje rozměry X/Y/Z v návrhových jednotkách. Pro vložení modelu použijte tlačítko ＋ Vložit na kartě nebo Vložit do mapy v náhledu; samotné prohlížení scénu neupravuje.

## Ovládání

| Akce | Ovládání |
| --- | --- |
| Výběr | Kliknutí na objekt nebo na řádek na kartě Scéna |
| Přiblížení výběru | F, dvojklik, nebo Přiblížit |
| Kamera | Levé tažení otáčí, pravé tažení posouvá, kolečko přibližuje |
| Posun / rotace / velikost | W / E / R; tažení barevných os nebo hodnoty vpravo |
| Volná orientace | Rotace X/Y/Z; světové nebo lokální osy; přichytávání je vypnuté ve výchozím stavu |
| Náhled assetu | Obrázek v knihovně; tažením otáčet, kolečkem přiblížit |
| Vložení assetu | ＋ Vložit na kartě, potom kliknutí na povrch; Shift umožní více kopií |
| Duplikace / smazání | Ctrl+D / Delete |
| Zpět / znovu | Ctrl+Z / Ctrl+Shift+Z nebo Ctrl+Y; posledních 100 kroků |
| Uložení | Ctrl+S nebo Uložit projekt |
| Zrušení vkládání | Esc |
| Celé město | Home |

Další funkce: skrytí a zamknutí objektů, vrstvy, hledání objektů i assetů, pohled shora a perspektiva, posazení objektu na povrch, import dalších statických GLB, tvorba assetu z vybraného domu a nahrazení města jiným GLB s možností vrátit krok.

## Ukládání a další vývoj

Projekt `.malaz` obsahuje úplnou scénu, skryté objekty, zdrojová metadata, vlastní knihovnu a pohled kamery. Je to gzip JSON se značkou `malaz-map-project`, verze 1. Historie kroků je pouze pro aktuální relaci. Geometrie a materiály jsou sdílené, nikoli kopírované pro každý dům. Import také přijme nekomprimovaný JSON stejného formátu.

Automatická záloha používá IndexedDB aktuálního prohlížeče, obvykle pět sekund po poslední změně. Chyba zálohy se zobrazí. Dostupnost místního úložiště pro `file://` závisí na prohlížeči; přenosným a spolehlivým předáním je stažený projekt `.malaz`. Před otevřením jiné scény se neuložené změny potvrzují.

Export GLB obsahuje viditelné objekty a jejich transformace; pomocné osy, knihovna a mřížka se neexportují. Pro pokračování práce v editoru ukládejte projekt `.malaz`, pro Blender nebo engine exportujte GLB. Upravený `.malaz` lze předat zpět pro navazující práci.

Přidání assetů nevyžaduje změnu kódu: importovat GLB, případně převést objekt města tlačítkem Do knihovny, a uložit projekt. Programový základ je rozdělen na `core.mjs` (historie a formát), `scene.mjs` (import a pivoty) a `app.js` (UI a rendering). Three.js r180 je přibalený s MIT licencí v `dist/vendor/LICENSE`.

## Obsah a omezení

Výchozí model: `game/cities/darujhistan/city-harbour/darujhistan-city-harbour.glb`, 6 355 kořenových objektů. Knihovna obsahuje 23 modelů nábřeží, 18 variant vegetace a vybrané domy a dominanty odvozené z města. Kopie modelů v `dist/models/` slouží přenosnému vydání; originály města se neupravují.

Verze 0.1 upravuje jednotlivé objekty, ne vrcholy jejich sítí. Zatím nemá hromadný výběr, sculptování terénu, kreslení ulic, interiéry, generování navmeshe ani práci s animovanými postavami. GLB s animacemi nebo kostrou se odmítne s vysvětlením. Draco/KTX komprimované modely vyžadují nejprve export do běžného GLB. Importovaný složený asset zůstává jedním objektem. Počet současně vykreslovaných uzlů může být náročný na slabší grafické karty; lze skrýt vrstvy. Přesná měřítka a nové umístění assetů jsou herní rozhodnutí.

## Ověření

`node build-standalone.mjs` a `node --test tests/*.test.mjs`: kontrola světových matic, hranic a metadat všech 6 355 objektů; uložení a načtení celého města se změněnou transformací, skrytým objektem a vlastní knihovnou; GLB export a zpětný import; 41 statických assetů; historie a chybové vstupy. Dále se testují vložené moduly, shodné kopie GLB, přítomnost všech ovládacích prvků a přenos dat k nativnímu zápisu včetně zrušení dialogu a chyby disku. Všech 14 testů prošlo. Dva další testy ověřují záběr všech 41 přibalených rekvizit ve čtyřech pohledech a třech poměrech stran, zachování zdrojových transformací a materiálů a chování velmi tenkých, vysokých a transformovaných importů.

Windows sestavení se vytvoří pomocí `desktop/build-windows.ps1` s již dostupným NuGet balíčkem `Microsoft.Web.WebView2` 1.0.3719.77. C# kompilátor je součástí .NET Framework. Distribuce obsahuje Microsoft DLL a příslušnou licenci; runtime WebView2 používá systémový Evergreen runtime.

`MalazEditor.exe --check` ověří spuštění skutečného nativního hostitele, navigaci přes virtuální místní doménu, WebGL vykreslení města a uložení úplného projektu nativním zápisem souboru. Data se přenášejí v potvrzovaných blocích po 256 KiB do dočasného souboru vedle cíle; hotový soubor se přejmenuje nebo atomicky nahradí až po úplném zápisu. V testovacím režimu se používá profil vedle EXE, bez dialogu se ukládá `native-check-project.malaz` a vytvoří se `native-check.json`. Před vydáním ZIPu se testovací profil ani projekt nepřibalují. Ruční průchod všemi ovládacími prvky není automatickým testem nahrazen.

Test Windows sestavení prošel: WebView2 158.0.4370.61, 6 355 objektů, 61 assetů, vykresleno 1 221 697 trojúhelníků. Nativně uložený projekt měl přibližně 6,5 MB a jeho následná nezávislá dekomprese potvrdila 6 355 objektů a 61 assetů. Po dokončeném zápisu byl projekt označen jako uložený.

Online nasazení z tohoto prostředí selhalo kvůli nedostupnému síťovému připojení Git. Windows aplikace i samostatné HTML pracují místně bez této závislosti.

Náhledy i velký prohlížeč byly vizuálně ověřeny v nativním okně verze 0.3. Test spuštění a nativního uložení projektu znovu prošel s 6 355 objekty a 61 assety. Náhledy používají sdílený renderer a keš pro každý model; neprovádí se trvalá animační smyčka.
