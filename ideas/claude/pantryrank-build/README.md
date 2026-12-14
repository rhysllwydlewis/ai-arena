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
- Five aisle pages (sausages, jam, ready meals, cheese, cereal), each ranked by price per kg of the main ingredient, with sort, a shop filter and a "hide unavailable" switch, and an Aisles page listing them.
- 113 product pages, each showing the working, grade, offer, checked date, source link, better-value and similar packs.
- Compare (up to three side by side), food diary, product changes, shrinkflation feed.
- Three guides: how much pork is in a sausage, whether the premium pack is worth it, and the method.
- About, contact, terms, privacy, account. 
- `sitemap.xml`, `robots.txt`, page titles and descriptions, and structured data (breadcrumbs, product, item list, FAQ, article).

## Data

Five aisles, 113 packs. Every shelf price, pack size and ingredient share was read from the shop's own product page on 13 to 14 Dec 2026. Stored page copies are marked on the site with their real date, and anything older than 21 days is flagged "may be out of date". Grades use the regular shelf price: offers, Nectar and Clubcard prices, "was/now" prices and multibuys are shown but never change a grade. Each aisle has a file in `app/data/` and its settings (main ingredient, grade bands, FAQ) in `app/pantryrank/aisles.py`. An aisle goes live when it has 12 or more products.

- Sausages (26): pork %, bands A under £7, B £7 to £9.99, C £10 to £11.99, D £12 to £13.99, E £14+ per kg of pork. Legal minimum 42% pork (Products Containing Meat etc. (England) Regulations 2014). Tesco, Sainsbury's, Morrisons, Waitrose, Ocado, Iceland.
- Jam (24): strawberry jam, "prepared with Xg of fruit per 100g" from the label, so the figure is fruit used, not fruit in the jar.
- Ready meals (20): beef lasagne, beef % from the label; chilled and frozen both, frozen marked in the notes. Packs with two meat figures or an unclear beef figure were left out.
- Cheese (20): plain cheddar blocks only, so the cheese share is 100% and the rank is price per kg. No grated or sliced packs (no cheese % shown). Mostly Sainsbury's and Waitrose.
- Cereal (23): wholegrain %, from the label. Wheat biscuits are missing because the pages gave no weight in grams.
- Four of the five aisles were collected by helper agents reading each page, then spot-checked by me against the live pages (6 rows, all matched). The rest are not individually re-verified. If a price looks wrong, the product page has a "report a problem" link that goes to the admin inbox.
- Missing everywhere: Aldi, Lidl, Co-op, M&S (own site) and mostly Asda and Tesco for the new aisles. Their pages either block checks or don't show the ingredient share.
- Photos are only matched for sausages so far. Other aisles show the tray tile until photo matching is extended.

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

## Launch checklist (what only the owner can do)

- Custom domain: add it in Railway, then set `SITE_URL` on the web service.
- Email: create a Postmark server and verified sender, then set `POSTMARK_SERVER_TOKEN` and `MAIL_FROM`. Password reset switches on by itself.
- Admin: `/admin.html`, with the key in the web service variable `ADMIN_KEY`. It lists messages and the data health.
- Privacy page: it says the site is run by "an individual in the UK" with no email address (contact is the form). Add your name, address or ICO number if you want to, and get the Terms and Privacy pages read by someone who can give legal advice.
- Prices: only Iceland updates by itself. For every other shop, drop a hand-checked file in `app/data/updates/` (same fields as the data files) or buy a licensed feed.
- Cookie notice: honest one-button notice, as the only cookie is the sign-in cookie. If analytics or ads are ever added it must become a real consent banner first.
- The home page hero is still the AI image from the render, and it says so on the About page.

## Not done yet (honest gaps)

- Automatic prices for Tesco, Sainsbury's, Morrisons, Ocado and Waitrose. They block automated checks.
- Photo matching for jam, cheese, cereal and lasagne.
- Compare, food diary suggestions and the shrinkflation view still start from sausages (shrinkflation covers all aisles).
- `site/` is a static snapshot (no photos, no accounts). The live site is built from `app/`.

## Tests

From `app/`: `python3 tests/test_engine.py` (parser, decisions, robots, hand-checked updates, run record), `python3 tests/test_images.py` (photo matching rules) and `python3 tests/test_web.py` (also photo serving and display) (accounts, diary, bad input, path traversal, 404 links, every internal link). Both use a throwaway SQLite file.
- No affiliate links yet. Shop links are plain links.
- Pack photo coverage depends on Open Food Facts. Packs it doesn't have, or doesn't have in a matching size, show a plain tile. Official pack shots would need an affiliate scheme or brand permission.
- The hero is still an AI image.
- Real brands carry grades such as "E – Poor" (value only, with the sum shown). Worth a legal check before launch.
- Terms and privacy are drafts, not legal advice. Contact details are a placeholder.
- PantryRank name not checked for trademarks or domains (UNVERIFIED).
