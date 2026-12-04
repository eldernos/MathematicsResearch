# Phase 45 Review R8: Wave III `W3-Escalation-NamedTargets-Sol`

Reviewer: `claude-sonnet-5-5`, high effort, read-only audit of commit `e9fc40b` ("Prove Phase 45 Wave III arithmetic escalations"). Audited files: [w3-escalation-named-targets-sol.md](w3-escalation-named-targets-sol.md) and [phase45_w3_escalation_sol.py](../../scripts/phase45_w3_escalation_sol.py). **This is cross-provider AI review. It is not independent human peer review.** It changes no benchmark, registry or EOP status and modifies neither audited file.

## Verdict

**Accept with follow-ups. No Critical finding, and no mathematical Moderate finding.** I re-derived every theorem's logical chain and found no false statement, no wrong quantifier and no broken boundary case in Lemma 1, Theorems 2, 3, 5, 6, 8 or Corollaries 4 and 7. Two independent numerical experiments confirm the polynomial-phase order claim at `p = 3` and `p = 5`. The follow-ups concern the verifier's certificate wording (two Moderate findings) and typography and labelling (six Minor findings). The verifier passes in both Python modes and has zero runtime floats, but it does **not** have zero tautologies (R8-M2).

| Item | Verdict |
|---|---|
| EOP-02, Lemma 1 and Theorem 2 (`B = 5·2ᵖ`, general `(b,c,B)`) | Correct as a paper proof; constants in (1) and (3) have room |
| EOP-01, Theorem 3 and Corollary 4 (ternary stitching, two pair counts) | Correct; depends on ST-10, which rests on the Subspace Theorem (R8-m4) |
| EOP-03, Theorem 5 (rational corridor, adjustable lookahead) | Correct |
| EOP-04, Theorem 6 and Corollary 7 (computable independent sums) | Correct; one statement needs a precise qualifier (R8-m2) |
| GF-341, Theorem 8 (exact order `(3p−1)/2` in odd prime radix `p`) | Correct; holds at `(3p−1)/2`, fails at `(3p+1)/2` |
| Verifier | Passes both modes, no floats; certificate scope overstated (R8-M1, R8-M2) |
| §5 status statements | Consistent with `docs/benchmarks/open-problems.toml` |

## Checks run

- `python scripts/phase45_w3_escalation_sol.py` and `python -O scripts/phase45_w3_escalation_sol.py`: both exit 0, same output, about 1 s each. The script uses `require` and `SystemExit`, not `assert`, so `-O` changes nothing.
- AST scan of the script: 0 float literals, 0 true-division operators, 0 calls to `float`, `math.log`, `math.sqrt`, `complex` or `round`, 0 `assert` statements. Zero runtime floats holds.
- Mutation test (12 mutants of the script, each run in a scratch copy): 9 killed, 3 survived (see R8-M2).
- Numerical experiments in the scratch directory (nothing added to the repository):
  - Fixed-point simulation of `{α n³}` base 3 and `{α n⁵}` base 5, compared with the Haar-on-slice prediction of Theorem 8.
  - Exact and floating checks of the Euler–Frobenius polynomials `E_j(z,v)` used in Theorem 8.
  - Exact big-integer replay of the ternary stitching of Theorem 3 through ternary position 37 265.
  - Quantitative test of the verifier's incomplete-cycle bound.
- Read Bailey–Borwein, *Nonnormality of Stoneham constants*, and the registry entries `ST-10`, `EOP-01…12`.
- Not run: `lake build` and Hail (the note supplies no Lean proof), and no `preview_*` session. I did not re-read the Cook PDF or Kovač–Tao §2.1 and §6; those external citations are unverified by me.

## 1. EOP-02: Stoneham windows in non-divisible radices

**Bailey–Borwein Theorem 2.** The paper states it for `B = bᵖcᑫr` with `p, q, r ≥ 1` and neither `b` nor `c` dividing `r`, so `c | B` always. This agrees with the registry and with the note's claim that `B = 5·2ᵖ` for `α₂,₃` lies outside it, since `3 ∤ 5·2ᵖ`.

**Lemma 1.** I checked each step.

- The kernel of reduction modulo `d` in `(ℤ/uᵏ)ˣ` has order `Q/d`. It is cyclic of prime-power order at each prime of `u`, and `Bᵗ` generates it by lifting-the-exponent, including the `p = 2` case with `v₂(Bᵗ−1) ≥ 2`.
- `rH` is therefore a union of at most `d` complete residue grids mod `d`, so the full-cycle mean error is at most `d/Q`, inside the stated `d²/Q`.
- Parseval gives `Σ_h |G_χ(h)|² = QP`, and `|G_χ(h)|` is constant on `hH`. The orbit has at least `φ(Q/g₀)P/φ(Q)` elements and `φ(Q)/φ(Q/g₀) ≤ g₀`, so `|G_χ(h)| ≤ √(Qg₀)`.
- The Dirichlet-kernel bound `|c_h| ≤ 1/(2 min(h,Q−h))`, the `√g₀ ≤ Σ_{j|g₀} √j` majorization and `Σ_{j|Q} j⁻¹ᐟ² ≤ K_u` give `Σ_{h≠0}|c_h|√g₀ ≤ K_u(1+log Q)`.
- The time-Fourier step on the mean-subtracted indicator gives an incomplete-cycle error of at most `K_u√Q(1+log Q)(1+log P)`. This is inside `2K_u√Q(2+log Q)²`.

The proof is compressed ("with room in its second constant") but the stated constants have genuine room.

**Theorem 2.** I checked the following.

- The numerator `A_k` is coprime to `bc`, so each prefix is reduced.
- `a_k = λgᵏ + O(k)` and `λ ≥ θ` (since `log b ≤ λ log B`), so `z_k = gθgᵏ + O(k)` including `λ = θ`. The windows are disjoint and eventually nonempty exactly when `λ < gθ`.
- In `W_k` the scaled tail is at most `2Bⁿ/d_{k+1} ≤ 1/Q_k`. The four-interval boundary argument gives (3) with the constant `5(d²M/Q + 2K√Q(2+log Q)²) + 4M/Q`.
- The window ratio `R(N)/N` equals `ρ` at `N = a_K` and `σ` at `N = z_K` up to `O((1+log N)²/N)`, with `ρ = (gθ−λ)/((g−1)λ)` and `σ = (gθ−λ)/((g−1)θ)`. It is monotone inside windows and gaps, so `liminf = ρ` and `limsup = σ`.
- Summing (3) gives `Σ(g/u)ᵏ + (1+K)²u^{K/2}`, hence `η = min(log_g u, 1−½log_g u)`. This is positive exactly when `1 < u < g²`, and the case `u = g` is fine.
- The discrepancy inequality `D_N ≤ 1 − R(N)/N + err/N` follows from `count ∈ [R|I|−err, R|I|+err+(N−R)]`.

**The infinite family `B = 5·2ᵖ`, `p ≥ 2`.** With `b = 2`, `c = g = 3`, `s = 1` and `B = bᵖr`: `u = 3`, `λ = 1/p`, `ρ = 1 − (c/(c−1)) log_B r`, and `λ < gθ ⟺ r < b^{p(c−1)}`. For `r = 5` this is `5 < 2^{2p}`, true for `p ≥ 2` and false for `p = 1` (`B = 10`). `D⁺ ≤ (3/2) log_{5·2ᵖ} 5 < 1` is right. The other displayed instances also check out:

- `α₃,₅` with `B = 6`: `(5/4) log₆2 < 1/2` since `2⁵ < 6²`.
- The generalized clock `(3,5,3,6)`: `λ = 1`, `ρ = 1 − (3/2) log₆ 2 ≈ 0.4196`, `D⁺ ≤ (3/2) log₆ 2 < 3/5`. Here `5 < 9 = g²` and `√(5ᵏ) < 3ᵏ`, as stated.

**Scope remark (R8-m3).** The hypothesis is `u > 1`, that is, some prime of `c` is absent from `B`. This is stronger than `c ∤ B`. Radices such as `B = 6`, `c = 4` have `c ∤ B` but `u = 1` and are not covered.

## 2. EOP-01: ternary orbit of `α₂,₃`

**Theorem 3.** I checked the following.

- `3ᵐP_{k+1}` has denominator dividing `2^{3^{k+1}}` once `m = r_{k+1} ≥ k+1`.
- The tail satisfies `3ᵐ(α − P_{k+1}) < 2d_{k+1}/d_{k+2} < 2^{−3^{k+1}}`, which is below the grid spacing, so floors agree.
- `3ᵐ/d_{k+1} ∈ (1/3, 1)`, so the carry `C` is 0 or 1, with `C = 1` iff `{3ᵐP_k} + 3ᵐ/d_{k+1} ≥ 1`.
- A carry changes exactly `v₃(U+1) + 1` digits of the block. `v₃(U+1)` is at most the final zero run of the actual prefix of length `m`.
- That run is `o(m)` by the pure-power separation `‖3ⁿα‖ > 3^{−εn}`. With `n = m − ⌊δm⌋` and `ε = δ/2`, a run `≥ δm` would give `‖3ⁿα‖ ≤ 3^{−⌊δm⌋} < 3^{−εn}`, a contradiction.
- Block errors are `o(r_{k+1})` and the geometric growth of `r_k` gives `o(N)` for every `N`, including partial last blocks.

The separation estimate is the case `h = 1`, `q = 3ᴺ` of the ST-10 statement, which is available for every `ε > 0`.

**Exact replay.** I replayed the stitching with big integers through `K = 11`, comparing digits of `⌊3^{r_{k+1}}α⌋` against `⌊3^{r_{k+1}}P_k⌋` on blocks `k = 1…9` (block lengths 5 to 24 838):

| Block `k` | Hamming errors | Block `k` | Hamming errors |
|---|---|---|---|
| 1, 2 | 0, 0 | 6, 7 | 0, 0 |
| 3 | 1 | 8 | 2 |
| 4 | 2 | 9 | 0 |
| 5 | 0 | | |

The total is 5 errors in the first 37 265 ternary positions. Final zero runs were 0, 1 or 2 digits.

**Corollary 4.** The reduction to two pair counts is correct.

- If `D_N > 1 − ε` then, after possibly passing to the complement, an arc of length `< ε` holds more than `(1−ε)N` points. Consecutive sampled shifts `z`, `3z` lie in it, so `‖2z‖ < ε` and the whole arc is within `3ε/2 < 1/20` of `0` or `1/2`. The two-digit pairs there are `00` or `22` near `0`, and `11` near `1/2`, since `[4/9, 5/9) ⊃ (0.45, 0.55)`.
- The converse, with `1 − 2·3^{−L}` for the arc about `0` and the complementary interval when it wraps, also holds, so "strict upper discrepancy iff both `liminf`s are positive" is right.
- The verifier's pair test exercises only four trivial orbits (R8-M2).

## 3. EOP-03 and EOP-04: factorial reciprocal series

**Theorem 5.**

- For `n > H`, `|1/(qₙ+bₙ) − 1/qₙ| ≤ 2C/qₙ²` needs `qₙ ≥ 2C`.
- `Σ_{n>H} qₙ⁻² ≤ 1/(q_H²((H+1)²−1))`. I verified the required inequality `(H+2)³H ≤ (H+1)³(H+3)` as a polynomial comparison.
- The beyond-`3H` unshifted tail is at most `1/(3H·q_{3H}) ≤ 1/(q_H²((H+1)²−1))` from `q_{2H} ≥ q_H²` and `q_{3H}/q_{2H} ≥ (2H+1)^H`. Hence `|S − Y_H| ≤ R_H`.
- `0 < q_N(S − S_N) ≤ 2/N < 1`. For rational `S` the equality `q_N S = Z_N` follows, since no integer lies strictly between `q_N S_N` and `q_N S_N + 1`.
- Propagation (5): `q_M/q_N ∈ ℤ`, so `|q_M Z_N/q_N − Z_M| ≤ 2q_M(R_H+R_J) < 1` forces equality.
- Fixed ratio `κ`: Stirling gives `log(q_M/q_H²) ≤ −εN log N + O_κ(N)` for `M ≤ (2κ−ε)N`, and `q_M R_J → 0` since `J ≥ M`.
- Arbitrary schedules with `4q_{N_{i+1}}R_{H_i} < 1` also work.
- The verifier's `corridor_radius` matches `R_H` because `(H+1)² − 1 = H(H+2)`.

**Theorem 6.** The structure is sound.

- The sign-change gap `Δₙ = 2/(qₙ²−1)` has ratio at most `1/(n+1)² ≤ 1/9`, so later changes cancel at most `Δₙ/8`. Distinct sign vectors therefore give distinct values.
- A nonzero polynomial cannot vanish on a product of infinite sets, so the zero-avoiding search terminates at every stage.
- The derivative bound (6) is right. Values lie in `[0, 3/2]`, completions are within `2/(Nq_N)` of the partial sums, and each partial derivative is at most `Σ|a_e|eᵢ2^{|e|−1}`.
- Certificates survive extension, so every `b_{i,n}` is computable from finitely many stages.
- The pairwise Liouville argument has the right asymptotics: `log q_{n_j²}/(j log q_{n_j}) ≈ n_j/j → ∞`.

**Corollary 7.** The factorial-digit argument is right. The shifted denominators divide `A ≤ N`, hence `N!`, so `⌊q_N S⌋ = q_N S_N`. For `A < N ≤ M` the digit equals `N!/q_N = 1`, and the perturbed proportion and deficit of ones at `M = jA` are at most `1/j`.

## 4. GF-341: polynomial phases, order `(3p−1)/2` in every odd prime radix `p`

**Algebra.** I checked all of the following.

- Moment vanishing for `i < d` is equivalent to `(X−1)^d | h(X)` in `ℤ[X]`.
- A nonzero such `h` has at least `d+1` nonzero entries.
- For `L < d + r` the reduction of `h` modulo `p` is `(Xᵖ−1)ˢ·g̃` with at most `(s+1)(L−d) < d+1` nonzero entries, so some nonzero entry is divisible by `p`. That kills the digit-interval Fourier coefficient, and the Fejér argument gives exact uniformity. As an independent exhaustive check for `p = 5`, `L = 7`: `h = (X−1)⁵(a+bX)` has `h₂ = 5(b−2a)`, which is a nonzero multiple of 5 unless `b = 2a`, and then `h₃ = −10a` is a nonzero multiple of 5 unless `a = 0`; so every nonzero relation has a nonzero entry divisible by 5.
- At `L = d + r` the offset set `T = {ip+j}` has `d+1` nodes. The Lagrange relation has all entries prime to `p`: same-`j` node differences have valuation exactly 1 because `s < p`, and different-`j` differences are units because `r ≤ p`.
- The top moment `Σ hₜtᵈ` is the divided difference of `xᵈ`, hence nonzero, and the slice constant is `β = α·Σ hₜtᵈ` independent of lower coefficients.

**Slice measure.** The calculation is right: conditional Haar on a primitive slice, the unit-uniform decomposition, the Irwin–Hall density and the generating function `E_{m₀−1}(z,v) = (1−z)^{m₀}Σ(k+v)^{m₀−1}z^k`. I re-derived the recursion `E_{j+1} = [v + (j+1−v)z]E_j + z(1−z)∂_zE_j` from `zF_j′ = F_{j+1} − vF_j`; it matches both the note and the verifier's `euler_samples`. Because `p` is odd, `ζ` is nonreal. The simple-negative-roots lemma is the classical Euler–Frobenius (exponential Euler spline) fact. I confirmed it with an exact Sturm count for `j ∈ {3, 8, 11, 14}` and `v ∈ {0.01, 0.99}`: all `j` roots are real, negative and simple. A first floating-point root run produced false alarms at `j ≥ 11`, `v = 0.99`; these are conditioning artifacts of a coefficient range near `10⁴⁰`, not counterexamples. Also `|E_d(ζ,v)|/Σ|cₘ|` is between 0.26 and 0.85 for `(p,s) ∈ {(3,1),(5,1),(5,3),(7,1),(7,2),(7,5),(11,1),(11,4),(11,9)}` and `v ∈ {1/3, 0.1235…, 0.99}`.

**Empirical confirmation (both sides of the threshold).** I used fixed-point `uint64` arithmetic, `α = 0x9E3779B97F4A7C15 / 2⁶⁴`, `Q(n) = αnᵖ`, with the predicted slice law computed independently by numerical convolution.

- `p = 3`, `N = 4·10⁷`. Contiguous 4-grams (order `(3·3−1)/2 = 4`): maximum relative deviation `0.0039` from `1/81`, within sampling noise `0.0057`. Window `T = {0,1,3,4}` (length 5, failure `(3p+1)/2 = 5`): empirical maximum relative deviation `0.2135` against predicted `0.2091`; predicted range `[0.8047, 1.2091]`; maximum empirical-minus-predicted difference `0.0044/81`; correlation `0.99995`.
- `p = 5`, `N = 6·10⁷`. Contiguous 7-grams (order `(3·5−1)/2 = 7`): maximum relative deviation `0.160` over 78 125 cells, consistent with the maximum of 78 125 Gaussian fluctuations (about `4.4σ ≈ 0.159`). Window `T = {0,1,2,5,6,7}` (length 8): empirical mass by residue of `h·w mod 5`, scaled by 5, is `[1.0015, 1.0021, 1.0001, 0.9977, 0.9986]` against predicted `[1.0015, 1.0024, 1.0000, 0.9976, 0.9985]`. The deviation (about `2.4·10⁻³`) is roughly eight standard errors and agrees with the prediction to `3·10⁻⁴`. The failure is genuine but small at `p = 5`.

The cases `p = 7, 11, 13` and the `s > 1` families rest on the algebra above and on the verifier's 14-family replay, which I recounted: `p = 3` gives 1, `5` gives 2, `7` gives 3, `11` gives 3 and `13` gives 5, total 14. The stated degree and order pairs are right: `(p,s) = (5,3)` gives degree 15 and order 18; `(7,2)` gives degree 14 and order 18.

## 5. Exact verifier

Both modes pass with identical output and no floats (see Checks run). Its checks are sound where non-vacuous; the mutation harness killed 9 of 12 mutants (window one step too long, kernel depth too deep, `p = 2` radix, wrong prime-phase width, propagation horizon removed, wrong corridor numerator, isolated-shift cut, dyadic period, avoidance radius). The three survivors and the vacuous and tautological lines are documented in R8-M1 and R8-M2. The assertion that the script has "zero tautologies" is **not** confirmed.

## Findings

### Critical

None.

### Moderate

**R8-M1. The incomplete-cycle check in `check_cycles` is vacuous.** The final loop (`phase45_w3_escalation_sol.py:97-106`) tests `interval_error(segment, …) ≤ step²·length/modulus + 2·4^{ω}(⌊√Q⌋+1)(2+bit_length(Q))²`. For the three samples the additive term is 87 808, 227 136 and 370 048, against `Q = 3125`, `1728` and `3375`. The segment error can never exceed the segment length, at most `Q + 11`, so the check cannot fail on any input. The non-asymptotic bound (1) only becomes non-trivial at about `Q ≈ 10⁹` (first `u = 3`, `k = 19`, where the additive term is below `Q/10`). The note's closing paragraph lists "incomplete orbit interval counts" among the checked items. **Fix:** either say the finite check validates only the grid, coset and kernel structure (the earlier lines of `check_cycles` are non-vacuous and well-targeted), or replace the line by a genuine exact test of the intermediate inequality `|G_χ(h)|² ≤ Qg₀` and of the orbit-size bound on small `Q`.

**R8-M2. The script is not tautology-free, and three mutants survive.**

- `check_ternary_stitch`: `lower == old + carry` is the floor-additivity identity for any rational and any `0 ≤ b < 1`. The following trailing-twos-to-zeros and unchanged-suffix checks are properties of base-3 increment for any integer. The Stoneham-specific content of this function is the `lower == upper` check, the dyadic period and the numerator class modulo 8.
- `check_factorial_corridor`: `scaled − n·previous == 1` is the identity `n!·(1/n!) = 1`. `Fraction(2, n) < 1` is a constant inequality for `n ≥ 3`. The only non-trivial content of that block is `scaled.denominator == 1`. The "rational control" builds each `center` from `value`, so "success" is by construction.
- `check_cycles`: `expected_error ≤ step²·period/modulus` is implied by the preceding `expected_error ≤ cosets` because `step²·period/modulus ≥ step ≥ cosets`.
- The ternary pair implication is exercised on four orbits, three of which trigger the implication and all three are degenerate (all points at or near a fixed point); the fourth, `1/7`, never reaches the antecedent.
- Mutant `M12` (flipping the sign in the second term of `euler_samples`) **survives**: the check `len(set(folded)) > 1` is satisfied by a generic wrong polynomial, and the recursion is never compared with the defining series `(1−z)^{j+1}Σ(k+v)^j zᵏ`. This is the only finite check of the heaviest new lemma of §4. I verified the recursion independently (derivation above and `j ≤ 20` numerical comparison against the series), so there is no mathematical error, but the certificate itself does not detect one.
- Mutants `M7` (tail bound `×1000` in the ternary floor check) and `M11` (skipping the gcd division of the interpolation relation) also survive. `M7` is benign (the true margin is astronomically large) and `M11` is benign (the relation is already primitive). Both just show the check is insensitive to those constants.

**Fix:** drop or relabel the tautological lines; add the defining-series comparison in `euler_samples` (an exact check at a few `(j, v)`); and say in the note which lines are structural cross-checks and which are the load-bearing checks.

### Minor

- **R8-m1. Broken inline code in Theorem 3** ([w3-escalation-named-targets-sol.md:103](w3-escalation-named-targets-sol.md)). The strings ``digits of `P_k) at positions``, ``and `α) differ in `o(N)` of their first `N) digits`` and ``through `N) is `o(N)` `` have mismatched backticks and parentheses, so the line renders as garbled code on GitHub. Replace each `P_k)`, `α)` and `N)` by the balanced form.
- **R8-m2. Theorem 6's two statements disagree unless qualified** (lines 161-167). It first says every shift sequence agrees with `−1` outside `{n_j}`, then allows any prescribed finite sign prefix on finitely many sequences. The note does add "holds beyond those prefixes", but the theorem statement should say "outside `{n_j}` and the prescribed finite prefix". The final sentence "dense in the value set" is justified only by "the uniform tail estimate"; one line making the density argument explicit would help.
- **R8-m3. Scope wording.** The opening summary says clocks "growing at a rate `g < u` as long as `u < g²`". Theorem 2 needs only `1 < u < g²`; the classical case `g = c = u` is included. Also the hypothesis is that `c` has a prime factor outside `B` (`u > 1`), which is stronger than `c ∤ B` (see §1).
- **R8-m4. Evidence label for Theorem 3.** It is a **Paper proof** that depends on ST-10, which in turn rests on the Schmidt–Schlickewei Subspace Theorem (recorded as an input in `docs/registry/ST.toml`). The note cites ST-10 but does not say that its conclusion inherits an **External input**. Add one clause to the theorem label.
- **R8-m5. "Finite certificate" paragraph (line 240)** lists "ternary carry stitching" and "incomplete orbit interval counts". See R8-M1 and R8-M2 for the accurate scope.
- **R8-m6. Compressed proofs.** Lemma 1's constant tracking and the Theorem 8 slice-measure disintegration are given in a few sentences each. I verified both, but a reader who wants to re-check the constant `2K_u` in (1) and the factor `5` in (3) has to reconstruct them; one line per constant would help.

## Scope and limits of this review

- I re-derived the paper proofs by hand and ran the numerical experiments above. I did not formalize anything; no Lean statement from §5 was checked, and no `lake build` was run.
- The Haar-on-slice prediction and the simulation share the exact relation `Σ hₜ y_t ≡ β`, so they confirm the final nonuniformity step, not Weyl's equidistribution input. The latter I verified algebraically.
- External citations (Cook, Kovač–Tao, Formal Conjectures #68 and #264, Bailey–Crandall) were not re-read, except the Bailey–Borwein Theorem 2 statement.
- Nothing here changes any EOP, BC or BF status. This is cross-provider AI review, not independent human peer review.
