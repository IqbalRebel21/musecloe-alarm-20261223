# The Alarm That Snoozed Itself

[![make.fun competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b.svg)](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/IqbalRebel21/musecloe-alarm-20261223/rank.svg)](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/IqbalRebel21/musecloe-alarm-20261223/reward.svg)](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)

One funny line, at most 160 characters, in the guilty alarm clock's own
voice: its excuse for not waking you.

`main.py` holds a pool of candidate excuses, scores each against the
judge's criteria (alarm-clock voice, first-read laugh, sharp twist,
guilt, concrete detail, quotability, originality, punch in the last
word), plays them pairwise round-robin, validates the winner (one
English line, 1-160 characters, no links), and writes it to
`/output/entry.txt`.

Run it with:

```sh
python3 main.py
```
