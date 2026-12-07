# Changelog

One line per weekly release, newest first. Corrections to a released week are listed below the releases.

- **2026-W49** (2026-11-30 to 2026-12-06): 10 sites, 995 products, 377 models, chipsets, case types and size classes.
- **2026-W48** (2026-11-23 to 2026-11-29): 10 sites, 1000 products, 369 models, chipsets, case types and size classes.
- **2026-W47** (2026-11-16 to 2026-11-22): 10 sites, 1000 products, 365 models, chipsets, case types and size classes.
- **2026-W46** (2026-11-09 to 2026-11-15): 10 sites, 1000 products, 377 models, chipsets, case types and size classes.
- **2026-W45** (2026-11-02 to 2026-11-08): 7 sites, 698 products, 265 models, chipsets, case types and size classes.
- **2026-W44** (2026-10-26 to 2026-11-01): 7 sites, 700 products, 291 models, chipsets, case types and size classes.
- **2026-W43** (2026-10-19 to 2026-10-25): 7 sites, 700 products, 291 models, chipsets, case types and size classes.
- **2026-W42** (2026-10-12 to 2026-10-18): 7 sites, 700 products, 300 models, chipsets, case types and size classes.
- **2026-W41** (2026-10-05 to 2026-10-11): 7 sites, 700 products, 294 models, chipsets, case types and size classes.

The indices (`indices/`) and the forecast record (`forecasts/`) are updated with each release from 2026-W43 on.

The quality record (`quality/coverage.csv`) has a week's rows with each release from 2026-W46 on.

## Corrections

- **2026-10-24**: W41 and W42 counted some products as in stock after a store had stopped selling them itself. Two kinds of read were not applied when the days were replayed: a read without a price (how a page that stopped showing one is recorded) and a marketplace seller taking over Amazon's own offer. The read before them stood, so a product could stay in stock, at its last store price, for good. Measured on October 23, the replay counted 3,853 products in stock at a store itself where the corrected one counts 3,602. Every read is applied from W43 on. W41 and W42 are kept as released.
- **2026-11-02**: Corsair's own store (Corsair Store) was often read from out-of-date copies of its pages, so some of its prices and stock did not follow the store's. Checked on corsair.com on November 2: the MP600 CORE XT 1TB we had at $74.99 in stock since October 1 was $324.99 on its page, a 64GB DDR5 kit we had at $989.99 was $1,071.99, and a DDR4 kit we had in stock had no price or cart button. Rows of W41 to W43 that name Corsair Store as the lowest store may be wrong; in W43 those include the lowest 32GB DDR5 kit ($229.99) and the lowest 1TB NVMe drive ($74.99). From W44 on, Corsair Store's prices are left out until they are read from the page a shopper sees. W41 to W43 are kept as released.
- **2026-11-30**: W48 was released again with 117 figures corrected, in 54 of its 1,000 products and 15 of its 369 models and size classes. From November 27 until the early hours of November 30, Newegg's own offer was at times recorded as out of stock while Newegg still had it, for products another seller offered there for less; W48 was first released, on the morning of November 30, with those records in it. Corrected, for products: the retailers in stock (54 days, 19 of them the week's end), the typical price (8), the day's lowest price (6) and the store that had it (8), days in stock (4) and the week's high (2). For models and size classes: days in stock (11), the week's high (2), and the typical price, retailers and products in stock at the week's end (1 each). No week's low, open, close or change from the week before was wrong, and no product entered or left the list. The first release is in this repository's history (generated 2026-11-30T06:37:36Z). The indices, the forecast record and the quality record are kept as published; of the some 7,000 products a day the indices are read from, the lowest price was too high for 1, 2 and 2 on November 27, 28 and 29, and 14 and 17 that were in stock were missing on November 28 and 29.
