# Prior work on quantitative digit changes and binary returns

**Literature comparison, 23 December 2026.** This note compares the Phase 87
counts for logarithms, [Frequency](../../phase87/Visits/Frequency.md) and
[RationalLogs](../../phase87/Visits/RationalLogs.md), with earlier public work.
It proves no new theorem about ln 2. The sources are preprints unless marked
otherwise. Their Lean claims are reported from the papers and were not replayed
here. Cross-model review is not independent human peer review.

## Verdict

1. **The rate has a public precedent.** Mick Darling's paper on π, public on
   16 December 2026, proves a lower bound of order
   (log *N*)<sup>5/4</sup>/(log log *N*)<sup>3/4</sup> for digit changes of π,
   with one constant and one threshold for all integer bases. The same rate
   appears for the lemniscate period on 20 December. Our first commit with this
   rate is dated 23 December (UTC).
2. **So does the mechanism that produces it.** One exchange of basis vectors
   replaces a product of earlier weights by a bound on successive ratios.
   Darling's §3 states this step and his abstract names it. Frequency calls the
   same step its "key quantitative change" and does not cite him. That needs
   correction.
3. **The logarithm theorem is not a corollary of his statements.** His theorems
   concern π and the lemniscate period. Logarithms need moving multiplicative
   centres, and the event counted in Phase 87 is stronger than a digit change.
   We found no earlier quantitative count for a logarithm of a rational number.
4. **The qualitative digit consequence for logarithms is also earlier.**
   Krisman proved on 4 December that the number of digit changes of such a
   logarithm exceeds every multiple of log *N*, in every integer base.

**Recommendation for Counts: revise before release, and keep the theorem.** The
overlap concerns attribution and the description of novelty. It does not
refute the logarithm argument. Details are [below](#editorial-recommendation-for-counts).

## Sources and dates

Times are UTC and come from the public record pages. Commit times are
self-reported by Git.

| Source | Public record | Versions seen |
| --- | --- | --- |
| Darling, *A Uniform Lower Bound for Digit Changes of π in Every Integer Base*, manuscript dated 16 December | [Zenodo 25309332](https://zenodo.org/records/25309332), 16 December 23:42. [Hexagon 2612.03143v1](https://hexagonmath.org/pdf/2612.03143v1), 17 December 02:01. [Lean repository](https://github.com/DollhouseMCP/pi-exchange-complexity/tree/32ca4913ccfd96603b6c83b9509111036f181c5b), created 16 December 23:18 | Hexagon v1 only. The v2 and v3 addresses return 404 |
| Darling, *Binary Digit Changes of the Lemniscate Period*, 20 December | Zenodo [v1.0.0](https://zenodo.org/records/25462706) at 22:35 and [v1.0.1](https://zenodo.org/records/25466243) at 23:29. [Hexagon 2612.05088v1](https://hexagonmath.org/pdf/2612.05088v1) at 23:54 | Hexagon v1 only. The v2 and v3 addresses return 404 |
| Darling, *Linear Forms with Curve-Period Coefficients and Separation of Digit Blocks*, manuscript dated 16 December | [Zenodo 25309684](https://zenodo.org/records/25309684), 17 December 13:37 | v1 |
| Darling, [imaginary-quadratic angles](https://github.com/DollhouseMCP/arctan-partly-smooth/tree/d87b787f47877a3b2f18daa0efea33cfec16cc32) | Repository created 8 December, cited revision 9 December | Pinned revision |
| Darling, [curve periods and two-sided digit bounds](https://github.com/DollhouseMCP/ridout2-beta-digit-bounds) | Repository created 14 December | README on the default branch |
| Krisman, [2612.00426v1](https://hexagonmath.org/pdf/2612.00426v1) and [2612.00577v1](https://hexagonmath.org/pdf/2612.00577v1) | Hexagon, 4 and 6 December | v1 of each |
| Yu, [2612.00356v3](https://hexagonmath.org/pdf/2612.00356v3) and [2612.00506v1](https://hexagonmath.org/pdf/2612.00506v1) | 3 and 5 December. arXiv [2612.06532](https://arxiv.org/abs/2612.06532) (3 December) and [2612.11441](https://arxiv.org/abs/2612.11441) (7 December) | As linked |
| Liu, Jiang and Zhang, [2610.10192v3](https://arxiv.org/pdf/2610.10192v3) | arXiv, v1 on 7 October and v3 on 5 November | v3 |
| This project, Frequency and RationalLogs | Commits 81904cfc, ceab8625 and 77c2d480, 23 December 03:44 to 03:57 | Final Phase 87 text |

The Hexagon page for the π paper shows 17 December, while the manuscript and the
Zenodo record show 16 December. Cite the manuscript date with the version.

## What each theorem says

Write ‖*t*‖ for the distance from *t* to the nearest integer, *D*<sub>*b*</sub>(*x*,*N*)
for the number of changes between adjacent digits among the first *N* base-*b*
digits of *x*, and

```math
F(N)=\frac{(\log N)^{5/4}}{(\log\log N)^{3/4}} .
```

| Result | Number and base | Event | Growth | Uniformity | Evidence |
| --- | --- | --- | --- | --- | --- |
| Yu, Corollary 1.4, p. 3 | π, each fixed base | Digit change | Exceeds every multiple of log *N* | Base fixed | Preprint, Lean claimed |
| Krisman, Corollary 1.4, p. 2 | *u* log *s* + *v*, each fixed base | Digit change | Exceeds every multiple of log *N* | Number and base fixed | Preprint, Lean claimed |
| Darling, curve periods, Theorem A and Corollary 4, pp. 6–7 | π, log 2, arctan(1/2), each fixed base | Mismatch with every word of factor complexity at most *Ck* | Minimum exceeds every multiple of log *N* | Over the comparison words | Preprint, Lean claimed |
| **Darling, π, Theorem D, p. 1** | π, **all bases *b* ≥ 2** | Digit change in a prefix | At least *c F*(*N*) | One *c* and one onset for all *b* | Preprint, Lean claimed |
| **Darling, lemniscate, Theorem 1, p. 1** | Lemniscate period, base 2 | Digit change in a prefix | At least 2<sup>−17</sup>*F*(*N*) | Explicit onset, about 2 to the power 2<sup>72</sup> | Preprint, Lean claimed |
| **Phase 87, Frequency (1)** | ln 2, base 2 | ‖2<sup>*n*</sup>*x*‖ ≥ 106/257 | Order at least *F*(*N*) | Also on starts from √*N* to *N* | Paper proof |
| **Phase 87, RationalLogs** | log of a positive rational other than 1, base 2 | ‖2<sup>*n*</sup>*x*‖ ≥ *c*<sub>*r*</sub> | Order at least *F*(*N*)/(*r*+1) | Uniform for 2<sup>*r*</sup> ≤ *N*<sup>ρ</sup>, terminal window | Paper proof |

### Returns are stronger than changes

A binary digit change at a position says that the fractional part there lies in
[1/4, 3/4), so its distance to the nearest integer is at least 1/4. The Phase 87
level 106/257 is about 0.412. Every such return is a change. The converse fails.
The number 1/3 = 0.010101… changes digit at every place, while
‖2<sup>*n*</sup>/3‖ = 1/3 for all *n*. A bound on changes alone therefore cannot
give returns above 1/3.

The terminal window is a smaller distinction. Darling states a prefix count,
but his finite argument discards at most a fixed number of dyadic bands. It
should give the same order on [*N*<sup>ρ</sup>, *N*) for fixed ρ < 1. We do not
present the window as a new idea.

## The approximation theorem behind the rate

**Darling, π, Theorem C, p. 2.** Let *h* = 2<sup>*a*</sup>, fix a base *b* and
0 ≤ δ ≤ 1, and consider written fractions *p*/*q* with *q* = *c b*<sup>*n*</sup>,
1 ≤ *c* ≤ *q*<sup>δ</sup> and

```math
\left|\pi-\frac pq\right|\le q^{-(1+\delta+1/h)} .
```

No *m* of them have rounded logarithms ⌈log *q*⌉ that start above *T* and grow by
a factor above *T* at each step. Here *m* is of order *h*² log *h* and log *T* is
at most of order *m* log *m*. Cofactors may vary. Fractions need not be reduced.

**Phase 87, Frequency §4.** For *x* = ln 2, every large *d* and every integer
*D* ≥ 1, no *m* exponents *v* satisfy

```math
\|D2^v x\|\le 2^{-v/d}
```

if they start above *U*(1+log *D*) and grow by a factor of at least *R*. Here *m* is
of order *d*² log *d*, and log *R* and log *U* are at most of order *m* log *m*.

| Ingredient | Darling, π | Phase 87, logarithms | Assessment |
| --- | --- | --- | --- |
| Finite exclusion, onset chosen after the tuple | Theorem C, §4.2 | Frequency §4 | Same form |
| Number of approximants | *m* of order *h*² log *h* | *m* of order *d*² log *d* | Same order |
| Separation | Fixed ratio, log *T* of order *m* log *m* | Fixed ratio, log *R* of order *m* log *m* | Same order |
| Total exceptional cost | Order *h*⁴ log³ *h* dyadic indices, §5 | Order *d*⁴ log³ *d* of logarithmic length, §5 | Same budget and same optimization |
| Basis comparison | Lemma 2, p. 3 | "Why one exchange suffices" in §3 | Same mechanism, different proof |
| Centres | One multiplicative centre, since exp(2π*i j*) = 1 | Distinct centres (*a*/*b*)<sup>*j*</sup> | Real difference |
| Cofactor | At most *q*<sup>δ</sup>, may vary, paid for in the exponent | One common *D*, paid for in the starting cutoff | Different trade |
| Use of an exception-free scale | Agreement on short cells forces a change | Runs of the folded doubling map, §§2 and 5 | Different event |

### How close the basis arguments are

Liu, Jiang and Zhang, inequality (6), p. 5, compares arbitrary distinct index sets
of equal size, which leads to products of earlier weights. Both later arguments
replace that by a ratio condition.

Darling's Lemma 2 takes two families of vectors that agree at every positive
index, assumes the product comparison for all pairs of bases, and shows that the
largest index at which two bases differ cannot belong to the first. He applies it
to the coordinate and moving frames, and again on the ordinary fibre. His inputs
are residue-field linear algebra and the existing rigidity argument.

Frequency compares one explicit pair. If the moving field is not tangent to the
component, it replaces one coordinate direction. If it is tangent, a flow argument
with exponential polynomials makes the sum of the additive directions tangent, and
two coordinate directions are exchanged. This gives a separate proof of the needed
rigidity. The fibre step is also simpler, because distinct centres leave at most
one centre on each fibre.

These differences justify keeping the Phase 87 proof. They do not support a claim
of first use for the exchange, the ratio condition or the resulting exponents.

### The lemniscate paper

Theorem 3, p. 2, excludes tuples of dyadic approximations with a fixed weight ratio.
Section 5.3, p. 6, charges the elliptic derivative by a larger cost than the weight
used to impose vanishing, and Lemma 12 repeats the frame exchange. Lemmas 5–8, pp.
3–4, turn few changes in a dyadic block into a good approximation and count the
marked blocks. The paper has no common odd multiplier *D* and no return above 1/4.
The cost split is particular to the elliptic direction and is not used in Phase 87.

### A consequence for π worth checking separately

Theorem C appears to imply the π form of the exception theorem in Frequency §4. Take
δ = 1/*h* with dyadic *h* ≥ 4*d*, and suppose ‖*D*2<sup>*v*</sup>π‖ ≤ 2<sup>−*v*/*d*</sup>
with *D* ≤ 2<sup>*v*/*h*</sup>. Put *q* = *D*2<sup>*v*</sup>. Then *D* ≤ *q*<sup>1/*h*</sup> and

```math
q^{2/h}\le 2^{4v/h}\le 2^{v/d},
\qquad
\left|\pi-\frac pq\right|\le \frac{2^{-v/d}}{q}\le q^{-(1+2/h)} .
```

Also ⌈log *q*⌉ < 4*v* log 2, so exponents growing by a factor of at least 4*T* meet
the ratio condition, and those above *T*/log 2 meet the initial one. With the
packing in Frequency §5 this suggests returns of π at level 106/257 of order at
least *F*(*N*). This is a **conditional deduction**: it uses an unrefereed theorem
and still needs a separate check of the packing step. It should not be announced as
an independent result for π.

## Logarithms before Phase 87

- **Moving centres.** Liu, Jiang and Zhang, Corollary 4, p. 8, permits arbitrary
  distinct nonzero multiplicative centres. Their Lemma 7, p. 12, clears the powers of
  a rational base in the determinant.
- **Common powers of the base.** Yu, §3, pp. 10–11, extracts them from the integer
  determinant for π.
- **The combination.** Krisman, Lemma 3.1, absorbs the factors *r*<sup>*jh*</sup>
  into the integer vectors, so Yu's divisibility survives for log *r*. The change of
  centres in RationalLogs uses the same observation. It cites Frequency for the
  method but does not name Krisman at that point.
- **Digit changes.** Krisman, Corollary 1.4, p. 2, with proof on p. 15, gives
  superlogarithmic change counts for every base. The section "A digit consequence" in
  RationalLogs should name this as the qualitative predecessor.
- **Mixed denominators.** Krisman's second paper, Theorem 1.1, p. 2, treats
  denominators with a smooth part and gives a two-template mismatch count in Corollary
  1.3(d). Neither paper gives a rate.
- **Curve periods.** Darling's 17 December record covers log 2 in every base and
  compares it with all words of bounded linear complexity. Its §2.2, p. 2, reserves
  the rate *F*(*N*) for π and calls the general bound qualitative. The 14 December
  repository gives two-sided qualitative digit bounds for log 2.
- **Number fields.** The unrefereed [aiXiv 2612.02568](https://aixiv.online/abs/2612.02568),
  7 December, bounds approximations to one logarithm over a number field, with
  ineffective thresholds. We found no digit count in it.

## Angles

The angle repository treats arctan(1/2), rational multiples and translates of
rational arctangents, and several normalized imaginary-quadratic angles. Its bounds
have the form |*x* − *p*/*q*| > *q*<sup>−ν</sup> for all large *q* = *c b*<sup>*n*</sup>
with *c* ≤ *q*<sup>δ</sup> and ν > 1+δ. That is an eventual statement for each exponent.
It gives no count of exceptions, so it does not yield *F*(*N*) as stated. Darling also
says that finite exclusion for the lemniscate period existed before the π paper, but
with product separation and distinct values, which was too weak for the rate (π paper,
p. 2 and §9.1). A quantitative theorem for arctan(1/2) was not found.

## Discrepancy

Darling's §9.1, p. 10, cites this project's earlier
[discrepancy manuscript](https://github.com/eldernos/MathematicsResearch/tree/95cbfa28bb72677e3fb37f1d86e67ba8c9fcc27d/papers/candidate-s-radix-discrepancy-gap-v1)
as reference [1]. He records its conclusion that *N*(1−*D*<sub>*N*</sub>)/(log *N*)²
tends to infinity, now with *D*<sub>*N*</sub> the extreme interval discrepancy, and
notes that the statistic varies the interval. His Corollary 7, p. 9, bounds the
deficit of an exponential sum at one fixed frequency. Neither his result nor the
Phase 87 return count is a discrepancy theorem. The citation is not an endorsement
or a review. Any Phase 88 discrepancy bound should cite the π paper for the rate
that enters it.

## Proposed attribution

> The rate (log *N*)<sup>5/4</sup>/(log log *N*)<sup>3/4</sup> was obtained earlier by
> Darling for digit changes of π, uniformly in all integer bases [D1, Theorem D], and
> then for binary digit changes of the lemniscate period [D2, Theorem 1]. His basis
> exchange [D1, §3, Lemma 2] replaces products of earlier weights by a bound on
> successive ratios, and his finite exclusion theorem and count of exceptional scales
> [D1, Theorem C and Proposition 3] have the same parameter orders as ours. For
> logarithms of rational numbers, Krisman proved that the number of digit changes
> exceeds every multiple of log *N* in every integer base [K, Corollary 1.4], combining
> the moving-centre interpolation of Liu, Jiang and Zhang [LJZ, Corollary 4] with Yu's
> common-base divisibility [Y, §3]. We prove a quantitative exclusion theorem for these
> logarithms with a common integer multiplier, and use it to count returns
> ‖2<sup>*n*</sup>*x*‖ ≥ 106/257. This event is stronger than a binary digit change. We
> give a separate proof of the required exchange step and claim no priority for the
> exchange or for the exponents.

- **[D1]** M. Darling, *A Uniform Lower Bound for Digit Changes of π in Every Integer Base*, Hexagon 2612.03143v1, 16 December 2026.
- **[D2]** M. Darling, *Binary Digit Changes of the Lemniscate Period*, Hexagon 2612.05088v1, 20 December 2026.
- **[K]** S. Krisman, *The base-b irrationality exponent of the logarithm of a rational number is one*, Hexagon 2612.00426v1, 4 December 2026.
- **[LJZ]** Liu, Jiang and Zhang, arXiv 2610.10192v3, 5 November 2026.
- **[Y]** Y.-K. Yu, *The base-b irrationality exponent of π is one*, Hexagon 2612.00356v3, 3 December 2026.

### Minimal change to the research notes

In the *Dependencies and priority* paragraph of Frequency, replace the sentence that
begins "The key quantitative change to Liu–Jiang–Zhang (6)" and the one after it with:

> Comparing bases that differ in one direction makes the logarithm of the weight ratio
> polynomial in the dimension. Darling used this exchange earlier for π
> ([2612.03143v1, §3, Lemma 2](https://hexagonmath.org/pdf/2612.03143v1#page=3)) and
> obtained the same rate for digit changes in all integer bases (Theorem D). We give a
> separate proof for moving logarithm centres.

In RationalLogs, credit Krisman's Lemma 3.1 under *Changing the centres* and his
Corollary 1.4 under *A digit consequence*. This note proposes the edits and does not
make them.

## Editorial recommendation for Counts

**Revise before release.** If a version is already public, revise that same record.

- **Add** the attribution above to the introduction, and repeat the citation of
  Darling's Lemma 2 where the exchange is proved.
- **Remove or qualify** any statement that the exponents, the one-direction exchange,
  the ratio condition or superlogarithmic digit changes of logarithms are new.
- **Lead with** the logarithm target, the return level above 1/3, the common integer
  multiplier and the shrinking targets. These are the parts for which we found no
  precedent.
- **Keep** the full proof. No conclusion for logarithms assumes Darling's theorem.
- **State the evidence accurately.** Phase 87 gives a paper proof in base 2. Darling
  reports Lean proofs, and his π theorem is uniform over all bases.
- **Phrase novelty as a search result:** "we are not aware of an earlier quantitative
  count for logarithms", with the search date.
- **Do not wait** for a better exponent. The attribution correction stands alone.

## Limits of this comparison

- The Counts manuscript was not supplied for this study. The recommendation rests on
  the two Phase 87 notes and must be checked against the actual text. None of the five
  records in the [public index](../../../docs/data/public-preprints.toml) has that title.
- The Hexagon PDFs and TeX sources of both Darling papers were read. The Zenodo PDFs
  of those papers have different sizes from the Hexagon files and were not compared
  with them.
- No Lean code was built or replayed, and no source proof was refereed line by line.
  The comparison above concerns statements, parameters and proof structure.
- arXiv's interface refused automated queries, so its ordinary search page was used.
  Two of the three searches there returned nothing usable. Hexagon's search pages did
  not filter by topic. MathSciNet and zbMATH were not searched.
- Public dates establish an order of publication. They do not show whether either
  author knew of the other's work.
- The Phase 88 dispatch links RationalLogs as CC-86. In the registry that number is the
  Kempner control, and the RationalLogs result is CC-80.

SHA-256 of the PDFs read: 2612.03143v1
`8d6a6f9cd005288da5b3e27ea5eb41446e50399a5952e3277ccfef5095955a34`,
2612.05088v1
`505eeaedf984e1e3d38a9824bf9c74b729d5595acfbd8fc65dd65b263bc0e227`,
Zenodo 25309684
`5aeaaf178dc650628886bb71f1f5d14374a30902478baf99bc1fa51548c33597`.
