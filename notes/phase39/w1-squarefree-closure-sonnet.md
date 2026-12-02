# Critical squarefree carry: one-sided dual certificates, sharpness countermodels and a multi-scale arc bound

Phase 39 Wave I, Track A independent (`W1-A-Sonnet`). Baseline `62524d8`.

Let $E^*(2)=\sum_{n\ge1}2^{\omega(n)-n}$ and write $A_j=\#\{n:n-\omega(n)=j\}$ for the raw count, $c_j$ for the carry into column $j$ and $d_j\in\{0,1\}$ for the completed digit, so that $A_j+c_j=d_j+2c_{j-1}$. In every cluster law the raw mean is $1$, hence $f_1=1-\kappa$ with $\kappa=\mathbb E c_j$ ([Phase 37 §2](../phase37/w1-ordinary-squarefree-sol.md), [Phase 38 §4.3](../phase38/w3-lambert-exploitation-sol.md)). Simple binary normality is the statement $\kappa=1/2$. Put $S_w=\sum_{i=1}^w2^{-i}A_{j+i}$ and $T=\sum_{i\ge1}2^{-i}A_{j+i}$.

**Scope and labels.** Items are labelled `Paper proof` (elementary deduction, exhaustively spot-checked by the script where finite), `Finite certificate` (exact integer or rational computation in [phase39_squarefree_closure_sonnet.py](../../scripts/phase39_squarefree_closure_sonnet.py)), `Conditional` and `Open`. Nothing here is `Kernel-verified`, no benchmark status changes, and no statement about $E^*(2)$ itself is proved from a model law. The Poisson reference law below is a **heuristic reference, not a theorem about $E^*(2)$**. Cross-model review is not independent human peer review.

## 0. Summary of results

1. **One-sided structure (Paper proof).** For every $w$, $\kappa\ge\mathbb E\lfloor S_w\rfloor$, with no recovery term and no upper-bound input. A lower bound on $\kappa$ above $1/2$ therefore needs only lower bounds for the probabilities of cylinders with $S_w\ge1$. Its exact LP dual is the unit-weight vector $y=\lfloor S_w\rfloor$ (§2).
2. **The Poisson reference law predicts the direction.** For i.i.d. Poisson(1) arrivals $\kappa\ge0.514005169$ (rational lower bound), i.e. $f_1\approx0.486$, simple nonnormality with excess zeros. The bound $\mathbb E\lfloor S_w\rfloor>1/2$ first holds at width $w=5$ (margin $0.003903898$); widths $w\le4$ fall short (§3).
3. **Quantified sufficient observable.** If the joint law of $w$ consecutive raw counts lies within total variation $\eta^*(w)$ of the Poisson product, $\kappa>1/2$. Exact values: $\eta^*(5)\ge0.001274363$, $\eta^*(6)\ge0.003133846$, $\eta^*(8)\ge0.004937472$, saturating near $0.0054$ (§3).
4. **The floor-free relaxation is weak** (Finite certificate). The width-1 relaxation with the full single-column Poisson-like marginal gives $\kappa\in[0.29,1]$; at width 2 the stationary LP minimum equals the truncation bound exactly, so stationarity adds nothing beyond $\mathbb E\lfloor S_w\rfloor$ there (§4).
5. **Exact recovery identity.** $c_j-c_j^{[W]}=\lceil(c_{j+W}-D_W)_+/2^W\rceil$, where $D_W$ is the completed $W$-bit word. This gives zero-carry coalescence, a void-reset lemma and a raw-mass inequality for carry-busy runs, hence a conditional $O(1/W)$ busy-period tail driven by one variance observable (§5).
6. **Countermodels** (Finite certificate). Exact rational mixtures of periodic processes with $\kappa=1/2$ and window laws within total variation $0.0011$ (width 1), $0.0017$ (width 2) and $0.0173$ (width 3) of the Poisson-class product; and CLT-compatible mixtures of i.i.d. mean-1 variance-1 laws with $\kappa=1/2$ at single-column distance $0.0676$ from Poisson (§6).
7. **Multi-scale arcs** (Paper proof + Finite certificate). From the same Phase 38 input ($\delta=0.028744339$ at $H=2^{31}$) the repaired §3.6/§4.2 argument sharpens to $D^+(E^*(2);2)\le1-4.562\times10^{-10}$, a factor $35.1$ over $13\times10^{-12}$, and this is optimal for the input class within $8.8\%$ (§7).

## 1. Exact identities

**Lemma 1.1 (Paper proof).** With $V_W=\sum_{i=1}^W2^{W-i}A_{j+i}$, $X=c_{j+W}$ and $D_W=\sum_{i=1}^W2^{W-i}d_{j+i}\in[0,2^W)$,

~~~math
V_W+X=D_W+2^Wc_j,\qquad c_j^{[W]}=\lfloor V_W/2^W\rfloor,\qquad
c_j-c_j^{[W]}=\left\lceil\frac{(X-D_W)_+}{2^W}\right\rceil .
~~~

*Proof.* Write $V_W=2^Wq+r$ with $0\le r<2^W$. Then $k=c_j-q$ is an integer with $2^Wk=r+X-D_W$, so $(X-D_W)/2^W\le k<(X-D_W)/2^W+1$ and $k\ge0$. $\square$

The script checks the identity on 7140 configurations (all $W\le4$, entries $\le3$, $X\le20$).

**Corollary 1.2 (Paper proof).** (a) If $c_{j+i}=0$ for some $i\le W$, then $c_j=c_j^{[W]}$. (b) A void $A_{j+i}=0$ with $c_{j+i}\le1$ forces $c_{j+i-1}=0$. (c) $\mathbb E(c_j-c_j^{[W]})\le\mathbb P(D_W<c_{j+W})+\kappa2^{-W}$. So the recovery error is the probability that the completed $W$-word, read as an integer, is smaller than the incoming carry, and splitting at $2^{W-m}$ gives the Phase 38 bound $\kappa2^{m-W}+q_0(m)$ with $q_0(m)$ the frequency of $0^m$.

**Lemma 1.3 (busy runs; Paper proof).** Put $Y_i=A_i-1-\mathbf 1[A_i=0]$. If $c_j,\dots,c_{j+W-1}\ge1$ then

~~~math
\sum_{i=1}^{W-1}Y_{j+i}+A_{j+W}+c_{j+W}\ \ge\ 2 .
~~~

*Proof.* Summing the recurrence over $W$ columns gives $S_W^{\rm raw}=\sum d+2c_j+\sum_{i=1}^{W-1}c_{j+i}-c_{j+W}$. A void in column $j+i$ with $c_{j+i-1}\ge1$ forces $c_{j+i}\ge2$, so $\sum_{i<W}c_{j+i}\ge(W-1)+\#\{\text{voids}\}$; also $c_j\ge1$. $\square$ (6201 busy configurations checked.)

Stationarity gives $\mathbb E Y=-\mathbb P(A=0)$ exactly, so a busy window of length $W$ is a deviation of order $W$ of a window sum of one local statistic.

## 2. The one-sided structure and the unit-weight dual

**Proposition 2.1 (Paper proof).** For every stationary mean-one law with the carry recurrence and every $w\ge1$,
$\kappa=\mathbb E c_j=\mathbb E\lfloor(V_w+c_{j+w})/2^w\rfloor\ge\mathbb E\lfloor S_w\rfloor=\mathbb E c_j^{[w]}$, and $\kappa=\sum_{t\ge1}\mathbb P(T\ge t)$. Moreover $\mathbb P(c_j\ge1)=\sum_i\mathbb P(\tau=i)$ with $\tau$ the first $i$ for which $\sum_{k\le i}2^{-k}A_{j+k}\ge1$ (seam excluded). Hence if $f_1^+$ denotes the upper prefix digit-one frequency, $f_1^+\le1-\mathbb E\lfloor S_w\rfloor$ up to a vanishing boundary term.

**Proposition 2.2 (Finite certificate, exact LP).** Fix cylinder lower bounds $\ell_{\rm cyl}$ on the width-$w$ window law $\mu$. The LP $\min\sum_{\rm cyl}F(\rm cyl)\mu(\rm cyl)$, $F=\lfloor S_w\rfloor$, subject to $\mu\ge\ell$ and $\sum\mu=1$ has optimum $\sum F\ell$ and dual solution $y_{\rm cyl}=F(\rm cyl)$ with normalisation multiplier $0$. The script solves the width-3 instance exactly (199 verified checks: primal feasibility, dual feasibility, equal objectives).

So the weakest observable that can force $\kappa>1/2$ from windows is the single linear functional $\mathbb E\lfloor S_w\rfloor$, and only **lower** bounds on the probabilities of cylinders with $S_w\ge1$ enter. In particular forcing $\kappa>1/2$ needs no recovery estimate $\varepsilon_W$ and no zero-run tail. A strict upper separation $\kappa<1/2$ does need recovery (Corollary 1.2), but the reference law below says that side is not where the truth lies.

## 3. The Poisson reference law (model; Finite certificate for the arithmetic)

Reference pmf: $q_a^{\rm lo}=\lfloor10^9e^{-1}/a!\rfloor/10^9$, $a\le11$, with $e^{-1}$ bounded below by an odd partial sum. Under products of $q^{\rm lo}$ (each cylinder probability is rounded down, so every number is a rigorous lower bound for the exact Poisson product):

| $w$ | $\mathbb E\lfloor S_w\rfloor\ge$ | margin over $1/2$ | $\mathbb P(F\ge1)$ | $\mathbb P(F\ge2)$ | $\mathbb P(F\ge3)$ |
|---:|---:|---:|---:|---:|---:|
| 3 | 0.465978412 | −0.034021588 | 0.414093 | 0.049387 | 0.002434 |
| 4 | 0.491983694 | −0.008016306 | 0.434746 | 0.054380 | 0.002782 |
| **5** | **0.503903898** | **+0.003903898** | 0.444181 | 0.056697 | 0.002945 |
| 6 | 0.509371651 | +0.009371651 | 0.448504 | 0.057764 | 0.003021 |
| 8 | 0.513031218 | +0.013031218 | 0.451396 | 0.058479 | 0.003071 |
| 16 | 0.514005169 | +0.014005169 | | | |

Here $F=\lfloor S_w\rfloor$. First-passage masses $\mathbb P(\tau=i)$ for $i=1,\dots,8$ are $0.264241,\ 0.104194,\ 0.045658,\ 0.020653,\ 0.009435,\ 0.004323,\ 0.001983,\ 0.000910$.

**Total-variation tolerance.** If the width-$w$ window law is within total variation $\eta$ of the Poisson product, then $\mathbb E\min(F,m)\ge L^{(m)}_w-m\eta$, so $\eta<\eta^*(w)=\max_m(L_w^{(m)}-1/2)/m$ suffices. Exact (rounded down): $\eta^*(5)=0.001274363$, $\eta^*(6)=0.003133846$, $\eta^*(7)=0.004370206$, $\eta^*(8)=0.004937472$, $\eta^*(10)=0.005317176$, $\eta^*(12)=0.005397113$; $\eta^*(4)=0$ because $L_4<1/2$.

**Reading for the arithmetic (Conditional).** The reference law is the expected local law of the point process $n-\omega(n)$ at unit scale, but the repository has only window-scale (width $W\to\infty$) comparisons; the exact one-column collisions and neighbouring voids are not controlled ([Phase 37 §5](../phase37/w1-ordinary-squarefree-sol.md)). If a unit-scale comparison holds to total variation $0.0013$ on five consecutive columns (or $0.0049$ on eight), then $E^*(2)$ is simply nonnormal with $f_1^+\le1-L_w<1/2$. This is only a conditional route; it is not proved here.

## 4. The floor-free relaxation (Finite certificate)

On finite-support laws ($A,c\le4$) with the stationary relaxation of [CarryClosure.lean](../../NormalityChecker/CarryClosure.lean) at window width $w$, and the product law $(36,37,19,7,1)\%$ on $\{0,..,4\}$ (mean exactly 1):

| width | LP range of $\kappa$ | truncation bound $L_w$ |
|---:|---|---:|
| 1 | $[0.29,\,1]$ | 0.28 |
| 2 | $[0.4044,\,0.7196]$ | 0.4044 |

All four LPs are solved by an exact simplex with verified dual optimality. The width-1 relaxation (the existing `closure` mode) is vacuous from above even with the full marginal, and the width-2 minimum equals $\mathbb E\lfloor S_2\rfloor$. A Farkas certificate (verified) shows $P(A=4)=1$ is incompatible with $P(c\ge1)=0$. Since $P(A\ge2)\le1/2$ whenever $\mathbb EA=1$, the elementary stationary bound $\kappa\ge P(c\ge1)\ge P(A\ge2)$ never exceeds $1/2$: **no single-column occupancy observable forces $\kappa>1/2$ by this route.**

## 5. Conditional busy-period tail

**Conditional.** Assume (i) $\mathbb P(A=0)\ge p_*$ and (ii) $\mathrm{Var}(\sum_{i\le m}Y_i)\le Vm$ for all $m$ ($p_*=0.367879$, $V=2.1$ for the Poisson reference; neither is proved for $E^*(2)$). By Lemma 1.3, Markov on $A_W+X$ (mean $\le2$) and Cantelli,

~~~math
\mathbb P(c_j,\dots,c_{j+W-1}\ge1)\ \le\ \frac2G+\frac{(W-1)V}{(W-1)V+((W-1)p_*+2-G)^2}.
~~~

Optimised over $G$: $0.4176$ at $W=100$, $0.0503$ at $10^3$, $0.00492$ at $10^4$, $0.000501$ at $10^5$, $0.000053$ at $10^6$. By Corollary 1.2(a), $\varepsilon_W\le\mathbb E[c_j;\text{busy}_W]$. The missing observable is a pair-correlation variance bound for the single local statistic $Y=A-1-\mathbf1[A=0]$, not window-scale cylinders. This is the cheapest effective recovery route found; it decays only like $1/W$, so it serves the two-sided statement, not the one-sided one.

## 6. Countermodels: what cannot decide $\kappa=1/2$

A genuine countermodel is a stationary law with $\mathbb EA=1$, $c_j=\lfloor T\rfloor$ and no integer value of $T$ along any rotation (the seam). Mixtures keep all constraints linear.

**Periodic mixtures (Finite certificate, exact rational weights).** Each component is a primitive periodic word of period $\le7$ with entries $\le4$ and mean exactly $1$, taken with uniform random phase; $\kappa$, $f_1$ and the window laws are computed exactly (the script confirms $f_1=1-\kappa$ digit by digit). Mixtures with $\kappa=1/2$ and $f_1=1/2$ exactly, total variation of the width-$j$ window law to the Poisson-class product law ($j\le K$):

| $K$ | words | width 1 | width 2 | width 3 | width 4 |
|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 0.001086 | | | |
| 2 | 20 | 0.001293 | 0.001653 | | |
| 3 | 56 | 0.005659 | 0.011909 | 0.017334 | |
| 4 | 121 | 0.009736 | 0.025715 | 0.076449 | 0.116907 |

So width-1 and width-2 laws agreeing with the Poisson product to about $0.002$ in total variation, and width-3 to $0.017$, do not decide. These values are upper bounds for the adversarial distance (the library is finite), so the true undecidability thresholds may be smaller. They are, however, an exact bracket against the sufficient tolerances of §3 ($\eta^*(5)=0.00127$ at width 5; no tolerance at width 4).

**Caveat.** Periodic components have bounded raw fluctuations and violate the Gaussian window-count statement of Phase 37, so these mixtures show the limit of **local-law-only** arguments, not a threat to $E^*(2)$.

**CLT-compatible i.i.d. mixtures (Finite certificate).** Components $q_a,q_b$ i.i.d. on $\{0,..,7\}$ with mean $1$ and variance $1$ exactly (so $S_W$ is Gaussian with variance $W$, matching Phase 37): $\kappa_a=0.499251781<1/2<\kappa_b=0.501983918$. The mixture with weight $0.726141642$ on $q_a$ has $\kappa=1/2$ exactly and single-column total variation $0.0676$ to Poisson(1). So mean, variance, the CLT and a single-column marginal within about $0.07$ of Poisson do not decide; within the i.i.d. class the boundary lies at distance $\approx0.0676$ numerically, far above $\eta^*(5)$, because independence across columns is the strong extra input.

**Sharpness summary.** Decided by window laws near Poisson: widths $\ge5$ at total variation $\lesssim0.0013$–$0.0054$. Not decided: single-column marginals (even with variance and CLT), width-2 laws at $0.0017$, width-3 laws at $0.017$. Open: widths 3 and 4 at total variation below $0.017$ and $0.117$ respectively, and whether the truncation bound is sharp at width 4.

## 7. Multi-scale short arcs (A5)

Phase 38 [§4.1–4.2](../phase38/w3-lambert-exploitation-sol.md) proves that the lower density of cuts whose completed length-$H$ word ($H=2^{31}$) is nonconstant is at least $\delta=0.028744339$ and converts it to $D^+(E^*(2);2)\le1-\delta/H\approx1-13\times10^{-12}$. The conversion uses one arc scale. Write $\delta_s$ for the nonconstant-window density at length $s$.

**Theorem 7.1 (Paper proof + Finite certificate).** Put $\theta=\delta/(H-1)$. Then

~~~math
D^+(E^*(2);2)\ \le\ 1-\min_{s\ge2}\Big((s-1)\theta+2^{-s-2}\Big)\ \le\ 1-4.562\times10^{-10},
~~~

attained at $s=34$ (the gap is $4.5626107\times10^{-10}$), a factor $35.1$ over $13\times10^{-12}$.

*Proof.* Let $I$ be an arc of length $\ell<1/4$.
1. *Consecutive hits.* If $x,2x\bmod1\in I$ then $2x-a$ lies in $I$ for $a=\lfloor2x\rfloor$, so $|x-a|<\ell$: $x$ lies within $\ell$ of $0$, both points have the same leading digit, and $I\subset(-2\ell,2\ell)$ (checked exhaustively on all arcs of $\mathbb Z/255$ with $\ell<1/4$).
2. *Arcs away from $0$.* If $I\not\subset(-2\ell,2\ell)$, no two consecutive orbit points hit $I$, so hits $\le N/2+O(1)$ and the excess is at most $1/2-\ell$.
3. *Arcs near $0$.* Otherwise let $s=\lfloor\log_2(1/2\ell)\rfloor\ge2$. Then $I\subset[-2^{-s},2^{-s}]$, so the hit count is at most the number of constant $s$-windows of the digit sequence ($\{2^ix\}<2^{-s}$ iff the next $s$ digits are $0$, and similarly for $1$; dyadic endpoints are never hit since $x$ is irrational). The excess is $<1-\delta_s-2^{-s-2}$.
4. *Run budget.* With $\rho_m$ the density of maximal constant runs of length $m$, $\delta_s=\sum_m\min(m,s-1)\rho_m$ (verified on periodic words). Since $\min(m,s-1)/\min(m,H-1)\ge(s-1)/(H-1)$, $\delta_s\ge(s-1)\delta_H/(H-1)$, uniformly up to $O(H/N)$ prefix boundary terms.
5. Arcs of length $\ge1/4$ give a gap of at least $1/4$ (Phase 38). Minimising over $s$ gives the bound. $\square$

The gain over Phase 38 is the factor $s-1\approx34$: every transition forces $s-1$ nonconstant $s$-windows, not one.

**Proposition 7.2 (sharpness within the input class, Finite certificate).** Under the sole input "$\delta_H\ge\delta$ for all $H\ge2^{31}$", the periodic digit word $0^L1^L$ with $L=\lfloor(H-1)/\delta\rfloor=74709794057$ satisfies it and has, on the symmetric arc $[-2^{-s},2^{-s})$, excess $1-(s-1)/L-2^{1-s}$. Its best gap is $4.96416\times10^{-10}$ (at $s=37$). Hence no argument from this input alone certifies a gap above $4.96416\times10^{-10}$, and the optimal bound lies in $[4.56261,4.96416]\times10^{-10}$, a relative width $0.088$.

**What would help (Open).** A concave hull argument gives $\delta_s\ge$ the chord through $(1,0)$ and any certified point $(H',\delta')$. A direct lower bound $t_0$ on the transition frequency ($\delta_2$) beyond $5\times10^{-10}$ immediately improves the gap to $t_0+2^{-s-2}$ for the near-zero arcs, so a Phase 38 style event at a smaller scale $v<2^{30}$ would improve the result by roughly that scale ratio. The transport error $225$ of the width-$v$ comparison, not the strip width, limits $v$.

## 8. Handoff targets for Wave II (Sol)

1. **Decisive lower-side target.** Prove a unit-scale lower bound for $\mathbb E\lfloor S_w\rfloor>1/2$ at some $w\in[5,8]$, i.e. lower bounds on $\mathbb P(S_w\ge t)$ (equivalently on first-passage masses $\mathbb P(\tau=i)$). The reference values are $\mathbb P(c^{[5]}\ge1)\approx0.444181$, $\mathbb P(c^{[5]}\ge2)\approx0.056697$ and the margin is $0.0039$ at $w=5$, $0.0094$ at $w=6$, $0.0130$ at $w=8$. Bonferroni lower bounds for exact pile events (A$\ge2$ has reference mass $0.264241$) are the natural tool, since upper bounds are never needed (Proposition 2.2). Obstacle: the repository's fixed-order factorial-moment comparison controls the nominal column (displaced by $\omega_{>z}$ with mean $\approx\log(1/\beta)$), not true columns at unit scale.
2. **Reduced observable summary.** For $\kappa>1/2$: the functional $\mathbb E\lfloor S_w\rfloor$ at width $5$–$8$, tolerance $0.0013$–$0.0049$ in total variation. For $\kappa<1/2$ (not predicted): additionally a pair-correlation variance bound for $Y=A-1-\mathbf1[A=0]$ and a lower bound on $\mathbb P(A=0)$ (§5), or the zero-run tail $q_0(m)$ via $\varepsilon_W\le\mathbb P(D_W<c_{j+W})+\kappa2^{-W}$.
3. **Observables that cannot decide:** single-column marginals plus mean, variance and CLT; width-2 laws at $0.002$; width-3 at $0.017$ (§6).
4. **Discrepancy.** Replace the Phase 38 conversion by Theorem 7.1 (gap $\ge4.562\times10^{-10}$); a lower transition frequency $t_0\gg5\times10^{-10}$ or a smaller-scale nonconstant event is the only remaining lever (Proposition 7.2).
5. **Direction caution.** Both countermodel families and the Poisson heuristic say the $\kappa=1/2$ boundary is not a protected point of the stationary constraints; only fine arithmetic structure, not the stationary closure, can decide it.

## 9. Status and reproduction

`python -B scripts/phase39_squarefree_closure_sonnet.py` exits 0 in about 5 seconds on the local Windows host (Python 3.13.13; no Hail replay was run, since the script is standard library only). It audits its own AST for floats and stray division, self-tests the exact simplex with optimal and Farkas certificates, checks Lemmas 1.1–1.3 exhaustively (15,040 configurations), reproduces the ladder, tolerance, relaxation, mixture and discrepancy numbers above, and verifies the arc and run lemmas (341,814 exact checks in §6 of the script). No observed finite orbit frequency enters a theorem. Cross-model review is not independent human peer review.
