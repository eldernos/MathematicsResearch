# Independent Adversarial Cross-Provider Review: Phase 28 Track G

- **Target note:** [notes/phase28/applications-and-demonstrations.md](../applications-and-demonstrations.md)
- **Target script:** [scripts/phase28_applications_demo.py](../../../scripts/phase28_applications_demo.py)
- **Branch / worktree:** `research/phase-28-structural-exploitation`
- **Verdict:** **ACCEPT** (**0 Critical, 0 Major, 6 Minor**)

> **Evidence disclaimer:** Cross-model review is not independent human peer review. Finite computations in the audited script and in this review's independent cross-checks have finite scope and do not constitute asymptotic proof. Nothing in Track G or in this review changes the benchmark status of any constant in `BC-01`–`BC-50`.

---

## 1. Script Execution, Reproducibility, and Zero-Float Separation

Executed directly on Windows (no WSL, CPython standard library only):

1. `python -B scripts/phase28_applications_demo.py`:
   - **Exit code:** `0` (`stderr` empty).
   - **Wall time:** `8.20 s` (matching the note's captured `8.354 s`).
   - **Output:** `116` transcript lines (`14 [encl]`, `69 [bench]`, `33 [finite]`).
2. `python -B scripts/phase28_applications_demo.py --check-note`:
   - **Exit code:** `0`, wall time `8.48 s`.
   - Confirms exact line-by-line agreement across all `116` transcript lines on every deterministic field (stripping only trailing `ms=... peak_B=...`).
3. **Multi-run determinism check:** Two independent back-to-back executions produced byte-identical deterministic fields (`116/116` lines) and even identical `peak_B` allocation peaks on this Windows host. Every numerical value quoted in the prose of G1 (`0.0023352`, `0.0053292`, `0.0002441`, `0.0001664`), G2 (`0.918707`, `0.909647`, `0.989730`, `0.679029`, `0.024113`, `0.998749`, `0.008010`, `0.024699`, `0.003309`, `0.008584`, `0.021995`), and G3 (`89.205`–`148.218`, `837352`–`1274616`, `3.616`, `9676`, `3.623`, `9208`, `50.636`, `4.046`, `10.480`, `4.161`, `0.269`, `26.682`, `72.772`, `444372`, `13708`) matches the captured transcript verbatim.
4. **AST and runtime zero-float separation audit:**
   - Audited all `38` exact/enclosure helper functions and classes (`floor_scaled`, `common_floor`, `stoneham_intervals`, `stoneham_words`, `windows`, `stoneham_grid`, `star_numerator`, `integrals`, `indicator`, `quadrature_exact`, `certified_word`, `lambert_intervals`, `cubic_intervals`, `oscillating_mask`, `de_bruijn`, `reciprocal_seed_word`, `champernowne`, `corpus_word`, `signed_weight`, `carry_count`, `Work`, `geometric_cutoff`, `chebyshev_kernel`, `polynomial_power`, `kernel_integral`, `polynomial_constant`, `add_intervals`, `split_sum`, `arctan_or_atanh`, `bbp`, `classical_constant`, `p1_split`, `reciprocal_coefficients`, `horner_over_base`, `reciprocal_series`, `reciprocal_direct`, `grouped_direct`, `solve_constant`):
     - **`0`** `float` or `complex` literals;
     - **`0`** references to `float`, `complex`, or floating-point `math`/`cmath` functions (top-level `math` imports are strictly integer-only `lcm` and `prod`);
     - All `7` `ast.Div` (`/`) sites inside these functions (`lines 223, 494, 553, 650 [×2], 672, 674`) divide a `fractions.Fraction` by an `int` or `Fraction`, verified at runtime to return exact `(Fraction, Fraction, int)` triples across all `15` constant solvers and `quadrature_exact`.
   - Floating-point code is strictly quarantined inside `quadrature_bench` (`[bench]`), `chi_square_finite`/`gram_finite`/`corpus_finite` (`[finite]`), and wall-clock `ms` conversion in `measure` (which never enters enclosure arithmetic or assertions).

---

## 2. Section-by-Section Adversarial Audit (G1–G5)

### G1. Deterministic Quadrature on Radix Orbits (Koksma & Koksma–Hlawka)

- **1-D Koksma convention (lines 7–14):** Verified. For right-continuous $f : [0, 1] \to \mathbb{R}$ of bounded variation with signed Stieltjes measure $\nu_f$ on $(0, 1]$ satisfying $f(t) = f(1) - \int_{(0, 1]} \mathbf{1}_{[0, u)}(t)\, d\nu_f(u)$ on $[0, 1)$, integrating against $\mu_N - \lambda$ pairs exactly with the half-open anchored-interval discrepancy $D_N^* = \sup_{u \in [0, 1]} |\mu_N([0, u)) - u| \le D_N \le 2 D_N^*$, matching the repository convention (`shift` at $n = 0$) and handling right-continuous step functions $\mathbf{1}_{[0, u)}$ cleanly.
- **Scalar discrepancy rates (lines 16–22):** Cross-checked directly against `docs/registry/{ST,SY,GF}.toml` and source notes (`notes/phase14/quantitative-composites.md`, `notes/phase23/nonlinear-multivariate-and-denser-mu.md`, `notes/phase18/programming.md`).
  - `ST-28` power exponent $\delta_d = 1/[2(2^{d+1} - 2)]$, sharper degree-1/2/3 pairs $(\eta, \ell) = (1/2, 2), (1/6, 3/2), (1/14, 5/4)$, and the $c = 2$ quadratic valuation condition $v_2(2A + B) < v_2(2A) + v_2(b^2 - 1) - 1$ match verbatim.
  - `ST-18`, `SY-16` ($O(N^{-1/3})$ binary cubic), `SY-06` ($O(1/\sqrt{\log N})$), `SY-03` mixture control, `ST-32` mixed-prime upper limits, and `GF-33` scalar multivariate rate $O_P((\log\log N)^{-d/(d-1)})$ for $d \ge r + 1$ (explicitly clarifying it applies to the scalar polynomial value rather than joint boxes) are all stated accurately.
- **Joint box applicability & Koksma–Hlawka (lines 23–31):**
  - **No marginal-to-joint fallacy:** Explicitly warns that marginal normality/discrepancy never yields multidimensional quadrature bounds, giving the clean diagonal counterexample (two copies of a normal orbit miss $[0, 1/2) \times [1/2, 1)$ of volume $1/4$).
  - **Proved joint inputs:** `ST-05` (`StonehamJoint.lean`), `ST-11` (`PeriodicPolynomialNormal.lean#L170`), and `LS-09` (`LocalizedJoint.lean`) are genuinely kernel-verified joint box-distribution theorems; `ST-24`, `OP-14` (`notes/phase19/nonlinear.md`), and `OP-18` (`notes/phase19/joint-rate.md`, joint box discrepancy $O(N^{-1/(3s+1)} (\log(2N))^s)$) are verified paper / Lean-supported paper results. Correctly notes that `ST-28` does not give an effective multidimensional Stoneham rate without uniform control over character heights. (See **Minor 1** and **Minor 2** on ST-24 phrasing and the `LocalizedJoint.lean` line anchor.)
  - **Hardy–Krause variation $V_{\rm HK}(f)$:** Uses the upper-face convention summing Vitali variations over all $2^s - 1$ nonempty upper faces (setting omitted coordinates to $1$). For $f(t) = \prod_{i=1}^s t_i^2$, each nonempty face $u \subseteq \{1, \dots, s\}$ contributes $\int_{[0, 1]^{|u|}} \prod_{j \in u} (2 t_j)\, dt_u = 1$, giving $V_{\rm HK}(f) = 2^s - 1$ (`1` in 1-D, **`3`** in 2-D — **no missing boundary variation terms**). For the anchored half-open box indicator $\mathbf{1}_{[0, 1/3) \times [0, 2/5)}$, error is directly bounded by $D_N^*$ (equivalently $V_{\rm HK} = 1$, since both upper faces $t_1 = 1$ and $t_2 = 1$ vanish identically). The finite-grid squeezing proof that fixed-box convergence implies $D_N^* \to 0$ is sound.
- **Exact finite quadrature certificates (`quadrature_exact`, lines 56–112 of script):**
  - `stoneham_intervals` tail bound $0 < \sum_{j > J} 3^{-j} 2^{-3^j} < 2 \cdot 3^{-(J+1)} 2^{-3^{J+1}}$ is rigorous; monotonicity of $x \mapsto x^d$ on $[0, 1]$ and `common_floor` at $n + q - 1$ bits certify $r_k / 2^q \le \{2^k \alpha^d\} < (r_k + 1)/2^q$ for every $0 \le k < n$.
  - `star_numerator` implements the exact 1-D and 2-D half-open star-discrepancy sweep (handling multiplicities via sorted sweep and explicitly including the upper unit faces `scale` in both `x` and `y` loops; independently checked on `[(0, 0), (1, 1)]` at `scale = 2` giving $6 / 8 = 3/4$ and on duplicates).
  - Grid-to-true-point perturbation bounds are airtight: $+ s 2^{-q}$ for $D_N^*$ (from $\prod u_j - \prod \max(0, u_j - \varepsilon) \le s \varepsilon$), monotonicity lower bound + MVT Lipschitz upper bound $+ 2 s 2^{-q}$ (since $|\partial_j \prod t_i^2| \le 2$ on $[0, 1]^s$) for the smooth test, and exact non-straddling assertions `q * (value + 1) <= p * scale` in `indicator` certifying `step_error = 1/192` ($d = 1$) and `7/960` ($d = 2$) with zero rounding error.
- **Comparison honesty (`quadrature_bench`, lines 38–40 & script lines 115–193):**
  - `sobol_grid` correctly implements unscrambled 2-D Sobol with primitive polynomial $x + 1$ ($v_k = v_{k-1} \oplus (v_{k-1} \gg 1)$) and Antonov–Saleev Gray code (`bit = (i & -i).bit_length() - 1`), forming a $(0, m, 2)$-net at $N = 2^m$ whose first coordinate is a permutation of binary Halton.
  - The prose is scrupulously honest: reports Stoneham losing to Sobol and Halton by roughly an order of magnitude at $N = 2048$ (`0.0023352` / `0.0053292` vs Sobol `0.0002441` / `0.0001664`), cautions against overinterpreting the local $d = 1, N = 64$ step exception, notes that any timing advantage over the `Fraction`-based Halton code is implementation-specific, and states that the fixed-seed Monte Carlo control gives no variability estimate.

### G2. Nine-Category Ground-Truth Corpus and Diagnostic Failures

Every single one of the 9 categories (11 binary sequences) uses a mathematically certified witness matching its stated asymptotic classification:

| # | Category | Script witness(es) | Verified mathematical basis & code check |
|---|---|---|---|
| 1 | Fully normal | `Stoneham`, `Champernowne` | $\alpha(2, 3)$ kernel-verified (`ST-11`, rate `ST-28`); binary Champernowne normal by Copeland–Erdős (1946). Exact prefix certification checked. |
| 2 | Simply normal & nonnormal | `periodic`, `deBruijn-repeat` | $1/3 = (01)^\infty$ (`GF-23` context); `de_bruijn(8)` verified to produce a valid length-256 order-8 binary de Bruijn cycle (uniform through length 8, missing $\ge 256$ words of length 9). |
| 3 | Disjunctive & nonnormal | `E(8)` | Kernel-verified in base 2 by `LambertDisjunctivity.erdosBorweinPow_disjunctive_nonnormal 3 1` (`GF-57`; `erdosBorweinPow 3 = E(8)` confirmed at `DigitMassTransfer.lean:1756`). `lambert_intervals(3, -1)` tail bound $\le 2 B / (B^{M+1}(B - 1))$ verified. |
| 4 | Maximal limiting discrepancy ($K_2$) | `planted-K` | 416-bit prefix (`Random(2802).getrandbits(416)`) + $2^{-416}\sum_{k \ge 1} 2^{-2k^3}$. Zero carry into bit 416; `SY-02` order-0 schedule gives $D_N \to 1$; reindexing shifts interval masses by $\le 416/N \to 0$. |
| 5 | Strictly intermediate discrepancy | `Eplus(2^17)` | `GF-65` Theorem E5.2 proves $0 < D^- \le D^+ < 1$ with $1 - D^+ \ge 3.8 \times 10^{-5}$ ($D^- > 0$ also kernel-verified for $k \ge 3$ in `NafGeometricTransfer.lean`). `lambert_intervals(17, 1)` tail bound verified. |
| 6 | Oscillating discrepancy | `planted-osc` | Same 416-bit prefix + `SY-03` §B4 cubic schedule toggling active/retired at squared breakpoints $4, 16, 256, \dots$ (`oscillating_mask`, `cubic_intervals` recurrence and tail bound $2 \cdot 2^{-2(k+1)^3}$ verified). Gives $D^- = 0, D^+ = 1$. `BC-50` contrast accurately reflects `classical-constants.toml` ($D^- = 0$, upper bound on $D^+$, positive lower bound on $D^+$ open). |
| 7 | Prescribed reciprocal discrepancy | `GF45(1/2)` | Verified every explicit round-$j$ parameter bound in note line 56 against `GF-45` Theorem E1 (`notes/phase25/partitions-and-reciprocals.md`). Independent computation confirms `de_bruijn(5)` gives $v_0 = 73743071 / 4294967295 \approx 0.01717 < 2$, $u_0 = 1/v_0 \approx 58.242 < 128$, exact $D(v_0) \approx 0.06100 < 2 D^*(v_0) \approx 0.06143 < 1/2$, period $V_0 = 32$, $U_0 = 36871535$. All scale bounds ($t = 3(1/2-D)/32$, $1024\cdot 2^{-H} < \varepsilon/4$, $100(a+H+U+V+1) < \varepsilon p$, $l > \max(a', 2p+16)$, $100(a'+U'+V'+1) < 2^{-j} l$, $2^{-l}\operatorname{den}(v') < 1/j^2$) meet E1's cycle, prefix, and irrationality requirements, and the total change radius $\le 4\cdot 2^{-2048}$ strictly certifies all sampled prefixes ($N \le 1024$, $1055$ bits). |
| 8 | Persistent infinite-support singular law | `Mahler` | $Y_{2,2} = \prod_{j \ge 0}(1 - 2^{-2^j}) = \sum_{n \ge 0} (-1)^{t_n} 2^{-n} = \sum_{k \ge 2}(1 - t_k) 2^{-(k-1)}$. Independently cross-checked to 200 bits against exact rational partial products (`match = True`). Unique atomless infinite-support singular limit law matches `GF-32` and `GF-64` Theorem G2.2. |
| 9 | Positive uniform component | `mixture(2/5)` | `SY-03` §B3 balanced cubic schedule retiring at $\lfloor 2k/5 \rfloor - \lfloor 2(k-1)/5 \rfloor = 1$ (`2*k//5 != 2*(k-1)//5`). Matches worked example in `notes/phase18/programming.md#L139`; unique circle limit $(3/5)\lambda + (2/5)\delta_0$, $a_* = 3/5$, $D_N \to 2/5$ (`SY-03`, `GF-49`, `GF-64`). |

- **Diagnostic protocol & reproducibility (lines 60–67):**
  - Verified `windows(int(word, 2), 128, 32)` preserves leading zeros identically against direct bit-slicing `[int(word[i:i+32], 2) for i in range(128)]` on all 11 corpus members.
  - Verified `chi_square_finite` computes the exact regularized upper incomplete gamma function $Q((2^L - 1)/2, \chi^2/2)$ for odd degrees of freedom $\nu = 2^L - 1$ on disjoint aligned length-$L$ blocks (correctly omitting `NA` when expected cell count $< 5$).
  - Verified `gram_finite` computes $(\det G_{N, 4}(1))^{1/4}$ via Hermitian PSD Schur-complement elimination, `signed_weight` computes canonical NAF weight, and `carry_count` satisfies the asserted base-2 carry identity `(a + b).bit_count() + carries == a.bit_count() + b.bit_count()`.
  - False positives (`planted-K` and `planted-osc` sharing identical first 416 bits, passing all four chi-square tests at $N = 384$ with $p \in [0.679, 0.990]$, `Gram4=0.998749`, `D*grid=0.024113`; `periodic` passing $L = 1$ with $p = 1.000000$; `deBruijn-repeat` attaining maximal overlapping entropy up to order 4 while periodic) and false negatives (`Champernowne` failing at $N = 128$ with $p = 0.008010, 0.024699$ and $N = 1024$ with $p = 0.003309$; `Stoneham` `D*grid` rising from `0.008584` at $N = 384$ to `0.021995` at $N = 1024$) are reproduced verbatim and interpreted with strict epistemic discipline (never claiming a finite test proves or disproves normality). (See **Minor 3** on wording `"plotted frequencies"`.)

### G3. Certified Constant Computation

- **Mathematical rigor of all 15 routes across 4 families (`ln2`, `pi`, `1/Stoneham`, `C3,2`) up to 2,000 fractional bits:**
  - **Fixed kernels (`P1`, `P3d`, `P4sym`) and multipole Chebyshev kernels (`multipole`, `Machin-kernel`):**
    - Verified polynomial coefficients and norm bounds against `GF-60` (`notes/phase27/classical-expansion-discovery.md` §§1.2, 3.2): $P_1 = t(t-1)$ ($B=2, S=1/4$), $P_{3d} = t(t-1)(11t-6)$ ($B=32, S=123/200$), $P_{4,\mathrm{sym}} = t(t-1)(29t^2 - 29t + 6)$ ($B=128, S=5/16$).
    - Verified `chebyshev_kernel` signed greedy expansion ($|c_j| \le z$, zero remainder asserted, sign twist $(-1)^j$ for negative poles, exact $P(\text{pole}) = 2^k$ asserted, $\|P\|_\infty \le \sum |c_j|$).
    - Verified `polynomial_power` Kronecker substitution is mathematically overflow-free and exact: `bound_bits = sum(|a_i|).bit_length() * M` strictly bounds $\log_2(|c_k|)$ for every coefficient of $P^M$, and `width = 8 * ((bound_bits + 8) // 8) >= bound_bits + 1` ensures $|c_k| < \text{radix}/2$ strictly so balanced-radix recovery with final `assert carry == 0` is unique and carry-free.
    - Verified `kernel_integral` backward synthetic division (`slope in {-1, +1}`, exact remainder identity `assert scale - power[0] == constant * carry`), `lcm`-cleared monomial integration at stride `1` or `2`, and tail bound $(|\text{weight}|/\min(\text{constant}, \text{constant} + \text{slope}))(S/B)^M$.
  - **Classical and split baselines (`P1-split`, `atanh-fixed`, `atanh-split`, `Machin-fixed`, `Machin-split`, `BBP`):**
    - Verified `split_sum` recurrence (`P1-split` beta ratio $-i/[4(2i+1)]$ with initial term $3/4$ and tail $8^{-M}$; `atanh`/`Machin` ratio $\text{sign}\cdot(2i-1)/[a^2(2i+1)]$).
    - Verified Python floor division `numerator // denominator` in `arctan_or_atanh` and `bbp` rounds toward $-\infty$ for both positive and negative numerators, so `[Q(low, scale) - tail, Q(low + count, scale) + tail]` is a valid enclosure in every sign case.
    - Verified `BBP` tail bound $(128/15) 16^{-M}$ (conservative from $|4/(8k+1) - 2/(8k+4) - 1/(8k+5) - 1/(8k+6)| \le 8$).
  - **Reciprocal Stoneham (`reciprocal-coeff`, `reciprocal-direct`) and normalized reciprocal $C_{3,2}$ (`Lambert-coeff`, `grouped-direct`):**
    - Verified `reciprocal_coefficients` lacunary integer recurrence $d_j = (3^j - 1)/2$, coefficient $3^{d_j - j}$, and mod-3 congruence assertion $h_n \equiv (-1)^n \pmod 3$, matching `GF-61` §3 and `GF-58`.
    - Verified `Lambert-coeff` divisor convolution $3^r c_r = -\sum_{n \mid r, 3 \nmid r/n} 3^{r-n} h_n$, mod-3 assertion, base-12 Horner evaluation, and tail bound, matching `GF-61` §4. (See **Minor 4** on the conservative factor of $64\times$ / $4\times$ between the script's cutoff and line 76.)
    - Verified `reciprocal_direct` endpoint reversal $[1/\text{hi}, 1/\text{lo}]$ and `grouped_direct` monotonicity + outward scaling (`floor_scaled(left, bits)` and `-floor_scaled(-right, bits)`) + inner lacunary tail $2 \cdot \text{value}$ + outer tail $\sum_{m \ge \text{cutoff}} (1 - 1/A(4^{-m})) \le \sum_{m \ge \text{cutoff}} \frac{1}{2} 4^{-m} = \frac{2}{3} 4^{-\text{cutoff}}$.
  - **Independent high-precision ground-truth cross-check:** Independently computed `ln2`, `pi`, and `1/alpha(2, 3)` via 700-digit `decimal.Decimal` arithmetic (~2,325 bits): all `9` printed 64-bit `floor_tail` hex suffixes at `100`, `500`, and `2000` bits match verbatim (`1cf79abc9e3b3980`, `14427573b291169b`, `735d1b2db31b5f50` for `ln2`; `5a308d313198a2e0`, `0dd3f84d5b5b5470`, `5c341141e8cea154` for `pi`; `58fc2371854aa271`, `02f5b27beba9f273`, `556f0932bdfa7e02` for `1/Stoneham`). Also checked `C3,2` at 500 bits against `GF-61` §4.4's 30-digit table (`0.099354181554147684854912533614...`: exact match).
- **Bit-complexity, memory, and wall-clock honesty (lines 79–87):**
  - All asymptotic complexity claims in line 85 (`O(B_0)` fixed-point divisions, `O(B_0 log B_0)` unsimplified binary-split roots, `O(d M^2 L)` packed Kronecker bit width, `O(R log R)` lag products with `O(R)`-bit operands, `O(R^2)`-bit Lambert table, `O(log B_0)` direct inversion terms, `O(B_0)` grouped outer loop) accurately describe the actual algorithms.
  - Properly distinguishes `tracemalloc` allocation peak from process RSS, accurately notes that `Work` instrumentation (`steps`, `max_bits`, `observed_bits`) omits hidden `Fraction` reductions and CPython internals, and transparently caveats that `BBP` measures leading-bit summation rather than isolated digit extraction.

### G4. Lean 4 Software Infrastructure Inventory

Audited directly against `NormalityChecker/*.lean` and `docs/data/declarations.json` (`2,214` audited Phase 27 declarations):

- **Import dependency graph (lines 93–104):** All `18` direct-import edges verified against `public import` headers in `NormalityChecker/*.lean` (`18/18` exact matches).
- **Declaration inventory (lines 106–111):** Every single cited module, namespace, declaration name, and explicit argument order was verified directly against Lean source files — **zero hallucinated declarations**:
  - `NormalityChecker.DigitMassTransfer`: `digitSum` (`L66`), `carries` (`L139`), `digitSum_add_add_carries` (`L191`, signature `(b a c : ℕ) (hb : 2 ≤ b)`), `signedWeight` (`L426`, see **Minor 6**).
  - `NormalityChecker.NafGeometricTransfer`: `nafDigit` (`L166`, `ℤ → ℕ → ℤ`), `nafDigit_mul_nafDigit_succ` (`L232`), `nafWeight_eq_signedWeight` (`L360`).
  - `NormalityChecker.ExpansionArchitecture`: `signedPrefix` (`L224`), `blockPrefix_wordAt` (`L330`), `recipCoeff_modEq` (`L531`), `padicValRat_lambertCoeff` (`L763`), `gauge_partial_sum` (`L798`, exact parameter order `hb a δ hδ N`), `carry_gauge_iff` (`L873`).
  - `NormalityChecker.RetirementDenominator`: `shiftedPrefix` (`L30`, exact parameter order `b p s a K n`), `fullPrefix_den` (`L157`), `polynomialPrefix_den` (`L165`, see **Minor 2**).
  - `NormalityChecker.LambertDisjunctivity`: `wordAt_lambertSeries_of_planted` (`L439`, conclusion matches `wordAt 2 ℓ (lambertSeries c k) (k * m₀ - V - ℓ - 1) = w` verbatim), `disjunctive_two_pow_iff` (`L2130`), `erdosBorweinPow_disjunctive_nonnormal` (`L2153`).
  - `NormalityChecker.DiscrepancyGeometry`: `discDist` (`L37`, `1 - radixDiscrepancy b (x - y) N`), `discDist_triangle` (`L78`), `discDist_eq_zero_iff` (`L243`).
  - `NormalityChecker.Phase17DiscrepancyBounds`: `one_sub_discrepancy_ge_transition` (`L28`), `one_sub_discrepancy_le_one_bits` (`L98`), `jointUniform_of_established_degrees` (`L254`), `jointUniform_of_echelon_degrees` (`L311`).
  - `NormalityChecker.JointWeyl`: `rectangle_of_scalar_normal` (`L185`).
  - `NormalityChecker.ToeplitzDeterminants`: `orbitGram` (`L76`, exact parameter order `x b N r h`), `orbitGram_two_det` (`L551`), `orbitGram_det_eq_cauchy_binet` (`L1673`).
  - `NormalityChecker.HankelLogTwo` (`HankelDeterminants.lean`): `ratMatrix_det_padicValRat_ge_neg_rank` (`L526`), `ratMatrix_det_padicValRat_ge_neg_rank_of_int` (`L557`, see **Minor 2**).
  - `NormalityChecker.StonehamPolynomial` (`PeriodicPolynomialNormal.lean` / `StonehamJoint.lean`): `coprime_joint_powers` (`L170`).
- **Lean 4 usage snippet (lines 115–142):** Source-checked against all 9 involved modules (all expose `@[expose] public section`; `DigitMassTransfer` and `NafGeometricTransfer` are transitively `public import`ed via `LambertDisjunctivity`). Both `example` proofs match the exact types of `digitSum_add_add_carries` and `nafDigit_mul_nafDigit_succ`, and all 8 `#check` identifiers resolve in their exact namespaces under `open NormalityChecker`. Line 91 honestly notes that the snippet is source-checked against Phase 27 declarations without a fresh Hail replay.

### G5. Four Application Tiers & Epistemic Discipline

- Cleanly separates **Proven applications**, **Demonstrated finite applications**, **Plausible applications requiring further work**, and **Claims unsupported by normality**.
- Explicitly rules out cryptographic security, CSPRNG construction, efficiency guarantees from normality, IID sampling (noting deterministic radix-map coupling vs. independence, and distinguishing joint uniform empirical boxes from IID probability models), and inferring normality or nonnormality of an unspecified continuation from finite statistical evidence.
- Properly links `docs/survey.md`, preserves all `BC-01`–`BC-50` benchmark statuses untouched, and states explicitly (line 3) that cross-model review is not independent human peer review.

---

## 3. Findings Summary

### Critical Findings

None (`0`).

### Major Findings

None (`0`).

### Minor Findings

1. **Minor 1 — Imprecise shorthand for `ST-24` joint-power list (`notes/phase28/applications-and-demonstrations.md:28`):** Line 28 states `"ST-24 covers the indicated parameter-two list"` referring to line 19's `"ST-24 degrees three through fifteen"`. Per `docs/registry/ST.toml` (`ST-24`), the joint-uniformity theorem for odd $b \ge 3$ and $\alpha(b, 2)$ covers exponents $\{3, \dots, 15\}$ together with **either** $\alpha$ **or** $\alpha^2$ (not both simultaneously, as parameter-two quadratics like $\alpha^2 - 2\alpha$ are excluded). Spelling out that disjunction explicitly prevents misreading.
2. **Minor 2 — Line-anchor offsets to adjacent Lean declarations (`notes/phase28/applications-and-demonstrations.md:27,107,111`):**
   - Line 27 links `LocalizedJoint.lean#L158` (`joint_full_orders`, the `P = 1` unsigned corollary) directly after describing rational polynomial numerators with nonzero constant term, which is proved by `joint_full_polynomial_orders` at `LocalizedJoint.lean#L85`.
   - Line 107 links `RetirementDenominator.lean#L157` (`fullPrefix_den`) rather than `shiftedPrefix` (`#L30`) or `polynomialPrefix_den` (`#L165`).
   - Line 111 links `HankelDeterminants.lean#L526` (`ratMatrix_det_padicValRat_ge_neg_rank`) while discussing `ratMatrix_det_padicValRat_ge_neg_rank_of_int` (`#L557`) first.
   All cited declarations exist verbatim in the linked files; tightening the line anchors is optional polish.
3. **Minor 3 — Wording `"plotted frequencies"` with no plots (`notes/phase28/applications-and-demonstrations.md:62`):** Line 62 reads `"Divide counts by N − k + 1 for the plotted frequencies or use the displayed counts exactly."` Since neither the note nor the script produces plots, `"empirical frequencies"` (or `"overlapping frequencies"`) would be clearer.
4. **Minor 4 — Conservative tail-cutoff slack vs. prose formula in `reciprocal_series` (`scripts/phase28_applications_demo.py:630,633` vs. `notes/phase28/applications-and-demonstrations.md:76`):** Because `reciprocal_coefficients(order, work)` evaluates through index `order` inclusive, the true omitted tail after index $R$ is $\le 48 \cdot 64^{-(R+1)}$ (prose line 76) for `reciprocal-coeff` and $\le \frac{1}{3} \cdot 4^{-R}$ for `Lambert-coeff`, whereas `geometric_cutoff` uses $48 \cdot 64^{-R}$ and $\frac{4}{3} \cdot 4^{-R}$. This is strictly conservative (sound, adding 1 extra term) and does not affect validity, only tight correspondence between prose and code.
5. **Minor 5 — Minor script hygiene notes (`scripts/phase28_applications_demo.py:260,737`):**
   - Line 737 includes `'[exact]'` in the `--check-note` tag filter while the script only emits `[encl]`, `[finite]`, and `[bench]` (exact rational quantities such as `step_error=1/192` are printed on `[encl]` lines, consistent with note line 3).
   - Line 260 comments `# Every continuation in the note has its i-th factor at a scale >= 2048+i.`, which uses 0-based indexing $i \ge 0$ (first padding scale $p_1 \ge 2048$, giving radius $\sum_{i \ge 0} 2 \cdot 2^{-(2048 + i)} = 4 \cdot 2^{-2048}$); stating $i \ge 0$ explicitly removes any off-by-one ambiguity.
6. **Minor 6 — Module location of `signedWeight` (`notes/phase28/applications-and-demonstrations.md:106`):** Line 106 mentions `nafWeight_eq_signedWeight A` identifies NAF weight with `signedWeight A.natAbs`; for readers auditing extraction boundaries, `signedWeight` is defined in `NormalityChecker/DigitMassTransfer.lean#L426` and imported into `NafGeometricTransfer.lean`.

---

## 4. Verdict

**ACCEPT** (`0 Critical, 0 Major, 6 Minor`). Phase 28 Track G executes cleanly and deterministically on Windows, maintains airtight zero-float separation for all certified enclosures, proves every 1-D/2-D Koksma and Koksma–Hlawka bound rigorously (with complete Hardy–Krause upper-face variations and genuine joint hypotheses), populates all 9 test-corpus categories with rigorously certified witnesses, independently cross-checks all 4 constant families through 2,000 bits, cites zero hallucinated Lean 4 declarations, and maintains strict epistemic discipline in G5.

*Cross-model review is not independent human peer review.*
