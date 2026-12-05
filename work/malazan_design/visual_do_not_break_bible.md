# Visual Do-Not-Break Bible - Canon First

Canon-facing and production-facing guardrail for character art, battlefield art, object art, UI, portraits and pixel-art direction.

## Scope of production rules — 2026-12-05

Use the [visual profiles](VISUAL_PROFILES.md) to select the output medium and the [production brief](PRODUCTION_BRIEF.md) to record its scene, evidence and production choices. Pixel sizes, sprite palettes, minimal rendering, pixel-art animation and the example styleFamily below belong to the historical legacy-pixelart profile only. They are not global requirements for photorealistic postcards, detailed 3D models or the newer BG2-inspired RPG direction. Existing book-supported traits remain applicable in every medium, subject to their own scene and spoiler gates. Thematic art-direction statements are interpretations, not literal physical facts from the novels.

Purpose:

- stop visual drift between iterations
- separate book-confirmed visual facts from prototype locks
- preserve the approved minimalist pixel-art direction within the legacy-pixelart prototype
- prevent AI-looking overrendering, manga/anime drift, chibi proportions, bad crops and UI artifacts
- provide rules before creating more sprites, busts, icons or level-editor assets

Rule:

- Above every separator is book/canon material or clearly marked visual status.
- Below every separator is game adaptation and production direction.
- A prototype lock is not automatically canon.
- A canon lock overrides a prototype lock.
- Anything visually uncertain must be marked `needs-visual-audit`.

Related files:

- `character_canon_bible_bridgeburners.md`
- `character_canon_bible_gardens_of_the_moon.md`
- `item_visual_bible.md`
- `item_canon_bible.md`
- `ecology_canon_bible.md`
- `warfare_armies_tactics_canon_bible.md`
- `languages_names_speech_registers_bible.md`

## Visual Status Labels

KNIHY / KANON

Confidence: `supported`

Use these labels in every visual entry:

- `canon-explicit`: direct visual description from the books.
- `canon-supported`: strongly supported by repeated book context, role, culture or scene.
- `prototype-lock`: approved for current game prototype, but not proven by text.
- `user-approved-direction`: approved art-direction preference, not book evidence.
- `needs-visual-audit`: known issue requiring deeper book search.
- `forbidden`: visual choice already rejected or contradicts canon/art direction.

Do not contradict:

- Do not call a visual detail canon unless it is checked in the corpus.
- Do not delete a user-approved prototype rule just because canon is not final yet; mark it correctly.
- Do not let generated art override this document.

---

HRA / ADAPTACE

Every asset ticket should include:

```json
{
  "canonVisualStatus": "canon-explicit / canon-supported / prototype-lock / needs-visual-audit",
  "eraTag": "gotm-darujhistan",
  "styleFamily": "minimal_proportional_pixelart",
  "bookVisualBasis": {},
  "gameVisualDesign": {},
  "forbiddenTraits": [],
  "auditNotes": []
}
```

## Canon Visual Production Contract

KNIHY / KANON

Confidence: `supported`

Every production-facing visual entry must separate:

- `bookVisualBasis`: what the books explicitly show, describe, imply through repeated scene context, or leave unknown.
- `gameVisualDesign`: what the game adds for readability, animation, UI, silhouette, scale and tactical clarity.

Do not contradict:

- Do not present invented visual detail as book fact.
- Do not reduce a character to hair/beard notes.
- Do not reduce an item to stat function without material, silhouette and handling.
- Do not reduce magic to color alone.
- Do not let one approved generated image override later corpus evidence.

---

HRA / ADAPTACE

Required visual fields by asset type:

Character visual audit:

```json
{
  "assetType": "character",
  "characterId": "example",
  "eraTag": "gotm",
  "bookVisualBasis": {
    "bodyBuild": "height, mass, age-read, posture, movement quality",
    "faceHeadHair": "face shape, skin tone where known, hair, beard, eyes, scars, expression",
    "raceCultureMarkers": "race, people, tattoos, filed teeth, ornaments, body marks, cultural loadout",
    "clothingArmor": "cloth, armor, cloak, boots, belts, military marks, civilian marks",
    "weaponsEquipment": "weapons, packs, pouches, tokens, tools, trophies, amulets",
    "conditionState": "wounds, fatigue, possession, ascension, death/ghost state, era changes",
    "sourceAnchors": []
  },
  "gameVisualDesign": {
    "silhouette": "what must read at 32-96 px",
    "palette": [],
    "spriteScale": "relative height and mass",
    "poseLanguage": "idle, walk, attack, talk, wounded posture",
    "animationNotes": "movement motifs and forbidden motion",
    "portraitBustRules": "crop, facing, expression, transparent background",
    "forbiddenLook": []
  }
}
```

Item/material visual audit:

```json
{
  "assetType": "item_or_material",
  "itemId": "example",
  "bookVisualBasis": {
    "material": "metal, cloth, stone, wood, bone, glass, powder, oil, paper, unknown",
    "shapeAndScale": "how large, carried/worn/placed, silhouette",
    "surfaceAndColor": "book-described color, shine, grime, damage, inscriptions",
    "handling": "how it is carried, opened, thrown, worn, consumed or stored",
    "sourceAnchors": []
  },
  "gameVisualDesign": {
    "iconSilhouette": "readable inventory shape",
    "worldSprite": "map object shape",
    "animationStates": "idle, use, open, break, burn, spill, throw",
    "palette": [],
    "forbiddenLook": []
  }
}
```

Magic visual audit:

```json
{
  "assetType": "magic_or_warren",
  "effectId": "example",
  "bookVisualBasis": {
    "visibleEffect": "light, ash, shadow, water pressure, heat, absence, none",
    "sensoryEffect": "smell, pressure, cold, fear, wrongness, sound, silence",
    "physicalConsequence": "burn, crack, wound closure, wet tile, dead air",
    "sourceAnchors": []
  },
  "gameVisualDesign": {
    "vfxFamily": "pixel animation family",
    "palette": [],
    "shapeLanguage": [],
    "animationMotion": "how it appears/disappears",
    "intensityRule": "thread/gate/breach/ritual scaling",
    "forbiddenLook": []
  }
}
```

## Global Pixel-Art Direction

KNIHY / KANON

Confidence: `inferred`

Book-facing premise:

- Malazan visuals should feel grounded, worn, varied by culture and role.
- Bridgeburners are veterans, not identical fantasy class avatars.
- The setting is not clean heroic high fantasy and not exaggerated manga fantasy.

Do not contradict:

- Do not make all Bridgeburners equally ragged.
- Do not make every character dark-cloaked and hooded.
- Do not make every soldier visually miserable in the same way.
- Do not make canon characters look like generic RPG classes.

---

HRA / ADAPTACE

Approved art direction:

- Simple proportional pixel art.
- No oversized heads.
- No chibi proportions.
- No manga/anime facial language.
- No over-rendered AI painterly detail.
- No glossy mobile-game fantasy.
- Normal fantasy colors: muted but readable, not monochrome, not only brown/grey.
- Inspired by the clarity and reduction of minimalist action RPG pixel art, but not copied.
- Faces can be extremely simplified; readable silhouette matters more than facial detail.
- Keep body proportions adult and grounded.
- Distinct silhouette first, costume detail second.

Palette rules:

- Avoid one-note palettes.
- Use dusty leather, dark cloth, muted steel, old red, soot black, ochre, faded blue, pale bone, olive, sand and weathered wood.
- Magic colors should be restrained and tied to actual effect.
- Avoid universal blue/purple glow.

Pixel rules:

- Edges must be crisp.
- No soft AI smears.
- No half-transparent white halos.
- No random white pixels around transparent assets.
- No accidental grey/white background squares behind portraits or sprites.

## Character Sprite Rules

KNIHY / KANON

Confidence: `supported`

Core canon rules:

- Characters must differ by role, body, age, culture and personality.
- Bridgeburners are not one uniform ragged mass.
- Kalam is physically formidable and should not read smaller/weaker than Quick Ben.
- Fiddler is male.
- Trotts is Barghast, with woad tattoos, filed teeth and many charms/trophies.
- Whiskeyjack is a veteran commander and should read as worn, restrained and bearded in current canon-facing depiction.
- Mallet is a soldier/healer, not a priestly robe healer; do not remove limbs without canon reason.

Do not contradict:

- Do not make Fiddler a woman.
- Do not make Kalam small or slight.
- Do not make Trotts under-decorated or culturally blank.
- Do not make Whiskeyjack a giant sword hero.
- Do not make Quick Ben a generic wizard with decorative robe overload.
- Do not make Sorry/Apsalar a childlike cute rogue.

---

HRA / ADAPTACE

Sprite style:

- Character sprites stand on the optical center of their hex, slightly lower than geometric center.
- No floating.
- No large fake floor shadow. Use no shadow or a tiny contact pixel/shadow only if it improves grounding.
- No rectangle around character.
- Hover/selection must use silhouette outline, not a bounding box.
- Hover outline: white or pale outline around silhouette.
- Selected outline: active silhouette outline; no filled rectangle.
- Health bar above head only when needed; no name labels over heads in normal battle view.
- All core character field sprites should be slightly smaller than earlier oversized tests.
- All heads in the left-side HUD should face right.

Sprite poses to build later:

- idle
- walk
- melee
- ranged/throw
- crouch
- sneak
- talk
- wounded
- downed/incapacitated

Forbidden:

- big heads
- bobble animations where feet slide
- idle animation that changes position
- flickering-only animation
- rectangular hover box
- mismatched eye style where one eye is dominant or misplaced
- AI-smoothed facial detail

## Core Character Visual Locks

KNIHY / KANON

Confidence: mixed; see per row.

| Character | Era | Canon / Prototype Visual Lock | Status | Do Not Break |
| --- | --- | --- | --- | --- |
| Whiskeyjack | `gotm` | bearded veteran commander, worn but not oversized, practical soldier silhouette | `canon-supported` | beard visible, no giant sword posture, no youthful clean hero |
| Kalam | `gotm/dhg` | dark Seven Cities assassin, physically powerful, twin long-knives | `canon-supported` | never smaller/weaker than Quick Ben; no braids/cornrows unless audited |
| Kalam long hair | prototype | long dark hair approved for current sprite direction | `prototype-lock` | keep until deeper audit, but do not call it canon yet |
| Quick Ben / Test Ben | prototype | restrained mage silhouette, no overdecorated wizard look | `canon-supported` | not a robe wizard stereotype |
| Quick Ben bald head | prototype | approved prototype direction | `prototype-lock` | keep for current Test Ben, but audit canon before final |
| Fiddler | `gotm/bh` | male sapper, russet beard with grey by later era, older veteran later | `canon-supported` | never female; not young/clean; close attack plus sapper kit |
| Mallet | `gotm/moi` | soldier healer, practical, intact unless scene proves otherwise | `canon-supported` | no missing arm; no priest robe |
| Trotts | `gotm` | Barghast, woad tattoos, filed teeth, charms/trophies | `canon-explicit/supported` | not plain barbarian; not under-accessorized |
| Sorry/Apsalar | `gotm/dhg` | era-sensitive possession/Apsalar distinction | `needs-visual-audit` | do not make cute generic rogue |
| Rallick Nom | `gotm` | Darujhistan assassin, controlled, urban | `canon-supported` | not Kalam clone |
| Kruppe | `gotm` | fat, threadbare, verbose social mask | `canon-supported` | not a weak joke unit |
| Tool | `gotm` | T'lan Imass ancient undead warrior | `canon-supported` | not normal skeleton warrior |
| Anomander Rake | `gotm` | black-skinned Tiste Andii, white mane, Dragnipur context | `canon-explicit/supported` | not pale elf; not ordinary unit |

---

HRA / ADAPTACE

Current prototype core party:

- Whiskeyjack
- Kalam
- Fiddler
- Test Ben / Quick Ben prototype

Production notes:

- If a generated asset violates any `Do Not Break`, reject it before polishing.
- If a desired visual is prototype-only, put it in metadata so later canon audit can revise it without confusion.
- Keep visual differences strong even at small scale: height, hair mass, cloak shape, weapon silhouette, shoulder mass, props.

## Portrait / Bust Rules

KNIHY / KANON

Confidence: `supported`

Canon-facing rule:

- Portraits must preserve character identity and era.
- Later-era face states should not be used for early-era missions without tagging.
- Fiddler/Strings and Crokus/Cutter identity changes require era-sensitive portraits.

Do not contradict:

- Do not crop away canonical identifiers.
- Do not use a random torso where a face/bust is expected.
- Do not put a character in the wrong era state.

---

HRA / ADAPTACE

Approved HUD bust direction:

- Left vertical party strip, Baldur's Gate-like placement.
- Busts start aligned below battlefield top line.
- Busts sit near the left viewport edge, with battlefield shifted right.
- Every bust faces right.
- Status bars attach directly to the bottom of the bust.
- No large frame around each bust by default.
- Only selected hero gets silhouette outline.
- Bust background must be transparent.
- No grey square behind bust.
- No white crop artifacts.
- Do not crop off top of head.
- Bust should show large face/head and upper bust, not tiny full-body torso.
- If full character is shown in a status dialog, it can be a separate cutout with outline, not inside a square.

Status bars:

- Narrow, attached under bust.
- Text can be inside bars if needed.
- Do not overlap text and art.
- Bars should be no wider than bust.
- Health/movement/strain/magic bars should use compact colors and pixel edges.

Interactions:

- Click bust to select.
- If selected and clicked again, open inventory/skills/attributes panel.
- Double-click is optional later, not required for current behavior.

## Battlefield / Hex Visual Rules

KNIHY / KANON

Confidence: `inferred`

Book-facing basis:

- Terrain should communicate tactical reality: elevation, shadow, obstacle, cover, climb, line of sight and danger.
- Darujhistan/Pale/Seven Cities terrains must not look interchangeable once final environments are made.

Do not contradict:

- Do not use visual clutter that hides tactical readability.
- Do not decorate tiles with random marks that look like artifacts.

---

HRA / ADAPTACE

Hex grid:

- Grid lines should be nearly invisible.
- Hover highlights only the tile, not the whole grid.
- Move range, attack range and spell range should color valid tiles clearly but lightly.
- During attack/special mode, do not darken the whole grid; only mark affected/valid tiles.
- No random dots/lines on tile surfaces unless they are intentional terrain texture.
- Tile color should be unified by level biome; use variation through texture, not random color patches.

Elevation:

- Raised tiles must show correct side geometry and bottom edges.
- Base-layer lower edges must render correctly.
- +1 elevation: climbable.
- +2 elevation: costly/difficult.
- +3 elevation: blocked unless special ability/object/route allows.
- Shadows under raised tiles should not make objects look like they float.

Placement:

- Characters, enemies and objects sit slightly below tile center for optical grounding.
- No floating barrels, chests, enemies or heroes.
- Use tiny contact shadow only if necessary; otherwise no fake shadow.

Biomes:

- Prototype may use desert/packed earth first.
- Grass variant allowed later.
- Do not make every battlefield one giant regular hexagon; maps can have irregular edges.

## Object Visual Rules

KNIHY / KANON

Confidence: `inferred`

Book-facing basis:

- Objects should feel useful, physical and tactical, not placeholder shapes.
- Materials should be grounded: wood, iron, clay, stone, bone, cloth, rope, leather.

Do not contradict:

- Do not use abstract ovals/rectangles as final props.
- Do not give every object a permanent outline.
- Do not let props float above tiles.

---

HRA / ADAPTACE

Object outline:

- No permanent outline.
- On hover: white silhouette outline only.
- No internal outline on hover.
- Display object name near hover, not permanently on map.

Required object categories:

- `breakable`: barrel, crate, weak barricade.
- `openable`: chest.
- `unbreakable`: rock, boulder, tree.
- `pickup`: mushrooms, small bones, loose object.
- `blocking`: trunk, large rock, wall segment.
- `cover`: low wall, boulder, crate stack.
- `lineOfSightBlock`: high rock, wall, tree trunk/canopy object.

Specific prototype rules:

- Barrel: use the earlier preferred barrel direction; larger by about 20% compared with too-small tests; no permanent outline.
- Chest: one chest only unless editor places more; complete all sides; lock centered on front face; no internal hover outline.
- Boulder: not an oval; irregular rock silhouette with facets.
- Stones: multiple small variants, not copy-paste ovals.
- Tree: must read as a standing tree, not fallen trunk; show root and trunk; canopy optional depending scale.
- Trunk across tiles: can exist as separate object later, but standing tree requested for object set.
- Mushrooms: stylized but not blob/oval; outline only on hover.
- Well: needs clear rim/depth, not unfinished circle.
- Campfire: clear stones/embers/flame, but not noisy.
- Banner: fabric + pole, readable silhouette, no excessive detail.
- Bones: allowed as pickup later, but remove if visually noisy in prototype.

## UI / HUD Rules

KNIHY / KANON

Confidence: `inferred`

Book-facing basis:

- UI style should support Malazan tone: restrained, tactical, worn, not bright arcade fantasy.
- The game can use minimal ornament, but not luxury fantasy filigree everywhere.

Do not contradict:

- Do not make HUD too colorful.
- Do not use broad modern rounded cards.
- Do not cover battlefield with oversized panels.

---

HRA / ADAPTACE

Style:

- Minimalist pixel UI.
- Dark simple panels with pale pixel borders.
- Slight ornament only at outer corners, symmetrical and outward-facing.
- No extra decorative corners inside the panel.
- Square/rectangular pixel logic, not circular medallions.
- No thick big frame around party strip.
- Status/inventory/skills windows can be slightly ornamental but compact.

Skill icons:

- Pixel-art icons, no text letters as buttons.
- No frames around icons unless active/hover state requires it.
- Icons should use style close to compact fantasy pixel icons: readable silhouettes, simple color accents.
- Do not recolor user-supplied icon direction into unrelated palette without reason.
- Tooltips in matching pixel panel style.

Panels:

- Inventory left of character cutout.
- Stats and skills right of character cutout.
- Character cutout/portrait should have transparent background.
- Panels should scale without overlapping text.
- Selected character info must be in-game, not as a separate poster/sidebar.

## Movement, Range And Selection Feedback

KNIHY / KANON

Confidence: `inferred`

Canon-facing basis:

- Tactical readability matters more than decorative flourish.
- Range/vision information is a game translation, but should support stealth, explosives, magic and terrain.

Do not contradict:

- Do not hide important tactical information behind art.
- Do not show wrong range for melee/ranged/special/magic.

---

HRA / ADAPTACE

Feedback rules:

- Hover tile: subtle tile highlight.
- Selected hero: silhouette outline.
- Hover hero/enemy: silhouette outline.
- Move mode: show reachable path and remaining movement.
- Character can keep moving until movement points are gone.
- Melee mode: mark only adjacent/valid melee targets.
- Ranged mode: mark valid range.
- Fiddler throw special: show range, splash, and disabled minimum-radius tiles.
- Plant bomb mode: still show walk range, because escape route matters.
- Magic mode: show spell range/effect without darkening whole grid.
- Enemy cone of sight visible when relevant.

## Animation Rules

KNIHY / KANON

Confidence: `inferred`

Book-facing basis:

- Animation is game-facing, but must preserve grounded physicality.

Do not contradict:

- Do not make soldiers bounce like toys.
- Do not make idle animations slide position.

---

HRA / ADAPTACE

Movement:

- Movement must animate between hexes; no teleport jump for ordinary movement.
- Animation should be brisk, readable and grounded.
- Feet/body should not slide inconsistently.
- Enemies use same movement quality.

Idle:

- Very small breathing/weight shift.
- More visible than imperceptible flicker, but not bouncing.
- Character stays in same position.

Effects:

- Explosions should be readable with blast radius, but not screen-filling.
- Magic should be restrained and warren-specific when possible.
- Smoke should affect line of sight clearly.

## Creature / Enemy Visual Rules

KNIHY / KANON

Confidence: `needs-visual-audit`

Known guardrails:

- K'Chain Che'Malle are not generic bugs or robots; they should read as reptilian/dinosaur-like ancient nonhuman forms when used.
- K'Chain visual use should be era/scenario gated and audited before final depiction.
- Standard early enemies in Darujhistan should be human-scale: street fighters, Guild assassins, Claw-like threats, guards, agents.

Do not contradict:

- Do not put late/scenario creatures into early prototype casually.
- Do not make K'Chain Che'Malle quadruped if the scene requires bipedal forms.
- Do not make them manga monsters.

---

HRA / ADAPTACE

Prototype enemies:

- Use three standard human enemies for early combat tests before returning to major nonhuman threats.
- Standard enemies should also sit on optical center of tiles.
- Health bars over enemies; no permanent name labels.
- Enemy silhouettes must be distinct from heroes.

K'Chain later:

- If used as large test enemy, make it bipedal reptilian/dinosaur-like, occupying multiple connected hexes only when footprint logic exists.
- Do not ship final K'Chain art until book audit is complete.

## Immediate Visual Audit List

## GotM Imperial And Deck Visual Locks: Scene-Audited Batch

KNIHY / KANON

Status: `scene-audited-bounded`, 2026-10-09. These six entries are production-safe only for the cited GotM states. A manifestation is not proof of permanent anatomy.

### Ganoes Paran

- **Direct page anchor:** [GotM p0039](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0039.txt), with state comparisons at the cited ranges below.
- **Recognizable silhouette:** broad-backed young officer in mail/hauberk; rides and investigates under exhaustion. At twelve he must stand on tiptoe at Mock's Hold. [GotM pp3-5, 22-27, 39-42]
- **Face and body:** black hair, smooth-shaven cheeks, visibly young enough to flush when challenged; exact adult height, eyes and stable scars are unknown. [GotM pp23, 26, 39]
- **State-sensitive damage:** blood-covered field officer, pale blanket-wrapped recovery, then shredded chain over newly healed flesh are separate moments, not a permanent costume. [GotM pp22-27, 165-166, 649-651]
- **Witness filter:** Lorn and field-scene narration provide the appearance; neither supplies heraldry or precise measurements.
- **Spoiler gate:** `gotm_prologue` for child; `gotm_pale` for officer; recovery and Chance-linked imagery remain scene-gated.
- **Do not invent:** eye colour, ornate House Paran heraldry, later Deck regalia or a permanent supernatural glow.

### Topper

- **Direct page anchor:** [GotM p0037](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0037.txt).
- **Recognizable silhouette:** tall, long-faced man appearing in his early thirties, light-grey skin, oddly angled dark eyes and white hair. [GotM p37]
- **Material language:** green wool and leather, numerous rings on long fingers; personal elegance must not be promoted into a universal Claw uniform. [GotM pp37-39, 92-93]
- **Movement:** controlled, theatrical handling of food and drink before opening the Imperial Warren; his pace changes when he detects risk. [GotM pp37-41]
- **Witness filter:** Paran observes him while being tested and escorted; Topper's ancestry is self-report.
- **Spoiler gate:** `gotm` after roadside introduction.
- **Do not invent:** standardized Claw insignia, full weapon rack, beard, scars or an all-Tiste costume.

### Laseen

- **Direct page anchor:** [GotM p0007](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0007.txt), compared with the later throne presentation at p42.
- **Recognizable silhouette:** deliberately plain, thin, unadorned and physically economical rather than crowned spectacle. [GotM pp7-8, 42]
- **Face and body:** dusky blue/Napan complexion, brown eyes; short mousy hair in the prologue and short fair hair in the later throne scene. Preserve the two observations rather than forcing a new colour theory. [GotM pp7, 42]
- **Clothing:** salt-stained grey robe in the prologue; later presentation stays plain. [GotM pp7-8, 42]
- **Witness filter:** young Paran and later adult Paran see different years and political contexts.
- **Spoiler gate:** Surly state is `gotm_prologue`; Empress state is premise-safe after the time jump.
- **Do not invent:** crown, glamorous court dress, ornamental armour, conspicuous throne-room magic or scars.

### Oponn

- **Direct page anchor:** [GotM p0134](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0134.txt), with the manifestation continuing through p137.
- **Recognizable manifestations:** young twin figures at Hood's Gate—the brother pale and thin-faced in loose white-and-gold silk, the sister blonde under a shimmering purple cape with red glints. [GotM pp134-137]
- **Interface separation:** two-faced card, coin, sensed spinning/pressure and humanoid twins are different manifestations. None proves a fixed everyday body. [GotM pp89-91, 106-110, 247-250]
- **Movement and expression:** the brother evades and mocks; the sister presses the bargain. Their difference should survive silhouette and pose without converting them into moral good/evil twins.
- **Witness filter:** Paran experiences a death-threshold encounter; Tattersail and Crokus encounter Deck/coin effects.
- **Spoiler gate:** reveal each interface only with its GotM scene.
- **Do not invent:** stable eye colour, armour, scars, permanent halos or a single merged jester body.

### Shadowthrone / Ammanas

- **Direct page anchor:** [GotM p0015](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0015.txt), with Shadowkeep comparison at pp389-392.
- **Recognizable silhouette:** short black-clad hooded figure; face occupied by moving or impenetrable shadow. In Shadowkeep he is nearly translucent shadow in vaguely human form without visible eyes. [GotM pp15-18, 389-392]
- **Motion and voice relation:** minimal gesture, gathering/parting shadow, reed-thin voice and sudden changes from giggling play to threat. [GotM pp15-18, 137-138, 466-468]
- **Witness filter:** fishergirl roadside scene, Paran death threshold, Shadowkeep visitors and Darujhistan confrontation show different conditions.
- **Spoiler gate:** `gotm` scene progression; historical mortal identity is not a neutral portrait label at this gate.
- **Do not invent:** visible fixed face, eye colour, royal crown, skeletal anatomy or Hounds as decorative pets.

### Cotillion / the Rope

- **Direct page anchor:** [GotM p0015](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0015.txt), with separate late manifestation at pp649-650.
- **Recognizable silhouette:** taller of the two roadside figures, black-swaddled and hooded, with long-fingered hands and effortless strength; a later separate manifestation supplies dark eyes but not a complete face. [GotM pp15-18, 649-650]
- **Host separation:** the fishergirl/Sorry body is the possessed host and must never be used as Cotillion's default anatomy. Skilled movement expressed through the host does not transfer her appearance to him. [GotM p366, p457, pp649-650]
- **Witness filter:** roadside narration, possessed speech and Paran's final encounter disclose different layers.
- **Spoiler gate:** possession, extraction and later separate appearance are individually scene-gated within `gotm`.
- **Do not invent:** literal rope weapon solely from the title, permanent host features, visible hair, beard or scars.

---

HRA / ADAPTACE

For these entries, asset metadata must include `sceneState`, `observer`, `bookVisualBasis`, `unknownTraits`, `spoilerGate` and `adaptationAdditions`. A later portrait may add readability choices—palette grouping, tactical silhouette or animation exaggeration—but those additions remain labelled design decisions.

### Visual sufficiency boundary

Closed: production-safe GotM visual briefs for Paran, Topper, Laseen, Oponn, Shadowthrone and Cotillion, including state separation and forbidden inventions.

Open: later-book contradiction/state passes for those six; full audited briefs for the other 115 roster entries; culture-level garment and armour sheets; named creature anatomy beyond existing ecology records; K'Chain forms; Elder/Ascendant manifestation variants; and final colour keys. The compact core-character table above is an index, not evidence that every portrait is ready.

### Legacy queue retained for traceability

KNIHY / KANON

Confidence: `needs-visual-audit`

Audit these before final character art:

- Whiskeyjack: exact hair, beard, age, armor/clothing cues, leg state by era.
- Kalam: hair length, facial hair, clothing, long-knives, otataral long-knife era.
- Quick Ben: bald/head/hair, beard status, clothing, hidden mage cues.
- Fiddler: early `gotm` vs later `bh` age, beard/hair, sapper kit, crossbow/munitions.
- Mallet: body/face, healer/soldier gear.
- Trotts: charms/trophies, tattoos, teeth, Barghast gear.
- Kruppe: body, clothing, face, props.
- Rallick: clothing, assassin gear, urban silhouette.
- Tattersail: body/age, soldier-mage gear.
- Lorn: Adjunct gear, otataral sword.
- Tool: T'lan Imass form, weapons, bone/leather/dust.
- Anomander Rake: explicit Andii look, Dragnipur, armor/clothing.
- Raest: Jaghut/Tyrant visual state by scene.

---

HRA / ADAPTACE

Next production tasks:

- Create character visual audit docs before final sprites.
- Create transparent bust extraction rules.
- Create UI icon sheet rules.
- Create object atlas rules for level editor.
- Create terrain/elevation render test checklist.

## Major Character Visual Profiles: Fourth Closed Batch

KNIHY / KANON

Status: `scene-audited-bounded`, 2026-10-09. These eight briefs condense already-audited character scenes into production-safe visual states. A later state never overwrites an earlier portrait.

### Anomander Rake

- **Observed form:** conspicuously tall Tiste Andii with black skin, white hair, thin lips and grey eyes; Dragnipur is a massive two-handed sword carried across his back. At the fete he adds a silver-traced black-dragon mask, which is event clothing rather than anatomy. [GotM pp0436, 0464](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0464.txt), [pp0509, 0596](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0509.txt)
- **Movement / witness:** Paran, Baruk and fete observers see controlled stillness and economical gesture; the approximate seven-foot scale is an observer estimate, not a measurement.
- **Confidence / gate:** `scene-audited`; `gotm` by scene, with Dragnipur knowledge separately gated.
- **Unknowns:** ordinary armour, exact hairstyle, beard/scars and later TtH visual states.

---

HRA / ADAPTACE

Read him through height, white-on-black head contrast and back-carried sword. Never use pale skin, permanent dragon-mask anatomy, ornamental elf armour or normal recruit scale.

### Icarium

- **Observed form:** roughly seven feet by Mappo's comparison, grey skin that can read olive under sun/disguise, long braided black hair and a lined, weather-worn face. A faded orange Spiritwalker robe, wrapped hornwood bow, bronze-banded scabbard and ancient notched single-edged sword create the traveller silhouette. [DHG pp0020-0022](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0020.txt), [p0083](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0083.txt)
- **Era/action state:** patient tool-maintenance and soft movement contrast with the crouched, blood-browed, keening combat state. [DHG pp0081-0082](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0081.txt)
- **Confidence / gate:** `scene-audited`, primarily Mappo-filtered; ordinary traveller `dhg_ch1`, destructive state later in `dhg`.
- **Unknowns:** eye colour, beard, exact proportions and later bound-body design.

---

HRA / ADAPTACE

Animate the transition from careful traveller to frightening directness; do not default to a roaring berserker or invent generic Jaghut tusks from absence of evidence.

### Karsa Orlong

- **Observed form:** giant, thick-limbed and heavily muscled by lowlander perception. Early Uryd identity includes moccasins, first-year ritual scarring, bloodwood blade and multiple training weapons; later silhouettes add the back-carried stone sword, Havok and, in one city-entry state, furs and trailing heads. [HoC pp0010-0013](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0010.txt), [p0985](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0985.txt), [BH p0060](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0060.txt)
- **Witness / state:** ritual scarring is cultural evidence, while later wounds and trophies are scene-local. Direct physical confidence persists as his motives change.
- **Confidence / gate:** `scene-audited`; early Uryd `hoc_opening`, stone sword/Havok and later city state by scene.
- **Unknowns:** full scar map, hair, beard, eyes and exact height.

---

HRA / ADAPTACE

Version the early bloodwood and later stone-sword silhouettes. Never turn temporary heads/furs into permanent barbarian decoration or invent a generic scar across the face.

### Beak

- **Observed form:** no safe stable face, hair, skin tone, height or build is supplied by the audited pages. His readable states are behavioural: nervous young squad mage, mounted on Lily, reeling under perception, hiding close behind Faradan and walking beside her when belonging matters. [RG p0748](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0748.txt), [p1319](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1319.txt), [p1403](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1403.txt)
- **Late state:** silver-fire protection alters the surviving force; Beak's own remains are a compact ash-and-bone state. The survivors' white hair and renewed kit are not his default traits. [RG pp1436-1440](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1436.txt)
- **Confidence / gate:** posture/state `scene-audited`; face sheet `unknown`; final state `rg_late`.
- **Unknowns:** virtually all ordinary facial anatomy and unique everyday kit.

---

HRA / ADAPTACE

Use pose, proximity, horse and restrained candle/silver-fire language. Do not fabricate a definitive face or give living Beak the survivors' white hair.

### Tavore Paran

- **Observed form:** in GotM she is nearly Ganoes's height, plain and narrow-featured, with bloodless sharp lines, pale eyes and reddish hair cut shorter than fashion; her back is rigid and her expression guarded. [GotM pp0048-0049](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0048.txt)
- **Late command state:** field dress, riding context, leather gloves and the Otataral sword accompany a body kept upright through exhaustion, shock and sleepless marching. [DoD p1519](../source_cache/malazan_text_pages/malazan_9_dust_of_dreams/p1519.txt), [TCG pp0707, 1125](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0707.txt)
- **Confidence / gate:** `scene-audited`; family state `gotm`, Adjunct/campaign states locked to their books.
- **Unknowns:** exact height, formal Adjunct uniform, armour details and stable scars.

---

HRA / ADAPTACE

Authority reads through posture, endurance and the sword, not ornate rank spectacle. Never back-project late campaign damage into the GotM family portrait.

### Tehol Beddict

- **Observed form:** early MT staging is radically non-martial: reclining on a roof bed under a threadbare sheet, bare toes, stool, tarnished plate and dried figs. Hair, beard, build and exact eye colour remain unstated. [MT pp0085-0088](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0085.txt)
- **Era state:** a weak eye is explicit near the MT ending; in RG observers register striking eyes and a bright smile, while the new emperor still slumps on the throne and uses comic posture against ceremony. [MT p1272](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1272.txt), [RG pp1695, 1722-1724](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1695.txt)
- **Confidence / gate:** `scene-audited`, observer-filtered; rooftop `mt_early`, injury `mt_late`, throne `rg_endgame`.
- **Unknowns:** full face/hair sheet, stable costume and whether the eye condition changes.

---

HRA / ADAPTACE

Preserve the anti-elite silhouette across accession; throne and court apparatus must not become proof of ornate personal dress or martial competence.

### Quick Ben / Ben Adaephon Delat

- **Observed form:** tall, dark-skinned Bridgeburner mage. The reviewed pages do not confirm baldness, beard, eye colour, scars or a ceremonial staff. Ordinary field gear is safer than a wizard robe. [GotM p0055](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0055.txt)
- **Era/action state:** he can sit cross-legged and clasp his hands in ritual preparation; much later he mounts a horse formed from darkness and rides into a maelstrom. That manifestation is not permanent equipment. [GotM p0379](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0379.txt), [TCG p0101](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0101.txt)
- **Confidence / gate:** body and pose `scene-audited`; hair/face `unknown`; High Mage and darkness-horse states later-book locked.
- **Unknowns:** complete head/face sheet, exact build, default weapon and everyday late uniform.

---

HRA / ADAPTACE

Make intelligence visible through attention and controlled preparation rather than glowing wizard costume. A bald default remains forbidden until directly sourced.

### Fiddler / Strings

- **Observed form:** early identity is a dust- and sweat-smeared sapper working close to rubble and explosives; exact early face and armour remain incomplete. [GotM pp0057, 0359](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0359.txt)
- **Late state:** a worn, compact mounted veteran and commander; later checked material supports russet beard greying with age and pale blue eyes. At the final camp he unwraps and plays the fiddle, which is a scene-specific memorial prop rather than permanent combat loadout. [TCG pp1125, 1288](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p1125.txt)
- **Confidence / gate:** role/pose `scene-audited`; later beard/eye lock `supported-by-checked-character-material`; `gotm` sapper versus `tcg` captain/memorial.
- **Unknowns:** exact height/build, early face, intermediate Strings changes and precise munition loadout by mission.

---

HRA / ADAPTACE

Use separate early sapper and late veteran sheets. Do not make him youthful and clean in later books, and do not let the fiddle replace practical field equipment outside its scene.

### Fourth-batch visual boundary

Closed: scene-bounded production briefs for Rake, Icarium, Karsa, Beak, Tavore, Tehol, Quick Ben and Fiddler, including era state, observer, confidence, gate and unknown traits.

Open: later Rake state, bound Icarium, complete Karsa/Beak/Quick face sheets, intermediate Tavore/Fiddler routes, full costume turnarounds, colour keys and the remaining roster.

## Major Character Visual Profiles: Fifth Closed Batch

KNIHY / KANON

Status: `scene-audited-bounded`, 2026-10-09. These eight entries preserve ordinary, wounded, divine or post-death states as separate assets.

### Bugg / Mael

- **Observed form:** Bugg usually appears as an old, lined-faced man with thinning hair, doing household labour or knitting coarse wool on a low stool. Flat eyes and still expression mark displeasure; exact height, build, eye colour, beard and scars remain unknown. [MT pp0084, 0299](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0084.txt), [p0697](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p0697.txt)
- **Released-power state:** grief changes movement from patient domestic economy to staggering, roaring forward pressure that destroys Edur. This is an exceptional rupture, not permanent ocean aura or divine anatomy. [MT p1207](../source_cache/malazan_text_pages/malazan_5_midnight_tides/p1207.txt)
- **Witness / confidence / gate:** Tehol-household and battle observers; `scene-audited`; Bugg early `mt`, Mael identity and healing late `mt`.
- **Unknowns:** any separate divine body, fixed regalia, weapon and later court costume.

---

HRA / ADAPTACE

The primary silhouette is mundane servant/workman. No trident, crown, blue skin or permanent wave halo; released power is a gated environmental state.

### Traveller / Dassem Ultor

- **Observed form:** a solitary, travel-worn swordsman crossing a black-glass wasteland on foot, carrying a bear hide and surviving dehydration. The audited TtH pages do not lock height, build, skin, hair, beard, eyes or scars. [TtH pp0280-0281](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0280.txt)
- **Movement and climax state:** economical tracking becomes a crowd-parting march; the duel is nearly too fast to see and silent, followed by staggering, dragging the water-etched sword and folding against a wall. [TtH pp0576, 1341](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p0576.txt), [pp1389-1391](../source_cache/malazan_text_pages/malazan_08_toll_the_hounds/p1389.txt)
- **Witness / confidence / gate:** Samar and crowd observers; `scene-audited`; Traveller/Dassem equivalence, Vengeance and duel individually `tth`-gated.
- **Unknowns:** complete face sheet, First Sword-era uniform and Dessembrae manifestation.

---

HRA / ADAPTACE

Read him through walking endurance, restraint and sword carriage, not imperial regalia. The dual name and climax damage cannot leak into an early Traveller asset.

### Mappo Runt

- **Observed form:** massive even for a Trell, with broad black-maned shoulders, long sinewy arms, black body hair, bristled hands, large canines, pallid heavy-boned face and deep-set sand-coloured eyes. [DHG pp0019-0021](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0019.txt)
- **Material and motion:** tattered dirt-crusted clothes, enormous pack, hide tent, leather bag, bedding and cooking gear; he crouches and uses great strength without flourish. [DHG pp0021-0022](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0021.txt)
- **Witness / confidence / gate:** Icarium/Mappo travel scenes; `scene-audited`; companionship early `dhg`, hidden guardian purpose later.
- **Unknowns:** beard, stable scars, full personal weapon set and later search-state costume.

---

HRA / ADAPTACE

Silhouette combines mass with a traveller's domestic load. Do not reduce Trell identity to a pack-carrying stat or make vigilance a permanent rage pose.

### Trull Sengar

- **Observed form:** Tiste Edur warrior whose HoC introduction is defined by being shorn and isolated. A spear is the stable martial silhouette; temporary cussers and a stone knife belong to one crossing scene. [HoC p0004](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0004.txt), [p0534](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0534.txt)
- **Era separation:** HoC exile is later than the MT family state; shorning cannot be back-projected into ordinary Sengar-household portraits, and his late RG outcome cannot colour either earlier sheet.
- **Witness / confidence / gate:** Onrack/exile scenes; `scene-audited-bounded`; `hoc_exile`, `mt_prior_life` and `rg_late` are distinct gates.
- **Unknowns:** ordinary hair, beard, eyes, scars, height/build and complete Edur clothing.

---

HRA / ADAPTACE

Produce at least `mt_family_warrior` and `hoc_shorn_exile` states. Do not substitute noble regalia for the missing clothing evidence or make cussers permanent kit.

### Kallor

- **Observed form:** in the late Saranas scene he is a terrible grey man in chain and a grey cloak, aged without frailty; a grin and still gaze can break an armed opponent's courage. [TCG pp0616-0617](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0616.txt)
- **Scene prop:** a concealed rag doll is carried for the confession/delivery scene. It is not a universal weapon, trophy or comic accessory.
- **Witness / confidence / gate:** hostile court observers and Kallor's own confession; form `scene-audited`, historical meaning `speaker-attributed`; `tcg` for Saranas.
- **Unknowns:** hair, beard, eyes, scars, exact size and MoI campaign armour/weapons.

---

HRA / ADAPTACE

The late asset uses grey age, chain and controlled menace. It must not become the default for every campaign era or flatten him into spiked evil-king armour.

### Whiskeyjack

- **Observed form:** bearded veteran with slate/flat grey eyes; command wear is expressed through narrowed attention, a drawn face and quiet economy rather than oversized heroic posture. [GotM pp0083, 0537-0538](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0537.txt), [MoI p0074](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0074.txt)
- **Injury state:** during the Sinital estate chaos he is struck and pinned against a toppled pillar, Fiddler extracts him and the leg remains damaged after Mallet's partial healing. [GotM pp0638-0639](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0638.txt), [p0676](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0676.txt)
- **Era consequence:** MoI explicitly shows the leg healed badly and later affecting stance/movement; this is a persistent state, not a generic old-man limp or Mallet's negligence. [MoI p0074](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0074.txt)
- **Witness / confidence / gate:** squad/Tattersail/Paran; `scene-audited`; injury begins `gotm_estate`, MoI consequence later.
- **Unknowns:** exact hair colour/style, armour sheet, scar map and later non-normal states.

---

HRA / ADAPTACE

Separate `pre_estate`, `partially_healed_leg` and `moi_persistent_leg` locomotion. Never clear the leg with routine healing or reveal late death/ghost context in early art.

### Hedge

- **Living form:** weathered face close in colour to a battered/scorched leather cap; practical sapper posture and munition handling identify him more reliably than unestablished hair, eyes or scars. [GotM p0120](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0120.txt), [p0254](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0254.txt)
- **Death transition:** at Coral he is alive holding back a cusser, then uses it at extreme close range; later scenes confirm remains and burial. This is a unique sacrificial scene, not a normal explosion animation. [MoI p1059](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1059.txt), [pp1128, 1143](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1128.txt)
- **Ghost/dead state:** later appearances retain recognizable bowlegged movement and sapper identity rather than becoming a translucent generic skeleton. [BH pp0713-0725](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0713.txt)
- **Witness / confidence / gate:** squad, Quick Ben/Paran and later dead-Bridgeburner scenes; `scene-audited`; living `gotm-moi`, death `moi_coral`, spectral/dead context `hoc-bh`.
- **Unknowns:** complete living face/hair, exact ghost materiality by scene and final late route.

---

HRA / ADAPTACE

Maintain living sapper, Coral death and later ghost/dead assets separately. The cap and bowlegged gait may carry recognition; no repeatable self-detonation or ordinary summon loop.

### Mallet

- **Observed form:** heavy brows in GotM; by MoI he is round-faced with small, assessing eyes. He remains a soldier-healer rather than a robed priest. [GotM p0120](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0120.txt), [MoI pp0074, 0168](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0074.txt)
- **Working posture:** crouches over contaminated wounds with a spoon-shaped blade and hands, makes room around the patient and closes his eyes to work; field examination and Denul use share the same practical body language. [GotM p0538](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0538.txt)
- **Strain state:** sunburned and blanket-wrapped he still hobbles to examine Hedge; in the poisoned Denul crisis he kneels at Trotts's throat, sweats and risks bodily/spiritual dissolution. [MoI pp0429, 0455-0456](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0429.txt)
- **Witness / confidence / gate:** squad and patient scenes; `scene-audited`; GotM field-healer and MoI poisoned-warren strain separately gated.
- **Unknowns:** height/build beyond `heavy`, hair, beard, eyes' colour, armour specifics and later full visual progression.

---

HRA / ADAPTACE

Give him compact practical healer tools and visible strain, never clerical robes, holy halo or missing limbs. Healing animation must preserve contact, risk and post-working fatigue.

### Fifth-batch visual boundary

Closed: Bugg/Mael, Traveller/Dassem, Mappo, Trull, Kallor, Whiskeyjack, Hedge and Mallet for the cited era states.

Open: complete face/hair sheets for Traveller, Trull, Kallor and Hedge; Mael's separate divine form if any; later Mappo state; Kallor's MoI campaign kit; Whiskeyjack's full armour and later metaphysics; Mallet's later progression; full turnarounds and palette locks for all eight.

## Major Character Visual Profiles: Sixth Closed Batch

KNIHY / KANON

Status: `scene-audited-bounded`, 2026-10-09. These ten profiles are era assets, not timeless model sheets; observer language remains identified where appearance is a judgement rather than a measurement.

### Kalam Mekhar

- **Observed form:** Fiddler reads a dark, bearish face, dark eyes and a brace of blued knives; Whiskeyjack's Raraku memory adds a broad, midnight face, wide shoulders and dusty, stained telaba. [DHG p0072](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0072.txt), [MoI p0333](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0333.txt)
- **Era state:** bristly jaw is explicit in GotM and stubble remains visible in TCG. This supports continuity, not an unchanging costume. [GotM p0629](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0629.txt), [TCG p0944](../source_cache/malazan_text_pages/malazan_10_the_crippled_god/p0944.txt)
- **Witness / confidence / gate:** Fiddler, Whiskeyjack and close narration; `scene-audited`; early Bridgeburner state `dhg-moi`, late survival `tcg`.
- **Unknowns:** hair, exact height, stable scars, complete armour and when each knife—including the otataral weapon—is carried.

---

HRA / ADAPTACE

Build recognition from width, dark face, economical stance and two long-knives. Do not invent dreadlocks, permanent hooded-black dress or make the telaba universal.

### Dujek Onearm

- **Observed form:** an older, one-armed commander whom Lorn sees as worn and weary; Whiskeyjack privately calls him `dog-face ugly`, a subjective judgement rather than facial anatomy. [GotM p0068](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0068.txt), [p0281](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0281.txt), [MoI p0106](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0106.txt)
- **Era state:** after Coral he is bent, appears to have aged another decade and the hand of his lone arm trembles. This acute grief/exhaustion state does not overwrite earlier portraits. [MoI p1149](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1149.txt)
- **Witness / confidence / gate:** Lorn, Whiskeyjack and Bridgeburner observers; `scene-audited`; commander `gotm-moi`, Coral aftermath `moi_late`.
- **Unknowns:** which arm is absent in the reviewed scenes, stump/prosthesis treatment, hair, eyes, scars, uniform and armour.

---

HRA / ADAPTACE

Authority comes from worn economy and an asymmetric silhouette, not medals or a heroic prosthesis. Keep the late tremor/bent posture gated.

### Coltaine

- **Observed form:** Duiker first identifies a tall, fierce-looking Wickan with fetishes in long braids and one long-knife; the same scene demonstrates abrupt command control over riders and horses. [DHG p0030](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0030.txt)
- **Campaign state:** sleepy/slitted eyes are an early council impression; later his face is gaunt and lined with exhaustion. A black-feathered round shield, lance and short silver chain belong to a specific late field scene. [DHG p0056](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0056.txt), [p0628](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0628.txt), [p0750](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0750.txt)
- **Witness / confidence / gate:** principally Duiker; `scene-audited`; Hissar `dhg_early`, exhausted field state `dhg_late`.
- **Unknowns:** skin and eye colour, beard, exact face, fetish inventory, armour and whether the shield is routine issue.

---

HRA / ADAPTACE

Version Hissar command and late Chain exhaustion separately. Do not literalize crow imagery as wings or permanent anatomy.

### Duiker

- **Observed form:** a dark-skinned Dal Honese man who passes locally in a Dosin Pali merchant's telaba sea-cloak; beneath it his Imperial historian's diadem is pinned to a tunic. [DHG pp0044, 0048](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0044.txt), [p0048](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0048.txt)
- **Campaign/end state:** near Aren his face has barely healed split lips and chin before rings lacerate one cheek and leave blood streaming down it. [DHG p0835](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0835.txt)
- **Witness / confidence / gate:** close narration and hostile captors; `scene-audited`; disguise `dhg_hissar`, wounded prisoner `dhg_aren`.
- **Unknowns:** hair, beard, eyes, age, build, normal armour/weapons and the durability of facial scars after later events.

---

HRA / ADAPTACE

Use merchant-disguise, mounted campaign and Aren-prisoner sheets. The diadem is a credential, not a crown; later wounds cannot appear in Hissar.

### Apsalar / Sorry

- **Observed form:** brown eyes are directly visible after the possession crisis; early pages establish youth and stress pallor but not a stable hair, build or costume sheet. [GotM p0547](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0547.txt), [DHG p0034](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0034.txt)
- **BH assassin state:** a long thin telab wraps around her head until only the eyes remain; she carries paired knives, leather gloves and iron-ridged moccasins, then performs the Shadow Dance as a black-clad figure almost lost in shadow. [BH pp0074, 0149](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0074.txt), [p0933](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0933.txt)
- **Witness / confidence / gate:** Crokus/Fiddler and close narration; `scene-audited`; Sorry, post-possession Apsalar and BH operative are separate gates.
- **Unknowns:** hair, height, build, scars, ordinary Quon Tali clothing and which learned movements persist independently of Cotillion.

---

HRA / ADAPTACE

Never turn the telab or shadow saturation into permanent costume/anatomy. Keep host, recovered self and later operative visually separate.

### Crokus Younghand / Cutter

- **Observed form:** a young Daru rooftop thief with long hair; the text calls it long brown hair in GotM and long black hair in DHG, a source variance to preserve rather than silently normalize. [GotM p0213](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0213.txt), [DHG p0038](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0038.txt)
- **Equipment/state:** GotM movement is soft-footed burglary with bag and dagger; in Seven Cities he has purchased a short sword but must rummage in a pack for it, showing acquisition rather than trained default carriage. [GotM p0414](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0414.txt), [DHG p0269](../source_cache/malazan_text_pages/malazan_2_deadhouse_gates/p0269.txt)
- **Witness / confidence / gate:** close narration; `scene-audited-with-text-variance`; Crokus `gotm`, traveller `dhg`, Cutter identity/later damage separately gated.
- **Unknowns:** hair-colour resolution, eyes, skin, build, face, default later weapons and timing of costume changes.

---

HRA / ADAPTACE

Preserve a light rooftop-thief silhouette before Cutter. Choose production hair colour only as an explicit edition/scene art decision, never settled canon.

### Onrack the Broken

- **T'lan state:** desiccated face, gold-streaked hair strands, creaking bones, hide-wrapped feet, leather harness and rotted enkar'al skin on massive shoulders; his stable weapon here is a two-handed curved obsidian sword. [HoC p0299](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0299.txt), [p0303](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0303.txt), [p0310](../source_cache/malazan_text_pages/malazan_4_house_of_chains/p0310.txt)
- **Restored-life state:** in RG his face is robust and prognathous, with amber skin and calm dark eyes. Yellow ochre mixed with spit and grease is sung over and applied to face, neck and arms; later rawhide straps secure a travelling bundle. [RG pp0646, 0777](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p0646.txt), [p1720](../source_cache/malazan_text_pages/malazan_7_reaper_s_gale/p1720.txt)
- **Witness / confidence / gate:** Trull/Quick Ben and close narration; `scene-audited`; undead `hoc`, restored body/family `rg`.
- **Unknowns:** living hair arrangement, beard, height, paint pattern, clothing and whether the old sword remains his normal living loadout.

---

HRA / ADAPTACE

Require separate undead and restored sheets. Paint is prepared cultural action, not a generic tattoo; rotted enkar'al hide is not living-state clothing.

### Onos T'oolan / Tool

- **T'lan state:** an audibly bone-creaking figure in rotted furs with hide-wrapped feet and a flint sword, capable of stillness and dust-form travel. [GotM pp0441, 0448](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0441.txt), [MoI p0166](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0166.txt), [p0284](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0284.txt)
- **Damage state:** Seguleh blades splinter bone and divide withered skin and muscle into a new wound-map; later he retrieves a notched sword after defeat. [MoI pp0483, 1087](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0483.txt), [p1087](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1087.txt)
- **Witness / confidence / gate:** Lorn, Toc/Baaljagg and Kilava; `scene-audited`; GotM/MoI undead states only. Mortal warleader and returned-dead states are not visually closed here.
- **Unknowns:** skull/face specifics, harness, sword dimensions, mortal hair/skin/clothing and later-body transitions.

---

HRA / ADAPTACE

Damage accumulates on the undead asset. Do not use a generic clean skeleton, metal sword or back-project the mortal warleader into GotM.

### Tayschrenn

- **Observed form:** a smooth-faced man whose controlled expression can show sweat; later text adds thin, almost hairless brows and dark-grey eyes. [GotM p0069](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0069.txt), [BH p0136](../source_cache/malazan_text_pages/malazan_6_the_bonehunters/p0136.txt), [MoI p1039](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1039.txt)
- **Coral state:** as Artanthos, a touch of chaos splits the flesh of his face and leaves visible pain. The disguise identity and injury are scene-gated. [MoI pp1039, 1068](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p1039.txt)
- **Witness / confidence / gate:** Tattersail, Quick Ben/Dujek and Korlat; `scene-audited`; High Mage `gotm-bh`, Artanthos/injury `moi_late`.
- **Unknowns:** scalp hair, skin, height/build, robes/armour, scars after healing and later nonhuman states.

---

HRA / ADAPTACE

Use facial restraint and sparse brows, not extravagant archmage regalia. Artanthos and chaos-wounded variants require independent locks.

### Caladan Brood

- **Observed form:** huge hands can immobilize Kallor; his face is broad and elsewhere wide/flat, and his voice rumbles. Epic claims that his hands crushed anvils remain poetry, not measurement. [MoI pp0102, 0216](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0102.txt), [p0715](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0715.txt)
- **Hammer state:** he unlimbers and carries Burn's hammer; one angry strike opens a deep fissure whose effects reveal poisoned land below. This is exceptional force, not proof every swing is world-breaking. [MoI p0577](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0577.txt), [pp0827-0828](../source_cache/malazan_text_pages/malazan_3_memories_of_ice/p0827.txt)
- **Witness / confidence / gate:** Mhybe, Whiskeyjack, Korlat and Rake; body `scene-audited`, consequence `scene-audited-with-cosmological-interpretation`; `moi`.
- **Unknowns:** height, skin, hair, beard, eyes, scars, clothing/armour, hammer dimensions and limits of his Tennes/Burn relation.

---

HRA / ADAPTACE

Brood reads as physically massive and restrained, with the hammer as consequential prop. Do not invent horns, barbarian furs, ethnicity or routine seismic attacks.

### Sixth-batch visual boundary

Closed: bounded era briefs for Kalam, Dujek, Coltaine, Duiker, Apsalar, Crokus, Onrack, Tool, Tayschrenn and Caladan Brood, with witness, confidence, gate, unknowns and separate adaptation.

Open: complete turnarounds for all ten; Crokus's hair-colour variance; Tool's mortal/later returned states; Apsalar's ordinary appearance; and intermediate routes not directly anchored above.
