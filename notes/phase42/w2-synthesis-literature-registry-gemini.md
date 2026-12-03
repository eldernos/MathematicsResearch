# Phase 42 · Wave II/III Comprehensive Synthesis, §H5 Final Reverse-Applicability Sweep, §9 Literature Audit & Draft Registry Blueprint (`W2-Synthesis-Gemini`)

- **Assignment:** `W2-Synthesis-Gemini` (Phase 42 Wave II/III synthesis, §H5 final reverse-applicability & 50-`BC`/27-`BF` benchmark audit, §9 external literature & priority audit, Stage 0 precision repairs, and `tomllib`-validated draft registry/barrier/graph blueprint).
- **Base commit audited:** `8ca98e2` on `research/phase-42-arithmetic-optimization` (spanning all 39 Phase 42 commits `343979c..8ca98e2`, including Stage 0, Wave I Campaigns I–VIII, cross-provider reviews `R1a`/`R1b`/`R2`–`R6` and all repairs, Wave II Lean `5cca79f` & Utility `4505dde`, and Wave III Exploitation `38a7e08`).
- **Scope of edits:** This single file (`notes/phase42/w2-synthesis-literature-registry-gemini.md`) only. No file in `docs/registry/`, `docs/atlas/`, `docs/benchmarks/`, `notes/phase38/`, `papers/`, `NormalityChecker/`, or `scripts/` is modified here; Wave IV integrates the validated patches after `R7-Wave23-Gemini` completes.

> **Epistemic Disclaimer & Evidence Separation.** **Cross-provider AI review is not independent human peer review.** Every statement, literature attribution, and priority assessment in this report is provisional pending independent human specialist refereeing and bibliographic verification. Strict evidence separation follows [docs/research-objectives.md](../../docs/research-objectives.md): `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, and `Open`. Finite computations and digit statistics are finite measurements only and never establish asymptotic conclusions or change any benchmark status.

---

## §1 Complete Phase 42 Verified Inventory (Campaigns I–VIII + Wave II Lean & Utility + Wave III Exploitation)

### 1.1 Chronological & Structural Deliverable Matrix (`343979c..8ca98e2`)

| Track / Deliverable | Primary Files (Deliverable + Verifier) | Author Commit → Repair Commit | Cross-Provider Review & Disposition | Evidence Scope Summary |
|---|---|---|---|---|
| **Stage 0 Cleanup** (`S0-Cleanup`) | `docs/registry/GF.toml`, `docs/atlas/barriers.toml`, `notes/phase42/{assignment-manifest.toml,research-ledger.md,opportunistic-ledger.md}` | `eb33c18` | Phase 41 baseline `b4c8865`/tree `c507c813`/receipt `343979c` verified; §3.1–§3.9 repairs applied | Registry hygiene (`GF-245..262`, `BA-121`) |
| **Stage 0 Audit #1 & #2** (`S0-Audit-Bank-Log-Gemini`) | [s0-audit-bank-log-gemini.md](s0-audit-bank-log-gemini.md), [phase42_audit_bank_log_gemini.py](../../scripts/phase42_audit_bank_log_gemini.py) | `becdbe4` | Reconstructed `GF-245` (**sound with minor repairs**: remove spurious `"Weil-type"` input) and `GF-249/250/BA-122` (**gap found in `BA-122` transcription**: dropped vanishing-shifted-depth hypothesis `δ_m → 0` + mislabeled fixed `S_12` as growing-`S`; 3 minor nits in `GF-250`) | **Paper proof** + **Finite certificate** (11,130 AST nodes, zero float) |
| **Stage 0 Audit #3–#6** (`S0-Audit-Automata-Ray-Lambert-Sol`) | [s0-audit-automata-ray-lambert-sol.md](s0-audit-automata-ray-lambert-sol.md), [phase42_audit_automata_ray_lambert_sol.py](../../scripts/phase42_audit_automata_ray_lambert_sol.py) | `58d9c5e` | Reconstructed `GF-253`, `GF-254`, `GF-255`, `GF-257`, `GF-258` (**sound**) and `GF-256` (**sound with explicit repairs**: separate `{Y}` vs `\|Y\|`, restrict odd-prime-power zero-drift to `E, E³` since `θ₃(1/2)/7` has drift `4 mod 7`) | **Paper proof** + **Finite certificate** (+ **External input**: BHV 2005, Mahler 1933, Mertens) |
| **Campaign I · Track A** (`W1-A-RepSearch-Sol`) | [w1-rep-search-sol.md](w1-rep-search-sol.md), [phase42_rep_search_sol.py](../../scripts/phase42_rep_search_sol.py) | `10186cd` → `d9da077` | Audited by `R2-Gemini` ([r2-review-ac-gemini.md](r2-review-ac-gemini.md), [phase42_review_ac_gemini.py](../../scripts/phase42_review_ac_gemini.py), `ba96164`): **0 Critical, 3 Moderate, 3 Minor**; all repaired at `d9da077` | **Kernel-verified** (20 Lean decls in `5cca79f`) + **Paper proof** (PNT) + **Finite certificate** (346 candidates, 139 frontier points, `D=191` dual) |
| **Campaign I · Track B** (`W1-B-IntrinsicTransfer-Gemini`, Highest Priority) | [w1-intrinsic-transfer-gemini.md](w1-intrinsic-transfer-gemini.md), [phase42_intrinsic_transfer_gemini.py](../../scripts/phase42_intrinsic_transfer_gemini.py) | `b97ca42` → `cf46fe4` | Audited by `R1b-TrackB-Sol` ([r1b-review-trackb-sol.md](r1b-review-trackb-sol.md), `2d60903`): **Sound with repairs** (synchronized `P_n` precision in B2.4, B2.3 density proof, B3.1 sufficiency scope); all repaired at `cf46fe4` | **Kernel-verified** cores (15 Lean decls in `5cca79f`) + **Paper proof** (**External input**: Erdős–Turán, PNT, Selberg sieve, Fouvry 1985) + **Finite certificate** |
| **Campaign II · Track C Astra** (`W1-C-Partitions-Astra`) | [w1-partitions-astra.md](w1-partitions-astra.md), [phase42_partitions_astra.py](../../scripts/phase42_partitions_astra.py) | `2202e53` → `176fd8b` | Audited by `R2-Gemini` ([r2-review-ac-gemini.md](r2-review-ac-gemini.md), `ba96164`): **0 Critical, 1 Moderate, 4 Minor** (`M-C1` quantifier hygiene); all repaired at `176fd8b` | **Kernel-verified** algebraic cores (4 Lean decls in `5cca79f`) + **Paper proof** (**External input**: Breuillard–Varjú 2019 Prop. 24, Dobrowolski 1979, PNT) + **Finite certificate** |
| **Campaign II · Track C Dual** (`W1-C-Partitions-Gemini`) | [w1-partitions-gemini.md](w1-partitions-gemini.md), [phase42_partitions_gemini.py](../../scripts/phase42_partitions_gemini.py) | `f01cd84` → `6b5955b` | Audited by `R1a-Sol` ([r1a-review-cgem-wson-sol.md](r1a-review-cgem-wson-sol.md), `b600c93`): **Blocked / Major gap** on initial broad C5 template exclusion, marker prescription, and entropy inequality; fully scoped & repaired at `6b5955b` (20,055 exact checks) | **Kernel-verified** cores (6 Lean decls in `5cca79f`) + **Paper proof** (**External input**: Chebyshev/PNT, Rosser–Schoenfeld, Marcovecchio 2009, BHV 2005, DLN 2007) + **Finite certificate** |
| **Campaign III · Track D** (`W1-D-Automata-Astra`) | [w1-automata-astra.md](w1-automata-astra.md), [phase42_automata_astra.py](../../scripts/phase42_automata_astra.py) | `d8b4027` → `8e98761` | Audited by `R3-Sonnet` ([r3-review-dghw-sonnet.md](r3-review-dghw-sonnet.md), `c36f081`): **0 Critical, 1 Moderate, 4 Minor** (note: §5 CM argument explicitly unaudited by `R3-Sonnet`); repaired at `8e98761` | **Kernel-verified** `d=7` core (3 Lean decls in `5cca79f`) + **Paper proof** + **Finite certificate** (+ **External input**: Serre 1985 for §5 only) |
| **Campaign IV · Tracks E & F** (`W1-EF-Lambert-Astra`) | [w1-lambert-astra.md](w1-lambert-astra.md), [phase42_lambert_astra.py](../../scripts/phase42_lambert_astra.py) | `d9db569` → `b9aa83e` | Audited by `R5-Lambert-Gemini` ([r5-review-lambert-gemini.md](r5-review-lambert-gemini.md), [phase42_review_lambert_gemini.py](../../scripts/phase42_review_lambert_gemini.py), `6b12b1c`): dyadic clamping justification & replay provenance repaired at `b9aa83e` | **Kernel-verified** carry/flux cores (7 Lean decls in `5cca79f`) + **Paper proof** (**External input**: Billingsley, Mertens; Granville–Soundararajan Cor. 1 for published `0.118194622` budget only) + **Finite certificate** |
| **Campaigns V & VI · Tracks G & H** (`W1-GH-JointCrossApp-Sol`) | [w1-joint-crossapp-sol.md](w1-joint-crossapp-sol.md), [phase42_joint_crossapp_sol.py](../../scripts/phase42_joint_crossapp_sol.py) | `c8a42f5` → `d4483ac` | Audited by `R3-Sonnet` ([r3-review-dghw-sonnet.md](r3-review-dghw-sonnet.md), `c36f081`): **0 Critical, 2 Moderate, 5 Minor** (two finite-certificate scope repairs); repaired at `d4483ac` | **Paper proof** (**External input**: PNT, Lindemann, Apéry, Adegoke, Borwein–Bradley, Ghidelli 2019, Li 2022 Thm 1.5) + **Finite certificate** |
| **Campaign VII · Wildcard Astra** (`W1-W-Wildcard-Astra`) | [w1-wildcard-astra.md](w1-wildcard-astra.md), [phase42_wildcard_astra.py](../../scripts/phase42_wildcard_astra.py) | `d98ad65` → `8e98761` | Audited by `R3-Sonnet` ([r3-review-dghw-sonnet.md](r3-review-dghw-sonnet.md), `c36f081`): **0 Critical, 0 Moderate, 4 Minor** (plus independent 2²⁴ prefix check); repaired at `8e98761` | **Kernel-verified** Stern recurrences/mod-2,3,4 laws (7 Lean decls in `5cca79f`) + **Paper proof** + **Finite certificate** (211,200 graph states) |
| **Campaign VII · Wildcard Sonnet** (`W1-W-Wildcard-Sonnet`) | [w1-wildcard-sonnet.md](w1-wildcard-sonnet.md), [phase42_wildcard_sonnet.py](../../scripts/phase42_wildcard_sonnet.py) | `a905a1d` → `8ab849d` | Audited by `R1a-Sol` ([r1a-review-cgem-wson-sol.md](r1a-review-cgem-wson-sol.md), `b600c93`): **Sound with repairs** (confine `2/d` discrepancy to zero-free branch in Cor. 1); repaired at `8ab849d` | **Kernel-verified** reciprocity barrier (3 Lean decls in `5cca79f`) + **Paper proof** (**External input**: BHV 2005, quadratic reciprocity) + **Finite certificate** |
| **Campaign VII · Wildcard Gemini** (`W1-W-Wildcard-Gemini`) | [w1-wildcard-gemini.md](w1-wildcard-gemini.md), [phase42_wildcard_gemini.py](../../scripts/phase42_wildcard_gemini.py) | `b6864a5` → `8ca98e2` | Audited by `R6-Sol` ([r6-review-wildcard-gemini-sol.md](r6-review-wildcard-gemini-sol.md), `57433fa`): all findings repaired at `8ca98e2` (added mixed-denominator factorization proof, enlarged-modulus CRT universal limit existence for `τ_b/d`, `P_b` transcendence proof, Christoffel spike proof, 1,864 checks) | **Paper proof** (**External input**: Mahler 1929, Dekking 1977, Ferenczi–Mauduit 1997, Adamczewski–Bugeaud 2007, BHV 2005, Allouche 1992) + **Finite certificate** |
| **Campaign VIII · Manuscript 1 (Candidate I) & Candidate G Outline** | [papers/candidate-i-qseries-automata-v1/](../../papers/candidate-i-qseries-automata-v1/paper.tex), [p2-candidate-g-outline-sonnet.md](p2-candidate-g-outline-sonnet.md) | `762d814`, `a5221d8` → `8e0fb5e` | Audited by `R4-Manuscripts-Gemini` ([r4-review-manuscripts-gemini.md](r4-review-manuscripts-gemini.md), `516a0a7`): Cand. I `0C/2M/8m`; all repaired at `8e0fb5e` (submission package, Theorem C/Lemma 4.1 hypotheses, `GF-256` phrasing audit) | Unreleased preprint package pinned to Phase 41 `b4c8865` (awaiting human specialist review) |
| **Campaign VIII · Manuscript 2 (Candidate H)** | [papers/candidate-h-positive-partitions-v1/](../../papers/candidate-h-positive-partitions-v1/paper.tex) | `6384def` → `a3db21c` | Audited by `R4-Manuscripts-Gemini` ([r4-review-manuscripts-gemini.md](r4-review-manuscripts-gemini.md), `516a0a7`): Cand. H `0C/3M/8m` (`H-M1..H-M3`, `H-m1..H-m8`); all repaired at `a3db21c` (13 pp PDF rebuilt on Hail) | Unreleased preprint package pinned to Phase 41 `b4c8865` (awaiting human specialist review; note Phase 42 Track C Astra now improves `exp(2 ln 2 L/l)` to polylog `L^4 l^{20}` for a future v2) |
| **Campaign VIII · Manuscript 3 (Candidate A) & Published-Papers Audit** | [papers/candidate-a-signed-lambert-v1/](../../papers/candidate-a-signed-lambert-v1/paper.tex), [p3-published-papers-audit-sonnet.md](p3-published-papers-audit-sonnet.md) | `d1e0f42` → `000fb58` | Audited by `R4-Manuscripts-Gemini` ([r4-review-manuscripts-gemini.md](r4-review-manuscripts-gemini.md), `516a0a7`): all repaired at `000fb58` (Category 2 / gated Category 3 vocabulary aligned; 4 alphaXiv papers VI v1.0, I v2.0, VII v1.0, X v1.0 confirmed error-free with Manai 2025 note) | Unreleased preprint package + consistency audit (no archive/tag touched) |
| **Wave II · Lean 4 Formalization** (`W2-Lean`) | [NormalityChecker/ArithmeticOptimization.lean](../../NormalityChecker/ArithmeticOptimization.lean), [NormalityChecker/Audit.lean](../../NormalityChecker/Audit.lean), [NormalityChecker.lean](../../NormalityChecker.lean) | `5cca79f` | **65 new public theorems** (120 total declarations, 1,309 lines), mechanically audited in `Audit.lean` against `{propext, Classical.choice, Quot.sound}` only; *Wave II/III review (`R7-Wave23-Gemini`) in progress* | **Kernel-verified** finite, algebraic, and termwise certificates covering Tracks A, B, C, D, E/F, W-Astra, W-Sonnet |
| **Wave II · Synthesis Utility** (`W2-Utility`) | [scripts/representation_synthesis.py](../../scripts/representation_synthesis.py), [scripts/research_tools.py](../../scripts/research_tools.py), [scripts/test_representation_synthesis.py](../../scripts/test_representation_synthesis.py) | `4505dde` | **8 new exact-arithmetic actions** (`24 → 32`: `log-identity`, `log-pareto`, `log-dual`, `dyadic-packet`, `quadratic-word-law`, `coupled-recoding`, `stern-residues`, `kempner-mahler`), +892 LoC engine & +273 LoC tests; *Wave II/III review (`R7-Wave23-Gemini`) in progress* | **Finite certificate** (exact `int`/`Fraction` CLI engines) |
| **Wave III · Cross-Track Exploitation** (`W3-Exploitation-Astra`) | [w3-cross-track-exploitation-astra.md](w3-cross-track-exploitation-astra.md), [phase42_exploitation_astra.py](../../scripts/phase42_exploitation_astra.py) | `38a7e08` | **REVIEW STATUS: IN PROGRESS (`R7-Wave23-Gemini` running in parallel — NOT YET REVIEW-CLEARED).** Wave IV must await `R7-Wave23-Gemini` clearance and any repairs before committing W3-dependent clauses into `GF.toml` / `barriers.toml` | **Paper proof** + **Finite certificate** (+ **External input**: PNT, Breuillard–Varjú, Dobrowolski, Selberg, Mertens, Erdős–Turán, BHV 2005; **Conditional** GRH via Moree 2008 for ternary prime density) |

### 1.2 Executive Synthesis of Phase 42 Mathematical Breakthroughs

1. **Beating `CC-01`'s Combined Denominator Rate & Exposing the Pre-Clearing Wall (Tracks A, B, W3 §1):** Track A constructs a kernel-verified 24-node dyadic `ln 2` identity (`GF-264`, `GF-265`) with exact full odd rate `ρ = 1/14`, shifted binary depth `δ = 4/7`, and combined rate `1/14 + (4/7) ln 2 ∈ (0.467512, 0.467513) < 1/2`, strictly beating Phase 41's 12-node `(1/10, 3/5)` in both coordinates and `CC-01`'s `1/2` in combined rate, paired with a kernel-verified unpruned 264-column `D = 191` dual exclusion (`BA-126`). Track B (`GF-266`, `BA-127`) explains why this does *not* yield a digit law for `ln 2`: whenever `a_n > P_n`, the high `P_n` bits of the 2-adic part `U_n/2^{a_n}` act as a bijective adelic mask decoupling off-radix orbit arithmetic from real digits, and every fixed pure dyadic logarithm series obeys `limsup log_2 Q_n / P_n ≥ 1 + ρ_good / ln 2 > 1`.
2. **Polylogarithmic Positive Partitions, Disproof of `R_G ≥ M_G`, and `Ω ≤ 2` Squared-Log Wall (Track C Astra, Track C Dual, W3 §2):** Track C Astra (`GF-269`) shatters Phase 41's subpower deadline `exp((2 ln 2 + o(1)) ln N / ln ln N)` down to the **polylogarithmic** `M_N ≪ N (log N)^4 (log log N)^{20}` via Breuillard–Varjú Proposition 24 + Dobrowolski + PNT, and constructs a purely elementary joint prime-power bank `H = ⌈L^{4S+5} l^2⌉` for simultaneous `Li_j(u/b)` rows and standalone native slots (`BC-10`, `BC-25`, octal/hex BBP). Track C Dual (`GF-270`, `GF-271`) independently disproves Phase 41 Open Problem 6 (`R_G ≥ M_G` fails at `G_91`, sharp `k = 2` equality at `G_171`, `k = 3` cascade `G_715`, unbounded cubic drops), classifies 2-term groups, rescues `Li_3(2/3)` and `Li_4(3/4)` in `ℤ[1/6]` (upgraded to polylogarithmic exponents 17 and 21 in W3 §2), proves sharp overlap/open-group attainment `μ = Ω = 2, C_t ∈ {0, 1}` (polylog `N (log N)^8 (log log N)^{40}` in W3 §2), and proves universal trade-offs and scoped selective-retention real-error obstructions (`BA-129`–`BA-131`), while W3 §2 proves the universal `Ω ≤ 2` lower bound `limsup M_N / (N (log_2 N)^2) ≥ 1`.
3. **16× Logarithm-Ray Cutoff Widening, Super-Logarithmic Full Heads & Unconditional `BC-24` Digit Laws (Track B4–B5, W3 §3):** Track B4 (`GF-267`) widens consecutive logarithm-ray normality from `γ < 1/16` (`GF-250`) to every `γ < 1` (PNT only), proves exact zero valuation `v_p(Z_w) = 0` (`A(0, S) = 0`) for all full heads `F_S` pushing past `O(log N)` to `S ≤ c_b (log N log log N)/log log log N`, and pins the Fouvry global-modulus wall at `S ≥ C_0 (log N)^{1/0.66}` (`BA-128`). W3 §3 lifts this to growing-head tuples with exact diagonal Haar mass `[1 - 3Δ/(2M), 1 - Δ/(2m)]`. Track B5 (`GF-268`) establishes the repository's first unconditional intrinsic base-`b` run, periodic-block, transition (`≥ 0.4722 ln N`), and short-prefix complexity laws for benchmark `BC-24` (`L(1, χ_{-3})`).
4. **Universal Multi-Clock Quadratic Automata, Stern Sums, Kempner–Mahler Quotients, and Exact Automatic/Morphic Discrepancies (Track D, Wildcards Astra/Sonnet/Gemini, W3 §4):**
   - Track D (`GF-272`, `BA-134`): exact algebraic word-frequency algorithm in `ℚ(√(A_i/A_j))`, dense degree-`2^r` digit-frequency spectrum, fixed `ψ(1/2)/d` order `0` for all `d`, `φ(-1/2)/d` order `1` across infinite classes & `d ≤ 50,000`, dilated order-4 minima `255`/`527`, `d = 7` and `d = 3` exclusions.
   - Wildcard Astra + W3 (`GF-277`): complete all-modulus classification of Stern partial sums `H(n) mod d` (uniform iff `gcd(d, 6) = 1`, `H(n) ≠ 3 mod 4`), exact binary `(5/8, 5/12)` and two-clock quadratic+cubic `(43/64, 11/32)` laws.
   - Wildcard Sonnet + W3 (`GF-278`, `BA-133`): Kempner–Mahler quotient polygon theorem, prime zero-avoidance dichotomy, quadratic-reciprocity barrier (`b ≡ 2 mod 4, k ≤ 2` for even `b`), `K_2/57` invariant separation, W3 unconditional single-clock ternary order `1,000` (`d = 6446·3^{1000} + 1`) and two-clock arbitrary binary orders with exact de Bruijn endpoint discrepancy `(1 + x_{L-1} - x_0)/L`.
   - Wildcard Gemini (`GF-279`, `GF-280`, `BA-135`): Finite-Depth Extremal-Endpoint Principle yielding exact transcendental closed forms `D_∞(τ_b; b) = Y_b`, three-regime `D_∞(Y_b; b) ∈ {Y_2, (2/3)Y_3, 2Y_b - 1}`, Rudin–Shapiro order `3` & `(797 + ρ_2)/8192`, Paperfolding order `2` & `15/16 + P_2 - P_2^{(-1/3)}` (with `P_2/3` resolved via `ℤ[ω]` spectral radius `√3 < 2`), exact rational Fibonacci `D_∞(Φ_b; b) = 1 - 1/b` (with dense Christoffel spikes refuting the interval-plateau conjecture), and the complete Fermat-order commutator/cancellation/mixed-denominator dichotomy `D_∞(Y_b/(d_F d_nf); b) = D_∞(Y_b/d_F; b)/d_nf` attaining `inf = 0, sup = 1` at `Dim_FS = 0` and outside `K_b`.
5. **Critical & Signed Lambert Sharpenings + Stoneham/Classical/Cap-`M` Advances (Tracks E, F, G, H, W3 §5):** Critical `E*(2)` crosses `0.995` to `D^+(E*(2); 2) ≤ 0.994447110` with width-`22,000` recovery (`0.001609059`), `1 0^g 1` (`g < 432`), exact collision-entropy equality, and `E(4)/E(8)/E(16)` high-plateau stationary exclusion (`GF-273`); signed clamping lowers `f_1^+(E_+(2^{15})) ≤ 0.502541799`, `f_1^+(E_+*(2^{14})) ≤ 0.506904887`, coupled octal recoding improves 450× to `> 9.1243 × 10^{-26}`, and W3 proves multi-block single-unit pricing minimality (`GF-274`, `BA-132`); Track G/H proves mixed-order 4-ray joint dimension `(2 + 1/28, 2 + 5/32)`, classical per-correct-digit costs (`BC-23`, `BC-26`, `BC-10..13`, `BC-16..18`, `BC-22`, `BC-42`, `BC-44`), Stoneham degree `130` & `4·178481^r`, `α(2,3)α(2,5)` slack slashed 15 orders of magnitude to `4/11 + 2.85 × 10^{-45}`, `1/α(2,3)` prescribed-start moments, cubic `±3, ±2, ±1 mod 9` gap gate, and quantitative cap-`M` dimension comparison + mixed-radix almost-sure joint normality (`GF-275`, `GF-276`).

---

## §2 §H5 Final Reverse-Applicability Sweep & 50-`BC` / 27-`BF` Benchmark Audit

We read [docs/benchmarks/classical-constants.toml](../../docs/benchmarks/classical-constants.toml) (`BC-01`–`BC-50`), [docs/benchmarks/arithmetic-families.toml](../../docs/benchmarks/arithmetic-families.toml) (`BF-01`–`BF-27`), and [docs/benchmarks/SCHEMA.md](../../docs/benchmarks/SCHEMA.md) in full, plus [docs/atlas/expansions.toml](../../docs/atlas/expansions.toml) (`EA-01`–`EA-45`).

### 2.1 Overall Status Verdict

- **Distributional status fields (`full_normality`, `simple_normality`, `disjunctivity`, `discrepancy_status`, `digit_frequency_status`, `evidence`) across ALL 50 `BC-01`–`BC-50` and ALL 27 `BF-01`–`BF-27`: ZERO STATUS CHANGES.**
  - Why `BC-09` (`ln 2`) stays `open` across all five distributional fields (and why `BC-01` `√2` stays `open`): despite the 24-node combined rate `0.467513 < 1/2` (`GF-265`), the polylogarithmic partition deadline `M_N ≪ N (log N)^4 (log log N)^{20}` (`GF-269`), and super-logarithmic full-head uniformity (`GF-267`), none establishes `D^+ < 1`, a nontrivial digit-frequency bound, disjunctivity, or normality. Pre-clearing adelic masking (`BA-127`), universal node-depth conservation (`BA-127`), Fouvry's global-modulus ray wall (`BA-128`), and selective-retention obstructions (`BA-131`) precisely locate the remaining gap. (For `BC-01` `√2`, Phase 42 adds no new theorem beyond `GF-259`/`GF-261`.)
  - Why `BC-24` (`L(1, χ_{-3}) = π/(3√3)`) stays `open` across all five distributional fields: Track B5 (`GF-268`) establishes unconditional intrinsic base-`b` run, periodic-block, transition (`T(N) ≥ 0.4722 ln N - O_b(1)`), finite discrepancy-gap (`1 - D_N ≥ (0.236 ln N - O_b(1))/N`), and short-prefix word-complexity laws. Under [docs/benchmarks/SCHEMA.md](../../docs/benchmarks/SCHEMA.md) (line 129), density-zero transition counts (`O(log N)`) do **not** establish `digit_frequency_status = nontrivial_bound` or `discrepancy_status = strict_upper_bound` (`D^+ < 1`), exactly as for `BC-08` (`π`) and `BC-09` (`ln 2`).
  - Why `BC-50` (`α(2,3)α(2,5)`) and `BF-03` stay `discrepancy_status = strict_upper_bound`: Track H2 (`GF-276`) slashes the slack above `4/11` by 15 orders of magnitude from `2.85 × 10^{-30}` (`GF-241`) to `2.85 × 10^{-45}`, improving `discrepancy_summary` / `summary` without settling `D^+ ≤ 4/11` or normality.
  - Why `BF-18` and `BF-26` stay `partial`: Track E/F (`GF-273`, `GF-274`) improve `D^+(E*(2); 2) ≤ 0.994447110`, `D^+(E(4..16); 2)`, `f_1^+(E_+(2^{15})) ≤ 0.502541799`, `f_1^+(E_+*(2^{14})) ≤ 0.506904887`, and the octal saving to `> 9.1243 × 10^{-26}`, without crossing `1/2` for binary `E_+(2^{15})`, `E_+*(2^{14})`, `E*(2)`, `E(4)` or `0.118194622` for octal `E_+(8)`.
  - Why `BF-21` (`BC-45` Kempner–Fredholm) and `BF-27` (`Y_{b,m}`, `m ≥ 3`) stay `resolved`: Wildcard Sonnet (`GF-278`) classifies *rational quotients* `mK/d` (`d ≥ 2`), while `BF-21` / `BC-45` cover `d = 1` (already `resolved`); Wildcard Gemini (`GF-279`, `GF-280`) resolves the binary Mahler reciprocal `Y_b = Y_{b,2} = 1/X_b` (`EA-25`), whereas `BF-27` is defined strictly for `m ≥ 3` (already `resolved`).
- **`barrier_status` (Objective 4) Editorial Choice for Wave IV:**
  - Consistent with Phase 41's conservative policy (`notes/phase41/w2-synthesis-literature-sonnet.md` §6.1), we recommend **keeping all `barrier_status` values unchanged** by default, while flagging two specific candidates created/strengthened by Phase 42 — **`BC-13`** (`BA-123` + new `BA-129` doubled-log partition floor) and **`BC-24`** (new `BA-129` doubled-log partition floor + `GF-268` `CC-50`-type `W_post = O(log q_n)` window cap) — alongside pre-existing `barriers.toml` vs benchmark `no_barrier_recorded` entries (`BC-10`, `BC-12`, `BC-13`, `BC-17`, `BC-18`, `BC-36`, `BC-43`, `BF-05`, `BF-09`) so Wave IV can apply one uniform semantic policy if it ever decides to count partition/representation barriers in `barrier_status`.

### 2.2 Complete 50-Constant Sweep (`BC-01`–`BC-50`)

| Constant(s) | Current Status | Phase 42 Hit & New Links (`registry_ids`) | Recommended Wave IV Text / Metadata Updates (No Status Flip) |
|---|---|---|---|
| `BC-01`–`BC-07` (Algebraic irrationals) | `open` (`barrier_proved`) | No new Phase 42 result | Unchanged |
| `BC-08` (`π`) | `open` (`barrier_proved`) | `GF-269` (standalone hex BBP slots in radix 30 at `N (log N)^5 (log log N)^{20}`), `GF-276` (`π/4` via `BC-23`) | Note in `notes` that `GF-269` gives standalone radix-30 partitions for each individual hex BBP slot `16^{-k}/(8k+j)` (`j ∈ {1,4,5,6}`), leaving a common 4-slot BBP partition and all digit laws open |
| `BC-09` (`ln 2`) | `open` (`barrier_proved`) | `GF-264`, `GF-265`, `GF-266`, `GF-267`, `GF-269`, `GF-270`, `GF-271`, `GF-275` (`BA-126`–`BA-128`, `BA-130`–`BA-131`) | Append `GF-264`–`GF-267`, `GF-269`–`GF-271`, `GF-275` to `registry_ids`; update `notes` with 24-node `(1/14, 4/7)` combined rate `< 1/2` (`GF-265`), adelic masking & node-depth floor (`GF-266`), 16× & super-log ray widening + Fouvry wall (`GF-267`), polylog partition deadline `N (log N)^4 (log log N)^{20}` (`GF-269`), `R_G ≥ M_G` disproof & `μ = Ω = 2, C_t ≤ 1` (`GF-270`, `GF-271`), and growing-head diagonal Haar mass (`GF-275`) |
| `BC-10` (`ln 3`) | `open` (`no_barrier_recorded`) | `GF-269`, `GF-270`, `GF-276` (`GF-264` finite 44-arg search) | Append `GF-269`, `GF-276` to `registry_ids`; update `notes` with native radix-6 polylog deadline `O(N (log N)^5 (log log N)^{20})` (`GF-269`) and seam-safe binary digit cost `1` nat/bit (`GF-276`) |
| `BC-11` (`ln 10`) | `open` (`no_barrier_recorded`) | `GF-269`, `GF-270`, `GF-276` | Append `GF-269`, `GF-276` to `registry_ids`; update `notes` with polylog dyadic Taylor deadline (`GF-269`) and seam-safe binary digit cost `(log 2)/log(3/2)` (`GF-276`) |
| `BC-12` (`π²`) | `open` (`no_barrier_recorded`) | `GF-276` | Append `GF-276`; record normalized odd cost `4/5` nats per common binary digit on the four-band row (`GF-261`/`GF-276`) |
| `BC-13` (`arctan(1/2)`) | `open` (`no_barrier_recorded`) | `GF-264` (Gaussian witness), `GF-269` (`BA-129`), `GF-276` | Populate previously empty `registry_ids` with `["GF-264", "GF-269", "GF-276"]` (and `GF-259`); update `notes` with Gaussian witness `arctan(1/3) + arctan(1/7)`, unsplit Gregory-pair doubled-log floor `M_N ≥ 2N(log_2 N - 2 log_2 log_2 N - O(1))` (`BA-129`), and seam-safe full binary cost `1 + ln 2` (`GF-276`) |
| `BC-14`, `BC-15`, `BC-19`–`BC-21` | `open` | No new Phase 42 result | Unchanged |
| `BC-16`, `BC-17`, `BC-18` (`e`, `1/e`, `e²`) | `open` | `GF-276` | Append `GF-276`; note exact Padé coprimality CRT classes `S_{x,p}` (`n mod 3 ∈ {0, 2}` at `x = 2`, even `b`) and `log b` (uniform) vs `(log b)/2` (seam-safe) nats per correct digit |
| `BC-22` (`ζ(3)`) | `open` (`barrier_proved`) | `GF-276` | Append `GF-276`; record normalized odd costs `6` and `3` nats per common binary digit on the two order-3 BBP rows |
| `BC-23` (`L(1, χ_4) = π/4`) | `open` (`no_barrier_recorded`) | `GF-276` | Populate previously empty `registry_ids` with `["GF-276"]`; record first odd-band elimination (35× fast minus 34× slow arctan identity) and full seam-safe binary cost `ln 42 + 1/3` nats/bit |
| **`BC-24` (`L(1, χ_{-3})`)** | **`open`** (all 5 dist. fields stay `open`) | **`GF-268`**, `GF-269` (`BA-129`), `GF-270` | Append `GF-268`, `GF-269` to `registry_ids`; add Alladi–Robinson (1980) / Hata (1993) to `external_sources`; **update `discrepancy_summary`** to record unconditional base-`b` laws from `GF-268` (`μ < 8.31`, period-`d` cap `L < 7.31 u + 8.31 d`, transitions `≥ 0.4722 ln N - O_b(1)`, `1 - D_N ≥ (0.236 ln N - O_b(1))/N`, `> 0.1367 L` distinct `L`-words; Hata 1993 sharpens to `4.603`, `0.6549 ln N`, `> 0.2775 L`, still `O(log N)` with `D^+ < 1` open); **update `notes`** replacing `"no constant-specific result"` with `GF-268`, `BA-129` doubled-log floor for unsplit pairs, and `GF-270` stretched-exponential ternary dissection |
| `BC-25` (`L(1, χ_8)`) | `open` (`no_barrier_recorded`) | `GF-269`, `GF-270` | Append `GF-269`; update `notes` with polylog native radix-6 partition deadline `O(N (log N)^5 (log log N)^{20})` (`GF-269`) and stretched-exponential dyadic dissection (`GF-270`) |
| `BC-26` (`L(1, χ_{12})`) | `open` (`no_barrier_recorded`) | `GF-276` | Populate previously empty `registry_ids` with `["GF-276"]`; replace `"No constant-specific result"` in `notes` with first odd-band elimination (11× native minus 10× split hyperbolic identity) and full seam-safe binary cost `2 ln 2 (ln 2 + (1/2) ln 3 + ln 5 + 1/3) / ln 3` nats/bit |
| `BC-27`–`BC-30`, `BC-32`–`BC-36` | Various (`resolved` / `open`) | `BC-29` (`E_2²`) & `BC-31` (`E_2⁴`): `GF-272` (§5 CM odd-part tightness / width law, external CM inputs) | Optional note on `BC-31` (`E_2⁴`) noting `log odd(a_4(n))/log n → 1/2, v_2(a_4(n))/log n → 0` (`GF-272`, external CM inputs; digit law open); all statuses unchanged |
| `BC-37`–`BC-41`, `BC-43` | Various | None directly (`E*(2)` and `E(4..16)`, `E_+(2^{15})` are in `BF-18`/`BF-26`, not `BC-37`–`BC-39`) | Unchanged |
| `BC-42` (Reciprocal Fibonacci `ψ`) | `open` (`barrier_proved`) | `GF-276` | Append `GF-276`; note per-correct-digit lower cost `(3 log b / π² + o(1)) N` nats/digit |
| `BC-44` (Cahen's constant) | `open` (`barrier_proved`) | `GF-276` | Append `GF-276`; note even-Egyptian per-correct-digit cost in `[(log b)/3 - o(1), (log b)/2 + o(1)]` |
| `BC-45` (Kempner–Fredholm) | `resolved` (control) | `GF-278` (rational quotients `mK/d`, `d ≥ 2`) | Status `resolved` unchanged; optional comparative remark in `notes` pointing to `GF-278` for quotients `mK/d` (`d ≥ 2`) |
| `BC-46`–`BC-48` | `resolved` (controls) | No new Phase 42 result | Unchanged |
| `BC-49` (`α(2, 3)`) | `resolved` (control) | `GF-276` (reciprocal `1/α(2, 3)`) | Status `resolved` unchanged; append `GF-276` and note single prescribed-start test on `[3t, 9t)` with `2s`-th moment `O_{s,h}(t^s)` for `1/α(2, 3)` |
| `BC-50` (`α(2, 3) α(2, 5)`) | `strict_upper_bound` (`barrier_proved`) | `GF-276` | Append `GF-276`; update `discrepancy_summary` from `4/11 + 2.85 × 10^{-30}` (`GF-241`) to **`4/11 + 2.85 × 10^{-45}`** (`GF-276`, 15 orders of magnitude sharper); status unchanged |

### 2.3 Complete 27-Family Sweep (`BF-01`–`BF-27`)

| Family | Current Status | Phase 42 Links | Recommended Wave IV `summary` / `open_frontier` Updates (No Status Flip) |
|---|---|---|---|
| `BF-01` | `resolved` (`lean`) | `GF-276` (reciprocal control) | Unchanged (`notes`/cross-ref optional) |
| `BF-02` | `partial` (`lean+paper`) | `GF-276` | Add degree `130` and infinite cyclic-descent family `4 · 178481^r` (`r ≥ 0`) in `summary`; keep `2^r` (`r ≥ 8`, including `256`) and `X² − 2X` in `open_frontier` |
| `BF-03` | `strict_upper_bound` (`paper`) | `GF-276` | Update `α(2, 3) α(2, 5)` ceiling to `4/11 + 2.85 × 10^{-45}` (`GF-276`, 15 orders of magnitude tighter than `GF-241`) |
| `BF-04` | `resolved` (`lean`) | None | Unchanged |
| `BF-05` | `classified` (`lean`) | `GF-267`, `GF-275` | Add `GF-267` (16× widening to `γ < 1`, super-log full heads `A(0, S) = 0`, Fouvry wall `BA-128`) and `GF-275` (rational-matroid Hall test, 4-tuple exact joint dimension `(2 + 1/28, 2 + 5/32)`, 4-ray unweighted positive resets, growing-head diagonal Haar mass `[1 − 3Δ/(2M), 1 − Δ/(2m)]`) |
| `BF-06`, `BF-07` | `resolved` / `partial` | `GF-275` (comparative) | Unchanged |
| `BF-08` | `partial` (`lean+paper`) | `GF-272` | Note `GF-272` §5 CM odd-part tightness (`r = 2`) and `v_2(a_4(n))/log n → 0` (`r = 4`, external CM input; digit laws remain open) |
| `BF-09` | `partial` (`lean+paper`) | `GF-272` (`BA-134`) | Add `GF-272` exhaustive falling-factorial decision over all integer polynomial operators `P(D)` at any coprime `d` (excluding all `P` at `d = 3`, explicit laws at `d = 7, 9, 25`) |
| `BF-10` | `classified` (`lean+paper`) | `GF-276` | Note `GF-276` single prescribed-start test & all-even `2s`-th moment bound for `1/α(2, 3)` |
| `BF-11` | `resolved` (`lean+paper`) | `GF-272` (`BA-134`) | Add `GF-272` universal multi-clock quadratic `q`-series word-frequency algorithm in `ℚ(√(A_i/A_j))`, dense degree-`2^r` spectrum, fixed `ψ(1/2)/d` order `0`, `φ(-1/2)/d` order `1` through `d ≤ 50,000`, dilated minima `255`/`527`, `d = 7` exclusion, and polygonal partial-theta differences |
| `BF-12`–`BF-17` | Various | None directly (except `BF-13` cross-ref `GF-272`) | Unchanged |
| `BF-18` | `partial` (`lean+paper`) | `GF-273`, `GF-274` (`BA-132`) | Update `E(4), E(8), E(16)` ceilings (`0.873994035096`, `0.815649731172`, `0.797087751103`), high-plateau stationary exclusion, and `E*(2)` / `E_+(2^{15})` / `E_+(8)` advances |
| `BF-19` | `partial` (`paper`) | `GF-275`, `GF-276` | Add `GF-275` normal sparse-injection `n^{o(1)}`-denominator counterexample and `GF-276` residue-sensitive `±3, ±2, ±1 mod 9` full-depth gap gate for `C_1(3)³` |
| `BF-20` | `resolved` (`lean+paper`) | `GF-276` | Add `GF-276` quantitative cap-`M` Hausdorff dimension gap and mixed-radix almost-sure joint normality for real-analytic tuples under unpaired Bernoulli measures |
| `BF-21` | `resolved` (`paper`) | `GF-278` (comparative) | Unchanged (`BF-21` is `d = 1`; optionally cross-reference `GF-278` for rational quotients `mK/d`) |
| `BF-22` | `open` (`barrier_proved`) | None | Unchanged |
| `BF-23` | `open` (`barrier_proved`) | `GF-264`–`GF-267`, `GF-269`–`GF-271`, `GF-275`, `GF-276` | Add Phase 42 breakthroughs (`GF-265` 24-node rate `< 1/2`, `GF-266` adelic masking `BA-127`, `GF-267` ray widening & Fouvry wall `BA-128`, `GF-269`–`GF-271` polylog partitions, `R_G < M_G`, `μ = Ω = 2` & `BA-129`–`BA-131`) |
| `BF-24` | `open` (`barrier_proved`) | `GF-269`, `GF-271`, `GF-276` | Add standalone octal/hex BBP polylog slot partitions (`GF-269`), selective `ℤ[1/6]` polylog rescues of `Li_3(2/3)` & `Li_4(3/4)` (`GF-271`), and normalized BBP digit costs (`GF-276`) |
| `BF-25` | `resolved` (`paper`) | `GF-277`, `GF-279`, `GF-280` (comparative) | Unchanged |
| `BF-26` | `partial` (`lean+paper`) | `GF-273`, `GF-274` (`BA-132`) | Update `D^+(E*(2); 2) ≤ 0.994447110` (also fix stale Phase 40 `0.998422979` in `open_frontier`!), width-22,000 carry recovery (`0.001609059`), `1 0^g 1` (`g < 432`), collision-entropy equality, high-plateau stationary exclusion, signed `E_+(2^{15}) ≤ 0.502541799` / `E_+*(2^{14}) ≤ 0.506904887`, octal saving `> 9.1243 × 10^{-26}`, and multi-block pricing minimality (`BA-132`) |
| `BF-27` | `resolved` (`lean+paper`) | `GF-279`, `GF-280` (contrast `m = 2`) | Status `resolved` unchanged (strictly `m ≥ 3`); contrast in `summary` with `GF-279`/`GF-280` resolving binary `m = 2` (`Y_b = 1/X_b`, `EA-25`) |

> **Wave IV Benchmark Schema Hygiene Reminder ([docs/benchmarks/SCHEMA.md](../../docs/benchmarks/SCHEMA.md), Rule 5):** Every string field in `classical-constants.toml` and `arithmetic-families.toml` (including `notes`, `discrepancy_summary`, `summary`, `open_frontier`, `external_sources`, `radix_results`, `control_provenance`) must contain **ZERO ASCII `*`, `\`, `$`, backticks `` ` ``, or `|`**. Use `∗` (U+2217), `∣` (U+2223), `‖·‖`, `×`, and plain Unicode superscripts/subscripts (`²`, `³`, `⁻`, `⁺`). Also update `[meta].status_as_of` in both files from `"Phase 41"` to `"Phase 42"`.

> **Optional Future `BF-28+` Families (Not Required for Wave IV):** Three rich new families opened in Phase 42 sit outside existing `BF-01`–`BF-27` definitions: (i) Stern partial-sum series `d^{-1} Σ s(n) b^{-o n^k}` (`GF-277`), (ii) rational quotients `mK_{b,c}/d` of Kempner–Mahler constants (`GF-278`), and (iii) dense automatic/morphic constants & quotients (`τ_b, Y_b/d, ρ_b, P_b, Φ_b`, `GF-279`/`GF-280`). Keeping them registered in `GF-277`–`GF-280` without inflating `BF` in Wave IV preserves clean longitudinal comparisons while leaving `BF-28+` as an explicit future option.

### 2.4 Expansion Atlas Audit (`EA-25`, Mahler Reciprocal `Y_b = 1/X_b`)

As flagged by `W1-W-Wildcard-Gemini` ([w1-wildcard-gemini.md](w1-wildcard-gemini.md), line 268), [`docs/atlas/expansions.toml`](../../docs/atlas/expansions.toml) entry `EA-25` (line 592) currently states:
> `distribution = "Y_b ∉ K_b and Y_b is nonnormal, with 2/b² ≤ D⁻ ≤ D⁺ ≤ 1 − 4/(15b²) (GF-32)..."`

That omits `GF-32`'s explicit **`b ≥ 3`** qualifier on `2/b² ≤ D⁻`: at `b = 2`, `2/b² = 1/2 > Y_2 ≈ 0.35018386544 = D_∞(Y_2; 2)` (whereas `GF-32` itself proved `D⁻(Y_2; 2) ≥ 1/4`). Furthermore, `GF-279` and `GF-280` now replace `EA-25`'s brackets with exact transcendental closed forms across all `b ≥ 2` and the full Fermat-order scaling dichotomy for `Y_b/d`. The exact drop-in repair for `EA-25` is provided in §4.5.

---

## §3 §9 External Literature & Priority Audit

> **Provisionality Caveat.** **Cross-provider AI review is not independent human peer review**, and no MathSciNet / zbMATH search or human specialist consultation was conducted in Phase 42. Every priority and novelty boundary below is **strictly provisional** pending independent human specialist review and primary-text verification where noted.

### 3.1 External Inputs & Literature Attribution Table

| Reference (Author, Year, Venue) | Cited Result / Role in Phase 42 | Primary Access in Repo | Phase 42 Consumers | Attribution & Priority Boundary |
|---|---|---|---|---|
| **Breuillard–Varjú (2019)**, *Acta Math.* **223**(2), §5.2 Prop. 24 | Small `L²` geometric-progression residue energy forces a low-degree, small-Mahler-measure polynomial annihilator mod `p` | Recorded from DOI / Track C Astra (not full-text read locally) | `GF-269`, `GF-270`, `GF-271` (via W3) | **External input**; unconditional. Track C Astra's contribution is combining Prop. 24 + Dobrowolski with prime-index disjointness and small-order divisor-free counting to obtain uniform polylog subset-sum banks for `B^m/m` (priority provisional). |
| **Dobrowolski (1979)**, *Acta Arith.* **34**, 391–401 | Lower bound `log M(α) ≫ (log log D / log D)³` for non-cyclotomic algebraic integers of degree `D` | Standard classical result (DOI linked; not opened locally) | `GF-269` | **External input**; forces Breuillard–Varjú's annihilator to be cyclotomic, capping `ord_p(B) = O(L log L)`. |
| **Fouvry (1985)**, *Invent. Math.* **79**, 383–407 (and *Astérisque* 1987 survey §3, (3.3)) | Positive proportion of primes `q ≤ S` satisfy `P^+(q − 1) > q^{0.668}` (below `0.6687`; Baker–Harman 1998 `0.677` unused) | Standard classical result (recorded, not opened locally) | `GF-267`, `BA-128` | **External input**; yields `log T(S) ≥ c_1 S^{0.66}` and divergence of global-modulus `T(S)/√N` at `S ≥ C_0 (log N)^{1/0.66}`. |
| **Alladi–Robinson (1980)** / **Hata (1993)**, *Acta Arith.* **63**, 335–349 | Irrationality measure `μ(π/√3) ≤ 8.309986…` (Alladi–Robinson, cited in Hata 1993) and `μ(π/√3) ≤ 4.601579…` (Hata 1993 Thm 1.2) | Recorded (not opened locally); Track B5 gives a **self-contained** Laplace–Legendre proof of the Alladi–Robinson exponent `8.309986…` | `GF-268` (`BC-24`) | **No novelty claimed for `μ < 8.31`** (explicitly attributed to Alladi–Robinson; Hata 1993 is sharper). Track B5's contribution is the self-contained algebraic-parity (`A_n` odd, `a_n = O(log n)`) post-clearing window analysis and explicit base-`b` digit inequalities for `BC-24` (historical priority of those digit bounds unestablished). |
| **Marcovecchio (2009)**, *Acta Arith.* **139**, 147–184, Thm 1.1 | `μ(ln 2) < 3.57455391` | Recorded (`CC-50` / Phase 36) | `GF-271`, `BA-131` | **External input**; used in Track C Dual Obstruction III to exclude diverging gaps and `p ≥ 5` full single-model cells under real-error hypotheses. |
| **Bourke–Hitchcock–Vinodchandran (2005)**, *Theoret. Comput. Sci.* **349**, 392–406, Thms 5.4 & 5.10 | Aligned block-entropy characterization of finite-state dimension `dim_FS` and strong dimension `Dim_FS` | Audited in Phase 40; URL linked | `GF-270`, `GF-272`, `GF-275`, `GF-278`, `GF-279`, `GF-280`, `BA-135` | **External input**; standard finite-state dimension interface across all Phase 42 zero-dimension proofs. |
| **Doty–Lutz–Nandakumar (2007)**, *Inform. and Comput.* **205**, 1640–1651 | Rational-translation invariance of `Dim_FS` | Recorded (not opened locally) | `GF-270` (Prop. 4.5) | **External input**; isolates `Dim_FS(z_sq; 2) = 0` after subtracting rational prefixes `P_J`. |
| **Granville–Soundararajan (1999)**, arXiv:math/9911246, Cor. 1 | Halász-type decay of multiplicative mean values | Partially read in Phase 41 (`notes/phase41/w2-synthesis-literature-sonnet.md` §2.1) | `GF-274` (published `0.118194622` octal budget comparison only; NOT used in Tracks E/F §§1–5 or in the new coupled saving itself!) | **External input** (via `GF-252` only). |
| **Billingsley (1972)** / **Mertens (1874)** | Poisson–Dirichlet / stick-breaking prime-factor limit `T(u)` and reciprocal-prime sums | Classical; Mertens page linked in `s0-audit-automata-ray-lambert-sol.md` | `GF-267`, `GF-273`, `GF-274`, `GF-275` | **External input**; feeds Track E/F stick-breaking stop-loss/CDF recurrences and Track B4.2 Mertens product. |
| **Reznick (2008)** (*J. Integer Seq.* **11**) / **Northshield (2022)** (*Fibonacci Quart.* **60**(5)) / **Heuberger–Krenn–Lipnik (2022)** | Reznick: equidistribution of consecutive Stern pairs `(s(n), s(n+1))` on primitive pairs; Northshield: generalizations of Reznick's formula; HKL: real growth of Stern summatory function | Links recorded in Track W-Astra (`w1-wildcard-astra.md` §W3) | `GF-277` | Classical foundation for `(s(n), s(n+1))`. Natural-density classification of the summatory coordinate `H(n) mod d` for arbitrary `d` (including `H(n) ≠ 3 mod 4` and the `3`-adic `3/4, 9/8` bias) and polynomial-clock Stern digit laws appear new (**provisional pending human review**). |
| **Moree (2008)**, MPIM Preprint 2008-111, Thms 1–2 (Hooley–Lenstra GRH density) | Conditional (GRH) density of primes in arithmetic progressions with a prescribed primitive root | Preprint PDF linked in W3 §4 (not locally archived) | `GF-278` (W3 §4 **Conditional** GRH density `δ_k` only) | **External input** + **Conditional (GRH)**; unconditional finite instances up to order `1,000` (`d = 6446·3^{1000} + 1`) do NOT use Moree or GRH. |
| **Mahler (1929)**, *Math. Ann.* **101**, 342–366 (and **Mahler 1933**, *J. Reine Angew. Math.* **169**, 61–66) | 1929: transcendence of signed Thue–Morse series `Y_b`; 1933: `p`-adic Hermite–Lindemann theorem | Classical (1933 DOI linked in S0; 1929 standard) | `GF-279` (1929 transcendence of `Y_b`, hence `τ_b`); `GF-258`/`GF-275` (1933) | **External input**; transcendence commentary only — all discrepancy formulas in `GF-279`/`GF-280` are self-contained. |
| **Dekking (1977)** (*Indag. Math.*) & **Dekking (1992)** | 1977: direct transcendence of `τ_b`; 1992: exact cylinder frequencies of Thue–Morse and Fibonacci measures | 1992 linked in `r6-review-wildcard-gemini-sol.md` | `GF-279` | **External input** for 1977 transcendence; 1992 frequencies are independently re-proved from first principles in `w1-wildcard-gemini.md` Lemma 2.1 & Thm 5.1. |
| **Allouche (1992)**, Thm 1 | Exact factor complexity `4L` (`L ≥ 7`) of regular paperfolding | Recorded (classical) | `GF-279` (sharpness of paperfolding floor only; NOT needed for the lower bound in Thm 1.2) | **External input** (sharpness remark only). |
| **Alessandri–Berthé (1998)**, §§1–2; **Lothaire (2002)** Ch. 2; **Allouche–Shallit (2003)** Ch. 5–6, §§10.9, 14.4; **Queffélec (2010)** Ch. 5 | Three-distance Sturmian frequencies, intercept monotonicity, Büchi–Bruyère logical characterization of `k`-automaticity, unique ergodicity of primitive substitutions | Standard monographs/papers (recorded) | `GF-279`, `GF-280` | **External input**; Büchi–Bruyère (`FO(ℕ, +, V_2)`) supplies 2-automaticity of the borrow sequence of `D_∞(P_b; b)`. Also note **Allouche–Cosnard (1983)** (kneading order, distinct from lex order) and **Berstel (1994)** / **Allouche–Currie–Shallit (1998)** (`t` as max overlap-free word starting with `0`). |
| **Ferenczi–Mauduit (1997)** | Transcendence of Sturmian numbers | Recorded (via Adamczewski–Bugeaud 2007) | `GF-279` (commentary) | **External input** (transcendence commentary only). |
| **Adamczewski–Bugeaud (2007)**, *Ann. of Math.* **165**, Thms 1.1 & 1.3 | Transcendence of all irrational `k`-automatic real numbers and subword-complexity obstruction for algebraic numbers | Standard classical theorem (recorded) | `GF-279` (transcendence of `D_∞(ρ_b; b)` and `D_∞(P_b; b)`) | **External input**; transcendence of `D_∞(P_b; b)` additionally uses `w1-wildcard-gemini.md` Step 5's self-contained irrationality proof (`δ_b ∉ ℚ`). |
| **Bugeaud (2011, 2012)** & **Coons (2013)** | Bugeaud: rational approximation of Thue–Morse–Mahler values & *Distribution Modulo One*; Coons: asymptotics of degree-1 Mahler functions | Recorded (contextual comparison) | `GF-279`, `GF-280` | Contextual literature only (distinct from exact orbit-discrepancy closed forms and Fermat-order scaling dichotomy; **priority provisional**). |
| **Other Phase 42 External Inputs** | **Selberg upper-bound sieve** (Halberstam–Richert / Ford–Luca–Pomerance §5, used in `GF-267` B4.2); **Montgomery** *Ten Lectures* Ch. 16 Thm 16.3 (Erdős–Turán, `GF-267`); **PNT** with de la Vallée Poussin error & **Rosser–Schoenfeld** (`GF-265`–`GF-271`, `GF-276`); **Serre (1985)** (`GF-272` §5 CM only, unaudited); **Ghidelli (2019)** arXiv:1910.05070 (`GF-276` cubic gap context); **Li (2022)** Thm 1.5 arXiv:1811.06484 v2 (`GF-276` cap-`M` mixed-radix joint normality, non-effective); **Manai (2025)** arXiv:2508.09319 (flagged in `p3-published-papers-audit-sonnet.md` for future Paper I/VII updates) | Phase 40–42 records | See entries | All explicitly segregated under `inputs` in §5. |

### 3.2 Provisional Priority Assessment by Phase 42 Result Family

1. **Clearly original within this program (subject to human specialist search):** Track A's 24-node `ln 2` identity beating `CC-01`'s combined rate `1/2` (`0.467513`) & kernel-verified `D=191` dual exclusion (`GF-264`/`GF-265`); Track B's adelic masking barrier (`BA-127`), `A(0, S) = 0` full-head zero-valuation theorem & super-logarithmic ray cutoff (`GF-267`); Track C Astra's uniform polylogarithmic subset-sum bank `L^4 l^{20}` for `B^m/m` and elementary prime-power vector bank (`GF-269`); Track C Dual's disproof of `R_G ≥ M_G`, `μ = Ω = 2, C_t ≤ 1` polylog synthesis, and `Ω ≤ 2` squared-log lower bound (`GF-270`/`BA-130`); Track D's universal multi-clock quadratic `q`-series word-frequency algorithm & dense degree-`2^r` spectrum (`GF-272`); Track E/F's tapered-deficit `E*(2) ≤ 0.994447110`, collision-entropy equality, and multi-block pricing minimality (`GF-273`/`GF-274`/`BA-132`); Wildcard Astra's all-modulus Stern partial-sum density formula (`GF-277`); Wildcard Sonnet + W3's Kempner–Mahler polygon/zero-avoidance/reciprocity classification and unconditional ternary order `1,000` (`GF-278`); Wildcard Gemini's Finite-Depth Extremal-Endpoint Principle, exact `D_∞(Y_2; 2) = Y_2`, `D_∞(ρ_2; 2)`, `D_∞(P_2; 2)`, `D_∞(Φ_b; b) = 1 - 1/b`, and Fermat-order commutator/mixed-denominator dichotomy (`GF-279`/`GF-280`).
2. **Explicitly non-original / attributed classical ingredients:** Alladi–Robinson's `μ(L(1, χ_{-3})) < 8.31` (self-contained re-derivation in `GF-268`; surpassed by Hata 1993 `< 4.602`); Dekking (1992) word frequencies for Thue–Morse & Fibonacci; Berstel (1994) maximal overlap-free word `t`; Reznick (2008) primitive-pair equidistribution of `(s(n), s(n+1))`; Landau–Mignotte and Rankin divisor bounds (`GF-270`).

---

## §4 Stage 0 Audit Precision Repairs (Exact Drop-In Diffs for Wave IV)

All five drop-in diffs below were constructed against verbatim `HEAD` (`8ca98e2`) and verified in Python via `tomllib` (zero syntax errors; all schema invariants preserved). Wave IV should apply these alongside the new Phase 42 entries.

### 4.1 `BA-122` in `docs/atlas/barriers.toml` (L1974–L1989)

Restores G5's load-bearing vanishing-shifted-depth hypothesis (`max k_i M_i ≤ (1 + o(1)) P` / `δ_m → 0`), removes the false `"non-fixed-S"` / `"growing prime set"` characterization of the 12-node identity (whose support is fixed `S_12`), repairs the inverted Baker-constant `bypass_conditions`, and updates `lean_scope` and `sources` per [s0-audit-bank-log-gemini.md](s0-audit-bank-log-gemini.md) §2.6.

```diff
--- a/docs/atlas/barriers.toml
+++ b/docs/atlas/barriers.toml
@@ -1974,17 +1974,17 @@ sources = ["notes/phase41/w1-partitions-sonnet.md", "notes/phase41/w1-joint-cell
 [[barrier]]
 id = "BA-122"
-name = "Fixed-S growing-order search barrier: logarithmic denominators of growing searches over a fixed prime set are at least half the precision"
+name = "Fixed-S vanishing-shifted-depth barrier: fixed-S dyadic logarithm identities with vanishing shifted binary depth have odd rate at least 1/2"
 category = "proof_mechanism_limitation"
 registry_ids = ["GF-250"]
 expansion_ids = []
 benchmarks = ["BC-09"]
-target_property = "Prime-band cancellation rates below 1/2 for logarithm identities found by searching over a fixed finite prime set S with growing order."
-blocked_mechanism = "Exhaustive fixed-S multiplicative-relation search with a growing number of nodes."
-statement = "For fixed-S searches of growing order, a Matveev-type linear-forms-in-logarithms lower bound gives liminf log q_P / P ≥ 1/2, and the bound is sharp via the CC-01 identities. Hence rates below 1/2 require either a growing prime set or a non-multiplicative mechanism, as in the twelve-node identity with rate 1/10."
-witness_or_bound = "Matveev lower bound for linear forms in logarithms against the fixed prime set; sharpness via CC-01 (W1-GH-Astra G5)."
-bypass_conditions = "Growing prime sets, non-fixed-S identities such as the twelve-node tables of GF-249, or effective Baker-type bounds with better constants for the actual nodes."
+target_property = "Prime-band odd-denominator rates below 1/2 simultaneously with vanishing shifted binary depth (max k_i M_i ≤ (1 + o(1)) P or δ_m → 0) over a fixed finite prime set S."
+blocked_mechanism = "Fixed-S dyadic multiplicative-relation searches with vanishing shifted binary depth (clearing budget max k_i M_i ≤ (1 + o(1)) P and o(P) coefficient log-height, or sequences of fixed linear schedules with reduced shifted depth δ_m → 0)."
+statement = "For dyadic logarithm identities over a fixed finite prime set S with vanishing shifted binary depth—either growing-parameter families with termwise budgets min M_i log₂(1/|x_i|) ≥ (1 − o(1)) P, max k_i M_i ≤ (1 + o(1)) P and uniform coefficient log-height o(P), or sequences of fixed linear schedules with actual reduced shifted binary depth δ_m → 0 (sending n → ∞ first)—Matveev's linear-forms bound and E40-3 (Zsigmondy) force liminf log q_P / P ≥ 1/2, sharp via CC-01. Without the vanishing-shifted-depth hypothesis, fixed-S identities readily beat 1/2 (e.g., S = {3, 5} attains odd rate 1/3 at δ > 0.29, and the twelve-node identity of GF-249 over fixed S₁₂ = {3, 5, 11, 13, 17, 23, 29, 31, 41, 47} attains odd rate 1/10 at δ = 3/5)."
+witness_or_bound = "Matveev lower bound for linear forms in logarithms plus E40-3 (Zsigmondy) against the fixed prime set S under vanishing shifted binary depth; sharpness via CC-01; fixed-S counterexamples without vanishing depth at S = {3, 5} (rate 1/3) and S₁₂ (rate 1/10, GF-249)."
+bypass_conditions = "Allowing positive shifted binary depth δ > 0 (as in the S = {3, 5} identity at rate 1/3, the twelve-node fixed-S₁₂ identity of GF-249 at rate 1/10, δ = 3/5, and the 24-node identity of GF-265 at rate 1/14, δ = 4/7), growing the prime support S = S(P), or achieving non-clearing reduced-depth cancellation along a single uncontrolled diagonal sequence with changing coefficients."
 evidence_level = "Paper proof"
-lean_scope = "none (Paper proof with External input: Matveev linear forms in logarithms)"
-sources = ["notes/phase41/w1-log-frontiers-rays-astra.md", "scripts/phase41_log_frontiers_rays_astra.py"]
+lean_scope = "none (Paper proof with External inputs: Matveev linear forms in logarithms, Zsigmondy's theorem via E40-3, and prime number theorem)"
+sources = ["notes/phase41/w1-log-frontiers-rays-astra.md", "scripts/phase41_log_frontiers_rays_astra.py", "notes/phase42/s0-audit-bank-log-gemini.md"]

 [[barrier]]
```

### 4.2 `GF-245` in `docs/registry/GF.toml` (L3549–L3571)

Removes the spurious `"Weil-type"` external input (the bank lemma and global partition upper bound are 100% elementary — finite-field Fourier inversion, integer Hankel minor divisibility, Lagrange interpolation, and elementary prime-split divisor bounds; PNT enters only the lower bound) per [s0-audit-bank-log-gemini.md](s0-audit-bank-log-gemini.md) §1.7.

```diff
--- a/docs/registry/GF.toml
+++ b/docs/registry/GF.toml
@@ -3563,10 +3563,10 @@ lean = [
   "NormalityChecker.ArithmeticSynthesis.group_binary_depth_eq_of_unique",
   "NormalityChecker.ArithmeticSynthesis.denominator_depth_add_integral",
 ]
-proof = ["notes/phase41/w1-partitions-astra.md", "notes/phase41/w3-cross-track-exploitation-astra.md", "notes/phase41/reviews/r2-astrasol-part1-sonnet.md", "notes/phase41/reviews/r5-w3-exploitation-sonnet.md"]
-inputs = ["Prime number theorem with de la Vallée Poussin error term.", "Weil-type and Fourier-inversion estimates for the bank lemma as written in the cited note; polynomial-factorization and divisor-counting bounds (standard)."]
+proof = ["notes/phase41/w1-partitions-astra.md", "notes/phase41/w3-cross-track-exploitation-astra.md", "notes/phase41/reviews/r2-astrasol-part1-sonnet.md", "notes/phase41/reviews/r5-w3-exploitation-sonnet.md", "notes/phase42/s0-audit-bank-log-gemini.md"]
+inputs = ["Prime number theorem with de la Vallée Poussin error term (used for the lower bound only; the subpower bank lemma and global partition upper bound are 100% elementary via finite-field Fourier inversion, integer Hankel minor divisibility, Lagrange factor-height interpolation, and elementary divisor-counting bounds)."]
 computation = ["scripts/phase41_partitions_astra.py", "scripts/phase41_cross_track_exploitation_astra.py"]
 supersedes = ["GF-232"]
-related = ["GF-232", "GF-221", "GF-246", "GF-247", "GF-248", "GF-251"]
+related = ["GF-232", "GF-221", "GF-246", "GF-247", "GF-248", "GF-251", "GF-269", "GF-270"]

 [[result]]
```

### 4.3 `GF-250` in `docs/registry/GF.toml` (L3656–L3671)

Applies all three precision nits from [s0-audit-bank-log-gemini.md](s0-audit-bank-log-gemini.md) §2.6: (1) real vs rational schedule-class split for clearing depth vs reduced depth; (2) explicit separation of the six-node `(3/20, 5/8)` and four-node `(5/32, 3/4)` benchmarks; (3) exact G4 simultaneous-slope endpoint realization condition `C_l ≠ 0` along `n_j = C (∏ l)^j`.

```diff
--- a/docs/registry/GF.toml
+++ b/docs/registry/GF.toml
@@ -3659,14 +3659,14 @@ title = "Twelve-node ln 2 prime-band cancellation: full odd rate 1/10 and shifte
 topic = "classical"
 status = "paper"
 statement = """
-For the twelve-node identity of GF-249 the surviving length is 12 at slope 120, so the full odd log-denominator per precision bit has limsup rate 1/10 and the shifted binary denominator depth has limsup 3/5; on the fixed twelve nodes the exact schedule optimum is lexicographic (1/10, 3/5), against 3/20 and 5/8 for the six-node and four-node benchmarks. A mixed example with exceptional prime 3 has rate below 5/32. For the unsplit six-node sum no odd prime gives ray-constant chronological weights (W(7p) = 574 · 3^p). On uncovered windows an integer test (BA-111 test) gives lower frequency d₋ > 2/5, and over consecutive blocks the discrepancy obeys the explicit uniform bound D_N ≤ 100 p² (T+1)(J+2)³ p^(−J/16). Simultaneous local slopes at one prefix are governed by the same band equations.
+For the twelve-node identity of GF-249 the surviving length is 12 at slope 120, so the full odd log-denominator per precision bit has limit rate 1/10 and the shifted binary denominator depth has limsup 3/5; on the fixed twelve nodes the exact schedule optimum is lexicographic (1/10, 3/5) in (full odd rate, shifted clearing depth) over all positive real schedules and in (full odd rate, shifted reduced depth) over all positive rational schedules, strictly improving both the Phase 41 six-node benchmark (3/20, 5/8) and the Phase 40 four-node benchmark (5/32, 3/4) (1/10 < 3/20 < 5/32 and 3/5 < 5/8 < 3/4). A mixed example with exceptional prime 3 has rate below 5/32. For the unsplit six-node sum no odd prime gives ray-constant chronological weights (W(7p) = 574 · 3^p). On uncovered windows an integer test (BA-111 test) gives lower frequency d₋ > 2/5, and over consecutive blocks the discrepancy obeys the explicit uniform bound D_N ≤ 100 p² (T+1)(J+2)³ p^(−J/16). Simultaneous local slopes at one prefix are realized along n_j = C (∏ l)^j under the G4 endpoint condition C_l = Σ_{−h_i v_l(x_i) = K_l} a_i/h_i ≠ 0.
 """
 scope = """
 Paper proof with External input (prime number theorem); finite node tables and exact schedules are Finite certificates replayed in scripts/phase41_log_frontiers_rays_astra.py; the kernel-checked finite core is GF-249. Optimality is lexicographic for the specified fixed twelve nodes and scheduling problem only; global Pareto optimality over all identities is Open. Note that the combined shifted log-denominator rate is 1/10 + (3/5) ln 2 ≈ 0.515888, slightly above CC-01’s combined rate 1/2 despite the much smaller odd-denominator component, motivating multiobjective Pareto optimization. The rates are limsup statements about denominators, not digit frequencies, and no benchmark status changes. The d₋ > 2/5 statement is a lower frequency for the integer test on uncovered windows, not a discrepancy for ln 2. Cross-provider AI review is not independent human peer review.
 """
-proof = ["notes/phase41/w1-log-frontiers-rays-astra.md", "notes/phase41/reviews/r3a-ghijkl-sonnet.md"]
+proof = ["notes/phase41/w1-log-frontiers-rays-astra.md", "notes/phase41/reviews/r3a-ghijkl-sonnet.md", "notes/phase42/s0-audit-bank-log-gemini.md"]
 inputs = ["Prime number theorem; Taylor remainder estimates for log(1 + x)."]
 computation = ["scripts/phase41_log_frontiers_rays_astra.py"]
-related = ["GF-249", "GF-235", "GF-236", "GF-232", "GF-251"]
+related = ["GF-249", "GF-235", "GF-236", "GF-232", "GF-251", "GF-264", "GF-265", "GF-266", "GF-267"]

 [[result]]
```

### 4.4 `GF-256` in `docs/registry/GF.toml` (L3783–L3797)

Applies all three repairs from [s0-audit-automata-ray-lambert-sol.md](s0-audit-automata-ray-lambert-sol.md) §4 and [p2-candidate-g-outline-sonnet.md](p2-candidate-g-outline-sonnet.md) §3: (1) title replaces `"the even-order family"` with `"a binary simply normal family that fails order two"`; (2) odd-prime-power zero-drift via involution is restricted to `E` and `E³`, while unary `θ₃` (e.g. `θ₃(1/2)/7` with forcing-period drift `4 mod 7`) and even coprime `d` close via general forcing-period drift copies; (3) separates `{Y}` (`5/12 + √3/72`) from `|Y|` (`7/12 − √3/72`) for `Y = (DE + D(E³))(1/2)/3 < 0`.

```diff
--- a/docs/registry/GF.toml
+++ b/docs/registry/GF.toml
@@ -3783,16 +3783,16 @@ related = ["GF-238", "GF-254", "GF-256", "GF-257"]
 [[result]]
 id = "GF-256"
-title = "Exact word laws for Euler-derivative series P(D)F(1/b)/d at every odd d, the irrational one-frequency 5/12 + √3/72, the even-order family and a terminating finite-normality decision test"
+title = "Exact word laws for Euler-derivative series P(D)F(1/b)/d at every coprime d, the irrational one-frequencies 5/12 + √3/72 and 7/12 − √3/72, a binary simply normal family that fails order two and a terminating finite-normality decision test"
 topic = "classical"
 status = "paper"
 statement = """
-For F equal to Euler's function E, E³ or θ₃, a polynomial P and every denominator d coprime to the construction radix b (in particular every odd denominator in binary), the base-b word law of P(D)F(1/b)/d (with D = q d/dq) is exact and computable after radix-primary removal, because off-radix local factors have zero drift. The family D^j E³(1/2)/(3e), where e is odd and ord_e 2 is odd, is binary simply normal yet fails overlapping order-two normality. The real number (DE + D(E³))(1/2)/3 has a single binary one-frequency equal to the irrational number 5/12 + √3/72. At the denominator 17, exponents j ≡ 10 mod 16 and k ≡ 0 mod 8 give D^j E(2^(−k))/17 the exact order-two law with 3-bit masses (28, 23, 28, 23, 23, 28, 23, 28)/204. Square and hexagonal lattice theta series obey exact laws of the same type. A finite terminating test decides finite normality for the K2 family. Gap repulsion is required for the two-prime test.
+For F equal to Euler's function E, E³ or θ₃, a polynomial P and every denominator d coprime to the construction radix b (in particular every odd denominator in binary), the base-b word law of P(D)F(1/b)/d (with D = q d/dq) is exact and computable after radix-primary removal: for E and E³ at odd prime-power factors the half-period involution yields zero drift, whereas unary θ₃ (for example θ₃(1/2)/7, whose three-index forcing-period drift is 4 mod 7) and even coprime denominators close via the general forcing-period drift-copy automaton. The family D^j E³(1/2)/(3e), where e is odd and ord_e 2 is odd, is binary simply normal yet fails overlapping order-two normality. For the negative real number Y = (DE + D(E³))(1/2)/3, the fractional part {Y} has binary one-frequency 5/12 + √3/72 and the magnitude |Y| has binary one-frequency 7/12 − √3/72. At the denominator 17, exponents j ≡ 10 mod 16 and k ≡ 0 mod 8 give D^j E(2^(−k))/17 the exact order-two law with 3-bit masses (28, 23, 28, 23, 23, 28, 23, 28)/204. Square and hexagonal lattice theta series obey exact laws of the same type. A finite terminating test decides finite normality for the K2 family. Gap repulsion is required for the two-prime test.
 """
 scope = """
-Paper proof; the finite denominator-17 law is also kernel-checked in GF-254. The exact word law is for the stated rational points and polynomial operators; no claim is made at general q or for general P beyond the stated families. The irrational frequency 5/12 + √3/72 is an exact frequency for one binary digit, not a statement about full normality. The K2 decision test decides finite normality only. No pure Euler derivative is order-two normal at a primitive-root prime (BA-125). Cross-provider AI review is not independent human peer review.
+Paper proof; the finite denominator-17 law is also kernel-checked in GF-254. The exact word law is for the stated rational points and polynomial operators; no claim is made at general q or for general P beyond the stated families. The irrational frequencies 5/12 + √3/72 (for {Y}) and 7/12 − √3/72 (for |Y|) are exact single-digit frequencies of one negative real number, not statements about full normality. The K2 decision test decides finite normality only. No pure Euler derivative is order-two normal at a primitive-root prime (BA-125). Cross-provider AI review is not independent human peer review.
 """
-proof = ["notes/phase41/w1-euler-automata-astra.md", "notes/phase41/reviews/r3a-ghijkl-sonnet.md"]
+proof = ["notes/phase41/w1-euler-automata-astra.md", "notes/phase41/reviews/r3a-ghijkl-sonnet.md", "notes/phase42/s0-audit-automata-ray-lambert-sol.md", "notes/phase42/p2-candidate-g-outline-sonnet.md"]
 computation = ["scripts/phase41_euler_automata_astra.py"]
-related = ["GF-238", "GF-254", "GF-255", "GF-257"]
+related = ["GF-238", "GF-254", "GF-255", "GF-257", "GF-272"]

 [[result]]
```

### 4.5 `EA-25` in `docs/atlas/expansions.toml` (L575–L596)

Adds the omitted `b ≥ 3` qualifier on `2/b² ≤ D⁻` (with `GF-32`'s `D⁻(Y_2; 2) ≥ 1/4` at `b = 2`) and cross-links the exact 3-regime discrepancy (`GF-279`) and Fermat-order scaling dichotomy (`GF-280`) for Wave IV integration.

```diff
--- a/docs/atlas/expansions.toml
+++ b/docs/atlas/expansions.toml
@@ -587,8 +587,8 @@ convergence_rate = "super_geometric: the product truncated after J factors is ex
 carry_properties = "bounded: Y_b + b/(b − 1) has base-b digits 2·[s_2(m) even] for b ≥ 3"
 equivalence_class = ["regrouping:EA-38"]
-transfer_theorems = ["GF-32"]
+transfer_theorems = ["GF-32", "GF-279", "GF-280"]
 barriers = ["A4.2: the Thue–Morse product vanishes at every 2^k-th root of unity, so the unit circle is a natural boundary"]
-distribution = "Y_b ∉ K_b and Y_b is nonnormal, with 2/b² ≤ D⁻ ≤ D⁺ ≤ 1 − 4/(15b²) (GF-32). For b ≥ 3, Theorem A5.7 sharpens the upper bound to D⁺ ≤ max(1 − min(1/2, γ_b), β_2 − α_1), for example D⁺(Y_3; 3) ≤ 23/27. Scope of the benchmark pointer: BF-27 records the m-ary analogues Y_{b,m} (m ≥ 3), reached from this binary case by the tower transfer of GF-37; the binary case m = 2 itself is GF-32."
+distribution = "Y_b ∉ K_b and Y_b is nonnormal, with GF-32 giving D⁻(Y_2; 2) ≥ 1/4 at b = 2 and 2/b² ≤ D⁻ ≤ D⁺ ≤ 1 − 4/(15b²) for b ≥ 3 (note 2/b² = 1/2 fails at b = 2). Phase 42 (GF-279) collapses all brackets to exact transcendental limits across every base b ≥ 2: D_∞(Y_2; 2) = Y_2 ∈ [0.350183865439, 0.350183865440], D_∞(Y_3; 3) = (2/3) Y_3 ∈ [0.390124943776, 0.390124943777], and D_∞(Y_b; b) = 2 Y_b − 1 for b ≥ 4; GF-280 establishes the complete Fermat-order scaling dichotomy and mixed-denominator factorization D_∞(Y_b/(d_F d_nf); b) = D_∞(Y_b/d_F; b)/d_nf (inf = 0, sup = 1 at Dim_FS = 0, BA-135). Scope of the benchmark pointer: BF-27 records the m-ary analogues Y_{b,m} (m ≥ 3), reached from this binary case by the tower transfer of GF-37; the binary case m = 2 itself is GF-32/GF-279/GF-280."
 evidence_level = "Paper proof"
 sources = ["A. Thue, Skr. Vid. Kristiania (1912)", "M. Morse, Trans. Amer. Math. Soc. 22 (1921) 84–100", "K. Mahler, Math. Ann. 101 (1929) 342–366"]
 reproduction = "python -B scripts/phase27_expansion_atlas.py runs check thue_morse_product: the truncated product equals the signed Thue–Morse polynomial below 2^12"
```

---

## §5 `tomllib`-Validated Draft Registry Entries (`GF-264`–`GF-281`), Barrier Entries (`BA-126`–`BA-135`), Representation Graph & Coverage Manifest Blueprint

> **Wave IV Integration Gate:**
> 1. **All 65 public Lean theorems** in `NormalityChecker/ArithmeticOptimization.lean` (audited in `NormalityChecker/Audit.lean` at `5cca79f`) are copied verbatim below and uniquely partitioned across `GF-264` (20), `GF-266` (12), `GF-267` (3), `GF-269` (4), `GF-270` (6), `GF-272` (3), `GF-273` (2), `GF-274` (5), `GF-277` (7), and `GF-278` (3) (`20+12+3+4+6+3+2+5+7+3 = 65`).
> 2. **Pending `R7-Wave23-Gemini` Review Gate:** Clauses sourced from `notes/phase42/w3-cross-track-exploitation-astra.md` (`38a7e08`), Wave II Lean (`5cca79f`), and Wave II Utility (`4505dde`) are marked honestly as pending `R7-Wave23-Gemini` completion (running in parallel). Wave IV must await `R7-Wave23-Gemini` clearance and fold any repairs before committing to `docs/registry/GF.toml` and `docs/atlas/barriers.toml`.
> 3. **Schema Sync Reminder:** When appending `BA-126`–`BA-135` to `docs/atlas/barriers.toml` (`[meta]`: `status_as_of = "Phase 42"`, `record_count = 135`), Wave IV must ALSO update the `[meta]` allowed-value table in `docs/atlas/BARRIERS_SCHEMA.md` line 35 (`Phase 41` → `Phase 42`) so `python -B scripts/phase29_constraint_synthesis.py` passes!
> 4. **Figures / Declarations Refresh Reminder:** On baseline `8ca98e2`, `python scripts/portal.py check` reports `error: figures: stale or missing: assets\figures\data\proof-dependency-map.json` because `5cca79f` added `NormalityChecker/ArithmeticOptimization.lean` without regenerating `declarations.json` and figures. Wave IV must run on Hail: `lake build`, `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean`, `python3 scripts/figures/build.py`, `python3 scripts/portal.py build`, `python3 scripts/portal.py check`, `python3 -B scripts/phase29_constraint_synthesis.py`, and `python3 -B scripts/phase38_validate_inventory.py`.
> 5. **Root `Audit.lean` Sync Note:** All 65 declarations in `NormalityChecker/ArithmeticOptimization.lean` are audited in `NormalityChecker/Audit.lean` (65/65), while root `Audit.lean` currently contains 0/65. None of `GF-264`–`GF-281` sets `principal = true` by default; if Wave IV promotes any entry with `lean = [...]` to `principal = true`, sync root `Audit.lean` so `portal.check_registry` emits zero audit warnings.

### 5.1 Draft `docs/registry/GF.toml` Entries (`GF-264`–`GF-281`, 18 Entries)

```toml
[[result]]
id = "GF-264"
title = "Kernel-verified Phase 42 logarithm identities, combined rates below 1/2, Gaussian arctan(1/2) witness and unpruned D = 191 clearing-budget dual exclusion"
topic = "classical"
status = "lean"
statement = """
In NormalityChecker.ArithmeticOptimization, twenty finite algebraic and rational-certificate theorems are kernel-verified: exact dyadic-rational products equal to 2 and vanishing top-band first moments for the 24-node ln 2 identity (log_twenty_four_product, log_twenty_four_top_moment), the height-342 and height-264 refinements at rate (1/10, 3/5) (log_height_342_product, log_height_342_top_moment, log_height_264_product, log_height_264_top_moment), and the 13-node crossing identity at (1/12, 3/5) (log_crossing_product, log_crossing_top_moments, log_crossing_schedule_certificate); exact rational rate bounds certifying combined shifted log-denominator rates strictly below CC-01's 1/2 for both the 24-node identity (1/14 + (4/7) ln 2 < 1/2, log_twenty_four_rate) and the 13-node crossing (1/12 + (3/5) ln 2 < 1/2, log_crossing_rate, using log_two_rational_upper); the exact Gaussian arctangent addition identity (1 + i/3)(1 + i/7) = (20 + 10i)/21 and arctan(1/2) = arctan(1/3) + arctan(1/7) (gaussian_arctan_product, arctan_half_addition); and the complete unpruned 264-column linear dual certificate proving that in the (H, B, P) = (24, 10, 120) two-group dyadic ln 2 search space no rational weight vector of any support size or coefficient height achieves top-band cancellation with clearing budget D ≤ 191 (band191_alphabet_card, band191_alphabet_mem, band191_precision_iff, band191_dual_annihilates, band191_dual_normalized, band191_infeasible).
"""
scope = """
Kernel-verified in Lean 4 (NormalityChecker/ArithmeticOptimization.lean, audited in NormalityChecker/Audit.lean against propext, Classical.choice and Quot.sound only; Wave II review R7-Wave23-Gemini in progress). Covers strictly the finite rational identities, moment equalities, rational rate inequalities and finite-alphabet LP infeasibility at D = 191; the asymptotic prime-band limits and Pareto frontier live in GF-265. Establishes no digit law or benchmark status change for ln 2 or arctan(1/2). Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.ArithmeticOptimization.log_twenty_four_product",
  "NormalityChecker.ArithmeticOptimization.log_height_342_product",
  "NormalityChecker.ArithmeticOptimization.log_height_264_product",
  "NormalityChecker.ArithmeticOptimization.log_crossing_product",
  "NormalityChecker.ArithmeticOptimization.log_twenty_four_top_moment",
  "NormalityChecker.ArithmeticOptimization.log_height_342_top_moment",
  "NormalityChecker.ArithmeticOptimization.log_height_264_top_moment",
  "NormalityChecker.ArithmeticOptimization.log_crossing_top_moments",
  "NormalityChecker.ArithmeticOptimization.log_crossing_schedule_certificate",
  "NormalityChecker.ArithmeticOptimization.gaussian_arctan_product",
  "NormalityChecker.ArithmeticOptimization.arctan_half_addition",
  "NormalityChecker.ArithmeticOptimization.log_two_rational_upper",
  "NormalityChecker.ArithmeticOptimization.log_twenty_four_rate",
  "NormalityChecker.ArithmeticOptimization.log_crossing_rate",
  "NormalityChecker.ArithmeticOptimization.band191_alphabet_card",
  "NormalityChecker.ArithmeticOptimization.band191_alphabet_mem",
  "NormalityChecker.ArithmeticOptimization.band191_precision_iff",
  "NormalityChecker.ArithmeticOptimization.band191_dual_annihilates",
  "NormalityChecker.ArithmeticOptimization.band191_dual_normalized",
  "NormalityChecker.ArithmeticOptimization.band191_infeasible",
]
proof = ["notes/phase42/w1-rep-search-sol.md", "notes/phase42/r2-review-ac-gemini.md"]
computation = ["scripts/phase42_rep_search_sol.py", "scripts/phase42_review_ac_gemini.py"]
related = ["GF-249", "GF-250", "GF-265", "CC-01", "CC-02"]

[[result]]
id = "GF-265"
title = "Twenty-four-node ln 2 identity beating CC-01's combined rate (ρ = 1/14, δ = 4/7), 15-metric Pareto frontier, sharp D = 191 floor and parity-sensitive binary depth laws"
topic = "classical"
status = "paper"
statement = """
An exact 24-node dyadic logarithm identity for ln 2 achieves asymptotic precision slope κ = 14 bits per iteration, full odd-denominator limit rate ρ = 1/14, shifted binary reduced-depth limsup δ = 4/7, and combined shifted log-denominator rate 1/14 + (4/7) ln 2 ∈ (0.467512, 0.467513) < 1/2, strictly improving Phase 41's 12-node identity (GF-250: ρ = 1/10, δ = 3/5, combined ≈ 0.515888) in both coordinates and beating CC-01's combined rate 1/2 (using |j_i| > 1 and positive clearing delay δ = 4/7, outside CC-02's δ = 0 class). A 13-node crossing identity achieves (ρ, δ) = (1/12, 3/5) with combined rate ∈ (0.499221, 0.499222) < 1/2; 10-node (height 342) and 13-node (height 264) identities lower the coefficient height at (1/10, 3/5) below 360. The two-group chamber LP gives closed-form schedule optima (B_∗, H_∗) = (max(C, A/(m+1)), max(A, m B_∗)); in the (24, 10, 120) space the minimum clearing budget for complete cancellation above 10 is exactly 192 (dual exclusion at D = 191, BA-126). Across 346 searched candidates, 139 form the exact 15-metric Pareto frontier. Moreover, Wave III proves parity-sensitive reduced binary depth laws: for the 24-node family, a_n = 22n + v_2(n) − 1 for all even 16 ≤ n ≤ 2^40 and on upper-exception density ≤ 2^{−45}/(1 − 2^{−44}), with positive overhang a_n > P_n on lower density > 997/1000 and explicit counterexample a_n = 22(n − 2) + k − 1 at n = 2^k + 2 (k ≥ 46); for the 13-node crossing, a_n = 192n + v_2(n) + 2 for 16 ≤ n ≤ 2^61 and off upper density ≤ 2^{−64}/(1 − 2^{−64}).
"""
scope = """
Paper proof with External input (prime number theorem for odd-denominator asymptotics) and Finite certificates for the 346-candidate frontier and 44-argument ln 2/ln 3/ln 10 searches (1425/1133/629 identities); the finite rational identities, moments, combined-rate inequalities and D = 191 dual certificate are kernel-verified in GF-264. Wave I Track A was reviewed and repaired (R2-Gemini); Wave III's parity-sensitive depth laws (w3-cross-track-exploitation-astra.md §1) are pending R7-Wave23-Gemini review clearance. Global Pareto optimality and all digit/normality laws for ln 2 remain Open. Cross-provider AI review is not independent human peer review.
"""
proof = ["notes/phase42/w1-rep-search-sol.md", "notes/phase42/r2-review-ac-gemini.md", "notes/phase42/w3-cross-track-exploitation-astra.md"]
inputs = ["Prime number theorem for prime-band odd-denominator asymptotics."]
computation = ["scripts/phase42_rep_search_sol.py", "scripts/phase42_review_ac_gemini.py", "scripts/phase42_exploitation_astra.py"]
supersedes = ["GF-250"]
related = ["GF-249", "GF-250", "GF-264", "GF-266", "CC-01", "CC-02"]

[[result]]
id = "GF-266"
title = "Split-horizon orbit transfer, pre-clearing adelic masking barrier, universal pure-series node-depth floor and cross-representation floor-disagreement certifiers"
topic = "classical"
status = "paper"
statement = """
For any rational approximant S = A/(b^a q) (gcd(b, q) = gcd(A, bq) = 1) to x with precision P_real = −log_b |x − S|: (1) Split-horizon Weyl and discrepancy transfer bounds give Δ_{N,h}(x, S) < (2/((b − 1)N)) b^{−(K_0 − N)} for N ≤ K_0 = ⌊P_real − log_b(π|h|)⌋ (minimizing split L_∗ = min(N, max(0, ⌊log_b(1/c)⌋ + 1))), |D_N(x) − D_N(S)| ≤ (N − K)/N + 2 b^{−g}, and a converse sharp up to a bounded shift at K = max(0, ⌈P_real⌉ + 1) realizing both K_b nondisjunctive and base-b normal targets. (2) Exact adelic decomposition S = I + U/b^a + V/q yields zero-carry pre-clearing digits and real-vs-b-adic reversal duality; whenever a > P, every base-b prefix w ∈ {0,…,b − 1}^P is uniquely realized at identical (b^a q, V, U mod b^{a−P}) and identical post-clearing orbit (Pre-Clearing Adelic Masking Barrier, BA-127). (3) For Phase 41's 12-node ln 2 identity, a_n = 192n + v_2(n) + 1 holds identically for 1 ≤ n ≤ 6,148,914,691,236,517,205 and a_n > P_real(S_n) holds on exact asymptotic density > 1 − 2^{−64}; universally, every fixed pure dyadic logarithm identity (and every multi-prime identity under GF-250 §G4's C_ℓ ≠ 0) obeys limsup log_2 Q_n / P_n ≥ 1 + ρ_good / ln 2 > 1, excluding all-large-index irrationality-grade bounds. (4) Exact cross-representation certifiers characterize χ_j = 1 ⇔ {b^j x} ∈ [R_j^{(2)}, R_j^{(1)}) (same-sign) and ψ_j = 0 ⇔ {b^j x} ∈ [R_j^−, 1 − R_j^+) (straddling), and two-approximant rational exclusion yields |x − p/D| ≥ min_i (1/lcm(Q_i, D) − ε_i), positive iff lcm(Q_i, D) ε_i < 1 (strictly weaker than the product criterion Q_i D ε_i < 1).
"""
scope = """
Paper proof (reviewed and repaired per R1b-TrackB-Sol); twelve core algebraic and finite inequalities (adelic masking, uniqueness, tail preservation, adelic split and floor, same-side and straddling floor-disagreement equivalences, rational lcm gap, two-approximant lcm bound and exclusion threshold) are kernel-verified in NormalityChecker/ArithmeticOptimization.lean (Wave II review R7-Wave23-Gemini in progress). External input: prime number theorem for the good-prime mass ρ_good > 0 in the node-depth conservation floor. Finite certificates in scripts/phase42_intrinsic_transfer_gemini.py and scripts/phase42_exploitation_astra.py (where adding Track A's 24-node row expands certified ln 2 transition shifts on 16 ≤ j ≤ 360 from 84 to 86, pending R7 review) prove only their finite instances. Establishes no positive transition density, D^+ < 1, or normality for ln 2. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.ArithmeticOptimization.adelic_masking",
  "NormalityChecker.ArithmeticOptimization.adelic_masking_unique",
  "NormalityChecker.ArithmeticOptimization.adelic_masking_tail",
  "NormalityChecker.ArithmeticOptimization.same_side_floor_disagreement",
  "NormalityChecker.ArithmeticOptimization.same_side_floor_disagreement_iff",
  "NormalityChecker.ArithmeticOptimization.straddling_floor_disagreement",
  "NormalityChecker.ArithmeticOptimization.straddling_floor_agreement_iff",
  "NormalityChecker.ArithmeticOptimization.adelic_split",
  "NormalityChecker.ArithmeticOptimization.adelic_split_floor",
  "NormalityChecker.ArithmeticOptimization.rational_lcm_gap",
  "NormalityChecker.ArithmeticOptimization.two_approximant_lcm_bound",
  "NormalityChecker.ArithmeticOptimization.lcm_exclusion_threshold",
]
proof = ["notes/phase42/w1-intrinsic-transfer-gemini.md", "notes/phase42/r1b-review-trackb-sol.md", "notes/phase42/w3-cross-track-exploitation-astra.md"]
inputs = ["Prime number theorem for good-prime band mass ρ_good > 0 in Theorem B2.4."]
computation = ["scripts/phase42_intrinsic_transfer_gemini.py", "scripts/phase42_exploitation_astra.py"]
related = ["GF-249", "GF-250", "GF-265", "GF-267", "GF-268", "CC-50"]

[[result]]
id = "GF-267"
title = "Sixteenfold widening and super-logarithmic full-head breakthrough for consecutive logarithm-ray normality, exact zero-valuation theorem and Fouvry global-modulus cutoff wall"
topic = "localized"
status = "paper"
statement = """
For the binary (b = 2, p = 3, c = 1) and native ternary (b = 3, p = 5, c = 2) consecutive logarithm-ray blocks F on (K, S] with nonempty retained ray set M: (1) Replacing Phase 41's degree-2 norm by a degree-1 integer norm, proving exact complete-period order-p kernel-subgroup vanishing (eliminating the X-dependent term in the Gauss-sum bound), and bounding log T ≤ (1/2 + o(1)) S widens uniform consecutive-block normality from S ≤ γ log N (γ < 1/16, GF-250) sixteenfold to every 0 < γ < 1 with D_N(F; b) ≤ N^{−(1−γ)/2 + o(1)} (PNT only, zero sieve), slashing the certified all-N D_N < 1/100 onsets on (12, 16] from J = 1024 to J = 33 (binary, N ≥ 16 · 3^{33}) and J = 21 (ternary, N ≥ 16 · 5^{21}). (2) For full heads F_S (K = 0), every cell w ∈ {S, …, pS − 1} satisfies v_p(Z_w) = 0 and A(0, S) = 0 identically (sharp: A(1, 4) = 1 binary, A(1, 7) = 1 ternary); pairing this with the Selberg-sieve Carmichael bound log T(S) ≤ log λ(L_S) ≪ S log log S / log S breaks O(log N) to uniform normality across 1 ≤ S ≤ c_b (log N log log N) / log log log N (and D_N(F_{⌊γ log N⌋}; b) ≤ N^{−1/2 + o(1)} for every fixed γ > 0). (3) Conversely, Fouvry (1985) forces log T(S) ≥ c_1 S^{0.66}, so the global-modulus completion upper-bound term T(S)/√N diverges whenever S ≥ C_0 (log N)^{1/0.66} (BA-128).
"""
scope = """
Paper proof (reviewed and repaired per R1b-TrackB-Sol); three algebraic cores (binary_full_head_zero_valuation, ternary_full_head_zero_valuation, kernel_coset_sum_zero) are kernel-verified in NormalityChecker/ArithmeticOptimization.lean (Wave II review R7-Wave23-Gemini in progress). External inputs: Erdős–Turán inequality (Montgomery Ch. 16 Thm 16.3) and PNT for the 16× widening (γ < 1); uniform Selberg upper-bound sieve (Halberstam–Richert / Ford–Luca–Pomerance) for the super-logarithmic full-head range; Fouvry (1985) for the lower bound on log T(S). Finite certificate in scripts/phase42_intrinsic_transfer_gemini.py verifies 4,920 full-head cells, 106 blocks and both slashed onsets. Reaching the sufficient diagonal S = N for ln 2 remains Open. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.ArithmeticOptimization.binary_full_head_zero_valuation",
  "NormalityChecker.ArithmeticOptimization.ternary_full_head_zero_valuation",
  "NormalityChecker.ArithmeticOptimization.kernel_coset_sum_zero",
]
proof = ["notes/phase42/w1-intrinsic-transfer-gemini.md", "notes/phase42/r1b-review-trackb-sol.md"]
inputs = [
  "Erdős–Turán inequality (Montgomery, Ten Lectures on the Interface Between Analytic Number Theory and Harmonic Analysis, Ch. 16 Thm 16.3).",
  "Prime number theorem (PNT).",
  "Uniform Selberg upper-bound sieve (Halberstam–Richert / Ford–Luca–Pomerance §5, super-logarithmic full-head range only).",
  "É. Fouvry, Théorème de Brun–Titchmarsh; application au théorème de Fermat, Invent. Math. 79 (1985), 383–407 (global-modulus order lower bound only).",
]
computation = ["scripts/phase42_intrinsic_transfer_gemini.py"]
supersedes = ["GF-250"]
related = ["GF-236", "GF-250", "GF-266", "GF-275", "CR-07"]

[[result]]
id = "GF-268"
title = "Unconditional intrinsic base-b digit, periodic-block, transition and complexity laws for BC-24 (L(1, χ₋₃)) via symmetric shifted-Legendre forms"
topic = "classical"
status = "paper"
statement = """
For BC-24 (x = L(1, χ₋₃) = π/(3√3) = (1/2) ∫_0^1 ds/(1 − s + s²)), dividing the shifted Legendre polynomial R_{2n}(s) = P_{2n}(2s − 1) by 1 − s + s² yields linear forms I_n = 2 A_n x − B_n with A_n odd, Q_n(s) ∈ 2 ℤ[s], unshifted binary depth a_n ≤ ⌊log_2(2n − 1)⌋ = O(log n), exact self-contained Laplace integrals giving strict monotonicity S_n = B_n/(2 A_n) ↑ x and A_n B_{n+1} − A_{n+1} B_n ≠ 0, binary post-clearing window W_post(S_n) > 1.136 log_2 q_n eventually, and a self-contained PNT derivation of the Alladi–Robinson irrationality bound μ(L(1, χ₋₃)) ≤ 1 + (ln(2 + √3) + 1)/(ln(2 + √3) − 1) < 8.31. Consequently, in every integer radix b ≥ 2 and for all sufficiently large u, L, N: (1) every period-d base-b block starting at u has length L < 7.31 u + 8.31 d (constant runs < 7.31 u + O_b(1)); (2) digit transitions satisfy T(N) ≥ 0.4722 ln N − O_b(1) (≥ 0.3273 log_2 N − O_b(1)), forcing 1 − D_N(x; b) ≥ (0.236 ln N − O_b(1))/N; and (3) the first L + ⌊L/7.31⌋ base-b digits contain > 0.1367 L pairwise distinct length-L words. Accepting Hata (1993, Thm 1.2: μ(π/√3) < 4.602) sharpens these immediately to L < 3.603 u + 4.603 d, T(N) ≥ 0.6549 ln N − O_b(1), and > 0.2775 L distinct L-words.
"""
scope = """
Paper proof (reviewed and repaired per R1b-TrackB-Sol) with External input (prime number theorem for L_{2n−1}; Hata 1993 only for the sharper parenthetical constants). No priority is claimed for the irrationality exponent μ < 8.31 (explicitly attributed to Alladi–Robinson, cited in Hata 1993), and historical priority for the resulting digit inequalities is unestablished. Finite certificate in scripts/phase42_intrinsic_transfer_gemini.py replays exact degree-2n forms through n = 16. Because O(log N) transition bounds have zero asymptotic density, they establish no D^+ < 1, nontrivial digit-frequency bound or normality; BC-24's benchmark distributional statuses remain Open. Cross-provider AI review is not independent human peer review.
"""
proof = ["notes/phase42/w1-intrinsic-transfer-gemini.md", "notes/phase42/r1b-review-trackb-sol.md"]
inputs = [
  "Prime number theorem (PNT) for ln lcm(1, …, 2n − 1) = (2 + o(1)) n.",
  "K. Alladi and M. L. Robinson (1980) / M. Hata, Rational approximations to π and some other numbers, Acta Arith. 63 (1993), 335–349, Theorem 1.2 (for attribution of μ < 8.31 and optional sharper constants from μ < 4.602).",
]
computation = ["scripts/phase42_intrinsic_transfer_gemini.py"]
related = ["GF-245", "GF-251", "GF-266", "CC-05", "CC-50"]

[[result]]
id = "GF-269"
title = "Uniform polylogarithmic scalar and elementary joint prime-power subset-sum banks, global ln 2 deadline M_N ≪ N (log N)^4 (log log N)^20, standalone native slot partitions and doubled-log BC-13/BC-24 floor"
topic = "classical"
status = "paper"
statement = """
(1) Scalar polylogarithmic bank: for every sufficiently large prime p (L = log p, l = log L), H = ⌈L^4 l^{20}⌉, and every B ∈ 𝔽_p^×, subset sums of {B^m/m : H ≤ m < 2H} cover all of 𝔽_p; for each fixed d ≥ 1, coprime a, and p ≥ p_0(d), width ⌈L^5 l^{20}⌉ covers 𝔽_p on m ≡ a mod d. (2) Purely elementary joint prime-power bank: for fixed S, A ≥ 1, Q = p^A, H = ⌈L^{4S+5} l^2⌉, large p, and any unit B mod Q, the indexed vectors (B^m/m, …, B^m/m^S) (H ≤ m < 2H) cover all of (ℤ/Q)^S simultaneously using one common subset (independent of Breuillard–Varjú and Dobrowolski, using two short ±1 recurrences and primorial extrapolation to zero). (3) Global deadlines: the positive integers admit a single positive dyadic partition of ln 2 = Σ 1/(n 2^n) with closing deadline M_N ≪ N (log N)^4 (log log N)^{20} (superseding GF-245's subpower bound); simultaneously, finitely many polynomial-weighted positive rows P_i(n) ρ^n / n^{s_i} (1 ≤ s_i ≤ S, ρ = u/b) admit a common ℤ[1/b]-partition iff the finite numerator-prime pole tests pass, with M_N ≪ N (log N)^{4S+5} (log log N)^2 (and N (log N)^4 (log log N)^{20} at S = 1). (4) Standalone native slots: when primes dividing b coprime to d generate (ℤ/d)^×, v^{−(n−a)/d}/n has a standalone ℤ[1/b]-partition with M_N ≪ N (log N)^5 (log log N)^{20}, strengthening native radix-6 partitions for BC-10 and BC-25 and giving standalone dyadic octal BBP slots and radix-30 classical hex BBP slots. (5) Necessary floor (BA-129): any positive fixed-support partition keeping adjacent BC-13 Gregory pairs or BC-24 alternating pairs whole obeys M_N ≥ 2N(log_2 N − 2 log_2 log_2 N − O(1)).
"""
scope = """
Paper proof (reviewed and repaired per R2-Gemini); four algebraic ingredients (twice_factorization_le, low_order_polylog_no_pole, unit_order_prime_lift, unit_bank_generation) are kernel-verified in NormalityChecker/ArithmeticOptimization.lean (Wave II review R7-Wave23-Gemini in progress). External inputs: Breuillard–Varjú (2019, Prop. 24), Dobrowolski (1979) and PNT for Theorem 1 (scalar polylog bank); PNT (and Chebyshev) only for Theorem 2 (elementary joint bank) and the BC-13/BC-24 lower bound. Finite certificate in scripts/phase42_partitions_astra.py replays 21,908 scalar bases (p ≤ 503), mod-p^2/vector banks, shifted exceptional banks and finite partitions. A matching O(N log N) deadline, unsplit dyadic BC-10/BC-25 partitions, a common 4-slot hex BBP partition, and all digit laws remain Open. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.ArithmeticOptimization.twice_factorization_le",
  "NormalityChecker.ArithmeticOptimization.low_order_polylog_no_pole",
  "NormalityChecker.ArithmeticOptimization.unit_order_prime_lift",
  "NormalityChecker.ArithmeticOptimization.unit_bank_generation",
]
proof = ["notes/phase42/w1-partitions-astra.md", "notes/phase42/r2-review-ac-gemini.md"]
inputs = [
  "E. Breuillard and P. P. Varjú, On the dimension of Bernoulli convolutions, Acta Math. 223 (2019), §5.2 Proposition 24 (scalar polylogarithmic bank Theorem 1 only).",
  "E. Dobrowolski, On a question of Lehmer and the number of irreducible factors of a polynomial, Acta Arith. 34 (1979), 391–401 (scalar polylogarithmic bank Theorem 1 only).",
  "Prime number theorem (with de la Vallée Poussin error term for the BC-13/BC-24 lower bound).",
]
computation = ["scripts/phase42_partitions_astra.py", "scripts/phase42_review_ac_gemini.py"]
supersedes = ["GF-245"]
related = ["GF-245", "GF-246", "GF-248", "GF-270", "GF-271"]

[[result]]
id = "GF-270"
title = "Disproof of R_G ≥ M_G, two-term dyadic group classification, sharp overlap/open-group polylog synthesis (μ = Ω = 2, C_t ≤ 1), universal Ω ≤ 2 squared-log floor and partition trade-offs"
topic = "classical"
status = "paper"
statement = """
For positive dyadic (and fixed-S) partitions of ln 2 = Σ 1/(n 2^n): (1) Stretched-exponential independent bank: combining a 3-line Blaschke proof of Landau–Mignotte with Rankin short divisors yields uniform banks H = ⌈exp(C L^{2/3} l^{1/3})⌉ (C > 4.440019 Chebyshev, C > 3.613560 PNT). (2) Preimage tower & disproof of Phase 41 Open Problem 6: f(n) = n + v_2(n) has recursive tie tower |f^{−1}(E)| ≤ log^∗(E) + O(1) and disjoint-progression image density δ ∈ (0.65882, 0.65883); the deep-tail drop satisfies E_G − R_G ≤ Σ(1 + ⌊log_2(D_i/odd(m_i))⌋) ≤ C(k, 2) log_2 M_G + k − 1 (exact at k = 2). The conjecture R_G ≥ M_G is FALSE: verified dyadic groups G_91 (M = 91, R = 88), G_171 (M = 171, R = 163, sharp drop 8 = ⌊log_2 171⌋ + 1), G_715 (M = 715, R = 702, k = 3 drop 13 > 10), and an infinite cubic family achieve M_G − R_G ≥ (1/3 − δ) log_2 M_G → ∞. (3) Two-term classification: {d_1 2^{a_1}, d_2 2^{a_2}} (not both powers of 2) is dyadic iff d_1 = d_2 = d and d ∣ 2^E + 1, excluding every prime p ≡ 7 mod 8 and every multiple of 15. (4) Overlap/open-group dichotomy & squared-log floor: universally limsup Ω(N) ≥ 2 (and limsup μ(t) ≥ 2 under R_G ≥ (1 + ε) M_G / log_2 M_G), while any partition with Ω(N) ≤ 2 eventually obeys limsup M_N / (N (log_2 N)^2) ≥ 1 (BA-130); simultaneously, recursive marker cutoffs X_{k+1} = R_{G_k} + 1 attain max μ = max Ω = 2 and binary carries C_t ∈ {0, 1} everywhere with polylogarithmic deadline M_N ≪ N (log N)^8 (log log N)^{40} (using GF-269's bank, or stretched-exponential using (1)). (5) Overlapping-packet transfer gives Dim_FS ≤ min(1, K γ), while quantitative trade-offs couple M_N, |G|, Ω, μ, deep-tail size, and accuracy (BA-131), and z_sq = Σ (2^{k^2} − 1)^{−1} (log_2 den_odd ≫ M^{3/2}, Dim_FS = 0) vs T_1^{(3)} (O(log M), Dim_FS = 1) strictly decouples denominator bit length from Dim_FS.
"""
scope = """
Paper proof (Wave I Track C Dual reviewed and repaired per R1a-Sol; Wave III §2 Ω ≤ 2 squared-log lower bound and polylog N (log N)^8 (log log N)^{40} synthesis pending R7-Wave23-Gemini review clearance). Six core finite/algebraic results (group91_denominator_drop, group171_denominator_drop, group715_denominator_drop, two_term_dyadic_criterion, fifteen_not_dvd_two_pow_add_one, seven_mod_eight_prime_not_dvd_two_pow_add_one) are kernel-verified in NormalityChecker/ArithmeticOptimization.lean (Wave II review R7-Wave23-Gemini in progress). External inputs: PNT, Chebyshev, Rosser–Schoenfeld, Bourke–Hitchcock–Vinodchandran (2005), Doty–Lutz–Nandakumar (2007), Stoneham/CR-01, and (for the polylog marker deadline only) Breuillard–Varjú/Dobrowolski via GF-269. Finite certificate: 20,055 exact checks in scripts/phase42_partitions_gemini.py. Superlogarithmic drops R_G = o(M_G / log M_G), unrestricted limsup μ ≥ 2, packet complexity γ < 1/2, and all digit laws for ln 2 remain Open. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.ArithmeticOptimization.group91_denominator_drop",
  "NormalityChecker.ArithmeticOptimization.group171_denominator_drop",
  "NormalityChecker.ArithmeticOptimization.group715_denominator_drop",
  "NormalityChecker.ArithmeticOptimization.two_term_dyadic_criterion",
  "NormalityChecker.ArithmeticOptimization.fifteen_not_dvd_two_pow_add_one",
  "NormalityChecker.ArithmeticOptimization.seven_mod_eight_prime_not_dvd_two_pow_add_one",
]
proof = ["notes/phase42/w1-partitions-gemini.md", "notes/phase42/r1a-review-cgem-wson-sol.md", "notes/phase42/w3-cross-track-exploitation-astra.md"]
inputs = [
  "Prime number theorem (with de la Vallée Poussin error term), Chebyshev prime bound and Rosser–Schoenfeld ψ(k) < 1.04 k.",
  "C. Bourke, J. M. Hitchcock and N. V. Vinodchandran, Entropy rates and finite-state dimension, Theoret. Comput. Sci. 349 (2005), 392–406.",
  "D. Doty, J. H. Lutz and S. Nandakumar, Finite-state dimension and real arithmetic, Inform. and Comput. 205 (2007), 1640–1651.",
  "Breuillard–Varjú (2019) and Dobrowolski (1979) (via GF-269 for the polylogarithmic N (log N)^8 (log log N)^{40} marker deadline only).",
]
computation = ["scripts/phase42_partitions_gemini.py", "scripts/phase42_exploitation_astra.py"]
related = ["GF-245", "GF-246", "GF-248", "GF-259", "GF-269", "GF-271"]

[[result]]
id = "GF-271"
title = "Selective ℤ[1/S] partitions: polylogarithmic Stoneham isolation, unconditional rescue of Li₃(2/3) and Li₄(3/4), and four scoped template-match obstructions"
topic = "classical"
status = "paper"
statement = """
For any fixed finite prime set S containing the prime divisors of radix b: (1) Logarithmic density of {2, p}-smooth multipliers reduces the universal-bank prefactor from 64 N H(8N) to (4 + ε) N H((2 + ε) N), and reserving all S-smooth indices as singletons isolates the Stoneham stream T_1^{(p)} inside a positive ℤ[1/{2, p}]-partition of ln 2 with polylogarithmic deadline M_N ≪ N (log N)^4 (log log N)^{20} (Wave III §2 using GF-269; stretched-exponential in Track C Dual). (2) Selective joint localization rescues ℤ[1/b]-impossible polylogarithms unconditionally: for finitely many positive rows P_i(n)(u/b)^n / n^{s_i} (s_i ≤ s), a smooth-singleton-preserving ℤ[1/S]-partition exists iff the negative-valuation atoms at each unprotected p ∣ u sum to a p-integral rational, achieving polylogarithmic deadline M_N ≪ N (log N)^{4s+5} (log log N)^2 (and elementary O(N^{s+2}) via (s + 1)-prime-product banks). In particular, ℤ[1/6] rescues both Li_3(2/3) (exponent 17; finite 4-term witness {5, 10, 30, 90} of denominator 3^{96}) and Li_4(3/4) (exponent 21). (3) Fixed-S invariance preserves M_N ≥ N(log_2 N − 2 log_2 log_2 N − O_S(1)), and four scoped obstructions (BA-131) block naive single-approximant real-error transfer from ℤ[1/{2, p}]-partitions into CR-01, OP-09, GF-177 and AC-01: whole-union preperiod inversion R_F > t_max, near-maximal retention period overflow P_F ≫ t_max, Marcovecchio's μ(ln 2) < 3.57455391 exclusion of diverging gaps and p ≥ 5 full cells under real-error bounds, and unprotected-prime conservation / scoped AC-03 overlap rigidity.
"""
scope = """
Paper proof (Wave I Track C Dual reviewed and repaired per R1a-Sol; Wave III §2 polylogarithmic joint-localization upgrade pending R7-Wave23-Gemini review clearance). External inputs: Kronecker/Dirichlet approximation, PNT, Rosser–Schoenfeld, Marcovecchio (2009, Acta Arith. 139, Thm 1.1), and (for the s = 1 polylog deadline) Breuillard–Varjú/Dobrowolski via GF-269. Finite certificates in scripts/phase42_partitions_gemini.py (S4, S5) and scripts/phase42_exploitation_astra.py verify the smooth ratios, 5-ring greedy comparisons, Li_3(2/3) and Li_4(3/4) rescues and finite obstruction replays. Circle-distance models, general mean-error AC-01 models, disjoint/short overlaps, and unrestricted transfer remain Open. Cross-provider AI review is not independent human peer review.
"""
proof = ["notes/phase42/w1-partitions-gemini.md", "notes/phase42/r1a-review-cgem-wson-sol.md", "notes/phase42/w3-cross-track-exploitation-astra.md"]
inputs = [
  "Prime number theorem (with de la Vallée Poussin error term) and Rosser–Schoenfeld.",
  "R. Marcovecchio, The Rhin–Viola method for log 2, Acta Arith. 139 (2009), 147–184, Theorem 1.1.",
  "Breuillard–Varjú (2019) and Dobrowolski (1979) (for the s = 1 polylogarithmic Stoneham-isolating deadline via GF-269 only).",
]
computation = ["scripts/phase42_partitions_gemini.py", "scripts/phase42_exploitation_astra.py"]
related = ["GF-245", "GF-246", "GF-248", "GF-269", "GF-270", "CR-01", "AC-03", "OP-09", "CC-50"]

[[result]]
id = "GF-272"
title = "Universal multi-clock quadratic q-series algebraic word-frequency algorithm, dense degree-2^r frequency spectrum, fixed-argument theta exclusions and exhaustive polynomial Euler-operator decisions"
topic = "discrepancy"
status = "paper"
statement = """
(1) Universal multi-clock algorithm: for every finite rational combination Y of integer-valued unary quadratic-exponent series Q_i(n) = A_i n² + B_i n + C_i (A_i > 0) with rational quasipolynomial coefficients evaluated at 1/b, every overlapping or arithmetic-progression word frequency exists and is finitely computable by exact field arithmetic in K = ℚ(√(A_i/A_j)) via bounded-distance square-class merging and polyhedral waiting-time volumes; every nonconstant word has rational frequency, and order-by-order normality is decidable (≤ d + 1 positive-frequency words per length at coprime d). (2) Dense unbounded-degree algebraic spectrum: −S_1 + S_2 + S_3 at q = 1/2 has exact quartic one-frequency W = 1 − √2/4 − √3/6 + √6/18; −S_1 + Σ_{j=1}^r S_{p_j} realizes exact algebraic degree 2^r for every r ≥ 1; and −S_m + S_n realizes a dense subset of [0, 1] in every native radix, alongside exact polygonal partial-theta differences (1/(2√(s − 2)) for nonsquare s − 2, explicit rational δ/k for s − 2 = k²). (3) Fixed-argument theta obstructions (BA-134) & sharp dilated minima: ψ(1/2)/d has exact binary order 0 for every d ≥ 1; φ(−1/2)/d is simply normal for all d and has exact order 1 at every prime power, every odd-order or twice-odd-order denominator, every odd denominator supported on even-order primes, and exhaustively all d ≤ 50,000; d = 7 admits no order-2 binary Jacobi law for any numerator or dilation; in a φ(−2^{−h})/d the minimal odd denominators for orders 1, 2, 3, 4 are 1, 5, 15, 255 (free a) and 1, 5, 15, 527 (a = 1), and the support bound b^k ≤ d + 1 (BA-124) is attained solely at binary order 1. (4) Falling-factorial enumeration decides every nonzero integer polynomial Euler operator P(D) at fixed coprime d over all degrees, excluding all integer P at d = 3 for both E and E³ and giving explicit laws at d = 7, 9, 25. (5) Using external CM inputs, odd parts of [q^n] E(q)² are tight in relative density while E(q)⁴ obeys log odd(a_4(n))/log n → 1/2 and v_2(a_4(n))/log n → 0.
"""
scope = """
Paper proof (§§1–4 and §6 reviewed and repaired per R3-Sonnet; §5 CM coefficient analysis explicitly unaudited by R3-Sonnet and uses Serre 1985 / Phase 23–41 CM inputs as External inputs, leaving E² and E⁴ digit laws Open). Three finite Jacobi clock theorems at denominator 7 (theta_seven_order_two_exclusion, theta_seven_forcing_period, theta_seven_head_cycle) are kernel-verified in NormalityChecker/ArithmeticOptimization.lean (Wave II review R7-Wave23-Gemini in progress). Finite certificates in scripts/phase42_automata_astra.py verify the d ≤ 50,000 undilated scan, order-4 minima 255/527, polyhedral volumes, d = 3 operator exclusion and 4,096 certified digits of 3Y. Existential higher orders for fixed undilated φ(−1/2)/d at composite denominators outside the excluded classes remain Open. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.ArithmeticOptimization.theta_seven_order_two_exclusion",
  "NormalityChecker.ArithmeticOptimization.theta_seven_forcing_period",
  "NormalityChecker.ArithmeticOptimization.theta_seven_head_cycle",
]
proof = ["notes/phase42/w1-automata-astra.md", "notes/phase42/r3-review-dghw-sonnet.md"]
inputs = [
  "Classical Jacobi theta, pentagonal and cube identities (DLMF 20.2.i, 27.14.ii).",
  "J.-P. Serre (1985) and Phase 23/41 CM support and gap bounds (used in §5 coefficient analysis only; independent of §§1–4 and §6).",
]
computation = ["scripts/phase42_automata_astra.py"]
related = ["GF-238", "GF-254", "GF-255", "GF-256", "GF-257"]

[[result]]
id = "GF-273"
title = "Critical squarefree Lambert D^+(E∗(2); 2) ≤ 0.994447110, width-22,000 carry recovery, collision-entropy equality and ordinary E(4)/E(8)/E(16) high-plateau stationary exclusion"
topic = "discrepancy"
status = "paper"
statement = """
(1) Tapered-deficit sparse-restart trials on E∗(2) = Σ μ(n)²/(2^n − 1) sharpen extreme discrepancy below 0.995 to D^+(E∗(2); 2) ≤ 0.994447110 (superseding GF-253's 0.996864033), slash carry-recovery width to W = 22,000 with upper mean error ≤ 0.001609059 (and ≤ 0.000642566 at W = 36,000), and narrow the combined 1 0^g 1 gap family to 1 ≤ g < 432 with lower frequency ≥ 7.803 × 10^{−12}. (2) Discrete L^p boundary-flux bounds give E_N |S_w − w|^p = O_p(L_N^{p/2}) (L_N = 1 + log log(3N)), strengthening growing-window total-variation separation from independent fair-bit convolutions to 1 − O_p((L_N/w)^{p/(2p+2)}) (every exponent < 1/2) and forcing mutual information I(B; Y) ≫ ⌊w/(K L_N)⌋ for dependent fair-bit decompositions; exact reflected-midpoint residue moments characterize the critical carry sign κ − 1/2. (3) Polynomial-order stationary carry tails Pr(C ≥ K) = O_s(K^{−s}) prove exact equality of upper and lower normalized collision-entropy rates between raw packed residues R and completed binary digits D without any carry-sign assumption. (4) Sharpened Euler-model popcount enclosures 1.339112146765 ≤ C ≤ 1.339114424099 yield D^+(E(4); 2) ≤ 0.873994035096, D^+(E(8); 2) ≤ 0.815649731172, and D^+(E(16); 2) ≤ 0.797087751103; moreover, for k ∈ {2, 3, 4} and every h, L ≥ 2, liminf Pr_N(min_{0 ≤ t < L} B_{j+t} ≥ h) > 0, excluding every stationary prefix cluster law forbidding any finite rectangular plateau (including all bounded-height or bounded-double-run raw laws).
"""
scope = """
Paper proof (reviewed and repaired per R5-Lambert-Gemini) with Finite certificates for all directed rational recursions and Euler popcount convolutions in scripts/phase42_lambert_astra.py; two discrete boundary-flux inequalities (block_count_boundary_flux, block_flux_power_bound) are kernel-verified in NormalityChecker/ArithmeticOptimization.lean (Wave II review R7-Wave23-Gemini in progress). External inputs: Billingsley's prime-factor limit and Mertens' estimates (no Granville–Soundararajan input is used). Individual word lower frequencies for 11, 101, 1001, the critical carry sign κ vs 1/2, positive critical entropy rate, E(4) carry sign, and binary simple nonnormality of E∗(2) and E(4) remain Open. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.ArithmeticOptimization.block_count_boundary_flux",
  "NormalityChecker.ArithmeticOptimization.block_flux_power_bound",
]
proof = ["notes/phase42/w1-lambert-astra.md", "notes/phase42/r5-review-lambert-gemini.md"]
inputs = [
  "P. Billingsley (1972) one-source prime-factor stick-breaking limit and F. Mertens (1874) reciprocal-prime estimates.",
]
computation = ["scripts/phase42_lambert_astra.py", "scripts/phase42_review_lambert_gemini.py"]
supersedes = ["GF-253", "GF-230"]
related = ["GF-228", "GF-229", "GF-230", "GF-253", "GF-274"]

[[result]]
id = "GF-274"
title = "Signed Lambert virtual-band mark clamping, 450× stronger coupled source-disjoint octal recoding, fixed-stretch Fourier convergence criterion and multi-block pricing minimality"
topic = "discrepancy"
status = "paper"
statement = """
(1) Virtual-band clamping of displaced whole marks (preserving the dyadic-coin load class for the squarefree companion and shaving relative-shift pair-envelope endpoints) sharpens the binary upper one-frequencies to f_1^+(E_+(2^{15})) ≤ 0.502541799 and f_1^+(E_+∗(2^{14})) ≤ 0.506904887 (superseding GF-231's 0.504140030 and 0.507244057). (2) Source-disjoint collective recoding on smooth negative mark-one tags with common intensity λ = v d_0 / k and intersecting-pair thinning raises the certified collective saving beyond separate-source prices (BA-118) by 450× to > 9.1243 × 10^{−26} per octal digit for E_+(8) (with > 1.4 × 10^{−23} at k = 2, > 5 × 10^{−20} at k = 1, and quaternary savings > 2.622 × 10^{−37}, 2.813 × 10^{−34}, 3.2 × 10^{−29} at k = 3, 2, 1). (3) For every fixed stretch k ≥ 1 in either signed family, completed word frequencies converge iff for every positive odd integer t the complex prefix means of exp(2πi t U_{j,w}) have cluster-set diameter tending to 0 as w → ∞. (4) Multi-block pricing minimality (BA-132): in radix B = 2^ℓ (ℓ ≥ 2), no nonnegative integer single-unit price congruent to its signed bit value mod (B − 1) can beat 2^i (positive) or B − 1 − 2^i (negative), even over arbitrarily wide multi-block replacements.
"""
scope = """
Paper proof (Wave I Track F reviewed and repaired per R5-Lambert-Gemini; Wave III §5 multi-block pricing minimality pending R7-Wave23-Gemini review clearance). Five finite algebraic/pricing theorems (mark_one_clamp_exact, mark_one_clamp_dyadic, octal_cyclic_carry, quaternary_cyclic_carry, carry_saving_ge_modulus) are kernel-verified in NormalityChecker/ArithmeticOptimization.lean (Wave II review R7-Wave23-Gemini in progress). External inputs: Billingsley's prime-factor limit and Mertens' estimates; Granville–Soundararajan (1999, Cor. 1) enters only via GF-252's comparative published octal deficit 0.118194622, not in the new clamped ceilings or collective savings. Strict binary descent below 1/2 at stretches 15/14 and octal/quaternary simple nonnormality of E_+(8) remain Open. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.ArithmeticOptimization.mark_one_clamp_exact",
  "NormalityChecker.ArithmeticOptimization.mark_one_clamp_dyadic",
  "NormalityChecker.ArithmeticOptimization.octal_cyclic_carry",
  "NormalityChecker.ArithmeticOptimization.quaternary_cyclic_carry",
  "NormalityChecker.ArithmeticOptimization.carry_saving_ge_modulus",
]
proof = ["notes/phase42/w1-lambert-astra.md", "notes/phase42/r5-review-lambert-gemini.md", "notes/phase42/w3-cross-track-exploitation-astra.md"]
inputs = [
  "P. Billingsley (1972) and F. Mertens (1874) prime-factor and reciprocal-prime estimates.",
  "A. Granville and K. Soundararajan (1999, arXiv:math/9911246, Cor. 1, via GF-252 for the comparative octal phase-averaged budget 0.118194622 only).",
]
computation = ["scripts/phase42_lambert_astra.py", "scripts/phase42_review_lambert_gemini.py", "scripts/phase42_exploitation_astra.py"]
supersedes = ["GF-231", "GF-252"]
related = ["GF-231", "GF-252", "GF-273"]

[[result]]
id = "GF-275"
title = "Correlated ray-tuple matroid ranks, mixed-order four-tuple joint dimension (2 + 1/28, 2 + 5/32), four-ray positive resets, super-log growing-head diagonal Haar mass and sparse-injection normal counterexample"
topic = "resonance"
status = "paper"
statement = """
(1) Rationalizing cyclotomic cell-moment rows of finite ray lists gives an effective Hall/matroid criterion dim_ℚ Σ_{i ∈ J} B_u V_i ≥ |J| for simultaneous generic independence across cells and an exact rational-polytope algorithm certifying two-prime entropy extrema. (2) The binary mixed-order four-tuple (X + W, Y + W, X + Y + W, Z) (from T_{3,1,1}, T_{3,2,1}, T_{3,1,2} and a prime-5 mask W) has normal marginals, jointly normal pairs involving Z, and exact joint finite-state dimension pair (dim_J, Dim_J) = (2 + 1/28, 2 + 5/32) bits per binary position. (3) Four-ray unweighted positive sub-sums U_n of the ln 2 Taylor series (seeds (q + d)/2 for complementary divisor pairs of q = uvwz) achieve exact integer-packet resets and exact dimension pair (Δ/(2 m_−), 3Δ/(2 m_+)) → (0, 0). Moreover, Wave III shows that for fixed r ≥ 2 and super-logarithmic growing full heads F_S (M ≤ S ≤ c log N log log N / log log log N), every marginal of (F_S, F_S + 3QU, …, F_S + 3(r − 1)QU) has power-saving discrepancy O(N^{−η}) (N^{−1/2+o(1)} at S ≤ γ log N), while every subsequential joint limit restricts on the main diagonal to exactly λ times uniform 1D Haar measure with sharp mass range λ ∈ [1 − 3Δ/(2M), 1 − Δ/(2m)] and strictly positive uniform box discrepancy. (4) A growing-grid transfer yields Dim_FS(R) ≤ 1 − d(1 − α), yet the explicit sparse-injection series R = Σ_{k ≥ 1} 3^{−k} 2^{−2^{2^k}} has denominator n^{o(1)} and O(log log N) injections while remaining binary normal.
"""
scope = """
Paper proof (Wave I Track G reviewed and repaired per R3-Sonnet; Wave III §3 super-logarithmic growing-head diagonal Haar mass pending R7-Wave23-Gemini review clearance). External inputs: Bourke–Hitchcock–Vinodchandran (2005) aligned block-entropy characterization, Mahler (1933) via GF-258 for higher-order ray independence, and (for Wave III §3) Track B4's Selberg sieve, Mertens and Erdős–Turán inputs. Finite certificates in scripts/phase42_joint_crossapp_sol.py and scripts/phase42_exploitation_astra.py verify 8,192 cell projections, prime-5 masks and 32 four-ray groups. Effective joint cell reachability for ≥ 3 primes and a strong-dimension bound < 1 for the full classical ln 2 remainder remain Open. Cross-provider AI review is not independent human peer review.
"""
proof = ["notes/phase42/w1-joint-crossapp-sol.md", "notes/phase42/r3-review-dghw-sonnet.md", "notes/phase42/w3-cross-track-exploitation-astra.md"]
inputs = [
  "C. Bourke, J. M. Hitchcock and N. V. Vinodchandran (2005, Theoret. Comput. Sci. 349) aligned block-entropy characterization.",
  "K. Mahler (1933, J. Reine Angew. Math. 169, via GF-258) p-adic Hermite–Lindemann theorem for higher-order ray independence.",
  "Uniform Selberg upper-bound sieve, Mertens estimates and Erdős–Turán inequality (for Wave III §3 growing-head diagonal mass via GF-267).",
]
computation = ["scripts/phase42_joint_crossapp_sol.py", "scripts/phase42_exploitation_astra.py"]
related = ["GF-199", "GF-233", "GF-258", "GF-267"]

[[result]]
id = "GF-276"
title = "Classical per-correct-digit denominator costs (BC-23, BC-26, e-Padé, BBP, BC-42/44), Stoneham degree 130 / 4·178481^r and 15-order slack cut for α(2,3)α(2,5), 1/α(2,3) moments, cubic residue gate and cap-M dimension comparison"
topic = "classical"
status = "paper"
statement = """
(1) Classical digit-normalized costs along seam-safe subsequences: first odd-band elimination for BC-23 (π/4) and BC-26 (L(1, χ_{12})) yields full binary costs ln 42 + 1/3 and 2 ln 2 (ln 2 + (1/2) ln 3 + ln 5 + 1/3) / ln 3 nats per correct binary digit (away from fixed primes: 1/3 and 2 ln 2 / (3 ln 3)); BC-16..18 diagonal Padé denominators are coprime to b exactly on CRT classes S_{x,p} (plus n mod 3 ∈ {0, 2} for e² at even b) with uniform cost log b and seam-safe cost (log b)/2 per digit; normalized costs are established for BC-10/11 (1 and ln 2 / ln(3/2)), BC-12/22 (odd costs 4/5, 6, 3), BC-13 (full 1 + ln 2), BC-42 (≥ (3 log b / π² + o(1)) N), and BC-44 ([(log b)/3 − o(1), (log b)/2 + o(1)]). (2) Stoneham frontiers: every rational polynomial of exact degree 130 or 4 · 178481^r (r ≥ 0) is normal at α(b, 2) for every odd b ≥ 3 (with weighted base-p cyclic descent explanation); comparable-shell 6,175-shape lifting slashes the mixed-product slack by 15 orders of magnitude to D^+(α(2, 3) α(2, 5); 2) ≤ 4/11 + 2.85 × 10^{−45} (superseding GF-241); binary normality of 1/α(2, 3) reduces to a single prescribed-start Weyl test on [3t, 9t) whose 2s-th moment over uniform starts is O_{s,h}(t^s) (exceptional proportion O(t^{−s})). (3) Cubic Lambert gate: on full-depth plateaus of C_1(3)³, qualifying cuts must delay supported sites of residues ±3, ±2, ±1 mod 9 by log_4 M, (2/3) log_4 M, (1/3) log_4 M + ω(1). (4) Cap-M continued fractions: nested alphabets ∅ ≠ A ⊊ B ⊆ {1, …, M} obey d_B − d_A ≥ log(1 + k ρ / (4|A|)) / (2 log(M + 1)) (ρ = (M + 1)^{−2}, k = |B ∖ A|), and under any unpaired positive Bernoulli measure real-analytic tuples (f_i) with base-group linear independence modulo constants are almost surely mixed-radix jointly normal.
"""
scope = """
Paper proof (reviewed and repaired per R3-Sonnet) with Finite certificates in scripts/phase42_joint_crossapp_sol.py (288 polar congruences, 2,310 Padé reductions, 331-cell degree-130 partition, 27,100-row mod-178481 automaton, 6,175 lifted mixed-product shapes / 175,492 ternary pairs, 846 cap-M dimension gaps). External inputs: PNT, Lindemann, Apéry, Adegoke (arXiv:1603.05810), Borwein–Bradley, Ghidelli (2019, context), and Li (2022, arXiv:1811.06484 v2, Thm 1.5, non-effective, for mixed-radix almost-sure joint normality via GF-262). Degree 256 / general 2^r, zero-slack D^+ ≤ 4/11, prescribed-start exclusion for 1/α(2, 3), irrationality of C_1(3)³, and all classical-constant normality questions remain Open. Cross-provider AI review is not independent human peer review.
"""
proof = ["notes/phase42/w1-joint-crossapp-sol.md", "notes/phase42/r3-review-dghw-sonnet.md"]
inputs = [
  "Prime number theorem; Lindemann (1882) and Apéry (1978) irrationality; K. Adegoke (arXiv:1603.05810) and Borwein–Bradley BBP identities.",
  "J. Li, Fourier decay, renewal theorem and spectral gaps for random walks on split semisimple Lie groups, arXiv:1811.06484 v2, Theorem 1.5 (non-effective, via GF-262, for mixed-radix almost-sure joint normality only).",
]
computation = ["scripts/phase42_joint_crossapp_sol.py"]
supersedes = ["GF-241"]
related = ["GF-241", "GF-260", "GF-261", "GF-262", "ST-35"]

[[result]]
id = "GF-277"
title = "All-modulus density classification of Stern partial sums H(n) mod d and single- and multi-clock polynomial-gap Stern digit and discrepancy laws"
topic = "discrepancy"
status = "paper"
statement = """
For Stern's diatomic sequence s(0) = 0, s(1) = 1, s(2n) = s(n), s(2n + 1) = s(n) + s(n + 1) and partial sums H(n) = Σ_{j < n} s(j): (1) For every modulus d ≥ 1 and residue r, the natural density of H(n) ≡ r mod d exists with power-saving error O_d(N^{1 − η_d}) and equals p_d(r) = A_d(r) B_d(r) / d, where A_d = 1 for odd d, (4/3, 2/3) on (even, odd) r for d ≡ 2 mod 4, and (4/3, 4/3, 4/3, 0) on (0, 1, 2, 3) mod 4 for 4 ∣ d (literally excluding H(n) ≡ 3 mod 4), while B_d = 1 for 3 ∤ d and (3/4, 9/8) on (3 ∣ r, 3 ∤ r) for 3 ∣ d; in particular H(n) is uniformly distributed mod d iff gcd(d, 6) = 1. (2) For coprime b, d ≥ 2, o = ord_d b, and k ≥ 2, X = d^{−1} Σ_{n ≥ 1} s(n) b^{−o n^k} is irrational with exact computable overlapping word frequencies and limiting extreme discrepancy; at b = 2 and odd d ≥ 3, binary zero frequency and discrepancy are (1/2 + 1/(2d), 1/d) for 3 ∤ d and (1/2 + 3/(8d), 5/(4d)) for 3 ∣ d (giving (5/8, 5/12) at d = 3). (3) Wave III multi-clock independence: for distinct degrees 2 ≤ k_1 < … < k_r and positive integers a_i, d^{−1} Σ_i a_i Σ_{n ≥ 1} s(n) b^{−o n^{k_i}} has site law b^J Σ_i a_i H_i mod d with independent H_i ~ p_d and uniform J mod o; at b = 2, d = 3, a_i = 1, zero frequency is (2 + (−1/8)^r)/3 and discrepancy is (1 + 2 · 8^{−r})/3, giving exact binary zero frequency 43/64 and limiting discrepancy 11/32 for quadratic plus cubic Stern clocks.
"""
scope = """
Paper proof (Wave I Wildcard Astra reviewed and repaired per R3-Sonnet; Wave III §4 multi-clock independence pending R7-Wave23-Gemini review clearance). Seven Stern recurrence and mod-2, mod-3, mod-4 algebraic theorems (stern_even, stern_odd, stern_sum_even, stern_sum_odd, stern_sum_mod_four_ne_three, stern_sum_mod_two, stern_sum_mod_three) are kernel-verified in NormalityChecker/ArithmeticOptimization.lean (Wave II review R7-Wave23-Gemini in progress). Finite certificates in scripts/phase42_wildcard_astra.py (211,200 reachable graph states through d = 72; interior long-division checks for d = 3, 5, 9, 15) and scripts/phase42_exploitation_astra.py (1,370 guarded 5-bit words for quadratic+cubic) corroborate the predictions. Undilated exponents n^k without the factor o remain Open. Priority of the all-modulus density formula relative to Reznick (2008) / Northshield (2022) is provisional pending human review. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.ArithmeticOptimization.stern_even",
  "NormalityChecker.ArithmeticOptimization.stern_odd",
  "NormalityChecker.ArithmeticOptimization.stern_sum_even",
  "NormalityChecker.ArithmeticOptimization.stern_sum_odd",
  "NormalityChecker.ArithmeticOptimization.stern_sum_mod_four_ne_three",
  "NormalityChecker.ArithmeticOptimization.stern_sum_mod_two",
  "NormalityChecker.ArithmeticOptimization.stern_sum_mod_three",
]
proof = ["notes/phase42/w1-wildcard-astra.md", "notes/phase42/r3-review-dghw-sonnet.md", "notes/phase42/w3-cross-track-exploitation-astra.md"]
computation = ["scripts/phase42_wildcard_astra.py", "scripts/phase42_exploitation_astra.py"]
related = ["GF-255", "GF-272"]

[[result]]
id = "GF-278"
title = "Kempner–Mahler quotients: word-frequency polygon theorem, prime zero-avoidance dichotomy, quadratic-reciprocity barrier, denominator-57 separation, ternary order 1,000 and two-clock arbitrary binary orders"
topic = "discrepancy"
status = "paper"
statement = """
For K_{b,c} = Σ_{n ≥ 0} b^{−c^n} (b, c ≥ 2) and reduced m K_{b,c} / d (gcd(b, d) = 1): (1) Polygon theorem: the cluster set of empirical length-L word laws is an explicit closed polygon Γ with vertices μ_{j+1} = μ_j / c + (1 − 1/c) ν_j, giving exact liminf/limsup word frequencies, exact (D^−, D^+), and Dim_FS = 0 for every d ≥ 1. (2) Prime primitive-root zero-avoidance dichotomy: when d is an odd prime with b primitive mod d and d ∤ m, either the head cycle hits 0 (oscillating digit-0 frequency and polygon extrema 1/d ≤ D^− ≤ D^+ < 1) or avoids 0 (all block frequencies exist and equal those of the full-reptend cycle of 1/d, exact discrepancy 2/d, and exact normality order κ = max{k : b^k ∣ d − 1}; e.g. K_{2,2}/37 has exact binary order 2 and discrepancy 2/37, K_{3,2}/163 ternary order 4, K_{3,4}/1459 ternary order 6). (3) Quadratic-reciprocity barrier (BA-133): b primitive mod prime d with b^k ∣ d − 1 forces b ≡ d ≡ 3 mod 4 for odd b and b ≡ 2 mod 4 with k ≤ 2 for even b. (4) Invariant separation: K_{2,2}/57 is binary simply normal (digit frequency exactly 1/2) while 2-bit frequencies oscillate (word 00 has liminf 68/567, limsup 166/567; D^+ = 202/567). (5) Wave III escalations: for any prime d with 3 primitive mod d and 9 ∣ d − 1, an explicit clock c = 1 + 5(d − 1)/6 yields a three-head zero-free cycle of exact ternary order v_3(d − 1) and discrepancy 2/d, certifying unconditionally exact ternary order 1,000 at d = 6446 · 3^{1000} + 1 (and GRH positive prime density δ_k via Moree 2008); two geometric binary clocks (L = 2^k, d = 2^L − 1, c = 2L) realize every exact binary order k ≥ 1 at Dim_FS = 0 with O(log N) word-count error and exact two-endpoint de Bruijn discrepancy D_∞ = (1 + x_{L−1} − x_0)/L ∈ ((2 − 2/L)/L, 2/L).
"""
scope = """
Paper proof (Wave I Wildcard Sonnet reviewed and repaired per R1a-Sol; Wave III §4 ternary order 1,000, GRH density, two-clock arbitrary binary orders and de Bruijn endpoint discrepancy pending R7-Wave23-Gemini review clearance). The three arithmetic lemmas of the quadratic-reciprocity barrier (primitive_root_odd_base_mod_four, primitive_root_four_not_dvd_base, primitive_root_even_base_order_le_two) are kernel-verified in NormalityChecker/ArithmeticOptimization.lean (Wave II review R7-Wave23-Gemini in progress). External inputs: Bourke–Hitchcock–Vinodchandran (2005) for Dim_FS = 0; quadratic reciprocity; Moree (2008, Hooley–Lenstra) strictly for the Conditional (GRH) prime-density remark. Finite certificates in scripts/phase42_wildcard_sonnet.py and scripts/phase42_exploitation_astra.py verify digit-level matches, 2,982 reciprocity checks (d < 20,000), K_2/57, d = 6446 · 3^{1000} + 1 primality/primitivity, and binary orders 1–8. Unconditional unboundedness of single-clock prime ternary orders remains Open. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.ArithmeticOptimization.primitive_root_odd_base_mod_four",
  "NormalityChecker.ArithmeticOptimization.primitive_root_four_not_dvd_base",
  "NormalityChecker.ArithmeticOptimization.primitive_root_even_base_order_le_two",
]
proof = ["notes/phase42/w1-wildcard-sonnet.md", "notes/phase42/r1a-review-cgem-wson-sol.md", "notes/phase42/w3-cross-track-exploitation-astra.md"]
inputs = [
  "C. Bourke, J. M. Hitchcock and N. V. Vinodchandran (2005, Theoret. Comput. Sci. 349) aligned block-entropy characterization of Dim_FS.",
  "Quadratic reciprocity for the Jacobi symbol.",
  "P. Moree, On primes in arithmetic progression having a prescribed primitive root II, MPIM preprint 2008-111, Theorems 1–2 (strictly for the Conditional GRH density δ_k only).",
]
computation = ["scripts/phase42_wildcard_sonnet.py", "scripts/phase42_exploitation_astra.py"]
related = ["GF-01", "GF-02", "GF-37", "GF-255", "GF-272"]

[[result]]
id = "GF-279"
title = "Finite-Depth Extremal-Endpoint Principle and exact base-b discrepancies of Thue–Morse, Mahler's reciprocal Y_b (three-regime fixed point D_∞(Y_2; 2) = Y_2), Rudin–Shapiro, Paperfolding and Fibonacci constants"
topic = "discrepancy"
status = "paper"
statement = """
(1) Finite-Depth Extremal-Endpoint Principle: for any uniquely ergodic subshift (X, S, μ) over {0, …, b − 1} with injective radix map π and atomless pushforward ν = π_∗ μ obeying the cylinder mass floor μ([u]) ≥ b^{−(L−1)} for all L > L_0 (automatic for aperiodic linearly recurrent subshifts), g(t) = F(t) − t satisfies g(a_w) ≤ g(t) ≤ g(b_w) on every depth-L_0 hull [a_w, b_w], collapsing D_∞(x; b) to the finite endpoint maximum max g(b_w) − min g(a_w). (2) Two-digit Thue–Morse & Mahler reciprocal Y_b = 1/X_b (EA-25, sharpening GF-32): for digit gap Δ ∈ {1, …, b − 1}, D_∞(x_{b, c_0, c_1}; b) = max(1 − Δ(1 − Y_b), (Δ/b) Y_b); hence D_∞(τ_b; b) = Y_b for every b ≥ 2, and Mahler's reciprocal obeys the exact three-regime transcendental phase transition D_∞(Y_2; 2) = Y_2 ∈ [0.350183865439, 0.350183865440] (self-referential fixed point), D_∞(Y_3; 3) = (2/3) Y_3 ∈ [0.390124943776, 0.390124943777], and D_∞(Y_b; b) = 2 Y_b − 1 for all b ≥ 4. (3) Rudin–Shapiro ρ_b: exact binary normality order 3 at Dim_FS = 0, and transcendental D_∞(ρ_2; 2) = (797 + ρ_2)/8192 ∈ [0.097298676285, 0.097298676286], D_∞(ρ_b; b) = (b − 2)/(b − 1) + (2/b) ρ_b for b ≥ 3. (4) Regular Paperfolding P_b: exact binary order 2 at Dim_FS = 0, and transcendental D_∞(P_2; 2) = 15/16 + P_2 − P_2^{(−1/3)} ∈ [0.184835452876, 0.184835452877], D_∞(P_b; b) = 1 + (1/b) P_b − P_b^{(−1/3)} for b ≥ 3 (where P_b^{(−1/3)} satisfies a quartic Mahler equation), while P_2/3 is proved binary simply normal with D_∞(P_2/3; 2) = D_∞(P_2; 2)/3 via exact ℤ[ω] transfer-matrix spectral radius √3 < 2. (5) Fibonacci word constant Φ_b: universally D_∞(x_{α, b}; b) ≥ 1 − 1/b for every Sturmian constant, attained with exact rational equality D_∞(Φ_b; b) = 1 − 1/b for all b ≥ 2; conversely, every reduced rational p/q ∈ (0, 1) is a strict Christoffel spike D ≥ 2^{q−1}/(2^q − 1) > 1/2, proving the binary Sturmian 1/2-plateau has empty relative interior.
"""
scope = """
Paper proof (reviewed and repaired per R6-Sol, commit 8ca98e2) with Finite certificates (1,864 exact zero-float checks in scripts/phase42_wildcard_gemini.py auditing b = 2, 3 finite-depth cylinder trees, ℤ[ω] Faddeev–LeVerrier factorization, Christoffel spikes q ≤ 18 and bit-31 refutation of −10/3). All five main discrepancy formulas are self-contained without external inputs; External inputs enter only for transcendence commentary (Mahler 1929, Dekking 1977, Ferenczi–Mauduit 1997, Adamczewski–Bugeaud 2007 + Büchi–Bruyère / Allouche–Shallit 2003 §14.4), Dim_FS = 0 (Bourke–Hitchcock–Vinodchandran 2005 Thm 5.10), and sharpness of the paperfolding floor at L ≥ 7 (Allouche 1992). Measure/dimension of the Sturmian plateau and normality of X_b = 1/Y_b remain Open. Priority is provisional pending human specialist literature review. Cross-provider AI review is not independent human peer review.
"""
proof = ["notes/phase42/w1-wildcard-gemini.md", "notes/phase42/r6-review-wildcard-gemini-sol.md"]
inputs = [
  "K. Mahler (1929, Math. Ann. 101), F. M. Dekking (1977), S. Ferenczi and C. Mauduit (1997), and B. Adamczewski and Y. Bugeaud (2007, Ann. of Math. 165, Thms 1.1 & 1.3; with Büchi–Bruyère in Allouche–Shallit 2003 §14.4) (transcendence commentary only).",
  "C. Bourke, J. M. Hitchcock and N. V. Vinodchandran (2005, Theoret. Comput. Sci. 349, Thm 5.10) (finite-state strong dimension Dim_FS = 0).",
  "J.-P. Allouche (1992, Thm 1) (sharpness of paperfolding cylinder floor at L ≥ 7 only).",
]
computation = ["scripts/phase42_wildcard_gemini.py"]
supersedes = ["GF-32"]
related = ["GF-29", "GF-32", "GF-37", "GF-280"]

[[result]]
id = "GF-280"
title = "Fermat-order rational-scaling dichotomy for Y_b/d and τ_b/d, exact mixed-denominator factorization, universal atomless limit existence and full-span [0, 1] zero-dimension limitation"
topic = "discrepancy"
status = "paper"
statement = """
Fix integer radix b ≥ 2 and factor every integer d ≥ 1 coprime to b uniquely as d = d_F d_nf, where every prime of d_F has dyadic multiplicative order ord_p(b) = 2^r (for b = 2, Fermat-number primes) and no prime of d_nf has dyadic order. (1) Non-dyadic-order commutator equidistribution: when d_F = 1, the digit-append bijections (F_0, F_1) on the pure squaring cycle obey the universal group commutator [F_1 F_0^{−1}, F_0 F_1 F_0^{−2}](y, t, κ) = (y − 2(−1)^t 1, t, κ), forcing power-saving convergence to exact d-fold uniform tilings, D_∞(Y_b/d; b) = D_∞(Y_b; b)/d, D_∞(τ_b/d; b) = Y_b/d, and unconditional binary simple normality of both Y_2/d and τ_2/d. (2) Dyadic-order exact product cancellation: d_F ∣ D_k(b) = ∏_{j=0}^{k−1} (b^{2^j} − 1) for large k gives b^{2^k−1} Y_b / d_F = m Y_{b^{2^k}}, driving D_∞(Y_b / D_k(b); b) → 1 (with D_∞(Y_2 / D_k(2); 2) > 1 − (k + 2)/2^k) and lim_{k → ∞} D_∞(Y_2 / (2^{2^k} − 1); 2) = 1/2; exact block long division certifies binary simple nonnormality of τ_2/d at d ∈ {3, 5, 15, 17, 51, 85, 255, 257} (f_1 = 3/8, 7/16, 5/16, 3/8, 5/16, 11/32, 9/32, 25/64). (3) Mixed-denominator factorization & universal limit existence: for every d = d_F d_nf coprime to b, D_∞(Y_b / (d_F d_nf); b) = D_∞(Y_b / d_F; b) / d_nf identically, and an enlarged-modulus CRT state space proves atomless weak limit existence of D_∞(τ_b/d; b) for every coprime d. (4) Full-span zero-dimension limitation (BA-135): every Y_b/d and τ_b/d has Dim_FS = 0 and lies outside K_b, yet inf_{gcd(d,b)=1} D_∞(Y_b/d; b) = 0 and sup_{gcd(d,b)=1} D_∞(Y_b/d; b) = 1 (and inf D_∞(τ_b/d; b) = 0).
"""
scope = """
Paper proof (reviewed and repaired per R6-Sol, commit 8ca98e2) with Finite certificates in scripts/phase42_wildcard_gemini.py (944 checks in verify_theorem_3 covering sampled commutators, 4 exhaustive Schreier graphs, eight Fermat-order one-frequencies, mixed-denominator CRT reconstructions and X_2 counterexamples). External input: Bourke–Hitchcock–Vinodchandran (2005, Thm 5.10) for Dim_FS = 0. Whether sup_{gcd(d,b)=1} D_∞(τ_b/d; b) = 1, closed forms for general d_F, and general rational-scaling dichotomies for ρ_b/d and P_b/d remain Open. Priority is provisional pending human specialist literature review. Cross-provider AI review is not independent human peer review.
"""
proof = ["notes/phase42/w1-wildcard-gemini.md", "notes/phase42/r6-review-wildcard-gemini-sol.md"]
inputs = [
  "C. Bourke, J. M. Hitchcock and N. V. Vinodchandran (2005, Theoret. Comput. Sci. 349, Thm 5.10) for finite-state strong dimension Dim_FS = 0.",
]
computation = ["scripts/phase42_wildcard_gemini.py"]
related = ["GF-32", "GF-37", "GF-279"]

[[result]]
id = "GF-281"
title = "Phase 42 exact-arithmetic synthesis toolbox extension: log-identity, log-pareto, log-dual, dyadic-packet, quadratic-word-law, coupled-recoding, stern-residues and kempner-mahler actions"
topic = "certificates"
status = "computation"
statement = """
The exact-arithmetic representation-synthesis toolbox (GF-213, GF-227, GF-244, GF-263) is extended from 24 to 32 CLI actions in scripts/representation_synthesis.py and scripts/research_tools.py by folding eight Phase 42 exact engines: log-identity, log-pareto, log-dual, dyadic-packet, quadratic-word-law, coupled-recoding, stern-residues and kempner-mahler, verified by expanded unit and regression tests in scripts/test_representation_synthesis.py.
"""
scope = """
Finite certificate only (commit 4505dde; Wave II review R7-Wave23-Gemini in progress): records that the eight new CLI actions execute in exact integer/rational arithmetic without floating-point comparisons and pass their regression suite on finite inputs. Establishes no asymptotic theorem and changes no benchmark status. Cross-provider AI review is not independent human peer review.
"""
proof = ["notes/phase42/w2-synthesis-literature-registry-gemini.md"]
computation = ["scripts/representation_synthesis.py", "scripts/research_tools.py", "scripts/test_representation_synthesis.py"]
related = ["GF-213", "GF-227", "GF-244", "GF-263", "GF-264", "GF-265", "GF-270", "GF-272", "GF-274", "GF-277", "GF-278"]
```

### 5.2 Draft `docs/atlas/barriers.toml` Entries (`BA-126`–`BA-135`, 10 Entries)

At Wave IV integration, set `[meta]` to `status_as_of = "Phase 42"`, `record_count = 135`, and update `docs/atlas/BARRIERS_SCHEMA.md` line 35 accordingly.

```toml
[[barrier]]
id = "BA-126"
name = "Clearing-budget floor at D = 191 for (24, 10, 120) two-group dyadic ln 2 searches"
category = "proof_mechanism_limitation"
registry_ids = ["GF-264", "GF-265"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-23"]
target_property = "Complete prime-band cancellation above cutoff 10 at termwise precision budget P = 120 with termwise clearing budget D ≤ 191 in the (H, B, P) = (24, 10, 120) dyadic ln 2 space."
blocked_mechanism = "Two-group dyadic logarithm identities with termwise contraction 2^120 |x|^h ≤ 1 and termwise clearing kh ≤ 191, across arbitrary support size and rational coefficient height."
statement = "In the full unpruned 264-column dyadic alphabet for (H, B, P) = (24, 10, 120) and clearing budget D ≤ 191, an exact rational dual vector y satisfies y^T M = 0 and y^T b = 1 (with dual weights 0 and −640/441 on the (10, 12] and (12, 24] band rows), unconditionally ruling out any rational weight vector of any support size or height achieving top-band cancellation on (12, 24]. The floor is sharp: D = 192 admits the 13-node crossing identity at (1/12, 3/5)."
witness_or_bound = "Exact 264-column rational dual certificate (259 nonzero entries) kernel-verified in band191_infeasible; sharp witness at D = 192 (log_crossing_product)."
bypass_conditions = "Raising clearing budget to D ≥ 192 (attained at 13 nodes), changing the cutoff-group ratios (as in the 24-node (2, 1) identity at D = 22, P = 14 with combined rate < 1/2), or cancelling lower bands without zeroing (12, 24]."
evidence_level = "Kernel-verified"
lean_scope = "NormalityChecker.ArithmeticOptimization.band191_alphabet_card, band191_alphabet_mem, band191_precision_iff, band191_dual_annihilates, band191_dual_normalized and band191_infeasible are kernel-verified (Wave II review R7-Wave23-Gemini in progress)."
sources = ["notes/phase42/w1-rep-search-sol.md", "NormalityChecker/ArithmeticOptimization.lean", "scripts/phase42_rep_search_sol.py"]

[[barrier]]
id = "BA-127"
name = "Pre-clearing adelic masking barrier and universal pure-series node-depth conservation floor"
category = "information_limitation"
registry_ids = ["GF-266"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-23"]
target_property = "Extracting base-b real digit or discrepancy bounds for ln 2 from off-radix denominator arithmetic (q, V/q, ord_q(b), prime-band congruences) and low b-adic congruences when unshifted radix depth a exceeds precision P, or obtaining all-large-index irrationality-grade approximants from fixed logarithm series."
blocked_mechanism = "Pre-clearing rational-orbit transfer (a > P) using off-radix orbit and low b-adic data alone, and fixed-schedule pure rational-node logarithm series seeking log_2 Q_n < (1 − δ) P_n for all large n."
statement = "Whenever a reduced rational S = A/(b^a q) satisfies a > P ≥ 1, every length-P base-b digit word w is uniquely realized by a reduced rational with identical (b^a q, V, U mod b^{a−P}) and identical post-clearing orbit {b^j S} (j ≥ P), so off-radix orbit data and low b-adic congruences cannot exclude any length-P prefix. Moreover, every fixed dyadic logarithm series (and every multi-prime rational-node series under GF-250 §G4's C_ℓ ≠ 0) satisfies limsup log_2 Q_n / P_n ≥ 1 + ρ_good / ln 2 > 1, ruling out all-large-index irrationality-grade bounds (for Phase 41's 12-node identity, a_n > P_n holds across 1 ≤ n ≤ 6,148,914,691,236,517,205 and on exact density > 1 − 2^{−64}; for Phase 42's 24-node identity, on density > 997/1000)."
witness_or_bound = "Exact bijection U_hi ↔ w on {0, …, b^P − 1} (adelic_masking, adelic_masking_unique, adelic_masking_tail); 12-node uniform overhang ≥ 70 bits through n = 6,148,914,691,236,517,205; universal limsup ≥ 1 + ρ_good / ln 2 > 1."
bypass_conditions = "Irrationality-grade Padé/Rukhadze–Hata or Legendre approximants with post-clearing window W_post > log_2 q_n (as in GF-268 for BC-24), positive-density floor-disagreement hits (Theorem B3.2), or controlling coupled pre-clearing (U_n, V_n) using real-enclosure equations."
evidence_level = "Lean-supported paper proof"
lean_scope = "NormalityChecker.ArithmeticOptimization.adelic_masking, adelic_masking_unique, adelic_masking_tail, adelic_split and adelic_split_floor are kernel-verified (Wave II review R7-Wave23-Gemini in progress); the 12-node density > 1 − 2^{−64} overhang and PNT-based limsup node-depth conservation floor are Paper proof."
sources = ["notes/phase42/w1-intrinsic-transfer-gemini.md", "notes/phase42/r1b-review-trackb-sol.md", "NormalityChecker/ArithmeticOptimization.lean"]

[[barrier]]
id = "BA-128"
name = "Fouvry global-modulus ray-cutoff wall: T(S)/√N diverges for S ≥ C_0 (log N)^{1/0.66}"
category = "proof_mechanism_limitation"
registry_ids = ["GF-267"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-05", "BF-23"]
target_property = "Proving uniform discrepancy decay D_N(F_S; b) → 0 for full logarithm-ray heads F_S at cutoff S growing toward the sufficient diagonal S = N (or S = N − o(N)) via global-modulus splitting modulo T(S) = ord_C(b)."
blocked_mechanism = "Splitting exponential sums of full logarithm-ray heads F_S into T(S) residue classes modulo the global coprime period T(S) = ord_C(b) and applying the triangle inequality per class."
statement = "For full logarithm-ray heads F_S in binary (b = 2, p = 3) and native ternary (b = 3, p = 5), Fouvry's lower bound on primes q ≤ S with P^+(q − 1) > q^{0.668} forces log T(S) ≥ c_1 S^{0.66} for all sufficiently large S. Consequently, for sufficiently large C_0 > 0, the global-modulus completion upper-bound term T(S)/√N in Theorem B4.1(4) diverges whenever S ≥ C_0 (log N)^{1/0.66} (1/0.66 = 50/33 ≈ 1.5152), confining the global-modulus method to [c_b log N log log N / log log log N, C_0 (log N)^{1/0.66}] far below S = N."
witness_or_bound = "log T(S) ≥ c_1 S^{0.66} from Fouvry (1985), yielding T(S)/√N → ∞ for S ≥ C_0 (log N)^{50/33}."
bypass_conditions = "Per-cell reduced moduli, occupied-class counting/lengths, or direct joint exponential-sum cancellation saving T(S) across residue classes modulo C rather than applying the triangle inequality class by class."
evidence_level = "Paper proof"
lean_scope = "none (Paper proof using External input: É. Fouvry, Invent. Math. 79 (1985), 383–407)"
sources = ["notes/phase42/w1-intrinsic-transfer-gemini.md", "notes/phase42/r1b-review-trackb-sol.md", "É. Fouvry, Invent. Math. 79 (1985), 383–407"]

[[barrier]]
id = "BA-129"
name = "Doubled-log partition deadline floor for unsplit native BC-13 and BC-24 pairs"
category = "actual_restriction"
registry_ids = ["GF-269"]
expansion_ids = ["EA-03"]
benchmarks = ["BC-13", "BC-24"]
target_property = "Chronological closing index M_N of any positive fixed-support partition keeping adjacent Gregory pairs (BC-13, arctan(1/2)) or alternating pairs (BC-24, L(1, χ₋₃)) whole."
blocked_mechanism = "Positive finite-group partitioning of unsplit adjacent pairs of BC-13 or BC-24 into ℤ[1/S] for any fixed finite prime set S."
statement = "For any fixed finite prime set S, if a positive ℤ[1/S]-partition of the unsplit adjacent Gregory pairs of BC-13 (arctan(1/2)) or the unsplit adjacent alternating pairs of BC-24 (L(1, χ₋₃)) exists, its closing deadline satisfies M_N ≥ 2N(log_2 N − 2 log_2 log_2 N − O(1)) (on both the odd-denominator clock 4j + 3 and the consecutive pair clock)."
witness_or_bound = "Signed odd-multiplier counting over primes p ∈ (N − N/log N, N − 2] with mandatory term 1 strictly dominating tail ≤ 1/2 (checked across primes 11 ≤ p ≤ 97 in scripts/phase42_partitions_astra.py)."
bypass_conditions = "Splitting original pairs into dissected pieces entering different groups (as in the positive ternary dissection of BC-24 in GF-245/GF-270), signed/weighted combinations, or growing prime support S(N)."
evidence_level = "Paper proof"
lean_scope = "none (Paper proof with External input: prime number theorem with de la Vallée Poussin error term)"
sources = ["notes/phase42/w1-partitions-astra.md", "notes/phase42/r2-review-ac-gemini.md", "scripts/phase42_partitions_astra.py"]

[[barrier]]
id = "BA-130"
name = "Universal squared-logarithmic deadline floor under at most two open groups (Ω(N) ≤ 2)"
category = "actual_restriction"
registry_ids = ["GF-270"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-23"]
target_property = "Achieving an O(N log N) or single-bank-width closing deadline M_N simultaneously with bounded open-group count Ω(N) ≤ 2 for a positive ℤ[1/S]-partition of ln 2."
blocked_mechanism = "Low-overlap chronological positive partitions of ln 2 maintaining at most two simultaneously open groups (Ω(N) ≤ 2 eventually)."
statement = "For any fixed finite prime set S ∋ 2 and any positive ℤ[1/S]-partition of ln 2 = Σ 1/(n 2^n) satisfying Ω(N) ≤ 2 eventually, record-group composition forces limsup_{N → ∞} M_N / (N (log_2 N)²) ≥ 1. In addition, the prescribed recursive-marker construction X_{k+1} = R_{G_k} + 1 necessarily spends two bank widths M_N ≍ N H(N)² along the subsequence N = X_i + 1, yielding M_N ≪ N (log N)^8 (log log N)^{40} from GF-269's bank."
witness_or_bound = "Record-group composition m_{i+1} ≥ f(m_i − 1) on f(t) = t(log_2 t − 2 log_2 log_2 t − O(1)) forced by u_{i+2} ≥ m_i when Ω ≤ 2."
bypass_conditions = "Allowing unbounded open groups Ω(N) → ∞ (as in GF-269's single-width M_N ≪ N (log N)^4 (log log N)^{20} construction), or finding an O(log p) scalar bank width (which would match N (log N)² up to constants at Ω = 2)."
evidence_level = "Paper proof"
lean_scope = "none (Paper proof using External input: PNT via the unrestricted N log_2 N lower bound; Wave III review R7-Wave23-Gemini in progress)"
sources = ["notes/phase42/w3-cross-track-exploitation-astra.md", "notes/phase42/w1-partitions-gemini.md"]

[[barrier]]
id = "BA-131"
name = "Partition resource trade-off floors and scoped selective-ℤ[1/{2,p}] real-error template obstructions"
category = "information_limitation"
registry_ids = ["GF-270", "GF-271"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-23"]
target_property = "Simultaneously keeping group sizes small with subpower deadlines, bounding overlap with small groups, achieving large 2-adic depth drops with few deep atoms, or transferring selective ℤ[1/{2,p}]-partition unions directly into CR-01/OP-09/GF-177/AC-01 via single-approximant real-error bounds."
blocked_mechanism = "Small-group or bounded-overlap positive partitions of ln 2, and single-approximant real-error / aligned-overlap transfer from selective ℤ[1/{2,p}]-partitions."
statement = "In any positive ℤ[1/S]-partition of ln 2 (fixed finite S ∋ 2): (1) bounded group size |G| ≤ r forces M_N ≫_r N^{1+1/r} (ln N)^{−1/r} (and M_N = N^{1+o(1)} forces K_N → ∞); (2) Ω(N) · max_{open} |G| ≥ (1/2 − o(1)) N/ln N and (under R_G ≥ 3 M_G / log_2 M_G) μ(t_N) K_N ≥ (1/2 − o(1)) N/ln N; (3) achieving depth drop E_G − R_G ≥ Δ requires deep-tail size |G_deep| ≥ √(2Δ / log_2 M_G) − O(1); (4) closing [1, N] inside [1, N] via growing S(N) requires |S(N)| ≥ (1 − o(1)) π(N); and (5) for selective ℤ[1/{2,p}]-partitions, four scoped obstructions block single-approximant real-error transfer: whole-union preperiod inversion R_F > t_max (under R_F ≥ (1 + ε) M_F / log_2 M_F), near-maximal period overflow P_F ≫ t_max, Marcovecchio's μ(ln 2) < 3.57455391 exclusion of diverging gaps and p ≥ 5 full cells under |ln 2 − W_F| < 2^{−(t+T)}, and unprotected-prime conservation / scoped AC-03 constant-denominator rigidity on polynomial-length overlaps."
witness_or_bound = "Size-restricted subset counting, top-band pigeonhole, deep-tail inequality (Theorem 2.2(a)), and exact 5-ring finite certificates (S5–S6 in scripts/phase42_partitions_gemini.py)."
bypass_conditions = "Circle-distance models allowing integer wrap-around, general mean-error AC-01 models, disjoint blocks or short overlaps evading AC-03, superlinear 2-adic collapse R_F = o(M_F / log M_F) (requiring Ω(√(M_F / log M_F)) deep-tail atoms), or non-partition mechanisms."
evidence_level = "Paper proof"
lean_scope = "none (Paper proof with External inputs: PNT, Rosser–Schoenfeld, and R. Marcovecchio, Acta Arith. 139 (2009), Thm 1.1; finite checks in scripts/phase42_partitions_gemini.py)"
sources = ["notes/phase42/w1-partitions-gemini.md", "notes/phase42/r1a-review-cgem-wson-sol.md", "scripts/phase42_partitions_gemini.py"]

[[barrier]]
id = "BA-132"
name = "Multi-block single-unit Lambert pricing minimality obstruction in power-of-two radices"
category = "proof_mechanism_limitation"
registry_ids = ["GF-274"]
expansion_ids = ["EA-15"]
benchmarks = ["BF-18", "BF-26"]
target_property = "Lowering any entry of the single-unit signed phase price vectors (1, 2, 4), (6, 5, 3) (octal) or (1, 2), (2, 1) (quaternary) by expanding single signed units across wider multi-block replacement spans."
blocked_mechanism = "Single-unit signed recoding over arbitrarily many radix-B (B = 2^ℓ, ℓ ≥ 2) digit blocks within the modulo-(B − 1) additive price-conservation accounting of Track F."
statement = "In every power-of-two radix B = 2^ℓ (ℓ ≥ 2), any nonnegative integer price assigned to a single signed unit at internal bit phase 0 ≤ i < ℓ that is congruent to its signed value modulo B − 1 is at least 2^i (positive unit) or B − 1 − 2^i (negative unit), even allowing replacement over arbitrarily many radix-B blocks, because shifting by one block multiplies the value by B ≡ 1 mod (B − 1). Hence wider multi-block single-unit replacements cannot bypass BA-118; any saving strictly requires collective multi-unit coupling."
witness_or_bound = "Exact congruence preservation under B ≡ 1 mod (B − 1) and minimal positive residue classes 2^i, B − 1 − 2^i ∈ (0, B − 1) (checked across 108 phase/sign prices)."
bypass_conditions = "Collective multi-unit recoding on simultaneous negative/positive sources (as in GF-274's coupled source-disjoint saving > 9.1243 × 10^{−26} per octal digit) or non-modular pricing accounting."
evidence_level = "Lean-supported paper proof"
lean_scope = "NormalityChecker.ArithmeticOptimization.octal_cyclic_carry, quaternary_cyclic_carry and carry_saving_ge_modulus are kernel-verified (Wave II/III review R7-Wave23-Gemini in progress); the multi-block minimality deduction is Paper proof."
sources = ["notes/phase42/w3-cross-track-exploitation-astra.md", "notes/phase42/w1-lambert-astra.md", "NormalityChecker/ArithmeticOptimization.lean"]

[[barrier]]
id = "BA-133"
name = "Single-clock Kempner–Mahler quadratic-reciprocity barrier: even-base full-reptend prime normality order is at most 2"
category = "actual_restriction"
registry_ids = ["GF-278"]
expansion_ids = ["EA-24"]
benchmarks = ["BC-45", "BF-21"]
target_property = "Exact base-b normality order k of single-clock Kempner–Mahler rational quotients m K_{b,c} / d at an odd prime denominator d with b a primitive root modulo d."
blocked_mechanism = "Zero-free full-reptend prime quotients m (Σ b^{−c^n}) / d where exact normality order equals max{k : b^k ∣ d − 1}."
statement = "If d is an odd prime, b ≥ 2 is a primitive root modulo d, and b^k ∣ d − 1 for some k ≥ 1, then quadratic reciprocity forces: (a) b ≡ d ≡ 3 (mod 4) when b is odd; and (b) b ≡ 2 (mod 4) and k ≤ 2 when b is even (in particular, for b = 2, max{k : 2^k ∣ d − 1} ≤ 2, with value 2 iff d ≡ 5 mod 8). Thus in the zero-free full-reptend prime regime, bases divisible by 4 and odd bases ≡ 1 (mod 4) never attain even simple normality, and binary order is capped at 2."
witness_or_bound = "Jacobi symbol (b/d) = −1 vs b^k ∣ d − 1 (kernel-verified in primitive_root_*; verified exhaustively over 2,982 pairs for d < 20,000, 2 ≤ b ≤ 60)."
bypass_conditions = "Two geometric clocks (GF-278 / W3 §4 realizes every binary order k ≥ 1 via binary de Bruijn cycles on d = 2^{2^k} − 1), odd bases b ≡ 3 mod 4 (where ternary order 1,000 is unconditionally certified at d = 6446 · 3^{1000} + 1), or composite denominators with multiple orbits (open for single-clock binary order ≥ 3)."
evidence_level = "Lean-supported paper proof"
lean_scope = "NormalityChecker.ArithmeticOptimization.primitive_root_odd_base_mod_four, primitive_root_four_not_dvd_base and primitive_root_even_base_order_le_two are kernel-verified (Wave II review R7-Wave23-Gemini in progress); the zero-avoidance transfer to m K_{b,c}/d is Paper proof."
sources = ["notes/phase42/w1-wildcard-sonnet.md", "notes/phase42/r1a-review-cgem-wson-sol.md", "NormalityChecker/ArithmeticOptimization.lean"]

[[barrier]]
id = "BA-134"
name = "Fixed-argument theta order-zero / order-one obstructions and d = 3, d = 7 finite-normality exclusions"
category = "actual_restriction"
registry_ids = ["GF-272"]
expansion_ids = ["EA-21"]
benchmarks = ["BF-09", "BF-11"]
target_property = "Simple normality of ψ(1/2)/d, binary order-two normality of fixed undilated φ(−1/2)/d, order-two binary normality of a φ(−2^{−h})/7, and order-two binary normality of P(D)E(1/2)/3 or P(D)E³(1/2)/3."
blocked_mechanism = "Fixed-argument quadratic q-series quotients and arbitrary integer polynomial Euler operators at low denominators."
statement = "In binary: (1) ψ(1/2)/d has 1-frequency strictly below 1/2 (exact order 0) for every positive integer d (reflection pairs nonzero heads while zero heads face a positive tail); (2) φ(−1/2)/d has exact order 1 at every prime power, every denominator of odd or twice-odd binary order, every odd denominator supported on even-order primes (via Gauss-sum drift peeling), and exhaustively all d ≤ 50,000; (3) denominator 7 admits no order-two binary Jacobi law a φ(−2^{−h})/7 for any numerator or dilation (odd-order clock obstruction, kernel-verified); and (4) exhaustive falling-factorial enumeration rules out binary order-two normality for P(D)E(1/2)/3 and P(D)E³(1/2)/3 over every nonzero integer polynomial P of any degree."
witness_or_bound = "Reflection symmetry on ψ(1/2)/d, quadratic Gauss-sum drift valuation v_p(C_j) = j, missing-factor-of-two transition parity, kernel-verified theta_seven_order_two_exclusion, and exhaustive 27-table × 2-sign scan at d = 3."
bypass_conditions = "Variable dilation h with larger denominators (minimal odd denominators 5, 15, 255 for orders 2, 3, 4 in a φ(−2^{−h})/d, or 527 for a = 1), or untested composite denominators > 50,000 combining a peeling-blocked even-order prime chain terminated by an odd-order prime."
evidence_level = "Lean-supported paper proof"
lean_scope = "NormalityChecker.ArithmeticOptimization.theta_seven_order_two_exclusion, theta_seven_forcing_period and theta_seven_head_cycle are kernel-verified (Wave II review R7-Wave23-Gemini in progress); the infinite-class ψ/φ obstructions and d = 3 operator exclusion are Paper proof with Finite certificates."
sources = ["notes/phase42/w1-automata-astra.md", "notes/phase42/r3-review-dghw-sonnet.md", "NormalityChecker/ArithmeticOptimization.lean"]

[[barrier]]
id = "BA-135"
name = "Full-span [0, 1] zero-dimension discrepancy limitation and failure of odd-division simple-normality invariance for Y_b/d and τ_b/d"
category = "transfer_counterexample"
registry_ids = ["GF-280"]
expansion_ids = ["EA-25"]
benchmarks = ["BF-27"]
target_property = "Inferring a uniform lower or upper discrepancy bound from Dim_FS = 0 and non-membership in K_b, or preserving binary simple normality under division by odd integers."
blocked_mechanism = "Transferring finite-state strong dimension Dim_FS = 0 (zero topological entropy) or x ∉ K_b into a uniform discrepancy bound on rational multiples x/d, and assuming odd integer division preserves binary simple normality."
statement = "Across positive coprime rational divisions Y_b/d of the single automatic constant Y_b = 1/X_b (EA-25), every quotient satisfies Dim_FS(Y_b/d; b) = 0 and Y_b/d ∉ K_b, yet inf_{gcd(d,b)=1} D_∞(Y_b/d; b) = 0 (along powers of any non-dyadic-order prime) and sup_{gcd(d,b)=1} D_∞(Y_b/d; b) = 1 (along d = D_k(b) = ∏_{j<k}(b^{2^j} − 1)). Moreover, binary simple normality is not invariant under odd integer division: τ_2/d is binary simply normal for every odd d divisible by no Fermat-number prime, yet fails binary simple normality at the eight certified Fermat-order denominators d ∈ {3, 5, 15, 17, 51, 85, 255, 257}."
witness_or_bound = "D_∞(Y_b/p^r; b) = D_∞(Y_b; b)/p^r → 0 (non-dyadic-order prime p), D_∞(Y_2/D_k(2); 2) > 1 − (k + 2)/2^k → 1, and f_1(τ_2/3; 2) = 3/8 ≠ 1/2 (944 exact checks in scripts/phase42_wildcard_gemini.py)."
bypass_conditions = "Restricting divisors d to non-dyadic-order integers (which gives exact uniform tiling D_∞(x/d; b) = D_∞(x; b)/d and preserves binary simple normality of Y_2/d and τ_2/d) or requiring positive finite-state dimension / normality rather than Dim_FS = 0."
evidence_level = "Paper proof"
lean_scope = "none (Paper proof with External input: Bourke–Hitchcock–Vinodchandran 2005 Thm 5.10 for Dim_FS = 0, and Finite certificates in scripts/phase42_wildcard_gemini.py)"
sources = ["notes/phase42/w1-wildcard-gemini.md", "notes/phase42/r6-review-wildcard-gemini-sol.md", "scripts/phase42_wildcard_gemini.py"]
```

### 5.3 Wave IV Blueprint for `notes/phase38/coverage-manifest.toml`

Appending `GF-264`–`GF-281` (18 entries) updates `[manifest]` from `total = 443` to **`total = 461`**:
- `count_representation_synthesis`: `115 → 124` (`+9`: `GF-264`, `GF-269`, `GF-270`, `GF-271`, `GF-272`, `GF-275`, `GF-277`, `GF-278`, `GF-281`)
- `count_transfer_tool`: `84 → 86` (`+2`: `GF-267`, `GF-279`)
- `count_cancellation_rationalization`: `63 → 64` (`+1`: `GF-265`)
- `count_limitation`: `65 → 67` (`+2`: `GF-266`, `GF-280`)
- `count_target_constant`: `112 → 116` (`+4`: `GF-268`, `GF-273`, `GF-274`, `GF-276`)
- `count_not_presently_relevant`: `4 → 4` (`+0`)

Exact `tomllib`-validated rows (zero floats, conforming to `scripts/phase38_validate_inventory.py`):

```toml
[[entry]]
id = "GF-264"
category = "representation_synthesis"
reason = "Kernel-verified Phase 42 finite certificates: 24-node and 13-node ln 2 identities with combined rate < 1/2, Gaussian arctan(1/2), and unpruned D = 191 dual exclusion"

[[entry]]
id = "GF-265"
category = "cancellation_rationalization"
reason = "Twenty-four-node ln 2 identity beating CC-01 combined rate (1/14, 4/7; 0.467513 < 1/2), 15-metric Pareto frontier, sharp D = 191 floor (BA-126), and parity-sensitive binary depth laws"

[[entry]]
id = "GF-266"
category = "limitation"
reason = "Split-horizon orbit transfer, pre-clearing adelic masking barrier and universal pure-series node-depth floor (BA-127), 12-node overhang, and cross-representation floor-disagreement certifiers"

[[entry]]
id = "GF-267"
category = "transfer_tool"
reason = "Sixteenfold logarithm-ray cutoff widening (gamma < 1), exact full-head zero valuation A(0, S) = 0, super-logarithmic full-head uniformity, and Fouvry global-modulus wall (BA-128)"

[[entry]]
id = "GF-268"
category = "target_constant"
reason = "Self-contained symmetric shifted-Legendre forms and unconditional intrinsic base-b run, periodic-block, transition, and word-complexity laws for BC-24 (L(1, chi_{-3}))"

[[entry]]
id = "GF-269"
category = "representation_synthesis"
reason = "Uniform polylogarithmic scalar and elementary joint prime-power banks yielding ln 2 deadline N (log N)^4 (log log N)^20, standalone native slots, and BC-13/BC-24 floor (BA-129)"

[[entry]]
id = "GF-270"
category = "representation_synthesis"
reason = "Disproof of R_G >= M_G (G_91, G_171, G_715, cubic family), two-term classification, sharp mu = Omega = 2 polylog synthesis, universal Omega <= 2 squared-log floor (BA-130), and trade-offs"

[[entry]]
id = "GF-271"
category = "representation_synthesis"
reason = "Selective Z[1/S] partitions: polylog Stoneham isolation, unconditional Z[1/6] rescue of Li_3(2/3) and Li_4(3/4), and four scoped template-match obstructions (BA-131)"

[[entry]]
id = "GF-272"
category = "representation_synthesis"
reason = "Universal multi-clock quadratic q-series algebraic word-frequency algorithm, dense degree-2^r spectrum, fixed theta exclusions (BA-134), dilated minima 255/527, and Euler operator decision"

[[entry]]
id = "GF-273"
category = "target_constant"
reason = "Critical squarefree Lambert D^+(E*(2); 2) <= 0.994447110, width-22,000 carry recovery, collision-entropy equality, and ordinary E(4)/E(8)/E(16) high-plateau stationary exclusion"

[[entry]]
id = "GF-274"
category = "target_constant"
reason = "Signed Lambert virtual-band mark clamping for E_+(2^15)/E_+*(2^14), 450x stronger coupled octal recoding beyond BA-118, fixed-stretch Fourier criterion, and multi-block pricing floor (BA-132)"

[[entry]]
id = "GF-275"
category = "representation_synthesis"
reason = "Correlated ray-tuple matroid ranks, mixed-order 4-tuple dimension (2+1/28, 2+5/32), 4-ray positive resets, super-log growing-head diagonal Haar mass, and n^{o(1)} normal counterexample"

[[entry]]
id = "GF-276"
category = "target_constant"
reason = "Classical per-digit costs (BC-23, BC-26, e-Pade, BBP, BC-42/44), Stoneham degree 130 / 4*178481^r and 15-order alpha(2,3)alpha(2,5) slack cut, 1/alpha(2,3) moments, cubic gate, and cap-M laws"

[[entry]]
id = "GF-277"
category = "representation_synthesis"
reason = "All-modulus density classification of Stern partial sums H(n) mod d (uniform iff gcd(d, 6) = 1, H(n) != 3 mod 4) and single- and multi-clock polynomial-gap Stern digit/discrepancy laws"

[[entry]]
id = "GF-278"
category = "representation_synthesis"
reason = "Kempner-Mahler quotient polygon theorem, zero-avoidance dichotomy, quadratic-reciprocity barrier (BA-133), K_2/57 separation, ternary order 1,000, and two-clock arbitrary binary orders"

[[entry]]
id = "GF-279"
category = "transfer_tool"
reason = "Finite-Depth Extremal-Endpoint Principle yielding exact base-b discrepancies of Thue-Morse, three-regime Y_b (D_inf(Y_2; 2) = Y_2), Rudin-Shapiro, Paperfolding, and rational Fibonacci 1 - 1/b"

[[entry]]
id = "GF-280"
category = "limitation"
reason = "Fermat-order rational-scaling dichotomy for Y_b/d and tau_b/d, exact mixed-denominator factorization, universal limit existence, and full-span [0, 1] zero-dimension limitation (BA-135)"

[[entry]]
id = "GF-281"
category = "representation_synthesis"
reason = "Phase 42 exact zero-float representation-synthesis toolbox extension adding eight CLI actions (24 to 32) and regression tests"
```

### 5.4 Wave IV Blueprint for `notes/phase38/representation-graph.json`

Existing counts: `383` nodes (ending with `BA-125`), `486` edges (ending with `E-0486`). Wave IV should add **15 new nodes** (`383 → 398`: `10` new barrier nodes `BA-126`–`BA-135` + `5` new structural nodes) and **18 new edges** (`E-0487`–`E-0504`: `10` obstruction edges for `BA-126`–`BA-135` + `8` reduction/comparison/transfer edges):

```json
{
  "new_structural_nodes": [
    {
      "id": "TRANS-P42-POLYLOG-BANK",
      "kind": "transformation",
      "label": "Uniform polylogarithmic scalar (L^4 l^20) and elementary joint prime-power (L^{4S+5} l^2) subset-sum banks",
      "registry_ids": ["GF-269", "GF-270", "GF-271"],
      "expansion_ids": ["EA-01", "EA-03"],
      "benchmarks": ["BC-09", "BC-10", "BC-11", "BC-24", "BC-25", "BF-23", "BF-24"]
    },
    {
      "id": "TRANS-P42-RAY-SUPERLOG",
      "kind": "transfer_theorem",
      "label": "Super-logarithmic full-head logarithm-ray uniformity (A(0, S) = 0, S <= c_b log N log log N / log log log N) and diagonal Haar mass",
      "registry_ids": ["GF-267", "GF-275"],
      "expansion_ids": ["EA-01"],
      "benchmarks": ["BC-09", "BF-05", "BF-23"]
    },
    {
      "id": "TPL-P42-MULTICLOCK-Q",
      "kind": "classification_template",
      "label": "Multi-clock quadratic q-series algebraic word-frequency law in Q(sqrt(A_i/A_j)) and Stern / Kempner-Mahler quotient templates",
      "registry_ids": ["GF-272", "GF-277", "GF-278"],
      "expansion_ids": ["EA-21", "EA-24"],
      "benchmarks": ["BC-45", "BF-09", "BF-11", "BF-21"]
    },
    {
      "id": "TPL-P42-EXTREMAL-ENDPOINT",
      "kind": "transfer_theorem",
      "label": "Finite-Depth Extremal-Endpoint Principle and Fermat-order commutator/mixed-denominator scaling dichotomy for automatic/morphic constants",
      "registry_ids": ["GF-279", "GF-280"],
      "expansion_ids": ["EA-25"],
      "benchmarks": ["BF-27"]
    },
    {
      "id": "TPL-P42-BC24-LEGENDRE",
      "kind": "transformation",
      "label": "Symmetric shifted-Legendre Laplace forms for BC-24 (W_post > 1.136 log_2 q_n, unconditional base-b run/transition/complexity laws)",
      "registry_ids": ["GF-268"],
      "expansion_ids": [],
      "benchmarks": ["BC-24"]
    }
  ],
  "new_barrier_nodes": [
    "BA-126", "BA-127", "BA-128", "BA-129", "BA-130",
    "BA-131", "BA-132", "BA-133", "BA-134", "BA-135"
  ],
  "new_edges_summary": [
    {"id": "E-0487", "source": "K-LN2", "target": "TRANS-P42-POLYLOG-BANK", "edge_type": "asymptotic_comparison", "property": "denominator_rate", "source_ids": ["GF-269", "GF-270"], "status": "established", "evidence_level": "Paper proof"},
    {"id": "E-0488", "source": "K-LN2", "target": "TRANS-P42-RAY-SUPERLOG", "edge_type": "asymptotic_comparison", "property": "discrepancy_lt1", "source_ids": ["GF-267", "GF-275"], "status": "route_gap", "evidence_level": "Open", "missing_hypotheses": ["Save global period T(S) across residue classes mod C to reach S = N - o(N)"]},
    {"id": "E-0489", "source": "EA-01", "target": "K-LN2", "edge_type": "asymptotic_comparison", "property": "denominator_rate", "source_ids": ["GF-264", "GF-265"], "status": "established", "evidence_level": "Paper proof"},
    {"id": "E-0490", "source": "EA-25", "target": "TPL-P42-EXTREMAL-ENDPOINT", "edge_type": "sufficient_implication", "property": "discrepancy_lt1", "source_ids": ["GF-279", "GF-280"], "status": "established", "evidence_level": "Paper proof"},
    {"id": "E-0491", "source": "EA-24", "target": "TPL-P42-MULTICLOCK-Q", "edge_type": "sufficient_implication", "property": "word_frequency", "source_ids": ["GF-278"], "status": "established", "evidence_level": "Paper proof"},
    {"id": "E-0492", "source": "EA-21", "target": "TPL-P42-MULTICLOCK-Q", "edge_type": "sufficient_implication", "property": "word_frequency", "source_ids": ["GF-272"], "status": "established", "evidence_level": "Paper proof"},
    {"id": "E-0493", "source": "K-EP8", "target": "EA-15", "edge_type": "asymptotic_comparison", "property": "simple_nonnormality", "source_ids": ["GF-274"], "status": "route_gap", "evidence_level": "Open", "missing_hypotheses": ["Raise coupled source-disjoint octal saving from 9.1243e-26 past 0.118194622"]},
    {"id": "E-0494", "source": "K-E4", "target": "EA-15", "edge_type": "asymptotic_comparison", "property": "discrepancy_lt1", "source_ids": ["GF-273"], "status": "established", "evidence_level": "Paper proof"},
    {"id": "E-0495", "source": "BA-126", "target": "EA-01", "edge_type": "obstruction", "property": "denominator_rate", "source_ids": ["GF-264", "GF-265", "BA-126"], "status": "blocked", "evidence_level": "Kernel-verified"},
    {"id": "E-0496", "source": "BA-127", "target": "K-LN2", "edge_type": "obstruction", "property": "any", "source_ids": ["GF-266", "BA-127"], "status": "blocked", "evidence_level": "Lean-supported paper proof"},
    {"id": "E-0497", "source": "BA-128", "target": "TRANS-P42-RAY-SUPERLOG", "edge_type": "obstruction", "property": "normality", "source_ids": ["GF-267", "BA-128"], "status": "blocked", "evidence_level": "Paper proof"},
    {"id": "E-0498", "source": "BA-129", "target": "EA-03", "edge_type": "obstruction", "property": "denominator_rate", "source_ids": ["GF-269", "BA-129"], "status": "blocked", "evidence_level": "Paper proof"},
    {"id": "E-0499", "source": "BA-130", "target": "TRANS-P42-POLYLOG-BANK", "edge_type": "obstruction", "property": "denominator_rate", "source_ids": ["GF-270", "BA-130"], "status": "blocked", "evidence_level": "Paper proof"},
    {"id": "E-0500", "source": "BA-131", "target": "K-LN2", "edge_type": "obstruction", "property": "any", "source_ids": ["GF-270", "GF-271", "BA-131"], "status": "blocked", "evidence_level": "Paper proof"},
    {"id": "E-0501", "source": "BA-132", "target": "K-EP8", "edge_type": "obstruction", "property": "simple_nonnormality", "source_ids": ["GF-274", "BA-132"], "status": "blocked", "evidence_level": "Lean-supported paper proof"},
    {"id": "E-0502", "source": "BA-133", "target": "EA-24", "edge_type": "obstruction", "property": "word_frequency", "source_ids": ["GF-278", "BA-133"], "status": "blocked", "evidence_level": "Lean-supported paper proof"},
    {"id": "E-0503", "source": "BA-134", "target": "EA-21", "edge_type": "obstruction", "property": "word_frequency", "source_ids": ["GF-272", "BA-134"], "status": "blocked", "evidence_level": "Lean-supported paper proof"},
    {"id": "E-0504", "source": "BA-135", "target": "EA-25", "edge_type": "obstruction", "property": "any", "source_ids": ["GF-280", "BA-135"], "status": "blocked", "evidence_level": "Paper proof"}
  ]
}
```

---

## §6 Mechanical Validation Receipt

Executed against `HEAD` (`8ca98e2`) without modifying any file outside `notes/phase42/w2-synthesis-literature-registry-gemini.md`:

- **§4 Stage 0 Drop-In Diffs (5 patches: `BA-122`, `GF-245`, `GF-250`, `GF-256`, `EA-25`):** All 5 pass `git apply --check -` cleanly (exit code `0`, zero fuzz/offset) and all 3 patched target files (`docs/atlas/barriers.toml`, `docs/registry/GF.toml`, `docs/atlas/expansions.toml`) parse cleanly with `tomllib.loads(...)`.
- **§5.1 Draft Registry (`GF-264`–`GF-281`, 18 entries):** Valid `tomllib` parse; simulated `scripts/portal.py` `check_registry` reports **0 errors, 0 warnings**; all **65/65** public theorems of `NormalityChecker/ArithmeticOptimization.lean` match verbatim (0 missing, 0 duplicates, 65/65 present in `NormalityChecker/Audit.lean`); all referenced `proof`/`computation` paths exist on disk; all `related`/`supersedes` IDs resolve; zero discouraged TeX macros.
- **§5.2 Draft Barriers (`BA-126`–`BA-135`, 10 entries):** Valid `tomllib` parse; simulated `scripts/phase29_constraint_synthesis.py` `validate_barrier_atlas` over all `135` records (`125 + 10`) reports **0 errors** (exact 14-field schema, unique names, valid categories/evidence levels, all `registry_ids`/`expansion_ids`/`benchmarks`/`sources` verified).
- **§5.3 Coverage Manifest (`+18` entries, `443 → 461`):** Valid `tomllib` parse with strict `parse_float` rejection (`0` floats); category counts verified (`124 + 86 + 64 + 67 + 116 + 4 = 461`).
- **§5.4 Representation Graph Blueprint (`+15` nodes, `+18` edges `E-0487`–`E-0504`):** Valid `json.loads(...)`; all referenced existing node IDs, new node kinds, edge types, statuses, evidence levels, and properties match `notes/phase38/representation-graph.json` (**0 errors**).
- **Repository Baseline `python scripts/portal.py check`:** Reports only the **pre-existing** Wave II figure-staleness error (`error: figures: stale or missing: assets\figures\data\proof-dependency-map.json` from commit `5cca79f` adding `ArithmeticOptimization.lean` prior to Wave IV's `scripts/figures/build.py` refresh); zero new errors introduced.
- **Reminder:** **Cross-provider AI review is not independent human peer review**, and Wave III (`w3-cross-track-exploitation-astra.md`) + Wave II Lean/Utility are currently undergoing parallel `R7-Wave23-Gemini` review.
