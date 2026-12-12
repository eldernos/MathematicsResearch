# Phase 61 Wave I Hail Search Engine Audit (`R1-H-HailEngine-Neon`)

**Verdict:** `Accept with minor fixes` (no Hail re-run, script changes, or snapshot re-sealing required; 0 Critical, 0 Major, 1 Minor, 2 Nits).

**Evidence scope & peer-review notice:** Every audited artifact and numerical claim in this lane is a **`Finite certificate`**. Cross-provider AI review is not independent human peer review. All checks on Hail (`~/NormalityRuns/phase61/`, `~/NormalityRuns/phase60/`, `$HOME/NormalitySearch/`) and in the local checkout were strictly read-only; no audited files, Hail directories, or git history were modified.

---

## Audited Scope

All local files are pure LF (`0` `\r` bytes) and byte-for-byte identical to the staged copies in `~/NormalityRuns/phase61/manifests/` on Hail:

- `notes/phase61/search-runs.md` (8,797 B, SHA-256 `0fadc68856dd194f466956979bf23c252a26d313ac76ed11e3280883a8546b4c`)
- `notes/phase61/w1-hail-engine-sol.md` (7,036 B, SHA-256 `ff652c91ddd83239ebeb2d39a4fb92fcbff9fb564d2625ef74eb48e95484d11f`)
- `notes/phase61/manifests/*` (all 16 JSON manifests, pure LF, exact SHA-256 parity between local checkout and Hail)
- `scripts/phase61_hail_{worker,ln2,phi,pi,quad,checks}.py` (all 6 Python scripts, pure LF, exact SHA-256 parity between local checkout, Hail, receipts, and `w1-hail-crosscheck.json`):
  - `phase61_hail_worker.py`: `6311d55d88f76e250f071602efaaf64efcf0d216ba1a79d204f5109d723c9484` (8,274 B)
  - `phase61_hail_ln2.py`: `e3722de566c5a13ac7599c1edbb446c808f16d25f328e48457b016985f52b990` (12,150 B)
  - `phase61_hail_phi.py`: `1c445f209afebcb7dc0904b3fb3b76bb23ef4751e507862a54b4aa6d76cedeb3` (8,908 B)
  - `phase61_hail_pi.py`: `55abdaf84677623daedc770e4d93af0c53a74d9d77c7c2c7fcc0779e559cab3b` (7,352 B)
  - `phase61_hail_quad.py`: `fa53a081c30e737804d97adcc1131fd5e8b3541eb71648546b2554ad9c65352e` (9,653 B)
  - `phase61_hail_checks.py`: `41f68207e786f217b8f3645e25c91cc341962647226b0310ed7c24dd945c547b` (5,113 B)

Git context (read-only): branch `research/phase-61-classical-digit-distribution`, base `HEAD` at Phase 60 receipt `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43`; `W1-H-HailEngine` made zero commits.

---

## 1. Hail Safety & Immutability Invariants (`ssh hail`, read-only)

- **Environment:** Host `Hail`, Python `3.14.4 (main, Aug 20 2026, 10:41:58) [GCC 15.2.0]`, SQLite `3.46.1` — matches `search-runs.md`, `w1-hail-preflight.json`, and all four job receipts.
- **Active search workers:** `0` active Phase 61 (or Phase 59/60) search workers in `ps -eo pid,user,stat,args`. The only matching `arithmetic_research_engine.py` process is the owner's read-only bubblewrapped dashboard (`--ro-bind /home/eldernos/NormalitySearch ... --no-allow-requests`).
- **Phase 61 sealed snapshots (`~/NormalityRuns/phase61/snapshots/`):** All four SQLite snapshots exist, retain mode `0o444`, return `PRAGMA integrity_check = [["ok"]]` under `mode=ro&immutable=1`, match the SHA-256 digests and byte sizes in `search-runs.md` and each receipt JSON, and reproduce their respective manifest packet JSON byte-for-byte via live read-only `export`:

| Phase 61 Snapshot | Bytes | Mode | `integrity_check` | SHA-256 (Live = Ledger = Receipt) | Read-Only `export` = Manifest Packet |
|---|---:|---|---|---|---|
| `p61-ln2-cells.sqlite` | 15,396,864 | `0o444` | `ok` | `2ffc4d296314ae524885a370864e8593e5a6aa78c52f74396e3aedcc7fa7e89f` | Exact match (`7460fc00...`) |
| `p61-phi-exits.sqlite` | 13,684,736 | `0o444` | `ok` | `e61ed15976609667c6552dfb3f98a1bea9a0a4e3ebe5d0058f60326cf29240db` | Exact match (`dfda45b8...`) |
| `p61-pi-machin-bbp.sqlite` | 888,832 | `0o444` | `ok` | `3bc0de1059f7f584f941ec5a6d2afa44c3d784b1297a1ab992155db909be4ec2` | Exact match (`b6c9738b...`) |
| `p61-quad-mod-charge.sqlite` | 3,977,216 | `0o444` | `ok` | `c68cbdfdbcdd08acd59e34c8d5c79b0499e8c70df1f679e0585d1e4290dc98ae` | Exact match (`372f3d90...`) |

- **Split-to-resume invariance & detail retrieval:** Verified directly from `~/NormalityRuns/phase61/receipts/*.{split.ndjson,run.ndjson,seal.json}` that earlier split stage hashes and nanosecond timings stayed identical across resume (`1/5 -> 5/5` for `p61-ln2-cells`, `1/3 -> 3/3` for `p61-phi-exits`, `2/4 -> 4/4` for `p61-quad-mod-charge`) and exact stage-time sums match `search-runs.md` (`131,754,418,552 ns`, `29,371,590,455 ns`, `153,783,118 ns`, `2,571,966,986 ns`). Live read-only `detail` extraction on `p61-ln2-cells.sqlite --name 729` exited `0` with empty stderr (`2,064,958` bytes).
- **Phase 60 sealed snapshots (`~/NormalityRuns/phase60/snapshots/`):** All five snapshot files retain mode `0o444`, return `PRAGMA integrity_check = [["ok"]]` under `mode=ro&immutable=1`, and match `w1-hail-preflight.json` (entry and exit) and the three published final digests in `notes/phase60/search-runs.md` byte-for-byte:

| Phase 60 Snapshot | Bytes | Mode | `integrity_check` | SHA-256 (Live = Preflight = Published) |
|---|---:|---|---|---|
| `p60-ln2-same-rows-v3.sqlite` | 1,265,664 | `0o444` | `ok` | `775e23e8b4bd4680dce6ab2b1a2a829f69f644949adb0c31f7e655a91b57f498` |
| `p60-ln2-same-rows.sqlite` | 1,081,344 | `0o444` | `ok` | `458afab01b4807779819bbf1dbcf7815ef7fd6e01a430c2bfc70fd91edf12993` |
| `p60-phi-paired-floors-v2.sqlite` | 3,039,232 | `0o444` | `ok` | `8173a6bc3862cf5a4bd95cc07a5b201bf0549178a5d266b55e10644e4df987e0` |
| `p60-phi-paired-floors.sqlite` | 3,031,040 | `0o444` | `ok` | `254abb551df600b32d0491c0eed586f65d06f5fc423f05889bd1195503d5534a` |
| `p60-quad-opp-carry.sqlite` | 3,919,872 | `0o444` | `ok` | `e51782ac09f692226f1256b92bc78f06c98b9c51b47611d1ad08f641049a6907` |

- **Production catalogue directory (`$HOME/NormalitySearch/`):** Completely untouched. All 17 files retain modification timestamps from `2026-12-03` (`19:18:07`–`21:48:42` UTC), nine days prior to the Phase 61 run window (`2026-12-12 00:03:51`–`00:16:25` UTC), with zero WAL/SHM artifacts. The owner CLI repo `~/arithmetic-research-explorer` is clean at revision `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d`.

---

## 2. Independent Dual-Mode Replay (`python3 -I -B` and `python3 -I -B -O`)

All four packet verifiers (`phase61_hail_worker.py <job> replay <packet>`) and the cross-check script (`phase61_hail_checks.py`) were replayed read-only on Hail in memory (writing zero files to `~/NormalityRuns/`) under bounded CPU affinity (`taskset -c <cpu> nice -n 10 timeout --kill-after=5s 150s`) in both `python3 -I -B` and `python3 -I -B -O`. Every invocation recomputes all stage summaries and full detail payloads, checks every stage `summary + detail` SHA-256, and verifies byte-for-byte equality with the committed packet or cross-check manifest:

| Command | CPU | Exit (`-I -B` / `-I -B -O`) | Stderr (Both Modes) | Stdout SHA-256 (Byte-Identical Across Modes = Ledger = Receipt) |
|---|---:|---|---|---|
| `p61-ln2-cells replay` | 6 | `0` / `0` | empty (`e3b0c442...`) | `e77b34ec5c30119201b4be49f45bc598a0abf45e0adde976bc67adbd30961959` |
| `p61-phi-exits replay` | 7 | `0` / `0` | empty (`e3b0c442...`) | `fcb590ac601788d2c0b24ced597a097b0c260967e9599e677a74e9920bb9e040` |
| `p61-pi-machin-bbp replay` | 8 | `0` / `0` | empty (`e3b0c442...`) | `eefc0334fde906739dabb17596357cf58e9e094b15c5c330b95137cdf01f6564` |
| `p61-quad-mod-charge replay` | 9 | `0` / `0` | empty (`e3b0c442...`) | `3ba473ba7a6efcc3e40b636ae31b27a9708d7d5b563f3fa2e79b4f96c1d8adb2` |
| `phase61_hail_checks.py` | 9 | `0` / `0` | empty (`e3b0c442...`) | `8d9a126d187777a9d4be00ff6a76939840efd4f02b3d5495fdd25c14ec53c385` |

All five stdout digests match `notes/phase61/search-runs.md`, the four job receipts, and `notes/phase61/manifests/w1-hail-crosscheck.json` identically, with empty stderr (`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`) in every run.

---

## 3. Independent AST Zero-Float Audit

An independent AST walk was executed across all six `scripts/phase61_hail_*.py` files (in addition to the embedded 10-fixture `audited()` check invoked during every replay and cross-check):

- **Inexact literals / constructors / references:** `0` `float` or `complex` `ast.Constant` nodes; `0` `Name`, `Attribute`, or `alias` references to `float`, `complex`, `Decimal`, `eval`, `exec`, `compile`, or `__import__`.
- **Forbidden operators & statements:** `0` `ast.Div` nodes (`/` or `/=`); `0` `ast.Assert` statements.
- **Imports:** 100% Python standard library (`argparse`, `ast`, `collections.Counter`, `fcntl`, `fractions.Fraction`, `hashlib`, `json`, `math`, `os`, `pathlib.Path`, `resource`, `runpy.run_path`, `sqlite3`, `sys`, `time.monotonic_ns`). All `math` imports are strictly integer-exact (`gcd`, `isqrt`, `lcm`, `prod`).
- **Exponentiation check:** Only one `pow(...)` call exists across all six files (`phase61_hail_ln2.py:69`: `pow(fresh, -1, grid)`, 3-argument exact modular inverse returning `int`). Every `**` operation (`4**digits`, `3**last`, `seed.denominator**2`, `16**n`, `8**j`, `3**(exponent - prev_exponent)` with monotone nondecreasing `exponent`, `3**(15*u)`, `following**16`, etc.) uses strictly nonnegative integer exponents.

---

## 4. Evidence-Label, Catalogue Replay & Independent Scientific Audit

### 4.1 Evidence-Label Discipline

- `notes/phase61/search-runs.md`, `notes/phase61/w1-hail-engine-sol.md`, all four `*-results.json` packets (`metadata.evidence`), all four `*-receipt.json` files (`evidence`), `w1-hail-crosscheck.json` (`evidence`), and both catalogue cards (`evidence` and `result.mathematical_evidence`) are strictly labeled **`Finite certificate`**.
- Zero finite counts are promoted to asymptotic, limiting, or normality conclusions. Annuli 5–60 of the Euler greedy chain are explicitly marked unevaluated beyond the certified prefix (properly distinguishing unevaluated range from mathematical obstruction).
- `notes/phase61/search-runs.md:13` explicitly states: `"Cross-model review is not independent human peer review."`

### 4.2 Production Catalogue Card Replays (`BC-08`, `BC-09`)

Live read-only verification via `~/arithmetic-research-explorer/scripts/arithmetic_research_engine.py` (`--local`, `ARITHMETIC_ENGINE_DATA_DIR=$HOME/NormalitySearch`, clean commit `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d`) confirmed:

- **`BC-08`** (`id: 084ec23db04329026199fae562ca08c6de83f4e70a88bac51aa0afeecc90f6a5`, `certificate_id: 5a5d36e384ad6cbfa9ab0ace479981f8cfcf0142b5b41a29c5ef521c9430a603`): live `card --local` matches `BC-08-catalogue-card.json` (`d198bfa0...`) byte-for-byte; live `verify BC-08-catalogue-export.json` exits `0` with empty stderr and matches `BC-08-catalogue-replay.json` (`323e6b03...`) byte-for-byte (`status: "verified"`, `result_status: "exact_identity_verified"`, `compatible: true`, `recorded_checker_sha256: a83fc68f...`, `checker_sha256: a2d906ed...`). Scope: $4\arctan(1/3) + 4\arctan(1/2) = \pi$; missing hypotheses: `["denominator growth and digit-law theorems"]`; `incomplete_evaluation_reasons: []`.
- **`BC-09`** (`id: 0006725d52cd363921ae9b1493bab0995ec11c1a07750cd7f20d356b64c41537`, `certificate_id: aac4f3395452794cd74b3f9193b15929e1412d48c404e02da43598b0c98bd673`): live `card --local` matches `BC-09-catalogue-card.json` (`8454eca7...`) byte-for-byte; live `verify BC-09-catalogue-export.json` exits `0` with empty stderr and matches `BC-09-catalogue-replay.json` (`3f589158...`) byte-for-byte (`status: "verified"`, `result_status: "exact_identity_verified"`, `compatible: true`, same recorded/live checker hashes). Scope: rational-log identity for $\ln 2$ and finite radix-2 arithmetic at shift 16 (`GF-235`); missing hypotheses: `["a distributional theorem for the complete logarithm", "local rates at off-radix node primes"]`; `incomplete_evaluation_reasons: []`.
- All six catalogue manifest SHA-256 digests match `w1-hail-preflight.json`.

### 4.3 Independent From-Scratch Spot-Checks of the Four Headline Findings

All four headline findings were verified against the JSON result packets and independently reconstructed from scratch with zero shared code from `scripts/phase61_hail_*.py`:

1. **`ln 2` held-out falsification & fixed absolute anchor (`p61-ln2-cells`):**
   - Independently bracketed $\ln 2 = 2\operatorname{atanh}(1/5) + 2\operatorname{atanh}(1/7)$ (independent of `phase61_hail_ln2.py`'s `atanh(1/3)`), confirming all 450 joint tables (`5 packets x 2 regions x 5 origins x 9 shifts`), trivial BA-268 grid `1` at $q=27$, exact native literal $W_q$ matches `26/91` ($q=729$, TV `167/546`) and `68/273` ($q=2187$, TV `68/273`), full-packet $B_q$ matches `192` and `558` (vs BA-268 `134` and `454`, fixed controls `0`), and `one-third` first-row absolute Taylor anchor `floor(log2(bound))` values `60, 194, 593, 1773` (all strictly below `-1/2`).
   - Verified `comparison.candidates` exhaustively: all 17 carry/signed-lag statistics passing discovery on $B_q$ and all 20 carry/signed-lag statistics passing discovery on $W_q$ fail at least one held-out packet (`q=729` or `q=2187`). Native `j0.diagonal` (`signs=[1,1,1,1]`) is the unique statistic passing discovery and both held-out packets on both $W_q$ and $B_q$ with literal strictly above every control.
   - Algebraically verified `cut()`, `inherited_round()`, `recover()`, and `compare_anchor()` (including strict open-interval brackets for the closed Cantor cylinders via `core` strictness, and monotone increase of $E_i 2^i$ across rows).

2. **`phi` 189/583 odd-wide exit misses, 1-free gcd scan & 400-seed convergents (`p61-phi-exits`):**
   - Independently recomputed all `4,097` cuts (`0..4096`) plus 5 lookahead cuts via exact integer square brackets: confirmed `583` maximal odd-wide runs (`n >= 4`, max length `8`, `0` right-censored), exact first-visit distribution to $A \cup W_{\text{even}} \cup N$ at steps `1, 2, 3, 4` = `212, 72, 62, 48` and `189` misses (`212+72+62+48+189 = 583`).
   - Confirmed `57` maximal 1-free segments of length $\ge 8$, longest at cuts `731..745` (`220222000200202`, span `[731, 746]`), `0` within-run proximal pairs, `3,585` cross-endpoint proximal pairs in $[1/4, 3/4]$, and exact gcd maxima `[59049, 14580, 190269, 59049]` for `(F_m,F_n), (D_m,D_n), (F_m,D_n), (D_m,F_n)`.
   - Independently verified all `400` Fibonacci seeds (`387` with an $A$ visit, `395` with a $W_{\text{even}}$ visit, total visits `10,048` / `14,234`, latest expiration cut `349`, Fibonacci `k=1` expiring at cut `0`) and all `400` Pell seeds (`396` with $A$, `399` with $W_{\text{even}}$, total visits `29,152` / `42,315`, latest expiration cut `1050 < 1100`).

3. **`pi` row-24 splice separation & unadjusted BBP/Machin parity (`p61-pi-machin-bbp`):**
   - Independently bracketed $\pi = 24\arctan(1/8) + 8\arctan(1/57) + 4\arctan(1/239)$ (Størmer's formula, independent of Machin's $16\arctan(1/5) - 4\arctan(1/239)$) and algebraically verified the BBP tail bound $c_m < 15/(64 m^2) \implies \sum_{j \ge 1} c_{n+j} 16^{-j} < \beta(n) = 1/(64(n+1)^2)$.
   - Independently confirmed identical unadjusted BBP and Størmer-$\pi$ rounding on all `256` hex rows (`0..255`, plus guard `256`), empty crossing list, unweighted signed-increment sum `-37`, row-weighted sum `-464`, and max constant-increment run length `2`.
   - Independently recomputed BA-278 splices (`24, 36, 54, 81, 121, 181`), confirming agreement on rows `0..23`, unadjusted tail-window veto and differing rounded integers on every row `24..255`, and own-phase crossings at rows `25, 47, 95, 191` with signed increments `(+8, -8)` and successor residue `8`.

4. **Reflected `sqrt(2)`/`phi` mod-$M$ supports, BA-279 & Euler greedy chain (`p61-quad-mod-charge`):**
   - Independently computed binary supports of $2 - \sqrt{2}$ and $2 - \varphi$ through cut `32,768` + guard using 32-bit Kronecker squaring: confirmed exact support counts `(8155, 16422)` and `(8175, 16350)`, zero empty residue classes across all moduli `2..32` at both cuts, cut-16,384 mod-11 TVs `202/12815` and `29/3597`, and max $R - \sigma(R-4)$ values `6` and `7` at both cuts.
   - Independently reproduced BA-279 charges `1,665` (cut `65,536`, mod `4`, TV `107/148`) and `4,825` (cut `262,144`, mod `6`, TV `665/816`) by direct sparse enumeration.
   - Independently verified the Euler greedy chain using `20,500` factorial terms (vs `20,000`) and 128-bit 16th-roots (vs 96-bit), checking exact 16th-power brackets $q_k^{16} \le 3^{15u} < q_{k+1}^{16}$ directly on the first 40 and last 10 arrivals (and confirming `0` boundary-ambiguous transitions across all 4,655 arrivals) plus wraparound soundness of the threshold guard: confirmed `4,655` arrivals starting at `1,932`, jump 128 at `5,466`, last arrival `131,023` (departure hit `131,024`), complete annuli `1..4` covering `[0, 0, 88, 876]` arrivals, `0` off-dyadic coverage on the first 60 arrivals, annulus 60 start label `1751423475275301552409539459600353352707130425352688202`, and largest certified balancing label `13,625`.

---

## 5. Classified Findings

### Critical
- None.

### Major
- None.

### Minor
1. **`notes/phase61/search-runs.md:9` (Catalogue card prose omits inline `missing_hypotheses`, card IDs, and recorded `source_revision`):**
   - Line 9 accurately reports the owner CLI revision, mathematical scopes, compatibility mode, and recorded/live checker SHA-256 digests, and links the full JSON manifests (`BC-08-catalogue-card.json`, `BC-09-catalogue-card.json`, and their replays) which do contain all fields.
   - However, per `.agents/skills/arithmetic-research-engine/SKILL.md` (steps 3–4) and Phase 60's ledger convention (`notes/phase60/search-runs.md:9-11`), the ledger prose itself should explicitly state the catalogue card IDs (`084ec23db04329026199fae562ca08c6de83f4e70a88bac51aa0afeecc90f6a5` and `0006725d52cd363921ae9b1493bab0995ec11c1a07750cd7f20d356b64c41537`), recorded source revision (`9a22456fdad3d39dd9ec19500dc11494a24fa9d7`), empty `incomplete_evaluation_reasons`, and each card's `missing_hypotheses` (`"denominator growth and digit-law theorems"` for `BC-08`; `"a distributional theorem for the complete logarithm"` and `"local rates at off-radix node primes"` for `BC-09`).
   - *Disposition:* Pure prose addition in `notes/phase61/search-runs.md:9` before commit; zero Hail re-run or snapshot change needed.

### Nit
1. **`notes/phase61/w1-hail-engine-sol.md:9` & `scripts/phase61_hail_ln2.py:203,246-265` (Discovery-screen nuance & peer-review notice parity):**
   - Every factual claim in `w1-hail-engine-sol.md:9` is verified exact: all 17 $B_q$ and 20 $W_q$ carry/signed-lag statistics passing discovery fail at least one held-out packet, and native `j0.diagonal` (`[1,1,1,1]`) is the only statistic passing on both $W_q$ and $B_q$ with literal above all controls. For completeness, note that `p61-ln2-cells-results.json`'s `comparison.candidates` also records three shifted `.diagonal` survivors (`j4.diagonal` on $B_q$ with small positive margins `2/729..124/2187` that reverses on $W_{2187}$, plus mixed-sign `j3.diagonal` on $B_q$ and `j6.diagonal` on $W_q$), and that `j0..j8.b1.restored_signed_lag.positive` in $W_q$ are 9 identical copies of the same $j$-independent unshifted-total lag (`restore_words` does not depend on `j`). Optionally, `w1-hail-engine-sol.md` can also echo the `"Cross-model review is not independent human peer review."` notice already present in `search-runs.md:13`.
2. **`scripts/phase61_hail_worker.py:32-40,142` (Optional future AST guard and SQLite backup handle hygiene):**
   - `audit()` enforces `ast.Div`, `ast.Assert`, and `float`/`complex` constants/names/attributes/aliases with 10 negative fixtures, but does not syntactically forbid `\r`, `eval`/`exec`/`compile`/`__import__`, non-integer `math.*` imports, or negative `**` / 2-arg negative `pow` exponents (all independently verified absent across all 6 scripts).
   - `seal()` line 142 passes an inline `sqlite3.connect(tmp)` to `db.backup(...)` without an explicit `.close()` / `contextlib.closing` wrapper (safe under CPython refcounting before `readonly(tmp)`, and all four snapshots pass `PRAGMA integrity_check`). Purely optional future-phase hardening; do not alter Phase 61 scripts unless re-sealing.
