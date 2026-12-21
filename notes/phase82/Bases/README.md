# Phase 82 · Package F1 — Pisot separation, factorial nonsquare family, primary-source dossiers

Scope: Wave 1, package F1. Base commit `464dd94ba8af0211262d246bb9f5babe14c28a72` (tree `2dd2e96fe4ac168cc94969c15735370463f939a2`). Everything is in this folder; no file outside it was touched, no benchmark status changed, no registry entry added.

**Evidence labels** used below: `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. A `Paper proof` here is a written argument whose finite identities are replayed by [check_bases82.py](check_bases82.py); it is not Lean-checked. **Cross-model review is not independent human peer review**: nothing in this note has been refereed, and the Phase 82 proofs (especially the cube upper bound in F1b) are new.

Files: [check_bases82.py](check_bases82.py) (stdlib Python, zero `assert` statements, 7722 exact checks), [inputs.json](inputs.json), [expected_output.txt](expected_output.txt) (LF, 112 lines), [.gitattributes](.gitattributes) (forces LF).

## 0. Claims at a glance

| Id | Claim | Label |
|---|---|---|
| F1a-1 | Power separation of degree d: for β>1 an algebraic integer of degree d dominant over its conjugates, x∉ℚ(β) implies ‖qβⁿx‖ ≥ 1/(H·Q^d) for all q ≤ Q at some n ≥ N, with H = 1+Σ|cᵢ| | Paper proof + Finite certificate |
| F1a-2 | Greedy-orbit separation of degree d (no Pisot hypothesis): non-terminating greedy orbit has ‖qTⁿx‖ ≥ 1/(C_orb·Q^{2d−1}) at some n ≥ N, with explicit conjugate-norm constant C_orb | Paper proof + Finite certificate |
| F1a-3 | Constants: golden 1/(3Q²), 1/(7Q³); Tribonacci 1/(4Q³), 1/(18Q⁵); Tetranacci 1/(5Q⁴), 1/(41Q⁷) (plus 1+√2, 1+√3, plastic) | Paper proof + Finite certificate |
| F1a-4 | The power form is sharp in kind: for Pisot β and x∈ℚ(β) it fails for Q ≥ denominator of x | Paper proof + Finite certificate |
| F1a-5 | The tempting linear threshold 1/((1+β)Q) is false for periodic controls (golden, 1+√2, Tribonacci 4-cycle at 1/2, Tetranacci 5-cycle); terminating points exist in every base | Finite certificate |
| F1b-1 | μ_sq(x²)=3 for every base b ≥ 2 and every lacunary position set with nₖ₊₁/nₖ→∞ (includes c·k!) | Paper proof + Finite certificate |
| F1b-2 | Same exponent 3 for the cubic family x³ (lacunary, nₖ₊₁/nₖ→∞) | Paper proof (new, unreviewed) + Finite certificate |
| F1b-3 | Exponent for x^r, r ≥ 4, and for geometric growth nₖ=θᵏ: upper bound not closed (lower bound 3θ/(θ+2) only) | Open |
| F1c-1 | Bruiltet (2002) statements for Γ(1/4), Γ(1/3) read from the source; Corollary is threshold-only, Theorem B′ is uniform with a far worse exponent | External input (read) |
| F1c-2 | Waldschmidt (1978) measures for e^π and 2^√2 read from the source | External input (read) |
| F1c-3 | Explicit absolute onsets of binary transitions: ≈10^18 (e^π), ≈10^20 (2^√2), ≈10^401 (Γ(1/4)), ≈10^409 (Γ(1/3)); counts only Ω(log N/log log N) | Paper proof from External input + Finite certificate |
| F1c-4 | First missing estimate for each constant (§5.5) | Open |

## 1. F1a — degree-dependent Pisot separation

### 1.1 Setting

Let β>1 be an algebraic integer of degree d ≥ 2 with minimal polynomial P(x) = x^d − c₁x^{d−1} − … − c_d, c_d ≠ 0, and suppose every other root has modulus < β (*dominance*; automatic for Pisot numbers). Put H = 1 + |c₁| + … + |c_d|. For real t, ‖t‖ is the distance to the nearest integer. Tested bases: golden (x²−x−1, H=3), 1+√2 (H=4), 1+√3 (a non-unit; H=5), plastic (x³−x−1, H=3), Tribonacci (H=4), Tetranacci (H=5).

### 1.2 Power form (Paper proof)

**Theorem A.** If x ∉ ℚ(β), then for every Q ≥ 1 and N there is n ≥ N with ‖qβⁿx‖ ≥ 1/(H·Q^d) for **every** integer 1 ≤ q ≤ Q.

*Proof.* Put δ = 1/(HQ^d) and suppose the contrary: for every n ≥ N there are qₙ ≤ Q and an integer aₙ with eₙ = qₙβⁿx − aₙ, |eₙ| < δ. Fix n, set Π = qₙ·qₙ₊₁⋯qₙ₊d and
J = (Π/qₙ₊d)aₙ₊d − Σᵢ cᵢ(Π/qₙ₊d₋ᵢ)aₙ₊d₋ᵢ ∈ ℤ.
Substituting aₘ = qₘβᵐx − eₘ and using βⁿ⁺ᵈ = Σcᵢβⁿ⁺ᵈ⁻ⁱ, the x-terms cancel and J is a signed combination of the eₘ with coefficients Π/qₘ ≤ Q^d and weights 1, |c₁|, …, |c_d|. So |J| < HQ^dδ = 1 and J = 0. Dividing by Π: the rational sequence rₙ = aₙ/qₙ satisfies the recurrence of P for all n ≥ N. Since P is irreducible, rₙ = Tr_{ℚ(β)/ℚ}(θβⁿ) for a unique θ ∈ ℚ(β) (nondegenerate trace form). Dominance gives rₙ/βⁿ → θ (identity embedding), while βⁿx − rₙ = eₙ/qₙ is bounded, so x = lim rₙ/βⁿ = θ ∈ ℚ(β). ∎

The finite identity (the combination J, its coefficient bound, the strict inequality |J| < 1) is replayed on 150 random instances per base (check **P2**).

**Sharpness in kind** (Paper proof; check **P5**). If β is Pisot and x = u/D ∈ ℚ(β), the trace Tr(Dβⁿx) is an integer and ‖Dβⁿx‖ ≤ Σ|conjugates|ⁿ → 0. So no bound of the form 1/(HQ^d) can hold for Q ≥ D(x); the hypothesis x∉ℚ(β) cannot be dropped. The checker certifies ‖Dβⁿx‖ < 1/(HD^d) for all n in the tested window for x = 1/2 and x = β/3 (β/5 for Tetranacci) in every base.

### 1.3 Greedy-orbit form (Paper proof)

Let Tx = βx − ⌊βx⌋ on [0,1), digits tₙ = ⌊βTⁿx⌋ ∈ {0,…,M−1}, M = ⌊β⌋+1. Let β₂,…,β_d be the other conjugates and put

K_i = max(M, |β_i|, |M − β_i|),  C_orb = (1+β)·K₂⋯K_d.

If Re βᵢ ≤ 0 for all i ≥ 2 then Kᵢ = |M−βᵢ| and C_orb = (1+β)·P(M)/(M−β). (Check **P0** certifies Pisot-ness and Re βᵢ < 0 by exact Routh counts, on the Cayley transform where needed, with a (x+1) multiplication for the plastic number whose Routh array is singular.)

**Theorem B.** Let β be any algebraic integer >1 of degree d ≥ 2 (no dominance assumption). If x ∈ [0,1) has infinitely many nonzero greedy digits, then for every Q ≥ 1 and N there is n ≥ N with ‖qTⁿx‖ ≥ 1/(C_orb·Q^{2d−1}) for every 1 ≤ q ≤ Q.

*Proof.* Put δ = 1/(C_orb Q^{2d−1}) and suppose the contrary; choose qₙ ≤ Q, integer aₙ ∈ [0,qₙ], with Tⁿx = (aₙ+eₙ)/qₙ, |eₙ| < δ, for all n ≥ N. Take n ≥ N with tₙ ≥ 1. From Tⁿ⁺¹x = βTⁿx − tₙ,
A − βB = −qₙeₙ₊₁ + βqₙ₊₁eₙ, A = qₙaₙ₊₁ + tₙqₙqₙ₊₁, B = qₙ₊₁aₙ
(exact identity, check **P3**). Then 0 ≤ B ≤ Q², 0 ≤ A ≤ MQ², (A,B) ≠ (0,0) since A ≥ qₙqₙ₊₁ ≥ 1, and |A−βB| < (1+β)Qδ. The homogeneous norm form F(A,B) = Π_i(A − βᵢB) = A^d − Σcᵢ A^{d−i}Bⁱ is an integer, nonzero because P is irreducible of degree ≥ 2 (check **P4** factors it as (A−βB)·G(A,B) by synthetic division and tests F ≠ 0 on 624 integer pairs per base). Each |A−βᵢB| is a convex function of (A,B) on the box [0,MQ²]×[0,Q²], so its maximum is at a vertex: ≤ Q²·Kᵢ. Hence 1 ≤ |F| < (1+β)Qδ·Q^{2(d−1)}K₂⋯K_d = δ·C_orb·Q^{2d−1} = 1. Contradiction. ∎

Certified constants (check **P1**): golden 6.8541 → 7; 1+√2 11.6568 → 12; 1+√3 13.9282 → 14; plastic 17.2129 → 18; Tribonacci 17.6667 → 18; Tetranacci 40.4147 → 41.

### 1.4 Comparison: power form vs orbit form

| base | d | power threshold | orbit threshold |
|---|---|---|---|
| golden | 2 | 1/(3Q²) | 1/(7Q³) |
| 1+√2 | 2 | 1/(4Q²) | 1/(12Q³) |
| 1+√3 | 2 | 1/(5Q²) | 1/(14Q³) |
| plastic | 3 | 1/(3Q³) | 1/(18Q⁵) |
| Tribonacci | 3 | 1/(4Q³) | 1/(18Q⁵) |
| Tetranacci | 4 | 1/(5Q⁴) | 1/(41Q⁷) |

The orbit form costs one extra factor Q^{d−1} because the two-term relation between consecutive denominators is lost (Tⁿx is not a fixed multiple of βⁿx): the norm form has degree d in (A,B) and each of A, B is of size Q². The orbit form needs neither dominance nor Pisot-ness, but it produces one good n (with tₙ ≥ 1), not a density and not Parry-type normality. Whether the exponents d and 2d−1 are necessary is **Open**.

### 1.5 Finite certificates for the field ℚ(β) (check P5–P9)

All arithmetic is exact in ℚ(β) with a 320-bit enclosure of β.

* **P6.** For x = 2^{1/5} − 1 ∉ ℚ(β) the power separation 1/(HQ^d) is certified at many n ≤ 120 for Q ∈ {1,2,3,5,8}, e.g. golden Q=1: 39 values of n, last at n=117.
* **P7–P8 (periodic controls).** Points of ℚ(β)∩[0,1) with bounded coordinates are enumerated (golden 64, 1+√2 43, 1+√3 37, plastic 145, Tribonacci 80, Tetranacci 47). Their greedy orbits are terminating (golden 8, 1+√2 5, 1+√3 25, plastic 27, Tribonacci 14, Tetranacci 16) or enter a periodic cycle. For **every** non-terminating cycle c and every Q in {1,2,3,4,5,6,8,10,13,21,30}, S(c,Q) = min over points of c and q ≤ Q of ‖q·point‖ exceeds the orbit threshold of Theorem B (smallest certified S·Q^{2d−1}: golden 0.4045, 1+√2 0.2928, 1+√3 0.3333, plastic 0.4415, Tribonacci 0.3522, Tetranacci 0.4301, all at Q=1).
* **P9 (the linear threshold is false).** The threshold 1/((1+β)Q) fails on at least one cycle: golden Q=5 and Q=21 (first failing cycle has length 3), 1+√2 Q ∈ {5,6,8,30} (length 2), **Tribonacci Q ∈ {4,5,6,30} (the 4-cycle containing 1/2)**, Tetranacci Q=8 (a 5-cycle). No failure appeared in the box for 1+√3 and the plastic number; that is a measurement, not a proof of the linear bound. So the Q-exponent cannot be taken as 1 with this natural constant.
* **Terminating exceptions.** Terminating orbits have only finitely many nonzero digits, so Theorem B does not apply; they are exactly the points counted as "reach 0" in P7.

## 2. F1b — factorial-position nonsquare exponent

### 2.1 Setting

Fix b ≥ 2 and positions n₁ < n₂ < … and let x = 1 + Σₖ b^{−nₖ}, xⱼ = 1 + Σ_{k≤j} b^{−nₖ} = Uⱼ/b^{nⱼ} (Uⱼ ≡ 1 mod b), and wⱼ = Uⱼ·b^{nⱼ₊₁−nⱼ} = xⱼbⁿʲ⁺¹ ∈ ℤ. For a real y let μ_r(y) be the supremum of μ for which |y − p/q| < q^{−μ} has infinitely many solutions with p/q ∈ ℚ **not an r-th power of a rational** (r=2 is the GF-603 exponent μ_sq of Phase 81, whose value 3 for x = 1 + Σ2^{−k!}, b=2, the present result extends). The point of excluding r-th powers is that x^r itself is trivially very well approximated by its own truncations xⱼ^r; the question is what a *non*-power can do.

### 2.2 Squares: μ_sq(x²) = 3 for all b and all superexponential spacings (Paper proof)

Put rⱼ = xⱼ²·(2wⱼ+3)/(2wⱼ−1).

* **Exact identity** (check **B1**): rⱼ − xⱼ₊₁² = xⱼ²/(wⱼ²(2wⱼ−1)), so rⱼ matches x² to relative order w^{−3} (a [1/1] Padé approximation of (1+1/w)²).
* **Non-square**: (2w+3)(2w−1) = (2w+1)² − 4 lies strictly between (2w)² and (2w+1)², so (2w+3)/(2w−1) is not a rational square; since xⱼ² is a rational square, neither is rⱼ.
* **Reduction**: gcd of numerator and denominator divides 3, and equals 3 only when 3|b (observed: b=3, 6 give g=3 at j=4,5,6).
* **Distance**: |x² − rⱼ| < b^{−3nⱼ₊₁} as soon as nⱼ₊₂ ≥ 3nⱼ₊₁ + 5. The denominator of rⱼ is ≈ b^{nⱼ₊₁+nⱼ}, so the exponent of rⱼ tends to 3 exactly when nⱼ/nⱼ₊₁ → 0.
* **Upper bound** (separation from the squares xⱼ² and the neighbouring landmarks, with Q′ⱼ = b^{nⱼ₊₁−2nⱼ}/8): any non-square rational has exponent ≤ 1 + (ln 2 + 2nⱼ ln b)/ln Q′ⱼ₋₁ → 3 (check **B2**: for b=2, n_k=k!, the bound decreases 6.44, 4.49, 4.02, … to 3.3334 at j=14).

Conclusion (Paper proof): **μ_sq(x²) = 3 for every b ≥ 2 and every position set with nₖ₊₁/nₖ → ∞**, in particular nₖ = c·k! (checked b=2,3,6,10 with c=1; b=2 with c=2; b=7 with c=3). Check B1 gives the lower-bound exponents of rⱼ at j=4,5,6 for b=2, n_k=k!: 2.1198, 2.2457, 2.3326 (they converge to 3 only as j → ∞).

For geometric growth nₖ = θᵏ the same rⱼ gives only the lower bound 3θ/(θ+2) (θ=5: 15/7 ≈ 2.1428, check **B1**, matched exactly at j=6), and the separation upper bound stalls at 4.3334 (**B2**). The exponent for θ-geometric positions is **Open**.

### 2.3 Cubes (Paper proof, new)

Put r′ⱼ = xⱼ³(wⱼ+2)/(wⱼ−1), the [1/1] Padé of (1+1/w)³.

* **Exact identity** (check **B3**): r′ⱼ − xⱼ₊₁³ = xⱼ³(2wⱼ+1)/(wⱼ³(wⱼ−1)).
* **Non-cube**: (w+2)(w−1)² lies strictly between (w−1)³ and w³.
* **Reduction**: gcd divides 6 (gcd(w+2, w−1) | 3 and gcd(w+2, b^{3nⱼ}) | 2).
* **Distance**: |x³ − r′ⱼ| < 3b^{−3nⱼ₊₁} once nⱼ₊₂ ≥ 3nⱼ₊₁ + 6. Lower bound: exponent → 3.
* **Upper bound μ_cube(x³) ≤ 3.** The naive separation bound is 1 + r = 4; the true value is obtained by a continued-fraction gap argument around the landmark sⱼ = xⱼ³ and r′ⱼ. With y − sⱼ < 24b^{−nⱼ₊₁}, Q′ⱼ = b^{nⱼ₊₁−3nⱼ}/48 and q_m(r′ⱼ) ≥ b^{3nⱼ+nⱼ₊₁}/12: **I.** denominators in [b^{1.5nⱼ}, Q′ⱼ]: separation from the cube sⱼ gives exponent ≤ 3+o(1); **II.** (Q′ⱼ, q_m(r′ⱼ)): the gap bound 1/(q_k(q_k+q_{k+1})) with the next convergent denominator ≤ Q* gives ≤ 3 (needs Q′² ≥ 2Q*); **III.** [q_m, b^{1.5nⱼ₊₁}): only r′ⱼ itself (exponent < 3) and non-convergents (≤ 2+ε), the next convergent having denominator ≥ b^{2nⱼ₊₁−3nⱼ}/288. The three integer inequalities used — (I) 2nⱼ₊₁−9nⱼ ≥ 2⌈log_b 48⌉, (II) nⱼ₊₁−9nⱼ ≥ ⌈log_b 9216⌉, (III) nⱼ₊₁−6nⱼ ≥ max(2⌈log_b 288⌉, ⌈log_b 48⌉) — are verified in check **B4** for nₖ = c·k! (b=2,3,10; first valid j = 9, and for every j ∈ [9,39]).
* This upper-bound argument is new and has only been checked by me; a referee should check Range II in particular.

Conclusion: μ_cube(x³) = 3 for lacunary nₖ₊₁/nₖ → ∞ (Paper proof, unreviewed). The lower-bound exponents of r′ⱼ at j=4,5,6 (b=2, k!) are 1.8684, 2.0018, 2.0998 (below 3, converging as j→∞).

### 2.4 Is 3 universal? Mechanism and the open range

The exact-reciprocal property 1/uⱼ = wⱼ ∈ ℤ holds for **any** single-power-per-term lacunary x, so the Padé identities do not use factorials; what the proof needs is superexponential spacing (nₖ₊₁/nₖ → ∞), not k!. The base b and the multiplier c enter only through gcd's dividing 3 or 6 and through the finite onset j. The [1/1] Padé heuristic for x^r gives order w^{−3} for every r ≥ 2, suggesting μ_r = 3 for all r ≥ 2, but the separation/gap-window inequalities for r = 4 and r ≥ 5 have not been closed: **Open**. The answer to the F1b question is therefore: **3 does not shift with b, with a sparse multiplier c, or with r = 3; it is a property of superexponential lacunarity, and it can only move for slower (geometric) spacing, where the lower bound 3θ/(θ+2) is the only proved statement.**

### 2.5 Finite measurement (check B5; not a proof)

For the proxy s₇ = x₇³ (b=2, nₖ=k!) the continued fraction has 7538 partial quotients; the convergents with partial quotient ≥ 2⁴⁰ are the cube s₆ (proxy exponent 2.331), r′₆ (non-cube, 2.099) and an echo at q ≈ 2^{12243} (non-cube, 2.058). The largest non-cube proxy exponent is 2.0999; the proved limit of r′ⱼ is 3, which a finite truncation at j=7 cannot show.

## 3. F1c — primary-source dossiers

Convention: **threshold-only** means a lower bound |ξ − p/q| > f(q) valid only when the height h(p/q) exceeds an absolute onset; **uniform** means valid for every rational (finite onset absorbed in the constant). *Read* means I opened the source and read the stated passage; *UNVERIFIED* means not read, cited only by title.

### 3.1 BC-19 Γ(1/4), BC-20 Γ(1/3)

* **Bruiltet, Acta Arith. 104.3 (2002), 243–281** — *read* (PDF from the publisher server `impan.pl`; the DOI string 10.4064/aa104-3-3 came from a search result and was not independently checked).
  * Height convention (§1.1): h = absolute logarithmic Weil height; for reduced p/q, h = log max(|p|, q).
  * **Corollary (p. 244), threshold-only**: h(p/q) ≥ 10^75 ⇒ |Γ(1/4) − p/q| > (1/(qe))^{10^143}; h(p/q) ≥ 10^79 ⇒ |Γ(1/3) − p/q| > (1/(qe))^{10^151}. The proof (§5.4) shows the onset comes from μ/T ≥ 10^75; nothing is claimed below it.
  * **Theorem A′**: log(|Γ(1/4) − α₁| + |π − α₂|) > −10^30 (h + log(1+d)) d^{3/2} √log(1+d), and 10^32 for Γ(1/3).
  * **Theorem B′, uniform**: for non-constant P ∈ ℤ[X,Y] of degree d and height H, log|P(π, Γ(1/4))| > −10^{326}(log H + d log(1+d)) d² (log(1+d))², and 10^{330} for Γ(1/3). Specializing P = qY − p gives |Γ − p/q| > (1/q)(2H)^{−c} with c = 10^{326}(ln 2)² ≈ 4.80·10^{325} (Γ(1/4)) and 10^{330}(ln 2)² (Γ(1/3)), H = max(|p|,q): a uniform finite irrationality measure with a much worse exponent than the Corollary. (Check **C1**.) This resolves the Phase 81 note "uniform form unverified": the corollary is threshold-only; the uniform form is Theorem B′.
* **Philippon, Acta Arith. 88.2 (1999), 113–127** — *read* (Theorem 1, Corollary 2). Theorem 1 has an **unspecified absolute constant c**: |P(π/ω, η/ω)| > exp(−c⁵(log H(P) + d_P log d_P) d_P²) and a distance form exp(−c(h + log d)d^{3/2}); Corollary 2 gives the same type of lower bound for P(π, Γ(1/4)), P(π, Γ(1/3)), hence neither number is Liouville. No explicit constant: it cannot be used for numerical onsets.
* **Waldschmidt, arXiv:math/0312440v2** (Moscow Math. J. 4, 2004) — *read* §2.3 and Conjecture 4.15: asserts the existence of constants for Γ(1/4) via Philippon, and that no proof is known that e^π is not Liouville.
* **Nesterenko–Waldschmidt, arXiv:math/0002047** (Mat. Zapiski 2, 1996) — *read*: Theorem 1 is a simultaneous measure for (θ, e^θ); Theorems 2–6 concern π, log 2, e^α, log α. There is no measure for e^π alone and none for Γ(1/4), Γ(1/3).
* **arXiv:2611.01711** (Giraudin; 1 Nov 2026, unrefereed) — *abstract and Theorem 1 read only*: μ(Γ(1/4)) ≤ 3.24·10^{26} (threshold h ≥ 5.4·10^7), μ(Γ(1/3)) ≤ 1.74·10^{26} (h ≥ 4.7·10^7). It says Bruiltet's is the only published individual bound. **UNVERIFIED**: its proof and ancillary verifier were not checked; `External input`, never used for a status.

### 3.2 BC-14 e^π, BC-15 2^√2

* **Waldschmidt, J. Austral. Math. Soc. A 25 (1978), 445–465, "Transcendence measures for exponentials and logarithms"** — *read* from page images, pp. 446, 456–459.
  * **p. 456**: Baker's |e^π − p/q| > q^{−C₁₈ log log q} (q ≥ 3), with W1978 deducing C₁₈ ≤ 2^{60}; the text reads |e^π − p/q| > exp{−2^{60}(log q)(log log q)}, valid for q > (e^π+1)² and, by the continued fraction e^π = [23,7,9,3,1,1,591,…], also for 3 ≤ q < 583 (check **C8**: (e^π+1)² = 582.773). *I did not re-derive the deduction C₁₈ ≤ 2^{60}.*
  * **Theorem 4.1** (approximation measure for e^π): 2^{59}N²(log M)(log log M + log N)(1+log N). **Corollary 4.2**: transcendence measure 2^{60}N²(log H + log N)(log log H + log N)(1+log N). Fig. 2 lists Cijsouw and Choodnovsky claims for other ranges, second-hand only.
  * **Theorem 4.6** (approximation measure for α^β): C₂₂(β, log α)·N³(log M)(log log M + log N)⁴(log log M)^{−3}(1+log N)^{−2}; at N=1 this is C₂₂ log M log log M for M ≥ 16 and |α^β − ξ| ≤ |α^β|/3. The measure of p/q is max(|p|,q).
  * **Explicit C₂₂ (p. 458)**: 6·2^{53}d⁴V(1+|β log α|)(1+h(β)+log V+log d+|β log α|)(1+log V+log d), with d = [ℚ(α,β):ℚ], V = 1+h(α)+|log α|. For 2^√2 (check **C11**): C₂₂ ≈ 4.0734·10^{19} (≈ 2^{65.14}). The theorem statement itself prints no numeric C.
* All e^π and 2^√2 bounds are **uniform in the sense of a finite explicit onset** but are *not* of the form q^{−μ}: there is the factor log log q.

### 3.3 Everything not read — **UNVERIFIED**

Cijsouw 1972 thesis and 1974 papers (cited second-hand through W1978); Waldschmidt 2000 (*Diophantine Approximation on Linear Algebraic Groups*) Chapter 9; Matveev 2000; Baker's original [B]; Chudnovsky 1976; Philibert; Reyssat; Nesterenko 1996 (Mat. Sb.) on algebraic independence; Cohen–Zudilin arXiv:2510.00215 (located only through Giraudin's citation); and any result after 2004 for e^π or 2^√2. Heights, constants and theorem numbers for these are **not** recorded here and none was invented.

## 4. Derived transition counts (Paper proof from External input)

*Run Lemma R* (check **C0**, 160 exact synthetic instances, b ∈ {2,3,5,10}): if the digit d occupies positions n+1…n+L of ξ in base b, then |ξ − m/((b−1)bⁿ)| ≤ b^{−n−L} with m = (b−1)⌊bⁿξ⌋ + d. A long run is therefore a very good rational approximation, and an approximation measure bounds L, hence bounds the next position where the digit changes (a *transition*).

* **Γ(1/4), Γ(1/3), uniform route.** Theorem B′ bounds any run from position n+1 by L < c·n + K (K ≈ 1.55·10^{326} resp. 1.39·10^{330}); with T_k ≤ (1+c)T_{k−1} + K from T₀ = 1, log₁₀T_k for k = 1,2,3,5,10 is 326.3, 651.9, 977.6, 1629.0, 3257.4 (Γ(1/4)); 330.2, 659.9, 989.6, 1648.9, 3297.4 (Γ(1/3)) (checks C3).
* **Combined route.** Start with n₀ = ⌈10^{75}/ln 2⌉ (Γ(1/4)) or ⌈10^{79}/ln 2⌉ (Γ(1/3)); the first transition ≥ n₀ occurs below (1+c)n₀+K (log₁₀ ≈ 400.8 resp. 408.8), and afterwards T_{k+1} = μ(T_k + 1/ln 2) with μ = 10^{143} resp. 10^{151}: log₁₀T_k = 400.8, 543.8, 686.8, 972.8, 1687.8 (Γ(1/4)); 408.8, 559.8, 710.8, 1012.8, 1767.8 (Γ(1/3)) (check C4). The earlier Phase 81 guess of an absolute onset near 10^{218} is therefore replaced by **below ≈10^{401} (Γ(1/4)) and ≈10^{409} (Γ(1/3))**. Guaranteed transitions among the first N binary digits (C5): N=10^{1000}: ≥5 / ≥4 (combined), N=10^{5000}: ≥11.
* **Base 10 for Γ.** Only the run bound L < c·n + K₁₀ follows (K₁₀ ≈ 9.26·10^{325}); the threshold corollary gives no base-10 transition statement because the reduced denominator at a base-10 transition is not 10^t (C6).
* **GF-501 coefficients unchanged**: 1/(ln b ln μ) = 0.004381 and 0.001318 (Γ(1/4), b = 2, 10), 0.004149 and 0.001249 (Γ(1/3)).
* **e^π.** With C = 2^{60}: from any position n ≥ 2 the next binary transition lies below C·n·ln(n ln 2); T₁ = 2C ln(2 ln 2) and T_{k+1} = C T_k ln(T_k ln 2); log₁₀T_k (k=1,2,3,5,10,12) = 17.8, 37.5, 57.5, 98.0, 200.8, 242.3 (C9). Absolute onset ≈ 10^{18}.
* **2^√2.** From position n the next transition is below C₂₂(n ln 2 + ln 3.67)·ln(n ln 2 + ln 3.67)/ln 2 (M′ = max(16, 3.67·2ⁿ)); the closest rational with max(|p|,q) < 16 is 8/3 at distance 0.001522, so the uniform bound holds for all rationals (C12); log₁₀T_k (k=1,2,3,5,10,12) = 20.2, 41.4, 63.0, 106.7, 217.4, 262.1 (C13). Absolute onset ≈ 10^{20}.
* **What the counts are.** For e^π and 2^√2, log T_k = O(k log k), so the guaranteed number of binary transitions among the first N digits is only ≥ ln N/ln(C ln N) − O(1) = Ω(log N / log log N), never linear (C15). The unrefereed preprint 2611.01711 would shorten the Γ recursion (log₁₀T_k = 333.5, 360.0, 386.5, 413.1, 439.6 for k=1..5, Γ(1/4)) but is not used for any claim.

### 4.1 First missing estimate

* **e^π, 2^√2**: a measure of the form q^{−μ} (finite μ). The log log q factor is exactly Waldschmidt's condition B ≥ max log Aᵢ in Conjecture 4.15 of arXiv:math/0312440; removing it would give non-Liouville-ness of e^π and 2^√2. Even finite μ gives only logarithmic transition counts, because the relevant recursion is T_{k+1} ≈ T_k^μ, not linear.
* **Γ(1/4), Γ(1/3)**: a threshold-free Corollary-quality exponent (below 10^{75} height, the only available exponent is 10^{326}); and for a **linear** transition density a mechanism other than irrationality exponents, since no irrationality exponent, however small, forces linearly many transitions.

**No benchmark status for BC-14, BC-15, BC-19 or BC-20 changes.** No registry identifier is added.

## 5. Strongest objection and next test

**Strongest objection.** (i) The exponents d and 2d−1 in Theorems A and B are not shown necessary; Theorem B is a one-point existence statement, not density, and only the exponent 3 for the lacunary families is sharp. (ii) The cube upper bound (§2.3, Range II) is a new unreviewed argument; r ≥ 4 and geometric growth are open, and finite CF data at j=7 cannot test the limit. (iii) The F1c onsets (10^{18}, 10^{20}, 10^{401}, 10^{409}) are vacuous for computation; they only show the dossier mechanics. (iv) The W1978 constant 2^{60} and Bruiltet's Corollary were read from page images and PDF text; the W1978 §1 deduction was not re-derived; Cijsouw, Waldschmidt 2000 Ch. 9 and Matveev were not read, and may improve the constants.

**Next test.** (1) Add a further Padé landmark to close the gap window for r = 4 and test the r = 4 continued-fraction structure by finite measurement. (2) Test nₖ = ⌊θᵏ⌋ with θ > 4 numerically against the lower bound 3θ/(θ+2). (3) Read Cijsouw and Waldschmidt 2000 Ch. 9 for improved e^π and 2^√2 constants. (4) Enlarge the Tetranacci and plastic cycle boxes to test sharpness of the orbit constant, and search for periodic controls that make 1/(CQ^{d}) (orbit form with exponent d) fail.

## 6. Replay receipt

Checker: `python3 -I -B check_bases82.py` and `python3 -I -B -O check_bases82.py` (stdlib only, no `assert`, so `-O` changes nothing); both must print [expected_output.txt](expected_output.txt) byte-for-byte (112 lines, LF, last line `=== done: 7722 exact checks passed (zero assertion statements) ===`).

Local (Windows, Python 3.12) and **Hail** (`ssh -o BatchMode=yes hail`, Linux 7.0.0-43-generic, Python 3.14.4; files piped by `tar` into a private `mktemp -d /tmp/p82-f1-rep.XXXXXX`, removed on exit; `~/wave3b-timing` untouched; WSL not used): both modes exit 0, `cmp` identical to `expected_output.txt`. LF SHA-256 of the files at replay:

| file | SHA-256 |
|---|---|
| check_bases82.py | `fd08622a82a971d11376c936e6b2b563ce44845dc4228150e702323d52586cd8` |
| inputs.json | `c2f924e0ef1f40c1240f2af045c980098d6868d74f576a9caf0afcfdc255e7f2` |
| expected_output.txt | `b51e419f0bf3a32d1843932111ad3e793983d48fde320d322221b4ed17184291` |

The SHA-256 of this README is reported in the hand-off message, not here (it would be circular). `git ls-remote`-style cleanliness check on Hail after the run: `ls -d /tmp/p82-f1-rep.* | wc -l` printed 0.
