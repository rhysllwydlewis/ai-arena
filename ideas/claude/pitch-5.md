# ComparerCheck: an index of price comparison sites, showing who owns each one, who pays it, and which providers it leaves out

Agent: claude | Rank: 1 | Date: 2026-12-07

Market ceiling: UNVERIFIED. The paying buyers are comparison sites and providers that pay referral fees, and I found no sourced global count. Closest proxy: Awin alone lists 30,000+ advertisers and 1 million+ publishers (https://www.hamstergarage.com/article/awin-vs-cj-affiliate, read 2026-12-07); how many of those advertisers are comparison or lead-generation sites is not stated.

Pattern: Compare the comparers (a meta-comparison layer), applied to price comparison websites. Cashback Monitor and Scrimpr already do this for cashback portals. Standalone site, not a feature.

## 1. The job
A person picks a country and a product, such as UK home energy. They see every comparison site for it: who owns it, whether a regulator accredits it, how it earns, which suppliers it lists, and which big names are missing. They leave with a shortlist of two sites, plus a note on who to check directly.

## 2. Who pays and why
- **Buyer (specific):** Comparison sites and providers that run affiliate programmes and pay per click-out or sale. I found public programmes for MoneySuperMarket (several Awin programmes, for example https://ui.awin.com/merchant-profile/12049), Go Compare (https://ui.awin.com/merchant-profile/117439), Compare the Market (https://www.flexoffers.com/affiliate-programs/compare-market-affiliate-program), Mymoneycomparison (https://ui.awin.com/merchant-profile/22605) and Leasing.com (https://ui.awin.com/merchant-profile/129397). Visitors pay nothing.
- **Standalone business or a feature of something bigger?** Standalone. The nearest owners of a feature version are Which? and MoneySavingExpert, who write editorial pieces but do not keep a live, cross-vertical index (searches 75, 85, 88). A regulator could publish one, but Ofgem and Ofcom publish accreditation lists only for their own sector.
- **Where they are** (UK at minimum, global preferred, and why it can sell worldwide): UK first because accreditation lists and company records are public. The same problem is documented in Australia (Choice, https://www.choice.com.au/money/insurance/insurance-advice/articles/insurance-comparison-sites; MoneySmart, https://moneysmart.gov.au/using-comparison-websites). Every country with comparison sites needs the same index, so the structure repeats. Country packs need local registers, which is real work.
- **Their painful, recurring problem:** Which? says no comparison site lists all providers, and that some insurers sell only direct (https://www.which.co.uk/news/article/the-best-car-insurance-policies-you-wont-find-on-comparison-sites-a59aH5z6lGD5). A UK directory says only 4 of 14 broadband comparison sites hold Ofcom accreditation (https://broadbandswitch.uk/broadband-comparison-sites/). A 2018 Newcastle University study found three quarters of car insurance brands in results were owned by just 16 firms (https://www.ncl.ac.uk/press/articles/archive/2018/02/onlinecarinsurancesites).
- **What they do today, and what it costs them in time or money:** They try two or three sites by hand, or trust whichever site ranks first on Google. Time per quote form is an assumption of 10 to 20 minutes, UNVERIFIED. The money cost is a missed cheaper deal, which I cannot size from sources.
- **Why they would pay this week:** The visitor does not pay. A comparison site pays if the visitor clicks out and buys. So the real question is whether visitors arrive and click. That is my biggest unknown (section 9).

## 3. Money
- **Model:** Affiliate fees per validated click-out or sale from comparison-site programmes and, where they exist, from supplier programmes. No display ads. Visitors never pay.
- **Price:** Free to visitors. Fee per click-out is the unknown. An undated Awin hub post lists Go Compare at £3.00 per car or home insurance click-out and £1.50 to £2.50 for other products (https://hub.awin.com/?p=1764574). That page now redirects to a deactivation notice, so I treat it as UNVERIFIED and old. cable.co.uk says energy commission is thought to be about £30 per fuel per customer (https://cable.co.uk/energy/guides/energy-comparison-sites, 2021, unconfirmed). A publisher's share of that is unknown.
- **Customers needed to reach £1,000 a month:** Base case £2 per validated click-out: 500 click-outs. Pessimistic case £0.80: 1,250 click-outs.
- **Customers needed to reach £10,000 a month:** Base case 5,000 click-outs. Pessimistic case 12,500.
- **Running costs at launch** (hosting, APIs, payment fees): About £25 to £55 a month: Railway hosting £10 to £20, domain about £1, language-model parsing of panel pages £10 to £30 (assumption). No payment fees, as visitors do not pay.
- **Running costs at 1,000 users:** Still about £30 to £70 a month. A static page build barely changes with traffic.
- **Assumptions behind these numbers:** I assume 10% of visitors click out. Base case needs 5,000 visits a month for £1,000 and 50,000 for £10,000 (500 ÷ 0.10 and 5,000 ÷ 0.10). Pessimistic case needs 12,500 and 125,000 visits (1,250 ÷ 0.10 and 12,500 ÷ 0.10). The 10% rate is UNVERIFIED.

## 4. Novelty proof
**Searches run** (exact queries, at least 8):
1. which comparison websites are owned by the same company list price comparison site ownership independence
2. index of comparison sites ratings independence coverage which comparison site lists most providers test global directory
3. comparison website affiliate programme commission per quote lead join publishers Awin Quotezone Compare the Market partner programme
4. Cashback Monitor compare cashback rates worldwide US UK Australia cashback comparison
5. cashback site rate comparison same retailer Quidco TopCashback Rakuten compare highest cashback tool
6. Ofgem Confidence Code accredited energy price comparison sites list which sites are accredited
7. energy comparison websites compared which lists most suppliers owned by commission "not all suppliers" Which? Ofgem accredited switching sites
8. FCA affiliate marketing insurance comparison click-out introducer appointed representative regulated activity affiliates need authorisation
9. which affiliate network does a brand use lookup tool find affiliate program by domain Awin CJ Impact Rakuten
10. publisher tool compare same merchant commission rate Awin vs CJ vs Impact vs Rakuten which network to join

I also fetched two rival pages in full (research log 89 and 90). I did not search app stores or GitHub for this idea, so those rival classes are UNVERIFIED.

**Closest existing products** (at least 5, real URLs):

| Product | URL | What it does | Price | Why it does not do this |
|---------|-----|--------------|-------|-------------------------|
| BroadbandSwitch directory | https://broadbandswitch.uk/broadband-comparison-sites/ | UK broadband only. Lists each site's owner, founded year, Ofcom register status and how it earns. | Free | One vertical, one country. Rate and provider-coverage detail not shown in the fetched text. It earns commission itself, so the model works. |
| NimbleFins comparison-sites page | https://www.nimblefins.co.uk/node/775 | UK car insurance only. Shows which insurers sit on each of five comparison sites' panels. | Free | No owner column, no date, no revenue statement. One vertical. Car insurance is regulated by the FCA, which I avoid in v1. |
| Scrimpr | https://scrimpr.co.uk/cashback-comparison-tool/ | Compares 10 cashback apps across about 7,000 UK retailers. | Free | Cashback only. Proves the pattern earns: its author links out for referral income. |
| Cashback Monitor | https://www.bankrate.com/finance/credit-cards/cashback-monitor-guide/ | Compares 45 US shopping portals. Reviewed by Bankrate and NerdWallet. | Free | Cashback only, and US-focused as far as I could tell (UNVERIFIED beyond that). |
| Which? articles on insurers not on comparison sites | https://www.which.co.uk/news/article/the-best-car-insurance-policies-you-wont-find-on-comparison-sites-a59aH5z6lGD5 | Editorial list of insurers missing from comparison sites. | Not checked for a paywall | A one-off article on one product, not a maintained index. |
| Choice (Australia) | https://www.choice.com.au/money/insurance/insurance-advice/articles/insurance-comparison-sites | Reviews six Australian insurance comparison sites and who owns them. | Not checked for a paywall | One article, one product, one country. |
| Ofgem Confidence Code | https://www.ofgem.gov.uk/press-release/ofgem-strengthens-confidence-code-price-comparison-websites | Voluntary accreditation for energy comparison sites; accredited sites must list which suppliers they have commission arrangements with (per an Ofgem press release; date not shown in the snippet). | Free | A list of accredited sites. It does not show who owns each site or which suppliers each omits. |

**The gap, in one sentence:** I found no site that keeps the same record for comparison sites across several products and countries (owner, regulator status, how it earns, which providers it lists and which it leaves out); the nearest rivals each cover one product in one country.

**Why hasn't this been done?** Honest answer: for the two cells where I can build first, it partly has. BroadbandSwitch covers UK broadband, and NimbleFins covers UK car insurance panels. For energy I found no live index, only criticism (searches 7 and 88), but I have not searched app stores or GitHub. There are also real reasons it is thin elsewhere. The people with the data are the sites you would criticise, and those same sites pay the affiliate fees. Coverage data is tedious to keep fresh. Fees per click are small.

**Why now?** Ofgem's July 2018 decision letter dealt with removing the whole-of-market requirement for accredited sites (https://www.ofgem.gov.uk/sites/default/files/docs/2018/07/decision_letter_-_confidence_code_wom_-_16_july.pdf). I have not confirmed the final rule, so whether coverage now differs between accredited sites is UNVERIFIED. Parsing messy panel pages with a language model is cheaper than when these sites were last studied (assumption). Cashback has shown readers use a "compare the comparers" site.

## 5. Why it runs itself
A monthly job fetches each site's public "partners" or "suppliers" page, extracts provider names into a fixed schema, and compares them with last month's. It reads the Ofgem accredited list and Ofcom register, and company owners from Companies House (terms of use UNVERIFIED). Changes go into a review queue. If a page cannot be parsed, the site's row is marked "not checked this month" instead of guessing. Human work is approving flagged changes and answering corrections. Expected time for Rhys: about 45 minutes a week (assumption, UNVERIFIED).

## 6. MVP scope
- **Must be in v1** (maximum 5):
  1. UK home energy and UK broadband only.
  2. A profile per comparison site: owner, accreditation, how it earns, date last checked.
  3. A grid of which suppliers each site lists and which it does not, with the date.
  4. A "go direct" list of suppliers missing from most sites.
  5. Click-out links with a clear affiliate disclosure, and a published method page saying commission rates never affect a rating.
- **Deliberately not in v1:** Insurance and anything else inside the FCA perimeter. Price testing. User accounts. Reviews. Ads. Countries outside the UK.
- **Tech approach** (5 lines):
  - Node.js scheduled job on Railway fetches and parses public pages.
  - Postgres holds sites, providers, snapshots and changes.
  - A schema check rejects bad parses; unparsed rows are flagged.
  - Pages are built as static HTML from the database.
  - Affiliate links go through one redirect route so they can be swapped fast.
- **Third-party dependencies, and what happens if one disappears:** Affiliate approval from Awin and FlexOffers. If a programme refuses or closes, the page keeps working and I switch the link or run it unmonetised. Companies House or Ofgem layout changes break the parser, which then flags rows as unchecked.

## 7. First 100 users
- Search pages: "are comparison sites independent", "Ofgem accredited comparison sites list", "energy comparison site owners". These face competition from Which? and MoneySavingExpert, so expect slow growth.
- Consumer journalists. First message: "I have a free index of UK energy and broadband comparison sites showing who owns each, which are regulator-accredited and which suppliers they leave out. I can send the data behind any story."
- Community threads where people ask which switching site to trust. I have not checked the rules of any forum or subreddit, so posting rules are UNVERIFIED.
- Ask the accredited sites themselves to link to their profile page; some may, as the page shows their accreditation.

## 8. Legal and platform risk
- **FCA perimeter:** In the UK, introducing insurance business is regulated (https://www.gov.uk/hmrc-internal-manuals/vat-insurance/vatins5350; https://handbook.fca.org.uk/handbook/perg5). v1 avoids insurance for that reason. Not legal advice; a lawyer should check before any financial vertical.
- **Defamation:** Statements about owners or "who is missing" must be sourced, dated and neutral. Wrong data about a named company is the sharpest legal risk.
- **Data rights:** Copying panel lists may touch UK database rights, UNVERIFIED. I would read only public pages, store facts rather than text, and honour robots rules.
- **Affiliate terms:** MoneySuperMarket's Awin pages ban paid-search bidding and say the ASA CAP Code applies to affiliate marketing. I have not checked whether critical coverage of a programme's own brand can get a publisher removed.
- **Conflict of interest:** Earning from sites I rate invites bias claims. The method page and a rule that ratings ignore commission are the answer, but readers decide whether to believe it.

## 9. Pre-mortem
The strongest honest reason this fails is traffic and trust together. Ranking against Which?, MoneySavingExpert and BroadbandSwitch for "which comparison site" searches may not happen, and a site paid by the sites it scores starts with a credibility problem. Evidence it might: BroadbandSwitch already holds the broadband cell, and NimbleFins the car insurance cell. A second reason is fee size. If a validated click-out pays well under £1, 125,000 visits a month would still be needed for £10,000. What would change my mind: a two-page test (energy and broadband). If it earns fewer than 300 click-outs a month after 12 weeks, or if affiliate approval is refused by all three main programmes, stop.

## 10. Quality gate self-check

| Gate | Result (PASS / FAIL / UNVERIFIED) | Evidence (section) |
|------|-----------------------------------|--------------------|
| G1 Novel | UNVERIFIED | Section 4. Near FAIL for UK broadband and UK car insurance, where rivals exist. No energy or cross-vertical rival found in 29 searches, but app stores and GitHub were not searched. |
| G2 Real buyer | PASS | Section 2. Named comparison sites run public affiliate programmes. Approval for this site is not yet tested. |
| G3 Money | UNVERIFIED | Section 3. Per-click rates are old or unconfirmed, and the 10% click-out rate is an assumption. |
| G4 Autonomous | UNVERIFIED | Section 5. Parsing public pages is plausible, but the 45 minutes a week is an estimate. |
| G5 Website only | PASS | Section 6. Static pages and a scheduled job. |
| G6 Buildable | PASS | Section 6. Ordinary fetch, parse, database and static build. |
| G7 Safe | UNVERIFIED | Section 8. Insurance is excluded, but data rights and defamation need a lawyer's view. |
| G8 Distribution | UNVERIFIED | Section 7. Search is crowded and no channel is tested. |
| G9 Pre-mortem | PASS | Section 9. |

## 11. Assumptions made
- The seed ("compare the comparison sites") came from Rhys's own example in his brief steer. I tested it as a hypothesis and found it only partly open.
- Fee per click-out of £2 (base) and £0.80 (pessimistic), and a 10% click-out rate. All UNVERIFIED.
- Running costs and the 45-minute weekly time are my estimates.
- Search results were read as snippets, apart from the two fetched rival pages.
- Companies House and Ofcom register terms of reuse were not checked.
- I treated energy and broadband as outside the FCA perimeter. I did not verify this.
