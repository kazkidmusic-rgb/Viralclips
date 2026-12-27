# S-594: ready-made parts and saved scenes

Everything is in [`style/production-kit`](../style/production-kit/README.md). Tested on the same video as the old way: S-592 version 2 (10:59, 91 scenes). No approved file was changed.

## Time, same video, same 4-core machine

| | Old way | New way |
|---|---|---|
| Whole video | about 16 min (344 s drawing + 615 s encoding) | about 10.5 min (602 s pieces + 24 s joining) |
| Correction in one scene | more than 10 min (615 s encoding, plus drawing) | 39 s, including joining |

- The first full run of the new way stopped at the join because of a bug in the scene keys (`intro.py` changed the keys of 15 scenes). Fixed; the pieces were good, so the 602 s is that run and the 24 s join was timed separately.
- The old 615 s was measured on the same video earlier the same day. Some small jobs ran beside these measurements, so read them as rounded numbers.
- This is computer time only. Writing scenes, choosing photos, checks and reviews take the same time as before.

## Is the video the same?

| | Old | New |
|---|---|---|
| Size, speed | 1920x1080, 24 fps | the same |
| Frames | 15,822 | 15,823 |
| Difference from the drawn frames (PSNR, average / worst frame) | 46.3 / 33.6 dB | 44.4 / 34.0 dB |
| Around the 89 joins (3 frames each side) | 45.7 dB | 43.9 dB |
| File | 99.0 MB | 84.8 MB |
| Sound | -15.8 LUFS, LRA 3.2, peak -2.1 dBFS | the same, 0 ms shift at 0:20, 5:30 and 10:40 |
| Still pictures of 1.5 s or longer | 6 | 6 |
| Black gaps | 0 | 0 |

- **Slightly more compressed:** 2 dB less on average, still far above what the eye notices. In return the file is 14 MB smaller. The quality setting (`CRF`) can go up per video as long as the file stays under 100 MB.
- **Colours:** both files show the drawn colours. The new one also carries the standard HD colour label (bt709); the old one had an older label. A player that ignores labels can show a very small difference.
- **Ending:** starts exactly on a frame, less than one frame away from the old one.

## After Lui's review (8123372709)

- **Page turns:** the key of a page-turn scene now names the full key of the scene before it, sentences included. The first version turned out to handle this already, because drawing the old picture also registers its sentences; it passed the same test. Now it no longer depends on that side effect.
- **Program version:** `pieces.py` itself is now part of every key. The first version missed this (its only failure in the test).
- **`test_pieces.py`, 9 of 9:** a changed sentence at the same time makes that scene and the page turn after it again and leaves the others alone; the page turn really shows the new sentence.
- **`test_errors.py`, 11 of 11,** and it now stops with an error when a mistake is not caught. New: a photo outside the folder, an impossible crop value, a card number that does not belong.
- The full comparison above was made with the first version. The drawing and joining code did not change after it.

## Look

- `part-new-system.mp4`: 20 seconds with joins. `ending-new-system.mp4`: the ready-made ending.

## Not tested

- Nobody has listened to the joined file; the sound track is the unchanged track of version 2.
- A second video. Mind Tricks (S-593) will be the first one made completely this way.
