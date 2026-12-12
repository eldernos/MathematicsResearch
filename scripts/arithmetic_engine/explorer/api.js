import {filterNames, identity, registryId} from "./router.js";
import {parseExactJSON} from "./exact.js";

const V1 = "/api/v1";
const EXTRA = V1 + "/explorer";

export class RequestError extends Error {
  constructor(message, status, retryAfter = null) {
    super(message);
    this.status = status;
    this.retryAfter = retryAfter;
  }
}

export function retryDelay(header, retries, now = Date.now()) {
  const value = header?.trim() ?? "";
  const delay = /^\d+$/.test(value) ? Number(value) * 1000 :
    /^[A-Za-z]/.test(value) ? Date.parse(value) - now : NaN;
  if (Number.isFinite(delay)) return Math.min(2**31 - 1, Math.max(1000, delay));
  return [1500, 3000, 6000, 12000, 30000][Math.min(retries, 4)];
}

async function get(path, signal, params, headers = {}) {
  const query = params?.toString();
  const response = await fetch(path + (query ? "?" + query : ""), {signal, headers});
  if (!response.ok) {
    const messages = {400: "The API could not read this query.", 403: "Access is disabled for this server.",
      404: "The record is unavailable.", 409: "Results changed or this address is ambiguous. Refresh to restart the query.",
      503: "The database is temporarily unavailable."};
    throw new RequestError(messages[response.status] ?? "The server could not load this view.", response.status,
      response.headers.get("Retry-After"));
  }
  return response;
}

async function json(path, signal, params) {
  return parseExactJSON(await (await get(path, signal, params)).text());
}

export function paramsFor(route, keys) {
  const params = new URLSearchParams();
  for (const key of keys) {
    const all = route.params.getAll(key);
    if (all.length) params.set(key, all.join("|"));
  }
  return params;
}

const pageKeys = ["limit", "cursor", "snapshot"];
const part = value => {
  if (!identity(value)) throw new RequestError("Invalid record identifier.", 400);
  return encodeURIComponent(value);
};
const collection = (name, signal, params) => json(EXTRA + "/" + name, signal, params);

export const mode = signal => json("/api/explorer-mode", signal);
export const health = signal => json(V1 + "/health", signal);
export const overview = signal => collection("overview", signal);
export const proof = signal => json(V1 + "/frontiers", signal);
export const glossary = signal => collection("glossary", signal);
export const requests = signal => json(V1 + "/requests", signal);
export const jobs = (route, signal) => collection("jobs", signal,
  paramsFor(route, ["db", "status", "adapter", "q", "incomplete", ...pageKeys]));
export const job = (route, signal) => collection("jobs/" + route.tail.map(part).join("/"), signal,
  paramsFor(route, ["tab", ...pageKeys]));
export function certificates(route, signal) {
  const params = paramsFor(route, [...filterNames, ...pageKeys, "sort"]);
  if (route.section === "laws") params.set("tab", route.params.get("tab") === "lower" ? "lower" : "exact");
  params.set("facets", "1");
  return collection("certificates", signal, params);
}
export const frontiers = (route, signal) => collection("frontiers", signal,
  paramsFor(route, [...filterNames, "passport", "references", "dominated"]));

export async function problems(signal) {
  const [tracked, extra] = await Promise.all([json(V1 + "/problems", signal), collection("problems", signal)]);
  const rows = new Map((tracked.open_problem_registry ?? []).map(row => [row.id, row]));
  for (const row of extra.problems ?? []) rows.set(row.id, row);
  const counts = new Map((tracked.open_problem ?? []).map(row => [row.id, row.counts]));
  const registry = [...rows.values()].filter(row => registryId(row.id)).map(row => ({
    ...row, title: row.title ?? row.name, external_status: row.tracker_status ?? row.external_status,
    strongest_result: row.internal_progress ?? row.strongest_result,
    remaining: row.open_part ?? row.remaining_obligation,
    counts: counts.get(row.id) ?? row.counts ?? {},
  }));
  return {...extra, problems: registry, targets: tracked.target_constant ?? []};
}

export async function card(key, signal, database) {
  const id = part(key);
  const [loaded, details] = database ? await (async () => {
    const scoped = await collection("cards/" + id, signal, new URLSearchParams({db: part(database)}));
    return [await json(V1 + "/certificates/" + part(scoped.catalogue_id), signal), scoped];
  })() : await Promise.all([
    json(V1 + "/certificates/" + id, signal), collection("cards/" + id, signal),
  ]);
  const row = loaded.row ?? loaded;
  const source = loaded.source_revision;
  const status = row.replay_verified ? "replayed" :
    details.legacy && !source?.checker_sha256 ? "fingerprint_unavailable" : "not_replayed";
  const links = [
    ...(loaded.links?.constants ?? []).map(link => link.id), ...row.target_constants,
    ...row.theorem_ids, ...row.open_problem_ids, ...(loaded.result?.barrier_ids ?? []),
    ...(loaded.result?.bf_ids ?? []), ...(loaded.result?.bc_ids ?? []),
  ].filter(registryId);
  const file = identity(row.certificate_id) ? row.certificate_id.slice(0, 12) + ".json" : null;
  const result = loaded.result ?? {};
  return {...loaded, ...details, row, result: {...result,
    exact_identity_verified: result.exact_identity_verified ?? (result.status === "exact_identity_verified" ? true : null)},
    verification: status, identifiers: [...new Set(links)],
    replay: {...loaded.replay, file, command: file ? loaded.replay?.command?.replace("CERTIFICATE.json", file) : null}};
}

export async function exportCertificate(key, signal) {
  return (await get(V1 + "/certificates/" + part(key) + "/export", signal, null,
    {Accept: "application/octet-stream"})).blob();
}

export function law(key, route, signal) {
  const params = paramsFor(route, ["width", ...pageKeys]);
  if (route.params.has("word")) params.set("q", route.params.get("word"));
  return collection("cards/" + part(key) + "/laws", signal, params);
}

export function legacy(route, signal) {
  if (globalThis.frontierSnapshot) return Promise.resolve(globalThis.frontierSnapshot);
  const prefix = route.tail.length === 2 ? "/api/db/" + part(route.tail[0]) + "/jobs/" + part(route.tail[1]) : "/api";
  return json(prefix + "/frontier", signal).then(snapshot => ({...snapshot, legacyPrefix: prefix}));
}

export const legacyDatabases = signal => json("/api/databases", signal);
