# Run from the app folder: python3 tests/test_web.py
import os, sys, re, tempfile
os.environ["SQLITE_PATH"] = os.path.join(tempfile.gettempdir(), "pr_test_web.db")
os.environ["PHOTOS"] = "0"  # no network in tests
if os.path.exists(os.path.join(tempfile.gettempdir(), "pr_test_web.db")): os.remove(os.path.join(tempfile.gettempdir(), "pr_test_web.db"))
sys.path.insert(0, ".")
from fastapi.testclient import TestClient
from pantryrank import web
H = {"X-PR": "1"}
with TestClient(web.app) as c:
    assert c.get("/").status_code == 200 and c.get("/sausages").status_code == 200
    assert c.head("/").status_code == 200
    r = c.get("/p/does-not-exist.html"); assert r.status_code == 404 and 'href="/assets/site.css"' in r.text
    for evil in ["/..%2f..%2fetc%2fpasswd", "/../../etc/passwd", "/%2e%2e/%2e%2e/etc/hostname", "/assets/../../build"]:
        r = c.get(evil); assert r.status_code == 404, (evil, r.status_code)
    assert c.post("/api/signup", headers=H, content="not json").status_code == 400
    assert c.post("/api/signup", headers=H, json=[1, 2]).status_code == 400
    assert c.post("/api/signup", headers=H, json={"email": "a@b.co", "password": "x" * 300, "diary_consent": True}).status_code == 400
    assert c.post("/api/signup", json={"email": "a@b.co", "password": "longenough123", "diary_consent": True}).status_code == 403
    r = c.post("/api/signup", headers=H, json={"email": "A@B.co", "password": "longenough123", "diary_consent": True}); assert r.status_code == 200, r.text
    assert c.post("/api/signup", headers=H, json={"email": "a@b.co", "password": "longenough123", "diary_consent": True}).status_code == 400
    assert c.post("/api/diary", headers=H, json={"day": "2026-02-30", "food": "x"}).status_code == 400
    assert c.post("/api/diary", headers=H, json={"day": "2026-12-13", "food": "  "}).status_code == 400
    i1 = c.post("/api/diary", headers=H, json={"day": "2026-12-13", "meal": "<script>", "food": "Sausages", "cost": "-5", "kcal": "650.7"}).json()["id"]
    i2 = c.post("/api/diary", headers=H, json={"day": "2026-12-12", "meal": "Lunch", "food": "Toast", "cost": "1.239"}).json()["id"]
    e = c.get("/api/diary").json()["entries"]
    assert [x["id"] for x in e] == [i1, i2] and e[0]["meal"] == "Snack" and e[0]["cost"] is None and e[0]["kcal"] == 650 and e[1]["cost"] == 1.24, e
    assert c.delete(f"/api/diary/{i2}", headers=H).json()["ok"]
    assert len(c.get("/api/diary").json()["entries"]) == 1
    assert c.post("/api/logout").status_code == 403
    assert c.post("/api/logout", headers=H).status_code == 200 and c.get("/api/me").json() == {"email": None}
    assert c.post("/api/login", headers=H, json={"email": "nobody@x.co", "password": "whatever123"}).status_code == 401
    assert c.post("/api/login", headers=H, json={"email": "a@b.co", "password": "longenough123"}).status_code == 200
    assert c.delete("/api/diary", headers=H).json()["ok"] and c.get("/api/diary").json()["entries"] == []
    assert c.post("/api/delete-account", headers=H, json={"password": "longenough123"}).status_code == 200
    assert c.get("/api/me").json() == {"email": None}
    # ---- security headers, compression, spoofed addresses
    r = c.get("/sausages.html", headers={"X-Forwarded-Proto": "https", "Accept-Encoding": "gzip"})
    assert "default-src 'self'" in r.headers["content-security-policy"] and "max-age" in r.headers["strict-transport-security"]
    assert r.headers.get("content-encoding") == "gzip" and r.headers["x-content-type-options"] == "nosniff"
    assert c.get("/api/me").headers["cache-control"] == "no-store"
    assert c.get("/definitely-missing").status_code == 404
    assert web.client_ip(type("R", (), {"headers": {"x-forwarded-for": "6.6.6.6, 1.2.3.4"}, "client": None})()) == "1.2.3.4"  # the proxy's entry, not the visitor's
    # ---- contact form
    ok = {"topic": "wrong-price", "product": "Richmond 8", "message": "The price on the shop page is now different.", "email": "me@x.co"}
    assert c.post("/api/contact", json=ok).status_code == 403
    assert c.post("/api/contact", headers=H, json={**ok, "message": "short"}).status_code == 400
    assert c.post("/api/contact", headers=H, json={**ok, "email": "not-an-email"}).status_code == 400
    assert c.post("/api/contact", headers=H, json={**ok, "message": "x" * 4001}).status_code == 400
    assert c.post("/api/contact", headers=H, content="x" * 30000).status_code == 400
    assert c.post("/api/contact", headers=H, json={**ok, "website": "http://spam"}).json() == {"ok": True}  # bot: pretended, not stored
    assert web.db().one("SELECT count(*) AS n FROM messages")["n"] == 0
    assert c.post("/api/contact", headers=H, json={**ok, "topic": "<b>x</b>"}).json() == {"ok": True}
    m = web.db().one("SELECT * FROM messages"); assert m["topic"] == "other" and m["product"] == "Richmond 8" and not m["handled"]
    for _ in range(4): c.post("/api/contact", headers=H, json=ok)
    assert c.post("/api/contact", headers=H, json=ok).status_code == 429
    # ---- admin: doesn't exist without a key; with one, needs it
    os.environ.pop("ADMIN_KEY", None)
    assert c.get("/api/admin/summary", headers={"X-Admin-Key": "x"}).status_code == 404
    os.environ["ADMIN_KEY"] = "k" * 24
    assert c.get("/api/admin/summary").status_code == 401 and c.get("/api/admin/summary", headers={"X-Admin-Key": "wrong"}).status_code == 401
    sm = c.get("/api/admin/summary", headers={"X-Admin-Key": "k" * 24}).json()
    assert sm["products"] == 113 and sm["by_aisle"]["jam"] == 24 and sm["messages_open"] == 5 and sm["mail_on"] is False, sm
    ms = c.get("/api/admin/messages", headers={"X-Admin-Key": "k" * 24}).json()["messages"]
    assert len(ms) == 5 and c.post(f"/api/admin/messages/{ms[0]['id']}/handled", headers={"X-Admin-Key": "k" * 24}).json()["ok"]
    assert c.get("/api/admin/summary", headers={"X-Admin-Key": "k" * 24}).json()["messages_open"] == 4
    os.environ.pop("ADMIN_KEY")
    # ---- password reset: off without Postmark; with it, one-time and one hour
    sent = []
    assert c.post("/api/forgot", headers=H, json={"email": "reset@x.co"}).status_code == 503
    web.M.enabled = lambda: True
    web.M.send = lambda to, subject, text, client=None: sent.append((to, text)) or True
    assert c.post("/api/signup", headers={**H, "X-Forwarded-For": "9.9.9.9"}, json={"email": "reset@x.co", "password": "oldpassword1", "diary_consent": True}).status_code == 200
    assert c.post("/api/forgot", headers=H, json={"email": "nobody@x.co"}).json() == {"ok": True} and not sent  # same answer, no email
    assert c.post("/api/forgot", headers=H, json={"email": "reset@x.co"}).json() == {"ok": True} and len(sent) == 1
    tok = re.search(r"/reset\.html#([\w-]+)", sent[0][1]).group(1)
    assert c.post("/api/reset", headers=H, json={"token": "wrong", "password": "newpassword1"}).status_code == 400
    assert c.post("/api/reset", headers=H, json={"token": tok, "password": "short"}).status_code == 400
    assert c.post("/api/reset", headers=H, json={"token": tok, "password": "newpassword1"}).status_code == 200
    assert c.post("/api/reset", headers=H, json={"token": tok, "password": "another-pass1"}).status_code == 400  # used once
    assert c.post("/api/login", headers=H, json={"email": "reset@x.co", "password": "oldpassword1"}).status_code == 401
    assert c.post("/api/login", headers=H, json={"email": "reset@x.co", "password": "newpassword1"}).status_code == 200
    c.post("/api/forgot", headers=H, json={"email": "reset@x.co"}); tok2 = re.search(r"#([\w-]+)", sent[1][1]).group(1)
    web.db().q("UPDATE resets SET expires_at=%s", ("2000-01-01T00:00:00+00:00",))
    assert c.post("/api/reset", headers=H, json={"token": tok2, "password": "newpassword2"}).status_code == 400  # expired
    web.M.enabled = lambda: False
    assert c.post("/api/logout", headers=H).status_code == 200
    # photos: none yet -> plain tiles; then fake photos in the database show up everywhere
    assert 'class="plain"' in c.get("/").text and c.get("/img/p/iceland-pork-sausages-8-360g.jpg").status_code == 404
    assert c.get("/img/p/..%2f..%2fx.jpg").status_code == 404 and c.get("/img/z/a.jpg").status_code == 404
    from io import BytesIO
    from PIL import Image
    from pantryrank import images as I
    buf = BytesIO(); Image.new("RGB", (300, 200), "red").save(buf, "PNG")
    data, w, h = I.square_jpeg(buf.getvalue())
    assert (w, h) == (300, 300)
    d = web.db()
    I.save(d, "p:iceland-pork-sausages-8-360g", status="ok", data=data, mime="image/jpeg", width=w, height=h, source="Open Food Facts",
           source_url="https://world.openfoodfacts.org/product/123", credit="Photo: Open Food Facts contributors", licence="CC BY-SA", code="123", fetched_at="x")
    I.save(d, "a:cheese", status="ok", data=data, mime="image/jpeg", width=w, height=h, source="Unsplash",
           source_url="https://unsplash.com/photos/x", credit="Photo by A Person on Unsplash", licence="Unsplash License", code="x", fetched_at="x")
    I.save(d, "p:iceland-pork-sausages-8-360g", status="none", detail="miss")  # a later miss keeps the photo
    web.publish()
    r = c.get("/img/p/iceland-pork-sausages-8-360g.jpg"); assert r.status_code == 200 and r.headers["content-type"] == "image/jpeg" and r.content[:2] == b"\xff\xd8"
    t = c.get("/p/iceland-pork-sausages-8-360g.html").text
    assert "/img/p/iceland-pork-sausages-8-360g.jpg?v=" in t and "openfoodfacts.org/product/123" in t and '"image"' in t
    assert "/img/p/iceland-pork-sausages-8-360g.jpg?v=" in c.get("/sausages.html").text
    assert "/img/a/cheese.jpg?v=" in c.get("/").text and "/img/a/cheese.jpg?v=" in c.get("/cheese.html").text
    assert "A Person" in c.get("/about.html").text
    # every internal link on every built page resolves
    seen, todo, broken = set(), ["/index.html"], []
    while todo:
        u = todo.pop()
        if u in seen: continue
        seen.add(u); r = c.get(u)
        if r.status_code != 200: broken.append(u); continue
        if not u.endswith(".html"): continue
        base = u.rsplit("/", 1)[0] + "/"
        for h in re.findall(r'(?:href|src)="([^"#:]+)"', r.text):
            if h.startswith("data") or h.startswith("//") or "${" in h: continue
            p = os.path.normpath(h if h.startswith("/") else base + h)
            if p not in seen: todo.append(p)
    print("crawled", len(seen), "broken", broken)
    assert not broken
    print("status", c.get("/status").json()["products"])
print("web tests passed")
