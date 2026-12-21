# Phase 82 · Package F1 — Pisot separation, factorial nonsquare family, primary-source dossiers

Scope: Wave 1, package F1. Base commit `464dd94ba8af0211262d246bb9f5babe14c28a72` (tree `2dd2e96fe4ac168cc94969c15735370463f939a2`). Everything is in this folder; no file outside it was touched, no benchmark status changed, no registry entry added. **Wave 3 repair** (base `198ddf793864dec303569727bf97ba169ad66b9a`, tree `cf7b8337a5088ab16f4ce0c21eabc4c76f9f2146`): this folder was repaired against [reviews/phase82/F1-review.md](../../../reviews/phase82/F1-review.md); every finding and its disposition is itemized in the Repair Log, §7. The same restrictions hold: no file outside this folder, no benchmark status and no registry entry changed.

**Evidence labels** used below: `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. A `Paper proof` here is a written argument whose finite identities are replayed by [check_bases82.py](check_bases82.py); it is not Lean-checked. **Cross-model review is not independent human peer review**: nothing in this note has been refereed, and the Phase 82 proofs (especially the cube upper bound in F1b) are new.

Files: [check_bases82.py](check_bases82.py) (stdlib Python, zero `assert` statements, 7930 successful `require` calls, exact and display-level, see §6), [inputs.json](inputs.json), [expected_output.txt](expected_output.txt) (LF, 112 lines), [.gitattributes](.gitattributes) (forces LF).

## 0. Claims at a glance

| Id | Claim | Label |
|---|---|---|
| F1a-1 | Power separation of degree d: for β>1 an algebraic integer of degree d dominant over its conjugates, x∉ℚ(β) implies ‖qβⁿx‖ ≥ 1/(H·Q^d) for all q ≤ Q at some n ≥ N, with H = 1+Σ|cᵢ| | Paper proof + Finite certificate |
| F1a-2 | Greedy-orbit separation of degree d (no Pisot hypothesis): non-terminating greedy orbit has ‖qTⁿx‖ ≥ 1/(C_orb·Q^{2d−1}) at some n ≥ N, with explicit conjugate-norm constant C_orb | Paper proof + Finite certificate |
| F1a-3 | Constants: golden 1/(3Q²), 1/(7Q³); Tribonacci 1/(4Q³), 1/(18Q⁵); Tetranacci 1/(5Q⁴), 1/(41Q⁷) (plus 1+√2, 1+√3, plastic) | Paper proof + Finite certificate |
| F1a-4 | The power form is sharp in kind: for Pisot β and x∈ℚ(β) it fails for Q ≥ denominator of x | Paper proof + Finite certificate |
| F1a-5 | The tempting linear threshold 1/((1+β)Q) is false for periodic controls (golden, 1+√2, Tribonacci 4-cycle at 1/2, Tetranacci 5-cycle); terminating points exist in every base | Finite certificate |
| F1b-1 | μ_sq(x²)=3 for every base b ≥ 2 and every lacunary position set with nₖ₊₁/nₖ→∞ (includes c·k!) | Paper proof + Finite certificate |
| F1b-2 | Same exponent 3 for the cubic family x³ (lacunary, nₖ₊₁/nₖ→∞); the full three-range proof, including the Range II denominator bound D∗ⱼ and the Legendre step that makes the Padé landmark a convergent, is written in §2.3 | Paper proof (new; Wave 3 repair; not human-refereed) + Finite certificate |
| F1b-3 | Exponent for x^r, r ≥ 4, and for geometric growth nₖ=θᵏ: upper bound not closed. Proved here: the square lower bound 3θ/(θ+2) for integer θ ≥ 3 only | Open (lower bound: Paper proof) |
| F1c-1 | Bruiltet (2002) statements for Γ(1/4), Γ(1/3) read from the source; Corollary is threshold-only, Theorem B′ is uniform with a far worse exponent | External input (read) |
| F1c-2 | Waldschmidt (1978) measures for e^π and 2^√2 read from the source | External input (read) |
| F1c-3 | Explicit absolute onsets of binary transitions, from the corrected recurrences Tₖ₊₁ = F(Tₖ): ≈10^18 (e^π), ≈10^20 (2^√2), ≈10^401 (Γ(1/4)), ≈10^409 (Γ(1/3)); counts only Ω(log N/log log N) for e^π, 2^√2 | Paper proof from External input + Finite certificate (recurrence values are displays) |
| F1c-4 | First missing estimate for each constant (§4.1) | Open |

## 1. F1a — degree-dependent Pisot separation

### 1.1 Setting

Let β>1 be an algebraic integer of degree d ≥ 2 with minimal polynomial P(x) = x^d − c₁x^{d−1} − … − c_d, c_d ≠ 0, and suppose every other root has modulus < β (*dominance*; automatic for Pisot numbers). Put H = 1 + |c₁| + … + |c_d|. For real t, ‖t‖ is the distance to the nearest integer. Tested bases: golden (x²−x−1, H=3), 1+√2 (H=4), 1+√3 (a non-unit; H=5), plastic (x³−x−1, H=3), Tribonacci (H=4), Tetranacci (H=5).

### 1.2 Power form (Paper proof)

**Theorem A.** If x ∉ ℚ(β), then for every Q ≥ 1 and N there is n ≥ N with ‖qβⁿx‖ ≥ 1/(H·Q^d) for **every** integer 1 ≤ q ≤ Q.

*Proof.* Put δ = 1/(HQ^d) and suppose the contrary: for every n ≥ N there are qₙ ≤ Q and an integer aₙ with eₙ = qₙβⁿx − aₙ, |eₙ| < δ. Fix n, set Π = qₙ·qₙ₊₁⋯qₙ₊d and
J = (Π/qₙ₊d)aₙ₊d − Σᵢ cᵢ(Π/qₙ₊d₋ᵢ)aₙ₊d₋ᵢ ∈ ℤ.
Substituting aₘ = qₘβᵐx − eₘ and using βⁿ⁺ᵈ = Σcᵢβⁿ⁺ᵈ⁻ⁱ, the x-terms cancel and J is a signed combination of the eₘ with coefficients Π/qₘ ≤ Q^d and weights 1, |c₁|, …, |c_d|. So |J| < HQ^dδ = 1 and J = 0. Dividing by Π: the rational sequence rₙ = aₙ/qₙ satisfies the recurrence of P for all n ≥ N. Since P is irreducible, rₙ = Tr_{ℚ(β)/ℚ}(θβⁿ) for a unique θ ∈ ℚ(β) (nondegenerate trace form). Dominance gives rₙ/βⁿ → θ (identity embedding), while βⁿx − rₙ = eₙ/qₙ is bounded, so x = lim rₙ/βⁿ = θ ∈ ℚ(β). ∎

The finite identity (the combination J, its coefficient bound, the strict inequality |J| < 1) is replayed on 150 random instances per base (check **P2**).

**Sharpness in kind** (Paper proof; check **P5**). Let β be Pisot and x ∈ ℚ(β). Since ℚ(β) = ℚ[β], there is an integer D ≥ 1 with u = Dx = u₀ + u₁β + … + u_{d−1}β^{d−1} ∈ ℤ[β], uᵢ ∈ ℤ. Write σ₂, …, σ_d for the other embeddings of ℚ(β); the conjugate of the cleared element is σᵢ(u) = Σⱼ uⱼβᵢʲ, with the coefficients uⱼ of u (not of x), and Tr(uβⁿ) = uβⁿ + Σ_{i≥2} σᵢ(u)βᵢⁿ ∈ ℤ. Hence ‖Dβⁿx‖ ≤ Σ_{i≥2} |σᵢ(u)|·|βᵢ|ⁿ → 0, because every |βᵢ| < 1. For each fixed Q ≥ D the choice q = D is then eventually below 1/(HQ^d), so for large N no n ≥ N has all q ≤ Q separated, and the hypothesis x ∉ ℚ(β) cannot be dropped in Theorem A. The checker certifies ‖Dβⁿx‖ < 1/(HD^d) for every n in the terminal window [n₀, 160] printed in P5 (n₀ depends on the base and on x), for x = 1/2 and x = β/3 (β/5 for Tetranacci) in every base; the "eventually" statement is the paper argument above, not a finite check.

### 1.3 Greedy-orbit form (Paper proof)

Let Tx = βx − ⌊βx⌋ on [0,1), digits tₙ = ⌊βTⁿx⌋ ∈ {0,…,M−1}, M = ⌊β⌋+1. Let β₂,…,β_d be the other conjugates and put

K_i = max(M, |β_i|, |M − β_i|),  C_orb = (1+β)·K₂⋯K_d.

If Re βᵢ ≤ 0 for all i ≥ 2 then Kᵢ = |M−βᵢ| and C_orb = (1+β)·P(M)/(M−β). (Check **P0** certifies Pisot-ness and Re βᵢ < 0 by exact Routh counts, on the Cayley transform where needed, with a (x+1) multiplication for the plastic number whose Routh array is singular.)

**Theorem B.** Let β be any algebraic integer >1 of degree d ≥ 2 (no dominance assumption). If x ∈ [0,1) has infinitely many nonzero greedy digits, then for every Q ≥ 1 and N there is n ≥ N with ‖qTⁿx‖ ≥ 1/(C_orb·Q^{2d−1}) for every 1 ≤ q ≤ Q.

*Proof.* Put δ = 1/(C_orb Q^{2d−1}) and suppose the contrary; choose qₙ ≤ Q, integer aₙ ∈ [0,qₙ], with Tⁿx = (aₙ+eₙ)/qₙ, |eₙ| < δ, for all n ≥ N. Take n ≥ N with tₙ ≥ 1. From Tⁿ⁺¹x = βTⁿx − tₙ,
A − βB = −qₙeₙ₊₁ + βqₙ₊₁eₙ, A = qₙaₙ₊₁ + tₙqₙqₙ₊₁, B = qₙ₊₁aₙ
(exact identity, check **P3**). Then 0 ≤ B ≤ Q², 0 ≤ A ≤ MQ², (A,B) ≠ (0,0) since A ≥ qₙqₙ₊₁ ≥ 1, and |A−βB| < (1+β)Qδ. The homogeneous norm form F(A,B) = Π_i(A − βᵢB) = A^d − Σcᵢ A^{d−i}Bⁱ is an integer, nonzero because P is irreducible of degree ≥ 2 (check **P4** factors it as (A−βB)·G(A,B) by synthetic division and tests F ≠ 0 on 624 integer pairs per base). Each |A−βᵢB| is a convex function of (A,B) on the box [0,MQ²]×[0,Q²], so its maximum is at a vertex: ≤ Q²·Kᵢ. Hence 1 ≤ |F| < (1+β)Qδ·Q^{2(d−1)}K₂⋯K_d = δ·C_orb·Q^{2d−1} = 1. Contradiction. ∎

**Which index is good.** The contradiction uses one n ≥ N with tₙ ≥ 1 and shows that the two orbit points Tⁿx and Tⁿ⁺¹x cannot both be within δ of rationals of denominator ≤ Q. So for each such n at least one of the two is good: there is m ∈ {n, n+1}, m ≥ N, with ‖qT^m x‖ ≥ δ for every q ≤ Q. The digit t_m at the good index need not be nonzero (the second point Tⁿ⁺¹x may be the good one), and the argument does not give a density of good indices.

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

The orbit form costs one extra factor Q^{d−1} because the two-term relation between consecutive denominators is lost (Tⁿx is not a fixed multiple of βⁿx): the norm form has degree d in (A,B) and each of A, B is of size Q². The orbit form needs neither dominance nor Pisot-ness, but it produces one good index m ≥ N (one of two adjacent orbit states next to a nonzero digit; the digit at m itself may be zero), not a density and not Parry-type normality. Whether the exponents d and 2d−1 are necessary is **Open**.

### 1.5 Finite certificates for the field ℚ(β) (check P5–P9)

All arithmetic is exact in ℚ(β) with a 320-bit enclosure of β.

* **P6.** For x = 2^{1/5} − 1 ∉ ℚ(β) the power separation 1/(HQ^d) is certified at many n ≤ 120 for Q ∈ {1,2,3,5,8}, e.g. golden Q=1: 39 values of n, last at n=117.
* **P7–P8 (periodic controls).** Points of ℚ(β)∩[0,1) with bounded coordinates are enumerated (golden 64, 1+√2 43, 1+√3 37, plastic 145, Tribonacci 80, Tetranacci 47). Their greedy orbits are terminating (golden 8, 1+√2 5, 1+√3 25, plastic 27, Tribonacci 14, Tetranacci 16) or enter a periodic cycle. For **every** non-terminating cycle c and every Q in {1,2,3,4,5,6,8,10,13,21,30}, S(c,Q) = max over the points z of c of min over 1 ≤ q ≤ Q of ‖qz‖ (the statistic in Theorem B: one good point of the cycle suffices; the minimum over the points of a cycle would vanish on every cycle through 1/2 once Q ≥ 2) exceeds the orbit threshold of Theorem B (smallest certified S·Q^{2d−1}: golden 0.4045, 1+√2 0.2928, 1+√3 0.3333, plastic 0.4415, Tribonacci 0.3522, Tetranacci 0.4301, all at Q=1).
* **P9 (the linear threshold is false).** The threshold 1/((1+β)Q) fails on at least one cycle: golden Q=5 and Q=21 (first failing cycle has length 3), 1+√2 Q ∈ {5,6,8,30} (length 2), **Tribonacci Q ∈ {4,5,6,30} (the 4-cycle containing 1/2)**, Tetranacci Q=8 (a 5-cycle). No failure appeared in the coordinate box, for the eleven Q values listed, for 1+√3 and the plastic number; that is a measurement, not a proof of the linear bound. So the Q-exponent cannot be taken as 1 with this natural constant.
* **Terminating exceptions.** Terminating orbits have only finitely many nonzero digits, so Theorem B does not apply; they are exactly the points counted as "reach 0" in P7.

## 2. F1b — factorial-position nonsquare exponent

### 2.1 Setting

Fix b ≥ 2 and positions n₁ < n₂ < … and let x = 1 + Σₖ b^{−nₖ}, xⱼ = 1 + Σ_{k≤j} b^{−nₖ} = Uⱼ/b^{nⱼ} (Uⱼ ≡ 1 mod b), and wⱼ = Uⱼ·b^{nⱼ₊₁−nⱼ} = xⱼbⁿʲ⁺¹ ∈ ℤ. For a real y let μ_r(y) be the supremum of μ for which |y − p/q| < q^{−μ} has infinitely many solutions with p/q ∈ ℚ **not an r-th power of a rational** (r=2 is the GF-603 exponent μ_sq of Phase 81, whose value 3 for x = 1 + Σ2^{−k!}, b=2, the present result extends). The point of excluding r-th powers is that x^r itself is trivially very well approximated by its own truncations xⱼ^r; the question is what a *non*-power can do.

### 2.2 Squares: μ_sq(x²) = 3 for all b and all superexponential spacings (Paper proof)

Put rⱼ = xⱼ²·(2wⱼ+3)/(2wⱼ−1).

* **Exact identity** (check **B1**): rⱼ − xⱼ₊₁² = xⱼ²/(wⱼ²(2wⱼ−1)), so rⱼ matches x² to relative order w^{−3} (a [1/1] Padé approximation of (1+1/w)²).
* **Non-square**: (2w+3)(2w−1) = (2w+1)² − 4 lies strictly between (2w)² and (2w+1)², so (2w+3)/(2w−1) is not a rational square; since xⱼ² is a rational square, neither is rⱼ.
* **Reduction** (needs nⱼ₊₁ − nⱼ ≥ 2): Uⱼ is coprime to b(2w−1) because 2w−1 ≡ −1 mod Uⱼ, and 2w+3 is coprime to 2w−1 (their gcd divides 4 and 2w−1 is odd). A prime of b that divides 2w+3 divides 3, since w ≡ 0 mod b. If 3 | b and nⱼ₊₁ − nⱼ ≥ 2 then 9 | w, so v₃(2w+3) = 1 and the gcd of numerator and denominator is exactly 3; otherwise it is 1 (observed: b=3, 6 give g=3 at j=4,5,6). Without the spacing condition the gcd can be larger: b=3, (n₁,n₂)=(1,2) gives the raw fraction 432/207 with gcd 9.
* **Distance and denominator.** Write n=nⱼ, s=nⱼ₊₁, v=nⱼ₊₂, t=b^{−s}, so x−xⱼ ≤ 2t. The identity gives rⱼ − xⱼ₊₁² = t³/(2xⱼ − t), which lies in (t³/4, (2/3)t³); the square tail satisfies 0 < x² − xⱼ₊₁² < 8b^{−v} ≤ t³/4 when v ≥ 3s+5. Hence 0 < rⱼ − x² < t³ = b^{−3s}, and the difference is asymptotic to t³/(2x) when v−3s → ∞. The unreduced denominator b^{2n}(2w−1) has size b^{s+2n} (not b^{s+n}); after the gcd ≤ 3 the reduced denominator lies in [b^{s+2n}/3, 4b^{s+2n}], so the exponent of rⱼ is at least (3s ln b − O(1))/((s+2n) ln b + O(1)), which tends to 3 exactly when n/s → 0.
* **Upper bound.** Eventually x < 2 (the positions are distinct, so Σ b^{−nₖ} < 1) and (x−xⱼ)/t → 1, so 0 < x² − xⱼ² = (x−xⱼ)(x+xⱼ) < 4t for all large j. The rational xⱼ² is a square with reduced denominator b^{2n}; a nonsquare p/q differs from it, so |p/q − xⱼ²| ≥ 1/(q b^{2n}). For q ≤ Q′ⱼ = b^{s−2n}/8 we have 4t ≤ 1/(2q b^{2n}), hence |x² − p/q| ≥ 1/(2q b^{2n}); the factor 8 comes from this 4t estimate. The windows (Q′ⱼ₋₁, Q′ⱼ] cover all large q because nⱼ₊₁/nⱼ → ∞, and for q in the j-th window every nonsquare has exponent ≤ 1 + (ln 2 + 2nⱼ ln b)/ln Q′ⱼ₋₁ → 3 (check **B2**: for b=2, n_k=k!, the bound decreases 6.44, 4.49, 4.02, … to 3.3334 at j=14).

Conclusion (Paper proof): **μ_sq(x²) = 3 for every b ≥ 2 and every position set with nₖ₊₁/nₖ → ∞**, in particular nₖ = c·k! (checked b=2,3,6,10 with c=1; b=2 with c=2; b=7 with c=3). Check B1 gives the lower-bound exponents of rⱼ at j=4,5,6 for b=2, n_k=k!: 2.1198, 2.2457, 2.3326 (they converge to 3 only as j → ∞).

**Geometric positions** (squares only; hypotheses stated). Suppose nₖ = θᵏ with an integer θ ≥ 3, so that nⱼ₊₂ ≥ 3nⱼ₊₁ and both the Padé error and the square tail are O(b^{−3nⱼ₊₁}). Then |x² − rⱼ| = O(b^{−3nⱼ₊₁}) and the reduced denominator of the nonsquare rⱼ is b^{nⱼ₊₁+2nⱼ+O(1)}, so the exponents of rⱼ tend to 3θ/(θ+2) and μ_sq(x²) ≥ 3θ/(θ+2) (θ=5: 15/7 ≈ 2.1428, check **B1**, matched exactly at j=6). For θ = 2 the tail has order b^{−2nⱼ₊₁}, so this Padé argument does not apply, and no geometric statement is made for cubes or for r ≥ 4. The separation upper bound stalls at 4.3334 (**B2**), so the exact exponent for θ-geometric positions, and every r ≥ 4, remain **Open**.

### 2.3 Cubes (Paper proof; Wave 3 repair of the Wave 2 review)

**Notation.** Positions n₁ < n₂ < … with nₖ₊₁/nₖ → ∞. For a fixed j write n=nⱼ, s=nⱼ₊₁, v=nⱼ₊₂, U=Uⱼ, w=U·b^{s−n}∈ℤ (so xⱼ = w·b^{−s}), y = x³, S = xⱼ³ = U³/b^{3n} (reduced, since gcd(U,b)=1), r′ = r′ⱼ = xⱼ³(w+2)/(w−1) (the [1/1] Padé of (1+1/w)³), D = Dⱼ the **reduced** denominator of r′. The proof is asymptotic in j. It uses the standing conditions **(E)** n ≥ 2, s−n ≥ 2, v ≥ 3s+6 and the three integer inequalities of check **B4**, written as

* (I) b^{2s−9n} ≥ 48², (II) b^{s−9n} ≥ 9216 = 4·48², (III) b^{(s−6n)/2} ≥ 288 (so b^{s−6n} ≥ 288² > 24).

**Step 1 (local facts).** Put t = b^{−s}. Then xⱼ = wt, 1 < xⱼ < x < 2, w ≥ 12 under (E) (U ≥ b^n+1 ≥ 3 and b^{s−n} ≥ 4), x − xⱼ ≤ 2t and x − xⱼ₊₁ ≤ 2b^{−v}.

* **Padé identity** (check **B3**): r′ − xⱼ₊₁³ = xⱼ³(2w+1)/(w³(w−1)) = t³(2w+1)/(w−1) = t³(2 + 3/(w−1)) ∈ (2t³, 3t³] for w ≥ 4.
* **Noncube.** (w+2)(w−1)² = w³ − 3w + 2 lies strictly between (w−1)³ and w³, so (w+2)/(w−1) is not a rational cube (clear the denominator by (w−1)³). Since xⱼ³ is a cube, r′ is not a cube.
* **gcd.** In U³(w+2)/(b^{3n}(w−1)): gcd(U, b(w−1)) = 1 (w−1 ≡ −1 mod U); w−1 is coprime to b (b | w); gcd(w+2, w−1) | 3; and every prime of b dividing w+2 divides 2. If 2 | b and s−n ≥ 2 then 4 | w, so v₂(w+2) = 1. Hence gcd(w+2, b^{3n}) | 2 and the total gcd divides 6 (it is 1 or 3 when b is odd). At b=2, (n₁,n₂)=(1,2) the raw fraction is 216/40 with gcd 8, so the spacing condition s−n ≥ 2 is needed.
* **Denominator.** Since b^s < w < 2b^s, the unreduced denominator b^{3n}(w−1) satisfies b^{s+3n}/2 < b^{3n}(w−1) < 2b^{s+3n}. Dividing by the gcd (≤ 6): b^{s+3n}/12 ≤ D ≤ D∗ := 2b^{s+3n}. **D∗ = 2b^{s+3n} is the upper bound on the landmark denominator that Range II uses.**
* **Errors.** y − S = (x−xⱼ)(x²+x xⱼ+xⱼ²) < 24t = 24b^{−s}, and y − xⱼ₊₁³ < 24b^{−v} ≤ 24b^{−3s−6} ≤ (3/8)b^{−3s}. Therefore r′ − y = (r′ − xⱼ₊₁³) − (y − xⱼ₊₁³) lies in (2b^{−3s} − (3/8)b^{−3s}, 3b^{−3s}) ⊂ (b^{−3s}, 3b^{−3s}), including the endpoint w=4 because the cube tail is positive.
* **Irrationality.** Suppose y = P/R. Since y > S, y − S ≥ 1/(R b^{3n}); but y − S < 24b^{−s} = o(b^{−3n}) because s−3n → ∞. This contradicts the first inequality for large j, so y is irrational. The same argument shows that a fixed rational distinct from S is separated from S by a fixed constant times b^{−3n} while y − S = o(b^{−3n}).

**Step 2 (order of the endpoints, and r′ is a convergent).** Put Vⱼ = b^{s−3n}/48. By (I), b^{3n/2} ≤ Vⱼ. Directly, Vⱼ < b^{s+3n}/12 ≤ D. By (III), b^{(s−6n)/2} ≥ 288 > 2, so D ≤ D∗ = 2b^{s+3n} < b^{3s/2}. Hence **b^{3n/2} ≤ Vⱼ < D ≤ D∗ < b^{3s/2}**, which is the order of the three ranges. By (III), b^{s−6n} > 24, and then **2D²|y−r′| ≤ 2D∗²·3b^{−3s} = 24b^{6n−s} < 1**. By **Legendre's theorem** (|y − p/q| < 1/(2q²) with gcd(p,q)=1 forces p/q to be a convergent of the irrational y), the reduced fraction r′ is a convergent of y. This is the step the Wave 2 review found missing: Range II and Range III both use that r′ is a convergent with denominator D.

**Step 3 (the three ranges; claim: every reduced noncube p/q with b^{3n/2} ≤ q < b^{3s/2} has |y − p/q| ≥ 1/(2q³)).**

1. **Range I** (b^{3n/2} ≤ q ≤ Vⱼ). A noncube differs from the cube S, and S has reduced denominator b^{3n}, so |p/q − S| ≥ 1/(q b^{3n}). Because q ≤ Vⱼ, 24b^{−s} ≤ 1/(2q b^{3n}), hence |y − p/q| ≥ |p/q − S| − (y − S) ≥ 1/(2q b^{3n}) ≥ 1/(2q³), using b^{3n} ≤ q². The factor 2 is absorbed by the o(1) in the exponent.
2. **Range II** (Vⱼ < q < D). A reduced p/q that is not a convergent has |y − p/q| ≥ 1/(2q²) ≥ q^{−3} for q ≥ 2 (Legendre again). If p/q = pₖ/qₖ is a convergent with qₖ = q < D = q_m (the convergent r′ from Step 2), then k < m, so its **successor** has denominator q_{k+1} ≤ q_m = D ≤ D∗. The standard error formula |y − pₖ/qₖ| = 1/(qₖ(αₖ₊₁qₖ + qₖ₋₁)) with complete quotient αₖ₊₁ < aₖ₊₁ + 1 gives |y − pₖ/qₖ| > 1/(qₖ(qₖ + qₖ₊₁)) ≥ 1/(q(q + D)) ≥ 1/(2qD∗), because q < D ≤ D∗. Condition (II) gives Vⱼ² = b^{2s−6n}/2304 ≥ 4b^{s+3n} = 2D∗, so q² > Vⱼ² ≥ 2D∗ and 1/(2qD∗) > q^{−3}.
3. **Range III** (D ≤ q < b^{3s/2}). Let D₊ be the denominator of the convergent that follows r′. The same consecutive-convergent bound applied to r′, with the Padé error bound |y − r′| < 3b^{−3s}, gives 1/(D(D+D₊)) < 3b^{−3s}, hence D₊ > b^{3s}/(3D) − D ≥ b^{2s−3n}/6 − 2b^{s+3n} ≥ b^{2s−3n}/12 > b^{3s/2}. The penultimate step uses b^{s−6n} ≥ 24 and the last uses b^{(s−6n)/2} ≥ 288 > 12. So r′ is the only convergent with denominator in [D, b^{3s/2}). Its own error exceeds b^{−3s} > D^{−3}, because D³ ≥ b^{3s+9n}/1728 > b^{3s} when b^{9n} > 12³ (true for n ≥ 2, b ≥ 2); thus r′ has exponent below 3. Every other reduced fraction with q in this range is a nonconvergent and satisfies |y − p/q| ≥ 1/(2q²). The equality endpoint q = b^{3s/2}, when integral, belongs to Range I of the next window.

**Step 4 (conclusion).** For ε > 0 and q ≥ 2^{1/ε}, 1/(2q³) ≥ q^{−3−ε}. The windows [b^{3nⱼ/2}, b^{3nⱼ₊₁/2}), j ≥ j₀, cover all q ≥ b^{3nⱼ₀/2}, and the conditions (E), (I)–(III) hold for all large j because each left side tends to infinity (for instance s − 9n = n(s/n − 9) → ∞ and v − 3s → ∞ when the ratios of positions tend to ∞). So only finitely many noncubes p/q satisfy |y − p/q| < q^{−3−ε}, i.e. μ₃(y) ≤ 3. The reverse inequality: r′ⱼ is a noncube, |y − r′ⱼ| < 3b^{−3s}, and D ≤ 2b^{s+3n}, so the exponent of r′ⱼ is at least (3s ln b − ln 3)/((s+3n) ln b + ln 2) → 3 (the denominators diverge, and the r′ⱼ are infinitely many distinct values because y ≠ r′ⱼ → y). Hence **μ₃(x³) = 3 for every b ≥ 2 and every position set with nₖ₊₁/nₖ → ∞.**

**Factorial onset (all b ≥ 2, all integer c ≥ 1).** For nₖ = c·k!, the left sides of the integer forms of (I), (II), (III) are (2j−7)nⱼ, (j−8)nⱼ and (j−5)nⱼ. They are positive and increasing for j ≥ 9, with values at least 11nⱼ, nⱼ and 4nⱼ, each at least 9! = 362880. The right-hand sides are largest at b=2: 12, 14, 18 (check **B4** prints them). The extra conditions hold as well: n ≥ 2, s−n = j·nⱼ ≥ 2, and v − 3s = (j+1)nⱼ(j−1) ≥ 6. Hence the three ranges are valid for every j ≥ 9, with no further finite check; check **B4** reproduces the spacing inequalities for j ∈ [9, 39] and prints first-valid j = 9 for the configured families. For a general superexponential sequence the onset may be later, but the upper exponent is still at most 3 by Step 4.

**What is and is not checked by computer.** B3/B4 verify the Padé identity, noncube and gcd facts on concrete cases and the spacing inequalities (I)–(III), (E) for the configured factorial families; they do **not** test Legendre's hypotheses for y, the order of the convergents of y, or the infinite conclusion. Those steps are the paper proof above. The lower-bound exponents of r′ⱼ at j=4,5,6 (b=2, k!) are 1.8684, 2.0018, 2.0998 (below 3, converging as j→∞). **Cross-model review is not independent human peer review**; the argument has not been refereed.

### 2.4 Is 3 universal? Mechanism and the open range

The exact-reciprocal property 1/uⱼ = wⱼ ∈ ℤ holds for **any** single-power-per-term lacunary x, so the Padé identities do not use factorials; what the proof needs is superexponential spacing (nₖ₊₁/nₖ → ∞), not k!. The base b and the multiplier c enter only through gcd's dividing 3 or 6 and through the finite onset j. The [1/1] Padé heuristic for x^r gives order w^{−3} for every r ≥ 2, suggesting μ_r = 3 for all r ≥ 2, but the separation/gap-window inequalities for r = 4 and r ≥ 5 have not been closed: **Open**. The answer to the F1b question is therefore: **3 does not shift with b, with a sparse multiplier c, or with r = 3; it is a property of superexponential lacunarity, any shift would have to come from slower (geometric) spacing, where the only proved statement is the square lower bound 3θ/(θ+2) for integer θ ≥ 3.**

### 2.5 Finite measurement (check B5; not a proof)

For the proxy s₇ = x₇³ (b=2, nₖ=k!) the continued fraction has 7538 partial quotients a₁, a₂, … after the integer part a₀; the convergents pₖ/qₖ whose next quotient aₖ₊₁ ≥ 2⁴⁰ (an explicit comparison with 2⁴⁰ in the checker) are the cube s₆ (proxy exponent 2.331), r′₆ (non-cube, 2.099) and an echo at q ≈ 2^{12243} (non-cube, 2.058). The exponents are proxy values 2 + ln aₖ₊₁/ln qₖ computed on x₇³, not on x³. The largest non-cube proxy exponent is 2.0999; the proved limit of r′ⱼ is 3, which a finite truncation at j=7 cannot show.

## 3. F1c — primary-source dossiers

Convention: **threshold-only** means a lower bound |ξ − p/q| > f(q) valid only when the height h(p/q) exceeds an absolute onset; **uniform** means valid for every rational (finite onset absorbed in the constant). *Read* means I opened the source and read the stated passage; *UNVERIFIED* means not read, cited only by title.

### 3.1 BC-19 Γ(1/4), BC-20 Γ(1/3)

* **Bruiltet, Acta Arith. 104.3 (2002), 243–281** — *read* (PDF from the publisher server `impan.pl`; the DOI string 10.4064/aa104-3-3 came from a search result and was not independently checked).
  * Height convention (§1.1): h = absolute logarithmic Weil height; for reduced p/q, h = log max(|p|, q).
  * **Corollary (p. 244), threshold-only**: h(p/q) ≥ 10^75 ⇒ |Γ(1/4) − p/q| > (1/(qe))^{10^143}; h(p/q) ≥ 10^79 ⇒ |Γ(1/3) − p/q| > (1/(qe))^{10^151}. The proof (§5.4) shows the onset comes from μ/T ≥ 10^75; nothing is claimed below it. The threshold-only Corollary still implies finite upper bounds on the ordinary irrationality exponents, μ(Γ(1/4)) ≤ 10^{143} and μ(Γ(1/3)) ≤ 10^{151}: below the threshold only finitely many rationals exist, and none equals Γ.
  * **Theorem A′**: log(|Γ(1/4) − α₁| + |π − α₂|) > −10^30 (h + log(1+d)) d^{3/2} √log(1+d), and 10^32 for Γ(1/3).
  * **Theorem B′, uniform**: for non-constant P ∈ ℤ[X,Y] of degree d and height H, log|P(π, Γ(1/4))| > −10^{326}(log H + d log(1+d)) d² (log(1+d))², and 10^{330} for Γ(1/3). Specializing P = qY − p gives |Γ − p/q| > (1/q)(2H)^{−c} with c = 10^{326}(ln 2)² ≈ 4.80·10^{325} (Γ(1/4)) and 10^{330}(ln 2)² (Γ(1/3)), H = max(|p|,q): a uniform finite irrationality measure with a much worse exponent than the Corollary. (Check **C1**.) In B′ the height H of the polynomial is the coefficient height (the largest absolute coefficient), so H = max(|p|,q) for P = qY − p. This resolves the Phase 81 note "uniform form unverified": the corollary is threshold-only; the uniform form is Theorem B′.
* **Philippon, Acta Arith. 88.2 (1999), 113–127** — *read* (Theorem 1, Corollary 2). Theorem 1 has an **unspecified absolute constant c**: |P(π/ω, η/ω)| > exp(−c⁵(log H(P) + d_P log d_P) d_P²) and a distance form exp(−c(h + log d)d^{3/2}); Corollary 2 is a lower bound for a **product** of two polynomial values (as read in the Wave 2 review of pp. 113–114; not re-read in this repair), not a bound for an individual value in the form of Bruiltet's B′, and it states explicitly that neither Γ(1/4) nor Γ(1/3) is a Liouville number. Philippon's polynomial height uses an archimedean Euclidean norm on the coefficient vector, whereas Bruiltet's B′ uses the coefficient height, so the two height conventions differ and no constant is transferred between them. Retain the qualitative attribution only: there is no explicit constant, and it cannot be used for numerical onsets.
* **Waldschmidt, arXiv:math/0312440v2** (Moscow Math. J. 4, 2004) — *read* §2.3 and Conjecture 4.15: asserts the existence of constants for Γ(1/4) via Philippon, and that no proof is known that e^π is not Liouville.
* **Nesterenko–Waldschmidt, arXiv:math/0002047** (Mat. Zapiski 2, 1996) — *read*: Theorem 1 is a simultaneous measure for (θ, e^θ); Theorems 2–6 concern π, log 2, e^α, log α. There is no measure for e^π alone and none for Γ(1/4), Γ(1/3).
* **arXiv:2611.01711** (Giraudin; 1 Nov 2026, unrefereed) — *abstract and Theorem 1 read only*: μ(Γ(1/4)) ≤ 3.24·10^{26} (threshold h ≥ 5.4·10^7), μ(Γ(1/3)) ≤ 1.74·10^{26} (h ≥ 4.7·10^7). It says Bruiltet's is the only published individual bound. **UNVERIFIED**: its proof and ancillary verifier were not checked; `External input`, never used for a status.

### 3.2 BC-14 e^π, BC-15 2^√2

* **Waldschmidt, J. Austral. Math. Soc. A 25 (1978), 445–465, "Transcendence measures for exponentials and logarithms"** — *read* from page images, pp. 447–449 and 456–459 (locators aligned with the Wave 2 review).
  * **§4.1, printed p. 456**: Baker's |e^π − p/q| > q^{−C₁₈ log log q} (q ≥ 3), with W1978 deducing C₁₈ ≤ 2^{60}; the text reads |e^π − p/q| > exp{−2^{60}(log q)(log log q)}. The analytic range is q > (e^π+1)² = 582.773…; Waldschmidt explicitly extends it to 3 ≤ q < 583 by the continued fraction e^π = [23,7,9,3,1,1,591,…], so the resulting measure applies to every reduced q ≥ 3 (check **C8**: the quotients are certified on a rational enclosure). *I did not re-derive the deduction C₁₈ ≤ 2^{60}.* The other two formulas below are Theorem 4.1 and Corollary 4.2.
  * **Theorem 4.1** (approximation measure for e^π): 2^{59}N²(log M)(log log M + log N)(1+log N). **Corollary 4.2**: transcendence measure 2^{60}N²(log H + log N)(log log H + log N)(1+log N). Fig. 2 lists Cijsouw and Choodnovsky claims for other ranges, second-hand only.
  * **Theorem 4.6** (approximation measure for α^β): C₂₂(β, log α)·N³(log M)(log log M + log N)⁴(log log M)^{−3}(1+log N)^{−2}; at N=1 this is C₂₂ log M log log M for M ≥ 16 and |α^β − ξ| ≤ |α^β|/3. The measure of p/q is max(|p|,q).
  * **Explicit C₂₂ (p. 458)**: 6·2^{53}d⁴V(1+|β log α|)(1+h(β)+log V+log d+|β log α|)(1+log V+log d), with d = [ℚ(α,β):ℚ], V = 1+h(α)+|log α|. For 2^√2 (check **C11**): C₂₂ ≈ 4.0734·10^{19} (≈ 2^{65.14}). The theorem statement itself prints no numeric C.
  * **Analytic cutoffs and small-height extensions (kept apart).** Theorems 4.1 and 4.6 use the Mahler measure M of the primitive minimal polynomial with the parameter convention M ≥ 16; for reduced p/q, M(p/q) = max(|p|,q) and h(p/q) = ln M(p/q). Theorem 4.6 is analytic for |α^β − ξ| ≤ |α^β|/3 and M ≥ 16, and C₂₂ is reached at N = 1 by pp. 458–459. Two extensions are separate statements: (i) a far approximation, outside |α^β − p/q| ≤ |α^β|/3, satisfies the bound immediately; (ii) the rationals with max(|p|,q) < 16 are handled by a finite check (check **C12**: 8/3 is the closest, within 0.002 and farther than 0.0014 of 2^√2, every other such rational is farther than 0.002, by exact comparisons on a rational enclosure), which justifies the clamp M′ = max(M,16). For e^π the analytic range is q > 582 and the continued-fraction extension covers 3 ≤ q < 583.
* All e^π and 2^√2 bounds are **uniform in the sense of a finite explicit onset** but are *not* of the form q^{−μ}: there is the factor log log q.

### 3.3 Everything not read — **UNVERIFIED**

Cijsouw 1972 thesis and 1974 papers (cited second-hand through W1978); Waldschmidt 2000 (*Diophantine Approximation on Linear Algebraic Groups*) Chapter 9; Matveev 2000; Baker's original [B]; Chudnovsky 1976; Philibert; Reyssat; Nesterenko 1996 (Mat. Sb.) on algebraic independence; Cohen–Zudilin arXiv:2510.00215 (located only through Giraudin's citation); and any result after 2004 for e^π or 2^√2. Heights, constants and theorem numbers for these are **not** recorded here and none was invented.

## 4. Derived transition counts (Paper proof from External input)

*Run Lemma R* (check **C0**, 160 exact synthetic instances, b ∈ {2,3,5,10}): if the digit d occupies positions n+1…n+L of ξ in base b, then |ξ − m/((b−1)bⁿ)| ≤ b^{−n−L} with m = (b−1)⌊bⁿξ⌋ + d. A long run is therefore a very good rational approximation, and an approximation measure bounds L, hence bounds the next position where the digit changes (a *transition*).

**Conventions.** Positions are absolute digit positions. A switch at position t means d_t ≠ d_{t+1}. If a run of one digit fills positions n+1,…,n+L, the next switch is at t = n + L, so turning a run-length bound into an absolute position **adds the starting position n**. The logarithms below are displays: 80-digit Decimal arithmetic, truncated, not outward-rounded. The comparisons that carry a strict claim are certified separately (n₀ in C4, the continued fraction and the 0.14 gap in C8, the 8/3 enumeration in C12).

* **Γ(1/4), Γ(1/3), uniform route.** Theorem B′ bounds any run from position n+1 by L < c·n + K (K ≈ 1.55·10^{326} resp. 1.39·10^{330}); with T_k ≤ (1+c)T_{k−1} + K from T₀ = 1, log₁₀T_k for k = 1,2,3,5,10 is 326.3, 651.9, 977.6, 1629.0, 3257.4 (Γ(1/4)); 330.2, 659.9, 989.6, 1648.9, 3297.4 (Γ(1/3)) (checks C3).
* **Combined route.** Start with n₀ = ⌈10^{75}/ln 2⌉ (Γ(1/4)) or ⌈10^{79}/ln 2⌉ (Γ(1/3)); the first transition ≥ n₀ occurs below (1+c)n₀+K (log₁₀ ≈ 400.8 resp. 408.8), and afterwards T_{k+1} = μ(T_k + 1/ln 2) with μ = 10^{143} resp. 10^{151}: log₁₀T_k = 400.8, 543.8, 686.8, 972.8, 1687.8 (Γ(1/4)); 408.8, 559.8, 710.8, 1012.8, 1767.8 (Γ(1/3)) (check C4). The earlier Phase 81 guess of an absolute onset near 10^{218} is therefore replaced by **below ≈10^{401} (Γ(1/4)) and ≈10^{409} (Γ(1/3))**. Guaranteed transitions among the first N binary digits (C5): N=10^{1000}: ≥5 / ≥4 (combined), N=10^{5000}: ≥11.
* **Base 10 for Γ.** The run bound L < c·n + K₁₀ (K₁₀ ≈ 9.26·10^{325} resp. 8.76·10^{329}) holds in base 10. The threshold Corollary also transfers, with a delay. At a base-10 switch t the reduced denominator q of the run approximant m/(9·10^t) need not equal 10^t, but q ≤ 9·10^t and ln q ≤ ln H, so B′ and the run lemma give (1+c) ln H + c ln 2 > t ln 10. Hence ln H ≥ h₀ whenever t ln 10 ≥ (1+c)h₀ + c ln 2, even with cancellation, and the Corollary then bounds the next switch by μ(t + (ln 9 + 1)/ln 10). The delayed onset is n₀ ≈ 2.1·10^{400} (Γ(1/4)) resp. 2.1·10^{408}; the first switch beyond it is below ≈ 10^{726} resp. 10^{738} (C6, display). This is a delayed threshold transfer using B′; the earlier sentence that the Corollary gives no base-10 transition statement was too strong and is withdrawn.
* **GF-501 coefficients unchanged**: 1/(ln b ln μ) = 0.004381 and 0.001318 (Γ(1/4), b = 2, 10), 0.004149 and 0.001249 (Γ(1/3)).
* **e^π.** With C = 2^{60} (W1978 §4.1, p. 456): at an arbitrary binary position n ≥ 2 a run starting at n+1 has length L < C n ln(n ln 2). Indeed the run lemma gives a rational m/2^n within 2^{−n−L} ≤ 1/8 of e^π, and 1/8 < 0.14, so its reduced denominator q is at least 3 (C8); then q ≤ 2^n and the monotonicity of ln q ln ln q on q ≥ 3 turn the measure into 2^{−n−L} > exp(−C n ln 2 · ln(n ln 2)). The next switch therefore lies at position n + L < F(n) = n + C n ln(n ln 2), with the starting position included. Start at n = 2: T₁ = F(2) = 2 + 2C ln(2 ln 2) ≈ 7.53·10^{17}, below 10^{18}, and T_{k+1} = F(T_k). log₁₀ T_k (k=1,2,3,5,10,12) = 17.8, 37.5, 57.5, 98.0, 200.8, 242.3 (C9, display). Absolute onset ≈ 10^{18}.
* **2^√2.** Put λ(n) = ln max(16, 3.67·2ⁿ), since the run approximant has H ≤ 3.67·2ⁿ and the measure is applied with M′ = max(M,16); the clamp 16 is active exactly at n = 1, 2 (3.67·2ⁿ < 16 there, certified in C13). From position n ≥ 1 a run from n+1 has length L < C₂₂ λ(n) ln λ(n)/ln 2, so the next switch lies below F(n) = n + C₂₂ λ(n) ln λ(n)/ln 2 (starting position included, clamp kept). Start at n = 1: T₁ = F(1) ≈ 1.66·10^{20}, below 2·10^{20}, and T_{k+1} = F(T_k). log₁₀ T_k (k=1,2,3,5,10,12) = 20.2, 41.4, 63.0, 106.7, 217.4, 262.1 (C13, display). The rationals with max(|p|,q) < 16 are covered by the 8/3 enumeration of C12. Absolute onset ≈ 10^{20}.
* **What the counts are.** For e^π and 2^√2 let F be the corrected map. For n ≥ 3, F(n) ≤ (C+1) n ln n (e^π, since n ≤ n ln n and ln(n ln 2) < ln n), and F(n) ≤ 2C₂₂ n ln n (2^√2: for n ≥ 3, λ(n) = n ln 2 + ln 3.67 ≤ 1.63 n ln 2, ln(1.63 n ln 2) ≤ 1.12 ln n, so F(n) ≤ n + 1.83 C₂₂ n ln n; C9/C13 also check both bounds at 3 ≤ n < 400 and at the tabulated Tₖ). Write A for the constant, u_k = ln T_k and g(k) = B(k+1) ln(k+2). Then u_{k+1} ≤ u_k + ln u_k + ln A. If u_k ≤ g(k), then since x + ln x increases, u_{k+1} ≤ g(k) + ln g(k) + ln A ≤ g(k) + ln B + 2 ln(k+3) + ln A ≤ g(k) + B ln(k+3) ≤ g(k+1) once B ≥ 2 + (ln B + ln A)/ln 3 (using g(k+1) − g(k) ≥ B ln(k+3) and ln ln y ≤ ln y). A large B also gives u₁ ≤ g(1). Hence T_k ≤ exp(B(k+1) ln(k+2)); taking k+1 = ⌊ln N/(2B ln ln N)⌋ gives T_k ≤ N, so at least ln N/(2B ln ln N) − 1 binary switches occur among the first N digits: **Ω(log N/log log N)**, never linear. The Γ maps are affine in the position, T_{k+1} ≤ (1+c)T_k + K, or T_{k+1} = μ(T_k + 1/ln 2) after the onset, so they give Ω(log N). These deductions certify no positive transition density, no normality and no fixed discrepancy gap. The unrefereed preprint 2611.01711 would shorten the Γ recursion (log₁₀T_k = 333.5, 360.0, 386.5, 413.1, 439.6 for k=1..5, Γ(1/4)) but is not used for any claim.

### 4.1 First missing estimate

* **e^π, 2^√2**: a measure of the form q^{−μ} with finite μ. The extra factor ln ln q has a definite source: in the fixed-coefficient application the height parameter B must satisfy B ≳ ln q, and ln B then costs ln ln q; compare the condition B ≥ max log Aᵢ in Conjecture 4.15 of arXiv:math/0312440 (the 2004 remark and the explicit 1978 measures are separate inputs). A finite μ would show that e^π and 2^√2 are not Liouville numbers. It would give n + L < μn, i.e. T_{k+1} ≤ μ T_k: geometric growth of the switch positions and Ω(log N) guaranteed transitions, still not linear. (An earlier draft printed T_{k+1} ≈ T_k^μ; that would describe a power-law growth of the denominator, while the digit position grows by a multiplicative factor.)
* **Γ(1/4), Γ(1/3)**: a threshold-free estimate of Corollary quality. Precisely: the Corollary exponent 10^{143} (resp. 10^{151}) is available only when ln max(|p|,q) ≥ 10^{75} (resp. 10^{79}); below that height only B′ is available, with |Γ − p/q| > q^{−1}(2H)^{−c}, c ≈ 4.80·10^{325} (resp. 4.80·10^{329}) in the height H = max(|p|,q), and that is why the uniform onset is 10^{326} and the combined onset 10^{401}. For a **linear** transition density a mechanism other than irrationality exponents is needed: an exponent μ alone gives only T_{k+1} ≤ μ(T_k + 1/ln 2), geometric growth of the switch positions.

**No benchmark status for BC-14, BC-15, BC-19 or BC-20 changes.** No registry identifier is added.

## 5. Strongest objection and next test

**Strongest objection.** (i) The exponents d and 2d−1 in Theorems A and B are not shown necessary; Theorem B is a one-point existence statement, not density, and only the exponent 3 for the lacunary families is sharp. (ii) The cube upper bound (§2.3) is a new argument: Wave 3 wrote out the Range II denominator bound and the Legendre step, but it has had no human refereeing; r ≥ 4 and geometric growth are open, and finite CF data at j=7 cannot test the limit. (iii) The F1c onsets (10^{18}, 10^{20}, 10^{401}, 10^{409}) are vacuous for computation; they only show the dossier mechanics. (iv) The W1978 constant 2^{60} and Bruiltet's Corollary were read from page images and PDF text; the W1978 §4.1 deduction was not re-derived; Cijsouw, Waldschmidt 2000 Ch. 9 and Matveev were not read, and may improve the constants.

**Next test.** (1) Add a further Padé landmark to close the gap window for r = 4 and test the r = 4 continued-fraction structure by finite measurement. (2) Test nₖ = ⌊θᵏ⌋ with θ > 4 numerically against the lower bound 3θ/(θ+2). (3) Read Cijsouw and Waldschmidt 2000 Ch. 9 for improved e^π and 2^√2 constants. (4) Enlarge the Tetranacci and plastic cycle boxes to test sharpness of the orbit constant, and search for periodic controls that make 1/(CQ^{d}) (orbit form with exponent d) fail.

## 6. Replay receipt (Wave 3)

Checker: `python3 -I -B check_bases82.py` and `python3 -I -B -O check_bases82.py` (stdlib only, no `assert`, 0 `Assert` nodes by AST scan, so `-O` changes nothing); both must print [expected_output.txt](expected_output.txt) byte-for-byte (112 lines, LF, 23,978 bytes, zero CR bytes, last line `=== done: 7930 require checks passed (exact and display-level; zero assertion statements) ===`). The footer counts successful `require` calls: exact integer, rational and Q(β) checks as well as display-level decimal comparisons (for example the decimal-surrogate comparison in C8 and the displayed-recurrence bounds in C9/C13). It is not a count of purely exact mathematical checks, and the Part C logarithms and recurrence values are displays, not outward-rounded enclosures.

**Hail** (`ssh -o BatchMode=yes hail`; Linux 7.0.0-43-generic, Python 3.14.4; `check_bases82.py`, `inputs.json` and `expected_output.txt` piped by `tar` into a private `mktemp -d /tmp/p82-f1-w3.XXXXXX`; no WSL; `~/wave3b-timing` untouched): `python3 -I -B` and `python3 -I -B -O` both exit 0; `cmp` is identical for plain vs `-O`, plain vs `expected_output.txt` and `-O` vs `expected_output.txt` (23,978 bytes each, zero CR bytes). The scratch directory was removed in the same session and `ls -d /tmp/p82-f1-w3.* | wc -l` printed 0. A local Windows run reproduces the same bytes in both modes. LF SHA-256 of the files at replay (each Hail output has the digest of `expected_output.txt`):

| file | SHA-256 |
|---|---|
| check_bases82.py | `1eafe5f5e2406d8a8ce5695b912c88eaeb7d451b3bef225320ef6ea6cf2d586b` |
| inputs.json | `d7651158b5798f96dc4a6470e5cda40e178ad24f9dff621673fb767fff709e21` |
| expected_output.txt | `a4912789d701efd1120f247688ba2d99aa661bf7b4be7fc7dad2311aca1feb34` |

The previous Wave 1 digests were `fd08622a…` (checker), `d7651158…` (inputs, unchanged) and `b51e419f…` (expected output). The SHA-256 of this README is reported in the hand-off message, not here (it would be circular).

**Checker coverage, stated exactly.** P0–P9 use integer, rational and certified real-root interval arithmetic; P2 and P3 are exact coefficient rearrangements on random instances (a check of the algebra, not an independent test of the theorems); P8's maximum over cycle points is the statistic in Theorem B. B1/B3 check concrete Padé identities, gcds and nonpower witnesses; B4 checks the spacing inequalities (I)–(III) and the conditions n ≥ 2, s−n ≥ 2, v ≥ 3s+6 for the configured factorial families through j = 39 and requires first-valid j ≤ 9 (it does not test Legendre's hypotheses for y, the order of its convergents or the infinite conclusion); B1/B3 also check s−n ≥ 2, the qualification of the gcd statements. B5 is a finite measurement on the proxy x₇³ with an explicit comparison a ≥ 2⁴⁰. Part C values other than those labelled certified (C4 n₀, the C8 continued-fraction enclosure and 0.14 gap, the C12 8/3 enumeration, the clamp comparison in C13) are 80-digit Decimal displays.

## 7. Repair Log (Wave 3, against `reviews/phase82/F1-review.md`)

Base `198ddf793864dec303569727bf97ba169ad66b9a` (tree `cf7b8337a5088ab16f4ce0c21eabc4c76f9f2146`); only files in this folder were touched. Cross-model review is not independent human peer review.

| Finding | Disposition |
|---|---|
| F1a-1 ACCEPT | No change. |
| F1a-2 | §1.3 gains "Which index is good": the contradiction shows that of Tⁿx, Tⁿ⁺¹x at least one is good (m ∈ {n, n+1}); §1.4 no longer says that the good point has a nonzero digit. |
| F1a-3 ACCEPT | No change. |
| F1a-4 | §1.2 sharpness: u = Dx ∈ ℤ[β] has conjugates σᵢ(u) = Σ uⱼβᵢʲ with the coefficients of the cleared element; ‖Dβⁿx‖ ≤ Σ\|σᵢ(u)\|\|βᵢ\|ⁿ; fixed Q ≥ D eventually separates below 1/(HQ^d). P5 window stated as the terminal window [n₀, 160]. |
| F1a-5 | §1.5: S(c,Q) is the **maximum** over cycle points of the minimum over q ≤ Q (as in the checker); the minimum would vanish on cycles through 1/2 once Q ≥ 2. P9 sentence names the box and the eleven Q values. |
| F1b-1 | §2.2: the gcd statement is qualified by n_{j+1} − n_j ≥ 2 with the 432/207 counterexample; the denominator scale is b^{n_{j+1}+2n_j}; the factor 8 in Q′ⱼ is justified by the eventual 4t estimate. Exponent 3 unchanged. |
| F1b-2 REVISE | §2.3 rewritten as a complete proof: Range II uses the defined bound D∗ = 2b^{s+3n} on the landmark denominator (with b^{s+3n}/12 ≤ D ≤ D∗) and the successor step q_{k+1} ≤ D; Step 2 proves 2D²\|y−r′\| < 24 b^{6n−s} < 1, so r′ is a convergent by Legendre's theorem; Range III bounds the next convergent D₊ > b^{3s/2}; the gcd is qualified by s−n ≥ 2 (216/40 counterexample); j ≥ 9 gives (I)–(III) and the tail conditions for every b ≥ 2 and c ≥ 1, so μ₃(x³) = 3 for nₖ = c·k! is proved on paper (and for any nₖ₊₁/nₖ → ∞ eventually). B4 now also checks n ≥ 2, s−n ≥ 2, v ≥ 3s+6 and requires first-valid j ≤ 9. Still a paper proof by cross-model review, not refereed. |
| F1b-3 | §2.2 "Geometric positions": squares only, integer θ ≥ 3, tail and Padé error O(b^{−3n_{j+1}}), lower bound 3θ/(θ+2); θ = 2, cubes, r ≥ 4 and the exact geometric exponent stay **Open**. §2.4 wording softened accordingly. |
| F1c-1 | §3.1: Corollary alone gives the finite exponents 10^{143}, 10^{151}; B′ height is the coefficient height; Philippon's Corollary 2 is a product bound with a different (Euclidean) height convention and is kept qualitative. |
| F1c-2 | §3.2: locator corrected to §4.1 (printed p. 456) and pp. 447–449, 456–459; analytic cutoffs (q > 582, M ≥ 16, \|α^β − ξ\| ≤ \|α^β\|/3) separated from the small-height extensions (3 ≤ q < 583 by continued fraction, M < 16 by the 8/3 enumeration). C9 text corrected from "Section 1". |
| F1c-3 REVISE | §4 and checker: both maps now include the starting position, F(n) = n + C n ln(n ln 2) (e^π, start n = 2, T₁ ≈ 7.53·10^{17} < 10^{18}) and F(n) = n + C₂₂ λ(n) ln λ(n)/ln 2 with λ(n) = ln max(16, 3.67·2ⁿ) (2^√2, start n = 1, clamp active at n = 1, 2 and certified, T₁ ≈ 1.66·10^{20} < 2·10^{20}). The printed log₁₀ Tₖ are unchanged to the displayed digit (17.8…242.3 and 20.2…262.1), so the four onset scales ≈10^{18}, 10^{20}, 10^{401}, 10^{409} stand. The Ω(log N/log log N) count is derived in §4 from F(n) ≤ A n ln n (A = C+1, resp. 2C₂₂, checked at 3 ≤ n < 400 and at the tabulated Tₖ) and the comparison u_k ≤ B(k+1) ln(k+2). Observation, recorded for transparency: because the run lemma bounds n+L directly for these two measures (no 1/q prefactor), the earlier unshifted maps were also valid upper bounds on the absolute switch position; the shifted maps are the conservative form the review requires. The base-10 sentence "no threshold transfer" is withdrawn in favor of a delayed threshold transfer (§4, C6). |
| F1c-4 | §4.1: the printed T_{k+1} ≈ T_k^μ is corrected to T_{k+1} ≤ μ T_k (geometric growth of switch positions, Ω(log N) transitions); the source of ln ln q is stated as ln B with B ≳ ln q; the Γ gap is stated with its thresholds 10^{75}, 10^{79} and exponents ≈4.80·10^{325}, 4.80·10^{329}. The package-base-to-HEAD diff of `docs/benchmarks` and `docs/registry` is empty; BC-14, BC-15, BC-19, BC-20 keep their statuses. |
| Checker notes | B5 filter now compares a with 2⁴⁰ explicitly and labels row counts (partial quotients after a₀, proxy exponent on x₇³); Part C values are labelled displays and the docstring no longer claims outward rounding; C4 uses an outward n₀; C8 certifies the continued fraction on a rational enclosure and the 0.14 gap; C12 enumerates exactly on a rational enclosure; C13 certifies the clamp; the footer is reworded to count `require` calls and the README §6 explains that count; C15 text matches the corrected recurrences. |
