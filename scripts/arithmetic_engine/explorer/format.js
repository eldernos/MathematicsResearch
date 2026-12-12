import {address, identity, registryId} from "./router.js";
import {outward} from "./exact.js";

export const unavailable = "Not provided by the API";
export const human = value => String(value ?? unavailable).replaceAll("_", " ");
export const short = value => identity(value) ? value.slice(0, 12) + "…" : value ?? unavailable;
export const scopes = {
  finite_measurement: "Finite measurement", certified_bound: "Certified bound",
  asymptotic_limsup: "Asymptotic limsup", asymptotic_limit: "Asymptotic limit",
  asymptotic_classification: "Exact classification", proof_metadata: "Metadata",
};
export const verification = {
  replayed: "Recorded replay matches", fingerprint_match: "Stored by matching checker",
  fingerprint_unavailable: "Fingerprint unavailable (legacy)", not_replayed: "Not replayed", failed: "Replay failed",
};
const evidenceMarks = {"Kernel-verified": "kernel", "Lean-supported paper proof": "lean", "Paper proof": "paper",
  "Finite certificate": "finite", Conditional: "conditional", "External input": "external", Open: "open"};

export function node(tag, value = null, attrs = {}) {
  const result = document.createElement(tag);
  for (const [key, val] of Object.entries(attrs)) {
    if (!/^(?:class|id|type|role|scope|name|value|tabindex|method|for|title|aria-[a-z-]+|data-[a-z-]+)$/.test(key)) {
      throw new TypeError("Unsupported HTML attribute");
    }
    if (val != null) result.setAttribute(key, val);
  }
  for (const child of Array.isArray(value) ? value.flat(Infinity) : [value]) {
    if (child != null) result.append(child instanceof Node ? child : document.createTextNode(String(child)));
  }
  return result;
}

export function link(label, href, className) {
  const element = node("a", label, {class: className});
  if (href?.startsWith("#/") || /^\/api\/(?:db\/[a-f0-9]{64}\/jobs\/[a-f0-9]{64}\/)?certificate\/[a-f0-9]{64}$/.test(href)) {
    element.href = href;
  }
  return element;
}

export function external(label, value) {
  try {
    const url = new URL(value);
    if (url.protocol === "https:" && !url.username && !url.password) {
      const anchor = node("a", label);
      anchor.href = url.href;
      anchor.rel = "noopener noreferrer";
      return anchor;
    }
  } catch {
    // An unrecognized address remains plain text.
  }
  return node("span", label);
}

export function button(label, handler, attrs) {
  const result = node("button", label, {type: "button", ...attrs});
  result.addEventListener("click", handler);
  return result;
}

export const announce = message => { document.getElementById("status").textContent = message; };

export function copy(label, text) {
  return button(label, async event => {
    const control = event.currentTarget;
    try {
      if (navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(text);
      } else {
        const field = node("textarea", text, {class: "sr-only", "aria-label": "Clipboard fallback"});
        (control.closest("dialog") ?? document.body).append(field);
        field.select();
        try {
          if (!document.execCommand("copy")) throw new Error("Clipboard unavailable");
        } finally {
          field.remove();
          control.focus();
        }
      }
      control.textContent = "Copied";
      announce("Copied to clipboard");
      setTimeout(() => { control.textContent = label; }, 1500);
    } catch {
      control.textContent = "Copy unavailable";
      announce("Copy unavailable. Select and copy the displayed value.");
    }
  });
}

export function exact(value, withCopy = false) {
  if (value == null) return node("span", unavailable, {class: "muted"});
  const text = String(value);
  const full = node("code", text, {class: "exact", "data-exact": text});
  if (text.length <= 40 && !withCopy) return full;
  if (text.length <= 40) return node("span", [full, copy("Copy value", text)], {class: "exact-inline"});
  const compact = text.slice(0, 16) + "…" + text.slice(-12) + " (" + text.length + " characters)";
  const expand = node("details", [node("summary", compact), full, " ", copy("Copy full value", text)]);
  return expand;
}

export function enclosure(bounds, decimals = false) {
  if (!Array.isArray(bounds)) return exact(bounds);
  const [lo, hi] = bounds;
  if (lo === hi) return exact(lo);
  const text = lo == null ? "≤ " + hi : hi == null ? "≥ " + lo : "[" + lo + ", " + hi + "]";
  const value = exact(text);
  if (!decimals || lo == null || hi == null) return value;
  const low = outward(lo, false), high = outward(hi, true);
  return node("span", [node("details", [node("summary", "[" + low + ", " + high + "] · decimal, display only"),
    value, " ", copy("Copy exact enclosure", text)])]);
}

export function badge(label, tone = "") {
  return node("span", label ?? unavailable, {class: "badge " + tone});
}
export const evidence = label => badge(label, "evidence " + (evidenceMarks[label] ?? ""));
export const scope = kind => badge(scopes[kind] ?? human(kind));
export const legacyBadge = schema => badge("Legacy schema " + schema + " · read-only", "warning");

export function chips(values) {
  const ids = [...new Set(values.filter(registryId))];
  return node("span", ids.map(id => {
    const kind = id.split("-")[0];
    const group = ["OP", "EOP"].includes(kind) ? "problems" : "certificates";
    const href = group === "problems" ? address(group, [id]) : address(group, [],
      {[["BC", "BF", "BA", "GF"].includes(kind) ? kind.toLowerCase() : "q"]: id});
    return link(id, href, "chip");
  }), {class: "chips"});
}

export function jobStatus(row) {
  const names = {queued: "Queued", running: "Running", paused: "Paused at checkpoint",
    interrupted: "Interrupted at checkpoint", resource_limited: "Resource limited",
    domain_enumerated_unevaluated: "Enumerated · " + (row.incomplete_count ?? unavailable) + " unevaluated",
    stale: "Stale coordinator", completed: "Completed", complete: "Completed"};
  const complete = ["completed", "complete"].includes(row.status) && !row.incomplete_count;
  const label = ["completed", "complete"].includes(row.status) && row.incomplete_count ?
    "Enumerated · " + row.incomplete_count + " unresolved" : names[row.status] ?? human(row.status);
  return badge(label, complete ? "" : "warning");
}

export function table(caption, headings, rows) {
  const labels = headings.map(item => typeof item === "string" ? item : item.label);
  return node("div", [node("table", [
    node("caption", caption), node("thead", node("tr", headings.map((item, index) =>
      node("th", typeof item === "string" ? item : item.content,
        {scope: "col", "aria-sort": typeof item === "string" ? null : item.sort, "data-column": labels[index]})))),
    node("tbody", rows.map(row => node("tr", row.map((value, index) => node("td", value ?? unavailable,
      {"data-label": labels[index]}))))),
  ], {role: "table"})], {class: "table-wrap", role: "region", "aria-label": caption, tabindex: "0"});
}

export const list = items => node("ul", items.map(item => node("li", item)));
export const pairList = pairs => node("dl", pairs.map(([label, value]) => [node("dt", label), node("dd", value ?? unavailable)]));
export const disclosure = (title, children) => node("details", [node("summary", title), children]);
export const banner = (children, tone = "") => node("div", children, {class: "banner " + tone, role: tone === "error" ? "alert" : "status"});

export function tree(value, missing = unavailable) {
  if (value == null) return node("span", missing, {class: "muted"});
  if (Array.isArray(value)) return value.length ? list(value.map(item => tree(item, missing))) : node("span", "None recorded");
  if (typeof value !== "object") return typeof value === "boolean" ? node("span", value ? "Yes" : "No") : exact(value);
  const fields = Object.entries(value);
  return fields.length ? pairList(fields.map(([key, item]) => [human(key), tree(item, missing)])) : node("span", "None recorded");
}

export function saveFile(contents, name) {
  const anchor = node("a");
  const url = URL.createObjectURL(contents);
  anchor.href = url;
  anchor.download = name;
  document.body.append(anchor);
  anchor.click();
  anchor.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
