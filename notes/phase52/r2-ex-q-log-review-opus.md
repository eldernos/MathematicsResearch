# Phase 52 R2-Ex-Opus · Cross-provider adversarial review of W2-Ex-Q and W2-Ex-Log

Reviewer: Claude Opus 5.5 (Anthropic). Both lanes were written on OpenAI-family models: W2-Ex-Q by Sol `xhigh` and W2-Ex-Log by Astra `xhigh`. Base revision `8b257de4eaae2111205008410a41394956066071`; the notes and scripts are untracked working-tree files. This review edits no file other than itself. It ran no `lake build`, did not use Hail and made no git writes.

**Cross-provider AI review is not independent human peer review.** The verdicts below record one AI model's adversarial check of another model's paper deductions and finite certificates. They change no evidence label and no benchmark status.

| Lane | Note | Verdict |
|---|---|---|
| W2-Ex-Q (Sol) | [`w2-ex-q-sectors-degree-d-sol.md`](w2-ex-q-sectors-degree-d-sol.md) | **Accept with minor fixes** |
| W2-Ex-Log (Astra) | [`w2-ex-log-same-shifts-astra.md`](w2-ex-log-same-shifts-astra.md) | **Accept with minor fixes** |

I found no Critical or Major defects in either lane. Every inequality, identity and constant named in the review brief was rederived by hand. I re-evaluated all of W2-Ex-Q's certificate rows with independent code, and I reproduced W2-Ex-Log's finite counts with independent high-precision code (§§1.3, 2.4).

## 0. Dual-mode replay and independent AST audit

Windows 11, CPython 3.13.13, repository root, `python -I -B <script>` and `python -I -B -O <script>`.

| Script | Exit (both) | stderr | stdout bytes | stdout SHA-256 (both modes) | Script SHA-256 (before = after) | Matches note |
|---|---|---|---|---|---|---|
| `phase52_w2_ex_q_sol.py` | 0 / 0 | empty / empty | 3,536 | `33016eb070182b0f9134bb5bcfe851a75f81f16265c82e88f7e3604dde215308` | `678a3909a421fbeaf5421481ff74744437e0e241d7cfff1dffa43eb74002a45b` | yes / yes |
| `phase52_w2_ex_log_astra.py` | 0 / 0 | empty / empty | 853 | `67e12d002badd52ab789a5b3eb96e9d2c79cf1984611f2a5e8259ea9ef6714f5` | `d381f61a489abc8cf1d598acba7f61e52c6e42174679914e92f0cb809f8c7c59` | yes / yes |

In each pair the two stdout files are byte-identical (`cmp`), ASCII, with LF endings and no CR bytes. Each script's hash was the same before and after both runs. W2-Ex-Q ran in about 9 s per mode.

**Independent AST audit.** I used my own walker, not the embedded audits. Both scripts have zero `ast.Assert` nodes, zero `ast.Div` in `BinOp` or `AugAssign`, zero float or complex constants and no negative literal exponents. Neither script calls `float`, `complex`, `eval`, `exec`, `compile` or `__import__`, and neither uses a float-valued `math` function or attribute (`sqrt`, `log`, `exp`, `sin`, `cos`, `pi`). Imports are `ast`, `fractions`, `functools`, `itertools`, `math` (`factorial`, `gcd`), `pathlib` and `sys` for Q, and `ast`, `fractions`, `math` (`gcd`, `isqrt`, `lcm`, `prod`), `pathlib` and `sys` for Log. All are standard library. The only `float`/`complex` names (Log:20, 22) are the audit's own type tuple.

**Hidden float paths.** Every `**` in Q has an integer or `Fraction` base and a nonnegative integer exponent. Rational powers go through `power_bounds`, which uses integer binary search, so no `Fraction ** Fraction` path exists. `Q("0.110")` and similar string constructors are exact. Log's only `pow` with exponent −1 is the modular inverse `pow(den, -1, p)`. Its `int(10**6 * designated)` truncates an exact `Fraction`. Neither script contains assertions, so `-O` cannot change behaviour, and the identical outputs confirm this.

## 1. W2-Ex-Q — sector bounds for convolution powers (Sol)

### 1.1 §1, the difference test (equations (1)–(4))

* **Fourier powers.** For η = μ^{*k}, η∗η̃ is a positive measure on [−k,k] with transform |η̂|² = |μ̂|^{2k} = |ν̂|^{2k/D}. Hence ∫cos(πft) d(η∗η̃) = |ν̂(f)|^q and the total mass is (1+δ)^q. ✔ For k = 1 the support is [−1,1], so quarter-integer frequencies need positivity of W only on [0,1]. With integer frequencies W is even and 2-periodic, so [0,1] suffices for every k. ✔ The code enforces this: `periodic` rows require F ≡ 0 (mod 4), and all non-periodic rows have k = 1.
* **Even modes.** For a nonzero even integer f, σ̂(f) = (e^{iπf} − 1)/(iπf) = 0, so ν̂(f) = ρ̂(f) and |ρ̂(f)| ≤ δ ≤ d. ✔
* **Sector inequalities.** Suppose arg z ∈ [θ−α, θ+α] with α ≤ π/4. Then |z| ≤ sec α · Re(e^{−iθ}z). Also arg z − θ ∓ (π/2 − α) lies in [−π/2, −π/2 + 2α] or [π/2 − 2α, π/2], so both half-plane projections are nonnegative. ✔ The code checks |h − center| = 4 − half_sector in units of π/8 (`row_bound`, kind 5).
* **(1), concave tangent.** For 0 < q ≤ 1, x^q ≤ (1−q)x₀^q + q x₀^{q−1} x for all x ≥ 0, including x = 0. The coefficient is positive, and Re(e^{−iθ}z) ≥ |z|cos α ≥ 0, so replacing |z| by sec α · Re(·) is an upper bound. Rounding the coefficient up (`secant_hi`, the upper power bound) is also safe, because it multiplies a nonnegative integral. ✔
* **(2), chord.** r = |σ̂ + ρ̂| ∈ [max(0, s−d), s+d]. Concavity puts the exact chord below r^q on that interval. Using lower power bounds at both endpoints moves the line down pointwise, since it is a convex combination. With b ≥ 0 (checked), b·r ≥ b·Re(e^{−iψ}ν̂). The σ-part is Re(e^{−iψ}σ̂) = s·cos(hπ/8) > 0 for |h| ≤ 2. The code subtracts the *lower* bound z_lo·(cos − ε) under a negative weight, which is the correct direction. ✔
* **(3), quadratic tangent.** g(v) = v^{q/2} is concave on [0,∞) whenever q ≤ 2, so q ≤ 1 is more than enough. The tangent at v = s² lies above g on all of [0,∞), including v = 0, and s − d < 0 does not matter. Substituting v − s² = 2s Re u + |u|² and |u|² ≤ d² gives (3) exactly. ✔ The code bounds s^q by `s_hi` and s^{q−2} by s_hi/lo². It carries the sign-indefinite coefficient q s^{q−1} as an interval, and `upper_envelope` charges (hi − lo)/2 to it at every point. ✔
* **(4).** All bounds are monotone in δ. They use (1+δ)^q ≤ (1+d)^q and ∫V dρ ≤ δ·max(0, sup V) ≤ d·max(0, sup V). The max with 0 is required and is present (`row_bound`, last line). The V-envelope runs over [0,D] (lengths 2, 3, 4 for D = 2, 3, 4). For integer frequencies it runs over [0,2], one full period. ✔

**Phase conventions.** σ̂(F/4) = e^{iπF/8} · 8 sin(πF/8)/(πF). The code's φ = F + 8·[(F div 8) odd], in units of π/8, is correct, and so is |σ̂| = 8|sin(πF/8)|/(πF) via `trig_value(4−F)`. I confirmed this independently with `cmath.phase` (§1.3).

### 1.2 §2, the verifier line by line

* **Sector cover.** `sector_cover` enumerates every cell of `product(range(sectors), repeat=width)` and requires exactly one row prefix to match it. The cover is exhaustive and disjoint at the deepest level, and no octant or quadrant is left uncovered. Tangents and half-planes may only use modes inside their row's prefix (`mode < len(prefix)`). The compact prefixes are {[0],[2],[3],[1,0],[1,1],[1,2],[1,3]}, which is all 16 cells. ✔
* **Machin enclosure.** `atan_bounds` takes an even number of alternating terms, which gives a lower bound, and adding the next positive term gives an upper bound. π = 16·atan(1/5) − 4·atan(1/239) is bracketed inside [PI_LO, PI_HI], an interval of width 10⁻¹⁵. ✔
* **Cosine.** The argument x′ = ⌊PI_LO·index·10¹²/8192⌋ has error below 10⁻¹² + 5·10⁻¹⁶ < 2·10⁻¹². The first recurrence step has multiplier x²/2 ≈ 1.23, but it acts on the exact term 10¹² and so adds at most one unit of rounding. For i ≥ 2 the multipliers are at most (π/2)²/12 < (8/5)²/12 < 1/4, so the per-term error stays below 4/3 and the eleven terms contribute less than 16·10⁻¹². The Lagrange remainder is at most (8/5)²⁴/24! < 10⁻¹², checked in `calibrate`. The total is under 19·10⁻¹², well inside 100·10⁻¹². ✔ Range reduction (mod 2π, reflection, π − y) is correct.
* **Integer powering.** `power_bounds` keeps the invariant (lo/S)^{den} ≤ x^{num} < (hi/S)^{den}. The initial hi = (2 + ⌊x⌋)·S is valid because every call has q ≤ 1, so x^q ≤ max(1, x). See nit N1.
* **Chord domain.** lo = max(0, z_lo − d) and hi = z_hi + d enclose r. In uniform cells the code requires hi ≤ 1 before it uses q₊ (`"power monotonicity for chord"`). ✔
* **Interpolation.** For A·cos(πFt/4 + c), |g″| ≤ Aπ²F²/16. Linear interpolation at spacing h = 1/1024 adds at most |g″|h²/8 = Aπ²F²/(128·1024²) ≤ 10AF²/(128·1024²), since π² < 10 (checked as PI_HI² < 10). ✔ The bound is subadditive over the frequency groups. Coefficient rounding (10⁻¹⁰ per group), tabulation error (amplitude·10⁻¹⁰) and the angle-coefficient error 2|mid|·ε are all charged. ✔
* **Uniform D ≥ 6 reduction.** The code checks D = 6, …, 15 with k = ⌊(D+2)/6⌋, using k = 1 at D = 10, where q = 1/5. For D ≥ 16 I checked by hand that k ≥ 3 and 6k − 2 ≤ D ≤ 6k + 3. This gives q = 2k/D ≥ 2k/(6k+3) ≥ 1/5, and q ≤ k/(3k−1) ≤ 3/8 with equality only at (k, D) = (3, 16). The interval [102/512, 192/512] = [0.19921875, 0.375] covers [1/5, 3/8], and 3/8 lies in cell j = 191. ✔ The monotonicity directions are all correct for d < 1 and r ≤ 1:
  * caps use d^q ≤ d^{q₋};
  * chords use r^q ≥ r^{q₊} on [0,1];
  * the zero mode uses (1+d)^q ≤ (1+d)^{q₊}. ✔

  The anchor that selects a row is irrelevant to soundness. Rows that are not caps are rejected (`"uniform caps"`).
* **Strictness and uniformity.** Existence of a minimizer (weak compactness, continuity of convolution powers, closed domination) gives β_D > 1 + d for each fixed D. ✔ For inf_{D≥4}, finitely many (cell, row) pairs and the quintic rows each have a real-valued bound that is continuous in d and negative at d₀ = 121/1000. The chord tops z_hi + d are below 1 with room to spare: the largest is 2/π + 0.121 ≈ 0.758. So a common ε > 0 exists, and the infimum over D ≥ 5 is at least 1 + d₀ + ε. D = 4 has 229/200 > 1121/1000. ✔ (See minor M1 for a simpler route.)
* **Compact certificate, β₂ > 111/100.** Seven rows on quadrants of depth 2. Only kinds 0 (cap) and 1 (tangent at d, which at q = 1 is the plain projection) occur, with no half-plane and no quadratic tangent. All weights are multiples of 100/10⁵ = 1/1000. ✔ At q = 1 every chord is exact: slope 1, intercept 0, i.e. |ν̂| ≥ Re(e^{−iψ}ν̂). The certificate therefore needs no rational powers at all. It needs only the π enclosure, cos(hπ/8) for |h| ≤ 2, |sin(πF/8)|, sec(π/4) and two trigonometric-polynomial sup bounds per row. That makes it a good Lean target; see M3.

### 1.3 Independent re-evaluation of all certificate rows

I wrote a separate numpy evaluator. It does not share the verifier's routines; only the coefficient tables were imported. It computes σ̂ from (e^{iπf} − 1)/(iπf) with `cmath.phase`, uses exact real powers, evaluates sup W and sup V on a 1/16384 grid, and applies the q₋/q₊ rules myself. Worst row bounds, in millionths:

| Certificate | Independent float (approximate true) | Verifier's rigorous enclosure |
|---|---|---|
| compact, d = 11/100 | −2141.6 | −2108 |
| quadratic, d = 297/2000 | −1952.4 | −1302 |
| cubic, d = 7/50 | −4305.6 | −4191 |
| quartic, d = 29/200 | −4868.1 | −4798 |
| quintic, d = 121/1000 | −5467.4 | −5434 |
| uniform, 90 cells | −7217.7 | −7185 |

Each rigorous enclosure lies above the float value, as it must. The quadratic gap (about 650 ppm) comes from the error budget for its higher frequencies and coefficient intervals, and the certificate still clears. As an extra check I evaluated the exact exponents q = 2k/D for D = 6, …, 399 with the best uniform row; the worst value was −10182 ppm. Since my phase and modulus conventions were derived separately and agree to within about 35 ppm, a sign or phase convention error in the verifier is ruled out.

### 1.4 §3, transfer to additive h-bases

* Covering 0 forces 0 ∈ A, so "at most h" summands is the same as "exactly h". ✔ Elements above n can be discarded. ✔ A column that has a representation by h distinct elements has r_j ≥ h!. ✔ Ordered tuples with a coordinate collision number at most C(h,2)|A′|^{h−1}, which also bounds the number of exceptional columns. ✔
* Atoms of mass (h!N)^{−1/h} at (a + 1/(2h))/N lie in [0,1). The h-fold convolution puts mass r_j/(h!N) at (j + ½)/N, so μ_N^{*h} + E_N ≥ σ_N. ✔ The mass identity μ_N(ℝ)^h = k^h/(h!N), together with E_N(ℝ) = O_h(1/k) along τ > 0 and N ≤ C(k+h−1, h), carries through the weak limit. ✔ The result limsup n_h(k)/k^h ≤ 1/(h!β_h) follows. ✔
* The values 1000/2297, 25/171, 25/687 and 25/3363 were recomputed exactly. 1000/2297 = 0.4353504… ✔
* **Literature** (fetched for this review). Kohonen arXiv:1606.04770v2 §1 states "Yu [5] recently proved that lim sup n(k)/k² ≤ 0.4585", citing Yu, *J. Number Theory* 156 (2015), 95–104, for nonnegative sets containing 0. ✔ Faust–Tait v1, Theorem 1.2, quotes Yu as c̄_h ≥ h!/(1 − ε_h) with ε₃ = 0.0724 and ε₅ = 0.0789. ✔ For even h it gives ε_h = 0.0830, and for odd h ε_h increases to 0.0830. So "ε_h ≤ 0.0830" is a valid paraphrase rather than a quote (nit N3). Faust–Tait define F_h(n) for bases A ⊆ ℤ of {1, …, n} with at most h summands. The note's caveat about negative denominations is therefore accurate. ✔ arXiv v2 is withdrawn, with the comment "There is a gap in the proof of the lower bound". ✔ The Yu publisher abstract (DOI landing page) **did not load**, so the note's description of it is not independently confirmed here. The normalizations agree: (1 − 0.083)/2 = 0.4585, and every B_h > 1/(1 − 0.083) ≈ 1.0905.

### 1.5 §4, digit constants and the W1-W2 Theorem 4 upgrades

* With mpmath I recomputed all eleven radical floors and the 21 Theorem 4 floors. Every one matches.
* I recomputed all 21 cycle-mean minima with an independent periodic-cycle routine. Every m, κ and floor matches the note: for example, b = 2, v = 3, D = 2 gives the cycle (2, 4, 8, 16, 14, 10) mod 18, mean 14/3 and κ = 14/27.
* The quaternary interior value m₀ = 14/3 was checked by hand. The cycles {4, 16, 10} and {2, 8, 14} mod 18 give κ = 3·(14/3)/(9·4) = 7/18. ✔
* The inherited κ values match [Phase 51 exchange §3](../phase51/w2-exchange-quadratics-degree-d-astra.md): 3 for cubic, 12 for quartic, 3/5 and 1/5 for the reciprocals, and 2/15 for the base-4 triple.

### 1.6 §5, W1-Q1 interaction

* ‖F²‖² = ‖|F|²‖² by Parseval, since |F²| = |F|² pointwise. ✔ The coefficients c_m of |F|² are sums of nonnegative terms. Keeping only the squared summands, using c_{−m} = c_m, and c₀ = F(s) (because a_j² = a_j) gives ≥ 2F(s)² − F(s²). ✔
* The defect identity ‖H‖² = ‖F²‖² − 4F(s)² + 4s/(1−s) holds exactly because a₀ = 0 (W1-Q1 takes E ⊂ [1,∞)), so ⟨F², 2z/(1−z)⟩ = 2F(s)². ✔ See nit N4. Under saturation, F(s) ~ √2·(1−s)^{−1/2}, the leading terms cancel and the bound is vacuous. ✔
* The pair cap r_j ≤ 2S(⌊N/2⌋) holds. ✔ Combined with W1-Q1's "for every fixed R ≥ 2, limsup N^{−1}Σ_{r_j>R}(r_j−2)² ≥ 2", it gives limsup N^{−1/2}Σ_{r_j>R}(r_j−2) ≥ √2/c = √π/2. ✔ The Abel limit dt/√(πt) has convolution square equal to σ on [0,1] and squared mass 4/π ≈ 1.273 > 1.1485. ✔

### 1.7 Findings, W2-Ex-Q

* **Critical:** none. **Major:** none.
* **M1 (minor, strictness).** The uniform bound inf_{D≥4}β_D > 1121/1000 rests on a continuity-and-perturbation paragraph. The argument is correct but informal. The margin is large (−7185 ppm), so certifying the 90 cells and the quintic rows directly at a slightly larger rational d (for example 1211/10000) would make the strict claim a pure finite certificate. Otherwise, state explicitly that the per-row bound is a continuous function of d.
* **M2 (minor, scope wording).** In §3, "(B₂, B₃, B₄, B_{h≥5})" and "the bounds at h = 2, 3, 4, 5 give …" should say that for h ≥ 5 the bound is 1/(h!·1121/1000), and that 25/3363 is the h = 5 instance. The Yu publisher-abstract description should be marked as not re-verified, or quoted.
* **M3 (minor, Lean planning).** The compact 7-row certificate is the right Lean target, because at q = 1 all chords are exact and no rational powers occur. The formalization still needs the following, and these should be scoped before committing:
  * Fourier transforms of convolution powers of measures, and the sector lemma;
  * σ̂ enclosures with π bounds;
  * fourteen sup bounds for trigonometric polynomials, two per row, with frequencies in quarter-integers up to 12.

  The certified slack of 2108 ppm is close to the float optimum of 2142 ppm. A Lean grid argument may therefore be able to use a coarser mesh, or Taylor models, but its own error budget must be re-derived.
* **N1 (nit).** `power_bounds` relies on q ≤ 1 for its initial upper bracket and does not assert it. Add `require(q <= 1)`, or bracket with max(1, x).
* **N2 (nit).** The D ≥ 16 exponent reduction exists only as a code comment and in the paper text. That is acceptable for a **Paper proof**, but the note could add the one-line inequality 2k/(6k+3) ≥ 1/5.
* **N3 (nit).** "ε_h ≤ 0.0830 throughout as stated there" paraphrases Faust–Tait's "= 0.0830 (even h); increasing to 0.0830 (odd h)".
* **N4 (nit).** §5 should state the inherited conventions a_j ∈ {0,1} and a₀ = 0. Both the diagonal bound and the exact defect identity use them.

Evidence labels: **Paper proof** for §§1, 3, 4 and 5; **Finite certificate** for §2 and the floors; **External input** for Ridout and the literature comparison; **Open** for the dual ceiling, the 0.430 target and Abel optimality. All are appropriate. The note claims no benchmark status change and states that cross-model review is not peer review.

**Verdict, W2-Ex-Q: Accept with minor fixes.**

## 2. W2-Ex-Log — Taylor pole and Stoneham clock at the same shifts (Astra)

### 2.1 §1, simultaneous identities

* **Windows.** B = [(p+1)/2, min(p−1, (3q−5)/2)], so N = max{0, min((p−1)/2, (3q−p−4)/2)}. I_p ⊆ J_m exactly when p ≤ (3q−3)/2. ✔ For k = 2n ∈ [p+1, 2p−2], j = p is the only p-pole among j ≤ k, and q ≤ k, so q·C_n ∈ ℤ. ✔
* **Clock.** q·C_n = Σ 3^{m−i} 2^{k−3^i} ≡ 2^{k−q} ≡ 2 (mod 3), because k − q is odd. ✔ The tail bound ε_n = Σ_{i>m} 2^{k−3^i}/3^i < 2^{k−3q+1}/(3q) ≤ 1/(48q) uses k ≤ 3q − 5. ✔ Since c_n is a unit modulo q, the distance from 16c_n/q to the next integer is at least 1/q > 16ε_n. So u_n = ⌊16c_n/q⌋, with no wrap. ✔
* **Poles.** U_n = H_k − a_n/p and V_n = U_n − C_n lie in ℤ_(p), with denominators dividing D_k/p. Equation (2) holds. 0 < t_k − ε_n < t_k, because 3^{m+1} = 3q > k, so the deleted indices are exactly the powers of 3 above k. [p(H_k − C_n)]_p = a_n ≠ 0 and [pC_n]_p = 0. ✔

### 2.2 §2, collision statistic, Parseval and the core bound

* Protected words: u + v ∈ {0, …, 3} (mod 16) plus a carry in {0, 1} gives a word in {0, …, 4} = {00, 01, 02, 03, 10}₄. ✔ With no protected shift, at most 12 values of u occur for each v, and Cauchy–Schwarz gives Q ≥ 1/12. ✔
* E = Σ_{h=1}^{15} Σ_{g=0}^{15} |F|² = 256Σn_{uv}² − 16Σn_v², from the full Parseval identity minus the h = 0 row. ✔ The condition E < (16/3)N·min_v n_v gives Q − 1/16 ≤ E/(256N·min n_v) < 1/48, i.e. Q < 1/12. ✔
* **Incomplete-period bound (4).** j = ⌈m/2⌉, L = 3^{j−1} and d = 3^{m−j}. Lifting the exponent gives 4^L = 1 + 3^j b with 3 ∤ b, and ord_{3^r}(4) = 3^{r−1}. ✔ Since 2j ≥ m, c_{z+Ly} ≡ c_z(1 + 3^j b y) (mod q), and the y-phase has slope h c_z b/d = a/d′ with a a unit mod d′, because v₃(h) < v₃(d) once d′ > 1. ✔ As z runs over L consecutive values, c_z mod d′ = c₀·4^z has period d′/3 and sweeps one coset of ⟨4⟩ (index 2 in the units). d′/3 divides L because m − j − 1 ≤ j − 1. ✔
  * The multiplicity is 3L/d′ = 3g′·3^{2j−1−m}. That equals g′ for even m and 3g′ for odd m, so it is ≤ 3·gcd(h,d) in all cases.
  * At d′ = 3 every z has the same slope class, the multiplicity is L = 3L/d′, and the bound is unchanged.
  * The total is (3L/d′)·O(d′ log d′) = O_h(L log q) = O_h(√q log q). ✔ See minor M2.
* **Twist theorem.** x_τ − x = (τ−1)/(p2^p) shifts the remainder orbit by (τ−1)·2^{k−p}/p ≡ (τ−1)a_n/p (mod 1). ✔ For g ≠ 0 with p ∤ g, the τ-average of |Σβ_n e(gτa_n/p)|² is Σ_{n,n′}β_n β̄_{n′}·1[a_n = a_{n′}]. Here a_n = a_{n′} ⟺ D | n − n′, where D = ord_p 4. The result is at most N⌈N/D⌉, and D ≥ log₄(p+1) → ∞. ✔ The g = 0 terms use (4) under N/(√q log q) → ∞. ✔ The rest is standard:
  * Weyl in probability for finitely many characters;
  * continuous sandwiching of the 256 boxes;
  * continuity of Q at the uniform table (every column mass is 1/16);
  * bounded convergence for the mean.

  E/N² → 0 then gives E < N²/3 ≈ (16/3)N·min n_v. ✔ The designated-twist limitation is stated correctly.
* **W1-DE obstruction.** H_{k+2} = 4H_k + 2/(k+1) + 1/(k+2), so H₄₂ − 4H₄₀ = 2/41 + 1/42 = 125/1722, independently checked. At (m, p) = (3, 37), B = [19, 36] contains n = 20 and 21. C_{n+1} = 4C_n exactly, and (a_{n+1} − 4a_n)/p ∈ ℤ, so the 41-pole survives in V₂₁ − 4V₂₀. ✔

### 2.3 §3, countermodels

* **W1-L2 subsum.** At q = 27, the p = 47 window is [24, 38] and the p = 53 window is [27, 38]. ✔ 47 ∉ E_G and 53 ∈ E_G (code). The unwrapped error is 2^k(y_G − x) + t_k ≤ t_k − 2^{k−41}/41. That is already negative at k = 41, since t₄₁ < 1/42, so it is certainly negative for k ≥ 48. ✔
* **Band proxies.** H̃_k = H_k + 2^{k−s}δ keeps the recurrence. D_kH̃_k ∈ ℤ because D_s | D_k. At a fresh prime b ∈ [p, r], v_b(D_k/D_s) = v_b(P) = 1, which gives b² | D_k·2^{k−s}δ. ✔ The tail satisfies t̃_k − t_k ∈ [0, 2^{k−s}γ). I rederived t_k > 1/(k+2): the i = 1 excess 1/(2(k+1)(k+2)) exceeds the i ≥ 3 deficit, which is below 1/(2(k+2)²). The upper margin is W1-L1's, checked numerically at (271, 277). ✔
* **The y = 2/5 proxy.** 2/5 = 0.(12)₄, so the words are 6 and 9. Carry-reduced sums lie in {5, 6, 8, 9}, which gives Q ≥ 1/4. The summands of F(1,1) lie within π/4 of e(7/16), so |F|² ≥ N²/2 > N²/3. ✔ At (5,5), e(5·4^n·2/5) = 1. ✔
* **Square-pair avoider.** I enumerated the straddling words myself: 12|12 → 9, 12|21 → 10, 21|12 → 5, and 21|21 occurs only at the start. That gives sum words {5, 6, 9, 10}, carry-reduced sums {4, 5, 6, 8, 9, 10}, and Q ≥ 1/6. ✔ The y♯ step goes through the sum word: w♯ = w, because 4^n|y − y♯| is tiny compared with the 1/48 clearance, and u + v♯ ≡ w♯ or w♯ − 1 holds for any real. So the support obstruction transfers even though v♯ itself is not controlled. ✔ The first four terms of ln 2 sum to 0.68229 > 2/3. ✔
* **Six-omission subsum.** I computed Δ independently: 9989841839/1228483980018779726807040.
  * The numerator factors completely as 41·61·67·59617. The note's "61·67·2444297" is true, but 2444297 = 41·59617 (nit N1).
  * The denominator is 2⁶²·3·5·7·43·59, which is coprime to 61 and 67. ✔
  * 61² | D_k 2^k Δ for 61 ≤ k < 122, and 67² | D_k 2^k Δ for 67 ≤ k < 134. ✔
  * At q = 27 the windows are [31, 38] and [34, 38]. ✔ The base-4 digits of y = ln 2 − Δ at positions 32–40, computed with mpmath at 1200 digits, are 123132112. ✔ The words for n = 31, …, 38 are 6, 11, 13, 7, 14, 9, 5, 6, none of them in {0, …, 4}. ✔
* **Conditional paragraph.** Correct.

### 2.4 §4 and the replay counts, checked independently

* **Windows.** m = 1, …, 4 give 2 + 5 + 13 + 31 = 51 primes; with the three selected windows that makes 54. Six are empty: p = 5, 7, 23, 79, 239, 241. ✔
* **Counts.** At 2200 decimal digits with mpmath, the protected counts are 33, 115 and 383, and ⌊10⁶Q_B(1)⌋ is 164991, 96529 and 74077, for p = 271, 907 and 2731 (N = 135, 453, 1365). For 2/5 at 2731 I get 261231 with 0 protected. All match the verifier.
* **First protected shift.** At n = 1366, (u, v, w) = (2, 1, 4), and ln 2 has base-4 digits 1, 0 at positions 1367 and 1368. That confirms "a zero at position 1368", where the word at shift n reads digits n+1 and n+2. ✔
* **Verifier logic.** The fine-bin twist sweep is exact: ⌊(⌊16pρ_n⌋ + 16(τ−1)a_n)/p⌋ = ⌊16ρ_n(τ)⌋, because the shift is an integer. The remainder word combines the tagged head, 20 tail terms with the powers of 3 removed, and a rigorous bound 1/((k+21)2²⁰). The 7000-bit outward boxes cover the x and S tails (below 2^{−7000}/7001). ✔

### 2.5 Findings, W2-Ex-Log

* **Critical:** none. **Major:** none.
* **M1 (minor, labelling).** "Direct W1-DE transfer … (Paper proof)" proves a specific identity and a denominator obstruction. The sentence "This obstructs the proposed direct prime-power representation" is a methodological conclusion about one proof route, not a theorem about all representations. The closing **Open** sentence already concedes this, but the scope should appear in the label or the first sentence.
* **M2 (minor, exposition of (4)).** "Summing the reciprocal distances … gives O_h(d′ log(2d′)), which proves (4)" skips the multiplication by the multiplicity 3L/d′, the resulting O_h(L log q), and L ≍ √q. Write these steps out. The `slope_classes` check uses the representative unit 2 in place of the actual clock origin mod d′. That is harmless, since the claim holds for any unit, but the verifier output should be described as an illustration rather than as part of the proof.
* **M3 (minor, finite-domain wording).** The verifier checks the band-proxy spacing, margins and lifts only at (p, r) = (271, 277). The cofinal claim rests on W1-L1 §3 and the prime number theorem (**External input**), as stated. Say "for sufficiently large p, with one finite instance checked" in §4 as well.
* **N1 (nit).** Give the complete factorization 41·61·67·59617 of Δ's numerator.
* **N2 (nit).** The second sufficient condition in the **Conditional** paragraph forces a zero directly at position n+1. It is close to a restatement of OB-12 along the windows, so it adds little as a "condition".

Evidence labels: **Paper proof** for §§1–2 and the countermodels; **Finite certificate** for the counts; **External input** for the prime number theorem and the W1-L1 spacing; **Conditional** and **Open** for OB-12 and the designated twist. All are appropriate. No benchmark status change is claimed, OB-12 stays **Open**, and the note states that cross-model review is not peer review.

**Verdict, W2-Ex-Log: Accept with minor fixes.**

## 3. Reproduction of this review

The independent scripts were run from scratch files outside the repository: a numpy row evaluator, mpmath floors with an independent cycle-mean routine, and mpmath/sympy Log checks at 1200 and 2200 digits. They are not committed and are not evidence for any registry entry. The replay hashes in §0 can be regenerated with the two commands in each note.
