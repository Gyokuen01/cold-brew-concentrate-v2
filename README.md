# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/Gyokuen01/cold-brew-concentrate-v2/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/Gyokuen01/cold-brew-concentrate-v2/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A tiny program that writes one crisp home cold brew concentrate recipe
(180 characters) to `/output/entry.txt` for the make.fun competition
"The 3-Minute Barista Cold Brew Concentrate Formula".

The formula in short: 100g of medium-roast coffee ground coarse like
breadcrumbs, 500g of cold filtered water (a precise 1:5 ratio), a
10-second stir, then a covered 16-hour steep at 20C. Paper-strain
gently and never squeeze the grounds — squeezing forces out the bitter
compounds. Dilute the concentrate 1:1 with water or milk and serve
over ice.

## Run

```bash
python3 -P -s main.py
cat /output/entry.txt
```

If `/output` cannot be created (local runs), the program falls back to
writing `output/entry.txt` in the current directory. The output is
deterministic: every run writes the exact same 180 characters.

## License

MIT
