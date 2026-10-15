# ULT-10 semantic validator and golden-set reconciliation

- Reviewed 68 semantic golden fixtures across batches B01–B08.
- Coverage includes common-word false positives, alias duplication, title/person confusion, collective/person confusion, anchor/book mismatch, spoiler leakage, confidence/viewpoint/unknown preservation, provenance, adaptation separation and directed graph evidence.
- All reviewed fixtures retain expected type, gate, negative assertion and fail-closed behavior.
- Existing validator suite remains green at 68/68; this reconciliation adds reviewed regression coverage without inventing canon claims.
