# Data quality

What a buyer checks of a dataset, measured and kept here: how many products each store prices, how many two stores price, how fresh the prices are, the days a store's coverage fell, how complete the products' facts are, and whether the prices are the ones on the stores' own pages.

## Coverage and freshness: 2026-W50

From the 7 days of the week the dataset holds (a store's own new price, in stock, at the end of each day). `Products`: priced by the store itself on at least one day of the week. `At the end`: on its last day. `At 2+ stores`: of those, priced by another store the same day too. `Gap days`: days on which the products priced fell under 70% of the median day of the 28 days to the week's end. `Prices in stock`, `median age`, `over 24 h` and `over 48 h`: each store's own price for each product shown in stock, and how long since a read last confirmed it, measured 2026-12-14T01:45-05:00. No price stands more than 72 hours without a read: it is taken down until one confirms it.

| Store | Products | At the end | At 2+ stores | Gap days | Prices in stock | Median age (h) | Over 24 h | Over 48 h | Price check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Newegg | 2933 | 2506 | 60.6% | 0 | 2505 | 3.3 | 0.1% | 0.0% | 86.7% of 15 |
| Micro Center | 2054 | 2028 | 62.4% | 0 | 2028 | 0.2 | 0.0% | 0.0% | 80.0% of 15 |
| Amazon | 1775 | 1632 | 71.4% | 0 | 1632 | 2.5 | 4.5% | 1.0% | not checked |
| B&H Photo | 1232 | 1114 | 75.8% | 0 | 1114 | 3.6 | 0.0% | 0.0% | 100.0% of 12 |
| OWC | 1165 | 1159 | 1.5% | 0 | 1159 | 3.3 | 0.0% | 0.0% | 100.0% of 10 |
| Central Computers | 988 | 951 | 79.4% | 0 | 951 | 1.7 | 0.0% | 0.0% | 100.0% of 12 |
| Saitech | 479 | 453 | 45.9% | 0 | 452 | 0.8 | 0.0% | 0.0% | 100.0% of 8 |
| Thermaltake Store | 381 | 374 | 65.0% | 0 | 374 | 1.2 | 0.0% | 0.0% | 100.0% of 12 |
| CDW | 345 | 332 | 47.6% | 0 | 332 | 1.6 | 0.6% | 0.6% | 100.0% of 6 |
| Best Buy | 269 | 237 | 87.3% | 0 | 239 | 6.3 | 0.0% | 0.0% | 100.0% of 10 |
| Memory.NET | 241 | 238 | 5.9% | 0 | 238 | 2.4 | 0.0% | 0.0% | 100.0% of 12 |
| Western Digital Store | 149 | 144 | 75.7% | 0 | 144 | 1.4 | 0.0% | 0.0% | not checked |
| SanDisk Store | 71 | 61 | 83.6% | 0 | 60 | 1.3 | 0.0% | 0.0% | not checked |
| Phanteks Store | 68 | 66 | 84.8% | 0 | 66 | 1.2 | 0.0% | 0.0% | 100.0% of 8 |
| Walmart | 63 | 46 | 87.0% | 0 | 46 | 2.2 | 2.2% | 0.0% | 100.0% of 8 |
| Seagate Store | 27 | 25 | 68.0% | 1 | 25 | 1.3 | 0.0% | 0.0% | 100.0% of 7 |
| Samsung Store | 22 | 21 | 100.0% | 0 | 20 | 1.3 | 0.0% | 0.0% | 100.0% of 8 |
| Sabrent Store | 7 | 7 | 14.3% | 0 | 7 | 1.3 | 0.0% | 0.0% | 100.0% of 5 |
| Zalman Store | 4 | 4 | 0.0% | 0 | 4 | 1.2 | 0.0% | 0.0% | 100.0% of 2 |
| Adorama | 0 | 0 | n/a | 0 | 0 | n/a | n/a | n/a | not checked |

By kind. `Listed`: the products of that kind on the sites when the week was measured. `Key fields`: of the products priced in the week, those with every key field of their kind that applies to them (below), a part number and a UPC.

| Kind | Listed | Products | At the end | At 2+ stores | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| All products | 24267 | 7506 | 7150 | 34.2% | 0 | 2.2 | 0.2% | 78.3% |
| Graphics cards | 2503 | 325 | 313 | 45.4% | 0 | 1.0 | 0.0% | 94.8% |
| Graphics cards (enterprise) | 57 | 4 | 4 | 25.0% | 0 | 1.6 | 0.0% | 25.0% |
| Graphics cards (workstation) | 170 | 68 | 67 | 56.7% | 0 | 1.6 | 0.0% | 80.9% |
| Processors | 1187 | 272 | 259 | 49.4% | 0 | 1.7 | 0.0% | 69.1% |
| Processors (enterprise) | 580 | 133 | 125 | 35.2% | 0 | 1.1 | 0.0% | 58.6% |
| Processors (workstation) | 65 | 44 | 43 | 60.5% | 0 | 0.7 | 0.0% | 54.5% |
| SSDs | 3079 | 1041 | 966 | 33.3% | 0 | 1.7 | 0.0% | 93.1% |
| SSDs (enterprise) | 955 | 340 | 325 | 30.2% | 0 | 1.5 | 0.0% | 55.6% |
| Hard drives | 2989 | 547 | 527 | 49.5% | 0 | 1.7 | 0.0% | 94.9% |
| Hard drives (enterprise) | 1578 | 154 | 149 | 28.9% | 0 | 1.7 | 0.0% | 96.1% |
| Memory | 9883 | 2588 | 2410 | 7.2% | 0 | 3.2 | 0.1% | 58.2% |
| Memory (enterprise) | 4552 | 1305 | 1256 | 5.3% | 0 | 3.1 | 0.1% | 43.1% |
| Power supplies | 933 | 501 | 495 | 57.8% | 0 | 2.5 | 0.1% | 94.6% |
| Power supplies (enterprise) | 58 | 8 | 7 | 28.6% | 0 | 3.3 | 0.0% | 50.0% |
| Motherboards | 1439 | 402 | 389 | 64.3% | 0 | 1.8 | 0.0% | 98.8% |
| Motherboards (enterprise) | 8 | 6 | 6 | 33.3% | 0 | 0.2 | 0.0% | 33.3% |
| Motherboards (workstation) | 34 | 16 | 15 | 66.7% | 0 | 1.9 | 0.0% | 93.8% |
| PC cases | 1185 | 847 | 834 | 63.4% | 0 | 4.3 | 0.9% | 87.8% |
| cool | 541 | 487 | 477 | 35.6% | 0 | 1.6 | 0.0% | 86.2% |
| cool (enterprise) | 15 | 15 | 15 | 60.0% | 0 | 1.7 | 0.0% | 100.0% |
| cool (workstation) | 9 | 8 | 8 | 37.5% | 0 | 1.5 | 0.0% | 87.5% |
| fan | 528 | 496 | 480 | 37.7% | 0 | 1.6 | 0.0% | 83.9% |

Each key field alone, of the products priced in the week it applies to:

| Kind | Filled |
|---|---|
| Graphics cards | model 100.0%, memory 100.0%, part number 100.0%, UPC 94.8% |
| Processors | model 100.0%, part number 100.0%, UPC 69.1% |
| SSDs | capacity 100.0%, form factor 98.7%, interface 98.8%, part number 100.0%, UPC 95.0% |
| SSDs (enterprise) | endurance 65.9% |
| Hard drives | capacity 100.0%, form factor 99.3%, interface 97.3%, rpm (internal drives) 97.0%, part number 100.0%, UPC 99.1% |
| Memory | generation 99.9%, module 99.8%, size 100.0%, speed 99.7%, part number 100.0%, UPC 58.8% |
| Power supplies | wattage 100.0%, efficiency rating 96.4%, modularity 97.6%, form factor 99.2%, part number 100.0%, UPC 99.8% |
| Motherboards | socket 100.0%, chipset 99.0%, form factor 99.5%, memory type 100.0%, part number 100.0%, UPC 100.0% |
| PC cases | case type 92.7%, largest board 96.6%, part number 100.0%, UPC 97.8% |
| cool | part number 100.0%, UPC 86.2% |
| fan | part number 100.0%, UPC 83.9% |

Week by week, all products:

| Week | Days | Products | At 2+ stores (end) | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2026-W50 | 7 | 7506 | 34.2% | 0 | 2.2 | 0.2% | 78.3% |
| 2026-W49 | 7 | 7478 | 33.5% | 0 | 2.2 | 0.2% | 78.3% |
| 2026-W48 | 7 | 7420 | 33.4% | 0 | 0.9 | 0.1% | 79.5% |
| 2026-W47 | 7 | 7462 | 34.6% | 0 | 2.6 | 0.4% | 79.5% |
| 2026-W46 | 7 | 6303 | 37.0% | 0 | 2.4 | 0.5% | 80.1% |

Every figure, every week: `coverage.csv` ([SCHEMA.md](../SCHEMA.md) gives its columns).

## Price checks

Once a month a random sample of each store's prices on the dataset's latest day is read again on the store's own product page, by another route than its collector, through a reader that takes the product's own price only (one product of a page that shows several, the store's own offer, the shop that held the price). `match`: the recorded price is on the page. `moved`: it isn't, but the price we hold now is (the store changed it since, and the change was read). `mismatch`: neither is, or the page gives the price as a marketplace seller's. `unreadable`: the page gave no price of the store's own, and `note` says why. The rate is matches and moves over the readable checks. Each store is checked once a month, on the day its collector's lane gets to it.

| Month | Stores | Readable | On the page or moved | Rate | Mismatches | Unreadable |
|---|---:|---:|---:|---:|---:|---:|
| 2026-12 | 16 | 150 | 145 | 96.7% | 5 | 1 |
| 2026-11 | 16 | 150 | 149 | 99.3% | 1 | 1 |

### 2026-12, store by store

| Store | Checked on | Day checked | Readable | Match | Moved | Mismatch | Unreadable | Rate | Read from |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| Micro Center | 2026-12-01 | 2026-11-30 | 15 | 12 | 0 | 3 | 0 | 80.0% | in a browser: the page of the shop that held the price, its buy box and data layer |
| Newegg | 2026-12-01 | 2026-11-30 | 15 | 12 | 1 | 2 | 0 | 86.7% | every price its product page states in its structured data |
| B&H Photo | 2026-12-01 | 2026-11-30 | 12 | 12 | 0 | 0 | 0 | 100.0% | in a browser: the page's record of the product (B&H's number) and its buy box |
| Central Computers | 2026-12-01 | 2026-11-30 | 12 | 12 | 0 | 0 | 0 | 100.0% | every price its product page states in its structured data |
| Memory.NET | 2026-12-01 | 2026-11-30 | 12 | 12 | 0 | 0 | 0 | 100.0% | every price its product page states in its structured data |
| Thermaltake Store | 2026-12-01 | 2026-11-30 | 12 | 12 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| Best Buy | 2026-12-02 | 2026-12-01 | 10 | 10 | 0 | 0 | 0 | 100.0% | in a browser: the product's own records on its page (price, seller, button) |
| OWC | 2026-12-01 | 2026-11-30 | 10 | 10 | 0 | 0 | 0 | 100.0% | every price its product page states in its structured data |
| Phanteks Store | 2026-12-01 | 2026-11-30 | 8 | 8 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| Saitech | 2026-12-01 | 2026-11-30 | 8 | 8 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| Samsung Store | 2026-12-01 | 2026-11-30 | 8 | 8 | 0 | 0 | 0 | 100.0% | its product page's own data: the price beside the drive's number, and its JSON-LD offer |
| Seagate Store | 2026-12-01 | 2026-11-30 | 7 | 4 | 3 | 0 | 1 | 100.0% | its series page's own data: the price beside the drive's part number |
| Walmart | 2026-12-01 | 2026-11-30 | 8 | 8 | 0 | 0 | 0 | 100.0% | its buy box, where Walmart itself holds it |
| CDW | 2026-12-01 | 2026-11-30 | 6 | 6 | 0 | 0 | 0 | 100.0% | every price its product page states in its structured data |
| Sabrent Store | 2026-12-01 | 2026-11-30 | 5 | 5 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| Zalman Store | 2026-12-01 | 2026-11-30 | 2 | 2 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |

Not checked in 2026-12: Adorama (its pages are behind a bot check), SanDisk Store (its pages draw the price by script), Western Digital Store (its pages draw the price by script); Amazon (not read yet this month).

Every check is a row of `price-checks.csv` (the product, the store, both prices, the page read and, where it gave no price of the store's own, why).
