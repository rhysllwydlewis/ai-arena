"""PantryRank web app: serves the site built from the database, plus a small account and diary API."""
import os, re, json, time, hashlib, secrets, shutil, subprocess, tempfile, threading, datetime as dt, mimetypes
from collections import defaultdict
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse, HTMLResponse, PlainTextResponse
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHashError
from . import db as D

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
SITE = {"dir": None, "sig": None, "built_at": None}

def signature():
    d = db()
    a = d.one("SELECT coalesce(max(id),0) AS n FROM snapshots WHERE status='ok'")["n"]
    b = d.one("SELECT coalesce(max(id),0) AS n FROM changes")["n"]
    return f"{a}-{b}-{dt.date.today()}"  # the date makes "may be out of date" flags refresh daily

def publish():
    d = db()
    rows = D.current(d)
    items = []
    for r in rows:
        note = r["note"] if r["source"] == "manual" else ""
        if not r["in_stock"] and not re.search(r"stock|available", note, re.I):
            note = (note + " Out of stock when checked.").strip()
        items.append({"id": r["id"], "name": r["name"], "brand": r["brand"], "shop": r["shop"], "url": r["url"],
                      "packG": int(r["pack_g"]), "pork": float(r["pct"]) if float(r["pct"]) % 1 else int(r["pct"]),
                      "price": float(r["price"]), "offer": r["offer"] or "", "checked": r["checked_at"][:10], "note": note})
    changes = [{"id": c["product_id"], "field": c["field"], "old": c["old_value"], "new": c["new_value"], "seen": c["seen_at"]}
               for c in d.q("SELECT * FROM changes ORDER BY seen_at DESC, id DESC LIMIT 300")]
    work = tempfile.mkdtemp(prefix="pr-")
    json.dump(items, open(os.path.join(work, "items.json"), "w"))
    json.dump(changes, open(os.path.join(work, "changes.json"), "w"))
    out = os.path.join(work, "site")
    env = dict(os.environ, DATA_FILE=os.path.join(work, "items.json"), CHANGES_FILE=os.path.join(work, "changes.json"),
               DIST=out, LIVE="1", SITE_URL=SITE_URL)
    subprocess.run(["python", os.path.join(APP_DIR, "build.py")], env=env, check=True, cwd=APP_DIR)
    old = SITE["dir"]
    SITE.update(dir=out, built_at=D.now())
    if old:
        shutil.rmtree(os.path.dirname(old), ignore_errors=True)

def refresher():
    while True:
        try:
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
    b = await req.json()
    email, pw = str(b.get("email", "")).strip().lower(), str(b.get("password", ""))
    if not EMAIL.match(email): return err("Please enter a valid email address.")
    if len(pw) < 10: return err("Please use a password of at least 10 characters.")
    if not b.get("diary_consent"): return err("An account keeps your food diary, so please tick that box to continue.")
    d = db()
    if d.one("SELECT id FROM users WHERE email=%s", (email,)): return err("There's already an account with that email. Try signing in.")
    d.q("INSERT INTO users(email,pw_hash,created_at,diary_consent_at,suggestions,marketing) VALUES(%s,%s,%s,%s,%s,%s)",
        (email, ph.hash(pw), D.now(), D.now(), 1 if b.get("suggestions") else 0, 1 if b.get("marketing") else 0))
    u = d.one("SELECT id,email,suggestions,marketing FROM users WHERE email=%s", (email,))
    resp = JSONResponse(me_json(u))
    start_session(resp, req, u["id"])
    return resp

@app.post("/api/login")
async def login(req: Request):
    if not guard(req): return err("Bad request", 403)
    b = await req.json()
    email, pw = str(b.get("email", "")).strip().lower(), str(b.get("password", ""))
    if limited("login:" + email, 8) or limited("loginip:" + (req.client.host if req.client else "?"), 30):
        return err("Too many attempts. Wait 15 minutes and try again.", 429)
    d = db()
    u = d.one("SELECT * FROM users WHERE email=%s", (email,))
    try:
        if not u: raise VerifyMismatchError()
        ph.verify(u["pw_hash"], pw)
    except (VerifyMismatchError, InvalidHashError):
        return err("That email and password don't match.", 401)
    resp = JSONResponse(me_json(u))
    start_session(resp, req, u["id"])
    return resp

@app.post("/api/logout")
def logout(req: Request):
    t = req.cookies.get("pr_s")
    if t: db().q("DELETE FROM sessions WHERE token_hash=%s", (hash_token(t),))
    resp = JSONResponse({"ok": True}); resp.delete_cookie("pr_s", path="/")
    return resp

@app.post("/api/prefs")
async def prefs(req: Request):
    if not guard(req): return err("Bad request", 403)
    u = current_user(req)
    if not u: return err("Not signed in", 401)
    b = await req.json()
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
    b = await req.json()
    day, meal, food = str(b.get("day", ""))[:10], str(b.get("meal", ""))[:20], str(b.get("food", "")).strip()[:200]
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", day) or not food: return err("Please give a date and a food.")
    def num(v, cast):
        try: return cast(v) if v not in (None, "") else None
        except Exception: return None
    cost, kcal = num(b.get("cost"), float), num(b.get("kcal"), int)
    d = db()
    d.q("INSERT INTO diary(user_id,day,meal,food,cost,kcal,created_at) VALUES(%s,%s,%s,%s,%s,%s,%s)", (u["id"], day, meal, food, cost, kcal, D.now()))
    return {"id": d.one("SELECT max(id) AS id FROM diary WHERE user_id=%s", (u["id"],))["id"]}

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
    b = await req.json()
    d = db()
    full = d.one("SELECT pw_hash FROM users WHERE id=%s", (u["id"],))
    try:
        ph.verify(full["pw_hash"], str(b.get("password", "")))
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

@app.get("/{path:path}")
def files(path: str):
    root = SITE["dir"]
    if not root:
        return PlainTextResponse("Starting up", status_code=503)
    path = path or "index.html"
    if path.endswith("/"): path += "index.html"
    full = os.path.realpath(os.path.join(root, path))
    if not full.startswith(os.path.realpath(root) + os.sep) or not os.path.isfile(full):
        if os.path.isfile(full + ".html"):
            full = full + ".html"
        else:
            body = open(os.path.join(root, "404.html"), "rb").read()
            return Response(body, status_code=404, media_type="text/html", headers=SEC_HEADERS)
    mt = mimetypes.guess_type(full)[0] or "application/octet-stream"
    if full.endswith(".woff2"): mt = "font/woff2"
    cache = "public, max-age=604800" if re.search(r"/assets/(fonts|img)/", full) else "public, max-age=300"
    return Response(open(full, "rb").read(), media_type=mt, headers={**SEC_HEADERS, "Cache-Control": cache})
