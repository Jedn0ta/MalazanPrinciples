# Item Visual Bible

Production-side visual guide for the item registry in `item_registry_seed.json`.

Authoritative canon separation now lives in:

- `item_canon_bible.md`

Use this file only after checking `item_canon_bible.md`. This file may contain game-facing visual proposals. It is not allowed to override the canon section in the canon bible.

This document is deliberately practical: every item gets enough visual direction for concept art, pixel icons, battlefield props, inventory slots and tooltips.

## Visual Confidence

- `source-explicit`: the books give direct visual details for this object or object family.
- `source-supported`: the books give enough nearby material, context or use to guide the look.
- `inferred`: the look is inferred from culture, role, material and scene logic; needs later source audit.

## Global Style Rules

- Use grounded materials first: clay, bone, antler, leather, iron, bronze, dark wood, wax, cloth, stone.
- Avoid glowing UI fantasy unless the item is actively magical in the scene.
- Small invested objects should look ordinary until selected, used or inspected.
- Divine/Ascendant objects should be visually simple but impossible: blackness, wrong shadow, unnatural stillness, chain motifs, reflection failure.
- Malazan soldier items should look battered, practical and field-repaired.
- Letherii elite objects should look formal, polished and socially coded.
- Tiste objects should look ancient, restrained and severe, not ornate high fantasy.
- Teblor objects should look oversized, raw, heavy and ritual-practical.
- Imass ritual objects should look dry, old, bone/stone/antler-based and culturally specific.

## Registry Visuals

### deck_of_dragons - Deck of Dragons

Visual confidence: `source-supported`

Book-facing visual:

- A physical deck of illustrated reading cards.
- Should feel like a portable divination tool, not a wizard spellbook.
- Cards can be worn, handled, shuffled, laid in patterns.

Game visual:

- Small stack of rectangular cards wrapped in dark cloth or leather.
- Icons show one or two cards fanned open with stark symbolic silhouettes.
- Palette: bone parchment, charcoal ink, muted red/black/gold accents.

Avoid:

- modern playing-card suits
- glowing tarot cliche
- too much ornate filigree

### tiles_of_the_holds_cedance - Tiles of the Holds / Cedance

Visual confidence: `source-explicit`

Book-facing visual:

- Large stone tiles/flagstones tied to Holds and older structures.
- The Cedance is architectural and ritual, closer to a chamber/floor/pattern than a hand deck.

Game visual:

- Heavy squared or near-square stone slabs with carved symbols.
- For battlefield/editor: ritual floor object, engraved and slightly raised.
- For UI: three stone tiles seen from isometric angle.

Palette:

- pale stone, old grey, sandy beige, dim blue-white ritual light only when active.

Avoid:

- thin paper cards
- clean neon magic board

### tile_casting_set - Tile Casting Set

Visual confidence: `source-supported`

Book-facing visual:

- Portable smaller version of tile/Hold divination.
- Should be chunkier than cards.

Game visual:

- Small chipped wooden/stone tiles in a cloth pouch.
- Each tile has a crude carved glyph, not polished runes.

Avoid:

- matching modern mahjong tiles
- glossy gem-like tiles

### troughs_board - Troughs Board

Visual confidence: `source-explicit`

Book-facing visual:

- Soldier board game; elongated board with mixed pieces.
- It belongs in camp, shipboard downtime, or exhausted marine scenes.

Game visual:

- Long battered plank with shallow grooves/cups.
- Scratches, burn marks, knife cuts, dark handling stains.
- Pixel icon: long horizontal board with a few tiny counters.

Avoid:

- noble chessboard
- clean tavern board-game toy

### troughs_piece_set - Troughs Pieces

Visual confidence: `source-explicit`

Book-facing visual:

- Pebbles, stone discs, clay buttons, straws/pieces.
- Uneven, mismatched and practical.

Game visual:

- Tiny mixed pile: tan clay button, black pebble, flat grey disc, pale straw.
- In UI, use a scattered cluster rather than a neat stack.

Avoid:

- identical tokens
- colorful board-game pieces

### quick_ben_tracker_pebble - Quick Ben's Tracker Pebble

Visual confidence: `source-supported`

Book-facing visual:

- A pebble used as a tracker by Quick Ben; ordinary enough to pass through hands as a trinket.

Game visual:

- Small dark river pebble with one almost invisible scratch or pinhole rune.
- When selected by a mage, a faint green-grey pulse can appear.
- In normal inventory, it should look disappointingly mundane.

Avoid:

- obvious glowing magic stone
- large gem/crystal

### holed_pebble - Holed Pebble

Visual confidence: `source-explicit`

Book-facing visual:

- A small holed stone carried among ritual objects.
- Dry, old, handmade/culturally gathered.

Game visual:

- Flat pale or grey pebble with natural hole, threaded on sinew or cord.
- Pixel icon can be a donut-like pebble but irregular, not symmetrical.

Avoid:

- polished amulet
- bright jewel pendant

### bone_tube_whistle - Bone Tube / Bone Whistle

Visual confidence: `source-explicit`

Book-facing visual:

- Bone tube/whistle used in several grim contexts: ritual, body, signal, summoning or survival.

Game visual:

- Short yellowed bone cylinder with dark hollow ends.
- Scratches, thong cord, slight blood/dirt staining depending variant.
- Battlefield prop variant can hang from a leather thong.

Avoid:

- shiny flute
- decorative panpipe

### soul_catcher_antler - Soul-Catcher of Hollowed Antler

Visual confidence: `source-explicit`

Book-facing visual:

- Hollowed antler object among T'lan Imass ritual items.

Game visual:

- Curved antler segment, hollow at one end, tied with dry cord.
- Add tiny notches rather than bright runes.
- Tooltip/icon can show a dark hollow mouth to imply containment.

Avoid:

- glass bottle soul jar
- ornate necromancer reliquary

### curse_trap_whistle - Curse-Trap Whistle

Visual confidence: `source-supported`

Book-facing visual:

- Bone tube possibly read as whistle or curse-trap.

Game visual:

- Similar silhouette to bone whistle, but bound with black thread and small knots.
- One end capped or plugged with dark wax.

Avoid:

- skull ornament
- obvious cartoon trap

### uncut_gem_nugget - Uncut Gem Nugget

Visual confidence: `source-explicit`

Book-facing visual:

- Uncut gems carried among ritual/object bundles.

Game visual:

- Rough angular stone with muted color inside, not polished.
- Use jade, smoky quartz, dull garnet, cloudy blue, not bright jewel tones.

Avoid:

- faceted RPG gem
- rainbow sparkle

### trinket_charm_trophy - Trinket / Charm / Trophy

Visual confidence: `source-explicit`

Book-facing visual:

- Charms, trophies and trinkets appear as personal/cultural objects, especially on bodies, gear, offerings and loot.

Game visual:

- Small bundle of teeth, carved bone, metal clasp, bead, scrap cloth or campaign token.
- Barghast/Teblor variants should be heavier and more trophy-like.
- Soldier variants should be practical or sentimental.

Avoid:

- generic magic necklace
- clean symmetrical ornament

### ring_bracelet_torc - Ring / Bracelet / Torc / Armlet

Visual confidence: `source-supported`

Book-facing visual:

- Worn objects can signal rank, wealth, clan, disguise, oath or occult function.

Game visual:

- Separate variants:
  - plain iron ring
  - bronze torc
  - leather-and-bone armlet
  - polished court bracelet
- Magic versions should differ by material or behavior, not constant glow.

Avoid:

- every ring looking enchanted

### oponn_coin - Oponn's Coin

Visual confidence: `source-supported`

Book-facing visual:

- God-touched coin/luck token.
- Should feel ordinary and terrifying because of what it means, not because it shines.

Game visual:

- Worn coin with two-faced or split-face implication.
- One side brighter, one side darkened.
- In animation, coin can flip unnaturally slow.

Avoid:

- casino chip
- oversized medallion

### rhulad_coin_fragment - Rhulad Coin Fragment

Visual confidence: `source-explicit`

Book-facing visual:

- Rhulad's horror is tied to coins embedded/attached to his body and curse identity.

Game visual:

- Bent gold coin fragment with dark dried edge.
- Icon should feel bodily and cursed, not valuable.
- If shown on body: coins like metal scabs, uneven and painful.

Avoid:

- treasure coin
- clean royal currency

### knucklebones - Knucklebones

Visual confidence: `source-explicit`

Book-facing visual:

- Divination through tossed bones.

Game visual:

- Four to six small yellowed bones, irregular and worn.
- A few scratched lines or darkened tips.

Avoid:

- dice pips
- polished ivory game dice

### burnt_bone_scapula - Burnt Bone / Scapula Reading Piece

Visual confidence: `source-explicit`

Book-facing visual:

- Reading heat fractures in scapulae/bones.

Game visual:

- Flat shoulder-blade fragment, scorched at one edge, hairline cracks.
- Large enough to read as a ritual plate.

Avoid:

- skull icon
- random bone pile

### silt_pattern - Silt Pattern

Visual confidence: `source-supported`

Book-facing visual:

- Divination pattern made from silt/dust/environment.

Game visual:

- Not a carry item unless stored as a "reading".
- UI icon: shallow tray or patch of wet silt with branching lines.
- Battlefield: temporary ground overlay.

Avoid:

- scroll/rune substitution

### random_knots - Random Knots

Visual confidence: `source-explicit`

Book-facing visual:

- Knots as divination channel.

Game visual:

- Short cord bundle with irregular knots, frayed ends.
- Use tan rope, dark binding thread, or ritual sinew.

Avoid:

- sailor knot diagram
- perfect macrame ornament

### durhang - Durhang

Visual confidence: `source-supported`

Book-facing visual:

- Drug associated with smoke/fumes, hookah, stupor and dulled states.

Game visual:

- Dark pebble-like pellet, black button-like lump, resin or packed leaf wad in a small pouch.
- Active use: greenish smoke dots or pale haze, very restrained.

Avoid:

- potion bottle
- bright fantasy herb

### blood_oil - Blood-Oil

Visual confidence: `source-supported`

Book-facing visual:

- Teblor/bloodwood substance; bodily, hot, aggressive, weapon-treatment logic.

Game visual:

- Small dark red-brown oil flask or smear on blade/wood.
- Thick, tarry, almost black at edges.
- On bloodwood: subtle wet sheen, not flame.

Avoid:

- red health potion
- glowing berserk vial

### rustleaf - Rustleaf

Visual confidence: `source-supported`

Book-facing visual:

- Intoxicant/smokable leaf family.

Game visual:

- Dry curled rust-brown leaves tied in a small bundle.
- Powdered variant: dull orange-brown flakes in pouch.

Avoid:

- bright green healing herb

### itralbe - Itralbe

Visual confidence: `source-supported`

Book-facing visual:

- Intoxicant/smoke/drug item family.

Game visual:

- Grey-green compressed leaf or resin crumbs in cloth twist.
- More muted and dusty than rustleaf.

Avoid:

- identical look to durhang; keep as leaf/resin, not black pellet.

### sharper - Moranth Sharper

Visual confidence: `source-explicit`

Book-facing visual:

- Moranth munition appears as clay ball/round explosive form in several scenes.

Game visual:

- Grapefruit-sized clay sphere for world scale; icon as small tan/brown ceramic ball with wax plug.
- Minimal dark seam and one wax cap.
- Damage variant can crack with orange interior spark.

Avoid:

- metal grenade
- modern bomb silhouette

### cusser - Moranth Cusser

Visual confidence: `source-supported`

Book-facing visual:

- Larger/more dangerous Moranth munition class than normal explosives.

Game visual:

- Larger darker clay sphere, reinforced with black bands or thicker wax plug.
- Heavier silhouette than sharper.
- UI should imply danger by size and handling warning, not a skull sticker.

Avoid:

- standard grenade spam visual

### cracker - Moranth Cracker

Visual confidence: `source-supported`

Book-facing visual:

- Moranth munition type; smaller tactical explosive.
- Later wall-breaker context supports spike/wedge-like cracker forms used for breach placement.

Game visual:

- Compact spike or wedge, pale clay/copper-brown, with one directional point.
- World prop should read as something placed into stone or a wall, not tossed casually.
- UI icon should imply breach/direction with a small angled point and a split-stone mark.

Avoid:

- fireball icon
- generic stun grenade

### burner - Moranth Burner

Visual confidence: `source-supported`

Book-facing visual:

- Fire/ignition munition family.
- Current split model treats Burner as the lingering/area-fire side of the incendiary family, pending scene-audited lock.

Game visual:

- Clay ball with darker oil staining and red wax plug.
- Soot-dark or oil-stained body with a dull ember mark.
- Active effect: low, persistent fire patches and heat shimmer on the tile, not a huge explosion bloom.
- Icon emphasis: burning tile / area denial / fuel spread.

Avoid:

- glass molotov bottle
- clean magical flame rune
- identical icon to Flamer

### flamer - Moranth Flamer

Visual confidence: `source-supported`

Book-facing visual:

- Incendiary Moranth munition named in the Darujhistan mine plan and later field contexts.
- Flamer dust appears as sealed dangerous material in a later handling scene.
- Exact object form remains audit-needed.

Game visual:

- Sealed dust packet or clay payload with brighter red-orange flame mark.
- If shown as a munition body, keep it related to the clay/payload family but add a sealed-powder cue.
- Active effect: short burst or flame wash, not long lingering fire unless the tile catches from mission rules.
- Icon emphasis: burst / wash / sealed powder danger.

Avoid:

- glass molotov bottle
- generic fire spell icon
- identical icon to Burner

### smoker - Moranth Smoker

Visual confidence: `source-supported`

Book-facing visual:

- Clay/powder munition that releases obscuring smoke or powder effect.

Game visual:

- Grey clay ball, powder residue around plug.
- Active effect: chunky low pixel smoke, beige-grey, not black fog.

Avoid:

- magical mist cloud

### redbolt - Redbolt

Visual confidence: `source-supported`

Book-facing visual:

- Special ammunition/bolt class.

Game visual:

- Crossbow bolt with red-painted shaft or red fletching.
- Iron or dark head; red is an identifier, not a laser glow.

Avoid:

- energy projectile

### otataral - Otataral

Visual confidence: `source-supported`

Book-facing visual:

- Ore/material associated with anti-magic and magic-deadening effect.

Game visual:

- Dull reddish-orange/brown ore or dust, matte and heavy.
- No glow. Its visual language is absence: nearby magic UI desaturates.

Avoid:

- bright orange crystal
- "magic resistance aura" ring

### otataral_sword - Otataral Sword

Visual confidence: `source-supported`

Book-facing visual:

- Sword made from/with otataral; anti-sorcery function.

Game visual:

- Plain blade with dull rust-orange cast, not polished silver.
- Minimal hilt; severe and utilitarian.
- In UI, surrounding spell icons dim when hovered.

Avoid:

- flaming orange sword

### bloodwood - Bloodwood

Visual confidence: `source-supported`

Book-facing visual:

- Weapon material tied to blood-oil and Teblor use.

Game visual:

- Dark reddish-brown wood, dense and fibrous.
- Freshly treated areas look wet and nearly black-red.

Avoid:

- normal pale wood
- glowing red crystal wood

### finnest - Finnest

Visual confidence: `source-explicit`

Book-facing visual:

- Stored power can be hidden in deceptively small form, like an acorn.

Game visual:

- Small acorn/nut/seed-like object, dry and unimpressive.
- If inspected magically: deep impossible shadow or faint inner pressure.

Avoid:

- giant orb of power
- obvious boss key

### dragnipur - Dragnipur

Visual confidence: `source-explicit`

Book-facing visual:

- Sword born before Light, forged in Darkness; soul-chain/wagon horror is its metaphysical identity.

Game visual:

- Long severe black sword, very simple silhouette.
- No flames. Use black-on-black edge, cold highlight, and chain motif only in icon/tooltip.
- When active: faint chain sound visualized as two or three dark chain pixels/shadows behind the blade.

Avoid:

- oversized anime sword
- spiky demonic blade
- glowing purple villain weapon

### rhulad_sword - Rhulad's Sword

Visual confidence: `source-supported`

Book-facing visual:

- Cursed sword tied to Rhulad's resurrection and coin-studded horror.

Game visual:

- Dark blade with gold coin/corruption motif near hilt.
- Slightly mottled or wrong-looking metal.
- Do not make it regal; make it punitive.

Avoid:

- clean emperor sword
- treasure weapon

### chance - Chance

Visual confidence: `source-supported`

Book-facing visual:

- Named sword with Oponn/luck implication.

Game visual:

- Plain sword with asymmetrical small coin/notch motif at pommel.
- Looks normal until improbable outcomes happen.

Avoid:

- clover/luck symbol
- gold-glowing blade

### vengeance_grief - Vengeance / Grief

Visual confidence: `source-supported`

Book-facing visual:

- Named blade whose meaning changes through bearer/name/story.

Game visual:

- Elegant but restrained long blade.
- Icon variants:
  - Vengeance: colder, straighter highlight.
  - Grief: darker hilt wrap, lowered contrast.

Avoid:

- two different unrelated swords unless timeline demands it

### hust_weapon - Hust Weapon

Visual confidence: `source-supported`

Book-facing visual:

- Ancient, uncanny weapon family; frightening beyond normal craftsmanship.

Game visual:

- Black/dark iron blade with notched singing edge or subtle vibration pixels.
- Hilt old, severe, almost too plain.
- Active icon can slightly offset one pixel frame to suggest a hum.

Avoid:

- ornate legendary loot
- clean high-elf weapon

### whetstone_oilcloth_kit - Whetstone And Oilcloth Kit

Visual confidence: `source-explicit`

Book-facing visual:

- Practical maintenance: whetstone, oil, wrapped blades.

Game visual:

- Flat grey stone, small oil-dark cloth, leather tie.
- Inventory icon should read as field use, not crafting station.

Avoid:

- blacksmith anvil icon

### pouch_satchel_hidden_compartment - Pouch / Satchel / Hidden Compartment

Visual confidence: `source-supported`

Book-facing visual:

- Common carried containers, often hiding drugs, munitions, tools or letters.

Game visual:

- Brown leather/cloth pouch with fold, strap, one hidden seam.
- Sapper variant bulkier and reinforced.
- Assassin variant flat and dark.

Avoid:

- bright adventurer backpack

### rope_hooks_climbing_gear - Rope / Hooks / Climbing Gear

Visual confidence: `source-supported`

Book-facing visual:

- Practical infiltration/travel gear.

Game visual:

- Coiled tan rope with dark hook or bone/iron piton.
- No grappling-gun silhouette.

Avoid:

- modern climbing carabiner

### lantern_hooded_lamp_fire_kit - Lantern / Hooded Lamp / Fire Kit

Visual confidence: `source-supported`

Book-facing visual:

- Mundane light/fire utility.

Game visual:

- Small hooded metal lamp or oil cup, shielded flame.
- Fire kit: flint, tinder cloth, oil bead.

Avoid:

- magical glowing lantern unless explicitly invested.

### seal_token_badge_unit_mark - Seal / Token / Badge / Unit Mark

Visual confidence: `source-supported`

Book-facing visual:

- Authority, identity, command, unit affiliation.

Game visual:

- Small metal badge, wax seal, stamped leather token or stitched unit patch.
- Bridgeburner mark should be sober, worn, military, not heroic-logo clean.

Avoid:

- huge heraldic shield badge

### lockpick_assassin_tools - Lockpicks / Needles / Assassin Tools

Visual confidence: `source-supported`

Book-facing visual:

- Claw/assassin stealth tools.

Game visual:

- Thin dark picks, needle tube, wire loop, tiny blade, all wrapped in black cloth.
- Icon should be narrow and quiet.

Avoid:

- oversized thief keyring
- shiny surgical fantasy kit

### field_surgery_kit - Field Surgery Kit

Visual confidence: `inferred`

Book-facing visual:

- Battlefield healing, cutting, stabilizing and improvised survival are present; exact standardized kit is inferred for gameplay.

Game visual:

- Blood-stained cloth roll, needle, clamp, bandage, salve pot.
- Denul variant adds a small focus token, not a glowing caduceus.

Avoid:

- modern medical bag
- red-cross iconography

### alchemical_devices - Alchemical Devices

Visual confidence: `source-explicit`

Book-facing visual:

- Alchemical clutter/devices around mage spaces.

Game visual:

- Tiny brass/glass/clay tools, stoppered vials, powder dishes, small alembic shape.
- Keep muted and dusty.

Avoid:

- colorful potion rack

### ward_stone_inscribed_object - Ward Stone / Inscribed Object

Visual confidence: `source-supported`

Book-facing visual:

- Wards, bindings and inscribed/glyphic objects recur around magic and protected spaces.

Game visual:

- Flat stone or wood chip with carved glyphs.
- Inactive: dull. Active: one-pixel edge glimmer or shadow distortion.

Avoid:

- always-on blue runes

### book_tome_ritual_manual - Book / Tome / Ritual Manual

Visual confidence: `source-supported`

Book-facing visual:

- Books, tomes, scrolls and manuals as knowledge, orders, rituals and dangerous information.

Game visual:

- Worn leather book, tied scroll bundle, wax-sealed packet, or battered field notebook depending origin.
- Ritual version has tabs, cords, stains, and old script.

Avoid:

- generic wizard spellbook with giant gem
