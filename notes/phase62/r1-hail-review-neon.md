# Phase 62 R1-H-HailEngine-Neon · Cross-provider read-only Hail audit

**Audit scope.** Cross-provider read-only review (Gemini 4 Neon) of Phase 62 Wave I Hail search deliverable `W1-H-HailEngine` (authored by Sol) on branch `research/phase-62-classical-digit-distribution` at base revision `6663f54f8de77da456fd3286c0196fef18a9fc7b`.

**Verdict: Accept** (0 Critical, 0 Major, 0 Minor, 3 Nits).

Cross-provider AI review is not independent human peer review.

---

## 1. Audited artifacts

- Notes: `notes/phase62/search-runs.md` (8,970 bytes, SHA-256 `b0ffad8b88ea175dba70ccee765993b387aacfa0bc732cddf4a27853b6c185c6`), `notes/phase62/w1-hail-engine-sol.md` (10,954 bytes, SHA-256 `da9ea30535bdf3b82d828bd1338cc8d5eae1def0a9d1ba656cfa10443db84397`).
- Scripts (`scripts/phase62_hail_*.py`): `phase62_hail_worker.py`, `phase62_hail_ternary.py`, `phase62_hail_ln2.py`, `phase62_hail_quad.py`, `phase62_hail_multibase.py`.
- Manifests: all 22 JSON files under `notes/phase62/manifests/` (1 preflight receipt, 4 run receipts, 4 exported result packets, 13 read-only catalogue receipts).
- Hail remote state (inspected strictly read-only via `ssh hail`): `~/NormalityRuns/phase62/snapshots/`, `~/NormalityRuns/phase62/manifests/`, `~/NormalityRuns/phase61/snapshots/`, `~/NormalitySearch/`, and `~/arithmetic-research-explorer/`.

All 29 audited local files (2 notes, 5 scripts, 22 manifests) contain **0 CR bytes** (100% pure LF). All 5 local scripts and all 21 staged JSON manifests match the corresponding files in `~/NormalityRuns/phase62/manifests/` on Hail byte-for-byte, and every SHA-256 matches `notes/phase62/manifests/w1-hail-preflight.json`.

---

## 2. Hail safety and immutability verification (strictly read-only)

### 2.1 Live process census

- Process checks at both the beginning and end of this audit confirmed **0 live Hail search workers** matching Phase 61/62 workers, `NormalityRuns` invocations, or `arithmetic_research_engine.py` search/writer jobs.
- The only `arithmetic_research_engine.py` process observed is the owner's long-lived read-only `bwrap` catalogue dashboard (PIDs `549693`/`549695`, `--ro-bind /home/eldernos/NormalitySearch`, `--no-allow-requests`).
- Remote runtime versions confirmed on Hail: Python `3.14.4`, SQLite `3.46.1`.

### 2.2 Phase 62 sealed SQLite snapshots (`~/NormalityRuns/phase62/snapshots/`)

All four final Phase 62 seals exist with mode `0444`, exact published byte sizes and SHA-256 digests, `page_size = 4096`, `page_count <= 16384`, and `PRAGMA integrity_check = ["ok"]` over immutable read-only SQLite URI connections (`?mode=ro&immutable=1`):

| Snapshot | Mode | Bytes | Pages | Integrity | Verified SHA-256 (matches `search-runs.md` & receipts) |
|---|---:|---:|---:|---|---|
| `p62-ternary-shallow-v2.sqlite` | `0444` | 8,114,176 | 1,981 | `ok` | `2fa3a4d4d60854a876eaf0b779a7a98c1634c700b054e9f85a92de7553896654` |
| `p62-ln2-pairs-v2.sqlite` | `0444` | 8,896,512 | 2,172 | `ok` | `419b16fea513ceda7fb4bfab6e3aa058bfcecb659ff8e599fc2796c5185e6bc7` |
| `p62-quad-gate-v3.sqlite` | `0444` | 12,308,480 | 3,005 | `ok` | `8d3c0880c025acbec745345b023d9c5b70212119d19c8a17123585708d9b5341` |
| `p62-multibase-v3.sqlite` | `0444` | 2,285,568 | 558 | `ok` | `011f4c4d052dca8e050a2bf2ac5026bfe57ee80aa5684011a3c57b2eaf9e4593` |

Earlier Phase 62 draft seals (`p62-ternary-shallow.sqlite`, `p62-ln2-pairs.sqlite`, `p62-quad-gate.sqlite`, `p62-multibase.sqlite`, `p62-multibase-v2.sqlite`) are also present as transparently disclosed in `search-runs.md`; all five retain mode `0444` and return `["ok"]` from `PRAGMA integrity_check`. Each of the four final run receipts confirms split-and-resume preservation of stage-0 hash and `elapsed_ns` across restart.

### 2.3 Phase 61 sealed SQLite snapshots (`~/NormalityRuns/phase61/snapshots/`)

All four Phase 61 seals remain untouched in mode `0444`, retaining their original sizes, mtimes, `PRAGMA integrity_check = ["ok"]` over immutable read-only connections, and SHA-256 digests matching both `notes/phase61/search-runs.md` and `notes/phase62/search-runs.md`:

| Snapshot | Mode | Bytes | Integrity | Verified SHA-256 |
|---|---:|---:|---|---|
| `p61-ln2-cells.sqlite` | `0444` | 15,396,864 | `ok` | `2ffc4d296314ae524885a370864e8593e5a6aa78c52f74396e3aedcc7fa7e89f` |
| `p61-phi-exits.sqlite` | `0444` | 13,684,736 | `ok` | `e61ed15976609667c6552dfb3f98a1bea9a0a4e3ebe5d0058f60326cf29240db` |
| `p61-pi-machin-bbp.sqlite` | `0444` | 888,832 | `ok` | `3bc0de1059f7f584f941ec5a6d2afa44c3d784b1297a1ab992155db909be4ec2` |
| `p61-quad-mod-charge.sqlite` | `0444` | 3,977,216 | `ok` | `c68cbdfdbcdd08acd59e34c8d5c79b0499e8c70df1f679e0585d1e4290dc98ae` |

### 2.4 Production catalogue read-only check (`~/NormalitySearch/`)

- All SQLite databases and log files under `~/NormalitySearch/` carry mtimes predating Phase 62 by more than 8 days, with no `-wal`, `-shm`, or `-journal` artifacts present.
- `git -C ~/arithmetic-research-explorer rev-parse HEAD` returned exact recorded revision `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d`.
- An independent read-only invocation `ARITHMETIC_ENGINE_DATA_DIR="$HOME/NormalitySearch" python3 -B ~/arithmetic-research-explorer/scripts/arithmetic_research_engine.py catalog --local` produced empty stderr (`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`) and stdout byte-identical to `manifests/catalogue-catalog.json` (`fe0b9dea0c8521d072fef449365b55ce06ebc6f5f8c947a50b2fb68959146287`).
- All 13 catalogue manifests match the reported query totals (`BC-01`/`BC-03`/`BC-04`/`BC-16`: 0; `BC-08`: 1; `BC-09`: 34,191), compatibility-mode replay statuses (`exact_identity_verified`), and `missing_hypotheses` fields.

---

## 3. Independent dual-mode replay and AST audit

### 3.1 Dual-mode replay and SQLite export parity

All four exported packets were independently replayed on Hail under the documented resource caps (`taskset -c <cpu> nice -n 10 timeout -k 5s 150s prlimit --cpu=145:145 --as=1073741824:1073741824 --fsize=134217728:134217728`) in both `python3 -I -B` and `python3 -I -B -O` modes. Temporary streams were written strictly inside a `/tmp/r1-p62-audit.*` directory and deleted upon exit (verified absent afterward); `~/NormalityRuns/phase62/` was not modified.

| Job | CPU | Plain & `-O` exit | Stderr bytes | Plain == `-O` | Export == Packet | Verified replay stdout SHA-256 | Verified packet SHA-256 |
|---|---:|---:|---:|---|---|---|---|
| `p62-ternary-shallow` | 6 | `0` / `0` | `0` / `0` | Yes | Yes | `d36314b5c56e1ce682ec3d2415c6bbdc5555a889adddbc44fb7c6b11382a5d2c` | `ba06bfa05182eb3b9fea8aae37d516a36f901d19c49613df0a61294a2721b270` |
| `p62-ln2-pairs` | 7 | `0` / `0` | `0` / `0` | Yes | Yes | `9ead796f28ae30def08a9f3e9689f5dcbee0e9a2cf77bd98ff53e3b1f94e64b3` | `bcf49ab96ecfbb060f03fedc8cfa136a22fbaa79b77cfa192771b748081a0a77` |
| `p62-quad-gate` | 8 | `0` / `0` | `0` / `0` | Yes | Yes | `7a0dccc3ccc9a187e7103d5d27e14a90690d8ca665c8e0be6de38a70e6be12f2` | `ea55e64ce9a73ef1d81b9b3fe031ebe3bbaa0f36017209f76b7923248e726ec7` |
| `p62-multibase` | 9 | `0` / `0` | `0` / `0` | Yes | Yes | `8e8c96c14086d2c93c6a6eba5e2190f7b3d64d8ca4a94c760dfdc08ad2e16b3c` | `5137a9eecbc01a55636bda5b78a6fe4a683afd93d1e2a1b77e1b548fb21fcd6f` |

Every replay stdout SHA-256 and packet SHA-256 matches `notes/phase62/search-runs.md`, `w1-hail-preflight.json`, and `manifests/p62-*-receipt.json`, and every empty stderr stream matches `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Because `phase62_hail_worker.py` commits each stage's `sha256` to `canonical(summary) + canonical(detail)` inside the packet, packet replay independently re-verifies all stage summaries and full detail payloads without relying on SQLite.

### 3.2 Independent AST and source audit (`scripts/phase62_hail_*.py`)

An independent Python AST walk across all five scripts confirmed:

- **Zero forbidden operations or constructs:** no `float` or `complex` literals or names, no `ast.Div` (`/`), no `ast.Assert` (making `-O` semantically identical to plain mode), no `eval`, `exec`, `compile`, `pickle`, `marshal`, `subprocess`, `__import__`, `getattr`, `setattr`, `delattr`, `ctypes`, network/HTTP modules, floating-point math calls, 2-argument `pow`, or negative exponents.
- **No silent skips or bare `except`:** the sole `try`/`except` block across all five scripts is `phase62_hail_worker.py:63-67`, which explicitly asserts that each of the 21 negative AST fixtures raises `ValueError` under `audit()`.
- **No hardcoded result outputs:** the small constant tables in `phase62_hail_ln2.py:327-334` and `phase62_hail_quad.py:220-223` serve strictly as `require(...)` regression checks verifying overlap with Phase 61 and Wave I B1 values on independently computed results.
- **Atomic sealing hygiene:** `phase62_hail_worker.py:151-165` backs up the checkpoint to a PID-suffixed temp file, verifies `PRAGMA integrity_check` and `page_count <= 16384` via immutable read-only reopen, sets mode `0444`, publishes via exclusive `os.link(tmp, path)`, and removes `tmp` in `finally`.

---

## 4. Mathematical soundness and evidence-discipline audit

### 4.1 Mathematical soundness of kernel implementations

- **`phase62_hail_ternary.py`:** Exact integer floor extraction `heads()` holds for both $k=1$ and $k=2$; norm recurrences and `box_flag` parity `(j - carry) % 2` match `-other % q` identically modulo 2 for odd $q=3^n$; `shallow_cylinders()` correctly checks all $3^k$ aligned sub-cylinders without wrap-around ($3^k \mid 3^{10}$ for $k \le 4$) and enforces disjointness from offset 0–2 hits; `rotation_word()` and `shared_check()` translate the exact inequalities into integer-squaring tests; independent high-precision verification confirmed that the deficit-0 avoiding witness `1004765740417928000` equals eight copies of `00202` in base 3 with $\{\sqrt{5}\,w\} \in [0.857470832292, 0.857470832293] \notin (19/24, 5/6 + 1/100)$.
- **`phase62_hail_ln2.py`:** Both `atanh(1/3)` and standard Taylor series enclosures for $\ln 2$ use valid outward rounding and geometric tail upper bounds and are verified to agree on the terminal floor; `core_box` and `protected_lift` use valid exact bounds; `packet_rows` verifies exact finite Stoneham clock alignment, lifted match count, physical column-0/3/6 sector rules, ordinary digit support, and BA-268 early collapse (`v == 0`) on every row; `activation_states` properly excludes only the core slot $(d,k)=(3,0)$ among odd parts in $\{1,3,5,7\}$.
- **`phase62_hail_quad.py`:** `true_bits` exactness holds for both $2-\sqrt{2}$ and $2-\varphi$; `dense_columns` 24-bit lane packing ($131{,}201 < 2^{24}$) was independently verified to agree with `sparse_columns` on 2,048-bit prefixes for both roots; `signed_carries` saturation cutoffs ($T_j \le -H$ or $T_j > |E|$) are mathematically invariant under $T_{j+1} = 2T_j + H d_{j+1} - r_{j+1}$ since $0 \le r_{j+1} \le |E|$, ensuring both $T_k \ne 0$ and $\lfloor U_R(h+3)\rfloor \le 8|E| < 8T_k + 2$ (for positive saturation, verified at $M \in \{4,5,6,8\}$) or $8T_k + 2 < 0$ (for negative saturation) for all $k \ge j$; monotonicity of clipped $G(N)$ rigorously certifies $G(2X) = 1$ on all 57,345 even cuts $X \in [8192, 65536]$ from endpoint equality $G(16384) = G(131072) = 1$. In BA-285, the single zero carry at $j=1$ for `sqrt2` falls inside the ineligible gap $(1,3)$ of length $2 < 3$, confirming `signed_zero_weight = 0`.
- **`phase62_hail_multibase.py`:** Exact discrepancy identity $N(1-D_N) = (N-1) - \max_i(i - Nx_{(i)}) + \min_i(i - Nx_{(i)})$ and order-statistics perturbation radius $2n/\text{den}$ (conservative by a factor of 2 for downward truncation) are mathematically rigorous; `log_core` uses a valid geometric tail bound $2z^{49}/(49(1-z^2))$; `mechanical(base, intercept)` tail bound $1/((b-1)b^P)$ is valid because mechanical digits lie in $\{0,1\}$ even for $b=6$; `fibonacci_schedules` confirms all 24 variants empty out by the third imposed change (4 at step 1, 14 at step 2, 6 at step 3).

### 4.2 Prose parity, evidence labels, and benchmark hygiene

- **100% numeric parity:** Every table cell, count, witness, and micro-scaled rational interval in `w1-hail-engine-sol.md` and `search-runs.md` was cross-checked directly against the four exported JSON packets and matched exactly.
- **Evidence discipline:** Both `search-runs.md` and `w1-hail-engine-sol.md` lead with `**Finite certificate.**`, explicitly restrict every conclusion to the stated finite ranges/tested schedules, and contain zero asymptotic overclaiming. `w1-hail-engine-sol.md` includes the disclaimer `Cross-model review is not independent human peer review.`
- **Benchmarks untouched:** `git diff --stat` is empty; `docs/benchmarks/classical-constants.toml` and `docs/benchmarks/arithmetic-families.toml` were not modified.
- **Links:** All 25 relative file links and heading anchors across `search-runs.md` and `w1-hail-engine-sol.md` resolve to existing files and headings.

---

## 5. Findings

| Severity | Count | Summary |
|---|---:|---|
| Critical | 0 | None |
| Major | 0 | None |
| Minor | 0 | None |
| Nit | 3 | Minor phrasing/self-containment details listed below (non-blocking) |

1. **[Nit] `notes/phase62/w1-hail-engine-sol.md:49` ("all 477 eligible gaps"):** The sentence *"The isolated signed identity holds at all 477 eligible gaps for 2 − √2 and all 473 for 2 − φ at the last cut"* refers to the *isolated* (`V - R >= 6`) eligible gaps (`477` and `473` out of `16,276` and `16,538` total eligible gaps at $N=131{,}072$). Writing *"all 477 isolated eligible gaps"* (parallel to line 62's *"All 1,629 isolated signed-identity checks"*) avoids any momentary confusion with the `ungated_B` table column.
2. **[Nit] `notes/phase62/w1-hail-engine-sol.md:32` (table header specificity):** The column *"Early/full activation-preserving lag six"* displays the `{1,3,5,7}` odd-part family (`1-3-5-7:lag6`, modulus 105), whereas the three odd-part sets (`{1,3,5,7}`, `{1,3}`, `{5,7}`) are only named in line 45. Specifying `{1,3,5,7}` in the column header or lead-in sentence makes the table self-contained.
3. **[Nit] Minor self-containment details (`w1-hail-engine-sol.md:9`, `phase62_hail_quad.py:238`):** (a) `w1-hail-engine-sol.md:9` certifies the depth-10 phase grid without restating the $Q_n \ge 3^{12}$ ($n \ge 12$) cut floor used inside `shallow_cylinders()` (contextualized by line 7); (b) `phase62_hail_quad.py:238` checks `(den*weight)**5 <= num**5*(2*x)**3` while `w1-hail-engine-sol.md:60` states *"below both designated thresholds"* (strict inequality holds with massive margin since $G=1 \implies 20^5 = 3.2\times 10^6 \ll 16384^3 \approx 4.4\times 10^{12}$, so the prose claim is true; using `<` in future scripts would make the code itself enforce strictness).

---

## 6. Verdict

**Accept.** `W1-H-HailEngine` passes all Hail safety, immutability, dual-mode isolated replay, AST hygiene, mathematical soundness, pure-LF, and evidence-discipline checks with zero Critical, Major, or Minor defects.
