// Site-wide currency store (no React in here, so api.js can use it too).
//
// Amounts live in the database in their natural currency:
//   * study costs, tuition, scholarships, rent -> AUD
//   * consultancy fees, loans, test-prep fees  -> INR
// The user picks which currency they want to READ them in, and these two
// formatters convert where needed. The rate comes from the backend
// (app_settings.aud_to_inr), so it is never hard-coded in the UI.

const KEY = "uniera_currency";
const EVENT = "currency-change";
const DEFAULT_RATE = 55;

const read = () => {
  try {
    const v = localStorage.getItem(KEY);
    return v === "INR" || v === "AUD" ? v : "AUD";
  } catch {
    return "AUD"; // private mode / storage blocked
  }
};

const state = { currency: read(), rate: DEFAULT_RATE };

export const getCurrency = () => state.currency;
export const getRate = () => state.rate;

export const setCurrency = (c) => {
  state.currency = c === "INR" ? "INR" : "AUD";
  try {
    localStorage.setItem(KEY, state.currency);
  } catch {
    /* ignore - the choice just will not be remembered next visit */
  }
  window.dispatchEvent(new Event(EVENT));
};

export const setRate = (r) => {
  const n = Number(r);
  if (n > 0) {
    state.rate = n;
    window.dispatchEvent(new Event(EVENT));
  }
};

export const onCurrencyChange = (fn) => {
  window.addEventListener(EVENT, fn);
  return () => window.removeEventListener(EVENT, fn);
};

// ---------------------------------------------------------------- formatting
const rupees = (n) => `₹${Math.round(n).toLocaleString("en-IN")}`;
const dollars = (n) => `A$${Math.round(n).toLocaleString("en-AU")}`;

/** Format an amount that is STORED IN AUD (fees, living costs, scholarships). */
export const money = (n) => {
  const v = Number(n || 0);
  return state.currency === "INR" ? rupees(v * state.rate) : dollars(v);
};

/** Format an amount that is STORED IN INR (packages, loans, test prep). */
export const inr = (n) => {
  const v = Number(n || 0);
  return state.currency === "AUD" ? dollars(v / state.rate) : rupees(v);
};

/** Compact version for headline numbers: A$1.2M / ₹8.4Cr. */
export const moneyShort = (n) => {
  const v = Number(n || 0);
  if (state.currency === "INR") {
    const r = v * state.rate;
    if (r >= 1e7) return `₹${(r / 1e7).toFixed(r / 1e7 >= 10 ? 0 : 1)}Cr`;
    if (r >= 1e5) return `₹${(r / 1e5).toFixed(r / 1e5 >= 10 ? 0 : 1)}L`;
    return rupees(r);
  }
  if (v >= 1e6) return `A$${(v / 1e6).toFixed(v / 1e6 >= 10 ? 0 : 1)}M`;
  if (v >= 1e3) return `A$${(v / 1e3).toFixed(0)}K`;
  return dollars(v);
};
