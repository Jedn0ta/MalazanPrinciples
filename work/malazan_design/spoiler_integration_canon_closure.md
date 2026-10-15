# Final Spoiler Integration Closure

Status: complete at bounded ten-book book-bible scope, 2026-10-09.

This is an internal control document. It describes gates and fallbacks without exposing character outcomes or late identities in ordinary project communication.

## Closure Result

- Audited all 69 top-level structured JSON registries against the canonical ten-book order.
- Checked 2,440 explicit book-gate fields.
- Covered all 16 player-visible surface families required by the spoiler schema, plus four mission-specific surfaces.
- Classified all 25 `later-audit-required` gates as fail-closed. They never become visible at any selected reader book; a local fallback renders, or the entire field is omitted.
- Preserved the independent axes of reader knowledge, historical mission era and story-beat progress.
- Disabled loading tips, achievements and player-visible debug overlays until dedicated gated registries exist.
- Closed the character queue at 121/121 and the spoiler-audit queue at zero open rows.

The machine-readable authority is `spoiler_integration_canon_closure.json`. Its validator checks every top-level JSON file, accepted gate values, unresolved-gate fallbacks, authority-file existence, complete surface coverage, fail-closed unimplemented surfaces and recorded audit counts.

## Resolution Order

For every lore-bearing field:

1. Resolve the mission's historical era.
2. Resolve the player's selected `readThroughBook`.
3. Resolve the local story-beat or discovery gate.
4. Render the most specific field that passes all three axes.
5. Otherwise render the registered fallback; if none exists, hide the field.

No internal ID, filename, future portrait, later skill name, hidden owner or debug label is a valid fallback.

## Canon And Adaptation Boundary

This completes the book-bible spoiler architecture and its data audit. It does not implement UI widgets, save data, missions, achievements, combat, localization or art. Those are game-production tasks and must consume this closure rather than reinterpret book facts.

Canonical unknowns remain unknown. They are not open promises to invent material, and a later evidence correction can amend an individual gate without reopening the architecture.
