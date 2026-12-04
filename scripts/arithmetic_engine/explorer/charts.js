import {svg} from "./svg.js";
import {plotNumber} from "./exact.js";
import {badge, button, disclosure, enclosure, evidence, exact, node, saveFile, scope, table} from "./format.js";

let tooltipNumber = 0;
const line = (x1, y1, x2, y2, style = "axis") => svg("line", {x1, y1, x2, y2, class: style});
const text = (x, y, value, anchor = "start") => svg("text", {x, y, "text-anchor": anchor}, String(value));
const rect = (x, y, width, height, style = "series") => svg("rect", {x, y, width, height, class: style});
const clipped = (value, limit) => {
  const label = String(value);
  return label.length > limit ? label.slice(0, limit - 1) + "…" : label;
};
const missingMarks = " Rows without a numeric position have no plot mark. See the data table for exact values.";

function csvValue(value) {
  const raw = (Array.isArray(value) ? value.join(" / ") : String(value ?? ""));
  const safe = /^[=\-+@\t\r\n]/.test(raw) && !/^-?\d+(?:[/.]\d+)?$/.test(raw) ? "'" + raw : raw;
  return '"' + safe.replaceAll('"', '""') + '"';
}

function frame(plot, title, columns, rows, raw, note) {
  const filename = title.toLowerCase().replaceAll(/[^a-z0-9]+/g, "-").slice(0, 80);
  return node("figure", [
    node("figcaption", title),
    node("div", plot, {class: "chart-scroll"}),
    note ? node("p", note, {class: "chart-note"}) : null,
    disclosure("Show data table", table(title + " data", columns, rows)),
    node("div", [
      button("Download SVG", () => {
        const copy = plot.cloneNode(true);
        const originals = plot.querySelectorAll("*");
        copy.querySelectorAll("*").forEach((element, index) => {
          const style = getComputedStyle(originals[index]);
          for (const key of ["fill", "stroke", "stroke-width", "stroke-dasharray"]) {
            const value = style.getPropertyValue(key);
            if (/^(?:rgb[a]?\([\d.,%/ ]+\)|none|\d+(?:\.\d+)?px(?:, \d+(?:\.\d+)?px)*)$/.test(value)) {
              element.setAttribute(key, value);
            }
          }
        });
        saveFile(new Blob([new XMLSerializer().serializeToString(copy)], {type: "image/svg+xml"}), filename + ".svg");
      }),
      button("Download CSV", () => {
        const csv = [columns, ...raw].map(row => row.map(csvValue).join(",")).join("\r\n");
        saveFile(new Blob([csv], {type: "text/csv"}), filename + ".csv");
      }),
    ], {class: "actions"}),
  ], {class: "chart"});
}

function interactive(plot, marks, figure) {
  if (!marks.length) return;
  const tip = node("div", null, {role: "tooltip", id: "plot-detail-" + ++tooltipNumber});
  tip.hidden = true;
  figure.insertBefore(tip, figure.querySelector("details"));
  let active = 0;
  function move(index) {
    marks[active].node.setAttribute("tabindex", "-1");
    active = index;
    marks[active].node.setAttribute("tabindex", "0");
  }
  marks.forEach(({node: mark, label, details, action}, index) => {
    mark.setAttribute("role", action ? "button" : "img");
    mark.setAttribute("tabindex", index === 0 ? "0" : "-1");
    mark.setAttribute("aria-label", label);
    mark.setAttribute("aria-describedby", tip.id);
    const show = () => {
      tip.replaceChildren(details ?? document.createTextNode(label));
      tip.hidden = false;
    };
    mark.addEventListener("focus", () => { move(index); show(); });
    mark.addEventListener("blur", () => { tip.hidden = true; });
    mark.addEventListener("pointerenter", show);
    mark.addEventListener("pointerleave", () => { if (document.activeElement !== mark) tip.hidden = true; });
    mark.addEventListener("click", () => action?.());
    mark.addEventListener("keydown", event => {
      switch (event.key) {
        case "ArrowRight": case "ArrowDown": move((index + 1) % marks.length); break;
        case "ArrowLeft": case "ArrowUp": move((index + marks.length - 1) % marks.length); break;
        case "Home": move(0); break;
        case "End": move(marks.length - 1); break;
        case "Enter": case " ": action?.(); break;
        case "Escape": tip.hidden = true; return;
        default: return;
      }
      event.preventDefault();
      marks[active].node.focus();
    });
  });
  plot.addEventListener("keydown", event => { if (event.key === "Escape") tip.hidden = true; });
}

export function bars(title, entries, {note, reference, valueLabel = "Count"} = {}) {
  const displayed = entries.slice(0, 24);
  const points = displayed.map(row => plotNumber(row.value));
  const numeric = points.filter(value => value !== null);
  const referencePoint = plotNumber(reference);
  const min = Math.min(0, ...numeric, referencePoint ?? 0);
  const max = Math.max(0, ...numeric, referencePoint ?? 0);
  const x = value => 148 + (value - min) / (max - min || 1) * 335;
  const height = displayed.length * 30 + 22;
  const chart = svg("svg", {viewBox: "0 0 610 " + height, role: "group", "aria-label": title}, [
    svg("title", {}, title), line(x(0), 5, x(0), height - 10),
  ]);
  const marks = displayed.map((entry, index) => {
    const y = index * 30 + 8;
    const end = points[index] === null ? null : x(points[index]);
    const group = svg("g", {class: entry.action ? "plot-mark" : "plot-value"}, [
      text(4, y + 15, clipped(entry.label, 21)),
      end === null ? [] : rect(Math.min(x(0), end), y, Math.max(1, Math.abs(end - x(0))), 19),
      text(497, y + 15, end === null ? "See data table" : clipped(entry.value, 15)),
    ]);
    chart.append(group);
    return {node: group, label: entry.label + " · " + entry.value, action: entry.action};
  });
  if (referencePoint !== null) chart.append(line(x(referencePoint), 5, x(referencePoint), height - 10, "ref-line"));
  const rows = entries.map(row => [row.href ? row.href : row.label, exact(row.value)]);
  const more = entries.length > displayed.length ? " Showing " + displayed.length + " of " + entries.length + " marks." : "";
  const figure = frame(chart, title, ["Group", valueLabel], rows, entries.map(row => [row.label, row.value]),
    (note ?? "") + (reference == null ? "" : " Uniform reference " + reference + ".") + more +
    (numeric.length === points.length ? "" : missingMarks));
  interactive(chart, marks, figure);
  return figure;
}

export function requirements(title, entries, note) {
  const height = entries.length * 41 + 12;
  const chart = svg("svg", {viewBox: "0 0 610 " + height, role: "group", "aria-label": title}, svg("title", {}, title));
  entries.forEach(([label, status], index) => {
    const y = index * 41 + 6;
    chart.append(rect(3, y, 250, 33, "series-open"), text(12, y + 21, clipped(label, 32)),
      line(255, y + 16, 301, y + 16), rect(302, y, 302, 33, "series-open"),
      text(311, y + 21, clipped(status, 42)));
  });
  return frame(chart, title, ["Condition", "Recorded state"], entries.map(([label, status]) => [label, status]), entries, note);
}

export function wordGrid(title, law, deviation) {
  const field = deviation ? "deviation" : "frequency";
  const words = law.page.rows;
  if (!law.grid || law.width === 1 || law.page.total !== words.length) {
    return bars(title, words.map(row => ({label: row.word, value: row[field]})),
      {reference: deviation ? "0" : law.reference, valueLabel: deviation ? "Exact deviation" : "Exact frequency"});
  }
  const box = 40;
  const columns = law.radix;
  const height = Math.ceil(words.length / columns) * box;
  const chart = svg("svg", {viewBox: "0 0 " + columns * box + " " + height, role: "group", "aria-label": title},
    svg("title", {}, title));
  words.forEach((row, i) => {
    const x = i % columns * box, y = Math.floor(i / columns) * box;
    chart.append(rect(x + 1, y + 1, box - 3, box - 3, "series-open"),
      text(x + box / 2, y + 17, row.word, "middle"), text(x + box / 2, y + 32, row.uniform ? "=" : "≠", "middle"));
  });
  return frame(chart, title, ["Word", "Exact frequency", "Exact deviation", "Uniform reference"],
    words.map(row => [row.word, exact(row.frequency), exact(row.deviation), row.uniform ? "Equal" : "Different"]),
    words.map(row => [row.word, row.frequency, row.deviation, row.uniform ? "Equal" : "Different"]),
    "= matches the uniform frequency. ≠ differs from the uniform frequency.");
}

const boundsLabel = bounds => bounds?.map(value => value ?? "open").join(" to ");
function plotBounds(bounds) {
  return bounds?.map(plotNumber) ?? [null, null];
}

export function discrepancy(lanes) {
  return lanes.map(({title, rows, note}) => {
    const chart = svg("svg", {viewBox: "0 0 610 " + (35 + rows.length * 35), role: "group", "aria-label": title}, [
      svg("title", {}, title), line(90, 21, 595, 21), text(90, 16, "0", "middle"), text(595, 16, "1", "middle"),
    ]);
    const x = value => 90 + value * 505;
    let missing = false;
    rows.forEach((row, i) => {
      const y = 36 + i * 35;
      const [lo, hi] = row.bounds;
      const [lower, upper] = plotBounds(row.bounds);
      chart.append(text(4, y + 4, clipped(row.label, 10)));
      if ((lo != null && lower === null) || (hi != null && upper === null) || (lower === null && upper === null)) {
        missing = true;
        chart.append(text(90, y + 4, "See data table"));
        return;
      }
      if (lower !== null && upper !== null && lower !== upper) chart.append(line(x(lower), y, x(upper), y, "plot-line"));
      chart.append(svg("circle", {cx: x(lower ?? upper), cy: y, r: 4, class: "series"}));
    });
    return frame(chart, title, ["Record", "Exact discrepancy"], rows.map(row => [row.label, enclosure(row.bounds)]),
      rows.map(row => [row.label, row.bounds]), (note ?? "") + (missing ? missingMarks : ""));
  });
}

export function compatiblePoints(panel) {
  // A bad or incomplete row must never silently cross a compatibility boundary.
  return panel.points.every(point => point.passport_id === panel.id) ? panel.points : [];
}

export function frontier(panel, title, action, rowLink, boxes = false) {
  const points = compatiblePoints(panel);
  const marks = [];
  const reference = panel.reference;
  const xValues = [...points.flatMap(p => plotBounds(p.x)), ...plotBounds(reference?.bounds)].filter(v => v !== null);
  const yValues = points.flatMap(p => plotBounds(p.y)).filter(v => v !== null);
  const xMin = Math.min(0, ...xValues), xMax = Math.max(0, ...xValues);
  const yMin = Math.min(0, ...yValues), yMax = Math.max(0, ...yValues);
  const x = n => 55 + (n - xMin) / (xMax - xMin || 1) * 516;
  const y = n => 259 - (n - yMin) / (yMax - yMin || 1) * 228;
  const chart = svg("svg", {viewBox: "0 0 610 310", role: "group", "aria-label": title,
    "data-passport-id": panel.id}, [svg("title", {}, title), line(55, 259, 571, 259)]);
  const tick = value => Number(value.toPrecision(4)).toString();
  for (let i = 0; i <= 4; i++) {
    const value = xMin + i * (xMax - xMin || 1) / 4;
    chart.append(line(x(value), 259, x(value), 265), text(x(value), 282, tick(value), "middle"));
  }
  if (panel.passport.y) {
    chart.append(line(55, 259, 55, 31));
    for (let i = 0; i <= 4; i++) {
      const value = yMin + i * (yMax - yMin || 1) / 4;
      chart.append(line(49, y(value), 55, y(value)), text(45, y(value) + 5, tick(value), "end"));
    }
  }
  if (reference) {
    const [lower, upper] = plotBounds(reference.bounds);
    if (lower !== null && upper !== null) chart.append(rect(x(lower), 31, Math.max(1, x(upper) - x(lower)), 228, "ref-band"));
  }
  if (panel.kind === "precision") {
    const max = Math.min(xMax, yMax), min = Math.max(xMin, yMin);
    chart.append(line(x(min), y(min), x(max), y(max), "ref-line"));
  }
  const centers = new Map();
  const xOrder = [];
  for (const [i, point] of points.entries()) {
    const [xl, xh] = plotBounds(point.x);
    const [yl, yh] = plotBounds(point.y);
    if (xl === null) continue;
    const cx = x(xl / 2 + (xh ?? xl) / 2);
    const cy = yl === null ? 35 + i % 13 * 16 : y(yl / 2 + (yh ?? yl) / 2);
    centers.set(point.id, [cx, cy]);
    xOrder.push([cx, point, cy, xl, xh, yl, yh]);
  }
  for (const [from, to] of panel.segments ?? []) {
    const a = centers.get(from), b = centers.get(to);
    if (a && b) chart.append(line(...a, ...b, "plot-line"));
  }
  xOrder.sort((a, b) => a[0] - b[0]);
  for (const [cx, point, cy, xl, xh, yl, yh] of xOrder) {
    const group = svg("g", {class: "plot-mark", "data-passport-id": point.passport_id}, [
      line(x(xl), cy, xh === null ? x(xl) + 12 : x(xh), cy, "whisker"),
      yl === null ? [] : line(cx, y(yl), cx, yh === null ? y(yl) - 12 : y(yh), "whisker"),
      xh === null ? text(x(xl) + 12, cy + 4, "›") : [],
      yl !== null && yh === null ? text(cx, y(yl) - 12, "↑", "middle") : [],
      boxes && yl !== null && yh !== null && xh !== null ?
        rect(x(xl), y(yh), x(xh) - x(xl), y(yl) - y(yh), "series-open") : [],
      svg("circle", {cx, cy, r: point.on_frontier === false ? 4 : 6, class: point.on_frontier === false ? "series-open" : "series"}),
    ]);
    chart.append(group);
    const label = point.id + " · " + boundsLabel(point.x) + (point.y ? " · " + boundsLabel(point.y) : "");
    marks.push({node: group, label, action: () => action(point.id), details: node("div", [
      rowLink(point.id), " ", enclosure(point.x), point.y ? [" · ", enclosure(point.y)] : [],
      " ", scope(panel.passport.scope), " ", evidence(panel.passport.evidence),
    ])});
  }
  const columns = ["Certificate", "X", "Y", "Support", "Database", "Evidence", "Scope", "On frontier", "Reference comparison"];
  const rows = points.map(point => [
    node("span", [rowLink(point.id), point.incomplete_jobs?.length ? badge("Incomplete source job", "warning") : null]),
    enclosure(point.x), enclosure(point.y), point.support, point.database,
    evidence(panel.passport.evidence), scope(panel.passport.scope),
    point.on_frontier == null ? "Not applicable" : point.on_frontier ? "Yes" : "No", point.comparison ?? "Not available",
  ]);
  const raw = points.map(point => [point.id, point.x, point.y, point.support, point.database, panel.passport.evidence,
    panel.passport.scope, point.on_frontier, point.comparison]);
  const note = "X · " + panel.passport.x.unit + (panel.passport.y ? " · Y · " + panel.passport.y.unit : "") +
    ". Axes use decimal approximations. The table gives exact enclosures." +
    (panel.kind === "precision" ? " The diagonal marks precision equal to clearing depth." : "");
  const figure = frame(chart, title, columns, rows, raw, note);
  interactive(chart, marks, figure);
  return figure;
}

export function stacked(title, rows, labels, note) {
  const height = 35 * rows.length + 18;
  const chart = svg("svg", {viewBox: "0 0 610 " + height, role: "group", "aria-label": title}, svg("title", {}, title));
  const classes = ["series", "series-open", "series-alt", "ref-band"];
  const stacks = rows.map(row => row.values.map(plotNumber));
  const complete = stacks.filter(stack => !stack.includes(null));
  const max = Math.max(1, ...complete.map(stack => stack.reduce((sum, value) => sum + value, 0)));
  const marks = rows.map(({label, values}, index) => {
    const y = index * 35 + 8;
    let start = 142;
    const group = svg("g", {}, text(4, y + 15, clipped(label, 19)));
    const stack = stacks[index];
    if (stack.includes(null)) {
      group.append(text(start, y + 15, "See data table"));
    } else {
      stack.forEach((value, i) => {
        const width = value / max * 380;
        if (width > 0) group.append(rect(start, y, width, 20, classes[i % classes.length]));
        start += width;
      });
      group.append(text(535, y + 15, clipped(values.join(" / "), 13)));
    }
    chart.append(group);
    return {node: group, label: label + " · " + values.map((value, i) => labels[i] + " " + value).join(" · ")};
  });
  const figure = frame(chart, title, ["Group", ...labels], rows.map(row => [row.label, ...row.values.map(value => exact(value))]),
    rows.map(row => [row.label, ...row.values]), (note ?? "") + (complete.length === rows.length ? "" : missingMarks));
  interactive(chart, marks, figure);
  return figure;
}
