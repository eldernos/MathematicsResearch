# Phase 80 · B · What determines selection cost?

*Wave 1 builder note, package B. Base commit `63decaf191c64a138313b4275d2ddebb36ac5ca3`. Written with substantial AI assistance (Anthropic Opus). Cross-model review is not independent human peer review. Package A runs in parallel. Every statement that uses A's selector theorem is labelled **Conditional** and is stated against the explicit hypothesis $\mathbf A$ of [§6](#6-conditional-interface-for-wave-2). No benchmark status changes. Nothing here bears on the normality of $\log2$ or decides the all-thin partition target $\mathcal T$.*

## 0. Summary

The answer to the package question is that **the arithmetic of the background determines the cost, not its size**. The single point $0$ admits a selector under every unbounded budget, and this is a direct corollary of a classical theorem. Some other single points, and some compact sets of upper box dimension zero, provably need more. A's random route, if it is proved, costs at least $X\log\log X/\log X$ for every background. For the LS-22 image $\Psi$ it costs much more, because thin layouts have net entropy of order $N/\log^*N$.

| # | Claim | Evidence | § |
|---|---|---|---|
| B1.1 | For every nondecreasing $\beta\ge0$ with $\beta(X)\to\infty$ there is an infinite $D=\{5^{f(i)}\}\subseteq\mathcal O\setminus\{1\}$ with $d_D(X)\le\min(\beta(X),\log_5X)$ for **all** $X\ge1$ and $-U(D)$ normal in base $3$. | Paper proof from External input (Korobov 1990, Thm 1; independently Bailey–Crandall 2002, Thm 4.8/Cor. 4.9(v)). Direct classical corollary. Finite certificate for the construction (checker §§A–B) | [§2](#2-b1-the-fixed-zero-background) |
| B1.2 | A bounded budget admits no such $D$: $D$ is finite, so $U(D)$ is rational and not normal. Hence $\{0\}$ is served within $\beta$ **iff** $\beta$ is unbounded. There is no slowest admissible budget. | Paper proof; Finite certificate (checker §C) | [§2.3](#23-the-bounded-budget-obstruction-and-the-threshold) |
| B1.3 | The same $D$ serves every $y\in\mathbb Q+\mathcal Z$ in base $3$ (LS-24 Lemma 4.2). This lowers LS-24's cost in base $3$ from $\log^*$ to any unbounded budget. | Paper proof (LS-24 + External input) | [§2.4](#24-what-the-classical-selector-serves-and-what-it-does-not) |
| B1.4 | Phase 79 §5.1 and §7(2) ("optimal cost for zero is open") are superseded. The public manuscript already states the instance $f(i)=T_{i+2}$. | Reconciliation | [§2.5](#25-reconciliation-with-phase-79-51-and-credit) |
| B2.1 | Rapid-decay set $C_\gamma$ of LS-23: $\lfloor\sqrt{4N-1}\rfloor\ln2\le H_r\le\lceil2\sqrt N\rceil\ln2$ at precision $3^{-4N}$, $N=3^r$. A's envelope is $K_r=\max(3,\lfloor r/4\rfloor)$. | Paper proof; Finite certificate ($r\le60$, $s\le400$) | [§3.2](#32-the-rapid-decay-set-c_gamma) |
| B2.2 | The actual LS-22 image $\Psi$: exact group count below $2^{256}$, and $0.277258\le H_r/N\le0.277259$ for $20\le r\le160$. Asymptotically $(2\ln2-o(1))N/L(4N)\le H_r\le(2\ln2+o(1))N/(L(4N)-1)$. | Paper proof; Finite certificate (checker §E) | [§3.3](#33-the-actual-ls-22-grouped-image-psi) |
| B2.3 | All-prefix count for one outcome of A's law, including the passage between shells: a.s. $\sum_{s_0\le t<s}\mu_t/2\le d_D(X)\le C_0(\omega)+2\sum_{s_0\le t\le s}\mu_t$ for every $X\in[3^s,3^{s+1})$. | Paper proof | [§3.4](#34-one-outcome-every-prefix) |
| B2.4 | Under $\mathbf A$: $C_\gamma$ has a selector with $d_D(X)=\Theta(X\log\log X/\log X)$ a.s., and $\Psi$ has one with $d_D(X)=O(X\log L(X)/\sqrt{L(X)})$ a.s. | **Conditional** on $\mathbf A$ | [§3.5](#35-conditional-corollaries) |
| B2.5 | A-route floors: every A1-admissible schedule costs $\ge cX\log\log X/\log X$ a.s. for every $C$. For any set with $H_r\gg N/L(4N)$, such as $\Psi$, the cost is $\omega(X\log L(X)/L(X))$. Below $2^{256}$ the A1 ratio for $\Psi$ exceeds $4/5$. | Paper proof (method limitation); Finite certificate | [§3.6](#36-floors-of-the-a-route-and-comparison-with-ls-23) |
| B3.1 | In the LS-22 layout, $U(E_S)=U(\mathrm{col}_{S\setminus J})+\Psi^{\rm full}(s)$. So $\mathcal T$ contains a fixed-in-advance, group-disjoint selector problem at log-star cost for a dense subset of $-x-\Psi^{\rm full}$. Q79 for $\Psi$ neither implies nor is implied by this. | Paper proof | [§5.2](#52-the-dictionary-and-what-the-partition-actually-asks) |
| B3.2 | Disjoint selectors lie in the mark set $M$, with $d_M\le L(L-1)/2$ and $M\cap[1,2^{256})=\varnothing$. A-route selectors are a.s. neither disjoint nor thin. | Paper proof | [§5.3](#53-disjointness-pushes-selectors-into-the-marks) |
| B3.3 | Circularity: the residual image after moving $D^*$ out depends on $D^*$. A finite $D^*$ changes $\Psi$ only by rational coordinates. Every compact set enclosing all possible modified images has upper box dimension $\ge\ln2/(2\ln3)$. | Paper proof; Finite certificate | [§5.4](#54-the-circular-dependence-of-the-residual-image) |
| B3.4 | New grouping rule (carry-over): every class stays thin, and no admissible set contains two late groups. So the Phase 79 §5.3 exact-cancellation unions disappear. Q79 for the new image stays open. | Paper proof; Finite certificate ($X\le400001$) | [§5.5](#55-a-carry-over-grouping-removes-the-oscillating-witness) |
| B3.5 | Entropy floor: the binary image of all but one class of any $\beta$-thin partition has $\ln N(3^{-X})\ge\ln2\,(\lceil X'/2\rceil/\beta(X')-1)$. No layout of a thin partition gets below order $N/\log^*N$. | Paper proof | [§5.6](#56-an-entropy-floor-for-every-thin-layout) |

**First remaining gap.** No mechanism is known, random or deterministic, that serves an uncountable compact set outside $\mathbb Q+\mathcal Z$ at any cost. Package A is the only candidate in this phase. If A succeeds, the next gap is the distance from $\log\log X$ (LS-23) to $X\log\log X/\log X$ (A's floor) for $C_\gamma$.

## 1. Conventions

$\mathcal O$ is the set of positive odd integers, $a_m=2/(m3^m)$, $U(D)=\sum_{m\in D}a_m$, $d_D(X)=\#(D\cap[1,X])$, $T_0=1$, $T_{j+1}=2^{T_j}$, and $L(X)=\min\{j:X\le T_j\}$, all as in [Phase 79](../../phase79/Selection/README.md#1-exact-quantifiers). A **budget** is a nondecreasing $\beta:[1,\infty)\to[0,\infty)$, and $D$ is **within** $\beta$ if $d_D(X)\le\beta(X)$ for every real $X\ge1$. Normality of a real number refers to its fractional part, with the terminating expansion at an exactly representable point. $e(t)=e^{2\pi it}$. $\ln$ is the natural logarithm. $\mathcal Z=\{y:X^{-1}\sum_{n<X}\lVert3^ny\rVert\to0\}$ as in [LS-24](../../../docs/results.md#ls-24).

**Lemma 1.0** (*Paper proof*, elementary). If $x$ is normal in base $b$ and $k$ is a nonzero integer, then $kx$ is normal in base $b$. In particular $-x$ and $2x$ are. A rational translate of a normal number is normal.

*Proof.* $N^{-1}\sum_{n<N}e(hb^n\,kx)=N^{-1}\sum_{n<N}e((hk)b^nx)\to0$ for every integer $h\ne0$, because $hk\ne0$. Weyl's criterion ([Iterated.tex, eq. (weyl)](../../../papers/public-2612/normal-subsums/source/Iterated.tex#L117)) applies. Since $e$ has period $1$, reduction modulo $1$ changes nothing. For rational translates see [Phase 75 Lemma 2](../../phase75/Results.md#1-conventions). $\square$

## 2. B1: the fixed zero background

### 2.1 The two classical sources, as verified

| Source | Locator verified | Exact statement used | Verified / not verified |
|---|---|---|---|
| A. N. Korobov, *Continued fractions of certain normal numbers*, Mat. Zametki **47**:2 (1990), 28–33; Math. Notes **47**:2 (1990), 128–132, [Math-Net](https://www.mathnet.ru/eng/mzm3165), [DOI](https://doi.org/10.1007/BF01156821) | **Theorem 1**, Russian original, statement pp. 30–31, proof pp. 31–32 | "Let $\lambda_\nu$ and $\mu_\nu$ ($\nu=0,1,2,\dots$) be increasing sequences of natural numbers, $p,q\ge2$ coprime integers, and $\mu_\nu\ge p^{\lambda_\nu}$. Then $\alpha=\sum_{\nu\ge0}p^{-\lambda_\nu}q^{-\mu_\nu}$ is normal in the $q$-ary system." (translation) | **Verified** by reading the scanned Russian full text served by Math-Net.ru (6 pages, SHA-256 `301e676013da…3953e8`), pages rendered on Hail. **Not verified:** the English translation (not accessed). The proof's input, N. M. Korobov, Mat. Sb. **89** (1972), 654–670, Theorems 1 and 3, supplies the uniform count $N_Q=Qq^{-s}+O(p^{3\lambda_\nu/4})$ for $Q<\tau_\nu$, which was not checked. |
| D. H. Bailey and R. E. Crandall, *Random generators and normal numbers*, Experimental Mathematics **11**:4 (2002), 527–546, [author PDF of the journal version](https://www.davidhbailey.com/dhbpapers/bcnormal-em.pdf), [author manuscript of 20 March 2003](https://www.davidhbailey.com/dhbpapers/bcnormal.pdf#page=16) | Definition 4.1 (p. 533); **Theorem 4.8** (p. 535); **Corollary 4.9(v)** (p. 536). The manuscript has the same numbering, with Cor. 4.9 on printed pp. 16–17 | Thm 4.8: for coprime $b,c>1$ and strictly increasing $m=(0,m_1,\dots)$, $n=(0,n_1,\dots)$ with $\mu_k=m_k-m_{k-1}$ and $\nu_k=n_k-n_{k-1}$: if (i) $(\nu_k)$ is nondecreasing and (ii) some $\gamma>1/2$ makes $\mu_k/c^{\gamma n_k}\ge\mu_{k-1}/c^{\gamma n_{k-1}}$ for large $k$, then $\sum_{k\ge1}1/(b^{m_k}c^{n_k})$ is $b$-normal. Cor. 4.9(v): "If the integer-valued function $f(i)$ is strictly increasing, and $f(i)-f(i-1)$ is nondecreasing for sufficiently large $n$, then $\sum_{i\ge1}1/(c^{f(i)}b^{c^{f(i)}})$ is $b$-normal." | **Verified** on rendered journal pages 535–536 (SHA-256 `9d1510fc72b6…d9108f`) and the manuscript text layer (`d6cb4c65494b…8db74`). The corollary's proof says only that (v) "follows easily"; I rederived it from Thm 4.8 below. Thm 4.8 was not re-proved; its inputs (Korobov–Niederreiter bounds, Lemma 4.5) were not checked. |

**How the hypotheses apply.** Take $b=q=3$ and $c=p=5$, coprime. Take strictly increasing positive integers $f(1)<f(2)<\cdots$, and put $f(0)=0$.

* *Korobov:* $\lambda_\nu=f(\nu+1)$ and $\mu_\nu=5^{f(\nu+1)}=p^{\lambda_\nu}$. Both are strictly increasing sequences of natural numbers. **No condition on the increments is needed.** Bailey and Crandall describe "the Korobov class" as the geometric case $f(i)=d^i$, but Theorem 1 itself is more general, as the public manuscript (Iterated.tex L143–146) states.
* *Bailey–Crandall:* $m_k=5^{f(k)}$, $n_k=f(k)$, $m_0=n_0=0$. Condition (i) is $\nu_k=f(k)-f(k-1)$ nondecreasing **from $k=1$**, which the construction below guarantees. For (ii) take $\gamma=2/3$. With $\delta_k=\nu_k\ge1$ and $k\ge2$,
$$
\frac{\mu_k/5^{\gamma n_k}}{\mu_{k-1}/5^{\gamma n_{k-1}}}=5^{\delta_k/3}\,\frac{1-5^{-\delta_k}}{1-\epsilon_{k-1}}\ \ge\ 5^{\delta_k/3}\bigl(1-5^{-\delta_k}\bigr)\ \ge1,
$$
where $\epsilon_{k-1}=5^{-\delta_{k-1}}$ for $k\ge3$ and $\epsilon_1=0$. The last step is $(5^\delta-1)^3\ge5^{2\delta}$, which follows for $\delta\ge1$ from $(5^\delta-1)^3\ge(4\cdot5^{\delta-1})^3=64\cdot5^{3\delta-3}\ge5^{2\delta}$, since $64\ge25\ge5^{3-\delta}$. Checker §A verifies this for $1\le\delta\le200$. The verification does not use the increment condition, which enters only through (i).

### 2.2 The construction

**Theorem 2.1** (*Paper proof from External input*). Let $\beta$ be a budget with $\beta(X)\to\infty$. Put $e_i=\min\{e\ge1:\beta(5^e)\ge i\}$, $f(0)=0$, $\delta_0=1$, and for $i\ge1$
$$
f(i)=\max\bigl(f(i-1)+\delta_{i-1},\ e_i\bigr),\qquad \delta_i=f(i)-f(i-1),\qquad D=\{5^{f(i)}:i\ge1\}.
$$
Then

1. $1\le\delta_1\le\delta_2\le\cdots$, so $f$ is strictly increasing with nondecreasing increments from $f(0)=0$, and $f(i)\ge i$;
2. $\beta(5^{f(i)})\ge i$ for every $i\ge1$;
3. $D\subseteq\mathcal O\setminus\{1\}$ is infinite and $d_D(X)\le\min(\beta(X),\log_5X)$ for **every** real $X\ge1$;
4. $U(D)=2\alpha$ with $\alpha=\sum_{i\ge1}5^{-f(i)}3^{-5^{f(i)}}$ normal in base $3$, so $0-U(D)$ is normal in base $3$.

*Proof.* (1) $\delta_i\ge\delta_{i-1}$ because $f(i)\ge f(i-1)+\delta_{i-1}$. (2) $f(i)\ge e_i$ and $\beta$ is nondecreasing. (3) Every $5^{f(i)}$ is odd and at least $5$. Fix $X\ge1$ and let $j=d_D(X)$. If $j=0$ there is nothing to prove, since $\beta\ge0$. Otherwise the $j$ smallest elements are at most $X$, so $5^{f(j)}\le X$, $\beta(X)\ge\beta(5^{f(j)})\ge j$ by (2), and $j\le f(j)\le\log_5X$ by (1). No shell or block structure is involved: the bound holds at every real prefix. (4) $a_{5^e}=2\cdot5^{-e}3^{-5^e}$ exactly. Normality of $\alpha$ is Korobov's Theorem 1, and independently Bailey–Crandall's Corollary 4.9(v) via Theorem 4.8 (§2.1). Then apply Lemma 1.0 with $k=-2$. $\square$

*Finite certificate* (checker §B). The construction was run for eight budgets: $L$, $L\circ L$, $L\circ L\circ L$, $\lfloor\log_2\log_2X\rfloor$, a delayed $\log^*$, the linear budget, and two bounded controls. For $\beta=L$ it gives $f=1,2,3,4,7,28225$, where $28225$ is the least $e$ with $5^e>2^{65536}$, and $e_7$ lies beyond any computable range. For $L\circ L$ it gives $f=1,2,7$, and for $L\circ L\circ L$ it gives $f=1,7$. For each budget the checker verifies (1)–(3) exactly at every jump $X=5^{f(j)}$, by brute force at every integer $X\le200000$ (a real $X$ has $d_D(X)=d_D(\lfloor X\rfloor)\le\beta(\lfloor X\rfloor)\le\beta(X)$), and checks condition (ii) at every increment. The identity $U(D)=2\alpha$ is checked exactly on four short exponent lists.

### 2.3 The bounded-budget obstruction and the threshold

**Proposition 2.2** (*Paper proof*). If $\beta\le B$ is bounded, every $D$ within $\beta$ has at most $B$ elements, so $U(D)$ is rational. In particular $D=\varnothing$ gives $0$. A rational number has an eventually periodic expansion in every base. If the period is $P$ and $b^r>P$, some word of length $r$ has limiting frequency $0$. So $\pm U(D)$ is not normal in any base.

**Corollary 2.3** (*Paper proof*). For a budget $\beta$, the following are equivalent: (a) some $D\subseteq\mathcal O$ within $\beta$ makes $0-U(D)$ normal in base $3$; (b) $\beta$ is unbounded. There is no slowest admissible growth: $L$ iterated any number of times, the inverse Ackermann function and every other unbounded budget work.

Checker §C computes exactly, for $D=\{5\},\{5,25\},\{3,5,7\},\{5,25,125,625\}$ and both signs, the preperiod (the $3$-adic valuation of the denominator), the period (the order of $3$ modulo the part prime to $3$), the periodicity itself, and a missing word. For $\{5,25,125,625\}$ the preperiod is $625$, the period is $500$, and the word `000000` is missing.

### 2.4 What the classical selector serves, and what it does not

**Corollary 2.4** (*Paper proof from LS-24 and External input*). For every unbounded budget $\beta$, the set $D$ of Theorem 2.1 makes $y-U(D)$ normal in base $3$ for every $y\in\mathbb Q+\mathcal Z$.

*Proof.* [Phase 79 Lemma 4.2](../../phase79/Selection/README.md#42-b3-a-digit-mass-criterion) (LS-24) with $x=-U(D)$. $\square$

This covers the square-position sets of Phase 79 Theorem 4.1 and every $C_\gamma$ whose ternary digit mass is $o(X)$ (LS-24 Theorem 4.3). In base $3$ the cost of LS-24 therefore drops from $L(X)$ to any unbounded budget.

**Kept separate.**

* *Bases divisible by three.* Theorem 2.1 gives base $3$. Bases $3^t$ follow by the classical base-power equivalence (J. E. Maxfield, Pacific J. Math. **3** (1953), 189–196). That is External input, not rechecked here. For $b=3c$ with $c$ not a power of $3$ (for example $6$, $12$, $15$), Korobov and Bailey–Crandall would need the series $\sum5^{-f}b^{-5^f}$, which is not $U(D)$. **No claim** is made for those bases. LS-12 covers them for countable lists at cost $L$. Whether $\{0\}$ has a selector below $\log^*$ in base $6$ is open.
* *Simultaneous translations.* Theorem 2.1 says nothing about $y\notin\mathbb Q+\mathcal Z$. By [LS-14](../../../docs/results.md#ls-14) one computable $x_*$ forces $d_D(X)\ge L(X)-C_D$ whenever $x_*-U(D)$ is merely simply normal in base $3$. So for single backgrounds the optimal cost already ranges from "any unbounded budget" (at $0$) to "at least $\log^*$ up to a constant" (at $x_*$). **The cost is not determined by the cardinality or the dimension of the background.**

### 2.5 Reconciliation with Phase 79 §5.1 and credit

[Phase 79 §5.1](../../phase79/Selection/README.md#51-the-fixed-zero-background) states that the only proven lower bound for $0$ is unboundedness of $d_D$ and that "the optimal cost for zero is open". Its §7, item 2, lists this as unresolved. Corollary 2.3 shows that the lower bound is sharp and settles the question. The feasible budgets are exactly the unbounded ones, and no optimal growth rate exists.

This is a **direct corollary of classical results**: Korobov (1990, Thm 1), and Bailey–Crandall (2002, Thm 4.8 and Cor. 4.9(v)) under the increment condition, together with the elementary Lemma 1.0. The [public manuscript](../../../papers/public-2612/normal-subsums/source/Iterated.tex#L141) (lines 141–150) already records the instance $c=5$, $f(i)=T_{i+2}$, with the sentence "Sparsity alone for input zero in base three is therefore classical." The Phase 79 note overlooked this. Choosing $f$ from $\beta$ is routine, and no priority is claimed.

**Coordinator action.** Do not edit the sealed Phase 79 note. Add a forward pointer from Phase 79 §5.1/§7(2) and from LS-23's open-problem scope ("the optimal cost for {0}") to this section.

## 3. B2: covering bounds at A's precision and the cost of the A route

### 3.1 Nets

For compact $C$ and $\varepsilon>0$, an **$\varepsilon$-net in $C$** is a finite $Y\subseteq C$ such that every point of $C$ lies within distance at most $\varepsilon$ of $Y$. $N_{\rm net}(C,\varepsilon)$ is the least size of such a net, and A's quantity is $H_r(C)=\ln N_{\rm net}(C,3^{-4N})$ with $N=3^r$. A singleton has $N_{\rm net}=1$ and $H_r=0$. Upper bounds come from explicit nets. For lower bounds: if $C$ contains $M$ points pairwise more than $2\varepsilon$ apart, then $N_{\rm net}(C,\varepsilon)\ge M$, since a closed $\varepsilon$-ball contains at most one of them. Translation and reflection $y\mapsto c\pm y$ preserve $N_{\rm net}$.

### 3.2 The rapid-decay set $C_\gamma$

Let $C_\gamma$ be the terminating B2 set of [LS-23](../../phase79/Selection/README.md#3-b2-the-rapid-decay-counterexample). Then $1\le3^{k^2}\gamma_k<2$ and $\gamma_{k+1}\le3^{-2k}\gamma_k$ (Phase 79 §3.1 item 2). The same bounds hold for its nonterminating variant.

**Proposition 3.1** (*Paper proof*). For every integer $n\ge2$,
$$
\bigl\lfloor\sqrt{n-1}\bigr\rfloor\ln2\ \le\ \ln N_{\rm net}(C_\gamma,3^{-n})\ \le\ \bigl\lceil\sqrt n\bigr\rceil\ln2 .
$$
So $H_r=(2\ln2+o(1))\sqrt N$, and this is exactly A5's case "$H_r=O(\sqrt N)$".

*Proof.* *Upper bound.* Let $K=\lceil\sqrt n\rceil$. The net consists of the sums whose bits beyond $K$ vanish; these lie in $C_\gamma$. The tail satisfies $\sum_{k>K}\gamma_k<2\sum_{k>K}3^{-k^2}<3\cdot3^{-(K+1)^2}\le3^{-n}$, because $(K+1)^2\ge n+2\sqrt n+1\ge n+1$. *Lower bound.* Let $K'=\lfloor\sqrt{n-1}\rfloor\ge1$ and take the $2^{K'}$ sums whose bits beyond $K'$ vanish. Put $g(k)=\gamma_k-\sum_{j>k}\gamma_j$. Since $\gamma_k\ge2\gamma_{k+1}$, $g$ is nonincreasing. Two such sums first differ at some $k\le K'$, so they are at least
$$
g(K')\ \ge\ 3^{-K'^2}-3\cdot3^{-(K'+1)^2}\ \ge\ \tfrac89\,3^{-K'^2}\ >\ 2\cdot3^{-K'^2-1}\ \ge\ 2\cdot3^{-n}
$$
apart, using $K'^2\le n-1$. $\square$

Checker §D verifies the exponent relations exactly for $r\le60$. For example $485\ln2\le H_{10}\le486\ln2$.

**Proposition 3.2** (*Paper proof; Finite certificate for $s\le400$*). For every $s\ge1$, $\sqrt{3^s/(H_s+s+1)}\ge s/4$. So A's proposed envelope is $K_r=\max(3,\lfloor r/4\rfloor)$. It satisfies $K_r\le r/4$ for $r\ge12$ and
$$
\frac{K_r(H_r+\ln N+1)}{N}\le\frac{r}{4}\cdot\frac{0.6932\,(2\cdot3^{r/2}+1)+1.0987\,r+1}{3^r}\longrightarrow0,
$$
with the left side at most $0.00579$ at $r=12$ and at most $4\cdot10^{-9}$ at $r=40$.

*Proof.* With the upper bound of Prop. 3.1, $H_s+s+1\le3\cdot3^{s/2}$ for $s\ge2$, and $16\cdot3^s\ge3s^2\,3^{s/2}$ holds for $s\ge10$. The checker covers $1\le s\le400$ with $\ln2<7/10$. The true $H_s$ is no larger than the bound, so the envelope with the true $H_s$ is also $s/4$. $\square$

### 3.3 The actual LS-22 grouped image $\Psi$

Let $\Psi=\{\sum_ks_kU(g_k)\}$ be the image of [Phase 78 Theorem 6.1](../../phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out), and let $K(X)$ be the number of groups whose first element is at most $X$. By [Phase 78 Remark 6.3](../../phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out), every mark of stage $s$ satisfies $m\ge2^{8R_s}\ge2^{256}$. So below $2^{256}$ the residual set is every odd integer, and the groups can be computed exactly: $\{1\},\{3\},\{5,7,9\},\{11,13,15\}$, then $8190$ groups of $4$ covering $17..65535$, then groups of $5$ from $65537$. Hence, for $65537\le X<2^{256}$,
$$
K(X)=8194+\Bigl\lfloor\frac{X-65537}{10}\Bigr\rfloor+1 .
$$
Checker §E.1 simulates the Phase 78 rule and confirms the formula at every integer $X\le400001$.

**Proposition 3.3** (*Paper proof*). For every integer $X\ge17$, let $c_X$ be the least $c\ge1$ with $7\cdot3^c>8(X-c)$, and put $X'=X-c_X$, so $c_X=O(\log X)$. Then
$$
K(X')\ln2\ \le\ \ln N_{\rm net}(\Psi,3^{-X})\ \le\ K(X)\ln2 .
$$

*Proof.* *Upper bound.* Fix the bits on the $K(X)$ groups starting at or below $X$ and set the rest to $0$; these points lie in $\Psi$. Every other group lies above $X$, so by Phase 78 (1.1) the omitted tail is at most $\tfrac98a_{X+1}<3^{-X}$. *Lower bound.* Two of the $2^{K(X')}$ such points (now with bits fixed only up to $X'$) first differ at a group with first element $m\le X'$. They are at least $a_m-\tfrac18a_m=\tfrac78a_m$ apart, by (1.1). Since $3^{X-m}/m$ decreases in $m$, $\tfrac78a_m>2\cdot3^{-X}$ for all $m\le X'$. $\square$

**Numbers** (checker §E.2, $X=4N$, $N=3^r$, $9\le r\le160$, where $4\cdot3^{160}<2^{256}$). For $r=9$, $0.335005\le H_r/N\le0.335041$. For every $20\le r\le160$, $0.277258\le H_r/N\le0.277259$, which is the value $\tfrac25\ln2$ of groups of $5$. Since $3H_r/N>4/5$ throughout, **A's ratio $K_r(H_r+\ln N+1)/N$ exceeds $4/5$ at every scale below $2^{256}$ for every $K_r\ge3$**. A's envelope $\sqrt{3^s/(H_s+s+1)}\approx1.90$ lies below its floor $3$ there. So the A1 condition carries no information about $\Psi$ at any computable scale, and it becomes active only in the tower limit.

**Asymptotics** (*Paper proof*). Groups starting at or below $X'$ lie in a single range $\rho\le L(X')$, have at most $\max(1,\rho)$ elements, and cover the residual elements up to $X'$. At most $L(L-1)/2$ marks lie below $X'$ (Phase 78 Thm 6.1 proof). So $K(X')\ge(\lceil X'/2\rceil-L(X')^2)/L(X')$. The Phase 78 count gives $K(X)\le(X+1)/(2(L(X)-1))+\log_2X+L(X)+2$ for $L(X)\ge3$, and checker §E.3 confirms that these bounds bracket the exact count. With $X=4N$ and $X'=4N-O(\log N)$,
$$
\bigl(2\ln2-o(1)\bigr)\frac{N}{L(4N)}\ \le\ H_r(\Psi)\ \le\ \bigl(2\ln2+o(1)\bigr)\frac{N}{L(4N)-1}.
$$
Thus $\Psi$ has upper box dimension $0$, but only by the factor $1/\log^*$.

### 3.4 One outcome, every prefix

Let $K_s\ge3$ be nondecreasing integers with $K_s\to\infty$ and $K_s\le s/4$ for $s\ge s_1$. Put $p_s=\ln K_s/K_s$. Select each odd $m\ge3$ independently with probability $p_s$, where $3^s\le m<3^{s+1}$; never select $1$. Shell $s\ge1$ contains exactly $3^s$ odd integers (checked for $s\le60$, and in general $\tfrac{3^{s+1}-1}2-\tfrac{3^s-1}2=3^s$), so its count $S_s$ has mean $\mu_s=3^sp_s$. Since $x\mapsto\ln x/x$ decreases on $[e,\infty)$, $p_s$ is nonincreasing, $p_s\to0$, and $p_s\ge\ln(s/4)/(s/4)$ for $s\ge\max(s_1,12)$.

**Lemma 3.4** (*Paper proof*). Almost surely there is $s_0=s_0(\omega)$ such that for every real $X\ge3^{s_0}$, with $s=\lfloor\log_3X\rfloor$,
$$
\frac12\sum_{t=s_0}^{s-1}\mu_t\ \le\ d_D(X)\ \le\ C_0(\omega)+2\sum_{t=s_0}^{s}\mu_t,\qquad C_0=\sum_{t<s_0}S_t<\infty .
$$
Consequently $D$ is infinite and $d_D(X)/X\to0$ almost surely.

*Proof.* The multiplicative Chernoff bounds for a sum of independent indicators with mean $\mu$ give $\Pr(S\ge2\mu)\le(e/4)^\mu$ and $\Pr(S\le\mu/2)\le e^{-\mu/8}$ (standard; for example Mitzenmacher–Upfal, *Probability and Computing*, §4.2; theorem numbers not rechecked). Since $\mu_s\ge3^s\ln(s/4)/(s/4)$ eventually, both series over $s$ converge. The first Borel–Cantelli lemma gives $s_0$ with $\mu_t/2<S_t<2\mu_t$ for all $t\ge s_0$; no independence between shells is needed.

*Passage between shells.* For $3^s\le X<3^{s+1}$, every element of $D$ up to $X$ lies in a shell $t\le s$. The complete shells $t\le s-1$ lie in $[1,X)$. The current shell $s$ is counted in full in the upper bound and omitted in the lower bound, and nothing else is involved. When $X$ crosses $3^{s+1}$, one shell is added and the selection probability passes from $p_s$ to $p_{s+1}\le p_s$. The bound is the same function of $s$ on each side of the crossing. For density, $3^{-s}\sum_{t\le s}3^tp_t\to0$ because $p_t\to0$ and the weights $3^{t-s}$ are geometric. $\square$

Lemma 3.4 is the count for a **single outcome** at **every** prefix. An expectation bound alone would not give it.

### 3.5 Conditional corollaries

**Corollary 3.5(a)** (**Conditional** on $\mathbf A$ for $C_\gamma$ with $K_r=\max(3,\lfloor r/4\rfloor)$). Almost surely the selected $D$ serves every $y\in C_\gamma$ (normality of $y-U(D)$ in base $3$), $1\notin D$, and there are constants $0<c_1<c_2$ such that for $X\ge X_0(\omega)$
$$
c_1\,\frac{X\ln\ln X}{\ln X}\ \le\ d_D(X)\ \le\ c_2\,\frac{X\ln\ln X}{\ln X}.
$$
*Proof of the count* (*Paper proof*). For $s\ge30$, split $\sum_{t\le s}3^tp_t$ at $\lceil s/2\rceil$ and use $p_t\le p_{\lceil s/2\rceil}\le\ln y/y$ with $y=s/8-1\ge e$ for the upper part. This gives $\sum_{t\le s}3^tp_t\le\tfrac32\,3^s\ln y/y+\tfrac{\ln3}{6}3^{\lceil s/2\rceil}$. Since $s/y\le10$ for $s\ge40$, Lemma 3.4 gives $c_2\le30\ln3+o(1)\approx33$. Checker §D.3–D.4 certifies the envelope for $40\le s\le300$, with the normalized upper constant at most $16.813$ and the lower constant $\mu_{s-1}/2$ normalized at least $0.1533$ on that range. The lower constant tends to $\tfrac29\ln3$. $\square$

**Corollary 3.5(b)** (**Conditional** on $\mathbf A$ for $\Psi$). Take $K_r=\max(3,\lfloor\sqrt{L(4\cdot3^r)}\rfloor)$. It is nondecreasing, tends to infinity and is at most $r/4$ for large $r$. By §3.3,
$$
\frac{K_r(H_r+\ln N+1)}{N}\le\sqrt{L}\Bigl(\frac{2\ln2\,(1+\tfrac1{4N})}{L-1}+\frac{\ln2\,(\log_2(4N)+L+2)+\ln N+1}{N}\Bigr)\to0,\qquad L=L(4N).
$$
So $\mathbf A$ yields a.s. a $D$ serving all of $\Psi$ with $d_D(X)=O(X\ln L(X)/\sqrt{L(X)})$, by Lemma 3.4 and the same splitting. A's own envelope gives $K_r=\Theta(\sqrt{L(4\cdot3^r)})$ by the two-sided bound of §3.3, and hence the same order. More generally $K_r\approx L/\psi$ for any slowly unbounded $\psi$ gives $O(X\psi(X)\ln L(X)/L(X))$; checker §E.4 tabulates the leading term $2\ln2\,K_r/(L-1)$. The same holds for every translate $-x-\Psi$, for the full-class image $\Psi^{\rm full}$ of §5.2 and for the carry-over image of §5.5, whose entropies have the same order.

### 3.6 Floors of the A route, and comparison with LS-23

**Proposition 3.6** (*Paper proof*; a limitation of the method, not a lower bound for selectors).

(a) For **every** background $C$ and every schedule with $3\le K_s\le s/4$ eventually, the A law has a.s. $d_D(X)\ge c\,X\ln\ln X/\ln X$ for large $X$. So the A route never gives a budget $o(X\ln\ln X/\ln X)$, let alone $\log^*$.

(b) If $H_r(C)\ge c_0N/L(4N)$ for large $r$, as for $\Psi$ (§3.3) and for every thin layout (§5.6), then A1's ratio condition forces $K_r=o(L(4\cdot3^r))$, and a.s. $d_D(X)\,L(X)/(X\ln L(X))\to\infty$.

*Proof.* (a) Lemma 3.4 together with $p_s\ge\ln(s/4)/(s/4)$. (b) $K_rH_r/N\to0$ and $H_r\ge c_0N/L$ give $K_r\le\varepsilon L$ eventually, for every $\varepsilon>0$. Then $p\ge\ln(\varepsilon L)/(\varepsilon L)$. Moreover $L(4\cdot3^{s-1})\ge L(X)-1$ for $X<3^{s+1}$, because a factor $9/4$ crosses at most one tower. $\square$

| Background | Proven lower bound, any serving $D$ | Best known upper bound | Source |
|---|---|---|---|
| $\{0\}$ | unbounded | every unbounded budget | Cor. 2.3 (classical) |
| $\mathbb Q+\mathcal Z$ (uncountable) | unbounded | every unbounded budget (base $3$) | Cor. 2.4 |
| a countable list containing $x_*$ | $L(X)-C_D$ (LS-14) | $L(X)$, all admissible bases (LS-12) | Kernel-verified / Paper |
| $C_\gamma$ of LS-23 | $\log_3(\log_2X/4)-j_0(D)$ (LS-23 cost) | **Conditional** on $\mathbf A$: $\Theta(X\ln\ln X/\ln X)$; unconditionally none (existence open) | LS-23; Cor. 3.5(a) |
| $\Psi$ of LS-22 | unbounded; $D$ is not a finite modification of a union of groups (Phase 79 §5.3) | **Conditional**: $O(X\ln L/\sqrt L)$; unconditionally none | Cor. 3.5(b) |
| $C_\beta=U(\mathcal A_\beta)$ of LS-23 | not within $\beta$ | **Conditional**: A-route if $H_r=o(N/K_r)$ | LS-23 (B1) |

**For $C_\gamma$ the gap runs from $\log\log X$ to $X\log\log X/\log X$.** The upper end comes from A's window $K_r\le r/4$ (Prop. 3.6(a)), not from the entropy $\sqrt N$. No optimality is claimed in either direction, and no lower bound beyond LS-23's is proved here.

## 4. Where the dependence on the background enters

Two quantities govern the cost in this note, and they are logically independent. *Arithmetic*: membership in $\mathbb Q+\mathcal Z$ makes every unbounded budget suffice (Cor. 2.4), while a single computable $x_*$ already forces $\log^*$ (LS-14). *Entropy at precision $3^{-4N}$*: under $\mathbf A$ it determines the schedule, and the schedule determines $X\ln K/K$. For $\{0\}$ the entropy is $0$ but A's floor is still $X\ln\ln X/\ln X$, far above the classical answer. So entropy controls only the cost **of the A route**. Matching each background with its true cost is open beyond the rows of the table above.

## 5. B3: back to partitions

### 5.1 Four notions, kept apart

For a compact background $C$ and $D\subseteq\mathcal O$:

* **(i)** *Q79 for $C$*: one $D$ with $y-U(D)$ normal for every $y\in C$.
* **(ii)** *Disjointness*: in the LS-22 layout, additionally $D\cap g_k=\varnothing$ for every group, so $D\subseteq M:=\mathcal O\setminus\mathrm{Res}$, the set of column marks.
* **(iii)** *Log-star cost*: $d_D(X)\le\max(1,L(X))$.
* **(iv)** *Coupled*: $D$ is a union of classes of the same partition, and the backgrounds are produced by the same union $S$.

### 5.2 The dictionary, and what the partition actually asks

**Proposition 5.1** (*Paper proof*, absolute convergence). In the partition of Phase 78 Theorem 6.1, let $S\subseteq\mathbb N$, put $s_k=\mathbf 1[j(k)\in S]$, $w_k=U(D_{j(k)})=U(\mathrm{col}_{j(k)})+U(g_k)$ and $\Psi^{\rm full}(s)=\sum_ks_kw_k$. Then
$$
U(E_S)=U(\mathrm{col}_S)+\Psi(s)=U(\mathrm{col}_{S\setminus J})+\Psi^{\rm full}(s).
$$
So $\mathcal T$ at $x\in\mathcal X$, restricted to $S$ with $S\cap J$ not eventually constant on $J$ (an oscillating $s$), asks that $x+U(\mathrm{col}_T)+\Psi^{\rm full}(s)$ be normal for **every** $T\subseteq\mathbb N\setminus J$ and every oscillating $s$. By Lemma 1.0 this is equivalent to normality of $(-x-\Psi^{\rm full}(s))-U(\mathrm{col}_T)$.

*Consequences.*

* $\mathcal T\Rightarrow$ for each fixed label $l_0\notin J$, the single column $\mathrm{col}_{l_0}$ satisfies (ii) and (iii): its count is at most $\max(0,L-1-l_0)$. It must serve, in the sense of (i), every point of the **dense subset** $\{-x-\Psi^{\rm full}(s):s\text{ oscillating}\}$ of a compact set of upper box dimension $0$ (the argument of Phase 78 Prop. 6.2 applied to the classes $D_{j(k)}$, whose births are $o(X)$). Taking $T=\varnothing$, the points $x+\Psi^{\rm full}(s)$ must themselves be normal. **The coupled target therefore contains a log-star, group-disjoint selector problem whose selector is fixed before the background is formed.** By LS-23 (B1), no such statement holds for arbitrary compact sets of dimension $0$, so any proof must use the structure of $\Psi^{\rm full}$.
* (i) for $\Psi$ does not give (iv). The selectors in (iv) are column unions fixed by the Phase 76 staircase, not chosen after $\Psi$. (i) uses one $D$ for all points, whereas (iv) involves a family $\mathrm{col}_T$, and the point $\Psi^{\rm full}(s)$ in (iv) also contains the columns $\mathrm{col}_{J\cap S}$. Nor does (iv) give (i) for $\Psi$, because (iv) concerns oscillating $s$ only and the set $\Psi^{\rm full}$.

**Proposition 5.2** (*Paper proof*; complement form for any partition). Let $(D_i)$ be any partition of $\mathcal O$, $i_0$ a label, and $\Phi(s)=\sum_{i\ne i_0}s_iU(D_i)$. For every $x$, $\mathcal T$ at $x$ (all nonempty proper $S$) holds iff, for every $s\ne0$, both $x+\Phi(s)$ and $x+\ell-\Phi(s)$ are normal, where $\ell=\log2$. Indeed, for $S\ni i_0$, $U(E_S)=\ell-\Phi(\mathbf 1-s')$ with $s'\ne\mathbf1$.

So a class of the partition never acts as an independent selector: its sum is $\ell-\Phi(\mathbf1)$. "A selector that is part of the partition" is circular by construction. Checker §F.1 verifies the identity on a truncated $5$-class partition.

### 5.3 Disjointness pushes selectors into the marks

**Proposition 5.3** (*Paper proof*).

(a) The mark set satisfies $d_M(X)\le L(X)(L(X)-1)/2$ (stages $s\le L-2$, at most $s+1$ marks each; Phase 78 Thm 6.1) and $M\cap[1,2^{256})=\varnothing$. So **(ii) implies a budget of $(\log^*)^2$**.

(b) For the A law, $\Pr(D\subseteq M)=\prod_{m\in\mathrm{Res},\,m\ge3}(1-p_m)=0$, because $\sum_{m\in\mathrm{Res}}p_m=\infty$. Almost surely $D\cap\mathrm{Res}$ is infinite, and by Prop. 3.6(a) $d_D(X)>L(X)^2$ eventually. **A-route selectors violate (ii) and (iii) almost surely.**

(c) For any law supported on subsets of $M$, the A2 window $(l_n,u_n]=(n-r-2K,\,n-r+K]$ meets $M$ for at most $(3K+1)\,L(3N)^2$ of the $2N$ cuts $n\in[N,3N)$. For all other $n$, $Z_n$ is $\mathcal F_{l_n}$-measurable and $|\mathbb E(Z_n\mid\mathcal F_{l_n})|=1$, so the cancellation of A3 is unavailable.

This is a limitation of A's mechanism. It is not a proof that no disjoint selector exists.

### 5.4 The circular dependence of the residual image

Move a set $D^*\subseteq\mathrm{Res}\setminus\{1\}$ out of the residual (into new or existing column classes), and regroup $\mathrm{Res}\setminus D^*$.

**Proposition 5.4** (*Paper proof*; Finite certificate §F.4).

(a) *The LS-22 rule regroups only within tower ranges.* Groups close at the end of each range. So the groups of every range not meeting $D^*$ are unchanged as sets, provided the caps $\min(\max(1,\rho),k+1)$ are inactive there before and after the removal. For finite $D^*$ this holds in all but finitely many ranges. In that case the old and new images differ in finitely many rational coordinates: there is an index shift $\tau$ with $g'_{k-\tau}=g_k$ for large $k$, and for every $s'$ there is $s$ with $\Psi'(s')-\Psi(s)\in\mathbb Q$, and conversely. Normality questions for $\Psi'$ and $\Psi$ therefore coincide. Removing $5$ changes only the groups of range $3$ to $\{7,9,11\},\{13,15\}$ and leaves every other group unchanged. For infinite $D^*$, every range that meets $D^*$ is regrouped, and no such correspondence is available.

(b) *Under the carry-over rule* of §5.5, removing $5$ changes every later group (checked through $20001$).

(c) *No dimension-zero enclosure.* Whatever the regrouping rule, the new image contains the point $U(\mathrm{Res}\setminus D^*)=U(\mathrm{Res})-U(D^*)$. If $D^*$ is drawn from A's law, which has full support on subsets of odd $m\ge3$, then every compact set containing all possible modified images contains $\{U(\mathrm{Res})-U(F):F\subseteq\mathrm{Res}\setminus\{1\}\}$. At scale $3^{-n}$ the latter contains $2^{\#(\mathrm{Res}\cap[3,n-c_n])}$ points pairwise more than $2\cdot3^{-n}$ apart, by the $\tfrac78a_m$ separation, with $c_n=O(\log n)$. So its upper box dimension is at least $\ln2/(2\ln3)>0.3154$. **A's theorem cannot be applied to a fixed set enclosing all modified backgrounds.** The background must be fixed before the law, as A0's quantifier order already demands.

(d) The obstruction is to the method only. In the coupled requirement for the union of the new class of $D^*$ with all groups of $\mathrm{Res}\setminus D^*$, the selector cancels exactly: $U(D^*)+U(\mathrm{Res}\setminus D^*)=U(\mathrm{Res})$.

### 5.5 A carry-over grouping removes the oscillating witness

*Carry-over rule (a new radix for the residual).* Scan $\mathrm{Res}$ upward without closing groups at the ends of ranges. Group $g_k$ closes as soon as its size reaches $\min(\max(1,\rho(e)),k+1)$, where $e$ is the last element added and $\rho(e)=L(e)$ is its tower range ($\rho(1)=0$). Assign $g_k$ to class $j(k)$ as in Theorem 6.1.

**Proposition 5.5** (*Paper proof*; Finite certificate §F.3 through $X=400001$).

1. *Thin.* Suppose $g_k$ has $c$ elements at most $X$. When its $(c-1)$-st element $e$ was added the group stayed open, so $c-1<\min(\max(1,\rho(e)),k+1)$. Hence $c\le\min(\max(1,L(X)),l+1)$ with $l=j(k)\ge k$. This is exactly the bound used in the thinness proof of Theorem 6.1, and with the column count $\max(0,L(X)-1-l)$ the same two cases give $d_{D_l}(X)\le\max(1,L(X))$.
2. *Theorem 6.1 persists.* Groups are finite subsets of $\mathrm{Res}$ and are assigned along $J$ as before, so items (2)(a)–(e) carry over verbatim. Each group starts in one range, and late groups have at least $L-1$ elements, so the birth count of item (3) has the same derivation, and items (4) and Prop. 6.2 follow. (*Sketch*: only the thinness step is rewritten above.)
3. *Late groups are full.* If $k+1\ge\rho(\text{last})$, the group has exactly $\rho(\text{last})$ elements. The threshold rises by at most $1$ per added element, and every range $\ge2$ contains residual elements. Only finitely many groups are capped.
4. *No two late groups in an admissible set.* If $g\ne g'$ are late groups contained in $D$, with $g'$ later, then at $X=\max g'$ we get $d_D(X)\ge|g|+|g'|\ge1+L(X)>\max(1,L(X))$. Hence **every admissible $D$ that is a finite modification of a union of groups is finite**. Infinitely many groups in the union would leave infinitely many late groups inside $D$.

In the original LS-22 rule the last group of the range $\rho=2^d$ has $4$ elements ([Phase 78 Remark 6.3](../../phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out)), and [Phase 79 §5.3](../../phase79/Selection/README.md#53-the-ls-22-residual-image-and-an-oscillating-union) uses these groups for an infinite admissible union with exact cancellation. Under the carry-over rule, that witness and all its finite modifications vanish. **Q79 for the carry-over image remains open**, and by §5.6 its entropy keeps the order $N/\log^*N$. The simulation shows $41637$ full late groups through $400001$, three groups straddling a range boundary, and the first groups $\{1\},\{3,5\},\{7,9,11\},\{13,15,17,19\}$.

### 5.6 An entropy floor for every thin layout

**Proposition 5.6** (*Paper proof*). Let $(D_i)$ be a partition of $\mathcal O$ with $d_{D_i}\le\beta$ for all $i$, where $\beta\ge1$. Let $i_0$ be a label and $\Phi$ the binary image of the other classes. For an integer $X\ge17$ and $X'=X-c_X$ as in Prop. 3.3,
$$
\ln N_{\rm net}\bigl(\Phi,3^{-X}\bigr)\ \ge\ \ln2\Bigl(\frac{\lceil\lfloor X'\rfloor/2\rceil}{\beta(X')}-1\Bigr).
$$
For thin partitions ($\beta=\max(1,L)$) this gives $H_r(\Phi)\ge(2\ln2-o(1))N/L(4N)$. The same bound holds for every residual image whose groups have at most $\max(1,L)$ elements and cover a set of odd integers of density one, such as the LS-22 or carry-over groups.

*Proof.* By Phase 78 Lemma 3.1 with $\beta$ in place of $\max(1,L)$, at least $\lceil\lfloor X'\rfloor/2\rceil/\beta(X')$ classes are born at or below $X'$. Drop $i_0$. Two patterns first differing at the class born at $m$ differ by at least $w(m)-\sum_{\text{born after }m}U(D_i)\ge a_m-a_m/8$ (Phase 78 (1.1)), and $\tfrac78a_m>2\cdot3^{-X}$ for $m\le X'$. $\square$

**Consequence** (*Paper proof*, with Prop. 3.6(b)). **No regrouping, radix or layout of a thin partition brings the entropy of its class images below order $N/\log^*N$.** Under A1 this forces $K_r=o(\log^*3^r)$ and an A-route cost of $\omega(X\ln L/L)$. That is far above the class budget $L(X)$. So no class of a thin partition can arise as an A-route selector for the image of the other classes. Checker §F.2 verifies the $\tfrac78a_m$ separation exactly for all $32640$ pairs of unions of the first $8$ LS-22 groups.

### 5.7 Obstructions to all-thin partitions, and the open frontier

**Proven obstructions (inherited).** [Phase 78 Theorem 4.2](../../phase78/Partitions/README.md#42-the-theorem) (steering under $(\mathrm H_{k,r})$); [LS-18](../../../docs/results.md#ls-18) and Phase 78 Cor. 4.3 (bounded birth gaps); Phase 78 Cor. 4.4 (the LS-16 and LS-19 constructions fail $\mathcal T$); [LS-21](../../../docs/results.md#ls-21) (birth-run hypothesis); Phase 78 Prop. 8.1 (charging the Phase 76 bound separately to each restriction fails). On the other side, Phase 78 Thm 7.1 ([LS-22](../../../docs/results.md#ls-22)) shows that arguments using only sizes cannot refute $\mathcal T$.

**New here** (all are limitations of methods; none proves or refutes $\mathcal T$):

1. The coupled target contains a log-star, group-disjoint selector problem, fixed in advance, for a dense subset of $-x-\Psi^{\rm full}$ (Prop. 5.1).
2. Disjoint selectors have budget $(\log^*)^2$ and lie in $M$, where A's windows are empty. A-route selectors are a.s. neither disjoint nor thin (Prop. 5.3).
3. Moving a selector out of the residual changes the background, and no enclosing set has dimension zero (Prop. 5.4).
4. Every thin layout has class-image entropy at least of order $N/\log^*N$, so the A route costs $\omega(X\ln L/L)$ (Props. 5.6, 3.6).
5. The Phase 79 §5.3 exact-cancellation witnesses are an artifact of the short last groups and vanish under the carry-over rule (Prop. 5.5).

**Open.** $\mathcal T$ itself. Q79 for $\Psi$, $\Psi^{\rm full}$, the carry-over image and their translates. Whether a fixed column $\mathrm{col}_{l_0}$ serves $x+\Psi^{\rm full}(s)$ for oscillating $s$. Whether any $D$ serves $C_\gamma$. Any mechanism other than the A route that serves an uncountable compact set outside $\mathbb Q+\mathcal Z$.

## 6. Conditional interface for Wave 2

**Hypothesis $\mathbf A(C,(K_r))$.** Let $C\subset\mathbb R$ be nonempty, compact and of upper box dimension $0$, and let $H_r=\ln N_{\rm net}(C,3^{-4N})$ with $N=3^r$, using internal nets and closed balls as in §3.1. Let $(K_r)$ be nondecreasing integers with $K_r\ge3$, $K_r\to\infty$, $K_r\le r/4$ for large $r$, and $K_r(H_r+\ln N+1)/N\to0$. Select each odd $m\ge3$ independently with probability $p_m=\ln K_s/K_s$ for $3^s\le m<3^{s+1}$, never selecting $m=1$. Then almost surely $y-U(D)$ is normal in base $3$ for **every** $y\in C$.

* $\mathbf A_{\rm gen}$ is the hypothesis for every such schedule. $\mathbf A_{\rm env}$ is the hypothesis only for A's envelope $K_r=\lfloor\inf_{s\ge r}\min(s/4,\sqrt{3^s/(H_s+s+1)})\rfloor$ with floor $3$.
* **Cor. 3.5(a)** needs $\mathbf A$ for $C_\gamma$ with $K_r=\max(3,\lfloor r/4\rfloor)$, which is the envelope by Prop. 3.2. Either form suffices.
* **Cor. 3.5(b)** needs $\mathbf A_{\rm gen}$ for $K_r=\max(3,\lfloor\sqrt{L(4\cdot3^r)}\rfloor)$, or $\mathbf A_{\rm env}$, whose envelope is $\Theta(\sqrt{L(4\cdot3^r)})$ by §3.3. It also needs translation invariance for $-x-\Psi$; $N_{\rm net}$ is translation invariant.

**Items to check against A's surviving statement.**

1. The natural logarithm in $p_m$, and the exclusion of $m=1$.
2. Internal or external nets, and the precision $3^{-4N}$. Props. 3.1 and 3.3 are explicit in the precision $3^{-n}$, so a different precision only changes $n$ in them.
3. Base $3$ only, or also $3^t$ (bases $3c$ are not expected).
4. Any extra hypothesis such as $0\in C$ or $C\subseteq[0,1]$. Here $C_\gamma\subseteq[0,1]$ and $\Psi\subseteq[0,\ln2]$, and adjoining $0$ changes neither covering bound by more than a factor $2$.
5. Whether the almost-sure event can be intersected with the count event of Lemma 3.4. This is a countable intersection, so yes, if A's event has probability one.

If A's surviving inequality differs, for example with a different window or exponent, recompute the schedule from Props. 3.1 and 3.3. The cost remains $\Theta(X\ln K/K)$ for $p=\ln K/K$ by Lemma 3.4. If A fails, §§2, 3.1–3.4, 3.6 and 5 stand unchanged, and only Cor. 3.5 lapses.

## 7. Evidence per claim

| Claim | Label | Location |
|---|---|---|
| Lemma 1.0 | Paper proof (elementary) | §1 |
| Korobov Thm 1; Bailey–Crandall Thm 4.8, Cor. 4.9(v) | External input (statements verified as in §2.1) | §2.1 |
| Hypothesis check for Korobov and B–C (ii) | Paper proof; Finite certificate ($\delta\le200$) | §2.1; checker §A |
| Theorem 2.1 (any unbounded budget) | Paper proof from External input; direct classical corollary | §2.2; checker §B |
| Prop. 2.2, Cor. 2.3 (threshold) | Paper proof; Finite certificate (four rational controls, both signs) | §2.3; checker §C |
| Cor. 2.4 ($\mathbb Q+\mathcal Z$ at any unbounded budget, base $3$) | Paper proof (LS-24 + External input) | §2.4 |
| Bases $3^t$ | External input (Maxfield), not rechecked | §2.4 |
| Props. 3.1–3.3 (entropy of $C_\gamma$ and $\Psi$) | Paper proof; Finite certificate | §§3.2–3.3; checker §§D–E |
| Lemma 3.4 (all prefixes, one outcome) | Paper proof (Chernoff, Borel–Cantelli) | §3.4 |
| Cor. 3.5(a), (b) | **Conditional** on $\mathbf A$ | §3.5; checker §§D.3–D.4, E.4 |
| Prop. 3.6 (A-route floors) | Paper proof | §3.6 |
| Props. 5.1–5.6 | Paper proof; Finite certificate where marked | §5; checker §F |
| Prop. 5.5(2) (Theorem 6.1 persists under carry-over) | Paper proof (sketch: only thinness rewritten) | §5.5 |

## 8. Replay

From this folder, with Python 3 and the standard library only:

```sh
python3 -I -B checker.py > out.txt; echo $?      # 0
cmp out.txt expected_output.txt                   # no output
python3 -I -B -O checker.py | cmp - expected_output.txt
```

Every check is an explicit call, never `assert`, so the run with `-O` performs the same checks. Logarithms are certified brackets from correctly rounded `Decimal.ln` at 60 digits, widened by $10^{-50}$. Printed bounds are rounded outward. A run takes about five seconds. Finite checks certify only their finite statements, and no digit statistics are used as evidence. On Windows a redirected stdout uses CRLF, so compare after normalizing line endings.

### 8.1 Hail replay

Recorded on 20 December 2026 on the Linux server Hail (x86_64, Python 3.14.4). The two files were streamed over SSH into a private directory from `mktemp -d /tmp/p80b-costs.XXXXXX`, which `trap 'rm -rf "$T"' EXIT` removes. Afterwards no `/tmp/p80b-*` directory remained. Nothing else on Hail was touched.

```sh
tar cf - checker.py expected_output.txt | ssh -o BatchMode=yes hail '
  T=$(mktemp -d /tmp/p80b-costs.XXXXXX); trap "rm -rf \"$T\"" EXIT; cd "$T" && tar xf - &&
  python3 -I -B    checker.py > out1.txt 2> err1.txt; echo "plain exit=$?"
  python3 -I -B -O checker.py > out2.txt 2> err2.txt; echo "optimized exit=$?"
  cmp out1.txt expected_output.txt && echo "plain: byte-identical"
  cmp out2.txt expected_output.txt && echo "optimized: byte-identical"'
```

Both runs exited with status 0 and empty standard error, and both outputs are byte-identical to `expected_output.txt` (60 lines, LF endings, ending `ALL CHECKS PASSED`, 865 checks). A local Windows run (Python via miniconda) matches after removing carriage returns.

| File | SHA-256 |
|---|---|
| `checker.py` | `a9770694cb6b8605da48f08a49894b37b57699e174b5e941833a26d039893093` |
| `expected_output.txt` | `d182a72bddf4942a7235e3c5f0f1760c71a8a73297bdaa09cd8fa655f2b53d0c` |

The external PDFs were read but are not committed. Their SHA-256 digests as downloaded on 20 December 2026: Bailey–Crandall journal-version author PDF `9d1510fc72b6298295a3f10ca6d314936d083bc698982e0386e02bd8c9d9108f`, author manuscript `d6cb4c65494b8447428a480ba9c29139fcedfac47dc3fff029ec4a50a0d8db74`, Korobov full text from Math-Net.ru `301e676013daa639391ba5e65450f2e4e191bad0350fd08c0ba6ba083c3953e8`.
