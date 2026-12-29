# S-610 T3: results of the four runs

29 December 2026. Put together by the session that made the test. That session knows the faults, so **Lui still has to judge this independently (T4)**.

## Short answer

- **The new way was faster:** 19% and 17% less time in the two pairs.
- **The quality rule was not met.** Three of the four runs missed one of the five faults: both new runs and one old run. By the rule set beforehand those runs failed, so the time saved doesn't count as proven.
- **Tokens are mixed.** Fewer were written to cache and fewer were output in both pairs. Tokens read from cache went up in one pair and down in the other.

## Time

From "start" to "done", plus from "correction" to "correction done". Setup and waiting for the correction request are left out.

| Run | Way | First version | Correction | Together |
|---|---|---|---|---|
| 1 (A1) | old | 6:06 | 2:15 | **8:21** |
| 2 (B1) | new | 4:44 | 2:04 | **6:48** |
| 3 (B2) | new | 5:08 | 2:17 | **7:25** |
| 4 (A2) | old | 7:02 | 1:57 | **8:59** |

Pair 1 (runs 1 and 2): 18.6% less time. Pair 2 (runs 4 and 3): 17.4% less time.
Run 4 wrote "done" twice, 11 seconds apart, because it took one more look. The later time is used. With the earlier one, pair 2 is 15.7%.

## Faults

| Fault | Run 1, old | Run 2, new | Run 3, new | Run 4, old |
|---|---|---|---|---|
| 1 Spade away from the hand | repaired | repaired | repaired | repaired |
| 2 Figure floats above the bench | repaired | repaired | **missed** | repaired |
| 3 Tent opening too low | repaired | **missed** | repaired | **missed** |
| 4 Label over the newspaper | repaired | repaired | repaired | repaired |
| 5 One sentence too soft | repaired | repaired | repaired | repaired |
| Both correction points | right | right | right | right |
| **Result** | **passed** | failed | failed | failed |

The missed faults were seen in the pictures of the delivered videos, not only read in the reports.

## Tokens

From each chat's own log, after the correction. The last step (the push) is not in it.

| Run | Way | Answers | New input | Written to cache | Read from cache | Output |
|---|---|---|---|---|---|---|
| 1 | old | 16 | 33 | 200,941 | 2,508,704 | 20,106 |
| 2 | new | 22 | 53 | 129,347 | 2,977,356 | 16,050 |
| 3 | new | 20 | 41 | 134,123 | 2,690,662 | 17,605 |
| 4 | old | 21 | 44 | 191,114 | 3,478,919 | 19,835 |

| New compared with old | Written to cache | Read from cache | Output |
|---|---|---|---|
| Pair 1 | 36% less | **19% more** | 20% less |
| Pair 2 | 30% less | 23% less | 11% less |

## What else we saw

- **All four runs made the music in the first part about 8 dB softer.** They took it for a mistake. In the approved S-596 the music is louder there on purpose, until the answer comes. The brief didn't say so. This has nothing to do with the way of working, but it does show that a deliberate choice has to be in the brief.
- **`setup.sh` missed a system library (libEGL).** All four chats installed it before their clock started.
- **All four chats made a faster copy of `qa.sh`,** which runs the same checks side by side. Runs 1 and 3 used it in place of `qa.sh`, run 4 from its second check, and run 2 only for the correction. That affects the times a little.
- **No measured check finds a floating figure or a low door.** Both depend on someone looking at the right spot.

## Limits

- Two pairs of a 79-second piece. That is a first sign, not a promise for a video of 10 to 12 minutes.
- Lui's second comparison, a long chat against a short one, was not done.
- Nobody listened.
- The chats were checked for opening the approved video, the other way of working or the correction request too early. Runs 1 and 2 were checked from start to end, and nothing was found. For runs 3 and 4 only the last 100 steps were checked. Their own reports say they saw nothing.
- One more chat was started by mistake (session_01HxSeDvBCBQAZDdySeR9tyx), and stopped while it was reading the brief. It isn't counted.

## Proposal for T5, only after Lui's judgement

1. Keep looking first and making the video once. Both pairs were faster that way.
2. Add a fixed list per scene, filled in before the video is made: what does every person hold, what does every object rest on, does everyone fit through every opening, and what covers what. Each answer comes with an enlarged picture.
3. Write deliberate choices, such as louder music, in the brief of each video.
4. Say that time is saved only after a full video has also passed every check.

## Files

`runs-v1/out/run-1` to `run-4`: the videos, checks, faults, times and token counts. The answer sheet is now in `answers.md`; its SHA-256 matches the one published before the runs.
