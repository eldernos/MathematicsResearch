# Phase 44 R2 — cross-provider adversarial engine and mathematics audit (`P44-Engine-Review-Sonnet`)

**Scope.** Every file introduced or modified by `b01ea99` (`P44-Engine-ResOps-Sol`) and `9fc178e` (`P44-Engine-ProdRepairs-Sol`): `scripts/arithmetic_engine/*`, `scripts/phase44_theta_extension_sol.py`, `scripts/test_arithmetic_*.py`, `docs/engine/*`, `notes/phase44/{engine-resource-ops.md,theta-extension-receipt.json,computational-research-handoff.md}`. Reviewed at `9fc178e` on a worktree branch.

**Evidence-label notice.** This is a cross-provider AI review (Claude Sonnet 5.5 reviewing code and notes written by an OpenAI-pool builder). **Cross-provider AI review is not independent human peer review.** Nothing here changes a registry status or a benchmark status.

**Non-interference.** I did not open, list or read `C:/Users/chaos/MathematicsResearch-arithmetic-engine` or any owner database. Every database I used was a private temporary file created by my own scripts. The only remote activity was a throw-away clone under `/tmp/p44-r2-sonnet*` on `hail` (a `git bundle` of this worktree) to run the Linux-only tests; it was deleted afterwards.

## Verdict: **Sound with repairs** — 0 Critical, 4 Moderate, 9 Minor

I attacked the checkpoint arithmetic, the lease and PID logic, the SQLite locking policy, the receipts, the pruning rules and the Theta receipt. I found no case where a candidate is dropped, duplicated or mis-counted, no way for `ops stop` to signal a non-engine process, and no false-positive theorem pruning. The Moderate items are an availability hazard (M1), evidence attribution (M2), a throughput regression (M3) and a state-healing gap (M4). All four have drop-in fixes below.

## 1. What I executed

| Check | Result |
|---|---|
| `python -B -m unittest discover -s scripts -p "test_arithmetic_*.py"` (Windows, local) | 73 tests, OK, 2 skipped (the Linux-only `procfs` and POSIX-signal tests) |
| Same command on `hail` (Linux, Python 3.14.4, kernel 7.0): clone of this worktree at `9fc178e` | **73 tests, OK, 0 skipped**, so the pidfd, `/proc` and SIGTERM paths executed |
| `python -B scripts/phase44_theta_extension_sol.py` | exit 0; stdout equals `notes/phase44/theta-extension-receipt.json` exactly |
| `PYTHONUTF8=1 python -B scripts/portal.py check --strict` | `Portal verified: 479 registered results, 386 Markdown files…`, exit 0 |
| Float audit of the Theta script (AST + `sys.setprofile` over the whole run) | no float literal, `float()`/`round()` call, `math` function or numeric `/`; zero `float` values returned by any Python or C call. The single AST `Div` hit (line 10) is `pathlib.Path / "notes/…"`. |
| Chunk/resume differential fuzz (`evaluate_chunk` chained exactly like the coordinator): 3 domains × both enumeration modes, 104 work units, 1,213 chunks, random and boundary byte budgets, resume at every returned rank | **0 differences** in candidate IDs, `Counter` stats or deferred counts versus an unconstrained run. Visit budget: a limit `V-1` that fails unchunked also fails chunked (no under-counting). No spurious `CertificateLimit`. |
| `exhaustive` versus `separated_cached`, per work unit, with common and mixed schedules and `zero_bands` | identical stats and identical certificate IDs |
| Theorem-prune differential: `phi-undilated-order`, all d ≤ 200,000, orders 2–5, against the checker | **0 false prunes**; the only d ≤ 200,000 with certified order ≥ 2 is 164,365 (order 2), not pruned at order 2 and pruned at order 3, matching GF-290(2) |
| Theorem-prune differential: `mixed-degree-word-law` (40 random streams, coefficients ≡ 0 mod d, including d = 1) and `euler-poly-operator` (d = 5, E and E³, 8 polynomials) | all pruned and all checker orders 0; **0 false prunes** |
| Schema compatibility: a v4 database rolled back to v3, v2 and v1, inspected with `status`/`report`/`query`/`jobs`, then re-upgraded with `migrate-db` | candidates, memberships and frontier rows byte-identical at each step; read-only commands never modified the copy |
| Execution-hash and checker-fingerprint reconstruction from git history | `PHASE44_CHECKPOINT_CHECKER` equals the checker hash at `b01ea99` and `7302c16`; the legacy execution hashes match `e781b02`/`a2922d0`/`7302c16`/`9a22456` and `b01ea99` |

## 2. Findings

### Moderate

**M1 — A long read in the default `DELETE` journal mode can starve the coordinator's commit and stop the run** (`store.py:462-475`, `sqlite_access.py:274-281,322-331`, `cli.py:239-247`, `docs/engine/operations.md` §"SQLite readers").
`Store.query` (and so `report`, `query`, `analyze`, `ops export-report`, the dashboard's `/api/analysis`) iterates a full-table `SELECT certificate FROM candidates` lazily inside one `BEGIN DEFERRED` transaction, so the read lock lasts for the whole scan. In `DELETE` mode a held SHARED lock blocks the writer's COMMIT. The writer waits `busy_timeout` four times (default 4 × 15 s plus backoff), then raises `database is locked`. `run_claimed_job` classifies any `OperationalError` whose code is not `SQLITE_FULL` as `interrupted/sqlite_error` (`cli.py:240-242`) and exits. I reproduced the failure with the repo's own `Store`/`connect` (busy timeout 500 ms): with a reader snapshot open, `delete` fails after 2.7 s with `database is locked`; `wal` commits in 0.0 s. No data is lost (the last commit is intact and resumable), but a scan longer than about one minute on a large database kills a healthy coordinator. The docs say "a reader can briefly delay a writer's commit", which the full-scan path does not honor. The audited requirement was that read transactions be short and that writers not wait on them.
*Drop-in fix A (bounded read pages; append-only tables make a rowid-bounded keyset scan consistent):*
```python
# store.py — replace Store.query
def query(self, limit, *, identity=None):
    wal = self.db.execute("PRAGMA journal_mode").fetchone()[0] == "wal"
    with snapshot(self.db):                     # short: capture the bound and the job list only
        if identity is None:
            bound = self.db.execute("SELECT COALESCE(MAX(rowid),0) FROM candidates").fetchone()[0]
            jobs = self.db.execute("SELECT id,config,cursor,total FROM jobs ORDER BY id").fetchall()
        else:
            bound = self.db.execute("SELECT COALESCE(MAX(rowid),0) FROM job_candidates WHERE job=?", (identity,)).fetchone()[0]
            jobs = self.db.execute("SELECT id,config,cursor,total FROM jobs WHERE id=?", (identity,)).fetchall()
            if not jobs:
                raise ValueError("unknown search job")
    def pages():
        last = 0
        while True:
            if identity is None:
                rows = self.db.execute("SELECT rowid,certificate FROM candidates WHERE rowid>? AND rowid<=? ORDER BY rowid LIMIT 512",
                                       (last, bound)).fetchall()
            else:
                rows = self.db.execute("""SELECT j.rowid,c.certificate FROM job_candidates j JOIN candidates c ON c.id=j.candidate
                    WHERE j.job=? AND j.rowid>? AND j.rowid<=? ORDER BY j.rowid LIMIT 512""", (identity, last, bound)).fetchall()
            if not rows:
                return
            last = rows[-1][0]
            yield from ((certificate,) for _, certificate in rows)   # lock released after each fetchall
    analysis = rankings(pages(), limit)
    analysis["coverage"] = {key: coverage(json.loads(config), cursor, total) for key, config, cursor, total in jobs}
    return analysis
```
(In WAL mode the original single-snapshot form is safe and keeps one global snapshot; keep it behind `if wal:`. Callers that already hold a snapshot, such as `report`, `export_report`, and `main` for `report`, should apply the same switch or the benefit is lost; `snapshot()` is re-entrant, so the outer read transaction in `export_report` and `cmd report` must also be skipped when `not wal`.)
*Drop-in fix B (coordinator tolerance — retry a busy publish instead of stopping):*
```python
# cli.py, around the publish call (materialise `deferred` so it can be replayed)
rows = [(unit, failure) for unit, chunk in enumerate(chunks, start) for failure in chunk[4]]
for attempt in range(6):
    try:
        committed = store.publish(identity, start, [(c, r) for c, r, _, _, _ in chunks], run_id=run_id,
                                  previous_offset=checkpoint[0], next_offset=offset, next_visits=visits,
                                  settings=settings, deferred=rows)
        break
    except sqlite3.OperationalError as error:
        if not is_busy(error) or attempt == 5:        # from .sqlite_access import is_busy
            raise
        control.check()
if not committed:
    raise ValueError("coordinator lost ownership of its committed checkpoint")
```
Also document in `operations.md` that exhaustive `query`/`export-report` against a live `DELETE`-mode job should run on a `snapshot` copy or after `--journal-mode wal`.

**M2 — Three theorem attributions do not match the registry statement they cite** (`search.py:85-102`, `discovery.py:52-60,358,459-481`).
- `phi-undilated-order` with v₂(ord_d 2) < 2 returns `theorem_ids=["GF-290"]` (`discovery.py:358`), yet its own hypothesis text cites "GF-272 odd- and twice-odd-order obstruction", and GF-272(3) is the registry item that states "exact order 1 … every odd-order or twice-odd-order denominator". GF-290(1) is stated only for 4 | ord. `theorem_prune` has the same split: its `valuation < 2` branch (`order > max(1, 2v−1)` with v ≤ 1) is a GF-272 consequence but is reported as `pruned_by_theorem:GF-290` (`search.py:92-94`). The v ≥ 2 half of that line is correctly GF-290(1).
- `euler-poly-operator` always reports `["GF-290"]`, but its exhaustive falling-factorial classifier and the E4.2 odd-radix-order branch (`discovery.py:429-481`) are the "falling-factorial enumeration decides every nonzero integer polynomial Euler operator" statement GF-272(4); only the E4.1 zero-row/d = 5 content is GF-290(4).
- `theorem_prune` returns `"GF-289"` for the all-coefficients-≡-0-mod-d branch (`search.py:97-101`). GF-289 states computability of exact word frequencies; the exclusion of order ≥ 2 is a corollary of the zero-row analysis inside that algorithm (all mass on `0^w` and `1^w`), not a registered obstruction. I verified the exclusion is **true** (differential test above), so this is an attribution defect, not a mathematical one.
Pruning thresholds themselves match the registry: `d ≤ 1,000,000` at order ≥ 3 is GF-290(3), whose registry scope labels it a finite-certificate scan (order 3 beyond 10⁶ is stated Open), so the report should say "finite-certificate scan" rather than imply a closed-form theorem.
*Drop-in fix.* Make theorem IDs per branch and report the evidence class with the prune.
```python
# discovery.py
def phase43_result(adapter, spec, *hypotheses, finite=False, missing=(), scope=None, theorems=None, **witness):
    return dict(status=..., mathematical_evidence=..., parameters=spec,
                theorem_ids=list(theorems or PHASE43_THEOREMS[adapter]), ...)
# phi early return (valuation < 2):               theorems=["GF-272"]
# euler E4.2 odd-order and falling-factorial:     theorems=["GF-272"]      (E4.1 / d=5 branches keep ["GF-290"])
# search.py theorem_prune:
#   v < 2 branch -> return "GF-272"; v >= 2 branch -> "GF-290"; d <= 10**6 at order>=3 -> "GF-290"
#   mixed-degree zero-row branch -> "GF-289"  and say in docs/engine/capabilities.md:
#   "pruned_by_theorem:GF-289 = exact zero-row word law (GF-289 algorithm), not a registry obstruction"
```
Note: editing these files changes the checker fingerprint (`815e7f68f109` at `9fc178e`) and the execution hash; do it before any production job is submitted under `9fc178e`, and re-record `PHASE44_CHECKPOINT_CHECKER` handling only if needed (it is unaffected, since the constant pins `b01ea99`).

**M3 — A single subdivision permanently reduces throughput to one work unit per batch, and that reduction is persisted** (`cli.py:112-114,210-213`).
After any chunked unit, `effective = 1` for the rest of the run, and the next resume re-applies `min(effective, prior["effective_batch_size"])` while the configured batch and `certificate_bytes` are unchanged. For a 10⁶-unit domain such as `ln2-grind` one oversize unit turns the remaining ~800,000 units into single-unit batches, one pool round-trip and one commit each. This is a throughput defect, not a correctness one (the existing test asserts `effective_batch_size == 1` at completion, which encodes the behavior).
*Drop-in fix (additive increase after clean batches, never past the configured batch):*
```python
# cli.py, after a successful publish where `not offset` and no downshift occurred in this iteration
clean += 1
if clean >= 8 and effective < args.batch and not checkpoint[0]:
    effective = min(args.batch, effective * 2)
    clean = 0
    settings = resource_settings(args, effective, recoveries, subdivisions)
# on any CertificateLimit/DeferredLimit/offset!=0:  clean = 0
# and at claim time, do not clamp to prior["effective_batch_size"] when prior["subdivision_count"]/["adaptive_recovery_count"] came from a different budget
```

**M4 — A fully evaluated job can be stranded in `interrupted` or `stale` and the suggested command does not heal it** (`cli.py:96`, `cli.py:141,166-177`, `store.py:111-113`).
`publish_retry` commits resolved receipts and updated stats but never touches `job_runtime.status`; only the final `store.stop(... terminal_status(stats) ...)` of the targeted branch does. If the coordinator dies after the last `publish_retry` and before that stop (SIGKILL, OOM kill, a lost stop write), the job is left `running` with a dead PID (`stale`) or `interrupted`. `run_job` then returns early on `remaining == 0` unless `--retry-unevaluated` is combined with unevaluated stats, so both `ops resume` and `ops resume --retry-unevaluated` are no-ops, and `suggested_resume_command` (store.py:111) keeps recommending exactly those. I reproduced the stranded state on a private database by completing a job and then setting `job_runtime.status='interrupted'` with direct SQL to model the lost stop write (I did not time a real kill in that window): both resume forms exit 3 and leave status `interrupted`. The state `completed` is thereby never reachable again for a mathematically complete job, which is the reverse of the conflation the audit asked about (`evaluation_completed` in the report is still correct because it is computed from stats).
*Drop-in fix:*
```python
# cli.py run_job
terminal = {"completed", "domain_enumerated_unevaluated"}
healing = remaining == 0 and job["status"] not in terminal
if not targeted and not remaining and not healing and not (args.retry_unevaluated and terminal_status(job["stats"]) != "completed"):
    ...return
...
run_claimed_job(store, identity, args, domain, job, record, registry, control, publish, targeted=targeted or healing)
```
(The existing targeted branch already ends with `store.stop(identity, run_id, terminal_status(...), ...)` when `start == domain.count`.)

### Minor

- **m1 — `theorem_prune` runs before candidate validation** (`search.py:462`). It raises `KeyError('d')` (euler, mixed-degree) or a bare `ValueError` for malformed grid candidates, whereas the adapters' own validation yields a recorded `invalid grid parameters`. In a `grid` job with `minimum_normality_order > 0` one malformed axis value aborts the coordinator (`coordinator_error`, job `interrupted`) instead of counting one invalid candidate. Verified directly: `theorem_prune("euler-poly-operator", {"kind":"E"}, 2)` raises `KeyError`. Fix: wrap the call in `try/except (KeyError, TypeError, ValueError): pruning = None` so the adapter reports the error.
- **m2 — `request_stop` can raise an uncaught `OverflowError`** on a corrupt registry PID (`ops.py:120`: `os.pidfd_open(10**30)`), aborting `ops stop --all` midway; `stop_jobs` catches only `ValueError/OSError/sqlite3.Error`. Add `OverflowError` to both `except` tuples. (Not exploitable: identity verification would refuse any such PID.)
- **m3 — `ops resume` discards earlier output on a later failure** (`ops.py:248-250`): when job *n* returns an unexpected code the function returns it without printing the reports already collected for jobs 1…n−1.
- **m4 — `ops resume` and `ps --clean` open a writable `Store`, which silently migrates the database** (`ops.py:94,234`; `store.py:174`). Documented for ordinary commands but not for `resume`; run `migrate-db` on a backup first, as the migration guide says.
- **m5 — `ingest` refuses a zero-length `-wal` sidecar** (`ingest.py:26-31`) left after a truncating checkpoint, although it holds no frames. The guard is correct and conservative for non-empty `-wal`/`-journal`/`-shm`; a zero-length `-wal` could be allowed after verifying `st_size == 0`.
- **m6 — The headline positive-window count and leaders are scoped to the finite `usable_post_clearing_window` metric** (`analysis.py:241,278-280`). Legendre certificates with a positive `post_clearing_window_floor_lower` (a certified lower bound, separate metric and scope) are ranked in their own table but not counted. State this scope next to the count in the reports.
- **m7 — `incomplete_records` and dashboards load every unresolved receipt, with its exact input JSON, into memory** (`store.py:26-34`, `dashboard.py:61-68`, `cli.py:143`). Fine at the observed scale (2 receipts), unbounded in principle; page it and cap the dashboard payload.
- **m8 — Frontier maintenance decodes every profile of a scope inside the write transaction** (`store.py:331-343`): O(F) JSON per candidate profile while the write lock is held. Not an evaluation, but long publishes starve heartbeats (publish writes one at commit, so the lease stays valid).
- **m9 — `stopped_for` pattern-matches error text** (`cli.py:77,80`: `"visit budget"`, `"timed out"`). Brittle if a message is reworded; prefer typed exceptions (`CertificateLimit` already is).

## 3. Per-checklist-item assessment

### 3.1 Resource-limit recovery and exact subdivision (`search.py`, `workers.py`, `store.py`, `resources.py`)
- **Completeness.** Chunk boundaries are exact preorder ranks. Subtree skipping (`rank + spans[k] − 1 ≤ after`), the resume index `first = max(0, (after − rank)//span)` and the per-target start `after // spans[0]` are correct on both divisible and non-divisible boundaries (I derived each; the fuzz hit every returned rank). Merging `enumeration` stats only at a commit, and dropping the leftover on an early return, means a resumed chunk re-counts exactly what was dropped (no loss, no double count). `committed_visits` equals the visit count of ranks ≤ `committed_rank`, so the per-unit visit budget is cumulative across chunks without drift (checked at the `V`/`V−1` threshold).
- **Atomicity.** `publish` commits cursor, stats, certificates, memberships, receipts and runtime row in one `BEGIN IMMEDIATE` transaction, fenced by `(cursor, sub_offset, run_id)`. A crash between worker return and publish discards the batch and recomputes it; certificate and membership inserts are `INSERT OR IGNORE`. `end = start + len(batches) − bool(next_offset)` correctly keeps the cursor on a partially committed unit; the resolution rule for CertificateLimit receipts compares `(length(sub_rank), sub_rank)` lexicographically, which is correct for decimal strings.
- **Indivisible certificate.** The single-candidate case raises `CertificateLimit` carrying `unit` and the exact candidate record (pickling preserves `__dict__`), `store.stop` records it with `failure=` and fences on the run ID, and the suggested command sets `certificate_bytes = size + 1`, `batch = 1` and a memory floor of ⌈8(size+1)/MiB⌉ per process, which satisfies the strict `consumed + size < byte_limit` test. The fuzz confirmed `CertificateLimit` is raised only when one certificate alone reaches the limit. The serialized certificate is built before the check, so the byte limit is enforced after allocation; the `RLIMIT_AS`/Job-Object cap bounds the overshoot and a `MemoryError` is recorded as an incomplete evaluation (acceptable; stated for completeness).
- **Findings:** M3 (throughput), M4 (state), m9.

### 3.2 Eight states, PID identity and `ops` (`runtime.py`, `ops.py`, `store.py`, `cli.py`, `dashboard.py`)
- **States.** All eight appear in the `job_runtime` CHECK; `stale` is derived (never stored by readers; `reconcile` persists it under a heartbeat/run-ID fence). `completed` versus `domain_enumerated_unevaluated` is computed from `stats` by `terminal_status` at publish time and for pre-runtime rows, and `job_record` exposes `domain_enumerated` and `evaluation_completed` as separate booleans, so enumeration is never reported as evaluation. The one gap is M4 (healing).
- **`ops stop`.** `assess` requires `host == HOST`, a recorded start token (`boot_id:starttime`, field 22 of `/proc/<pid>/stat`, parsed after the last `)`), exact `argv` equality, then `engine_invocation`, which resolves the script slot against the **recorded** cwd and requires `ENGINE`, the action, the database path and (for managed runs) `--job` and `--run-id`. `python3 my_app.py`, `python -c …`, a same-named decoy script in another directory and a recycled PID all fail at the start token, the argv comparison or the entry-point comparison. On Linux the signal goes through a pidfd opened **before** verification, so a PID recycled after the check cannot be signaled; the fallback and Windows use a cooperative `.stop` file with no signal. Zombies (`Z`/`X`) are treated as gone; `EACCES` yields `unavailable`, which refuses to signal and refuses to steal a lease. I confirmed the Linux paths by running the full suite on `hail`. Findings: m2 only.
- **`ops start/ps/dashboards/resume/export-report`.** `start` re-checks status, writes the log with `xb`, and falls back to the persisted `coordinator_run_id` when a short run has already exited; a lost claim race reports "did not register". Dead coordinators and stale PID files are handled by `ps --clean` (registry removed only when the identity is `gone`/`mismatch`; journal-recovery case mapped to `journal_recovery_required`). Multi-database export uses one read snapshot per database and refuses to overwrite an existing output. Findings: m3, m4.

### 3.3 SQLite concurrency, journal modes, compatibility
- Read-only inspection uses `?mode=ro` plus `PRAGMA query_only=ON`, a configurable busy timeout (bounded 0–60,000 ms), and four attempts with 25/50/100 ms backoff; reads of `report`/`jobs`/`ps`/`export-report` run in a single deferred transaction. Writer transactions (`claim`, `heartbeat`, `publish`, `stop`) are short and are never open across worker evaluation; CPU-heavy certification happens in worker processes and, for `ingest`, before `begin_publish`.
- `DELETE` is the default, and `WAL` is opt-in; `-wal`/`-shm` are included in the resource report and in the disk ceiling (`configure_disk`: one third of the budget for the main file in DELETE mode, frame and shm allowances in WAL mode, `begin_publish` checkpoint-then-recheck, `DiskBudget` when pinned). `snapshot` converts the backup to DELETE and attempts a TRUNCATE checkpoint of the source; `readonly(sealed=True)` refuses `-wal`, `-journal` and `-shm` before opening with `immutable=1`, so uncheckpointed frames can never be silently ignored.
- v1/v2/v3 databases are readable by current code without modification; upgrade and every rollback target round-tripped without data loss (§1). Rollback refuses while a coordinator is running, while receipts are unresolved, when sub-unit offsets exist, or when it would discard provenance.
- **Findings:** M1 (the main one), m4, m5.

### 3.4 Incomplete candidates, targeted retry and the Theta receipt
- `incomplete_evaluations` stores job, work-unit index, rank, input digest, exact input JSON, label, failure reason, error type, required-resource JSON, status and the stats key under a unique `(job, unit, COALESCE(rank,''))` index. `retry-incomplete` iterates only unresolved rows (plus legacy positions not already captured), re-evaluates just that candidate, adjusts the one counted stats key, and never advances the cursor; the retry for a Theta row injects `max_half_period` from the invocation or from the recorded cap.
- **`d = 1,001,155`**: 5 × 200,231, ord_{200231}(2) = 100,115, ord_d(2) = 400,460, half-period 200,230, drift 0, 200,230 × 400,460 = **80,184,105,800** oriented sites. **`d = 1,001,755`**: 5 × 200,351, local order 100,175, ord_d(2) = 400,700, half-period 200,350, drift 0, 200,350 × 400,700 = **80,280,245,000**. The script recomputes the orders by factorization, checks the exponent-cap non-peeling condition (5 ∤ ord_5(2) = 4 has no 5-valuation, whereas 5 | local order), builds the oriented head table, and compares byte-for-byte with the committed receipt. I additionally replayed both cases through the engine's own `phi_undilated_order_test` at `max_half_period = 250000`: radix order, half-period, drift, table size and the 1-, 2- and 3-bit tables equal the receipt; the default 200,000 cap raises the recorded `EvaluationLimit`; the 3→2→1-bit marginals are consistent and each table is complement-symmetric. Both give exact binary normality order **1** (one-bit counts equal, two-bit counts unequal), below the ceiling 3.
- **Scope.** The receipt cites GF-290, labels the table "Finite certificate" and the order conclusion "Paper proof", which matches how GF-290(1) (half-period forcing) and the finite table combine. Both denominators exceed 10⁶, the bound beyond which GF-290(3) states existence of an order-3 denominator is Open; the receipt neither claims nor contradicts that, adds no registry row and changes no benchmark. The two `d` are in the engine's enumeration domain but not in the registry statement, so describe them as "finite certificates under the GF-290 half-period mechanism", not as extensions of GF-290.
- **Findings:** m7 only.

### 3.5 Full-database queries, `theorem_ids`, pruning and `separated_cached`
- `Store.query` selects **every** stored candidate (not the frontier highlights) and streams it through `rankings`; `candidates_scanned`, per-checker-revision counts, positive-window count, signed precision-minus-clearing margins (kept as their own table with signed, possibly negative bounds), all eight objective tables (the table dict is pre-seeded with every objective), inline input parameters, benchmark comparisons and by-support/by-schedule coverage are all produced. Groups are keyed on objective, metric, unit, evidence class, scope, definition, direction, target and checker revision, so units, evidence and bounds are never mixed; ties are broken by candidate ID. The benchmark comparison is computed before the per-table leader truncation. See M1 for the lock-duration issue and m6 for the count's scope.
- **Registry coverage.** Every `GF-*` identifier appearing in `scripts/arithmetic_engine/*.py` exists in `docs/registry/GF.toml` (19 ids: 235, 251, 255, 257, 265, 269, 272, 274, 277, 278, 282, 283, 284, 287, 288, 289, 290, 297, 298). Statement/scope match: GF-289 (mixed-degree word law), GF-297/298 (increment doubling), GF-284 (Legendre windows), GF-283 (numerator recurrences for the ln 2 menus), GF-290(1),(3),(4) as noted. Mismatches are listed in M2.
- **Pruning cannot prune a valid case** in everything I could test: the phi valuation rule is conservative in the right direction (it uses the unpeeled odd core, whose order divisibility valuation is ≥ that of any peeled core, so it can only under-prune); the `d ≤ 10⁶` rule equals the GF-290(3) scan scope; the euler d = 5 rule holds for all tested polynomials and both kinds; the mixed-degree rule is sound because every head is 0 mod d and the exponents have degree ≥ 2 (enforced by the adapter). The theorem-prune code does not check the "nonzero polynomial" hypothesis for euler d = 5 (the adapter rejects zero polynomials separately); harmless.
- **`separated_cached` ≡ `exhaustive`**: the cache key is `(columns, order)` and omits the schedule, correctly, because the identity system is schedule-independent; the schedule-dependent zero-band rows are appended and re-reduced, and consistency is tested column-by-column (`any(row[k] for row in reduced[len(pivots):])`), which is invariant under the choice of row basis. Confirmed equal on IDs, counts, stats and chunk behavior.

## 4. Confirmed-correct claims (for the record)
The handoff note's seven GF-289 exclusions are exactly d ∈ {3,5,7,9,11,15,21} with `finite_head = 0` and the stream whose coefficients are multiples of 10,395 (every d divides 10,395 = 3³·5·7·11). The note's incident figures (2,048 of 2,048 units, 2,046 evaluated, 1,001,155 and 1,001,755 over the 200,000 cap) agree with the engine's recorded `EvaluationLimit` receipts reproduced above.

## 5. Limits of this review
No owner database was used; the production-scale behavior at 10⁶ units (M1, M3) is inferred from small reproductions plus code reading, not measured at scale. The Windows `windows_identity` path (PowerShell command-line read, 10 s timeout, `OpenProcess` handle) was reviewed statically and exercised only by the local test run. This is cross-provider AI review, not independent human peer review, and not a substitute for a human mathematical referee of GF-290 or GF-289.
