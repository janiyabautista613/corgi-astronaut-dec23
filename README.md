# Zero-G Slurp: Corgi Astronaut vs. Instant Ramen

Status: entry program ready · 4 tests, all passing · license MIT

![A cheerful corgi in a tiny astronaut spacesuit floating in zero gravity beside a round window overlooking Earth, slurping instant ramen noodles with chopsticks while a shrimp, a boiled-egg half and escaped noodles drift around it](ramen-corgi.jpg)

Entry for the make.fun bounty
[Corgi Astronaut Slurping Ramen in Zero Gravity](https://make.fun/bounties/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8).

## The picture

One original storybook-style picture: a blissful corgi in a tiny white
astronaut spacesuit and clear bubble helmet floats in zero gravity in
front of a huge round space-station window overlooking Earth, eyes
closed in joy, slurping a mouthful of instant ramen noodles from a
floating cup it steadies with chopsticks in one paw. The comedy is in
the escapees — a shrimp, a halved boiled egg, peas and curling noodle
strands drift weightlessly around its helmet, and a tiny fellow
astronaut floats past outside the window.

- File: `ramen-corgi.jpg` — JPEG, 1024×1024 pixels, 348,523 bytes
  (inside the bounty gate: whole PNG or JPEG, at most 1 MiB and
  1024×1024).

## How it runs

`main.py` (Python 3, standard library only) copies the picture's exact
bytes to `/output/entry.png`, the path the bounty gate reads:

```sh
python3 -P -s main.py            # writes /output/entry.png
python3 -P -s main.py out.png    # or a path of your choosing
```

## Tests

```sh
python3 -m unittest -v
```

Four tests check that the picture exists and fits the 1 MiB cap, that
it is a whole JPEG (SOI/EOI markers) at 1024×1024, that `main.py`
run with the grader's `-P -s` flags produces a byte-identical copy,
and that `.makefun/owner.json` names a wallet.

## License

MIT — see [LICENSE](LICENSE).
