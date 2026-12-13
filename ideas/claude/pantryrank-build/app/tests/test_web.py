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
    assert c.post("/api/logout", headers=H).status_code == 200 and c.get("/api/me").status_code == 401
    assert c.post("/api/login", headers=H, json={"email": "nobody@x.co", "password": "whatever123"}).status_code == 401
    assert c.post("/api/login", headers=H, json={"email": "a@b.co", "password": "longenough123"}).status_code == 200
    assert c.delete("/api/diary", headers=H).json()["ok"] and c.get("/api/diary").json()["entries"] == []
    assert c.post("/api/delete-account", headers=H, json={"password": "longenough123"}).status_code == 200
    assert c.get("/api/me").status_code == 401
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
