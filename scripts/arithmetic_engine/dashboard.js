import * as api from "./explorer/api.js";
import {address, change, route as parseRoute, sections, shared} from "./explorer/router.js";
import {announce, banner, button, link, node} from "./explorer/format.js";
import {
  cardView, certificateView, frontiersView, introductions, jobsView, jobView, legacyView,
  overviewView, problemsView, queueView,
} from "./explorer/views.js";

const main = document.getElementById("main");
const workspace = document.getElementById("workspace");
const connection = document.getElementById("connection");
const modeChip = document.getElementById("mode");
const drawer = document.getElementById("drawer");
const sheet = document.getElementById("sheet");
const help = document.getElementById("help-dialog");
const theme = document.getElementById("theme");
const narrow = matchMedia("(max-width: 959px)");
const headers = [...document.querySelectorAll("#sections a")];

let service, canReadQueue = false;
let current, activeRequest, activeDrawer, latest, lastKey, pendingDrawer, returnFocus, drawerInitialHash, live;
let timer, countdownTimer, countdown, retries = 0, timestamp, stale, errorStrip, closingSheet = false;
const scroll = new Map();
const skips = ["open", "width", "lcursor", "lsnapshot", "word", "frequency"];

theme.value = document.documentElement.dataset.theme ?? "auto";
theme.addEventListener("change", () => {
  const value = theme.value;
  if (value === "auto") delete document.documentElement.dataset.theme;
  else document.documentElement.dataset.theme = value;
  try { localStorage.setItem("explorer-theme", value); } catch { /* Theme still applies in this tab. */ }
});
document.getElementById("help").addEventListener("click", async () => {
  help.showModal();
  if (help.querySelector("details") || globalThis.frontierSnapshot) return;
  try {
    const {terms} = await api.glossary();
    const chosen = new Set(["pareto-frontier", "usable-observation-window", "discrepancy", "exact-normality-order",
      "normality-through-order-k", "finite-digit-statistics", "proof-accessibility-frontier", "finite-certificate"]);
    const definitions = terms.filter(term => chosen.has(term.slug)).map(term => node("details", [
      node("summary", term.term), node("p", term.short), term.distinction ? node("p", term.distinction) : null,
    ]));
    if (definitions.length && !help.querySelector("details")) help.querySelector("form").before(...definitions);
  } catch {
    announce("Glossary definitions are temporarily unavailable.");
  }
});
document.getElementById("skip").addEventListener("click", event => { event.preventDefault(); main.focus(); });
window.addEventListener("hashchange", navigate);
window.addEventListener("keydown", event => {
  if (event.key === "Escape" && !drawer.hidden && !help.open) closeDrawer();
});
narrow.addEventListener("change", () => { if (pendingDrawer) placeDrawer(pendingDrawer, false); });
sheet.addEventListener("cancel", event => { event.preventDefault(); closeDrawer(); });
sheet.addEventListener("close", () => { if (!closingSheet && pendingDrawer && narrow.matches) closeDrawer(); });
document.addEventListener("visibilitychange", () => {
  stopTimers();
  if (document.visibilityState === "visible" && live) refresh();
  if (document.hidden && activeRequest?.polling) activeRequest.controller.abort();
});
history.scrollRestoration = "manual";

function rootKey(route) {
  const params = new URLSearchParams(route.params);
  if (!route.tail.length || !["certificates", "laws"].includes(route.section)) {
    skips.forEach(key => params.delete(key));
  }
  return address(route.section, route.tail, params);
}

function loading(label = "Loading records…") {
  return node("div", [node("p", label), node("div", null, {class: "loading-row"}),
    node("div", null, {class: "loading-row"})], {"aria-busy": "true"});
}

function shell(route, preserveFocus) {
  const title = route ? sections.get(route.section) : "Unknown address";
  document.title = title + " · Arithmetic Research Explorer";
  for (const anchor of headers) {
    const selected = route && anchor.dataset.section === route.section;
    anchor.href = shared(route, anchor.dataset.section);
    if (selected) {
      anchor.setAttribute("aria-current", "page");
      if (narrow.matches) anchor.scrollIntoView({block: "nearest", inline: "nearest"});
    } else anchor.removeAttribute("aria-current");
  }
  const heading = node("h1", title, {tabindex: "-1"});
  errorStrip = node("div");
  main.replaceChildren(heading, route ? node("p", introductions[route.section], {class: "intro"}) : node("p",
    "Check the address or return to Overview."), errorStrip, node("div", null, {id: "content"}));
  if (!preserveFocus) heading.focus({preventScroll: true});
}

function content(value) {
  const children = Array.isArray(value) ? value.flat(Infinity) : [value];
  document.getElementById("content").replaceChildren(...children.filter(item => item != null));
}

function errorBox(error, retry) {
  const message = error instanceof api.RequestError ? error.message : "The Explorer could not load this view.";
  return banner([node("p", message), button("Retry now", retry)], "error");
}

function serviceMode(signal) {
  if (service) return Promise.resolve(service);
  if (globalThis.frontierSnapshot) return Promise.resolve({mode: "single-job", published: true});
  return api.mode(signal);
}

async function load(route, signal) {
  if (service.mode === "single-job") {
    if (route.section === "jobs" && route.tail[0] === "single") {
      return {render: legacyView(await api.legacy(route, signal), service.published)};
    }
    return {render: [banner([node("p", "This server was started for one job."),
      link("Open the job view", address("jobs", ["single"]))])]};
  }
  switch (route.section) {
    case "overview": {
      const [data, proof] = await Promise.all([api.overview(signal),
        api.proof(signal).catch(error => { if (error.name === "AbortError") throw error; return null; })]);
      return {data, proof, view: "overview", running: data.jobs.some(row => row.status === "running"), poll: true};
    }
    case "jobs": {
      if (route.tail[0] === "new" || route.tail[0] === "requests") {
        const data = canReadQueue ? await api.requests(signal) : null;
        return {render: queueView(route, data, canReadQueue)};
      }
      if (route.tail.length === 2) {
        try {
          const data = await api.job(route, signal);
          return {data, view: "job", running: data.job.status === "running", poll: data.job.status === "running"};
        } catch (error) {
          if (error.status !== 404) throw error;
          return {render: legacyView(await api.legacy(route, signal), false)};
        }
      }
      const data = await api.jobs(route, signal);
      return {data, view: "jobs", running: data.page.rows.some(row => row.status === "running"), poll: !route.params.has("cursor")};
    }
    case "certificates": case "laws":
      if (route.tail.length) {
        const {card, law} = await getCard(route.tail[0], route, signal);
        return {render: [node("h2", "Research Certificate Card"), ...cardView(route, card, law, signal)]};
      }
      return {render: certificateView(route, await api.certificates(route, signal))};
    case "frontiers": return {render: frontiersView(route, await api.frontiers(route, signal))};
    case "problems": return {render: problemsView(route, await api.problems(signal))};
    default: return {render: []};
  }
}

function draw(route, result) {
  if (result.view === "overview") return overviewView(route, result);
  if (result.view === "jobs") return jobsView(route, result.data, canReadQueue);
  if (result.view === "job") return jobView(route, result.data);
  return result.render;
}

function setConnection(label, tone = "") {
  connection.textContent = label;
  connection.className = "badge " + tone;
}

function showStale(result, error) {
  const delay = api.retryDelay(error?.retryAfter, retries);
  const label = timestamp ? "Stale · captured " + timestamp : "Partial connection";
  const affected = result?.data?.sources?.filter(source => source.status !== "available") ?? [];
  stale = true;
  setConnection(label, "warning");
  countdown = node("span", null, {role: "timer", "aria-live": "off"});
  errorStrip.replaceChildren(banner([node("p", [label +
    (affected.length ? " · " + affected.map(row => row.name + " (" + row.status + ")").join(", ") : ""),
    " · ", countdown]), button("Retry now", refresh)], "warning"));
  retries++;
  schedule(delay);
  const deadline = performance.now() + delay;
  const tick = () => {
    const remaining = Math.max(0, deadline - performance.now());
    countdown.textContent = remaining ? "Retrying in " + Math.ceil(remaining / 1000) + " s." : "Retrying…";
    if (remaining > 0 && !document.hidden) countdownTimer = setTimeout(tick, remaining % 1000 || 1000);
  };
  tick();
}

function stopTimers() {
  clearTimeout(timer);
  clearTimeout(countdownTimer);
}

function schedule(delay) {
  stopTimers();
  if (live && !document.hidden) timer = setTimeout(refresh, delay);
}

async function refresh() {
  if (!current || document.hidden || activeRequest) return;
  stopTimers();
  if (countdown) countdown.textContent = "Retrying…";
  const request = {controller: new AbortController(), polling: true};
  activeRequest = request;
  const target = current;
  try {
    await connect(request.controller.signal);
    if (request.controller.signal.aborted) return;
    const result = await load(target, request.controller.signal);
    if (request.controller.signal.aborted || rootKey(target) !== lastKey) return;
    const affected = result.data?.sources?.some(source => source.status !== "available");
    if (affected) {
      if (!latest) {
        latest = result;
        content(draw(target, result));
      } else if (result.view === "overview" && !document.activeElement?.closest("#content")) {
        const inaccessible = new Set(result.data.sources.filter(source => source.status !== "available").map(source => source.id));
        content(overviewView(target, {...result, retained: {
          latest: latest.data.latest.filter(row => inaccessible.has(row.database)),
          jobs: latest.data.jobs.filter(row => inaccessible.has(row.database)),
        }}));
      }
      showStale(result);
      return;
    }
    const hasFocus = document.activeElement?.closest("#content");
    if ((!hasFocus || stale) && (!latest || result.data?.snapshot !== latest.data?.snapshot || stale)) {
      content(draw(target, result));
      latest = result;
    }
    if (stale) announce("Reconnected");
    stale = false;
    retries = 0;
    errorStrip.replaceChildren();
    countdown = null;
    timestamp = new Date().toLocaleTimeString();
    setConnection("Live");
    live = result.poll;
    schedule(result.running ? 5000 : 15000);
  } catch (error) {
    if (error.name !== "AbortError") showStale(null, error);
  } finally {
    if (activeRequest === request) activeRequest = null;
  }
}

async function connect(signal) {
  if (service) return;
  const [detected, health] = await Promise.all([serviceMode(signal),
    globalThis.frontierSnapshot ? null : api.health(signal).catch(error => {
      if (error.name === "AbortError") throw error;
      return null;
    })]);
  if (signal.aborted) return;
  service = detected;
  canReadQueue = Boolean(health?.requests_enabled);
  modeChip.textContent = canReadQueue ? "Local request queue enabled" : "Read-only";
}

async function navigate() {
  const next = parseRoute(location.hash, location.search);
  if (next?.legacy) {
    location.replace(location.pathname + address("jobs", next.tail));
    return;
  }
  const key = next ? rootKey(next) : null;
  const previous = current;
  if (key != null && key === lastKey) {
    current = next;
    updateDrawer();
    return;
  }
  stopTimers();
  countdown = null;
  activeRequest?.controller.abort();
  activeDrawer?.abort();
  hideDrawer(false);
  if (lastKey) {
    scroll.set(lastKey, scrollY);
    if (scroll.size > 80) scroll.delete(scroll.keys().next().value);
  }
  current = next;
  lastKey = key;
  live = false;
  latest = null;
  retries = 0;
  timestamp = null;
  stale = false;
  shell(next, false);
  if (!next) {
    activeRequest = null;
    content(link("Return to Overview", address("overview")));
    return;
  }
  content(loading());
  const controller = new AbortController();
  const request = {controller, polling: false};
  activeRequest = request;
  const signal = controller.signal;
  try {
    await connect(signal);
    if (signal.aborted) return;
    if (service.mode === "single-job" && !location.hash) {
      location.replace(location.pathname + address("jobs", ["single"]));
      return;
    }
    const result = await load(next, signal);
    if (signal.aborted) return;
    latest = result;
    content(draw(next, result));
    const saved = scroll.get(key);
    if (saved != null) window.scrollTo(0, saved);
    else if (previous) window.scrollTo(0, 0);
    timestamp = new Date().toLocaleTimeString();
    setConnection(service.published ? "Published snapshot" : "Live");
    live = result.poll;
    if (live && result.data?.sources?.some(source => source.status !== "available")) showStale(result);
    else schedule(result.running ? 5000 : 15000);
    updateDrawer();
  } catch (error) {
    if (error.name !== "AbortError") {
      content(errorBox(error, () => { lastKey = null; navigate(); }));
      setConnection("Unavailable", "warning");
      if (next.section === "overview" || next.section === "jobs") {
        live = true;
        showStale(null, error);
      }
    }
  } finally {
    if (activeRequest === request) activeRequest = null;
  }
}

async function getCard(id, route, signal) {
  const database = ["certificates", "laws"].includes(route.section) && route.tail.length ? route.params.get("db") : null;
  const card = await api.card(id, signal, database);
  let law = null;
  if (card.laws?.length) {
    const params = new URLSearchParams(route.params);
    params.set("width", params.get("width") ?? card.laws[0]);
    for (const key of ["cursor", "snapshot"]) {
      if (params.has("l" + key)) params.set(key, params.get("l" + key));
      else params.delete(key);
    }
    params.set("limit", "200");
    try {
      law = await api.law(card.catalogue_id, {...route, params}, signal);
    } catch (error) {
      if (error.name === "AbortError") throw error;
      law = {error: error.message};
    }
  }
  return {card, law};
}

function placeDrawer(body, focus = true) {
  pendingDrawer = body;
  if (narrow.matches) {
    drawer.hidden = true;
    drawer.replaceChildren();
    sheet.replaceChildren(body);
    if (!sheet.open) sheet.showModal();
    workspace.inert = true;
  } else {
    workspace.inert = false;
    drawer.replaceChildren(body);
    drawer.hidden = false;
    if (sheet.open) {
      closingSheet = true;
      sheet.close();
      closingSheet = false;
    }
  }
  if (focus) body.querySelector("h2")?.focus({preventScroll: true});
}

function hideDrawer(restore) {
  if (!pendingDrawer) return;
  drawer.hidden = true;
  drawer.replaceChildren();
  pendingDrawer = null;
  workspace.inert = false;
  if (sheet.open) sheet.close();
  sheet.replaceChildren();
  if (restore) {
    if (returnFocus?.isConnected) returnFocus.focus({preventScroll: true});
    else main.querySelector("h1")?.focus({preventScroll: true});
  }
  returnFocus = null;
  drawerInitialHash = null;
}

function closeDrawer() {
  if (!current?.params.has("open")) return;
  if (drawerInitialHash === location.hash && history.length > 1) history.back();
  else location.replace(change(current, {open: null, cursor: current.params.get("cursor"),
    snapshot: current.params.get("snapshot"), width: null, word: null, lcursor: null, lsnapshot: null, frequency: null}));
}

function updateDrawer() {
  activeDrawer?.abort();
  if (!current?.params.has("open")) {
    hideDrawer(true);
    return;
  }
  const target = current;
  const id = target.params.get("open");
  const controller = new AbortController();
  activeDrawer = controller;
  if (!pendingDrawer) {
    const focused = document.activeElement;
    if (focused?.closest("#content")) {
      returnFocus = focused;
      drawerInitialHash = location.hash;
    }
  }
  const container = node("div", [
    node("div", [node("h2", "Research Certificate Card", {tabindex: "-1"}),
      button("Close", closeDrawer, {"aria-label": "Close certificate detail"})], {class: "drawer-top"}),
    node("div", loading("Loading certificate…")),
  ]);
  placeDrawer(container);
  const response = container.lastElementChild;
  getCard(id, target, controller.signal).then(({card, law}) => {
    if (!controller.signal.aborted) response.replaceChildren(...cardView(target, card, law, controller.signal).flat(Infinity).filter(Boolean));
  }).catch(error => {
    if (error.name !== "AbortError") response.replaceChildren(errorBox(error, updateDrawer));
  });
}

for (const anchor of headers) anchor.dataset.section = anchor.getAttribute("href").slice(2);
navigate();
