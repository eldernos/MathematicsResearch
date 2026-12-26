# Phase 91 G re-check

**REVISE** — 0 blockers, 2 major findings, 1 minor finding. Both original blockers pass. Original Major 1 remains partly open despite the correct bounded stop. The other seven [original findings](G-review.md) are resolved. Cross-model review is not independent human peer review.

I checked the [note](../../notes/phase91/Logs/README.md) and [verifier](../../notes/phase91/Logs/verify.py) on a clean checkout of f46818e34742d52a4c107546bd50559e81c33f07. The two major findings concern separate claims in Theorem 2.2. Neither affects part (4), the cost-inclusive contradiction or the decision to leave BC-09 Open.

## Outstanding findings

**Major A — Theorem 2.2(1), support of the difference power.** Even for the first coordinate with $w_1/\theta\ge v_0$, the proposed small-weight condition checks only one endpoint. Take $m=1,K=2,w_0=1,v_0=1/2,w_1=\theta=1/10,\nu_1=3/2$. Then $\rho=2/5$, $z^2=3\lambda/5$ and $0.45<z<0.46$. Thus $w_1<zv_0/\nu_1$, but every admissible power has $c\ge2H$ and its $V^c$ term costs at least $2\lambda H>0.69H$. It is outside the lowest set for all large H. Even at $H=10$ there are 220 rows and at least 494 labels cheaper than $V^{20}$, by counting $150b+346l<346\cdot20$. For the least admissible exponent the limiting maximum score divided by H is

~~~math
\frac{\max(\nu_i w_i,\lambda)}{\min(w_i/\theta,v_0)}.
~~~

Compare this with $z$ on both sides, leaving equality to rounding and ties. Use the same index throughout. With mixed qualities a comparison involving only $\nu_1 w_1$ need not control every $\nu_i w_i$.

**Major B — Theorem 2.2(3), finite product simplex.** Outside the continuous simplex does not imply that the exponents split into K admissible local factors. Take $m=1,K=2,w_0=1,w_1=3,\theta=1/2,v_0=6,H=7$, so $\rho=1/6$. The monomial $U^3$ is outside since $9/7>1$. Both centres test all jets of total degree below two. A pure U product needs degree at least four. Even a relation reducing $U^3$ to terms of smaller total degree is impossible. Restricting to $U=V=T$ would give a monic cubic divisible by $T^2(T-1)^2$. The same rounding issue recurs at $H=6n+1$ with degree $2n+1$. Retain the simplex as a necessary bound on product leading exponents and the strict limiting intercept comparison. Withdraw the blanket finite annihilation claim. The corrected $H=25$ example and its derivative caveat are sound.

**Minor — Theorem 2.2 proof, finite sample description.** The two exact power comparisons use smaller illustrative dimensions. The stated Phase 88 formula gives $m=10^9$ and $4.4\cdot10^9$ at $d=10,20$, respectively, instead of 1000 and 2000. Label these as auxiliary checks. The asymptotic proof stands independently.

## Re-check of the eight original findings

1. **Blocker 1 passed.** Cancelling the common lattice factor $H^{m+1}/((m+1)!\prod w_i)$ gives $z^{m+1}=\lambda g^m K\theta^m/v_0$. Thus $z=g y_0$ leaves one power of $g$ below the line. Ties are resolved at exactly M. In 2.2(4), taking logs gives $\log y_0=-t+O(t^2)$, so the heavy forced intercept, cutoff and light cap have respective linear coefficients 103, 99 and 95. Strict gaps persist after rounding at fixed large d. A missing zero-centre row label kills A and an over-cap label gives a zero B row. In 2.3(1) the Hermite blocks have multiplicity $s_{\max}$ at each centre. The labels stretch the last simplex coordinate by K, leaving $\lambda K/((m+2)v_0)$ after the offset. The weak inequality $\lambda K/v_0\le g\theta$ gives the stated negative bound for $g\theta<2$. At $m=10$, $\rho=0.4(0.9)^{10}<1$ and $1.35<12<40\lambda<14<0.9(1.5)^{10}$, confirming the old test's failure.
2. **Blocker 2 passed.** K copies give fraction $\rho/K$. Separate minimization selects lower marginal quantiles, since simplex lattice counts converge on each slice and the continuous CDF is strictly increasing. The binomial recurrence subtracts exactly the mass at p times $1-u$. These relaxed minima give no upper bound on surviving valuations. At $m=d$, conditioning on probability $1/4$ changes either mean by at most twice its standard deviation. The cost-free margin tends to $1/2$, defeating the withdrawn dimension claim.

   For 3.2(4), rescaling by $r=K/w_0>1$ saves at least $4(r-1)/(m+2)$ against a loss at most $2(r-1)/(m+1)$ by concavity. This preserves strict success even with the reduced allowance, whose coefficient exceeds 4. Then $v_0>2$, $Y_0<x_0$ and $x_0Y_0=\theta s_0$ with $s_0<1$. The bound $y_0-Y_0\le-y_0\log(y_0)/m\le1/(em)$ gives the claimed $5/m$ remainder. Near one the net deficit is at least $1/(30\sqrt m)$ before that remainder. Elsewhere $c_m-1=o(m^{-1/2})$ uniformly permits part (3). Expanding $9x(x-2/3)^2+3(x-1/2)^2+1/4$ gives precisely $9x^3-9x^2+x+1$. Multiplication of $9x^2(1-x)<1+x$ by $1-x>0$ justifies the square root. The remaining coefficient $1/\sqrt2-2/3>1/25$ yields a deficit of order at least $m^{-1/4}$, dominating the remainder. Both cases exclude only the stated balanced relaxed test.
3. **Major 1 partial.** The bounded stop for History D2 correctly leaves simultaneous replacement cost, tails and cancellation open. The finite separations do not decide them. See A and B above.
4. **Major 2 passed.** Order and degree bound $s-l$ on both sides. At $s=0$ the forced label is $(\beta,0)$, and $b=\beta$ forces $l=s$. The dilation fails on an open region of the scaled simplex. Matching cost remains Open.
5. **Major 3 passed.** The restricted widths multiply to $1/16$ of the original pair, giving $(4p)^{-2k}$ after convolution. Translation preserves Fourier magnitudes. Among resonant tuples the last nonzero term in either radix dominates earlier terms, so a nonzero low resonance requires magnitude at least $2^{m_1}3^{n_1}$, excluded by the last gap. The tail decays as $81^{-km_k}$ against a polynomial times $4^{-km_k}$. In units of $q^{1-\alpha}$ the ternary contribution is at least $1/2$ and below $3^{1+\alpha}$, the binary contribution below $1/4$. The residue ratio exceeds $64/36$ eventually. The real may vary by configuration. The prefix example is explicitly separate.
6. **Major 4 passed.** The central binomial term bounds both quantiles only under the stated balance. At $q_*=10^{-12}$ the unbalanced ternary CDF at $10^{-5}$ is below $10^{-14}$ or equal to that upper bound, already too small. The expansion is one-sided with the required logarithmic hypothesis.
7. **Minor 1 passed.** GF-634 uses limsup and the full limit set. The rational coefficient $-1/2$, lower block orientation, integral cutoffs with $p\ge4$, tail factor and half-CDF correction (giving $7/8$ at $k=1$) all check out.
8. **Minor 2 passed.** Independent integer enumeration gave 50 labels through 3497 in thousandths, first-48 sum 116821 and first-43 sum plus five forced costs 120363. The top-120 assignment costs 129984. The greedy check requires 24 pivots. For both H=9 pairs the endpoint comparison separates the chosen set throughout the enclosure. Omitted weighted degrees start at 10 and omitted orders at 25, both above the cutoff in score.

## Replay

From the package directory I ran `python -I -B verify.py` and `python -I -B -O verify.py` and repeated both with each `--negative` argument below. CPython 3.13.13 on Windows AMD64 completed all 16 runs in 0.14–1.12 seconds each. All four package hashes were unchanged. Verifier SHA-256 was 07693c9eafadc4d76ea37b4614377cf50d4e22bce4c7a301e9b40614cc9a01f9. AST counts were zero for assertions, floating literals and float names. Both positive exits were 0 with empty stderr and exactly the [expected](../../notes/phase91/Logs/expected.txt) 534 LF bytes, SHA-256 8d78c4444013f7e7a876ed6eaf7dd518f3e68303461bbb10304dab5a6860794c.

Each negative exited 1 with empty stdout and exactly the indicated stderr plus one LF in both modes.

| Argument | Diagnostic |
| --- | --- |
| incomplete-wait | REJECT omitted incomplete wait |
| g1-collinear-rank | REJECT collinear degree collision has rank 2 not 3 |
| g1-wrong-gnorm | REJECT old g^m normalization fails at m=10 |
| g2-reversed-weight | REJECT reversed Bezout weight fails on j=1 anchor |
| g2-beta-no-loss | REJECT Beta slice loses more than 1/(10*sqrt(m)) |
| g2-unbalanced-beta | REJECT unbalanced Beta(3,3) exceeds balanced bound |
| control-linear-onset | REJECT linear onset excludes 21-bit constant runs |
