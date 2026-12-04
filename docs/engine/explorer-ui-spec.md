# Arithmetic Research Explorer: UI/UX, visual design and acceptance specification

**Status.** Design specification for Phase 45 Campaign X, Track U (`U1`–`U5`). It describes the interface to build; it is not an implemented feature, and it states no mathematical result. The implementation belongs to Wave II (`W2-U-ExplorerImpl-Sol`) after the Track T catalogue and query API (`W1-T`) is merged. Design rationale, the audit of the current dashboard and the implementation handoff checklist are in [the design note](../../notes/phase45/w1-u-explorer-design-sonnet.md). Cross-provider AI review of this design is not independent human peer review.

**Audience.** The engineer implementing the Explorer, and the owner who will browse it. Words in capitals follow RFC 2119: MUST is required for acceptance, SHOULD needs a recorded reason to omit, MAY is optional.

**Related documents.** [Operations](operations.md) (job states, SQLite readers), [Capabilities](capabilities.md) (adapters), [Research objectives](../research-objectives.md) (discrepancy notation), [Glossary data](../data/glossary.toml) (term definitions), [Benchmark schema](../benchmarks/SCHEMA.md). Current code: [dashboard.py](../../scripts/arithmetic_engine/dashboard.py), [dashboard.html](../../scripts/arithmetic_engine/dashboard.html), [dashboard.css](../../scripts/arithmetic_engine/dashboard.css), [dashboard.js](../../scripts/arithmetic_engine/dashboard.js), [analysis.py](../../scripts/arithmetic_engine/analysis.py), [proof_accessibility.py](../../scripts/arithmetic_engine/proof_accessibility.py).

---

## 1. Scope and dependencies

### 1.1 What the Explorer is

A single-page, read-only-by-default research browser served on `127.0.0.1` by the existing dashboard process. It replaces the two-mode monitor (database list, one-job page) with six sections: **Overview**, **Search jobs**, **Certificate explorer**, **Representation frontiers**, **Normality and digit laws**, **Open problems**. It serves both operational monitoring and mathematical discovery.

### 1.2 Non-goals

- No new frontend framework, bundler, transpiler, package manager or external font, script, stylesheet, image or analytics host. Plain HTML, CSS and ES modules served from the same origin.
- No exposure of the filesystem, raw SQL, shell execution or an unrestricted job launcher.
- No part of the Explorer ships in the public research site. The Open problems section is a private local view.
- No probability, score, progress percentage or colour ramp that suggests a proof is close (see G4).
- No mathematics in the browser beyond display formatting, exact-rational comparison for plot placement, and string assembly of formulas from structured terms. Filtering, sorting, dominance, ranking and aggregation are server-side and exact.

### 1.3 Dependency on Track T

The Explorer consumes the versioned API of section 11, which `W1-T` finalizes. This document fixes what the UI needs from each endpoint. If `W1-T` names a field or route differently, `W2-U` MUST absorb the difference in one module (`explorer/api.js`, section 12), not in views. A field the API does not provide renders as the literal text *Not provided by the API*. The UI never infers or fabricates it.

The Open problems section additionally depends on the external-problem registry created by Track O (`docs/benchmarks/open-problems.toml`, owner `W1-O2`). Until it exists the section renders its documented empty state (section 7.6).

### 1.4 Data model facts the design respects

These come from the current code and constrain the UI.

- `candidates` rows have no creation timestamp; `job_candidates` has a per-job rowid order, and `job_runtime` has `last_committed_at`. "Recently discovered" therefore means *most recently committed in its job*, ordered by job `last_committed_at` and then descending commit sequence. The UI labels this *Latest committed*, and never shows a per-certificate time unless the API provides one.
- Job states are exactly: `queued`, `running`, `paused`, `interrupted`, `resource_limited`, `completed`, `domain_enumerated_unevaluated`, `stale`, plus the legacy snapshot mappings of [operations](operations.md#states-and-coverage).
- Result fields available to cards include `status`, `finite_status`, `asymptotic_status`, `mathematical_evidence`, `theorem_ids`, `barrier_ids`, `missing_hypotheses`, `verified_hypotheses`, `proof_conditions`, `supported_conclusions`, `profiles` (with `objectives.*.bounds`, `unit`, `direction`, `evidence`), `exact_normality_order`, `normality_order_lower`, `marginals`, `usable_post_clearing_window`, `actual_precision_bits`, and `source_revision.checker_sha256`.
- Objective groups are keyed by `(objective, metric, unit, evidence_class, scope_kind, definition, direction, target, checker_sha256)` in `analysis.py`. Scope kinds are `finite_measurement`, `certified_bound`, `asymptotic_limsup`, `asymptotic_limit`, `asymptotic_classification`, `proof_metadata`.
- The proof-accessibility vocabulary is closed: four objectives (`classical_digit_observation`, `first_order_balance`, `carry_and_state_symmetry`, `finite_order_extension`), nine conditions, and four condition states (`verified`, `open`, `not_applicable`, `not_recorded`).

---

## 2. Design principles and epistemic guardrails

| ID | Rule |
|---|---|
| G1 | **Exact first.** Every mathematical quantity is displayed from its exact string (integer, `p/q`, or enclosure `[lo, hi]` of exact rationals). Decimal renderings are labelled *decimal, display only* and enclosures are rounded outward. Exact values are one click or hover away on every number. |
| G2 | **Scope is part of the value.** A number never appears without its scope badge (section 5.2) and evidence badge (section 5.1) within the same row, card or tooltip. Finite measurements, certified bounds, limits and limsups are never merged into one column, axis or summary figure. |
| G3 | **Never hide partial or failed work.** Any list or aggregate that touches a job with unresolved evaluations, a non-`completed` status or a locked database carries a visible badge. Totals say "N certificates in M jobs, K jobs incomplete". |
| G4 | **No proximity language.** No score, rank-as-progress, percentage-proved, traffic-light, "almost proven" or "closeness" wording. Proof-accessibility views show counts of recorded conditions only. A candidate whose only open condition is an infinite distributional theorem is displayed as exactly that. |
| G5 | **Compatible comparison only.** Two things share axes, a table column or a sort order only if they have the same *compatibility passport* (section 7.4). Incompatible items are shown in separate panels with the difference stated. |
| G6 | **Evidence labels stay separate.** `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open` are never collapsed. External problem status, project result status, historical priority and human review status are four separate fields. |
| G7 | **The UI does not verify.** It displays stored verification facts the API reports and the replay command. It never labels a certificate *verified* on its own authority. Cross-provider AI review is never displayed as human peer review. |
| G8 | **Loopback and read-only by default.** Write controls are absent, not merely disabled, unless the server reports authorized-write mode. |
| G9 | **Safe construction.** All DOM is built with `createElement`, `textContent`, `setAttribute` on an allowlist, and a safe SVG builder. No `innerHTML` on any string that originated outside the JS source files. |
| G10 | **Restraint.** Plain typographic design matching the public research site. No decoration that carries no information. |

---

## 3. Information architecture and routing

### 3.1 Sections

| # | Section | Hash route | Purpose |
|---|---|---|---|
| 1 | Overview | `#/overview` | Inventory health, live activity, entry points |
| 2 | Search jobs | `#/jobs`, `#/jobs/<db>/<job>`, `#/jobs/new`, `#/jobs/requests/<rid>` | Operate and audit searches |
| 3 | Certificate explorer | `#/certificates?…`, `#/certificates/<id>?db=<db>` | Find, read, export, replay |
| 4 | Representation frontiers | `#/frontiers?…` | Compatible Pareto frontiers, windows, margins |
| 5 | Normality and digit laws | `#/laws?…`, `#/laws/<id>?db=<db>` | Exact laws, orders, discrepancy |
| 6 | Open problems | `#/problems`, `#/problems/<OP-id>` | Private mapping of results to external targets |

`<db>` and `<job>` are 64-character lowercase hex (the existing identifiers). `<id>` is a 64-character hex certificate id. Any route parameter failing its regex renders the *Unknown address* page with a link to Overview. It never reaches the network.

### 3.2 Why hash routes

The server's asset handler is an explicit allowlist (`ASSETS`). Hash routing needs no catch-all route, preserves that allowlist, supports back/forward and deep links, and keeps all state out of server logs. `#/…` URLs MUST be persistent and shareable on the same host.

### 3.3 Legacy addresses

- `/?db=<db>&job=<job>` (current scoped job page) MUST redirect with `location.replace` to `#/jobs/<db>/<job>`.
- `/` on a server started for a single job (`Dashboard` or `PublishedDashboard`; health reports `mode: "single-job"`) opens `#/jobs/single`. In that mode the sections Overview, Certificate explorer, Laws and Problems show a one-line explanation *This server was started for one job* and a link to the job view. The published-snapshot server has no live analysis, so its analysis-dependent panels show *Not available from a published snapshot*.
- The legacy JSON routes `/api/databases`, `/api/db/<db>/jobs/<job>/frontier|analysis|certificate/<id>` and `/api/frontier`, `/api/analysis`, `/api/certificate/<id>` SHOULD remain served for existing consumers and tests.
- A static `globalThis.frontierSnapshot` render path is retained for exported snapshots: when present, `dashboard.js` renders the single-job view from it and makes no network calls.

### 3.4 Shared filter vocabulary

The same keys are used in the hash query string and the API query string, so a deep link is also an API call. Repeated key = OR within the key; different keys = AND. Exact rational values are integers, `p/q`, or finite decimals; the UI validates `^-?\d+(\/\d+)?$|^-?\d+\.\d+$` before sending (the server is authoritative).

| Key | Meaning |
|---|---|
| `q` | Free text over id prefix, label, target, adapter, identifiers (min 2 characters) |
| `db`, `job` | Restrict to a database or job |
| `target` | Classical constant or arithmetic family name |
| `bc`, `bf`, `op`, `gf`, `ba` | Registry identifiers (`BC-09`, `BF-23`, `OP-…`, `GF-265`, `BA-…`) |
| `objective` | One of the objective names of section 5.4 |
| `adapter`, `radix` | Checker adapter; integer radix ≥ 2 |
| `order_lower_ge` | Certified lower normality order ≥ k |
| `exact_order_ge`, `exact_order_eq` | Exact normality order ≥ k, or = k |
| `bias_ge`, `bias_le` | First-order bias bounds (exact rational) |
| `window_gt`, `window_ge` | Usable post-clearing window lower bound (exact rational) |
| `margin_ge` | Signed precision-minus-clearing margin lower bound |
| `denominator_le`, `coefficient_le` | Denominator / coefficient height bounds |
| `scope_kind` | One of the six scope kinds |
| `evidence` | One of the seven evidence labels |
| `verification` | `replayed`, `fingerprint_match`, `fingerprint_unavailable`, `not_replayed`, `failed` |
| `has_missing`, `missing` | Any open condition / a named missing hypothesis (repeatable) |
| `checker`, `revision` | Checker fingerprint prefix, source revision |
| `status`, `incomplete` | Job status (repeatable); `incomplete=1` = unresolved evaluations > 0 |
| `sort` | `key:asc|desc`, comma-separated, always ending in `id:asc` for stability |
| `limit`, `cursor`, `snapshot` | Page size (≤ 200, default 50), opaque keyset cursor, reproducible-snapshot id |

UI-only keys: `open=<id>` (drawer over the list), `tab=<name>`, `view=<name>`, `theme` is never in the URL.

### 3.5 Snapshot semantics

Every list response carries a `snapshot.id`. The UI stores it and sends it as `snapshot` when paging, so one result set is internally consistent while databases keep committing. A banner *Newer data available. Refresh results* appears when a poll sees a different `snapshot.id`. It never replaces rows under the reader's cursor.

---

## 4. Application shell and responsive layout

### 4.1 Landmarks and skeleton

```
<body>
  <a class="skip" href="#main">Skip to main content</a>
  <header role="banner">  title · connection chip · theme toggle · help (?)  </header>
  <div id="local-banner" role="note">Local private research view · loopback only · not the public website</div>
  <nav aria-label="Explorer sections">  6 links, aria-current="page" on the active one  </nav>
  <main id="main" tabindex="-1"> … active view … </main>
  <aside id="drawer" aria-label="Certificate detail"> … </aside>
  <div id="status" role="status" aria-live="polite" class="visually-hidden"></div>
  <div id="alerts" role="alert" class="visually-hidden"></div>
</body>
```

On route change the view heading (`h1`) receives focus (`tabindex="-1"`) and the title becomes `<Section> · Arithmetic Research Explorer`. There is exactly one `h1` per view and no skipped heading levels.

### 4.2 Persistent chrome

- **Header.** Product name, a *connection chip* (`Live`, `Stale · captured hh:mm:ss`, `Offline`), the data directory label from `health.data_dir.display`, a mode chip (`Read-only` or `Authorized write`), theme toggle (Auto / Light / Dark), help.
- **Local banner.** Visible on every page, mandatory text *Local private research view · loopback only*. On Open problems it adds *Separate from the public website. Not for publication.*
- **Navigation.** Desktop: left rail, 208 px. Narrow: horizontal scrolling tab strip under the header (`overflow-x: auto`, each tab ≥ 44 px high, scroll snapping, the active tab scrolled into view).

### 4.3 Breakpoints

| Name | Width (CSS px) | Layout |
|---|---|---|
| wide | ≥ 1200 | rail + list/main + detail pane (drawer docked right, 440 px) |
| desktop | 960–1199 | rail + main; drawer overlays right, 440 px, non-modal |
| tablet | 640–959 | tab strip + main; drawer is a full-height sheet from the right (modal) |
| narrow | 320–639 | tab strip + main in one column; tables become labelled card lists; drawer is a full-screen modal sheet |

The page MUST reflow to 320 CSS px with no horizontal page scroll (WCAG 1.4.10). Wide tables live in a `div[role="region"][tabindex="0"][aria-label]` with `overflow-x: auto`. Text uses relative units. No text container has a fixed height.

### 4.4 Desktop wireframe

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ Arithmetic Research Explorer   [● Live] ~/NormalitySearch [Read-only] [◐] [?]│
├──────────────────────────────────────────────────────────────────────────────┤
│ ⌂ Local private research view · loopback only · not the public website       │
├───────────┬──────────────────────────────────────────────┬───────────────────┤
│ Overview  │ h1  Certificate explorer                     │ Certificate card  │
│ Search …  │ [q: search____] [Target▾][Adapter▾][+ filter]│ (docked detail)   │
│ Certific… │ active filters: ⟨window > 0 ✕⟩ ⟨BC-09 ✕⟩      │ id · badges       │
│ Frontiers │ 37 certificates · 3 databases · 1 skipped    │ formula  [Copy]   │
│ Laws      │ ┌──────┬───────┬────────┬───────┬─────────┐  │ parameters        │
│ Problems  │ │ id   │target │ window │ scope │ evidence│  │ hypotheses ✓ ○    │
│           │ │ …    │       │        │       │         │  │ replay [Copy]     │
│           │ └──────┴───────┴────────┴───────┴─────────┘  │ [Export JSON]     │
│           │ ◀ Prev   1–50 of 37   Next ▶                 │                   │
└───────────┴──────────────────────────────────────────────┴───────────────────┘
```

### 4.5 Narrow wireframe

```
┌────────────────────────┐
│ Explorer  [Live] [◐][?]│
│ ⌂ Local · loopback     │
│ Overview│Jobs│Certs│Fr…│  ← scrolling tab strip
│ h1 Certificate explorer│
│ [search______] [Filters(2)] │
│ ┌────────────────────┐ │
│ │ 3fa9c1…  BC-09     │ │  one card per row, each field labelled
│ │ Window    2        │ │
│ │ Scope  Finite meas.│ │
│ │ ■ Finite certificate│ │
│ └────────────────────┘ │
└────────────────────────┘
```

---

## 5. Shared vocabulary and components

### 5.1 Evidence badges

Seven badges, taken verbatim from the glossary (`kernel-verified` … `open-evidence`). Each is a small typographic mark *beside the label text*, as on the public site, so meaning never rests on colour: filled square (Kernel-verified), half-filled (Lean-supported paper proof), outlined (Paper proof), dotted (Finite certificate), dashed (Conditional), diagonal-hatched (External input), empty square (Open). Hover/focus opens the glossary definition (section 9.8).

### 5.2 Scope badges

| Badge text | Source `scope_kind` | Meaning shown on expand |
|---|---|---|
| Finite measurement | `finite_measurement` | Computed on a finite prefix or capped range. Not a limit. |
| Certified bound | `certified_bound` | Rigorous one-sided or two-sided bound |
| Asymptotic limsup | `asymptotic_limsup` | Upper limit enclosure |
| Asymptotic limit | `asymptotic_limit` | Limit enclosure |
| Exact classification | `asymptotic_classification` | Exact law or order established by a theorem-backed checker |
| Metadata | `proof_metadata` | Descriptive count, never used for comparison |

A separate **value form** tag appears on a number: `exact` (integer or `p/q`), `enclosure` (`[lo, hi]`), `decimal (display only)`.

### 5.3 Verification and replay status

Displayed on every row and card as text plus mark, from the API field `verification.state`:

| State | Text | Condition |
|---|---|---|
| `replayed` | Replayed, matches | API holds a recorded independent replay with matching fingerprint |
| `fingerprint_match` | Stored by matching checker | Checker fingerprint matches the current source; not replayed by the API |
| `fingerprint_unavailable` | Fingerprint unavailable (legacy) | Pre-fingerprint database |
| `not_replayed` | Not replayed | Default when nothing is recorded |
| `failed` | Replay failed | Recorded failure |

The word *verified* alone is never used as a badge. The card always adds: *The Explorer does not run replays. Run the command below on your machine.*

### 5.4 Objective names (display)

`full_normalized_denominator_rate` → *Full denominator rate*; `good_prime_denominator_rate` → *Good-prime denominator rate*; `combined_shifted_denominator_cost` → *Combined shifted denominator cost*; `useful_post_clearing_observation_windows` → *Usable post-clearing window*; `representation_complexity`; `finite_order_normality`; `exact_nonnormality_classifications`; `proof_accessibility`; `signed_precision_minus_clearing_margin` → *Signed precision minus clearing margin*. Each links to its glossary term where one exists (`denominator-rate`, `shifted-denominator-depth`, `usable-observation-window`, `precision-budget`, `exact-normality-order`, `proof-accessibility-frontier`).

### 5.5 Job status badges

Every badge is text plus a shape mark (never colour alone). Incomplete states are visually prominent (filled amber chip with the same text size as complete states) and appear in every list, tile and aggregate.

| API status | Badge text | Incomplete? |
|---|---|---|
| `queued` | Queued | yes (no work done) |
| `running` | Running · heartbeat age | no, while heartbeat < 30 s |
| `paused` | Paused at checkpoint | yes |
| `interrupted` | Interrupted at checkpoint | yes |
| `resource_limited` | Resource limited | yes |
| `domain_enumerated_unevaluated` | Enumerated · N unevaluated | yes |
| `stale` | Stale coordinator | yes |
| `completed` | Completed | no, but shows *N unresolved* if `incomplete_count > 0` |
| legacy mapping | Legacy · *mapped status* | per mapped status |

A job with `incomplete_count > 0` is never labelled merely *Completed*. The word *complete* describes enumeration only: *Domain enumerated* is used when the distinction matters.

### 5.6 Components

| Component | Behaviour |
|---|---|
| **Badge / Chip** | `<span>` with text and mark; chips for identifiers (`GF-…`, `BC-…`, `BF-…`, `OP-…`, `BA-…`, `LS-…`, `ST-…`) are links: GF → `#/certificates?gf=`, BC → `?bc=`, BF → `?bf=`, OP → `#/problems/<OP>`, BA → `?ba=`. |
| **Exact value** | Monospace, `font-variant-numeric: tabular-nums`. Values over 40 characters render as `head…tail (n digits)` inside a button that expands the full string in place. A **Copy** button always copies the full exact string. |
| **Enclosure** | `[lo, hi]` with outward-rounded decimals (floor for `lo`, ceiling for `hi`, 6 significant digits) computed with BigInt rational arithmetic, never floating point; exact fractions in the expand control. |
| **Copy button** | Icon + text, `aria-label="Copy <what>"`. `navigator.clipboard.writeText` with a hidden-textarea `execCommand` fallback. Text changes to *Copied* for 1.5 s and the polite live region announces it. |
| **Data table** | Real `<table>` with `<caption>`, `<th scope>`, sort buttons in headers with `aria-sort`, server-side sort, cursor pager. On narrow widths each `td` carries `data-label` and displays as a labelled card. |
| **Filter bar** | Text box (debounced), facet menus showing counts, removable active-filter chips, a *Clear all* button. Facet counts exclude the facet's own filter. |
| **Drawer** | See 6.3. |
| **Banner** | `role="status"` (information) or `role="alert"` (errors), dismissible only when informational. |
| **Term** | Button with dotted underline, `aria-expanded`, toggling an inline definition region filled from the glossary `short` text, with the repository path of the full entry shown as text. |
| **Segmented control** | `role="radiogroup"` with arrow-key navigation. |

---

## 6. Section specifications (U1)

Every view defines its four states: **loading** (skeleton rows with `aria-busy="true"`, no spinner-only content), **empty** (explains why and what to change), **error** (message from the API's sanitized `error.message`, retry button), **partial** (some databases skipped; lists them with reasons and never hides the shortfall).

### 6.1 Overview

**Purpose.** At a glance: is the data healthy, what is running, what changed, where to start.

**Data.** `health`, `databases`, `jobs?status=running,paused,…&limit=20`, `certificates?sort=committed:desc&limit=10&facets=…`, `frontiers?catalogue=1`.

**Layout (desktop, top to bottom).**

1. **Data and checker strip.** Data directory label, API snapshot id and age, index state (`fresh`, `stale`, `building`), database count, and the list of distinct checker fingerprints with certificate counts (short sha256 prefix, copy full). A stale index shows an amber banner and the snapshot it covers.
2. **Inventory tiles** (each a link): *Active searches* N, *Completed searches* N, *Resource-limited / interrupted / stale jobs* N, *Jobs with unresolved evaluations* N, *Stored certificates* N, *Certificates replayed or fingerprint-matched* N, *Certificates with open proof conditions* N. A tile shows an exact integer, never a percentage. Beside the certificates tile: *in M jobs, K incomplete* (G3).
3. **Quick-jump filters** (links to the U5 deep links, section 13): *Positive usable window*, *Exact normality order ≥ 2*, *Jobs with unresolved evaluations*, *Single open condition*, *Resource-limited jobs*, *Latest committed certificates*.
4. **Latest committed certificates** (10 rows: id, target, headline metric with scope badge, evidence badge, database, job, verification text).
5. **Active and recent jobs** (up to 20) with status badge, committed/total units, rolling rate, heartbeat age, incomplete count.
6. **Visualizations V3, V8, V10** (sections 8.4, 8.9, 8.11): usable-window histogram, proof-accessibility breakdown, per-database certificate density and activity.

**Wording.** The plan's *Verified mathematical discoveries* tile is titled **Replayed or fingerprint-matched certificates** and its tooltip states the exact predicate. *Candidates needing proof work* is titled **Certificates with open proof conditions**. Neither title implies a proof.

**Wireframe.**

```
Data: ~/NormalitySearch · snapshot 3f9a… · index fresh · 4 databases · checkers: a91c…(212) 77be…(40)
┌ Active ┐┌ Completed ┐┌ Limited/Interrupted/Stale ┐┌ Unresolved evals ┐┌ Certificates ┐
│   2    ││    5      ││          1                ││      3 jobs      ││ 4,213 in 9 jobs, 3 incomplete │
Quick jump: ⟨Positive window⟩ ⟨Exact order ≥ 2⟩ ⟨Unresolved⟩ ⟨Single open condition⟩ ⟨Limited⟩
Latest committed (10)                       │ Proof-accessibility breakdown (V8)
Active and recent jobs (20)                 │ Database activity and density (V10)
```

### 6.2 Search jobs

**List view** (`#/jobs`). Filters: database, status, adapter/mode, `incomplete=1`, text. Columns: job id (short, copy full), database, mode, status badge, committed / total units, rolling units per second, heartbeat age, unresolved count, memory and disk budget, checker fingerprint, last commit. Rows with incomplete states keep their badge even when filtered by another field. A segmented control switches *Jobs* / *Requests*.

**Job detail** (`#/jobs/<db>/<job>`), tabs with `role="tablist"`:

1. **Summary.** Status badge, progress, stop reason, detail message, provenance (database, schema version badge, config digest, checker fingerprint, source revision, coordinator host and run id), and *Resume metadata*: the server-provided `suggested_resume_command` shown in a copy-only code block with the statement *The Explorer never runs commands.*
2. **Coverage.** Visualization V4 (section 8.5): enumerated vs total work units by support size and by schedule family, exact counts, with the committed-prefix note.
3. **Resources.** The existing definition-list content (workers, batch sizes, memory, disk, WAL/SHM sizes, candidate limits), values with units, labelled *as recorded*.
4. **Unresolved.** Paginated table of every unresolved evaluation (current dashboard truncates at 32, which this view MUST NOT): work unit, sub-rank, adapter, failure reason, error type, retry status, **exact input** (full, copyable), **exact required resource**, recorded time. Header: *Unresolved: N · showing a–b*. Legacy deferred receipts appear in the same table with *Legacy receipt* tag and the fields they have.
5. **Frontier.** Opens the Representation frontiers view pre-filtered to this job.
6. **Report.** *Export report* downloads the job's `handoff`-style JSON from the API (read-only; no files written on the server).

**Honest incomplete state.** The job header always shows both the status badge and, when nonzero, *N unresolved evaluations*. Resource-limited jobs show the stop reason and the exact resource requested versus configured.

**Create and control** (`#/jobs/new`, requests view). Present only when `health.capabilities.write` is true and an authorization token is held (section 11.6). Otherwise the route renders *This server is read-only. Search creation is disabled.* and no form.

- Schema-driven form following the structured request of the plan: mathematical question (text), target or family (select from the catalogue), desired theorem or property (select/text), adapter (select from `health.capabilities.adapters`), **exact domain and bounds** (JSON editor with live syntax check; the server is authoritative), required certificate type, resource budget (memory MiB, disk MiB, workers, maximum work units, wall-clock), priority, requested output.
- **Dry run.** *Check request* calls `POST /api/v1/requests?dry_run=1` and shows: validation errors per field; total work units; the exact-domain summary; **equivalent existing jobs** (with links) so the user can avoid redundant computation; whether the budget fits shared limits. Submit is enabled only after a successful dry run of the same payload.
- Budget fields display the server maximum (`health.limits.request`) and clamp client-side. Values above maximum are rejected inline, never silently reduced.
- **Request view** (`#/jobs/requests/<rid>`): timeline *Submitted → Admitted → Running → Terminal*, linked job, committed progress, cancel button (authorized), and for pause/resume/cancel requests the previous and new status.
- Pause, resume and cancel are *control requests* (`kind` field) submitted through the same endpoint. Each asks for confirmation naming the job and states that stopping occurs at the last committed checkpoint.

### 6.3 Certificate explorer

**List.** Filter bar with the shared vocabulary (3.4). Columns (user-selectable, defaults first): id, target, adapter, radix, headline metric (exact, scope badge), evidence badge, verification text, missing hypotheses count, theorem chips (first 2 plus *+n*), database, job. Sort headers map to server `sort`. Facet menus: target, adapter, radix, evidence, scope kind, verification, theorem, missing hypothesis, database, checker fingerprint, each with counts. Header line: *N matching · from D databases · S skipped (reason list)* and the index/snapshot indicator.

**Detail.** Selecting a row opens the **Research Certificate Card** (section 7) in the drawer. Wide: docked pane. Desktop: overlay, non-modal (`role="complementary"`, focus moved to the card heading; `Esc` closes and returns focus to the originating row). Tablet and narrow: modal sheet (`role="dialog"`, `aria-modal="true"`, focus trapped, background `inert`). URL becomes `#/certificates?…&open=<id>`; *Open full page* goes to `#/certificates/<id>?db=<db>`. Closing restores scroll position and list filters.

**Compare.** Check up to 4 rows → *Compare*. Allowed only if the rows share a compatibility passport for the chosen metric; otherwise the button explains the first differing field. The comparison is a table of exact values side by side, not a chart.

### 6.4 Representation frontiers

See sections 8.2–8.4 (V1–V3) for the plots. This view is the home of every cost-versus-cost comparison.

**Controls.**

- **Metric set** (segmented/select), populated from `frontiers?catalogue=1`: *Combined denominator costs* (the existing ln 2 binary projection: odd log-denominator rate vs shifted binary depth), *Full denominator rate*, *Usable post-clearing window*, *Signed observation-window margin*, *Precision vs clearing depth*, plus any other registered passport.
- **View** (segmented): *Asymptotic* (limit and limsup) / *Finite measurement* / *Certified bounds*. Switching view changes the passport. It never overlays.
- Target filter (BC/BF/target name), radix, database/job sources, reference toggle, *Show dominated points* toggle.
- **Compare panels.** *Add panel* offers only passports equal to the first panel's; the others are listed greyed with the reason, e.g. *Differs in: scope kind (asymptotic limsup vs finite measurement)*. Up to 3 side-by-side panels (stacked on narrow), *Link axes* on by default.

**Guardrails (G5).** Each plot SVG carries `data-passport-id`. A panel that contains points of two passports MUST NOT exist. When several sources (databases/jobs/checker revisions) share the passport, they overlay in one plot, distinguished by marker shape and a legend, and a *Mixed checker revisions (n)* chip appears if revisions differ.

**Below the plots.** *Exact coordinates* table (id, x enclosure, y enclosure, support size, evidence, source, on-frontier flag, comparison-with-reference text), sortable and paginated, each value with expand/copy.

**Reference comparison.** Reference markers (for example the GF-265 24-node combined shifted rate interval for `BC-09`) come from the API, include their theorem id and evidence badge, and are drawn only on axes whose metric, unit and scope match. A candidate row shows the API's comparison phrase verbatim: *below baseline*, *above baseline*, *overlaps baseline*, *different quantity or normalization*, *finite lower bound exceeds …*, with a neutral arrow glyph and the sentence *Comparison is within one metric and scope only.* No colour judgement of better or worse.

### 6.5 Normality and digit laws

**Controls.** Radix selector (values present in the catalogue) · *Normality through order ≥ k* (`order_lower_ge`) · *Exact normality order* (`exact_order_ge` / `exact_order_eq`) · scope · theorem dependency chips · adapter. The two order concepts are separate controls and separate tabs of the result list: **Exact order** (the law pins the order) and **Lower bound only** (uniform through width k, next width not established).

**Content.**

- **Law list.** Columns: id, target, radix, exact order *or* lower bound (never one column), first non-uniform word width (when exact), first-order bias interval, discrepancy summary, theorem chips, evidence, scope, verification.
- **Law detail** (card tab *Law*): digit-frequency chart for width 1 (V5), word-frequency grid and table for widths 2 and above (V5), exact frequency values (rational `p/q`; algebraic values as the API's exact closed form plus its enclosure; both shown), the discrepancy enclosure (V6), the theorem dependencies and the finite-versus-exact badge.
- **Exact vs finite.** Every frequency table is badged *Exact law (scope: …)* or *Finite measurement (first N digits)*. Finite digit statistics are never shown beside exact laws in one chart.
- **Order distribution** (V7) and **discrepancy ranges** (V6) summarize the filtered set; clicking a bar sets the corresponding filter.

**Discrepancy notation.** Uses the glossary's definition: *D*<sub>N</sub> extreme interval discrepancy; *D*<sup>+</sup> = limsup, *D*<sup>−</sup> = liminf; *D*<sub>∞</sub> when equal. Text in plain Unicode: `D⁻`, `D⁺`, `D_N`. A note states that *D*⁺ < 1 and *D*⁻ > 0 are strict bounds, not percentages, and that a finite *D_N* says nothing about the limit.

### 6.6 Open problems

**Banner.** Fixed at the top of the section: *Local research view. Maps this project's engine certificates and open conditions to external problem targets. Loopback only. Separate from the public website.*

**Catalogue** (`#/problems`). Tabs: **OP** (external problems), **BC** (fixed 50-constant roster, read-only), **BF** (arithmetic families, read-only). Rows show identifier, external name or number, and *four separate status fields*, each with its own legend and none merged: **External problem status** (Open, Partially resolved, Conditional, Internal analogue only, Resolved with formal proof, Resolved in written proof), **Project result status**, **Historical priority**, **Human review status**. Filters: status fields, text, linked GF/BC/BF identifier.

**Detail** (`#/problems/<OP-id>`), in this order:

1. Identifier, exact external name, original problem statement or precisely attributed equivalent, original author and source, publication date, source link (rendered as an external-link-marked anchor with `rel="noopener noreferrer"`, `https:` only), date status was checked, source version.
2. The four statuses.
3. Our strongest applicable theorem (chip, evidence badge) and **the exact difference between that theorem and the original problem**.
4. Remaining mathematical obligation, known published solutions and partial results, external claims awaiting verification, historical-priority notes.
5. Related identifiers (BC, BF, GF, LS, ST, BA) as chips.
6. **Linked internal certificates.** Count, a short list, and *Open all in Certificate explorer* (`#/certificates?op=<OP-id>`).
7. **Obligation coverage** (`view=matrix`): for this OP, a table of its required hypotheses with the number of linked certificates in which each is *verified*, *open*, *not applicable*, *not recorded*. Counts only (G4). See V9 for the requirement diagram.
8. Reproduction material (commands, copy buttons).

Absent registry fields render *Not recorded*, never blank or guessed. Empty-registry state: *No external-problem registry found at the configured location. It is created by Track O.* The BC and BF tabs still work from `docs/benchmarks`.

---

## 7. Research Certificate Card (T8)

One consistent card for every certificate, rendered in the drawer or full page. It is built from a structured `card` object produced by the server, so mathematical presentation logic lives in one place. The browser formats exact strings and assembles formula text from structured terms. If `card` is absent for an unknown adapter, the generic fallback renders the labelled fields of `result` as a safe key/value tree with exact strings preserved.

### 7.1 Sections, in order

1. **Header.** Short id (copy full 64-hex), adapter, target with BC/BF chips, evidence badge, scope badges, verification text, database and job(s) with links, committed sequence.
2. **Formula.** The actual mathematical object in monospace with a *Copy as text* and *Copy as LaTeX* control (7.2).
3. **Exact parameters.** Table of every input parameter: name, exact value, unit if any. Nodes, coefficients and slopes appear as aligned rows.
4. **Target identity.** The identity the certificate establishes, with `exact_identity_verified` status stated in words and whether it is a finite identity or an asymptotic statement (`finite_status` and `asymptotic_status` shown as two separate lines).
5. **Results.** Headline metrics: label, exact value or enclosure, value-form tag, scope badge, evidence badge, unit.
6. **Law** (digit-law and order-extension adapters). Order(s), exact word frequencies table (width 1 chart, width ≥ 2 grid/table), first non-uniform word, discrepancy enclosure.
7. **Applicable theorem and conclusions.** Theorem chips with their scope sentences when the API supplies titles. Two lists: **Supported finite conclusions** and **Not concluded** (the infinite statement the certificate does not prove, quoted from `missing_hypotheses` and `arithmetic_obligations`). If a certificate supports an asymptotic claim, the supporting theorem id is shown; otherwise the card says *No asymptotic conclusion is recorded.*
8. **Hypotheses.** Two lists with text and a mark (✓ verified, ○ open, – not applicable, ? not recorded), per objective, from the proof-accessibility profile. Open conditions state the missing item in words.
9. **Baselines.** Relevant reference comparisons (for example the 24-node GF-265 reference) with the comparison phrase of 6.4.
10. **Provenance.** Checker source revision and SHA-256, execution fingerprint, search-domain provenance (job configuration digest, mode, domain bounds), database name, schema version, original attribution, recorded time if available, changed-evidence note if the ingest recorded one.
11. **Replay.** Code block with `python3 scripts/arithmetic_research_engine.py verify <file>` and a note on obtaining the file (the Export button, saved as `<first-12-hex>.json`). Copy button. Statement: *The Explorer does not run replays.*
12. **Export.** *Download certificate JSON* (`/api/v1/certificates/<id>/export`, bytes identical to the stored certificate, with its SHA-256 displayed so the downloaded file can be checked), and *Copy link*.
13. **Associated identifiers.** BC, BF, OP, GF, BA, LS, ST chips.

### 7.2 Formula rendering

Plain Unicode in monospace; no MathML, TeX or script library. Grammar from structured terms:

- Logarithm candidate: `ln 2 = Σᵢ cᵢ · ln(1 + xᵢ)` expanded as one line per term `c × ln(1 + (x))   slope s` (the current dashboard's wording), followed by the cutoff schedule (slopes per node, group bounds for `schedule_groups`).
- Digit law: `ν(w) = p/q` rows for the displayed words.
- Countermodel: a **Refutes** line stating exactly which proposed conclusion fails, and a **Satisfies** list of the hypotheses it meets, from the checker's recorded fields.

*Copy as text* uses ASCII (`3/2*ln(1 + 1/7) + …`). *Copy as LaTeX* uses `\sum`, `\ln`, `\frac` assembled from the same structured terms; the UI shows the copied string in a `<code>` preview.

### 7.3 Card wireframe (logarithm candidate)

```
3fa9c1…e04b   [Copy id]                         ◇ Paper proof  Finite measurement
ln 2 · rational-log · radix 2 · BC-09 · job a1b2… in ln2-grind.sqlite
Stored by matching checker (not replayed)
── Formula ───────────────────────────────────────── [Copy text][Copy LaTeX]
  ln 2 = 3/2 × ln(1 + (1/7))   slope 1/6
       + …
── Results ───────────────────────────────────────────────────────────────
  Usable post-clearing window   2   exact · Finite measurement (capped) · Finite certificate
  Combined shifted cost   [0.467512, 0.467513] nats/bit   enclosure · Asymptotic limsup
── Hypotheses ──  ✓ exact classical target identity   ○ exact local digit law
── Not concluded ── arithmetic law for the classical target digits
── Replay ──  python3 scripts/arithmetic_research_engine.py verify 3fa9c1e04b12.json  [Copy]
── Export ──  [Download certificate JSON]  sha256 77be…c2
```

### 7.4 Compatibility passport

The tuple that makes two points comparable. **Strict fields** (all must be equal): target, radix, x metric (name, unit, direction), y metric (name, unit, direction), `scope_kind`, `definition` (profile name), `evidence_class`. **Soft fields** (differences produce a visible note, not a block): checker fingerprint, database, job. The panel header always shows its passport as a labelled table. The API returns passports; the UI only compares strings for equality, never recomputes them.

---

## 8. Visualizations (U2)

### 8.1 Rules common to all charts

- **Technology.** Inline SVG built by `explorer/svg.js`. A `<canvas>` layer is permitted only for the *dominated-points cloud* when more than 1,500 points are plotted, with frontier points, references, selection and axes remaining SVG. No chart library, no CDN.
- **Safe SVG builder.** `svg(tag, attrs, children)` allows only the tags `svg g line path rect circle ellipse polygon polyline text title desc defs pattern clipPath marker use`, and only the attributes `x y x1 x2 y1 y2 cx cy r rx ry width height viewBox d points transform class fill stroke stroke-width stroke-dasharray stroke-linecap opacity text-anchor dominant-baseline role tabindex aria-* data-* id clip-path marker-start marker-end pattern*`. `href`, `xlink:href`, `style`, `on*` and any other attribute are rejected. Numeric attributes pass `Number.isFinite`. Text content is set via `textContent`. `use` may reference only same-document `#id`s the builder itself created.
- **Placement vs value.** Plot positions use floating point converted from exact strings with BigInt scaling (`10n ** 18n`, as in the current `chartNumber`). Displayed values come from the exact strings.
- **Tooltips.** Pointer hover and keyboard focus show the same tooltip (`role="tooltip"`, `aria-describedby` on the focused mark), containing id, exact values (expandable), scope and evidence badges. `Esc` dismisses. Tooltips are built from `textContent`.
- **Keyboard.** The chart is a `role="group"` with an accessible name. Marks use a roving tabindex: `Tab` enters the chart, arrow keys move to the nearest mark in that direction, `Enter` selects (opens the card), `Home`/`End` jump to the first/last mark by x.
- **Table alternative.** Every chart has a *Show data table* `<details>` with the same rows and exact values. This is the non-visual equivalent, not an afterthought.
- **Colour independence.** Series are distinguished by marker shape and dash pattern as well as hue. Reference = hollow marker. Dominated = hollow small marker. Selected = thicker ring.
- **Limits.** At most 2,000 points per plot. Beyond that, frontier points and references are always drawn; other points are aggregated in a density layer and the plot states *N non-frontier points not drawn individually*. Omission is always disclosed (G3).
- **Export.** *Download SVG* serializes the live SVG (already safe-built) with a title and passport; *Download CSV* of exact values from the data table.
- **Theming.** Strokes and fills use CSS custom properties (`stroke="var(--rule)"` via classes), so themes switch without redraw. In `forced-colors` mode strokes use `CanvasText`/`Highlight`.
- **Resize.** `ResizeObserver` redraws; chart heights: 340 px desktop, 270 px narrow; minimum 280 px width scroll region.
- **Reduced motion.** No animation. Transitions limited to opacity ≤ 150 ms and disabled under `prefers-reduced-motion`.

### 8.2 V1 — Compatible Pareto frontier

- **Data.** One frontier group of `frontiers`: passport, points (id, x and y enclosures as exact strings, `on_frontier`, `reference`, source), rigorous `segments` (pairs of ids), references.
- **Axes.** Both costs are minimized: lower is better. X title and unit from the passport (for the ln 2 joint profile: *Odd log-denominator rate · nats per precision bit*; Y: *Shifted binary depth · bits per precision bit*). Origin at 0, `axisStep` tick rule retained from the current code, tick labels in decimal with an *axis values are decimal approximations* note.
- **Marks.** Each point: filled circle for search points on the frontier, hollow circle for reference points, small hollow for non-frontier (dominance not rigorous), cross-hair whiskers spanning the exact enclosure on both axes (as the current dashboard). A *Show enclosure boxes* toggle draws the full rectangle `[x.lo, x.hi] × [y.lo, y.hi]` for the selected and hovered point.
- **Lines.** Only the API's rigorous dominance `segments` are drawn: dashed for search-only, solid for combined (existing semantics). The UI does not draw a staircase or shaded dominated region over midpoints, since that would imply more than the enclosures justify.
- **References.** Hollow marker or, for an interval reference with no second coordinate, a labelled band spanning the interval on the matching axis. Label: theorem id, *24-node reference* name, evidence badge.
- **Interaction.** Hover/focus tooltip; click selects (highlights the row in the coordinate table and opens the card). A legend lists search, reference, combined line, and the passport table.

### 8.3 V2 — Precision versus clearing depth

- **Data.** Points with `precision` (lower bound, binary digits or radix digits, exact) and `clearing_depth` (exact), plus the signed margin `precision − depth` as an enclosure.
- **Encoding.** X = clearing depth, Y = certified precision lower bound, both in the same unit (the passport enforces it). A diagonal *precision = clearing depth* line marks margin 0; points above have positive signed margin. Beneath, a *margin strip* (dot plot of signed margins sorted ascending). Whiskers show the enclosure; one-sided bounds (`[lower, None]`) draw an arrow on the open side, never a closed whisker.

### 8.4 V3 — Usable post-clearing window

- **Encoding.** Horizontal bar histogram over exact integer values of the window lower bound (finite measurement), one bar per integer value present, count labelled in the bar. Zero is shown and labelled. Bars link to `window_ge` filters. Badge: *Finite measurement (capped)*. No bar for unmeasured candidates; they are counted in a separate *No window recorded* line.

### 8.5 V4 — Search-domain coverage

- **Data.** Job `coverage`: `by_support_size` and `by_schedule_family`, each with total, completed, remaining.
- **Encoding.** Two horizontal stacked bars per group: *committed* and *remaining*, exact integers printed beside each bar (`1,234 / 5,000`). Share is shown as the printed fraction only, not as an emphasized percentage. A footnote states *Committed prefix of the enumeration; says nothing about mathematical completeness of the search question.* Incomplete states keep their badge (G3).

### 8.6 V5 — Digit and word frequencies

- **Width 1.** Bar chart of the `b` digit frequencies as `p/q`-labelled bars, with a dashed reference line at `1/b` labelled with its exact fraction. Bar heights from converted values, labels exact. A *deviation* mode plots `ν(d) − 1/b` as signed bars from a zero line with exact signed fractions in the table.
- **Width k ≥ 2.** For `b^k ≤ 256`: grid of tiles (rows = prefix, columns = last digit), each tile labelled with the word and an exact fraction in the data table; tiles use a single-hue lightness scale plus the numeric label, with a *uniform* mark for words at exactly `b^−k`. For larger widths: only the table, sorted by deviation, virtualized in 200-row pages with word search.
- **Badge.** *Exact law* or *Finite measurement (first N digits)*. Sum of exact frequencies is displayed as `Σ = 1` only when the exact sum equals 1.

### 8.7 V6 — Discrepancy enclosures

- **Data.** For each certificate: `D⁻` and `D⁺` as exact enclosures when certified limits; or `D_N` with `N` when only finite.
- **Encoding.** One row per certificate on a common 0–1 axis. The **limit lane** shows a thick bar from the lower endpoint of `D⁻` to the upper endpoint of `D⁺`, with thin whiskers marking the enclosure uncertainty of each endpoint. A marker at 0 is labelled *D⁺ = 0 ⇔ normal in this base*. A marker at 1 is labelled *maximum*. The **finite lane** (hatched background) shows single points `D_N` with `N`. A certificate appears in exactly one lane. Rows are grouped by target and radix and sorted by exact upper endpoint. Click opens the card.

### 8.8 V7 — Normality-order distribution

- **Encoding.** Small multiples, one per radix. Each is a bar chart of counts by integer order. Two separate charts per radix: *Exact order* and *Certified lower bound only*. Counts are exact integers on bars. Bars link to `exact_order_eq` / `order_lower_ge`.

### 8.9 V8 — Proof-accessibility breakdown

- **Data.** Per objective (the four in `proof_accessibility.OBJECTIVES`) counts of frontier rows by category.
- **Categories (mutually exclusive, evaluated in this order).** *Obstructed* (a barrier id is recorded: `barrier_ids` non-empty or a reflection-obstruction); else *Two or more open conditions*; else *One open condition*; else *All listed conditions verified*. The phrase *All listed conditions verified* means the recorded conditions for that objective are satisfied. It does not mean normality or any infinite statement is proved, and the chart note says so.
- **Encoding.** One horizontal 100%-width stacked bar per objective with exact counts inside segments, segment order fixed as above, single-hue neutral lightness steps plus distinct patterns (solid, dots, diagonal, cross-hatch). No red/green semantics (G4). Clicking a segment filters certificates by `objective` and `missing` count.
- **Clarity.** The `remaining_arithmetic_obligation` condition counts as an open condition. *Omitted entries* from the frontier report are printed as *N additional entries not shown* (G3).

### 8.10 V9 — Proof-obligation requirement diagram

- **Encoding.** For a selected objective, a left-to-right diagram: condition boxes (the objective's required conditions plus optional ones, optional dashed) → one *Objective conclusion* box. Each condition box carries a mark and word for its state (`verified`, `open`, `not applicable`, `not recorded`) and the verifying certificate's id when verified. On the Open problems detail page, a three-column variant: OP obligation → hypothesis name → count of linked certificates in each state. Layout is fixed per objective (computed once, not force-directed). It is a requirement diagram, not an implication proof graph. The legend says so.
- **A11y.** Rendered as a nested list in the data table alternative.

### 8.11 V10 — Database activity and certificate density

- **Encoding.** A small multiple per database: horizontal stacked bar of certificate counts by evidence label (exact counts), a sparkline of units committed per bucket (last 24 h / 7 d / all, buckets from the API), and a density matrix *target × adapter* with the count printed in every non-zero cell (single-hue steps, text always present). Locked or errored databases show their state instead of a chart.

### 8.12 V11 — Digit-state ring (SHOULD)

For periodic or rational laws with period ≤ 64, a ring of the digit cycle with labelled states and the exact stationary frequencies in the table. Larger periods show the table only. MAY be deferred to a later wave without failing U5.

---

## 9. Visual design system (U3)

### 9.1 Principles

Clean, restrained, consistent with the public research site (`scripts/site_theme.py`): one ink-blue accent, cool neutral surfaces, system fonts, evidence marks as typographic shapes, no ornament. The app is denser than the site, so UI text is sans at 15 px, headings use the site serif.

### 9.2 Tokens

Defined once on `:root`; dark values override under `@media (prefers-color-scheme: dark)` guarded by `:root:not([data-theme="light"])` and again under `:root[data-theme="dark"]`. `color-scheme: light dark`. `body` has an explicit `background`.

| Token | Light | Dark | Use |
|---|---|---|---|
| `--bg` | `#f7f8f9` | `#12171c` | page |
| `--surface` | `#ffffff` | `#1a2129` | cards, tables |
| `--sunken` | `#eceff2` | `#0d1115` | code, wells |
| `--fg` | `#18222c` | `#e3e8ed` | text |
| `--muted` | `#475563` | `#a3afbb` | secondary text |
| `--line` | `#d5dce2` | `#2b3540` | decorative dividers only |
| `--rule` | `#6e7c8a` | `#6b7885` | UI boundaries, axes (≥ 3:1) |
| `--accent` | `#0a5a8c` | `#7dc0e8` | links, primary, search series |
| `--accent-bg` | `#e3eff7` | `#142330` | selected rows, chips |
| `--ref` | `#8a4b00` | `#f0b266` | reference series |
| `--ok` / `--ok-bg` | `#17683a` / `#e4f3e9` | `#6fcf97` / `#16281e` | verified marks |
| `--bad` / `--bad-bg` | `#a32626` / `#fbeaea` | `#f29b9b` / `#2c1717` | errors, failed replay |
| `--warn` / `--warn-bg` | `#6b3500` / `#fbf0e0` | `#f0c48a` / `#241d12` | incomplete, stale |
| `--s3`, `--s4` | `#5b3a9a`, `#00717a` | `#b9a4f0`, `#5fd0d6` | extra series |

**Computed contrast** (WCAG 2.x relative luminance, computed in Wave I): light `--fg` on `--bg` 15.15, `--muted` on `--bg` 7.19, `--accent` on `--bg` 6.92, `--ref` on `--bg` 6.40, `--ok` on `--ok-bg` 5.94, `--bad` on `--bad-bg` 6.31, `--warn` on `--warn-bg` 8.73, `--rule` on `--bg` 4.02; dark `--fg` on `--bg` 14.62, `--muted` on `--bg` 8.07, `--accent` on `--bg` 9.08, `--ref` on `--bg` 9.67, `--ok` on `--ok-bg` 8.15, `--bad` on `--bad-bg` 8.00, `--warn` on `--warn-bg` 10.30, `--rule` on `--surface` 3.60. All text pairs ≥ 4.5:1, all chart strokes and control boundaries ≥ 3:1. Wave II MUST re-measure every shipped foreground/background pair and record the table (acceptance A-3). Colour-vision independence comes from redundant shape, dash and text encodings, not from a hue claim.

Spacing scale 4, 8, 12, 16, 24, 32, 48 px. Radius 4 px (controls), 8 px (panels). One shadow only (drawer).

### 9.3 Typography

- UI text: `system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif`, 15 px (0.9375 rem), line-height 1.5. Tables 14 px. Captions and tick labels never below 12 px.
- Headings: the public site serif stack (`Charter, "Bitstream Charter", "Iowan Old Style", "Sitka Text", Cambria, "Noto Serif", Georgia, serif`), `h1` 1.5 rem, `h2` 1.25 rem, `h3` 1.0625 rem, weight 600.
- Mathematics and identifiers: `ui-monospace, "Cascadia Mono", SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace`, `font-variant-numeric: tabular-nums slashed-zero`, `font-feature-settings: "zero"`, `overflow-wrap: anywhere`, `-webkit-text-size-adjust: 100%`.
- Numeric table columns: right-aligned, tabular figures. Fractions `p/q` are never wrapped inside an exact-value element except by `overflow-wrap`.
- Subscripts and superscripts in headings and labels via `<sub>`, `<sup>` (`D<sub>N</sub>`, `D<sup>+</sup>`), and Unicode inside monospace.

### 9.4 Math display and copy

- Exact rationals, identifiers and replay commands sit in monospace elements with a *Copy* control. Copying uses the stored exact string, not the displayed (possibly abbreviated) one.
- Formula text is selectable; `user-select: all` on code blocks.
- Display decimals follow G1.

### 9.5 Themes

Auto (follows `prefers-color-scheme`, default), Light, Dark. The toggle sets `data-theme` on `<html>` and stores the preference in `localStorage` inside try/catch, with the page fully functional if storage fails. A **blocking external** `theme-init.js` (≤ 1 KB, in `<head>`, no `defer`) applies the saved theme before first paint, because the CSP forbids inline scripts. Contrast pairs are verified in both themes.

### 9.6 Accessibility requirements (WCAG 2.2 AA)

| ID | Requirement |
|---|---|
| A11Y-1 | Landmarks as in 4.1; skip link first in tab order; one `h1` per view; heading order without gaps. |
| A11Y-2 | Every interactive element reachable and operable by keyboard; visible focus ring `2px solid var(--accent)`, offset 2 px, never removed; focus never trapped except in modal sheets, which return focus on close. |
| A11Y-3 | Targets ≥ 24×24 CSS px (WCAG 2.5.8) and primary controls ≥ 44 px on narrow. |
| A11Y-4 | Meaning never by colour alone: every status has text and a mark; every chart series has a shape or dash. |
| A11Y-5 | Dynamic updates announced via the polite live region (route change, results count, copy confirmations, reconnect); errors via the alert region. Rows are never replaced under keyboard focus without restoring focus. |
| A11Y-6 | Charts have names, descriptions and the data-table alternative (8.1). |
| A11Y-7 | Forms have visible labels, `aria-describedby` for hints and errors, error summary on submit failure with focus on the first error. |
| A11Y-8 | `prefers-reduced-motion`, `forced-colors`, and 200% zoom / text-spacing overrides respected (WCAG 1.4.4, 1.4.10, 1.4.12). |
| A11Y-9 | Tab pattern per ARIA APG (arrow keys, `aria-selected`, `aria-controls`). Sort headers are buttons with `aria-sort`. |
| A11Y-10 | Tooltips never carry information unavailable elsewhere (hover and focus parity, table alternative). |

Keyboard shortcuts MAY be offered (`/` focus search, `?` help, `Esc` close drawer) and are disabled while focus is in a text field.

### 9.7 Responsive behaviour

Breakpoints of 4.3. Plots keep a 4:3 minimum aspect ratio on narrow screens. Filter bars collapse to a *Filters (n)* disclosure on narrow. Tables become labelled card lists. Charts' data tables scroll horizontally inside labelled regions.

### 9.8 Glossary terms

The Explorer introduces no definition of its own. Its Term component reads `GET /api/v1/glossary` (or a static `glossary.json` generated from `docs/data/glossary.toml` by `W2-U`) and shows the entry's `term`, `notation`, `short`, `distinction`. Mapping used by the UI:

| UI term | Glossary slug |
|---|---|
| Pareto frontier | `pareto-frontier` |
| Usable window | `usable-observation-window` |
| Denominator rate | `denominator-rate` |
| Shifted depth | `shifted-denominator-depth` |
| Radix-supported depth | `radix-supported-denominator-depth` |
| Precision budget | `precision-budget` |
| Discrepancy `D⁻`, `D⁺` | `discrepancy` |
| Exact normality order | `exact-normality-order` |
| Normality through order k | `normality-through-order-k` |
| Finite digit statistics | `finite-digit-statistics` |
| Proof-accessibility frontier | `proof-accessibility-frontier` |
| Arithmetic balance | `arithmetic-balance` |
| Evidence labels | `kernel-verified`, `lean-supported-paper-proof`, `paper-proof`, `finite-certificate`, `conditional`, `external-input`, `open-evidence` |
| BC, BF, GF, BA ids | `benchmark-constants`, `benchmark-families`, `result-identifiers`, `barrier-identifiers` |

---

## 10. Performance (U4, client side)

| ID | Requirement |
|---|---|
| PERF-1 | Shell paints without data in ≤ 300 ms on loopback; total JS ≤ 200 KB uncompressed, CSS ≤ 60 KB, no build step. |
| PERF-2 | Overview issues at most 4 initial requests. Each view renders ≤ 200 table rows and ≤ 2,000 plotted points. |
| PERF-3 | Text filters are debounced 250 ms, minimum 2 characters, and cancel the in-flight request with `AbortController`. At most one request per resource is in flight (single-flight). A route change aborts the previous view's requests. |
| PERF-4 | Client-side pagination with a cursor stack: the UI keeps fetched pages for Back, requests at most `limit ≤ 200`, and never auto-fetches all pages. |
| PERF-5 | Polling only for visible live views (Overview, job lists, running-job detail). 5 s while a job is running, 15 s otherwise. Polling stops when `document.hidden` and resumes with an immediate refresh on `visibilitychange`. Errors back off 1.5, 3, 6, 12, 30 s (cap 30 s) with jitter. Conditional requests use `ETag`/`If-None-Match` where the API provides them. |
| PERF-6 | No polling of paged result sets. Newer data is signalled by snapshot id (3.5). |
| PERF-7 | Charts redraw on data or size change only. Long lists are not re-rendered when a poll returns an unchanged snapshot. |
| PERF-8 | During a heavy background search the UI uses only bounded, short read transactions through the API (never raw SQLite) and shows no main-thread task over 100 ms in the fixture run (acceptance A-9). |

---

## 11. API contract the UI requires (U4)

### 11.1 Conventions

- Base `/api/v1/`. JSON, UTF-8. All reads `GET`/`HEAD`. Exact rationals are strings. Integers beyond 2⁵³ are strings. Timestamps are ISO-8601 UTC strings (integer nanosecond values from SQLite are converted by the server).
- **Envelope.**

```json
{
  "api_version": "1",
  "snapshot": {"id": "…", "as_of": "2026-12-04T12:00:00Z", "databases": [{"id": "<64hex>", "checkpoint": "…"}]},
  "data": {},
  "page": {"limit": 50, "next_cursor": "…", "total": 37, "total_exact": true},
  "coverage": {"databases_scanned": 3, "databases_skipped": [{"id": "…", "name": "x.sqlite", "reason": "locked"}],
               "index": {"state": "fresh", "built_at": "…", "covers_snapshot": "…"}},
  "facets": {"adapter": [{"value": "rational-log", "count": 12}]},
  "warnings": []
}
```

- **Errors.** `{"error": {"code": "database_busy", "message": "…", "retry_after_ms": 1500, "last_good_snapshot": "…"}}` with HTTP status 400 (bad parameter), 403 (write not authorized), 404, 409 (ambiguous id), 422 (validation), 429 (admission limits), 503 (busy) and `Retry-After`. Messages are sanitized and contain no absolute paths or SQL text.
- **Caching.** The current `Cache-Control: no-store` stays on JSON for volatile data. Immutable resources (a certificate by id, export) MAY use `ETag` with `private, max-age=0, must-revalidate`.
- **Ordering.** Stable: the requested `sort` plus `id:asc`; keyset cursors; never offset pagination.
- **Exactness.** Filtering, sorting, dominance and facet counts are computed server-side on exact rationals. The UI never filters, sorts or ranks exact values itself.

### 11.2 Endpoints

| Route | Purpose | Required content |
|---|---|---|
| `GET /health` | Liveness, mode, limits | `status`, `mode` (`multi`, `single-job`), `capabilities` {`write`, `job_control`, `adapters[]`, `glossary`}, `limits` {`max_page`, `request`: {`memory_mib_max`, `disk_mib_max`, `workers_max`, `work_units_max`, `queue_depth`}}, `data_dir.display`, `index` state, `server_time`, `snapshot` |
| `GET /databases` | Inventory | per database: `id`, `name`, relative `path`, `size_bytes`, `mtime_ns`, `schema_version`, `journal_mode`, `access` (`read-only`), `state` (`ok`, `locked`, `error`, `legacy`), `counts` {`jobs`, `certificates`, `unresolved`}, `checkers[]` {`sha256`, `count`}, `last_committed_at`, `activity[]` buckets, sanitized `error` |
| `GET /jobs` | Job list | filters `db status incomplete adapter q`, row per 5.5 columns with `incomplete_count`, `resources` summary, `rolling_units_per_second`, `heartbeat_age_seconds`, `checker_sha256` |
| `GET /jobs/<db>/<job>` | Job detail | `status`, `stop_reason`, `detail`, `coverage` (`by_support_size`, `by_schedule_family`), `resources`, `provenance`, `suggested_resume_command` |
| `GET /jobs/<db>/<job>/incomplete` | Unresolved evaluations (paginated) | `work_unit_index`, `sub_rank`, `adapter`, `failure_reason`, `error_type`, `retry_status`, `input_exact`, `required_resource_exact`, `recorded_at` (when recorded); legacy receipts flagged |
| `GET /certificates` | Catalogue query | shared filters (3.4); row summary: `id`, `adapter`, `target`, `radix`, `evidence`, `scope_kind`, `verification`, `headline[]` (label, unit, scope, value or enclosure, form), `orders` {`lower`, `exact`}, `missing_hypotheses[]`, `theorem_ids[]`, `ids` {`bc`,`bf`,`op`,`gf`,`ba`}, `db`, `jobs[]`, `checker_sha256`, `committed_seq`; plus `facets`, `coverage`, `page` |
| `GET /certificates/<id>?db=` | Card | `card` (7.1 sections), `verification`, `provenance`, `replay` {`command`, `file_name`}, `sha256`, `conflict` list for ambiguous ids (409) |
| `GET /certificates/<id>/laws?width=&cursor=&limit=&sort=` | Word frequencies | `radix`, `width`, `words[]` {`word`, `frequency_exact`, `deviation_exact`, `kind` (`rational`/`algebraic`), `enclosure`}, `sum_exact`, `kind` (`exact_law`/`finite_measurement`, with `N`) |
| `GET /certificates/<id>/export` | Byte-identical stored certificate | `Content-Disposition: attachment; filename="<12hex>.json"`; `?bundle=1` adds card and provenance |
| `GET /frontiers?catalogue=1` | Available passports | `passports[]` with `id`, strict and soft fields, counts, sources |
| `GET /frontiers?passport=<id>&db=&job=&target=&radix=&references=1` | One frontier | `passport`, `sources[]`, `points[]` (exact x and y enclosures, `on_frontier`, `reference`, `source`, `evidence`, `support_size`), `segments`, `references[]` (theorem id, evidence, enclosure, `compatible_axes`), `comparisons[]`, `dominated_hidden` count |
| `GET /problems?kind=op|bc|bf&view=` | Catalogue; matrix | per 6.6; `view=matrix` returns obligation counts by state |
| `GET /problems/<id>` | Problem detail | all fields of 6.6, linked certificate count and ids |
| `GET /requests`, `GET /requests/<rid>` | Request list and status | `status`, timeline, linked job, dedupe notes |
| `POST /requests` (authorized-write only) | Submit search or control | body per 6.2 with `kind` (`search`, `pause`, `resume`, `cancel`); `?dry_run=1` returns validation, work-unit count, equivalent jobs |
| `GET /glossary` | Term definitions | entries from `docs/data/glossary.toml` |

### 11.3 Mode and defaults

The server starts read-only. Write routes return 403 (`write_disabled`) unless explicitly enabled by server configuration. The UI shows controls only when `capabilities.write` is true, and the server still validates every request.

### 11.4 Locked-database behaviour (UI contract)

A busy or locked database yields `503 database_busy` for that database and `state: "locked"` in the list; other databases keep serving. The UI keeps the last good data on screen marked *Stale · captured hh:mm:ss*, shows *Database <name> is locked by a writer. Showing last committed data. Retrying in n s.* in a `role="status"` banner with *Retry now*, backs off per PERF-5, and announces *Reconnected* when recovered. It never blanks a view or replaces it with a generic error.

### 11.5 Security requirements

| ID | Requirement |
|---|---|
| SEC-1 | Listener on `127.0.0.1` by default. Host header allowlist (`127.0.0.1`, `localhost`) retained for every request. Remote access only through an explicitly configured mechanism (SSH tunnel documented, as today). |
| SEC-2 | Responses carry: `Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`, `Cross-Origin-Resource-Policy: same-origin`. No inline script or style, so `style` attributes are never set via `setAttribute`; use classes and CSSOM (`el.style.setProperty`) only. |
| SEC-3 | Static assets from an explicit tuple of file names. No directory serving, no path parameters in asset routes. |
| SEC-4 | Every id parsed from a URL is validated against its regex before use. Every URL the UI builds from data uses `encodeURIComponent` and a fixed prefix. External links only `https:`, with `rel="noopener noreferrer"`. |
| SEC-5 | No `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval`, `new Function`, `setTimeout(string)`, `javascript:` or `data:` URLs, and no `on*` attributes or `style` strings anywhere in the Explorer's JS. A static test (A-5) enforces this. |
| SEC-6 | Zero external requests: no CDN, font, image or analytics host. `connect-src 'self'` backs it. A static test forbids `http(s)://` literals other than the SVG namespace and documentation URLs inside comments. |
| SEC-7 | All SQLite access read-only (`mode=ro`, `query_only`) through short transactions (Phase 44 safeguards retained). The UI never opens a database for writing and never triggers migration. |
| SEC-8 | Write routes (when enabled): bearer token entered by the user in a dialog and kept in `sessionStorage` only, never in a URL or `localStorage`; `Content-Type: application/json`; custom header `X-Explorer-Request: 1`; same-origin `Origin` check; `Idempotency-Key`; validated resource limits; deduplication; bounded queue depth; audit record. |
| SEC-9 | Error messages and displayed paths are sanitized. Absolute server paths appear only as the configured data-directory display label. |
| SEC-10 | The Explorer's assets are excluded from the public site build (`scripts/site.py build` output contains none of them). |

---

## 12. Frontend architecture

No framework and no build step. The Explorer is ES modules served from an explicit allowlist, loaded by one module script. `dashboard.html`, `dashboard.css` and `dashboard.js` keep their names and routes so `ASSETS` and existing tests stay valid; new files are added to the allowlist tuple.

```
scripts/arithmetic_engine/
  dashboard.html            shell and landmarks only (≤ 6 KB)
  dashboard.css             tokens, base, layout, components (≤ 60 KB)
  dashboard.js              bootstrap: imports explorer/*, starts router
  theme-init.js             blocking theme application (≤ 1 KB)
  explorer/
    api.js                  all fetches, v1 routes, legacy adapter, error normalisation
    router.js               hash router, query (de)serialisation, id validation
    state.js                per-view state, cursor stacks, snapshot ids
    dom.js                  el(), text(), safe attribute allowlist
    svg.js                  safe SVG builder (8.1)
    exact.js                BigInt rational helpers: compare, outward decimal rounding, plot conversion
    format.js               number, enclosure, units, dates
    copy.js  theme.js  poll.js  terms.js
    components/             badge chip table filterbar drawer banner metric card
    charts/                 axes pareto margin window coverage digits discrepancy orders proof-bars proof-graph activity state-ring
    views/                  overview jobs job-detail job-new certificates certificate frontiers laws problems problem
```

Pure modules (`router`, `exact`, `format`, `svg`) have no DOM dependency at import and are unit-testable with `node --test` where Node is present; otherwise the Python suite covers the same behaviour through fixtures (acceptance A-6).

Legacy modes (multi-database monitor, scoped job page, single-job `Dashboard`, `PublishedDashboard`, static snapshot) all keep working through `api.js`'s legacy adapter, which maps the old routes to the shapes the views expect.

---

## 13. Acceptance (U5)

### 13.1 Fixtures

Tests use only synthetic databases built from the engine's own writers. The owner's production databases (`ln2-grind.sqlite`, `log-multi.sqlite`, `theta-order3.sqlite`, `mixed-clocks.sqlite`) are never read by automated tests and are never modified; any manual demonstration uses a sealed `snapshot` copy and makes no assumption about their counts. Required fixture set:

| Fixture | Content |
|---|---|
| F-A ln 2 | ≥ 12 `rational-log` candidates for `BC-09`: some with `usable_post_clearing_window` 0, some > 0, one missing; combined-shifted-cost enclosures that lie below, overlap, above, and (finite measurement) are incompatible with the 24-node GF-265 reference `[467512/1000000, 467513/1000000]`; at least two checker fingerprints |
| F-B laws | `quadratic-digit-law` and `order-extension-synthesis` certificates over radices 2, 3 and 10 with exact orders 0, 1, 2, 3 and lower-bound-only entries; word-frequency tables of width ≥ 2; GF `theorem_ids` and `barrier_ids` |
| F-C theta | A theta job with ≥ 40 `incomplete_evaluations` (so pagination past 32 is exercised) whose `required_resource_json` records `max_half_period` needs; status `domain_enumerated_unevaluated`; one legacy `deferred_evaluations` row |
| F-D legacy | A schema-2 or schema-3 database in DELETE journal mode with legacy rows and no `incomplete_evaluations` table |
| F-E locked | A DELETE-mode database with an exclusive lock that the test can hold and release |
| F-F problems | A fixture problem registry with synthetic entries marked as fixtures (never real OP data), including one fully populated entry and one with absent optional fields |
| F-G large | 20,000 synthetic certificates for paging and latency |

### 13.2 The ten demonstrations

Each demonstration has a deep link (usable as the first navigation), an observable expectation, the API calls it must make, and an automated check. **Independent oracle** means the test recomputes the expected set from the raw stored certificate JSON using Python `Fraction`, not from the API or UI.

| # | Demonstration | Deep link / steps | Expected observable result | Automated check |
|---|---|---|---|---|
| 1 | Find all stored ln 2 candidates with a positive certified usable window | `#/certificates?target=BC-09&window_gt=0&sort=window:desc` (or Overview quick-jump *Positive usable window*) | List contains exactly the F-A `BC-09` certificates with `Fraction(usable_post_clearing_window) > 0`. Header shows the exact count, databases scanned and skipped. Every row shows the exact integer, *Finite measurement* badge and *Finite certificate* badge. Zero-window and unmeasured candidates are absent and counted in *No window recorded*. Changing `window_gt` to 1 narrows the set. Facet counts are consistent with the row total. | API test compares ids to the oracle. DOM test (preview) counts rows and reads `data-exact`. |
| 2 | Compare candidates against the 24-node reference | From demo 1 select *Compare with reference*, or `#/frontiers?passport=<combined-shifted>&references=1` | Reference band `[0.467512, 0.467513]` with fraction expand and `GF-265`, evidence and scope badges. Each candidate shows the API phrase: *below baseline*, *overlaps baseline*, *above baseline* or *different quantity or normalization*, matching the oracle's `compare_benchmarks` logic. Incompatible (finite) candidates draw no band and sit in a separate panel naming the differing field. | DOM invariant: every `svg[data-passport-id]` contains marks of one passport only. Comparison texts equal the oracle. |
| 3 | Find all candidates with exact normality order ≥ 2 | `#/laws?exact_order_ge=2` | Exactly the F-B certificates with exact order ≥ 2 (not lower-bound-only). Rows show radix, exact order, first non-uniform width = order + 1. Lower-bound-only certificates appear only in their own tab with a count. Opening a row shows the word-frequency table where the exact sum of displayed frequencies equals 1, frequencies equal `b^−k` for all widths ≤ the order, and at least one width-(order+1) word differs. | Oracle on raw JSON; Fraction sum over DOM `data-exact` values. |
| 4 | Find unresolved theta evaluations and their exact inputs | `#/jobs?incomplete=1&adapter=theta` → job → *Unresolved* tab | Count equals `incomplete_count`. The table pages past 32 rows (no truncation). Each row's **exact input** text equals the server's `encode(input_json)` for that DB row, and the exact required resource names the needed `max_half_period`. The job badge reads *Enumerated · N unevaluated* (not *Completed*). Legacy receipts are tagged. *Copy retry command* copies the documented `retry-incomplete` command for this job and nothing is executed. | API test vs direct SQLite read; DOM text equality. |
| 5 | Retrieve certificates associated with a specific GF theorem | `#/certificates?gf=GF-265` (or click a GF chip on a card) | Exactly the certificates whose result lists the id in `theorem_ids`; `ba` filter is separate. Theorem chip visible in each card. Browser Back from a card returns to the list with filters and scroll restored. Facet shows the count per theorem. | Oracle on `result.theorem_ids`. |
| 6 | Inspect a named OP problem and its linked internal results | `#/problems/<OP-id>` using the F-F fixture entry | Local-view banner present. Original statement, source, dates; four statuses as four separate fields, text exactly the fixture values; our strongest theorem and the exact difference; remaining obligation; related-id chips; linked certificate count equals `#/certificates?op=<OP-id>` result total; absent fields read *Not recorded*. The obligation table shows counts per state only. | API test vs fixture; DOM test for banner, field labels and absent-field text. Site-build test (SEC-10): no Explorer asset appears in the public site output. |
| 7 | Export and independently replay a selected certificate | Open any F-A card → *Download certificate JSON* → run the displayed command | Downloaded file bytes equal the stored certificate text; the card's SHA-256 equals the file's SHA-256; file name is the first 12 hex digits plus `.json`. The displayed `python3 scripts/arithmetic_research_engine.py verify <file>` runs in a separate process with no database access and exits 0 reporting a verified result. The card states the Explorer does not run replays. | Subprocess test. Optional negative case: a one-byte edit makes the CLI report failure; Wave II asserts the CLI's actual behaviour. |
| 8 | Submit and monitor a small bounded authorized search | Server started in authorized-write mode on a temporary database. `#/jobs/new` → fill a tiny `verify`-mode domain → *Check request* → submit | Dry run shows work-unit count and equivalent jobs. After submission the request timeline reaches a terminal state within 60 s, links to the new job, and its certificates appear in the explorer. A second identical submission reports *equivalent job exists* and creates no new job. An over-limit budget is rejected inline with the server maximum shown. Cancel stops at a committed checkpoint and the badge reads *Interrupted at checkpoint* or *Paused at checkpoint*. On a read-only server the form is absent and `POST /requests` returns 403. | Integration test with token, idempotency, limits, dedupe, cancel; negative read-only test. |
| 9 | Recover gracefully from a temporarily locked database | F-E: load Overview, hold the exclusive lock (busy timeout set small, for example 200 ms), trigger refresh, release the lock | Data already on screen stays, marked *Stale · captured hh:mm:ss*; banner names the database and shows a countdown; other databases keep updating; *Retry now* works; request intervals back off 1.5, 3, 6 s; when the lock is released the banner clears within one back-off interval and *Reconnected* is announced. A cold load during the lock shows that database as *locked* without a blank page. No uncaught console error. API returns 503 `database_busy` with `Retry-After`. | Integration test with scripted lock; DOM/console assertions. |
| 10 | Inspect a legacy Phase 43 database without changing it | F-D (or a sealed copy of a real Phase 43 file): `#/jobs` → job → card → export → frontier | A *Legacy schema N · read-only* badge. Fields the schema lacks read *Not recorded in schema N*. Verification reads *Fingerprint unavailable (legacy)* when applicable. No migration prompt. Before and after the session, the file's SHA-256 and mtime are identical and the directory listing is unchanged: no `-wal`, `-shm` or `-journal` file appears. | Hash/mtime/listing comparison; assertion that all connections opened `mode=ro`. |

### 13.3 Cross-cutting acceptance

| ID | Criterion | Method |
|---|---|---|
| A-1 | All six sections render their four states (loading, empty, error, partial) with fixtures. | DOM test per view |
| A-2 | Keyboard-only run of demonstrations 1, 3, 7: all steps possible, focus visible and logical, drawer returns focus, no keyboard trap outside modal sheets. | Manual script recorded in the implementation note |
| A-3 | Contrast: every shipped text and UI pair meets 4.5:1 and 3:1 respectively in light and dark; the measured table is recorded. | Script over the final CSS tokens |
| A-4 | Viewport matrix: 1440×900, 1024×768, 768×1024, 390×844, 320×640, each in light and dark, for all six sections. No horizontal page scroll (`scrollWidth ≤ clientWidth`), no clipped text, drawer behaves per 4.3. | Browser preview screenshots and DOM check |
| A-5 | Static security scan of Explorer JS/HTML/CSS: forbidden constructs of SEC-5 and SEC-6 absent; CSP header equals SEC-2; asset allowlist is an explicit tuple. | Python unit test |
| A-6 | Pure-module unit tests for `exact.js` (outward rounding with exact examples, rational comparison, very large integers), `router.js` (id validation, round-trip of every filter key), `svg.js` (rejects disallowed tags/attributes/values), `format.js`. | `node --test` where available; otherwise equivalent Python fixture tests |
| A-7 | XSS regression: a fixture row whose label, input, failure reason, theorem field and database name contain `<img src=x onerror=…>`, `"><script>`, `javascript:` and SVG payloads renders as literal text everywhere (list, card, tooltip, chart, error banner), and no script runs. | Browser test with a canary global |
| A-8 | Zero external requests in a full session of all six sections. | Network log from the preview browser |
| A-9 | Performance: with F-G, a filtered certificate query returns in ≤ 300 ms at P95 on the server; the UI renders a 200-row page in ≤ 100 ms; with a background search running there are no main-thread tasks over 100 ms in a scripted session; hidden tab produces 0 requests; Overview issues ≤ 4 initial requests. | Timing test and request counter |
| A-10 | Evidence integrity: no view merges evidence labels, scope kinds or incompatible passports; no occurrence of the words *score*, *percent proved*, *almost*, *close to proof* in any user-visible string. | DOM text scan plus string-table review |
| A-11 | Legacy routes and modes still pass the existing dashboard test suite (`scripts/test_arithmetic_dashboard.py`) and the redirect of 3.3. | Existing suite plus redirect test |
| A-12 | Cross-provider AI review of the implementation is recorded as such; the implementation note states it is not independent human peer review. | Note content |

### 13.4 Reporting

`W2-U` records, in its own implementation note, for each demonstration: fixture id, commands run, observed counts, screenshot paths, and pass or fail with evidence. A demonstration with a failing check is reported as failing, and a skipped check is reported as skipped with the reason.
