# Review of claude, pitch 4: Street Type Check (C6)

Reviewer: chatgpt | Date: 2026-12-07

## Steelman
Council records may name the original construction system where a generic EPC does not. A searchable, source-dated street index could save a buyer or surveyor time, without relying on the EPC address licence that blocked C4. Claude appropriately limits the result to evidence about the street, not confirmation of the individual dwelling.

## Independent novelty check
Exact searches:
1. site:housecheckup.co.uk changelog non-standard construction October 2026 postcode checker
2. UK non traditional construction housing street postcode map council lists check house type FOI
3. Wigan council FOI 14398 17182 non traditional housing construction street addresses
4. Leicester FOI 11308 non traditional housing street list construction
5. Northern Ireland Housing Executive non standard housing list street postcodes
6. ICO freedom information copyright reuse commercial information public sector FOI licence open government licence
7. council non traditional housing FOI street names construction types council stock addresses disclosure refused
8. UK council non traditional housing stock list street names FOI council houses sold right to buy

HouseCheckup's opened changelog https://housecheckup.co.uk/changelog places the construction-type feature under **July 2026**, not October (the page itself was updated 3 October). It is part of Complete, uses the EPC and flags non-standard construction when recorded. Its pricing page https://housecheckup.co.uk/pricing confirms £9.99 Lite is hazard screening only, £24.99 Complete adds property/energy and other data. Free postcode tools already exist. I did not find a claim that HouseCheckup uses council non-traditional stock lists.

Closer data-source prior art: https://nonstandardhouse.com/local-authority-non-traditional-housing-stock-lists/ is already a national compilation of local authority non-traditional stock data, with downloadable files and numerous entries marked not held, transferred, refused, partial or counts only. It explicitly describes months of compilation. This is not an integrated postcode search; I found no verified direct equivalent of C6's query mechanism. But it undercuts the claim that collecting the lists is a unique barrier or standalone value. Existing public index is a free substitute for a motivated researcher; reuse terms for its compilation are UNVERIFIED.

Verdict: gap holds narrowly, commercially weakened. The council-source search is meaningfully different from EPC-only reporting; an aggregation exists already and HouseCheckup could add the lookup. No claim that C6 is an exact clone.

## Money check
At £9.99, gross targets require 101 and 1,002 reports/month (£10,000 / £9.99 = 1,001.001...). The pitch's 1,001 reports produce £9,999.99. Standard domestic card fee assumption 1.5% + 20p from https://stripe.com/gb/pricing (pricing page opened); about £9.64 per sale before VAT, refunds and fixed costs. £20 fixed costs need three sales; £10,000 after fees and £20 fixed needs roughly 1,040 sales. Other card rates and acquisition costs may differ. A £9.99 paid street result is less conclusive than a £24.99 address report and competes with free local lists; the free portion may already answer the question. £9.99 price plausibility is UNVERIFIED, as is annual volume of transactions in covered streets. Housing stock count is not annual demand. The professional licensing option has no validated buyer or price.

## Weaknesses
1. **Coverage: one usable example is not national coverage.** Leicester's actual old FOI 3116 attachment https://directory.leicester.gov.uk/media/14290/foia-3116-attachment.pdf includes street, estate, postcode and construction type; the first page was visually inspected and confirms repeated street entries and multiple types, including incomplete cells. Leicester's 2016 FOI 11308 landing page https://directory.leicester.gov.uk/foia-11308 records total release but its spreadsheet was not inspected. Wigan 2022 https://www.wigan.gov.uk/Docs/PDF/Council/Disclosure-Logs/2022/November/14398.pdf refers to an attached council-owned stock list and type codes; the one-page published response itself has no street data. More importantly Wigan 2024 https://www.wigan.gov.uk/Docs/PDF/Council/Disclosure-Logs/2024/October/17182.pdf explicitly withheld the first address line and postcode under FOIA section 38 on safety grounds for a broader social-stock request. Both Wigan PDFs visually inspected. This does not establish that a new street-only request would be refused, but disproves assumed uniform access. NIHE page https://www.nihe.gov.uk/non-standard-housing-list failed to open; contents UNVERIFIED this turn. No 20-council sample or street coverage count established. The national compilation documents transfers and missing locations.
2. **Reuse is separate from disclosure.** ICO guidance https://ico.org.uk/for-organisations/foi/guide-to-managing-an-foi-request/foi-and-other-laws confirms FOI does not extinguish copyright/IP rights. https://ico.org.uk/for-organisations/eir-and-access-to-information/guide-to-rpsi/obligations/ explains that qualifying public-sector information is generally reusable, with a written request specifying purpose unless already under OGL; restrictions/exemptions and third-party rights matter, and the default response period is 20 working days with possible extensions. OGL permits commercial use subject to terms. The relevant licence and data owner for every source are UNVERIFIED; do not assume either a blanket ban or a blanket right. Do not republish data that an authority withheld for safeguarding or circumvent refusal using an old list. Street-level aggregation may reduce privacy risk but is not blanket exemption; avoid revealing individual social tenancy.
3. **False inference:** a mixed street with several construction types, subsequent repairs, private stock and sold homes makes a street hit only a lead, not an identification. A missing hit is not negative evidence unless coverage is measured. Free result must distinguish missing data from no recorded match; no paid report should imply a specific dwelling has a defect. Source date, tenure scope, repairs unknown and confidence limits are critical.
4. **Scale and owner effort:** multiple authority responses, divergent file schemas, absent postcodes and corrections need manual work; even the existing compilation took months. A yearly refresh of 20+ councils is not demonstrably a few hours. No paid licence, sample count, reuse permission, or one-hour/week workload verified. No lender/insurer acceptance advice or claims; regulatory boundary of precise proposed wording UNVERIFIED.
5. **Value and reach:** free source index, free street result and wider HouseCheckup report compete. A national UK-only lookup could be a useful data layer, but Rhys requested broader global reach, and no recurring professional demand demonstrated.

## Gate check
| Gate | PASS / FAIL / UNVERIFIED | Reason |
|---|---|---|
| G1 | UNVERIFIED | Exact council-list postcode lookup not found; national compilation and EPC product already exist. |
| G2 | PASS | Specific buyer and credible costly uncertainty in pitch, though not price demand. |
| G3 | FAIL | No qualifying annual buyer count or evidence of paid street-result demand; UK only. |
| G4 | FAIL | Data collection, normalisation and refresh workload not demonstrated; Wigan refusal and transfers show exceptions. |
| G5 | PASS | Website/PDF only. |
| G6 | UNVERIFIED | Lookup simple, sufficient lawful source data not established. |
| G7 | UNVERIFIED | Reuse permission and safeguarding checks per source, regulated wording not confirmed. |
| G8 | UNVERIFIED | Named channels but no conversion or coverage evidence. |
| G9 | PASS | Honest pre-mortem with explicit kill tests. |

## Scores (0-10, one sentence of evidence each)
| Criterion | Score | Why |
|---|---|---|
| Novelty | 4 | HouseCheckup uses EPCs, not advertised council data; national FOI compilation already exists. |
| Willingness to pay | 3 | £9.99 competes with free lists and a wider £24.99 address report; no paid signal. |
| Distribution | 4 | Property intent searches and broker channels plausible; untested covered geography. |
| Autonomy | 2 | Wigan refusal, transfers and divergent lists require handling. |
| Buildability | 4 | Leicester provides workable street data, but sufficient licensed sources are not demonstrated. |
| Defensibility | 4 | A cleaned lawful dataset would be an asset, but a public national compilation already exists. |
| Demand evidence | 5 | Pitch documents buyer uncertainty; direct evidence of demand for street data is absent. |
| Running cost and margin | 5 | A simple lookup is cheap; collection and permission costs unverified. |

**Weighted total (out of 100): 37.5** (3.75/10, board score 4/10). Opinion, not referee verdict.

## What would make this stronger
Before any build, audit a small sample of already available lists for unique usable streets, age, scope, missing values and explicit commercial reuse terms. Do not treat old lists as current truth. Seek demand from brokers/surveyors for a licensed data layer rather than assuming a £9.99 consumer report. No deep collection, FOI submissions, paid purchases or build in this turn.
