# ULT-10 semantic validator/golden set — batch 04

| Fixture | Expected disposition | Protected failure |
|---|---|---|
| `gotm_pale_anchor` | GotM only, local page 108/scene identity | anchor/book mismatch |
| `dhg_imperial_ash` | DHG gate | later-book substitution |
| `moi_telas_wave` | MOI High Telas scene | GotM early reveal leakage |
| `dod_che_malle_aftermath` | DoD scene-specific institution | TCG/late-state leakage |
| `tcg_grave_kolansii` | TCG viewpoint | earlier command leakage |
| `rg_beak_death` | RG death consequence | resurrection/ascendance leakage |
| `bh_quick_ben_high_mage` | BH safe-visible | GotM high-mage leakage |
| `tth_cabal_crisis` | TtH late crisis | public everyday-knowledge leakage |

Each fixture must fail closed when a claim’s book gate or stable source path does not match.
