# Data quality

What a buyer checks of a dataset, measured and kept here: how many products each store prices, how many two stores price, how fresh the prices are, the days a store's coverage fell, how complete the products' facts are, and whether the prices are the ones on the stores' own pages.

## Coverage and freshness: 2026-W49

From the 7 days of the week the dataset holds (a store's own new price, in stock, at the end of each day). `Products`: priced by the store itself on at least one day of the week. `At the end`: on its last day. `At 2+ stores`: of those, priced by another store the same day too. `Gap days`: days on which the products priced fell under 70% of the median day of the 28 days to the week's end. `Prices in stock`, `median age`, `over 24 h` and `over 48 h`: each store's own price for each product shown in stock, and how long since a read last confirmed it, measured 2026-12-07T01:41-05:00. No price stands more than 72 hours without a read: it is taken down until one confirms it.

| Store | Products | At the end | At 2+ stores | Gap days | Prices in stock | Median age (h) | Over 24 h | Over 48 h | Price check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Newegg | 2929 | 2571 | 58.3% | 0 | 2565 | 1.1 | 0.0% | 0.0% | 86.7% of 15 |
| Micro Center | 2051 | 2013 | 61.2% | 0 | 2011 | 0.3 | 0.0% | 0.0% | 80.0% of 15 |
| Amazon | 1772 | 1634 | 72.6% | 0 | 1633 | 3.1 | 10.5% | 1.3% | not checked |
| B&H Photo | 1189 | 1101 | 75.2% | 0 | 1098 | 2.6 | 0.0% | 0.0% | 100.0% of 12 |
| OWC | 1167 | 1162 | 1.3% | 0 | 1162 | 3.4 | 0.0% | 0.0% | 100.0% of 10 |
| Central Computers | 965 | 938 | 78.5% | 0 | 938 | 2.7 | 0.0% | 0.0% | 100.0% of 12 |
| Saitech | 470 | 451 | 46.1% | 0 | 450 | 0.8 | 0.0% | 0.0% | 100.0% of 8 |
| Thermaltake Store | 384 | 374 | 63.1% | 0 | 374 | 1.9 | 0.0% | 0.0% | 100.0% of 12 |
| CDW | 335 | 325 | 48.9% | 0 | 325 | 1.8 | 0.0% | 0.0% | 100.0% of 6 |
| Best Buy | 278 | 246 | 88.2% | 0 | 245 | 5.2 | 0.0% | 0.0% | 100.0% of 10 |
| Memory.NET | 241 | 241 | 6.2% | 0 | 241 | 2.6 | 0.0% | 0.0% | 100.0% of 12 |
| Western Digital Store | 150 | 147 | 76.2% | 0 | 147 | 2.1 | 0.0% | 0.0% | not checked |
| SanDisk Store | 75 | 67 | 77.6% | 0 | 67 | 2.0 | 0.0% | 0.0% | not checked |
| Phanteks Store | 69 | 64 | 92.2% | 0 | 64 | 1.9 | 0.0% | 0.0% | 100.0% of 8 |
| Walmart | 68 | 46 | 87.0% | 0 | 46 | 1.9 | 2.2% | 0.0% | 100.0% of 8 |
| Seagate Store | 30 | 23 | 69.6% | 0 | 23 | 2.0 | 0.0% | 0.0% | 100.0% of 7 |
| Samsung Store | 23 | 22 | 100.0% | 0 | 22 | 1.9 | 0.0% | 0.0% | 100.0% of 8 |
| Sabrent Store | 7 | 7 | 14.3% | 0 | 7 | 1.9 | 0.0% | 0.0% | 100.0% of 5 |
| Zalman Store | 4 | 4 | 0.0% | 0 | 4 | 1.9 | 0.0% | 0.0% | 100.0% of 2 |
| Adorama | 0 | 0 | n/a | 0 | 0 | n/a | n/a | n/a | not checked |
| NZXT Store | 0 | 0 | n/a | 0 | 0 | n/a | n/a | n/a | not checked |

By kind. `Listed`: the products of that kind on the sites when the week was measured. `Key fields`: of the products priced in the week, those with every key field of their kind that applies to them (below), a part number and a UPC.

| Kind | Listed | Products | At the end | At 2+ stores | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| All products | 24039 | 7478 | 7226 | 33.5% | 0 | 2.2 | 0.2% | 78.3% |
| Graphics cards | 2480 | 329 | 308 | 42.2% | 0 | 0.4 | 0.2% | 95.4% |
| Graphics cards (enterprise) | 45 | 5 | 4 | 25.0% | 0 | 1.9 | 0.0% | 20.0% |
| Graphics cards (workstation) | 167 | 63 | 61 | 60.7% | 0 | 1.9 | 0.0% | 82.5% |
| Processors | 1141 | 274 | 263 | 50.2% | 0 | 2.7 | 0.0% | 69.7% |
| Processors (enterprise) | 548 | 133 | 127 | 37.8% | 0 | 2.6 | 0.0% | 57.9% |
| Processors (workstation) | 63 | 44 | 44 | 61.4% | 0 | 2.8 | 0.0% | 54.5% |
| SSDs | 3037 | 1025 | 982 | 34.0% | 0 | 1.7 | 0.1% | 93.4% |
| SSDs (enterprise) | 936 | 339 | 329 | 30.4% | 0 | 1.7 | 0.4% | 55.5% |
| Hard drives | 2959 | 548 | 537 | 48.8% | 0 | 1.1 | 0.1% | 94.5% |
| Hard drives (enterprise) | 1570 | 153 | 151 | 28.5% | 0 | 1.8 | 0.4% | 96.1% |
| Memory | 9876 | 2584 | 2489 | 7.3% | 0 | 3.2 | 0.0% | 58.2% |
| Memory (enterprise) | 4547 | 1305 | 1296 | 5.0% | 0 | 3.2 | 0.0% | 42.8% |
| Power supplies | 917 | 500 | 494 | 57.3% | 0 | 1.9 | 0.0% | 94.6% |
| Power supplies (enterprise) | 57 | 9 | 8 | 25.0% | 0 | 2.7 | 0.0% | 44.4% |
| Motherboards | 1423 | 398 | 387 | 67.4% | 0 | 2.2 | 0.1% | 98.7% |
| Motherboards (enterprise) | 8 | 6 | 6 | 33.3% | 0 | 1.1 | 0.0% | 33.3% |
| Motherboards (workstation) | 33 | 14 | 13 | 76.9% | 0 | 2.7 | 0.0% | 92.9% |
| PC cases | 1158 | 834 | 821 | 62.5% | 0 | 1.9 | 0.9% | 87.8% |
| cool | 531 | 486 | 463 | 37.1% | 0 | 2.7 | 0.0% | 86.0% |
| cool (enterprise) | 15 | 14 | 14 | 57.1% | 0 | 2.7 | 0.0% | 100.0% |
| cool (workstation) | 9 | 8 | 8 | 37.5% | 0 | 0.4 | 0.0% | 87.5% |
| fan | 517 | 500 | 482 | 32.0% | 0 | 1.9 | 0.0% | 84.2% |

Each key field alone, of the products priced in the week it applies to:

| Kind | Filled |
|---|---|
| Graphics cards | model 100.0%, memory 100.0%, part number 100.0%, UPC 95.4% |
| Processors | model 100.0%, part number 100.0%, UPC 69.7% |
| SSDs | capacity 100.0%, form factor 98.6%, interface 98.9%, part number 100.0%, UPC 95.1% |
| SSDs (enterprise) | endurance 65.2% |
| Hard drives | capacity 100.0%, form factor 99.3%, interface 96.9%, rpm (internal drives) 97.0%, part number 100.0%, UPC 99.1% |
| Memory | generation 100.0%, module 99.7%, size 100.0%, speed 99.7%, part number 100.0%, UPC 58.7% |
| Power supplies | wattage 100.0%, efficiency rating 96.4%, modularity 97.8%, form factor 99.4%, part number 100.0%, UPC 99.8% |
| Motherboards | socket 100.0%, chipset 99.0%, form factor 99.5%, memory type 100.0%, part number 100.0%, UPC 100.0% |
| PC cases | case type 92.7%, largest board 96.6%, part number 100.0%, UPC 97.7% |
| cool | part number 100.0%, UPC 86.0% |
| fan | part number 100.0%, UPC 84.2% |

Week by week, all products:

| Week | Days | Products | At 2+ stores (end) | Gap days | Median age (h) | Over 48 h | Key fields |
|---|---:|---:|---:|---:|---:|---:|---:|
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

Not checked in 2026-12: Adorama (its pages are behind a bot check), NZXT Store (its pages send shoppers to other stores), SanDisk Store (its pages draw the price by script), Western Digital Store (its pages draw the price by script); Amazon (not read yet this month).

Every check is a row of `price-checks.csv` (the product, the store, both prices, the page read and, where it gave no price of the store's own, why).
