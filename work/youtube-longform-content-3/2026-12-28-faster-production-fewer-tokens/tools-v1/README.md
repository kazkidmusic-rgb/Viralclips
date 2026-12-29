# Tools for the way of working, version 1

Built and tested on 29 December 2026 with the S-610 scratch scenes. No full video was made for this, and no finished video was touched.

## `scene_check.py`: measures scenes before the video is made

Scene code marks objects with `part(c,'bench')` (see `parts.py`). A list in JSON says which rule belongs to which scene (`scenes-example.json`). A mark changes nothing in the picture: 20 frames with and without marks had the same SHA-256.

| Rule | Passes when |
|---|---|
| `support` | the gap below the object is at most 1.2% of a person's height, it is at most 8% inside its support, and it touches on both sides of its middle |
| `door` | a part of the opening is at least 3% higher than the tallest person who goes through and at least 90% as wide, measured at the same depth, and at least 90% of the person can be seen in it |
| `touch` | what somebody holds is at most 1.2% of a person's height away from the hand |
| `front` | at least 90% of the front object is visible where the two overlap |

Moments: every 0.1 s, plus the middle and the last frame. A planned lift goes in the list with its times and reason.

**Exit code 0 is the only pass.** 1 means a fault. 2 means that something was not tested: a missing mark, a scene that is not in the list, or people at another depth than the opening.

**Test: 24 of 24 as expected** (`test-scene-check-result.txt`). The failed versions fail: the low cloth of runs 2 and 4, the floating figure of run 3, and the planted spade and label. Those are the same drawings, rebuilt from the package, not the runs' own source code, which was not delivered. The repaired versions pass, also with the other repair (a higher bench). Further controls: the low door and the floating figure at 60% size, a less low door, small people who do fit, an object that sinks or hangs past the end, a lift with and without a reason, something in front on purpose, and a gap hidden behind something.

## `qa.py` and `qa.sh`: the finished video, side by side

The same commands as the old `qa.sh`. In the test on one 79-second video the results were the same one by one and side by side, and the time went from 119 s to 86 s.

The old script only printed numbers. The new one also has pass rules: no decode errors; all browser tests pass; no black pictures; loudness −17.5 to −14.5 LUFS, LRA at most 8, peak at most −1 dBFS; no texts that cover each other and no nearly empty picture; at most 3 flashes, or red flashes, in a second, over every frame. Still pictures and long pauses are printed as "look", because a person decides about those.

**Test: all as expected** (`test-qa-result.txt`). Each of the six checks was broken on purpose, and each time the run failed. Sound that was too loud, a black second, a damaged file and ten white flashes were also caught.

`setup.sh` now installs libEGL when it is missing. It ran here from start to end, but this machine already had libEGL, so the installing itself was not tested.

## Limits

- The 8% for `support` was set after the approved drawing measured 6%: the figure is drawn a little in front of the bench. The other limits were chosen beforehand.
- Tested on four scratch scenes. The first real video has to show whether marking the scenes is worth the work.
- A mark must be put in by whoever draws the scene. A scene that is wrongly listed as "no rule" is not caught, so Lui should read that list.
- No tool judges real sizes, bodies, faces, or whether a scene looks natural. Nobody listened to anything for this test.
- `qa.py` works in the folder layout of the test package. For a full video the paths and the number of ending frames must be checked first.

## Use

```
python scene_check.py scenes.json            in the folder with run.py
bash qa.sh src/video.mp4 src/thumbnail.jpg   in the package folder
python test_scene_check.py <src> scenes-example.json
python test_qa.py <good video> <thumbnail>
```

`test_scene_check.py` starts from `runs-v1/a/src`.
