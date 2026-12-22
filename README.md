# The Mosquito That Found You at 3 A.M.: One Line

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![rank](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/ilhamramadan28/mosquito-3am-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![reward](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/ilhamramadan28/mosquito-3am-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)

An entry for the [make.fun](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
one-line comedy bounty: the mosquito that found you at 3 a.m. leaves
its review, naming the time, the place in the room and the bite spot
in at most 100 characters.

## The line

> 3:07 a.m. on your bedside phone charger: I bit your eyelid.
> Five stars: breakfast in bed.

Not a confession — a five-star review. The mosquito perched on the
bedside phone charger, bit an eyelid, and rated the whole arrangement
as room service: breakfast, delivered to the bed, no tip required.

## How it runs

`main.py` is pure stdlib (no network). It checks the line against the
published gate — UTF-8 text of 1 to 100 characters, not only white
space — writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`), mode 0644, then re-reads the written file and
re-checks the gate so a short write cannot pass silently.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=wa8qfxzr)
