"""Tiny database layer: Postgres on Railway (DATABASE_URL), SQLite for local tests."""
import os, sqlite3, json, threading, datetime as dt

URL = os.environ.get("DATABASE_URL", "")
PG = URL.startswith("postgres")
if PG:
    import psycopg
    from psycopg.rows import dict_row


def now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


class DB:
    def __init__(self):
        self.lock = threading.RLock()  # one connection is shared by the app's threads
        if PG:
            self.c = psycopg.connect(URL, row_factory=dict_row, autocommit=True)
        else:
            path = os.environ.get("SQLITE_PATH", os.path.join(os.path.dirname(__file__), "..", "local.db"))
            self.c = sqlite3.connect(path, check_same_thread=False, isolation_level=None)
            self.c.row_factory = sqlite3.Row
            self.c.execute("PRAGMA foreign_keys=ON")

    def q(self, sql, args=()):
        with self.lock:
            return self._q(sql, args)

    def _q(self, sql, args=()):
        if not PG:
            sql = sql.replace("%s", "?")
            cur = self.c.execute(sql, args)
        else:
            try:
                cur = self.c.execute(sql, args)
            except psycopg.OperationalError:
                self.c = psycopg.connect(URL, row_factory=dict_row, autocommit=True)
                cur = self.c.execute(sql, args)
        try:
            return [dict(r) for r in cur.fetchall()]
        except Exception:
            return []

    def insert(self, sql, args=()):
        """INSERT ... and return the new row's id (safe when two writers run at once)."""
        return self.one(sql + " RETURNING id", args)["id"]

    def one(self, sql, args=()):
        r = self.q(sql, args)
        return r[0] if r else None

    def close(self):
        self.c.close()


SCHEMA = [
    """CREATE TABLE IF NOT EXISTS products(
        id TEXT PRIMARY KEY, aisle TEXT NOT NULL DEFAULT 'sausages', name TEXT NOT NULL, brand TEXT NOT NULL,
        shop TEXT NOT NULL, url TEXT NOT NULL, ingredient TEXT NOT NULL DEFAULT 'pork', active INTEGER NOT NULL DEFAULT 1)""",
    """CREATE TABLE IF NOT EXISTS snapshots(
        id SERIAL_PK, product_id TEXT NOT NULL REFERENCES products(id), checked_at TEXT NOT NULL,
        price REAL, pack_g INTEGER, pct REAL, offer TEXT NOT NULL DEFAULT '', in_stock INTEGER NOT NULL DEFAULT 1,
        source TEXT NOT NULL, status TEXT NOT NULL, note TEXT NOT NULL DEFAULT '')""",
    "CREATE INDEX IF NOT EXISTS snap_prod ON snapshots(product_id, checked_at)",
    """CREATE TABLE IF NOT EXISTS changes(
        id SERIAL_PK, product_id TEXT NOT NULL REFERENCES products(id), field TEXT NOT NULL,
        old_value TEXT NOT NULL, new_value TEXT NOT NULL, seen_at TEXT NOT NULL)""",
    """CREATE TABLE IF NOT EXISTS runs(
        id SERIAL_PK, started_at TEXT NOT NULL, finished_at TEXT, ok INTEGER DEFAULT 0, held INTEGER DEFAULT 0,
        failed INTEGER DEFAULT 0, blocked INTEGER DEFAULT 0, detail TEXT NOT NULL DEFAULT '')""",
    """CREATE TABLE IF NOT EXISTS users(
        id SERIAL_PK, email TEXT UNIQUE NOT NULL, pw_hash TEXT NOT NULL, created_at TEXT NOT NULL,
        diary_consent_at TEXT, suggestions INTEGER NOT NULL DEFAULT 0, marketing INTEGER NOT NULL DEFAULT 0)""",
    """CREATE TABLE IF NOT EXISTS sessions(
        token_hash TEXT PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE, expires_at TEXT NOT NULL)""",
    """CREATE TABLE IF NOT EXISTS diary(
        id SERIAL_PK, user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE, day TEXT NOT NULL,
        meal TEXT NOT NULL, food TEXT NOT NULL, cost REAL, kcal INTEGER, created_at TEXT NOT NULL)""",
    "CREATE INDEX IF NOT EXISTS diary_user ON diary(user_id, day)",
    """CREATE TABLE IF NOT EXISTS images(
        key TEXT PRIMARY KEY, status TEXT NOT NULL, data BLOB_T, mime TEXT, width INTEGER, height INTEGER,
        source TEXT, source_url TEXT, credit TEXT, licence TEXT, code TEXT, detail TEXT NOT NULL DEFAULT '',
        sha TEXT NOT NULL DEFAULT '', tried_at TEXT NOT NULL, fetched_at TEXT)""",
    """CREATE TABLE IF NOT EXISTS messages(
        id SERIAL_PK, created_at TEXT NOT NULL, topic TEXT NOT NULL, name TEXT NOT NULL DEFAULT '', email TEXT NOT NULL DEFAULT '',
        product TEXT NOT NULL DEFAULT '', body TEXT NOT NULL, handled INTEGER NOT NULL DEFAULT 0)""",
    """CREATE TABLE IF NOT EXISTS resets(
        token_hash TEXT PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE, expires_at TEXT NOT NULL)""",
]


def migrate(db):
    pk = "SERIAL PRIMARY KEY" if PG else "INTEGER PRIMARY KEY AUTOINCREMENT"
    for s in SCHEMA:
        db.q(s.replace("SERIAL_PK", pk).replace("BLOB_T", "BYTEA" if PG else "BLOB"))
    if PG:
        # REAL is a 4-byte float in Postgres (1.79 comes back as 1.7899999). Store money and percentages exactly enough.
        for table, col in (("snapshots", "price"), ("snapshots", "pct"), ("diary", "cost")):
            r = db.one("SELECT data_type FROM information_schema.columns WHERE table_name=%s AND column_name=%s", (table, col))
            if r and r["data_type"] == "real":
                db.q(f"ALTER TABLE {table} ALTER COLUMN {col} TYPE DOUBLE PRECISION USING round({col}::numeric, 2)")


def seed(db, path, aisle="sausages", ingredient="pork"):
    """Load the hand-checked products once. Never overwrites engine data."""
    items = json.load(open(path))
    for x in items:
        if db.one("SELECT id FROM products WHERE id=%s", (x["id"],)):
            continue
        pct = x["pct"] if "pct" in x else x["pork"]
        db.q("INSERT INTO products(id,aisle,name,brand,shop,url,ingredient) VALUES(%s,%s,%s,%s,%s,%s,%s)",
             (x["id"], aisle, x["name"], x["brand"], x["shop"], x["url"], ingredient))
        in_stock = 0 if ("out of stock" in x["note"].lower() or "not available" in x["note"].lower()) else 1
        db.q("""INSERT INTO snapshots(product_id,checked_at,price,pack_g,pct,offer,in_stock,source,status,note)
                VALUES(%s,%s,%s,%s,%s,%s,%s,'manual','ok',%s)""",
             (x["id"], x["checked"] + "T12:00:00+00:00", x["price"], x["packG"], pct, x["offer"], in_stock, x["note"]))


def seed_all(db):
    """Every aisle that has a data file."""
    from . import aisles as A
    for slug, a in A.AISLES.items():
        path = os.path.join(A.DATA, a["file"])
        if os.path.exists(path):
            seed(db, path, slug, a["ingredient"])


def current(db):
    """Latest published (status ok) values for every active product."""
    rows = db.q("""SELECT p.id,p.aisle,p.name,p.brand,p.shop,p.url,s.checked_at,s.price,s.pack_g,s.pct,s.offer,s.in_stock,s.source,s.note
        FROM products p JOIN snapshots s ON s.id=(SELECT s2.id FROM snapshots s2 WHERE s2.product_id=p.id AND s2.status='ok'
        ORDER BY s2.checked_at DESC, s2.id DESC LIMIT 1) WHERE p.active=1""")
    return rows
