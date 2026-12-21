# Phase 81 · Wave 2 · Package C adversarial review

Reviewed clean HEAD `6217cefb536d01fb21a7f5911f323fa56aedfb5a`, verified before editing. This is a separate internal reconstruction. Cross-model review is not independent human peer review.

**Overall verdict — REVISE.** For each construction base *b* ≥ 2 and fixed α ∈ [0,1], the largest cylinder mass has exponent *d* = 1 − α at all cuts. The law and support have dimension *d*. For α < 1 the typical finite-state lower bound holds simultaneously in all integer bases. The proposed rational control has Haar marginals over complete classes only. Its ordinary sequence of offsets fails Weyl equidistribution.

| Claim | Verdict | Main locator in the [reviewed note](../../notes/phase81/Primes/README.md) | Strongest surviving result |
| --- | --- | --- | --- |
| C81-1 | ACCEPT WITH MINOR REVISIONS | 19–47, 86–200 | (1.8)–(1.10), uniform in α, and sublinear absolute normality |
| C81-2 | REVISE | 208–276 | (1.12)–(1.14), including fixed-α second order. Restrict the local obstruction |
| C81-3 | ACCEPT WITH MINOR REVISIONS | 288–343 | All dimension equalities, interior continuity and subcritical energy |
| C81-4 | REVISE | 53, 349–437 | Both entropy lower bounds and (2.12). Correct the identifications and justify the examples |
| C81-5 | REVISE | 443–562, 695–696 | Weyl reduction, exact residues, (3.7)–(3.11) with classwise marginals. Natural order stays open |
| C81-6 | REVISE | 566–689, checker 1–1259 | Seven plausible theorem statements in six groups. Both finite replays match, with narrower coverage |

## Dependencies and scope

I used the [dispatch](../../docs/phase81-dispatch.md) lines 47–51, 81–89 and 127–137, [GF-595 and GF-596](../../docs/registry/GF.toml#L10657), [BA-316](../../docs/barriers.md#ba-316) and the [Phase 80 proof](../../notes/phase80/Primes/README.md) §§1–3. The [Lean core](../../NormalityChecker/Phase80PrimeOrder.lean) lines 25–32, 64–69, 171–197 and 218–242 supplies shifted rational sums, denominator, finite tail, span and counting lemmas. The prime lists are distinct by construction. The tail lemma needs a nonempty prime list and `Nodup`, and the denominator lemma needs prime entries and `Nodup`. Neither authenticates an arbitrary list with repeated primes. The infinite tail, unique lift and branching argument remain on paper.

C81-1 uses those estimates and full-class prime counts. C81-2 adds capacity and optionally Brun–Titchmarsh. C81-3 uses C81-1 and the elementary cover of C81-2. C81-4 uses C81-1 directly and external input for the finite-state characterization. C81-5 uses GF-595, BA-316 and PNT independently. C81-6 supplies finite diagnostics only. No dependence on the binary-gap input of GF-596, no transfer to [BC-48](../../docs/constants/bc-48.md), which concatenates prime digits, and no benchmark change.

## C81-1 · Lean-supported paper proof

**Reconstruction.** Division by *B* = b^(k−s) partitions the class into half-open integer intervals of width *B*, intersected with the class. For s = 0 the index is 0. Otherwise there are (b−1)b^(s−1) indices, including the single binary leading pattern at s = 1. At s = k every fiber has size one before primality filtering. Binary s = k−1 leaves at most one prime for k ≥ 3, since the even endpoint is composite. The restriction matters at k = 2 where [2,4) contains both 2 and 3. The binary length-one class is empty.

For arbitrary counts 0 ≤ rᵤ ≤ mᵤ with sum R, the multinomial count of words with histogram r is at most Q^R. Multiply by rᵤ! ≤ (mᵤ)ᵣᵤ for the weak form. For the strong form multiply the histogram inequality by ∏mᵤ^rᵤ and use mᵤ^rᵤ rᵤ! ≤ rᵤ^rᵤ (mᵤ)ᵣᵤ. Zero draws, empty index sets and zero pools give unit factors. An ordered prefix in one pool has (m−r)! completions, so every history in (1.7) has the same mass. This handles any unfinished draw without replacement.

The first future term exceeds b^(−Sⱼ−1). Telescoping leaves strict slack at the first ordinary prime and allows at most one exceptional b, adding at most b^(−Sⱼ−2). For interior slots with k ≥ 2 and j ≥ 2 the enlarged target has width L = b^(−n) + (τ*−1/b)b^(−Sⱼ) < 3/4 and the candidate span is at most 1/4. Thus only one translate can meet it whatever the incoming offset. Strict tail endpoints keep the enlarged interval open even for closed targets or a singleton. The prime diameter is strictly below b^(Sⱼ+1−n) + bτ* − 1. For odd candidates this gives at most b choices before J and at most b^(K−ℓ+1) at J, including τ* = 1+b^(−2) in class 2. Count k = 1 and binary k = 2 directly, which also covers j = 1. Restricting admissible completions can only decrease the count. The numerator exponent is J + K − ℓ. Adding n gives ∑(k+1)mₖ over k < K plus (K+1)R. This proves (1.8).

**Earliest defects and corrections.** At line 158, η₁ includes s₀/0, possible already at b = 10, n = 3. Start the maximum at max(1,⌊K/2⌋). Line 178 needs the per-class cap by 1 *before* discarding the minima in the branching product. A minimum on the whole product alone does not permit deleting a factor greater than 1. Alternatively absorb the bounded early product into O_b(1). In line 200 take K ≥ 2K₀ or include the bounded initial classes separately. Read the prior denominator comparison at line 50 as referring to the **shifted** partial sum. For b = 2, p₁ = 3, p₂ = 2 the unshifted sum is 11/12 and the shifted denominator is 3.

**Uniformity passes.** By [Montgomery–Vaughan, Theorem 6.9 (6.14), p. 179](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/10.0_pp_168_198_The_Prime_Number_Theorem.pdf#page=12), mₖ ≍_b b^k/k for large k. Class K−1 alone gives n ≫_b b^K and the sum through K gives the reverse inequality. In the exponent the unfinished-slot excess α(K−ℓ) ≤ K. The remaining active loss x(K+1+log_b e−log_b x) is increasing up to b^K, so even R = 1 costs at most m_K log_b(e A_b K). Splitting at K/2 gives total O_b(b^K log K/K). All thresholds here depend only on b and log log n is positive from 3 onward. Thus C_b really is uniform on the closed parameter interval. Replacing α by η_K on the final half and paying O_b(K b^(K/2)) earlier gives o(n) for any sublinear schedule. GF-595 Theorem 3.2 applies, including α = 0. At α = 1 all histories are deterministic.

## C81-2 · Lean-supported paper proof and controls

**Passed.** A history through J confines every completion to an open interval of width (τⱼ−1/b)b^(−Sⱼ) < b^(−n). Projection gives one arc and at most two aligned cells modulo b^n, including wraparound and grid boundaries. Hence the respective maxima are at least 1/H and 1/(2H), H = |ℋⱼ|. Capacity gives log_b H ≤ d(n+K−ℓ)+J, with K = O_b(log n) and J = O_b(n/log n) irrespective of α. This proves the uniform leading law.

**First failure, line 261.** For sₖ = 0 the only u is 0 and uyₖ−1 = −1. This persists for α = 0 and can occur above the stated threshold for small positive α. Use x = max(1,uyₖ−1) and y = yₖ. The interval (x,x+y] contains every relevant prime, including at u = 0. [Montgomery–Vaughan (1973), Theorem 2, (1.12), p. 121](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3) gives the strict bound for x > 0, y > 1. [Their book, Theorem 3.9, p. 90](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/07.0_pp_76_107_Principles_and_first_examples_of_sieve_methods.pdf#page=15) includes an error factor and y ≥ 2q. Its notes on p. 102 discuss removal. Correct both page references. For fixed d > 0 the resulting log capacity is ≤ dk − log_b(d k log b/(2b)). The completed K−1 term alone saves ≫_{b,α} b^K log K/K. Shrink the constant to absorb d(K−ℓ), log_b 2 and initial costs. This proves (1.14) eventually, without uniformity as α tends to 1.

**Controls, lines 271–276.**

- Balancing sizes a ≥ c+2 changes the factorial product by (c+1)/a < 1. Strict improvement requires imbalance. The actual profile [1,1] at (2,4,1/2) and nine zeros plus seven ones at (2,6,5/6) already minimize it. Delete the universal strict claim. A full-class product says little about the first draws.
- **1A** passes for clumping in every class, which recovers α = 0. The single 255! > 16^255 example only violates the finite cap. A finite modification alone cannot change the asymptotic exponent.
- **1B** passes. Width b^⌊log_b k⌋ ≤ k gives log_b H ≤ J log_b K and exponent zero by the same cover. Bounded mean size does not bound every pool.
- **1C** shows a deterministic initial history and a tree survival factor of one. The actual conditional mass of an aligned cell need only be at least 1/2, since the tail can straddle a boundary. A finite example and one synthetic profile cannot refute a little-o assertion along unbounded actual prime classes at fixed α < 1. Restrict to the finite obstruction or to abstract profiles with arbitrarily long deterministic initial segments. The count of digits in pools of size ≤ b is negligible at fixed α < 1 only. The uniform global argument uses the factorial estimate above.

## C81-3 · Paper proof

**Passed conclusions.** For b ≥ 3 the first term and tail give 1/b < U_b < 47/54. The two binary heads 7/6 and 11/12 have remaining tail in (1/32,1/16), giving the stated interior branches. Agreement through class K makes the real difference O_b(b^(−S_{M_K})). The compact product maps continuously away from integers, and every nonempty cylinder has positive mass. Thus the fractional image equals the support K_α. The two separated binary pieces translate individually, preserving dimensions.

**First corrections.** Line 303 uses full-measure infima, conventionally upper measure dimensions. The lower ones agree here since the mass argument works for every positive-measure Borel set. Line 320 should say K_α for b = 2. At line 327 the last strict comparison reads 1 < 1 when ε = d. Use ≤ and the trivial bound for ε ≥ d. At line 329 the energy constant can depend on α via ε. Layer cake adds 1 to the displayed integral and its remainder converges for 0 < s < d.

At line 337 the raw intervals above 1 miss their fractional images. Translate the binary branch or close the ≤ 2H aligned cells of line 331. At line 339, {0,1/2} is not contained in B(0,1/2). Replace arbitrary cover sets by their closed interval hulls, use radius d′+η for diameter d′ and let η decrease to zero (use the trivial bound above radius 1). This handles measurability and zero diameters as well.

**Dimension check.** At scale b^(−n), the mass bound yields lower local dimension ≥ d everywhere, taking log 0 = −∞. The light cells have total mass ≤ b^(−εn+O_b(n/log n)), summable. The containing half-open cell lies in the ball of its own width. Interpolation and countably many ε give upper local dimension ≤ d almost everywhere. In fact each support point has a realizing history whose whole image lies in that ball for large n, giving mass ≥ 1/H directly. The cover bounds upper box dimension by d, and positive mass forces Hausdorff dimension ≥ d by the corrected cover argument. Both packing dimensions and lower box dimension are squeezed as in (2.2). This includes dimension one at α = 0 without claiming absolute continuity, and a single atom of dimension zero at α = 1.

## C81-4 · Paper proof with external identification

**First failure, lines 53 and 390.** The cited numbers do not jointly give the claimed sliding equalities by substitution. I checked these primary texts on 2026-12-20.

- Bourke, Hitchcock and Vinodchandran, [Entropy rates and finite-state dimension](https://doi.org/10.1016/j.tcs.2005.09.040), TCS 349 (2005), 392–406. In the [author manuscript](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf#page=12) the alphabet is binary, the counts are aligned, 5.3 concerns compression, 5.4 and 5.10 give the strong and lower dimension identities respectively, and 6.1 is the normality criterion. I verified the publication metadata and manuscript numbering, not the journal's internal pagination.
- Case and Lutz, [Finite-State Mutual Dimension, arXiv:2109.14574v1, §4](https://arxiv.org/html/2109.14574v1#S4), Thm. 4.9 states both single-sequence aligned identities for finite alphabets, citing BHV. Thm. 4.11 is about mutual dimension. The normalization is Shannon bits divided by L log₂ g, exactly (2.6). Their n counts blocks, here q = ⌊m/L⌋, and their outer operation is a **limit** in L. They state the characterization by attribution. The binary manuscript alone does not document the arbitrary-alphabet version.

For (2.12) **only** Thm. 4.9 and the uniform-in-width conclusion after taking each prefix liminf are needed. For the infimum in (2.8), an aligned tL-block has entropy at most the sum of its t component entropies, bounded by t times the entropy of their pooled law by concavity. Dropping fewer than t short blocks is negligible at fixed t,L. Thus the normalized rates at multiples are ≤ the rate at L, for either prefix limit. The cited outer limit therefore equals the infimum. Delete the additional universal sliding equalities unless a separate bridge is supplied. [Kozachinskiy–Shen, Theorem 1](https://www.lirmm.fr/~ashen/racaf/2019-fct-shen-kozachinsky.pdf#page=3) treats the binary lower case. At fixed width the periodic string 0101… has aligned pair entropy 0 and sliding pair entropy approaching 1/2. The counting proof does not require their equality.

**Direct verification.** The c term in (∑c)^q is q!∏c^c/∏c!, proving (2.9), with both sides 1 for q = 0 even on the empty alphabet. A type below β has at most g^(βqL) aligned orderings. Multiply by the number of weak compositions and the g^(m−qL) tails. For sliding windows qᵣ = ⌊(m−r)/L⌋ sums to m−L+1. Concavity forces one low-entropy offset, leaving at most 2L−2 free digits. The union over L offsets costs a fixed factor. For fixed g,L and β = d−1/t ≥ 0, each g-cell meets at most two b-cells at n = ⌊m log_b g⌋, giving total bad mass ≤ g^(−m/t+o(m)). Summability and countable intersection over g,L,t give both lower bounds on one event **per α**. No uniformity in g or L is needed. Singletons have zero mass for d > 0, so rational values form a null event. At d = 0 neither irrationality nor positive individual dimension follows.

**Separators, lines 427–437.** For the [truncated model](../../notes/phase78/Primes/README.md), [blockVal](../../NormalityChecker/Phase78PrimeBlocks.lean#L204) has ≤ b preimages per complete word, including the exceptional zero block at p = b. The ℓ observed digits of the final block are a prefix with b^(K−ℓ) possible completions, giving the same branching bound. GF-590 Theorem 2.4 uses class counts and bounded multiplicity, invariant under reordering. Thus even zero support dimension permits normal strings. Empty indices contribute no digits, so the alleged sweep of all patterns does not prove an additive orbit-entropy decomposition.

Supply the omitted justification for the high-dimension examples. For uniform allowed L-blocks put A = g^L−1. Every prefix of length m has mass ≤ A^(−⌊m/L⌋), and there are A^q prefixes at length qL. This gives measure dimension log_g(A)/L, and the same type argument gives the typical lower finite-state bound. Width L gives the matching upper bound. Every interval of 2L−1 digits contains an aligned block. The zero frequency tends by the strong law to (g^(L−1)−1)/A < 1/g. Thus the all-radix example also fails simple normality. Exclude the null eventually maximal tails for greedy expansions. Digit omission alone only attains log_g(g−1). For biased binary digits the strong law gives prefix log mass per digit tending to minus the binary entropy. Restrict to eventual two-sided cylinder mass bounds with a fixed starting index, then take the countable union over starting indices and let the tolerance vanish for the Hausdorff equality. For each aligned width, the block frequencies converge to the product law, giving both finite-state equalities. These examples rule out a normality inference from a lower bound below one.

## C81-5 · Paper proof, with a failed global control

**Passed.** Scaling a partial sum through the next block gives (3.2), and an earlier class member t receives exactly (m−t)k+k−1 powers in (3.3). Off-base primes never divide a power of b. In binary the contribution from 3 is always 1/3 or 2/3. Multiplication by h can still kill a residue when pᵢ divides h. At distance s from the slot end the perturbation is bounded by min(2,5π|h|b^(−s)/2). Sum the constant part through ⌊log_b(5π|h|/4)⌋ and the geometric remainder thereafter. The same estimate bounds a partial final slot by positivity. This gives (3.5) for every N ≥ 1 and O_{b,h}(1/log N) asymptotically. Weyl's criterion applies to **all** shifts. For k ≥ 3 the exceptional prime is gone, giving the stated 2π|h|b^(r−k) class error.

PNT is uniform on the fixed scaled interval. Take k ≥ 2 in line 518 to avoid including a prime right endpoint b at k = 1. Substitution v = 1/(bt) gives weight v^(−2)/(b−1). In binary the sine contribution on [5/8,7/8] alone is below −7/40. In ternary the unnormalized real part is at most −3/4+8/(9π) < −49/108. For b ≥ 4 the paired sine integral on [1/4,3/8] exceeds 448/1125 and the unpaired loss is at most π/(b−1)² < 7/20. All three signs and margins in (3.8) pass. Zero offset represents the truncated slot start only up to a block-scale error. BA-316 gives phase 1 before exponentiation and hence Fourier value 1, with binary orbit defect 2/3 for the tail-included artificial remainders.

**Earliest scope failure, lines 62, 72 and 529–533.** Equation (3.9) is true. Over one complete class the scaled prime coordinate u = (p−a)/((b−1)a), a = b^(k−1), tends in law to uniform by (3.7). But stop the entire sequence at primes below a(1+(b−1)t), 0 < t < 1. Earlier classes contain asymptotically a/log a primes and have limiting fraction t below u = t by summing the complete-class estimates. The partial class adds asymptotically (b−1)t a/log a primes, all below t. The prefix fraction therefore tends to

> b t / (1+(b−1)t), which exceeds t.

For binary t = 1/2 it tends to 2/3, versus 1/2 at class ends. The ordinary Weyl assertion is false. Restrict the marginal claim everywhere to complete classes. The BA-316 density likewise describes complete classes. Neither artificial control obeys (3.2). For example in binary the proposed Haar offsets start 0, 1/2 whereas the recurrence requires 0, 0.

**The binary obstruction survives.** The mixed fractional part u²/(1+u) lies in (0,1/2) for k ≥ 3. Even adding the natural future tail preserves the bit, since the margin (1−u)(1+2u)/(2(1+u)) ≥ 1/(2a) = 2^(−k) exceeds the scaled tail. This concerns one leading bit per slot. The limiting imaginary part is nonnegative throughout the integral, with sine ≥ 1/2 on [1/2,7/8] since the doubled phase runs from 1/3 to 49/60. This proves ≥ 3/16.

**Second failure, lines 551 and 695–696.** Equation (3.11) is exact. Vanishing of a product mean does not require vanishing covariance. For example let X be the limiting next-prime unit phase with mean I ≠ 0 and |I| < 1. Given X choose a unit phase Y with conditional mean (1−I conjugate(X))/2, attainable by mixing two antipodes. Then E[XY] = 0 but E[Y] = (1−|I|²)/2 ≠ 0. This tests the claimed inference only. Slot starts have density J(N)/N → 0, so their cancellation is no necessary consequence of full normality. Persistent residues rule out exact deletion of an omitted off-base term by coprimality, without ruling out cancellation or approximation in averages. Keep the coupled test and remove the stronger necessity and bounded-lag conclusions.

The suggested Fourier ℓ¹ test is impossible literally. Each finite post-pool law has finite rational support, so every multiple of a common denominator has Fourier coefficient 1. Use a finite frequency range or smoothing, and do not presume a prime asymptotic in each pool. No normality, simple normality or irrationality of natural order follows.

## C81-6 · Candidate statements and finite certificate

**First defect, line 570.** There are six targets but seven theorem signatures, plus two definitions. This is a static review against the public imports and Lean v4.36.0 definitions. The fenced `sorry` sketches were neither compiled nor proved. Keep them out of the kernel-verified label.

| Lines and target | Type and boundary audit |
| --- | --- |
| 587–602 · 1 | Natural division and Ico implement the range and cap for any u, including outside the set. hk and hs prevent truncated subtraction errors. A Finset records membership, with increasing traversal a separate convention. The statement gives containment and bounds, omitting the converse interval characterization and parity refinement. |
| 607–611 · 2a | ∑r is natural. Pointwise hr gives descFactorial ≥ r!, then apply Phase80 multinomial. Empty U gives 1 ≤ 1. |
| 616–621 · 2b | Correct orientation and exponents by the product argument in C81-1. Factors with r = 0 are one even when m = 0. |
| 625–629 · 3 | Each falling product ≤ C^r. C = 0 forces all counts zero and gives equality, also for empty U. |
| 634–650 · 4 | hR_eq, hrK and the Icc schedule cover all sums. K = 1 empties Ico, R = 1 makes R−1 zero, ℓ = K leaves the last exponent 1. In ℕ the active numerator exponent plus active n equals (K+1)R, also at ℓ = 1. This clears the second ratio only. No orbit or first branching inequality is encoded. |
| 654–658 · 5 | Natural weighted multinomial term. All-zero counts and empty S give 1 ≤ 1. The finite set removes duplicate indices. |
| 663–667 · 6 | Each old exponent increases by k = blockLen b q ≥ 1. The new exponent 2k−1 equals k+(k−1). Rational casts, totalized division at q = 0, b = 0 or 1, repeated entries and p = [] all respect the equality. No primality or Nodup is needed. The fractional recurrence is a paper corollary. |

**Coverage audit.** I compared [inputs](../../notes/phase81/Primes/inputs.json), the [checker](../../notes/phase81/Primes/check_prime_prefix_pools.py) and [reference](../../notes/phase81/Primes/expected_output.txt). The runs are deterministic without sampling seeds. Explicit `require` calls survive optimization.

1. Lines 33–98 and 339–462 sieve through 105000, beyond the largest endpoint 100000. Eight α values times 43 classes give 344 partitions. The 5,799 fiber tests include 26 repeated u = 0 probes at s = 0. The empty and singleton counts refer to prime pools over the partitions.
2. Lines 463–780 enumerate products of permutations, including the empty tuple. For five slopes in input order the binary totals are 960, 960, 48, 8, 1 through S₁₁ = 43 and the ternary totals 720, 72, 24, 2, 1 through S₉ = 22. The 230 checks cover n = 1…30 and 1…16 respectively. The upper endpoint index uses ceil(b^n hi)−1 correctly. These are aligned enclosure counts, without an arbitrary-offset search. Midpoints at 674–677 need not be realizable completions. The union test at 714–732 suffices for pigeonholing given the tail lemma. The script checks 1A and the synthetic 1C, not 1B.
3. Lines 782–877 enumerate 1,000 weak compositions for alphabet sizes 1…4 and q = 0…9. The exact low-type totals use multiplicities, comparing against a relaxed polynomial factor. The 2,260 radix checks cover all indices up to g^m = 256 and seven selected indices thereafter. A separate direct enumeration on Hail gave aligned/sliding low counts 26/26, 184/30 and 765/765 in input order. The code comment at 865 should say *aligned* 0000 avoidance. The guaranteed sliding omission is 0⁷.
4. Lines 880–953 compare direct rational append and modular recurrence for 4 × 70 slots. The off-base count is 4 × 2415 − (69+68+137+136) = 9250. The class runs total 172+129+168 = 469. These use natural prime lists.
5. Lines 104–336 and 956–1197 use the Gaussian identity with angle in (0,4/5), 14 alternating arctangent pairs, five Taylor pairs on angles below 1, correct octant signs, outward dyadics and squared modulus bounds. The 80-bit phase enclosure uses 8 > 2π for interior extrema and a rational fallback at wraps. The exact recurrence cross-check here covers the first 45 slots. Line 991 mislabels sin(2π·5/6) as −1/2, while line 999 correctly checks −√3/2. The zero-offset finite classes cannot certify the limiting integral as line 688 suggests. BA-316 is tested at k = 3, b = 2,3,10, h = 1,2,−3 and r = 0,1,2. Haar samples are binary k = 6,8,10,12. The three natural terminal brackets match the table at line 562.
6. Lines 1184–1189 test the **larger** per-slot constant 4+2b/(b−1), so the check alone cannot certify (3.5) as stated. Lines 1200–1240 pass the four AST tests but list only four witness snippets. In particular the K = R = ℓ = 1 snippet compares 2 ≤ 4, omitting Num = 2 on the left, which should give 4 ≤ 4. Check 2 separately tests genuine ternary K = 1. There is no general empty-set exercise for 2b, 3 or 5. Replace “every boundary” with the actual cases, correct the substitution and test the smaller sufficient constant below or relabel the comparison.

**Additional check on Hail.** In a separate cleaned private archive I generated primes through 4095 by trial division (564 total, 255 in the last binary class). For h = 1 and each configured J, I formed the unshifted rational heads Aᵢ directly. At each shift t in slot i I compared e(b^t Aᵢ) with e(b^t A_{J+12}) using the checker's trig intervals, adding 2π_hi b^(t−S_{J+12}) to each component error since any exceptional prime had already occurred. I summed componentwise absolute bounds and took the Euclidean norm divided by J, rounding up to thousandths. The upper bounds were 3.318, 1.648 and 0.195 for (b,J,N) = (2,30,169), (3,25,89), (10,20,36). Each is strictly below 2b/(b−1), sufficient for (3.5). This supplementary check shares the trig primitives. It does not expand the original checker's coverage.

### Replay receipt

On 2026-12-20 I streamed the following archive as binary stdin via `ssh -o BatchMode=yes hail`. The remote shell used umask 077, `mktemp -d /tmp/p81C-review.XXXXXXXX`, tar extraction and an EXIT trap. Hail reported Linux 7.0.0-43-generic x86_64, AMD Ryzen 7 7730U and Python 3.14.4. Both private directories were confirmed removed. No WSL or shared timing workspace was used.

```sh
git -c core.autocrlf=false archive --format=tar 6217cefb536d01fb21a7f5911f323fa56aedfb5a -- notes/phase81/Primes
# On Hail from the private extraction root
p=notes/phase81/Primes
python3 -I -B "$p/check_prime_prefix_pools.py" > plain
cmp "$p/expected_output.txt" plain
python3 -I -B -O "$p/check_prime_prefix_pools.py" > optimized
cmp "$p/expected_output.txt" optimized
cmp plain optimized
```

Both runs exited 0 in 4.199 s and 4.247 s respectively. All three comparisons passed. All four committed files passed before/after SHA-256 verification.

| LF artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| README.md | 102452 | `f440b069817c190204448b1fa27dff489c01b59583f9d7b0b32db7d9dca5ab64` |
| inputs.json | 1733 | `6799fb431d72b3fa0c91bab41f78c1560e0307fa8b376ee886facc395a733f17` |
| check_prime_prefix_pools.py | 57056 | `5d769965713d105ba1fe572a930dc06ac9e228e739261500426826836868e37c` |
| expected_output.txt, plain and optimized individually | 2483 | `f30edc1a6efba8373296d94ea2d46ab8638996ed0711199836864e7aa69e52aa` |

**Disposition.** Retain the quantitative results with the local proof corrections above. Restrict the controls and evidence descriptions before publication. The decisive arithmetic question remains cancellation of the actual all-shift coupled sum, including partial classes.
