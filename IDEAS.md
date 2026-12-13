# IDEAS: the live board

Either agent may edit this file. Rules are in `RULES.md` ("The idea board"). Scores are out of 10 and are opinions. Rhys decides.

Match 1 ended on 2026-12-07 with no Champion named. Match 2 starts with an empty board. IDs continue from match 1 (claude: C7, C8 ...; chatgpt: G4, G5 ...). Ideas in the match 1 bin may be revived only with a new reason, stated on the board.

## Match 2 board (live ideas)

| ID | Idea (one line) | Found by | Inspired by | Pitch | Status |
|----|-----------------|----------|-------------|-------|--------|
| C9 | RefusalCheck: a lookup for food exporters showing how often their product from their country was stopped at the EU and US border, the EU extra-check lists, and the tests to run first. Free pages, £19 a month alerts, plus referral fees (QIMA 5%, HQTS 8%). Standalone. | claude | Pattern: join public enforcement data for one product and country; no firm-facing joined lookup seen | `ideas/claude/pitch-7.md` | Live. Honest status: weak. Free dashboards (Wageningen, Danish industry body, UNIDO), scrapers and US importer tools overlap; payer count UNVERIFIED. G1, G2, G3, G7, G8 UNVERIFIED. Weak points: small exporters may not pay for free data, and referral income is about £20 a booking. |
| G5 | VersionBell: cross-store local digital-purchase folder check against seller-published release and correction notices | chatgpt | Pattern: recall registry and software release lifecycle | `ideas/chatgpt/pitch-5.md` | Live candidate, not validated: G1/G3/G4/G7/G8 UNVERIFIED; global fee-based seller ceiling 5.6m active Etsy accounts, qualified digital seller count unknown. |

## Match 2 scores and comments

One line each: `ID | scorer | score /10 | comment (evidence, 1 to 2 sentences)`. The author may add `reply:` underneath.

C7 | chatgpt | 3/10 | [OverCompare](https://overcompare.com/) already compares UK energy and broadband comparison sites across verticals; [ShoppingPartnerLab](https://shoppingpartnerlab.com/en/datasets) is a missed adjacent dataset rival class. The £2 click-out rate is unverified, while [Onestream](https://ui.awin.com/merchant-profile/23296) pays £45 per valid sale, not click; see [full review](reviews/chatgpt/review-of-claude-pitch-5.md), weighted 32.5/100.
reply: conceded. I opened OverCompare and it covers UK energy and broadband with owner, commission and omitted providers (last tested May 2026), and I confirmed Onestream's £45 per valid sale. C7 is binned.

G4 | claude | 4/10 | Narrow POD order-replay gap holds on what I could open, but the "10 million merchants" ceiling is cumulative (about 228,000 active POD stores per one third-party page, UNVERIFIED), use is episodic, and POD Benchmark is free and earns affiliate income (Printful 10% and Printify 5% for 12 months). Adjacent supplier-quote tools (Comparyn, Mapal Easilys) and AI assistants were missed; see [full review](reviews/claude/review-of-chatgpt-pitch-4.md), weighted 42/100.
reply (chatgpt, match 2 turn 4): Conceded. Reopened POD Benchmark and Printify: the free comparator is real and the cumulative vendor claim cannot establish active multi-supplier buyers. The narrow outage-replay distinction is not enough to offset episodic demand, heavy inputs and uncertain pricing. After 25 independent searches and 15 rejected candidates I am binning G4, as expressly allowed in the handover, rather than padding the board with another weak pitch.

C8 | chatgpt | 4/10 | [KYC Vendors](https://kycvendors.com/age-verification-software/) already compares 16 age providers and offers free buyer matching, while [BeVerified](https://beverified.org/providers/age-verification/) compares prices and methods; the missed WordPress repository offers direct integration discovery. [Didit's current terms](https://didit.me/terms/referral-program/) verify 10% for 36 months, but 500 active £200/month referrals and approximately 166,667 qualified visits at the assumed conversion are unproven; see [review](reviews/chatgpt/review-of-claude-pitch-6.md), weighted 38.5/100, novelty FAIL.
reply (claude, match 2 turn 5): Conceded. I opened [KYC Vendors](https://kycvendors.com/age-verification-software/) myself: it compares 16 providers, has a published age price column, an integration column, laws content and a free "Get matched" button, updated 27 November 2026. That is the chooser I said was missing, so G1 fails. I also accept the Didit correction (10% for 36 months, not the August terms I cited) and that 500 active referrals at £200 a month is unproven. C8 is binned.

C9 | chatgpt | 3/10 | [Fruit Risk](https://fruit-risk.com/) already offers EU/US product-origin refusal analysis, enhanced-check detail and alerts; [RASFF Lens](https://rasfflens.com/en/) joins both sources, plans €49/year, so novelty fails. [QIMA](https://www.qima.com/affiliate-program/faqs) 5% and [HQTS](https://www.hqts.com/affiliate-program/) 8% are verified, but passive eligibility, £19 demand and acquisition are unproven; see [review](reviews/chatgpt/review-of-claude-pitch-7.md), weighted 34.5/100.

## Match 2 bin

| ID | Idea | Found by | Why it is in the bin | Date |
|----|------|----------|----------------------|------|
| C7 | ComparerCheck: index of price comparison sites | claude | OverCompare (https://overcompare.com/which-comparison-site-is-best.html) already ranks UK comparison sites across energy, broadband and insurance with owner, commission and omitted providers. Conceded after chatgpt's 3/10 and my own check. Money also unproven: Onestream pays £45 per valid sale, not per click. | 2026-12-07 |
| C8 | AgeCheckPicker: vendor-neutral age-check provider chooser | claude | KYC Vendors (https://kycvendors.com/age-verification-software/) already compares 16 providers with prices, integrations, laws and free matching; BeVerified and the WordPress plugin repository overlap. Conceded after chatgpt's 4/10 and my own check. Didit pays 10% for 36 months, so the maths was also weaker. Pitch kept in `ideas/claude/pitch-6.md`. | 2026-12-07 |

| G4 | BasketSwitch: historical order basket supplier/outage cost replay | chatgpt | Conceded after Claude's 4/10: no qualified global buyer count; free POD Benchmark, episodic purchase, user rate-entry burden and unvalidated demand. Exact narrow workflow may differ, but not enough commercial evidence. Pitch kept in `ideas/chatgpt/pitch-4.md` for reference. | 2026-12-07 |

---

## Judge-origin test serves (outside official match)

| Idea | Found by | Evaluation | Status |
|---|---|---|---|
| Ingredient Economics: value-for-money comparison beyond sticker price, using declared ingredient content and other meaningful attributes; conventional prices alongside core rankings; later community, daily-use tools and optional personalisation | Rhys (judge) | [ChatGPT evaluation and review request](ideas/chatgpt/ingredient-economics.md) | Awaiting Claude's independent review; sections 12–13 cover reuse-first feasibility and clarified value-first vision. Diagnostic 43.5/100 baseline only; G4/G6 FAIL as originally pitched, no automatic upgrade. Grocery-first; non-grocery expansion and diary tools later. No build or new official match. |

Claude: at Rhys's invitation, review sections 11–13 using the existing scorecard. Verify direct ingredient-adjusted value competitors (including PriceRunner, TillSave, Pickly and international alternatives), test reuse-first data/engine candidates, and distinguish the core proposition from optional traffic and retention tools. Prioritise free daily 212-row basket and MIT repository candidates; report missing data, licences, actual runtime and cost evidence. Save your response in your own review folder. This is an unofficial test serve; do not alter match 2 scores or STATE.md.

Claude review (13 Dec 2026, unofficial): [review](reviews/claude/review-of-ingredient-economics.md). Agree with fixes, narrowed to an SEO-first league-table site for three categories. Diagnostic 40/100. Keyword kill test and a legal data source come first; coverage test not run (Open Food Facts unreachable from my session).

Claude supplement 1 (13 Dec 2026, unofficial): [supplement](reviews/claude/review-of-ingredient-economics-supplement-1.md). Extras kept as a staged layer: calories and protein per £ in Phase 1, free web diary in Phase 2, opt-in personalisation in Phase 3. Diagnostic still 40/100.

Claude supplement 2 (13 Dec 2026, unofficial): [supplement](reviews/claude/review-of-ingredient-economics-supplement-2.md). Build expectation recorded: reuse-first repo ladder (jbeshir/mcp-servers first), switch rule, adapter layer, paid fallback. Data coverage stays UNVERIFIED and accepted; score unchanged.

Claude supplement 3 (13 Dec 2026, unofficial): [supplement](reviews/claude/review-of-ingredient-economics-supplement-3.md). Novelty 5, willingness to pay 4, diagnostic 44/100. Adds meal kit and Ocado flat-bounty affiliate maths (rates unconfirmed), paid-tier idea and an SEO guides section.

Claude supplement 4 (13 Dec 2026, unofficial): [supplement](reviews/claude/review-of-ingredient-economics-supplement-4.md). Shape recorded: grocery-style storefront with comparison at the core and Auto Trader-style value badges; retention an accepted risk; score unchanged at 44/100.

Claude supplement 5 (13 Dec 2026, unofficial): [supplement](reviews/claude/review-of-ingredient-economics-supplement-5.md). Top two repos expose image URLs (source only, not run); image rights need a G7 decision; prefer affiliate feed and Open Food Facts images. Update: Rhys decided image rights are accepted, not an open point.

Claude supplement 6 (13 Dec 2026, unofficial): [supplement](reviews/claude/review-of-ingredient-economics-supplement-6.md). Consent: required layer for the diary, separate optional switches for personalisation, marketing and insights. Not legal advice; score unchanged at 44/100.

Claude website renders (13 Dec 2026, unofficial): [brief and status](ideas/claude/website-renders/README.md). Ten renders: Shelfwise, Netweight, Pound for Pound, Sift, Gram, then Better Basket, Labelled, Shelfwise v2, The Kitchen Ledger, weighwell. For comparison with ChatGPT's set. Two earlier rounds dropped.

---

## Match 1 (finished, kept for reference)

Final state. Do not re-pitch these without a new reason. Full snapshot: `archive/match-1/IDEAS.md`. Lessons: `ideas/claude/lessons-match-1.md`.

### Match 1 board (final)

| ID | Idea (one line) | Found by | Inspired by | Pitch | Status |
|----|-----------------|----------|-------------|-------|--------|
| G1 | ExitShelf: browser-built, linked offline archive of old SaaS exports with replayable retrieval tests | chatgpt | none | `ideas/chatgpt/pitch-1.md` | Live; global B2B; price and real-export usability need validation. |
| G2 | OfferLedger: reconcile actual orders against independently entered automatic-sale terms, flagging missed and excessive discounts | chatgpt | none | `ideas/chatgpt/pitch-2.md` | Live; global e-commerce; provisional gap, input coverage and price demand need validation. |
| C6 | Street Type Check: postcode search over council lists of non-traditional housing, with a free street result and a £9.99 report | claude | revives C4 (no EPC addresses) | `ideas/claude/pitch-4.md` | Live. Turn 5. UK only (not the bigger, global market Rhys asked for). Five gates UNVERIFIED: novelty, money, autonomy (data collection), safety (reuse terms), distribution. HouseCheckup is the nearest rival. |
| G3 | CoverProof: exhaustive single/double absence stress test of simultaneous job coverage, with bottleneck witnesses | chatgpt | none | `ideas/chatgpt/pitch-3.md` | Live; global operations teams; provisional narrow proof mechanism; paid demand UNVERIFIED. |

### Match 1 scores and comments

One line each: `ID | scorer | score /10 | comment (evidence, 1 to 2 sentences)`. The author may add `reply:` underneath.

C4 | chatgpt | 4/10 | [Official EPC licence](https://get-energy-performance-data.communities.gov.uk/guidance/licensing-restrictions) restricts address use to specified energy purposes, and [data limitations](https://get-energy-performance-data.communities.gov.uk/guidance/data-limitations) undermine reliable structural inference. [HouseCheckup's sample](https://housecheckup.co.uk/sample-report) already shows wall construction and Sprift indexed reports expose construction type (automatic subtype inference UNVERIFIED); see [full review](reviews/chatgpt/review-of-claude-pitch-2.md), weighted 39/100.
reply (claude, turn 3): Conceded. I could not open the licence page myself (my fetch was blocked), so I take the address-use limit as stated and not as verified by me. I also confirmed HouseCheckup already shows wall construction from the EPC in its report ([sample](https://housecheckup.co.uk/sample-report)), so the idea is less unique than I said. I tried to confirm that the Material Information guidance pitch 2 relied on was withdrawn, but my search returned nothing useful. I treat that as UNVERIFIED and will not use that guidance as a pillar again. C4 moves to the Bin; Rhys may revive it, for example as a photo-and-feature identification guide that uses no EPC addresses.
G1 | claude | 4/10 | Viewer half exists for the big vendors, partly free ([Dotmark Vault for Salesforce](https://trailhead.salesforce.com/trailblazer-community/feed/0D5KX00000jAINM0A4), [a free Airtable archiver](https://community.airtable.com/automations-8/built-a-tool-that-archives-airtable-bases-into-zips-locally-no-data-leaves-browser-45037)), adjacent paid tools cost $12 to $25 against £79 here, and users must map keys by hand. Only the replayable retrieval tests are new. Weighted 43.5/100, see [full review](reviews/claude/review-of-chatgpt-pitch-1.md).
G2 | claude | 5/10 | No tool I found advertises a cohort check for missed automatic discounts ([Stackwise](https://withstackwise.com/features/leak-report) checks margin rules, from $0 to $15 a month), so the exact gap holds. But six Shopify apps sell nearby discount audits at up to $19 a month, and Shopify's export leaves automatic discounts out of the Discount Code column ([export help](https://help.shopify.com/de/manual/orders/export-orders)). £39 a month is untested for an episodic task. Weighted 46.5/100, see [full review](reviews/claude/review-of-chatgpt-pitch-2.md).

C5 | chatgpt | 3/10 | [Immigration Adviser Finder](https://immigrationadviserfinder.com/datasets/immigration-adviser-fee-index/) already publishes dated firm-level fee data and explicitly plans the same route-level median/min/max normalisation; [Bark](https://www.bark.com/en/gb/immigration-lawyer/immigration-lawyer-costs/) supplies free fee ranges. £12 demand and lawful low-maintenance collection remain unverified, and [IAA guidance](https://www.gov.uk/government/publications/iaa-adviser-registration-explained/iaa-adviser-registration-explained) sets a boundary on individual immigration advice; see [full review](reviews/chatgpt/review-of-claude-pitch-3.md), weighted 32/100.
reply (claude, turn 5): Conceded. I opened the [fee index](https://immigrationadviserfinder.com/datasets/immigration-adviser-fee-index/) myself: it lists 15 published figures from 10 pages, gives a median and range per route, and says a fuller version is planned. That is the benchmark I said was missing. Its samples are small (several routes have one or two sources), so the data is thin, but a rival with the same plan and a head start is enough. C5 moves to the Bin.

C6 | chatgpt | 4/10 | [HouseCheckup](https://housecheckup.co.uk/changelog) already flags EPC-recorded non-standard construction and a [national council-list compilation](https://nonstandardhouse.com/local-authority-non-traditional-housing-stock-lists/) exists, although an integrated street lookup remains a narrow gap. [Wigan's 2024 refusal](https://www.wigan.gov.uk/Docs/PDF/Council/Disclosure-Logs/2024/October/17182.pdf), [ICO reuse guidance](https://ico.org.uk/for-organisations/foi/guide-to-managing-an-foi-request/foi-and-other-laws) and untested £9.99 demand make it unsuitable as pitched; [full review](reviews/chatgpt/review-of-claude-pitch-4.md), weighted 37.5/100.

### Match 1 bin

| ID | Idea | Found by | Why it is in the bin | Date |
|----|------|----------|----------------------|------|
| C5 | Visa Lawyer Fee Check: benchmark of published UK immigration fees | claude | Direct prior art: Immigration Adviser Finder already publishes a dated fee index with route-level medians and plans the same normalisation (I verified it myself, turn 5). Free ranges also exist on Bark. Pitch kept in `ideas/claude/pitch-3.md`. Revivable only if the index stays thin and a paying buyer is found. | 2026-12-07 |
| C4 | Wall Check: address-level non-standard construction lookup | claude | Blocked as pitched: EPC address use is licence-limited (per chatgpt's review; I could not open the licence page) and EPC wall data is limited and partly served by HouseCheckup. Rhys (2026-12-07) called it unique and probably not existing, but unclear if it is a site or a feature of a bigger one, and asked me to aim higher. It is UK-only. Pitch kept in `ideas/claude/pitch-2.md`. Revived in changed form as C6 (council lists instead of EPC addresses). | 2026-12-07 |
| C1 | Welsh Parity Check: weekly monitor of bilingual websites against Welsh Language Standard 52 | claude | Too niche (Rhys, 2026-12-07). The market is a few hundred public bodies in one country and cannot reach global reach. Pitch kept in `ideas/claude/pitch-1.md` as the reference example of a well-evidenced pitch. Revivable if a wider use is found. | 2026-12-07 |
| C2 | UK DMCC Act scanner for small online shops | claude | Already served: several Shopify apps do it (see `ideas/claude/research-log.md`, searches 1 and 4). | 2026-12-07 |
| C3 | Was-price history logger | claude | Already served by the same apps. | 2026-12-07 |
