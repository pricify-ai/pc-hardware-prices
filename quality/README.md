# Data quality

What a buyer checks of a dataset, measured and kept here: how many products each store prices, how many two stores price, how fresh the prices are, the days a store's coverage fell, how complete the products' facts are, and whether the prices are the ones on the stores' own pages.

## Coverage and freshness: 2026-W46

From the 7 days of the week the dataset holds (a store's own new price, in stock, at the end of each day). `Products`: priced by the store itself on at least one day of the week. `At the end`: on its last day. `At 2+ stores`: of those, priced by another store the same day too. `Gap days`: days on which the products priced fell under 70% of the median day of the 28 days to the week's end. `Prices in stock`, `median age`, `over 24 h` and `over 48 h`: each store's own price for each product shown in stock, and how long since a read last confirmed it, measured 2026-11-16T01:27-05:00. No price stands more than 72 hours without a read: it is taken down until one confirms it.

| Store | Products | At the end | At 2+ stores | Gap days | Prices in stock | Median age (h) | Over 24 h | Over 48 h | Price check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Newegg | 2787 | 2559 | 59.9% | 0 | 2554 | 1.7 | 0.0% | 0.0% | 100.0% of 15 |
| Amazon | 1847 | 1721 | 76.2% | 0 | 1722 | 5.3 | 14.6% | 1.7% | not checked |
| Micro Center | 1598 | 1585 | 68.6% | 0 | 1585 | 0.2 | 0.0% | 0.0% | 100.0% of 15 |
| B&H Photo | 1149 | 1084 | 75.8% | 0 | 1082 | 6.8 | 0.0% | 0.0% | 91.7% of 12 |
| OWC | 953 | 820 | 1.8% | 0 | 820 | 8.9 | 0.0% | 0.0% | 100.0% of 10 |
| Central Computers | 700 | 682 | 86.1% | 0 | 682 | 1.6 | 0.0% | 0.0% | 100.0% of 12 |
| Saitech | 426 | 419 | 43.7% | 0 | 418 | 1.1 | 0.0% | 0.0% | 100.0% of 8 |
| Best Buy | 375 | 357 | 87.4% | 0 | 356 | 4.4 | 9.3% | 0.0% | 100.0% of 9 |
| Memory.NET | 235 | 235 | 3.8% | 0 | 235 | 3.4 | 0.0% | 0.0% | 100.0% of 12 |
| CDW | 204 | 196 | 69.4% | 0 | 196 | 2.4 | 0.0% | 0.0% | 100.0% of 6 |
| Thermaltake Store | 202 | 200 | 86.0% | 0 | 200 | 2.8 | 0.0% | 0.0% | 100.0% of 12 |
| Western Digital Store | 156 | 154 | 79.9% | 0 | 154 | 2.9 | 0.0% | 0.0% | not checked |
| SanDisk Store | 90 | 83 | 83.1% | 0 | 83 | 2.8 | 0.0% | 0.0% | not checked |
| Adorama | 77 | 47 | 91.5% | 7 | 48 | 30.3 | 85.4% | 43.8% | not checked |
| Walmart | 74 | 53 | 83.0% | 0 | 52 | 0.6 | 1.9% | 0.0% | 100.0% of 8 |
| Seagate Store | 35 | 29 | 75.9% | 0 | 29 | 2.8 | 0.0% | 0.0% | 100.0% of 8 |
| Phanteks Store | 30 | 29 | 79.3% | 0 | 29 | 2.8 | 0.0% | 0.0% | 100.0% of 8 |
| Samsung Store | 26 | 25 | 100.0% | 0 | 25 | 2.8 | 0.0% | 0.0% | 100.0% of 8 |
| Sabrent Store | 7 | 7 | 14.3% | 0 | 7 | 2.8 | 0.0% | 0.0% | 100.0% of 5 |
| NZXT Store | 5 | 0 | n/a | 3 | 0 | n/a | n/a | n/a | not checked |
| Zalman Store | 2 | 2 | 0.0% | 0 | 2 | 2.8 | 0.0% | 0.0% | 100.0% of 2 |

By kind. `Listed`: the products of that kind on the sites when the week was measured. `Key fields`: of the products priced in the week, those with every key field of their kind that applies to them (below), a part number and a UPC.

| Kind | Listed | Products | At the end | At 2+ stores | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| All products | 21648 | 6303 | 5975 | 37.0% | 0 | 2.4 | 0.5% | 80.1% |
| Graphics cards | 2424 | 336 | 310 | 43.9% | 0 | 0.2 | 0.0% | 98.5% |
| Graphics cards (enterprise) | 14 | 3 | 3 | 0.0% | 0 | 1.8 | 0.0% | 33.3% |
| Graphics cards (workstation) | 139 | 52 | 47 | 53.2% | 0 | 1.0 | 0.0% | 96.2% |
| Processors | 1111 | 261 | 253 | 50.2% | 0 | 2.7 | 0.0% | 70.5% |
| Processors (enterprise) | 528 | 119 | 115 | 35.7% | 0 | 2.7 | 0.0% | 58.0% |
| Processors (workstation) | 61 | 44 | 44 | 63.6% | 0 | 2.7 | 0.0% | 54.5% |
| SSDs | 2854 | 1073 | 1034 | 35.1% | 0 | 2.7 | 1.3% | 93.4% |
| SSDs (enterprise) | 907 | 327 | 322 | 27.0% | 0 | 3.5 | 0.2% | 54.7% |
| Hard drives | 2881 | 559 | 540 | 52.8% | 0 | 2.9 | 0.0% | 93.0% |
| Hard drives (enterprise) | 1499 | 146 | 138 | 29.0% | 0 | 2.9 | 0.0% | 96.6% |
| Memory | 9023 | 2322 | 2117 | 10.2% | 0 | 4.2 | 0.1% | 61.0% |
| Memory (enterprise) | 4106 | 1069 | 932 | 5.5% | 0 | 8.8 | 0.1% | 44.1% |
| Power supplies | 890 | 501 | 494 | 55.9% | 0 | 2.4 | 0.0% | 91.6% |
| Power supplies (enterprise) | 46 | 7 | 6 | 33.3% | 0 | 2.6 | 0.0% | 42.9% |
| Motherboards | 1356 | 419 | 408 | 68.9% | 0 | 1.2 | 0.0% | 98.6% |
| Motherboards (enterprise) | 7 | 5 | 5 | 40.0% | 0 | 0.4 | 0.0% | 40.0% |
| Motherboards (workstation) | 32 | 14 | 14 | 78.6% | 0 | 1.4 | 0.0% | 92.9% |
| PC cases | 1109 | 832 | 819 | 64.1% | 0 | 1.7 | 1.4% | 86.8% |

Each key field alone, of the products priced in the week it applies to:

| Kind | Filled |
|---|---|
| Graphics cards | model 100.0%, memory 100.0%, part number 100.0%, UPC 98.5% |
| Processors | model 100.0%, part number 100.0%, UPC 70.5% |
| SSDs | capacity 100.0%, form factor 97.8%, interface 99.0%, part number 100.0%, UPC 95.7% |
| SSDs (enterprise) | endurance 63.6% |
| Hard drives | capacity 100.0%, form factor 98.4%, interface 96.1%, rpm (internal drives) 93.2%, part number 100.0%, UPC 99.5% |
| Memory | generation 99.9%, module 99.4%, size 100.0%, speed 99.7%, part number 100.0%, UPC 61.9% |
| Power supplies | wattage 100.0%, efficiency rating 95.6%, modularity 94.4%, form factor 97.2%, part number 100.0%, UPC 98.2% |
| Motherboards | socket 100.0%, chipset 99.5%, form factor 99.8%, memory type 99.0%, part number 100.0%, UPC 100.0% |
| PC cases | case type 91.8%, largest board 95.8%, part number 100.0%, UPC 98.3% |

Week by week, all products:

| Week | Days | Products | At 2+ stores (end) | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|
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
