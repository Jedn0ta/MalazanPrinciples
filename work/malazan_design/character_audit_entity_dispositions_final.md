# Final Character-Queue Entity Disposition Audit

Status: internal, book-gated, source-audited disposition closure. This file resolves the six queue rows that are not independent book characters. It does not manufacture duplicate fifteen-field profiles for aliases, a non-canon prototype, or collectives. Canon facts remain separate from adaptation.

## Acceptance rule

A disposition is complete only when the row type, canonical destination, direct scene evidence, spoiler gate and misuse lock are explicit. Alias evidence proves name identity only in the cited context. Collective evidence proves a group route, not an interchangeable individual body, voice, knowledge state or death route.

## Lorn

- **Disposition:** `alias`; canonical target `adjunct_lorn`.
- **Direct anchors:** the woman identifies herself as Lorn while acting as Adjunct in [GotM p.22](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0022.txt); Tool addresses and answers Lorn inside that same imperial route in [GotM p.316](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0316.txt); the grave scene closes the named route in [GotM p.686](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0686.txt).
- **Confidence / gate:** direct scene identity; `gotm`.
- **Authority:** all character fields belong to [Adjunct Lorn's dossier](character_audit_major_cross_series_batch_12a.md#adjunct-lorn). This row must never create a second portrait, relationship graph, body or state route.
- **Adaptation boundary:** UI search may accept “Lorn,” but save data resolves to `adjunct_lorn`.

## Tavore

- **Disposition:** `alias`; canonical target `tavore_paran`.
- **Direct anchors:** the Paran-family context names Tavore in [GotM p.48](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0048.txt) and [GotM p.49](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0049.txt); later Adjunct evidence belongs to the same route, including [DHG p.558](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0558.txt) and the late gated state in [TCG p.2](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0002.txt).
- **Confidence / gate:** direct cross-book name route; earliest `gotm`, later facts retain their own gates.
- **Authority:** all character fields belong to [Tavore Paran's dossier](character_audit_major_cross_series_batch_02.md#tavore-paran). The short-name row is retrieval compatibility, not another person.
- **Adaptation boundary:** display-name shortening is permitted only as a label; it cannot fork knowledge, command or relationship state.

## Leoman

- **Disposition:** `alias`; canonical target `leoman_of_the_flails`.
- **Direct anchors:** the name is attached to the Whirlwind command route in [DHG p.174](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0174.txt), remains continuous in [HoC p.242](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0242.txt), and is later referenced under the same personal route in [TCG p.838](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0838.txt).
- **Confidence / gate:** direct cross-book identity route; earliest `dhg`; later state claims retain `hoc`/`dod`/`tcg` gates.
- **Authority:** all character fields belong to [Leoman of the Flails' dossier](character_audit_major_cross_series_batch_09b.md#leoman-of-the-flails). The shortened row cannot carry an independent death, allegiance or visual state.
- **Adaptation boundary:** search and dialogue labels may shorten the name; canonical identity remains one record.

## Quick Ben / Test Ben

- **Disposition:** `prototype`; canonical book target `quick_ben`.
- **Direct anchors:** Quick Ben's book identity is directly present in [GotM p.55](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0055.txt), [GotM p.379](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0379.txt) and [TCG p.143](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0143.txt). None of these establishes “Test Ben” as a second canonical person.
- **Confidence / gate:** direct evidence for Quick Ben; direct project provenance for the non-canon prototype disposition. Earliest canon gate `gotm`.
- **Authority:** all book-character fields belong to [Quick Ben's dossier](character_audit_major_cross_series_batch_02.md#quick-ben). “Test Ben” remains an explicitly non-canon implementation fixture.
- **Adaptation boundary:** test fixtures may exercise mechanics but must be hidden from lore UI, save-state identity, codex, relationship and spoiler systems.

## Adjunct's Army / Marines

- **Disposition:** `collective`; route to organization and military-unit authority, not a person.
- **Direct anchors:** the formation is framed as the Adjunct's army in [HoC p.251](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0251.txt), continues as an army route in [HoC p.550](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0550.txt), and the later Bonehunters label appears in the late force context at [TCG p.2](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0002.txt).
- **Confidence / gate:** direct formation-name evidence; `hoc` for the Adjunct-army state, later nomenclature gated to its cited books.
- **Authority:** use [organizations and military units](organizations_military_units_canon_bible.md) plus named-character dossiers. No single silhouette, face, voice, knowledge set, relationship graph or terminal state represents every marine.
- **Adaptation boundary:** a unit template may define shared kit or doctrine only where the organization evidence supports it; individual variance and dated rosters remain mandatory.

## Hounds of Shadow

- **Disposition:** `collective`; route to named supernatural collective/species authority, never one composite character.
- **Direct anchors:** the collective name is explicit in [GotM p.130](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0130.txt) and [GotM p.466](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0466.txt); a late collective state is separately gated by [TtH p.1374](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1374.txt) and [TtH p.1439](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1439.txt).
- **Confidence / gate:** direct collective attestation; earliest `gotm`, later composition and state remain `tth`-gated.
- **Authority:** use the relevant supernatural ecology, Shadow and organization dossiers; named Hounds require individual records when the text distinguishes them. Collective occurrence does not license one body, voice, knowledge route or shared fate.
- **Adaptation boundary:** encounter logic may reference a Hound family/collective, but named individuals and book-state membership must resolve separately.

## Closure result

All six non-character rows have an explicit source-supported destination and misuse lock: three aliases, one non-canon prototype and two collectives. They are complete as dispositions, not as character dossiers. This preserves the 121-row queue history without inflating the roster with duplicate or composite people.
