# Batch-01 corrected - fauna/flora atlas

Status: `pending-parent-review`

Opravena kopie puvodniho batch-01. Puvodni `outputs/findings.json` a `outputs/findings.md` zustaly nedotcene.

Hlavni oprava: kazde `safeFromBook` je presne jeden bookId z povolene sady (`gotm`, `dhg`, `moi`, `hoc`, `mt`, `bh`, `rg`, `tth`, `dod`, `tcg`). Kde nalez micha pozdejsi scény, gate je nastaven na nejpozdejsi knihu nutnou pro cele tvrzeni.

## Opravene gate hodnoty

- `leadwood / leadwoods`: `safeFromBook = dhg`. Zelenolistny rad i mrtvy/takticky porost jsou dolozeny v DHG. Zdroje: `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0009.txt`, `p0373.txt`, `p0375.txt`.
- `jegura cactus / cactus blade`: `safeFromBook = bh`, protoze finding zahrnuje i BH `Weeping Jegurra cactus` jako unresolved alias kandidat. DHG leciva jegura zustava samostatne popsana uvnitr. Zdroje: `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0083.txt`, `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0887.txt`.
- `bhederin`: `safeFromBook = bh`, protoze tvrzeni kombinuje GotM vizual se zpřesněním v BH. Zdroje: `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0493.txt`, `p0494.txt`, `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0621.txt`.
- `bhederin - materialni a kulturni uziti`: `safeFromBook = hoc`, protoze zahrnuje HoC bhederin dung palivo. Zdroje: `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0077.txt`, `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0620.txt`, `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_4_house_of_chains/p0817.txt`.
- `tenag`: `safeFromBook = dod`, protoze DoD nese archeologii sinkhole, bull tenag a tusked tenag postavovou vizi. Zdroje: `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0005.txt`, `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_5_midnight_tides/p0794.txt`, `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0707.txt`, `p0708.txt`, `p0870.txt`.
- `okral / de nek okral`: `safeFromBook = dod`, protoze kombinuje TtH jazykovy vyklad s DoD ekologii/zanikem. Zdroje: `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1076.txt`, `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0707.txt`, `p0708.txt`.
- `agkor`: `safeFromBook = dod`, protoze finding zahrnuje DoD Toolovu vizi a stale nema anatomicky lock. Zdroje: `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0005.txt`, `p0286.txt`, `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f/work/source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0870.txt`.

## Poznamka pro parent review

Tato oprava nemeni smysl puvodni evidence, jen opravuje gating a zpresnuje, kde je pozdejsi kniha nutna pro cele tvrzeni. Samostatny batch-02 nize resi detailne `jegura` / `jegurra`.
