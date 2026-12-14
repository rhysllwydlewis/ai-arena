"""PantryRank web app: serves the site built from the database, plus a small account and diary API."""
import os, re, json, time, hashlib, secrets, shutil, subprocess, tempfile, threading, datetime as dt, mimetypes
from collections import defaultdict
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse, PlainTextResponse
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHashError
from . import db as D, images as I

APP_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_URL = os.environ.get("SITE_URL", "https://example.com")
SESSION_DAYS = 60
ph = PasswordHasher()
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

_db_lock = threading.Lock()
_db = None
def db():
    global _db
    with _db_lock:
        if _db is None:
            _db = D.DB()
        return _db

# ------------------------------------------------------------------ site publishing
SITE = {"dir": None, "prev": None, "sig": None, "built_at": None}

def signature():
    d = db()
    a = d.one("SELECT coalesce(max(id),0) AS n FROM snapshots WHERE status='ok'")["n"]
    b = d.one("SELECT coalesce(max(id),0) AS n FROM changes")["n"]
    c = d.one("SELECT count(*) AS n, coalesce(max(fetched_at),'') AS f FROM images WHERE status='ok'")
    return f"{a}-{b}-{c['n']}-{c['f']}-{dt.date.today()}"  # the date makes "may be out of date" flags refresh daily

def publish():
    d = db()
    rows = D.current(d)
    items = []
    for r in rows:
        note = r["note"] if r["source"] == "manual" else ""
        if not r["in_stock"] and not re.search(r"stock|available", note, re.I):
            note = (note + " Out of stock when checked.").strip()
        pct = round(float(r["pct"]), 1)
        items.append({"id": r["id"], "name": r["name"], "brand": r["brand"], "shop": r["shop"], "url": r["url"],
                      "packG": int(r["pack_g"]), "pork": pct if pct % 1 else int(pct),
                      "price": round(float(r["price"]), 2), "offer": r["offer"] or "", "checked": r["checked_at"][:10], "note": note})
    changes = [{"id": c["product_id"], "field": c["field"], "old": c["old_value"], "new": c["new_value"], "seen": c["seen_at"]}
               for c in d.q("SELECT * FROM changes ORDER BY seen_at DESC, id DESC LIMIT 300")]
    work = tempfile.mkdtemp(prefix="pr-")
    with open(os.path.join(work, "items.json"), "w") as fh:
        json.dump(items, fh)
    with open(os.path.join(work, "changes.json"), "w") as fh:
        json.dump(changes, fh)
    with open(os.path.join(work, "images.json"), "w") as fh:
        json.dump(I.manifest(d), fh)
    out = os.path.join(work, "site")
    env = dict(os.environ, DATA_FILE=os.path.join(work, "items.json"), CHANGES_FILE=os.path.join(work, "changes.json"),
               IMAGES_FILE=os.path.join(work, "images.json"),
               DIST=out, LIVE="1", SITE_URL=SITE_URL)
    subprocess.run(["python", os.path.join(APP_DIR, "build.py")], env=env, check=True, cwd=APP_DIR)
    # Keep the previous build for one more cycle so requests already reading it don't fail mid-way.
    if SITE["prev"]:
        shutil.rmtree(os.path.dirname(SITE["prev"]), ignore_errors=True)
    SITE.update(prev=SITE["dir"], dir=out, built_at=D.now())
    PHOTO_CACHE.clear()

PHOTOS = {"last": 0.0, "running": False}
PHOTO_CACHE = {}  # key -> {"data", "mime"}; emptied whenever the site is rebuilt

def photos():
    """Fetch any missing or month-old photos (Open Food Facts packs, Unsplash aisles). Runs in its own thread."""
    PHOTOS["running"] = True
    retry = False
    try:
        t = I.run(db=D.DB(), log=lambda m: print(m, flush=True))
        retry = bool(t and t.get("error"))
    except Exception as e:
        print("photos failed:", repr(e), flush=True)
        retry = True
    finally:
        # Open Food Facts was busy for some packs: try those again in about an hour, not tomorrow
        PHOTOS.update(running=False, last=time.time() - (19 * 3600 if retry else 0))

def refresher():
    while True:
        try:
            if not PHOTOS["running"] and time.time() - PHOTOS["last"] > 20 * 3600 and os.environ.get("PHOTOS", "1") == "1":
                PHOTOS["last"] = time.time()
                threading.Thread(target=photos, daemon=True).start()
            db().q("DELETE FROM sessions WHERE expires_at < %s", (D.now(),))
            for k in [k for k, v in HITS.items() if not v or time.time() - v[-1] > 3600]:
                HITS.pop(k, None)
            s = signature()
            if s != SITE["sig"]:
                publish()
                SITE["sig"] = s
                print("site rebuilt", s, flush=True)
        except Exception as e:
            print("refresh failed:", repr(e), flush=True)
        time.sleep(300)

@app.on_event("startup")
def startup():
    d = db()
    D.migrate(d)
    D.seed(d, os.path.join(APP_DIR, "data", "sausages.json"))
    SITE["sig"] = signature()
    publish()
    threading.Thread(target=refresher, daemon=True).start()

# ------------------------------------------------------------------ security helpers
HITS = defaultdict(list)
def limited(key, n=10, window=900):
    t = time.time()
    HITS[key] = [x for x in HITS[key] if t - x < window]
    HITS[key].append(t)
    return len(HITS[key]) > n

DUMMY_HASH = ph.hash("not-a-real-password-used-to-even-out-timing")
MAX_PW = 200

async def body(req: Request):
    """The request's JSON object, or None if it isn't one."""
    try:
        b = await req.json()
    except Exception:
        return None
    return b if isinstance(b, dict) else None

def err(msg, code=400):
    return JSONResponse({"error": msg}, status_code=code)

def guard(req: Request):
    """Writes must come from our own pages (custom header + same-site cookie)."""
    return req.headers.get("x-pr") == "1"

def hash_token(t):
    return hashlib.sha256(t.encode()).hexdigest()

def current_user(req: Request):
    t = req.cookies.get("pr_s")
    if not t:
        return None
    d = db()
    s = d.one("SELECT user_id, expires_at FROM sessions WHERE token_hash=%s", (hash_token(t),))
    if not s or s["expires_at"] < D.now():
        return None
    return d.one("SELECT id,email,suggestions,marketing,diary_consent_at FROM users WHERE id=%s", (s["user_id"],))

def start_session(resp: Response, req: Request, uid):
    t = secrets.token_urlsafe(32)
    exp = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=SESSION_DAYS)).replace(microsecond=0).isoformat()
    db().q("INSERT INTO sessions(token_hash,user_id,expires_at) VALUES(%s,%s,%s)", (hash_token(t), uid, exp))
    secure = req.headers.get("x-forwarded-proto", req.url.scheme) == "https"
    resp.set_cookie("pr_s", t, max_age=SESSION_DAYS * 86400, httponly=True, secure=secure, samesite="lax", path="/")

def me_json(u):
    return {"email": u["email"], "suggestions": bool(u["suggestions"]), "marketing": bool(u["marketing"])}

MEALS = {"Breakfast", "Lunch", "Dinner", "Snack"}
EMAIL = re.compile(r"^[^@\s]{1,64}@[^@\s]{1,190}\.[^@\s]{2,}$")

# ------------------------------------------------------------------ API
@app.get("/healthz")
def healthz():
    return PlainTextResponse("ok" if SITE["dir"] else "starting", status_code=200 if SITE["dir"] else 503)

@app.get("/status")
def status():
    d = db()
    runs = d.q("SELECT started_at,finished_at,ok,held,failed,blocked FROM runs ORDER BY id DESC LIMIT 10")
    return {"site_built_at": SITE["built_at"], "products": len(D.current(d)), "recent_engine_runs": runs}

@app.get("/api/me")
def me(req: Request):
    u = current_user(req)
    return me_json(u) if u else err("Not signed in", 401)

@app.post("/api/signup")
async def signup(req: Request):
    if not guard(req): return err("Bad request", 403)
    if limited("signup:" + (req.client.host if req.client else "?"), 5, 3600): return err("Too many attempts. Try again later.", 429)
    b = await body(req)
    if b is None: return err("Bad request")
    email, pw = str(b.get("email", "")).strip().lower(), str(b.get("password", ""))
    if not EMAIL.match(email): return err("Please enter a valid email address.")
    if len(pw) < 10: return err("Please use a password of at least 10 characters.")
    if len(pw) > MAX_PW: return err(f"Please use a password of {MAX_PW} characters or fewer.")
    if not b.get("diary_consent"): return err("An account keeps your food diary, so please tick that box to continue.")
    d = db()
    if d.one("SELECT id FROM users WHERE email=%s", (email,)): return err("There's already an account with that email. Try signing in.")
    try:
        d.q("INSERT INTO users(email,pw_hash,created_at,diary_consent_at,suggestions,marketing) VALUES(%s,%s,%s,%s,%s,%s)",
            (email, ph.hash(pw), D.now(), D.now(), 1 if b.get("suggestions") else 0, 1 if b.get("marketing") else 0))
    except Exception:  # two sign-ups with the same email at once: the unique index stops the second
        return err("There's already an account with that email. Try signing in.")
    u = d.one("SELECT id,email,suggestions,marketing FROM users WHERE email=%s", (email,))
    resp = JSONResponse(me_json(u))
    start_session(resp, req, u["id"])
    return resp

@app.post("/api/login")
async def login(req: Request):
    if not guard(req): return err("Bad request", 403)
    b = await body(req)
    if b is None: return err("Bad request")
    email, pw = str(b.get("email", "")).strip().lower(), str(b.get("password", ""))[:MAX_PW]
    if limited("login:" + email, 8) or limited("loginip:" + (req.client.host if req.client else "?"), 30):
        return err("Too many attempts. Wait 15 minutes and try again.", 429)
    d = db()
    u = d.one("SELECT * FROM users WHERE email=%s", (email,))
    try:
        ph.verify(u["pw_hash"] if u else DUMMY_HASH, pw)  # always hash, so timing doesn't reveal which emails exist
        if not u: raise VerifyMismatchError()
    except (VerifyMismatchError, InvalidHashError):
        return err("That email and password don't match.", 401)
    resp = JSONResponse(me_json(u))
    start_session(resp, req, u["id"])
    return resp

@app.post("/api/logout")
def logout(req: Request):
    if not guard(req): return err("Bad request", 403)
    t = req.cookies.get("pr_s")
    if t: db().q("DELETE FROM sessions WHERE token_hash=%s", (hash_token(t),))
    resp = JSONResponse({"ok": True}); resp.delete_cookie("pr_s", path="/")
    return resp

@app.post("/api/prefs")
async def prefs(req: Request):
    if not guard(req): return err("Bad request", 403)
    u = current_user(req)
    if not u: return err("Not signed in", 401)
    b = await body(req)
    if b is None: return err("Bad request")
    db().q("UPDATE users SET suggestions=%s, marketing=%s WHERE id=%s", (1 if b.get("suggestions") else 0, 1 if b.get("marketing") else 0, u["id"]))
    return me_json(db().one("SELECT * FROM users WHERE id=%s", (u["id"],)))

@app.get("/api/diary")
def diary_list(req: Request):
    u = current_user(req)
    if not u: return err("Not signed in", 401)
    rows = db().q("SELECT id,day,meal,food,cost,kcal FROM diary WHERE user_id=%s ORDER BY day DESC, id DESC LIMIT 2000", (u["id"],))
    return {"entries": rows}

@app.post("/api/diary")
async def diary_add(req: Request):
    if not guard(req): return err("Bad request", 403)
    u = current_user(req)
    if not u: return err("Not signed in", 401)
    b = await body(req)
    if b is None: return err("Bad request")
    try:
        day = dt.date.fromisoformat(str(b.get("day", ""))).isoformat()
    except ValueError:
        return err("Please give a real date.")
    meal, food = str(b.get("meal", "")), str(b.get("food", "")).strip()[:200]
    if meal not in MEALS: meal = "Snack"
    if not food: return err("Please say what you ate.")
    def num(v, cast, lo, hi):
        try: v = cast(v) if v not in (None, "") else None
        except (TypeError, ValueError): return None
        return v if v is None or lo <= v <= hi else None
    cost, kcal = num(b.get("cost"), float, 0, 1000), num(b.get("kcal"), lambda v: int(float(v)), 0, 20000)
    if cost is not None: cost = round(cost, 2)
    new_id = db().insert("INSERT INTO diary(user_id,day,meal,food,cost,kcal,created_at) VALUES(%s,%s,%s,%s,%s,%s,%s)",
                         (u["id"], day, meal, food, cost, kcal, D.now()))
    return {"id": new_id}

@app.delete("/api/diary/{eid}")
def diary_del(eid: int, req: Request):
    if not guard(req): return err("Bad request", 403)
    u = current_user(req)
    if not u: return err("Not signed in", 401)
    db().q("DELETE FROM diary WHERE id=%s AND user_id=%s", (eid, u["id"]))
    return {"ok": True}

@app.delete("/api/diary")
def diary_clear(req: Request):
    if not guard(req): return err("Bad request", 403)
    u = current_user(req)
    if not u: return err("Not signed in", 401)
    db().q("DELETE FROM diary WHERE user_id=%s", (u["id"],))
    return {"ok": True}

@app.get("/api/export")
def export(req: Request):
    u = current_user(req)
    if not u: return err("Not signed in", 401)
    d = db()
    data = {"account": {k: u[k] for k in ("email", "suggestions", "marketing", "diary_consent_at")},
            "diary": d.q("SELECT day,meal,food,cost,kcal,created_at FROM diary WHERE user_id=%s ORDER BY day", (u["id"],))}
    return Response(json.dumps(data, indent=2, default=str), media_type="application/json",
                    headers={"Content-Disposition": 'attachment; filename="pantryrank-my-data.json"'})

@app.post("/api/delete-account")
async def delete_account(req: Request):
    if not guard(req): return err("Bad request", 403)
    u = current_user(req)
    if not u: return err("Not signed in", 401)
    b = await body(req)
    if b is None: return err("Bad request")
    d = db()
    full = d.one("SELECT pw_hash FROM users WHERE id=%s", (u["id"],))
    try:
        ph.verify(full["pw_hash"], str(b.get("password", ""))[:MAX_PW])
    except (VerifyMismatchError, InvalidHashError):
        return err("That password isn't right.", 401)
    d.q("DELETE FROM diary WHERE user_id=%s", (u["id"],))
    d.q("DELETE FROM sessions WHERE user_id=%s", (u["id"],))
    d.q("DELETE FROM users WHERE id=%s", (u["id"],))
    resp = JSONResponse({"ok": True}); resp.delete_cookie("pr_s", path="/")
    return resp

# ------------------------------------------------------------------ static site
SEC_HEADERS = {"X-Content-Type-Options": "nosniff", "Referrer-Policy": "strict-origin-when-cross-origin",
               "X-Frame-Options": "SAMEORIGIN", "Permissions-Policy": "camera=(), microphone=(), geolocation=()"}

@app.api_route("/img/{kind}/{name}", methods=["GET", "HEAD"])
def photo(kind: str, name: str):
    m = re.fullmatch(r"([a-z0-9-]{1,120})\.jpg", name)
    if kind not in ("p", "a") or not m:
        return Response(status_code=404, headers=SEC_HEADERS)
    key = f"{kind}:{m.group(1)}"
    r = PHOTO_CACHE.get(key)
    if r is None:
        r = db().one("SELECT data, mime FROM images WHERE key=%s AND status='ok'", (key,)) or {}
        r = {"data": bytes(r["data"]), "mime": r["mime"]} if r.get("data") else {}
        if r:
            PHOTO_CACHE[key] = r
    if not r:
        return Response(status_code=404, headers=SEC_HEADERS)
    return Response(r["data"], media_type=r["mime"] or "image/jpeg",
                    headers={**SEC_HEADERS, "Cache-Control": "public, max-age=2592000"})

@app.api_route("/{path:path}", methods=["GET", "HEAD"])
def files(path: str):
    root = SITE["dir"]
    if not root:
        return PlainTextResponse("Starting up", status_code=503)
    path = path or "index.html"
    if path.endswith("/"): path += "index.html"
    base = os.path.realpath(root)
    full = None
    for cand in (os.path.join(base, path), os.path.join(base, path) + ".html"):
        c = os.path.realpath(cand)
        if c.startswith(base + os.sep) and os.path.isfile(c):
            full = c
            break
    if not full:
        with open(os.path.join(base, "404.html"), "rb") as fh:
            return Response(fh.read(), status_code=404, media_type="text/html", headers=SEC_HEADERS)
    mt = mimetypes.guess_type(full)[0] or "application/octet-stream"
    if full.endswith(".woff2"): mt = "font/woff2"
    cache = "public, max-age=604800" if re.search(r"/assets/(fonts|img)/", full) else "public, max-age=300"
    with open(full, "rb") as fh:
        return Response(fh.read(), media_type=mt, headers={**SEC_HEADERS, "Cache-Control": cache})
