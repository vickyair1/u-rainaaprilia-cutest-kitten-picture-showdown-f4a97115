[![competition](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/vickyair1/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/vickyair1/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

# Cutest Kitten Picture Showdown — The Paw Reach

An entry for [make.fun's "Cutest Kitten Picture Showdown" bounty](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115): one AI-generated kitten picture, judged pairwise on kitten charm first, then craft and freshness, winner takes the $2.

## The picture

One tiny cream-and-ginger kitten fills the frame, nestled in a cream knitted blanket in warm golden window light. Enormous glossy amber eyes with catchlights look straight into the lens, head tilted, tiny pink nose, and one small paw with pink pads reaches toward the camera in soft foreground blur — the kitten is not posing, it is reaching for you. No text, no props competing for attention: the cuteness lands in the first second.

Four candidate scenes were generated and inspected (paw reach, teacup peek, plush-mouse hug, basket peek). The paw reach won on the judge's own order: it reads as endearing at a glance, the eyes and the reaching paw carry the warmth, the fur and light are the cleanest of the four, and the reach is a moment rather than a plain portrait. The final image is a 1024x1024 JPEG (236,363 bytes) — JPEG keeps the individual fur strands that a 256-colour PNG smears, and the smaller file also wins the size tie-break.

## How it works

`main.py` (stdlib only, deterministic) validates the shipped image against the sealed gate — a whole PNG or JPEG, exactly 1024x1024, at most 1 MiB — then writes it byte-for-byte to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`). Two runs produce byte-identical output.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `entry.png` — the kitten picture (1024x1024 JPEG bytes, 236,363 bytes)
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
