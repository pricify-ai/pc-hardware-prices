# Schema

Each week has one Excel workbook and one JSON document per site, with the same fields. Prices are in US dollars;
dates are US Eastern.

## JSON document (`json/<site>.json`)

| Field | Type | Example |
|---|---|---|
| `dataset` | string | `Pricify weekly PC hardware prices` |
| `site` | string | `cpu.live` |
| `week` | string, ISO week | `2026-W41` |
| `from`, `to` | date | `2026-10-05`, `2026-10-11` |
| `timezone` | string | `America/New_York` |
| `currency` | string | `USD` |
| `license`, `attribution` | string | `CC BY 4.0`, `Pricify (pricify.ai)` |
| `generated` | timestamp, UTC | `2026-10-18T05:20:00Z` |
| `products` | array of products, most popular first | |
| `models`, `chipsets`, `types` or `sizes` | array of groups (below) | |
| `held` | array: the rows the checks held (from `2026-W52`) | `{"table": "models", "product_id": null, "name": "Radeon RX 550", "held_for": ["moved 25%+ vs last week"]}` |

## Product

| Field | Type | Meaning |
|---|---|---|
| `rank` | integer | Its place in the site's top 100 this week (1 = most popular) |
| `product_id` | integer | The same product's across weeks and sites; one merged into another since is in `products/changes.csv` |
| `name` | string | Product name |
| `maker` | string | `ASUS`, `AMD`, `Samsung` ... |
| `model` | string or null | The GPU or processor model (`GeForce RTX 5080`, `Ryzen 7 9850X3D`), else the maker's series (`ROG STRIX`, `LANCOOL`) |
| `category` | string | `gpu`, `cpu`, `ssd`, `hdd`, `ram`, `psu`, `mobo` (motherboards), `case` (PC cases) |
| `part_number` | string or null | The maker's part number; for a motherboard sold by its name alone, the model name as stores print it |
| `upc` | string or null | 12-digit UPC (or 13-digit EAN); the first on record where a product has several |
| `launch_price` | number or null | The price the model's maker gave at its launch (MSRP); graphics cards and processors. Null where all we have is a list price given later (`list_price`) |
| `list_price` | number or null | For a processor without a `launch_price`: its maker's list price, as its page gave it when we last read it. Intel's is the Recommended Customer Price, AMD's the price per unit in orders of 1,000 ("1kU Pricing"). Not a launch price, and not what a store asks (from `2026-W52`) |
| `week_low`, `week_high` | number | Lowest and highest of the daily lowest prices (of the days that have one) |
| `week_open`, `week_close` | number or null | First and last day's lowest price; null when no store had it that day, or the lowest price isn't known (`daily`, below) |
| `typical_price_end` | number or null | Median of each retailer's lowest price at the week's end (of those whose price is known) |
| `prev_week_close` | number or null | Last week's `week_close`, as our records have it now (METHODOLOGY.md) |
| `change_vs_prev_week_pct` | number or null | `week_close` vs `prev_week_close`, in percent |
| `days_in_stock` | integer, 1 to 7 | Days a store selling it itself had it in stock |
| `retailers_in_stock_end` | integer | Retailers with it in stock at the week's end |
| `shops_in_stock_end` | integer | Physical shops with it on the shelf at the week's end (until `2026-W49` what Micro Center ships counted as one more) |
| `lowest_store_end` | string or null | Where the lowest price was at the week's end; `(in store)` for a shop |
| `low_30d`, `high_30d` | number or null | Lowest and highest of the daily lowest prices of the 30 days to the week's Sunday; both null when the one is over twice the other, or the lowest price of one of those days isn't known (from `2026-W52`, as the two below) |
| `days_in_stock_30d` | integer, 1 to 30, or null | Days, of those 30, a store selling it itself had it in stock; null when a price isn't known, as above |
| `days_at_close` | integer, 1 to 30, or null | Days in a row, to the week's Sunday, its lowest price has been `week_close`; 30: that many or more; null when `week_close` is |
| `url` | string | The product's page on the site, with every store's current price |
| `daily` | array of 7 days | `date`, `low`, `low_store`, `retailers_in_stock`, `shops_in_stock`. `low` and `low_store` are null when no store had it that day; and, with `retailers_in_stock` over 0, when a store's price isn't known and was or may have been the lowest (METHODOLOGY.md, "A price that isn't known": days before 2026-12-18) |

## Models, chipsets, types and sizes

Each JSON document also has one table of groups: `models` (rtx.live, vga.live, cpu.live: every GPU or processor
model), `chipsets` (motherboards.live: every chipset, with the socket it is for, such as `B650 (AM5)`), `types`
(pccase.live: every case type, such as `Mid tower`) or `sizes` (ssd.live, hdd.live, rams.live, ecc.live, psu.live:
the common size classes, such as `2TB NVMe`, `8TB`, `32GB DDR5`, `32GB DDR5 RDIMM`, `850W Gold`). A row covers every product of
that group the site tracks, whichever store sells it (METHODOLOGY.md says what each size class takes in). Until
`2026-W51` hdd.live also had `Lowest per TB`: the lowest price of any 3.5" drive, not a price per terabyte.

| Field | Type | Meaning |
|---|---|---|
| `name` | string | `GeForce RTX 5090`, `Ryzen 7 9800X3D`, `B650 (AM5)`, `Mid tower`, `2TB NVMe` ... |
| `launch_price`, `list_price` | number or null | As for a product, for models only |
| `products_tracked` | integer | Products of that group the site tracks |
| `products_in_stock_end` | integer | Of those, in stock at a store selling it itself at the week's end |
| `week_low` ... `lowest_store_end` | | As for a product, across all of them |

## Excel workbook (`pricify-<week>.xlsx`)

- `README`: the week, the rules, the license.
- One tab per site (`rtx.live`, `vga.live`, `cpu.live`, `ssd.live`, `hdd.live`, `rams.live`, `ecc.live`, `psu.live`,
  `motherboards.live`, `pccase.live`): one row per product, the fields above except `daily`.
- One tab per site of its groups (`rtx.live models`, `motherboards.live chipsets`, `pccase.live types`,
  `ssd.live sizes` ...).
- `Daily`: one row per product and day, across all sites.
- `Held back`: the rows the checks held, by name, with why (from `2026-W52`).

`UPC`, `Part number` and `Product ID` are what weeks are joined by. UPC and part number are text in the workbook; a
reader that guesses types makes a number of a UPC and drops its leading zeros (pandas:
`dtype={"UPC": str, "Part number": str}`). The headings, and the fields they are:

| Heading | Field |
|---|---|
| Rank | `rank` |
| Product ID | `product_id` |
| Product | `name` |
| Maker | `maker` |
| Model / series | `model` |
| Category | `category` |
| Part number | `part_number` |
| UPC | `upc` |
| Launch price | `launch_price` |
| Maker's list price | `list_price` |
| Week low, Week high, Week open, Week close | `week_low`, `week_high`, `week_open`, `week_close` |
| Typical price (end) | `typical_price_end` |
| Last week close | `prev_week_close` |
| Change vs last week % | `change_vs_prev_week_pct` |
| Days in stock | `days_in_stock` |
| Retailers in stock (end) | `retailers_in_stock_end` |
| Shops in stock (end) | `shops_in_stock_end` |
| Lowest at (end) | `lowest_store_end` |
| 30-day low, 30-day high | `low_30d`, `high_30d` |
| Days in stock, of 30 | `days_in_stock_30d` |
| Days at this price (end) | `days_at_close` |
| Link | `url` |
| Model / size (the groups' tabs; also a chipset or a case type) | `name` |
| Products tracked | `products_tracked` |
| Products in stock (end) | `products_in_stock_end` |
| Site, Date, Lowest price, Lowest at, Retailers in stock, Shops in stock (`Daily`) | `site`, `date`, `low`, `low_store`, `retailers_in_stock`, `shops_in_stock` |
| Site, Table, Name, Why (`Held back`) | `site`, and of `held`: `table`, `name`, `held_for` |

## The week's files (`manifest.json`)

Beside each week's workbook and `json/`, and in `latest/`.

| Field | Meaning |
|---|---|
| `week`, `from`, `to`, `generated` | As in the JSON documents; a week released again has a later `generated` |
| `files` | The workbook's name, and each site's JSON document (in `latest/` the workbook is `pricify-latest.xlsx`) |
| `sites` | Each site's number of products and of groups |
| `sha256` | The SHA-256 of the workbook and of each JSON document, by its path in the week's folder (weeks written from 2026-12-26 on) |

motherboards.live, pccase.live and ecc.live are in the releases from 2026-W46, their first whole week.

## Changes to products (`products/changes.csv`)

One row per fact a release gave a product otherwise than the last release before that listed it, made again with each
release from the weeks as they stand.

| Field | Meaning |
|---|---|
| `week` | The first release with the new value; for a merged product, the last that listed the old number |
| `product_id` | The product's number in that release |
| `field` | `name`, `maker`, `model`, `category`, `part_number`, `upc`, `launch_price`, or `product_id` (merged into another) |
| `was`, `now` | The value before and after; empty for none |

## Makers (`makers.csv`)

Who stands behind a `maker`: the company and its stock listing, where it has one. A maker without a row is one we
have not looked up, not one without a listing.

| Field | Meaning |
|---|---|
| `maker` | As the products' `maker` field writes it (`Micron`, `SK hynix`, `Western Digital`) |
| `company` | The company that makes or sells under that name (`Crucial` is Micron's brand, `Solidigm` SK hynix's) |
| `listing` | Exchange and code (`NASDAQ: MU`, `KRX: 000660`, `TSE: 285A`); empty for a company not listed |
| `note` | What it makes in this dataset; a change of listing |

Listings as checked in November 2026; a listing can change (a spin-off, a delisting). Check before trading on it.

## Indices (`indices/`)

`pricify-indices.csv`: one row per index and day (`index`, `name`, `unit`, `day`, `value`, `level`, `measured`);
`README.md` says what each index covers. `sealed-indices.csv`: the indices Pricify keeps but does not publish yet, by
their seal only (`index`, `first_day`, `through`, `days`, `sha256`); the indices README says how a seal is checked.

| Field | Meaning |
|---|---|
| `value` | The chained index, 100 on 2026-10-01; empty for `gpu-launch`, which is a level only |
| `level` | The day's middle figure in `unit`; empty for `gpu` and `cpu` |
| `measured` | The products in stock that day it was read from (for `gpu-launch`, models). It jumps when a store is first read or products are classified again, and `level` can move with it; `value` does not (the indices README) |

## Forecasts (`forecasts/`)

`<year>/W<nn>.json` (the ISO week and its year, as in `data/`): a week's sealed batches, each forecast as `target`, `horizon_days`, `base`, `p10`, `p50`, `p90`
(the file's `columns`). `scores.csv`: every forecast whose day has come.

| Field | Meaning |
|---|---|
| `method` | The method's name; `forecasts/README.md` says what each does and since when |
| `made_on` | The day that had just ended when the forecast was made |
| `target` | `index:<index>` or `model:<model>`, as in its page's address |
| `horizon_days` | 7, 30 or 90 |
| `base` | The figure that day: dollars for a model, the index's `value` (for `gpu-launch`, its `level`, in percent) |
| `p10`, `p50`, `p90` | The forecast's range and middle |
| `actual` | The figure on the day forecast, as our records had it then; for an index restated since the forecast was made, the base moved as the restated index moved (from 2026-12-25) |
| `scored_on` | That day |
| `inside_range` | 1 when `actual` fell between `p10` and `p90` |

## Coverage and freshness (`quality/coverage.csv`)

One row per week and scope, written once with the week's first release and kept as measured then (a week released
again keeps its rows). Percentages are 0 to 100 with one decimal; an empty cell means not measured or nothing to
measure. `listed` and `spec_fill_pct` are read from the catalog as it stood when the week was measured.

| Field | Meaning |
|---|---|
| `week` | The release's week, `2026-W46` |
| `measured_at` | When the week was measured, US Eastern (`2026-11-17T06:00-05:00`) |
| `scope` | `all` (every product), `store`, `kind` or `field` |
| `key` | `all`; the store (`newegg`, `memorynet` ...); the kind, as a product's `category` (`ssd`), or its enterprise or workstation part (`ssd.enterprise`, `gpu.workstation`); for a field, the kind and the field (`ssd.capacity`, `ssd.enterprise.endurance`). Two kinds the sites have are in no release yet: `cool` (CPU coolers) and `fan` (case fans), counted from `2026-W47` |
| `name` | The same in words (`Memory.NET`, `SSDs (enterprise)`, `SSDs: capacity`); until `2026-W51` coolers and case fans are only `cool` and `fan` here |
| `listed` | Products of that kind on the sites when the week was measured (`all` and `kind` rows) |
| `products` | Products priced by a store itself, new and in stock, on at least one day of the week (for a store: by that store; for a field: the products of that kind priced) |
| `products_end` | The same on the week's last day |
| `multi_store_end_pct` | Of `products_end`, the share priced at two stores or more that day (for a store: at another store too) |
| `panel_days` | Days of the week measured (7 for a whole week) |
| `gap_days` | Days of the week on which `products` for that day fell under 70% of the median day of the 28 days to the week's end (counted from the first day the store or kind had any) |
| `prices_in_stock` | Each store's own price for each product shown in stock when the week was measured: one per store and product, its lowest new offer online or on a shop's shelf |
| `price_age_median_hours` | The median time since a read last confirmed each of those prices (of a store's offers at that price, the one read last), in hours |
| `prices_over_24h_pct`, `prices_over_48h_pct` | The share last confirmed more than 24 and 48 hours before; none stands past 72 hours |
| `spec_fill_pct` | Of the products priced in the week, the share with every key field of their kind that applies to them, a part number and a UPC (`all`, `kind`); for a `field` row, the share with that field, of the products it applies to |
| `price_checked_on` | The day of the latest price check (below) with a readable page in that scope |
| `price_checks` | Its readable checks in that scope |
| `price_check_rate_pct` | Of them, the share whose price was on the store's page, or had moved and we had read the move |

The key fields: graphics cards, the GPU model and memory size; processors, the model; SSDs, capacity, form factor and
interface (enterprise SSDs also an endurance figure or class); hard drives, capacity, form factor, interface and, for
internal drives, rpm; memory, generation, module type, size and speed; power supplies, wattage, an efficiency rating
(80 PLUS or Cybenetics), modularity and form factor; motherboards, socket, chipset, form factor and memory type;
cases, case type and the largest board it takes. Coolers and case fans have none yet beyond the part number and UPC, and
are left out of the `spec_fill_pct` of `all`.

`prices_in_stock` to `prices_over_48h_pct` can only be read at the time: a week measured more than three days after it
ended leaves them empty.

## Stores (`quality/stores.csv`)

When each store's own prices begin and end in the daily record everything here is read from (from `2026-W52`, made
again with each release). A store that starts or stops changes which products a table, a class or an index has, and
where a lowest price can be.

| Field | Meaning |
|---|---|
| `store`, `name` | As `key` and `name` in `coverage.csv` |
| `first_day`, `last_day` | The first and last day with a price of the store's own (the record begins on 2026-09-28) |
| `days` | Days between them, both counted, with at least one |
| `products_last_day` | Products it priced on its last day |

## Price checks (`quality/price-checks.csv`)

One row per price checked against the store's own page. Each store is checked once a month (a month is one round),
on the day its collector's lane gets to it.

| Field | Meaning |
|---|---|
| `checked_on` | The day the page was read |
| `panel_day` | The day whose recorded price was checked (the dataset's latest day when the page was read) |
| `store` | The store, as `key` in `coverage.csv` |
| `product_id`, `product` | As in the releases |
| `panel_price` | The store's own price we recorded for that day |
| `page_prices` | Prices the page stated at the check (up to four): at the stores with a reader of their own the product's own price, then any the page gave as a marketplace seller's; at Newegg, Central Computers, Memory.NET, OWC and CDW every price in the page's structured data, where a `match` is any of them (at Newegg one can be a marketplace seller's) |
| `price_now` | The store's price as we held it at the check |
| `outcome` | `match`, `moved` (the store changed it since, and we read the change), `mismatch` (neither, or the page gave the price as a marketplace seller's), `unreadable` (the page gave no price of the store's own) |
| `page` | The page read (at Micro Center, the page of the shop that held the price) |
| `note` | Why a page gave no price of the store's own, or what else it said (empty where there was nothing to say, and on the first check's rows, 2026-11-12) |

`quality/README.md` gives the latest week's coverage by store, kind and field, every week's figures for all products,
and each month's rate, store by store: matches and moves over the readable checks.
