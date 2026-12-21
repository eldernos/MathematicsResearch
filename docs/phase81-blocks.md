# Phase 81 · Block selections and permutations of labels

[Dispatch instructions](phase81-dispatch.md) · [Phase 80 selector](../notes/phase80/Selector/README.md) · [Cost estimates and obstructions](../notes/phase80/Costs/README.md) · [Phase 76 partitions](../notes/phase76/Results.md)

**Open at dispatch.** This packet proposes two theorems and a shared route. Prove or refute each implication. The selectors of LS-25 and LS-26 use independent bits. Here the independent objects are entire blocks. Import the deterministic estimates only after checking their hypotheses again.

## Targets and quantifiers

Write 𝒪 for the positive odd integers, *aₘ* = 2/(*m*·3ᵐ), *U*(*D*) = Σ over *m* in *D* of *aₘ*, and *d*<sub>*D*</sub>(*X*) for the number of selected indices through *X*. Write *e*(*t*) = exp(2πi*t*). Work modulo one with terminating expansions at endpoints. Fix a nonempty compact real set *C* of upper box dimension zero **before** choosing the law. Adjoin zero when needed.

**A · One choice per block.** Seek one infinite *D* ⊆ 𝒪 excluding 1, of density zero, such that *y* − *U*(*D*) is absolutely normal for every *y* in *C*. The new target is the cost in [the schedule below](#cost-and-scope), especially O(*X*/log *X*) on the rapid-decay example of [LS-23](results.md#ls-23). LS-26 already gives existence without that cost.

**B · One partition for every proper union.** Seek one partition of 𝒪 into infinite classes *Dᵢ*, *i* ≥ 0, each of asymptotic density zero. For every bounded nonconstant integer sequence *c* chosen **after** the partition, require absolute normality of

~~~math
y+\sum_{i\ge0}c_i U(D_i)\qquad(y\in C).
~~~

For each fixed integer base *b* ≥ 2 and frequency *h* ≠ 0, target vanishing of the Weyl averages uniformly over *y*. Test also uniformity over patterns with a fixed bound *H* and a fixed pair of labels *u*, *v* satisfying *cᵤ* ≠ *cᵥ*. Take a countable intersection over these parameters, never an uncountable intersection over patterns. First test indicators of all nonempty proper unions. Give separate verdicts for binary patterns, bounded integer patterns, all bases and the cost. The all-ones pattern would return ln 2 at *y* = 0. Neither that diagonal nor a log-star bound for every class is part of B.

## One schedule for both experiments

Use ternary index shells [*N*,3*N*) with *N* = 3ʳ, *r* ≥ 1. Let *Hᵣ* be the natural log of the size of a deterministic net in *C* of radius 3<sup>−4*N*</sup>. It is unrelated to the bound *H* on coefficients. Choose nondecreasing integers *Kᵣ* tending to infinity such that eventually

~~~math
K_r\le r/4,\qquad K_r(H_r+\log N+1)/N\longrightarrow0.
~~~

Check existence via the [Phase 80 envelope](../notes/phase80/Selector/README.md#a1-nets-the-law-and-all-prefix-counts) and prove each quantitative specialization separately. At shell *r* write *K* = *Kᵣ* and *w* = max(1,⌊*K*/3⌋). Split the *N* consecutive odd indices of the shell in order into full blocks of *w* odd slots, followed by a remainder of size less than *w*. Restart at each shell. The length is measured in odd slots, not all integers.

- **A law.** Choose one uniform slot in each full block independently. Skip remainders and 1.
- **B law.** Independently permute the labels 0 through *w*−1 uniformly onto each full block. Assign a remainder of length *s* the labels 0 through *s*−1 in order and put 1 in class zero. The label of a given index is fixed across all observations, radices and patterns.
- Test the coupling in which A takes the position of label zero in every full B block. The remainder convention differs. Prove A for its own definition even if B fails. Check the effect of every deterministic term before claiming identical sums.

## The moving block

Use the [LS-26 moving window](../notes/phase80/Selector/README.md#all-integer-bases-by-a-moving-window) for a fixed *b*, *h*. Put α = log₃ *b*, *x* = α*n*, and take observations with *N* ≤ *x* < 3*N*. Define

~~~math
B_n=2\left\lfloor\frac{x-r}{2}\right\rfloor,\qquad
\theta_n=x-r-B_n,\qquad v_n=x/N,\qquad t_n=3^{\theta_n}/v_n .
~~~

Use lower and upper cuts *lₙ* = *Bₙ* − 2*K* and *uₙ* = *Bₙ* + *K*. Here *uₙ* denotes a cut, not a label. Check the following with integer endpoint conventions.

1. Truncating the Taylor sum at *uₙ* changes each scaled phase by O<sub>*h,H*</sub>(3⁻ᴷ). The early offset can be arbitrary. Remove observations whose retained odd window crosses a shell boundary or meets a short remainder. Bound their number by O<sub>*b*</sub>(*r*+*K*+1) and charge them even on incomplete prefixes.
2. The retained slots are *m* = *Bₙ* − (2*i*+1), 0 ≤ *i* < *K*. They contain a whole fresh block. Choose one by a deterministic rule, for example smallest first index. Denote its consecutive interval of exponents *i* by *Iₙ*. Show why *w* = ⌊*K*/3⌋ leaves enough room even when neither edge is aligned.
3. For any fixed nonzero integer *d*, write *Jₙ* for the odd indices of that chosen block and define
   ~~~math
   M_n(d)=\frac1w\sum_{m\in J_n}
          e(2hd\,b^n/(m3^m)).
   ~~~
   Replacing *m* in the linear denominator by *x* should change this by *o*(1), uniformly over starts and any fixed finite set of *d*. Verify the error using the geometric sum and *K* ≤ *r*/4. The resulting mean is
   ~~~math
   \frac1w\sum_{i\in I_n} e(6hd\,9^i t_n).
   ~~~
   The sign of *d* covers subtraction. Check the factor of three from the odd exponents.

## A · Cancellation for a block whose start varies

The needed estimate is Σ over the shell of |*Mₙ*(*d*)| = *o*(*N*), uniformly for a fixed finite list of nonzero *d*. A small average for the full *K*-term sum does not give this automatically. The chosen interval depends on *n*.

**Proposed proof by endpoint rounding.** For any interval *I* of indices in [0,*K*), fixed throughout one shell but allowed to depend on *r*, seek

~~~math
\sum_{N\le\alpha n<3N}
\left|\sum_{i\in I}e(6hd\,9^i t_n)\right|^2
\ \ll_{b,h,d}\ N K^{3/2}.
~~~

Reconstruct the residue mesh and change of variables from LS-26. Check the integral by orthogonality on a period, the exceptional stationary region, the resets of θ, and the variation error O<sub>*b,h,d*</sub>(*K*·9ᴷ/√*N*) per normalized mesh. For subintervals use the largest **absolute** exponent to bound derivatives. A constant depending on the moving left endpoint is unacceptable.

For a fixed integer *J*, round both endpoints of *Iₙ* to a grid of at most *J*+1 endpoints ⌊*jK*/*J*⌋. There are O(*J*²) fixed intervals. Bound the shell sum of the maximum squared modulus by their sum. Divide by *w*² and use Cauchy–Schwarz for the first moment. Charge the lost endpoints by O(1/*J*+1/*K*) after normalization. Take *r* to infinity **before** *J*. Check the empty rounded interval and shell boundaries. An alternative is a maximal inequality with a proved loss.

For A, conditioning on the earlier history leaves the distinguished block independent and uniform. Its phase factor has conditional mean *Mₙ*(−1). Bound all other independent block factors by one in modulus. Prove this factorization for the filtration below. A single draw has one unit of expected occupancy even though the corresponding Bernoulli argument needed diverging occupancy.

## B · Cancellation with dependent labels

Develop this finite lemma independently of A. For a full block of *w* labels whose coefficients in [−*H*,*H*] are not all equal, take a most frequent value *a* of multiplicity *f* ≥ *w*/(2*H*+1). Fix one exceptional label of value *c* ≠ *a*. Break ties by label order, independently of the random assignment.

1. Expose the assignments of all labels other than that one label and the *f* labels of value *a*. The remaining set *S* has *s* = *f*+1 positions. Conditional on exposed assignments the exceptional label is uniform on *S*. The other positions of *S* all have coefficient *a*. Factor out their common phase, of modulus one.
2. Before this internal exposure, *S* is a uniform *s*-subset of the block. For unit complex numbers *zⱼ* with block average μ, derive the exact identity for *w* ≥ 2
   ~~~math
   \mathbb E\left|\frac1s\sum_{j\in S}z_j\right|^2
   =|\mu|^2+\frac{w-s}{s(w-1)}(1-|\mu|^2).
   ~~~
   Count diagonal and ordered distinct pairs directly. Test *s* = *w*, tied modes, repeated values, negative values and a single exceptional label.
3. Apply the triangle inequality and Cauchy–Schwarz **after averaging back over the internal exposure**. No deterministic bound on arbitrary remaining subsets is available. With *d* = *c* − *a*, seek a conditional modulus at most
   ~~~math
   |M_n(d)|+\sqrt{(2H+1)/w}.
   ~~~
   Earlier history must reveal no information about the distinguished block. The coefficient difference may vary with the pattern or shell. Dominate it using the finite maximum over 1 ≤ |*d*| ≤ 2*H*.
4. A fixed differing pair is present in every sufficiently large full block because *w* tends to infinity. Uniform estimates apply to that pair and coefficient bound. For each fixed restriction on the active labels do the probability calculation first. Then union-bound over restrictions. A pattern chosen using the outcome cannot be treated as deterministic while conditioning.

## Revealing blocks and proving simultaneity

Let ℱₜ reveal **the entire draw or permutation** of every block whose first index is at most *t*. Deterministic assignments need no randomness. A block straddling the lower cut is already known. A block straddling the upper cut is fully revealed even if the truncated sum uses only part. The distinguished block starts strictly above the lower cut and ends by the upper cut. Prove measurability and conditional independence under this convention.

For a fixed background net point and deterministic coefficient restriction, let *Zₙ* be the truncated exponential. Subtract its conditional expectation given ℱ at *lₙ*. Along each progression of step 8*K* in *n*, verify *u*<sub>*n*−8*K*</sub> ≤ *lₙ* from α ≥ log₃2. Use the tower property for the centered bounded martingale differences. Handle the initial filtration, signed real and imaginary parts, and omitted starts. Progressions need not be independent.

Test an Azuma–Hoeffding bound for the maximum of all initial shell sums at tolerance ε*N*. The target failure bound for B, up to absolute or fixed-parameter constants, is

~~~math
O_b(NK)\exp\left(H_r+w\log(2H+1)-c_b\varepsilon^2N/K\right).
~~~

Justify why **only** labels below *w* occur through the upper cut, including earlier shells, index 1 and remainders. For A omit the pattern cost. Check summability by the schedule and *K*² = *o*(*N*). Extend from the net to all backgrounds using *bⁿ* ≤ 3³ᴺ, and restore the discarded tails. Use Borel–Cantelli, countable intersections over the fixed parameters and rational tolerances, then complete shells plus the last incomplete shell. Give the exact uniformities in frequency, radix, coefficient bound and distinguished pair. Do not infer a uniform rate across unbounded parameters.

**Diagonal control.** At any fixed observation horizon one can choose a nonconstant coefficient sequence agreeing with the all-ones pattern on all active labels and arbitrarily many later labels. Explain why a supremum over all nonconstant patterns at once would have consequences for ln 2. The desired statement needs a single partition and individual convergence for every such pattern, with uniformity only in the explicitly fixed strata.

## Cost and scope

Count complete blocks, remainders, first appearances and partial cuts. Establish a bound valid simultaneously for all classes by splitting at shell ⌊*r*/2⌋ for 3ʳ ≤ *X* < 3<sup>*r*+1</sup>. A candidate is

~~~math
\sup_i d_{D_i}(X)\ll \sqrt X + X/w_{\lfloor r/2\rfloor}+r .
~~~

Check that every class is infinite, that the classes partition 𝒪, and that A has the analogous single-selector bound. Separate the following applications.

- **Rapid-decay set.** Use *Hᵣ* = O(√*N*) from [LS-27](results.md#ls-27), *Kᵣ* = max(3,⌊*r*/4⌋), to test O(*X*/log *X*). This would remove the extra diverging factor in the independent-bit construction. [LS-23](results.md#ls-23) gives a much smaller necessary log-log lower bound.
- **Grouped residual image Ψ.** With *L* the binary log-star of LS-12 and *Hᵣ* of order *N*/*L*(*N*), try *Kᵣ* of order *L*(*N*)/*g*(*L*(*N*)) for slowly diverging *g* with *t*/*g*(*t*) nondecreasing and tending to infinity. Track jumps and derive only the cost actually justified. The schedule does not itself prove *o*(*X*/*L*(*X*)). Distinguish the fixed image from one rebuilt after selection.
- **Partition consequences.** With zero adjoined, test absolute normality for every nonempty proper union. Check joint normality in each integer base of any fixed finite list of distinct class sums by the multidimensional Weyl criterion and zero-padding nonzero integer vectors. Source that extra implication separately. A density-zero class bound leaves the original all-thin log-star problem open.

## Independent checks to return

- **A reviewer.** Attempt to break the moving interval estimate, uniform constants, first and last block treatment and shell schedule. Compare against choosing the first slot deterministically and against one Bernoulli draw in expectation. Reconstruct the probability bound independently.
- **B reviewer.** Derive the finite sampling identity without replacement. Check what is exposed at each conditioning step. Stress one exceptional label, patterns constant until a very large label, and choices adapted to the partition. Identify any assumption that would covertly prove the diagonal.
- **Exact replay.** Enumerate small permutations and subsets, comparing counts or symbolic second moments to the proposed identity. Verify cuts, remainder cases, differing-pair entry and all-prefix costs with small artificial shells as well as actual scale bounds. Use certified intervals for decisive trigonometric tests. A finite replay cannot establish the limit.
- **Fallbacks.** If moving windows fail, test base three first. If general patterns fail, preserve the indicator case or finite-dimensional claims. If the cost estimate fails, report the actual schedule and strongest proved bound. A failed proof never establishes the opposite theorem.
