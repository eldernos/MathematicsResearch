# Critical squarefree carry: one-sided dual certificates, sharpness countermodels and a multi-scale arc bound

Phase 39 Wave I, Track A independent (`W1-A-Sonnet`). Baseline `62524d8`. Repaired against the cross-provider referee report [r1-sonnet-tracks-sol.md](reviews/r1-sonnet-tracks-sol.md) (findings `A-C1`–`A-m2`).

Let $E^*(2)=\sum_{n\ge1}2^{\omega(n)-n}$ and write $A_j=\#\{n:n-\omega(n)=j\}$ for the raw count, $c_j$ for the carry into column $j$ and $d_j\in\{0,1\}$ for the completed digit, so that $A_j+c_j=d_j+2c_{j-1}$ with integers $c_j\ge0$. In every cluster law the raw mean is $1$, hence $f_1=1-\kappa$ with $\kappa=\mathbb E c_j$ ([Phase 37 §2](../phase37/w1-ordinary-squarefree-sol.md), [Phase 38 §4.3](../phase38/w3-lambert-exploitation-sol.md)). Simple binary normality is the statement $\kappa=1/2$. Put $S_w=\sum_{i=1}^w2^{-i}A_{j+i}$ and $T=\sum_{i\ge1}2^{-i}A_{j+i}$.

**Scope and labels.** Items are labelled `Paper proof` (elementary deduction, exhaustively spot-checked by the script where finite), `Finite certificate` (exact integer or rational computation in [phase39_squarefree_closure_sonnet.py](../../scripts/phase39_squarefree_closure_sonnet.py)), `Conditional` and `Open`. Nothing here is `Kernel-verified`, no benchmark status changes, and no statement about $E^*(2)$ itself is proved from a model law. The Poisson reference law below is a **heuristic reference, not a theorem about $E^*(2)$**. **Cross-model review is not independent human peer review**, and the referee-report repairs below do not authorise a benchmark-status change.

**Cluster-law convention.** The raw sequence of $E^*(2)$ is not itself a stationary process. Every statement about $\kappa$ below is a statement about a *cluster law* $\mu$ (a stationary limit of empirical window laws of the actual sequence), and conclusions about the actual prefix frequencies are stated **uniformly over cluster laws**: $f_1^+=\sup_\mu(1-\kappa_\mu)=1-\inf_\mu\kappa_\mu$. A bound that holds for one unspecified cluster law gives only the digit mean of that cluster.

## 0. Summary of results

1. **One-sided structure (Paper proof).** For every $w$, $\kappa\ge\mathbb E\lfloor S_w\rfloor$ under the recurrence alone, with no recovery term, no upper-bound input and no carry/seam hypothesis. The tail formula $\kappa=\sum_{t\ge1}\mathbb P(T\ge t)$ and the first-passage formulas need $\mathbb P(T\in\mathbb Z)=0$ (or the canonical carry $c=\lfloor T\rfloor$ with $T=t$ treated separately). A lower bound on $\kappa$ above $1/2$ needs only lower bounds for the probabilities of cylinders with $S_w\ge1$. Its exact LP dual, on the stated relaxation, is the unit-weight vector $y=\lfloor S_w\rfloor$ (§2).
2. **The Poisson reference law predicts the direction.** For i.i.d. Poisson(1) arrivals $\kappa\ge0.514005169$ (rational lower bound), i.e. $f_1<0.485994831$, simple nonnormality with excess zeros. The crossing $\mathbb E\lfloor S_w\rfloor>1/2$ first holds at width $w=5$ for the *exact* Poisson product: $\mathbb E\lfloor S_4\rfloor<0.491984$ (upper certificate) and $\mathbb E\lfloor S_5\rfloor\ge0.503903898$ (lower certificate); the margin at $w=5$ is at least $0.003903898$ (§3).
3. **Quantified sufficient observable.** If the width-$w$ window law is within total variation $\eta$ of the exact Poisson product, then $\kappa>1/2$ provided $L_w^{(m)}-m\eta>1/2$ for the cap $m$. Certified instances: $\eta\le0.00127$ at width 5 (cap $m=3$, margin $>0.00001308$) and $\eta\le0.0049$ at width 8 (cap $m=2$, margin $>0.00007494$). The earlier tolerance $0.0013$ is **not** certified, since $\eta^*(5)=0.001274363\ldots<0.0013$ (§3).
4. **The floor-free relaxation is weak** (Finite certificate). The width-1 relaxation with the full single-column Poisson-like marginal gives $\kappa\in[0.29,1]$; at width 2 the stationary LP minimum equals the truncation bound exactly, so stationarity adds nothing beyond $\mathbb E\lfloor S_w\rfloor$ there (§4).
5. **Exact recovery identity.** $c_j-c_j^{[W]}=\lceil(c_{j+W}-D_W)_+/2^W\rceil$, where $D_W$ is the completed $W$-bit word. This gives zero-carry coalescence, a void-reset lemma and a raw-mass inequality for carry-busy runs, hence a conditional $O(1/W)$ busy-period tail driven by one variance observable, and an $O(W^{-1/2})$ recovery mean by Cauchy–Schwarz (§5).
6. **Countermodels** (Finite certificate). Exact rational mixtures of periodic processes with $\kappa=1/2$, reported separately for class-binned laws and for the unbinned Poisson product (certified TV enclosures), and CLT-compatible mixtures of i.i.d. mean-1 variance-1 laws with $\kappa=1/2$ at single-column TV at most $0.067583$ from Poisson (§6).
7. **Multi-scale arcs** (Paper proof + Finite certificate). From the same Phase 38 input ($\delta=0.028744339$ at $H=2^{31}$) the repaired §3.6/§4.2 argument covers *every* arc length and *every* dyadic scale and gives $D^+(E^*(2);2)\le1-4.562\times10^{-10}$, a factor $>35$ over $13\times10^{-12}$. Within the input class, the best certifiable gap lies in $[4.5626,4.9642]\times10^{-10}$ (§7).

## 1. Exact identities

**Lemma 1.1 (Paper proof).** With $V_W=\sum_{i=1}^W2^{W-i}A_{j+i}$, $X=c_{j+W}$ and $D_W=\sum_{i=1}^W2^{W-i}d_{j+i}\in[0,2^W)$,

~~~math
V_W+X=D_W+2^Wc_j,\qquad c_j=\left\lfloor\frac{V_W+X}{2^W}\right\rfloor,\qquad
c_j^{[W]}=\left\lfloor\frac{V_W}{2^W}\right\rfloor,\qquad
c_j-c_j^{[W]}=\left\lceil\frac{(X-D_W)_+}{2^W}\right\rceil .
~~~

*Proof.* The first identity is the recurrence summed with weights; the second is the nested floor $c_{i-1}=\lfloor(A_i+c_i)/2\rfloor$. Write $V_W=2^Wq+r$ with $0\le r<2^W$. Then $k=c_j-q$ is an integer with $2^Wk=r+X-D_W$, so $(X-D_W)/2^W\le k<(X-D_W)/2^W+1$ and $k\ge0$. $\square$

The script checks these identities on 7140 configurations (all $W\le4$, entries $\le3$, $X\le20$).

**Corollary 1.2 (Paper proof).** (a) If $c_{j+i}=0$ for some $i\le W$, then $c_j=c_j^{[W]}$. (b) A void $A_{j+i}=0$ with $c_{j+i}\le1$ forces $c_{j+i-1}=0$. (c) The error $\mathrm{err}=c_j-c_j^{[W]}$ is a nonnegative **integer that can exceed 1**; it is positive exactly when $D_W<c_{j+W}$, but its size is controlled by the ceiling: directly, $\mathrm{err}\le\mathbf 1[D_W<X]+X2^{-W}$, so $\mathbb E\,\mathrm{err}\le\mathbb P(D_W<c_{j+W})+\kappa2^{-W}$. (d) For $1\le m\le W$, directly from the ceiling,
$$\mathrm{err}\ \le\ \mathbf 1[D_W<2^{W-m}]+X/2^{W-m}.$$
(If $D_W\ge2^{W-m}$ and $\mathrm{err}\ge1$ then $t=X/2^{W-m}>1$ and $\mathrm{err}\le\lceil X/2^W\rceil=\lceil t2^{-m}\rceil\le t$.) Hence $\mathbb E\,\mathrm{err}\le q_0(m)+\kappa2^{m-W}$, with $q_0(m)$ the frequency of $0^m$, which is the Phase 38 bound without the additive $\kappa2^{-W}$ of (c).

The script checks (d) on 26,292 configurations ($1\le m\le W$).

**Lemma 1.3 (busy runs; Paper proof).** Put $Y_i=A_i-1-\mathbf 1[A_i=0]$. If $c_j,\dots,c_{j+W-1}\ge1$ then

~~~math
\sum_{i=1}^{W-1}Y_{j+i}+A_{j+W}+c_{j+W}\ \ge\ 2 .
~~~

*Proof.* For $W=1$ this is $A_{j+1}+c_{j+1}=d_{j+1}+2c_j\ge2$. For $W\ge2$, summing the recurrence over $W$ columns gives $S_W^{\rm raw}=\sum d+2c_j+\sum_{i=1}^{W-1}c_{j+i}-c_{j+W}$. A void in column $j+i$ with $c_{j+i-1}\ge1$ forces $c_{j+i}\ge2$, so $\sum_{i<W}c_{j+i}\ge(W-1)+\#\{\text{voids}\}$; also $c_j\ge1$. $\square$ (6,201 busy configurations checked for $W\ge2$, plus 81 for $W=1$.)

Stationarity gives $\mathbb E Y=-\mathbb P(A=0)$ exactly, so a busy window of length $W$ is a deviation of order $W$ of a window sum of one local statistic.

## 2. The one-sided structure and the unit-weight dual

**Proposition 2.1 (Paper proof).** *(i) One-sided bound, recurrence alone.* For every stationary mean-one law satisfying the carry recurrence with integers $c\ge0$, and every $w\ge1$,
$$\kappa=\mathbb E\Big\lfloor\tfrac{V_w+c_{j+w}}{2^w}\Big\rfloor\ \ge\ \mathbb E\lfloor S_w\rfloor=\mathbb E c_j^{[w]},$$
because $c_{j+w}\ge0$. No carry/seam hypothesis enters.

*(ii) Tail and first-passage formulas, under $\mathbb P(T\in\mathbb Z)=0$.* Then $c_j=\lfloor T\rfloor$ almost surely, hence $\kappa=\sum_{t\ge1}\mathbb P(T\ge t)$ and, with $\tau_t=\inf\{i:S_i\ge t\}$ for each positive integer $t$, $\mathbb P(T\ge t)=\sum_i\mathbb P(\tau_t=i)$; in particular $\mathbb P(c_j\ge1)=\sum_i\mathbb P(\tau_1=i)$. *Proof.* $T$ has mean 1, so is finite a.s., and $S_w\uparrow T$. By stationarity $c_{j+w}$ has a fixed law, so $2^{-w}c_{j+w}\to0$ in probability, and $c_j=\lfloor S_w+2^{-w}c_{j+w}\rfloor$ for every $w$. Since $S_w+2^{-w}c_{j+w}\to T$ in probability and the floor is continuous at the non-integer $T$, $c_j=\lfloor T\rfloor$ a.s. Finally $\lfloor T\rfloor=\sum_{t\ge1}\mathbf 1[T\ge t]$, and $T\ge t$ with $T\ne t$ holds iff some $S_i\ge t$. $\square$

*(iii) Necessity of the hypothesis.* The recurrence does not force these formulas. For $A\equiv1$ both $c\equiv0$ (with $d\equiv1$) and $c\equiv1$ (with $d\equiv0$) satisfy $A_j+c_j=d_j+2c_{j-1}$ and are stationary with mean-one raw counts; here $T=1\in\mathbb Z$, $\lfloor T\rfloor=1\ne\mathbb E c_j$ for $c\equiv0$, and $S_n=1-2^{-n}<1$ for every $n$, so first passage never occurs although $c\equiv1$ is allowed. With the *canonical carry* $c_j:=\lfloor T_j\rfloor$ (which solves the recurrence for every raw sequence, since $\lfloor(A+T)/2\rfloor=\lfloor(A+\lfloor T\rfloor)/2\rfloor$) the tail formula holds without the hypothesis, while the first-passage formula becomes $\mathbb P(T\ge t)=\sum_i\mathbb P(\tau_t=i)+\mathbb P(T=t,\ S_i<t\ \forall i)$, the last term being the $T=t$ boundary case.

*(iv) Prefix conclusion, uniformly over cluster laws.* If every cluster law $\mu$ of the raw sequence satisfies $\mathbb E_\mu\lfloor S_w\rfloor\ge L$ (equivalently $\inf_\mu\mathbb E_\mu\lfloor S_w\rfloor\ge L$), then $f_1^+\le1-L$. Equivalently, one may impose a lower prefix bound on the relevant window probabilities directly. A bound for a single unspecified cluster law gives only the corresponding cluster digit mean.

The script checks (i) by the nested-floor identity and $c_j\ge\lfloor V_w/2^w\rfloor$ on 7140 configurations, the canonical carry recurrence on 1540 rational pairs, and, on 96 periodic cases with $T\notin\mathbb Z$, that $\tau_t<\infty\iff\lfloor T\rfloor\ge t$; it exhibits the seam word $(1)$ where $T=1$, $S_n<1$ for all $n$.

**Proposition 2.2 (Finite certificate, exact LP).** Fix cylinder lower bounds $\ell_{\rm cyl}\ge0$ on the width-$w$ window law $\mu$ with $\sum\ell\le1$, and assume at least one zero-cost cylinder ($F=0$) is available. The LP $\min\sum_{\rm cyl}F(\rm cyl)\mu(\rm cyl)$, $F=\lfloor S_w\rfloor$, subject to $\mu\ge\ell$ and $\sum\mu=1$ attains its optimum $\sum F\ell$ at $\mu=\ell+(1-\sum\ell)\,\delta_{\rm zero\text{-}cost}$ (leftover mass on a zero-cost cylinder), with dual solution $y_{\rm cyl}=F(\rm cyl)$ and normalisation multiplier $0$. The script solves the width-3 instance exactly (203 verified checks: primal feasibility with the explicit leftover assignment, dual feasibility, equal objectives).

So, **within this relaxation** (cylinder lower bounds only), the sharp functional is $\mathbb E\lfloor S_w\rfloor$ and only **lower** bounds on the probabilities of cylinders with $S_w\ge1$ enter. This is *not* a claim that $\mathbb E\lfloor S_w\rfloor$ is the weakest observable among all observables: additional constraints (stationarity, other statistics) can imply stronger bounds, as the width-1 floor-free relaxation of §4 already illustrates. In particular forcing $\kappa>1/2$ from these cylinder bounds needs no recovery estimate $\varepsilon_W$ and no zero-run tail. A strict upper separation $\kappa<1/2$ does need recovery (Corollary 1.2), but the reference law below says that side is not where the truth lies.

## 3. The Poisson reference law (model; Finite certificate for the arithmetic)

Reference pmf: $q_a^{\rm lo}=\lfloor10^9e^{-1}/a!\rfloor/10^9$, $a\le11$, with $e^{-1}$ bounded below by an odd partial sum; $q_a^{\rm hi}$ is the corresponding ceiling with an even partial sum, so $q^{\rm lo}_a\le q_a\le q^{\rm hi}_a$ and $q^{\rm hi}_a-q^{\rm lo}_a\le3\cdot10^{-9}$. Under products of $q^{\rm lo}$ (each cylinder probability is rounded down, a sub-probability measure of mass $m=\sum q^{\rm lo}_a$ per column) every number below is a rigorous lower bound for the exact Poisson product. All decimals are printed with directed rounding (lower bounds rounded down, upper bounds rounded up) and the assertions use the exact rationals.

| $w$ | $L_w=\mathbb E\lfloor S_w\rfloor\ge$ | $U_w\le$ | $L_w-1/2\ge$ | $\mathbb P(F\ge1)\ge$ | $\mathbb P(F\ge2)\ge$ | $\mathbb P(F\ge3)\ge$ |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 0.465978411 | 0.465978461 | −0.034021589 | 0.414093 | 0.049387 | 0.002434 |
| 4 | 0.491983693 | 0.491983753 | −0.008016307 | 0.434745 | 0.054380 | 0.002781 |
| **5** | **0.503903898** | 0.503903965 | **+0.003903898** | 0.444180 | 0.056697 | 0.002945 |
| 6 | 0.509371650 | 0.509371724 | +0.009371650 | 0.448503 | 0.057763 | 0.003020 |
| 8 | 0.513031218 | 0.513031305 | +0.013031218 | 0.451396 | 0.058478 | 0.003071 |
| 16 | 0.514005169 | 0.514005304 | +0.014005169 | | | |

Here $F=\lfloor S_w\rfloor$.

**Upper certificate for the true Poisson product (A-M1).** Let $m=\sum_aq_a^{\rm lo}$ and $u=\sum_aaq_a^{\rm lo}$. The missing product measure $R=P-P^{\rm lo}$ has $\mathbb E_R\lfloor S_w\rfloor\le\mathbb E_RS_w=(1-2^{-w})(1-um^{w-1})$, since $\lfloor S_w\rfloor\le S_w$. Hence $\mathbb E\lfloor S_w\rfloor\le U_w:=L_w+(1-2^{-w})(1-um^{w-1})$, and the script verifies $U_4<0.491984$. Since $\lfloor S_w\rfloor$ is nondecreasing in $w$, widths $1$–$3$ are covered by monotonicity. So the first crossing at $w=5$ is certified on **both** sides for the exact Poisson product: $\mathbb E\lfloor S_4\rfloor<0.491984<1/2<0.503903898\le\mathbb E\lfloor S_5\rfloor$. The assertion that the width-4 tolerance is $0$ now rests on this upper bound, not merely on the lower PMF. The headline $f_1\approx0.486$ is an approximation: the rigorous statement is $\kappa_{\rm Poisson}\ge0.514005169$, so $f_1<0.485994831$.

**Direct convolution and first-passage layers (A-M4).** The script computes $\mathbb P(S_w\ge t)$ independently of the carry chain by weighted-sum convolution $V_w=2V_{w-1}+A_w$ (for $w\le8$, $t\le24$), and matches the carry-chain survival exactly. With $\tau_t=\inf\{i:S_i\ge t\}$ and a sub-probability measure of mass $m$ per column, $\mathbb P(\tau_t=i)=\mathbb P(S_i\ge t)-m\,\mathbb P(S_{i-1}\ge t)$ (the width-$i$ survival mass minus $m$ times the width-$(i-1)$ survival mass), $\mathbb P(S_w\ge t)=\sum_{i\le w}m^{w-i}\mathbb P(\tau_t=i)$, and
$$\mathbb E\lfloor S_w\rfloor=\sum_{t\ge1}\sum_{i\le w}m^{w-i}\,\mathbb P(\tau_t=i),$$
all verified exactly for $w\le8$. The $t=1$ first-passage masses for $i=1,\dots,8$ are $0.264241,\ 0.104194,\ 0.045657,\ 0.020652,\ 0.009434,\ 0.004323,\ 0.001982,\ 0.000909$ (rounded down; masses of the sub-probability measure, hence lower bounds). Note that $\sum_{i\le w}\mathbb P(\tau_1=i)=\mathbb P(S_w\ge1)$ alone does **not** determine $\mathbb E\lfloor S_w\rfloor$; every layer $\tau_t$ is needed.

**Total-variation tolerance (A-C2).** If the width-$w$ window law $\mu$ is within total variation $\eta$ of the **exact** Poisson product $P$, then $\mathbb E_\mu\lfloor S_w\rfloor\ge\mathbb E_\mu\min(F,m)\ge L_w^{(m)}-m\eta$ for every cap $m$, where $L_w^{(m)}=\mathbb E_{P^{\rm lo}}\min(F,m)\le\mathbb E_P\min(F,m)$. Hence $\kappa_\mu>1/2$ as soon as $\eta<\eta^*(w)=\max_m(L_w^{(m)}-1/2)/m$ (strict inequality at the exact threshold, where the bound equals $1/2$). The conclusion is $f_1^+\le1-(L_w^{(m)}-m\eta)<1/2$, using the *perturbed* mass $L_w^{(m)}-m\eta$ and not the unperturbed $L_w$. Values (rounded down): $\eta^*(5)=0.001274363$ (cap $m=3$), $\eta^*(6)=0.003133845$, $\eta^*(7)=0.004370205$, $\eta^*(8)=0.004937471$ (cap $m=2$), $\eta^*(10)=0.005317176$, $\eta^*(12)=0.005397113$; $\eta^*(4)=0$.

**Certified instances.** Width 5, $\eta\le0.00127$, cap $m=3$: $L_5^{(3)}-3\eta-1/2>0.00001308$. Width 8, $\eta\le0.0049$, cap $m=2$: $L_8^{(2)}-2\eta-1/2>0.00007494$. Both are asserted exactly in the script. The old display "$0.0013$ on five columns" is **withdrawn**: $0.0013>\eta^*(5)=0.001274363\ldots$ (also asserted).

**Reading for the arithmetic (Conditional).** The reference law is the expected local law of the point process $n-\omega(n)$ at unit scale, but the repository has only window-scale (width $W\to\infty$) comparisons; the exact one-column collisions and neighbouring voids are not controlled ([Phase 37 §5](../phase37/w1-ordinary-squarefree-sol.md)). If, for every cluster law (equivalently, as a prefix limsup total-variation hypothesis), a unit-scale comparison holds to total variation $0.00127$ on five consecutive columns (or $0.0049$ on eight), then $E^*(2)$ is simply nonnormal with $f_1^+\le1-(L_w^{(m)}-m\eta)<1/2$. This is only a conditional route; it is not proved here.

## 4. The floor-free relaxation (Finite certificate)

On finite-support laws ($A,c\le4$) with the stationary relaxation of [CarryClosure.lean](../../NormalityChecker/CarryClosure.lean) at window width $w$, and the product law $(36,37,19,7,1)\%$ on $\{0,..,4\}$ (mean exactly 1):

| width | LP range of $\kappa$ | truncation bound $L_w$ |
|---:|---|---:|
| 1 | $[0.29,\,1]$ | 0.28 |
| 2 | $[0.4044,\,0.7196]$ | 0.4044 |

All four LPs are solved by an exact simplex with verified dual optimality. The width-1 relaxation (the existing `closure` mode) is vacuous from above even with the full marginal, and the width-2 minimum equals $\mathbb E\lfloor S_2\rfloor$. A Farkas certificate (verified) shows $P(A=4)=1$ is incompatible with $P(c\ge1)=0$. Since $P(A\ge2)\le1/2$ whenever $\mathbb EA=1$, the elementary stationary bound $\kappa\ge P(c\ge1)\ge P(A\ge2)$ never exceeds $1/2$: **no single-column occupancy observable forces $\kappa>1/2$ by this route.**

## 5. Conditional busy-period tail

**Conditional.** Assume (i) $\mathbb P(A=0)\ge p_*$ and (ii) $\mathrm{Var}(\sum_{i\le m}Y_i)\le Vm$ for all $m$ ($p_*=0.367879\le e^{-1}$, $V=2.1$ for the Poisson reference; neither is proved for $E^*(2)$). For the Poisson reference $\mathrm{Var}(Y)=1+3p-p^2$ with $p=e^{-1}$; an outward even-partial-sum enclosure gives $\mathrm{Var}(Y)<1.968304<2.1$ (script, replacing the earlier unrelated sanity assertion). By Lemma 1.3, Markov on $A_W+X$ (mean $1+\kappa\le2$) and Cantelli, for **every $G$ with $0<G<(W-1)p_*+2$** (so that the Cantelli deviation $a=(W-1)p_*+2-G$ is positive),

~~~math
\mathbb P(c_j,\dots,c_{j+W-1}\ge1)\ \le\ \frac2G+\frac{(W-1)V}{(W-1)V+((W-1)p_*+2-G)^2}.
~~~

The best bounds over a finite grid of $G$ (best *grid* bounds, rounded up) are $0.417588$ at $W=100$, $0.050344$ at $10^3$, $0.004920$ at $10^4$, $0.000501$ at $10^5$, $0.000053$ at $10^6$. The $O(1/W)$ rate applies to the busy *probability*. For the recovery mean, by Corollary 1.2(a), $\varepsilon_W\le\mathbb E[c_j;\text{busy}_W]$; the hypotheses give $\mathbb EA^2<\infty$ (from $\mathrm{Var}(Y)\le V$), and $c\le T$ with $\mathbb ET^2\le\mathbb EA^2$ (Cauchy–Schwarz on the weights $2^{-i}$), so Cauchy–Schwarz again gives $\varepsilon_W\le(\mathbb ET^2)^{1/2}\mathbb P(\text{busy}_W)^{1/2}=O(W^{-1/2})$ directly. The Phase 38 recovery result ([§4.3](../phase38/w3-lambert-exploitation-sol.md)) already supplies a stronger recovery rate for the arithmetic object, so this variance route is a different, weaker sufficient observable rather than a new one for $E^*(2)$. The missing observable is a pair-correlation variance bound for the single local statistic $Y=A-1-\mathbf1[A=0]$, not window-scale cylinders.

## 6. Countermodels: what cannot decide $\kappa=1/2$

A genuine countermodel is a stationary law with $\mathbb EA=1$, $c_j=\lfloor T\rfloor$ and no integer value of $T$ along any rotation (the seam). Mixtures keep all constraints linear.

**Periodic mixtures (Finite certificate, exact rational weights).** Each component is a primitive periodic word of period $\le7$ with entries $\le4$ and mean exactly $1$, taken with uniform random phase; $\kappa$, $f_1$ and the window laws are computed exactly (the script confirms $f_1=1-\kappa$ digit by digit). Mixtures with $\kappa=1/2$ and $f_1=1/2$ exactly. **Two different reference statements are reported separately**, because distance to a binned class product does not bound distance to the unbinned Poisson law (the missing Poisson mass on arrivals $\ge5$ alone contributes to the latter):

- *Binned*: total variation of the width-$j$ window law, binned into the classes $\{0,1,2,3,4^+\}$, to the rational five-class product (these claims concern class-based statistics only);
- *Unbinned*: a certified **upper enclosure** of the total variation to the exact Poisson$(1)^{\otimes j}$ on $\mathbb N^j$, using the outward pmf enclosures of §3, $\max(|\mu-P^{\rm lo}|,|\mu-P^{\rm hi}|)$ on each cell, plus half the missing tail mass.

| $K$ | words | binned width 1 | width 2 | width 3 | width 4 | unbinned $\le$ width 1 | width 2 | width 3 | width 4 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 0.001086 | | | | 0.004748 | | | |
| 2 | 20 | 0.001293 | 0.001653 | | | 0.004955 | 0.008838 | | |
| 3 | 56 | 0.005659 | 0.011909 | 0.017334 | | 0.007464 | 0.016174 | 0.026750 | |
| 4 | 121 | 0.009736 | 0.025715 | 0.076449 | 0.116907 | 0.013397 | 0.031295 | 0.082428 | 0.126143 |

These are **witnesses** and sufficient regimes, reported separately by width and reference law: width-1 and width-2 laws within about $0.005$ and $0.009$ of the Poisson product (unbinned), and width-3 within $0.027$, do not decide $\kappa=1/2$. The library is finite, so the values are upper bounds for the adversarial distance and the true undecidability thresholds may be smaller. They are **not** a bracket for the five- and eight-column tolerances of §3, which concern different widths; at width 4 the Poisson product itself fails the test ($U_4<1/2$).

**Caveat.** Periodic components have bounded raw fluctuations and violate the Gaussian window-count statement of Phase 37, so these mixtures show the limit of **local-law-only** arguments, not a threat to $E^*(2)$.

**CLT-compatible i.i.d. mixtures (Finite certificate).** Components $q_a,q_b$ i.i.d. on $\{0,..,7\}$ with mean $1$ and variance $1$ exactly (so $S_W$ is Gaussian with variance $W$, matching Phase 37): $\kappa_a=0.499251781<1/2<\kappa_b=0.501983918$. The mixture with weight $0.726141642$ on $q_a$ has $\kappa=1/2$ exactly and single-column total variation **at most $0.067583$** to the exact Poisson(1) pmf (outward enclosures on $\{0,\dots,7\}$ plus half the missing tail mass beyond 7; the earlier computation omitted that tail and used a rounded vector of total mass $1-11\cdot10^{-6}$).

*These i.i.d. chains model the genuine floor carries (Paper proof).* Each arrival law has positive masses at $0$ and $1$. Extract an i.i.d. fair $\{0,1\}$ subpopulation from the positive masses at $0$ and $1$: conditional on the infinitely many selected positions and on the other arrivals, the selected fair bits give a nonatomic binary series, so $T$ has no atom at an integer and the seam has zero mass; hence $c_j=\lfloor T\rfloor$ is the genuine carry. The carry transition chain on $\{0,\dots,7\}$ has a unique stationary law: repeated zero arrivals reach state $0$ from every bounded carry (checked) and $P_{00}\ge q_0>0$ makes it aperiodic. A two-point mixture is a witness for a *class of mixtures* only; **no optimiser or threshold is inferred for a single i.i.d. law**, and the earlier statement that the i.i.d. boundary "lies at distance $\approx0.0676$" is withdrawn.

**Sharpness summary.** Decided by window laws near Poisson (Conditional on a unit-scale comparison): widths $\ge5$ at total variation $\le0.00127$ (width 5) or $\le0.0049$ (width 8), with the supremum tolerances $\eta^*(w)$ saturating near $0.0054$. Not decided (witnesses): single-column marginals (even with variance and CLT, at TV $\le0.067583$ within a mixture class), width-2 laws at $0.009$ (unbinned), width-3 laws at $0.027$ (unbinned). Open: widths 3 and 4 at smaller total variation, and whether the truncation bound is sharp at width 4.

## 7. Multi-scale short arcs (A5)

Phase 38 [§4.1–4.2](../phase38/w3-lambert-exploitation-sol.md) proves that the lower density of cuts whose completed length-$H$ word ($H=2^{31}$) is nonconstant is at least $\delta=0.028744339$ and converts it to $D^+(E^*(2);2)\le1-\delta/H\approx1-13\times10^{-12}$. The conversion uses one arc scale. Write $\delta_s$ for the lower density of $n$ for which the digit window $d_{n+1},\dots,d_{n+s}$ is nonconstant. Clearly $s\mapsto\delta_s$ is nondecreasing, so $\delta_s\ge\delta_H\ge\delta$ for all $s\ge H$.

**Theorem 7.1 (Paper proof + Finite certificate).** Put $\theta=\delta/(H-1)$ and $g(s)=(s-1)\theta+2^{-s-2}$. For an arc $I$ of length $\ell$ write $\mathrm{exc}(I)=\limsup_N N^{-1}\#\{n<N:2^nx\in I\}-\ell$. Then
$$D^+(E^*(2);2)\ \le\ 1-\min\Big(\tfrac18,\ \tfrac12,\ \delta,\ \min_{2\le s\le H}g(s)\Big)\ =\ 1-g(34)\ \le\ 1-4.562\times10^{-10},$$
where $g(34)=4.56261\ldots\times10^{-10}$, a factor $>35$ over $13\times10^{-12}$. The proof covers every arc length $\ell>0$ and every dyadic scale.

*Proof.* Orbit points $x_n=\{2^nx\}$ ($x$ irrational, so no orbit point is dyadic). Let $I$ be an arc of length $\ell$.

1. *Long arcs, $\ell>1/8$.* Trivially $\mathrm{exc}(I)\le1-\ell<7/8$, so the gap is $>1/8$. (This replaces the earlier step for $\ell\ge1/4$ and covers $1/8<\ell<1/4$, where the scale choice below would give $s=1$.)
2. *Short arcs, $0<\ell\le1/8$: scale.* Put $s=\lfloor\log_2(1/(2\ell))\rfloor$. Then $s\ge2$ and $2^{-s-2}<\ell\le2^{-s-1}$ (checked on 313 rational $\ell$), so $2\ell\le2^{-s}$.
3. *Consecutive hits (circle distance).* If $x_n,x_{n+1}\in I$ then, with $x=x_n$ and $2x\equiv x_{n+1}$, the circle distance $\mathrm{dist}(x,2x)=\mathrm{dist}(x,0)=\|x\|$ is at most $\ell$. Every point of $I$ is within $\ell$ of $x$, so by the triangle inequality $I\subset[-2\ell,2\ell]\pmod 1$, the radius-$2\ell$ neighbourhood of the seam. (Checked exhaustively for all arc lengths on $\mathbb Z/255$ and $\mathbb Z/100$.) Consequently:
   - (a) *Off the seam.* If $I\not\subset[-2\ell,2\ell]$ there are no consecutive hits, so hits $\le N/2+1$ and $\mathrm{exc}(I)\le1/2-\ell$: gap $\ge1/2$.
   - (b) *Near the seam.* Otherwise $I\subset[-2^{-s},2^{-s}]$. An orbit point lies in $[-2^{-s},2^{-s}]$ iff its next $s$ digits are all $0$ or all $1$ (no dyadic endpoints are ever hit). Hence hits among $n<N$ are at most the number of constant $s$-windows, so $\mathrm{exc}(I)\le1-\delta_s-\ell<1-\delta_s-2^{-s-2}$.
4. *Run budget, $2\le s\le H$.* Let $\tau_k$ be the transition positions ($d_k\ne d_{k+1}$) and $m_k=k-k^-$ the length of the maximal constant run ending at $k$ ($k^-$ the previous transition, or $0$). Each start $n$ is assigned to its next transition $k(n)=\min\{k\ge n+1\}$; the starts with $k(n)=k$ are $n\in[k^-,k-1]$, of which exactly $\min(m_k,r-1)$ have a nonconstant length-$r$ window. So for the count $C_r(N)=\#\{n<N:\text{window of length }r\text{ nonconstant}\}$ and $S_r(N)=\sum_{k\le N}\min(m_k,r-1)$,
   $$S_r(N)\ \le\ C_r(N)\ \le\ S_r(N)+(r-1)$$
   (the last term bounds the starts whose next transition lies beyond $N$): a **uniform $O(H)$ endpoint loss**, with finitely many scales $s\le H$. For $2\le s\le H$ and every $m\ge1$, $\min(m,s-1)(H-1)\ge(s-1)\min(m,H-1)$, so $S_s(N)\ge\frac{s-1}{H-1}S_H(N)\ge\frac{s-1}{H-1}(C_H(N)-(H-1))$, whence $C_s(N)\ge\frac{s-1}{H-1}C_H(N)-(s-1)$ and, dividing by $N$ and taking $\liminf$, $\delta_s\ge(s-1)\delta_H/(H-1)\ge(s-1)\theta$. No individual run density is assumed to exist. **This ratio is false for $s>H$** (e.g. $m=1$: $1\cdot(H-1)\ge(s-1)\cdot1$ fails), and it is used only for $s\le H$ (checked: 126,976 exact finite-prefix checks over all digit words of length $N+H-1$, $H\le6$, $N\le7$, and the failure at $s>H$, $m=1$).
5. *Large scales, $s>H$.* Monotonicity gives $\delta_s\ge\delta_H\ge\delta$, so by 3(b) the gap is $\ge\delta+2^{-s-2}>\delta$, far above the minimum below.
6. *Minimum over scales.* $g(s+1)-g(s)=\theta-2^{-s-3}$ is increasing in $s$, negative for $s\le33$ and positive for $s\ge34$ (exact check at $\theta=\delta/(2^{31}-1)$), so $g$ is convex and $\min_{s\ge2}g(s)=g(34)$. Cases 1, 3(a), 3(b) with $2\le s\le H$, and step 5 give gaps $\ge1/8$, $\ge1/2$, $\ge g(34)$, $\ge\delta$ respectively, and $g(34)$ is the minimum. The complement of an arc is an arc, which converts the excess bound into the corresponding deficit bound. $\square$

The gain over Phase 38 is the factor $s-1\approx34$: every transition forces $s-1$ nonconstant $s$-windows, not one.

**Proposition 7.2 (sharpness within the input class, Finite certificate).** The adversary bounds the best *universal gap* over objects satisfying the single density input "$\delta_H\ge\delta$ for all $H\ge2^{31}$". The periodic digit word $0^L1^L$ with $L=\lfloor(H-1)/\delta\rfloor=74709794057$ satisfies it and has, on the symmetric arc $[-2^{-s},2^{-s})$ for $2\le s\le L+1$ (or with the constant-word mass $1-(s-1)/L$ capped below at $0$ beyond), excess $1-(s-1)/L-2^{1-s}$. Its best gap is $4.96417\times10^{-10}$ (rounded up, at $s=37$). Hence no argument from this input alone certifies a gap above $4.96417\times10^{-10}$, and the optimal bound lies in $[4.56261,4.96417]\times10^{-10}$, a relative width at most $0.0881$.

**What would help (Open).** A concave-hull argument gives $\delta_s\ge$ the chord through $(1,0)$ and any certified point $(H',\delta')$. A direct lower bound $t_0$ on the transition frequency ($\delta_2\ge t_0$) gives $\delta_s\ge\max(t_0,(s-1)\theta)$ for $2\le s\le H$, hence the gap $\min_{s}\big(\max(t_0,(s-1)\theta)+2^{-s-2}\big)$ over the eligible scales; this exceeds $t_0$ by a vanishing amount (for $t_0=10^{-9}$ the minimum exceeds $t_0$ by less than $2^{-70}$, exact check), so it is *not* a scale-independent term $2^{-s-2}$ for one fixed $s$. A certified $t_0>4.5626\times10^{-10}$ therefore improves the gap to essentially $t_0$ at all scales. A Phase 38 style event at a smaller scale $v<2^{30}$ would improve the result; the transport error $225$ of the width-$v$ comparison, not the strip width, limits $v$.

## 8. Handoff targets for Wave II (Sol)

1. **Decisive lower-side target.** Prove a unit-scale lower bound for $\mathbb E\lfloor S_w\rfloor>1/2$ at some $w\in[5,8]$, i.e. lower bounds on $\mathbb P(S_w\ge t)$ for every layer $t$ (equivalently on the first-passage masses $\mathbb P(\tau_t=i)$; the $t=1$ layer alone does not determine $\mathbb E\lfloor S_w\rfloor$). The reference values are $\mathbb P(c^{[5]}\ge1)\ge0.444180$, $\mathbb P(c^{[5]}\ge2)\ge0.056697$ and the margin is $0.0039$ at $w=5$, $0.0093$ at $w=6$, $0.0130$ at $w=8$ (rounded down). Bonferroni lower bounds for exact pile events ($A\ge2$ has reference mass $0.264241$) are the natural tool, since upper bounds are never needed within this relaxation (Proposition 2.2). Obstacle: the repository's fixed-order factorial-moment comparison controls the nominal column (displaced by $\omega_{>z}$ with mean $\approx\log(1/\beta)$), not true columns at unit scale. State the conclusion uniformly over cluster laws (Proposition 2.1(iv)).
2. **Reduced observable summary.** For $\kappa>1/2$: the functional $\mathbb E\lfloor S_w\rfloor$ at width $5$–$8$, with total-variation tolerance $0.00127$ (width 5, cap 3) to $0.0049$ (width 8, cap 2) around the exact Poisson product, applied uniformly over prefix cluster laws or via a prefix limsup TV hypothesis. For $\kappa<1/2$ (not predicted): additionally a pair-correlation variance bound for $Y=A-1-\mathbf1[A=0]$ and a lower bound on $\mathbb P(A=0)$ (§5), or the zero-run tail $q_0(m)$ via $\varepsilon_W\le\mathbb P(D_W<c_{j+W})+\kappa2^{-W}$, with the Phase 38 recovery rate the stronger route.
3. **Observables that cannot decide (witnesses):** single-column marginals plus mean, variance and CLT; width-2 laws at $0.009$ and width-3 at $0.027$ in unbinned total variation (§6).
4. **Discrepancy.** Replace the Phase 38 conversion by Theorem 7.1 (gap $\ge4.562\times10^{-10}$, all arc lengths and scales); a lower transition frequency $t_0\gg5\times10^{-10}$ or a smaller-scale nonconstant event is the only remaining lever (Proposition 7.2).
5. **Direction caution.** Both countermodel families and the Poisson heuristic say the $\kappa=1/2$ boundary is not a protected point of the stationary constraints; only fine arithmetic structure, not the stationary closure, can decide it.

## 9. Status and reproduction

`python -B scripts/phase39_squarefree_closure_sonnet.py` exits 0 in about 5 seconds on the local Windows host (Python 3.13.13; no Hail replay was run, since the script is standard library only). It audits its own AST for floats and stray division, self-tests the exact simplex with optimal and Farkas certificates, checks Lemmas 1.1–1.3 and the corollary estimates exhaustively (56,066 configurations in its §2, plus 3,266 carry/seam checks), reproduces the ladder (lower and upper enclosures), the corrected tolerances, relaxation, mixture (binned and unbinned) and discrepancy numbers above, and verifies the arc, scale-choice and run lemmas (over 2.7 million exact checks in its §6). The arc and run checks are finite (circle grids and finite prefixes) and corroborate the lemmas; the theorem rests on the proofs above. No observed finite orbit frequency enters a theorem. Cross-model review is not independent human peer review.
