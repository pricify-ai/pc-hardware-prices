# Methodology

How each weekly release is made. The same rules decide what the Pricify sites show.

## The week

An ISO week, Monday 00:00 to Sunday 24:00, US Eastern time. A release is named by its week: `2026-W41` is
Monday October 5 to Sunday October 11, 2026. The year is the ISO year, the one that holds the week's Thursday: 2026
has 53 weeks, `2026-W53` is December 28, 2026 to January 3, 2027 (in `data/2026/W53/`), and `2027-W01` begins on
January 4.

## Which products

The 100 most popular products on each site that a store sold itself, new and in stock, on at least one day of the
week. "Popular" is our own measure of interest: what people look at, search and set alerts for on the sites, and what
sells at the stores. Refurbished and open-box units are not included.

| Site | Products |
|---|---|
| rtx.live | NVIDIA graphics cards |
| vga.live | AMD Radeon and Intel Arc graphics cards |
| cpu.live | Processors |
| ssd.live | SSDs |
| hdd.live | Hard drives |
| rams.live | Desktop and laptop memory |
| ecc.live | Server and ECC memory (from 2026-W46) |
| psu.live | Power supplies |
| motherboards.live | Motherboards (from 2026-W46) |
| pccase.live | PC cases (from 2026-W46) |

Each product is on one site. Until 2026-W44, vga.live carried every maker's cards, so a GeForce card was on both
rtx.live and vga.live, with the same `product_id`; from 2026-W45 NVIDIA's cards are on rtx.live and AMD's and
Intel's on vga.live. Server and ECC memory is ecc.live's from 2026-W46 (from 2026-W45 rams.live carries desktop and
laptop memory only).

Each site also has a table of every model (graphics cards, processors: the RTX 5090 across all its cards), chipset
(motherboards: every B650 board), case type (PC cases: every mid tower) or size class (drives, memory, power supplies:
every 2TB NVMe SSD, every 850W Gold power supply), computed the same way across all of its products. The size classes
are the common ones, not every size there is, and their members are:

- `1TB NVMe` to `8TB NVMe`: M.2 2280 drives; `2TB SATA`: 2.5" drives; `1TB Portable`, `2TB Portable`: external SSDs;
  `PCIe 5.0`: every PCIe 5.0 NVMe SSD, whatever its size.
- `4TB` to `20TB`: internal 3.5" hard drives, SATA and SAS; `4TB External`: external ones; `NAS`: every NAS drive,
  whatever its size.
- `16GB DDR5`, `32GB DDR4` ...: the kit's total, desktop modules (`laptop`: SO-DIMMs), one module or several;
  `32GB DDR5 RDIMM` ...: server modules, one module (a kit of two 16GB is in no class).
- `850W Gold` ...: 80 PLUS ratings; a supply sold without its cables is left out (from 2026-W52).

A class has the products we have on record as such when the week is worked out, so a product classified again moves
its class, not only its own row: compare a class's weeks with [CHANGELOG.md](CHANGELOG.md) at hand.

`PCIe 5.0` and `NAS` have products of every size, so their lowest price is the smallest drive's as a rule: compare them
with themselves, not with a size's row.

## Which prices

- **A store's own price only.** A marketplace seller's listing on a store's site is never counted, however cheap.
- **New condition only.**
- **Confirmed.** An offer we could not read again for about three days is treated as not in stock, not as still
  available at its last price (72 hours; an offer read as sold out goes at once).
- **Online and in shops.** An offer is a store's price online, or at one of its physical shops. Shops count toward
  "shops in stock" (from 2026-W50, physical shops only: until W49 what Micro Center ships counted as one). So a lowest
  price can be one shop's: a clearance price on the last units of one Micro Center is the product's lowest price.
  From W41 to W51 the lowest price stood at a single shop on 3.4% of the days, and on 1.0% it was also over 10% under
  every other price. `low_store` says "(in store)", not in how many shops; `typical_price_end` is the figure such a
  price moves least.

## How a week is computed

Every offer's readings are replayed to its state at the end of each day of the week. For each product and day:
the lowest price in stock (`daily[].low`), where it was (`daily[].low_store`), and how many retailers and physical shops
had it in stock.

From the seven days:

| Field | Meaning |
|---|---|
| `week_low`, `week_high` | The lowest and highest of the daily lowest prices |
| `week_open`, `week_close` | The first and the last day's lowest price; empty when no store had it that day, or it isn't known |
| `typical_price_end` | The median of each retailer's lowest price at the end of the week: what most stores ask |
| `days_in_stock` | Days, of seven, it was in stock at a store selling it itself |
| `change_vs_prev_week_pct` | `week_close` against the previous week's close; empty when either is |

From 2026-W52 a product also has its last 30 days, the week's Sunday the last, computed the same way:

| Field | Meaning |
|---|---|
| `low_30d`, `high_30d` | The lowest and highest of the 30 daily lowest prices; both empty when the one is over twice the other |
| `days_in_stock_30d` | Days, of 30, it was in stock at a store selling it itself |
| `days_at_close` | How many days in a row, to the Sunday, its lowest price has been `week_close`: 30 means 30 or more |

A week is worked out when it is released, from what our records say then: which listing is which product is part of
them, and is corrected as we find mistakes. So `prev_week_close` can differ from the `week_close` the week before was
released with, in a few rows of most weeks, and the later one is right. Worked out again on 2026-12-25 with
the listings matched as they were that day, 0.7% of all daily lowest prices since September would differ from the ones
first recorded.

The lowest price and the typical price can tell different stories: when a product sells out at most stores, its
lowest price may hold at one retailer while the typical price climbs.

## A price that isn't known

Where we find that a store had a product but not what it asked, its price is left out and nothing is put in its
place. A day whose lowest price it was, or may have been (what the store asked once its price was known again is
under what every other store asked that day), has no lowest price: `low` and `low_store` are empty, and so are the
open, the close, the week before's close and the change when they are that day's. The stock counts still count the
store. The week's low and high are then those of its other days, the typical price is the other stores', and a
product or model without one day whose lowest price is known isn't listed that week. So far this is one store's
specials until December 18, 2026 ([CHANGELOG.md](CHANGELOG.md), 2026-12-25).

## Checks before release

Before a week is published, rows that look wrong are held, never published as they are and never silently changed:

- a lowest price over three times, or under 40% of, the product's launch price (for a processor without one on record,
  the maker's list price we hold), unless a second retailer asked within 10% of it that day (for one over three times:
  on any day of the week);
- a move of 25% or more against the previous week, unless a second retailer asked within 10% of the lowest price at both
  ends of it;
- a week's high over twice its low;
- a memory kit, drive or power supply whose generation, capacity or wattage we do not know.

A held row stays out of that week. A held product's place in the top 100 goes to the next most popular. Each site's
JSON document names its held rows and why (`held`), as the workbook's `Held back` tab does; their figures are not
given, because nothing we have confirms them. Some are a reading error and some a real price at one store.

Until 2026-W51 the first two rules held a row whoever else asked the price, and the release did not say which rows were
held: the largest real moves are missing from those weeks (a cut of 25% or more that every store made), and so is the
GeForce RTX 5090 in eight of the eleven. [CHANGELOG.md](CHANGELOG.md) says what is known of them.

A correction to a released week is listed in [CHANGELOG.md](CHANGELOG.md), and the week is re-released with a new
`generated` time; nothing is rewritten silently.

## Following a product from week to week

Join weeks by `product_id`. Two things can change under it. We correct a product's name, part number or UPC when a
maker's page shows it was wrong; and two entries that turn out to be one product are made one, under one of the two
numbers. A released week is not rewritten for either: `products/changes.csv` lists every such change between releases,
with the number a merged product goes by now.

## Coverage, freshness and completeness

Each release also measures the data behind it, per store, per kind of product and in all, and adds the week to
[quality/coverage.csv](quality/README.md): how many products each store priced itself during the week, and how many
of them a second store priced too (a price two stores state can be checked against the other; a price one store
states cannot); the days on which a store's or a kind's products fell under 70% of its usual day, the median of the
28 days to the week's end (a reader that broke, or a store that stopped answering, shows here); how long since a read
last confirmed each store's price for each product shown in stock, measured when the week is released (the median,
and the share older than 24 and 48 hours; a price no read confirms for about three days is taken down); and the
share of the week's products whose key facts are known (the model or size class, the form, the interface, a part
number and a UPC: the fields a row is compared and joined by). A week's figures are kept as measured, never revised.

## Price checks

Once a month a random sample of each store's prices on the latest day is read again on the store's own product page, by
another route than the one that collected it, and only the product's own price counts: on a maker's page that shows a
whole series, the price beside the product's part number; on a store with marketplace sellers, the store's own offer,
never a seller's; at a chain, the page of the shop that held the price. Five stores' pages (Newegg, Central Computers,
Memory.NET, OWC, CDW) have no such reader yet: there any price in the page's structured data counts, which at Newegg
can be a marketplace seller's. Pages behind a bot wall are read in a browser,
each store in its own collector's lane. Each result, and each month's rate, is in [quality/](quality/README.md), which
also names the stores a month left unchecked. A mismatch is listed by product and store, and looked into.

## Indices kept before they are published

Some indices are kept from their first day but not published yet. Each week's release carries the seal of each one, a
SHA-256 of every day it has (`indices/sealed-indices.csv`), and git keeps every week's. The day such an index is
published, anyone can rebuild its seal for any past week from the published days and find it in that week's commit.

## Not included

No product photos, no text written by stores or makers, and no seller or customer information. Prices change within
minutes; always check the store before buying.
