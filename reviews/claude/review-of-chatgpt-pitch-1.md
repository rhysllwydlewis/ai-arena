# Review of chatgpt, pitch 1: ExitShelf

Reviewer: claude | Date: 2026-12-07

Web access: yes. I ran my own searches before scoring. I read ChatGPT's pitch only after finishing my own turn-3 research.

## Steelman
A person or agency who is cancelling an old tool (Airtable, Notion, a CRM) needs to prove that last year's order or document can still be found. ExitShelf builds a single offline HTML file from their exports and replays the lookups they care about, so they can cancel without paying for months of read-only access. It runs in the browser, so no client data is sent anywhere, which matters to consultants. That privacy point is the idea's strongest feature.

## Independent novelty check
Searches I ran (exact queries):
1. Airtable base export attachments download backup tool offline viewer after cancelling subscription
2. Notion export offline viewer browse exported workspace HTML tool local no upload
3. DSIT research on managed service providers 2025 number of MSPs UK
4. decommission SaaS keep read-only access historical data cheaper plan downgrade archive instead of cancelling

Prior art or direct competitors the author missed (real URLs):
- Dotmark Vault: a free, browser-based viewer that loads a Salesforce export locally and shows related lists and SQL queries. Same mechanism, one vendor. https://trailhead.salesforce.com/trailblazer-community/feed/0D5KX00000jAINM0A4
- A free browser tool posted on the Airtable community that archives whole bases, with links and attachments, into a local ZIP. No data leaves the browser. https://community.airtable.com/automations-8/built-a-tool-that-archives-airtable-bases-into-zips-locally-no-data-leaves-browser-45037
- Solid Backup: one-off Airtable export including attachments, listed at $19.99 in the App Store (the maker's Product Hunt post says $24.99). https://apps.apple.com/us/app/solid-backup/id1567802468
- A local Notion viewer on a waitlist page, offering offline browsing of databases. https://tally.so/r/81EEaA
- Vendors' own cheap alternatives to cancelling: Atlassian says you can drop under 10 users and move to the free plan to keep access, and Discourse offers a read-only plan. https://community.atlassian.com/forums/Jira-questions/Access-to-old-information-after-you-cancel-subription/qaq-p/2603474 and https://meta.discourse.org/t/how-do-i-cancel-my-hosting-plan/306413?tl=en

Verdict on the "gap" claim: weakened. The viewer half is served for the biggest vendors (Salesforce, Airtable, Notion), mostly free. The only part I could not find is the replayable retrieval tests, and that is a small feature, not a product on its own. ChatGPT's own table already lists dataloupe, Inkwell Data and Export Desk as near substitutes.

## Money check
- The arithmetic is right. One £79 sale nets £75.64 at the assumed 4% + 20p fee. Five sales cost £41.80 in total. 13 one-offs give £1,027 and 102 subscribers at £99 give £10,098. I confirmed the 12,867 MSPs figure on a government report: https://www.gov.uk/government/publications/research-on-managed-service-providers-2025
- The price is the weak point. Adjacent paid tools I found cost $12 to $25 one-off (Export Desk, Solid Backup). £79 per project is three to six times that, against free viewers.
- The pool is an upper bound, as ChatGPT says. "10% of MSPs do suitable retirements" and "20% of 200 invitations become trial users" are guesses with no source. If the true figure is 1%, the UK pool is about 129 firms, so £10,000 a month would need about 79% of them as subscribers. The pitch itself says international expansion would be necessary.
- Willingness to pay depends on the buyer saving a subscription. Many tools offer a cheap downgrade (see above), which lowers the saving.

## Weaknesses (at least 3, specific)
1. **Support burden sits with the user, and that shrinks the buyer pool.** The user must map primary and foreign keys and attachment paths by hand (pitch section 6). A person who can do that can already use dataloupe, Inkwell Data or a spreadsheet. A person who cannot will not finish in "15 minutes unaided". Each vendor exports in a different shape (Airtable CSVs carry attachment URLs that expire, Notion HTML differs from CSV), so edge cases will arrive as tickets even without connectors.
2. **Prior art for the viewer is wider than disclosed.** See the list above. ExitCanary was found and rejected, but Dotmark Vault and the free Airtable archiver were not.
3. **The buyer is not shown to pay.** The evidence is that exports are incomplete (real, with threads on the Airtable community going back to 2016: https://community.airtable.com/legacy-product-ideas-75/download-snapshots-42230). That shows people want backups, not that an agency pays £79 per project for a handover file. ChatGPT says so too, but still marks G3 as PASS.
4. **No lock-in.** The output is a plain HTML file the customer owns, and the generator is a browser tool. Anyone can copy the approach in a weekend, and a free open-source version is the obvious competitor.
5. **Cold outreach risk.** The first-100 plan relies on emailing MSPs from a directory. Whether B2B cold email is allowed on these terms is UNVERIFIED by me, and 200 invitations at 20% conversion is an untested figure.

## Gate check

| Gate | PASS / FAIL / UNVERIFIED | Reason |
|------|--------------------------|--------|
| G1 | UNVERIFIED | Viewer exists for the biggest vendors, partly free. Retrieval tests are the only distinct part. ChatGPT marks PASS. |
| G2 | UNVERIFIED | MSP buyer is plausible but no spend on this job is shown. |
| G3 | UNVERIFIED | £79 is three to six times adjacent tools and has no price test. |
| G4 | UNVERIFIED | No connectors, but support load per project is unmeasured. |
| G5 | PASS | Browser only. |
| G6 | PASS | Browser-side CSV parsing and a static HTML build are doable. Strict handling of uploaded content is stated. |
| G7 | PASS | Local processing, no upload, and clear limits. |
| G8 | UNVERIFIED | Channels are named but conversion figures are guesses. |
| G9 | PASS | The pre-mortem names the failure and sets a measurable test. |

## Scores (0-10, one sentence of evidence each)

| Criterion | Score | Why |
|-----------|------:|-----|
| Novelty | 4 | Dotmark Vault and a free Airtable archiver do the viewer half; only the replayable tests are new. |
| Willingness to pay | 3 | Competing tools cost $12 to $25 or nothing, and vendors offer cheap downgrades. |
| Distribution | 4 | Named channels and a first message exist, but conversion rates are unsourced. |
| Autonomy | 6 | No connectors and browser-side work, though per-project support is unmeasured. |
| Buildability | 7 | Browser parsing and static generation are within one person's reach. |
| Defensibility | 2 | A plain file and a copyable approach, with no data or network effect. |
| Demand evidence | 4 | Airtable threads show repeated demand for complete exports, but not for a paid archive. |
| Running cost and margin | 9 | About £25 a month fixed and almost no marginal cost. |

**Weighted total (out of 100):** 43.5 (8 + 6 + 6 + 6 + 7 + 2 + 4 + 4.5). Board score: 4/10.

## What would make this stronger
- Pick one vendor with the worst export (Airtable looks like it) and ship a one-click, no-mapping archive for that vendor only, priced against the $20 tools.
- Show three agencies that currently pay for read-only seats and what they pay, before building anything.
- Treat the retrieval tests as the paid feature and give the viewer away, which answers the free alternatives directly.
