// React side of the currency switcher: loads the rate from the backend once,
// re-renders any page that shows prices when the user flips AUD <-> INR.
//
// This file deliberately exports the provider, the hook and the switcher
// together — they are one feature and are always used as a set.
/* eslint-disable react-refresh/only-export-components */
import { createContext, useContext, useEffect, useState } from "react";
import { api } from "./api";
import {
  getCurrency, setCurrency, getRate, setRate, onCurrencyChange,
  money, inr, moneyShort,
} from "./fx";

const Ctx = createContext(null);

const EMPTY_META = { source: null, label: null, isLive: false, updatedAt: null };

export function CurrencyProvider({ children }) {
  const [currency, setCur] = useState(getCurrency());
  const [rate, setR] = useState(getRate());
  // where the rate came from and how old it is, so the UI can say so
  const [meta, setMeta] = useState(EMPTY_META);
  const [refreshing, setRefreshing] = useState(false);

  const apply = (d) => {
    if (d?.aud_to_inr) {
      setRate(d.aud_to_inr);
      setR(d.aud_to_inr);
    }
    setMeta({
      source: d?.source ?? null,
      label: d?.label ?? null,
      isLive: Boolean(d?.is_live),
      updatedAt: d?.updated_at ?? null,
    });
  };

  // on start-up: the cached rate plus the time it was fetched from the feed
  useEffect(() => {
    api
      .get("/public/fx")
      .then((res) => apply(res.data))
      .catch(() => {
        /* keep the built-in fallback rate if the backend is not up yet */
      });
  }, []);

  /** Pull the rate from the provider right now (the button next to the pill). */
  const refreshRate = async () => {
    setRefreshing(true);
    try {
      const res = await api.post("/public/fx/refresh");
      apply(res.data);
      return res.data;
    } catch {
      return { ok: false, reason: "backend unreachable" };
    } finally {
      setRefreshing(false);
    }
  };

  useEffect(
    () =>
      onCurrencyChange(() => {
        setCur(getCurrency());
        setR(getRate());
      }),
    []
  );

  const value = {
    currency,
    rate,
    meta,
    refreshing,
    refreshRate,
    setCurrency,
    toggle: () => setCurrency(currency === "AUD" ? "INR" : "AUD"),
    money,
    inr,
    moneyShort,
    isINR: currency === "INR",
  };
  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

/**
 * Use this in any component that displays a price.
 * Even if you keep calling the plain money()/inr() helpers, calling this hook
 * is what makes the component re-render when the currency is switched.
 */
export function useCurrency() {
  const ctx = useContext(Ctx);
  // fallback so a component still works if it is rendered outside the provider
  const [, force] = useState(0);
  useEffect(() => (ctx ? undefined : onCurrencyChange(() => force((n) => n + 1))), [ctx]);
  return (
    ctx || {
      currency: getCurrency(),
      rate: getRate(),
      meta: EMPTY_META,
      refreshing: false,
      refreshRate: async () => ({ ok: false, reason: "no provider" }),
      setCurrency,
      toggle: () => setCurrency(getCurrency() === "AUD" ? "INR" : "AUD"),
      money,
      inr,
      moneyShort,
      isINR: getCurrency() === "INR",
    }
  );
}

/** The AUD / INR pill shown in the navbar. */
export function CurrencySwitch({ className = "", dark = false }) {
  const { currency, setCurrency, rate, meta } = useCurrency();
  const base = dark
    ? "bg-white/10 border-white/20"
    : "bg-slate-100 border-slate-200";
  const on = dark ? "bg-white text-[#1e1147]" : "bg-white text-[#1e1147] shadow-sm";
  const off = dark ? "text-white/70 hover:text-white" : "text-slate-500 hover:text-slate-800";

  return (
    <div
      className={`inline-flex items-center gap-0.5 rounded-full border p-0.5 ${base} ${className}`}
      title={
        `1 AUD = ₹${Number(rate).toFixed(2)}` +
        (meta.label ? ` (${meta.label})` : "") +
        (meta.source ? `\nSource: ${meta.source}` : "") +
        "\nSwitch how prices are shown"
      }
      role="group"
      aria-label="Display currency"
    >
      {["AUD", "INR"].map((c) => (
        <button
          key={c}
          type="button"
          onClick={() => setCurrency(c)}
          aria-pressed={currency === c}
          className={`px-2.5 py-1 rounded-full text-xs font-semibold transition ${
            currency === c ? on : off
          }`}
        >
          {c === "AUD" ? "A$" : "₹"}
        </button>
      ))}
    </div>
  );
}

/** Small note that explains a converted figure, e.g. under a total. */
export function FxNote({ className = "" }) {
  const { rate, isINR, meta } = useCurrency();
  const provenance = meta.label ? ` · rate ${meta.label}` : "";
  return (
    <span className={`text-[11px] text-slate-400 ${className}`}>
      {isINR
        ? `Converted at 1 AUD = ₹${Number(rate).toFixed(2)}${provenance}`
        : `Switch to ₹ in the header to see Indian rupees`}
    </span>
  );
}

/**
 * Where the exchange rate came from, and a button to pull it again.
 *
 * The point of showing this is that the rate is not a number somebody typed
 * into the database: it is fetched from a central-bank feed and stamped with
 * the time it arrived. When there is no internet the cached rate keeps working
 * and this badge says how old it is instead of pretending it is current.
 */
export function FxStatus({ className = "", dark = false }) {
  const { rate, meta, refreshRate, refreshing } = useCurrency();
  const [flash, setFlash] = useState(null);

  const click = async () => {
    const r = await refreshRate();
    setFlash(r?.ok === false ? `offline — showing the cached rate` : `updated`);
    setTimeout(() => setFlash(null), 4000);
  };

  const dot = meta.isLive ? "bg-emerald-500" : "bg-amber-500";
  const text = dark ? "text-white/70" : "text-slate-500";

  return (
    <div className={`inline-flex items-center gap-2 text-[11px] ${text} ${className}`}>
      <span className={`w-1.5 h-1.5 rounded-full ${dot}`} aria-hidden="true" />
      <span>
        1 A$ = ₹{Number(rate).toFixed(2)}
        {meta.label ? ` · ${meta.label}` : ""}
      </span>
      {meta.source && <span className="hidden lg:inline opacity-70">· {meta.source}</span>}
      <button
        type="button"
        onClick={click}
        disabled={refreshing}
        className="underline underline-offset-2 hover:opacity-80 disabled:opacity-50"
        title="Fetch today's rate from the provider now"
      >
        {refreshing ? "refreshing…" : "refresh"}
      </button>
      {flash && <span className="opacity-80">({flash})</span>}
    </div>
  );
}
