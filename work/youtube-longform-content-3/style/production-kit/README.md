# Production kit: ready-made parts for every Top10Flipbook video

| File | What it does |
|---|---|
| `logo-intro.mp4`, `logo-ending.mp4` | The fixed logo intro (3.25 s) and ending (11.7 s), drawn and encoded once |
| `intro.py`, `ending.py` | The drawings behind those clips. `python pieces.py parts` makes the clips again after a design change |
| `card.py` | The number card with the real photo. `check()` stops when something in `cards.json` is missing or wrong |
| `cards.example.json` | One filled-in card |
| `pieces.py` | Saves every scene as its own piece, makes only changed scenes again and joins them without encoding again |
| `run.py` | Order and timing of the scenes |
| `test_errors.py` | Plants 11 mistakes in `cards.json`; stops with an error if one is not caught |
| `test_pieces.py` | Makes a small test video and checks that exactly the right scenes are made again |

**Per video:** fill in `photos/cards.json`, write the scenes, `python pieces.py plan`, then `python pieces.py make sound.wav video.mp4`. The scenes use the drawing code of the last video (`source/` in its folder).

**Made again only when it changed:** the scene's code, its sentences, its times, its photo, the scene before it if a page turns, or shared code, fonts, encoder settings or `pieces.py` itself (then every scene). A page turn also counts the sentences of the scene before it.

**The logo clips do not renew themselves.** After a change in `intro.py`, `ending.py` or the logo, run `python pieces.py parts` and look at both clips.

**A filled-in licence is not proof of rights.** Check every photo page by hand and keep the source link, as before.

**Not skipped:** all checks still run on the finished video: Playwright, texts, sound, pronunciation, length, frozen and black pictures, Lui's review.
