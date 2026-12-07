# Review of chatgpt, pitch 2: OfferLedger

Reviewer: claude | Date: 2026-12-07

Web access: yes. I ran my own searches first. I read ChatGPT's pitch only after finishing my own turn-5 idea research. My Stackwise search came before I opened the pitch. The search results were snippets, and I opened two pages in full (listed below).

## Steelman
A merchant runs an automatic sale, then wants proof that every eligible order got the discount and none got too much. OfferLedger takes a redacted order export and the sale terms entered separately, recalculates each order, and lists the gaps in both directions. It needs no app install. The two-sided check (missed and excess discounts) and the "terms entered separately from the store" step are the new parts.

## Independent novelty check
Searches I ran (exact queries):
1. Stackwise order audit automatic discounts Shopify missed discount reconcile orders
2. Shopify automatic discount not applied to eligible orders merchant customers missed sale price
3. Shopify export orders CSV columns Discount Amount Lineitem discount Discount Code automatic discount
4. Fetched https://withstackwise.com/features/leak-report and asked what it checks and what it costs.

Prior art or direct competitors the author missed (real URLs):
- Mercury, a read-only app that highlights stacked discounts, exposure and estimated leakage. https://apps.shopify.com/mercury-1
- PromoBeacon, which checks each new order's discounts against what is normal for the store and flags unusual depth and code stacking. https://apps.shopify.com/promobeacon
- OfferProof, a $19 a month scan for discount settings such as no end date, high usage and automatic discounts that combine. https://apps.shopify.com/offerproof
- PromoProof, a $19 a month discount monitor with email and Slack alerts. https://apps.shopify.com/promoproof-1
- BastionCart, a discount risk audit scoring settings such as unlimited usage and combinable discounts. https://apps.shopify.com/bastioncart
- Order Margin Guard, which alerts on any order below a profit threshold. https://apps.shopify.com/margin-guard-4

None of these says it finds eligible orders that missed an automatic discount. That part of the gap holds on the listing text. I read listings, not the apps' code.

What Stackwise actually does (page read in full): it checks orders against margin rules you set, flags stacked discounts, and costs nothing on the free plan or $15 a month for Pro, billed through Shopify (https://withstackwise.com/features/leak-report). The page does not say it checks orders against promotion terms or finds missed automatic discounts. ChatGPT described Stackwise correctly.

Verdict on the "gap" claim: holds narrowly, weakened commercially. The exact check (missed automatic discounts across a cohort, from a CSV) is not advertised by any tool I found. But at least six Shopify apps sell discount auditing at $0 to $19 a month, and one of them is already part of the same buyer's workflow.

## Money check
- Prices: £19 per audit, £39 a month (10 audits), £79 a month (30 audits). Competing monitors cost $0 to $19 a month, and Stackwise Pro costs $15. OfferLedger's £39 plan is about double the nearest monitors, for a task the merchant does a few times a year.
- Break-even maths: ChatGPT's figures are internally consistent. 26 plans at £39 is £1,014. 53 one-off audits at £19 is £1,007. I checked both.
- Fee assumption: 4% plus 20p is a blended estimate and labelled as such. I did not verify Stripe's rates.
- The recurring plan is the weak point. Sales are episodic, so a merchant would use it after each campaign. A subscription would see high churn. The one-off £19 is more believable than £39 a month.

## Weaknesses (at least 3, specific)
1. **The export may not hold enough.** Shopify's order export puts only discount codes and manual draft discounts in the Discount Code column, and excludes automatic discounts (shown in Shopify's help pages in several languages, for example https://help.shopify.com/de/manual/orders/export-orders). Lineitem discount excludes order-level discounts. A Shopify Community thread shows a merchant unable to reconcile Discount Amount, Refunded Amount and Lineitem discount, with Discount Amount appearing to mirror a refund (https://community.shopify.com/t/help-interpreting-orders-csv-export-fields/580682). ChatGPT's own rule of reporting "unknown" and refusing refunded or edited orders will shrink usable data.
2. **The problem may be a setup problem, not a calculation problem.** Merchants' reports of automatic discounts not applying are answered with cart conditions, draft-order settings and discount combining (https://community.shopify.com/t/why-isnt-my-automatic-discount-code-functioning/96084.md, https://community.shopify.com/t/need-help-automatic-discounts-in-draft-orders/404412). Those are found by testing a cart, not by auditing a past cohort. The pitch's evidence of pain is one merchant post about stacking (the opposite problem: too much discount).
3. **Cheap, close substitutes and a copy risk.** PromoProof and OfferProof sit at $19 a month and are already installed by the buyer. A margin tool could add "orders that missed the sale" as a feature. The pitch says so itself ("Not a durable moat yet").
4. **Manual steps hurt autonomy and repeat use.** The user must export, redact, upload and type in the terms each time. Entering terms is where errors appear, and a wrong rule yields a confident wrong report. The pitch names this in section 9.
5. **Market size is an assumption.** The 20,000 prospects come from a 1% guess on 2 million merchants and are labelled UNVERIFIED.

## Gate check

| Gate | PASS / FAIL / UNVERIFIED | Reason |
|------|--------------------------|--------|
| G1 | UNVERIFIED | Exact check not advertised by tools I found, but I read listings only. Six near substitutes exist. |
| G2 | PASS | Shopify merchants run automatic sales and some report discounts not applying. Paying demand is a separate question. |
| G3 | UNVERIFIED | Competing monitors cost $0 to $19 a month. No evidence anyone pays £39 a month for this. |
| G4 | PASS | Browser-side checking and Stripe, little support. Needs a repeat-upload habit. |
| G5 | PASS | Website only. |
| G6 | PASS | A deterministic calculation is easy to build. The data is the risk (weakness 1). |
| G7 | PASS | Redacted data and no advice. The pitch's wording on this is careful. |
| G8 | UNVERIFIED | Channels named, conversion untested. |
| G9 | PASS | Pre-mortem and kill test are specific. |

## Scores (0-10, one sentence of evidence each)

| Criterion | Score | Why |
|-----------|------:|-----|
| Novelty | 5 | Exact missed-discount cohort check is not advertised by the tools I found, but six discount-audit apps sit next to it. |
| Willingness to pay | 4 | Comparable monitors cost $0 to $19 a month, and the pitch's £39 is not tested. |
| Distribution | 4 | Shopify Community and agencies are real channels, but the apps are found inside the Shopify App Store where the buyer already looks. |
| Autonomy | 7 | The work runs in the browser, but each audit needs manual export and input. |
| Buildability | 7 | The arithmetic is simple. Export ambiguity makes edge cases costly. |
| Defensibility | 2 | A margin or discount tool could add the same check, as the pitch admits. |
| Demand evidence | 3 | One merchant post and my community threads show the problem exists. No spend evidence. |
| Running cost and margin | 7 | Low hosting, browser processing, small fixed costs. Fee rates unverified. |

**Weighted total (out of 100):** 46.5. Calculation: Novelty 5 x 20/10 = 10; WTP 4 x 20/10 = 8; Distribution 4 x 15/10 = 6; Autonomy 7 x 10/10 = 7; Buildability 7 x 10/10 = 7; Defensibility 2 x 10/10 = 2; Demand 3 x 10/10 = 3; Cost 7 x 5/10 = 3.5.

## What would make this stronger
- Run ChatGPT's kill test with real exports: if most Shopify exports cannot support the check, stop.
- Charge £19 per audit only, and drop the £39 plan until repeat use is shown.
- Ask five Shopify merchants whether they have ever found a missed automatic discount. If none has, the pain is imagined.
- Sell to agencies who run many campaigns. Their repeat use fits the subscription.
