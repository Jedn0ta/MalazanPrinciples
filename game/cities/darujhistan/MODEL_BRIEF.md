# Zadání modelu Darujhistanu

**HRA / ADAPTACE · pracovní zadání 0.1**

Stav: připravené zadání a první mapové orientační body. [První sada modulárních budov](assets/rooftops/README.md) je připravená jako ukázkový blok. [Objemový model města](city-foundation/README.md) přidává záliv, hradby, cestní síť a bazar. Pracuje v návrhových jednotkách. Podklad: [MAP-TTH-DARU-01](MAPS.md). Dějové období, finální měřítko, engine a výškový model zůstávají otevřené.

## Pořadí stavby

| Etapa | Výstup | Podmínka přijetí |
| --- | --- | --- |
| 1. Přepis mapy | Body a polylinie pobřeží, hradeb, hlavních cest a orientačních míst. | Překryv nad lokální mapou; nejisté úseky viditelně odlišené, žádné tiché doplnění vazby. |
| 2. Kalibrace | Transformace stránky do souřadnic modelu, ověřená jednotka měřítka. | Severka, měřítková lišta a alespoň tři prostorově rozložené body sedí; zkreslení skenu je zaznamenané. |
| 3. Objemový model celku | Terén, voda, hradby, cesty a hmoty dominant. | Poloha odpovídá přepisu; navržené výšky jsou označené. Nejde ještě o detailní město. |
| 4. Rodiny budov | Obdélníkové domy různých rozměrů a podlažnosti, dvory a střechy. | Každá rodina má kartu, měřítko a označené návrhové parametry. |
| 5. Detailní výřez | Souvislá ulice a okolí pro první průchod hrou. | Průchod pěšky, test zastavení vozu, čitelné vstupy, kolize a kamera. |
| 6. Herní vrstva | Interakce, obyvatelé, interiéry a úkoly. | Vlastní herní ID; žádné nové „fakty“ v bibli. |

## Organizace modelu — návrh

Oddělit kolekce `map_reference`, `terrain`, `water`, `walls`, `roads`, `landmarks`, `buildings_proposed` a `gameplay`. Přepis mapy uzamknout proti náhodným editacím. Herní zkrácení cest nebo rozšíření ulic aplikovat až jako samostatnou úpravu s ID rozhodnutí.

Pracovní zdroj může být Blender, výměnný formát glTF/GLB; to je technický návrh, nikoli schválený engine. Do potvrzení měřítka používat mapové jednotky a nevystavovat export jako metrickou rekonstrukci. Po potvrzení nastavit 1 jednotku modelu = 1 m a uchovat kalibrační transformaci.

Každý objekt má minimálně `asset_id`, `layer`, `source_ids`, `decision_ids`, `position_status`, `shape_status`, `height_status`, `period` a `revision`. Neznámou výšku evidovat jako neznámou nebo návrh, nikoli jako nulu považovanou za knižní údaj. Při změně zdroje revidovat navázané objekty.

## První detailní sada — návrh

- Úzký městský dům: více podlaží, uliční vstup a servisní zadní strana.
- Širší dům s provozovnou: čitelné přízemí, místo pro zboží a obytná patra.
- Dům se dvorem: průjezd nebo průchod a oddělená vnitřní plocha.

Rozměry budou parametry konkrétních karet. Není zatím podloženo, že tyto domy leží na konkrétní parcele knižní mapy. Zástavbu nepřidělovat náhodně přes doložené orientační body.

## Kontrola před označením „podle knižní mapy“

Musí být dohledatelný zdroj, překryv geometrie s mapou, orientace, kalibrace a seznam zakrytých či navržených částí. 2D mapa sama nedokládá výšky, interiéry, materiály všech staveb ani provoz města. Hezký render tyto mezery neuzavírá.
