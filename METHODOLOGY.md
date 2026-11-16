# Methodology

How each weekly release is made. The same rules decide what the Pricify sites show.

## The week

An ISO week, Monday 00:00 to Sunday 24:00, US Eastern time. A release is named by its week: `2026-W41` is
Monday October 5 to Sunday October 11, 2026.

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
every 2TB NVMe SSD, every 850W Gold power supply), computed the same way across all of its products.

## Which prices

- **A store's own price only.** A marketplace seller's listing on a store's site is never counted, however cheap.
- **New condition only.**
- **Confirmed.** An offer we could not read again for about three days is treated as not in stock, not as still
  available at its last price.
- **Online and in shops.** An offer is a store's price online, or at one of its physical shops. Shops count toward
  "shops in stock".

## How a week is computed

Every offer's readings are replayed to its state at the end of each day of the week. For each product and day:
the lowest price in stock (`daily[].low`), where it was (`daily[].low_store`), and how many retailers and physical shops
had it in stock.

From the seven days:

| Field | Meaning |
|---|---|
| `week_low`, `week_high` | The lowest and highest of the daily lowest prices |
| `week_open`, `week_close` | The first and the last day's lowest price |
| `typical_price_end` | The median of each retailer's lowest price at the end of the week: what most stores ask |
| `days_in_stock` | Days, of seven, it was in stock at a store selling it itself |
| `change_vs_prev_week_pct` | `week_close` against the previous week's close |

The lowest price and the typical price can tell different stories: when a product sells out at most stores, its
lowest price may hold at one retailer while the typical price climbs.

## Checks before release

Before a week is published, rows that look wrong are held for a second look, never published as they are and never
silently changed:

- a lowest price over three times, or under 40% of, the product's launch price;
- a move of 25% or more against the previous week;
- a week's high over twice its low.

A held product's place in the top 100 goes to the next most popular. Most held rows are real market moves and are
released once confirmed; some are a reading error, corrected at the source first.
A correction to a released week is listed in [CHANGELOG.md](CHANGELOG.md), and the week is re-released with a new
`generated` time; nothing is rewritten silently.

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
never a seller's; at a chain, the page of the shop that held the price. Pages behind a bot wall are read in a browser,
each store in its own collector's lane. Each result, and each month's rate, is in [quality/](quality/README.md), which
also names the stores a month left unchecked. A mismatch is listed by product and store, and looked into.

## Indices kept before they are published

Some indices are kept from their first day but not published yet. Each week's release carries the seal of each one, a
SHA-256 of every day it has (`indices/sealed-indices.csv`), and git keeps every week's. The day such an index is
published, anyone can rebuild its seal for any past week from the published days and find it in that week's commit.

## Not included

No product photos, no text written by stores or makers, and no seller or customer information. Prices change within
minutes; always check the store before buying.
