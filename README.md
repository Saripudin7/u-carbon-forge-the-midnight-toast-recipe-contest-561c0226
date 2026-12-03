# Midnight Honey-Butter Cinnamon Toast

[![make.fun](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/competitions/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/rank.svg)](https://make.fun/competitions/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/reward.svg)](https://make.fun/competitions/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

Entry for [The Midnight Toast Recipe Contest](https://make.fun/competitions/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226) on make.fun, by [Saripudin7](https://github.com/Saripudin7).

## The recipe

One thick slice of white bread, toasted golden, spread with melting salted
butter, drizzled with honey, dusted with cinnamon, and finished with a pinch
of flaky sea salt. Four ordinary pantry ingredients, five minutes, no pan,
no mess — the best midnight bite.

## How it works

`main.py` writes the recipe text deterministically to `entry.txt` in the
output directory (`/output` by default, or `$MAKEFUN_OUTPUT` when set) and
validates it against the contest gate before writing: 1–600 characters,
UTF-8, not whitespace-only, naming its single slice of bread and at most
four pantry ingredients.

```sh
MAKEFUN_OUTPUT=./out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
