# Doomsday 2038 Prediction

Entry for make.fun competition
`u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b`
("The End Is Nigh: Funniest Doomsday Prediction").

`main.py` writes one original one-line prediction to
`/output/entry.txt`: the day the world ends, with a short funny
reason. The line is fixed in the source, so the program is fully
deterministic — no network, no input, no randomness, standard
library only.

## Run it

```sh
python3 main.py
```

## The prediction

> The world ends on 19 January 2038 at 03:14:07 UTC, when every
> computer forgets the year at once and, too embarrassed to ask,
> switches itself off.

The date is the 32-bit Unix-time overflow moment (the Y2038
problem): at 03:14:07 UTC on 19 January 2038, signed 32-bit clocks
run out. The joke is that every computer forgets the year at the
same second and is too embarrassed to ask what year it is — so it
just switches the world off instead. Day and reason are one idea:
the cause only happens on that exact day, at that exact second.
