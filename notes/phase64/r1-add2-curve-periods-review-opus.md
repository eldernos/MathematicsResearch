# Phase 64 R1-Add2 · Referee report on A2 (curve-period subspace digit laws)

Referee: R1-Add2 (Claude Opus 5.5), an independent cross-provider referee. Date: 2026-12-12. Worktree `research/phase-64-classical-digit-laws` at base `eb07a77d`.

Audited: [add2-curve-periods-astra.md](add2-curve-periods-astra.md) and [phase64_add2_curve_periods_astra.py](../../scripts/phase64_add2_curve_periods_astra.py).

**Evidence caveats.** OpenAI's `CurvePeriods` and `MixedTate` modules and its GRH/ERH modules at `0a7d702ba75db81ba09de7600adeefcd637588c1` are **unrefereed**. [Sutherland's ABC checks](https://math.mit.edu/~drew/abc/) do not cover them. I checked only the statements of the pinned declarations, from the raw source at that commit. I did not build them, audit their transitive proofs or check them for `sorry` or axioms. Every use of them below is therefore **External input**. This report is a cross-model review. It is **not** independent human peer review. Nothing here is kernel-verified in this repository.

## Verdict

**Accept as a Paper proof conditional on External input (OpenAI `integer_subspace` and `algebraicIndependent_pi_primeLogs`), with minor revisions.** I found no Critical or Major defect. Every hypothesis that A2 invokes matches the pinned declarations exactly. I re-derived each subspace application from scratch, including the matrices, determinants, both place products, heights and the elimination of recurring subspaces. All of them close. The ζ(3) ∈ F path is regular, and it uses no tangential basepoint. The GF-48/GF-56 audit makes no benchmark or registry mutation and keeps the Conditional labels. The script reproduces with exit code 0, empty stderr, byte-identical stdout under `-O` and no floats.

## 1. Source contract (independently verified)

I fetched `lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean`, `MixedTate/NumericalPeriods.lean`, `MixedTate/HoffmanBasis.lean`, `ExtendedRiemannHypothesis/FormalConjectures.lean`, `lean/docs/382.md` and `lean/docs/384.md` at the pinned commit.

* **`curvePeriodField`** (lines 22–31) is `IntermediateField.adjoin ℚ̄` of values `iteratedIntegral c l 1`. Here A is a commutative ℚ̄-algebra with `Algebra.Smooth ℚ̄ A` and `Module.rankAtStalk Ω[A⁄ℚ̄] = 1`, and c : ℝ → (A →ₐ[ℚ̄] ℂ). Each evaluation must be `ContinuousOn` on [0,1] and `ContDiffOn ℝ 1` on each closed piece of one common partition 0 = t₀ < … < tₙ = 1. Both endpoint evaluations must lie in ℚ̄. `iteratedIntegral` (lines 15–18) sends `[]` to 1 and `ω :: l` at t to ∫₀ᵗ (Σ c(s)(f)·deriv(c(·)(g))(s)) · iteratedIntegral l s ds. The first letter is therefore the **outer** integral. A2's description is exact.
* **`integer_subspace`** (lines 186–196) takes `S : Finset Nat.Primes`, `2 ≤ card d`, `A : Matrix d d ℂ` with linearly independent rows and entries in F, and Bₚ over `PadicAlgCl p` with independent rows and entries algebraic over ℚ. Its conclusion covers every nonzero x : d → ℤ with ∏ᵢ‖(Ax)ᵢ‖ · ∏ₚ∏ᵢ‖(Bₚx)ᵢ‖ ≤ ‖x‖^(−ε) (the inequality is **non-strict**, and ‖x‖ is the sup norm) by finitely many proper ℚ-submodules. There is no primitivity hypothesis, no height normalization and no `card d` term in the exponent. The `projective_subspace` variant has the `card d + ε` exponent and normalized products, but A2 does not use it. At the infinite place the norm is the plain complex modulus, and on `PadicAlgCl p` it is the spectral norm extending |·|ₚ with |p|ₚ = 1/p. Hence A2's archimedean and non-archimedean normalizations are correct as stated.
* **`algebraicIndependent_pi_primeLogs`** asserts `AlgebraicIndependent ℚ̄` over `Option Nat.Primes`, with `none ↦ (π : ℂ)` and `some p ↦ (Real.log p : ℂ)`. Restricting it to {none, some 2} gives the algebraic independence of π and ln 2 over ℚ̄, as A2 claims.
* **`Hoffman.algebraicIndependent_pi_oddZeta`** gives π and ζ(2n+3) jointly independent over ℚ̄. A2 correctly marks this as unused External input and leaves BC-22 "transcendence open". That is correct under AGENTS.md, because OpenAI's result is unrefereed.
* **`generalized_riemann_hypothesis`** (FormalConjectures.lean l.179) takes q with `[NeZero q]`, a primitive χ and `LFunction s = 0` with s ∉ `trivialZeros χ`. The `trivialZeros` set (l.46–49) is the negative evens {−2(n+1)} at q = 1, {−2n−1} for odd χ and {−2n} (0 included) otherwise. A2's description is exact, and it matches the local GRH(q) definition in [Phase 25](../phase25/grh-lambert-windows.md) line 5, which concerns the nontrivial zeros of L(s,χ*) for the inducing primitive χ*.

## 2. Attempted refutation of §2 (repetition)

**Recurrence and residual.** With eₖ = bᵏx − Rₖ and dₖ = Rₖ − bRₖ₋₁ = beₖ₋₁ − eₖ, equality d_{i+m} = d_{j+m} gives e_{j+m−1} − e_{i+m−1} = (e_{j+m} − e_{i+m})/b. After L steps, (bʲ − bⁱ)x − P = b^(−L)(e_{j+L} − e_{i+L}). This holds for overlapping occurrences and for L = 0. ✔

**Unbounded lag (3D).** Take v = (bʲ, bⁱ, P) and A = [[1,0,0],[0,1,0],[x,−x,−1]]. Then det A = −1, and the entries 0, ±1, ±x lie in F. The infinite product is b^(i+j)·|eⱼ − eᵢ| ≤ 2C b^(i+j−L). Take Bₚ = I for p ∈ T. If T ⊇ primes(b), then ∏ₚ|bʲ|ₚ|bⁱ|ₚ|P|ₚ = b^(−i−j)/[P]_T exactly. The total is therefore ≤ 2C b^(−(L + log_b[P]_T)) ≤ 2C b^(−δj). We have ‖v‖ ≍ bʲ, because |P| ≤ |x|bʲ + 2C and |P| ≥ |x|(1−1/b)bʲ − 2C > 0 eventually, so P ≠ 0 and [P]_T is defined. Any ε < δ eventually satisfies the threshold. Suppose a rational relation αbʲ + βbⁱ + γP = 0 recurs. Since P/bʲ = x(1 − b^(−h)) − (eⱼ − eᵢ)b^(−j) → x as h → ∞, we get α + γx = 0, so α = γ = 0, and then β = 0. The case i = 0 (where bⁱ = 1) is included. ✔

**Bounded lag (2D).** For fixed h the triple satisfies bʲ = bʰ·bⁱ, so the 3D vectors lie in one rational plane. A2 rightly drops to v = (bⁱ, P) with A = [[1,0],[(bʰ−1)x, −1]], det −1. The linear form is (bʰ−1)x bⁱ − P = eⱼ − eᵢ ✔. The infinite product is ≤ 2C b^(i−L) and the finite product is b^(−i)/[P]_T. The height is ≍ bⁱ ≍ bʲ. A recurring line would force α + γ(bʰ−1)x = 0, which is impossible. ✔

**Signed heads and T-part.** The argument uses only |eₖ| ≤ C, so it covers half-up BBP and Taylor heads. Both stated tail bounds hold for **all** n, not just in the script range. For BBP, cₙ₊₁ < 15/(64(n+1)²) reduces to 9664r³ + 3008r² < 15360r³ + 10680r² + 2910r + 225, and cᵣ is decreasing. The ln 2 tail follows from a geometric comparison. The full-T counterexample in A2's remark (L = 0, i = 0, log_b|P| ~ j) is correct, so finiteness of T is necessary. The prefix extension P = b^B(R_{j−B} − R_{i−B}) follows by subtracting heads, giving b^B | [P]_T and hence B + L = o(j). ✔

**Complexity.** J(k) → ∞, because a fixed pair (i,j) with L = ∞ would give (bʲ−bⁱ)x ∈ ℤ. The words at offsets 0, …, J(k)−1 are pairwise distinct by minimality of J(k), so p(k) ≥ J(k) and p(k)/k ≥ J(k)/k → ∞. ✔ This is new for π only conditionally on External input. Adamczewski–Bugeaud cover only algebraic irrationals.

**Two strings.** v = (bʲ, bⁱ, P) with rows X, Y, xX − yY − Z gives a residual ≤ (C_x + C_y)b^(−L), finite product ≤ b^(−i−j) and P/bʲ → x. For bounded lag, v = (bⁱ, P) with slope bʰx − y. Each slope bʰπ − ln 2, bʰ ln 2 − π (both h ≥ 1 and h = 0) is transcendental, because a nonzero polynomial over ℚ̄ cannot vanish at (π, ln 2). A bounded start j would give bⁱ(bʰx − y) ∈ ℤ, which is impossible. Hence the longest common block within the first N symbols is o(N), for both orderings and tied starts. ✔

## 3. Attempted refutation of §3 (memberships)

* **Algebras.** A = ℚ̄[z, 1/z] and ℚ̄[z, 1/(z(1−z))] are localizations of ℚ̄[z], so they are smooth with Ω free of rank 1 on dz. `rankAtStalk` is then constantly 1 ✔. Evaluation at a complex point off {0,1} is a ℚ̄-algebra map. Algebraic path endpoints give algebraic endpoint values. With constant extension outside [0,1], `deriv` returns junk only at finitely many points. The integrands are bounded and piecewise continuous, so `intervalIntegral` returns the classical value ✔.
* **π, ln 2, BC-25, BC-26, arctan(1/2), π², π ln 2, π + ln 2.** The semicircle from 1 to −1 gives iπ, and i ∈ ℚ̄. Real segments give log u for u = 2, 1+√2, 2+√3, and division by √2 or √3 stays in F. The benchmark formulas match `classical-constants.toml` l.612–643. The segments to 1 ± i/2 give Log(1 ± i/2) = ½ ln(5/4) ± i arctan(1/2). Field operations give the remaining constants. Irrationality follows from Lindemann/Hermite–Lindemann for single logarithms and π, and from the external independence statement for π ln 2 and π + ln 2 ✔.
* **ζ(3) ∈ F (scrutinized).** The source order is outer-first. Write Δₛ(u) = Liₛ(u) − Liₛ(a), with a = 1/2, ω = dz/z = [(1/z, z)] and η = dz/(1−z) = [(1/(1−z), z)]. Then Li₂(u) − Li₂(a) = ∫ Li₁ ω = Li₁(a)I(ω) + I(ω,η), where the inner I(η)(s) = Li₁(γ(s)) − Li₁(a) sits at the smaller variable. This is exactly A2's display, and the Li₃ line follows the same way ✔. With DLMF 25.12.10 conventions (Σₙ≥₁ zⁿ/nˢ), Liₛ(a) + Liₛ(−a) = 2^(1−s)Liₛ(a²) exactly at the level of power series. Substituting Liₛ(−a) = Liₛ(a) + Δₛ(−a) and Liₛ(a²) = Liₛ(a) + Δₛ(a²) gives (2 − 2^(1−s))Liₛ(a) = 2^(1−s)Δₛ(a²) − Δₛ(−a), with nonzero coefficient ✔. The induction runs Li₁(a) = ln 2 ∈ F ⇒ Δ₂ ∈ F ⇒ Li₂(a) ∈ F ⇒ Δ₃ ∈ F ⇒ Li₃(a) ∈ F. The final path runs from a along |z| = 1/2 and then along [−1, −1/2]. It starts at a = 1/2, which is algebraic and regular, and ends at −1, which is algebraic and regular. It avoids 0 and 1 and lies in the closed unit disk, where Li₂ and Li₃ are the principal branches on ℂ∖[1,∞). So Δ₃(−1) = Li₃(−1) − Li₃(a), and Li₃(−1) = −(1 − 2^(−2))ζ(3) = −3ζ(3)/4 ✔. **No tangential basepoint, no integration from 0 and no regularization appear.** As an independent numerical check (50+ digits, mpmath, not a proof), the duplication residuals for s = 1, 2, 3 and Li₃(−1) + ¾ζ(3) all vanish to about 10⁻⁶².

## 4. Attempted refutation of §4 (Paper S extension)

`SmoothBound x` (Phase60AllRadixDiscrepancy.lean l.24) states that for each finite prime set S and ε > 0, eventually in q with `q.primeFactors ⊆ S`, every M satisfies q^(−(1+ε)) < |x − M/q| (strict inequality). Take the negation, v = (q, p) and A = [[1,0],[x,−1]]. The infinite product is ≤ q^(1−δ). The finite product is ≤ ∏_S|q|ₗ = 1/q, since |p|ₗ ≤ 1, and this also covers p = 0 or a non-reduced pair. The total is ≤ q^(−δ) ≤ ‖v‖^(−δ/2) eventually, which forces α + γx = 0. The case S = ∅ is vacuous ✔. The only change needed is the cosmetic cast from `Finset ℕ` to `Finset Nat.Primes`. `tendsto_radix_gap_of_smoothBound` (l.284) then applies verbatim ✔. For Phase 63, take q = (b−1)bᵖ, whose primes divide b(b−1), and use `scaledDist b x p = bᵖ·distInt(bᵖ(b−1)x)`. This gives scaledDist > (b−1)^(−δ)b^(p(1−δ)) → ∞. The forward direction of `scaledDist_liminf_posInf_iff_doublingCenter_liminf_posInf` (l.1247) then gives doublingCenter → ∞, and doublingCenter = T(1 − D_T(bᵀx)) − log T/(2 log b) by the definitions at l.20–30 ✔. Irrationality exponent 2 (`irrationality_exponent`) alone would **not** give this result. The subspace input is genuinely needed.

## 5. §5 GF-48/GF-56

The Family 384 hypothesis mapping is correct, including at conductor 1. Omitted Euler factors 1 − χ*(p)p^(−s) vanish only on Re s = 0 ✔. The thresholds match the source notes. These are ρ < ϑ − ½ ([Phase 25](../phase25/grh-lambert-windows.md) l.416), C > 2 or K > 4√2 C₂ φ(q₀) p₀ᵘ, C₀ > d/log b, and C₁ > 2d/log b ([Phase 26](../phase26/external-grh-and-lambert-windows.md) l.15, 20, 191, 197, 231). `git status`/`git diff` show **no tracked-file modifications**: `docs/registry/GF.toml` and both benchmark TOMLs are untouched, so no benchmark changed. GF-48 and GF-56 keep their Conditional / External-GRH labels.

## 6. Finite certificate (re-run)

`python -I -B` and `python -I -B -O`: both exit 0, both stderr files are 0 bytes, the stdout files are byte-identical (`cmp`), and the SHA-256 is `39afd907…e5f3e`. An AST scan finds no float or complex literals and no `math` imports other than `comb` and `floor`. `floor` is applied only to `Fraction`, so it returns an `int`. Every table entry in A2 §6 matches the output: longest repeats 3/3/9/9/10/12, the counts for lengths 1–6 and a binary common block of length 13. I checked the Euler–Maclaurin term B₂ᵣ(2r+1)/(2N^(2r+2)) and the remainder bound ≤ |last included term|, as well as the Euler transform with error ≤ 2⁻¹⁶⁰. These are finite measurements only.

## Findings

**Critical:** none. **Major:** none.

**Minor**

1. §4 should state the cast from SmoothBound's `S : Finset ℕ` (all primes) to `Finset Nat.Primes` for `integer_subspace`, and that p = 0 is harmless.
2. §5 GF-56 quotes only the word-count multiplier at C = 2. The discrepancy-gap clause uses K > 4√2 C₂ φ(q₀) p₀ (Phase 26 l.191). Add it, or say "word counts only".
3. §3 says "Hermite–Lindemann gives transcendence … for π²". That follows from Lindemann for π plus algebraic closure. The wording should say so.
4. The verdict line "No counterexample survives these hypotheses" is rhetorical. Replace it with "No step failed under adversarial review", together with the cross-model caveat.

**Notes**

* The conclusions are new for π, ln 2 and ζ(3) only conditionally on unrefereed External input. They should be registered as **Paper proof (conditional on External input)**, with no kernel-verified label and no change to benchmark status (including BC-22).
* A2's own disclaimers are adequate: no normality, entropy, positive-density or specified-digit consequence, and no conclusion about core-deleted or residue-only matches.
* A future Lean formalization of the §4 composition would be cheap. It needs only `integer_subspace` with d = Fin 2 and the existing Phase 60/63 declarations. Even then it would stay conditional on the OpenAI import.
