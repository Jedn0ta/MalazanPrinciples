# Batch 01 - Languages, Scripts, Titles, Speech Registers

Status: `pending-parent-review`

Scope: book-source retrieval only. No game dialogue, no canon integration, no edits to shared bible/evidence/taskboard.

## Findings

1. **Napan name/title gloss for Laseen**
   - Claim: Laseen is explicitly glossed in-scene as a Napan word meaning Thronemaster, and Ganoes Paran understands it because his tutor is Napan.
   - Source: `gotm`, PDF page 6; `work/malazan_corpus/gotm_pages.jsonl`; page cache `work/source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0006.txt`.
   - Details: Direct language gloss and name/title semantics. This supports a cautious note that Napan can be learned by non-Napan elites and that Laseen's chosen name has a political meaning.
   - Speaker/observer: Ganoes Paran supplies the gloss in response to Bridgeburner conversation.
   - Type: observation.
   - Uncertainty: Establishes this name only, not a wider Napan lexicon.
   - Safe from: `gotm`.

2. **Seven Cities accent in Malazan speech**
   - Claim: Kalam's speech can be recognized as Malazan spoken with a harsh Seven Cities accent.
   - Source: `gotm`, PDF page 54; `work/malazan_corpus/gotm_pages.jsonl`; page cache `work/source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0054.txt`.
   - Details: Accent marker attached to speech in a common language; useful for distinguishing accent from separate language.
   - Speaker/observer: Kalam speaks; Tattersail's scene/narration marks the accent.
   - Type: observation.
   - Uncertainty: Do not generalize to all Seven Cities speakers without more evidence.
   - Safe from: `gotm`.

3. **Unfamiliar glyphs reminiscent of Seven Cities script**
   - Claim: Deck imagery can contain glyphs in an unfamiliar language that Tattersail associates with Seven Cities script without being able to read confidently.
   - Source: `gotm`, PDF page 143; `work/malazan_corpus/gotm_pages.jsonl`; page cache `work/source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0143.txt`.
   - Details: Script/glyph evidence; partial recognition; the writing's message is explicitly not intended for Tattersail.
   - Speaker/observer: Tattersail observes the Mason card.
   - Type: observation.
   - Uncertainty: The exact language is unidentified.
   - Safe from: `gotm`.

4. **Ancient spell-language in Darujhistan**
   - Claim: A Tiste Andii assassin's spell is described as being spoken in a language older than the Darujhistan belfry and temple and unheard in that land for millennia.
   - Source: `gotm`, PDF page 184; `work/malazan_corpus/gotm_pages.jsonl`; page cache `work/source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0184.txt`.
   - Details: Ancient spoken magical language; the narration links language age and local absence.
   - Speaker/observer: Unnamed rooftop hunter/assassin; observed through Crokus's chase scene and narration.
   - Type: observation.
   - Uncertainty: Exact language is unnamed; likely Andii-associated but not proved by this page alone.
   - Safe from: `gotm`.

5. **Tiste Andii native tongue**
   - Claim: The Tiste Andii hunters in Darujhistan can switch into their native tongue when speaking privately among themselves.
   - Source: `gotm`, PDF page 189; `work/malazan_corpus/gotm_pages.jsonl`; page cache `work/source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0189.txt`.
   - Details: In-group native speech; useful distinction from local/common speech and from spell-language.
   - Speaker/observer: Unnamed Tiste Andii hunters; external narration.
   - Type: observation.
   - Uncertainty: The native tongue is not named on this page.
   - Safe from: `gotm`.

6. **Ancient Teblor glyphs and tribal sign distinction**
   - Claim: Ancient Teblor writing in a cave is partly intelligible to Karsa and Delum, but its style and vocabulary point to an older, more complex form of Teblor.
   - Source: `hoc`, PDF page 58; `work/malazan_corpus/hoc_pages.jsonl`; page cache `work/source_cache/malazan_text_pages/malazan_4_house_of_chains/p0058.txt`.
   - Details: Carved glyphs, Bloodsign distinction, and partial reading competence. Delum says the Bloodsign is neither Rathyd nor Sunyd; Karsa recognizes the words beneath as Teblor.
   - Speaker/observer: Delum Thord and Karsa Orlong.
   - Type: observation.
   - Uncertainty: This page starts the reading; page 62 carries more interpretation.
   - Safe from: `hoc`.

7. **Bairoth's interpretation of older Teblor complexity**
   - Claim: Bairoth interprets the cave inscription as evidence that the Teblor language was once more complex than its present form.
   - Source: `hoc`, PDF page 62; `work/malazan_corpus/hoc_pages.jsonl`; page cache `work/source_cache/malazan_text_pages/malazan_4_house_of_chains/p0062.txt`.
   - Details: Character-level historical linguistics: semantic drift, partial translation, old tribal names, and a claim of past sophistication.
   - Speaker/observer: Bairoth Gild, using Delum's reading, addressed to Karsa.
   - Type: opinion.
   - Uncertainty: This is Bairoth's analysis, not a neutral narrator lock.
   - Safe from: `hoc`.

8. **Letherii titles and administrative vocabulary**
   - Claim: Letherii institutional titles are explicitly glossed: Acquitor, Atri-Preda, Ceda, Finadd, Preda, Sentinel, and King's Leave all have defined social or military meanings.
   - Source: `mt`, PDF page 1279; `work/malazan_corpus/mt_pages.jsonl`; page cache `work/source_cache/malazan_text_pages/malazan_5_midnight_tides/p1279.txt`.
   - Details: Titulature and institutional vocabulary. Useful for keeping Letherii offices distinct from generic captain/commander/mage labels.
   - Speaker/observer: Glossary source; scene usage still needs separate checks for tone and address.
   - Type: observation.
   - Uncertainty: Glossary definitions are clear, but direct-address register requires scene-level follow-up.
   - Safe from: `mt`.

## Open Questions

- Does later canon name the Tiste Andii native tongue or distinguish it from spell-language?
- Do later books preserve or complicate the Napan gloss of Laseen?
- Are Seven Cities accent markers repeated for Kalam or other characters after initial introduction?
- Can the Deck/Mason glyphs be tied to a named script through later source pages?
- Should Letherii titles be split into direct address, rank, legal status, and glossary-only labels after scene checks?
