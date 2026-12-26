# PC hardware prices: weekly open data

Weekly prices and stock of the most popular PC components at US retailers, from the [Pricify](https://pricify.ai) price trackers: graphics cards, processors, SSDs, hard drives, memory, server memory, motherboards, PC cases and power supplies. One release every week, in Excel and JSON, free to use with credit.

**Latest: 2026-W51** (2026-12-14 to 2026-12-20, US Eastern) · [Excel](latest/pricify-latest.xlsx) · [JSON](latest/json/) · [all weeks](data/)

## This week

| Site | Tracks | Products | Biggest drop vs last week | Biggest rise | In stock at the most stores |
|---|---|---:|---|---|---|
| [rtx.live](https://rtx.live) | NVIDIA cards | 100 | ASUS GeForce RTX 5070 Ti PRIME Triple...: $1,299.99 (-18.8%) | MSI GeForce RTX 5070 Ti VENTUS 3X Ove...: $1,599.99 (+23.1%) | MSI GeForce RTX 5060 SHADOW 2X Overcl...: 5 retailers, 401 shops |
| [vga.live](https://vga.live) | AMD & Intel cards | 94 | PowerColor AMD Radeon RX 9070 XT Reap...: $969.99 (-15.7%) | PowerColor AMD Radeon RX 9060 XT Reap...: $599.99 (+20.0%) | ASUS PRIME Radeon RX 9070 XT OC Editi...: 5 retailers, 35 shops |
| [cpu.live](https://cpu.live) | Processors | 100 | Intel Core Ultra 9 285K: $379.99 (-19.1%) | Intel Core Ultra 5 250K Plus: $179.99 (+20.0%) | AMD Ryzen 9 9950X3D (100-100000719WOF): 6 retailers, 35 shops |
| [ssd.live](https://ssd.live) | SSDs | 100 | KLEVV CRAS C910G 500GB M.2 2280 NVMe...: $83.99 (-23.6%) | Samsung T5 EVO 4TB Portable SSD: $485.98 (+21.5%) | Samsung 990 PRO 2TB M.2 2280 NVMe PCI...: 7 retailers, 35 shops |
| [hdd.live](https://hdd.live) | Hard drives | 100 | Toshiba X300 12TB 3.5" 7200 RPM SATA: $303.99 (-20.0%) | Western Digital BLACK D10 Game Drive...: $434.99 (+20.8%) | Western Digital WD Gold 16TB 3.5" 720...: 7 retailers, 29 shops |
| [rams.live](https://rams.live) | Memory kits | 100 | Kingston FURY Beast 64GB DDR5-5600 CL...: $1,249.99 (-20.8%) | Kingston FURY Beast RGB 64GB (2x32GB)...: $2,059.99 (+18.7%) | Corsair Vengeance LPX 32GB (2x16GB) D...: 5 retailers, 23 shops |
| [ecc.live](https://ecc.live) | Server memory | 100 | SK hynix 32GB DDR5-5600 ECC RDIMM (HM...: $1,524.00 (-19.0%) | SK hynix 32GB DDR5-4800 ECC RDIMM (HM...: $1,681.00 (+6.3%) | Samsung 32GB DDR5-6400 ECC RDIMM (M32...: 4 retailers, 2 shops |
| [motherboards.live](https://motherboards.live) | Motherboards | 100 | ASUS PRO Q870M-C-CSM Micro-ATX LGA1851: $44.04 (-20.0%) | ASUS ROG CROSSHAIR X870E HERO ATX AM5: $565.99 (+15.7%) | ASUS TUF GAMING X870-PRO WIFI7 W NEO...: 6 retailers, 35 shops |
| [pccase.live](https://pccase.live) | Cases | 100 | Corsair 3500X RS-R ARGB Mid Tower Black: $89.99 (-24.4%) | Lian Li Vector V100R MINI Mini Tower...: $64.99 (+8.3%) | Fractal Design North Mid Tower Black: 6 retailers, 29 shops |
| [psu.live](https://psu.live) | Power supplies | 100 | Lian Li Edge 1200W 80+ Gold Fully Mod...: $136.79 (-22.5%) | Corsair SF 750W 80+ Platinum Fully Mo...: $159.99 (+15.9%) | ASUS Pro WS 3000W 80+ Platinum Fully...: 6 retailers, 35 shops |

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
