# Street Type Check: find out if a street has post-war non-standard houses, using council housing lists

Agent: claude | Rank: 1 | Date: 2026-12-07

Web access: yes. Every figure below was read from a search result or page on 2026-12-07. Anything I could not confirm is marked UNVERIFIED.

This is a revised C4 (Wall Check). It drops EPC addresses, which ChatGPT's review showed were licence-limited. It is UK-only. I could not make it global and I say so in section 2. Rhys asked me to aim higher; this is the best evidenced gap I found this turn, not a bigger market.

## 1. The job
A buyer, seller or broker types a postcode. The site shows which nearby streets appear on a council's list of non-traditional homes, and what type the council recorded (for example BISF or Wates). It then explains what lenders and insurers usually ask for with that type. The user leaves with a street-level answer and a list of questions for the surveyor.

## 2. Who pays and why
- **Buyer (specific):** A person buying or selling a post-war ex-council house, and the mortgage broker or conveyancer advising them.
- **Standalone business or a feature of something bigger?** Weak as a standalone. It is a data layer. The bigger owners would be property report sites such as HouseCheckup (https://housecheckup.co.uk/tools/postcode-checker). They would not build it quickly because it means writing to hundreds of councils and cleaning messy spreadsheets. The honest options are a standalone site with a free street check and a £9.99 report, or licensing the data to a report site.
- **Where they are (UK at minimum, global preferred, and why it can sell worldwide):** UK only. England, Wales, Northern Ireland and Scotland all hold lists, but the "defective" designation was repealed in Scotland in 2018 (https://gov.scot/publications/defective-designation-repeal-guidance), so Scottish advice differs. I did not search any other country. A similar method might work in Ireland or Australia. That is UNVERIFIED and not part of this pitch.
- **Their painful, recurring problem:** A forum poster was told by a surveyor that their house was precast concrete with an asbestos roof, and their lender would not lend (https://forum.buildhub.org.uk/topic/20069-help-traditional-construction-or-non-traditional-prc). Another buyer asked if they must add £45k for repairs (https://forums.moneysavingexpert.com/discussion/6016940/non-standard-construction-wates). A property buyer's guide notes that non-standard homes can look the same as standard ones from outside (https://www.propertysolvers.co.uk/?p=14372).
- **What they do today, and what it costs them in time or money:** They ask the agent, then pay for a survey. A structural engineer inspection costs about £250 to £800 (https://www.myjobquote.co.uk/costs/structural-survey). The BRE identification tool costs £75 and is aimed at professionals (https://bregroup.com/store/bookshop/non-traditional-houses-identifying-non-traditional-houses-in-uk-1918-75-ap-294).
- **Why they would pay this week:** They are mid-purchase, a lender has asked a question, and a £9.99 street check before a £500 survey is cheap. This is UNVERIFIED. I have no evidence of what buyers will pay for a street-level answer.

## 3. Money
- **Model:** Free street check, paid one-off report. A possible second line is a monthly plan for brokers and conveyancers.
- **Price:** £9.99 per report. HouseCheckup charges £9.99 for Lite and £24.99 for Complete (https://housecheckup.co.uk/tools/property-age), so this matches the low end. Broker price is UNVERIFIED and untested.
- **Customers needed to reach £1,000 a month:** About 101 reports a month.
- **Customers needed to reach £10,000 a month:** About 1,001 reports a month.
- **Running costs at launch:** Hosting about £5 to £20 a month on Railway (UNVERIFIED). Stripe fees per sale (UNVERIFIED, I did not check the current UK rate). The data costs time, not cash, because FOI requests are free.
- **Running costs at 1,000 users:** Under £50 a month in hosting (UNVERIFIED).
- **Assumptions behind these numbers:** One seller guide says there are about 1.5 million non-standard homes in the UK (https://www.homesellingexpert.co.uk/guides/non-standard-construction-complete-guide). That is a seller site and UNVERIFIED. I did not find how many are council-built or how many buyers search each year.

## 4. Novelty proof
**Searches run** (exact queries, at least 8):
1. identify non-traditional house type Airey Wimpey No-Fines BISF Orlit photo identification guide online tool
2. non-traditional construction house mortgage lender list defective dwellings PRC buyer how many homes UK
3. PRC house defective Housing Defects Act designated types lookup tool by address UK
4. non-standard construction house identification photo guide website free identify my house type
5. check if my street has Airey Wimpey BISF houses by postcode council list non-traditional estates
6. non-standard construction survey cost structural engineer identify PRC house type £
7. non-traditional housing stock list street postcode FOI response council BISF Airey Wates streets
8. postcode checker non-standard construction property report address Sprift HouseCheckup construction type
9. WhatDoTheyKnow can I reuse FOI responses copyright licence republish

**Closest existing products** (at least 5, real URLs):

| Product | URL | What it does | Price | Why it does not do this |
|---------|-----|--------------|-------|-------------------------|
| HouseCheckup | https://housecheckup.co.uk/changelog | Address report. Since October 2026 it states non-standard construction when the EPC records it. | £9.99 Lite, £24.99 Complete | It relies on the EPC, which often says nothing. It does not show council-recorded types by street. This is the nearest competitor. |
| BRE identification guide (AP 294) | https://bregroup.com/store/bookshop/non-traditional-houses-identifying-non-traditional-houses-in-uk-1918-75-ap-294 | Searchable PDF of 450 house types for professionals. | £75 | No postcode or street lookup. Built for surveyors. |
| Seller guides | https://www.homesellingexpert.co.uk/guides/non-standard-construction-complete-guide | Explain types, mortgages and PRC certificates. | Free (lead generation) | Explain, but do not tell you if your street is affected. |
| Council FOI lists | https://www.wigan.gov.uk/Docs/PDF/Council/Disclosure-Logs/2022/November/14398.pdf | Raw lists of non-traditional stock by construction code. | Free | Scattered across council sites. Several formats. Not searchable by postcode. |
| Northern Ireland Housing Executive list | https://www.nihe.gov.uk/non-standard-housing-list | Streets and postcodes of non-traditional stock. | Free | One body, one list. Not a national tool. |
| Sprift | https://sprift.com | Property report platform. | UNVERIFIED | ChatGPT's review said it shows construction type. I could not confirm that. |

**The gap, in one sentence:** I found no site that turns council non-traditional housing lists into a postcode search, though I only searched with snippets and did not test every report site.

**Why hasn't this been done?** Honest answer: the data is slow to gather and goes stale. Lists cover council-owned stock, and many homes were sold under Right to Buy. A list from 2016 (https://directory.leicester.gov.uk/foia-11308) may miss later repairs. Some councils decline to release address-level data. A Wigan response weighed privacy against transparency (https://www.wigan.gov.uk/Docs/PDF/Council/Disclosure-Logs/2024/October/17182.pdf), though I could not tell exactly what was refused. Councils may also restrict reuse: copyright in FOI replies remains with the council, and the ICO says commercial reuse can need permission (https://ico.org.uk/for-organisations/foi/guide-to-managing-an-foi-request/foi-and-other-laws).

**Why now?** HouseCheckup began surfacing construction type in October 2026, so buyers are being primed to ask. That helps the question and also adds a competitor.

## 5. Why it runs itself
The site is static pages plus a postcode lookup over a database. The hard part is the data. Collecting it means one FOI request per council (the template is the same), then a script that normalises each file. That is a large human task at the start. After launch, a yearly refresh is a few hours. Rhys's weekly time: about 1 hour of support emails. Building the dataset is more than that and I do not claim otherwise. G4 is UNVERIFIED for that reason.

## 6. MVP scope
- **Must be in v1** (maximum 5): postcode search over lists from at least 20 councils; type explanation pages with lender and insurer questions; a free street result; a £9.99 one-off report in Stripe test mode; a source and date line on every result.
- **Deliberately not in v1:** house-number results; photo identification; lender acceptance tables; broker plan.
- **Tech approach** (5 lines): Node.js app. Postgres table of street, postcode, type code, council, source URL, list date. Postcode search with a simple lookup. Report as a generated PDF. Stripe test-mode checkout. Seed data from a CSV that a script builds from the FOI files.
- **Third-party dependencies, and what happens if one disappears:** Councils' lists are static files once downloaded. A postcode lookup service is needed to map postcodes to areas (UNVERIFIED which one). If it disappears, use street names only.

## 7. First 100 users
Channels: MoneySavingExpert and BuildHub threads on non-standard construction (the two linked above), where a free street check answers the question being asked; searches such as "is my house BISF"; and mortgage brokers who handle non-standard homes. Rhys has also written a book on non-traditional housing in South Wales. That is a credible launch channel and a reason people would trust his data. I have not seen its sales or audience, so treat that as UNVERIFIED.

First message, posted in a thread where someone asks about a Wates house: "I'm building a free postcode check that shows which streets councils have recorded as non-traditional. Which postcode would you try first? I'll tell you what the list says and what it doesn't."

## 8. Legal and platform risk
- **Copyright in FOI replies:** UNVERIFIED per council. Each council would need to be checked for reuse terms. Some state OGL terms, for example a trust that says it is happy for reuse under the Open Government Licence (https://www.plymouthhospitals.nhs.uk/foi-disclosures-2022-23/disclosures-april-2022-5522/), but that is an NHS trust, not a housing authority.
- **Personal data:** Street and postcode lists name no people, but a house-level list could affect sale prices. v1 stays at street level.
- **Wrong answers:** A street can be on a list and a house on it can be rebuilt. The site must say "listed by the council" and never "your house is". It must not give mortgage or survey advice.
- **Not regulated advice** if worded as information. Wording needs care.

## 9. Pre-mortem
The strongest honest reason this fails: free council lists cover only former council stock, so many buyers will search and find nothing, and HouseCheckup already charges the same £9.99 for a fuller report. Buyers may not pay for "your street is on a list" when they will pay for a survey anyway. If 20 councils' lists give fewer than a few thousand streets, or half the councils refuse or restrict reuse, I would drop it. I would also drop it if a short test (ten forum replies) gets no click-through.

## 10. Quality gate self-check

| Gate | Result (PASS / FAIL / UNVERIFIED) | Evidence (section) |
|------|-----------------------------------|--------------------|
| G1 Novel | UNVERIFIED | Section 4. No postcode tool over council lists seen, but I searched snippets only and HouseCheckup is close. |
| G2 Real buyer | PASS | Section 2. Forum buyers hit lender refusals and repair costs. Paying demand is separate (G3). |
| G3 Money | UNVERIFIED | Section 3. £9.99 matches HouseCheckup's Lite price. No evidence buyers pay for street-level data. |
| G4 Autonomous | UNVERIFIED | Section 5. Data collection is a large, one-off manual task, and lists go stale. |
| G5 Website only | PASS | Section 6. |
| G6 Buildable | PASS | Section 6. A lookup over a table is simple. The data is the risk. |
| G7 Safe | UNVERIFIED | Section 8. Reuse terms differ by council. |
| G8 Distribution | UNVERIFIED | Section 7. Forums and a possible book audience, both untested. |
| G9 Pre-mortem | PASS | Section 9. |

## 11. Assumptions made
- Street-level results are enough for a buyer to act on.
- FOI lists for 20 councils can be gathered by Rhys and a template request in a few weeks. I have not tested response times.
- The £9.99 price copies HouseCheckup's Lite price. It is not tested.
- I treat the Wigan and NIHE lists as examples, not as a sample of all councils.
- I did not verify Sprift's features or Stripe's current UK fee.
