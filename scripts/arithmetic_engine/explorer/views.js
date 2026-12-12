import * as api from "./api.js";
import * as charts from "./charts.js";
import {address, change, identity, registryId, filterNames, rationalPattern} from "./router.js";
import {
  announce, badge, banner, button, chips, copy, disclosure, enclosure, evidence, exact, external, human,
  jobStatus, legacyBadge, link, list, node, pairList, saveFile, scope, scopes, short, table, tree, unavailable, verification,
} from "./format.js";

export const introductions = {
  overview: "Inspect the catalogue, follow committed searches and find certificates by exact mathematical criteria.",
  jobs: "Follow committed work and inspect unresolved evaluations with their exact inputs.",
  certificates: "Find stored certificates, inspect their hypotheses and download the original replay payload.",
  frontiers: "Inspect bounds and Pareto coordinates within a single compatibility passport.",
  laws: "Explore digit laws by radix, exact order and certified lower order.",
  problems: "Map engine certificates and open conditions to external problem targets.",
};

const unreleased = "Not recorded";
const sourceName = (sources, id) => sources.find(source => source.id === id)?.name ?? short(id);
const go = target => { window.location.hash = target; };
const jobLink = (db, id) => identity(db) && identity(id) ? link(short(id), address("jobs", [db, id])) : short(id);
const proofScope = row => row.scope ?? row.metrics?.[0]?.scope;
const total = count => count == null ? unavailable : count;
const periodLabel = value => value ? new Date(Number(BigInt(value) / 1000000n)).toLocaleString() : unavailable;

const labels = {
  q: "Search", db: "Database", job: "Job", target: "Target", bc: "Constant ID", bf: "Family ID",
  op: "Open problem ID", gf: "Theorem ID", ba: "Barrier ID", objective: "Objective",
  adapter: "Adapter", radix: "Radix", order_lower_ge: "Normality through order ≥", exact_order_ge: "Exact order ≥",
  exact_order_eq: "Exact order =", bias_ge: "Bias ≥", bias_le: "Bias ≤", window_gt: "Usable window >", window_ge: "Usable window ≥",
  window_eq: "Usable window =", margin_ge: "Signed margin ≥", denominator_le: "Denominator ≤", coefficient_le: "Coefficient height ≤",
  scope_kind: "Scope", evidence: "Evidence", verification: "Verification", has_missing: "Open hypotheses",
  missing: "Missing hypothesis", checker: "Checker fingerprint", revision: "Source revision", status: "Status",
  incomplete: "Unresolved work", single_missing: "One open hypothesis",
};

function empty(message) {
  return banner(node("p", message));
}

export function partial(data) {
  const sources = (data.sources ?? []).filter(row => row.status !== "available" || row.unreadable_count);
  if (!sources.length && (!data.data_root_status || data.data_root_status === "available")) return null;
  return banner([
    node("p", "Partial results · " + sources.length + " affected databases"),
    sources.length ? list(sources.map(row => [
      row.name, " · ", row.reason ?? (row.unreadable_count + " unreadable records"),
    ])) : node("p", "Catalogue directory " + human(data.data_root_status) + "."),
  ], "warning");
}

function openLink(route, row) {
  const id = typeof row === "string" ? row : row?.id;
  const name = typeof row === "string" ? short(row) : short(row?.certificate_id ?? id);
  return identity(id) ? link(name, change(route, {open: id, cursor: route.params.get("cursor")},
    route.section, route.tail)) : name;
}

function tabs(route, entries, active) {
  return node("nav", entries.map(([label, href, value]) => {
    const anchor = link(label, href);
    if (active === value) anchor.setAttribute("aria-current", "true");
    return anchor;
  }), {class: "tabs", "aria-label": "View options"});
}

function filterControl(key, route, data, formId) {
  const values = route.params.getAll(key);
  const suggestions = key === "db" ? data.sources?.map(row => [row.id, row.name]) :
    data.facets?.[key]?.map(([v, n]) => [v, v + " (" + n + ")"]);
  const input = node("input", null, {name: key, id: formId + "-" + key, type: key === "q" ? "search" : "text",
    value: values.join(" | "), "aria-label": labels[key] ?? human(key)});
  if (suggestions?.length) input.setAttribute("list", formId + "-choices-" + key);
  return node("label", [labels[key], input, suggestions?.length ? node("datalist", suggestions.map(([value, desc]) =>
    node("option", desc, {value})), {id: formId + "-choices-" + key}) : null]);
}

function filters(route, data, keys, expanded = []) {
  const formId = route.section + "-filters";
  const form = node("form", [
    node("div", keys.map(key => filterControl(key, route, data, formId)), {class: "filter-grid"}),
    expanded.length ? disclosure("More filters", node("div", expanded.map(key => filterControl(key, route, data, formId)),
      {class: "filter-grid"})) : null,
    node("div", [node("button", "Apply filters", {type: "submit"}),
      link("Clear all", address(route.section, route.tail, route.params.has("tab") ? {tab: route.params.get("tab")} : {}))],
    {class: "actions"}),
    node("div", [...route.params].filter(([key]) => filterNames.includes(key)).map(([key, value]) =>
      link((labels[key] ?? key) + " · " + value + " ×", change(route,
        {[key]: route.params.getAll(key).filter(item => item !== value), open: null}), "chip")), {class: "chips"}),
  ], {id: formId, class: "filter-bar", role: "search", "aria-label": "Filter " + route.section});
  const error = node("p", null, {role: "alert", class: "muted"});
  error.hidden = true;
  form.append(error);
  const submit = () => {
    const updates = {open: null};
    for (const [key, value] of new FormData(form)) {
      const words = value.split("|").map(part => part.trim()).filter(Boolean);
      if (key === "q" && words.some(word => word.length < 2)) {
        error.hidden = false;
        error.textContent = "Enter at least two characters to search.";
        return;
      }
      if (/(?:window|bias|margin|denominator|coefficient)_(?:g[et]|eq|le)$/.test(key) &&
          words.some(word => !rationalPattern.test(word) || /\/0+$/.test(word))) {
        error.hidden = false;
        error.textContent = "Enter an exact integer, fraction or finite decimal for " + labels[key] + ".";
        return;
      }
      updates[key] = words;
    }
    go(change(route, updates));
  };
  form.addEventListener("submit", event => { event.preventDefault(); submit(); });
  let debounce;
  form.querySelector('[name="q"]')?.addEventListener("input", event => {
    clearTimeout(debounce);
    const input = event.currentTarget;
    if (input.value.trim().length !== 1) debounce = setTimeout(() => { if (form.isConnected) submit(); }, 250);
  });
  return form;
}

function pager(route, page, {cursorName = "cursor", snapshotName = "snapshot"} = {}) {
  if (!page.rows.length && !page.offset) return null;
  const next = page.next_cursor ? link("Next page", change(route,
    {[cursorName]: page.next_cursor, [snapshotName]: page.snapshot})) : null;
  const previous = page.offset ? link("First page", change(route, {[cursorName]: null, [snapshotName]: null})) : null;
  return node("div", [node("span", "Showing " + (page.offset + 1) + "–" + (page.offset + page.rows.length) +
    " of " + page.total), previous, next], {class: "actions", "aria-label": "Results pages"});
}

function certTable(route, rows, sources, lawTab = null) {
  const lawHead = lawTab === "lower" ? ["Certified lower order"] : ["Exact order", "First non-uniform width"];
  const headings = lawTab ? ["Certificate", "Target", "Radix", ...lawHead, "Evidence and scope", "Theorems"] :
    ["Certificate", "Target", "Adapter", "Radix", "Recorded metric", "Evidence and review", "Theorems", "Source"];
  return table(lawTab ? "Digit law certificates" : "Research certificates", headings,
    rows.map(row => {
      const identifiers = row.identifiers ?? row.theorem_ids ?? [];
      const target = node("span", [row.target ?? row.target_constants?.[0] ?? unavailable,
        row.label ? node("small", [" ", row.label]) : null]);
      const markers = node("span", [evidence(row.evidence), " ", scope(proofScope(row)),
        row.evaluation ? [" ", badge("Unresolved evaluation", "warning")] : null,
        row.incomplete_jobs?.length ? [" ", badge("Incomplete source job", "warning")] : null,
        row.missing?.length ? [" ", badge(row.missing.length + " open conditions", "warning")] : null,
        node("div", verification[row.verification] ?? unavailable)]);
      const theorem = chips(identifiers.filter(id => /^(?:GF|BA)-/.test(id)).slice(0, 6));
      if (lawTab) return [openLink(route, row), target, row.radix, ...(lawTab === "lower" ?
        [exact(row.lower_order)] : [exact(row.exact_order), exact(row.first_nonuniform_width)]), markers, theorem];
      const headline = row.window ?? row.metrics?.[0];
      return [openLink(route, row), target, row.adapter, row.radix,
        headline ? node("span", [human(headline.name), " ", enclosure(headline.bounds), " ",
          scope(headline.scope), " ", evidence(headline.evidence)]) : null,
        markers, theorem, node("span", [sourceName(sources, row.database), node("div",
          (row.job_ids ?? []).slice(0, 4).map(id => [jobLink(row.database, id), " "]))])];
    }));
}

function jobTable(rows, sources, title = "Search jobs") {
  return table(title, ["Job", "Database", "Mode and adapters", "Status", "Committed / total", "Unresolved", "Last commit"],
    rows.map(job => [jobLink(job.database, job.id), node("span", [sourceName(sources, job.database),
      sources.some(row => row.id === job.database && row.legacy) ? [" ", legacyBadge(job.schema)] : []]),
    [job.mode, ...(job.adapters ?? [])].filter(Boolean).join(" · ") || unavailable, jobStatus(job),
    node("span", [exact(job.cursor), " / ", exact(job.total)]), exact(job.incomplete_count), periodLabel(job.last_committed_at)]));
}

export function overviewView(route, {data, proof = null, retained = null}) {
  const c = data.counts;
  const tiles = [
    ["Active searches", c.active, address("jobs", [], [["status", "running"], ["status", "queued"], ["status", "paused"]])],
    ["Completed searches", c.complete, address("jobs", [], {status: "completed"})],
    ["Limited, interrupted or stale", c.limited, address("jobs", [],
      [["status", "resource_limited"], ["status", "interrupted"], ["status", "stale"]])],
    ["Jobs with unresolved evaluations", c.unresolved, address("jobs", [], {incomplete: 1})],
    ["Stored certificates", c.certificates, address("certificates")],
    ["Certificates with recorded replay", c.replayed, address("certificates", [], {verification: "replayed"})],
    ["Certificates with open conditions", c.missing, address("certificates", [], {has_missing: 1})],
  ];
  const shortcuts = [
    ["Positive usable window", address("certificates", [], {target: "BC-09", window_gt: "0", sort: "window:desc"})],
    ["Exact normality order ≥ 2", address("laws", [], {exact_order_ge: "2"})],
    ["Unresolved evaluations", address("jobs", [], {incomplete: 1})],
    ["Single open condition", address("certificates", [], {single_missing: 1})],
    ["Resource-limited jobs", address("jobs", [], {status: "resource_limited"})],
    ["Latest committed", address("certificates", [], {sort: "committed:desc"})],
  ];
  const proofCharts = proof ? proofBreakdown(proof) : empty("The proof-accessibility breakdown is temporarily unavailable.");
  return [
    partial(data),
    node("p", [data.data_directory, " · " + data.sources.length + " databases · Catalogue snapshot ", exact(short(data.snapshot)),
      " · " + c.jobs + " jobs · " + c.incomplete + " incomplete jobs"], {class: "muted"}),
    node("div", tiles.map(([label, count, href]) => link([node("strong", count), label], href)), {class: "inventory"}),
    node("h2", "Quick filters"),
    node("div", shortcuts.map(([label, href]) => link(label, href, "chip")), {class: "chips"}),
    node("h2", "Latest committed certificates"),
    data.latest.length ? certTable(route, data.latest, data.sources) : empty("No certificate with a recorded job commit is available."),
    node("h2", "Active and recent jobs"),
    data.jobs.length ? jobTable(data.jobs, data.sources, "Recent search jobs") : empty("No search jobs recorded."),
    retained?.latest.length || retained?.jobs.length ? node("section", [
      node("h2", "Last readable records from unavailable databases"),
      retained.latest.length ? certTable(route, retained.latest, data.sources) : null,
      retained.jobs.length ? jobTable(retained.jobs, data.sources, "Last readable search jobs") : null,
    ], {class: "panel"}) : null,
    node("h2", "Usable post-clearing windows"),
    node("p", c.unmeasured + " certificates with no usable window recorded."),
    data.windows.map(group => charts.bars([group.target ?? unavailable, "radix " + total(group.radix), group.adapter].join(" · "),
      group.values.map(([value, count]) => {
        const href = address("certificates", [], {window_eq: value, target: group.target ?? undefined, radix: group.radix ?? undefined});
        return {label: value, value: count, action: () => go(href), href: link(value, href)};
      }), {note: [scopes[group.scope], group.evidence, group.unit, group.definition].join(" · ")})),
    node("h2", "Proof-accessibility breakdown"), proofCharts,
    node("h2", "Database inventory"),
    data.sources.length ? table("Databases", ["Name", "State", "Schema", "Certificates", "Jobs", "Unresolved"],
      data.sources.map(source => [source.name, badge(human(source.status), source.status !== "available" ? "warning" : ""),
        source.legacy ? legacyBadge(source.schema_version) : source.schema_version, source.candidate_count,
        source.job_count, source.incomplete_count])) : empty("No SQLite databases were found in the configured catalogue."),
    data.sources.filter(source => source.status === "available").map(source => {
      const density = data.density[source.id] ?? [];
      return density.length ? charts.bars(source.name + " · recorded certificate density",
        density.map(row => ({label: [row.target ?? unavailable, row.adapter, row.evidence].join(" · "), value: row.count})),
        {note: "Counts by target, adapter and evidence. Activity buckets " + unavailable.toLowerCase() + "."}) : null;
    }),
    data.checkers.length ? disclosure("Checker fingerprints", table("Recorded checker fingerprints",
      ["Checker SHA-256", "Certificates"], data.checkers.map(([key, count]) => [exact(key, true), count]))) : null,
  ];
}

function proofBreakdown(proof) {
  const counts = new Map();
  for (const row of proof.proof_accessibility_frontier ?? []) {
    if (!counts.has(row.objective)) counts.set(row.objective, [0, 0, 0, 0]);
    const missing = row.missing_conditions?.length ?? 0;
    const obstructed = row.barrier_ids?.length || row.model?.kind === "reflection-obstruction";
    counts.get(row.objective)[obstructed ? 0 : missing > 1 ? 1 : missing ? 2 : 3]++;
  }
  const names = ["Obstructed", "Two or more open conditions", "One open condition", "All listed conditions verified"];
  return counts.size ? [...counts].map(([objective, values]) => charts.stacked(human(objective),
    [{label: "Frontier entries", values}], names,
    "Counts describe recorded conditions. " + (proof.proof_accessibility_frontier_counts?.[objective]?.omitted ?? 0) +
      " additional frontier entries omitted by the API.")) : empty("No proof-accessibility frontier entries are recorded.");
}

export function certificateView(route, data) {
  const law = route.section === "laws";
  const lawTab = route.params.get("tab") === "lower" ? "lower" : "exact";
  const shown = law ? ["radix", lawTab === "lower" ? "order_lower_ge" : "exact_order_ge", "gf", "adapter"] :
    ["q", "target", "adapter", "gf", "window_gt"];
  const expanded = filterNames.filter(key => !shown.includes(key));
  const {page} = data;
  const sortChoices = [["Stable ID", "id:asc"], ["Latest committed", "committed:desc"],
    ["Usable window", "window:desc"], ["Signed margin", "margin:desc"], ["Denominator", "denom:asc"],
    ["Exact normality order", "exact_order:desc"], ["Certified lower order", "lower_order:desc"]];
  const sort = node("select", sortChoices.map(([label, value]) => node("option", label, {value})),
    {"aria-label": "Sort certificate results"});
  sort.value = route.params.get("sort")?.split(",")[0] ?? "id:asc";
  sort.addEventListener("change", () => go(change(route, {sort: sort.value, open: null})));
  const orderCharts = new Map();
  const discrepancyCharts = new Map();
  if (law) for (const entry of data.order_groups) {
    const key = ["Radix " + entry.radix, lawTab === "lower" ? "certified lower order" : "exact order",
      scopes[entry.scope], entry.evidence].join(" · ");
    if (!orderCharts.has(key)) orderCharts.set(key, []);
    const href = change(route, {[lawTab === "lower" ? "order_lower_ge" : "exact_order_eq"]: entry.order, open: null});
    orderCharts.get(key).push({label: entry.order, value: entry.count, href: link(entry.order, href), action: () => go(href)});
  }
  if (law) for (const row of page.rows) {
    if (!row.discrepancy) continue;
    const label = [row.target, "radix " + total(row.radix), scopes[row.discrepancy.scope], row.discrepancy.evidence]
      .filter(Boolean).join(" · ");
    if (!discrepancyCharts.has(label)) discrepancyCharts.set(label, []);
    discrepancyCharts.get(label).push({label: short(row.certificate_id), bounds: [row.discrepancy.value, row.discrepancy.value]});
  }
  return [
    partial(data),
    law ? tabs(route, [
      ["Exact order", change(route, {tab: "exact", open: null}), "exact"],
      ["Lower bound only", change(route, {tab: "lower", exact_order_ge: null, exact_order_eq: null, open: null}), "lower"],
    ], lawTab) : null,
    filters(route, data, shown, expanded),
    node("div", [
      node("p", page.total + " matching · " + data.sources.filter(row => row.status === "available").length +
        " databases scanned · " + data.sources.filter(row => row.status !== "available").length + " skipped · " +
        data.matching_jobs + " source jobs · " + data.incomplete_jobs + " incomplete"),
      node("label", ["Sort ", sort]),
    ], {class: "actions"}),
    node("p", ["Snapshot ", exact(short(page.snapshot)), law ? "" : " · " + data.no_window + " with no window recorded"], {class: "muted"}),
    !law && route.params.has("window_gt") ? link("Compare with reference", change(route,
      {window_gt: null, sort: null, references: 1}, "frontiers", [])) : null,
    page.rows.length ? certTable(route, page.rows, data.sources, law ? lawTab : null) :
      empty("No matching " + (law ? "digit laws" : "certificate records") + ". Adjust or clear the filters."),
    pager(route, page),
    [...orderCharts].map(([title, values]) => charts.bars(title, values)),
    discrepancyCharts.size ? node("h2", "Limiting discrepancy on this page") : null,
    charts.discrepancy([...discrepancyCharts].map(([title, rows]) => ({title, rows,
      note: "Recorded limiting extreme interval discrepancy. The endpoints of the axis are 0 and 1."}))),
  ];
}

export function jobsView(route, data, writable) {
  const {page} = data;
  return [
    partial(data), writable ? link("Request queue", address("jobs", ["requests"])) : null,
    filters(route, data, ["q", "db", "status", "adapter", "incomplete"]),
    node("p", page.total + " matching jobs · " + data.sources.length + " databases"),
    page.rows.length ? jobTable(page.rows, data.sources) : empty("No matching jobs. Clear filters or check the data sources in Overview."),
    pager(route, page),
  ];
}

export function jobView(route, data) {
  const {job, database_name: database} = data;
  const active = route.params.get("tab") ?? "summary";
  const entries = [["Summary", "summary"], ["Coverage", "coverage"], ["Resources", "resources"],
    ["Unresolved (" + job.incomplete_count + ")", "unresolved"]];
  const nav = tabs(route, entries.map(([name, key]) => [name, change(route, {tab: key}), key]), active);
  const coverageData = job.coverage ?? {};
  const summary = [
    pairList([["Job ID", exact(job.id, true)], ["Database", database], ["Mode", job.mode],
      ["Adapters", job.adapters.join(", ") || unavailable], ["Committed units", exact(job.cursor)],
      ["Total units", exact(job.total)], ["Stop reason", job.stop_reason], ["Details", tree(job.detail)],
      ["Checker and source", tree(job.source)], ["Last commit", periodLabel(job.last_committed_at)],
      ["Last heartbeat", periodLabel(job.heartbeat)]]),
    link("Browse certificates for this job", address("certificates", [], {db: job.database, job: job.id})),
  ];
  const report = node("div", [link("Open representation frontiers", address("frontiers", [], {db: job.database, job: job.id})),
    " ", button("Export job summary", () => saveFile(new Blob([JSON.stringify(job, null, 2)], {type: "application/json"}),
      job.id.slice(0, 12) + "-job.json"))], {class: "actions"});
  let content = summary;
  if (active === "coverage") content = [
    node("p", "Committed prefix of the enumeration. Mathematical completeness is a separate question."),
    Object.entries(coverageData).map(([label, values]) => {
      const groups = Object.entries(values);
      if (!groups.length) return null;
      return charts.stacked("Domain coverage · " + human(label),
        groups.map(([key, value]) => ({label: key, values: [value.completed, value.remaining]})),
        ["Committed units", "Remaining units"], "Segment lengths represent recorded work units.");
    }),
    Object.keys(coverageData).length ? null : empty(unavailable),
  ];
  if (active === "resources") content = tree(job.resources, data.sources.find(row => row.id === job.database)?.legacy ?
    "Not recorded in schema " + job.schema : unavailable);
  if (active === "unresolved") {
    const page = job.receipts;
    const posixPath = "'" + database.replaceAll("'", "'\\''") + "'";
    const powershellPath = "'" + database.replaceAll(/['‘’]/g, quote => quote + quote) + "'";
    const retry = " scripts/arithmetic_research_engine.py retry-incomplete --job " + job.id + " -- ";
    content = page?.total ? [
      table("Unresolved evaluations · " + page.total, ["Work unit", "Rank", "Adapter", "Reason", "Error",
        "Retry status", "Exact input", "Exact required resource", "Recorded time"],
      page.rows.map(row => [row.work_unit_index, row.sub_rank ?? unreleased, row.adapter ?? unreleased,
        node("span", [row.failure_reason, " ", row.legacy ? badge("Legacy receipt", "warning") : openLink(route, row.card_id)]),
        row.error_type ?? unreleased, row.retry_status ?? unreleased,
        row.input_exact == null ? unreleased : exact(row.input_exact, true),
        row.resource_exact == null ? unreleased : exact(row.resource_exact, true), row.recorded_at ?? unreleased])),
      pager(route, page),
      identity(job.id) ? [node("h2", "Retry commands"),
        node("p", "Run from the repository root. If the database is stored elsewhere, edit its path in the command."),
        ...[["POSIX shell", "python3" + retry + posixPath], ["PowerShell", "python" + retry + powershellPath]]
          .map(([shell, command]) => [node("h3", shell), node("pre", command), copy("Copy " + shell + " command", command)]),
      ] : null,
    ] : empty("No unresolved evaluation receipts are recorded for this job.");
  }
  return [
    partial(data), link("Back to search jobs", address("jobs", [], route.params.has("db") ? {db: job.database} : {})),
    node("h2", database + " · " + short(job.id)), node("div", [
      jobStatus(job), job.incomplete_count ? badge(job.incomplete_count + " unresolved evaluations", "warning") : null,
      data.sources.some(row => row.id === job.database && row.legacy) ? legacyBadge(job.schema) : null,
    ], {class: "chips"}), nav, content, report,
  ];
}

export function queueView(route, data, enabled) {
  if (!enabled) return empty("This server is read-only. Search creation is disabled.");
  const requested = route.tail[1];
  const receipts = (data?.requests ?? []).filter(row => !requested || row.id === requested);
  return [
    node("p", "Submit bounded requests from a local client using the request-submit command. This view lists recorded queue receipts."),
    receipts.length ? table("Authorized request receipts", ["Request", "Adapter", "State", "Recorded limits"],
      receipts.map(row => [link(short(row.id), address("jobs", ["requests", row.id])), row.request?.adapter,
        badge(human(row.status)), tree({max_candidates: row.request?.max_candidates, max_wall_seconds: row.request?.max_wall_seconds})])) :
      empty("No request receipts are available."),
  ];
}

function passportName(passport) {
  const definition = passport.definition ?? unavailable;
  return [human(passport.x?.name), passport.y ? human(passport.y.name) : null, passport.target,
    passport.radix != null ? "radix " + passport.radix : null, scopes[passport.scope], passport.adapter, definition].filter(Boolean).join(" · ");
}

export function frontiersView(route, data) {
  const selected = route.params.get("passport") ?? "";
  const select = node("select", [
    node("option", "All passports", {value: ""}),
    data.passports.map(row => node("option", passportName(row.passport) + " · " + row.count, {value: row.id})),
  ], {"aria-label": "Compatibility passport"});
  select.value = selected;
  select.addEventListener("change", () => go(change(route, {passport: select.value, open: null})));
  return [
    partial(data),
    filters(route, data, ["target", "radix", "db", "job", "scope_kind"], ["adapter", "evidence", "objective"]),
    node("div", [node("label", ["Compatibility passport ", select]),
      link(route.params.get("references") === "0" ? "Show reference" : "Hide reference",
        change(route, {references: route.params.get("references") === "0" ? "1" : "0"})),
      link(route.params.get("dominated") === "1" ? "Hide dominated points" : "Show dominated points",
        change(route, {dominated: route.params.get("dominated") === "1" ? null : "1"})),
      link(route.params.get("boxes") === "1" ? "Hide enclosure boxes" : "Show enclosure boxes",
        change(route, {boxes: route.params.get("boxes") === "1" ? null : "1"})),
    ], {class: "actions"}),
    node("p", "Each panel has its own axes. Its passport records the target, radix, metrics, units, scope, definition, model and evidence."),
    data.ambiguous_metric_records ? banner("Conflicting recorded measurements prevented plotting some axes for " +
      data.ambiguous_metric_records + " records. Inspect their certificate cards for the recorded values.", "warning") : null,
    data.passports.length > data.panels.length && !selected ? banner(
      "Showing " + data.panels.length + " of " + data.passports.length + " passports. Choose a passport to inspect it.") : null,
    data.panels.length ? data.panels.map(panel => {
      const p = panel.passport;
      const revisions = new Set(panel.points.map(point => point.checker).filter(Boolean));
      const ref = panel.reference;
      const comparison = panel.points.some(point => point.comparison === "different quantity or normalization");
      const targetLink = id => openLink(route, id);
      return node("section", [
        node("h2", human(p.x.name) + (p.y ? " × " + human(p.y.name) : "")),
        node("div", [scope(p.scope), evidence(p.evidence), revisions.size > 1 ?
          badge("Mixed checker revisions (" + revisions.size + ")") : null,
          panel.points.some(point => point.incomplete_jobs?.length) ? badge("Incomplete source jobs", "warning") : null],
        {class: "chips"}),
        disclosure("Compatibility passport", pairList([
          ["Target", p.target], ["Radix", p.radix], ["Adapter", p.adapter], ["Model", tree(p.model)],
          ["X metric", human(p.x.name) + " · " + p.x.unit + " · " + p.x.direction],
          ["Y metric", p.y ? human(p.y.name) + " · " + p.y.unit + " · " + p.y.direction : "One-dimensional interval"],
          ["Scope", scope(p.scope)], ["Definition", p.definition], ["Evidence", evidence(p.evidence)],
          ["Passport ID", exact(panel.id, true)],
        ])),
        ref ? node("p", ["24-node reference · ", chips([ref.theorem]), " ", evidence(ref.evidence), " ",
          scope(ref.scope), " ", enclosure(ref.bounds, true)]) : null,
        comparison ? banner("Reference comparison: different quantity or normalization.", "warning") : null,
        charts.compatiblePoints(panel).length !== panel.points.length ?
          banner("Points were withheld because their passport differs from this panel.", "error") :
          charts.frontier(panel, passportName(p), id => go(change(route, {open: id})),
            targetLink, route.params.get("boxes") === "1"),
        node("p", panel.total + " points · " + panel.hidden + " dominated hidden · " + panel.omitted +
          " additional points omitted from this view."),
      ], {class: "panel"});
    }) : empty("No compatible frontiers match this selection. Choose another passport or clear the filters."),
  ];
}

const problemStatuses = [["External problem status", "external_status"], ["Project result status", "project_status"],
  ["Historical priority", "historical_priority"], ["Human review status", "human_review_status"]];

export function problemsView(route, data) {
  const active = route.params.get("tab") ?? "op";
  const all = [...data.problems, ...data.constants, ...data.families];
  const selected = all.find(row => row.id === route.tail[0]);
  const registry = active === "bc" ? data.constants : active === "bf" ? data.families : data.problems;
  const nav = tabs(route, [["External problems", "op"], ["Constants · BC", "bc"], ["Families · BF", "bf"]]
    .map(([label, key]) => [label, address("problems", [], {tab: key}), key]), active);
  const intro = banner(node("p", "Local research view · loopback only · separate from the public website."));
  if (route.tail.length && !selected) return [intro, nav, partial(data),
    empty("No registry entry is available for " + route.tail[0] + "."),
    link("Find associated engine records", address("certificates", [], {op: route.tail[0]}))];
  if (selected) {
    const op = /^(EOP|OP)-/.test(selected.id);
    const related = [...(selected.bc_ids ?? []), ...(selected.bf_ids ?? []),
      ...(selected.registry_ids ?? []), ...(selected.barrier_ids ?? [])];
    const count = Object.values(selected.counts ?? {}).reduce((n, count) => n + Number(count), 0);
    const href = address("certificates", [], {[op ? "op" : selected.id.startsWith("BC-") ? "bc" : "bf"]: selected.id});
    const fields = op ? [
      ...problemStatuses.map(([label, key]) => [label, selected[key] || unreleased]),
      ["Status last checked", selected.status_checked || unreleased], ["Source version", selected.source_version || unreleased],
      ["Status basis", selected.status_basis || unreleased], ["Strongest recorded result", selected.strongest_result || unreleased],
      ["Internal evidence", selected.internal_evidence ? evidence(selected.internal_evidence) : unreleased],
      ["Difference from the original problem", selected.exact_difference || selected.open_part || unreleased],
      ["Remaining obligation", selected.remaining || unreleased],
    ] : [
      ["Radices", selected.radices_scope], ["Full normality", human(selected.full_normality)],
      ["Simple normality", human(selected.simple_normality)], ["Discrepancy", human(selected.discrepancy_status)],
      ["Digit-frequency status", human(selected.digit_frequency_status)], ["Open frontier", selected.open_frontier],
    ];
    return [
      intro, nav, partial(data), node("h2", selected.id + " · " + (selected.title ?? selected.name)),
      node("p", selected.statement ?? selected.definition ?? selected.formula ?? unreleased), pairList(fields),
      node("h3", "Sources"), selected.sources?.length ? list(selected.sources) :
        selected.external_sources?.length ? list(selected.external_sources) : node("p", unreleased),
      selected.links?.length ? list(selected.links.map(item => external(item.label, item.url))) : null,
      node("h3", "Related identifiers"), chips(related),
      node("h3", "Linked certificates"), op ? node("p", count + " indexed records associated with this problem.") : null,
      link("Open associated records in Certificate explorer", href),
      op ? node("h3", "Obligation coverage") : null,
      op ? selected.obligations?.length ? charts.requirements("Recorded obligation states",
        selected.obligations.map(row => [row.hypothesis, row.state]), "Recorded requirements and states.") :
        node("p", "Per-hypothesis counts · " + unavailable) : null,
      op && count ? table("Linked records by recorded status", ["Recorded status", "Count"],
        Object.entries(selected.counts).map(([status, n]) => [human(status), exact(n)])) : null,
    ];
  }
  return [intro, nav, partial(data), registry.length ? table(active === "op" ? "External problem registry" : "Benchmark targets",
    active === "op" ? ["Identifier", "Name", ...problemStatuses.map(([label]) => label)] :
      ["Identifier", "Name", "Radix scope", "Full normality", "Digit-frequency status"],
    registry.map(row => [link(row.id, address("problems", [row.id], {tab: active})), row.title ?? row.name,
      ...(active === "op" ? problemStatuses.map(([, key]) => row[key] || unreleased) :
        [row.radices_scope, human(row.full_normality), human(row.digit_frequency_status)])])) :
    empty(active === "op" ? "No external-problem registry found at the configured location. It is created by Track O." :
      "No benchmark registry records are available.")];
}

function asLatex(formula) {
  const match = /\b(?:log|ln)\s*\(/g;
  return formula.replace(match, "\\ln(")
    .replaceAll(/(?<=\d)\s*\*\s*(?=\\)/g, " \\cdot ")
    .replaceAll(/(-?\d+)\/(\d+)/g, "\\frac{$1}{$2}");
}

function legalDiscrepancy(result) {
  const discrepancy = result.limiting_discrepancy;
  const scalar = input => typeof input === "string" || typeof input === "number";
  function bounds(value) {
    if (scalar(value)) return [value, value];
    return Array.isArray(value) && value.length === 2 && value.every(scalar) ? value : null;
  }
  if (bounds(discrepancy)) return [["D∞", bounds(discrepancy)]];
  const values = [];
  if (bounds(result.Dminus ?? discrepancy?.liminf)) values.push(["D⁻", bounds(result.Dminus ?? discrepancy.liminf)]);
  if (bounds(result.Dplus ?? discrepancy?.limsup)) values.push(["D⁺", bounds(result.Dplus ?? discrepancy.limsup)]);
  return values;
}

export function cardView(route, card, law, signal) {
  const {row, result} = card;
  const headline = card.metrics ?? [];
  const stored = card.schema != null && card.legacy ? "Not recorded in schema " + card.schema : unavailable;
  const base = card.parameters?.b ?? card.parameters?.base;
  const originalId = row.certificate_id ?? row.id;
  const formula = card.formula?.source === "target label" ? null : card.formula?.text;
  const requirements = card.requirements ?? [];
  const missing = card.missing_hypotheses ?? [];
  const lawNotes = legalDiscrepancy(result);
  const key = row.id;
  const exportButton = card.replay?.file && card.replay.command ? button("Download certificate JSON", async event => {
    const trigger = event.currentTarget;
    trigger.disabled = true;
    try {
      saveFile(await api.exportCertificate(key, signal), card.replay.file);
      announce("Certificate downloaded");
    } catch (error) {
      if (error.name !== "AbortError") {
        announce(error.message);
        trigger.textContent = "Retry certificate download";
      }
    } finally {
      trigger.disabled = false;
    }
  }) : null;
  const metricRows = headline.slice(0, 200).map(metric => [
    human(metric.name), enclosure(metric.bounds), metric.bounds[0] === metric.bounds[1] ? "Exact" :
      metric.bounds.includes(null) ? "One-sided bound" : "Enclosure", metric.unit, scope(metric.scope), evidence(metric.evidence),
  ]);
  const conditionNames = {"verified": "✓ Verified", "open": "○ Open", "not_applicable": "– Not applicable",
    "not_recorded": "? Not recorded"};
  const detailHref = address(route.section === "laws" ? "laws" : "certificates", [key], {db: row.database});
  return [
    node("div", [evidence(row.evidence), badge(verification[card.verification], card.verification === "replayed" ? "good" : ""),
      card.legacy ? legacyBadge(card.schema) : null, row.evaluation ? badge("Unresolved evaluation", "warning") : null,
      card.incomplete_evaluation_reasons?.length ? badge("Incomplete evaluation", "warning") : null,
      missing.length ? badge(missing.length + " open hypotheses", "warning") : null], {class: "chips"}),
    node("p", [row.target_constants?.join(" · ") || unavailable, " · ", row.adapter, base == null ? "" : " · radix " + base]),
    pairList([["Certificate ID", exact(originalId, true)], ["Database", card.database_name],
      ["Linked jobs", card.job_ids.length ? card.job_ids.map(id => [jobLink(row.database, id), " "]) : unreleased]]),
    link("Open full page", detailHref),
    node("h3", "Formula"),
    formula ? [node("pre", formula),
      card.parameters?.slopes || card.parameters?.schedule_groups ? pairList([
        ["Cutoff slopes", tree(card.parameters.slopes, stored)], ["Schedule groups", tree(card.parameters.schedule_groups, stored)],
      ]) : null,
      node("div", [copy("Copy as text", formula), copy("Copy as LaTeX", asLatex(formula))], {class: "actions"})] :
      node("p", stored),
    node("h3", "Exact parameters"),
    table("Certificate input parameters", ["Parameter", "Exact value"],
      Object.entries(card.parameters ?? {}).map(([label, value]) => [human(label), tree(value, stored)])),
    node("h3", "Target identity"),
    pairList([["Identity", result.exact_identity_verified == null ? stored : result.exact_identity_verified ? "Established in the certificate" : "Open"],
      ["Finite status", result.finite_status ?? stored], ["Asymptotic status", result.asymptotic_status ?? stored]]),
    node("h3", "Exact results"),
    metricRows.length ? table("Mathematical results", ["Metric", "Exact value", "Value form", "Unit", "Scope", "Evidence"], metricRows) :
      empty(stored),
    card.laws.length || lawNotes.length ? node("h3", "Digit and word laws") : null,
    lawSection(route, card, law),
    ...lawNotes.map(([label, bounds]) => charts.discrepancy([{title: label + " · limiting discrepancy",
      rows: [{label: short(originalId), bounds}], note: row.evidence + " · Asymptotic limit · exact enclosure in the data table."}])),
    node("h3", "Applicable theorems and conclusions"), chips(card.identifiers),
    result.refutes ? pairList([["Refutes", tree(result.refutes)], ["Satisfies", tree(result.satisfies)]]) : null,
    result.asymptotic_status ? null : node("p", "No asymptotic conclusion is recorded."),
    requirements.length ? disclosure("Supported conclusions and remaining arithmetic obligations", requirements.map(profile =>
      pairList([[human(profile.objective), list(profile.supported_conclusions ?? [])],
        ["Remaining arithmetic obligations", tree(profile.arithmetic_obligations)]]))) : null,
    result.conditional_conclusions?.length ? pairList([
      ["Finite conclusions", tree(result.supported_conclusions, stored)],
      ["Conditional conclusions", tree(result.conditional_conclusions, stored)],
    ]) : null,
    node("h3", "Hypotheses"),
    pairList([["Recorded as verified", tree(card.verified_hypotheses, stored)],
      ...(result.assumed_hypotheses?.length ? [["Assumed hypotheses", tree(result.assumed_hypotheses, stored)]] : []),
      ["Missing hypotheses", tree(card.missing_hypotheses, stored)],
      ["Incomplete evaluation reasons", tree(card.incomplete_evaluation_reasons, stored)]]),
    requirements.map(profile => disclosure("Requirements · " + human(profile.objective),
      charts.requirements("Proof obligations · " + human(profile.objective),
        Object.entries(profile.hypothesis_vector ?? {}).map(([name, state]) =>
          [human(name), conditionNames[state] ?? human(state)]),
        "Diagram of recorded requirements for the objective."))),
    node("h3", "Reference comparisons"),
    card.comparisons.length ? list(card.comparisons.map(item => [
      chips([item.theorem]), " ", human(item.metric), " · ", item.comparison, " · ", enclosure(item.bounds, true), " ",
      evidence(item.evidence), " ", scope(item.scope),
    ])) : node("p", stored),
    node("h3", "Provenance"),
    pairList([["Schema", card.schema], ["Source revision", tree(card.source_revision, stored)],
      ["Stored SHA-256", card.sha256 ? exact(card.sha256, true) : stored], ["Ingestion origins", tree(card.ingestion_origins, stored)],
      ["Original receipt", tree(row.evaluation, stored)]]),
    disclosure("All recorded result fields", tree(result, stored)),
    node("h3", "Certificate replay"),
    node("p", "Download the certificate and run the command locally to reproduce the recorded computation with the recorded checker source."),
    card.replay.command ? [node("pre", card.replay.command), copy("Copy replay command", card.replay.command)] : node("p", stored),
    node("div", [exportButton, copy("Copy link", new URL(detailHref, location.href).href)], {class: "actions"}),
  ];
}

function lawSection(route, card, law) {
  if (!card.laws.length) return [];
  const current = Number(route.params.get("width") ?? card.laws[0]);
  const select = node("select", card.laws.map(width => node("option", "Width " + width, {value: width})),
    {"aria-label": "Word width"});
  select.value = current;
  select.addEventListener("change", () => go(change(route, {width: select.value, lcursor: null, lsnapshot: null})));
  const deviation = route.params.get("frequency") === "deviation";
  const search = node("input", null, {name: "word", type: "search", value: route.params.get("word"), "aria-label": "Search words"});
  const form = node("form", [search, node("button", "Find word", {type: "submit"})], {class: "actions"});
  form.addEventListener("submit", event => {
    event.preventDefault();
    go(change(route, {word: search.value.trim() || null, lcursor: null, lsnapshot: null}));
  });
  const page = law?.page;
  const title = (law?.scope === "asymptotic_limit" ? "Exact limiting law" : "Recorded word law") +
    " · radix " + (law?.radix ?? unavailable) + " · width " + current;
  return [
    node("div", [node("label", ["Word width ", select]), link(deviation ? "Show frequencies" : "Show deviations",
      change(route, {frequency: deviation ? null : "deviation"}))], {class: "actions"}), form,
    law?.error ? banner(law.error, "error") : null,
    page ? [node("p", [scope(law.scope), " ", evidence(law.evidence), " · Σ = ", exact(law.sum_exact)]),
      page.rows.length && (law.width === 1 || law.grid) ? charts.wordGrid(title, law, deviation) : null,
      page.rows.length ? null : empty("No words match this search."),
      table("Exact word frequencies", ["Word", "Frequency", "Deviation from uniform", "Uniform"],
        page.rows.map(row => [row.word, exact(row.frequency), exact(row.deviation), row.uniform ? "Yes" : "No"])),
      pager(route, page, {cursorName: "lcursor", snapshotName: "lsnapshot"})] : null,
    card.result.first_nonuniform_word ? pairList([["First non-uniform word", tree(card.result.first_nonuniform_word)]]) : null,
  ];
}

export function legacyView(data, published) {
  const snapshot = data.frontier ?? data;
  const points = snapshot.points ?? [];
  return [
    snapshot.progress?.status ? jobStatus({...snapshot.progress, incomplete_count: snapshot.progress.incomplete_count}) : null,
    snapshot.projection_catching_up ? banner("Snapshot is catching up with committed work.", "warning") : null,
    pairList([["Job", exact(snapshot.job)], ["Captured", snapshot.captured_at], ["Committed / total",
      node("span", [exact(snapshot.progress?.cursor), " / ", exact(snapshot.progress?.total)])]]),
    published || snapshot.has_live_analysis === false ? empty("Analysis is not available from a published snapshot.") : null,
    points.length ? table("Recorded frontier coordinates", ["Certificate", "Off-radix rate", "Radix depth", "Nodes", "Coefficients"],
      points.map(point => [
        snapshot.legacyPrefix && identity(point.id) ? link(short(point.id), snapshot.legacyPrefix + "/certificate/" + encodeURIComponent(point.id)) :
          short(point.id),
        enclosure(point.x?.exact ?? point.x), enclosure(point.y?.exact ?? point.y), tree(point.nodes), tree(point.coefficients),
      ])) : empty("No representation coordinates are recorded in this snapshot."),
    snapshot.proof_accessibility_frontier?.length ? proofBreakdown(snapshot) : null,
    snapshot.progress ? disclosure("Recorded job summary", tree(snapshot.progress)) : null,
  ];
}
