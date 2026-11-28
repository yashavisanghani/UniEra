"""Live AUD -> INR exchange rate.

The rate used by the currency switcher is fetched from a public central-bank
feed rather than typed into the database by hand. It is cached in app_settings
together with the time it was fetched and the provider it came from, so:

  * the site never waits on the network to render a price,
  * a presentation with no internet still shows a real rate, labelled with the
    date it was last fetched rather than silently pretending to be current,
  * staff can still override the rate by hand from the consultancy desk, and
    the override is marked as such.

No API key and no extra dependency: both providers are free and we use urllib.
"""
import datetime
import json
import threading
import urllib.error
import urllib.request

from db import db, get_setting, set_setting, DEFAULT_AUD_TO_INR

# How old a cached rate may be before we go and refresh it.
TTL_MINUTES = 60
# How long we are willing to wait for a provider before giving up.
TIMEOUT_SECONDS = 4

SETTING_RATE = "aud_to_inr"
SETTING_FETCHED = "fx_fetched_at"
SETTING_SOURCE = "fx_source"

# Tried in order. Each returns the number of rupees one Australian dollar buys.
PROVIDERS = [
    ("European Central Bank (via Frankfurter)",
     "https://api.frankfurter.app/latest?from=AUD&to=INR",
     lambda d: float(d["rates"]["INR"])),
    ("Open Exchange Rates API",
     "https://open.er-api.com/v6/latest/AUD",
     lambda d: float(d["rates"]["INR"])),
]

_lock = threading.Lock()


def _now():
    return datetime.datetime.now(datetime.timezone.utc)


def _parse_ts(text):
    if not text:
        return None
    try:
        ts = datetime.datetime.fromisoformat(str(text))
    except ValueError:
        return None
    return ts if ts.tzinfo else ts.replace(tzinfo=datetime.timezone.utc)


def _fetch_once(url, pick):
    req = urllib.request.Request(url, headers={"User-Agent": "UniEra/1.0"})
    with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
        rate = pick(json.loads(resp.read().decode("utf8")))
    # A sane AUD->INR rate is nowhere near these bounds; anything outside them
    # means the provider changed its response shape, so we reject it rather
    # than writing nonsense into the database.
    if not 30 < rate < 100:
        raise ValueError(f"implausible rate {rate}")
    return round(rate, 4)


def fetch_live_rate():
    """Try each provider in turn. Returns (rate, source) or (None, error text)."""
    errors = []
    for name, url, pick in PROVIDERS:
        try:
            return _fetch_once(url, pick), name
        except (urllib.error.URLError, OSError, ValueError, KeyError, TypeError) as e:
            errors.append(f"{name}: {type(e).__name__}")
    return None, "; ".join(errors) or "no provider reachable"


def read_cached(cur):
    """Whatever is in the database right now, with its age."""
    try:
        rate = float(get_setting(cur, SETTING_RATE, DEFAULT_AUD_TO_INR))
    except (TypeError, ValueError):
        rate = DEFAULT_AUD_TO_INR
    fetched = _parse_ts(get_setting(cur, SETTING_FETCHED, None))
    source = get_setting(cur, SETTING_SOURCE, "Default value shipped with the system")
    age = None if fetched is None else int((_now() - fetched).total_seconds() // 60)
    return {
        "rate": rate,
        "source": source,
        "fetched_at": fetched.isoformat() if fetched else None,
        "age_minutes": age,
        "is_stale": age is None or age > TTL_MINUTES,
    }


def store_rate(cur, rate, source):
    set_setting(cur, SETTING_RATE, rate)
    set_setting(cur, SETTING_FETCHED, _now().isoformat(timespec="seconds"))
    set_setting(cur, SETTING_SOURCE, source)


def refresh(force=False):
    """Fetch and store a new rate. Returns the resulting state dict.

    Safe to call from anywhere: it opens its own connection and never raises.
    """
    # A background refresh may already hold the lock. A forced refresh (someone
    # pressed the button) waits for it rather than reporting a spurious
    # failure; an automatic one just skips this round.
    if force:
        got = _lock.acquire(timeout=TIMEOUT_SECONDS * len(PROVIDERS) + 2)
    else:
        got = _lock.acquire(blocking=False)
    if not got:
        return None
    conn = None
    try:
        conn = db()
        cur = conn.cursor(dictionary=True)
        current = read_cached(cur)
        if not force and not current["is_stale"]:
            cur.close()
            return current

        rate, source = fetch_live_rate()
        if rate is None:
            current["last_error"] = source
            cur.close()
            return current

        store_rate(cur, rate, source)
        conn.commit()
        state = read_cached(cur)
        cur.close()
        return state
    except Exception as e:                                  # never break a page
        return {"error": f"{type(e).__name__}: {e}"}
    finally:
        if conn is not None:
            try:
                conn.close()
            except Exception:
                pass
        _lock.release()


def refresh_in_background():
    """Kick off a refresh without making the caller wait for the network."""
    threading.Thread(target=refresh, kwargs={"force": False}, daemon=True).start()


def describe(cur):
    """The payload the front end needs to label the rate honestly."""
    state = read_cached(cur)
    if state["is_stale"]:
        refresh_in_background()         # next page load will have a fresh one

    age = state["age_minutes"]
    if state["fetched_at"] is None:
        label = "default rate — not yet fetched"
    elif age < 2:
        label = "live, just updated"
    elif age < 60:
        label = f"live, updated {age} min ago"
    elif age < 60 * 24:
        label = f"cached, updated {age // 60} h ago"
    else:
        label = f"cached, updated {age // (60 * 24)} d ago"

    state["label"] = label
    state["is_live"] = age is not None and age <= TTL_MINUTES
    return state
