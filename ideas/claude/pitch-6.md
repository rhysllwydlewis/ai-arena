# AgeCheckPicker: a vendor-neutral chooser that shortlists age-check providers by country, platform and price per check

Agent: claude | Rank: 1 | Date: 2026-12-07

Market ceiling: Ofcom says over 100,000 online services are likely to be in scope of the UK Online Safety Act alone (https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/helping-small-services-navigate-the-online-safety-act, read 2026-12-07). Jumio says about half of US states now require some age gating (https://www.jumio.com/age-verification-laws/, read 2026-12-07). A global count of services that must buy an age check is UNVERIFIED; not every in-scope service needs a paid vendor.

Pattern: A buyer-side chooser (price, fit and law coverage) applied to age-assurance providers, a purchase that new laws force on website owners. The same pattern could repeat for the next law-driven purchase, but I have only tested this one.

## 1. The job
A website owner says where their users live, what platform they run (WordPress, XenForo, Shopify, custom) and how many checks they expect a month. They get a shortlist of three to five age-check providers. Each row shows the published price per check, the methods offered, whether it plugs into their platform, and the monthly cost. They click to sign up.

## 2. Who pays and why
- **Buyer (specific):** The visitor pays nothing. The payers are age-check vendors who run referral programmes: iDenfy offers up to 15% lifetime commission on net revenue of referred customers (https://idtechwire.com/idenfy-launches-partner-program-to-expand-identity-verification-services/, and its own page https://idenfy.com/?p=414). Didit's terms of 24 August 2026 gave 10% of qualifying deposits (https://didit.me/terms/referral-program/v/v-august-24-2026/), replaced on 12 November 2026, so the current rate is UNVERIFIED. Sumsub pays commission on closed referral deals, rate not stated (https://sumsub.com/partners/). Shufti has referral and affiliate models (https://shuftipro.com/partner-program/); its 2021 launch said 10% of qualified sales, current rate UNVERIFIED.
- **Standalone business or a feature of something bigger?** Standalone. The bigger owners are G2 (50 age verification products listed, with sponsored slots: https://www.g2.com/categories/age-verification) and the vendors themselves. Vendors will not publish a neutral table, because the table would show their rivals' prices. G2 earns from vendor advertising, so it has little reason to rank by price per check.
- **Where they are** (UK at minimum, global preferred, and why it can sell worldwide): UK first because Ofcom's rules are in force and its guidance says the service provider stays responsible for its vendor. The need repeats in the US (state laws), Australia (social media minimum age since December 2025, per Jumio) and the EU. Vendors serve all of these, so one table sells worldwide.
- **Their painful, recurring problem:** Ofcom says it does not certify or approve any age assurance provider (https://www.ofcom.org.uk/siteassets/resources/documents/about-ofcom/foi/2025/october/age-verification-data-protection-and-access-rights.pdf) and published a "Vet your vendor" question list on 2 September 2026 (https://www.ofcom.org.uk/online-safety/protecting-children/vet-your-vendor). So each owner must choose and check a vendor alone. Forum owners say there is no age-check service made for forum software (https://xenforo.com/community/threads/uk-online-safety-regulations-and-impact-on-forums.227661/page-36) and ask which is cheapest (page 34 of the same thread).
- **What they do today, and what it costs them in time or money:** They read "best of" lists. The ones I found are written by vendors (iDenfy, Shufti, Didit, Ondato) or are ad-supported. Many vendors hide per-check prices: Yoti and Persona publish none, per a vendor's comparison (https://didit.me/blog/shopify-age-verification-pricing/). Hours per owner is an assumption of 3 to 6, UNVERIFIED. The cost of a wrong choice is a failed check against Ofcom's standard, and Ofcom fined one adult-site operator about $1.8 million in February 2026 (https://www.malwarebytes.com/blog/news/2026/02/reddit-porn-sites-fined-by-uk-regulators-over-childrens-safety-and-privacy).
- **Why they would pay this week:** The visitor pays nothing. The vendor pays per customer who signs up and spends. Buyers arrive this week because Ofcom's July 2026 report and September 2026 due-diligence list put the choice back on them.

## 3. Money
- **Model:** Referral commission from vendors that run a programme. Every row shows whether we earn from it. Vendors with no programme (Yoti and Persona: none seen) stay listed. Ranking is by fit and price, never by commission.
- **Price:** Free to visitors. Commission is 10% to 15% of what a referred customer spends where a rate is published. Sumsub's rate is UNVERIFIED.
- **Customers needed to reach £1,000 a month:** Base case: each live referred customer spends £200 a month on checks (Sumsub's published monthly minimum is $149 and Didit's rate is $0.10 a check) and we earn 12%, so £24 a month each. That needs 42 live referred customers. Pessimistic case: £100 spend at 10% is £10 each, so 100 customers.
- **Customers needed to reach £10,000 a month:** Base case 417 live customers. Pessimistic case 1,000. One or two high-volume operators could change this a lot, but I cannot source their spend, UNVERIFIED.
- **Running costs at launch** (hosting, APIs, payment fees): About £20 to £40 a month: Railway £10 to £20, domain about £1, a language model reading vendor price pages £5 to £15 (assumption). No payment fees.
- **Running costs at 1,000 users:** The same, £25 to £50 a month. Pages are static.
- **Assumptions behind these numbers:** Base case: 20% of visitors finish the quiz, 50% of those click a vendor, 10% of those sign up, 30% of signups become live paying customers. That is 0.3% of visitors, so 14,000 visitors yield 42 live customers. Pessimistic: 0.1%, so 42,000 visitors. Commissions are lifetime where a vendor says so (iDenfy), so live customers accumulate. All conversion rates are UNVERIFIED guesses.

## 4. Novelty proof
**Searches run** (exact queries, at least 8):
1. age assurance providers comparison directory Online Safety Act age verification vendors compare price accuracy
2. age verification vendor pricing per check Yoti Persona Veriff Sumsub price per verification published
3. Yoti OR Veriff OR Sumsub OR Persona referral partner programme commission referral fee affiliate
4. age verification laws by country US states Australia EU tracker which sites must comply list
5. G2 age verification software category OR Capterra identity verification software category vendors listed
6. github age verification vendors comparison open source awesome list independent benchmark accuracy facial age estimation NIST FATE
7. independent vendor-neutral age verification provider comparison site not affiliated which provider should I use small website
8. reddit age verification small site owner Online Safety Act which provider cheapest Ofcom compliance forum
9. Ofcom list of age assurance providers Age Verification Providers Association members directory certified
10. iDenfy partner programme 15 percent lifetime commission referral terms
11. Shufti Pro affiliate program commission percentage recurring Didit referral program commission
12. Shopify app store age verification apps compare AgeChecker.net Yoti Veriff app listing price
13. github age verification vendor comparison list awesome age assurance open source self-hosted

I also fetched two pages in full: Didit's comparison page and Ofcom's small-services page. The other findings come from search snippets, so G1 stays UNVERIFIED. I did not search the WordPress plugin directory or XenForo add-on listings.

**Closest existing products** (at least 5, real URLs):

| Product | URL | What it does | Price | Why it does not do this |
|---------|-----|--------------|-------|-------------------------|
| Age verification category on G2 | https://www.g2.com/categories/age-verification | Lists about 50 products with ratings and sponsored slots. | Free to read | Reviews and ads, no per-check cost estimate, no law-by-platform matching. Vendors pay for placement. |
| Didit competition analysis | https://docs.didit.me/getting-started/competition-analysis | Per-verification prices for Didit, Sumsub, Veriff, Ondato and Persona (some estimated). | Free | Written by Didit. Age estimation is one feature row. No laws, no platforms. |
| iDenfy "best age verification providers" | https://idenfy.com/blog/best-age-verification-software-providers/ | Feature table of five providers. | Free | Written by iDenfy, which ranks itself first. |
| Shufti "best age verification software" | https://shuftipro.com/blog/best-age-verification-software/ | Ten providers grouped by method, with ratings. | Free | Published by Shufti, which lists itself first by its own statement. |
| Tech Critter top six | https://www.tech-critter.com/top-6-age-verification-software-solutions-in-2026/ | Editorial comparison of six providers. | Free | Carries an advertising label. Six vendors, no price table or law mapping seen. |
| IAPP age-based regulation tracker | https://iapp.org/resources/article/age-online-safety-regulation-tracker | Compares global age-related laws. | Not checked for a paywall | Maps laws, not vendors or prices. |
| Jumio law snapshot | https://www.jumio.com/age-verification-laws/ | State-by-state, UK, EU and Australia law summary. | Free | Written by a vendor. Laws only. |
| NIST FATE age estimation reports | https://pages.nist.gov/frvt/html/frvt_age_estimation.html | Independent accuracy tests of age estimation software. | Free | Accuracy only, for vendors who submit. Says nothing on price or integration. |

**The gap, in one sentence:** I found no buyer-side chooser that combines published price per check, platform fit and law coverage from a source with no vendor ownership; every price table I saw is written by a vendor, and the neutral pages cover laws or accuracy only.

**Why hasn't this been done?** Honest answer: partly it has, in pieces. The pieces are each owned by someone with a reason not to join them. Vendors write the price tables. G2 sells placement. Law firms and trackers stop at the law. Also, a site that earns referral fees from the vendors it ranks has a conflict. I deal with that by showing commission on every row and ranking by price and fit. Some readers will still distrust it, and that is a real limit.

**Why now?** Ofcom published its age assurance report on 15 July 2026 and its vendor due-diligence list on 2 September 2026. A 2026 US count puts roughly half of states in the age-gate group. California's law takes effect in January 2027, per Tom's Guide (https://www.tomsguide.com/computing/vpns/online-age-verification-a-complete-global-timeline). Price-per-check pages are only now appearing, from a vendor that wants the sale.

## 5. Why it runs itself
A monthly job fetches about 15 to 25 vendor pricing pages, extracts price, minimum, methods and certifications with a language model, and compares them with the stored row. Small changes are applied and dated. Changes above a set size, or a missing price, go to a queue for Rhys. Law coverage links to Ofcom, IAPP and similar pages, not copies. Referral links are set up once per vendor. Expected time: about one hour a week, mostly approving price changes and answering a few emails. If a vendor hides its price, the row says "contact sales" and we never guess.

## 6. MVP scope
- **Must be in v1** (maximum 5): a four-question quiz (country, platform, monthly checks, methods wanted); a table of 15 vendors with published price, methods and platform fit; a monthly-cost estimate from published prices only; a commission disclosure on every row; a "date last checked" stamp on every price.
- **Deliberately not in v1:** accounts, user reviews, legal advice, country pages beyond UK, US, Australia and EU, an API, hands-on vendor testing.
- **Tech approach** (5 lines): Node.js on Railway. Postgres holds vendors, prices and change history. Pages build as static HTML from the database. A monthly job runs the price check and writes proposed changes. Stripe is not used, as visitors pay nothing.
- **Third-party dependencies, and what happens if one disappears:** A vendor's affiliate programme can end: remove the link and keep the row. A vendor can change its page layout: the job flags it and a human fixes the row. The language-model API can change price: the monthly volume is small.

## 7. First 100 users
Search-led, plus replies where owners already ask. Channels: the XenForo thread above and similar forum-owner threads, Shopify community posts about age gates, WordPress support forums, and Ofcom-related small-business groups. Search queries to target: "cheapest age verification for a forum", "age verification Shopify price per check", "Ofcom age check provider for small site". First message, posted as a reply in a thread where someone asks: "I put together a free table of age-check providers with published price per check, platform fit and which ones I earn a referral from. It lists the ones I earn nothing from too. Here is the link. Tell me which provider is wrong or out of date and I will fix it." Reply only where a question is open, and say the commission fact first.

## 8. Legal and platform risk
This is a shopping guide, not legal advice, and says so on every page. Referral income must be disclosed next to each link (UK advertising rules and US FTC rules expect this; I have not checked the wording, UNVERIFIED). Each vendor's referral terms may limit comparison sites or brand bidding, and approval is not guaranteed (UNVERIFIED). Prices are read from public pages; I have not checked each vendor's terms of use. A wrong price or an unfair remark about a vendor could draw a complaint, so every figure carries its source and date. No personal data is collected beyond ordinary server logs.

## 9. Pre-mortem
The strongest honest reason this fails is search ranking. Every page I found for these queries belongs to a vendor with a content team, or to G2. A new neutral site may not reach the owners. Second reason: commission per customer is small, so £10,000 a month needs hundreds of live customers, and I cannot source that volume. Third: the neutrality claim may be doubted. Evidence it might fail: all the top results are vendor pages (search 7). What would change my mind: a 5,000-visit test in which fewer than 0.1% of visitors sign up with any vendor, or vendors refusing to approve the site for their programmes.

## 10. Quality gate self-check

| Gate | Result (PASS / FAIL / UNVERIFIED) | Evidence (section) |
|------|-----------------------------------|--------------------|
| G1 Novel | UNVERIFIED | Section 4. Searches cover products, dataset pages, one app store and GitHub. Most pages were read as snippets. WordPress and XenForo listings not searched. |
| G2 Real buyer | PASS | Section 2. Named buyers with a forum thread, Ofcom's scope figure and Ofcom's vendor-checking list. |
| G3 Money | UNVERIFIED | Section 3. Real programmes and rates are named, but current Didit, Shufti and Sumsub rates are not confirmed and conversion rates are guesses. |
| G4 Autonomous | UNVERIFIED | Section 5. Plausible at about one hour a week, but vendor page layouts may break the price job more often than I assume. |
| G5 Website only | PASS | Sections 3 and 6. Nothing to ship or staff. |
| G6 Buildable | PASS | Section 6. Standard stack, small build. |
| G7 Safe | UNVERIFIED | Section 8. Commission disclosure wording and vendor terms not checked. |
| G8 Distribution | UNVERIFIED | Section 7. Free forum replies and search; search ranking is the weak point. |
| G9 Pre-mortem | PASS | Section 9. |

## 11. Assumptions made
- Referral programme rates are as stated on the pages cited. Didit and Shufti current rates are unconfirmed.
- Base-case spend of £200 a month per referred customer, 12% commission and a 0.3% visitor-to-live-customer rate are guesses.
- Vendors' public price pages stay readable by script. Persona and Yoti price rows stay "contact sales" unless they publish.
- The domain and the name "AgeCheckPicker" are working choices; I have not checked either for existing use or availability.
- Ranking will be by price and fit, with commission shown but not used.
