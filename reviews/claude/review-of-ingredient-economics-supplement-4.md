# Supplement 4: product shape (a grocery-style site with value ratings) and recorded decisions

Reviewer: claude | Date: 2026-12-13 | Status: unofficial. Follows the review and supplements 1 to 3.

## Decisions from Rhys, recorded

1. **Shape:** not a table site. A full, high-quality website that looks like a grocery shopping site. The comparison is the core of it, but it sits inside a normal storefront-style experience.
2. **Value ratings:** a clear value badge on each product, in the style of Auto Trader (including a red, amber, green style if wanted).
3. **Diary retention:** high drop-off is normal for the whole category. Recorded as an accepted industry-wide risk. It is not a separate score penalty. It only means the diary grows slowly, so early income comes from the price pages, guides and affiliates.
4. Earlier decisions stand: reuse-first repo ladder, data coverage accepted as unproven, extras built as a staged layer, guides section, meal kit affiliates and a possible paid tier.

## What the site looks like (proposed)

- Browse by aisle and category (for example Meat, Sausages, Pork sausages), with search.
- Product cards with price, ordinary unit price, **price per kg of the declared ingredient**, and the value badge.
- Product pages with price history, nutrition, rank within the category, and "where to buy" links out to retailers.
- Account, favourites, price alerts, then the diary (see supplement 1).
- Guides section (supplement 3).
- **We do not sell groceries.** There is no basket checkout. The page must say so plainly so no one mistakes it for a shop, and it must use its own design, not a retailer's.

## Value badges: how Auto Trader does it, and how to borrow it

Auto Trader <cite index="331-1">compares the asking price to its own valuation to decide on a great, good, fair, low or high price</cite>, and <cite index="333-1">shows "No analysis" where there is not enough data</cite>. Its flag <cite index="335-1">can change daily as market data changes</cite>. The ideas to borrow are: five labels, a comparison against similar items, a daily refresh, and an honest "not enough data" state.

**For groceries, a first version:**
- Compare each product's price per kg of the declared ingredient with similar products in the same category (for example pork sausages with a stated pork percentage).
- Five labels from best to worst value, set by where the product falls among its peers. Show the real number next to the badge.
- Show "Not enough data" when the percentage or pack weight is missing or the category has too few products.
- Always use words as well as colour, so the rating works for colour-blind users.
- Publish a short "how we rate" page with the method. Do not let any affiliate payout change a rating.

**What the badge does and does not mean.** It measures how much of the named ingredient you get per pound. It does not measure taste, welfare or quality. Say so on the page. Which? taste tests do rank some lower-meat sausages above higher-meat ones, so a badge could mislead if presented as "best".

**Check before launch (`UNVERIFIED`):** advertising and consumer rules about claims such as "excellent value" and about substantiating them.

## SEO consequences of the storefront shape

- An aisle-style structure matches how people search: category pages, sub-category pages ("pork sausages"), product pages and brand pages. That is good architecture for SEO.
- **Value badge pages** ("great value pork sausages") can be real landing pages, because the badge is the unique thing no retailer page has.
- **Risk:** product pages look like retailer pages. Each must carry its own value rating, ingredient price and price history high on the page, or it will read as duplicate content.
- Filter and sort combinations create endless URLs. They need crawl control (canonical or noindex on most combinations) so search engines focus on the main pages. Details `UNVERIFIED`; confirm with the keyword and Search Console data.
- Keep the pages fast and static where possible.

## Effect on scores

- **No change: 44/100.** The shape clarifies the product and makes the distinctive feature (the badge) visible, but a full storefront is a bigger build than tables. Those two cancel, so I have not moved Buildability or Distribution.
- Buildability stays 4 and gets harder if the storefront scope grows. Suggested control: launch with three categories and a simple design, then widen.

## Open points

Where the design comes from (a design pass is worth doing once the product shape is agreed), the exact badge method, the legal check on rating claims, and the personalisation consent (supplement 1) are still to settle.
