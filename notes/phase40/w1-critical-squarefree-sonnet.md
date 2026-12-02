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

**Current decisive obstruction.** (i) For $\kappa$ versus $1/2$: no unit-scale joint-law input exists, and *every* proved quantitative constraint is satisfied by laws with $\kappa<1/2$, $\kappa=1/2$ and $\kappa>1/2$ (§4); the sharp LP optimum under the proved one-column constraint is only $[p_0/2,1]$ (§3.3). (ii) The width $W\approx10^8$ is not an artefact of the identity: $\varepsilon_W\ge z_W$ at the *same* width, so a width $W$ with $\varepsilon_W\le\varepsilon$ requires $z_W\le\varepsilon$; the matching *sufficient* test sits at the enlarged width $h+m$ and needs a bound on the zero-run-with-positive-carry probability $z_h$ at $h\ll10^8$ (§2). The two tests are not equivalent (the dither pmf has $z_{12}<\varepsilon_{12}$ strictly). (iii) Discrepancy: the only certified lever is the slope $\theta=\delta_H/(H-1)\approx1.016\times10^{-6}$, and the resulting gap is within a factor $1.1060$ of the information ceiling of that input (§5). (iv) Multi-one words: no isolated two-singleton cylinder at a prescribed lag is available (§6).

**Proposed method.** Treat $\kappa$ through the *exact* stationary LP of the carry chain (best one-sided minorant $F_w$ plus a Markov-lift characterisation of the LP optimum), contrast it with the structural family of *dithered* laws $A=B+Y$ that realise $\kappa=1/2$ for arbitrary dependence of $Y$, sandwich the recovery error between two zero-run functions, and use exact concavity of nonconstant-window counts for arcs.

**Independent alternative.** The reflection/odd-Fourier formulation (Prop. 4.4): $\kappa-\tfrac12=\tfrac2\pi\sum_{k\text{ odd}}\mathbb E\sin(2\pi k\{T\})/k$, a statement about orbit sine moments of $2^jE^*(2)$ that does not pass through carries; and the direct two-source marked-pair route for `1 0^g 1` (§6).

**Weakest sufficient new theorems.**
1. $\kappa>1/2$: for some $w$, unit-scale lower bounds $\ell_{\rm cyl}$ on every cluster-law cylinder $\{A_{j+1..j+w}=\mathbf a\}$ with $\sum_{\mathbf a}F_w(\mathbf a)\ell_{\mathbf a}>1/2$. This is LP-optimal within the cylinder-lower-bound relaxation (Prop. 3.1) and necessarily excludes every dither-convolution law (Thm 4.1).
2. Smaller recovery width: for some $h\ll10^8$ and integer $m\ge0$, $z_h^++\overline{\mathbb E}(A-2^m)_++2^{-h-m}\le\varepsilon$ (using $\kappa\le1$; $z_h^+$ and $\overline{\mathbb E}$ denote certified upper bounds), which gives $\varepsilon_{h+m}\le\varepsilon$ (Thm 2.2, sufficient test; the necessary test is $z_{h+m}\le\varepsilon$).
3. Discrepancy: a certified $\delta_H\ge\theta(H-1)$ with $\theta\ge\theta_*=5416669588347/879609302220800000\approx0.0000061580405$ (the rounded value $0.000006159$ is a sufficient threshold) for some $H$ gives $D^+(E^*(2);2)\le1-10^{-4}$ (§5).
4. Narrow `1 0^g 1`: a lower bound on $f(10^{g_1})$ for some $g_1>1$ together with an upper bound on $f(10^{g_2+1})$, or positive frequency of the two-singleton cylinder (§6).

**Evidence classification.** See §7: `Paper proof` (Lemmas 2.1, 2.3, Thms 2.2, 4.1, Props 3.1, 3.2, 4.4, 5.1, 6.1), `Finite certificate` (the printed numbers are reproduced by the replay; 80 summary strings (the original 74 plus 6 added by the repairs) are checked for occurrence as substrings of this note, which is not a check that every number printed in the note is replayed), `Conditional` (none used for a conclusion about $E^*(2)$), `External input` (none beyond H1–H5), `Open` (§7).

## 1. What is and is not claimed

Every statement about $\kappa$ is a statement about laws in $\mathcal S$ (cluster laws are in $\mathcal S$). Statements about iid, hidden-Markov, periodic or LP-extremal laws are statements about *those laws*; they are barriers (existence of consistent laws), not facts about $E^*(2)$. Items are labelled where they occur. The replay uses only `int` and `Fraction` operands (checked at every comparison helper), audits its own *script-local* AST for floats, true division and unsafe calls, and ends by checking that every string in its SUMMARY block occurs as a substring of this note. The audit does not cover the transitive standard-library import closure: CPython's `fractions.py` contains floating-point constants and mixed-number fallback paths that these exact `int`/`Fraction` computations do not take. Statements of the form "zero floats" below refer to the script source and to the exercised operand types only.

## 2. Exact identities and the recovery sandwich (Track A, T2)

**Lemma 2.1 (`Paper proof`; replayed on 5780 (window, terminal carry) configurations).** Let $X=c_{j+W}$, $D_W=\sum_{i=1}^{W}2^{W-i}d_{j+i}$ and $\mathrm{err}=c_j-c_j^{[W]}=\lceil (X-D_W)_+/2^W\rceil$ (H1). Then
(a) $\mathrm{err}\ge\mathbf 1[D_W=0,\,X\ge1]$;
(b) $\mathrm{err}>0$ forces $c_{j+i}\ge1$ for all $0\le i\le W$ (a zero carry coalesces, H1);
(c) for every $0\le m\le W$,
~~~math
\mathrm{err}\ \le\ \mathbf 1\big[d_{j+1}=\dots=d_{j+W-m}=0,\ c_{j+W-m}\ge1\big]+\mathbf 1[X>2^m]+X\,2^{-W}.
~~~
*Proof.* (a) $D_W=0<X$ makes the numerator $X\ge1$. (b) is the contrapositive of coalescence. (c) If $X\le2^m$ then $X-D_W\le2^m\le2^W$, so $\mathrm{err}\le1$, and $\mathrm{err}=1$ needs $D_W<X\le2^m$, i.e. the top $W-m$ digits vanish, and by (b) $c_{j+W-m}\ge1$. If $X>2^m$ then $\mathrm{err}\le\lceil X2^{-W}\rceil<1+X2^{-W}$. $\square$

**Lemma 2.3 (convex domination; `Paper proof`).** For $\varphi$ convex and nondecreasing, $\mathbb E\varphi(c_j)\le\mathbb E\varphi(A_j)$ (when finite). In particular, for every **integer** threshold $M\ge0$,
~~~math
\mathbb P(c>M)\ \le\ \mathbb E(c-M)_+\ \le\ \mathbb E(A-M)_+ .
~~~
(The first inequality uses that $c$ is integer valued, so $c>M$ means $(c-M)_+\ge1$; it fails for non-integer $M$. Every $2^m$ used below is an integer.)
*Proof.* From $V_W+X=D_W+2^Wc_j$ we get $c_j\le\sum_{i\le W}2^{-i}A_{j+i}+2^{-W}c_{j+W}$ and the weights sum to $1$. Jensen gives $\varphi(c_j)\le\sum_i2^{-i}\varphi(A_{j+i})+2^{-W}\varphi(c_{j+W})$; take expectations, use stationarity, and cancel $(1-2^{-W})$. $\square$ (Replayed: $(c-M)_+$ and $c^2$ on all 5780 configurations, and $\mathbb E(c-M)_+\le\mathbb E(A-M)_+$ on four iid laws for $M\le7$.) This turns the "upper carry-tail budget" of Phase 39 into the raw budget directly.

**Theorem 2.2 (sandwich; `Paper proof`).** For $\mathcal S$ and every $0\le m\le W$,
~~~math
z_W\ \le\ \varepsilon_W\ \le\ z_{W-m}+\mathbb E(A-2^m)_+ +\kappa\,2^{-W},\qquad \varepsilon_W=\kappa-\mathbb E F_W .
~~~
*Proof.* $\varepsilon_W=\mathbb E\,\mathrm{err}$, and $\mathbb Ec_j^{[W]}=\mathbb EF_W$ because $c_j^{[W]}=F_W$. Take expectations in Lemma 2.1(a),(c) and use $\mathbb P(X>2^m)\le\mathbb E(A-2^m)_+$ (Lemma 2.3). $\square$

So the one-sided dual gap *is* the recovery error, and the recovery error is pinned between two zero-run functions $z_W$ and $z_{W-m}$ up to the raw tail. This is a sandwich at *different* widths, not an equivalence. Consequences:

- **Necessary and sufficient tests are different.** *Necessary (lower) test:* if $\varepsilon_W\le\varepsilon$ then $z_W\le\varepsilon$ (same width, same tolerance). *Sufficient (enlarged-width) test:* if $z_h+\mathbb E(A-2^m)_++\kappa\,2^{-h-m}\le\varepsilon$ then $\varepsilon_{h+m}\le\varepsilon$. The converse of the necessary test is false: the dither pmf of the model-law bullet below has $z_{12}=0.000106812<\varepsilon_{12}=0.000122070$ (strict), so every tolerance $\varepsilon$ with $z_{12}\le\varepsilon<\varepsilon_{12}$ passes the necessary test at width 12 while the recovery error at width 12 exceeds $\varepsilon$. Hence "small recovery width $\iff z_h\le\varepsilon$" is not claimed.
- **No width reduction from the identity.** The upper side loses only $m$ columns and the lower side shows nothing better than the necessary test is possible: any $W$ with $\varepsilon_W\le\varepsilon$ has $z_W\le\varepsilon$, and any smaller certified width needs a smaller-$h$ bound on $z_h$ plus the sufficient test above; the identity cannot supply that bound.
- **Arithmetic budget (`Finite certificate` on H2, H5).** The Phase 39 recovery bound H5 bounds the displayed expression $\varepsilon_W\le2^{-W}+2^{H-W}+f^{+}_{0^H}$ (Lambert note §2.2) at $W=100\,611\,128=H+32$ by $0.006497973595$. Use that expression directly: it gives $z_H\le q_0(H)\le f^{+}_{0^H}\le0.006497973595-2^{-32}-2^{-W}<0.006497973595-2^{-32}$. With $m=7$, $\mathbb E(A-128)_+<0.0000223$ (H2), $\kappa\le1$ and $2^{-(H+7)}\le2^{-100}$, Theorem 2.2 gives $\varepsilon_{H+7}\le0.006497973595-2^{-32}+0.0000223+2^{-100}<0.006520274$. Thus $W$ falls from $100\,611\,128$ to $100\,611\,103$ (that is, $W = 100611103$, saving 25 columns), at the price of at most $0.0000223$ in $\varepsilon$ (the Phase 39 value is $0.006497974$). This is the exact trade-off; it is not a dramatic reduction.
- **Model laws (`Finite certificate`; surrogates, not theorems about $E^*(2)$).** For iid laws $\varepsilon_W=\kappa-\mathbb EF_W$ is exact. At $W=12$: the dither pmf $(3/8,3/8,1/8,1/8)$ has $z_{12}=0.000106812\le\varepsilon_{12}=0.000122070\le0.000549316$; the Poisson-like pmf $(36,37,19,7,1)\%$ has $0.000045217\le0.000050240\le0.000334010$; a Phase 39 variance-one law has $0.000093092\le0.000106465\le0.000893395$. The sandwich is verified for all $W\le12$, all $m\le W$ on eight iid laws, and $z_{12}/\varepsilon_{12}\ge0.87$ in these rows. For the dither pmf $\varepsilon_W=2^{-(W+1)}$ exactly ($W\le14$ checked). In these model laws $\varepsilon_W$ halves per column, so heuristically $W$ of order $20$ suffices there; the distance between that and the proof ($\sim10^8$) is the unproved zero-run tail of the real object (a heuristic comparison, not a theorem).
- **Shield lemma (`Paper proof`, replayed for $B\le4$, $X\le40$).** If $A_{j+h+1}=\dots=A_{j+h+B}=0$ then $c_{j+h}=\lfloor c_{j+h+B}/2^B\rfloor$; the failure probability of a $B$-column raw-zero shield is at most $\mathbb E(A-(2^B-1))_+$ by Lemma 2.3 (for $B=8$: $<0.0000223$ by H2).

## 3. The one-sided dual and the exact stationary LP (Track A, T1)

**Proposition 3.1 (best minorant, multi-block; `Paper proof`).** Let $\Phi:\mathbb N^w\to\mathbb R$ satisfy $c_j\ge\Phi(A_{j+1},\dots,A_{j+w})$ in every admissible configuration. Then $\Phi\le F_w$ (take $X=0$, where $c_j=F_w$). $F_w$ is itself admissible and nondecreasing in $w$ (replayed). Hence every nonnegative piecewise-linear, polynomial or multi-block one-sided observable $\Psi=\sum_b\lambda_b\Phi_b(\text{window at }j+s_b)$ with $\lambda_b\ge0$, $\sum\lambda_b\le1$ and each $\Phi_b$ admissible satisfies $\mathbb E\Psi\le\max_b\mathbb EF_{w_b}\le\mathbb EF_{w_{\max}}\le\kappa$ (stationarity moves every shifted window to position $j$). In particular the Phase 39 unit-weight dual $y=F_w$ is the unique pointwise-maximal feasible dual of the cylinder-lower-bound relaxation, and widening or averaging windows never beats a single wider window.

Observables that are valid only in expectation must use stationarity. Their exact optimum is a linear program.

**Proposition 3.2 (the stationary LP is exact on bounded support; `Paper proof`, replayed for $w\le3$).** Let $\rho_w$ be a law on $\{0,\dots,M\}^w$ **whose raw one-column marginal has mean one**, and let $\mathcal S_M(\rho_w)$ be the laws in $\mathcal S$ (the *recurrence class*: $A,c\ge0$, the recurrence $A_j+c_j=d_j+2c_{j-1}$ with $d_j\in\{0,1\}$, $\mathbb EA=1$) with $A\le M$ and width-$w$ marginal $\rho_w$. Let $\mathrm{LP}$ be the Phase 39 relaxation: laws $\nu$ of $(A_{j+1..j+w},c_{j+w})$ with marginal $\rho_w$ and with the law of $(a_1..a_{w-1},\lfloor(a_w+c)/2\rfloor)$ equal to the law of $(a_2..a_w,c)$, objective $\mathbb E\lfloor (V_w+c)/2^w\rfloor$. **Assume the LP is feasible** (the overlap equation forces $\rho_w$ to be shift-consistent). Then $\mathcal S_M(\rho_w)\neq\emptyset$, $\inf_{\mathcal S_M(\rho_w)}\kappa=\mathrm{LP}_{\min}$ and $\sup=\mathrm{LP}_{\max}$, both attained by an explicit stationary backward Markov chain of order $w$.
*Proof.* Carries are $\le M$ a.s. ($\mathbb P(c>M+k)\le\mathbb P(c>M+2k)$ by $c'>M+k\Rightarrow c>M+2k$, so these are equal and tend to $0$). Hence the window-and-carry law of any element of $\mathcal S_M(\rho_w)$ is LP-feasible. Conversely, for LP-feasible $\nu$ with overlap marginal $\mu$, define the kernel **only on the states of positive overlap mass**: from a state $s$ with overlap $(a_1..a_{w-1},c')$ (where $c'=\lfloor(a_w+c)/2\rfloor$) and $\mu(a_1..a_{w-1},c')>0$, move to $s'=(a_0,a_1..a_{w-1},c')$ with probability $\nu(s')/\mu(a_1..a_{w-1},c')$. This leaves $\nu$ invariant (the pushforward equals the shifted marginal), so the stationary chain has window marginal $\rho_w$ (hence raw mean one by the hypothesis, so it lies in $\mathcal S$), satisfies the recurrence by construction, and has mean carry equal to the LP value. $\square$ The replay solves both LPs exactly with primal/dual certificates and verifies $\nu K=\nu$ and the marginal of every extremal law.

*Why the hypotheses are needed, and what the LP is exact for.* (i) If $\rho_w$ is concentrated on the zero word the zero-carry LP is feasible, yet $\mathcal S_M(\rho_w)$ is empty because $\mathbb EA=0\ne1$: feasibility without the mean-one hypothesis proves nothing about $\mathcal S$ (replayed: LP feasible, optimum $0$, raw mean $0$). (ii) The LP is exact for the recurrence class as *defined*, not for genuine carries $c_j=\lfloor T_j\rfloor$: the constant law $A\equiv1$ with $c\equiv0$, $d\equiv1$ is a stationary solution of the recurrence while $\lfloor T\rfloor=\lfloor1\rfloor=1$. Extra constraints that force genuine carries need separate treatment; where a genuine carry sequence is claimed below (periodic extremals, dither laws) it is verified directly.

**Exact ladders (`Finite certificate`, exact rationals).** $\rho_w=q^{\otimes w}$, support $\{0,..,3\}$.

| pmf $q$ | $w$ | $\inf\kappa$ | $\sup\kappa$ |
|---|---:|---:|---:|
| $(3/8,3/8,1/8,1/8)$ | 1 | 0.250000000 | 1.000000000 |
| | 2 | 0.375000000 | 0.734375000 |
| | 3 | 0.437500000 | 0.607421875 |
| $(9/25,9/25,1/5,2/25)$ | 1 | 0.280000000 | 1.000000000 |
| | 2 | 0.403200000 | 0.713600000 |
| | 3 | 0.460096000 | 0.597184000 |

**Scope.** The table is the exact LP at the replayed widths $w=1,2,3$ only; no all-width lift is supplied. For $w=2,3$ in both rows $\inf\kappa=\mathbb EF_w$ exactly: **stationarity adds nothing beyond the unit-weight dual at these widths**, and the infimum is attained by an explicit non-iid extremal law (stationary Markov of order $w$). For the first pmf the replayed infima equal $\tfrac12-2^{-(w+1)}$ ($w=1,2,3$), and $\mathbb EF_w=\tfrac12-2^{-(w+1)}$ for every $w$ (replayed for $w\le14$; proof: $V_w/2^w=U+y$ with $U$ uniform on the grid $2^{-w}\{0,..,2^w-1\}$ independent of $y=\sum_{i\le w}2^{-i}Y_i$, so $\{U+y\}$ is uniform on that grid, $\mathbb E\{U+y\}=\tfrac12(1-2^{-w})$ and $\mathbb E\lfloor U+y\rfloor=(1-2^{-w})-\tfrac12(1-2^{-w})$). Hence $\inf\kappa\ge\tfrac12-2^{-(w+1)}$ for every $w$ by Prop. 3.1, while *equality* beyond $w=3$ needs a lift that is not supplied. The iid law has $\kappa=\tfrac12$: finite-width product knowledge approaches $1/2$ at rate $2^{-w}$ over the replayed range. The Phase 39 surrogate $(36,37,19,7,1)\%$ at $w=2$ gives $[0.4044,0.7196]$ (reproduced), and its iid value is $\kappa=0.511189540$ with the truncation ladder $\mathbb EF_w$, $w=1,..,10$:
$0.280000000,\ 0.404400000,\ 0.461632000,\ 0.488162160,\ 0.500485689,\ 0.506213512,\ 0.508876200,\ 0.510114065,\ 0.510689549,\ 0.510957093$,
so the first crossing of $1/2$ is at $w=5$ (for the pmf $(9/25,9/25,1/5,2/25)$, with iid $\kappa=0.509933775$, at $w=6$). Whether $\inf\kappa=\mathbb EF_4$ at $w=4$ for these larger supports is `Open` here (the exact LP is not replayed).

**Theorem 3.3 (sharp LP for the displayed relaxation; `Paper proof` + `Finite certificate`).** For every law in $\mathcal S$, $\kappa\ge\tfrac12\mathbb P(A=0)$. *Proof.* $\kappa=\mathbb E\lfloor(A_j+c_j)/2\rfloor\ge\mathbb E\lfloor A/2\rfloor\ge\tfrac12\mathbb E(A-1)_+=\tfrac12\mathbb P(A=0)$, using $\lfloor a/2\rfloor\ge(a-1)_+/2$ and $\mathbb EA=1$.

*Sharpness.* The optimum below is for the **displayed relaxation**: width-one stationary recurrence laws with $\mathbb EA=1$ and the single numerical constraint $\mathbb P(A=0)\ge p_0$, $p_0=0.0000465$ (cap 3, exact simplex with certificates). It has minimum $p_0/2=0.000023250$ and maximum $1$.
- *Lower endpoint.* The periodic word $(0,0,3,1^{L-3})$ with uniform phase has unique (genuine) carries, one carry of size 1 per period, so $\kappa=1/L=\tfrac12\mathbb P(A=0)$ with $\mathbb P(A=0)=2/L$. Period $43010$ alone has $\mathbb P(A=0)=2/43010>p_0$, so $\kappa=0.000023250>p_0/2$ and it does not by itself attain $p_0/2$; period $43011$ has $\mathbb P(A=0)=2/43011<p_0$ and is infeasible. A uniform-phase mixture with weight $\lambda=(p_0-2/43011)/(2/43010-2/43011)=0.247307500$ on period 43010 and $1-\lambda$ on period 43011 is a stationary law in $\mathcal S$ with $\mathbb P(A=0)=p_0$ exactly and $\kappa=p_0/2$ exactly (both components satisfy $\kappa=\tfrac12\mathbb P(A=0)$, and both sides are affine in the mixture).
- *Upper endpoint.* The equal mixture of the constant laws $(A,c)=(0,0)$ and $(A,c)=(2,2)$ (both solve the recurrence with $d=0$) has $\mathbb EA=1$, $\mathbb P(A=0)=\tfrac12\ge p_0$ and $\kappa=1$; and $\kappa\le\mathbb ET=1$ always.
- *Arithmetic scope.* For cluster laws coming from $E^*(2)$ the proved raw-zero bound is strict, $\underline{\mathbb P}(A=0)>0.0000465$, so $\mathbb P(A=0)>p_0$ and $\kappa>p_0/2$: with the strict arithmetic lower bound the lower endpoint $p_0/2$ is an **infimum, not attained** in the arithmetic-constrained class.

$\square$ Thus the exact sharp LP optimum under this one-column relaxation is $[0.000023250,\,1]$: the single proved one-column constraint is far from deciding $1/2$ (this is not a statement about all proved constraints).

## 4. Dither theorem, the barrier, and reflection (Track A, T1 and T3)

**Theorem 4.1 (dither; `Paper proof`).** Let $(Y_j)$ be *any* stationary process in $\mathbb N$ with $\mathbb EY=\tfrac12$ and let $(B_j)$ be iid fair bits independent of $Y$. Then $A_j=B_j+Y_j$ is stationary with $\mathbb EA=1$, its window laws are exactly $\mathrm{Bern}(\tfrac12)^{\otimes w}$ convolved with the window laws of $Y$, and the carries $c_j=\lfloor T_j\rfloor$ are genuine, the digits $(d_j)$ are iid fair, and $\kappa=1/2$.
*Proof.* $T_j=U_j+T^Y_j$ with $U_j=\sum2^{-i}B_{j+i}$ uniform on $[0,1)$ and independent of the a.s. finite $T^Y_j$. For independent $t$, $\{U+t\}$ is uniform, so $\{T_j\}$ is uniform, $T_j\notin\mathbb Z$ a.s., $c_j=\lfloor T_j\rfloor$ and $d_{j+1}d_{j+2}\dots$ is the binary expansion of $\{T_j\}$. $\square$

*Scope.* Theorem 4.1 proves normality-type behaviour (iid fair digits) **only for the dither realizations**. It does not say that $\kappa=\tfrac12$ characterizes normality: the genuine raw cycle $(0,2)$ with uniform phase has $T\in\{2/3,4/3\}$, carries alternating $0,1$, so $\kappa=\tfrac12$, yet its digit sequence is the alternating word $\dots0101\dots$ (the words `00` and `11` never occur). Half carry mean is necessary for iid fair digits (they give $\kappa=\tfrac12$), not sufficient (replayed).

Replayed exactly: the pmf $(3/8,3/8,1/8,1/8)$ (support $\{0..3\}$, variance 1, $=\mathrm{Bern}(\tfrac12)*(0\ \text{w.p.}\ \tfrac34,\ 2\ \text{w.p.}\ \tfrac14)$) and a full-support variance-one dither pmf on $\{0..7\}$ have $\kappa=1/2$ and all 62 binary words of length $\le5$ exactly uniform; and a two-state hidden-Markov $Y$ with correlated columns (Cov(A_j,A_{j+1}) = 1/32) has $\kappa=1/2$ and uniform words of length $\le4$. Non-dithered controls give $\kappa\ne1/2$.

**Corollary 4.2 (moment-only barrier; `Paper proof` + `Finite certificate`).** If a dither-convolution law satisfies a family $\mathcal C$ of linear (moment, marginal, pairwise, triple, cylinder) constraints, then no dual or LP built from $\mathcal C$ can prove $\kappa>1/2$ or $\kappa<1/2$, because $\mathcal S$-laws with $\kappa=1/2$ are feasible; if laws with $\kappa<1/2$ and $\kappa>1/2$ are also feasible the optimum is not even one-sided. The replay checks, exactly, the following **finite list** of numerical inequalities against four variance-one iid laws (it is a list of the inequalities tested, not a complete inventory of everything proved in Phase 39):
1. raw mean $1$ and raw variance one (an iid bounded-variable law then satisfies the Gaussian window CLT with variance one by the Lindeberg/Lyapunov CLT; no stronger Gaussian or arithmetic constraint is claimed);
2. $\mathbb P(A=0)\ge0.0000465$ and $\mathbb P(A\ge2)\ge190/10^9$;
3. $\mathbb E(A-128)_+\le0.0000223$ (zero for support $\le128$);
4. the carry cap: $\mathbb P(c>44)=0$ because the support is $\le44$ (this is the only cap statement tested; the carry never exceeds the maximal raw value, here at most $8$);
5. $\kappa\in[484/10^9,1-484/10^9]$;
6. the constant-word bound at $H=4096$, $2\rho^{4096}\le1-0.043303009819$, with $\rho=\max(\mathbb P(A\text{ even}),\mathbb P(A\text{ odd}))$, which implies all the cited mixed-word floors ($H=8080,8620,10120,42620,44080$) and every longer length, since $\rho^H$ decreases in $H$;
7. no-hole window $(1-\mathbb P(A=0))^{4096}\le208/10^5$, no-pile window $(1-\mathbb P(A\ge2))^{4096}\le206/10^5$, and the 80-void window $\mathbb P(A=0)^{80}\le17/10^5$;
8. positivity of the cylinders $(0,0),(1,0),(0,1)$ with terminal carry $0$.

*Implication for item 6.* For iid columns, condition on the terminal carry $c_{j+h}$ and scan the digits backward: $d_{j+h}=(A_{j+h}+c_{j+h})\bmod2$ with $A_{j+h}$ independent of $c_{j+h}$, so given the terminal carry each digit, given all later digits and carries, equals a prescribed value with conditional probability at most $\rho$. Hence $\mathbb P(\text{constant word of length }H)\le2\rho^H$. Since $2\rho^H$ is nonincreasing in $H$, the replayed inequality $2\rho^{4096}\le1-0.043303009819$ (the largest of the cited mixed-word floors, which dominates $0.0427$ at $H=44080$, $0.004081947705$ at $10120$, $0.001275165032$ at $8620$ and $0.000509922366$ at $8080$) gives $\mathbb P(\text{nonconstant }H\text{-window})\ge1-2\rho^{H}\ge0.043303009819$ at every $H\ge4096$, hence at all five cited lengths. The replay does not test any stronger arithmetic constraint that the model laws might be claimed to satisfy, and none is claimed.

| law (iid, mean 1, variance 1, full support) | $\kappa$ | vs $1/2$ |
|---|---:|:--:|
| $0.9\cdot$core $(1/8,6/7,\,1/56\text{ at }8)+0.1\,q_b$ (one iid pmf) | 0.311420280 | $<$ |
| Phase 39 variance-one law $q_a$ | 0.499251781 | $<$ |
| full-support dither law (Thm 4.1) | exactly 0.500000000 | $=$ |
| Phase 39 variance-one law $q_b$ | 0.501983918 | $>$ |

(The unmixed core law, support $\{0,1,8\}$, has $\kappa=0.229589050$.) Mixing $q_a$ with weight $0.726141642$ and $q_b$ gives $\kappa=1/2$ exactly, as in Phase 39. So at the level of the listed constraints, the question is undecided in **both** directions. Within the dither family $\kappa=1/2$ comes with iid fair digits, so it is not a delicate coincidence there; but $\kappa=1/2$ alone does not imply normality (the $(0,2)$ cycle after Theorem 4.1).

**Proposition 4.4 (reflection / odd-Fourier identity; `Paper proof`, first line replayed).** Assume $\mathbb P(T\in\mathbb Z)=0$ and put $Z=T-1$, $x=\{T\}$. Then
~~~math
\kappa-\tfrac12=\tfrac12\big(\mathbb E\{-Z\}-\mathbb E\{Z\}\big)=\frac2\pi\sum_{k\ \rm odd}\frac{\mathbb E\sin(2\pi kx)}{k}.
~~~
The first equality holds because $\kappa=1-\mathbb E\{Z\}$ and $\{-Z\}=1-\{Z\}$ (verified exactly on 141 periodic laws with non-integer $T$, period $\le5$, entries $\le3$). For the second, $\{z\}=\tfrac12-\sum_{k\ge1}\sin(2\pi kz)/(\pi k)$ with uniformly bounded partial sums (dominated convergence), and the law of $x$ is doubling-invariant, so $\mathbb E\sin(2\pi\cdot2m\,x)=\mathbb E\sin(2\pi mx)$ and the even indices collapse to a factor $2$. Hence $\kappa=1/2$ iff the weighted odd sine moments cancel, e.g. if $x\overset d=1-x$ (reflection symmetry of the fractional part).

*Two different symmetries.* (a) **Reflection symmetry of $\{T\}$**, $x\overset d=1-x$, gives $\kappa=\tfrac12$. (b) **Sign symmetry of $T-1$**, $Z\overset d=-Z$, is much stronger: for iid columns it forces $A\in\{0,1,2\}$ (since $A\ge0$ gives $Z\ge-1$, symmetry gives $Z\le1$, i.e. $T\le2$ a.s., and $\sup T$ equals the maximal support value of $A$). Property (a) does not imply (b): the dither pmf $(3/8,3/8,1/8,1/8)$ has $\{T\}$ uniform, hence reflection symmetric, while $\mathbb P(A=3)=1/8>0$. Right skew by itself does not give $\kappa>\tfrac12$ either: that pmf has third central moment $+3/4>0$ and $\kappa=\tfrac12$ exactly (replayed). The mean-one, nonnegative, right-skewed Poisson-type surrogates sit above $1/2$ in the replayed examples ($\kappa=0.511189540$ for $q_5$), but that is a property of those surrogates, not a consequence of skewness.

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
(Directions: the displayed lower gap is rounded down, `0.000019180188607`, so that it is a valid lower bound; the upper ceiling of Theorem 5.2 is rounded up.) This reproduces the Phase 39 Lambert value by exact rational arithmetic; the argument for arcs near other periodic points (gap $\ge1/2$) and for long arcs is unchanged. **Concavity therefore gives no further gain from the currently certified floors.**

**Theorem 5.2 (ceiling of the single-input class; `Finite certificate`).** The periodic word $0^{984204}1^{984204}$ has $\delta_{42620}\ge0.043303009819$ and, on the arcs $[-2^{-s},2^{-s})$ with $s=20$, excess $1-(s-1)/L-2^{1-s}$. (The replay writes the word as 0^984204 1^984204.) Its gap is at most $0.000021212289479$. So any argument from the certified floor alone lies in $[0.000019180188607,\,0.000021212289479]$, a relative width $\le1.1060$: the arc machinery is essentially at the information-theoretic limit of its input; further improvement needs *new* certified floors, not a better arc lemma.

**Requirement table (`Finite certificate`).** The best gap as a function of the slope $\theta$ is $\min_s[(s-1)\theta+\eta2^{-s-1}]$: it is $0.000018907$ at $\theta=10^{-6}$, $0.000155258$ at $\theta=10^{-5}$, $0.008953124$ at $\theta=10^{-3}$, and the displayed envelope reaches a gap of $10^{-4}$ exactly when $\theta\ge\theta_*$, where the exact threshold is
~~~math
\theta_*=\max_{s\ge2}\frac{10^{-4}-\eta\,2^{-s-1}}{s-1}=\frac{5416669588347}{879609302220800000},\qquad 0.000006158040<\theta_*<0.000006158041,
~~~
attained at the active scale $s=16$. The value $0.000006159$ quoted earlier is a **rounded sufficient threshold** (it exceeds $\theta_*$), not a necessary lower bound on the slope: $\delta_H\ge\theta_*(H-1)$ already suffices, and $\delta_H\ge0.000006159\,(H-1)$ suffices a fortiori (for $H=10^4$ a mixed-word floor $\ge0.0616$ is sufficient). This is the weakest discrepancy input of §0.

## 6. Multi-one words and carry shields (Track D, T4)

**Proposition 6.1 (pair identity; `Paper proof`, replayed on 8190 cyclic words and on 8190 noncyclic words, all words of length $\le12$).** For every **cyclic** binary word of length $n$ (windows wrap around; the convention used by the verifier), $\#11\ge2\#1-n$ and $\#00\ge n-2\#1$. For the **literal finite noncyclic** word the correct bounds are
~~~math
\#11\ \ge\ 2\,\#1-(n+1),\qquad \#00\ \ge\ n-2\,\#1-1 .
~~~
(The uncorrected noncyclic statement is false: the word `11` has one window `11` but $2\#1-n=2$.) Proof: for a noncyclic word, $\#11=\#1-r_1$ and $\#00=\#0-r_0$ with $r_1,r_0$ the numbers of maximal runs of ones and zeros; the runs alternate so $r_1\le r_0+1\le\#0+1$ and $r_0\le r_1+1\le\#1+1$, which are the two displayed bounds. The stationary conclusions below are exact because the boundary term is $O(1)$ against length $n\to\infty$. Hence for a cluster law $f_{11}\ge1-2\kappa$ and $f_{00}\ge2\kappa-1$: *a separation $|\kappa-1/2|\ge\eta$ forces positive frequency (at least $2\eta$) of `11` (if $\kappa<1/2$) or of `00` (if $\kappa>1/2$)*. Conversely, absence of `11` forces $\kappa\ge1/2$.

**Proposition 6.2 (shield catalog; `Paper proof` + `Finite certificate`).** A completed word $w$ of length $h$ with $c_j=0$ and terminal carry $X$ requires $V_h+X=w$ exactly (isolated), and the unique singleton-only terminal-zero signature is the digit word itself; the shield lemma (§2) replaces "terminal carry $0$" by "$B$ raw zeros and $c_{j+h+B}<2^B$". Counting signatures with entries $\le3$ and $X\le2$: `11`: 5, `101`: 8, `1001`: 14, `10001`: 26. So `1 0^g 1` is carried by two raw singletons at lag $g+1$ with a raw void between; no such two-source cylinder is available (cf. BA-73 and BA-78 in [barriers.toml](../../docs/atlas/barriers.toml)), which is the obstruction.

**Proposition 6.3 (narrow ranges; `Paper proof`, replayed on 8166 mixed cyclic words).** With $R(g)=\#(10^g)$ windows, the number of complete zero runs with length in $[g_1,g_2]$ is $R(g_1)-R(g_2+1)$ **for cyclic words** (the verifier's convention). For a literal noncyclic word the right side counts, in addition, a single terminal incomplete run of zeros whenever its length lies in $[g_1,g_2]$, so $R(g_1)-R(g_2+1)$ equals the number of complete runs in $[g_1,g_2]$ plus a term in $\{0,1\}$ (replayed on 8177 noncyclic words containing a one, of length 2 to 12); the difference is $O(1)$ and disappears from frequencies. A positive density of `1 0^g 1`, $g\in[g_1,g_2]$, is therefore *equivalent* to $f(10^{g_1})>f(10^{g_2+1})$. The proved inputs give $R(1)\ge0.000000508024705$ and long-run upper bounds only for $g\gtrsim10^6$ (H4), nothing for short runs: narrow ranges are `Open`.

**Proposition 6.4 (long-run family; `Paper proof` on H3, H4 + `Finite certificate`).** The union of `1 0^g 1` over $1\le g<G_0$ has lower frequency $\ge f_{10}^--Q^+(H)/(G_0-H+1)$ with $f_{10}^-\ge0.000000508024705$, $Q^+(1\,217\,576)\le0.534029485533$. For $G_0=2^{22}$ this is $0.000000328623259$ (the Phase 39 value, reproduced); for $G_0=2^{30}$ it is $0.000000507526786$ and for $G_0=2^{40}$ it is $0.000000508024219$, within $4.9\times10^{-13}$ of the limit $f_{10}^-$: the cap $2^{22}$ cost about 35% of the available mass. (A single $g$ is not isolated. Pigeonhole over the $G_0-1$ values of $g$ gives, for each prefix length, some $g$ whose prefix count is at least $\mathrm{LB}/(G_0-1)$ of the prefix; since the maximizing $g$ may change along oscillating prefixes this yields only an **upper** frequency (a $\limsup$ along a subsequence of prefixes) of at least $\mathrm{LB}/(G_0-1)$ for some single $g$, not a lower frequency.)

**Proposition 6.5 (omission witnesses; `Finite certificate`).** There are `11`-free: 869, `101`-free: 1689 and `1001`-free: 2936 exact periodic laws (period $\le8$, entries $\le3$, mean $1$, unique genuine carries); in each family the cylinders $(0,0)$, $(1,0)$, $(0,1)$ with terminal carry $0$ all occur, so a uniform-phase mixture is a stationary law with every positive-cylinder input of Phase 39 and no occurrence of the word. These are witnesses against *cylinder-positivity inputs alone*; they are not CLT-compatible (Phase 39 §4.3 uses the same device).

## 7. Evidence classification and open problems

| Result | Label |
|---|---|
| Lemma 2.1, Lemma 2.3, Thm 2.2, shield lemma | `Paper proof`; exhaustive exact replay on 5780 (window, terminal carry) configurations |
| Arithmetic budget $W=100\,611\,103$, $\varepsilon\le0.006520274$ | `Finite certificate` on cited H2, H5 |
| Prop 3.1, Prop 3.2 | `Paper proof`; LP values and Markov kernels `Finite certificate` |
| Ladders (replayed widths $w\le3$), Thm 3.3 numbers, periodic extremals and mixtures | `Finite certificate` (exact simplex with duals, exact carries); no all-width lift |
| Thm 4.1, Cor 4.2, Prop 4.4 | `Paper proof`; instances and inventory `Finite certificate` |
| Prop 5.1 | `Paper proof`, replayed on 8188 binary words |
| Gap bounds and Thm 5.2 | `Paper proof` (assembly) + `Finite certificate` (exact numbers) on cited H3 |
| Props 6.1–6.5 | as marked in §6 |
| $\kappa$ vs $1/2$ for $E^*(2)$ | **`Open`** |

`Conditional`: none. `External input`: none beyond the cited repository inputs H1–H5. **`Open`**: (O1) $\kappa$ vs $1/2$; (O2) a bound on $z_h$ at $h\ll10^8$; (O3) a new mixed-word floor with slope $>1.016\times10^{-6}$; (O4) the two-singleton cylinder and narrow `1 0^g 1`; (O5) exactness of $\inf\kappa=\mathbb EF_4$ for supports $\ge\{0..4\}$ at $w=4$ and beyond; (O6) CLT-compatible, genuine-carry realisations of the LP-extremal laws.

## 8. Reproduction

`python -B scripts/phase40_critical_squarefree_sonnet.py` exits 0 in about one minute (standard library only; no Hail replay needed). It audits its own script-local AST (no float literals, no true division outside `fdiv`/`qdiv`, no unsafe calls, stdlib imports only; the audit does not cover the transitive import closure, whose `fractions.py` contains floating-point fallback paths that `int`/`Fraction` arithmetic here does not take), self-tests the exact simplex, replays the exhaustive finite identities (5780 (window, terminal carry) configurations, 8188 binary words, 8190 cyclic words, 8166 mixed cyclic words), the exact LP ladders with Markov-lift checks, the dither and hidden-Markov computations, the barrier inventory, the discrepancy assembly and the multi-one catalogs, and finishes by checking that its 80 summary strings occur as substrings of this note. That is an occurrence check of the listed strings, not a verification that every number printed in the note is replayed. Finite digit statistics never enter a theorem. Cross-model review is not independent human peer review.
