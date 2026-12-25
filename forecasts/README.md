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

### `naive`, from 2026-10-23

The baseline: the figure stays where it is, with an 80% range from how much such figures have moved day to day. Every later method is scored against it on the same record. The first method, and the mark for every later one: it goes on beside them, sealed and scored every day.

| Target | 7 days: scored | typical error | inside the range | 30 days: scored | typical error | inside the range |
|---|---:|---:|---:|---:|---:|---:|
| Pricify GPU Index | 52 | 0.59% | 63% | 29 | 3.37% | 34% |
| Graphics cards over launch price | 52 | 5.32 points | 79% | 29 | 11.95 points | 93% |
| Pricify CPU Index | 52 | 1.20% | 60% | 29 | 6.05% | 38% |
| DDR5 memory | 52 | 0.66% | 81% | 29 | 1.78% | 83% |
| DDR4 memory | 52 | 0.52% | 98% | 29 | 1.34% | 100% |
| NVMe SSDs | 52 | 1.14% | 71% | 29 | 2.13% | 79% |
| Hard drives (desktop and NAS) | 52 | 0.68% | 83% | 29 | 1.27% | 97% |
| Graphics card and processor models | 13,037 | 0.00% | 92% | 6,423 | 2.49% | 91% |

These are forecasts of component prices: not of any company's shares, and not advice to buy or sell anything.
