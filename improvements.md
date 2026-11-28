# Raza UX improvements

## Quiet a part's secondary controls when idle

Each part shows about nine controls at all times: three attack icons, tax, profile, commander, five-colour, options and any chips. At four or more players the table looks busy, and the life total competes with them. Fade a part's secondary controls to about 40% after a few seconds without a touch there, and bring them back on the next touch in that part. Keep the life total, chips and poison at full strength. Showing fewer attack icons by default would also help.

## Say who dealt a commander damage chip

The chips now have a bronze rim, a ring of the attacker's colour and a dark face, but who dealt one is still told by colour and position alone. In a six-player layout, chips can shift to fit, two opponents can have similar colours, and colour alone fails colour-blind players. Tapping a chip should show a brief label facing the player who took the damage, such as **"17 from Atraxa · 4 more is lethal."** Use the attacking seat's name when there is no commander name.

## Give each attack icon its own silhouette

Damage, commander, lifelink and the other attacks share one cream glyph style and differ only by small swords, arrows or hearts. At table distance they blur together. Give each attack a distinct outline or the accent colour of its kind (commander gold, lifelink rose, poison green, plain steel), drawn a little larger.

## Make tax and other small turned text readable

The tax counts (**+0** and **0+**), commander names and deck counts are small and dim, and players often read them sideways or upside down. Tax in particular is easy to miss. Give tax a proper chip with its number at a readable size, and set a minimum size and contrast for any text that faces a seat.

## Make Restart harder to hit by mistake

Restart sits in the capsule across the players' button from Undo and Redo, with a curved arrow much like Undo's, and a stray tap while reaching across the tablet resets the whole table. Require a short hold to start a new game: fill a bronze ring under the finger to show progress, and cancel the restart if the finger lifts before the ring fills. Keep Undo and Redo as single taps.

## Show values while sliding the settings' knobs

The Brightness and Widget Scale knobs give no reading as they move. Fill the active part of the track in warm bronze, and show a brief value beside the knob while it slides (`75%`, `1.25×`).

## Add a cancel button and clearance to the damage confirm strip

The number grid and the life drum each have a red **×** cancel button, but the five-value damage confirm strip has none, so players must guess that tapping outside cancels. Add a compact, muted **×** beside or below the strip. In portrait, move the strip slightly toward the centre so its outer button doesn't collide with the arrow tip or cover the defender's life total.

## Keep the defender's life total visible while dragging an attack

The targeting arrow ends at the centre of the defender's seat, so the arrowhead and the foil damage label cover the defender's life total: the number the attacker is checking for lethal. End the arrow slightly short of the life total's edge. Show **10+** instead of **?** past nine, so the step into the number grid is clear. Give the flat white arrow a subtle sheen or tint for its attack kind (commander gold, lifelink rose, poison green or steel).

## Mark the selected row of the life drum

While the drum turns, several rows are visible. Add a small bronze tick at each edge of the centre row so the selected digits are easy to follow from the player's seat. Show the resulting life total on the green confirm button, for example **✓ 39**.

## Clarify the life drum's plus and minus buttons

The small **+** and **−** buttons beside the drum's tick look like `+1` and `−1` steps, but they open the number grid. Label them **+…** and **−…**, or pair them with a small grid glyph, so players expect the grid.

## Round the colour pentagon's corners further

The glass pentagon behind the open colour toggles has noticeably sharper corners than the other frosted panes, and in tight five- and six-player parts it presses against the profile button. Round its corners further, including in its plain dark fallback.

## Check how often the glass falls back to a dark fill

Wherever there's no kept image of the table to blur, the glass panes (the colour pentagons, the options panel and the number grid) are drawn as a plain dark fill instead of frosted glass, which looks much heavier. Find out how often this happens in the app, for example while the table animates. Then either keep the image of the table more often, or lighten the fallback to match the glass.

## Fill the turned profile page

When the profile page is turned, the decks run down one column at the left, and about three quarters of the page is empty. Lay the deck grid out across the page's full width whichever way it faces. Keep its icons upright for the reader too: turned, the list icon reads as **!!!**.

## Tone down the gold surface's shine

The gold part's bright highlight looks like a rendering glitch and washes out that corner of the part. Soften and narrow it so the surface still reads as metal without a white patch.

## Show that long presses do something

The long-press tooltips explain the buttons well, but nothing tells a new player that they exist. After a reset, show a one-time hint near the centre, such as **"Hold anywhere for help"**, that fades on the first touch.
