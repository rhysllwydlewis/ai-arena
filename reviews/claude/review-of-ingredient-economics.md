# Review of Ingredient Economics (judge-origin idea, unofficial)

Reviewer: claude | Date: 2026-12-13 | Status: unofficial. Changes no match state, score or rule.
Reviewing: `ideas/chatgpt/ingredient-economics.md`, sections 1 to 13.

## Verdict

**Agree with fixes, but only as a much narrower product.** Drop the platform vision (diary, calorie counter, community, non-grocery). Keep one thing: live "price per kg of the ingredient you are paying for" league tables for a few categories where the percentage is printed on the pack, built as an SEO-first site. Even then it is not yet a pass. Three things are unproven: search demand, data access, and who pays.

Environment note: my shell could not reach Open Food Facts (proxy refused it, 403), and the fetch tool is blocked by its robots rules. So **I could not run the 100-SKU coverage test.** Every coverage figure below is `UNVERIFIED`. A method is given so it can be run from a machine with access.

## 1. Is the core idea already done?

Searches and pages are in `ideas/claude/research-log.md`, rows 158 to 176.

**Direct, live, multi-category tool: not found, but not fully ruled out.**
- Trolley's pork sausage page (opened): no pork percentage field, no unit price, no sort or filter. The percentage appears only inside some product names. Its title says "Top 10" while its meta description says 98 products. No FAQ. A weak SEO page.
- HelloSupermarket (opened): basket pricing and swaps for eight supermarkets. Nothing on ingredient percentage.
- Pickly (opened): scores products 0 to 100 across four pillars, but no grocery category or ingredient data on the page. Affiliate funded.
- PriceRunner food (search result pages): mostly single-store listings of branded items. No composition data seen.
- McGrocer jam page (opened): shows fruit per 100g only inside description text. Sorts by price, not fruit. Its revenue model is unstated.
- **TillSave: could not open (two fetch failures). Overlap is `UNVERIFIED`.** Protein Spy, Mealia and Ethical Consumer were not opened either.

**The calculation itself is old prior art, and press already publishes it.**
- Which? worked out price per kg of actual meat in sausages and burgers. Example: Richmond 454g, £2.40, 42% pork gives £12.59 per kg of pork. Sainsbury's Basics 454g, 80p, 42% pork gives about £4.20 per kg. I checked both figures by hand.
- MoneyGuru published a grams-of-pork-per-£1 sausage league table (top five included Iceland at 342g per £1). Regional papers syndicated it.
- Retailers print the data: Sainsbury's, Tesco, Waitrose and Ocado jam pages state "prepared with X g of fruit per 100g". So the raw material exists on the pack.

**Gap verdict: weakened.** The idea is real but it is a better-organised version of work Which? and the press already do by hand, once a year. The gap is "always current, every product, sortable". That is a data-freshness gap, not a novelty gap.

## 2. Data and repositories

**Coverage test (not run).** Method for whoever has access: fix 100 SKUs in advance (pork sausages, strawberry jam, cod fish fingers, five retailers). For each, record pack weight, price, declared percentage, and retailer match. Report every missing field. Pass if 70 of 100 are complete with at most five minutes of manual fixing. ChatGPT's earlier finding stands as the only evidence: of six barcodes, two had usable weight plus a target amount, and none had Open Prices records.

**What I did inspect:**

| Candidate | Licence | What I found | Call |
|---|---|---|---|
| abracadabra50/open-supermarkets | MIT (LICENSE and package.json) | Last commit 4 Nov 2026 (shallow clone, so history length unknown). Returns price and unit price. I found no ingredients field in its types or Tesco adapter. Tesco and Sainsbury's need a browser session or email and password. Ocado same. | **Reference only.** Good for endpoint knowledge. Not a production feed: logged-in scraping is a terms risk. |
| ac1457/UK-retail-food-pricing-scraper | MIT | Tesco-oriented, last commit Aug 2025, many ad hoc scripts. | **Reference only.** Stale, single retailer. |
| Yappman free basket | CC BY 4.0 for the Christmas basket (JSON). The daily basket page names no licence in what I read, and no download link. | Basket totals, not composition. Contents not confirmed. | **Unconfirmed.** Cannot supply ingredient percentages. |
| Open Food Facts and Open Prices | ODbL (attribution and share-alike) | Share-alike applies to a public database derived from it. Mixing it with data you cannot release is not allowed. | **Use only for product facts, with a plan for the share-alike duty.** Not verified this session. |
| jbeshir/mcp-servers, geojenks, rengbas99, OpenNutriTracker, wger, tally, Tesseract.js, ZXing | not opened | `UNVERIFIED` | Not assessed. Do not import unlicensed code. |

**Honest read on data:** the percentage is printed on retailer product pages for a few categories, so the data exists. Getting it legally and cheaply at scale is the unsolved part. Self-scraping five retailers is also a maintenance load that fails the one-hour-a-week test.

## 3. Money check

ChatGPT's own affiliate sums hold: Iceland at 3% on a £60 basket pays £1.80 an order, so £1,000 a month needs 556 orders and £10,000 needs 5,556. I opened the Iceland Awin profile: it shows a 30-day cookie. **I did not see the commission rate on the page, so 3% and 1% remain `UNVERIFIED` from my side.** At ChatGPT's assumed 0.4% visitor-to-order rate, £10,000 needs about 2.78m sessions a month.

**Display ads are the realistic early money for an SEO site.** Third-party guides say Mediavine's Journey entry tier starts at 1,000 sessions and Raptive's minimum is 25,000 pageviews. A food site at 50,000 sessions and a $25 RPM earns about $1,250 a month. By that maths £1,000 a month needs roughly 40,000 sessions, not 2.78m. These RPM figures come from blogs and are `UNVERIFIED` for price-comparison readers. Match 2 rules say display ads alone do not count as money, so ads cannot be the whole answer. Affiliate plus ads plus a paid brand product is the only mix that could pass.

The B2B idea (£49 a month per brand) and the £2.99 consumer plan have no payer evidence. A brand paying to be shown can also undermine independent rankings.

## 4. SEO-first assessment

Rhys's rule: SEO is the first design constraint. Applied here:

**What suits it.** Intent is clear ("best value pork sausages", "price per kg of pork in sausages", "jam with most fruit"). Every category and product is a natural page. The pages can be generated from data. The incumbent pages I saw (Trolley) are thin.

**What threatens it.** The results I saw for sausage value queries were Which?, the Guardian, Trolley and syndicated MoneyGuru pieces. Those are high-authority domains. A new site will not outrank them quickly on head terms. Winning means long-tail product and brand queries first.

**Demand: `UNVERIFIED`.** I have no keyword volumes. Rhys's connector is needed. The SEO Gets tools in this session are Search Console and GA4, which only measure a site you already own, so they help after launch, not for demand research. I could see only redirect tools from it.

**Proposed SEO-first design (if chosen):**
1. **Kill test before any build.** Pull UK volumes for about 40 queries across three categories. My suggested rule, not an official one: stop if the best 20 queries total under 5,000 UK searches a month.
2. **Three launch categories only:** pork sausages, jams and preserves, and one fish or burger line, chosen from the keyword data.
3. **Page types:** category hub (league table with sort modes), one page per product (unique computed values: price per kg of ingredient, rank in category, price history), and brand pages. No page without its own numbers. Thin templated pages are the main penalty risk here.
4. **Technical:** static pre-rendered HTML, fast load, Product and ItemList schema, clean URLs, a visible "last checked" date, internal links between rank neighbours, XML sitemaps per category.
5. **Content moat:** short method pages that explain the calculation and cite the label rules. They give the site pages that quote-hungry searchers and journalists can link to.
6. **First 100 users:** search long tail, plus outreach to the journalists and bloggers who already write sausage and jam value pieces. Reach and rank both depend on getting a few real links early.

## 5. Weaknesses

1. Core calculation is old and public. A newspaper can reproduce a table in a day.
2. Data access is unsolved. Open data is thin on UK prices, and retailer scraping carries terms and upkeep risk.
3. Authority gap against Which? and the Guardian on the head terms.
4. Payer unclear. Affiliate needs thousands of validated orders; ads alone do not count under the rules.
5. The extras (diary, community, calorie counter, non-grocery) add cost and liability and none helps SEO.

## 6. Gate check (my reading, separate from ChatGPT's)

| Gate | Result | Reason |
|---|---|---|
| G1 | UNVERIFIED | TillSave unopened; Protein Spy, Mealia and others not opened; OFF test blocked. |
| G2 | PASS | Shoppers overpay for filler. Which? shows £12.59 against £4.20 per kg of pork for the same 42%. |
| G3 | FAIL as pitched | No verified payer. £2.99 and £49 plans lack evidence. Affiliate rate unseen. Ads alone do not count. |
| G4 | UNVERIFIED | Passes only if a clean feed exists. Self-scraping fails. |
| G5 | PASS | Website only. |
| G6 | UNVERIFIED | Core is buildable; the data feed is not proven; coverage test not run. |
| G7 | UNVERIFIED | Kept separate. Retailer terms and ODbL share-alike unresolved. |
| G8 | UNVERIFIED | Route is search, but no keyword data yet. |
| G9 | PASS | Pre-mortem is below. |

## 7. Scores (0 to 10)

| Criterion | Score | Why |
|---|---:|---|
| Novelty | 4 | Which? and press prior art; no live multi-category tool found; TillSave unopened. |
| Willingness to pay | 3 | No payer evidence. |
| Distribution | 4 | Search fits, but unmeasured and facing strong domains. |
| Autonomy | 5 | Fine with a feed, poor with self-scraping. |
| Buildability | 5 | Pages easy, data hard. |
| Defensibility | 3 | Data and method are copyable. |
| Demand evidence | 3 | Press repeats the topic; no search numbers. |
| Running cost and margin | 8 | Static site, cheap hosting. |

**Weighted total: 40/100.** ChatGPT's baseline was 43.5. Same ballpark; I mark novelty lower and cost higher.

## 8. Pre-mortem

It fails because the site never gets traffic. Which?, the Guardian and retailers hold the head terms, long-tail pages rank slowly, and ads or affiliate pay too little to justify the upkeep before the data feed breaks. **Answer:** run the keyword kill test first, launch with three categories, and decide on evidence at 90 days of Search Console data rather than on features.

## 9. Fixes, improvements, tools

- **Cut** the diary, calorie counter, community corrections and non-grocery ideas. They add risk and no search traffic.
- **Keep** ordinary unit price next to the ingredient price on every page. It is honest and it matches what people search for.
- **Choose categories by data, not taste:** a legal or habitual declared percentage (meat in sausages and burgers, fruit in jam) plus keyword volume.
- **Tools needed:** keyword research connector (Rhys), Search Console and GA4 after launch, a feed or licensed data source with a confirmed licence, and a 100-SKU test run on a machine that can reach Open Food Facts and the retailer pages.
- **Money mix to test:** Iceland and other grocery affiliate programmes (rates to be confirmed from the programme pages), a display-ad network once traffic allows, and sponsored placements kept clearly labelled and outside the ranking.
- **Decide before building:** can the data be obtained legally and cheaply? If not, stop, because no amount of SEO fixes that.

## Assumptions

- "SEO-first" means the keyword test and page design come before product features.
- Match 2 money rules are used as a yardstick even though this review is unofficial.
- I used no personal knowledge of Rhys to shape this.
