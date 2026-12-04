export function rational(value) {
  if (typeof value !== "string" && typeof value !== "number" && typeof value !== "bigint") return null;
  const match = /^(-?)(\d+)(?:\/(\d+)|\.(\d+))?$/.exec(String(value));
  if (!match) return null;
  const [, sign, whole, denominator, decimal] = match;
  const d = denominator ? BigInt(denominator) : 10n ** BigInt(decimal?.length ?? 0);
  return d === 0n ? null : [BigInt(sign + whole + (decimal ?? "")), d];
}

export function compare(a, b) {
  const delta = a[0] * b[1] - b[0] * a[1];
  return delta < 0n ? -1 : delta > 0n ? 1 : 0;
}

export function plotNumber(value) {
  const part = rational(value);
  if (!part) return null;
  const [n, d] = part;
  const whole = Number(n / d);
  const fraction = Number(n % d * 10n ** 18n / d) / 1e18;
  return Number.isFinite(whole) ? whole + fraction : null;
}

export function outward(value, upper, places = 6) {
  const part = rational(value);
  if (!part) return null;
  const [n, d] = part;
  const scaled = n * 10n ** BigInt(places);
  const remainder = scaled % d;
  let end = scaled / d;
  if (upper && remainder > 0n) end += 1n;
  if (!upper && remainder < 0n) end -= 1n;
  const digits = (end < 0n ? -end : end).toString().padStart(places + 1, "0");
  return (end < 0n ? "-" : "") + (places ? digits.slice(0, -places) + "." + digits.slice(-places) : digits);
}

export function parseExactJSON(raw) {
  // Skip strings entirely. Convert only integer tokens outside JSON's safe number range.
  return JSON.parse(raw.replace(/"(?:[^"\\]|\\[\s\S])*"|-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?/g, token => {
    if (/^-?\d{16,}$/.test(token) && !Number.isSafeInteger(Number(token))) return JSON.stringify(token);
    return token;
  }));
}
