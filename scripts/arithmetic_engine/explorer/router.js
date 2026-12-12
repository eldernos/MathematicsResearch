export const sections = new Map([
  ["overview", "Overview"], ["jobs", "Search jobs"], ["certificates", "Certificate explorer"],
  ["frontiers", "Representation frontiers"], ["laws", "Normality and digit laws"], ["problems", "Open problems"],
]);
export const identity = value => typeof value === "string" && /^[a-f0-9]{64}$/.test(value);
export const registryId = value => typeof value === "string" && /^(?:EOP|OP|BC|BF|GF|BA|CC|LS|ST)-[0-9]+$/.test(value);
export const rationalPattern = /^-?[0-9]{1,256}(?:\/[0-9]{1,256}|\.[0-9]{1,256})?$/;
export const filterNames = ("q db job target bc bf op gf ba objective adapter radix order_lower_ge exact_order_ge " +
  "exact_order_eq bias_ge bias_le window_gt window_ge window_eq margin_ge denominator_le coefficient_le " +
  "scope_kind evidence verification has_missing missing checker revision status incomplete single_missing").split(" ");
const rationalFilters = new Set("bias_ge bias_le window_gt window_ge window_eq margin_ge denominator_le coefficient_le".split(" "));
const naturalFilters = new Set("radix order_lower_ge exact_order_ge exact_order_eq limit width".split(" "));
const identifiers = new Set(["bc", "bf", "op", "gf", "ba"]);
const flags = new Set(["references", "dominated", "incomplete", "has_missing", "single_missing", "boxes"]);
const drawerControls = new Set(["open", "width", "lcursor", "lsnapshot", "word", "frequency"]);
const controls = new Set(["tab", "view", "sort", "limit", "cursor", "snapshot", "open", "passport", "references",
  "dominated", "boxes", "width", "word", "frequency", "lcursor", "lsnapshot"]);

function validValue(key, val) {
  if (!val || val.length > 520 || /[\x00-\x1f\x7f|]/.test(val)) return false;
  if (["db", "job", "open", "passport", "snapshot", "lsnapshot"].includes(key)) return identity(val);
  if (identifiers.has(key)) return registryId(val) && (key === "op" ? /^(?:EOP|OP)-/.test(val) : val.startsWith(key.toUpperCase() + "-"));
  if (rationalFilters.has(key)) return rationalPattern.test(val) && !/\/0+$/.test(val);
  if (naturalFilters.has(key)) {
    return /^[0-9]{1,10}$/.test(val) && (key !== "radix" || Number(val) >= 2) &&
      (key !== "limit" || Number(val) >= 1 && Number(val) <= 200) &&
      (key !== "width" || Number(val) >= 1 && Number(val) <= 64);
  }
  if (flags.has(key)) return /^(0|1)$/.test(val);
  if (key === "cursor" || key === "lcursor") return /^[a-f0-9]{64}\.[0-9]{1,16}$/.test(val);
  if (["checker", "revision"].includes(key)) return /^[a-f0-9]{1,64}$/.test(val);
  if (key === "sort") return /^(?:[a-z_]+:(?:asc|desc))(?:,[a-z_]+:(?:asc|desc))*$/.test(val);
  if (key === "q") return val.trim().length >= 2;
  if (key === "word") return /^[0-9A-Z ]+$/.test(val);
  return filterNames.includes(key) || controls.has(key) && /^[a-z_-]+$/.test(val);
}

export function route(hash, search = "") {
  if (!hash) {
    const old = new URLSearchParams(search);
    if (old.has("db") || old.has("job")) {
      if (!identity(old.get("db")) || !identity(old.get("job"))) return null;
      return {section: "jobs", tail: [old.get("db"), old.get("job")], params: new URLSearchParams(), legacy: true};
    }
    return {section: "overview", tail: [], params: new URLSearchParams()};
  }
  const separator = hash.indexOf("?");
  const path = separator < 0 ? hash : hash.slice(0, separator);
  const query = separator < 0 ? "" : hash.slice(separator + 1);
  if (!path.startsWith("#/") || /[%\\]/.test(path)) return null;
  const [section, ...tail] = path.slice(2).split("/");
  if (!sections.has(section) || tail.length > 2) return null;
  if (tail.length) {
    const allowed = section === "jobs" ? (tail.length === 1 && ["single", "new", "requests"].includes(tail[0]) ||
      tail.length === 2 && (tail[0] === "requests" || identity(tail[0])) && identity(tail[1])) :
      tail.length === 1 && (section === "problems" ? registryId(tail[0]) :
        ["certificates", "laws"].includes(section) && identity(tail[0]));
    if (!allowed) return null;
  }
  const params = new URLSearchParams(query);
  if ([...params].length > 60 || [...params].some(([key, value]) => !validValue(key, value))) return null;
  return {section, tail, params};
}

export function address(section, tail = [], params = {}) {
  const query = new URLSearchParams((params instanceof URLSearchParams || Array.isArray(params) ? [...params] :
    Object.entries(params)).filter(([, value]) => value != null)).toString();
  return "#/" + [section, ...tail.map(encodeURIComponent)].join("/") + (query ? "?" + query : "");
}

export function change(current, edits, section = current.section, tail = current.tail) {
  const params = new URLSearchParams(current.params);
  if (!Object.hasOwn(edits, "cursor") && !Object.keys(edits).every(key => drawerControls.has(key))) {
    params.delete("cursor");
    params.delete("snapshot");
  }
  for (const [key, value] of Object.entries(edits)) {
    params.delete(key);
    for (const entry of Array.isArray(value) ? value : [value]) {
      if (entry != null && String(entry) !== "") params.append(key, String(entry));
    }
  }
  return address(section, tail, params);
}

export function shared(current, section) {
  const params = new URLSearchParams();
  for (const [key, value] of current?.params ?? []) {
    if (filterNames.includes(key)) params.append(key, value);
  }
  return address(section, [], params);
}
