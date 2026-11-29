# TODO

What's wanted next. Each item says enough to start on; one in the user's
own shorthand, whose detail isn't written down yet, says so: ask before
starting it.

## The user's (ask for the detail)

- [ ] **Particle attack.** (The user's words; detail not written down.)
- [ ] **Life count hits.** (The user's words: perhaps how a life total
  shows a hit as a volley lands. Ask.)
- [ ] **Fix life count spinners.** (The user's words: the life drums.
  Since this was written, a drum opened again after a ticked turn showed
  that turn as its change (fixed), and its tick gained + and - squares.
  Ask what's still wrong.)
- [ ] **Digit positions.** (The user's words: perhaps where a life total's
  digits sit, now that its place is a fixed width for its count of digits.
  Ask.)
- [ ] **21s.** (The user's words: perhaps what's shown at 21 commander
  damage from one commander, the lethal amount. Ask.)

## Known follow-ups

- [ ] **Linux and Android.** Raza is Windows' alone for now (Vulkan, the
  tablet's display and touch). Android is rain's TODO 94.

## Done

- [x] **One slow start after the surface shader changes** (2026-11-29).
  It had grown: cold (the shader changed by one constant, so neither
  cache had it), a release build's first frame came 19 s from the start,
  the shader 16.4 s of it. Now the parts are drawn in their colours alone
  (`draw_plain_part`) until rain's `Draw.shader_ready` says the shader's
  compiled, on a thread of its own: the first frame at 1.9 s cold, the
  surfaces about 7 s later (the kept surfaces drawn again as it's ready).
  Snapshots and attack frames wait for it (`plain_until_ready`).
- [x] **Draw_Vulkan's pipeline cache only grows** (2026-11-29, rain's
  05a58b75): a file a shader now, by its code's hash, in
  `%LOCALAPPDATA%\Raza\vulkan_pipelines\`, the newest 32 kept; the 2.9 MB
  `vulkan_pipelines.bin` went, and Raza's are 18 files, 592 KB.
- [x] **Placing toggles while a divider's dragged** (2026-11-29): a
  release build's frame while a line's dragged (`-scene:lines`, its end
  swung back and forth) is 3.05 ms of work on average against 5.69 at
  rest, so there's nothing to cut.

- [x] Input in `src/input.rain`: what each key and touch does (the
  settings, a confirm, options, a number grid, an open drum, the pill, a
  part's controls, a divider line) and how each held gesture follows its
  finger, apart from `main`.
- [x] Damage picker: the number grid opens centred where it's asked for
  (a drag let go on ?, life+ and life-, a drum's + or -), its tick adding,
  taking or dealing the number chosen.
