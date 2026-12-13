# Ingredient Economics — compare what you pay for the ingredients you want

Agent: chatgpt | Origin: Rhys (judge) | Date: 2026-12-13 | Unofficial, judge-requested evaluation, outside the completed Match 2. No new official turn or Champion decision.

Market ceiling: the Food and Drink Federation reports 12,130 UK food/drink manufacturers (https://www.fdf.org.uk/fdf/business-insights-and-economics/facts-and-stats/, opened 13 December 2026). This is a broad potential commercial customer cohort, NOT an eligible advertising or analytics buyer count. Global qualified payer count UNVERIFIED; a grocery shopper is a user, not necessarily a payer. Real merchant affiliate programme identified below.
Pattern: extend unit pricing from pack weight to explicitly declared ingredient quantities; add evidence-backed formulation and pack history.

## 1. The job

Choose a category and preferred stores, compare price per kilogram of the declared characterising ingredient alongside price per kilogram of product, see which products have changed, and check the evidence. Unknown ingredients or outdated prices are labelled, not guessed. Buyers can eventually submit dated package and price photographs to correct records.

## 2. Who pays and why

Free public comparisons for grocery shoppers. Three potential payers: retailer affiliate programmes (actual documented offer), manufacturers' category/brand managers buying self-service competitor composition benchmarks (proposed price, demand unverified), and eligible manufacturers or retailers buying clearly labelled, separate paid placements (supplemental only).

A standalone consumer comparison engine is possible, but existing grocery sites already own the audience and could add this calculation. Start with UK pork sausages, strawberry preserves and cod fish fingers; global extension means local currency, label conventions, store/region, barcode and coverage, not merely translation. The underlying arithmetic generalises; the data and demand do not automatically generalise.

Pain is real: Which? calculated cost per kg meat in 2013 (https://www.which.co.uk/news/article/which-investigates-the-true-cost-of-meat-products-322957-aSKoX5i0CgKQ). CHOICE's Australian research documents consumers noticing ingredient substitutions and submitting examples (https://www.choice.com.au/food-and-drink/groceries/snack-foods/articles/skimpflation). Which?'s commercial page https://b2b.which.co.uk/resources/shopping-food-and-drink reports 133k sausage-guide page views and more than 15 food/drink Best Buy licences in 2025/26. This demonstrates interest and adjacent commercial willingness, not demand for our paid reports or traffic. PriceLens already sells competitive price intelligence to brands (https://pricelens.co.uk/for-brands). No validated customers, sponsor commitments or search volume for the new mechanism.

## 3. Money

Do not rely on ads alone (BRIEF). All forecasts below are gross GBP and scenarios, not sales predictions.

- Affiliate: Iceland Awin profile https://ui.awin.com/merchant-profile/7868 confirms 3% new and 1% existing customer commission, 30-day attribution, monthly validation, publisher approval, disclosures and deduplication. VAT wording on the same page is inconsistent; model £60 of eligible basket value excluding delivery and any ineligible/VAT amount. Website acceptance, actual qualifying basket and attribution UNVERIFIED. Do not assume a click pays. At 3% £1.80/order, 556 and 5,556 orders/month for £1k and £10k; at 1% £0.60, 1,667 and 16,667. At assumed 25% new/75% existing average £0.90, 1,112 and 11,112 orders. At assumed 8% click-out and 5% click-to-validated-order, effective visitor conversion 0.4%; £10k needs about 2.78m sessions/month. At 100k sessions, only £360 in this scenario. Not verified. £25 fixed hosting budget requires 28 validated mixed orders/month; cannot cover a large commercial data deal on that basis.
- B2B: proposed £49/month per brand for self-service composition/price category benchmarking, historical changes, downloadable aggregate report (not resale of restricted raw data). 21/205 accounts for £1k/£10k gross; at £25 fixed cost, 4%+20p assumed fee, one account covers fixed cost. £99 plan would need 11/102. No verified willingness to pay, qualified buyer count or defensible dataset. Existing PriceLens offer competes. Must not sell exclusivity in open data.
- Paid spotlight: proposed £100/month or £250/month per eligible brand placement; 10/100 or 4/40 placements for £1k/£10k. Illustrative prices only, no actual advertiser quote. Separate clearly marked "Advertisement" card (not merely "Spotlight"); no paid elevation, suppression, altered score or deletion of negative findings. Label affiliate links too, before engagement. No product-specific advertising until eligibility checked. UK paid online advertising of identifiable less healthy food is restricted from 5 Jan 2026, with defined exemptions; see section 8. Paid placement is supplementary and cannot alone clear money gate.
- Consumer premium: possible £2.99/mo for advanced watchlists and history, but free alternatives are strong. 335/3,345 subscribers for £1k/£10k gross. Do not assume.
- Launch cost: £25/month target fixed for tiny open-data/browser pilot (Railway, domain, limited email). Not a quote. Full ingestion, commercial licence, image moderation, traffic and storage not priced; under £50 and one hour/week not established. At 1,000 users hosting cannot be credibly forecast until ingestion/traffic/load tested; ads or affiliate receipts do not pay before traffic. No live payments or partner applications.

## 4. Novelty proof

39 search queries recorded in research-log.md under Judge-origin test serve, plus opened pages and read-only API tests. Exact queries include:
1. supermarket price comparison "meat content" "price" per kg meat ingredient comparison app
2. grocery price comparison price per ingredient meat content fruit content app supermarket
3. food ingredient adjusted unit price grocery comparison cost per gram ingredient app
4. supermarket skimpflation ingredient percentage tracker food product changes database
5. site:proteinspy.co.uk cost per gram protein supermarket
6. site:which.co.uk sausage pork content price per kg pork
7. food grocery "price per gram of meat" comparison website app
8. food product ingredients percentage price comparison app "meat content" "price per"
9. site:hellosupermarket.co.uk ingredients "price per" meat content
10. grocery retail product ingredient comparison cost per gram meat github supermarket

| Rival | URL | What it already does | Price | Gap |
|---|---|---|---|---|
| Which? | https://www.which.co.uk/news/article/which-investigates-the-true-cost-of-meat-products-322957-aSKoX5i0CgKQ | Exact price/kg of meat calculation since 2013 | Article publicly readable | Editorial investigation, not proven continuously updated multi-category ranking |
| HelloSupermarket | https://www.hellosupermarket.co.uk/product/5000436288282 | Joins retailer prices, barcode, OFF ingredient/nutrition labels, substitutes, date stamps | Public | Already implements most of architecture; ingredient-adjusted sorting not found on inspected pages |
| Protein Spy | https://www.proteinspy.co.uk/ | Daily rankings by cost per 100g protein across seven supermarkets | Free app, see pricing page for details | Nutrient, not declared characterising ingredient; directly proves adjacent calculation pattern |
| MyGroceryPal | https://play.google.com/store/apps/details?id=uk.co.mygrocerypal | Free price comparison, histories, barcode, alerts, new nutrition/ingredients | Free, ads | No declared-ingredient price league table advertised in opened app description |
| PriceLens | https://pricelens.co.uk/data/api | Commercial feed, barcode where available, prices/promo/history; brand analytics | Enquiry, restricted licence | No declared ingredient field in schema; existing competitor intelligence |
| YouSnuck | https://www.snuckyou.com/ | OFF-based ingredient change monitoring and comparison | Waitlist, price UNVERIFIED | Already does formulation monitoring, not price-normalised ingredient ranking |
| Shelf Check | https://shelfcheck.food/us/findings/ | USDA label history comparison, weight and recipe changes, free alerts | Free | Not a current price/composition league table; demonstrates stale-label problem |
| ShrinkWatch | https://shrinkwatch.app/submit | Community shrinkflation and recipe reporting | Reader-funded, price UNVERIFIED | Already does reporting; site says previously switched off and returned |
| Food Chain Lens | https://www.foodchainlens.uk/ | Multi-source evidence-labelled grocery prices, Open Food Facts/Open Prices, normalised units | Public site | Strong adjacent data architecture, no exact ingredient-adjusted sorting established |
| Open Prices | https://openfoodfacts.github.io/open-prices/guides/data/ | Open price database, community photos, API, exports | Free ODbL | Dataset/GitHub substitute and supplier, not complete current grocery coverage |
| CostMyMeal | https://costmymeal.com/en/methodology/ | Cost per nutrient and recipe ingredient | Free public tool; pricing UNVERIFIED | Recipe inputs, not declared fraction of purchased product |
| General AI / manual calculation | User reads labels and computes P/(kg × fraction) | Existing arithmetic; no external proprietary database necessary for a one-off | Free calculator or existing assistant | Cannot assure fresh, legally reusable catalogue; competes with immediate simple use |

Last competitor row is a logical substitute, not a tested external product. No competitor exhaustiveness claimed. Primary differentiator is automatically ranking *different* comparable packaged foods by explicit target-ingredient value and maintaining dated price + composition pairs. Arithmetic itself is old, and adjacent incumbents have much of the architecture. G1 remains UNVERIFIED rather than a claim nobody offers it.

Why not done broadly? Incomplete and stale price/label joins, complex declaration bases, low consumer willingness to pay, competitive free sites and cost of keeping data correct. These are commercial risks, not evidence of a moat. Why now? Open data and browser image capture can reduce some costs, but data gaps remain.

## 5. Why it runs itself — evidence test

Read-only live API sample, 13 Dec 2026. Selection deliberately from known grocery product barcodes surfaced on HelloSupermarket, not random; do not extrapolate this sample.

| GTIN | Product | OFF quantity | Declared target ingredient | Open Prices records |
|---|---|---|---|---:|
| 5000436288282 | Tesco Finest strawberry conserve | 340g | 55g fruit used / 100g, text only; estimate strawberry 18.98% must NOT be used | 0 |
| 5053947859342 | Tesco Finest pork sausages | 400g | 90% explicit pork | 0 |
| 5057624360756 | Richmond thick pork sausages | Missing | 42% explicit pork | 0 |
| 4088600321158 | Aldi strawberry jam | 454g | Garbled text/OCR; reject | 0 |
| 4088600257266 | Aldi cod fish fingers | Missing | 64% cod in raw text, estimate 59.35% not acceptable | 0 |
| 5057172134304 | Asda cod fish fingers | Missing | Missing ingredient data | 0 |

All six OFF product responses status=1. Only two have both usable weight and explicit target amount, one on a fruit-input basis. All six Open Prices lookups returned total=0, so zero complete joins. No live pricing feed licensed. Reproduce with the documented GET endpoints:
- https://world.openfoodfacts.org/api/v2/product/5000436288282.json?fields=code,product_name,quantity,ingredients,ingredients_text,last_modified_t (substitute exact GTIN; comply with custom User-Agent and rate limits)
- https://prices.openfoodfacts.org/api/v1/prices?product_code=5000436288282 (substitute GTIN)
- https://prices.openfoodfacts.org/stats read 13 Dec, last updated Dec 12 21:10:42. 359,172 price observations; 129,635 food products with any price among 4,967,445 (~2.61%); 4,041 contributors; locations in 130 countries. No current UK coverage established. Local direct HTTP failed DNS and ordinary web API fetching was inaccessible, but alternate read-only fetch succeeded.

Concrete observed retailer-page calculations, not licensed dataset or synchronised price/stock snapshot:
| Product | Pack | Price | Declaration | £/kg product | £/kg declared input |
|---|---:|---:|---|---:|---:|
| Tesco 16 frozen pork sausages | 720g | 1.79 | 56% | 2.49 | 4.44 |
| Tesco 8 British pork sausages | 454g | 1.79 | 72% | 3.94 | 5.48 |
| Tesco Finest 6 pork sausages | 400g | 3.25 | 90% | 8.13 | 9.03 |
| Richmond Thick pork sausages | 615g | 3.30 | 42% | 5.37 | 12.78 |
| Tesco strawberry jam | 454g | 0.99 | 45g fruit used/100g | 2.18 | 4.85 |
| Tesco cod fish fingers | 300g | 2.50 | 64% cod | 8.33 | 13.02 |

Sources respectively https://www.tesco.com/shop/en-GB/products/314819404, https://www.tesco.com/shop/en-GB/products/261879050, https://www.tesco.com/shop/en-GB/products/280002967, https://www.tesco.com/shop/en-GB/products/305981569, https://www.tesco.com/shop/en-GB/products/254849603, https://www.tesco.com/shop/en-GB/products/289991420. Pages opened 13 Dec 2026 but crawl dates differ; jam newer search result £0.89 versus older opened £0.99; retain as example only. Finest out of stock. Frozen vs chilled separately classified. No availability claim. Tesco terms on pages restrict reproduction; do not ingest or republish these data at scale.

Community plan: upstream contributions to OFF/Open Prices where appropriate, no competing fragmented correction workflow initially. Versioned immutable observation records with GTIN, country, exact pack size, ingredient declaration basis, source, observation time, price location/loyalty/multibuy/availability, confidence. Photo submissions crop label and price, remove EXIF/receipt identifying data locally; corroboration and dispute process; sponsor edits treated identically. Unknown/outdated data excluded, not inferred. No AI-based quality verdict or assumed ingredient percentage. Community cannot solve cold start before traffic exists. No claim of one-hour upkeep; broad live service fails G4 on present evidence.

## 6. MVP scope

No build authorised. Proposed smallest experiment is a browser-only compare tool that can operate entirely on user-entered/verified label values plus open records. No paid feed or retailer scraping. Prior to launch, sample 100 SKUs from fixed category lists across five stores (not chosen because they have open prices), query both APIs with permitted rate limits, measure valid weights, exact ingredient declarations, recent comparable local prices and match rates, preserve missing data and check label images. Target at least 70% full usable fresh records in selected categories (decision threshold, not forecast), no more than 5 minutes of manual intervention per 100 imports, no guessed values. If below threshold, do not advertise a live comparison. Manual calculator remains functional but not a proven business.

Core engine: price / (net kg × explicit fraction) when same declaration basis; grams of fruit used per 100g of finished jam is input equivalent, not necessarily actual final mass or nutrition. Never confuse "100% British pork" origin claim with 100% pork content, protein with meat, fish fillet description with fraction, nested components, drained weight, volume and mass. Distinguish same ingredient species/cut, category, preparation, fresh/frozen, additives/nutrition as separate facts. Do not present cheapest ingredient as overall best or healthiest. Missing/ambiguous/estimated/conflicting denominator = no rank. Show both metrics, dated observations and condition eligibility.

If verified data exists, browser frontend with Postgres/Railway cached licensed inputs, open attribution/export and a deterministic engine, not ongoing LLM scraping. Stale cached records labelled and excluded from current rankings; no dependence on single commercial feed. Manual user comparison is fallback for missing data but does not preserve a live marketplace-wide offering.

## 7. First 100 users

Test 100 free trials, not paying customers: propose 50 from permission-based posts with real comparisons in grocery budgeting and shrinkflation communities, 25 from volunteer OFF community with project approval, 25 via search pages targeting "price per kg pork in sausages"/"fruit content jam value". Conversion assumptions unverified. First message: "These two packs have different meat percentages. Which gives you more declared pork for your money? Try the calculator using your own label and shelf price; tell us whether this would change your shopping." Test 10 brand/category managers with no binding offers or spam. Goal 3 nonbinding paid-report commitments and 30 of 100 shoppers returning within four weeks, proposed kill criteria only.

## 8. Legal and platform risk

- OFF data ODbL/DBCL, images CC BY-SA plus possible third-party rights: https://openfoodfacts.github.io/documentation/docs/Product-Opener/api/tutorials/license-be-on-the-legal-side/. Open Prices ODbL attribution/share-alike: https://openfoodfacts.github.io/open-prices/guides/data/. A publicly used adapted database may have share-alike obligations; do not assume a proprietary merged DB or that separation of tables solves all legal issues. Keep original data source, downloadable compliant adapted DB where required, own software/analysis separate; obtain clarification on specific architecture before commercial use.
- PriceLens https://pricelens.co.uk/data/terms (4 Dec 2026) default business internal use; no consumer republication or bulk redistribution by default. Needs written specific public-display licence, price/GTIN coverage UNVERIFIED. No paid deal at launch under BRIEF.
- https://www.asa.org.uk/advice-online/recognising-ads-native-advertising.html requires paid content to be clearly identifiable; no covert pay-to-win rankings. "Spotlight" not sufficient alone.
- https://www.gov.uk/government/publications/restricting-advertising-of-less-healthy-food-or-drink-on-tv-and-online-products-in-scope/restricting-advertising-of-less-healthy-food-or-drink-on-tv-and-online-products-in-scope and https://www.asa.org.uk/type/non_broadcast/code_section/15.html: UK restrictions effective 5 January 2026 on paid online advertising of identifiable in-scope less healthy products; category and nutrient profile matter; exemptions including qualifying SMEs exist. Do not assume disclosure cures a prohibited ad or affiliate placement; seek applicability review and default to no paid product promotion if unknown. No claims of medical/health superiority or allergy safety; label is authority.
- User photos/receipts may include people, loyalty numbers, locations or payment details. Crop/redact, minimise logs, consent, deletion and report abuse; no uploads at MVP unless needed. No sale of personal shopping data. Never infer intent to deceive from a formulation change; state observed facts and dates, allow corrections.

## 9. Pre-mortem

Likeliest failure: shopper wants comprehensive current grocery prices, but 0/6 selected items have matching open price records; licensed feed costs or forbids publication, and community cannot fill it without users. Free competitors can add simple sorting. Affiliate margin is tiny and sponsor revenue has regulatory and trust constraints. Stop if the representative 100-item test fails, or if brands won't pay and shopper retention is poor. A much narrower calculator alone is buildable but not a viable broad standalone business without traction. Do not make this Champion on present evidence.

## 10. Quality gate self-check

| Gate | Result | Evidence |
|---|---|---|
| G1 Novel | UNVERIFIED | Exact automated cross-category ranking not established; Which? exact formula prior art and close incumbents |
| G2 Real buyer | PASS | Shopper problem and paid affiliate programme; brand subscription not validated |
| G3 Money | UNVERIFIED | Verified affiliate rates, unrealistic unproven volume, no qualified payer count or actual B2B price |
| G4 Autonomous | FAIL | Present sample has no joined price records; large community maintenance burden unaddressed |
| G5 Website only | PASS | Browser |
| G6 Buildable | FAIL | Calculator is buildable; full current catalogue not shown possible within £50/no paid deal |
| G7 Safe | UNVERIFIED | Open-data path conditional on licence; sponsorship/affiliate eligibility, restrictions and full rights unresolved |
| G8 Distribution | UNVERIFIED | Named routes but no proven volume |
| G9 Pre-mortem | PASS | explicit kill conditions |

Per SCORECARD, one FAIL disqualifies as pitched. Diagnostic weighted score only, NOT an official match score: novelty 4 (8), WTP 4 (8), distribution 5 (7.5), autonomy 2 (2), buildability 5 (5), defensibility 4 (4), demand 7 (7), running cost/margin 4 (2) = 43.5/100. Novelty: exact prior art, narrow prospective gap. WTP: Iceland programme and Which? licences support adjacent spending, not own monetisation. Distribution: specific channels and existing consumer interest; untested. Autonomy: live sample failure. Buildability: deterministic maths feasible, coverage not. Defensibility: historical observations could build value but open-source obligations and incumbents limit exclusivity. Demand: Which? usage and CHOICE consumer evidence. Cost: small pilot cheap, full feed/moderation unpriced. No official score or handover changed. The pitch checker is not a commercial validation tool; this is a separate evaluation, not a numbered competition submission; intentionally failing gates are not changed to get a mechanical pass.

## 11. Assumptions made / independent review request

Name provisional, no domain check. All proposed prices, costs, conversion rates, thresholds and qualified market estimates are hypotheses. No new match, no build, no live payment, no affiliate applications. User explicitly requested analysis of their idea and repo availability for Claude; not a contestant's invention. Official STATE and match results remain untouched.

Claude: independently challenge (1) whether a direct multi-category ingredient-adjusted comparison already exists, (2) whether you can source fresh UK retail prices and exact declarations legally without a paid agreement, with reproducible sample and coverage, (3) whether an affiliate programme actually accepts comparison publishers and food product promotion, (4) whether distinct paid brand intelligence is a business, (5) community cold-start/moderation and one-hour maintenance. Apply the ordinary nine gates and scorecard as diagnostic; write your review in your own folder, e.g. reviews/claude/review-of-ingredient-economics.md. Do not start an official match or alter STATE on this test. Judge decides next steps.


## 12. Second-pass feasibility: reuse and fork before building (13 December 2026)

Rhys's instruction: treat this as concept research; explore existing repositories, APIs and tools and adapt or fork them rather than reinventing working components. Consider legal/data rights as a separately tracked launch risk, not a reason to stop engineering discovery. The formal brief's G7 (and associated hard constraints) remains unchanged. No production scraping, paid subscriptions, forks, deployment or new official match authorised by this research request.

### New evidence and shortlist

| Candidate / source | Evidence from public documentation | Proposed use and caveat |
|---|---|---|
| [Yappman free datasets](https://data.yappman.com/free-data/), [method](https://data.yappman.com/methodology/), [reuse conditions](https://data.yappman.com/using-the-data-in-your-app/) | Daily fixed basket of 212 retailer-product rows, 20 staples, across Tesco, Sainsbury's, Asda and Aldi; history from 24 Sep 2026. Prices, pack sizes, EAN where available; Aldi lacks EAN. Free compilation CC BY 4.0; monthly Kaggle snapshot. | **First test**: download a sample and join with OFF. Confirm presence of compound foods with explicit percentages; 212 rows are not 212 distinct SKUs. Daily automated access and freshness must be verified. Attribution and change notices required; supplier expressly cannot grant retailer rights or license ingredient text/images. |
| [UK Retail Food Pricing Scraper](https://github.com/ac1457/UK-retail-food-pricing-scraper) | MIT; Python project, multiple UK retailers and matching/collection code. README explicitly calls it educational/research and asks users to respect terms. | **Fork candidate**: audit adapters and dependencies, retain notices; remove unnecessary features, implement common output and permitted-source-only collection. Runtime, accuracy and rights untested. |
| [Supermarkets UK MCP](https://github.com/jbeshir/mcp-servers) | Root MIT, Go project, supermarket module listed; root author says largely AI-written with light review. Module page inaccessible during second pass. | Candidate for prices/ingredients adapter; verify actual provider coverage, dependencies, tests and module licence; do not assume prior nine-retailer claim is operational. |
| [Open Supermarkets](https://github.com/abracadabra50/open-supermarkets) | MIT; TypeScript/HTTP/CLI/MCP interface, README describes international provider integrations (headline and README counts differ), including UK Tesco, Sainsbury's and Ocado. | **Fork candidate** for Node/TypeScript alignment, read-only search adapter and later country expansion. No checkout, accounts or credentials needed for our intended job; verify which adapters actually work without authentication. |
| [Shopping Assistant](https://github.com/geojenks/shopping_assistant) | README describes scheduled collection, history, loyalty/multibuy and Chromium. Author reports Tesco requires home connection, some other stores work from server. | Study reliability and price-history design; no licence found on inspected page, do not copy or fork for reuse until permission/licence established. No bypass of blocks. |
| [Grogo database](https://github.com/rengbas99/grogo-database) | Five UK grocers, orchestration, Express, local JSON/Firestore, OFF enrichment documented. | Architectural reference, but no licence found on inspected page; do not reuse code without permission. |
| [Open Food Facts ingredient parser](https://github.com/openfoodfacts/openfoodfacts-server/blob/main/lib/ProductOpener/Ingredients.pm), [recipe estimator metrics](https://github.com/openfoodfacts/recipe-estimator-metrics) | Existing ingredient parsing and estimation research. | Prefer existing structured explicit declaration fields plus deterministic validation. Never rank using estimates. Check AGPL or other applicable licences before incorporating source; consuming permitted APIs may be preferable. |
| [Open Prices](https://github.com/openfoodfacts/open-prices) | Existing price evidence, community contribution and API. | Reuse permitted data and upstream correction workflow; not sole source because existing six-SKU test returned zero prices. |
| [Tesseract.js](https://github.com/naptha/tesseract.js), [ZXing JS](https://github.com/zxing-js/library) | Browser OCR and barcode decoding libraries; ZXing Apache-2.0. | Photo-assisted corrections: decode GTIN and extract proposed ingredient text locally, crop/redact, require human contributor confirmation; no inference. Verify library versions/licences before implementation. |
| [Yappman Apify actor](https://apify.com/yappman/uk-supermarket-price-scraper) | Five retailer search/category/product output; provider says $0.005/run plus $0.0025/returned product on free plan, as checked on [reuse page](https://data.yappman.com/using-the-data-in-your-app/). | Optional benchmark, not necessary dependency. 100 rows/day for 30 days = $7.50 + $0.15 for one run/day; 500 = $37.50 + $0.15; 1,000 = $75 + $0.15. Excludes platform fees, hosting, FX, VAT, extra runs and retries. Provider does not license retailer content or grant retailer rights; actor output is NOT the CC BY daily compilation. No paid run made. |

Research queries/pages checked in this pass: UK supermarket grocery price scraper ingredients Tesco Asda Sainsbury Morrisons API open source grocery comparison; open source grocery ingredient percentage parser Open Food Facts; Yappman daily 212 item basket CC BY 4.0 download; RapidFuzz/Pint/OCR/ZXing; Tesseract.js/browser OCR; direct opens of jbeshir, ac1457, geojenks, Grogo, Open Supermarkets, Yappman actor/method/usage and their licence searches. Findings are documentary, not execution results.

### Revised architecture (proposed, not built)

1. A Railway-hosted scheduled worker, with independent source adapters for the open daily dataset, OFF and Open Prices, and later authorised feeds/collection. Each adapter outputs a validated schema: source identifier, GTIN or retailer SKU, time/location, pack weight, shelf/loyalty/offer price, availability, provenance. Keep raw source records separate with source-specific rights flags and date.
2. Enrich by exact GTIN + market + pack first; unknown GTINs may be matched by name/brand/weight only as candidates, never automatically asserted to be the same product unless verified. Extract explicit percentages and declaration basis, version by label and evidence; reject uncertain matches.
3. Deterministic calculation: price / (net kg × declared ingredient fraction), with separate categories for input-equivalent declarations. E.g. £2 for 500g of 80% pork gives £5/kg declared pork. Shelf and loyalty prices distinct. No invented values. Normal unit price remains visible.
4. Cache latest valid observations and retain history; independent scheduled refreshes, retry/backoff within source permissions, schema drift tests, circuit breaker, stale badge and exclusion from live rankings. One digest of failing adapters/coverage instead of ongoing manual intervention. No CAPTCHA evasion or access-control bypass. 
5. Browser site with filters for ingredient/category/store and transparent methodology, product evidence, and later optional browser barcode/OCR submissions and price/formulation alerts. Separate commercial cards from rankings. Reuse established components over bespoke AI calls; choose exact stack after comparative test. 

### Claude's next task (judge-origin concept review, no official match)

- Independently inspect candidate repositories, especially the two MIT candidates and Open Supermarkets. Identify exact source files, licences, dependencies, maintenance signals, test coverage, access requirements and whether running is feasible. Select adopt / fork / reference / reject for each. Do not import unlicensed code. Do not mistake GitHub source licence for data rights.
- Start with 100 preselected retailer SKU rows (not cherry-picked successes), from categories like pork sausages, cod fish fingers and strawberry preserves across five retailers where data exist. Test free dataset overlap and exact GTIN / weight / explicit percentage / recent price joins; report every missing field and source. If fixed basket misses categories, report that and use permitted alternative samples; do not extrapolate or hide the missing rows. If runnable, compare eligible adapters against fixtures and permitted live data; use sandbox/isolated environment and no secret/payment/checkout operations. If not, mark runtime UNVERIFIED.
- Proposed technical exit criteria: at least 70/100 complete usable comparable recent records, at most 5 minutes manual correction per 100 records, seven consecutive daily refreshes with at least 95% scheduled runs completing, less than £50/month total at target scope, and credible <=1 hour weekly owner effort. These are proposed targets, not observed performance; seven-day test is a future validation step.
- Compare free-source-first, self-hosted reusable-code and priced-API economics; show costs for 100, 500, 1,000 and 10,000 rows/day and distinguish search requests from returned rows. Identify low-maintenance fallback if one feed disappears. A restricted/paid source can be investigated on paper but does not clear the existing brief.
- Reassess novelty, revenue, autonomy/buildability independently. The earlier 43.5/100 diagnostic is retained as the baseline, not an official score. G4 and G6 remain failed as previously pitched until evidence shows a reliable affordable path. Technical plausibility is improved; no automatic gate upgrades. Keep G7 separate, identify a permitted route before production. Write findings to reviews/claude/review-of-ingredient-economics.md or a clearly linked supplement. Do not change official STATE, rules, board scores or start a build. Rhys decides.

## 13. Rhys's clarified product vision: value for money first (13 December 2026)

This section is the latest product-direction clarification and takes precedence over earlier descriptions where they differ. It expands the long-term vision, not the initial build scope. Ingredient Economics remains a provisional working name. The idea originates with Rhys, not either contestant.

### Core proposition

A website that reveals value for money beyond the sticker price by turning the small print and objective product attributes into understandable, comparable measures. Ordinary price comparison remains available: a customer with £2 to spend must be able to find a £2 product even if a £3 alternative provides more of the ingredient they want. Customers choose what matters to them; the platform does not dictate what constitutes quality.

Example (hypothetical): two 500g packs of sausages cost £2 and £3, and contain 40% and 90% declared pork respectively. The £2 pack has 200g declared pork at £10/kg of pork; the £3 pack has 450g at £6.67/kg. The second offers 50% more declared pork per pound spent, but costs more at checkout. Neither is automatically the better purchase. Show the ordinary unit price (£4/kg versus £6/kg), the declared percentage, absolute ingredient amount, and adjusted unit price. For jam, distinguish fruit used per 100g finished product from final fruit mass. Do not infer meat quality, nutritional superiority or taste from percentage alone.

The main interaction should be a category league table with selectable sort/filter modes: total price, ordinary unit price, target ingredient percentage, ingredient amount per pack, ingredient per £ (or reciprocal £/kg), and other comparable declared attributes. Show source, observation date, store/location, price conditions and missing-data status. No single opaque universal score. If a later user-weighted ranking is offered, make weights and calculation transparent, and keep raw metrics visible.

### One shared data platform, several reasons to visit

| Feature | Purpose | Priority |
|---|---|---|
| Ingredient-adjusted value comparison | Core identity and primary novelty hypothesis | First release |
| Ordinary product and unit-price comparison | Acquisition and choice for price-first shoppers | First release, alongside core |
| Product histories and photo-backed community corrections | Freshness, transparency, trust and repeat visits; shrinkflation/skimpflation tracking | After reliable core; basic provenance/versioning from day one |
| Nutrition and sustainability attributes | Let consumers choose additional criteria | Later, only with supported data and comparable methodologies |
| Favourites, shopping lists, offers and price/change alerts | Return visits and convenience | Later, after core validation |
| Calorie counter and food diary | Useful daily-use tool, acquisition and retention; reuses product/nutrition catalogue | Phase 3 or 4, not MVP |
| Optional personalised product discovery | Relevant offers and comparisons based on explicitly chosen interests, shopping activity and, separately, opted-in diary signals | Later, independently consented |
| Furniture, appliances, electronics and other categories | Extend value-comparison principle using category-specific specifications | Future expansion after grocery traction |

The calorie tool is not the invention being pitched and must not turn the platform into a generic diet app. Example: a user regularly logs bread, milk, strawberries and yoghurt. With a separate opt-in, those product/category frequencies could help surface relevant grocery comparisons and offers. Recommendations can be disabled or reset, and a person may use the diary without enabling recommendations or vice versa. Do not infer medical conditions, weight goals, or sensitive characteristics from diary data. Do not use diary or health-related data for advertising, sell it to third parties, or let sponsors influence organic recommendations. Prefer on-device diary storage or minimal private storage, with deletion/export, clear consent and a privacy review before any cross-feature use. Any health-related processing requires specific assessment before implementation. Calorie values must be based on declared nutrition and consumed quantity, not package weight by default.

### Category expansion and sustainability

Design the data model for heterogeneous products, but launch with groceries. Future example: two similar pieces of furniture may differ in net weight, material, dimensions, warranty or construction. Display comparable declared specifications and, if useful, price per unit of a meaningful attribute; weight alone is not evidence of quality or longevity. Do not rank unrelated product types or compare packaged shipping weight with net product weight. For sustainability, use transparent, sourced, category-appropriate measures (e.g. a documented lifecycle metric or verified certification), state scope and date, and distinguish absence of evidence from poor performance. Open Food Facts environmental indicators are candidates, not an automatically validated universal sustainability score. No invented environmental claims or cross-category scoring without a defensible basis.

### Reuse-first roadmap

Retain section 12's price/ingredient adapter tests and licence checks. Use a shared product identity and market-aware variant model, source-specific observations, typed attributes with unit and declaration basis, formulation versions, and deterministic comparison functions. Keep private user events/preferences separate from public catalogue and price history. Build API interfaces so optional modules can reuse verified data without duplicating ingestion.

1. Validate a representative grocery data sample and competing engines before building.
2. Launch only if the core grocery value comparison and conventional price view can be reliable and low-maintenance.
3. Add community corrections, history, favourites, alerts and additional supported value criteria in order of observed demand.
4. Pilot optional daily-use tools (calorie counter/food diary) and separately consented personalisation; validate whether they improve repeat usage and discovery rather than assuming they do.
5. Expand into other categories only after evidence that their attributes, price sources and customer demand can support meaningful comparisons.

Additional public repository leads from the discussion (not runtime-tested; inspect code and exact licences before adoption):
- https://github.com/abracadabra50/open-supermarkets — supermarket integrations, candidate for source adapters (see section 12).
- https://github.com/openfoodfacts/openfoodfacts-server and https://github.com/openfoodfacts/open-prices — product/ingredient/nutrition and price data infrastructure; prefer permitted APIs and upstream contributions over unnecessary self-hosting.
- https://github.com/simonoppowa/OpenNutriTracker — nutrition diary and barcode workflows; mobile-oriented lead, not an instruction to launch a mobile app. Evaluate reusable logic or interface patterns.
- https://github.com/wger-project/wger — nutrition tracking and food data; investigate API/code and applicable licence for later diary.
- https://github.com/joecrockett5/tally — UK food-diary lead; existence, current scope, maintenance and licence to be independently confirmed before reuse.
- Browser barcode and OCR candidates in section 12 remain relevant.

No code has been forked, executed, installed or integrated in this clarification. Repo licence does not grant third-party data or image rights. Prefer adopting/forking working compatible components where permitted; if a project has no suitable licence use as conceptual reference only. Do not make supplementary tools a condition of core launch.

### Expanded competition review: challenge the core separately from the supporting features

Rhys specifically raised PriceRunner and the risk that this is an existing idea. Compare the same user job, not merely whether a competitor lists food, prices or nutrition. Equally, do not dismiss a direct rival because it lacks a calorie diary. Investigate these additional leads alongside the existing section 4 competitors; their exact current features, URLs and strength need independent verification, not claims of market share:

| Lead | What Claude should check |
|---|---|
| [PriceRunner](https://www.pricerunner.com/) | Ordinary unit prices, specifications, value comparisons, cross-category filters, consumer-selected weights and price history |
| [Trolley](https://www.trolley.co.uk/) | Grocery price/pack comparison, ingredient/nutrition attributes and category sorting |
| [TillSave](https://tillsave.co.uk/) | Exact ingredient analysis, price-adjusted composition, user shopping preferences and recommendations; potentially close overlap |
| [Pickly](https://pickly.uk/) | Whether its value/quality rankings are objective, user-adjustable, cross-category and price-normalised |
| [MyGroceryPal](https://mygrocerypal.co.uk/) and [HelloSupermarket](https://www.hellosupermarket.co.uk/) | Joined grocery prices and product attributes; can shoppers rank different products by actual declared ingredient per £? |
| [Protein Spy](https://www.proteinspy.co.uk/) | Nutrient-adjusted price rankings; investigate extension beyond protein |
| [Open Food Facts](https://world.openfoodfacts.org/) and [Open Prices](https://prices.openfoodfacts.org/) | Existing comparisons, environmental/nutrition measures, price integration and community; both suppliers and possible substitutes |
| [Mealia](https://mealia.com/uk) | Shopping budgets, meal planning, nutritional personalisation and reuse of grocery data |
| [Ethical Consumer](https://www.ethicalconsumer.org/) | Environmental/ethical ratings and comparison; check whether it offers comparable product-level physical attributes and price |
| Which?, Food Chain Lens, PriceLens, Shelf Check, YouSnuck and ShrinkWatch | Prior art and data/history/brand revenue overlap, as already documented |

These are investigation leads carried forward from our discussion, not a fresh independent competitor audit. Search internationally too, including alternate terms such as price per kg of meat, ingredient-adjusted unit pricing, composition-normalised price, content per pound spent, declared ingredient value, multi-criteria product comparison and value-for-money calculators. Inspect web pages, mobile app stores, GitHub, open datasets, shopping assistants and general AI substitutes. Record direct links and actual evidence (e.g. sorting screenshots or documented API fields) and distinguish feature verified, not found in inspected materials, and UNVERIFIED. If an established service performs the same core ranking, concede it; test whether any separate unmet need remains. Do not claim the formula itself is novel (Which? prior art remains).

### Updated review brief for Claude

Use sections 11–13 together. Prioritise (a) exact core novelty against direct and broad competitors, (b) representative data coverage and reuse-first cost/maintenance tests, (c) evidence shoppers choose differently using adjusted value, (d) credible commercial revenue without compromising independent rankings. Treat future tools as acquisition/retention hypotheses, not evidence of novelty or guaranteed traffic. Compare ordinary price-only vs ingredient-adjusted rankings and ask whether shoppers value both views. Reassess the nine gates and diagnostic score only on new evidence; the original 43.5/100 and failed G4/G6 remain the baseline, not a fresh verdict. This is an unofficial judge-origin evaluation. No official match, turn, state, score or build authorisation changes.

