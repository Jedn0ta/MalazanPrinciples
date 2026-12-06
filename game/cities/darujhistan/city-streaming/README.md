# Darúdžhistán pro hru a editor

**HRA / ADAPTACE — 6. prosince 2026.** Město tvoří katalog sdílených modelů a instance s ID, transformací a metadaty. Vstupem je [world.json](world.json); celý Blender ani celoměstský GLB nejsou potřebné za běhu.

**Úplný soupis sestavy:** [assembly.json](assembly.json), [tabulka umístění](placements.csv), [použití assetů](asset-usage.csv) a [návod](ASSEMBLY.md). Samostatný modulární ZIP obsahuje všechny modelové závislosti a lze jej ověřit příkazem `python validate_assembly.py` bez celoměstského GLB. Příklady použití načítače níže platí i pro tento ZIP. Úplná zdrojová kontrola `validate_streaming.py` na konci této stránky vyžaduje autorský checkout; v modulárním ZIPu použijte `validate_assembly.py`.

| Soubor | Úloha |
| --- | --- |
| world.json | Index skutečných hranic 19 prostorových oblastí a globální hladiny jezera. |
| catalog.json | Model → soubor a uzel, hranice, role, LOD a kontrolní součty. |
| chunks/*.json | Instance oblasti se stabilními ID a transformacemi. |
| models/*.glb | Sdílené prototypy domů, dominant a rekvizit. |
| geometry/*.glb | Rozdělené plochy terénu, ulic a kolizí. |
| world-description.json | Ulice, parcely, mapové linie, dominanty, brány, sklady a chatrče. |
| stream-city.mjs | Načítání oblastí, sdílení modelů, uvolňování zdrojů a editace instancí. |
| build-report.json | Přesné počty a velikosti aktuálního exportu. |
| validation-report.json | Zachování všech trojúhelníků, materiálů, transformací a referencí. |
| runtime-test-report.json | Výsledky skutečného Three.js GLTFLoaderu. |

Katalog obsahuje celoměstskou úroveň a původní detailní modely. Detailní modely se použijí při volbě modelQuality: 'authored'; modelQuality: 'city' je výchozí. Automatické přepínání podle vzdálenosti není implementované. Střechy, parapety a pergoly si i v celoměstské úrovni zachovávají detailní geometrii. Přesné počty a velikosti jsou v přiložených zprávách.

Reference detailních nižších variant vedou do ../city-complete/house-models/, původní varianty do ../assets/medina/models/. Při přenosu zachovejte tuto strukturu. Načtěte pouze soubory uvedené v aktuálním katalogu.

Souřadnice instancí jsou glTF **+Y nahoru, -Z sever** a již obsahují mapovou kalibraci. Popis mapy v world-description.json zachovává původní XY/Blender Z-up. Převod zdrojového bodu je [x*0.65,z,-y*0.65]. Metadata door, footprintXZ a accessXZ u běžných domů používají výsledné souřadnice. Obyvatelé, vlastnictví, interiéry a questy nejsou doplněné domněnkami.

## Použití

    import {StreamedCity} from './city-streaming/stream-city.mjs';
    const city = await new StreamedCity({
      THREE,
      loadGLB: url => gltfLoader.loadAsync(url),
      modelQuality: 'city'
    }).open(new URL('./city-streaming/world.json', location.href));
    scene.add(city.group);
    await city.setRegion([[x-180,-100,z-180],[x+180,300,z+180]]);
    city.setPatch(instanceId, {transform: {translation,rotation,scale}});
    const changes = city.exportPatches();
    city.pin(chunkId, false);
    await city.dispose();

Transformace v úpravě je úplné TRS nebo sloupcově uložená matice. importPatches(changes) se volá po open, před načtením oblastí. Editor musí výsledek exportPatches() uložit a po přesunu objektů odpovídajícím způsobem připnout nebo přeuspořádat jejich oblasti. Nová editace připne zdrojovou oblast. Vztah parentId je metadatový, nikoli automatická hierarchie transformací.

Načítání používá skutečné hranice oblastí a přesah 128 jednotek. Požadavky se provádějí v pořadí; selhání nové oblasti vrací rozpracované načtení zpět. Po odpojení poslední oblasti se uvolní geometrie, materiály, textury a bitmapy jejího balíčku. clone(true) sdílí modelová data; neznamená automatické GPU instancování ani garantované FPS.

Statické kolize lze přidat pomocí includeCollision: true; zůstávají neviditelné. Engine z nich musí vytvořit fyziku. Přesun domu vyžaduje současnou změnu jeho kolize. Dodávka nepřepisuje rozpracované UI editoru ani jeho ukládací formát, neobsahuje navmesh a neotevírá interiéry či podloubí přes obalové kolizní bloky.

## Obnovení a testy

Po sestavení ../city-complete/, z tohoto adresáře:

    python export_streaming.py
    python validate_streaming.py
    node --experimental-loader ./test-import-loader.mjs ./test-stream-city.mjs

Pro Node test nastavte MALAZ_THREE_VENDOR na existující adresář game/editor/dist/vendor. Test ověřuje import všech souborů, sdílení modelů, světové hranice, odpojení a uvolnění textur, přetrvání editací, obnovu po chybě přenosu, pořadí požadavků a detailní režim nižších domů. Nejde o měření výkonu GPU ani test uživatelského rozhraní editoru.
