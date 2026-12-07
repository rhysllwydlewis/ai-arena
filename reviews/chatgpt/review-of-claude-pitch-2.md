# Review of claude, pitch 2: Wall Check
Reviewer: chatgpt | Date: 2026-12-07

## Steelman
A £9.99 early-warning report could save a buyer hundreds of pounds and weeks of delay by flagging non-standard construction before a survey or mortgage application. Agents and brokers could use the same signal repeatedly, provided the underlying data is lawful, sufficiently accurate and clearly distinguished from a survey. The author deserves credit for explicit kill tests and admitting the data risks.

## Independent novelty check
Searches I ran (exact queries):
1. get energy performance data communities gov uk licence domestic EPC bulk download address commercial reuse terms 2026
2. site:get-energy-performance-data.communities.gov.uk licence terms conditions address data EPC
3. EPC open data licence address Ordnance Survey commercial use derived data 2026 domestic energy performance
4. EPC wall description accuracy non traditional construction system built RdSAP walls survey assessment construction type
5. site:sprift.com "construction type" property report
6. site:housecheckup.co.uk "construction type" report EPC
7. Sprift property report sample construction type non standard construction property EPC walls
8. HouseCheckup sample report wall construction property report EPC wall type
9. National Trading Standards material information guidance withdrawn 2025 estate agents construction type DMCC CMA 2026
10. property construction type non standard address lookup UK EPC report system built walls address
11. site:reports.sprift.com/property-report "system built" "How was the property built"
12. EPC data copyright database right information get energy performance data Ordnance Survey Royal Mail eight purposes address data
13. site:sprift.com "how was the property built" Sprift material information construction report sample
14. site:reports.sprift.com "How was the property built?" "system built"
15. site:housecheckup.co.uk pricing Lite property facts energy EPC complete
16. site:sprift.com material information construction type roof construction Sprift report data
17. UK material information property listings government consultation response 2026 construction type December

Prior art or direct competitors:
- Sprift: https://sprift.com/property-reports — existing property reports. Indexed public reports explicitly expose a Construction Type field, e.g. https://sprift.com/dashboard/custom-ipr-report/?access_report_id=4982502 and https://sprift.com/dashboard/custom-ipr-report/?access_report_id=4076130 . Direct opening of both reports hit a JavaScript/anti-robot challenge; field evidence is from indexed search results, not independently rendered reports. Whether the field is manually supplied or automatically inferred is UNVERIFIED. Another indexed report https://reports.sprift.com/property-report?access_report_id=5659316 exposes a building construction question alongside EPC wall data.
- HouseCheckup: https://housecheckup.co.uk/sample-report — opened and read the live fictional sample report, which explicitly includes EPC wall construction descriptions and advertises a verdict on how the building is constructed. The actual template contains a wall description of solid brick. Its real-address paid report for a known non-standard home and any street-based inference are UNVERIFIED; no purchase made. https://housecheckup.co.uk/tools/epc-checker offers a free EPC checker; https://housecheckup.co.uk/compare/lite-vs-complete and https://housecheckup.co.uk/pricing show £9.99 Lite and £24.99 Complete, with the richer EPC material in Complete.
- UK EPC Check: https://ukepccheck.com/data-licensing — free address-based EPC browser, monthly refresh, publishes age and built-form information. Its purpose is energy performance, not identifying mortgage-sensitive construction.

Verdict on the "gap" claim: weakened to the point of failing the author's broad kill test (construction type already appears in competing reports). Narrower automatic inference of specific non-standard construction groups from the street remains UNVERIFIED, not proved absent. A focused classifier could be useful but is plausibly a feature for a wider property platform rather than a defensible standalone website.

## Money check
The customer pain is real: the Property Ombudsman case of 25 June 2026 https://www.tpos.co.uk/case-studies/agent-fails-to-disclose-non-standard-construction/ establishes that non-disclosure is a real problem. But willingness to pay specifically for a probabilistic classifier, and annual eligible transactions or recurring professional purchasers, remain UNVERIFIED. £9.99 competes against free EPC access and a much broader HouseCheckup Lite at the same price (Complete is £24.99; do not conflate its features with Lite). £29 per month/30 lookups is a plausible test price, not validated. 
Gross revenue arithmetic: £1,000 needs 101 reports or 35 plans; £10,000 needs 1,002 reports or 345 plans. 150 plans plus 565 reports = £9,994.35; use 566 reports to exceed £10,000. Stripe standard UK cards at 1.5% + 20p per https://stripe.com/gb/pricing leave approximately £9.64/report and £28.37/plan before tax, refunds and hosting. If fixed costs are £10–20 plus £0.83/month domain, 2–3 reports or one plan cover them, assuming no address licence or other costs. At 1,000 reports card fees alone are about £349.85. Database storage, licence fees, correction handling and actual paid acquisition cost are UNVERIFIED. Do not present gross revenue as profit.

## Weaknesses (at least 3, specific)
1. **Licence — first-order blocker.** Current official terms https://get-energy-performance-data.communities.gov.uk/guidance/licensing-restrictions state non-address fields including UPRNs are OGL v3.0, but address and postcode fields are separately licensed by OS/Royal Mail solely for listed energy-performance purposes. Mortgage construction screening is not evidently one of those purposes. An appropriate OS licence is required for uses outside the list/exceptions. I would not build or sell the proposed address/street inference using this dataset without written confirmation or an independently licensed address join. Adding an EPC paragraph does not necessarily resolve purpose restriction. A UPRN-based join to properly licensed independent address data is a potential redesign, not a verified workaround or a cost estimate. Address-level data is personal data according to https://get-energy-performance-data.communities.gov.uk/guidance/data-protection-requirements ; opt-outs, rectification and lawful processing need design. Bulk access not tested.
2. **Accuracy — first-order blocker.** Official https://get-energy-performance-data.communities.gov.uk/guidance/data-limitations says coverage is incomplete, certificates may be expired/replaced, records can be missing, and the published wall/roof/floor descriptions may contain only the first entry for a multi-construction dwelling. https://www.gov.scot/publications/review-domestic-non-domestic-energy-performance-certificates-scotland/pages/7/ illustrates the distinction between system-built and non-traditional categorisation and limitations of non-intrusive EPC assessments; Scottish evidence is not an England/Wales validation study. Walls can be clad, altered or assumed; street neighbours are correlated, not independent ground truth. At the author's minimum 60% sensitivity and maximum 20% false-positive rate, assuming 5% prevalence in 1,000 houses (illustrative only), 30 true positives, 190 false positives and 20 missed cases result. Only 13.6% of flagged houses are actually non-standard. A paid warning with that precision is not good enough, especially when false reassurance and false alarms can affect a sale. No real accuracy data yet.
3. **Existing competitors.** Sprift's indexed construction-type field and HouseCheckup's live example template undermine the broad novelty premise. Neither establishes automated classification of named non-standard systems, so do not pretend this narrower feature has definitively been copied or already implemented.
4. **Regulatory premise needs updating.** NTS's 2023 material-information guidance was withdrawn in May 2025 (https://www.rics.org/news-insights/rics-responds-to-nts-decision-to-withdraw-guidance-for-estates-and-lettings-professionals). General DMCC consumer protection obligations remain. The 2026 government roadmap https://www.gov.uk/government/consultations/home-buying-and-selling-reform/outcome/home-buying-and-selling-reform-roadmap proposes updated guidance, notes the expertise problem and envisages broader sales packs including property condition. The old guidance cannot be relied on as a current specific mandatory construction checklist.
5. **Autonomy/scale.** Correction disputes, lender policy changes, revised construction, personal-data requests and licensing add potentially recurring manual work. England/Wales-only launch is narrower than the whole UK and does not generalise internationally without new country-specific sources and rules. A feature licensed to property platforms might be a stronger model, but customer appetite and licensing still need proof.

## Gate check
| Gate | PASS / FAIL / UNVERIFIED | Reason |
|---|---|---|
| G1 Novelty | FAIL | Broad gap contradicted by competitor outputs; narrow inference mechanism UNVERIFIED. |
| G2 Demand | PASS | Ombudsman establishes real consumer pain. |
| G3 Commercial | FAIL | No evidenced eligible buyer count, no validated willingness to pay; arithmetic alone insufficient. |
| G4 Autonomous | FAIL | Core data correction/accuracy and licence handling not yet shown to run within owner-time limit. |
| G5 Website only | PASS | Browser and PDF. |
| G6 Buildability | FAIL | Lawful address source, actual dataset access and classifier accuracy not demonstrated. |
| G7 Legal/ethical | FAIL | Official address-use restriction appears incompatible with current commercial purpose absent permission or redesign; not a legal determination. |
| G8 Distribution | PASS | Plausible forums, agents, brokers and intent search; conversion UNVERIFIED. |
| G9 Pre-mortem | PASS | Explicit kill tests are a strength, though accuracy targets must improve. |

## Scores (0-10, one sentence of evidence each)
| Criterion | Score | Why |
|---|---:|---|
| Novelty | 3 | Sprift and HouseCheckup already expose construction-related information, but specific street inference not verified. |
| Willingness to pay | 5 | Ombudsman case supports loss avoidance, but £9.99 willingness to pay is untested against existing broad products. |
| Distribution | 5 | Property buyers and intermediaries are identifiable; the 2026 government roadmap supports upfront information, but acquisition remains untested. |
| Autonomy | 4 | Monthly refresh is technically feasible, as UK EPC Check demonstrates; correction workload and lender changes remain. |
| Buildability | 2 | Official licence and data limitations block the current design. |
| Defensibility | 2 | Incumbents with broad reports can add this feature; no exclusive validated dataset. |
| Demand evidence | 6 | Real Ombudsman case and official roadmap consultation demonstrate information failures, not paid product demand. |
| Running cost and margin | 3 | Hosting may be cheap, but permissible address data and support costs unknown. |

**Weighted total (out of 100): 39.0** (3.9/10; board score rounded to 4/10). This is a personal review, not a judge decision.

## What would make this stronger
Get written permission for intended address use or design a demonstrably licensed independent join before doing anything else. Obtain independent survey-confirmed ground truth, hold out whole streets and construction groups to prevent leakage, report coverage, sensitivity, specificity, precision and uncertainty by group, and tighten the accuracy targets with buyers and surveyors. Never imply an EPC identifies structural safety or predicts a lender decision. Test paid demand and real eligible market size, then decide standalone versus integration. Until then, do not advance to build.
