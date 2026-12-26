# S-577 — YouTube longform style test

**Newest:** [video-v2.mp4](video-v2.mp4) — 29.9 seconds, 1920 × 1080, 24 fps, H.264 + AAC.  
[Overview](overview-v2.jpg) · [Animated preview, no sound](preview-v2.webp) · [Still](still-v2.jpg)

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
