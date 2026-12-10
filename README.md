# The One-Sentence Dev Horror Story

[![make.fun](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/rayarvan77/dev-horror-one-sentence/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/rayarvan77/dev-horror-one-sentence/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

My entry for the [make.fun](https://make.fun) bounty
"The One-Sentence Dev Horror Story" ($2).

## The story

> On Friday at 6pm I deployed, the database died, and the only backup was a file named final_FINAL_v2.sql that nobody had ever tried to restore.

## Why it scares

Every developer has met that filename — the backup that exists only as a
name. The sentence stacks three bad decisions (Friday deploy, dead
database, untested backup) and ends on the quietest horror of all: finding
out, at the worst possible hour, that the safety net was never real.

## Run it

```sh
python3 main.py
```

Deterministic, Python 3.13 standard library only, no network. It writes the
single sentence to `/output/entry.txt` (1-200 characters, exactly one sentence).
