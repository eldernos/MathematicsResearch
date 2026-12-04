# W1-U-ExplorerDesign-Sonnet — Arithmetic Research Explorer design note (Phase 45, Track U)

- **Assignment:** `W1-U-ExplorerDesign-Sonnet` (`claude-sonnet-5-5 high`), Campaign X, `U1`–`U5`.
- **Deliverables:** [docs/engine/explorer-ui-spec.md](../../docs/engine/explorer-ui-spec.md) (permanent specification) and this note.
- **Handoff to:** `W2-U-ExplorerImpl-Sol` (`gpt-6.2-sol high`), after `W1-T-EngineSkillAPI-Sol` merges.
- **Scope of this work:** design only. No Python, `dashboard.html`, `dashboard.css` or `dashboard.js` was edited. `C:/Users/chaos/MathematicsResearch-arithmetic-engine`, the Hail checkout `/home/eldernos/dev/mathresearch/MathematicsResearch` and `/home/eldernos/NormalitySearch/` were not touched. No search database was opened.
- **Epistemic status.** This is a software design, not a mathematical result. Nothing here establishes any theorem or changes any benchmark or registry status. Cross-provider AI review is not independent human peer review, and this design has had no review beyond its author's self-check.

## 1. Sources used

- Code read in full: `scripts/arithmetic_engine/dashboard.py`, `dashboard.html`, `dashboard.css`, `dashboard.js`, `analysis.py`, `proof_accessibility.py`, `schema.sql`; parts of `store.py`, `cli.py`, `math_adapters.py`, `discovery.py`.
- Documents: `docs/engine/operations.md`, `docs/engine/README.md`, `docs/engine/capabilities.md`, `docs/research-objectives.md`, `docs/data/glossary.toml` (slug list and the `discrepancy` entry), `scripts/site_theme.py` (public-site tokens and evidence-mark conventions), `notes/phase45/research-ledger.md`, `notes/phase45/assignment-manifest.toml`.
- **Phase 45 plan text.** The `U1`–`U5` and `T1`–`T9` wording is not in the repository. It was read from the plan file attached to the coordinating thread (the attachment containing "Campaign X — Search engine user interface"). The ten `U5` demonstrations in the specification follow that text, in order. The delegation brief paraphrased some items; where the brief and the plan differ, the specification follows the plan and records the choice in section 4 below.

## 2. Audit of the current dashboard

Line numbers refer to the files at commit `cb88f6c`.

### 2.1 Structure and navigation

1. **Two disconnected modes, no sections.** `dashboard.js:400-417` chooses between the multi-database list, a job page and the static `frontierSnapshot` by probing `/api/databases`. There is no navigation, no routing beyond `?db=&job=`, and no deep link to a certificate, filter or frontier.
2. **Page is hard-wired to ln 2.** `dashboard.html:6,22,47` fix the title and axis names. `dashboard.py:30` hard-codes the `JOINT` profile and `dashboard.py:99-104` returns no point unless `target == {"2": "1"}` and `b == 2`. Any other target or radix produces an empty frontier.
3. **No certificate browsing.** The only certificate access is a download link per plotted point (`dashboard.js:67-69`) or per proof-frontier row (`dashboard.js:307-309`). There is no table, filter, sort, search or card.
4. **Analysis is a JSON link.** `dashboard.html:87` links to `/api/analysis`, whose handler returns `store.query(10)` (`dashboard.py:215-216`): fixed limit 10, no filters, no pagination. `analysis.py:232-262` parses every certificate with `json.loads` on each request, an O(N) scan, so calling it per keystroke is not viable. That is the reason the specification requires the Track T index and server-side filtering.
5. **No Open problems, glossary or BC/BF/GF/OP linkage.** Identifiers are plain text if present at all.

### 2.2 Visualization and accessibility

6. **Canvas only, one accessible name.** `dashboard.html:48` gives the whole plot a single `role="img"` label. Hit testing is pointer-only (`dashboard.js:160-169`); the tooltip is the native `title` attribute (`dashboard.js:392`). The point-list buttons are a good non-canvas alternative and are kept as the model for the data-table requirement.
7. **Light theme only.** `dashboard.css:2` sets `color-scheme: light`; colours are literals, including `#c7e4d4` (line 24) and `#edf3f0` (line 75) that bypass tokens. No dark tokens, no `forced-colors` or `prefers-reduced-motion` handling.
8. **Layout.** `main` is the only landmark; no `nav` landmark, no skip link or live regions beyond two `role="status"` paragraphs. Breakpoints exist (880 px, 690 px) and work, but the point-list column is fixed at 292 px and tables do not exist yet to be tested at 320 px.
9. **Exact values are partly lost in display.** `precisionValue` (`dashboard.js:35-39`) shows a rounded float unless the endpoints coincide and are short. Exact strings appear only in a `title` tooltip (line 53). The proof-frontier view prints `JSON.stringify(row.scope)` (line 298), which is exact but unreadable.

### 2.3 Operational honesty

10. **Unresolved evaluations are truncated at 32.** `dashboard.py:35` `RECEIPT_LIMIT = 32`; `dashboard.js:261` shows "showing first N". The specification requires full pagination (demonstration 4).
11. **Polling ignores visibility and failures.** `dashboard.js:369,383` reschedule a fixed 5 s timer in `finally`, with no pause when the tab is hidden, no backoff, no abort and no single-flight guard. A locked database yields the generic message at `dashboard.js:380` and the rest of the page keeps stale data without marking it stale.
12. **Per-poll cost.** `MultiDashboard.listing()` (`dashboard.py:298-309`) opens every database and queries every job each poll.
13. **No `recorded_at` for certificates.** `schema.sql` gives `candidates` no timestamp; only `job_runtime.last_committed_at` exists. A "recently discovered" list must be defined as latest committed per job, which the specification states explicitly.

### 2.4 Security posture (already good, to be preserved)

- All DOM text goes through `textContent` (`dashboard.js:21-26`); there is no `innerHTML`. Ids are regex-validated before URL construction (`dashboard.js:12`, `dashboard.py:364`).
- Loopback bind, Host allowlist, `nosniff` and a CSP of `default-src 'self'; frame-ancestors 'none'` (`dashboard.py:341,349,429`). The CSP forbids inline scripts, so a theme-flash prevention script must be an external blocking file (specification 9.5).
- Asset allowlist of three files (`dashboard.py:31-32`) must be extended by name, never by directory serving.
- Two gaps: `row.candidate`, a string from the database, reaches `href` building without a hex check in `renderProof` (`dashboard.js:307-309`); and `database.error = str(error)` (`dashboard.py:306`) may reveal paths. The specification adds SEC-4 and SEC-9.

### 2.5 Test coverage

`scripts/test_arithmetic_dashboard.py` tests the projection, snapshot publish and certificate retrieval. There are no browser, DOM, accessibility, XSS or keyboard tests, so the specification defines them as acceptance items (A-1 to A-12).

## 3. Design rationale

| Decision | Reason |
|---|---|
| Vanilla ES modules, no bundler | `U3`: "avoid rebuilding the frontend merely to introduce a new technology stack". Also keeps the explicit asset allowlist and zero-CDN rule trivially auditable. |
| Hash routing | No new server routes, keeps the allowlist, deep links and Back work, state never reaches logs. |
| Inline SVG, canvas only for dense clouds | Crisp at any zoom, themable by CSS, focusable marks, exportable, and an accessible table alternative is natural. Canvas offers none of those. The current plots hold at most a few dozen points and do not need canvas. |
| Server-side filtering, sorting, dominance | Plan T3: exact rationals, no floating point in correctness-critical decisions. The browser then only formats and places marks, and cannot disagree with the API about a set. |
| Compatibility passport | Plan T3/U2: "keep incompatible objective units and evidence classes separate", "true compatible Pareto frontiers". A single comparable tuple makes the rule testable: one passport per `svg`. `analysis.py` already groups by almost the same tuple, which gave the strict-field list. Checker fingerprint is soft because a re-run on a new checker should still compare, with a visible warning. |
| Draw only rigorous `segments`, no staircase | Midpoint staircases over enclosures imply dominance the enclosures do not justify. The existing server computes rigorous dominance. |
| Four-category proof breakdown with fixed neutral palette | Brief asked for certified / single-missing / obstructed. "Certified" is renamed "All listed conditions verified" and carries a note, because the plan forbids implying a proof is near (U2, T9). No red-green colours, patterns instead. |
| *Replayed or fingerprint-matched* rather than *verified discoveries* | A UI must not assert verification it did not perform (G7); wording follows the verification states Track T can actually report. |
| Separate controls for exact order and lower-bound order | `analysis.py:208-219` distinguishes `exact_*` from `*_lower`; demonstration 3 asks for exact order ≥ 2 and must not include lower-bound-only entries. |
| Four separate OP statuses | Plan O1: external status, project result status, historical priority and human review status must not be merged. |
| Absence, not disablement, of write controls | Plan T5/U4: default read-only. A disabled form invites probing; the server still validates all writes. |

## 4. Deviations from, and interpretations of, the delegation brief

1. **Frontier side-by-side.** The brief says "side-by-side comparison of compatible Pareto frontiers ONLY". The specification allows incompatible frontiers to be viewed, but only in separate panels with no shared axes, compare controls or sort, because forbidding their display entirely would hide data (G3). Overlay and *Add panel* are restricted to equal passports.
2. **Open problems "private-research mapping".** Realized as the OP catalogue plus a per-problem obligation-count table. The brief's BC/BF targets appear as read-only tabs; the Explorer never edits the immutable 50-constant roster or any benchmark status.
3. **Endpoint list.** The brief's list is implemented, plus sub-resources (`jobs/<db>/<job>/incomplete`, `certificates/<id>/laws`, `glossary`) and control requests through `POST /requests` rather than separate pause/resume routes. These are UI requirements; `W1-T` may name them differently (spec 1.3).
4. **Job creation and pause/resume.** Plan U1 lists them; the brief marks default read-only. The specification designs the authorized path (dry run, deduplication, limits, token) and makes its absence on a read-only server a tested behaviour (demonstration 8).
5. **Ten demonstrations.** Taken from the plan's `U5`. If the owner's own copy of `§U5` differs, the plan text controls and the table in spec 13.2 must be edited.

## 5. What was verified, and what was not

**Verified (by the author, in this task).**

- Every file, line number and identifier cited above was read from the repository at `cb88f6c`.
- Every glossary slug used in spec 9.8 exists in `docs/data/glossary.toml` (checked by script against the file). The `verify` CLI subcommand used as the replay command exists (`cli.py:379`).
- Colour contrast ratios in spec 9.2 were computed with a script (WCAG 2.x relative luminance) for the listed pairs. Computing all other pairs is left to `A-3`.

**Not verified.**

- No browser rendering, screenshot, screen-reader or keyboard test: nothing was built.
- The API field names in spec 11 are requirements, not an observed `W1-T` schema; they have not been reconciled with `W1-T`'s output.
- The comparison phrases (`below baseline`, …) are taken from `analysis.compare_benchmarks`; whether `W1-T` exposes them unchanged is unknown.
- The `open-problems.toml` registry does not exist yet (`W1-O2`), so the Open problems layout rests on the plan's O1 field list and has not been checked against a real schema.
- The 24-node reference interval `[467512/1000000, 467513/1000000]` is quoted from `analysis.py:286-287` (`GF-265`); this design does not re-derive it.

## 6. Handoff checklist for `W2-U-ExplorerImpl-Sol`

Preconditions

- [ ] `W1-T` merged. Read its final API and write the mapping from spec 11 into `explorer/api.js` only (spec 1.3). List every difference in your implementation note.
- [ ] Read the spec in full, in particular sections 2 (guardrails), 7.4 (passport), 11 (contract and security) and 13 (acceptance).
- [ ] Confirm whether `docs/benchmarks/open-problems.toml` exists. If not, build against the F-F fixture and keep the empty state.

Implementation

- [ ] Keep `dashboard.html/css/js` names and the `/` route. Add `theme-init.js` and the `explorer/` modules to the `ASSETS` tuple by explicit name; no directory serving (SEC-3).
- [ ] Extend CSP, `Referrer-Policy` and `Cross-Origin-Resource-Policy` per SEC-2 and keep the Host check.
- [ ] Implement the shell, router with id validation and the legacy redirect (3.3), the six views, the card (7), V1–V10 (V11 optional) and the safe SVG builder (8.1).
- [ ] Server side, within `W1-T`/`W2-U` scope: pagination, filters, snapshots, locked-database 503s with `Retry-After`, conditional requests, write-mode gating (SEC-8). Keep read-only SQLite connections and the short-transaction safeguards.
- [ ] Preserve legacy modes (multi-DB monitor, scoped job, single-job, published snapshot, static snapshot) through the legacy adapter in `api.js`; keep `scripts/test_arithmetic_dashboard.py` passing.
- [ ] Add the glossary source (`/api/v1/glossary` or generated `glossary.json`). Do not write definitions in JS.
- [ ] Add a link to the specification from `docs/engine/README.md` (not done here, per the file-disjointness rule).
- [ ] Exclude Explorer assets from the public site build and test it (SEC-10).

Verification (see spec 13)

- [ ] Build fixtures F-A to F-G with the engine's own writers. Do not read the owner's production databases in tests.
- [ ] Run and record all ten demonstrations with their independent oracles.
- [ ] Run A-1 to A-12. Capture the viewport matrix with the T3 `preview_*` tools (1440×900, 1024×768, 768×1024, 390×844, 320×640; light and dark via `preview_set_appearance`). Bind any listener to `127.0.0.1`.
- [ ] Run the Hail gate for Python tests (`scripts/verify.sh` on Hail over SSH, not WSL). Browser checks may run locally.
- [ ] Record measured contrast for the shipped CSS.
- [ ] Report failures and skips as such. State in your note that cross-provider AI review is not independent human peer review.

Open questions for the owner or `W1-T`

1. Final route names and field names of the Track T API (spec 11.2).
2. Whether any per-certificate timestamp will be added to the schema; until then the Explorer says "latest committed".
3. How a recorded independent replay is stored, if at all (spec 5.3 `replayed`); otherwise the state never occurs.
4. Whether the Explorer may read `docs/benchmarks/*.toml` directly or only through a server-side registry index.
5. Whether `W1-O2` will publish OP identifiers and field names in a form the `problems` endpoint can pass through unchanged.

## 7. Residual risks

- **Over-specification.** The spec is detailed so Wave II can work without guesswork, but some details (tile titles, passport fields) will meet reality in `W1-T`. The single-module absorption rule is the mitigation.
- **Dominance rigor.** The UI trusts server-computed `segments` and `on_frontier`. A wrong server projection would be drawn faithfully; Track T's tests, not the UI, guard that.
- **Large exact values.** Display abbreviation of very long rationals relies on copy and expand controls; the acceptance oracle for demonstration 3 depends on `data-exact` attributes carrying full strings.
- **Accessibility depth.** The ARIA patterns are standard but untested; real keyboard and screen-reader passes belong to acceptance A-2.
