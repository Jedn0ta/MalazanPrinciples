# Worker Languages And Speech Batch 01

Status: `pending-parent-review`  
Scope: book-source candidates only. No game dialogue, mechanics or final canon lock.

## Findings

### lang-speech-001 - Kalam's north Seven Cities accent

- Claim: Kalam's speech is identifiable by a north Seven Cities accent described as melodic and round.
- Source: `gotm`, PDF page 81.
- Paths: `work/malazan_corpus/gotm_pages.jsonl`; `work/source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0081.txt`.
- Paraphrase: After the Hairlock scene, Tattersail hears Kalam speak quietly; narration marks his accent as north Seven Cities and gives it a rounded, melodic quality.
- Details: accent marker; speaker Kalam; observer Tattersail / third-person narration.
- Evidence kind: narrative observation.
- Uncertainty: the page proves this scene's accent description, not necessarily how often later narration marks it.
- Open questions: check later Kalam scenes; compare other Seven Cities accent descriptions.

### lang-speech-002 - Moranth incomprehensible tongue

- Claim: Moranth warriors are described as speaking rarely, and when they speak among themselves their tongue is incomprehensible to Paran.
- Source: `gotm`, PDF page 112.
- Paths: `work/malazan_corpus/gotm_pages.jsonl`; `work/source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0112.txt`.
- Paraphrase: Paran reflects that the Moranth hardly speak and that their own language prevents him from keeping his information current.
- Details: language barrier; sparse Moranth speech; observer Paran.
- Evidence kind: limited character observation.
- Uncertainty: this proves Paran's incomprehension, not the absence of translators or bilingual Moranth elsewhere.
- Open questions: search later Moranth communication scenes; separate language facts from cultural silence/secrecy.

### lang-speech-003 - Daru tongue and accent detection

- Claim: Daru is a recognizable local tongue, and a careful listener can detect outsiders even when they speak it well.
- Source: `gotm`, PDF page 355.
- Paths: `work/malazan_corpus/gotm_pages.jsonl`; `work/source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0355.txt`.
- Paraphrase: Kruppe notices men speaking Daru well but detects an accent that does not belong.
- Details: local language; accent as infiltration clue; observer Kruppe.
- Evidence kind: character observation.
- Uncertainty: Kruppe is unusually perceptive, so this should not be generalized to every Daru speaker.
- Open questions: collect more Daru-language scenes; test whether Daru acts as a wider regional lingua franca.

### lang-speech-004 - "Old Emperor's language"

- Claim: Bridgeburner speech includes idiomatic strategic slang, such as "the old Emperor's language" for a ruthless Malazan political method.
- Source: `gotm`, PDF page 373.
- Paths: `work/malazan_corpus/gotm_pages.jsonl`; `work/source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0373.txt`.
- Paraphrase: Kalam frames Whiskeyjack and Dujek's assassin-contract plan as the sort of tactic associated with the old Emperor.
- Details: veteran/political idiom; speaker Kalam; observer Quick Ben / scene narration.
- Evidence kind: direct character statement.
- Uncertainty: idiom, not yet a formal doctrine term.
- Open questions: track other "old Emperor" speech markers; compare later Bridgeburner and Bonehunter slang.

### lang-speech-005 - Rhivi language and Daru mediation

- Claim: The Rhivi language is described as quick and lilting, and communication with Paran is mediated through Daru.
- Source: `gotm`, PDF page 496.
- Paths: `work/malazan_corpus/gotm_pages.jsonl`; `work/source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0496.txt`.
- Paraphrase: A young Rhivi girl speaks in her own language, while an older woman switches to Daru when addressing Paran.
- Details: Rhivi speech is quick and lilting; Daru is used for cross-cultural contact in the scene.
- Evidence kind: narrative observation plus mediated exchange.
- Uncertainty: does not prove all Rhivi speak Daru or that Daru is universally regional.
- Open questions: audit Memories of Ice Rhivi scenes; clarify Daru's contact-language role.

### lang-speech-006 - "Shaved knuckle in the hole"

- Claim: "Shaved knuckle in the hole" is explicitly explained as a cheating-gambler idiom for a hidden decisive advantage.
- Source: `dhg`, PDF page 41.
- Paths: `work/malazan_corpus/dhg_pages.jsonl`; `work/source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0041.txt`.
- Paraphrase: Fiddler explains the phrase to Crokus, using cheating at knuckles to describe Quick Ben as Kalam's concealed help.
- Details: Bridgeburner/Bonehunter veteran slang; speaker Fiddler; observer Crokus.
- Evidence kind: direct explanation by character.
- Uncertainty: later uses broaden the phrase and need their own gates.
- Open questions: track later uses for Quick Ben, Bottle, Tayschrenn and the Bonehunters.

### lang-speech-007 - First Empire script/language marker

- Claim: The language of the First Empire appears as visible arcane script on a body and should be treated as a recurring ancient-language marker.
- Source: `bh`, PDF page 77.
- Paths: `work/malazan_corpus/bh_pages.jsonl`; `work/source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0077.txt`.
- Paraphrase: Apsalar reads the script-like tattoos on an assassin as First Empire language and connects them to nearby ruins and the Nameless Ones.
- Details: script, tattoo, ritual/identity marker; observer Apsalar.
- Evidence kind: character observation and recognition.
- Uncertainty: this page supports visible script, not a full grammar or full historical language entry.
- Open questions: compare with spoken First Empire-language scenes in Memories of Ice and Reaper's Gale.

### lang-speech-008 - Marine hand-language

- Claim: The Malazan marines use a hand-language for silent communication in combat.
- Source: `tcg`, PDF page 1106.
- Paths: `work/malazan_corpus/tcg_pages.jsonl`; `work/source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1106.txt`.
- Paraphrase: Stormy uses marine hand-language to communicate a tactical plan to Gesler while climbing around the Spire.
- Details: silent tactical gesture code; speaker Stormy by gesture; observer Gesler / scene narration.
- Evidence kind: narrative observation.
- Uncertainty: proves the code exists, not its full vocabulary or universality across all units.
- Open questions: search earlier squad scenes for marine hand signals; distinguish formal sign code from improvised gestures.

## Validation Notes

- Count: 8 findings.
- `safeFromBook` values: all single book IDs.
- Source paths are local corpus/page-cache paths.
- Status remains `pending-parent-review`; these are candidates for parent audit, not integrated canon.
