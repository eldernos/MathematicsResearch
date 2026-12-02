# Critical squarefree carry: exact one-sided dual, the dither barrier, a sharp recovery sandwich and the discrepancy ceiling

Phase 40 Wave I, Tracks A and D, independent `W1-A-Sonnet`. Base commit `9ca1247`. Replay: [phase40_critical_squarefree_sonnet.py](../../scripts/phase40_critical_squarefree_sonnet.py).

Throughout, $E^*(2)=\sum_{n\ge1}\mu(n)^2/(2^n-1)=\sum_{m\ge1}2^{\omega(m)-m}$ and $A_j=\#\{m\ge1: m-\omega(m)=j\}$, summed over **all** positive integers $m$ (so $m=1$ contributes to $j=1$ and the raw mean is $1$). With the completed digit $d_j\in\{0,1\}$ and carry $c_j\in\mathbb Z_{\ge0}$,

~~~math
A_j+c_j=d_j+2c_{j-1},\qquad T_j=\sum_{i\ge1}2^{-i}A_{j+i},\qquad V_w=\sum_{i=1}^{w}2^{w-i}A_{j+i},\qquad F_w=\Big\lfloor\frac{V_w}{2^w}\Big\rfloor .
~~~

Write $\kappa=\mathbb E c_j=1-f_1$ for a cluster law (a stationary limit of empirical window laws), $q_0(h)=\mathbb P(d_{j+1}=\dots=d_{j+h}=0)$ and $z_h=\mathbb P(d_{j+1}=\dots=d_{j+h}=0,\ c_{j+h}\ge1)$. **Class $\mathcal S$.** Stationary integer processes with $A,c\ge0$, the recurrence, $\mathbb EA=1$ and $\mathbb Ec<\infty$ (automatic for cluster laws, since $c_j\le T_j$). **Cross-model review is not independent human peer review.** No benchmark status changes, nothing here is `Kernel-verified`, and no Poisson-type law is treated as a theorem about $E^*(2)$: such laws appear only as named surrogates.

## 0. Structured header

**Exact mathematical target.** (T1) Optimal one-sided carry-dual observables on $(A_j,\dots,A_{j+w-1})$ and the exact LP optimum under arithmetic constraints, with the sharp answer to "can it exceed $1/2$". (T2) The smallest carry-recovery width $W$ and the exact trade-off between $W$, the raw upper-tail budget $\mathbb E(A-M)_+$ and the recovery error $\varepsilon_W=\mathbb E(c_j-c_j^{[W]})$. (T3) Whether stationary laws matching all proved arithmetic constraints can have $\kappa<1/2$, $=1/2$ or $>1/2$, and the weakest joint-law input that separates $\kappa$ from $1/2$. (T4) The ceiling of mixed-word/wrapping-arc discrepancy amplification and exact carry-shielded constructions for `11`, `101`, `1001`, `1 0^g 1`.

**Established inputs** (repository results, `Paper proof` + `Finite certificate` in their own notes; used here only as cited hypotheses, never re-derived).
- H1 [Phase 39 Lemma 1.1, Prop. 2.1](../phase39/w1-squarefree-closure-sonnet.md): recovery identity $c_j-c_j^{[W]}=\lceil (c_{j+W}-D_W)_+/2^W\rceil$, coalescence, $\kappa\ge\mathbb E F_w$; Lean: `FrontierEscape.carry_zero_coalescence` ([FrontierEscape.lean](../../NormalityChecker/FrontierEscape.lean)).
- H2 [Phase 39 critical §3.1](../phase39/w1-critical-squarefree-sol.md): $\underline{\mathbb P}(A=0)>0.0000465$, $\underline{\mathbb P}(A\ge2)>190/10^9$, $\overline{\mathbb E}(A-128)_+<0.0000223$.
- H3 [Phase 39 Lambert §2.1](../phase39/w3-lambert-exploitation-sol.md) and [critical §2.2](../phase39/w1-critical-squarefree-sol.md): mixed-word floors ($H=42620$: $0.043303009819$; $H=10120$: $0.004081947705$; $H=8620$: $0.001275165032$; $H=8080$: $0.000509922366$; $H=44080$: $0.0427$) and each transition direction $\ge0.000000508024705$.
- H4 (same note §2.2): combined constant-word upper frequency $\le0.534029485533$ at $H=1\,217\,576$.
- H5 (same note §2.2): $\varepsilon_W\le0.006497973595$ at $W=100\,611\,128=H+32$.

**Current decisive obstruction.** (i) For $\kappa$ versus $1/2$: no unit-scale joint-law input exists, and *every* proved quantitative constraint is satisfied by laws with $\kappa<1/2$, $\kappa=1/2$ and $\kappa>1/2$ (§4); the sharp LP optimum under the proved one-column constraint is only $[p_0/2,1]$ (§3.3). (ii) The width $W\approx10^8$ is not an artefact of the identity: $\varepsilon_W\ge z_W$, so any smaller $W$ needs a smaller-$h$ bound on the zero-run-with-positive-carry probability $z_h$ (§2). (iii) Discrepancy: the only certified lever is the slope $\theta=\delta_H/(H-1)\approx1.016\times10^{-6}$, and the resulting gap is within a factor $1.1060$ of the information ceiling of that input (§5). (iv) Multi-one words: no isolated two-singleton cylinder at a prescribed lag is available (§6).

**Proposed method.** Treat $\kappa$ through the *exact* stationary LP of the carry chain (best one-sided minorant $F_w$ plus a Markov-lift characterisation of the LP optimum), contrast it with the structural family of *dithered* laws $A=B+Y$ that realise $\kappa=1/2$ for arbitrary dependence of $Y$, sandwich the recovery error between two zero-run functions, and use exact concavity of nonconstant-window counts for arcs.

**Independent alternative.** The reflection/odd-Fourier formulation (Prop. 4.4): $\kappa-\tfrac12=\tfrac2\pi\sum_{k\text{ odd}}\mathbb E\sin(2\pi k\{T\})/k$, a statement about orbit sine moments of $2^jE^*(2)$ that does not pass through carries; and the direct two-source marked-pair route for `1 0^g 1` (§6).

**Weakest sufficient new theorems.**
1. $\kappa>1/2$: for some $w$, unit-scale lower bounds $\ell_{\rm cyl}$ on every cluster-law cylinder $\{A_{j+1..j+w}=\mathbf a\}$ with $\sum_{\mathbf a}F_w(\mathbf a)\ell_{\mathbf a}>1/2$. This is LP-optimal within the cylinder-lower-bound relaxation (Prop. 3.1) and necessarily excludes every dither-convolution law (Thm 4.1).
2. Smaller recovery width: $z_h^+\le\varepsilon/2$ for some $h\ll10^8$ (Thm 2.2).
3. Discrepancy: a certified $\delta_H\ge\theta(H-1)$ with $\theta\ge0.000006159$ for some $H$ gives $D^+(E^*(2);2)\le1-10^{-4}$ (§5).
4. Narrow `1 0^g 1`: a lower bound on $f(10^{g_1})$ for some $g_1>1$ together with an upper bound on $f(10^{g_2+1})$, or positive frequency of the two-singleton cylinder (§6).

**Evidence classification.** See §7: `Paper proof` (Lemmas 2.1, 2.3, Thms 2.2, 4.1, Props 3.1, 3.2, 4.4, 5.1, 6.1), `Finite certificate` (every printed number), `Conditional` (none used for a conclusion about $E^*(2)$), `External input` (none beyond H1–H5), `Open` (§7).

## 1. What is and is not claimed

Every statement about $\kappa$ is a statement about laws in $\mathcal S$ (cluster laws are in $\mathcal S$). Statements about iid, hidden-Markov, periodic or LP-extremal laws are statements about *those laws*; they are barriers (existence of consistent laws), not facts about $E^*(2)$. Items are labelled where they occur. The replay uses only `int` and `Fraction`, audits its own AST for floats, true division and unsafe calls, and ends by checking that every number in its SUMMARY block occurs verbatim in this note.

## 2. Exact identities and the recovery sandwich (Track A, T2)

**Lemma 2.1 (`Paper proof`; replayed on 5780 (window, terminal carry) configurations).** Let $X=c_{j+W}$, $D_W=\sum_{i=1}^{W}2^{W-i}d_{j+i}$ and $\mathrm{err}=c_j-c_j^{[W]}=\lceil (X-D_W)_+/2^W\rceil$ (H1). Then
(a) $\mathrm{err}\ge\mathbf 1[D_W=0,\,X\ge1]$;
(b) $\mathrm{err}>0$ forces $c_{j+i}\ge1$ for all $0\le i\le W$ (a zero carry coalesces, H1);
(c) for every $0\le m\le W$,
~~~math
\mathrm{err}\ \le\ \mathbf 1\big[d_{j+1}=\dots=d_{j+W-m}=0,\ c_{j+W-m}\ge1\big]+\mathbf 1[X>2^m]+X\,2^{-W}.
~~~
*Proof.* (a) $D_W=0<X$ makes the numerator $X\ge1$. (b) is the contrapositive of coalescence. (c) If $X\le2^m$ then $X-D_W\le2^m\le2^W$, so $\mathrm{err}\le1$, and $\mathrm{err}=1$ needs $D_W<X\le2^m$, i.e. the top $W-m$ digits vanish, and by (b) $c_{j+W-m}\ge1$. If $X>2^m$ then $\mathrm{err}\le\lceil X2^{-W}\rceil<1+X2^{-W}$. $\square$

**Lemma 2.3 (convex domination; `Paper proof`).** For $\varphi$ convex and nondecreasing, $\mathbb E\varphi(c_j)\le\mathbb E\varphi(A_j)$ (when finite). In particular
~~~math
\mathbb P(c>M)\ \le\ \mathbb E(c-M)_+\ \le\ \mathbb E(A-M)_+ .
~~~
*Proof.* From $V_W+X=D_W+2^Wc_j$ we get $c_j\le\sum_{i\le W}2^{-i}A_{j+i}+2^{-W}c_{j+W}$ and the weights sum to $1$. Jensen gives $\varphi(c_j)\le\sum_i2^{-i}\varphi(A_{j+i})+2^{-W}\varphi(c_{j+W})$; take expectations, use stationarity, and cancel $(1-2^{-W})$. $\square$ (Replayed: $(c-M)_+$ and $c^2$ on all 5780 configurations, and $\mathbb E(c-M)_+\le\mathbb E(A-M)_+$ on four iid laws for $M\le7$.) This turns the "upper carry-tail budget" of Phase 39 into the raw budget directly.

**Theorem 2.2 (sandwich; `Paper proof`).** For $\mathcal S$ and every $0\le m\le W$,
~~~math
z_W\ \le\ \varepsilon_W\ \le\ z_{W-m}+\mathbb E(A-2^m)_+ +\kappa\,2^{-W},\qquad \varepsilon_W=\kappa-\mathbb E F_W .
~~~
*Proof.* $\varepsilon_W=\mathbb E\,\mathrm{err}$, and $\mathbb Ec_j^{[W]}=\mathbb EF_W$ because $c_j^{[W]}=F_W$. Take expectations in Lemma 2.1(a),(c) and use $\mathbb P(X>2^m)\le\mathbb E(A-2^m)_+$ (Lemma 2.3). $\square$

So the one-sided dual gap *is* the recovery error, and the recovery error is pinned between two zero-run functions $z_W$ and $z_{W-m}$ up to the raw tail. Consequences:

- **No width reduction from the identity.** The upper side loses only $m$ columns, the lower side shows nothing better is possible: $W_\varepsilon\ge\min\{h:z_h\le\varepsilon\}$. Any $W\ll10^8$ is equivalent to a bound $z_h^+\le\varepsilon$ at $h\ll10^8$; the identity cannot supply it.
- **Arithmetic budget (`Finite certificate` on H2, H5).** With $m=7$, $\mathbb E(A-128)_+<0.0000223$, and $z_H\le q_0(H)\le\overline{\mathbb P}_{\rm const}(H)\le0.006497973595$ (H5 bounds the Phase 39 right side, which contains this term), $\varepsilon_{H+7}\le0.006520274$. Thus $W$ falls from $100\,611\,128$ to $100\,611\,103$ (that is, $W = 100611103$, saving 25 columns), at the price of $0.0000223$ in $\varepsilon$ (the Phase 39 value is $0.006497974$). This is the exact trade-off; it is not a dramatic reduction.
- **Model laws (`Finite certificate`; surrogates, not theorems about $E^*(2)$).** For iid laws $\varepsilon_W=\kappa-\mathbb EF_W$ is exact. At $W=12$: the dither pmf $(3/8,3/8,1/8,1/8)$ has $z_{12}=0.000106812\le\varepsilon_{12}=0.000122070\le0.000549316$; the Poisson-like pmf $(36,37,19,7,1)\%$ has $0.000045217\le0.000050240\le0.000334010$; a Phase 39 variance-one law has $0.000093092\le0.000106465\le0.000893395$. The sandwich is verified for all $W\le12$, all $m\le W$ on eight iid laws, and $z_{12}/\varepsilon_{12}\ge0.87$ in these rows. For the dither pmf $\varepsilon_W=2^{-(W+1)}$ exactly ($W\le14$ checked). In these model laws $\varepsilon_W$ halves per column, so heuristically $W$ of order $20$ suffices there; the distance between that and the proof ($\sim10^8$) is the unproved zero-run tail of the real object (a heuristic comparison, not a theorem).
- **Shield lemma (`Paper proof`, replayed for $B\le4$, $X\le40$).** If $A_{j+h+1}=\dots=A_{j+h+B}=0$ then $c_{j+h}=\lfloor c_{j+h+B}/2^B\rfloor$; the failure probability of a $B$-column raw-zero shield is at most $\mathbb E(A-(2^B-1))_+$ by Lemma 2.3 (for $B=8$: $<0.0000223$ by H2).

## 3. The one-sided dual and the exact stationary LP (Track A, T1)

**Proposition 3.1 (best minorant, multi-block; `Paper proof`).** Let $\Phi:\mathbb N^w\to\mathbb R$ satisfy $c_j\ge\Phi(A_{j+1},\dots,A_{j+w})$ in every admissible configuration. Then $\Phi\le F_w$ (take $X=0$, where $c_j=F_w$). $F_w$ is itself admissible and nondecreasing in $w$ (replayed). Hence every nonnegative piecewise-linear, polynomial or multi-block one-sided observable $\Psi=\sum_b\lambda_b\Phi_b(\text{window at }j+s_b)$ with $\lambda_b\ge0$, $\sum\lambda_b\le1$ and each $\Phi_b$ admissible satisfies $\mathbb E\Psi\le\max_b\mathbb EF_{w_b}\le\mathbb EF_{w_{\max}}\le\kappa$ (stationarity moves every shifted window to position $j$). In particular the Phase 39 unit-weight dual $y=F_w$ is the unique pointwise-maximal feasible dual of the cylinder-lower-bound relaxation, and widening or averaging windows never beats a single wider window.

Observables that are valid only in expectation must use stationarity. Their exact optimum is a linear program.

**Proposition 3.2 (the stationary LP is exact on bounded support; `Paper proof`, replayed for $w\le3$).** Let $\rho_w$ be a law on $\{0,\dots,M\}^w$ and let $\mathcal S_M(\rho_w)$ be the laws in $\mathcal S$ with $A\le M$ and width-$w$ marginal $\rho_w$. Let $\mathrm{LP}$ be the Phase 39 relaxation: laws $\nu$ of $(A_{j+1..j+w},c_{j+w})$ with marginal $\rho_w$ and with the law of $(a_1..a_{w-1},\lfloor(a_w+c)/2\rfloor)$ equal to the law of $(a_2..a_w,c)$, objective $\mathbb E\lfloor (V_w+c)/2^w\rfloor$. Then $\inf_{\mathcal S_M(\rho_w)}\kappa=\mathrm{LP}_{\min}$ and $\sup=\mathrm{LP}_{\max}$, both attained by an explicit stationary backward Markov chain of order $w$.
*Proof.* Carries are $\le M$ a.s. ($\mathbb P(c>M+k)\le\mathbb P(c>M+2k)$ by $c'>M+k\Rightarrow c>M+2k$, so these are equal and tend to $0$). Hence the window-and-carry law of any element of $\mathcal S_M(\rho_w)$ is LP-feasible. Conversely, for LP-feasible $\nu$ with overlap marginal $\mu$, the kernel $s\to s'=(a_0,a_1..a_{w-1},c')$ with probability $\nu(s')/\mu(a_1..a_{w-1},c')$ leaves $\nu$ invariant (the pushforward equals the shifted marginal), so the stationary chain has window marginal $\rho_w$, satisfies the recurrence by construction, and has mean carry equal to the LP value. $\square$ The replay solves both LPs exactly with primal/dual certificates and verifies $\nu K=\nu$ and the marginal of every extremal law.

**Exact ladders (`Finite certificate`, exact rationals).** $\rho_w=q^{\otimes w}$, support $\{0,..,3\}$.

| pmf $q$ | $w$ | $\inf\kappa$ | $\sup\kappa$ |
|---|---:|---:|---:|
| $(3/8,3/8,1/8,1/8)$ | 1 | 0.250000000 | 1.000000000 |
| | 2 | 0.375000000 | 0.734375000 |
| | 3 | 0.437500000 | 0.607421875 |
| $(9/25,9/25,1/5,2/25)$ | 1 | 0.280000000 | 1.000000000 |
| | 2 | 0.403200000 | 0.713600000 |
| | 3 | 0.460096000 | 0.597184000 |

For $w\ge2$ in both rows $\inf\kappa=\mathbb EF_w$ exactly: **stationarity adds nothing beyond the unit-weight dual**, and the infimum is attained by an explicit non-iid extremal law (stationary Markov of order $w$). For the first pmf $\inf\kappa=\tfrac12-2^{-(w+1)}$ while the iid law has $\kappa=\tfrac12$: finite-width product knowledge approaches $1/2$ only at rate $2^{-w}$. The Phase 39 surrogate $(36,37,19,7,1)\%$ at $w=2$ gives $[0.4044,0.7196]$ (reproduced), and its iid value is $\kappa=0.511189540$ with the truncation ladder $\mathbb EF_w$, $w=1,..,10$:
$0.280000000,\ 0.404400000,\ 0.461632000,\ 0.488162160,\ 0.500485689,\ 0.506213512,\ 0.508876200,\ 0.510114065,\ 0.510689549,\ 0.510957093$,
so the first crossing of $1/2$ is at $w=5$ (for the pmf $(9/25,9/25,1/5,2/25)$, with iid $\kappa=0.509933775$, at $w=6$). Whether $\inf\kappa=\mathbb EF_4$ at $w=4$ for these larger supports is `Open` here (the exact LP is not replayed).

**Theorem 3.3 (sharp LP under the proved one-column constraint; `Paper proof` + `Finite certificate`).** For every law in $\mathcal S$, $\kappa\ge\tfrac12\mathbb P(A=0)$. *Proof.* $\kappa=\mathbb E\lfloor(A_j+c_j)/2\rfloor\ge\mathbb E\lfloor A/2\rfloor\ge\tfrac12\mathbb E(A-1)_+=\tfrac12\mathbb P(A=0)$, using $\lfloor a/2\rfloor\ge(a-1)_+/2$ and $\mathbb EA=1$. Equality: the periodic word $(0,0,3,1^{L-3})$ with uniform phase has unique (genuine) carries, one carry of size 1 per period, so $\kappa=1/L$ and $\mathbb P(A=0)=2/L$ (period 43010: $\kappa=0.000023250$, $\mathbb P(A=0)=0.000046501$). The exact LP over $\{$recurrence, $\mathbb EA=1$, $\mathbb P(A=0)\ge p_0\}$ (cap 3, exact simplex with certificates, $p_0=0.0000465$) has minimum $p_0/2=0.000023250$ and maximum $1$. $\square$ Thus the **exact sharp LP optimum under the proved single-column constraints is $[0.000023250,\,1]$**: the proved arithmetic constraints are infinitely far from deciding $1/2$.

## 4. Dither theorem, the barrier, and reflection (Track A, T1 and T3)

**Theorem 4.1 (dither; `Paper proof`).** Let $(Y_j)$ be *any* stationary process in $\mathbb N$ with $\mathbb EY=\tfrac12$ and let $(B_j)$ be iid fair bits independent of $Y$. Then $A_j=B_j+Y_j$ is stationary with $\mathbb EA=1$, its window laws are exactly $\mathrm{Bern}(\tfrac12)^{\otimes w}$ convolved with the window laws of $Y$, and the carries $c_j=\lfloor T_j\rfloor$ are genuine, the digits $(d_j)$ are iid fair, and $\kappa=1/2$.
*Proof.* $T_j=U_j+T^Y_j$ with $U_j=\sum2^{-i}B_{j+i}$ uniform on $[0,1)$ and independent of the a.s. finite $T^Y_j$. For independent $t$, $\{U+t\}$ is uniform, so $\{T_j\}$ is uniform, $T_j\notin\mathbb Z$ a.s., $c_j=\lfloor T_j\rfloor$ and $d_{j+1}d_{j+2}\dots$ is the binary expansion of $\{T_j\}$. $\square$

Replayed exactly: the pmf $(3/8,3/8,1/8,1/8)$ (support $\{0..3\}$, variance 1, $=\mathrm{Bern}(\tfrac12)*(0\ \text{w.p.}\ \tfrac34,\ 2\ \text{w.p.}\ \tfrac14)$) and a full-support variance-one dither pmf on $\{0..7\}$ have $\kappa=1/2$ and all 62 binary words of length $\le5$ exactly uniform; and a two-state hidden-Markov $Y$ with correlated columns (Cov(A_j,A_{j+1}) = 1/32) has $\kappa=1/2$ and uniform words of length $\le4$. Non-dithered controls give $\kappa\ne1/2$.

**Corollary 4.2 (moment-only barrier; `Paper proof` + `Finite certificate`).** If a dither-convolution law satisfies a family $\mathcal C$ of linear (moment, marginal, pairwise, triple, cylinder) constraints, then no dual or LP built from $\mathcal C$ can prove $\kappa>1/2$ or $\kappa<1/2$, because $\mathcal S$-laws with $\kappa=1/2$ are feasible; if laws with $\kappa<1/2$ and $\kappa>1/2$ are also feasible the optimum is not even one-sided. The replay checks, exactly, the whole inventory of proved stationary-law constraints against four variance-one iid laws: raw mean $1$; Gaussian window variance one; $\mathbb P(A=0)\ge0.0000465$; $\mathbb P(A\ge2)\ge190/10^9$; $\mathbb E(A-128)_+\le0.0000223$; carry-cap budgets ($c\le7$); $\kappa\in[484/10^9,1-484/10^9]$; the mixed-word floor at $H=44080$ (via $\mathbb P(\text{constant word})\le2\rho^H$, $\rho=\max(\mathbb P(A\text{ even}),\mathbb P(A\text{ odd}))$); no-hole, no-pile and 80-void windows; positivity of the cylinders $(0,0),(1,0),(0,1)$ with terminal carry $0$.

| law (iid, mean 1, variance 1, full support) | $\kappa$ | vs $1/2$ |
|---|---:|:--:|
| $0.9\cdot$core $(1/8,6/7,\,1/56\text{ at }8)+0.1\,q_b$ (one iid pmf) | 0.311420280 | $<$ |
| Phase 39 variance-one law $q_a$ | 0.499251781 | $<$ |
| full-support dither law (Thm 4.1) | exactly 0.500000000 | $=$ |
| Phase 39 variance-one law $q_b$ | 0.501983918 | $>$ |

(The unmixed core law, support $\{0,1,8\}$, has $\kappa=0.229589050$.) Mixing $q_a$ with weight $0.726141642$ and $q_b$ gives $\kappa=1/2$ exactly, as in Phase 39. So at the level of every constraint proved so far, the question is undecided in **both** directions; $\kappa=1/2$ is moreover the *normal* point (iid fair digits), not a delicate coincidence.

**Proposition 4.4 (reflection / odd-Fourier identity; `Paper proof`, first line replayed).** Assume $\mathbb P(T\in\mathbb Z)=0$ and put $Z=T-1$, $x=\{T\}$. Then
~~~math
\kappa-\tfrac12=\tfrac12\big(\mathbb E\{-Z\}-\mathbb E\{Z\}\big)=\frac2\pi\sum_{k\ \rm odd}\frac{\mathbb E\sin(2\pi kx)}{k}.
~~~
The first equality holds because $\kappa=1-\mathbb E\{Z\}$ and $\{-Z\}=1-\{Z\}$ (verified exactly on 141 periodic laws with non-integer $T$, period $\le5$, entries $\le3$). For the second, $\{z\}=\tfrac12-\sum_{k\ge1}\sin(2\pi kz)/(\pi k)$ with uniformly bounded partial sums (dominated convergence), and the law of $x$ is doubling-invariant, so $\mathbb E\sin(2\pi\cdot2m\,x)=\mathbb E\sin(2\pi mx)$ and the even indices collapse to a factor $2$. Hence $\kappa=1/2$ iff the weighted odd sine moments cancel, e.g. if $x\overset d=1-x$ (reflection symmetry); for iid columns a symmetric law forces $A\in\{0,1,2\}$ (since $A\ge0$ gives $Z\ge-1$, and the all-maximal configuration must then satisfy $A_{\max}-1\le1$), which is why Poisson-type right-skewed windows are *not* symmetric and sit above $1/2$.

## 5. Discrepancy and the multi-scale arc ceiling (Track D, T4)

**Proposition 5.1 (exact concavity; `Paper proof`, replayed on 8188 binary words).** For a finite binary word let $C_s$ be the number of nonconstant windows of length $s$. Then $C_s=(n-s+1)-\sum_{\rm runs}(m-s+1)_+$ is **concave** in $s$ with $C_1=0$, hence for $1\le s\le H$
~~~math
C_s\,(H-1)\ \ge\ (s-1)\,C_H\qquad\text{exactly, with no endpoint loss.}
~~~
So the lower density $\delta_s$ is concave and nondecreasing in $s$ with $\delta_1=0$: the chord $\delta_s\ge(s-1)\delta_H/(H-1)$ of Phase 39 holds with the $O(s)$ run-budget loss absorbed into $O(H)/N\to0$, and the concave hull of several certified floors is the chord through the largest slope.

**Assembly (`Finite certificate`, exact).** The slopes $\delta_H/(H-1)$ of H3 are strictly smaller for $H=8080,8620,10120,44080$ than for $H=42620$ ($\theta=\delta_{42620}/42619\approx1.016049\times10^{-6}$), so the hull equals the single chord, the minimising scale is $s=18$ (unique, $g(s+1)-g(s)=\theta-\eta2^{-s-2}$ changes sign there) and
~~~math
1-D^+(E^*(2);2)\ \ge\ \min_{s\ge2}\Big[(s-1)\theta+\eta\,2^{-s-1}\Big]\ >\ 0.000019180188607,\qquad \eta=1-2^{-31}.
~~~
This reproduces the Phase 39 Lambert value by exact rational arithmetic; the argument for arcs near other periodic points (gap $\ge1/2$) and for long arcs is unchanged. **Concavity therefore gives no further gain from the currently certified floors.**

**Theorem 5.2 (ceiling of the single-input class; `Finite certificate`).** The periodic word $0^{984204}1^{984204}$ has $\delta_{42620}\ge0.043303009819$ and, on the arcs $[-2^{-s},2^{-s})$ with $s=20$, excess $1-(s-1)/L-2^{1-s}$. (The replay writes the word as 0^984204 1^984204.) Its gap is at most $0.000021212289479$. So any argument from the certified floor alone lies in $[0.000019180188607,\,0.000021212289479]$, a relative width $\le1.1060$: the arc machinery is essentially at the information-theoretic limit of its input; further improvement needs *new* certified floors, not a better arc lemma.

**Requirement table (`Finite certificate`).** The best gap as a function of the slope $\theta$ is $\min_s[(s-1)\theta+\eta2^{-s-1}]$: it is $0.000018907$ at $\theta=10^{-6}$, $0.000155258$ at $\theta=10^{-5}$, $0.008953124$ at $\theta=10^{-3}$, and a gap of $10^{-4}$ needs $\theta\ge0.000006159$, i.e. $\delta_H\ge0.000006159\,(H-1)$ (for $H=10^4$ a mixed-word floor $\ge0.0616$). This is the weakest discrepancy input of §0.

## 6. Multi-one words and carry shields (Track D, T4)

**Proposition 6.1 (pair identity; `Paper proof`, replayed on 8190 cyclic words).** For every binary word, $\#11\ge2\#1-n$ and $\#00\ge n-2\#1$. Hence for a cluster law $f_{11}\ge1-2\kappa$ and $f_{00}\ge2\kappa-1$: *a separation $|\kappa-1/2|\ge\eta$ forces positive frequency (at least $2\eta$) of `11` (if $\kappa<1/2$) or of `00` (if $\kappa>1/2$)*. Conversely, absence of `11` forces $\kappa\ge1/2$.

**Proposition 6.2 (shield catalog; `Paper proof` + `Finite certificate`).** A completed word $w$ of length $h$ with $c_j=0$ and terminal carry $X$ requires $V_h+X=w$ exactly (isolated), and the unique singleton-only terminal-zero signature is the digit word itself; the shield lemma (§2) replaces "terminal carry $0$" by "$B$ raw zeros and $c_{j+h+B}<2^B$". Counting signatures with entries $\le3$ and $X\le2$: `11`: 5, `101`: 8, `1001`: 14, `10001`: 26. So `1 0^g 1` is carried by two raw singletons at lag $g+1$ with a raw void between; no such two-source cylinder is available (cf. BA-73 and BA-78 in [barriers.toml](../../docs/atlas/barriers.toml)), which is the obstruction.

**Proposition 6.3 (narrow ranges; `Paper proof`, replayed on 8166 mixed cyclic words).** With $R(g)=\#(10^g)$ windows, the number of complete zero runs with length in $[g_1,g_2]$ is $R(g_1)-R(g_2+1)$. A positive density of `1 0^g 1`, $g\in[g_1,g_2]$, is therefore *equivalent* to $f(10^{g_1})>f(10^{g_2+1})$. The proved inputs give $R(1)\ge0.000000508024705$ and long-run upper bounds only for $g\gtrsim10^6$ (H4), nothing for short runs: narrow ranges are `Open`.

**Proposition 6.4 (long-run family; `Paper proof` on H3, H4 + `Finite certificate`).** The union of `1 0^g 1` over $1\le g<G_0$ has lower frequency $\ge f_{10}^--Q^+(H)/(G_0-H+1)$ with $f_{10}^-\ge0.000000508024705$, $Q^+(1\,217\,576)\le0.534029485533$. For $G_0=2^{22}$ this is $0.000000328623259$ (the Phase 39 value, reproduced); for $G_0=2^{30}$ it is $0.000000507526786$ and for $G_0=2^{40}$ it is $0.000000508024219$, within $4.9\times10^{-13}$ of the limit $f_{10}^-$: the cap $2^{22}$ cost about 35% of the available mass. (A single $g$ is not isolated: pigeonhole gives only $\ge\mathrm{LB}/(G_0-1)$.)

**Proposition 6.5 (omission witnesses; `Finite certificate`).** There are `11`-free: 869, `101`-free: 1689 and `1001`-free: 2936 exact periodic laws (period $\le8$, entries $\le3$, mean $1$, unique genuine carries); in each family the cylinders $(0,0)$, $(1,0)$, $(0,1)$ with terminal carry $0$ all occur, so a uniform-phase mixture is a stationary law with every positive-cylinder input of Phase 39 and no occurrence of the word. These are witnesses against *cylinder-positivity inputs alone*; they are not CLT-compatible (Phase 39 §4.3 uses the same device).

## 7. Evidence classification and open problems

| Result | Label |
|---|---|
| Lemma 2.1, Lemma 2.3, Thm 2.2, shield lemma | `Paper proof`; exhaustive exact replay on 5780 (window, terminal carry) configurations |
| Arithmetic budget $W=100\,611\,103$, $\varepsilon\le0.006520274$ | `Finite certificate` on cited H2, H5 |
| Prop 3.1, Prop 3.2 | `Paper proof`; LP values and Markov kernels `Finite certificate` |
| Ladders, Thm 3.3 numbers, periodic extremal | `Finite certificate` (exact simplex with duals, exact carries) |
| Thm 4.1, Cor 4.2, Prop 4.4 | `Paper proof`; instances and inventory `Finite certificate` |
| Prop 5.1 | `Paper proof`, replayed on 8188 binary words |
| Gap bounds and Thm 5.2 | `Paper proof` (assembly) + `Finite certificate` (exact numbers) on cited H3 |
| Props 6.1–6.5 | as marked in §6 |
| $\kappa$ vs $1/2$ for $E^*(2)$ | **`Open`** |

`Conditional`: none. `External input`: none beyond the cited repository inputs H1–H5. **`Open`**: (O1) $\kappa$ vs $1/2$; (O2) a bound on $z_h$ at $h\ll10^8$; (O3) a new mixed-word floor with slope $>1.016\times10^{-6}$; (O4) the two-singleton cylinder and narrow `1 0^g 1`; (O5) exactness of $\inf\kappa=\mathbb EF_4$ for supports $\ge\{0..4\}$ at $w=4$ and beyond; (O6) CLT-compatible, genuine-carry realisations of the LP-extremal laws.

## 8. Reproduction

`python -B scripts/phase40_critical_squarefree_sonnet.py` exits 0 in about one minute (standard library only; no Hail replay needed). It audits its own AST (no floats, no true division outside `fdiv`/`qdiv`, no unsafe calls, stdlib imports only), self-tests the exact simplex, replays the exhaustive finite identities (5780 (window, terminal carry) configurations, 8188 binary words, 8190 cyclic words, 8166 mixed cyclic words), the exact LP ladders with Markov-lift checks, the dither and hidden-Markov computations, the barrier inventory, the discrepancy assembly and the multi-one catalogs, and finishes by checking that all of its printed numbers occur in this note. Finite digit statistics never enter a theorem. Cross-model review is not independent human peer review.
