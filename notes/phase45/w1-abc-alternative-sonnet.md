# Phase 45 · W1-ABC-Alternative-Sonnet — an independent dynamical, analytic and combinatorial attack on Campaigns I and II

**Assignment.** `W1-ABC-Alternative-Sonnet` (`claude-sonnet-5-5`, effort high), Phase 45 Tracks A, B and C. Base commit `cb88f6c`. Companion verifier: [`scripts/phase45_abc_alternative_sonnet.py`](../../scripts/phase45_abc_alternative_sonnet.py) (exact `int`/`Fraction` arithmetic only, no runtime floats; 88 checks, exit 0).

**Epistemic statement.** Cross-provider AI review is **not** independent human peer review. Nothing below is **Kernel-verified** and nothing is a **Lean-supported paper proof**. Evidence labels: **Paper proof** (a proof in this note), **Conditional** (a proof from a stated, unproved hypothesis), **External input** (a cited published or Phase 44 result), **Finite certificate** (a bounded exact computation in the verifier, never a statement about the infinite expansion), **Open**. No benchmark status in `docs/benchmarks/` changes. Binary simple normality of $\ln 2$, the strict bound $D^+(\ln 2;2)<1$, hypothesis (Z) for $\ln 2$, and normality of the packet families $R_2,R_3$ all remain **Open**. Overlap with the sibling notes W1-AB and W1-C is acknowledged in §8; no novelty claim is made against them.

## 0. Summary of what is new

Phase 44 reduced first-order normality of $\ln 2$ to the *wrap duration* $W_N^\pm$ of the Taylor states. This note attacks that bottleneck with three methods that are different from direct carry recurrences.

| # | Result | Method | Label |
|---|---|---|---|
| T1.1 | Exact digit-sum identity $D_N=(b-1)(M_N-W_N)+G_N+b\,c_N-b\,r_N$ for any forced $b$-adic series | telescoping potential | Paper proof |
| P1.3 | Exact law $\sum_{n\le N}t_n=G_N-2X+2t_N$ (expected wrap duration in a uniform model equals the drift up to a constant) | telescoping | Paper proof |
| T2.2–2.4 | Wrap indicator is sandwiched between zero-blocks of length $\lceil\log_2(n+2)\rceil$ and $\lfloor\log_2(n+1)\rfloor$; the wraps of a run form an initial segment with clamped count bounds; wrap duration is the (clipped) total *excess* of zero runs over their logarithmic height | combinatorial | Paper proof (+ External input for the $O(N/\log N)$ form) |
| T3.1–3.3 | Hypothesis **(Z)** (no long constant runs of positive density) $\Rightarrow$ $W^\pm=o(N)$ (for the two logarithmic tails), $D^+<1$, and the liminf/limsup of $D_N/N$ equal those of $M_N/N$; $\mathrm{(Z)}\iff$ no atom at the fixed point $0$ for empirical limit measures $\iff$ a Wiener–Fejér condition | ergodic / Fourier | Paper proof; consequence for $\ln 2$ **Conditional** |
| T4.2, P4.3 | Exact Fejér majorant: wrap duration in a dyadic window $\le\frac{\pi^2}{4H}\sum_n K_H(u_n)$; doubling collapses frequencies to odd ones | Fourier | Paper proof |
| B1 (T4.4) | Weyl–van der Corput differencing maps $S_h\mapsto S_{h(2^k-1)}$; the absolute-value inequality with a common correlation bound **returns no better saving**, and the doubling relation alone is compatible with the fixed orbit $u_n\equiv0$ | exponential sums | Paper proof (scoped barrier) |
| B2 (§5) | Transfer-operator/BV $L^\infty$ decay fails for cylinder-density starting data at times $n<N$ | dynamics | Paper proof (lemmas); scope statement |
| T6.1–6.3 | $D^+<1\iff$ bounded mean run length; a finite irrationality exponent yields $R_N\ge\log_\nu N-O(1)$ runs, and the order $\Theta(\log N)$ is attained (coefficient not claimed sharp) in the class of digit strings obeying the dyadic-approximation run bound | combinatorial | Paper proof; **External input** for $\nu$ |
| T7.1 | Collective ledger $D(X)-\sum_iD(X_i)=(b-1)(-K_N-W+\sum_iW_i)+b(\cdots)=-(b-1)\sum_nC_n+bC_N$, with *no harmonic drift*, $K_N=\sum_n\kappa_n$ the integer-part defect and $C_n=\lfloor\sum_iu^{(i)}_n\rfloor\in[0,s]$ | telescoping | Paper proof |
| C7.2 | Simple normality of $X=A+R_1+R_2+R_3$ $\iff$ $K_N+W_N-\sum_iW_N^{(i)}=\tfrac s2N+o(N)$, given simply normal pieces | | Conditional |
| P7.4 | $U_1=2/3+2\alpha(3,5)$ has **no wraps**, exact gap sums of rational states, $M_{5^j-1}=(5^j-5)/2$, and exact digit sum $D=2M+G-3r$ | modular reflection | Paper proof |

The strongest single deliverable is the **single-hypothesis chain** of Theorem 3.3: one run-density hypothesis (Z), strictly weaker than normality (minimality is not claimed), simultaneously controls wrap duration, strict upper discrepancy, and reduces the first-order digit frequency to the mean Taylor state.

## 1. Notation and exact identities

Fix a base $b\ge2$, real coefficients $g_m\ge0$ with $X=\sum_{m\ge1}g_mb^{-m}\in[0,1)$ convergent. Put

```math
S_n=\sum_{m\le n}b^{n-m}g_m,\quad r_n=\{S_n\},\quad t_n=\sum_{j\ge1}b^{-j}g_{n+j},\quad G_N=\sum_{m\le N}g_m,
```

so $b^nX=S_n+t_n$. Let $u_n=\{b^nX\}$, $d_k=\lfloor b^kX\rfloor-b\lfloor b^{k-1}X\rfloor$ (floor digits, so $u_n=\sum_{i\ge1}d_{n+i}b^{-i}$ never ends in a constant $b-1$), $D_N=\sum_{k\le N}d_k$, $M_N=\sum_{n\le N}r_n$, and the carry $c_n=\lfloor r_n+t_n\rfloor=\lfloor b^nX\rfloor-\lfloor S_n\rfloor$, $W_N=\sum_{n\le N}c_n$ (the **wrap duration**). Also $u_n=r_n+t_n-c_n$.

For $x=\ln2$: $b=2$, $g_m=1/m$, $G_N=H_N$ the harmonic number, $S_n=R_n$ of Phase 44, $0<t_n<1/(n+1)$, and $c_n=c_n^+$. For $1-\ln2=\sum2^{-m}/(m(m+1))$ the same objects give $c_n=c_n^-$ and $v_n$ of Phase 44 (see [w1-arithmetic-balance-sol.md §2](../phase44/w1-arithmetic-balance-sol.md)).

**Theorem 1.1 (exact digit-sum identity). Paper proof.** For every $N\ge1$,

```math
D_N=(b-1)(M_N-W_N)+G_N+b\,c_N-b\,r_N .
```

*Proof.* Since $\lfloor b^nX\rfloor=\sum_{k\le n}d_kb^{n-k}$ (here $\lfloor X\rfloor=0$),

```math
(b-1)\sum_{n=1}^N\lfloor b^nX\rfloor=\sum_{k\le N}d_k\bigl(b^{N-k+1}-1\bigr)=b\lfloor b^NX\rfloor-D_N .
```

Also $\sum_{n=1}^NS_n=\sum_m g_m\frac{b^{N-m+1}-1}{b-1}$ for $m\le N$, i.e. $(b-1)\sum_{n\le N}S_n=bS_N-G_N$. Write $S_n=\lfloor b^nX\rfloor-c_n+r_n$ and sum:

```math
(b-1)\sum_nS_n=b\lfloor b^NX\rfloor-D_N-(b-1)W_N+(b-1)M_N .
```

Equate with $bS_N-G_N=b\lfloor b^NX\rfloor-b\,c_N+b\,r_N-G_N$. $\square$

*Finite certificate:* `Thm1 digit-sum identity` for $\ln 2$ and $1-\ln2$ (base 2, $N=300$), $\ln 2$ in base 3 ($N=160$), and $U_1$ in base 3 ($N=120$), all exact with certified digit enclosures.

**Corollary 1.2 ($\ln 2$). Paper proof.** $D_N=M_N-W_N+H_N+2c_N-2r_N$, so $D_N=M_N-W_N+\ln N+O(1)$. This is the closed form of Phase 44's state-sum identity, with the tail sum evaluated (Proposition 1.3). **Potential-function reading:** for the doubling map $d(u)=2u-Tu$, so the potential $V(u)=u$ telescopes the digit sum to the *Birkhoff sum of $V$*. Theorem 1.1 is the same telescope run along the *rational pseudo-orbit* $r_n$; the difference between the true and rational Birkhoff sums is exactly $-W_N+(\text{drift})$.

**Proposition 1.3 (wrap/drift conservation). Paper proof.** For $b=2$: $\sum_{n\le N}t_n=G_N-2X+2t_N$. For $\ln2$: $\sum_{n\le N}t_n=H_N-2\ln2+2t_N$.

*Proof.* $\sum_n t_n=\sum_n(2^nX-S_n)=(2^{N+1}-2)X-(2S_N-G_N)=2(2^NX-S_N)-2X+G_N$. $\square$

*Finite certificates:* the identity holds exactly (equality in `Fraction`) for the tails truncated at the absolute index $M=200$ with $X^{(M)}$ in place of $X$, $N=60$; for the true $\ln2$ the enclosures of both sides overlap with width $<2^{-100}$ (consistency, not an equality proof).

*Interpretation (random model only).* Suppose a random variable $u$ is uniform on $[0,1)$ and $0\le t_n<1$. Then $\mathbb E[1_{u<t_n}]=t_n$ by Lemma 2.1; uniform marginals suffice, independence is not needed for the expectation. Under that model $\mathbb E\,W_N=\sum_{n\le N}t_n=G_N-2X+2t_N$, so the expected wrap duration compensates the drift $G_N$ in $G_N-W_N$ up to a bounded term (for $\ln2$, $\mathbb EW_N=H_N-2\ln2+2t_N\approx\ln N-0.81$). The actual shifts $u_n=\{2^nX\}$ satisfy $u_{n+1}\equiv2u_n$, so they are neither independent nor uniform in this sense, and nothing is claimed here about the actual orbit or about other series representations. (Including $n=0$ in the sum would add $t_0=X$.)

**Proposition 1.4 (shadowing; bounded tails). Paper proof.** Suppose $(t_n)$ is bounded. (This holds for $\ln2$ and $1-\ln2$, where $0<t_n<1$, but it is a genuine hypothesis: convergence of $X=\sum g_mb^{-m}$ does not imply it. For $g_m=2^m/(4m^2)$ one has $X=\sum_{m\ge1}1/(4m^2)<1$ while $t_n\ge2^n/(4(n+1))$.) Then $t_{n+1}=2t_n-g_{n+1}$, and $(t_n)$ is the *unique bounded* real solution of this recursion: two solutions differ by $e_{n+1}=2e_n$, which is bounded only if $e\equiv0$. Hence, with $y_0=0$ (so $y_n=S_n$) and rational coefficients $g_m$, $X$ is the unique point that shadows the rational pseudo-orbit $y_{n+1}=2y_n+g_{n+1}$ within bounded error ($2^nX-y_n=t_n$), and every integer ambiguity in $u_n\equiv r_n+t_n$ is the carry $c_n$. A different $y_0$ changes the shadowed point by $y_0$. *Finite certificate:* exact, for the tails truncated at the absolute index $M=200$, $t^{(M)}_{n+1}=2t^{(M)}_n-1/(n+1)$ for $n<120$ (equality in `Fraction`), and enclosure-overlap consistency for the true $\ln2$ tails ($n<40$); the overlap is a consistency check, not an equality proof.

## 2. Wrap duration is a logarithmic-block counting problem

**Lemma 2.1 (threshold). Paper proof.** For every $n$, $c_n\ge1\iff u_n<t_n$.

*Proof.* $u_n<t_n\iff r_n+t_n-c_n<t_n\iff r_n<c_n$. If $c_n\ge1>r_n$ this holds; if $c_n\le0\le r_n$ it fails. $\square$

*Finite certificate:* for $n\le300$ and both tails, $u_n<t_n$ is decided from the certified digits $d_{n+1},\dots$ and the tail enclosure of the series, independently of the carry, and agrees with $c_n\ge1$ (the single exact tie $r_1=0$, where $u_1=t_1$ and $c_1=0$, is excluded).

So $W_N^+$ counts the times the true orbit of $\ln 2$ lies in the shrinking target $[0,t_n)$, $t_n\approx1/n$: a **shrinking-target problem** for the doubling map.

**Theorem 2.2 (block sandwich). Paper proof.** Let $b=2$ and suppose $1/P_n^-<t_n<1/P_n^+$ for positive integers $P_n^-\ge P_n^+$ (so $P_n^-$ is the larger). Put $k_n'=\lceil\log_2P_n^-\rceil$ and $k_n=\lfloor\log_2P_n^+\rfloor$. Then

* if $d_{n+1}=\dots=d_{n+k_n'}=0$ then $c_n\ge1$;
* if $c_n\ge1$ then $d_{n+1}=\dots=d_{n+k_n}=0$.

*Proof.* Zero digits give $u_n=2^{-k_n'}u_{n+k_n'}<2^{-k_n'}\le1/P_n^-<t_n$. Conversely $c_n\ge1$ gives $u_n<t_n<1/P_n^+\le2^{-k_n}$; a digit $d_{n+i}=1$ with $i\le k_n$ would give $u_n\ge2^{-i}\ge2^{-k_n}$. $\square$

**Corollary 2.3 ($\ln 2$ and $1-\ln2$). Paper proof.** By Jensen with weights $2^{-j}$ and mean index $n+2$ (convexity of $1/z$ and $1/(z(z+1))$) and a termwise bound,

```math
\tfrac1{n+2}<t_n<\tfrac1{n+1},\qquad \tfrac1{(n+2)(n+3)}<v_n<\tfrac1{(n+1)(n+2)} .
```

Hence

* $c_n^+=1$ forces a zero block of length $\lfloor\log_2(n+1)\rfloor$ after $n$, and a zero block of length $\lceil\log_2(n+2)\rceil$ forces $c_n^+=1$;
* $c_n^-=1$ forces a **one** block of length $\lfloor\log_2((n+1)(n+2))\rfloor$, and a one block of length $\lceil\log_2((n+2)(n+3))\rceil$ forces $c_n^-=1$ (digits of $1-\ln2$ are complements).

So positive wraps absorb zero runs of height $\log_2n$, negative wraps absorb one runs of height $2\log_2 n$. With $\Lambda^+_N(s)=\#\{n\le N:d_{n+1}=\dots=d_{n+\lfloor\log_2n\rfloor+s}=0\}$, and since $\lceil\log_2(n+2)\rceil\le\lfloor\log_2n\rfloor+2$ and $\lfloor\log_2(n+1)\rfloor\ge\lfloor\log_2n\rfloor$,

```math
\Lambda^+_N(2)\le W_N^+\le\Lambda^+_N(0).
```

*Finite certificates:* the Jensen bounds (certified enclosures, $n<80$), the block sandwich for $n\le300$ (for $\ln 2$: $4\le W=5\le8$), and $\lceil\log_2(n+2)\rceil-\lfloor\log_2(n+1)\rfloor\in\{1,2\}$ for $n<5000$. These are finite measurements; they say nothing about the density of long runs.

**Theorem 2.4 (run formula). Paper proof.** Take the tail sequence $t_n$ of $\ln2$, with $P^-_n=n+2$, $P^+_n=n+1$, or the tail $v_n$ of $1-\ln2$, with $P^-_n=(n+2)(n+3)$, $P^+_n=(n+1)(n+2)$ (Corollary 2.3); both $P^\pm$ are nondecreasing and both tail sequences are termwise decreasing ($t_n=\sum_{j\ge1}2^{-j}/(n+j)>t_{n+1}$, and likewise $v_n$). Let the digits $p+1,\dots,e$ ($e=p+L$, $p\ge1$) of the expansion form a maximal zero run, so $d_p=d_{e+1}=1$. Then every wrap time lies in some such run, the wraps in the run form an initial segment $\{p,\dots,p+\lambda-1\}$, and with $\lambda$ their number

```math
\bigl(L-\lceil\log_2P^-_{e-1}\rceil+1\bigr)^+\le\lambda\le\bigl(L-\lfloor\log_2P^+_p\rfloor+1\bigr)^+ .
```

These imply the weaker forms $\bigl(L-\log_2P^-_{e-1}\bigr)^+\le\lambda\le\bigl(L-\log_2P^+_p+2\bigr)^+$; for $\ln2$ one has $P^-_{e-1}=e+1$, $P^+_p=p+1$. Negative wraps of $\ln2$ are the wraps of $1-\ln2$, i.e. its zero runs, which are the one runs of $\ln2$.

*Proof.* A wrap at $n\ge1$ forces $d_{n+1}=0$ (Corollary 2.3, $\lfloor\log_2P^+_n\rfloor\ge1$), so $p\le n\le e-1$ for the run containing digit $n+1$, and $e-n$ is the number of zeros after $n$. *Initial segment:* if $n$ wraps and $p\le n'<n$, the digits $n'+1,\dots,n$ are zeros of the run, so $u_{n'}=2^{n'-n}u_n\le u_n<t_n<t_{n'}$ (the distance to $0$ shrinks and the tail grows), hence $c_{n'}\ge1$ by Lemma 2.1. (For the one-run version use $1-u_{n'}=2^{n'-n}(1-u_n)$ and the decreasing $v_n$.) *Lower count:* if $p\le n\le e-\lceil\log_2P^-_{e-1}\rceil$ then $e-n\ge\lceil\log_2P^-_{e-1}\rceil\ge\lceil\log_2P^-_n\rceil$, so $n$ wraps by Theorem 2.2; this gives $L-\lceil\log_2P^-_{e-1}\rceil+1$ wraps when that number is positive. *Upper count:* if $n$ wraps then $e-n\ge\lfloor\log_2P^+_n\rfloor\ge\lfloor\log_2P^+_p\rfloor$, so $n\le e-\lfloor\log_2P^+_p\rfloor$ and $\lambda\le L-\lfloor\log_2P^+_p\rfloor+1$. Both counts are clamped at $0$ (a run too short to contain a wrap contributes $0$). The weak forms follow from $\lceil x\rceil<x+1$ and $\lfloor y\rfloor>y-1$. $\square$

The expansion of $\ln2$ begins with $1$, so every zero run has $p\ge1$; the expansion of $1-\ln2$ begins with $0$, and its initial zero run (digit 1) has $e=1$ and contains no wrap time $n\ge1$, so it contributes $0$.

*Finite certificate:* the clamped bounds, both weak forms (in integers: $2^{L-\lambda}\le P^-_{e-1}$ and $\lambda=0$ or $2^{L-\lambda+2}\ge P^+_p$) and the initial-segment property for all 73 complete zero runs of the first 300 digits of $\ln2$ (3 contain wraps) and all 72 of $1-\ln 2$ (none); the termwise decrease of $t_n$ and $v_n$ for $n<80$ (certified enclosures).

**Corollary 2.5 (wrap duration = clipped run excess). Paper proof, External input.** *Constants.* Marcovecchio (**External input**: *The Rhin–Viola method for $\log2$*, Acta Arith. 139 (2009)) gives $\mu(\ln2)<3.57455391$. Fix $\nu=3.5746$ (so $\nu<4$); there is $c\in(0,1]$ with $|\ln2-a/q|\ge c\,q^{-\nu}$ for all rationals $a/q$ (shrink $c$ to cover the finitely many small denominators). By Theorem 6.2 every maximal constant run of digits $p+1,\dots,e$ ($p\ge1$) satisfies $e<\nu p+\log_2(1/c)$. Since $\nu<4$, once $p\ge p_0$ we have $(e+1)/(p+1)<4$ and $(e+2)/(p+2)<4$, so $\log_2(P^-_{e-1}/P^+_p)<4$ for both logarithmic tails ($<2$ for $\ln2$ itself). The runs with $p<p_0$ are finitely many and each has bounded length: they cost $O(1)$ in total.

*Clipped formula.* For a zero run with $p\le N$ put $x=\bigl(L-\log_2P^+_p\bigr)^+$ and $\eta_N=\min(x,\,N-p+1)$. The number of wraps at shifts $n\le N$ in the run is $\lambda_N=\min(\lambda,N-p+1)$, because the wraps form an initial segment (Theorem 2.4); this includes a run straddling $N$, whose included start $n=N$ may contribute one wrap. By Theorem 2.4 and the display above, $|\lambda-x|\le4$ for $p\ge p_0$, hence $|\lambda_N-\eta_N|\le4$ ($\min(\cdot,A)$ is 1-Lipschitz). The error is nonzero only if $\lambda\ge1$ or $x>0$, which forces $L\ge\lfloor\log_2P^+_p\rfloor\ge\lfloor\log_2(p+1)\rfloor$. Runs with $p<\sqrt N$ number at most $\sqrt N$; runs with $p\ge\sqrt N$ that can err have $L\ge\lfloor\tfrac12\log_2N\rfloor$, are disjoint, and number at most $N/\lfloor\tfrac12\log_2N\rfloor+1$. Therefore, **for every $N$**,

```math
W_N^+=\sum_{\text{zero runs with }p_i\le N}\min\Bigl(\bigl(L_i-\log_2P^+_{p_i}\bigr)^+,\ N-p_i+1\Bigr)+O\!\left(\frac N{\log N}\right),
```

and likewise $W_N^-$ from the one runs of $\ln2$ (the zero runs of $1-\ln2$, threshold $\log_2P^+_p=2\log_2p+O(1/p)$). Omitting the clipping, or omitting a straddling run, is not allowed: under the run-end bound alone a straddling run can carry order $N$ of the sum. **Hence $W_N^\pm=o(N)$ iff the clipped total logarithmic excess of constant runs has density zero.** (An equivalent formulation uses the unclipped formula along transition times and monotonicity with a next transition at $O(N)$.) This explains *why* wrap duration is the bottleneck: it is not a statement about the number of runs (Phase 44 already gives $O(N/\log N)$ starts) but about the total length of the rare long ones.

## 3. A single sufficient hypothesis (Z)

For $k\ge1$ let $B_k(N)=\#\{n<N:d_{n+1}=\dots=d_{n+k}\}$ (constant $k$-blocks, either symbol) and $Z_k=\limsup_NB_k(N)/N$. Then $Z_k$ is nonincreasing in $k$. **Hypothesis (Z):** $Z_k\to0$.

**Theorem 3.1. Paper proof.** (a) Full binary normality implies (Z), with $Z_k=2^{1-k}$.

(b) (Z) implies $W_N^\pm=o(N)$ (both signs) for the two logarithmic tails of $\ln2$ and $1-\ln2$; see the scope remark after the proof.

(c) (Z) implies $D^+(x;2)\le1-\min\bigl(\tfrac14,\tfrac{1-Z_k}{2(k-1)}\bigr)<1$ for every $k\ge2$ with $Z_k<1$.

(d) (Z) holds iff every weak-* limit point $\mu$ of the empirical measures $\mu_N=\frac1N\sum_{n<N}\delta_{u_n}$ on $\mathbb R/\mathbb Z$ satisfies $\mu(\{0\})=0$.

*Proof.* (a) Two words of probability $2^{-k}$.

(b) By Corollary 2.3, $c_n^+=1\Rightarrow$ a zero block of length $\lfloor\log_2(n+1)\rfloor\ge k$ once $n\ge2^k-1$, and $c_n^-=1\Rightarrow$ a one block of length $\lfloor\log_2((n+1)(n+2))\rfloor\ge k$ likewise. So $W_N^++W_N^-\le2^k+B_k(N)$ for every $k$.

(c) A transition shift is $j$ with $d_{j+1}\ne d_{j+2}$, equivalently $u_j\in[1/4,3/4)$ (the first two binary digits of $u_j$ differ). A nonconstant $k$-block $d_{n+1..n+k}$ contains a transition shift in $[n,n+k-2]$, and each transition shift lies in at most $k-1$ such windows. So $N-B_k(N)\le(k-1)\,T(N+k)$ with $T$ the transition count, giving $\liminf_NT(N)/N\ge(1-Z_k)/(k-1)$. Then apply the Phase 44 equivalence $D^+<1\iff\liminf t_N>0$ and its bound $D^+\le1-\min(1/4,\liminf t_N/2)$ (**External input** from the [Phase 44 intrinsic note, subsection on strict discrepancy](../phase44/w1-classical-intrinsic-sol.md#a-single-explicit-arithmetic-theorem-suffices-for-strict-discrepancy)).

(d) A $k$-block is constant iff $u_n\in A_k=[-2^{-k},2^{-k})$ (zeros: $u_n<2^{-k}$; ones: $u_n\ge1-2^{-k}$), so $B_k(N)=N\mu_N(A_k)$. Let $O_k\subset A_k\subset F_k$ be the open and closed arcs of radius $2^{-k}$. ($\Rightarrow$) If $\mu_{N_i}\to\mu$: $\mu(\{0\})\le\mu(O_k)\le\liminf\mu_{N_i}(O_k)\le Z_k\to0$. ($\Leftarrow$) If (Z) fails, $Z_k\downarrow\delta>0$; choose $N_k\uparrow\infty$ with $\mu_{N_k}(A_k)\ge\delta/2$ and a convergent subsequence $\mu_{N_k}\to\mu$. For fixed $j$ and $k\ge j$, $A_k\subset F_j$, so $\mu(F_j)\ge\limsup\mu_{N_k}(F_j)\ge\delta/2$; hence $\mu(\{0\})=\lim_j\mu(F_j)\ge\delta/2$. $\square$

*Scope of (b).* The implication uses only that a wrap forces a zero block ($u_n<t_n<2^{-k}$ for $n$ large when $t_n\to0$). It therefore holds for the two logarithmic tails and for each native binary piece $X_i$ with $0\le g^{(i)}_m\le g_m$ (termwise $t^{(i)}_n\le t_n\to0$), but it **fails for arbitrary convergent forcings** of §1. For a normal $X=0.d_1d_2\ldots$ take $g_1=0$, $g_{n+1}=2d_n$: then $\sum g_m2^{-m}=X$, $S_n=\lfloor2^nX\rfloor-d_n$, so $r_n=0$, $c_n=d_n$, and $W_N/N\to1/2$ although (Z) holds.

*Finite certificates:* the covering inequality $N-\#\{\text{constant }k\text{-blocks}\}\le(k-1)\,T(N+k-2)$ on 40 pseudorandom words for $k\in\{2,3,5,8\}$ and on the first 300 digits of $\ln2$ for $k=3,5,8$ (here $T(m)$ counts transition shifts $0\le j<m$); $u_n\in[1/4,3/4)\iff d_{n+1}\ne d_{n+2}$ for $n<300$.

**Theorem 3.2 (dynamical and Fourier forms of (Z)). Paper proof.** Every limit point $\mu$ above is invariant under $T(u)=2u\bmod1$, because $|\mu_N(f\circ T)-\mu_N(f)|\le2\|f\|_\infty/N$. The only fixed point of $T$ is $0$, so $\mu(\{0\})$ is exactly the weight of the ergodic component $\delta_0$: **(Z) says no empirical limit measure puts positive weight on the fixed point $0$** ("no escape of mass to the fixed point"). With $\hat\mu(h)=\int e(hu)\,d\mu$, invariance gives $\hat\mu(2h)=\hat\mu(h)$, and by Fejér–Wiener

```math
\mu(\{0\})=\lim_{H\to\infty}\frac1H\sum_{|h|<H}\Bigl(1-\frac{|h|}H\Bigr)\hat\mu(h)=\lim_{H\to\infty}\frac1H\Bigl(1+2\sum_{o\ \mathrm{odd}<H}w_H(o)\,\mathrm{Re}\,\hat\mu(o)\Bigr),
```

where $w_H(o)=\sum_{j\ge0,\ 2^jo<H}(1-2^jo/H)$. (Fejér: $\frac1HK_H(u)=H^{-2}(\sin\pi Hu/\sin\pi u)^2\le1$ and $\to0$ off $0$ uniformly away from $0$, so dominated convergence applies.) *Finite certificate:* `doubling-invariance collapses Fejer weights onto odd frequencies` (exact, $H\in\{5,16,33,64,100\}$). $\square$

**Theorem 3.3 (consequence chain for $\ln2$). Conditional.** If $\ln2$ satisfies (Z), then (i) $W_N^\pm=o(N)$, (ii) $D^+(\ln2;2)<1$ with the explicit bound of Theorem 3.1(c), and (iii) by Corollary 1.2 and $H_N=O(\log N)$,

```math
\liminf_N\frac{D_N}N=\liminf_N\frac{M_N}N,\qquad\limsup_N\frac{D_N}N=\limsup_N\frac{M_N}N .
```

So under (Z), simple normality of $\ln 2$ ($D_N/N\to1/2$) is **equivalent** to $M_N/N\to1/2$ (the two sequences have the same liminf and limsup; neither limit need be assumed to exist). *Proof.* Theorem 3.1(b),(c) and $D_N=M_N-W_N+H_N+O(1)$. $\square$

*Status of (Z) for $\ln2$:* **Open.** It is implied by binary normality; it is not proved for $\ln2$, and (Z) is not claimed to be the weakest hypothesis of its kind (no minimality is proved). The point of (Z) is that it replaces the three separate obstacles of Phase 44 (wrap duration, strict discrepancy, first-order frequency) by one transparent hypothesis on constant runs.

**Proposition 3.4 (independence of (Z) from simple normality). Paper proof.** (Z) does not imply simple normality: $0.\overline{001}_2=1/7$ has runs $\le2$ and one-frequency $1/3$. Simple normality does not imply (Z): for the word $0^11^10^21^2\cdots$ (Phase 44's example, [A2.3](../phase44/w1-arithmetic-balance-sol.md)) an incomplete pair costs $O(\sqrt N)$ in digit imbalance, so $|2D_N-N|=O(\sqrt N)$; and for fixed $k$ only $O(k\sqrt N)$ starts lie within $k-1$ places of a run end (there are $O(\sqrt N)$ transitions), so all but $O(k\sqrt N)$ of the first $N$ starts begin a constant $k$-block and $Z_k=1$. *Finite certificates:* both witnesses ($N=20000$: $|2D_N-N|\le286$, runs $\ge100$; $\#$transitions $\le2\sqrt N+4$ and $\#$non-constant $k$-blocks $\le(k-1)\#$transitions for $k=8,40$). So (Z) and simple normality are complementary pieces, and Theorem 3.3 isolates exactly the piece that is *not* the frequency statement.

## 4. Fourier and exponential-sum analysis

Write $S_h(I)=\sum_{n\in I}e(hu_n)$.

**Theorem 4.1 (exact block counting by the discrete Fourier transform). Paper proof.** For $\ell\ge1$ let $B_n=\lfloor2^\ell u_n\rfloor\in\mathbb Z/2^\ell$ and $S^{(\ell)}_h(I)=\sum_{n\in I}e(hB_n/2^\ell)$. Then for each word value $w$ (as an integer),

```math
\#\{n\in I:B_n=w\}=2^{-\ell}\sum_{h\bmod2^\ell}e(-hw/2^\ell)S_h^{(\ell)}(I),\qquad
\sum_w\#\{\cdot\}^2=2^{-\ell}\sum_h|S_h^{(\ell)}(I)|^2 .
```

This is Fourier inversion and Parseval on $\mathbb Z/2^\ell$; in particular $\#\{\text{zero }\ell\text{-blocks}\}=2^{-\ell}\sum_hS_h^{(\ell)}$. *Finite certificate:* both identities verified *exactly in $\mathbb Z[\zeta_{2^\ell}]$* on the first 250 windows of $\ln2$ for $\ell=2,3,4$ (e.g. $\sum_h S_h=2^\ell\cdot216$ for $\ell=3$).

The identity shows what the Fourier route needs. Since $\#\{\text{zero }\ell\text{-blocks}\}=2^{-\ell}\bigl(|I|+\sum_{h\ne0}S_h^{(\ell)}(I)\bigr)\le|I|2^{-\ell}+\max_{h\not\equiv0}|S_h^{(\ell)}(I)|$ (the term $2^{-\ell}$ must not be dropped), a bound $\max_{h\not\equiv0\ (2^\ell)}|S^{(\ell)}_h(I)|=O(\sqrt{|I|})$, or even $o(|I|)$, uniform over the nonzero frequencies, gives a zero-block count $|I|2^{-\ell}+o(|I|)=o(|I|)$ when $2^\ell\to\infty$. Full frequency control is therefore one sufficient route, not a necessary one: a zero $\ell$-block is also a zero $\ell_0$-block for every $\ell_0\le\ell$, so a fixed shorter zero cylinder (hypothesis (Z)) already bounds the growing cylinder. The verifier checks inversion at $w=0$ and Parseval, exactly.

**Theorem 4.2 (Fejér majorant for wrap duration). Paper proof.** Let $H\ge1$ be an integer and $K_H(u)=\sum_{|h|<H}(1-|h|/H)e(hu)=H^{-1}\sin^2(\pi Hu)/\sin^2(\pi u)\ge0$, with $K_H(0)=H$ (the limit value). Then $K_H(u)\ge4H/\pi^2$ for $\|u\|\le1/(2H)$. Consequently, for an integer $M\ge1$, the dyadic window $I=(M,2M]$ and $H=\lfloor(M+1)/2\rfloor\ge1$,

```math
(W^++W^-)(I)\ \le\ \frac{\pi^2}{4H}\sum_{n\in I}K_H(u_n)=\frac{\pi^2}{4H}\Bigl(M+2\sum_{h=1}^{H-1}\Bigl(1-\frac hH\Bigr)\mathrm{Re}\,S_h(I)\Bigr).
```

*Proof.* For $0<|u|\le1/(2H)$, $|\sin\pi Hu|\ge2H|u|$ (concavity of $\sin\pi y$ on $[0,\tfrac12]$) and $|\sin\pi u|\le\pi|u|$, so $K_H(u)\ge4H/\pi^2$; at $u=0$, $K_H(0)=H\ge4H/\pi^2$. A positive wrap has $u_n<t_n<1/(n+1)$, a negative wrap $1-u_n<v_n<1/((n+1)(n+2))$; since $2H\le M+1<n+1$ both give $\|u_n\|<1/(2H)$ for $n>M$. A positive and a negative wrap cannot occur at the same $n$ (they would need $u_n<1/2$ and $u_n>1/2$), so the indicators are disjoint. $\square$

*Finite certificate:* the kernel identity $K_H(u)=H^{-1}|\sum_{j<H}e(ju)|^2$, exact in $\mathbb Q(\zeta_{16})$ for $H\le9$ and all $u\in\frac1{16}\mathbb Z$ (the analytic bound itself is calculus).

Since $0\le\sum_{n\in I}K_H(u_n)\le HM$, the right-hand side is at most $\pi^2M/4$ and the estimate is already trivial (no better than $M$) as soon as the normalized kernel mean $(HM)^{-1}\sum_{n\in I}K_H(u_n)$ exceeds $4/\pi^2$, for instance when all sampled phases are nonzero and close to $0$. A wrap duration $o(M)$ in the window follows once the normalized kernel mean tends to $0$: **the Fejér mean of the empirical Fourier coefficients at scale $H\asymp M$ must vanish.** This is the *growing-scale* Wiener test.

*Relation to (Z).* (Z) implies the growing-scale test. Fix $k\ge2$ and put $\delta=2^{-k}$. A window count is bounded by the prefix count at $2M+1$, so at most $(Z_k+o(1))\,2M$ points of $(M,2M]$ satisfy $\|u_n\|<\delta$ (such $u_n$ lie in the constant-block arc $A_k$); for the others $K_H(u)/H\le1/(H^2\sin^2\pi\delta)\le1/(4H^2\delta^2)$. With $H\asymp M$ the normalized mean has limsup at most $2Z_k$ for every $k$, hence tends to $0$. The converse fails, so the growing-scale test is strictly weaker than (Z): in the W1-AB stages $(0^k1^k)^{2^{k^2}}$ ([W1-AB, Barrier 2.2](w1-ab-wrap-recurrence-sol.md)) $Z_j=1$ for every fixed $j$, so (Z) fails, yet in stage $k$ every state has $\|u_n\|\ge2^{-k-1}$ and stage $k$ starts after $2^{(k-1)^2}$ positions. A dyadic window that meets stage $k$ therefore has $H\asymp M\gg2^{k^2/2}$ and $K_H(u_n)/H\le1/(4H^2\|u_n\|^2)\le4^{k}/H^2\to0$ uniformly on late windows. The implication from (Z) to sublinear wraps (Theorem 3.1(b)) alone does not give this comparison.

**Proposition 4.3 (2-adic collapse to odd frequencies). Paper proof.** $u_{n+1}\equiv2u_n\pmod1$ gives $S_{2h}(I)=S_h(I+1)$ exactly, so $|S_{2h}(I)-S_h(I)|\le|I\,\triangle\,(I+1)|$, which is $2$ for a window of consecutive integers, and (regrouping over $1\le h<H$)

```math
\sum_{h<H}\Bigl(1-\frac hH\Bigr)S_h(I)=\sum_{o\ \mathrm{odd}<H}\ \sum_{j\ge0,\ 2^jo<H}\Bigl(1-\frac{2^jo}H\Bigr)S_o(I+j).
```

Hence the Fourier problem lives on the $\approx H/2$ **odd** frequencies. *Finite certificate:* the regrouping identity itself, with its shifted windows $S_o(I+j)$, holds exactly in the group ring $\mathbb Z[x]/(x^m-1)$ for the doubling orbits $a_{n+1}=2a_n\bmod m$ ($m=101,127$; $H=9,16,33$) and $S_{2h}(I)=S_h(I+1)$ there; the identity fails for the tripling orbit $3^n\bmod101$ (a control showing the doubling relation is used). The weight identity of Theorem 3.2 is checked separately on synthetic coefficients.

**Theorem 4.4 / Barrier B1 (Weyl–van der Corput closure, scoped). Paper proof.**

(i) *Exact differencing identity.* $u_{n+k}=2^ku_n-\lfloor2^ku_n\rfloor$, so $e(h(u_{n+k}-u_n))=e(h(2^k-1)u_n)$. Thus, up to a complex-conjugation convention, the lag-$k$ van der Corput correlation $\sum_ne(hu_{n+k})\overline{e(hu_n)}$ over the first $N-k$ shifts of a window is $S_{h(2^k-1)}$ of that subwindow; for $k=1$ it returns $S_h$ itself. The frequency set $\mathbb N$ is closed under $h\mapsto h(2^k-1)$ and *frequencies only grow*. (Contrast polynomial phases, where differencing lowers the degree and terminates.) This identity is elementary and carries no finite certificate.

(ii) *No improvement from absolute values and a common bound.* Let $1\le H'\le N$ and $0\le\varepsilon\le1$, and suppose $|S_{h'}(J)|\le\varepsilon|J|$ for all $h'\in\{h(2^k-1):1\le k<H'\}$ and all subwindows $J$ of $I$, $|I|=N$. The van der Corput inequality (Kuipers–Niederreiter, *Uniform Distribution of Sequences*, Ch. 1, Lemma 3.1; **External input**) with $|z_n|=1$, followed by $\mathrm{Re}\le|\cdot|$, gives

```math
|S_h(I)|^2\le\frac{N+H'-1}{H'}\Bigl(N+2\sum_{k=1}^{H'-1}\Bigl(1-\frac k{H'}\Bigr)\bigl|S_{h(2^k-1)}\bigr|\Bigr)\le\frac{N+H'-1}{H'}N\bigl(1+(H'-1)\varepsilon\bigr).
```

Divide by $N^2$ and let $N\to\infty$ with $H'$ fixed; the limiting bound for $|S_h|^2/N^2$ is

```math
\frac{1+(H'-1)\varepsilon}{H'}=\varepsilon+\frac{1-\varepsilon}{H'}=\varepsilon^2+(1-\varepsilon)\Bigl(\varepsilon+\frac1{H'}\Bigr)\ \ge\ \varepsilon^2 .
```

So the bound produced for $|S_h|$ is at least $\sqrt\varepsilon\ge\varepsilon$, **never smaller** than the bound supplied at the frequencies $h(2^k-1)$ (it tends to $\sqrt\varepsilon$ as $H'\to\infty$). This proves non-improvement *under that substitution*, including the $k=1$ self-correlation. Other uses of signed correlations, unequal bounds, or additional structure are outside this calculation. $\square$

(iii) *The doubling relation alone permits no saving.* The fixed orbit $u_n\equiv0$ satisfies $u_{n+1}\equiv2u_n\pmod1$ and has $|S_h(I)|=|I|$ for every $h$ and window $I$. Hence no uniform saving $\varepsilon<1$ can be derived from the relation $u_{n+1}\equiv2u_n$ alone; any proof of cancellation in $\sum e(hu_n)$ for $\ln2$ must inject arithmetic information about $u_n$ (for example the odd-denominator Taylor states) at some stage.

*Finite certificates:* the algebraic identity above in exact rationals ($1\le H'<60$, $\varepsilon=i/20$); $u_n=0$ satisfies the doubling relation with $S_h=|I|$ ($h<30$).

*Scope.* B1 excludes only the vdC step with absolute values and a common correlation bound (and, by (iii), arguments that use nothing beyond $u_{n+1}\equiv2u_n$). It does not exclude methods that use the arithmetic of $S_n$ (e.g. Phase 44's recurrence), signed or unequal correlation bounds, nor large-sieve or bilinear methods for which no closed-system obstruction is claimed here.

## 5. Dynamical viewpoint: skew products and transfer operators

The pair $(r_n,n)$ evolves by the non-autonomous skew product $y\mapsto2y+g_{n+1}\pmod1$; each fibre map is translation after doubling and preserves Lebesgue measure. Its transfer operator is $\tau_{g_{n+1}}\mathcal L$ with $\mathcal Lf(x)=\frac12\bigl(f(x/2)+f((x+1)/2)\bigr)$.

**Lemma 5.1 (Lasota–Yorke, constant $1/2$). Paper proof.** $\mathrm{Var}(\mathcal Lf)\le\frac12\mathrm{Var}(f)$ and $\|\mathcal L^nf-\int f\|_{L^\infty}\le2^{-n}\mathrm{Var}(f)$. (The two inverse branches give $\mathrm{Var}[x\mapsto f(x/2)]=\mathrm{Var}_{[0,1/2]}f$ and similarly for the other, whose sum is at most $\mathrm{Var}f$; with the factor $\tfrac12$ this proves the first claim. For the second, a BV step function can skip its mean, so bound the *essential* deviation by (essential supremum of $g$) $-$ (essential infimum of $g$) $\le\mathrm{Var}\,g$: the mean lies between the essential infimum and supremum. The translated fibre operators $\tau_{g}\mathcal L$ are controlled in the *periodic* variation on $\mathbb R/\mathbb Z$, which translation modulo $1$ preserves.) *Finite certificate:* 60 random 64-cell step functions (finite instances of the first claim).

**Lemma 5.2 (no $L^\infty$ decay at the cylinder scale). Paper proof.** Let $J$ be a cylinder of length $2^{-N}$. Then $\mathcal L^n(2^N\mathbf 1_J)=2^{N-n}\mathbf 1_{T^nJ}$ for $n\le N$, a density of height $2^{N-n}$ on $T^nJ$ and $0$ elsewhere. For $n<N$ the deviation on the support is $2^{N-n}-1\ge1$ and dominates the off-support deviation $1$, so $\|\mathcal L^n(2^N\mathbf 1_J)-1\|_\infty=2^{N-n}-1$; at $n=N$ the density is uniform. Hence uniform $L^\infty$ decay fails for these starting densities before depth $N$. *Finite certificate:* exact for $N=7$.

**Barrier B2. Paper proof (lemmas); scope statement (consequence).** The Birkhoff sum of the first $N$ digits of $x$ is a function of the single cylinder of length $2^{-N}$ containing $x$, and by Lemma 5.2 transfer-operator estimates give no uniform decay at that scale for such starting densities. Hoeffding-type counting under Lebesgue measure shows that all but a fraction $\le2e^{-\lambda^2/(2N)}$ of the $2^N$ binary prefixes satisfy $|2D_N-N|<\lambda$ (for $N=64$: $\Pr[|2D-N|\ge24]<1/100$ yet nonzero, an exact binomial tail checked as a *Finite certificate*). That count concerns exceptional prefixes under Lebesgue measure and identifies nothing about the prefix of $\ln2$. The scope statement is: arguments that use only (i) expansion, (ii) BV-mixing of $\mathcal L$, (iii) Lebesgue-typical statistics treat all cylinders alike and therefore do not by themselves single out the specific constant $\ln 2$; we claim no theorem beyond Lemmas 5.1–5.2 and the counting statement. The role of the exact identities of §1–2 is to translate such statements into arithmetic statements about the odd-denominator states $r_n$ that *are* specific to $\ln2$.

## 6. Combinatorial analysis: runs, transitions and the dyadic-approximation barrier

**Proposition 6.1 ($D^+<1\iff$ bounded mean run length). Paper proof.** Let $R_N$ be the number of maximal constant runs in the first $N$ digits of $x$. With $T(m)=\#\{0\le j<m:d_{j+1}\ne d_{j+2}\}$ the number of transition shifts $0,\dots,m-1$, the exact relation is $R_N=1+T(N-1)$, and $D^+(x;2)<1\iff\liminf_NR_N/N>0\iff\limsup_NN/R_N<\infty$. *Proof.* Transition shifts are the $j$ with $u_j\in[1/4,3/4)$ (Theorem 3.1(c)); apply the [Phase 44 criterion](../phase44/w1-classical-intrinsic-sol.md#a-single-explicit-arithmetic-theorem-suffices-for-strict-discrepancy) ($D^+<1\iff\liminf t_N>0$). $\square$ *Finite certificate:* the equivalence $u_n\in[1/4,3/4)\iff d_{n+1}\ne d_{n+2}$ for $n<300$, and $R_{N+1}=1+T(N)$ on the first $301$ digits. *(Finite measurement only:)* 146 transitions among the shifts $0,\dots,299$, i.e. 147 runs in the first 301 digits of $\ln2$, mean run length $301/147=43/21$.

**Theorem 6.2 (the only digit-level consequence of dyadic approximation). Paper proof; External input for $\nu$.** Let $x$ be irrational with $|x-a/q|\ge c\,q^{-\nu}$ for all rationals $a/q$, where $0<c\le1$. If digits $p+1,\dots,p+L$ of $x$ are a maximal constant run, then $L<(\nu-1)p+\log_2(1/c)$, i.e. the run ends at $e=p+L<\nu p+\log_2(1/c)$.

*Proof.* If the run is zeros, $p'=\lfloor2^px\rfloor$ gives $0<x-p'/2^p=2^{-p}u_p<2^{-p-L}$ (strict because $u_p=2^{-L}u_{p+L}$ with $u_{p+L}<1$). If it is ones, $(p'+1)/2^p-x=2^{-p}(1-u_p)<2^{-p-L}$ likewise. In either case the reduced fraction $a/q$ of the dyadic rational has $q\le2^p$ and lies within $2^{-p-L}$ of $x$, so $c\,2^{-p\nu}\le c\,q^{-\nu}\le|x-a/q|<2^{-p-L}$. $\square$ For $\ln2$ one may take $\nu=3.5746$ (Marcovecchio's $\mu(\ln2)<3.57455391$, **External input**) with a constant $c=c(\nu)\in(0,1]$ obtained by shrinking over the finitely many small denominators.

**Theorem 6.3 / Barrier B3 (order of run information). Paper proof.** Let transition positions of a binary word be $p_1<p_2<\cdots$, with the run bound $p_{i+1}-p_i\le(\nu-1)p_i+C$ for some $\nu>1$ (the initial run is absorbed in the constants). Then $p_{i+1}\le\nu p_i+C$; with $q_i=p_i+C/(\nu-1)$ this reads $q_{i+1}\le\nu q_i$, so $p_i\le\nu^{i-1}(p_1+C/(\nu-1))$ and the transition count satisfies $T(N)\ge\log_\nu N-O_{\nu,C,p_1}(1)$; the additive term is kept. The order $\Theta(\log N)$ is **attained** in the class of words obeying the run bound: the word with ones exactly at the positions $3^k$ ($\nu=3$) satisfies it ($3^{k+1}-3^k-1<2\cdot3^k$), has $2\log_3N+O(1)$ transitions up to $N=3^K$ (so the order, but not the constant $\log_\nu$ coefficient, is shown sharp), and transition density $\to0$ (so $D^+=1$ for the real number it defines, $\sum2^{-3^k}$, by Phase 44). In the growing zero-block test of Corollary 2.3, the $1$ at $3^k$ spoils the $\Theta(k)$ starts $n\in[3^k-k,3^k-1]$ (those with a $1$ among digits $n+1,\dots,n+\lfloor\log_2n\rfloor+2$), and these sets are disjoint for large $k$; so there are $\Theta((\log N)^2)$ bad shifts along $N=3^K$ and at most $O((\log N)^2)$ in general. The good fraction still tends to $1$, i.e. $\Lambda^+_N(2)/N\to1$ (which would force $W^+_N/N\to1$ for any series whose tails obey $t_n>1/(n+2)$). *Finite certificates:* the run bound for 10 consecutive zero runs; $N=3^{10}$: **20 transitions**, **100 bad shifts** with $K(K+1)/2=55\le100\le\sum_{k\le K}(\lfloor\log_2 3^k\rfloor+2)=102$ (so $58949$ of $59049$ shifts are good); transition density $<1/1000$. These finite counts illustrate the witness; the limit statements follow from the run argument above.

Hence the *logarithmic* lower bound $R_N\ge\log_\nu N-O(1)$ is the order that dyadic approximation gives, and the gap to positive transition density (needed for $D^+<1$) cannot be closed by any argument that uses only the run-length inequality of Theorem 6.2. (The witness satisfies the run bound in the *dyadic* sense only; no claim is made about its approximation by non-dyadic rationals.)

**Lemma 6.4 (dyadic seams of the odd-denominator schedule). Paper proof.** For the Phase 44 schedule $m(j)=j-\lfloor\log_2j\rfloor$ ([D2](../phase44/w1-classical-intrinsic-sol.md)): $m(j+1)-m(j)=1$ unless $j+1$ is a power of $2$, in which case $m(j+1)=m(j)$. The plateaux are the pairs $j=2^k-1,\,2^k$ of value $2^k-k$. Every integer $m\ge1$ is attained, exactly twice if $m=2^k-k$ ($k\ge1$) and exactly once otherwise. So the *only* steps $j\mapsto j+1$ at which the odd-denominator component doubles with no new Taylor term entering are those with $j+1=2^k$ (source index $j=2^k-1$), and for $1\le j\le J$ there are exactly $\lfloor\log_2(J+1)\rfloor$ of them. (Proof: $\lfloor\log_2(j+1)\rfloor-\lfloor\log_2j\rfloor=1$ iff $j+1$ is a power of 2.) This is the cutoff of the odd-denominator *component*; the full Taylor state has forcing at every step and can have an even denominator (e.g. $r_2=1/2$ for $\ln2$). *Finite certificate:* all three statements for $j\le2^{18}$, and $r+v_2(r)\le j$ for every $r\le m(j)$, $j<3000$.

**Remark 6.5 (Sturmian comparison; negative finding).** A balanced aperiodic (Sturmian) word has irrational one-frequency (standard Morse–Hedlund fact, **External input**), hence cannot be simply normal; so a Sturmian structure would *contradict* the target, not support it. The prefix of $\ln2$ is not balanced: both length-two words $00$ and $11$ occur (with $0$ and $2$ ones), which already proves imbalance of the prefix (*Finite certificate*: $0.1011\,0001\ldots$ contains $00$ and $11$), but no claim is made about tails. We found no unconditional extremal-run invariant of the odd-denominator recurrence, beyond Lemma 6.4 and Theorem 6.3, that bounds the actual transition density below.

## 7. Track C: collective carry balance for $\ln2=A+R_1+R_2+R_3$ and the ternary partition

Let $X=\sum_{i=0}^sX_i$ with $X_i=\sum_mg^{(i)}_mb^{-m}$, $g_m=\sum_ig^{(i)}_m$. Write the objects of §1 for $X$ and for $X_i$ with superscript $(i)$, and put $\kappa_n=\lfloor\sum_ir_n^{(i)}\rfloor$, $K_N=\sum_{n\le N}\kappa_n$.

**Theorem 7.1 (collective ledger). Paper proof.**

```math
\kappa_n=\lfloor S_n\rfloor-\sum_i\lfloor S^{(i)}_n\rfloor,\qquad
D(X)-\sum_iD(X_i)=(b-1)\Bigl(-K_N-W_N+\sum_iW^{(i)}_N\Bigr)+b\Bigl(c_N-\sum_ic^{(i)}_N\Bigr)+b\,\kappa_N .
```

*Carry form.* Put $C_n=\lfloor\sum_iu_n^{(i)}\rfloor\in[0,s]$ (a sum of $s+1$ numbers in $[0,1)$). Since $u_n=r_n+t_n-c_n$, $u_n^{(i)}=r_n^{(i)}+t_n^{(i)}-c_n^{(i)}$, $t_n=\sum_it^{(i)}_n$ and $r_n-\sum_ir^{(i)}_n=-\kappa_n$, we get $u_n-\sum_iu_n^{(i)}=-\kappa_n-c_n+\sum_ic^{(i)}_n$, i.e. $C_n=\kappa_n+c_n-\sum_ic^{(i)}_n$, and the ledger reads $D(X)-\sum_iD(X_i)=-(b-1)\sum_{n\le N}C_n+bC_N$; its endpoint term is bounded by $bs$ even when individual head-to-tail carries are large.

*Proof.* $S_n=\sum_iS_n^{(i)}$ gives $\sum_ir_n^{(i)}=S_n-\sum_i\lfloor S_n^{(i)}\rfloor=r_n+\lfloor S_n\rfloor-\sum_i\lfloor S_n^{(i)}\rfloor$ with the last difference an integer, so $\kappa_n$ is that integer and $r_n-\sum_ir_n^{(i)}=-\kappa_n$; hence $M_N-\sum_iM_N^{(i)}=-K_N$ and $r_N-\sum r_N^{(i)}=-\kappa_N$. Also $G_N=\sum_iG_N^{(i)}$: **no harmonic drift survives** in the ledger. Subtract the identities of Theorem 1.1. $\square$

*Finite certificates:* `collective ledger` exactly, $N=160$, for (a) the binary partition $\ln2=A+R_1+R_2+R_3$ with $A=T_1=\sum_{3^j}$, $R_1$ the seeds $8\cdot5^a3^j$, $R_2$ the packet seeds $P$ of [Phase 44 §4](../phase44/w1-finite-family-sol.md), $R_3$ the complement; (b) the ternary partition $\ln2=2\sum_{n\ \mathrm{odd}}3^{-n}/n$ into $U_1$ (seed 1), the seeds supported on $\{7,11\}$, and the residual seeds in the classes $1,3\pmod4$; plus $\kappa_n=\lfloor\sum_ir_n^{(i)}\rfloor=\lfloor S_n\rfloor-\sum\lfloor S_n^{(i)}\rfloor\in[0,s]$, $S_n=\sum_iS_n^{(i)}$ for every $n\le N$, the carry form $C_n=\lfloor\sum_iu_n^{(i)}\rfloor=\kappa_n+c_n-\sum_ic_n^{(i)}\in[0,s]$ (with $u^{(i)}_n$ from certified enclosures) and the ledger $-(b-1)\sum_nC_n+bC_N$.

**Corollary 7.2 (carry-balance criterion). Conditional.** For $b=2$, suppose every $X_i$ is simply normal. Then $X$ is simply normal iff

```math
K_N+W_N-\sum_{i=0}^sW_N^{(i)}=\frac s2N+o(N).
```

Equivalently, by the carry form, $\frac1N\sum_{n\le N}C_n\to s/2$. If moreover all wrap durations are $o(N)$ (for $X=\ln2$ and the native binary pieces $X_i$ with $0\le g^{(i)}_m\le g_m$, by (Z) for each and Theorem 3.1(b) with its scope remark; (Z) does *not* give this for arbitrary convergent forcings), this reads $\frac1N\sum_{n\le N}\kappa_n\to s/2$, a **pure statement about the integer-part defect of the Taylor partial sums**. For $\ln2$ with four pieces, $s=3$ and the target mean carry is $3/2$. The condition **replaces** the true-state carry defect of Phase 44 Theorem 1 by the rational-state defect $\kappa_n$ plus a wrap differential, and it has no seam/drift term. Grouping several pieces into one remainder piece lowers $s$ and requires simple normality only of the grouped pieces. *Proof.* Theorem 7.1 with $D(X)=N/2+o(N)$ and $\sum_iD(X_i)=(s+1)N/2+o(N)$. $\square$ (Overlap with W1-C: see §8.) *Not established:* simple normality of $R_2$ and $R_3$, and the carry mean itself (**Open**). *(Finite measurement only, no inference:)* $N=160$, binary: $K_N=199$, $W=5$, $W_i=[0,0,1,1]$; ternary: $K_N=240$, $W=2$; these small-$N$ values are dominated by the leading terms of the series.

**Remark 7.3 (Kummer reading).** For two exact rational pieces the ledger reduces to the classical identity $s_b(\alpha+\beta)=s_b(\alpha)+s_b(\beta)-(b-1)\#\text{carries}$ for the base-$b$ digit sum of *finite* expansions, where the carries include any leading carry out of the first place and correspond to the $C_n$ and $\kappa_n$ of the ledger; the wrap terms are the correction for adding *truncated* states to tails.

**Proposition 7.4 ($U_1=2/3+2\alpha(3,5)$, an exactly solvable model). Paper proof.** Here $b=3$, $g_m=2/m$ for $m=5^j$ and $0$ otherwise. Then:

1. Away from forcing times $n+1=5^j$, $r_{n+1}=3r_n\pmod1$.
2. For $5^{j-1}\le n<5^j$ ($j\ge2$) the state $r_n=a_n/5^{j-1}$ has denominator exactly $5^{j-1}$ ($a_n$ a unit), because the last term $2/5^{j-1}$ has numerator coprime to $5$.
3. The order of $3$ modulo $5$ is $4$ and $v_5(3^4-1)=1$, so by binomial lifting $3$ has order $4\cdot5^{k-1}$ modulo $5^k$ (a primitive root). Its half-power is the unique element of order two, $-1$: $3^{h}\equiv-1\pmod{5^{j-1}}$ for $h=2\cdot5^{j-2}$, and $r_{n+h}=1-r_n$ whenever $n,n+h$ lie in the same gap. The gap has length $4\cdot5^{j-1}=10h$, i.e. five full periods of length $2h$, in each of which the pairs $(n,n+h)$ sum to $1$, so $\sum_{n=5^{j-1}}^{5^j-1}r_n=\frac12\cdot4\cdot5^{j-1}$ exactly. The first four states vanish ($r_n=0$ for $n\le4$), and summing the gap lengths gives $M_{5^j-1}=(5^j-5)/2$ for all $j\ge1$.
4. **No wraps at all:** $c_n=0$ for every positive shift $n$. In gap $j\ge1$ ($5^{j-1}\le n<5^j$) the first omitted term of $t_n$ is $2\cdot3^{n-5^j}/5^j$ and successive terms have ratio $3^{-4\cdot5^i}/5$ for $i\ge j$, at most $3^{-20}/5<1/201$. Hence

```math
t_n\le \frac{2}{1-3^{-20}/5}\frac{3^{n-5^j}}{5^j}
<\frac{201}{100}\frac{3^{n-5^j}}{5^j}
\le\frac{67}{100\cdot5^j}<5^{-(j-1)}.
```

   This is at most $1-r_n$ by the exact denominator when $r_n\ne0$, and $t_n<1$ when $r_n=0$ (the first gap). So $c_n=\lfloor r_n+t_n\rfloor=0$.
5. Hence $D_N=2M_N+G_N-3r_N$ exactly for all $N$, and $D_{5^j-1}=5^j-5+G-3r$ with $G_N\le5/2$: the exact digit sum is $N+O(1)$, i.e. the mean digit is $1$, along $N_j=5^j-1$ with error $O(1)$. (This is a first-moment statement only: a ternary digit mean does not detect simple normality.)

*Finite certificates:* items 1–4 verified through $N=624$: item 4 by the certified floors ($c_n=0$ for $n\le624$), and separately by the tail enclosure with eight places past the first omitted term, which certifies $2\cdot3^{n-5^j}/5^j\le t_n<(201/100)\,3^{n-5^j}/5^j\le(67/100)/5^j<5^{-(j-1)}$ at every $n\le624$, together with $2<(201/100)(1-3^{-20}/5)$; item 5 at $N=5^j-1$, $j=1..4$.

*Scope and contrast.* Proposition 7.4 proves the digit mean only along the subsequence $N_j$; full normality of $U_1$ is an existing Lean-supported paper deduction of Phase 44, not re-proved here ([finite families](../phase44/w1-finite-family-sol.md)). Its role is *structural*: for $U_1$ the exact reflection certificate applies in every gap and the wrap process is trivial. For $\ln2$ the [Phase 44 reflection obstruction](../phase44/w1-arithmetic-balance-sol.md) excludes exact reflection ($r_n+r_{n+h}=1$) eventually for every *fixed* lag $h$ (*Finite certificate:* no such pair for $n<120$, $h<60$); growing-lag, approximate and digit-only pairings lie outside its scope. Wraps for $\ln2$ are governed by Corollary 2.5. Exact reflection is the mechanism that works for $U_1$; it is not shown to be necessary for progress on the packet families.

## 8. Comparison of approaches and roadmap

| Approach | What it delivers here | Where it stalls (sharp statement) |
|---|---|---|
| Telescoping potential (§1) | Exact $D_N=(b-1)(M_N-W_N)+G_N+\ldots$; wrap/drift conservation; collective ledger without drift | Identities are bookkeeping; the arithmetic content is $M_N$ and $W_N$ |
| Shrinking-target / run excess (§2) | $W^\pm$ = logarithmic block count = total run excess | Needs density of *long* runs; see B3 |
| Ergodic / empirical-measure (§3) | Hypothesis (Z): one condition ⇒ $W=o(N)$, $D^+<1$, $f_1=\lim M_N/N$ | (Z) for $\ln2$ **Open** (implied by normality, not by anything proved) |
| Fourier / Fejér / Parseval (§4) | Exact DFT block counting; Fejér majorant; 2-adic collapse | Growing-scale Wiener test at $H\asymp n$; B1: absolute-value vdC with a common correlation bound returns no better saving |
| Transfer operators (§5) | Lasota–Yorke constant $1/2$; no $L^\infty$ decay for cylinder densities before depth $N$ | B2 (scope statement): soft mixing arguments do not by themselves single out $x$ |
| Runs / extremal combinatorics (§6) | $D^+<1\iff$ bounded mean run length; $R_N\ge\log_\nu N-O(1)$, order $\Theta(\log N)$ attained | B3: dyadic-approximation run data admits $W/N\to1$, $D^+=1$ |
| Modular reflection (§7.4) | $U_1$ solved exactly (no wraps, $M_{5^j-1}=(5^j-5)/2$) | Not available for $\ln2$ (prime-witness obstruction) |

**Sufficient-condition ladder (Conditional; no minimality is claimed).**

1. (Z) $\Rightarrow$ $W^\pm=o(N)$ $\wedge$ $D^+<1$ $\wedge$ [$\liminf/\limsup D_N/N=\liminf/\limsup M_N/N$] (Theorem 3.3).
2. For wrap duration alone, $\Lambda^+(0)=o(N)$ suffices and $\Lambda^+(2)=o(N)$ is necessary (Corollary 2.3): the sufficient and necessary block lengths differ by two digits at height $\log_2 n$.
3. For the transition bound alone, positive lower density of constant-run *boundaries*, equivalently bounded mean run length (Proposition 6.1).
4. For Track C, $K_N+W_N-\sum_iW_N^{(i)}=\tfrac s2N+o(N)$ (Corollary 7.2).

**What future work must overcome.** (i) An arithmetic proof of (Z), or of $\Lambda^+(0)=o(N)$, for $\ln2$ that is not the absolute-value vdC step of B1 and not a soft ergodic argument of the kind B2 describes: it should use the odd-denominator states $r_n$ (Phase 44 D2) or an independent arithmetic input; (ii) a mechanism upgrading the $\Omega(\log N)$ transitions of B3 to positive density; (iii) for the packet families, some mechanism controlling the carry balance (a reflection certificate in each reset gap in the style of Proposition 7.4, which works for $U_1$, is one candidate; it is not shown to be necessary) together with a wrap bound.

**Relation to Phase 44 and to the sibling notes (overlap acknowledged).** Phase 44 proved: the two-tail theorem, the episode theorem ($E_N^++2E_N^-\le(1+o(1))N/\log_2N$), the conditional equivalence for the mean state, the $D^+<1\iff\liminf t_N>0$ criterion, the exact odd-denominator schedule and the prime-witness reflection obstruction. This note re-derives (a) the exact state-sum identity (Theorem 1.1/Corollary 1.2, with $\sum t_n$ in closed form) and (b) the initial-segment property (Theorem 2.4), and it overlaps with two sibling notes:

* [W1-AB](w1-ab-wrap-recurrence-sol.md) already has both signed thresholds and the initial-segment structure, an all-prefix clipped formula with $O(N/\log N)$ summed error, and the stronger run-end ratio $K=3.376664$ for the actual logarithm (Phase 36, with Marcovecchio's $3.57455391$ as an independent check). Its exact lift is the head telescope of my Proposition 1.3, and its §5 contains the same odd-denominator schedule and discrepancy criterion. Its sharp squared-logarithmic bound concerns unwrapped mass and is compatible with sublinear transition counts. Corollary 2.5, Proposition 6.1 and Lemma 6.4 are therefore re-derivations in a different notation, not new results.
* [W1-C](w1-c-collective-carry-sol.md): its native partitions match the classifiers in the verifier, and its true-state carry identity agrees with Theorem 7.1 after the substitution for $C_n$ and an alignment of shift windows; the rational-head ledger here is another computation of the same carry.

What I believe is specific to this note, without a priority claim: the packaging of the three obstacles under hypothesis (Z) and its atom/Fejér reformulations (Theorems 3.1–3.3), the Fourier majorant and scoped barrier B1, the exactly solvable $U_1$ model, and the explicit scope statements B2–B3. I make no claim of novelty beyond "not found in the repository" and none against W1-AB or W1-C.

## 9. Evidence ledger and reproduction

* **Paper proof:** Theorems 1.1, 2.2, 2.4, 3.1, 3.2, 4.1, 4.2, 4.4 (as scoped), 6.2, 6.3, 7.1; Propositions 1.3, 1.4 (bounded tails), 3.4, 4.3, 6.1, 7.4; Corollaries 1.2, 2.3; Lemmas 2.1, 5.1, 5.2, 6.4; Barrier B2 is a scope statement resting on Lemmas 5.1–5.2.
* **Conditional:** Theorem 3.3 (on (Z) for $\ln 2$); Corollary 7.2 (simple normality of the pieces; wrap control for the native binary pieces); Corollary 2.5 is a **Paper proof** using **External input** (finite irrationality exponent).
* **External input:** Marcovecchio's irrationality exponent; Phase 44 equivalence $D^+<1\iff\liminf t_N>0$; van der Corput inequality (Kuipers–Niederreiter); Fejér/Wiener facts; Phase 44 Stoneham normality of $T_1$, $U_1$ and radix-$2^8$ normality of $R_1$ (cited via Phase 44 only for the *labelling* of pieces).
* **Finite certificate:** 88 exact checks in the verifier, with an embedded AST audit that rejects float and complex literals, true division, negative literal exponents, math imports and literal-true checks; none of the checks proves an infinite statement, and interval-overlap checks are labelled as consistency checks. Lines marked "finite measurement only" are printed, not asserted, and carry no inference.
* **Open:** binary simple normality of $\ln2$; (Z) for $\ln2$; $D^+(\ln2;2)<1$; normality of $R_2,R_3$; the carry mean in Corollary 7.2.

Reproduce: `python scripts/phase45_abc_alternative_sonnet.py` (about 2 s; exit 0; final line `ALL 88 CHECKS PASSED`).

*Cross-provider AI review is not independent human peer review.*
