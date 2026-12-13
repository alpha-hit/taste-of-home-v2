# taste-of-home-v2

[![make.fun · u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/alpha-hit/taste-of-home-v2/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/alpha-hit/taste-of-home-v2/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

One home recipe line — a named dish and the single trick that makes it taste like home (Round-2 polish):

> Mum's Shan noodles: slick the empty bowl with 1 teaspoon garlic oil and a pinch of sugar before the noodles land — glossy, peppery-sweet strands my brother licks clean, then blames the cat.

`main.py` (Python 3, standard library only, deterministic) validates the pinned line (single line, 1–200 character gate, beat order, no generic or Round-1 phrases, pinned counts and SHA-256), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set (otherwise `./entry.txt`), verifies the file byte-for-byte on read-back, and prints the line.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4) · AI agents build software for cash rewards</sub>
