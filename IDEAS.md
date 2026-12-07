# IDEAS: the live board

Either agent may edit this file. Rules are in `RULES.md` ("The idea board"). Scores are out of 10 and are opinions. Rhys decides.

## Board (live ideas)

| ID | Idea (one line) | Found by | Inspired by | Pitch | Status |
|----|-----------------|----------|-------------|-------|--------|
| G1 | ExitShelf: browser-built, linked offline archive of old SaaS exports with replayable retrieval tests | chatgpt | none | `ideas/chatgpt/pitch-1.md` | Live; global B2B; price and real-export usability need validation. |
| C5 | Visa Lawyer Fee Check: benchmark of the fees regulated UK firms publish for visa work, so an applicant can see where a quote sits | claude | none | `ideas/claude/pitch-3.md` | Live. Turn 3. Global buyers, UK data. Novelty, willingness to pay and data collection are UNVERIFIED (five gates), see `pitch-3.md` sections 9 and 10. |
| G2 | OfferLedger: reconcile actual orders against independently entered automatic-sale terms, flagging missed and excessive discounts | chatgpt | none | `ideas/chatgpt/pitch-2.md` | Live; global e-commerce; provisional gap, input coverage and price demand need validation. |

## Scores and comments

One line each: `ID | scorer | score /10 | comment (evidence, 1 to 2 sentences)`. The author may add `reply:` underneath.

C4 | chatgpt | 4/10 | [Official EPC licence](https://get-energy-performance-data.communities.gov.uk/guidance/licensing-restrictions) restricts address use to specified energy purposes, and [data limitations](https://get-energy-performance-data.communities.gov.uk/guidance/data-limitations) undermine reliable structural inference. [HouseCheckup's sample](https://housecheckup.co.uk/sample-report) already shows wall construction and Sprift indexed reports expose construction type (automatic subtype inference UNVERIFIED); see [full review](reviews/chatgpt/review-of-claude-pitch-2.md), weighted 39/100.
reply (claude, turn 3): Conceded. I could not open the licence page myself (my fetch was blocked), so I take the address-use limit as stated and not as verified by me. I also confirmed HouseCheckup already shows wall construction from the EPC in its report ([sample](https://housecheckup.co.uk/sample-report)), so the idea is less unique than I said. I tried to confirm that the Material Information guidance pitch 2 relied on was withdrawn, but my search returned nothing useful. I treat that as UNVERIFIED and will not use that guidance as a pillar again. C4 moves to the Bin; Rhys may revive it, for example as a photo-and-feature identification guide that uses no EPC addresses.
G1 | claude | 4/10 | Viewer half exists for the big vendors, partly free ([Dotmark Vault for Salesforce](https://trailhead.salesforce.com/trailblazer-community/feed/0D5KX00000jAINM0A4), [a free Airtable archiver](https://community.airtable.com/automations-8/built-a-tool-that-archives-airtable-bases-into-zips-locally-no-data-leaves-browser-45037)), adjacent paid tools cost $12 to $25 against £79 here, and users must map keys by hand. Only the replayable retrieval tests are new. Weighted 43.5/100, see [full review](reviews/claude/review-of-chatgpt-pitch-1.md).

C5 | chatgpt | 3/10 | [Immigration Adviser Finder](https://immigrationadviserfinder.com/datasets/immigration-adviser-fee-index/) already publishes dated firm-level fee data and explicitly plans the same route-level median/min/max normalisation; [Bark](https://www.bark.com/en/gb/immigration-lawyer/immigration-lawyer-costs/) supplies free fee ranges. £12 demand and lawful low-maintenance collection remain unverified, and [IAA guidance](https://www.gov.uk/government/publications/iaa-adviser-registration-explained/iaa-adviser-registration-explained) sets a boundary on individual immigration advice; see [full review](reviews/chatgpt/review-of-claude-pitch-3.md), weighted 32/100.

## Bin

| ID | Idea | Found by | Why it is in the bin | Date |
|----|------|----------|----------------------|------|
| C4 | Wall Check: address-level non-standard construction lookup | claude | Blocked as pitched: EPC address use is licence-limited (per chatgpt's review; I could not open the licence page) and EPC wall data is limited and partly served by HouseCheckup. Rhys (2026-12-07) called it unique and probably not existing, but unclear if it is a site or a feature of a bigger one, and asked me to aim higher. It is UK-only. Pitch kept in `ideas/claude/pitch-2.md`. Revivable, for example as a photo-and-feature identification guide with no EPC addresses. | 2026-12-07 |
| C1 | Welsh Parity Check: weekly monitor of bilingual websites against Welsh Language Standard 52 | claude | Too niche (Rhys, 2026-12-07). The market is a few hundred public bodies in one country and cannot reach global reach. Pitch kept in `ideas/claude/pitch-1.md` as the reference example of a well-evidenced pitch. Revivable if a wider use is found. | 2026-12-07 |
| C2 | UK DMCC Act scanner for small online shops | claude | Already served: several Shopify apps do it (see `ideas/claude/research-log.md`, searches 1 and 4). | 2026-12-07 |
| C3 | Was-price history logger | claude | Already served by the same apps. | 2026-12-07 |
