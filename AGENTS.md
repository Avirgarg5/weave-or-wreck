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

## Known limitation: the parts are flat, and that is deliberate

The GitHub web uploader cannot create subfolders and GitHub is not connected as an integration, so the
parts sit at the repo root with the folder in the name (`core-00-head.html`, `race-07-world-pass.html`,
`ui-50-ui.html`). The manifest records the folder each one belongs to. Do not burn a run trying to fake
directories by creating files one at a time; a real `src/` tree needs a git route, which is a separate
decision. Names sort by folder prefix, so the reading order still groups.

## The build test that decides everything

`python3 build.py` must print 1562503 bytes and md5 ac8efb95a33f914f7642f0e8bf3effaf for as long as the
game has not changed. That is the test for every refactor move: if a move cannot hold the md5, the move
needed a change to the code rather than a cut through it - stop and report instead of pushing through.
Byte identity is what lets us skip a play test; break it and the play test comes back.

The 2.1.27 baseline of the exact live bundle is `baseline-2.1.27.html` in the repo root, for diffing.

## build.py is the only way the page gets built

This is a rule, not a suggestion. The shipped `index.html` is never hand-edited again: change a part,
run `python3 build.py`, and ship what it prints. If a fix has to be made and the build cannot produce the
same bytes, the build wins and the fix goes into a part.
