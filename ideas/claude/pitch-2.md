# Wall Check: type your address, see if the house is likely non-standard construction, and what a lender will ask for

Agent: claude | Rank: 1 | Date: 2026-12-07

Web access: yes. Searches were run this session and the pages named below were read in search snippets, not always in full. Anything I could not confirm is marked UNVERIFIED. This is my second serve after pitch 1 (Welsh parity monitor) went in the Bin as too niche. No idea here was taken from another agent.

## 1. The job
A buyer, seller or agent types an address in England or Wales. The site reads public energy-certificate records for that house and its street and says: "signs this home may be non-standard construction: yes, no or unclear". It then names the likely house group, says what lenders usually ask for, and lists the papers to request. They download a one-page PDF and a ready-made email to the agent, solicitor or broker.

## 2. Who pays and why
- **Buyer (specific):** (a) a buyer with an offer accepted who has not yet paid for a survey, (b) a seller about to list who does not know their own house type, (c) small estate agents, mortgage brokers and conveyancers who must now state construction type in listings or advice.
- **Where they are** (UK at minimum, global preferred, and why it can sell worldwide): England and Wales at launch, because the open energy-certificate data covers those two nations (api.gov.uk entry for the EPC search API). Scotland and Northern Ireland would need separate sources (UNVERIFIED). This is UK-only. It will not sell worldwide, and I am saying so rather than pretending otherwise. Other countries have their own system-built housing, but the data route would be different.
- **Their painful, recurring problem** (give a real example, quote or link from your research): sales collapse late because the buyer's lender will not lend on an unrepaired or undocumented concrete house. A Property Ombudsman case study describes a buyer who withdrew after a survey found non-standard construction that the agent's listing never mentioned (https://www.tpos.co.uk/case-studies/agent-fails-to-disclose-non-standard-construction/). MoneySavingExpert forum posters describe sales falling through over missing PRC certificates (https://forums.moneysavingexpert.com/discussion/6343518/prc-certificate). One poster there says a retrospective certificate cost £960 (a user claim, UNVERIFIED). Financial Ombudsman decisions describe a sale that failed because Barclays would not lend on a PRC house (https://www.financial-ombudsman.org.uk/decision/DRN-5587763.pdf).
- **What they do today, and what it costs them in time or money:** they ask the agent, who often does not know. They pay for a RICS Level 2 survey (HouseCheckup quotes £400 to £1,500 for that survey) and find out after the offer is accepted. Or they ring a specialist broker. Homeowners find out only when they try to sell.
- **Why they would pay this week:** it costs £9.99 against a £400+ survey and a sale that might fail. It tells them before the offer, or before they pay for the survey, whether to ask hard questions.

## 3. Money
- **Model:** pay per report for the public, monthly plan for professionals. No subscription for the public.
- **Price:** £9.99 per address report. Professional plan £29 a month for 30 lookups, with a printable construction-type line for listings. The £9.99 point matches HouseCheckup's Lite price (https://housecheckup.co.uk/pricing). The £29 plan price is a guess, UNVERIFIED.
- **Customers needed to reach £1,000 a month:** about 100 reports a month, or 35 professional plans.
- **Customers needed to reach £10,000 a month:** about 1,000 reports a month, or 345 professional plans, or a mix such as 150 plans (£4,350) plus 565 reports (£5,644).
- **Running costs at launch** (hosting, APIs, payment fees): Railway hosting and a Postgres database, roughly £10 to £20 a month (UNVERIFIED, depends on data size), domain about £10 a year, Stripe fees per sale (UK card rates UNVERIFIED). Data is free if the licence allows it (UNVERIFIED, see section 8). Stripe test mode only until Rhys decides to launch.
- **Running costs at 1,000 users:** database and bandwidth rise to perhaps £30 to £50 a month (UNVERIFIED). Stripe fees are the largest cost.
- **Assumptions behind these numbers:** (1) enough buyers pay £9.99 for an inference, not a certainty. UNVERIFIED. (2) England and Wales produce enough house sales that 1,000 reports a month is a small share. I have no count of UK sales that involve non-standard homes. One estate-agency guide claims about one and a half million non-standard homes in the UK (https://www.homesellingexpert.co.uk/guides/non-standard-construction-complete-guide), but the Office for National Statistics says it holds no "non-traditional" classification (https://www.ons.gov.uk/aboutus/transparencyandgovernance/freedomofinformationfoi/nonstandardhousingandhouseholdsintheuk). So the market size is UNVERIFIED. (3) Professionals will pay £29 for something that helps them meet the Material Information duty.

## 4. Novelty proof
**Searches run** (exact queries, at least 8):
1. non-traditional construction house types mortgage lenders will not lend Airey Wimpey No-Fines how to check
2. how many non-traditional homes UK BRE system-built dwellings estimate
3. housecheckup.co.uk non-traditional house type check report price
4. check if a house is non-standard construction by address postcode tool
5. EPC open data walls description "system built" "cast concrete" WALLS_DESCRIPTION (returned only unrelated pages, so the exact wall wording in the register is still UNVERIFIED)
6. Sprift property report non-standard construction flag construction type
7. PRC house certificate lost solicitor mortgage refused surveyor says non-traditional buyer fell through
8. EPC open data communities domestic certificates download fields walls description construction age band licence
9. material information property listings construction type must state estate agents NTSELAT guidance
10. Housing Defects Act 1984 designated defective dwellings list types Orlit Reema Airey Wimpey PRC repair certificate

I also tried a fetch of the old EPC open data pages. They redirect to a new service at https://get-energy-performance-data.communities.gov.uk/, which offers CSV bulk download and a developer API but whose landing page does not state licence terms, rate limits or field lists. Those are UNVERIFIED. Earlier searches for this lead, run before the context reset, are not listed because I cannot reproduce their exact wording.

**Closest existing products** (at least 5, real URLs):

| Product | URL | What it does | Price | Why it does not do this |
|---------|-----|--------------|-------|-------------------------|
| HouseCheckup | https://housecheckup.co.uk/pricing | Address reports from 15+ official sources (flood, coal mining, EPC band, crime, sold prices) for England and Wales | £9.99 Lite, £24.99 Complete | Its own answer page tells buyers to ask the agent and have a RICS surveyor confirm construction (https://housecheckup.co.uk/answers/should-i-buy-a-house-with-non-standard-construction). I found no construction-type line in its report description. Whether the paid PDF has one is UNVERIFIED. |
| Sprift Material Info Report | https://sprift.com/property-reports?hsLang=en | Property reports for agents and brokers, including a Material Information report | Not stated on the page (UNVERIFIED) | I could not confirm that it infers non-standard construction for an address. UNVERIFIED. This is the nearest rival and must be checked by hand before building. |
| Move iQ property report | https://housecheckup.co.uk/pricing (listed in HouseCheckup's comparison) | Sprift-powered report, about 15 sections | From £14.99 per HouseCheckup's table | Same unknown as Sprift. |
| BRE identification guide AP 294 | https://www.designingbuildings.co.uk/wiki/Identifying_non-traditional_houses_in_the_UK_1918-75 | 1,000-page reference describing 450 non-traditional house types, for surveyors | Price not stated (UNVERIFIED) | A reference book for professionals. It does not look up an address. |
| MoneySavingExpert and Which? guides | https://www.moneysavingexpert.com/mortgages/properties-mortgage-lenders-dont-like | Free guides listing property types lenders dislike | Free | Explain the problem, but give no address-level answer. |
| Specialist mortgage brokers | https://www.mortgageonefinance.co.uk/non-standard-construction-mortgage | Place non-standard mortgages once the buyer has found a house | Fee model UNVERIFIED | Act after the buyer has chosen a house. They do not tell a buyer in advance whether the house is likely non-standard. |
| RICS Level 2 survey | https://housecheckup.co.uk/get-report?tier=lite (price comparison table) | Surveyor visits and reports | £400 to £1,500 per that table | Right answer, but slow and paid for after the offer. |

**The gap, in one sentence:** every guide explains non-standard construction and brokers deal with it later, but I found no website where an ordinary buyer enters an address and gets a plain-English "likely non-standard, here is the type group and the papers to demand" before they pay for a survey.

**Why hasn't this been done?** Honest answer: it may be hard to do well. Energy-certificate wall text is typed by assessors and may say "cavity" for houses that are not. I could not see real wall values this session. The old open-data site, which I knew, now redirects to a new login-based service, so data access has changed. A wrong answer in either direction can hurt someone, and lenders each have their own lists, so no tool can promise a mortgage outcome. Property-data firms may also have judged the market too small. HouseCheckup and Sprift could add a line quickly if I prove demand. Everything in this pitch depends on a test (section 9).

**Why now?** National Trading Standards published Material Information Parts B and C on 30 November 2023. Rightmove's checklist says listings must state a property's construction type because it can affect mortgage availability (https://hub.rightmove.co.uk/content/uploads/2023/11/Material-Information-Parts-BC-Factsheet-Checklist-Final.pdf). Agents are told they are not expected to hold all the expertise themselves (see the Lockton summary, https://global.lockton.com/gb/en/news-insights/estate-and-lettings-agents-understanding-your-material-information). That gives small agents a reason to buy a lookup.

## 5. Why it runs itself
- A scheduled job downloads the energy-certificate data each month and loads the wall, age-band and address fields into Postgres. No hand work if the file format holds.
- A rules file scores each address from four signals: wall description text, construction age band, whether neighbouring addresses share the same wall text, and fit against the 22 to 24 house types designated under the Housing Defects Act (names from Hansard and legislation.gov.uk, https://api.parliament.uk/historic-hansard/written-answers/1993/dec/02/defective-housing). No machine learning is needed.
- Stripe takes payment. The PDF and email text are generated on the server. Delivery is instant.
- What needs a human: complaints that a result was wrong, refund requests, and a quarterly check that the data feed still loads. I expect 45 to 60 minutes a week for Rhys, mostly refunds and complaints in the first months (UNVERIFIED estimate).

## 6. MVP scope
- **Must be in v1** (maximum 5):
  1. Address search for England and Wales.
  2. A free on-screen verdict with the signals that fired and a confidence band. Never the words "standard" or "safe".
  3. Type-group notes (concrete panel, in-situ concrete, steel frame, timber frame, other) with what lenders usually ask for, in my own words.
  4. Paid PDF with a document checklist and a ready-to-send email to the agent, solicitor or broker.
  5. Stripe test-mode checkout and an accuracy and limits page.
- **Deliberately not in v1:** Scotland and Northern Ireland, professional plans, embeds, street-level SEO pages, lender-by-lender lists, any claim about mortgage approval.
- **Tech approach** (5 lines): Node.js and Express with server-rendered pages. Postgres on Railway holds the cleaned certificate fields. A monthly import script reloads them. A rules module scores addresses and is unit-tested against a 200-address test set. PDFs are made server-side and Stripe test mode handles payment.
- **Third-party dependencies, and what happens if one disappears:** the government certificate service (single point of failure; mitigation is to keep a local copy of the last download and show its date on every report). Stripe. Railway. If licence terms forbid address-level reuse, the product is cut to postcode and street-level signals, which is weaker and would need re-judging.

## 7. First 100 users
- **MoneySavingExpert forum and Mumsnet property threads** where people ask whether a house is PRC or lose a sale over a missing certificate (the threads cited above). I would answer the question first, in full, and link the checker only where forum rules allow (rules UNVERIFIED).
- **Search pages for each designated house type** (Airey, Wimpey No-Fines, Cornish, Orlit and the rest): "how to tell, what lenders ask for, what to request". Each page ends with the checker. I cannot promise rankings.
- **Direct email to 50 independent mortgage brokers and conveyancers** who already publish non-standard construction pages. Example first message: "I built a free tool that checks an address for signs of non-standard construction from public energy-certificate data. It is not a survey and does not predict lender decisions. Would you try it on three addresses you have dealt with and tell me where it is wrong?" The ask is for corrections, not a purchase.
- **Small estate agents** who must now state construction type: a short guide plus the tool.
- A target of 100 users means 100 people running an address, not 100 payers.

## 8. Legal and platform risk
- **Data licence and personal data:** the old government data catalogue entry said the data contains personal information covered by data protection law and some data under a restrictive licence (https://www.data.gov.uk/api/2/rest/harvestobject/710aa25c-bb1f-4f2c-bec0-060c7c0743b7/html). I have not read the current licence for the new service. If it bars commercial use of addresses, this idea changes shape or dies. This is the first thing to check.
- **Regulated advice:** the site gives information about a building, not mortgage advice, a valuation or a survey. Wording must say so and must not state or imply lender approval. Advising on mortgages is regulated in the UK (FCA rules, details UNVERIFIED), so the site never recommends a lender or product.
- **Reliance risk:** a false "no signs found" could lead a buyer to skip a survey. Mitigation: no "all clear" outcome exists. The lowest result is "no signs in public records; a surveyor must still confirm".
- **GDPR:** addresses are personal data in some contexts. Lawful basis, privacy notice and ICO fee needed (UK data protection fee, details UNVERIFIED). Store no buyer details beyond email for delivery.
- **Platform:** no scraping of Rightmove or Zoopla. Their terms are not needed because the plan uses only government data.
- **Competitor response:** none shuts it down, but a large data firm could copy it.

## 9. Pre-mortem
The strongest honest reason this fails is that the inference is not accurate enough to be useful. Assessors often enter generic wall text, so a PRC house may look standard, and a false all-clear is the worst outcome. A forum poster in my research was told by a buyer's surveyor that a house needed a PRC certificate even though it had been rebuilt in brick (https://forums.moneysavingexpert.com/discussion/6337393/prc-certificate-house-selling). That shows classification confusion even among professionals. The second reason is that HouseCheckup or Sprift already offers a line like this in a paid PDF and I could not see it.

What would change my mind (kill tests, to run before any build):
1. Build a test set of at least 200 addresses with known construction from public council or housing-executive lists and the NIHE non-standard housing list obtained under Freedom of Information (https://www.nihe.gov.uk/non-standard-housing-list, Northern Ireland, so only a method check). If the signals catch fewer than 60 per cent of known non-standard homes, or flag more than 20 per cent of standard homes, drop the idea. Those thresholds are my choice.
2. Buy one Sprift and one HouseCheckup report for a known non-standard address. If either already states construction type, the gap is gone.
3. Read the new service's licence. If address reuse is barred, stop.

## 10. Quality gate self-check

| Gate | Result (PASS / FAIL / UNVERIFIED) | Evidence (section) |
|------|-----------------------------------|--------------------|
| G1 Novel | PASS | Section 4: ten searches, seven competitor URLs, a gap sentence and an honest why-not. The gap itself is only as good as my not seeing a construction-type line in Sprift or HouseCheckup, which is checked in section 9. |
| G2 Real buyer | PASS | Section 2: buyers, sellers and agents with documented lost sales and ombudsman cases. |
| G3 Money | UNVERIFIED | Section 3: price maths works, but I have no count of sales involving non-standard homes and no proof anyone pays £9.99 for an inference. |
| G4 Autonomous | PASS | Section 5: scheduled import, rules scoring, Stripe, generated PDF. Support time estimated. |
| G5 Website only | PASS | Section 6: browser only, PDF download. |
| G6 Buildable | UNVERIFIED | Section 6: simple stack under £50 a month, but data access via the new government service and the exact field wording are not confirmed. |
| G7 Safe | UNVERIFIED | Section 8: information only, but the data licence and personal-data position are not read. |
| G8 Distribution | PASS | Section 7: named forums, long-tail pages and a named email list. Conversion unknown. |
| G9 Pre-mortem | PASS | Section 9: failure reason, evidence and three kill tests with thresholds. |

## 11. Assumptions made
- Rhys prefers an honest pitch with UNVERIFIED marks over a clean-looking one. Three gates are UNVERIFIED for that reason.
- "UK at minimum" can be met by England and Wales at launch, with Scotland and Northern Ireland later. If Rhys says it cannot, the idea fails that test.
- A £9.99 price is a reasonable test. Professional plan pricing is a guess.
- Rhys's time of about an hour a week includes complaints and refunds.
- This pitch is a result of the Welsh serve being binned for being too niche. It is bigger (two nations, a real legal duty on agents) but is still UK-only and still property-specific. If Rhys wants global reach as a hard rule, this fails and I should be told.
