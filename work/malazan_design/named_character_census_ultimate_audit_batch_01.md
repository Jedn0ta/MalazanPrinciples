# Named Character Census Ultimate Audit — Batch 01

Status: `closed and validated`, 2026-10-09. Internal, book-locked evidence audit.

## Scope

This batch adjudicates 21 high-risk one-word discovery labels whose lexical matches could not safely prove a character identity. It reads the discovered-book page neighbourhood rather than treating capitalization, an index occurrence or a bare string hit as evidence.

## Accepted identities

| Label | Disposition and minimum information | Direct anchor | Confidence |
| --- | --- | --- | --- |
| Abide | Named Forkrul Assail; addressed as Brother Abide. | [tcg p.202](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0202.txt) | high |
| Burnt | Named soldier in a list of legion members. | [hoc p.820](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0820.txt) | high |
| Flower | Named male Malayan ratter; appearance and behaviour are directly observed before the name is spoken. | [dhg p.842](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0842.txt), [dhg p.843](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0843.txt) | high |
| Jump | Named soldier in Balgrid's squad list. | [bh p.422](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0422.txt) | high |
| Last | Named member of the travelling group; speaks and is described as a large, diffident farmer with tools and equipment. Later-state meaning remains book-gated. | [dod p.38](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0038.txt), [dod p.373](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0373.txt), [dod p.376](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0376.txt) | high |
| Lock | Named new Hound of Shadow. | [tth p.14](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0014.txt) | high |
| Marble | Named Capustan sorcerer, self-styled the Malefic. | [moi p.553](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0553.txt) | high |
| Maybe | Named marine; roster and operational scene distinguish the name from ordinary uses of “maybe”. | [rg p.18](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0018.txt), [dod p.49](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0049.txt) | high |
| Placid | Named Forkrul Assail in the supplied book roster; no stronger scene information is asserted in this batch. | [tcg p.1303](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1303.txt) | medium |
| Ramp | Named soldier in a list of legion members. | [hoc p.820](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0820.txt) | high |
| Sad | Named squad mage in direct self-introduction. | [tcg p.159](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0159.txt) | high |
| Stump | Named Mott Irregular and High Marshal in direct speech. | [moi p.1096](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1096.txt) | high |

## Alias resolution

| Discovery label | Canonical identity | Direct anchor | Result |
| --- | --- | --- | --- |
| Ash | Dead Ash Tree | [hoc p.15](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0015.txt), [hoc p.16](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0016.txt) | `Ash` is not retained as a second person; the full named identity is added and the short label linked as an alias. |

## Rejected character identities

| Label | Contextual result | Direct anchor |
| --- | --- | --- |
| Cast | Ordinary verb/noun in the reviewed `tth` contexts, including a game-piece action; not a person. | [tth p.56](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0056.txt) |
| Crown | Named divination card/concept, not an independently named character. | [gotm p.108](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0108.txt) |
| Feral | Adjective in the reviewed `tth` contexts, not a name. | [tth p.65](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0065.txt) |
| Giants | Generic plural description, not a named collective or individual. | [moi p.255](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0255.txt) |
| Grasp | Ordinary verb in the reviewed `tth` contexts. | [tth p.62](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0062.txt) |
| Hunters | Anonymous role/group description, not a named collective. | [gotm p.189](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0189.txt) |
| Ox | An unnamed narrative-viewpoint animal; “ox” is its species/common label, not a personal name. | [tth p.203](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0203.txt) |
| Story | Lexical and place-name substring, including Deadman's Story; not a character. | [moi p.28](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0028.txt) |

## Batch result

- 21 labels adjudicated: 12 confirmed identities, one alias resolution with one restored full identity, and eight rejected character identities.
- Accepted named-character count changes from 1,450 to 1,442. This is a quality correction, not lost coverage.
- The census now has 1,599 ledger rows, 22 linked aliases, 15 named collectives, 120 rejected/non-character/anonymous-role/external-only records and zero unresolved alias cases.
- Importance tiers now contain 106 deep-audited, 235 major/recurring, 460 supporting/recurring and 641 incidental/mentioned identities.
- The batch is encoded in the generator and protected by a semantic golden-set check in the census validator.

## Adaptation boundary

No gameplay role, power, unit ability or visual invention is derived by this audit. The classifications above are book-evidence dispositions only.
