# Data quality

What a buyer checks of a dataset, measured and kept here: how many products each store prices, how many two stores price, how fresh the prices are, the days a store's coverage fell, how complete the products' facts are, and whether the prices are the ones on the stores' own pages.

## Coverage and freshness: 2026-W48

From the 7 days of the week the dataset holds (a store's own new price, in stock, at the end of each day). `Products`: priced by the store itself on at least one day of the week. `At the end`: on its last day. `At 2+ stores`: of those, priced by another store the same day too. `Gap days`: days on which the products priced fell under 70% of the median day of the 28 days to the week's end. `Prices in stock`, `median age`, `over 24 h` and `over 48 h`: each store's own price for each product shown in stock, and how long since a read last confirmed it, measured 2026-11-30T01:37-05:00. No price stands more than 72 hours without a read: it is taken down until one confirms it.

| Store | Products | At the end | At 2+ stores | Gap days | Prices in stock | Median age (h) | Over 24 h | Over 48 h | Price check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Newegg | 3148 | 2471 | 57.1% | 0 | 2459 | 0.1 | 0.0% | 0.0% | 100.0% of 15 |
| Micro Center | 2061 | 2007 | 60.9% | 0 | 2006 | 0.3 | 0.0% | 0.0% | 100.0% of 15 |
| Amazon | 1824 | 1590 | 73.1% | 0 | 1588 | 3.5 | 9.7% | 0.4% | not checked |
| B&H Photo | 1203 | 1104 | 74.4% | 0 | 1102 | 5.7 | 0.0% | 0.0% | 91.7% of 12 |
| OWC | 1166 | 1160 | 1.4% | 0 | 1160 | 3.4 | 0.0% | 0.0% | 100.0% of 10 |
| Central Computers | 793 | 781 | 86.4% | 0 | 781 | 0.6 | 0.0% | 0.0% | 100.0% of 12 |
| Saitech | 451 | 434 | 45.9% | 0 | 437 | 0.8 | 0.0% | 0.0% | 100.0% of 8 |
| Best Buy | 412 | 260 | 88.8% | 0 | 260 | 1.6 | 5.8% | 0.0% | 100.0% of 9 |
| Thermaltake Store | 380 | 368 | 50.0% | 0 | 368 | 2.2 | 0.0% | 0.0% | 100.0% of 12 |
| Memory.NET | 241 | 241 | 5.8% | 0 | 241 | 2.7 | 0.0% | 0.0% | 100.0% of 12 |
| CDW | 221 | 209 | 68.9% | 0 | 209 | 1.9 | 0.0% | 0.0% | 100.0% of 6 |
| Western Digital Store | 151 | 149 | 77.9% | 0 | 149 | 2.3 | 0.0% | 0.0% | not checked |
| SanDisk Store | 85 | 72 | 80.6% | 0 | 72 | 2.3 | 0.0% | 0.0% | not checked |
| Walmart | 70 | 54 | 87.0% | 0 | 53 | 2.8 | 1.9% | 0.0% | 100.0% of 8 |
| Phanteks Store | 64 | 64 | 79.7% | 0 | 64 | 2.2 | 0.0% | 0.0% | 100.0% of 8 |
| Seagate Store | 36 | 24 | 75.0% | 0 | 24 | 2.2 | 0.0% | 0.0% | 100.0% of 8 |
| Samsung Store | 25 | 22 | 95.5% | 0 | 22 | 2.2 | 0.0% | 0.0% | 100.0% of 8 |
| Sabrent Store | 7 | 7 | 14.3% | 0 | 7 | 2.2 | 0.0% | 0.0% | 100.0% of 5 |
| Zalman Store | 4 | 4 | 0.0% | 0 | 4 | 2.2 | 0.0% | 0.0% | 100.0% of 2 |
| Adorama | 0 | 0 | n/a | 7 | 0 | n/a | n/a | n/a | not checked |
| NZXT Store | 0 | 0 | n/a | 0 | 0 | n/a | n/a | n/a | not checked |

By kind. `Listed`: the products of that kind on the sites when the week was measured. `Key fields`: of the products priced in the week, those with every key field of their kind that applies to them (below), a part number and a UPC.

| Kind | Listed | Products | At the end | At 2+ stores | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| All products | 23438 | 7420 | 6954 | 33.4% | 0 | 0.9 | 0.1% | 79.5% |
| Graphics cards | 2452 | 332 | 298 | 41.9% | 0 | 0.2 | 0.2% | 99.1% |
| Graphics cards (enterprise) | 14 | 2 | 2 | 50.0% | 0 | 0.5 | 0.0% | 50.0% |
| Graphics cards (workstation) | 143 | 51 | 50 | 58.0% | 0 | 0.6 | 1.0% | 96.1% |
| Processors | 1183 | 264 | 255 | 51.8% | 0 | 0.7 | 0.0% | 70.1% |
| Processors (enterprise) | 556 | 126 | 123 | 39.0% | 0 | 0.6 | 0.0% | 59.5% |
| Processors (workstation) | 62 | 45 | 44 | 65.9% | 0 | 0.7 | 0.0% | 55.6% |
| SSDs | 2962 | 1058 | 968 | 32.7% | 0 | 0.7 | 0.0% | 93.4% |
| SSDs (enterprise) | 914 | 334 | 315 | 28.9% | 0 | 0.9 | 0.0% | 56.0% |
| Hard drives | 2918 | 553 | 531 | 51.0% | 0 | 1.8 | 0.1% | 92.8% |
| Hard drives (enterprise) | 1518 | 149 | 144 | 27.1% | 0 | 1.9 | 0.4% | 94.6% |
| Memory | 9502 | 2551 | 2359 | 8.4% | 0 | 3.2 | 0.0% | 61.0% |
| Memory (enterprise) | 4356 | 1214 | 1171 | 5.3% | 0 | 3.2 | 0.0% | 45.2% |
| Power supplies | 923 | 510 | 491 | 53.6% | 0 | 0.6 | 0.1% | 92.4% |
| Power supplies (enterprise) | 46 | 7 | 6 | 33.3% | 0 | 0.9 | 0.0% | 42.9% |
| Motherboards | 1410 | 413 | 393 | 66.4% | 0 | 0.6 | 0.0% | 98.3% |
| Motherboards (enterprise) | 8 | 6 | 6 | 33.3% | 0 | 0.6 | 0.0% | 33.3% |
| Motherboards (workstation) | 32 | 14 | 13 | 69.2% | 0 | 0.6 | 0.0% | 92.9% |
| PC cases | 1136 | 830 | 795 | 57.9% | 0 | 0.7 | 0.2% | 87.6% |
| cool | 473 | 441 | 411 | 39.7% | 0 | 1.5 | 0.0% | 94.1% |
| cool (enterprise) | 15 | 14 | 14 | 50.0% | 0 | 0.6 | 0.0% | 100.0% |
| cool (workstation) | 9 | 8 | 8 | 37.5% | 0 | 2.9 | 0.0% | 87.5% |
| fan | 479 | 468 | 453 | 29.8% | 0 | 0.9 | 0.0% | 87.4% |

Each key field alone, of the products priced in the week it applies to:

| Kind | Filled |
|---|---|
| Graphics cards | model 100.0%, memory 100.0%, part number 100.0%, UPC 99.1% |
| Processors | model 100.0%, part number 100.0%, UPC 70.1% |
| SSDs | capacity 100.0%, form factor 97.9%, interface 99.0%, part number 100.0%, UPC 95.7% |
| SSDs (enterprise) | endurance 65.3% |
| Hard drives | capacity 100.0%, form factor 98.6%, interface 96.2%, rpm (internal drives) 94.2%, part number 100.0%, UPC 98.9% |
| Memory | generation 100.0%, module 99.5%, size 100.0%, speed 99.7%, part number 100.0%, UPC 61.7% |
| Power supplies | wattage 100.0%, efficiency rating 95.7%, modularity 95.7%, form factor 97.5%, part number 100.0%, UPC 98.6% |
| Motherboards | socket 100.0%, chipset 99.3%, form factor 99.5%, memory type 99.3%, part number 100.0%, UPC 100.0% |
| PC cases | case type 92.2%, largest board 97.0%, part number 100.0%, UPC 98.4% |
| cool | part number 100.0%, UPC 94.1% |
| fan | part number 100.0%, UPC 87.4% |

Week by week, all products:

| Week | Days | Products | At 2+ stores (end) | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2026-W48 | 7 | 7420 | 33.4% | 0 | 0.9 | 0.1% | 79.5% |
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
