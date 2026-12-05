# Phase 50 · Lane D · Binary transitions of $e$ from factorial and Padé sections

Agent `W1-D-EFactorialPade-Opus` · targets `BC-16`, `OB-15`–`OB-19` · script `scripts/phase50_d_e_factorial_pade_opus.py`.

**Summary.** No superlogarithmic transition count was proved, the constant of `OB-15` was not improved, and no base-4 digit was shown to recur. What this lane does prove:

1. An explicit form of the `OB-15` count, as a corollary of `GF-183`. For every $N\ge1$, $T_e(N)\ge\lfloor\log_2N\rfloor$, and for every $N\ge0$ both binary digits occur among positions $N+1,\dots,2N+2$.
2. A proof that this explicit bound is **optimal** for every hypothesis of approximation type. An explicit number of bounded type, with partial quotients in $\{1,2\}$, has exactly $\lfloor\log_2N\rfloor$ transitions (Barrier D-I).
3. An exact all-$N$ reduction of every binary run of $e$ to one residue: the centred residue of $2^NE_k$ modulo the matched odd Padé denominator $D_k$, which is also an Euler convergent denominator. This turns "beat `OB-15`" and "superlogarithmic transitions" into explicit residue inequalities. Equivalently, they become a power-of-2 problem on consecutive Padé denominators (Theorem D3).
4. A barrier showing that no approximation-type input, even bounded type, forces any specified base-4 digit of $e$ (Barrier D-II).

None of this changes a benchmark status. The Phase 46 Barrier 12 countermodel is replayed against each discarded route in §6.

Evidence labels follow `AGENTS.md`. Finite digit statistics below are finite measurements only. Cross-model review is not independent human peer review.

## 0. Literature and repository baseline (audit)

| Source | Exact content used | Label |
| --- | --- | --- |
| Euler 1744 (written 1737), *De fractionibus continuis dissertatio* | $e=[2;1,2,1,1,4,1,1,6,\dots]$, $a_{3k-1}=2k$, other $a_j=1$; hence $\mu(e)=2$ | External input |
| C. S. Davis, *Rational approximations to e*, J. Austral. Math. Soc. Ser. A 25 (1978) 497–502 | $\lvert e-p/q\rvert>c\,\log\log q/(q^2\log q)$ for large $q$, for every $c<1/2$; the constant $1/2$ is optimal (Davis 1979, Bull. Austral. Math. Soc. 20, 407–410; Okano 1994 restates it as $c=1/(2k)$ for $e^{1/k}$) | External input |
| Bundschuh (1971), Sondow (2006, Amer. Math. Monthly 113) | Effective irrationality measures for $e$, all weaker than Davis | External input, not used |
| Bugeaud–Kim, Ann. SNS Pisa 17 (2017) 931–947 (arXiv:1510.00282); Bugeaud–Kim arXiv:2510.02059; Bugeaud–Kaneko–Kim arXiv:2510.17177 | Block complexity $p(n,e,b)$: $\liminf p/n\ge 9/8$, $\limsup p/n\ge 8/7$; for $\mu=2$, $\limsup p/n\ge4/3$. These are **complexity** bounds, not digit-change counts. | External input, not used |
| Bugeaud–Evertse (algebraic $\xi$) | Digit changes $\gg(\log n)^{3/2}(\log\log n)^{-1/2}$ via the quantitative Ridout/subspace theorem. **Algebraic numbers only.** | External input, not applicable |
| Ridout (S-integer Roth) | $\lvert\alpha-p/2^N\rvert<2^{-(1+\varepsilon)N}$ has finitely many solutions for **algebraic** $\alpha$ only | External input, not applicable to $e$ |

**Audit conclusion.** I found no published superlogarithmic digit-change bound for $e$ in any base. I also found no published Ridout-type (restricted-denominator exponent $<2$) theorem for $e$. The `OB-15` baseline $(1/\log2-\varepsilon)\log N$ is the published strength. Davis improves the *unrestricted* constant only. As Barrier D-I shows, no unrestricted measure can improve transitions anyway.

**Repository baseline.** `GF-182` is the $\ln2$ result (opposite-sign same-prime bounds) and is **not** about $e$. The $e$ baselines are:

- `GF-183`: $\lvert e-a/(m b^n)\rvert>1/(3m^2b^{2n})$ for $1\le m\le b^n$ and $b$ divisible by 2, 3 or 5.
- `GF-194`: the same bound for $m\le\exp(\exp(\gamma n))$, plus unit primes.

At $m=1$, $b=2$, `GF-183` gives the bound used throughout this note:
$$\lVert 2^Ne\rVert>2^{-N}/3\qquad(N\ge1),\qquad\text{and }\ \lVert e\rVert=3-e\in(1/4,1/3).\tag{0.1}$$
*Proof of (0.1).* Write $p/2^N$ in lowest terms as $p'/2^M$, $M\le N$. If $M=0$, then $\lvert e-n\rvert\ge3-e>1/12\ge 4^{-N}/3$. If $M\ge1$ and $\lvert e-p'/2^M\rvert<1/(2\cdot4^M)$, Legendre's criterion makes $p'/2^M$ a convergent $p_j/q_j$ with $q_j$ even. The good convergents $q_{3k-2}=D_k$ are odd (§1), so $j\not\equiv1\pmod3$, and therefore $a_{j+1}=1$. Then $\lvert e-p_j/q_j\rvert=1/(q_j(\alpha_{j+1}q_j+q_{j-1}))>1/(3q_j^2)$, because $\alpha_{j+1}<2$ and $q_{j-1}\le q_j$. (Paper proof; `GF-183`.)

## 1. Notation and the Euler = Padé identification (counted once)

Write $e=2.b_1b_2b_3\ldots$ in binary. A transition is a $t\ge1$ with $b_t\ne b_{t+1}$, and the transitions are $n_1<n_2<\cdots$. Let $T(N)=\#\{t\le N-1:b_t\ne b_{t+1}\}$ be the number of changes among the first $N$ digits. For $N\ge0$, let $H_N\ge1$ be the length of the maximal constant block that starts at position $N+1$. Splitting into the zero-run and one-run cases gives exactly
$$2^{-H_N-1}\le\lVert2^Nx\rVert\le2^{-H_N}.\tag{1.1}$$

Padé columns: $D_k=D_k(1)$ and $E_k=D_k(-1)$, where $D_k(t)=\sum_{j=0}^k(2k-j)!(-t)^j/((k-j)!j!)$. They satisfy $U_{k+1}=(4k+2)U_k+U_{k-1}$ with $(D_0,D_1)=(1,1)$ and $(E_0,E_1)=(1,3)$, and
$$E_{k+1}D_k-E_kD_{k+1}=2(-1)^k,\qquad D_k,E_k\ \text{odd},\qquad \frac{k!}{(2k+1)!}<\lvert D_ke-E_k\rvert<\frac{e\,k!}{(2k+1)!},\tag{1.2}$$
and the sign of $D_ke-E_k$ is $(-1)^k$. The error comes from the integral identity of [Phase 45 §4.1](../phase45/w1-de-order-classical-sol.md#41-approximation-schedules-and-their-scope). The terms of $D_k$ alternate and decrease, which gives $(2k)!/(2\,k!)\le D_k\le(2k)!/k!$.

By [Phase 45 §4.2](../phase45/w1-de-order-classical-sol.md#42-what-coupling-can-certify), $(E_k,D_k)=(p_{3k-2},q_{3k-2})$ for $k\ge1$, and $(E_0,D_0)=2V_0-V_1$. **The selected Euler convergents and the odd-denominator Padé fractions are therefore one source of information, counted once.** `GF-183`/(0.1) (via Legendre and oddness) and Theorem D3 below (via the Padé error) both use only this source.

## 2. Theorem D1: explicit form of `OB-15` (Paper proof, corollary of `GF-183`)

**Theorem D1.** (a) For every $N\ge0$, the digits $b_{N+1},\dots,b_{2N+2}$ are not all equal. Equivalently, $H_N\le N+1$.

(b) For every $N\ge1$, $T_e(N)\ge\lfloor\log_2N\rfloor$.

(c) For $N\ge1$, the digits $b_{N+1},\dots,b_{2N+1}$ are all equal only if $2^N=q_j$ for an even intermediate Euler denominator with $\lvert e-p_j/q_j\rvert<1/(2q_j^2)$. Within $N\le3000$ this happens exactly at $N=5$, where $q_5=32$.

*Proof.* (a) A constant block of length $N+2$ from position $N+1$ gives $\lvert e-p/2^N\rvert<2^{-2N-2}<4^{-N}/3$, which contradicts (0.1). For $N=0$, $b_1b_2=10$.

(b) Apply (a) at $N=2^i-1$. The windows $[2^i,2^{i+1}-1]$ are disjoint, and each contains a transition $t$ with $t+1\le2^{i+1}$. The windows with $2^{i+1}\le N$ number $\lfloor\log_2N\rfloor$.

(c) A block of length $N+1$ gives $\lvert e-p/2^N\rvert<1/(2\cdot4^N)$. By the proof of (0.1), $p/2^N$ is then an even convergent with error in $(1/(3q^2),1/(2q^2))$, and $4^{N-M}<3/2$ forces $M=N$.

Compared with the published baseline, D1 replaces $(1/\log2-\varepsilon)\log N$ (for $N\ge N_0(\varepsilon)$) by the exact, all-$N$ bound $\lfloor\log_2N\rfloor$. It replaces the waiting-time factor "every $C>2$, large $N$" by the window $[N+1,2N+2]$ for every $N$. The leading constant is unchanged, and Barrier D-I shows that it cannot be changed by approximation-type information.

*Finite measurements (not evidence of any law).* $T_e(N)\ge\lfloor\log_2N\rfloor$ was checked for all $N\le6000$. At $N=1000,2000,4000,6000$, $T_e(N)=513,988,1974,2976$. For $8\le N\le3000$, $2^N\lVert2^Ne\rVert>16$, and $\max_{100\le N\le3000}H_N/N=1/26$.

## 3. Theorem D2: the run exponent (Paper proof; any irrational $x$)

Define $\lambda(x)=\limsup_{N}\,(-\log_2\lVert2^Nx\rVert)/N$. Define $\nu_2(x)$ as the supremum of $\nu$ such that $\lvert x-p/2^N\rvert<2^{-\nu N}$ for infinitely many $(p,N)$.

**Theorem D2.** For irrational $x$:

1. $\nu_2(x)=1+\lambda(x)$ and $\lambda(x)=\limsup_j\,(n_{j+1}-n_j)/n_j$.
2. If $\lambda<\infty$, then $\liminf_N T(N)/\log N\ge1/\log(1+\lambda)$.
3. $n_{j+1}/n_j\to1$ if and only if $\lambda(x)=0$, and either implies $T(N)/\log N\to\infty$.
4. $T(N)/\log N\to\infty$ if and only if the mean of $\log(n_{j+1}/n_j)$ over $j\le T(N)$ tends to $0$.
5. The converses of 2 and 3 fail: superlogarithmic, even linear, transition counts are compatible with $\lambda=1$.
6. For $e$, (0.1) gives $\lambda(e)\le1$, and the `OB-15` constant improves as soon as $\lambda(e)<1$.

*Proof.* (1) The bound $\lvert x-p/2^N\rvert\ge2^{-N}\lVert2^Nx\rVert$ is attained by the best $p$, and for each $N$ only finitely many $p$ are relevant. At $N=n_j$, the block after $n_j$ has length $H_{n_j}=n_{j+1}-n_j$. For $n_j\le N<n_{j+1}$, $H_N=n_{j+1}-N$, so $H_N/N\le H_{n_j}/n_j$. Now apply (1.1).

(2, 3) For $j\ge j_0(\varepsilon)$, $n_{j+1}\le(1+\lambda+\varepsilon)n_j$. Iterating gives $T(N)\ge\log(N/n_{j_0})/\log(1+\lambda+\varepsilon)-1$.

(4) $\sum_{j\le J}\log(n_{j+1}/n_j)=\log(n_{J+1}/n_1)$, and $n_{T(N)+1}\ge N$.

(5) Take the alternating word $0101\ldots$ and overwrite the blocks $[N_i+1,2N_i]$, with $N_i=2^{2^i}$, by constants. The result is irrational, $\lambda=1$, $H_N\le N+1$, and $T(N)\ge N/2-O(\sqrt N)$.

So a proof of $\lambda(e)<1$ suffices to beat `OB-15`, and $\lambda(e)=0$ suffices for superlogarithmic transitions. Neither condition is necessary.

## 4. Theorem D3: matched Padé residue reduction (Paper proof, all $N\ge1$)

Let $k(N)$ be the least $k$ with $3\,k!\,2^{2N+3}\le(2k+1)!\,D_k$. Let $\rho_N$ be the centred residue of $2^NE_{k(N)}$ modulo $D_{k(N)}$, so $\lvert\rho_N\rvert\le D_{k(N)}/2$.

**Theorem D3.** For every $N\ge1$, with $k=k(N)$:

1. $\dfrac58\lVert2^Ne\rVert<\dfrac{\lvert\rho_N\rvert}{D_k}<\dfrac{11}8\lVert2^Ne\rVert$. Hence $H_N=\log_2(D_k/\lvert\rho_N\rvert)+\theta_N$ with $\theta_N\in(-2,1)$.
2. $\rho_N\neq0$, and $\rho_N\,D_{k-1}\equiv(-1)^{k-1}2^{N+1}\pmod{D_k}$.
3. $k(N)$ is nondecreasing with $k(N+1)-k(N)\in\{0,1\}$, and $k(N)\sim N\log2/\log N$.
4. $12\cdot4^N\le(2k+1)D_k^2$ and $(2k-1)D_k^2<24(4k-1)^2\,4^N$, so $\log_2D_{k(N)}=N+O(\log N)$.

*Proof.* Put $B_k=3k!/((2k+1)!D_k)$. By (1.2), $\lvert e-E_k/D_k\rvert<B_k\le2^{-2N-3}$. Since $\lVert\cdot\rVert$ is 1-Lipschitz, $\big\lvert\lVert2^Ne\rVert-\lVert2^NE_k/D_k\rVert\big\rvert<2^{-N-3}<\tfrac38\lVert2^Ne\rVert$ by (0.1). Also $\lVert2^NE_k/D_k\rVert=\lvert\rho_N\rvert/D_k$. Combining with (1.1) gives item 1.

Item 2: reduce the determinant $E_kD_{k-1}-E_{k-1}D_k=2(-1)^{k-1}$ modulo $D_k$. Item 1 forces $\rho_N\ne0$, and so does $D_k>1$ odd.

Item 3: $B_{k+1}/B_k=D_k/(2(2k+3)D_{k+1})\le1/6$, while the threshold $2^{-2N-3}$ falls by a factor of 4 per step in $N$.

Item 4: use minimality, $B_{k-1}>2^{-2N-3}$, together with $(2k-1)!/(k-1)!\ge(2k-1)D_{k-1}$ and $D_k\le(4k-1)D_{k-1}$ for the upper bound. Use $(2k+1)!/k!\le2(2k+1)D_k$ for the lower bound.

**Corollary D3′ (exact numerator-dependent reformulation).**
$$\lambda(e)=1-\liminf_{N\to\infty}\frac{\log_2\lvert\rho_N\rvert}{N}.$$
Hence:

- $\lambda(e)<1$, which beats `OB-15`, holds if and only if there is $\eta>0$ with $\lvert\rho_N\rvert\ge2^{\eta N}$ for all large $N$.
- $\lambda(e)=0$, which gives superlogarithmic transitions, holds if and only if $\lvert\rho_N\rvert=D_{k(N)}^{1-o(1)}$.

By item 2, a small $\lvert\rho_N\rvert$ means exactly that $2^{N+1}=t\,D_k+s\,D_{k-1}$ with $\lvert s\rvert=\lvert\rho_N\rvert$, where $t=(2^{N+1}-s D_{k-1})/D_k = O(\sqrt{k} + \lvert s\rvert/k)$ (repaired per `r-a2d-log2-e-review-astra.md` Major D-2: $t = O(\sqrt{k})$ requires the stronger bound $\lvert s\rvert = O(k^{3/2})$, not merely exponential smallness in $N$). In Euler terms, $2^{N+1}=t\,q_{3k-2}+s\,q_{3k-5}$. **Every binary-run question about $e$ is therefore governed by the centred Padé residue $\rho_N$ (a sufficient route to beating `OB-15`, though D2(5) shows $\lambda(e) < 1$ is not logically necessary for every transition improvement).**

The known theory, (0.1), corresponds only to $\lvert\rho_N\rvert\gg D_k2^{-N}$, which lies between $k^{-1/2}$ and $k^{1/2}$ in order of magnitude by item 4. It is therefore comparable to the trivial bound $\lvert\rho_N\rvert\ge1$, within a factor $O(\sqrt k)$. *Finite measurement:* $\min_{1000\le N\le3000}\operatorname{bitlen}\lvert\rho_N\rvert/N=267/269$.

**Guarded ranges (correction to the brief).** Write $g = \gcd(A_m, m!)$ and $m!/g = 2^a q$ ($q$ odd). The grid guard of Lemma 11 in [Phase 46 §7](../phase46/w1-de-log-order-sol.md#7-classical-representation-windows-e2) subtracts the odd part $q$ of the reduced denominator.

- For the factorial section $S_m=A_m/m!$, with tail bound $\varepsilon=1/(m\cdot m!)$, the worst-case grid guard from the denominator alone is $\lceil a+\log_2(mg)\rceil - 1$, about $m+\log_2 m$ (plus $\log_2 g$), **not** $\log_2(m!)+\log_2 m$. Note per `r-a2d-log2-e-review-astra.md` (Major D-3): the direct interval floor check on $[S_m, S_m + \varepsilon]$ does certify equality of the prefixes of both $S_m$ and $e$ through the observed common-prefix depth (box depth in the table below), whereas the grid guard gives the worst-case denominator-only guarantee.
- For the Padé centre the grid guard is $\log_2D_k+\log_2(2k+1)-O(1)$. Its *precision* is $2\log_2D_k+\log_2(2k+1)-O(1)$.

Exact values (script §S6; floored base-2 logarithms, so actual bit lengths are one greater):

| $m$ | $\log_2 m!$ | $a=v_2$ | guard | box depth | | $k$ | $\log_2 D_k$ | guard | box depth |
| ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 40 | 159 | 38 | 43 | 163 | | 40 | 234 | 240 | 473 |
| 160 | 945 | 158 | 174 | 952 | | 160 | 1260 | 1267 | 2526 |
| 320 | 2206 | 318 | 331 | 2214 | | | | | |

**Observed scale comparison for factorial centres (Finite measurement, repaired per Major D-3).** To reach $\lVert2^Ne\rVert$, one needs $m!\gtrsim4^N$. At the three measured levels $N=250,500,1000$, the odd reduced denominator $q = m!/(g 2^a)$ of $S_m$ has $404,832,1697$ bits against $249,500,1003$ bits for $D_{k(N)}$ (proving an all-$N$ asymptotic $\log_2 q = (2 - o(1)) N$ would require an unproved cancellation bound $\log g = o(N)$, so this remains a finite measurement). The factorial box adds no constraint on $\rho_N$ because its centre shares no residue structure with $D_k$ (Phase 45 §4.2).

## 5. Barriers (Paper proofs unless marked)

**Barrier D-I (optimality of D1 under unrestricted approximation & pure-dyadic `GF-183` hypotheses).** Let
$$R=2\sum_{j\ge1}(-1)^{j+1}2^{-2^j},\qquad b_n(R)=\lfloor\log_2n\rfloor\bmod2.$$
Then:

- $R=[0;2,1,1,1,1,2,1,\ldots]$ has **all partial quotients in $\{1,2\}$** (crediting van der Poorten–Shallit, *Folded continued fractions*, 1992, Theorem 2, for the continued-fraction alphabet of $1 + R$). Hence $\lvert R-p/q\rvert>1/(4q^2)$ for all $p/q$.
- $T_R(N)=\lfloor\log_2N\rfloor$ **exactly**, for every $N\ge1$.
- $H_N(R)\le N+1$, so $R$ has the same window property as $e$ in D1(a), and directly from its digits $2^N\lVert 2^N R\rVert \ge 3/8 > 1/3$ (so $R$ satisfies the pure-dyadic $m=1, b=2$ specialization of `GF-183`, though not necessarily all multipliers $m > 1$).

Consequently (repaired per `r-a2d-log2-e-review-astra.md` Major D-1), no unrestricted approximation hypothesis (irrationality measure, Davis-type constants, bounded type) and no pure-dyadic $m=1$ `GF-183` bound implies more than $\lfloor\log_2N\rfloor$ transitions. **D1 is the optimal conclusion from those hypotheses.** By contrast, a genuinely stronger restricted dyadic exponent $\nu_2 < 2$ *does* improve the transition constant by D2.

*Proof.* The digit formula is a direct summation: positions $[2^i,2^{i+1})$ are ones exactly for odd $i$. Transitions occur at $t=2^i-1$, which gives $T_R(N)=\#\{i\ge1:2^i\le N\}$. If $N+1\in[2^i,2^{i+1})$, then $H_N=2^{i+1}-1-N\le N+1$, and at a block start $2^N\lVert 2^N R\rVert \ge (1 - 2^{-2H})/2 \ge 3/8$ while away from block starts $2^N\lVert 2^N R\rVert \ge 1/2$.

For the continued fraction, let $R_n$ be the $n$-th partial sum. In lowest terms $R_n=\text{odd}/q_n$ with $q_n=2^{2^n-1}$, and $R_{n+1}=R_n+(-1)^n/(2q_n^2)$.

*Folding lemma.* If $p/q=[a_0;a_1,\dots,a_L]$ and $p'/q'$ is the previous convergent, then
$$[a_0;a_1,\dots,a_L,x,-a_L,\dots,-a_1]=p/q+(-1)^L/(xq^2).$$
Proof: negating every entry negates the value, and $[a_L;\dots,a_1]=q/q'$. So the tail equals $y=x-q'/q$. Then $(py+p')/(qy+q')=p/q+(p'q-pq')/(xq^2)$, and $p'q-pq'=(-1)^L$. (Classical: van der Poorten–Shallit, *Folded continued fractions*, 1992. The proof above is self-contained.)

*Induction.* Let $w_n$ be the word of $R_n$ after $a_0=0$. The hypothesis for $n\ge3$ is: entries in $\{1,2\}$, first and last entries equal to 2, and even length $L$.

- If $L\equiv n\pmod2$, fold with $x=2$ and normalise $2-1/[2;a_{L-1},\dots]=[1;1,1,a_{L-1},\dots,a_1]$. This gives $w_{n+1}=w_n,1,1,1,a_{L-1},\dots,a_1$.
- Otherwise rewrite the final 2 as $1,1$ and fold. This gives $w_{n+1}=a_1,\dots,a_{L-1},1,1,1,2,a_{L-1},\dots,a_1$.

Both cases preserve the hypothesis. The base case is $w_3=2,1,1,1,1,2,1,2$. In both cases $w_{n+1}$ begins with $a_1,\dots,a_{L-1}$. So all $R_m$ with $m>n$ lie in the closed cylinder of that prefix, and so does $R=\lim R_m$. Since $R$ is irrational, its continued fraction is the limit word. The script checks the recursion, the values and the invariant exactly for $3\le n\le12$, and certifies 4000 partial quotients of $R$, all in $\{1,2\}$. The same construction for $K=\sum_{k\ge0}2^{-2^k}$ is Shallit (1979) and Kmošek (1979), with partial quotients in $\{1,2,4,6\}$ (External input, OEIS A007400). The script certifies 4000 of them.

**Barrier D-II (base-4 digits; `OB-17`).**

- $2R$ has binary digits $b_{n+1}(R)$. Its runs $[2^i,2^{i+1}-1]$ start at even positions and are tiled by the aligned pairs, so **every base-4 digit of $2R$ lies in $\{0,3\}$**. Also $2R$ is of bounded type, being a rational multiple of $R$, and $T_{2R}(N)=\lfloor\log_2(N+1)\rfloor-1$.
- The binary digits of $K$ are ones exactly at $2^k$. Hence: $K$ never uses digit 2; $K/2$ never uses 3; $1-K$ never uses 1; $1-K/2$ never uses 0. Avoidance is elementary. That these four numbers are of bounded type uses Shallit's theorem (External input).
- With $\lambda=0$: an irrational choice of base-4 digits in $\{1,2\}$ (runs $\le2$, linear transitions) avoids 0 and 3. An irrational choice of base-16 digits in $\{10,11,14\}$ (runs $\le6$) avoids 0 and 1, and its complement avoids 2 and 3.

So separately (repaired per `r-a2d-log2-e-review-astra.md` Major D-4): (a) bounded type alone does not force any prescribed base-4 digit ($2R$ and $K, K/2, 1-K, 1-K/2$), and (b) $\lambda = 0$ together with linear binary transition density alone does not force any prescribed base-4 digit (the $\{1,2\}$ and $\{10,11,14\}$ models). These are distinct witnesses, so their simultaneous conjunction with bounded type is not claimed here; nonetheless, **even a full solution of the binary transition problem for $e$ would not settle `OB-17`**, and by the same examples `OB-19` (disjunctivity) is not reachable from bounded type or binary transition growth alone. Cross-provider AI review (`notes/phase50/r-a2d-log2-e-review-astra.md`) is not independent human peer review.

## 6. Discarded routes tested against the Phase 46 countermodels

Barrier 12 of Phase 46 is replayed in script §S8. $1/(2^r-1)$ has an odd denominator and no complementary orbit. Its first $8r$ digits have only 15 transitions for $r=15,31,63$, and arbitrarily small perturbations preserve the prefix.

| Discarded hypothesis | Why it fails | Countermodel |
| --- | --- | --- |
| Odd denominator + Padé-quality error at one scale forces transitions in the guarded window | The window has length $\log_2D_k+O(\log k)$, and the grid gives only $\lVert2^jx\rVert>1/(2D_k)$: one transition per $\log_2 D_k$ digits | Phase 46 Barrier 12 |
| Sharper unrestricted measure (Davis, bounded type) gives a constant $>1$ or superlog | Bounded type is compatible with $T=\lfloor\log_2N\rfloor$ | $R$ (D-I) |
| `GF-183` dyadic bound with a better constant $c$ in $c\,4^{-N}$ | Only changes $H_N\le N+O(1)$; ratio 2 persists | $R$, with $c=1/4$ |
| Coupling factorial and Padé boxes at matched scale | Intersection is controlled by endpoints (Phase 45 Theorem 9); the factorial residue modulus is $D_k^{2-o(1)}$ | §4 table |
| Superlog or linear binary transitions imply a base-4 digit | Aligned pairs are not controlled by changes | $2R$, Cantor examples (D-II) |
| Consecutive Padé determinant $=\pm2$ constrains $\rho_N$ | The determinant gives the identity in D3 item 2, i.e. the residue in terms of $D_{k-1}^{-1}$, but no size bound | Any unit residue is consistent with the oddness and coprimality data |

**The isolated numerator-dependent inequality.** The only information that separates $e$ from $R$, $2R$ and the Cantor models is the actual residue $\rho_N\equiv(-1)^{k-1}2^{N+1}D_{k-1}^{-1}\pmod{D_k}$. Every successful route must bound $\lvert\rho_N\rvert$ from below.

## 7. What is newly proved, and the first remaining implication

**Newly proved (compared with Euler 1744, Davis 1978, `GF-183`, `GF-194`):**

- D1, Paper proof. A corollary of `GF-183`: explicit all-$N$ versions of the `OB-15` count, $\lfloor\log_2N\rfloor$, and of the waiting window $[N+1,2N+2]$. The exceptional set for the shorter window $[N+1,2N+1]$ is characterised, and is $\{5\}$ for $1\le N\le3000$. Euler and Davis give only $(1/\log2-\varepsilon)\log N$, eventually. The leading constant is not improved.
- D2, Paper proof. For every irrational: $\lambda=\nu_2-1=\limsup(n_{j+1}-n_j)/n_j$; ratio $\to1$ iff $\lambda=0$, which implies superlog; the converses fail.
- D3 and D3′, Paper proof. Exact two-sided reduction of every run $H_N$ of $e$, for all $N\ge1$, to the matched odd-Padé residue $\rho_N$. The matched index has explicit spacing, steps in $\{0,1\}$, and scale $\log_2D_{k(N)}=N+O(\log N)$. $\lambda(e)=1-\liminf\log_2\lvert\rho_N\rvert/N$, and $\rho_ND_{k-1}\equiv\pm2^{N+1}\pmod{D_k}$.
- D-I, Paper proof. $R=2\sum(-1)^{j+1}2^{-2^j}$ has partial quotients in $\{1,2\}$ and exactly $\lfloor\log_2N\rfloor$ transitions. So D1 is optimal for every approximation-type hypothesis, and Davis-type improvements cannot help.
- D-II. The base-4 barrier: Paper proof for digits 1 and 2 via $2R$. For digits 0 and 3, avoidance is a Paper proof and bounded type is External input (Shallit).

**Not proved (open):** $\lambda(e)<1$, superlog transitions, and infinitely many occurrences of any specified base-4 digit. `OB-15`–`OB-19` keep their statuses. A registered D1 could sharpen the wording of `OB-15`'s `strongest_lower_count` to the explicit $\lfloor\log_2N\rfloor$, but that is a curator decision, not made here.

**First remaining implication.**
$$\exists\,\eta>0\ \forall N\ge N_0:\quad \min\{\lvert s\rvert:\ 2^{N+1}\equiv s\,D_{k(N)-1}\pmod{D_{k(N)}}\}\ \ge\ 2^{\eta N}$$
$$\Longrightarrow\ \lambda(e)\le1-\eta\ \Longrightarrow\ \liminf_N\frac{T_e(N)}{\log_2N}\ge\frac1{\log_2(2-\eta)}>1.$$
By D3′ this inequality is equivalent to beating `OB-15` through $\lambda$. The version with $2^{(1-\varepsilon)N}$ for every $\varepsilon$ is equivalent to $\lambda(e)=0$, which implies superlogarithmic transitions. It is a Ridout-type statement for $e$ in disguise. No such theorem is known for any transcendental constant of this kind.

## 8. Script receipts

`scripts/phase50_d_e_factorial_pade_opus.py`: exact `int`/`Fraction` only, no floats, no `assert` (explicit `RuntimeError`). It runs in about 10 s.

- `python -B` and `python -B -O`: both exit 0, and their stdout is byte-identical (75 lines).
- sha256 of the full stdout: `c3e2358eab9b5905b1f7ede06d4cfc02923f580df8b14ee78dc557042b34b169`
- Internal receipt line: `RECEIPT sha256(stdout-before-receipt)=9b0f13ff72439f8f73d3522082607f9bf67d00842a435301ab75cc670e390829 lines=74`
- sha256 of the script file: `a95987809cf95d6f590ada4ea5d11a88f51b8ec6b7498ebe82b7d63595cba107`

Checks, by script section:

- **S1.** Explicit Padé sums equal the recurrence for $n\le40$. Euler convergent $3k-2$ is $(E_k,D_k)$ for $k<340$. Oddness, the determinant $2(-1)^k$, coprimality, and $t_0/2\le D_k\le t_0$ hold. Every even $q_j$ ($j<1023$) has $a_{j+1}=1$. The powers of 2 among the $q_j$ are $1,1,4,32$.
- **S2.** Enclosure of $e$ of width $2^{-9543}$. Padé error band and sign for $k\le60$.
- **S3.** (0.1) for $1\le N\le3000$. The exceptional list is exactly $[5]$. Windows checked. $T_e(N)\ge\lfloor\log_2N\rfloor$ for $N\le6000$.
- **S4.** (1.1) and $H_{n_j}=n_{j+1}-n_j$ for $N\le3000$.
- **S5.** D3 items 1–4 for all $1\le N\le3000$, including the $5/8$–$11/8$ bracket against the certified enclosure and the congruence $\rho_ND_{k-1}\equiv(-1)^{k-1}2^{N+1}$.
- **S6.** The guarded-range table and the matched moduli.
- **S7.** $T_R=\lfloor\log_2N\rfloor$ for $N\le8192$. Closed form of $R$. Folding recursion and invariant for $3\le n\le12$. 4000 certified partial quotients of $R$ in $\{1,2\}$, and of $K$ in $\{1,2,4,6\}$. Base-4 avoidance for $K,K/2,1-K,1-K/2$ and $2R$.
- **S8.** Barrier 12 replay.

Finite items are Finite certificates or finite measurements only. Every all-$N$ claim rests on the written proofs above.
