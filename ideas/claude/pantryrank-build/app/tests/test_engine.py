# Run from the app folder: python3 tests/test_engine.py
import os, sys, json, tempfile
sys.path.insert(0, ".")
os.environ["SQLITE_PATH"] = os.path.join(tempfile.gettempdir(), "pr_test_engine.db")
if os.path.exists(os.path.join(tempfile.gettempdir(), "pr_test_engine.db")): os.remove(os.path.join(tempfile.gettempdir(), "pr_test_engine.db"))
from pantryrank.engine import parse, decide, import_updates, Robots
import pantryrank.engine as E
from pantryrank import db as D
F = {
 "tesco": ("<title>Tesco British Pork Sausages 8 Pack 454G</title><body>£1.79 £3.94/kg Pack size: 454G INGREDIENTS: Pork (72%), Water. Delivery not available in your area.</body>", {"price":1.79,"pack_g":454,"pct":72,"in_stock":1}),
 "morrisons-offer": ("<title>Richmond 12 Thick Pork Sausages 615g</title><body>615g £3.25/kg £2.00 £3.30 Now £2.00, Was £3.30 Pork (42%), Water</body>", {"price":3.30,"pack_g":615,"pct":42}),
 "related-was-ignored": ("<title>Iceland 8 Pork Sausages 360g</title><body>£2.25 £6.25 per 1 kilogram British Pork (65%) You might also like Other sausages £3.00 Was £4.00 Any 3 for £10</body>", {"price":2.25,"pack_g":360,"pct":65,"in_stock":1}),
 "ocado": ("<title>The Jolly Hog 6 Proper Porker Sausages</title><body>400g £10.00 per kilo £4.00 Offers Buy any 2 for £6 British Outdoor Bred, RSPCA Assured Pork (84%), Water</body>", {"price":4.00,"pack_g":400,"pct":84}),
 "clubcard": ("<title>Heck 6 97% Pork Sausages 400G</title><body>£3.25 £8.12/kg Clubcard Price £2.50 (£6.25/kg) Pack size: 400G British Pork (97%)</body>", {"price":3.25,"pack_g":400,"pct":97}),
 "jsonld": ('<title>Iceland 8 Pork Sausages 360g</title><script type="application/ld+json">{"@type":"Product","offers":{"price":"2.25"}}</script><body>£6.25 per 1 kilogram British Pork (65%)</body>', {"price":2.25,"pack_g":360,"pct":65}),
 "oos": ("<title>Woodside Farms Pork Sausages 8 Pack 454g</title><body>£1.69 £3.72/kg This product's currently out of stock Pork (47%), Reconstituted Dried Pork Rind (5%)</body>", {"price":1.69,"pack_g":454,"pct":47,"in_stock":0}),
}
bad = 0
for k, (html, exp) in F.items():
    f, notes = parse(html, {})
    got = {x: f.get(x) for x in exp}
    ok = all(abs((got[x] if got[x] is not None else -99) - exp[x]) < 0.01 for x in exp)
    bad += not ok
    print("OK " if ok else "BAD", k, got, repr(f["offer"]), notes)
prev = {"price": 2.0, "pack_g": 454, "pct": 72, "status": "ok"}
assert decide(prev, prev, {"price": 2.1, "pack_g": 454, "pct": 72})[0] == "ok"
assert decide(prev, prev, {"price": 2.0, "pack_g": 400, "pct": 72})[0] == "held"
assert decide(prev, {"price": 2.0, "pack_g": 400, "pct": 72, "status": "held"}, {"price": 2.0, "pack_g": 400, "pct": 72})[0] == "ok"
assert decide(prev, prev, {"price": 3.0, "pack_g": 454, "pct": 72})[0] == "held"
assert decide(prev, prev, {"price": 2.0, "pack_g": 454, "pct": 30})[0] == "failed"
assert decide(prev, prev, {"price": None, "pack_g": 454, "pct": 72})[0] == "failed"
print("decide ok")
# robots: server error means don't crawl
class R5:
    status_code = 503; text = ""
class C:
    def get(self, u): return R5()
assert Robots(C()).allowed("https://x.example/p/1")[0] is False
class R4(R5): status_code = 404
class C4:
    def get(self, u): return R4()
assert Robots(C4()).allowed("https://x.example/p/1")[0] is True
print("robots ok")
# hand-checked updates: bad lines are skipped, good ones land and log a change
d = D.DB(); D.migrate(d); D.seed(d, "data/sausages.json")
os.makedirs("data/updates", exist_ok=True)
import_updates(d)  # the real hand-checked files first, so they don't count in the test below
with open("data/updates/_t1.json", "w") as fh:
    json.dump([{"id": "tesco-british-pork-sausages-8", "checked": "2026-12-14", "price": "1.89", "packG": 454, "pork": 72},
               {"id": "tesco-british-pork-sausages-8", "checked": "not-a-date", "price": 1, "packG": 454, "pork": 72},
               {"id": "nope", "checked": "2026-12-14", "price": 1, "packG": 454, "pork": 72},
               {"id": "heck-97-pork-sausages-tesco", "checked": "2026-12-14", "price": 3.25, "packG": 400}], fh)
with open("data/updates/_t2.json", "w") as fh: fh.write("{broken")
try:
    n = import_updates(d)
    assert n == 1, n
    ch = d.q("SELECT field,old_value,new_value FROM changes")
    assert ch == [{"field": "price", "old_value": "1.79", "new_value": "1.89"}], ch
    assert import_updates(d) == 0
    print("updates ok")
finally:
    os.remove("data/updates/_t1.json"); os.remove("data/updates/_t2.json")
# a full run with no automatic shops records its run row
E.AUTO_SHOPS = set()
t = E.run()
r = D.DB().one("SELECT * FROM runs ORDER BY id DESC LIMIT 1")
assert r["finished_at"] and "manual-only 26" in r["detail"], r
print("run ok", t)
print("BAD", bad)
