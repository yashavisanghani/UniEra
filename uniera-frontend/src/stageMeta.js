// Stage names and colours for the student journey.
// Plain constants (no components) so React Fast Refresh stays happy.
// The keys mirror stages.py on the backend, so both sides agree.

export const JOURNEY = [
  { key: "registered", label: "Registered" },
  { key: "profile", label: "Profile Submitted" },
  { key: "enrolled", label: "Enrolled" },
  { key: "applied", label: "Applied" },
  { key: "with_university", label: "With University" },
  { key: "offer", label: "Offer Received" },
  { key: "accepted", label: "Offer Accepted" },
  { key: "visa", label: "Visa Stage" },
  { key: "granted", label: "Visa Granted" },
];

export const STAGE_LABEL = Object.fromEntries(JOURNEY.map((s) => [s.key, s.label]));

// cold grey at the start -> warm violet in the middle -> green at the finish
export const STAGE_TONE = {
  registered: "bg-slate-100 text-slate-600 border-slate-200",
  profile: "bg-sky-50 text-sky-700 border-sky-200",
  enrolled: "bg-violet-50 text-[#7c3aed] border-violet-200",
  applied: "bg-indigo-50 text-indigo-700 border-indigo-200",
  with_university: "bg-amber-50 text-amber-700 border-amber-200",
  offer: "bg-teal-50 text-teal-700 border-teal-200",
  accepted: "bg-emerald-50 text-emerald-700 border-emerald-200",
  visa: "bg-cyan-50 text-cyan-700 border-cyan-200",
  granted: "bg-green-600 text-white border-green-600",
};

const BAR = {
  registered: "bg-slate-400",
  profile: "bg-sky-500",
  enrolled: "bg-violet-500",
  applied: "bg-indigo-500",
  with_university: "bg-amber-500",
  offer: "bg-teal-500",
  accepted: "bg-emerald-500",
  visa: "bg-cyan-500",
  granted: "bg-green-600",
};

export const stageBar = (key) => BAR[key] || BAR.registered;
