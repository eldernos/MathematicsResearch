# Phase 64 A2 · Repeated words and curve periods

**Verdict — conditional on the pinned integer subspace theorem.** For fixed integer b ≥ 2 and irrational real x in F, every sequence of integer heads with a fixed uniform scaled error bound satisfies the proposed repetition, complexity and discrepancy conclusions below (discrepancy concerns the ordinary orbit). The prime-part assertion needs a **finite** fixed prime set. The two-string and mixed-number applications additionally use the pinned independence theorem. No step failed under adversarial cross-model review (cross-model review is not independent human peer review).

Self-review of the December 12 addendum against local `eb07a77d9d351fa429bb405b2683a735d290884e`, 2026-12-12. **External input** throughout means source inspection of OpenAI/math at `0a7d702ba75db81ba09de7600adeefcd637588c1`, without rebuilding or checking the transitive proofs. Treat the curve-period, MixedTate and GRH inputs as unrefereed. [Sutherland's ABC checks](https://math.mit.edu/~drew/abc/) do not cover these modules. Cross-model review is not independent human peer review. No local kernel verification of the compositions, priority claim or status change.

## 1. Source contract

[Family 382](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) and its [solution, lines 13–32 and 186 onward](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L186) give the following contract in `OAI.NumberTheory.Transcendence.CurvePeriods`.

* F is `curvePeriodField : IntermediateField ℚ̄ ℂ` with ℚ̄ the algebraic closure of ℚ inside ℂ. The generators are values at 1 of `iteratedIntegral` for a smooth commutative ℚ̄-algebra A with differential module of rank one at every stalk. The path c sends real parameters to ℚ̄-algebra maps A → ℂ. Every evaluation is continuous on [0,1] and C¹ on each closed piece of one common finite strictly increasing partition from 0 to 1. Every endpoint evaluation is algebraic. The empty word gives 1. The first letter is the **outer** integral from 0 to t of a finite sum of c(s)(f) times the derivative of c(s)(g), multiplied by the remaining word evaluated at s.
* `integer_subspace` takes S a finset of natural primes, d a finite type of cardinality ≥ 2, A a square complex matrix indexed by d, and for each p in S a square matrix Bₚ over `PadicAlgCl p`. Rows must be independent over the respective ambient fields. Every A entry belongs to F, every Bₚ entry is algebraic over ℚ. For each real ε > 0 there is a finite set of proper ℚ-submodules of d → ℚ covering the rational images of **all** nonzero integer vectors v satisfying

$$
\prod_r |(Av)_r|\prod_{p\in S}\prod_r |(B_pv)_r|_p
\le (\max_r |v_r|)^{-\varepsilon}.
$$

There is no coprimality restriction, projective normalization or extra dimension exponent. Complex modulus restricts to ordinary absolute value, and on integers the finite norm is p to the negative valuation. We use identity matrices (determinant 1, entries 0 and 1) throughout. Any infinite sequence in this cover has a subsequence annihilated by a single nonzero rational linear form, by extending a basis of a recurring proper subspace. This is the elimination step of [Phase 59 §2](../phase59/w2-ex-ternary-a1c2-astra.md), now with a different coefficient theorem.

## 2. Paper proof using External input — all lags

Write eₖ = bᵏx − Rₖ with integer Rₖ, |eₖ| ≤ C, k ≥ 0. Then dₖ = Rₖ − bRₖ₋₁ = beₖ₋₁ − eₖ for k ≥ 1 takes only finitely many integer values. Floors give ordinary digits even for negative x. Suppose the L symbols after i and j = i+h agree, i ≥ 0, h ≥ 1. Put P = Rⱼ − Rᵢ. Iteration, also for overlaps or L = 0, gives

$$
(b^j-b^i)x-P=e_j-e_i=b^{-L}(e_{j+L}-e_{i+L}).
$$

For any fixed finite T containing the prime divisors of b, write [P]ₜ for the product of the full T-prime powers dividing |P|. Eventually |P| ≥ |x|(1−1/b)bʲ − 2C > 0 uniformly in i. We claim

$$
L+\log_b [P]_T=o(j).
$$

Suppose the left side is ≥ δj infinitely often as j grows, for fixed δ > 0. Extract either h tending to infinity or one fixed positive h.

* In the first case use (bʲ,bⁱ,P) and rows X,Y,xX−xY−Z. Their determinant is −1 and entries lie in F. The infinite product is bʲ⁺ⁱ|eⱼ−eᵢ| and the finite product is exactly b⁻⁽ʲ⁺ⁱ⁾/[P]ₜ. Together these are ≤ 2C b^(−δj). The height is between bʲ and a fixed multiple of bʲ, so any 0 < ε < δ works eventually. In a recurring relation A bʲ + B bⁱ + D P = 0, division by bʲ gives A + D x = 0 in the limit since b⁻ʰ → 0. Irrationality forces A = D = 0, then B = 0.
* For fixed h the previous plane argument fails since X = bʰY. Use (bⁱ,P) and X,(bʰ−1)xX−Y instead. Again determinant −1, coefficients in F, height comparable to bⁱ, finite product b⁻ⁱ/[P]ₜ and the same total bound. Now i → ∞ and P/bⁱ → (bʰ−1)x is irrational. A recurring rational line is impossible.

This proves uniformity by contradiction, including L/j → 0 with no lag subtraction as in [Phase 61 §2](../phase61/w1-c-pi-machin-sol.md). If T were allowed to contain all primes, L = 0 and i = 0 would give log to base b of |P| asymptotic to j, refuting that reading. Equal symbols also at indices i−B+1 through i and j−B+1 through j, 0 ≤ B ≤ i, give P = bᴮ(R(j−B) − R(i−B)) by subtraction of the head recurrences. Thus B+L = o(j).

**Full heads.** Use half-up rounding of the full scaled partial sums. For π in base 16 the head is the sum of 16ⁿ⁻ʳ times the BBP coefficient cᵣ through r = n, starting at 0, as in [Phase 61 §1](../phase61/w1-c-pi-machin-sol.md). The tail is below 1/(64(n+1)²). For ln 2 in base 4 use 4ⁿ times the sum of 1/(r2ʳ) through r = 2n starting at 1, with scaled tail below 1/(2n+1) by geometric summation [Phase 63 §1](../phase63/w2-ex-ln2-pi-bd-sol.md). Adding 1/2 to these bounds suffices, including row zero. Equality modulo the base can lose a sign, for example ±8. Neither core-deleted heads nor residue-only matches are licensed by this argument.

**Complexity.** For a fixed stream let J(k) be the least later offset j of two equal length-k words. It exists by finiteness of the alphabet and tends to infinity since a bounded subsequence would repeat a fixed pair for arbitrarily large k, forcing (bʲ−bⁱ)x = P. Thus k/J(k) → 0. The first J(k) words are distinct, so p(k) ≥ J(k) and p(k)/k → ∞. Counting through the end of the second occurrence adds k to J(k). No such conclusion is asserted for the earlier offset.

**Two strings.** Order starts so x starts later at j and y at i, taking either ordering of π and ln 2. Use P = Rⱼ(x) − Rᵢ(y). The same residual estimate holds with Cₓ+Cᵧ. A length ≥ δN within the first N symbols forces j → ∞ along such a sequence, since a fixed pair would give bⁱ(bʰx−y) integral, excluded below. Also L ≥ δj. For unbounded lag extract h → ∞ and use X,Y,xX−yY−Z. The same determinant and height bounds hold, finite product ≤ b⁻⁽ʲ⁺ⁱ⁾ and P/bʲ → x. For bounded lag fix h ≥ 0 and use X,(bʰx−y)X−Y with P/bⁱ → bʰx−y. Both limiting slopes are irrational in their respective cases. Hence the longest common contiguous block is o(N), including tied starts. These conclusions give no normality, entropy, specified digit recurrence or positive density bound.

## 3. Paper proof — membership and irrationality

For the punctured line use ℚ̄[z,1/z], adjoining 1/(1−z) as well for polylogarithms. These localizations are smooth by restriction to a principal open of the affine line, with differentials free on dz. Take c(t) to be evaluation at the indicated path, extended constantly outside [0,1]. Every regular function is a rational expression without poles there, giving the common piecewise C¹ partition and algebraic endpoint values. Junction derivatives at finitely many points do not affect the integrals. Each form f dz is one letter [(f,z)].

* Integrating dz/z from 1 to −1 on the upper unit semicircle gives iπ. Divide by i in F. On the positive segment from 1 to u it gives log u for algebraic u > 0. This includes ln 2, and after algebraic scaling [BC-25 and BC-26](../../docs/benchmarks/classical-constants.toml), respectively log(1+√2)/√2 and log(2+√3)/√3. Along the segment from 1 to 1+i/2 it gives the principal logarithm. Subtract its conjugate (integrate on the conjugate segment) and divide by 2i for arctan(1/2). The logarithms of positive units here are nonzero, as is ln 2. Their exponentials are algebraic, as are exp(iπ) and exp(2i arctan(1/2)) = (2+i)/(2−i). Hermite–Lindemann gives transcendence in each case, and Lindemann for π plus algebraic closure gives transcendence of π². Field operations include π², π ln 2 and π+ln 2.
* **External input.** [MixedTate.NumericalPeriods](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/NumericalPeriods.lean) states `algebraicIndependent_pi_primeLogs` over ℚ̄ indexed by `Option Nat.Primes`. Restrict to none and some 2. Subtract any algebraic constant from XY, X+Y, bʰX−Y or bʰY−X. Each polynomial is nonzero even at h = 0, so both mixed examples and both ordered slopes are transcendental.
* **BC-22.** Use [DLMF 25.12.10](https://dlmf.nist.gov/25.12.E10), with coefficients zⁿ/nˢ starting at n = 1. Set a = 1/2, ω = dz/z, η = dz/(1−z). The principal series gives Li₁(a) = ln 2. Differentiation on the disk gives dLi₁ = η and dLiₛ = Liₛ₋₁ ω. Along a path from a to u write I for the integral in the source's outer-first order. Successive integration gives

$$
\begin{aligned}
\mathrm{Li}_2(u)-\mathrm{Li}_2(a)&=\mathrm{Li}_1(a)I(\omega)+I(\omega,\eta),\\
\mathrm{Li}_3(u)-\mathrm{Li}_3(a)&=\mathrm{Li}_2(a)I(\omega)+\mathrm{Li}_1(a)I(\omega,\omega)+I(\omega,\omega,\eta).
\end{aligned}
$$

Take the upper semicircle of radius a to −a and the real segment to a² separately. Both avoid 0 and 1. At each induction step s = 2,3 the differences Δₛ(u) above are in F. Pairing odd and even terms gives

$$
(2-2^{1-s})\mathrm{Li}_s(a)=2^{1-s}\Delta_s(a^2)-\Delta_s(-a).
$$

The coefficient is nonzero. Now concatenate the semicircle with the negative real segment from −a to −1. The principal branch continues there without encountering the cut [1,∞), and absolute uniform convergence for s = 3 on the closed disk identifies its endpoint value by continuity. The second displayed difference therefore gives Li₃(−1) in F. Even terms have sum ζ(3)/8, hence Li₃(−1) = −3ζ(3)/4. No tangential endpoint, singular generator or integration starting at zero is involved. Use Apéry for irrationality.

**Separate evidence note.** [HoffmanBasis](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/HoffmanBasis.lean) states `MixedTate.Hoffman.algebraicIndependent_pi_oddZeta` over ℚ̄ for π and ζ(2n+3), n natural. The singleton some 0 would imply transcendence of ζ(3). This is **External input**, unused here. BC-22 still records transcendence open. No assumption about e belonging to F.

## 4. Paper S extension — conditional on the same subspace input

For fixed finite prime support S (cast from `SmoothBound`'s `S : Finset ℕ` of primes to `Finset Nat.Primes` for `integer_subspace`) and δ > 0, failure of [Phase 60 SmoothBound](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean#L24) gives arbitrarily large positive q supported on S and integer p with |qx−p| ≤ q^(−δ). Use (q,p), rows X,xX−Y (determinant −1), finite identities. The finite product is at most 1/q, including for nonreduced pairs and for p = 0 (where |p|_p = 0 ≤ 1 makes the product zero and hence trivially bounded by 1/q). The whole product is ≤ q^(−δ) and height comparable to q. Taking ε = δ/2 forces a recurring rational line, contradicting p/q → x irrational. Empty S has no growing q. Thus eventually **every** integer p satisfies the strict lower bound |x−p/q| > q^(−1−δ).

For every b ≥ 2, [Phase 60](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean) `tendsto_radix_gap_of_smoothBound` now gives the first limit below for extreme interval discrepancy of the orbit starting at index zero. Take S the primes dividing b(b−1), q = (b−1)bᵖ, 0 < δ < 1 and a nearest integer numerator. Then `scaledDist` is greater than (b−1)^(−δ) b^(p(1−δ)) eventually. The forward direction of [Phase 63](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean) `scaledDist_liminf_posInf_iff_doublingCenter_liminf_posInf` gives the second limit, for the window [T,2T).

$$
\frac{N(1-D_N(x;b))}{(\log N)^2}\to+\infty,
\qquad T(1-D_T(b^T x;b))-\frac{\log T}{2\log b}\to+\infty.
$$

This extends the input class only. Paper S sharpness, the Yu/Krisman applications and the separate moving-window question are unchanged.

## 5. Family 384 — hypothesis review only

[Scope](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/384.md) includes Dedekind zeta over every number field. More directly the [solution](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L179) `OAI.NumberTheory.GRH.generalized_riemann_hypothesis` takes any nonzero natural modulus, primitive complex character and zero outside its integer trivial zeros. The excluded sets are negative evens at modulus one, negative odds for odd characters and nonpositive evens otherwise. It concludes real part 1/2. Apply at the conductor of each inducing primitive character, including conductor one. This matches exactly the local GRH(q) definition. Omitted Euler factors can have zeros on Re s = 0, outside the open strip. In prime sums their removal costs at most one log of the cutoff per distinct prime dividing q by summing prime powers. No uniform quantitative prime estimate is itself the conclusion of Family 384.

* [GF-48, Phase 25](../phase25/grh-lambert-windows.md) uses fixed q₀ under Paper VI (H1)–(H4), growing CRT moduli qQ(N,w) for GF-22 with nonprincipal character and nonzero additive map, and every q ≤ x^ρ for Lemma F.1 with 0 < ρ < ϑ−1/2. All these zero hypotheses match. Theorem A's uniform explicit-formula error of order √x log²(2qx), planting, tail bounds and the residual P13 audit remain separate. The power threshold is strictly above 1/2.
* [GF-56, Phase 26](../phase26/external-grh-and-lambert-windows.md) uses the same fixed modulus for G2.1A and G2.2A′. The all-window √N logᶜN bound needs C > 2 or at C = 2 a fixed-word multiplier K > 4√2 C₂ φ(q₀) p₀ᵘ (and for the discrepancy-gap clause, K > 4√2 C₂ φ(q₀) p₀, Phase 26 line 191). Almost-all word counts require H/log²X → ∞. For GF-22 the growing moduli match too. With the second-moment step, writing f(X) = log log X · log log log X, G2.1B requires H ≥ √N exp(C₀ f(N)), C₀ > d/log b, and G2.2B requires H ≥ exp(C₁ f(X)), C₁ > 2d/log b. Here d is the selected character value's order. The latter uses Lemma 3.1's uniform mean square and exceptional fraction bounded by a constant times φ(q′)² log²(q′X)/Y for the rescaled length Y. The exceptional set depends on H. No simultaneous almost-all assertion or removal of the CRT barrier follows.

**Verdict.** The zero premise passes conditionally on Family 384. The remaining analytic estimates were not independently reproved. Retain **Conditional** labels and standalone unconditional estimates in [the registry](../../docs/registry/GF.toml).

## 6. Finite certificate

[Exact script](../../scripts/phase64_add2_curve_periods_astra.py) run with `python -I -B` and `python -I -B -O` on Windows. Both exited 0 with empty stderr and byte-identical stdout. It encloses both constants by taking 24 extra full rows and bounding the last scaled tail by one. Endpoint checks certify floors and affine residual bounds. Every pair of starts in the 128-symbol prefixes is compared, including overlaps. For every length 1–128, first repeats from word sets agree with those from pair lengths. Counts below are prefix counts only.

| Prefix | Longest repeat | Distinct words of lengths 1 through 6 |
|---|---:|---|
| π base 16 | 3 | 16, 98, 125, 125, 124, 123 |
| π signed BBP | 3 | 17, 101, 124, 125, 124, 123 |
| ln 2 base 4 | 9 | 4, 16, 53, 97, 115, 118 |
| ln 2 signed Taylor | 9 | 6, 21, 62, 101, 115, 117 |
| π binary | 10 | 2, 4, 8, 16, 32, 54 |
| ln 2 binary | 12 | 2, 4, 8, 16, 32, 56 |

The binary common maximum is 13. The duplication check pairs 200 terms against 100 and also compares equal cutoffs for s = 1,2,3. For the endpoint, integrating the 160-term geometric expansion in (1−t)/2 of 1/(1+t) against −log²(t)/2 gives the alternating value with error ≤ 2⁻¹⁶⁰. Independently, Euler–Maclaurin for the ζ(3) tail from 128 through the B₃₂ correction has error at most the magnitude of that correction by the periodic Bernoulli bound |B₃₂({t})| ≤ |B₃₂| (absolute Fourier series). The combined rational interval contains zero with radius below 10⁻⁴⁵. These measurements establish no asymptotic claim.
