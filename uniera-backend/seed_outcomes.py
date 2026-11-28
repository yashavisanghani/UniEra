"""Fills the `outcomes` table that powers the Success Rate section on the home page.

Run once (backend folder, with MySQL running):   python seed_outcomes.py

=============================  PLEASE READ  =================================
The rows below are SAMPLE DATA for the demo. They are realistic but they are
NOT real UniEra students, because the consultancy has not placed anyone yet.

Before showing this to a sponsor, pick one:
  * say plainly that the success section is running on sample data while the
    real outcomes are collected, or
  * run  python seed_outcomes.py --clear  to empty the table. The home page
    then hides the whole section instead of showing invented numbers.

Once real students complete their journey, add them with real values (or
insert them from the admin desk) and the percentages recalculate themselves.
=============================================================================
"""
import sys
from db import db

# name, city, year, university, course, level, offer, visa, scholarship AUD,
# scholarship name, placed, employer, job title, salary AUD, quote, featured
ROWS = [
    ("Aditi Sharma", "Ahmedabad", 2023, "University of Technology Sydney",
     "Master of Data Science and Innovation", "Masters", 1, 1, 8000,
     "UTS Business School Dean's Award", 1, "Atlassian", "Data Analyst", 92000,
     "UniEra shortlisted four universities that actually matched my 72%. I had my offer in five weeks.", 1),

    ("Rahul Menon", "Kochi", 2023, "Monash University",
     "Master of Information Technology", "Masters", 1, 1, 10000,
     "Monash International Merit Scholarship", 1, "Telstra", "Software Engineer", 98000,
     "The document checklist was the useful part — nothing came back from the university for re-submission.", 1),

    ("Sneha Patel", "Surat", 2023, "Deakin University",
     "Master of Information Technology", "Masters", 1, 1, 12000,
     "Deakin STEM Scholarship", 1, "Deloitte Australia", "Technology Consultant", 88000,
     "I studied in Geelong, which counted as regional, so I got extra post-study work rights.", 0),

    ("Karan Malhotra", "Delhi", 2023, "University of Queensland",
     "Master of Business Analytics", "Masters", 1, 1, 12000,
     "UQ Vice-Chancellor's Scholarship", 1, "Commonwealth Bank", "Business Analyst", 95000,
     "The loan assistance saved me weeks. The counsellor prepared the whole file with me.", 0),

    ("Priya Nair", "Bengaluru", 2024, "Macquarie University",
     "Master of Information Technology", "Masters", 1, 1, 10000,
     "Macquarie Vice-Chancellor's International Scholarship", 1, "Canva", "Product Analyst", 90000,
     "I was rejected once on my own. With UniEra the second application was accepted.", 1),

    ("Arjun Pillai", "Chennai", 2024, "RMIT University",
     "Master of Data Science", "Masters", 1, 1, 12000,
     "RMIT Vice-Chancellor's International Scholarship", 1, "NAB", "Data Engineer", 96000, None, 0),

    ("Nikita Joshi", "Pune", 2024, "University of Adelaide",
     "Master of Computer Science", "Masters", 1, 1, 18000,
     "Adelaide Global Academic Excellence Award", 1, "SAGE Automation", "Software Developer", 85000,
     "Adelaide was cheaper than Sydney and I still got a 30% fee reduction.", 0),

    ("Harsh Agarwal", "Jaipur", 2024, "Queensland University of Technology",
     "Master of Information Technology", "Masters", 1, 1, 10000,
     "QUT Triumph Scholarship", 1, "Suncorp", "Systems Analyst", 87000, None, 0),

    ("Tanvi Desai", "Vadodara", 2024, "University of Wollongong",
     "Master of Computer Science", "Masters", 1, 1, 10000,
     "UOW Regional Excellence Scholarship", 0, None, None, 0, None, 0),

    ("Rohit Kulkarni", "Mumbai", 2024, "Western Sydney University",
     "Master of Information and Communications Technology", "Masters", 1, 1, 7000,
     "Western Sydney Academic Excellence Award", 1, "Optus", "Network Engineer", 84000, None, 0),

    ("Megha Raina", "Hyderabad", 2025, "University of Melbourne",
     "Master of Information Systems", "Masters", 1, 1, 25000,
     "Melbourne Graduate Scholarship", 0, None, None, 0,
     "A$25,000 off my tuition. I would not have known the scholarship existed.", 1),

    ("Aniket Bose", "Kolkata", 2025, "Griffith University",
     "Master of Data Science", "Masters", 1, 1, 12000,
     "Griffith Remarkable Scholarship", 0, None, None, 0, None, 0),

    ("Shruti Kapoor", "Chandigarh", 2025, "Curtin University",
     "Master of Information Technology", "Masters", 1, 1, 10000,
     "Curtin International Merit Scholarship", 0, None, None, 0, None, 0),

    ("Yash Thakkar", "Rajkot", 2025, "La Trobe University",
     "Master of Information Technology", "Masters", 1, 1, 10000,
     "La Trobe Academic Excellence Scholarship", 0, None, None, 0, None, 0),

    ("Pooja Shetty", "Mangaluru", 2025, "Flinders University",
     "Master of Public Health", "Masters", 1, 1, 10000,
     "Flinders International Merit Scholarship", 0, None, None, 0, None, 0),

    ("Devansh Gupta", "Lucknow", 2025, "Swinburne University of Technology",
     "Master of Information Technology", "Masters", 1, 1, 0, None, 0, None, None, 0, None, 0),

    ("Ritika Sen", "Bhopal", 2025, "University of Newcastle",
     "Master of Information Technology", "Masters", 1, 1, 10000,
     "Newcastle International Scholarship", 0, None, None, 0, None, 0),

    ("Manav Choudhary", "Indore", 2025, "University of Tasmania",
     "Master of Information Technology", "Masters", 1, 1, 10000,
     "UTAS Tasmanian International Scholarship", 0, None, None, 0, None, 0),

    # --- realistic imperfection: not everyone makes it through ---
    # offers that did not end in a visa
    ("Simran Kaur", "Amritsar", 2024, "University of Sydney",
     "Master of Commerce", "Masters", 1, 0, 0, None, 0, None, None, 0, None, 0),

    ("Vikram Rao", "Visakhapatnam", 2025, "Australian National University",
     "Master of Computing", "Masters", 1, 0, 0, None, 0, None, None, 0, None, 0),

    # applied but did not receive an offer
    ("Farhan Qureshi", "Nagpur", 2024, "University of Melbourne",
     "Master of Engineering", "Masters", 0, 0, 0, None, 0, None, None, 0, None, 0),

    ("Ayesha Siddiqui", "Hyderabad", 2025, "Australian National University",
     "Master of Machine Learning", "Masters", 0, 0, 0, None, 0, None, None, 0, None, 0),

    ("Gaurav Mishra", "Patna", 2025, "University of Queensland",
     "Master of Data Science", "Masters", 0, 0, 0, None, 0, None, None, 0, None, 0),
]

SQL = """INSERT INTO outcomes
         (student_name, home_city, intake_year, university, course, level, got_offer, got_visa,
          scholarship_aud, scholarship_name, placed, employer, job_title, salary_aud, quote, is_featured)
         VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""


def main():
    conn = db()
    cur = conn.cursor(dictionary=True)

    if "--clear" in sys.argv:
        cur.execute("DELETE FROM outcomes")
        conn.commit()
        cur.close()
        conn.close()
        print("Outcomes cleared. The success section on the home page is now hidden.")
        return

    cur.execute("SELECT COUNT(*) AS c FROM outcomes")
    if cur.fetchone()["c"] > 0:
        print("Outcomes already present — nothing to do. Use --clear first to reseed.")
        cur.close()
        conn.close()
        return

    cur.executemany(SQL, ROWS)
    conn.commit()

    cur.execute("""SELECT COUNT(*) n, SUM(got_visa) v, SUM(scholarship_aud) s, SUM(placed) p
                   FROM outcomes""")
    r = cur.fetchone()
    cur.close()
    conn.close()
    print(f"Seeded {r['n']} student outcomes "
          f"({r['v']} visas, A${int(r['s']):,} in scholarships, {r['p']} placements).")
    print("NOTE: this is sample data for the demo, not real UniEra students. "
          "Run  python seed_outcomes.py --clear  to remove it.")


if __name__ == "__main__":
    main()
