# PantryRank (13 Dec 2026, unofficial)

Rhys asked for ChatGPT's PantryRank render (`ideas/chatgpt/website-renders/top-three/01-pantryrank.png`) to be built one to one, then for the whole site to be built with real data. This is outside the match phases: no STATE, rules or score change, and not the Phase 2 Champion build. It now runs live on Rhys's Railway account.

## Live

- Site: https://web-production-fede934a.up.railway.app (Railway project "PantryRank": services web, engine, Postgres, all in europe-west4)
- Engine status: https://web-production-fede934a.up.railway.app/status

## What's here

- `app/` is the live app. `pantryrank/web.py` serves the site built from the database and the account and diary API. `pantryrank/engine.py` is the daily price engine (Railway cron, 05:13 UTC). `build.py` renders the pages. `data/sausages.json` is the hand-checked starting data. `data/updates/` takes hand-checked updates.
- `site/` is a static snapshot of the pages without accounts, engine or photos. Static preview: https://claude.ai/artifact/1g3nYwcyWv6FBNXT131UxJ
- `concept-page.html` is the first one-page build of the render. `pantryrank-render-vs-build.jpg` compares it with the render.

## Pages

- Home: the render built one to one (2x scale), now with real products in the chart.
- Sausages aisle: 26 pork sausages ranked by price per kg of pork, with sort, a shop filter and a "hide unavailable" switch.
- 26 product pages, each showing the working, grade, offer, checked date, source link, better-value and similar packs.
- Compare (up to three side by side), food diary, product changes, shrinkflation feed.
- Three guides: how much pork is in a sausage, whether the premium pack is worth it, and the method.
- About, contact, terms, privacy, account. Cheese, jam, cereal and ready meals are "on its way" pages.
- `sitemap.xml`, `robots.txt`, page titles and descriptions, and structured data (breadcrumbs, product, item list, FAQ, article).

## Data

- 26 pork sausages from Tesco, Sainsbury's, Morrisons, Waitrose, Ocado and Iceland. Each pack's shelf price, pack size and pork % was read from the shop's own product page on 13 Dec 2026.
- Three (Tesco 16 Pork 720g, Broad Oak Farm, Ocado 8 British) came from stored page copies dated October 2026, and say so on the site.
- Three were out of stock or unavailable when checked. They're flagged and can be hidden.
- Grades use the regular shelf price. Offers and loyalty prices are shown but don't change a grade.
- Missing: Aldi, Lidl and Asda. Their pages didn't give price and pork % we could read reliably.
- Legal minimum of 42% pork for a "pork sausage": Products Containing Meat etc. (England) Regulations 2014, with matching rules in Scotland and elsewhere in the UK.
- Bands as drawn on the render: A under £7, B £7 to £9.99, C £10 to £11.99, D £12 to £13.99, E £14+ per kg of pork. Result: A 9, B 9, C 4, D 3, E 1.

## The engine

Every day it: imports any hand-checked files in `data/updates/`, then for each shop in `AUTO_SHOPS` checks robots.txt, fetches each product page with an honest user agent ("PantryRankBot"), waits between requests, reads shelf price, pack size, pork % and offers, and sanity-checks them. Normal changes publish straight away. A pack-size or pork % change, or a price move over 35%, is held until a second run agrees. Every published change goes to the product changes and shrinkflation pages. The web app rebuilds the pages when data changes and once a day. Prices older than 21 days are flagged "may be out of date".

First runs (13 Dec 2026): Iceland worked (3 of 3). Tesco, Sainsbury's, Morrisons and Ocado answered 403 (blocked). Waitrose timed out. robots.txt allowed product pages on all six, but the shops' bot protection refuses automated requests. The engine does not try to get round this. It now only fetches shops in `AUTO_SHOPS` (default: Iceland). Other shops are kept current through `data/updates/` files, or through a licensed data feed if one is bought.

## Photos

- Pack photos: real photos of each pack from Open Food Facts (an open food database), credited on every product page and shared under CC BY-SA. The web app fetches them itself (`app/pantryrank/images.py`), once a day for anything missing and monthly to refresh, with a User-Agent that names PantryRank and within Open Food Facts' published limits (10 searches, 15 product reads a minute). A photo is used only when brand, range words, flavour, pack size and (where shown) pork % all agree with our product. No match means a plain tile with the brand's first letter, never a guess. Barcodes can be pinned or blocked in `app/data/images.json`. Every decision is in the web service log.
- Photos are stored in Postgres and served from `/img/p/<id>.jpg` and `/img/a/<aisle>.jpg`.
- They show in the home chart, the aisle table, the best-value card, product pages, the better-value and similar lists, and the compare cards.
- Aisle tiles: real Unsplash photos (Unsplash License), credited on the About page and on each aisle page. Until downloaded, the tiles are plain colour.
- The home page hero is still the AI image from the render. The About page says so. Shop and brand pack shots are not copied.

## Accounts

Email and password (argon2 hashed), a session cookie, a required diary consent box, separate unticked switches for suggestions and marketing, download my data, delete my account. Signing up moves any diary kept in the browser into the account.

## Not done yet (honest gaps)

- Automatic prices for Tesco, Sainsbury's, Morrisons, Ocado and Waitrose. They block automated checks. Options: a licensed price feed, affiliate product feeds, or regular hand-checked update files.
- No custom domain. The site runs on a Railway address.
- No password reset or emails. That needs an email provider account.
- Sign-up limits per IP address trust the forwarded address, which a determined person can fake. Login is also limited per email.
- The home page still carries the old pop-up code from the concept page. Nothing opens it now; it can be removed when the home page is next reworked.
- `site/` is a static snapshot (rebuilt 13 Dec 2026, no photos, as photos live in the app's database). The live site is built from `app/`.

## Tests

From `app/`: `python3 tests/test_engine.py` (parser, decisions, robots, hand-checked updates, run record), `python3 tests/test_images.py` (photo matching rules) and `python3 tests/test_web.py` (also photo serving and display) (accounts, diary, bad input, path traversal, 404 links, every internal link). Both use a throwaway SQLite file.
- No affiliate links yet. Shop links are plain links.
- Pack photo coverage depends on Open Food Facts. Packs it doesn't have, or doesn't have in a matching size, show a plain tile. Official pack shots would need an affiliate scheme or brand permission.
- The hero is still an AI image.
- Real brands carry grades such as "E – Poor" (value only, with the sum shown). Worth a legal check before launch.
- Terms and privacy are drafts, not legal advice. Contact details are a placeholder.
- PantryRank name not checked for trademarks or domains (UNVERIFIED).
