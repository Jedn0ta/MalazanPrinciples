# Batch-01 corrected: Trygalle, obchod a zasobovani

Status: `pending-parent-review`

Toto je opravena verze puvodniho batch-01. Originalni `outputs/findings.json` a `outputs/findings.md` zustaly beze zmen. Hlavni oprava: `safeFromBook` je v kazdem nalezu jediny bookId, nikoli seznam tvrzeni. U kombinovanych nalezu je nastaven podle nejpozdejsi knihy potrebne pro dane tvrzeni.

## Zmeny proti puvodni verzi

- `trygalle-01` a `trygalle-02`: `safeFromBook: dhg`.
- `trygalle-03`, `trygalle-04`, `trygalle-05`: `safeFromBook: moi`.
- `trygalle-06`: `safeFromBook: bh`.
- `trygalle-07`: `safeFromBook: tth`, protoze claim kombinuje BH a TTH.
- `trygalle-08`: `safeFromBook: tcg`, protoze claim kombinuje TTH a TCG.

## Dulezita korekce Tellann nalezu

MoI p0844 podporuje vyjednani Trygalle o pouziti Tellann a Haradasino tvrzeni, ze cech jiz nasel prostredky k takovemu portalu. Silverfoxina uvaha o `cabal of High Mages` zustava inference postavy. V teto scene se portal neotevira.

## Vystup

Plny strojovy soubor je zde:

- [findings.json](C:\Users\morib\Documents\Codex\2026-10-06\malaz-trygalle-evidence\outputs\batch-01-corrected\findings.json)

