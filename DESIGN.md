# Raza's design: the parts, the elements and the attacks

What the parts' surfaces, the elements and the attacks are for, so a change
can be checked against it. The code (in `src/`) says how: `frames.rain` (the parts),
`elements.rain` (the elements' colours and how the volleys are drawn),
`motes.rain` (the volleys' paths and timing), and the C:\rain modules they
use (Draw's `draw_shader`, `draw_shader_image`, `fill_glow`, `add_light`
and `Text_Style`, and Patterns).

## The parts: each player's surface

**Goal: each player's part looks like a frame of their colour identity**,
in the manner of Magic's original frames (1993 to 2003: painterly, mottled
and dark; the Modern and M15 eras were a setting once, and are gone), and
stays behind what's on it.

- **Made, not copied.** Original generated material textures supply fine detail,
  combined with procedural movement and lighting, drawn by a shader of
  the part's own (`part_shade`) as the screen is. No Wizards of the Coast
  art, fan scans or other games' assets are used: the look is evoked, not
  reproduced.
- **No colour outside the player's identity appears.** One colour: that
  colour's surface. None: an artifact's. Several: gold, shaded across the
  part toward each of the player's colours in turn.
- **Clean colour, low contrast.** A surface lightens toward a warm light and
  darkens toward a cool shade, not toward white and black, so colours never
  go grey and muddy; at 60% of each look's contrast, every part's features
  one size.
- **Depth.** Each part darkens toward its player's edge (a vignette, so
  the middle comes forward), and has a thin bevel along its edges, lit where
  an edge faces the light from the screen's top left and shaded where it
  faces away, so it reads as a framed panel.
- **Each colour has a surface of its own**:
  - blue: open water seen from above, soft and painterly: a
    rich blue, darker in slow deep patches, big soft hazes of white over it
    (the clouds and glare it reflects) drifting, fine wave lines lighter on
    their crests, a few sparkles;
  - green: a single richly textured forest floor of moss and fallen leaves, under moving canopy light;
  - colourless: brushed reflective metal, with patches of rust and pitted
    erosion growing and disappearing to expose metal again;
  - white: pale marble whose fine veins evolve in place over time;
  - black: deep obsidian with contrasting brighter veins;
  - red: cracked stone;
  - gold: polished metal with moving studio reflections, with identity-coloured perimeter strip lighting.
- **Facing its player.** Each surface is turned as its player's text is.
- **Moving, slowly by default.** Motion (settings): paused, Slow (the
  default, and what Reset sets back), Medium or Fast.
- **The life total is a row of ivory wheels set in the table** (2026-12-02,
  in place of white digits with a black border and a drop shadow; ivory, not
  bronze, and a groove each, the user's "make the wheels ivory instead of
  brass. have each wheel be in its own groove in the table. Make the top and
  bottom of the wheels visible. Remove the +- wheel, have a separate smaller
  odometer below the life totals track +-"; then, from a photo of a printed
  combination counter, ten-sided wheels with the black enamel kept, "split
  the wheels with a thin bronze strip. the odometer should look more like a
  car odometer" and "the table slot should cut off the numbers above and
  below between a third and a half of the way"; and "make each face be
  slightly concave and rounded, with the entire digit and a gap above and
  below. have a flat ridge between the digits on the wheel. Have the slots
  in the table be lined with bronze, and a slight gap between the bronze and
  the wheel. Have a bronze axel subtly visible down inside the table. Lock
  the size of the spinners", locked per count, 1664): on any surface, a
  wheel a digit, as an odometer's, each a ten-sided ivory prism, each face a
  shallow rounded hollow holding its whole digit with room above and below,
  a flat ridge between faces, side by side in one slot cut into the part,
  lined with bronze (a dark floor, the lining rolled over at its top and lit
  where it faces the light), a slight dark gap between the lining and the
  wheels, a thin bronze strip between each two, and the wheels' bronze axle
  dim down in the slot past their ends; the slot shows the face in front and
  a third of the faces above and below as they turn away. Hung below them, a
  smaller odometer of the change: a single round bronze roller in a window
  of its own, lined as the slot is, a life wheel's face wide, its left under
  the units' left with two wheels and under the tens' middle with three (the
  user's "make the odometer the same width as a life total wheel ... when
  the life counter is two digits, align the left of the odometer with the
  left of the units. when the life counter is three digits, align the left
  of the odometer with the center of the tens"). The signed change is engraved in Raza Register.
  Its ten tabular digits have open counters and its two signs share a width.
  Exposed bronze extends past both ends of the number. Broken horizontal
  brush marks turn with the roller. The recess shades its upper edge, and
  a broad warm reflection above the engraving and a narrow bright one near
  the foot stay with the light. Other bronze pieces can sample the same brushed finish in
  their own surface coordinates. The cut lettering is
  darkened (the user's "make the odometer bronze, with etched digits"),
  from +99 at its top down to -99 at its foot, blank on the
  centre line at 0 (a taller face, so at rest neither +1 nor -1 shows), the
  numbers above and below showing part way; it turns
  no further than either end (the user's "make the odometer a single
  roller, blank on the center line, extending from +99 at the top to -99 at
  the bottom"). Aged grey once the player's out, gold while they're immortal and
  surviving a lethal total. An immortal's crest sits over the top right
  corner of the wheels' slot, over any chip there (2026-12-03, the user's
  "draw the immortal icon over the top right corner of the life totals"),
  at the action icons' size (the user's "make the immortal icon next to
  the life total the same size as actions"); held
  still, it shakes as a held deck does, then pops (a flash, a ring of its
  gold, sparks), their immortality ended, a step to undo (the user's "long
  press on the immortal icon causes it to shake then pop"). The wheels are one width whatever their digits:
  two wheels at least, and no wider below 0 (its minus is on the faces, not
  a wheel of its own: the user's "ditch the - spinner"), so its chips,
  shortcuts and tax don't move as it goes from 40 to 39 or 9 or -9, only
  past 99 (life_area_width); the chips, poison and tax go round the
  wheels and the odometer together. Every life total is one size, six
  players' at every count (the user's "use the lifetotal size from 6
  player for all player counts"), and the same either way up, landscape's
  (2026-12-14, the user's "The life counter digits get smaller when the game
  is swapped into protrait mode: they shouldn't (landscape or portrait doesnt
  really mean anything for raza)"), locked for the settings' lines style
  (table_layout's: not the lines' own, so square lines turned,
  angled now, keep the size): what six players' standard lines fit, as big as
  their smallest part's room allows (so each fits its part, the odometer
  too), from 0.7 of a cell (where a part's too shallow for a cell's) up to
  six cells, then nudged down as much as 3 pixels to the nearest size whose
  capitals stand an even number of pixels tall, so the digits' middle and
  baseline land on whole pixels (the user's "if there is a magic number
  size nearby that will make it render better, use that"); dragging a
  line or turning the lines never changes it. Each is where its part has most
  room round it, not at the part's centroid (the user's "do not center the
  life count in the center of mass of their section. instead, position it to
  maximize space around it"): its wheels and odometer as far as can be from
  the nearest of the part's sides and the pill, and then from the next
  (roomiest_middle), so a lopsided part's is off the line halfway between its
  lines, and a symmetrical one's still on it. Where that would leave its attack
  icons worse off than at the centroid (the three a game starts with no longer
  in a row, or less room for chips) it goes only as far that way as doesn't
  (give_room). The standard lines and the totals' size
  are still measured from the centroids. Each attack spot is far
  enough above its wheels for a commander chip between them (in the
  standard lines); where the controls in the middle hold it back, the life
  total moves down toward its player instead, as far as still keeps it in
  its part (every corner of it, the odometer's too, 0.3 of a cell from the
  screen's edge, however its part faces that), and where that isn't far
  enough, the count's totals are made smaller till it is, unless their size
  is the locked one: then the part is pinched (four and five players' side
  parts in portrait, angled), its total where it would be with no pill, and
  its attack icons laid round the pill (pinched_places): above and below its
  end, or on the side the part lies, the rest beside the wheels, clear of the
  buttons in the part's corners, closer together before they're scattered. A
  locked
  total that would reach
  past the screen's edge where its part puts it (five players' upper two in
  landscape) is drawn back to it.
- **A small screen zoomed.** On a screen small to the eye (a phone's: the
  window's scale is its density, 3 at 480 dpi) a cell would be too small to
  read or touch, so everything is zoomed till a cell is at least
  LEAST_CELL_DIPS (34) device-independent pixels (display_zoom), and the
  life totals aren't locked to six players' but fitted to the count's own
  lines (the user's "the life counters are way too small", then "Zoom +
  fit each count"). Where the zoom would crowd a total onto its attack
  icons in the count's standard lines (Layout's `crowded`: no size of it
  clear of them), the zoom backs off, by halves, to the most that keeps
  them clear (fitting_zoom, kept per size and count). A drag's amount
  label sits past its target's wheels' slot, however tall they're fitted.
  The tablet's cell is already big enough: its zoom is 1.
- **One life display: the ivory wheels.** The other themes (an edge dial,
  carved stone, split-flap, foil) and F1 and F2, which cycled them, were
  taken out (2026-12-02, the user's "remov the f1 and f2 fubctions, and the
  excess themes").
- **Readable.** The colour toggles sit on soft shadows; commander damage
  chips (0.187 widget cells across their radius, two-thirds of what they
  were, their numbers' type as it was: the user's "shrink the commander
  damage circles to two-thirds current radius, leaving the font the same
  size") always sit beside the life's wheels (the user's "always put them
  next to the life spinners"): each on the wheels' left, top or right edge
  (round its corners between), where the line from them toward its
  commander's life total crosses it, those too near each other spaced apart
  along it, a commander below the sides' feet at their foot (2026-12-03,
  the user's "the commander damage indicator should appear next to the
  left, top or right edge of the life total: the position they appear at
  should be in a line toward that enemy's life total"; the one straight
  across the table so above the wheels' middle, the user's "the player
  directly opposites commander damage indicator *should* appear above the
  top of the life counter"); all clear of the wheels as they're drawn (a
  wheel or a minus more while they're turned through 100 or below 0); the
  life buttons' column stands outside them (or their row below, where the
  part's too narrow for it), moved up or down it as little as keeps them clear
  of the attack icons too, however many are on (the row below where the column
  has no such place; and with none there either, at the largest widgets,
  wherever's furthest from them). Text a player reads across the table (a
  card's name, a deck's count, a note, the search's match count) is never
  smaller than `CARD_EM` (0.26 cells) nor fainter than three quarters
  white. The commander tax uses the same 0.30-cell type as the other
  small player controls and scales with them.
- **The colour toggles** are a pentagon at each player's near left, as a
  card's back has Magic's five colours: white at its top as they see it,
  then blue, black, red and green clockwise. Folded, they're the five-colour
  icon (the card back's five dots, textures/five-colour-dots-96.png, as
  wide as a toggle, turned to face them) right in the player's bottom left
  corner, as near it as fits; the icon stays while they're open, and the
  pentagon is as near it as fits, clear of it, so it moves out as little as
  it can. Open, they sit on a pentagon of the number grid's glass (its
  shader's rounded pentagon), a corner behind each toggle, its sides a
  toggle's radius and 0.12 cells past the toggles beside them, its corners
  rounded 0.34 cells (as round as the other panes read; without the table
  kept to blur, a plain slate pentagon rounded the same), growing out
  of the icon with them. Each colour toggle draws inside a circular swatch of
  its colour's own living background shader (ivory marble, open water, black
  marble, cracked volcanic rock, or forest floor) under a watch-glass dome
  overlay — lit from behind when selected, its colour's light on its face, in a
  bright ring round it and spilling past it (the user's "make the selected
  colors light up more"), muted when unselected. Every symbol's white, chosen or
  not ("dont make the white icon go black"): white's marble is washed
  honey-gold while it's chosen, so its sun shows. After a reset (every seat its starting colours) they're open, and
  stay so till they're folded: the pentagon's middle touched, or a touch
  in the part off them, folds them at once, drawing in to the icon, 0.2 s.
  The icon touched opens them; it fades as they open, and takes no touch
  while they're open. They, and the options, are drawn over everything else. A restart or a new count keeps the colours,
  and leaves the toggles as they were; when Raza starts, carrying
  on a game, they're folded.
- **The life wheels** (2026-12-02, in place of the drum a tap opened, 1655-1658,
  and the user's "include the right hand +- spinner. whenever the spinner
  is forced to move, spin it too (it will read the total delta of what has
  happened). Whenever the player touches the spinner, quickly rotate the
  +- back to 0, ready for it to move with their drag" and "each face on
  the drums with a digit is slightly concave"; and "the user will
  typically touch the life wheels multiple times during one operation: the
  +- wheel shouldnt reset for these interim touches"). Always there, always
  turned by hand: each wheel an ivory cylinder with its digits engraved
  round it, filled with black enamel, one more each row up and one less
  down, the middle row facing the player. Below them, the change's
  odometer: blank at 0, else its sign and its size, rolling with the
  wheels. It shows the whole change since the touches began (touches let go 3 s apart or less are
  one operation: the tens' then the units', say). A wheel dragged turns with
  the finger (down brings the bigger digits to the middle), the life
  changing by its place, the units' by one and the tens' by ten, a row at
  a time; the others turn only as it carries into them, and the change's
  wheel counts with it. Let go, the number at the middle is the life, a
  step to undo. A player out of life is drawn back in as soon as their
  wheels read more than 0, while they're still turning (the user's "when a
  dead player moves the life spinner, show them as alive as soon as the
  spinner is non-zero"); one turned down to 0 is out only once it's let
  go. A light flick (let go under 7 rows a second) moves the wheel one row,
  settling at once (2026-12-03, the user's "it's too hard to flick a single
  digit on the life spinners: almost always it moves two"); a harder one
  coasts on, two or more notches, as it always has (the user's "the only
  change should have been the cutoff between moving one or two digits").
  A fast flick travels further, and the higher places brake more firmly. The life
  is where the wheel settles. A tap does nothing. A touch more than 3 s after
  the last was let go (or a spin settled) turns the change's wheel quickly
  back to 0 (0.1 to 0.3 s), ready to count the drag, and one sooner leaves
  it counting on from where it is (DRUM_CARRY). A touch on the odometer
  itself always leaves it counting on, for as long as it reads a change
  (2026-12-23, the user's "if the user touches specifically on the odometer,
  don't reset it even after 3s, let them amend the previous gain/loss"):
  what's turned then amends that change, damage's too, and where it was the
  player's own turns, with nothing done since, it's one step to undo with
  them. Left alone, it reads the last
  change for 30 s after the wheels last moved (a touch, a spin, or a roll to
  damage: DRUM_SHOWN, 2026-12-23, the user's "the last life changes +- should
  stay visible for 30s"; it was 3 s), then turns back to 0 by itself (the
  user's "reset the +- wheel when the timer runs out"); damage landing more
  than 3 s after they moved turns it back at once and is read alone, not
  added to what it showed. A press
  that moves less than 0.15 of the life's capitals is a tap. Once the
  player's turned their wheels, while they're still moving (a turn, a spin,
  settling) and for half a second after they stop (DRUM_GRACE, the user's
  "extend the hitbox grace period a half second after the digits stop
  moving"), they catch a finger anywhere above and below them, as wide as
  they are, to their part's edges but not on the settings bar, so a spin's
  easily caught again; at
  rest, only on the slot (the user's "extend its hitboxes above and below
  for as long as the life total digits are moving" and "the extended
  hitboxes on the life spinners shoud extend all the way", "stopping before
  the settings bar"). A turn takes
  the life no lower than 0 (a wheel stops at the last whole row above it, a
  spin back settles on it) unless it began at 0, which goes below it, as do
  the touches carried on from it (the user's "if life is on 0 when a manual
  spin starts, allow it to go negative"), nor higher than 999 (MAX_LIFE: the user's "cap
  life at +999"; nor do a shortcut, the number grid or a lifelink); damage
  can take it lower. Each wheel's rows run through 0 as the numbers do, the
  bigger above (... 11 10 9 ... 1 0 -1 ... -10 -11 ...: the user's "below
  0 the life counter rows should increase"), so below 0 the wheels turn
  the same way as above it, the units' rows reading 2 1 0 1 2 across it and
  the tens resting on their blank 0 from 9 down to 0, then turning with the
  units, a face each for -1 to -9; rows below 0 show only while the life
  can go there. Its minus is on the faces: from -1 to -9 alone, full size,
  on that tens' face of its own (the user's "there should be a separate -
  face for every digit -1 to -9"); from -10 down left of the leading
  digit (the tens', or from -100 the hundreds'), smaller, the digit full
  size to its face's right and the minus in the room left of it (the
  user's "put it above left of the tens digit for -10 and lower. above -10
  it can be alone in the face", "for -100 and lower ... the hundreds
  column", "dont shrink the digit in the same panel as the -"). Every
  minus is the odometer's font's (Raza Register, made at the life's size),
  at the digits' mid-height ("put the - at the fonts mid-height. use the -
  from the odometer font"). There are always at least the
  units' and the tens' wheels: a life below 10 has its tens' wheel, blank
  at 0, so it can be turned by ten too. The wheels show the life as it's
  shown, an attack's points taken off as they land, not as it's made (the
  user's "the life total should move when the attack lands"); a turn made
  meanwhile changes the game's life by as much, what's in flight still to
  land. The life changed any other way (damage landing, a shortcut, undo, a
  new game), the units' wheel rolls through every number to it, carrying as
  it goes (at least 6 rows a second, faster the further it has to go: 7
  damage in about a quarter of a second), and the change's wheel rolls with
  it. An undo or a redo first turns the change's wheel quickly back to 0,
  so as the wheels stop it shows the step's change (the user's "for undo
  redo, spin the wheels to the correct value. start at +-0 so the +- shows
  the delta at the end"); a new game sets the change's wheel back to 0 as
  the wheels roll up to the starting life. Each wheel darkens
  toward its edges as a cylinder turns away, with a gleam a little above
  the middle; each digit's face is a little hollow (its lower edge turned
  up toward the light, its upper away, a fine bright ridge between faces);
  the gaps between wheels are dark. A line beside a slot is still the
  line's to drag. Drawn by drawing the rows flat into a layer of its
  player's own (a canvas is opaque, so the digits' fill, edge and the lip
  below them go in its red, green and blue) and wrapping that round the
  cylinders in the Drum shader, by Draw's draw_shader_canvas, over the slot
  the Slot shader draws.
- **Every player is kept until a restart or reset.** A smaller count
  takes players off the table (GOING's slots, the last to go the first
  back), each kept as they were: life, colours, the damage each commander
  has done and taken. Back up, they return so. A restart starts all six
  again; a reset forgets those off the table.

## The elements: each colour's damage

**Goal: damage is something a player draws from their own colours and
throws**, each colour as its own element, as damage or commander damage.

- **Attack icons per player**, at their damage spot, in a line as they see
  it, each in its own semantic colour with a black outline and drop shadow,
  turned to face them:
  plain damage's leftmost (cool steel: a spell's, an ability's, another
  creature's: life alone, never toward the 21), then each attack they've
  turned on in their options, in this order: commander damage (Mana
  ms-commander, parchment as the commander tax is, with the steel power
  symbol projecting beyond its lower right edge, with the same silhouette on the options, drag and confirmation controls: their commander's combat damage, taking
  life and counting toward the 21 from that commander, as the rules count
  only that; on to start with), commander damage alone (parchment, with
  sky-cyan first strike's symbol as its badge at its lower right: counted
  toward the 21, no life taken), commander damage with lifelink (parchment,
  with the steel power symbol's badge at its lower right and rose lifelink's
  badge at its lower left: and they gain as much life), lifelink (ms-ability-lifelink, its
  heart rose and the hands holding it warm ivory, drawn from the glyph's own
  two outlines, with the steel power symbol's badge: life taken, and as much
  gained), and poison (ms-ability-infect, venom green: poison counters, ten
  and the player is out).
  A new player starts with commander damage and commander damage alone on.
  The options' toggles show the same symbols and colours. The line is centred on the spot; one
  too wide for their part wraps, the rest in lines above it (further from
  them), never below it, each centred, plain damage and the commander's
  kept together in the first line (split only where even they don't fit
  one), lifelink and poison after them; each count across tried at full
  spacing, then pulled closer together (to 0.8 of their spacing), before
  fewer across (closer before wrapping), and only where even
  that won't fit (every option on, in a narrow part) is the whole moved
  down toward them, its lines still going up. Every attack drags
  the same way (1 to 9 out to the life total, poison 1 to 3, past it the
  picker); the one dragged from is lit. Nothing else is drawn there at rest.
- **Options**, in each player's bottom right corner, mirroring the colour
  toggles in their bottom left: the options button (Mana's
  ms-ability-improvise alone, at the attack icons' size, outlined, at 80%
  opacity) opens a panel of toggles, three across and three down
  (OPTION_SLOTS). Down its left: the player's three custom actions, each always
  in its own place, a plus in a ring where there's none ("have 3 (+) buttons down
  the left side of the panel, remove the T+ button entirely"; see Custom
  actions). Their deck's aren't in it: they're on the table while it's
  played. Where nobody's sitting the pluses are
  greyed and do nothing ("The custom actions are only available if a player is
  sitting in the slot"). Down its middle: lifelink, poison and the life buttons,
  one option for the two ("combine the +-1 options into one option, that places
  two buttons to the left of the life total, an up arrow and a down arrow"), in
  Immortal's old place ("replace it with the +- life action"). Down its right: commander damage with lifelink, commander damage alone (counted
  toward the 21, no life taken: the commander with first strike's symbol,
  Duels', as its badge) and commander damage, at the bottom ("swap the command
  lifelink damage and the commander damage actions"); their attack icons on the
  table keep their own order, commander damage first. The panel is above the options button as its player
  sees it, its right edge the button's; left of the button, level with
  it, Concede on the same glass, its left edge the panel's (or, open, as far
  left of that as its word needs): a white flag
  in a circle, which touched opens (0.15 s) to the flag and "Concede",
  no wider than they need, tinted coral; touched again while it's open
  (2.5 s), it concedes, else it closes again. Right of it closed is Immortal, a
  circle as tall ("move the immortal icon down next to the surrender button"),
  gold while it's on, gone while Concede or Rejoin is open over its place. The
  glass, coral fill, flag and
  lettering share the player's angle throughout the button's animation. Conceding marks the player
  out while keeping their life total, the button then open and lit coral
  as Rejoin, which one touch brings them back by; undone as a step of its
  own, cleared on a new game or reset, and never stored in a profile's
  options. They're not
  held to the player's part (they may lie over another's), only to the
  screen: where they'd be off it, the panel and Concede are moved onto it
  together, the options button staying where it is.
  Each is its symbol in a dark circle: tinted toward its colour and ringed in
  warm white when it's on, dim when it's off. The life buttons
  are Mana's spree symbol, a wedge with a plus, pointing up and jade green for
  a life gained, over an edit of it pointing down with a minus, coral red, for
  one lost (the user's "for the life up down buttons ,use the spree icon
  pointing up, and an edit of it pointing down that shows - instead of +"), in
  a column left of the life total, outside its commander damage chips (the
  user's "they should be placed outside the commander damage indicators"),
  about the wheels' middle height. The column moves up or down as little as
  keeps it inside the part and clear of the colour toggles' pentagon and the
  corners' buttons; where no move clears the open pentagon (a narrow part's
  corner), it keeps clear of the buttons alone, the pentagon open over it only
  until the colours are set. Where it has no room beside the wheels in its part
  (square lines' narrow parts: six upright are columns barely wider than the
  wheels), they go below the life total instead (2026-12-06, the user's "the
  space below the life totals could be used"), side by side beyond the
  odometer and any chip at its foot, the loss on the left and the gain on the
  right, moved sideways as little as keeps them inside the part and clear of
  the corners' controls level with them (the open pentagon's too where that
  leaves room), and closed up where they hem them in, to 0.55 widget cells
  apart (ROW_LEAST_PITCH).
  The button stays while they're open, and they stay open until it's
  touched again (or their middle is): they don't fold by themselves. They're
  undone as the colours are, a run of taps one step. An attack turned off
  ends its player's drag of it, or its number grid, without making it.
  The options and the colours, their buttons too, take a touch only where
  they're drawn: not in a part too thin for them, while its drum's open, or
  while the count column has the table. They
  belong to the seat, kept with the game and across a new game; Reset turns
  every seat's back to damage, commander damage and commander damage alone.
- **Profiles** (profiles.rain). Where the colour toggles open, a profile
  button, half there: a light brushed-bronze face with dark initials, matching the profile choices and edit button in player select, or a person where it
  has none; the five-colour button beside it, on its right (or the nearest
  place round it inside the part), the toggles coming out of it and
  opening where they always have, the button fading out as they open (and
  back as they fold). A part playing a deck takes its commander's colours:
  its toggles aren't left open after a reset, and fold as a deck's picked
  or shuffled. The avatar panel lists the session’s selected decks in name order, or all the profile’s decks when none are selected. Its five-colour button gives it its own
  colours instead (kept with its profile and part): no deck, the toggles
  opened to choose them, open until the pentagon's middle folds them (no
  time runs out), the commander button gone while they're open, and from
  then on its commander button is the five-colour button, opening the deck
  panel. Symbols (Mana's, in the
  toggles and options) and icons are centred in their circles by their ink,
  not by their font's lines or their icon's square. It
  opens a panel as the options' is, each profile's initials in a circle
  (the seat's ringed) and a pencil (in bronze: the tube round it, the
  pencil bronze, as the deck panel's shuffle is). A profile touched goes to the seat
  (staying at any other it's at: a profile can be at several; touched at
  its own seat, taken off it): the seat takes its options, which are its
  own from then on (turned on or off there, the profile keeps them, but
  only while it's at that seat alone: shared, each seat's changes are its
  own and nothing's stored, and at one seat again, what that seat has is
  stored), a deck picked randomly from its available decks (preferring one
  no other of its seats plays, without consuming from the shuffle queue or
  marking it played before a game is played, so a game-start shuffle can
  still land on the same deck), and that deck's colours, and its deck
  panel's shuffle toggle (the profile's, stored with it wherever it's
  seated: on as a new profile starts). A shuffle at
  one of its seats never lands on a deck another plays or is shuffling to
  (of the seats in play: one past the player count takes none). Poison,
  lifelink and commander damage with lifelink are each deck's own (kept
  with it: picking or shuffling to another deck takes that deck's); the
  rest are the profile's whatever it plays (a shared seat's own kept as
  its deck changes). A part playing no deck (its own colours
  chosen) keeps all of them with the profile; a deck added starts with the
  profile's own for no deck. The pencil opens
  the profile page.
- **The profile editor** (profile_editor.rain) covers the screen, on the
  controls' dark slate (the pill's), piped round its edge in bronze (the
  credits' tube), turned to the player who opened it (the nearest quarter
  turn: landscape or portrait as it falls). It opens on the profiles, in
  the middle: each a lozenge piped round in bronze (the credits' tube),
  its initials on the dark at its left end, a groove, then its name and
  right-aligned deck count on burnished steel, etched into it, or lit gold
  for the opening seat's profile; after them (while there are fewer than
  28), a row split in two, "Create Profile" and "Import Profile", each
  the plaque's shape flat and in shadow, a plus or a QR code where the
  initials are (their words the label's size where both fit, else the
  card's, else "Create..." and "Import..."); Import Profile opens the
  import panel (see Sharing profiles). Top right, close, which closes it
  (the touch keyboard let go too).
  A profile touched
  opens its editor, an added one's with its name taking the keyboard; a profile left (back, close or Escape) with its name
  blank is deleted, and any other with no name (left so by Raza's closing
  as it was made, or stored by an older Raza) is erased as the profiles
  are read and while the list's open; a code whose profile has no name is
  damaged. Along the editor's top, the profile's plaque as the
  list draws it, aligned with the first deck and up to three compact tiles wide
  (two in portrait): the initials on
  its dark end (two characters at most; typed over, kept; else made from
  the name's first two words as it's typed; emptied, they stay empty to be
  typed again, made from the name only if the field's left empty), and the
  name etched in its steel. The header pencil toggles editing for the name,
  initials, and deck titles (40 bytes at most, as a code carries them: a
  commander's name longer than that starts its field cut to fit, so no key
  loses more than its own character). It reveals the field pencils and the two-tap Delete button to its
  left. New profiles start with editing on. A focused name has the same dark
  face and bronze edging as the search field, behind its text, the plaque
  under it dark all along, no steel showing round the box and no groove
  between it and the initials; past it (or, without the room, below it) the decks' status ("2
  decks selected", or "All decks active") and, while some are selected, a
  button that clears the selection; top right, the QR code (its panel:
  see Sharing profiles), a double gap, the list (back:
  adding, to the decks; else to the profiles, as Escape does) and close
  (back to the game). A field touched takes the keys, its caret (pulsing)
  where it's touched, a drag selecting, a second touch past its text's end
  selecting it all, and held still a moment, a menu below it: Copy, Paste,
  Select All. It edits as UI's text fields do (its Line_Edit: Shift
  selecting, Control by words, Home and End, Control+A, C, X and V with the
  system's clipboard, Control+Z, Control+Shift+Z), a name's words starting
  with capitals; Enter, or a touch elsewhere, lets it go. With no keyboard
  at hand (a convertible in slate mode: the Surface's Type Cover off; a
  phone; on the web, a device pointed at with a finger, until a key's
  pressed), the page's own keyboard (keyboard.rain) is along its foot, turned with it,
  drawn over the grid, which runs on under it (scrolled to its end, its
  last row is above the keyboard) (Windows' touch keyboard comes up upright to the
  screen, whichever way the page faces): the letters, Shift, Backspace at
  the right edge (repeating when held), a comma, an apostrophe, the space, a
  hyphen, a full stop and Enter, each acting as it's touched. It's a
  bronze typewriter with centred rows, the letters spaced at most 1.2 key heights
  apart from centre to centre. Its bed is dark, piped in bronze; each key a round
  of black glass in a bronze ring on its stem (the wide ones long rounds),
  the space a bar of burnished steel; a key struck sinks, its shadow drawn
  in under it, and rises as it's let go. A name's
  words and the initials start shifted, Shift lit, and Shift turns the
  next letter over. A debug build's F10 pretends no keyboard's at hand
  (the keys plugged in unheard but F10), and again, that one is. The grid is dragged; let go, it glides on,
  slowing, and past either end (dragged there, giving half as far as the
  finger goes, or gliding there) it springs back to that end, a little
  past it, and settles. Below, the decks as cards:
  each touched is enabled for the session (ringed in bright ivory-gold with
  a check badge at its top left; where none is selected, every deck is
  active). A deck added while some are selected, on this page or from a code,
  is selected too (2026-12-23, the user's "if the profile has any decks
  selected, select the newly added deck").
  All art stays bright. Small collections use larger tiles, and names can
  wrap onto two lines on the commander's frame below its art, as in search results.
  With editing on, tap this strip to edit the name in place, with the whole title selected.
  The text keeps its font, alignment and wrapping as editing starts. An empty name uses the commander's
  name. The art still selects the deck for the session. With editing on,
  each deck also has a bin at its top right (a dark badge ringed in the
  concede coral), which takes it out as it's touched, and its own options
  (commander lifelink, lifelink and poison) as toggles in a row across the
  foot of its art, drawn as the options panel's are: one touched turns on
  or off at once (not selecting the deck), and a part playing that deck
  takes it. A deck held still shakes, harder and harder, then pops, taken
  out. Either way it pops, and Undo along the foot (above the page's
  keyboard; at the grid's top, where it'd cover a deck's name being typed)
  brings it back. After the decks, "Add Deck", a tile shaped
  as they are, coloured as "Create Profile" is: adding, under the name the profile's decks as small circles
  (each framed as a card is; wrapping onto as many rows
  as they take), a filter field (emptied and taking the keys as adding
  begins and as each deck's added), and every commander whose name answers
  it (in any case: every space-separated word held, of any comma-separated
  alternative) but those already decks, best first (prefix-weighted, as
  fuzzy finders rank: each word scores 3 where it starts the name, 2 where
  it starts a word in it, 1 inside one, the words' summed; "far" finds
  "Farthest" before "Jafar"; those alike by name), as smaller cards of their
  thumbnails, with no gaps between their touches: one touched is added; the one
  outlined as the caret is, gold and pulsing (the first, Tab and Shift+Tab
  moving it, scrolled into sight above the page's keyboard), is added
  by Enter. Enter with no search, Escape, back, or a touch neither on the
  search nor on a result stops adding. A deck's card is its art in its
  frame, no name; a found commander's, its name on its frame, carried down
  below its art (a pixel or two round the rest); each card, and each
  circle of a commander (the decks under the name, the commander button
  and its panel), is framed in Magic's original frame for its colour
  identity (the parts' own materials, drawn toward the colour's own: each
  colour's, gold for several, an artifact's for none) and casts a soft
  shadow, and a name
  too long for its card scrolls through it as hud's statuses do (its start
  two seconds, along to its end, its end a second and a half, quickly
  back). While it's open, only it is drawn (the table under it left out).
  The art comes from atlas.pack beside Raza.exe, its pages packed from
  art/atlas in the repository as Raza's published (a dev build reads
  art/atlas's files), so a copy of the release folder runs on its own (its catalog carried in Raza, its
  pages read on four threads of their own as they're first drawn, one made
  an image a frame, 24 kept at most, the open profile's decks' always),
  with every commander's thumbnail (128 pixels at most, on pages of their
  own) read as Raza starts and kept. The search's results are drawn from
  the thumbnails alone (many at once, small); every other commander (the
  commander button, its deck panel, a shuffle, the profile's decks and
  their circles) from its full art, its thumbnail standing in while that's
  read (a thumbnail's circle is about 60 pixels across, the commander
  button 67 at 1440 pixels tall, 117 at the largest UI scale: scaled up,
  blurred). Every profile's decks' circles are kept between runs, at their
  full art's size, as QOI files (Raza's cache folder's avatars/,
  %LOCALAPPDATA%\Raza\avatars, each named by its commander's name's hash
  and -circle), written as their full art's pages are read: as Raza starts,
  the parts' decks are read back from them, so their commander buttons are
  there, sharp, in the first frame (a circle drawn from one till its page
  comes); a deck with none kept yet has its thumbnails' page read first
  and waited for.
- **Custom actions** (custom_actions.rain the actions, action_page.rain the
  page, action_play.rain their play, action_code.rain their codes). The user's
  "We're going to add custom actions. Remove the +2 and -2 life actions. Add a
  +cog icon to the options panel; this takes us to the action editor (styled
  similar to the profile page). In it we will choose actions composed of verbs
  and targets", "We dont have to cover every niche and nook; just common
  effects". An action is one to three clauses ("Only allow three"), joined by
  "then" ("Actions can be conjoined, so: <all opponents><lose><X life> <then>
  <you><gain><X life>"), each of: who (you, all opponents, all players, target opponent, target
  player; after a clause with a target, that player and all other opponents
  too; chosen from a panel with you at its top, then all opponents beside
  target opponent and all players beside target player, as the user drew it), what (gains, loses, takes, goes to, doubles, swaps life with you, or
  another of each counter they have: proliferate), how much (1 to 99, X, half
  rounded up or down, all, as much as the clause before did, or your
  experience) and of what: life, damage, commander damage, poison, energy,
  experience, rad and commander tax, all counted by Raza (none are reminders
  alone). It has one target at most. A number asked for as it's used is X in
  the first clause, Y in the second and Z in the third ("with conjoined
  actions, use Y for the second instead of X (and Z for the third)"), each a
  number of its own, between a lowest and a highest the page sets ("The set can
  set ranges"); the same amount again is "that much". One kept from when an
  action had one X and up to four clauses keeps its first three, X's range each
  one's. A player who's out isn't touched by it. Its clauses are done in turn,
  each from where the one before left the totals ("all players go to X life,
  then you gain Y life" leaves you at X + Y), and each to everyone it names
  alike: "for each of your experience" is what you had as the clause began,
  though it gives you more. Every clause there can be is tested, alone and after
  another, and from its icon to the tick by touch (the user's "test alll the
  actions").
  On the table it's one of Mana's symbols ("The user gets to pick from teh Mana
  icons": every one the font has, 448, mana_glyphs.rain), in the colours chosen for it (the user's "put
  a 5color below the icon to let the player choose how the icon should be
  colored": one of Magic's five, two running one into the other from its upper
  left to its lower right, or gold for three or more; black is ink, with a thin
  cool sheen on its edges and a pale light round it so it shows on a dark part,
  or a pale edge in the lists: "make black inky black", "on the custom action
  icon"), or with none chosen
  coloured by what it does to its target or
  first (coral for life lost, jade gained, venom poison, orange energy, violet
  experience, yellow-green rad, amber commander damage and tax), with a small
  white one at its lower left and its lower right where they're chosen ("Allow
  the user to pick a main icon, a bottom left icon and a bottom right icon");
  with none at its lower right, its amount's there in small figures. One with no
  symbol chosen has an apt one, by what it does (action_glyphs.rain; the user's
  "always have a close x in the top left of the icon grid, which means blank/use
  default. work out which icons best suit the various options and combinations,
  and suggest apt ones when its blank"): by its clauses together where Magic has
  a symbol for that (all opponents losing life and you gaining it a drain, ...),
  else by its target's clause, or its first, with what else it does at its lower
  left. An action with a symbol chosen has no others suggested. They're either side
  of each player's life total, as they see it: their own on its left, three at
  most, each turned on and off in their options; their deck's on its right,
  three at most, always on while it's played (2026-12-15, the user's "put player
  actions to the left of the life total, and deck actions to the right of the
  life total"; they'd followed the attacks in their row) ("reduce the count of
  player and deck actions to 3"; there were four of each, and a fourth from then
  goes in an empty place, else it's in the list alone) ("The player can assign
  actions to themselves or to their current deck", "dont show deck actions in the
  options panel, simply put them on the table"). Neither is in the other's way
  ("dont make them mutually exclusive"): the three attacks a game starts with and
  all six fit in every part. Each side's are placed (action_places.rain) as near
  the wheels as they can be, about their middle height: in a column, or two
  abreast, or in a row, closer together before they're scattered; clear of the
  chips' places (shown or not, so they stay put as damage is dealt), the life
  buttons, tax, the counters, the attacks and the corners' buttons. Where the
  wheels fill their part's width (six upright), they're above and below them on
  their own side, and one a side has no room for at all (six players' parts full
  of everything) is among the attacks above the life, after them. One with a target is dragged onto them
  with the arrow, as an attack is ("If it's targetted it will use the arrow and
  be a drag"), and confirmed in the circle: with X, by how far it's dragged,
  nine numbers from its lowest, then the number grid ("an x with a target uses
  the arrow drag damage confirm"). With one number it can be, its own or an X's
  with a range of one, it's done as it's let go, with no circle ("if an action
  drag-targets and only has one possible value, dont show the damage confirm").
  One with no target is tapped, done at once, or with X
  asks the number grid ("an X without a target uses the damage picker"). With
  more than one number, the first is chosen so, then the grid opens again for
  each of the others, its clause in words over its keys ("You gain Y life");
  nothing's done till the last is chosen, and a cross at any of them does
  nothing at all. Each
  use is one step of undo, and a line of the log saying what it did.
  The page is opened by a plus in the options, or by holding any action half a
  second, on the table or in the options ("make a hold on any action open it, even
  on the default actions"): an attack, a life button or a custom action, the page
  then at that one. Nothing's dealt or turned on by the hold; so what's tapped
  (a custom action with no target, a life button, an option) is done as it's let
  go, not as it's touched. An attack's icon moved off first is a drag, however
  long it takes. Where nobody's sitting a hold is a tap, or a drag.
  The page is the profile page's slate, turned to who opened it, and all of it
  one page (the user's "combine the editor and select menu: put the actions down
  the left side, with create and import at the top. on the right side have the
  constructor"). Down its left Create (which makes a random action, of one
  clause, its parts ones that go together and not what another there already is:
  "when create is pressed on teh action edit screen, randomize the new action,
  one line only") and Import, then every action on this
  device (48 at most, one library for all its players), each a plaque with its
  symbol and its name (or, unnamed, what it does), the one chosen lit amber, with
  a pencil at its end to name it there ("light up the selected option on the
  left. put the edit name icon in the end of the selected lozenge, get rid of the
  name at the top"). That side is a tray of its own, darker than the page and
  piped round in bronze as the page is, its rows going under the bronze at its
  foot ("make the left panel of the eitor distinct from the right"; on an
  upright page it's the top of it). What makes one is in a section of its own
  over the list's, bronze between them ("separate the create and import into
  their own section"). Where one tube meets another it's a plain T, the one
  straight into the side of the other, never two round corners side by side with
  a notch between ("this looks bad"). With more actions than fit, a scroll bar stands right of
  them, against the bronze at its side and both its ends ("have a scroll bar when
  there are too many actions", "make the list scrollbar flush with the right
  side", "have the scrollbar flush at top andbottom too"): a bronze thumb, as tall of its groove as what's
  in sight is of the rows, dragged, or brought to where its groove's touched;
  the rows are still dragged and flicked, and the wheel scrolls them. On its right that one: its symbol, big, its two corners'
  buttons on it (a faint + where there's none), and beside it ("draw icon bigger
  like you had it before, with the dropdowns beside it") what it does, in a
  sentence, and its clauses as chips, a row each, a chip touched opening what it can be; "+ then" while it
  has fewer than three; and the range of each of its numbers asked for. The
  symbol and each corner are touched to choose from every symbol, in a grid
  that goes to the bottom of its panel ("remove the top and bottom padding from
  the icon select panel"), with a scroll bar as the list's ("show a scrollbar on
  the icon picker", "same for icon scrollbar") and over it, in its own section, a
  search ("add a search filter text input to the icon picker"): by Mana's names
  for them, by what they show and by the game's terms each suits (GLYPH_NAMES:
  "tower" finds defender's, "scry" an eye; "compile a list of common mtg terms
  (like scry, cycle, etc); if they are not present in the icon keywords already,
  add them to icons which suit them"), ranked as the commanders' search is. A keyboard at
  hand types into it at once; without one it's touched for the page's own, the
  grid kept above that. First is no entry, MDI's cancel ("use mdi cancel for teh
  top  left icon in the icon picker"), whatever's searched for ("it always
  shows, refardless of filter"), which is none: an apt one, gold in the grid
  while none's chosen. Under the symbol is the five-colour button, on glass, those chosen
  lit: touched it opens the pentagon of toggles the table has, half as big
  again, the page dark but for it and the symbol above, which changes as they're
  touched; one touched in its middle, or off it, closes it. At its top right
  delete, the QR code (which starts picking a group:
  each row touched picked, the chosen one to start with, then the code made of
  them) and close.
  These stand over the slots, which are in the middle of their side of the page
  ("center the assignemtn panel in its panel"). The rest shares a left edge of
  its own, left of the slots', the whole of it about the middle ("move the right
  panel contents left a bit, arrange them so they look good", after the user's
  "center the assignment panel in the right panel. move the edit section down half way, aligned horizontally with the
  assignemtt panel. move the icon and description down and over a bit"): the
  symbol and its sentence below the buttons at the top (the symbol half its
  width left of that edge, its sentence wrapped as far from the panel's right as
  the symbol is from its left: "move the icon left half its width, wrap the text
  on the right so it leaves a margin the same gap as the left of the icon"; a
  number, or X, Y or Z, goes down to the word it's of, here as wherever words are
  wrapped: "when wrapping avoid leaving a number at the end of a line"), the clauses from half
  way down to the slots, "then" hanging left of them. More rows than fit there
  begin higher, to the five-colour button at most, then come closer together; a
  row too wide from there begins further left. There's no help text on it
  ("remopve the bottom right help text from the action edit screen"), but, with
  no action yet, how to make one.
  Below it the slots of the part that opened the page ("have two rows: the
  player disk followed by 4 (+) and the deck disk followed by 4 (+)", three of
  each now): its
  player's, kept with their profile, and the deck's they're playing, greyed while
  they play none. The disks are theirs, as on the table ("show the active player,
  not a generic player icon for the player row. Show the active deck not a
  generic deck"): their initials; and their deck's card, or while they play none
  their five-colour button. An empty slot
  touched takes the action chosen, out of any other slot of its row it was in
  ("if the same action is assigned to a second slot on a row, remove it from the
  slot its already in"; it can be in both rows); one with another action in it
  chooses that; and one with the action chosen gives it up. (There were toggles for both on
  the list's rows and on an action's own page: "remove the this player and the
  table buttons from the action editor".) An upright page has no room for two
  columns: the list's over the rest, as tall as the rest leaves it.
  Delete takes two touches, leaves the slots it was in empty, and chooses the
  next action. Giving a player an action turns it on. The library's kept as JSON; a profile's and its decks', by
  their numbers, with the profile. (A part with no profile had its own once:
  those are in the list alone.) (Once each deck had one, a profile one for no deck, and the table
  three: read back, a deck's is its first, a profile's the player's first, and
  the table's are in the list alone.)
- **Sharing actions** ("Individual actions and selected groups of actions can
  generate a QR code for sharing"). The same panel as a profile's, with the code
  alone, and the list's import panel: the code's actions by symbol and name,
  those the library hasn't added to it. A code carries each one's colours (from
  its version 2; an older one's have none). A profile's code carries the actions
  it and all its decks use too, every one (the user's "can the player profile
  encode all their custom actions and all their decks custom actions?"; it was 15
  at most): each once, up to the 48 there can be. Only where a QR code hasn't room
  (MOST_CODE_BYTES) are their names left out, then they themselves. Brought in, they're put in the library where it hasn't the same ones
  already, and the player and each deck have their own again; a code's deck with no action leaves
  a deck already there its own.
- **Sharing profiles** (profile_code.rain, profile_share.rain). A profile
  goes from one Raza to another as a QR code of its bytes (byte mode, no
  text form): "RZ", the format's version (1; 2 with custom deck names, 3 with partners, 4 with
  a custom action each, 5 with four (the fourth none since there have been three), their colours, and as many as there are), then the profile packed a bit
  at a time: its name and initials (their lengths, then their bytes),
  whether the initials were typed, its own options (16 bits: the decks'
  own three and conceding left out), auto-shuffle, how many decks, and
  each deck's commander by its number (14 bits) and its own three options.
  Profiles with custom deck names also carry those names. Unnamed decks
  retain the original compact format when there are no custom names.
  Not what's the session's (enabled, played, the last deck). Each
  commander's number is for good: commanders/numbers.json is every name in
  number order, made by commanders/number_commanders.rain (run after a
  refresh, before build_atlas), which numbers those new to it after the
  rest, in the order Scryfall added them (their earliest printing's
  released_at, then their names), never renumbering one. A code read is
  checked: another program's says "That isn't a Raza code", a newer
  format's "Made by a newer Raza: update this one", one cut short or
  holding what a profile can't "That code is damaged"; a commander
  this Raza hasn't (a newer one) is left out, and once it's imported the
  page's foot says how many were, a few seconds. The profile page's QR
  button (left of the list and close; greyed, and nothing, till the
  profile has initials, a name and a deck), and the list's Import
  Profile, open a panel in the middle of the
  page, over it dimmed: the control slate piped in bronze, three squares
  in a row on it, as big as fit (7 cells at most), with no title or close
  button (a touch off it, or Escape, closes it); the list's has the two
  import squares alone. The left is the profile's code (on
  white filling the square, dark squares each a whole number of pixels, a
  light border four squares round them; made at error correction H (M for a collection whose names exceed H's
  capacity). Its middle, up to 19 squares and about 28% across for small
  codes, is left clear, the
  profile's initials there over a copy icon, saying what a touch does: a
  code from 1 byte to the biggest a profile makes still reads with it
  cleared and dark in it, a test says): touched, its picture (whole, with
  no hole) is put on the
  system's clipboard (PNG and bitmap), the panel closes, and the page's
  middle says "Copied to Clipboard" a moment. The middle is a big camera
  over "Import from Camera": touched, it becomes what the camera sees,
  filling the square, its note on a dark strip along its foot; where
  there are several cameras, which this is at the strip's right ("1/2"),
  and a touch on the square the next (a camera that wouldn't start, or
  went, the next too; with one, it's tried again); once it reads a profile's code, the camera's let go and the
  square shows "Camera:" over the code's commanders' circles, and below
  them the square's foot divided into two regions (no boxes inside the
  square: a gold line across it, and one between them, the square's own
  corners rounding theirs), Add and Replace, a line each (1.05 cells
  tall), in the largest font both lines fit: the word, then the decks it
  adds in green and removes in coral, "Add +2" and "Replace +2 -1" (Add
  greyed, and doing nothing, where it would change nothing: no deck to
  add, nor options or a title of one the profile has to take; a code that
  would change nothing at all isn't offered, the camera's as the
  clipboard's):
  both bring the code's decks, each with its own options, into this
  profile and change nothing else of it (its name, initials and own
  options kept); Add puts them with its own (one it has already taking
  the code's options; none past 48), Replace in place of them (those it
  keeps keeping what's this session's of them). On the list it's "Camera:"
  too, and its foot one region, its words, "Import as New Profile",
  in the largest font they fit, over the profile it makes as the profiles'
  list shows one (its plaque: its initials on the dark, its name etched in
  the steel; greyed with 28 profiles), which makes
  the code a new profile and opens its editor. The right is a big
  clipboard over "Import from Clipboard", greyed, unless the clipboard
  holds a picture of a profile's code (on a profile's page, not one whose
  decks and their options are this profile's already; on the list, not
  one listed: the same name, initials and decks): then "Clipboard:" (on
  the list too) at its top, its
  commanders' circles below (smaller where they'd not fit), outlined in
  gold, and the same buttons. The
  clipboard's read again only as it changes (Window's count of its
  changes), and only while the page is open. A code replacing a profile
  keeps its id and place; a part at it that picked a deck the code hasn't
  goes back to its first. The camera starts on the first there is (2026-12-23,
  the user's "default to the first camera"; it was the back one), at about
  640 by 480 (enough to read a code
  held up to it, and quick to read each frame). One that seems covered for
  1.5 s (nearly all dark, or dim with nothing in it: a tablet's back camera
  flat on the table) gives way to the next, each only once till the camera's
  started again, so with all of them covered it ends on the first, and one
  touched back to is stayed on ("if a camera is seemingly covered, switch
  to the next one. only do this switch once per camera"). Each code it sees is
  outlined, green if it's a profile's, red if not, and its line says what
  it's for ("Hold a Raza profile's [a QR code's icon] up to the camera":
  the word "code" in a note is drawn as the icon where it fits), what's wrong
  with a code seen, "Hold it steadier, or closer" for one seen but
  unreadable, or what's wrong with the camera (none, another program's,
  turned off for Raza in Windows' privacy settings, or Android's for the
  app, gone). On Android the first touch on the camera's square asks for
  its permission, the table going on behind the question; refused, a touch
  asks again, till Android stops asking. What it sees
  is the way up the screen is. A picture copied in another app is seen as
  Raza comes back to the front.
- **Tooltips** (tips.rain). Buttons act as they're touched, so a long press
  on one would already have acted: a finger held still (0.45 s, moving less
  than 0.2 cells) where no button takes it shows which buttons near it have
  help: each within 3 cells is ringed (a box outlined, on the profile
  page), glowing brighter the nearer the finger (the square of how near).
  Moved inside a ring (the smallest, where it's inside several: a chip
  within its life total's), that button's help alone is shown on a dark
  lozenge beside it, turned to face whoever's asking: the player whose part
  the press began in (a profile page's box as its page is; a press in no
  part, as the button's player), on the side away from them, so their
  finger isn't over it, moved onto the screen. Let go, they fade (0.25 s).
  The help's text is the Translation module's (tips.rain's `Help` messages,
  English its source, in ICU MessageFormat): *words* in a bold weight and
  gold; {tap} and {hold} a line's lead, that gesture's icon; and the rest
  in { } the button's own (the layout the lines' button goes to next, the
  life a drum's cross puts back, a confirm's damage, a profile's or a
  deck's name; a name's own stars shown as stars, not bold). Each line too
  wide for the tip (a led one's icon counted) splits in two where its
  halves are most even, a bold run across the split closed and opened
  again, a led line's second half under its words. Every button says
  what it is as it's drawn (the capsule's, the settings', each player's
  colours, options, attacks, life buttons, life, tax, drum, confirm,
  profile and deck buttons and panels; the profile page's list, buttons,
  fields and cards; the QR panel's squares and buttons; the number grid's
  and the keyboard's keys have none), so what's told is what's on the
  screen; an open QR panel's are the only ones. The rounded panel and its
  rim turn with the lettering at every seat angle. Placement accounts for
  all four corners so the whole tip stays on screen. The settings, touched off
  their buttons, close as that finger's let go (not as it touches), unless
  it was held for the tips. Undo, commander tax, a profile's deck and a
  field keep their own long presses. After a reset, below the pill,
  upright, a finger and "Hold anywhere for help" on a dark pill rimmed in
  bronze say the tips are there, until the next touch anywhere (which does
  what it would anyway), then fade (0.4 s).
- **Swapping players** (the user's "Long press on the player icon should
  attach it to the finger, and allow it to be dragged into an adjacent section
  to swap the two players"). A part's profile button, held 0.35 s, comes away
  on the finger half as big again, over everything, its place dimmed. Over
  another part (any, not only those beside it) that part's piping lights and
  its profile button is ringed; let go there, the two players change places,
  each with all that's theirs: life, commander damage dealt and taken, tax,
  poison, colours, options, profile and deck. The parts keep their lines.
  Their icons fly to their new places (0.32 s), their wheels are at once at
  their own lives, and whatever either had open or aimed at them closes. Let
  go anywhere else, or Escape, and the icon flies back. One step of undo, a
  detail in the log. The button's tap is done as it's let go. In a two-headed
  giant's teams the life is the part's, so only the two players' profiles and
  decks change places.
- **Decks.** A seat whose profile has decks has a commander button in the
  five-colour button's place, standing in for it: the deck it plays (the
  one picked, else its first; a profile has no favourite) as its
  commander's avatar circle, framed as a card, at the UI scale (the
  five-colour button's size at its least, kept that much further from the
  profile button and the part's sides as it grows). It opens a panel of the
  profile's decks, as circles in their names' order, as the profile page
  has them too (the one played ringed; one picked, or a manual shuffle
  landing, shows its commander's name by the commander button, outlined, for
  1.6 s, then fading over 0.8 s, while a shuffle landing as part of Restart
  keeps its deck name visible through the starting-player spin and fades it
  in lockstep with the starting player's raised channel markers as the first
  game action lowers them: under it from its left edge where the name fits
  in the part there, else on its right). A deck can optionally pair a second
  commander (`partner`: Partner / Background / Doctor's Companion / Friends
  Forever) from the profile editor's Edit Mode (stored in profile JSON and
  QR v3 codes; not offered for Manual Colours): its colour identity is the
  union of both cards, its default title is "A & B", its card art and
  commander button split left/right with a bronze hairline, its seat shows a
  second commander-damage attack icon beside the first (each badged with its
  commander's mini-avatar pip) and a second Commander Tax button to the left
  of the normal one (main commander left, partner right; where the part has
  no room there, the main's raised beside the wheels till it's clear of the
  part's edge and its corner's buttons, and where there's none at all, the
  partner's is below the normal one, or the odometer's other side), and each
  commander tracks its own independent 21 commander damage (a chip each on a
  victim when both have dealt damage, side by side along the edge of their
  wheels' slot, never over the wheels, all closing up where there are more
  than go round it). The panel also holds the five-colour
  button (its toggles opening as they always do), a shuffle (in bronze,
  dice), and a shuffle toggle (in bronze: shuffle-variant on, as a new
  profile starts, shuffle-disabled off; kept with the profile): the toggle in
  its bottom right slot, the shuffle just left of it and the five-colour
  button left of that, however many decks there are. The toggle on, the
  part's deck is shuffled as Restart's pressed, first: Restart's spin
  begins once every part shuffling then has landed (with none on, at once;
  Restart pressed again meanwhile, it still waits; an undo, a new count or
  a reset calls the wait off with the spin). A deck touched is picked, and the seat
  takes its commander's colour identity; shuffle closes the panel, then
  spins the button as a coin, each deck half a turn about its upright (the
  next deck's face coming round as it passes edge on, its bronze edge,
  0.16 of its radius thick, showing behind it as it turns), through the
  decks enabled for the session (all, where
  none is), the part's colours flicking with it (each deck's colour
  identity, shown only: the game takes the one it lands on's), slowing over
  about two seconds, onto one not played this session, while two or more
  of them haven't been (then any). Where some are selected, how many of all
  its decks (2/9, white, outlined) is at the profile button's lower right as
  it shuffles, and stays till the name of the deck it lands on has faded (the
  user's "show n/k on the bottom right of the profile badge"); a deck picked
  by hand shows none. A profile's editor left with some deck
  that was in play as it was entered no longer in play (taken out, or the
  selection narrowed) starts its shuffle again, none played; more in play
  leaves it as it was.
- **Sessions.** A game starts at a restart and ends at the next one (or
  as Raza closes); each seat's deck is played as its game ends. A session
  is the games played with no gap of two hours or more in the table's use
  (its touches): the first restart after such a gap ends the game that was
  going in the old session, then starts a new one, the decks played
  forgotten. The decks selected are forgotten sooner, at the table's first
  touch after the gap, so those selected for the new session before that
  restart stay selected through it (2026-12-23: forgotten at the restart,
  tonight's went too, and the deck panel and its shuffle had every deck); so a Raza left running overnight, or closed and
  opened the next day, starts one at the next day's first restart, and
  closing and opening Raza within a game night doesn't. The table's last
  use is stored at most a minute late, so a crash loses little of it. Profiles,
  each seat's profile and deck, and the session are kept between runs
  (Defaults' `"profiles"`, JSON).
- **Poison** flies as poison tokens (a green counter with poison's symbol)
  in place of the damage dots, with no number flying off as each lands
  (they're no life lost), and the player's
  count shows as a green counter once they have any (ringed and glowing in
  crimson at 10+, as lethal 21+ commander damage chips are, with 18 to 20
  commander damage ringed in warm amber). It and their
  commander tax (a parchment commander shield with `+tax` in white at its
  lower right on a dark bronze-rimmed lozenge. Its upper-left curve starts
  at the shield's centre and its right end extends to fit the count; as
  strong at `+0` as after it's cast, the user's "dont fade the commander
  tax icon when its at 0"), tapped to add 2 and held 0.45 s to
  step back by 2; or a coral surrender flag when the player has conceded)
  is below their life total, on the change's odometer's row, its `+tax`
  ending just left of the odometer's window (the user's "align the commander
  tax to the left of it", "the tax and odometer should both be below the
  life display"), moving with the odometer as the life gains a digit. The
  poison counter sits on their centre line (the line through their life
  total, straight toward them), just below their life total, or just above
  it where there's no room below, or further out along that line; where the
  line has no room for it (a part dragged thin), off it, the nearest
  place to just below that's clear of the life total; every place clear of
  the attack icons' rows and the corners' buttons too. Energy, experience and
  rad counters (custom actions give them) have badges as the poison's is, each
  with its own symbol and colour, shown while there are any: side by side in
  its place, in rows of fewer where the part's too narrow for them all; one
  touched opens the number grid on its count. Lifelink's life counts up for the attacker as its dots land.
- **Each colour's element** gives the colour of the damage it throws (the
  volley, below): white's sun a pale gold, blue's water blue, black's oil
  black with a cool grey sheen (nothing black's is purple, its glass's light
  ash: the user's "dont use purple for black"), red's fire orange-red, green's wind green, and colourless metal
  a dull gold.
- **Light glows.** Each dot's light goes into a light layer added with
  bloom (Draw's `add_light`).

Empty commander-damage positions are faint (4.5% black). Recorded damage is a chip in the table's materials, not a disc of the attacker's colour (a green one's read as poison): a bronze rim (lethal crimson, 18 to 20 warm amber), inside it a ring of the attacker's colour, and a dark face, the damage in white on it; poison stays a dark pill with its skull. The brightest material reflections soften around the life total and its controls.

## Selecting: the arrow while dragging

A white arrow with a black outline starts just above the pressed attack
button in its player's frame. It curves up from the button, over the table,
and down to the near edge of the chosen victim's life total (not over it:
the number the attacker's checking for lethal stays in sight), or, with the finger over the
dragger's own life total (only there), onto it, the amount asked for by the
number grid as it's let go: plain damage or lifelink subtracts life alone
("Ann paid 5 life", without healing back), poison adds poison counters to
oneself (e.g. *Ichor Rats*), and commander damage (or commander-only) counts
toward 21 from one's own commander (e.g. a stolen commander), appearing as a
tappable commander chip to the right of the change odometer (or elimination
banner when lethal) only once above zero. A soft down-right shadow falls
over everything beneath it, including the table, controls and life counts.
The arrow is drawn after those layers. Its shaft is 80% of an attack button's diameter. Before a victim is selected, its head points along the drag direction, away from the pressed button. It appears immediately on dragging, pointing at the finger until an eligible victim is selected. Its shadow lifts only through the arch, with both ends touching the table. The pending amount, on foil glass, sits just beyond the victim's life total (its nearest edge a little past it, along the way the arrow points: the arrow ends short of the life total, the label past it, neither over it), "10+" past nine (the number grid's to ask; a poison drag's "4+" past
three, its last: the user's "poison should show 4+ for the final drag, not
10+", the grid then opening at 4), facing the victim (in their frame, so the player about to take it reads it), and kept on the screen (near an edge it may overlap the arrowhead). The same label lies over the attack icon the drag began at, facing the attacker, so it's read where the drag started too.
Nothing else is drawn while selecting.

## Confirming: the buttons on release

Let go over a player, a drag doesn't strike at once: where the finger let
go (moved onto the screen if it must be), facing the attacker as their
number grid would (their seat's way up, not turned toward them from where
it was let go: the user's "the damage confirm should draw oriented the
same way the damage picker would be"), the amount shows its attack icon and
value, and the others their numbers alone, so those are bigger and in the
middle of their buttons.
The release amount and the number grid's apply button glow red for damage
and green where they heal (the user's "make the confirm damage color red.
make a confirm heal button color green"); the keypad behind the number grid
glows blue. Each glow is whole out to its outline, fading only past it
(the user's "expand the miasma on the buttons so it doesnt fade before it
reaches the outline").
Alternative amounts glow copper and amber (a poison confirm's all its
toxic green, no amber in it: the user's "The poison confirm shouldnt use
orange, it should just use the poison color"), and the number grid's cancel
glows grey (the user's "make the cancel button color on both panels grey
instead of red", when the confirm had one too).
A pale, moving strand traces each cloud with a coloured halo like the targeting arrow’s.
Four noise layers drift over a luminous midtone that brightens toward the top,
with a soft edge that lets the table show through. Red marks the
release amount and amber the alternatives. Touching an amount
lets its cloud swell and disperse as the volley launches. The damage keypad
sits in one blue cloud, with separate cancel and apply clouds below, grey and red.
Three bands use the perimeter strand around each selected number, red where
the grid deals damage and green where it heals (the user's "make the
selected number highlight red or green based on whether its damage or
healing"). Each has a stable seed, so its outline swells and drifts independently as the selection moves through the picker. The center target is a
circle, the alternatives on either side curved to fit round it (the user's
"make the damage confirm center button circular. make the buttons on either
side be curved to fit"), each hugging the one inside it, in a column no
wider than the circle that narrows as it goes out (the user's sketch):
their curves nearly as round as the circle's however far out (the user's
"give the yellow buttons a little more of a curve": circles about its middle
were too flat), their sides straight, one more and one less, then two more with a + ("8+") and two less with a - ("4-", in the
cross's old place: the user's "Make the cancel button be the next digit down
with a - after it"), their numbers upright, the digits alone in the middle of
the button by their ink, and the + or - small to the right of them (the user's
"center the outer digits and align them correctly, make the + and - small to
the right"; turned along the curve, they looked askew). The +
and the - open the number grid at their amount, for a larger or a smaller one.
No amount below 1 is offered, so from 2 there's no -, and from 1 nothing
below.
The arrow stays aimed at the victim. A button touched strikes with its
damage (a step to undo); a touch anywhere else calls it off and does
nothing more. Left untouched for 2 s (5 s, then 3, until the user's "bring the
autoconfirm duration down to 2 seconds"), it automatically picks the main release
amount, the circle's rim lighting up from its top, as the dragger sees it,
clockwise, all the way round by then (the user's "light up the rim of the main
circle button"): a comet, its tail thick for 45 degrees behind its head,
sharpening very gradually into a line about a pixel wide, pure white, that goes
back to a point at the top and gives off a soft glow (the user's "the thick tail
after the head should only be 45 degrees of the circle; the back of the tail
should only be around a single pixel of super bright, with glow being emitted
from it"). The line stays lit until the end, however far on the head is ("the
back should stay lit"). Only the line's own pixels are white: a white glow close
in made it look five wide;
its head a drop, round in front and drawn out behind, with a thin flickering
glint, shedding sparks that drift off the rim and twinkle out (the user's "the
trail should taper to a point at its start. the core line you've drawn should
be brighter, and emit glow around it. the head should be larger and taper, and
be sparklier"; it was a line a pixel across with a small head). The head's
measured the short way round, so it's whole as it crosses the top. It lights
the glass too: the head is a lamp to
the confirm's buttons (backlit_glass.rain's `lamp`), lighting the glass behind
it and the edges that face it, so the curved buttons' rims brighten as it
passes them. The circle's attack icon is lit too (the user's "light it like the
table ones are, but also light it from the direction of the head"): backlit as
the attacker's own is while its arrow's drawn (TOUCH_LIGHT), and by the head,
white on the bevels that face it, those turned from it in shade. It casts no
shadow there (the user's "get rid of the shadow", "in the damage circle only"):
the table's icons keep theirs. In the last second the circle swells gently.

The buttons step in glow and aurora from the circle (with a soft contact
shadow) out through the curved ones, whose numbers are drawn from fonts twice
their size, so they're smooth at any seat's angle, their `+` and `−` tinted. A
plain damage's sword is drawn half as big again as the other symbols, which
have a badge to fill them out (the user's "make the sword bigger"), and the
circle grows to fit it beside two digits. They open one ring
after another from under the circle, each number showing only as its glass
comes to rest (sliding, the outer ones crossed the inner's). A finger held
anywhere, or a tip showing, holds the countdown, its light a little dimmer and its sparks fewer meanwhile,
but never the opening: a drag let go while another finger rested on the table
had opened a confirm that was never drawn, though it could be touched. A
pressed button swells and brightens over 80 ms, and goes back as gently. Called
off, the buttons fold back under the circle in 130 ms, the opening backward
(but for + and -, where the number grid takes their place at once).

Struck, by a touch or by the time running out, the button goes in a puff of
its colour, the circle's with its rim spreading, and the rim's light gathers to
where the arrow meets it and runs back along the arrow to the attacker's icon,
the arrow burning away behind it like a fuse, with a flash there just before
the volley's bolts fly (VOLLEY_GATHER) and carry the damage to the target. It
runs to the attacker, not the target, as the circle is at the target already.
While it's open something's under way, so undo waits. A
drag past the life total still opens the number grid instead.

To look at all this, a debug build's Shift, held as a drag's let go, makes its
confirm loop (the user's "if i hold shift while i release the attack, let the
damage confirm show and play the animation on a loop, but dont commit the
damage"): it opens, counts down, is struck, burns along its arrow, and 0.6 s
after opens again. It deals nothing, flies no bolts, makes no sound as it's
struck and leaves no step to undo; its buttons touched, + and - too, only show
how they're struck. A touch off them, a touch between its turns, or Escape ends
it.

## The attack: the volley on release

A player out (no life, 10 poison, 21 commander damage from one, or
conceded) has their part greyed and their life total in muted pewter, with a dark plate below the digits,
centred under them, across the change's odometer and the tax's place (the
user's "draw the death message across the top of the tax and odometer,
centered below the life total"), over all that's round the life.
The plate starts with a flag, commander emblem, poison skull, or life heart.
The crimson rim and text turn together to face the player. It gives the cause: "No life
left", "12 poison counters", "21 commander damage" over "from Atraxa" (the
attacker's commander, or their seat's name), or "Conceded". It's worked out
from the game, so it stays for as long as they're out, and goes with Undo
or a restart.

The game changes as the damage is confirmed (so undo is simple); what's shown counts down as
the attack lands (life, and a commander damage attack's chip). Undo,
or a new game, calls attacks off. Damage's attack looks the same as commander
damage's, and every colour's the same but for its orbs' colours.

An attack is drawn as mana is drawn into a spell in MTG Arena (the user's
reference: its lands' orbs swinging up and streaking into the card cast,
all at once).

Every time below is half the speed the attack first had (the user's
choice, 2026-11-30: the orbs, their sparkles, the flare, the recoil and the
coin all take twice as long, along the same paths).

- **Orbs of ones, fives and tens.** An attack's points are grouped: its
  ones as small orbs, then a five as a larger orb, then its tens as larger
  still (27: two small, a five, two tens), so a big attack is a few heavy
  orbs, not a stream (a five's orb 1.45 times a one's, a ten's 1.9). Each
  is a bright core with a coloured aura and a soft shadow, its colour each
  of the attacker's colours in turn (WUBRG; colourless's own for none).
  Poison's are a token a point (the counters it gives, counted).
- **Gathering and the wind-up.** The orbs swell at the attacker's damage
  icon (damage's or commander damage's) for 0.44 s, then leave one a
  little after another (all within 0.36 s), each swinging back past the
  icon and out to its own side (fanned across them), then sweeping in on a
  wide curve bowed out on that side, onto the victim's life total from its
  own angle (bolt_path's cubic). Each eases out slowly and streaks in.
- **Ribbons and sparkles.** Each orb trails a long ribbon of its light,
  most of its path at full speed, narrowing and fading behind it (drawn
  into the light layer too, for the bloom), and sheds ten sparkles where it
  passes, which drift out and fade over a second.
- **Landing at once.** Every orb arrives together, 1.54 s after the
  attack's made. A brief flash marks contact on the digits. The incoming
  bronze lip lights up and sparks fan outward for 0.32 s, stronger for
  more points. The life shown drops by the whole attack and the wheels
  roll to it. A combat attack also increases the commander damage chip.
  The wheels recoil inside their fixed opening and settle on a damped
  spring. One coin flies from the slot edge the way the hits were going,
  its whole flight, bouncing off the display's edges where it meets them
  (the user's "make the damage coin bounce off the screen edge"): "-27",
  white on black with a brushed silver edge, as wide as its number needs,
  a dark miasma about its black face (wisps of smoke over a dim ashen
  light, drifting round it). A lifelink coin turns back to its attacker,
  flipping to its white "+27" (showing its edge as it turns), its miasma
  fading to a light glow as it does (the user's "a dark miasma when its
  black, and light glow when its white"). The coin's out and faded 2.7 s after it
  lands, and the volley's gone with it.

The life spinner has two bronze pointers level with its reading row and a fine bronze line
at that height across the gap between the digits and the change drum. Digits
fade toward the ends of the cylinder while the player tint stays visible.

## The controls

The pill in the middle, across the screen, its buttons 1.2 cells apart:
from the left, undo and redo, the players in the middle, a new game, and the
system's (settings and quitting) at the right end, as a power button. Its
edge is raised bronze piping (0.06 cells), a round bead lit from the top
left with a highlight along it, casting a soft shadow down and to the right. The text is Crimson Pro.
Each of its buttons' icons gives a slight warm glow, bloomed from its own
shape (the light added sharp over the icon and blurred round it, as the
volleys' is: the user's "make the icon shape emit the glow", not a light
shining down on it, nor the blur of a halo drawn round it, "the glowing
icons just look blurry"; made once onto a kept canvas, and again only as
undo's or redo's state or the screen changes), very slight where it can't be pressed (undo or redo with nothing to
take back or do again: the user's "add slight glow to the buttons in the
control panel ... (and very slight when disabled)").

A new game (the restart button) keeps each seat's colours and attacks, puts
every player back to the format's starting life with no damage, and chooses a
random starting player by spinning anticlockwise round the parts. Holding the
restart button (0.45 s) opens a format presets menu (`Commander`, `Classic`,
`Oathbreaker`, `Brawl`, `Two-Headed Giant · 30`, `Two-Headed Giant · 40`),
applying each preset's rules (starting life 40 / 25–30 / 20 / 30 / 40, 15
poison lethal and 2 teams for Two-Headed Giant, hiding commander damage chips
and actions in Brawl, Oathbreaker, Classic and 2HG · 30, and hiding commander
tax in Classic and 2HG · 30). In `Two-Headed Giant · 40`, each team seat also
shows a second profile and deck avatar stacked directly above the primary pair
(using profile slots 2 and 3) so both teammates can sit, choose or shuffle their
own decks, combine their decks' colour identities on the team surface, and track
both teammates' commanders and commander taxes side-by-side. Two-Headed
Giant's two teams are locked: the players' button shows its count faint, a
padlock under it, and does nothing, in the pill or through the settings (the
user's "for presets which have set player counts, lock the player count
widget"); another format's game unlocks it. At the start of a new session a short press
plays Commander; within a session it repeats the last format played, showing a
small subicon in the restart button's colour tucked clear of its lower-right
corner (with no backing circle) whenever a non-Commander preset will be
repeated. On launch the splash screen's footer randomly picks between the
button-tips hint and the hold-Restart format hint. The spin itself uses
`seat_light_shade` and
`seat_bump_shade` over the kept surface, so the surfaces aren't redrawn: the
bronze in the channels surrounding the part, never the screen's edge, lit up,
a bright warm light projecting from beneath the table through the gaps of each
seat's life spinner and +- odometer as the light sweeps past during random
selection (and glowing steadily through the winner's life spinner and +-
odometer gaps while the first player is shown),
the whole of that part alone illuminated, and a directional sun rising at its
clockwise edge, arcing overhead, and setting over its anticlockwise edge along
the spin vector so each material's relief actuates from one side to the other
across the whole background — or a broad solar shine flashes across smooth
white marble; sunken bevelled cracks in satin-honed flat red stone warmed by
golden solar spill; watery ripples on blue and black; corroded holes eaten into
flat artifact metal; green's flat-terraced, pixel-registered forest heightmap
and leaf-gloss mask — waxy shine on leaves, matte moss and twigs/branches —
casting directional leaf, twig and crevice shadows across `layered_forest`'s
layers; and gold's undulations and mineral grain, with two-colour hybrids
blending both halves): one part after another, starting at a measured pace
(0.13 s a step) and slowing steadily under friction (to a third of a second)
before entering the chosen part, 3 to 5 s in all; then, keeping the pace it
entered at and slowing under the same friction, going back and forth across
it, off its anticlockwise and clockwise channels in turn, twice each (which
flash warm ivory-gold on impact), and coming to rest overhead 3 s after it
entered, before fading very slowly back to normal (7 s). As the light
enters that last part, its two channels rise out of their grooves into
bronze piping (0.6 s, eased): the insert on each channel's floor widens
into a round bead filling it, its sides sloping more as it rises, lit where
they face the light, a glint along its crest, a soft shadow on the surface
beside it. The piping stays after the light's gone, until a game action is
taken (anything Undo would undo: damage, a life changed, a colour, the
tax), then sinks back into the grooves; raised and still, the frames idle
as at rest. Undo, a reset or a new player count calls the spin off.

The settings' channel has a brightness slider between Reset and Quit in
landscape (and along the lower right row in portrait), as the count runner is: a narrow bronze-lined groove in
the steel, and a round domed bronze knob riding in it with a sun engraved
on it (dimmest at its left, full at its right). Touched, or dragged, it dims everything drawn toward black,
from full down to 30%; it's kept between runs, as the motion is, and isn't
undone. Each slider's groove is filled in warm bronze from its low end to
its knob, and while a finger's on it its value shows on a small dark pill
below its knob ("75%", "1.25×"), drawn over the table once the channel is
(drawn in the channel it'd be cut to it).

Its left side mirrors it with the widgets' scale slider, between the
screen's left edge and the motion's buttons in landscape (and along the
lower left row in portrait), its knob engraved with
resizing's arrows: from the size they were first drawn at (its left end,
the least) to 1.75 times it (its right), in steps of 0.05. It sizes each
player's widgets: their attack icons (and how far they stand from their
life total, and the room they need from the channels), their life
shortcuts, their colour toggles and options panel as they open (and the
profile and deck panels), and what's round their life total (commander
damage's chips, poison and tax); not their life totals, nor the number
grid and the confirm buttons, nor the folded buttons (the five-colour,
options, profile and commander buttons), which keep their size and place. Raza starts halfway along the slider (50%, 1.375) until a scale is
chosen. While it's held, the players' widgets (and their life
totals and what's round them, as the closed table shows them) fade in over
the opened table's halves, at the scale it gives, so it can be seen as
it's chosen (0.2 s), and fade out again once it's let go. It's kept
between runs (`"widget_scale"`), and isn't undone. Each step's fonts are made once as it's
reached, and the toggles' and chips' places again.

The info button, an i, stands right of the brightness slider in landscape, and
under Quit at the lower right row's end in portrait (as the sound's is under
the motion's at the left): touched, it opens the credits, a panel in the middle of
the screen over everything, the table dimmed under it: the channel's
light brushed steel, piped round in a lit bronze tube. On its left, a
large Raza in the gold of three colours or more (its undulations and
moving reflections, none of its colours' light), bevelled, over a soft
shadow, and "by Iain King" etched in the steel below it; on its right the
credits, each "what: whose" (symbols, type, icons, font rendering), etched;
and along its foot, the width of it below a fine etched rule, that Magic's
symbols are Wizards of the Coast's and Raza unofficial. Where the two
sides wouldn't fit beside each other, the credits go below the name. A
touch anywhere, or Escape, closes it, and does nothing else. (The tips'
hint, "Hold on empty space anywhere for button tips", isn't on it: it's at
the splash's foot, the user's "Remove the help tip from the credits page.
Add it to the bottom of the splash screen, in a subtle color".)

Under the version, on Windows, a published copy (one with atlas.pack beside
it) has a domed bronze button (2026-12-03, the user's "on the info page,
add an Install button, that installs into an appdata folder, adds a start
menu shortcut and a desktop shortcut. If installed, change it to a Check
for Update... button, that checks the github for a new release and
installs it if it finds one"; install.rain). A touch on it is the button's,
not the panel's close. Install copies the program, atlas.pack and its
notices into %LOCALAPPDATA%\Programs\Raza (Windows' own place for a program
installed for its user alone, no administrator), with a shortcut to it on
the Start menu and the desktop (Raza.exe copied last, so an install that
stops partway isn't taken for one, and Raza.version written beside it).
A shortcut Windows won't make doesn't fail the install (2026-12-04, the
user's "install fails when it cant write shortcuts, but then becomes Check
For Updates on the next launch": the files were there, so the next start
took it as installed): each is tried, and "Installed, but no shortcut on
the desktop's (0x80070005)", say, stays under the button till it's touched.
The install's folder is opened in Explorer as Raza quits (2026-12-04, the
user's "on install, also open explorer to the install folder", then "dont
swap to it, but it should be open when the user closes raza"): opened at
once, it would come over the table.
It's then Check for Update..., which asks GitHub for its releases
(tools/github_release.rain's) and takes the newest with a zip (not a draft
or a prerelease: an Android APK may be published alone) and, where it's a
later version than the installed one's (its Raza.version, whichever copy's
asking), downloads its zip into the install's update\ folder
(the button filling with its share, "Downloading 45%"), unzips it into
update\next\, and starts that new Raza with -finish_update and
-finish_after (this one's process): this one quits, and the new one waits
for it to end, makes the install its release (its files copied over the
install's, what it doesn't ship deleted, its version written; where it
can't be made so in 30 s, another Raza holding its files, left as it
was), starts the installed Raza either way, so an update never leaves
none running, and ends; that one deletes update\. Raza.exe goes into an
install whole (copied beside it, then put in its place), so one cut off
as Raza closes isn't taken for an install. The work's
reports reach the frames whether the window's in front or not, so an
update goes on while another window is. The new
version finishes, so a bug in finishing is mended by publishing, and a
release that changes what it ships installs as it should (the user's
choice, 1655, once every release has the updater): -finish_update is a
promise each keeps, which a test holds. Nothing newer, the button's "Up
to Date", greyed, taking no touch, with "Version 0.1.9 is the latest"
under it, for the rest of the run (the user's "after checking for an
update, if there isnt one, change the button to be disabled, with an apt
message"); "Couldn't install" or "Couldn't update", with why under it,
shows for 6 s, then the button's itself again. The work is a thread's, the frames going on.

On a Mac (2026-12-04, the user's "make the mac version of raza install and
update", then "install on mac is probably not a thing"), a published app
(Raza.app, atlas.pack in its Contents/Resources) has the button too, but
only as Check for Update...: a Mac's app is installed by being moved where
it's kept, Applications. It takes the newest release with a Mac's zip,
Raza-<version>-macos.zip (Windows' takes any other zip), and where that's
later than the running app's version, downloads it into Raza's own folder
in the user's caches (~/Library/Caches/Raza/update), unzips it there with
ditto (which keeps the program executable and the app's signature whole),
and starts the new Raza.app through Launch Services (open) with
-finish_update (the running app's place) and -finish_after; this one quits,
and the new one waits for it to end, moves the running app aside
(update/old.app) and itself into its place (putting the old back if that
fails), starts the app there, and ends; that one deletes update/.

On Windows an update never stops at the last one's folder (2026-12-22, the
user's tablet: "can't clear C:\Users\..." at every try): the files of another
Raza that's open are moved into update\old\ by an update, but Windows won't
delete them till it's closed. One that can't be deleted is left, and the next
goes in update2\ (to update9\), all of them deleted by the first Raza started
that can. That tidying, once a second for 30 at most as Raza starts, never
keeps the button waiting ("the update button wouldnt work when first shown"):
touched meanwhile, its work begins as soon as the try going on ends. A failure's
note says what to do, or its reason first, as it's cut to its column.

The orientation's button, a place left of the lines' (right of the motion's),
goes round auto,
landscape and portrait, showing which (a screen turning; a tablet, on its
side or upright), kept between runs. Auto draws as the window is, the
display turning as the tablet's held (Window's keep_orientation(.ANY)).
Landscape or portrait asks the display to keep to it (keep_orientation:
Windows then keeps a tablet turned on its side as it was, and turns one
held the other way); where its window is still the other way about
(Linux's desktops, which turn a display only by their own settings, or
Windows refusing), it draws the table that way into a canvas of its own
and turns that onto the window a quarter turn clockwise (the Turn shader),
the fingers turned back with it.

A line between parts is dragged by its end along the screen's edge. A
second finger on a line while one's dragged turns every line together about
the screen's centre, by as much as the two fingers' middle goes round it, so
each player's part moves round the table with them; a turn that would crowd
an attack button against a line stops where it is. Widgets so large that the
count's own standard lines crowd the buttons don't hold the lines still:
they move wherever that leaves the buttons no more crowded than those do (or
than they are). An end dragged past the one on either side of it stops just
short of that one. Lifting either finger ends it, as does the profile page
opening, which lets go every drag, line and number grid held under it. Each count keeps its lines for a landscape screen and its own for a
portrait one, so turning the tablet over to the other and back finds them as
they were.

The lines lie angled (a pie: each from the centre, every life total with
the same margins, equal_splits') or square (a grid, square_splits'): a
spine across the middle between the lines on two opposite sides (the short
sides' middles), and the parts in two rows along the long sides, each row
split by lines straight in from its side to the spine, every channel at
right angles. Two players have the halves; three, two over one; four, two
and two; five, two over three (as angled has two at the top); six, three
and three. In portrait three's and four's rows are columns; five's and
six's stay rows, so the pill lies in the spine. A grid's lines are numbered
from where angled's are, so each player's part stays where it was; each
part faces the long side it's along, its life total where it has most
room, as angled's (slid along a column the pill reaches into, clear of it), its
attack row kept inside it. A grid's line is dragged along its own side,
straight in still, never round a corner; dragged across the spine, it goes
to the other row (two over three becomes three over two, then four over
one, a row with none), the parts round the table each a player's as they
were in order. A spine's end, dragged, tilts the spine. A two-finger turn
makes them angled. A grid's channels are each its own line's: a targeted
part lights both its lines' and its stretch of the spine.

The lines' button, a place left of undo, shows the lines as they lie (the
screen's outline, each line, small; in gold when moved by hand) and goes
between its two styles, the pie and the grid; lines moved by hand go to
the other style's, and aren't kept to come back round to: undo brings them
back (the user's "Remove the current layout from the layout cycle: the
layout cycle just goes through its two settings (and is undoable)"). Each tap
lays every count's lines in the style, both ways round, and is a step undo
takes back (the style then as the lines it brings back are). The style's
kept between runs; Reset keeps it, laying its lines. A screen small to the
eye (a phone's) starts with the grid, as its angled lines leave four
players' side parts too thin for their totals (the user's "phone should
default to the orthogonal layout"); the tablet with the pie.

A short tap on Undo goes back on release. Holding for 0.45 seconds shows the latest action above the pill, and releasing it dismisses the preview. Redo is the same (2026-12-02, the user's "make long press on redo work"): a tap goes forward on release; held 0.45 s, it shows what it would redo, and releasing it dismisses the preview.

Undo goes back a step, and redo forward: damage dealt, a player's change
to their life by their wheels (every turn they make till their change's
wheel resets, one step: the user's "the point where the +- resets after the
player manually set the life is the undo point"),
a player's colours (their taps one after another, while their toggles stay
open, one step), a line dragged or the lines turned, a new count, a new game and a reset (the
colours, the players off the table and the lines it forgot), a profile
chosen at a seat or a deck picked. Each step keeps
the game and every count's lines (the screen's way round's: a step's lines
come back only on a screen the same way round as it was; the lines'
button's and a reset's keep both ways round's), and a new count's, a
reset's, a profile's and a deck's who sat where (by profile, so a profile
deleted since is seated nowhere): undone, each seat's profile and deck
are as they were with its options and colours. A deck's options changed on
the profile page aren't a step, and stay changed whichever step is gone to.
A step someone makes while a line's dragged keeps the lines from before the
drag, which is a step of its own as it's let go. Undoing or redoing calls
off every shuffle going, and the spin. A new count moves each
player's profile and deck with them, as it moves their life, damage and
colours. The motion's a setting, and isn't undone. Control+Z and
Control+Y (Control+Shift+Z) undo and redo the table, but not while the
profile page is open, whose fields take them for their own. The game is kept between runs, each player's
attacks a bit each of Action's values, in a u16 (a game kept when they
were a byte is read as it was, from_bytes').
The steps last while Raza runs.

The log (log.rain; the user's "add a log of all events ... keep log for
session, not just for game ... put clear splits on game restart ... log
player and decks if apt ... shuffles etc", "dont clear the log on
session either: put session markers in it too. have some large but
reasonable maximum log size and loop in it", "the session line should only
be inserted when Raza is ran", "on game start list all the players and their
deck/colors. If they change their colors after game start, fold it into the
game start entry", "the log should use icons and symbols whenever possible",
"use the 5 color mana symbol like its drawn on the table, with the chosen
colors lit. if they are using a deck, use the small circle deck image and
the deck naem"): every gameplay action is a line in it (life, damage,
commander damage, poison, the other counters, custom actions (said in full:
"Ann · Drain: all opponents lose 3 life, then you gain that much life"), tax,
immortal, concede/rejoin, options, shuffles,
player count, seating/unseating, picking a deck or switching to Manual
Colours, starting a new game or resetting, the starting-player spin's
winner, eliminations at 0 life / 21 commander / 10 poison, comebacks from
lethal, game wins when one player remains, and a deleted deck's silent
replacement; divider line drags and table layout switches stay undoable
without logging, and auto-shuffle toggles, settings/preferences and profile
editor / QR actions are not logged), drawn with inline icons and symbols
from the table wherever possible — each attack's backlit glass symbol
(sword, commander shield with sword/first-strike/lifelink badges, poison
skull; with the attacking deck's circular portrait on commander damage),
jade and coral hearts for life gains and losses, the amber shield for
commander tax (`+0 → +2`), the gold crest for immortal, coral/jade flags for
concede and rejoin, dice for shuffles, the options symbol, the person icon for
player count and seating, the starting-player badge, the elimination skull,
the winner's trophy, the five-colour mana symbol with chosen colours lit
for colour identities (and colour changes, before `→` after), and the small
circular deck portrait in its card frame with the deck's name
(`deck_title`) wherever a deck is named. Players are shown as their
profile's initials normally and their full name when Details is on, else P
and their seat's number (P1, P2: the user's "use P1 P2 P3 etc if no profile
is being used", "Players in the log should just be initials unless Details
is on"); a shuffle that lands on the deck already played is a line too,
`(again)`. Each undo and redo is a line of its own, led by its undo or redo
arrow icon (undoing an action also marks any consequence notes it caused,
such as an elimination or win, as undone).
The log's button in the settings' tray closes the settings tray first and
then opens the log once the tray has shut (`log_pending`). Styled like the
player profile page, it floats over the dimmed table on dark brushed slate
with a warm top-middle light, cool corner shadows and the bronze piping
tube round it; its title bar is deepened under a warm bronze rule, with the
scroll icon and "Log" on the left and, on the right, domed bronze-rimmed
controls: the collapse button (a bulleted list icon, lit gold when
collapsed), a "Details" switch (off as it starts) and a close button (`×`)
in the top right corner. Every entry row starts with its date and time
("4 Dec 22:09", or with seconds "4 Dec 22:09:11" in Details view) and what
was done, the newest at the foot. Off, the details fold out of existence:
every undo and redo is left out, and so is every step they undid, so it
reads as what stands, and so are a new player count, a profile seated or
got up and a change of colours ("changing player count is detailed",
"seating and unseating players is detailed"); on, every line, undos and
redos led by their arrow icons, each step undone dimmed (icons and text
together) and struck through. A session means the same thing here as in
profiles: a new session begins only when a new game starts (Restart or
Reset) after a gap of more than two hours (`SESSION_GAP`) since the last
activity — actions taken after a gap without starting a new game stay in the
same session. Each session splits from its first line by its day and time
("Session · Friday 4 December, 22:00") in `fonts.credits` between doubled
bronze rules; each game in it splits on one row in `fonts.small` with its
timestamp on the left, a bronze rule to "Game N" (or "Game N (table reset)",
aligned with the entry column below), another bronze rule, and all of the
game's players' initials and deck or five-colour icons (the five-colour
symbol's extra contrast is for the log only) on the right — followed by a
single timestamped players entry listing all players for the game on one row
with their deck portraits and deck names or five-colour symbols (colour
changes during the game folding into both till the next game begins). The
collapse button folds it to the sessions' splits alone; one touched opens it all again, scrolled to
that session ("put a collapse button in the title bar..."). Dragged, its
lines scroll, or by the mouse's wheel ("let the mouse scroll wheel scroll things
if there is a mouse": the actions' list and symbols, the profile page's decks
and this, WHEEL_STEP a notch, smoothly; a touchpad's fingers too; the life
wheels aren't turned by it); the close button, a touch outside it, or Escape closes it (and
the settings tray if open). It's never cleared: it's a ring of the last 5000
lines (LOG_MOST, some dozens of games), each new line in the oldest's place
once it's full, stored (Defaults' `"log"`, as text with inline tokens, a
line each) at most every 10 seconds it's changed, and as Raza's left or
another app's gone to (the system may end it there). A deck's picture is
stored by its commander's number, for good (numbers.json's, as a profile's
code has it), not its place in the catalog, which a new one's commanders
move; one the catalog hasn't is left out.

The players' button: touched, the count runner grows out of the pill's
middle, up and down (0.11 s), the rest of the pill and its buttons staying as
they are: a long upright groove, fixed, as long as the count bar's whole
travel, joined to the pill with rounded corners. In it, the count bar, which
the players' button stretches into, each count's ring of people engraved on
it, slides with the finger, small pointers either side of the runner marking
the count at the button; let go, that count's the game's, the same if it
didn't move, and the runner goes back into the pill. Locked in a format that
sets the count (A new game, above).

The pill is cut into the parts' surface as the channels between them are: a
recess with a solid floor of its own (not see-through), its walls the
channels' cosine bowl going down from the surface to it, each shaded where
it faces away from the light at the top left and warmly lit where it faces
it. Drawn by a shader of its own (`recess_shade`) from its shape's distance.

The power button splits the table along its horizontal seam, as the
players' button splits it along the upright one: the halves above and below
slide apart (0.16 s), out from under the pill, each walled where it's cut,
the upper one's shadow falling into the channel; the pill stays where it
is, its buttons as they are (the count slider seen through the players'
button), lying on the halves and over the channel with a soft shadow of its
own (drawn apart, over the table drawn without it). In the steel channel that opens, each
on a chip of the pill's floor: in landscape, the lines' button left of
undo, the orientation's button left of it, the motion button left of that
(cycling pause, ▶ slow, ▶▶ medium, ▶▶▶ fast, three pips under it for how
fast), the widgets' scale slider left of that and the sound's button at the
far left (as Quit's at the far right), and right of the menu button the
log's button (a scroll), Reset, the brightness slider, the info button and
Quit (the user's "put its icon left of restart ... you'll need to move
restart over a bit"); in portrait, a taller
two-row channel with the motion button, the orientation's button and the
lines' button above the sound's button and the widgets' scale slider on
the left, and the log's button, Reset and Quit above the brightness slider
and the info button on the right (the user's "move the layout button between the orientation
button and the control panel. move reset and the brightness slider left").
On a portrait screen too narrow for those rows beside the pill (a phone's,
its cell zoomed: narrow_settings), the channel is taller still and its rows
lie clear of the pill, across the width: the motion's, the orientation's and
the lines' buttons, then the log's button, Reset and Quit, above it, three
each side of the count runner's column; the sound's button and the scale
slider, then the brightness slider and the info button, below it (the user's "settings tray
isnt working in portrait mode": on the phone its ends were off the screen).
In landscape the channel's ends, Sound's and Quit's buttons, keep
QUIT_MARGIN in from what the system covers of the screen's sides (Window's
uncovered: a phone's camera cutout, on its side in landscape), not from
the screen's edges (the user's "its because my phone camera is righton the
icon").
Every button's dome, each slider's knob and the pill cast a soft drop
shadow on the steel, down and right, away from the light, as the tray
opens (the user's "when the settings tray is open, have all the widgets and
the control panel cast a drop shadow"). In landscape the info button is as
far right of the brightness bar's end as Reset is left of its other end, half
a place from each (the user's "in landscape, make the i button the same
distance from the brightness slider as the reset button is from the
brightness slider"), Quit's own distance from it at the least.

The pill's players' button pressed while the tray's open closes it, and the
count column opens only once it's closed, if that finger's still down, from
where it pressed; let go sooner, nothing more (the user's "if the user
touched the player count to close the settings tray, dont activate the
player count tray unless they are still holding it when the settings tray
close animation has finihsed").

The sound's button turns the sound on and off (a speaker, struck through
when off), kept between runs and on until it's turned off (the user's "use
the X sfx. delete the c and g sfx. The setting button should just be an
on/off toggle, default to on"). The sounds are embedded 48 kHz PCM, the
guildhall table's (sound_recipes.rain's recipes, mixed by sound_mix.rain;
named for X no longer, the only set left: the user's "rename the _x
stuff"). Short dry oak, slate, sleeve and bronze
sounds mark touches. Repeated notches are gated per seat, with three
rotating grains for frequent taps. A volley sweeps from its attack icon
to the defender. Hits of 1–3, 4–7, 8–14 and 15 or more points have
different bodies. Two-colour hits sound each colour once. Poison hits put the
hiss ahead of a lighter contact sound. On lethal poison the stone collapse
follows 140 ms later. Steel, venom and lifelink accents identify the attack;
sun, water, oil, fire, wind and brass follow the attacker's colours.
Lifelink travels home at the turn and resolves on the life gain. Life,
commander and poison eliminations have distinct endings. The 48 kHz WAVs
are made by the normal sound bake, with short dry cues in mono and
larger events in stereo sharing the same filtered stone-room reflections.

The table is quiet between actions. Typing and drum detents last 45–61 ms
and peak near −20 to −21 dBFS. Three pre-rendered variations of each, with
up to 2.3% playback-rate variation, keep long runs from rattling at a
single pitch. A 38 ms gate is local to each player's drum. A damage
impact steps from a 180 Hz, 240 ms knock at −7 dBFS to a 114 Hz, 780 ms
crash at −1.5 dBFS before mixing. Room reflections start at 14 ms and
are filtered between 180 Hz and 3.6 kHz. Input takes place close to the
listener. Major impacts get more of that same room. The 24-voice mixer
reserves headroom for simultaneous layers. Playback reads the embedded
PCM. The explicit developer bake and tests run the synthesis.

An attack's sound follows the pace of its gesture: a pickup, a target
latch, a flight and an impact.

Arena gives planeswalkers their own voices. On Raza's shared tablet,
short elemental sounds give the attacker an identity while leaving
conversation audible. [Arena developer diary](https://magic.wizards.com/en/news/mtg-arena/dev-diary-creating-arena-powered-cube)

The pitch and weight tell the table how much damage landed, and a
separate colour accent identifies the source.

The damage confirm opens with a soft synth chime. A sustained synth note
follows the running fuse, panned toward the defender, gently rising in
pitch and level. Several running fuses share the level. A held fuse fades
to silence until the countdown moves again. Cancelling gives a short
downward tone, and a confirmed attack passes straight to the volley sounds.

What the table does cues a sound, panned toward where on the table it
happened: a volley's flight and landing, louder the more it does; a
player out; each step of the restart's spin, its bounces and its landing;
a wheel's notches and a life shortcut (up or down); undo and redo; the
table splitting open (the settings, the count); mana colours, concede and
immortality, divider snaps, sliders, deck shuffles, the profile editor's
actions, QR scans and help tips; a button. Played live only: not
Record's overlay or a replay. Audio's device is held while the frames run
(main's with); with none, it's silent. The players' button,
pressed while the settings are open, closes them and takes the count, as
it does with them shut (unless something else is under way: then they
stay). Quit's chip is tinted
crimson; Reset's is as the others are, its icon in their ink, its circle
and dot centred in the button (as every icon is centred: by its square,
where its designer centred it, not by what's drawn; the arrow's tail
reaches further out than the circle does).
The menu button, touched again, closes the table,
as a tap anywhere else, or Escape, does.

## Checking it

The repository: `src/` the code (and `src/icons/`, what the icons tool
writes), `fonts/` and `textures/` the art it carries; `rain src/raza.rain`
builds a dev build into `build/` (ignored by git), and `rain -publish
src/raza.rain` the tablet's into `release/`: `Raza.exe`, `atlas.pack` (the
commanders' art), `notices/` and `Raza.rain_published` (its version and its
code's hash), so the folder copied anywhere runs. Only `Raza.rain_published` is
tracked; the rest goes to a GitHub release for each version, zipped
(`v0.1.7` on: atlas.pack's near GitHub's 100 MB limit for a file in the
repository, and a release's files may be 2 GiB each), made by publishing
itself (tools/github_release.rain, the `after_publish` hook: the user's
"make publishing create the github release automatically"), its tag on the
code as it was when the build began (tools/published_code.rain). `rain
-release` builds the same code into rain's build folder, leaving `release/`
be, for measuring it (`-profile -release`). The version, `0.1.0`, is the
declaration's, shown on the credits; publishing other code under it is an
error until `rain -bump:patch src/raza.rain` (or minor, or major) raises it.

`Raza.exe -snapshot:folder` draws each count of players (`raza_2.png` to
`raza_6.png`, a drag's arrow in each; `raza_2_shortcuts.png` to
`raza_6_shortcuts.png` and the portraits' `_shortcuts`, every life shortcut
on, the colours folded and the first player immortal; `raza_4_browser.png`, a
phone's page with its browser's bars round it, most attacks and the life
buttons on; `raza_6_portrait_white.png`,
the README's, six upright, a white player beside an artifact, no
shortcuts; `raza_5_partners.png`, `raza_6_partners.png`, the portraits' and
the phone's, every seat a partner deck's with both taxes and every pair of
chips; `raza_2_actions.png` and the rest, each part with custom actions and
counters, and for four players `raza_actions_...`, each way round, the same
(`_table`), the options, the action page (with no actions, sharing some, and
with one short and one long, and with more than fit, `_many`), what its parts are chosen from, a code, the import panel and a counter being set;
`_partners_confirm`, a partner's damage let go, and
`_partners_large`, the first at the largest widgets),
`raza_2_phone.png`,
`raza_4_phone.png` and `raza_6_phone.png` (a phone's 1080×2376 at 480 dpi,
zoomed, its lines the grid; its four players' other shots `_phone` too), `raza_confirm.png` and
`raza_confirm_portrait.png` (that drag let go, its damage asked for),
`raza_spin.png`, `raza_spin_portrait.png`, `raza_spin_frames.png` and
`raza_spin_fade.png` (a new game's starting-player spin landed, and halfway
through its fade; `raza_spin_square.png`, the README's, the same in square
lines, each part's player a profile playing a deck of its colour), `raza_frames.png` (each colour
alone and all five as gold), `raza_volley_0.png` and `_1` (a volley in
flight, then landing), `raza_black_0.png` to `_2` (a volley from a white,
black and green player, its dots in their three colours, in flight and
landing), the grid, the counts, and the settings
(`raza_4_profiles.png` a seat's deck panel and another's profile panel
open, `raza_4_editor.png`, `_editor_circles` and `_editor_add` the editor,
`_editor_name` its name taking the keys, `_editor_undo` and
`_editor_undo_name` a deck just taken out, its Undo clear of the page's
keyboard and of a name being typed;
`raza_settings_0.png` part of the way open, `_1` open, `raza_settings_phone.png`
the phone's narrow rows, `_scaling` with
the scale slider held at 1.5 and the widgets shown over it;
`raza_4_settings.png`, `raza_4_portrait_settings.png` and
`raza_4_phone_settings.png` the tray each way), the credits over
them (`raza_info_4.png`), the log over them (`raza_4_log.png`, and
`_log_details` with its details shown, `_log_collapsed` folded to its
sessions, each way round), and the widgets at their largest scale
(`raza_scaled.png`). The tests check
what can be checked without looking: volleys arcing from the damage icon
to the life total, each on its own curve, all landing at once (grouped
into ones, a five and tens),
the life's recoil settling, chips off the toggles, the toggles' pentagon and its folding, the pill's
buttons, the count runner, the settings' buttons, players kept across
counts, the life drum's opening, turning, closing and its wheels' carrying.
`raza_folded_0.png` and `_1` show the toggles folded and half way;
`raza_drum_0.png` to `_3` a life drum open, its units' wheel turned back
through a carry, then its tens' turned, then closing, and closed with its
change beside it.

## Speed

The parts' surfaces are the costliest thing drawn (one shader with every
material), and they move slowly, so they're kept in a canvas of their own:
each frame one part's is drawn again, in turn, if it's moved since it was
(none while Motion's off); a part again at once when anything else it
shows changes (its shape as a line beside it moves, its colours, whether
it's out or its channels lit), over what was there, so a line's drag
redraws its two parts alone; and all of them when the size or the count
changes. Only a new shape (a line moved) leaves anything of the old
behind, its edge moved, so only that has all of them drawn again from
clear, once no shape's changed for a quarter of a second; a part's
colours, its being out, its channels lit as a drag aims at it, or its
life total moved are drawn over in the same shape (2026-12-03: all of them
again after each aim was the whole screen's surface shader in one frame,
30 to 50 ms waiting for the GPU), two a frame at most (REDRAWS_A_FRAME),
the part aimed at first, the rest in turn in the frames after (from the one
after the last drawn, so of three changing every frame, as the winner's
channels rise, none's left till they stop): a drag's new aim
lights the channels of up to six parts, each a pass of the shader. A new
shape is an outline moved; what a part's key holds of its seat is what the
surface uses, its damage icon's place and room left out, as they move with
the widgets' scale (2026-12-03: the scale slider redrew every part, and
all again from clear, at each step).
While the count and the settings are shut, the table's drawn straight onto
the window, and only a box about the players' button is copied off it (the
count well) and laid back over the slider but for the button's hole; the
table's drawn apart, onto the count table's canvas, only while it's split.
(Drawn apart every frame, it took a clear and a pass of the split's shader
over the whole screen: at 2880×1800 on Intel's GPU, 2026-12-17, 13.2 ms a
frame without them and 15.1 with, the pictures the same.)
Each frame's step (the seconds the table moves on by, its clock's too) is
the mean of the last four frames' gaps (STEP_FRAMES), so a refresh missed
now and then is taken up over a few frames, not in one jump. Draw_Vulkan
starts each frame a refresh after the last (a present waits for the one
before it to finish; rain 8c2d9fe7): with frames queued ahead, one often
waited two refreshes and the next none, in pairs, so stepped by its own
gap the table moved two steps, then none, and a finger's place, read as
its frame starts, likewise, as if at 30 a second (2026-12-03: half a
moving scene's gaps over 25 ms, half under 8; now none of either).
A deck's shuffle flicks through its decks drawn from their avatars or
thumbnails, never asking for their full art; only the winner's page is
asked for, as it begins, so it's there as it lands (2026-12-03: each flick
a page read and made an image, more pages than ATLAS_PAGES_KEPT, so they
were read over and over, 158 a scene's 8 s and a debug frame's work 24 ms).
The light layer and its bloom are drawn only while something's lit (a
volley). The volleys are drawn twice, every one onto the table and then
every one's light into the layer, so each canvas's draws come together
(2026-12-03: each glow drawn onto one then the other by turns was a run of
draws a canvas each time, 900 renderings in a busy frame, its work 5 ms
rather than 1). Draw_Vulkan keeps the driver's compiled pipelines in
%LOCALAPPDATA%\Raza\vulkan_pipelines\, a file a shader (by its code's hash,
the newest 32 kept), each saved only when the driver compiled it. The part
shader asks Patterns for marble by name, the only kind that reaches it, so
the driver leaves the other kinds out. It's still big: cold (after it
changes, or when Intel's own shader cache has dropped it) Intel's driver
took 16.4 s to compile it (2026-11-29), nothing shown till then. So the
window's frames draw each part in its colours alone (`draw_plain_part`, a
gradient across it as its player sees it) until `Draw.shader_ready` says
it's compiled, on a thread of its own: the first frame at 1.9 s cold, the
surfaces about 7 s later, the kept surfaces drawn again then. Snapshots
and attack frames wait for it (`plain_until_ready` is the window's alone).

The window's opened and shown first of all, before anything's loaded, with
the splash on it (splash.rain): One Lives Left's three mushrooms, biplanes'
splash, pixel art on white, each art pixel a whole number of the screen's
(six on a screen 1080 high), drawn as squares, never smoothed. Its logo
fades in from the start with nothing else under way: no thread started,
nothing read, the device not made, till it's whole (the user's "as the
program starts and the onelivesleft logo fades in, do nothing else ... as
soon as it's opaque start loading"), its fade timed from the painter's first
paint of it (the logo decoded and scaled first, a few hundred milliseconds
in a debug build), so it's seen from its start. The start never idles: a
window started without the focus still runs its frames till the start's
done, the splash gone and the intro over, as the splash leaves only in
frames (the user's "It shouldnt get stuck on the splash screen"); only then
does an unfocused window wait for input. Nothing's heard while it covers
the table: no touch, press or key acts on the table under it, unseen (the
user's "all interactions should be disabled while the splash screen is
visible"). The logo's decoded before the renderer's made, while GDI still
shows it, so the renderer's black window is presented over at once (a decode
then flickered it). Once it's whole, the tips' hint fades
in at its foot over half a second, small and a muted parchment ("Hold on
empty space anywhere for button tips"; its font made then, not as the logo
fades in). Then it's held, whole and still, while
everything loads at full speed: the device, the textures, the catalog, the
profiles, every sound, every page asked for (all that are ready each
frame, not one a frame), and the table drawn once unseen under it (its
fonts, its glyphs' outlines and shadows, its kept surfaces made then, a
quarter of a second in a debug build) and the intro's decks mid-throw. Only
once all that's done, and the intro's decks are ready to throw (or the
table, on a warm start), does the whole of it fade out, over what's under
it: straight onto the table when every shader's made by then (the usual
start: the user's "skip the coins when shaders are ready"), onto the coins
only while the driver's still compiling (after an update, or with
`-intro`); and while the start's animations play (that fade, the decks thrown,
their fade to the table, the table's first 3 s) no page is made an image,
each a big copy and a frame missed: the user's "all the animations during
startup should look smooth and good: throttle the loading speed if you
need to". Till the renderer's device is made it's painted by GDI onto the
window from a thread of its own; once the device's swap chain has the
window, Draw draws it, presented at once and after each step of what's read
before the first frame (the user's "the logo screen will appear, drop to a
black screen, then come back"). None for a scene, `-busy`, `-adding` or a
replay, which measure or replay. `-quit_after`'s report ends with the
start's frames by stage: how many, how many over 25 ms apart (a frame missed
at 60 a second), and the longest gap.

The textures' PNGs are decoded on threads of their own while the
window and the device are made (materials.rain's start_textures and
take_textures). Text with an outline or a shadow is drawn by Draw_Vulkan
once a glyph (its outline and shadow kept in its atlas), upright, and drawn
turned at any angle; icons likewise (Icons makes each once, upright). A
new size is new glyphs, so while a line's dragged the life totals keep
their size until it's 15% out, fitting exactly once it's let go. Placing
the toggles and options is a search, so each part's are kept until the
part changes (a line's drag, its two parts'), the search going out from
the button in rings and stopping once nothing nearer can fit.

`Raza.exe -quit_after:8` prints when the first frame was shown, the frames'
work after it (to its drawing given to the GPU), present's wait after that
(the GPU, and the display's refresh), and the slowest frame once it's
settled (two seconds on, the art's pages read); then, settled, how many
gaps between frames' starts were over 25 ms and how many under 8 (as many
of each: frames queued and caught up; long alone: refreshes missed), and
the same of the table's steps. Then the GPU's own time on
the settled frames (Draw's `gpu_frames`, timestamps the GPU writes as it
works, every frame read back since the last, a few frames behind): how
many were timed and how many weren't (Draw's counts: too many marks, or
not read back in time), the GPU's busy time a frame against the frame's
length, and what it went to, on average and in the busiest frame: each
canvas's runs of draws by its label (Raza labels each canvas it makes:
window, light layer, part surfaces, count table, count well, pill, pill glow, player
ui, life wheels, change wheels, loss faces, turned table; one with none is
told by its size; Draw's own are light glow and light glow, halved), each
shader's draws by its name (Part_Surface, Target_Arrow, Count_Split, ...),
and the present. A canvas keeps its label through a resize. On an RTX 4070 (2026-12-03) the GPU's busy about 2 ms of each
16 ms frame; a new count's busiest frame 8 ms, Part_Surface drawing every
new part, and a busy table's 5 ms, Part_Surface drawing the parts a drag's
new aim lights (Intel's GPU is many times slower: the parts' redraws are
what to watch there). `-busy` (with it) is a busy
table to measure: a strike between two players every half second and two
players dragging, nothing stored. `-scene:name` (scenes.rain) plays one
screen or animation to measure the same way, nothing stored, the display
never turned: table, colours, options, profiles, decks, panels (the
options opening and folding), shuffle, names, settings, counts,
new_counts (a new count every two seconds, 2 to 6 and back), undoing
(life changes undone a step at a time, then redone), spin, drums,
volleys, drags (-busy's two fingers dragging, no strikes), grids, large,
scaling (the UI scale swept end to end, a step at a time), info, turned,
resize, lines (the first line's end swung back and forth along the edge,
as a finger holding it would), editor, editor_decks, adding, typing and
scrolling (those with decks given profiles of their own, in memory). Measured at 2160×1440 on Intel's GPU (60 Hz), with the
pipelines cached, release: the first frame 0.6 s from the start; every
scene at the display's rate, each frame's work 0.7 to 2 ms, the settled
slowest within two frames, but resize (about 50 a second, as each new size
remakes Vulkan's swap chain: up to about 110 ms a frame). (A drum's canvas
is grown, never shrunk, as each part's drum is its own size: resized each
frame it waited for the GPU, 10 ms a frame; an icon fading is one image
tinted, Draw's draw_image's tint, not one made for each step of its fade.) The frames a second show top
right in a debug build, not in a release build; F12 shows or hides them in
either (F11 is fullscreen or a window), and in a debug build L lights each
part in order under the overhead spotlight and then turns it off.

A debug build records the table as it's played (rain's Record module): the
last five minutes, F9 to replay them over the table, paused, at any speed,
forwards or back, a frame at a time, its state's fields watched (D checks
it replays alike, S saves a .rrec, R plays on from the frame shown); a
fault's dump keeps the last 30 s beside it, and `rain -replay:file.rrec
-frame:N` prints the table's state at a frame as JSON. The table's state is
a `World` (src/raza.rain): the game, the screen, undo's moments, the
volleys, both orientations' lines, the random numbers, the profiles and
the profile page. A frame is `step_table`, which puts the globals the table
keeps (the profiles, the editor, the shuffles, the decks named) from the
world, steps it with its input (the window's, or Record's replaying) and
its seconds, and takes them back; its time is a clock of its own in the
world (`now_seconds`, `unix_seconds`), never the system's, though main
sets the world's date right before a live frame (`keep_date`), as that clock
stands still while Raza's out of sight or the tablet's asleep; and what it
stores (the registry, the clipboard) is main's, after it, live, or left
undone while it's replayed (`Record.replaying()`). Not in it: the intro
(timed by its shaders' and art's making), the tips and the part raised
(the drawing's own), caches made from it, and the camera's sharing. A
test, `table_replays_alike`, records a strike and its volley and replays
it.

## Material assets and animation

The embedded atlas in textures/materials-v1.png supplies fine material detail, including the single forest-floor texture (tile 4) and its pixel-registered heightmap (tile 7).
Its provenance, layout and original generation prompt are recorded in textures/.
No other game's art is included in the application.

- White: fine mineral detail and evolving seams. Stationary mineral fields
  combine over time so seams grow, widen, split, join and fade; veins are soft warm grey rather than charcoal.
  Crystalline facets in the grain catch the light in turn, glinting near-white as time moves on.
- Black: restored to the original pattern and material blend, with its
  original animated illumination. A final 1.35 contrast adjustment deepens shadows without replacing its motion.
- Green: the original forest texture plus three fixed offset copies. Local opacity masks evolve independently and favour bright leaf detail, suggesting leaves appearing and fading. The base floor remains opaque, with moving canopy illumination; there are no separate plant sprites.
- Red: original procedural crack shading, without the later atlas overlay or added cloud illumination.
- Artifact: bronze metal patches under animated rust. Corrosion remains granular;
  the former pale patches and broad highlights are dark shading instead.
- Water: calm blue-green depth, fine broken directional ripples and sparse
  sun glints, made by several evolving noise fields, now viewed at twice the previous scale. Avoid large luminous
  sine-wave meshes or a uniformly scrolling bitmap.

Multicolour gold (three colours or more; two remain hybrid) uses polished gold with shallow undulations
and moving studio reflections.
The actual polygon perimeter is divided into equal arc lengths in WUBRG order,
starting at its first vertex. Each colour lights its entire strip, including
around corners, with soft inward falloff. Light retains the material shading;
white's strip is a pearly sheen, its glints tapering along it, and black's
a charcoal shade, each breadth varying in slow waves over the metal. The
interior remains gold. Motion controls the reflected lights; Off freezes them.

Grooves are confined to shared player boundaries. Each half is 0.075 cells
wide, with a smooth cosine bowl profile, no channel around the screen edge,
and a thin highlight marking the divider being dragged.

Drag damage projects the pointer onto the line from the attacker's source
icon to the target's life counter. Twelve equal slots run from its entry into
that region to the counter, the amounts 1 to 9 taking 3, 2, 1, 1, 1, 1, 1, 1
and 1 of them (the small amounts, the commonest, are wider to hit); beyond
it is 10+. Sideways movement does
not change the amount. Releasing on ? opens the number grid, five keys
across and three up (a cell apart, the tens' row 0.2 cells further up,
apart from the units: 0 to 4 under the tens, 5 to 9 below them, the user's
"swap the two units rows"), facing the dragger to the nearest quarter turn and
kept on the screen. The tens are a page at a time, > and < (chevrons)
turning to the next page and back. Paging right selects the new page’s leftmost tens value, paging left selects its rightmost, and the units stay selected.

```
00 10 20 30  >      <  40 50 60  >      <  70 80 90
 5  6  7  8  9
 0  1  2  3  4
```

The grid (its keys and buttons together) is centred on where it was asked
for (where the finger let go, or the drum's + or - was touched), moved onto the screen if it must be; the player's damage icons,
shortcuts and tax stay as they are, and work as they do without it. It's
drawn over the corner controls (the colour toggles, the options), as the
damage confirm strip is, so an open pentagon never covers it. For a damage picker, a fine mint line under each row connects the
key positions. Small ticks mark the digits and open glowing bands surround the chosen
tens and units. The grey cancel and red apply strands sit below. Apply pairs
the attack icon with its amount, so choosing 20 and 3 shows the icon and 23.
The hit areas, tens paging and look are the same for all number pickers:
one dialog, whether a drag's damage, the drum's + or -, a custom action's X, or a
counter's or commander damage's total set (a counter's in its own colour) (the user's "its supposed to use the damage
picker dialog, instead its using a copy of it"), its selection bands and
apply button green for life gained, the toxic green a poison volley's arrow glows
for poison (the user's "make the poison version use the toxic poison
green"; a poison drag's confirm's amount too), and red otherwise. A tap outside
the grid continues to the table. The numbers are Crimson Pro, white, outlined in black with
a drop shadow, as the life totals are.

The snapshot command writes raza_materials_0.png and raza_materials_2.png:
all five colours plus artifact at two surface times, so material
evolution can be inspected independently of the attacks.

Two-colour identities use Ravnica-inspired hybrid surfaces: the actual two
materials, in WUBRG order from left to right in the section's local frame.
Their centre blend spans 35% to 65% of the section width; each retains its
own texture and animation. Three or more colours keep the lit gold surface.
The snapshot command writes raza_hybrids_0.png and raza_hybrids_1.png to
show all ten pairs alongside gold.

## Restrained attack effects

At rest there are no element handles: each player's damage spot is its two damage icons (damage, and commander damage). Selecting draws only the arrow, and an attack only its volley's orbs, their ribbons and sparkles, the flare, its coin and the life's recoil: no element fields, streams or splashes. The volleys and their coins are drawn over everything but the tips (the pill, the panels, the captions), and their bloom is wide and strong (0.6 cells, full strength), as mana's light is in Arena: each ribbon a bright core inside a broad soft glow of its colour, each head a wide halo, hot, white at its heart, small as it leaves and full once the paths part.

The central controls and player-count selector use textures/control-metal-v1.png, a dark brushed gunmetal material. Their existing rounded geometry and recessed lighting remain. The metal prompt is in textures/DARK-METAL-PROMPT.md; the separate transparent five-colour dot icon is textures/five-colour-dots-96.png, made from five-colour-dots-source.png.

The player-count control is a circular brushed-bronze button surrounded by a raised metal ring 0.06 cells thick, with a soft shadow cast down and right onto the table and slider by top-left light. The ring has complementary diagonal cuts: the top joins slightly right of centre, the bottom slightly left. The left table half also casts a soft down-right shadow into the gulley and onto the bar. Holding the button separates the entire table into left and right halves, including the control bar and ring. The full-length count slider sits above a thin bronze-lined guide groove in medium blue-grey cold-rolled steel (textures/under-table-steel-v1.png). The quiet steel stays bright enough to show the down-right shadow from the left table edge. The table cutout reaches under the ring, exposing this steel inside the split halves rather than the dark-metal control backing. The slider keeps its engraved people rings; there are no selection arrows. Release brings the halves and ring together over 220 ms (opening takes 120 ms). The slider stays full length beneath the table at all times, visible through the ring hole when closed; only the table masks it. Newly exposed cut edges use the same rounded cosine profile and lighting as the player channels. Snapshots include closed and intermediate states as raza_count_morph_0.png through _2.png.

The count slider stays full length and rides above a narrow bronze-lined groove beneath the table. The groove is 0.18 cells wide, with a dark interior and bronze lining. Its rounded-end centres coincide with the slider end-cap centres at the limits of travel; the exposed steel surrounds it. Count spacing is 0.95 cells; the ring hole and table opening reveal the slider. Player UI (life totals, colour controls, damage icons and effects) fades out as the table opens, stays hidden during closing, then fades back in over 180 ms after the halves reconnect. Surfaces and the central controls stay visible. During the fade, a complete UI frame is blended over the same bare surfaces to preserve background brightness.

The odometer, count slider and split ring, channel inserts, wheel housings, chips, coin edges and panel piping (including the typewriter keys) sample the same brushed grain and measured reflection from `textures/register-bronze.png`. The grain follows each piece and rolls with the odometer. Bronze borders have one continuous highlight along the middle of the rim. The four material textures share a GPU atlas so a shader can sample steel and bronze on the same part. The disk and extended count slider share a softly domed bronze finish, with warm reflections curving over the full face rather than a straight cylindrical stripe.

### Multicolour background

The gold background's look (its surface's relief and ripples, the moving
reflections, the ambient light and each colour's perimeter light) is
`Gold_Look` in src/frames.rain, its values the defaults the live tuner left
(the tuner, F8, is gone). The strongest reflections and rotating hues follow
the perimeter, with a quieter warm finish beneath the digits.
