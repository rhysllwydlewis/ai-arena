# PantryRank (13 Dec 2026, unofficial)

Rhys asked for ChatGPT's PantryRank render (`ideas/chatgpt/website-renders/top-three/01-pantryrank.png`) to be built one to one, then for the whole site to be built with real data. This is outside the match phases: no STATE, rules or score change, and not the Phase 2 Champion build. It's a private preview, not yet hosted.

## What's here

- `site/` is the built website: 45 pages, open `site/index.html` in a browser. Live private preview: https://claude.ai/artifact/1g3nYwcyWv6FBNXT131UxJ
- `src/` is the source. `python3 src/build.py` rebuilds `src/dist/`. Data is in `src/data/sausages.json`.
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

## Not done yet (honest gaps)

- No hosting or domain. `SITE_URL` in `build.py` is a placeholder used for canonical links and the sitemap.
- No accounts. The food diary works but is saved only in the visitor's browser.
- No automatic price updates. Prices were collected by hand. Shop terms on reusing their data are unchecked (UNVERIFIED), and this needs sorting before any automation.
- Product changes and shrinkflation pages are empty until a second check gives something to compare.
- No affiliate links yet. Shop links are plain links.
- Photos are AI images taken from ChatGPT's render, cleaned and enlarged. Replace them with licensed photos before launch.
- Real brands carry grades such as "E – Poor" (value only, with the sum shown). Worth a legal check before launch.
- Terms and privacy are drafts, not legal advice. Contact details are a placeholder.
- PantryRank name not checked for trademarks or domains (UNVERIFIED).
