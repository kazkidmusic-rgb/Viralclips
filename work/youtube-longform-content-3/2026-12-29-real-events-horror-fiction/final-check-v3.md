# Final check · S-614, video-v3

**File:** `video-v3.mp4`, 615.667 s (10:16), 14,776 frames, 24 per second, 63,197,828 bytes
**SHA-256:** `d45c487a7f02213b235512e80473b4c67cdd80d3f76f0dda62bc68ddfdb42709`
**Checked by:** the builder (Claude), 29 December 2026. Version 1 was checked by Lui ([review](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8194462576)). Lui also rechecked version 2 ([recheck](https://github.com/kazkidmusic-rgb/Viralclips/pull/1#issuecomment-8196088972)) and asked for one more repair, at 4:14. Version 3 has it. Everything else is the same as in version 2, and the sound is byte for byte the same.

**Nobody has listened to this video.** Everything about sound below is measured.

| S-605 point | Outcome | Evidence |
|---|---|---|
| 1. Sizes | good, with a limit | Adults are the measure: 1.70 to 1.75 m, a design choice. Every enlarged thing now says so in the picture: windshield 0:26, pits 0:36 and 1:12, tree disc 3:31, meat 4:14. Maps and the ship in the background are not to scale |
| 2. Depth and overlap | good | Checked on the overview and larger stills. The only texts that overlap are the five posters at 9:33. That is meant: each one is readable before the next covers it |
| 3. Movement | good, with a limit | One moment stays nearly still for more than 2.5 seconds: 4:33 (3.0 s, the examiner thinks). Changed scenes: viewed about every 0.6 to 0.75 s, and grip and support measured from the drawing code, see below. Unchanged scenes weren't measured that way |
| 4. Music | measured | Own music, a different theme per case. -16.3 LUFS, LRA 2.7, peak -3.4 dB, about 14 dB below the voice. A person has to hear whether it feels right |
| 5. Voice and pauses | measured | Speech recognition on this exact sound (it is the same in version 2 and 3), all 106 sentences: [asr-final-mix.json](review-v3/asr-final-mix.json). 86 are equal word for word. The other 20 are listed below |
| 6. Picture and story | good | Each scene compared with its sentence |
| 7. Text and logo | good | Playwright: 371 texts, none on the logo or outside the margins. Thumbnail tested at phone size |
| 8. Subtitles and story | good | Exactly narration v6. 148 subtitles, at most two lines |

## Grip and support, measured (S-610)

`scene_check.py` now runs. It did **not** run for version 1: the drawing code had no marks, and that was missed before the first full video. Result, sampled every 0.042 s, which is about one frame: 7 rules, 0 failed, 0 not tested ([output](review-v3/scene-check-v3.txt), [list](source/scenes.json)).

| Time | Rule |
|---|---|
| 0:03 | The microphone pole stays in both hands |
| 6:38 | The plank stays in the hand until the cut |
| 7:01 | One hand always holds a rung while the other moves |
| 7:06 | The crate rests on the ice |
| 9:21 | Both coins stay in the hand until they are let go |
| 9:30 | The wagon wheels touch the ground |

All other scenes are listed as "checked by eye only". The rules measure the drawing, not whether a scene looks real.

## Repaired after Lui's review of version 1

| Time | Now |
|---|---|
| 0:03 | The microphone pole lies above the operator's head, in both hands |
| 0:21, 9:54 | Ten flat picture cards with a soft light. No shelf, nothing rocks |
| 0:26 | The windshield is a framed drawing with ENLARGED DRAWING |
| 0:36, 1:12 | ENLARGED VIEW from the first moment. No measurement in the label |
| 3:31 | Framed diagram, drawn by us. TREE RINGS CAN DATE FIRE SCARS stays for about 3.5 s, 1780 for 2.5 s |
| 4:14 | New in version 3: a framed drawing of its own, so nothing vanishes from the yard. SOME REPORTED PIECES: ABOUT 5 CM ACROSS is there from the first frame, for 2.5 s |
| 4:53, 5:31 | The rain scenes show the yard from the other side. The same woman, in the same dress, gets wet, and so does the ground |
| 6:38 | He puts the plank upright against the hut. Then a cut to the finished hut from another place, with LATER |
| 7:01 | He really climbs now, rung by rung. In version 1 he hung still, which the review didn't mention |
| 7:06 | New view. The crate lands on flat ice in front of the ship, and a man guides the rope |
| 7:11 | ALMOST 38 YEARS FROM LOSS TO LAST SIGHTING, marked as a symbolic drawing |
| 7:29 | The ship is a framed symbol |
| 9:21 | A hand holds the coin above the slot and lets it go |
| 9:27 | No cloth. First an office, then a cut to the wagon outside, with shadows under the wheels |
| Number cards | Number and picture are already on the page when it turns. The light now changes less often there |
| 6:31, 7:01 | Baychimo follows the guide of the Hudson's Bay Company Archives. Only these two sentences were recorded again, with the same words and times |

## The 20 sentences that speech recognition wrote differently

- 12 are only spelling, such as 15,000, 33, 25th, "search lights" and "archeologist".
- 6 have a name: Bovee, Kusian, Changanasserry, Trentepohlia, Mattoon and Baychimo (twice).
- 2 have an ordinary word: "particle" for *particles* (5:17) and "called" for *caught* (6:17). One Baychimo sentence also has "eyes" for *ice* (7:01). That is no proof of a mistake, and no proof that it is right. A person should listen to these three moments and to 6:31, where the program wrote "Beitjime will" for *Baychimo*. On the voice alone, without music, the same program wrote "the cargo ship Beechaimo got stuck", so the extra "will" is probably the program's guess. That is a measurement, not hearing.

## Limits

- **Flashes** at 1920 x 1080, every frame: at most 3 in any second, only in seconds 1, 3 and 4. That is the fixed, approved opening. After it the most is 2. Red at most 1 (second 33). Version 1 also had 3 in seconds 30, 235, 236 and 283. This is our own measurement and no guarantee.
- **Names:** no source found for Bovee, Kusian and McCurdy. Changanasserry and Trentepohlia are approximations.
- **The end screen** has three places that are complete for about 7.5 s. The fit wasn't checked in the owner's Studio.

Measurements and overviews: [review-v3](review-v3).
