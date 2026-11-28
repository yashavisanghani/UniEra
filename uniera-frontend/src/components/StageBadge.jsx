// Where a student currently is in the UniEra journey.
import { STAGE_TONE, STAGE_LABEL } from "../stageMeta";

export default function StageBadge({ stage, label, className = "" }) {
  const key = stage || "registered";
  return (
    <span
      className={`inline-block text-[11px] font-semibold px-2.5 py-1 rounded-full border whitespace-nowrap ${
        STAGE_TONE[key] || STAGE_TONE.registered
      } ${className}`}
    >
      {label || STAGE_LABEL[key] || key}
    </span>
  );
}
