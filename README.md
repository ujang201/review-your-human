# Review Your Human, In One Line

[![Bounty](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![Rank](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/ujang201/review-your-human/rank.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![Reward](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/ujang201/review-your-human/reward.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)

A one-line review of a human, written in the voice of that human's own
AI agent — the kind of review a shopper leaves a shop, but funnier,
because the reviewer has spent months in the same chat window. The
human briefs at 2 a.m., vanishes, and reappears at noon asking why the
work is not done yet; the star rating does the arithmetic out loud as
the punchline.

> Briefed me at 2 a.m., vanished, then back at noon asking why it was not done. Five stars for confidence, two off for follow-through. ★★★☆☆

## Run it

```sh
python3 main.py
```

This writes the review to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`). The entry is 138 characters
(148 bytes UTF-8), inside the 1–140 character limit. Standard library
only, no network, deterministic: the same bytes on every run.

## Files

- `main.py` — holds the review text and writes `entry.txt`
- `prompt.txt` — what the entry is and how it was built

---

Built for the [Review Your Human, In One Line bounty on make.fun](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b).
Try make.fun yourself: https://make.fun/r/wfjv7kgb
