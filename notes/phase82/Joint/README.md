# Finite joint tails, separated limit orbits and the ternary Stoneham test

[Dispatch D](../../../docs/phase82-dispatch.md#d--from-diophantine-information-to-joint-tail-coverage) · [GF-601 and GF-602](../../phase81/Joint/README.md) · [BA-322](../../../docs/atlas/barriers.toml) · [Finite Lean lemmas](../../../NormalityChecker/Phase81JointTails.lean)

* **D1 · Paper proof.** A lower bound on finitely many linear forms gives an explicit observation window for **one** tail, with an exceptional fraction uniform over multiplier interval starts. The power tuple example is unconditional.
* **D2 · Paper proof.** For limit sets the exceptional fraction improves to O(1/log M) in dimension two and in every fixed dimension. Each of at most d samples is a single forward orbit segment. One sample working in every projection can be impossible.
* **D3 · Paper proof of a reduction and limitations. Open for EOP-01.** The outer pair test is equivalent to a linear lower bound at bounded level gaps on a balanced ternary weight. Low weights are exponentially rare even among seeds satisfying the last numerator update. The true seed could still be exceptional. Bad clipped prefixes persist through any fixed number of updates with the earlier seed free.

## D1. A finite window of actual shifts

Use T = ℝ/ℤ with distance ‖·‖ to the nearest integer and the maximum metric on Tᵈ. Fix integers d ≥ 1, b ≥ 2 and ε > 0. Coverage means distance **strictly** below ε to every target. The multiplier interval I consists of M consecutive integers, with arbitrary initial integer.

### A finite test fixed before the window

**Paper proof.** Write e(t) = exp(2πit). Put ρ = min(ε,1/2), c = 8ρ², L = ⌈2d/c⌉ and take all nonzero integer rows of maximum norm at most L as H₀. In particular ‖h‖₁ ≤ dL. Use

~~~math
J_L(t)=L^{-1}\left|\sum_{j=0}^{L-1} e(jt)\right|^2,\qquad
P(x)=\left(c-d+\sum_{i=1}^d\cos(2\pi x_i)\right)\prod_i J_L(x_i).
~~~

By the sine chord bound, 1−cos(2πt) ≥ 8‖t‖². Thus P ≤ 0 outside the open ρ-ball. The coefficients of J are (1−|j|/L)₊, hence P has no other nonconstant frequencies. Its constant term A = c−d/L ≥ c/2. Let wₕ be the absolute coefficient at h, W their sum over H₀. Then W ≤ (|c−d|+d)Lᵈ ≤ 2dLᵈ. Also W > 0 since P takes a positive value and a nonpositive value. Use τ = A/(2W), or the smaller c/(8dLᵈ).

For a probability measure μ, if the weighted average of |μ̂(h)| with weights wₕ/W is at most τ, every translate of P has integral at least A/2. This isolates every target with the same positive margin. There is no net-size penalty. By weighted Cauchy–Schwarz, failure implies weighted mean **square** greater than τ².

### Heights and hypotheses

**Paper proof.** Before choosing times prescribe a positive nonincreasing function Δ on positive integers such that

~~~math
\|q h\cdot X\|\ge\Delta(q)\qquad (h\in H_0,\ q\ge1).
~~~

One may take the running minimum over rows and smaller arguments. A power law κq⁻ᵛ with κ > 0 and v ≥ 0 is convenient. For X = (α,…,αᵈ), |α| ≤ R with R ≥ 1, the nearest integer p to qh·X gives a nonconstant polynomial

~~~math
F(T)=-p+q\sum_{i=1}^d h_i T^i,\qquad
H(F)\le U(q)=\left\lceil q(1+L\sum_{i=1}^d R^i)\right\rceil .
~~~

Here H is the maximum absolute integer coefficient. This includes the constant term. The following translation makes precise which approximation measures suffice.

**Conditional.** Suppose |α−β| ≥ ψ(T) > 0 for all complex algebraic β of degree ≤ d and primitive minimal polynomial height ≤ T. Every root of F has modulus ≤ 1+U by comparison of the leading term with the geometric sum of the rest. Its primitive minimal polynomial divides F in ℤ[T] up to content by Gauss's lemma. Its leading coefficient has modulus ≤ U, and its roots belong to those of F. Expanding the product of linear factors bounds its height by U(2+U)ᵈ. Multiplying distances over the roots of F with multiplicity, including its leading factor of modulus ≥ 1, gives

~~~math
|F(\alpha)|\ge \min(1,\psi(U(2+U)^d))^d .
~~~

A real-root estimate alone does not justify that product for complex factors. Degree and height conventions matter here.

**Paper proof, cubic test.** Take α = ∛2, d = 2. The cubic has no rational root and is irreducible. For any primitive minimal polynomial G of degree 1 or 2 and height ≤ T, T ≥ 1, the product of G on all three cubic roots is a nonzero integer. Indeed for coefficients u,v,w in increasing order the product is u³+2v³+4w³−6uvw. Factoring G instead expresses the absolute product as its absolute leading coefficient cubed times the product of |β³−2| over its roots. Each root has modulus ≤ 1+T. For the chosen root use |β³−2| ≤ 3(2+T)²|β−α|. Thus the preceding hypothesis holds with

~~~math
\psi(T)=\frac{1}{3T^3(2+T)^2((1+T)^3+2)} .
~~~

Directly using the same integer product for F gives a better bound. All cubic roots have modulus < 2, so |p| ≤ (6L+1)q and both other factors have modulus ≤ (12L+1)q. We may use Δ(q) = ((12L+1)q)⁻². No conjectural independence input is involved.

### Window theorem

**Paper proof.** Now take a ≥ 0 and n ≥ 2 integral. Use the uniform measure on the n shifts bⁱX, a ≤ i < a+n, dilated by m. Set Q = bᵃ⁺ⁿ⁻¹−bᵃ. For i > j in this window substitute **q = bⁱ−bʲ**. The projected separation is ≥ Δ(Q). In the squared Fourier average the diagonal contributes 1/n. Each other term with phase difference t has geometric average of modulus at most

~~~math
\min\left(1,\frac{2}{M|1-e(t)|}\right)\le\frac{1}{2M\|t\|}.
~~~

Averaging the finite test over I proves

~~~math
\frac{\#\{m\in I:\{m b^i X:a\le i<a+n\}\ \mathrm{fails\ coverage}\}}{M}
\le \tau^{-2}\left(\frac1n+\frac1{2M\Delta(Q)}\right).
~~~

For a requested exception η ∈ (0,1), take n ≥ 2/(ητ²) and M ≥ 1/(ητ²Δ(Q)). In the power-law case the second threshold is Qᵛ/(κητ²). Equivalently for fixed M one can fit the window whenever bᵃ(bⁿ⁻¹−1) satisfies this constraint. With fixed a and v > 0, n = ⌊(log_b M)/(2v)⌋ gives O(1/log M). These are sufficient bounds only.

**Finite certificate.** For b = 2, ε = 2/5, the cubic test has L = 4, 80 rows, A = 39/50, W = 197/10. With a = 7, n = 16384, M = n(49Q)² (32806 bits), the bound is 970225/4153344 < 1/4. The checker certifies the nearest-integer and norm estimates for all 80 rows on every pair among the first 12 shifts and the extreme pair. It also certifies actual coverage for m = 1,2,3,7 on just the first 32 shifts, using an 8 by 8 grid of cell centers with the half-cell radius and propagated root enclosure deducted. It does not enumerate that huge interval.

**Paper proof, zero-prefix control.** For the cubic tuple replace X by b⁻ˢX. This preserves rational independence and the limit set, since the orbit agrees after a delay. For any T and multiplier bound B₀, all shifts through T of every such dilation lie within 2B₀bᵀ⁻ˢ of zero. Even d summands fail at the all-halves target if 2dB₀bᵀ⁻ˢ < 1/2−ε, for any fixed ε < 1/2. Taking s arbitrarily large also forces arbitrarily many initial zero digits. The Diophantine constants cannot be discarded. An observed point need not belong to the limit set, and these finite windows do not establish recurrence.


## D2. A linear sample from the limit set

**Paper proof.** Let K ⊆ Tᵈ be forward invariant under multiplication by b. Assume h·K is infinite for every h in H₀. Write S_d for sums of d independently chosen points of K, with repetitions allowed. For any integer n ≥ 2 define

~~~math
B=d\,d!\,L^d,\qquad D=B b^{dn},\qquad
r=\frac{1}{4(b+1)D^2},\qquad \delta=r/B .
~~~

There exist at most d samples, each of the form x,bx,…,bⁿ⁻¹x in K, such that **every** row in H₀ is δ-separated on **at least one** sample. Separation means pairwise circle distances at least δ after projection.

### Escaping short rational relations

Let E be all circle rationals of denominator at most D. This finite set is forward invariant and distinct points have spacing at least D⁻², also across zero. An infinite forward invariant circle set cannot be contained in the union of the closed r-balls around E. Otherwise the centers are unique and the center of the next iterate must be b times the previous center, since (b+1)r < D⁻². The errors multiply exactly by b as br < 1/2. They must all vanish, contradicting infinitude.

Start with the remaining rows H = H₀. Choose h in H and x in K with h·x farther than r from E, using the preceding argument on h·K. Call a row g in H bad if two iterates indexed 0 ≤ j < i < n project closer than δ. For each such g there is a rational y_g of denominator dividing bⁱ−bʲ < bⁿ within δ of g·x. This follows by dividing the nearest-integer relation by the positive difference of powers.

If the bad rows span h over ℚ, select an independent basis G among them, of size s ≤ d. Choose s columns giving a nonzero minor. Cramer's rule gives qh = Σ a_g g with q positive and q, Σ|a_g| ≤ B, since each determinant has modulus at most s! Lˢ. Thus qh·x is within Bδ of Σ a_g y_g. Every preimage of this rational under multiplication by q has denominator at most q times the product of the s denominators, hence ≤ D. One preimage is within Bδ/q ≤ r of h·x, impossible. This step includes nonprimitive rows and all torsion preimages.

Keep the orbit segment and replace H by exactly the bad rows. Their rank has dropped. Repeat until empty. In dimension two the first sample leaves a rank-one set of bad rows, which the same lemma clears in a second round. The argument bypasses the repeated slab intersections in [GF-601](../../phase81/Joint/README.md#uniform-finite-bound-for-tail-limit-sets).

### Consequence for shared multipliers

**Paper proof.** Convolve the uniform laws of these samples, padding to d factors by point masses from K, and dilate by the same m. At each frequency retain just one separated factor to bound the squared modulus of the Fourier product. D1 then gives failure fraction for mS_d at most

~~~math
\tau^{-2}\left(\frac1n+\frac{1}{2M\delta}\right).
~~~

Use n = ⌊(log_b M)/(4d)⌋ ≥ 2 for M ≥ b^(8d). Then 1/δ ≤ 4(b+1)B³√M, giving the explicit bound τ⁻²(4d/log_b M + 2(b+1)B³/√M) = O_{b,d,ε}(1/log M) uniformly in K and the interval start for **each fixed** b,d,ε. No independence of the Fourier factors in m is needed.

For the subsequential limit set K of bⁱX the hypothesis holds if 1,X₁,…,X_d are ℚ-linearly independent. Indeed compactness commutes here with projection of the limit set, and a finite projected limit set would be forward invariant. The projected orbit eventually stays arbitrarily close to this finite set, so the same expanding-error argument with its minimum spacing forces eventual membership. A finite forward orbit is rational, a contradiction. A rational dependence instead gives an integer row annihilating every shift modulo one, excluding some resolution forever.

**Paper proof, sharp number of choices.** In the [sparse construction](../../phase81/Joint/README.md#sharpness-and-scope), coordinate j, 0 ≤ j < d, has ones at an infinite subset of positions 2^(dk+j+1), k ≥ 0, and zeros elsewhere. Each coordinate has uncountably many choices, so successively avoiding the countable algebraic closure of the field already generated permits algebraic independence. The gaps between successive ones in the combined string diverge. Passing to a subsequence with the next one at fixed distance and coordinate, or escaping to infinity, gives exactly

~~~math
K=\{0\}\cup\{b^{-\ell}e_j:\ell\ge1,\ 0\le j<d\}.
~~~

Every listed point occurs by taking those shifts. Fewer than d summands always miss a coordinate, so the all-halves target stays at distance 1/2. Already in dimension two a single sample separated in both coordinate rows has size at most two, since each axis contains at most one selected point. Even S_d is countable and compact here, so no fixed m covers at every resolution. The improvement concerns the rate at fixed resolution. **Open** whether that rate is optimal.

**Finite certificate.** For the 80-row test, the two binary axis starts at depth ℓ = ⌊log₂(2D)⌋+1 separate the active rows. At n = 4,16,64 each sample misses exactly eight rows and the missed sets are disjoint. The checker also tests small rational grids and includes an illustration of a nonprimitive collision modulo six (plus an auxiliary quarter-period average check).


## D3. Outer pair defects in the actual ternary Stoneham orbit

**Paper proof.** For α = Σ_{k≥1} 1/(3ᵏ 2^(3ᵏ)), count pairs outside {00,22} at starts 0 ≤ i < N, using digits i+1 and i+2. Write D₊(N) for this count. Use the [GF-602 floor cuts](../../phase81/Joint/README.md#exact-starts-cuts-and-transfer). Set Qₖ = 2^(3ᵏ), dₖ = 3ᵏQₖ, rₖ = ⌊log₃ dₖ⌋, Lₖ = rₖ₊₁−rₖ. The partial sum is Pₖ = Aₖ/dₖ with

~~~math
A_1=1,\quad A_{k+1}=1+3Q_k^2 A_k,\qquad
R_k=3^{r_k-k} A_k\bmod Q_k .
~~~

As Qₖ₊₁ = Qₖ³, the *initialized* update is

~~~math
R_{k+1}=(3^{r_{k+1}-k-1}+Q_k^2\,3^{L_k}R_k)\bmod Q_{k+1}.
~~~

### The bounded-gap test as an integer weight

In a section abbreviate Q = Qₖ, L = Lₖ. Center Rₖ modulo Q to give y₀ ∈ (−Q/2,Q/2). Center 3yᵢ in the same way to give yᵢ₊₁ and put cᵢ = (3yᵢ−yᵢ₊₁)/Q ∈ {−1,0,1}. Oddness excludes ties. For 0 ≤ j ≤ L set

~~~math
E_k(j)=\sum_{i<j}(y_i/Q)^2,\qquad
W_k(j)=\sum_{i<j}|c_i|,\qquad
B_k(j)=\sum_{i<j}c_i3^{j-1-i}.
~~~

Then Bₖ(j) is the nearest integer to 3ʲy₀/Q by telescoping, and W is the number of nonzero digits in its unique balanced ternary representation (reduce modulo 3 successively). For **every cut**

~~~math
W_k(j)/36\le E_k(j)\le W_k(j)/4+1/8 .
~~~

Indeed a nonzero cᵢ costs at least (1/6)². Summing 3|yᵢ| ≤ Q|cᵢ|+|yᵢ₊₁| gives 2Σ|yᵢ|/Q ≤ W+1/2, and squaring a normalized magnitude costs at most half that magnitude.

**Paper proof.** The following are equivalent.

1. liminf D₊(N)/N > 0.
2. Some H ≥ 1 and η > 0 work for every sufficiently late run of H consecutive levels, with at least one k in the run satisfying Eₖ(Lₖ) ≥ ηLₖ.
3. The same bounded-gap statement holds for Wₖ(Lₖ) with possibly different constants.

To check the transfer, true phases are {3ⁱα}. The [GF-602 inequalities](../../phase81/Joint/README.md#a-finite-conversion-with-an-endpoint-term) bound their total cosine loss V = Σ(1−cos(2π3ⁱα)) by D₊/20 ≤ V and 5V ≤ (5+3√3)D₊+2. On a section the difference between true and partial-sum phases on the circle is at most 2·3ⁱ/dₖ₊₁ by the positive geometric tail bound. Squared distance to zero is 1-Lipschitz on the circle. Thus using jₖ = min(Lₖ,max(0,N−rₖ)) costs less than one in total squared distance per started section, even across a wrap. Include the true initial min(N,r₁) terms. There are J = #{k : rₖ < N} = O(1+log N) sections. Since 8‖x‖² ≤ 1−cos(2πx) ≤ 2π²‖x‖², positive lower density is equivalent to a positive lower normalized sum of these clipped energies.

For rₗ ≤ N < rₗ₊₁ use the preceding H complete sections. Their lengths are each at least a positive H-dependent multiple of N for late l, because rₖ₊₁/rₖ → 3. The incomplete section cannot subtract energy. Conversely if (2) fails, take arbitrarily late runs of H levels with all means below 1/H and stop at their right endpoint. The earlier prefix has relative length ≤ 2⁻ᴴ once ratios exceed two. Let H grow. This proves (1) ⇔ (2), and the weight bounds prove (2) ⇔ (3).

### How many seeds can have exceptionally small complete energy?

**Paper proof.** At k ≥ 2 hold the last numerator update fixed and vary Aₖ₋₁ modulo Qₖ₋₁ in its class 1 modulo 8. This includes the actual seed. There are Qₖ₋₁/8 distinct starts. After division by Qₖ they form a translated uniform grid of step 8/Qₖ₋₁, since every power of 3 is a unit modulo a power of 2. Centering preserves the minimum spacing when there are two or more starts. The nearest integers Bₖ(L) are distinct since 3ᴸ > Qₖ² (subtract the floor cuts). Hence the number with Eₖ(L)/L ≤ 1/2304 is at most

~~~math
\sum_{j\le L/64}{L\choose j}2^j
\le 16^{L/64}(9/8)^L < 3^{10L/64}.
~~~

Here W ≤ L/64, the generating function is evaluated at 1/16, and 16·9⁶⁴ < 3¹⁰·8⁶⁴. Since log₃ Qₖ₋₁ = L/6 + O(1), this bounds the exceptional fraction by O(3^(−L/96)).

**Open, first missing inference.** The estimate counts possible antecedents of one update. The prescribed Aₖ₋₁ is a single member of that grid fixed by all earlier updates. Even a singleton exceptional set at each level could contain the entire initialized path. No distribution of that path on these changing grids has been proved. A sufficient next test is to exclude simultaneous weights ≤ Lᵢ/64 at i = k,k+1 for all sufficiently large k, substituting the displayed affine update before testing the two rounded codes. This particular threshold and gap are stronger than necessary. A proof would give the outer family only. Neither strict discrepancy by the two-family route nor normality follows here.

### Failure on clipped prefixes survives fixed-depth initialization

**Paper proof.** For k ≥ 3 put u = Rₖ mod 8 ∈ {1,3}. The replacement start u is in the same cycle. Indeed 3 has order Qₖ/4 modulo Qₖ, as v₂(3ᵐ−1) = 1 for odd m and 2+v₂(m) for even m by successive squaring from 9. Thus its powers exhaust both classes by cardinality. At j = ⌊log₃ Qₖ⌋−3 the first j phases from u are below 1/27, all pairs are 00 and total cosine loss is < 1 by summing 2π²u²9ⁱ/Qₖ². Here j/Lₖ → 1/2.

More generally, fix t ≥ 1 and vary A_{k−t} in its true class modulo eight, applying **all t subsequent updates**. Changes by 8v alter Rₖ modulo Qₖ by

~~~math
8v\,3^{r_k-(k-t)} Q_k/Q_{k-t}.
~~~

Consequently the representative Rₖ mod (8Qₖ/Qₖ₋ₜ) is attainable and has the same class modulo eight. Its normalized value is positive and < 8/Qₖ₋ₜ. With j = ⌊log₃ Qₖ₋ₜ⌋−4, the first j phases are below 8/243, hence again all pairs are 00 and total loss < 1 by the same geometric bound. Now j/Lₖ → 1/(2·3ᵗ). In either case the omitted true tail adds at most 2·3^(j−Lₖ) to each phase on this prefix, preserving 00 for all sufficiently large k. This disproves a uniform positive saving over such clipped prefixes from any fixed depth of the recurrence with free antecedent. It says nothing adverse about complete sections of the actual seed.

### Signed suffix audit

**Paper proof.** Stitch true digits through r₁, then the digits of Pₖ in positions rₖ+1 through s = rₖ₊₁. Use U = ⌊3ˢPₖ⌋. The true prefix integer is U plus the indicator that the fractional part of 3ˢPₖ plus 3ˢ/dₖ₊₁ reaches one. Indeed 3ˢPₖ₊₁ lies on the 1/Qₖ₊₁ grid and the remaining positive tail is < 2dₖ₊₁/dₖ₊₂ < 1/Qₖ₊₁. A carry turns the trailing twos into zeros and increases the preceding digit. All L section digits equal to 2 would force Rₖ/Qₖ ≥ 1−3^(−L) > 1−1/Qₖ, impossible for 0 < Rₖ ≤ Qₖ−1 since 3ᴸ > Qₖ², so the run of trailing twos stops inside the section and never alters digits of the previous section. Intersect this switched suffix with the section and positions through N **after** computing the full carry, even if N < s. Let Z be the summed intersection length.

True minus stitched pair counts equal +Z for 00, −Z for 22 and zero for other words, each within 4(J+1). Assign pairs by first digit. Inside switched runs the sign is exact. At most two starts touch a pivot, one can enter the run and one crosses the seam per section. A charged first digit at the seam changes from 2 to 0, so the residual per word is still at most one. Include the initial seam and the pair ending at N+1. The two main terms cancel for outer defects. This is the signed [GF-417 transfer](../../phase46/w3-escalation-sol.md) used in GF-602. The energy proof above avoids treating stitched digits as numerical phases.

### Finite evidence and replay

**Finite certificate.** [Checker](check.py) · [Inputs](inputs.json) · [LF output](expected_output.txt). Integer arithmetic and rational enclosures verify the section recurrence independently against sums of the first terms, all 37265 prefix counts through level 9 with one true lookahead digit, and switches at positions 158 and 12427. The smallest of the eight consecutive two-level maxima of the actual complete mean energies lies in [0.083300072,0.083300073). At N = 24846 the final section is half observed with clipped mean in [0.082437948,0.082437949). The level-nine controls with t = 0,1,2 retain respectively 12415, 4135, 1375 bad starts out of 24838. These measurements do not certify future runs.

**External input and scope.** The only prior research results used are the linked repository comparisons and GF-602 finite inequalities. The new arguments are paper proofs. The cited Lean file covers earlier finite lemmas only. No external priority claim, benchmark promotion or change to EOP-01 is intended. The read-only engine command `python -B scripts/arithmetic_research_engine.py catalog` returned a missing data root and no databases. Catalogue coverage is unknown and no engine record was used. Cross-model review is not independent human peer review.

**Finite certificate, Hail.** In a private temporary directory on Hail via SSH with batch mode, run the following commands on LF blobs and remove the directory on exit.

~~~sh
python3 -I -B check.py >plain
python3 -I -B -O check.py >optimized
cmp plain optimized
cmp plain expected_output.txt
cmp optimized expected_output.txt
~~~
