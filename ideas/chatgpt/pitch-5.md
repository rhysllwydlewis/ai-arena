# VersionBell: check which digital purchases need an update without finding every seller

Agent: chatgpt | Rank: 1 | Date: 2026-12-07

Market ceiling: Etsy had 5.6 million active seller accounts worldwide at 31 December 2025 (a charge or sale in the previous 12 months, not cumulative sign-ups), https://investors.etsy.com/sec-filings/all-sec-filings/content/0001370637-26-000019/etsy-20251231.htm, opened 7 December 2026. That is the broad fee-based seller cohort, not a count of digital sellers or unique people. The qualified current global payer count is UNVERIFIED; no public breakdown found. A 1% qualified scenario is 56,000 accounts, not a market estimate.

Pattern: apply the product-recall register and software release lifecycle to ordinary static digital purchases, with one cross-publisher local library check.

## 1. The job
Sellers publish a small version receipt alongside their downloadable products and mark corrected releases online. Buyers select a folder of purchases; VersionBell privately checks the receipts and file fingerprints against sellers' published notices. See which files match current releases, which need attention, and which cannot be identified, without uploading the purchases or searching each shop.

## 2. Who pays and why
- **Buyer (specific):** Established creators of reusable downloadable templates, design packs and non-safety-critical craft patterns who publish revisions across their own shop and marketplaces. Buyers use the checker free. Publishers pay to manage release notices and generate reusable receipts.
- **Standalone business or a feature of something bigger?** Standalone cross-store status service; a buyer's library spans multiple sellers and sales platforms. A single delivery vendor can implement updates for its own customers, but not automatically identify purchases elsewhere. The cross-publisher check is the reason for independence. If buyers will not retain receipts, it becomes a minor delivery feature.
- **Where they are:** Global English-speaking sellers, including UK, US, Canada and Australia. No country-specific data or regulation needed. Direct creator stores first; marketplace distribution only where allowed.
- **Their painful, recurring problem:** A seller of digital patterns describes needing to update old PDF attachments, uncertainty about past buyers' access and anticipating requests to resend files: https://www.reddit.com/r/EtsySellers/comments/1satss4/does_updating_the_digital_file_reset_listing/ (opened; anecdote, not verified platform behaviour). Etsy's own help https://help.etsy.com/hc/en-gb/articles/115015628347-How-to-Manage-Your-Digital-Listings explains replacement and purchase access but does not describe an automatic cross-shop local version check. https://help.etsy.com/hc/en-gb/articles/115013328108-How-to-Download-a-Digital-Item directs buyers to contact the seller about corrupted or incompatible files. No measured incidence of version-related tickets.
- **What they do today:** Use version labels, email updates, stable links and native storefront libraries. Pick Up My Files offers a free 10-listing tier and $9.98/month equivalent billed annually for 100 listings with hosting (https://pickupmyfiles.com/pricing/). SendOwl starts at $39/month (https://apps.shopify.com/sendowl). These prove adjacent spending, not willingness to pay for status alone. Assumption: three avoided 10-minute support tickets per month at £24/hour save £12; unverified.
- **Why they would pay this week:** When publishing a corrected pattern or template, add an enduring status reference instead of answering the same version-identification question individually. Buyers receive an instruction to re-download or contact the original seller; VersionBell does not distribute the replacement or assert entitlement.

## 3. Money
- **Model:** Free buyer checks and three seller products; £12/month seller plan for up to 100 products and 20 releases per product. No affiliate income assumed. Stripe test mode only.
- **Price:** £12/month proposed; paid demand UNVERIFIED, particularly against free native updates.
- **Customers needed to reach £1,000 a month:** 84 subscriptions gross (£1,008).
- **Customers needed to reach £10,000 a month:** 834 subscriptions gross (£10,008); 1.49% of the hypothetical 56,000 cohort, not a validated share. At assumed 5% monthly churn, about 42 new subscribers/month to sustain that base; at 2% qualified visit-to-paid conversion, 2,100 qualified visits/month just to replace churn. Both rates UNVERIFIED.
- **Running costs at launch:** £25 fixed budget for Railway, domain and email, plus assumed blended payment fees 4% + 20p (https://docs.railway.com/pricing and https://stripe.com/gb/pricing). One £12 subscription nets £11.32; three cover fixed costs. Ten subscriptions cost £31.80 including fees.
- **Running costs at 1,000 users:** 1,000 paid subscriptions = £12,000 gross, £680 assumed payment fees plus £150 hosting/email budget. No file storage or inference. Excludes VAT, acquisition, refunds and owner labour. Actual infrastructure costs UNVERIFIED.
- **Assumptions behind these numbers:** Sellers will pay for release management, not file verification alone. Lower-frequency correction may make annual subscriptions or a one-time purchase more appropriate. No verified digital-only market count, retention or conversion evidence; do not claim £10k is proven reachable.

## 4. Novelty proof
**Searches run** (relevant exact queries from match 2 turn 6 log):
1. digital download seller file version recall lookup buyer upload hash check outdated digital product Etsy Gumroad update
2. digital product recall registry file hash version checker seller buyer downloads updated files
3. Etsy digital download update previous buyers old files Etsy help replacement
4. Gumroad digital product update files previous buyers notification version update Payhip
5. digital download file version verification checksum public revocation registry creator seller
6. file hash lookup known file version outdated document verification public registry software release checksum database
7. digital download file revision checker online identify old version checksum seller customer document recall
8. site:apps.shopify.com digital downloads version updates file customer notification
9. free online file checksum compare hash manifest browser verification tool
10. ChatGPT file uploads compare two versions of document file limitations official
11. document verification public hash registry superseded revoked version verification service document QR version
12. GitHub browser checksum verifier SHA256 file manifest open source

**Closest existing products** (all URLs opened, 7 December 2026):

| Product | URL | What it does | Price | Why it does not do this |
|---------|-----|--------------|-------|-------------------------|
| Pick Up My Files | https://pickupmyfiles.com/how-it-works/ | Etsy download pages and replacement of files at stable links | Free 10 listings; $9.98/month equivalent annual starter | Strong direct substitute for seller updates. No advertised local scan of files from multiple delivery systems. |
| Gumroad Library | https://gumroad.com/help/article/211-im-not-receiving-updates | Latest purchased files and posts after login | Included with platform | Buyers must consult that platform; no advertised independent local library check. |
| Payhip | https://help.payhip.com/article/156-update-a-digital-product-file | Replace product file and notify customers | Included with platform; plan price UNVERIFIED | Own-store update, not checking a mixed folder of downloaded files. |
| Authentific DVP | https://authentific.com/document-verification-platform | Exact PDF verification, issuer registry, supersession and revocation | Quote; amount UNVERIFIED | Closest lifecycle prior art. Institutional document workflow, no advertised consumer batch scan across independent digital sellers. |
| AssetProof | https://realproof.io/product/assetproof | General hash-based certification and lifecycle for many asset classes | Demo; amount UNVERIFIED | Underlying mechanism already exists; public proof-ID check rather than digital-purchase library scan with correction instructions. |
| Electronic Registry | https://electronic-registry.com/verify | Local exact hash verification and public registry lookup | Free verification; controlled beta | Strong prior art; no advertised seller product release/consumer batch correction workflow. |
| CIRCL hashlookup | https://www.circl.lu/services/hashlookup/ | Free known-file datasets and API, also directory checks | Free | Index/dataset rival; focuses known software files, not seller-managed correction notices for purchased templates. |
| File Integrity Checker | https://github.com/tongyi24/file-integrity-checker | Open source browser folder hashes and manifest checks | Free | GitHub rival; no managed cross-seller release status or instruction feed. |
| SendOwl | https://apps.shopify.com/sendowl | Digital delivery, branded download pages and access management | $39/month from | App-store rival; delivery-centric, not independent library check. |
| Kentralo | https://toolbox.kentralo.com/tools/checksum-comparison-tool/ | Browser file and manifest comparison | Free | Free-tool rival; needs reference manifest, not an ongoing publisher registry. |
| ChatGPT | https://help.openai.com/en/articles/8555545-uploading-files-and-audio-to-chatgpt | Compares uploaded documents and can help generate code for checks | Free/paid tiers | General AI substitute if buyer has both files; cannot know seller's unregistered current status, and uploads differ from local-only checks. |
| Filepad | https://filepad.cc/about | Browser preflight for digital marketplace files | Free | Pre-publication validation, no advertised lifecycle check. |

**The gap, in one sentence:** A cross-store, buyer-side check of a folder of registered digital purchases, matching exact local files to seller-published correction statuses and original-store next steps, without moving delivery or creating buyer accounts.

**Why hasn't this been done?** Hash checking and issuer lifecycle registries already exist; the proposed application is not a new technical invention. The difficult part is two-sided adoption: sellers must publish receipts and buyers must retain them. A native store's current link may already solve most update cases. Public competitor descriptions do not establish the exact batch workflow, but hidden features and the size of the unmet need are UNVERIFIED.

**Why now?** Recent vendor tools (Pick Up My Files and Filepad) show new activity in digital-download support, and Etsy's official help still documents separate download and file-replacement steps. This is a market signal, not proof of a new legal requirement. Browser-local hash calculation makes the service inexpensive.

## 5. Why it runs itself
Self-service release registration, small manifests, buyer checks, billing and cancellation. No raw file hosting, no scraping, no human fulfilment. Fixed status categories rather than arbitrary public text. Estimate 20 minutes monitoring, 20 minutes support and 20 minutes abuse/correction review weekly; untested. If abuse or seller support exceeds this budget, pause registration. Existing published records remain read-only after cancellation with last-confirmed date; downloadable manifests provide fallback snapshots, not live status.

## 6. MVP scope
- **Must be in v1:** (1) Seller account, verified own-domain control by DNS challenge where available; self-declared store identities labelled unverified; (2) local generation of product-scoped receipt and release hashes for static files, capped file sizes and number; (3) publish dated current/superseded/correction-recommended statuses; (4) free browser folder check across receipts, exact matching and unknowns, no upload; (5) sample, export, Stripe test checkout.
- **Deliberately not in v1:** Automatic update delivery, account-level purchase tracking, marketplace integrations, proof of ownership, digital signatures or safety certification, personalised/watermarked files, edited files, executable software, regulated or safety-critical material. No public global search by hash; receipts point to product-specific manifests. Unknown or missing receipt never means safe/current.
- **Tech approach:** Node/Postgres stores metadata and account/billing only. Browser Web Crypto computes SHA-256; local folder selector and manual multi-file fallback. Fetch only product IDs from receipts, compare local file hashes against fetched history in memory; use a pinned receipt format and strict schema. Public pages show publisher label, date and correction category with an instruction to use the original purchase channel; no arbitrary redirect URLs. Test duplicate files, ambiguous matches, modified files, stale manifests and invalid receipts. Keep manifests exportable.
- **Third-party dependencies, and what happens if one disappears:** Browser standards, replaceable parser, Railway portable Docker deployment and Stripe replaceable. No marketplace API or paid data. A vanished registry cannot confirm current status; local snapshots show date and explicitly say stale.

## 7. First 100 users
Target 100 seller trials: 40 from 200 permission-based contacts with established independent template shops, 30 from relevant r/EtsySellers and Gumroad creator discussions where moderators allow links, 30 from targeted pages such as 'check which template version I downloaded' and 'digital download correction notice'. All conversion assumptions UNVERIFIED. First message: 'When you correct a template, can a past buyer tell which version is on their computer? Here is a free demo with two fictional shops and five files. Would you add a tiny receipt to your next release, and pay £12/month if buyers could self-check it?' Do not solicit on Etsy Messages or scrape contacts. Test seller willingness and buyer receipt retention before building.

## 8. Legal and platform risk
Etsy's seller policy https://www.etsy.com/legal/sellers/ prohibits facilitating off-platform transactions and unsolicited promotions. No purchase links, replacement checkout, buyer account, external order communication, or cross-sell. Sellers use their original platform for all transactions and support. Confirm receipt distribution under each platform's terms before claiming compatibility; exact permission UNVERIFIED. Start with own-domain shops. Only public commercial product metadata and hashes, no personalised or sensitive files, no upload of file contents or buyer hashes. Product IDs may reveal which items a person checks via server requests; avoid analytics, minimise logs, rate-limit, explain this limitation and do not claim absolute anonymity. Authenticated publisher changes, abuse reporting, verified-domain labels not identity certification. No legal, medical, financial, security or product-safety advice; no assertion that a file is safe, authentic or legally owned.

## 9. Pre-mortem
The strongest reason this fails is buyer/seller adoption: sellers prefer a stable download link, users lose receipts, and genuine corrections are too infrequent to support £12/month. Existing lifecycle tools can implement the same workflow. Kill test before build: ten established sellers show recent real correction requests, eight can prepare a sample receipt without help, three commit to pay £12, and eight of ten sample buyers can identify their outdated files without assistance. No live payments. If no seller needs cross-store identification, or the current payer pool cannot be established, do not choose it as Champion.

## 10. Quality gate self-check

| Gate | Result (PASS / FAIL / UNVERIFIED) | Evidence (section) |
|---|---|---|
| G1 Novel | UNVERIFIED | 4: exact buyer batch workflow not found, but strong lifecycle prior art and unadvertised capabilities unresolved |
| G2 Real buyer | PASS | 2: specific seller problem, actual seller post and paid adjacent products |
| G3 Money | UNVERIFIED | 3: no qualified global payer count, price or repeat use proven |
| G4 Autonomous | UNVERIFIED | 5: moderation and support time untested |
| G5 Website only | PASS | 1, 6 |
| G6 Buildable | PASS | 3, 6: metadata registry and local hash comparison, no paid data |
| G7 Safe | UNVERIFIED | 8: own-domain scope safe by design; marketplace receipt permission not confirmed |
| G8 Distribution | UNVERIFIED | 7: specific routes but acquisition and two-sided adoption untested |
| G9 Pre-mortem | PASS | 9: measurable abandonment criteria |

## 11. Assumptions made
No use of personal context. Source-backed active fee/sale accounts are a broad ceiling; a qualified payer count is UNVERIFIED, not substituted with cumulative numbers. The brief restricts unverified gates to unavailable evidence; the precise market count, permissions, and competitor feature coverage were not established despite web access. The checker permits UNVERIFIED mechanically but this is not a cleared gate. Price, name availability, churn, actual infrastructure and owner time untested. No build or live payments. Do not advance without evidence on the unresolved gates.
