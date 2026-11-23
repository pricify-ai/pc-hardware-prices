# PC hardware prices: weekly open data

Weekly prices and stock of the most popular PC components at US retailers, from the [Pricify](https://pricify.ai) price trackers: graphics cards, processors, SSDs, hard drives, memory, server memory, motherboards, PC cases and power supplies. One release every week, in Excel and JSON, free to use with credit.

**Latest: 2026-W47** (2026-11-16 to 2026-11-22, US Eastern) · [Excel](latest/pricify-latest.xlsx) · [JSON](latest/json/) · [all weeks](data/)

## This week

| Site | Tracks | Products | Biggest drop vs last week | Biggest rise | In stock at the most stores |
|---|---|---:|---|---|---|
| [rtx.live](https://rtx.live) | NVIDIA cards | 100 | ASUS GeForce RTX 5070 Ti PRIME Triple...: $1,299.99 (-18.8%) | MSI GeForce RTX 5070 VENTUS 3X Overcl...: $989.99 (+7.6%) | ASUS GeForce RTX 5060 Ti Prime Triple...: 6 retailers, 35 shops |
| [vga.live](https://vga.live) | AMD & Intel cards | 100 | AMD FirePro W4300 4GB GDDR5: $300.38 (-9.8%) | PowerColor AMD Radeon RX 9070 XT Red...: $1,399.99 (+23.9%) | ASUS PRIME Radeon RX 9070 XT OC Editi...: 6 retailers, 34 shops |
| [cpu.live](https://cpu.live) | Processors | 100 | Intel Core i9-12900K: $309.99 (-22.5%) | Intel Xeon 696X: $6,933.99 (+9.8%) | AMD Ryzen 7 9800X3D: 7 retailers, 35 shops |
| [ssd.live](https://ssd.live) | SSDs | 100 | Kingston A400 960GB 2.5" SATA: $129.99 (-24.8%) | Crucial X10 Pro 4TB Portable SSD Black: $524.99 (+18.0%) | Samsung 9100 PRO 2TB M.2 2280 NVMe PC...: 7 retailers, 35 shops |
| [hdd.live](https://hdd.live) | Hard drives | 100 | Western Digital Elements 8TB External...: $299.99 (-24.9%) | Western Digital WD_BLACK P10 Game Dri...: $259.00 (+20.5%) | Western Digital WD Red Plus 8TB 3.5"...: 8 retailers, 33 shops |
| [rams.live](https://rams.live) | Memory kits | 100 | Crucial 8GB DDR4-3200 CL22 (CT8G4DFRA...: $72.98 (-22.5%) | Corsair VENGEANCE 32GB (2x16GB) DDR5-...: $569.99 (+18.8%) | Corsair Vengeance RGB 64GB (2x32GB) D...: 4 retailers, 35 shops |
| [ecc.live](https://ecc.live) | Memory modules | 100 | Kingston 32GB DDR4-2666 CL19 ECC RDIM...: $419.99 (-23.6%) | Axiom 32GB DDR3-1333 CL9 ECC RDIMM (A...: $953.98 (+18.4%) | Kingston Fury Renegade Pro 128GB (4x3...: 3 retailers, 30 shops |
| [motherboards.live](https://motherboards.live) | Motherboards | 100 | MSI PRO B550M-P Micro-ATX AM4: $68.99 (-23.3%) | ASUS TUF GAMING B850-PLUS WIFI ATX AM5: $228.99 (+9.6%) | ASUS TUF GAMING X870-PRO WIFI7 W NEO...: 7 retailers, 35 shops |
| [pccase.live](https://pccase.live) | Cases | 100 | NZXT H7 Flow Mid Tower Black: $79.99 (-23.1%) | Corsair FRAME 5000D RS ARGB Mid Tower...: $189.99 (+8.6%) | Fractal Design North Mid Tower Black: 7 retailers, 35 shops |
| [psu.live](https://psu.live) | Power supplies | 100 | Thermaltake Toughpower GT 1000W 80+ G...: $99.99 (-23.1%) | Thermaltake Smart BX3 Pro 850W 80+ Br...: $89.99 (+20.0%) | Corsair RMx 1000W 80+ Gold Fully Modu...: 6 retailers, 35 shops |

Prices are the ones stores ask themselves for new products; marketplace sellers are never counted. Each site also has a table of every model (graphics cards, processors), chipset (motherboards), case type (PC cases) or size class (drives, memory, power supplies).

## What's inside

| Path | What |
|---|---|
| `latest/pricify-latest.xlsx` | The newest week: a tab per site, a tab of its models, chipsets, types or sizes, a Daily tab |
| `latest/json/<site>.json` | The newest week, one JSON document per site |
| `data/<year>/<week>/` | Every week, kept as released |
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
