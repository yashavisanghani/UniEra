// "You are here" strip across the top of the student dashboard.
// Shows the nine stages of the UniEra journey with the student's current one
// highlighted, so a student always knows what happens next.
import { Link } from "react-router-dom";
import { Check } from "lucide-react";
import { Card } from "./ui";
import { JOURNEY as FALLBACK, STAGE_LABEL } from "../stageMeta";

const NEXT_STEP = {
  registered: { text: "Fill in your enrolment profile to continue.", to: "/enroll", cta: "Complete profile" },
  profile: { text: "Choose a package and pay to unlock your Student Portal.", to: "/enroll", cta: "Choose a package" },
  enrolled: { text: "Shortlist universities and send your first application.", to: "/portal/universities", cta: "Browse universities" },
  applied: { text: "Your counsellor is reviewing the file. Keep an eye on document requests.", to: "/portal/applications", cta: "View applications" },
  with_university: { text: "Lodged with the university — decisions usually take 2–6 weeks.", to: "/portal/applications", cta: "Track status" },
  offer: { text: "You have an offer. Review the conditions and accept it.", to: "/portal/offers", cta: "View offer" },
  accepted: { text: "Next: pay the tuition deposit so the university can issue your CoE.", to: "/portal/payments", cta: "Payments" },
  visa: { text: "CoE issued — your subclass 500 visa application is in progress.", to: "/portal/applications", cta: "Track status" },
  granted: { text: "Visa granted. Time to book accommodation and flights.", to: "/portal/accommodation", cta: "Find accommodation" },
};

export default function JourneyStrip({ journey, stage, stageIndex = 0, label }) {
  const steps = journey?.length ? journey : FALLBACK;
  const idx = Math.max(0, Math.min(stageIndex ?? 0, steps.length - 1));
  const next = NEXT_STEP[stage] || null;
  const percent = Math.round((idx / (steps.length - 1)) * 100);

  return (
    <Card className="p-5">
      <div className="flex flex-wrap items-center justify-between gap-2 mb-4">
        <div>
          <p className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Your journey</p>
          <p className="font-bold text-[#1e1147] text-lg leading-tight">
            {label || STAGE_LABEL[stage] || "Registered"}
          </p>
        </div>
        <span className="text-xs text-slate-500">
          Step {idx + 1} of {steps.length} · {percent}% of the way
        </span>
      </div>

      {/* the rail */}
      <div className="relative">
        <div className="absolute left-0 right-0 top-[11px] h-1 bg-slate-100 rounded-full" />
        <div
          className="absolute left-0 top-[11px] h-1 rounded-full bg-gradient-to-r from-[#1e1147] to-[#7c3aed] transition-all"
          style={{ width: `${percent}%` }}
        />
        <ol className="relative flex justify-between">
          {steps.map((s, i) => {
            const done = i < idx;
            const now = i === idx;
            return (
              <li key={s.key} className="flex flex-col items-center flex-1 min-w-0" title={s.hint || s.label}>
                <span
                  className={`w-6 h-6 rounded-full flex items-center justify-center text-[10px] font-bold border-2 bg-white transition ${
                    done
                      ? "border-[#7c3aed] text-[#7c3aed]"
                      : now
                      ? "border-[#7c3aed] bg-[#7c3aed] text-white ring-4 ring-violet-100"
                      : "border-slate-200 text-slate-300"
                  }`}
                >
                  {done ? <Check size={12} /> : i + 1}
                </span>
                <span
                  className={`mt-2 text-[10px] leading-tight text-center px-0.5 hidden sm:block ${
                    now ? "text-[#1e1147] font-semibold" : done ? "text-slate-500" : "text-slate-300"
                  }`}
                >
                  {s.label}
                </span>
              </li>
            );
          })}
        </ol>
      </div>

      {next && (
        <div className="mt-5 pt-4 border-t border-slate-100 flex flex-wrap items-center justify-between gap-3">
          <p className="text-sm text-slate-600">
            <span className="font-semibold text-slate-800">Next:</span> {next.text}
          </p>
          <Link
            to={next.to}
            className="text-sm font-medium text-[#7c3aed] hover:underline whitespace-nowrap"
          >
            {next.cta} &rarr;
          </Link>
        </div>
      )}
    </Card>
  );
}
