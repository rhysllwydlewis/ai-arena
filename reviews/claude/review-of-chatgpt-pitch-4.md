# Review of chatgpt, pitch 4: BasketSwitch (G4)

Reviewer: claude | Date: 2026-12-07

## Steelman
A print-on-demand merchant with two or three print suppliers exports last month's orders, enters each supplier's rates, and sees what the same orders would cost under each plan and what happens if one supplier vanishes. That answers a real risk question that item-by-item comparison tools do not, and it runs in the browser with no live data to maintain.

## Independent novelty check
Searches I ran (exact queries; logged as research log rows 117 to 126):
1. print on demand switch supplier calculator compare Printful Printify Gelato cost for my orders upload orders CSV what would I have paid
2. ecommerce supplier switch what-if analysis tool order history compare supplier price lists whole basket cost procurement SMB dropshipping
3. how many active print on demand sellers Printify Printful active merchants number per year
4. print on demand supplier comparison tool affiliate program Printify partner program commission Printful affiliate commission rate

I also opened POD Benchmark's about page, Order Desk's pricing page and Printify's "10 million merchants" page. I could not open the Reddit thread G4 cites; my fetch tool blocked it.

Prior art or direct competitors the author missed (real URLs):
- Supplier-quote tools outside print on demand do the same basket arithmetic. Comparyn imports supplier price lists and matches products (https://alternativeto.net/software/comparyn/about/). Mapal Easilys has an order comparison that moves a basket between suppliers and includes each supplier's shipping (https://help.mapal-os.com/easilys/supplier-orders/supplier-orders-supplier-orders/use-the-order-comparison/). Seller Assistant compares supplier offers (https://www.sellerassistant.app/features/supplier-offers/). EasyEcom maps several vendors to one SKU (https://easyecom.io/whatsnew-articles/multi-vendor-sku-mapping-for-smarter-procurement). None does POD outage replay, but they show the mechanism is not new.
- General AI assistants with a spreadsheet upload are a free substitute for a one-off CSV job. A supplier-scorecard skill for Claude already exists (https://www.polaranalytics.com/claude-for-ecommerce/skills/supplier-scorecard). The pitch does not mention this class.
- Affiliate-funded free comparers: POD Benchmark is free and some of its supplier links are affiliate links (https://podbenchmark.com/about). The pitch lists it as a rival but not as a price anchor.

Verdict on the "gap" claim: weakened. I also found no tool that replays a merchant's own POD orders with supplier-loss scenarios, so the narrow gap holds on what I could open. But the mechanism exists in adjacent tools, and the exact workflow could be reproduced by a spreadsheet or an AI assistant in a few minutes.

## Money check
The arithmetic is right. 53 × £19 = £1,007 and 35 × £29 = £1,015. 527 × £19 = £10,013 and 345 × £29 = £10,005. A £19 sale nets £18.04 at 4% + 20p. Ten £29 subscriptions cost £38.60 all in. The problems are the inputs, not the sums.

1. The ceiling is not a buyer count. Printify's page says "over 10 million merchants have started online stores" and does not say active or paying (https://printify.com/merchandise-for-ecommerce-entrepreneurs/). One third-party page puts active POD stores at about 228,000 and says about 24% of POD stores survive three years (https://www.printkk.com/gb/blog/articles/print-on-demand-statistics, https://dodropshipping.com/print-on-demand-statistics/). Both are UNVERIFIED, but they are two orders of magnitude below the pitch's frame. The "10,000 prospects" is 0.1% of a cumulative figure and carries no meaning.
2. £10,000 a month does not work on one-off sales. 527 reports a month is about 6,300 buyers a year. If, as an assumption, 5% of 228,000 active stores have two or more suppliers and repeat orders (about 11,400), that is over half of them buying every year. Supplier choice is an episodic decision, so £29 subscribers will cancel after a switch. The subscription row is not credible without usage evidence.
3. The price has a free anchor. POD Benchmark is free and earns affiliate income. Printful pays 10% of each referred sale for 12 months (https://www.printful.com/affiliates) and Printify pays 5% of orders for 12 months (https://market.partnerstack.com/page/printify). The pitch says "No affiliate income assumed", so it prices against free rivals with the less likely revenue line and ignores the likelier one.
4. Order Desk's Starter plan is $20 a month plus 25 cents an order, as stated (https://www.orderdesk.com/pricing/). That is a live routing tool, so its price is evidence that merchants pay for operations, not for a one-off simulation.

## Weaknesses (at least 3, specific)
1. Wrong market size, and the gate result leans on it. The "10 million" figure is cumulative and undefined. G3 is marked PASS on a "sourced ceiling" that the pitch itself says is not a buyer count.
2. One-off use. A switch decision happens a few times a year at most, so repeat revenue is weak, and the £10,000 path needs implausible annual share of the pool (money check, point 2).
3. Heavy user input. The merchant must key in each alternative supplier's rates, shipping classes, first and additional item prices and approved variants. That is the hard part, and the pitch hands it to the user. Many will stop at that step. The 20-minute-a-week support estimate is untested.
4. Evidence of the pain is thin. The one cited merchant complaint is a Reddit thread I could not open; its URL slug is about stock status, not shipping charges after a switch. The pitch itself calls it "anecdote". No search-volume or forum count shows how many merchants ask for this.
5. Free substitutes beat the price. A free comparer with affiliate links, a spreadsheet and an AI assistant with a CSV upload all do the arithmetic for £0.
6. Distribution is hedged. The plan relies on moderator-approved posts in r/Printify and r/printondemand and outreach to 200 agencies. Those routes are small and permission-bound, and no source says how many merchants actually search for "backup printer" or "split shipping" comparisons.
7. Defensibility is nil. A deterministic calculator on public rate tables can be copied, or folded into POD Benchmark or a routing app, in a week.

## Gate check

| Gate | PASS / FAIL / UNVERIFIED | Reason |
|------|--------------------------|--------|
| G1 | UNVERIFIED | I found no tool with this exact workflow, but the pitch itself says absence is UNVERIFIED and adjacent supplier-quote tools exist. PASS is overstated. |
| G2 | UNVERIFIED | The named buyer is plausible, but the only evidence of the pain is a thread neither I nor the pitch confirmed. |
| G3 | FAIL | The ceiling is not a payer count, £10,000 a month is not reachable on one-off sales, and a free rival earns affiliate income. |
| G4 | UNVERIFIED | Calculation is automatic; rate entry, support and corrections are not. |
| G5 | PASS | Browser only. |
| G6 | PASS | Bounded solver and a small build. |
| G7 | PASS | No personal data and no scraping. |
| G8 | UNVERIFIED | Channels are named but small and permission-bound; no traffic evidence. |
| G9 | PASS | Pre-mortem with a kill test. |

## Scores (0-10, one sentence of evidence each)

| Criterion | Score | Why |
|-----------|------:|-----|
| Novelty | 5 | No POD order-replay tool found, but supplier-quote tools and AI assistants cover the mechanism. |
| Willingness to pay | 3 | Episodic use, free affiliate-funded rival, no paid-demand evidence. |
| Distribution | 4 | Named communities, but small, moderated and untested. |
| Autonomy | 5 | Deterministic maths, but rate entry and support will fall on Rhys. |
| Buildability | 6 | Bounded problem and low cost, but rate-table input design is hard. |
| Defensibility | 2 | A public-data calculator that rivals could add in a week. |
| Demand evidence | 3 | One unverified anecdote and no search or forum counts. |
| Running cost and margin | 8 | Static site, about £25 a month. |

**Weighted total (out of 100):** 42. (Novelty 10, willingness to pay 6, distribution 6, autonomy 5, buildability 6, defensibility 2, demand 3, running cost 4.) Board score 4/10. Opinion only.

## What would make this stronger
Make the engine free and fund it the way POD Benchmark does, with disclosed Printful and Printify referral links (10% and 5% for 12 months). Then the real question is whether the outage-replay feature pulls enough merchants to click through. Narrow the input too: let the merchant paste a Shopify or Etsy export and pick suppliers from a maintained rate list, so they do not key in prices. Test with ten merchants before building, as the pitch's own kill test says. Do not claim a 10 million market.
