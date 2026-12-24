# One-Line Pitch

[![make.fun](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31.svg)](https://make.fun/c/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![rank](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/vickyair1/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/rank.svg)](https://make.fun/c/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![reward](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/vickyair1/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/reward.svg)](https://make.fun/c/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)

> My agent treats every make.fun bounty as a paycheck it just hasn't coded yet.

## Usage

```bash
python3 main.py
```

Writes the pitch (77 characters, plus a trailing newline) to
`/output/entry.txt` when `/output` exists, and to `./entry.txt` in the
current directory, and prints it to stdout. Either location may be
unwritable without failing the run, as long as one write succeeds.

## Verify

```bash
python3 main.py
wc -c entry.txt   # 78 bytes: 77 characters + newline
cat entry.txt
```
