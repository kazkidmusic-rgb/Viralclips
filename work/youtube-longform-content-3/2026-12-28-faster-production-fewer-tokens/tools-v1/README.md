# Tools for the way of working

Second build, 29 December 2026, after Lui's review of the first one (comment 8176460565). Tested with the S-610 scratch scenes only: no full video was made, and no finished video was touched. The owner approved the way of working on 29 December 2026. The next new video is the first real use.

Both tools fail closed: what is missing, unclear or only partly checked is never a pass. They are helpers. Every S-605 check stays, and someone still looks at the pictures.

## `scene_check.py`: before the video is made

Scene code marks objects with `part(c,'bench')` (`parts.py`). A list in JSON says per scene which rule applies, and from when until when both things are in the picture (`scenes-example.json`).

| Rule | Passes when |
|---|---|
| `support` | the gap below the object is at most 1.2% of a person's height, and it touches on both sides of its middle. More than 8% inside its support fails. From 2% to 8% the list must say why that is meant |
| `door` | for every person, by their own height and at the same depth: part of the opening is at least 3% higher than they are and at least 90% as wide. Of whoever stands in it, at least 97% of the head and 90% of the body is visible |
| `touch` | what somebody holds is at most 1.2% of a person's height away from the hand |
| `front` | at least 90% of the front object is visible where the two overlap |

- **Time:** every 0.1 s, plus the middle and the last frame. The step must be between 0.042 and 0.25 s. Each result shows how many moments were expected, tested and excepted.
- **Missing mark** inside the stated time: not tested, also when both marks are gone.
- **A lift** needs a time inside the rule, a reason, and who looked at which pictures.
- **A scene without a rule** needs a reason and who looked at it.
- **Pictures:** with a folder as third argument it saves enlarged pictures of each rule, to look at.
- **Exit code:** 0 passed, 1 fault, 2 something not tested. Only 0 is a pass.

**The 8% is a warning level for drawings, not physics.** It was set after the approved drawing measured 6%. The figure there is drawn a little in front of the bench.

**Test: 58 of 58 as expected** (`test-scene-check-result.txt`). 32 versions of the scenes: the four faults fail and the repaired versions pass, also at 60% size, with small people, a planned lift, and overlap on purpose. Just inside and just outside the 8%, a figure that slowly sinks, and marks that vanish halfway are in it too. Then 25 trials of the list, 23 of them unclear or wrong, and 11 pictures that are the same with and without marks. In those 25 only the reading of the list is tried, not the measuring.

## `qa.py`, started by `qa.sh`: the finished video

First run `export_plan.py` in `src/`. It writes down the exact file (SHA-256), frames, fps and length of the opening, taken from the source. `qa.py` refuses any other file.

| Check | Passes when |
|---|---|
| decode | no errors, and every planned frame was read |
| texts, margins, thumbnail | both browser tests pass; texts were looked at every 12 frames from the first to the last frame, the end screen included |
| black, still, sound | every frame was read; no black; **−17 to −15 LUFS, peak at most −2 dBFS**, loudness range at most 8 |
| pauses, overlaps, empty | same file, length, frames and fps as planned; no texts that cover each other; no nearly empty picture |
| flashes | every frame counted; at most 3 flashes, or red flashes, in a second |
| pictures | the expected number of pictures, one every 0.5 s, and all sheets |

Still pictures and long pauses are printed as "look": a person decides.

These six don't replace the rest of S-605: speech recognition, subtitles, sound changes in the finished mix, rights, looking and listening.

**Test: 53 of 53 as expected** (`test-qa-result.txt`). One by one and side by side give the same results, in 116 s and 83 s. Loudness, peak, range and flashes are tried just inside and just outside the limits, Lui's example of −17.3 LUFS with a peak of −1.2 included. Each check fails the run when it breaks, when it says fine without a result, and when it saw only part of the file. Cut-off, changed, too soft, too loud, black, flashing and damaged videos are all refused or caught. For most of these runs the slow flash count came from a saved result; it ran for real three times.

`check_video.py` printed the times of texts 3.25 s too early, because the opening wasn't counted. That is corrected in the copy here. The copy with S-605 still has it.

## What the tests are not

- The failed versions are **reconstructed equivalents**: the same faults put back in the package's own scenes. They are not the source code of runs 2, 3 and 4, which was not delivered.
- One clip of 79 seconds. The first real video has to show whether marking scenes is worth the work.
- The shorter time is the speed of the check on that clip, not of making a video.
- Someone has to put the marks in and fill in the list. "Looked" is only as true as the person who writes it.
- `setup.sh` installs libEGL when it is missing. This machine already had it, so that step is untested.
- No tool judges real sizes, bodies or faces. Nobody listened to anything for this.

## Use

```
python scene_check.py scenes.json 0.1 pictures     in the folder with run.py
python export_plan.py ../src/video.mp4             in src/
bash qa.sh src/video.mp4 src/thumbnail.jpg         in the package folder
python test_scene_check.py fixtures/src scenes-example.json
python test_qa.py <good video with plan> <thumbnail>
```

In the package, `label_boxes.py`, `check_video.py` and `dense.py` go in `qa/`, and the other files go next to `setup.sh`. For the scene test, `fixtures/src` is a copy of `runs-v1/a/src` and `fixtures/fnt` a copy of `runs-v1/a/fnt`. The good and bad versions are made from it by `mk_fixture.py`.
