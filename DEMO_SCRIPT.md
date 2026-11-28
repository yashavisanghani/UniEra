# Demo script — external presentation

Twelve minutes, built around the one thing a static website cannot do.

## Before you start

```bat
cd uniera-backend
python migrate_realtime.py      ← only if you have not run it before
python app.py
```

```bat
cd uniera-frontend
npm run dev
```

**Set up two browser windows side by side, each about half the screen:**

| Left | Right |
|---|---|
| `http://localhost:5173/portal` — logged in as a student | `http://localhost:5173/admin` — logged in as a counsellor |

Check the top-right of **both** windows says **● Live** in green before you begin.
That is the single most important thing on screen. If it says Offline, the
backend is not running.

Open a third tab on the public home page for the parts that do not need the portal.

---

## 1. Open with the live connection (30 seconds)

Point at the green **Live** dot in both windows.

> "Both of these pages are holding an open connection to the server. Nothing
> here polls, and nothing needs refreshing — the server pushes changes to the
> browser as they happen. You'll see that in a second."

Do not explain the technology yet. Show it first.

## 2. The moment that sells it (90 seconds)

**In the right window (counsellor desk):** open Applications, pick one, and
change its status — verify a document or move it to the next stage.

**Say nothing. Point at the left window.**

The student's screen shows a notification toast, the bell count goes up, the
journey strip advances, and the status badge changes — with nobody touching it.

> "I changed nothing on the student's side. The counsellor acted, and the
> student's screen updated in about a tenth of a second. That's a Server-Sent
> Events stream: one long-lived HTTP connection per open page, and the server
> writes to it when a status changes."

**Then do the reverse.** In the student window, submit an application. The
counsellor desk toasts "New application received" and its dashboard counters go
up on their own.

> "It works both ways. The desk sees work arrive without anyone refreshing."

If someone asks why not WebSockets: this traffic is one-directional —
server to browser — and SSE reconnects by itself, runs over plain HTTP and needs
no extra dependency. WebSockets would be the right call if the browser also had
to push continuously.

## 3. The live exchange rate (60 seconds)

Scroll to the footer on any public page:

> ● 1 A$ = ₹57.42 · live, updated 3 min ago · European Central Bank · refresh

Click **refresh** in front of them.

> "That rate comes from the European Central Bank feed. It's cached with the
> time it arrived, because a page shouldn't wait on somebody else's server to
> render a price. If the network is down, the site keeps working on the last
> rate and tells you how old it is instead of pretending it's current."

Then open the Cost Estimator, calculate, and switch to ₹. Point at the line
under the total: it prints the time it was computed and the exact rate used.

## 4. Let them pick the numbers (90 seconds)

Open the Eligibility Checker and ask the examiner for a percentage and an IELTS
band. Enter theirs.

> "Pick any numbers you like."

The result changes, and it shows the *gap* against each requirement, per tier —
not a yes or no.

> "This is computed per request against the entry criteria in the database. A
> stored answer couldn't do this — change one number and every line moves."

This is the answer to "it's just CRUD". Do not say that phrase; just demonstrate it.

## 5. Where the data comes from (60 seconds)

Open a university detail page and point at the source link and verified date.

> "Fees are reference data, and that's deliberate — universities publish them
> once a year in a PDF, so scraping them continuously would be less reliable,
> not more. Every row stores the official page it came from and the date we
> last checked it, and both are on screen. What genuinely has to be live is the
> exchange rate, and that is live."

If the home-page success figures are still showing, point at the "Sample data"
notice yourself before anyone asks.

> "These are sample records loaded for demonstration, and the page says so.
> The real figure is the live pipeline count below it."

Owning that before they find it is worth more than hiding it.

## 6. Close (30 seconds)

> "Three roles on one database, nine modules, a live update channel, and every
> figure on screen either computed now, traceable to a dated source, or labelled
> as sample."

---

## If something goes wrong

**The Live dot says Offline.** The backend stopped. Restart `python app.py`.
The browsers reconnect by themselves within three seconds — you do not need to
refresh anything.

**The rate refresh fails.** Expected without internet. Point at it:
"no connection right now, so it's serving the last rate it fetched and telling
you how old it is — that's the fallback working."

**A page errors.** Reload it. The live connection re-establishes on load.

**Note:** the backend no longer auto-restarts when you edit a file (the reloader
is off so it cannot cut the live connections). If you change backend code, stop
and restart it yourself.

---

## Questions you should expect

**"Is this actually real-time or are you polling?"**
Open the browser's Network tab and show the single `events/stream` request
sitting open with no repeats. Or hit `http://localhost:5000/events/health`,
which reports how many browsers are connected right now.

**"What happens with 1000 users?"**
The subscriber registry is in-process, which is right for one Flask instance.
Behind several workers it would move to Redis pub/sub — and only `events.py`
would change, because the routes and the browser code talk to it through four
functions.

**"What if the connection drops?"**
EventSource retries automatically; the server tells it to come back after three
seconds. Meanwhile every notification is still written to the `notifications`
table, so nothing is lost — the push is a convenience, not the record.

**"Is the data real?"**
Covered in section 5. The honest split is: live (exchange rate, all computed
results, application status), maintained reference data (universities, cities,
scholarships — sourced and dated), and sample (demo students, clearly labelled).
