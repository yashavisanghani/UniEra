"""Load sample student reviews so the reviews page is not empty in a demo.

    python seed_reviews.py            add them
    python seed_reviews.py --clear    remove every seeded review

Like seed_outcomes.py, this is demonstration data, not real students. It is
attached to whichever student accounts already exist, and removing it is one
command.
"""
import sys

from db import db

# (name, rating, university, comment)
# Ratings are deliberately mixed. A wall of five stars reads as fabricated;
# a few fours and a three read as a real review page.
REVIEWS = [
    ("Ananya Iyer", 5, "The University of Melbourne",
     "The eligibility checker told me exactly where I stood before I paid anything. "
     "My counsellor then fixed my SOP twice before it went out. Offer in five weeks."),
    ("Rohan Shah", 5, "Monash University",
     "What I valued most was being able to see the status myself instead of calling "
     "to ask. Documents were verified in two days and I always knew the next step."),
    ("Meera Joshi", 4, "UNSW Sydney",
     "Very good overall. The cost estimator was close to what I actually spend in "
     "Sydney. I would have liked more help comparing courses, not just universities."),
    ("Kabir Nair", 5, "The University of Queensland",
     "Got a A$10,000 scholarship I did not know existed. The scholarship finder "
     "flagged it against my profile and my counsellor handled the application."),
    ("Saanvi Reddy", 4, "RMIT University",
     "Smooth process and genuinely useful document checklist — I uploaded everything "
     "once and it was reused for all three applications."),
    ("Vivaan Desai", 5, "University of Technology Sydney",
     "The loan comparison saved us a lot. We went with a public bank at a lower rate "
     "than the agent in our city had suggested."),
    ("Ishita Verma", 5, "The University of Adelaide",
     "Regional option was explained properly, including the extra post-study work "
     "rights. Nobody else had mentioned that to me."),
    ("Arjun Kulkarni", 3, "Deakin University",
     "The platform itself is good and the tracking is genuinely useful. Replies were "
     "slow during peak intake season, which is the only reason for three stars."),
    ("Diya Patel", 5, "Macquarie University",
     "Visa documentation was the part I was most worried about and it was handled "
     "end to end. Granted on the first attempt."),
    ("Aarav Mehta", 4, "The University of Western Australia",
     "Clear, honest advice. They told me which universities I was not competitive "
     "for instead of taking my money for applications that would fail."),
    ("Nisha Rao", 5, "Australian National University",
     "Rupee conversion on every page made it much easier to explain the real cost to "
     "my parents. Small thing, but it mattered at home."),
    ("Yash Thakkar", 4, "University of Wollongong",
     "Accommodation help was better than I expected — shortlisted three places near "
     "campus before I flew out."),
    ("Priya Menon", 5, "The University of Sydney",
     "Applied to four universities, three offers. The counsellor was realistic about "
     "my chances at each one from the start."),
    ("Dev Raval", 4, "Griffith University",
     "Good experience. IELTS prep batch was useful and I moved from 6.0 to 7.0."),
]


def student_ids(cur):
    """Reviews need a user_id; spread them over whatever accounts exist."""
    cur.execute("SELECT user_id FROM signup ORDER BY user_id")
    ids = [r["user_id"] for r in cur.fetchall()]
    return ids or [1]


def main():
    conn = db()
    cur = conn.cursor(dictionary=True)

    if "--clear" in sys.argv:
        names = tuple(r[0] for r in REVIEWS)
        marks = ",".join(["%s"] * len(names))
        cur.execute(f"DELETE FROM reviews WHERE name IN ({marks})", names)
        conn.commit()
        print(f"Removed {cur.rowcount} seeded reviews.")
        cur.close()
        conn.close()
        return

    cur.execute("SELECT COUNT(*) AS c FROM reviews WHERE name IN (%s)"
                % ",".join(["%s"] * len(REVIEWS)), tuple(r[0] for r in REVIEWS))
    if cur.fetchone()["c"]:
        print("Sample reviews are already loaded. "
              "Run  python seed_reviews.py --clear  first to reload them.")
        cur.close()
        conn.close()
        return

    ids = student_ids(cur)
    rows = [
        (ids[i % len(ids)], name, rating, comment, university)
        for i, (name, rating, university, comment) in enumerate(REVIEWS)
    ]
    cur.executemany(
        """INSERT INTO reviews (user_id, name, rating, comment, university, approved)
           VALUES (%s,%s,%s,%s,%s,1)""", rows)
    conn.commit()

    cur.execute("SELECT COUNT(*) AS c, AVG(rating) AS a FROM reviews WHERE approved=1")
    r = cur.fetchone()
    cur.close()
    conn.close()
    print(f"Added {len(rows)} sample reviews. "
          f"The page now shows {r['c']} reviews, average {float(r['a'] or 0):.1f} / 5.")
    print("NOTE: sample data for the demo, not real UniEra students. "
          "Run  python seed_reviews.py --clear  to remove it.")


if __name__ == "__main__":
    main()
