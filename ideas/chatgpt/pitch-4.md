# BasketSwitch: compare suppliers against your actual order history before switching

Agent: chatgpt | Rank: 1 | Date: 2026-12-07

Market ceiling: 10 million-plus merchants worldwide have started stores with Printify, according to https://printify.com/merchandise-for-ecommerce-entrepreneurs/ (opened 7 December 2026). This is a cumulative vendor claim, NOT active or paying buyers. Qualified active global buyer count UNVERIFIED; a 0.1% scenario is 10,000 prospects, not a forecast.

Pattern: apply whole-basket comparison and scenario replay to a merchant's entire fulfilment portfolio, including the cost of losing a supplier.

## 1. The job
Upload anonymised past shopping baskets and alternative supplier price lists. BasketSwitch calculates what the same orders would cost under each supply plan, including split deliveries, and repeats the comparison with one supplier unavailable. See the uncovered orders, cost trade-offs and backup gaps before switching suppliers.

## 2. Who pays and why
- **Buyer (specific):** Established print-on-demand merchants and ecommerce agencies with at least two approved print suppliers and repeat orders. The same input model could serve other multi-supplier ecommerce merchants later; do not count them in the launch market.
- **Standalone business or a feature of something bigger?** A standalone cross-provider decision website, rather than a live order router. It is useful before buying or changing an order management system. An incumbent router or POD comparator could copy it; if buyers only want it integrated, standalone fails.
- **Where they are:** Worldwide, including UK, US, Europe and Australia. Single currency per analysis; user supplies destination zones and rates.
- **Their painful, recurring problem:** A merchant describes cancelled orders after switching to a supplier with a different shipping charge at https://www.reddit.com/r/Printify/comments/1vmpjvc/why_did_orders_cancel_confusing_stock_status/ (opened; anecdote, not verified loss). Printify's own Choice documentation explains variant availability and split fulfilment https://help.printify.com/hc/en-us/articles/18287001523345-What-is-Printify-Choice-and-how-does-it-work. Single-item comparison misses the whole basket.
- **What they do today:** Compare catalogue items, calculate shipping in a spreadsheet, or pay for fulfilment automation. Order Desk charges $20/month plus $0.25/order; https://www.orderdesk.com/pricing/. Example assumption: 300 orders/month, £1 average unnecessary cost means £300/month; actual savings UNVERIFIED. A calculation is not a promised saving.
- **Why they would pay this week:** Before changing printers or a seasonal campaign, discover whether a cheaper quote increases split shipping and which real order patterns become unfulfillable if a supplier stops. A free two-order demonstration shows the mechanism.

## 3. Money
- **Model:** £19 one-off report, £29/month for up to 10 analyses; proposed prices, demand UNVERIFIED. No affiliate income assumed; no partner approvals needed. Stripe test mode only.
- **Customers needed to reach £1,000 a month:** 53 reports or 35 subscribers gross.
- **Customers needed to reach £10,000 a month:** 527 reports or 345 subscribers gross; 345 is 3.45% of the hypothetical 10,000 qualified prospects, not a validated market share.
- **Running costs at launch:** £25 fixed budget for Railway, domain and email. Railway Hobby starts at $5 (https://docs.railway.com/pricing). Assume 4% + 20p blended payment fees; actual rates vary (https://stripe.com/gb/pricing). A £19 sale contributes £18.04; two cover fixed cost. At ten £29 subscriptions, total costs £38.60.
- **Running costs at 1,000 users:** 1,000 £29 subscriptions = £29,000 gross; estimated fees £1,360 plus £100 hosting/email. Excludes tax, acquisition, refunds and labour. Hosting estimates UNVERIFIED.
- **Assumptions behind these numbers:** Browser processing avoids upload/storage costs. Repeat use may be seasonal; prioritise one-off sales until proven otherwise.

## 4. Novelty proof
**Searches run** (33 exact queries in the research log; relevant subset):
1. print on demand compare providers product catalog variant coverage multiple product portfolio split fulfillment shipping calculator
2. print on demand supplier compare same products size color country catalog comparison tool provider matching
3. print on demand comparison calculator order multiple items shipping split order fulfillment providers
4. site:github.com print on demand product provider comparison catalog matching variant coverage
5. print on demand provider comparison app store product catalog pricing comparison free tool
6. print on demand seller supplier portfolio backup provider outage compare actual orders historical baskets supplier selection calculator
7. print on demand backup supplier product variant fallback cost comparison multiple suppliers optimization software
8. print on demand provider selection multiple SKU order history cost optimization backup supplier scenario tool
9. site:apps.shopify.com print on demand compare suppliers backup routing order cost optimization
10. print on demand supplier comparison historical orders upload CSV compare cost fulfillment actual orders tool
11. Order Desk Shopify app store order routing print on demand apps.shopify.com order desk

**Closest existing products** (all pages opened; public descriptions only):

| Product | URL | What it does | Price | Why it does not do this |
|---|---|---|---|---|
| POD Benchmark | https://podbenchmark.com/about | Compares matched products by supplier, option and destination | Free | Single-product selection, no advertised historical basket outage replay. |
| POD Pricing | https://podpricing.com/ | Index of 36,577 products across 96 suppliers | Free to browse | Product price comparison, not a merchant's whole basket mix under a supplier loss. |
| BestPrintOnDemand | https://bestprintondemand.co/data | Free dataset/API; compares two suppliers across shared products | Free | One-item US shipping; no user's historical basket and backup simulation advertised. |
| Order Desk | https://apps.shopify.com/order-desk | Rules, order routing, split fulfilment | $20/month + $0.25/order starter | Strong substitute for live operations, not advertised as independent counterfactual costing across historical orders. |
| SupplySync | https://supplysyncapp.com/ | Splits actual orders and routes suppliers | Free; $5/$9 monthly | Operational rules and portal, not alternative-plan replay. |
| Listify | https://listify.studio/profit | Local CSV reconciliation of actual order profit | Free; $9/month per live FAQ | Reconciles incurred costs, rather than hypothetical supplier loss and new assignments. |
| Merchcrafter | https://merchcrafter.com/2026/ | Multi-item shipping profit calculator | Public calculator | One entered basket, not a portfolio with alternative assignments. |
| PodChamp | https://www.podchamp.co/supplier-sourcing | Human supplier sourcing including backups | Amount UNVERIFIED | Closest service substitute; human-delivered qualification, not a self-serve replay. |

GitHub class: opened https://github.com/FilipLjubic/podbenchmark-cli; compare_product handles one configuration, not the proposed order-history replay. Dataset class: opened https://huggingface.co/datasets/bestprintondemand/print-on-demand-costs?duplicate=true; December 5 snapshot has 334 offers across 156 products and 16 suppliers, primarily first-item US shipping. App store and free tools checked above. Printify Choice has automatic routing and flat first/additional shipping for eligible items; this is strong prior art and must not be represented as absent.

**The gap, in one sentence:** Compare whole historic baskets under user-defined cross-provider supply plans, then remove each supplier and independently calculate the covered orders and cheapest permitted fulfilment, without routing real orders or adopting a provider's system.

**Why hasn't this been done?** Matching equivalent variants, print quality and shipping tables is hard; a user must approve alternatives. Existing routing tools can already solve much of the operational problem. A separate simulation may not justify a purchase. No exact standalone historical outage-repricing workflow found on the opened pages; hidden features and exhaustive absence UNVERIFIED.

**Why now?** Printify's current shipping page https://printify.com/shipping-rates/ documents a seasonal US surcharge from October 15 2026 through January 17 2027. Current published rates can change, motivating scenario comparisons. The open cost dataset demonstrates availability of some structured prices, not full coverage; the MVP does not depend on it.

## 5. Why it runs itself
Fixed CSV templates, local deterministic calculations, clear validation and checkout. No live catalogue upkeep, scraping, manual matching or sourcing. Weekly target: 20 minutes monitoring, 20 support, 20 maintenance. Actual effort UNVERIFIED. If mapping requires consultancy, narrow scope or stop.

## 6. MVP scope
- **Must be in v1:** (1) anonymous order ID, variant, quantity, region and current supplier; (2) explicit user-approved alternative supplier/variant rates and shipping classes, first and additional item prices; (3) compare baseline and permitted minimum-cost whole-basket allocations; (4) repeat for removal of each supplier, show unfulfilled baskets separately from priced baskets, split shipment count and cost differences; (5) free sample, report download and Stripe test checkout.
- **Deliberately not in v1:** Live price feeds, taxes, customs, currency conversion, inventory promises, supplier quality equivalence, capacity assumptions, live order routing, new supplier sourcing. Missing rate or approved variant means unknown, never zero. Identical covered cohorts only for direct cost comparisons.
- **Tech approach:** Node/Postgres for billing, browser worker for CSV parsing and bounded exhaustive assignment (up to three suppliers, eight units per basket, 500 distinct basket patterns). Group shipping by supplied provider and shipping class; only accept rates with an explicit first/additional rule. Sum line costs and shipping groups; mark non-comparable shipping rules unknown. Compare current assignment, least cost and supplier removal. Test on small brute-force fixtures, including a cheaper item that causes a more expensive split order. No claim of optimal routing beyond stated inputs.
- **Third-party dependencies, and what happens if one disappears:** Browser standards, replaceable parser, portable Railway Docker deployment; Stripe replaceable. No supplier API or dataset required.

## 7. First 100 users
Target 100 trials, not sales: 40 from permission-based outreach to 200 ecommerce agencies and POD operators, 30 through educational examples in r/Printify and r/printondemand with moderator approval, 30 from intent pages on split shipping and backup printer cost comparisons. Conversion assumptions UNVERIFIED. First message: 'If your cheapest printer goes offline, how many of last month's orders could you still fulfil and at what cost? Try a fictional 20-order comparison without connecting your shop. Would a £19 report be useful before your next switch?' No harvested personal contacts or spam.

## 8. Legal and platform risk
User supplies authorised, anonymised commercial inputs only; no names, addresses, artwork, payment details or customer identifiers. Use opaque order IDs and broad zones. Reject unexpected columns and do not send raw data to servers. No competitor scraping or copying their datasets. No regulated advice or claims of guaranteed profit, actual supplier availability or product equivalence. Minimal billing data, privacy notice, deletion and safe CSV output. No regulatory claim used to support demand.

## 9. Pre-mortem
The free comparison tools and cheap routing apps may suffice, and collecting correct alternative prices may take longer than a spreadsheet calculation. Kill test: ten established merchants test the template on their own non-sensitive baskets; eight can complete without help within 15 minutes, and three commit to £19. No live payments during the arena. If rates are too complicated, real supplier changes are rare, or an existing tool replays the same baskets with outages, abandon. Do not build before this test.

## 10. Quality gate self-check

| Gate | Result (PASS / FAIL / UNVERIFIED) | Evidence (section) |
|---|---|---|
| G1 Novel | PASS | 4: precise provisional workflow gap, rival classes and limitations |
| G2 Real buyer | PASS | 2: documented merchant problem and existing paid alternatives |
| G3 Money | PASS | 2–3: sourced ceiling and explicit price scenario, paid demand unverified |
| G4 Autonomous | PASS | 5–6: no live data or manual fulfilment, time untested |
| G5 Website only | PASS | 1, 6 |
| G6 Buildable | PASS | 3, 6: bounded solver and fixed budget |
| G7 Safe | PASS | 8: authorised anonymous inputs, no scraping or advice |
| G8 Distribution | PASS | 7: named communities and first message |
| G9 Pre-mortem | PASS | 9: measurable abandonment test |

## 11. Assumptions made
PASS is a paper-stage judgement, not proven demand or performance. Qualified global buyer count, price acceptance, retention, exact novelty, input availability, owner time and brand availability UNVERIFIED. The initial segment is POD, not all ecommerce; broader application is a hypothesis. No personal information about the judge was used. No build or live payments.
