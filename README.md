# PC hardware prices: weekly open data

Weekly prices and stock of the most popular PC components at US retailers, from the [Pricify](https://pricify.ai) price trackers: graphics cards, processors, SSDs, hard drives, memory, server memory, motherboards, PC cases and power supplies. One release every week, in Excel and JSON, free to use with credit.

**Latest: 2026-W50** (2026-12-07 to 2026-12-13, US Eastern) · [Excel](latest/pricify-latest.xlsx) · [JSON](latest/json/) · [all weeks](data/)

## This week

| Site | Tracks | Products | Biggest drop vs last week | Biggest rise | In stock at the most stores |
|---|---|---:|---|---|---|
| [rtx.live](https://rtx.live) | NVIDIA cards | 100 | MSI GeForce RTX 5070 Ti VENTUS 3X Ove...: $1,299.99 (-18.8%) | Gigabyte GeForce RTX 5080 AORUS MASTE...: $2,489.99 (+7.8%) | ASUS GeForce RTX 5060 Ti Prime Triple...: 5 retailers, 35 shops |
| [vga.live](https://vga.live) | AMD & Intel cards | 96 | PowerColor AMD Radeon RX 9070 GRE Rea...: $679.99 (-18.1%) | Yeston AMD Radeon RX 9070 XT Sakura A...: $1,199.99 (+20.0%) | ASUS PRIME Radeon RX 9070 XT OC Editi...: 5 retailers, 31 shops |
| [cpu.live](https://cpu.live) | Processors | 100 | AMD EPYC 9124: $1,603.94 (-23.1%) | Intel Core Ultra 7 270K Plus: $279.99 (+21.7%) | AMD Ryzen 9 9950X3D: 6 retailers, 35 shops |
| [ssd.live](https://ssd.live) | SSDs | 100 | TEAMGROUP T-FORCE Z44A7Q 1TB M.2 2280...: $153.99 (-23.0%) | Samsung 9100 PRO 4TB M.2 2280 NVMe PC...: $1,359.99 (+13.3%) | Samsung T9 1TB Portable SSD: 7 retailers, 35 shops |
| [hdd.live](https://hdd.live) | Hard drives | 100 | Western Digital Elements 16TB: $630.27 (-16.5%) | Western Digital WD Red Pro 22TB 3.5"...: $999.99 (+11.1%) | Western Digital WD Gold 16TB 3.5" 720...: 8 retailers, 33 shops |
| [rams.live](https://rams.live) | Memory kits | 100 | QNAP 16GB DDR4-2666 SO-DIMM (RAM-16GD...: $116.03 (-22.5%) | Crucial Pro Overclocking 32GB (2x16GB...: $439.99 (+10.0%) | Corsair Vengeance LPX 32GB (2x16GB) D...: 5 retailers, 24 shops |
| [ecc.live](https://ecc.live) | Memory modules | 100 | Black Diamond Memory 128GB DDR4-2933...: $2,608.99 (-15.8%) | TEAMGROUP T-Create Master 192GB (8x24...: $7,726.99 (+16.5%) | Kingston Fury Renegade Pro 128GB (4x3...: 3 retailers, 30 shops |
| [motherboards.live](https://motherboards.live) | Motherboards | 100 | Gigabyte Z890 EAGLE WIFI7 ATX LGA1851: $149.99 (-21.9%) | ASUS ROG STRIX B850-F GAMING WIFI ATX...: $258.99 (+23.9%) | ASUS TUF GAMING X870-PRO WIFI7 W NEO...: 6 retailers, 34 shops |
| [pccase.live](https://pccase.live) | Cases | 100 | ASUS AP201 Type-C Airflow-focused Min...: $69.99 (-17.6%) | NZXT H9 Flow Mid Tower White: $109.99 (+22.2%) | Thermaltake Versa H18 Mini Tower Black: 6 retailers, 26 shops |
| [psu.live](https://psu.live) | Power supplies | 100 | Corsair RM850e 850W Fully Modular ATX...: $109.99 (-21.4%) | Thermaltake Toughpower GF3 1200W 80+...: $199.99 (+17.6%) | Corsair RMx 1000W 80+ Gold Fully Modu...: 6 retailers, 35 shops |

Prices are the ones stores ask themselves for new products; marketplace sellers are never counted. Each site also has a table of every model (graphics cards, processors), chipset (motherboards), case type (PC cases) or size class (drives, memory, power supplies).

## What's inside

| Path | What |
|---|---|
| `latest/pricify-latest.xlsx` | The newest week: a tab per site, a tab of its models, chipsets, types or sizes, a Daily tab |
| `latest/json/<site>.json` | The newest week, one JSON document per site |
| `data/<year>/<week>/` | Every week as released; one released again is named in [CHANGELOG.md](CHANGELOG.md) |
| [`indices/`](indices/) | The Pricify price indices, every day since 2026-10-01 |
| [`forecasts/`](forecasts/) | The forecast record: each day's sealed forecasts, their scores, a script that checks the seals |
| [`quality/`](quality/README.md) | The data's quality, week by week: coverage per store and kind, freshness, gap days, spec fill, the monthly price checks |
| [SCHEMA.md](SCHEMA.md) | Every field, with units |
| [METHODOLOGY.md](METHODOLOGY.md) | What counts as a price and how a week is computed |
| [CHANGELOG.md](CHANGELOG.md) | One line per release, and any correction |

## Indices and forecast record

Seven daily indices of US retail prices (graphics cards, graphics cards against launch price, processors, DDR5 and DDR4 memory, NVMe SSDs, hard drives), chained from the stores' own prices, in [indices/](indices/). Every day Pricify also seals a forecast of each index and of graphics card and processor prices, 7, 30 and 90 days ahead: each day's forecasts carry a SHA-256 fingerprint chained to the day before, so none can be changed after the fact. They are here as they were sealed, with their scores as they come due, in [forecasts/](forecasts/); `python forecasts/verify_forecasts.py` checks every seal. Live at [pricify.ai/indices](https://pricify.ai/indices) and [pricify.ai/forecasts](https://pricify.ai/forecasts).

## Use it

```python
import pandas as pd

gpus = pd.read_excel("latest/pricify-latest.xlsx", sheet_name="rtx.live")
models = pd.read_excel("latest/pricify-latest.xlsx", sheet_name="rtx.live models")

import requests
doc = requests.get("https://raw.githubusercontent.com/pricify-ai/pc-hardware-prices/main/latest/json/cpu.live.json").json()
cpus = pd.json_normalize(doc["products"])
```

Each product carries a stable `product_id`, its part number and UPC, so weeks join to each other and to your own data.

## License and credit

[CC BY 4.0](LICENSE): use it for anything, including commercial work and model training, as long as you credit "Pricify (pricify.ai)" with a link. GitHub's "Cite this repository" button gives the citation ([CITATION.cff](CITATION.cff)).

The full catalog, daily and per-store detail and live data are available from [pricify.ai](https://pricify.ai).
