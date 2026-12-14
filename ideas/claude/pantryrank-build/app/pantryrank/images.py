"""Product and aisle photos.

Product photos come from Open Food Facts, an open database of food packs photographed by its contributors.
Their photos are shared under a Creative Commons Attribution ShareAlike licence, so every one we show
carries a credit and a link back to its Open Food Facts page. We never copy shop or brand photos.

Aisle photos are real photographs from Unsplash, used under the Unsplash License.

For each product we look for its Open Food Facts entry: a barcode pinned in data/images.json wins;
otherwise we search and only accept a pack whose brand, range words, flavour and pack size all agree
with ours. No match means no photo: a wrong photo is worse than none. Every decision is printed so a
person can check it and pin or block a barcode.

We follow Open Food Facts' rules for apps: a User-Agent that names us, and their published rate limits
(10 searches and 15 product reads a minute). Photos are kept in the database and served by our app.

Run: python -m pantryrank.images [--force] [product-id ...]
"""
import os, re, io, sys, json, time, hashlib
import httpx
from . import db as D

APP_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(APP_DIR, "data", "images.json")
SITE_URL = os.environ.get("SITE_URL", "https://example.com")
UA = f"PantryRank/1.0 ({SITE_URL}/about.html)"
OFF = "https://world.openfoodfacts.org"
SEARCH_GAP, READ_GAP, IMAGE_GAP = 6.5, 4.5, 1.0   # seconds; keeps us under OFF's 10 searches / 15 reads a minute
REFRESH_DAYS, RETRY_DAYS = 30, 7                 # re-check a photo monthly; retry a product with no match weekly
MIN_SCORE = 0.6
MATCHER = 4  # bump when the matching rules change: packs with no match are then looked at again straight away
FIELDS = "code,product_name,product_name_en,generic_name,brands,quantity,image_front_url,ingredients_text,ingredients_text_en"

STOP = {"the", "and", "of", "pork", "sausages", "sausage", "pack", "g", "x", "with", "sons"}
# Words that almost every UK pack carries, so a listing without them is still the same pack.
SOFT = {"british", "fresh", "english", "uk"}
# Words that make a different product. If one side has it and the other doesn't, it's not the same pack.
RANGE = ["jumbo", "finest", "taste the difference", "collection", "no 1", "essential", "ultimate", "premium", "thick", "naked",
         "free range", "organic", "the best", "extra special", "deluxe", "specially selected", "outdoor bred", "gold"]
FLAVOUR = ["lincolnshire", "cumberland", "chipolata", "cocktail", "skinless", "gluten free", "reduced fat", "lower fat", "lean",
           "caramelised", "onion", "apple", "chilli", "pepper", "herb", "honey", "sage", "leek", "toulouse", "chorizo", "garlic",
           "mustard", "maple", "bacon", "black pudding", "cheese", "tomato", "smoked", "spicy", "sweet", "jalapeno",
           "vegetarian", "vegan", "meat free", "plant", "chicken", "beef", "turkey", "lamb", "venison", "mini", "cooked", "hot dog",
           "frankfurter", "bratwurst", "kids"]


# What each aisle's listing must be called, the words that name the aisle (our name may carry them and theirs not), and the search text.
AISLE_MATCH = {
    "sausages": dict(noun=["sausage"], stop={"pork", "sausages", "sausage"}, query="pork sausages"),
    "jam": dict(noun=["jam", "conserve", "preserve", "spread"], stop={"strawberry", "jam"}, query="strawberry jam"),
    "cheese": dict(noun=["cheddar", "cheese"], stop={"cheddar", "cheese"}, query="cheddar cheese"),
    "cereal": dict(noun=[], stop={"cereal", "wholegrain"}, query="cereal"),
    "ready-meals": dict(noun=["lasagne", "lasagna"], stop={"beef", "lasagne", "lasagna"}, query="beef lasagne"),
}
EXTRA = ["reduced sugar", "no added sugar", "seedless", "extra jam", "conserve", "preserve", "extra mature", "mature", "mild", "medium",
         "vintage", "grated", "sliced", "seriously strong", "strong", "chocolate", "crunchy", "frosted", "multigrain", "porridge",
         "frozen", "slow cooked", "for 1", "for 2", "meal for 1", "meal for 2", "meal for 4", "family", "light", "bitesize", "minis",
         "bran flakes", "shredded wheat", "shreddies", "fair trade", "farmhouse", "west country", "cornish", "red leicester"]


# A listing called any of these is a different product, whatever else agrees.
NEVER = ["doughnut", "doughnuts", "yoghurt", "yogurt", "biscuit", "biscuits", "cake", "cakes", "tart", "tarts", "pastry", "sponge", "sandwich",
         "sandwiches", "roll", "rolls", "pizza", "pie", "pies", "muffin", "muffins", "cookie", "cookies", "sauce", "dressing", "flapjack",
         "bar", "bars", "drink", "ice cream", "dessert", "crisps", "pot", "pots", "tray bake", "scone", "scones", "toastie"]


def norm(s):
    s = (s or "").lower().replace("’", "'")
    s = re.sub(r"marks\s*(?:&|and)?\s*spencer|\bm\s*&\s*s\b|\bm\s+and\s+s\b", " m&s ", s)
    s = re.sub(r"no\.?\s*1\b", "no 1", s).replace("'", "")
    s = re.sub(r"\bx\s*(\d+)\b", r"\1", s)
    s = re.sub(r"\b(\d+)\s*(?:pk|pack)\b", r"\1", s)
    s = re.sub(r"[^a-z0-9&%]+", " ", s)
    return " " + re.sub(r"\s+", " ", s).strip() + " "


def has(text, phrase):
    return f" {phrase} " in text


def grams(q):
    """Total grams from a quantity like '454 g', '0.4kg', '8 x 56g'."""
    q = (q or "").lower().replace(",", ".")
    m = re.search(r"(\d+)\s*[x×]\s*(\d+(?:\.\d+)?)\s*(kg|g)\b", q)
    if m:
        v = int(m.group(1)) * float(m.group(2))
        return v * (1000 if m.group(3) == "kg" else 1)
    m = re.search(r"(\d+(?:\.\d+)?)\s*(kg|g)\b", q)
    if m:
        return float(m.group(1)) * (1000 if m.group(2) == "kg" else 1)
    return None


def pork_pct(ingredients):
    m = re.search(r"pork\s*(?:meat)?\s*\(?\s*(\d{2,3}(?:[.,]\d)?)\s*%", (ingredients or "").lower())
    return float(m.group(1).replace(",", ".")) if m else None


def score(p, c):
    """How well an Open Food Facts candidate c matches our product p. Returns (score or None if rejected, reasons)."""
    name = c.get("product_name_en") or c.get("product_name") or ""
    text = norm(f"{c.get('brands', '')} {name} {c.get('generic_name', '')}")
    cname = norm(name)
    ours = norm(f"{p['brand']} {p['name']}")
    why = []
    if not c.get("image_front_url"):
        return None, ["no front photo"]
    am = AISLE_MATCH[p.get("aisle", "sausages")]
    if am["noun"] and not any(has(cname, w) or w in cname for w in am["noun"]):
        return None, [f"not called a {am['noun'][0]}"]
    stop = STOP | am["stop"]
    brand = [t for t in norm(p["brand"]).split() if t not in stop]
    if not all(has(text, t) for t in brand):
        return None, [f"brand {p['brand']!r} not found"]
    for w in NEVER:
        if has(cname, w) and not has(ours, w):
            return None, [f"'{w}' only on theirs"]
    for w in RANGE + FLAVOUR + (EXTRA if p.get("aisle", "sausages") != "sausages" else []):
        if w in am["stop"] or any(w in x for x in am["stop"]):
            continue  # the aisle's own noun, which a listing may leave out
        a, b = has(ours, w), has(text, w)
        if a != b:
            return None, [f"'{w}' only on {'ours' if a else 'theirs'}"]
    g = grams(c.get("quantity"))
    if not g and p.get("aisle", "sausages") != "sausages":
        return None, ["no pack size on their listing"]  # outside sausages we only accept a listing whose weight we can check
    pack_ok = False
    if g:
        if abs(g - p["packG"]) / p["packG"] > 0.04:
            return None, [f"pack {g:g}g, ours {p['packG']}g"]
        pack_ok = True
    # When the pack weight agrees, a count in our name ("8") that their listing leaves out proves nothing either way.
    words = [t for t in norm(p["name"]).split() if t not in stop and t not in SOFT and t not in brand
             and not re.fullmatch(r"\d+(?:g|kg)", t) and not (pack_ok and t.isdigit())]
    if words:
        hit = sum((0.5 if t.isdigit() else 1) for t in words if has(text, t))
        frac = hit / sum((0.5 if t.isdigit() else 1) for t in words)
    else:
        frac = 1.0
    s = frac
    why.append(f"words {frac:.2f}")
    if pack_ok:
        s += 0.3; why.append("pack size agrees")
    else:
        why.append("no pack size")
    pct = pork_pct(c.get("ingredients_text_en") or c.get("ingredients_text")) if p.get("aisle", "sausages") == "sausages" else None
    if pct is not None and p.get("pork"):
        if abs(pct - float(p["pork"])) <= 1.5:
            s += 0.2; why.append("pork % agrees")
        else:
            s -= 0.3; why.append(f"pork {pct:g}% vs ours {p['pork']}%")
    return round(s, 2), why


class OFFClient:
    def __init__(self, client):
        self.c, self.t = client, {"search": 0.0, "read": 0.0, "image": 0.0}

    def _wait(self, kind, gap):
        w = gap - (time.time() - self.t[kind])
        if w > 0:
            time.sleep(w)
        self.t[kind] = time.time()

    def search(self, terms):
        """Open Food Facts' classic search; when it's busy (it often answers 503), their newer search service."""
        self._wait("search", SEARCH_GAP)
        try:
            r = self.c.get(f"{OFF}/cgi/search.pl", params={
                "search_terms": terms, "search_simple": 1, "action": "process", "json": 1, "page_size": 50, "fields": FIELDS,
                "tagtype_0": "countries", "tag_contains_0": "contains", "tag_0": "united-kingdom"})
            r.raise_for_status()
            return [flat(c) for c in r.json().get("products", [])]
        except (httpx.HTTPStatusError, httpx.TransportError, ValueError):
            self._wait("search", SEARCH_GAP)
            r = self.c.get("https://search.openfoodfacts.org/search", params={
                "q": terms, "page_size": 50, "langs": "en", "fields": FIELDS})
            r.raise_for_status()
            return [flat(c) for c in r.json().get("hits", [])]

    def product(self, code):
        self._wait("read", READ_GAP)
        r = self.c.get(f"{OFF}/api/v2/product/{code}", params={"fields": FIELDS})
        r.raise_for_status()
        j = r.json()
        return flat(j["product"]) if j.get("status") == 1 and j.get("product") else None

    def image(self, url):
        self._wait("image", IMAGE_GAP)
        r = self.c.get(url)
        r.raise_for_status()
        return r.content


def flat(c):
    """Field values as plain strings, whichever search service answered."""
    out = {}
    for k, v in (c or {}).items():
        if isinstance(v, dict):
            v = v.get("en") or v.get("main") or next(iter(v.values()), "")
        if isinstance(v, list):
            v = ", ".join(str(x) for x in v)
        out[k] = "" if v is None else (v if isinstance(v, str) else str(v))
    return out


def square_jpeg(raw, size=480):
    """Pack photo centred on a white square, so thumbnails line up. Never upscaled."""
    from PIL import Image
    im = Image.open(io.BytesIO(raw))
    im.load()
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, "white")
        bg.paste(im, mask=im.split()[-1])
        im = bg
    else:
        im = im.convert("RGB")
    im.thumbnail((size, size))
    side = max(im.size)
    out = Image.new("RGB", (side, side), "white")
    out.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
    buf = io.BytesIO()
    out.save(buf, "JPEG", quality=86, progressive=True)
    return buf.getvalue(), side, side


def wide_jpeg(raw, width=1200):
    from PIL import Image
    im = Image.open(io.BytesIO(raw)).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=82, progressive=True)
    return buf.getvalue(), im.width, im.height


def save(db, key, **kw):
    kw.setdefault("data", None)
    kw["detail"] = kw.get("detail") or ""
    data = kw["data"]
    kw["sha"] = hashlib.sha256(data).hexdigest()[:10] if data else ""
    kw["tried_at"] = D.now()
    cols = ["key", "status", "data", "mime", "width", "height", "source", "source_url", "credit", "licence", "code", "detail", "sha", "tried_at", "fetched_at"]
    vals = [key] + [kw.get(c) for c in cols[1:]]
    if data is None:  # a miss never wipes a photo we already have
        old = db.one("SELECT key, data FROM images WHERE key=%s", (key,))
        if old and old["data"]:
            db.q("UPDATE images SET tried_at=%s, detail=%s WHERE key=%s", (kw["tried_at"], kw.get("detail") or "", key))
            return
    db.q("DELETE FROM images WHERE key=%s", (key,))
    db.q(f"INSERT INTO images({','.join(cols)}) VALUES({','.join(['%s'] * len(cols))})", vals)


def due(db, key, force):
    if force:
        return True
    r = db.one("SELECT status, tried_at, fetched_at, detail FROM images WHERE key=%s", (key,))
    if not r:
        return True
    if r["status"] in ("none", "ok") and key.startswith("p:") and not (r["detail"] or "").startswith(f"m{MATCHER}|"):
        return True  # judged under older matching rules
    import datetime as dt
    hours = (dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(r["tried_at"])).total_seconds() / 3600
    if r["status"] == "error":  # the other side was busy or down: try again at the next daily run
        return hours >= 0.5
    return hours >= 24 * (REFRESH_DAYS if r["status"] == "ok" else RETRY_DAYS)


def config():
    try:
        return json.load(open(CONFIG))
    except Exception:
        return {}


def aisle_photos(db, client, cfg, force=False, log=print):
    for slug, a in (cfg.get("aisles") or {}).items():
        key = f"a:{slug}"
        if not due(db, key, force):
            continue
        try:
            r = client.get(f"https://unsplash.com/photos/{a['unsplash']}/download", params={"force": "true"}, follow_redirects=False)
            loc = r.headers.get("location")
            if r.status_code not in (301, 302, 303, 307, 308) or not loc or "images.unsplash.com" not in loc:
                raise RuntimeError(f"no image link (HTTP {r.status_code})")
            url = re.sub(r"[?&](w|q|fm|force)=[^&]*", "", loc)
            url += ("&" if "?" in url else "?") + "w=1400&q=80&fm=jpg"
            img = client.get(url, follow_redirects=True)
            img.raise_for_status()
            data, w, h = wide_jpeg(img.content)
            save(db, key, status="ok", data=data, mime="image/jpeg", width=w, height=h, source="Unsplash",
                 source_url=f"https://unsplash.com/photos/{a['unsplash']}", credit=f"Photo by {a['by']} on Unsplash",
                 licence="Unsplash License", code=a["unsplash"], detail="", fetched_at=D.now())
            log(f"aisle {slug}: ok {a['unsplash']} {w}x{h}")
            time.sleep(1)
        except Exception as e:
            save(db, key, status="error", detail=f"{type(e).__name__}: {e}"[:300])
            log(f"aisle {slug}: failed {type(e).__name__}: {e}")


def product_photos(db, off, cfg, force=False, only=None, log=print):
    pins, blocks = cfg.get("pin") or {}, cfg.get("block") or {}
    prods = {r["id"]: r for r in D.current(db) if r["aisle"] in AISLE_MATCH}
    pool_cache = {}
    tally = {"ok": 0, "none": 0, "error": 0, "skipped": 0}
    for pid, row in prods.items():
        if only and pid not in only:
            continue
        key = f"p:{pid}"
        if not due(db, key, force):
            tally["skipped"] += 1
            continue
        p = {"id": pid, "aisle": row["aisle"], "name": row["name"], "brand": row["brand"], "packG": int(row["pack_g"]), "pork": row["pct"]}
        try:
            known = db.one("SELECT code FROM images WHERE key=%s AND status='ok'", (key,))
            code = pins.get(pid) or (known or {}).get("code")
            best = None
            rejected_known = False
            if code and code not in blocks.get(pid, []):
                c = off.product(code)
                if c:
                    s, why = score(p, c)
                    if pins.get(pid):  # a person pinned it: trust it, but say if our checks disagree
                        best = (s or 0, c, ["pinned"] + (why if s is None else []))
                    elif s is not None and s >= MIN_SCORE:
                        best = (s, c, why)
                    elif known:
                        rejected_known = True  # the photo we hold fails today's rules
            if not best:
                bkey = row["aisle"] + "|" + norm(row["brand"]).strip()
                if bkey not in pool_cache:
                    try:
                        pool_cache[bkey] = off.search(f"{row['brand']} {AISLE_MATCH[row['aisle']]['query']}")
                    except httpx.HTTPError as e:
                        log(f"photo search for {row['brand']} failed: {e}")
                        pool_cache[bkey] = []
                pool = {c["code"]: c for c in pool_cache[bkey] if c.get("code")}
                for c in off.search(re.sub(r"\b\d+\s*(pack|g)\b|\bx\d+\b", "", row["name"], flags=re.I)):
                    if c.get("code"):
                        pool.setdefault(c["code"], c)
                ranked = []
                for code_, c in pool.items():
                    if code_ in blocks.get(pid, []):
                        continue
                    s, why = score(p, c)
                    ranked.append((s if s is not None else -1, c, why))
                ranked.sort(key=lambda t: -t[0])
                if ranked and ranked[0][0] >= MIN_SCORE:
                    best = ranked[0]
                else:
                    near = "; ".join(f"{c.get('code')} '{c.get('product_name', '')}' [{c.get('brands', '')}] {c.get('quantity', '')} -> {', '.join(w)}"
                                     for s, c, w in ranked[:3]) or "no candidates"
                    if rejected_known:
                        db.q("DELETE FROM images WHERE key=%s", (key,))  # better a plain tile than a photo that fails our rules
                        log(f"photo {pid}: removed the old photo, it fails the current rules")
                    save(db, key, status="none", detail=f"m{MATCHER}| {len(pool)} candidates; best: {near}"[:900])
                    tally["none"] += 1
                    log(f"photo {pid}: no safe match ({len(pool)} candidates). Nearest: {near}")
                    continue
            s, c, why = best
            raw = off.image(c["image_front_url"])
            data, w, h = square_jpeg(raw)
            save(db, key, status="ok", data=data, mime="image/jpeg", width=w, height=h, source="Open Food Facts",
                 source_url=f"https://world.openfoodfacts.org/product/{c['code']}",
                 credit="Photo: Open Food Facts contributors", licence="CC BY-SA", code=c["code"],
                 detail=f"m{MATCHER}| score {s}: {', '.join(why)}; '{c.get('product_name', '')}' [{c.get('brands', '')}] {c.get('quantity', '')}"[:900],
                 fetched_at=D.now())
            tally["ok"] += 1
            log(f"photo {pid}: matched {c['code']} '{c.get('product_name', '')}' [{c.get('brands', '')}] {c.get('quantity', '')} score {s} ({', '.join(why)})")
        except Exception as e:
            save(db, key, status="error", detail=f"{type(e).__name__}: {e}"[:300])
            tally["error"] += 1
            log(f"photo {pid}: error {type(e).__name__}: {e}")
    return tally


def run(force=False, only=None, db=None, log=print):
    own = db is None
    db = db or D.DB()
    try:
        D.migrate(db)
        cfg = config()
        with httpx.Client(headers={"User-Agent": UA}, timeout=20, follow_redirects=True) as client:
            if not only:
                aisle_photos(db, client, cfg, force, log)
            t = product_photos(db, OFFClient(client), cfg, force, only, log)
        log(f"photos done: {t}")
        return t
    finally:
        if own:
            db.close()


def manifest(db):
    """What the site builder needs: which photos exist, their version and their credit."""
    out = {"products": {}, "aisles": {}}
    for r in db.q("SELECT key, sha, source, source_url, credit, licence FROM images WHERE status='ok' AND sha<>''"):
        kind, name = r["key"].split(":", 1)
        out["products" if kind == "p" else "aisles"][name] = {"v": r["sha"], "source": r["source"], "url": r["source_url"],
                                                               "credit": r["credit"], "licence": r["licence"]}
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    run(force="--force" in a, only=[x for x in a if not x.startswith("--")] or None)
