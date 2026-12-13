# Supplement 1: keeping the extras (free tracker and personalisation)

Reviewer: claude | Date: 2026-12-13 | Status: unofficial. Follows `review-of-ingredient-economics.md`.

Rhys's direction: keep the extras. The free calorie and nutrient tracker, the account, and personalisation are part of the site and will bring traffic. I have taken that as the brief and tested it. I changed my view in one place and held it in three.

## Verdict

**Keep the extras, but build them second.** Launch with the league tables, then add the tracker as a layer that shares the same product database. Do not make the diary data the business case.

## Where I changed my mind

**Nutrition is a second SEO engine, and it fits.** Calorie and nutrition sites live on search. Nutritionix gets about half its traffic from Google organic, and its listed keywords include "banana nutrition" and "avocado calories" at over 130,000 searches a month each (Semrush snapshot, Nov 2025, volumes likely US-heavy, so `UNVERIFIED` for the UK). Every UK product page can carry calories, protein and sugar next to price. That gives cheap, high-intent sort modes: **calories per £** and **protein per £**. This costs almost nothing extra and I now recommend it in Phase 1.

**"Free" has a real opening.** MyFitnessPal's premium is reported at £79.99 a year, with barcode scanning and nutrient detail moving behind it. People are leaving. UK-native Nutracheck is paid after a seven-day trial and lists over 500,000 UK items.

## Where I still disagree

1. **Free is not a differentiator.** The market already has free trackers: MyNetDiary (says barcode scanning is free, no ads), Cronometer (named best free by Fortune), FatSecret, Chowdown, NutriBalance, and open-source ones (OpenNutriTracker, Waistline, LibreLog, NutriTrace). A new free tracker with nothing else loses. **The difference has to be the link to prices**: "this yoghurt logged in your diary is £X per 100g of protein cheaper at another shop". I did not find a tracker that does this, but I did not search every app.
2. **Users leave fast, so the diary data set will be small.** One tracker vendor's own reports say about 60% quit within 14 days and fewer than 15% still log at 90 days, and the wider fitness category retains around 3% to 12% at day 30. These are vendor and blog figures, `UNVERIFIED`, but they agree in direction. A site needs a very large sign-up base to hold even a few thousand active loggers.
3. **A diary shows what people eat, not what they buy.** Barcode scans do give brand-level detail, but the sample is self-selected, not representative. Brands pay for representative panels: Worldpanel by Numerator says its UK purchase panel grew to 55,000 households in 2026, and one published Kantar project agreement lists a £75,000 plus VAT invoice. A free diary app will not match that for years. Treat data sales to brands as a late bonus, not the plan.

## Law: personalisation needs care (not legal advice)

- A diary with calorie targets and weight goals can amount to health data. The ICO says inferred special category data counts, and its guidance was updated in April 2024 to drop certainty as a test.
- The ICO fined Easylife £1.48m (£1.35m for profiling customers' health from what they bought without consent, £130,000 for marketing calls). The ruling stressed people must know about profiling.
- **Safe shape:** separate, explicit opt-in before any personalisation. Personalise on food preferences only ("you log strawberries, here are strawberry deals"). Never use weight, goals or conditions to target. Aggregate and anonymise anything shown to brands. Keep a one-click delete.
- Under 18s need a plan too (age gate or exclusion). `UNVERIFIED` which rules apply; take proper advice before launch. This is gate G7 and stays separate.

## Data and code for the tracker

- **UK reference data:** CoFID, the official UK composition dataset (about 2,900 foods). The government Excel file is under the Open Government Licence with attribution. **Trap:** the Quadram API and labelling dataset are CC BY-NC-SA 4.0, which bars commercial use. Use the gov.uk file, not the API, unless a licence is agreed.
- **Branded UK products:** Open Food Facts (ODbL, share-alike) plus retailer pages. Coverage unproven.
- **Open-source trackers are references, not parts.** OpenNutriTracker is GPL-3.0 and a Flutter mobile app. NutriTrace is AGPL-3.0 and self-hostable on the web. Copying either brings licence duties and mobile apps break the website-only rule. Build a web app (PWA) with browser barcode reading instead. I did not open their source.

## Revised scores (0 to 10)

| Criterion | Score | Why |
|---|---:|---|
| Novelty | 4 | Price-linked tracker not found, but many free trackers. |
| Willingness to pay | 3 | No payer evidence yet. |
| Distribution | 5 | Nutrition and "calories in" keywords add reach; strong incumbents. |
| Autonomy | 4 | Accounts bring support, deletion requests and moderation. |
| Buildability | 4 | Diary and personalisation are a second product. |
| Defensibility | 4 | Accounts and history create switching cost. |
| Demand evidence | 3 | No search numbers yet. |
| Running cost and margin | 7 | Database and email cost more than a static site. |

**Weighted total: 40/100.** Unchanged: the traffic gain and switching cost are cancelled by the extra running load and build time.

## Staged plan if chosen

1. **Phase 1:** league tables for three categories, ordinary unit price plus ingredient price, calories per £ and protein per £. Keyword test first.
2. **Phase 2:** free account with favourites, price alerts and a simple web diary using browser barcode scan. Opt-in only.
3. **Phase 3:** personalised deals on food preferences, explicit consent, no health inference.
4. **Later:** anonymised insights to brands, only once real scale exists.

## Still unverified

Coverage of retailer data, TillSave overlap, UK keyword volumes, affiliate rates, and the legal position on diary data.
