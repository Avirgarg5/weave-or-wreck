## 2.1.39 - 2 Jan 2027

- The engine is audible on a phone. It was two oscillators at 48 and 71 Hz behind a 260 Hz lowpass,
 a band a phone speaker cannot produce, so the car was silent at rest and at low speed however loud
 the master gain was. A third harmonic at 3.1x the fundamental now runs through the same filter, the
 lowpass floor is up from 230 to 480 Hz, and the engine gain is up from 0.05 to 0.075.
- index md5 c9e6dd320d25dc1c571425e1db6c9715, 1,579,356 bytes.

## 2.1.38 - 1 Jan 2027

- The dodging car carries the accent paint and the body design, so the 2D mode matches what the garage
 shows. Same colours, same design, same car.
- index md5 0804ca84c8685be0db160fbbd105b287, 1,578,832 bytes.

## 2.1.37 - 1 Jan 2027

- Garage PAINT tab: the colour, accent and design rows read cleanly in both orientations. No clipped
 labels, no rows pushed off screen in portrait.
- index md5 a17547ec267080f4bc53ddabb5809015, 1,577,996 bytes.

## 2.1.36 - 1 Jan 2027

- Cars: accent paint, real two-tone designs, and colour that finally reads. Metalness at 0.35 against
 the bright studio environment was washing all 14 paint swatches to pale mint; it is lowered so each
 swatch shows its own colour. Added an accent colour and four distinct designs painted from the body
 geometry, so two cars with the same paint no longer look identical.
- index md5 9c4957fac38c87fe55eb4598200e2a2c, 1,577,594 bytes.

## 2.1.35 - 31 Dec 2026

- Sound pass in the dodge mode: the audio cues are rebuilt and the racing mode hooks into them.
- index md5 5da2a5ff663161c8bc3d0e1542c01d05, 1,571,502 bytes.

## 2.1.33 - 31 Dec 2026

- Ground mottle: the ground under the city gets its own mottled texture instead of reading as one flat
 colour to the horizon.
- index md5 5a14bcb82a6dc62c988f96a87df2ae10, 1,569,948 bytes.

## 2.1.31 - 31 Dec 2026

- Night facades: the building facades carry their lit-window treatment properly, so the skyline reads at
 night instead of going dark between the towers.
- index md5 ec696f21f8debfbfe514d4dc04c514c1, 1,567,446 bytes.

## 2.1.30 - 31 Dec 2026

- Source parts back in sync after the shader fix: road POM shader, car merge, build.py manifest. Adds
 HOLD TO GO input.
- index md5 7057d266d75d71a7d9f33d16b3fe3b5b, 1,565,498 bytes.

## 2.1.29 - 31 Dec 2026

- Road parallax-occlusion shader fixed (vUv to vMapUv), the car mesh merge de-interleaved so merged cars
 keep their own materials, and the build.py manifest corrected.
- index md5 22329fc6ed80ab04a6cbd2f3baa6179, 1,565,387 bytes.

## 2.1.28 - 30 Dec 2026

- Starting a race no longer rebuilds the world. The built world is cached per stage and reused, so the
 menu's world is handed straight to the race when the stage matches, and a race start costs 135 ms of
 main thread instead of a fresh build. Only one stage is held at a time, the cached world is disposed
 before a different stage is built, and the entry is written only after a build finishes, so a
 half-built world can never be served. A stage mismatch on the race path now fails loudly in the
 console instead of silently rebuilding and looking fine.
- index md5 00f28342f1e3d1cbc648a75ad136964a, 1,564,468 bytes. APK versionCode 32, versionName 2.1.28,
 6,657,492 bytes, md5 80ddcf4c679a7ac8a580800a2fa0235a, same release key.

## 2.1.27 - 29 Dec 2026

- Skyline podiums are lit buildings instead of black slabs. The podium under every tower was a flat
 0x202229 box with no map and no emissive, so at night it read as a hole in the skyline. It now carries
 the same facade texture as the tower above it at 0.22 emissive, which catches the street light the way
 the towers do without adding a glow that fights the night look.
- index md5 ac8efb95a33f914f7642f0e8bf3effaf, 1,562,503 bytes. No APK shipped for this one; versionCode 31
 carries 2.1.26.

## 2.1.26 - 29 Dec 2026

- The story opening now stays on screen. The menu builds its own DOM after load and was taking the overlay
 with it, so the cutscene was created and removed within the same second. It is re-attached until dismissed.
- index md5 d2f348afb9f3104c26a1efd0379baea5, 1,562,000 bytes. APK versionCode 31, versionName 2.1.26, same release key.

## 2.1.25 - 29 Dec 2026

- Story opening before the menu: portrait plays the 9x16 cut and landscape the 16x9 cut, so nothing is
 letterboxed on the first thing anyone sees. Poster first, no black gap. Skippable with SKIP or a tap, and
 it dismisses itself after 14 seconds or on any error, so it can never hold the game up.
- index md5 45d98e6ab378b7f89e84ff5c1bca54e9, 1,561,577 bytes. No APK shipped for this one: versionCode 30
 carried 2.1.24 and was superseded by versionCode 31 on 2.1.26.

## 2.1.24 - 29 Dec 2026

- The footer says when the frame-rate guard capped the tier: "Sharp (tier 0, capped for speed)". The label
 now tracks the tier in force rather than the one requested at load, so a slow phone no longer looks like
 a setting that does nothing.
- index md5 abff69219f89f1135ba928f4fbe5cca5, 1,559,359 bytes. APK versionCode 30, versionName 2.1.24.

## 2.1.23 - 29 Dec 2026

- Cars face the right way. Every model's orientation is set explicitly instead of being assumed from the
 others, and a body key with no model now fails loudly instead of quietly becoming the hatch.
- Contact shadow on at every tier, including the default. The additive glow ring is off at every tier; it
 read as a hover pad rather than a shadow.
- index md5 3ad77bfa7b2fc1ddd9f76bfdabb6443e, 1,559,223 bytes. APK versionCode 29 carried 2.1.21; no APK
 shipped for this one.

## 2.1.21 - 29 Dec 2026

- The coin is a coin now, not a disc. Its two faces carry a stamped texture: a bright centre falling to a darker
 rim, a hard rim line, and a W in the middle, with a separate duller gold for the milled edge. A flat disc lit
 by one sun has no gradient to read, which is why 2.1.20's shading change alone still looked like a sticker.
- index md5 625e8892d46177cdc218925aa84f82b6, 1,557,968 bytes. APK versionCode 29, versionName 2.1.21, same release key.

## 2.1.20 - 29 Dec 2026

- Exhaust flames no longer read as flat amber wedges at the chase angle. They are 0.28 m long instead of 0.55,
 0.045 m across instead of 0.065, tilted 8 degrees down so they are never dead-on to the lens, and capped at
 0.50 opacity (0.40 on throttle, 0.30 of that for the shock-diamond floor) instead of 0.75.
- The tail bar is trim, not a shadow: narrower (0.76 of the car's width), lifted off near-black to a graphite
 that takes the rim light, with a thin bright top lip so the straight line reads as a seam.
- The Classic Coupe model was rotated 180 degrees and drove backwards. Fixed at load.
- Coins: less metal, less emissive, and a 20 degree lean added to the spin so the face catches light instead of
 reading as a flat disc; the road shadow under each coin is larger and stronger.
- index md5 e1c332f897f7f98b9d3dd049c33dce18, 1,556,941 bytes. APK versionCode 28, versionName 2.1.20, same release key.

## 2.1.19 - 29 Dec 2026

- The additive halo ring that sat under the player car (a 4.4 m ring texture at 28% additive) is switched off.
 With the contact shadow now doing the work it read as a hover pad, which is the one thing a racing game must
 not look like. The headlight pool on the road ahead stays.
- index md5 6f0f7973e2350e87e783eab02c19b550, 1,556,383 bytes. APK versionCode 27, versionName 2.1.19, same release key.

## 2.1.18 - 29 Dec 2026

- The coloured glow under every car is gone. In its place a soft dark contact shadow, tight to the wheelbase,
 no additive blend, following the car's position and heading. It reuses the sprite that was already in the car
 group, so it adds nothing per frame.
- Coins read as objects instead of stickers: the disc spins about its own axis and bobs 10 cm, the material is
 less metallic and far less emissive so the face shades with the sun, and each coin casts a small dark shadow
 on the road. One extra draw call covers all 30 coins (instanced).
- index md5 5df017f7e086337a376bd2f95163c1ee, 1,556,271 bytes. APK versionCode 26, versionName 2.1.18, same release key.

## 2.1.17 - 29 Dec 2026

- The chase camera sits higher and further back. Desktop 2.55 high / 6.1 behind, look-at 0.95 / -9.0; portrait
 6.0 / 10.0. Base FOV 50 (portrait 64) with the speed kick capped at 9 degrees. About half the frame is road
 ahead now instead of the car filling the middle, with no clipping top or bottom.
- index md5 b84f767d2a2993a24b867dccb6f231ad, 1,555,467 bytes. APK versionCode 25, versionName 2.1.17, same release key.

## 2.1.16 - 29 Dec 2026

- The low-frame-rate guard now measures 60 frames instead of 90 (one second at 60 fps, three at 20), and its
 state is visible in RACE3D.dbg() as guard / lowDist / lowFx / far so it can be asserted instead of assumed.
- index md5 0623064408cbfea27bb8d64627637236, 1,555,274 bytes. APK versionCode 24, versionName 2.1.16, same release key.

## 2.1.15 - 29 Dec 2026

- A low-frame-rate guard. If the frame interval stays above 34 ms for about a second and a half, the game steps
 down once and keeps it for the session: draw distance first, then shadows and quality tier, then the number
 of rivals and the extra effects. It never steps back up mid-race, so it cannot oscillate, and on a device that
 holds its frame rate it never fires.
- index md5 465f10cc257a58f238a1a4482dc1c67f, 1,555,185 bytes. APK versionCode 23, versionName 2.1.15, same release key.

## 2.1.14 - 29 Dec 2026

- The promo reel is on the game page. It is a card in the home footer that opens the video on click: nothing
 is requested until it is tapped, so it adds nothing to first paint, and it never autoplays. Hidden in the
 packaged app, where the file is not in the bundle.
- index md5 48bf067133ad4e2c2db7bcf204361b2a, 1,554,194 bytes. APK versionCode 22, versionName 2.1.14, same release key.

## 2.1.13 - 29 Dec 2026

- The clock no longer runs in slow motion on a slow machine. The fixed-timestep loop could catch up only 4
 slices per frame, 67 ms of simulation, so a machine at 2-4 fps played the race at a crawl while the HUD
 kept its 28-second story: a stage that reported 27.9 s took about four real minutes. The catch-up budget
 is now 12 slices, 200 ms per frame, so anything down to 5 fps runs at real speed, and the per-frame
 elapsed clamp matches that budget.
- index md5 864dbf3558d6f4b8b1451cc09afbf79d, 1,552,301 bytes. APK versionCode 21, versionName 2.1.13, same release key.

## 2.1.12 - 29 Dec 2026

- The car body's bank is clamped to about 20 degrees whatever the physics does, so a hard turn, a collision
 or a bad landing can never roll the body past a quarter turn.
- The camera's up vector is now exposed each frame as window.__camUpY, so a stage can be asserted instead of
 eyeballed: it must stay above the horizontal for the whole run.
- The frame readout no longer overwrites window.__fps with an object. That object made every numeric
 comparison in the automatic quality switch false, so while the overlay was open the game stopped
 adjusting its own quality tier. The object is now window.__fpsBox and __fps stays a number.
- index md5 76bf2ce92b5f15959e5833f84e9abaa0, 1,551,968 bytes. APK versionCode 20, versionName 2.1.12, same release key.

## 2.1.11 - 29 Dec 2026

- The camera can no longer roll past level. The roll was written straight into the camera's euler z after
 lookAt; euler decomposition changes branch near a half-turn, so a small roll value could land as a 180
 degree roll and the whole world rendered upside down. It is now composed as a clamped local roll, and
 every frame checks the camera's up vector and rebuilds the view level if it ever passes the horizontal.
- index md5 c97347e778f6e17ae74a9e67a5decc1d, 1,551,866 bytes. APK versionCode 19, versionName 2.1.11, same release key.

## 2.1.10 - 29 Dec 2026

- The menu backdrop is sharp. It was sitting inside the race fog, which on a desktop monitor read as a
 soft, blurred game before a race even started. The backdrop is a still scene, so its fog now sits at
 300-900 and its camera far plane matches: the city behind the menu is crisp, and the race fog is untouched.
- index md5 d87b6eb8998594317fdb94429b8a01b4, 1,551,112 bytes. APK versionCode 18, versionName 2.1.10, same release key.

## 2.1.9 - 29 Dec 2026

- Race start no longer rebuilds the environment map. It was a PMREM build on every tap: 1279 ms of
 main-thread work measured on the same page, now 0 ms, because it is built once per stage palette and reused.
- Speed is the player's again. The game used to force the throttle on after the first touch, so the car
 could not be slowed at all: measured on the live build, holding accelerate gave 50 km/h, pressing brake
 gave 54.4. Up/W or a thumb held down now accelerates, down/S brakes, and lifting on touch coasts.
- The picture is sharp. The renderer capped the pixel ratio at 1.5 and the low quality tier dropped it to
 1.25, so a 2x display rendered soft everywhere - the blur he reported. Resolution now follows the display
 up to 2x, and no quality tier takes it below 1.5x.
- index md5 c02d215128c6c48a0736d64b15db1e33, 1,550,796 bytes. APK versionCode 17, versionName 2.1.9, same release key.

## 2.1.8 - 29 December 2026

A frame-time readout, built into the game rather than bolted on in a test harness.

- **Turn it on with ?fps=1 on the URL, or five fast taps on the build tag in the home footer.** It shows
 current fps, the 20 second median, p95, the worst stall and the sample count, and it exposes the same
 numbers as window.__fps. Players never see it: the flag is opt-in and the tap gesture is not advertised.
- **Why it is in the game.** A measurement that depends on one machine is a measurement we keep not
 having. With the readout in the build, any screenshot from any device carries the number - the test
 harness, a cloud device, a real phone - and performance work can be judged before and after on the same
 instrument.
- Nothing else changes in this build. No gameplay, no art, no layout.
- md5 \`46893131cb04c4e4474f252d08749dc9\`, 1,549,892 bytes.
- Android: versionCode 16, versionName 2.1.8, same release key.

## 2.1.7 - 29 December 2026

Story beats. One short beat before each of the five stages, on the stage card that already exists.

- **Five beats, one thread.** A night courier hauling what nobody else will move, and every mile
 someone wants it. Three lines per stage, in the game's own voice, building to the last road.
- **The last line of the intro is now the last line of the game.** "The road remembers who kept going"
 moved from the opening card to the end of stage 5, where it pays off instead of decorating.
- **Stage 5 names the boss.** The last road climbs, and VOLT is waiting at the top of it, which is
 the race the player then drives.
- **Shown once per stage.** The beat appears under the stage name the first time that stage is
 reached, fades after about six seconds, and never pauses the car. Each stage is remembered
 separately, so a beat never repeats.
- **Skipping the intro does not lose the setup.** The intro and the stage 1 card are two doors to the
 same beat: if the player skips the intro before the last line, stage 1's card carries it once.
- **Legibility measured, not eyeballed.** The beat sits on a dark scrim. Text against the sky behind
 it: 2.48 to 1 on the sunset stage and 4.46 to 1 on the volcano stage without it, 9.78 and 12.83
 with it. The scrim is there because the sunset sky is bright enough to wash the lines out.
- md5 \`2c8861bb00db2626044d318a3278b8b2\`, 1,547,713 bytes.
- Android: versionCode 15, versionName 2.1.7, same release key.

## 2.1.6 - 29 December 2026

The garage preview now shows the car you are looking at, and three more cars are replaced with
finished CC0 models. Two of them had never worked.

- **The garage preview follows the row.** It used to draw the same body for every car in the list,
 so six rows showed one car and only the header name and paint changed. It now resolves the body
 from the vehicle itself: the starter shows the GT body, GT Coupe the coupe, Muscle Car the muscle
 car, Family Sedan the sedan, Supercar the supercar and Hypercar its own hypercar body.
- **supercar.glb never rendered.** It was a float32 export in arbitrary units with per-part node
 scales and no glTF extensions declared, so the loader read it correctly and the game's
 measure-then-scale step turned it into an empty frame. Anyone who unlocked the Supercar got nothing
 in the garage and nothing on track. Replaced with the CC0 tevy.dev supercar, plain quantized GLB,
 LOD1, 512px textures.
- **muscle.glb did not parse at all** (RangeError on a typed array length). Replaced with the CC0
 tevy.dev muscle car, same pipeline.
- **Hypercar gets its own body.** It used to alias the supercar. It now uses a distinct closed body,
 the CC0 tevy.dev hover car, so paying for the top tier buys a different car.
- Car models: CC0 1.0, tevy.dev. Every model in the set now comes from the same source with the same
 licence line, and each file's source is listed in \`cars/SOURCES.md\`.
- Build is 5,568,534 bytes of site payload, down from 2.1.4's 6,489,554 and 2.1.5's 5,818,769.
- md5 \`db97e3f5bde4148da0ba5b455bb10983\`, 1,545,506 bytes.
- Android: versionCode 14, versionName 2.1.6, same release key.

## 2.1.5 - 29 December 2026

The garage and the home screen get their structure fixed, the how-to stops dying after one look,
and three cars are replaced with finished models.

- **Garage rebuilt into four tabs: CARS, UPGRADES, PAINT, BOOSTS.** One scrolling region with a
 fixed footer, one card height across the tabs, and one navigation model, so nothing crosses the
 footer boundary and nothing jumps when you switch tab. The stat line is down to SPEED and
 HANDLING; the third number was telling a player nothing they could act on.
- **HOW TO PLAY works every time.** It used to return early on the second visit, so the card opened
 once and was dead afterwards. It now has six real sections (the race, steering on a phone,
 steering on a keyboard, nitro, the green pickup, score and coins), scrolls inside an 86vh card with
 a sticky GOT IT, and closes on GOT IT, the backdrop or Escape.
- **Home screen structure.** Six blocks with a labelled BEST SCORE row, START on TODAY'S RUN, THEME
 as a labelled footer pill, a chevron on DODGING and a shorter NEXT line. The 320x568 layout used to
 clip; the panel now fits that screen exactly with no overflow.
- **Landscape home rebuilt.** The footer owned a 145px grid row and squeezed the row above it to
 50px, which was a structural bug, not a styling one. The footer now spans both columns on its own
 63px row, TODAY'S RUN sits under the strip, the mode cards stretch to fill the right column and the
 premise line hides below 430px tall. Measured at 844x390: strip 140-226, daily 230-303, mode cards
 26-226, footer 311-374.
- **No duplicate rival.** The rival car list no longer includes the car the player is driving, so the
 results panel cannot show two rows for one car.
- **Three cars replaced with finished models.** The box truck, the classic coupe and the GT were
 unfinished exports: the coupe had an open engine bay, no glass and a hollow body. They are replaced
 with the CC0 models from tevy.dev (delivery-van, classic-coupe, electric-gt), re-encoded to plain
 quantized GLB with 512px textures so the game needs no Basis transcoder and no meshopt decoder.
 Car models: CC0 1.0, tevy.dev. Source per file in \`cars/SOURCES.md\`.
- Build 5,818,769 bytes of site payload with all three models in place, smaller than 2.1.4's
 6,489,554 bytes.
- md5 \`24b32400f8cb851c5416e7d48dd830e5\`, 1,544,805 bytes.
- Android: versionCode 13, versionName 2.1.5, same release key.

## 2.1.4 - 27 December 2026

Frames back, and the player gets the choice. 2.1.3 raised the resolution, which was the right call
for sharpness and the wrong one for an A06, so this build pays the cost out of the pass instead.

- **The post-processing chain is off at tier 0.** Not a smaller buffer, off: tier 0 renders straight
 to the screen at full pixel ratio. A plain full-resolution frame reads better on a weak phone than
 a bloom pass over a downscaled one, and that pass was the largest single cost in the frame. It
 stays on at tier 1 and above.
- **A quality switch on the home screen: SMOOTH and SHARP.** It sets the tier directly instead of
 letting the frame probe guess, it remembers the choice, and it defaults to SMOOTH. Smooth pins tier
 0 and never promotes; sharp opens at tier 2 and still steps down if the frame rate collapses.
- **The build is on screen.** The home footer shows the running build, \`v2.1.4\`, next to the switch,
 so there is no guessing which build a phone is on.
- **Caching at the source.** The head carries no-cache meta tags and the page fetches a deployed
 \`VERSION.txt\` with cache disabled; if that version differs from the running build it reloads once
 through a unique URL, so a cached copy cannot keep a phone on an old build again. GitHub Pages
 itself sends \`cache-control: max-age=600\` with an etag, which is what let a stale copy survive.
- Measured at tier 0, 3x device ratio, 390x844: buffer 487x1055, 198 draw calls, 195,990 triangles,
 post chain not run. The same scene in 2.1.3 ran the pass on top of that.
- md5 \`cb595d85d65e5e279af664cb165f0347\`, 1,515,485 bytes.
- Android: versionCode 12, versionName 2.1.4, same release key.

## 2.1.3 - 27 December 2026

Sharpness back, and one suspected cause of an upside-down render on Android.

- **Pixel ratio floor raised.** Tier 0 now uses min(devicePixelRatio, 1.25), tier 1 min(dpr, 1.5) and
 tier 2 min(dpr, 2). Tier 0 used to force 1.0, so a 3x phone drew a 390-wide buffer across a
 720-wide screen, which is the soft look the phone reported.
- **The post chain runs at the full buffer.** It rendered at 72 percent of the drawing buffer on
 tier 0 and upscaled, which defeats the pixel ratio raise; now it is 100 percent at every tier. The
 frames this costs come out of draw calls and effects in the next pass, not out of resolution.
- **The 3D canvas sits on its own composited layer.** \`#gl\` gets translateZ(0), will-change: transform
 and backface-visibility: hidden. This is one isolated change aimed at a report of the 3D scene
 rendering rotated 180 degrees on a Galaxy A06 5G in Chrome, portrait, mid-race, with the HUD
 upright. It does not reproduce on desktop Chrome at a 390x844 mobile viewport or on Appetize's
 Pixel 7 / Android 13, so this is a test rather than a proven fix. If the flip survives it, the next
 single change is the WebGL context's high-performance power preference.
- Verified at tier 0 with a 3x device ratio at 390x844: buffer 487x1055, post chain at full buffer,
 race renders upright, no shader errors, HUD correct.
- md5 \`9b8d60f821f0a6942af30c9ea1f64ca9\`, 1,512,591 bytes.
- Android: versionCode 11, versionName 2.1.3, same release key, 2,589,826 bytes, md5
 \`fc1724c3e4e29fb8d8213f3c257e012d\`.

## 2.1.2 - 27 December 2026

The slow-motion fix. On a phone that could not hold 60 fps the race ran in slow motion: each frame's
delta was clamped to 50 ms, so at 15 fps the game advanced 0.75 s of race per second of real time, and
at 5 fps barely a quarter of one. Distance, rivals and the clock all slowed together, which is why it
read as a sluggish race rather than as a bug.

- **Fixed timestep with an accumulator.** The simulation now always advances in slices of 1/60 s taken
 from real elapsed time, so a slow phone plays at the same real-world speed as a fast one.
- **At most four slices per frame.** Anything beyond that is dropped, which caps how far the world can
 jump in one long frame and keeps the game from spiralling on a device that cannot keep up.
- **A hidden tab cannot fast-forward the race.** Raw elapsed time is capped at 0.25 s per frame.
- Measured at a forced 15 fps: simulation seconds per wall-clock second were 0.75 before and 1.00
 after, counting the game's own simulation clock, with the renderer stubbed so the number is not
 about drawing.
- Checked in the fixed-step build: a collision still registers and cuts speed (18.7 to 7.2 m/s), the
 nitro pickup still fires, the finish line still triggers, and a deliberately blocked 500 ms frame
 did not tunnel the car through a rival. The collision checks ran at about 18 m/s; top-speed
 tunnelling is not separately proven.
- md5 \`7b68f23f9f94309e98b3dc709be429f3\`, 1,512,442 bytes.
- Android: versionCode 10, versionName 2.1.2, same release key, 2,589,826 bytes, md5
 \`c0cc70945e9d11fa6b1ee7af7ccf0766\`.

## 2.1.1 - 27 December 2026

The stutter fix. The game was opening every race at its heaviest settings and only stepping down
after a few seconds, which reads as a hang when a race starts.

- **Tier decided from the first frames.** The frame-rate sample window went from 30 frames to 8 and
 the three-second delay before the first decision is gone. The first decision is now conservative:
 the game opens at tier 1 at best and at tier 0 below 50 fps, and only promotes to tier 2 after two
 and a half seconds at 52 fps or better. It never opens at the heaviest tier.
- **Resolution follows the tier.** Device pixel ratio is 1.0 at tier 0, 1.25 at tier 1 and at most
 1.5 at tier 2, so the weakest devices draw a third of the pixels the heaviest path does.
- **Shadow map follows the tier.** 512 below tier 2 instead of always 1024, and the map is released
 so it rebuilds at the new size.
- **Cars are merged.** Each car's static parts are merged into one mesh per material, with wheels,
 exhaust flames, the ground glow and the contact shadow left out because they animate. The player
 car went from 63 meshes to 53 and triangles per frame fell by about 32,000.
- **Trim on the weakest tier.** Ground rings, the headlight cone, the per-car glow and the contact
 shadow switch off below tier 1.
- Measured in a race with four rivals: 197 draw calls and 303,105 triangles before, 124 draw calls
 and 204,834 triangles on the low tier after, with the race canvas at 390x844 instead of 585x1266.
- md5 \`e93c0d1a4bcdd9a1ce19301fa9519505\`, 1,511,691 bytes.
- Android: versionCode 9, versionName 2.1.1, same release key, 2,589,826 bytes.

## 2.1.0 - 27 December 2026

Cars you can tell apart, and a garage that shows what you bought.

- **Fourteen colours.** The palette went from eight to fourteen, including a true white and a lime,
 so two players are unlikely to pick the same paint.
- **Designs.** Every car can now carry one of four body designs: plain, twin stripe, side flash or
 roundel. The design is painted into the car's own texture, so it follows the bodywork in the
 showroom, on the home screen and in the race rather than sitting on top as a decal. The choice is
 saved per car.
- **The preview reads at a glance.** Speed is now a large number above its bar instead of a small
 label inline with it, so the one stat that matters in a race is legible before you buy.
- **What you own is listed.** The preview carries an UPGRADES list showing ENGINE, TURBO, TYRES,
 SUSPENSION, BODY and NITRO with the level bought out of five, or a line naming them when nothing
 is owned yet.
- **Nitro is an upgrade.** NITRO joins the upgrade list, five levels, 900 coins for the first. Each
 level adds a nitro charge at the start of a race, and the race HUD shows the charge as a pill.
- **Landscape garage.** The colour and design rows get their own cell under the preview instead of
 overlapping the stats, and the preview column scrolls on short screens.
- **Fixed before release:** RACE3D.start runs in its own scope and cannot see SAVE. Reading the
 upgrade state there threw on every race start and silently dropped the game to the flat 2D race.
 Values it needs now arrive through its opts object. Any future patch to RACE3D.start must do the
 same.
- md5 \`20a4920745e1aedf037e79e9c78ad012\`, 1,508,629 bytes.
- Android: versionCode 8, versionName 2.1.0, signed with the same release key
 (SHA-256 \`6FCB36E5...DA14F\`), 2,585,730 bytes.

## 2.0.0 - 26 December 2026

The graphics pass: the race now looks like a place rather than a flat ribbon.

- **Sky and light.** The sky is a real scattering model instead of a gradient, so the horizon warms
 toward the sun and cools away from it. Sun shafts reach across the frame when the sun is in front
 of the camera. Chrome and building glass pick up a generated environment instead of a flat colour.
- **Ground.** The asphalt carries a photographed surface with a normal and a height map, so light
 breaks across it. The verge is mottled grass and dirt rather than one flat green, and the terrain
 follows the camera in tiles so it stays detailed far down the road.
- **City.** Blocks are generated by a wave-function-collapse pass instead of being hand-placed: sixteen
 districts around the loop, buildings 14 to 58 units tall, with lit rooms behind the windows so the
 towers read as inhabited at dusk. Trees along the verge.
- **Car.** Bodywork lit by the environment map, banking as a real rotation so the car leans into a
 turn instead of snapping, tyre smoke off the rear wheels under hard steering, and a banded exhaust
 flame that only appears near top speed or on nitro.
- **Speed.** At speed the frame edges pull and streak while the centre stays sharp, and the camera
 opens up about ten degrees, so velocity is felt in the frame rather than drawn on the car.
- Textures ship inside the one HTML file as data URIs, so the game stays a single self-contained file.
- Landscape home fix: the mode cards no longer run off the right edge. The one-column home rule was
 beating the landscape grid rule, so the home was always a single column; the column rule now only
 applies in portrait. The car card and the next-car line also stop sharing one grid cell, so the
 card no longer covers the next-car text, and the car preview fits the card in landscape.
- md5 \`5929b2cd7b3823d3483ab393204a4f87\`, 1,501,843 bytes.
- Android: versionCode 7, versionName 2.0.0, signed with the same release key
 (certificate SHA-256 \`6FCB36E5...DA14F\`), 2,585,730 bytes, md5 \`b22cb5931b9f791a6d4397fc905b73fc\`.

## 1.8.0 - 26 December 2026

Findability pass: the head of the page now says what the game is.

- New title, description, keyword meta, Open Graph tags and a canonical link, so a search result or a shared link
 shows the game and its genre instead of a bare page title.
- No game code changed from 1.7.9. md5 \`d56d2ded149c29a34b876d59e9796c6c\`, 1,188,090 bytes, verified byte-identical
 against the served file.

## 1.7.9 - 26 December 2026

The stage banner carries the target.

- "STAGE 2 - CROSSTOWN - 2.0 KM - BEST 2:25.2", so the time to beat is visible before the countdown.
- md5 \`2d710188...\`.

## 1.7.8 - 26 December 2026

Beating a stage best now pays coins.

- +20 for a first record and +40 for beating an existing one, shown on the result card as "NEW BEST 1:31.9 +40 BONUS".
- md5 \`b275851a...\`.

## 1.7.7 - 26 December 2026

Stage bests, and a comeback shield for a run that goes badly.

- Each stage now saves its best time and the result card shows BEST or NEW BEST against it.
- Failing to clear a stage marks the save, and the next race starts with a shield, shown as COMEBACK SHIELD NEXT RUN.
- md5 \`64002de9...\`.

## 1.7.6 - 25 December 2026

Fix: one car file crashed the loader.

- \`supercar.glb\` declared no textures array while its materials referenced texture indices 2, 4, 7 and 10, so the
 loader threw while reading textures and the car could not be used. It was dequantised to float, the dangling
 texture references were stripped, and factor colours were set for carbon, chrome, glass and mesh. 2.42 MB to
 1.49 MB.
- Verified on the live page: every model parses, no load failures, the supercar appears in the garage and on track.
- md5 \`c4763814...\`, supercar md5 \`b6a8c8a8...\`.

## 1.7.5 - 25 December 2026

Fix: seven of the eight car files were missing from the site.

- Every car file except \`classichq.glb\` had been returning 404 since 1.7.3, so the race quietly fell back to the
 built-in van. All eight models and \`studio.jpg\` are now in the repository and serve 200.
- md5 \`56e95933...\`.

## 1.7.4 - 25 December 2026

The race module was rewritten by an AI pass, then reviewed and corrected before it went near the build.

- The whole \`RACE3D\` module was regenerated and checked line by line. It keeps the same public surface (22 members)
 and makes no network calls, so nothing else in the page had to change.
- Three corrections on top of it: paint metalness, environment intensity and clearcoat were tuned down; pearl and
 glint were reduced; the cabin was rebuilt as a glass box under a painted roof with A, B and C pillars, which is
 what the pale see-through lid actually was.
- The pale mint that had been blamed on the new module was the live build's own merged swatch, not the module.
- \`RACE_BUILD\` and \`RACE_BUILD_DATE\` were added to the page, so a build can be identified by reading the served file
 instead of guessing from a screenshot.
- md5 \`0c34a07d...\`.

## 1.7.3 - 25 December 2026

New player body, and the garage staged properly.

- \`cars/classichq.glb\` is a higher-detail coupe converted offline: 45,266 triangles, 945,764 bytes, md5
 \`1c347597d4aecdae4f5f8addca31a2ce\`.
- The garage now rests at a front three-quarter view instead of a flat side-on turntable.
- Paint is single-sided, the merge is skipped for bodies with eight or more materials, the race paint value is 1.52,
 the rear trim is dark matte and the grille is darkened by hand.
- md5 \`bb7ff0dec3549f717ec9812632aefa06\`.

## 1.7.2 - 25 December 2026

Hotfix: the suggestion box script never ran.

- One closing brace was missing after the \`.catch(...)\` in the send handler, so the whole suggestion block failed to
 parse. It was broken in 1.7 and 1.7.1 as well.
- One brace added. Every script block on the live page now passes a syntax check individually.
- Verified in the page: the box opens, the handler runs, the validation guard answers.
- Not verified: a completed submission through the form service end to end.
- md5 \`8158300a97746b1c0e2f408f0dec9dc7\`.

## 1.7.1 - 25 December 2026

Hotfix: the player's car was rendering black.

- Cause one: the player's car was the only car built through the material merge, which bakes part colours into a
 vertex attribute, sets the material white and multiplies. On this body the attribute came out all zero, so white
 times zero gave a black shell. Rivals skipped the merge, which is why only the player looked wrong.
- Cause two: the paint rule tested a single material name, but imported bodies carry an array of materials, so the
 body panel was skipped even unmerged. The white-livery tint rule had the same blind spot.
- Also fixed: the menu backdrop was handed a colour object instead of a hex, which made the garage car black; and
 imported bodies have their origin at the centre, so the van rode 1.3 units under the road.
- The player's car now skips the merge, both paint rules handle arrays, the backdrop gets a hex, and every imported
 body is measured and offset so it sits on the road.
- Verified on the deployed bytes: shell \`#4deaff\`, \`vertexColors\` false, four rivals at min y 0, no load failures,
 suggestion box and ad slot intact. md5 \`710b5f8d0e63fb288d407b9ae8d9575c\`.

## 1.7 - 25 December 2026

The environment and lighting pass, a matched grid, the van, a loader that fails loudly, and a play gate.

- Lighting and environment: shadows, fog, kerb tone and a lower sun; the race and the garage now share one look.
- Rivals use the player's own body, so the grid matches instead of mixing shapes.
- The box truck replaced the placeholder van.
- The model loader is hardened: three retries, failures recorded on the page and logged loudly, and the race still
 starts on the built-in van. Verified by deleting a truck file on purpose.
- A play button gates the cold start so the first frame is not a half-loaded scene.
- Perf readout removed from the live page.
- md5 \`716deab588c8967ce421dc5bb28cbb08\` after the ad tag was removed from the live file.

## 1.6.1 - 25 December 2026

Typing in the suggestion box works, and the boost pads stopped costing draw calls.

- Typing fix: both global keydown handlers, the 2D one and the 3D race one, called \`preventDefault\` on driving keys
 without checking where the keystroke was going, so w/a/s/d, the arrows and space were eaten inside the suggestion
 textarea. A focus guard now skips input, textarea, select and contenteditable in both handlers, and in the 3D keyup.
- Verified with real key events through the debug protocol: the same typed string came out as "unyrive2." before the
 fix and "a sunday drive 2." after it, in portrait and landscape; driving keys are still captured once the box is
 closed; the touch path was tested at 390x844.
- Pads: all seven boost pads now draw in three instanced meshes instead of one each. In-frame delta 140 vs 137.
- Merged meshes now only cast a shadow if their parts did.
- Live file md5 \`592a795ea67b63783db9dc6cda44b8e6\`, verified by download after the deploy.

## 1.6 - 19 December 2026

Saturday update: the accessibility fix, one real win for slow machines, and the first APK since the key changed.

- First-run card: the container was marked \`aria-hidden="true"\`, so a card a player must act on was invisible
 to screen readers and to accessibility tooling. The flag now follows the card (\`false\` while it is up,
 \`true\` once it is dismissed).
- Slow devices: after the first three seconds of the 3D race, if the measured frame rate is under 40 the
 renderer drops to 1x pixel ratio once and stays there. High-DPI phones were paying 2-2.25x the pixels for
 no visible gain at phone size, which is the cheapest honest win for a weak phone or a portal's test laptop.
 A fast device is untouched.
- patch_v17.py is the script for both changes. Verified in headless Chrome at 390x844 and 800x450, and on the
 live page at 800x450 (stage 1 drives, van and coupes, HUD legible).
- APK: rebuilt as versionName 1.6 / versionCode 5 and signed with the release key in the studio Drive
 (certificate SHA-256 6FCB36E5...DA14F). The wrapper, icon and dex are the ones that already ran on the phone;
 only the manifest version and the bundled index.html changed. NOT device-tested this cycle - there is no
 Android device or emulator in the workspace, so it was checked structurally (signature, badging, asset size,
 resource ids) and nothing more. Because the signing key changed, the old app must be uninstalled once before
 this one installs.

## 1.5b - 18 December 2026

The fix for a regression 1.5 shipped with, and the reason the light race now announces itself.

- Broken 3D race (fixed): 1.5 tinted the player's marker ring with \`ringTex("#ffe0b0")\`, but \`ringTex\`
 takes an rgb triple, so the call threw on the first frame of the 3D start and every player dropped
 into the top-down race. The call site is now \`ringTex(hexRgb("#ffe0b0"))\`.
- The 3D start can no longer fail silently: \`startRace3D\` checks for a real WebGL context and wraps
 the 3D start in try/catch, so a device without WebGL, or any error while starting, shows
 "3D is not available on this device - running the light version" and starts the light race. The
 1.5 hook only tested \`window.RACE3D\`, which is always defined, so it never fired.
- Van: its rear glass plane lay flat across the roof and read as a hole. The van now skips that pane
 (\`rearGlass: false\`) and its roof line is lower, so it reads as a boxy van beside the coupes.
- Patch scripts: \`patch_v14c.py\` (ring call site), \`patch_v15.py\` (van), new \`patch_v16.py\` (WebGL
 guard and the wrapped 3D start). Build with \`apply.sh\` then the patches in order, then \`build.py\`.

## 1.5 - 18 December 2026

The last three things a portal tester notices, plus an honest notice when 3D is unavailable.

- First-run control overlay: on the first visit the game shows HOW TO PLAY once - arrow keys or A/D
 to change lane, SPACE for nitro, drag on a phone - and a GOT IT button. It is remembered in
 localStorage, so it never appears again, and any key or a tap outside dismisses it.
- Traffic silhouettes: a tall boxy van joins the coupe and the boss car, so the road is no longer one
 shape in different colours. The van is a real body profile in race3d (MODEL.van has no glTF model,
 so it is built procedurally), not a scaled coupe.
- Menu panels: the clay-blue gradient is gone. Cards, tiles, chips and seats are warm ember now, with
 a hairline warm border, so the interface belongs to the Sunset Run art instead of fighting it.
- WebGL notice: when the 3D scene cannot start and the game drops to the 2D lane-dodger, a small
 banner says "3D is not available on this device - running the light version" for six seconds. A
 tester is never silently shown a simpler game.
- patch_v15.py is the script; anchors asserted. build.py still produces the shipped file.

## 1.4 - 18 December 2026

Art direction pass and the portal quality checklist. Same game, same pipeline; the 3D race,
the dodging mode, keyboard and touch controls and the CrazyGames SDK are untouched.

Art direction: "Sunset Run". The neon cyber-city is gone. The highway is now one desert road at
three times of day - golden hour, magenta dusk, blue night - and the sky, fog, ground, asphalt,
lane dashes, roadside light streaks and the sun itself move together with the stage, so each
stage reads as a different hour rather than a different skin. Buildings are dark silhouettes with
warm lit windows instead of neon cyan and pink slabs. New players start on the Sunset HUD theme so
the interface matches; the theme picker still offers all six.

Start screen: the plain title is now a lockup - WEAVE solid, a small OR chip, WRECK outlined in
ember, a four-segment rule under it and the tagline "SUNSET RUN - SIX CARS - THREE STAGES".
The RACE tile says the same thing.

HUD: the capsules are gone. Score is heavier with a warm rule under it, the multiplier is a squared
ember chip, coins sit under a hairline divider, and the in-race readouts (stage, position, speed,
nitro, distance) are small squared chips in warm glass instead of blue pills. The player's marker
ring is warm headlight now instead of a cyan puddle.

Portal checklist items fixed:
- Legibility at 800x450 and 821x462: readouts never go below 10px, and the progress bar keeps its
 height at 450px. Checked by screenshot at 800x450.
- Safe area: the race HUD and the home panel now pad with env(safe-area-inset-*) on all four edges,
 for the CrazyGames mobile app.
- Rewarded-ad parity: the "revive for 250 coins" path is a full-size button matching the watch
 button in size, font and weight, only quieter in colour. It was an underlined text link.
- Weak hardware: detectLowEnd now also returns true on software rendering (SwiftShader, llvmpipe,
 a missing WebGL context, MAX_TEXTURE_SIZE under 4096) instead of only on low memory or cores, so
 the light path starts light rather than waiting for the fps watcher.

Build: \`build.py\` splices src/track.js, src/race3d.js and src/game.js into the shell and writes
dist/index.html. The three modules are committed at the repo root as well, so the shipped file can
be rebuilt from readable sources. patch_v14.py (art, logo, HUD), patch_v14b.py (checklist) and
patch_v14c.py (marker ring) are the scripts that produced it, all anchor-asserted.

## 1.3.1 - 16 December 2026 (site)

Suggestion box, on all three surfaces from one file.

- The home panel has a SUGGEST button under the Android download button. It opens a one-field form -
 what you want in the game, plus an optional name - and posts to a Web3Forms key (form "Weave or
 Wreck suggestions", account sarthakgarg.0505@gmail.com) that mails the studio. The box lives in the
 single \`index.html\`, so the site, the itch build and the Android app all carry it; the app shows it
 whenever it is online, because that is the live page.
- Junk control, in the page and on the service: a hidden field only a bot fills, a minimum length,
 links refused, a delay so the form cannot be fired the instant it opens, one message a minute per
 browser, and Web3Forms' own spam filter. A sender may stay anonymous (no account, no email), but
 nothing readable means nothing is sent, and a submission with no usable suggestion in it is
 ignored at the studio end.
- \`patch_v13.py\` is the script that added it: asserted anchors, no hand edits to the 1.6 MB file.
- Root domain fixed: \`https://weaveorwreck.github.io/\` returned 404, because the repository is
 \`weave-or-wreck\` and GitHub Pages serves a user site from a repository named
 \`weaveorwreck.github.io\`. That repository now exists and holds one 1 KB page that redirects to
 \`/weave-or-wreck/\`; checked in a browser at phone size, it lands on the game.

## 1.3 - 16 December 2026

One ad, and only where it belongs.

- Social Bar and the 300x250 interstitial are gone. The network served scare-copy and casino
 creatives in both, which is not acceptable on this game. The only ad left is the 320x50 banner
 fixed to the bottom of the site page (Adsterra unit 32898966).
- APK: versionName 1.3, versionCode 4, same release key. When the phone is online the app opens
 https://avirgarg5.github.io/weave-or-wreck/?app=1 and plays there, so the ad comes from the
 approved domain. When it is offline, or the page does not load within 7 seconds, it plays the
 bundled copy at \`file:///android_asset/index.html\`, which contains no ad code at all. The bundled
 copy is the 1.1 game file unchanged, so the app is fully playable with no network.
- \`?app=1\` hides the ANDROID APP download button inside the app.
- \`ad.html\` is retired: it is now a redirect to the game, so no ad-only page sits on the site.

## 1.2 - 16 December 2026

Ads are live on both surfaces. Every tag below is a real Adsterra unit created against the approved
site \`weaveorwreck.github.io\` (website id 6285791); no placeholder tags remain anywhere in the build.

Site (\`index.html\`):
- A 320x50 banner strip fixed to the bottom of the page (unit 32898966, key
 \`ff97c95c78046e232e10a59b5588ff5a\`) and the Adsterra Social Bar (unit 32898965).
- The home panel gets 60px of bottom padding so the strip never covers the mode tiles.

APK:
- versionName 1.2, versionCode 3, signed with the same release key as 1.0 and 1.1.
- The game itself is still the same offline single file: no network needed to play.
- Every 3rd run, the app opens its ad WebView on \`ad.html\` in this directory, which carries the
 300x250 banner (unit 32898967, key \`d9bcc1382aec526fb174179897c404d6\`). The ad is loaded from the
 live https site rather than from the local file, because an ad tag served from \`file://\` has no
 origin for the network to serve against.
- The ad can be closed after 5 seconds, and a 30-second native timeout closes it no matter what, so
 a failed load can never trap the player.

Files:
- \`ad.html\` - the page the app's ad WebView loads (300x250 + CLOSE).
- \`patch_ads2.py\` - takes the unit tags as JSON and regenerates \`index.html\`, \`ad.html\` and the APK
 asset, asserting each anchor. Use it, do not hand-edit.

## 1.1 - 16 December 2026

Game:
- Portrait is a real mode, not a rotated canvas. The app now follows the phone's orientation
 (\`fullSensor\`), the home panel stacks its mode tiles full width instead of clipping them, and the
 chase camera in portrait is higher, further back and follows the car sideways, so the full width of
 the road reads on a tall screen.
- Road: the track was eight tight 180-degree hairpins joined by roughly 55 m of straight, which read as
 one bend straight into the next. It is now two wide sweepers (radius 78 / 92 / 108 m by stage) with
 ~300 m straights between them, and the highway is wider: HALF 7 -> 8.6, so each of the four lanes is
 4.3 m instead of 3.5 m. There is room to weave now.
- Cars: the body paint is a clearcoated physical material with the generated sky environment reflecting
 in it, glass is darker and glossier, and trim is proper metal. Shapes, names and garage behaviour are
 unchanged.

APK:
- versionName 1.1, versionCode 2, signed with the same release key as 1.0.
- Orientation unlocked (\`fullSensor\`), so the app rotates with the phone.
- Ad slots are wired but inert: an interstitial every 3rd run, rewarded ads on the game's own
 2x-coins and revive buttons, all switched on by pasting a network tag into the config block in the
 page. Nothing loads until that tag exists.

Site:
- The home panel has an "ANDROID APP" button that downloads the APK from this same directory.

## 1.0 - 16 December 2026

- First Android build: the single-file game wrapped in a WebView, offline, signed, 477 KB.
- Added to itch.io (browser build) and the site; APK download button added.
- Known at the time and fixed in 1.1: landscape-locked, tight hairpins, flat car paint, clipped
 portrait home panel.

