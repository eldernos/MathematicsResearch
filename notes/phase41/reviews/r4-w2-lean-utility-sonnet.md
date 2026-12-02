# Phase 41 R4-Sonnet: independent review of W2-Lean-Sol and W2-Utility-Sol

- **Reviewer:** Claude Sonnet 5.5 (review sub-agent relayed by T3 Code thread `7d172587-0e3d-4eb1-9835-51fa541188ff`).
- **Reviewed commit:** `de87484e460853691678e5454508d370ba43ec96` (branch `research/phase-41-arithmetic-synthesis`); review branch `t3/phase41-r4-w2-lean-utility-review`.
- **Scope of edits:** this file only. No reviewed file was modified.
- **Reviewed deliverables:**
  - `W2-Lean-Sol`: [`NormalityChecker/ArithmeticSynthesis.lean`](../../../NormalityChecker/ArithmeticSynthesis.lean), [`NormalityChecker.lean`](../../../NormalityChecker.lean), [`Audit.lean`](../../../Audit.lean), [`w2-lean-sol.md`](../w2-lean-sol.md).
  - `W2-Utility-Sol`: [`scripts/representation_synthesis.py`](../../../scripts/representation_synthesis.py), [`scripts/research_tools.py`](../../../scripts/research_tools.py), [`scripts/test_representation_synthesis.py`](../../../scripts/test_representation_synthesis.py), [`w2-utility-sol.md`](../w2-utility-sol.md).

> **Disclaimer.** This is a cross-provider AI review. It is **not** independent human peer review. It does not change any evidence label, benchmark status or registry entry, and it must not be cited as human refereeing. Every number below that comes from a digit experiment is a finite measurement, not an asymptotic statement.

## 0. Verdicts

| Deliverable | Verdict | Critical | Moderate | Minor |
|---|---|---|---|---|
| `W2-Lean-Sol` | **accept** (wording repairs optional; see M-2 for the shared index refresh) | 0 | 0 | 5 (m-1 … m-5) |
| `W2-Utility-Sol` | **accept with repairs** | 0 | 1 (M-1) | 7 (m-6 … m-12) |
| Cross-cutting (repo hygiene) | repair before `scripts/verify.sh` | 0 | 1 (M-2) | 0 |

There is no Critical finding. Every kernel statement I re-read is non-vacuous and says what its docstring and the note say. No theorem silently weakens a quantifier, and every bridge between a finite table and an infinite series is named as a paper step in the note. The utility solvers reproduced exactly against my own independent brute force and against real digit expansions. The Moderate findings are one soundness gap in the zero-float audit helper (M-1) and one stale generated index that makes `scripts/verify.sh` fail on this commit (M-2).

## 1. Replays

### 1.1 Lean, on Hail

Fresh scratch directory `/tmp/phase41-r4-sonnet`, created from `git archive` of the reviewed commit, with `.lake` copied from `~/phase38-full-gate` using `cp -rL`. `~/phase38-full-gate` was only read. The scratch directory has been deleted. Toolchain `leanprover/lean4:v4.36.0`.

| Check | Result |
|---|---|
| `lake build` | exit 0, "Build completed successfully (8868 jobs)". `NormalityChecker.ArithmeticSynthesis` compiled in this run (8.0 s). Zero Lean warnings and zero errors. The only `warning:` line is Lake's `batteries: repository has local changes`. It is caused by my copied package cache, not by the reviewed code. |
| `lake env lean Audit.lean` | exit 0. "Auditing 3525 public declarations." No `sorryAx`. No error. |
| Coverage (my own script over `Audit.lean` and the log) | 60 public theorems, 32 public `def`s, 92 declarations in the source. `Audit.lean` has 106 `#print axioms` entries for this module. These are the 92 plus 14 `*.eq_1` lemmas. Every public declaration is listed. The log has 106 matching `ArithmeticSynthesis` axiom blocks. Every block is a subset of `{propext, Classical.choice, Quot.sound}`. |
| `lake env leanchecker NormalityChecker.ArithmeticSynthesis` | exit 0 |
| Root replay as in `scripts/verify.sh` (`import LeanChecker`, ``#eval replayFromImports `NormalityChecker``, via `lake env lean --stdin`) | exit 0 |
| Note ↔ source (my script) | All 60 theorem names are named in `w2-lean-sol.md`, and every backticked name in the note exists. The 20 private declarations (19 lemmas and `factorialCofactor`) match the note's "Private proof lemmas" list. |
| `decide +kernel` | Used only on closed rational and finite computations. The axiom closure shows neither `Lean.ofReduceBool` nor `native_decide`. |

I did not run the aggregate CLI prefix replay `lake env leanchecker NormalityChecker`. The note says it exits 1 with empty output. I started it, saw no output for several minutes and stopped it. I therefore neither confirm nor refute that sentence. The repository's own root-only replay exits 0.

### 1.2 Python

| Check | Result |
|---|---|
| `python -B -m unittest discover -s scripts -p "test_*.py"`, local (Python 3.13.13, Windows) | 380 tests, OK, 39 s |
| Same, on Hail (Python 3.14.4) | 380 tests, OK, 18.5 s |
| `test_representation_synthesis.py` alone | 120 tests, OK. The note's "87 → 120" is correct: 87 test methods at `de87484~2`, 120 now. |
| `python -B scripts/representation_synthesis.py --audit` | `verified`, 24 actions, 7 library helpers |
| `python -B scripts/portal.py check` | "Portal verified: 424 registered results, 300 Markdown files …" |
| `git status` before commit | clean |

### 1.3 CLI smoke tests

All six new actions were run by my own input files through both `python -B scripts/representation_synthesis.py ACTION FILE` and `python -B scripts/research_tools.py synthesis ACTION FILE`. Exit codes were 0 and the two outputs were byte-identical in every case:

- `structured-reservoir`: `solve` (`b=6,u=4,N=8`), `verify`, `bank` and `factorial`.
- `signed-matching`: `matching`, `flow` (base 4).
- `packed-residue-audit`: `windows`, `ba107`, `ray`.
- `cellwise-annihilator`: `p=3`, rays 1 and 2.
- `qseries-automaton`: the `phi` example from the note.
- `cross-app-sweep`: `ids` subset.

I also fed 24 malformed or edge inputs (floats, duplicate JSON keys, unknown fields, composite `p`, zero denominator, non-power-of-two radix, repeated ids, empty arrays, negative arrivals, budgets exceeded). Every one produced a one-line `parser.error` or `incomplete_search`. There was no traceback.

### 1.4 Independent AST audit

This was my own `ast.walk` script, not `audit_zero_float`. It flagged `ast.Constant` of float or complex type, `BinOp` or `AugAssign` with `Div`, inexact calls (`float`, `complex`, `round`, `sqrt`, `log*`, `exp`, `Decimal`, …), dynamic access, and every `pow(...)` and `**` use.

| File | Float or complex literals | `/` | Inexact calls | Other |
|---|---|---|---|---|
| `representation_synthesis.py` | 0 | 0 | 0 | All 20 `pow(...)` calls are three-argument modular (exact). No `**` has a non-literal exponent in the new section from `twisted_bank` (line 2986) onward. The non-literal exponents all sit in the legacy section, under `checked_powers=True`. |
| `research_tools.py` | 0 | **4** | **1** (`log2`) | Lines 69–73 (`shannon_entropy_bits_approx`) divide `int/int` and call `log2`. Line 378 is `c_hi / stretch`, which is `Fraction/int` and exact. Both lines are legacy, from commits `d4d98fd` and `534727f`, not from this change set. See m-8. |
| `test_representation_synthesis.py` | 2 (lines 1211 and 1495) | 6 | 0 beyond modular `pow` | The two literals are intentional `0.5` inputs to rejection tests. The `/` operators are `Path / "x.json"` joins (lines 429, 704, 1176, 1192, 1534) and one `Fraction / 2` (line 225). The `exec`/`compile`/`vars` at line 1126 belong to the instrumentation test that rewrites ASTs. |

So the zero-float claim holds for `representation_synthesis.py` and for the seven `research_tools.py` helper functions that `--audit` actually audits. It does not hold for `research_tools.py` as a whole file.

## 2. W2-Lean-Sol: mathematical and kernel audit

I read all 1314 lines. For each theorem I checked that the hypotheses are satisfiable and that the conclusion is the claim in the docstring and the note. Where a finite table was concerned I recomputed the table's meaning from scratch.

### 2.1 Statements re-derived by hand

- **Denominators and groups** (lines 39–157). `denominator_depth_add_integral`, `unfinished_odd_denominator`, `regrouping_conserves_odd_denominator`, `group_binary_depth_le` and `group_binary_depth_eq_of_unique` are the exact p-adic statements. Hypotheses allow the empty collection. The only side condition is that each completed group has a denominator that is a power of 2, as in the paper.
- **Fermat self-similarity** (line 78). It requires `p ≠ 2`, `¬ p ∣ m` and `Fact p.Prime`. The conclusion has three conjuncts: integrality of both atoms and equality of residues. Nothing is trivial. `e = 0` is the only degenerate instance.
- **Factorial tests** (lines 202–259). The top-gap, penultimate and consecutive-support lemmas check against the cofactor argument. For a penultimate prime `p ∣ t` with top `t+1`, the cleared sum reduces to `1 + b(t+1) ≡ 1 + b (mod p)`, so `p ∣ b + 1`. The hypotheses `hgroup : … ∈ pIntegral p` (or `∃ e, den ∣ b^e`) are real. The theorems do not contain the global Størmer step, and the note correctly says so.
- **Residue ceilings** (lines 267–291). `word_count_le_states` is a clean surjectivity argument. `oriented_residue_word_ceiling` is stated for `Fin (d+1)` with uniform `1/b^k` mass and `0 < b`.
- **Theta tables** (lines 345–376). Recomputed: sites `2^i mod 5 = 1,2,4,3`. `gridWord 4 5` puts them in bins 0,1,3,2, which is one per bin. `gridWord 8 5` gives bins 1,3,6,4, so the triple counts are `(0,1,0,1,1,0,1,0)`. `thetaIntervalScore` uses ℕ truncated subtraction, which is sound: if `5·closed < 4L` and `4L < 5·opened` held together, then `opened > closed`, which is impossible because the open interval's sites are a subset of the closed interval's. The score is `20·(μ(I) − |I|)` and its maximum 8 gives 8/20 = 2/5. The same argument covers `jointRectangleScore` (scale `9·96`, maximum 486/864 = 9/16), and I checked that `jointGridWeight` divides only multiples of 3 because of `triangular_pentagonal_heads`.
- **Euler table** (lines 378–424). `eulerExponent` generates the generalized pentagonal numbers 1, 2, 5, 7, 12, 15, …. The sign weights are `+1` for even `n` and `16 ≡ −1` for odd `n`. Weights `1,2` per row give 34·3 = 102. The 18-entry weight list sums to 51+51 = 102, with the two orientations of residue 0 each carrying 5. The binary clock has order 8 modulo 17, so 8·102 = 816 and 4·204 = 816. `euler_seventeen_parameters` is proved for all `j ≡ 10 (16)` and `k ≡ 0 (8)`, including `t = 0`.
- **Ray cells** (lines 501–545). Recomputed `cellPole` by hand: cell 2 gives `(−1, 1/2)`, kernel `ℤ(1,2)`. Cells 3–5 give `(−1/3, 1/2)`, kernel `ℤ(3,2)`. The triple gives 2/35 below 60, 1/42 on [60,84) and 0 on [84,105). The independent Python `cellwise-annihilator` reproduces exactly these three kernels and cell lists.
- **Ray digit identity** (lines 569–800). The chain is: the packet `(2^{3^j}+1)/3^j` is integral, so `cell_two_integral_prefix` holds. The prefix numerator is a unit at 3, so `⌊x⌋ < x`. The tail bound `δ < 3^{-k}` then gives the grid guard, and the complementary adjacent bits follow. The statement is about the full tsums (`ternaryRay`) with hypotheses `k > 0` and `2·3^k < n ≤ 3^{k+1}`. These are satisfiable, and the note states the range correctly.
- **Single-run theory** (lines 840–923). `single_run_mass_extrema` holds for every real `t ∈ [S, pS]`. I rechecked the three cases `t ≤ a`, `a < t ≤ c` and `t > c`. `single_run_dimension_theta` is an exact algebraic identity, and I confirmed it numerically with the three evaluations `(1/2,3/4)`, `(1/4,1/2)` and `(7/10,7/8)`.
- **Logarithm bands** (lines 927–1163). `twelve_node_prime_band_cancellation` is the claimed odd-prime statement, and `n = 0` is vacuous, as it should be. The first-moment sum equals 0 for the seven cutoff-24 nodes. The second sum includes only cutoff-12 nodes through `cutoff/12`, so the two cutoff-11 nodes drop out; this matches the note's "three cutoff-12 nodes". `shallow_longest_tie_nonzero` is a correct subset-sum certificate: the numerators over 128 are `732, 72, −360, 516`, and `Fin 4` subset sums never vanish. `twelve_node_zero_tie_depth_lower` correctly reduces a tie with `L ≥ 1/5` and depth·L < 8/5 to depths below 8.
- **Carries and flux** (lines 1165–1236). The decomposition and threshold hold for signed `V, X` and `M > 0`. `source_boundary_flux` is the standard summation by parts. Terminal flux is zero because every source lies in `[0, N]`.
- **Signed bounds** (lines 1244–1310). `source_disjoint_matching_bound` uses `credit : ℚ`, which has no sign restriction, so the "seven" certificate is an instance. `finite_euler_product_bound` is the standard bound and its hypotheses are exact.

### 2.2 Does the note separate kernel results from paper steps?

Yes. Every section of `w2-lean-sol.md` has a closing paragraph that lists the paper-level steps: the partition construction and Størmer, the identification of finite laws with the infinite series, the Haar slice law and GF-177, the asymptotic prime count and Taylor remainder, and the source-density estimates and nonnormality. I found no sentence that presents a finite table as an asymptotic limit. The note's counts (60 theorems, 32 definitions, 106 audited, 8,868 jobs, 3,525 swept declarations) all match my replay.

### 2.3 Independent check that the finite tables describe the real series

This is not a kernel statement, but it tests the bridge the note calls "paper". I extracted real binary digits of the q-series values from exact big-integer arithmetic (my own code, positions 3·10⁵ to 1.1·10⁶, which is finite evidence only):

- `φ(−1/16)/5`, 3-bit words: observed frequencies of words 1, 3, 4, 6 are 0.24984, 0.24984, 0.24984, 0.24984, and the other words occur with frequency 3·10⁻⁴ or less. That matches the Lean theta table, the Python word law, and the claimed discrepancy source.
- Euler with `d = 17`, derivative 10, dilation 8: maximum deviation from the Lean-proved pair, triple and word laws is 1.8·10⁻³ (2-bit) and 3.2·10⁻³ (3-bit).
- A 40-case random battery over all seven families, `d ∈ {1,3,5,7,9,15}`, dilation 1–3, both signs of `q`: no deviation above 0.02.
- Joint laws: `false-triangular` with `false-pentagonal-u` at `d = 3` (the (2,3,1,2)/8 law behind `triangular_pentagonal_joint_pairs`), deviation 1.6·10⁻³. `false-triangular` with `false-pentagonal-v`, 0.9·10⁻³. `false-triangular` with `euler-cube` (common phase), 4.3·10⁻³. `φ` with `ψ` (common phase), 0.5·10⁻³.

These digit statistics are finite measurements. They support the modelling choices in the tables (heads, orientation of the zero residue, gap weights, clock) but they prove nothing about limits. They did not find a modelling error.

### 2.4 Findings

**m-1 (Minor). `twelve_node_normalized_rates` is pure numeral arithmetic.** Lines 1156–1161 state `12/120 = 1/10`, `192/120 − 1 = 3/5`, `12/120 < 3/20`, `192/120 − 1 < 5/8`, proved by `norm_num`. The numbers 12, 120, 192, 3/20 and 5/8 are not tied to `logDepth`, `logCutoff`, `logWeight` or to the Phase 40 thresholds; the link to `twelve_node_schedule_certificate` (line 1148) is by hand. The note's last paragraph of the log section does say that the identification with the rate and shifted-depth limsup is a paper step, so nothing is overstated. The risk is that the theorem name reads as a certified rate.
Repair (either): (a) rename to `twelve_node_normalized_rate_arithmetic`, or (b) add one sentence in the docstring saying "numeral arithmetic only; 12, 120 and 192 are the band ratio, precision slope and `twelve_node_schedule_certificate` maximum".

**m-2 (Minor). `divisor_difference_binary_bound` hard-codes the two ingredients.** Lines 1301–1310. The constants `9/4` and `7/50` (odd-mark majorant and the one-third support density) are not Lean objects, and the theorem does not compose with `finite_euler_product_bound` (line 1279) or `divisor_difference_local_product` (line 1265). The statement itself is true (200/137 ÷ (3k) = 200/(411k), and 400 < 411), and the note says the source-density estimates are paper arguments.
Repair: in the note's "Packed residues and signed algebra" section, say that 9/4 and 7/50 are inputs from the paper and that Lean checks only the arithmetic and the three standalone lemmas.

**m-3 (Minor). Note wording for `pure_residue_word_ceiling`.** `w2-lean-sol.md:17` says it "bounds the number of such words by *d*". The theorem (lines 280–283) assumes all `b^k` words have positive mass and concludes `b^k ≤ d`. The general count (number of positive-mass words ≤ number of states) is not stated.
Repair: change the note to "if all `b^k` length-`k` words have positive mass, `b^k ≤ d`", or add the one-line lemma `(univ.filter fun w => 0 < mass w).card ≤ Fintype.card σ`.

**m-4 (Minor). Unbounded heartbeats.** Five `set_option maxHeartbeats 0 in` (lines 396, 407, 413, 420, 941) together with `maxRecDepth 4096` cover the four Euler `decide` theorems and `twelve_node_dyadic_product`. The build is fast today (the whole module took 8 s), but an unlimited budget hides a future regression as a hang, not as an error.
Repair: replace `0` with a finite budget such as `400000`, or add a comment giving the measured heartbeats.

**m-5 (Minor). Row-count wording.** The note says `euler_seventeen_head_weights` "replays 34 rows" (line 20). The code runs `List.range 68`, i.e. 68 exponents, which are 34 pentagonal indices `n` with two exponents each (the total weight 102 = 34·3 confirms it). Say "34 pentagonal indices (68 exponents)".

No finding concerns a false theorem, a vacuous hypothesis, a tautology, an unproved bridge or an axiom outside the standard three.

## 3. W2-Utility-Sol: algorithmic and mathematical audit

All independent checks below use my own code. Reviewed functions were called only as the object under test.

### 3.1 Independent cross-checks performed

| Component | Independent check | Result |
|---|---|---|
| Subset-sum bank (`twisted_bank`, `residue_subset`) | Brute-force subset sums for every prime `p ≤ 31`, every height `1 … p//2`, every multiplier (1,524 coverage counts), plus the witness property (distinct indices, in `[H,2H)`, correct residue) for `target = p−1`. | 0 mismatches |
| `structured-reservoir` (`solve`) | 231 cases over `b ∈ {2,3,4,5,6,7,8,9,10,12,16,30}`, `u ∈ {1,b/2,b−1}`, `N ∈ {1,2,3,5,8,13,20}`. My own code recomputed each group sum, source-disjointness, coverage of `1…N`, the b-radix-integrality of each group, the prefix, and the unfinished/completed identity with the b-coprime parts of denominators. | 231/231 verified, 0 `incomplete_search` |
| Larger runs | `N = 30, 64, 100, 256` base 2; `b = 6,u = 5,N = 60`. | valid, `M_N = 1536, 3328, 5184, 12800, 2496`; `b = 97` correctly returns `incomplete_search` (exponent budget) |
| `signed_mark_cost` / `costs` | Exhaustive enumeration of all signed-digit vectors for 400 random small cases; 3,000 random cases comparing the length cap `bit_length + period` with `bit_length + 40`. | 0 mismatches. The cap is adequate. |
| `signed-matching` optimum | Brute-force enumeration of all matchings (300 random instances of up to 8 sources, spans 0–3) against the flow optimum and separate cost. | 0 mismatches |
| `uniform_price_floor` | `scipy.optimize.linprog` on the same transportation problem for the two test price systems and 25 random systems (radix 2–16, period 1–6, potentials −2…3). | 27/27 equal; both test systems give 7/2 |
| `minimum_cost_flow` | `linprog` on 300 random DAGs with rational costs, comparing flow value and cost, and checking capacities and conservation. | 0 mismatches |
| `integer_kernel` | 600 random rational matrices: rank-nullity, `A·v = 0`, and saturation (Smith normal form of the basis has all invariants ±1). | 0 failures |
| `qseries_discrepancy` | Brute force over all intervals with closed, open and half-open ends: 300 random 1-D atomic laws, 60 random 2-D laws. | 0 mismatches |
| Cellwise cyclotomic cells | `p = 3`, rays 1 and 2: kernels (1,2), (3,2), (3,2), (3,2) in cells 2–5, joint dimension 1, mutual-information rate 1. Scalar sums `T₁+2T₂`, `3T₁+2T₂`, `T₂₀+T₂₈+T₃₅`: (1/2,3/4), (1/4,1/2), (7/10,7/8) with θ-ratio exactly 3. These agree with the Lean statements `pair_annihilator_*`, `*_dimensions`. | agree |
| `q-series automaton` vs. real digits | See §2.3. | agree to ≤ 4.3·10⁻³ |
| `packed-residue-audit` | Hand-derived `⌊(R+X)/2^w⌋ ≤ tX + max(0, 1−t(2^w−R))` for `t ≥ 2^{-w}` (two cases `X < D`, `X ≥ D` with `D = 2^w−R`). Dyadic-character criterion: with `ζ^{2^{s-1}} = −1` the sum vanishes iff `m_r = m_{r+2^{s-1}}` for all `r`, which is exactly `packed_characters`. `ray` mode: `τ = 1`, `lower = 3/5`, bound `(3·3/5 − 1)/(2·1) = 2/5`, as the test shows. | consistent |
| `ba107` constants | Compared `1339103/(10⁶k)`, periods (38,39), (21,22), (18,19) and shares 62/12/30 % with `w1-lambert-residues-sol.md:210`. | match |
| `cross-app-sweep` | Joined all hook IDs against the two TOMLs: 50 constants, 27 families, no unknown ID, no unknown mechanism, no duplicate `(id, mechanism)` hook. Compared hook statuses with the Stage 0 matrix rows. | see m-10 |

### 3.2 Positive and countermodel regression tests

The suite is strong. Positive cases carry independent recomputation (for example `test_positive_partition_and_independent_deadline_check` recomputes each group sum and confirms the rejected deadline `M_N − 1`, `test_uniform_subpower_bank_and_witnesses` recomputes the residue sums). Countermodels are present for every action: incomplete banks (`H=1`), late groups and missing indices, repeated sources, invalid or disconnected circulations, a failing capacity cap (`capacity_fraction = 1/2`), a rejected `eta_lower = 2/3`, the failed denominator bound `b^k > d+1` for `psi` with `d = 5`, rejection of unsupported series (`d = 8`, non-positive gap), the zero-footprint packet countermodel with growing 3-power denominators and the three scalar resonant runs. Tests also run all six direct CLI entry points and reject inexact JSON.

Missing coverage worth adding (m-12): no test asserts that every hook ID in `SWEEP_HOOKS` exists in the TOMLs (I verified it by hand), none exercises `signed-matching` matching mode with custom `p_plus`/`p_minus`, and none calls `structured-reservoir` `solve` with a prime-power radix such as `b = 8` together with an odd numerator where `lift` is not the smallest prime.

### 3.3 Honest-scope audit of `w2-utility-sol.md`

The note labels every result `Finite certificate`, `Paper proof` or `External input`, and says "Cross-model review is not independent human peer review." The statements in §§9.1–9.2 agree with the code: 24 actions, 120 tests, defaults (`span 2`, prices (1,2,4)/(6,12,3), `tilt = 2^{-w}`, `character_orders=[width]`, radix lift rule, stage-growth rule, 250,000 exponent budget, 75,000-jump q-series budget). The note says `ba107` concerns "the named witness classes" and that the general question stays open; the Wave I note agrees. The sweep is described as a structural inventory that does not use benchmark statuses; I confirmed that the code never reads a `status` field from the TOMLs.

### 3.4 Findings

**M-1 (Moderate). `audit_zero_float` accepts `Fraction(...) ** e` for any exponent, which can produce a float.** `scripts/research_tools.py:486-490`: `exact_base` is true whenever the base is a call to `Fraction`, and the exponent is then not examined. I checked with the helper itself: `Fraction(2) ** Fraction(1, 2)` and `def f(e): return Fraction(2) ** e` are both *accepted*, and the first evaluates to `1.4142135623730951`. No such expression exists in the audited code today. The only `Fraction(...) **` is line 1625 (`Fraction(2)**(-bits)`, an integer exponent, in the legacy region). The helper is nevertheless the mechanism behind the note's "zero-float" claim and behind `--audit`, so its false negative is a soundness gap in a stated safeguard.
Repair: in `audit_zero_float`, require the exponent test for every base, i.e. replace the condition by `if not (natural_literal or (checked_powers and not negative_literal)):` and drop `exact_base`. That stricter rule would reject `Fraction(2)**(-bits)` at `representation_synthesis.py:1625` (negative exponent), so rewrite it with integer shifts, `Fraction(1, 1 << bits) if bits >= 0 else Fraction(1 << -bits)`, in the same commit (`bits` can be negative there). Add a regression test in `test_representation_synthesis.py` that `audit_zero_float("from fractions import Fraction\nx = Fraction(2) ** Fraction(1, 2)", imports={"fractions": {"Fraction"}})` raises.

**m-6 (Minor). `factorial` mode returns the global verdict with a weaker finite scan than the Lean theorem.** `scripts/representation_synthesis.py:3095-3102`. (a) The mode always returns `status: "impossible"`, even when `smooth_top_candidates` is non-empty (`b=2, N=2, end=60` gives `[2, 3, 4, 9]`). The status is the Størmer-based all-index statement, not a property of the scanned interval, and the note says so in prose but the JSON does not. (b) The scan keeps `n` with `n(n−1)` `b(b+1)`-smooth. `factorial_consecutive_prime_support` (Lean lines 245–259) proves the sharper necessary condition: every prime factor of the top index divides `b`, and every prime factor of its predecessor divides `b(b+1)`. For `b=5, N=80, end=82` the scan returns `[81]`, but 81 = 3⁴ has no prime factor dividing 5, so the Lean-proved test already excludes it. The test suite asserts `[81]`.
Repair: add `"scope": "all indices (paper theorem); the interval scan is a necessary-condition filter"` to the result; use the sharper condition (top's primes divide `b`, predecessor's primes divide `b(b+1)`) and update the `[81]` expectation to `[]`.

**m-7 (Minor). `ba107` has one tautological assertion and a mislabelled evidence field.** `representation_synthesis.py:3348-3352`: `(low, mix) = divmod(rho*period − 1, 1)` makes `Fraction(low + 1 + mix, period) == rho` an identity, so the assertion cannot fail and the mean of the principal tile mixture is never checked against the mixture weights. The first-period shares are tabulated but not used. In addition the result carries `"evidence": "Paper proof"` although the status comes from a finite combinatorial check of two tile sets with hard-coded constants (the constants do match the Wave I note).
Repair: compute the mean of the actual mixture, `share·mean(tile₁) + (1−share)·mean(tile₂)` per variant, and compare it with `rho`; or delete the assertion. Report `evidence: "Finite certificate"` for the tile checks and `Paper proof` only for the theorem that excludes the named witnesses.

**m-8 (Minor). `research_tools.py` is not zero-float as a file.** Lines 69–73 (`shannon_entropy_bits_approx`: `count / starts * log2(count / starts)`) divide integers and call `log2`. Line 378 is exact. These lines are older than this change set and are labelled "approx", so no reviewed result depends on them. They do contradict a reading of the note's §9.2 sentence "The two modules share … routines. … New calculations use checked integer powers or modular powers" as "the zero-float policy covers the file".
Repair: say in §9.2 that the policy covers `representation_synthesis.py` and the seven helper functions that `--audit` lists, not the `digits` command; or move the float entropy out of the module; or compute it exactly as `qseries-automaton` does, as symbolic `[weight, ratio]` log terms.

**m-9 (Minor). `cross-app-sweep` result has no `evidence` field.** Every other new action reports `evidence`. The sweep's output keys are `benchmarks, counts, input, mechanisms, operation, schema, source, status`. The note says "Each action reports its source and the scope of its result". Under AGENTS.md the sweep is not a Kernel-verified, Paper-proof or Finite-certificate result; add `"evidence": "Open"` or an explicit `"scope": "curated structural inventory from the Stage 0 matrix; not a theorem"`.

**m-10 (Minor). The sweep marks the Euler-power families `applicable` although the same table blocks the members the solver cannot do.** `representation_synthesis.py:3867-3869` assigns `BF-08` and `BF-09` (powers of Euler's product and rational scalings) `applicable` under `qseries-automaton`, while `BC-29` (E₂²) and `BC-31` (E₂⁴) are `blocked`. The Stage 0 matrix row (`s0-captwo-crossapp-sonnet.md:239`) reads "● (E, E³); X (E², E⁴)", so the right status for the families is `restricted`, with the gate "only the exponents 1 and 3 have isolated quadratic jumps".
Repair: split `BF-08 BF-09` into a `restricted` hook with that gate.

**m-11 (Minor). Ambiguous `widths` contract in `qseries-automaton`.** The note (line 47) says `word_law` records "requested `widths`". The code requires exactly one width per series (`widths must be an array with 1 entries` for a one-series input, line 3796). A reader passing `[2,3]` to ask for two word lengths of one series gets an error. State "one width per series" in the note and add `"widths": [3]` to the second example.

**m-12 (Minor). Test coverage gaps.** See §3.2: add a hook-ID existence test for `SWEEP_HOOKS`; add a `signed-matching` matching-mode case with custom `p_plus`/`p_minus` against an independent brute force (I confirmed correctness for the default prices only, and for the price-floor path with random systems); add the M-1 regression test.

### 3.5 Observations that are not findings

- `qseries-automaton` handles the Jacobi `φ` constant by `initial = −multiplier` and a correction for derivative order 0 (line 3650). It is correct (verified against real digits for `φ`), but it is a hidden special case for one family name. A short comment would help the next reader.
- The orientation rule at the zero residue (approach from below gives site 1, from above gives site 0) and the gap weights (phase differences, including the cyclic seam) were all confirmed by the digit experiments of §2.3.
- Errors raised as `AssertionError` for internal identity failures surface through `main` as ordinary `parser.error` messages. That is adequate for a CLI.
- The `structured-reservoir` solver is self-verifying: `reservoir_certificate` recomputes sums, disjointness, coverage and the unfinished-denominator identity from the groups, so a solver bug could not produce a false `valid_finite_certificate`. I confirmed it by recomputing in my own code.

## 4. Cross-cutting finding

**M-2 (Moderate). The README theorem directory and `docs/data/declarations.json` were not refreshed after the Lean change.** AGENTS.md requires `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` after changing Lean statements. On Hail, from a scratch copy of this commit (README and manifest converted from CRLF to LF, because `git archive` on Windows had produced CRLF), `NORMALITY_UPDATE_THEOREM_INDEX=0 lake env lean scripts/readme_theorems.lean` fails with "README theorem links are stale". Running it with `=1` changed exactly three lines of the README and added exactly 60 manifest entries: the summary count 2779 → 2839 and one `ArithmeticSynthesis` module row. Nothing else changed and nothing was removed. So `scripts/verify.sh` (which runs the `=0` form) fails at that step on `de87484`. `portal.py check` still passes because it does not test the index. The README and the manifest contain no mention of `ArithmeticSynthesis` today.
Repair: after the last Lean edit run `lake build`, then `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean`, then `python3 scripts/portal.py build` and `python3 scripts/portal.py check`, and commit the regenerated `README.md`, `docs/data/declarations.json` and any derived pages. The note's verification receipt should mention this step.

## 5. What was not verified

- The paper proofs behind every sentence the notes label `Paper proof` or `Lean-supported paper proof` (the partition construction, the growth of the odd denominator, Størmer's global argument, the Haar slice law, GF-177, the Taylor asymptotics, the nonnormality of the signed series, the ray gap law behind `packed_ray`'s strict bound beyond its arithmetic). I re-derived small finite instances only.
- The full `scripts/verify.sh` pipeline (citation checks, site build, per-paper LaTeX) and the aggregate CLI `leanchecker NormalityChecker` prefix replay.
- No real-digit experiment tests joint laws for more than two series, `derivative > 10`, bases other than 2, or custom `quadratic` branches. The solver covers these cases but my digit experiments did not.
- No independent human has refereed any of this. This review is a cross-provider AI review.

## 6. Summary table

| ID | Deliverable | Severity | Location | One-line summary | Repair |
|---|---|---|---|---|---|
| M-1 | W2-Utility-Sol | Moderate | `research_tools.py:486-490` | `audit_zero_float` accepts `Fraction(…) ** <any>`; `Fraction(2)**Fraction(1,2)` is a float | Check the exponent for `exact_base` too; add a regression test |
| M-2 | Repo (both) | Moderate | README, `docs/data/declarations.json` | Theorem index stale by 60 declarations; `verify.sh` fails | Run the `=1` refresh and `portal.py build/check` |
| m-1 | W2-Lean-Sol | Minor | `ArithmeticSynthesis.lean:1156-1161` | `twelve_node_normalized_rates` is numeral arithmetic detached from the node tables | Rename or add a docstring caveat |
| m-2 | W2-Lean-Sol | Minor | `ArithmeticSynthesis.lean:1301-1310` | `9/4` and `7/50` are hard-coded inputs | State it in the note |
| m-3 | W2-Lean-Sol | Minor | `w2-lean-sol.md:17`; Lean 280–283 | "bounds the number of such words" vs. "all `b^k` words positive" | Fix wording or add the counting lemma |
| m-4 | W2-Lean-Sol | Minor | Lean lines 396, 407, 413, 420, 941 | `maxHeartbeats 0` | Use a finite budget |
| m-5 | W2-Lean-Sol | Minor | `w2-lean-sol.md:20` | "34 rows" are 34 indices and 68 exponents | Reword |
| m-6 | W2-Utility-Sol | Minor | `representation_synthesis.py:3095-3102` | `factorial` mode: constant `impossible` status; weaker filter than the Lean lemma (`[81]`) | Add scope field; use the sharper test |
| m-7 | W2-Utility-Sol | Minor | `representation_synthesis.py:3348-3352, 3382` | Tautological mean assertion in `ba107`; `Paper proof` label on a finite check | Verify the mixture mean; split labels |
| m-8 | W2-Utility-Sol | Minor | `research_tools.py:69-73` | Float entropy and `log2` remain in the file (legacy) | State the audit scope or move the function |
| m-9 | W2-Utility-Sol | Minor | `representation_synthesis.py:3902` | `cross-app-sweep` has no `evidence` field | Add `scope` or `evidence: Open` |
| m-10 | W2-Utility-Sol | Minor | `representation_synthesis.py:3867-3869` | BF-08/09 `applicable` vs. blocked E², E⁴ | Mark `restricted` |
| m-11 | W2-Utility-Sol | Minor | note line 47; code 3796 | `widths` is one entry per series | Clarify the note and examples |
| m-12 | W2-Utility-Sol | Minor | tests | Missing hook-ID, custom-price and M-1 regression tests | Add the three tests |

**Net assessment.** `W2-Lean-Sol` is accepted as submitted. The five minor items are wording and hygiene, and none affects a kernel statement. `W2-Utility-Sol` is accepted with repairs: the solvers are correct on everything I could test independently (exhaustive, LP, Smith-form and real-digit cross-checks all agree), and the one Moderate finding is in the audit helper, not in any computed result. The repository-level index refresh (M-2) should be done once the Lean and note edits are final.
