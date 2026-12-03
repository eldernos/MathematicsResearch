# R6 · Cross-provider engine audit of `W1-T-ProofAccessibility-Sol`

**Reviewer:** `R6-Review-TrackT-Sonnet` (Claude Sonnet 5.5). **Branch:** `t3/r6-review-track-t-sonnet` at `8edbd99`. **Audited commit:** `5034ca3`, read at the current tree, which also contains later repairs.

> **Cross-provider AI review is not independent human peer review.** This audit is a second automated reading and does not replace refereeing by a mathematician. It also does not change any registry or benchmark status.

**Non-interference:** I did not touch `C:/Users/chaos/MathematicsResearch-arithmetic-engine` or any owner database. All probes used throwaway SQLite files under the session scratchpad. I edited no code or documentation.

## Verdict

**ACCEPT WITH MODERATE REVISIONS.** I found no Critical defect. Every checked certificate replay path rejected tampering, the exact arithmetic paths contain no float or int/int division, and the broader log search matches exhaustive enumeration. The monitor binds to loopback only and opens databases read-only. The weaknesses are in proof-accessibility labelling, where the vector can overstate what a certificate proves. The deployment helper also strands its queue after a source update.

| Check | Result |
|---|---|
| `python -B -m unittest discover -s scripts -p "test_arithmetic_*.py"` | Ran 99 tests, OK, 2 skipped (the Linux-only signal and procfs tests). Matches the note. |
| `PYTHONUTF8=1 python -B scripts/portal.py check --strict` | Passed: 479 registered results, 389 Markdown files. |
| `git diff --check` | Exit 0. |
| `git status --short` before and after the audit | Clean. |

I did not run Hail, a browser rendering of the dashboard, or the systemd unit. The note's Hail result used a throwaway checkout "based on `ee11ad2`", not `5034ca3`. Later commits `458c179` and `8edbd99` changed the imported `phase44_order_extension_sol.py` and `phase44_wildcard_sol.py`, so the current checker fingerprint differs from the one the note tested.

## What I verified

### T2 · Proof-accessibility frontier

- **No scalar.** `proof_accessibility.py:94-128` compares only the tuple (verified set, missing set, obligation set, conclusion set) by inclusion. Costs such as bits, clearing depth and counts are never mixed in.
- **Scope separation.** `proof_accessibility.py:73-77` keys groups by target, subject hash, radix, starts, stride, offset, proof locator, evidence class, order and finite domain. Different radices, evidence classes or lengths never dominate each other.
- **Equal vectors.** Equal vectors give a multiplicity and the lexicographically least certificate ID.
- **User claims.** Unknown input keys such as `proof_conditions` are rejected by the field validators. Conditions come only from checker results.
- **Reporting paths.** `report`, `query` and `Store.report` carry `proof_accessibility_frontier`. The dashboard `/frontier` and `/analysis` routes carry it too. The dashboard UI renders it with `textContent`. `ops export-report` carries it in its JSON block (see m4).

### T3–T5 · Exactness and replay

- **Dynamic zero-float probe.**
  - I rewrote every `/` and `**` (including `/=` and `**=`) in the 7 Phase 44 modules to fail on float operands, int/int true division and negative-int powers.
  - I then ran the 11 in-process Phase 44 tests. They passed with zero hits. The modules were `phase44_arithmetic_balance_sol`, `phase44_order_extension_sol`, `phase44_wildcard_sol`, `arithmetic_engine.phase44`, `phase44_balance`, `log_nullspace` and `proof_accessibility`.
  - All `pow(...)` calls in them are modular.
- **Through order *k* versus exact order *k*.** `frequency_summary` (`phase44.py:98-104`) scans widths in ascending order. Exact order is reported only when a nonuniform word is witnessed at the next width, and otherwise only a lower bound is reported. The tests at `test_arithmetic_phase44.py:118-130` agree.
- **Power-radix transfer.** The `(aligned−1)·m+1` bound holds for every starting phase.
- **No promotion in the sieve.** `finite_family` (`phase44_balance.py:468-470`) always attaches an aggregate-law obligation. It never emits a local-law or lower-order-uniformity condition, so a favourable finite summand allocation is never promoted to aggregate normality. The sieve's labelling problems are about target identity and carry scope (M1 and M2 below), not aggregate normality.
- **Tamper fuzz on 9 certificates.** The set covered order-extension with a countermodel, uniform-forced, infeasible and rational cases, polynomial phase, balance (`ln2-taylor`, factorial pair), sieve with carry, and a log exclusion.
  - Leaf mutations: **1,676 tried, 1,658 rejected.** The 18 accepted all changed only `source_revision.revision` or `.dirty_scripts` (see m2).
  - Structural mutations (key deletion and type, empty, huge and null replacement, one third sampled, 4,439 tried): zero real tamper outside `source_revision`. Every accepted mutation either left the document unchanged or touched `source_revision`.
  - Rejections were `ValueError` apart from 33 `TypeError` and 4 `KeyError` (m7).

### T6 · `nullspace_cached`

- **Equivalence with exhaustive search.**
  - I used a 10-node alphabet with targets ln 2, ln 3 and ln 5.
  - For support sizes 2 (orders [0]), 3 (orders [0,1]) and 4 (orders [0,1]), the sets of `rational-log` certificates were identical in `exhaustive`, `separated_cached` and `nullspace_cached`. The sets had 18, 141 and 622 members.
  - Ranks were unique, and resuming from every sampled `after` cut-point reproduced exactly the ranks above the cut (0 mismatches).
  - Exclusions numbered 97, 409 and 102. Only the shipped 8-node example's exclusions were replayed, via the test.
- **Exhaustive mode preserved.** In exhaustive mode `first_rank = 0` and `root = 1 + i·spans[0]`, as before. `support[0] ≥ 0` is still allowed there, and `nullspace_cached` raises that minimum to 1.
- **Chamber cells.** `chamber_schedules` (`log_nullspace.py:13-32`) uses breakpoints `i/scale` for the clock scale `N` and band scales `1/t`, which match the actual cutoffs `⌊s·N⌋` and `⌊s/t⌋`. The cell count is bounded at 4,096.
- **Shipped example.** `phase44-broad-log-search.json` yields exactly 3 schedules, and the test replays all of its certificates, including the 8-node ones.

### T8–T9 · Monitor and deployment

- **Loopback.** `serve_dashboard` hard-codes `HTTPServer(("127.0.0.1", port))` (`dashboard.py:410`). The `Host` header must be `127.0.0.1` or `localhost` (`dashboard.py:329-332`), which blocks DNS rebinding. There is no CORS header.
- **Routes.** They are regex-limited to 64-hex IDs, SQL is parameterized, there is no `innerHTML`, and `POST` returns 501.
- **Read-only open.** All monitor connections use `connect(..., mode="ro")` with `PRAGMA query_only=ON` (`sqlite_access.py:47-60`), and `Store(read_only=True)` runs no migration. The test confirms the main-file bytes are unchanged and that a malformed file only produces an `error` row.
- **Launch helper.** I ran `phase44-launch.sh` under Git Bash on a throwaway DB with a `python3` shim. `submit` queued the 4 suite jobs, and `--max-tasks 1` committed 1 unit and exited 3. With no arguments it printed usage and exited 2. A dangling `--disk-mib` was rejected. The file mode is 100755.
- **Examples.** The suite test submits, runs, exports and verifies all 5 example configs.

## Findings

### Critical

None.

### Moderate

**M1. Template-assumed and external target identities are recorded as verified `exact_classical_target_identity`.**
- `phase44_balance.py:466-467` adds `exact_classical_target_identity` for any of `binary-ln2`, `ternary-ln2`, `binary-ln3`, `bc24`, `bc26` and `bbp-pi`. The adapter never checks that a series equals its constant; it only partitions the partial sum.
- For `bbp-pi`, `phase44_balance.py:471-472` records `target_identity_evidence = "External input"` only inside the witness.
- The profile that `profiles` builds (`proof_accessibility.py:53-54`, scope evidence at line 73-77) has scope evidence `Finite certificate`, `exact_classical_target_identity: verified`, target `pi` and the conclusion "exact identity with the stated target".
- I reproduced this: the `bbp-pi` certificate's `first_order_balance` and `carry_and_state_symmetry` profiles list the identity as verified, and the certificate has `mathematical_evidence = Finite certificate`.
- This breaks the label separation required by `AGENTS.md`, because an External-input identification appears in the frontier as verified.
- **Fix:**
  ```python
  # phase44_balance.py, finite_family: do not self-certify the target identity
  conditions = []
  ...
  # and carry the evidence class into the profile scope
  if spec["source"] in {"binary-ln2","ternary-ln2","binary-ln3","bc24","bc26","bbp-pi"}:
      witness["target_identity_evidence"] = "External input"
  ```
  Then, in `proof_accessibility.profiles`, add `IDENTITY` only when the checker verified it. Alternatively set `mathematical_evidence="External input"` for the identity portion by emitting a separate `identity_evidence` field in `scope`.

**M2. A submitted carry model is promoted into the classical target's scope, and evicts carry-free certificates.**
- `phase44_balance.py:476-479` adds `verified_first_order_carry_identity` and a conclusion whenever `carry` is present, but the carry anchor and summands are an arbitrary submitted rational model (`phase44_balance.py:370-379`).
- `profiles` keys the scope only by the source's target (`proof_accessibility.py:43-45`), here BC-09 for `binary-ln2`, and by cutoff. The carry model is not in the scope.
- I reproduced this with two `binary-ln2` cutoff-20 sieve certificates. One had no carry, and the other had an unrelated carry model on 1/7 and 2/9. The carry certificate became the only frontier entry in all four objectives, so the carry-free one was evicted.
- The shipped `phase44-finite-family-sieve.json` combines `binary-ln2` with a carry model on 1/3, 1/7 and −1/11, so the published example exhibits this.
- **Fix:** put the model in the scope:
  ```python
  # proof_accessibility.profiles, scope = dict(... )
  carry_model=(sha256(json.dumps(spec["carry"], sort_keys=True, separators=(",", ":")).encode()).hexdigest()
               if adapter == "finite-family-sieve" and "carry" in spec else None),
  ```
  Alternatively keep `CARRY` verified only when `spec["carry"]["anchor"]` is the series' own orbit.

**M3. Finite computations are labelled `exact_local_digit_law: verified`.**
- `ln2-taylor` (`phase44_balance.py:77-79`), `packet-budget` (line 121), `local-model` (line 144) and `state-groups` (line 160) all set the condition from finite prefix counts, an excess bound or a mismatch-tolerant transfer.
- `profiles("ln2-taylor", length=32)` shows `exact_local_digit_law` and `valid_actual_precision` verified for BC-09 under `first_order_balance`.
- The scope does keep `Finite certificate` and the finite length, and the open obligation stays recorded. But `docs/engine/README.md` states that a finite window and carry formula can coexist "while the limiting digit law remains open". The dashboard "Verified conditions" line does not agree with that sentence.
- **Fix:** either rename the vector entry for finite results, for example `finite_window_digit_count`, or emit `exact_local_digit_law` only for paper-proof kinds (`modular-reflection`, `factorial-pair-family`, `square-packet-family`). Add a test pinning `ln2-taylor` to an `open` law.

**M4. A source update strands the launch helper and the systemd service.**
- `phase44-launch.sh:31-32` re-runs `submit` on every start. `submit` is `INSERT OR IGNORE` keyed by source and config hash, so a changed checkout queues new jobs under the new checker.
- `run` then takes every pending job in priority order (`cli.py:473-481`). The old job fails `cli.py:91` ("resume requires the registered search and checker source") and the command exits 2 before reaching the new jobs.
- I reproduced this on a scratch DB by patching `fingerprint` after the first suite submit. `arithmetic-engine@.service` has no `Restart=`, and a restart would fail the same way.
- **Fix:** run only the freshly submitted jobs.
  ```sh
  jobs=$(python3 -B "$engine" submit "$database" "$config" --disk-mib "$disk_mib" |
         python3 -c 'import json,sys; d=json.load(sys.stdin); print(*[j["job"] for j in d.get("jobs",[d])])')
  for job in $jobs; do
      python3 -B "$engine" run "$database" --job "$job" "$@" || exit $?
  done
  ```
  Keep `exec` for the last job and document that old-checker jobs resume only on their recorded source.

**M5. The Phase 44 zero-float source test is weaker than the repository standard.**
- `test_arithmetic_phase44.py:47-62` rejects only float and complex literals and names.
- `research_tools.audit_zero_float` (`research_tools.py:461-506`) also forbids true division, unchecked powers, `round`, `getattr`, `eval`, `from_float` and similar.
- The Phase 44 modules contain 40 true-division sites (19, 9, 4, 5, 3 across the five modules that have any) and many variable-exponent `**` sites. All are currently Fraction-safe by my dynamic probe, but nothing keeps them so.
- **Fix:** add the probe as a permanent test. Rewrite each `/` and `**` through a checker that raises on float operands, int/int division and negative-int powers (about 40 lines using `ast.NodeTransformer` and a `SourceFileLoader.source_to_code` override). Run `Phase44Tests` under it, and also call `audit_zero_float` with a Fraction-aware exception list.

### Minor

- **m1. "Read-only" monitor still creates SQLite sidecars.**
  - `dashboard.py:164,289,304` open with `mode=ro`. On a cleanly closed WAL-mode database with no `-wal` or `-shm` file, a listing created `w.sqlite-wal` and `w.sqlite-shm` in the monitored directory. The main file's bytes and mtime were unchanged.
  - A reader also pins the WAL against checkpointing. The test at `test_arithmetic_phase44.py:326` compares only `.sqlite` and `.db` bytes.
  - **Fix:** state this in `operations.md`, and extend the test to assert the directory listing for delete-mode databases.
- **m2. `source_revision.revision` and `dirty_scripts` are unauthenticated metadata.** `verifier.py:206-208` checks only form. This is a provenance field, not a mathematical one, and should be documented as such.
- **m3. Frontier size is unbounded and ignores `--limit`.**
  - Anonymous adapters get a per-spec subject hash (`proof_accessibility.py:48-50`), so each certificate contributes four rows.
  - `analysis.py:280` returns `frontier.rows()` whole, and the dashboard JSON-stringifies every row on each poll (`dashboard.js:272-275`).
  - **Fix:** apply `limit` per objective and report the omitted count.
- **m4. `ops export-report` Markdown shows a bare entry count.** `ops.py:278` sums incomparable objectives and scopes into one number. The full vectors are present only in the JSON block. Print per-objective counts.
- **m5. The legacy `quality` scalar orders report highlights across evidence classes and radices.** `store.py:408-411,586` takes `max(exact_normality_order, word_uniformity_order_lower, marginals)` and omits `normality_order_lower`, which Phase 44 emits. It is labelled descriptive, but the label should say it is not a proof ranking.
- **m6. `certify()` does not refuse Phase 44 adapters under a compatible checker.** `verifier.py:83` versus `:97`, with `cli.py:91` admitting jobs on `PHASE44_BASE_CHECKER`. This is reachable only from a hand-built database, because `certify_recorded` rejects the result on replay. Add the same guard to `certify`.
- **m7. Malformed witnesses raise raw `KeyError` or `TypeError`.** `verifier.py:211-212` indexes `certificate["result"]["witness"]["solver_receipt"]` unchecked. The CLI catches these, but the message is unhelpful.
- **m8. `schedule_groups` cells cover finite floors, not slope-dependent asymptotics.** `chamber_schedules` picks the left endpoint. Fields such as `actual_precision_slope_established` (`math_adapters.py:336`) depend on the slope itself. Add one sentence to `capabilities.md` that the cell representative's asymptotic rates do not transfer to other slopes in the cell.
- **m9. The dashboard is single-threaded and lists every database on every request.** `dashboard.py:284-295,410`. A slow client or a large directory delays all polls. It is loopback-only, so the risk is low.

## Recommended order

1. M2 and M1, which change what the front-page frontier asserts.
2. M3.
3. M4.
4. M5 (turn the probe into a permanent test).
5. The minor items as time allows.
