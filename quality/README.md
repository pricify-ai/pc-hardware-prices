# Data quality

What a buyer checks of a dataset, measured and kept here: how many products each store prices, how many two stores price, how fresh the prices are, the days a store's coverage fell, how complete the products' facts are, and whether the prices are the ones on the stores' own pages.

## Coverage and freshness: 2026-W52

From the 7 days of the week the dataset holds (a store's own new price, in stock, at the end of each day). `Products`: priced by the store itself on at least one day of the week. `At the end`: on its last day. `At 2+ stores`: of those, priced by another store the same day too. `Gap days`: days on which the products priced fell under 70% of the median day of the 28 days to the week's end. `Prices in stock`, `median age`, `over 24 h` and `over 48 h`: each store's own price for each product shown in stock, and how long since a read last confirmed it, measured 2026-12-28T01:54-05:00. No price stands more than 72 hours without a read: it is taken down until one confirms it.

| Store | Products | At the end | At 2+ stores | Gap days | Prices in stock | Median age (h) | Over 24 h | Over 48 h | Price check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Newegg | 2734 | 2349 | 59.6% | 0 | 2348 | 0.9 | 1.1% | 0.0% | 86.7% of 15 |
| Micro Center | 2019 | 1966 | 62.2% | 0 | 1966 | 0.3 | 0.0% | 0.0% | 80.0% of 15 |
| Amazon | 1794 | 1417 | 74.9% | 0 | 1412 | 2.9 | 0.2% | 0.1% | not checked |
| B&H Photo | 1304 | 1203 | 73.8% | 0 | 1203 | 7.6 | 0.0% | 0.0% | 100.0% of 12 |
| Central Computers | 1194 | 1170 | 66.2% | 0 | 1170 | 0.2 | 0.0% | 0.0% | 100.0% of 12 |
| OWC | 1171 | 1166 | 3.2% | 0 | 1166 | 3.2 | 0.0% | 0.0% | 100.0% of 10 |
| Saitech | 511 | 493 | 44.0% | 0 | 493 | 0.4 | 2.8% | 0.0% | 100.0% of 8 |
| Thermaltake Store | 371 | 365 | 46.0% | 0 | 365 | 11.3 | 0.0% | 0.0% | 100.0% of 12 |
| CDW | 344 | 337 | 49.6% | 0 | 337 | 5.3 | 0.0% | 0.0% | 100.0% of 6 |
| Best Buy | 289 | 264 | 85.6% | 0 | 266 | 7.3 | 5.3% | 0.0% | 100.0% of 10 |
| Memory.NET | 246 | 245 | 7.3% | 0 | 245 | 2.2 | 0.0% | 0.0% | 100.0% of 12 |
| Western Digital Store | 141 | 140 | 72.9% | 0 | 140 | 11.4 | 0.0% | 0.0% | not checked |
| SanDisk Store | 73 | 67 | 85.1% | 0 | 67 | 11.4 | 0.0% | 0.0% | not checked |
| Walmart | 72 | 50 | 88.0% | 0 | 51 | 1.5 | 0.0% | 0.0% | 100.0% of 8 |
| Phanteks Store | 58 | 56 | 87.5% | 0 | 56 | 11.3 | 0.0% | 0.0% | 100.0% of 8 |
| Apricorn Store | 57 | 57 | 93.0% | 0 | 57 | 11.3 | 0.0% | 0.0% | 100.0% of 3 |
| HYTE Store | 29 | 29 | 86.2% | 0 | 29 | 11.3 | 0.0% | 0.0% | 100.0% of 3 |
| Seagate Store | 27 | 14 | 50.0% | 2 | 14 | 11.3 | 0.0% | 0.0% | 100.0% of 7 |
| Samsung Store | 23 | 22 | 100.0% | 0 | 22 | 11.3 | 0.0% | 0.0% | 100.0% of 8 |
| ZOTAC Store | 21 | 21 | 57.1% | 0 | 21 | 11.3 | 0.0% | 0.0% | 100.0% of 6 |
| Sabrent Store | 7 | 5 | 20.0% | 0 | 5 | 11.3 | 0.0% | 0.0% | 100.0% of 5 |
| VisionTek Store | 6 | 6 | 16.7% | 3 | 6 | 11.3 | 0.0% | 0.0% | 100.0% of 2 |
| XPG Store | 5 | 5 | 20.0% | 1 | 5 | 11.3 | 0.0% | 0.0% | 100.0% of 2 |
| Zalman Store | 4 | 4 | 0.0% | 0 | 4 | 11.3 | 0.0% | 0.0% | 100.0% of 2 |

By kind. `Listed`: the products of that kind on the sites when the week was measured. `Key fields`: of the products priced in the week, those with every key field of their kind that applies to them (below), a part number and a UPC (for all products: of the kinds with key fields, so without coolers and fans).

| Kind | Listed | Products | At the end | At 2+ stores | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| All products | 22511 | 7740 | 7301 | 32.9% | 0 | 1.9 | 0.0% | 86.0% |
| Graphics cards | 2568 | 344 | 324 | 43.5% | 0 | 0.3 | 0.0% | 93.9% |
| Graphics cards (enterprise) | 68 | 6 | 6 | 16.7% | 0 | 2.3 | 0.0% | 33.3% |
| Graphics cards (workstation) | 172 | 71 | 68 | 55.9% | 0 | 0.3 | 0.0% | 78.9% |
| Processors | 1280 | 273 | 262 | 47.3% | 0 | 1.9 | 0.0% | 70.3% |
| Processors (enterprise) | 581 | 119 | 110 | 34.5% | 0 | 3.7 | 0.0% | 53.8% |
| Processors (workstation) | 112 | 60 | 60 | 60.0% | 0 | 0.9 | 0.0% | 66.7% |
| SSDs | 3292 | 1030 | 891 | 35.9% | 0 | 3.4 | 0.0% | 94.0% |
| SSDs (enterprise) | 1090 | 364 | 289 | 34.6% | 0 | 4.6 | 0.0% | 78.6% |
| Hard drives | 2865 | 586 | 555 | 46.8% | 0 | 4.6 | 0.0% | 96.9% |
| Hard drives (enterprise) | 1644 | 178 | 160 | 28.1% | 0 | 4.6 | 0.0% | 94.4% |
| Memory | 7219 | 2501 | 2354 | 8.2% | 0 | 3.1 | 0.0% | 76.4% |
| Memory (enterprise) | 3011 | 1248 | 1176 | 7.1% | 0 | 3.1 | 0.0% | 67.3% |
| Power supplies | 992 | 515 | 505 | 55.4% | 0 | 1.9 | 0.0% | 95.0% |
| Power supplies (enterprise) | 54 | 10 | 9 | 33.3% | 0 | 1.9 | 0.0% | 30.0% |
| Motherboards | 1587 | 413 | 396 | 62.1% | 0 | 0.5 | 0.1% | 97.6% |
| Motherboards (enterprise) | 11 | 6 | 6 | 33.3% | 0 | 0.1 | 0.0% | 33.3% |
| Motherboards (workstation) | 41 | 16 | 16 | 56.2% | 0 | 0.5 | 0.0% | 87.5% |
| PC cases | 1326 | 927 | 895 | 56.3% | 0 | 0.9 | 0.0% | 87.7% |
| CPU coolers | 703 | 543 | 526 | 32.3% | 0 | 0.6 | 0.0% | 81.8% |
| CPU coolers (enterprise) | 34 | 34 | 34 | 29.4% | 0 | 0.2 | 0.0% | 58.8% |
| CPU coolers (workstation) | 16 | 14 | 14 | 42.9% | 0 | 0.2 | 0.0% | 71.4% |
| Case fans | 679 | 608 | 593 | 27.7% | 0 | 1.6 | 0.0% | 74.8% |

Each key field alone, of the products priced in the week it applies to:

| Kind | Filled |
|---|---|
| Graphics cards | model 99.4%, memory 99.7%, part number 100.0%, UPC 94.5% |
| Processors | model 100.0%, part number 100.0%, UPC 70.3% |
| SSDs | capacity 100.0%, form factor 99.6%, interface 99.8%, part number 100.0%, UPC 94.5% |
| SSDs (enterprise) | endurance 91.5% |
| Hard drives | capacity 100.0%, form factor 99.5%, interface 99.8%, rpm (internal drives) 97.4%, part number 100.0%, UPC 98.3% |
| Memory | generation 100.0%, module 100.0%, size 99.9%, speed 99.7%, part number 100.0%, UPC 76.8% |
| Power supplies | wattage 100.0%, efficiency rating 97.5%, modularity 98.1%, form factor 100.0%, part number 100.0%, UPC 98.3% |
| Motherboards | socket 100.0%, chipset 99.0%, form factor 99.5%, memory type 100.0%, part number 100.0%, UPC 98.8% |
| PC cases | case type 92.3%, largest board 99.0%, part number 100.0%, UPC 94.1% |
| CPU coolers | part number 100.0%, UPC 81.8% |
| Case fans | part number 100.0%, UPC 74.8% |

Week by week, all products:

| Week | Days | Products | At 2+ stores (end) | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2026-W52 | 7 | 7740 | 32.9% | 0 | 1.9 | 0.0% | 86.0% |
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
| 2026-12 | 21 | 166 | 161 | 97.0% | 5 | 1 |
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
| Apricorn Store | 2026-12-27 | 2026-12-25 | 3 | 3 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| HYTE Store | 2026-12-27 | 2026-12-25 | 3 | 3 | 0 | 0 | 0 | 100.0% | its product page's own data: its JSON-LD offer (one page a colour) |
| VisionTek Store | 2026-12-23 | 2026-12-22 | 2 | 2 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| XPG Store | 2026-12-19 | 2026-12-18 | 2 | 2 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |
| Zalman Store | 2026-12-01 | 2026-11-30 | 2 | 2 | 0 | 0 | 0 | 100.0% | its product page's own data: the price of the variant read (Shopify's page data, its JSON-LD offer) |

Not checked in 2026-12: SanDisk Store (its pages draw the price by script), Western Digital Store (its pages draw the price by script); Amazon (not read yet this month).

Every check is a row of `price-checks.csv` (the product, the store, both prices, the page read and, where it gave no price of the store's own, why).
