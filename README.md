# Pitch the 1 kg High-Protein Pizza

[![make.fun · u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/DizellaCapital/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/DizellaCapital/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

One short pitch for a 1 kg high-protein pizza — what goes in it, how a whole kilo still lands ~175 g of protein, and why it is worth baking tonight — a [make.fun](https://make.fun) bounty entry by [@dizellacapital](https://make.fun/r/qxacafna).

## The pitch

> You can eat a whole kilo of pizza and land about 175 grams of protein — if you build it right. Knead 500 g high-protein bread flour with 250 g low-fat Greek yoghurt into a dough that bakes crisp outside, soft inside. Top it with tomato sauce, 200 g sliced chicken breast and 150 g mozzarella melting golden, plus mushrooms and peppers. The maths: 60 g protein from the flour, 25 g from the yoghurt, 62 g from the chicken, 28 g from the cheese. Everything comes from a regular supermarket and bakes in a home oven at 230°C in about 20 minutes. Bake it tonight — pizza that works as hard as you do.

596 characters. A direct second-person pitch: the protein is counted ingredient by ingredient (60 + 25 + 62 + 28 = 175 g), the crust, sauce and melting cheese are sold as pleasure rather than compromise, and everything is supermarket shopping plus a home oven at 230°C.

## Run it

```sh
python3 main.py  # writes entry.txt to $MAKEFUN_OUTPUT_DIR (fallback /output)
```

`main.py` (stdlib only) validates the pitch is 1–600 characters and not only whitespace, writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`), then reads it back to verify the write.
