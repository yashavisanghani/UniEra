# START HERE

This is the complete project. Everything is already in place — you only have to
start MySQL and double-click one file.

---

## Tomorrow, in order

### 1. Start MySQL in XAMPP

Open the XAMPP control panel and press **Start** next to MySQL. Nothing else in
XAMPP needs to be running (Apache can stay off).

### 2. Double-click `start.bat`

It checks your setup, installs anything missing, starts both servers, and opens
the two browser windows you need. The first run takes about two minutes because
it downloads the frontend packages; after that it is about fifteen seconds.

If it stops and prints a list of problems, nothing was started — fix what it
names and run it again. The usual cause is MySQL not running.

### 3. Put the two browser windows side by side

| Left half of screen | Right half |
|---|---|
| `localhost:5173/portal` — student | `localhost:5173/admin` — counsellor desk |

**Check both show a green ● Live at the top right.** That is the single most
important thing on screen before you begin. If either says Offline, the backend
is not running — look at the backend window for an error.

### 4. Load the sample reviews (once, optional)

```bat
cd uniera-backend
python seed_reviews.py
```

Adds 14 sample reviews so the reviews page is not empty. Remove them with
`python seed_reviews.py --clear`. Like the outcome figures, these are demo
records — say so if anyone asks.

### 5. Read `DEMO_SCRIPT.md`

Twelve minutes, in order, with the words for the moment that matters.

---

## If you would rather type the commands

```bat
cd uniera-backend
pip install -r requirements.txt
python migrate_realtime.py
python app.py
```

In a second terminal:

```bat
cd uniera-frontend
npm install
npm run dev
```

Then open `localhost:5173/portal` and `localhost:5173/admin`.

`python migrate_realtime.py` only needs running once ever, and is harmless to
repeat.

---

## Checking without starting anything

```bat
python preflight.py
```

Prints each thing it checks and ends with READY or NOT READY. It only looks —
it never changes your data. Run this first if anything feels wrong.

---

## The four things that could go wrong

**`start.bat` says Python or Node was not found.**
They are not on your PATH. Open a terminal where `python --version` and
`node --version` both work, and run the commands in the section above instead.

**preflight says tables are missing.**
Import `database/01_core_tables_reference.sql` then
`database/02_sample_data_fresh_install_only.sql` in phpMyAdmin, into a database
called `uniera`.

**preflight says the migration is not applied.**
`cd uniera-backend` then `python migrate_realtime.py`.

**The Live dot says Offline during the demo.**
The backend stopped. Restart it — the browsers reconnect by themselves within
three seconds, you do not need to refresh anything.

---

## One thing to know while demonstrating

The backend no longer restarts automatically when a file changes. That is
deliberate: the auto-restart cuts the live connections that the whole demo rests
on. If you edit backend code, stop and restart it yourself.

---

## What is in this folder

| | |
|---|---|
| `START_HERE.md` | this file |
| `DEMO_SCRIPT.md` | what to say, in order, for twelve minutes |
| `LIVE_UPDATES.md` | how the live push works, for the questions about it |
| `REALTIME_CHANGES.md` | the exchange-rate feed and data provenance |
| `README.md` | the original project readme |
| `start.bat` | starts everything |
| `preflight.py` | checks everything without starting anything |
| `uniera-backend/` | Flask API |
| `uniera-frontend/` | React app |
| `database/` | schema and reference data |
