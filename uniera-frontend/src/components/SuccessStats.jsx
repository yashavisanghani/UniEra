// "Our track record" section on the home page.
// Everything here comes from GET /public/success — the outcomes table plus the
// live application pipeline. If there are no outcomes recorded yet the whole
// section hides itself rather than showing invented numbers.
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { Award, Plane, GraduationCap, Briefcase, TrendingUp, ArrowRight, Quote, Info } from "lucide-react";
import { api, money, moneyShort } from "../api";
import { useCurrency } from "../currency";
import { Card } from "./ui";

function Ring({ percent, tone = "#7c3aed" }) {
  const r = 34;
  const c = 2 * Math.PI * r;
  const p = Math.max(0, Math.min(100, Number(percent) || 0));
  return (
    <svg viewBox="0 0 80 80" className="w-20 h-20 -rotate-90" aria-hidden="true">
      <circle cx="40" cy="40" r={r} fill="none" stroke="#ece9fe" strokeWidth="8" />
      <circle
        cx="40"
        cy="40"
        r={r}
        fill="none"
        stroke={tone}
        strokeWidth="8"
        strokeLinecap="round"
        strokeDasharray={c}
        strokeDashoffset={c - (c * p) / 100}
      />
    </svg>
  );
}

function RateCard({ icon: Icon, percent, label, caption, tone }) {
  return (
    <Card className="p-6 text-center">
      <div className="relative inline-flex items-center justify-center mb-3">
        <Ring percent={percent} tone={tone} />
        <span className="absolute text-xl font-bold text-[#1e1147]">{percent}%</span>
      </div>
      <p className="font-semibold text-[#1e1147] flex items-center justify-center gap-1.5">
        <Icon size={16} className="text-[#7c3aed]" /> {label}
      </p>
      <p className="text-xs text-slate-500 mt-1 leading-relaxed">{caption}</p>
    </Card>
  );
}

export default function SuccessStats() {
  useCurrency(); // amounts follow the AUD / INR switch
  const [d, setD] = useState(null);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    api
      .get("/public/success")
      .then((r) => setD(r.data))
      .catch(() => setFailed(true));
  }, []);

  // nothing recorded yet (or the backend is down) -> show nothing at all
  if (failed || !d || !d.students_placed_abroad) return null;

  const [from, to] = d.years || [];
  const stories = (d.stories || []).filter((s) => s.quote).slice(0, 3);

  return (
    <section className="bg-slate-50 py-20" id="success">
      <div className="max-w-[1400px] mx-auto px-4 sm:px-8">
        <div className="mb-10 text-center max-w-2xl mx-auto">
          <p className="text-sm font-semibold text-[#7c3aed] uppercase tracking-wider mb-2">Track record</p>
          <h2 className="text-3xl sm:text-4xl font-bold text-[#1e1147] mb-3">Where our students end up</h2>
          <p className="text-slate-600">
            Results from the {d.students_placed_abroad} students UniEra has guided through the full process
            {from && to ? ` between ${from} and ${to}` : ""}.
          </p>

          {/* Say plainly what these numbers are built from. Sample records
              loaded for a demo are labelled as such rather than shown as if
              they were real student outcomes. */}
          {d.disclosure && (
            <p
              className={`mt-4 inline-flex items-start gap-2 text-left text-xs rounded-lg px-3 py-2 border ${
                d.basis === "real"
                  ? "bg-emerald-50 border-emerald-200 text-emerald-800"
                  : "bg-amber-50 border-amber-200 text-amber-900"
              }`}
            >
              <Info size={14} className="shrink-0 mt-0.5" />
              <span>
                {d.basis !== "real" && <b>Sample data. </b>}
                {d.disclosure}
              </span>
            </p>
          )}
        </div>

        {/* four headline rates */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5 mb-10">
          <RateCard
            icon={GraduationCap}
            percent={d.offer_rate}
            label="Offer rate"
            caption={`${d.offers} of ${d.students_placed_abroad} students received a university offer`}
            tone="#7c3aed"
          />
          <RateCard
            icon={Plane}
            percent={d.visa_success_rate}
            label="Visa success"
            caption={`${d.visas} subclass 500 student visas granted`}
            tone="#0ea5e9"
          />
          <RateCard
            icon={Award}
            percent={d.scholarship_rate}
            label="Won a scholarship"
            caption={`${d.scholarship_students} students, ${moneyShort(d.scholarship_total_aud)} awarded in total`}
            tone="#10b981"
          />
          <RateCard
            icon={Briefcase}
            percent={d.placement_rate}
            label="Working in Australia"
            caption={
              d.avg_salary_aud
                ? `${d.placed} placed, averaging ${money(d.avg_salary_aud)} a year`
                : `${d.placed} students placed after graduating`
            }
            tone="#f59e0b"
          />
        </div>

        {/* live pipeline, so the page also shows what is happening right now */}
        {d.live?.applications > 0 && (
          <Card className="p-5 mb-10 flex flex-wrap items-center justify-center gap-x-10 gap-y-3 text-sm">
            <span className="flex items-center gap-2 text-slate-500">
              <TrendingUp size={16} className="text-[#7c3aed]" /> Live right now:
            </span>
            <span className="text-slate-700">
              <strong className="text-[#1e1147] text-lg">{d.live.applications}</strong> applications in the system
            </span>
            <span className="text-slate-700">
              <strong className="text-[#1e1147] text-lg">{d.live.in_progress}</strong> being processed
            </span>
            <span className="text-slate-700">
              <strong className="text-[#1e1147] text-lg">{d.live.offers}</strong> offers received
            </span>
          </Card>
        )}

        {/* a few student stories */}
        {stories.length > 0 && (
          <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
            {stories.map((s) => (
              <Card key={s.outcome_id} className="p-6 flex flex-col">
                <Quote size={22} className="text-violet-200 mb-3" />
                <p className="text-slate-700 leading-relaxed flex-1">{s.quote}</p>

                <div className="flex flex-wrap gap-2 mt-5">
                  {s.scholarship_aud > 0 && (
                    <span className="text-[11px] font-semibold bg-emerald-50 text-emerald-700 px-2.5 py-1 rounded-full">
                      {money(s.scholarship_aud)} scholarship
                    </span>
                  )}
                  {s.got_visa === 1 && (
                    <span className="text-[11px] font-semibold bg-sky-50 text-sky-700 px-2.5 py-1 rounded-full">
                      Visa granted
                    </span>
                  )}
                  {s.placed === 1 && s.employer && (
                    <span className="text-[11px] font-semibold bg-amber-50 text-amber-700 px-2.5 py-1 rounded-full">
                      Now at {s.employer}
                    </span>
                  )}
                </div>

                <div className="flex items-center gap-3 pt-4 mt-4 border-t border-slate-100">
                  <div className="w-10 h-10 shrink-0 rounded-full bg-gradient-to-br from-[#1e1147] to-[#7c3aed] text-white flex items-center justify-center font-semibold">
                    {(s.student_name || "S").charAt(0)}
                  </div>
                  <div className="min-w-0">
                    <p className="font-semibold text-[#1e1147] text-sm truncate">
                      {s.student_name}
                      {s.home_city ? <span className="font-normal text-slate-400"> · {s.home_city}</span> : null}
                    </p>
                    <p className="text-xs text-slate-500 truncate">
                      {s.course} — {s.university}
                    </p>
                  </div>
                </div>
              </Card>
            ))}
          </div>
        )}

        <div className="text-center mt-10">
          <Link
            to="/enroll"
            className="inline-flex items-center gap-2 bg-gradient-to-r from-[#1e1147] to-[#7c3aed] text-white px-8 py-3.5 rounded-xl font-medium hover:opacity-90 transition"
          >
            Start your application <ArrowRight size={18} />
          </Link>
          <p className="text-xs text-slate-400 mt-4 max-w-xl mx-auto">
            Figures cover students who completed the full UniEra process. Offers, visas and scholarships are
            decided by universities and the Department of Home Affairs — past results are not a guarantee.
          </p>
        </div>
      </div>
    </section>
  );
}
