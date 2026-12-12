# Phase 60 Wave I Hail Search Engine Audit (`R1-Hail-Phase60-Neon`)

**Verdict:** `Accept with minor fixes` (no Hail re-run or snapshot re-sealing required; 0 Critical, 0 Major, 1 Minor, 2 Nits).

**Evidence scope & peer-review notice:** Every audited artifact and numerical claim in this lane is a **`Finite certificate`**. This cross-provider AI audit is **not** independent human peer review. All Hail checks were strictly read-only; no audited files, Hail directories (`~/NormalitySearch/`, `~/NormalityRuns/phase59/`, `~/NormalityRuns/phase60/`), or git history were modified.

---

## Audited Scope

- `notes/phase60/search-runs.md` (SHA-256 `ef25f6116b01a15f1cba47f4533865788ad592735b72a2996b51be79519aea85`, pure LF)
- `notes/phase60/w1-hail-engine-sol.md` (SHA-256 `aab54764f34e337af06fa424c90c85dcbff00a005eac4f57687e3f875c9a6496`, pure LF)
- `notes/phase60/manifests/*` (all 21 JSON manifests, all pure LF, byte-for-byte identical to Hail copies in `~/NormalityRuns/phase60/manifests/`)
- `scripts/phase60_hail_{worker,log,phi,carry,crosscheck}.py` (plus read-only dependency check on pinned `scripts/phase59_hail_log.py`), all pure LF and byte-for-byte identical to Hail copies.

Git context (read-only check): branch `research/phase-60-classical-digit-distribution`, `HEAD` at Phase 59 receipt `28da3c13618aadf70d8c002d9a2c02e8aaaef29e` (parent verified math commit `3d2f23779f8f7aca95a7f16a57007949ee0d33fb`); Wave I made zero commits.

---

## 1. Hail Safety & Immutability Verification (`ssh hail`, read-only)

- **Environment:** Python `3.14.4` (`GCC 15.2.0`), SQLite `3.46.1` — matches `search-runs.md` and all three job receipts.
- **Active worker processes:** `0` matching `phase60_hail_worker` or `phase59_hail_worker` processes in `ps -eo pid,user,stat,args`.
- **Phase 59 snapshots (`~/NormalityRuns/phase59/snapshots/`):** All 6 snapshot files on disk retain mode `0o444` and return `PRAGMA integrity_check = [("ok",)]` under `mode=ro&immutable=1`. The three canonical Phase 59 snapshots match `w1-hail-preflight.json` (entry and exit) byte-for-byte:

| Snapshot | Bytes | Mode | SQLite `integrity_check` | SHA-256 (Verified Live = Preflight) |
|---|---:|---|---|---|
| `p59-log-same-origin.sqlite` | 659,456 | `0o444` | `ok` | `978da8b96c532330105e79b5bc2abb973e5ad96578ec8666c5670bc985c6c6f3` |
| `p59-quad-nonmonic-audit-v3.sqlite` | 573,440 | `0o444` | `ok` | `765147dfd6af53269b46f3d7cd4ea6e37065a8d681ba6f3c26bb6568310c31bc` |
| `p59-ternary-multicut-div-v2.sqlite` | 1,241,088 | `0o444` | `ok` | `4d8f40adbeac4c15ac61bd664b877fed0cf5d6d0596008918942d209deddd1fe` |

- **Phase 60 sealed snapshots (`~/NormalityRuns/phase60/snapshots/`):** All 5 files on disk (including the two earlier v1 snapshots preserved by the non-overwriting seal rule) have mode `0o444` and `PRAGMA integrity_check = [("ok",)]` under `mode=ro&immutable=1`. All three final sealed snapshots match `search-runs.md`, `w1-hail-preflight.json`, and their job receipts byte-for-byte, and live read-only `export` from each snapshot reproduces the corresponding manifest packet JSON byte-for-byte:

| Final Sealed Snapshot | Bytes | Mode | `integrity_check` | Snapshot SHA-256 (Live = Ledger) | Read-Only `export` = Manifest Packet |
|---|---:|---|---|---|---|
| `p60-ln2-same-rows-v3.sqlite` | 1,265,664 | `0o444` | `ok` | `775e23e8b4bd4680dce6ab2b1a2a829f69f644949adb0c31f7e655a91b57f498` | Exact match (`0630a959...`) |
| `p60-phi-paired-floors-v2.sqlite` | 3,039,232 | `0o444` | `ok` | `8173a6bc3862cf5a4bd95cc07a5b201bf0549178a5d266b55e10644e4df987e0` | Exact match (`01f22776...`) |
| `p60-quad-opp-carry.sqlite` | 3,919,872 | `0o444` | `ok` | `e51782ac09f692226f1256b92bc78f06c98b9c51b47611d1ad08f641049a6907` | Exact match (`670125b0...`) |

- **Split-to-resume invariance & timings:** Verified from all three receipts that `split.stage_sha256` and `split.stage_ns` are identical in `complete`, and total compute sums match `search-runs.md` exactly: `7,445,076,321 ns` (`p60-ln2-same-rows`), `13,626,805,936 ns` (`p60-phi-paired-floors`), and `2,309,075,159 ns` (`p60-quad-opp-carry`).

---

## 2. Independent Dual-Mode Offline Replay, AST Audit & Arithmetic Reconstruction

### 2.1 Pure-LF & Dual AST Audit (Embedded + Independent)

All 5 Phase 60 scripts and the pinned `phase59_hail_log.py` were verified locally and on Hail:

- **Pure LF:** Zero `\r` bytes across all 6 Python scripts, all 21 JSON manifests, and both Markdown notes.
- **Byte-for-byte source digest match (local = Hail = `w1-hail-crosscheck.json`):**
  - `phase60_hail_worker.py`: `84bc03c8bfb06b4863765e5cc2c0c6fa77c00605dc5f5a8100ac2fef04fbcc71`
  - `phase60_hail_log.py`: `e0554631de95cf932f03230150f0ea580eefe59bbd5f29ebd8d42d36d0d9d521`
  - `phase60_hail_phi.py`: `bdfa706228305db4c1007be3439eb4f0b23a220441df858250dca5bc13b3d2ba`
  - `phase60_hail_carry.py`: `ce407ab6b18fa7de10289d9e0007260702ac8bd117c6ef9b7f6f6565e6403b43`
  - `phase60_hail_crosscheck.py`: `00b45540fb97698befb5f17233cd884f77af04aece1125ed94e7c33a13b2892a`
  - `phase59_hail_log.py`: `78441439a1cc2c11fe607a037cdf8bb2658d6f498201cf14b97e59f63c60a55e`
- **Embedded AST audit:** `python3 -I -B phase60_hail_worker.py` and `python3 -I -B -O phase60_hail_worker.py` both exited `0`, empty stderr, byte-identical stdout (`ast: "pass"`, `rejected_mutations: 8`).
- **Independent AST walk:** Confirmed across all 6 scripts: `0` `float`/`complex` literals or constructors, `0` `ast.Div` nodes (including `/=`), `0` `ast.Assert` statements, `0` `eval`/`exec`/`compile`/`__import__` references, `0` float-returning `math`/`cmath`/`operator`/`statistics` imports (only exact integer `math.{gcd,isqrt,lcm,prod}`), every `pow(...)` call is 3-argument modular exponentiation, and every `**` operator uses a nonnegative integer exponent.

### 2.2 Dual-Mode Offline Packet Replays & Cross-Check on Hail

All offline replays and the cross-check were re-run on Hail under both `python3 -I -B` and `python3 -I -B -O`:

| Command | Exit (`-I -B` / `-I -B -O`) | Stderr (`-I -B` & `-I -B -O`) | Stdout SHA-256 (Identical in Both Modes = Ledger) |
|---|---|---|---|
| `p60-ln2-same-rows replay` | `0` / `0` | empty (`e3b0c442...`) | `864b73d3df847c8889300a2e03daf7934dd298c8c6245d7e04a9a51d26d68463` |
| `p60-phi-paired-floors replay` | `0` / `0` | empty (`e3b0c442...`) | `860daea52b9877247adf25966a6cef3e0874055d9ed1a9ce38bf528adade90a8` |
| `p60-quad-opp-carry replay` | `0` / `0` | empty (`e3b0c442...`) | `8e165b084854c7ff9fa719c4a91f997e62d0200d9c026c2c174ec2a98735b433` |
| `phase60_hail_crosscheck.py` | `0` / `0` | empty (`e3b0c442...`) | `6bf582eb3daa501ac52270c491a4dbe67c570977fdcd5487907486b3f75232ca` |

Verified also that for all three packets, `packet_sha256` hashes the exported LF-terminated file while `replay.canonical_packet_sha256` hashes the exact same canonical JSON payload without the trailing `\n`.

### 2.3 Independent Arithmetic Reconstructions (From Scratch, Zero Shared Code)

1. **Logarithm rows (`p60-ln2-same-rows`):**
   - Independently bracketed $\ln 2$ at 7,000-bit precision using $\ln 2 = 2\operatorname{atanh}(1/5) + 2\operatorname{atanh}(1/7)$ (independent of `phase59_hail_log.py`'s $\operatorname{atanh}(1/3)$) and independently summed the power-of-3 core $S$ through $3^8 = 6561$.
   - Reproduced all `3,276` packet rows (`408` window rows): exact separated row counts **`1,989`** ($1/5$) and **`1,765`** ($4/17$), `0` cover misses on either threshold, `261` zero-mask rows (all outside both separation sets), native counts `(0,0,3,6,26,68)` on $W_q$ and `(2,12,24,56,192,558)` on $B_q$, and all nine $q=2187$ shift counts on $W_q$ and $B_q$.
   - Independently summed the modular fractional parts of $\sum_{k \le 5168,\, k \notin \{3^m\}} 2^{5168-k}/k$ at shift **`5168`**: confirmed `short = 0`, `L = 0`, literal `C = 1` (false short match), and forward labels `[2, 1, 2, 2]`.
   - Verified `q=243` `330` block starting at `246` (only `330` block entirely inside $W_{243}$; the second starting at `300` spills to `304 > 303`), `q=2187` `300` blocks (`2452, 2462, 2628, 2644`), `559` short / `390` eligible short matches, rounded-head deviations for $m=3$ at $q=2187$ (`(-5,-1,-1,7)/1092`) and $q=243$ (`(-5,1,5,-1)/60`), 94-bit `q=243` BA-268 grid with `52` full-packet matches, and every `BA268_enlarged` `table_C_by_L` showing exact off-diagonal uniformity in every nonempty column on $B_q$.

2. **Paired ternary floors, automaton & convergents (`p60-phi-paired-floors`):**
   - Independently recomputed all **`2,049`** cuts ($n = 0\dots 2048$) for $(P, Q, c)$ and all five bands via exact squared integer inequalities: `0` mismatches against the packet; exact band totals `145` (`phi_A`), `88` (`phi_B`), `66` (`phi_C`), `893` (`wide`), `0` (`narrow`).
   - Verified all 54 automaton cases (`32` interior and `72` boundary-only cyclic components across `2,334` partition cells; zero interior cycles in all `both:*` cases; exact `both:{1,0,2}:none` reachable counts `2, 7, 11` and boundary representatives `{0,1}`, `{1/2,1}`, `{0,1/2}`). Verified that `witness()`'s out-degree-1 SCC check rigorously certifies that each boundary-only SCC is a single simple cycle whose unique affine fixed point lies on an excluded rational endpoint.
   - Independently traced the period-11 orbit of `22144/88573` under $u \mapsto \{3u\}$: confirmed $\varphi$-trit word `[0,2,0,2,0,2,0,2,0,2,2]` (omits `1`), $\sqrt{5}$-trit word `[1,1,1,1,1,1,1,1,1,2,1]`, and complete avoidance of `phi_A`, `phi_B`, `phi_C`, and `wide`.
   - Independently recomputed convergent discrepancies: Fibonacci `987/610` at cut `11` (`P_delta=0, Q_delta=0`, seed hits `wide`, true pair does not), `1597/987` at cut `12` (`P_delta=0, Q_delta=0`, reverse `wide` discrepancy), and Pell `2889/1292` (horizon `13`, agreement at cut `13`, `Q_delta=+1` and `carry_delta=+1` at cut `14`, mod-`1292` period `144` with `[1/8, 1/6]` hits at `[16, 113, 115, 122]`).

3. **Reflected carry loss & floor gcd (`p60-quad-opp-carry`):**
   - Independently recomputed all **`32,768`** cuts for $(\sqrt{2}, 2)$, $(\varphi, 2)$, $(\sqrt{2}, 4)$, and $(\varphi, 4)$ using 32-bit packed integer squaring (independent of the worker's 24-bit packing) cross-checked against direct $O(m)$ convolutions on $m \le 100$ and $\{512, 1024, 4096, 16384, 32768\}$.
   - Exact zero-carry sets verified through cut `32,768`:
     - Binary $\sqrt{2}$: `[1, 4, 6, 9, 10]` (zero thereafter; $\min_{10 < m \le 32768} T_m = 2$).
     - Binary $\varphi$: `[5, 12, 21]` (zero thereafter; $\min_{21 < m \le 32768} T_m = 1$).
     - Base-4 $\sqrt{2}$: `[1, 2, 3]` (zero thereafter); base-4 $\varphi$: `[3]` (zero thereafter).
   - Verified exact negative counts including cut `0` (`6, 6, 2, 3`), exact cumulative losses $\sum_{m=0}^{32768}(2 - T_m)_+$ (`32, 33, 13, 12`), and verified $lo^5 N^3 \le (\text{count}\cdot 10^9)^5 \le hi^5 N^3$ for every metric at all 10 checkpoints across all 4 carry stages (`0` enclosure errors).
   - Independently verified the floor-gcd highlights (`2^20 = 1,048,576` at binary $\varphi$ cut `446`; `809` at binary $\varphi$ cut `510`; `199` at ternary $\varphi$ cut `351`; `1,444 = 2^2 \cdot 19^2` at ternary $\sqrt{5}$ cut `98`; `0` unfactored residuals across all 5 scans) and independently recomputed all 513 cuts (`0..512`) of `paired:3` primitive homogeneous gcds (`{1: 435, 5: 78}` for $PQ$; `{1: 499, 41: 14}` for $P^2+Q^2$, consistent with resultants $5$ and $41$).

4. **Production catalogue manifests (`notes/phase60/manifests/`):**
   - Verified live on Hail via read-only `~/arithmetic-research-explorer` (clean git `HEAD` `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d`) against `~/NormalitySearch`:
     - `catalog --local` (5 available databases), `frontiers --local` (200 rows, 0 skipped certificates, 0 unavailable databases), and all 5 `query --local --target-constant` totals (`BC-01: 0`, `BC-04: 0`, `BC-08: 1`, `BC-09: 34,191`, `BC-16: 0`) match the recorded manifests identically.
     - Live `verify` on `BC-08-catalogue-export.json` and `BC-09-catalogue-export.json` both return exit `0`, empty stderr, `status: "verified"`, `result_status: "exact_identity_verified"`, `compatible: true`, matching `BC-08-catalogue-replay.json` and `BC-09-catalogue-replay.json` byte-for-byte, with recorded source revision `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`, recorded checker SHA-256 `a83fc68f...`, and live checker SHA-256 `a2d906ed...`.
     - Independently checked both algebraic identities: $(3+i)(2+i)=5(1+i) \implies 4\arctan(1/3)+4\arctan(1/2)=\pi$, and $4\log(1/4) - \frac{9}{2}\log(1/3) - \frac{13}{2}\log(3/4) - 2\log(4/3) = (-8+13-4)\log 2 + (\frac{9}{2}-\frac{13}{2}+2)\log 3 = \ln 2$.

---

## 3. Evidence Discipline Review

- Every deliverable (`search-runs.md`, `w1-hail-engine-sol.md`, all 3 result packets, all 3 job receipts, `w1-hail-preflight.json`, `w1-hail-crosscheck.json`, and both replayed catalogue cards) explicitly carries the **`Finite certificate`** label.
- Zero promotion to limiting, asymptotic, or normality claims: `w1-hail-engine-sol.md` explicitly states that benchmark statuses remain unchanged from Phase 59, that finite packet sizes do not yield an asymptotic entropy separation or match rate, that the fixed-prefix carry data leave the required $o(N^{3/5})$ estimate open, and that base-4 carry loss is a separate evaluation of the numeric diagnostic rather than a base-4 D2 theorem.
- Both `search-runs.md` and `w1-hail-engine-sol.md` explicitly state that cross-provider review is not independent human peer review.
- Both catalogue card summaries faithfully surface `missing_hypotheses` and do not mischaracterize `BC-09`'s internal `asymptotic_status` field (`GF-235` series-slope check) as a normality claim for $\ln 2$.

---

## 4. Classified Findings

### Critical
- None.

### Major
- None.

### Minor
1. **`scripts/phase60_hail_crosscheck.py:58-94` (`check_phi` coverage gap in independent cross-check):**
   - Line 94 returns `"paired_cuts": 2049` as a hardcoded constant rather than counting verified rows dynamically and asserting consecutive indices `0..2048` (unlike `check_log`, which dynamically accumulates `rows += len(labels)`).
   - Line 74 tallies `counts.update(bands)` directly from the packet's stored `bands` field instead of independently recomputing the five band inequalities from `(d, p, q)`.
   - *Impact & disposition:* Non-blocking. Both the full worker replay (`p60-phi-paired-floors replay`) and this audit's independent from-scratch 2,049-cut recomputation confirmed zero mismatches and exact band totals (`145, 88, 66, 893, 0`). Only modify `phase60_hail_crosscheck.py` if refreshing `w1-hail-crosscheck.json` and its digest in `search-runs.md`; otherwise carry as a Wave II/future-phase hardening item.

### Nit
1. **`notes/phase60/search-runs.md:10` (Markdown/LaTeX delimiter typo):**
   - ``shift 16 (`GF-235\)).`` opens an inline code span with a backtick and closes with `\)` instead of a backtick. Fix to ``shift 16 (`GF-235`).`` before committing.
2. **`scripts/phase60_hail_worker.py:31-45` (`guard()` AST hardening note):**
   - `guard()` rejects CRLF, `ast.Div`, `ast.Assert`, non-exact `ast.Constant` literals, and `float`/`complex`/`eval`/`exec` identifiers, but does not syntactically forbid 2-arg `pow(a, -k)`, negative `**` exponents, or float-returning `math.*` imports. Our independent AST audit confirmed zero occurrences of any of these across all 6 audited scripts, and runtime `validate()` already rejects any `float` leaf. Purely optional future hardening.
