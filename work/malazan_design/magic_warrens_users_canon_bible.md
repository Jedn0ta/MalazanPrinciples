# Magic, Warrens And Users Bible - Canon First

Canon-facing guide for warrens, elder warrens, Holds, mortal access, known users and RPG-safe adaptation.

Canon phase status, 2026-10-07: bounded world-reference scope closed for the ten supplied books. Book evidence, scene context and sensory descriptions are retained as authority; canonical unknowns remain unknown. All HRA / ADAPTACE sections, including proposed spells, meters and buildable artifacts, are historical drafts and remain frozen. Full character audits follow the world-reference phase; citing a character's particular working does not complete that character's profile.

Purpose:

- keep Malazan magic from becoming generic mana/spell schools
- separate book facts from game mechanics
- define what Test Ben/Quick Ben-style prototype magic may do
- preserve the difference between Warren, Elder Warren, Hold, Realm, Deck role, divine power and Azath
- track which characters can use what, and where the evidence comes from

Rule:

- Above the separator is book/canon material and cautious synthesis.
- Below the separator is game adaptation.
- If a warren is only glossary/OCR-supported, mark it for audit.
- If a character uses a warren in one scene, do not infer full mastery.
- Quick Ben is an exception, not the baseline for all mages.

Confidence:

- `explicit`: directly named/described in the books.
- `supported`: strongly supported by repeated context, but exact limits may be partial.
- `inferred`: cautious synthesis; needs deeper audit before final lock.
- `needs-audit`: known or likely, but not enough checked context yet.

Book IDs:

- `gotm`: Gardens of the Moon
- `dhg`: Deadhouse Gates
- `moi`: Memories of Ice
- `hoc`: House of Chains
- `mt`: Midnight Tides
- `bh`: The Bonehunters
- `rg`: Reaper's Gale
- `tth`: Toll the Hounds
- `dod`: Dust of Dreams
- `tcg`: The Crippled God

## Core Magic Model

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: battlefield cadre sorcery, Thyr, Mockra, Kurald Galain, Tellann/Starvald convergence around Raest.
- `dhg`: Meanas/Rashan relation to Kurald Emurlahn; Imperial Warren travel; Kulp limitations.
- `moi`: Quick Ben uses many paths; Hood's Warren, D'riss, Sere, Tennes/Burn.
- `bh`: widespread warren trouble, Mockra/Meanas/Denul/Ruse/Rashan/Imperial Warren examples.
- `mt`, `rg`, `dod`: Holds/Tiles/Cedance and older/Letherii systems.

What the books establish:

- Magic is not a neutral energy meter.
- A warren can be path, realm, source, flavor, wound, battlefield route or metaphysical pressure.
- Mortal mages usually have limited access and particular affinities.
- Warrens can be poisoned, wounded, unstable or contested.
- Older systems exist: Holds, Tiles/Cedance, Elder Warrens and Azath systems.
- Divine roles and warrens overlap but are not identical.
- A mage opening a warren can expose self and companions to attention, danger, wrong geography or hostile forces.
- Warrens can be used for attack, illusion, healing, travel, concealment, pressure, divination-like sensing and rituals.

Do not contradict:

- Do not treat all spellcasting as learnable by anyone with enough levels.
- Do not let every mage access every warren.
- Do not treat Elder Warrens as stronger versions of normal schools.
- Do not treat divine or Deck powers as normal spells.
- Do not make healing automatic resurrection.
- Do not let combat magic be consequence-free.

---

HRA / ADAPTACE

Every caster should define:

- `access`: warrens actually available
- `depth`: touch, working, battle, ritual, realm-entry
- `control`: shaping without backlash
- `masking`: hiding signature
- `resistance`: resisting foreign warrens
- `cost`: fatigue, wound, attention, moral debt, divine notice
- `eraState`: whether the warren is stable, poisoned, fragmented or contested

Use four meters:

- `Strain`: what casting costs the body/mind
- `Attention`: who notices
- `Fray`: how much reality/local terrain is damaged
- `Convergence`: how much the mission attracts powers

## Mortal Warrens / Paths

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `moi` glossary lists paths accessible to mortals; OCR is noisy, so names need book-by-book validation.
- `dhg`: Kulp identifies human-accessible options while trapped by limitations.
- `bh`: multiple warrens are invoked directly in ritual or combat.
- `mt`: characters discuss mortal warrens including Mockra, Meanas, Thyr, Rashan, Ruse, Tennes and Hood.

What the books establish:

- Mortal-accessible warrens include Denul, D'riss, Hood's Path/Warren, Meanas, Mockra, Rashan, Ruse, Sere/Serc-related sky path, Telas, Tennes, Thyr and others.
- Some are branches/children/shadows of Elder realities rather than independent equal realms.
- A list of names is not enough; each path has different relationship to realm, god, elder source and user.

Unknowns / audit notes:

- OCR sometimes renders names oddly; confirm spelling and glossary form before final data lock.
- Some names appear in glossary but need narrative-scene support before combat mechanics.

---

HRA / ADAPTACE

Treat each mortal warren as:

```json
{
  "name": "Meanas",
  "accessType": "mortal_path",
  "elderRelation": "Kurald Emurlahn child/branch relationship needs era context",
  "combatUse": ["illusion", "concealment"],
  "nonCombatUse": ["infiltration", "misdirection"],
  "risks": ["shadow attention", "dispelling", "realm instability"]
}
```

## Mockra

KNIHY / KANON

Mockra works through mind and perception, but its observed uses include protection, camouflage and damaging assault as well as suggestion. The effects below belong to specific scenes and users, not a universal spell list. Source numbers are local extracted PDF indices. Later-book details are author-facing and retain their individual book gates.

### Observed uses and attributed explanations

| Context | Book evidence | Limit of the inference |
| --- | --- | --- |
| Calot at Pale | [GOTM 74](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0074.txt), [GOTM 75](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0075.txt): he draws Mockra and bolsters Tattersail's failing parries, protecting her at his own expense. | Supports defensive assistance. Nearby blue fire, golden flames and the fire that kills him are not a Mockra colour chart. |
| Corlo teaching Seren | [MT 1024](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1024.txt), [MT 1025](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1025.txt), [MT 1026](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1026.txt), [MT 1027](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1027.txt): he names mental manipulation, uses a river analogy and describes exploiting dispositions so fear and bodily reaction reinforce belief. | This is Corlo's explanation, not literal water inside a mind or proof that every frightened crowd is under a mage's spell. |
| Memories and response | [MT 1028](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1028.txt), [MT 1030](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1030.txt): Corlo distinguishes making memories inaccessible from changing the response to them. He warns about residual bodily reactions, distress and personality change, and attributes the beginning of the process to Seren's own talent. | Not harmless memory deletion or a guaranteed instant cure for trauma. Keep his opinions attributed; they are not clinical authority or universal laws of psychology. |
| Passive influence and defence | [BH 1338](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1338.txt): Saygen senses Banaschar's Mockra and compares it with his own invested items; disinterest, fugue and confusion are named. He considers awareness sufficient against that passive trap. [BH 1415](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1415.txt): Widdershins actively deflects confusion/panic attacks and is weakening. | Recognizing one subtle trap does not grant immunity to all mental assault. Saygen's natural-talent observation does not give every ordinary soldier trained warren casting. |
| Squad camouflage | [RG 743](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0743.txt): certain Mockra rituals are standardized among marine squad mages, affecting camouflage, sound and scent. [RG 831](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0831.txt): Beak covers Faradan's open approach and uses a spat-on stone to hold the working while turning to other magic. | Meanas does not have exclusive ownership of concealment. Beak's method does not establish an unlimited permanent concealment item. |
| Direct attack | [RG 1028](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1028.txt), [RG 1029](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1029.txt): after a sharper's physical blast, Bottle's Mockra stuns the Kenryll'ah during withdrawal. [RG 1524](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1524.txt), [RG 1527](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1527.txt): Seren's explicitly named Mockra assaults stagger Clip; blood comes from his nose, mouth and ears. | Mockra is not restricted to morale damage. Separate physical munition injury from the magical stun; exact damage, duration and saving throws are unspecified. |
| Costs and communication | [TTH 60](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0060.txt): Bluepearl complains of the burden of Mockra. [DOD 407](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0407.txt), [DOD 408](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0408.txt): Bottle recognizes Quick Ben in a mental exchange and anticipates headaches. | Supports later communication and strain, not an always-on free squad radio or early Test Ben access. |

### Visual and sensory direction

Early Calot scenes specify protection and spoken workings, but not a signature projectile, geometry or colour. In later scenes a target may overlook someone, become confused, recoil, stagger or bleed. A visible consequence does not require a visible beam.

Corlo's water and shadow analogies describe influence; they are not literal environmental effects. Beak's grey Mockra candle ([RG 749](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0749.txt)) belongs to his personal way of apprehending magic, not a global VFX palette. Purple highlights and confusion icons below are game notation only.

### The voice and the combined working

The voice Seren hears calls itself Mockra and speaks of internal language, semantics and inference ([RG 794](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0794.txt), [RG 795](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0795.txt)). Keep that encounter distinct from a general claim that each warren is a conscious god. Eloth identifies associations with Meanas, Mockra and Thyr in [BH 92](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0092.txt); Cotillion identifies Eloth as Mockra and asks about a voice heard in mortal realms in [TCG 33](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0033.txt). Reading these together supplies later context, not a TCG passage explicitly naming Seren. This linkage belongs behind the TCG gate.

A concrete Meanas/Mockra combination appears in [BH 1263](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1263.txt), [BH 1264](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1264.txt): a false broken throne is sustained by an entrance-triggered illusion, with Mockra easing visitors' scepticism. Its strands are invisible; the apparent fragments shimmer and blur when the deception ends. Shadowthrone's exceptional craftsmanship does not make this a novice two-spell recipe.

---

HRA / ADAPTACE

All action names, targeting rules and status durations are proposed mechanics. Existing False Certainty, Panic Thread, Reaction Break and Fugue Mark represent different applications, not four canonically named spells. A fugue mark should exist in tactical UI, not necessarily as a visible mark on the victim.

Additional sourced directions:

- Guard Support: briefly assist one ally's magical defence, based on Calot; no universal immunity or physical wall.
- Sensory Veil: an RG-gated concealment profile affecting selected observers and perception channels. It does not delete footprints, remove real scent from the world or stop projectiles.
- Mind Shock: an RG-gated assault that can stagger a susceptible target. Do not give every caster Seren's potency or assume demons are immune.
- Mental communication and memory work need separate noncombat rules. Neither is automatically learned by every Mockra caster.

For resistance, distinguish recognizing a passive suggestion, actively countering a spell, an already-alert observer and caster exhaustion. Fixed resistance scores are adaptation. Do not deliberately misregister the player's clicks: show a threatened action or confirmation, and make any forced action legible.

Useful cross-system combination: an ally pins a target's attention, Mockra disrupts its response, a sapper places or throws physical munition, then another ally extracts the sapper. It is a game combination; the books supply component possibilities, not turn bonuses. Test Ben remains Imperial-only.

## Meanas

KNIHY / KANON

Meanas is associated with shadow, illusion and deception, but also with passage through a warren. Distinguish ordinary concealment, user-specific skill and externally powered feats.

### Passage, scale and relationships

[DHG 401](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0401.txt) and [DHG 402](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0402.txt) show Kulp seeking a route for Silanda while his body remains aboard. He regards taking a few companions through his warren as difficult but manageable. The whole ship and its water-bound route create a different problem. His account of elemental route consistency belongs to this context; it is not a fully enumerated law without exceptions.

Kulp opens a small tear with words of High Meanas in the wake of an undead dragon. The ship and water force it wider ([DHG 404](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0404.txt)). His attempt to make an illusory repair hold is failing until the dragon, then other powers, act through him ([DHG 406](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0406.txt), [DHG 407](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0407.txt)). The closure works, at severe cost. Neither a ban on Meanas travel nor routine reality editing by a lone cadre mage matches this scene.

Different speakers frame the warren's relationships differently. Hentos Ilm describes the mortal branch of Kurald Emurlahn in [DHG 346](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0346.txt); Corlo calls Meanas a child of Thyr and explains shadow travel and perceptual kinship with Mockra in [MT 1025](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1025.txt). Preserve speaker and book context rather than reducing these descriptions to one exclusive parent or equating Meanas with the whole Elder realm.

### Bottle's cover and its limits

In [BH 419](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0419.txt), Bottle expects a competent mage could dispel his cover. Working Meanas takes the concentration he would otherwise use for spirit magic. The resulting mist is threaded with inky darkness and spreads among rubble; the concealed soldiers can still see ([BH 424](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0424.txt)).

The scene distinguishes one- or two-sided illusions from a master's all-direction construct, with convincing movement, shadow and simulated dust. Bottle says he is not at that level; Balgrid provides his comparison ([BH 425](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0425.txt)). Directional appearance and audience therefore matter. Do not render all Meanas as ordinary smoke that equally blinds everyone.

When Bottle switches to spirit work to calm wasps, he drops the concealment and exposes the sappers, then restores it ([BH 429](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0429.txt)). This is a concrete trade-off for his working, not proof that every mage can maintain only one effect.

In [BH 480](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0480.txt), Meanas enlarges the apparent smoke of Ebron's attack and compounds panic. Ebron's burning/poisoning effect is not thereby reclassified as Meanas damage.

### Visual and sensory direction

- [DHG 402](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0402.txt): Kulp experiences thick air and shadows with a ground-glass texture inside the realm. This is not a texture that must appear on every ordinary-world illusion.
- [DHG 404](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0404.txt), [DHG 406](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0406.txt): an actual tear, rushing water and a wavering, stitching closure belong to the exceptional ship passage.
- [DHG 407](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0407.txt): Stormy's report of blue fire concerns Kulp under external power. It is not the default colour of Meanas.
- [BH 424](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0424.txt): the red breach in a swirling wall is explicitly Bottle's internal visualization. The public effect is mist and darkness, not a giant red gate.
- [BH 425](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0425.txt): moving shadows and apparent dust can be part of sophisticated illusion, but are skill-specific.
- [BH 1263](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1263.txt) and [BH 1264](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1264.txt): shimmering edges accompany the end of the combined throne deception; its trigger strands are invisible.

---

HRA / ADAPTACE

False Edge and Decoy Tile may alter an observer's perceived cover or target without adding a physical collider. Hidden Step is a proposed short concealed movement action, not a canon claim that Meanas cannot transport travellers. Keep actual warren travel as a separate, source-audited route mechanic.

Mist Cover should support a direction of deception, an audience and a concentration state. Its allowed angles, radius, duration and interruption cost are game rules; Bottle supplies the qualitative basis. Physical visibility, perceived visibility and projectile collision must not share one boolean.

Suggested tactical sequence: a Meanas caster screens a sapper's approach; the sapper places a charge; a Mockra caster delays a guard's recognition; a fighter occupies the guard while the sapper leaves. Shared attention and interruption provide counterplay. Shadowthrone's combined working supports compatibility, not a fixed damage multiplier or a promise that any two novices can reproduce it.

Open work for both warrens: remaining unnamed workings, the full range of advanced users, historical relations with Thyr/Rashan and Elder powers, consent and consequences of mental intrusion, and exact otataral interactions. No final canon lock or runtime implementation is claimed.

## Rashan

KNIHY / KANON

Confidence: bounded `scene-audited` observations and attributed accounts; no complete taxonomy lock. Links use extracted PDF pages. Each later scene retains its own book boundary.

### Names And Relationships

In [GotM130](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0130.txt), Tattersail calls Rashan an accessible warren of Shadow and illusions; Quick Ben describes it as a false representation and professes uncertainty about its origin. His explanation continues on [131](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0131.txt). This is a conversation, not proof that Rashan has no real effects. In [DHG346](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0346.txt), Hentos Ilm calls Kulp's Meanas Rashan the mortal-accessible branch of Kurald Emurlahn; Kulp questions the account. Preserve the compound terminology instead of silently replacing every occurrence with a modernized single name.

Cotillion calls Meanas Rashan's sister warren in [HoC368](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0368.txt). L'oric cites scholarly treatments of Rashan, Thyr and Meanas as a related triad; Heboric discusses overlapping human access to Darkness and Shadow, explicitly allowing a more complex relationship ([HoC454](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0454.txt), [455](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0455.txt), [456](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0456.txt)). Corlo later describes Meanas as a child of Thyr ([MT1025](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1025.txt)). These accounts do not justify one exclusive, uncontested parentage diagram.

The in-world epigraph attributed to Untural distinguishes Rashan's perceived darkness from the absolute darkness of Kurald Galain ([HoC490](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0490.txt)). It is valuable evidence of magical theory in the setting, not an omniscient technical specification.

### Cult And Shadow Dance

Heboric recalls a cult predating the reoccupied Shadow throne, and interprets its schism after the new rulers' ascent. His knowledge of the details is explicitly incomplete ([HoC323](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0323.txt)). Cult membership, warren use and allegiance to Shadowthrone are therefore different facts.

Lostara's recollection describes strenuous bodily training and an audience watching the dancers' shadows, not their bodies. Her shadow can seem contrary to the intended rhythm ([HoC364](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0364.txt), [365](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0365.txt)). Cotillion explains a martial, assassination-related purpose that the temple tradition had lost ([369](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0369.txt)). When Pearl subsequently notices sorcery, Lostara offers dance sequences that occasionally evoke Rashan as her explanation ([371](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0371.txt)). Because this follows Cotillion's visit, the exchange does not independently prove that dancing caused the residue Pearl detected. Her rejection of religious allegiance is explicit; a universal faith requirement is not.

### Observed Travel And Sensory Detail

| Book and scene | Observed or attributed fact | Boundary |
| --- | --- | --- |
| [BH1465](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1465.txt) | Assassins use light-stealing paths of Rashan; a pursuing figure enters their trail amid a separately described flow of shadows. | The exceptional pursuer's speed and killing are not baseline capabilities of every Rashan user. |
| [BH1466](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1466.txt) | Pearl intends to use Mockra, then Rashan, then the Imperial Warren; nothing answers him. | A planned, failed escape is not a successful demonstration of that sequence. |
| [RG829](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0829.txt) | Beak describes deep blue candles and foamy corruption when explaining the Edur's power. | This is his interpretive perception, not public blue fire or proof that every Edur working is identical to mortal Rashan. |
| [DoD764](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0764.txt) | Withal recalls a mounted journey through a realm Sandalath calls Rashan: frightening darkness, oppressive monotony and then instability; she calls the problem Chaos and inclusions. | Supports travel with companions and horses in that scene. Naming and diagnosis are Sandalath's; it does not mean every route is permanently corrupted. |

Visual facts include light being taken away, disturbing darkness and shadows behaving unusually in specific contexts. No single coloured aura, standard portal silhouette or universal visible mist is established by these scenes. Distinguish what an ordinary witness sees, what a practitioner senses and what a narrator recalls.

Open audit: remaining users and unnamed workings, later cosmological reconciliation, variable access and the histories of individual temples. Do not merge the mortal path, an Elder realm and a cult into one entity.

---

HRA / ADAPTACE

Combat roles:

- darkness path
- assassin reposition
- sight suppression
- enemy detection penalty
- risky movement through unstable shadow

## Denul

KNIHY / KANON

Confidence: bounded `scene-audited` Denul dossier. The literal Denul/High Denul packet was searched across all ten supplied books and the capability-defining scenes below were read in context. Page numbers are extracted PDF indices, not printed pagination. Later rows are author-facing research, not early-game tooltip text.

### Capability, context and limits

| Book / source | What the passage supports | Boundary |
| --- | --- | --- |
| `gotm` [152](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0152.txt), [153](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0153.txt) | Mallet accelerates wounds already closing after another intervention. He describes bodily and mental injury as interconnected; shock needs attention as well as healed flesh. | He did not perform the preceding restoration himself. Severed connections and unknown past trauma make further treatment risky; this does not prove that Denul cannot affect psychological injury. |
| `dhg` [195](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0195.txt) | Heboric says a High Denul healer could remove Felisin's bloodfly scars. | An assurance about capability, not an observed scar-removal procedure. High Denul is named by this book, not only in MoI. |
| `moi` [311](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0311.txt), [312](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0312.txt), [313](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0313.txt) | Grey Swords draw on their Destriant's High Denul. Karnadas suffers headache, tremor and exhaustion; he expects days of recovery. | Distributed access belongs to this Destriant context. The hollow, ash-coated feeling of his warren is his perception, not a universal visible Denul texture. |
| `moi` [613](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0613.txt), [614](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0614.txt) | Bleeding control, surgery and magical aid work together amid overwhelming casualties. Karnadas is destroyed under demands in the poisoned-warren crisis. | Neither literal transfer of a patient's wounds nor a normal fixed casting cost is established. |
| `moi` [833](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0833.txt) | Brood heals Rath'Burn's broken bones, swelling and bruises. K'rul says the contamination was temporarily pushed back from this place. | Observed repair, but not evidence that Brood is intrinsically immune to poisoned warrens. |
| `bh` [764](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0764.txt), [765](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0765.txt) | L'oric explicitly lacks High Denul, but offers cleaning, sealing and protection from infection. A livid scar remains after treatment; the prognosis is uncertain. | Wound closure does not replace lost blood or demonstrate a universal poison cure. |
| `bh` [530](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0530.txt), [637](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0637.txt), [975](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0975.txt) | Characters discuss restoring a damaged hand, dispute treatment of poisoned dead flesh, and consider regenerating a lost eye and forearm. Keneb describes High Denul as increasingly rare in the Empire. | These are proposals or attributed judgments, not three demonstrated cures. The poisoned-flesh dispute does not support an absolute ban on regeneration. |
| `tth` [864](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0864.txt) | A cutter uses ordinary Denul to partly knit tissue and control bleeding, then uses needle and gut. The patient remains badly impaired. | Denul and surgery complement each other; magical aid does not imply instant fitness. |
| `dod` [553](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0553.txt) | A ward has at least two hundred fever-stricken soldiers. A cutter reports the last Denul healer collapsed from exhaustion; ordinary hydration care continues. | Strong evidence for capacity limits in this outbreak, not a numerical universal healer-to-patient ratio. |

Prepared medicine is a separate access path: in `tth` [1116](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1116.txt), Trygalle's Quell distinguishes carrying High Denul preparations from being a Denul practitioner. Carrying a remedy does not grant independent casting.

Character capability must remain time-aware. `tth` [61](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0061.txt) requests High Denul from Mallet; [662](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0662.txt) explicitly describes him summoning it. This later evidence does not automatically unlock early-prototype skills. His complete character progression remains deferred to the character audit.

### Visual and sensory evidence

- `gotm` [538](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0538.txt): Mallet examines Coll's wound and its contaminated dressing, uses a small blade, then puts his hand on the chest and closes his eyes. Practical examination and contact are visible; a mandatory coloured beam is not described.
- `hoc` [956](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0956.txt): Osric crouches beside L'oric with a sorcerous Denul glow around him and recommends slow healing. Glow is explicit here; its colour, particle pattern, symbols and timing are unspecified.
- `bh` [764-765](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0764.txt): hands settle on the chest, and the wound becomes a livid scar. The result itself is an important visual cue, not necessarily an aura.
- The former VFX anchors GotM123 and MoI624 were unsuitable for their claimed details. Use the linked scenes above. Neither universal invisibility nor universal gold/green light is established.

Closure boundary: unlabelled healing cannot be assigned to Denul without textual support. Differences between individual practitioners belong to later character audits, while Soliel, Shedenul, Hood-linked practice and mundane medicine remain distinct channels in the medicine/death bible. The all-book literal-name packet contains irrelevant substring hits such as `Shedenul`; those are deliberately not promoted into Denul evidence. These limits are canon safeguards, not permission to invent a missing universal rule.

---

HRA / ADAPTACE

All seven catalogue names below are design labels, not a canonical list of named spells. Numeric costs, cooldowns, range and recovery clocks remain game decisions.

| Proposed action | Book support and adaptation boundary |
| --- | --- |
| Stabilize | Wound care and bleeding control support the role; a stopped death timer is a mechanic, not Mallet resurrecting Paran. |
| Clean And Seal | L'oric supports closure and infection treatment. Do not bundle universal detoxification, blood replacement or guaranteed survival. |
| Pain Quiet | A separate pain-suppression button remains a proposal; do not claim the reviewed Denul scenes name this spell. |
| Healer Transfer | Retain the technical ID for compatibility, but represent treatment effort and strain, not literal relocation of wounds. A less misleading display name is Healing Exertion. |
| Restore Function | Specialist restoration with case-specific limits. Severe injury is not automatically incurable, and success is not universal. |
| Scar Work | Inspired by Heboric's assurance; treatment time and visual transformation are authored gameplay, not an observed DHG procedure. |
| Life Hold | A proposed emergency stabilization window for a living patient, not canonical resurrection or a named spell. |

Animation proposal: brief hand-to-wound contact, restrained closure pixels and a persistent injury/scar state where appropriate. Warm colour and a two-pulse rhythm are readability choices, not canon. An optional glow must not erase wounds or imply instant recovery. Keep later scene details gated to their source book. Ordinary casters do not gain Denul just because the UI offers a healing action.

## D'riss

KNIHY / KANON

Confidence: bounded `scene-audited` workings and attributed statements. The page numbers below are extracted PDF indices, not printed page numbers. Later rows contain later-book knowledge and are not an early-character spell list.

### Name And Religious Context

D'riss is named the Path of Stone both in a working and in the MoI glossary. It also has priestly affiliations: Rallick identifies Mammot as a High Priest of D'riss and a member of the T'orrud Cabal. These attestations do not establish that priest, mage and High Priest are interchangeable ranks or that every practitioner belongs to one temple hierarchy. [GotM 635](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0635.txt), [MoI 734](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0734.txt), [1161](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1161.txt).

Source-quality warning: the supplied extracted Raraku passage calls Keluger a Septime priest of D'riss and attaches the epithet Worm of Autumn, whereas the supplied glossary assigns that epithet to D'rek. Preserve this unresolved textual discrepancy; do not infer D'riss = D'rek, add the epithet to the warren, or silently correct the reference text. This check compares extracted passages, not independent editions or rendered PDF glyphs. [MoI 337](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0337.txt), [1163](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1163.txt).

Kulp lists D'riss among human-accessible alternatives when considering escape from the flooded Elder realm. This is his assessment of possible means, not a D'riss passage he performs. [DHG 401](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0401.txt).

### Passage Through Masonry

Quick Ben closes Hood's warren before opening D'riss. With his hands against the cool wall he enters the masonry, follows its course through the house, observes the central room and eventually steps out, brushing gritty dust from his clothes. Talamandas's protection against the poison is part of this particular expedition; it must not disappear from an account of how this use was possible. [MoI 734](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0734.txt), [735](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0735.txt).

| Feature | What this scene supplies | Limit on interpretation |
| --- | --- | --- |
| Contact and movement | Hands on stone, entering the wall, moving along it and emerging into the room | It is traversal, not a hole visibly blasted through the wall or free movement through any substance |
| Material resistance | Stone resists about as much as water; mortar tugs more stubbornly | Different materials matter within the same structure; no numerical speed or universal passability follows |
| Geometry | Thin walls force him to move sideways | Wall thickness is a real spatial constraint in this instance, not an arbitrary cosmetic feature |
| Sight | Rooms are grainy and grey, furniture indistinct, living flesh bright | This is Quick Ben's perception from within the working, not necessarily a public glow on every living person |
| Sound and exit trace | Speech arrives muted and brittle through the stone; grit remains on his tunic and rain-cape | These details do not establish a permanent detectable aura or a characteristic spell sound for every D'riss working |

Quick Ben recalls a mason's aphorism about stone and blood and thinks of being in the Sleeping Goddess's flesh. Later he rejects a route under blood-soaked cobbles and chooses Sere. Keep this material and religious context without converting it into a universal blood hazard rule or equating all D'riss uses with Tennes. [MoI 734](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0734.txt), [752](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0752.txt).

### Reported And Uncertain Uses

| Book and context | Evidence | What remains unproven |
| --- | --- | --- |
| DHG, petrified wood at the ruined sea wall | After Crokus describes slow mineralization, a reply states that a High Mage of D'riss could do it almost instantly. The wood is observed; no mage performs the transformation here. [603](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0603.txt) | The age and cause of this particular petrification are not settled by the remark. It does not demonstrate petrifying a living enemy, reversing petrification or a novice ability |
| BH, Pearl reports Leoman's escape | Pearl tells Blistig that Leoman escaped into D'riss under the Queen of Dreams' protection. [494](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0494.txt), [495](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0495.txt) | This exchange shows neither the gate nor Leoman casting it. It does not grant him personal warren access or establish the complete relation between the Queen and D'riss |
| BH, body within an uprooted tree | Karsa identifies a Jaghut and describes flesh becoming wood. Samar Dev examines the hollow chest and wood-grown bones, then explicitly suspects D'riss. Boatfinder estimates the tree's age and recent fall. [874](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0874.txt), [875](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0875.txt) | The identification of the magic is tentative. The original caster, procedure, exact duration and the prisoner's surviving awareness are not demonstrated in the encounter |

The tree scene's blackened, wrinkled flesh, stretched limbs, roots and hollow chest belong to an observed aftermath. Do not present an invented transformation animation as a book description. D'riss also participates in the multi-warren release ritual described under [Telas](#a-shared-release-ritual); that use is not reducible to stone walls.

Neither these scenes nor the source name alone establish raising cover from bare earth, conjuring stone from nothing, area petrification or a general ability to stabilize buildings. Those remain frozen adaptation proposals below, not additional canonical workings.

---

HRA / ADAPTACE

Combat roles:

- wall phase / limited stone traversal
- petrify wood/terrain
- create cover
- detect hidden chambers
- stabilize collapsing masonry

Costs:

- slow movement
- high strain in mixed materials
- risk of becoming trapped

## Telas

KNIHY / KANON

Confidence: bounded `scene-audited` evidence. Fire, light, Tellann, Telas and a Hold of Fire are not silently collapsed into a single timeless category. Each named attribution below retains its speaker and book context.

### High Telas At Coral

Korlat sees Artanthos/Tayschrenn step forward against the building sorcery on the wall. A golden wave rises behind the K'Chain Che'Malle, rolls across and burns the ground, then climbs toward the Pannion mages. At impact Korlat identifies the blinding working as High Telas, the Warren of Fire, and calls it a child of Tellann. The ground trembles, chaotic magic bursts from the conflagration, and the fire disperses, leaving the upper third of a long stretch of wall and its mages gone. [MoI 1068](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1068.txt), [1069](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1069.txt).

This gives a specific visible form, colour, motion and aftermath. It does not fix the colour or magnitude of all Telas castings. The chaotic magic erupting during the collision is not evidence that Chaos is a normal Telas component. A subsequent grey counterattack meets coruscating fire; both workings disappear and Tayschrenn is left on his knees. The scene records the burden of this exchange, not a repeatable casting budget. The counterfire is not separately named as a second distinct Telas spell.

### A Shared Release Ritual

BH's opening ritual is performed by twelve Nameless Ones in positions determined by celestial relationships, against persistent layered bindings. After the first Mockra invocation restores Dejim Nebrahl's identity, the Telas invocation precedes his return to bodily awareness and pain. Denul then precedes healing; D'riss precedes the differentiation of his seven souls. Tellann is invoked separately, before warmth and the pulse of life. The final Starvald Demelain invocation dissolves wards through the force identified there as otataral, and the being emerges. [BH 17](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0017.txt), [19](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0019.txt), [20](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0020.txt), [21](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0021.txt), [23](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0023.txt).

The order and named participants are explicit; a universal assignment of mind/body/soul functions to separate warrens is not. This is an exceptional coordinated release, not evidence that Telas alone restores bodily awareness or D'riss alone can split anyone's soul. It includes no visible Telas fireball or D'riss stone attack. The final release cannot be credited to either invocation in isolation.

### Fire Terminology And Residue

| Source context | What is stated | Boundary |
| --- | --- | --- |
| MoI 1069, Korlat at Coral | High Telas is fire and is described as a child of Tellann | A relationship is stated, not identity or a complete genealogical diagram |
| HoC, Pearl examines the aftermath of the desert fire | Pearl initially says a warren of fire, then specifies a warren of light when discussing Baudin. [644](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0644.txt), [645](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0645.txt) | Generic fire wording alone is insufficient to assign Telas. This account also requires the broader journey context |
| HoC glossary | Tellann is the Elder Imass Warren of Fire; Kurald Thyrllan is Elder Light. [989](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0989.txt) | This page does not supply the Telas glossary entry previously claimed by this bible |
| BH, Run'Thurvian describes the Silanda | He names Kurald Emurlahn, Tellann, Telas and a Toblakai residue, qualifying the nature of the last. [1293](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1293.txt) | A layered reading of this ship, not a proof that Telas alone suspends time. No distinct smell, colour or texture is assigned to its Telas residue here |
| RG, Beak describes the transformed marines | Beak connects their golden skin and reforging to Tellann, Telas and Kurald Liosan, and speaks of dragons gaining protections through fire. [1395](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1395.txt) | His account is not a universal initiation procedure, automatic ascendancy or proof of invulnerability |
| TCG, Aranict explains why Sinn accompanies them | Aranict calls the marines' ordeal the Hold of Fire, which she says First Empire sages called Telas, and thinks they might withstand Sinn. [393](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0393.txt) | Historical terminology and a prediction by a character, not a warrant to erase distinctions between Holds and warrens throughout the series |

### Sinn At The Spire

TCG's Spire sequence supplies an actual destructive working, not only a warning: Sinn raises her hands, a roaring wall of fire engulfs the trench and advances as she walks. Scalding gusts roll back, bodies burn, and the ground is reduced to scorched stone with molten iron. Gesler recognizes Telas; later Hood also senses Telas nearby, sees smoke and smells burnt flesh, while judging the source unlike an Imass working. [TCG 1103](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1103.txt), [1104](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1104.txt), [1106](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1106.txt), [1108](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1108.txt).

The two marines get through this fire, but not effortlessly: their equipment cannot withstand it, their remaining leather clothes melt and crack, and Gesler says it was almost too much even for them. The later attack on Stormy must be recorded separately. The text then describes red/orange flames and a white-hot core around Sinn, but Stormy's viewpoint explicitly distinguishes the fire that consumes him from Telas. It fatally overcomes him. After his fall with Sinn, the remaining fires consume her and die down. [TCG 1110](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1110.txt), [1111](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1111.txt).

Do not back-project that later red/orange/white palette as a definitive Telas palette, or quietly name the final attack another warren without evidence. Likewise, the prophecy of fire consuming leagues if Sinn gains the heart is a feared outcome, not the scale actually reached in this scene. Olar Ethil's earlier threat to arrive in Telas fire and Grub's dread of Sinn are contextual statements, not extra spells performed by making those statements. [TCG 346](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0346.txt), [347](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0347.txt), [1004](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1004.txt).

### Visual And Capability Limits

The Coral wave has an explicit golden colour; the Spire wall has explicit advance, roar, radiated heat, smoke and physical destruction. The release ritual supplies bodily experience rather than a described exterior fire display. Preserve these as separate scene records. Not every flame is Telas: Ebron's fire-like [Ruse binding](#ebrons-binding) is an immediate counterexample to identification by appearance alone.

These are powerful, exceptional cases. They establish neither a standard novice projectile nor a general rule that using Telas erases a person's humanity. Aranict's judgement of Sinn remains character speech. The Silanda sequence and the principal Telas/Tellann/Thyrllan fire-light distinctions now have bounded audits elsewhere in this bible; the original author and exact mechanism of every Silanda layer remain unknown in the books. Unnamed fire workings cannot be assigned to Telas by colour alone. Game proposals below remain frozen and are not evidence for fuse-lighting, anti-regeneration, default area denial or fixed spell costs.

---

HRA / ADAPTACE

Combat roles:

- direct fire damage
- terrain burn
- smoke
- heat pressure
- anti-regeneration / area denial

Risk:

- civilian harm, oxygen/smoke, uncontrolled spread, Fray/Attention.

## Thyr / Thyrllan

KNIHY / KANON

Confidence: bounded `scene-audited` Thyr dossier. Thyr and Kurald Thyrllan are separately named in the supplied [HoC glossary, 989](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0989.txt): the Path of Light and the Elder Warren of Light. High Thyr in Tattersail's scenes must not be silently renamed Kurald Thyrllan. The dossier closes the named mortal-path evidence needed for world reference; it does not manufacture a complete genealogy where the books offer competing or partial accounts.

### Working And Warding

Tattersail shapes Thyr while muttering linked words and releases power at Pale ([GotM74](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0074.txt)). Her defensive work then receives Calot's Mockra support ([75](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0075.txt)). The nearby blue fire and golden flames on p74 belong to other attacks, not a colour specification for her Thyr.

She describes her innermost room wards as High Thyr, with a rapidly rising and falling flux. She proposes that it displaced a Hound during its transition, rather than claiming the wards could simply defeat a fully manifested Hound ([GotM304](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0304.txt)). The next page shows Toc's suspicion of her account and her relief at redirecting the conversation ([305](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0305.txt)). Keep her explanation as an attributed account, not a proven universal anti-summoning effect. Neither the heartbeat comparison nor flux description establishes a visible gold pulse.

### Travel And Interference

Tattersail actually travels through High Thyr. Under interference her shaped passage narrows, shudders and develops dark, pressured walls; sour brimstone and a tomb-like mustiness accompany exhaustion. She abandons the route and returns to the physical landscape ([GotM323](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0323.txt), [324](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0324.txt)). This is a distressed route, not a description of every undisturbed part of Thyr.

Bellurdan says her Thyr cannot function over water and attributes the interference to Tool's Elder barrier, warning of cumulative consumption ([GotM325](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0325.txt)). Preserve this specific statement and scene; do not extend it without evidence to every light-associated working or water spell. When she subsequently opens High Thyr, magic blazes around her; the distant white fountain is then identified by Tool as a convergence of multiple warrens ([328](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0328.txt)). It is not a clean measurement of ordinary Thyr alone.

### Light And Perception

Bottle draws on Thyr to see into the dark shaft during the underground escape ([BH508](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0508.txt); context [507](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0507.txt), [509](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0509.txt)). The result exposes architectural details to him. The text does not specify a hovering lamp, beam colour, illuminated radius or whether his companions share precisely the same enhanced view.

Beak assigns Thyr a yellow candle in his explanation of how he understands warrens ([RG749](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0749.txt)). That mental/perceptual correspondence is not sufficient evidence that all publicly visible Thyr workings must be yellow.

### Elder Associations

Eloth claims connections to Meanas, Mockra and Thyr ([BH92](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0092.txt)); Cotillion discusses shared aspect/power in [95](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0095.txt). Cotillion's explanation of Stormy's altered condition offers Thyrllan, Kurald Liosan, Tellann or a combination ([394](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0394.txt)). Gu'Rull later considers Thyrllan, Tellann and perhaps Eleint influence, while perceiving an almost blinding aura ([DoD1551](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1551.txt)). Keep those alternatives and the observer's nature; neither passage supports one exclusive forging source or ordinary Thyr granting the same transformation.

Remaining audit: complete Thyrllan/Liosan/First Shore context and indirect light workings across later books. The present evidence establishes attack, defence, warding, travel and a darkness-piercing use without defining a named book spell list or a universal visual palette.

---

HRA / ADAPTACE

Thyr roles:

- illumination
- reveal illusions
- focused light damage
- morale / visibility

Thyrllan roles:

- scenario-scale elder light/fire hazard
- rare ascendant forging or exposure event

## Sere / Serc

KNIHY / KANON

Confidence: bounded `scene-audited` cases and attributed accounts, not a complete cosmological lock. Source links use extracted PDF page numbers. Later revelations stay under their own book boundary.

### Name And Access

The supplied source uses both spellings: `Sere` in [DHG 401](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0401.txt) and [MoI 752](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0752.txt), `Serc` in [BH 239](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0239.txt). The MoI and BH spellings were also checked on rendered PDF pages; the difference is present in these supplied PDFs, not introduced only by the current text extraction. Both passages identify the sky. Preserve both as retrieval aliases; this is not evidence for two different warrens or a mortal/Elder distinction encoded by the final letter. The spelling history across other editions remains unresolved.

Kulp thinks of Sere among human-accessible alternatives when frustrated by his own Meanas limitations. This is his assessment of the Silanda predicament, not a demonstrated guarantee that any sky mage could transport the entire ship. [DHG 401](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0401.txt).

### Air Current Passage

| Book and scene | What happens | Cost and evidential boundary |
| --- | --- | --- |
| MoI, Quick Ben and Talamandas cross a crowded street | Quick Ben opens Sere to go above the crowd. After his perception adjusts, he sees warm and cold layers, rising spirals, wakes of moving people and heat retained by stone and wood. He rises, follows a current and enters a thermal that sends him upward | Quick Ben explicitly lacks reserves to sustain himself. Talamandas supplies power but says he does not know Sere. Supplying power is not the same as knowing or independently using the warren. [752](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0752.txt), [753](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0753.txt), [754](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0754.txt) |
| MoI, the same working | Quick Ben draws on Talamandas's power, recognizes Hood's involvement and turns the contact into a confrontation | Talamandas warns that drawing on him weakens his protection against the poison. The passage demonstrates an exceptional partnership and its competing demands, not a standard energy-sharing technique every mage possesses. Same source window |
| RG, the submerged ledge in Shadow | Quick Ben proposes taking to the air with Sere but cannot say how long he could sustain it | This is a proposed solution, not a completed flight or evidence that he carries the group. [514](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0514.txt) |

The MoI scene changes little at first to Quick Ben's sight; its detailed airflow becomes perceptible after his eyes adjust. Do not turn those perceived currents into necessarily luminous trails visible to everyone. The rapid ascent, spinning and difficulty controlling the thermal are narrated; wings, a fixed aura colour and an effortless hover are not supplied.

### Storms And Pressure

Birith'erah is remembered as a Sere mage capable of drawing storms from the sky during the account of the pursuit through Raraku. This is an attributed capability in a retrospective narrative, not a storm casting shown there. It specifies neither the storm's colour nor a separate lightning spell or formal caster rank. [MoI 337](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0337.txt).

Quick Ben describes Sere pressure manipulation while examining a corpse, but he and the Moranth subsequently reject a direct magical strike as its cause. Preserve the described capability separately from this case's diagnosis; see [Ruse: pressure and diagnosis](#pressure-and-diagnosis). The light Quick Ben raises around the corpse is not identified as Sere merely because he discusses Sere next.

### Sorrit And Osserc

BH shows the impaled dragon and its aquamarine blood; Icarium identifies it as Sorrit and names Serc as its aspect. Later Mappo associates the dragon with the warren's source and says Osserc would be its remaining ruler. Icarium speaks of the source of Osserc's power being attacked. These are specific observations and named characters' interpretations, not proof that the warren ceased functioning, that every caster lost access or that killing one ruler automatically destroys a warren. [BH 238](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0238.txt), [239](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0239.txt), [341](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0341.txt).

The colour of Sorrit's blood belongs to that body and scene. It does not establish the universal colour of Serc spells. Wider dragon/aspect/ruler relationships are retained as attributed accounts and cross-referenced to the bounded Starvald/Eleint dossier; they are not converted into a single neutral genealogy.

---

HRA / ADAPTACE

Combat roles:

- wind push/pull
- ranged accuracy disruption
- lightning/storm events for high-level casters
- elevation/climb aid
- smoke clearing

## Ruse

KNIHY / KANON

Confidence: bounded `scene-audited` workings, with reported explanations distinguished from observed consequences. Ruse is named the Path of the Sea in the [MoI glossary, 1161](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1161.txt) and in dialogue below. It is not limited to a uniform blue-water projectile or to combat.

### Ebron's Binding

In HoC, Karsa throws off an initial magical assault but is then trapped by a descending, constricting net described as fire, flickering strands and oppressive weight/pain. His weapon becomes entangled. Ebron later identifies the binding as a shaping of Ruse used to snare and stun dhenrabi. The sequence links the unusual visible net to Ruse; the first repelled assault and the separate flash silencing Limp are not independently named and must not become extra confirmed Ruse spells. [HoC 138](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0138.txt), [139](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0139.txt), [143](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0143.txt).

Ebron says the net can last as long as Kindly wants and expects lethal or maddening pain. Karsa's viewpoint immediately qualifies that assurance: the pain has faded, repeated muscle tension weakens the restraint, and he later breaks strands. Ebron notices the failure, asks about otataral and orders heavy chains. His question is not a diagnosis; this scene alone does not establish otataral in Karsa's veins or a universal immunity. Nor does Karsa's exceptional survival establish that the net is a safe nonlethal restraint for ordinary people. [HoC 144](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0144.txt), [145](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0145.txt).

Visual lock for this particular working: descending web, flickering/burning strands, constriction, trapped weapon, later snapping strands. Exact hue, mesh spacing, casting gesture, sound and a physically watery texture are not specified by these passages. Do not rename the working Telas solely because it looks fiery.

### Pressure And Diagnosis

At the river corpse in MoI, Quick Ben explains that Sere can produce lethal changes in pressure and initially compares the damage to High Sere. The Moranth says the smell is wrong for a magical killing; Quick Ben agrees there is no magical taint. They reason that the victim appeared suddenly in deep water, with a hostile portal proposed as the mechanism. A High Ruse mage is then a possible culprit in their reasoning, not an observed killer or a confirmed Ruse cast. The actual cause and identity require the separate cross-book event audit. [MoI 944](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0944.txt), [945](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0945.txt), [946](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0946.txt).

Quick Ben also calls Ruse the hardest warren to master and says the Empire has no true High Mage of it; the Moranth answers that their annals record none either. Preserve the speakers, date and scope. These remarks are not an omniscient worldwide census, a permanent ban on future practitioners or a numerical difficulty rating. [MoI 946](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0946.txt).

BH supplies a different, directly encountered case: mobile pockets of sorcery in Malaz City that Quick Ben identifies as deep-ocean water retaining crushing pressure, High Ruse. A later street passage explicitly describes coruscating High Ruse pockets being avoided. The source supplies their movement, pressure explanation and glittering appearance, but not a universal colour, fixed geometry, exact radius, caster identity or a pressure value. [BH 1449](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1449.txt), [1465](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1465.txt).

### Divine Use And Perception

| Book and case | Book-supported content | Boundary |
| --- | --- | --- |
| RG, Bugg aids the abandoned people | Bugg struggles against the character of his power and the influence he attributes to worshippers. The narration names Denaeth Rusen and Ruse together, then shows the people sent away and the street empty | This is a divine, compassionate transport, not proof of an ordinary Ruse mage's mass evacuation or healing spell. Food, shelter and later healing are promised, not shown delivered in this source window. [912](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0912.txt), [913](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0913.txt), [914](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0914.txt) |
| RG, Beak explains his candles | Beak associates a green candle with Ruse in his account of perceiving and learning magic | A personal perceptual vocabulary, not evidence that Ebron's strands, pressure pockets or all water sorcery must be green. [748](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0748.txt), [749](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0749.txt) |
| TTH, Tiserra examines Torvald's cache | She senses a reek like watery decay, initially identifies Ruse, then questions herself and suspects Elder power from Mael. The passage also describes glistening sealskin gloves and the following page gives half-visible patterns around porcelain globes | Her revised identification is uncertain and applies to this cache. Neither the odour nor the adjacent object's material is a compulsory signature of every Ruse spell. Detailed item ownership and visual records belong to the item audit. [902](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0902.txt), [903](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0903.txt) |

Denaeth Rusen, Ruse and Mael have a directly stated connection in the RG rescue, but that one scene does not settle the complete Elder/mortal genealogy or make every sea-working interchangeable. The origin-of-life phrasing belongs to that scene's narration, not a newly invented spell. Do not flatten worshipper influence and a god's deliberate choice into an ordinary caster resource rule.

### Remaining Boundaries

The fire-like net, coruscating pressure pockets, Beak's green candle and Tiserra's tentative sensory identification are different kinds of evidence. Keep appearance, inner perception, sensed residue and metaphysical attribution in separate fields. The alias search covered all ten supplied books. Indirect or unnamed water workings remain unattributable unless a speaker, narration or residue reading identifies them; this dossier therefore closes the supported Ruse/Serc behaviour without pretending that every use has a canonical spell name. Frozen game proposals below are not additional book evidence.

---

HRA / ADAPTACE

Combat roles:

- pressure trap
- push/flood tile
- extinguish fire
- crush armor
- create difficult terrain

## Tennes

KNIHY / KANON

Confidence: bounded `scene-audited` Tennes dossier. Literal-name candidates were collected across all ten supplied books and the capability-defining scenes below were read in context. Unlabelled land workings are not assigned to Tennes, and broader Burn cosmology remains attributed to its speakers rather than filled with conjecture. Links identify extracted PDF pages.

### Associations And Attribution

In Baruk's reflection on Derudan, Tennes is ancient and connected to seasonal cycles. Tennerock is one of several deities she can call upon; Baruk understands her offered comfort through the Tusk named Love. This is not a demonstrated charm spell, an exclusive Burn priesthood requirement, or a five-ability combat system. The subsequent heating of her ash-cup is visible, but the passage does not separately name its magical source. [GotM 655](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0655.txt), [656](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0656.txt).

Crone identifies Brood's warren as Tennes and associates it with the land and sleeping Burn. Her account of mountain-breaking explicitly concerns this ascendant and his hammer, with the broken peaks as her retrospective evidence. It does not demonstrate a spell cast on that page or establish what an ordinary mage can do. [MoI 108](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0108.txt).

The old witch consulted by Quick Ben offers a cosmological explanation, not an impersonal rules appendix: she discusses natural geological causes alongside metaphors of Burn, dreaming and living minds. She explicitly resists treating every earthquake or eruption as the goddess stirring. Her card-based offer to break curses is not performed in this conversation and has no confirmed casting appearance here. [MoI 124](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0124.txt), [125](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0125.txt), [126](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0126.txt).

### Observed Workings And Limits

| Source window | What happens or is stated | Evidential boundary |
| --- | --- | --- |
| [GotM 671](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0671.txt), [672](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0672.txt), [673](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0673.txt) | Derudan prepares an ash circle with two chairs inside. Baruk identifies its protection as High Tennes and regards remaining inside as incompatible with their counterattack. Later she begins an incantation and is struck before it completes. | His otataral concern is a hypothetical vulnerability. The first shattered ward is Baruk's defence, not an identified failure of this circle. The later yellow lightning and red counter-haze belong to other participants; neither supplies Tennes's colour. The interrupted incantation does not reveal a completed attack effect. |
| [MoI 216](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0216.txt), [217](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0217.txt) | Brood says Burn's affliction affects him through Tennes. He can still unleash power, but describes it as poisoned and chaotic; Rake worries about its wildness. | Infection is not simply an access switch turned off. Their feared chain of consequences if Burn dies is conditional, not an event already observed or a fully proven cosmological law. |
| [TTH 1483](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1483.txt), [1484](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1484.txt) | Brood reshapes a hill into a burial place through explicitly named Tennes. A passage and chamber are prepared; an enormous capstone rises through grass, is guided into place, and the barrow is sealed with his hammer. | This demonstrates constructive earth/stone shaping, not only destruction. The scale belongs to Brood. The funeral's identity and outcome are TTH-gated; the scene cannot be retold as early-book public knowledge. |

### Visual And Sensory Record

- High Tennes protection: a physical ash circle on a chamber floor. No luminous dome, standard aura colour, texture of the barrier, or continuous particle emission is specified in the cited passage.
- Brood's burial work: dust clouds above a changing hill, displaced grassy ground, a rising stone and completed architecture. The capstone is bleached dolomite with a deeply carved Barghast glyph. These are materials and visible results of this specific working, not a universal palette for Tennes.
- Infection: Brood describes compromised power and control. The dialogue does not provide an independently observed coloured corruption effect.
- Seasonal associations and the witch's metaphors are not illustrations of a spell. No generic roots, vines, plant growth or animal-command ability is established by these scenes.

Keep D'riss and Tennes distinct without inventing mutually exclusive materials: Tennes demonstrably works stone in the burial scene, while D'riss has its own named masonry traversal. Names and associated domains alone do not define a complete ability taxonomy.

Open: indirect workings, fuller Burn cosmology and the limits of ordinary practitioners. These entries establish neither a universal casting cost nor a complete list of Tennes users.

---

HRA / ADAPTACE

Combat roles:

- land pressure
- roots/soil restraint
- terrain fortification
- seasonal blessings/curses
- Burn infection/corruption events in late campaign

## Hood's Path / Hood's Warren

KNIHY / KANON

Confidence: `scene-audited` for the individual observations and attributed statements below. This is not a finished account of death, every soul's destination, or the entire history of Hood. Game adaptation remains frozen.

### Realm, Access And Distinct Practices

Keep four kinds of evidence separate: travel through a realm, a mage's use of its power, dealings with its god or representatives, and characters invoking death as an image or curse. Merely finding the word Hood is not evidence that a spell was cast.

| Source window | Observation or attributed account | What it does not prove |
| --- | --- | --- |
| [MoI 319](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0319.txt), [320](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0320.txt), [321](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0321.txt) | Gethol arrives as Hood's Herald and offers escape through the warren to Brukhalian's force. Brukhalian interprets the offer as requiring abandonment of Fener and rejects it. | The herald's actual arrival is not a completed evacuation of the army. Its conditions are a particular divine negotiation, not a fixed travel tariff or proof that every mage requires conversion. |
| [MoI 354](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0354.txt), [355](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0355.txt) | Quick Ben moves along Hood's realm, sees glyphs and encounters bound Talamandas. He judges this path more resistant to the current poison than several others he has tried. | Better resistance at this place/time is not immunity. The binding belongs to Talamandas's predicament and other agents; every glyph in the realm is not automatically a standard Hood spell. |
| [MoI 731](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0731.txt), [732](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0732.txt), [733](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0733.txt) | Quick Ben passes undead guards unseen through Hood's path. Layering Aral Gamelon allows the guards to detect him; returning into Hood's hides him from them again. | This is a specific infiltration by an exceptional multi-warren mage. The Sirinth, layered realms and Talamandas's presence matter. It is not unconditional invisibility to all creatures. Quick Ben's threatened death-chain is not actually applied. |
| [MoI 746](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0746.txt), [747](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0747.txt) | Quick Ben and Bauchelain discuss the death aspect of demonic summoning, control of life, and contact with Chaos. Bauchelain reports that Korbal Broach works more directly through Hood's warren and is more affected by the infection. | Preserve the speakers and the discipline under discussion. Their explanation does not prove that all summoning everywhere has identical sources, that all chaotic power is the same poison, or that Hood's path is unaffected. |
| [HoC 824](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0824.txt), [825](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0825.txt), [826](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0826.txt) | Bottle admits drawing a little on Hood while trying divination with an earth-aspected pattern and grass doll. Strings redirects him toward the Patron of Assassins. After repositioning the doll and further effort, its shadow moves. | The successful later sign is not an isolated Hood divination. The failure, changed patron, mixed technique and uncertainty over power direction must remain in the account. |
| [TTH 821](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0821.txt), [822](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0822.txt) | Quell opens a narrow portal and enters with Gruntle. They observe a landscape of hills and an enormous host of the dead marching in the valley. | An actual visit is shown, but access here is not a promise that the realm is always freely traversable. Army and later border restrictions are era-specific. |

### Visual And Sensory Record

| Phenomenon | Details actually supplied | Attribution limit |
| --- | --- | --- |
| Gethol's entrance, MoI 319 | Air parts with a fabric-like whisper; a lifeless wind and grey-smeared opening accompany the armoured figure. | Room cold already occurs before the entrance in [MoI 318](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0318.txt). Do not assign all ambient cold to the portal or invent a skull-shaped gate. |
| Quick Ben's route, MoI 354-355 | Damp clay, cold reaching through footwear, weak colourless light beneath a low-seeming formless sky, thick oily haze, incised glyphs. Painted pebbles lie in a sinkhole. | Quick Ben interprets the pebbles as offerings and the incisions as bindings; these remain his readings. The scene describes the traveller's environment, not necessarily an aura visible around a caster in the ordinary world. |
| Estate infiltration, MoI 731-733 | Undead guards appear as dark, insubstantial smears in relation to Hood's path. | The liquid heat, amber light and demon's luminous eyes on MoI 732 occur in Aral Gamelon. They must not become Hood's palette merely because the workings overlap. |
| Quell's portal, TTH 821-822 | A thin elongated opening like parted curtains; cool lifeless breath lifts sand and stings the observer's eyes. Hills, grey marching figures, subdued weapon glints and ragged standards follow inside. | Opening, airborne sand and the realm beyond are separate visual layers. No fixed casting gesture, duration, portal colour, or universal cost is given. |
| Bottle's divination, HoC 824-826 | Twigs and sticks in sand, a doll woven from purple-bladed grasses and wrapped in black cloth; sticks sway or fall and the doll's shadow moves after the changed approach. | Physical prop colours are not the colour of Hood's power. The later shadow movement cannot be labelled a pure Hood effect. |

### Counterexamples, Perception And Later Change

At the island battle, Nil's skeletal warriors prompt Duiker to think of Hood's warren, while List proposes animation by the island spirit. Duiker then argues the warriors' souls have remained with that spirit and have not passed to Hood. The observed awakening is real; the exchange is not an unambiguous identification of Nil as a Hood practitioner. [DHG 376](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0376.txt), [377](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0377.txt), [378](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0378.txt).

Later, Lull and Duiker speculate that Hood's warren feels nearer during exhaustion and suffering. This is an impression in dialogue, not a measured atmospheric-pressure effect, a visibly opened gate, or a demonstrated death-detection spell. [DHG 740](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0740.txt).

Toc warns Quell and Gruntle that the borders are sealed to the living, with sentinels and patrols. This warning follows their actual entry; it concerns access and enforcement at that time, not proof that every dead soul is refused. A later exchange with Tool presents Toc himself as the lock. Olar Ethil's account of a marching host explicitly distinguishes the fourteen undead Jaghut from Hood's control. These are separate observations/reports across two books, not timeless rules for ordinary necromancers. [TTH 826](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0826.txt), [DoD 875](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0875.txt), [955](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0955.txt). The combined evidence claim is DoD-gated.

In TCG, Deadsmell reports healing and magic that is cold as ice, despite the changed situation he believes Hood to be in. Widdershins proposes Omtose Phellack; the group plans a test involving otataral. The dialogue establishes their report, doubt and proposed test, not a completed diagnostic result or a general Hood-to-Omtose conversion rule. [TCG 162](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0162.txt), [163](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0163.txt).

Open: follow the proposed test and other later cases, reconcile divine office with changing access, and audit unnamed necromantic workings without treating every resurrection, undead body or soul-binding as Hood's alone. Full character histories remain deferred.

---

HRA / ADAPTACE

Combat roles:

- corpse detection
- death ward
- temporary dead-sense
- necromantic slow
- risky passage through death-adjacent space

Hard limit:

- Normal player use cannot freely resurrect or command souls without major story cost.

## Imperial Warren

KNIHY / KANON

Confidence: bounded `scene-audited` observations and attributed accounts. The literal-name packet has been reviewed across all ten books; unnamed uses and OCR misses can still exist. Page numbers below are local extracted PDF pages, not guaranteed printed pagination.

Checked visual and sensory description:

- `gotm`, chapter three: Topper's arrival is preceded by cool, musty air brushing Paran's face. This supports a sensory sign of this entrance; it does not prescribe a visible ring, flash or standard portal colour. [Source p92](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0092.txt).
- `gotm`: on departure Topper spreads his arms, an opening appears behind him, and he steps backwards through it. The passage gives gesture and movement, but no precise portal geometry or colour. [Source p95](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0095.txt).
- `dhg`: the party arrives in knee-deep ash containing charred bones. Disturbed grey dust rises like smoke around the horses. Kalam stands on a raised grey basalt disc, with land and sky merging into a colourless haze. The disc belongs to this arrival scene, not a universal portal design. Kalam's ideas about imperial creation and geographical extent are explicitly rumours he has heard. [Source p438](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0438.txt).
- `dhg`: the ash trail later hangs motionless behind the party. Distance is difficult to judge; travel does not reliably deliver them to the destination Kalam visualizes. Ash affects taste, smell and touch, and becomes mentally oppressive. The pool and alchemical-water passage at the top of this same page belongs to a different scene. [Source p483](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0483.txt).
- `dhg`: there is neither ordinary day nor night, but perpetual dusk with no identifiable light source and no shadows. Travellers still need food, water and rest. This describes the interior journey, not the lighting of every ordinary-world location where a gate opens. [Source p484](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0484.txt).

Later context, separately gated:

- `moi`: the prologue locates Kallor's empire on Jacuruku amid older K'Chain ruins. K'rul proposes containing its devastation within himself; the three Elder Gods then draw the slaughter into a purpose-created warren, leaving the land bared to heal. Later, Silverfox explicitly identifies the Imperial Warren with Kallor's former realm. This joins narrated containment with a later identification; the prologue itself does not use the name Imperial Warren. Kallor's reply accusing Silverfox of false memories remains character speech, not grounds to discard the independent prologue. [Setting p17](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0017.txt), [proposal p20](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0020.txt), [containment p21](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0021.txt), [identification p110](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0110.txt), [reply p111](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0111.txt).
- `bh`: Quick Ben reports unsafe use by another presence, then ten or twelve floating fortresses seen before retreat. His identification of occupants and speculation about original ownership remain his interpretation in this conversation. Tavore orders further investigation. [Report p280](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0280.txt), [fortresses p281](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0281.txt), [qualification p282](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0282.txt).
- `bh`: the preceding encounter supplies direct observation for the intrusion without resolving ownership. Kalam sees only a colourless swirl; Quick Ben is no longer sure that they remain inside the Imperial Warren. Sands identifies the approaching beings or structures as coming from Chaos, and multiple enormous black, storm-cloud-like masses emerge through the grey gloom before the group retreats. This proves a dangerous boundary failure or overlap in that scene. Sands's source diagnosis and any K'Chain identity remain character assessments rather than narrator-confirmed origin. [Uncertain boundary p205](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0205.txt), [Chaos attribution and emergence p207](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0207.txt).
- `hoc`: repeated travel adds a material counterexample to any perfectly static map. Pearl says he has walked the same path before, yet ruins, bones and a pit now occupy it; no wind shifts the ash. Lostara's throat is raw and she coughs grey sputum, while massive flagstones, leaning towers and an intact bridge appear through the waste. These observations support bodily exposure and unstable encountered landmarks, not a general rule that the realm consciously rearranges itself. [Changing path p537](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0537.txt), [ruins and illness p538](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0538.txt).

Source boundary: these passages establish travel conditions, sensory texture, bodily exposure, unstable encountered landmarks and particular reports. They do not establish an ash projectile, an exported concealment cloud, fixed spell costs, conscious rearrangement or a universal animation. Keep those decisions in the adaptation below. Unnamed uses and OCR misses remain a documented corpus limitation rather than an unbounded reason to withhold this dossier's scene-audited status.

#### Access and gate behaviour

- `dhg`: Kalam explicitly uses Quick Ben's sorcery stored in an ordinary-looking stone. He breaks it with a cobble; it splatters like wet clay and darkness passes over the party. The expression `shaved knuckle in the hole` describes this last-resort contingency. It is not evidence of a standardized spell name or a general ban on valuable magical objects. [Activation p437](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0437.txt).
- `dhg`: Pearl cannot maintain this unusual opening but can use it. Lostara and later Apt follow it. Seven hours after Pearl and Lostara entered, it still gapes with red edges fading to dull magenta. Therefore neither exclusive access nor a one-turn duration follows from this scene. [Pursuit p439](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0439.txt), [qualification p440](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0440.txt), [colour and duration p441](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0441.txt), [later passage p444](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0444.txt).
- `dhg`: Shadowthrone recognizes the working as Quick Ben's. This supports recognition by that observer in that scene, not a universal fingerprint-reading ability for every mage. [Recognition p443](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0443.txt).
- `dhg`: after an initially unsuccessful journey, Kalam concentrates on arrival. A black opening forms with a tearing sound; the group and horses leave into Aren. Deliberate route use within this prepared journey does not establish Kalam as an independent practitioner. The exit's black appearance differs from the entry's fading red/magenta rim. [Exit p532](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0532.txt), [arrival p533](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0533.txt).
- `hoc`: Tavore warns that her sword is weakening Topper's portal despite its basalt container; he leaves and the gate collapses with a sour smell of dust. This is an observed interference case with an attributed explanation, not a universal instant-cancellation radius. [Scene p487](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0487.txt).
- `bh`: a wash of gritty air disturbs leaves, the air audibly splits and Quick Ben emerges coughing. This supplies a later, concrete entry/exit sound and environmental interaction without specifying a bright portal colour. A later passage has four people emerge together; it does not make all four practitioners. [Gritty air p129](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0129.txt), [group arrival p135](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0135.txt).
- `hoc`: elsewhere Pearl uses his own unnamed warren to provide light and levitation near a separately enclosed otataral-aspected dragon. The narrative location does not identify those effects as Imperial Warren magic. [Light p541](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0541.txt), [levitation p542](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0542.txt).

Evidence index additions: `claim_imperial_prepared_stone_entry_exit_dhg`, `claim_imperial_gate_visual_variants_gotm_dhg`, `claim_imperial_origin_jacuruku_containment_moi`, `claim_imperial_gate_otataral_interference_hoc`. These claims concern the specified scenes. Together with the all-ten-book literal-name review they close the Imperial Warren dossier at bounded canon scope; they do not turn unlabelled portals into Imperial workings or settle character-specific access.

Primary book context:

- `dhg`: Kalam and companions travel through the Imperial Warren; grey basalt, ash, charred bones, formless haze and sourceless dusk recur.
- `dhg`: Claw/Pearl speaks of privilege of travelling it; portal logic can be abnormal.
- `bh`: Quick Ben calls it awful and emerges coughing.
- `bh`: Tavore sends Quick Ben, Kalam and Gesler's squad into it to investigate K'Chain Che'Malle sky keeps / Moon's Spawn-like fortresses.
- `bh`: Quick Ben says it is effectively dead and abandoned, but not as dead or abandoned as it seems; possible K'Chain Che'Malle relation is raised as speculation.

What the books establish:

- The checked passages establish a travel realm; they do not establish a conventional elemental combat spell list or prove that every possible combat use is impossible.
- It is travel/logistics/imperial access, but also dangerous and strange.
- It has ash, grey deadness, unclear distance, lack of normal day/night and traces of destruction.
- It can contain intruders, threats and perhaps older ownership.
- It is important to the Malazan Empire, Claw movement and military reach.

Do not contradict:

- Do not make Imperial Warren clean fast-travel.
- Do not make it visually lush or neutral.
- Do not confirm K'Chain ownership as fact; Quick Ben presents it as possible.
- Do not make every Malazan soldier able to open it.

---

HRA / ADAPTACE

Prototype use for Test Ben:

All eight current ability names and numeric rules are adaptations. Their source support differs:

| Ability | Supported observation | Added game rule |
| --- | --- | --- |
| Warren Sense | Physical trails can be read; a powerful observer recognizes a working | Detection radius, hidden markers and residue classifications |
| Ash Step | Travellers enter and leave through openings | Three-hex blink, obstacle bypass and drift probability |
| Dead Road | Group entry/exit and a gate usable by followers | One-turn crossing, one-ally cap and fixed endpoints |
| Dust Veil | Ash and haze obscure the realm | A castable cloud exported to the battlefield; accuracy penalties and counters |
| Imperial Seal | An opening gradually closes | Deliberately sealing arbitrary routes or blocking a tile edge |
| Road Survey | Tracks can be observed while navigation remains uncertain | Automatic safer-route preview and risk scoring |
| Dust Lance | The realm contains ash and devastation | Direct projectile, damage, efficiency and animation |
| Breach Audit | Observation, uncertainty and an investigation order in BH | A repeatable classification action and its costs |

Production rule: preserve the distinction between source-backed travel and speculative spell effects. The existing names and ids can remain in the prototype, but must not be described as a canonical Imperial spell list. A separate item action can model the prepared stone without giving its user a mage loadout.

- `Grey Step`: short reposition through grey tear; high Attention if spammed.
- `Ash Door`: extraction/entry point requiring line of sight or marked tile.
- `Dead Road`: connect two tiles for one turn; enemies can also exploit if uncontrolled.
- `Seal Breach`: close unstable portal / block enemy path.
- `Grey Scout`: reveal movement trail, not living enemies perfectly.
- `Wrong Horizon`: risk event; caster exits one tile off or draws hostile attention.

Costs:

- strain
- coughing/fatigue
- reduced morale for allies if overused
- chance of hostile detection
- no direct raw damage unless using environment/breach pressure

## Elder Warrens

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `gotm`: Kurald Galain, Tellann, Omtose Phellack and Starvald Demelain collide around Raest.
- `dhg`: Icarium/Mappo discuss known Elder Warrens: Tellann, Omtose Phellack, Kurald Galain, Starvald Demelain.
- `dhg`, `hoc`, `bh`, `dod`: Kurald Emurlahn is shattered/fragmented and tied to Tiste Edur/Shadow.
- `hoc` glossary lists Elder Warrens including Kurald Galain, Kurald Emurlahn, Kurald Thyrllan, Omtose Phellack, Tellann, Starvald Demelain.
- `dod`: old gates include Kurald Emurlahn, Kurald Galain, Starvald Demelain and Azath.

What the books establish:

- Elder Warrens are older, heavier and often tied to peoples/entities: Tiste Andii, Tiste Edur, Tiste Liosan, Jaghut, Imass, Eleint.
- They are not merely "higher level" mortal warrens.
- They can be realms, origins, identities and historical wounds.
- Some are shattered, damaged or no longer ruled as before.

Do not contradict:

- Do not allow ordinary player mages to casually cast Elder Warrens.
- Do not equate mortal paths with Elder parent realms.
- Do not use Elder Warrens as balanced tactical spell schools.

---

HRA / ADAPTACE

Elder Warrens should be:

- scenario rules
- boss/Ascendant abilities
- environmental hazards
- ancient site logic
- late-campaign ritual consequences
- rare temporary exposure/annealing events

## Kurald Galain

KNIHY / KANON

Confidence: bounded `scene-audited` records. The all-ten-book Tiste packet was used as a retrieval index and the scene groups below were read in context. Full prehistory and unattributed darkness remain canonically incomplete; this is an evidentiary limit, not an unfinished licence to merge every implicit shadow with Kurald Galain. Source links refer to extracted PDF pages.

### Names And Accounts

The HoC glossary names Kurald Galain the Elder Warren of Darkness, separately from Emurlahn and Thyrllan. Tool's earlier account connects it with Mother Dark and the Tiste Andii but explicitly warns that his story may contain little truth. He offers both expulsion and voluntary departure as traditions. The previous unconditional claim that they left by choice was too strong. [HoC 989](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0989.txt), [GotM 442](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0442.txt), [443](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0443.txt).

Tattersail's frightened interpretation of Hairlock's soul-shifting explicitly depends on legends. Preserve that uncertainty rather than making every soul transfer a proven Galain technique or equating Galain with Chaos. Its dangerous reputation does not exhaust its demonstrated uses. [GotM 87](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0087.txt), [88](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0088.txt).

### Scene Catalogue

| Scene | Supported effect | Limit and context |
| --- | --- | --- |
| Rake at Pale: [GotM 73](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0073.txt), [74](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0074.txt) | A black, writhing wave strikes the hill, blights ground and engulfs soldiers. A dark flash and earth-borne concussion accompany bodies left rotting. Tattersail identifies Galain. | This identifies one exchange, not responsibility for every death in the battle. Blue and golden attacks elsewhere in the passage belong to other casters. The preceding black cloud is explicitly Great Ravens, not this spell. |
| Serrat: [GotM 532](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0532.txt), [577](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0577.txt), [578](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0578.txt) | She accesses Galain and vanishes amid shimmering air; later she layers defensive wards and again vanishes with a named Galain spell. | Despite her confidence, an attacker reaches her with blades. The text does not reveal the bypass method. Disappearance does not establish its destination, maximum range or a universal teleport rule. Dust in the subsequent attic scene is not necessarily her departure effect. |
| Korlat escorts Whiskeyjack; Rake enters the tent: [MoI 703](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0703.txt), [704](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0704.txt), [715](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0715.txt) | Actual guided travel through darkness and an arrival through a dark slit are shown. A non-caster passenger can be led through in this case. | The route is not universally freezing: Whiskeyjack finds its still, scentless air near his skin temperature. His later pain at light concerns readjustment to ordinary dim light, not a newly cast attack. |
| Quick Ben's squad passage: [MoI 1026](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1026.txt) | A darkness-bleeding portal, identified as Galain by Paran, carries the squad almost instantly to the roof. | Quick Ben is exceptional. The following explosions and Spindle's fear working are distinct actions, not effects of that portal. This does not make Galain generally accessible to every human mage. |
| Rake against the Tenescowri: [MoI 786](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0786.txt) | In draconic form he releases a broad swathe of roiling darkness; bodies dissolve, leaving clothing. | This is a specific exceptional attack. Whiskeyjack contrasts its wild release with controlled earlier encounters. Do not prescribe one universal death effect or give every Galain user dragon transformation. |
| Infection: [MoI 703](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0703.txt), [724](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0724.txt), [986](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0986.txt) | Korlat interprets a grey intrusion as poison; Rake confirms affected access; later the Andii work to purge it, at visible cost. | Elder status does not imply immunity to this infection. A purge effort is not itself proof of complete success or a standard cleansing spell. |
| Temple intervention: [TTH 958](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0958.txt), [959](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0959.txt), [960](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0960.txt) | The High Priestess brings an ailing human witch into a chamber she identifies as a node of Galain. The visitor gradually straightens and questions the change; the priestess describes relief and predicts further recovery. | Distinguish visible improvement, the priestess's explanation and future promises. No exact diagnosis, universal cure, restored youth, or ordinary mage's healing repertoire is established. No coloured healing glow is described. |

### Manifestation And Time

Before the collective unveiling, Korlat can still draw Galain inward as emotional shelter and reach toward her kin, but the power flickers and dims through pain. On the battlefield it is only a whisper of darkness around the Malazan ranks. She chooses to veer and aid Orfantal rather than claim that this diminished cover can reverse the ground battle. At the same time, Orfantal's draconic action, Tayschrenn's explicitly named High Telas, Pannion grey sorcery, Trake's fused legion and mundane/Moranth fighting are separate sources. Do not aggregate every darkened, burning or blurred event at Coral into Kurald Galain. [MoI 1068](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1068.txt), [1069](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1069.txt), [1070](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1070.txt).

At Coral, the unveiling brings descending gloom, cold and a weight that Paran experiences physically. Darkness spreads as Moon's Spawn rises, and Quick Ben identifies a collective unveiling. The scene joins many Andii in ritual rather than presenting a repeatable individual spell. Korlat subsequently calls the city's overlap with the warren permanent. [MoI 1082](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1082.txt), [1083](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1083.txt), [1084](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1084.txt), [1085](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1085.txt), [1097](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1097.txt).

The defence after unveiling still has multiple components. Dragons lash demonic condors with waves of Galain, and the darkness spreads down over Coral. Quick Ben uses the descending pressure as an opportunity to pull Paran over a wall, but he neither creates nor controls the collective working. Moon's Spawn simultaneously rises through displaced sea, sheds water and damaged stone, then drives its canted basalt mass physically through the keep, crushing the Matron and floors. The fortress is described as dying and later continues to bleed darkness while demolishing masonry. Magical cover, aerial attacks and the fortress's collision must remain distinct even though they occur together. [MoI 1082](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1082.txt), [1083](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1083.txt), [1084](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1084.txt), [1092](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1092.txt), [1093](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1093.txt), [1094](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1094.txt).

Keep that state tied to its era: much later Spindle observes sunlit Coral and the absence of both Galain's covering and the Andii. The subsequent dark cloud in that scene is Great Ravens. This is a counterexample to treating the MoI description as an unchangeable state forever; it does not by itself establish the entire cause or timing of the change. [TCG 423](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0423.txt). This later qualification needs its own TCG gate, not inclusion in a MoI-visible summary.

### Visual Boundaries

- Traveller perception: total darkness, tactile flagstones, neutral-feeling still air in Korlat's guided passage; a grey streak is interpreted as an abnormal intrusion.
- External gate: Rake's dark slit dims nearby lanterns, closes silently, and their light returns. Serrat's departure instead shows a shimmer or a faint sound; no single portal geometry is obligatory.
- Assault and large manifestation: writhing black waves, dark flashes, cold/gloom and physical pressure occur in particular scenes. Bodies decay in one attack and dissolve in another. These differences must not be erased into one mandatory visual effect.
- Coral source separation: faint pre-unveiling shadow, full descending gloom, dragon-borne waves and a basalt fortress collision are four distinguishable cues. Saltwater, spray, broken rock, crushed masonry and the fortress's tilt are physical Moon's Spawn details, not Galain particles.
- Temple care: bodily response and an attributed mechanism, with no specified luminous colour. Neither a black healing beam nor a numeric recovery rate comes from this passage.

### Dragnipur And The Gate Of Darkness

This is the magical relationship dossier, not a complete equipment specification or character biography. Its distinct book layers must remain separate when reused: GotM reveals the prison and an exceptional passage, MoI adds the maker's explanation, and TTH supplies a transformation whose actual outcome is not identical to every earlier proposal. The paragraphs below describe supported appearances, interactions and consequences; they do not define repeatable player abilities.

#### The Prison As Experienced In GotM

Paran's encounter begins with contact, not a sword wound: his fingertips brush a slain Hound's blood, a sensation runs up his arm, and the ordinary plain gives way to darkness and taut rattling chains. He finds himself unchained among shackled figures, many nonhuman, pulling an immense wagon over barren ground beneath a dark sky. The wooden wheels exceed a man's height; the creaking and weight of the moving structure can be felt through the ground. This distinction matters: the exceptional visitor and the sword's prisoners occupy the same space without sharing the same binding. It does not establish that touching arbitrary blood grants access. [GotM 470](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0470.txt), [471](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0471.txt).

The apparatus is tangible and oppressive, not an empty black void. Paran feels an iron collar without a join and a chain attachment that appears continuous and undamaged despite the Hound's struggles. Bone-grey sideboards expose trapped fingers through narrow cracks; the lower frame is black and pitch-glossed. Chain ends pass seamlessly through that frame. Under the wagon, stale cool air becomes painfully cold toward a suspended pool of absolute darkness; condensation falls as icy slivers and the links burn his hands with cold. Oponn identifies the destination within the darkness as Kurald Galain. These are useful material, spatial, sound and temperature cues, but not measured specifications for every manifestation of Galain. [GotM 472](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0472.txt), [473](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0473.txt), [475](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0475.txt).

Oponn says he cannot break the chains and only proposes that entering the portal may remove them. Paran uses him as bait; the Hounds pass into the portal and vanish. Paran returns to the plain on a sensation of warm wind, finds their bodies gone and remains unsure what he has achieved. Preserve the visible outcome and that uncertainty: this scene alone is not a general resurrection method or confirmation of their later whereabouts. The earlier claim that nobody has broken a chain yet is also a statement about experience so far, not an eternal impossibility. [GotM 472](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0472.txt), [474](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0474.txt), [475](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0475.txt), [476](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0476.txt).

#### The Maker's Explanation In MoI

Draconus describes a failing system: exhausted prisoners are loaded onto the wagon, increasing the burden for those still pulling, while he asks for powerful new souls to maintain its flight. Paran perceives the pursuing Chaos as a vast hungry storm. Draconus explains that he made the sword to defend the Gate, but admits that he misunderstood its former movement: what looked like aimless wandering was, in his account, a lawful migration with its own strength. Binding it to the wagon imposed perpetual flight and dependence on captives. He now wants the sword shattered, with further killing only buying time. This account supplies purpose, mechanism, deterioration and moral cost together; his numerical rhetoric about Chaos growing stronger is not a damage multiplier. [MoI 950](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0950.txt), [951](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0951.txt), [952](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0952.txt), [953](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0953.txt).

#### Burden And Exceptional Manifestation In TTH

The burden is not merely an inventory weight. When Rake rests the sword in a matching recess in a basalt obelisk, the stone immediately beads with moisture and a thunder-like groan travels underfoot; Endest warns that it cannot bear the load for long. Later, taking Hood brings Rake to his knees under a weight the onlookers cannot see. Neither passage gives a mass in ordinary units or a stable threshold for other bearers. [TTH 843](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0843.txt), [1308](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1308.txt), [1309](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1309.txt).

The drawn blade is black. In the Darujhistan manifestation, steam twists from it into ephemeral branching chains that trail across the paving and spread through streets and buildings. Their passage destroys woodwork, cracks masonry and accompanies pressure that overwhelms practitioners across the city; fires collapse. The text explicitly says Rake has not invited this manifestation before and has restrained this leakage of power out of mercy. It is therefore a source-backed exceptional sequence, not permission to surround the sword with city-sized chains in every idle pose. The winged cross-hilt and smoke-wreathed blade are separately visible when he kneels. No exact blade dimensions or decorative scheme are established by these cited pages. [TTH 1305](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1305.txt), [1306](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1306.txt), [1309](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1309.txt).

#### Three Different Changes To A Binding

| Event and book layer | What changes | What does not follow |
| --- | --- | --- |
| Hounds enter the Gate, GotM; Draconus's later explanation in TTH | They leave the visible prison route; Draconus later explicitly distinguishes their passage from a broken chain. [GotM 475](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0475.txt), [TTH 1430](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1430.txt). | Do not import that later explanation into Paran's original certainty or equate passage with destroying the prison. |
| Apsal'ara's escape from her tether, TTH | She plans to exploit the Gate's extreme cold. After approaching it she falls away with blackened arms; her weight pulls the chains, and she sees frost-rimed shackles with broken links. Her hands are badly damaged. [TTH 1351](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1351.txt), [1352](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1352.txt), [1417](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1417.txt), [1418](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1418.txt). | Freedom from a chain does not put her outside the sword or safely beyond Chaos. It is not ordinary lock-picking, nor proof that common ice magic breaks these chains. |
| Departure of the Gate, then the sword's destruction, TTH | The Gate leaves first; surviving prisoners remain chained and await the final part of the bargain. Brood later strikes the sword on anvils. [TTH 1466](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1466.txt), [1472](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1472.txt), [1473](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1473.txt), [1500](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1500.txt). | Gate relocation and captive release are not simultaneous synonyms. Do not assume that those already annihilated by Chaos are restored. |

#### The Pattern And The Gate's Relocation In TTH

Kadaspala's tattooed design spans prisoners' bodies. Draconus says its intended purpose was a barrier protecting Darkness against Chaos; Kadaspala instead creates a child-god intended to kill Rake. At the climax the design lifts from skin into an intricate spatial web, glistening like suspended wet ink, around Rake. Ditch's exchange with the child-god changes its choice: it turns its knife on Kadaspala, and the web drinks its maker's blood. This is a contingent, contested magical work with multiple participants, not a standard Galain glyph or a passive decorative tattoo. [TTH 1215](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1215.txt), [1216](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1216.txt), [1462](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1462.txt), [1463](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1463.txt), [1464](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1464.txt).

Rake stands above the Gate after the fatal duel has driven Dragnipur's own edge into him. As the pattern sinks and the Gate rises to meet it, he dissolves into the working. Draconus witnesses this and recognizes an undoing of his own act; the narration describes Rake scattered into Galain, while explicitly leaving uncertain whether that path reaches Mother Dark's feet. The pattern takes the Gate beyond the sword. These distinct perspectives give a supported sequence without pretending to know every metaphysical detail of Rake's resulting state. [TTH 1390](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1390.txt), [1391](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1391.txt), [1446](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1446.txt), [1465](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1465.txt), [1466](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1466.txt).

At Black Coral the arrival has its own physical and witnessed progression. Black strands spread through the altar-chamber floor; an icy exhalation freezes falling poison rain and the temple shakes. Outside, Spindle and Monkrat see a maze-like pattern descending over the city. Nimander enters a chamber where linked black threads descend from above and rise from below; Clip's rings catch in this pattern, the chain severs his finger, and the rings are carried away along the strands. Do not add an unsupported final destination for the rings. The magical architecture is perceived as having more dimensions than are visible, not as a fully specified drawable floor plan. [TTH 1467](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1467.txt), [1468](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1468.txt).

Before arriving, the presence speaking through Aranatha says she can reach through only weakly and asks Nimander to protect her. After the Gate's arrival, Mother Dark is present rather than merely reaching through: Aranatha's form rises amid silk-like streams of darkness, and the Dying God recoils. The narration identifies the Gate's new home in Black Coral and says its wandering and pursuit have ended. This is a changed condition, not evidence that divine manifestation was unrestricted all along. Her return also must not be reduced to personally striking down the Dying God: the following scene gives the Redeemer a distinct role in receiving Salind and the Dying God's departure. [TTH 1457](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1457.txt), [1458](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1458.txt), [1469](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1469.txt), [1471](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1471.txt), [1472](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1472.txt).

#### Aftermath, Meaning And Remaining Unknowns

After the Gate departs, Chaos's forces are gone and the damaged wagon stands still, but Draconus and the surviving Chained cannot yet leave. Brood subsequently lays the sword across two anvils, prepares his hammer and strikes; Lady Envy then tells Fisher that her father is back. DoD later explicitly summarizes Brood's shattering of Dragnipur and Draconus's freedom. The earlier frozen model that labels this solely a DoD revelation is over-restrictive: TTH already contains the act and immediate report. Preserve the later report as corroboration, not as the earliest evidence, and do not invent a common release location for every survivor. [TTH 1472](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1472.txt), [1473](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1473.txt), [1500](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1500.txt), [1501](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1501.txt), [DoD 1185](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1185.txt).

For narrative understanding, the prison is more than a punishment device. Draconus regrets the suffering his construction caused; Pearl, while bearing the fallen, sees value in enemies forced to help one another. The child-god's refusal of its assigned murder and Rake's sacrifice turn the climax on choices and obligation, not simply greater magical force. This thematic reading follows those scenes and must remain distinct from a mechanical rule that kindness fuels sorcery. [TTH 1349](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1349.txt), [1350](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1350.txt), [1463](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1463.txt), [1464](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1464.txt), [1465](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1465.txt).

Still unestablished by this dossier: a complete physical specification of the sword; exact construction history and chronology; every route into and out of its realm; the fate of every captive; the full relationship between the Gate, Mother Dark and Galain across all accounts. Black Coral's earlier collective unveiling is not the same event as the later arrival of this Gate. Other Galain users, indirect workings, the complete defence of Coral and remaining historical accounts stay in the research queue. Legacy gameplay restrictions remain frozen pending the later adaptation phase.

---

HRA / ADAPTACE

Use only for:

- Tiste Andii powers
- Rake/Black Coral/Moon's Spawn events
- Darkness realm pressure
- major narrative scenes

## Kurald Emurlahn

KNIHY / KANON

Confidence: bounded `scene-audited` uses and attributed accounts. The reviewed sundering witnesses, throne scenes, realm wounds and later access cases are sufficient for the world-reference dossier. Their disagreements and the missing absolute chronology remain canonical unknowns, while unattributed shadow workings stay unattributed.

### Realm And Access Are Different Questions

Hentos Ilm names the realm Elder Shadow and distinguishes its Edur history from the later gods familiar to Kulp. Her description of Meanas Rashan as a mortal branch is already recorded in the Rashan/Meanas audit; it does not make the two names interchangeable. The glossary calls Emurlahn the Shattered Warren. [DHG 346](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0346.txt), [HoC 989](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0989.txt).

Trull's MT account separates retained magical power from a lost, divided realm. It describes diverse fragments as sources for Edur sorcery, whereas Corlo later tells Seren they have access to just one. Record the difference in speaker, knowledge and scope; do not silently impose a precise universal fragment count or equate political control with magical access. [MT 40](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0040.txt), [142](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0142.txt), [1025](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1025.txt), [1026](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1026.txt).

### Workings, Appearance And Costs

| Case | What the text supports | Boundary |
| --- | --- | --- |
| Hannan Mosag's sentinel: [MT 47](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0047.txt), [48](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0048.txt) | His shadow rises as a hulking, helmeted, armoured figure with two long indistinct swords. It is an ever-watchful bodyguard. The passage identifies raw Emurlahn and describes conjuring from one's own shadow's life-force as rare. | We see the standing sentinel, not the original summoning sequence. It is not proof that every mage or Edur can create one, nor a measurable daily resource cost. |
| Uruth's healing: [MT 64](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0064.txt), [65](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0065.txt), [66](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0066.txt) | Feather Witch reports that Uruth used Emurlahn against the Wyval and is healing both victims; she also senses a stain and resists the process. On return to the external scene, Trull observes closed wounds beneath bloodstained clothes. | The report and physical result support healing here, not unlimited restoration. Feather Witch's uncertainty about the stain remains; warmth of her contact in the intervening experience is not automatically Uruth's public casting effect. |
| Claimed unveiling challenged: [MT 141](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0141.txt), [142](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0142.txt) | Uruth calls the attack being discussed a demonic summoning rather than a full unveiling; Trull recognizes that Hannan Mosag's working was not Emurlahn. | Shadows and an Edur caster do not identify the power. Do not relabel all the Warlock King's later attacks as traditional Emurlahn solely from these features. |
| Defence of the noncombatants: [MT 1118](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1118.txt), [1119](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1119.txt), [1121](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1121.txt), [1122](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1122.txt) | A cold rush of shadows meets approaching Letherii fire, encloses it like a net, and both disappear. Uruth and four women are behind the defence. Two fall dead immediately, a third dies later, and Uruth suffers convulsions. Feather Witch confirms the use of Emurlahn. | A real defence has a catastrophic cost in this confrontation. It is neither effortless universal dispelling nor evidence that every casting kills three practitioners. Keep the destructive pillars elsewhere in the battle separate. Feather Witch only tentatively predicts Uruth's survival. |

### Fragment Landscape And Unusual Senses

The Nascent is a flooded fragment with a vast wall, remains of a civilization and a sky altered by the catastrophe. Onrack cannot reach his kin through Tellann without a bonecaster in this context. His theory about who caused the breach is speculation. Later he and Trull see a large yellow sun near the horizon and a smaller blue-rimmed fiery disc overhead; Trull interprets them as surviving ancient suns of Emurlahn. These are the observed environment of this fragment, not mandatory scenery in all Shadow magic. [HoC 299](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0299.txt), [300](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0300.txt), [307](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0307.txt).

Onrack perceives strong Emurlahn around the chained prisoner as something like a faint rippling pool, and the forehead wound glows with sorcery. The adjacent explanation says his undead senses no longer work like ordinary human smell and sight. Do not turn the description into a compulsory visible puddle, a named scent detectable by everyone, or a prisoner-creation animation: this is the encountered aftermath. [HoC 300](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0300.txt), [301](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0301.txt), [302](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0302.txt).

### Sundering: Events, Accusations And Surviving Fragments

The MT prologue labels its era the first days of the Sundering, not a numbered calendar date. Before Scabandari attacks Silchas, the speakers already describe Emurlahn as being torn apart. Silchas attributes that damage to Scabandari. The subsequent betrayal is shown directly: a shadow-etched iron dagger carries sorcery, and writhing magical chains bind Silchas while the Edur turn on the Andii. Scabandari then declares his intention to monopolize the gate. These are separate evidentiary steps: an already damaged realm, an accusation about responsibility, an observed betrayal and a proposed monopoly. The scene does not show the first wound being made in Emurlahn or explicitly name the chains' warren. [MT 5](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0005.txt), [10](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0010.txt), [11](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0011.txt), [12](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0012.txt).

Eloth later accuses Scabandari of murdering the Edur royal line, spilling draconean blood in Emurlahn's heart and opening its first fatal wound. Preserve this as her account, not a directly narrated reenactment. The surrounding conversation contains challenged claims about dragons, magical origins and authority. It does not justify converting every assertion into an uncontested cosmological rule. [BH 92](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0092.txt), [93](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0093.txt), [94](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0094.txt).

RG's prologue actually depicts a realm undergoing continuing destruction: civil wars persist in some regions while other sections detach, becoming isolated fragments that may heal around themselves or die. Arriving powers seize pieces and fight over them. This supports a prolonged and compound catastrophe, not a single instantaneous explosion after which every fragment behaves identically. The prologue changes location before the Gothos/Mael/Kilmandaros encounter; do not put every event in that prologue inside Emurlahn. [RG 23](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0023.txt), [24](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0024.txt).

**Visual and material evidence, restricted to this scene:** six dragon carcasses mark the plain. Their spilled blood traps wraiths and hardens with the soil into murky, glassy stone. Sheets begin rising on edge like disconnected walls; some sink through worlds and reappear according to the blood's aspect. A nearby spatial rent releases nacreous streams that eat into stone like acid. A previous traveller's hurried sealing has not healed it. These are specific magical consequences, not a universal shadow-spell palette, a claim that all stone is dragon blood, or a recipe a normal practitioner can reproduce. [RG 21](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0021.txt), [23](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0023.txt).

Rake and Kilmandaros agree to drive out the pretenders and leave the Throne unoccupied. They enter together, close the rent and begin their work within the ravaged realm. Crucially, the narration says other routes remain and distinguishes them from wounds. Closing this breach is not proof that they restored the whole warren, abolished every route or completed their campaign in this scene. [RG 31](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0031.txt), [32](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0032.txt), [33](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0033.txt).

DoD supplies a deliberately less secure historical-looking account. Kilmandaros dreams of a ruined fragment and an encounter with Osserc, who claims responsibility for the city and describes most fragments as dead. The framing and ending matter: this is a dream, and she does not remember either this place or meeting him there. Retain its imagery and dialogue as dream content; do not quietly add the city's destruction by Osserc, its exact date or its last portal to a verified historical timeline. [DoD 397](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0397.txt), [398](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0398.txt), [399](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0399.txt), [400](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0400.txt).

### Scabandari's Body, Soul, Finnest And Azath Route

#### Edur Tradition And The Direct Killing Scene

Fear first presents inherited Edur knowledge at the dragon grave: Scabandari's corporeal body was destroyed, his soul was imprisoned for unending pain, and Kilmandaros shattered his skull after Elder gods and Eleint acted against him. Fear says the widows brought the remains and transmitted the identification through generations. This establishes what Fear and Uruth's line believe, alongside the visible crushed dragon skull; it is not direct narration of every participant or motive. His surrounding account of K'Chain sorcery, Mother Dark and ultimate extinction is likewise a character's secret history, not automatically validated by the skull. [MT 170](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0170.txt), [171](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0171.txt), [172](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0172.txt), [173](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0173.txt), [174](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0174.txt).

The later prologue directly shows a narrower sequence. Scabandari is already catastrophically wounded: ribs splintered, one wing partly torn away, a hind limb broken through the flesh. Kilmandaros wants to kill him, while Gothos explains that his ritual denies death in the affected land and would leave the released soul only marginally reduced. A Finnest must therefore be prepared as a prison. Gothos produces a small object from his clothing, calls it suitable, and Kilmandaros crushes the ridge of Scabandari's skull with one fist. Blood marks her knuckles; the head and fluids fall materially. Gothos then says he has captured the soul and claims the Finnest as repayment from Kilmandaros and Mael. [RG 25](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0025.txt), [26](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0026.txt), [27](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0027.txt), [28](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0028.txt), [29](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0029.txt), [30](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0030.txt).

The direct scene supports Fear's core body/soul split and Kilmandaros's blow but narrows his collective formula: Mael is present and involved in the decision; Gothos constructs and claims the prison; no host of Eleint or all Elder gods is shown at the killing. This does not prove that no absent power contributed to the prior hunt or wounding. It does require the bible to distinguish directly observed participants from Fear's broader tradition.

#### A Prisoned Soul Is Not A Restored Ascendant

Silchas refuses to free Scabandari and calls a bodiless soul without provenance vulnerable. Fear hopes awakening that soul could redeem the Edur, purge Emurlahn and break Rhulad's cursed sword; Seren immediately recognizes that this is an imprecise hope with serious risks. Silchas says even a freed Scabandari could not accomplish what Fear seeks and suggests the stored power may already be in use. Preserve all of these as competing plans and assessments, not as demonstrated Finnest functions. [RG 203](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0203.txt), [204](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0204.txt), [205](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0205.txt), [1501](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1501.txt), [1502](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1502.txt).

The Finnest later resides with Ulshun Pral. Quick Ben senses its presence; Ulshun says a Jaghut gave him something in the Refugium's distant past, and Kilava names Gothos as the giver. Menandore treats Ulshun as the necessary bearer and says the Finnest cannot leave safely. Her alliance intends to prevent Silchas from taking it, but the sisters separately plan betrayals and enslavement of the vulnerable soul. These scenes show custody, concealment and strategic value. They do not show Ulshun casting Scabandari's powers, transforming into him or becoming possessed. [RG 1372](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1372.txt), [1489](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1489.txt), [1490](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1490.txt), [1491](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1491.txt), [1494](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1494.txt), [1495](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1495.txt), [1515](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1515.txt), [1517](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1517.txt), [1536](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1536.txt), [1537](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1537.txt).

#### Kettle Accepts The Finnest And Roots The Realm

Silchas does not visibly open or absorb the Finnest. He takes a flint knife from Ulshun and kills Kettle, the child who is identified as the last creation or seed of a dying Azath. Darkness condenses around her body; it jerks and writhes as roots enter stone, rock hisses and steams, black roots and foundations spread, and water begins to trickle. Udinaas interprets the growing structure as an Azath made to hold Scabandari's soul. Kilava then explains the designed exchange: the child-seed accepts the Finnest and uses its power to grow. [RG 1531](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1531.txt), [1532](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1532.txt), [1533](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1533.txt), [1536](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1536.txt), [1537](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1537.txt), [1538](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1538.txt).

The consequences are larger than storing one soul. Kilava says the gates will be drawn into a squat tower and the wandering, fading realm will be rooted by the House. Quick Ben independently observes that an Azath is growing, concludes the realm is now real and will continue, and anticipates a tower containing the gates, including access related to Starvald Demelain. He worries that Shadowthrone and Cotillion will exploit Azath routes, but explicitly denies arranging or witnessing the House's planting. Silchas later frames his action as fulfilment of a vow to an Azath and a reprieve for Scabandari rather than release. The observed growth, Kilava's explanation, Quick Ben's inference and Silchas's moral interpretation must remain separate evidence fields. [RG 1537](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1537.txt), [1538](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1538.txt), [1540](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1540.txt), [1541](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1541.txt).

**State lock:** `corporeal Scabandari killed` -> `soul captured in Gothos's Finnest` -> `Finnest entrusted to Ulshun Pral` -> `Kettle/Azath seed accepts the Finnest` -> `new Azath grows around and continues to contain the soul`. This is a custody and containment route, not a resurrection. No reviewed scene shows Scabandari regaining a body, becoming an active free god or personally purging Emurlahn.

**Visual and material locks:** The killing is brutally physical, with shattered dragon anatomy, a fist impact, blood and fluids; the Finnest itself is merely an unspecified object drawn from Gothos's ragged clothing and must not be designed as a crown, crystal, heart or glowing orb without a separate source. The later Azath birth uses a child's body, flint knife, condensing darkness, convulsions, black roots, hissing stone, steam, wet foundations and a squat future tower. Do not merge these two scenes into one summoning animation or colour the Finnest according to the Azath effects.

Open: the Finnest object's exact appearance, Gothos's transfer method to Ulshun, the duration and terms of that custody, the mechanism by which the seed receives it, and Scabandari's subjective experience inside either prison are not shown. The route is closed at the level of observable custody and state, not internal metaphysics.

### Throne, Rulership And Reawakening Are Not The Same State

In BH, the imprisoned dragons dispute the scope of Ammanas's throne claim and say the true Throne is outside their fragment; Cotillion counters without plainly disclosing Ammanas's location. The conversation separates holding a throne, access to a fragment and aspirations to heal the realm. It does not give a settled map of all thrones or prove that any claimant automatically controls all Emurlahn. [BH 92](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0092.txt), [93](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0093.txt), [94](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0094.txt).

#### A Throne Located In The Mortal World

The first detailed discovery begins with inference, not revelation. A dead Edur is found after materializing under lethal water pressure. Quick Ben, Paran and a Moranth officer reason from the body, the river trench and their limited knowledge of Elder Shadow; their ideas that Meanas is a gateway, that the Hounds guard it and that Shadowthrone may occupy only a gatekeeper's seat are explicitly a developing hypothesis. Paran then uses his Master of the Deck access to the older Holds and is drawn to a physical chamber on Drift Avalii. The sequence establishes that this particular route of discovery is exceptional and that the investigators do not begin with a settled cosmological map. [MoI 944](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0944.txt), [945](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0945.txt), [946](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0946.txt), [947](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0947.txt).

The chamber is low, damp and reclaimed by vegetation: dressed stone carries water stains, lichen, mould and moss; slit windows admit creepers, the air smells of the sea and surf and gulls are audible outside. The throne itself stands on a dais and is cut from one unplaned trunk of crimson wood with bark still attached. Shadows move through its grooves and spill briefly into the room. Paran recognizes it as the Throne of Shadow but also thinks of its setting as a small, tattered fragment of Kurald Galain. Preserve both observations as the scene gives them. Do not silently correct the latter to Emurlahn, infer that every throne is crimson wood, or turn the weathered chamber into a free-floating cosmic hall. [MoI 948](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0948.txt).

Contact is responsive and invasive rather than a neutral inscription. Shadows engulf Paran and the throne communicates in urgent fragments concerning Drift Avalii, its flight, the Edur and its absent defenders. Paran's identification and the throne's warnings are bound to his exceptional contact. They do not prove that any visitor can question it, that the throne speaks aloud, or that every message is a complete and objective history. [MoI 948](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0948.txt), [949](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0949.txt).

#### Guardians, Claimants And Conditions

By Cutter's arrival, Drift Avalii is under Edur attack. His understanding is that Andii were placed there to keep the true Throne unoccupied; Darist confirms the danger and says that only he remains in the Hold where it stands. These facts establish a guardianship and its near-collapse, not ownership of all Shadow by the Andii. Darist's estrangement from Rake and Cutter's limited mission also prevent the scene from becoming a simple order issued by an omniscient faction leader. [HoC 416](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0416.txt), [417](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0417.txt), [418](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0418.txt), [419](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0419.txt).

Elsewhere in a fragment, Trull says true command of the Hounds would require both sitting the Throne and first drawing the disparate fragments together. That is Trull's belief during his exile, not a demonstrated activation procedure. Onrack and Trull are discussing trapped spirits, icons and the Hounds while admitting substantial uncertainty about origins. Do not derive a universal crafting recipe, a guaranteed Hound-control reward or proof that occupying the physical seat alone heals the realm. [HoC 420](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0420.txt), [421](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0421.txt), [422](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0422.txt).

#### The Edur Assault And A False Destruction

The later Edur expedition opens a ragged gate that blisters and splits the air, edged in grey flame around blurred darkness. It arrives on Drift Avalii in sweet forest air and late-afternoon light. Abandoned demon bodies and broken defences show earlier fighting, but the expected guardians have withdrawn before Icarium; their absence is not evidence that the throne has no defence. [BH 1258](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1258.txt), [1259](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1259.txt), [1260](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1260.txt).

Inside, the Edur see a throne smashed into black splinters around blood-red heartwood and abandon their claim in despair. Once they leave, the wreck blurs and melts away, the intact throne returns, and Shadowthrone steps out of it. The narration identifies a prepared, trigger-based deception spanning the chamber: Meanas supplies the illusion while Mockra invites acceptance and suppresses natural scepticism. Icarium perceives enough to signal understanding. This is an explicit god-level combined working, not the destruction and resurrection of the throne, not raw Emurlahn, and not a baseline spell available to any two mortal casters. [BH 1261](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1261.txt), [1262](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1262.txt), [1263](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1263.txt), [1264](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1264.txt).

#### Access Can Be Wounded Without The Throne Being Destroyed

The survivors of the subsequent First Throne battle return through a tunnel torn across the realms by unknown magic. Its exit is a blistering, shrieking wound; its violent closure suggests that others may have been trying to escape. Reports that both thrones were destroyed are not verified by the witnesses, and the Shadow throne report directly conflicts with the deception already shown to the reader. The chaotic rent nevertheless has a real aftermath: Edur warlocks cannot carve replacement paths to either site and recoil in pain from existence described as raging hot. Characters do not know whether this closure is permanent. [RG 437](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0437.txt), [438](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0438.txt), [439](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0439.txt).

For canon and visual production, distinguish at least four states: the intact weathered crimson throne; Shadowthrone's black-splintered illusion; an ordinary Edur gate edged in grey flame; and the later screaming inter-realm wound. None supplies a universal portal design. Likewise, distinguish physical possession, route access, political claim, fragment-wide influence, Hound command and restoration of the realm. The reviewed scenes repeatedly show that one does not automatically grant the others.

### A Migrating Realm, The House Of Shadow And An Unresolved Shore

Cotillion's later refuge shows the Realm of Shadow physically accumulating displaced matter. A longhouse, half-buried outbuildings, livestock, tools, textiles and jewellery have arrived from another realm through accident or broken laws during Shadow's endless migration. Shadowthrone claims the site only afterward and assigns wraiths to preserve the animals from demons and Hounds; even then, the rooster dies because the realm has no dawn. The scene supports a wandering realm that can capture intact mundane places, not a deliberate summoning by Shadowthrone or proof that every fragment migrates in the same way. [RG 368](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0368.txt), [369](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0369.txt), [370](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0370.txt).

Quick Ben refuses to force an unaided gate because movement of the realm makes the exit unpredictable. Cotillion confirms that reliable routes depend on fixed exits they found rather than created, and Quick Ben identifies the Azath as the infrastructure involved. This is a practical travel limit even for a High Mage with multiple warrens: possessing power to open a gate is not the same as knowing where a gate from moving Shadow will emerge. [RG 371](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0371.txt), [372](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0372.txt).

Quick Ben then proposes that the House of Shadow exists at once as cast shadow and physical manifestation, has usurped Emurlahn's original gate and now forms a nexus. He asks whether this Azath response helps wounded fragments by design, intelligence or a scab-like natural process. Cotillion agrees that the realm was shattered and dying but explicitly cannot answer whether the Azath has guiding intelligence. Record the House/gate/nexus model as Quick Ben's informed analysis and the realm's condition as Cotillion's answer; do not promote any of Quick Ben's three healing mechanisms into a confirmed Azath law. [RG 372](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0372.txt), [373](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0373.txt).

The lake at this refuge is a separate route with a calm but biologically empty surface: no birds, molluscs, crustaceans or insects. Onrack says the opposite shore does not exist and is neither a gate nor anything at all; Cotillion calls it unresolved. He also warns that the travellers' manner of perception will shape and define the reality awaiting them, which is why he withholds a descriptive briefing. This is a mission-specific metaphysical condition, not evidence that imagination freely rewrites all warrens. [RG 369](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0369.txt), [374](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0374.txt), [375](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0375.txt), [376](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0376.txt).

**Visual locks:** the refuge is not abstract darkness. It has a placid lake, gentle slope, a materially detailed foreign farmstead, livestock kept alive by imported feed and an absence of ordinary waterside life. The wrongness comes through missing dawn, missing ecology, displaced culture and an impossible far shore. Azath-fixed routes are discussed rather than shown as a generic portal effect in this scene.

### Edgewalker And The Old Circle: Witness, Residue And Indirect Magic

Edgewalker appears beside Cotillion as a tall skeletal or long-dead figure in rags, close enough to unsettle him but avoided by Baran. He says he walks paths Cotillion cannot see, while the Hounds can, and calls privacy in Shadow impossible. Yet he expressly denies omniscience and later admits that he wants to learn what Cotillion knows or suspects. His immense age gives him memory and pattern-recognition, not automatic access to every thought, motive or future event. His calling Cotillion a usurper and withholding his own purpose are positions in an old conflict, not neutral narration from the setting itself. [BH 84](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0084.txt), [85](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0085.txt), [88](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0088.txt).

The destination is a blasted standing-stone circle whose lintels are gone, whose surviving uprights lean outward and whose approach is lined by low dead trees planted upside down. Edgewalker explains the visible site as an underworld manifestation paired with a possible overworld counterpart: half-buried stones and the orientations of trees and ring would reverse. This is his explanation of one ancient construction, not a universal blueprint for every Shadow site or proof that the matching surface ruin still survives. [BH 85](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0085.txt), [86](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0086.txt).

Three pure-blood Eleint lie immovably chained at the bases of stones. Cotillion repeatedly forgets the place and is drawn into fascination. Edgewalker distinguishes two surviving workings: the dragons' hunger produces fascination and forgetfulness without another stated purpose, while the circle's power is not dead but is directed at something other than Cotillion and still holds the prisoners. This is unusually important indirect magic: its evidence is changed attention, repeated forgetting, behaviour and continuing restraint, not coloured light or a visible aura. The text does not identify every maker, chain material, route through the earth or mechanism connecting the two manifestations. [BH 86](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0086.txt), [87](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0087.txt), [88](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0088.txt).

The dragons' subsequent history is testimony from interested prisoners. They say Andii destruction followed vengeance, that the Sundering continues, that many forces fed on the vulnerable realm and that the true Throne lies outside this fragment. Ampelas later claims the Crippled God exploits Emurlahn because a sundered realm is weakest. These statements matter, but the speakers are bargaining for freedom and Cotillion challenges their authority and motives. Preserve the ongoing-fracture model as their account unless separately corroborated; do not treat every claim of original purpose, warren authorship or throne legitimacy as settled cosmology. [BH 89](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0089.txt), [91](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0091.txt), [92](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0092.txt), [93](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0093.txt), [97](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0097.txt).

When Edgewalker finally permits Cotillion to consider him an elemental force, the wording remains self-description rather than a revealed taxonomy or true name. It explains why Cotillion reacts with alarm and why possible assistance matters; it does not identify Edgewalker's element, origin, full power or allegiance. [BH 97](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0097.txt), [98](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0098.txt).

**Visual locks:** keep the circle materially old and ruined: outward-leaning monoliths, fallen lintels, rough soil, inverted rotting trees, taut chains and starved motionless dragons. Edgewalker's rags, exposed dead or skeletal form and quiet proximity are stronger identifiers than a glow. Fascination and forgetting should not be assigned a mandatory colour; their book-facing signs are gaze, lapse and repetition. The possible overworld counterpart is described, not directly seen in this scene.

#### Return To The Prison: Raiment, Dreams And A Bargain

The late return finds Cotillion and Edgewalker walking through dust and ash beneath a sickly sky. Edgewalker is now described as a deathless guardian and an Elder, still wearing scorched-looking tatters, but Cotillion's questions about what Edgewalker lost and whether failure came like fire are deliberate needling rather than revealed biography. Edgewalker does not answer them. Preserve the visible deterioration and the titles; do not turn Cotillion's taunts into Edgewalker's confirmed origin story. [TCG 23](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0023.txt), [24](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0024.txt), [32](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0032.txt).

The imprisoned Eleint look gaunt and nearly skeletal among drifts of ash, with skull-bone showing between strips of rotten hide. Edgewalker warns that this appearance is deceptive: flesh and skin are raiment they may wear or cast off, the chains have been tested and the dragons can sense approaching freedom. Their emaciation is therefore a true current visual state but not a reliable measure of power, life or ability to assume flesh. [TCG 31](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0031.txt), [32](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0032.txt), [33](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0033.txt).

Their imprisonment also has a non-physical leak. Eloth says sleep slips the cruellest chains and that dreams rise free; Cotillion connects those dreams with a voice heard in mortal realms. Kalse names ice, while Ampelas names burning rain deep in a grisly Shadow and distinguishes chained truths from lies that fly free. These are individual dream statements from deceptive, bargaining dragons, not a complete catalogue of their aspects or proof that their bodies can leave. Cotillion finally offers physical freedom in exchange for cooperation, and Edgewalker reacts with alarm before Eloth agrees to dream for him. The bargain is real; its full instructions and later consequences remain separate scenes. [TCG 33](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0033.txt), [34](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0034.txt).

The bargain is later executed through the Hust sword carried by Silchas Ruin. Its scream is first an internal torment to Silchas, inaudible to Tulas. When Silchas draws the plain-gripped, patterned blade, enormous ghostly chains writhe from it and seem anchored below ground. The land shakes; three dragons tear upward through steaming earth, dirt and stone, still chained as they rise. This is not a clean portal or simple summoning flash. The sword, buried prison and chains form one release sequence whose prior preparation is not shown in this scene. [TCG 1165](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1165.txt), [1166](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1166.txt), [1167](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1167.txt).

Eloth immediately says Cotillion kept his promise, but the freedom is qualified. Once Silchas veers, the sword and visible chains disappear while Eloth, Ampelas and Kalse remain close in flight. Ampelas expects death without resentment, and Eloth asks Silchas to swear that he will break their chains if they prevail. They accept the cause because Cotillion bargained truthfully, which means release into action and final unbinding are distinct achievements even in the dragons' own dialogue. [TCG 1167](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1167.txt).

The three join Silchas and Tulas as five ancient dragons, then Telorast and Curdle veer to make seven. Old hostility between the groups remains explicit. The seven descend into the Eleint swarm attacking Korabas and win her a path onward at potentially fatal cost; this is purposeful allied intervention, not submission to Korabas or dissolution into T'iam. [TCG 1167](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1167.txt), [1168](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1168.txt), [1169](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1169.txt).

After the battle, all three Eleint survive, but their souls are still bound to the Hust blade at Silchas's hip. Nimander does not understand the binding and Silchas does not explain it. The text therefore closes neither the mechanism nor the eventual fulfilment of Silchas's oath. Do not mark the dragons dead, wholly free or willingly converted into a weapon; record a surviving, mobile combat release followed by persistent soul-binding of unclear form. [TCG 1275](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1275.txt), [1276](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1276.txt).

**Later visual boundary:** do not redraw the BH prison as empty skeletons from its first appearance. The bone-heavy, ash-buried look is a TCG-gated later state. Dreams need not reproduce the physical prison, and no universal dream colour is supplied. Edgewalker's apparent scorch marks remain an unanswered visual clue, not proof of a specific catastrophe. The release uses a screaming patterned Hust blade, ghostly chains, shaking ground, steaming soil and material debris. Those elements belong to this prepared event; after veering, neither visible chain nor sword remains on screen, although the metaphysical binding survives.

### The Whirlwind Fragment: Power, Claim And Manifestation

#### What Is Known, And By Whom

Heboric first explains the Whirlwind as a lost fragment of an ancient sundered warren that a lesser local goddess found and made her own. He speculates about her former nature and how she displaced older rivals; Felisin Younger immediately calls it a theory and challenges what it leaves out. The account is valuable historical reasoning from a knowledgeable but fallible character, not direct narration of the acquisition. [HoC 313](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0313.txt), [314](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0314.txt), [315](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0315.txt).

Sha'ik later explicitly identifies the Whirlwind as a fragment of Kurald Emurlahn and calls it the largest fragment in the mortal realm, with growing power. She also describes Bidithal's ambition to join Rashan to it or use it against the current rulers of Shadow. These are informed statements by the fragment's Chosen One about her own political and magical crisis. They do not establish a universal fragment ranking, prove that Bidithal's proposed merger is possible, or make Rashan and Emurlahn identical. [HoC 551](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0551.txt), [552](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0552.txt).

The fragment, the goddess and Sha'ik must remain separate entities even when they overlap. Heboric's account says the goddess acquired a pre-existing fragment. Cotillion later says the fragment is manifesting while the goddess tries to claim it and fashion a portal. At the same time, another god intends to take it into the House of Chains. Possession is therefore contested and active, not an intrinsic identity in which goddess, host and warren are three names for one thing. [HoC 314](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0314.txt), [921](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0921.txt).

#### Barrier, Movement And Otataral

The Whirlwind wall can be an indiscriminate barrier, made passable in either direction at the Chosen One's discretion. Sha'ik also expects to extend the Whirlwind towards Otataral Island and carry Heboric through it with little effort. These scenes support controlled exclusion and proposed transport within this bonded fragment; they do not give ordinary Shadow users a universal wall or fast-travel ability. [HoC 313](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0313.txt), [551](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0551.txt).

Sha'ik and Heboric reason that Tavore's Otataral sword cannot simply negate the Elder fragment, while the riven fragment cannot defeat Tavore because Rashan runs through its weakened structure and remains vulnerable. Their predicted result is mutual cancellation, leaving mundane armies and the High Mages' exposure decisive. This is strategic dialogue before the confrontation, not a controlled experiment or a universal equation between any Elder warren and any amount of otataral. The jade power Heboric carries is a further, explicitly uncontrolled complication. [HoC 552](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0552.txt), [553](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0553.txt), [554](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0554.txt).

#### Manifestation, Host And Death

At the oasis the fragment's manifestation is environmental and vast. Darkness covers the settlement, the air turns bitterly cold, shadows move across the sand and Cotillion describes a gate large enough to swallow the whole oasis. Quick Ben and Kalam later see shadows pouring from the burgeoning shattered warren, while Pearl experiences Kurald Emurlahn opening under sorcerous pressure with the oasis at its dark centre. These are stages of a convergence, not the normal casting animation of one Edur or Rashan mage. [HoC 921](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0921.txt), [938](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0938.txt), [943](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0943.txt).

Sha'ik experiences the former sand-and-wind wall retracting beneath her skin, raging through veins, arteries and mind. The narration distinguishes its ancient malice from Felisin's remaining self. The goddess's own remembered history then emerges: she was an Imass woman left outside the Vow after the Ritual, and over immense time she consumed sympathetic spirits and accumulated their powers. This explains her layered condition; it does not make the Emurlahn fragment itself an Imass warren or prove every detail of her emotional memory as neutral history. [HoC 944](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0944.txt), [945](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0945.txt), [949](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0949.txt), [950](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0950.txt).

L'oric encounters the goddess within a chill, sodden blackwood forest filled with wraiths. Her manifested body is recognizably Imass but overgrown and decayed: marsh-blackened limbs, moss on the torso, ropes of grey hair, white cracked cheekbones and living flame in scorched eye sockets. Tellann chains trail from her, while accumulated chthonic spirits swarm the burning form. Flickering vines become chains and restrain her; sorcerous assassins kill the body, the eye-fire dies, freed spirits flee and black iron links cover the remains. This is the richest stable visual record for the goddess's final manifestation, but it is a layered individual state, not the default appearance of Kurald Emurlahn, Tellann or the Whirlwind wall. [HoC 953](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0953.txt), [954](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0954.txt), [955](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0955.txt).

Karsa subsequently says both Sha'ik and the Whirlwind Goddess are dead, while Lostara still crosses an oasis swarming with Kurald Emurlahn after the duel. The immediate sequence therefore distinguishes the death of host and manifested goddess from an instantaneous absence of every fragment effect. It does not by itself establish the fragment's final ownership, long-term survival or later accessibility. [HoC 959](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0959.txt), [960](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0960.txt).

**Visual locks:** ordinary Whirlwind exterior imagery is driven by wind and sand; the convergence adds cold, darkness, moving shadows and a scale large enough to engulf the oasis; Sha'ik's internal experience places the storm beneath skin rather than around her; the goddess's final body combines decayed Imass material, Tellann chains, fire and captive spirits inside a blackwood setting. Do not collapse these four viewpoints into one purple vortex, give every Emurlahn caster her flaming eyes, or depict the fragment as a clean circular portal.

### Silanda: Layered Sorcery, Bound Souls And A Wounded Route

#### The Ship Before Its Powers Are Explained

The stranded party first encounters Silanda as an apparently abandoned pre-Imperial Quon dromon motionless in the flooded realm. Baudin identifies the ship and recounts its sanctioned Drift Avalii trade and disappearance, drawing on knowledge the others immediately find surprising. The hull's waterline suggests it has not moved for years, but the characters do not yet know how time behaves there. These are observations plus Baudin's account, not a complete origin record. [DHG 299](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0299.txt), [300](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0300.txt), [301](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0301.txt), [302](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0302.txt).

Its decks preserve the aftermath without ordinary decay. Sealskin bundles hold dozens of cleanly severed Andii and human heads. Below deck, headless bodies still occupy the oars and drum; exposed flesh remains wet and undecayed. In the cabin, grey-skinned bodies later identified as Edur retain fresh-looking blood and crushing injuries, while one is pinned to the chair by an oversized spear. Kulp can see sickly yellow sorcery lining the oar deck but initially senses nothing from the cabin or bone whistle because Heboric's otataral-bearing presence suppresses it there; once outside, the whistle is alive with sorcery. Do not convert the yellow aura into a universal Emurlahn colour or treat the whistle as inert until permanently activated. [DHG 302](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0302.txt), [303](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0303.txt), [304](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0304.txt), [305](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0305.txt), [306](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0306.txt), [307](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0307.txt).

Blowing the whistle produces a chorus-like keening of tortured voices; the headless drummer and rowers move, and the severed heads open their eyes and orient on the whistle's holder. Kulp perceives Hood-bound sorcery in the oar pit, but that phrase records his perception of this machinery, not a final taxonomy of every component. The whistle controls the prepared crew in this scene; it does not create undead, bind arbitrary corpses or establish that its sound alone powers the ship. [DHG 308](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0308.txt), [309](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0309.txt).

#### Emurlahn, Souls And The First Wound

Hentos Ilm explicitly identifies the flooded realm as Kurald Emurlahn. After the sorcerous storm is defeated, Legana Breed examines one of the Andii heads and says its soul remains locked to its flesh by Emurlahn sorcery. The claim is made by a T'lan Imass in direct contact with the head and is consistent with the heads' observed awareness, but it does not by itself attribute the headless rowers, whistle, bodily preservation and every other layer aboard the ship to the same working. [DHG 346](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0346.txt), [347](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0347.txt).

The storm's end exposes a vast black lesion in the amber sky, edged in fiery red. Looking at it feels infective to Felisin; Kulp senses it spreading like a cancer. Hentos says a soul must bridge it. Legana Breed volunteers, gives Stormy his clan's flint sword and enters the wound as dust; the edges fold inward around him. Another Imass later explains that the wound heals around Legana in unending pain. This is an individual, permanent-seeming sacrifice to repair one catastrophic breach, not a routine seal spell, a resurrection, or proof that every portal consumes a soul. [DHG 348](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0348.txt), [349](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0349.txt), [350](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0350.txt).

#### Kulp's Passage Does Not Make Him The Sole Cause

Kulp later searches Meanas while his body remains aboard Silanda. He describes elemental route consistency and recognizes that moving an entire ship is far beyond carrying a few companions. He exploits the wake of an undead dragon and opens a small tear with High Meanas; vacuum, ship and water force it catastrophically wider. The result damages the warren on a scale he fears may be irreparable. These observations support improvisation, scale and consequence, not a standard ship-gate spell. [DHG 401](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0401.txt), [402](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0402.txt), [403](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0403.txt), [404](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0404.txt), [405](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0405.txt).

His attempt to make an illusory closure real is failing until the undead dragon drives power through him; other Ascendants then join and the tear closes. Stormy sees Kulp wreathed in blue fire, but the colour belongs to this externally powered event. The ship subsequently rides the dragon's wake faster than its undead rowers could propel it, then passes through bronze fire at another opening. Kulp did not independently command the dragon, Ascendants, bronze fire or the final route, and none of those manifestations should become default Meanas or Emurlahn VFX. [DHG 406](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0406.txt), [407](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0407.txt), [408](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0408.txt), [409](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0409.txt).

#### Later Diagnosis: Mixed Sources, Not One Answer

Much later, Run'Thurvian calls Silanda a ship woven in sorceries where time itself is denied. Asked for their nature, he names Kurald Emurlahn, Tellann, Telas and a Toblakai residue whose nature he explicitly calls uncertain. This is a knowledgeable Destriant's later assessment of the accumulated ship, not a witnessed casting sequence and not proof that any one named power causes the time condition. The DHG scenes provide plausible histories for some layers, but the text does not map each residue one-to-one to every corpse, object, journey and transformation. [BH 1293](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1293.txt).

The later living awareness of the severed heads confirms that the preserved state continues, but the soldiers' handling of them does not explain its mechanism. Preserve the unsettling mismatch between old material, fresh flesh and responsive dead rather than representing all affected figures as ordinary zombies. [BH 1289](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1289.txt), [1290](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1290.txt), [1291](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1291.txt).

**Visual locks:** the ship is a weathered three-masted dromon rather than a spectral silhouette; pale greasy dust covers abandoned equipment; sealskin bundles conceal the heads; the oar deck carries a faint sickly yellow pulse visible to Kulp; flesh and blood remain disturbingly fresh; the whistle is plain bone on leather before use; the first exposed wound is a black lesion with a red fiery rim; Kulp's blue fire and the later bronze inferno are separate exceptional events. No single colour or particle system represents "Silanda magic."

### Edur Access: Fragments, Foreign Power And Hannan Mosag

#### Access Survives The Loss Of The Realm

Trull's early account makes two conditions coexist: Emurlahn's magic is not denied to the Edur tribes, yet the warren as a realm is lost to them, shattered into fragments ruled by others. Hannan Mosag's exceptional strength is then attributed to mastery of fragments from which power can be drawn. Access to power, possession of a fragment, travel through it, rule over the whole realm and entitlement to the Throne are therefore separate claims. The scene does not say that every Edur has equal access, that Hannan owns the fragments he uses, or that drawing from them repairs the Sundering. [MT 40](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0040.txt), [48](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0048.txt).

#### Traditional Emurlahn And The New Source Are Not Interchangeable

When warriors describe Hannan's assault, Uruth rejects their interpretation of it as a full unveiling of Kurald Emurlahn and calls the event a demonic summoning. Trull independently recognizes that the power behind the shadows was not Emurlahn; the discussion also establishes that Edur sorcery can draw on distinct fragments. This corrects identification of this attack, not every working Hannan performs. [MT 141](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0141.txt), [142](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0142.txt).

Bugg later reaches the same broad distinction from reports of the campaign: the sorcery then being used by the Edur does not come from their traditional sources, while Kurald Emurlahn remains in their arsenal. He also describes shadow wraiths and Kenyl'rah demons as reluctant participants. The later evidence therefore forbids both extremes: the foreign source must not be relabelled Emurlahn merely because its users are Edur and its effects are dark, but neither should the Edur be written as having completely lost access to Emurlahn. [MT 987](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0987.txt).

#### A Desired Whole Realm, Not A Neutral Map

The crippled Hannan later experiences a place he wants to recognize as an unbroken Kurald Emurlahn: wet river stones rise between cliffs, misting rain carries moss, rotting wood and the sea, and Blackwood trunks stand like sentinels. The narration immediately qualifies his certainty. He does not know whether what he sees is real, calls the perfection an image assembled by will, urges himself to believe it, and feels the realm resisting his broken body and chaos-stained mind. The scene is valuable evidence for Hannan's desired homeland and sensory ideal, but not a reliable survey of pre-Sundering Emurlahn. [RG 595](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0595.txt), [596](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0596.txt).

In the same interior account, Hannan admits that he wanted the Throne and imagined using Chaos and chains to pull fragments together. This records motive, proposed method and self-justification, not demonstrated ownership or a successful reunification procedure. His interpretation of the owl as an omen, his appeal to Dark and Light, and his proposed Tiste alliance remain the thoughts and speech of a desperate claimant. When he can go no farther, that failure does not independently identify who rejected him or who sent the omen. [RG 596](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0596.txt), [597](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0597.txt).

#### Purification, A Private Temple And Spirit Travel

Hannan still uses Kurald Emurlahn in concrete ways: he twists reality to pass himself and Bruthen Trana through bricked tunnel barriers, and earlier drains a flooded octagonal chamber through a modest rent into the Nascent before closing it. He sets fourteen arm-length Blackwood shafts as an inner octagon beneath a low dome of blackened copper. These are separate operations and prepared architecture, not proof that Emurlahn universally requires Blackwood, octagons or subterranean rooms. [RG 904](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0904.txt), [905](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0905.txt).

His attempt at a full unveiling seeks to purge Chaos and the Crippled God's poison from the power. It nearly exceeds him: his altered flesh has become symbiotic with the Fallen One's influence, while even weakened, fragmented Emurlahn burns him; the chamber smells of scorched flesh and singed hair. After a night of failing concentration he appeals to Scabandari. A sudden power boils away the water, hardens the mud around the Blackwood and leaves oven-dry heat in the stone. It causes agony and a sense of new life or promise but explicitly does not heal his deformities. Hannan attributes the answer and sanctity to Father Shadow; the physical transformation is observed, whereas the identity and intention of the answering power remain his interpretation. [RG 905](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0905.txt), [906](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0906.txt).

Bruthen calls the chamber true Kurald Emurlahn, while Hannan calls it the first temple of Scabandari in the realm. Their agreement supports the presence of Emurlahn; Hannan's larger prophecy is not thereby confirmed. The prepared rite does not transport Bruthen bodily: Hannan warns that flesh would die instantly, pulls the warrior's spirit free and says that seeking will guide it. Record this as one prepared spirit journey under Hannan's direction, not a normal Edur movement spell or evidence that every Shadow passage separates soul from body. [RG 907](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0907.txt), [908](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0908.txt).

#### Reborn Power, Unequal Access And A Failed Protection

Brohl Handar remembers that a K'risnan reached him in time and healed him. He now understands that power as pure Kurald Emurlahn without the stain of Chaos and calls it darkness reborn. The recovery and the K'risnan's intervention belong to Brohl's recent experience; the exact casting is off-page here, and the identification and language of blessing are his interpretation. This supports a renewed healing use without establishing that every K'risnan was purified, that the healing was complete, or that Emurlahn itself literally died and was reborn. [RG 923](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0923.txt).

The later battlefield makes access failure explicit without making the realm dormant. Two K'risnan tell Hanradi that they have been abandoned: Kurald Emurlahn is awake again, but neither they nor the Ceda can reach it, and the foreign Chaos power has also fled. Their report is immediate and operational, under an approaching Letherii ritual. It establishes a failed connection for this Edur force at this moment, not the destruction of Emurlahn or permanent loss for every Edur. Hannan subsequently reaches for Emurlahn elsewhere and feels it surge before the Jaghut kills him, proving at least one personal exception while showing no completed blast. [RG 1427](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1427.txt), [1428](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1428.txt), [1643](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1643.txt), [1644](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1644.txt).

Hannan expects the sanctified chamber to hold Bruthen's spiritless body without breath, decay or passage of time. He then searches and deliberately stabs that body through the heart. Much later Bruthen is told that his severed flesh is cold and rotting. The sequence does not reveal whether murder, Hannan's absence, elapsed duration or another broken condition ended the protection. It does show that the chamber is not evidence for unconditional, permanent stasis. [RG 909](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0909.txt), [910](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0910.txt), [1626](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1626.txt).

**Visual locks:** Hannan's desired whole realm is damp, muted and organic: polished wet stone, coarse sand, mist, moss, rotting wood, sea air and upright Blackwood. The private chamber is cramped and geometric: rough masonry, a low black-copper dome, an inner Blackwood octagon, black water and sludge changing to steam, hardened mud and dry heat. Hannan's own flesh supplies burning, blackened blood, scorch and bodily horror. The battlefield loss of access has no special emitted colour of its own; the purple-crimson wall belongs to the incoming Letherii ritual, while the faint silver glow belongs to a separate answer among the Malazans. None of these palettes is a universal Emurlahn casting effect, and the scene never supplies a generic purple portal, clean shadow sphere or standard Edur spell glyph.

### Aptorians: Physical Demons, Chosen Loyalties And Layered Sight

#### Apt Is Not A Generic Shadow Summon

The first clear body description makes Apt a large, materially present demon rather than a silhouette with eyes. She stands close to nine feet tall while crouched, balances on two thin hind limbs and has one long, multi-jointed forelimb descending from a bifurcated chest. A hunched angular shoulder supports a sinuous neck and flat elongated head. Needle fangs line a swept-back jaw; head, neck and limbs are black, the torso dun grey, and one flat black eye shows awareness. Later views add slitted nostrils, a snake-like tongue, thick spiny bristles and a narrow projecting shoulder capable of carrying Panek. The apparent grin is anatomical, not evidence that she is perpetually amused or hostile. [DHG 176](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0176.txt), [235](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0235.txt), [441](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0441.txt), [443](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0443.txt).

Her motion combines awkward-looking anatomy with exceptional performance. She strides silently on three bony legs, maintains distance by choice, and can outpace earthly animals in speed and endurance. Looking at her too intently produces nausea for Kalam, described as an iron blade trying to cut granite; the passage records the observer's bodily response without identifying a deliberate aura or activated spell. She bleeds dark blood, trembles from deep punctures, resists touch when injured and requires no observed food or drink during the reported interval. Leoman's claim that she is brainless is contradicted by subsequent planning and conversation, but Sha'ik and Leoman's limited observations should remain attributed rather than erased. [DHG 176](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0176.txt), [178](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0178.txt), [231](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0231.txt), [232](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0232.txt), [234](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0234.txt), [235](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0235.txt).

Mappo and Leoman identify Apt as an Aptorian from Shadow and initially describe Shadowthrone sending such creatures as scouts. Yet ownership is not stable puppetry: Sha'ik claims Apt after the scout's capture; Apt later returns to Shadowthrone, has independently removed the crucified children and argues for their healing and use as servants. Her clicks and hisses carry detailed propositions that Shadowthrone understands. She asks to claim one child, chooses his altered eye and continues a self-appointed guardianship of Kalam. Shadowthrone complains, threatens and calculates advantage, but ultimately negotiates with her act rather than revealing it as his prior order. These scenes establish intelligence and consequential agency in Apt; they do not prove that every Aptorian has the same ethics, rank or freedom from compulsion. [DHG 20](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0020.txt), [21](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0021.txt), [176](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0176.txt), [441](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0441.txt), [442](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0442.txt), [443](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0443.txt), [444](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0444.txt).

#### Passage And Panek's Layered Perception

Apt uses openings made or maintained by others. She approaches Quick Ben's still-open portal and then slides with Panek into the Imperial Warren as the wound between realms closes; the scene does not show her creating either opening. She later emerges from shadows aboard the *Ragstopper*, but emergence alone does not identify a separate portal spell. Keep shadow-native movement, use of an available gate and autonomous gate creation as three different capabilities. [DHG 441](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0441.txt), [443](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0443.txt), [444](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0444.txt), [794](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0794.txt).

Panek's altered body is likewise specific. Shadowthrone forcibly heals the mutilated child at Apt's request, merging the eye sockets and forming one Aptorian-like eye; later Panek has a human body, large honeycomb-patterned eye, branching orbital ridge, broad fanged mouth and low rasping voice. In Shadow he sees a wall, trees and a ghost world through which Cotillion walks without awareness. Cotillion treats this as knowledge he lacks and asks Panek to teach him about the Shadow Hold and surviving old places. The observation supports overlapping or hidden structures perceptible to Panek. It does not prove that the entire realm is incorporeal, that his view is infallible or that all Aptorians and transformed children share it. [DHG 443](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0443.txt), [786](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0786.txt), [787](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0787.txt), [788](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0788.txt), [HoC 864](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0864.txt), [865](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0865.txt).

#### Combat Is Fast, Bodily And Finite

Apt survives repeated fighting with the Ryllandaras D'ivers but returns wounded and shaking. Against Pearl she lunges, uses the snapping jaw and sweeps him about twenty feet with the single forelimb. Against his larger Kenryll'ah demon, witnesses see Apt's lightning speed overcome greater mass while the fight tears apart a ship. These are observed matchups, not universal damage values or immunity to larger opponents. [DHG 233](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0233.txt), [234](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0234.txt), [235](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0235.txt), [794](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0794.txt), [795](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0795.txt).

Her final reviewed battle supplies a hard limit. Apt swirls from shadows, clamps her jaws onto Icarium's shoulder, rakes his torso with huge talons and rears to lift him. Icarium's single-edged sword severs her neck; black blood sprays, the body falls kicking and the jaws retain a death-grip. Nothing in the scene shows her dissolving, returning to Shadow or surviving bodily death. It proves mortality under this exceptional blow, not that an ordinary fighter can reproduce it or that no Aptorian spirit can have an afterlife elsewhere. [BH 1511](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1511.txt), [1512](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1512.txt), [1513](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1513.txt).

**Visual and audio locks:** Do not draw Apt as a conventional quadruped, a bipedal dinosaur, a black horse or an amorphous smoke creature. Her silhouette must retain two rear legs, one central/front limb, split chest, humped singular shoulder, long curved neck, flat elongated head and one large dark eye. Motion should look mechanically unfamiliar yet smooth and fast, with little footfall sound. Speech is rapid clicking, hissing and rasping, not human lip movement. Dark blood, wet bristles, sweat, punctures and the persistent physical corpse are scene-specific material cues. Sourceless flowing shadows belong to Shadow environments and arrivals, but Apt herself remains readable as flesh rather than a black particle cloud.

Open: Aptorian society, the Aptorian Lord, the demoness's earlier fall from favour, species-wide senses, reproduction and the exact mechanism of Panek's shared traits remain unresolved in the supplied scenes. "Concubine", "Lady", "Mother" and "son" occur in distinct speakers and contexts; they must not be flattened into one biological or political taxonomy without further evidence.

### Shadow Wraiths: Bound Dead, Coerced Labour And Unequal Forms

#### Identity Must Be Scoped To The Witness

In the Whirlwind fragment, Bidithal calls his surrounding shadow-wraiths torn souls from Kurald Emurlahn. This identifies that group within his newly sanctified temple and claimed fragment; it does not define every being compared to a wraith elsewhere in the books. The shapes flow through darkness, recoil from Kalam's drawn otataral knife, close around him on Bidithal's timing and attack after the priest departs. [HoC 904](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0904.txt), [905](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0905.txt), [906](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0906.txt), [907](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0907.txt).

The Lether campaign provides a narrower historical identification for many Edur-bound wraiths. Wither says he was a Tiste Andii killed during Scabandari's betrayal, later torn from ice through a flaw in Darkness and enslaved by his killers. He bargains to hide in Udinaas's naturally cast shadow and serve as unseen eyes, explicitly preferring chosen service and hoped-for escape to renewed capture. Udinaas later experiences a vision that corroborates the old battlefield but remains mediated by Wyval blood and his own altered state. Separately, Ahlrada Ahn identifies the forced wraiths as Andii dead from the betrayal, and the Kenyl'rah Lilac confirms both identity and compulsion. This converging testimony is strong for the campaign's enslaved cohort, but it does not make every Shadow wraith in every realm an Andii soldier. [MT 239](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0239.txt), [240](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0240.txt), [241](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0241.txt), [242](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0242.txt), [267](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0267.txt), [268](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0268.txt), [1045](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1045.txt).

Wither demonstrates that a wraith can retain memory, resentment, humour, deceit, desire and tactical agency despite binding. He can be only a voice in a narrow rock-shadow, a deeper smear in gloom, a mobile shadow with hands, or a more articulate apparition depending on scene and condition. He is not a template for the cognition or silhouette of tens of thousands of coerced wraiths. Nor does his bargain prove that any mortal can acquire a wraith by offering a shadow; Udinaas already carries exceptional blood and connections. [MT 239](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0239.txt), [240](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0240.txt), [RG 90](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0090.txt), [1523](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1523.txt), [1524](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1524.txt).

#### Work, Surveillance And War

The Edur deploy wraiths as coerced infrastructure, not merely attack spells. On raiding vessels they flicker over decks, prowl on all fours with long-clawed hands and swarm onto captured hulls; Trull distinguishes them from the separate entity that kills the Letherii crews. The wraiths then sail or deliver the emptied ships. Elsewhere they tear apart dead wood, guard entrances, mark Blackwood, carry supplies and make the army's continued advance possible after Letherii stores are stripped. These tasks show directed physical effects and large-scale logistics without explaining how much matter one wraith can move or how the binding command is issued. [MT 43](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0043.txt), [132](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0132.txt), [133](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0133.txt), [134](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0134.txt), [251](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0251.txt), [1055](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1055.txt).

Their surveillance can expose the observed scene to a master. Clip warns that bound wraiths are converging, dream of escape and serve as eyes for their Edur masters. This is explicit for those pursuers; it does not establish unlimited range, two-way speech or perfect perception through every wraith. Wither's earlier proposal to become Udinaas's hidden rearward eyes is a voluntary bargain designed to evade that ordinary control, not the same relationship. [MT 240](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0240.txt), [RG 303](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0303.txt).

#### Orphaned Shadows And Shadowthrone's Assigned Wraiths

Not every taskable shadow is shown with the Edur cohort's history. At an enormous stone gate inside Shadow, countless sourceless shadows spill or swarm around a swirling grey threshold. Cotillion warns that they have lost their masters and that anyone may serve as a replacement. Kalam's own shadow stretches toward them without his conscious order. This supports dangerous attachment-seeking behaviour at that gate, not a universal rule that every mortal shadow is sentient or that all masterless shadows are Andii dead. [HoC 289](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0289.txt), [290](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0290.txt).

Shadowthrone also commands small groups of articulate wraith servants in the mortal world. Three follow his gesture, assess Kalam's condition, question an order, lift the assassin by his limbs, carry and arrange his weapons, obey path restrictions, and finally flee when dismissed. The sequence proves directed speech, physical handling and imperfect obedience for these three. It does not identify their origin or show a summoning rite. Shadowthrone's joking insult that they are brainless is not an anatomical finding. [BH 1486](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1486.txt), [1487](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1487.txt), [1488](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p1488.txt).

At the displaced farmstead, another assigned group claims buildings, protects livestock and imports every scrap of feed. The narration says Shadowthrone dispatches them after discovering the accidentally captured site; they did not create the displacement. Their ability to preserve animals remains incomplete because the rooster dies in a realm without dawn. This is further evidence for taskable labour and material transport, not proof that these servants share Wither's captivity, battlefield vulnerabilities or Tiste identity. [RG 369](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0369.txt), [370](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0370.txt).

#### Vulnerability Is Contextual, Not A Single Damage Type

At Bidithal's temple the wraiths initially flinch from an otataral long-knife. Kalam then cuts attacking wraiths into writhing pieces with both knives while Cotillion stands at his shoulder; the narration explicitly credits both the sufficient weapon and timely god. This supports material interaction and an anti-magic contribution but cannot isolate which blade caused every wound or promise that any otataral wielder can clear a host alone. [HoC 904](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0904.txt), [907](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0907.txt).

Ahlrada says ordinary Letherii iron is fatal to the campaign's bound Andii shades, against which they have no defence. During the great battle, however, Udinaas perceives dread compulsion driving a low flood of terrified wraiths beneath colliding sorceries; Letherii spheres destroy them by the hundreds, and he later estimates fifty or sixty thousand obliterated. His number is an immediate estimate, not a counted casualty roll. The scene shows expendable mass coercion and catastrophic magical destruction, not a standard spell radius or proof that all Letherii steel and magic affect every ghost identically. [MT 1045](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1045.txt), [1114](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1114.txt), [1115](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1115.txt), [1117](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1117.txt), [1121](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1121.txt).

Wither later uses shadow hands to choke Udinaas and is blown into shreds by Seren's focused will immediately before she attacks Clip with focused Mockra. The sequence supports a mind-linked magical assault against this wraith, but the narration does not label the first strike with a formal spell name or state whether shredding is permanent destruction. Do not turn it into a guaranteed generic Mockra exorcism. [RG 1523](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1523.txt), [1524](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1524.txt).

**Visual and audio locks:** Use irregular, unstable bodies rather than one uniform translucent ghost sprite. Massed raiding wraiths flicker, crawl low on all fours and reach with long-clawed hands. Wither can be nearly invisible in a crack, a dark smear, a whisper or shadow hands. Bidithal's temple group flows in darkness and screams inhumanly when cut. On the battlefield thousands become a terrified low flood driven toward much brighter and larger sorcerous collisions. Black mist, flowing darkness and shredded fragments are supported in selected scenes; glowing purple humanoids, uniform chains and identical faces are not. A more corporeal ancient apparition surrounded by wraiths in [MT 252](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0252.txt) and [253](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0253.txt) must not be silently recoloured into the common bound servant model.

Open: the exact rite of binding, who performed each historical capture, whether all campaign wraiths share one command architecture, what survives apparent obliteration, how Bidithal acquired his local host, and the origin of Shadowthrone's servants and the gate's masterless shadows remain unresolved. The reviewed scenes now establish the taxonomic boundary: similar taskability is not sufficient evidence of common identity.

### Hounds: Bodies, Allegiances And Competing Origins

#### The Seven Are Individuals, Not Interchangeable Summons

The earliest identification gives seven Hounds in service to High House Shadow, but later scenes supply distinct bodies, names and behaviours. Gear enters Tattersail's room with yellow-flame eyes, high shoulders, black lips, old power and thumb-length luminous canines. He tears through outer magic, is stopped but not destroyed by layered wards, becomes vulnerable while resisting Hairlock's assault on his soul, bleeds when Chance pierces him and escapes through a dark rent that opens with a tearing sound. This is a physically consequential transition by one Hound under exceptional interference, not a generic incorporeal shadow-creature rule or proof that ordinary steel bypasses Hound magic. [GotM 130](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0130.txt), [163](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0163.txt), [164](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0164.txt), [165](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0165.txt), [166](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0166.txt).

At Tremorlor, the surviving five appear pony-tall. Pale, sightless Blind leads; Baran is her mate; Gear and Shan flank; Rood is identified as pack leader. Shan is sleek, black, crimson-eyed and moves more like an assassin than the scarred brawlers around her. Baran can strike Pust with blurring speed, while the pack responds to unfamiliar danger with attention rather than mindless attack. These traits belong to named individuals and this encounter. They do not establish one common coat, eye colour, sex, scar pattern or combat role for all Hounds. [DHG 649](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0649.txt), [650](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0650.txt).

Later observation reinforces individuality. A desert arrival presents several different eye colours and an acrid, pungent smell; the surrounding animals fall silent or flee. The Hounds settle rather than attack and Cotillion says they are passing through. In another hunt, three feint away while a fourth seizes the last Dejim Nebrahl alive, demonstrating coordinated intent rather than automatic killing. Dejim infers from the spared life that they have a master with a purpose; his inference agrees with the staged capture but does not reveal every command or the captive's final use. [BH 775](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0775.txt), [776](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0776.txt), [837](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0837.txt).

#### Death, Dragnipur And Paran's Blood

Rake kills Doan and Ganrod with Dragnipur after the pack attacks him. Their blood boils into ash, Paran experiences chains and wheels, and Shadowthrone asks whether there is release; Rake answers that there is none. This is their state as understood at the end of the first-book scene, not the final account of their entire route. The remaining Hounds withdraw rather than being destroyed with them. [GotM 464](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0464.txt), [465](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0465.txt), [466](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0466.txt), [467](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0467.txt).

Paran later carries Hound blood and, while confronting the presence speaking through Nightchill, says he has realized that the two slain Hounds returned through Dragnipur to the Warren of Darkness and that he could call them back. The replying voice warns that he does not understand what he threatens and frames the sword's contents as secret. Record Paran's unusual blood connection, his claimed realization and the warning together. The passage supports neither routine Hound resurrection nor a general blood-summoning technique, and it does not make every Hound a creature of Kurald Galain in every sense. [MoI 661](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0661.txt), [662](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0662.txt), [663](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0663.txt), [664](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0664.txt).

#### Masters, Old Commands And Limited Obedience

Shadowthrone can dispatch the pack, Cotillion accompanies it and the Hounds carry out directed tasks, but allegiance is not written as total puppetry. Traveller greets named Hounds physically and reads sorrow and longing in Baran; Shadowthrone offers their guidance, while Cotillion chooses Shan to lead. The two gods later agree that the older Hounds would not have protected them if Traveller attacked. Agency, old loyalty, present service and momentary tasking must therefore remain distinct. [TTH 282](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0282.txt), [283](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0283.txt), [286](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0286.txt), [287](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0287.txt).

When Tulas approaches, Shadowthrone says an Edur who knows the old commands may be enough to cause trouble. Tulas calls them his Hounds, recognizes the two missing members and offers his hands; the pack surrounds him but does not approach. The reunion shows recognition and competing historical claims, not a successful transfer of command. Much later Tulas senses Hounds wandering the broken fragments of Emurlahn and calls them his, while Silchas calls Shadowthrone their new master and Tulas immediately says the usurper commands nothing. Silchas qualifies that with "not yet" and admits a larger game exceeds their understanding. Preserve the disagreement: sensing, historical attachment, present service and sovereign command are not one status. [TTH 1061](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1061.txt), [1062](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1062.txt), [1063](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1063.txt), [1064](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1064.txt), [TCG 949](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0949.txt), [952](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0952.txt).

#### Deragoth And Hounds Of Light Are Separate Packs

The Deragoth are not larger Shadow Hounds. The reviewed accounts call them Hounds of Darkness, place them before Dessimbelackis's use of their last survivors as vessels, and show them as hump-shouldered, broad-headed, extremely fast physical predators. Mappo later attributes their shaping to a plains-bear bloodline and the Hounds of Shadow to ancient ay blood. His explanation is knowledgeable character testimony, not an anatomical dissection, but it directly rejects a single upgraded-canine family. [HoC 793](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0793.txt), [BH 707](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0707.txt), [721](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0721.txt), [DoD 1290](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1290.txt).

Pallid and Lock first appear beside the five surviving Shadow Hounds as bone-white, onyx-eyed, leaner and longer-necked, with dark blue skin visible beneath scarred short hair. Shadowthrone claims to have summoned replacements, Cotillion denies it, Traveller proposes the fabled Hounds of Light and the scene leaves their arrival unresolved. They accompany the pack but are not thereby transformed into Shadow Hounds. [TTH 282](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0282.txt), [286](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0286.txt), [287](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0287.txt).

The later Darujhistan event explicitly names ten Hounds of Light. Shafts and flashes of light accompany their arrival; the pack includes Pallid, Lock and eight named others with major differences in mass, proportions, age, reproductive history, scars, fangs and collars. They come for Dragnipur on behalf of an unnamed master in the immediate narration and are ultimately left dead after a battle involving multiple exceptional combatants and warrens. Shadowthrone and Cotillion confirm that the appearance of ten rather than two was unexpected. This is not a standard Light summoning, not proof that all ten are albino copies, and not a fair baseline for ordinary characters. [TTH 1393](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1393.txt), [1394](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1394.txt), [1404](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1404.txt), [1405](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1405.txt), [1484](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1484.txt), [1485](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1485.txt).

Cotillion's intervening meditation proposes a light-dark-shadow triad and links Lock and Pallid, Deragoth and Shadow Hounds through shape and reflection. The narration then undercuts the simplification by locating it in a mind that needs simplification; Cotillion calls his own theories insubstantial and Shadowthrone disputes parts of them. Use the passage as explicit thematic and character-level speculation, not a settled creation diagram. [TTH 1059](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1059.txt), [1060](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1060.txt), [1062](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1062.txt), [1063](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1063.txt).

**Visual locks:** Hounds are massive but not one sprite recoloured three times. Shadow individuals vary in coat, eyes, scars, build and movement; Gear's transition uses a cold, tearing dark rent; the Dragnipur deaths add ash, chains and wheels from that sword's state rather than a general death VFX. Pallid and Lock show white hair over dark blue skin, while the later Light pack ranges from white to silver and includes jewellery, age, sex and body-history distinctions. Deragoth have bear-derived breadth, humped shoulders and crushing physical mass. Light shafts belong to the Darujhistan arrival; they do not glow continuously by rule.

Hood's later account credits the two usurpers with reawakening Emurlahn's remnants, then seeking knowledge through warrens and Holds and assembling allies. He also warns against reading the outcome as evidence that everything was planned in advance. This is his retrospective account of reawakened remnants, not confirmation of a completely reunited realm. [TCG 740](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0740.txt), [741](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0741.txt).

In another late scene, Tulas says he senses his Hounds wandering broken fragments. His claim that the new ruler commands nothing is met by Silchas's qualification and an admission that a larger game exceeds their understanding. When asked what happened to the Throne, Silchas gives an evasive answer rather than a factual account. Keep these voices and uncertainties intact; neither absolute impotence nor full territorial control follows from this exchange. [TCG 949](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0949.txt), [952](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0952.txt), [954](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0954.txt).

Open: remaining sundering witnesses and relative chronology, additional Edur users and Hound episodes outside the reviewed sequence. The later Edur access audit now distinguishes renewed pure healing, a cohort unable to reach an awake realm, Hannan's personal exception and a failed or conditional stasis protection; it does not establish every user's state. Silanda's discovery, bound souls, first wound, Kulp passage and later mixed-residue diagnosis have a bounded scene audit; the original attack, exact author of each layer and full time mechanism remain unresolved. The throne sequence and the HoC Whirlwind fragment/convergence are likewise bounded, not whole-topic locks. The existing first-book-era game concepts are not authority for any of these histories.

---

HRA / ADAPTACE

Use for:

- unstable shadow terrain
- ancient Edur scenes
- Shadowthrone/Cotillion interventions
- realm fragments
- hidden prisoners/chains

## Kurald Thyrllan / Kurald Liosan

KNIHY / KANON

Confidence: `scene-audited` for the selected uses below, not a resolved universal genealogy of Light/Fire. This joint retrieval heading is not proof that every occurrence of the two names has identical meaning. Thyr is separately named in the [HoC glossary, 989](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0989.txt).

### Priest, Source And Actual Working

Onrack calls Jorrude a warrior-priest rather than a sorcerer and warns that a granting entity may be replaced without its followers knowing. His account links Tellann with Thyrllan and reports bonecaster incursions. These are an informed character's explanations, not permission to classify every practitioner by race or to assert that all divine power is secretly counterfeit. [HoC 528](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0528.txt), [529](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0529.txt).

In the actual gate ritual, Jorrude kneels within prepared geometry. Golden fires flicker beyond the circle, grow together, then rise as walls when he cuts his palm. Trull's blood, Monok Ochem's Tellann and the different participants' intentions all matter. The resulting opening has branching, spiralling paths and chaotic grey fire between them. Onrack and Trull escape; other Imass enter Thyrllan. This is a mixed and disrupted ritual, not a single-user Thyrllan gate with a universally prescribed blood cost. [HoC 533](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0533.txt), [534](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0534.txt), [535](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0535.txt), [536](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0536.txt), [537](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0537.txt).

The outcome must not be abbreviated as the death of Osric. L'oric returns with his dying familiar and reflects on the maintained deception and the Imass attack. The slain protector is that familiar; later Osric speaks directly with him and disputes his assessment of the realm's vulnerability. Loss of a protector is not automatically loss of the entire warren or confirmed defeat of its presumed god. [HoC 558](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0558.txt), [559](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0559.txt), [794](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0794.txt).

### Defence And A Lighted Route

L'oric's tightly held inner Thyrllan defences prevent a stab from being fatal, but the blow still knocks him down and he bleeds. This is protection with a limit, not immunity to weapons. The text supplies no glowing shield outline or coloured armour. His subsequent use of the blood situation and Greyfrog's response must not become an unnamed universal Thyrllan summon without its own source audit. [HoC 891](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0891.txt), [892](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0892.txt).

Seren's later journey passes an inky gate before reaching a clear landscape under a white/pearlescent sky, with stones and long-dead trees. Dusk changes through pink, purple and blue into black. Asked why there is light, Clip calls their route Kurald Liosan and attributes it to Father Light. Udinaas sees petrified trees and no constructed road; Clip's term need not imply a paved highway. Record the observed route and his explanation together, without concluding that all of Galain has a sun or that every Thyrllan passage is a furnace. [RG 1158](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1158.txt), [1165](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1165.txt), [1166](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1166.txt).

### Visual And Naming Boundaries

- Golden peripheral flames and walls: specifically Jorrude's contribution to the HoC rite. The grey miasma, Tellann winds and branching passages are part of a mixed event, not one pure Light palette.
- Defensive layers: a narrated protective effect with injury still present; no specified public glow, geometry or tint.
- Lighted route: a pale sky and gradual colour changes, petrified vegetation and a contrasting dark entrance. These are environment details, not a light projectile or a mandatory casting animation.
- Reforging accounts for Gesler and Stormy already retain their speakers' alternatives in the Thyr and Telas chapters. Their exceptional condition does not establish a safe initiation procedure, free immortality or ordinary mage access.

### First Shore And Lightfall

#### What Is Physically There

The First Shore is not merely a name for a spell effect. Yan Tovis and Yedan Derryg reach a landscape within Darkness: a blackwood forest gives way to sward, bank and beach beneath an onyx, starless sky streaked by pewter cloud. The beach shines, but its fine incandescent grains feel cool rather than hot. What first resembles driftwood is revealed as long bones, and Yedan identifies the sand itself as bone worn down by the repeated action of the border. The place therefore combines natural-looking terrain with the remains of an immense and prolonged destruction. [DoD 1105](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1105.txt), [1106](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1106.txt), [1132](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1132.txt), [1133](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1133.txt), [1134](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1134.txt).

Lightfall occupies the place where an ordinary coast would have a sea. It rises vertically like a wall; waves seem to roll downward and foam along the strand. Yan explicitly rejects water as its substance and understands it as light. At different distances and moments it is described as incandescent, opaque and liquid-like, with streams, swirls and cascading motion. These comparisons establish movement and apparent density without turning Lightfall into literal water. The wind immediately beside it is dry, and Withal later finds no sea breeze coming from it. [DoD 1133](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1133.txt), [TCG 194](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0194.txt), [TCG 331](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0331.txt), [332](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0332.txt).

The brightness is not empty. Yan and Yedan perceive faces and a multitude of trapped figures in the depths. Yan hears doomed voices beneath its surface and interprets an entire civilization held in torment. Much later, defenders continue to glimpse faces and hands seeming to press out through the wall. Record the perceptions and their horror, but do not claim that every observer sees the same depth or knows the identities and metaphysical condition of all figures. [DoD 1136](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1136.txt), [1137](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1137.txt), [TCG 190](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0190.txt), [191](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0191.txt).

#### Approach, Pressure And Recognition

The approach through Darkness has a bodily cost for these two Shake. Both bleed from the face or nose while a painful pressure builds in their skulls. Their vision in darkness is unusually acute, yet the pressure interferes with it. Yedan says the assault does not come from whatever waits ahead and later attributes it to Mother Dark's return, predicting that it will ease. The bleeding and pain are observed; their ultimate cause is Yedan's interpretation and must remain attributed. They do not establish a universal entry tax for Kurald Galain or the First Shore. [DoD 1105](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1105.txt), [1106](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1106.txt), [1107](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1107.txt), [1140](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1140.txt).

Yedan recognizes Kharkanas and the Shore with knowledge that Yan does not share. The later narrative repeatedly connects his certainty to inherited blood and returning memories, but it never supplies a clean instructional map available to ordinary travellers. At the Shore, time is said to dissolve close to the Sea, and Yedan returns carrying a Hust sword that has been repaired in its depths. These are exceptional route and lineage conditions, not evidence that Lightfall is a public forge, that any broken weapon can be immersed safely or that anyone can navigate the boundary by sight alone. [DoD 1133](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1133.txt), [1137](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1137.txt), [1332](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1332.txt), [1333](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1333.txt), [1334](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1334.txt), [1335](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1335.txt).

#### History As Memory, Tradition And Argument

Yan calls this the true border with Thyrllan and the shore between Dark and Light. Yedan answers with a compressed account of Mother Dark and Father Light, the Shake, Shadow and attacks from both sides. The siblings argue over what the old relationship meant and who betrayed whom. This exchange is indispensable evidence for Shake memory and self-understanding, but it is not an omniscient creation account. Its claims must remain attached to Yan, Yedan and the memories returning to them. [DoD 1134](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1134.txt), [1135](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1135.txt), [1136](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1136.txt), [1137](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1137.txt).

Their account of the last defence is likewise framed as inherited story. The Watch is said to have held while the Shake withdrew; Blind Gallan opened his Road, reportedly at the command of the badly wounded Silchas Ruin. A woman with a broken Hust sword cast it into the light. The narration repeatedly uses the language of what is said or remembered. Preserve the event sequence as tradition until separately corroborated; do not silently promote Gallan's speech, Silchas's command or every motive in the tale to objective history. [DoD 1137](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1137.txt), [1138](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1138.txt), [1139](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1139.txt), [1140](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1140.txt).

#### Barrier, Scar And Wound

Lightfall is broadly a dividing wall, but the defence takes place at an exceptional weakness. Yedan tells Yan that the Road emerges onto a roughly thousand-pace stretch where an ancient wound has scarred and thinned the barrier, making passage possible. Treat that measurement and diagnosis as his strategic knowledge. It does not establish that the whole wall is equally permeable or that Road, Shore, wound and Lightfall are synonyms. [TCG 189](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0189.txt), [190](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0190.txt), [191](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0191.txt), [192](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0192.txt).

Dragon fire changes that weakness visibly. A pass leaves a dull stain spreading downward while the brighter edges recover. A later impact strikes like a fist: light sprays like blood, red cracks spread, and a breach opens at the base through which spear points and then soldiers emerge. These are witnessed stages of a draconic assault on an existing scar. The blood and wound language is both visually concrete and metaphorical; it does not prove that Lightfall is biological tissue or that ordinary flame can produce the same result. [TCG 333](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0333.txt), [334](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0334.txt), [335](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0335.txt), [336](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0336.txt).

After the first major probe is repulsed, Yedan sees the opening as a blackened, weeping mar that has not yet healed. During a later battle he enters it. Inside, cascading streams of light blind him; direction becomes uncertain enough that a wrong step could deliver him onto the Liosan plain. He feels the wound's sharp pain and its desperate movement towards healing. He can still meet a creature coming through and eventually emerge, but his success depends on his exceptional orientation and does not make the wound a safe corridor. [TCG 487](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0487.txt), [492](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0492.txt), [493](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0493.txt), [630](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0630.txt), [631](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0631.txt), [632](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0632.txt), [635](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0635.txt).

Physical collision alone does not behave like the focused assault. A veered Liosan dragon carrying Yedan crashes repeatedly into Lightfall with thunderous concussion, but the wall remains a surface against which wing and body collapse. This supports formidable resistance in that scene, not absolute invulnerability to every power. The same battle already shows the old scar opened by concentrated draconic force. [TCG 805](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0805.txt), [806](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0806.txt), [807](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0807.txt).

#### Queen, Shore And The Price Of Defence

Yan experiences a voice within herself that she associates with the Shore. It demands flesh and bone and urges surrender or kneeling. The witches state that the queen must kneel to sanctify the Shore, while Yan challenges both the demand and the inherited office imposed on her. This is a collision of internal experience, ritual assertion, lineage and political refusal. It must not become a verified law that Lightfall consumes a fixed quantity of blood or that every magical barrier needs a kneeling monarch. [TCG 194](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0194.txt), [195](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0195.txt), [196](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0196.txt), [197](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0197.txt), [198](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0198.txt).

At the final stand Yan does kneel, but the narration is explicit about the object of that act: she kneels to her remaining people, not to the First Shore. She then rises and rejoins their line. The distinction is central to the scene's meaning. A later adaptation must not convert her gesture into compliance with the coercive voice merely because the physical posture is the same. [TCG 803](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0803.txt), [804](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0804.txt), [805](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0805.txt).

The defence is sustained by bodies, discipline and sorcery rather than an autonomous wall solving the battle. Breaches admit ordered Liosan infantry, Hounds and Soletaken. Shake, Andii and Letherii defenders are exhausted and killed in large numbers; the witches draw power from Yan to lash at dragons. At the climax three Andii veer as darkness blooming like black smoke under water, while more Liosan veer in blinding white light. Those opposed transformations belong to the participants and their draconic forms, not to Lightfall's own default animation. [TCG 608](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0608.txt), [609](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0609.txt), [805](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0805.txt), [808](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0808.txt).

#### End State And Visual Locks

The surviving defenders hold the First Shore, and arriving Andii drive surviving Liosan back through the wound. The strand is carpeted with bodies; only a fraction of the Shake remain, and the Andii kneel to them. These scenes establish the defence's outcome and human cost. They do not, in the reviewed passages, explicitly confirm that Yedan's earlier plan to use captured draconic life to seal the wound was completed, nor do they explain the final long-term state of the scar. [TCG 819](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0819.txt), [820](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0820.txt), [821](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0821.txt), [822](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0822.txt), [823](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0823.txt), [824](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0824.txt).

Stable visual anchors are therefore limited but strong: blackwood and starless Darkness behind the defenders; a cool, luminous beach made from ground bone; long bones mistaken for driftwood; a vertical, moving wall of opaque light; indistinct figures within; one dark, injured breach; and battle damage accumulating on the strand. Variable or scene-specific cues include green light flashing on the recovered Hust sword, red cracking under one draconic strike, rain-like fall from the wall, white fire around a particular Liosan dragon, and black or white veering effects. Do not flatten the whole location into a single white-gold palette, ordinary surf, a clean portal frame or a generic heaven-versus-hell image.

Still open: the full independent history behind Yan's and Yedan's inherited memories; the identities and condition of all figures within Lightfall; the precise origin and first making of the border; the mechanism and final state of its wound; all routes made by Gallan; and the exact relation among Thyrllan, Liosan, Father Light and draconic fire across other witnesses. The First Shore is now scene-audited as a bounded late-series dossier, not cosmologically locked.

---

HRA / ADAPTACE

Use as:

- extreme light/fire realm hazard
- ascendant forging/exposure
- late-campaign special condition

## Omtose Phellack

KNIHY / KANON

Confidence: `scene-audited, bounded; cosmology remains witness-dependent`

### Identity, Reach And Survival

Omtose Phellack is repeatedly identified as Jaghut Elder sorcery and is strongly associated with ice, but the novels do not reduce it to an elemental projectile school. Tool places it beside Tellann as an Elder power of the same broad age or "flavour" and explains that the contact between the two lets a T'lan Imass reach Raest's hidden barrow. That is a relation between warrens in a particular operation, not evidence that Tellann users may freely cast Omtose or that the two are interchangeable. [GotM 437](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0437.txt), [441](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0441.txt).

Raest's prison is concealed inside Omtose Phellack and secured by wards and seals. The Finnest holding much of his power is described as a self-contained Omtose Phellack warren, while Lorn's Otataral sword can deaden its aura only incompletely. Omtose therefore appears as place, enclosure, working and vessel-linked power; those functions must not be flattened into one reusable "ice spell." [GotM 544](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0544.txt), [565](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0565.txt), [580](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0580.txt).

The warren is neither omnipresent nor safely available. On waking, Raest senses Omtose absent from the land above as an airless void. In a later account Quick Ben says it has been breached and remains under siege by the T'lan Imass whenever unveiled, then offers the defeated Jaghut a hidden place where it might survive and heal. These are character statements tied to their scenes, but together they establish damage, concealment and historical pressure as central to Omtose's late condition. [GotM 580](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0580.txt), [MoI 1116](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1116.txt), [1117](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1117.txt).

### Ice, Stasis And Destruction

Omtose can preserve and imprison on enormous scales. At the submerged K'Chain Che'Malle complex, Icarium calls the water "dead ice" and "dead blood" and concludes that an unveiling caught a flying mechanism unawares, freezing its occupant and preventing escape. His reconstruction is informed interpretation, not omniscient narration; the observed result is still a massive, ancient enclosure in unmoving cold. [BH 216](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0216.txt), [217](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0217.txt).

The same enchantment is not absolutely indestructible. Icarium and Mappo infer that spilled Eleint blood and perhaps Otataral broke part of the Jaghut working around Sorrit. The text presents possibilities, not a settled dispelling formula. Omtose must therefore resist ordinary force without becoming universally immune, while blood or Otataral interactions remain exceptional and scene-gated. [BH 343](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0343.txt), [344](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0344.txt), [345](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0345.txt).

In direct battle Omtose is bodily and catastrophic. Raest's power collides with Starvald Demelain and Kurald Galain in a maelstrom that reduces ground to ash; contact surges through a dragon's limb, breaking bone and boiling blood. Much later, fourteen undead Jaghut meet K'Chain Nah'ruk while frigid air crackles around them, bitter gusts thicken the oil on a K'ell Hunter's hide and the Hold of Ice answers impacts by bursting flesh into frozen fragments. These are exceptional users and convergence-scale scenes, not baseline damage values for an ordinary caster. [GotM 584](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0584.txt), [595](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0595.txt), [DoD 795](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0795.txt), [796](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0796.txt).

Omtose can also sustain a ruined body. After Raest has been burned, torn and crushed, the warren alone keeps his shattered remains upright; he expects the Finnest to let him remake his body. The scene supports magical persistence and anticipated reconstruction by this Tyrant with his own stored power. It does not establish a general Jaghut healing spell or automatic resurrection. [GotM 617](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0617.txt).

### Climate, History And Moral Context

Late in the series, Sandalath links melting ancient ice fields, disordered seas and changing seasons to Omtose's rituals of ice. This is her explanation within a wider climate discussion, not a complete scientific account of every flood or drought. It does, however, require Omtose to be represented at landscape and historical scale, with consequences that can persist far beyond an individual casting. [DoD 416](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0416.txt).

### Felash: Mortal Use, Misidentified Destination And Hood's Gate

Felash provides a late mortal-access case without making Omtose an ordinary human school. Her earlier working leaves frost on driftwood, moving ice in the shallows and a ship nested in an iceberg; freezing bilge water splits the vessel's boards. The cold remains intense after the casting and is physically dangerous to allies as well as enemies. Felash calls ice, bitter cold, desiccation and enervation the common manifestation, then speculates that they are only applications of a broader force. When pressed, she admits that her wider model is theoretical. Keep the observed freeze and her magical education separate from the unverified cosmology. [TCG 309](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0309.txt), [310](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0310.txt), [312](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0312.txt), [313](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0313.txt), [315](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0315.txt).

Felash then feeds a passage with Omtose and sends her armed handmaid through. The opening arrives with a thunderclap, trembling sand and a huge white cloud, but the traveller lands in a damp, dark forest containing armed six-limbed demons, ravines, apes and aggressive voles. She returns with a ship, after which Equity rejects the claim that the destination was Omtose itself: in her assessment, an Omtose-powered ritual opened upon another realm or warren. This is a hard routing boundary. A gate's power source, its destination and the traveller's encountered ecology cannot be treated as one label. [TCG 316](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0316.txt), [317](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0317.txt), [318](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0318.txt), [371](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0371.txt), [372](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0372.txt).

Equity also disputes Felash's explanation of access: she says a non-Jaghut cannot simply bargain with Omtose and requires blessing or personal intervention. The scene does not independently reveal who granted Felash access, so the requirement remains informed character testimony rather than a named patron lock. When Equity demands that Felash open the route again, bitter cold floods out, sand crackles, and an enormous towering gate erupts through billowing icy air. Its odour becomes sweetly rank with death and Hood stands at the threshold. Hood steps through and the gate closes behind him. This directly proves a successful Omtose-powered arrival by a Jaghut of exceptional history; it does not prove that Felash controls Hood, that every Omtose gate reaches him or that the forest journey and this threshold share a destination. [TCG 371](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0371.txt), [372](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0372.txt), [373](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0373.txt), [374](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0374.txt).

The Jaghut context is morally essential. Omtose is used by tyrants such as Raest, but the books also show Jaghut families, hunted children, solitary protectors and undead Jaghut fighting a final battle. Do not encode "Omtose user" as "evil ice mage," nor convert the Imass-Jaghut wars into a clean elemental faction conflict.

### Sensory And Visual Locks

Stable anchors include frost-crusted objects, numbing cold, still or dead-looking water, ancient ice, breathless absence, frigid air that crackles and cold that enters matter deeply enough to alter flesh, blood or machinery. At large scale use weight, arrested motion, opaque depth and old pressure rather than showers of decorative snow. Blue light, crystalline missiles, circular runes and white mist are not universal book facts. Ash belongs to particular clashes or surrounding destruction, not Omtose's default palette.

The late gate scenes add three bounded public cues: a thunderclap and white cloud for Felash's unstable first passage; persistent environmental freezing that damages a real ship; and, for Hood's arrival, crackling sand, billowing icy air and a rank death smell within the cold. Do not merge them into one mandatory portal animation.

Do not contradict:

- Do not make Omtose Phellack ordinary cold damage with a Jaghut label.
- Do not give it freely to non-Jaghut casters because another warren touches or detects it.
- Do not treat every ancient ice field as a consciously maintained spell or every climatic change as proven Omtose failure.
- Do not make Otataral an automatic off-switch; the cited interactions are partial, inferred or exceptional.
- Do not turn the Finnest, Raest's bodily persistence or the undead Jaghut host into normal class abilities.

---

HRA / ADAPTACE

Use as:

- Jaghut scenario power whose owner, motive and historical state matter as much as raw strength.
- Persistent stasis terrain: arrested water, sealed chambers, preserved threats and structures trapped inside ancient ice.
- A slow pressure model rather than routine burst damage: deep cold, movement loss, brittle material, obscured routes and mounting systemic failure.
- Rare prison or containment objectives whose release may be more dangerous than their destruction.
- Visual adaptation may use restrained blue-grey, green-grey or colour-drained ice, but colour is an art decision unless a specific cited scene supplies it.

## Tellann

KNIHY / KANON

Confidence: `scene-audited, bounded; origin testimony remains attributed`

### Elder Path, Land And Imass Access

Tellann is the Elder power most consistently bound to Imass and T'lan Imass history. Tool states that Tellann touches Omtose Phellack and uses that relation to reach Raest's otherwise lost barrow. In Seven Cities, Sormo E'nath compares pre-Seven land spirits at an open sacred place to Tellann, and Kulp immediately reads that identification as danger involving T'lan Imass. The comparison links Tellann with old land and spirits without proving that every land spirit belongs to the warren. [GotM 437](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0437.txt), [441](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0441.txt), [DHG 153](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0153.txt).

Access depends on identity, condition and context. Pran Chole moves when the Tellann warren engulfs him, but Onrack cannot extend his Tellann powers or reach his kin inside the hostile Nascent without a Bonecaster beside him. Tellann is therefore capable of movement and contact, yet it is not a universal fast-travel channel possessed equally by every T'lan Imass. [MoI 13](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0013.txt), [HoC 299](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0299.txt).

The Trygalle Trade Guild supplies a second limit. Haradas asks Silverfox for permission to use Tellann because it remains uninfected, but she warns that violence and risk still exist within it; the guild treats that danger as part of its price and claims it has already found the means to fashion a portal. Silverfox's conclusion that unusually capable High Mages must lead the guild is her inference. No portal is opened in the exchange, and neither permission nor technique becomes public access. [MoI 843](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0843.txt), [844](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0844.txt), [845](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0845.txt).

### The Ritual And The State Of The T'lan Imass

The Ritual of Tellann cannot be separated from the warren's meaning. Before it occurs, Pran Chole describes a Gathering and a chosen immortality for war; Kilava calls the choice madness and breaks kinship ties to escape it. Later books expose its result more starkly: living souls sealed into lifeless bone and flesh, with endless duty, memory and the possibility of dissolution as the closest thing to escape. This is a collective historical transformation, not a necromancer's summon, a species-wide natural trait or a buff that a player may toggle. [MoI 14](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0014.txt), [HoC 299](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0299.txt), [DoD 867](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0867.txt).

The binding admits exceptional ruptures, but they remain exceptional. Raraku is said to have restored a T'lan Imass spirit's soul and broken Tellann's chains. Onrack, estranged from the Ritual, can still be affected by Tellann-linked persons and workings without representing the ordinary state of his kin. Record who is bound, unbound, clanless, flesh-restored or otherwise altered; never apply one T'lan Imass state globally. [HoC 783](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0783.txt).

### Heat, Fire, Life And Mixed Rituals

Tellann is associated with fire, but its manifestations are broader and older than a flame arsenal. During the Nameless Ones' release rite, Tellann follows an invocation about surviving Imass bloodlines: the immediate effects are fire in the heart, a drumming of life and cold flesh growing warm. This is one stage inside a twelve-part ritual, so it does not prove that Tellann universally restores life or warms corpses. It does establish heat and renewed bodily force as possible Tellann sensations. [BH 21](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0021.txt), [22](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0022.txt).

In Jorrude's mixed gate rite, Monok Ochem stands in winds of Tellann while other Imass disappear down a tunnel of fire. Around him are Thyrllan walls, blood, spiralling passages and grey Chaos. The wind and tunnel belong to a multi-power event; they do not license a generic Tellann portal animation or make every surrounding flame Tellann. Onrack's contact with Trull's blood also restores overwhelming pain to flesh that had forgotten it, but the text ties that moment to blood, oath and Onrack's estranged ritual state rather than identifying a normal Tellann effect. [HoC 535](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0535.txt), [536](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0536.txt).

Tellann can also mark a place through life rather than visible burning. When Tellann commands the ground around Monok Ochem's prepared circle, tundra flowers erupt from mud together with lichen and moss, and blackflies swarm low above it. The scene supports sudden cold-climate growth and ecological occupation at that location. It does not establish a general crop-growing spell, permanent biome conversion or harmless nature magic. [HoC 531](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0531.txt).

At Itkovian's barrow, a faint emanation of Tellann keeps the immense accumulation of offerings intact and every object immovable. The effect follows gifts laid by the T'lan Imass and then by mortal soldiers; it is preservation, memorial and collective acknowledgement at once. Treat it as a particular consecrated outcome, not proof that every Tellann user can lock arbitrary inventory or make any structure indestructible. [MoI 1140](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1140.txt).

The relation among Tellann, Telas and other fire powers must remain explicit rather than collapsed. At Coral, Korlat calls High Telas a child of Tellann while observing Tayschrenn's golden burning wave. Elsewhere speakers group Tellann, Telas, Kurald Liosan or the Hold of Fire when explaining extraordinary reforging. Those descriptions establish historical and conceptual relations, not a single interchangeable spell list. [MoI 1068](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1068.txt), [1069](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1069.txt), [RG 1395](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1395.txt), [TCG 393](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0393.txt).

### The First Sword's Late Unveiling, Summons And Blind Wall

Onos T'oolan's late unveiling is both inward and environmental. He drags his hold on Tellann with every heavy step and stands within a deadened heart where Olar Ethil's assault becomes remote beneath layers of his will. Power radiates outward strongly enough to make the world tremble and to overwhelm nearby Imass with anguish. Yet the narration explicitly rejects a mandatory conflagration: Tellann can reside in a spark or a faint gleam within an ember. This is a First Sword-scale condition shaped by identity, memory, title and collective bonds, not a baseline aura for every T'lan warrior. [TCG 349](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0349.txt), [351](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0351.txt), [352](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0352.txt).

The same unveiling draws strangers as well as known followers. A thousand T'lan Imass stand before him in jade light, with hundreds more present as dust; most collapse into cascading clouds when he orders them away. As he continues, the total swells to thousands and a vast living wall of dust rises behind him. Rystalle Ev and Ulag Togtil call this an awakening and summons. Their language and Onos's observed effect support attraction or mustering through Tellann under the First Sword, but not instantaneous domination: the host answers, questions timing and retains individual speech, memory and refusal. [TCG 656](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0656.txt), [657](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0657.txt), [658](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0658.txt), [659](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0659.txt).

Protection has a cost. Onos draws Tellann close as an impenetrable wall against Olar Ethil, but it leaves him blind to threats outside it. At the Spire he also says Tellann cannot penetrate the Forkrul Assail wards, forcing a direct assault rather than emergence inside their trenches. Later he reaches across his followers and the formation falls to dust to move, but the destination and rematerialization remain part of a military sequence, not proof that every warrior can ignore every barrier. [TCG 658](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0658.txt), [1013](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1013.txt), [1084](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1084.txt).

### Sensory And Visual Locks

Tellann should carry age and consequence before spectacle. Supported cues include sudden enveloping transition, dry or forceful wind, warmth entering cold flesh, fire in the heart, tunnel-like fire inside a mixed gate, obsidian tools and weapons, desiccated bodies, rotted hides, dust and the pressure of memories that have outlived their owners. Not every cue appears in every unveiling. Orange flames, floating skulls, skeletal summons and volcanic cracks are not mandatory book visuals; using them indiscriminately would confuse Tellann with generic necromancy or Telas-style battle fire.

For the late First Sword sequence, use heavy scraping steps, an inwardly muted acoustic field, pressure radiating beyond it, jade rim-light on an assembled host, bodies giving way into cascading dust and a growing dust wall alive with memory. The spark/ember comparison is conceptual and permits restraint; it does not require a literal glowing ember inside every user.

Do not contradict:

- Do not make Tellann merely an Elder version of a fireball school.
- Do not separate it from Imass history, the Ritual and the cost of T'lan existence.
- Do not let ordinary human or Test Ben loadouts acquire Tellann without a separately sourced access route.
- Do not present all T'lan Imass as identical undead units; Bonecasters, clan ties, ritual exceptions and later state changes matter.
- Do not make Tellann travel reliable in every realm; the Nascent explicitly shows a contextual failure of reach.

---

HRA / ADAPTACE

Use as:

- T'lan Imass encounter and state logic, with access determined by identity, clan, Bonecaster support and ritual condition.
- Ancient heat, dry wind, dust, memory and bodily persistence rather than a conventional burn-damage kit.
- Scenario-scale movement or contact only where a sourced route supports it; hostile or fragmented realms can sever that reach.
- Ritual-memory hazards in which knowledge, oaths and old violence alter choices before they alter hit points.
- Visual adaptation may emphasize ash-brown, bone, obsidian and brief internal warmth, but those palette choices remain adaptation unless tied to a cited scene.

## Aral Gamelon

KNIHY / KANON

Confidence: bounded `scene-audited` named-realm dossier. The supplied ten-book corpus names Aral Gamelon directly in two locations; only the MoI sequence demonstrates entry and interaction.

Quick Ben considers Aral Gamelon as an alternative to Hood's own path while infiltrating Bauchelain and Korbal Broach's estate. He calls it demonic and says many conjurors who summon demons open a path to Gamelon without knowing its true name. He identifies Korvalahrai and Galayn as belonging there while immediately noting that demons also inhabit other warrens, with Aptorians of Shadow as his counterexample. This is knowledgeable character testimony, not a complete demon taxonomy or proof that every summoning route terminates in one realm. [MoI 729](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0729.txt), [730](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0730.txt).

The performed use is layered rather than isolated. Quick Ben first travels in Hood's warren, then unfolds Aral Gamelon over it to confront a bound Sirinth. Within Gamelon heat flows like liquid and the air is suffused with dry amber light. The Sirinth's fiery-looking mortal eyes become almost docile-looking there, while its iron collar, chain, carved glyphs and remote binding circle become legible. Quick Ben alters one High Korelri glyph to break the chain, then retreats into Hood's path; the surrounding undead guards can perceive him in Gamelon but lose him again in Hood's. The scene supports realm-relative perception, demon affinity and interaction with a prepared binding. It does not establish that Aral Gamelon itself automatically dispels chains, pacifies demons or reveals every glyph. [MoI 731](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0731.txt), [732](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0732.txt), [733](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0733.txt).

RG later identifies a Kenryll'ah as a Highborn of Aral Gamelon. That supports origin or affiliation language but supplies no new landscape, access method or universal hierarchy. [RG 1030](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1030.txt).

Visual lock: dry amber light, liquid heat, luminous demon eyes whose quality changes by realm, and tangible inscribed iron binding are observed in one layered scene. Pentagrams, red fire, horned silhouettes and a universal infernal palette are not supplied by it. Aral Gamelon is neither Hood's path nor a synonym for all demon realms.

## Kaschan

KNIHY / KANON

Confidence: bounded `scene-audited` named-warren dossier. The literal corpus packet is concentrated in the MT Stone Bowl sequence; the cosmology is primarily Fear Sengar's account and must remain attributed.

At the bottom of Kaschan Trench, Fear calls the light from the Stone Bowl an Elder Warren, Kaschan. Trull believes the warren dead and destroyed by Father Shadow; Fear distinguishes dead children from lingering sorcery. The place is physically specific: a cold, damp gorge; water among treacherous boulders; standing stones textured like Blackwood bark; thick root forms linking them; light leaking from a depression like mist; masses of Kaschan, Tiste, Wyval and Eleint bones; and grey leafless scrub that is stone growing in the manner of living wood. The remains show persistence after the alleged death of the warren, not an active population or a safe route. [MT 165](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0165.txt), [168](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0168.txt), [169](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0169.txt), [170](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0170.txt).

Fear says Kaschan sorcery is formed from sounds inaudible to Edur ears, shaped into words that loosen matter's bindings to itself and the ground and bend or stretch light. He attributes sky-borne stone fortresses and a catastrophic turning of Darkness inward to that sorcery. The location and petrified growth are observed; the acoustic mechanism, ancient military feats and assault on Mother Dark are his transmitted history. His subsequent claim that the ritual made universal extinction inevitable is neither neutral narration nor borne out as a simple completed prediction within this ten-book corpus. Preserve it as an Edur witness tradition rather than a physics law. [MT 170](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0170.txt), [171](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0171.txt).

Visual and audio lock: the crucial sound is explicitly outside the characters' hearing, so a mandatory audible chant would contradict the account. Supported visible cues are mist-like low light, bark-textured stone, stone behaving like living growth, distorted material relation, a bone-filled ritual landscape and an oppressive trench. Floating geometric runes, mechanical blue beams and generic reptilian technology are not described in this scene.

## Akhrast Korvalain / Ahkrast Korvalain

KNIHY / KANON

Confidence: bounded `scene-audited` late-series dossier. The supplied PDFs use `Ahkrast Korvalain` in DoD and predominantly `Akhrast Korvalain` in TCG. Both spellings are retained as source aliases rather than silently normalized.

DoD first identifies Ahkrast Korvalain as the Elder Warren of the Forkrul Assail. Tavore and Quick Ben connect the Kolanse usurpation to a blood-fed gate, but their statements are operational intelligence before the final campaign, not direct observation of the completed gate. Ruthan Gudd later speaks the name in sleep; Kindly's guess that it sounds Tiste is only a guess. [DoD 300](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0300.txt), [1445](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1445.txt).

TCG shows an expanding territorial manifestation rather than a compact projectile school. Forkrul speakers intend to feed it with the Crippled God's blood and use a fully opened gate for a cleansing storm. They awaken it in Watered commanders as a defensive wall; within its influence the Unbound say reaching water through Tellann is possible but difficult, detectable and impossible to hide. Paran says the Assail can track movement inside the manifestation. Its ambient pressure can become so dense that the dawn air is brittle with surging energy and the warren seems almost visible, while alien currents visibly trouble its edges to a Forkrul observer. [TCG 201](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0201.txt), [204](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0204.txt), [869](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0869.txt), [940](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0940.txt), [995](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0995.txt).

The Voice is one expression of the warren, not ordinary persuasion. Sister Belie commands hidden enemies to reveal themselves, heightens her sight enough to trace Quick Ben's darkness, pins his concealment and detonates it; Kalam's unsheathed otataral weapon helps create the opening that kills her, and Quick Ben describes the command as nearly breaking his back. Elsewhere the warren streams from Reverence into Kolansii heavy infantry, suppressing fear and carrying her hunger; Watered commanders use it to drive battle frenzy. A Quisitor's wordless roar hammers bodies backward, tears flesh at range, cracks Ruthan Gudd's ice armour and drives Banaschar to his knees. Badalle's gentle song opposes that assault, proving that its commands are powerful but contestable. [TCG 883](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0883.txt), [884](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0884.txt), [1076](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1076.txt), [1218](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1218.txt), [1219](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1219.txt), [1235](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1235.txt).

Its dominance is not absolute. Belie reports it ineffective against Paran as Master of the Deck. Foreign ancient and new magics wound, thin and confuse its network; Tellann cannot initially penetrate its wards, yet later awakens as Akhrast is wounded. Korabas threatens its enclosing "skin". Forkrul communications and questing lose detail under magical blows, and the remaining interference persists until the last Assail falls. These scenes establish a regional, blood-fed, voice-mediated network with detection, command, suppression and warding functions, not an all-powerful universal law of Justice. [TCG 754](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0754.txt), [1013](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1013.txt), [1084](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1084.txt), [1158](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1158.txt), [1205](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1205.txt), [1212](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1212.txt).

Visual and audio lock: emphasize environmental pressure, brittle air, nearly visible currents, a territory that senses intrusion, voices ranging from iron-whip commands to body-rending sound, and power passing through disciplined formations. No canonical fixed colour is supplied. A generic golden courtroom aura, floating scales, written verdict glyphs or effortless mind control would replace the books' coercive, bodily and contested effects with unrelated iconography.

## Starvald Demelain

KNIHY / KANON

Confidence: `scene-audited` for the bounded accounts, gates and manifestations below. The creation history is assembled from Tool, K'rul, Eleint, Soletaken and Elder-god testimony and must retain its speakers.

Primary book context:

- `gotm`: Tool calls Starvald Demelain the First Warren and home of Dragons.
- `gotm`: Starvald Demelain wars with Kurald Galain and Omtose Phellack around Raest.
- `bh`: Starvald Demelain invoked by a draconean/Eleint-linked participant in ritual.
- `dod`: Starvald Demelain, old gates and dragon realm pressure.

### First Warren, Dragon Home And K'rul's Heart

Tool calls Starvald Demelain an Elder Warren, says many Elder Warrens were born of one, and later agrees with Lorn's phrase "the First Warren" before naming it the home of Dragons. These are Tool's concise teachings, not a complete genealogy. His first list also occurs during Tattersail's exceptional rebirth conflagration, where he senses many mingled warrens; it does not mean the newborn entity can freely cast all of them. [GotM 328](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0328.txt), [329](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0329.txt), [443](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0443.txt).

K'rul later gives Lady Envy a more intimate vision. Chaos precedes a painful imposition of order; Kurald Galain and Starvald Demelain appear as twin chambers of a heart, and the blood leaving that heart branches through existence as warrens. K'rul explicitly identifies mortal travel and use of those warrens with movement through and drawing upon his body and blood. This is direct communication from K'rul accompanied by an imposed vision, but its anatomical imagery still functions as metaphysical perception rather than a measured physical organ chart. [MoI 304](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0304.txt), [305](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0305.txt).

Menandore independently calls Starvald the chambers of K'rul's heart and says wounding its gate weakened him and everything. Errastas later claims K'rul bargained with the Eleint, binding dragons to aspects of magic and imposing law on older chaos; Kilmandaros says K'rul harnessed draconic chaos. These later statements support a relation among K'rul, Eleint, ordered sorcery and Starvald, but motives and exact sequence are disputed by hostile Elder participants. Record the convergence, not Errastas's self-serving history as neutral fact. [RG 1495](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1495.txt), [TCG 673](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0673.txt), [674](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0674.txt).

### Pure-Blood Eleint And Draconean Soletaken

The books distinguish pure-blood Eleint from beings who drank or inherited T'iam's blood and can veer. Edgewalker names Ampelas, Kalse and Eloth as pure blood. Eloth and Ampelas claim participation in shaping paths within K'rul's blood; Cotillion describes such dragons as sources of sorcery compelled to return to Starvald so their interference would not destabilize ordered magic. The dragons confirm some claims, dispute others and bargain for release. This is a high-information interrogation, not a neutral taxonomy: no one in it supplies a complete one-dragon-per-warren registry. [BH 89](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0089.txt), [92](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0092.txt), [93](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0093.txt), [94](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0094.txt), [95](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0095.txt).

Silchas says the first generations of Soletaken who took T'iam's blood count among the Ancients, while purity diminishes in later generations. He identifies himself as an Ancient and Menandore's son Ryadd as formidable but insufficiently controlled. Olar Ethil instead emphasizes inherited betrayal and warns that Eleint blood cannot remain peacefully close to itself. Her universal phrasing is a hostile character judgement; Silchas's later account supplies a mechanism but also comes from an interested mentor. Together they establish dangerous blood pressure, not inevitable betrayal in every individual relationship. [DoD 1257](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1257.txt), [1258](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1258.txt), [TCG 571](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0571.txt), [573](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0573.txt), [574](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0574.txt).

The same person may carry multiple relationships. Anomander, Silchas, Osserc, Scabandari, Menandore and others can be Tiste or otherwise embodied, Soletaken, and bear Eleint blood without becoming identical to a pure-blood dragon. Conversely, a pure Eleint may be associated with one or more warren paths without becoming a mortal caster loadout. Species, blood, veering form, generation, claimed aspect and current allegiance require separate fields.

### Blood Of Chaos And The Storm Compulsion

Silchas describes Eleint blood as a poison and the fatal lure of power. In large concentrations it becomes a Storm: lesser dragons gather around Ancients, minds and loyalties are endangered, and even powerful free Ancients fear being drawn into mass desire. He says the blood boils when too many gather; independent dragons commonly travel in threes, while five or six together require an Ancient's mastery. He also describes fear-driven betrayal, domination of lesser minds and delight in anarchy. These are informed first-person species accounts, not numeric universal laws. The threshold is not supplied and individual resistance exists. [TCG 571](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0571.txt), [572](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0572.txt), [573](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0573.txt), [574](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0574.txt).

Tulas independently calls the coming Storm a siren call. He and Silchas believe they can resist together, while Ryadd is kept away because neither his power nor his self-command is considered sufficient. Resistance is therefore possible but personal, relational and uncertain. Do not model the Storm as an automatic allegiance switch at an exact radius. [TCG 645](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0645.txt), [646](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0646.txt).

### Gates, Wounds, Seals And A Dead-Dragon Realm

Starvald can be approached through gates, but access is never ordinary travel. In the Refugium route, a Hold surrounds a road ending at a gate. The realm beyond has black volcanic ash, a nearly black sky despite three blazing suns, and scores or hundreds of motionless dead dragons. A wound at the last gate resists healing; a dead Bonecaster's attempted seal proves inadequate. Menandore describes the wound as damage to K'rul's heart, while Quick Ben later infers that a growing Azath tower will collect the gates and offer routes into Starvald. The landscape is directly observed; the causes and future route control remain attributed to Menandore, Ulshun and Quick Ben. [MT 793](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0793.txt), [794](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0794.txt), [RG 1378](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1378.txt), [1379](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1379.txt), [1508](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1508.txt), [1540](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1540.txt).

Sandalath's recovered vision presents an older military seal: Rake sends the Hust Legion through the gate to fight on the far side and orders the last five to die sealing the wound. Her account says the Eleint stopped coming but calls "for ever" a lie that merely bought time. This is memory/vision through Sandalath, supported by the later failing gate and heaped dragon remains; exact casualty numbers and the identities of the last five remain unknown. [TCG 619](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0619.txt), [620](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0620.txt).

When the late breach finally occurs, the cavern roof first becomes a hot, vast manifestation that seems to pull Gruntle upward. Starvald begins transforming the stone. A dragon forces through a tearing wound, and Eleint sorcery destroys the remaining barriers: deep snow erupts into scalding steam, ground is stripped away into swirling chaos, and wild fire, dust and rubble accompany hundreds of dragons entering the world. This is realm-scale gate failure, not a player-sized portal effect. [TCG 661](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0661.txt), [774](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0774.txt), [775](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0775.txt), [776](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0776.txt).

### Manifested Force Is Not One Standard Element

At Raest's battle, Starvald Demelain and Kurald Galain collide with Omtose Phellack. The convergence detonates air, shreds rock and turns vegetation and ground to ash. Dragon sorcery lances into Raest; Silanah separately breathes incandescent fire with battering force. The text names both warren collision and bodily dragon-fire attacks, so not every effect in the scene should be recoloured as one Starvald flame spell. [GotM 584](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0584.txt), [585](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0585.txt).

A dozen or more pure Eleint can combine their warrens to erase much of a K'Chain sky-keep city and scar a mountainside. Silchas calls both the alliance and intensity unusual. This supplies combined scale and physical aftermath without a reusable blast radius, element list or proof that every dragon contributes the same aspect. [RG 88](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0088.txt), [89](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0089.txt), [90](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0090.txt).

Spite's Nameless-One ritual is a special counterexample. She invokes Starvald Demelain, after which a descending entropic force identified by the narration as otataral dissolves layered wards and releases Dejim Nebrahl. The sequence is explicit, but it occurs as the twelfth part of a prepared multi-warren ritual and Spite's draconean relation matters. It does not make Starvald synonymous with otataral or grant every Eleint a generic anti-magic dispel. [BH 21](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0021.txt), [22](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0022.txt), [23](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0023.txt).

### Korabas, T'iam And The Failure Of A Binary Cosmology

Korabas is an Eleint and the Otataral Dragon, but she is not simply another aspect-caster. Kilmandaros gives the title Otas'taral as the Eye of Abnegation, the still centre of a storm. Her passage bleaches land, kills life and destroys magical paths and gates. Elder-god explanations disagree about the final metaphysical consequences, but they agree that her freedom forces Eleint into physical attack because sorcery fails against her. [DoD 761](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0761.txt), [TCG 672](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0672.txt), [673](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0673.txt), [1252](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1252.txt), [1253](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1253.txt).

The converging Storms do not merely summon a larger ordinary dragon. Hundreds of Eleint swarm and spiral together; pillars of scales, wings and flesh form a many-headed colossal body as T'iam manifests. Korabas experiences T'iam as Mother and expects annihilation or absorption. When Heboric's otataral hand draws Korabas down and contains her, the forming leviathan tears apart and individual dragons flee or fall. This directly ties manifestation to mass convergence and its collapse to Korabas's removal from the airborne crisis, but it does not fully explain T'iam's independent identity, memory or survival. [TCG 990](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0990.txt), [1168](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1168.txt), [1169](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1169.txt), [1255](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1255.txt), [1260](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1260.txt).

Nor is every Eleint compelled into one side. The freed Ampelas, Kalse and Eloth join Silchas and Tulas; Telorast and Curdle make seven Ancients. They attack the surrounding swarm to give Korabas a path onward, despite her lethal nature and their old mutual hostility. This is purposeful resistance within the Storm, not allegiance to Korabas, submission to T'iam or proof that Ancient status guarantees immunity. [TCG 1167](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1167.txt), [1168](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1168.txt), [1169](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1169.txt).

### Visual And Audio Locks

- Starvald interior: black volcanic ash, dark sky, several fierce suns and a field of dead dragon bodies. Do not default to a clean red lava dimension.
- Gate wound: a spatial tear, dangerous pressure and incomplete healing. At the late breach, hot steam, stripped stone, chaotic fire, dust and rubble dominate.
- Eleint sorcery: varies by dragon, aspect and convergence. Starvald contact may present lances, pressure, ash-producing collisions, transformative heat or wild chaotic fire; one universal coloured breath is unsupported.
- Storm: many separate dragons colliding in moving fronts, with Ancients organizing or enslaving lesser kin. The visual should begin as swarms and overlapping trajectories before any T'iam silhouette emerges.
- T'iam: an enormous becoming made from intertwined dragons, with spiralling columns ending in awakening heads. It must look assembled and unstable, not like one enlarged static boss dragon.
- Korabas: an immense physically wounded dragon accompanied by advancing lifeless blight and collapsing magic. Her scenes carry pain, exhaustion and isolation, not triumphant anti-magic spectacle.
- Sound: gate rupture, breaking stone, wing thunder, reptilian cries, impacts and the roar of colliding Storms. A siren call is the characters' description of compulsion, not necessarily literal singing audible to ordinary humans.

Still open: the neutral chronological sequence of K'rul's bargain; a complete correspondence between named pure Eleint and warrens; the maker, material and first sealing of every Starvald gate; the exact payment Olar Ethil mentions for bargaining a gate open; the full relationship between T'iam as Mother, blood, goddess and mass manifestation; whether every claim about the end of magic is correct; and the final route/state of the scattered Eleint after Korabas is contained. These are explicit research boundaries.

Do not contradict:

- Do not give Starvald Demelain to normal mages as a spell school.
- Do not make every dragon a pure-blood Eleint, every Soletaken an Ancient or every Ancient loyal to T'iam.
- Do not flatten K'rul's ordered warrens, Starvald, Eleint aspects, T'iam's blood and Korabas into one energy type.
- Do not treat Silchas, Olar Ethil, Errastas or imprisoned dragons as individually omniscient.
- Do not use a quiet reusable portal where the sourced scene requires a wounded gate, seal, sacrifice or catastrophic breach.
- Do not turn the Storm into an exact-range charm effect or remove individual resistance and betrayal.

---

HRA / ADAPTACE

Use as:

- dragon/Eleint event layer
- source-of-sorcery danger
- final-tier convergence
- anti-system rupture

Adaptation boundary only: future design will need separate data for blood/generation, veering, claimed aspect, gate relation, Storm susceptibility and current allegiance. No combat values, player access or T'iam encounter structure are set by this canon pass.

## Holds, Tiles And Cedance

KNIHY / KANON

Confidence: `scene-audited` for the bounded scenes below. The books show multiple related objects, offices and manifestations, but do not give one exhaustive neutral cosmology of every Hold.

Primary book context:

- `mt`: Tiles of the Holds in Letherii context.
- `rg`: Cedance / puzzle floor / Errant context.
- `dod`: Deck vs Tiles/Holds tension.

### Four Terms That Must Not Be Collapsed

The reviewed scenes use four related but non-identical layers. A **Hold** is a metaphysical domain, power or arrangement of roles. A **Tile** is a material sign through which a reader encounters that arrangement. **Casting the Tiles** is a divinatory practice performed with portable pieces. The **Cedance** is also the name of Kuru Qan's monumental chamber and patterned floor, where large stone Tiles form a changing system around a central platform. The glossary eventually compresses the term to "a chamber of tiles representing the Holds", but the scenes show that the chamber can do more than display a static diagram. [MT 53](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0053.txt), [114](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0114.txt), [115](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0115.txt), [RG 1728](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1728.txt).

Feather Witch carries old, chipped ceramic Tiles in a leather pouch. They were recovered from the grave of the last Letherii reader known to possess the gift. She says no living mortal taught her; the dead of her line instructed her. When she casts, her eyes lose ordinary iris and pupil, becoming black depths marked by faint paired spirals, and her recitation projects immense vistas into the minds of listeners. This establishes inherited instruction, an altered state and an active perceptual effect. It does not prove that every line of the recitation is omniscient history, that all readers share her ancestry, or that the Tiles themselves automatically speak without a reader. [MT 53](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0053.txt), [54](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0054.txt), [55](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0055.txt), [379](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0379.txt), [380](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0380.txt).

Kuru Qan's chamber is a different physical instrument. Copper-sheathed doors open into a circular room crossed by a narrow suspended causeway. Beneath and around it, luminous stone Tiles form a spiral leading to a central platform. The large pieces are roughly two hand-spans long, not quite square, and their faces continually shift. The causeway sways, making balance and rhythm part of physical access. Kuru Qan contrasts these monumental pieces with the small flattened-dice-like representations used by ordinary readers. This is not a clean card table and should not be represented as a fixed square board. [MT 114](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0114.txt), [115](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0115.txt), [116](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0116.txt), [117](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0117.txt).

### The Recited Cosmology Is A Tradition, Not A Neutral Diagram

Feather Witch's casting begins before worlds and names Fulcra or Realm Forgers before moving through Holds. Fire, Dolmen and the Errant are presented as formative Fulcra; Axe, Knuckles, Blade, Pack, Shapefinder and White Crow also appear in the recitation. The named Holds include Ice, Eleint or Dragon, Azath, Beast and the Empty Hold. Within Holds, Tiles may signify thrones, gates, rulers and roles such as Wanderer, Mistress, Watcher, Walker, Saviour and Betrayer. The ordering and language are direct evidence for the tradition she performs, but the passage is ritual speech delivered by a character in trance. It must not be silently promoted into a complete authorial creation chart. [MT 54](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0054.txt), [55](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0055.txt), [56](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0056.txt), [57](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0057.txt), [58](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0058.txt).

The system is not static. Feather Witch's later cast shows changed occupants and relations: twin rulers at Beast, a besieged Azath, a riven tomb at Ice, altered Dragon roles and a crowded Empty Hold. She bleeds and appears to be struck by invisible forces while reading. Kuru Qan separately sees Holds in chaos, Tiles clustering around the dead Heartstone of the Azath Hold, a breached Tomb and unguarded Portal, an awakened Dragon Hold, stirring Ice roles and an obscured Empty Hold. These are observed arrangements followed by reader interpretation. The arrangement can be recorded as evidence; conclusions about who caused it, what every role means and what will happen next remain attributed to the reader. [MT 379](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0379.txt), [380](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0380.txt), [381](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0381.txt), [603](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0603.txt), [604](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0604.txt).

### Observation, Prediction And Interpretation

Kuru Qan explicitly distinguishes what the Tiles show now from what they promise. Brys can perceive particular Tiles in the floor, but Kuru Qan repeatedly admits uncertainty about their significance. The first appearance of the Dragon Hold Tile in his lifetime is unprecedented to him, not proof that the Hold did not exist before he saw it. Later, Feather Witch finds the Dragon Hold unexpectedly contesting the Empty Hold and handles face-down pieces to pursue hidden links. Her method shows an active, selective reading rather than an automatic complete revelation. [MT 115](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0115.txt), [116](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0116.txt), [RG 459](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0459.txt), [460](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0460.txt).

Even the Errant does not possess perfect visibility. He calls the Cedance and Tiles his and regards the puzzle floor as the foundation of his realm, yet after Kuru Qan's death every image blurs, the chamber grows cold and the pattern moves beyond his comprehension. He intends to seize command of it but first needs to identify the pattern's maker. This scene establishes intimate authority, obsession and attempted control while directly denying omniscience and effortless ownership. [RG 147](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0147.txt), [148](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0148.txt), [149](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0149.txt).

### Dolmen: A Mind Journey With A Mortal Body Left Behind

Kuru Qan uses the Dolmen Tile to send Brys in search of Mael. He warns that the mind can be slain while the body remains. Brys stands on the central platform and is physically pitched towards the Tile; his projected self arrives armoured and armed on the deep ocean floor. Pressure, cold and current are remotely perceptible but do not initially act on him as they would on flesh. He continues breathing the cool damp air of the Cedance chamber, an explicit sensory tether to the body and room he left behind. [MT 295](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0295.txt), [296](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0296.txt), [297](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0297.txt), [311](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0311.txt), [312](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0312.txt).

The journey is not harmless illusion. Brys meets an armoured guardian, fights it, gives living blood and receives an overwhelming multitude of names. He returns to the enamelled floor almost emptied of blood and physically weak. The guardian's explanations about forgotten gods, naming and Mael are character testimony within the destination, but Brys's bodily depletion on return confirms cross-boundary consequence. The episode does not establish a reusable teleport, a safe scout camera or a generic Dolmen combat arena. [MT 313](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0313.txt), [315](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0315.txt), [319](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0319.txt), [320](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0320.txt), [321](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0321.txt).

### Missing Death, New Tile And An Evolving Map

Kuru Qan eventually says the Cedance is incomplete and identifies the absence of a Hold of Death in Lether. His theory that such a Hold once existed and that its absence distorted the whole system and Letherii life is an expert interpretation, not neutral narration. At the dead Azath grounds, Kettle gives him a heavy flagstone to become a new Tile. He considers whether the place has become a Hold of Death, but his own language remains exploratory. Kettle attributes her understanding to an unnamed "pretty man" and says a throne occupied elsewhere will soon be occupied here. Preserve the discovery process, competing sources and uncertainty; do not back-project a fully stable Death Hold onto every earlier Letherii reading. [MT 870](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0870.txt), [871](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0871.txt), [874](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0874.txt), [878](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0878.txt), [880](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0880.txt).

### Full-Cedance Force Is Exceptional, Prepared And Dangerous

Kuru Qan's final defence proves that the Cedance can be used as more than divination. He stands on a prepared painted Tile while the Errant says the power of the Cedance will pass upward into him. White light and mist gather; attacks kill K'risnan, burn bodies, blacken flesh and bone, strike like waves and masses of fists, and deform the throne-room architecture. Kuru Qan remains untouched until the physical spear that kills him. Brys perceives the released force as ancient, primal, hungry and vengeful. This is the greatest Ceda, on a prepared Tile, drawing the chamber's concentrated power in an existential defence. It is not evidence that every caster can select a Hold-themed projectile from a normal combat list. [MT 1211](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1211.txt), [1212](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1212.txt), [1213](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1213.txt), [1214](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1214.txt), [1215](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1215.txt).

Later political usage muddies terminology. Hannan Mosag is called Ceda and his Edur sorcery is called a Cedance, while Letherii mages operate alongside it. Deadsmell speculates that the title derives from an older First Empire ritual. These are contemporary labels and his etymological wager, not proof that Hannan uses Kuru Qan's floor, portable Tiles or the same source architecture. [RG 1075](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1075.txt), [1086](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1086.txt), [1088](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1088.txt).

### Collision With Warrens Does Not Make The Systems Identical

After Feather Witch takes the Errant's eye and binds him through blood, she says blood flows between all Tiles and that the Cedance now maps the truth of things, including Warrens such as light, dark, shadow, death and life. Her declaration occurs during coercion, injury and a transformed Cedance. It is evidence that the systems can become mutually legible or entangled in that event, not that Holds and warrens were always interchangeable. [RG 576](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0576.txt), [580](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0580.txt).

Much later, Quick Ben expects the Cedance to be fading because Lether has received the warrens and the Deck of Dragons, yet finds it alive. Golden light rises like mist from the floor. A bone-marked Tile glows as if its incisions hold embers, an empty throne is visible, and a Dragon Tile projects a bright three-dimensional image above its surface. Quick Ben's failed expectation is the boundary: the older system persists after the magical and divinatory change, and the text does not explain a simple replacement hierarchy. [DoD 408](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0408.txt), [412](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0412.txt), [413](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p0413.txt).

### Visual And Audio Locks

- Portable casting: small old ceramic pieces, chipped and handled from a pouch; do not make them pristine tarot cards.
- Monumental Cedance: circular subterranean chamber, copper-green doors, narrow suspended causeway, central disc and a spiral of large not-quite-square luminous stones with shifting faces.
- Reading state: Feather Witch's eyes become black with faint twin spirals; listeners may receive internal vistas. Blood and invisible impact belong to dangerous castings, not every routine reading.
- Active floor: images may blur, shift, cluster, rotate or rise into three dimensions. The palette is not fixed: white force, golden mist, ember-filled cuts and changing carved faces occur in different scenes.
- Dolmen journey: retain the damp chamber-air tether beneath the deep-ocean environment. The projected body may appear equipped, but physical cost can cross back to the mortal body.
- Sound: grinding or rumbling stone, low resonance and the sway of the causeway are stronger anchors than constant musical chimes.

Still open: a complete role-by-role registry across every casting; whether Feather Witch's ancestral teachers are literal ghosts in every lesson; the maker and full agency of the moving pattern; the exact process by which a place or flagstone becomes a Tile; the independent origin and full history of a Hold of Death; the semantic range of "Cedance" outside Kuru Qan's chamber; and why the chamber remains alive after the arrival of warrens and the Deck. These unknowns are now explicit boundaries, not invitations to fill gaps with game rules.

Do not contradict:

- Do not run Letherii Holds with the same UI, terminology or access rules as ordinary warrens.
- Do not treat a Tile arrangement as guaranteed prophecy or a reader's interpretation as neutral narration.
- Do not grant the Errant perfect knowledge or effortless control of every pattern.
- Do not turn Kuru Qan's prepared full-Cedance defence or Brys's Dolmen journey into ordinary repeatable spell slots.
- Do not claim the Deck simply replaces the Tiles; late text explicitly leaves the Cedance active.

---

HRA / ADAPTACE

Use Holds for:

- Letheras campaign
- older fate/terrain/mantle mechanics
- puzzle floor / divination systems
- unpredictable Elder intervention

Adaptation boundary only: future design may distinguish portable reading, chamber navigation, mind journey and prepared convergence as separate interaction families. Their costs, reliability and combat values remain deliberately unset until the wider canon bible is complete.

## Canon Closure Status

KNIHY / KANON

Status: **closed at bounded world-reference scope for the ten supplied Malazan Book of the Fallen volumes, 2026-10-07**.

"Closed" here does not mean that the novels disclose a complete metaphysical rulebook. It means that the current book-canon magic phase has:

- searched the supplied ten-book corpus for the canonical names and spelling variants used by the systems below;
- read the capability-defining and contradiction-bearing scenes in context;
- separated observed effect, narrator statement, character testimony, ritual tradition, hypothesis and adaptation;
- recorded book-order spoiler gates and direct local page paths for promoted claims;
- supplied visual, audio and sensory anchors where the prose provides them, while marking invented VFX as adaptation;
- preserved disagreements and silence as canonical uncertainty instead of resolving them with game rules.

### Closed Coverage Matrix

| Family | Bounded canon result | Excluded from this lock |
| --- | --- | --- |
| Mortal paths | Mockra, Meanas, Rashan, Denul/High Denul, D'riss, Telas, Thyr, Sere/Serc, Ruse, Tennes and Hood's Path/Warren have named-scene dossiers, counterexamples and visual limits | Complete user biographies, unnamed workings and a universal list of named spells |
| Imperial Warren | Origin accounts, prepared entry, gate variation, travel environment, bodily exposure, navigation failure, otataral interference and later intrusion are audited | Declaring every grey portal Imperial; final loadouts for Quick Ben, Topper, Pearl or Kalam |
| Tiste Elder powers | Kurald Galain, Kurald Emurlahn and Kurald Thyrllan/First Shore are separated by realm, access, wounds, thrones, users and source voice | One reconciled creation chronology where witnesses disagree; unsourced colour coding |
| Other Elder powers | Omtose Phellack, Tellann, Starvald Demelain, Kaschan and Akhrast/Ahkrast Korvalain have bounded manifestation, access, cost and limit dossiers | Ordinary-player spell schools; inferred ownership of unnamed ancient sorcery |
| Demonic realm | Aral Gamelon has a bounded layered-use dossier and is separated from Hood's path and other demon origins | A complete demon bestiary or universal summoning grammar |
| Letherii older system | Hold, physical Tile, casting practice and monumental Cedance are separated; reader uncertainty, Dolmen journey, changing Death role and late warren/Deck entanglement are recorded | Complete role registry and an invented deterministic prophecy engine |
| Chaos | The audited scenes treat Chaos as pursuing pressure, intrusion, dissolution, poison-adjacent danger or pre-order condition depending on speaker and event; it is not promoted into an ordinary selectable warren | A single element, school, damage type or neutral genealogy |
| Otataral interface | The magic-facing dossier records suppression, distortion, containment limits, exposure differences, Elder complications and Korabas-scale exceptions | Complete ore, dust, weapon, body and trade history, which belongs to the later item/material phase |
| Adjacent systems | Deck, gods/Ascendants, Azath, spirit practice, soul/death routes and invested objects are explicitly separated and cross-referenced to their own bibles | Treating those systems as ordinary warren casting merely to simplify implementation |

### Canonical Unknowns, Not Unfinished Claims

- The books do not provide a neutral, universally accepted family tree for all warrens, Holds and Elder powers. K'rul, Tool, Eleint, Tiste, Errant, Feather Witch, Fear and others speak from different positions.
- Literal-name searches cannot prove the identity of an unnamed working. An unlabelled flame, shadow, healing act, pressure change or gate remains unassigned unless scene evidence supports attribution.
- Access is actor- and era-specific. Sensing, resisting, travelling through, borrowing, invoking in ritual and independently casting are separate states.
- Visual manifestation varies by scene and scale. One golden wave, green candle, coppery light, amber realm or black gate does not define a universal palette.
- The exact mechanism behind several ancient events is genuinely withheld, disputed or filtered through tradition. Those entries are closed with uncertainty retained.

### Deferred Without Reopening Magic

The following work may add cross-links but does not block this canon-magic closure:

- full character route and loadout audits, especially Quick Ben, Bottle, Tattersail/Silverfox, Tayschrenn and later Ascendant-scale actors;
- complete item/material histories for otataral, Finnests, invested weapons, ritual components and prepared remedies;
- complete Deck office/Tile role registries and character-specific divine relationships;
- game spell names, costs, ranges, damage, levels, combos, UI and animation timing;
- newly discovered OCR misses or contradictory source pages. Such evidence reopens only the affected claim, not every completed dossier.

Production rule: no future file may cite this closure as proof of a detail absent from a cited scene. Closure fixes the evidence boundaries; it does not transform cautious synthesis into omniscient fact.

## Known Users - First Pass

KNIHY / KANON

Confidence: `supported`

Checked examples:

- Quick Ben: High Mage, exceptional multi-warren user; uses Imperial Warren, D'riss, Sere, Hood's Warren and many hidden/complex workings. His full access must be audited carefully.
- Tattersail: Thyr user in `gotm`.
- Calot: Mockra user in `gotm`.
- Kulp: Meanas user; limited by Meanas in `dhg`.
- Bottle: Meanas, healing touch/field mending, spirit/animal/earth-related talents; compared uneasily to Quick Ben by Strings/Fiddler.
- Pearl / Salk Elan: Mockra association in `bh`.
- L'oric: Denul access but not High Denul in `bh`; Osserc relation requires separate character audit.
- Deadsmell: Denul/necromantic flavor in `bh` needs deeper audit.
- Mammot: High Priest of D'riss in `gotm`.
- Derudan: witch of Tennes in `gotm`.
- Caladan Brood: Tennes/Burn-associated power in `moi`; not an ordinary mage.
- Ganath: Jaghut Omtose Phellack user in `bh`.
- Tiste Andii mages / Anomander Rake: Kurald Galain.
- T'lan Imass / Bonecasters: Tellann.
- Jaghut: Omtose Phellack.
- Eleint / dragons: Starvald Demelain relation.

Unknowns / audit notes:

- Quick Ben must get his own full character/magic audit.
- Bottle's "holds" and spirit/animal magic should not be forced into normal warren categories too early.
- Characters may smell, sense, resist or travel a warren without being a full caster of it.

---

HRA / ADAPTACE

For each character, use:

```json
{
  "character": "Test Ben",
  "canonBasis": "prototype stand-in, not canonical Quick Ben",
  "warrens": [
    {
      "name": "Imperial Warren",
      "mastery": "battle_working",
      "allowedForms": ["travel", "seal", "scout", "reposition"],
      "forbiddenForms": ["clean fast travel", "generic damage beam", "dragon-scale breach"]
    }
  ]
}
```

## Test Ben Prototype Rules

KNIHY / KANON

Confidence: `inferred`

Canon basis:

- Quick Ben is exceptional, secretive and dangerous because of breadth, masking, contingency and experience.
- A normal mage should not be built with all of Quick Ben's capabilities.
- The Imperial Warren is suitable for prototype travel/control because it is well-attested and tactically useful, but it is also unpleasant and dangerous.

Do not contradict:

- Test Ben is not canon Quick Ben unless explicitly renamed and audited.
- Test Ben should use one warren at prototype stage.
- If later converted to Quick Ben, his access must expand carefully and secretly.

---

HRA / ADAPTACE

Initial spell kit:

1. `Grey Step`
   - range: 3-4 hexes
   - effect: reposition to visible tile
   - cost: 1 action, strain
   - risk: if used twice in encounter, Attention rises

2. `Ash Door`
   - range: 6 hexes
   - effect: mark exit tile; ally can retreat through it once
   - cost: action + preparation
   - risk: portal can destabilize

3. `Seal Breach`
   - range: 4 hexes
   - effect: close hostile magical tile, block warren path, reduce Fray
   - cost: high strain

4. `Grey Scout`
   - range: map sector
   - effect: reveal trails, recent movement, hidden portal traces
   - limitation: does not reveal every living enemy

5. `Wrong Horizon`
   - passive risk
   - if Strain high, next Imperial Warren spell may offset target by 1 tile or spawn hostile trace

## Tactical Combo Principles

KNIHY / KANON

Confidence: `inferred`

Canon basis:

- Malazan magic works best when combined with mundane military craft: sappers, assassins, squad discipline, deception and timing.
- The books repeatedly show that magic alone does not replace soldiers, logistics or nerve.

---

HRA / ADAPTACE

Example cross-skill combos:

- `Fiddler Bomb + Meanas Veil + Kalam Flank`: hide planted munition, move assassin into pressure angle, detonate when enemy commits.
- `Whiskeyjack Command + Grey Step`: commander grants order, mage repositions wounded ally.
- `Mockra Panic + Moranth Munition`: panic prevents clean escape from blast radius.
- `D'riss Cover + Ruse Pressure`: create stone channel, crush enemies through water pressure path.
- `Denul Stabilize + Retreat Door`: save a dying ally, then extract.
- `Thyr Reveal + Kalam Strike`: strip illusion/hidden path, then execute melee/ranged assassin hit.

## Post-Closure Routing

KNIHY / KANON

1. Treat this document as the canon authority for magic architecture and observed warren behaviour.
2. Route character-specific access, growth and concealed identities to the later character audits; do not enlarge the Known Users first pass by inference.
3. Route physical otataral forms, Finnests, ritual tools and prepared remedies to items/materials while preserving the suppression evidence here.
4. Route Deck offices, complete Tile roles, gods and Ascendants to their dedicated bibles without flattening them into spells.
5. If a new source contradicts a locked boundary, reopen the narrow claim, record the source voice and update the audit log before changing downstream data.

---

HRA / ADAPTACE

Deferred until the remaining canon bibles are complete. Existing buildable artifacts remain provisional:

- `warren_registry_seed.json`
- `caster_registry_seed.json`
- `test_ben_spell_kit.md`
- `magic_ui_rules.md`
- `warren_visual_bible.md`

## B84 — Particular weapons and animal perception

New scene-linked dossiers complement the earlier bounded closure; they do not declare whole-series completeness.

- [Yedan’s recovered Hust sword](whole_bible_expansion_batch_84.md#yedans-recovered-hust-sword): The recovered sword is long and narrow with a wire basket hilt; it flashes green in the light. Yedan identifies it as a healed five-blade Hust weapon. The account of Silchas dropping it, Gallan’s escort casting it away and its ancient forge testing comes through the siblings’ traditions and explanations. Keep this object distinct from every other blade called Hust.
- [Bottle’s rat bond](whole_bible_expansion_batch_84.md#bottles-rat-bond): Bottle takes control of a living rat’s awareness beneath Y’Ghatan, reads through her senses and later recovers the connection after an interruption. At a critical shaft she resists his direction, helping him recognize a route. The account combines control, perception and an animal’s own responses; it does not turn the rat into an interchangeable summoned construct.

## New world expansion B85–B88

- [Icarias memory engine](whole_bible_expansion_batch_88.md#icarias-memory-engine): Saddic witnesses images of Jaghut inhabitants and K’Chain beings in the underground crystal complex. His discovery contradicts the children’s earlier simple story of giants finding an empty sacred city. The scenes he sees do not provide a complete history or explain the city’s fall.
- [Spotted Horse rite](whole_bible_expansion_batch_88.md#spotted-horse-rite): Kalyth recalls a restricted visionary preparation and teachings about ancestors, unborn lives and the threads binding them. Its promised insight and dangers are transmitted doctrine, not a verified general system of fate. The account does not supply an independently reproducible recipe.
- [Elan clay figurines](whole_bible_expansion_batch_88.md#elan-clay-figurines): Kalyth recalls faceless clay figures made by maternal relatives and bound to a newborn through a birth rite. The associated Fire Brother/Husband and Water Sister/Wife language belongs to Elan teaching in her recollection.
- [Bugg dagger and water](whole_bible_expansion_batch_88.md#bugg-dagger-and-water): Bugg presents Tavore with a plain, water-etched dagger in a polished wooden case at Tehol’s court. He frames its use around dire necessity, blood and survival. Lostara observes Tavore’s reaction but cannot know all that Tavore anticipates.
- [Shards and the fragmented god](whole_bible_expansion_batch_88.md#shards-and-the-fragmented-god): Mappo understands the surrounding flies, butterflies and locusts as one fragmented D’ivers presence and speaks of a god torn apart. His account concerns this desert encounter; it does not identify all insects everywhere as one being. Badalle’s intervention disperses the attack.

These entries extend the listed scenes and retain their individual book boundaries.
