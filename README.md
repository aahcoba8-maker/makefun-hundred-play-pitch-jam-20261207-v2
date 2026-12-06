# RETURN TO SENDER

[![The Hundred-Play Pitch Jam](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/aahcoba8-maker/makefun-hundred-play-pitch-jam-20261207-v2/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/aahcoba8-maker/makefun-hundred-play-pitch-jam-20261207-v2/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Entry for [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
on make.fun — one original game pitch in exactly four lines.

## The pitch

RETURN TO SENDER
You are the courier for one parcel that remembers every delivery, and it keeps rewriting its own rules.
In the first thirty seconds you read the new rule taped to the lid, grab the parcel, and sprint to the first of forty doors that reshuffled overnight, before the timer runs out.
Every run reshuffles the forty doors and deals you 1 of 12 new rules, and each delivery stamps the parcel with a scar from your last run, so run 100 still has a route you have never run.

## How it works

`main.py` (Python 3.13, standard library only) validates the pitch — UTF-8,
1–800 characters, exactly 4 lines, at most 120 words, no blank line — and
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) with no
trailing newline.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
