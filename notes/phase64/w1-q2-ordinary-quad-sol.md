# Phase 64 Q2 · Ordinary quadratic ones

**Lean-supported paper proof.** The Phase 64 monic-family reduction gives the posted Paper P family a uniform fourth-root coefficient of **1/44** (noting that posted Paper P v1.0 has only Appendix A; the reduction is from the Phase 64 Brief Appendix B and is formalized in Phase 64). For every larger real root x of an irreducible monic integer quadratic and every cutoff M, some N ≥ M satisfies
\[
 C_1(N;x)>\sqrt{8N/\pi}+N^{1/4}/44.
\]
The public Phase 63 dyadic theorem is kernel-verified. The wrapper below is proposed Lean and has yet to be compiled. These cuts also count zeros of the smaller conjugate.

**Paper proof.** An integer family realizes the fourth-root bottleneck in the unrestricted weighted rectangle and pair-incidence inequalities, even with exact overlap ratios. **Open.** The family does not satisfy the critical Abel profile, so a profile-conditioned barrier, a larger exponent for actual roots and a larger leading coefficient all remain unresolved here. Cross-model review is not independent human peer review.

## 1. Monic reduction and the digit index

Let x′ < x be the real roots of X² − sX + p, with s,p integers and the polynomial irreducible over the rationals. Real roots are essential. A repeated root would be rational. Put Δ = s² − 4p = (x − x′)². Any square Δ would make both roots rational. The only square residues of s modulo 4 give Δ ≡ 0 or 1 mod 4. The positive values smaller than 5 in these classes are 1 and 4 and both are squares. Thus Δ ≥ 5.

Write a = ⌊x⌋, y = x − a, B = 2a − s and C = sa − a² − p. Irrationality gives 0 < y < 1, and substitution gives y² + By = C. Since x − x′ = √Δ, we have B = √Δ − 2y > √5 − 2 > 0. Also 0 < y(y+B) < B+1, so C is an integer in [1,B]. At Δ = 5 one must have B = C = 1, including negative trace and negative roots. Indeed Δ = B²+4C, so any B ≥ 2 gives Δ ≥ 8. No case assumes s, p or a positive. If s = 0 the real irreducible case has p negative and −p nonsquare. If p = 0, the polynomial is reducible. The same floor proof covers positive p and a negative larger root. For example (s,p) = (−3,1) gives a = −1 and B = C = 1.

Apply [dyadic_binaryOnes_overshoot_quarter](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1230) to y with r = 0 and the natural casts of B,C. The polynomial-dependent terms occur in the carry allowance, with scale q chosen above max(10¹⁶, 10⁶ B, 10⁶ K), where K is the arbitrary additive cutoff in `monic_unbounded`. For i ≤ 2q⁴, i^(1/4) ≤ (119/100)q. The budget (119/4400 + 1/10⁶)q is strictly below (17/625)q. No coefficient depends on B,C. This gives c(s,p) = 1/44 as a uniform valid value, with optimality open. The leading coefficient is a separate constant, √(8/π). Scale choices and the resulting witness cuts may depend on the polynomial.

For any real z and integer n ≥ 0, put Fₙ = ⌊2ⁿz⌋. In the Lean definitions, `shift 2 z n = 2^n * z - Fₙ` and the one-letter word is ⌊2(2ⁿz − Fₙ)⌋₊. The expression being floored is in [0,2), so its natural floor equals its integer floor cast back to ℕ. This value is Fₙ₊₁ − 2Fₙ = aₙ₊₁(z). Filtering `range N` therefore counts Paper P's positions 1 through N inclusive, also at N = 0 where both counts vanish. Translation by a changes Fₙ by 2ⁿa, which cancels identically. For x′ = s − x, irrationality gives ⌊2ⁿx′⌋ = 2ⁿs − ⌊2ⁿx⌋ − 1 at every n, including n = 0, so aⱼ(x′) = 1 − aⱼ(x). Consequently C₀(N;x′) = C₁(N;x) at every cut. The reflected zero-count for x remains open at the leading coefficient in this report.

### Lean entry point

Place this in the existing Phase63QuadraticOvershoot namespace after `shifted_monic`. The local `open` declarations already expose `sqrt` and `wordCount`.

```lean
/-- Binary fourth-root overshoot at arbitrarily large cuts of the larger monic root. -/
theorem monic_quadratic_binaryOnes_overshoot_quarter {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p)
    (N : ℕ) :
    ∃ n ≥ N, sqrt (8 * (n : ℝ) / π) + (n : ℝ) ^ (1 / 4 : ℝ) / 44 <
      (wordCount 2 1 x 1 n : ℝ) := by
  exact shifted_monic (x := x) (x' := x') (s := s) (p := p) (r := 0)
    (by simpa only [pow_zero, one_mul] using hx)
    (by simpa only [pow_zero, one_mul] using hlt)
    (by simpa only [pow_zero, one_mul] using hs)
    (by simpa only [pow_zero, one_mul] using hp) N
```

For a root-equation corollary use the hypotheses and the `quadratic_vieta (A := 1)` and `irrational_of_irreducible_monic_quadratic` sequence in [Phase58's irreducible monic wrapper](../../NormalityChecker/Phase58SaturationEndpoint.lean#L1801). The direct wrapper above reuses the private helper's `root_translate_positive`, `monic_unbounded` and fractional-bit conversion. Phase57's [translation lemma](../../NormalityChecker/Phase57QuadraticFamily.lean#L70) already proves 0 < C ≤ B using integrality with no discriminant API. The discriminant audit above independently checks the reduction as printed in Appendix B. To follow Appendix B literally in Lean, obtain the six conjuncts of `root_translate_positive`, cast positive B,C via `Int.toNat`, use `hx.sub_intCast _` and the public dyadic theorem with r = 0, and prove count equality by unfolding `wordCount` and rewriting each `shift` with `shift_fract_phase`.

## 2. Paper P revision comparison

| Feature | Posted short P v1.0 | Prospective same-record P v2.0 |
|---|---|---|
| Theorem B statement | Strict √(8N/π) + N^(1/10)/480 above arbitrarily large cutoffs for the larger root's fractional ones | Strict √(8N/π) + N^(1/4)/44 with the same quantifiers, roots and positions |
| Carry step | Translate to the positive initialized monic equation. The carry inequality controls the total absolute column defect L by three times signed surplus plus a lower-order allowance. | Same translation and carry inequality. The identity 2A = L + P − 2N converts it to a positive-excess upper bound 2(P−2N) plus the carry allowance. |
| Abel step | A contrary eventual envelope bounds P by 2N + 2c√N D + D². The induced O(N^(3/5)) defect implies saturation. | An analogous contrary envelope induces O(N^(3/4)) excess and gives near equality in the Abel integral. The deficit lemma recovers the uniform square-root profile at working scales. |
| Contradiction | The saturation endpoint gives L(2N) ≥ ηN^(3/5) along unbounded cuts, with η > 1/30. The upper coefficient is smaller. | The weighted reciprocal transposition, pruning and profile grid force A(2X) > X^(3/4)/4 on the working scales. Phase 63 budgets the upper coefficient strictly below that. |
| Other results and evidence | Theorem A is eventual √(23N/10) and uses its finite Fourier certificate. Phase 58 separately formalizes stronger aligned claims at the old exponent. | Retain Theorem A, its proof and certificate, and distinguish Phase 58 alignment from the new ordinary-ones result. Cite the Phase 63 Lean engine and the larger-root wrapper once checked. |

Here P is cumulative ordered pair mass and A is cumulative positive column excess. The new excess divided by √N is N^(−1/4)/44, compared with N^(−2/5)/480. The new inequality implies the old Theorem B at every positive witness cut because the ratio of the excess terms is (480/44)N^(3/20)>1. This establishes neither a larger limsup coefficient nor a positive digit density. The two exponents are separate from the fixed old theorem's aligned-radix guarantees. The manuscript and posting ledger remain historical sources. [Short P source](../../papers/candidate-p-quadratic-binary-ones-short-v1/paper.tex) · [Phase 58 endpoint](../../NormalityChecker/Phase58SaturationEndpoint.lean) · [Phase 63 proof](../../NormalityChecker/Phase63QuadraticOvershoot.lean)

## 3. Weighted incidence and the cutoff

Use the notation of the [Phase 63 exchange, §§1–2](../phase63/w2-ex-quad-ternary-ac-astra.md). For a finite support V define
\[
 Q(V)=\sum_{h>0}(k_h-2)_+,\quad
 R(V)=\sum_{(h,u,v)}\frac{k_h-2}{k_{v-u}-1},\quad
 H(V)=\frac12\sum_{s<t\;\mathrm{bad},\,c_{st}\ge2}
              c_{st}\frac{c_{st}-1}{k_{t-s}-1}.
\]
The rectangle ranges over u<v in Kₕ. If Dⱼ counts vertices with bad-sum degree j, the exact inequalities from that proof are
\[
 3Q(V)\le 2R(V)\le 2H(V)\le\sum_j D_j\binom j2.
\]
Here cₛₜ = |Fₛ ∩ Fₜ|. The exact weight is (cₛₜ−1)/(kₜ₋ₛ−1), equal to the requested raw ratio cₛₜ/(kₜ₋ₛ−1) minus 1/(kₜ₋ₛ−1). The raw ratio cₛₜ/(kₜ₋ₛ−1) alone can exceed one. The sharp general comparison with the degree moment uses cₛₜ ≤ kₜ₋ₛ.

If W is the pruned set, the literal restore charge can be taken as the sum of the current close degrees of deleted vertices, counted at deletion and therefore with no duplication. In (2) the two parts cost at most τ(A_W/3+|W|/6) and J(A_V−A_W+2|V|)/(2τ). For fixed macroscopic width l/X, the Abel profile gives J on the √X scale and a positive linear surplus C_l−2l for appropriate width. The coefficient of the disjoint excess budgets is dominated by max(τ/3,J/(2τ)), whose minimum is √(J/6) at τ = √(3J/2). Thus the estimate gives A ≫ X^(3/4). If D is the contrary envelope allowance, Abel and carries give A(2X) ≤ O(√X D + D² + √X), with the last constant polynomial-dependent. An input A ≫ X^(3/4+ε) for 0<ε<1/4 would give a fourth-root-plus-ε result. A fixed gain in the leading coefficient needs linear-scale control through this argument.

## 4. Integer family saturating the unconditioned inequalities

Take an odd prime q>3 and work first in the additive group of four coordinates over F_q. Use the q(q−1) points
\[
 W_q=\{(v,tv,t,t^3v): t\in\mathbb F_q,\ v\in\mathbb F_q^\times\}.
\]
For a sum let (m₀,m₁,T,m₃) be its coordinates. With labels t,t′ and P=tt′, the cubic moment satisfies m₃ = T²m₁ − P(m₁+Tm₀). If t≠t′ and m₁+Tm₀≠0, the sum recovers P and then the unordered labels. The first two moments recover their weights uniquely. A same-label representation of that same sum is also impossible because P is already determined. There are at most q(q−1)² ordered same-label pairs. For each ordered distinct label pair the exceptional equality is (2t+t′)v+(t+2t′)v′=0. Its two coefficients cannot both vanish, so it admits at most q−1 pairs. Total bad ordered pairs and total excess are O(q³). At a vertex, same-label partners number <q, and each other label gives at most one exceptional partner. If the coefficient of the partner's weight vanishes, the coefficient of the vertex's nonzero weight does not. Thus the bad degree is ≤2q.

For an ordered difference with d=t−t′≠0 and m₀=v−v′≠0 put w=m₁/m₀. Solving the first two moments gives v=(m₁−t′m₀)/d and v′=(m₁−tm₀)/d. Write t=u+d/2 and u=z+w/2. The fourth moment is
\[
 m_3=(3u^2+d^2/4)m_1-(2u^3-d^2u/2)m_0.
\]
After an invertible affine change of the output m₃ this is z³−βz with β=(3w²+d²)/4. For fixed d, at most two w give β=0. For β nonzero, choose z₁,z₂ on z₁²+z₁z₂+z₂²=β and set z₃=−z₁−z₂. This conic has q−1 or q+1 points. Indeed (2z₁+z₂)²+3z₂²=4β is a split product equation if −3 is a square, and a nonzero norm equation over the quadratic field extension otherwise. Remove the three equality lines and the lines excluding either zero weight for each root. Each line meets the nonsingular conic at most twice, so the cost is bounded. The three remaining roots give the same value of z³−βz. Each output arises from exactly six orderings of the three roots. Thus there are Ω(q) valid triple outputs per generic (d,m₀,w), giving Ω(q⁴) distinct modular differences with exactly three starts.

To realize a positive fraction over the integers, apply independent affine permutations a ↦ ua+r in each coordinate, take representatives in [0,q−1] and use positional base 2q, with a final translation by 1. Let X=(2q)⁴. Integer sum coincidences imply equality in every coordinate, since the sum digits before the final translation lie in [0,2q−2]. An integer difference also determines its signed digit vector uniquely because two such vectors differ coordinatewise by at most 2q−2 < 2q. Consequently differences from different modular classes cannot merge. For each modular difference with three chosen starts, in a nonzero direction the random unit makes its positive representative h ≤ q/6 with probability bounded below, and the random offset makes all three starts avoid wrapping with probability at least 1−3h/q ≥ 1/2. A zero direction needs no check. Independence across four coordinates gives an absolute positive probability that all three integer differences coincide as a positive shift ≤ X/8. Averaging gives one embedding with Q_l = Ω(X) at l=⌊X/8⌋. To make the family deterministic, maximize Q_l over the finite list of affine coordinate maps, breaking ties lexicographically.

For these actual integer sets, |V|=Θ(√X), max degree O(X^(1/4)) and A_V=O(X^(3/4)). The full weighted mass H(V) and full degree moment are both Θ(X), by 3Q_l ≤ 2H(V) and the degree cap. Also A_V=Ω(X^(3/4)) since the incidence total is at most 2A_V+|V|. A positive fraction of the degree-pair mass must have overlap weight bounded below by an absolute positive constant, since every weight is at most one and the weighted total is Ω(X). Replacing the worst degree and overlap bounds by the corresponding full moments cannot give a power saving uniformly over this class. The finite replay uses fixed seeded embeddings as samples. The averaging argument proves the infinite family.

The critical Abel condition is stronger, and there is also a middle tier between unrestricted incidence and the full critical Abel profile: in the Phase 63 argument the close-pair surplus $C_\ell - 2\ell$ is the direct input, whereas in this integer family $C_\ell < X/32 < 2\ell$ so $C_\ell - 2\ell$ is strictly negative (and $|V|/\sqrt{X} \to 1/4$ is already incompatible at the right endpoint with $\sqrt{8/\pi}$). Thus the family proves tightness of the chain starting from the repeated-difference excess $Q_\ell$, while leaving open both (a) tightness for supports with a positive linear close-pair surplus $C_\ell - 2\ell \gg X$ without the full Abel profile and (b) the barrier conditioned on the full critical Abel profile; this integer family cannot be used as a countermodel to an improved digit theorem. A related construction in the literature separates near-injective sums from sparse differences at density scale using private digit blocks. Its stated density-scale conclusions by themselves do not supply this power-scale, profile-conditioned obstruction. [Davis, Dense quasi-Sidon sets with few differences](https://itsdavis.com/solved-conjectures/results/erdos-819-quasi-sidon/few-differences/)

## 5. Exact replay

The [standalone script](../../scripts/phase64_w1_q2_ordinary_quad_sol.py) checks the signed coefficient box [−32,32]², with 3,433 real irreducible pairs, 12 minimal discriminants and 164,784 fractional digit starts. It uses integer floor brackets, exact midpoint tests, rational carry-budget comparisons, and exact modular and integer multiplicity tables at q=7,11,13,17,19. It computes the overlap denominators, rectangle weights and degree moment directly. These are **Finite certificate** checks. The scope of the infinite conclusions follows from the supplied proofs.


Both isolated modes (`-I -B` and `-I -B -O`) exited 0, produced empty stderr and matched stdout byte for byte within each host. Hail read the same script bytes on stdin. The script SHA-256 was `28e42b2dbdf8318a5b33cb6936076b2acd3d0f997921ea804a8bcdd0f408b888`.

| Interpreter | Bytes per stdout | SHA-256 per stdout |
|---|---:|---|
| Hail CPython 3.14.4 | 948 | `3c6cfdd10ddc1eba7e585ad9b88e1146bb5adb8d0b31aad2339afc221a92bd27` |
| Windows CPython 3.13.13 | 959 | `256569f78c1d48631fd7486e9f97e85dab2b190fe55c5604270ec36e90dfaad0` |

The five sampled values of Q at shifts at most ⌊X/8⌋ were 4, 82, 197, 653 and 944.
