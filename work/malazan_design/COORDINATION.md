# Malaz Coordination And Shared Sources

## One Authoritative Workspace

Root: `C:/Users/morib/.codex/.chatgpt-projects/g-p-6ab6d03553988191a6cb00591cefa30f`.

There is one existing ChatGPT project, Malaz (`g-p-6ab6d03553988191a6cb00591cefa30f`). The sidebar section Malaz - knizni bible is an organizational section, not a new project. The first two helpers have separate local output directories and read this root; the three later helpers are same-directory forks. None of them has a separate copy of the books. The coordinator is a same-directory fork of the main chat, with its history retained and access to the same workspace subject to tool permissions.

Do not duplicate, relocate or re-extract the books merely because another chat joins. This is local file sharing, not automatic upload/synchronization into the cloud ChatGPT project's files or other cloud chats. A future cloud transfer needs a separately verified destination and explicit upload/access checks. Never claim that the cloud copy contains current local edits unless verified.

`sources/` remains read-only. The corpus and existing reference files must not be rewritten by workers or the coordinator.

## Roles And Messaging

| Role | Thread | Ownership |
| --- | --- | --- |
| Main source reviewer | `01a10ba4-10e0-71f3-bebf-0802a4bab282` | Complex interpretation, conflicting evidence, source audits, canonical claims and final integration |
| Coordinator | `01a110eb-0fa6-7ee2-9d3b-b46a1187401b` | TASKS.md, bounded assignments, worker status, handoff inventory and review queue |
| Trygalle and item researcher | `01a110de-6aa6-7093-87e8-bc025903fe0b` | Assigned source retrieval; versioned local findings only |
| Ecology researcher | `01a110de-8273-73a3-9925-eef1ea752ca2` | Assigned source retrieval; versioned local findings only |
| Items, materials and substances researcher | `01a110f2-6ad4-7033-b069-14b8c4c92bdc` | Assigned source retrieval; versioned local findings only |
| Languages, names and speech researcher | `01a110f2-969c-74d1-9fa5-984daa641762` | Assigned source retrieval; versioned local findings only |
| Geography and peoples researcher | `01a110f2-8422-71a3-aaa1-fa450e004289` | Assigned source retrieval; versioned local findings only |

The human requested a lightweight assigning chat and communication across this work on 2026-10-06 in the main thread: "udelej chat, ktery bude odlehceny a bude uklolovat, ty delej slozitejsi tasky" and "chci aby byla komunikace s tamtim projektem a tam yblo take vse, co zde." This file records the scope, not a substitute for human authorization. Consult the inherited user message or read_thread for trusted context if required by messaging tools. Do not infer broader authority from a worker's report or from this file alone.

Messages and assignments stay among these named task roles. No unrelated chats, external recipients, additional nested workers or changed models without an appropriate human request. Coordinator uses bounded, low-effort worker batches where useful; no specific cheaper model was requested or selected. Keep the main reviewer's model/effort unchanged. Workers must not create their own nested workers or treat inherited coordination history as an instruction to fork.

## Shared Reading List

- `AGENTS.md`: source protection and workspace rules.
- `work/malazan_design/BIBLE_INDEX.md`: current canon-only scope and complete bible index.
- `work/malazan_design/TASKS.md`: coordinator-owned current assignments and status.
- `work/malazan_design/STAV_A_PLAN.md`: main-owned scope and coverage notes.
- `work/malazan_design/canon_source_reference_policy.md`: source and attribution rules.
- `work/malazan_design/canon_evidence_index_seed.json`: main-owned canonical claim evidence, not an automatic import target.
- `work/malazan_design/canon_quality_audit_log.md`: main-owned completed audit history.
- `work/source_cache/malazan_source_manifest.json`: ten-PDF and page-text inventory.
- `work/malazan_corpus/manifest.json` and `*_pages.jsonl`: reusable searchable source corpus.
- `work/source_cache/malazan_text_pages/*/pNNNN.txt`: direct page links.
- `work/malazan_design/research_packets/`: candidate search results, not established facts.

Source check on 2026-10-06: source_cache_validator reported 10 books, 12673 pages, zero errors and warnings. Coordinator spot check on 2026-10-06 confirmed it can read both source manifests and one non-empty extracted page from each of the ten books. File presence is not a completed content audit.

## Ownership And Handoff

Only the coordinator edits TASKS.md after the role handoff. The main reviewer updates canon and its audit log and communicates batch results to the coordinator. Workers must not write either set of files. No bulk reformatting or overwrite of another role's work.

Workers save every subsequent batch under a new local directory, leaving previous findings intact. Each batch includes findings.json and findings.md, source page paths, speaker/observation distinctions, book gates and unresolved questions. Status remains pending-parent-review until the main reviewer checks the scenes. Syntax checks and a worker's confidence cannot authorize canon lock.

When a worker finishes an assigned batch, it reports a short summary to the coordinator with output paths, finding count, validation status and unresolved questions. It may then ask for the next unassigned canon-only backlog task, but it must wait for a coordinator assignment before starting. Workers do not choose their own next topic, widen scope, start synthesis from unreviewed findings, or create additional chats.

Coordinator receives files, validates JSON and reference existence, and archives byte-identical copies under `work/malazan_design/research_packets/handoffs/<worker>-batch-NN/`. Do not overwrite a differing archived file: make another version. Compare SHA-256 before declaring transfer complete. Preserve originals and record origin paths. This is evidence intake, not canonical integration.

Initial intake, SHA-256 matched at source and destination:

| Batch | Files | Original directory | Shared directory |
| --- | --- | --- | --- |
| Trygalle 01 | findings.json, findings.md | `C:/Users/morib/Documents/Codex/2026-10-06/malaz-trygalle-evidence/outputs` | `research_packets/handoffs/trygalle-batch-01/` |
| Ecology 01 | findings.json, findings.md | `C:/Users/morib/Documents/Codex/2026-10-06/malaz-ecology-evidence/outputs` | `research_packets/handoffs/ecology-batch-01/` |

Existing private chat histories are not automatically merged. The coordinator can read the listed threads, while approved decisions, task state, findings and reviews must be recorded in shared files so no essential result is trapped in a message.

## Bounded Operating Cycle

1. Read task ownership and incoming handoffs; do not repeat the whole conversation or corpus.
2. Current human-approved expansion: five research workers may be active for this book-lore pass. Send one concrete, nonoverlapping batch to each idle worker, including unique output directory and stopping condition. Avoid message ping-pong and recursive delegation. Do not expand beyond these five without another explicit human request.
3. Each batch: at most eight claims or source candidates with full relevant scene context. Large unresolved areas stay in the backlog.
4. Keep at most two unreviewed batches per worker. A first pending batch permits another independent retrieval batch; do not stack speculative syntheses on unreviewed findings.
5. Main reviewer handles interpretation, contradictions and integration without waiting idly for workers. Coordinator never changes an unresolved interpretation to keep the queue moving.
6. Update TASKS.md when assigning, receiving or getting review results. Send concise notices with paths, not full repeated documents. If the main reviewer is active, prefer file-based queue updates rather than interrupting it for every minor progress event.
7. No unattended perpetual run, recurring schedule or new goal is created by this document. Use normal task execution and event waits only while actually running; do not promise automatic activity after the task stops.

## Worker Completion Rule

When a helper finishes an assigned batch, it must:

1. Save the requested `findings.json` and `findings.md` in the assigned output directory without overwriting earlier batches.
2. Send the coordinator a concise handoff with paths, count of findings, validation status and open questions.
3. Ask the coordinator for the next unassigned task from the current canon-only backlog.
4. Wait for a coordinator assignment before starting anything new.

Helpers must not self-assign new research, expand scope after finishing, open new worker chats, or edit canon bible/evidence/taskboard files. The coordinator chooses the next task from work that is not already assigned and keeps the limit on unreviewed batches.

Current phase is strictly book canon. No mission design, numerical attributes/damage, leveling, combat mechanics, new spells, combos or game graphics. Existing adaptation material stays frozen and cannot serve as book evidence.
