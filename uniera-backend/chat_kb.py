"""Counselling knowledge base for the UniEra Assistant.

Covers the eight stages of a student's counselling journey, from "why study
abroad" to "how do I handle homesickness". Each entry is one question a
counsellor is actually asked, with the keywords that identify it and a written
answer.

Design notes
------------
* Figures that change (visa fee, OSHC, living costs) are NOT hard-coded here.
  Answers can contain placeholders like {visa_fee} and {oshc}, which are filled
  from the database at answer time, so the bot never quotes a stale number.
* Anything decided by a government — visa rules, work rights, PR — is answered
  with the current position AND a pointer to the official source, because those
  rules change and a consultancy should never be the last word on them.
* UniEra currently supports admissions to Australia only. Questions that compare
  countries say so honestly instead of pretending to cover all of them.

Adding a question later: append a dict to STAGES[n]["items"]. Nothing else to
change — matching, the topic list and the coverage test all read from here.
"""

HOME_AFFAIRS = "https://immi.homeaffairs.gov.au"

# ---------------------------------------------------------------------------
# Every entry:
#   q    - the canonical question (shown in the "browse topics" list)
#   kw   - keyword groups. An entry matches when at least two groups hit
#          (or one group, if it is marked strong with a leading "!")
#   a    - the answer. May contain {visa_fee}, {oshc}, {airfare}, {setup},
#          {cheapest_cities}, {uni_count}, {scholarship_count}
#   see  - optional links into the site: (label, path)
#   next - optional follow-up suggestions
# ---------------------------------------------------------------------------

STAGES = [
    # =====================================================================
    {
        "key": "explore",
        "title": "Initial Interest & Exploration",
        "blurb": "Deciding whether studying abroad is right for you, and where.",
        "items": [
            {
                "q": "Why should I study abroad?",
                "kw": [["why"], ["study abroad", "go abroad", "studying abroad", "foreign"]],
                "a": "The honest answer is that it depends on what you want. The real gains are a degree that "
                     "is recognised internationally, exposure to a different way of working, and in Australia's "
                     "case the right to stay and work after you graduate. The trade-offs are cost, being far "
                     "from family, and the fact that a foreign degree on its own does not guarantee a job.\n\n"
                     "It is usually worth it if you have a clear field in mind and you have looked at the "
                     "numbers. It is usually not worth it if the main reason is that other people are doing it.",
                "next": ["What are the benefits of studying in Australia?", "How much will it cost to study abroad?"],
            },
            {
                "q": "What are the benefits of studying in a foreign country?",
                "kw": [["benefit", "advantage", "pros", "good thing", "worth it"],
                       ["abroad", "foreign", "overseas", "australia", "oversea"]],
                "a": "For Australia specifically: degrees recognised worldwide, teaching that leans on practical "
                     "and project work, paid part-time work allowed during study, a post-study work visa of "
                     "2–4 years depending on your qualification and where you studied, and a clear migration "
                     "pathway if you want one.\n\nBeyond the paperwork, most students say the bigger change is "
                     "learning to manage money, work and living alone at the same time.",
                "next": ["Can I stay in the country after graduation?", "Can I work part-time while studying?"],
            },
            {
                "q": "Which country is best suited for my career goals?",
                "kw": [["which country", "best country", "country best", "which destination", "where should i"],
                       ["career", "goal", "suited", "best", "choose", "study"]],
                "a": "There is no single best country — it depends on your field, your budget and whether you "
                     "want to work there afterwards.\n\nAs a rough guide: the USA is strongest for research and "
                     "pays the most, but is expensive and work rights are limited. The UK is one year for a "
                     "master's, so cheaper overall, with a 2-year graduate route. Canada and Australia are the "
                     "usual picks when staying on and working matters, because post-study work rights are "
                     "longer and migration pathways are clearer. Germany has very low tuition but you need "
                     "German for most jobs.\n\nUniEra currently handles admissions to **Australia** only, so "
                     "everything else on this site is Australia-specific. If you are set on another country I "
                     "would rather tell you that than pretend otherwise.",
                "next": ["What are the pros and cons of different study destinations?",
                         "Which universities are recommended for my course?"],
            },
            {
                "q": "What are the best destinations for my field of interest?",
                "kw": [["best destination", "best place", "best city", "where to study", "which city"],
                       ["field", "interest", "course", "subject", "stream", "career"]],
                "a": "Within Australia, the city matters less than the university and the course — but there "
                     "are patterns. Sydney and Melbourne have the biggest job markets for IT, finance and "
                     "consulting. Brisbane and Perth are strong for engineering, mining and health. Adelaide, "
                     "Hobart, Darwin and regional campuses are cheaper to live in and count as regional, which "
                     "adds an extra year of post-study work rights and migration points.\n\nTell me your field "
                     "and I can show you which universities teach it and what they charge.",
                "see": [("Browse universities", "/universities")],
                "next": ["Which universities are recommended for my course?", "Are there affordable universities with good reputations?"],
            },
            {
                "q": "What is the right time to start planning?",
                "kw": [["when", "right time", "how early", "start planning", "begin", "timeline"],
                       ["plan", "start", "apply", "prepare", "process"]],
                "a": "Work backwards from the intake you want, and give yourself 9–12 months.\n\n"
                     "• 12 months out — decide the country and field, start IELTS/PTE preparation\n"
                     "• 9 months out — take the English test, shortlist universities\n"
                     "• 6–8 months out — apply (this is when offers come back fastest)\n"
                     "• 4 months out — accept the offer, pay the deposit, get your CoE\n"
                     "• 3 months out — lodge the visa\n"
                     "• 1 month out — flights, accommodation, pre-departure\n\n"
                     "Applying 3 months before an intake is possible but leaves no room for anything to go wrong.",
                "next": ["What is the timeline for the entire application process?",
                         "What is the intake season and which should I apply for?"],
            },
            {
                "q": "Do I need a counsellor to apply abroad?",
                "kw": [["need", "do i need", "necessary", "required", "should i", "why use"],
                       ["counsellor", "counselor", "consultant", "agent", "consultancy"]],
                "a": "No — you can apply directly to most universities yourself, and plenty of students do.\n\n"
                     "A counsellor is worth it if you want someone to shortlist realistically for your profile, "
                     "catch document problems before the university does, and handle the sequence of offer → "
                     "deposit → CoE → visa without you losing track. Where it genuinely saves time is the "
                     "paperwork: a rejected application over a missing or wrongly formatted document costs "
                     "weeks.\n\nWhat a counsellor cannot do is get you into a university you are not eligible "
                     "for. Be wary of anyone who promises that.",
                "next": ["What does the consultancy fee cover?", "What are the basic eligibility criteria?"],
            },
            {
                "q": "Can I go abroad after 12th, graduation or postgraduation?",
                "kw": [["after 12", "after 12th", "after graduation", "after bachelor", "after post", "12th",
                        "class 12", "hsc"],
                       ["go abroad", "study", "apply", "abroad", "can i", "eligible"]],
                "a": "Yes, at all three points.\n\n• **After 12th** — a Bachelor's degree, usually 3 years "
                     "(4 for engineering). Some Indian boards need a foundation or diploma year first, "
                     "depending on your subjects and marks.\n"
                     "• **After graduation** — a Master's, usually 1.5–2 years. This is the most common route "
                     "for Indian students and has the best work outcomes.\n"
                     "• **After postgraduation** — a second Master's or a PhD. For a PhD you need a research "
                     "proposal and a supervisor who agrees to take you before you get an offer.\n\n"
                     "Tell me which one applies to you and I can show you the entry requirements.",
                "see": [("Check eligibility", "/eligibility")],
                "next": ["What are the basic eligibility criteria?", "Which universities are recommended for my course?"],
            },
            {
                "q": "What are the basic eligibility criteria?",
                "kw": [["!basic eligibility", "eligibility criteria", "minimum requirement", "basic requirement",
                        "what do i need to qualify"]],
                "a": "Four things, every time:\n\n1. **Academics** — roughly 55–65% for regional and mid-tier "
                     "universities, 70–75%+ for the Group of Eight. Exact cut-offs vary by course.\n"
                     "2. **English** — IELTS 6.0–6.5 overall for most courses, 7.0 for nursing, teaching and "
                     "some health courses. PTE and TOEFL are accepted almost everywhere.\n"
                     "3. **Funds** — proof you can cover tuition plus living costs for the first year.\n"
                     "4. **Genuine Student (GS) statement** — a written answer explaining why this course, this "
                     "university and this country.\n\n"
                     "The eligibility checker on this site compares your actual numbers against every tier.",
                "see": [("Check my eligibility", "/eligibility")],
                "next": ["Can I go abroad with a low GPA or low test score?", "Do I need to take IELTS, TOEFL, GRE or PTE?"],
            },
            {
                "q": "What is the timeline for the entire application process?",
                "kw": [["timeline", "how long", "duration", "time take", "how much time"],
                       ["application", "process", "entire", "whole", "apply", "overall"]],
                "a": "From first enquiry to landing, budget 9–12 months. The parts that actually take time:\n\n"
                     "• English test booking to result — 3–6 weeks\n"
                     "• University application to offer — 2–6 weeks (Group of Eight can take longer)\n"
                     "• Accepting the offer, paying the deposit, receiving the CoE — 1–3 weeks\n"
                     "• Student visa decision — a few weeks to a few months, depending on the case\n\n"
                     "The two steps that usually slip are the English score and the financial documents, so "
                     "start both early.",
                "next": ["What is the right time to start planning?", "How long does the visa process take?"],
            },
            {
                "q": "What are the pros and cons of different study destinations (USA, UK, Canada, Australia, Europe)?",
                "kw": [["pros and cons", "compare", "comparison", "versus", " vs ", "difference between countries",
                        "usa or", "uk or", "canada or"],
                       ["country", "destination", "usa", "uk", "canada", "australia", "europe", "germany"]],
                "a": "Very broadly:\n\n"
                     "• **USA** — best research funding and highest salaries; expensive, 1-year OPT (3 for STEM), "
                     "no straightforward migration route.\n"
                     "• **UK** — 1-year master's so lowest total cost in time; 2-year Graduate Route; competitive "
                     "job market.\n"
                     "• **Canada** — moderate fees, up to 3-year work permit, clear PR pathway; recent caps have "
                     "tightened intakes.\n"
                     "• **Australia** — higher fees but strong wages, 2–4 year post-study work visa, extra "
                     "benefits for studying regionally.\n"
                     "• **Germany / Europe** — very low or no tuition at public universities; you will usually "
                     "need the local language to work.\n\n"
                     "UniEra handles **Australia** only, so I can give you real numbers for Australia and only "
                     "a general sense of the others.",
                "next": ["What are the benefits of studying in a foreign country?", "How much will it cost to study abroad?"],
            },
        ],
    },

    # =====================================================================
    {
        "key": "selection",
        "title": "Course & University Selection",
        "blurb": "Choosing what to study and where to apply.",
        "items": [
            {
                "q": "What are the best courses in demand internationally?",
                "kw": [["best course", "demand", "in-demand", "popular course", "scope", "which course",
                        "course best", "job opportunities"],
                       ["international", "abroad", "australia", "demand", "course", "future"]],
                "a": "In Australia, the fields with the strongest graduate demand are:\n\n"
                     "• IT and data — software engineering, data science, cyber security, cloud\n"
                     "• Health — nursing, public health, allied health (these also sit on skills shortage lists)\n"
                     "• Engineering — civil, mechanical, mining, renewable energy\n"
                     "• Accounting and finance — large intake, very competitive for jobs\n"
                     "• Education — teaching shortages in several states\n\n"
                     "One caution: demand and competition move together. Accounting and general business "
                     "have the most applicants per job. Nursing and engineering have fewer applicants but "
                     "stricter entry requirements.",
                "see": [("Browse courses", "/universities")],
                "next": ["Which universities are recommended for my chosen course?", "What are the chances of getting PR?"],
            },
            {
                "q": "Which universities are recommended for my chosen course?",
                "kw": [["which universit", "recommend", "best universit", "suggest", "top universit",
                        "universities for"],
                       ["course", "my", "chosen", "recommend", "program", "study"]],
                "a": "That depends on your marks, your English score and your budget — which is exactly what "
                     "the eligibility checker works out. Tell me your percentage, IELTS band and the course you "
                     "want, and I will tell you which tier of universities you qualify for and how many "
                     "scholarships match.\n\nFor example: *\"I have 72% and IELTS 6.5, which universities can "
                     "I get into for a Master of IT?\"*",
                "see": [("Check eligibility", "/eligibility"), ("Browse universities", "/universities")],
                "next": ["How can I shortlist universities based on my profile?", "How important are rankings?"],
            },
            {
                "q": "What is the difference between colleges and universities abroad?",
                "kw": [["difference", "college vs", "vs university", "college or university", "what is a college"],
                       ["college", "universit", "tafe", "institute"]],
                "a": "In Australia, **universities** award bachelor's, master's and doctoral degrees and do "
                     "research. **TAFEs and private colleges** award certificates and diplomas, and focus on "
                     "practical and trade skills.\n\nTwo things worth knowing: a TAFE diploma is often cheaper "
                     "and can credit into a university degree later, which some students use to reduce total "
                     "cost. But the post-study work visa rules are more generous for a university degree, so "
                     "if staying on to work is the goal, check that before choosing a diploma.",
                "next": ["Is it better to go to a public or private university?", "Can I transfer to another university later?"],
            },
            {
                "q": "How can I shortlist universities based on my profile?",
                "kw": [["shortlist", "narrow down", "filter", "pick universities", "choose universit"],
                       ["profile", "my", "based on", "marks", "score", "how"]],
                "a": "The method that works is three buckets:\n\n"
                     "• **1–2 ambitious** — above your current marks, apply anyway\n"
                     "• **3–4 realistic** — you clearly meet the published requirements\n"
                     "• **1–2 safe** — you are comfortably above the requirement\n\n"
                     "Then filter each by cost, city and whether the campus is regional. Do not apply to eight "
                     "universities in the same tier — that is one bet, not eight.\n\nThe eligibility checker "
                     "sorts universities into tiers for your exact numbers, and the shortlist tool lets you "
                     "compare them side by side.",
                "see": [("Check eligibility", "/eligibility")],
                "next": ["Can I apply to multiple countries at once?", "How important are rankings?"],
            },
            {
                "q": "How important are rankings when choosing a university?",
                "kw": [["ranking", "rank", "qs", "times higher", "reputation matter"],
                       ["important", "matter", "choose", "universit", "how much"]],
                "a": "Less than most students think, and it depends what you want afterwards.\n\n"
                     "Rankings matter if you are heading into research, a PhD, or a field where the brand is "
                     "screened for (consulting, investment banking). They matter much less for a visa, for PR "
                     "points, or for most graduate jobs in Australia, where employers care about your skills, "
                     "your work rights and whether you did an internship.\n\nWhat matters more: whether the "
                     "course is accredited by the relevant professional body, what the campus location does for "
                     "your work rights, and whether you can afford it without a loan that stresses you for a decade.",
                "next": ["Are there affordable universities with good reputations?", "What are the best courses in demand?"],
            },
            {
                "q": "What is the intake season (Fall, Spring, Summer) and which should I apply for?",
                "kw": [["intake", "semester", "session", "fall", "spring", "summer", "february", "july",
                        "start date", "when does"],
                       ["which", "apply", "season", "should i", "intake", "best", "when"]],
                "a": "Australia does not use Fall/Spring — it has two main intakes:\n\n"
                     "• **February (Semester 1)** — the big one. Every course is open, most scholarships are "
                     "offered, and the academic year starts properly. Apply by September–November.\n"
                     "• **July (Semester 2)** — smaller. Not every course runs, fewer scholarships. "
                     "Apply by March–May.\n\n"
                     "Some universities add a third trimester in November. Go for February if you can — the "
                     "choice of courses and the scholarship odds are both better.",
                "next": ["What is the right time to start planning?", "What are application deadlines and how strict are they?"],
            },
            {
                "q": "Can I apply to multiple countries at once?",
                "kw": [["multiple countr", "more than one countr", "two countries", "several countries",
                        "apply to many", "parallel"],
                       ["apply", "at once", "same time", "can i", "simultaneously"]],
                "a": "Yes, and many students do — applying to Australia and Canada in parallel is common, since "
                     "the applications are independent.\n\nTwo practical warnings. Application fees and English "
                     "test requirements multiply, so it gets expensive. And you can only hold one student visa "
                     "at a time: once you accept an offer and pay a deposit, switching countries usually means "
                     "losing that deposit.\n\nUniEra applies on your behalf to **Australia** only. You can of "
                     "course apply elsewhere yourself at the same time.",
                "next": ["What is the application fee for each university?", "Can I apply to multiple universities?"],
            },
            {
                "q": "Are there affordable universities with good reputations?",
                "kw": [["affordable", "cheap", "cheapest", "low cost", "budget", "inexpensive", "value"],
                       ["universit", "reputation", "good", "quality", "college"]],
                "a": "Yes. In Australia the cheapest option is rarely the worst — it is usually a regional or "
                     "mid-tier university, and those come with real advantages: lower tuition, much lower living "
                     "costs, an extra year of post-study work rights if the campus is regional, and extra "
                     "migration points.\n\nThe cheapest cities to live in on UniEra right now are "
                     "{cheapest_cities}.\n\nTell me your budget and I can show you which universities fit it.",
                "see": [("Cost estimator", "/cost-estimator"), ("Browse universities", "/universities")],
                "next": ["How much will it cost to study abroad?", "What scholarships are available?"],
            },
            {
                "q": "Can I change my course after getting admitted?",
                "kw": [["change course", "switch course", "change program", "change my major", "different course",
                        "swap course"],
                       ["after", "admitted", "admission", "can i", "later", "enrol"]],
                "a": "Within the same university, usually yes — especially in the first few weeks, if you meet "
                     "the entry requirements for the new course and there is a place.\n\nThe things to check "
                     "first: your CoE is tied to a specific course, so changing it means a new CoE. If the new "
                     "course is at a lower level than the one on your visa, you may need a new visa. And "
                     "changing provider within the first six months normally needs a release letter from your "
                     "current university.\n\nTell your counsellor before you change anything — doing it in the "
                     "wrong order is a visa problem, not just a paperwork one.",
                "next": ["Can I transfer to another university later?", "What is the visa process?"],
            },
            {
                "q": "Is it better to go to a public or private university?",
                "kw": [["public or private", "private universit", "public universit", "government universit"],
                       ["better", "difference", "which", "should i", "vs", "choose"]],
                "a": "In Australia the distinction barely matters — almost all universities are public, and "
                     "they are the mainstream choice. There are a few private universities (Bond, Torrens, "
                     "Notre Dame) which tend to have smaller classes, faster course structures and higher fees.\n\n"
                     "What actually matters is that the provider is **CRICOS registered**, which means it is "
                     "approved to teach international students. Every university on UniEra is. A provider that "
                     "is not CRICOS registered cannot support a student visa at all.",
                "next": ["What is the difference between colleges and universities abroad?", "How important are rankings?"],
            },
        ],
    },

    # =====================================================================
    {
        "key": "exams",
        "title": "Eligibility & Entrance Exams",
        "blurb": "English tests, entrance exams, scores and backlogs.",
        "items": [
            {
                "q": "Do I need to take IELTS, TOEFL, GRE, GMAT, SAT or PTE?",
                "kw": [["ielts", "toefl", "pte", "gre", "gmat", "sat", "duolingo", "english test"],
                       ["need", "require", "must", "do i", "necessary", "which test", "take"]],
                "a": "For Australia:\n\n"
                     "• **English test — yes, almost always.** IELTS Academic, PTE Academic, TOEFL iBT and "
                     "often the Duolingo English Test are accepted. Pick whichever you score best in; "
                     "universities do not prefer one.\n"
                     "• **GRE / GMAT — rarely.** Unlike the USA, most Australian master's courses do not ask "
                     "for them. A few MBA programmes want GMAT, usually alongside work experience.\n"
                     "• **SAT — no.** Not used for Australian undergraduate entry.\n\n"
                     "So in practice: one English test, and that is usually it.",
                "next": ["What is the minimum score required?", "Are there waivers for English language tests?"],
            },
            {
                "q": "What is the minimum score required for my chosen university?",
                "kw": [["minimum score", "required score", "cut off", "cutoff", "how much ielts",
                        "what score", "band required", "minimum ielts"],
                       ["universit", "course", "need", "require", "my", "score", "admission"]],
                "a": "It varies by tier and by course. Broadly, for Australia:\n\n"
                     "• **Group of Eight** — IELTS 6.5 overall with no band below 6.0, academics 75%+\n"
                     "• **Mid-tier / metropolitan** — IELTS 6.0–6.5, academics 60–65%+\n"
                     "• **Regional** — IELTS 6.0, academics 55%+\n"
                     "• **Nursing, teaching, some health** — IELTS 7.0 overall, regardless of tier\n\n"
                     "Those are entry minimums, not competitive scores. Tell me your percentage and band and "
                     "I will check them against every tier properly.",
                "see": [("Check eligibility", "/eligibility")],
                "next": ["Can I go abroad with a low GPA or low test score?", "What are the basic eligibility criteria?"],
            },
            {
                "q": "Can I get admission without entrance exams?",
                "kw": [["without entrance", "without exam", "without ielts", "no ielts", "exam waiver",
                        "skip the test", "without test"],
                       ["admission", "can i", "get in", "possible", "apply", "entrance"]],
                "a": "Sometimes, for the English test only. Some Australian universities accept a **Medium of "
                     "Instruction (MOI) letter** from your previous institution, or your Class 12 English marks "
                     "if they are high enough, instead of IELTS.\n\nTwo important caveats. Which universities "
                     "accept this changes often and varies by course. And even when a university waives the "
                     "test, the **Department of Home Affairs may still require an English score for the visa** "
                     "— a university waiver is not a visa waiver.\n\nUnless your situation is unusual, taking "
                     "the test is the safer path.",
                "next": ["Are there waivers for English language tests?", "Do I need to take IELTS, TOEFL, GRE or PTE?"],
            },
            {
                "q": "How do I prepare for these exams?",
                "kw": [["how to prepare", "prepare for", "preparation", "coaching", "study for", "practice",
                        "crack", "improve my"],
                       ["exam", "ielts", "pte", "toefl", "test", "gre", "gmat"]],
                "a": "For IELTS or PTE, 6–8 weeks of consistent preparation is usually enough to move a band if "
                     "your English is already functional.\n\nWhat actually works: take a full timed mock test "
                     "first so you know your real starting band, then put most of your time into your weakest "
                     "two sections rather than practising what you are already good at. Speaking and writing "
                     "are where most Indian students lose marks, and both need feedback from someone else — "
                     "self-study rarely fixes them.\n\nUniEra runs IELTS, PTE, TOEFL, GRE and GMAT batches "
                     "online and in classroom, with the schedules and fees on the Test Preparation page.",
                "see": [("Test preparation", "/portal/test-prep")],
                "next": ["When should I take the exams?", "What is the validity period of test scores?"],
            },
            {
                "q": "When should I take the exams?",
                "kw": [["when should i take", "when to take", "when to give", "best time", "how early",
                        "book the test"],
                       ["exam", "ielts", "test", "pte", "toefl"]],
                "a": "Take it **9–10 months before your intake**, so roughly:\n\n"
                     "• February intake → test by April–May of the previous year\n"
                     "• July intake → test by September–October of the previous year\n\n"
                     "That timing gives you room to retake it once if the score is short, and still apply "
                     "early enough to be competitive for scholarships. Results come in 3–5 days for PTE and "
                     "up to 13 days for paper-based IELTS.\n\nDo not leave it until after you have an offer — "
                     "a conditional offer that expires because the English score did not arrive in time is one "
                     "of the most common ways students lose an intake.",
                "next": ["What is the validity period of test scores?", "What is the right time to start planning?"],
            },
            {
                "q": "What is the validity period of test scores?",
                "kw": [["validity", "valid for", "expire", "how long valid", "expiry"],
                       ["score", "ielts", "test", "pte", "toefl", "gre", "gmat", "result"]],
                "a": "• **IELTS, PTE, TOEFL** — 2 years from the test date\n"
                     "• **GRE and GMAT** — 5 years\n\n"
                     "The date that matters is usually the date your **visa** is decided, not the date you "
                     "applied, so a score that expires mid-process can cause a problem. If your test is already "
                     "more than about 18 months old when you apply, plan to retake it.",
                "next": ["When should I take the exams?", "How long does the visa process take?"],
            },
            {
                "q": "Are there waivers for English language tests?",
                "kw": [["waiver", "waive", "exempt", "exemption", "moi", "medium of instruction"],
                       ["english", "ielts", "test", "language", "score"]],
                "a": "Yes, in some cases. The common grounds are a **Medium of Instruction letter** confirming "
                     "your degree was taught in English, high Class 12 English marks from a recognised board, "
                     "or a previous qualification completed in an English-speaking country.\n\nBut: each "
                     "university sets its own policy and changes it often, health and teaching courses almost "
                     "never waive the test, and a university waiver does not bind the visa office — Home "
                     "Affairs can still ask for a score.\n\nIf you want certainty, take the test.",
                "next": ["Can I get admission without entrance exams?", "What is the minimum score required?"],
            },
            {
                "q": "What if I have academic backlogs or gaps?",
                "kw": [["backlog", "arrear", "atkt", "fail", "gap year", "education gap", "study gap", "break"],
                       ["what if", "have", "my", "problem", "affect", "accept", "many"]],
                "a": "Neither is fatal, and both need to be handled openly.\n\n**Backlogs:** most Australian "
                     "universities accept up to 5–7 cleared backlogs; some go higher for regional campuses. "
                     "What matters is that they are cleared and your overall percentage still meets the cut-off. "
                     "Uncleared backlogs are a bigger problem than cleared ones.\n\n**Gaps:** up to about 2 "
                     "years is generally fine with an explanation; longer gaps need stronger justification. "
                     "Work experience, a family business, further study or illness are all accepted reasons "
                     "when documented — payslips, letters, certificates.\n\nWhat causes refusals is not the "
                     "gap itself but an unexplained gap. Write a short gap explanation letter and attach the "
                     "evidence. If you declare a gap in your UniEra profile, the document checklist adds that "
                     "letter automatically.",
                "next": ["Can I go abroad with a low GPA or low test score?", "What documents are required for applying?"],
            },
            {
                "q": "Can I go abroad with a low GPA or low test score?",
                "kw": [["low gpa", "low score", "low percentage", "low marks", "poor academic", "bad grades",
                        "percentage is low", "marks are low", "score is low", "gpa is low",
                        "less than", "below"],
                       ["can i", "possible", "still", "abroad", "admission", "chance", "apply"]],
                "a": "Often yes — the entry bar is lower than most students assume, and it varies a lot by tier.\n\n"
                     "Realistic routes with lower marks: regional universities (from around 55%), a pathway or "
                     "diploma programme that credits into the degree, or a related but less competitive course. "
                     "Work experience and a strong Statement of Purpose genuinely help at mid-tier and regional "
                     "universities.\n\nFor a low **English** score the answer is different: retake the test. "
                     "It is the single easiest part of your profile to improve, and a weak band limits you far "
                     "more than weak academics do.\n\nTell me your actual numbers and I will tell you where you "
                     "stand rather than guessing.",
                "see": [("Check eligibility", "/eligibility")],
                "next": ["What are the basic eligibility criteria?", "Are there affordable universities with good reputations?"],
            },
            {
                "q": "Do I need to learn the local language of the country?",
                "kw": [["local language", "learn language", "speak the language", "native language",
                        "german", "french"],
                       ["need", "do i", "require", "must", "necessary", "country"]],
                "a": "For Australia, no — everything is in English, from the course to the job market.\n\n"
                     "This is one of the genuine advantages Australia has over Germany, France or Japan, where "
                     "tuition may be cheaper but you will struggle to get a graduate job without the local "
                     "language. Your English score is the only language requirement you need to worry about.",
                "next": ["Do I need to take IELTS, TOEFL, GRE or PTE?", "What are the pros and cons of different study destinations?"],
            },
        ],
    },

    # =====================================================================
    {
        "key": "application",
        "title": "Application Process",
        "blurb": "Documents, SOP, LORs, deadlines and decisions.",
        "items": [
            {
                "q": "What documents are required for applying?",
                "kw": [["!what document", "!documents required", "!document list", "!which documents",
                        "!document checklist", "!papers required", "!what papers", "!papers do i need",
                        "!papers needed", "!documents do i need", "!docs do i need"]],
                "a": "The standard set for an Australian application:\n\n"
                     "• Passport (first and last page)\n"
                     "• Academic transcripts — all semesters of your highest qualification\n"
                     "• Degree or provisional certificate\n"
                     "• Class 10 and 12 marksheets\n"
                     "• English test scorecard\n"
                     "• Statement of Purpose\n"
                     "• Resume / CV\n"
                     "• Letters of Recommendation\n"
                     "• Financial proof — bank statement or loan sanction letter\n"
                     "• Genuine Student (GS) statement\n"
                     "• Work experience letters, if you have any\n\n"
                     "The exact list changes by university, level and course — a PhD adds a research proposal, "
                     "an MBA adds work experience letters. Open any university on UniEra and it shows you the "
                     "precise checklist, with anything already in your profile marked as done.",
                "see": [("Browse universities", "/universities")],
                "next": ["How do I write an SOP?", "How many LORs are needed?"],
            },
            {
                "q": "How do I write an SOP (Statement of Purpose)?",
                "kw": [["sop", "statement of purpose", "personal statement", "write my statement"],
                       ["write", "how", "format", "help", "prepare", "structure", "what is"]],
                "a": "An SOP answers three questions: why this course, why this university, and why you.\n\n"
                     "A structure that works, in about 800–1,000 words:\n"
                     "1. What got you into this field — one specific thing, not \"since childhood\"\n"
                     "2. Your academic background and what you actually did in it\n"
                     "3. Work experience or projects, with concrete outcomes\n"
                     "4. Why this exact course — name two or three subjects or a lab and say why they matter to you\n"
                     "5. Why this university and why Australia\n"
                     "6. What you plan to do after — be specific and realistic\n\n"
                     "What gets SOPs rejected: generic praise that could apply to any university, copied "
                     "templates, and vague plans. Admissions staff read hundreds of these and spot a template "
                     "instantly.\n\nYour UniEra counsellor reviews your SOP before it is submitted.",
                "next": ["How many LORs are needed?", "What is a resume/CV format for international applications?"],
            },
            {
                "q": "How many Letters of Recommendation (LORs) are needed?",
                "kw": [["lor", "letter of recommendation", "recommendation letter", "reference letter",
                        "referee"],
                       ["how many", "need", "require", "number", "who", "write"]],
                "a": "Usually **two**, sometimes one for mid-tier and regional universities, and two academic "
                     "referees for a PhD.\n\nWho should write them: for a recent graduate, two professors who "
                     "actually taught or supervised you. If you have 2+ years of work experience, one professor "
                     "and one manager. For an MBA, usually two professional referees.\n\nWhat makes a LOR "
                     "useful is specifics — a referee who can describe a project you did and how you handled it "
                     "beats a senior professor who barely knows you. It must be on official letterhead with "
                     "the referee's designation, signature and contact details.",
                "next": ["How do I write an SOP?", "What documents are required for applying?"],
            },
            {
                "q": "What is a resume/CV format for international applications?",
                "kw": [["resume", "cv", "curriculum vitae"],
                       ["format", "how", "write", "prepare", "international", "what should"]],
                "a": "Keep it to 1–2 pages, reverse chronological:\n\n"
                     "• Contact details — name, email, phone with country code, LinkedIn\n"
                     "• Education — degree, institution, year, percentage or CGPA\n"
                     "• Work experience — role, company, dates, and **what you achieved**, not just duties\n"
                     "• Projects — especially final-year and anything technical\n"
                     "• Skills, certifications, publications\n"
                     "• Awards, volunteering, positions of responsibility\n\n"
                     "Differences from an Indian resume: leave out photo, date of birth, marital status, "
                     "father's name and gender — those are standard in India and inappropriate abroad. Use "
                     "numbers wherever you can (\"cut processing time by 30%\" rather than \"improved "
                     "efficiency\").",
                "next": ["How do I write an SOP?", "How do I build a resume and apply for jobs abroad?"],
            },
            {
                "q": "How do I fill out university application forms?",
                "kw": [["application form", "fill the form", "fill out", "online application", "portal"],
                       ["how", "fill", "complete", "submit", "university", "apply"]],
                "a": "With UniEra you do not fill in university forms yourself. You complete your profile once, "
                     "upload your documents, and your counsellor lodges the application with the university on "
                     "your behalf — which is the main thing the consultancy fee covers.\n\nIf you were applying "
                     "directly: create an account on the university's own portal, enter your academic history "
                     "exactly as it appears on your transcripts, upload documents as clearly named PDFs, and "
                     "check every spelling against your passport. Name mismatches between your application, "
                     "transcripts and passport are the single most common cause of delays.",
                "see": [("Enroll with UniEra", "/enroll")],
                "next": ["What documents are required for applying?", "Can I edit my application after submission?"],
            },
            {
                "q": "What are application deadlines and how strict are they?",
                "kw": [["deadline", "last date", "cut off date", "closing date", "due date"],
                       ["application", "apply", "strict", "how", "when", "miss"]],
                "a": "Australian universities mostly use **rolling admissions** rather than one hard deadline — "
                     "they assess applications as they arrive and keep going until the course is full. That "
                     "makes applying early genuinely more important than meeting a date.\n\nAs a guide, apply "
                     "by September–November for February, and March–May for July. Scholarship deadlines are "
                     "different and much stricter — those are real cut-offs and they are usually 2–4 months "
                     "before the intake.\n\nAsk me for \"upcoming scholarship deadlines\" and I will list the "
                     "next ones from our database.",
                "see": [("Scholarships", "/scholarships")],
                "next": ["What is the intake season and which should I apply for?", "How do I apply for scholarships?"],
            },
            {
                "q": "What is the application fee for each university?",
                "kw": [["application fee", "applying cost", "cost to apply", "fee to apply", "charge to apply"],
                       ["universit", "how much", "each", "pay", "application"]],
                "a": "Australian universities charge roughly **A$50–150** per application, and a good number "
                     "waive it entirely for applications lodged through a registered agent — which includes "
                     "UniEra.\n\nThat is separate from the UniEra consultancy fee, which covers counselling, "
                     "document review and lodging a set number of applications depending on your package. The "
                     "packages and what each includes are on the enrolment page.",
                "see": [("Packages", "/enroll")],
                "next": ["What does the consultancy fee cover?", "Can I apply to multiple countries at once?"],
            },
            {
                "q": "Can I edit or change my application after submission?",
                "kw": [["edit", "change", "modify", "update", "correct", "mistake"],
                       ["after submission", "after submit", "submitted", "application", "already"]],
                "a": "Minor corrections — a spelling, a contact detail, an extra document — yes, usually, "
                     "through your counsellor.\n\nBigger changes like the course or the intake normally mean "
                     "withdrawing and re-submitting, which puts you back in the queue.\n\nIn the UniEra portal, "
                     "while an application is still at *Submitted* or *Documents Requested* you can upload "
                     "replacement documents yourself. Once it is marked *Sent to University* it is with their "
                     "admissions team and changes have to go through them, so tell your counsellor as early as "
                     "possible.",
                "see": [("My applications", "/portal/applications")],
                "next": ["How long does it take to receive an admission decision?", "What if I get rejected?"],
            },
            {
                "q": "How long does it take to receive an admission decision?",
                "kw": [["how long", "how much time", "when will i get", "time to get", "waiting"],
                       ["decision", "offer", "result", "admission", "reply", "response", "hear back"]],
                "a": "Typically **2–6 weeks** from the university receiving a complete application. "
                     "Group of Eight universities and competitive courses can take 6–10 weeks, and peak season "
                     "(September–November) is slower everywhere.\n\nWhat delays decisions: incomplete "
                     "documents, transcripts that need verification, and applications submitted right at the "
                     "intake rush.\n\nIf you have applied through UniEra, your application status updates live "
                     "in the portal and you get a notification at every change — no need to chase anyone.",
                "see": [("Track my application", "/track")],
                "next": ["What if I get rejected — can I reapply?", "Can I edit my application after submission?"],
            },
            {
                "q": "What if I get rejected — can I reapply?",
                "kw": [["reject", "refuse", "denied", "unsuccessful", "not accepted", "reapply", "re-apply"],
                       ["what if", "can i", "again", "another", "next", "happen"]],
                "a": "Yes. A rejection from one university does not affect applications to others, and most "
                     "universities let you reapply for the next intake.\n\nWhat matters is finding out **why**. "
                     "If it was academics, a different tier or a pathway programme is the realistic route. If "
                     "it was the English score, retake the test. If the course was simply full, apply earlier "
                     "next intake — that one is not about you at all.\n\nWhat does not work is resubmitting the "
                     "same application unchanged. Your counsellor will usually have shortlisted alternatives "
                     "before the rejection even arrives, which is the main reason for applying to several "
                     "universities rather than one.",
                "next": ["How can I shortlist universities based on my profile?", "Can I go abroad with a low GPA?"],
            },
        ],
    },

    # =====================================================================
    {
        "key": "finance",
        "title": "Finance & Scholarships",
        "blurb": "Costs, scholarships, education loans and financial proof.",
        "items": [
            {
                "q": "How much will it cost to study abroad?",
                "kw": [["how much", "total cost", "overall cost", "cost to study", "expensive", "budget"],
                       ["cost", "study abroad", "australia", "total", "money", "fee"]],
                "a": "For a 2-year master's in Australia, a realistic all-in range is **A$90,000–150,000** "
                     "(roughly ₹50–85 lakh), depending heavily on the city and the university.\n\nThat breaks "
                     "down into tuition, living costs, OSHC health cover of about A${oshc} a year, the visa "
                     "fee of about A${visa_fee}, and one-off costs of roughly A${setup} for flights and setting "
                     "up.\n\nCity makes a big difference — the cheapest on UniEra right now are "
                     "{cheapest_cities}. The cost estimator gives you a real figure for your city, level and "
                     "duration, and will show it in rupees if you switch the currency in the header.",
                "see": [("Cost estimator", "/cost-estimator")],
                "next": ["What are the tuition fees and living expenses?", "Can I apply for a student loan in India?"],
            },
            {
                "q": "What are the tuition fees and living expenses?",
                "kw": [["tuition", "living expense", "living cost", "rent", "accommodation cost", "monthly expense"],
                       ["fee", "cost", "how much", "expense", "per year", "australia"]],
                "a": "**Tuition** runs about A$30,000–45,000 a year for a bachelor's and A$34,000–50,000 for a "
                     "master's, with Group of Eight universities at the top of those ranges and regional "
                     "campuses at the bottom.\n\n**Living costs** depend on the city — roughly A$29,000 a year "
                     "in Sydney down to around A$19,000 in smaller cities. The cheapest on UniEra are "
                     "{cheapest_cities}.\n\nTell me a city and level and I will give you the full breakdown "
                     "including health cover and visa costs.",
                "see": [("Cost estimator", "/cost-estimator")],
                "next": ["How can I manage my finances while studying?", "Are part-time jobs allowed?"],
            },
            {
                "q": "How can I manage my finances while studying?",
                "kw": [["manage", "managing", "save money", "budgeting", "handle money", "financial planning"],
                       ["finance", "money", "expense", "while studying", "budget", "cost"]],
                "a": "The things that actually move the needle:\n\n"
                     "• **Share accommodation.** Rent is the biggest cost by far and sharing roughly halves it.\n"
                     "• **Cook.** Eating out in Australia is expensive; groceries are not.\n"
                     "• **Get a concession transport card** — most states offer one to students.\n"
                     "• **Work the hours you are allowed** — currently up to 48 hours per fortnight during "
                     "term, unlimited during scheduled breaks.\n"
                     "• **Buy textbooks second-hand** or use the library.\n\n"
                     "The mistake most students make is budgeting only for tuition and rent and forgetting "
                     "about the first month, which is the most expensive one — bond, furniture, phone, transport "
                     "card and groceries all at once.",
                "next": ["Are part-time jobs allowed for international students?", "How do I find part-time jobs on campus?"],
            },
            {
                "q": "What scholarships are available for international students?",
                "kw": [["scholarship", "funding", "grant", "financial aid", "bursary", "fee waiver", "award"],
                       ["available", "what", "which", "international", "student", "get", "list"]],
                "a": "UniEra tracks {scholarship_count} scholarships across Australian universities and "
                     "government programmes. They fall into three groups:\n\n"
                     "• **Government** — Australia Awards, Destination Australia (regional), Research Training "
                     "Program for PhDs. Highly competitive, often full funding.\n"
                     "• **University merit** — awarded automatically on your application, typically 10–30% off "
                     "tuition. These are the ones most students actually get.\n"
                     "• **Course or country specific** — for example STEM awards or India-specific scholarships.\n\n"
                     "Tell me your level, field and city and I will list the ones you match.",
                "see": [("Browse scholarships", "/scholarships")],
                "next": ["How do I apply for scholarships?", "What documents are required for scholarships?"],
            },
            {
                "q": "How do I apply for scholarships?",
                "kw": [["!apply for scholarship", "!applying for scholarship", "!scholarship application",
                        "!how to get scholarship", "!get a scholarship"],
                       ["scholarship", "apply", "how", "process", "procedure"]],
                "a": "Two different routes, and students often miss the second one:\n\n"
                     "**Automatic awards** — most university merit scholarships need no separate application. "
                     "You are considered when you apply for the course, and the offer letter states what you "
                     "got. Applying early matters here, because the pools empty.\n\n"
                     "**Separate applications** — government awards and the larger named scholarships have "
                     "their own form, deadline, essay and sometimes referees. These close 2–4 months before "
                     "the intake and the deadlines are hard.\n\nOn the Premium and Elite packages your "
                     "counsellor handles the separate applications for you. Ask me for \"upcoming scholarship "
                     "deadlines\" to see what is closing next.",
                "see": [("Browse scholarships", "/scholarships")],
                "next": ["What documents are required for scholarships?", "What are application deadlines?"],
            },
            {
                "q": "What documents are required for scholarships?",
                "kw": [["!scholarship document", "!document for scholarship", "!documents for scholarship",
                        "!documents required for scholarship", "!document required for scholarship",
                        "!documents are required for scholarship", "!required for scholarship",
                        "!scholarship application document",
                        "!need for scholarship"],
                       ["document", "require", "what", "need", "submit", "scholarship"]],
                "a": "On top of your normal application documents, a scholarship application usually wants:\n\n"
                     "• Academic transcripts, often with a calculated GPA\n"
                     "• A scholarship-specific essay or personal statement — separate from your SOP\n"
                     "• One or two academic references\n"
                     "• Evidence of achievements — awards, publications, competitions, leadership roles\n"
                     "• Proof of financial need, for need-based awards\n"
                     "• For research scholarships, a research proposal and a supervisor's support\n\n"
                     "The essay is where these are won or lost. It should answer the specific question asked, "
                     "not be a recycled SOP.",
                "next": ["How do I apply for scholarships?", "How do I write an SOP?"],
            },
            {
                "q": "Can I apply for a student loan in India?",
                "kw": [["!education loan", "!student loan", "!study loan", "!loan for", "!bank loan",
                        "!take a loan", "!get a loan", "!apply for loan", "!apply for a loan"],
                       ["loan", "finance my", "funding my", "borrow"],
                       ["india", "indian", "apply", "can i", "get", "bank", "how", "abroad", "studies"]],
                "a": "Yes, and most Indian students fund their study this way.\n\n**Secured loans** (against "
                     "property or an FD) go up to around ₹1.5 crore at lower interest. **Unsecured loans** are "
                     "typically up to ₹40–50 lakh at higher interest, and depend heavily on your co-applicant's "
                     "income. Public banks are cheaper but slower; NBFCs and private lenders are faster and "
                     "dearer.\n\nWhat you will need: your admission letter or CoE, the fee structure, academic "
                     "records, co-applicant income proof and ITRs, and collateral papers for a secured loan.\n\n"
                     "Start the loan process as soon as you have an offer — a sanction letter also works as "
                     "financial proof for the visa. The Education Loan page in the portal compares lenders and "
                     "helps you prepare the file.",
                "see": [("Education loans", "/portal/loans")],
                "next": ["Do I need to show financial proof for visa purposes?", "How much bank balance is required for a visa?"],
            },
            {
                "q": "Do I need to show financial proof for visa purposes?",
                "kw": [["financial proof", "proof of funds", "show money", "show funds", "bank statement",
                        "financial requirement", "financial capacity"],
                       ["visa", "need", "require", "must", "purpose", "show"]],
                "a": "Yes. For the subclass 500 student visa you must show you can cover **first-year tuition + "
                     "first-year living costs + travel**. The living-cost figure is set by the government and "
                     "has risen several times recently, so check the current amount on the Home Affairs site "
                     "rather than trusting an old number.\n\nAccepted evidence includes bank statements, a loan "
                     "sanction letter from a recognised lender, a scholarship letter, or a sponsor's financial "
                     "documents with proof of relationship.\n\nThe practical rules that trip people up: funds "
                     "usually need to have been held for about three months, large unexplained deposits raise "
                     "questions, and the money should be in your name or an acceptable sponsor's. Your "
                     "counsellor checks the file before it is lodged.",
                "see": [("Official requirements", HOME_AFFAIRS)],
                "next": ["How much bank balance is required for a visa?", "Can I apply for a student loan in India?"],
            },
            {
                "q": "How do I open a foreign bank account?",
                "kw": [["bank account", "open account", "foreign account", "australian bank"],
                       ["how", "open", "set up", "abroad", "australia", "there"]],
                "a": "Easier than most students expect. The major Australian banks — Commonwealth, ANZ, "
                     "Westpac, NAB — all let you **open the account online from India before you fly**, up to "
                     "about three months ahead. You then visit a branch with your passport once you arrive to "
                     "verify your identity and collect your card.\n\nDoing it before you leave is worth it: "
                     "your first rent and bond are usually due in the first week, and an international transfer "
                     "to an account you already hold is far cheaper than carrying cash.\n\nStudent accounts "
                     "normally have no monthly fee. You will need your passport, visa grant, CoE and an "
                     "Australian address — a temporary one is accepted.",
                "next": ["How do I get a local SIM card and set up banking?", "What should I pack?"],
            },
            {
                "q": "Are part-time jobs allowed for international students?",
                "kw": [["part time", "part-time", "work while", "job while studying", "work rights",
                        "working hours", "can i work"],
                       ["allowed", "can i", "permit", "student", "study", "international", "hours"]],
                "a": "Yes. On a subclass 500 visa you can currently work up to **48 hours per fortnight** while "
                     "your course is in session, and unlimited hours during scheduled course breaks. Students "
                     "on a master's by research or a PhD have no cap.\n\nTypical student jobs pay around "
                     "A$24–32 an hour — retail, hospitality, tutoring, campus roles, warehousing. That covers "
                     "living costs for many students but will not cover tuition, so do not plan your budget "
                     "around it.\n\nTwo warnings. The hour limit is a visa condition and breaching it can cost "
                     "you the visa. And cash-in-hand work below award wages is both illegal and common — "
                     "insist on a payslip and a Tax File Number.\n\nThese caps change; confirm the current "
                     "figure on the Home Affairs site.",
                "see": [("Official work conditions", HOME_AFFAIRS)],
                "next": ["How do I find part-time jobs on campus?", "How can I manage my finances while studying?"],
            },
        ],
    },

    # =====================================================================
    {
        "key": "visa",
        "title": "Visa Guidance",
        "blurb": "The student visa process, documents, funds and interviews.",
        "items": [
            {
                "q": "What is the visa process for each country?",
                "kw": [["visa process", "visa procedure", "how to apply for visa", "visa steps", "subclass 500"],
                       ["visa", "process", "how", "step", "apply", "country"]],
                "a": "For Australia it is the **subclass 500 student visa**, applied for online, and the "
                     "sequence is:\n\n"
                     "1. Accept your offer and pay the tuition deposit\n"
                     "2. Receive your **CoE** (Confirmation of Enrolment) from the university\n"
                     "3. Buy **OSHC** health cover for the full length of your visa\n"
                     "4. Write your **Genuine Student (GS)** statement\n"
                     "5. Gather financial evidence, academics and English results\n"
                     "6. Create an ImmiAccount, lodge the application and pay the fee (about A${visa_fee})\n"
                     "7. Complete health checks and biometrics if asked\n"
                     "8. Wait for the decision\n\n"
                     "You cannot lodge before you have the CoE, which is why the deposit and CoE step matters "
                     "so much to the timeline.\n\nUniEra supports Australia only, so I cannot walk you through "
                     "another country's process.",
                "see": [("Official visa information", HOME_AFFAIRS)],
                "next": ["What are the documents required for a student visa?", "How long does the visa process take?"],
            },
            {
                "q": "What are the documents required for a student visa?",
                "kw": [["!visa document", "!document for visa", "!documents for visa", "!documents required for a student visa",
                        "!documents required for student visa", "!document required for visa", "!need for visa",
                        "!visa requirement", "!papers needed for visa", "!papers for visa",
                        "!papers required for visa", "!what papers for visa", "!docs for visa"],
                       ["document", "require", "what", "need", "visa", "list", "submit"]],
                "a": "For a subclass 500 application:\n\n"
                     "• Valid passport\n"
                     "• **CoE** for each course\n"
                     "• **OSHC** policy covering your whole stay\n"
                     "• **Genuine Student (GS)** statement\n"
                     "• Financial evidence — bank statements, loan sanction or sponsor documents\n"
                     "• English test results\n"
                     "• Academic transcripts and certificates\n"
                     "• Passport photographs\n"
                     "• Health examination results, if requested\n"
                     "• Police clearance, if requested\n"
                     "• Form 157A and, for applicants under 18, parental consent and welfare arrangements\n\n"
                     "The GS statement and the financial evidence are where most refusals come from, so put "
                     "the most effort there.",
                "see": [("Official checklist", HOME_AFFAIRS)],
                "next": ["How much bank balance is required for a visa?", "What if my visa is rejected?"],
            },
            {
                "q": "How much bank balance is required for a visa?",
                "kw": [["bank balance", "how much money", "how much fund", "amount required", "minimum balance"],
                       ["visa", "require", "need", "show", "balance", "fund"]],
                "a": "The rule is **first-year tuition + first-year living costs + travel money**. The living "
                     "cost figure is set by the Department of Home Affairs and has been increased several times "
                     "in recent years, so I would rather send you to the current figure than quote one that may "
                     "be out of date — check the Student visa page on the Home Affairs site.\n\nWhat matters "
                     "just as much as the amount: the funds should normally have been held for around three "
                     "months, the source should be explainable, and sudden large deposits shortly before "
                     "lodging raise questions. A loan sanction letter from a recognised lender is accepted and "
                     "is often simpler than showing savings.\n\nIn UniEra's eligibility checker the funds "
                     "figure per tier is stored in the database, so it reflects what our counsellors currently "
                     "advise.",
                "see": [("Official requirements", HOME_AFFAIRS), ("Check eligibility", "/eligibility")],
                "next": ["Do I need to show funds in my name?", "Can I apply for a student loan in India?"],
            },
            {
                "q": "Do I need to show funds in my name?",
                "kw": [["!funds in my name", "!whose name", "!parents account", "!parent account",
                        "!father account", "!fathers account", "!mother account", "!sponsor account",
                        "!someone else account", "!use my father", "!use my parent"],
                       ["fund", "money", "account", "name", "show", "need", "sponsor", "parent", "father"]],
                "a": "Not necessarily. Funds can be in your name, or your **parents', spouse's, grandparents' "
                     "or siblings'** — an acceptable sponsor. If the money is a sponsor's, you need proof of "
                     "the relationship (birth certificate, family certificate) and usually a written "
                     "declaration that they will support you.\n\nA loan sanction letter in your name with a "
                     "co-applicant is also fine and is the most common route for Indian students.\n\nWhat is "
                     "not accepted is money in a friend's or distant relative's account, or funds that appeared "
                     "shortly before lodging without explanation.",
                "next": ["How much bank balance is required for a visa?", "Do I need to show financial proof?"],
            },
            {
                "q": "How long does the visa process take?",
                "kw": [["how long", "processing time", "how much time", "duration", "when will"],
                       ["visa", "process", "take", "decision", "grant", "approve"]],
                "a": "It varies a lot. Many straightforward applications are decided in a few weeks; others "
                     "take several months. Home Affairs publishes current processing times by visa type and "
                     "they move, so check them rather than relying on what a friend experienced last year.\n\n"
                     "What makes it slower: incomplete documents, a health examination being required, a weak "
                     "or templated GS statement, or peak season before the February intake.\n\nPractical "
                     "advice — lodge at least **3 months** before your course starts. If your visa is still "
                     "pending close to the start date, universities will usually defer you to the next intake "
                     "rather than cancel.",
                "see": [("Current processing times", HOME_AFFAIRS)],
                "next": ["What if my visa is rejected?", "Can I travel before my visa start date?"],
            },
            {
                "q": "What if my visa is rejected?",
                "kw": [["!visa reject", "!visa refus", "!visa denied", "!visa is rejected", "!visa gets rejected",
                        "!rejected visa", "!visa refusal"],
                       ["what if", "happen", "can i", "then", "do", "next"]],
                "a": "You get a refusal letter stating the reason, and that reason determines what to do next.\n\n"
                     "The common grounds are an unconvincing Genuine Student statement, insufficient or "
                     "unexplained finances, incomplete documents, or doubts about your academic progression.\n\n"
                     "Your options: reapply with the specific weakness fixed, or seek review through the "
                     "Administrative Review Tribunal within the stated time limit if you believe the decision "
                     "was wrong.\n\nTwo important points. A previous refusal must be **declared** in any future "
                     "visa application anywhere — hiding it is far more damaging than the refusal itself. And "
                     "most universities will refund tuition minus an administration fee if a visa is refused, "
                     "so ask about the refund policy before you pay the deposit.",
                "next": ["Can I reapply for a visa?", "What are the documents required for a student visa?"],
            },
            {
                "q": "Can I reapply for a visa?",
                "kw": [["!reapply for a visa", "!reapply for visa", "!apply for visa again", "!visa again",
                        "!reapply visa", "!re-apply for visa"],
                       ["reapply", "re-apply", "apply again", "second attempt", "another application"],
                       ["visa", "can i", "after rejection", "again", "refused"]],
                "a": "Yes. There is no fixed waiting period for a subclass 500 — you can reapply once you have "
                     "genuinely addressed the refusal reason.\n\nWhat has to change: if it was the GS "
                     "statement, rewrite it properly rather than editing the old one. If it was finances, show "
                     "a cleaner, better-documented source. If it was the course choice looking illogical "
                     "against your background, consider a course that fits your academic history better.\n\n"
                     "You must declare the earlier refusal, and you will need a valid CoE again, which may mean "
                     "a new offer. Reapplying with the same file unchanged will simply be refused again.",
                "next": ["What if my visa is rejected?", "What is a visa interview and how do I prepare?"],
            },
            {
                "q": "What is a visa interview and how do I prepare for it?",
                "kw": [["visa interview", "interview", "credibility interview", "telephonic"],
                       ["prepare", "what is", "how", "visa", "questions", "expect"]],
                "a": "Australia does not routinely hold visa interviews — most subclass 500 applications are "
                     "decided on documents. But Home Affairs may call you for a credibility check, usually by "
                     "phone and often unannounced.\n\nWhat they ask: why this course, why this university, why "
                     "Australia, who is funding you and how, and what you plan to do after you finish.\n\nHow "
                     "to prepare: know your own application. Be able to name your course, your university, your "
                     "campus city, your fees and your funding source without hesitating. Answer consistently "
                     "with your GS statement — contradicting your own written application is the thing that "
                     "actually causes refusals. And answer honestly; a rehearsed script is easy to spot and "
                     "counts against you.",
                "next": ["What if my visa is rejected?", "Is visa counselling included in the services?"],
            },
            {
                "q": "Can I travel before my visa start date?",
                "kw": [["travel before", "enter before", "fly before", "arrive early", "before start date",
                        "when can i travel"],
                       ["visa", "travel", "arrive", "enter", "can i", "before"]],
                "a": "An Australian student visa normally lets you enter up to **90 days before your course "
                     "starts**, and your grant letter states the exact date you may first enter — follow that, "
                     "not a general rule.\n\nMost students arrive 2–4 weeks early, which is sensible: you need "
                     "time to find permanent accommodation, open a bank account, get a SIM and transport card, "
                     "and attend orientation.\n\nArriving too early costs money in temporary accommodation. "
                     "Arriving after your course has started can affect your enrolment, so tell the university "
                     "if your visa is delayed rather than just turning up late.",
                "next": ["What are the pre-departure requirements?", "How do I find accommodation abroad?"],
            },
            {
                "q": "Is visa counselling included in the services?",
                "kw": [["visa counselling", "visa counseling", "visa support", "visa help", "visa assistance",
                        "included in", "part of the package"],
                       ["service", "include", "package", "provide", "offer", "visa", "do you"]],
                "a": "Yes, on the **Premium** and **Elite** packages, which include student visa filing support "
                     "— GS statement guidance, financial document review and help assembling the application.\n\n"
                     "The **Basic** package covers counselling, up to three university applications, document "
                     "review and tracking, but not visa filing.\n\nOne thing no consultancy can promise: the "
                     "visa decision itself is made by the Department of Home Affairs. Anyone guaranteeing a "
                     "visa is not telling you the truth.",
                "see": [("See packages", "/enroll")],
                "next": ["What does the consultancy fee cover?", "What is the visa process?"],
            },
        ],
    },

    # =====================================================================
    {
        "key": "predeparture",
        "title": "Pre-Departure Preparation",
        "blurb": "Packing, accommodation, insurance, flights and arrival.",
        "items": [
            {
                "q": "What are the pre-departure requirements?",
                "kw": [["pre departure", "pre-departure", "predeparture", "before leaving", "before flying",
                        "before i go", "checklist before"],
                       ["requirement", "prepare", "what", "need", "do", "checklist"]],
                "a": "Before you fly, have these sorted:\n\n"
                     "• Visa grant letter, CoE and OSHC policy — printed and on your phone\n"
                     "• Passport valid for at least 6 months beyond your course\n"
                     "• Accommodation for at least the first 2–4 weeks\n"
                     "• Some Australian dollars in cash for the first days\n"
                     "• Bank account opened online, card collected on arrival\n"
                     "• Attested copies of all academic documents\n"
                     "• Prescriptions and a doctor's letter for any medication you carry\n"
                     "• Travel insurance for the journey itself\n"
                     "• University orientation dates in your calendar\n\n"
                     "Elite package students get a pre-departure briefing that walks through all of this.",
                "next": ["What should I pack?", "How do I find accommodation abroad?"],
            },
            {
                "q": "What should I pack?",
                "kw": [["pack", "packing", "what to bring", "luggage", "carry", "suitcase"],
                       ["should i", "what", "list", "bring", "take", "need"]],
                "a": "Pack light — almost everything is available in Australia, usually cheaper than paying "
                     "excess baggage.\n\n**Definitely bring:** all original documents and attested copies, "
                     "prescription medicines with a doctor's letter, spectacles and a copy of the prescription, "
                     "a universal power adapter (Australia uses Type I), and any Indian groceries or spices you "
                     "genuinely cannot replace.\n\n**Do not bother:** bedding, towels, kitchenware, heavy "
                     "winter coats (Australian winters are mild in most cities), or large quantities of "
                     "clothing.\n\n**Do not bring:** food items that breach biosecurity rules. Australia is "
                     "strict about this — declare anything you are unsure about on your arrival card. "
                     "Declaring something is free; failing to declare it carries a fine.",
                "next": ["What are the pre-departure requirements?", "How do I book flight tickets at student rates?"],
            },
            {
                "q": "How do I find accommodation abroad?",
                "kw": [["accommodation", "housing", "where to live", "place to stay", "flat", "apartment",
                        "hostel", "homestay", "rent a"],
                       ["find", "how", "get", "book", "search", "abroad", "arrange"]],
                "a": "Four realistic options:\n\n"
                     "• **University halls** — safest and easiest for the first semester, usually the most "
                     "expensive. Book early, they fill up.\n"
                     "• **Purpose-built student accommodation** — Scape, Iglu and similar. Furnished, bills "
                     "included, book from India.\n"
                     "• **Shared apartment** — cheapest per person and the most common choice after the first "
                     "few months.\n"
                     "• **Homestay** — living with a local family, good for a first landing and for English.\n\n"
                     "Practical advice: book somewhere temporary for the first 2–4 weeks and find permanent "
                     "housing after you arrive, once you have seen the place and the commute. **Never pay a "
                     "bond or rent for an unseen property to an individual** — rental scams targeting new "
                     "international students are common.\n\nUniEra's Accommodation page lists verified "
                     "properties near campuses.",
                "see": [("Find accommodation", "/portal/accommodation")],
                "next": ["What should I pack?", "What support services are available once I arrive?"],
            },
            {
                "q": "Can I work part-time while studying?",
                "kw": [["work part time", "part time while", "job while study", "earn while"],
                       ["can i", "allowed", "study", "work", "permit"]],
                "a": "Yes — currently up to **48 hours per fortnight** while your course is running, and "
                     "unlimited hours during scheduled breaks. Research master's and PhD students have no cap.\n\n"
                     "Expect roughly A$24–32 an hour. That typically covers living expenses, not tuition.\n\n"
                     "Get a **Tax File Number** as soon as you arrive — without it you are taxed at a much "
                     "higher rate — and always insist on a payslip. Work limits are a visa condition, so track "
                     "your hours.",
                "see": [("Official work conditions", HOME_AFFAIRS)],
                "next": ["How do I find part-time jobs on campus?", "Are part-time jobs allowed for international students?"],
            },
            {
                "q": "What are the travel restrictions or COVID protocols (if any)?",
                "kw": [["covid", "travel restriction", "quarantine", "vaccination", "protocol", "pandemic"],
                       ["restriction", "rule", "requirement", "travel", "any", "current"]],
                "a": "Australia removed its COVID-era entry restrictions and no longer requires proof of "
                     "vaccination or quarantine for entry. Normal immigration and biosecurity rules apply.\n\n"
                     "That said, entry rules are exactly the kind of thing that can change at short notice, so "
                     "check the Home Affairs and Smartraveller sites in the week before you fly rather than "
                     "relying on this answer.\n\nSeparately, some universities and health-related courses have "
                     "their own immunisation requirements for placements — that is an enrolment requirement, "
                     "not an entry one.",
                "see": [("Official entry requirements", HOME_AFFAIRS)],
                "next": ["What are the pre-departure requirements?", "Do I need travel and health insurance?"],
            },
            {
                "q": "How do I book flight tickets at student rates?",
                "kw": [["flight", "ticket", "airfare", "book flight", "airline", "student fare",
                        "student discount"],
                       ["book", "how", "cheap", "rate", "student", "get", "price"]],
                "a": "Several airlines offer student fares on India–Australia routes, usually with extra "
                     "baggage allowance — often 30–40 kg instead of the standard 23 kg, which is worth more "
                     "than the fare discount itself. Singapore Airlines, Malaysia Airlines, Qantas, Emirates "
                     "and Thai Airways have run student fares; you will need your CoE or visa grant as proof.\n\n"
                     "Book 6–8 weeks ahead. Avoid the mid-January and late-June peaks when every student flies "
                     "at once. One-way is usually fine — you will not be returning for a year or more.\n\n"
                     "Budget roughly A${airfare} for the flight. Student travel agencies such as STA-type "
                     "specialists often beat airline websites for these fares.",
                "next": ["What should I pack?", "What are the pre-departure requirements?"],
            },
            {
                "q": "Do I need travel and health insurance?",
                "kw": [["insurance", "oshc", "health cover", "medical cover", "travel insurance"],
                       ["need", "require", "must", "do i", "mandatory", "buy"]],
                "a": "**OSHC (Overseas Student Health Cover) is mandatory** for a student visa and must cover "
                     "your entire visa period — not just your course. You cannot be granted a visa without it. "
                     "Budget around A${oshc} per year for a single student; family cover costs more.\n\nOSHC "
                     "covers doctor visits, hospital treatment, emergency ambulance and some prescriptions. It "
                     "does not cover dental, optical or physiotherapy, so some students add extras cover.\n\n"
                     "Separate **travel insurance** for the journey itself is optional but cheap, and covers "
                     "things OSHC does not — lost baggage, trip cancellation, and the gap before your OSHC "
                     "starts.",
                "next": ["What is the visa process?", "What support services are available once I arrive?"],
            },
            {
                "q": "What support services are available once I arrive?",
                "kw": [["support service", "help once i arrive", "after arrival", "on arrival", "student support",
                        "help do universities", "help from university", "university help", "help students"],
                       ["service", "support", "available", "help", "arrive", "get", "what", "universit"]],
                "a": "Australian universities have more support than most students use:\n\n"
                     "• **International student office** — visa, enrolment and general advice\n"
                     "• **Free counselling and mental health services** — confidential, included in your fees\n"
                     "• **Academic skills support** — writing, referencing, study skills\n"
                     "• **Careers service** — resume checks, interview practice, internships\n"
                     "• **Student associations** — including Indian societies at almost every campus\n"
                     "• **Airport pickup and orientation** — many universities offer this free, book in advance\n\n"
                     "The counselling services are genuinely worth knowing about before you need them — the "
                     "first semester abroad is harder than most students expect, and these are already paid for.",
                "next": ["How can I manage homesickness or cultural differences?", "How do I find part-time jobs on campus?"],
            },
            {
                "q": "How do I get a local SIM card and set up banking?",
                "kw": [["sim", "sim card", "phone", "mobile", "network", "telecom"],
                       ["get", "how", "local", "set up", "buy", "banking"]],
                "a": "**SIM** — buy a prepaid SIM at the airport or any supermarket on day one. Telstra has "
                     "the best coverage, Optus and Vodafone are cheaper, and resellers like Amaysim, Boost and "
                     "Lebara are cheapest. Expect A$20–40 a month with generous data. You just need your "
                     "passport.\n\n**Banking** — open the account online from India before you fly, then visit "
                     "a branch with your passport to verify. Commonwealth, ANZ, Westpac and NAB all do this. "
                     "Student accounts have no monthly fee.\n\n**Also in week one:** apply for a Tax File "
                     "Number online (free, needed before you work) and get a student transport concession card.",
                "next": ["How do I open a foreign bank account?", "What are the pre-departure requirements?"],
            },
            {
                "q": "What apps or platforms are useful for international students?",
                "kw": [["app", "apps", "platform", "website", "tool", "useful"],
                       ["student", "international", "useful", "which", "recommend", "helpful"]],
                "a": "The ones students actually end up using in Australia:\n\n"
                     "• **Transport** — Opal (Sydney), myki (Melbourne), Translink (Brisbane), or Google Maps\n"
                     "• **Housing** — Flatmates.com.au, realestate.com.au, Domain\n"
                     "• **Jobs** — Seek, Indeed, Jora, and your university's careers portal\n"
                     "• **Groceries** — Woolworths and Coles apps for weekly specials; Half Price app for deals\n"
                     "• **Money** — Wise or Remitly for sending money home, far cheaper than bank transfers\n"
                     "• **Study** — your university's own LMS (Canvas, Moodle or Blackboard)\n"
                     "• **Health** — HealthDirect for symptom advice, your OSHC provider's app for claims\n\n"
                     "And your university's own student app, which usually has timetables, maps and campus alerts.",
                "next": ["What support services are available once I arrive?", "How do I find part-time jobs on campus?"],
            },
        ],
    },

    # =====================================================================
    {
        "key": "postarrival",
        "title": "Post-Arrival & Career Opportunities",
        "blurb": "Internships, jobs, post-study work, PR and settling in.",
        "items": [
            {
                "q": "Can I apply for internships during my studies?",
                "kw": [["internship", "intern", "placement", "work experience during"],
                       ["can i", "apply", "during", "studies", "get", "find"]],
                "a": "Yes, and you should — an Australian internship on your resume is the single biggest "
                     "advantage when applying for graduate jobs.\n\nThree routes: **course-embedded** "
                     "internships (Work Integrated Learning, which many Australian degrees include and which "
                     "often do not count against your work-hour limit), **university-arranged** placements "
                     "through the careers service, and **self-applied** internships via Seek, LinkedIn or "
                     "direct approaches.\n\nStart looking in your first semester, not your last. Paid "
                     "internships count towards your work-hour cap; check with your university whether a "
                     "course-required placement is exempt.",
                "next": ["How do I find part-time jobs on campus?", "How do I build a resume and apply for jobs abroad?"],
            },
            {
                "q": "How do I find part-time jobs on campus?",
                "kw": [["campus job", "on campus", "university job", "find job", "part time job"],
                       ["how", "find", "get", "apply", "campus", "job", "work"]],
                "a": "On-campus jobs are the easiest to get and the most flexible around classes — library "
                     "assistant, lab demonstrator, student ambassador, campus café, IT help desk, research "
                     "assistant.\n\nWhere to look: your university's **student jobs portal** (every Australian "
                     "university has one), the student union, and noticeboards in your faculty. Ask your "
                     "course coordinator about tutoring and demonstrating — those pay best and are rarely "
                     "advertised widely.\n\nApply in the first two weeks of semester, which is when most "
                     "positions open. You will need a Tax File Number and an Australian bank account before "
                     "you can be paid.",
                "next": ["Can I apply for internships during my studies?", "Are part-time jobs allowed?"],
            },
            {
                "q": "Can I stay in the country after graduation?",
                "kw": [["stay after", "after graduation", "stay back", "remain", "live there after"],
                       ["can i", "country", "australia", "graduation", "stay", "work"]],
                "a": "Yes. Australia has one of the better post-study options — the **Temporary Graduate visa "
                     "(subclass 485)**, which lets you live and work with no restrictions for a period "
                     "depending on your qualification:\n\n"
                     "• Bachelor's or master's by coursework — around 2 years\n"
                     "• Master's by research — around 3 years\n"
                     "• PhD — around 4 years\n\n"
                     "Studying at a **regional campus** can add an extra year or two on top.\n\nYou generally "
                     "need to have studied at least two academic years in Australia, hold an eligible "
                     "qualification and apply within six months of finishing. Age limits and conditions apply "
                     "and have changed recently — check the current rules on Home Affairs before relying on "
                     "any specific duration.",
                "see": [("Official 485 information", HOME_AFFAIRS)],
                "next": ["What is the process to apply for a post-study work visa?", "What are the chances of getting PR?"],
            },
            {
                "q": "What is the process to apply for a post-study work visa?",
                "kw": [["!485", "!post study work", "!post-study work", "!graduate visa", "!temporary graduate",
                        "!work visa after"],
                       ["process", "apply", "how", "visa", "step", "get"]],
                "a": "For the subclass 485:\n\n"
                     "1. Finish your course and get your **completion letter** and academic transcript\n"
                     "2. Have a valid English test result — often required again, and it must be current\n"
                     "3. Apply for an **AFP police clearance**\n"
                     "4. Hold health insurance covering the new visa period\n"
                     "5. Lodge online through ImmiAccount, within 6 months of course completion\n\n"
                     "The two things that catch people out: your English test may have expired since you "
                     "applied for your student visa, and the six-month window runs from course completion, not "
                     "from graduation ceremony.\n\nRequirements and age limits change, so confirm the current "
                     "position on Home Affairs.",
                "see": [("Official 485 information", HOME_AFFAIRS)],
                "next": ["Can I stay in the country after graduation?", "What are the chances of getting PR?"],
            },
            {
                "q": "What are the chances of getting PR (Permanent Residency)?",
                "kw": [["pr", "permanent residency", "permanent resident", "immigration", "settle",
                        "citizenship"],
                       ["chance", "get", "how", "possible", "apply", "after", "process"]],
                "a": "Possible, but I want to be straight with you: it is not automatic and it has become "
                     "harder, not easier.\n\nAustralia's skilled migration runs on a **points test** — age, "
                     "English, qualifications, Australian study, work experience and state nomination all add "
                     "points. Points are scored against other applicants, and the pass mark moves with demand. "
                     "Studying regionally, having an occupation on a skills list, and getting state nomination "
                     "all help significantly.\n\nWhat I would not do is choose a course because someone told "
                     "you it guarantees PR. Occupation lists change, and students who picked a course purely "
                     "for migration points and then found the list had changed are a common and avoidable "
                     "problem.\n\nFor anything binding, speak to a **registered migration agent (MARA)** — "
                     "education consultants, UniEra included, are not licensed to give migration advice.",
                "next": ["Can I stay in the country after graduation?", "What is the process for a post-study work visa?"],
            },
            {
                "q": "How do I build a resume and apply for jobs abroad?",
                "kw": [["build resume", "job application", "apply for jobs", "get a job", "job search",
                        "find work"],
                       ["resume", "how", "abroad", "job", "build", "apply", "australia"]],
                "a": "An Australian resume is different from an Indian one. Keep it to 1–2 pages, lead with a "
                     "short professional summary, and write achievements with numbers rather than listing "
                     "duties. **Leave out photo, age, marital status, father's name and gender** — standard in "
                     "India, inappropriate here. Include 2–3 referees or write \"available on request\".\n\n"
                     "Where to apply: Seek and LinkedIn for most roles, GradConnection and your university's "
                     "careers portal for graduate programmes (these open 6–12 months before the start date, so "
                     "apply in your second-last semester).\n\nTwo things that matter more than the resume: "
                     "stating your work rights clearly on it, and networking. A lot of Australian hiring "
                     "happens through referrals, so use your university's alumni network and industry meetups.",
                "next": ["Can I apply for internships during my studies?", "What is a resume/CV format for international applications?"],
            },
            {
                "q": "Are international degrees valid in India?",
                "kw": [["valid in india", "recognised in india", "recognized in india", "accepted in india",
                        "equivalence", "aiu"],
                       ["degree", "valid", "india", "recognise", "accept", "back home"]],
                "a": "Yes. Degrees from recognised Australian universities are accepted in India for "
                     "employment, and the **Association of Indian Universities (AIU)** issues equivalence "
                     "certificates for further study or government jobs.\n\nTwo things to check before you "
                     "enrol rather than after: that the university is on the AIU's recognised list, and — for "
                     "regulated professions — that the relevant Indian body accepts it. Medicine, law, "
                     "architecture, engineering and accountancy have their own recognition requirements, and a "
                     "foreign degree in those fields may need additional exams or registration in India.\n\n"
                     "For most IT, business and general fields, no additional step is needed.",
                "next": ["Can I stay in the country after graduation?", "What are the best courses in demand?"],
            },
            {
                "q": "Can I transfer to another university later?",
                "kw": [["transfer", "change universit", "switch universit", "move to another"],
                       ["can i", "later", "after", "possible", "universit", "another"]],
                "a": "Yes, but there are rules and the order matters.\n\nWithin the **first six months** of "
                     "your principal course you normally need a **release letter** from your current "
                     "university, which they can refuse. After six months you can usually transfer without "
                     "one.\n\nEither way you will need an offer and a new **CoE** from the new university, you "
                     "must notify Home Affairs, and credit transfer for completed subjects is at the new "
                     "university's discretion — you may lose some.\n\nIf the new course is at a lower level "
                     "than the one on your visa, you may need a new visa altogether. Do not stop attending "
                     "your current course before the transfer is confirmed — that is a visa condition breach.",
                "next": ["Can I change my course after getting admitted?", "What is the visa process?"],
            },
            {
                "q": "What kind of networking or student communities should I join?",
                "kw": [["!make friends", "!making friends", "!meet people", "!meet new people", "!social life"],
                       ["network", "community", "club", "society", "group", "association", "friends"],
                       ["join", "should i", "which", "student", "networking", "kind", "how"]],
                "a": "Three layers, and students usually only do the first:\n\n"
                     "• **Cultural societies** — Indian student associations exist at almost every Australian "
                     "campus and are the easiest first landing, especially in your first month.\n"
                     "• **Course and faculty societies** — these are where classmates become study groups and "
                     "later job referrals.\n"
                     "• **Professional bodies and industry meetups** — ACS for IT, Engineers Australia, CPA "
                     "Australia. Most offer cheap student membership, and this is where actual job leads come "
                     "from.\n\n"
                     "If you only do one thing beyond your own community: go to industry meetups in your "
                     "field. Students who stay entirely within the Indian student community often graduate "
                     "with a good degree and no local network, and the local network is what gets interviews.",
                "next": ["How can I manage homesickness or cultural differences?", "How do I build a resume and apply for jobs abroad?"],
            },
            {
                "q": "How can I manage homesickness or cultural differences?",
                "kw": [["homesick", "home sick", "miss home", "lonely", "culture shock", "cultural difference",
                        "adjust", "settle in", "mental health"],
                       ["manage", "handle", "cope", "deal", "how", "advice", "tips"]],
                "a": "Homesickness is close to universal in the first few months, and it is not a sign you made "
                     "the wrong decision. It tends to peak somewhere between weeks three and eight, once the "
                     "novelty has worn off but routines have not formed yet.\n\nWhat genuinely helps: keep a "
                     "fixed weekly call home rather than constant contact, build a routine quickly, cook food "
                     "you know, and say yes to things in the first month even when you do not feel like it. "
                     "Having one person you can call locally makes a bigger difference than anything else.\n\n"
                     "On cultural differences: Australian workplaces and classrooms are more informal than "
                     "Indian ones — first names with lecturers, questions and disagreement encouraged, and "
                     "punctuality taken seriously. None of that is rudeness in either direction, just a "
                     "different norm.\n\nIf it stops lifting after a couple of months, or you are struggling "
                     "to sleep, eat or attend classes, please use your university's **free and confidential "
                     "counselling service**. It is already covered by your fees and it is a normal thing to "
                     "use, not a last resort.",
                "next": ["What support services are available once I arrive?", "What communities should I join?"],
            },
        ],
    },
]


# ---------------------------------------------------------------- derived views
ALL_ITEMS = [dict(it, stage=s["key"], stage_title=s["title"]) for s in STAGES for it in s["items"]]

STAGE_TITLES = {s["key"]: s["title"] for s in STAGES}


def topics():
    """Stage list with questions — powers 'browse what I can answer' in the widget."""
    return [
        {
            "key": s["key"],
            "title": s["title"],
            "blurb": s["blurb"],
            "questions": [it["q"] for it in s["items"]],
        }
        for s in STAGES
    ]


def question_count():
    return len(ALL_ITEMS)


# ---------------------------------------------------------------- matching
import re as _re

# words too common to tell two questions apart
_STOP = {
    "a", "an", "the", "is", "are", "was", "do", "does", "did", "i", "me", "my", "we", "our", "you",
    "your", "it", "to", "of", "in", "on", "for", "and", "or", "if", "can", "will", "would", "should",
    "what", "which", "how", "when", "where", "who", "why", "be", "have", "has", "get", "there",
    "that", "this", "with", "from", "at", "as", "by", "about", "any", "all", "s", "t", "am", "pls",
    "please", "tell", "know", "want", "need", "hi", "hello", "thanks",
}


def _tokens(text):
    return {w for w in _re.findall(r"[a-z]+", (text or "").lower()) if w not in _STOP and len(w) > 2}


def _normalise(text):
    """Lower-cased, padded with spaces so 'word' boundary checks are easy."""
    t = " " + _re.sub(r"[^a-z0-9%\s]+", " ", (text or "").lower()) + " "
    return _re.sub(r"\s+", " ", t)


def score_item(item, text, toks):
    """How well one knowledge-base entry answers this message. 0.0 - 1.0+."""
    groups = item["kw"]
    hits = 0
    strong = False
    for group in groups:
        for phrase in group:
            must = phrase.startswith("!")
            needle = phrase[1:] if must else phrase
            if needle in text:
                hits += 1
                if must:
                    strong = True
                break
    q_toks_strong = _tokens(item["q"])
    if strong:
        # still rank by wording, so "documents for a student visa" beats the
        # general "what documents are required" entry
        ov = len(q_toks_strong & toks) / len(q_toks_strong) if q_toks_strong else 0
        return round(1.3 + ov * 0.5, 4)

    base = hits / len(groups) if groups else 0.0
    if hits == 0:
        return 0.0
    # every keyword group matched is a strong signal; one of several is weak
    if hits < len(groups):
        base *= 0.55

    # overlap with the canonical question wording breaks ties between
    # entries that share keywords (e.g. two different scholarship questions)
    q_toks = _tokens(item["q"])
    overlap = len(q_toks & toks) / len(q_toks) if q_toks else 0
    return round(base + overlap * 0.45, 4)


# --- second pass: plain word overlap, so paraphrases still land somewhere ---
# Rare words identify a topic far better than common ones ("homesick" is worth
# more than "study"), so each word is weighted by how few entries use it.

def _item_tokens(item):
    bag = _tokens(item["q"])
    for group in item["kw"]:
        for phrase in group:
            bag |= _tokens(phrase.lstrip("!"))
    return bag


_BAGS = [(_item_tokens(it), it) for it in ALL_ITEMS]

_DF = {}
for _bag, _it in _BAGS:
    for _w in _bag:
        _DF[_w] = _DF.get(_w, 0) + 1

_N = len(_BAGS) or 1


def _weight(word):
    """Rare across the knowledge base -> worth more."""
    df = _DF.get(word, 0)
    if df == 0:
        return 0.0
    return 1.0 / (1.0 + df) ** 0.5


def overlap_score(item_bag, toks):
    shared = item_bag & toks
    if not shared:
        return 0.0
    got = sum(_weight(w) for w in shared)
    total = sum(_weight(w) for w in toks if _DF.get(w))
    return round(got / total, 4) if total else 0.0


def best_match(message, threshold=0.5, loose_threshold=0.45):
    """Best knowledge-base answer for a message, or None.

    Two passes: hand-written keywords first (precise), then weighted word
    overlap (catches paraphrasing and typos). Returns (item, score).

    The caller decides whether to use it — live database answers take
    priority when the question names a university, a city, or the
    student's own application.
    """
    text = _normalise(message)
    toks = _tokens(message)
    if not toks:
        return None, 0.0

    best, best_score = None, 0.0
    for item in ALL_ITEMS:
        s = score_item(item, text, toks)
        if s > best_score:
            best, best_score = item, s
    if best_score >= threshold:
        return best, best_score

    # nothing matched on keywords — fall back to word overlap
    alt, alt_score = None, 0.0
    for bag, item in _BAGS:
        s = overlap_score(bag, toks)
        if s > alt_score:
            alt, alt_score = item, s
    if alt_score >= loose_threshold:
        return alt, round(alt_score, 4)

    return None, max(best_score, alt_score)


def stage_of(message):
    """Which counselling stage a message is probably about ('' if unclear)."""
    item, _ = best_match(message, threshold=0.35)
    return item["stage"] if item else ""
