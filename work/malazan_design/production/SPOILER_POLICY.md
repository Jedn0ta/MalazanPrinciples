# Knižní hranice podkladů pro hru

Bible obsahuje všechny knihy. Pro tvorbu příběhu, dialogů, questů, modelů a dalších herních výstupů se z ní vybírají pouze informace dovolené **cílovou knihou příběhu**. Nejde o čtenářský režim ani údaj o tom, co uživatel dočetl.

Příběh podle prvního dílu má `targetBook: "gotm"`. Nesmí přebírat odhalení z druhé ani jakékoli pozdější knihy. U dalších dílů jsou povoleny dosavadní zdroje, ale jejich stav musí odpovídat konkrétní scéně. Pořadí zdrojů je `gotm, dhg, moi, hoc, mt, bh, rg, tth, dod, tcg`; není to chronologické pořadí událostí ve světě.

## Dvě samostatné kontroly

| Kontrola | Co musí platit |
| --- | --- |
| Knižní zdroj a odhalení | Celý předávaný údaj, včetně jména, identity, vztahu, schopnosti, vzhledu a osudu, je doložen nejpozději cílovou knihou. Pozdější zpráva o dávné minulosti zůstává pozdějším odhalením. |
| Scéna a znalosti | Údaj už platí v konkrétním okamžiku a daná perspektiva jej zná nebo přímo pozoruje. Událost z konce první knihy se nepřenáší na její začátek; vědomost autora není automaticky vědomostí NPC. |

První výskyt postavy nikdy neodemyká její celý profil. Souhrn používající více knih se konzervativně omezuje podle nejpozdějšího dokladu. Dřívější část lze uvolnit jen jako samostatně prověřené tvrzení. Nevyřešený detail se nepřevádí na jistotu; vlastní návrh hry musí být označen jako adaptace.

## Výběr zdrojů a export pro tvorbu

[Prohlížeč herních podkladů](../../../catalog/index.html) zvolí knihu a nabídne odpovídající JSON. Stejné soubory jsou v `catalog/book-sources/<book>.json`. Obsahují **zdrojové kandidáty**, nikoli hotové zadání scény. Hledání a odkazy pracují jen s povoleným výběrem. Globální aliasy, neomezené profily a redakční poznámky se automaticky nepřebírají.

Celý knižní soubor nepředávejte generátoru příběhu. Vyberte potřebná tvrzení a posuďte každé vzhledem ke scéně a perspektivě. Příprava zdrojového souboru z kořene repozitáře:

```sh
node tools/export-game-context.mjs --book gotm --out game/generated/gotm-sources.json
```

Pro vlastní generování použijte scénové zadání. Níže je nevyplněná šablona, kterou nástroj záměrně odmítne, dokud není doplněna skutečná kontrola:

```json
{
  "targetBook": "gotm",
  "scene": "Konkrétní místo a okamžik příběhu",
  "viewpoint": "Konkrétní NPC nebo perspektiva scény",
  "selections": [{
    "id": "ID vybraného povoleného tvrzení",
    "sceneReview": {
      "factDigest": "Otisk z aktuálního knižního souboru",
      "scene": "Stejné vymezení scény",
      "viewpoint": "Stejná perspektiva",
      "worldState": "needs-review",
      "knowledge": "needs-review",
      "reviewedBy": "",
      "reason": ""
    }
  }]
}
```

Po skutečném posouzení se `worldState` nastaví na `valid-in-scene` a `knowledge` na `known-to-viewpoint` nebo `observable-in-scene`; doplní se kontrolující a konkrétní důvod. Otisk váže rozhodnutí na přesný text a doklady. Změna scény, perspektivy nebo textu vyžaduje novou kontrolu.

```sh
node tools/export-game-context.mjs --request game/scene-request.json --out game/generated/scene-context.json
```

Export odmítá chybějící hranici, budoucí nebo neznámé tvrzení, chybějící scénovou kontrolu, neplatný stav světa, nedostupnou znalost NPC a zastaralý otisk. Přidaný vlastní text či alias v požadavku nemůže přepsat ověřený zdrojový text. Do výsledku vstupují pouze vybraná tvrzení, povolené lokátory a zadání scény; ani redakční odůvodnění kontrol se neposílají do generování. Výstupní soubor musí být nový JSON uvnitř `game/`.

Kontrola programu ověří hranice a konzistenci záznamů, **neprokazuje sama správnost lidského či agentního posouzení scény**. Formulář nelze vyplňovat mechanicky. Existující produkční karty používají nyní `targetBook`; staré `readerBook` je podporováno pouze pro kompatibilitu a nesmí být v rozporu s cílovou knihou.

## Úplná autorita a současné pokrytí

[Úplný editor](../../../catalog/editor.html), Markdown indexy a zdrojové soubory zachovávají všechny podklady. Slouží redakční práci, nikoli neomezenému vstupu do herního generování. Veřejný repozitář není systémem řízení přístupu hráčů.

Registr `reader-claim-review.json` a některé názvy nástrojů si kvůli kompatibilitě ponechávají historické jméno. Významem jde o kontrolu textu a knižní hranice pro herní podklady. Změna zdrojového tvrzení zastaví export do nové obsahové kontroly; otisky se neobnovují bez posouzení.

V předchozí revizi bylo konzervativně opraveno 102 hranic složených tvrzení a přijato 268 scénově auditovaných tvrzení. Tato revize mění jejich použití pro hru; nepředstírá novou četbu všech scén ani úplné pokrytí bible. Knižní výběry zatím obsahují postupně 17, 34, 65, 92, 109, 141, 183, 203, 222 a 268 tvrzení. Úplná autorita zachovává 1 271 postav a 23 míst. Chybějící herní podklad se musí doplnit z povolených zdrojů, nikoli obejít filtrování.

Obnova a kontrola: `node tools/build-bible.mjs`, `node --test tools/bible.test.mjs`, `node tools/check-bible.mjs`. Kontrola ověřuje i shodu všech deseti knižních JSON souborů s prověřenými vstupy. Změny hranic zachycuje [protokol](spoiler-gate-review.json); aktuální vstupy a počty [manifest](reader-manifest.json).
