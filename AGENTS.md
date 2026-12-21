# Working on Raza

Raza is a life and damage tracker for Commander (Magic: the Gathering),
written in 'rain, for a Windows tablet (a Surface) lying in the middle of
the table: each player has a part of the screen facing them, and deals
damage by dragging from their attack icons into another player's part.
This file is for agents (and people) picking it up; read it, then
[DESIGN.md](DESIGN.md).

- [DESIGN.md](DESIGN.md) is what each thing is meant to look like and do:
  check a change against it, and bring it up to date in the same change
  (a section that no longer matches the code is a bug).
- [TODO.md](TODO.md) is what's wanted next.
- [CHANGES.md](CHANGES.md) is what each version added, for the people who play
  with it. A change they'd notice goes under "Not released yet" in the same
  commit, in a line; publishing a version, give that section its number, its
  date and its systems.
- The language: `C:\rain\AGENTS.md` (how 'rain is written, its tools and
  modules) and `C:\rain\STYLE.md` (how code is written there and here).
  Raza runs on the compiler in `C:\rain\bin\rain.exe`; when Raza needs
  something rain or a module lacks, it's added to C:\rain, not worked round
  here.

## Only 'rain

Write everything here in 'rain, the throwaway too: a script to read a file,
convert one or count something is a `.rain` file (in a scratch folder, or
`build/`), run with `rain -run file.rain`. Don't switch to Python, Node or
another language because it has a library for something: `rain -query:modules
WORD` finds rain's modules whose description holds a word, and `rain
-query:module Name` gives one's interface. If 'rain has no module for it, that
module is wanted: say which is missing and offer to make it in `C:\rain`, where
every project can use it, rather than working round it here. A hook
(`C:\rain\tools\rain_only`) refuses Python in a project with this section, but
for what's listed here:

- `fonts/raza_register/build.py` makes the Raza Register font, by fontTools

## Building, testing, looking

Run from the repository's folder (through buckram's `run` with the
compiler's path: Bash and PowerShell aren't used here).

```
rain src/raza.rain                 a dev build: build/raza_debug.exe (not tracked)
rain preset=macos src/raza.rain    a Mac's dev build: build/raza_debug (drawn by Metal)
rain -publish src/raza.rain        the tablet's: release/Raza.exe (not tracked: a GitHub release), optimized through LLVM
rain -release src/raza.rain        the same release code, into rain's build folder (release/ left be): to measure it
rain preset=android_release -publish src/raza.rain    Android's: release_android/Raza.apk (not tracked), onto the same version's GitHub release
rain preset=android -run src/raza.rain                 Android's dev build, installed on the phone (USB debugging) and started
rain preset=macos_release -publish src/raza.rain       a Mac's: release_macos/Raza.app (not tracked), zipped onto the same version's GitHub release as Raza-<version>-macos.zip
rain -bump:patch src/raza.rain     raise the version (or minor, or major) before publishing other code
rain -test:src/raza.rain           the tests (raza.tests.rain, and the #tests beside the code; on a Mac, -test:src/raza.rain preset=macos)
rain -check:all src/raza.rain      every configuration checked (Windows only: see the declaration)
build/raza_debug.exe -snapshot:folder    about 30 PNGs of known states (DESIGN.md's "Checking it" lists them)
rain -profile src/raza.rain -quit_after:25    a profile, the window open 25 s (drag or play meanwhile)
build/raza_debug.exe -intro_frames:folder    the intro's frames (the decks thrown while the shaders are made); -intro plays it live
build/raza_debug.exe -quit_after:8 -busy           a busy table, its frames' work printed
build/raza_debug.exe -scene:table -quit_after:6 -live_shot:folder    the live window as drawn, 4 s on, as live.png (what the snapshots' offscreen drawing may not show)
```

- Close a running Raza before building: the build can't overwrite an
  open exe. buckram's `raza` task starts release\Raza.exe.
- Look at what you change: build, snapshot, and read the PNGs (landscape
  and portrait, more than one player count). The tests check placement
  and arithmetic, not looks.
- The release folder runs on its own, copied anywhere: beside the exe are
  `atlas.pack` (the commanders' art, which it reads as it runs: art/atlas's
  pages, packed by tools/pack.rain, the `before_publish` hook, as -publish
  runs) and `notices/` (the licences a release carries, which -publish
  writes). None of them is tracked (atlas.pack is near GitHub's 100 MB
  limit for a file in the repository): `rain -publish` makes a GitHub
  release of each version by itself, its `after_publish` hook
  (tools/github_release.rain): the folder zipped (build/Raza-<version>.zip)
  onto release `v<version>`, its tag on a commit of the code published,
  kept by `before_publish` as the build began (tools/published_code.rain,
  `git stash create`'s: the bump needn't be committed first; the tag alone
  is pushed, never main), and the same version published again replaces
  its zip. Android's, published with `preset=android_release`, puts
  `Raza-<version>.apk` on the same release (the art its assets: no pack),
  signed with Raza's own key, `~/.rain/android/com.onelivesleft.raza.keystore`
  (made by rain's tools/android/key.rain, 2026-12-13, as
  com.raza.tracker.keystore, Raza's identifier until 2026-12-20): a computer
  without that file can't publish it, so copy it there (`key.rain send
  com.onelivesleft.raza CODE` seals it for the way), and never into a
  repository. It carries the two debug keys Raza was signed with before
  (to 0.1.17, and 0.1.18 and 0.1.19). As com.onelivesleft.raza is another
  app to Android than com.raza.tracker, a phone with the old one installs
  the new beside it, with none of its games or profiles (a profile's code
  carries one across). A Mac's, published there with
  `preset=macos_release`, puts `Raza-<version>-macos.zip` on it (Raza.app,
  atlas.pack in its Contents/Resources, zipped by ditto); publish Windows'
  first, as a Windows Raza from before the Mac's zip existed takes a
  release's first zip. So a publish is public: bump first, and publish only
  what's meant for the tablet. It needs git and gh (signed in). Only
  `Raza.rain_published` is tracked (the version published, and its code's hash:
  publishing other code under that version is an error until it's raised),
  committed with the bump.
- After naming a new icon (`icon(Mdi.NAME)`), run `rain -run
  C:/rain/tools/icons/icons.rain update C:/repos/raza/src/raza.rain`,
  which writes `src/icons/` (generated: never edit it).

## The code

| File | What's in it |
|---|---|
| `src/raza.rain` | The program: its declaration, `main`, the controls (the pill, settings, count runner), the life drum, the drag, the number grid and the confirm buttons, the colour toggles and options, chips, poison and tax, the fonts, the snapshots |
| `src/input.rain` | Input: pointers, keyboard shortcuts, what each touch does (the settings, a confirm, options, a number grid, an open drum, the pill, a part's controls, a divider line), and how each held gesture follows its finger |
| `src/game.rain` | The rules: `Game` (life, commander damage, poison, tax, colours, attacks), `Action`, `Attack_Action` and `deal_attack`, how far a drag goes for how much |
| `src/layout.rain` | The screen cut into parts (`Splits`, `lay_out`, each `Seat`'s outline, middle, angle, attack spot) |
| `src/frames.rain` | Each part's surface (the `part_shade` shader: each colour's material, two colours' halves, three or more colours' gold lit by a strip of each round its edge), and the surfaces kept between frames |
| `src/materials.rain` | The textures (decoded on threads at start), the material atlas's tiles |
| `src/elements.rain`, `src/motes.rain` | A volley: how it's drawn (each colour's dots, the loss tokens), its path and timing |
| `src/count-table.rain` | The table splitting open for the count runner and for the settings, and the canvases drawn apart for it |
| `src/target-arrow.rain` | The drag's arrow (a shader) |
| `src/commanders.rain` | The commanders' catalog (`art/atlas/index.bin`, carried in the program) and their art's pages (from `atlas.pack` beside a published exe, mapped, or a dev build's `art/atlas/`), read on a thread as they're wanted; portraits (art or avatar circle) drawn |
| `src/atlas_pack.rain`, `tools/pack.rain` | The pack of the art's pages, `release/atlas.pack`: its layout, and the `before_publish` hook that writes it as `rain -publish` runs |
| `tools/published_code.rain` | The code a publish is made from, kept as a commit as the build begins (pack.rain), for the release's tag (github_release.rain) |
| `tools/github_release.rain` | The `after_publish` hook: the version just published made a GitHub release, the release folder zipped onto it (Windows), or its APK (Android) |
| `tools/screenshots.rain` | The README's screenshots: four snapshots made half-size JPEGs in `docs/screenshots/` |
| `src/profiles.rain` | Player profiles: their data, sessions and the shuffle, storing them, each seat's profile and commander buttons and panels |
| `src/swap.rain` | Two players swapped: a profile button held, its icon dragged to another part |
| `src/custom_actions.rain` | Custom actions: their clauses, the library, which is whose (`custom_of`), what they say and do, storing them |
| `src/action_page.rain` | The action page: the list, an action's page, its menus and symbols |
| `src/action_places.rain` | Where custom actions are on the table: the player's left of their life, their deck's right |
| `src/action_play.rain` | Custom actions on the table: their icons, drags, taps and colours |
| `src/action_code.rain` | Actions as a QR code's bytes, and back |
| `src/mana_glyphs.rain` | Mana's symbols an action can have |
| `src/log.rain` | The log: each step of undo's, undo and redo a line, said as what was done; sessions and games split; a ring of LOG_MOST lines, stored as text; its panel |
| `src/profile_editor.rain` | The profile editor: name, initials, decks (add, remove, star, enable), drawn turned to its player |
| `commanders/` | The catalog and art: `build_atlas.rain` packs Scryfall's download into `art/atlas/` (see its README) |
| `src/raza.tests.rain` | The tests |

## What must stay true

- **Saved state.** The game, each count's lines (landscape and portrait
  apart), the motion, brightness, widgets' scale and orientation are kept between runs by
  rain's `Defaults` (the registry, HKCU\Software\Raza), as raw bytes:
  `"game"` (the whole `Game`), `"splits.N"` and `"splits.N.portrait"`
  (a `Splits`; those stored before it had `square` are read as
  `Splits_Before_Square`), `"lines_style"`, `"custom_lines"` and
  `"custom_lines.portrait"` (the lines the lines' button keeps, a `Lines`),
  `"motion"`, `"sound"` (the sound's set), `"brightness"`, `"widget_scale"`, `"orientation"`,
  `"profiles"` (JSON: the profiles, decks by their commanders' names, each
  seat's profile and deck, the session), `"actions"` (JSON: the custom
  actions' library), and `"log"` (text: the log's
  lines, a line each, its fields apart by tabs, a deck's picture by its
  commander's number in numbers.json). A change to `Game`'s fields
  changes what's read back: add a migration from the old layout, as
  `from_bytes` reads a game whose attacks were a byte.
- **Action values.** A player's attacks are a bit for each `Action` value
  (`Actions`, a u16), saved (the kinds that stand for a library action,
  `SEAT_ONE` to `TABLE_THREE`, are past its bits: never `attack_bit` of one):
  a new kind goes at the end of `Action`, never
  between, or every saved game's attacks change meaning. `Attack_Action`
  is the actions that attack another player (not the life shortcuts):
  a new attack goes in it too. `OPTION_KINDS`
  and `OPTION_SLOTS` say where each shows in the options panel.
- **Every player count, both ways round.** 2 to 6 players, landscape and
  portrait (the settings' orientation button: auto, kept landscape, kept
  portrait). The tests run each; a layout change that works for four in
  landscape often doesn't for six in portrait.
- **Touch, several at once.** Each finger is followed by its id, and
  several players act at once; the count column and the settings are the
  table's alone. Undo and redo wait while anything's under way
  (`under_way`).
- **Speed.** The tablet's GPU is Intel's. A divider's drag and a busy
  table should stay at the display's rate; DESIGN.md's "Speed" says what's
  kept between frames and why (a new life size or glyph is costly, a
  part's surface shader most of all). Profile a change that touches
  drawing.
- Files use LF line endings only.

## Others working here

Another agent (Codex) works on Raza too, sometimes on the same files at
the same time (lately the parts' surfaces in `frames.rain`). Read a file
again before editing it; if the build breaks in code you didn't write,
it may be mid-edit: wait, or ask, rather than fix it. Don't commit
another's uncommitted work without the user's say-so.
