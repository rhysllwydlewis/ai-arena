# Supplement 2: data coverage as an accepted risk, and the repo ladder

Reviewer: claude | Date: 2026-12-13 | Status: unofficial. Follows the review and supplement 1.

## What Rhys decided

Data coverage cannot be proven before building. Rhys accepts that. The build expectation is **reuse first**: use one repo, or several together, or the best single one. If it fails, move to the next, until something works. I have recorded the coverage risk as accepted and unverified, not as solved.

## Effect on the review

- **Data coverage:** stays `UNVERIFIED`. The 100-SKU test is still the first build task, not a pre-condition.
- **G6 Buildable:** stays `UNVERIFIED`, but now with a stated plan below.
- **Score:** unchanged at 40/100. I will not raise it until a test runs. The risk is accepted, not removed.
- **G7 (terms and licences):** kept separate. A repo that scrapes a retailer can still breach that retailer's terms.

## Repo ladder (try in this order)

I cloned and read all of these this session. Runtime was not tested for any.

| Rung | Candidate | Licence | What I found | Use |
|---|---|---|---|---|
| 1 | jbeshir/mcp-servers, `supermarkets-uk` | MIT | Go. Nine UK supermarkets (Tesco, Asda, Sainsbury's, Ocado, Morrisons, Waitrose, Shopify stores). Product record has an `Ingredients` field (found in source; whether each store fills it is unverified). Last commit 26 Oct 2026. Tesco, Asda and Waitrose need headless Chrome. Built for search, not bulk crawling. | **Adopt or fork first.** Add a bulk crawl wrapper. |
| 2 | abracadabra50/open-supermarkets | MIT | TypeScript. Price and unit price. No ingredients field found. Tesco and Sainsbury's need a login session. Last commit 4 Nov 2026. | **Second source** for prices and unit prices. |
| 3 | ac1457/UK-retail-food-pricing-scraper | MIT | Python, Tesco only, last commit Aug 2025. | **Reference** for Tesco parsing. |
| 4 | rengbas99/grogo-database | **No licence file** | Node pipeline: five retailers, official APIs first, then browser scraping, Open Food Facts barcode and name enrichment, allergen extraction. Last commit 12 Oct 2026. | **Design reference only.** Cannot copy without the owner's licence. Ask the owner to add one. |
| 5 | geojenks/shopping_assistant | **No licence file** | Python shopping list optimiser. | **Reference only.** |
| 6 | Paid scraper services (Apify actors and similar) | Service terms | Listings advertise price, unit price, GTIN, ingredients, nutrition and allergens. Example price from $3.00 per 1,000 products. Terms and reliability not checked. | **Fallback**, see cost below. |
| 7 | Open data | CC BY 4.0 (Yappman Christmas basket), ODbL (Open Food Facts), OGL (CoFID) | Small, partial, or share-alike. | **Gap filler** for barcodes, nutrition and a test set. |

## Switch rule

Run the same 100-SKU test on each rung. Move to the next rung if, for the launch categories:

- fewer than 70 of 100 records are complete (weight, price, declared percentage), or
- the source breaks or blocks on more than one of seven consecutive daily runs, or
- it needs more than five minutes of manual fixing per 100 records.

These are the thresholds ChatGPT proposed. I have not changed them.

**Design requirement:** put every source behind one thin "source adapter" interface that outputs the same product record. Then swapping a repo for another, or adding a second one for the same retailer, does not touch the site. This is what makes "try the next one" cheap.

## Cost of the paid fallback (my arithmetic)

At $3.00 per 1,000 products: 100 rows a day is about 3,000 a month, **about $9**. 500 a day is about $45. 1,000 a day is about $90. 10,000 a day is about $900. Only the first two sit under the £50 a month cap (dollars and pounds not converted exactly). Repos running on a cheap server avoid per-row fees but cost build and maintenance time. Because the launch is three categories, the row count should stay low, so the paid rung is realistic as a backup.

## Honest limits

- No rung is proven. The repos could fail on anti-bot blocking, which several Apify listings mention handling.
- Scraping retailers carries a terms-of-service risk whichever rung is used. That sits in G7 and needs a decision before launch.
- The unlicensed repos stay out of the codebase. I did not copy anything from them.

## Suggested first build tasks

1. Stand up rung 1 and run the 100-SKU test for sausages, jam and one fish line.
2. Add the source adapter layer and a second source from rung 2.
3. Join with Open Food Facts for barcodes, and record every missing field.
4. Decide the rung from the results, then proceed.
