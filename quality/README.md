# Data quality

What a buyer checks of a dataset, measured and kept here: how many products each store prices, how many two stores price, how fresh the prices are, the days a store's coverage fell, how complete the products' facts are, and whether the prices are the ones on the stores' own pages.

## Coverage and freshness: 2026-W47

From the 7 days of the week the dataset holds (a store's own new price, in stock, at the end of each day). `Products`: priced by the store itself on at least one day of the week. `At the end`: on its last day. `At 2+ stores`: of those, priced by another store the same day too. `Gap days`: days on which the products priced fell under 70% of the median day of the 28 days to the week's end. `Prices in stock`, `median age`, `over 24 h` and `over 48 h`: each store's own price for each product shown in stock, and how long since a read last confirmed it, measured 2026-11-23T01:33-05:00. No price stands more than 72 hours without a read: it is taken down until one confirms it.

| Store | Products | At the end | At 2+ stores | Gap days | Prices in stock | Median age (h) | Over 24 h | Over 48 h | Price check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Newegg | 3230 | 2886 | 58.2% | 0 | 2908 | 2.2 | 0.0% | 0.0% | 100.0% of 15 |
| Micro Center | 2071 | 2047 | 62.5% | 0 | 2047 | 1.4 | 0.0% | 0.0% | 100.0% of 15 |
| Amazon | 1835 | 1682 | 74.9% | 0 | 1680 | 4.7 | 18.5% | 1.7% | not checked |
| B&H Photo | 1190 | 1107 | 76.2% | 0 | 1108 | 4.0 | 0.0% | 0.0% | 91.7% of 12 |
| OWC | 1166 | 1164 | 1.3% | 0 | 1164 | 3.5 | 0.0% | 0.0% | 100.0% of 10 |
| Central Computers | 793 | 785 | 87.0% | 0 | 785 | 1.2 | 0.0% | 0.0% | 100.0% of 12 |
| Best Buy | 460 | 433 | 88.7% | 0 | 433 | 24.4 | 50.1% | 4.6% | 100.0% of 9 |
| Saitech | 450 | 427 | 45.9% | 0 | 428 | 1.0 | 0.0% | 0.0% | 100.0% of 8 |
| Thermaltake Store | 383 | 379 | 63.9% | 0 | 379 | 2.6 | 0.0% | 0.0% | 100.0% of 12 |
| Memory.NET | 238 | 237 | 4.2% | 0 | 237 | 2.9 | 0.0% | 0.0% | 100.0% of 12 |
| CDW | 227 | 210 | 69.5% | 0 | 210 | 2.3 | 0.0% | 0.0% | 100.0% of 6 |
| Western Digital Store | 153 | 151 | 78.8% | 0 | 151 | 2.8 | 0.0% | 0.0% | not checked |
| SanDisk Store | 89 | 85 | 82.4% | 0 | 85 | 2.7 | 0.0% | 0.0% | not checked |
| Walmart | 68 | 58 | 86.2% | 0 | 56 | 2.7 | 0.0% | 0.0% | 100.0% of 8 |
| Phanteks Store | 65 | 64 | 85.9% | 0 | 64 | 2.6 | 0.0% | 0.0% | 100.0% of 8 |
| Seagate Store | 37 | 30 | 70.0% | 0 | 30 | 2.7 | 0.0% | 0.0% | 100.0% of 8 |
| Samsung Store | 28 | 26 | 100.0% | 0 | 26 | 2.6 | 0.0% | 0.0% | 100.0% of 8 |
| Adorama | 27 | 0 | n/a | 7 | 0 | n/a | n/a | n/a | not checked |
| Sabrent Store | 7 | 7 | 14.3% | 0 | 7 | 2.6 | 0.0% | 0.0% | 100.0% of 5 |
| Zalman Store | 4 | 4 | 0.0% | 0 | 4 | 2.6 | 0.0% | 0.0% | 100.0% of 2 |
| NZXT Store | 0 | 0 | n/a | 0 | 0 | n/a | n/a | n/a | not checked |

By kind. `Listed`: the products of that kind on the sites when the week was measured. `Key fields`: of the products priced in the week, those with every key field of their kind that applies to them (below), a part number and a UPC.

| Kind | Listed | Products | At the end | At 2+ stores | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| All products | 23142 | 7462 | 7196 | 34.6% | 0 | 2.6 | 0.4% | 79.5% |
| Graphics cards | 2442 | 331 | 311 | 44.1% | 0 | 1.0 | 0.2% | 98.5% |
| Graphics cards (enterprise) | 14 | 3 | 2 | 50.0% | 0 | 3.3 | 0.0% | 33.3% |
| Graphics cards (workstation) | 141 | 50 | 49 | 55.1% | 0 | 1.0 | 0.0% | 96.0% |
| Processors | 1179 | 266 | 259 | 50.6% | 0 | 1.2 | 0.0% | 70.7% |
| Processors (enterprise) | 556 | 126 | 121 | 33.9% | 0 | 3.0 | 0.0% | 60.3% |
| Processors (workstation) | 62 | 45 | 45 | 66.7% | 0 | 1.0 | 0.0% | 55.6% |
| SSDs | 2909 | 1074 | 999 | 34.1% | 0 | 3.3 | 0.3% | 93.7% |
| SSDs (enterprise) | 912 | 336 | 317 | 30.9% | 0 | 2.3 | 0.9% | 56.2% |
| Hard drives | 2903 | 566 | 541 | 50.6% | 0 | 2.7 | 0.4% | 93.3% |
| Hard drives (enterprise) | 1514 | 152 | 143 | 28.7% | 0 | 2.4 | 0.4% | 95.4% |
| Memory | 9351 | 2553 | 2460 | 8.3% | 0 | 3.2 | 0.0% | 60.9% |
| Memory (enterprise) | 4287 | 1201 | 1189 | 4.5% | 0 | 3.4 | 0.0% | 44.5% |
| Power supplies | 903 | 506 | 499 | 54.3% | 0 | 2.4 | 0.4% | 91.5% |
| Power supplies (enterprise) | 46 | 7 | 7 | 28.6% | 0 | 2.4 | 7.7% | 42.9% |
| Motherboards | 1393 | 418 | 407 | 67.3% | 0 | 1.2 | 0.2% | 98.3% |
| Motherboards (enterprise) | 8 | 6 | 6 | 33.3% | 0 | 1.2 | 0.0% | 33.3% |
| Motherboards (workstation) | 32 | 14 | 14 | 71.4% | 0 | 1.2 | 2.6% | 92.9% |
| PC cases | 1117 | 828 | 815 | 64.2% | 0 | 3.8 | 1.2% | 87.6% |
| cool | 468 | 449 | 437 | 41.4% | 0 | 3.3 | 0.3% | 93.8% |
| cool (enterprise) | 15 | 14 | 14 | 50.0% | 0 | 1.2 | 0.0% | 100.0% |
| cool (workstation) | 9 | 8 | 8 | 37.5% | 0 | 5.8 | 0.0% | 87.5% |
| fan | 477 | 471 | 468 | 33.8% | 0 | 2.2 | 1.1% | 87.3% |

Each key field alone, of the products priced in the week it applies to:

| Kind | Filled |
|---|---|
| Graphics cards | model 100.0%, memory 100.0%, part number 100.0%, UPC 98.5% |
| Processors | model 100.0%, part number 100.0%, UPC 70.7% |
| SSDs | capacity 100.0%, form factor 97.9%, interface 99.1%, part number 100.0%, UPC 95.9% |
| SSDs (enterprise) | endurance 65.2% |
| Hard drives | capacity 100.0%, form factor 98.8%, interface 96.6%, rpm (internal drives) 94.0%, part number 100.0%, UPC 98.9% |
| Memory | generation 100.0%, module 99.6%, size 100.0%, speed 99.7%, part number 100.0%, UPC 61.7% |
| Power supplies | wattage 100.0%, efficiency rating 95.5%, modularity 94.7%, form factor 97.2%, part number 100.0%, UPC 98.6% |
| Motherboards | socket 100.0%, chipset 99.3%, form factor 99.5%, memory type 99.0%, part number 100.0%, UPC 100.0% |
| PC cases | case type 92.1%, largest board 96.9%, part number 100.0%, UPC 98.6% |
| cool | part number 100.0%, UPC 93.8% |
| fan | part number 100.0%, UPC 87.3% |

Week by week, all products:

| Week | Days | Products | At 2+ stores (end) | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2026-W47 | 7 | 7462 | 34.6% | 0 | 2.6 | 0.4% | 79.5% |
| 2026-W46 | 7 | 6303 | 37.0% | 0 | 2.4 | 0.5% | 80.1% |

Every figure, every week: `coverage.csv` ([SCHEMA.md](../SCHEMA.md) gives its columns).

## Price checks

Once a month a random sample of each store's prices on the dataset's latest day is read again on the store's own product page, by another route than its collector, through a reader that takes the product's own price only (one product of a page that shows several, the store's own offer, the shop that held the price). `match`: the recorded price is on the page. `moved`: it isn't, but the price we hold now is (the store changed it since, and the change was read). `mismatch`: neither is, or the page gives the price as a marketplace seller's. `unreadable`: the page gave no price of the store's own, and `note` says why. The rate is matches and moves over the readable checks. Each store is checked once a month, on the day its collector's lane gets to it.

| Month | Stores | Readable | On the page or moved | Rate | Mismatches | Unreadable |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11 | 16 | 150 | 149 | 99.3% | 1 | 1 |

### 2026-11, store by store

| Store | Checked on | Day checked | Readable | Match | Moved | Mismatch | Unreadable | Rate | Read from |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| Micro Center | 2026-11-14 | 2026-11-13 | 15 | 15 | 0 | 0 | 0 | 100.0% | in a browser: the page of the shop that held the price, its buy box and data layer |
| Newegg | 2026-11-12 | 2026-11-11 | 15 | 14 | 1 | 0 | 0 | 100.0% | every price its product page states in its structured data |
| B&H Photo | 2026-11-14 | 2026-11-13 | 12 | 11 | 0 | 1 | 0 | 91.7% | in a browser: the page's record of the product (B&H's number) and its buy box |
| Central Computers | 2026-11-12 | 2026-11-11 | 12 | 12 | 0 | 0 | 0 | 100.0% | every price its product page states in its structured data |
| Memory.NET | 2026-11-12 | 2026-11-11 | 12 | 12 | 0 | 0 | 0 | 100.0% | every price its product page states in its structured data |
| Thermaltake Store | 2026-11-13 | 2026-11-12 | 12 | 12 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| Best Buy | 2026-11-14 | 2026-11-13 | 9 | 9 | 0 | 0 | 1 | 100.0% | in a browser: the product's own records on its page (price, seller, button) |
| OWC | 2026-11-12 | 2026-11-11 | 10 | 10 | 0 | 0 | 0 | 100.0% | every price its product page states in its structured data |
| Phanteks Store | 2026-11-13 | 2026-11-12 | 8 | 8 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| Saitech | 2026-11-14 | 2026-11-13 | 8 | 8 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| Samsung Store | 2026-11-13 | 2026-11-12 | 8 | 8 | 0 | 0 | 0 | 100.0% | its product page's own data: the price beside the drive's number, and its JSON-LD offer |
| Seagate Store | 2026-11-13 | 2026-11-12 | 8 | 8 | 0 | 0 | 0 | 100.0% | its series page's own data: the price beside the drive's part number |
| Walmart | 2026-11-13 | 2026-11-12 | 8 | 6 | 2 | 0 | 0 | 100.0% | its buy box, where Walmart itself holds it |
| CDW | 2026-11-12 | 2026-11-11 | 6 | 6 | 0 | 0 | 0 | 100.0% | every price its product page states in its structured data |
| Sabrent Store | 2026-11-13 | 2026-11-12 | 5 | 5 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| Zalman Store | 2026-11-13 | 2026-11-12 | 2 | 2 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |

Not checked in 2026-11: Adorama (its pages are behind a bot check), NZXT Store (its pages send shoppers to other stores), SanDisk Store (its pages draw the price by script), Western Digital Store (its pages draw the price by script); Amazon (not read yet this month).

Every check is a row of `price-checks.csv` (the product, the store, both prices, the page read and, where it gave no price of the store's own, why).
