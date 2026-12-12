# Phase 63 Wave I Cross-Provider Read-Only Hail Audit (`R1-H-HailEngine-Neon`)

**Verdict:** `Accept with minor fixes`

Cross-provider AI review is internal review, not independent human peer review.

## Audit Metadata

| Field | Value |
| --- | --- |
| Review ID | `R1-H-HailEngine-Neon` |
| Reviewer model / provider | Gemini 4 Neon (XHigh) (Google Antigravity harness in T3 Code) |
| Audit date (UTC) | `2026-12-12T17:58Z` |
| Repository & branch | `eldernos/MathematicsResearch` · `research/phase-63-classical-digit-distribution` |
| Base revision (`HEAD`) | `03e83e6d96c58511c3ecadd76b2fac546b3adad3` |
| Remote host audited (read-only) | `Hail` (`~/NormalityRuns/phase63/`, `~/NormalityRuns/phase61/`, `~/NormalityRuns/phase62/`, `~/arithmetic-research-explorer`) |
| Audited repository files | `notes/phase63/search-runs.md`, `scripts/phase63_hail_worker.py` |
| Remote modifications performed | None (strictly read-only; zero writes to snapshots, checkpoints, manifests, or receipts) |
| Git commits created | None |

## Executive Summary

All four Phase 63 Wave I bounded finite-certificate runs (`p63-quad`, `p63-ln2`, `p63-pi`, `p63-e`) pass independent read-only Hail state inspection, integrity verification, AST auditing, catalogue-card verification, and bounded dual-mode (`python3 -I -B` and `python3 -I -B -O`) replay with zero discrepancies across all 63 recorded SHA-256 hashes (including all 13 intact Phase 61/62 prior seals and all archived attempt 1/2 artifacts). Zero live Phase 63 or search worker processes were running before or after replay, zero permanent benchmark statuses were modified, and all negative empirical outcomes (Track A dyadic bin failure, Track B strict-separation failure against both controls, Track G literal inverse-gate failure, and archived attempt 1/2 failures) are reported honestly under strict `Finite certificate` / `Open` / `Kernel-verified` labels.

No **Critical** or **Major** defects were found. Two **Minor** documentation/representation clarifications (an unstated `B_T` inverse inequality listed in `search-runs.md` for Track G that is not separately checked in the worker, and non-ascending `[W(e_lo), W(e_hi)]` endpoint ordering in `p63-e` `W_bounds` outputs) and four **Nits** are itemized below. None require recomputation on Hail or changes to any sealed snapshot.

---

## Itemized Findings

### Critical
None.

### Major
None.

### Minor

1. **`M1` — Unstated `B_T` inverse inequality described as a third worker check in `notes/phase63/search-runs.md` (lines 27 and 89) vs `scripts/phase63_hail_worker.py` (lines 635–639) and `manifests/p63-e.json`.**
   - *Observation:* Line 27 of `notes/phase63/search-runs.md` states that under `2M < T - 1` and `(b^(M+1) + 1) b ell < 1`, the job checks *"the original inverse bound A_s <= b^(2+M+h) ell, the exact power form of the stated B_T inequality, and the sharper A_s(b^(t-s) - 1) <= b^s(b - 1) ell."* Line 89 states *"both inverse inequalities passed"* (two, not three) and *"The inverse test uses the exact cancellation b^(2B_T) b^(-2u) = b^(2M)/T for u = T ell and uses no numerical logarithm."*
   - *Code & manifest evidence:* Neither `manifests/p63-e.json` nor `scripts/phase63_hail_worker.py` mentions `B_T`, `u`, or `b^(2M)/T`; `window()` (lines 635–639) executes exactly two inverse checks (`distances[s][k] <= base**(2+missing+left_h)*ell[k]` and `distances[s][k]*(base**(last-s)-1) <= base**s*(base-1)*ell[k]`). While `b^(2B_T) b^(-2T ell) = b^(2M)/T` algebraically reduces `A_s <= sqrt(T) b^(2+h+B_T-T ell) ell` to the first inequality `A_s <= b^(2+M+h) ell`, the `B_T` inequality itself is never stated in `search-runs.md`, creating an apparent mismatch between the three listed checks on line 27 and the two checks in line 89, the manifest, and the worker.
   - *Recommended fix:* Edit `notes/phase63/search-runs.md` (lines 27 and 89) to either state the `B_T` inverse inequality explicitly and explain that the exact cancellation `b^(2B_T) b^(-2u) = b^(2M)/T` reduces it identically to the first checked inequality `A_s <= b^(2+M+h) ell`, or drop the third clause so the ledger matches the two checks in `manifests/p63-e.json`.

2. **`M2` — Non-ascending endpoint ordering in `W_bounds` and `W_bounds_at_last_T` for `p63-e` (`scripts/phase63_hail_worker.py`, line 644).**
   - *Observation:* `window()` emits `"W_bounds": [str(Fraction(v, den)) for v in w]`, where `w = (W(e_lo), W(e_hi))` preserves input-enclosure endpoint order rather than ascending `[min(w), max(w)]` order. Whenever the minimizing arc `(i, j)` has `n_j < n_i`, `ell(x)` has negative slope `b^(n_j) - b^(n_i) < 0` in `x`, yielding `W(e_lo) > W(e_hi)`. Direct inspection of `snapshots/p63-e.sqlite` and `receipts/p63-e.packet.json` confirmed inverted pairs (`W_bounds[0] > W_bounds[1]`) in **32 of 56** literal `e` windows (`17/32` discovery, `15/24` holdout) and **11 of 16** summary `W_bounds_at_last_T` entries (discovery bases `2, 3, 8, 9, 12`; holdout bases `3, 4, 8, 9, 10, 12`), while all 56 exact rational controls have `W_bounds[0] == W_bounds[1]`.
   - *Mathematical impact:* None on certificate validity. Every candidate arc cost `W_{i,j}(x)`, arc length `ell(x)`, and certified single-linear-piece `A_p(x)` is affine in `x` on `[e_lo, e_hi]`, so verifying `best[1] == right_min` and both forward and inverse inequalities at `k in {0, 1}` is mathematically necessary and sufficient across the entire enclosure regardless of slope sign; `min(ell)`/`max(ell)` and `min(pair)`/`max(pair)` are properly used for the inverse gate and scaled floor.
   - *Recommended fix:* Note in `notes/phase63/search-runs.md` (line 89) that `W_bounds` stores `[W(e_lo), W(e_hi)]` (unordered endpoints of the affine image); do not modify sealed Phase 63 snapshots. In future phases, emit `[min(w), max(w)]` so JSON consumers can assume ascending intervals.

### Nit

1. **`N1` — Mixed path roots in `receipts/catalogue.sha256`:** The checksum file lists 21 bare filenames relative to `manifests/` alongside 2 absolute paths under `receipts/` (`BC-08-replay.json`, `BC-09-replay.json`). Running `sha256sum -c receipts/catalogue.sha256` from `~/NormalityRuns/phase63` fails on the 21 manifest paths; running `(cd manifests && sha256sum -c ../receipts/catalogue.sha256)` passes all 23 entries.
2. **`N2` — Imprecise paraphrase of `theta-order3.sqlite` job status in `notes/phase63/search-runs.md` (line 41):** Describing job `76bf9e8e...` as *"one enumerated but unevaluated job at 2,048/2,048"* mirrors the raw engine status enum `domain_enumerated_unevaluated`, whereas `catalogue.json` and `catalogue-jobs.json` show 2,046 candidates evaluated and 2 incomplete evaluations (`"theta half-period exceeds 200000 rows": 2`), causing `evaluation_completed: false`. Adding a short parenthetical would clarify that 2,046 of 2,048 were evaluated.
3. **`N3` — Defensive hardening opportunities in `scripts/phase63_hail_worker.py` (for future workers):**
   - `audit()` (lines 79–110) rejects all 22 negative fixtures and our independent AST check confirmed 0 inexact operations in the worker (including 0 negative exponents across all 34 `**` operations and 0 `pow()` calls). Future workers could also explicitly reject negative `ast.Pow` exponents, `pow`, `round`, `operator.truediv`, and `decimal`.
   - `certified_cell()` (lines 157–161) relies on callers passing ascending intervals `lo <= hi` (verified true at all 6 call sites in the final worker); adding `require(lo <= hi, "reversed interval")` inside `certified_cell()` itself would catch reversed-enclosure bugs (like `attempt1` `p63-pi`) immediately.
4. **`N4` — Minor prose & census-receipt polish:**
   - `notes/phase63/search-runs.md` line 72: *"The exact smaller literal exception count over the three modes"* reads better as *"smallest"*.
   - `receipts/processes.entry.txt` and `receipts/processes.exit.txt` are 0-byte files (zero matching search worker lines); including a UTC timestamp and `ps` filter header in future census receipts makes zero-match captures self-documenting.

---

## Detailed Checklist Verification

### 1. SSH `hail` Read-Only State, Caps, Restart Receipts & Seals

- **Live process census:** `ps -u eldernos` verified **0** live Phase 63 workers, `launch-wave1.sh` runners, prior-phase workers, or engine writer commands both before and after our replay. Only the owner's read-only bubblewrapped `arithmetic_research_engine.py dashboard --no-allow-requests` and unrelated Lean/system processes were running.
- **Resource & persistence caps:** Verified in `manifests/launch-wave1.sh`, all four `manifests/p63-*.json` (all mode `0444`), and `scripts/phase63_hail_worker.py`:
  - Pinning: 1 logical CPU per job (`p63-quad`: CPU 8, `p63-ln2`: CPU 7, `p63-pi`: CPU 6, `p63-e`: CPU 9), enforced by both `taskset -c` and `os.sched_getaffinity(0) == {cpu}`.
  - Priority & limits: `nice -n 10` (checked via `os.getpriority`), `timeout -k 5s 80s`, `prlimit --cpu=75:75 --as=536870912:536870912 --fsize=33554432:33554432` (re-clamped inside the worker via `resource.setrlimit`).
  - SQLite & locking: `PRAGMA page_size=4096`, `PRAGMA max_page_count=4096`, `PRAGMA journal_mode=DELETE`, `PRAGMA synchronous=FULL`, non-blocking exclusive `fcntl.flock` on `writer.lock`, atomic heartbeat replacement via `heartbeat.tmp -> heartbeat.json`, and mode-`0444` immutable backup published via `os.link`.
- **Restart/resume receipts:** Verified all 4 `receipts/p63-*.restart.json` and `receipts/final-audit.json` (`d0814b6307ff37fcbee8fbce652996949e0b1fb318d05ac75cf276603932450f`):
  - `p63-quad`: PID `2557475 -> 2557497`, discovery retained (`bc8fd545...`, `930,784,730 ns`), holdout committed (`347880ed...`, `2,185,797,756 ns`).
  - `p63-ln2`: PID `2557715 -> 2557718`, discovery retained (`acc18365...`, `70,044,520 ns`), holdout committed (`6629d9b6...`, `11,761,993,988 ns`).
  - `p63-pi`: PID `2558099 -> 2558140`, discovery retained (`6c69addc...`, `272,308,249 ns`), holdout committed (`8347421d...`, `1,528,845,133 ns`).
  - `p63-e`: PID `2558290 -> 2558298`, discovery retained (`25c94c37...`, `44,083,369 ns`), holdout committed (`f3c58ddb...`, `496,918,701 ns`).
  - Also verified `receipts/heartbeats.observed.txt` (`2026-12-12T17:49:05Z`) and `receipts/attempt1/heartbeats.observed.txt` (`2026-12-12T17:44:09Z`, in-progress `packet-2187`).
- **Phase 63 snapshots:** All 4 sealed snapshots have mode `0444`, pass immutable `PRAGMA integrity_check == [("ok",)]`, contain `metadata=1` and `stage=2` rows, use `page_size=4096` with `page_count` in `{20, 241, 28, 42} <= 4096`, and match `receipts/<job>.sha256` and `notes/phase63/search-runs.md` byte-for-byte.
- **SQLite detail cross-check against `search-runs.md`:**
  - `p63-quad`: all 260 genuine cuts (`65 × 2 roots × 2 splits`) satisfy `qualifies=True`, `G=1`, `G_long=1`, `bins=[[5,1]]`, `failed_bins=[5]`, `gate_disagreements=0`, `budget_pass=True`. BA-285 and prefix-splice control weights (`856`/`2,037` and `855`/`2,036`), signed-zero weights (`0` vs `1`/`0`), and exits (`(3,2,2)`, `(1,1,1)`, `(10,-4,5)`, `(8,5,4)`) match exactly.
  - `p63-ln2`: common-packet moments `(467, 843, 735)` vs `(484, 822, 790)` vs `(322, 0, 1288)` at `q=81` and `(4345, 7153, 7365)` vs `(4372, 7302, 7270)` vs `(2914, 0, 11656)` at `q=729`, minimum literal exception counts (`231` and `2,106`), and odd-part-9 tallies (`35/80`, `4`, `80/80`; `379/728`, `1`, `728/728`) match exactly.
  - `p63-pi`: guarded rows (`17, 77, 146` and `202, 250, 299, 335`), even-row parity counts (`47`/`49` and `46`/`50`), `0` BBP/Machin crossings, and BA-278 control counts (`0` odd quotients, `0` guarded even rows, `4`/`1` crossing pairs, `0` Machin clearances) match exactly.
  - `p63-e`: 56 literal windows, 2,944 forward starting offsets, `0` literal inverse triggers, 56 passing near-fixed rational controls, `0` starts below `2(b-1)A_p >= 5`, and all 16 discovery/holdout `M` min–max ranges match exactly.
- **13 prior Phase 61/62 seals:** All 13 snapshots under `~/NormalityRuns/phase61/snapshots/` (4) and `~/NormalityRuns/phase62/snapshots/` (9) verified on disk: mode `0444`, immutable `PRAGMA integrity_check == [("ok",)]`, byte-identical `receipts/prior-seals.entry.json` and `receipts/prior-seals.exit.json` (`b56562a688b7c4cbd236f98663bb65b09779a3db55eb23bb4b66ed43e2d08e7d`), and 13/13 SHA-256 matches.
- **Archived attempts (`attempt1/` and `attempt2/`):** Verified all 20 archived SHA-256 hashes (2 archived workers, 8 manifests, 5 mode-`0444` integrity-checked snapshots, 5 restart receipts) and inspected archived `.stderr` tracebacks, confirming exact correspondence with `notes/phase63/search-runs.md` lines 33–35 (`ValueError: sharp rational fixture` in `attempt1/p63-e.holdout.stderr`, `ValueError: unresolved floor interval` in `attempt1/p63-pi.discovery.stderr` and `attempt2/p63-pi.discovery.stderr`).
- **Complete hash audit:** **63/63** SHA-256 digests recorded across `notes/phase63/search-runs.md` matched actual files on Hail (`0` mismatches).

### 2. Catalogue Card Audit (`--local` Shared SQLite Inventory)

- Owner CLI checkout at `~/arithmetic-research-explorer` verified at commit `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d`.
- Verified `manifests/catalogue.json` (`ln2-grind.sqlite`: 14,931; `log-multi.sqlite`: 43,264; `mixed-clocks.sqlite`: 800; `smoke.sqlite`: 24; `theta-order3.sqlite`: 2,046), `manifests/catalogue-jobs.json` (4 `complete`, 1 `domain_enumerated_unevaluated` at `2048/2048`, 1 `incomplete_search` at `29,504/691,866`), `manifests/catalogue-frontiers.json` (4 objectives × 20 shown / 2,857 omitted, 0 skipped), and all 14 `manifests/*-query.json` totals (`BC-08`: 1, `BC-09`: 34,191, all others: 0).
- Verified both cited cards (`BC-08` and `BC-09`) contain all mandatory provenance fields in `notes/phase63/search-runs.md` and independently re-ran `python3 -B scripts/arithmetic_research_engine.py verify` on `manifests/BC-08-export.json` and `manifests/BC-09-export.json` on Hail, obtaining byte-identical output to `receipts/BC-08-replay.json` and `receipts/BC-09-replay.json`:
  - **BC-08 (π):** Catalogue ID `084ec23db04329026199fae562ca08c6de83f4e70a88bac51aa0afeecc90f6a5`, replay certificate ID `5a5d36e384ad6cbfa9ab0ace479981f8cfcf0142b5b41a29c5ef521c9430a603`, source revision `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`, `dirty_scripts=false`, recorded checker `a83fc68f288ec3c44918269649a9623f5503f95102d765c0973a44b14071ef2d`, replay checker `a2d906edcd09bfd3dea56e305feb5490620bd5578410b34596bafe717e6f8b4d`, `compatible=true`, stored `replay_verified=false`, fresh replay `verified` / `exact_identity_verified`, scope & missing hypotheses exact.
  - **BC-09 (ln 2):** Catalogue ID `0006725d52cd363921ae9b1493bab0995ec11c1a07750cd7f20d356b64c41537`, replay certificate ID `aac4f3395452794cd74b3f9193b15929e1412d48c404e02da43598b0c98bd673`, identical source revision / `dirty_scripts=false` / recorded & replay checker hashes / `compatible=true`, stored `replay_verified=false`, fresh replay `verified` / `exact_identity_verified`, exact denominator `29,611,062,904,629,032,386,560`, exact period `286,978,140`, finite window `0`, exact missing hypotheses.

### 3. AST Inspection & Bounded Dual-Mode Replay on Hail

- **Pure LF & source hashes:**
  - `notes/phase63/search-runs.md`: `25,127` bytes, `0` CR bytes, SHA-256 `305f03ac121a843e790235b3ddc54a8d9bf22307f06e7267433e71f4131c340d`.
  - `scripts/phase63_hail_worker.py`: `36,452` bytes, `0` CR bytes, SHA-256 `4021c44711104bb359d26dfa6de3d8f399fa74fcd98f971c472f11699969fc8d` (byte-identical to `~/NormalityRuns/phase63/manifests/phase63_hail_worker.py`).
- **Independent AST audit of `scripts/phase63_hail_worker.py`:** `0` float literals, `0` complex literals, `0` `ast.Div` (`/` or `/=`), `0` `ast.Assert`, `0` `eval`/`exec`/`compile`/`pickle`/`marshal`/`subprocess`/`__import__`/`getattr`/`setattr`/`delattr`/`__truediv__`/`__float__` references, `0` `pow()` calls, and `0` negative exponents across all 34 `**` expressions. Only exact arithmetic imports (`fractions.Fraction`, `math.isqrt`, `math.lcm`). All 22 negative fixtures in `NEGATIVES` are rejected on every invocation.
- **Independent bounded dual-mode replay on Hail:** Executed `export` (`python3 -I -B`) from each mode-`0444` snapshot and `replay` under BOTH `python3 -I -B` and `python3 -I -B -O` wrapped in `taskset -c <cpu> nice -n 10 timeout -k 5s 80s prlimit --cpu=75:75 --as=536870912:536870912 --fsize=33554432:33554432`. Every run exited `0` with `0`-byte stderr (`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`), every `export` matched `receipts/<job>.packet.json` byte-for-byte, and plain vs `-O` replay stdouts were byte-identical and matched every SHA-256 in `notes/phase63/search-runs.md`:

| Job | CPU | Export (`-I -B`) | Replay (`-I -B`) | Replay (`-I -B -O`) | Plain == Opt & Receipt Match | Replay Stdout Bytes & SHA-256 |
| --- | ---: | --- | --- | --- | --- | --- |
| `p63-quad` | 8 | rc=0, 0.15s, 0B stderr | rc=0, 2.91s, 0B stderr | rc=0, 3.73s, 0B stderr | Pass (byte-identical) | 215 · `4c70d387ee53431b908394943844d1f3183d6dfa20fa2990fdeaa94ffb6a801b` |
| `p63-ln2` | 7 | rc=0, 0.17s, 0B stderr | rc=0, 14.73s, 0B stderr | rc=0, 15.18s, 0B stderr | Pass (byte-identical) | 214 · `beef60f3efae485f7207b9c0fd5596ee25f5803215cc4174aaefb83c462a3d36` |
| `p63-pi` | 6 | rc=0, 0.15s, 0B stderr | rc=0, 1.42s, 0B stderr | rc=0, 1.78s, 0B stderr | Pass (byte-identical) | 213 · `10dbb7693b83c8b56c6d077d5894fb7f76dbc7e98ec08d31623a96faa72cbf4b` |
| `p63-e` | 9 | rc=0, 0.17s, 0B stderr | rc=0, 0.67s, 0B stderr | rc=0, 0.80s, 0B stderr | Pass (byte-identical) | 212 · `c884cde15d0ee789c40a25834baeeb2df5bf1169766b7dfc3d51b19b767bfb09` |

### 4. Scientific Discipline, Evidence Labels & Benchmark Integrity

- All finite measurements are strictly labeled `Finite certificate`; open unbounded problems are explicitly labeled `Open`.
- The lone `Kernel-verified` remark (Track G, line 102) accurately cites `NormalityChecker/ComplementaryRadixBounds.lean#L2089` (`theorem euler_smooth23_floor_five_halves`), where taking fixed cofactor `s = b - 1` and `b^p = 2^u 3^v` yields `liminf A_p >= 5 / [2(b - 1)]` for the seven smooth-23 bases, while base 10 is correctly kept as a finite comparison.
- Negative findings and attempt 1/2 errors are reported candidly without inflation or post-hoc threshold tuning.
- Permanent benchmarks (`docs/benchmarks/classical-constants.toml`, fixed 50-constant roster `BC-01..BC-50`, and all other files under `docs/benchmarks/`) have zero modifications relative to `HEAD` (`03e83e6d96c58511c3ecadd76b2fac546b3adad3`).
- All 6 relative repository links in `notes/phase63/search-runs.md` resolve to existing files.

---

## Verified SHA-256 Digest Inventory

### Audited Repository & Hail Control Artifacts

| Artifact | Bytes | Mode / LF | SHA-256 |
| --- | ---: | --- | --- |
| `notes/phase63/search-runs.md` (local) | 25,127 | pure LF (0 CR) | `305f03ac121a843e790235b3ddc54a8d9bf22307f06e7267433e71f4131c340d` |
| `scripts/phase63_hail_worker.py` (local & Hail) | 36,452 | pure LF (0 CR) | `4021c44711104bb359d26dfa6de3d8f399fa74fcd98f971c472f11699969fc8d` |
| `manifests/launch-wave1.sh` (Hail) | — | verified | `5d8d72ee893770cf2ef3301733fb2924f4335978edb08e39fe043d68df626b80` |
| `receipts/final-audit.json` (Hail) | — | verified | `d0814b6307ff37fcbee8fbce652996949e0b1fb318d05ac75cf276603932450f` |
| `receipts/catalogue.sha256` (Hail) | — | verified | `01cd219a3340d045708f77344e991c9d463b4a5fc0e11d37539ba5510b58cf15` |
| `receipts/prior-seals.{entry,exit}.json` (Hail) | — | identical | `b56562a688b7c4cbd236f98663bb65b09779a3db55eb23bb4b66ed43e2d08e7d` |
| `manifests/attempt1/phase63_hail_worker.py` (Hail) | — | archived | `961267097188ba08405529f6c43baae3df7b40344c534cc2a5ea2420940b6b7c` |
| `manifests/attempt2/phase63_hail_worker.py` (Hail) | — | archived | `7941448a93c5bcd7928a40d0cc6c2f21aa201626035c59dbb1b1808762c8f012` |

### Phase 63 Sealed Snapshots, Manifests, Packets & Restarts

| Job | Snapshot (`0444`, `ok`) Bytes & SHA-256 | Manifest (`0444`) SHA-256 | Packet SHA-256 | Restart Receipt SHA-256 |
| --- | --- | --- | --- | --- |
| `p63-quad` | 81,920 · `8f086deb37072ef0642cf4e3d90b49739e9e369810267f992ef8e3a4e877523e` | `914f10fbe9e426f98a2143f5537111a8630be2b74180931b6904882df90281aa` | `27e14401ebae22171e1fb7dcb5534c327f828582e5f06ade46882913c870a19e` | `49fa7423943782f6b2da94bf5e5faffe86f508887e78485282cc8575b5e1e9e8` |
| `p63-ln2` | 987,136 · `8ccbd95b49e7e0c476873e083986c5bfc5d7663cd32242bae18e3ed1b7ef234e` | `1b4d2569b0167851c2887350e6c1ec83e7582b76ed1e79a3f60488907d6d9b19` | `82255a32fde9ce25d53ad470ad61511bd4ddf9a3628a4fe62ad1fab30b757f61` | `fcba5f725601d465c36b605e1e02791d86ce9f5f3a564eceb83b8b01b8e99d65` |
| `p63-pi` | 114,688 · `34c97bdeea035146e6b17597478a08cf99bc0bda7e51e5e24c04c04de46b9c04` | `1d1f95aaa6d9d27baa22b3f236b51e42973e17c01e93c5f8e6cc14f1ca652ced` | `2c6198ce5d3b30502212d61e1f263c052c00a8bc3444c970ad3ccd6b87ab5d33` | `d9c78859a9555929906730496f2dff8f96da74ca0612f2728fc69510d0538212` |
| `p63-e` | 172,032 · `82122f7d6508f18f133a362e39f0ffdc6ce6aa327149c29ada7490cfc5dbe3d0` | `bcf7d6e1c0244a58261c06a01d04f84001e11b453d528dcb681162fbe0b71933` | `99f5e5f7779b800e57871f5fc80041ccd8693063d6d2005f1121888edb5331c7` | `62de3d4b5e2187867536eb63108dc80e78b96de183a449586c82c01271551b8f` |

### Intact Prior Phase 61 & Phase 62 Seals (All 13 Mode `0444`, Immutable `PRAGMA integrity_check = ok`)

| Prior Snapshot | Bytes | Verified SHA-256 |
| --- | ---: | --- |
| `phase61/snapshots/p61-ln2-cells.sqlite` | 15,396,864 | `2ffc4d296314ae524885a370864e8593e5a6aa78c52f74396e3aedcc7fa7e89f` |
| `phase61/snapshots/p61-phi-exits.sqlite` | 13,684,736 | `e61ed15976609667c6552dfb3f98a1bea9a0a4e3ebe5d0058f60326cf29240db` |
| `phase61/snapshots/p61-pi-machin-bbp.sqlite` | 888,832 | `3bc0de1059f7f584f941ec5a6d2afa44c3d784b1297a1ab992155db909be4ec2` |
| `phase61/snapshots/p61-quad-mod-charge.sqlite` | 3,977,216 | `c68cbdfdbcdd08acd59e34c8d5c79b0499e8c70df1f679e0585d1e4290dc98ae` |
| `phase62/snapshots/p62-ln2-pairs.sqlite` | 6,254,592 | `23e2dcbdd2f1b3734501ef258b73e1717e7646f96fe6f6a23251dff4552cef24` |
| `phase62/snapshots/p62-ln2-pairs-v2.sqlite` | 8,896,512 | `419b16fea513ceda7fb4bfab6e3aa058bfcecb659ff8e599fc2796c5185e6bc7` |
| `phase62/snapshots/p62-multibase.sqlite` | 1,966,080 | `82ece9ef5efd826d50bae9e4ff70ff0af618f8ac2ff27e57a12bbbef73077c4d` |
| `phase62/snapshots/p62-multibase-v2.sqlite` | 1,994,752 | `70c56b3a773d4b7d131466b7262e4798469c8703dcb63de3c22813d536fefe94` |
| `phase62/snapshots/p62-multibase-v3.sqlite` | 2,285,568 | `011f4c4d052dca8e050a2bf2ac5026bfe57ee80aa5684011a3c57b2eaf9e4593` |
| `phase62/snapshots/p62-quad-gate.sqlite` | 9,859,072 | `677091739080820755a2925e13db808a019f6c0ab2fc647a161672a3eff1945c` |
| `phase62/snapshots/p62-quad-gate-v3.sqlite` | 12,308,480 | `8d3c0880c025acbec745345b023d9c5b70212119d19c8a17123585708d9b5341` |
| `phase62/snapshots/p62-ternary-shallow.sqlite` | 7,122,944 | `408538eb6664e8d2f6dc26ca62c7d2c84d3429c511329fbd69e176b58a18f387` |
| `phase62/snapshots/p62-ternary-shallow-v2.sqlite` | 8,114,176 | `2fa3a4d4d60854a876eaf0b779a7a98c1634c700b054e9f85a92de7553896654` |
