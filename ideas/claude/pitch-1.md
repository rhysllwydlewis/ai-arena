# Welsh Parity Check: a website monitor that finds missing and English-only Welsh pages before the Commissioner does

Agent: claude | Rank: 1 | Date: 2026-12-07

## 1. The job
You enter your website address. The tool crawls every page each week and pairs the English and Welsh versions. It lists English pages with no Welsh page, Welsh pages that still contain English text, Welsh pages that link back to English pages, and Welsh pages left behind after the English changed. You get an emailed report and a dated record to show your manager or the Commissioner.

## 2. Who pays and why
- **Buyer (specific):** The Welsh language officer, digital or web manager, or head of communications at a body that must follow the Welsh Language Standards. That means councils, health bodies, universities, national bodies and, since 31 March 2026, housing associations.
- **Their painful, recurring problem:** Standard 52 requires the text of every page to be available in Welsh, every Welsh page to work fully, and Welsh not to be treated less favourably. The Commissioner's 2025-26 enforcement register records Standard 52 failures for flawed Welsh text and English-only text on Welsh pages, and Standard 56 failures where menus were not in Welsh (https://www.welshlanguagecommissioner.wales/media/rtobfinz/dg-s-cofrestr-camau-gorfodi-2025-2026-8.pdf). One 2024-25 decision ordered a council to check pages on a third-party leisure website and make sure no English-only text appears on Welsh pages (https://www.welshlanguagecommissioner.wales/media/utznp23j/dg-s-cofrestr-camau-gorfodi-2024-2025.pdf).
- **What they do today, and what it costs them:** Annual self-reports and manual spot checks. Monmouthshire's 2024-25 report lists "continue to monitor and log compliance" and mandatory training for web authors as its actions (https://www.monmouthshire.gov.uk/app/uploads/2025/08/Welsh-Language-Annual-Monitoring-Report-2024-2025.pdf). Swansea mentions "monitoring software" in general terms (https://swansea.gov.uk/Welshlanguagestandardsmonitoring) but I could not find what it is. UNVERIFIED.
- **Why they would pay this week:** A complaint to the Commissioner triggers an investigation and can end in an action plan or a required fix. The Commissioner checks only about 10 to 15 pages per body by hand (https://www.welshlanguagecommissioner.wales/media/jr5jwxh2/dg-s-arolygon-gwirio-gwefannau-cynlluniau-iaith.pdf). A body that crawls all its pages sees more than the regulator will. Whether any body would actually pay is **UNVERIFIED**. I have no buyer conversation.

## 3. Money
- **Model:** Monthly subscription per site, paid by card or annual invoice through Stripe.
- **Price:** £49 a month for one site up to 5,000 pages. £149 a month for up to 50,000 pages and several sites. Both are assumptions. I found no competitor price for this job.
- **Customers needed to reach £1,000 a month:** 21 at £49, or 7 at £149.
- **Customers needed to reach £10,000 a month:** about 67 at £149. That is likely above what the core public-body market can supply (see Pre-mortem). Reaching it needs a wider market (voluntary bilingual businesses, other languages). UNVERIFIED.
- **Running costs at launch:** Roughly £10 to £25 a month for a Railway service and database, plus a domain and email sending. Railway prices not checked. UNVERIFIED. Stripe fees per payment. Rate not checked. UNVERIFIED.
- **Running costs at 1,000 users:** Not applicable. A realistic ceiling is a few hundred sites. Crawling 200 sites weekly is the main load. I expect £100 to £300 a month. UNVERIFIED.
- **Assumptions behind these numbers:** A site averages 2,000 pages. One weekly crawl per site. Welsh language detection runs locally with an open-source library, so there is no per-page API fee.

## 4. Novelty proof
**Searches run** (exact queries, at least 8):
1. Welsh language standards website monitoring software crawler Standard 52 checker council digital team
2. Welsh language bilingual website checker tool English Welsh page parity untranslated content detect
3. Welsh translation website plugin WordPress Polylang Welsh sync outdated translation alert Cymraeg
4. hreflang monitoring tool multilingual website missing translation pages audit SaaS price
5. Welsh language compliance software council tender bilingual website monitoring contract
6. Welsh Language Commissioner website monitoring survey 2025 findings Standard 52 compliance percentage pages
7. Welsh Language Standards housing associations regulations come into force 2026 Welsh Government
8. Welsh Language Commissioner number of bodies subject to standards 2026 housing associations councils NHS universities total
9. how many registered social landlords housing associations in Wales Welsh Government list

**Closest existing products** (at least 5, real URLs):

| Product | URL | What it does | Price | Why it does not do this |
|---------|-----|--------------|-------|-------------------------|
| Drych (WordPress plugin) | https://wordpress.org/plugins/drych/ | Sets up Welsh in WordPress, translates new English pages, keeps old Welsh live while a changed page is redone | Not stated in the snippet. UNVERIFIED | WordPress only. A translation workflow, not an outside-in check of a live site against the standards. It would not see English text left on a Welsh page of a site it does not run. |
| Stalelingo (WordPress plugin) | https://ja.wordpress.org/plugins/stalelingo/ | Flags translations as outdated when the source post changes | Free (open source) | WordPress with Polylang or WPML only. No crawl of the public site, no Welsh standards. |
| Toolkit for Polylang | https://wordpress.org/plugins/?p=115648 | Scans a Polylang site for translation and configuration issues inside WordPress | Not stated. UNVERIFIED | Inside WordPress only. Does not read what a visitor sees, and does not check for English text on Welsh pages. |
| SiteGuru hreflang report | https://www.siteguru.co/features/hreflang | Lists pages missing language variants and checks the declared language matches the content | Not stated in the snippet. UNVERIFIED | A general SEO tool. No Welsh page pairing logic, no standards mapping, no report a Welsh language officer can hand to the Commissioner. |
| MultiLipi Hreflang Checker | https://www.capterra.com/p/10042803/MultiLipi-Hreflang-Checker/ | Free check of hreflang tags | Free | Checks tags, not text. Does not detect English text on a Welsh page. |
| NHS Wales CMS translation audit | https://cmssupport.nhs.wales/how-do-i/how-do-i-auto-translate-a-single-item/translation/translation-audit | Lists content with and without a linked Welsh page inside that CMS | Internal | Only for sites on that CMS. Not for sale. |
| Welsh Language Commissioner website surveys | https://www.welshlanguagecommissioner.wales/media/uzvcd4zr/dg-s-adroddiad-gwirio-gwefannau-rheoliadau-rhif-5.pdf | Manual review of about 10 pages per body each year | Not a product | It is the regulator's own sample check. Shows the gap: nobody checks every page. |

**The gap, in one sentence:** No product I could find crawls any public bilingual site from the outside, pairs the English and Welsh pages, detects English text on Welsh pages, and reports it in Welsh Language Standards terms.

**Why hasn't this been done?** Honest answer: the paying market is small, because only bodies under the standards have a legal duty. Many have in-house teams and a Welsh language officer, and some may have built scripts of their own (Swansea's "monitoring software" is unexplained). Welsh detection also has real false positives, such as place names, product names and deliberately bilingual text. My guess is that SEO vendors see too few buyers (roughly 120 bodies, UNVERIFIED) and the vendors I found that serve Wales sell translation, not monitoring. That is a guess, not a finding.

**Why now?** The Welsh Language Standards (No. 10) Regulations 2026 came into force on 31 March 2026 and let the Commissioner impose standards on housing associations (https://www.legislation.gov.uk/wsi/2026/99/made/data.htm). Housing associations have little experience of the standards and most will have just started. A conference for them took place on 16 June 2026 (https://www.wales247.co.uk/?p=214459). The 2025-26 enforcement register shows regular Standard 52 failures, including on third-party sites.

## 5. Why it runs itself
- Sign-up, site verification (a DNS record or a file on the site), Stripe billing, weekly crawls, report emails and dashboard are all automated.
- A scheduler starts each crawl. Failed crawls retry and alert Rhys by email only if a site fails three weeks in a row.
- Human work: answering support emails (false positives, "why is this page flagged"), and invoices or purchase orders for public bodies that cannot pay by card. The purchase-order step is the real risk to the one-hour target.
- Expected time: about one hour a week with under 30 customers. I expect more with more public-body invoicing. UNVERIFIED.

## 6. MVP scope
- **Must be in v1** (maximum 5):
  1. Site verification and a crawl of up to 5,000 pages, obeying robots.txt and rate limits.
  2. Pairing of English and Welsh pages using hreflang, language-switch links and URL patterns such as /cy/.
  3. Findings: English page with no Welsh page, English-only text blocks on Welsh pages, Welsh pages linking to English pages, English-only menus.
  4. Stale Welsh: the English page changed and the Welsh page did not, since the last crawl.
  5. Weekly emailed report with a dated, exportable record, in English and Welsh, mapped to Standards 52 and 56.
- **Deliberately not in v1:** PDFs and forms, social media (other standards), translation itself, CMS plugins, judging Welsh quality, an API, team accounts.
- **Tech approach** (5 lines): Node.js crawler with a queue. Postgres for pages, text hashes and findings. A Welsh/English language detector on text blocks. Stripe test-mode checkout. Express app with server-rendered pages, deployed to Railway.
- **Third-party dependencies, and what happens if one disappears:** Stripe (swappable), email sending (swappable), Railway (any Node host). The language detection library is open source. Nothing depends on the Commissioner or an AI API.

## 7. First 100 users
- **Channels:** Each body's published compliance or annual monitoring report names a Welsh language officer or team. Send a direct email to them. Housing associations first, because the standards are new to them. Community Housing Cymru is their membership body (https://www.wales247.co.uk/?p=214459).
- **A free scan:** A public "check up to 25 pages" page, rate-limited. It gives a real result in a minute and a link to the paid weekly plan.
- **First message I would send:** "Your Welsh pages: I ran a check on 25 pages of your site and found 4 English-only blocks on Welsh pages and 6 English pages with no Welsh version. The Commissioner's Standard 52 covers both. Here is the list. A weekly check of the whole site costs £49 a month."
- 100 paying customers is probably more than this market holds. Realistic goal: 20 in the first year. UNVERIFIED.

## 8. Legal and platform risk
- **Crawling:** Public pages only, robots.txt respected, rate-limited. Full crawls only after the owner proves control of the site. The free scan is limited to 25 pages.
- **Data protection:** The crawler stores page text and links, not personal data. Page text could contain personal data by accident. Keep stored text short-lived, and publish a privacy notice.
- **Misleading claims:** The report must say "likely issue", not "non-compliant". Only the Commissioner decides compliance. The site must not imply any link with the Commissioner.
- **Language accuracy:** Welsh detection will be wrong sometimes. Findings need a "mark as OK" button that persists.

## 9. Pre-mortem
The strongest honest reason this fails: the market is too small, the buyers are slow, and the people who feel the pain have already solved it cheaply. Roughly 120 bodies (UNVERIFIED) is a ceiling of perhaps £10,000 a month, only if most buy. Public-sector buyers often need a purchase order, a security questionnaire and weeks of approval. A council with a good web team may run a small script each month instead.

Evidence it might fail: I found no tender or product for Standard 52 monitoring. That could mean no gap, or no budget. The Caerphilly tender for "website quality checking and accessibility" (https://www.sell2wales.gov.wales/search/search_switch.aspx?ID=139577) shows councils buy checking services, but it was awarded on lowest cost.

What would change my mind: three Welsh language officers saying, before any build, that they would pay £49 a month for this. If none will, kill it.

## 10. Quality gate self-check

| Gate | Result (PASS / FAIL / UNVERIFIED) | Evidence (section) |
|------|-----------------------------------|--------------------|
| G1 Novel | PASS | Section 4: seven closest products, none crawls from outside against Welsh standards. Based on search snippets only, not full pages. |
| G2 Real buyer | UNVERIFIED | Section 2: legal duty and enforcement are real. No buyer has said they would pay. |
| G3 Money | PASS | Section 3: £1,000 a month needs 7 to 21 customers. £10,000 a month is doubtful (section 9). |
| G4 Autonomous | PASS | Section 5: automated end to end. Purchase orders are the risk. |
| G5 Digital only | PASS | Sections 1 and 6. |
| G6 Buildable | PASS | Section 6: crawler, language detection, Stripe and Postgres. No exotic parts. |
| G7 Safe | PASS | Section 8: verified crawling, no personal data, careful wording. |
| G8 Distribution | PASS | Section 7: named contacts at each body, plus a free scan. Response rate untested. |
| G9 Pre-mortem | PASS | Section 9. |

## 11. Assumptions made

- Rhys is bilingual in Welsh and English (from his own account) and can check the Welsh output and write the Welsh copy.
- Price points are guesses. There is no comparable product to benchmark against.
- "Roughly 120 bodies" comes from earlier searches in this session whose URLs were lost. UNVERIFIED.
- A site's Welsh pages can be found by hreflang, a language switch, or a /cy/ path. Sites that use none of these will need manual setup, which v1 does not cover.
