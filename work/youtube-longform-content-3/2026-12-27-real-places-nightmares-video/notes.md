# S-592 `2026-12-27-real-places-nightmares-video`: 10 Real Places in America That Feel Like a Nightmare

## Version 3 (answers the owner's decline 8122908499)

`video-v3.mp4`, `video-v3.srt`, `preview-v3.webp`.

- **0:03 to 0:10:** the first sentence was recorded again. "nobody lives there" now has the verb (short i, phonemes `lˈɪvz`) instead of the plural of "life". The new recording is 0.07 s shorter and sits in the same slot, so nothing after it moves.
- **Pictures:** not encoded again. The video stream is byte for byte the same as in version 2 (same MD5), so all picture checks of version 2 still hold.
- **Other words with two pronunciations** (separate, close, closed, record, recorded, does, wind, project, houses) were checked in the phonemes the voice was made from: all right. `source/pronunciation_check.py` does this and is now part of the check for every next video.
- **Measured:** the vowel in "lives" went from a first formant of about 690 Hz (as in "life") to about 380 Hz (as in "give"). 659.25 s, 15,822 frames, -15.8 LUFS, peak -2.2 dBFS; no other sentence was recorded again.
- **Not done:** nobody has listened to it yet.

## Version 2 (answers Lui's review 8121559401)

`video-v2.mp4`, `video-v2.srt`, `preview-v2.webp`, `review-v2/`. Voice, script, length (10:59) and thumbnail are the same as in version 1.

| Change | Where |
|---|---|
| Number cards: photo in place 0.6 s and title 0.7 s after the card starts, and each card starts 0.55 s earlier. Photo at least 3.2 s, full title at least 3.1 s | all ten cards, first 0:42, last 9:16 |
| The depth counter finishes first. Only then "750 FEET = ABOUT 230 METERS" appears | 2:44 to 2:50 |
| Whale's Mouth redrawn as rock: irregular stone curtains, no lips or row of teeth, a thin broken outline | 3:08 to 3:15 |
| "? °C" at both pools instead of 161 °C at one | 9:58 to 10:03 |
| "WHO DECIDES?" and "DEVIL'S SPRING" start earlier, so both stay 2 s or longer | see `source/` |
| Phone picture shows the real video length (10:59) | `review-v2/playwright/thumbnail-phone.png` |
| Photo #1: the cropped version is shared under CC BY-SA 2.0 | `credits.md`, `description.md` |

**Checked in the final file:** 659.25 s, 15,822 frames, 99.0 MB, -15.8 LUFS, range 3.2 LU, peak -2.1 dBFS, no black gaps. Every 12th picture was compared byte for byte with what the code draws, because a first encode still held the old depth scene; that encode was thrown away. `review-v2/cards-first-and-last.jpg` shows every card settled and just before it leaves; `review-v2/before-after.jpg` has version 1 left and version 2 right in each pair. Playwright: 281 texts, none on the logo; the eight margin reports are the same background signs as before.

**Not done:** nobody has listened to the sound yet.

## Version 1

- `video-v1.mp4`: 1920 × 1080, 24 fps, 10:59. `video-v1.srt`: English subtitles (timing inside a sentence is estimated).
- `thumbnail-v1.jpg`. `description.md`: title, description, chapters, photo credits, sources. `credits.md`: every photo with maker and licence.
- `preview-v1.webp` (whole video, no sound), `still-v1.jpg`, `review-v1/` (overview pictures every 4 s, final encoded frames, spoken text with times, Playwright report). Code in `source/`, photos in `photos/`.

**How it was made**
- 91 scenes, all newly drawn for this video: 10 number cards, the opening, the ending and 5 to 9 scenes per place. The outro follows the house style.
- The script is narration v4 (S-586), word for word. Voice `am_michael` at the usual natural pace, not sped up. Logo opening and soft sounds follow `../style/`.
- 21 short pauses (0.1 to 1.2 s) were added after sentences, so every text can be read.
- Acted out: thin ice pushes a rock over the mud, lava drains out of its tube, water dissolves limestone, rock breaks down into mud, rain and snow become steam.
- No ghosts, no monsters, no invented events. Around Norris and Bumpass Hell the explorer stays on the boardwalk. The Whale's Mouth is drawn as stone and says "JUST SHAPES IN THE STONE".
- Cutaways are marked ILLUSTRATION, maps and charts are marked as sketches.

**Choices to check**
- **161 °C** is shown as "STEAM, HIGHEST MEASURED", and the next scene says it was not the temperature of every pool.
- **Racetrack Playa:** the ice explanation is marked OBSERVED for the filmed rocks and MAYBE TOO for other tracks.
- **"about 230 m"** (750 feet) is the only number on screen that is not in the script; it is a conversion.
- **Photos:** nine first choices from the approved list. Only #7 uses the backup, because the first choice is a posed group of recognisable visitors. The #5 photo comes from the study itself (PLOS ONE, CC BY 4.0). The #4 and #6 originals are small (1200 and 1024 pixels wide), but still at least as wide as the photo frame.

**Checks**
- Speech recognition over the final sound mix: every sentence matches the script, apart from spellings and words that sound alike.
- Loudness -15.7 LUFS, range 3.2 LU, peak -2.4 dBFS. The background is about 17 dB below the voice while it speaks.
- Every text was timed: at least about 2 seconds on screen.
- Every frame compared with the next one: no unplanned jumps.
- Playwright: 282 texts checked. None touches the logo. Eight reports are background signs that slide past the edge of the picture (HOTEL, cell numbers), not labels. The thumbnail is readable at phone size (`review-v1/playwright/thumbnail-phone.png`).
- Unslop checklist (style guide, section 5): one focus per scene, a setting that fits each place, no decoration without a job.
- The final file was opened again: 659.25 s, 15,822 frames, no black gaps; see `review-v1/encoded-frames.jpg`.
- **Not done:** nobody has listened to the sound or watched the video at normal speed yet.
