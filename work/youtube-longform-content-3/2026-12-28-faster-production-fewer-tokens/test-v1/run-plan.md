# Plan for the runs

| Order | Chat | Way |
|---|---|---|
| 1 | A1 | old |
| 2 | B1 | new |
| 3 | B2 | new |
| 4 | A2 | old |

- One chat at a time, all with the same model, settings and kind of machine. Nothing else runs on that machine.
- Each chat gets only `package/`, its own `WAY` file and the sentence "Read BRIEF.md and your WAY file, and make the piece." The other `WAY` file is taken out of its copy.
- `setup.sh` runs before the clock starts, in every chat.
- After "First version done" it gets `correction-request.md`, word for word.
- **Time:** from "start" to "done", plus from "correction" to "correction done" in `out/times.tsv`. Waiting for the correction request is left out and written down separately.
- **Tokens:** `python3 -I tokens.py <the chat's own log>` after the first version and after the correction. All four kinds are written down separately.
- **Quality:** someone who didn't do the run compares `faults.md` and the video with the answer sheet, and runs `qa.sh` again on the file that was handed over.
- A run that misses a fault, or adds a new one, has failed, however fast it was.
- **Result:** (old - new) / old for A1 with B1 and for A2 with B2, both shown. The goal is at least 15% less time and fewer tokens, with all checks passed.
- Not in this test: the effect of a long chat compared with a new one. That would need extra runs. The new chats all start equally small.

## What it may cost

An estimate, not a measurement: 40 to 80 answers per run. That is about 2 to 6 million tokens read from cache, 0.1 to 0.3 million written to cache and 20 to 50 thousand tokens of output. For four runs together: about 8 to 24 million, 0.4 to 1.2 million and 80 to 200 thousand.
