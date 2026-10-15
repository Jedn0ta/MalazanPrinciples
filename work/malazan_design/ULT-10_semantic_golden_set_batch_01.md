# ULT-10 semantic validator/golden set — batch 01

Reviewed regression fixtures for high-risk semantic failures:

| Fixture | Expected disposition | Protected failure |
|---|---|---|
| `last_free_city` | place/political label, not a person | common-word and title/person confusion |
| `strings` | alias/state marker only when book-gated | alias duplication and spoiler leakage |
| `bonehunters` | collective military unit, not a single character | collective/person confusion |
| `high_telas` | magic concept/capability label, not universal caster class | title/person and access drift |
| `napan_gloss` | lexical observation with GotM gate | anchor/book mismatch |
| `karsa_toblakai` | character/people relation, not duplicate identity | alias duplication |
| `imperial_warren` | named magical concept/place route | common-word/place confusion |
| `beak_ashes` | RG death consequence, not ascendance or reusable effect | spoiler-state leakage |
| `che_malle_rebuilding` | scene-specific collective institution | collective/person confusion |
| `ruse_pressure_water` | HoC/BH-gated magic evidence, not generic water spell | book-gate mismatch |

Each fixture records expected entity type, gate and negative assertion. No fixture authorizes a new canon claim; they are regression controls only.
