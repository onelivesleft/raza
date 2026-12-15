# Raza

A life and damage tracker for Commander (Magic: The Gathering), made for a
tablet lying in the middle of the table. Each player has a part of the
screen facing them, with their life total on a row of ivory odometer wheels,
and deals damage by dragging from their attack icons into another player's
part: the further the drag goes, the more damage.

![Four players, an attack in flight](docs/screenshots/raza_volley_0.jpg)

- **2 to 6 players**, in landscape or portrait. Each part is drawn from its
  player's colour identity: water for blue, forest floor for green, cracked
  stone for red, marble for white, obsidian for black, metal for colourless,
  and gold for more than one colour.
- **Every kind of damage, by dragging:** ordinary damage, commander damage
  (tracked from each commander, shown in chips beside the life total),
  commander damage alone, lifelink, and poison. A short drag deals 1 to 9;
  dragging past the life total opens a number grid for more.
- **Life buttons** beside each total (one up, one down),
  commander tax, conceding, and immortality, each turned on per player in
  their options.
- **Custom actions**, made from what cards commonly do ("all opponents lose X
  life, then you gain that much life"), put on a deck or on the table for
  everyone, and shared by QR code; with energy, experience and rad counters.
- **Undo and redo** for everything, and several players can act at once.
- **A new game** picks the starting player with a light that spins round the
  table.
- **Profiles and decks:** players keep their names and decks, with their
  commanders' art, and share them by QR code.
- The game and the table's layout are kept between runs. On Windows, a
  release can install itself and check GitHub for updates.

<p>
<img src="docs/screenshots/raza_6_portrait_white.jpg" alt="Six players in portrait" width="32%">
<img src="docs/screenshots/raza_spin_square.jpg" alt="A new game's starting player chosen, each player's profile and deck at their part" width="66%">
</p>

![A player's profile: their decks, each with its commander's art](docs/screenshots/raza_4_editor_landscape.jpg)

## Getting it

Each version is a [GitHub release](https://github.com/onelivesleft/raza/releases):
Windows' zip (unzip it anywhere and run `Raza.exe`), an Android APK, and a
Mac's zip. [CHANGES.md](CHANGES.md) says what each added.

## Building

Raza is written in 'rain. With rain's compiler, from this folder:

```
rain src/raza.rain                  a dev build: build/raza_debug.exe
rain -test:src/raza.rain            the tests
build/raza_debug.exe -snapshot:folder    PNGs of known states
```

[AGENTS.md](AGENTS.md) has the rest (releases for each system, profiling,
what must stay true), and [DESIGN.md](DESIGN.md) says what each thing is
meant to look like and do. The screenshots here are made from the snapshots
by `rain -run tools/screenshots.rain -snapshots:folder`.

## Licence

Raza's own code and art are under the [MIT License](LICENSE). Wizards of the
Coast's material (Magic's names and symbols, and the cards' art) isn't, and
may not be used without their permission: see
[LICENSE-WOTC.md](LICENSE-WOTC.md). Others' work Raza uses keeps its own
licence: Crimson Pro (`fonts/crimson_pro/OFL.txt`) and the Mana font (SIL
Open Font License), Material Design Icons (Apache 2.0), and the rest listed
in the `notices/` folder each release carries.
