# Phase 82 · Wave 1 · Independent blind reconstruction of Package B

**Base** `464dd94ba8af0211262d246bb9f5babe14c28a72`, tree `2dd2e96fe4ac168cc94969c15735370463f939a2`. I confirmed both with `git rev-parse HEAD` and `git rev-parse HEAD^{tree}` before editing, on a clean worktree. This report is reconstructed **blind** from [the B/C packet](../../docs/phase82-nonlinear.md) (§§ Common notation, B0–B4, Review controls), [the dispatch §B](../../docs/phase82-dispatch.md#b--polynomial-and-nonlinear-normality), [LS-28 §3](../../notes/phase81/Selector/README.md#3-common-moving-block-lemma) and [LS-29 §§1, 3, 5](../../notes/phase81/Partitions/README.md#1-definitions-and-quantifier-order). No builder draft existed or was read. The [A packet](../../docs/phase82-independence.md) and every A3 argument were deliberately **not used**. This is an AI derivation (Anthropic Opus) acting as the independent challenger. **Cross-model review is not independent human peer review.** The Hail checks in §9 establish finite facts only. They prove no asymptotic statement and change no benchmark. Nothing here bears on the normality of ln 2. The all-ones diagonal and every polynomial that is constant on the attainable affine space stay outside every conclusion.

## 0. Verdicts

The **strongest statement reconstructed** is as follows. Fix a nonempty compact $C$ of upper box dimension zero, put $C_0=C\cup\{0\}$, and fix a schedule (S) for $C_0$ and a countable field $F\ni\ell$, all before the law. Then one event $\Omega^*$ of probability one has three properties, for every $d,H\ge1$, every column sequence $(v_i)\subset[-H,H]^d\cap\mathbb Z^d$ chosen after the partition and every $P\in F[x_1,\dots,x_d]$.

* **(R) Regular points.** If $\lvert\nabla P(X)\cdot(v_u-v_v)\rvert\ge\eta$ for some labels $u\ne v$ and rational $\eta>0$, then $y+P(X)$ is absolutely normal for every $y\in C_0$. For fixed $(b,h,P,d,H,u,v,\eta)$ the Weyl means tend to $0$ uniformly in $y\in C_0$ and over that stratum.
* **(D) Descent without A3.** For any basis of $V$ made of column differences, the coordinates $Y$ of $X-\ell v_0$ are algebraically independent over $F$. Hence $\mathrm{trdeg}_F\,F(X)=\dim V$, and every $P$ nonconstant on $\ell v_0+V$ is regular at $X$ in the sense of (R).
* **(N) Normality.** Consequently $y+P(X)$ is absolutely normal for every $y\in C_0$ and every $P\in F[x]$ that is nonconstant on $\ell v_0+V$.

Everything is a **Paper proof at reconstruction level**. It is exactly as strong as the LS-28 §3 mesh and the LS-29 §§3, 5 arguments it extends. Those have cross-model review only.

| Packet item | Verdict | Earliest gap, correction or decisive point | § |
|---|---|---|---|
| B1 regular-point theorem, noncircular, no conditioning on the gate | **Holds** | Concentrate the *actual* truncated phase without any gate. The gate enters only in a pathwise bound on the $\mathcal F_{l_n}$-measurable conditional mean. Ω\* is indexed by $(b,h,d,H,P,\varepsilon)$ only. | 2, 5 |
| B1 first test, the square | **Holds** | Fresh coefficient $2R$. The remainder is exactly $E_n=2(L_n-R)\Delta_n+\Delta_n^2$, so the sign is irrelevant. Zero is impossible on Ω\*, by (R) applied to the linear polynomial. | 2.1 |
| B2 $\lVert L_n-R\rVert+\lVert\Delta_n\rVert=O(3^{-N})$ | **Holds** | Sharp form: at most $\tfrac94H/(N3^N)$ in the sup norm. | 3 |
| B2 $b^n\lVert\Delta_n\rVert=O(9^K)$ | **Holds** | At most $\tfrac{27}4H9^K$, using $x-(l_n+1)<r+2K+1$ and the factor $1/m$. **The position of $x$ in $[N,3N)$ is irrelevant.** | 3 |
| B2 $b^n\lvert E_n\rvert=O(3^{-N}9^K)$ | **Holds, sharpened** | At most $\tfrac{243}{16}M_2H^2\,9^K/(N3^N)$. The quadratic term is $9^K/(N3^N)$. The packet's worry about $81^K3^{-N}$ comes from a crude bound, which is also harmless because $81^K\le N$. | 3.1 |
| B2 tail $b^n\lvert P(X)-P(X_{u_n})\rvert=O(3^{-K})$ | **Holds** | At most $18G_1H3^{-K}$. | 3 |
| B2 exact intercept, the intercept $P(R)$ fails, straddling blocks | **Holds** | $b^n\lVert L_n-R\rVert$ is of size $3^{x-N}/N$. In T1, 89% of starts have $\lVert hb^n(P(L_n)-P(R))\rVert_{\mathbb R/\mathbb Z}>1/20$. Already revealed increments give a known phase. | 3.2 |
| B2 frozen gate from η to η/2 | **Holds** | Deterministic threshold $\tfrac92M_2H^2/(N3^N)\le\eta/2$. | 3.3 |
| B3 real-frequency moving-block lemma, sup outside | **Holds** | Every constant is uniform for $\delta\le\lvert\xi\rvert$. The factor $1/\lvert\xi\rvert$ enters only as an **additive endpoint term**, $\le\sigma/(6\pi\lvert\xi\rvert)$ with $\sigma\le81/256$, uniformly in $K$. Negative ξ follows by conjugation. Growing $\lvert\xi\rvert\le\sqrt N/9^K$ is allowed for fixed δ. The lower cutoff is necessary. | 4 |
| B3 vector-label sampling | **Holds with a correction** | The η/4 rule of the packet is **necessary**. The LS-29 rule ("least label differing from the mode") is not admissible verbatim with real projections. T3 found 9 cases with a positive frozen gap and zero projected frequency, where that rule gives only the trivial bound. | 4.2 |
| B4 concentration, costs, simultaneity | **Holds** | The cost is $H_r+d\,w_r\ln(2H+1)$, with no union over slopes, η or pairs. The four points are kept separate. All bases share one law. | 5 |
| B4 critical points by descent, full and lower rank | **Holds** | Lift by a rational left inverse Λ. $\ell\in F$ is needed, or enlarge F to F(ℓ) before the law. The theorem is applied at $y=0\in C_0$. The descent **yields** algebraic independence. A3 must therefore sit downstream of B in the dependency map, never inside it. | 6 |
| B4 critical points with A3 | **Not used** | The route is legitimate only if A3 is proved without B. Never cite both directions. | 6.4 |
| B0(1) $W_i^2$, $W_iW_j$, polynomials of distinct labels | **Holds** | For $W_i^2$ and $W_iW_j$ the gate holds deterministically, because every $W_i>0$. General polynomials use (D). The affine space is all of $\mathbb R^k$, because some label lies outside the tuple. | 7 |
| B0(2) unions, $z^2$, $z(\ell-z)$, exhaustive pair | **Holds** | $(z,\ell-z)$ spans the line $x_1+x_2=\ell$. $x_1+x_2$ is excluded and $x_1x_2$ is covered. | 7 |
| B0(3) $y+P(X)$ nonconstant on $\ell v_0+V$ | **Holds** | (N). Patterns, $y$ and the stratum are chosen after Ω\*. No converse is claimed for constants. | 6, 7 |
| B0(4) joint polynomial tuples | **Holds**, for backgrounds via product nets | Multidimensional Weyl applies to the integer combinations. The monomials must be in **independent coordinates** $Y$ (repeated-coordinate control). Constants are excluded. A background vector needs the net $C_0^s$, at cost $sH_r$. | 7.1 |
| B0(5) rational functions | **Open** (plausible route) | A stratum $\lvert Q(X)\rvert\ge\rho$ and descent on the numerators $Q\partial_jP-P\partial_jQ$ survive a sketch. No full proof is written here. | 7.2 |
| B0(5) uncountable coefficients | **Open** | This needs a diagonal schedule over coefficient nets. A countable intersection does not cover it. | 7.2 |
| Uniformity over η → 0, unfixed pairs, $H$, $h$, bases | **Fails**, as the packet expects | Control: the pattern $\mathbf 1_{\{L\}}$ with $P=t^2$ has gate $2W_L\to0$. | 8 |
| Finite replay on Hail (T1–T5) | **Finite certificate** | 84,740 checks, 0 failures. Ordinary and `-O` runs are byte-identical. | 9 |

## 1. Fixed conventions

I follow the packet and LS-29 §1 exactly: $a_m=2/(m3^m)$, $\ell=\ln2=\sum_{m\ \rm odd}a_m$, shells $[N,3N)$ with $N=3^r$, blocks of $w=\max(1,\lfloor K/3\rfloor)$ odd slots carrying uniform permutations of the labels $0,\dots,w-1$, the deterministic remainder labels, $\lambda(1)=0$, $x=\alpha n$, $B_n=2\lfloor(x-r)/2\rfloor$, $l_n=B_n-2K$, $u_n=B_n+K$. A start is retained when $l_n\ge N$ and $u_n<E=N+2\lfloor N/w\rfloor w$. $\mathcal F_t$ reveals every block whose first slot is at most $t$.

* **Norm and box.** $\lVert\cdot\rVert$ is the sup norm on $\mathbb R^d$. Every partial sum $X_t$, the limit $X$ and every segment between them lie in the convex box $Q=[-H\ell,H\ell]^d\subset[-H,H]^d$. Put $G_1=\sup_Q\sum_j\lvert\partial_jP\rvert$ and $M_2=\sup_Q\sum_{j,k}\lvert\partial_j\partial_kP\rvert$. Then $\lvert P(x)-P(x')\rvert\le G_1\lVert x-x'\rVert$, $\lvert(\nabla P(x)-\nabla P(x'))\cdot z\rvert\le M_2\lVert x-x'\rVert\lVert z\rVert$, and the second-order Taylor remainder is at most $\tfrac12M_2\lVert z\rVert^2$.
* **Tails.** For odd $m_0$, $\sum_{m\ge m_0,\ m\ \rm odd}a_m\le\tfrac94/(m_03^{m_0})$ (ratio at most $1/9$).
* **Measurability.** $R=X_{N-1}$ sums slots of earlier shells only, so it is $\mathcal F_{N-1}\subseteq\mathcal F_{l_n}$-measurable. $l_n$ is even, so every slot $m\le l_n$ lies in a block with first slot at most $l_n$, and $L_n=X_{l_n}$ is $\mathcal F_{l_n}$-measurable. The chosen block $J_n\subset(l_n,B_n)$ has first slot above $l_n$, so it is fresh at $l_n$ and included at $u_n$. Since $u_n<E$, no remainder slot and no slot of the next shell lies in $(l_n,u_n]$.
* **Active labels.** Each slot $m\le u_n$ has a label below $w_r$. The truncated phase therefore depends on the pattern only through the **restriction** $\bar c=(v_0,\dots,v_{w_r-1})\in([-H,H]^d)^{w_r}$, which takes at most $(2H+1)^{dw_r}$ values.

## 2. B1 · The regular-point theorem (R), noncircular

**Statement (R)** is as in §0. Quantifier order: $C$, (S), $F$ and the law first. Then one $\omega\in\Omega^*$. Then, in any order and possibly depending on ω, the dimension, height, columns, $P$, $y\in C_0$, $(u,v,\eta)$, the base and the frequency.

**Proof architecture.** Four layers are kept separate. No layer conditions on the gate.

1. *Deterministic* (B2, §3). For every outcome, every restriction and every retained start,
   $P(X_{u_n})=P(L_n)+g\cdot\Delta_n+E_n$ with $g=\nabla P(R)$, and $b^n\lvert E_n\rvert\le\tfrac{243}{16}M_2H^29^K/(N3^N)$.
2. *Conditional* (B3, §4.2). Write $A_n$ for the Fubini version of $\mathbb E[Z_n^{\rm tr}\mid\mathcal F_{l_n}]$, defined at **every** ω by averaging over the permutations of the blocks fresh at $l_n$. Here $Z^{\rm tr}_n=e(hb^n(y'+P(X_{u_n})))$. Replacing $P(X_{u_n})$ by $P(L_n)+g\cdot\Delta_n$ inside that average costs at most $2\pi\lvert h\rvert\sup b^n\lvert E_n\rvert$. The linearized average factorizes over fresh blocks. If the **frozen** gate $\lvert g\cdot(v_u-v_v)\rvert\ge\eta/2$ holds, a pathwise bound applies:
   $\lvert A_n\rvert\le 2\pi\lvert h\rvert\tfrac{243}{16}M_2H^2\frac{9^K}{N3^N}+\lvert M_n(\xi_r)\rvert+\Bigl(\frac{(2H+1)^d}{w_r}\Bigr)^{1/2}$, with $\lvert h\rvert\eta/4\le\lvert\xi_r\rvert\le2H\lvert h\rvert G_1$. This holds at every ω in that $\mathcal F_{N-1}$-measurable set.
3. *Concentration* (B4, §5). $V_n=Z^{\rm tr}_n-A_n$ is a bounded martingale difference, and **no gate appears in it**. One union bound over prefixes, components, net points and restrictions gives Ω\*.
4. *Pathwise implication* (§5.3). On Ω\*, a pattern that passes the true gate passes the frozen gate in every late shell (B2, §3.3). Layers 1–3 then bound every late shell prefix, and Weyl's criterion finishes.

The gate concerns the infinite future. It is used only in layer 4, through a deterministic consequence for $R$, which is known before every retained lower cut of the shell. No probability is ever computed on the gate event. **No A3 input occurs anywhere in layers 1–4.**

### 2.1 The square, first

$d=1$, $P(t)=t^2$, $z=X$. Then $P(L+\Delta)=L^2+2L\Delta+\Delta^2$. The packet's linearization keeps $L^2$ exactly and uses the coefficient $2R$, so

~~~math
E_n=2(L_n-R)\Delta_n+\Delta_n^2 .
~~~

I verified this identity exactly at 2,203 retained starts (T1). The sign of $R$ is irrelevant, because only $\lvert2R(c_u-c_v)\rvert$ enters the gate. The squared remainder contributes $b^n\Delta_n^2\le\tfrac{243}{16}H^2\,9^K/(N3^N)$. **At zero** the gate fails exactly when $z=0$. That event is excluded on Ω\*: (R) applied to the linear polynomial $t$, whose gradient is $1$ and whose gate is $\lvert c_u-c_v\rvert\ge1$, gives $z$ absolutely normal, hence $z\ne0$. This is the degree-one case of the descent in §6. It already settles $W_i^2$, $(\sum_{i\in S}W_i)^2$ and every $(\sum c_iW_i)^2$ with $c$ nonconstant.

For the vector case the box $Q$ contains every allowed partial sum and the joining segments, by convexity. The constants are $G_1,M_2$ on $Q$ (§1).

## 3. B2 · Frozen slope, exact intercept

The sup norm is used throughout. All four estimates hold **for every outcome, restriction and retained start**.

* $\lVert L_n-R\rVert+\lVert\Delta_n\rVert\le H\sum_{m\ge N}a_m\le\tfrac94H/(N3^N)$. The two index ranges $[N,l_n]$ and $(l_n,u_n]$ are disjoint.
* $b^n\lVert\Delta_n\rVert\le Hb^n\cdot\tfrac94/((l_n+1)3^{l_n+1})$. Since $x-(l_n+1)=r+\theta_n+2K-1<r+2K+1$ and $l_n+1\ge N=3^r$, this is at most $\tfrac94H\cdot3^{r+2K+1}/N=\tfrac{27}4H9^K$.
* The tail beyond the inclusive upper cut. Let $u'$ be the first odd index above $u_n$. Then $b^n\sum_{m>u_n}a_m\le\tfrac94\cdot3^{x-u'}/u'\le\tfrac{27}4\cdot3^{-K}N/u'\le18\cdot3^{-K}$, so $b^n\lvert P(X)-P(X_{u_n})\rvert\le18G_1H3^{-K}$.
* Taylor and frozen slope. $E_n=(\nabla P(L_n)-\nabla P(R))\cdot\Delta_n+\rho_n$ with $\lvert\rho_n\rvert\le\tfrac12M_2\lVert\Delta_n\rVert^2$, so

~~~math
b^n|E_n|\le M_2\,\bigl(b^n\|\Delta_n\|\bigr)\Bigl(\|L_n-R\|+\tfrac12\|\Delta_n\|\Bigr)
\le\frac{243}{16}\,M_2H^2\,\frac{9^K}{N\,3^N}.
~~~

### 3.1 The "x near 3N" attack, checked ruthlessly

$b^n=3^x$ can be almost $3^{3N}$. However, $b^n$ multiplies only $\Delta_n$, either alone or in the product $\Delta_n\cdot(L_n-R)$ or $\Delta_n\cdot\Delta_n$. **It never multiplies $L_n-R$ alone, because the intercept $P(L_n)$ is kept exactly.** The exponent that matters is $x-l_n\le r+2K+2$, which does not depend on where $x$ lies in $[N,3N)$. The quadratic term has two bounds.

* *Sharp:* $b^n\lVert\Delta_n\rVert^2\le(b^n\lVert\Delta_n\rVert)\lVert\Delta_n\rVert\le\tfrac{27}4H9^K\cdot\tfrac94H/(N3^N)$. This is order $9^K/(N3^N)$, **not** $81^K$.
* *Crude:* using only $\lVert\Delta_n\rVert\le C9^Kb^{-n}$ twice gives $b^n\lVert\Delta_n\rVert^2\le C^281^K3^{-x}\le C^281^K3^{-N}$. Under $K\le r/4$ we have $81^K\le3^r=N$, so this is at most $C^2N3^{-N}\to0$. It is also harmless, but loose. On the T1 fixtures the measured ratio to $81^K3^{-N}$ is at most $7.9\times10^{-8}$, while the ratio to $9^K/(N3^N)$ is at most $1.6$.

The cross term is $b^n\lVert L_n-R\rVert\lVert\Delta_n\rVert\le\tfrac{27}4\cdot\tfrac94H^29^K/(N3^N)$. Both pieces therefore tend to $0$ like $9^K/(N3^N)\le N^{-1/2}3^{-N}$. Between $r$ and $N$ there is no tension, since $9^K\le\sqrt N\ll3^N$.

**Blocks straddling a cut.** Take the block whose first slot is at most $l_n$ and whose later slots exceed $l_n$. Its slots in $(l_n,u_n]$ are $\mathcal F_{l_n}$-measurable. They lie in $\Delta_n$, and their part of $hb^ng\cdot\Delta_n$ is a known unit phase. A block straddling $u_n$ has first slot in $(l_n,u_n]$, so it is fresh. Only its slots up to $u_n$ enter, and the expectation of their product has modulus at most $1$. The bound on $E_n$ uses all of $\Delta_n$ and is unaffected by either.

### 3.2 Why the intercept cannot be frozen

Replacing $P(L_n)$ by $P(R)$ costs $b^n\lvert P(L_n)-P(R)\rvert\approx b^n\lvert\nabla P\cdot(L_n-R)\rvert$. Here $L_n-R$ contains $a_Nv_{\lambda(N)}$, and $b^n\ge3^{N+r+2K}$, so the cost is of size $3^{x-N}/N\ge9^K$. Modulo one this is not small. T1 measured it exactly: at 7,847 of 8,812 retained start/polynomial pairs (89%), $\lVert hb^n(P(L_n)-P(R))\rVert_{\mathbb R/\mathbb Z}>1/20$. **The intercept must stay exact. Only the slope is frozen.** The intercept $P(L_n)$ is $\mathcal F_{l_n}$-measurable, so it is harmless inside $\mathbb E[\cdot\mid\mathcal F_{l_n}]$.

### 3.3 Frozen gate

For every column difference $\delta v$, $\lvert\nabla P(R)\cdot\delta v-\nabla P(X)\cdot\delta v\rvert\le M_2\lVert X-R\rVert\lVert\delta v\rVert\le\tfrac92M_2H^2/(N3^N)$. So there is a deterministic shell $r_1(P,d,H,\eta)$ after which a true gap η gives at least η/2 for $g=\nabla P(R)$, in every outcome and for every pattern of height $H$. The converse is not needed. No observation-dependent derivative enters an averaged estimate: $g$ is a single $\mathcal F_{N-1}$-measurable vector for the whole shell.

## 4. B3 · Real frequencies and vector labels

### 4.1 The real-frequency moving-block lemma

**Claim.** Fix $b\ge2$ and $0<\delta<D$. For any deterministic choice of a complete block $J_n$ among the $K$ retained odd slots below $B_n$ (LS-28 §3 interface),

~~~math
\lim_{r\to\infty}\ \sup_{\delta\le|\xi|\le D}\ \frac1N\sum_{n\ {\rm retained}}|M_n(\xi)|=0 ,
~~~

and the LS-28 §3 rate (1) holds uniformly in $\xi$ with $D_0$ replaced by $\lvert\xi\rvert$ and implied constants depending only on $b$ and δ.

**Reconstruction and the changes for real ξ.**

1. *Linear denominator.* $\xi b^na_m=2\xi3^{x-m}/m$, with $3^{x-m}=3N3^{\theta_n}9^i$ for $m=B_n-(2i+1)$. Replacing $1/m$ by $1/x$ gives $6\xi9^it_n$. The error in the mean is $\ll\lvert\xi\rvert(r+2K+2)9^K/(wN)$, which is uniform for $\lvert\xi\rvert\le D$. T4b certified the per-term inequality at all 40,063 retained starts of the three bases.
2. *Fixed interval, exact endpoint term.* Put $f_I(t)=\sum_{i\in I}e(6\xi9^it)$. For every real $a<b$ the closed form is

~~~math
\int_a^b|f_I(t)|^2\,dt=(b-a)|I|+\sum_{i\ne j}\frac{e(c_{ij}b)-e(c_{ij}a)}{2\pi i\,c_{ij}},\qquad c_{ij}=6\xi(9^i-9^j),
~~~

   so the integral differs from $(b-a)\lvert I\rvert$ by at most $\sigma/(6\pi\lvert\xi\rvert)$, where

~~~math
\sigma=\sum_{i\ne j\ge0}\frac1{|9^i-9^j|}\le\frac94\sum_{j\ge1}j\,9^{-j}=\frac{81}{256}<0.32 .
~~~

   The bound is **uniform in $K$ and in the interval $I$**. This is sharper than counting incomplete periods of length $1/\lvert\xi\rvert$, which gives $(L+2/\lvert\xi\rvert)\lvert I\rvert$ on a $t$-range of length $L$ and also suffices. For a bounded monotone weight, as on each monotone piece of the substitution $t=T(v)$, the second mean value theorem gives the same additive $O(1/\lvert\xi\rvert)$ endpoint term, multiplied by the weight bound. T4a checked σ exactly for $K\le40$ and the closed form against a quadrature.
3. *Mesh.* The base-3 parity case and the LS-26 residue mesh $q\le\sqrt N$, $\lvert q\alpha-2a'\rvert\le2/Q$ do not depend on ξ, and neither do the slope $A$, the resets $\le\lvert A\rvert+2$ or the stationary region $\lvert g\rvert<K^{-1/2}$. On each monotone piece with $\lvert T'\rvert\ge c$, item 2 gives an integral of at most $c^{-1}\bigl(9\lvert I\rvert+O(1/\delta)\bigr)$. So the $\lvert A\rvert\ge2$ case costs $O(K+1/\delta)$. The $\lvert A\rvert<2$ case costs $O(K^{3/2}+K^{1/2}/\delta)$, with the stationary point charged at $K^2$ as before. The derivative bound becomes $\lvert G'\rvert\ll\lvert\xi\rvert K9^K(1+\lvert A\rvert)$. The second moment is therefore

~~~math
\sum_n|f_I(t_n)|^2\ll_b N\Bigl(K^{3/2}+\frac{K^{1/2}}{\delta}+\frac{|\xi|K9^K}{\sqrt N}\Bigr).
~~~

4. *Moving endpoints and Cauchy–Schwarz.* These steps are unchanged, with $w\ge K/5$. On kept starts,

~~~math
\frac1N\sum_n|M_n(\xi)|\ll_b\frac{|\xi|(r+2K+2)9^K}{wN}+\frac1J+\frac1K
+(J+1)\Bigl(K^{-1/4}+\frac{K^{-3/4}}{\sqrt\delta}+\sqrt{\frac{|\xi|9^K}{K\sqrt N}}\Bigr).
~~~

5. *Sup outside the sum.* Every constant above is uniform over $\delta\le\lvert\xi\rvert\le D$, so the bound for each ξ is a bound for the supremum. Taking $J=\lceil K^{1/8}\rceil$ gives a rate $O_{b,\delta}(K^{-1/8})$ uniformly. **No pointwise limit is interchanged with the supremum.**
6. *Negative ξ.* $M_n(-\xi)=\overline{M_n(\xi)}$. T4b found $\lvert M_n(\xi)\rvert=\lvert M_n(-\xi)\rvert$ to $10^{-12}$.
7. *Growing frequencies.* With δ fixed and $\delta\le\lvert\xi\rvert\le\sqrt N/9^K$, the first term is at most $(r+2K+2)/(w\sqrt N)$ and the square root is at most $K^{-1/2}$. The rate survives, with constants depending on $b$ and δ. **The answer to the packet's question is yes:** growing $\lvert\xi\rvert$ with $\lvert\xi\rvert9^K\le\sqrt N$ is allowed under a fixed lower cutoff.
8. *The lower cutoff is necessary.* $\lvert\xi b^na_m\rvert\le54\lvert\xi\rvert9^K$. For $\lvert\xi\rvert\ll9^{-K}$ every phase is nearly $0$ and $M_n\approx1$. As $\delta\to0$ the endpoint term $1/\delta$ blows up. T4b, a finite measurement, gave mean $\lvert M_n\rvert=1.0000$ at $\xi=\pm10^{-18},\pm10^{-20}$ for $b=2,3,10$. In every case with $\lvert\xi\rvert\ge1/4$, including irrational and negative ξ, the mean of $\lvert M_n\rvert^2$ was within $0.0042$ of $1/w$.

**Scope note.** Items 3–4 inherit the LS-28 §3 accounting of resets, the stationary region and rounding unchanged, because those depend only on θ, $A$ and the mesh, never on the frequency. I re-derived only the frequency-dependent steps. A builder should write the real-ξ mesh out in full with the explicit $1/\delta$ terms.

### 4.2 Vector labels and the sampling step

In shell $r$ the linearized phase on a fresh block β is $e\bigl(hb^n\sum_{m\in\beta}a_m\,c_{\lambda(m)}\bigr)$, with **real** coefficients $c_\ell=g\cdot v_\ell$ common to all starts of the shell. Every full block carries each label $0,\dots,w_r-1$ exactly once. So the multiset of columns on $J_n$ is the same at every start, and so are the mode column, the exceptional label and the projected frequency.

1. *Mode.* Let $v_\star$ be a most frequent **integer column** among $v_0,\dots,v_{w-1}$, with a deterministic tie-break. Its multiplicity is $f\ge w/(2H+1)^d$.
2. *Exceptional label, the η/4 rule.* From $\lvert g\cdot(v_u-v_\star)\rvert+\lvert g\cdot(v_v-v_\star)\rvert\ge\lvert g\cdot(v_u-v_v)\rvert\ge\eta/2$, one of $u,v$, called $\ell^*$, has $\lvert g\cdot(v_{\ell^*}-v_\star)\rvert\ge\eta/4$. In particular $v_{\ell^*}\ne v_\star$, so $f\le w-1$.
   **Correction to any verbatim import.** LS-29 §3 takes the *least label whose value differs from the mode*. With integer coefficients that label has $\lvert d\rvert\ge1$. With real projections, a column can differ from $v_\star$ while having the same projection, which gives $d=0$, $\mu_0=1$ and only the trivial bound. T3 found 9 such configurations with a positive frozen gap. The packet's η/4 rule is the correct one.
3. *Conditioning order.* Put $T=\{\ell:v_\ell=v_\star\}\cup\{\ell^*\}$, $s=f+1$, $d=g\cdot(v_{\ell^*}-v_\star)$ and $a=g\cdot v_\star$. Expose the positions of labels outside $T$. Conditional on that exposure, $E[\Phi_J\mid G]=\Xi_G\cdot s^{-1}\sum_{j\in S_G}e(h\,d\,b^na_j)$, and the averaged second moment is $\lvert\mu\rvert^2+\frac{w-s}{s(w-1)}(1-\lvert\mu\rvert^2)$ with $\mu=M_n(hd)$. **Average back over the exposure, then take the modulus.** This gives $\lvert\mathbb E\Phi_J\rvert\le\lvert M_n(\xi_r)\rvert+((2H+1)^d/w)^{1/2}$ with $\xi_r=hd$, so $\lvert h\rvert\eta/4\le\lvert\xi_r\rvert\le2H\lvert h\rvert G_1$. The reverse order fails. T3's worst-exposure control has $\mu=0$ but $\max_G\lvert E[\Phi\mid G]\rvert^2=1>1/s$, and across T3 some exposure exceeded $\lvert\mu\rvert^2+1/s$ by $0.63$.
4. *Measurability of the choice.* $T$, $\ell^*$, $d$ and $a$ are functions of $g=\nabla P(R)$, which is $\mathcal F_{N-1}$-measurable, and of the restriction, which is deterministic within the union bound. **The exceptional label may depend on the past but not on $\pi_{J_n}$, which is unexposed and independent of $\mathcal F_{l_n}$.** The averaging in step 3 is therefore over the true conditional law.
5. *Finitely many differences.* For fixed $(d,H)$ the difference $v_{\ell^*}-v_\star$ ranges over at most $(4H+1)^d$ integer vectors. So for every restriction and shell, $\sum_n\max\lvert M_n(hg\cdot\delta v)\rvert$ over the *retained* differences, those with $\lvert hg\cdot\delta v\rvert\ge\lvert h\rvert\eta/4$, is at most $(4H+1)^d\sup_{\delta\le\lvert\xi\rvert\le D}\sum_n\lvert M_n(\xi)\rvert=o(N)$ by §4.1. Differences with small projection are never selected, by step 2. In fact one ξ per shell suffices, so the finite sum is a safety margin.

T2 checked the whole chain at 1,758 (start, frequency, polynomial) cases, with exact rational phases reduced modulo one: the actual nonlinear conditional mean over $J_n$, its linearization and the exact sampling bound. The linearization gap was below $2\pi\lvert h\rvert\max b^n\lvert E_n\rvert$, and $\lvert A^{\rm lin}\rvert$ never exceeded the exact sampling bound by more than $5.6\times10^{-16}$. That excess is floating rounding, and it occurs where $s=w$ and the bound is an equality.

## 5. B4 · Concentration and simultaneity

### 5.1 The concentration event

Fix $(b,h,d,H,P,\varepsilon)$ and late shells $r$. For each restriction $\bar c$, each net point $y'$ of $C_0$ at radius $3^{-4N}$ and each retained $n$, put $V_n=Z^{\rm tr}_n-A_n$, with $\lvert V_n\rvert\le2$. Here $Z^{\rm tr}_n$ is $\mathcal F_{u_n}$-measurable and $A_n$ is $\mathcal F_{l_n}$-measurable. Nesting holds: $B_{n+8K}-B_n>8K\alpha-2\ge3K$, since $8\log_32-3>2$, so $u_n\le l_{n+8K}$. Along each residue class modulo $8K$ the partial sums form a martingale with at most $N/K$ terms. LS-29 §5 then gives verbatim, at **every** partial prefix,

~~~math
\Pr(E_r)\le4(4N+1)\exp\Bigl(H_r+d\,w_r\ln(2H+1)-\frac{\varepsilon^2N}{1024K_r}\Bigr).
~~~

Under (S) this is summable, because $Kd\,w\ln(2H+1)/N\le dK^2\ln(2H+1)/(3N)\to0$. Borel–Cantelli applies, and Ω\* is the intersection over the countable index set $(b\ge2,h\ne0,d\ge1,H\ge1,P\in F[x_1,\dots,x_d],\varepsilon\in\mathbb Q_{>0})$.

* **No union over slopes.** $A_n$ is the actual conditional mean of the actual truncated phase. The slope $g$, the gate η, the pair $(u,v)$ and the label $\ell^*$ enter only the pathwise bound of layer 2. They are functions of the restriction and of $R$, so neither the event nor its cost depends on them.
* **The four points are distinct:** the true point $X$ in the Weyl sum, its truncation $X_{u_n}$ in $Z^{\rm tr}$, the frozen vector $R$ used only for $g$, and the net point $y'$ for the background. The last costs $2\pi\lvert h\rvert3^{3N-4N}$ per term.

### 5.2 Restoring everything before the Weyl limit

Per late shell and prefix, the Weyl sum at $y\in C_0$ is at most the sum of six terms. Dividing by $N$, every term except ε tends to $0$ uniformly in $y\in C_0$ and over the stratum.

* $O_b(r+K+1)$ for excluded starts, including partial prefixes.
* $(4N+1)\cdot2\pi\lvert h\rvert\cdot18G_1H3^{-K}$ for the tails.
* $(4N+1)2\pi\lvert h\rvert3^{-N}$ for the net.
* $\varepsilon N$ for the martingale.
* $(4N+1)\cdot2\pi\lvert h\rvert\frac{243}{16}M_2H^2\frac{9^K}{N3^N}$ for the linearization.
* $\sup_\xi\sum_n\lvert M_n(\xi)\rvert+(4N+1)((2H+1)^d/w_r)^{1/2}$ for sampling.

Shells before $\max(r_*,r_2(\omega))$ form a fixed initial segment, charged $1$ each. The summation over shells and the final partial shell proceed as in LS-29 Theorem 5.1. The early-shell requirements are $w_r>\max(u,v)$, $K_r\ge3$, $K_r\le r/4$ and the gate threshold $r_1$. They make up a deterministic $r_*(P,d,H,u,v,\eta)$, so the uniformity statement is honest.

### 5.3 Pathwise implication and simultaneity

On Ω\* take any pattern passing the true gate. For $r\ge r_*$ its restriction is one of the enumerated restrictions, and its frozen gate holds. Layer 2 then bounds every $\lvert A_n\rvert$ in the shell, and layer 3 bounds the martingale. **The pattern, $y$ and $(u,v,\eta)$ may all depend on ω.** No probability is computed for any of them. Every integer base uses the same law and the same Ω\*. Each $b$ has its own shells of observations and its own countable family of events, and α enters only the deterministic estimates. No uniform rate is claimed across $P$, η, pairs, bases or frequencies.

## 6. Critical points

### 6.1 Coordinates on the attainable affine space

$X=\ell v_0+\sum_i(v_i-v_0)W_i$, because $\sum_iW_i=\ell$ and all sums converge absolutely. So $X\in\ell v_0+V$. Choose labels $i_1,\dots,i_k$ (all $\ne0$) with $b_j=v_{i_j}-v_0$ a basis of $V$. The actual column differences span $V$ by definition. Every $v_i-v_0$ has rational coordinates $q_i$ in this basis, and $Y=\sum_iq_iW_i$. Let $\Lambda$ be a rational left inverse of the basis matrix, for example $(B^{\top}B)^{-1}B^{\top}$. Then $Y=\Lambda(X-\ell v_0)$. For $P\in F[x]$, $Q(Y)=P(\ell v_0+\sum_jY_jb_j)\in F[Y]$, **because $\ell\in F$, $v_0\in\mathbb Z^d$ and $b_j\in\mathbb Z^d$.** "Nonconstant on the affine space" means exactly that $Q$ is a nonconstant polynomial, since $F$ is infinite. The tangent derivative is $\partial_jQ(Y)=\nabla P(X)\cdot(v_{i_j}-v_0)$, which is a gate for the pair $(i_j,0)$. The general pair satisfies $\nabla P(X)\cdot(v_u-v_v)=\nabla_YQ\cdot(q_u-q_v)$.

### 6.2 Descent (D), without A3

**Claim.** On Ω\*, $Y$ is algebraically independent over $F$ for every pattern and every such basis.

*Proof.* Suppose some nonzero element of $F[Y]$ vanishes at $Y$. Let $R$ be one of **least total degree**. A nonzero constant cannot vanish, so $\deg R\ge1$. In characteristic zero some $\partial_jR$ is a nonzero polynomial of smaller degree, so $\partial_jR(Y)\ne0$ by minimality. Lift it: $\hat R(x)=R(\Lambda(x-\ell v_0))\in F[x_1,\dots,x_d]$, with Λ rational and $\ell\in F$. Then $\hat R(X)=0$ and $\nabla\hat R(X)\cdot(v_{i_j}-v_0)=\partial_jR(Y)\ne0$. So $(i_j,0)$ with some rational $\eta\le\lvert\partial_jR(Y)\rvert$ is a regular stratum for $\hat R$, which is one of the countably many polynomials in Ω\*. (R) at $y=0\in C_0$ makes $0+\hat R(X)=0$ absolutely normal. But $b^n\cdot0=0$, so the Weyl mean is $1$. This contradiction proves the claim. $\square$

**Consequences.** If $P$ is nonconstant on the affine space, some $\partial_jQ$ is a nonzero polynomial, so $\partial_jQ(Y)\ne0$, and (R) applies with the pair $(i_j,0)$. This is (N). Moreover $F(X)=F(Y)$, because $X=\ell v_0+BY$ and $Y=\Lambda(X-\ell v_0)$. Hence $\mathrm{trdeg}_FF(X)=\dim V$ simultaneously for all post-selected patterns. In particular every proper nonempty union is transcendental over $F$.

### 6.3 Every subtlety the brief listed

* *$Q$ constant on the space.* Then $P(X)$ is a fixed element of $F$, and nothing is claimed. Examples: $x_1+x_2$ on the exhaustive pair equals ℓ, and $x_1-x_2$ with repeated coordinates equals $0$ (T5).
* *$y\ne0$.* The descent uses $y=0$ only for the auxiliary $\hat R$. The target $P$ is then handled at every $y\in C_0$.
* *$F\not\ni\ell$.* Then $Q$ has coefficients in $F(\ell)$ and the lift fails over $F$. Replace $F$ by the countable field $F(\ell)$ **before the law**. All conclusions for $F[x]\subset F(\ell)[x]$ follow.
* *Lower rank, $k<d$.* This is handled by the coordinates and the lift above. T5 checked exactly, in $\mathbb Q[\ell][x_1,x_2,x_3]$, that $\hat R$ restricts back to $R$, that its tangent derivatives along $b_1,b_2$ equal $\partial_1R,\partial_2R$, and that a non-basis pair direction $-2b_1$ gives $-2\partial_1R$. $k=0$ is the constant-pattern case and is excluded.
* *Directions not aligned with axes.* Only the derivatives along $b_j$ are used. They are tangent and are actual column differences.
* *Adaptive patterns.* Ω\* does not depend on the pattern. Λ, $R$ and $\hat R$ depend on the pattern, but $\hat R$ is always one fixed element of the countable set $F[x]$, covered by Ω\*.
* *Circularity.* (R) is proved in §§2–5 without any algebraic input. (D) uses (R) only as a black box on the fixed event. There is no circle.

### 6.4 Dependency map and the A3 route

~~~text
LS-28 §3 mesh (extended to real ξ, §4.1) ─┐
LS-29 §3 sampling (η/4 rule, §4.2) ───────┼─> (R) regular points ─> (D) descent ─> (N) and B0(1)–(4)
LS-29 §5 concentration (cost d·w·ln(2H+1))┘                          │
                                                                     └─> trdeg_F F(X) = dim V
~~~

(D) **implies** an A3-type transcendence-degree formula over any countable $F\ni\ell$. The manuscript therefore has two options. It may present A3 as an independent route proved without B, which then gives a second, redundant way past critical points. Or it may present A3 as a corollary of B. It must never use A3 inside B while also deriving A3 from B. The combined reviewer should check this diagram against the A builder's actual proof.

## 7. The B0 ladder

* **B0(1).** For distinct labels $i_1,\dots,i_k$ give label $i_j$ the column $e_j$ and every other label the column $0$. Some label lies outside the tuple, so $V=\mathbb R^k$ whether or not $0$ is in the tuple, and every nonconstant $P$ is covered. For $W_i^2$ and $W_iW_j$ the gate holds for every outcome, because every $W_i>0$: the gradients are $2W_i$ and $(W_j,W_i)$. No descent is needed there.
* **B0(2).** A union with sum $z$ has $d=1$ and $V=\mathbb R$. $z^2$ and $z(\ell-z)$ are covered. The latter has derivative $\ell-2z$. The critical value $z=\ell/2$ would make $2z-\ell=\sum(2\mathbf 1_S-1)_iW_i$ vanish, which the descent (or the linear case) excludes. The exhaustive pair $(z,\ell-z)$ lies on the line $x_1+x_2=\ell$. The diagonal $x_1+x_2$ is excluded, while $x_1x_2$, $x_1^2-x_2^2=\ell(2z-\ell)$ and similar are covered (T5).
* **B0(3).** This is (N). The background is outside $P$. A polynomial constant on the space can give a normal or a nonnormal constant, and no converse is claimed.

### 7.1 B0(4) joint tuples

Let $P_1,\dots,P_s\in F[x]$ be such that every nonzero $k\in\mathbb Z^s$ makes $\sum k_jP_j$ nonconstant on the space. Then for each base $(b^nP_j(X))_{j\le s}$ is uniformly distributed modulo one in $\mathbb T^s$. This uses the multidimensional Weyl criterion (*External input*, Kuipers–Niederreiter Ch. 1 Thm 6.2), with the integer frequency folded into $k$.

* **Monomials.** Distinct positive-degree monomials **in the independent coordinates $Y$** qualify, because a nonzero integer combination is a nonzero polynomial without constant term. Formal monomials in $x$ qualify only at full rank. With repeated coordinates, $x_1-x_2=0$ (T5).
* **Constants.** A constant coordinate makes $b^n\cdot c$ fail, so constants are excluded as standalone coordinates.
* **Backgrounds.** With a background vector $y\in C_0^s$ the background of the combination is $k\cdot y$, which is not in $C_0$. Use the product net of $C_0^s$ at radius $3^{-4N}$ instead, at cost $sH_r$, with the net error $2\pi\lVert k\rVert_13^{-N}$. (S) still makes the cost summable for fixed $s$. This is a routine variant that the builder must state.

### 7.2 B0(5) stretch items

* *Rational functions.* Take $f=P/Q$ with $P,Q\in F[x]$, where $Q$ is not identically zero on the space and $f$ is nonconstant there. (D) gives $Q(X)\ne0$ and a nonzero numerator $Q\partial_jP-P\partial_jQ$ at $X$. Stratify further by rational $\rho$ with $\lvert Q(X)\rvert\ge\rho$. Late shells give $\lvert Q\rvert\ge\rho/2$ on every continuation, since $\lVert X_t-R\rVert\le\tfrac94H/(N3^N)$ for $t\ge N-1$. Define $Z^{\rm tr}$ with a cutoff that is inactive there. Then $G_1$ and $M_2$ become constants depending on ρ. The route looks sound, but I have **not** written it in full. **Open.**
* *Uncountable coefficient sets.* A countable intersection over $F[x]$ does not cover them, as the packet says. One needs nets of coefficient vectors at radius about $3^{-4N}$. For a field generated by a compact $K_0$ of upper box dimension zero, one also needs a countable family of shapes, each the image of compact pieces of $K_0^j$ away from poles, and a diagonal schedule. Such a schedule is $K_r\le\min_{s\le s(r)}\sqrt{N/H_r(s)}$ with $s(r)\to\infty$ slowly. Each shape costs $o(N/K)$. The descent must also cover the minimal relation's coefficients. **Open.** Treat it as a new theorem, not a corollary.

## 8. Uniformity limits and quantifier traps

* **Small η.** For each label $L\ge1$ take the pattern $\mathbf 1_{\{L\}}$, $P=t^2$ and the pair $(L,0)$. The gate value is $2W_L\le\tfrac92/(m_L3^{m_L})$, with $m_L=\min D_L\to\infty$. For $n$ with $b^nW_L^2\le\delta/(2\pi)$ every Weyl term is within δ of $1$, and the number of such $n$ tends to infinity with $L$. So no rate is uniform over η → 0, nor over pairs that are not fixed. The LS-29 §5 controls for unbounded $H$, unbounded $h$ and all bases transfer unchanged through linear $P$.
* **Preassigned patterns.** A distinct proof per preassigned pattern, or a statement for almost every background only, would be weaker. The reconstruction above gives neither weakness: one Ω\* serves all patterns, all $y\in C_0$ and all bases.
* **Restrictions just outside the active labels.** Labels $\ge w_r$ first occur beyond $u_n$. They enter only through the tail and the next shell's $R$, so a pattern changed there is still covered by the same enumerated restriction (§1).
* **Deterministic slots.** Index 1 and the remainder slots lie in $R$ or in tails. They never lie in $(l_n,u_n]$ for a retained start.
* **Zero and sign-changing slopes.** The stratum is per pair. As $R\to X$ the frozen projection settles in late shells. A critical $X$ for a polynomial nonconstant on the space is excluded on Ω\* by (D).

## 9. Hail receipt (finite facts only)

The script was written independently for this review. It is embedded in full in the appendix for replay, because it was not committed to the repository and the review's write scope is this file only. It uses exact `Fraction` arithmetic, exact Gaussian rationals, and phases reduced modulo one exactly before a single floating exponential. T4b uses 60-digit `Decimal` for irrational frequencies, and is a finite measurement. Every check goes through an explicit counter, with no `assert`, so `-O` cannot skip checks.

| Item | Value |
|---|---|
| Host | `Hail`, `Linux 7.0.0-43-generic x86_64`, `Python 3.14.4` |
| Script SHA-256 | `37fdd096bc9bf6e8c63a7507a9f2fd624d80352eaf6b8d2f3d48abc40f12b5ae` (identical before upload and on Hail) |
| Commands | `D=$(mktemp -d /tmp/b82indep.XXXXXX)`; `python3 -I -B b82_indep_check.py > out_plain.txt`; `python3 -I -B -O b82_indep_check.py > out_opt.txt`; `cmp out_plain.txt out_opt.txt` |
| Exit status | both 0. Wall time 31.9 s and 37.2 s |
| Result | `== checks run: 84740  failures: 0`, `ALL CHECKS PASSED` |
| Output SHA-256 | `0bd24a86c4f454c42cf93aeb67206da045dce0b0f8924b08fb59d006d7ba343f` for both runs (**byte-identical**, 174 lines) |
| Cleanup | `/tmp/b82indep.ShgE51` removed. A later `ls -d` reports it absent. `~/wave3b-timing` was not touched. WSL was not used |
| Cross-platform | A Windows replay (Python 3.13.13) agrees except for one rounding-level line: T2's excess $5.551\times10^{-16}$ on Hail against $4.441\times10^{-16}$ locally (libm). Both are within the stated $10^{-12}$ tolerance |

**What each block establishes, as finite facts:**

* **T1, B2 estimates (exact).** Shells $r=3,4,5$ with $(K,w)=(6,2),(9,3)$ and bases $2,3,5,10$ ($2,10$ at $r=5$). Four polynomials: $t^2$, $t^3-\tfrac32t+\tfrac13$, $x_1x_2$ and $x_1^2-3x_1x_2+\tfrac12x_2^3-x_2$. Block permutations are seeded. $K\le r/4$ is relaxed, which is legitimate because the inequalities are deterministic for every $K$.
  * At all 8,812 retained (start, polynomial) pairs all four B2 bounds, the sharp quadratic bound and the gate transfer hold exactly.
  * The exact square identity holds at 2,203 starts.
  * Measured maxima are $(\lVert L-R\rVert+\lVert\Delta\rVert)N3^N\le4.21$ (bound $\tfrac94H$), $b^n\lVert\Delta\rVert/9^K\le11.4$ (bound $\tfrac{27}4H$) and $3^Kb^n\sum_{m>u_n}a_m\le5.09$ (bound 18).
  * The intercept $P(R)$ leaves a distance above $1/20$ from the integers at 89% of the pairs.
* **T2, conditional moments of nonlinear phases.** 1,758 cases: (r, K, w) = (3,9,3), (4,9,3), (4,12,4); $h\in\{1,-2\}$; bases $2,3,10$; $t^2$, $t^3-t$ and $x_1x_2$. Exact enumeration over the permutations of $J_n$ gives $\lvert A-A^{\rm lin}\rvert\le2\pi\lvert h\rvert\max b^n\lvert E_n\rvert$ and $\lvert A^{\rm lin}\rvert\le$ the exact sampling bound at the real frequency $hd$. The η/4 rule held in every case.
* **T3, exact sampling lemma with real projections.** 269 cases with $w=3,\dots,6$, $d=2$, $H=1$ and rational $g$. Exact Gaussian-rational units $i^a((3+4i)/5)^b$, raised to $q\cdot c_\ell$, make the real coefficients exact. Every case satisfies the fibre identity, uniformity of $S_G$, the exact second-moment identity, $\lvert\mathbb E\Phi\rvert^2\le$ the averaged moment and $1/s<(2H+1)^d/w$. Two negative controls: the LS-29 smallest-label rule gives zero projected frequency in 9 gap-positive cases, and a worst exposure attains $\lvert E[\Phi\mid G]\rvert^2=1$ with $\mu=0$.
* **T4, real frequencies.**
  * σ, computed exactly for $K\le40$, is at most $0.32$.
  * The closed form matches a quadrature at $\xi=\pm0.37,1,\sqrt2,0.05$, within the endpoint allowance $\sigma/(6\pi\lvert\xi\rvert)$.
  * For $\xi\to0$ the integral tends to $(b-a)\lvert I\rvert^2$.
  * The linear-denominator inequality holds at every retained start for $r=8$, $(K,w)=(12,4)$ and bases $2,3,10$.
  * On the same data, mean $\lvert M\rvert^2$ lies in $[0.2458,0.2537]$ against $1/w=0.25$ for 14 real frequencies with $\lvert\xi\rvert\ge1/4$, and equals $1.0000$ at $\lvert\xi\rvert\le10^{-18}$.
  * $\lvert M(\xi)\rvert=\lvert M(-\xi)\rvert$ holds to $10^{-12}$.
  * This is a finite measurement only. It does not show $o(N)$.
* **T5, exact algebra over $\mathbb Q[\ell]$.**
  * Affine restrictions on the exhaustive pair: $x_1+x_2\mapsto\ell$ and $x_1+x_2-\ell\mapsto0$ are excluded, while $x_1x_2$ and $x_1^2-x_2^2$ are covered.
  * The repeated coordinate gives $x_1-x_2\mapsto0$ and $x_1x_2\mapsto Y^2$.
  * $z(\ell-z)$ has derivative $\ell-2z$, and its critical-point relation $2z-\ell$ is regular.
  * The lower-rank lift checks from §6.3 pass, with rank 2 in dimension 3 and an exact Λ.
  * Descent in $\mathbb Q(\sqrt2)$: $(Y^2-2)^2$ is critical at $\sqrt2$, and the minimal relation $Y^2-2$ has nonzero derivative there. $Y^3$ at $0$ reduces to $Y$.
  * Random characteristic-zero partial-derivative checks pass.

## 10. Earliest gaps, corrections and the strongest objection

1. **No gap in B0(1)–(4), B1–B4 at reconstruction level.** The earliest *corrections* are listed below.
   * (a) The η/4 exceptional-label rule is mandatory. LS-29 §3's least-label rule fails for real projections (§4.2).
   * (b) The B2 constants are $\tfrac94H/(N3^N)$, $\tfrac{27}4H9^K$, $\tfrac{243}{16}M_2H^29^K/(N3^N)$ and $18G_1H3^{-K}$. The quadratic term is $9^K$, not $81^K$ (§3.1).
   * (c) The real-ξ mesh has an additive $O(1/\lvert\xi\rvert)$ endpoint term, uniform in $K$. The supremum-outside bound and growing frequencies hold for fixed δ (§4.1).
   * (d) $F$ must contain ℓ, or be enlarged before the law (§6.3).
   * (e) B0(4) with backgrounds needs product nets (§7.1).
   * (f) The descent **produces** the transcendence-degree formula. The dependency map must place A3 downstream of B, or keep it fully independent (§6.4).
2. **Earliest open item:** B0(5), both rational functions and uncountable coefficients (§7.2).
3. **Strongest objection.** Everything rests on one deterministic estimate, the LS-28 §3 mesh, which has had cross-model review only. I extended it to real frequencies by re-deriving only the frequency-dependent steps. If that mesh has a hidden error in the reset or stationary-point accounting, (R) fails. Through (D), a simultaneous transcendence claim for uncountably many post-selected patterns would then fail with it. That claim is strong enough to deserve its own adversarial check.
4. **Next decisive test.** Compare the builder's written real-ξ mesh line by line with §4.1, including the δ-dependent terms. Have the combined reviewer check §6.4 against the A builder's proof. Have a fresh reviewer try to break (D) on an explicit low-dimensional family, for example the exhaustive pair, by searching for an $F$-algebraic relation between $W_0$ and $W_1$ with small height, using certified intervals. A finite search can only fail to find one. It cannot confirm (D).

Cross-model review is not independent human peer review. Finite checks establish finite facts only. No benchmark status changes.

## Appendix · Replay script

<details>
<summary><code>b82_indep_check.py</code> (SHA-256 <code>37fdd096…12b5ae</code>). Run with <code>python3 -I -B</code> and <code>python3 -I -B -O</code> from an empty directory.</summary>

~~~python
#!/usr/bin/env python3
"""Phase 82 Package B independent blind reconstruction: finite checks.

Finite facts only. Exact rational arithmetic (fractions.Fraction) wherever a
claim is certified; phases are reduced modulo one exactly before a single
floating exponential (error <= 1e-14 per term, budgeted explicitly). Decimal
(60 digits) is used for irrational frequencies in T4b, which is a finite
measurement and certifies nothing asymptotic.

No assert statements: every check goes through check(), so the output is
identical under -O.
"""
import itertools
import math
import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

FAILS = []
NCHECK = [0]


def check(cond, label):
    NCHECK[0] += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def a_m(m):
    return Fr(2, m * 3 ** m)


def floor_log3(z):
    e = max(0, int(z.bit_length() * 0.6309297535714574) - 2)
    while 3 ** (e + 1) <= z:
        e += 1
    while 3 ** e > z:
        e -= 1
    return e


def frac1(q):
    """Exact fractional part of a Fraction, returned as Fraction in [0,1)."""
    return q - (q.numerator // q.denominator)


def dist_int(q):
    f = frac1(q)
    return min(f, 1 - f)


def ex(q):
    """e(q) for a Fraction q: exact reduction mod 1, then one float exp."""
    f = float(frac1(q))
    return complex(math.cos(2 * math.pi * f), math.sin(2 * math.pi * f))


# ---------------------------------------------------------------- law
def build_labels(rmax, w, rng):
    """B law with a constant block width w (deterministic estimates do not
    depend on the law; the width is decoupled from K for testing)."""
    lab = {1: 0}
    shell = {}
    for t in range(1, rmax + 1):
        Nt = 3 ** t
        q = Nt // w
        s = Nt - q * w
        for blk in range(q):
            perm = list(range(w))
            rng.shuffle(perm)
            for k in range(w):
                lab[Nt + 2 * (blk * w + k)] = perm[k]
        for k in range(s):
            lab[Nt + 2 * (q * w + k)] = k
        shell[t] = (q, s)
    return lab, shell


def prefix_sums(lab, cols, d, mmax):
    """X[t] for every integer 0 <= t <= mmax (odd slots only contribute)."""
    X = [None] * (mmax + 1)
    cur = [Fr(0)] * d
    for t in range(mmax + 1):
        if t % 2 == 1:
            c = cols[lab[t]]
            am = a_m(t)
            cur = [cur[i] + am * c[i] for i in range(d)]
        X[t] = tuple(cur)
    return X


# ---------------------------------------------------------------- polys
class Pol:
    """Polynomial over Q in nv variables: dict exponent-tuple -> Fraction."""

    def __init__(self, t, nv):
        self.t = {k: Fr(v) for k, v in t.items() if v != 0}
        self.nv = nv

    @staticmethod
    def var(i, nv):
        e = [0] * nv
        e[i] = 1
        return Pol({tuple(e): 1}, nv)

    @staticmethod
    def const(c, nv):
        return Pol({(0,) * nv: c}, nv)

    def __add__(self, o):
        if not isinstance(o, Pol):
            o = Pol.const(o, self.nv)
        t = dict(self.t)
        for k, v in o.t.items():
            t[k] = t.get(k, 0) + v
        return Pol(t, self.nv)

    __radd__ = __add__

    def __neg__(self):
        return Pol({k: -v for k, v in self.t.items()}, self.nv)

    def __sub__(self, o):
        return self + (-o if isinstance(o, Pol) else Pol.const(-Fr(o), self.nv))

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, Pol):
            return Pol({k: v * Fr(o) for k, v in self.t.items()}, self.nv)
        t = {}
        for k1, v1 in self.t.items():
            for k2, v2 in o.t.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                t[k] = t.get(k, 0) + v1 * v2
        return Pol(t, self.nv)

    __rmul__ = __mul__

    def __pow__(self, n):
        r = Pol.const(1, self.nv)
        for _ in range(n):
            r = r * self
        return r

    def __eq__(self, o):
        return isinstance(o, Pol) and (self - o).t == {}

    def deriv(self, i):
        t = {}
        for k, v in self.t.items():
            if k[i] > 0:
                k2 = list(k)
                k2[i] -= 1
                t[tuple(k2)] = t.get(tuple(k2), 0) + v * k[i]
        return Pol(t, self.nv)

    def deg(self):
        return max((sum(k) for k in self.t), default=-1)

    def ev(self, x):
        s = Fr(0)
        for k, v in self.t.items():
            p = v
            for xi, e in zip(x, k):
                if e:
                    p *= xi ** e
            s += p
        return s

    def subs(self, imgs, nv2):
        r = Pol({}, nv2)
        for k, v in self.t.items():
            p = Pol.const(v, nv2)
            for img, e in zip(imgs, k):
                if e:
                    p = p * (img ** e)
            r = r + p
        return r

    def abs_sup(self, H):
        """sup over the box |x_i| <= H of |P|, crude: sum |c| H^deg."""
        return sum(abs(v) * Fr(H) ** sum(k) for k, v in self.t.items())

    def is_zero(self):
        return self.t == {}


def grad(P):
    return [P.deriv(i) for i in range(P.nv)]


def M2_bound(P, H):
    return sum(P.deriv(j).deriv(k).abs_sup(H) for j in range(P.nv) for k in range(P.nv))


def G1_bound(P, H):
    return sum(P.deriv(j).abs_sup(H) for j in range(P.nv))


def ninf(v):
    return max(abs(x) for x in v)


def dot(g, v):
    return sum(Fr(a) * Fr(b) for a, b in zip(g, v))


# ---------------------------------------------------------------- geometry
def observations(b, r, K, w, shell):
    N = 3 ** r
    q, s = shell[r]
    E = N + 2 * q * w
    res = []
    n = 0
    while b ** n < 3 ** N:
        n += 1
    while b ** n < 3 ** (3 * N):
        bn = b ** n
        fx = floor_log3(bn)  # floor(x)
        B = 2 * ((fx - r) // 2)
        l, u = B - 2 * K, B + K
        kept = (l >= N) and (u < E)
        res.append((n, bn, B, l, u, kept))
        n += 1
    return res, E


def J_block(N, l, B, w):
    a0 = (l + 1 - N) // 2
    qb = -(-a0 // w)
    J = [N + 2 * (qb * w + k) for k in range(w)]
    return J


# ================================================================ T1
def T1():
    print("== T1 frozen slope, exact intercept, Taylor and tail (exact rationals)")
    rng = random.Random(8201)
    polys = []
    t1 = Pol.var(0, 1)
    polys.append(("t^2", 1, t1 ** 2))
    polys.append(("t^3-3t/2+1/3", 1, t1 ** 3 - t1 * Fr(3, 2) + Fr(1, 3)))
    x1, x2 = Pol.var(0, 2), Pol.var(1, 2)
    polys.append(("x1*x2", 2, x1 * x2))
    polys.append(("x1^2-3x1x2+x2^3/2-x2", 2, x1 ** 2 - 3 * x1 * x2 + x2 ** 3 * Fr(1, 2) - x2))
    configs = [(3, 6, 2), (3, 9, 3), (4, 6, 2), (4, 9, 3), (5, 9, 3)]
    summary = []
    sq_identity_ok = 0
    for (r, K, w) in configs:
        N = 3 ** r
        lab, shell = build_labels(r + 1, w, rng)
        mmax = 3 ** (r + 2) - 2
        for (pname, d, P) in polys:
            H = 1 if d == 1 else 2
            # nonconstant columns on labels 0..w-1
            if d == 1:
                cols = {i: ((1, -1, 0, 1, -1)[i % 5],) for i in range(w + 1)}
            else:
                base = [(1, 0), (0, 1), (-2, 1), (1, 2), (2, -1)]
                cols = {i: base[i % 5] for i in range(w + 1)}
            X = prefix_sums(lab, cols, d, mmax)
            XT = X[mmax]
            tailT = Fr(9, 4) / (mmax * 3 ** mmax)  # crude bound on beyond-T tail
            R = X[N - 1]
            gR = [g.ev(R) for g in grad(P)]
            M2 = M2_bound(P, H)
            G1 = G1_bound(P, H)
            bases = [2, 3, 5, 10] if r <= 4 else [2, 10]
            for b in bases:
                obs, E = observations(b, r, K, w, shell)
                kept = [o for o in obs if o[5]]
                mx = {"LR+D": Fr(0), "bD/9K": Fr(0), "bE/sharp": Fr(0),
                      "bD2/sharp": Fr(0), "bD2/crude": Fr(0), "tail3K": Fr(0),
                      "Ptail3K": Fr(0)}
                bigint = 0
                for (n, bn, B, l, u, _) in kept:
                    L, U = X[l], X[u]
                    D = tuple(U[i] - L[i] for i in range(d))
                    LR = tuple(L[i] - R[i] for i in range(d))
                    PU, PL = P.ev(U), P.ev(L)
                    En = PU - PL - dot(gR, D)
                    nD, nLR = ninf(D), ninf(LR)
                    # (a) ||L-R|| + ||D|| <= H (9/4) / (N 3^N)
                    lhs = nLR + nD
                    check(lhs <= H * Fr(9, 4) / (N * 3 ** N), f"T1a {r},{K},{b},{pname},{n}")
                    mx["LR+D"] = max(mx["LR+D"], lhs * N * 3 ** N)
                    # (b) b^n ||D|| <= (27/4) H 9^K
                    check(bn * nD <= Fr(27, 4) * H * 9 ** K, f"T1b {r},{K},{b},{pname},{n}")
                    mx["bD/9K"] = max(mx["bD/9K"], bn * nD / 9 ** K)
                    # (c) b^n |E_n| <= M2 b^n||D|| (||L-R|| + ||D||/2) <= (243/16) M2 H^2 9^K/(N 3^N)
                    bE = bn * abs(En)
                    check(bE <= M2 * bn * nD * (nLR + nD / 2), f"T1c1 {r},{K},{b},{pname},{n}")
                    sharp = Fr(9 ** K, N * 3 ** N)
                    check(bE <= Fr(243, 16) * M2 * H * H * sharp, f"T1c2 {r},{K},{b},{pname},{n}")
                    mx["bE/sharp"] = max(mx["bE/sharp"], bE / sharp)
                    # quadratic term: sharp 9^K 3^-N / N versus crude 81^K 3^-N
                    bD2 = bn * nD * nD
                    mx["bD2/sharp"] = max(mx["bD2/sharp"], bD2 / sharp)
                    mx["bD2/crude"] = max(mx["bD2/crude"], bD2 / Fr(81 ** K, 3 ** N))
                    check(bD2 <= Fr(27, 4) * Fr(9, 4) * H * H * sharp, f"T1q {r},{K},{b},{pname},{n}")
                    # (e) tail: b^n sum_{m>u} a_m <= 18 3^-K ; P-tail <= G1 H 18 3^-K
                    u1 = u + 1 if u % 2 == 0 else u + 2
                    tb = bn * Fr(9, 4) / (u1 * 3 ** u1)
                    check(tb <= 18 * Fr(1, 3 ** K), f"T1e {r},{K},{b},{pname},{n}")
                    mx["tail3K"] = max(mx["tail3K"], tb * 3 ** K)
                    Pt = bn * (abs(P.ev(XT) - PU) + G1 * H * tailT)
                    check(Pt <= G1 * H * 18 * Fr(1, 3 ** K), f"T1f {r},{K},{b},{pname},{n}")
                    mx["Ptail3K"] = max(mx["Ptail3K"], Pt * 3 ** K)
                    # intercept replacement P(L_n) -> P(R): not small modulo one
                    if dist_int(bn * (PL - P.ev(R))) > Fr(1, 20):
                        bigint += 1
                    # square sign identity E_n = 2(L-R)D + D^2
                    if pname == "t^2":
                        sq_identity_ok += int(En == 2 * LR[0] * D[0] + D[0] ** 2)
                        check(En == 2 * LR[0] * D[0] + D[0] ** 2, f"T1sq {r},{K},{b},{n}")
                summary.append((r, K, w, b, pname, len(obs), len(kept), bigint,
                                float(mx["LR+D"]), float(mx["bD/9K"]), float(mx["bE/sharp"]),
                                float(mx["bD2/sharp"]), float(mx["bD2/crude"]),
                                float(mx["tail3K"]), float(mx["Ptail3K"])))
            # gate transfer: |grad P(R).dv - grad P(X).dv| <= M2 ||R-X|| ||dv||
            dv = tuple(cols[0][i] - cols[1][i] for i in range(d))
            gX = [g.ev(XT) for g in grad(P)]
            diff = abs(dot(gR, dv) - dot(gX, dv))
            check(diff <= M2 * (ninf(tuple(R[i] - XT[i] for i in range(d))) + tailT) * ninf(dv),
                  f"T1gate {r},{K},{pname}")
    print("r K w b poly  #obs #kept #intercept-not-small  max[(|L-R|+|D|)N3^N] max[b^n|D|/9^K] "
          "max[b^n|E|/(9^K/(N3^N))] max[b^n|D|^2/(9^K/(N3^N))] max[b^n|D|^2/(81^K 3^-N)] "
          "max[3^K b^n tail] max[3^K b^n|P(X)-P(X_u)|]")
    for row in summary:
        print(" ".join(f"{v:.4g}" if isinstance(v, float) else str(v) for v in row))
    print(f"T1 square identity rows: {sq_identity_ok}")


# ================================================================ T2
def T2():
    print("== T2 conditional moments of nonlinear phases over the fresh block J_n")
    rng = random.Random(8202)
    x1, x2 = Pol.var(0, 2), Pol.var(1, 2)
    t1 = Pol.var(0, 1)
    cases = [
        ("t^2", 1, t1 ** 2, 1, {0: (1,), 1: (0,), 2: (-1,), 3: (1,)}),
        ("t^3-t", 1, t1 ** 3 - t1, 1, {0: (1,), 1: (1,), 2: (0,), 3: (-1,)}),
        ("x1*x2", 2, x1 * x2, 1, {0: (1, 0), 1: (0, 1), 2: (1, 1), 3: (-1, 1)}),
    ]
    rows = []
    worst_gap = 0.0
    for (r, K, w) in [(3, 9, 3), (4, 9, 3), (4, 12, 4)]:
        N = 3 ** r
        lab, shell = build_labels(r + 1, w, rng)
        mmax = 3 ** (r + 1) + 3 * K
        for (pname, d, P, H, cols) in cases:
            X = prefix_sums(lab, cols, d, mmax)
            R = X[N - 1]
            gR = [g.ev(R) for g in grad(P)]
            M2 = M2_bound(P, H)
            # frozen exceptional label among the stratum pair (0,1)
            colsw = [cols[i] for i in range(w)]
            freq = {}
            for c in colsw:
                freq[c] = freq.get(c, 0) + 1
            mode = sorted(freq, key=lambda c: (-freq[c], c))[0]
            u_, v_ = next((i, j) for i in range(w) for j in range(i + 1, w) if cols[i] != cols[j])
            pu = abs(dot(gR, tuple(cols[u_][i] - mode[i] for i in range(d))))
            pv = abs(dot(gR, tuple(cols[v_][i] - mode[i] for i in range(d))))
            eta = abs(dot(gR, tuple(cols[u_][i] - cols[v_][i] for i in range(d))))
            lstar = u_ if pu >= pv else v_
            dproj = dot(gR, tuple(cols[lstar][i] - mode[i] for i in range(d)))
            check(eta == 0 or abs(dproj) >= eta / 4, f"T2 eta/4 {pname}")
            s = freq[mode] + 1
            for h in (1, -2):
                for b in (2, 3, 10):
                    obs, E = observations(b, r, K, w, shell)
                    kept = [o for o in obs if o[5]]
                    for (n, bn, B, l, u, _) in kept[::3]:
                        J = J_block(N, l, B, w)
                        check(J[0] > l and J[-1] <= B - 1, f"T2 J fresh {n}")
                        L = X[l]
                        U0 = X[u]
                        base_contrib = [sum(a_m(m) * cols[lab[m]][i] for m in J) for i in range(d)]
                        Aex = 0j
                        Alin = 0j
                        maxE = Fr(0)
                        for perm in itertools.permutations(range(w)):
                            Ucur = tuple(U0[i] - base_contrib[i] + sum(a_m(J[k]) * cols[perm[k]][i] for k in range(w))
                                         for i in range(d))
                            D = tuple(Ucur[i] - L[i] for i in range(d))
                            ph = P.ev(Ucur)
                            lin = P.ev(L) + dot(gR, D)
                            maxE = max(maxE, abs(bn * (ph - lin)))
                            Aex += ex(h * bn * ph)
                            Alin += ex(h * bn * lin)
                        nf = math.factorial(w)
                        Aex /= nf
                        Alin /= nf
                        # mu at the real frequency xi = h * dproj
                        mu = sum(ex(h * dproj * bn * a_m(m)) for m in J) / w
                        mu2 = abs(mu) ** 2
                        bound_exact = math.sqrt(mu2 + (w - s) / (s * (w - 1)) * (1 - mu2))
                        bound_lin = abs(mu) + math.sqrt((2 * H + 1) ** d / w)
                        tol = 1e-12
                        check(abs(Aex - Alin) <= 2 * math.pi * abs(h) * float(maxE) + tol,
                              f"T2 lin {pname},{r},{K},{b},{n},{h}")
                        check(float(maxE) <= float(Fr(243, 16) * M2 * H * H * Fr(9 ** K, N * 3 ** N)) + 1e-300,
                              f"T2 E {pname},{n}")
                        if eta > 0:
                            check(abs(Alin) <= bound_exact + tol, f"T2 samp {pname},{r},{K},{b},{n},{h}")
                            check(bound_exact <= bound_lin + tol, f"T2 samp2 {pname},{n}")
                            worst_gap = max(worst_gap, abs(Alin) - bound_exact)
                        rows.append((pname, r, K, w, b, h, n, abs(Aex), abs(Alin), abs(mu), bound_exact, float(maxE)))
    print(f"T2 rows {len(rows)}; max(|A_lin| - exact sampling bound) = {worst_gap:.3e}")
    for row in rows[:: max(1, len(rows) // 12)]:
        print("  ", row[:7], " |A|=%.6f |A_lin|=%.6f |mu|=%.6f bound=%.6f maxbE=%.3e" % row[7:])


# ================================================================ T3
class GQ:
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re, self.im = Fr(re), Fr(im)

    def __add__(self, o):
        return GQ(self.re + o.re, self.im + o.im)

    def __mul__(self, o):
        if isinstance(o, GQ):
            return GQ(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)
        return GQ(self.re * o, self.im * o)

    def conj(self):
        return GQ(self.re, -self.im)

    def n2(self):
        return self.re * self.re + self.im * self.im

    def __eq__(self, o):
        return self.re == o.re and self.im == o.im

    def pw(self, k):
        z = self if k >= 0 else self.conj()  # units only
        r = GQ(1)
        for _ in range(abs(k)):
            r = r * z
        return r


def T3():
    print("== T3 exact sampling lemma with real projected coefficients (Gaussian rationals)")
    rng = random.Random(8203)
    I = GQ(0, 1)
    pyth = GQ(Fr(3, 5), Fr(4, 5))
    gs = [(Fr(1, 2), Fr(1, 3)), (Fr(1), Fr(-1)), (Fr(2, 5), Fr(-3, 7)), (Fr(1), Fr(0))]
    colset = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    H, d = 1, 2
    ncase = 0
    ls29_trivial = 0
    worst_expo = 0
    for w in (3, 4, 5, 6):
        trials = 120 if w <= 4 else 30
        for _ in range(trials):
            cols = [rng.choice(colset) for _ in range(w)]
            if len(set(cols)) == 1:
                continue
            g = rng.choice(gs)
            qd = math.lcm(*(x.denominator for x in g))
            units = [I.pw(rng.randrange(4)) * pyth.pw(rng.randrange(4)) for _ in range(w)]
            c = [dot(g, cl) for cl in cols]
            cq = [int(x * qd) for x in c]
            freq = {}
            for cl in cols:
                freq[cl] = freq.get(cl, 0) + 1
            mode = sorted(freq, key=lambda cl: (-freq[cl], cl))[0]
            # stratum pair: first two labels with different columns
            pair = next((i, j) for i in range(w) for j in range(i + 1, w) if cols[i] != cols[j])
            eta = abs(dot(g, tuple(cols[pair[0]][k] - cols[pair[1]][k] for k in range(2))))
            proj = {i: abs(dot(g, tuple(cols[i][k] - mode[k] for k in range(2)))) for i in pair}
            lstar = pair[0] if proj[pair[0]] >= proj[pair[1]] else pair[1]
            check(proj[lstar] >= eta / 4, "T3 eta/4")
            # LS-29 rule: smallest label whose column differs from the mode
            l29 = min(i for i in range(w) if cols[i] != mode)
            if eta > 0 and dot(g, tuple(cols[l29][k] - mode[k] for k in range(2))) == 0:
                ls29_trivial += 1
            if eta == 0:
                continue
            if cols[lstar] == mode:
                check(False, "T3 lstar in mode class")
                continue
            T = [i for i in range(w) if cols[i] == mode] + [lstar]
            s = len(T)
            Tc = [i for i in range(w) if i not in T]
            dq = int(dot(g, tuple(cols[lstar][k] - mode[k] for k in range(2))) * qd)
            aq = int(dot(g, mode) * qd)
            # enumerate permutations: perm[label] = slot
            cond = {}
            total = GQ(0)
            for perm in itertools.permutations(range(w)):
                phi = GQ(1)
                for lab_ in range(w):
                    phi = phi * units[perm[lab_]].pw(cq[lab_])
                total = total + phi
                G = tuple(perm[i] for i in Tc)
                cs, cn = cond.get(G, (GQ(0), 0))
                cond[G] = (cs + phi, cn + 1)
            nf = math.factorial(w)
            EPhi = total * Fr(1, nf)
            mu = GQ(0)
            for j in range(w):
                mu = mu + units[j].pw(dq)
            mu = mu * Fr(1, w)
            subsets = {}
            second = Fr(0)
            for G, (cs, cn) in cond.items():
                SG = tuple(sorted(set(range(w)) - set(G)))
                subsets[SG] = subsets.get(SG, 0) + 1
                condmean = cs * Fr(1, cn)
                Xi = GQ(1)
                for idx, lab_ in enumerate(Tc):
                    Xi = Xi * units[G[idx]].pw(cq[lab_])
                for j in SG:
                    Xi = Xi * units[j].pw(aq)
                av = GQ(0)
                for j in SG:
                    av = av + units[j].pw(dq)
                rhs = Xi * av * Fr(1, s)
                check(condmean == rhs, f"T3 condmean w={w}")
                check(cn == math.factorial(s), "T3 fibre size")
                second += condmean.n2()
                worst_expo = max(worst_expo, float(condmean.n2() - (mu.n2() + Fr(1, s))))
            second /= len(cond)
            check(len(set(subsets.values())) == 1 and len(subsets) == math.comb(w, s), "T3 S_G uniform")
            m2 = mu.n2()
            check(second == m2 + Fr(w - s, s * (w - 1)) * (1 - m2), "T3 second moment identity")
            check(EPhi.n2() <= second, "T3 |E Phi|^2 <= averaged second moment")
            check(Fr(1, s) < Fr((2 * H + 1) ** d, w), "T3 1/s < (2H+1)^d/w")
            ncase += 1
    print(f"T3 exact cases {ncase}; LS-29 smallest-label rule gave zero projected difference "
          f"(trivial bound) in {ls29_trivial} cases with a positive frozen gap; "
          f"max over exposures of |E[Phi|G]|^2 - (|mu|^2+1/s) = {worst_expo:.4f} "
          f"(positive => no deterministic bound per exposure)")
    # deterministic worst-exposure control (LS-29 B.3 analogue, real coefficients 1/2)
    units = [GQ(1), GQ(1), GQ(1), GQ(-1), GQ(-1), GQ(-1)]
    # coefficients c = g.v with g=(1/2,0): columns (0,.),(0,.),(2,.),(2,.),(-2,.),(-2,.) -> c=0,0,1,1,-1,-1
    c = [0, 0, 1, 1, -1, -1]
    w = 6
    mode_c = -1  # tie broken by value: modes {-1,0,1} each multiplicity 2; choose -1
    T = [4, 5, 0]  # labels with c=-1 plus lstar=0 (d = 1)
    Tc = [1, 2, 3]
    cond = {}
    for perm in itertools.permutations(range(w)):
        phi = GQ(1)
        for lab_ in range(w):
            phi = phi * units[perm[lab_]].pw(c[lab_])
        G = tuple(perm[i] for i in Tc)
        cs, cn = cond.get(G, (GQ(0), 0))
        cond[G] = (cs + phi, cn + 1)
    worst = max((cs * Fr(1, cn)).n2() for cs, cn in cond.values())
    mu = GQ(0)
    for j in range(w):
        mu = mu + units[j]
    check(mu.n2() == 0 and worst == 1, "T3 worst exposure control")
    print(f"T3 worst-exposure control: mu=0, max_G |E[Phi|G]|^2 = {worst} (> 1/s = 1/3)")


# ================================================================ T4
def T4():
    print("== T4 real-frequency moving blocks")
    # (a) endpoint factor 1/|xi|: exact rational bound for sum_{i!=j} 1/|9^i-9^j|
    for Kk in (1, 2, 5, 10, 20, 40):
        sm = sum(Fr(1, abs(9 ** i - 9 ** j)) for i in range(Kk) for j in range(Kk) if i != j)
        check(sm <= Fr(8, 25), f"T4a endpoint sum K={Kk}")
        print(f"  K={Kk}: sum_(i!=j) 1/|9^i-9^j| = {float(sm):.6f} <= 0.32 (uniform in K)")
    # closed form vs fine Riemann sum (numerical illustration, float)
    def closed(xi, a, b, Kk):
        tot = complex((b - a) * Kk)
        for i in range(Kk):
            for j in range(Kk):
                if i != j:
                    cij = 6 * xi * (9 ** i - 9 ** j)
                    tot += (complex(math.cos(2 * math.pi * cij * b), math.sin(2 * math.pi * cij * b))
                            - complex(math.cos(2 * math.pi * cij * a), math.sin(2 * math.pi * cij * a))) / (
                        2j * math.pi * cij)
        return tot.real

    def riemann(xi, a, b, Kk, M):
        h = (b - a) / M
        s = 0.0
        for k in range(M):
            t = a + (k + 0.5) * h
            z = sum(complex(math.cos(2 * math.pi * 6 * xi * 9 ** i * t), math.sin(2 * math.pi * 6 * xi * 9 ** i * t))
                    for i in range(Kk))
            s += abs(z) ** 2
        return s * h

    for xi in (0.37, -0.37, 1.0, math.sqrt(2), 0.05):
        Kk = 3
        cf = closed(xi, 1 / 3, 3, Kk)
        rs = riemann(xi, 1 / 3, 3, Kk, 200000)
        end = 0.32 / (6 * math.pi * abs(xi))
        check(abs(cf - rs) < 1e-3 * max(1, abs(cf)), f"T4a closed form xi={xi}")
        check(abs(cf - (3 - 1 / 3) * Kk) <= end + 1e-9, f"T4a endpoint bound xi={xi}")
        print(f"  xi={xi:+.4f}: integral={cf:.6f} riemann={rs:.6f} (b-a)|I|={(3 - 1 / 3) * Kk:.6f} "
              f"endpoint allowance 0.32/(6 pi|xi|)={end:.4f}")
    # as xi -> 0 the integral tends to (b-a)|I|^2: no bound uniform near zero
    for xi in (1e-5, 1e-7):
        cf = closed(xi, 1 / 3, 3, 3)
        print(f"  xi={xi:g}: integral={cf:.6f} vs (b-a)|I|^2={(3 - 1 / 3) * 9:.6f}")
        check(cf > 0.9 * (3 - 1 / 3) * 9, f"T4a small xi degenerates {xi}")

    # (b) finite measurement of moving-block averages, relaxed (K,w)=(12,4), r=8
    getcontext().prec = 60
    ln3 = Decimal(3).ln()
    r, K, w = 8, 12, 4
    N = 3 ** r
    q0 = N // w
    s0 = N - q0 * w
    E = N + 2 * q0 * w
    xis = [Decimal(x) for x in ("0.25", "0.5", "1", "2", "3.7")] + [Decimal(2).sqrt(), Decimal(1).exp()]
    xis = xis + [-x for x in xis]
    small = [Decimal("1e-20"), Decimal("1e-18")]
    print("  base  #kept  xi  mean|M|  mean|M|^2   (1/w = %.3f)" % (1 / w))
    for b in (2, 3, 10):
        alpha = Decimal(b).ln() / ln3
        n0 = int((Decimal(N) / alpha)) - 2
        vals = []
        lin_ok = True
        n = max(0, n0)
        while True:
            x = alpha * n
            if x >= 3 * N:
                break
            if x >= N:
                fx = int(x)
                if abs(x - fx) < Decimal("1e-40") or abs(x - fx - 1) < Decimal("1e-40"):
                    fx = floor_log3(b ** n)
                B = 2 * ((fx - r) // 2)
                l, u = B - 2 * K, B + K
                if l >= N and u < E:
                    J = J_block(N, l, B, w)
                    row = []
                    for m in J:
                        e3 = ((x - m) * ln3).exp()
                        val = 2 * e3 / m
                        row.append(val)
                        # linear-denominator replacement bound per term (A section 3)
                        if abs(val - 2 * e3 / x) > 2 * e3 * (r + 2 * K + 2) / (Decimal(N) * N):
                            lin_ok = False
                    vals.append(row)
            n += 1
        check(lin_ok, f"T4b linear denominator b={b}")
        for xi in xis + small + [-x for x in small]:
            s1 = 0.0
            s2 = 0.0
            for row in vals:
                z = 0j
                for val in row:
                    ph = xi * val
                    f = float(ph - int(ph))
                    z += complex(math.cos(2 * math.pi * f), math.sin(2 * math.pi * f))
                z /= w
                s1 += abs(z)
                s2 += abs(z) ** 2
            s1 /= len(vals)
            s2 /= len(vals)
            if abs(xi) < Decimal("0.001"):
                check(s1 > 0.99, f"T4b small xi near 1, b={b}, xi={xi}")
            print(f"  {b:4d} {len(vals):6d} {float(xi):+.5g} {s1:.4f} {s2:.4f}")
        # symmetry |M(-xi)| = |M(xi)| (conjugation) on the first rows
        for row in vals[:50]:
            for xi in (Decimal("0.7"), Decimal(2).sqrt()):
                zp = sum(complex(math.cos(2 * math.pi * float((xi * v) - int(xi * v))),
                                 math.sin(2 * math.pi * float((xi * v) - int(xi * v)))) for v in row)
                zm = sum(complex(math.cos(2 * math.pi * float((-xi * v) - int(-xi * v))),
                                 math.sin(2 * math.pi * float((-xi * v) - int(-xi * v)))) for v in row)
                check(abs(abs(zp) - abs(zm)) < 1e-12, "T4b symmetry")


# ================================================================ T5
def T5():
    print("== T5 critical points, affine constants and degree descent (exact algebra over Q[l])")
    # ring for x: (l, x1, ..., xd); ring for Y: (l, Y1, ..., Yk). variable 0 is l (kept symbolic).
    def affine_restrict(P, d, v0, basis):
        k = len(basis)
        nv2 = k + 1
        lvar = Pol.var(0, nv2)
        imgs = [lvar]
        for i in range(d):
            e = lvar * v0[i]
            for j in range(k):
                e = e + Pol.var(j + 1, nv2) * basis[j][i]
            imgs.append(e)
        return P.subs(imgs, nv2)

    def nonconst_in_Y(Q):
        return any(not Q.deriv(j).is_zero() for j in range(1, Q.nv))

    # exhaustive pair: columns (1,0) on S (0 in S), (0,1) off S
    l, x1, x2 = (Pol.var(i, 3) for i in range(3))
    v0, basis = (1, 0), [(-1, 1)]
    tests = [("x1+x2", x1 + x2, False), ("x1*x2", x1 * x2, True), ("x1^2-x2^2", x1 ** 2 - x2 ** 2, True),
             ("x1+x2-l", x1 + x2 - l, False)]
    for name, P, expect in tests:
        Q = affine_restrict(P, 2, v0, basis)
        check(nonconst_in_Y(Q) == expect, f"T5 exhaustive pair {name}")
        print(f"  exhaustive pair {name}: nonconstant on affine space = {nonconst_in_Y(Q)}")
    Q = affine_restrict(x1 + x2, 2, v0, basis)
    check(Q == Pol.var(0, 2), "T5 x1+x2 restricts to l")
    # repeated coordinate
    Q = affine_restrict(x1 - x2, 2, (0, 0), [(1, 1)])
    check(Q.is_zero(), "T5 repeated coordinate x1-x2 = 0")
    Q = affine_restrict(x1 * x2, 2, (0, 0), [(1, 1)])
    check(Q == Pol.var(1, 2) ** 2, "T5 repeated coordinate x1*x2 = Y^2")
    print("  repeated coordinate: x1-x2 -> 0 (excluded), x1*x2 -> Y^2")
    # union product z(l-z): critical at Y=l/2; descent relation 2Y-l regular
    l1, t = Pol.var(0, 2), Pol.var(1, 2)
    Pz = t * (l1 - t)
    dz = Pz.deriv(1)
    check(dz == l1 - 2 * t, "T5 z(l-z) derivative")
    Rz = 2 * t - l1
    check(Rz.deriv(1) == Pol.const(2, 2), "T5 descent relation regular")
    print("  z(l-z): derivative l-2z; critical point z=l/2 would give the relation 2z-l with derivative 2")
    # lower rank lift, d=3, V=span((1,0,1),(0,1,1)), v0=(1,0,1)
    cols = [(1, 0, 1), (0, 0, 0), (2, 0, 2), (1, 1, 2), (0, 1, 1), (-1, 1, 0)]
    v0 = cols[0]
    diffs = [tuple(c[i] - v0[i] for i in range(3)) for c in cols[1:]]
    # rank by exact elimination
    def rank(vecs):
        M = [list(map(Fr, v)) for v in vecs]
        rk, col = 0, 0
        ncol = len(M[0])
        while rk < len(M) and col < ncol:
            piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
            if piv is None:
                col += 1
                continue
            M[rk], M[piv] = M[piv], M[rk]
            for i in range(len(M)):
                if i != rk and M[i][col] != 0:
                    f = M[i][col] / M[rk][col]
                    M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
            rk += 1
            col += 1
        return rk
    check(rank(diffs) == 2, "T5 rank 2")
    b1, b2 = (1, 0, 1), (0, 1, 1)
    check(rank([b1, b2]) == 2 and all(rank([b1, b2, dv]) == 2 for dv in diffs), "T5 basis of V from differences")
    check(b1 in [tuple(-x for x in dv) for dv in diffs] or b1 in diffs, "T5 b1 is a column difference")
    # Lambda = (B^T B)^{-1} B^T
    Bm = [b1, b2]
    G = [[sum(Fr(Bm[i][k]) * Bm[j][k] for k in range(3)) for j in range(2)] for i in range(2)]
    det = G[0][0] * G[1][1] - G[0][1] * G[1][0]
    Gi = [[G[1][1] / det, -G[0][1] / det], [-G[1][0] / det, G[0][0] / det]]
    Lam = [[sum(Gi[i][j] * Bm[j][k] for j in range(2)) for k in range(3)] for i in range(2)]
    check(all(sum(Lam[i][k] * Bm[j][k] for k in range(3)) == (1 if i == j else 0) for i in range(2) for j in range(2)),
          "T5 Lambda left inverse")
    nvY = 3
    lY, Y1, Y2 = (Pol.var(i, nvY) for i in range(3))
    Rpoly = Y1 ** 2 - 2 * Y2 + lY * Y1 * Y2 - Fr(1, 3)
    nvX = 4
    lX = Pol.var(0, nvX)
    xs = [Pol.var(i + 1, nvX) for i in range(3)]
    shifted = [xs[k] - lX * v0[k] for k in range(3)]
    Yimg = [sum((shifted[k] * Lam[i][k] for k in range(3)), Pol({}, nvX)) for i in range(2)]
    Rhat = Rpoly.subs([lX] + Yimg, nvX)
    back = affine_restrict(Rhat, 3, v0, [b1, b2])
    check(back == Rpoly, "T5 lift restricts back to R")
    gradR = [Rhat.deriv(i + 1) for i in range(3)]
    for j, bj in enumerate([b1, b2]):
        dd = sum((gradR[k] * bj[k] for k in range(3)), Pol({}, nvX))
        ddY = affine_restrict(dd, 3, v0, [b1, b2])
        check(ddY == Rpoly.deriv(j + 1), f"T5 directional derivative b{j + 1}")
    # an arbitrary column difference v_u - v_v
    duv = tuple(cols[5][k] - cols[3][k] for k in range(3))  # (-2,0,-2) = -2 b1
    dd = sum((gradR[k] * duv[k] for k in range(3)), Pol({}, nvX))
    check(affine_restrict(dd, 3, v0, [b1, b2]) == -2 * Rpoly.deriv(1), "T5 pair direction")
    print("  lower-rank lift: R(Y)=Y1^2-2Y2+l*Y1*Y2-1/3, Rhat in Q[l][x1,x2,x3], "
          "restriction and tangent derivatives reproduced exactly")
    # descent in Q(sqrt2): Q=(Y^2-2)^2 critical at sqrt2; minimal R=Y^2-2 regular there
    class Q2:
        def __init__(s, a, b=0):
            s.a, s.b = Fr(a), Fr(b)
        def __add__(s, o):
            return Q2(s.a + o.a, s.b + o.b)
        def __mul__(s, o):
            return Q2(s.a * o.a + 2 * s.b * o.b, s.a * o.b + s.b * o.a)
        def iszero(s):
            return s.a == 0 and s.b == 0
    def evq(P, y):
        tot = Q2(0)
        for k, v in P.t.items():
            p = Q2(v)
            for _ in range(k[1]):
                p = p * y
            tot = tot + p
        return tot
    Y = Pol.var(1, 2)
    Qc = (Y ** 2 - 2) ** 2
    r2 = Q2(0, 1)
    check(evq(Qc.deriv(1), r2).iszero(), "T5 critical point sqrt2")
    Rm = Y ** 2 - 2
    check(evq(Rm, r2).iszero() and not evq(Rm.deriv(1), r2).iszero(), "T5 minimal relation regular")
    Qc3 = Y ** 3
    check(evq(Qc3.deriv(1), Q2(0)).iszero() and not evq(Y.deriv(1), Q2(0)).iszero(), "T5 Y^3 at 0")
    print("  descent: (Y^2-2)^2 critical at sqrt2 -> minimal relation Y^2-2 has derivative 2*sqrt2 != 0")
    # characteristic zero: every polynomial of degree >= 1 has a nonzero partial of lower degree
    rng = random.Random(8205)
    for _ in range(200):
        nv = rng.randint(2, 4)
        terms = {}
        for _ in range(rng.randint(1, 5)):
            e = tuple([0] + [rng.randint(0, 3) for _ in range(nv - 1)])
            terms[e] = Fr(rng.randint(-5, 5), rng.randint(1, 4))
        P = Pol(terms, nv)
        if P.is_zero() or all(sum(k[1:]) == 0 for k in P.t):
            continue
        parts = [P.deriv(j) for j in range(1, nv)]
        check(any(not p.is_zero() for p in parts), "T5 char0 partial")
        check(all(p.is_zero() or p.deg() < P.deg() for p in parts), "T5 partial lowers degree")
    # joint monomials: distinct monomials in independent coordinates have no nonzero integer
    # combination that is constant; formal monomials in dependent coordinates can
    m1 = affine_restrict(x1, 2, (0, 0), [(1, 1)])
    m2 = affine_restrict(x2, 2, (0, 0), [(1, 1)])
    check((m1 - m2).is_zero(), "T5 dependent monomials x1,x2 combine to a constant")
    print("  joint control: x1 and x2 on the repeated-coordinate line satisfy x1-x2=0 (excluded)")


def main():
    T1()
    T2()
    T3()
    T4()
    T5()
    print(f"== checks run: {NCHECK[0]}  failures: {len(FAILS)}")
    if FAILS:
        print("FAILED:", FAILS[:20])
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
~~~

</details>
