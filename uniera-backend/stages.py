"""Where each student currently is in the UniEra journey.

An application has a *status* (Submitted, Under Review, Visa Granted ...).
A STUDENT has a *stage* — one step further up: it answers "how far has this
person got with us overall?", looking at their profile, payment and the
furthest-along application they have.

Used by the consultancy dashboard (students by stage) and by the seed script
that creates one demo student per stage.
"""

# Ordered journey. Index = how far along the student is.
JOURNEY = [
    {"key": "registered", "label": "Registered",
     "hint": "Created an account, has not filled the enrolment profile yet."},
    {"key": "profile", "label": "Profile Submitted",
     "hint": "Enrolment profile filled in, consultancy fee not paid yet."},
    {"key": "enrolled", "label": "Enrolled",
     "hint": "Package paid, Student Portal unlocked, no application sent yet."},
    {"key": "applied", "label": "Applied",
     "hint": "At least one application is with UniEra counsellors."},
    {"key": "with_university", "label": "With University",
     "hint": "Documents verified and the application is lodged with the university."},
    {"key": "offer", "label": "Offer Received",
     "hint": "The university has made a conditional or unconditional offer."},
    {"key": "accepted", "label": "Offer Accepted",
     "hint": "Offer accepted — moving on to CoE and tuition deposit."},
    {"key": "visa", "label": "Visa Stage",
     "hint": "CoE issued and the subclass 500 visa application is in progress."},
    {"key": "granted", "label": "Visa Granted",
     "hint": "Visa granted — ready to fly."},
]

STAGE_INDEX = {s["key"]: i for i, s in enumerate(JOURNEY)}
STAGE_LABEL = {s["key"]: s["label"] for s in JOURNEY}

# Application status -> the student stage it implies
STATUS_TO_STAGE = {
    "Submitted": "applied",
    "Under Review": "applied",
    "Documents Requested": "applied",
    "Documents Verified": "applied",
    "Sent to University": "with_university",
    "Conditional Offer": "offer",
    "Unconditional Offer": "offer",
    "Offer Accepted": "accepted",
    "CoE Issued": "visa",
    "Visa Lodged": "visa",
    "Visa Granted": "granted",
    "Rejected": "with_university",   # decision came back, student is still at that step
    "Withdrawn": "applied",
}


def stage_from_statuses(statuses):
    """Furthest stage implied by a list of application statuses ('' if none)."""
    best = ""
    best_i = -1
    for st in statuses or []:
        key = STATUS_TO_STAGE.get(st)
        if key and STAGE_INDEX[key] > best_i:
            best, best_i = key, STAGE_INDEX[key]
    return best


def student_stage(has_profile, is_paid, statuses):
    """Work out one student's stage key."""
    from_apps = stage_from_statuses(statuses)
    if from_apps:
        return from_apps
    if is_paid:
        return "enrolled"
    if has_profile:
        return "profile"
    return "registered"


def stage_rows(cur):
    """{user_id: stage_key} for every student, in one pass over the DB."""
    from db import signup_meta
    m = signup_meta(cur)

    cur.execute(f"SELECT {m['id']} AS uid FROM signup")
    stages = {r["uid"]: {"profile": False, "paid": False, "statuses": []} for r in cur.fetchall()}

    cur.execute("SELECT DISTINCT user_id FROM enroll")
    for r in cur.fetchall():
        if r["user_id"] in stages:
            stages[r["user_id"]]["profile"] = True

    cur.execute("""SELECT DISTINCT user_id FROM payments
                   WHERE purpose='Enrollment' AND status='Success'""")
    for r in cur.fetchall():
        if r["user_id"] in stages:
            stages[r["user_id"]]["paid"] = True

    cur.execute("SELECT user_id, status FROM applications")
    for r in cur.fetchall():
        if r["user_id"] in stages:
            stages[r["user_id"]]["statuses"].append(r["status"])

    return {uid: student_stage(v["profile"], v["paid"], v["statuses"]) for uid, v in stages.items()}


def funnel(stage_map):
    """Counts per stage, in journey order, ready for the dashboard chart."""
    counts = {s["key"]: 0 for s in JOURNEY}
    for key in stage_map.values():
        if key in counts:
            counts[key] += 1
    total = sum(counts.values()) or 1
    out = []
    for s in JOURNEY:
        c = counts[s["key"]]
        out.append({**s, "count": c, "percent": round(c * 100 / total)})
    return out
