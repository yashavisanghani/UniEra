# Live updates — how it works

The student portal and the counsellor desk each hold one open connection to the
server. When a counsellor verifies a document or moves an application forward,
the server writes to that connection and the student's page reacts immediately.
No polling, no refresh button.

## The pieces

| File | Role |
|---|---|
| `uniera-backend/events.py` | In-process pub/sub. Topics are `user:<id>` and `staff`. Each open page gets a bounded queue; a slow browser is skipped rather than allowed to block a request thread. |
| `uniera-backend/routes_portal.py` | `GET /events/stream?user_id=7&staff=1` — the SSE endpoint. `GET /events/health` reports how many browsers are connected. |
| `uniera-backend/workflow.py` | `notify()` and `add_history()` publish as well as writing to the database, so every existing status change already pushes. |
| `uniera-backend/routes_applications.py` | Publishes to the desk when a student submits. |
| `uniera-frontend/src/live.jsx` | `LiveProvider`, `useLive`, `useLiveRefresh`, `LiveDot` and the toast stack. |

Mounted in `PortalLayout` (student) and `AdminLayout` (desk). The portal
Dashboard, the student's Applications list, the desk Dashboard and the desk
Applications list all refetch themselves when an event arrives.

## Why Server-Sent Events rather than WebSockets

The traffic is one-directional — server to browser. SSE runs over ordinary HTTP,
reconnects by itself, needs no extra dependency and no separate handshake.
WebSockets earn their complexity when the browser also has to push continuously,
which nothing here does.

## Why it is in-process

A dict of queues is the right size for a single Flask instance, which is what
this runs on. Behind several workers it would move to Redis pub/sub, and only
`events.py` would change: the routes and the browser talk to it through
`to_student()`, `to_staff()`, `stream()` and `listener_count()`.

## Delivery guarantees

None, deliberately. The push is a convenience; the record is the row in
`notifications`. If a browser is closed, slow, or offline, it simply sees the
notification on its next page load. That is why `notify()` writes to the
database first and publishes second.

## Two things that matter when running it

`app.py` now starts with `threaded=True` and `use_reloader=False`:

* **threaded** — each open stream occupies a request thread for as long as the
  page is open. Without this, one open portal page would block the whole server.
* **no reloader** — the debug reloader restarts the process whenever a file
  changes, which cuts every open stream. The cost is that you have to restart
  the backend yourself after editing backend code.

## Checking it is working

With the backend running and a portal page open:

```
http://localhost:5000/events/health
→ {"listeners": 2, "staff": 1}
```

In the browser's Network tab, `events/stream` shows as a single request that
stays open and never repeats. That is the proof it is not polling.
