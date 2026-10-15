# ULT-10 semantic validator/golden set — batch 08

| Fixture | Expected disposition | Protected failure |
|---|---|---|
| `stable_path_exists` | source path resolves | broken provenance |
| `local_page_check` | local page agrees with book/scene | edition-anchor mismatch |
| `viewpoint_required` | narrator/speaker label present | omniscient flattening |
| `confidence_required` | confidence enum present | unsupported certainty |
| `unknowns_required` | canonical unknown field retained | false completeness |
| `adaptation_split` | bookLore/gameAdaptation separate | game claim masquerading as canon |
| `scene_gate_required` | safe-visible book present | spoiler leakage |
| `evidence_direction_required` | graph edge direction present | symmetric relation drift |

Fixtures are structural/semantic regression controls and do not add canon claims.
