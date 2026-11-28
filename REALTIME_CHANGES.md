# Real-time data & provenance — what changed and why

This answers the review feedback that the system was "all dummy data, nothing
real-time, just calling the database". **The code changes are already in this
folder** — you only have to run one migration (step 2 below).

---

## Run it

### 1. Backend dependencies and database

Start MySQL in XAMPP, then:

```bat
cd uniera-backend
pip install -r requirements.txt
```

### 2. Run the migration — once

```bat
python migrate_realtime.py
```

This adds four columns and fills them in:

| Table | Column | Why |
|---|---|---|
| `universities` | `data_source`, `fees_verified_on` | every fee traces to the official page it came from, and the date it was checked |
| `scholarships` | `source_url`, `verified_on` | same, for scholarships |
| `outcomes` | `is_sample` | marks the rows `seed_outcomes.py` invents, so the home page can label them |

Running it twice is harmless — every step checks first.

### 3. Start the backend

```bat
python app.py
```

Check <http://127.0.0.1:5000/public/fx>. You should see something like:

```json
{"aud_to_inr": 57.42, "is_live": true,
 "label": "live, just updated",
 "source": "European Central Bank (via Frankfurter)",
 "updated_at": "2026-10-25T11:20:14+00:00"}
```

If `is_live` is `false` and the source reads "Default value shipped with the
system", the machine could not reach the feed. That is not a failure — the site
keeps working on the cached rate and says how old it is. Try a connection
without a proxy or college firewall.

### 4. Start the frontend

```bat
cd uniera-frontend
npm install
npm run dev
```

Scroll to the bottom of any public page. The footer now reads:

> ● 1 A$ = ₹57.42 · live, updated 3 min ago · European Central Bank (via Frankfurter) · **refresh**

Click **refresh** and the rate is pulled from the provider there and then.

### 5. Decide about the sample outcomes

The home-page success figures come from `seed_outcomes.py`, which invents
students. After the migration those rows are flagged and the page carries a
visible "Sample data" notice, so showing them is honest.

To remove them instead:

```bat
python seed_outcomes.py --clear
```

The section then reports only what is actually live on the platform.

---

## What changed in the code

**New — `uniera-backend/fx.py`**
Fetches AUD→INR from the European Central Bank feed, caches it in
`app_settings` with the time it arrived and the provider it came from. Two
providers are tried in turn; a rate outside sane bounds is rejected rather than
written to the database. No API key and no new dependency.

**`uniera-backend/routes_portal.py`**
`/public/fx` answers from the cache (so no page ever waits on the network) and
reports the rate's source and age. New `POST /public/fx/refresh` fetches it
synchronously — that is what the footer button calls. `/public/success` now
reports whether its figures rest on sample or real records.

**`uniera-backend/routes_admin.py`**
A rate typed in by staff is stored as "Set manually by consultancy staff", so a
manual override can never be presented as the live feed.

**`uniera-frontend/src/currency.jsx`**
Carries the rate's source, age and live/cached state through the app, and adds
the `FxStatus` badge with its refresh button.

**`uniera-frontend/src/components/Layout.jsx`** — puts that badge in the footer.

**`uniera-frontend/src/components/SuccessStats.jsx`** — adds the sample-data notice.

**`uniera-frontend/src/pages/CostEstimator.jsx`** — every estimate now prints
when it was computed and at what rate.

---

## If you are asked

**"The exchange rate is just a number in your database."**
It is fetched from the European Central Bank feed and cached with the timestamp
it arrived. The footer shows the source and the age, and the refresh button
pulls it again live. It is cached rather than fetched per page view because a
page should not wait on somebody else's server to render a price — and if the
network is down the site keeps working on the last known rate and says so,
rather than silently showing a stale number as if it were current.

**"Your university fees are hard-coded."**
They are maintained reference data, and that is deliberate. Universities publish
fees once a year in a PDF; scraping them continuously would be less reliable,
not more. Every row stores the official page it came from and the date it was
last verified, and both are shown in the interface. The claim is "sourced and
dated", and the UI can prove it.

**"It is just CRUD — you're only calling the database."**
The eligibility result, the cost estimate, the EMI and the chatbot's answer
selection are computed per request from the student's own inputs. Pick any
percentage and IELTS band and the result changes, including the gap to each
requirement — a stored answer cannot do that.

**"Your success rates are made up."**
They were sample records, and that was a fair hit. The page now states on its
face that they are sample data, and they can be cleared with one command. What
is real is the live pipeline count, computed from the actual applications in the
database.
