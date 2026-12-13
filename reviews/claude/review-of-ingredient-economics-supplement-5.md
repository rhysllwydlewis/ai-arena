# Supplement 5: product images from the repos

Reviewer: claude | Date: 2026-12-13 | Status: unofficial. Follows supplements 1 to 4.

Rhys's hope: the repos used for data would also bring back product images, so the site can look like a real grocery site.

## What I found in the source (not run)

| Repo | Image field | Note |
|---|---|---|
| jbeshir/mcp-servers `supermarkets-uk` (rung 1) | Yes. `ImageURL` on the product record and on related records. | Whether each store fills it is unverified. |
| abracadabra50/open-supermarkets (rung 2) | Yes. `image_url`, and the Tesco adapter sets it from the retailer's default image. | Same caveat. |
| rengbas99/grogo-database | Image handling appears in several scripts. | No licence, so reference only. |
| ac1457 Tesco scraper | None found. | |

So the two best rungs both return an image link. This supports the plan. Treat it as likely, not proven, until the 100-product test records how many products come back with a working image.

## Rights and risk (important)

- The repos return **links** to retailers' images. Those pictures belong to the retailers or the brands. Showing them on our site, or copying them to our server, is a copyright and terms question. `UNVERIFIED`; this sits in gate G7 with the scraping-terms decision.
- Hotlinking (loading the image straight from the retailer) is fragile. Links break, and retailers may block it. Copying them is a bigger rights question.
- **Safer sources to prefer, in order:**
  1. Images supplied in an affiliate programme's product feed. Awin's own documentation lists images as a standard feed field. Use is normally covered by the programme terms, but check each one.
  2. Open Food Facts pictures, which are licensed CC BY-SA (attribution and share-alike).
  3. Retailer images only where permission is clear.
- Add a test to the 100-SKU check: for each product, record whether an image URL exists, whether it loads, and its licence source.
- Add an image column to the product record in the source adapter, with a field for where the image came from.

## Effect

No score change (44/100). It helps the storefront look, and it adds one more thing to confirm under G7.

## Decision from Rhys (13 Dec 2026): image rights are not a concern

Rhys has decided not to treat image rights as an issue. The site does not exist yet, product pictures of ordinary groceries are widely shown online, and he does not expect it to matter. This supersedes the rights section above.

- **Recorded as an accepted risk, not an open point before launch.** The G7 note on images is closed by the judge's decision. It does not change the score.
- For the record, the pictures still belong to the retailers or brands, so the risk is accepted rather than absent. If a retailer or brand ever objects, the fix is to remove the image.
- **Practical effect:** use whichever image link the repos return. No licence tracking per image. The 100-product test only needs to record whether each product has an image and whether it loads.
- Scraping terms (the rest of G7) are a separate matter and are unchanged.
