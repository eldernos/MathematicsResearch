# Phase 86 E · Independent endpoint review

**Revise before registration.** The main construction and exceptional-character criteria survive. Two statements in the [endpoint note](../../notes/phase86/Endpoints/README.md) fail even on its own examples. Three complementary pairs can recover π², and the harmonic weights change the prefix scale. Several finite-certificate labels also need correction. **No new digit statistic for unchanged ln 2, π² or ζ(3)** (BC-09, BC-12, BC-22). No status changes.

Independent AI review against [dispatch D and E](../../docs/phase86-dispatch.md). I read the proposed proofs and rederived the key steps. Cross-model review is not independent human peer review. Finite checks establish only finite facts.

## Pins and disposition

| Object | Verified revision or tree |
| --- | --- |
| Clean review base | `02472f79a3478797ef51a2d3c4df86a4dc789519`, tree `25323220890a97a2dfd8170cd3dd0f6d221bf7e4` |
| E builder → integration | `754099af4dc806dded3aee2b8d3f5e0e44030d3a` → `5376f4dd7bff2971a4dd561cc5de859b8cca6014` |
| Endpoints at both and base | `03ded3bfb8d5ca656bd371f62cc074bf7a28ac91` |
| D and base Mixed tree | `e18137d96adcf67073b5b7d64738c7bdf820b76a` gives `a28a24cf5d0e37218fdabdae48f1b2e7f7a6a073` at both |
| [D proof review](D-review.md) and [selector review](D-selector.md) | `82dde9e7cf591cbd20ff8e662955606bf74ed2ad` and `64f72d89a732833c3d3c5c46b0f8571a75a1b0e4` |

Both integration pins are ancestors of the base. The D reviews examined `c322301126ba16509fbbe8bf44abfe3f0d421d71`. I diffed Mixed from there to the D pin. The changes implement R1–R4 on restricted denominators, the deterministic field, scope and fixed mesh parameters. The selector is unchanged. Use the [actual theorem §§2, 5–6](../../notes/phase86/Mixed/README.md) and [selector](../../notes/phase86/Mixed/Selector.md) in place of E's provisional interface references.

| Claim | Verdict at these pins |
| --- | --- |
| E0, E1.0 | Accept identities, maps, defects and additivity as paper proofs. Repair the allocation description and irrationality claims. |
| E1-T/A, E2-M for T/A | Paper deductions from D, both almost surely and separately for EqualRate86. Update the conditional labels. |
| E1-R, E2-M and B4(ii) per-set finiteness for R | Conditional on the corresponding harmonic cancellation hypothesis. D covers the first coordinate. |
| E2-A/T and atom thresholds | Accept on the respective affine spaces. Reject the unrestricted complementary-pair summary. |
| B1–B4 | Accept after scope, scale, citation and parameter repairs below. B3 limits the specified transfer. |
| Checker | Reproducible. Accept exact algebra and floor tests. Correct numerical guarantees and output before citing the transcript as a certificate. |

## Strongest combined result

One cube-root draw works almost surely for **all** proper nonempty label sets chosen even after sampling. Separately, one EqualRate86 stream works for all of them. For each such set the five coordinates

~~~math
(L(S),P^{\rm t}(S),Z^{\rm t}(S),P^{\rm a}(S),Z^{\rm a}(S))
~~~

are **jointly absolutely normal**. This deduction strengthens the two separate triples. A constant character on the full three-dimensional input first loses its triangular Z coefficient by the cubic term, then its triangular P coefficient by the quadratic term. The three remaining linear rows have determinant 96/7. Repeating L(S) in a sixth slot would give an identically zero difference. No independence of the totals is used.

Indeed the same odd slot owns both indices at all orders, including slot 1 with label 0, and the same ordered incomplete tail applies. The three prefactors have distinct leading orders 1, 2, 3, all with coefficient 3/2. They are legal strictly proper rational functions. Keep the three channels separate. For membership columns cᵢ and V spanned by cᵢ−c₀ the affine domain is exactly the product of Xₛc₀+V, since each order has its own copy of V. This is a domain for identities, not a claim that all points occur. A single proper set gives ℝ³. The full set gives a point. For complements the polynomial ℓ₁+ℓ₂−L vanishes on restriction and cannot be inverted.

Take D's fixed countable field containing all allowed totals and restrict coefficients to ℚ(L,D,T) as needed. The deterministic field also contains these totals. D takes all finite restrictions simultaneously, then inserts the chosen pattern. This gives one partition for T and A, including mixed finite lists by testing each character on the shared domain. The separate E2 criteria apply to homogeneous lists. No stream identification with LS-44, LS-47 or another algorithm follows. No Lean normality claim follows from D's finite lemmas.

## Identities, weights and cost

- The log series gives L. Differentiation gives the reflection identity [DLMF 25.12.6](https://dlmf.nist.gov/25.12#E6), with the Basel value [Euler E41, §11, translation v2](https://arxiv.org/pdf/math/0506415#page=5). For E0(iii) the Landen substitution gives Li₂(1−1/x)=−Li₂(1−x)−log²(x)/2. The derivative of the three trilogarithms cancels the elementary terms of g. Its limits give 2T−3ζ(3)/4=ζ(3)−ζ(2)L+L³/3. Thus D=π²/12−L²/2 and T=7ζ(3)/8−π²L/12+L³/6. This verifies the signs without relying on a historical attribution or an unchecked page in Lewin.
- Independently, consecutive differences of Hₙ² are 2Hₙ₋₁/n+1/n². Hence (1−x)∑Hₙ²xⁿ=ℓ²+Li₂(x), using the analogous first-power sum and ℓ=−log(1−x). Apply x d/dx to E0(iv) and compare the zero constants. Both rational series follow. These identities alone carry no novelty claim.
- The inverse, Jacobian and disjoint cross terms check, including the cubic contribution (8/7)ℓ₁ℓ₂(ℓ₁+ℓ₂). Absolute convergence and disjoint membership prove countable additivity for A and R. **Fix §3.** With LD indexed by 1/(ab²), A selects **b**, the D index. Selecting a gives L(S)D. In L³ choose any one designated index. R selects the sum of indices. Neither is a selection from the ordinary reciprocal cubes.
- **Fix E1.0(3) and §4.** Irrationality alone does not exclude a rational value of a quadratic. Use transcendence of L for the third weight, e.g. [Hermite–Lindemann, AFP, p. 23, transcendental-Ln](https://isa-afp.org/browser_info/current/AFP/Hermite_Lindemann/outline.pdf#page=23). Conclude irrationality for the displayed single-index P and Z weights and their positive finite packets. The blanket exclusion of *any* rational series is false. Expanding the L factors gives absolutely convergent rational multiple series with the designated index selected. The entries of Mᵀh can involve irrational coefficients, but the last is always rational and h=(1,0,0) is wholly rational.
- For n-bit absolute accuracy, bounded inputs and derivatives make n+O(1) bits of L sufficient. O(n) terms of 2 atanh(1/3) suffice. R uses rational harmonic sums through n+O(log n) by the (M+2)2⁻ᴹ tail estimate. Factorial common denominators and their fixed powers have O(n log n) bits. These give polynomial arithmetic with exact rationals, given labels and membership. Arbitrary S can be noncomputable. EqualRate86 costs polynomial bit time and space in the **numerical** query index. Its N^(2+o(1)) phase visits per shell exclude per-visit bit cost. No practical digit onset follows.
- **R needs its own domain and premise.** Replace Xₛ by the harmonic sums with totals (L,π²/12,7ζ(3)/8) before the diagonal map. Their paired prefactors for powers j=1,2 are asymptotic to 3(log m)ʲ/(2m). Rational values at integers do not make these rational functions of m or finite combinations of D's powers. A leading logarithm requires its own window, error and mesh argument. A loss 2^O(K)/log N need not vanish for K of cube-root size. Linear cancellation for nonconstant rows would suffice here. D86-H as stated is stronger. Even a random D86-H would not establish deterministic coverage.

## Exceptional rows and the complementary-pair counterexample

E2-A follows by applying the invertible transpose to the label sums of h. Equality of those vectors over labels is necessary and sufficient. For E2-T the atom hyperplanes map onto the stated domain even for dependent columns. On the zero-sum space W, mixed λ,δ differences annihilate Q₃ on W×W. The τ test makes its diagonal constant, so testing eᵢ−eⱼ makes every entry equal. Then η₂ is constant. In the remaining λ expansion, the cubic vanishes on W. The quadratic separates Q₂ and K(e,·,·) by irrationality of L on rational directions. Polarization and the repeated-index identities recover constant tensors. The linear term leaves η₁ constant. Conversely the tensors give exactly c·γ. These are formal coefficient vectors, with no assertion that the three real constants are independent.

**Reject README line 27 and §8 item 1.** Partition labels into three nonempty atoms. Their singletons and doubles are exactly three complementary pairs. The three double Pᵗ values minus the three singleton values equal π². On four atoms the fourteen unions are seven complementary pairs and singles minus doubles plus triples of Zᵗ give ζ(3). Both counterexamples work on every history. One pair exposes only L under T. The two-pair example with all four membership patterns also checks. More generally if every binary pattern of the chosen splits occurs, compare a pattern with itself and then with its one-bit flip in Q₂ and Q₃. This kills the coefficients for both sides of each split. Only L survives. State this extra premise or use E2-T directly.

**A general lower bound, independent of the search.** For degree d=1,2,3 and c_d≠0, encode each chosen union by its indicator x on the atoms. Give x its character coefficient in coordinate d, combine duplicates, subtract mass c_d at the all-ones vertex and balance total mass at zero. The resulting signed weight is nonzero. E2-T, with repeated atoms allowed, makes its moments against every squarefree monomial of degree ≤d vanish, including the constant. Such a weight has support at least 2^(d+1). For d=0 this is cancellation of total mass. Otherwise split on a bit separating two support points. Each slice is nonzero and annihilates degrees ≤d−1 by multiplying the test by that bit or its complement. Induction doubles the bound. Removing the two added vertices leaves at least **2, 6, 14** distinct proper unions respectively, for any finite atom count. Inclusion–exclusion attains all three. This is a paper deduction in this review, beyond the finite search. It concerns formal exposure, without a priority claim.

**E2-M.** On exceptional rows the averages equal the corresponding γ averages at every length. All other rows vanish asymptotically by D for T/A. Along any subsequence with endpoint limit ν this determines a unique tuple limit by Fourier uniqueness. Conversely refine any convergent tuple subsequence to get ν. For an explicit general representation, the exceptional lattice is saturated (constancy survives division by an integer), so extend its basis to an integer basis of the character lattice. In these coordinates take the pushforward of ν by the basis rows c(h), times independent Haar on the remaining coordinates, then undo the basis change. A pushforward of ν alone omits this Haar factor. The pair formulas in §5 agree. A tests γ on every diagonal, T only the L diagonal. Thus joint normality of the pair is equivalent respectively to joint normality of γ or normality of L in that base. Zero-valued duplicate differences preclude joint normality.

This extends the [LS-38(2) scalar law](../../notes/phase83/Factors/README.md) to these common allocations. [LS-41](../../notes/phase84/Logarithm/README.md) gives the binary carry identity and, using the pair law for agreement, equivalences. The diagonal obstruction of [BA-334](../../docs/barriers.md) remains. [GF-545](../../docs/registry/GF.toml) uses literal ln 2 and π heads. BA-337 concerns synchronized ln 2 substitutes. E supplies no new initialized head estimate for either route.

## Prefix and transfer audit

1. **Correct the scale in the verdict and §6.** Write m for the first missing odd slot, u=2⁻ᵐ/m. Missing order-s mass lies between u/m^(s−1) and twice that by positivity and geometric summation. For T/A the L defect is in [u,2u]. The P defect is between 6Lu and (24+24L)u, using L²−ℓ²=(L+ℓ)(L−ℓ). Both Z defects are at least (8/21)L²u and at most (16/7)(1+L+D+L²)u by expanding LD−ℓd and L³−ℓ³. **R instead has defect comparable to u Hₘʲ** with j=0,1,2 and fixed coordinate multipliers. The first term gives the lower bound, and Hₘ₊ₖ≤(1+k)Hₘ gives a summable geometric majorant. Thus for R

~~~math
J=\frac{m+\log_2 m-j\log_2 H_m}{\log_2 b}+O(1).
~~~

   The omitted correction is unbounded for j>0. The later comparison works with the actual J. Label i≥1 first occurs at r=(3(i+1))³ in the first block of width i+1, so m lies between 3ʳ and 3ʳ+2i for that omission. The 343-bit and binary J range for S={0}, L are correct. Only order of magnitude for cp is justified, not cp/J→1.

2. **B1.** Use k≥0 and ordinary floor digits. Integer parts agree here since m≥3²¹⁶, the above defects are below 0.01 and all three totals are farther from the lower integer. Agreement is exactly {bᵏγₑ}≥bᵏδ and persists downward. If z=J (including J=0), the lower bound is vacuous. Otherwise the last nonzero digit gives the claimed 1/b bound. The irrationality estimate at q=bᵏ gives the stated floor, or remove the floor eventually by applying it with ε/2 first. No effective threshold is supplied.
3. **External inputs.** [Marcovecchio, Theorem 1.1 (1), p. 147](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=1) gives 3.57455391. [Rhin–Viola (1.4), p. 270 and conclusion p. 293](https://www.impan.pl/shop/en/publication/transaction/download/product/82430#page=2) gives 5.513891. **Replace 5.09541178 by 5.095412.** [Zudilin v3, Theorem 1 and §7](https://arxiv.org/pdf/1310.1526v3) has trailing dots, and the [published abstract](https://link.springer.com/article/10.1007/s40316-014-0016-0) rounds upward. Rational scaling by 6 preserves the exponent by clearing denominators in both directions. All three conservative eventual ratios 0.2797, 0.1962, 0.1813 survive.
4. **B2–B4.** Fix nonzero integer h, 0<β<1, choose 0<ε<1−β and require J′≥1 before dividing. Otherwise the comparison interval may be empty. The Lipschitz estimate controls Weyl averages, not exact digit agreement beyond cp. For n<J′ transfer gives B(n)+ε≥1. For n≥J′ truncation gives (nB(n)+n−J′)/J′+ε. The model −δ forces nB(n)≥min(n,J′)(1−ε)−max(0,n−J′), so this too is ≥1. With that ε no earlier n can meet β and the threshold follows. Convergence at fixed n gives the uniform-onset implication without any normality assumption. Finiteness for each S uses D for T/A, or the separate hypothesis for R. The obstruction concerns this magnitude bound and transfer only. D retains the true head for centering. Taking absolute values on its conditional mean alone does not prove both required bounds for the actual prefix.
5. There is no uniform bound here for the unchanged row. Even ruling out averages arbitrarily close to modulus one eventually for one nonzero frequency would need new input. A bound for a mixed row would concern that combination only. No benchmark conclusion follows from a finite prefix or a limit through proper sets.

## Hail replay and certificate repairs

I transferred only the three raw Git blobs at the review base over private SSH into mode-700 scratch. Linux 7.0.0-43-generic, Python 3.14.4. My first Windows archive used CRLF and failed cmp at byte 86. I verified that removing CRLF conversion alone reproduces all three blobs, then reran from the raw LF bytes. Scratch removed. For each run use a separate empty child directory under the three files, redirect stdout and compare with cmp, then sha256sum.

| Command | Exit | Checks | Byte match |
| --- | --- | --- | --- |
| `python3 -I -B ../checker.py` | 0 | 48,965 | full |
| `python3 -I -B -O ../checker.py` | 0 | 48,965 | full |
| `python3 -I -B ../checker.py --quick` | 0 | 17,248 | quick |
| `python3 -I -B -O ../checker.py --quick` | 0 | 17,248 | quick |

~~~text
73f227c6ab1488c2bbedab171ac5621750e2cf19210a6573b9b97fb117202bd9  checker.py
85fcf2a778510372468c4e9f6ba15d2e40b810658538371e1461647b33659449  expected_output.txt
4364f575bafe0a94eefc267a95bb55acd19ffec83ac269742f27371fc79c375b  expected_output_quick.txt
~~~

- [Checker lines 76–81, 167](../../notes/phase86/Endpoints/checker.py#L76). The alternating bounds for Machin and the [Markov–Apéry series, Kondratieva–Sadov (1), p. 394](https://arxiv.org/pdf/math/0405592#page=2), atanh tail and dyadic majorants check. Machin also follows by taking the tangent of four times arctan(1/5), obtaining 120/119, then subtracting arctan(1/239) in the first quadrant. But `agree` checks overlap d≤r where d is center distance and r the sum of radii. The certified difference bound is **d+r**. Nearest-rounded logs are unsafe as upper bounds. The printed singleton π² interval is strictly below even the rational lower endpoint.
- In a separate in-memory Hail check I logged (d,r) inside `agree` and tested `d + r < Fr(1, 2**PREC)` exactly for all seven comparisons at each precision. All passed. The largest full log₂(d+r) was about −402.594, so drop the −402.9 guarantee. Both full toy inclusion–exclusion comparisons passed the exact 2⁻⁴⁰¹ test. Enforce the thresholds with `require`, print conservative integer bounds and round interval endpoints outwards or label the decimal approximate. Overlap by itself proves no identity.
- The 208 comparisons are 2×(63+**41**) by the stride 409 at line 549. Full-family checks are separate. The generic rational kernels do not certify arithmetic independence. The full minimality search checks all smaller sizes for the stated atom range. Quick skips ζ(3) minimality. I separately called `check_family(1,[{0}],mode)` for both modes tri/add, obtaining dimension and value rank 3. Add this explicit all-label test to the stock checker. I also confirmed closure under complementation and the triangular dimension/rank pairs (5,2) and (17,3) on three and four atoms.
- **Lines 688, 717 and README §8.** For J=131, ε=1/4 the defined J′ is 126. Code subtracts one more and uses 125. Align or label the slack. The printed model bound is false at n=1. Code correctly uses min(n,J′) in its first term. The floating comparisons are illustrative, especially beyond the quick enclosure precision. Prefix floors are rationally enclosed. The run-length inequality itself is not tested directly. Regenerate both transcripts and the replay receipt after repairs.

Only this review was changed. The objections and stronger deductions above have not been applied to the builder files.
