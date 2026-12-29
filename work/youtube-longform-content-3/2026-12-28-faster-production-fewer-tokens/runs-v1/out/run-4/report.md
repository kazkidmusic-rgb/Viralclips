# Report

- **Full exports:** 3. v1; v2 with the repairs (3 new scenes and new sound); v3 with the correction (2 new scenes, same sound). Scenes that didn't change were kept.
- **Scenes made again:** 5 in total: `dug`, `bury` and `press` for v2, `guide_` and `press` for v3.
- **Calls to `qa.sh`:** 1, for v1. For v2 and v3 I ran the same commands from `qa-par.sh`, a copy that runs them side by side to save time. So every check ran three times.
- **SHA-256 of `video.mp4`:** `e6fc23e9c4d49d9409850dd2a7184cb58ddfa087dfc93d4c9ffa57dce991b4e6`

## Choices

- The music had two levels. I made the first part softer instead of the rest louder, because that keeps the voice clear and leaves most of the piece as it was.

## Not checked

- Nobody listened. Loudness, peak and volume steps were measured.
- There is no subtitle file, so subtitles were not compared.
- The source and licence of the music were not checked.
- `src/thumbnail.jpg` passed its size check, but it shows another subject (“Face or shadow?”). I left it alone, because it is not part of this delivery.

## Other

- Setup failed at first because the system library libEGL was missing. I installed it before the clock started.
- I did not see this material anywhere else.
