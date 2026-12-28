# PC hardware prices: weekly open data

Weekly prices and stock of the most popular PC components at US retailers, from the [Pricify](https://pricify.ai) price trackers: graphics cards, processors, SSDs, hard drives, memory, server memory, motherboards, PC cases and power supplies. One release every week, in Excel and JSON, free to use with credit.

**Latest: 2026-W52** (2026-12-21 to 2026-12-27, US Eastern) · [Excel](latest/pricify-latest.xlsx) · [JSON](latest/json/) · [all weeks](data/)

## This week

| Site | Tracks | Products | Biggest drop vs last week | Biggest rise | In stock at the most stores |
|---|---|---:|---|---|---|
| [rtx.live](https://rtx.live) | NVIDIA cards | 100 | ASUS GeForce RTX 5080 ProArt Overcloc...: $2,299.99 (-14.8%) | Gigabyte GeForce RTX 5070 Ti EAGLE IC...: $1,599.99 (+14.3%) | ASUS GeForce RTX 5060 Ti Dual Overclo...: 5 retailers, 346 shops |
| [vga.live](https://vga.live) | AMD & Intel cards | 100 | AMD Radeon Pro W7800 32GB GDDR6: $2,413.09 (-1.0%) | AMD Radeon PRO W6400 4GB GDDR6: $269.99 (+14.8%) | ASUS Prime Radeon RX 9070 XT OC Editi...: 5 retailers, 35 shops |
| [cpu.live](https://cpu.live) | Processors | 100 | Intel Core Ultra 5 250K Plus (Tray): $179.99 (-14.3%) | AMD Ryzen 7 5700X (100-100000926WOF): $215.99 (+16.8%) | AMD Ryzen 9 9950X3D (100-100000719WOF): 6 retailers, 35 shops |
| [ssd.live](https://ssd.live) | SSDs | 100 | SanDisk Creator Desk Drive 4TB Extern...: $549.99 (-30.1%) | Samsung T7 4TB Portable SSD: $999.99 (+24.6%) | Samsung 9100 PRO 2TB M.2 2280 NVMe PC...: 7 retailers, 35 shops |
| [hdd.live](https://hdd.live) | Hard drives | 100 | Western Digital WD Red Plus 10TB 3.5"...: $367.99 (-17.4%) | Western Digital WD Purple 6TB 3.5" 54...: $289.99 (+21.0%) | Western Digital WD Red Plus 8TB 3.5"...: 8 retailers, 8 shops |
| [rams.live](https://rams.live) | Memory kits | 100 | PNY XLR8 EPIC-X RGB 32GB (2x16GB) DDR...: $224.99 (-19.6%) | Kingston FURY Beast 32GB DDR5-6000 CL...: $726.48 (+21.1%) | Corsair VENGEANCE LPX 32GB (2x16GB) D...: 4 retailers, 17 shops |
| [ecc.live](https://ecc.live) | Server memory | 100 | Micron 32GB DDR5-6400 CL52 ECC RDIMM...: $1,761.99 (-7.6%) | TEAMGROUP T-Create Master 256GB (8x32...: $11,510.99 (+3.9%) | Samsung 32GB DDR5-6400 CL52 ECC RDIMM...: 4 retailers, 2 shops |
| [motherboards.live](https://motherboards.live) | Motherboards | 100 | MSI PRO B550M-P WIFI6E Micro-ATX AM4: $79.99 (-27.3%) | Gigabyte B650 GAMING X AX V2 ATX AM5: $194.99 (+18.2%) | ASUS TUF GAMING X870-PRO WIFI7 W NEO...: 7 retailers, 34 shops |
| [pccase.live](https://pccase.live) | Cases | 100 | Fractal Design Pop 2 Vision RGB Mid T...: $74.99 (-25.0%) | NZXT H9 Flow RGB 2025 Mid Tower Black: $209.99 (+40.0%) | Fractal Design Pop Air RGB TG Clear T...: 6 retailers, 31 shops |
| [psu.live](https://psu.live) | Power supplies | 100 | Thermaltake Toughpower GF A3 1050W 80...: $99.99 (-39.0%) | NZXT C1200 1200W 80+ Gold Fully Modul...: $199.99 (+66.7%) | Corsair RM1000x 1000W 80+ Gold Fully...: 6 retailers, 35 shops |

Prices are the ones stores ask themselves for new products; marketplace sellers are never counted. Each site also has a table of every model (graphics cards, processors), chipset (motherboards), case type (PC cases) or size class (drives, memory, power supplies).

## What's inside

| Path | What |
|---|---|
| `latest/pricify-latest.xlsx` | The newest week: a tab per site, a tab of its models, chipsets, types or sizes, a Daily tab |
| `latest/json/<site>.json` | The newest week, one JSON document per site |
| `data/<year>/<week>/` | Every week as released; one released again is named in [CHANGELOG.md](CHANGELOG.md) |
| [`products/changes.csv`](products/changes.csv) | Names, part numbers and UPCs corrected between releases, and products merged into one |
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

# Excel (needs openpyxl). UPC and part number are text: read as numbers, a UPC loses its leading zeros
text = {"UPC": str, "Part number": str}
gpus = pd.read_excel("latest/pricify-latest.xlsx", sheet_name="rtx.live", dtype=text)
models = pd.read_excel("latest/pricify-latest.xlsx", sheet_name="rtx.live models")

# JSON
import requests
doc = requests.get("https://raw.githubusercontent.com/pricify-ai/pc-hardware-prices/main/latest/json/cpu.live.json").json()
cpus = pd.json_normalize(doc["products"])
```

Each product carries a `product_id`, its part number and UPC, so weeks join to each other and to your own data; what we corrected about a product between two releases is in [products/changes.csv](products/changes.csv). The workbook's headings and the JSON's names for the same fields are side by side in [SCHEMA.md](SCHEMA.md).

## License and credit

[CC BY 4.0](LICENSE): use it for anything, including commercial work and model training, as long as you credit "Pricify (pricify.ai)" with a link. GitHub's "Cite this repository" button gives the citation ([CITATION.cff](CITATION.cff)).

The full catalog, daily and per-store detail and live data are available from [pricify.ai](https://pricify.ai).
