# Changes

What each version of Raza added, the newest first. From 0.1.7 on, each is a
[GitHub release](https://github.com/onelivesleft/raza/releases), but for 0.1.8.

## 0.1.36 (2026-12-30)

Windows, Android and the web.

Fixed:

- The glow round a glass button, such as the number grid's red one, fades out
  instead of ending at a faint straight edge.

## 0.1.35 (2026-12-30)

Windows, Android and the web.

Changed:

- The number grid's two rows of units have swapped places: 0 to 4 are now above
  5 to 9.

## 0.1.34 (2026-12-23)

Windows, Android and the web.

Fixed:

- A quick flick that starts on something small in a player's part, such as the
  +/- below a life total, now acts on that. Before, it could be taken as a touch
  on whatever the finger had already moved on to.

## 0.1.33 (2026-12-23)

Windows, Android and the web.

Added:

- Drag on the small +/- below a life total to correct the last gain or loss. It
  carries on from the number shown instead of starting again from 0.

Changed:

- Scanning a QR code starts with the first camera. If a camera seems to be
  covered, Raza moves to the next one by itself, once for each camera.

## 0.1.32 (2026-12-23)

Windows, Android and the web.

Changed:

- The +/- beside a life total shows the last change for 30 seconds, up from 3.
  A new hit in that time shows on its own, not added to the last.
- A deck added to a profile that has some decks selected is selected too.

Fixed:

- The decks you select for the night stay selected when you press Restart, so
  the deck panel shows only those and shuffling picks only from them. The first
  Restart after a two-hour break used to clear them.

## 0.1.31 (2026-12-22)

Windows, Android and the web.

Removed:

- The info page's credit to FreeType, which Raza hasn't used since 0.1.28.

## 0.1.30 (2026-12-22)

Windows, Android and the web.

Fixed:

- On Windows, an update no longer stops at "can't clear..." when files of the
  last one are still in use.
- Check for Update works as soon as the info page is open: after an update it
  could ignore touches for half a minute.

## 0.1.29 (2026-12-22)

Windows, Android and the web.

Fixed:

- The + and - life buttons keep clear of the attack icons: with several attacks
  on, a phone's could be under the sword.

## 0.1.28 (2026-12-22)

Windows, Android and the web.

On Android this is a new app: it installs beside an earlier Raza, not over it,
with none of its games or profiles. A profile's code carries it across; then the
old one can be uninstalled.

Changed:

- In the options panel, commander damage and commander damage with lifelink have
  changed places: commander damage is now at the bottom.

## 0.1.27 (2026-12-20)

The web.

Fixed:

- On the web, a phone or a tablet shows Raza's own keyboard when a name is
  typed, as the Android app does: none came up before.

## 0.1.26 (2026-12-20)

The web.

Fixed:

- On the web, 0.1.25 drew only black. (Windows and Android weren't affected, and
  stay at 0.1.25.)

## 0.1.25 (2026-12-20)

Windows, Android and the web.

Added:

- With some of a profile's decks selected, shuffling shows how many of them
  (2/9) at the lower right of the player's initials, until the chosen deck's
  name fades.

## 0.1.24 (2026-12-17)

Windows, Android and the web.

Changed:

- The table is less work for the graphics chip to draw (about an eighth less on
  a Surface), so it runs more smoothly. It looks the same.

## 0.1.23 (2026-12-15)

Windows, Android and the web.

Changed:

- On the web, a browser that can't give a phone's graphics chip all of WebGPU
  (Chrome on a European Galaxy S22, say) is asked for its simpler kind, which
  draws Raza the same. Where there's neither, the page says so, with the app to
  get instead.

## 0.1.22 (2026-12-15)

Windows, Android and the web.

Changed:

- A player's own custom actions are to the left of their life total, and their
  deck's to the right.

## 0.1.21 (2026-12-15)

Windows, Android and the web.

Added:

- **Custom actions**, made from clauses ("all opponents lose X life, then you
  gain that much life"): up to three clauses, with X, Y and Z asked for as it's
  used, and nothing to confirm where there's one number it can be. A player has three of their own and three for each deck.
- A page to make and assign them: the list of actions, what each does, and
  which the player and their deck have. Create starts with a random one.
- A symbol and colours for each action, from all 448 of Mana's symbols, found
  by name or by Magic's terms (scry, cycling, mill, ...).
- Actions shared by QR code, and carried in a profile's code.
- Energy, experience and rad counters.
- Holding any action, on the table or in the options, opens the action page.
- Two players change places: hold a profile button, then drag it to the other
  part.
- Griselbrand, and Secret Lair's eight Dune commanders.
- The mouse's wheel scrolls lists.

Changed:

- The damage confirm is round, its choices curved above and below the amount. A
  comet runs round it, with a sound, and the damage is dealt after 2 seconds.
- Life totals are as big in portrait as in landscape, and placed where their
  parts have the most room.
- The options panel: the player's three actions down its left, one option for
  the +1 and -1 life buttons, and Immortal beside the surrender button.
- Life buttons, options and actions with no target act as the finger lifts.

Removed:

- The +2 and -2 life buttons.

## 0.1.20 (2026-12-13)

Windows, Android and the web.

Added:

- **Partner decks**: a second commander, with its own attack icons, commander
  damage and tax.
- **Game formats**: hold Restart to choose one. Those for a set number of
  players (Two-Headed Giant) lock the player count.
- On Android, profile codes read by the camera or from a copied picture.
- Colour toggles drawn as swatches of their colours' surfaces.

Fixed:

- Five players' life totals ran off the screen's edge.
- Undo and redo during a line's drag, and a line dragged back past its
  neighbour.
- The log is kept when Android or a browser ends Raza.
- The log's date after the machine's been asleep.

## 0.1.19 (2026-12-11)

Windows, Android and the web.

- The game log on Android and the web (0.1.18 was for Windows alone).

## 0.1.18 (2026-12-11)

Windows.

Added:

- **The game log**: what happened in each game, by session, with the table's
  own symbols and the decks' portraits. Sessions fold away, and Details shows
  full names, seconds, and undos and redos.
- A random deck that's free is picked as a player sits down.

## 0.1.17 (2026-12-10)

Windows, Android and the web.

- Poison's venom stays on the table as liquid: its drops join, and run to the
  nearest channel, at the animation speed.

## 0.1.16 (2026-12-07)

Windows, Android and the web.

- Poison flies as globs of venom that drip, splatter and leave puddles.
- Restart's riffle is heard only while a deck's shuffling.

## 0.1.15 (2026-12-07)

Windows, Android and the web.

- New symbols: lifelink a sword with hands and a heart, each life button its
  change, and poison with an arrow.
- Options that are on glow.

## 0.1.14 (2026-12-07)

Windows, Android and the web.

- A control lights up while it's touched, and an attack for as long as its
  arrow's shown.
- The damage sword is steel grey.

## 0.1.13 (2026-12-07)

Windows and Android.

Changed:

- **Frosted glass**: attack icons, options, chips, poison, tax, the number grid
  and the damage confirm are glass, lit from behind by a drifting sky.
- A drag's arrow comes out from under its icon.

Fixed:

- Profiles that can't be read are put aside, never written over.
- Back and Escape close a player's panels and drop a drag before leaving.
- A second finger no longer takes over an attack or a life wheel.
- An update replaces the installed Raza all at once, or not at all.

## 0.1.12 (2026-12-06)

Windows, Android and macOS.

- Life buttons go in a row below the life total where a part's too narrow for
  them beside it.

## 0.1.11 (2026-12-06)

Windows, Android and the web: the first for Android and the web.

Added:

- **Phones**: everything bigger on a small screen, life totals fitted to the
  player count, square lines to start, and settings above and below the pill in
  portrait.
- **In a browser**.
- A Mac's Raza checks for updates and replaces itself.

Fixed:

- The settings keep clear of a phone's camera.
- Installing works where Windows won't make the shortcuts, and opens the
  installed folder.

## 0.1.10 (2026-12-04)

Windows.

- **Install** and **Check for Update** on the info page.

## 0.1.9 (2026-12-03)

Windows.

Added:

- A life total at 0 can be turned below it.
- Holding the immortal crest breaks it, ending immortality.
- The lines' button beside the pill.
- The Raza wordmark on the splash and the credits, and a new icon.

Changed:

- One number grid for everything, coloured by what it does.
- Every player count's life totals are one size.
- Commander damage chips are smaller, beside the wheels toward the commander
  who dealt it.
- Brushed bronze controls; the pill's icons glow.
- The damage coin bounces off the screen's edges.
- One set of sounds, turned on or off.
- Steadier frames.

## 0.1.8 (2026-12-02)

Never a release of its own: 0.1.9 has it.

- Threads of light from the damage picker and the confirm's choices.
- The change's digits etched in lettering of Raza's own.

## 0.1.7 (2026-12-02)

Windows: the first on GitHub's releases.

- Sharper life digits.
- Turning wheels are easier to catch: out to the part's edge, and for half a
  second after they stop.
- Commander tax as clear at +0 as above it.

## 0.1.6 (2026-12-02)

- **Ivory life wheels** in a bronze slot, the one style now, with a bronze
  roller below showing the change.
- The shuffle toggle is on to start, and kept in the profile.
- A smooth start, with no black flash.
- A player who's out is back in once their wheels read above 0.

## 0.1.5 (2026-12-02)

- Three more styles for the life totals to try: carved stone, split-flap and
  foil.

## 0.1.4 (2026-12-02)

- **Life totals are wheels**, always there to turn by hand, and moving as
  attacks land; a wheel beside them shows the change.
- A run of turns is one step of undo.
- Life goes up to 999.
- A dial at the edge, another style to try.
- Sounds remade, two of their sets fuller.

## 0.1.3 (2026-12-02)

- A splash screen, shown at once.
- Two more sets of sounds.
- Commander damage chips in the surface of the part that dealt it.
- The commanders' art in one file, quicker to open.
- Lines dragged straight across the middle land.

## 0.1.2 (2026-11-30)

- **Sound effects**, and a button for them in the settings.

## 0.1.1 (2026-11-30)

Added:

- The lines' button: angled, square, or as you've moved them.
- Help under a held finger: the button's name and what it does, facing whoever
  asked.
- An intro of the profiles' decks, thrown like cards, while Raza gets ready.

Changed:

- The attack arrow is a braid in its part's own colours.
- Panels stay open until they're closed by hand.
- Bronze buttons on the profile pages.
- Reset unseats every player, and can be undone.

## 0.1.0 (2026-11-30)

The first version:

- 2 to 6 players, landscape or portrait, each facing their own part of the
  table, with lines between them that can be dragged.
- Damage by dragging an attack into another's part: damage, commander damage,
  commander damage alone, lifelink and poison, with a number grid for more.
- Commander damage by commander, commander tax, immortality, conceding, and
  buttons to change life.
- Each part a surface in its player's colours, and each colour its own attack.
- Profiles and decks with their commanders' art, shared by QR code, and a
  shuffle to choose a deck.
- Undo and redo for everything, several players touching at once, and a light
  that picks the starting player.
- Settings for motion, brightness, size and orientation; the game is kept
  between runs.
