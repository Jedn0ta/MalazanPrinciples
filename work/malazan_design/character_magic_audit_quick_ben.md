# Quick Ben Magic Audit - Canon First

Canon-facing audit of Ben Adaephon Delat / Adaephon Ben Delat / Quick Ben, focused on magic, secrecy and prototype-safe adaptation.

Purpose:

- distinguish canon Quick Ben from prototype Test Ben
- avoid giving every mage Quick Ben's exception status
- identify confirmed magical behavior before assigning skills
- preserve spoilers and hidden structure for later-game reveal

Rule:

- Above the separator is book/canon material and cautious synthesis.
- Below the separator is game adaptation.
- Do not expose all of Quick Ben's hidden nature in early-game UI.
- Do not treat Test Ben as canon Quick Ben unless explicitly converted.

Confidence:

- `explicit`: directly named/described in the books.
- `supported`: strongly supported by repeated context, but exact limits may be partial.
- `inferred`: cautious synthesis; needs deeper audit before final lock.
- `needs-audit`: known topic, not enough checked context yet.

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

## Identity And Names

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `gotm`: gives the name Ben Adaephon Delat; Pearl states he is supposed to be dead among High Mages who fell to the Empire in Seven Cities.
- `dhg`: Mebra fears whether he could escape Quick Ben with his warrens unveiled.
- `moi`: introduces himself as Adaephon Ben Delat and says to call him Quick Ben.
- `bh`, `dod`: High Mage Ben Adaephon Delat / Adaephon Ben Delat used by others.

What the books establish:

- Quick Ben's name order varies in text and dialogue.
- He is known to Malazans as Quick Ben.
- His full name carries weight, recognition and fear.
- He has a past in Seven Cities and is supposed to have died.
- He is a High Mage, but the title is politically and personally complicated.

Do not contradict:

- Do not treat "Quick Ben" as a birth-name style label.
- Do not make his past public common knowledge.
- Do not present his death-survival mystery as ordinary resume padding.

---

HRA / ADAPTACE

Character record:

```json
{
  "displayName": "Quick Ben",
  "trueNames": ["Ben Adaephon Delat", "Adaephon Ben Delat"],
  "publicTier": "Bridgeburner mage / High Mage",
  "hiddenTier": "exceptional multi-warren actor",
  "earlyGameDisclosure": "partial"
}
```

## Core Character Read

KNIHY / KANON

Confidence: `supported`

Primary book context:

- `gotm`: manipulates Shadow Realm/demonic situations and survives impossible pressure.
- `moi`: consults with old powers, carries a calling pebble, works through multiple paths.
- `bh`: Tavore, Kalam, Shadowthrone, Cotillion and others treat him as dangerous, useful and secretive.
- `dod`: still operates as High Mage among the Bonehunters; others react strongly to his name.

What the books establish:

- Quick Ben is not only powerful; he is strategic, evasive and layered.
- He often works through preparation, concealment, bargains, signals, hidden threads and timing.
- He is frightened at times, and that matters: he is not invulnerable.
- Kalam knows him well and still does not fully understand him.
- Shadowthrone speaks of debts, traps, threads and impossible skeins around him.

Do not contradict:

- Do not make Quick Ben a straightforward blaster wizard.
- Do not make him fearless.
- Do not make him fully transparent to party members.
- Do not make his secrecy merely comic; it is part of his survival and threat profile.

---

HRA / ADAPTACE

Design pillars:

- Hidden depth
- Contingency
- Debt
- Improvisation
- Multi-layered escape
- High strain when caught unprepared

Suggested UI:

- Early game shows only known prepared forms.
- Later reveals hidden "threads" or sealed tabs when story catches up.
- Some abilities appear as one-use contingencies rather than normal spell buttons.

## Confirmed / Strongly Supported Magic Access

KNIHY / KANON

Confidence: `supported`

Primary checked evidence:

- `gotm`: Quick Ben's soul leaves his body and journeys into Shadow Realm.
- `dhg`: Mebra fears Quick Ben with his warrens unveiled.
- `moi`: uses Hood's Warren, D'riss and Sere in active mission contexts.
- `moi`: carries a waterworn pebble as a call-token for an old witch of Tennes.
- `bh`: uses or travels through Imperial Warren and reports on threats inside it.
- `bh`: deals with Shadowthrone through debt and summons/transport.
- `bh`: conjured/maintained rope or support magic is implied during the sky keep climb scene, then dispelled/failed.
- `bh`: recognizes Ruse and Mockra/Rashan/Imperial interactions in chaotic Malaz City magical combat.
- `dod`: uses acorns/signals in large-scale Bonehunter operations.

What this establishes:

- Quick Ben has access beyond a normal single-warren mage.
- He can move, sense, identify, bargain and prepare across multiple magical systems.
- His access is not always reliable under hostile conditions.
- Some of what he does may be objects, signals, allies, debts or prior preparation rather than direct casting.

Unknowns / audit notes:

- Full list of his warrens must be built scene-by-scene.
- Later revelations about souls/identity must be audited before being used as explicit mechanics.
- Do not assume every warren he recognizes is one he can fully command.

---

HRA / ADAPTACE

Model as layered access:

```json
{
  "confirmedWorkingAccess": ["Imperial Warren", "D'riss", "Sere", "Hood's Warren"],
  "confirmedShadowRelation": "Shadow Realm travel/contact, but not simple ownership",
  "confirmedIdentification": ["Ruse", "Mockra", "Rashan"],
  "preparedTokens": ["pebble/call-token", "acorn/signal"],
  "hiddenAccess": "locked until deeper audit"
}
```

## Shadow, Shadowthrone And Cotillion

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `gotm`: Quick Ben's soul travels into Shadow Realm.
- `bh`: Cotillion's regard suggests knowledge of Quick Ben's deeper secrets.
- `bh`: Shadowthrone has history with Delat and speaks of betrayal, debts, threads and traps.
- `bh`: Quick Ben accepts a debt to Shadowthrone to reach another scene.

What the books establish:

- Quick Ben has significant Shadow-related history.
- Shadowthrone is not simply his patron; the relationship is adversarial, transactional, old and personal.
- Cotillion appears to know or suspect more about him than Kalam does.

Do not contradict:

- Do not make Quick Ben a priest/servant of Shadow.
- Do not make Shadowthrone's help free.
- Do not make Shadow travel a normal teleport spell.

---

HRA / ADAPTACE

Mechanics:

- Shadow bargain: immediate rescue or reposition, later debt marker.
- Hidden attention: Shadow powers may react to Quick Ben use.
- Kalam synergy: Kalam can trigger prepared signal if carrying token.

## Imperial Warren

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `bh`: Quick Ben emerges from the Imperial Warren coughing and calls it awful.
- `bh`: Tavore expects him to operate in it as High Mage.
- `bh`: Quick Ben and Kalam investigate K'Chain Che'Malle / sky keep presence there.
- `bh`: Quick Ben speculates it may have older K'Chain Che'Malle relation but does not confirm it.

What the books establish:

- Quick Ben can use/travel the Imperial Warren.
- He dislikes it and it taxes him.
- It can surprise even him.
- His authority there is not absolute.

Do not contradict:

- Do not make Imperial Warren use clean, safe or comfortable.
- Do not make Quick Ben always understand what is inside it.

---

HRA / ADAPTACE

For Test Ben prototype, Imperial Warren is the only default warren:

- short reposition
- extraction
- breach/seal
- scouting trail
- wrong-horizon risk

For canon Quick Ben later:

- Imperial Warren remains one tool among many, not his identity.

## D'riss / Stone

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `moi`: Quick Ben uses D'riss, Path of Stone, to move through walls/stone.

What the books establish:

- He can use D'riss practically and tactically.
- Stone movement is difficult; different materials matter.
- He uses ancient words and understands resistance/friction.

Do not contradict:

- Do not make wall-phasing effortless.
- Do not allow D'riss through every material equally.

---

HRA / ADAPTACE

Later Quick Ben skill:

- `Path of Stone`: move through stone wall segment or ignore one masonry obstacle.
- Cost rises with mixed materials, wards, blood, mortar or living roots.

## Sere / Sky

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `moi`: Quick Ben chooses Sere, Path of the Sky, to go over rather than under.

What the books establish:

- He can use Sere for route choice / movement.
- It is distinct from D'riss and chosen tactically based on terrain.

Unknowns / audit notes:

- Sere/Serc terminology and Osserc relation need separate audit before larger skill tree.

---

HRA / ADAPTACE

Later Quick Ben skill:

- `Sky Path`: bypass low obstacles, cross gap, alter elevation path.
- Not flight by default.

## Hood's Warren

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `moi`: Quick Ben uses Hood's Warren and notes its unpleasantness/resistance context.
- `moi`: Hood's Warren is involved in infection/poisoning discussion around warrens.

What the books establish:

- Quick Ben can operate in/through Hood's Warren.
- It is death-associated, cold/lifeless and unpleasant.
- Use does not make him a priest of Hood.

Do not contradict:

- Do not turn this into routine necromancer class access.
- Do not give free resurrection.

---

HRA / ADAPTACE

Later Quick Ben skill:

- `Deathward Passage`: enter death-adjacent route to avoid living detection.
- Risk: morale shock, undead attention, wound/Strain.

## Prepared Tokens And Signals

KNIHY / KANON

Confidence: `explicit`

Primary book context:

- `moi`: Quick Ben gives/uses a waterworn pebble as a call-token with an old witch of Tennes.
- `bh`: Kalam uses an acorn-like signal tied to Quick Ben; Quick reacts from afar.
- `dod`: Quick Ben uses acorns/signals in later military action.

What the books establish:

- Quick Ben's magic includes preparation, tokens and remote signal logic.
- Some "spells" are prearranged systems, not improvised energy blasts.

Do not contradict:

- Do not expose these as unlimited inventory consumables.
- Do not let any mage create Quick Ben-level contingency tokens.

---

HRA / ADAPTACE

Mechanics:

- `Prepared Token`: before mission, assign one ally a signal.
- Trigger: ally spends action or special condition.
- Effect: Quick Ben may respond with extraction, illusion, seal, warning or delayed spell.
- Cost: consumes preparation slot and can create debt/Attention.

## Tactical Personality

KNIHY / KANON

Confidence: `supported`

What the books establish:

- Quick Ben often understands more than he says.
- He jokes or deflects under pressure.
- He is willing to retreat, hide, bargain, improvise and use others' assumptions.
- He can be genuinely afraid; fear does not erase competence.
- Kalam is his crucial practical partner and counterweight.

Do not contradict:

- Do not make him solemn archmage stereotype.
- Do not make him omnipotent planner.
- Do not remove Kalam from his tactical grammar.

---

HRA / ADAPTACE

Quick Ben combat identity:

- support/controller mage
- hidden contingency specialist
- high-risk escape artist
- battlefield analyst
- combo enabler rather than damage leader

Good pair abilities:

- `Kalam Signal`: Kalam can trigger a prepared Quick Ben effect from stealth.
- `Old Friends, Bad Plan`: if Kalam and Quick Ben both spend action, one impossible reposition or decoy is allowed, but raises Attention.
- `Do Not Ask`: Quick Ben performs an undisclosed support action; UI reveals effect only after use.

## Test Ben Versus Canon Quick Ben

KNIHY / KANON

Confidence: `inferred`

Canon basis:

- A normal mage should not have Quick Ben's breadth.
- Quick Ben's breadth is tied to secrets and later revelations.
- The prototype needs a playable mage without breaking canon.

---

HRA / ADAPTACE

Test Ben is a prototype stand-in:

- Uses only Imperial Warren at first.
- Has no exposed multi-warren tree.
- Can test movement, breach, scouting and seal mechanics.
- Does not reveal Quick Ben's full canon.

When converting to canon Quick Ben:

- Preserve hidden layers.
- Unlock other paths by story audit, not ordinary leveling.
- Make some powers one-use or conditional.
- Track debts to Shadowthrone/Cotillion/old powers.

## Attribute Draft

KNIHY / KANON

Confidence: `inferred`

Canon-based relative profile:

- body: modest / mortal
- blade: low compared to Kalam/Whiskeyjack
- sapper: low to moderate by association, not Fiddler-level
- warren: exceptional
- control: exceptional but not flawless
- masking: very high
- command: moderate; strategic but not battlefield commander like Whiskeyjack/Tavore
- shadow: high by association/history, not assassin skill like Kalam
- will: very high
- presence: high among those who know what he is
- ascendance: ambiguous / hidden; needs late-series audit

Do not contradict:

- Do not give him high physical melee stats.
- Do not give him full party-leader command by default.
- Do not represent hidden ascendance/soul mystery plainly in early-game stats.

---

HRA / ADAPTACE

Prototype stat block:

```json
{
  "character": "Test Ben",
  "hp": 55,
  "movement": 4,
  "meleeDamage": 8,
  "rangedDamage": 6,
  "warrenPower": 80,
  "control": 75,
  "masking": 70,
  "strainLimit": 60,
  "command": 45,
  "stealth": 45,
  "special": "Imperial Warren control"
}
```

Canon Quick Ben later:

```json
{
  "character": "Quick Ben",
  "hp": 65,
  "movement": 4,
  "meleeDamage": 8,
  "rangedDamage": 8,
  "warrenPower": 95,
  "control": 92,
  "masking": 98,
  "strainLimit": 82,
  "command": 60,
  "stealth": 65,
  "ascendance": "hidden/locked",
  "special": "multi-warren contingency"
}
```

## Immediate Audit Queue

KNIHY / KANON

1. `gotm`: Shadow Realm journey, Pearl/demon, Darujhistan infiltration.
2. `moi`: D'riss, Sere, Hood's Warren, Tennes witch, Pannion/Coral context.
3. `bh`: Imperial Warren, Shadowthrone debt, Kalam signals, sky keep mission, Y'Ghatan aftermath.
4. `dod`: High Mage cadre, acorns/signals, late Bonehunter usage.
5. `tcg`: final Quick Ben revelations and limits.

---

HRA / ADAPTACE

Next buildable artifacts:

- `test_ben_spell_kit.md`
- `quick_ben_hidden_unlock_plan.md`
- `quick_ben_token_system.md`
- `quick_ben_kalam_combo_rules.md`
