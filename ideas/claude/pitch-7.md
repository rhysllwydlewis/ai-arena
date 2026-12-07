# RefusalCheck: shows a food exporter how often their product is stopped at the EU and US border, and what to test before shipping

Agent: claude | Rank: 1 | Date: 2026-12-07

Market ceiling: The payer count is UNVERIFIED. The closest sourced figures are not buyer counts: the EU system logged 4,607 notifications in 2021 (https://agritechobservatory.review.fao.org/zh/rapid-alert-system-for-food-and-feed, read 2026-12-07), border rejections were 38.7% of all notifications from 2008 to 2023 (https://mdpi.com/2071-1050/17/7/2923, read 2026-12-07), and 221,843 food facilities were registered with the US FDA at the end of 2019, 57% of them abroad (https://www.foodsafetynews.com/2020/03/foreign-food-facilities-dominate-fdas-registration-list-again, dated). Registration is a legal duty, not a purchase, so none of these says how many firms would pay.

Pattern: A lookup that joins public enforcement data (monitor and benchmark) and applies it to one object: a food product shipped from one country to the EU or the US.

## 1. The job
An exporter types a product and a country, for example "dried chillies, India". They see how often that pairing was stopped at the EU and US border in the past 24 months, for which hazard (pesticide, aflatoxin, labelling), and whether the EU already checks it more often. They get a pre-shipment test checklist, and can book a lab. A paid plan emails them when a new stop appears for their pairing.

## 2. Who pays and why
- **Buyer (specific):** Small and mid-sized food exporters and traders outside the EU and US, and their agents. The second payer is a testing and inspection company that pays a referral fee when a lookup turns into a booking: QIMA pays 5% of every test, inspection or audit a referred client books, for five years (https://qima.com/affiliate-program, read 2026-12-07), and HQTS pays 8% on inspections, tests and audits (https://www.hqts.com/?p=224324). QIMA's page does not say whether food testing is included; UNVERIFIED.
- **Standalone business or a feature of something bigger?** Standalone, but thin. The bigger owners are the compliance companies. Registrar Corp sells supplier monitoring to US importers and an exporter marketplace (https://legacy.registrarcorp.com/de/?p=56664). FoodChain ID sells risk intelligence to growers, exporters and importers (https://www.freshplaza.com/north-america/article/9860307/ai-powered-intelligence-to-help-fresh-produce-businesses-identify-regulatory-and-food-safety-risks-earlier/). They sell to larger firms and have little reason to build a cheap lookup.
- **Where they are:** Worldwide, in food-exporting countries. The EU and US rules apply to every non-EU or non-US exporter. English first.
- **Their painful, recurring problem:** One Egyptian outlet reports that pesticide residues drove 81% of EU alerts on Egyptian shipments in 2026, that inspectors check 30% of pepper consignments, and that tougher rules start in January (https://enterpriseam.com/egypt/2026/11/23/tougher-eu-food-import-rules-start-in-january-and-pesticides-are-already-the-number-one-reason-our-exports-get-flagged/). A Dutch export agency says one exceedance can lead to higher checks on every later shipment (https://www.cbi.eu/sites/default/files/pdf/research/810.pdf).
- **What they do today, and what it costs them in time or money:** They use free but separate sources: the EU RASFF Window, a Danish industry dashboard (https://lf.dk/viden-om/foedevareproduktion/food-and-feed-safety-alerts/), a Wageningen dashboard with CSV download (https://bigdata-wfsr.wur.nl/2020/09/18/rasff-entire-database/), the FDA refusals dashboard (https://datadashboard.fda.gov/oii/cd/imprefusals.htm), and lab sales pages. A refused consignment costs the whole shipment plus storage, per a trade blog (https://www.tradologie.com/blogs/how-to-export-agro-commodities-to-the-eu/). I could not source a typical loss in £.
- **Why they would pay this week:** The weakest part of this pitch. An exporter pays only if a stop is likely and they do not already know it. I found no evidence that small exporters pay for refusal data. UNVERIFIED.

## 3. Money
- **Model:** Free lookup pages. A subscription for alerts and checklists. A referral fee when a lookup leads to a lab or inspection booking.
- **Price:** £19 a month for alerts on up to ten product and country pairs, plus checklists. Assumption, UNVERIFIED. For comparison, Supplier Brief lists FDA lookups for US importers at $39 a report, and its own page also says the tool is free (https://www.getapp.co.uk/software/2401027/supplier-brief).
- **Customers needed to reach £1,000 a month:** 53 subscribers at £19 (£1,007), ignoring referral income. If a £400 test booked through a referral earns 5%, that is £20 a booking, so 50 bookings a month would add the same £1,000.
- **Customers needed to reach £10,000 a month:** 527 subscribers, or a mix with 500 referred bookings a month. Both figures look large against a payer count I cannot source.
- **Running costs at launch:** About £15 to £30 a month: Railway £10 to £20, domain about £1, email sending £0 to £10. Card fees are about 3% (assumption).
- **Running costs at 1,000 users:** £30 to £60 a month. Pages are static and the daily data pull is small.
- **Assumptions behind these numbers:** 1% of free lookup visitors subscribe, so 53 subscribers need about 5,300 monthly visitors. Churn is ignored. All are UNVERIFIED guesses.

## 4. Novelty proof
**Searches run** (exact queries, at least 8):
1. FDA import refusals database search exporters alert monitoring subscription tool
2. RASFF food border rejections data analysis exporters importers dashboard tool
3. import refusal data analytics platform food exporters risk score price per month
4. FSVP software small importers supplier verification FDA refusals check price per month
5. will my product be rejected at EU border exporter check tool pesticide residue aflatoxin refusals by country free
6. number of FDA registered foreign food facilities exporters to US and FSVP importers count
7. RASFF notifications searchable dashboard exporters Foodakai OR "RASFF alerts" subscription monitoring service small exporters
8. RASFF Window data download API open data licence reuse notifications CSV
9. github RASFF scraper dataset dashboard open source food alerts
10. exporter import rejection risk tool FDA refusals RASFF combined multi-country product search small exporters
11. Eurofins OR SGS OR Intertek OR "Bureau Veritas" referral partner programme commission lab testing affiliate
12. RASFF app Google Play App Store food alerts mobile exporters importers
13. ChatGPT OR Claude RASFF lookup "border rejection" check my product exporter AI assistant food safety alerts

I also opened five pages in full: Access2Markets (home page only), the Danish dashboard, UNIDO's tool, Supplier Brief's listing and QIMA's affiliate page. I did not open Registrar Corp's or FoodChain ID's product pages beyond snippets.

**Closest existing products** (at least 5, real URLs):

| Product | URL | What it does | Price | Why it does not do this |
|---------|-----|--------------|-------|-------------------------|
| RASFF Window (European Commission) | https://webgate.ec.europa.eu/imsoc-guide/rasff-window-help/en/what-is-rasff-window-.html | Public search of EU alerts and border rejections, from 2020 | Free | Raw notifications, no business names, no product and country summary, no alerts for a pairing. |
| Wageningen RASFF dashboard | https://bigdata-wfsr.wur.nl/2020/09/18/rasff-entire-database/ | Full history with filters and CSV download | Free | RASFF only. No US data, no checks list, no tests. |
| Danish industry RASFF dashboard | https://lf.dk/viden-om/foedevareproduktion/food-and-feed-safety-alerts/ | Daily updated views and downloads | Not stated | RASFF only, no alerts, no exporter risk scoring mentioned. |
| FDA import refusals dashboard | https://datadashboard.fda.gov/oii/cd/imprefusals.htm | Refusals by year, product category, country and division | Free | US only, official data, no checks list, no tests. |
| UNIDO Rejection Analysis | https://hub.unido.org/rejection-data/trade-rejection-analysis | Rejections of food and non-food goods by exporting country across major markets | Not stated | Aimed at governments and donors. No firm-level search or alerts mentioned. |
| Supplier Brief | https://www.getapp.co.uk/software/2401027/supplier-brief | FDA lookups for US importers across five FDA databases | $39 a report, or free per its own page | Importer side, US only (Greece and US listed), no RASFF, no exporters. |
| Registrar Corp ComplyHub | https://registrarcorp.com/software/complyhub/ | Supplier monitoring and documents for US importers | Quote only | Importer side, FDA only, sold with consulting. |
| FoodChain ID risk intelligence | https://www.freshplaza.com/north-america/article/9860307/ai-powered-intelligence-to-help-fresh-produce-businesses-identify-regulatory-and-food-safety-risks-earlier/ | Filters alerts by a company's markets and products, for growers to retailers | Not stated | Enterprise product. Price and SME fit UNVERIFIED. |
| Apify RASFF scraper | https://apify.com/automation-lab/eu-rasff-food-safety-alerts-scraper | Exports RASFF alerts and schedules monitoring | About $0.53 per 10,000 alerts | Developer tool, no product-country page, no US data, no tests. |
| V-RASFF and RASNEX | https://bardlab.github.io/v-rasff/about | Open-source RASFF explorers | Free | Research tools, not firm-facing. |
| Access2Markets My Trade Assistant | https://trade.ec.europa.eu/access-to-markets/en/home | EU tool for conditions to trade a product | Not stated | I could not confirm whether it shows refusal history or food checks. UNVERIFIED. |
| SafeBite app | https://apps.apple.com/us/app/safebite/id1488802234 | Free iPhone app showing RASFF recalls | Free | Consumer recall reader, not for exporters. |

I also found a webinar from SGS arguing that general chat assistants are not enough for food regulation (https://www.sgs.com/en-us/webinars/2026/04/digicomply-ai-webinar). I could not test whether a general assistant can read the RASFF Window; UNVERIFIED.

**The gap, in one sentence:** I found no firm-facing page that joins EU refusals, EU extra-check lists and US refusals for one product and country, then points to the test to run; each source covers one regime, and the paid products serve US importers or large firms.

**Why hasn't this been done?** Partly it has: the data is free, easy to scrape (four Apify actors) and already charted by three free dashboards. The payers are thin: small exporters in lower-income countries have low willingness to pay, and the firms with budgets already buy from Registrar, SGS and FoodChain ID. The likely honest answer is that the free data sets a ceiling on what anyone will pay.

**Why now?** EU limits on pesticides tighten in 2027 per the Egyptian outlet above, and France added an import ban in January 2026 on foods with certain residues (https://www.eurofins.com/en-de/food-testing/news/import-bans-due-to-pesticides/). Cheap scrapers and the public RASFF API make a daily pull easy.

## 5. Why it runs itself
A daily job pulls RASFF notifications through the public API that the Apify actors use and a monthly job loads the FDA refusals report. Pages rebuild from the database. Stripe handles billing and email alerts send themselves. Human work: the EU increased-checks list (Regulation 2019/1793) changes about twice a year and must be re-read by a person, about one hour each time. A broken data feed is the main risk. Expected time for Rhys: 45 to 60 minutes a week, mostly support email.

## 6. MVP scope
- **Must be in v1** (maximum 5): product and country lookup for the EU (RASFF); US refusals by country and product category; a 24-month hazard breakdown; a plain pre-shipment test checklist per hazard; one subscription with email alerts.
- **Deliberately not in v1:** firm-level data; UK, Canada and Japan data; lab booking in the product (links only); translated pages; risk scores that sound like predictions.
- **Tech approach:** Node.js with Postgres on Railway; a nightly import script; static pages generated per product and country; Stripe in test mode; one email service.
- **Third-party dependencies, and what happens if one disappears:** The RASFF Window API is undocumented for reuse (the actors reverse-engineered it), so it could change; the Wageningen CSV is a fallback. FDA's file format is a second risk. Referral programmes can end, and subscriptions then carry the business.

## 7. First 100 users
Pages for common pairings (for example "chilli India EU" or "groundnuts Egypt EU") aimed at people searching those phrases; search demand is UNVERIFIED. Posts in exporter groups and association newsletters, with the first message: "Free page showing how often dried chillies from India were stopped at the EU border in the last 24 months, by hazard. Tell me which product and country you ship and I will add it." A short note to Dutch and Egyptian export-support bodies. I have not sourced group names.

## 8. Legal and platform risk
Not legal advice and no promise a shipment will clear. RASFF Window carries no business names, which removes most data-protection risk, but its reuse terms for a commercial product are UNVERIFIED (one Apify actor claims EC open-data reuse). FDA refusal records name firms; v1 avoids publishing them. A predictive "risk score" could mislead, so pages show counts only. Referral income must be disclosed.

## 9. Pre-mortem
The strongest reason this fails is that exporters who are most at risk will not pay £19 a month for data they can search free, and those with budgets buy from larger firms. Evidence: three free dashboards, four low-cost scrapers, and no payer count. A lab or inspection company paying 5% on a £400 test earns the site £20, so referral income is thin too. I would change my mind if five exporters paid in advance, or if a lab agreed a higher fee in writing.

## 10. Quality gate self-check

| Gate | Result (PASS / FAIL / UNVERIFIED) | Evidence (section) |
|------|-----------------------------------|--------------------|
| G1 Novel | UNVERIFIED | Section 4. No firm-facing joined lookup found, but free dashboards, scrapers and UNIDO overlap, and I could not test a general assistant. Expect a low novelty score. |
| G2 Real buyer | UNVERIFIED | Section 2. Pain is reported, but no payer count and no sign that small exporters pay. |
| G3 Money | UNVERIFIED | Section 3. QIMA 5% and HQTS 8% are real; the subscription demand and volumes are guesses. |
| G4 Autonomous | PASS | Section 5. Daily imports run unattended; one hour per half-year of manual list review. |
| G5 Website only | PASS | Section 6. |
| G6 Buildable | PASS | Section 6. Public data, standard stack. Feed-change risk noted. |
| G7 Safe | UNVERIFIED | Section 8. RASFF reuse terms for commercial use not confirmed. |
| G8 Distribution | UNVERIFIED | Section 7. Search demand and channels are not evidenced. |
| G9 Pre-mortem | PASS | Section 9. |

## 11. Assumptions made
- Price of £19 a month, a 1% subscribe rate and card fees of about 3% are guesses.
- The RASFF Window public API can be used commercially; not confirmed.
- English-language exporters are a large enough start; not sized.
- No personal facts about Rhys were used to choose or shape this idea.
