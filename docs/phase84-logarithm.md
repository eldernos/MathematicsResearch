# Phase 84 · How far are we from the digits of ln 2?

[Dispatch](phase84-dispatch.md) · [BC-09](constants/bc-09.md) · [Occurrence records OB-10–14](benchmarks/occurrence-benchmarks.toml#L204) · [LS-38](../notes/phase83/Factors/README.md#3-the-additive-limit-and-how-to-recover-it)

*Assessment at the Phase 83 receipt, 21 December 2026. The proposed tests below have not been registered as new results.*

## What changed for the original number?

The partition results determine precisely which joint tests would settle normality of the original logarithm. They have yet to give cancellation for those tests. There is no defensible percentage of the way to a proof. In particular, a larger number of verified implications does not estimate the probability that ln 2 is normal.

| Target for the unchanged ln 2 | Evidence and missing step |
| --- | --- |
| Both binary digits recur | Irrationality suffices. [CC-05](results.md#cc-05) gives at least ⌊log base 34 of *N*⌋ − *K* transitions through *N*. A switch occurs in every sufficiently late geometric window of the stated size. |
| Stronger distribution bounds | [GF-524](results.md#gf-524) and [GF-530](results.md#gf-530) give a stronger gap estimate in every integer radix with a pinned [external input](external-inputs.md#krisman-2026). The normalized quantity *N*(1 − *D*<sub>*N*</sub>)/(log *N*)² tends to infinity. Here *D*<sub>*N*</sub> denotes the discrepancy at prefix length *N*. This still permits discrepancy tending to one. Keep the external dependency visible. |
| One named ternary digit recurs | Open. The [half-scale ln 2 test](research-directions.md#1-test-the-original-logarithm) needs visits to both intervals for the initialized heads. [GF-587](results.md#gf-587) proves implications with open packet hypotheses. |
| Positive lower frequency of each binary digit | Open. A logarithmic or superlogarithmic lower count may still be a vanishing fraction of *N*. Positive lower transition density would suffice, and is equivalent to *D*⁺ < 1 by [GF-322](results.md#gf-322). |
| Simple normality | Open in every integer base in the project. In binary the proportion of ones must converge to 1/2. That alone does not imply pair balance or full normality. |
| Fixed higher order or full normality | Open. Uniformity of all words of any fixed length implies simple normality by summing over suffixes. Full normality requires every fixed length. Absolute normality requires every integer base. |

These targets do not form a single ladder. A normal number may have arbitrarily long individual runs. A sequence of alternating long constant blocks can have balanced single digits and zero transition density. Keep frequency, coverage, discrepancy and waiting time distinct.

## The one remaining direction in the additive pair

Put *a* = ln 2. Take a nonempty proper sum *z* from an LS-31 partition over a fixed field containing *a*, and put *w* = *a* − *z*. Both are absolutely normal. In any integer base *b*, the character with integer coefficients *h,k* samples

~~~math
h z+k w=(h-k)z+k a .
~~~

If *h* ≠ *k*, the right side is nonconstant in *z*, so the corresponding Weyl average tends to zero. If *h* = *k* ≠ 0, the average is the Fourier test for *a* at frequency *k* at **every** prefix, regardless of the partition. A whole infinite family of frequencies survives on this one line. It is exactly as hard as normality in that base. Full joint normality of this pair is equivalent to normality of ln 2.

The loss is intrinsic to this reduction. For any real target *a* one may fix a countable field containing it before the draw. The same off-diagonal conclusion then holds even for *a* = 1/3, whose digits are periodic. A theorem relying solely on those vanishing modes cannot distinguish ln 2 from that control. Computable selection and kernel verification improve what can be constructed and checked. Neither changes the diagonal identity.

## Two proposed binary diagnostics

These are short deductions to challenge in Package C. They concern the **actual** pair, not an independent model. Write *uₙ*, *vₙ*, *tₙ* for the fractional parts of 2ⁿ times *z*, *w*, *a*, respectively. Let *cₙ* = ⌊*uₙ* + *vₙ*⌋ and *dₙ* = ⌊2*tₙ*⌋. The carry comes from the whole suffix. Then

~~~math
u_n+v_n=t_n+c_n,\qquad d_n=2t_n-t_{n+1}.
~~~

Summing gives the exact finite identity

~~~math
\frac1N\sum_{n<N}(c_n+d_n)
=\frac1N\sum_{n<N}(u_n+v_n)+\frac{t_0-t_N}{N}.
~~~

Both marginals are uniform, so the right side tends to one. **Simple binary normality of the target is equivalent to mean carry 1/2.** More modest two-sided bounds on the mean carry away from zero and one would force positive lower frequencies of both digits. Do not transfer a ratio of 1/2 from the marginals alone.

For a second test let *eₙ* indicate equality of the first binary digits of *uₙ* and *vₙ*. Under the LS-38 limiting law, conditional on *t*, the two coordinates are *u* uniform and {*t* − *u*}. The two same-digit intervals together have length 2‖*t*‖, where ‖·‖ denotes distance to the nearest integer. Test the deduction

~~~math
\frac1N\sum_{n<N}e_n-\frac2N\sum_{n<N}\|2^n a\|\longrightarrow0.
~~~

Check cylinder boundaries using uniform marginals and prove the assertion along every prefix by compactness. Combined with GF-322 this would make positive lower density of agreements equivalent to *D*⁺(*a*;2) < 1. The signed carry test and the unsigned agreement test ask different questions. Check prior overlap, including the project's carry and discrepancy results, before attributing novelty.

**Decision rule.** Re-derive both identities with *a* = 1 and *a* = 1/3. Compare with a number known to be normal. Then search for an estimate using the actual Taylor numerators that fails on the controls. A restatement of digit balance, an empirical carry rate or a law averaged over other numerators cannot count as progress on the unchanged benchmark. Do not reopen the paused recurrence programme merely because a new diagnostic exists.

## Other constants and a transfer experiment

- **Every fixed target.** For any prescribed countable family of nonzero targets, LS-38 supplies one *z* making (*z*, *a*/*z*) jointly absolutely normal for each target. The pair (*az*, *z*) is jointly absolutely normal exactly when *a* is irrational. Neither operation transfers normality to *a*. In particular these facts can coexist with a rational product.
- **Already established degrees.** [BC-27](constants/bc-27.md) and [BC-30](constants/bc-30.md) illustrate simple normality without full binary normality. [Copeland–Erdős](constants/bc-48.md) is decimal normal. The [binary Stoneham number](constants/bc-49.md) is normal in its construction base while its ternary pair-defect problem is open. These examples calibrate what a partial theorem means.
- **Similar arithmetic.** Test the odd series with terms 2/(*m qᵐ*) for integer *q* ≥ 2. It sums to log((*q*+1)/(*q*−1)). At *q* = 2 this is ln 3. Work out the new spacing, moving-window error, offset, parity and concentration constants at every observation base. The ternary proof's lower bound on log base *q* of *b* must be replaced when *q* is large.
- **Alternating signs.** A test for π uses the Machin decomposition 16 arctan(1/5) − 4 arctan(1/239). Pair the terms at each odd index before permuting labels. Check absolute convergence and the tail of the second term in the fresh window. Split the oscillatory sum by residue modulo four to handle the signs. Prove one transfer or identify the first failed estimate. Normality of constructed proper subsums would still leave π itself open.
- **Different arithmetic.** The factorial series for *e* and Pell representations of √2 lack the same geometric window with an independently permutable family of comparable terms. Name and verify a replacement before applying a selection argument. For the fixed inputs seek a transition, discrepancy or signed recurrence estimate using their own arithmetic.

For Phase 84 separate three kinds of success: a new theorem about an unchanged constant, an effective construction of new normal numbers, or a rigorous limit on a transfer method. Record each under its actual quantifiers.
