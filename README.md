# PC hardware prices: weekly open data

Weekly prices and stock of the most popular PC components at US retailers, from the [Pricify](https://pricify.ai) price trackers: graphics cards, processors, SSDs, hard drives, memory, server memory, motherboards, PC cases and power supplies. One release every week, in Excel and JSON, free to use with credit.

**Latest: 2026-W46** (2026-11-09 to 2026-11-15, US Eastern) · [Excel](latest/pricify-latest.xlsx) · [JSON](latest/json/) · [all weeks](data/)

## This week

| Site | Tracks | Products | Biggest drop vs last week | Biggest rise | In stock at the most stores |
|---|---|---:|---|---|---|
| [rtx.live](https://rtx.live) | NVIDIA cards | 100 | PNY RTX Pro 4000 Blackwell Single-Fan...: $2,199.99 (-24.1%) | MSI GeForce RTX 5080 INSPIRE 3X Black...: $2,349.99 (+17.5%) | ASUS GeForce RTX 5060 Ti Prime Triple...: 6 retailers, 35 shops |
| [vga.live](https://vga.live) | AMD & Intel cards | 100 | PowerColor AMD Radeon RX 9070 XT Hell...: $869.99 (-20.9%) | PowerColor AMD Radeon RX 9060 XT Reap...: $489.99 (+22.5%) | ASUS PRIME Radeon RX 9070 XT OC Editi...: 6 retailers, 35 shops |
| [cpu.live](https://cpu.live) | Processors | 100 | AMD Ryzen 7 5800XT (100-100001582BOX): $169.99 (-22.4%) | Intel Core i7-12700KF: $284.99 (+7.7%) | AMD Ryzen 7 9850X3D: 6 retailers, 35 shops |
| [ssd.live](https://ssd.live) | SSDs | 100 | SanDisk Extreme 4TB Portable SSD Blac...: $429.99 (-24.6%) | Apricorn Aegis Fortress L3 16TB Porta...: $10,148.06 (+19.1%) | Samsung 870 EVO 1TB 2.5" SATA (MZ-77E...: 8 retailers, 35 shops |
| [hdd.live](https://hdd.live) | Hard drives | 100 | Western Digital Elements 5TB External...: $229.99 (-16.4%) | Western Digital My Book 16TB External...: $769.99 (+16.7%) | Western Digital My Passport 6TB Exter...: 7 retailers, 35 shops |
| [rams.live](https://rams.live) | Memory kits | 100 | Kingston FURY Renegade RGB memoria 32...: $736.35 (-16.9%) | Kingston FURY Beast 64GB (2x32GB) DDR...: $1,633.24 (+16.7%) | PNY Performance 16GB DDR4-3200 CL22: 5 retailers, 0 shops |
| [ecc.live](https://ecc.live) | Memory modules | 100 | Kingston 96GB DDR5-5600 CL46 ECC RDIM...: $3,195.00 (-19.1%) | Lenovo TruDDR4 16GB DDR4 ECC RDIMM: $255.39 (+8.6%) | Synology 16GB DDR4 ECC SO-DIMM (D4ES0...: 4 retailers, 0 shops |
| [motherboards.live](https://motherboards.live) | Motherboards | 100 | ASUS ROG STRIX B850-A GAMING WIFI ATX...: $172.99 (-24.5%) | MSI PRO B840M-B Micro-ATX AM5: $129.99 (+19.3%) | ASUS ROG CROSSHAIR X870E DARK HERO AT...: 7 retailers, 19 shops |
| [pccase.live](https://pccase.live) | Cases | 100 | Corsair AIR 5400 RS-R ARGB Triple Cha...: $169.99 (-24.1%) | HYTE Y70 Dual Chamber Mid Tower White: $219.99 (+15.8%) | Fractal Design North Mid Tower Black: 7 retailers, 35 shops |
| [psu.live](https://psu.live) | Power supplies | 100 | ASUS TUF 1200W 80+ Gold Fully Modular...: $153.59 (-20.0%) | MSI A850GLS MLG EDITION 850W 80+ Gold...: $122.99 (+20.1%) | Corsair RMx 1000W 80+ Gold Fully Modu...: 6 retailers, 35 shops |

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
