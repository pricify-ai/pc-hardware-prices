# PC hardware prices: weekly open data

Weekly prices and stock of the most popular PC components at US retailers, from the [Pricify](https://pricify.ai) price trackers: graphics cards, processors, SSDs, hard drives, memory, server memory, motherboards, PC cases and power supplies. One release every week, in Excel and JSON, free to use with credit.

**Latest: 2026-W48** (2026-11-23 to 2026-11-29, US Eastern) · [Excel](latest/pricify-latest.xlsx) · [JSON](latest/json/) · [all weeks](data/)

## This week

| Site | Tracks | Products | Biggest drop vs last week | Biggest rise | In stock at the most stores |
|---|---|---:|---|---|---|
| [rtx.live](https://rtx.live) | NVIDIA cards | 100 | MSI GeForce RTX 5070 Ti VENTUS 3X Ove...: $1,412.71 (-11.7%) | NVIDIA RTX Pro 4000 Blackwell Single-...: $2,599.99 (+23.8%) | ASUS GeForce RTX 5060 Ti Dual Overclo...: 5 retailers, 316 shops |
| [vga.live](https://vga.live) | AMD & Intel cards | 100 | ASRock AMD Radeon RX 9060 XT Challeng...: $599.99 (-14.3%) | Yeston AMD Radeon RX 9070 XT Sakura A...: $1,199.99 (+20.0%) | ASUS Prime Radeon RX 9070 GRE EVO OC...: 5 retailers, 30 shops |
| [cpu.live](https://cpu.live) | Processors | 100 | AMD Ryzen Threadripper 7960X: $799.99 (-20.0%) | Intel Core Ultra 5 235: $307.12 (+8.5%) | AMD Ryzen Threadripper PRO 9955WX: 6 retailers, 34 shops |
| [ssd.live](https://ssd.live) | SSDs | 100 | Apricorn Aegis Fortress L3 16TB Porta...: $8,947.15 (-20.2%) | Crucial X10 Pro 4TB Portable SSD Black: $599.99 (+14.3%) | Samsung T9 1TB Portable SSD: 7 retailers, 35 shops |
| [hdd.live](https://hdd.live) | Hard drives | 100 | Western Digital My Book 22TB External...: $939.99 (-24.2%) | Western Digital My Passport Ultra 4TB...: $249.99 (+6.8%) | Western Digital WD Gold 12TB 3.5" 720...: 7 retailers, 35 shops |
| [rams.live](https://rams.live) | Memory kits | 100 | Patriot Viper Steel 32GB (2x16GB) DDR...: $232.99 (-22.3%) | G.SKILL Trident Z5 RGB 32GB (2x16GB)...: $599.99 (+20.0%) | PNY 32GB (2x16GB) DDR4-3200 CL22 SO-D...: 4 retailers, 29 shops |
| [ecc.live](https://ecc.live) | Memory modules | 100 | Total Micro TwinRAM 16GB DDR5-4800 CL...: $1,054.99 (-17.8%) | Micron 32GB DDR5-6400 ECC RDIMM (MTC2...: $2,089.00 (+9.5%) | Kingston Fury Renegade Pro 128GB (4x3...: 3 retailers, 29 shops |
| [motherboards.live](https://motherboards.live) | Motherboards | 100 | Gigabyte B550M DS3H AC R2 Micro-ATX AM4: $99.99 (-23.1%) | Gigabyte B860M EAGLE PLUS WIFI6E Micr...: $138.99 (+21.9%) | ASUS TUF GAMING X870-PRO WIFI7 W NEO...: 6 retailers, 33 shops |
| [pccase.live](https://pccase.live) | Cases | 100 | Fractal Design Pop 2 Vision Black: $67.99 (-24.4%) | NZXT H6 Flow Mid Tower White: $70.39 (+17.3%) | Fractal Design North Mid Tower Black: 7 retailers, 30 shops |
| [psu.live](https://psu.live) | Power supplies | 100 | Thermaltake Smart BM3 850W 80+ Bronze...: $69.99 (-23.1%) | Thermaltake Toughpower GF A3 ATX 850W...: $119.99 (+20.0%) | Corsair RM750e 750W 80+ Gold Fully Mo...: 6 retailers, 35 shops |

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
