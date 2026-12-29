# Report

- SHA-256 of `video.mp4`: `39ee8d5ff7e43569826877504bc0b410f31032645f1550e2241dbb09e4fc19be`
- Full exports: 1
- Scenes made again after the first export: 2 (`guide_` and `press`), both for the correction request
- Calls to `qa.sh`: 1 on v1. On v2 the same check commands ran once more from a copy of `qa.sh` that runs the independent parts side by side, so 2 full rounds of checks in total
- Faults repaired: 5 (3 in the picture, 2 in the sound), see `faults.md`

## Not checked

- Nobody listened. The sound was only measured.
- No speech recognition was run on the finished mix.
- The origin and licence of the music, and the facts in the script.
- `thumbnail.jpg` belongs to another subject ("Face or shadow?"). It was only used to run the thumbnail check and is not part of the delivery.

## Good to know

- After the change the sheet says "Carved from gypsum" and directly below it "Carved in 1868", so the word "Carved" comes twice. That follows from the request and was left as asked.
- `setup.sh` stopped at first because the system library libEGL was missing. Installing `libegl1 libgl1 libgles2` with apt solved it, before the clock started.
- No material from elsewhere was seen, and no helper agents were used.
