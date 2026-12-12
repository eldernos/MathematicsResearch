# Phase 58 Wave III — binary saturation endpoint in Lean

Module: [`NormalityChecker.Phase58SaturationEndpoint`](../../NormalityChecker/Phase58SaturationEndpoint.lean), based on `cfe6a7ed4c0e967e710e0cd3be28db5c11006695`. The module is standalone; the phase's umbrella import and `Audit.lean` are unchanged.

## Verification receipt

**Kernel-verified.** Hail used Lean 4.36.0 (toolchain commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) in `~/phase38-full-gate`. Only the new Lean source was copied there. The timings are from `/usr/bin/time -p`.

| Check | Result | Real / user / sys seconds |
|---|---|---|
| `lake build NormalityChecker.Phase58SaturationEndpoint` | Exit 0; zero warnings and zero errors | `9.43 / 42.12 / 2.10` |
| `lake env leanchecker NormalityChecker.Phase58SaturationEndpoint` | Exit 0; no diagnostics | `6.12 / 2.71 / 3.44` |
| `lake env lean --stdin`, importing the module and running `#print axioms` for each public theorem and definition | Exit 0; each of the 29 theorems and both public definitions reported exactly `[propext, Classical.choice, Quot.sound]` | `2.61 / 1.49 / 1.32` |

Local and Hail SHA-256 (exact bytes, no newline normalization): `e1bcfc18f89885b8106b4488f9479fc541165294e89f464032137f5c0628137d`. The Lean source scan found zero occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by`, or `unsafe`. No Ridout or other external theorem is an input to the family bounds. This verification is not independent human peer review.

## Result and proof

For a genuine bit stream \(a\), write \(S(N)\) for its one count, \(r_j\) for its ordered pair multiplicity at column \(j\), and \(\Lambda(N)=\sum_{j=1}^N |r_j-2|\). Lean proves the **original** Phase 57 predicate `SaturationEndpoint a`: if \(\Lambda(N)/N\to0\), then

\[
\Lambda(2X)\ge(40\sqrt3)^{-4/5}X^{3/5}
\]

on unbounded cuts \(X\). The theorem `saturationEndpoint_proved` takes the genuine binary conditions \(a_0=0\) and \(0\le a_i\le1\) for integer coefficients. `binary_saturationEndpoint x` discharges those conditions for the greedy stream of every real \(x\), with no hypotheses on \(x\).

1. **Abel limit and prefix profile.** Abel summation and the Cauchy product give \(\sqrt{1-t}\sum a_j t^j\to\sqrt2\). Taking \(t=\exp(-d/N)\) gives the exponential moments \(\sqrt{2/d}\) after division by \(\sqrt N\). For the polynomial comparison on \([0,1]\), the reference positive functional is integration of \(c\,e^{-u^2}f(e^{-u^2})\) over \(u>0\), where \(c=\sqrt{8/\pi}\). Its moments are the Gaussian integrals. Weierstrass approximation and continuous upper and lower cutoff tests around \(e^{-1}\) give \(S(N)/\sqrt N\to c\).
2. **Squared defect.** Parseval on the probability circle gives the squared norms of the bit, reference, and error series. The norm of the squared bit series integrates to \(\sum a_j t^{2j}\). After multiplication by \(\sqrt{1-t^2}\), the reference \(2tz/(1-tz)\) tends to zero away from \(z=1\); its scaled second moment is bounded by \(4\). Truncation and dominated convergence make its scaled first moment less than \(1/100\) eventually. The triangle inequality and Cauchy–Schwarz then force the Abel mean of the squared error above \(192/100\). An eventual squared-defect bound \(19N/10\) would give an Abel upper bound below \(192/100\), so the lower bound \(19N/10\) holds on unbounded cuts.
3. **Finite packing.** An ordered pair of distinct endpoints in a positive-shift overlap injects into a column with at least three representations at \(2N\) or earlier. This yields \(d(d-1)\le3\Lambda(2N)\) and bounds every nontrivial intersection of reflection fibers by \(D=3\sqrt{\Lambda(2N)}\). The sharp prefix profile gives both \(S(N)\le (8/5)\sqrt N\) and \(r_j\le\sqrt N\) uniformly through \(N\), eventually. With \(m=5\sqrt{D\sqrt N}\), incidence Cauchy–Schwarz bounds the total multiplicity of the columns with \(r_j\ge m\) by \((7/4)\sqrt N\). They contribute at most \(7N/4\) squared defect. Thus \(m\Lambda(2N)\ge 3N/20\) on the good cuts. This proves even the endpoint with \(36\sqrt3\) in place of \(40\sqrt3\).
4. **Digit excess.** The original endpoint feeds the Phase 57 monic and dyadic binary reductions, and the two aligned radix transfers. The finite packing margin also gives a strictly larger binary excess coefficient. A fixed prefix shift or padding to a multiple of \(k\) costs a bounded amount in the envelope, so some of that margin survives. Grouping into aligned blocks then gives strict excess at \(K_0 k^{-9/10}\) itself; \(K_0\) is the original `overshootConstant`. Complementation gives the zeros of the smaller root and its nonmaximal aligned digits. The binary bounds for the two orientations share cuts; the aligned bounds do not assert common cuts.

## Public theorem signatures

The names below are in `NormalityChecker.Phase58SaturationEndpoint`. This type roster abbreviates repeated parts of the Lean signatures:

- `Bits(a)` means the two arguments `a 0 = 0` and `∀ i, 0 ≤ a i ∧ a i ≤ 1` for `a : ℕ → ℤ`.
- `Sat(a)` and `End(a)` stand for Phase 57's `Saturated a` and `SaturationEndpoint a`. `Profile(a)` is `Tendsto (fun n : ℕ => (binaryOnes a n : ℝ) / sqrt n) atTop (𝓝 leadingConstant)`.
- `CountCap(a,N)` is \(S(N)\le(8/5)\sqrt N\). `ColumnCap(a,N)` is \(r_{j+1}\le\sqrt N\) for every \(j\in\mathrm{range}(N)\). `Energy(a,N)` is \((19/10)N\le\sum_{j\in\mathrm{range}(N)}(r_{j+1}-2)^2\).
- `Monic(x,x',s,p)` lists `Irrational x`, `x' < x`, `x + x' = s`, and `x * x' = p`; `Dyadic(x,x',r,s,p)` replaces the last two equalities by \(2^r(x+x')=s,\ 2^rxx'=p\). Here `x x' : ℝ`, `r : ℕ`, and `s p : ℤ`.
- `Irred(A,x,x',s,p)` lists `Irreducible` over `ℚ` of \(AX^2-sX+p\), `x' < x`, and the two real root equations. In the monic statements the leading monomial is written `Polynomial.X ^ 2`; in the dyadic statements it is `Polynomial.C ((2 : ℚ)^r) * Polynomial.X ^ 2`.
- `Q(x,x')` means `QuadraticOvershoot x x'`: on unbounded binary cuts, both counts exceed the leading term by \(K N^{1/10}\) for each \(K<K_0\); for every positive `k`, each aligned count exceeds \((c/\sqrt k)\sqrt N+K N^{1/10}\) on unbounded cuts for each \(K<K_0 k^{-9/10}\). `Exact(x,x')` means `ExactQuadraticOvershoot x x'`, with these strict inequalities at \(K=K_0\) and \(K=K_0 k^{-9/10}\), respectively. The binary counts are ones of \(x\) and zeros of \(x'\); the aligned counts are nonzero digits of \(x\) and nonmaximal digits of \(x'\), both in base \(2^k\).

| Theorem | Signature |
|---|---|
| `finite_endpoint_of_column_estimates` | `Bits(a) → 0 < N → CountCap(a,N) → ColumnCap(a,N) → Energy(a,N) → endpointConstant * N^(3/5) ≤ Λ(2*N)` |
| `saturationEndpoint_of_column_estimates` | `Bits(a) → (Sat(a) → ∀ᶠ N, CountCap(a,N)) → (Sat(a) → ∀ᶠ N, ColumnCap(a,N)) → (Sat(a) → ∃ᶠ N, Energy(a,N)) → End(a)` |
| `saturated_abel_limit` | `Bits(a) → Sat(a) → Tendsto (fun t : ℝ => sqrt (1-t) * ∑' j : ℕ, (a j : ℝ) * t^j) (𝓝[Set.Ioo 0 1] 1) (𝓝 (sqrt 2))` |
| `saturated_exponential_moment` | `Bits(a) → Sat(a) → 0 < d → Tendsto (fun N : ℕ => (∑' j : ℕ, (a j : ℝ) * exp (-d*j/N)) / sqrt N) atTop (𝓝 (sqrt (2/d)))` |
| `saturated_prefix_profile` | `Bits(a) → Sat(a) → Profile(a)` |
| `saturationEndpoint_of_profile_and_energy` | `Bits(a) → (Sat(a) → Profile(a)) → (Sat(a) → ∃ᶠ N, Energy(a,N)) → End(a)` |
| `saturated_frequent_energy` | `Bits(a) → Sat(a) → ∃ᶠ N, Energy(a,N)` |
| `saturationEndpoint_proved` | `Bits(a) → End(a)` |
| `binary_saturationEndpoint` | `(x : ℝ) → End(binaryCoefficient x)` |
| `monic_quadratic_overshoot_of_endpoint` | `Monic(x,x',s,p) → End(binaryCoefficient x) → Q(x,x')` |
| `dyadic_quadratic_overshoot_of_endpoint` | `Dyadic(x,x',r,s,p) → End(binaryCoefficient (2^r*x)) → Q(x,x')` |
| `binary_one_over_480_of_overshoot` | `Q(x,x') → ∃ᶠ N, (1/480)*N^(1/10) < C₁(N;x) − sqrt (8*N/π) ∧ (1/480)*N^(1/10) < C₀(N;x') − sqrt (8*N/π)` |
| `monic_quadratic_overshoot` | `Monic(x,x',s,p) → Q(x,x')` |
| `dyadic_quadratic_overshoot` | `Dyadic(x,x',r,s,p) → Q(x,x')` |
| `irreducible_monic_quadratic_overshoot` | `Irred(1,x,x',s,p) → Q(x,x')` |
| `irreducible_dyadic_quadratic_overshoot` | `Irred(2^r,x,x',s,p) → Q(x,x')` |
| `aligned_one_over_480_of_overshoot` | `Q(x,x') → 0 < k →` both aligned bounds at coefficient `(1/480)*k^(-9/10)` |
| `monic_quadratic_exact_overshoot` | `Monic(x,x',s,p) → Exact(x,x')` |
| `dyadic_quadratic_exact_overshoot` | `Dyadic(x,x',r,s,p) → Exact(x,x')` |
| `irreducible_monic_quadratic_exact_overshoot` | `Irred(1,x,x',s,p) → Exact(x,x')` |
| `irreducible_dyadic_quadratic_exact_overshoot` | `Irred(2^r,x,x',s,p) → Exact(x,x')` |
| `sqrt_nonsquare_quadratic_overshoot` | `2 ≤ m → ¬ IsSquare m → Q(sqrt m, -sqrt m)` for `m : ℕ` |
| `sqrt_nonsquare_quadratic_exact_overshoot` | `2 ≤ m → ¬ IsSquare m → Exact(sqrt m, -sqrt m)` for `m : ℕ` |
| `concrete_radical_quadratic_overshoot` | Conjunction of `Q(sqrt m, -sqrt m)` for `m = 2, 3, 5, 8, 12` |
| `concrete_radical_quadratic_exact_overshoot` | Conjunction of `Exact(sqrt m, -sqrt m)` for `m = 2, 3, 5, 8, 12` |
| `golden_ratio_quadratic_overshoot` | `Q(goldenRatio, 1 - goldenRatio)` |
| `golden_ratio_quadratic_exact_overshoot` | `Exact(goldenRatio, 1 - goldenRatio)` |
| `negative_trace_quadratic_overshoot` | `goldenRatio - 6 < 0 ∧ -5 - goldenRatio < 0 ∧ Q(goldenRatio - 6, -5 - goldenRatio)` |
| `negative_trace_quadratic_exact_overshoot` | `goldenRatio - 6 < 0 ∧ -5 - goldenRatio < 0 ∧ Exact(goldenRatio - 6, -5 - goldenRatio)` |
