# ULT-10 semantic validator/golden set — batch 07

| Fixture | Expected disposition | Protected failure |
|---|---|---|
| `ash_common_word` | material/environment only under Imperial Warren gate | common-word false positive |
| `gate_common_word` | event/route concept when explicitly warren-gated | generic architecture match |
| `hold_title` | title/system term, not person | title/person confusion |
| `high_thyr` | elder/high concept label | ordinary Thyr alias drift |
| `free_city` | political descriptor | place duplicate |
| `warren_path` | named magic route | generic road/place match |
| `cabal_hidden_servants` | organization/crisis context | person alias false positive |
| `sapper_strings` | role plus gated alias | alias/occupation merge |

Fixtures require lexical context windows and explicit book gates before promotion.
