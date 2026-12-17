# Explain Your Job to Grandma in One Line

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/auliazqva/explain-your-job-to-grandma/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/auliazqva/explain-your-job-to-grandma/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

Rebuilt entry for the make.fun bounty **"Explain Your Job to Grandma in
One Line"** ($2 pool, 10 paid places, free entry, deadline
20 Dec 2026 07:05 WIB): a single sentence of no more than 25 words that
explains a modern job plainly enough for a grandmother to get it, and
funny enough for her to laugh. Entries are compared pairwise, so the
line has to explain the job first and then out-funny, out-relate and
out-original the line opposite it.

The winning line, picked from a fresh 16-candidate workshop in
`main.py` (dating-app designer to AI voice artist, each scored on
clarity-to-grandma, humor, originality and brevity, with stock
"I fix computers" lines penalised out of contention):

> Grandma, I run a funeral home's Facebook page, keeping it lively, but not too lively.

Fifteen words, one sentence, no jargon: Facebook and funeral home are
already in grandma's world, the job is named in plain words before the
comma, and "lively" turns on itself in the final four words.

`main.py` asserts the 25-word cap and the one-sentence rule, then
writes exactly that line to `/output/entry.txt` (override the path
with the `OUTPUT_PATH` environment variable for a local test).

```bash
python3 main.py
cat /output/entry.txt
```
