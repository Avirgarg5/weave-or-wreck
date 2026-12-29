# Weave or Wreck - project instructions

Keep my app tidy. One job per file. Before you build something new, check if we already have it.

## What this repo is

`index.html` is the whole game: one file, roughly 1.5 MB, with the 3D renderer, the race, the dodge mode,
the garage, the UI and the save logic inlined. That single file is what ships. The portals (CrazyGames, Poki,
itch.io) take a single bundle, and the Android APK loads it from `assets/index.html`.

## Rules that must not break

1. **The shipped artefact stays a single file.** The `src/` tree is for working in, never for shipping.
   The build step concatenates it back into one `index.html`. If a change makes the game load more than
   one script at runtime, it is wrong.
2. **The tier guard stays.** `setTier(0|1|2)`, the fps probe and the automatic step-down (2 to 1 below
   34 fps, 1 to 0 below 26 fps) are load-bearing for slow phones. A refactor may move that code, never
   change its behaviour. The footer must keep telling the truth about the tier in force, including
   "capped for speed".
3. **The suggestion box and the ad slot survive every change.** `#wowsugbox` and `#wowad` (with
   `#wowslot`) must be present and working in the built file. The ad slot stays hidden until something
   fills it; that is correct, not a bug.
4. **The story opening stays skippable and non-blocking.** It must dismiss on end, on error, on tap, on
   SKIP, and on its own timeout, and it must never stop the menu or a race from starting.
5. **No money, ever.** No paid tools, no paid hosting, no Play Store fee, no new accounts. Free tiers only.
   Never enter payment, tax or bank details in the user's name.

## Where things live (target layout)

```
src/screens/      menu, garage, shop, race, dodge - one file each
src/components/   car and bike models, buttons, the preview turntable, HUD pieces
src/data/         save/load, coins, upgrades, unlock tables
src/core/         renderer bootstrap, tier guard, input, the scene loop
assets/           textures, models, cutscene video and posters
build/            the concatenation script that emits index.html
index.html        the built, shipped bundle - do not hand-edit
```

## How to build and test

- Build: run the build script; it writes `index.html` at the repo root and prints its byte count and md5.
- Test before any move counts as done: open the built file in a browser, play a race and a dodge, in
  portrait and in landscape, and check the footer, the suggestion box and the ad slot.
- Compare the built bundle's byte count against the last shipped one and report the difference.

## Working discipline

- Never work on `main`. Use a branch, and take a save point commit before each folder move.
- One folder at a time. A move is done only when the game runs after it.
- If a move breaks the tier guard or turns the bundle into more than one runtime file, stop and report
  rather than pushing through.
