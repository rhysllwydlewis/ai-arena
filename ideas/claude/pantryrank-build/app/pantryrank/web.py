"""PantryRank web app: serves the site built from the database, plus a small account and diary API."""
import os, re, json, time, hashlib, secrets, shutil, subprocess, tempfile, threading, datetime as dt, mimetypes
from collections import defaultdict
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse, PlainTextResponse
from starlette.middleware.gzip import GZipMiddleware
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHashError
from . import db as D, images as I, mail as M

APP_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_URL = os.environ.get("SITE_URL", "https://example.com")
SESSION_DAYS = 60
ph = PasswordHasher()
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(GZipMiddleware, minimum_size=800)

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
    return f"{a}-{b}-{c['n']}-{c['f']}-{int(M.enabled())}-{dt.date.today()}"  # the date makes "may be out of date" flags refresh daily

def publish():
    d = db()
    rows = D.current(d)
    items = []
    for r in rows:
        note = r["note"] if r["source"] == "manual" else ""
        if not r["in_stock"] and not re.search(r"stock|available", note, re.I):
            note = (note + " Out of stock when checked.").strip()
        pct = round(float(r["pct"]), 1)
        items.append({"id": r["id"], "aisle": r["aisle"], "name": r["name"], "brand": r["brand"], "shop": r["shop"], "url": r["url"],
                      "packG": int(r["pack_g"]), "pct": pct if pct % 1 else int(pct),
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
               DIST=out, LIVE="1", SITE_URL=SITE_URL, MAIL="1" if M.enabled() else "")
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
            db().q("DELETE FROM resets WHERE expires_at < %s", (D.now(),))
            db().q("DELETE FROM messages WHERE handled=1 AND created_at < %s",
                   ((dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=365)).replace(microsecond=0).isoformat(),))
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
    D.seed_all(d)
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

def client_ip(req: Request):
    """The visitor's address. Railway's proxy adds the real one at the END of X-Forwarded-For; anything before it
    is whatever the visitor sent, so we never trust it."""
    xff = req.headers.get("x-forwarded-for", "")
    if xff:
        last = xff.split(",")[-1].strip()
        if last:
            return last
    return req.client.host if req.client else "?"

async def body(req: Request):
    """The request's JSON object, or None if it isn't one (or is unreasonably large)."""
    try:
        if int(req.headers.get("content-length") or 0) > 20000:
            return None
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
    return me_json(u) if u else {"email": None}  # 200 either way, so signed-out visitors don't get a red error in the console

@app.post("/api/signup")
async def signup(req: Request):
    if not guard(req): return err("Bad request", 403)
    if limited("signup:" + client_ip(req), 5, 3600): return err("Too many attempts. Try again later.", 429)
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
    if limited("login:" + email, 8) or limited("loginip:" + client_ip(req), 30):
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


# ------------------------------------------------------------------ contact form
TOPICS = {"wrong-price": "A wrong price or pack detail", "photo": "A wrong or missing photo", "product": "A product to add",
          "account": "My account", "press": "Press or partnerships", "other": "Something else"}

@app.post("/api/contact")
async def contact(req: Request):
    if not guard(req): return err("Bad request", 403)
    b = await body(req)
    if b is None: return err("Bad request")
    if str(b.get("website", "")).strip():  # a hidden field only a bot fills in: pretend it worked
        return {"ok": True}
    msg = str(b.get("message", "")).strip()
    email = str(b.get("email", "")).strip()[:254]
    if len(msg) < 10: return err("Please tell us a little more (at least 10 characters).")
    if len(msg) > 4000: return err("Please keep it under 4,000 characters.")
    if email and not EMAIL.match(email): return err("That email address doesn't look right. You can also leave it blank.")
    if limited("contact:" + client_ip(req), 5, 3600): return err("That's a lot of messages. Please try again in an hour.", 429)  # counts only messages that would be kept
    topic = str(b.get("topic", "other"))
    topic = topic if topic in TOPICS else "other"
    db().q("INSERT INTO messages(created_at,topic,name,email,product,body) VALUES(%s,%s,%s,%s,%s,%s)",
           (D.now(), topic, str(b.get("name", "")).strip()[:100], email, str(b.get("product", "")).strip()[:200], msg))
    return {"ok": True}

# ------------------------------------------------------------------ password reset (needs Postmark; see mail.py)
RESET_MINUTES = 60

@app.post("/api/forgot")
async def forgot(req: Request):
    if not guard(req): return err("Bad request", 403)
    if not M.enabled(): return err("Password reset by email isn't switched on yet. Please use the contact form.", 503)
    b = await body(req)
    if b is None: return err("Bad request")
    email = str(b.get("email", "")).strip().lower()[:254]
    if limited("forgot:" + client_ip(req), 5, 3600) or limited("forgotmail:" + email, 3, 3600):
        return err("Too many requests. Please try again in an hour.", 429)
    u = db().one("SELECT id FROM users WHERE email=%s", (email,)) if EMAIL.match(email) else None
    if u:
        t = secrets.token_urlsafe(32)
        exp = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=RESET_MINUTES)).replace(microsecond=0).isoformat()
        db().q("DELETE FROM resets WHERE user_id=%s", (u["id"],))
        db().q("INSERT INTO resets(token_hash,user_id,expires_at) VALUES(%s,%s,%s)", (hash_token(t), u["id"], exp))
        M.send(email, "Reset your PantryRank password",
               f"Someone asked to reset the password for this PantryRank account.\n\nTo choose a new one, open this link within {RESET_MINUTES} minutes:\n"
               f"{SITE_URL}/reset.html#{t}\n\nIf it wasn't you, ignore this email. Your password won't change.\n\nPantryRank")
    return {"ok": True}  # same answer whether or not the email has an account

@app.post("/api/reset")
async def reset(req: Request):
    if not guard(req): return err("Bad request", 403)
    if limited("reset:" + client_ip(req), 10, 3600): return err("Too many attempts. Please try again later.", 429)
    b = await body(req)
    if b is None: return err("Bad request")
    pw = str(b.get("password", ""))
    if len(pw) < 10: return err("Please use a password of at least 10 characters.")
    if len(pw) > MAX_PW: return err(f"Please use a password of {MAX_PW} characters or fewer.")
    d = db()
    r = d.one("SELECT user_id, expires_at FROM resets WHERE token_hash=%s", (hash_token(str(b.get("token", ""))),))
    if not r or r["expires_at"] < D.now():
        return err("That link has expired or been used. Please ask for a new one.", 400)
    d.q("UPDATE users SET pw_hash=%s WHERE id=%s", (ph.hash(pw), r["user_id"]))
    d.q("DELETE FROM resets WHERE user_id=%s", (r["user_id"],))
    d.q("DELETE FROM sessions WHERE user_id=%s", (r["user_id"],))  # sign out everywhere else
    u = d.one("SELECT id,email,suggestions,marketing FROM users WHERE id=%s", (r["user_id"],))
    resp = JSONResponse(me_json(u))
    start_session(resp, req, u["id"])
    return resp

# ------------------------------------------------------------------ admin (only if ADMIN_KEY is set)
def admin_ok(req: Request):
    key = os.environ.get("ADMIN_KEY", "")
    if len(key) < 16:
        return None  # not configured: the admin area doesn't exist
    if limited("admin:" + client_ip(req), 10, 900):
        return False
    given = req.headers.get("x-admin-key", "")
    return secrets.compare_digest(given.encode(), key.encode())

@app.get("/api/admin/summary")
def admin_summary(req: Request):
    ok = admin_ok(req)
    if ok is None: return Response(status_code=404)
    if not ok: return err("Wrong key", 401)
    d = db()
    have = {r["key"] for r in d.q("SELECT key FROM images WHERE status='ok' AND key LIKE 'p:%'")}
    prods = D.current(d)
    return {"users": d.one("SELECT count(*) AS n FROM users")["n"], "diary_entries": d.one("SELECT count(*) AS n FROM diary")["n"],
            "messages_open": d.one("SELECT count(*) AS n FROM messages WHERE handled=0")["n"],
            "products": len(prods), "by_aisle": {a: sum(1 for r in prods if r["aisle"] == a) for a in sorted({r["aisle"] for r in prods})},
            "with_photo": sum(1 for r in prods if "p:" + r["id"] in have),
            "no_photo": [r["id"] for r in prods if r["aisle"] == "sausages" and "p:" + r["id"] not in have],  # photos are only fetched for sausages so far
            "mail_on": M.enabled(),
            "runs": d.q("SELECT started_at,finished_at,ok,held,failed,blocked FROM runs ORDER BY id DESC LIMIT 5"),
            "stale": [r["id"] for r in prods if r["checked_at"][:10] < (dt.date.today() - dt.timedelta(days=21)).isoformat()]}

@app.get("/api/admin/messages")
def admin_messages(req: Request):
    ok = admin_ok(req)
    if ok is None: return Response(status_code=404)
    if not ok: return err("Wrong key", 401)
    return {"messages": db().q("SELECT id,created_at,topic,name,email,product,body,handled FROM messages ORDER BY handled, id DESC LIMIT 200")}

@app.post("/api/admin/messages/{mid}/handled")
def admin_handled(mid: int, req: Request):
    ok = admin_ok(req)
    if ok is None: return Response(status_code=404)
    if not ok: return err("Wrong key", 401)
    db().q("UPDATE messages SET handled=1 WHERE id=%s", (mid,))
    return {"ok": True}

# ------------------------------------------------------------------ static site
SEC_HEADERS = {"X-Content-Type-Options": "nosniff", "Referrer-Policy": "strict-origin-when-cross-origin",
               "X-Frame-Options": "SAMEORIGIN", "Permissions-Policy": "camera=(), microphone=(), geolocation=()"}

CSP = ("default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; "
       "font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'")

@app.middleware("http")
async def headers(req: Request, call_next):
    resp = await call_next(req)
    for k, v in SEC_HEADERS.items():
        resp.headers.setdefault(k, v)
    if "text/html" in resp.headers.get("content-type", ""):
        resp.headers.setdefault("Content-Security-Policy", CSP)
    if req.headers.get("x-forwarded-proto") == "https":
        resp.headers.setdefault("Strict-Transport-Security", "max-age=31536000")
    if req.url.path.startswith("/api/"):
        resp.headers["Cache-Control"] = "no-store"
    return resp

@app.exception_handler(Exception)
async def boom(req: Request, exc: Exception):
    print("error:", req.method, req.url.path, repr(exc), flush=True)
    if req.url.path.startswith("/api/"):
        return JSONResponse({"error": "Something went wrong on our side. Please try again."}, status_code=500)
    return PlainTextResponse("Something went wrong on our side. Please try again in a minute.", status_code=500)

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
