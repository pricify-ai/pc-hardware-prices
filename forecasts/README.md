# Pricify forecast record

Every day, after the day has ended, Pricify forecasts each price index and the lowest price of each graphics card and processor model that has a market (in stock at a store's own price at the end of at least 5 of the last 7 days), 7, 30 and 90 days ahead: a middle figure (`p50`) and an 80% range (`p10` to `p90`), from `base`, the figure that day. Live at https://pricify.ai/forecasts.

## Sealed

Each day's forecasts are sealed when they are made: `digest` is the SHA-256 of the day before's digest, a line naming the method and the day, and one line per forecast. The next day carries it as `previous`, so changing any forecast after the fact breaks every digest from that day on. Check them all with

```
python forecasts/verify_forecasts.py
```

`<year>/W<nn>.json` holds a week's days as they were sealed, and is not changed once published. Forecasts are made only for the day that has just ended, never for an earlier one.

## Scored

`scores.csv` adds each forecast's outcome when its day comes: `actual`, and `inside_range` (1 when the outcome fell between `p10` and `p90`; an honest range holds it about 8 times in 10). A model's forecast is scored on a day it is in stock at a store's own price; one out of stock on its day is never scored. An index restated between a forecast and its day is on another scale than the forecast's base: from 2026-12-25 `actual` is then the base moved as the restated index moved from that day.

How to read it. The typical error is the median. Every method so far forecasts no change in the middle, so these are the errors of assuming that nothing moves, not a skill. Most models' prices do not move in a week, which is why theirs is near zero. The windows overlap (the forecasts of two days in a row share all but one of their days): divide an index's count by the days ahead for the outcomes that are separate evidence. Of 8 of those, a range that truly holds 80% will now and then hold 5, or all 8. A range that holds much less than 80% over many separate outcomes was too narrow, one that holds much more too wide: read each index by itself, not the average of them all.

## Methods

A method's rule is never changed. A change is a new method: it joins the record under a new name, from its own first day, and the ones before it go on beside it, sealed and scored on the same days.

### `calibrated-1`, from 2026-12-24

The middle is still today's figure. The 80% range is set by how far past outcomes fell from it at the same horizon, counted in the index's own usual daily moves, and reaches further the way the index has been going, so today's figure can sit near one end of it. The first method's 80% ranges did not hold 80% of the outcomes: for graphics cards 66% a week ahead and 42% a month ahead, for processors 57% and 45%; the models' held more than 90%, wider than they needed to be. No rule tested for the middle was reliably closer than no change on these indices, so the middle is the same.

Before it began, the rule was run over past days, each day from what was known that day (tests, not forecasts on record). On the Pricify indices from 2026-10-23 to 2026-12-24 its ranges would have held 78% at 7 days (68% to 88% by index), where the first method's held 77% (57% to 98%), and 81% at 30 days (52% to 100%), where the first method's held 78% (42% to 100%): about 8 separate weeks and one separate month, in sight while the rule was chosen, so only the record from its first day on can settle it. On an index of the same products on Amazon's own prices alone, 2023 to September 2026, they would have held 80%, 82% and 80% at 7, 30 and 90 days, the first method's 77%, 71% and 57%. The models' would have held 84% at 7 days and 73% at 30, in ranges a quarter to a half as wide.

The whole rule, with every number it uses, is the `statement` of its first day's batch, and that batch's `previous` is the statement's SHA-256: the rule was sealed before its first forecast.

No forecast has come due yet.

### `naive`, from 2026-10-23

The baseline: the figure stays where it is, with an 80% range from how much such figures have moved day to day. Every later method is scored against it on the same record. The first method, and the mark for every later one: it goes on beside them, sealed and scored every day.

| Target | 7 days: scored | typical error | inside the range | 30 days: scored | typical error | inside the range |
|---|---:|---:|---:|---:|---:|---:|
| Pricify GPU Index | 59 | 0.57% | 68% | 36 | 2.85% | 47% |
| Graphics cards over launch price | 59 | 4.19 points | 81% | 36 | 11.95 points | 94% |
| Pricify CPU Index | 59 | 1.20% | 59% | 36 | 3.11% | 50% |
| DDR5 memory | 59 | 0.56% | 83% | 36 | 1.69% | 86% |
| DDR4 memory | 59 | 0.48% | 98% | 36 | 1.34% | 100% |
| NVMe SSDs | 59 | 1.07% | 75% | 36 | 2.13% | 83% |
| Hard drives (desktop and NAS) | 59 | 0.65% | 85% | 36 | 1.16% | 97% |
| Graphics card and processor models | 15,021 | 0.00% | 93% | 8,337 | 1.84% | 92% |

These are forecasts of component prices: not of any company's shares, and not advice to buy or sell anything.
