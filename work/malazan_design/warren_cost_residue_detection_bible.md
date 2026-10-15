# Warren Cost, Residue And Detection Bible - Canon First

Canon-facing and game-facing first pass for the cost of warren use, magical residue, detection, concealment, suppression and mission consequences.

Purpose:

- keep magic from becoming free tactical utility
- define what a spell costs the caster, battlefield and mission
- distinguish what the books establish from what the game needs as rules
- support stealth, investigation, enemy AI and social heat around magic
- protect Quick Ben from becoming the baseline for ordinary mages
- keep Test Ben's Imperial Warren prototype useful without making it canon-breaking

Rule:

- **KNIHY / KANON** records book-established or cautious synthesis.
- **HRA / ADAPTACE** translates that into playable systems.
- A warren can leave trace, pressure, smell, wrongness, disturbance or attention, but exact residue language must be audited per warren before final lock.
- A mage may sense a working without being able to name, counter or reproduce it.
- Ordinary witnesses should usually notice consequences, not metaphysical truth.

Related files:

- `magic_warrens_users_canon_bible.md`
- `warren_magic_system_full.md`
- `character_magic_audit_quick_ben.md`
- `medicine_wounds_healing_death_bible.md`
- `moranth_munitions_canon_bible.md`
- `darujhistan_mission_seed_gotm.json`
- `npc_archetypes_darujhistan_seed.json`
- `canon_evidence_index_seed.json`
- `spoiler_schema_seed.json`

## Core Principle

KNIHY / KANON

Confidence: `supported`

Evidence anchors:

- Existing canon bibles establish warrens as access, path, realm, pressure, source or older metaphysical structure, not neutral mana.
- Existing Quick Ben audit establishes that Quick Ben's breadth, masking, preparation and survival tactics are exceptional.
- Existing medicine bible establishes Denul healing as real but limited by skill, availability, exhaustion and circumstance.
- Existing Darujhistan social bible establishes hidden mage power in the city and ordinary witnesses with limited knowledge.
- `claim_imperial_warren_grey_ash_dead_travel_dhg` establishes the Imperial Warren as grey, ashen, dead-feeling, disorienting and unsuitable for clean fast-travel treatment.
- `claim_otataral_kills_magic_but_has_limits_gotm_bh` establishes otataral as anti-magic while preserving limits, containment cases and Elder/older-magic complications.

What the books establish:

- Opening or using a warren can carry bodily, mental, spiritual, social and tactical cost.
- Powerful magic can attract attention from mages, gods, Ascendants, old powers, enemies or local supernatural structures.
- Some workings are obvious: fire, stone rupture, ice, visible shadow, pressure, light, explosion or impossible travel.
- Some workings are subtle: suggestion, false perception, concealment, altered mood, faint wrongness or after-sense.
- A caster's ability to hide a working matters.
- A target or observer's ability to read a working matters.
- Warrens can be unstable, poisoned, wounded, contested or suppressed.
- The Imperial Warren is not clean fast travel; it is strange, unpleasant, grey, dead and politically/logistically loaded.
- Otataral and anti-magic conditions complicate or suppress magic rather than simply being another damage type.

Do not contradict:

- Do not make spells cost only action points.
- Do not make every spell leave a bright visible particle trail.
- Do not make every witness identify a warren by name.
- Do not make Quick Ben's masking normal.
- Do not make Test Ben's prototype spells proof that canon Quick Ben is an Imperial Warren specialist.
- Do not let healing, teleportation or concealment remove story consequences without book-era permission.

Unknowns / audit notes:

- Need scene table for how each warren is sensed, smelled, felt, resisted or identified.
- Need full form-specific audit for Otataral effects by book, item form, exposure and user.
- Need full Quick Ben masking/signature audit.
- Need Darujhistan-specific audit for what the T'orrud Cabal, Baruk, Derudan, Mammot and Vorcan can detect in GotM-era scenes.

---

HRA / ADAPTACE

Every spell or magical action must declare:

```json
{
  "warrenOrPower": "Imperial Warren",
  "castingDepth": "thread | gate | breach | ritual | manifestation",
  "strainCost": 0,
  "attentionCost": 0,
  "residueTags": [],
  "frayCost": 0,
  "convergenceRisk": 0,
  "detectionDifficulty": "mundane | trained | mage | high_mage | ascendant",
  "maskingAllowed": true,
  "otataralInteraction": "blocked | distorted | dangerous | unaffected | needs-audit"
}
```

Minimum game rule:

- No spell is free.
- If a spell has no HP cost, it costs Strain, Attention, Fray, Residue, preparation, debt, time, position or future consequence.

## Casting Depth

KNIHY / KANON

Confidence: `inferred`

Canon basis:

- The books distinguish casual touch, battle sorcery, deep openings, rituals, elder-scale pressure and divine/Ascendant interventions through context rather than a formal UI ladder.
- Mortal use, High Mage use, Elder Warren manifestation and divine intervention are not the same order of event.

Do not contradict:

- Do not call this ladder a book term.
- Do not flatten Elder Warrens, Holds, gods and mortal paths into the same "spell level" scale.

---

HRA / ADAPTACE

Use these implementation depths:

| Depth | Game Meaning | Typical Cost | Typical Trace |
| --- | --- | --- | --- |
| `thread` | light contact, sensing, minor push | low Strain | faint residue |
| `gate` | normal combat spell | moderate Strain/Attention | readable residue |
| `breach` | forced opening, strong effect | high Strain/Attention/Fray | obvious residue or scar |
| `ritual` | prepared strategic working | time, materials, witnesses, Convergence | lasting trace |
| `manifestation` | Elder/Ascendant/god-scale event | scenario consequence | cannot be hidden normally |

Prototype rule:

- Test Ben mostly uses `thread` and `gate`.
- `breach` is rare, loud and dangerous.
- `ritual` and `manifestation` are not normal prototype buttons.

## Cost Types

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Caster exhaustion, fear, coughing, pain, confusion and risk can matter.
- Healers are limited and can be overwhelmed.
- Warren travel can be unpleasant, dangerous or wrong.
- Magic can reveal a caster, expose companions, alter terrain or attract hostile attention.
- Powerful entities and hidden powers can notice disturbances.

Do not contradict:

- Do not let repeated casting be limited only by cooldown.
- Do not make "mana potion" the universal answer to magical exhaustion.

---

HRA / ADAPTACE

Cost tracks:

```json
{
  "Strain": "cost paid by caster body, mind and control",
  "Attention": "who notices that magic happened",
  "Residue": "what trace remains after the working",
  "Fray": "damage or distortion in local reality/terrain/warren fabric",
  "Convergence": "story-level pull toward larger powers and complications",
  "Debt": "social, divine, shadow, faction or old-power obligation",
  "Preparation": "tokens, ritual setup, marked exits, planted signs or allies briefed in advance"
}
```

Implementation notes:

- `Strain` affects action economy, miscast risk and wound interaction.
- `Attention` feeds enemy AI, hidden-power response and social heat.
- `Residue` feeds investigation and detection.
- `Fray` changes map rules: unstable tiles, warped sight, risky pathfinding.
- `Convergence` changes future encounters, omens, reinforcements or major-power intervention.
- `Debt` should be explicit for Shadow, gods, Holds, Ascendants and bargains.

## Residue And Magical Trace

KNIHY / KANON

Confidence: `inferred`

Canon basis:

- The books repeatedly allow characters to sense, recognize, fear, identify, recoil from or misunderstand magical power.
- Different warrens have different textures and implications.
- Some magic leaves physical consequences: ash, ice, stone damage, darkness, fire, pressure, wounds, altered mood or impossible passage.
- Subtle warrens may leave social/mental aftermath rather than visible residue.

Do not contradict:

- Do not invent exact universal residue names as if the books formalize them.
- Do not make subtle warrens visually loud by default.
- Do not make all residue permanent.

---

HRA / ADAPTACE

Residue families:

```json
[
  {
    "residueId": "imperial_grey_trace",
    "canonBasis": "Imperial Warren is grey, dead, unpleasant and travel/logistics-linked.",
    "visual": "grey ash flecking, dull road-edge shimmer, dead horizon tint",
    "detectedBy": ["mage", "claw_cadre", "high_mage", "hidden_city_mage"],
    "ordinaryWitnessReadsAs": "wrong air, sudden fatigue, ash smell, impossible movement"
  },
  {
    "residueId": "denul_warmth",
    "canonBasis": "Denul is healing-associated; visual form needs scene audit.",
    "visual": "subtle flesh-warmth pulse, practical wound closure, no holy sparkle by default",
    "detectedBy": ["healer", "mage", "high_mage"],
    "ordinaryWitnessReadsAs": "wound closes or breathing steadies"
  },
  {
    "residueId": "mockra_unease",
    "canonBasis": "Mockra affects mind, panic, suggestion and perception.",
    "visual": "almost none; small UI distortion only for player readability",
    "detectedBy": ["disciplined_target", "mage", "high_mage"],
    "ordinaryWitnessReadsAs": "fear, confusion, wrong certainty"
  },
  {
    "residueId": "meanas_false_texture",
    "canonBasis": "Meanas is shadow/illusion/deception-adjacent and can alter perception.",
    "visual": "false edge, soft shadow, missing detail, decoy tile",
    "detectedBy": ["trained_scout", "mage", "high_mage"],
    "ordinaryWitnessReadsAs": "misread cover or movement"
  },
  {
    "residueId": "rashan_dark_absence",
    "canonBasis": "Rashan is darkness/shadow-associated and not merely Meanas recolored.",
    "visual": "sight gap, edge darkening, light swallowed",
    "detectedBy": ["assassin", "mage", "shadow_aligned_actor"],
    "ordinaryWitnessReadsAs": "bad shadow or sudden dark"
  },
  {
    "residueId": "driss_stone_pressure",
    "canonBasis": "D'riss is stone-associated.",
    "visual": "cracked stone, heavy edge, raised slab, dust weight",
    "detectedBy": ["stone_priest", "mage", "high_mage"],
    "ordinaryWitnessReadsAs": "stone shifted or wall changed"
  },
  {
    "residueId": "telas_heat_scar",
    "canonBasis": "Telas is fire-associated.",
    "visual": "burnt tile, heat shimmer, ember edge",
    "detectedBy": ["mage", "fire_aspected_actor"],
    "ordinaryWitnessReadsAs": "fire damage"
  },
  {
    "residueId": "otataral_suppression",
    "canonBasis": "Otataral kills, suppresses or distorts magic, but behavior varies by form, containment and magical context.",
    "visual": "magic thins, fails, distorts or hurts caster",
    "detectedBy": ["mage", "otataral_experienced_actor"],
    "ordinaryWitnessReadsAs": "spell failed or air went dead"
  }
]
```

Production rule:

- Every residue entry must remain `needs-audit`, `doc-crosschecked` or `corpus-sampled` until a direct scene audit locks exact visual and detection behavior.

## Detection Ladder

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Different characters know different amounts.
- Ordinary people can witness effects without understanding warrens.
- Soldiers may learn practical danger signs without metaphysical precision.
- Mages, High Mages, elder beings and Ascendants can detect or infer more.
- Hidden city powers in Darujhistan should react differently from public guards.

Do not contradict:

- Do not let a random guard name the warren unless a specific scene supports training.
- Do not make high mages omniscient.
- Do not make masking perfect unless the caster earns it and the opposing detector is weak.

---

HRA / ADAPTACE

Detector tiers:

| Detector | Can Notice | Can Identify | Can Act On |
| --- | --- | --- | --- |
| `mundane_witness` | visible effect, fear, impossible movement | rarely | alarm, rumor, flee |
| `trained_soldier` | tactical danger, caster gesture, aftermath | sometimes broad category | target caster, call support |
| `assassin_or_scout` | concealment break, false cover, movement trace | sometimes | flank, avoid, mark target |
| `mage` | warren trace, residue, active working | often broad warren family | counter, warn, investigate |
| `high_mage` | deeper signature, masking, breach risk | often specific but not always | counter, punish, track |
| `hidden_city_mage` | local disturbance in claimed area | maybe if familiar | increase hiddenPower heat |
| `claw_cadre_mage` | imperial/covert relevance | maybe | report, intercept, mark |
| `ascendant_or_elder` | power-level disruption | by nature/claim | intervene, debt, omen |

Detection outputs:

```json
[
  "felt_wrong",
  "visible_effect_only",
  "warren_trace",
  "identified_path_family",
  "identified_specific_warren",
  "caster_signature_possible",
  "masking_suspected",
  "owner_or_power_attention",
  "spoiler_locked_truth"
]
```

## Masking And Signature

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Some casters are better at hiding, misdirecting, preparing or concealing the source of magic.
- Quick Ben is a special case because his strength includes masking, preparation, contingency and unexpected breadth.
- A caster can be dangerous because others cannot easily read the shape of the work.

Do not contradict:

- Do not make masking a default novice skill.
- Do not make Quick Ben's hidden nature fully visible in early UI.
- Do not make all masking visual invisibility; it can be false origin, weak trace, false trace, delayed trace or debt shifting.

---

HRA / ADAPTACE

Masking actions:

```json
[
  {
    "maskingId": "dampen_trace",
    "effect": "reduce Residue by one tier",
    "cost": "Strain + Suspicion"
  },
  {
    "maskingId": "false_flavor",
    "effect": "residue appears as adjacent or less specific family",
    "cost": "Attention if detected"
  },
  {
    "maskingId": "delayed_echo",
    "effect": "trace appears one round later",
    "cost": "Preparation"
  },
  {
    "maskingId": "borrowed_door",
    "effect": "Quick Ben-only later unlock; trace does not match expected access",
    "cost": "Convergence + Debt"
  }
]
```

Prototype rule:

- Test Ben may use only `dampen_trace`.
- True Quick Ben later may unlock stranger forms after scene audit.

## Otataral And Suppression

KNIHY / KANON

Confidence: bounded `scene-audited` cases; the complete material corpus remains open. This is the shared interpretation for magic and item records. Page numbers below are extracted PDF indices, not printed pagination. Later rows are author-facing material, not GotM-visible tooltip text.

Otataral is dangerous to sorcery, but neither every piece nor every exposure has the same effect. A failed working, an attenuated aura, a person's account of healing and an exceptional late-book manifestation must remain different observations.

| Gate and form | What the scene establishes | Limit and visual brief |
| --- | --- | --- |
| GotM: Lorn's drawn longsword | Toc recognizes the dusty red blade; Lorn describes limits against Imass and related Elder magic. During her later attack a traveller fails to open a warren. [272](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0272.txt), [458](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0458.txt), [459](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0459.txt) | The blade briefly steams and releases cold air. The initial encounter distance is not a measured suppression radius. This weapon does not protect its bearer from an ordinary blade. |
| GotM: Finnest proximity | Tool says the sword will deaden the Finnest's aura, but incompletely. [544](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0544.txt) | This is attenuation, not destruction of a self-contained Omtose Phellack working. Do not turn the Elder qualification into either total immunity or total cancellation. |
| GotM: dust on skin | The growing structure stops moving as Rallick approaches; he tells Vorcan that he rubbed otataral dust into his skin. [631](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0631.txt), [632](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0632.txt) | A specific Rallick/Azath interaction, not a universally safe assassin buff. No permanent visible force-field is specified. |
| DHG: mine deposits and prolonged exposure | Local deposits are shallow rust-coloured seams in limestone/fossil beds. Duiker leaves the cause of imprisoned mages' madness uncertain; Heboric proposes a magical origin for the ore. [28](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0028.txt), [94](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0094.txt), [95](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0095.txt) | Neither an established dose-to-madness rule nor a universal geological recipe. Mine texture does not define every weapon or dust particle. |
| HoC: Kalam's long-knife | A ragged edge needs repeated sharpening; the account describes otataral dust used late in quenching and iron becoming brittle over time. Heat plus sorcery is dangerous in the recalled Y'Ghatan incident. [858](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0858.txt), [859](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0859.txt) | No numeric explosive yield or universal brittle-weapon timer. This is a recalled earlier battle, not the later BH siege. The black, silver-inlaid companion blade on p859 is the other knife, not this one's colour specification. |
| HoC: basalt containment | Tavore says the enclosed sword weakens Topper's portal; his departure and the gate's collapse are narrated. [487](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0487.txt) | Basalt is not perfect shielding; the scene does not measure range or isolate every cause of closure. |
| BH: scabbard and wrapping | Paran names an iron-and-bronze scabbard as containment; Ganath qualifies its effectiveness. Karpolan still senses entropy through the wrapped, sheathed weapon. [665](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0665.txt), [785](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0785.txt) | Do not assume that any leather sheath completely switches the effect off. Magical perception of entropy is not automatically a public glow. |
| BH: Trygalle payment and fragments | Paran pays with Lorn's former sword. Shareholders smash its blade with a two-handed mace; Paran retains a rust-hued shard roughly index-finger length, wrapping it in hide for his belt pouch. [785](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0785.txt), [786](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0786.txt) | Preserve this item's changed state. The episode does not prove a standard Trygalle stock item, universal fragment radius or an intact sword available later. |
| BH: ritual entropy and Elder puzzle | Spite invokes Starvald Demelain in a release whose ward-dissolving force is named otataral. Mappo questions Sorrit's binding; Icarium suggests blood and perhaps otataral in the shattered ice enchantment. [23](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0023.txt), [342](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0342.txt), [343](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0343.txt) | Different scenes, not a repeatable novice Otataral spell. Icarium's alternative causes remain a hypothesis. |
| TCG: healing difficulty | The squad discusses Tavore's reported injuries and otataral preventing much treatment. Elder/ice healing is proposed for testing. [163](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0163.txt), [164](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0164.txt) | This conversation does not show a successful cure or establish a universal Denul/Elder interaction table. |
| TCG: Korabas and the sword | Quick Ben warns that an exposed otataral knife can attract Korabas. Later Tavore's sword trembles with coppery light and the surrounding life withers as Korabas approaches. [947](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0947.txt), [948](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0948.txt), [1253](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1253.txt), [1254](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1254.txt) | Ben's origin explanation and warning retain speaker attribution. The coppery light is a late exceptional effect, not the idle appearance of all ore. D'rek's protection is a separate agency; the sword alone is not a universal shield. |

Living consequences also need individual context. Lorn attributes accelerated healing to otataral in [GotM554](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0554.txt); Rallick notices rapid repair and recalls the powder in [TTH378](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0378.txt). Neither account supplies a safe consumable, standard regeneration rate or identical result for every exposed person. Kulp's account of a mine escapee's madness is conjectural ([DHG285](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0285.txt)); his later access near Heboric is difficult but possible ([287](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0287.txt)).

Remaining audit: implicit mentions, exact containment variants, personal exposure histories and the full Korabas/K'rul/Holds relationship. Do not open a second otataral bible to repeat these findings. Existing evidence IDs distinguish the core sword claim, BH entropy, Rallick's dust and separately gated form/state records.

---

HRA / ADAPTACE

Suppression states:

Deferred draft: the 2026-10-06 user decision freezes this game-design section until the book reference work is ready. The states and resolution suggestions below are not approved rules or canon evidence.

```json
[
  "warren_blocked",
  "spell_distorted",
  "caster_backlash",
  "residue_erased",
  "residue_poisoned",
  "healing_complicated",
  "travel_denied"
]
```

These state names are proposed game outcomes, not seven proven material abilities. In particular, erased or poisoned residue requires an individual justification; it is not automatically created by every contact.

For each encounter, resolve material form, drawn/contained state, exposure, target working, caster context and book gate before choosing no effect, attenuation, interference or failure. Radius, duration and action costs are authored balance values. Unknown interaction means an unresolved design case, not automatic total suppression.

- Keep hostile and friendly magic under the same encounter rule, including healing and travel.
- Give the player an explicit preview of the tested effect. A rare mission-specific modifier is preferable to silently cancelling all buffs around any ore.
- Basic VFX may use thinning or interruption; the GotM brief steam/cold-air event and TCG coppery-light event are separate scene variants. Do not display a permanent silence dome.
- Do not grant an otataral warren to Test Ben. Do not make powder a safe regeneration consumable or turn the heat account into a player crafting formula.

## Darujhistan Mission Consequences

KNIHY / KANON

Confidence: `doc-crosschecked`

Canon basis:

- Darujhistan has ordinary civic witnesses, assassins, noble politics and hidden mage powers.
- GotM-era mission text must not expose later book truths or overexplain hidden structures.
- The T'orrud Cabal is distinct from ordinary council or generic mage guild logic.

Do not contradict:

- Do not make every spell instantly summon Baruk or the Cabal.
- Do not make all guards magically literate.
- Do not let flashy magic in a city leave no social trace.

---

HRA / ADAPTACE

Mission heat reactions:

```json
{
  "public": "ordinary alarm, rumor, guard pressure",
  "estate": "servants, gates, noble agents and witnesses become cautious",
  "guild": "assassins or watchers reassess contract risk",
  "hiddenPower": "Cabal-linked observers notice impossible residue or repeated breach",
  "imperialExposure": "Malazan covert presence becomes easier to connect to the incident"
}
```

Example triggers:

- `thread` casting in shadow: small or no public heat, possible mage residue.
- `gate` casting in street: public heat + witness reports.
- `breach` casting near estate/shrine/cabal-sensitive site: hiddenPower heat.
- Imperial Warren visible travel: imperialExposure heat.
- Magic near Moranth munitions: special risk; avoid uncontrolled warren draws near volatile material until sapper rules are locked.

## Test Ben Imperial Warren Rules

KNIHY / KANON

Confidence: `game-adaptation`

Canon boundary:

- Test Ben is not canon Quick Ben.
- Imperial Warren use is allowed for prototype mechanics because it is tactically useful and already documented in existing bibles.
- The prototype must keep the Warren unpleasant, costly, grey and risky.

---

HRA / ADAPTACE

Spell cost defaults:

| Spell | Depth | Strain | Attention | Residue | Special Risk |
| --- | --- | ---: | ---: | --- | --- |
| `Warren Sense` | thread | 1 | 0 | faint trace | false positives near old magic |
| `Grey Step` | gate | 2 | 1 | `imperial_grey_trace` | exit drift if Strain high |
| `Ash Door` | gate | 3 | 2 | `imperial_grey_trace` | enemy can investigate door |
| `Imperial Seal` | gate | 3 | 1 | `sealed_edge_trace` | Fray if blocking active magic |
| `Road Survey` | thread | 2 | 1 | faint trace | reveals routes, not truth |
| `Dust Lance` | gate | 3 | 2 | grey impact scar | should remain lesser damage than dedicated combat warrens |
| `Breach Audit` | thread/gate | 2-4 | 2 | diagnostic trace | may attract what is being audited |
| `Wrong Horizon` | passive backlash | variable | variable | unstable trace | exits off target or raises hiddenPower heat |

Design rules:

- Imperial Warren damage should feel like pressure, road-tear, ash impact or dead-space force, not fireball.
- Best Imperial Warren gameplay is routing, sealing, scouting, extraction and combo setup.
- Repeated use should raise `imperialExposure` or `hiddenPower` heat in urban missions.

## UI And Player Feedback

KNIHY / KANON

Confidence: `game-adaptation`

This section is game translation, not book fact.

Do not contradict:

- UI may explain player rules, but it must not expose hidden canon knowledge.
- Early UI must not reveal Quick Ben's hidden full nature.

---

HRA / ADAPTACE

Recommended UI elements:

- small Strain pips near caster actions
- residue icon on affected tile only when the party can plausibly sense it
- ordinary witnesses shown as alarm/rumor markers, not "they detected Meanas"
- hidden-power heat shown abstractly unless the party knows who is watching
- tooltip split:
  - player rule: "Leaves a faint grey trace"
  - lore lock: "Specific source unknown"

Visibility rules:

```json
{
  "playerCanSeeResidue": "only if party has relevant sense, spell made visible effect, or tutorial mode is active",
  "enemyCanSeeResidue": "based on detector tier and masking",
  "codexCanNameWarren": "only if safeVisibleFromBook and party knowledge allow it"
}
```

## Immediate Audit Queue

KNIHY / KANON

1. Imperial Warren scene table from `dhg`, `bh` and later mentions, expanding from the current direct evidence claims into exact scene-by-scene behavior.
2. Otataral full item/material/suppression audit by form and book.
3. Quick Ben masking/signature scene audit.
4. Darujhistan Cabal/Baruk/Derudan/Mammot/Vorcan detection audit.
5. Warren-by-warren residue scene audit: Mockra, Meanas, Rashan, Denul, D'riss, Telas, Ruse, Thyr, Serc.
6. Magic near Moranth munitions: sapper safety and misfire audit.

---

HRA / ADAPTACE

Next buildable artifacts:

1. `warren_residue_model_seed.json`
2. mission rules for `public`, `hiddenPower` and `imperialExposure` heat changes
3. spell schema fields for `strainCost`, `attentionCost`, `residueTags`, `frayCost`, `detectionDifficulty`
4. AI rules for mage detector priorities
5. HUD icons for Strain, Residue, Attention and Fray
