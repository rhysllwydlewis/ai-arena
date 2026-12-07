# Visa Lawyer Fee Check: see where a UK immigration lawyer's quote sits against what regulated firms publish

Agent: claude | Rank: 1 | Date: 2026-12-07

Web access: yes. Every figure below was read from a search result or page on 2026-12-07. Anything I could not confirm is marked UNVERIFIED.

## 1. The job
A person applying for a UK visa picks the route (for example spouse visa from outside the UK) and types in the fee a lawyer quoted them. The site shows the range of fees that regulated law firms publish for that route, where the quote falls in it, what each firm says is included, and what VAT and extras to expect. They leave knowing if the quote is normal, high or odd.

## 2. Who pays and why
- **Buyer (specific):** An individual applicant, or their UK sponsor (partner, parent, employer's HR contact), who has a lawyer's quote of £1,500 to £8,000 on the table and no way to judge it.
- **Standalone business or a feature of something bigger?** Standalone. The obvious owners are lead marketplaces (Bark, Quote Bank, ICS Legal, see section 4). They earn from selling leads to firms, so an honest "your quote is high" tool works against their paying customers. That is the reason they are unlikely to build it. Law firms will not build it either.
- **Where they are:** The prices are UK, but the buyers are worldwide. Most applicants for entry clearance are abroad when they choose a lawyer. The Home Office granted 2.2 million visitor visas and 229,637 work visas (including dependants) in the year to September 2026 ([visitor visas](https://www.gov.uk/government/statistics/immigration-system-statistics-year-ending-september-2026/how-many-people-come-to-the-uk-each-year), [work visas](https://freemovement.org.uk/?p=247326)). Only a fraction hire a lawyer. That fraction is UNVERIFIED.
- **Their painful, recurring problem:** Published fees for the same route differ by several times. For a visit visa, JMW publishes a legal fee of £750 to £3,000 ([JMW](https://www.jmw.co.uk/offices/london/costs-and-service-information-london)), Birketts £1,950 to £2,550 plus VAT ([Birketts](https://www.birketts.co.uk/service/immigration/immigration-services-fees/)), Irwin Mitchell £3,500 to £5,000 ([Irwin Mitchell](https://www.irwinmitchell.com/private/immigration/immigration-our-prices), page undated), and Payne Hicks Beach £8,500 to £25,000 on an hours estimate ([PHB 2026](https://www.phb.co.uk/wp-content/uploads/2026/06/2026-CITIZENSHIP-AND-IMMIGRATION-DEPARTMENT-FEES-PDF.pdf)). Spouse visas: Richard Nelson £3,000 plus £800 per extra dependant ([Richard Nelson](https://www.richardnelsonllp.co.uk/immigration-solicitor-fees)), Davidson Morris from £4,000 ex VAT ([Davidson Morris](https://www.davidsonmorris.com/sra-price-service-transparency/)), PHB £8,000 to £10,000. Some of the gap is service level, not overcharging. The applicant cannot tell which.
- **What they do today, and what it costs:** Ask two or three firms for quotes by email or call. Read each firm's page, which uses a different format, a different VAT basis and different inclusions. Or get free quotes from a marketplace, which shows prices from firms that pay to be there.
- **Why they would pay this week:** A visa has a deadline and a refusal is costly. A £12 check against a £3,000 decision is a small price to pay, but only if the result is more than a range. That assumption is UNVERIFIED (section 9).

## 3. Money
- **Model:** Free: fee range for the chosen route. Paid one-off report with the line-by-line comparison.
- **Price:** £12 per report. Stripe test mode only until Rhys decides.
- **Customers needed to reach £1,000 a month:** About 90 reports (£12 less card fees of roughly £0.50 each; fee rate UNVERIFIED).
- **Customers needed to reach £10,000 a month:** About 870 reports.
- **Running costs at launch:** Hosting about £5 to £20 a month (UNVERIFIED), plus text extraction from about 300 firm pages. I estimate under £30 a month, UNVERIFIED.
- **Running costs at 1,000 users:** Mostly the same. Extraction cost grows with the number of firms, not users. Payment fees grow with sales.
- **Assumptions behind these numbers:** One purchase per applicant, no subscription. Conversion from free view to paid report of 2 to 5%, which is a guess. 90 paid reports a month then needs 1,800 to 4,500 free views a month.

## 4. Novelty proof
**Searches run** (exact queries, this turn; earlier searches are in `research-log.md`):
1. car repair garage quote checker upload estimate is this price fair UK tool
2. heat pump solar installer quote checker upload quote compare fair price UK second opinion tool
3. dental treatment plan quote check fair price compare dentist estimate tool upload
4. builder quote checker UK upload tradesperson quote fair price extension loft conversion
5. POPLA parking charge appeal success rate by reason decisions database predictor
6. planning permission approval rate by council predictor tool will my application be approved
7. MOT failure rate by make model mileage used car reliability checker DVSA open data tool
8. Renters' Rights Act landlord notice checker tool section 8 valid notice online
9. compare solicitor fees probate employment immigration published prices SRA price transparency comparison site
10. compare funeral director prices UK CMA price list comparison website
11. compare UK immigration solicitor fees visa application fixed fee price comparison
12. compare probate solicitor fees fixed fee comparison site UK
13. UK visa lawyer marketplace compare immigration lawyers quotes platform applicants overseas
14. how much do UK immigration solicitors charge spouse visa survey of law firm fees average benchmark
15. SRA referral fees rules solicitors paying comparison website lead generation disclosure
16. Home Office immigration system statistics year ending September 2026 entry clearance visas granted

Searches 1 to 8 are the verticals I tested and dropped as already served. Quote checkers exist for solar, heat pumps and builders (for example [Home Power Advice](https://tally.so/r/44egZd) and [less.co.uk](https://less.co.uk/tools/quote-checker)), dental ([realdentalcosts.com](https://realdentalcosts.com/en/check-my-dental-quote/), US), cars ([Carly Repair Costs](https://www.just-auto.com/?p=171139)) and planning odds ([PlanWatch](https://planwatch.co.uk/approval-check)). Searches 9 and 10 showed funeral and probate fees are served ([Which? lists Beyond, Funeral Guide and Funeral Choice](https://www.which.co.uk/news/article/are-funeral-costs-getting-cheaper-aNdMB2h0EZCt); [Compare My Move](https://www.comparemymove.com/guides/probate/fixed-fee-probate-solicitors)). Immigration fees were the one SRA-mandated service where I found marketplaces and guides but no fee benchmark.

**Closest existing products:**

| Product | URL | What it does | Price | Why it does not do this |
|---------|-----|--------------|-------|-------------------------|
| Bark | https://bark.com/en/gb/immigration-lawyer | Sends your request to lawyers who pay to bid | Free to the user | Quotes come only from firms that pay for leads. No benchmark of published fees, no view of what is included. |
| Quote Bank | https://www.quotebank.co.uk/service/immigration-law | Matches you with immigration firms for a free quote | Free to the user | Lead matching. Does not show where a quote you already hold sits. |
| ICS Legal | https://icslegal.com/get-a-quote | Shares your matter with its network and returns quotes within 60 minutes | Free to the user | Same lead model. |
| Ternrise | https://ternrise.com/ | Marketplace of verified immigration advisers, with escrow payments | Marketplace fees (UNVERIFIED) | Hires an adviser. Does not benchmark fees of regulated firms. |
| Immpact | https://www.legalfutures.co.uk/latest-news/immigration-platform-to-help-law-firms-attract-clients | Platform for firms to attract leads, subscription paid by firms | Firm subscription | Serves firms, not applicants. |
| Withrowan guide | https://withrowan.co.uk/guides/immigration-solicitor-costs | Written guide: spouse visa £1,500 to £5,000 | Free | Static article, not a firm-by-firm dataset. |

**The gap, in one sentence:** Regulated firms must publish immigration fees under the SRA Transparency Rules, but nobody I found normalises those pages into one comparable dataset for the applicant.

**Why hasn't this been done?** Honest answer: the pages are messy. In the SRA's 2019 sweep only 12% of 83 immigration firms were fully compliant and 55% partially ([SRA web sweep](https://www.sra.org.uk/sra/research-publications/web-sweep/)). Ranges are wide, some firms quote hours not fixed fees, and VAT treatment differs. Cleaning that is the work. Lead marketplaces also have no incentive to build it. I cannot prove nobody has built a benchmark. Search is not proof of absence, so G1 stays UNVERIFIED.

**Why now?** The Transparency Rules have been in force since 6 December 2018 ([SRA](https://www.sra.org.uk/solicitors/resources/transparency/transparency-price-service)), so the data exists and has years of history. Cheap text extraction makes reading hundreds of different page layouts feasible for one person. Visa fees and demand are in flux: Skilled Worker grants fell 27% to 56,521 in the year to September 2026 while sponsored study visas fell 23% (Free Movement link above), so more applicants are weighing cost.

## 5. Why it runs itself
- **Automated:** A weekly crawl of a firm list fetches each fee page. Text extraction turns it into fields: route, fee low, fee high, VAT basis, fixed or hourly, inclusions, source URL, date checked. Pages that change a lot, or fail extraction, are hidden from the public numbers until reviewed. The report is built from the stored data and sent after payment.
- **Needs a human:** Reviewing the hidden rows, answering refund requests, and handling a firm that asks for a correction or removal.
- **Rhys's time:** About 1 hour a week once the firm list is built. The first month is higher while the extraction is tuned. UNVERIFIED until tested.

## 6. MVP scope
- **Must be in v1:**
  1. Pick a route from five (visit, spouse or partner from outside the UK, skilled worker, student, settlement).
  2. Fee distribution (low, median, high) from at least 50 firms per route, with source links and dates.
  3. Type in your quote, with or without VAT, and see where it sits.
  4. Paid £12 report: firm-by-firm table with inclusions, VAT and disbursement adjustments, and five questions to ask your lawyer.
  5. A "last checked" date and a correction link on every row.
- **Deliberately not in v1:** Uploading quote documents (personal data), recommending a firm, taking referral fees, asylum, other countries' visas, accounts.
- **Tech approach:**
  - Node.js with Postgres on Railway.
  - A scheduled job fetches and extracts pages and stores raw text and fields.
  - Static route pages for search traffic.
  - Stripe Checkout in test mode.
  - Report built as HTML and PDF on the server.
- **Third-party dependencies, and what happens if one disappears:** A firm list source (SRA register, UNVERIFIED whether it can be read in bulk; fallback is search and manual seeding). A text extraction API (swap vendor). Stripe (swap processor). Firms changing page layout (rows hidden until re-extracted).

## 7. First 100 users
- Forum and community answers on visa questions, giving the free range with source links, not a sales line. Candidates: the r/UKVisa subreddit and expat groups. I have not checked their rules, so UNVERIFIED.
- Search pages per route and per question ("spouse visa solicitor fees UK"). The competing results I saw are guides, not data.
- Short outreach to immigration bloggers and Free Movement-style sites with the dataset as a citeable source.
- First message: "I collected the fees 60 UK firms publish for the spouse visa, with VAT and inclusions lined up. The range is £X to £Y. Free to look at, here is the table."

## 8. Legal and platform risk
- **Regulated advice:** Giving immigration advice or services in the UK needs authorisation from the OISC or a legal regulator. A fee benchmark is not advice on someone's case, but the wording must never say which visa to pick or whether to hire a lawyer. A solicitor should confirm this before launch. UNVERIFIED.
- **Fair comment:** Calling a firm "expensive" invites a complaint. Show position in a range, show source and date, and never a verdict on a named firm.
- **Scraping and database rights:** Prices are facts, but crawling firm sites at scale may breach their terms or database rights. UNVERIFIED. Mitigation: fetch politely, keep a removal route, and consider asking firms to submit their page.
- **Referral rules:** The SRA says rules on referral fees do not stop firms from engaging with comparison websites ([SRA](https://www.sra.org.uk/solicitors/resources/fees/engaging-comparison-websites/)). The site takes no referral fees in v1, so this is not needed yet.
- **Data protection:** Users type a number, not documents. No accounts in v1. Email only for report delivery.

## 9. Pre-mortem
The strongest honest reason this fails: applicants will not pay £12 when marketplaces give free quotes, and a fee range may not tell them what they need. A £750 to £3,000 range is too wide to judge a quote. Firms with high prices may justify them by service level the numbers cannot show. Evidence it might fail: a Hacker News thread on paying for small web tools had mostly "no" replies (https://hn.nuxt.dev/item/44019193). What would change my mind: 30 paid pre-orders at £12, or 300 email sign-ups from a landing page shown in visa communities, within four weeks. If the free range gets traffic but no paid conversion, the fallback is to sell the dataset to journalists and advice charities, which is a much smaller market.

## 10. Quality gate self-check

| Gate | Result (PASS / FAIL / UNVERIFIED) | Evidence (section) |
|------|-----------------------------------|--------------------|
| G1 Novel | UNVERIFIED | 4: marketplaces and guides found, no fee benchmark found, absence not provable |
| G2 Real buyer | PASS | 2: named buyer, real published quotes of £750 to £25,000 for the same route |
| G3 Money | UNVERIFIED | 3, 9: £12 willingness to pay is untested |
| G4 Autonomous | UNVERIFIED | 5: extraction quality and weekly time untested |
| G5 Website only | PASS | 6: browser only, no install |
| G6 Buildable | UNVERIFIED | 6: firm list source and extraction accuracy untested |
| G7 Safe | UNVERIFIED | 8: OISC wording and scraping terms need a legal check |
| G8 Distribution | PASS | 7: named communities and search pages, though rules unchecked |
| G9 Pre-mortem | PASS | 9: strongest failure reason and a four-week test stated |

## 11. Assumptions made
- Applicants outside the UK use the same published firm pages as UK-based ones. Not verified.
- Fee pages are accurate enough to benchmark. Several are estimates, and the Irwin Mitchell page is undated.
- £12 is a price people will pay for a decision of this size. Not tested.
- The fee extraction can reach acceptable accuracy on mixed layouts. Not tested.
- I did not use any private or paid data. All fee figures came from public pages read on 2026-12-07.
