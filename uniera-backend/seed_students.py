"""Creates one DEMO STUDENT PER STAGE of the UniEra journey.

Run once (backend folder, with MySQL running):   python seed_students.py

Every account is driven through the real API with Flask's test client — the
same routes the website calls — so nothing is written straight into the tables
and each student ends up in a genuinely consistent state.

Logins created (password for all of them: Demo@123)

    stage1.registered@uniera.com    Registered      - account only, no profile
    stage2.profile@uniera.com       Profile         - profile filled, fee not paid
    stage3.enrolled@uniera.com      Enrolled        - paid, portal unlocked, no application
    stage4.applied@uniera.com       Applied         - application with the counsellor
    stage5.docs@uniera.com          Applied         - counsellor asked for a document again
    stage6.university@uniera.com    With University - lodged, waiting for a decision
    stage7.offer@uniera.com         Offer Received  - unconditional offer + offer letter
    stage8.accepted@uniera.com      Offer Accepted  - student accepted the offer
    stage9.visa@uniera.com          Visa Stage      - CoE issued, visa lodged
    stage10.granted@uniera.com      Visa Granted    - ready to fly
    stage11.rejected@uniera.com     With University - university declined (realistic case)

Staff login: admin@uniera.com / Admin@123
Safe to run again — students that already exist are skipped.
"""
import io
import sys

from app import app
from db import db, signup_meta

PASSWORD = "Demo@123"
PDF = b"%PDF-1.4\n1 0 obj<<>>endobj\ntrailer<<>>\n%%EOF"


def pdf(name):
    return (io.BytesIO(PDF), name)


# email-prefix, full name, city, university to apply to, course keyword, stage to stop at
STUDENTS = [
    ("stage1.registered", "Aarav Mehta", "Ahmedabad", None, None, "registered"),
    ("stage2.profile", "Diya Patel", "Surat", None, None, "profile"),
    ("stage3.enrolled", "Rohan Shah", "Mumbai", None, None, "enrolled"),
    ("stage4.applied", "Ananya Iyer", "Pune", "Macquarie", "Information Technology", "applied"),
    ("stage5.docs", "Kabir Nair", "Bengaluru", "Deakin", "Information Technology", "docs_requested"),
    ("stage6.university", "Meera Joshi", "Ahmedabad", "Technology Sydney", "Data Science", "with_university"),
    ("stage7.offer", "Vivaan Desai", "Vadodara", "Monash", "Business", "offer"),
    ("stage8.accepted", "Saanvi Reddy", "Hyderabad", "Queensland", "Data Science", "accepted"),
    ("stage9.visa", "Arjun Kulkarni", "Pune", "Melbourne", "Information Technology", "visa"),
    ("stage10.granted", "Ishita Verma", "Delhi", "New South Wales", "Information Technology", "granted"),
    ("stage11.rejected", "Neel Bhatt", "Rajkot", "Sydney", "Business", "rejected"),
]

PACKAGES = ["Basic", "Premium", "Premium", "Elite", "Basic", "Premium",
            "Premium", "Elite", "Premium", "Elite", "Basic"]


def profile_for(name, email, city):
    return {
        "user_id": None, "full_name": name, "email": email, "phone_number": "9000000000",
        "date_of_birth": "2002-06-12", "gender": "Male" if name.split()[0][-1] not in "aei" else "Female",
        "nationality": "Indian", "passport_number": "P1234567",
        "current_city": city, "current_country": "India",
        "highest_qualification": "Bachelors", "field_of_study": "Information Technology",
        "institution_name": "Gujarat Technological University", "graduation_year": "2025",
        "percentage_gpa": "72%", "english_test_type": "IELTS", "english_test_score": "6.5",
        "preferred_country": "Australia", "preferred_course": "Master of Information Technology",
        "course_level": "Postgraduate", "intake_month_year": "Feb 2027", "budget_range": "80000",
        "funding_source": "Education_Loan", "work_experience_years": "1", "declaration_agreed": "true",
    }


def main():
    c = app.test_client()
    conn = db()
    cur = conn.cursor(dictionary=True)
    m = signup_meta(cur)

    token = c.post("/admin/login", json={"email": "admin@uniera.com", "password": "Admin@123"}).get_json()
    if not token or "token" not in token:
        sys.exit("Could not log in as staff. Start the backend once so the admin account is created.")
    H = {"Authorization": f"Bearer {token['token']}"}

    # ---------------- helpers that drive the real API ----------------
    def apply_to(uid, uni_like, course_like):
        cur.execute("SELECT university_id FROM universities WHERE name LIKE %s LIMIT 1", (f"%{uni_like}%",))
        u = cur.fetchone()
        if not u:
            cur.execute("SELECT university_id FROM universities LIMIT 1")
            u = cur.fetchone()
        cur.execute("""SELECT course_id FROM courses WHERE university_id=%s AND level='Masters'
                       AND name LIKE %s LIMIT 1""", (u["university_id"], f"%{course_like}%"))
        course = cur.fetchone()
        if not course:
            cur.execute("SELECT course_id FROM courses WHERE university_id=%s AND level='Masters' LIMIT 1",
                        (u["university_id"],))
            course = cur.fetchone()
        req = c.get(f"/universities/{u['university_id']}/requirements",
                    query_string={"course_id": course["course_id"], "user_id": uid}).get_json()["documents"]
        data = {"user_id": uid, "university_id": u["university_id"], "course_id": course["course_id"],
                "intake": "February 2027", "declaration": "true"}
        for d in req:
            if d["required"] and not d["in_profile"]:
                data[f"doc_{d['doc_type']}"] = pdf(f"{d['doc_type']}.pdf")
        return c.post("/applications", data=data, content_type="multipart/form-data").get_json()["application_id"]

    def verify_all(app_id):
        a = c.get(f"/admin/applications/{app_id}", headers=H).get_json()
        for d in a["checklist"]:
            if d["doc_id"]:
                c.post(f"/admin/documents/{d['doc_id']}", json={"status": "Verified"}, headers=H)

    def status(app_id, st, remarks=""):
        c.post(f"/admin/applications/{app_id}/status", json={"status": st, "remarks": remarks}, headers=H)

    def decision(app_id, kind, text, with_letter=True):
        data = {"decision": kind, "response": text}
        if with_letter:
            data["offer_letter"] = pdf("offer_letter.pdf")
        c.post(f"/admin/applications/{app_id}/decision", headers=H,
               content_type="multipart/form-data", data=data)

    created, skipped = [], 0

    for (prefix, name, city, uni, course, stop), package in zip(STUDENTS, PACKAGES):
        email = f"{prefix}@uniera.com"
        cur.execute(f"SELECT {m['id']} FROM signup WHERE {m['email']}=%s", (email,))
        if cur.fetchone():
            skipped += 1
            continue

        r = c.post("/signup", json={"full_name": name, "name": name, "email": email,
                                    "phone_number": "9000000000", "phone": "9000000000",
                                    "password": PASSWORD, "confirm_password": PASSWORD})
        if r.status_code != 201:
            print(f"  ! signup failed for {email}: {r.get_json()}")
            continue
        uid = c.post("/login", json={"email": email, "password": PASSWORD}).get_json()["user_id"]

        if stop != "registered":
            prof = profile_for(name, email, city)
            prof["user_id"] = uid
            files = {k: pdf(f"{k}.pdf") for k in ("transcript_file", "passport_file", "resume_file",
                                                  "sop_file", "recommendation_letter_file")}
            c.post("/enroll", data={**prof, **files}, content_type="multipart/form-data")

        if stop not in ("registered", "profile"):
            c.post("/payments/enrollment", json={"user_id": uid, "package": package,
                                                 "method": "UPI", "upi_id": "demo@okaxis"})

        if stop not in ("registered", "profile", "enrolled"):
            app_id = apply_to(uid, uni, course)

            if stop == "docs_requested":
                a = c.get(f"/admin/applications/{app_id}", headers=H).get_json()
                fin = next((d for d in a["checklist"] if d["doc_type"] == "financial_proof"), None)
                if fin and fin["doc_id"]:
                    c.post(f"/admin/documents/{fin['doc_id']}", headers=H,
                           json={"status": "Rejected",
                                 "remarks": "Bank statement is older than 3 months — please upload a recent one."})
                status(app_id, "Documents Requested",
                       "Please upload a bank statement from the last 3 months.")

            elif stop == "applied":
                status(app_id, "Under Review", "Counsellor has started reviewing the file.")

            else:
                verify_all(app_id)
                status(app_id, "Documents Verified")
                status(app_id, "Sent to University", f"Lodged with {uni} admissions.")

                if stop == "rejected":
                    decision(app_id, "Rejected",
                             "The course was full for the February 2027 intake. "
                             "Your counsellor has shortlisted two alternatives.", with_letter=False)

                elif stop != "with_university":
                    decision(app_id, "Unconditional Offer",
                             "Unconditional offer for the February 2027 intake. Accept the offer and pay "
                             "the tuition deposit to receive your CoE.")

                    if stop in ("accepted", "visa", "granted"):
                        c.post(f"/applications/{app_id}/offer-response",
                               json={"user_id": uid, "action": "accept"})

                    if stop in ("visa", "granted"):
                        status(app_id, "CoE Issued", "CoE received from the university.")
                        status(app_id, "Visa Lodged", "Subclass 500 application lodged with Home Affairs.")

                    if stop == "granted":
                        status(app_id, "Visa Granted", "Visa granted. Pre-departure briefing scheduled.")

        created.append((email, name, stop))

    conn.commit()
    cur.close()
    conn.close()

    print(f"\nCreated {len(created)} demo students (skipped {skipped} that already existed).")
    if created:
        print(f"Password for all of them: {PASSWORD}\n")
        print(f"  {'EMAIL':<36} {'NAME':<18} STAGE")
        for email, name, stop in created:
            print(f"  {email:<36} {name:<18} {stop}")
    print("\nStaff desk: admin@uniera.com / Admin@123  ->  /admin  (Students by stage)")


if __name__ == "__main__":
    main()
