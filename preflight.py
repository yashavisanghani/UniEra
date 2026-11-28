"""Check everything is ready before the demo. Run it, read the last line.

    python preflight.py

Reports each thing it checks and ends with READY or NOT READY. Nothing here
changes your data — it only looks.
"""
import importlib
import os
import socket
import sys
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "uniera-backend"))

OK, BAD, WARN = "  [ok]  ", "  [FAIL]", "  [warn]"
problems = []
warnings = []


def check(label, fn, fatal=True):
    try:
        detail = fn()
        print(f"{OK} {label}" + (f" — {detail}" if detail else ""))
        return True
    except Exception as e:
        msg = f"{label}: {e}"
        if fatal:
            problems.append(msg)
            print(f"{BAD} {msg}")
        else:
            warnings.append(msg)
            print(f"{WARN} {msg}")
        return False


def python_version():
    v = sys.version_info
    if v < (3, 9):
        raise RuntimeError(f"Python {v.major}.{v.minor} is too old; 3.9+ needed")
    return f"Python {v.major}.{v.minor}.{v.micro}"


def packages():
    missing = [m for m in ("flask", "flask_cors", "mysql.connector", "werkzeug", "itsdangerous")
               if not _importable(m)]
    if missing:
        raise RuntimeError("missing: " + ", ".join(missing)
                           + "  →  pip install -r uniera-backend/requirements.txt")
    return "flask, flask-cors, mysql-connector, werkzeug, itsdangerous"


def _importable(name):
    try:
        importlib.import_module(name)
        return True
    except ImportError:
        return False


def mysql_running():
    s = socket.socket()
    s.settimeout(2)
    try:
        s.connect(("127.0.0.1", 3306))
    except OSError:
        raise RuntimeError("nothing is listening on port 3306  "
                           "\u2192  open XAMPP and press Start next to MySQL") from None
    finally:
        s.close()
    return "MySQL is listening on 3306"


def database():
    from db import db
    conn = db()
    cur = conn.cursor()
    cur.execute("SELECT DATABASE()")
    name = cur.fetchone()[0]
    cur.close()
    conn.close()
    if not name:
        raise RuntimeError("connected, but no database selected — check DB_NAME in db.py")
    return f"connected to `{name}`"


def tables():
    from db import db
    conn = db()
    cur = conn.cursor()
    cur.execute("SHOW TABLES")
    names = {r[0] for r in cur.fetchall()}
    cur.close()
    conn.close()
    need = {"universities", "cities", "scholarships", "applications", "signup", "app_settings"}
    missing = need - names
    if missing:
        raise RuntimeError("missing tables: " + ", ".join(sorted(missing))
                           + "  →  import database/01 and 02 SQL files in phpMyAdmin")
    return f"{len(names)} tables"


def migration():
    from db import db, table_columns
    conn = db()
    cur = conn.cursor(dictionary=True)
    cols = table_columns(cur, "universities")
    scols = table_columns(cur, "scholarships")
    cur.close()
    conn.close()
    missing = []
    if "fees_verified_on" not in cols:
        missing.append("universities.fees_verified_on")
    if "verified_on" not in scols:
        missing.append("scholarships.verified_on")
    if missing:
        raise RuntimeError("not applied yet  →  cd uniera-backend && python migrate_realtime.py")
    return "data-provenance columns present"


def row_counts():
    from db import db
    conn = db()
    cur = conn.cursor()
    out = []
    for t in ("universities", "cities", "scholarships"):
        cur.execute(f"SELECT COUNT(*) FROM {t}")
        out.append(f"{cur.fetchone()[0]} {t}")
    cur.close()
    conn.close()
    return ", ".join(out)


def sample_outcomes():
    from db import db
    conn = db()
    cur = conn.cursor()
    try:
        cur.execute("SELECT COUNT(*) FROM outcomes")
        n = cur.fetchone()[0]
    finally:
        cur.close()
        conn.close()
    if n:
        raise RuntimeError(f"{n} sample outcome rows are loaded — the home page will label "
                           f"them as sample. To remove: python seed_outcomes.py --clear")
    return "no sample outcome rows"


def fx_feed():
    req = urllib.request.Request("https://api.frankfurter.app/latest?from=AUD&to=INR",
                                 headers={"User-Agent": "UniEra/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=6) as r:
            import json
            rate = json.loads(r.read().decode())["rates"]["INR"]
    except Exception:
        raise RuntimeError("cannot reach it from this network \u2014 the site will show the "
                           "last cached rate with its age, which is the intended "
                           "fallback, so the demo still works") from None
    return f"live rate reachable: 1 A$ = Rs {rate}"


def node_modules():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uniera-frontend", "node_modules")
    if not os.path.isdir(p):
        raise RuntimeError("not installed yet — start.bat installs it, or run: "
                           "cd uniera-frontend && npm install")
    return "frontend dependencies installed"


print("\nUniEra — pre-demo check\n" + "-" * 48)
check("Python version", python_version)
check("Python packages", packages)
if check("MySQL running", mysql_running):
    if check("Database connection", database):
        if check("Core tables", tables):
            check("Migration applied", migration)
            check("Reference data", row_counts)
            check("Sample outcomes", sample_outcomes, fatal=False)
check("Frontend dependencies", node_modules, fatal=False)
check("Exchange-rate feed", fx_feed, fatal=False)

print("-" * 48)
if problems:
    print("\nNOT READY — fix these first:\n")
    for p in problems:
        print("  *", p)
    sys.exit(1)

if warnings:
    print("\nREADY, with notes:\n")
    for w in warnings:
        print("  *", w)
    print("\n  (warnings do not stop the demo — the offline fallback covers the rate feed)")
else:
    print("\nREADY. Run start.bat.")
