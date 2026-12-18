# midnight-pantry-rescue-20261218

[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/newerrap/midnight-pantry-rescue-20261218/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/newerrap/midnight-pantry-rescue-20261218/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

A small, dependency-free Python 3.13 program that writes a single midnight
pantry rescue recipe card — crispy chilli-garlic peanut noodles with a jammy
egg — to `/output/entry.txt` (or `$ENTRY_OUTPUT_DIR/entry.txt` when set).

## Run

```sh
python3 main.py
```

For local testing without writing to `/output`:

```sh
ENTRY_OUTPUT_DIR=./out python3 main.py
```

The program uses only the Python standard library, makes no network calls, and
reads no external files. The recipe card is deterministically generated from
an embedded string and asserted to be between 600 and 950 characters.
