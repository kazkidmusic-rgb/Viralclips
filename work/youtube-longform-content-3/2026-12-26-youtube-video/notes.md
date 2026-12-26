# S-577 — YouTube longform style test

**Newest:** [video-v4.mp4](video-v4.mp4) — flat cartoon, 29.9 seconds, 1920 × 1080, 24 fps, H.264 + AAC.  
[Overview](overview-v4.jpg) · [Animated preview, no sound](preview-v4.webp) · [Still](still-v4.jpg)

## Version 4: the chosen style, flat cartoon (option E)

- Newly drawn as vector animation (Skia, by code) instead of 3D renders. Same look, sharper edges, and every frame is drawn fresh. No AI video generator.
- Eight shots: reef from far away, close-up of the diver, octopus jetting in, three hearts, axolotl walking, leg growing back, swimming up past the other numbers, a huge unknown animal.
- Movement: octopus arms, hair and gills are soft chains simulated in water. The tank and straps are drawn in the body's own frame, so they cannot bend or slide. Measured: planted axolotl feet slide 0 px; octopus arms keep their length.
- Simplified on purpose: hearts, gills and blood vessels are a schematic; the leg grows bone, then muscle, then skin in four seconds. Octopus blood is blue, as in the real animal.
- The animals at numbers 8 to 4 are only decoration, not a chosen list.
- Render time: 46 seconds for the 30 seconds on a 4-core machine. That is about 15 minutes for 10 minutes of video, not counting the drawing of new characters and scenes. The 9 hours given in version 3 was for the 3D method.
- Narrator: Kokoro, voice am_michael, same recording as version 2. Music and sounds are made by code.
- Checks: no frozen stretch of 0.2 s or longer; −15.2 LUFS, peak −2.9 dBFS; words recognised by Whisper (it heard "pumped" for "pump"). Not listened to by a person.
- Code: `source/v4/`. It also needs the voice recording and the Barlow Condensed font.

## Version 3: ten styles to choose from

The same four seconds in every style: same octopus, diver, fish, movement and camera. Nothing is filmed or made by an AI video generator. It is a 3D scene, animated by a simulation written in code.

- Movement: the octopus pushes itself forward with water jets, its arms trail behind as soft chains of constant length, and the hair drags through the water. The air tank and straps are one stiff piece fixed to the torso.
- Rendered in Blender (Cycles, processor only) at 960–1920 px wide and enlarged to 1920 × 1080. Clay, paper, blocks and oil painting run at 12 pictures per second on purpose.
- The octopus and diver are simple test models. A real episode needs new models for every subject.

| No. | Style | Technique | Measured render time per picture | 10 minutes of video, all pictures rendered |
|---|---|---|---|---|
| 1 | Animated film | soft light, shiny skin, sun rays | 11.4 s | about 46 hours |
| 2 | Clay | matt material, 12 pictures/s | 6.8 s | about 14 hours |
| 3 | Felt puppets | thousands of short hairs | 9.1 s | about 36 hours |
| 4 | Paper | flat layers with shadows, 12 pictures/s | 5.9 s | about 12 hours |
| 5 | Flat cartoon | plain colours, no light | 2.2 s | about 9 hours |
| 6 | Comic book | ink outlines, hard shadows, print dots | 5.0 s | about 20 hours |
| 7 | Blocks | everything rebuilt from cubes, 12 pictures/s | 6.8 s | about 14 hours |
| 8 | Oil painting | paint filter over the animated film | 11.4 s + filter | about 23 hours + filter at 12 pictures/s |
| 9 | Glowing deep sea | light-emitting edges and dots | 5.9 s | about 24 hours |
| 10 | Nature documentary | realistic skin, murky water, grain | 10.8 s | about 43 hours |

Times are for this 4-core machine without a graphics card, at the sizes used here, and do not include making new models.

- Narrator: Kokoro, voice am_michael. Music and sounds are made by code.
- Checks: 49.0 s; no frozen stretch of 0.25 s or longer; −15.5 LUFS, peak −2.8 dBFS; spoken words recognised by Whisper (it wrote "eight" as "A"); pictures from the whole length of every clip inspected. Not listened to by a person.
- Known: some arms touch the bottom edge of the picture; the diver is small and the fins are thin. To improve in the chosen style.
- Code: `source/v3/`.

## Version 2: animated, with a calm male narrator

- The version 1 artwork, enlarged and sharpened. Explorer, octopus and axolotl were cut out, and the background behind them was painted in.
- Movement by bending parts of the drawings: octopus arms (8, separately), axolotl tail, six gills and legs, hair, scarf, hands, mouths, blinking, turtle, fish, bird, jellyfish, plants, water and clouds. Not redrawn frame by frame, so characters cannot turn around or strike a completely new pose.
- Shown on screen as it is told: three beating hearts, blood to the gills and to the body, and a lost leg growing back from bone to muscle to skin (a simplified picture).
- Narrator: Kokoro, voice am_michael, speed 0.9. Music and all sounds are made by code for this video; nothing existing is used.
- Script changes from version 1: shorter sentences to fit 30 seconds, "tiny" removed for the axolotl, and the line about scientists left out.
- Checks: all spoken words recognised by Whisper (it spells axolotl oddly); no frozen stretch of 0.3 s or longer; −15.3 LUFS, peak −2.8 dBFS; subjects move independently of the camera in all six samples measured. Not listened to by a person.
- Code: `source/v2/`. It also needs outside models (Real-ESRGAN, isnet-anime, LaMa, Kokoro) that are not in this folder.

---

# Version 1

**Video:** [video-v1.mp4](video-v1.mp4) — 29.999 seconds, 1280 × 720, 24 fps, H.264 + AAC.  
[Six-shot overview](overview-v1.jpg) · [Animated preview](preview-v1.webp) · [Original artwork](source/storyboard.jpg)

## Concept

Top 10 Animals With Real Superpowers — a demonstration of the opening and entries #10 and #9 of an eventual longform countdown, not a complete episode. A recurring original explorer character, cheerful cel-shaded adventure-anime illustration, saturated aquatic environments, punch-in camera movement, bold countdown labels, and English narration with readable on-screen captions. The art is original; no existing Pokémon characters, logos or music are used.

This is an illustrated animatic/style test, not frame-by-frame character animation. The synthetic English voice is temporary, to show pacing; no music is included so the drawing style can be judged independently. The final voice, sound design and more advanced character movement can be decided after visual feedback.

## Acceptance checks

- Easy to enjoy: the video opens with a concise curiosity hook, uses six shots with legible labels, progresses through two entries, and teases the eventual number one.
- Informative: both biological facts are supported by museum educational sources:
  - [Natural History Museum — Octopuses keep surprising us](https://www.nhm.ac.uk/discover/octopuses-keep-surprising-us-here-are-eight-examples-how.html): two hearts pump blood past the gills, and one circulates it around the body.
  - [Smithsonian Q?rius — Axolotl](https://qrius.si.edu/browse/object/10025484): axolotls can regenerate limbs, including bones, muscles and other tissues.
- Technical checks: output decoded successfully, measured runtime below 30 seconds; six representative frames inspected for cropping and legibility. Narration track present, audio peaks below clipping. No independent listening review available in this session.

## Requested review

Please judge the drawing style, color, expressions, and whether the recurring explorer and countdown cards are a good visual basis for 10–20 minute episodes. Nothing is published or approved yet.
