"""PantryRank price engine.

Runs once a day (Railway cron). For each product it:
  1. checks the shop's robots.txt allows the page, and waits politely between requests,
  2. fetches the shop's own product page with an honest user agent,
  3. reads the regular shelf price, pack size, ingredient % and any offer,
  4. sanity-checks the numbers against the last published values,
  5. publishes them, or holds a surprising change until a second run sees the same thing,
  6. logs every published change (price, pack size, ingredient %) for the changes feeds.
It never tries to get round blocks, logins or bot checks. A blocked page keeps its last published figures and date.
Run: python -m pantryrank.engine            (all products)
     python -m pantryrank.engine --dry-run  (fetch and parse only, write nothing)
"""
import os, re, sys, json, time, html as H, random, urllib.parse, urllib.robotparser, datetime as dt
import httpx
from . import db as D, aisles as A

SITE_URL = os.environ.get("SITE_URL", "https://example.com")
UA = f"PantryRankBot/1.0 (+{SITE_URL}/about.html; price checks once a day)"
DELAY = float(os.environ.get("ENGINE_DELAY", "4"))  # seconds between requests to the same shop
TIMEOUT = 15
# Shops that answered our honest daily check with a block or a stall are not asked again.
# Their products are kept up to date by hand-checked files in data/updates/ (see README).
AUTO_SHOPS = {s.strip() for s in os.environ.get("AUTO_SHOPS", "Iceland").split(",") if s.strip()}
BIG_PRICE_MOVE = 0.35  # a price move bigger than this is held for a second look
LIMITS = {"price": (0.3, 25.0), "pack_g": (100, 2500), "pct": (42, 100)}  # pork sausages must be at least 42% pork

BLOCK_HINTS = re.compile(r"access denied|are you a robot|captcha|request unsuccessful|incapsula|pardon our interruption|unusual traffic|bot detection", re.I)
GONE_HINTS = re.compile(r"(?:product|item)(?:'s| is)? (?:currently )?out of stock|currently out of stock|sorry, this (?:item|product) is not available|no longer available|currently unavailable", re.I)
# Product pages often list other products lower down. Prices, "was" prices and offers are read only above these markers.
TAIL = re.compile(r"you might also like|customers also bought|related products|similar products|rest of shelf|frequently bought|recently viewed|more from", re.I)


def text_of(html):
    html = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", html)
    t = re.sub(r"(?s)<[^>]+>", " ", html)
    return re.sub(r"\s+", " ", H.unescape(t))


def ld_products(html):
    out = []
    for m in re.finditer(r'(?is)<script[^>]+application/ld\+json[^>]*>(.*?)</script>', html):
        try:
            data = json.loads(m.group(1).strip())
        except Exception:
            continue
        stack = [data]
        while stack:
            x = stack.pop()
            if isinstance(x, list):
                stack.extend(x)
            elif isinstance(x, dict):
                t = x.get("@type")
                if t == "Product" or (isinstance(t, list) and "Product" in t):
                    out.append(x)
                stack.extend(v for v in x.values() if isinstance(v, (dict, list)))
    return out


def money(s):
    try:
        return round(float(str(s).replace(",", "")), 2)
    except Exception:
        return None


def parse(html, prev):
    """Return (fields, notes). fields may hold price, pack_g, pct, offer, in_stock. Missing = not found."""
    notes, f = [], {}
    txt = text_of(html)
    cut = TAIL.search(txt)
    main = txt[:cut.start()] if cut else txt
    # ---- pack size: label lines first, then the page title
    m = re.search(r"(?:Pack size|Net (?:Contents|weight)|Net Weight)\s*:?\s*(\d{2,4})\s*g\b", txt, re.I)
    if not m:
        title = re.search(r"(?is)<title[^>]*>(.*?)</title>", html)
        m = re.search(r"\b(\d{3,4})\s?g\b", H.unescape(title.group(1)) if title else "", re.I)
        if not m:
            m = re.search(r"\b(\d{3,4})\s?g\b(?=[^%]{0,40}£)", txt[:6000], re.I)
    if m:
        f["pack_g"] = int(m.group(1))
    pack = f.get("pack_g") or prev.get("pack_g")
    # ---- ingredient %: the first "Pork (72%)" style figure on the page
    m = re.search(r"(?:British|Irish|Outdoor Bred|Free Range|RSPCA Assured|,|\s)*\bPork\s*\(\s*(\d{2,3}(?:\.\d)?)\s*%\s*\)", txt, re.I) \
        or re.search(r"\bPork\s+(\d{2,3}(?:\.\d)?)\s*%", txt, re.I) or re.search(r"\b(\d{2,3})\s*%\s*(?:British\s+)?pork\b", txt, re.I)
    if m:
        f["pct"] = float(m.group(1))
    # ---- prices: shelf prices that agree with a unit price shown on the page
    units = [money(u) for u in re.findall(r"£\s?(\d+\.\d{2})\s*(?:/|per)\s*(?:1\s*)?(?:kg|kilo(?:gram)?)\b", main, re.I)]
    per100 = [round(money(u) * 10, 2) for u in re.findall(r"£\s?(\d+\.\d{2})\s*(?:/|per)\s*100\s*g\b", main, re.I)]
    units = [u for u in units + per100 if u]
    cands = {money(p) for p in re.findall(r"£\s?(\d+\.\d{2})", main)}
    for prod in ld_products(html):
        offers = prod.get("offers") or []
        for o in offers if isinstance(offers, list) else [offers]:
            if isinstance(o, dict) and o.get("price") is not None:
                cands.add(money(o["price"]))
    cands.discard(None)
    consistent = sorted({p for p in cands if pack and any(abs(p / (pack / 1000) - u) <= max(0.02 * u, 0.02) for u in units)})
    # A "was" price counts only when a current price for this pack sits just before it and is lower.
    was = []
    for m in re.finditer(r"\bwas\s*£\s?(\d+(?:\.\d{2})?)", main, re.I):
        w = money(m.group(1))
        near = [money(x) for x in re.findall(r"£\s?(\d+(?:\.\d{2})?)", main[max(0, m.start() - 120):m.start()])]
        if w and any(x and x in consistent and x < w <= 3 * x for x in near):
            was.append(w)
    regular = None
    if was:
        regular = max(was)
        notes.append("regular price from 'was' price")
    elif consistent:
        regular = max(consistent)
    elif len(cands) == 1:
        regular = next(iter(cands))
        notes.append("single price on page, no unit price to cross-check")
    if regular:
        f["price"] = regular
    # ---- offers (shown, never used for grades)
    offer = ""
    m = re.search(r"(?:Clubcard|Nectar|More Card) Price\s*:?\s*£\s?\d+(?:\.\d{2})?|(?:Buy )?any \d+ for £\s?\d+(?:\.\d{2})?|Now £\s?\d+(?:\.\d{2})?,? was £\s?\d+(?:\.\d{2})?", main, re.I)
    if m:
        offer = m.group(0).strip()
    elif regular and consistent and min(consistent) < regular:
        offer = f"Offer price £{min(consistent):.2f}"
    f["offer"] = offer
    f["in_stock"] = 0 if GONE_HINTS.search(main) else 1
    return f, notes


class Robots:
    def __init__(self, client):
        self.c, self.cache = client, {}

    def allowed(self, url):
        host = urllib.parse.urlsplit(url)
        base = f"{host.scheme}://{host.netloc}"
        if base not in self.cache:
            rp = urllib.robotparser.RobotFileParser()
            try:
                r = self.c.get(base + "/robots.txt")
                if r.status_code == 200:
                    rp.parse(r.text.splitlines())
                elif r.status_code >= 500:
                    rp.disallow_all = True
                else:
                    rp.parse([])
            except Exception:
                rp.disallow_all = True
            self.cache[base] = rp
        rp = self.cache[base]
        return rp.can_fetch(UA, url), (rp.crawl_delay(UA) or 0)


def last(db, pid, ok_only=True):
    return db.one(f"""SELECT * FROM snapshots WHERE product_id=%s {"AND status='ok'" if ok_only else ""}
                      ORDER BY checked_at DESC, id DESC LIMIT 1""", (pid,))


def decide(prev_ok, prev_any, new):
    """Return (status, reasons). 'ok' publishes; 'held' waits for a matching second read."""
    reasons = []
    for k, (lo, hi) in LIMITS.items():
        v = new.get(k)
        if v is None:
            return "failed", [f"could not read {k}"]
        if not lo <= v <= hi:
            return "failed", [f"{k}={v} outside {lo}-{hi}"]
    surprising = []
    if prev_ok:
        if new["pack_g"] != prev_ok["pack_g"]:
            surprising.append("pack size changed")
        if abs(new["pct"] - prev_ok["pct"]) > 0.05:
            surprising.append("ingredient % changed")
        if prev_ok["price"] and abs(new["price"] - prev_ok["price"]) / prev_ok["price"] > BIG_PRICE_MOVE:
            surprising.append("big price move")
    if not surprising:
        return "ok", reasons
    confirmed = prev_any and prev_any["status"] == "held" and prev_any["pack_g"] == new["pack_g"] \
        and abs((prev_any["pct"] or 0) - new["pct"]) < 0.05 and abs((prev_any["price"] or 0) - new["price"]) < 0.005
    return ("ok", surprising + ["confirmed by a second read"]) if confirmed else ("held", surprising)


def import_updates(db, dry=False):
    """Hand-checked figures from data/updates/*.json, each a list of
    {"id", "checked" (YYYY-MM-DD), "price", "packG", "pork", "offer", "note"}. Same sanity rules as the engine."""
    folder = os.path.join(os.path.dirname(__file__), "..", "data", "updates")
    n = 0
    if not os.path.isdir(folder):
        return 0
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith(".json"):
            continue
        try:
            with open(os.path.join(folder, fn)) as fh:
                rows = json.load(fh)
        except Exception as ex:
            print("update file unreadable", fn, repr(ex)); continue
        for x in rows:
            try:
                when = dt.date.fromisoformat(str(x["checked"])).isoformat() + "T12:00:00+00:00"
                x["price"], x["packG"], x["pork"] = float(x["price"]), int(x["packG"]), float(x["pct"] if "pct" in x else x["pork"])
            except Exception as ex:
                print("update line rejected", fn, x.get("id") if isinstance(x, dict) else x, repr(ex)); continue
            if not db.one("SELECT id FROM products WHERE id=%s", (x["id"],)):
                print("update skipped, unknown product", x["id"]); continue
            if db.one("SELECT id FROM snapshots WHERE product_id=%s AND checked_at=%s AND source='manual'", (x["id"], when)):
                continue
            new = {"price": x["price"], "pack_g": x["packG"], "pct": x["pork"]}
            row = db.one("SELECT aisle FROM products WHERE id=%s", (x["id"],))
            limits = dict(LIMITS, pct=A.AISLES.get(row["aisle"], {}).get("limits", LIMITS["pct"]))
            bad = [k for k, (lo, hi) in limits.items() if not lo <= new[k] <= hi]
            if bad:
                print("update rejected", x["id"], bad); continue
            prev = last(db, x["id"])
            if not dry:
                db.q("""INSERT INTO snapshots(product_id,checked_at,price,pack_g,pct,offer,in_stock,source,status,note)
                        VALUES(%s,%s,%s,%s,%s,%s,%s,'manual','ok',%s)""",
                     (x["id"], when, new["price"], new["pack_g"], new["pct"], x.get("offer", ""), 0 if x.get("out_of_stock") else 1, x.get("note", "")))
                if prev and prev["checked_at"] < when:
                    for k in ("price", "pack_g", "pct"):
                        if prev[k] is not None and abs(float(prev[k]) - float(new[k])) > 0.004:
                            db.q("INSERT INTO changes(product_id,field,old_value,new_value,seen_at) VALUES(%s,%s,%s,%s,%s)",
                                 (x["id"], k, str(prev[k]), str(new[k]), when))
            n += 1
    print(f"imported {n} hand-checked update(s)", flush=True)
    return n


def run(dry=False, only=None):
    db = D.DB()
    D.migrate(db)
    D.seed_all(db)
    started = D.now()
    imported = import_updates(db, dry)
    run_id = None
    if not dry:
        run_id = db.insert("INSERT INTO runs(started_at) VALUES(%s)", (started,))
    tally = {"ok": 0, "held": 0, "failed": 0, "blocked": 0}
    detail = []
    products = db.q("SELECT * FROM products WHERE active=1 ORDER BY shop, id")
    if only:
        products = [p for p in products if p["id"] in only]
    try:
        _fetch_all(db, products, tally, detail, dry)
    finally:
        if not dry:
            db.q("UPDATE runs SET finished_at=%s, ok=%s, held=%s, failed=%s, blocked=%s, detail=%s WHERE id=%s",
                 (D.now(), tally["ok"], tally["held"], tally["failed"], tally["blocked"],
                  (f"imported {imported} hand-checked; manual-only {tally.get('manual', 0)}\n" + "\n".join(detail))[:20000], run_id))
    print("SUMMARY", json.dumps(tally), flush=True)
    for d in detail:
        if ": ok" not in d:
            print("  ", d, flush=True)
    db.close()
    return tally


def _fetch_all(db, products, tally, detail, dry):
    last_hit = {}
    with httpx.Client(headers={"User-Agent": UA, "Accept": "text/html,application/xhtml+xml", "Accept-Language": "en-GB"},
                      timeout=TIMEOUT, follow_redirects=True) as c:
        robots = Robots(c)
        for p in products:
            if p["shop"] not in AUTO_SHOPS or p.get("aisle", "sausages") != "sausages":  # the page reader only knows pork sausages
                tally["manual"] = tally.get("manual", 0) + 1
                continue
            host = urllib.parse.urlsplit(p["url"]).netloc
            ok, cd = robots.allowed(p["url"])
            if not ok:
                tally["blocked"] += 1
                detail.append(f"{p['id']}: robots.txt disallows")
                continue
            wait = max(DELAY, cd) - (time.time() - last_hit.get(host, 0))
            if wait > 0:
                time.sleep(wait + random.uniform(0, 1))
            last_hit[host] = time.time()
            try:
                r = c.get(p["url"])
                body = r.text
            except Exception as e:
                tally["failed"] += 1
                detail.append(f"{p['id']}: fetch error {type(e).__name__}")
                continue
            if r.status_code in (202, 401, 403, 429, 503) or (r.status_code == 200 and BLOCK_HINTS.search(body[:5000]) and "£" not in body):
                tally["blocked"] += 1
                detail.append(f"{p['id']}: blocked by shop (HTTP {r.status_code})")
                continue
            if r.status_code != 200:
                tally["failed"] += 1
                detail.append(f"{p['id']}: HTTP {r.status_code}")
                continue
            prev_ok, prev_any = last(db, p["id"]), last(db, p["id"], ok_only=False)
            f, notes = parse(body, prev_ok or {})
            new = {"price": f.get("price"), "pack_g": f.get("pack_g") or (prev_ok or {}).get("pack_g"), "pct": f.get("pct"),
                   "offer": f.get("offer", ""), "in_stock": f.get("in_stock", 1)}
            status, why = decide(prev_ok, prev_any, new)
            tally[status] += 1
            line = f"{p['id']}: {status} price={new['price']} pack={new['pack_g']} pct={new['pct']} {'; '.join(why + notes)}"
            detail.append(line)
            print(line, flush=True)
            if dry or status == "failed":
                continue
            db.q("""INSERT INTO snapshots(product_id,checked_at,price,pack_g,pct,offer,in_stock,source,status,note)
                    VALUES(%s,%s,%s,%s,%s,%s,%s,'engine',%s,%s)""",
                 (p["id"], D.now(), new["price"], new["pack_g"], new["pct"], new["offer"], new["in_stock"], status, "; ".join(why)))
            if status == "ok" and prev_ok:
                for k, label in (("price", "price"), ("pack_g", "pack_g"), ("pct", "pct")):
                    a, b = prev_ok[k], new[k]
                    if a is not None and b is not None and abs(float(a) - float(b)) > 0.004:
                        db.q("INSERT INTO changes(product_id,field,old_value,new_value,seen_at) VALUES(%s,%s,%s,%s,%s)",
                             (p["id"], label, str(a), str(b), D.now()))


if __name__ == "__main__":
    args = sys.argv[1:]
    only = [a for a in args if not a.startswith("--")]
    run(dry="--dry-run" in args, only=only or None)
