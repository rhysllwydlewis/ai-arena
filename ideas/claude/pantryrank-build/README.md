# PantryRank home page build (13 Dec 2026, unofficial)

Rhys asked for ChatGPT's PantryRank render (`ideas/chatgpt/website-renders/top-three/01-pantryrank.png`) to be built one to one. Outside the match phases: no STATE, rules or score change, and not the Phase 2 Champion build.

- `index.html`: one self-contained page (fonts and photos inlined). Open it in a browser. Live copy: https://claude.ai/artifact/1g3nYwcyWv6FBNXT131UxJ (private to Rhys until he shares it).
- `pantryrank-render-vs-build.jpg`: the render scaled 2x beside the page screenshot at the same size.

## How it matches

- Desktop is laid out at exactly 2x the render (1472 x 1120). Every block was measured from the render and placed at the same spot. Narrower desktop windows scale the whole design down, so proportions stay fixed.
- Phones (under 900 px) get a stacked layout with the same content, since a scaled-down desktop would be unreadable.
- Fonts: Source Serif 4 (headline, logo, tiles) and Source Sans 3 (everything else), the closest open fonts found. The render's exact fonts are unknown.
- Photos: cropped from the render itself, labels removed by inpainting, then upscaled 4x with the EDSR model. They are AI images from ChatGPT's render, not licensed stock. Replace them with licensed photos before any launch.

## Deliberate differences from the render

- Bar lengths follow the data (pork per £1). In the render, the B and C bars were too short for their numbers.
- The stray second arrow on each category tile (an image-generation artefact) is left out.
- Rating bands are copied as drawn on the render (A under £7, B £7 to £9.99, C £10 to £11.99, D £12 to £13.99, E £14+). ChatGPT's own notes give slightly different thresholds. Rhys to pick one.

## What works

- Search: sausages or pork jumps to the chart. Cheese, jam, cereal and ready meals open an "aisle being added" panel. Anything else shows a message.
- Hover or tab onto a chart row to see the working: shelf price ÷ (pack kg × pork %) = £ per kg.
- Nav, tiles, feature cards and footer links open panels: food diary (personal suggestions and email off by default), product changes, shrinkflation feed, guides, about, contact, terms, sign in and free account.
- Nothing is saved or sent. No accounts, no live prices.

## Sample data

Fictional brands. Alder & Finch 500 g, 80% pork, £2.40 = £6.00/kg. Meadow & Mill 400 g, 75%, £2.40 = £8.00/kg. Oakmere 500 g, 80%, £4.00 = £10.00/kg. Bramble Gate 400 g, 50%, £2.80 = £14.00/kg. Pork per £1: 167 g, 125 g, 100 g, 71 g. The "last checked" time is a demo, not a real check. Brand name PantryRank is unchecked for trademarks or domains (UNVERIFIED).
