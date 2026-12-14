#!/usr/bin/env python3
"""Build the PantryRank static site into dist/. Run: python3 build.py"""
import json, os, re, shutil, html, sys
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get("DIST") or os.path.join(ROOT, "dist")
DATA_FILE = os.environ.get("DATA_FILE") or ""
CHANGES_FILE = os.environ.get("CHANGES_FILE", "")
IMAGES_FILE = os.environ.get("IMAGES_FILE", "")  # photos the live app holds: real pack photos and aisle photos
LIVE = os.environ.get("LIVE") == "1"
SITE_URL = os.environ.get("SITE_URL", "https://example.com")
STALE_DAYS = 21  # older than this, a price is flagged as possibly out of date

sys.path.insert(0, ROOT)
from pantryrank import aisles as AL
BANDS = AL.AISLES["sausages"]["bands"]  # £ per kg of declared pork; the home page and the sausage guides use these
SHORT = {  # short names for the home page chart
    "tesco-british-pork-sausages-8": "Tesco British",
    "heck-97-pork-sausages-tesco": "Heck 97%",
    "ms-collection-british-pork-sausages-6": "M&S Collection",
    "waitrose-no1-free-range-pork-sausages-4": "Waitrose No.1",
    "morrisons-ultimate-pork-sausages-4": "Ultimate 4pk",
    "morrisons-butchers-style-pork-sausages-8": "Morrisons 8",
    "finnebrogue-naked-pork-sausages-6": "Finnebrogue",
    "sainsburys-butchers-choice-british-pork-sausages-8": "Sainsbury's 8",
    "sainsburys-taste-the-difference-british-pork-sausages-6": "Sainsbury's TTD",
    "tesco-finest-traditional-pork-sausages-6": "Tesco Finest",
    "tesco-finest-cumberland-pork-sausages-6": "Cumberland",
    "iceland-pork-sausages-8-360g": "Iceland 8",
    "cookstown-thick-pork-sausages-8": "Cookstown",
    "henry-denny-original-pork-sausages-12": "Henry Denny",
    "jolly-hog-proper-porker-sausages-6": "Jolly Hog",
    "richmond-8-thick-pork-sausages-tesco": "Richmond 8",
    "richmond-12-thick-pork-sausages-morrisons": "Richmond 12",
    "porky-whites-surrey-premium-pork-sausages": "Porky Whites",
    "powters-newmarket-pig-sausages-6": "Powters",
}

e = html.escape
def money(v): return f"£{v:.2f}"
def nice_date(iso):
    d = date.fromisoformat(iso); return f"{d.day} {d.strftime('%b %Y')}"

if DATA_FILE:
    ALL_ROWS = json.load(open(DATA_FILE))
else:
    ALL_ROWS = [dict(r, aisle=slug) for slug in AL.AISLES for r in AL.load(slug)]
for r in ALL_ROWS:
    r.setdefault("aisle", "sausages")
    if "pct" not in r and "pork" in r: r["pct"] = r.pop("pork")
CHANGES = json.load(open(CHANGES_FILE)) if CHANGES_FILE else []
PHOTOS = json.load(open(IMAGES_FILE)) if IMAGES_FILE else {"products": {}, "aisles": {}}
PIMG, AIMG = PHOTOS.get("products", {}), PHOTOS.get("aisles", {})
AISLE_ALT = {k: v.get("alt", "") for k, v in json.load(open(os.path.join(ROOT, "data", "images.json"))).get("aisles", {}).items()}

def prep(rows, bands):
    for x in rows:
        x["kg"] = x["price"] / (x["packG"] / 1000 * x["pct"] / 100)
        x["gpp"] = round(1000 / x["kg"])
        b = next(b for b in bands if x["kg"] < b[2])
        x["grade"], x["word"] = b[0], b[1]
        x["oos"] = bool(re.search(r"out of stock|not available|unavailable", x["note"], re.I))
        x["age"] = (date.today() - date.fromisoformat(x["checked"])).days
        x["stale"] = x["age"] > STALE_DAYS
        ph = PIMG.get(x["id"])
        x["img"] = f'/img/p/{x["id"]}.jpg?v={ph["v"]}' if ph else ""
        x["imgsrc"] = ph["url"] if ph else ""
    rows.sort(key=lambda x: x["kg"])
    for i, x in enumerate(rows): x["rank"] = i + 1
    return rows

AL_ITEMS = {slug: prep([x for x in ALL_ROWS if x["aisle"] == slug], AL.AISLES[slug]["bands"]) for slug in AL.AISLES}
LIVE_AISLES = [s for s in AL.AISLES if len(AL_ITEMS[s]) >= AL.MIN_LIVE]
items = AL_ITEMS["sausages"]
for x in items: x["pork"] = x["pct"]  # the sausage guides and home page still say "pork"
N = len(items)
SHOPS = sorted({x["shop"] for x in items})
LATEST = max(x["checked"] for x in items)

# ---------------------------------------------------------------- shared parts
LEAF = '''<svg viewBox="0 0 74 64" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#3f7a2a"/><stop offset="1" stop-color="#6aa83f"/></linearGradient></defs><path d="M8 58 C4 34 18 10 44 6 C56 4 66 6 70 8 C70 30 60 52 34 57 C24 59 15 59 8 58Z" fill="url(#lg)"/><path d="M4 62 C18 48 34 34 58 16" stroke="#fff" stroke-width="3.2" fill="none" stroke-linecap="round"/><path d="M24 46 L20 34 M33 39 L31 26 M42 31 L42 20 M30 45 L42 46 M38 38 L50 38 M46 30 L57 28" stroke="#fff" stroke-width="2.6" stroke-linecap="round" opacity=".9"/></svg>'''
FLEAF = '''<svg viewBox="0 0 42 42" aria-hidden="true"><path d="M6 37C3 22 12 7 29 4c6-1 9 0 10 1 0 14-7 28-23 31-4 1-7 1-10 1z" fill="rgba(255,255,255,.92)"/><path d="M3 40C12 30 22 21 35 9" stroke="#15301c" stroke-width="2.6" stroke-linecap="round" fill="none"/><path d="M15 30l-2-8M21 25l-1-8M27 20v-7M19 30l8 1M24 25l8 0" stroke="#15301c" stroke-width="2" stroke-linecap="round"/></svg>'''
USER = '<svg viewBox="0 0 40 40" fill="none" stroke="#141310" stroke-width="2.6"><circle cx="20" cy="12.5" r="8"/><path d="M5 37c1.5-8.5 7.5-13 15-13s13.5 4.5 15 13" stroke-linecap="round"/></svg>'
NAV = [("aisles.html", "Aisles"), ("compare.html", "Compare"), ("diary.html", "Food diary"), ("shrinkflation.html", "Shrinkflation"), ("guides.html", "Guides")]

def header(r, cur):
    nav = "".join(f'<a href="{r}{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in NAV)
    return f'''<header class="hdr"><div class="hdr-in">
<a class="logo" href="{r}index.html" aria-label="PantryRank home">{LEAF}<span class="wordmark">Pantry<b>Rank</b></span></a>
<nav class="nav" aria-label="Main">{nav}</nav>
<div class="hdr-r"><a class="acct" href="{r}account.html" aria-label="Sign in">{USER}</a><a class="btn" href="{r}account.html">Free account</a></div>
</div></header>'''

def footer(r):
    return f'''<footer class="ftr"><div class="ftr-in">
<a class="flogo" href="{r}index.html" aria-label="PantryRank home">{FLEAF}<span>PantryRank</span></a>
<div class="div"></div><div class="tag">We compare, we never sell.</div>
<div class="aff">Some links may be affiliate links. We may earn a small commission at no extra cost to you.</div>
<nav aria-label="Footer"><a href="{r}about.html">About</a><a href="{r}contact.html">Contact</a><a href="{r}terms.html">Terms</a><a href="{r}privacy.html">Privacy</a><a href="{r}privacy.html#cookies">Cookies</a></nav>
</div></footer>'''

def page(path, title, desc, body, cur="", jsonld=None, search="", r=None, noindex=False):
    if r is None:
        r = "../" * path.count("/")
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in (jsonld or []))
    url = f"{SITE_URL}/{path}".replace("/index.html", "/")
    doc = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{e(url)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
<meta property="og:url" content="{e(url)}"><meta property="og:site_name" content="PantryRank"><meta property="og:locale" content="en_GB">
<meta property="og:image" content="{SITE_URL}/assets/img/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="PantryRank: what you pay for what's in the pack">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2f5d1e">
<link rel="icon" type="image/png" sizes="32x32" href="{r}assets/img/favicon-32.png">
<link rel="icon" type="image/svg+xml" href="{r}assets/img/favicon.svg">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="manifest" href="{r}site.webmanifest">
{'<meta name="robots" content="noindex">' if noindex else ""}
<link rel="preload" href="{r}assets/fonts/source-sans-3-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css">
{ld}
</head>
<body data-root="{r}">
<a class="skip" href="#main">Skip to content</a>
{header(r, cur)}
<main id="main">
{body}
</main>
{footer(r)}
{"<script>window.PR_LIVE=true</script>" if LIVE else ""}<script src="{r}assets/data.js"></script>
<script src="{r}assets/app.js"></script>
<script src="{r}assets/cookie.js" defer></script>
</body>
</html>
'''
    out = os.path.join(DIST, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(doc)
    PAGES.append(path)

TRAY = ('<svg viewBox="0 0 120 86" aria-hidden="true" focusable="false"><rect x="6" y="52" width="108" height="26" rx="9" fill="#e4d9cb"/>'
        '<rect x="16" y="24" width="88" height="17" rx="8.5" fill="#d2b99c"/><rect x="12" y="38" width="90" height="17" rx="8.5" fill="#c9a98a"/><rect x="20" y="52" width="86" height="17" rx="8.5" fill="#d9c0a3"/>'
        '<path d="M26 31h58M22 45h60M30 59h56" stroke="#fff" stroke-opacity=".45" stroke-width="2.4" stroke-linecap="round"/></svg>')
PAGES = []
def status(x):
    return ('<span class="flag">Not available when checked</span>' if x["oos"] else "") + ('<span class="flag">Price may be out of date</span>' if x["stale"] else "")
def initial(x): return re.sub(r"^the\s+", "", x["brand"], flags=re.I)[:1].upper()
def thumb(x, cls="th", alt=""):
    """A real pack photo, or a plain placeholder. Never a made-up picture."""
    if x["img"]:
        return f'<img class="{cls}" src="{x["img"]}" alt="{e(alt)}" loading="lazy" decoding="async" width="96" height="96">'
    return f'<span class="{cls} ph" aria-hidden="true">{e(initial(x))}</span>'
def credit(x):
    return f'Pack photo: <a href="{e(x["imgsrc"])}" rel="nofollow noopener" target="_blank">Open Food Facts contributors</a>, CC BY-SA' if x["img"] else ""
OFF_NOTE = ('<p class="small" style="margin-top:8px">Pack photos come from <a href="https://world.openfoodfacts.org" rel="noopener" target="_blank">Open Food Facts</a> contributors, '
            'shared under CC BY-SA. Packs without a matching photo show a plain tile.</p>') if PIMG else ""
def aisle_img(slug):
    a = AIMG.get(slug)
    return (f'/img/a/{slug}.jpg?v={a["v"]}', a["credit"], a["url"]) if a else None
def word(n): return ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"][n] if 0 <= n <= 10 else str(n)
def ordinal(n): return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
def g(x): return f'<span class="g g{x["grade"]}">{x["grade"]} – {x["word"]}</span>'
def gshort(x): return f'<span class="g g{x["grade"]}" title="{x["grade"]} – {x["word"]} value">{x["grade"]}</span>'
def bandlist(bands=None):
    return '<div class="bands">' + "".join(f'<div class="band"><span class="g g{c}">{c} – {w}</span><span>{rng}</span></div>' for c, w, _, rng in (bands or BANDS)) + "</div>"
def crumbs(r, *parts):
    out = [f'<a href="{r}index.html">Home</a>'] + [f'<a href="{r}{h}">{e(t)}</a>' if h else e(t) for h, t in parts]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + " › ".join(out) + "</nav>"
def bc_ld(*parts):
    lst = [("index.html", "Home")] + list(parts)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": t, "item": f"{SITE_URL}/{h}".replace("/index.html", "/")} for i, (h, t) in enumerate(lst)]}

# ---------------------------------------------------------------- build
shutil.rmtree(DIST, ignore_errors=True)
shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(DIST, "assets"))
shutil.move(os.path.join(DIST, "assets", "site.webmanifest"), os.path.join(DIST, "site.webmanifest"))
data_js = {"bands": [{"g": c, "word": w, "max": m if m < 1e8 else None, "range": rng} for c, w, m, rng in BANDS],
           "items": [{k: x[k] for k in ("id", "name", "brand", "shop", "packG", "pork", "price", "offer", "checked", "note", "grade", "word", "oos", "stale", "rank", "img")} | {"kg": round(x["kg"], 4), "gpp": x["gpp"]} for x in items]}
data_js["aisles"] = {sl: {"name": AL.AISLES[sl]["name"], "thing": AL.AISLES[sl]["thing"], "ing": AL.AISLES[sl]["ing"], "nopct": bool(AL.AISLES[sl].get("nopct"))} for sl in LIVE_AISLES}
data_js["all"] = [{k: x[k] for k in ("id", "aisle", "name", "brand", "shop", "packG", "pct", "price", "grade", "word", "oos", "stale", "img")} | {"kg": round(x["kg"], 4), "gpp": x["gpp"]} for sl in LIVE_AISLES for x in AL_ITEMS[sl]]
open(os.path.join(DIST, "assets", "data.js"), "w").write("window.PR=" + json.dumps(data_js, ensure_ascii=False) + ";")

# ---- home page: the 1:1 build, wired to real pages and real data
h = open(os.path.join(ROOT, "home.src.html")).read()
def rep(a, b, count=1):
    global h
    assert a in h, a[:80]
    h = h.replace(a, b, count)
h = h.replace("url(fonts/", "url(assets/fonts/").replace('src="img/', 'src="assets/img/')
def pick():
    fresh = [x for x in items if not x["stale"] and not x["oos"]] or items
    out = []
    for gr in ("A", "B", "C", "E", "D", "A", "B"):
        c = [x for x in fresh if x["grade"] == gr and x not in out]
        if c and len(out) < 4:
            withp = [x for x in c if x["img"]]  # a sample of the aisle: show packs we have a real photo of where we can
            out.append((withp or c)[0] if gr != "E" else (withp or c)[-1])
    return sorted(out, key=lambda x: x["kg"])
show = pick()
# home: aisle tiles use real photos (Unsplash) when the app has them, otherwise a plain coloured tile. No made-up pictures.
TILE_BG = {"sausages": "#7a4a35", "cheese": "#9c7a2a", "jam": "#8c2f3a", "cereal": "#8a6a3c", "ready-meals": "#4f5d3a"}
for slug in TILE_BG:
    a = aisle_img(slug)
    old = f'<img src="assets/img/{slug}.jpg" alt="">'
    rep(old, (f'<img src="{a[0]}" alt="{e(AISLE_ALT.get(slug, ""))}" loading="lazy">' if a else f'<i class="plain" style="background:{TILE_BG[slug]}" aria-hidden="true"></i>')
        + ('' if slug in LIVE_AISLES else '<b class="soon">Coming soon</b>'))
rep('.tile:hover img{transform:scale(1.04)}', '.tile:hover img{transform:scale(1.04)}\n.tile .plain{position:absolute;inset:0;display:block;margin:0}')
# home chart: a real pack photo (or a plain tile) beside each product
rep('.row .nm{position:absolute;left:30px;top:5px;font-size:27px;font-weight:700;letter-spacing:-.4px;white-space:nowrap}',
    '.row .th{position:absolute;left:24px;top:1px;width:42px;height:42px;border-radius:7px;background:#fff;object-fit:contain;box-shadow:0 0 0 1px #e4dbd0}\n'
    '.row .th.ph{display:flex;align-items:center;justify-content:center;background:#f1ebe3;color:#8b8073;font-size:20px;font-weight:700;box-shadow:none}\n'
    '.row .nm{position:absolute;left:30px;top:5px;font-size:27px;font-weight:700;letter-spacing:-.4px;white-space:nowrap}')

def short(x):
    if x["id"] in SHORT: return SHORT[x["id"]]
    b = x["brand"]
    return b if len(b) <= 13 else b[:12].rstrip() + "…"
rep('<title>PantryRank: everyday food value, ranked and explained</title>',
    '<title>PantryRank: everyday food value, ranked and explained</title>\n<link rel="canonical" href="' + SITE_URL + '/">\n' +
    f'''<meta property="og:title" content="PantryRank: everyday food value, ranked and explained"><meta property="og:type" content="website"><meta property="og:url" content="{SITE_URL}/"><meta property="og:site_name" content="PantryRank"><meta property="og:locale" content="en_GB">
<meta property="og:image" content="{SITE_URL}/assets/img/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="PantryRank: what you pay for what's in the pack">
<meta name="twitter:card" content="summary_large_image">''' + "\n" + """<meta name="theme-color" content="#2f5d1e">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="icon" type="image/svg+xml" href="assets/img/favicon.svg">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">""")
rep('content="Compare everyday food by the price of what is actually in it. Price per kg of declared ingredient, rated A to E. Sample figures.">',
    f'content="Compare UK supermarket food by the price of what is actually in it. {N} pork sausages ranked by price per kg of pork, rated A to E, with prices checked {nice_date(LATEST)}.">')
rep('Warm, light supermarket-style design with food photography. Sample figures and fictional brands.">',
    'Warm, light supermarket-style design with food photography. Real UK supermarket sausages with prices checked by hand.">')
n0 = h.index('<nav class="nav" aria-label="Main">'); n1 = h.index("</nav>", n0) + 6
h = h[:n0] + '<nav class="nav" aria-label="Main">' + "".join(f'<a href="{u}">{t}</a>' for u, t in NAV) + "</nav>" + h[n1:]
rep(".nav a{position:absolute;white-space:nowrap}", ".nav{gap:30px}.nav a{white-space:nowrap}")
rep('<a class="acct" href="#" data-modal="signin" aria-label="Sign in">', '<a class="acct" href="account.html" aria-label="Sign in">')
rep('<a class="btn" href="#" data-modal="account">Free account</a>', '<a class="btn" href="account.html">Free account</a>')
rep('<a class="tile" href="#chart" data-go="chart" style="left:48px', '<a class="tile" href="sausages.html" style="left:48px')
for a, f in [("Cheese", "cheese"), ("Jam", "jam"), ("Cereal", "cereal"), ("Ready meals", "ready-meals")]:
    rep(f'<a class="tile" href="#" data-aisle="{a}"', f'<a class="tile" href="{f}.html"')
rep('<button class="feat" data-modal="changes"', '<a class="feat" href="changes.html"')
rep('<button class="feat" data-modal="diary"', '<a class="feat" href="diary.html"')
rep('<button class="feat" data-modal="shrink"', '<a class="feat" href="shrinkflation.html"')
h = h.replace('<small style="left:136px">Latest pack updates</small>\n  </button>', '<small style="left:136px">Latest pack updates</small>\n  </a>')
h = h.replace('<small style="left:138px">Track meals and spend</small>\n  </button>', '<small style="left:138px">Track meals and spend</small>\n  </a>')
h = h.replace('<small style="left:124px">See size and price changes</small>\n  </button>', '<small style="left:124px">See size and price changes</small>\n  </a>')
assert "</button>\n\n  <footer" not in h and h.count('class="feat"') == 3
rep('<a href="#" data-modal="about" style="left:1192px">About</a>', '<a href="about.html" style="left:1140px">About</a>')
rep('<a href="#" data-modal="contact" style="left:1280px">Contact</a>', '<a href="contact.html" style="left:1212px">Contact</a>')
rep('<a href="#" data-modal="terms" style="left:1380px">Terms</a>', '<a href="terms.html" style="left:1302px">Terms</a><a href="privacy.html" style="left:1374px">Privacy</a>')
rep('<div class="aff">Some links may be affiliate links. If you click and buy, we may earn a small commission at no extra cost to you.</div>',
    '<div class="aff">Some links may be affiliate links. We may earn a small commission at no extra cost to you.</div>')
rep('.ftr nav{position:absolute;top:22px;font-size:21px;font-weight:500}', '.ftr nav{position:absolute;top:23px;font-size:20px;font-weight:500}')
rep('.ftr .aff{position:absolute;left:698px;top:15px;width:450px;font-size:18.5px;', '.ftr .aff{position:absolute;left:698px;top:15px;width:410px;font-size:18px;')
# home: name column never runs into the price; full name stays in the tooltip and label
rep('.row .nm{position:absolute;left:30px;top:5px;font-size:27px;font-weight:700;letter-spacing:-.4px;white-space:nowrap}',
    '.row .nm{position:absolute;left:78px;top:8px;font-size:23px;font-weight:700;letter-spacing:-.4px;white-space:nowrap;max-width:146px;overflow:hidden;text-overflow:ellipsis}')
# home: visible focus on the search box, and on keyboard focus generally
rep('.search input{flex:1;min-width:0;border:0;outline:0;', '.search:focus-within{border-color:#1e4a24;box-shadow:0 0 0 3px rgba(30,74,36,.25)}\na:focus-visible,button:focus-visible{outline:3px solid #2f6d36;outline-offset:2px}\n.search input{flex:1;min-width:0;border:0;outline:0;')
# home on phones: keep the menu as a scrolling row instead of hiding it
rep("""  .hdr{display:flex;align-items:center;justify-content:space-between;padding:10px 16px;position:sticky!important;top:0!important}""",
    """  .hdr{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;padding:10px 16px 0}""")
rep("""  .nav,.acct{display:none}""", """  .acct{display:none}
  .nav{position:static!important;display:flex;order:3;width:100%;gap:14px;justify-content:space-between;font-size:15px;padding:6px 0 10px;overflow-x:auto;scrollbar-width:none}
  .nav::-webkit-scrollbar{display:none}.nav a{position:static!important;padding:6px 0}""")
rep("""  .ftr nav{display:flex;gap:18px;margin-top:10px;font-size:16px}.ftr nav a{position:static}""",
    """  .ftr nav{display:flex;flex-wrap:wrap;gap:0 20px;margin-top:6px;font-size:16px}.ftr nav a{position:static;padding:10px 0}""")
# home: shorter search hint on phones
# home: the fixed 1472px design only where it stays readable (scale 0.8 or more); the phone layout below that
h = h.replace("@media (max-width:899px){", "@media (max-width:1179px){")
rep("  if (innerWidth < 900) { page.style.zoom = \"\"; return; }", "  if (innerWidth < 1180) { page.style.zoom = \"\"; return; }")
rep("</style>", """@media (min-width:1180px){html,body{background:var(--footer)}.stage{background:linear-gradient(180deg,#f2ede6 0,#f2ede6 89px,#efe4d6 89px,#efe4d6 1048px,var(--footer) 1048px)}}
</style>""")
rep("""function fit(){""", """const qBox = document.getElementById("q");
function fit(){
  qBox.placeholder = innerWidth < 600 ? "Try sausages, jam, cheese..." : "Try a product, e.g. sausages, jam, cheese...";""")
rep('<h2 id="ch">Sausage value at a glance</h2>', '<h2 id="ch"><a href="sausages.html" style="color:inherit;text-decoration:none">Sausage value at a glance</a></h2>')
rep('Prices last checked: 13 Dec 2026, 15:10', f'Prices last checked: {nice_date(max(x["checked"] for x in show))}')
rep('<div class="cap">Pork per £1 spent (more is better)</div>',
    f'<div class="cap">Pork per £1 spent (more is better) · <a href="sausages.html" style="color:inherit;padding:6px 0;text-decoration:underline;text-underline-offset:3px">See all {N}</a></div>')
rep(".feat{position:absolute;top:942px;", ".feat{position:absolute;top:942px;color:inherit;")
rep('.row .pr{position:absolute;right:658px;top:5px;font-size:27px;', '.row .pr{position:absolute;right:658px;top:6px;font-size:25px;')
rep("  .tiles{display:flex;gap:10px;overflow-x:auto;padding:4px 16px 10px;scroll-snap-type:x mandatory}",
    "  .tiles{display:flex;gap:10px;overflow-x:auto;padding:4px 16px 10px;scroll-snap-type:x mandatory;scroll-padding:0 16px;scrollbar-width:none}\n  .tiles::-webkit-scrollbar{display:none}")
# real data in place of the sample block
start = h.index("const SAUSAGES = ["); end = h.index("];", start) + 2
rows_js = ",\n  ".join(json.dumps({"id": x["id"], "name": short(x), "full": x["name"], "shop": x["shop"], "shelf": x["price"], "img": x["img"], "ini": initial(x),
                                   "packG": x["packG"], "pork": x["pork"] / 100, "checked": nice_date(x["checked"])}, ensure_ascii=False) for x in show)
h = h[:start] + "const SAUSAGES = [\n  " + rows_js + "\n];" + h[end:]
h = h.replace("// Sample data only. Fictional brands. ", "// Real products, prices read from each shop's page. ")
rep('return `<div class="row" style="top:${i*49}px" data-i="${i}" tabindex="0" aria-label="${r.name}:',
    'return `<a class="row" href="p/${r.id}.html" style="top:${i*49}px" data-i="${i}" aria-label="${r.full}:')
rep("""    <span class="gv" style="left:${462 + w + 32}px;color:${gcol}">${Math.round(g)}g</span>
  </div>`;""", """    <span class="gv" style="left:${462 + w + 32}px;color:${gcol}">${Math.round(g)}g</span>
  </a>`;""")
rep("tip.innerHTML = `<b>${r.name}</b> · ${r.packG}g pack", "tip.innerHTML = `<b>${r.full}</b> · ${r.shop} · ${r.packG}g pack")
rep('<small style="color:#777">Sample figures, fictional brands</small>', '<small style="color:#777">Shelf price checked ${r.checked}. Click for details.${r.img ? " Pack photo: Open Food Facts contributors, CC BY-SA." : ""}</small>')
rep("""    ${i? `<div class="grid" style="top:-3px"></div>`:""}""", """    ${i? `<div class="grid" style="top:-3px"></div>`:""}
    ${r.img ? `<img class="th" src="${r.img}" alt="" width="42" height="42">` : `<span class="th ph" aria-hidden="true">${r.ini}</span>`}""")
# phones: photo in its own column, spanning the name and bar lines
rep("  .rows{position:static}.row{position:relative!important;top:auto!important;height:auto;display:grid;grid-template-columns:1fr auto 34px;gap:4px 10px;align-items:center;padding:6px 0}",
    "  .rows{position:static}.row{position:relative!important;top:auto!important;height:auto;display:grid;grid-template-columns:44px 1fr auto 34px;gap:4px 10px;align-items:center;padding:6px 0}\n"
    "  .row .th{position:static;grid-column:1;grid-row:1/3;width:44px;height:44px;font-size:18px}.row .nm{grid-column:2;grid-row:1;max-width:none;font-size:17px}")
rep("  .badge{width:32px;height:26px;font-size:16px;grid-column:3;grid-row:1}", "  .badge{width:32px;height:26px;font-size:16px;grid-column:4;grid-row:1}")
rep("  .row .pr{grid-column:2;grid-row:1}", "  .row .pr{grid-column:3;grid-row:1}")
rep("  .bar{position:relative;left:0!important;grid-column:1/3;height:16px;top:0;width:calc(100% * var(--p))}", "  .bar{position:relative;left:0!important;grid-column:2/4;grid-row:2;height:16px;top:0;width:calc(100% * var(--p))}")
rep("  .gv{grid-column:3;font-size:15px;left:auto!important}", "  .gv{grid-column:4;grid-row:2;font-size:15px;left:auto!important}")
rep('.row{position:absolute;left:0;width:100%;height:49px;display:block;cursor:default}',
    '.row{position:absolute;left:0;width:100%;height:49px;display:block;cursor:pointer;color:inherit}')
# search goes to real pages
s0 = h.index('document.getElementById("search").addEventListener("submit"'); s1 = h.index("});", s0) + 3
h = h[:s0] + '''document.getElementById("search").addEventListener("submit", e => {
  e.preventDefault();
  const q = document.getElementById("q").value.trim().toLowerCase();
  if (!q || /^(saus|pork|banger)/.test(q)) { location.href = "sausages.html"; return; }
  const shop = SHOPS.find(s => s.toLowerCase().startsWith(q) || q.startsWith(s.toLowerCase()));
  if (shop) { location.href = "sausages.html?shop=" + encodeURIComponent(shop); return; }
  const hits = ALL.filter(x => x.name.toLowerCase().includes(q));
  if (hits.length === 1 || (hits.length && hits[0].name.toLowerCase() === q)) { location.href = "p/" + hits[0].id + ".html"; return; }
  if (hits.length > 1) { location.href = "sausages.html?q=" + encodeURIComponent(q); return; }
  const a = /^(lasag|ready|meal|beef)/.test(q) ? "ready-meals" : /^(chee|ched)/.test(q) ? "cheese" : /^(jam|conserve|straw|pres)/.test(q) ? "jam" : /^(cere|bran|muesli|wheat|shredd|weetabix|oat)/.test(q) ? "cereal" : "";
  if (a) location.href = a + ".html"; else say(`No match for "${q}" yet. Try sausages, jam, cheese, cereal or lasagne.`);
});''' + h[s1:]
rep('<button class="btn" type="submit">Compare</button>', '<button class="btn" type="submit">Search</button>')
rep('<div class="page" id="page">', '<a class="skip" href="#chart">Skip to the sausage chart</a>\n<div class="page" id="page">')
rep('  </header>', '  </header>\n<main id="main" style="display:contents">')
rep('  <footer class="ftr">', '</main>\n  <footer class="ftr">')
rep("</style>", """.skip{position:absolute;left:-9999px;top:8px;z-index:99;background:#fff;color:var(--ink);padding:10px 14px;border-radius:6px;font-weight:700}.skip:focus{left:8px}
.tile .soon{position:absolute;right:12px;top:12px;z-index:1;background:rgba(255,255,255,.92);color:#3a3228;font:700 15px/1 var(--sans);padding:6px 9px;border-radius:999px}
@media (max-width:1179px){.tile .soon{font-size:11px;padding:4px 7px;right:8px;top:8px}}
@media (min-width:600px) and (max-width:1179px){
  .hero h1,.hero p,.search,.card,.feat{max-width:760px;margin-left:auto!important;margin-right:auto!important}
  .card,.feat{width:calc(100% - 32px)!important}
  .hero-photo{height:300px}.hero h1{font-size:48px;line-height:48px;margin-top:-34px}
  .tiles{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));max-width:760px;margin:0 auto;padding:6px 0 10px;overflow:visible}
  .tile{width:auto!important;height:110px}
  .nav{justify-content:flex-start!important;gap:28px!important}
}
@media (max-width:349px){.nav a:last-child{display:none}}
@media (max-width:399px){.nav{gap:8px!important;font-size:13.5px!important}.wordmark{font-size:24px!important}.hdr .btn{padding:0 10px!important;font-size:14px!important}}
</style>""")
m0 = h.index("// modals"); m1 = h.index('document.getElementById("search").addEventListener("submit"')
h = h[:m0] + """const toast = document.getElementById("toast");
function say(t){ toast.textContent=t; toast.classList.add("on"); clearTimeout(say.t); say.t=setTimeout(()=>toast.classList.remove("on"),2600); }
""" + h[m1:]
rep('<div class="modal" id="modal" role="dialog" aria-modal="true"><div class="sheet"><button class="x" aria-label="Close" data-close>×</button><div id="mbody"></div></div></div>\n', '')
c0 = h.index("/* modal */"); c1 = h.index(".toast{")
h = h[:c0] + h[c1:]
rep('<div class="toast" id="toast"></div>', '<div class="toast" id="toast" role="status" aria-live="polite"></div>')
rep("// fit the 1472px desktop design", "const ALL = " + json.dumps([{"id": x["id"], "name": x["name"]} for x in items], ensure_ascii=False) + ";\nconst SHOPS = " + json.dumps(SHOPS) + ";\n// fit the 1472px desktop design")
rep('<datalist id="products"><option value="Sausages"><option value="Cheese"><option value="Jam"><option value="Cereal"><option value="Ready meals"></datalist>',
    '<datalist id="products"><option value="Sausages">' + "".join(f'<option value="{e(x["name"])}">' for x in items) + '<option value="Cheese"><option value="Jam"><option value="Cereal"><option value="Ready meals"></datalist>')
h = h.replace("{name:\"", "{name:\"")
rep("</body>", '<script src="assets/cookie.js" defer></script>\n</body>')
if LIVE:
    rep("</body>", """<script>fetch("/api/me",{credentials:"same-origin"}).then(r=>r.ok?r.json():null).then(j=>{if(j&&j.email)document.querySelector(".hdr .btn").textContent="My account"}).catch(()=>{})</script>
</body>""")
open(os.path.join(DIST, "index.html"), "w").write(h)
PAGES.append("index.html")

def aisle_banner(slug):
    a = aisle_img(slug)
    if not a: return ""
    return (f'<figure class="banner"><img src="{a[0]}" alt="{e(AISLE_ALT.get(slug, ""))}" width="1200" height="400">'
            f'<figcaption><a href="{e(a[2])}" rel="nofollow noopener" target="_blank">{e(a[1])}</a></figcaption></figure>')
# ---- aisle pages and product pages (one set per live aisle)
def build_aisle(slug, items):
    A = AL.AISLES[slug]; BANDS = A["bands"]
    ING, ICAP, THING = A["ing"], A["ing_cap"], A["thing"]
    N = len(items); SHOPS = sorted({x["shop"] for x in items}); LATEST = max(x["checked"] for x in items)
    fname = f"{slug}.html"
    NP = bool(A.get("nopct")); PL = A.get("pct_label", f"{ICAP} on label")
    maxg = max(x["gpp"] for x in items)
    rows = []
    for x in items:
        flag = status(x)
        rows.append(f'''<tr data-shop="{e(x["shop"])}" data-gpp="{x["gpp"]}" data-kg="{x["kg"]:.4f}" data-shelf="{x["price"]}" data-pct="{x["pct"]}" data-oos="{int(x["oos"])}">
<td class="c-rank num">{x["rank"]}</td>
<td class="nm"><div class="pn">{thumb(x)}<div><a href="p/{x["id"]}.html">{e(x["name"])}</a>{flag}<small>{e(x["shop"])} · checked {nice_date(x["checked"])[:-5]}</small></div></div></td>
<td class="c-shelf num">{money(x["price"])}</td><td class="c-pack num">{x["packG"]}g</td>{"" if NP else '<td class="c-pork num">' + str(x["pct"]) + "%</td>"}
<td class="c-kg num big" data-sub="/kg · {x["gpp"]}g {ING} per £1">{money(x["kg"])}</td>
<td class="c-gpp num">{x["gpp"]}g</td>
<td class="c-meter"><div class="meter"><i style="width:{round(100*x["gpp"]/maxg)}%;background:var(--bar{x["grade"]})"></i></div></td>
<td class="c-grade">{gshort(x)}</td></tr>''')
    best = items[0]; worst = items[-1]
    top = next((x for x in items if not x["stale"] and not x["oos"]), items[0])
    faq = A["faq"]
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    list_ld = {"@context": "https://schema.org", "@type": "ItemList", "name": f"{THING.capitalize()} ranked by price per kg of {ING}",
               "itemListElement": [{"@type": "ListItem", "position": x["rank"], "url": f"{SITE_URL}/p/{x['id']}.html", "name": x["name"]} for x in items]}
    chips = '<button class="chip all" type="button" aria-pressed="true">All shops</button>' + "".join(f'<button class="chip" type="button" data-shop="{e(s)}" aria-pressed="false">{e(s)}</button>' for s in SHOPS)
    page(fname, f"{THING.capitalize()} ranked by price per kg of {ING} | PantryRank",
         f"{N} UK supermarket {THING} ranked by what you pay for the {ING} inside. From {money(best['kg'])} to {money(worst['kg'])} per kg of {ING}. Checked {nice_date(LATEST)}.",
         f'''{crumbs("", ("", A["name"]))}{aisle_banner(slug)}
<div class="aisle-top"><div>
<h1>{e(A["h1"])}</h1>
<p class="lede">{A.get("lede") or f"We take each pack's shelf price and divide it by the {ING} actually in it, from the percentage on the label."} {N} packs from {len(SHOPS)} shops, from {money(best["kg"])} to {money(worst["kg"])} per kg{"" if NP else " of " + ING}.</p></div>
<aside class="card pick" aria-label="Best value today"><p class="small"><b>Best value today</b></p>
<div class="pick-h">{thumb(top, "th big")}<div><h2 class="h3" style="margin-top:6px"><a href="p/{top["id"]}.html">{e(top["name"])}</a></h2><p class="small">{e(top["shop"])} · {top["packG"]}g{"" if NP else f" · {top['pct']}% {ING}"} · {money(top["price"])}</p></div></div>
<p class="stat">{money(top["kg"])} <small>per kg{"" if NP else " of " + ING}</small></p><p class="small">{top["gpp"]}g for every £1. {g(top)}</p></aside></div>
<section class="card" aria-labelledby="t1">
<h2 id="t1" style="display:flex;gap:12px;align-items:baseline;flex-wrap:wrap"><span id="t1t">All {THING}</span> <span class="small" id="count"></span></h2>
<div class="tools">
<label for="sort">Sort by <select id="sort"><option value="gpp">{"Best value first" if A.get("nopct") else ICAP + " per £1 (best first)"}</option><option value="shelf">Shelf price</option>{"" if A.get("nopct") else f'<option value="pct">{ICAP} %</option>'}</select></label>
<label><input type="checkbox" id="hideoos"> Hide packs not available</label>
</div>
<div class="chips" role="group" aria-label="Filter by shop">{chips}</div>
<table class="rank{" nopct" if A.get("nopct") else ""}" id="rank" data-thing="{e(THING)}" data-one="{e(A["one"])}" style="margin-top:14px"><colgroup><col class="c1"><col><col class="c3"><col class="c4">{"" if NP else '<col class="c5">'}<col class="c6"><col class="c7"><col class="c8"><col class="c9"></colgroup><thead><tr><th class="num" title="Rank for value">#</th><th>Product</th><th class="num">Shelf</th><th class="num">Pack</th>{"" if NP else '<th class="num c-pork">' + ICAP + "</th>"}<th class="num">{"£ per kg" if NP else "£/kg " + ING}</th><th class="num">{"Per £1" if NP else ICAP + " per £1"}</th><th><span class="sr">Bar</span></th><th class="c-grade">Grade</th></tr></thead>
<tbody>{"".join(rows)}</tbody></table>
{OFF_NOTE if slug == "sausages" else ""}<p class="small" style="margin-top:12px">Prices are regular shelf prices read from each shop's own website on the date shown. Offers and loyalty prices are listed on each product page but don't change the grade. Always check the pack before you buy.</p>
</section>
<div class="grid2 even">
<div class="stack">
<section class="card"><h2>How we grade</h2>{bandlist(BANDS)}<p class="small" style="margin-top:12px">Grades are for value only: what you pay for the {ING}. They say nothing about taste, welfare or quality.</p></section>
<section class="card"><h2>The sum</h2>{"<p class='sum'>shelf price ÷ pack kg<br>= £ per kg</p>" if NP else f"<p class='sum'>shelf price ÷ (pack kg × {ING} %)<br>= £ per kg of {ING}</p>"}<p class="small">Example: {e(top["name"])}, {money(top["price"])} ÷ {f"{top['packG']/1000:.3f} kg" if NP else f"({top['packG']/1000:.3f} kg × {top['pct']}%)"} = <b>{money(top["kg"])}</b> per kg{"" if NP else " of " + ING}.</p><p style="margin-top:10px"><a href="guide-how-we-work-out-value.html">Read the full method</a></p></section>
</div>
<section class="card faq"><h2>Questions</h2>{"".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faq)}</section>
</div>''', cur="aisles.html", jsonld=[bc_ld((fname, A["name"])), list_ld, faq_ld])

    # ---- product pages
    for x in items:
        near = sorted(sorted((y for y in items if y is not x), key=lambda y: abs(y["kg"] - x["kg"]))[:4], key=lambda y: y["kg"])
        better = [y for y in items if y["kg"] < x["kg"] and not y["oos"] and not y["stale"]][:3]
        idx = "ABCDE".index(x["grade"])
        scale = "".join(f'<span class="{"on" if i == idx else ""}" style="background:var(--{c.lower()})"></span>' for i, (c, *_) in enumerate(BANDS))
        offer = f'<p class="note"><b>Offer when checked:</b> {e(re.sub(r"^Offer\s+", "", x["offer"]))}. We grade on the regular shelf price of {money(x["price"])}, so the offer doesn\'t change the grade.</p>' if x["offer"] else ""
        note = (f'<p class="note">{e(x["note"])}</p>' if x["note"] and not (x["stale"] and "stored copy" in x["note"]) else "") + (f'<p class="note">We last confirmed this price on {nice_date(x["checked"])}. It may have changed since, so check the shop.</p>' if x["stale"] else "")
        ld = {"@context": "https://schema.org", "@type": "Product", "name": x["name"], "brand": {"@type": "Brand", "name": x["brand"]},
              "description": f"{x['packG']}g pack{'' if NP else f', {x[chr(112)+chr(99)+chr(116)]}% {ING}'}. {money(x['kg'])} per kg at {x['shop']}.",
              **({"image": SITE_URL + x["img"]} if x["img"] else {}),
              "offers": {"@type": "Offer", "price": f"{x['price']:.2f}", "priceCurrency": "GBP", "url": x["url"],
                         "availability": "https://schema.org/OutOfStock" if x["oos"] else "https://schema.org/InStock",
                         "seller": {"@type": "Organization", "name": x["shop"]}}}
        def li(y, right):
            return (f'<li>{gshort(y)}{thumb(y, "th sm")}<span class="grow"><a href="{y["id"]}.html">{e(y["name"])}</a>'
                    f'{status(y)}<span class="sub">{e(y["shop"])} · {y["packG"]}g{"" if NP else f" · {y['pct']}% {ING}"}<span class="m-price"> · {right}</span></span></span><b>{right}</b></li>')
        others = "".join(li(y, money(y["kg"]) + "<small> /kg</small>") for y in near)
        bet = ("<h2>Better value right now</h2><ul class='list'>" + "".join(li(y, money(y["kg"]) + "<small> /kg</small>") for y in better) + "</ul>") if better else f"<h2>Best value in the aisle</h2><p style='margin-top:10px'>No pack we compare gives you more for your money.</p>"
        photo = (thumb(x, "th xl", "Pack of " + x["name"]) if x["img"] else f'<div class="th xl ph" role="img" aria-label="No pack photo yet">{TRAY}<span>No pack photo yet</span></div>')
        page(f"p/{x['id']}.html", f"{x['name']}: {money(x['kg'])} per kg{'' if NP else ' of ' + ING} | PantryRank",
             f"{x['name']} at {x['shop']}: {x['packG']}g for {money(x['price'])}{'' if NP else f', {x[chr(112)+chr(99)+chr(116)]}% {ING}'}. That's {money(x['kg'])} per kg{'' if NP else ' of ' + ING}, rated {x['grade']} ({x['word']}) for value. Checked {nice_date(x['checked'])}.",
             f'''{crumbs("../", (fname, A["name"]), ("", x["name"]))}
<div class="phero">
<figure class="pphoto">{photo}<figcaption class="small">{credit(x) or 'We only show a real photo of this exact pack, and we haven\'t found one yet. <a href="../contact.html?topic=photo&amp;product=' + e(x["name"]) + '">Know where to find one?</a>'}</figcaption></figure>
<div class="pinfo">
<h1>{e(x["name"])}</h1>
<p class="lede">{e(x["shop"])} · {x["packG"]}g pack{"" if NP else f" · {x['pct']}% {ING}"} · {money(x["price"])} shelf price</p>
<p class="rankline">{g(x)}<span class="small">Ranked {ordinal(x["rank"])} of {N} {THING} for value</span>{status(x)}</p>
<p class="stat">{money(x["kg"])} <small>per kg{"" if NP else " of " + ING}</small></p>
<p class="gpp"><b>{x["gpp"]}g</b> {"" if NP else "of " + ING + " "}for every £1 you spend.</p>
<div class="scale" aria-hidden="true">{scale}</div><div class="scale-l" aria-hidden="true">{"".join(f"<span>{c}</span>" for c, *_ in BANDS)}</div>
<p class="actions"><a class="btn ext" href="{e(x["url"])}" rel="nofollow noopener" target="_blank">See it at {e(x["shop"])}<span class="sr"> (opens in a new tab)</span></a><a class="btn ghost" href="../compare.html#{x["id"]}">Compare</a></p>
<p class="small">Prices change. Check the shop's page before you buy. <a href="../contact.html?topic=wrong-price&amp;product={e(x["name"])}">Report a problem with this page</a></p>
</div></div>
<div class="grid2 even">
<section class="card"><h2>How we worked it out</h2>
<p class="sum">{f"{money(x['price'])} ÷ {x['packG']/1000:.3f} kg<br>= <b>{money(x['kg'])} per kg</b>" if NP else f"{money(x['price'])} ÷ ({x['packG']/1000:.3f} kg × {x['pct']}%)<br>= {money(x['price'])} ÷ {x['packG']*x['pct']/100000:.4f} kg of {ING}<br>= <b>{money(x['kg'])} per kg of {ING}</b>"}</p>
{offer}{note}
<p class="small" style="margin-top:12px">Grades are for value only. They say nothing about taste, welfare or quality.</p>
</section>
<section class="card"><h2>Pack details</h2>
<dl class="kv" style="margin-top:14px"><dt>Shop</dt><dd>{e(x["shop"])}</dd><dt>Brand</dt><dd>{e(x["brand"])}</dd><dt>Pack</dt><dd>{x["packG"]}g</dd>{"" if NP else f"<dt>{PL}</dt><dd>{x['pct']}%</dd><dt>{A.get("inpack", ICAP + " in pack")}</dt><dd>{round(x['packG']*x['pct']/100)}g</dd>"}<dt>Shelf price</dt><dd>{money(x["price"])}</dd><dt>Price checked</dt><dd>{nice_date(x["checked"])}</dd></dl>
</section></div>
<div class="grid2 even"><section class="card">{bet}</section><section class="card"><h2>Similar price per kg</h2><ul class="list">{others}</ul></section></div>''',
             jsonld=[bc_ld((fname, A["name"]), (f"p/{x['id']}.html", x["name"])), ld])
    return dict(top=top, best=best, worst=worst, N=N, SHOPS=SHOPS, LATEST=LATEST)

for _slug in LIVE_AISLES:
    _r = build_aisle(_slug, AL_ITEMS[_slug])
    if _slug == "sausages":
        top, best, worst = _r["top"], _r["best"], _r["worst"]

# ---- all aisles
def aisle_card(slug):
    A = AL.AISLES[slug]; its = AL_ITEMS[slug]
    best_ = next((x for x in its if not x["stale"] and not x["oos"]), its[0]); NP = bool(A.get("nopct"))
    a = aisle_img(slug)
    img = f'<img src="{a[0]}" alt="{e(AISLE_ALT.get(slug, ""))}" loading="lazy" width="400" height="200" style="width:100%;height:140px;object-fit:cover;border-radius:10px;margin-bottom:12px">' if a else ""
    return (f'<a class="card" href="{slug}.html" style="text-decoration:none;color:inherit;display:block">{img}<h2 style="font-size:23px">{e(A["name"])}</h2>'
            f'<p class="small">{len(its)} {e(A["thing"])} from {len({x["shop"] for x in its})} shops.</p>'
            f'<p class="small" style="margin-top:8px">Best value now: <b>{e(best_["name"])}</b>, {money(best_["kg"])} per kg{"" if NP else " of " + A["ing"]}.</p>'
            f'<p style="margin-top:12px;color:var(--green);font-weight:700">See the ranking ›</p></a>')
soon = [(sl, AL.AISLES[sl]["name"]) for sl in AL.AISLES if sl not in LIVE_AISLES]
page("aisles.html", "All aisles | PantryRank", "Every aisle PantryRank ranks, with the best value in each.",
     f'''{crumbs("", ("", "Aisles"))}<h1>Aisles</h1><p class="lede">Each aisle is ranked on the same sum: what you pay for the main ingredient. Pick one.</p>
<div class="grid3">{"".join(aisle_card(sl) for sl in LIVE_AISLES)}</div>
{f'<p class="small" style="margin-top:16px">Coming soon: {e(", ".join(n for _, n in soon))}.</p>' if soon else ""}''', cur="aisles.html")

# ---- compare
page("compare.html", "Compare packs side by side | PantryRank",
     "Pick up to three packs from the same aisle and compare what you pay for the main ingredient in each one.",
     f'''{crumbs("", ("", "Compare"))}<h1>Compare side by side</h1>
<p class="lede">Pick an aisle, then up to three packs. The bars show how much of the main ingredient each one gives you for £1.</p>
<div class="cmp" id="cmp"></div>
<p class="small" style="margin-top:16px">Want the full list? <a href="aisles.html">See every aisle ranked.</a></p>''', cur="compare.html")

# ---- diary
page("diary.html", "Free food diary | PantryRank",
     "A free, simple food diary: log meals and what you spent. Personal suggestions stay off unless you turn them on.",
     f'''{crumbs("", ("", "Food diary"))}<h1>Food diary</h1>
<p class="lede">Log what you eat and what it cost. It's free.</p><p class="small" id="d-where">{"Loading your diary..." if LIVE else "For now your diary stays in this browser on this device, and nothing is sent to us."}</p>
<p class="note" id="nostore" hidden>This browser isn't letting us save, so your diary will clear when you leave the page.</p>
<div class="grid2" id="diary">
<section class="card"><h2>Add a meal</h2>
<form class="form" id="d-form"><label>Date<input type="date" id="d-date" required></label>
<label>Meal<select id="d-meal"><option>Breakfast</option><option>Lunch</option><option>Dinner</option><option>Snack</option></select></label>
<label class="wide">Food<input id="d-food" placeholder="e.g. sausage and mash" required></label>
<label>Cost £<input id="d-cost" type="number" min="0" step="0.01" inputmode="decimal"></label>
<label>kcal (optional)<input id="d-kcal" type="number" min="0" step="1" inputmode="numeric"></label>
<button class="btn" type="submit" style="height:44px;grid-column:1">Add meal</button></form>
<div id="d-list" style="margin-top:8px"></div>
<p id="d-tools" hidden style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap"><button class="btn ghost" type="button" id="d-copy">Copy as CSV</button><button class="btn ghost" type="button" id="d-clear">Clear diary</button></p>
</section>
<aside><section class="card" style="margin-top:0"><h2>Last 7 days</h2><p class="stat" id="d-week">£0.00</p><p class="small">Total spend you've logged.</p></section>
<section class="card"><h2>Your choices</h2>
<label class="sw"><span><b>Food diary</b><br><span class="small">Needed to keep your meals.</span></span><input type="checkbox" checked disabled></label>
<label class="sw"><span><b>Personal suggestions</b><br><span class="small">Swap ideas based on your diary. Off until you turn it on.</span></span><input type="checkbox" id="sw-suggest"></label>
<label class="sw"><span><b>Offers and news by email</b><br><span class="small">{"We don't send marketing emails yet. This saves your choice." if LIVE else "Saved as a choice now. Emails start when accounts launch."}</span></span><input type="checkbox" id="sw-email"></label></section>
<section class="card"><h2>Suggestions</h2><div id="d-suggest"></div></section></aside></div>''', cur="diary.html")

# ---- changes and shrinkflation
byid = {x["id"]: x for r_ in AL_ITEMS.values() for x in r_}
LABEL = {"price": "Shelf price", "pack_g": "Pack size", "pct": "On the label"}
def fmt(field, v):
    v = float(v)
    return money(v) if field == "price" else (f"{v:g}g" if field == "pack_g" else f"{v:g}%")
def change_rows(rows):
    out = []
    for c in rows:
        x = byid.get(c["id"])
        if not x: continue
        up = float(c["new"]) > float(c["old"])
        worse = up if c["field"] == "price" else not up
        ing = AL.AISLES[x.get("aisle", "sausages")]["ing"]
        tag = {"price": ("Price up", "Price down"), "pack_g": ("Bigger pack", "Smaller pack"), "pct": (f"More {ing}", f"Less {ing}")}[c["field"]][0 if up else 1]
        out.append(f'''<li><span class="g {"gE" if worse else "gA"}" style="min-width:120px">{tag}</span>
<span class="grow"><a href="p/{x["id"]}.html">{e(x["name"])}</a><br><span class="small">{e(x["shop"])} · {LABEL[c["field"]]}: {fmt(c["field"], c["old"])} → <b>{fmt(c["field"], c["new"])}</b></span></span>
<span class="small">{nice_date(c["seen"][:10])}</span></li>''')
    return "".join(out)
LIVE_ITEMS = [x for sl in LIVE_AISLES for x in AL_ITEMS[sl]]
TOTAL = len(LIVE_ITEMS); ALLSHOPS = sorted({x["shop"] for x in LIVE_ITEMS})
first_check = "2026-12-13"  # the day we began recording (some stored shop pages carry earlier dates)
for path, title, h1, lede, cur, rows in [
    ("changes.html", "Product changes | PantryRank", "Product changes",
     "Every change we spot to a pack's price, size or recipe, newest first.", "", CHANGES),
    ("shrinkflation.html", "Shrinkflation feed | PantryRank", "Shrinkflation feed",
     "Packs that got smaller or cut the main ingredient, so you get less for your money.", "shrinkflation.html",
     [c for c in CHANGES if c["field"] in ("pack_g", "pct") and float(c["new"]) < float(c["old"])])]:
    if rows:
        body = f'<ul class="list">{change_rows(rows)}</ul>'
    elif path == "changes.html":
        body = f'<h2>No changes yet</h2><p style="margin-top:8px">We\'re watching {TOTAL} packs from {len(ALLSHOPS)} shops, with records from {nice_date(first_check)}. When a price, pack size or ingredient % changes, it shows here with the old and new figures and the date we saw it.</p>'
    else:
        body = f'<h2>No shrinkflation spotted yet</h2><p style="margin-top:8px">None of the {TOTAL} packs we watch has got smaller or cut its main ingredient since {nice_date(first_check)}. If one does, it shows here straight away, with the before and after.</p>'
    how = ("Some shops are checked automatically each day. The rest are updated by hand, and every product shows the date it was last checked." if path == "changes.html" else
           "Shrinkflation is when a pack gets smaller, or the main ingredient is cut, while the price stays the same or goes up. We compare each pack's weight and main-ingredient % with what we recorded before.")
    page(path, title, lede,
         f'''{crumbs("", ("", h1))}<h1>{h1}</h1><p class="lede">{lede}</p>
<div class="grid2"><section class="card">{body}</section>
<aside class="card"><h2>How it works</h2><p style="margin-top:8px">{how} A reading that changes the pack size or pork % is only shown after two checks agree, so a website glitch can't fool it.</p>
<p style="margin-top:14px"><a class="btn" href="sausages.html">See the rankings</a></p></aside></div>''', cur=cur)

# ---- guides
lowest_pct = min(items, key=lambda x: x["pork"]); highest_pct = max(items, key=lambda x: x["pork"])
over90 = [x for x in items if x["pork"] >= 90]; under50 = [x for x in items if x["pork"] < 50]
avg = lambda xs: sum(x["kg"] for x in xs) / len(xs) if xs else 0
# A high-pork pack and a low-pork pack to contrast: the cheapest-per-kg-of-pork pack at 90%+ and the dearest at under 50%.
heck = min(over90, key=lambda x: x["kg"]) if over90 else items[0]
rich = max(under50 or [items[-1]], key=lambda x: x["kg"])
premium_wins = heck["kg"] < rich["kg"]
guides = [
    ("guide-how-much-pork-is-in-a-sausage.html", "How much pork is really in a sausage?",
     "The legal minimum, what the label tells you, and the range we found across UK supermarket packs.",
     f'''<p>Turn any pack over and the ingredients list starts with the pork, followed by a percentage in brackets. That number is the share of pork in the sausage, by weight, before cooking.</p>
<h2 style="margin-top:22px">The legal minimum is 42%</h2>
<p>In the UK, a product sold as a pork sausage must contain at least 42% pork. The rule is in <a href="https://www.legislation.gov.uk/uksi/2014/3001/schedules" rel="noopener">the Products Containing Meat etc. (England) Regulations 2014</a>, with matching rules in <a href="https://www.legislation.gov.uk/ssi/2014/289/schedule" rel="noopener">Scotland</a>, Wales and Northern Ireland.</p>
<h2 style="margin-top:22px">What we found</h2>
<p>Across the {N} packs we checked, pork ranged from {lowest_pct["pork"]}% ({e(lowest_pct["name"])}) to {highest_pct["pork"]}% ({e(highest_pct["name"])}). {word(len(under50)).capitalize()} {"pack was" if len(under50) == 1 else "packs were"} under 50% and {word(len(over90))} {"was" if len(over90) == 1 else "were"} 90% or more.</p>
<p>The rest of the sausage is mostly water, a filler such as rusk, rice flour or starch, salt, seasoning and preservatives.</p>
<h2 style="margin-top:22px">Why it matters for price</h2>
<p>A cheaper shelf price doesn't always mean cheaper pork. <a href="p/{rich["id"]}.html">{e(rich["name"])}</a> costs {money(rich["price"])} with {rich["pork"]}% pork, which works out at {money(rich["kg"])} per kg of pork. <a href="p/{heck["id"]}.html">{e(heck["name"])}</a> costs {money(heck["price"])} with {heck["pork"]}% pork: {money(heck["kg"])} per kg of pork.</p>
'''),
    ("guide-is-the-premium-pack-worth-it.html", "Is the premium pack ever worth it?",
     "When paying more on the shelf gets you more pork for your money, using real prices.",
     f'''<p>Premium packs cost more on the shelf, but they usually contain more pork. So which gives you more pork for each pound?</p>
<h2 style="margin-top:22px">The short answer</h2>
<p>Sometimes. In our latest figures, packs with 90% pork or more averaged {money(avg(over90))} per kg of pork ({len(over90)} packs). Packs under 50% pork averaged {money(avg(under50))} ({len(under50)} packs). The cheapest pork overall came from {e(items[0]["name"])} at {money(items[0]["kg"])} per kg, with {items[0]["pork"]}% pork.</p>
<h2 style="margin-top:22px">{"Where premium wins" if premium_wins else "A close look"}</h2>
<p>{e(heck["name"])} ({heck["pork"]}% pork) gives you {heck["gpp"]}g of pork per £1. {e(rich["name"])} ({rich["pork"]}% pork) gives you {rich["gpp"]}g. {"Here the high-pork pack is better value for the meat." if premium_wins else "Here the low-pork pack still works out cheaper per kg of pork."}</p>
<h2 style="margin-top:22px">Where it doesn't</h2>
<p>The highest-priced packs per kg of pork are often premium ranges with smaller packs. The pork share is high, but so is the price. Check the grade, not the label on the front.</p>
<p class="note">These grades are about value only. A premium pack may still be worth it to you for taste, welfare or where the pork comes from.</p>
'''),
    ("guide-how-we-work-out-value.html", "How we work out value",
     "Our method: price per kg of the declared ingredient, the five grades and where our data comes from.",
     f'''<h2>The sum</h2>
<p class="sum">£ per kg of pork = shelf price ÷ (pack weight in kg × pork %)</p>
<p>Pork per £1 is the same thing turned round: 1,000g divided by the price per kg of pork.</p>
<p>Every aisle uses the same sum with its own main ingredient: pork in sausages, fruit in jam, beef in lasagne and wholegrain in cereal. For plain cheddar blocks the cheese share is 100%, so it is simply the price per kg. Each aisle has its own grade bands, because £7 per kg is cheap for sausages and very cheap for jam, but not for lasagne.</p>
<h2 style="margin-top:22px">The grades</h2>{bandlist()}
<p style="margin-top:12px">Grades describe value for money on the main ingredient. They don't say anything about taste, welfare, quality or health.</p>
<h2 style="margin-top:22px">Where the numbers come from</h2>
<ul><li>Shelf price, pack weight and pork percentage are read from each shop's own product page.</li>
<li>We use the regular shelf price. Offers and loyalty prices are shown, but they don't change a grade.</li>
<li>Each product shows the date we checked it. A few were read from stored copies of a shop page, and say so.</li>
<li>If a shop page and the pack disagree, the pack wins. Tell us and we'll fix it.</li></ul>
<h2 style="margin-top:22px">Money</h2>
<p>We compare, we never sell. Some links to shops may earn us a commission. That never changes a rating, and every product is ranked by the same sum.</p>'''),
]
def best_card(r=""):
    """Today's best-value pack with an up-to-date price, as a side card."""
    return (f'<section class="card side-pick"><p class="small"><b>Best value today</b></p>'
            f'<div class="pick-h">{thumb(top, "th big")}<div><h3><a href="{r}p/{top["id"]}.html">{e(top["name"])}</a></h3>'
            f'<p class="small">{e(top["shop"])} · {top["packG"]}g · {top["pork"]}% pork</p></div></div>'
            f'<p class="stat">{money(top["kg"])} <small>per kg of pork</small></p><p class="small">{g(top)}</p>'
            f'<p style="margin-top:14px"><a class="btn" href="{r}sausages.html">See all {N} ranked</a></p></section>')
def more_guides(cur):
    return ('<section class="card"><h2>More guides</h2><ul class="list" style="margin-top:8px">' +
            "".join(f'<li><a class="grow" href="{p}">{e(t)}</a><span aria-hidden="true">›</span></li>' for p, t, d, _ in guides if p != cur) + '</ul></section>')
for path, t, d, body in guides:
    page(path, f"{t} | PantryRank", d, f'''{crumbs("", ("guides.html", "Guides"), ("", t))}<h1>{e(t)}</h1><p class="lede">{e(d)}</p>
<div class="withside"><article class="card prose">{body}</article><aside class="side">{best_card()}{more_guides(path)}</aside></div>''', cur="guides.html",
         jsonld=[{"@context": "https://schema.org", "@type": "Article", "headline": t, "description": d, "dateModified": LATEST, "publisher": {"@type": "Organization", "name": "PantryRank"}}])
page("guides.html", "Guides to food value | PantryRank", "Plain guides to reading food labels and getting more for your money.",
     f'''{crumbs("", ("", "Guides"))}<h1>Guides</h1><p class="lede">Plain guides to reading labels and getting more for your money.</p>
<div class="grid3">{"".join(f'<a class="card" href="{p}" style="text-decoration:none;color:inherit;display:block"><h2 style="font-size:23px">{e(t)}</h2><p class="small">{e(d)}</p><p style="margin-top:12px;color:var(--green);font-weight:700">Read the guide ›</p></a>' for p, t, d, _ in guides)}</div>''', cur="guides.html")

# ---- other aisles (coming)
fresh3 = [x for x in items if not x["stale"] and not x["oos"]][:3]
for slug, name, how in [("cheese", "Cheese", "price per kg, compared within each type, such as mature cheddar"),
                        ("jam", "Jam", "price per kg of fruit, using the 'prepared with Xg of fruit per 100g' line on the label"),
                        ("cereal", "Cereal", "price per kg of the main grain or the named ingredient, such as oats"),
                        ("ready-meals", "Ready meals", "price per kg of the named meat or fish, from the percentage on the label")]:
    if slug in LIVE_AISLES: continue
    are = name.endswith("s")
    page(f"{slug}.html", f"{name} value | PantryRank", f"{name} {'are' if are else 'is'} being added to PantryRank.",
         f'''{crumbs("", ("", name))}{aisle_banner(slug)}<h1>{name} {"are" if are else "is"} coming soon</h1><p class="lede">{"They" if are else "It"} will be ranked by {how}.</p>
<section class="card"><h2>Meanwhile, in sausages</h2><p class="small" style="margin-top:6px">Sausages are the first aisle: {N} packs ranked by what you pay for the pork. The best value with an up-to-date price:</p>
<ul class="list" style="margin-top:8px">{"".join(f'<li>{gshort(y)}{thumb(y, "th sm")}<span class="grow"><a href="p/{y["id"]}.html">{e(y["name"])}</a><span class="sub">{e(y["shop"])} · {y["packG"]}g · {y["pork"]}% pork<span class="m-price"> · {money(y["kg"])}<small> /kg</small></span></span></span><b>{money(y["kg"])}<small> /kg</small></b></li>' for y in fresh3)}</ul>
<p style="margin-top:14px"><a class="btn" href="sausages.html">See all {N} ranked</a></p></section>''')

# ---- about, contact, terms, privacy, account
AISLE_NAMES = {"sausages": "Sausages", "cheese": "Cheese", "jam": "Jam", "cereal": "Cereal", "ready-meals": "Ready meals"}
credits_list = ("<ul class='credits'>" + "".join(f'<li><span>{AISLE_NAMES.get(k, k)}</span><a href="{e(v["url"])}" rel="nofollow noopener" target="_blank">{e(v["credit"].replace("Photo by ", "").replace(" on Unsplash", ""))}</a></li>' for k, v in AIMG.items()) + "</ul>") if AIMG else ""
page("about.html", "About PantryRank", "PantryRank compares everyday food by the price of what's actually in it.",
     f'''{crumbs("", ("", "About"))}<h1>About PantryRank</h1><p class="lede">We compare everyday food by the price of what's actually in it, not just the price on the shelf.</p>
<div class="withside"><article class="card prose"><h2>Why</h2><p>Two packs can look the same and cost the same, but one may contain twice as much of the thing you're buying. The percentage is on the label, but it's small print. We turn it into a price you can compare.</p>
<h2 style="margin-top:22px">How</h2><p>We divide the shelf price by the amount of the main ingredient in the pack. <a href="guide-how-we-work-out-value.html">Read the method.</a></p>
<h2 style="margin-top:22px">Independent</h2><p>We compare, we never sell food. Some links may earn us a commission, which never changes a rating.</p>
<h2 style="margin-top:22px">Photos</h2><p>Pack photos are real photos of each pack from <a href="https://world.openfoodfacts.org" rel="noopener" target="_blank">Open Food Facts</a>, taken by its contributors and shared under a Creative Commons Attribution ShareAlike licence. We put them on a white square so they line up, and each product page links to the original. We only show a photo when it matches the exact pack. We don't copy shops' or brands' own photos.</p>
<p class="small" style="margin-top:10px">The picture at the top of the home page was made with an image generator. Every other photo is a real photograph.</p></article>
<aside class="side"><section class="card"><h2>Today</h2><p style="margin-top:8px">{N} pork sausages from {len(SHOPS)} shops: {e(", ".join(SHOPS))}.</p><p class="small" style="margin-top:10px">Not yet covered: Aldi, Lidl and Asda. Their websites didn't give us full prices and ingredient figures we could read reliably.</p><p style="margin-top:14px"><a class="btn" href="sausages.html">See all {N} ranked</a></p></section>
{f'<section class="card"><h2>Aisle photos</h2><p class="small" style="margin-top:6px">Real photographs from Unsplash, used under the Unsplash License.</p>{credits_list}</section>' if AIMG else ""}</aside></div>''', cur="about.html")
MAIL = os.environ.get("MAIL") == "1"
page("contact.html", "Contact PantryRank", "Spotted a wrong price or pack detail? Tell us and we'll check it.",
     f'''{crumbs("", ("", "Contact"))}<h1>Contact</h1><p class="lede">Spotted a wrong price, pack size or percentage? We want to know. The pack always wins over a shop's web page.</p>
<div class="grid2 even"><section class="card"><h2>Send us a message</h2>
<form id="f-contact" class="kvform" novalidate>
<label>What is it about?<select name="topic"><option value="wrong-price">A wrong price or pack detail</option><option value="photo">A wrong or missing photo</option><option value="product">A product to add</option><option value="account">My account</option><option value="press">Press or partnerships</option><option value="other">Something else</option></select></label>
<label>Product or page (optional)<input type="text" name="product" maxlength="200" autocomplete="off"></label>
<label>Your message<textarea name="message" rows="6" maxlength="4000" required></textarea></label>
<label>Your name (optional)<input type="text" name="name" maxlength="100" autocomplete="name"></label>
<label>Your email (optional, only if you'd like a reply)<input type="email" name="email" maxlength="254" autocomplete="email"></label>
<label class="hp" aria-hidden="true">Leave this empty<input type="text" name="website" tabindex="-1" autocomplete="off"></label>
<button class="btn" type="submit" style="margin-top:6px">Send message</button><p class="small" id="m-contact" role="status"></p></form>
<div id="contact-done" hidden><p><b>Thanks, that's sent.</b></p><p class="small" style="margin-top:6px">We read every message. If you left an email address we may use it to reply about this message only, as set out in our <a href="privacy.html">privacy notice</a>.</p></div>
</section>
<section class="card prose"><h2>What helps us check</h2><ul><li>The product name and the shop.</li><li>What the pack or the shop's page says: price, pack size or pork %.</li><li>The date you saw it.</li></ul>
<p class="small" style="margin-top:12px">Please don't send passwords or payment details.</p></section></div>''')
page("terms.html", "Terms of use | PantryRank", "Terms of use for PantryRank.",
     f'''{crumbs("", ("", "Terms"))}<h1>Terms of use</h1><div class="withside"><article class="card prose">
<h2>Information only</h2><p>Prices, pack sizes and ingredient percentages come from shops' websites and product labels on the dates shown. They can change at any time. Always check the pack and the shop before you buy.</p>
<h2 style="margin-top:16px">Grades</h2><p>Grades are our calculation of value for money on the main ingredient. They aren't a judgement of taste, quality, safety, welfare or health.</p>
<h2 style="margin-top:16px">Links</h2><p>Links to shops may be affiliate links. We're not responsible for other websites.</p>
<h2 style="margin-top:16px">Accounts</h2><p>An account is free. Keep your password private. You can delete your account and diary at any time from your account page. We may close an account that is used to attack or overload the site.</p>
<h2 style="margin-top:16px">Using the site</h2><p>You're welcome to use PantryRank for your own shopping and to share links to it. Please don't copy the site wholesale, overload it, or try to get into other people's accounts. If you quote our figures, please link back to us.</p>
<h2 style="margin-top:16px">Photos and data</h2><p>Pack photos come from Open Food Facts contributors under a Creative Commons Attribution ShareAlike licence, and aisle photos come from Unsplash. Each is credited on the page where it appears. Pack data comes from shops' websites and labels.</p>
<h2 style="margin-top:16px">Trade marks</h2><p>Product and shop names belong to their owners. We use them only to identify products. We're not linked to or endorsed by any shop or brand.</p>
<h2 style="margin-top:16px">Our responsibility</h2><p>We take care to get the figures right and we correct mistakes when we find them, but we can't promise the site is always accurate, up to date or available. We're not responsible for losses that come from relying on it, such as paying more than a price shown here. Nothing in these terms limits anything the law doesn't allow us to limit, including your statutory rights as a consumer.</p>
<h2 style="margin-top:16px">Changes and law</h2><p>We may update these terms, and the date below will change when we do. They are governed by the law of England and Wales.</p>
<h2 style="margin-top:16px">Contact</h2><p>Use the <a href="contact.html">contact form</a>.</p></article>
<aside class="side"><section class="card"><h2>In short</h2><ul class="short"><li>Prices and labels change. Check before you buy.</li><li>Grades are about value for money only.</li><li>We're independent of every shop and brand.</li></ul><p class="small" style="margin-top:12px">Last updated 14 December 2026.</p></section></aside></div>''')
EMAIL_LINE = ("Password-reset emails are sent through Postmark, an email delivery service. We don't send marketing emails yet." if MAIL else "We don't send any emails yet.")
LIVE_PRIV = (f"""<h2 style="margin-top:16px">Who runs this site</h2><p>PantryRank is run by an individual in the UK. For anything about your data, use the <a href="contact.html?topic=account">contact form</a>.</p>
<h2 style="margin-top:16px">What we keep</h2>
<p><b>If you create an account:</b> your email, a scrambled copy of your password, your choices and the diary entries you add. Keeping your diary is the reason for the account, so you agree to it when you sign up. Personal suggestions and emails are separate choices, off unless you tick them. {EMAIL_LINE}</p>
<p><b>If you send us a message:</b> what you write, plus your name and email if you give them. We use it to check what you've told us and to reply. We delete messages 12 months after we've dealt with them.</p>
<p><b>Server logs:</b> our hosting provider, Railway, keeps standard logs of requests, including IP addresses, for security and fixing faults. Our servers are in the EU.</p>
<p>We don't use analytics, advertising or tracking tools, and we don't sell or share your data.</p>
<h2 style="margin-top:16px" id="cookies">Cookies</h2>
<table class="ck-table"><thead><tr><th>Name</th><th>What it does</th><th>Lasts</th></tr></thead><tbody>
<tr><td><code>pr_s</code></td><td>Keeps you signed in. Only set if you sign in or create an account. Essential, so it needs no consent.</td><td>60 days, or until you sign out</td></tr></tbody></table>
<p class="small" style="margin-top:8px">Your browser also stores your diary and the "OK" on the cookie notice in its own local storage when you use them. They never leave your device.</p>
<h2 style="margin-top:16px">Your rights</h2><p>You can download everything we hold about you, or delete your account and diary straight away, from your <a href="account.html">account page</a>. You can also ask us to correct or delete a message you sent. If you're unhappy with how we've handled your data, you can complain to the Information Commissioner's Office (<a href="https://ico.org.uk" rel="noopener">ico.org.uk</a>).</p>
<h2 style="margin-top:16px">Without an account</h2><p>The food diary is saved only in your own browser. We don't receive it.</p>""" if LIVE else
"""<h2 style="margin-top:16px">Right now</h2><p>This site doesn't use cookies or tracking. The food diary is saved only in your own browser, on your own device. We don't receive it.</p><span id="cookies"></span>""")
page("privacy.html", "Privacy | PantryRank", "How PantryRank handles your data.",
     f'''{crumbs("", ("", "Privacy"))}<h1>Privacy</h1><div class="withside"><article class="card prose">
{LIVE_PRIV}
{"" if LIVE else '<h2 style="margin-top:16px">When accounts launch</h2><ul><li>Keeping your diary on our servers will be its own switch, explained before you turn it on.</li><li>Personal suggestions will be a separate switch, off by default.</li><li>Offers and news by email will be a separate switch, off by default.</li><li>You will be able to download or delete your data at any time.</li></ul>'}</article>
<aside class="side"><section class="card"><h2>In short</h2><ul class="short">{"<li>An account keeps your email, password (scrambled), choices and diary.</li><li>One essential cookie keeps you signed in. No tracking or ads.</li><li>Messages you send us are deleted 12 months after we deal with them.</li><li>Download or delete everything from your account page.</li>" if LIVE else "<li>No cookies or tracking.</li><li>Your diary stays in your browser.</li>"}</ul><p class="small" style="margin-top:12px">Last updated 14 December 2026.</p></section></aside></div>''')
FORGOT = ('''<details class="forgot"><summary>Forgotten your password?</summary><form id="f-forgot" class="kvform"><label>Email<input type="email" name="email" autocomplete="email" required></label>
<button class="btn ghost" type="submit">Email me a reset link</button><p class="small" id="m-forgot" role="status"></p></form></details>''' if MAIL else
 '''<p class="small" style="margin-top:10px">Forgotten your password? <a href="contact.html?topic=account">Send us a message</a> and we'll help.</p>''')
if LIVE:
    page("account.html", "Your account | PantryRank", "Create a free PantryRank account or sign in.",
     f'''{crumbs("", ("", "Account"))}<h1 id="acc-h">Your free account</h1>
<div id="acc-out" class="grid2">
<section class="card"><h2>Create an account</h2><p class="small m-only">Already have an account? <a href="#signin">Sign in</a></p>
<form id="f-signup" class="kvform"><label>Email<input type="email" name="email" autocomplete="email" required></label>
<label>Password (10 characters or more)<span class="reveal-wrap"><input type="password" name="password" autocomplete="new-password" minlength="10" maxlength="200" required><button type="button" class="reveal" aria-label="Show password">Show</button></span></label>
<label class="sw"><span><b>Keep my food diary in my account</b><br><span class="small">Needed for an account. You can delete it all at any time.</span></span><input type="checkbox" name="diary" required></label>
<label class="sw"><span><b>Personal suggestions</b><br><span class="small">Swap ideas based on your diary.</span></span><input type="checkbox" name="suggestions"></label>
<label class="sw"><span><b>Offers and news by email</b><br><span class="small">Off unless you turn it on. We don't send marketing emails yet.</span></span><input type="checkbox" name="marketing"></label>
<button class="btn" type="submit" style="margin-top:12px">Create free account</button><p class="small" id="m-signup" role="status"></p></form>
<p class="small" style="margin-top:10px">By creating an account you agree to the <a href="terms.html">terms</a>. See how we use your data in our <a href="privacy.html">privacy notice</a>.</p></section>
<section class="card" id="signin"><h2>Sign in</h2>
<form id="f-login" class="kvform"><label>Email<input type="email" name="email" autocomplete="email" required></label>
<label>Password<span class="reveal-wrap"><input type="password" name="password" autocomplete="current-password" required><button type="button" class="reveal" aria-label="Show password">Show</button></span></label>
<button class="btn" type="submit" style="margin-top:12px">Sign in</button><p class="small" id="m-login" role="status"></p></form>
{FORGOT}</section></div>
<div id="acc-in" hidden class="grid2">
<section class="card"><h2>Signed in as <span id="acc-email"></span></h2>
<label class="sw"><span><b>Food diary in my account</b><br><span class="small">On while you have an account.</span></span><input type="checkbox" checked disabled></label>
<label class="sw"><span><b>Personal suggestions</b></span><input type="checkbox" id="p-sug"></label>
<label class="sw"><span><b>Offers and news by email</b></span><input type="checkbox" id="p-mkt"></label>
<p style="margin-top:14px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="diary.html">Open my diary</a><button class="btn ghost" id="b-export" type="button">Download my data</button><button class="btn ghost" id="b-logout" type="button">Sign out</button></p></section>
<section class="card"><h2>Delete my account</h2><p class="small">This deletes your account and your whole diary straight away. It can't be undone.</p>
<form id="f-delete" class="kvform"><label>Type your password to confirm<input type="password" name="password" autocomplete="current-password" required></label>
<button class="btn" style="background:var(--e);margin-top:12px" type="submit">Delete account and diary</button><p class="small" id="m-delete" role="status"></p></form></section></div>''')
else:
    page("account.html", "Free account | PantryRank", "Free PantryRank accounts are coming.",
     f'''{crumbs("", ("", "Account"))}<h1>Free accounts are coming</h1><p class="lede">Accounts will let you keep your food diary across devices and save comparisons.</p>
<section class="card"><p>Until then, the <a href="diary.html">food diary</a> works now and stays in this browser. The <a href="sausages.html">rankings</a> and <a href="compare.html">compare</a> need no account.</p></section>''')

if LIVE and MAIL:
    page("reset.html", "Choose a new password | PantryRank", "Choose a new PantryRank password.",
         '''<h1>Choose a new password</h1><section class="card" style="max-width:520px"><form id="f-reset" class="kvform">
<label>New password (10 characters or more)<span class="reveal-wrap"><input type="password" name="password" autocomplete="new-password" minlength="10" maxlength="200" required><button type="button" class="reveal" aria-label="Show password">Show</button></span></label>
<button class="btn" type="submit">Save new password</button></form><p class="small" id="m-reset" role="status"></p></section>''', noindex=True)
    PAGES.remove("reset.html")
if LIVE:
    page("admin.html", "Admin | PantryRank", "Admin.", '''<h1>Admin</h1>
<section class="card" id="a-login" style="max-width:520px"><form id="a-form" class="kvform"><label>Admin key<input type="password" id="a-key" autocomplete="off" required></label><button class="btn" type="submit">Open</button><p class="small err" id="a-err" role="status"></p></form></section>
<div id="a-main" hidden><section class="card"><h2>Overview</h2><div id="a-sum"></div></section><section class="card"><h2>Messages</h2><div id="a-msgs"></div></section></div>
<script>
(function(){
var key="",$=function(s){return document.querySelector(s)};
var esc=function(s){return String(s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]})};
function get(path,opt){opt=opt||{};opt.headers={"X-Admin-Key":key};return fetch(path,opt).then(function(r){if(!r.ok)throw new Error(r.status==404?"Admin isn't switched on.":"That key isn't right.");return r.json()})}
function load(){Promise.all([get("/api/admin/summary"),get("/api/admin/messages")]).then(function(v){
var s=v[0],m=v[1].messages;$("#a-login").hidden=true;$("#a-main").hidden=false;
$("#a-sum").innerHTML="<dl class='kv'><dt>Accounts</dt><dd>"+s.users+"</dd><dt>Diary entries</dt><dd>"+s.diary_entries+"</dd><dt>Products</dt><dd>"+s.products+"</dd><dt>With a pack photo</dt><dd>"+s.with_photo+" of "+(s.by_aisle.sausages||0)+" sausages"+"</dd><dt>Email (Postmark)</dt><dd>"+(s.mail_on?"on":"off")+"</dd><dt>Prices over 21 days old</dt><dd>"+(s.stale.length?esc(s.stale.join(", ")):"none")+"</dd><dt>Last engine run</dt><dd>"+(s.runs[0]?esc(s.runs[0].started_at)+" (ok "+s.runs[0].ok+", held "+s.runs[0].held+", failed "+s.runs[0].failed+", blocked "+s.runs[0].blocked+")":"none yet")+"</dd></dl>"+(s.no_photo.length?"<p class='small' style='margin-top:10px'>No photo yet: "+esc(s.no_photo.join(", "))+"</p>":"");
$("#a-msgs").innerHTML=m.length?m.map(function(x){return "<article class='card' style='margin-top:10px"+(x.handled?";opacity:.55":"")+"'><p class='small'>"+esc(x.created_at)+" · "+esc(x.topic)+(x.product?" · "+esc(x.product):"")+"</p><p style='white-space:pre-wrap;margin-top:6px'>"+esc(x.body)+"</p><p class='small' style='margin-top:6px'>"+esc(x.name||"No name")+" · "+(x.email?"<a href='mailto:"+esc(x.email)+"'>"+esc(x.email)+"</a>":"no email")+"</p>"+(x.handled?"":"<button class='btn ghost' data-h='"+x.id+"' style='margin-top:8px'>Mark as dealt with</button>")+"</article>"}).join(""):"<p class='small'>No messages yet.</p>";
}).catch(function(e){$("#a-err").textContent=e.message})}
$("#a-form").addEventListener("submit",function(e){e.preventDefault();key=$("#a-key").value;load()});
document.addEventListener("click",function(e){var b=e.target.closest("[data-h]");if(!b)return;get("/api/admin/messages/"+b.dataset.h+"/handled",{method:"POST"}).then(load)});
})();
</script>''', noindex=True)
    PAGES.remove("admin.html")

# ---- 404, robots, sitemap
R404 = "/" if LIVE else ""  # the live app serves 404.html at any depth, so its links must start at the site root
page("404.html", "Page not found | PantryRank", "Page not found.",
     f'<h1>We couldn\'t find that page</h1><section class="card"><p><a href="{R404}index.html">Go to the home page</a> or <a href="{R404}sausages.html">see the sausage rankings</a>.</p></section>', r=R404)
PAGES.remove("404.html")
open(os.path.join(DIST, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /admin\nSitemap: {SITE_URL}/sitemap.xml\n")
open(os.path.join(DIST, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE_URL}/{p.replace('index.html', '')}</loc><lastmod>{LATEST}</lastmod></url>\n" for p in sorted(PAGES)) + "</urlset>\n")
print(f"Built {len(PAGES)} pages into dist/ ({N} products, bands A-E: " +
      ", ".join(f"{c}={sum(1 for x in items if x['grade']==c)}" for c, *_ in BANDS) + ")")
