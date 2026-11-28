// Live updates over Server-Sent Events.
//
// Every open page holds one connection to /events/stream. When a counsellor
// acts, the server writes to that connection and the page reacts immediately —
// no polling, no refresh. EventSource reconnects by itself if the connection
// drops, so the only thing this file has to do is translate events into a
// toast and a refresh signal.
/* eslint-disable react-refresh/only-export-components */
import { createContext, useContext, useEffect, useRef, useState, useCallback } from "react";
import { Wifi, WifiOff, Bell, X } from "lucide-react";

const API = import.meta.env.VITE_API_URL || "http://127.0.0.1:5000";
const Ctx = createContext(null);

/** Pages listen for this to refetch themselves when something changes. */
export const LIVE_EVENT = "uniera:live";

/**
 * @param {object} opts
 * @param {string|number|null} opts.userId  student whose events to receive
 * @param {boolean} opts.staff              also receive consultancy-desk events
 */
export function LiveProvider({ userId = null, staff = false, children }) {
  const [connected, setConnected] = useState(false);
  const [toasts, setToasts] = useState([]);
  const [lastEvent, setLastEvent] = useState(null);
  const seq = useRef(0);

  const dismiss = useCallback((id) => {
    setToasts((list) => list.filter((t) => t.id !== id));
  }, []);

  const push = useCallback((toast) => {
    const id = ++seq.current;
    setToasts((list) => [...list.slice(-3), { ...toast, id }]);
    setTimeout(() => dismiss(id), 9000);
  }, [dismiss]);

  useEffect(() => {
    if (!userId && !staff) return undefined;

    const qs = new URLSearchParams();
    if (userId) qs.set("user_id", String(userId));
    if (staff) qs.set("staff", "1");
    const source = new EventSource(`${API}/events/stream?${qs.toString()}`);

    const handle = (name) => (e) => {
      let payload;
      try {
        payload = JSON.parse(e.data);
      } catch {
        return;   // malformed frame; nothing useful to show
      }
      const d = payload.data || {};
      setLastEvent({ name, ...payload });

      if (name === "notification") {
        push({ title: d.title || "Update", body: d.message || "" });
      } else if (name === "application_submitted") {
        push({
          title: "New application received",
          body: `${d.student} — ${d.course} at ${d.university} (${d.app_ref})`,
        });
      } else if (name === "application_status") {
        push({ title: `Application moved to ${d.status}`, body: d.remarks || "" });
      }

      // let whichever page is open refetch itself
      window.dispatchEvent(new CustomEvent(LIVE_EVENT, { detail: { name, ...payload } }));
    };

    source.addEventListener("connected", () => setConnected(true));
    source.addEventListener("notification", handle("notification"));
    source.addEventListener("application_submitted", handle("application_submitted"));
    source.addEventListener("application_status", handle("application_status"));
    source.onopen = () => setConnected(true);
    source.onerror = () => setConnected(false); // EventSource retries on its own

    return () => {
      source.close();
      setConnected(false);
    };
  }, [userId, staff, push]);

  return (
    <Ctx.Provider value={{ connected, lastEvent, toasts, dismiss, push }}>
      {children}
      <ToastStack toasts={toasts} dismiss={dismiss} />
    </Ctx.Provider>
  );
}

export function useLive() {
  return useContext(Ctx) || { connected: false, lastEvent: null, toasts: [], dismiss: () => {}, push: () => {} };
}

/**
 * Run `fn` whenever anything arrives on the live stream.
 * Used by pages to refetch their own data without a reload.
 */
export function useLiveRefresh(fn) {
  useEffect(() => {
    const h = (e) => fn(e.detail);
    window.addEventListener(LIVE_EVENT, h);
    return () => window.removeEventListener(LIVE_EVENT, h);
  }, [fn]);
}

/** Small "Live" pill for the header — green when the stream is open. */
export function LiveDot({ className = "", dark = false }) {
  const { connected } = useLive();
  const base = dark ? "text-white/70" : "text-slate-500";
  return (
    <span
      className={`inline-flex items-center gap-1.5 text-[11px] font-medium ${base} ${className}`}
      title={
        connected
          ? "Connected — this page updates the moment anything changes"
          : "Not connected — reconnecting automatically"
      }
    >
      <span className="relative flex w-2 h-2">
        {connected && (
          <span className="absolute inline-flex w-full h-full rounded-full bg-emerald-400 opacity-70 animate-ping" />
        )}
        <span
          className={`relative inline-flex w-2 h-2 rounded-full ${
            connected ? "bg-emerald-500" : "bg-slate-400"
          }`}
        />
      </span>
      {connected ? "Live" : "Offline"}
      {connected ? <Wifi size={12} className="opacity-60" /> : <WifiOff size={12} className="opacity-60" />}
    </span>
  );
}

function ToastStack({ toasts, dismiss }) {
  if (!toasts.length) return null;
  return (
    <div className="fixed bottom-5 right-5 z-[90] flex flex-col gap-2.5 w-[min(92vw,360px)]">
      {toasts.map((t) => (
        <div
          key={t.id}
          role="status"
          className="bg-white border border-violet-200 shadow-lg shadow-violet-900/10 rounded-xl p-4 flex gap-3 animate-[fadeIn_.18s_ease-out]"
        >
          <span className="w-8 h-8 rounded-lg bg-violet-50 text-[#7c3aed] flex items-center justify-center shrink-0">
            <Bell size={16} />
          </span>
          <div className="min-w-0 flex-1">
            <p className="font-semibold text-sm text-[#1e1147] leading-snug">{t.title}</p>
            {t.body && <p className="text-xs text-slate-500 mt-0.5 leading-relaxed">{t.body}</p>}
          </div>
          <button
            type="button"
            onClick={() => dismiss(t.id)}
            className="text-slate-400 hover:text-slate-700 shrink-0"
            aria-label="Dismiss"
          >
            <X size={15} />
          </button>
        </div>
      ))}
    </div>
  );
}
