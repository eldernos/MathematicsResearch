# Phase 45 · W1-ABC-Alternative-Sonnet — an independent dynamical, analytic and combinatorial attack on Campaigns I and II

**Assignment.** `W1-ABC-Alternative-Sonnet` (`claude-sonnet-5-5`, effort high), Phase 45 Tracks A, B and C. Base commit `cb88f6c`. Companion verifier: [`scripts/phase45_abc_alternative_sonnet.py`](../../scripts/phase45_abc_alternative_sonnet.py) (exact `int`/`Fraction` arithmetic only, no runtime floats; 78 checks, exit 0).

**Epistemic statement.** Cross-provider AI review is **not** independent human peer review. Nothing below is **Kernel-verified** and nothing is a **Lean-supported paper proof**. Evidence labels: **Paper proof** (a proof in this note), **Conditional** (a proof from a stated, unproved hypothesis), **External input** (a cited published or Phase 44 result), **Finite certificate** (a bounded exact computation in the verifier, never a statement about the infinite expansion), **Open**. No benchmark status in `docs/benchmarks/` changes. Binary simple normality of $\ln 2$, the strict bound $D^+(\ln 2;2)<1$, and normality of the packet families $R_2,R_3$ all remain **Open**.

## 0. Summary of what is new

Phase 44 reduced first-order normality of $\ln 2$ to the *wrap duration* $W_N^\pm$ of the Taylor states. This note attacks that bottleneck with three methods that are different from direct carry recurrences.

| # | Result | Method | Label |
|---|---|---|---|
| T1.1 | Exact digit-sum identity $D_N=(b-1)(M_N-W_N)+G_N+b\,c_N-b\,r_N$ for any forced $b$-adic series | telescoping potential | Paper proof |
| P1.3 | Exact law $\sum_{n\le N}t_n=G_N-2X+2t_N$ (wrap/drift conservation) | telescoping | Paper proof |
| T2.2–2.4 | Wrap indicator is sandwiched between zero-blocks of length $\lceil\log_2(n+2)\rceil$ and $\lfloor\log_2(n+1)\rfloor$; wrap duration is the total *excess* of zero runs over their logarithmic height | combinatorial | Paper proof (+ External input for the $O(1)$ form) |
| T3.1–3.3 | Hypothesis **(Z)** (no long constant runs of positive density) $\Rightarrow$ $W^\pm=o(N)$, $D^+<1$, and $f_1^\pm=\lim M_N/N$; $\mathrm{(Z)}\iff$ no atom at the fixed point $0$ for empirical limit measures $\iff$ a Wiener–Fejér condition | ergodic / Fourier | Paper proof; consequence for $\ln 2$ **Conditional** |
| T4.2, P4.3 | Exact Fejér majorant: wrap duration in a dyadic window $\le\frac{\pi^2}{4H}\sum_n K_H(u_n)$; doubling collapses frequencies to odd ones | Fourier | Paper proof |
| B1 (T4.4) | Weyl–van der Corput differencing maps $S_h\mapsto S_{h(2^k-1)}$ and **cannot improve any uniform saving** | exponential sums | Paper proof (barrier) |
| B2 (§5) | Transfer-operator/BV mixing is exactly vacuous at the cylinder scale $n\le N$ | dynamics | Paper proof (barrier) |
| T6.1–6.3 | $D^+<1\iff$ bounded mean run length; a finite irrationality exponent yields exactly $R_N\ge(1-o(1))\log_\nu N$ runs and this is **sharp** in the class of digit strings obeying the dyadic-approximation run bound | combinatorial | Paper proof; **External input** for $\nu$ |
| T7.1 | Collective ledger $D(X)-\sum_iD(X_i)=(b-1)(-K_N-W+\sum_iW_i)+b(\cdots)$, with *no harmonic drift*, $K_N=\sum_n\kappa_n$ the integer-part defect | telescoping | Paper proof |
| C7.2 | Simple normality of $X=A+R_1+R_2+R_3$ $\iff$ $K_N+W_N-\sum_iW_N^{(i)}=\tfrac s2N+o(N)$, given simply normal pieces | | Conditional |
| P7.4 | $U_1=2/3+2\alpha(3,5)$ has **no wraps**, exact gap sums of rational states, $M_{5^j-1}=(5^j-5)/2$, and exact digit sum $D=2M+G-3r$ | modular reflection | Paper proof |

The strongest single deliverable is the **weakest-sufficient-hypothesis chain** of Theorem 3.3: one run-density hypothesis (Z), strictly weaker than normality, simultaneously controls wrap duration, strict upper discrepancy, and reduces first-order digit frequency to the mean Taylor state.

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

*Finite certificate:* `sum_{n<=60} t_n = H_N - 2 ln2 + 2 t_N` (interval check, width $<2^{-100}$).

*Interpretation.* If the phases $u_n$ were independent and uniform, $\mathbb E\,c_n=\Pr[u_n<t_n]=t_n$ by Lemma 2.1, so the **expected wrap duration equals the harmonic drift up to a constant**: $\mathbb E W_N=H_N-2\ln2+O(1/N)\approx\ln N-0.81$. Changing the series representation moves mass between $W_N$ and $G_N$ but not their random-orbit sum. This is a statement about the random model, not about $\ln2$. (It is why Padé-type or other representations cannot, by re-bookkeeping alone, make the wrap term vanish while keeping a small drift.)

**Proposition 1.4 (shadowing). Paper proof.** $t_{n+1}=2t_n-g_{n+1}$, and $(t_n)$ is the *unique bounded* real solution of this recursion: two solutions differ by $e_{n+1}=2e_n$, which is bounded only if $e\equiv0$. Hence $x$ is the unique point that shadows the rational pseudo-orbit $y_{n+1}=2y_n+g_{n+1}$ within bounded error, and every integer ambiguity in $u_n\equiv r_n+t_n$ is the carry $c_n$. *Finite certificate:* `t_{n+1} = 2 t_n - 1/(n+1)` for $n<40$.

## 2. Wrap duration is a logarithmic-block counting problem

**Lemma 2.1 (threshold). Paper proof.** For every $n$, $c_n\ge1\iff u_n<t_n$.

*Proof.* $u_n<t_n\iff r_n+t_n-c_n<t_n\iff r_n<c_n$. If $c_n\ge1>r_n$ this holds; if $c_n\le0\le r_n$ it fails. $\square$

*Finite certificate:* `c_n>=1 iff u_n<t_n` ($n\le300$).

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

**Theorem 2.4 (run formula). Paper proof.** Let digits $p+1,\dots,e$ ($e=p+L$, $p\ge1$) form a maximal zero run, so $d_p=d_{e+1}=1$. Then every wrap time lies in some such run, the wraps in the run form an initial segment $\{p,\dots,p+\lambda-1\}$, and with $\lambda$ their number

```math
\bigl(L-\log_2(e+1)\bigr)^+\le\lambda\le\bigl(L-\log_2(p+1)+2\bigr)^+ .
```

*Proof.* A wrap at $n\ge1$ forces $d_{n+1}=0$ (Corollary 2.3, $\lfloor\log_2(n+1)\rfloor\ge1$), so $p\le n\le e-1$ for the run containing digit $n+1$; there $e-n$ is the number of zeros after $n$. If $e-n\ge\lceil\log_2(e+1)\rceil$ then $e-n\ge\lceil\log_2(n+2)\rceil$ (as $n+2\le e+1$), so every $n\in[p,e-\lceil\log_2(e+1)\rceil]$ wraps: $\lambda\ge L-\lceil\log_2(e+1)\rceil+1>L-\log_2(e+1)$. If $n$ wraps then $e-n\ge\lfloor\log_2(n+1)\rfloor\ge\lfloor\log_2(p+1)\rfloor$, so $n\le e-\lfloor\log_2(p+1)\rfloor$: $\lambda\le L-\lfloor\log_2(p+1)\rfloor+1<L-\log_2(p+1)+2$. The initial-segment property is monotonicity of the threshold: if $n$ wraps and $p\le n'<n$ the same zeros occur at $n'$ with $t_{n'}>t_n$ ($t$ is decreasing: $t_n=2t_{n+1}+\dots$ gives $t_n>t_{n+1}$). $\square$

*Finite certificate:* both bounds and the initial-segment property for all 73 complete zero runs of the first 300 digits of $\ln2$ (3 contain wraps) and all 72 of $1-\ln 2$ (none).

**Corollary 2.5 (wrap duration = run excess). Paper proof, External input.** Summing Theorem 2.4 over the runs with $e\le N$ gives $W_N^+$ up to the single run straddling $N$. Assume $\mu(\ln2)<\nu$ (**External input**: Marcovecchio, *The Rhin–Viola method for $\log2$*, Acta Arith. 139 (2009): $\mu(\ln 2)<3.57455391$). By Theorem 6.2 below, $e\le\nu p+O(1)$, so the two sides of Theorem 2.4 differ by at most $\log_2\nu+3\le5$ per run, and only runs of length $\ge\log_2(p+1)-2$ matter; those are disjoint and number $O(N/\log N)$. Therefore, along the transition times $N$ (no straddling run),

```math
W_N^+=\sum_{\text{zero runs}}\bigl(L_i-\log_2p_i\bigr)^++O\!\left(\frac N{\log N}\right),
```

and likewise $W_N^-$ with threshold $2\log_2p_i$ for one runs. **Hence $W_N^\pm=o(N)$ iff the *total logarithmic excess* of constant runs has density zero.** This explains *why* wrap duration is the bottleneck: it is not a statement about the number of runs (Phase 44 already gives $O(N/\log N)$ starts) but about the total length of the rare long ones.

## 3. The weakest sufficient hypothesis (Z)

For $k\ge1$ let $B_k(N)=\#\{n<N:d_{n+1}=\dots=d_{n+k}\}$ (constant $k$-blocks, either symbol) and $Z_k=\limsup_NB_k(N)/N$. Then $Z_k$ is nonincreasing in $k$. **Hypothesis (Z):** $Z_k\to0$.

**Theorem 3.1. Paper proof.** (a) Full binary normality implies (Z), with $Z_k=2^{1-k}$.

(b) (Z) implies $W_N^\pm=o(N)$ (both signs).

(c) (Z) implies $D^+(x;2)\le1-\min\bigl(\tfrac14,\tfrac{1-Z_k}{2(k-1)}\bigr)<1$ for every $k\ge2$ with $Z_k<1$.

(d) (Z) holds iff every weak-* limit point $\mu$ of the empirical measures $\mu_N=\frac1N\sum_{n<N}\delta_{u_n}$ on $\mathbb R/\mathbb Z$ satisfies $\mu(\{0\})=0$.

*Proof.* (a) Two words of probability $2^{-k}$.

(b) By Corollary 2.3, $c_n^+=1\Rightarrow$ a zero block of length $\lfloor\log_2(n+1)\rfloor\ge k$ once $n\ge2^k-1$, and $c_n^-=1\Rightarrow$ a one block of length $\lfloor\log_2((n+1)(n+2))\rfloor\ge k$ likewise. So $W_N^++W_N^-\le2^k+B_k(N)$ for every $k$.

(c) A transition shift is $j$ with $d_{j+1}\ne d_{j+2}$, equivalently $u_j\in[1/4,3/4)$ (the first two binary digits of $u_j$ differ). A nonconstant $k$-block $d_{n+1..n+k}$ contains a transition shift in $[n,n+k-2]$, and each transition shift lies in at most $k-1$ such windows. So $N-B_k(N)\le(k-1)\,T(N+k)$ with $T$ the transition count, giving $\liminf_NT(N)/N\ge(1-Z_k)/(k-1)$. Then apply the Phase 44 equivalence $D^+<1\iff\liminf t_N>0$ and its bound $D^+\le1-\min(1/4,\liminf t_N/2)$ (**External input** from [w1-classical-intrinsic-sol.md, D1](../phase44/w1-classical-intrinsic-sol.md)).

(d) A $k$-block is constant iff $u_n\in A_k=[-2^{-k},2^{-k})$ (zeros: $u_n<2^{-k}$; ones: $u_n\ge1-2^{-k}$), so $B_k(N)=N\mu_N(A_k)$. Let $O_k\subset A_k\subset F_k$ be the open and closed arcs of radius $2^{-k}$. ($\Rightarrow$) If $\mu_{N_i}\to\mu$: $\mu(\{0\})\le\mu(O_k)\le\liminf\mu_{N_i}(O_k)\le Z_k\to0$. ($\Leftarrow$) If (Z) fails, $Z_k\downarrow\delta>0$; choose $N_k\uparrow\infty$ with $\mu_{N_k}(A_k)\ge\delta/2$ and a convergent subsequence $\mu_{N_k}\to\mu$. For fixed $j$ and $k\ge j$, $A_k\subset F_j$, so $\mu(F_j)\ge\limsup\mu_{N_k}(F_j)\ge\delta/2$; hence $\mu(\{0\})=\lim_j\mu(F_j)\ge\delta/2$. $\square$

*Finite certificates:* the covering inequality $N-\#\{\text{constant }k\text{-blocks}\}\le(k-1)\cdot\#\text{transitions}$ on 40 pseudorandom words and (with $k$ in place of $k-1$) on the first 300 digits of $\ln2$ for $k=3,5,8$; $u_n\in[1/4,3/4)\iff d_{n+1}\ne d_{n+2}$ for $n<300$.

**Theorem 3.2 (dynamical and Fourier forms of (Z)). Paper proof.** Every limit point $\mu$ above is invariant under $T(u)=2u\bmod1$, because $|\mu_N(f\circ T)-\mu_N(f)|\le2\|f\|_\infty/N$. The only fixed point of $T$ is $0$, so $\mu(\{0\})$ is exactly the weight of the ergodic component $\delta_0$: **(Z) says no empirical limit measure puts positive weight on the fixed point $0$** ("no escape of mass to the fixed point"). With $\hat\mu(h)=\int e(hu)\,d\mu$, invariance gives $\hat\mu(2h)=\hat\mu(h)$, and by Fejér–Wiener

```math
\mu(\{0\})=\lim_{H\to\infty}\frac1H\sum_{|h|<H}\Bigl(1-\frac{|h|}H\Bigr)\hat\mu(h)=\lim_{H\to\infty}\frac1H\Bigl(1+2\sum_{o\ \mathrm{odd}<H}w_H(o)\,\mathrm{Re}\,\hat\mu(o)\Bigr),
```

where $w_H(o)=\sum_{j\ge0,\ 2^jo<H}(1-2^jo/H)$. (Fejér: $\frac1HK_H(u)=H^{-2}(\sin\pi Hu/\sin\pi u)^2\le1$ and $\to0$ off $0$ uniformly away from $0$, so dominated convergence applies.) *Finite certificate:* `doubling-invariance collapses Fejer weights onto odd frequencies` (exact, $H\in\{5,16,33,64,100\}$). $\square$

**Theorem 3.3 (consequence chain for $\ln2$). Conditional.** If $\ln2$ satisfies (Z), then (i) $W_N^\pm=o(N)$, (ii) $D^+(\ln2;2)<1$ with the explicit bound of Theorem 3.1(c), and (iii) by Corollary 1.2 and $H_N=O(\log N)$,

```math
\liminf_N\frac{D_N}N=\liminf_N\frac{M_N}N,\qquad\limsup_N\frac{D_N}N=\limsup_N\frac{M_N}N .
```

So under (Z), simple normality of $\ln 2$ is **equivalent** to the mean Taylor state $M_N/N\to1/2$. *Proof.* Theorem 3.1(b),(c) and $D_N=M_N-W_N+H_N+O(1)$. $\square$

*Status of (Z) for $\ln2$:* **Open.** It is implied by binary normality; no weaker hypothesis of this type is known to be proved for $\ln2$. The point of (Z) is that it replaces the three separate obstacles of Phase 44 (wrap duration, strict discrepancy, first-order frequency) by one transparent hypothesis on constant runs.

**Proposition 3.4 (independence of (Z) from simple normality). Paper proof.** (Z) does not imply simple normality: $0.\overline{001}_2=1/7$ has runs $\le2$ and one-frequency $1/3$. Simple normality does not imply (Z): the word $0\,1\,00\,11\,000\,111\cdots$ (Phase 44's example, [A2.3](../phase44/w1-arithmetic-balance-sol.md)) has $|2D_N-N|=O(\sqrt N)$ but arbitrarily long constant runs of positive density. *Finite certificates:* both witnesses ($N=20000$: $|2D_N-N|\le286$, runs $\ge100$, a positive density of long constant blocks). So (Z) and simple normality are complementary pieces, and Theorem 3.3 isolates exactly the piece that is *not* the frequency statement.

## 4. Fourier and exponential-sum analysis

Write $S_h(I)=\sum_{n\in I}e(hu_n)$.

**Theorem 4.1 (exact block counting by the discrete Fourier transform). Paper proof.** For $\ell\ge1$ let $B_n=\lfloor2^\ell u_n\rfloor\in\mathbb Z/2^\ell$ and $S^{(\ell)}_h(I)=\sum_{n\in I}e(hB_n/2^\ell)$. Then for each word value $w$ (as an integer),

```math
\#\{n\in I:B_n=w\}=2^{-\ell}\sum_{h\bmod2^\ell}e(-hw/2^\ell)S_h^{(\ell)}(I),\qquad
\sum_w\#\{\cdot\}^2=2^{-\ell}\sum_h|S_h^{(\ell)}(I)|^2 .
```

This is Fourier inversion and Parseval on $\mathbb Z/2^\ell$; in particular $\#\{\text{zero }\ell\text{-blocks}\}=2^{-\ell}\sum_hS_h^{(\ell)}$. *Finite certificate:* both identities verified *exactly in $\mathbb Z[\zeta_{2^\ell}]$* on the first 250 windows of $\ln2$ for $\ell=2,3,4$ (e.g. $\sum_h S_h=2^\ell\cdot216$ for $\ell=3$).

The identity shows what the Fourier route needs: $\#\{\text{zero }\ell\text{-blocks}\}=o(|I|)$ with $\ell\approx\log_2n$ requires control of *all* $2^\ell\approx n$ frequencies; the trivial bound already gives $|S_h|\le|I|$ and per-frequency square-root cancellation would give $n\sqrt{|I|}\gg|I|$ in total. Only an *average over $h$* of $|S_h|/|I|\to0$ is needed, a much weaker statement than normality, but still a statement about every window of length $\log_2n$.

**Theorem 4.2 (Fejér majorant for wrap duration). Paper proof.** Let $K_H(u)=\sum_{|h|<H}(1-|h|/H)e(hu)=H^{-1}\sin^2(\pi Hu)/\sin^2(\pi u)\ge0$. Then $K_H(u)\ge4H/\pi^2$ for $\|u\|\le1/(2H)$. Consequently, for the dyadic window $I=(M,2M]$ and $H=\lfloor(M+1)/2\rfloor$,

```math
(W^++W^-)(I)\ \le\ \frac{\pi^2}{4H}\sum_{n\in I}K_H(u_n)=\frac{\pi^2}{4H}\Bigl(M+2\sum_{h=1}^{H-1}\Bigl(1-\frac hH\Bigr)\mathrm{Re}\,S_h(I)\Bigr).
```

*Proof.* For $|u|\le1/(2H)$, $|\sin\pi Hu|\ge2H|u|$ (concavity of $\sin\pi y$ on $[0,\tfrac12]$) and $|\sin\pi u|\le\pi|u|$, so $K_H(u)\ge4H/\pi^2$. A positive wrap has $u_n<t_n<1/(n+1)$, a negative wrap $1-u_n<v_n<1/((n+1)(n+2))$; both give $\|u_n\|<1/(n+1)\le1/(2H)$ for $n>M$. $\square$

*Finite certificate:* the kernel identity $K_H(u)=H^{-1}|\sum_{j<H}e(ju)|^2$, exact in $\mathbb Q(\zeta_{16})$ for $H\le9$ and all $u\in\frac1{16}\mathbb Z$ (the analytic bound itself is calculus).

Since $0\le\sum K_H(u_n)\le HM$, the inequality is trivial exactly when the orbit sits at $0$ at all times, and a wrap duration $o(M)$ in the window follows once $\sum_{n\in I}K_H(u_n)=o(HM)=o(M^2)$: **the Fejér mean of the empirical Fourier coefficients at scale $H\asymp M$ must vanish.** This is the *growing-scale* Wiener test; (Z) is its fixed-scale counterpart and is strictly easier (Theorem 3.1(b)).

**Proposition 4.3 (2-adic collapse to odd frequencies). Paper proof.** $u_{n+1}\equiv2u_n\pmod1$ gives $S_{2h}(I)=S_h(I+1)$ exactly, so $|S_{2h}(I)-S_h(I)|\le2$ and

```math
\sum_{h<H}\Bigl(1-\frac hH\Bigr)S_h(I)=\sum_{o\ \mathrm{odd}<H}\ \sum_{j\ge0,\ 2^jo<H}\Bigl(1-\frac{2^jo}H\Bigr)S_o(I+j).
```

Hence the Fourier problem lives on the $\approx H/2$ **odd** frequencies. (Verified as an exact weight identity; see 3.2.)

**Theorem 4.4 / Barrier B1 (Weyl–van der Corput closure). Paper proof.**

(i) *Exact differencing identity.* $u_{n+k}=2^ku_n-\lfloor2^ku_n\rfloor$, so $e(h(u_{n+k}-u_n))=e(h(2^k-1)u_n)$. Thus the van der Corput differencing operator $\Delta_k$ maps $S_h\mapsto S_{h(2^k-1)}$; for $k=1$ it returns $S_h$ itself. The frequency set $\mathbb N$ is closed under this map and *frequencies only grow*. (Contrast polynomial phases, where differencing lowers the degree and terminates.) *Finite certificate:* $u_{n+k}-u_n-(2^k-1)u_n\in\mathbb Z$ for $n<40$, $k\le8$.

(ii) *No uniform improvement.* Suppose $|S_{h'}(J)|\le\varepsilon|J|$ for all $h'\in\{h(2^k-1):1\le k<H'\}$ and all subwindows $J$ of $I$, $|I|=N$. The van der Corput inequality (Kuipers–Niederreiter, *Uniform Distribution of Sequences*, Ch. 1, Lemma 3.1; **External input**) with $|z_n|=1$ gives

```math
|S_h(I)|^2\le\frac{N+H'-1}{H'}\Bigl(N+2\sum_{k=1}^{H'-1}\Bigl(1-\frac k{H'}\Bigr)\bigl|S_{h(2^k-1)}\bigr|\Bigr)\le\frac{N+H'-1}{H'}N\bigl(1+(H'-1)\varepsilon\bigr).
```

Divide by $N^2$, let $N\to\infty$, and use the algebraic identity

```math
\frac{1+(H'-1)\varepsilon}{H'}=\varepsilon^2+(1-\varepsilon)\Bigl(\varepsilon+\frac1{H'}\Bigr)\ \ge\ \varepsilon^2 .
```

So the bound produced at $h$ is **never smaller** than the bound supplied at the frequencies $h(2^k-1)$ (it tends to $\sqrt\varepsilon\ge\varepsilon$ as $H'\to\infty$). Consequently *no saving $\varepsilon<1$ at any frequency set can be derived by differencing alone*; any proof of cancellation in $\sum e(hu_n)$ for $\ln2$ must inject arithmetic information about $u_n$ (for example the odd-denominator Taylor states) at some stage. $\square$

*Finite certificate:* the factorization above in exact rationals for $H'<60$, $\varepsilon\in\{i/20\}$.

*Scope.* B1 excludes only *pure* differencing/Cauchy–Schwarz arguments on the family $e(hu_n)$. It does not exclude methods that use the arithmetic of $S_n$ (e.g. Phase 44's recurrence), nor large-sieve or bilinear methods for which no closed-system obstruction is claimed here.

## 5. Dynamical viewpoint: skew products and transfer operators

The pair $(r_n,n)$ evolves by the non-autonomous skew product $y\mapsto2y+g_{n+1}\pmod1$; each fibre map is translation after doubling and preserves Lebesgue measure. Its transfer operator is $\tau_{g_{n+1}}\mathcal L$ with $\mathcal Lf(x)=\frac12\bigl(f(x/2)+f((x+1)/2)\bigr)$.

**Lemma 5.1 (Lasota–Yorke, constant $1/2$). Paper proof.** $\mathrm{Var}(\mathcal Lf)\le\frac12\mathrm{Var}(f)$ and $\|\mathcal L^nf-\int f\|_\infty\le2^{-n}\mathrm{Var}(f)$. (The two branches have disjoint variation: $\mathrm{Var}[x\mapsto f(x/2)]=\mathrm{Var}_{[0,1/2]}f$ and similarly for the other; a function of mean $c$ takes the value $c$, so $\|g-c\|_\infty\le\mathrm{Var}\,g$.) *Finite certificate:* 60 random 64-cell step functions.

**Lemma 5.2 (no mixing at the cylinder scale). Paper proof.** Let $J$ be a cylinder of length $2^{-N}$. Then $\mathcal L^n(2^N\mathbf 1_J)=2^{N-n}\mathbf 1_{T^nJ}$ for $n\le N$, so $\|\mathcal L^n(2^N\mathbf 1_J)-1\|_\infty=2^{N-n}-1$, which is $\ge1$ for $n<N$. The density becomes uniform only at $n=N$. *Finite certificate:* exact for $N=7$.

**Barrier B2. Paper proof (lemmas); scope statement (consequence).** The Birkhoff sum of the first $N$ digits of $x$ is a function of the single cylinder of length $2^{-N}$ containing $x$, and by Lemma 5.2 transfer-operator estimates give no decay at that scale. Hoeffding-type counting shows that all but a fraction $\le2e^{-\lambda^2/(2N)}$ of the $2^N$ cylinders satisfy $|2D_N-N|<\lambda$ (e.g. for $N=64$: $\Pr[|2D-N|\ge24]<1/100$ yet nonzero — *Finite certificate*). Hence ergodic-theoretic arguments that use only (i) expansion, (ii) BV-mixing of $\mathcal L$, (iii) Lebesgue-typical statistics are insensitive to *which* cylinder $x$ lies in, and cannot prove (Z), normality, or $W_N=o(N)$ for the specific constant $\ln 2$. The role of the exact identities of §1–2 is to translate those statements into arithmetic statements about the odd-denominator states $r_n$ that *are* specific to $\ln2$.

## 6. Combinatorial analysis: runs, transitions and the dyadic-approximation barrier

**Proposition 6.1 ($D^+<1\iff$ bounded mean run length). Paper proof.** Let $R_N$ be the number of maximal constant runs in the first $N$ digits of $x$. Then $R_N=1+\#\{j<N:d_j\ne d_{j+1}\}$ differs from the transition count $T(N)$ by one, and $D^+(x;2)<1\iff\liminf_NR_N/N>0\iff\limsup_NN/R_N<\infty$. *Proof.* Transition shifts are the $j$ with $u_j\in[1/4,3/4)$ (Theorem 3.1(c)); apply Phase 44 ($D^+<1\iff\liminf t_N>0$). $\square$ *Finite certificate:* the equivalence $u_n\in[1/4,3/4)\iff d_{n+1}\ne d_{n+2}$ and $R_N=T+1$ on 300 digits. *(Finite measurement only:)* 146 transitions among 300 shifts of $\ln2$, mean run length $43/21$.

**Theorem 6.2 (the only digit-level consequence of dyadic approximation). Paper proof; External input for $\nu$.** Suppose $|x-p/q|\ge c\,q^{-\nu}$ for all rationals. If digits $p+1,\dots,p+L$ of $x$ are a maximal constant run, then $L\le(\nu-1)p+\log_2(1/c)+1$.

*Proof.* If the run is zeros, $p'=\lfloor2^px\rfloor$ gives $0<x-p'/2^p=2^{-p}u_p<2^{-p-L}$. If it is ones, $(p'+1)/2^p-x=2^{-p}(1-u_p)<2^{-p-L}$. In either case a rational with denominator $\le2^p$ lies within $2^{-p-L}$ of $x$, so $c\,2^{-p\nu}<2^{-p-L}$. $\square$ For $\ln2$ one may take $\nu=3.5746$ (Marcovecchio, **External input**).

**Theorem 6.3 / Barrier B3 (sharpness of run information). Paper proof.** Let transition positions of a binary word be $p_1<p_2<\cdots$, with the run bound $p_{i+1}-p_i\le(\nu-1)p_i+C$. Then $p_{i+1}\le\nu p_i+C$, so $p_i\le\nu^{i}(p_1+C')$ and the transition count satisfies $T(N)\ge\log_\nu N-O(1)$. This is **sharp** in the class of words obeying the run bound: the word with ones exactly at the positions $3^k$ ($\nu=3$) satisfies it ($3^{k+1}-3^k-1\le2\cdot3^k$), has $\le2(K+1)$ transitions up to $N=3^K$, transition density $\to0$ (so $D^+=1$ for the real number it defines, $\sum2^{-3^k}$, by Phase 44), and all but $O(\log N)$ of the shifts $n\le N$ start a zero block of length $\lfloor\log_2n\rfloor+2$, i.e. $\Lambda^+_N(2)/N\to1$ (the block count of Corollary 2.3, which would force $W^+_N/N\to1$ for any series whose tails obey $t_n>1/(n+2)$). *Finite certificates:* the run bound for 10 consecutive zero runs; $N=3^{10}$: **20 transitions** and **58949 of 59049** shifts starting such a zero block; transition density $<1/1000$.

Hence the *logarithmic* lower bound $R_N\ge\log_\nu N$ is exactly what dyadic approximation gives, and the gap to positive transition density (needed for $D^+<1$) cannot be closed by any argument that uses only the run-length inequality of Theorem 6.2. (The witness has irrationality exponent consistent with $\nu$ in the *run* sense only; no claim is made about its exponent for non-dyadic rationals.)

**Lemma 6.4 (dyadic seams of the odd-denominator schedule). Paper proof.** For the Phase 44 schedule $m(j)=j-\lfloor\log_2j\rfloor$ ([D2](../phase44/w1-classical-intrinsic-sol.md)): $m(j+1)-m(j)=1$ unless $j+1$ is a power of $2$, in which case $m(j+1)=m(j)$. Every integer $m\ge1$ is attained, exactly twice if $m=2^k-k$ ($k\ge1$) and exactly once otherwise. So the *only* steps at which the odd-denominator state doubles with no new Taylor term entering are the dyadic seams $j=2^k$, and up to $J$ there are exactly $\lfloor\log_2(J+1)\rfloor$ of them. (Proof: $\lfloor\log_2(j+1)\rfloor-\lfloor\log_2j\rfloor=1$ iff $j+1$ is a power of 2.) *Finite certificate:* all three statements for $j\le2^{18}$, and $r+v_2(r)\le j$ for every $r\le m(j)$, $j<3000$.

**Remark 6.5 (Sturmian comparison; negative finding).** A balanced aperiodic (Sturmian) word has irrational one-frequency, hence cannot be simply normal; so a Sturmian structure would *contradict* the target, not support it. The first 300 digits of $\ln2$ are not balanced (factors of length 2 with 0 and 2 ones — *Finite certificate*, trivially: $0.1011\,0001\ldots$ contains $00$ and $11$), but no claim is made about tails. We found no unconditional extremal-run invariant of the odd-denominator recurrence, beyond Lemma 6.4 and Theorem 6.3, that bounds the actual transition density below.

## 7. Track C: collective carry balance for $\ln2=A+R_1+R_2+R_3$ and the ternary partition

Let $X=\sum_{i=0}^sX_i$ with $X_i=\sum_mg^{(i)}_mb^{-m}$, $g_m=\sum_ig^{(i)}_m$. Write the objects of §1 for $X$ and for $X_i$ with superscript $(i)$, and put $\kappa_n=\lfloor\sum_ir_n^{(i)}\rfloor$, $K_N=\sum_{n\le N}\kappa_n$.

**Theorem 7.1 (collective ledger). Paper proof.**

```math
\kappa_n=\lfloor S_n\rfloor-\sum_i\lfloor S^{(i)}_n\rfloor,\qquad
D(X)-\sum_iD(X_i)=(b-1)\Bigl(-K_N-W_N+\sum_iW^{(i)}_N\Bigr)+b\Bigl(c_N-\sum_ic^{(i)}_N\Bigr)+b\,\kappa_N .
```

*Proof.* $S_n=\sum_iS_n^{(i)}$ gives $\sum_ir_n^{(i)}=S_n-\sum_i\lfloor S_n^{(i)}\rfloor=r_n+\lfloor S_n\rfloor-\sum_i\lfloor S_n^{(i)}\rfloor$ with the last difference an integer, so $\kappa_n$ is that integer and $r_n-\sum_ir_n^{(i)}=-\kappa_n$; hence $M_N-\sum_iM_N^{(i)}=-K_N$ and $r_N-\sum r_N^{(i)}=-\kappa_N$. Also $G_N=\sum_iG_N^{(i)}$: **no harmonic drift survives** in the ledger. Subtract the identities of Theorem 1.1. $\square$

*Finite certificates:* `collective ledger` exactly, $N=160$, for (a) the binary partition $\ln2=A+R_1+R_2+R_3$ with $A=T_1=\sum_{3^j}$, $R_1$ the seeds $8\cdot5^a3^j$, $R_2$ the packet seeds $P$ of [Phase 44 §4](../phase44/w1-finite-family-sol.md), $R_3$ the complement; (b) the ternary partition $\ln2=2\sum_{n\ \mathrm{odd}}3^{-n}/n$ into $U_1$ (seed 1), the seeds supported on $\{7,11\}$, and the residual seeds in the classes $1,3\pmod4$; plus $\kappa_n=\lfloor\sum r_n^{(i)}\rfloor=\lfloor S_n\rfloor-\sum\lfloor S_n^{(i)}\rfloor\in[0,s]$ and $S_n=\sum_iS_n^{(i)}$.

**Corollary 7.2 (carry-balance criterion). Conditional.** For $b=2$, suppose every $X_i$ is simply normal. Then $X$ is simply normal iff

```math
K_N+W_N-\sum_{i=0}^sW_N^{(i)}=\frac s2N+o(N).
```

If moreover all wrap durations are $o(N)$ (e.g. (Z) for $X$ and each $X_i$), this reads $\frac1N\sum_{n\le N}\kappa_n\to s/2$, a **pure statement about the integer-part defect of the Taylor partial sums**. For $\ln2$ with four pieces, $s=3$ and the target mean carry is $3/2$. The condition **replaces** the true-state carry defect of Phase 44 Theorem 1 by the rational-state defect $\kappa_n$ plus a wrap differential, and it has no seam/drift term. *Proof.* Theorem 7.1 with $D(X)=N/2+o(N)$ and $\sum_iD(X_i)=(s+1)N/2+o(N)$. $\square$ *Not established:* simple normality of $R_2$ and $R_3$, and the carry mean itself (**Open**). *(Finite measurement only, no inference:)* $N=160$, binary: $K_N=199$, $W=5$, $W_i=[0,0,1,1]$; ternary: $K_N=240$, $W=2$; these small-$N$ values are dominated by the leading terms of the series.

**Remark 7.3 (Kummer reading).** For two exact rational pieces the ledger reduces to the classical identity $s_b(\alpha+\beta)=s_b(\alpha)+s_b(\beta)-(b-1)\#\text{carries}$ for the base-$b$ digit sum, with $\kappa$ the carries; the wrap terms are the correction for adding *truncated* states to tails.

**Proposition 7.4 ($U_1=2/3+2\alpha(3,5)$, an exactly solvable model). Paper proof.** Here $b=3$, $g_m=2/m$ for $m=5^j$ and $0$ otherwise. Then:

1. Away from forcing times $n+1=5^j$, $r_{n+1}=3r_n\pmod1$.
2. For $5^{j-1}\le n<5^j$ ($j\ge2$) the state $r_n=a_n/5^{j-1}$ has denominator exactly $5^{j-1}$ ($a_n$ a unit), because the last term $2/5^{j-1}$ has numerator coprime to $5$.
3. $3$ is a primitive root mod $5^k$ (order $4\cdot5^{k-1}$), so $3^{h}\equiv-1\pmod{5^{j-1}}$ for $h=2\cdot5^{j-2}$ and $r_{n+h}=1-r_n$ whenever $n,n+h$ lie in the same gap. The gap has length $4\cdot5^{j-1}=10h$, so $\sum_{n=5^{j-1}}^{5^j-1}r_n=\frac12\cdot4\cdot5^{j-1}$ exactly, and (the states $r_n=0$ for $n\le4$) $M_{5^j-1}=(5^j-5)/2$.
4. **No wraps at all:** $c_n=0$ for every $n$. For $n$ in gap $j$, $t_n<2.01\cdot3^{n-5^j}/5^j\le0.67/5^j<5^{-(j-1)}\le1-r_n$ when $r_n\ne0$, and $t_n<1$ when $r_n=0$.
5. Hence $D_N=2M_N+G_N-3r_N$ exactly for all $N$, and $D_{5^j-1}=5^j-5+G-3r$: the mean digit is $1$ along $N_j=5^j-1$ with error $O(1)$.

*Finite certificates:* items 1–4 verified through $N=624$ (including the certified tail enclosure) and item 5 at $N=5^j-1$, $j=1..4$.

*Scope and contrast.* Proposition 7.4 proves the digit mean only along the subsequence $N_j$; normality of $U_1$ in base 3 is the known Stoneham result, not re-proved here. Its role is *structural*: for $U_1$ the exact reflection certificate of Phase 44 §3 applies in every gap and the wrap process is trivial. For $\ln2$ neither mechanism is available: the Phase 44 prime-witness obstruction excludes exact reflection ($r_n+r_{n+h}=1$) for every fixed $h$ eventually (*Finite certificate:* no such pair for $n<120$, $h<60$), and wraps are governed by Corollary 2.5. This isolates *what the packet-family strategy must reproduce*: a modular reflection inside each reset gap, together with wrap control.

## 8. Comparison of approaches and roadmap

| Approach | What it delivers here | Where it stalls (sharp statement) |
|---|---|---|
| Telescoping potential (§1) | Exact $D_N=(b-1)(M_N-W_N)+G_N+\ldots$; wrap/drift conservation; collective ledger without drift | Identities are bookkeeping; the arithmetic content is $M_N$ and $W_N$ |
| Shrinking-target / run excess (§2) | $W^\pm$ = logarithmic block count = total run excess | Needs density of *long* runs; see B3 |
| Ergodic / empirical-measure (§3) | Hypothesis (Z): one condition ⇒ $W=o(N)$, $D^+<1$, $f_1=\lim M_N/N$ | (Z) for $\ln2$ **Open** (implied by normality, not by anything proved) |
| Fourier / Fejér / Parseval (§4) | Exact DFT block counting; Fejér majorant; 2-adic collapse | Growing-scale Wiener test at $H\asymp n$; B1: differencing cannot improve any saving |
| Transfer operators (§5) | Lasota–Yorke constant $1/2$; exact non-mixing at cylinder scale | B2: BV mixing vacuous at the relevant time/scale; cannot single out $x$ |
| Runs / extremal combinatorics (§6) | $D^+<1\iff$ bounded mean run length; $R_N\ge\log_\nu N$ exactly sharp | B3: dyadic-approximation data admits $W/N\to1$, $D^+=1$ |
| Modular reflection (§7.4) | $U_1$ solved exactly (no wraps, $M_{5^j-1}=(5^j-5)/2$) | Not available for $\ln2$ (prime-witness obstruction) |

**Weakest-sufficient-condition ladder (Conditional).**

1. (Z) $\Rightarrow$ $W^\pm=o(N)$ $\wedge$ $D^+<1$ $\wedge$ [$f_1^\pm=\lim M_N/N$] (Theorem 3.3).
2. For wrap duration alone, $\Lambda^+(0)=o(N)$ suffices and $\Lambda^+(2)=o(N)$ is necessary (Corollary 2.3): the sufficient and necessary block lengths differ by two digits at height $\log_2 n$.
3. For the transition bound alone, positive lower density of constant-run *boundaries*, equivalently bounded mean run length (Proposition 6.1).
4. For Track C, $K_N+W_N-\sum_iW_N^{(i)}=\tfrac s2N+o(N)$ (Corollary 7.2).

**What future work must overcome.** (i) An arithmetic proof of (Z), or of $\Lambda^+(0)=o(N)$, for $\ln2$ that is not a differencing argument (B1) and not a soft ergodic argument (B2): it must use the odd-denominator states $r_n$ (Phase 44 D2) or an independent arithmetic input; (ii) a mechanism upgrading the $\Omega(\log N)$ transitions of B3 to positive density; (iii) for the packet families, a reflection certificate in each reset gap in the style of Proposition 7.4 *and* a wrap bound.

**Relation to Phase 44 and to the companion attack.** Phase 44 proved: the two-tail theorem, the episode theorem ($E_N^++2E_N^-\le(1+o(1))N/\log_2N$), the conditional equivalence for the mean state, the $D^+<1\iff\liminf t_N>0$ criterion, the exact odd-denominator schedule and the prime-witness reflection obstruction. This note re-derives only (a) the exact state-sum identity (Theorem 1.1/Corollary 1.2, with $\sum t_n$ in closed form) and (b) the initial-segment property (Theorem 2.4), both flagged as such; everything else (Theorems 2.2, 2.4 bounds, 3.1–3.3, 4.1–4.4, 5.2, 6.1–6.3, 7.1, Proposition 7.4, and the Barriers B1–B3) is, to my knowledge of the repository, new. I did not see the companion direct-carry attack and make no claim about overlap with it.

## 9. Evidence ledger and reproduction

* **Paper proof:** Theorems 1.1, 2.2, 2.4, 3.1, 3.2, 4.1, 4.2, 4.4, 5.1, 5.2, 6.2, 6.3, 7.1; Propositions 1.3, 1.4, 3.4, 4.3, 6.1, 7.4; Corollaries 1.2, 2.3; Lemmas 2.1, 6.4.
* **Conditional:** Theorem 3.3 (on (Z) for $\ln 2$); Corollary 7.2 (simple normality of the pieces; wrap control); Corollary 2.5 uses **External input** (finite irrationality exponent).
* **External input:** Marcovecchio's irrationality exponent; Phase 44 equivalence $D^+<1\iff\liminf t_N>0$; van der Corput inequality (Kuipers–Niederreiter); Fejér/Wiener facts; Phase 44 Stoneham normality of $T_1$, $U_1$ and radix-$2^8$ normality of $R_1$ (cited via Phase 44 only for the *labelling* of pieces).
* **Finite certificate:** 78 exact checks in the verifier; none proves an infinite statement. Lines marked "finite measurement only" are printed, not asserted, and carry no inference.
* **Open:** binary simple normality of $\ln2$; (Z) for $\ln2$; $D^+(\ln2;2)<1$; normality of $R_2,R_3$; the carry mean in Corollary 7.2.

Reproduce: `python scripts/phase45_abc_alternative_sonnet.py` (about 2 s; exit 0; final line `ALL 78 CHECKS PASSED`).

*Cross-provider AI review is not independent human peer review.*
