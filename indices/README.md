# Pricify price indices

Daily indices of US retail prices for PC components, from 2026-10-01. Live at https://pricify.ai/indices.

A store's own price for a new unit in stock, at the end of each day, US Eastern time. Marketplace sellers, used, open-box and refurbished units, and prices not confirmed are left out.

Chained: 100 on the first day, then moved each day by the geometric mean of the price changes of the products in stock on both days. A product coming into stock, or selling out everywhere, moves nothing by itself. A product whose price falls under half or rises over double in one day is left out of the chain that day.

Two things follow from the method. A product's price is its cheapest store's: when that store sells out, the product moves to the next store's price, and the index with it. And a price that changes while no store has the product is not counted when it comes back, so an index of products that often sell out moves less than their prices did. Measured on 2026-12-24, on the values published then: compared with each product's last price of the 30 days before instead of the day before's, the graphics card index would read 117.74, not 114.60; processors 92.78, not 91.98; DDR5 106.50, not 105.57; DDR4 99.05, not 98.71; NVMe SSDs 97.82, not 96.33; hard drives 101.78, not 101.91.

| Index | Name | Unit of `level` | What it covers |
|---|---|---|---|
| `gpu` | Pricify GPU Index | none (chained value only) | Consumer graphics cards (GeForce, Radeon, Arc), every board partner. |
| `gpu-launch` | Graphics cards over launch price | % over launch price | The middle current model's lowest price against its launch price, models released in the last two years. |
| `cpu` | Pricify CPU Index | none (chained value only) | Consumer desktop processors (Ryzen, Core, Core Ultra). |
| `ddr5` | DDR5 memory | $/GB | DDR5 memory kits and modules for desktops and laptops, without ECC. |
| `ddr4` | DDR4 memory | $/GB | DDR4 memory kits and modules for desktops and laptops, without ECC. |
| `nvme` | NVMe SSDs | $/TB | Consumer NVMe solid-state drives. |
| `hdd` | Hard drives (desktop and NAS) | $/TB | Desktop and NAS hard drives. |

`pricify-indices.csv`: one row per index and day. `value` is the chained index (100 on its first day; empty for an index with a level only), `level` the day's middle figure in its unit, `measured` the products (or, for `gpu-launch`, models) it was read from. A published day changes only by a restatement, and every restatement is listed in CHANGELOG.md with its dates and reason (2 so far: 2026-12-12, 3 indices; 2026-12-25, 3 indices).

What an index reads can change from one day to the next, and `measured` shows it: a store read for the first time ([quality/stores.csv](../quality/stores.csv)), or products classified again, which join on the day that is done and not before. The chain passes over both, since it compares each product with itself; `level` does not. On 2026-11-06, the first day OWC, CDW and Memory.NET were read, DDR4 went from 243 products to 380 and its level from $9.37 to $8.39 a GB, while its value moved 0.4%; on 2026-11-12 the hard drives went from 72 to 98, 26 of them classified again. For a change over time use `value`. Worked out again on 2026-12-25 from the price record by this method alone, with the products as classified that day, each chained index ends within 0.7% of the published one on 2026-12-20 (graphics cards 114.58 for 114.52, processors 92.82 for 92.22, DDR5 105.28 for 105.37, DDR4 98.44 for 98.74, NVMe SSDs 96.72 for 96.72, hard drives 101.46 for 101.37), and graphics cards over launch price the same on every day.

`sealed-indices.csv`: indices Pricify keeps but does not publish yet, by their seal only: the SHA-256 of every day of the index to `through`, one line a day written `<day>|<value>|<level>|<products>|<matched>` (empty for none). The day an index is published, its seal for any past week can be rebuilt from the published rows and found in that week's commit: no day was changed after it was sealed.
