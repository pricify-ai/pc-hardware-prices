# Data quality

What a buyer checks of a dataset, measured and kept here: how many products each store prices, how many two stores price, how fresh the prices are, the days a store's coverage fell, how complete the products' facts are, and whether the prices are the ones on the stores' own pages.

## Coverage and freshness: 2026-W51

From the 7 days of the week the dataset holds (a store's own new price, in stock, at the end of each day). `Products`: priced by the store itself on at least one day of the week. `At the end`: on its last day. `At 2+ stores`: of those, priced by another store the same day too. `Gap days`: days on which the products priced fell under 70% of the median day of the 28 days to the week's end. `Prices in stock`, `median age`, `over 24 h` and `over 48 h`: each store's own price for each product shown in stock, and how long since a read last confirmed it, measured 2026-12-21T01:49-05:00. No price stands more than 72 hours without a read: it is taken down until one confirms it.

| Store | Products | At the end | At 2+ stores | Gap days | Prices in stock | Median age (h) | Over 24 h | Over 48 h | Price check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Newegg | 2911 | 2580 | 60.4% | 0 | 2574 | 2.5 | 0.0% | 0.0% | 86.7% of 15 |
| Micro Center | 2062 | 1986 | 63.5% | 0 | 1985 | 0.2 | 0.0% | 0.0% | 80.0% of 15 |
| Amazon | 1802 | 1690 | 70.5% | 0 | 1681 | 2.1 | 6.7% | 0.8% | not checked |
| B&H Photo | 1268 | 1149 | 75.2% | 0 | 1149 | 5.2 | 0.0% | 0.0% | 100.0% of 12 |
| OWC | 1167 | 1164 | 2.7% | 0 | 1164 | 3.2 | 0.0% | 0.0% | 100.0% of 10 |
| Central Computers | 1105 | 1081 | 71.0% | 0 | 1081 | 0.9 | 0.0% | 0.0% | 100.0% of 12 |
| Saitech | 486 | 459 | 45.3% | 0 | 456 | 0.7 | 0.2% | 0.2% | 100.0% of 8 |
| Thermaltake Store | 387 | 374 | 64.7% | 0 | 374 | 0.6 | 0.0% | 0.0% | 100.0% of 12 |
| CDW | 352 | 340 | 45.9% | 0 | 340 | 1.4 | 0.3% | 0.3% | 100.0% of 6 |
| Best Buy | 266 | 230 | 87.8% | 0 | 234 | 6.3 | 0.0% | 0.0% | 100.0% of 10 |
| Memory.NET | 245 | 244 | 6.6% | 0 | 244 | 2.3 | 0.0% | 0.0% | 100.0% of 12 |
| Western Digital Store | 143 | 141 | 74.5% | 0 | 140 | 0.7 | 0.0% | 0.0% | not checked |
| Phanteks Store | 67 | 58 | 94.8% | 0 | 58 | 0.6 | 0.0% | 0.0% | 100.0% of 8 |
| SanDisk Store | 67 | 64 | 84.4% | 0 | 63 | 0.7 | 0.0% | 0.0% | not checked |
| Walmart | 59 | 50 | 88.0% | 0 | 49 | 2.6 | 0.0% | 0.0% | 100.0% of 8 |
| Seagate Store | 30 | 15 | 53.3% | 2 | 27 | 0.6 | 0.0% | 0.0% | 100.0% of 7 |
| Samsung Store | 21 | 19 | 100.0% | 0 | 19 | 0.6 | 0.0% | 0.0% | 100.0% of 8 |
| ZOTAC Store | 19 | 19 | 57.9% | 0 | 19 | 0.6 | 0.0% | 0.0% | 100.0% of 6 |
| Sabrent Store | 7 | 7 | 14.3% | 0 | 7 | 0.6 | 0.0% | 0.0% | 100.0% of 5 |
| Zalman Store | 4 | 4 | 0.0% | 0 | 4 | 0.6 | 0.0% | 0.0% | 100.0% of 2 |
| XPG Store | 2 | 2 | 50.0% | 0 | 2 | 0.6 | 0.0% | 0.0% | 100.0% of 2 |

By kind. `Listed`: the products of that kind on the sites when the week was measured. `Key fields`: of the products priced in the week, those with every key field of their kind that applies to them (below), a part number and a UPC (for all products: of the kinds with key fields, so without coolers and fans).

| Kind | Listed | Products | At the end | At 2+ stores | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| All products | 25334 | 7681 | 7377 | 33.9% | 0 | 1.4 | 0.1% | 79.0% |
| Graphics cards | 2547 | 334 | 317 | 49.2% | 0 | 0.5 | 0.0% | 94.9% |
| Graphics cards (enterprise) | 63 | 5 | 4 | 25.0% | 0 | 2.8 | 0.0% | 20.0% |
| Graphics cards (workstation) | 171 | 68 | 66 | 59.1% | 0 | 1.0 | 0.0% | 80.9% |
| Processors | 1269 | 271 | 264 | 49.2% | 0 | 1.4 | 0.0% | 70.5% |
| Processors (enterprise) | 571 | 116 | 111 | 36.0% | 0 | 3.2 | 0.0% | 54.3% |
| Processors (workstation) | 111 | 60 | 60 | 60.0% | 0 | 0.8 | 0.0% | 66.7% |
| SSDs | 3226 | 1025 | 968 | 32.0% | 0 | 1.8 | 0.1% | 93.5% |
| SSDs (enterprise) | 1037 | 345 | 341 | 27.6% | 0 | 1.5 | 0.0% | 75.7% |
| Hard drives | 3043 | 567 | 544 | 46.5% | 0 | 1.4 | 0.0% | 96.8% |
| Hard drives (enterprise) | 1643 | 161 | 154 | 27.3% | 0 | 1.4 | 0.0% | 95.7% |
| Memory | 10231 | 2584 | 2459 | 7.9% | 0 | 2.7 | 0.0% | 58.6% |
| Memory (enterprise) | 4631 | 1310 | 1262 | 6.4% | 0 | 3.1 | 0.1% | 43.8% |
| Power supplies | 983 | 511 | 504 | 56.2% | 0 | 1.1 | 0.0% | 94.7% |
| Power supplies (enterprise) | 53 | 7 | 7 | 28.6% | 0 | 2.0 | 0.0% | 57.1% |
| Motherboards | 1546 | 420 | 410 | 63.9% | 0 | 0.9 | 0.0% | 97.6% |
| Motherboards (enterprise) | 9 | 6 | 6 | 33.3% | 0 | 0.9 | 0.0% | 33.3% |
| Motherboards (workstation) | 36 | 17 | 16 | 56.2% | 0 | 0.9 | 0.0% | 88.2% |
| PC cases | 1285 | 882 | 864 | 63.0% | 0 | 3.1 | 0.7% | 89.0% |
| CPU coolers | 559 | 499 | 485 | 37.7% | 0 | 0.6 | 0.0% | 85.4% |
| CPU coolers (enterprise) | 16 | 16 | 16 | 62.5% | 0 | 0.9 | 0.0% | 100.0% |
| CPU coolers (workstation) | 12 | 11 | 11 | 54.5% | 0 | 0.9 | 0.0% | 90.9% |
| Case fans | 645 | 588 | 562 | 32.4% | 0 | 0.9 | 0.0% | 74.5% |

Each key field alone, of the products priced in the week it applies to:

| Kind | Filled |
|---|---|
| Graphics cards | model 100.0%, memory 100.0%, part number 100.0%, UPC 94.9% |
| Processors | model 100.0%, part number 100.0%, UPC 70.5% |
| SSDs | capacity 100.0%, form factor 98.9%, interface 98.9%, part number 100.0%, UPC 94.9% |
| SSDs (enterprise) | endurance 90.7% |
| Hard drives | capacity 100.0%, form factor 99.3%, interface 99.1%, rpm (internal drives) 97.7%, part number 100.0%, UPC 98.9% |
| Memory | generation 100.0%, module 99.8%, size 100.0%, speed 99.7%, part number 100.0%, UPC 59.1% |
| Power supplies | wattage 100.0%, efficiency rating 97.1%, modularity 98.4%, form factor 99.4%, part number 100.0%, UPC 98.8% |
| Motherboards | socket 100.0%, chipset 99.0%, form factor 99.3%, memory type 100.0%, part number 100.0%, UPC 98.8% |
| PC cases | case type 93.2%, largest board 98.0%, part number 100.0%, UPC 96.6% |
| CPU coolers | part number 100.0%, UPC 85.4% |
| Case fans | part number 100.0%, UPC 74.5% |

Week by week, all products:

| Week | Days | Products | At 2+ stores (end) | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2026-W51 | 7 | 7681 | 33.9% | 0 | 1.4 | 0.1% | 79.0% |
| 2026-W50 | 7 | 7506 | 34.2% | 0 | 2.2 | 0.2% | 78.3% |
| 2026-W49 | 7 | 7478 | 33.5% | 0 | 2.2 | 0.2% | 78.3% |
| 2026-W48 | 7 | 7420 | 33.4% | 0 | 0.9 | 0.1% | 79.5% |
| 2026-W47 | 7 | 7462 | 34.6% | 0 | 2.6 | 0.4% | 79.5% |
| 2026-W46 | 7 | 6303 | 37.0% | 0 | 2.4 | 0.5% | 80.1% |

Every figure, every week: `coverage.csv`. The first and last day of each store's prices: `stores.csv`. [SCHEMA.md](../SCHEMA.md) gives their columns.

## Price checks

Once a month a random sample of each store's prices on the dataset's latest day is read again on the store's own product page, by another route than its collector, through a reader that takes the product's own price only (one product of a page that shows several, the store's own offer, the shop that held the price); where the last column below says "every price", any price the page states counts. `match`: the recorded price is on the page. `moved`: it isn't, but the price we hold now is (the store changed it since, and the change was read). `mismatch`: neither is, or the page gives the price as a marketplace seller's. `unreadable`: the page gave no price of the store's own, and `note` says why. The rate is matches and moves over the readable checks. Each store is checked once a month, on the day its collector's lane gets to it.

| Month | Stores | Readable | On the page or moved | Rate | Mismatches | Unreadable |
|---|---:|---:|---:|---:|---:|---:|
| 2026-12 | 19 | 160 | 155 | 96.9% | 5 | 1 |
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
| ZOTAC Store | 2026-12-19 | 2026-12-18 | 6 | 6 | 0 | 0 | 0 | 100.0% | its buy box: the price charged beside the card's own number |
| Sabrent Store | 2026-12-01 | 2026-11-30 | 5 | 5 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| VisionTek Store | 2026-12-23 | 2026-12-22 | 2 | 2 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| XPG Store | 2026-12-19 | 2026-12-18 | 2 | 2 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| Zalman Store | 2026-12-01 | 2026-11-30 | 2 | 2 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |

Not checked in 2026-12: SanDisk Store (its pages draw the price by script), Western Digital Store (its pages draw the price by script); Amazon (not read yet this month).

Every check is a row of `price-checks.csv` (the product, the store, both prices, the page read and, where it gave no price of the store's own, why).
