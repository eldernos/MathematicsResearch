"use strict";

const $ = (name) => document.getElementById(name);
const number = new Intl.NumberFormat("en-US");
const lens = new Intl.NumberFormat("en-US", { maximumFractionDigits: 4 });
const compact = new Intl.NumberFormat("en-US", { maximumFractionDigits: 3 });
const chart = $("chart");
const toggle = $("reference-toggle");
const params = new URLSearchParams(window.location.search);
const database = params.get("db");
const job = params.get("job");
const scoped = /^[0-9a-f]{64}$/.test(database) && /^[0-9a-f]{64}$/.test(job);
const api = scoped ? `/api/db/${database}/jobs/${job}` : "/api";
let points = [];
let hitTargets = [];
let selected = null;
let lastSignature = "";
let proofSignature = "";
let segments = { search: [], combined: [] };

function node(tag, content, className) {
  const element = document.createElement(tag);
  if (content !== undefined) element.textContent = content;
  if (className) element.className = className;
  return element;
}

function chartNumber(value) {
  if (typeof value === "number") return value;
  const [numerator, denominator = "1"] = value.split("/");
  const scale = 10n ** 18n;
  return Number(BigInt(numerator) * scale / BigInt(denominator)) / Number(scale);
}

function precisionValue(data) {
  const [lo, hi] = data.exact;
  if (lo === hi && lo.length <= 18) return lo;
  return lens.format(data.mid);
}

function selectPoint(id) {
  selected = id;
  const point = points.find((p) => p.id === id);
  if (!point) return;
  for (const button of $("point-list").children) {
    button.setAttribute("aria-pressed", button.dataset.point === id ? "true" : "false");
  }
  const details = $("selection");
  details.replaceChildren(node("h3", point.reference || "Search candidate"));
  const metrics = node("dl", undefined, "metrics");
  for (const [label, value] of [["Odd rate", point.x], ["Shifted depth", point.y]]) {
    const output = node("dd", precisionValue(value));
    output.title = value.exact.join(" to ");
    metrics.append(node("dt", label), output);
    if (value.exact[0] !== value.exact[1]) {
      const display = new Intl.NumberFormat("en-US", { maximumSignificantDigits: 10 });
      output.append(node("small", display.format(value.lo) + " – " + display.format(value.hi), "metric-bound"));
    }
  }
  details.append(metrics);
  const terms = node("ul", undefined, "term-list");
  point.nodes.forEach((x, index) => {
    const expression = point.coefficients[index] + " × ln(1 + (" + x + "))";
    terms.append(node("li", expression + "   ·   slope " + point.slopes[index]));
  });
  details.append(terms);
  const link = node("a", "Download exact certificate");
  link.href = api + "/certificate/" + id;
  details.append(link);
  draw();
}

function visible() {
  return points.filter((point) => toggle.checked || point.search);
}

function axisStep(max, count) {
  const wanted = max / count;
  const scale = 10 ** Math.floor(Math.log10(wanted));
  return ([1, 2, 2.5, 5, 10].find((candidate) => candidate * scale >= wanted) || 10) * scale;
}

function draw() {
  const rect = chart.getBoundingClientRect();
  if (!rect.width) return;
  const pixelRatio = window.devicePixelRatio || 1;
  chart.width = Math.round(rect.width * pixelRatio);
  chart.height = Math.round(rect.height * pixelRatio);
  const ctx = chart.getContext("2d");
  ctx.scale(pixelRatio, pixelRatio);
  const style = getComputedStyle(document.documentElement);
  const color = (name) => style.getPropertyValue("--" + name).trim();
  const w = rect.width, h = rect.height;
  const plot = { left: 38, top: 15, right: w - 17, bottom: h - 30 };
  const display = visible();
  hitTargets = [];
  const xmax = Math.max(.12, ...display.map((p) => p.x.hi)) * 1.07;
  const ymax = Math.max(.08, ...display.map((p) => p.y.hi)) * 1.11;
  const px = (x) => plot.left + x / xmax * (plot.right - plot.left);
  const py = (y) => plot.bottom - y / ymax * (plot.bottom - plot.top);

  ctx.font = '12px system-ui, sans-serif';
  ctx.fillStyle = color("muted");
  ctx.strokeStyle = color("line");
  ctx.lineWidth = 1;
  const ystep = axisStep(ymax, 5);
  const xstep = axisStep(xmax, Math.max(3, Math.floor(w / 90)));
  ctx.textAlign = "right";
  ctx.textBaseline = "middle";
  for (let tick = 0; tick <= ymax + 1e-10; tick += ystep) {
    const y = py(tick);
    ctx.beginPath(); ctx.moveTo(plot.left, y); ctx.lineTo(plot.right, y); ctx.stroke();
    ctx.fillText(compact.format(tick), plot.left - 8, y);
  }
  ctx.textAlign = "center";
  ctx.textBaseline = "top";
  for (let tick = 0; tick <= xmax + 1e-10; tick += xstep) {
    const x = px(tick);
    ctx.beginPath(); ctx.moveTo(x, plot.top); ctx.lineTo(x, plot.bottom); ctx.stroke();
    ctx.fillText(compact.format(tick), x, plot.bottom + 8);
  }
  if (!display.length) {
    ctx.fillText("Waiting for certified points", (plot.left + plot.right) / 2, h / 2);
    return;
  }

  const displayed = new Map(display.map((point) => [point.id, point]));
  function trace(edges, dashed) {
    ctx.setLineDash(dashed ? [3, 4] : []);
    ctx.strokeStyle = color("accent");
    ctx.lineWidth = 1.3;
    for (const [left, right] of edges) {
      const a = displayed.get(left), b = displayed.get(right);
      if (!a || !b) continue;
      ctx.beginPath(); ctx.moveTo(px(a.x.mid), py(a.y.mid)); ctx.lineTo(px(b.x.mid), py(b.y.mid)); ctx.stroke();
    }
    ctx.setLineDash([]);
  }
  trace(segments.search, true);
  if (toggle.checked) trace(segments.combined, false);

  for (const p of display) {
    const x = px(p.x.mid), y = py(p.y.mid);
    const reference = p.reference && toggle.checked;
    const accent = color(reference ? "reference" : "accent");
    const radius = selected === p.id ? 7 : 4.6;
    ctx.lineWidth = 1;
    ctx.strokeStyle = accent;
    ctx.beginPath();
    ctx.moveTo(px(p.x.lo), y); ctx.lineTo(px(p.x.hi), y);
    ctx.moveTo(x, py(p.y.lo)); ctx.lineTo(x, py(p.y.hi));
    ctx.stroke();
    ctx.fillStyle = reference ? color("paper") : accent;
    ctx.lineWidth = p.id === selected ? 2.4 : 1.7;
    ctx.beginPath(); ctx.arc(x, y, radius, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    hitTargets.push({ x, y, id: p.id });
  }
}

function nearest(event) {
  const bounds = chart.getBoundingClientRect();
  let best = null;
  let distance = 14;
  for (const hit of hitTargets) {
    const local = Math.hypot(hit.x - event.clientX + bounds.left, hit.y - event.clientY + bounds.top);
    if (local < distance) { best = hit; distance = local; }
  }
  return best;
}

function updateList() {
  const displayed = visible().sort((a,b) => Number(!a.projected) - Number(!b.projected) || a.x.mid - b.x.mid);
  const signature = [toggle.checked, ...displayed.map((p) => p.id)].join(" ");
  if (lastSignature === signature) { draw(); return; }
  lastSignature = signature;
  const list = $("point-list");
  const focused = document.activeElement?.dataset.point;
  list.replaceChildren();
  for (const p of displayed) {
    const button = node("button", undefined, "point-button");
    button.type = "button";
    button.dataset.point = p.id;
    button.append(node("span", p.reference || p.id.slice(0, 8), "point-label"),
      node("span", compact.format(p.x.mid) + " / " + compact.format(p.y.mid), "point-values"));
    button.addEventListener("click", () => selectPoint(p.id));
    list.append(button);
  }
  if (displayed.length) {
    selectPoint(displayed.find((p) => p.id === selected)?.id || displayed[0].id);
    [...list.children].find((button) => button.dataset.point === focused)?.focus();
  } else {
    $("selection").replaceChildren(node("p", "No search point on the current projection."));
    draw();
  }
}

function render(data) {
  const work = data.progress;
  if (scoped) {
    $("job-title").textContent = `Job ${data.job.slice(0, 12)}`;
    $("job-subtitle").textContent = work.search_mode ? work.search_mode + " search" : "Arithmetic search";
    $("arithmetic-projection").hidden = !data.points.length;
  }
  $("work").textContent = number.format(work.cursor) + " / " + number.format(work.total);
  $("progress").max = work.total;
  $("progress").value = work.cursor;
  $("verified").textContent = number.format(work.unique);
  $("frontier-count").textContent = number.format(data.search_frontier);
  $("worker-state").textContent = data.worker.label;
  $("worker-state").dataset.state = data.worker.state;
  const captured = data.captured_at ? new Date(data.captured_at) : new Date();
  $("updated").textContent = "Snapshot " + captured.toLocaleTimeString([], {hour: "2-digit", minute: "2-digit", second: "2-digit"});
  $("job").textContent = "Job " + data.job.slice(0, 12);
  const notice = $('notice');
  const reason = (typeof work.detail === 'string' ? work.detail : work.detail?.message) ||
    (data.projection_catching_up ? "Catching up on stored certificates. The chart will fill in as it refreshes." : null);
  notice.textContent = reason || '';
  notice.hidden = !reason;
  const resources = work.resources;
  const timestamp = value => value == null ? null : new Date(Math.floor(value / 1000000)).toLocaleString();
  $("operations").hidden = !resources && !work.suggested_resume_command;
  $("resources").replaceChildren();
  if (resources) {
    const batch = resources.configured_batch_size == null ? null :
      resources.effective_batch_size + " effective / " + resources.configured_batch_size + " configured";
    for (const [label, value] of [
      ["Status", work.status?.replaceAll("_", " ")],
      ["Coordinator PID and host", work.coordinator_pid && work.coordinator_pid + " · " + work.coordinator_host],
      ["Coordinator run", work.coordinator_run_id],
      ["Coordinator process start token", work.coordinator_started_at],
      ["Heartbeat age (seconds)", work.heartbeat_age_seconds],
      ["Last heartbeat", timestamp(work.last_heartbeat_at)],
      ["Last commit", timestamp(work.last_committed_at)],
      ["Committed units per second", work.processing_rate?.committed_units_per_second],
      ["Rolling units per second", work.processing_rate?.rolling_units_per_second],
      ["Stop reason", work.stop_reason?.replaceAll("_", " ")],
      ["Current work unit rank", work.sub_offset ? work.sub_offset_exact : null],
      ["Workers", resources.workers], ["Batch size", batch],
      ["Batch reductions", resources.adaptive_recovery_count], ["Subdivision commits", resources.subdivision_count],
      ["Total memory (bytes)", resources.total_memory_bytes], ["Per-process memory (bytes)", resources.per_process_memory_bytes],
      ["Per-unit certificate allowance (bytes)", resources.certificate_output_unit_bytes],
      ["Database and sidecars (bytes)", resources.database_bytes],
      ["Main database (bytes)", resources.database_files_bytes?.main],
      ["WAL (bytes)", resources.database_files_bytes?.wal], ["SHM (bytes)", resources.database_files_bytes?.shm],
      ["Disk budget (bytes)", resources.disk_budget_bytes], ["Disk headroom (bytes)", resources.disk_headroom_bytes],
      ["Candidate evaluation limits", JSON.stringify(resources.candidate_evaluation_limits)]
    ]) {
      if (value == null) continue;
      const term = document.createElement("dt"), description = document.createElement("dd");
      term.textContent = label;
      description.textContent = typeof value === "number" ? number.format(value) : value;
      $("resources").append(term, description);
    }
  }
  $("resume-command").textContent = work.suggested_resume_command || "";
  $("resume-command").hidden = !work.suggested_resume_command;
  const failures = work.incomplete_evaluations || [];
  const legacyFailures = work.legacy_deferred_evaluations || [];
  $("incomplete").hidden = failures.length + legacyFailures.length === 0;
  const receiptCount = failures.length + legacyFailures.length;
  const receiptLabel = work.incomplete_evaluations_truncated ? `${work.incomplete_count}, showing first ${receiptCount}` : receiptCount;
  $("incomplete-summary").textContent = `Unresolved candidate evaluations (${receiptLabel})`;
  $("incomplete-entries").replaceChildren(...[...failures, ...legacyFailures].map(row => {
    const item = document.createElement("li");
    const rank = row.sub_rank == null ? "" : `, rank ${row.sub_rank}`;
    const identity = row.input_exact ? ` ${row.adapter} ${row.input_exact}` : "";
    const resources = row.required_resource_exact ? ` ${row.required_resource_exact}` : "";
    item.textContent = `Work unit ${row.work_unit_index}${rank}. ${row.failure_reason}.${identity}${resources}`;
    return item;
  }));
  $("objective-analysis").hidden = !data.has_live_analysis;
  $("analysis-link").href = api + "/analysis";
  renderProof(data.proof_accessibility_frontier || [], data.proof_accessibility_frontier_counts || {});
  points = data.points;
  for (const point of points) {
    for (const axis of [point.x, point.y]) {
      for (const key of ["lo", "mid", "hi"]) axis[key] = chartNumber(axis[key]);
    }
  }
  segments = data.segments;
  updateList();
}

function renderProof(rows, counts) {
  $("proof-frontier").hidden = !rows.length;
  const signature = JSON.stringify([rows, counts]);
  if (signature === proofSignature) return;
  proofSignature = signature;
  const state = new Set([...$("proof-entries").querySelectorAll("details[open]")].map(item => item.dataset.key));
  $("proof-entries").replaceChildren(...rows.map(row => {
    const item = node("details");
    item.dataset.key = row.objective + ":" + row.candidate;
    item.open = state.has(item.dataset.key);
    const title = row.objective.replaceAll("_", " ");
    item.append(node("summary", `${title} · ${row.candidate.slice(0, 12)} · ${row.scope.evidence}`));
    const facts = node("dl");
    for (const [label, value] of [
      ["Scope", JSON.stringify(row.scope)],
      ["Verified conditions", Object.keys(row.hypothesis_vector).filter(key => row.hypothesis_vector[key] === "verified").join(", ")],
      ["Missing conditions", row.missing_conditions.join(", ")],
      ["Arithmetic obligations", row.arithmetic_obligations.join("; ")],
      ["Supported conclusions", row.supported_conclusions.join("; ")],
      ["Equivalent candidates", row.equivalent_candidates],
    ]) {
      if (value) facts.append(node("dt", label), node("dd", value));
    }
    const certificate = node("a", "Download exact certificate");
    certificate.href = api + "/certificate/" + row.candidate;
    item.append(facts, certificate);
    return item;
  }));
  for (const [objective, count] of Object.entries(counts)) {
    if (count.omitted) {
      $("proof-entries").append(node("p", `${objective.replaceAll("_", " ")} · ${count.omitted} additional entries`));
    }
  }
}

function renderMonitor(data) {
  const list = $("database-list");
  const active = document.activeElement?.getAttribute("href");
  list.replaceChildren();
  if (!data.databases.length) list.append(node("p", "No database files found."));
  for (const database of data.databases) {
    const section = node("section", undefined, "monitor-database");
    const heading = node("h2", database.name);
    heading.title = database.path;
    section.append(heading);
    if (database.error) section.append(node("p", database.error));
    else if (!database.jobs.length) section.append(node("p", "No submitted jobs."));
    for (const job of database.jobs) {
      const row = node("div", undefined, "monitor-job");
      const resources = job.resources || {};
      const href = `/?db=${database.id}&job=${job.id}`;
      const link = node("a", `Job ${job.id.slice(0, 12)}`);
      link.href = href;
      const status = node("span", job.status.replaceAll("_", " "));
      status.dataset.state = job.status;
      const progress = node("progress");
      progress.max = job.total;
      progress.value = job.cursor;
      progress.setAttribute("aria-label", "Completed work units");
      const work = node("span", `${number.format(job.cursor)} / ${number.format(job.total)} units`, "monitor-work");
      work.append(progress);
      const rate = job.processing_rate.rolling_units_per_second;
      const budget = (bytes) => bytes == null ? "unrecorded" : `${lens.format(bytes / 1048576)} MiB`;
      row.append(link, status, work, node("span", `${rate} units/s`, "monitor-rate"),
        node("span", `${job.incomplete_count} unresolved`), node("span",
          `Memory ${budget(resources.total_memory_bytes)} · Disk ${budget(resources.disk_budget_bytes)}`));
      section.append(row);
    }
    list.append(section);
  }
  if (active) [...list.querySelectorAll("a")].find(link => link.getAttribute("href") === active)?.focus({preventScroll: true});
}

async function refreshMonitor(data) {
  try {
    if (!data) {
      const response = await fetch("/api/databases", {cache: "no-store"});
      if (!response.ok) throw new Error("HTTP " + response.status);
      data = await response.json();
    }
    renderMonitor(data);
    $("monitor-notice").textContent = "";
  } catch {
    $("monitor-notice").textContent = "The database list could not refresh.";
  } finally {
    window.setTimeout(refreshMonitor, 5000);
  }
}

async function refresh() {
  try {
    const reply = await fetch(api + "/frontier", { cache: "no-store" });
    if (!reply.ok) throw new Error("HTTP " + reply.status);
    render(await reply.json());
  } catch {
    const notice = $("notice");
    notice.textContent = "The dashboard could not refresh. Check the SSH tunnel or wait for the next update.";
    notice.hidden = false;
  } finally {
    window.setTimeout(refresh, 5000);
  }
}

toggle.addEventListener("change", updateList);
chart.addEventListener("pointermove", (event) => {
  const hit = nearest(event);
  chart.style.cursor = hit ? "pointer" : "default";
  const point = points.find((p) => p.id === hit?.id);
  chart.title = point ? (point.reference || point.id.slice(0, 8)) + " · " +
    compact.format(point.x.mid) + " nats/bit, " + compact.format(point.y.mid) + " depth/bit" : "";
});
chart.addEventListener("click", (event) => {
  const hit = nearest(event);
  if (hit) selectPoint(hit.id);
});
new ResizeObserver(draw).observe(chart);
async function start() {
  if (globalThis.frontierSnapshot) {
    render(globalThis.frontierSnapshot);
  } else if (scoped) {
    $("monitor-back").hidden = false;
    refresh();
  } else {
    const reply = await fetch("/api/databases", {cache: "no-store"}).catch(() => null);
    if (reply?.ok) {
      $("job-detail").hidden = true;
      $("monitor").hidden = false;
      document.title = "Arithmetic engine monitor";
      refreshMonitor(await reply.json());
    } else {
      refresh();
    }
  }
}
start();
