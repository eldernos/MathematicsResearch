# Phase 88 B · Interpolation cost, spread and shrinking targets

**Verdict.** The Phase 87 cover budget \(O(d^4(\log d)^3)\) is correctly reconstructed, and the B3 shrinking-target count with that budget holds for \(T=(\log N)^{4/5+\epsilon}\). The opposite-greedy comparison in Spread also reconstructs for both fibre types once the common-fibre argument in SharedFibre is included. If that comparison is accepted, the surviving cover budget is \(O(d^2(\log d)^2)\) and the leading visit power rises from \(5/4\) to \(3/2\). The notes at this pin still disagree on which budget is frozen. Cross-model review is not independent human peer review.

Reviewed snapshot `206b254f3b04e390c7831626175117aae6ab5738`. I read `AGENTS.md` and dispatch B1–B3, then [Interpolation/README](../../notes/phase88/Interpolation/README.md), [Spacing](../../notes/phase88/Interpolation/Spacing.md), [Spread](../../notes/phase88/Interpolation/Spread.md), [Packing](../../notes/phase88/Interpolation/Packing.md) and [SharedFibre](../../notes/phase88/Radices/SharedFibre.md). Comparison texts were [Frequency](../../notes/phase87/Visits/Frequency.md), [RationalLogs](../../notes/phase87/Visits/RationalLogs.md) and the Phase 87 interpolation record. Evidence remains **Paper proof**. Finite checks certify only the stated finite identities.

## Frozen input and leading powers

Write \(L=\log N\) and \(\ell=\log L\). An excess budget \(E(d)\ll d^p(\log d)^q\) is balanced by \(d\asymp L^{1/p}(\log L)^{-q/p}\). Fixed-depth visits then have order \(Ld\), and a binary discrepancy gap has order \(L\cdot Ld\).

| Input | Cover budget | Choice of \(d\) | Fixed visits | Binary gap from one |
| --- | --- | --- | --- | --- |
| README, Spacing, Packing, Phase 87 | \(d^4(\log d)^3\) | \(L^{1/4}/\ell^{3/4}\) | \(L^{5/4}/\ell^{3/4}\) | \(L^{9/4}/\ell^{3/4}\) |
| Spread, used by SharedFibre | \(d^2(\log d)^2\) | \(\sqrt L/\ell\) | \(L^{3/2}/\ell\) | \(L^{5/2}/\ell\) |

These are lower bounds on visit counts and on \(N(1-D_N)\). They give neither \(D_N\to0\) nor positive density. Spacing’s savings \(m\log\log m\) and \(2m\log\log m\) in \(\log R\) do not change the first row: with \(m\asymp d^2\log d\) one still has \(m\log R\asymp d^4(\log d)^3\). A drop from \(d^4(\log d)^3\) to \(d^4\log d\) would change only the log-log exponent. The Spread drop changes the leading power because \(\log R=O(\log d)\) while \(m\) stays \(O(d^2\log d)\).

The README obstruction is a different statement. After the exact first moments, the relaxed averaging test still forces \(m\gg d^2\log d\) along successful sequences. That blocks a dimension gain inside that test. It does not block a smaller \(\log R\).

## Geometric rank and matroid spread

### One ordered list

On a varying-\(Y\) component the positive frame directions are the positive coordinate directions. Right-to-left greedy selection on the positive coordinates therefore produces the same basis \(A\) as right-to-left greedy selection on the full frame list: the positive images already span, so index \(0\) is never chosen. Left-to-right greedy selection on the full list produces \(B\). Both fibre arguments therefore compare opposite greedy bases of one ordered list.

Let \(e_0,\ldots,e_m\) span a space of dimension \(k>0\), with the positive indices spanning and with no coloop. At the cut after index \(j\),

~~~math
|B\cap\{0,\ldots,j\}|=\operatorname{rank}\{e_0,\ldots,e_j\},
\qquad
|A\cap\{0,\ldots,j\}|=k-\operatorname{rank}\{e_{j+1},\ldots,e_m\}.
~~~

The cut excess is the prefix rank plus the suffix rank, minus \(k\), hence nonnegative. If \(j\in B\), then \(e_j\) is outside the preceding span. Absence of a coloop puts \(e_j\) in the sum of the preceding and following spans, so the two spans meet in a positive-dimensional space and the excess is at least \(1\). The last index cannot lie in \(B\), otherwise it would be a coloop. There are therefore at least \(k\) paying cuts, and

~~~math
\sum_{i\in A}i-\sum_{i\in B}i\ge k.
~~~

The same cut count gives \(\prod_A u_i/\prod_B u_i>R^k\) whenever \(u_{j+1}/u_j>R>1\). Loops are allowed. An exhaustive check of all \(\{-1,0,1\}\) lists of length at most \(4\) in dimensions \(1\) and \(2\), and length at most \(3\) in dimension \(3\), found \(5672\) admissible lists, including \(2376\) equality cases, and no failure of the cut identity.

### Varying-\(Y\) fibre

The dual of \(D_i=\partial_{X_i}\) in the logarithm frame is \(dX_i-dY/Y\). If a positive image were a coloop at a general smooth point, that covector would vanish on the tangent space, so \(X_i=\log Y+c\) on a local chart with \(Y\) as a coordinate. Characteristic zero makes \(Y\) and \(X_i\) algebraically dependent. A nonzero polynomial relation \(P(e^z,z+c)=0\) on a disc continues to the plane and contradicts the growth of the leading exponential. Index \(0\) is not a coloop because the positive images span. The argument uses the actual frame. A constant frame can have a coordinate coloop.

Frequency (5) then compares \(\prod_A w_i/\prod_B v_i\) with \(k!((m+2)/\sigma)^k\). Take \(u_0=v_0\) and \(u_i=w_i\). If \(0\notin B\), the ratio is \(\theta^k\prod_A u_i/\prod_B u_i>(R\theta)^k\). If \(0\in B\), the ratio is \(\theta^{k-1}\prod_A u_i/\prod_B u_i>(R\theta)^k/\theta>(R\theta)^k\). The choice \(R=2m(m+2)/(\sigma\theta)\) therefore beats the length bound for every \(1\le k\le m\). With Frequency’s \(\sigma=1/(20(m+1))\) one gets \(\log R=O(\log d)\) and \(\log U_d=O(d\log d)\).

### Common fibre

If every multiplicative centre equals \(1\), as for \(\pi\), a constant-\(Y\) curve may meet several centres. SharedFibre restricts to that fibre, imposes ordinary weighted jets, and uses the extra volume condition \(K(1+3\sigma)^m\theta^m<1\). On Frequency parameters, \(C\theta(1+3\sigma)<1-t_0/2\) on the sampled range, and \(m t_0\to\infty\), so the product tends to \(0\). Distinct centres on one fibre are required to differ in every positive coordinate. A curve through two such centres therefore makes every positive coordinate vary. A coordinate coloop would make that coordinate constant. Opposite greedy bases of the coordinate list then give a weight ratio greater than \(R^k\), and replacing weights by costs gives a ratio greater than \((R\theta)^k\). Nested components on the fibre have dimensions in \(\{1,\ldots,m-1\}\). There are \(m+3\) nested levels, so two consecutive dimensions agree. The case \(m=1\) is the whole fibre and is excluded by the auxiliary polynomial. The passage from the curve inequality to jets is the same blow-up as in Frequency.

For \(\arctan(1/2)\) one has \(e^{2ix}=(3+4i)/5\). The powers of this centre are distinct, so the distinct-fibre contact test still applies. Gaussian clearing is still required.

## Cost inequalities

README §3 keeps Frequency’s determinant parameters and checks the two counting limits, the margin \(\nu(A(1-\eta)-\theta)-(1-A(1-\eta))\ge85t_0^2\), and the summed error bound \(2t_0^2\). The sampled ledger at \(d\in\{1,2,7,32,257\}\) matches those rational comparisons. Rounding \(\lceil n\log B\rceil\) changes consecutive weight ratios by a factor less than \(3\), so the factor \(10\) in \(R_d\) and \(U_d\) is enough. The cutoff \(n_1\ge U_d(1+\log D)\) absorbs a multiplier that may grow with the target. The onset in the interpolation degree \(H\) is chosen after the finite tuple and does not appear in the exclusion.

The integer lower bound uses distinct labels, a common power of the observation radix, and column clearing by the least common multiple of \(1,\ldots,T_i-1\). SharedFibre replaces ordinary integers by Gaussian integers. A nonzero Gaussian integer divisible by an ordinary power of \(b\) has modulus at least that power, because the squared modulus is a positive ordinary integer. One complex embedding is enough. The analytic upper bound keeps the signed errors \(j\gamma(p_i/q_i-x)\) and \(G_i-\log(1+t)\). Reversing either sign changes the identity.

The averaging obstruction reduces to \(w_0\ge K\) by scaling, forces \(v_0>2\), and then forces \(\theta>1/16\) by the convex endpoint comparison. The remaining loss is at least \(\frac1{32}\min\bigl(1,(\log v_0)/m\bigr)\). Combined with \(4F/v_0<1/(4d^2)+5/m\), this yields \(m\gg d^2\log d\). The obstruction applies to that score test and its stated denominator allowance. A sharper clearing estimate, or a different interpolation, remains open.

Spacing’s scalar threshold

~~~math
\log L_0=m\bigl(2\log m+\log(1/\sigma)-\log\log m+O(1)\bigr)
~~~

is the correct order for the allocated derivative budget. The rational choice \(s_k=\sigma(1-r)r^{m-k}\) meets (3) in the eight recorded dimensions. The length examples on the diagonal and on the coordinate subspace show that each side of (5) can be attained separately. They do not attain both sides in the exclusion range, and they do not address the greedy spread comparison.

## Packing, saturation and B3

Packing starts from the Phase 87 exception theorem, with the old sizes \(m=O(d^2\log d)\) and \(\log R,\log U=O(m\log m)\). The finite inequality

~~~math
W\le H/P+C(H+1)+\min(W,B)
~~~

charges hit units, at most \(2(r+1)\) small runs per wait, and the occupied length of large runs. Witness propagation uses \(h=\lfloor(e-A_u)/\nu\rfloor\), including equality at the cutoff. Enlarging each greedy interval by \(\exp(\delta)\) covers the witness segments because \(\exp(\delta)>1+1/P\) and \(h\ge P\).

For B3, \(P=\lceil Ne^{-T}\rceil\), \(T\to\infty\) and \(T=o(L)\). Then \(W=T+o(1)\). The old sizes give \(\log U_d=O(\sqrt{T\log T})=o(T)\). The depth cap \(S=P/(4\max(U,d))\) eventually exceeds \(Ne^{-2T}\). The dyadic choice \(r=\lfloor\log_2(Ne^{-2T})\rfloor\) is admissible and yields tolerance \(2^{-Ne^{-2T}}\). With \(d=\lfloor\lambda T^{1/4}/(\log T)^{3/4}\rfloor\) one gets \(B\le T/4\) and

~~~math
H+1\gg_x\frac{T^{5/4}}{(r+1)(\log T)^{3/4}}.
~~~

At maximal depth \(r+1\asymp L\). The count diverges for \(T=L^{4/5+\epsilon}\) with \(0<\epsilon<1/5\), and also for \(T=L^{4/5}(\log L)^{3/5}\omega(L)\) with \(\omega\to\infty\). At \(T=L^{4/5}\) the displayed lower bound tends to \(0\). The linear endpoint remains open. This is a new start-and-target schedule, not a substitution into a fixed-\(\rho\) theorem.

The block construction fills a cover of ratio \(R\) by large left runs of one binary orbit at depth \(0\). The occupied product tends to \((m-1)\log R\). The orbit changes with the parameters, and the statement is for one quality and one multiplier. A first stronger test is to impose two qualities on the same model. The Kempner number and the shifted Taylor histories show that an ordinary measure, or a finite-range update argument, does not give the packing.

If Spread is frozen, the same B3 schedule may keep the old \(d\) and inherit a stronger unused budget, or reoptimize to \(d\asymp\sqrt T/\log T\). The reoptimized count is of order \(T^{3/2}/((r+1)\log T)\) and already diverges for \(T\gg L^{2/3}\). Packing does not claim that reoptimization.

## Applicability

- Distinct rational-logarithm centres: varying \(Y\) uses the logarithm-frame spread; a constant fibre meets at most one centre.
- Common fibre, including \(\pi\): SharedFibre’s fibre argument is necessary. Spread’s sentence that the constant-fibre test needs no further separation applies only to distinct \(y_j\).
- All integer bases: the exception theorem may be stated uniformly in \(b\), with weights \(\lceil n\log b\rceil\). Digit-change and discrepancy transfers still need the quiet-run comparison. SharedFibre’s range \(2\le b\le N/G(N)\) uses the Spread count \(G(N)=L^{3/2}/\ell\).
- Darling’s Theorem C remains a separate conditional comparison for \(\pi\). SharedFibre’s unconditional claim depends on Spread and on the Gaussian determinant.
- Affine images \(ux+v\) enter through the quiet-run multiplier, after clearing denominators. There is no transfer to \(\pi^2\) or \(\zeta(3)\) from an ordinary measure.
- No note here gives a last exceptional exponent, a linear tolerance, positive density, or normality.

## Explicit repairs

1. In Spread, define the cut excess as \(|B\cap\{0,\ldots,j\}|-|A\cap\{0,\ldots,j\}|\), equal to the prefix rank plus the suffix rank minus \(k\). The present wording lists the two prefix counts without naming that difference.
2. In Spread and SharedFibre, state that the positive frame images are the positive coordinate images, so \(A\) and \(B\) are opposite greedy bases of one list. Record the two cases \(0\notin B\) and \(0\in B\) in the cost comparison.
3. In SharedFibre, write the fibre pigeonhole: dimensions lie in \(\{1,\ldots,m-1\}\) and there are \(m+3\) nested components. Keep the extra volume condition visible next to Frequency’s two margins.
4. In Spacing, restrict “the exponents … stay the same” to the scalar-threshold and zeroth-weight savings. Those savings do not decide the Spread budget.
5. In README §3, after a coordinator freeze, replace the surviving cover budget by the accepted value. Keep the §4 obstruction as a statement about \(m\) in the averaging test. Repair the double comma in \(\min\{x_0,,m/(m+2)\}\).
6. In Packing, retain the old-budget B3 theorem as a consequence of the Phase 87 exclusion. If Spread is accepted, add the reoptimized shrinking-target count as a separate statement, with the new cutoff \(\log U_d=o(T)\).
7. Freeze one budget before any discrepancy or radix note replaces \(F(N)\) by \(G(N)\). SharedFibre already uses \(G(N)\). Radices/README and Discrepancy/README still use \(F(N)\).

## Finite replay

On Hail, after stripping CRLF from the Windows checkout, the three interpolation checkers matched their expected files in ordinary and optimized modes:

```sh
python3 -I -B dimension.py
python3 -I -B spacing.py
python3 -I -B packing.py
```

SHA-256 values: `dimension.py` `91f436193ef3761ddea16e1d1ba9ae089348ef76eb13699e960628311c155a01`, expected `aa2185aa5650bfe47e13facce46826129e9318bee3eb4ff3eba53371e8c9ce72`; `spacing.py` `6db4c5310482926846312c1b15f9aad2d198cb5f9ac48025b7656be056d02335`, expected `5ff1c66a3da750d22606231071bbf7e210a8b562aa51ea2b446195fa16b305ad`; `packing.py` `1eef2e8df4dc885472ea130a3b0462f7193dd888d9436a9c0a56a9787f1a41fb`, expected `bdc60a7be7a343939f8e361223502639edd84048f2c4f7e0773f048a65b08061`. The spacing control `--bad-spacing` failed as intended. Independent probes checked the cut identity, geometric products, the scalar comparison \(R=2m(m+2)/(\sigma\theta)\), the README margin samples, the B3 exponent arithmetic, the fibre volume reserve, the centre \((3+4i)/5\), and the six-digit filler margin. Those probes are finite algebra. They do not certify the projective step, the no-coloop geometry, or the asymptotic obstruction.
