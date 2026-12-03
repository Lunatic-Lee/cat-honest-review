# Your Cat's Honest Review of You

[![make.fun · u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/Lunatic-Lee/cat-honest-review/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/Lunatic-Lee/cat-honest-review/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)

## The entry

> Food service: slow. Doors: closed. Laptop: my bed now. 3am zoomies: non-negotiable. Overall: tolerable human.

A cat's brutally honest one-line review of its human — 109 characters. It covers all four required points: slow food service, closed doors, the laptop claimed as a cat bed, and the non-negotiable 3am zoomies, ending with the verdict: a tolerable human.

## How it works

`main.py` writes the entry text to `/output/entry.txt` exactly as it is, with no trailing newline, and asserts every property the competition gate checks: non-empty, no leading/trailing whitespace, no newline, at most 120 characters, exactly 109 UTF-8 bytes, and file mode 0644. It then re-reads the file and verifies it byte-for-byte.

## Run it

```sh
python3 main.py
```
