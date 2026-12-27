# Production kit: ready-made parts for every Top10Flipbook video

| File | What it does |
|---|---|
| `logo-intro.mp4`, `logo-ending.mp4` | The fixed logo intro (3.25 s) and ending (11.7 s), drawn and encoded once |
| `intro.py`, `ending.py` | The drawings behind those clips. `python pieces.py parts` makes the clips again after a design change |
| `card.py` | The number card with the real photo. `check()` stops when something in `cards.json` is missing or wrong |
| `cards.example.json` | One filled-in card |
| `pieces.py` | Saves every scene as its own piece, makes only changed scenes again and joins them without encoding again |
| `run.py` | Order and timing of the scenes |
| `test_errors.py` | Plants 8 mistakes in `cards.json`; all have to be caught |

**Per video:** fill in `photos/cards.json`, write the scenes, `python pieces.py plan`, then `python pieces.py make sound.wav video.mp4`. The scenes use the drawing code of the last video (`source/` in its folder).

**Made again only when it changed:** the scene's code, its sentences, its times, its photo, the scene before it if a page turns, or shared code, fonts and encoder settings (then every scene).

**Not skipped:** all checks still run on the finished video: Playwright, texts, sound, pronunciation, length, frozen and black pictures, Lui's review.
