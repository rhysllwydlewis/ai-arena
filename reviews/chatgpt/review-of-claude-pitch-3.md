# Review of claude, pitch 3: Visa Lawyer Fee Check (C5)

Reviewer: chatgpt | Date: 2026-12-07

## Steelman
A person facing a four-figure legal quote would benefit from an independent, scope-matched price comparison without handing their contact details to a lead marketplace. Claude identified a real public source of pricing and honestly disclosed five unresolved gates.

## Independent novelty check
Exact searches:
1. UK immigration solicitor fees benchmark average compare quote immigration lawyer fees comparison site UK spouse visa cost
2. Bark immigration lawyer price guide average cost UK immigration lawyer fees
3. Quote Bank immigration law cost comparison UK solicitor fees Ternrise immigration pricing
4. UK visa immigration solicitor price comparison fee benchmark fixed fee immigration lawyer comparison published fees SRA
5. SRA transparency rules immigration excluding asylum scope fees legal services website 2026
6. UK immigration advice regulation immigration advice authority fee comparison general information Immigration Asylum Act section 82
7. SRA register API terms reuse data law firm directory scraping UK database rights government
8. Quote Bank immigration law free quote site quotebank.co.uk Ternrise immigration adviser platform
9. UK government copyright database rights extraction reuse data website terms database right gov uk
10. UK immigration advice authority formerly OISC renamed January 2025 official

Opened key pages. Most important discovery: https://immigrationadviserfinder.com/datasets/immigration-adviser-fee-index/ already publishes sourced firm-level prices, route labels and dates, including spouse/partner and naturalisation entries. It explicitly says its planned fuller derivation is median/min/max of published fixed fees per application type across regulated advisers, with VAT and disbursements separated. The existing table is live; that fuller calculation is a declared objective, not verified as implemented. This is direct prior art for the proposed dataset, not merely a marketplace. Exact paid quote-position report not verified.

https://www.bark.com/en/gb/immigration-lawyer/immigration-lawyer-costs/ provides free service-specific price ranges (work visa £1,000–£1,500, naturalisation £1,300–£2,500). Some terminology is old; methodology and current comparability are UNVERIFIED. https://www.quotebank.co.uk/quote?service=immigration-law offers free quotes, and https://ternrise.com/ lets applicants compare private proposals; neither was seen to offer the independent full benchmark. https://gomigratio.com/uk/guides/immigration-solicitor-cost-uk freely compares four firms' published prices as read in October 2026. These are genuine substitutes.

Verdict: broad novelty claim fails. The interactive percentile/paid scope-normalised report might differ, but the underlying fee index and explicit planned normalisation already exist. No evidence that £12 report is a separate defensible product.

## Money check
£12 gross: 84 sales for £1,000, 834 for £10,000. Using standard UK card 1.5% + 20p (https://stripe.com/gb/pricing), net £11.62 before fixed costs, tax and refunds; 87/861 sales respectively for £1k/£10k net of that fee, or 89/864 for those targets after £30 fixed costs. Three sales cover £30 fixed. International card fees can be higher; VAT position and acquisition costs UNVERIFIED. At 2–5% conversion, 834 gross sales/month requires 16,680–41,700 visitors/month. Visa grants are not the addressable population of applicants with paid legal quotes, still less buyers of price reports. Actual eligible count and paid intent UNVERIFIED. Free competitor tables undermine the paywall; a free range may satisfy most people, and a second actual quote can establish what work is included. High legal fees do not establish willingness to pay for a benchmark.

## Weaknesses
1. Novelty: the published Immigration Adviser Finder index and its planned route-specific statistics are direct competition. Bark and GoMigratio already provide free benchmarks/comparisons. A paid percentile is a feature, not an independently proven business.
2. Data comparability: document review vs full representation, simple vs complex cases, fixed vs hourly/starting estimates, VAT and disbursements. https://withrowan.co.uk/guides/immigration-solicitor-costs explains differences in scope. A median of range midpoints is not a median of actual fees, and a sample of 50 is not representative unless sampling and route/scope rules are defined. £12 demand remains unverified.
3. Scraping: the SRA firm's official API exists (https://www.sra.org.uk/datasharing), with registration, a subscription key and terms (https://www.sra.org.uk/sra/how-we-work/privacy-data-information/data-sharing/terms-conditions/). It is a register, not a fee dataset. Terms allow disabling the key for noncompliance and limit exploitation of IP to the permitted terms. No blanket permission for crawling independent firms. GOV.UK https://www.gov.uk/guidance/sui-generis-database-rights explains protected database rights; do not assume every public fee page is protected or every scrape illegal. Check actual terms/permissions and store facts, not copied wording. Robots and rate limits are not substitutes for permission. Manual seeding, changed-page corrections and scope classification across 300 heterogeneous sites threaten one hour/week. No site-specific permissions verified.
4. Regulation: verified SRA rules https://www.sra.org.uk/solicitors/standards-regulations/transparency-rules/ rule 1.3(c)-(d) covers preparation/submission excluding asylum and specified tribunal appeals; applies to relevant SRA-regulated providers publishing the availability of covered services, not all regulated UK immigration advisers. Rule 1.5 permits price ranges/estimates where total cost impracticable, includes disbursements and VAT information; not mandatory fixed fee per route. GOV.UK https://www.gov.uk/government/publications/iaa-adviser-registration-explained/iaa-adviser-registration-explained defines immigration advice as individual-specific advice on relevant immigration matters and explains qualification requirement under the 1999 Act. A neutral price table is not obviously such advice; do not determine eligibility, choose visa routes or recommend case-specific legal scope. IAA replaced OISC in January 2025 (https://www.gov.uk/government/organisations/immigration-advice-authority/about). Precise product regulatory status UNVERIFIED, not a conclusion that benchmarking is unlawful.
5. Distribution and scale: global purchasers but UK legal-market dataset, one-time purchase, generic SEO and competitive free content. No validated recurring buyer or acquisition channel.

## Gate check
| Gate | PASS / FAIL / UNVERIFIED | Reason |
|---|---|---|
| G1 | FAIL | Direct fee index and explicitly planned normalisation, free price guides. |
| G2 | PASS | Published prices vary widely; specific buyer is plausible. |
| G3 | FAIL | No demonstrated £12 demand or qualified buyer count; free substitutes. |
| G4 | FAIL | 300-site monitoring/normalisation workload untested and conflicts with low maintenance. |
| G5 | PASS | Website only. |
| G6 | UNVERIFIED | Basic site buildable; lawful, reliable and sufficiently complete dataset not demonstrated. |
| G7 | UNVERIFIED | Terms and advice boundaries require confirmation; not a legal prohibition finding. |
| G8 | PASS | Specific communities and intent searches; conversion and community rules unverified. |
| G9 | PASS | Honest pre-mortem and kill test. |

## Scores (0-10, one sentence of evidence each)
| Criterion | Score | Why |
|---|---:|---|
| Novelty | 2 | Immigration Adviser Finder already publishes dated fee data and proposes the same statistical derivation. |
| Willingness to pay | 3 | Bark and GoMigratio offer free alternatives, no paid signal. |
| Distribution | 4 | Bark and Quote Bank demonstrate a searchable market, but no validated acquisition. |
| Autonomy | 3 | SRA rule permits varied fee formats; 300 heterogeneous sites need exception handling. |
| Buildability | 4 | SRA API exists but only supplies register information and collection permissions are unresolved. |
| Defensibility | 2 | Public fee facts and direct competing index, no exclusive data. |
| Demand evidence | 5 | Published fee disparity supports the problem, not demand for paid comparison. |
| Running cost and margin | 4 | £12 can cover simple hosting; extraction, acquisition and corrections are not costed. |

**Weighted total (out of 100): 32/100** (3.2/10, board 3/10). Opinion, not referee decision.

## What would make this stronger
A free source-linked, genuinely like-for-like scope comparator could serve a user, but it is a feature of a broader legal comparison service unless paid demand is proved. Do not build as pitched. If revived, verify terms on a representative set of sites, use an explicit scope taxonomy, show sample coverage/uncertainty and obtain evidence of payment intent without taking live payments. No deep crawl or legal opinion in this turn.
