# Phase 65 Wave I Team W · R1-W-SharpParity-Astra

**Verdict — Revise.** **0 Critical / 1 Major / 4 Minor / 3 Nit.**

For even $b=2m\ge4$, invariant Borel probabilities on $[0,1)$, $P=(m-1)/(b-1)$, $\Pi=P+\delta$, and half-open interval discrepancy, the **Appendix D sandwich and sharp limit pass**. So do **Theorem 5.2 and the improved constant in Corollary 5.3**. All three stationary Markov measures pass the claimed comparison with $\Psi^{-1}$. The stronger comparison with the actual Appendix D measure **fails for B**. At precisely the same parity the construction beats B. This is the reason for revision.

Cross-provider AI review is internal review and **NOT independent human peer review**. This is a separate review of the Opus note and code. No benchmark change, new Lean theorem, priority claim or external referee endorsement follows.

I use $S(t)=\sum_{n\ge1}\min(b^{-n-1},t)$, $\Phi(t)=b(m-1)t+bmS(t)$, $\Psi(t)=bmS(t)-bt$ and $\eta(\delta)=\inf_{\Pi=P+\delta}(D-\Pi/b)$ over invariant probabilities.

## Findings and required changes

Locators below refer to the [note](w1-w-sharp-parity-opus.md) and [script](../../scripts/phase65_w1_w_sharp_parity_opus.py) fingerprinted at the end.

| ID | Location | Finding and actionable fix |
|---|---|---|
| M1 · Major | Note 19, 348–356, script 33–35, 1055–1056 | The test compares excess with the **nominal** upper bound $t=\Psi^{-1}(\delta)$. The assertion that all three beat the construction is false. Say all three beat the bound. Limit any comparison with the actual measure to A and C and add the exact witnesses below. B has strictly larger discrepancy. Rename the check at 1056 accordingly. |
| m1 · Minor | Note 212, 387, 473 | The stated $O(t)$ saving in κ units confuses two scales. The relative excess saving is $O_b(t)$, while the change in the normalized second-order term is $\Theta_b(t\log_b(1/t))$. Delete the rate or use the derivation below. Both vanish. The three reported strict cases are correct. The same inequalities imply strictness throughout the stated range. |
| m2 · Minor | Note 287–293, 309–322 | Specify **interior** indices $1\le i<b$ throughout the slack budget. Counting endpoints adds $2\beta$. The value in line 322 drops $m\eta\omega^+$ unless the objective has first had that constant removed. Restore it or explicitly maximize only the remaining part. Justify continuity and strict increase, for instance by the exact reduction below. The final constant is correct. |
| m3 · Minor | Note 402–425 | Correct the Lean plan for the ambient space, branch endpoint, and simultaneous branch sum. In particular the proposed preimage equality is false on ℝ and the given tails do not generate its Borel sets. Use the supported restriction and half-lines as detailed below. |
| m4 · Minor | Note 14, 139–145, 159–163, 192, 202, 450 and script 18–21, 215–218, 474–490, 574–578, 636–641, 1097–1100 | Narrow the finite coverage language. E3 checks weaker A/O bounds, the S2 methods share one evaluator, S3 samples the preimage identity, S4 samples some iterate comparisons. Give the actual domains below. The analytic windows and the full S4 discrepancy scan are unaffected. |
| n1 · Nit | Note 35–41, 50, 62–67, 107, 149, 169, 243 | State $0<\delta\le c=1-P$ for a real-valued infimum, or set $\inf\varnothing=+\infty$. Define $S,\Phi$ on nonnegative arguments and invert Ψ on $[0,b^{-2}]$ only. At the closed endpoint use $r\le1-p$ at the cap join. Use $cu\le u$ at zero. |
| n2 · Nit | Note 334–342, 374–382 | Retain the explicit $s_1>0,\rho>0$ condition in the non-tightness heading. The atom at 0 gives $\rho=\varepsilon=0$. Call the nominal slack calculation a calculation with the allowed bound $d$, separate from the actual slack. Label the LP column as grid discrepancy **minus** $p/b$. Raw discrepancy cannot be a lower bound on excess by relaxation alone. |
| n3 · Nit | Note 208–210, 358–362, script 1065–1067 | Mark truncated decimal values of $d$ and the inverses as approximate or downward rounded. Use ≈ in printed inverse values. The outward upper bounds on excess and ratios are valid. |

## M1. Exact comparison at matching parity

**Finite certificate, independently recomputed.** I parsed only the three literal count blocks, decoded indices as lexicographically ordered tuples of length $K$ including initial zeros, and recomputed prefix and suffix counters. Every listed word is distinct, in range and positive. Missing edges have count zero. In each row the two counters agree state by state.

| Case | K | Edges / positive states | Total C | Counts of digits 0, 1, 2, 3 |
|---|---:|---:|---:|---|
| A | 6 | 334 / 259 | 4294967334 | 1670125262, 477358404, 1622683025, 524800643 |
| B | 6 | 262 / 210 | 4294967332 | 1552815238, 594668424, 1525244684, 622238986 |
| C | 7 | 721 / 585 | 4294967365 | 1488443168, 659040511, 1482242590, 665241096 |

On positive states $v$, initialize with $\mathrm{out}(v)/C$ and append $a$ with probability $c(va)/\mathrm{out}(v)$, shifting one place. Balance proves stationarity. Zero-outdegree states are unreachable. The all-3 loop has zero stationary flow in each case. By stationarity and countable union, every eventually-all-3 expansion together has probability zero. Hence the coding takes values in $[0,1)$ almost surely, sends shift to $T_4$, and gives the half-open cylinders their stated probabilities even at ambiguous expansions. No hypothesis of atomlessness is needed here.

The orders really are minimal. The two positive contexts $0^{K-1}$ and $10^{K-2}$ end in the same $K-2$ symbols. The latter always appends 0, whereas the former appends 0 with probabilities $1/4,\ 2097152/45675349,\ 366192617/385629863$, respectively. All four counts within each row also verify the two unequal parity classes.

I computed $\Pi=2(c_0+c_2)/C-1$ and multiplied conditional probabilities afresh over all $4^9$ digit strings, with exact fractions. Exactly 766, 526 and 1100 had positive mass. Each total was exactly one. In forward order the oscillation of the grid prefix error is $D_9$. Monotonicity bounds the full oscillation by $D_9+2/4^9$. The script scans in reverse and rounds each cylinder down and up at scale $2^{256}$. Its use of the next upper mass and the previous lower mass is conservative. The extra rounding cost is at most $2\cdot4^9/2^{256}$.

| Case | Exact Π | Exact δ | D₉, truncated | D upper | Excess upper | Ratio upper |
|---|---|---|---:|---:|---:|---:|
| A | 1145324620/2147483667 | 143165577/715827889 | 0.144839137857 | 0.144846768 | 0.011513435 | 0.872598 |
| B | 465288128/1073741833 | 322122551/3221225499 | 0.112901000304 | 0.112908630 | 0.004575297 | 0.941204 |
| C | 1646404151/4294967365 | 644245088/12884902095 | 0.097642364366 | 0.097649994 | 0.001816661 | 0.917892 |

The ratios use the unrounded enclosures. Even substituting the displayed excess caps in Ψ gives strictly less than the exact δ. Use $\Psi(x)=12x+1/24$ for A and B and $20x+1/96$ for C. **The quantity bounded strictly below $\Psi^{-1}(\delta)$ is the excess $D-p/4$.**

For the following comparison I recomputed the Appendix D measure at the exact $t$ in each row. A direct independent evaluator uses the upper envelope of the affine partial sums
```math
 f(u)=\max_{k\ge0}\{c(1-b^{-k})u-mkt\}.
```
Only $k=0$ and positive $k$ with $b^{-k}>t$ are needed. For $0\le z\le z_0$ invert the rising graph by taking the minimum of $(z+mkt)/(c(1-b^{-k}))$ over those positive indices. This gives $U=bt$ at zero and $A(z)=bz-m(U-bt)$. I evaluated the digit recursion from $M(0)=0,M(1)=1$ and also checked the values against the script's separate knot evaluator.

* **A** has $t=2720145959/206158432032$. At $u=49/64$, $u-M(u)=238943348753/1649267456256>0.144846768$. A wins.
* **C** has $t=5440291817/2748779113600$. At $u=193/256$, $u-M(u)=10749157947263/109951164544000>0.097649994$. C wins.
* **B** has $t=501079525/103079215968$. Put $N=65536$. B assigns $[41/N,12705/N)$ mass $1314788485/4294967332$. In the six-digit indexing this includes the whole positive mass of words 2 through 794. The only two-digit continuations of 2 with positive mass have indices 9, 10, 14, and the only one for 794 is 0. Subtracting the length gives $D_B\ge992953495641/8796093095936$. For the Appendix D measure the maximum of $i/N-M(i/N)$ on this grid occurs at $i=50193$ and equals $23822537409739/211106234302464$. Since $\sup G=0$, adding **one** mesh gives $D(\mu_t)\le11912879317619/105553117151232$. Thus
```math
 D_B-D(\mu_t)\ \ge\ \frac{2562630073}{105553117151232}>0 .
```

The last finite maximum is reproducible by starting with the list $[0,1]$. Eight times concatenate, in increasing $j=0,1,2,3$, the lists $(j-p(j\bmod 2)+S_j(z))/4$ for all old entries except the last, then append 1. In B the low graph simplifies to $A(z)=4(z-6t)_+/5$ up to $z_0$. This provides a short check independent of interpolation.

## Appendix D re-derivation

### D1 · Passed, including atoms

Use $r=1/b,\ c=m/(b-1),\ \eta=D-p/b$. Right tails $M(u)=\mu[1-u,1)$ give $D=\sup G-\inf G$ for $G=M-\mathrm{id}$ by subtracting nested half-open intervals. No extremum has to be attained. The odd total is $(1-p)/2$, and all but the last odd cell have mass at least $r-D$. Hence $M(r)\le(1-p)/b+(m-1)\eta$.

The complementary heads in the even cells have total at most $m((1-u)/b+D)$. Subtract this from $(1+p)/2$ and take the positive part of the **total**. The even tails and the final rightmost tail are disjoint preimage pieces. Thus
```math
 M(u)\ge m(u/b-\eta)_++M(u/b).
```
No two cell masses were equated. Iterate from $r$, discard the nonnegative last tail, and write $a_n=b^{-n-1}$. Since $bm\sum_{n\ge1}a_n=c$, this gives
```math
 \delta\le b(m-1)\eta+bm\left(\sum_{n=1}^N\min(a_n,\eta)+b^{-N-1}/(b-1)\right).
```
For $\eta\le0$ the geometric remainder alone bounds δ above and tends to zero. Thus $\eta>0$. The excess of the displayed right side over $\Phi(\eta)$ is $bm\sum_{n>N}(a_n-\eta)_+$. It vanishes **iff** $b^{-N-2}\le\eta$, including equality. Saturation here refers to equality of the two bounds. The discrepancy inequality can still be strict.

Uniform geometric domination makes $S=\sum\min(a_n,t)$ continuous even at zero. The linear term makes Φ strictly increasing and unbounded, hence an increasing homeomorphism of the nonnegative half-line. Apply its inverse to each admissible excess before taking the infimum. The fixed atoms at 0 and $1/(b-1)$ have parities $+1,-1$ and supply nonemptiness by mixing on the feasible domain. This proves the claimed lower bound without an optimizer.

### D2–D3 · Passed, including all joins and the closed endpoint

For $0<t\le r^2$, write $p=P+\Psi(t)$, $d=p/b+t,\ L=p-d$. The partial-sum envelope above is the sum of positive parts because the summands switch sign in order. It is flat on $[0,bt]$. Where $k\ge1$ terms are active its slope is $c(1-b^{-k})\in[1/2,c)$. Removing the first term gives $bf(u)-bf(u/b)=m(u-bt)_+$. Direct summation gives $z_0=f(r)=c/b-mS(t)=r-d$, so $h=\max(f,u-d)$ changes formulas exactly at $r$.

On $b^{-K-2}<t\le b^{-K-1}$, $K\ge1$, $S=Kt+b^{-K-1}/(b-1)$. The slopes of Ψ are $b(mK-1)>0$, its limit at 0 is zero and
```math
 \Psi(r^2)=c-r=\frac{2m^2-2m+1}{2m(2m-1)} .
```
Thus $r<P<p\le1-r,\ L-z_0=p-r>0$. The image of the flat graph is exactly $(0,0)$. On a rising piece the slope of $A(f(u))=bf(u/b)$ with respect to $f(u)$ is $(1-b^{1-k})/(1-b^{-k})\in[0,1)$. This includes zero for the first piece. With $g=z_0-A(z_0)$, $0\le g\le z_0<L$. The continuation $\min(1-p,z-g)$ agrees at the join because $A(z_0)\le z_0<r\le1-p$. Its cap knot is strictly between $z_0$ and 1. The two joins of $O=\min(1-p,(z-L)_+)$ are $L,1-d$.

Both A and O rise by between zero and the input increment. Hence $E=(bz-A-(m-1)O)/m$ has slopes in $[1,2]$. All vanish at zero and reach $1-p,1-p,1+p$ respectively. On $[0,r]$, $O(f(u))=0$ and $E(f(u))=(u-bt)_+$. At $t=r^2$, $p=1-r,\ d=r,\ z_0=g=0$, and the low graph is a singleton. No division by a zero-length piece is needed.

For every $h(u)\le z\le u$ the following checks cover the entire state polygon.

| Window | Independent check |
|---|---|
| W1 | Zero initial values and Lipschitz constants at most one give $A,O\le z$. |
| W2 | Both $z-L$ and $1-p$ dominate $u-p$, hence so does O. |
| W3 | In fact $A\ge u-p$. Below $z_0$ one has $u\le r<p$. Above it $z-g\ge u-r$, and the cap is at least $u-p$. This implies $A\ge u-bd$ with minimum slack $bt$ at $u=z=1$. |
| W4 | $E(z)-z$ is increasing in the weak sense and ends at $p$, giving $E(z)\le u+p$. |
| W5 | Through $r$ use $E(z)\ge E(f(u))$. Later use $z-z_0\ge u-r$ and the slope lower bound one from $E(z_0)=r-bt$. Both yield $E(z)\ge u-bt$. |
| W6 | Through $r$ use monotonicity and the graph identity. Later $bf(u/b)\le A(z_0)+c(u-r)\le z-g$, and $bf(u/b)\le bf(r)=1-p-bt$. This works immediately to the right of $r$ and at the cap. |

### D4 and inversion · Passed

The continuous nondecreasing functions with normalized endpoints and $h\le M\le\mathrm{id}$ form a closed nonempty subset of the uniform Banach space. The identity belongs since $f(u)\le cu$. Use A on right branch 0, O on positive even branches and E on odd branches. The numerator at the right end of branch $j$ is $j+1-p((j+1)\bmod2)$, exactly the next left value. The ends are 0 and $b$ before division by $b$. Monotonicity and continuity glue. W1 and W4 give the upper cone bound, W2, W3 and W5 give $v-d$, and W6 gives $f(v)$ where $v\le r$. The uniform Lipschitz bound is $2/b<1$. Banach gives a unique fixed point **in this space**, with no uniqueness assertion for optimizers.

Extend $F(x)=1-M(1-x)$ constantly by 0 and 1 outside the unit interval. It is continuous and nondecreasing. Its Stieltjes probability has no atoms, including at 0 and 1, and gives $[s,t)$ mass $F(t)-F(s)$. In particular the prescribed reverse tails are recovered. In cell $k$, $T_b(y)=by-k$, so the preimage of $[1-u,1)$ **within the unit interval** is the disjoint union of $[(k+1-u)/b,(k+1)/b)$. At a wrap the right end goes to zero in the next cell. For $u=0$ all pieces are empty and for $u=1$ they partition the space. There is no lost or duplicated endpoint.

On putting $j=b-1-k$ the mass of a piece is $S_j(M(u))/b$ by the fixed point. Summation gives $M(u)$ identically. Tails form a generating π-system on $[0,1)$, so invariance holds for every Borel set. The odd digits have mass $(1-p)/b$ each and the even digits $(1+p)/b$ each. Their contrast is $p$. Since $-d\le G\le0$ and $G(0)=G(1)=0$, all half-open intervals have discrepancy at most $d$.

Altogether, for exactly the increasing branch range $0<\delta\le c-r$,
```math
 \Phi^{-1}(\delta)\le\eta(\delta)\le\Psi^{-1}(\delta).
```
For either inverse input $t$, write $\lambda=\log_b(1/t)$, $\theta=\{\lambda\}$. The piece formula gives $S/t=\lambda+\omega(\theta)$, where $\omega=b^\theta/(b-1)-1-\theta$. Endpoint values agree, the second derivative is positive and the minimum is at $\log_b((b-1)/\ln b)$. Thus $Y_X=\delta/(bmt)=\lambda+O_b(1)$ and $H=\log_b(1/\delta)=\lambda-\log_b(bmY_X)$. Both $Y_X/H$ tend to 1. **Reciprocation reverses the bounds**, so $Y_\Psi\le\delta/(bm\eta(\delta))\le Y_\Phi$. This proves $\lim_{\delta\downarrow0}\eta(\delta)\log_b(1/\delta)/\delta=1/(bm)$. Mixing the constructed measures down to parity $P$ with Lebesgue measure and letting $t\to0$ gives $\eta(0)=0$ by the cell lower bound. Thus the right derivative is zero.

For the explicit correction, $\delta\le\Psi(b^{-3})=(b-1+m/(b-1))/b^2<1/b$ gives $H>1$, $Y_\Psi\ge2-1/m$, and the other inverse values of Y are larger. On this branch $Y-\log_bY$ increases. Substituting $Y_0=H+\log_bH+C$ gives at most $H+C$. Adding $(\log_bH+C)/(H\ln b-1)$ gives at least $H+C$ by $\ln(1+x)\le x$. This verifies both directions of Lemma 4.3 and its use in Theorem 4.4.

## Section 5 · Sharper lower bound passed

**Paper proof.** Let $g_i=G(i/b)$, $\alpha=-\inf G,\ \beta=\sup G$. The signed sum of the cell increments telescopes to $p=2\sum_{i=1}^{b-1}(-1)^i g_i$. With interior slacks $s_i=g_i+\alpha$ on odd indices and $s_i=\beta-g_i$ on even ones, this says $p/2=m\alpha+(m-1)\beta-\sum s_i$. Hence $\sum s_i=m\eta-\beta$. This does not require $\beta=0$. For example the invariant atom at $2/3$ in base four has $\beta=2/3$, so including the two endpoints would break the budget.

For each odd right index $j$, the branch mass is at least $(u/b-s_j)_+$. Keep branch zero and iterate. The partial sums increase and are bounded by the geometric series, even if some $s_j=0$. Therefore
```math
 M(r)=c/b-\sum_{j\ {\rm odd}} S(s_j)+\varepsilon,\quad \varepsilon\ge0.
```
Equating this to $r-\alpha+s_1$ gives the stated $\delta=R(s)-b\varepsilon$, including the penalty on **all** interior indices other than 1. Dropping even slacks increases R, unused budget can go into $s_1$ without decreasing R, and concavity averages the remaining odd slacks. This is a relaxation. It need not realize any maximizing vector as a measure.

**Independent check of the maximum.** Reindexing the sum gives
```math
 S(y)-y=S(by)/b-(y-b^{-2})_+ .
```
Put $w=bm\eta/(b+m-1)$. Weighted Jensen on $x,by$ bounds $S(x)+(m-1)(S(y)-y)$ by $(b+m-1)S(w)/b$. For $w\le1/b$ take $x=w,\ y=w/b$. For larger $w$ take $y=b^{-2}$ and put the rest in x. Then $x\ge1/b$ and both arguments are on the plateau. This proves the exact formula
```math
 \widetilde\Phi(\eta)=b(m-1)\eta+(b+m-1)S(w).
```
It is continuous and strictly increasing on $[0,\infty)$. This independent expression agreed with the script's one-sided-slope optimizer in **48/48** S6 cases. The cutoffs in S6 are interior and the derivative signs exclude both accumulating endpoint regions. The reversed side at x in the derivative test is correct because x decreases with y.

Equal sharing gives $bmS(\eta)\le\widetilde\Phi$. The upper inequality is strict since $w>\eta$ and $S(s)/s$ strictly decreases for $s>0$ by the infinitely many terms already capped at the smaller argument. Thus $\Psi<bmS\le\widetilde\Phi<\Phi$. At $\eta=b^{-K}$, $K\ge2$, S is affine from η to $b\eta$ (constant on the last such interval). This makes the equal split optimal, though it need not be unique. Away from those knots the derivative at equal sharing is negative.

For $\eta\le b^{-2}/m$, $w\le b^{-2}$, so the exact correction is
```math
 \kappa_{\widetilde\Phi}=\omega(\{\log_b(1/w)\})-1/m+\log_b(3-1/m).
```
This proves the improved bound directly. In the note's smooth majorant the total optimized value is $m\eta(\log_b(1/\eta)+\omega^++\log_b(3-1/m)-1)$. Inversion is legitimate since $\widetilde\Phi^{-1}(\delta)\le\eta(\delta)\le b^{-3}$ in the small-δ range. The gain is strict because $3-1/m<b$.

For base four I get $0.16448308361145<C^-<0.16448308361146$ and $0.99429738077701<\widetilde C^+<0.99429738077702$, versus $4/3$. I verified the six-place outward bounds on both constants in all five rows using rational logarithm bounds. Reduce positive arguments by reciprocation and powers of two to $1\le x\le2$, put $v=(x-1)/(x+1)$, sum $2\sum_{j=0}^{23}v^{2j+1}/(2j+1)$, and bound the remainder by $2v^{49}/(49(1-v^2))$. For $b\ge8$ positivity of $C^-$ also follows from $m\ln b>b-1$ and $1/\ln b>2/b$.

**Section 5.3.** The active affine summands at $r$ support the convex lower envelope at $(1+w)/b$ with increment $w\rho$. Omitting ties only weakens the bound. Replace the old branch-1 estimate by its maximum with $w\rho-\varepsilon$ at $w=b^{-n}$. Summing the extra terms gives exactly $\varepsilon\ge\Lambda_s(\varepsilon)$. The geometric majorant $b^{-n}\rho$ gives continuity, and $x-\Lambda_s(x)$ is strictly increasing to infinity from a nonpositive value. If $s_1,\rho>0$ the tail gives $\Lambda_s(0)>0$. The fixed-point refinement passes with its stated condition. The exploratory numbers are not certificates.

## Strictness on the constructed measure

**Finite certificate.** At mesh $1/N=b^{-K}$, put $B=\max_i(i/N-M(i/N))$. Monotonicity gives $B\le D\le B+1/N$. The independent envelope recursion above reproduces the following exact values.

| b, t | K | Maximizing index | B | Upper bound | d minus upper bound |
|---|---:|---:|---:|---:|---:|
| 4, 1/64 | 7 | 12561 | 5081/32768 | 5083/32768 | 37/32768 |
| 4, 1/17 | 7 | 13633 | 126375/557056 | 126409/557056 | 8759/557056 |
| 6, 1/216 | 5 | 6517 | 3397/34992 | 6803/69984 | 1/69984 |

**Referee deduction for m1, paper proof separate from S4.** Write $q(x)=M(x)-f(x)$ on $[0,r]$, $a=(1-r)(1-c)$. I obtain
```math
 q(x)\ge axt\qquad(bt\le x\le r).
```
Indeed, for $v=bx\ge r$, monotonicity and the cone give $M(v)\ge z_0+\max(t,v-r)$. On the uncapped A branch subtract $bf(x)\le A(z_0)+c(v-r)$. On the cap the difference is at least $bt$. Thus $bq(x)\ge(1-c)t$ here. For earlier x, propagate from the first $b^j x\in[r/b,r]$. At step $i=1,\ldots,j$, $b^i x\ge b^{i+1}t$, and A from $f(b^i x)$ through $M(b^i x)\le r$ has slopes at least $(1-b^{-i})/(1-b^{-i-1})$. The cap is beyond this interval. The product telescopes to at least $1-r$. Dividing by $b^j$ and using $b^j x\le r$ gives the claim.

At $v=(j+u)/b$, the slack $M(v)-v+d$ is at least t on A and O by W2 and strengthened W3. On E, b times the slack is $E(M(u))-u+bt$. This is positive for $u<bt$, and at least $q(u)>0$ for $bt\le u\le r$. For $u\ge r$, $M(u)\ge z_0+\max(t,u-r)$. On the first t units above $z_0$ the O term vanishes since $L-z_0=p-r>t$. E therefore has slope at least $2-1/m$ there and at least one thereafter. The slack times b is at least $(1-1/m)t$. By continuity on the compact interval **$D(\mu_t)<d$ for every $0<t\le r^2$**. Consequently strict improvement over the nominal inverse holds throughout $0<\delta\le c-r$.

For the rate take $t\le r^3$. The only remaining lower estimate needed is for $u<bt$. If $u<t$, use $bt-u\ge(b-1)t$. Otherwise $bt\le bu\le b^2t\le r$. A is zero up to $f(b^2t)$ and then has slope at least $1-r$ through r. Thus
```math
 M(u)\ge(1-r)\big(a u t-c(bt-u)\big),
 \qquad E(M(u))+bt-u\ge(1-r)a t^2 .
```
The last inequality uses $E(z)\ge z$. Together these estimates give $d-D\gg_b t^2$. Conversely choose a power $x=b^{-k}\in[bt,b^2t)$. Propagating the 1-Lipschitz bound for A down from $q(r)=t$ gives $q(x)\le bxt$. Taking $u=x$ on E gives $d-D\le2q(x)/b\le2b^2t^2$. Hence the relative saving is $\Theta_b(t)$. Replacing $t$ by $t-(d-D)$ in $\delta/(bmt)$ changes it by $\Theta_b(t\log_b(1/t))$, since $\delta=\Psi(t)$. The logarithm in κ changes by only $O_b(t)$. This explains the scale correction without affecting the sharp limit.

## Evidence and Lean boundary

**Kernel-verified, existing result only.** The [Phase 64 source](../../NormalityChecker/Phase64ParityThreshold.lean) at lines 69–88 defines Tb on ℝ, half-open cells, signed contrast and discrepancy including $s=t$. Lines 587–600 give the scalar finite chain. Lines 610–715 prove the cell version and then §1's exact finite inequality at 708–715 for $b=2m,\ 1\le m$, a finite measure on ℝ, measure preservation, unit mass on $[0,1)$, the contrast equation and discrepancy bound, arbitrary real η and natural N. The coefficient $(b-2)/(2(b-1))$ is P. Extend a probability on the interval by zero. The [Phase 64 Hail receipt](../phase64/verification.md) records the standalone kernel replay at commit `536d78a340e1d1c0bc39c71290380c5bee10eb23`. Its Lean blob and HEAD's both equal `6727238ca948bda1855a7760004e339e1cf36f2b`. No new Lean build or kernel replay was performed here.

**Stage A.** L1–L4 and L9a are plausible with $b>1,\ t\ge0,\ m\ge2$ in the sharp result. Use natural reciprocal powers to match the finite theorem. Negative t makes the series nonsummable, so handle that branch with the finite theorem alone. For the power formula require $k\ge1$. L3's pointwise strict conclusion becomes a weak inequality on taking the infimum. Stage A gives only the lower asymptotic. For §5.2, applying `tail_chain_finite` independently to the same M for each branch then summing would count $M(r)$ m times. Generalize its forcing term to a function of u and telescope the sum of positive parts **once**.

**Stage B.** Lines 732–754, 936–1044 and 1203 onward give the old cap algebra, windows, gluing and linear frontier. None implements the new graph over the flat interval. In L5 restrict the inverse to $[bt,r]$, include r as the final knot even off the power grid, and handle the singleton separately. In L6 use $j=\min(\lfloor bv\rfloor,b-1)$, $u=bv-j$, including $v=1$. Supply the nonempty and complete subtype instances. In L7 extend F constantly. On ℝ prove
```math
 [0,1)\cap T_b^{-1}[1-u,1)=\bigsqcup_{0\le k<b}\mathrm{seg}(b,k,u).
```
At $u=1$ the unrestricted left preimage would be all of ℝ. The existing `seg_subset_preimage` at 186 only goes one way. Prove both measures supported on $[0,1)$, then use all `Ici` tails via `MeasureTheory.Measure.ext_of_Ici`, or work on the subtype. The proposed `Ico s 1` family alone cannot separate points above 1. L8–L9b still require the constructed measure and real inversion. The existential at 421–422 correctly identifies the missing upper implication.

I checked the pinned mathlib source on Hail at `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Relevant declarations include `StrictMonoOn.orderIso` (image subtype), `ContractingWith.fixedPoint`, `StieltjesFunction.measure_Ico` (left limits, hence continuity matters), `MeasureTheory.ext_of_generate_finite` (generation and equal total masses), and `MeasureTheory.Measure.ext_of_Ici`. This is a blueprint assessment only.

**Paper proof versus finite evidence.** D1 beyond the finite inequality, D2–D4, inversion and the G-form arguments rest on the mathematical proofs. Banach, Stieltjes measure construction and uniqueness on a generating π-system enter with the hypotheses checked above. The integer flows, grid extrema and finite tests give **Finite certificate** evidence. Passing from flows to an invariant law and from mesh bounds to interval bounds uses the deductions above. The floating LP, generation history, numerical refinement and orientation values remain exploratory. There is no certified LP dual. No new result is kernel-verified.

**Status check.** Nothing establishes the exact optimum, the second-order oscillation or constant for η, uniqueness, ergodicity, a binary analogue or the one-step Markov ceiling. These examples have higher order and positive excess. The one-step conjecture remains open. The statement that strictness is known only at isolated points can be updated by the referee argument above.

**Additional referee observation on attainment (§5.7), separate from the submitted evidence.** For positive prescribed p, mere existence of a minimizer also follows by compactness. Take an optimizing sequence and a diagonal limit of all digit-cylinder probabilities. Consistency gives a stationary law on the full symbolic shift, with the same parity. Its supremum of grid discrepancies is at most the limiting infimum because each grid uses finitely many cylinders. For geometric measures arbitrary half-open endpoints are recovered by approximating both from below, including at atoms. By stationarity the eventually-all-top sequences have only the mass $q$ of the constant top sequence. Code modulo 1, sending that exceptional sequence to 0. At every interior grid endpoint the forward prefix error increases by q. Before the move these errors have limit $-q$ approaching 1 from below, so including the new endpoint errors 0 cannot enlarge the old oscillation. The resulting invariant probability has parity $p+2q$. If $q>0$, mixing with Lebesgue measure in proportion $p/(p+2q)$ for the coded law strictly lowers the discrepancy since the original infimum is at least $p/b>0$. This is impossible. Thus $q=0$ and a minimizer exists. This argument gives neither its value nor its structure.

## Replay, implementation and scope

Branch `research/phase-65-classical-repetitions`, HEAD `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. Both targets were untracked. SHA-256 fingerprints identify the reviewed versions. The raw bytes, sizes and modification times were unchanged across both replays.

| Input | Bytes | LF / CR | SHA-256 |
|---|---:|---:|---|
| `notes/phase65/w1-w-sharp-parity-opus.md` | 48,967 | 478 / 0 | `6f317227acc946bafcf2b28e08cf28274bc683227cc0ed370cf4d57d687ed5a8` |
| `scripts/phase65_w1_w_sharp_parity_opus.py` | 61,182 | 1263 / 0 | `7d17fcf39ec83365c41e1b1c426b50663e7be6adfff067935da067d1b2734d52` |

Windows 11 AMD64, 16 logical processors, CPython 3.13.13. Direct concurrent subprocesses from the repository root, raw binary pipes captured in memory. Both completed. No seed, data files, external dependencies, or output truncation. No separate manifest or log written under the one-file restriction.

```sh
python -I -B scripts/phase65_w1_w_sharp_parity_opus.py
python -I -B -O scripts/phase65_w1_w_sharp_parity_opus.py
```

| Run | Seconds | Exit | stderr bytes | stdout bytes | LF / CR |
|---|---:|---:|---:|---:|---:|
| Ordinary | 28.782 | 0 | 0 | 12,789 | 118 / 0 |
| Optimized | 28.712 | 0 | 0 | 12,789 | 118 / 0 |

Direct byte comparison returned true. Both raw stdout SHA-256 values were `8bcd253ba773be6b4cde70b52a5fa0c3759ec44a32906b30c267a3e5070de020`. No CRLF normalization was used. I did not independently rerun the note's separate Linux receipt.

An independent `ast.parse` and `ast.walk` on the source bytes counted **12,448 nodes**, 0 float literals, 0 complex literals, 0 float/complex constructors by name or attribute, 0 `ast.Div` and 0 `ast.Assert`. I also inspected the imports, call targets, rational division helper and exponent ranges. All executed exponents are nonnegative. The explicit failure path remains active under optimization.

Both runs ended with `ALL CHECKS PASSED` and **433,131** checks in 11 families. S0–S7 respectively gave 16,967 / 69,115 / 696 / 22,221 / 227,077 / 9,222 / 162 / 2,398 checks. C, W and TYPE gave 5,156 / 80,046 / 71. These counts include repeated checks within a single instance.

* **S1–S2.** Reproduced 285 cases, 2,660 A-knots and 16,471 vertex visits. E3 explicitly tests the weaker $u-bd\le A,O\le u$. S2 uses the stronger comparisons. Both mesh methods suffice on the piecewise-affine cells because all slope changes of $f(u/b)$ are among the scaled knots, and a linear minimum occurs at a vertex. S2 had 63 pairs, 2,391 strip visits, 1,250 arrangement points and 5,189 probes. These are different point selectors sharing `Construction.windows`. The probes perturb u knots and include admissible horizontal cuts without systematically perturbing z around each cut. There are nine base-six pairs **including** $6^{-10}$. None of the open-range trials exceeds $b^{-2}$. The three endpoint cases use strips and arrangements.
* **S3–S4.** S3 includes preimages of branch knots in composing each piecewise-linear iterate. Union grids suffice for the cone and norm checks. The tail test uses old knots plus four probes and compares to the **previous** iterate. Only the fixed point is shown invariant. S4 scans the entire specified grid for discrepancy, but uses stride `max(1,N // 4096)` for comparison with iterates, hence stride 4 on the depth-seven base-four grids.
* **S5–S7.** The saturation sweep covers 480 triples. The piece identity covers 750 samples including shared endpoints. The 21 paired inversions check both exact substitutions. Integer-power logarithm brackets test crude envelopes and do not by themselves verify the sharp constants. S6 and S7 were independently checked as above.

**Disposition.** The finite assertions in their stated computational ranges are reproducible. The material correction concerns what S7 proves relative to the constructed measure. The first-order law and improved universal lower bound survive.
