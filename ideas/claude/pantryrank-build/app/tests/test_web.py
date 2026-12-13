# Run from the app folder: python3 tests/test_web.py
import os, sys, re, tempfile
os.environ["SQLITE_PATH"] = os.path.join(tempfile.gettempdir(), "pr_test_web.db")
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
