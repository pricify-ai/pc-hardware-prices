# PC hardware prices: weekly open data

Weekly prices and stock of the most popular PC components at US retailers, from the [Pricify](https://pricify.ai) price trackers: graphics cards, processors, SSDs, hard drives, memory, server memory, motherboards, PC cases and power supplies. One release every week, in Excel and JSON, free to use with credit.

**Latest: 2026-W49** (2026-11-30 to 2026-12-06, US Eastern) · [Excel](latest/pricify-latest.xlsx) · [JSON](latest/json/) · [all weeks](data/)

## This week

| Site | Tracks | Products | Biggest drop vs last week | Biggest rise | In stock at the most stores |
|---|---|---:|---|---|---|
| [rtx.live](https://rtx.live) | NVIDIA cards | 100 | PNY GeForce RTX 5060 Ti 16GB EPIC-X R...: $729.99 (-12.4%) | MSI GeForce RTX 5080 SUPRIM LIQUID SO...: $2,499.99 (+19.0%) | ASUS GeForce RTX 5060 Ti Dual Overclo...: 6 retailers, 370 shops |
| [vga.live](https://vga.live) | AMD & Intel cards | 95 | PowerColor AMD Radeon RX 9060 XT Reap...: $489.99 (-18.3%) | Gigabyte AMD Radeon RX 9070 XT Gaming...: $1,049.99 (+16.7%) | Gigabyte AMD Radeon RX 9070 XT Gaming...: 4 retailers, 30 shops |
| [cpu.live](https://cpu.live) | Processors | 100 | AMD EPYC 4345P: $349.99 (-22.2%) | AMD Ryzen 7 5700X: $189.00 (+23.5%) | AMD Ryzen 9 9950X3D: 6 retailers, 35 shops |
| [ssd.live](https://ssd.live) | SSDs | 100 | Solidigm D7-P5620 6.4TB U.2 NVMe PCIe...: $3,450.00 (-22.5%) | SanDisk Optimus GX PRO 8100 2TB M.2 2...: $429.99 (+22.9%) | Samsung 990 PRO 2TB M.2 2280 NVMe PCI...: 7 retailers, 34 shops |
| [hdd.live](https://hdd.live) | Hard drives | 100 | Western Digital My Passport Ultra 6TB...: $319.22 (-23.1%) | Western Digital My Passport 6TB Exter...: $289.99 (+20.8%) | Western Digital WD Black 8TB 3.5" 720...: 7 retailers, 34 shops |
| [rams.live](https://rams.live) | Memory kits | 100 | TEAMGROUP T-Force Delta RGB 32GB (2x1...: $499.99 (-24.2%) | Corsair VENGEANCE 32GB DDR5-4800 CL40...: $503.99 (+20.3%) | Corsair Vengeance LPX 32GB (2x16GB) D...: 4 retailers, 25 shops |
| [ecc.live](https://ecc.live) | Memory modules | 100 | AddOn JEDEC 32GB DDR4-2400 CL17 ECC R...: $193.84 (-13.3%) | V-color 128GB (4x32GB) DDR5-6400 CL52...: $6,399.00 (+23.2%) | TEAMGROUP T-Create Master 128GB (4x32...: 3 retailers, 28 shops |
| [motherboards.live](https://motherboards.live) | Motherboards | 100 | Gigabyte A520M S2H Micro-ATX AM4: $71.99 (-17.2%) | ASUS ROG MAXIMUS Z890 HERO ATX LGA1851: $446.08 (+24.3%) | Gigabyte X870 EAGLE WIFI7 ATX AM5: 6 retailers, 31 shops |
| [pccase.live](https://pccase.live) | Cases | 100 | Corsair FRAME 4000D RS Mid Tower Black: $84.99 (-23.4%) | Thermaltake CTE E550 TG Matcha Green...: $159.99 (+23.1%) | Fractal Design North XL Full Tower Black: 6 retailers, 28 shops |
| [psu.live](https://psu.live) | Power supplies | 100 | Thermaltake Toughpower GT 1200W 80+ G...: $116.99 (-22.0%) | Thermaltake Toughpower PT 850W 80+ Pl...: $159.99 (+23.1%) | Corsair RM750e 750W 80+ Gold Fully Mo...: 6 retailers, 35 shops |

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
