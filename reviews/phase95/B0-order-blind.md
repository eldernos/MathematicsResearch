# B0 · First failure under reordered bases (blind derivation)

**Evidence level: Paper proof.** Not kernel-verified, not independently human peer-reviewed, and not yet cross-model reviewed. No computation is claimed. Base commit `d0402daebb20ddb8d9c2e33dbdec30315055187f`. Sources used: this checkout only, chiefly GF-663, GF-664, GF-674, GF-676 and GF-678 with their notes in `notes/phase93/` and `notes/phase94/`. No priority claim is made. No benchmark status changes.

## 0. Verdict

| Question | Answer |
|---|---|
| One computable irrational, all computable permutations of the bases? | **No.** An explicit permutation, computed uniformly from a program for *x*, gives liminf log *J*/*N* = 0 (§3). |
| One ordering fixed in advance, almost every *x*? | **Yes, for every injective ordering**, with no computability or growth assumption (§2). |
| One computable transcendental *x* for a whole class? | **Yes** for every uniformly total computable array of orderings, hence all primitive-recursive and all clocked polynomial-time injective orderings (§4). |
| A class needing no computability of the order? | **Yes**: b_j ≤ j + j^{o(1)}. The same *x* works for all of them, including orders chosen with knowledge of *x* (§5). |
| Magnitude b_j ≤ C j^d | Worst liminf is exactly I(ε)/d. Even b_j ≤ 3j allows the failure index to exceed any prescribed computable function infinitely often (§5). |
| Computation time | A witness for a class cannot be as cheap as the orders in it: poly-time digits are defeated by an order running in time j^{O(1)} (§6). |

## 1. Conventions

Samples are {b^i x}, 0 ≤ i < N. D*_N is star and D_N extreme discrepancy over half-open intervals, so D*_N ≤ D_N. A base fails if the discrepancy is **> ε** and passes at equality. Logarithms are natural and

~~~math
I(\epsilon)=\inf_{0<p<1-\epsilon}D_{\rm KL}(p+\epsilon\Vert p),
~~~

which is positive, finite, nondecreasing and continuous on (0,1) (GF-663 §2), and computable at rational ε (GF-664).

An **ordering** L = (b_j) is an injective sequence of integers ≥ 2; a permutation is a surjective ordering. J(N,ε) is the least j such that b_j fails at length N, with min ∅ = ∞. The **persistent** index P(N,ε) is the least j such that b_j fails at some M ≥ N. The four variants are J and P, star and extreme. Always

~~~math
P_{\rm ext}\le J_{\rm ext}\le J_{\rm star},\qquad P_{\rm ext}\le P_{\rm star}\le J_{\rm star}.
~~~

The **law** for (L, x) says that log R(N,ε)/N → I(ε) for all four R and all real ε in (0,1). So a lower bound for P_ext and an upper bound for J_star prove everything.

**Exact decisions.** Let x be computable irrational, N ≥ 2 and ε rational. The sorted points z_1 < … < z_N are distinct, irrational and nonzero, so each floor and comparison terminates. Star values are a rational plus or minus one z_i, never equal to ε. With f(i) = i/N − z_i one has D_N = 1/N + max f − min f. The function f cannot be constant, and max f − min f contains a difference z_a − z_c with a ≠ c, which is irrational. Hence D_N ≠ ε too. Both pass/fail predicates are therefore **decidable**, uniformly in (N, b, ε). At N = 1 they are immediate. This uses irrationality as a promise: the procedure need not halt on rational input.

## 2. Theorem A: the law holds for every fixed ordering

**Theorem A.** For every ordering L, for Lebesgue-almost every x the law holds. The order is fixed before x. No computability, growth, monotonicity or shell-density condition is imposed. Consequently any countable family of orderings obeys the law on one full-measure set.

GF-678 treats sets of bases with regular dyadic shell counts and powers of one integer. The point here is that shell regularity is not needed.

### 2.1 Lower bound (passage)

Fix d < ε, g with 2/g < ε − d, and b_0 with d' = d − 2/b_0 > 0. If D_N > ε then some circular arc G with endpoints in (1/g)Z has sample count > N(|G| + d). Cover G by first-level base-b cells, of total length p' ≤ |G| + 2/b. The count in them is Bin(N, p') under Lebesgue measure, including the zeroth digit. It must exceed N(p' + d'). Chernoff and the definition of I give

~~~math
\Pr\{D_N(x;b)>\epsilon\}\le g^2e^{-N I(d')}\qquad(b\ge b_0).              \tag{2.1}
~~~

Let λ < I(ε) and choose d, b_0 with I(d') > λ. The union over the large bases among the first ⌈e^{λN}⌉ positions and over all lengths M ≥ N is summable in N. Each of the finitely many bases below b_0 passes eventually, wherever it sits (Borel's theorem, with exponential tails). Hence P_ext > e^{λN} eventually.

### 2.2 Upper bound (failure)

Let λ > I(ε). Choose λ' in (I(ε), λ) and rationals p, u, κ, τ with v = p − 2u > 0, τ = p + ε + 3κ < 1 and D_KL(τ‖v) < λ'. Take ζ with 2ζ^κ < e^{−2λ}. A Fejér convolution of 1_[u,p−u] of large degree gives a trigonometric polynomial ψ of degree ≤ K with 0 ≤ ψ ≤ 1, mean v, and ψ ≤ ζ off [0,p).

**Drop the zeroth sample**: {x} is common to all bases. Put m = N − 1. Let W_b(x) be the probability of at least ⌈τm⌉ successes in independent auxiliary trials with probabilities ψ(b^i x), 1 ≤ i < N. Then:

* 0 ≤ W_b ≤ 1.
* If D*_N(x;b) ≤ ε and N is large, then at most (τ − κ)m retained points lie in [0,p). So W_b ≤ 2^m ζ^{κm} ≤ e^{−2λm}.
* For b > K+1, no single nonzero frequency row Σ h_i b^i with |h_i| ≤ K vanishes (look at its lowest digit). So ∫W_b = a, where a = Pr{Bin(m,v) ≥ ⌈τm⌉} ≥ e^{−λ'm} for large m.
* If no two nonzero rows for b and c sum to zero, then ∫W_b W_c = a².

**Resonance lemma.** Let b_* = 16K+2. For each c ≥ b_*, the number of b in [b_*, c) admitting nonzero rows with Σ h_i b^i + Σ k_j c^j = 0 is at most (16K+1) K² N².

*Proof.* Let i, j ≥ 1 be the top indices and u, w in [1,K] the magnitudes of the top digits. The lower terms are at most K b^i/(b−1), similarly for c. So u b^i(1+θ) = w c^j(1+θ') with |θ|, |θ'| ≤ K/(b−1) ≤ 1/2. Therefore |i log b + log u − j log c − log w| ≤ 4K/(b−1). If b_1 < b_2 both solve this for fixed (c,i,j,u,w), then log(b_2/b_1) ≤ 8K/(b_1−1). Since log(b_2/b_1) ≥ (b_2−b_1)/b_2 and b_1 ≥ 16K+2, this forces b_2 − b_1 ≤ 16K. ∎

The sizes of the bases are arbitrary: the count is made **from the larger member of each pair**.

Choose b_0 ≥ b_* and let E be any set of M bases ≥ b_0, with S = Σ_{b∈E} W_b. Far covariances vanish. A near product satisfies ∫W_bW_c ≤ ∫W_c = a. Hence

~~~math
\operatorname{Var}S\le C_K N^2 M a,\qquad
\Pr\{S\le Ma/2\}\le\frac{4C_KN^2}{Ma}.                                  \tag{2.2}
~~~

Take E to be the large bases among the first ⌈e^{λN}⌉ positions, so M ≥ e^{λN} − b_0. The right side of (2.2) is summable. Thus S > Ma/2 eventually. If all of E passed, S ≤ M e^{−2λm} < Ma/2. So J_star ≤ e^{λN} + 1 eventually. Intersecting over rational λ, ε and using continuity and monotonicity proves Theorem A. ∎

## 3. The obstruction for computable x

Rational x already violates the law under the identity order, since it is not normal. Let x be computable irrational.

**Weyl lemma.** For fixed N ≥ 2, the vectors (bx, b²x, …, b^{N−1}x) are equidistributed mod 1 as b runs over the integers, because every nonzero character has a polynomial in b with irrational leading coefficient. Hence:

* if N > 1/(1−ε), infinitely many bases **fail** star discrepancy (cluster the last N−1 points near 0);
* if N > 1/ε, infinitely many bases **pass** extreme discrepancy (perturb the points x + i/N).

No normality of x is used. In particular J(N,ε) is finite for all large N.

### 3.1 Forced early failure (uniform in x)

**Theorem B1.** For every computable irrational x and every computable nondecreasing unbounded f, there is a computable permutation L, obtained uniformly from programs for x and f, such that for **every** ε in (0,1) there are infinitely many N with J_star(N,ε) ≤ f(N). Hence all four indices are ≤ f(N) infinitely often, and liminf log R/N = 0 < I(ε).

*Construction.* At stage k let ε_k = 1 − 1/(k+2) and let m positions be filled. Take the first N ≥ k+4 with f(N) ≥ m+1. Search for an unused b with D*_N(x;b) > ε_k; one exists by the lemma, and the test is decidable. Put b at position m+1, then the least unused base at position m+2.

The search halts at every stage, so L is total. It is injective by the freshness test and surjective by the second step. At that N, J_star(N,ε_k) ≤ m+1 ≤ f(N). Failure at ε_k implies failure at every smaller ε. ∎

This is sharp for absolutely normal x: a bounded failure index infinitely often is impossible, since finitely many bases eventually pass.

### 3.2 Forced late failure

**Theorem B2.** If x is computable and absolutely normal and g is computable, there is a computable permutation with J_ext(N,ε) > g(N) infinitely often, for every ε.

*Construction.* Stage k uses ε_k = 1/(k+2). Find N > max(k, 1/ε_k) at which all placed bases pass; normality guarantees one. Append g(N) further unused passing bases, found by search using the Weyl lemma, then the least unused base. ∎

Interleaving the stages of B1 and B2 gives one permutation with both behaviours. Unlike B1, this construction is not uniformly total: on a non-normal input the search for N may hang. The existence statement is a case split, which is legitimate but nonuniform.

**How fast can it grow?** For fixed computable L, x and rational ε, the function N ↦ J(N,ε) is computable for large N. So it can beat any prescribed computable g, but never all of them.

**Persistent indices.** Passage forever is not decidable without onsets, and B2 uses only J. For a general computable absolutely normal x, I have **not** decided whether P can always be pushed above e^{λN}, λ > I. It is not needed for the negative answer, since B1 covers P. It is settled for the witness of §5.

## 4. Positive side: computable witnesses for effective classes

**Theorem C.** Let (L_e) be a uniformly total computable array of orderings. There is a computable transcendental x, in any given rational interval, such that every (L_e, x) obeys the law, with onsets computable from e, rational ε and rational rate slack.

*Proof.* This is the GF-664 selection with the tests of §2. All sets {D_N(x;b) > ε} are finite unions of rational intervals. The bounds (2.1) and (2.2) depend on the ordering only through the finite list of its first ⌈e^{λN}⌉ entries, which is computable from (e,N), and their constants are independent of e. So computable onsets N_{e,ε,λ} make the total measure of all forbidden sets small, with computably small tails. Add the usual neighbourhoods of the roots of each nonzero integer polynomial and select a computable point outside. No independence between rows is used. ∎

**No totality or injectivity test is needed.** Given any total f, define R(f)(n) = f(n) if that value is an integer ≥ 2 not output before, and otherwise the least base not yet output. Then R(f) is total and injective, and R(f) = f whenever f is injective (induction on n). So:

* Apply R to the standard enumeration of primitive-recursive functions. The result is a uniformly total computable array containing **every** primitive-recursive ordering and permutation.
* Apply R to clocked machines (program, constant, exponent; on overrun emit any fixed value). This covers **every** polynomial-time ordering, and likewise any uniformly computable list of time bounds.

Totality of an arbitrary program, injectivity and surjectivity are undecidable, but the theorem never decides them.

**The boundary.** The total computable orderings admit no uniformly total computable enumeration (diagonalization), and by B1 no other method can replace one. The adversary for x is built **after** x and reads x. It is not a row of the array used to select x.

## 5. Magnitude: thresholds for one witness

In addition to the law for a chosen array containing the identity (**W1**), the computable x of Theorem C can be required to satisfy the following, for every rational ε, small rational η > 0 and all N beyond computable onsets.

* **W2.** For every X ≥ 1, at most ηX bases b ≤ X fail D_M at some M ≥ N.
* **W3.** For rational λ > I(ε), at least e^{(λ−I(ε)−η)N} bases b ≤ ⌈e^{λN}⌉ fail D*_N.
* **W4.** For rational A and e^{I(ε)N/2} ≤ X ≤ e^{AN}, at most X e^{−(I(ε)−η)N} bases b ≤ X fail D_M at some M ≥ N.

**Why these are selectable.** Each is a Lebesgue-typical property with effectively summable failure sets.

* **W3** is (2.2) on the bases up to e^{λN}, with a test of budget near I: the number of failures is at least S − M e^{−2λm} ≥ Ma/3.
* **W4** is Markov's inequality applied to (2.1) summed over M ≥ N, at O(N) dyadic values of X. Small bases are excluded by their own eventual passage.
* **W2.** For X < e^{I(ε)N/2} it follows from W1. For larger dyadic X only lengths M ≤ (2/I(ε)) log X matter, again by W1. For each grid arc G take a Fejér majorant ψ with mean ≤ |G|+γ and ψ ≥ 1−ζ on G. Let V_{b,M} be the sum over G of the probability that trials i = 1..M−1 give at least (M−1)(|G|+d') successes. Here γ < d' = d − 3ζ, 2/g < ε − d, and M is large. A failure at large M forces V_{b,M} ≥ 1/2, by Markov applied to the missed hits (omitting the zeroth sample loses at most one hit). The V are bounded, ∫V_{b,M} ≤ g² e^{−ρM} for some ρ > 0, and the resonance lemma gives Var Σ_{b≤X} V_{b,M} = O(M² X). Minkowski over M gives variance O(X log⁴X) with a small mean. So the failure probability is O(log⁴X / X), summable over dyadic X ≥ e^{I(ε)N/2} and then over N.

Call such an x a **witness**. Below, "passes from N" is decidable for bases b ≤ Y: by W1 they all pass at M ≥ (2/I) log Y, so a finite window of lengths suffices.

### 5.1 Polynomial magnitude: b_j ≤ C j^d, d ≥ 1, C ≥ 3

(Injectivity rules out d < 1.)

**Theorem D1.** For every such ordering, computable or not, liminf log P_ext/N ≥ I(ε)/d. Some computable permutation in the class has liminf log J_star/N ≤ I(ε)/d for all ε. So the worst lower exponent of all four variants is exactly I(ε)/d.

*Proof.* The first e^{λN} positions, λ < I/d, carry bases ≤ C e^{dλN}, all of which pass from N by W1. For sharpness, enumerate rational ε_k, each infinitely often. With m positions filled, find N ≥ k and a fresh b ≤ exp((I(ε_k)+1/k)N) with D*_N(x;b) > ε_k. This exists for large N: W1 gives a failing base of that size, and placed bases eventually pass. Set j = max(m+1, ⌈(b/C)^{1/d}⌉), fill the gap with least unused bases other than b (at position l they are ≤ l+2 ≤ C l^d), put b at j, then the least unused base. Then J_star ≤ j ≤ exp((I(ε_k)/d + o(1))N). Use ε_k ↓ ε. ∎

Thus **linear and j^{1+o(1)} magnitude preserve the whole lower law**, for every ordering.

### 5.2 Linear magnitude does not protect the upper side

**Theorem D2.** For every computable g there is a computable permutation with b_j ≤ 3j such that, for every ε, P_ext(N,ε) > g(N) infinitely often.

*Proof.* Stage k uses ε_k = 1/(k+2). Choose N ≥ k beyond the onset of W2 (η = 1/4) such that all m placed bases pass from N. Let H = m + g(N). For l = m+1..H choose the least unused base that passes from N. At most 3l/4 of the bases ≤ 3l fail, so more than l−1 pass, and one is unused. Append the least unused base, which is ≤ H+2. ∎

Interleaving with D1 gives b_j ≤ 3j with liminf log R/N = I(ε) and limsup log R/N = ∞.

### 5.3 The sharp intermediate class: b_j ≤ j + 1 + j^θ, 0 ≤ θ < 1

**Theorem D3.** For **every** ordering in this class, computable or not, and every ε,

~~~math
I(\epsilon)\le\liminf\frac{\log R}{N}\le\limsup\frac{\log R}{N}\le\frac{I(\epsilon)}{1-\theta},
~~~

for all four R. Some computable permutation in the class attains limsup = I(ε)/(1−θ) in all four.

*Proof.* The lower bound is D1 with d = 1. Take λ(1−θ) > I and H = ⌈e^{λN}⌉. The first H positions omit at most H^θ members of [2, H+1+H^θ]. By W3 the number of failures up to H exceeds e^{(λ−I−η)N} > H^θ, so one is among the first H positions.

For sharpness take λ(1−θ) < I, fill up to H = ⌈e^{λN}⌉ greedily with least unused bases passing from N, then append the least unused base. At position l the interval [2, l+1+⌊l^θ⌋] has ⌊l^θ⌋+1 unused members. Its failures number zero while its endpoint is ≤ e^{(I−η)N} (W1), and otherwise at most 3l e^{−(I−η)N} (W4), which is < l^θ because l^{1−θ} ≤ H^{1−θ}. So an admissible base remains. Enumerate rational (ε_k, λ_k) with λ_k ↑ I(ε_k)/(1−θ) and ε_k ↑ ε. ∎

**Corollary.** If b_j ≤ j + j^{o(1)}, the witness obeys the law exactly. This is an uncountable class, containing every bounded-advance order, and it may depend on x. Arbitrary delay of small bases is allowed; only early promotion of large ones is limited. For any fixed θ > 0 the upper law can fail.

## 6. Time: the witness must be more expensive than its class

**Theorem E.** Suppose x has n binary digits computable in time poly(n). Then some permutation computable in time j^{O(1)} (polynomial in the **value** of the position, so exponential in its bit length), with b_j ≤ C j^D, violates the law.

*Proof.* If the identity order violates the extreme law at ε = 1/4 or 1/2, stop. Otherwise put I = I(1/4), I' = I(1/2), D = ⌈4I'/I⌉+1, special positions j_k = 2^{R^k} with a fixed integer R > 4I'/I + 1, and N_k = ⌈(2/I) log j_k⌉. At j_k search the bases 2j_k < b ≤ ⌈e^{2I'N_k}⌉ = j_k^{O(1)}, not used at earlier special positions, for a certified failure:

* approximate the N_k points within 1/32, using O(N_k²) bits of x;
* accept if the approximate D_N exceeds 3/8.

Extreme discrepancy on the circle moves by at most twice the point error, so acceptance implies D_N > 1/4. Every base with true D_N > 1/2 is accepted. Output the first accepted base. If there is none, and at every other position, output the least unused base.

All searches are bounded, so L is total, and position j costs j^{O(1)}. For large k the identity law supplies a base with D_N > 1/2 within the range. Bases ≤ 2j_k pass, and earlier special bases are below 2j_k, so it is fresh. Hence J_ext(N_k,1/4) ≤ j_k ≤ e^{IN_k/2}. ∎

The same bounded search is primitive recursive when the digits of x are. Therefore **no x with primitive-recursive digits satisfies the law for all primitive-recursive orderings**: the witness of Theorem C for that class is computable but not primitive recursive. More generally a witness cannot have digit complexity whose bounded-search closure lies inside the class.

The three resources are separate:

| Resource | What controls | What does not |
|---|---|---|
| Description | A uniform total code for the class permits one witness (C) | Countability of the class alone does not give a computable witness (B1) |
| Magnitude | b_j ≤ j + j^{o(1)} alone preserves the law (D3) | b_j ≤ 3j does not protect the upper side (D2) |
| Time | The witness must outrun the orders it serves (E) | Cheap orders still defeat cheap x; bounded magnitude does not stop this |

No running-time bound is claimed for the selected witness. Whether some x with polynomial-time digits satisfies the law for all orderings computable in time polynomial in **log j** is **open here**: the search in E costs j^{O(1)}, and I found no way to shorten it.

## 7. What does not follow

* B1 applies to every computable irrational, including π, √2 and log 2. It is **not** evidence of nonnormality. The adversarial order is built from the constant itself and exploits infinitely many different bases.
* Base-2 normality is eventual passage of one base. It does not depend on where that base is placed. Nothing here decides it for any classical constant.
* The witness of §§4–5 is a selected number. Its properties transfer to no named constant, and finite digit statistics of a named constant cannot certify them.
* An order fixed independently of a constant falls under Theorem A only for almost every x. Membership of a particular constant in that full-measure set is unknown.
* Theorem A is a first-order rate statement. It asserts none of the logarithmic corrections of GF-678 for reordered bases.

## 8. Points for a hostile review

1. The resonance lemma and the variance bound (2.2), where arbitrary base sizes replace dyadic shells.
2. Removal of the zeroth sample in §2.2 and W2.
3. Irrationality of the extreme discrepancy in §1.
4. The effective selection of W2, which has infinitely many values of X at each N.
5. The freshness and position bounds in D1–D3 and E.
