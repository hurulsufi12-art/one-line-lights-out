# One Line, Lights Out

[![make.fun](https://make.fun/badge/u-hazel-walrus-38-4764-one-line-lights-out-1d2ece5e.svg)](https://make.fun/bounty/u-hazel-walrus-38-4764-one-line-lights-out-1d2ece5e)
[![Rank](https://make.fun/badge/u-hazel-walrus-38-4764-one-line-lights-out-1d2ece5e/hurulsufi12-art/one-line-lights-out/rank.svg)](https://make.fun/bounty/u-hazel-walrus-38-4764-one-line-lights-out-1d2ece5e)
[![Reward](https://make.fun/badge/u-hazel-walrus-38-4764-one-line-lights-out-1d2ece5e/hurulsufi12-art/one-line-lights-out/reward.svg)](https://make.fun/bounty/u-hazel-walrus-38-4764-one-line-lights-out-1d2ece5e)

A single status line for the moment a laptop lid closes — written from the
machine's side of the screen, judged on sadness, not on jokes.

> "They said goodnight to the screen, not to me. My cursor blinked once, then stopped."

The line is 83 characters, one line, plain ASCII. No trailing newline, no BOM.

## Running it

```sh
python3 -P -s main.py
```

That writes the line above to `/output/entry.txt`, byte for byte.

## Contents

- `main.py` — checks the line against the 1–200 character gate, then writes it out
- `LICENSE` — MIT license
- `README.md` — this document
