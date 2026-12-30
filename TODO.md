# TODO

What's wanted next. Each item says enough to start on; one in the user's
own shorthand, whose detail isn't written down yet, says so: ask before
starting it. What each version added is in [CHANGES.md](CHANGES.md).

## Wanted

- [ ] **A Mac's 0.1.36.** Its last is 0.1.34: `-publish` on the Mac, then the
  website's page made again and uploaded, as for 0.1.34 (below).
- [ ] **Linux.** Raza has no Linux build: no preset for one, and nothing tried
  there. rain has what it draws and plays with (Vulkan, windows, sound), but
  its Linux windows have no touch events yet, which a tablet needs.

## Done

- [x] **A Mac's 0.1.34** (2026-12-23), the first since 0.1.12, and the
  website's Mac button gives it. The site's page has the downloads there were
  as it was made, so after a Mac's release it's made again (the website's
  `scripts/update_raza.rain`) and uploaded.
- [x] **Android** (0.1.11), with a Mac's (0.1.12) and the web's (0.1.11).
- [x] **The user's list of November**, each a few words whose detail was never
  written down, and each since overtaken by work the user asked for. If one
  meant something else, it goes back above, with the detail:
  - **Particle attack**: attacks as orbs that streak to the target (0.1.0), and
    poison as liquid venom (0.1.16, 0.1.17).
  - **Life count hits**: the wheels turn and recoil as an attack lands (0.1.4).
  - **Fix life count spinners**: the drums a tap opened are gone, ivory wheels
    always there in their place (0.1.4, 0.1.6).
  - **Digit positions**: every life total is one size in a slot of its own
    (0.1.9), placed where its part has the most room (0.1.21).
  - **21s**: a commander's chip is amber from 18 and crimson at 21, and a player
    out by it has a banner saying so, with the commander's name.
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
