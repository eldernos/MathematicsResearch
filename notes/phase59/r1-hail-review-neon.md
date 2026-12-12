# Phase 59 R1 · Cross-Provider Hail Audit (Neon)

**Auditor role:** `R1-Hail-Phase59-Neon` (cross-provider review sub-agent, Gemini 4 Neon)  
**Repository / Branch:** `eldernos/MathematicsResearch` · `research/phase-59-classical-digit-distribution`  
**Verified baseline / HEAD:** math baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2` · checkout `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`  
**Evidence scope:** **Finite certificate** (independent Hail host inspection, AST audit, dual-mode offline replay, read-only catalogue verification, and from-scratch arithmetic spot-checks).  
**Peer-review caveat:** Cross-provider AI review is **not** independent human peer review.

---

## Verdict

**`Accept with minor fixes`**

All three Phase 59 Hail jobs, their sealed immutable SQLite snapshots, their exported result packets, their dual-mode (`-I -B` vs `-I -B -O`) offline replays, their AST exactness checks, the two read-only production catalogue card verifications (`BC-08`, `BC-09`), and all Phase 58 / `$HOME/NormalitySearch` safety invariants pass independent verification with **zero Critical and zero Major findings**. Every reported numerical count, witness, and evidence label (`Finite certificate`) matches independent recomputation, with zero inflated asymptotic claims and zero modifications to benchmark or registry files.

Two **Minor** latent defects were found in **unexecuted** code paths (a missing geometric tail bound in an unused fallback branch of `phase59_hail_log.py` and a missing `digits[m-1] == "2"` guard in an untriggered branch of `phase59_hail_ternary.py`), plus one **Nit** regarding a non-unique attaining cut in prose. Because neither unexecuted branch entered any Phase 59 computation, **the sealed Phase 59 certificates and Wave I handoffs are mathematically sound and ready to accept without re-running or re-sealing Hail snapshots** (modifying any audited script would alter its source-bound hash and require re-sealing); the two Minor fixes should be applied before reusing or extending those scripts in later waves.

---

## Audited Surface

- [notes/phase59/search-runs.md](search-runs.md)
- [notes/phase59/w1-hail-engine-sol.md](w1-hail-engine-sol.md)
- `notes/phase59/manifests/*` (all 15 JSON artifacts)
- `scripts/phase59_hail_{worker,ternary,log,radix}.py` (plus pinned Phase 58 control dependencies `scripts/phase58_w1_a1_ternary_sol.py` and `scripts/phase58_w2_ex_ternary_ac_sol.py`)
- Hail directories `~/NormalityRuns/phase59/`, `~/NormalityRuns/phase58/snapshots/`, `~/NormalitySearch/`, and read-only CLI checkout `~/arithmetic-research-explorer`

---

## Findings

| Severity | Count | Summary |
|---|---:|---|
| **Critical** | 0 | None |
| **Major** | 0 | None |
| **Minor** | 2 | Latent bugs in unexecuted branches (`phase59_hail_log.py:59-73`, `phase59_hail_ternary.py:98-100`); zero impact on Phase 59 packets |
| **Nit** | 1 | Non-unique attaining cut cited for $\sqrt{2}$ max $T$-supported square root (`w1-hail-engine-sol.md:15`) |

### Minor

1. **M1 · Missing truncation tail upper bound in unused fallback branch of `coprime_head_interval` (`scripts/phase59_hail_log.py:59-73`).**  
   In all six Phase 59 stages (`q = 9, 27, 81, 243, 729, 2187`), `coprime_head_interval` exited through the sound primary `"atanh inclusion"` branch (lines 53–57), and every literal terminal floor was additionally cross-checked against `taylor_terminals` and `independent`. Thus **zero Phase 59 results rely on lines 59–73**. However, the unused `"direct directed coprime head"` fallback stops its upper accumulator `hi_sum` at `terms = 2*((t+7)//4)` without adding an upper bound for the omitted positive geometric tail $\sum_{j \ge \text{terms}} \frac{2}{2j+1}(v/\text{den})^{2j+1} \le \frac{9}{4(2\cdot\text{terms}+1)}(v/\text{den})^{2\cdot\text{terms}+1}$. Independent evaluation at `q = 9` (`t = 60, terms = 32, unit = 2^156`) confirmed `hi_sum - lo_sum = 34` while the omitted tail exceeds `3.058e14` units (`F(hi_sum, unit) < 2*atanh(v/den)`), violating the strict upper-enclosure requirement of `strict_floor`.  
   *Recommended fix for future reuse:* add `hi_sum += -((-9 * power_hi) // (4 * (2 * terms + 1)))` after the loop (or terminate dynamically once the next term is `< 1` unit, mirroring `atanh_third`).

2. **M2 · Missing `digits[m-1] == "2"` guard in untriggered `sqrt2_even_10` check (`scripts/phase59_hail_ternary.py:98-100`).**  
   In `paired_nonzero_gaps`, `positions` collects all nonzero trits (`"1"` or `"2"`), and only cut $n$ (not $m$) is filtered to `"2"` (line 63). Line 98 checks `if s >= 2 and p % 2 == 0 and digits[m-2] == "0": check(digits[s-2:s] == "10", ...)`. As established in [w1-a1-ternary-multicut-sol.md](w1-a1-ternary-multicut-sol.md) (§2, eq. 8), the `(1, 0)` trigger requires $(a_{m-1}, a_m) = (0, 2)$ (or $P_m \equiv \pm 2 \pmod 9$), giving $D_m \equiv 5 \pmod 9$ and $P_s = (D_m - 2)/4 \equiv 3 \pmod 9$ (`10`). If instead $(a_{m-1}, a_m) = (0, 1)$, then $P_m \equiv 1 \pmod 9 \implies D_m \equiv 8 \pmod 9 \implies P_s \equiv 6 \pmod 9$, producing `(2, 0)` rather than `(1, 0)`. Because the long-gap trigger antecedent ($\ell \ge s + 2$ with $j \ge 3$) had **zero** instances through cut 400 (`max(ell - s) = -30` for $\sqrt{2}$, `-2` for $\sqrt{5}$), this branch never executed and **zero Phase 59 results are affected**.  
   *Recommended fix for future reuse:* tighten line 98 to `if s >= 2 and p % 2 == 0 and digits[m-2] == "0" and digits[m-1] == "2":` (or `p % 9 in (2, 7)`).

### Nit

1. **N1 · Multiplicity of attaining cuts for $\sqrt{2}$'s largest $T$-supported square root (`notes/phase59/w1-hail-engine-sol.md:15`).**  
   Prose reports *"81 for √2 at cut 364."* Independent recomputation confirms $s = 81$ is indeed the maximum on cuts `2..400` and is attained at cut 364 (the latest attaining cut), but it is also attained at five earlier cuts: `178, 216, 311, 326, 345` (all six avoid the narrow raw band). By contrast, `243` for $\sqrt{5}$ (cut 389), `486` for $\varphi$ (cut 190), and `162` for raw-band-avoiding $\varphi$ (cut 254) are uniquely attained. Noting "(six cuts, latest 364)" would make uniqueness unambiguous.

---

## 1. Hail Host Safety & Immutable Seal Verification

All Hail inspections ran directly over `ssh hail` (no WSL).

- **Active workers:** `pgrep -af phase59_hail` and `pgrep -af 'phase58_hail|phase59_hail|arithmetic.*worker'` both returned **0** active processes at audit entry and exit.
- **Phase 59 snapshots (`~/NormalityRuns/phase59/snapshots/`):** All 6 `.sqlite` files (the 3 final snapshots and the 3 documented earlier superseded runs; zero `.pending` files) are mode `0444` and return `[('ok',)]` under immutable read-only `PRAGMA integrity_check` (`?mode=ro&immutable=1`). All 3 final snapshots match their recorded byte lengths and SHA-256 seals, and re-exporting each snapshot reproduces the committed `notes/phase59/manifests/*-results.json` file byte-for-byte:

| Snapshot (`~/NormalityRuns/phase59/snapshots/`) | Mode | Bytes | Integrity | Verified SHA-256 | Matches ledger/audit |
|---|---:|---:|---|---|---|
| `p59-ternary-multicut-div-v2.sqlite` (final) | `0444` | 1,241,088 | `ok` | `4d8f40adbeac4c15ac61bd664b877fed0cf5d6d0596008918942d209deddd1fe` | Exact match |
| `p59-log-same-origin.sqlite` (final) | `0444` | 659,456 | `ok` | `978da8b96c532330105e79b5bc2abb973e5ad96578ec8666c5670bc985c6c6f3` | Exact match |
| `p59-quad-nonmonic-audit-v3.sqlite` (final) | `0444` | 573,440 | `ok` | `765147dfd6af53269b46f3d7cd4ea6e37065a8d681ba6f3c26bb6568310c31bc` | Exact match |
| `p59-ternary-multicut-div.sqlite` (superseded) | `0444` | 1,179,648 | `ok` | `aea859e201be92ea4342fcad029f3d91e3bd3a1675413fae350c5a27ccba4b35` | Sealed & intact |
| `p59-quad-nonmonic-audit.sqlite` (superseded) | `0444` | 491,520 | `ok` | `07d6ce2291362a6669655966f2abb138f65791d08824140cff054604512f14f7` | Sealed & intact |
| `p59-quad-nonmonic-audit-v2.sqlite` (superseded) | `0444` | 516,096 | `ok` | `7f68c77436403cb3cca0bf8afdee2f65e60bd5f71ddc05eb8e4b8b1798133914` | Sealed & intact |

- **Phase 58 snapshots (`~/NormalityRuns/phase58/snapshots/`):** Untouched (`2026-12-10 18:14–18:19 -0600`), all mode `0444`, all `PRAGMA integrity_check = ok`, matching [notes/phase58/search-runs.md](../phase58/search-runs.md) and [w1-hail-preflight.json](manifests/w1-hail-preflight.json):
  - `p58-allradix-audit.sqlite` (507,904 B): `0fc57a0be4625882a89ed1c78db5b8170ddcdc2372f479bbe3d841f79b81b937`
  - `p58-log-family-cancel.sqlite` (90,112 B): `9e05fcbd5d6d90f6fd77d0ec628c09860279b91df4ee2ffe788b7185047f4e08`
  - `p58-ternary-pell.sqlite` (77,824 B): `bd55691237ca434b13459a53fd46e3fda804fcff13e3e524daa08efe9ab65f7c`
- **Production research databases (`$HOME/NormalitySearch`):** All files and subdirectories retain `2026-12-03` modification times (latest `2026-12-03T15:48:42.5085979620Z` on `logs/ln2-grind.log`), both before and after this audit's read-only queries, with no `.sqlite-wal`/`.sqlite-shm` sidecars.

---

## 2. Independent AST Audit, Dual-Mode Replay & Catalogue Verification

### Independent AST Walk & Source Byte Parity

An independent AST walker inspected all four `scripts/phase59_hail_*.py` scripts and both pinned Phase 58 dependencies on Hail and locally:

- **Zero** `ast.Div`, `ast.Assert`, `float`/`complex` constants or references, `eval`/`exec`/`truediv`/`Decimal`, or inexact `math.*` imports (`sqrt`, `log`, `exp`, `pow`, etc.).
- Every `**` exponent across all four Phase 59 scripts is nonnegative integer-valued (all negative exponents occur solely in 3-argument modular `pow(x, -1, m)`), ruling out silent float promotion via negative integer powers.
- All 6 scripts and all 15 manifest JSON files use pure LF (`\r` absent) and are **byte-identical** between the local workspace and `~/NormalityRuns/phase59/manifests/`.

| Source Script | Bytes | Pure LF | Local = Hail SHA-256 | Standalone Audit (`-I -B` = `-I -B -O`) SHA-256 |
|---|---:|---|---|---|
| `phase59_hail_worker.py` | 9,814 | Yes | `4bfce064cf69639f71fe79254b0be6b88d6cdc53ef10f2aa32861cd7ce60e69b` | `38e0cf4ccbc295f7c4bbcfe6cae45ab014853d176d033789b13463dfde9695c3` (189 B) |
| `phase59_hail_ternary.py` | 13,981 | Yes | `8a6459e93edcc04186683161950043bc26158f6f9e0310152f1246043eac2925` | `704cc55cf8b24a7249916ec33b7aa57de9708906165ef848ac98ae7c6effdc32` (190 B) |
| `phase59_hail_log.py` | 10,774 | Yes | `78441439a1cc2c11fe607a037cdf8bb2658d6f498201cf14b97e59f63c60a55e` | `40c926d427b4d55535c7c354c7b9e5de939e3657be480d9729767a2caffb3a9f` (186 B) |
| `phase59_hail_radix.py` | 14,284 | Yes | `069157e1bcfac9ce4b12127caec404fab05b8333e6e8495584f50a987e2ebf49` | `3f82700f1b3c09f85a7217c7350e03cd45bcc14f3fa75623729b499ed78ee753` (188 B) |
| `phase58_w1_a1_ternary_sol.py` | 13,258 | Yes | `0090403680ed618c6155faac285fa8d0f6b3405ecf9269c225d05e08c7a2dd6f` | Pinned control (exact match) |
| `phase58_w2_ex_ternary_ac_sol.py` | 19,832 | Yes | `7c3abc66f29ee5a63fa5ceadac88edddf449e898304410acc0a6cfa0cc506b59` | Pinned control (exact match) |

### Dual-Mode Packet Replays on Hail

All three jobs were replayed under the same bounded Hail profile (`nice -n 10`, single CPU via `taskset`, 1 GiB AS, 128 MiB fsize, 145 CPU s, 150 s timeout) in both `python3 -I -B` and `python3 -I -B -O`. Every invocation exited `0` with empty stderr (`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`) and byte-identical stdout matching the recorded digests:

| Job / Slot | Packet SHA-256 (Local = Hail = Re-export) | Canonical Packet SHA-256 | Dual-Mode Replay Stdout SHA-256 (`-I -B` = `-I -B -O`) |
|---|---|---|---|
| `p59-ternary-multicut-div` (`-v2`) | `4b107c2dfe8538b2971f5e97d30920a458fbb124cec9ee4aa419c818f25abf35` | `d7cbe6331163d36989801b9eb9f48713f424201bb9cd754276b14b699b515741` | `2b47211c7424af0115ab6b32432a873f7da6f897f69b8f5ceb83c41cc62a702b` (159 B) |
| `p59-log-same-origin` | `726039431cbaaaaa8c23da750b2e0378a71fd999f35a7f1d1a6e4104e583030d` | `1cbb6f75b44002ff968acd3110b548bdf6bd435af4248c9a68c70ecad5b39615` | `d51560e3581ae29751fde8a0bb3dd974d4c976d135c6631c95730773e04bcf2b` (154 B) |
| `p59-quad-nonmonic-audit` (`-v3`) | `3cf33f546d83bc0527b39e20e8d100f0edad67d0e460c740ebd9ef0dd5e314e9` | `121599890661ece63456e13c181b33aa12f8dcee2e5c7e23b5d32fc5a57c646e` | `6814bf582578a7031afbf0b7199b210b67d07772dc8c1ef85c2fbeaebc4f773d` (159 B) |

All three `*-computation.json` manifests agree internally with `*-audit.json` on `compute_nanoseconds` (`268,323,390`, `17,855,196,406`, `4,532,524,892` ns), input hashes, and output hashes (`p59-ternary-multicut-div-v2-audit.json` `6df647c19952cc281b6e9a276cc69fca304d1c5c66a9503c1eefdfcf4cf715ba`; `p59-log-same-origin-audit.json` `ad59c1b6e24c118d06a49ee853812e9fc46a6f047db711f7b249cecd99f67732`; `p59-quad-nonmonic-audit-v3-audit.json` `e550b65714cb56af911938dcac30fa77f4366995c3bd46722e1b9a40e76d1004`).

### Production Catalogue Read-Only Re-Verification (`~/arithmetic-research-explorer`)

- Checkout HEAD confirmed at `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d`.
- `catalog --local` (5 available databases, SHA-256 `fe0b9dea0c8521d072fef449365b55ce06ebc6f5f8c947a50b2fb68959146287`) and `frontiers --local` (200 frontier rows, 0 skipped, 0 unavailable, SHA-256 `18f5b17c2782ae67baab967765d5988ec1d9e0f6b6842185c907dc29e237ed20`) matched [w1-hail-preflight.json](manifests/w1-hail-preflight.json) byte-for-byte.
- Target query totals confirmed: `BC-01 = 0`, `BC-04 = 0`, `BC-08 = 1`, `BC-09 = 34,191`, `BC-16 = 0`.
- Live `card --local` metadata for `BC-08` (`084ec23d...`) and `BC-09` (`0006725d...`) matched all reported formulas, `missing_hypotheses`, `theorem_ids`, and `Finite certificate` evidence fields.
- Independent `arithmetic_research_engine.py verify` replays (empty stderr, `compatible: true`, `status: verified`, `result_status: exact_identity_verified`, recorded checker `a83fc68f288ec3c44918269649a9623f5503f95102d765c0973a44b14071ef2d`, running checker `a2d906edcd09bfd3dea56e305feb5490620bd5578410b34596bafe717e6f8b4d`, source revision `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`):
  - `BC-08`: export `96220890b1fa10427395ee0eaf4aac01dc5475bd0ad3c8eb511c03d3fd652dc3` → replay output `323e6b03f1792d5d5de5411cbf8f4ac4fbf817a778dd5ae8929cf507d62f8465` (byte-identical to [BC-08-catalogue-replay.json](manifests/BC-08-catalogue-replay.json)).
  - `BC-09`: export `4b46694a1c2b4aefc2b0de9152d38418bf85c4ec4bf5ea3793cae7a16fc2fdd9` → replay output `3f5891586988bc480dce051274825f9d706a6b948868f9f68aab3a9f0cfc9f21` (byte-identical to [BC-09-catalogue-replay.json](manifests/BC-09-catalogue-replay.json)).

---

## 3. Independent Mathematical Spot-Checks & Evidence Discipline

All key figures in [search-runs.md](search-runs.md) and [w1-hail-engine-sol.md](w1-hail-engine-sol.md) were recomputed from scratch without importing the audited worker scripts:

- **Ternary (`p59-ternary-multicut-div`):**
  - Recomputed all 1,197 rows (cuts `2..400` for $\sqrt{5}, \sqrt{2}, \varphi$): exact match on prefixes, deficits, $T$-parts (`3,247,695` at 389; `91,854` at 326; `288,684` at 254), max $T$-supported square roots (`243` at 389; `81` at 178/216/311/326/345/364; `486` at 190), $\nu \in \{9,10\}$ counts (`394`, `391`, `388`), raw-band avoiders (`255`, `397`, `225`, with avoiding $\varphi$ max `162` at 254), `1,964` linked windows per root, `140` / `143` paired nonzero-return triples with `19` / `8` square-norm descents, and `0` trigger antecedents.
  - Recomputed Pell $s = 2k$ ($k = 1,\dots,24$): `43` visits (`40` with `'1'` in next two trits) for $\sqrt{5}$ and `16` visits (`15` with `'1'`) for $\sqrt{2}$. At $s = 6$ for $\sqrt{5}$ ($2889/1292$): confirmed $2889^2 - 5\cdot 1292^2 = 1$, $v_3(1292) = 0$, $3^{13} \le 1292^2 < 3^{14}$, `576` units, `248` hitting by cut 13, `328` avoiding, `561` in the 1-block cover, $\operatorname{ord}_{1292}(3) = 144$, specified hits `[16, 113, 115, 122]`, unit-1 hits `[41, 43, 50, 88]`.
  - Confirmed all 3 BA-267 bridges (`anchors 20, 56, 90`, `grafts 52, 84, 124`, `moduli 8, 16, 32`) violate the fixed $\sqrt{5}$ floor bound and all 4 varying-quadratic cycles realize `1,3` over cuts `12–16`, `48–64`, `192–256`, `600–800`.
- **Logarithm (`p59-log-same-origin`):**
  - Verified all six packets' $(L, M, \text{eligible}, H)$ counts for $W_q$ and $B_q$, exact four-character inversion $4M = L + 2\operatorname{Re} S_1 + S_2$ (including $B_{2187}$: $4\cdot 559 = 2187 + 2(10) + 29$), `0` two-word disagreements, $W_{243}$ eligible starts `[272, 294]`, $q = 243$ integer-head counts (`30` in $W_{243}$, `38` in $B_{243}$), and original-grid BA-268 prefixes (`5, 42, 157, 499, 1545` starts with `0` translated hits vs `1, 15, 32, 135, 398` literal hits, covering published `244..336` inside `244..556` at $q = 243$).
  - Independently summed $Y_{5168}^0$, the positive noncore Taylor tail, and $\alpha_{2,3}$ at $q = 2187$, shift `5168`: confirmed `short = 0`, `label = 0`, `true = 1`, and next 4 Stoneham labels `[2, 1, 2, 2]` (no zero, validating why shift 5168 is a false ineligible short hit).
- **Nonmonic quadratic & signed carries (`p59-quad-nonmonic-audit`):**
  - Verified all `102` radix–leading-coefficient pairs (`17` leading coefficients $\times$ `6` bases) have exact matching lower/upper bounds and valid witnesses (`a | W_witness` and exact $W_b$), including `(3, 19) → 2` via `19684`, `(4, 63) → 4` via `63`, and `(10, 49) → 2` via `10^21 + 1`.
  - Built an independent carry-state BFS automaton and independently re-proved all `31` `(b, a)` pairs that invoked `carry_search`, matching every rejected cap and witness (including `(4, 63)` cap-3 exhaustion at `528` states).
  - Verified aggregate transfer counts: `403,714` signed-floor cuts, `199,345` paired cuts, `392,280` strict `23/20` checks against $D_b = \sqrt{(23/20)K_b^+}$, max paid shift `20`, and positive prefix payment (`min delta = 1`).
  - Independently recomputed reflected binary carries through cut `8192` via separate bit-packed convolution: confirmed exact zero cuts `[1, 4, 6, 9, 10]` for reflected $\sqrt{2}$ (`I = -2, B = -4, C = 2`) and `[5, 12, 21]` for reflected $\varphi$ (`I = -1, B = -3, C = 1`), latest sampled zero `23` for reflected $\sqrt{2}$ in base 3, longest fixed-root zero run `3` (`1–3`) for reflected $\sqrt{2}$ in base 4, all direct orientations $\ge 1$, and all 24 BA-271 controls realizing exact zero stretches `m..2m-1` (including `m = 500` in every base).
- **Evidence discipline & repo hygiene:**
  - Every audited markdown document, result packet, audit receipt, computation manifest, preflight receipt, crosscheck receipt, and catalogue export carries the exact label `Finite certificate` and explicitly disclaims asymptotic / limiting inference.
  - `git diff` and `git diff --cached` are empty on all tracked files (`docs/benchmarks/*`, `docs/registry/*`, and Phase 58 artifacts are completely untouched).
  - All 18 relative links in [search-runs.md](search-runs.md) and all 9 relative links in [w1-hail-engine-sol.md](w1-hail-engine-sol.md) resolve to existing files.
