"""Server-sent events: push changes to open browsers instead of making them poll.

When a counsellor verifies a document or moves an application forward, the
student's portal has no way to know unless it asks again. Polling every few
seconds is wasteful and still looks laggy. Instead each open page holds one
long-lived HTTP connection here, and the server writes to it the moment
something happens.

Deliberately in-process and dependency-free: a dict of subscriber queues, one
per open page. That is the right size for a single Flask instance. A deployment
behind several workers would move this to Redis pub/sub, and only this file
would change — the routes and the browser code stay as they are.

Topics
    user:<id>   events for one student
    staff       events for anyone logged in at the consultancy desk
"""
import datetime
import json
import queue
import threading

# topic -> set of subscriber queues
_subs = {}
_lock = threading.Lock()

# a slow or dead browser must never block a request thread, so each subscriber
# gets a small bounded queue and we drop rather than wait
QUEUE_SIZE = 50
HEARTBEAT_SECONDS = 15


def subscribe(topics):
    """Register one queue against several topics. Returns the queue."""
    q = queue.Queue(maxsize=QUEUE_SIZE)
    with _lock:
        for t in topics:
            _subs.setdefault(t, set()).add(q)
    return q


def unsubscribe(topics, q):
    with _lock:
        for t in topics:
            subs = _subs.get(t)
            if not subs:
                continue
            subs.discard(q)
            if not subs:
                _subs.pop(t, None)


def publish(topic, event, data=None):
    """Fan an event out to everyone listening on `topic`. Never raises."""
    payload = {
        "event": event,
        "data": data or {},
        "at": datetime.datetime.now().isoformat(timespec="seconds"),
    }
    with _lock:
        targets = list(_subs.get(topic, ()))
    for q in targets:
        try:
            q.put_nowait(payload)
        except queue.Full:
            pass            # that browser is not keeping up; skip it
    return len(targets)


def listener_count(topic=None):
    with _lock:
        if topic is not None:
            return len(_subs.get(topic, ()))
        return sum(len(s) for s in _subs.values())


def _frame(payload):
    return (
        f"event: {payload['event']}\n"
        f"data: {json.dumps(payload, ensure_ascii=False)}\n\n"
    )


def stream(topics):
    """Generator of SSE frames for the given topics.

    Sends a comment line every HEARTBEAT_SECONDS so that proxies and idle
    timeouts do not quietly drop the connection, and so the browser can tell
    the difference between "nothing has happened" and "the server is gone".
    """
    q = subscribe(topics)
    try:
        # tell the browser how soon to come back if the connection drops,
        # then confirm the stream is open so the UI can show it as live
        yield "retry: 3000\n\n"
        yield _frame({
            "event": "connected",
            "data": {"topics": topics},
            "at": datetime.datetime.now().isoformat(timespec="seconds"),
        })
        while True:
            try:
                yield _frame(q.get(timeout=HEARTBEAT_SECONDS))
            except queue.Empty:
                yield ": ping\n\n"
    except GeneratorExit:
        pass
    finally:
        unsubscribe(topics, q)


# ------------------------------------------------------------------ helpers
# Small wrappers so route code reads as intent rather than topic strings.

def to_student(user_id, event, data=None):
    if user_id:
        return publish(f"user:{user_id}", event, data)
    return 0


def to_staff(event, data=None):
    return publish("staff", event, data)
