# Phase 80 · B · What determines selection cost?

*Wave 1 builder note, package B (base commit `63decaf191c64a138313b4275d2ddebb36ac5ca3`), repaired in Wave 3 against the adversarial review [B-review](../../../reviews/phase80/B-review.md) and against Package A's reviewed theorem ([Selector](../Selector/README.md), [A-review](../../../reviews/phase80/A-review.md), minor revisions R1–R6 applied), from base `4d5f4e8d92db6645d262e646d8945c98aac88b4f`. Written with substantial AI assistance (Anthropic Opus). Cross-model review is not independent human peer review. Package A's theorem is now a **Paper proof** (its ternary word step is a Lean-supported paper proof via `normal_of_fourier`). Statements that use it are labelled **Paper proof via A** and are separated from B's own results in [§6](#6-interface-with-package-a). The point-by-point repair map is [§9](#9-repair-disposition). No benchmark status changes. Nothing here bears on the normality of $\log2$ or decides the all-thin partition target $\mathcal T$.*

## 0. Summary

The answer to the package question is that **the arithmetic of the background determines the cost, not its size**. The single point $0$ admits a base-$3$ selector under every unbounded budget, and this is a direct corollary of a classical theorem. Some other single points, and some compact sets of upper box dimension zero, provably need more. Package A serves every nonempty compact set of upper box dimension zero, in every integer base, at a sublinear cost. Its random route costs $\omega(X/\log X)$ for every background, and at least $X\log\log X/\log X$ when the probabilities are B's $\ln K/K$. For the LS-22 image $\Psi$ it costs $\omega(X/\log^*X)$, because thin layouts have net entropy of order $N/\log^*N$. Both general floors are approached up to slowly growing factors, for every background with $H_r=o(3^r/r)$ (such as $C_\gamma$) and for $\Psi$ (Prop. 3.7).

| # | Claim | Evidence | § |
|---|---|---|---|
| B1.1 | For every nondecreasing $\beta\ge0$ with $\beta(X)\to\infty$ there is an infinite $D=\{5^{f(i)}\}\subseteq\mathcal O\setminus\{1\}$ with $d_D(X)\le\min(\beta(X),\log_5X)$ for **all** real $X\ge1$ and $-U(D)$ normal in base $3$. The exponent searches run over positive integers. | Paper proof from External input (Korobov 1990, Thm 1; independently Bailey–Crandall 2002, Thm 4.8/Cor. 4.9(v)). Direct classical corollary. Finite certificate for the construction below a search cap (checker §§A–B) | [§2](#2-b1-the-fixed-zero-background) |
| B1.2 | A bounded budget admits no such $D$: $D$ is finite, so $U(D)$ is rational and not normal. Hence $\{0\}$ is served in base $3$ within $\beta$ **iff** $\beta$ is unbounded. There is no slowest admissible budget. | Paper proof; Finite certificate (checker §C) | [§2.3](#23-the-bounded-budget-obstruction-and-the-threshold) |
| B1.3 | The same $D$ serves every $y\in\mathbb Q+\mathcal Z$ in base $3$ (LS-24 Lemma 4.2). This lowers LS-24's cost in base $3$ from $\log^*$ to any unbounded budget. | Paper proof (LS-24 + External input) | [§2.4](#24-what-the-classical-selector-serves-and-what-it-does-not) |
| B1.4 | Phase 79 §5.1 and §7(2) ("optimal cost for zero is open") are superseded for zero in base $3$. The public manuscript already states the instance $f(i)=T_{i+2}$. | Reconciliation | [§2.5](#25-reconciliation-with-phase-79-51-and-credit) |
| B2.1 | Rapid-decay set $C_\gamma$ of LS-23: $\lfloor\sqrt{4N-1}\rfloor\ln2\le H_r\le\lceil2\sqrt N\rceil\ln2$ at precision $3^{-4N}$, $N=3^r$. A's envelope is $K_r=\max(3,\lfloor r/4\rfloor)$. | Paper proof; Finite certificate ($r\le60$, $s\le400$) | [§3.2](#32-the-rapid-decay-set-c_gamma) |
| B2.2 | The actual LS-22 image $\Psi$: exact group count below $2^{256}$, and $0.277258\le H_r/N\le0.277259$ for $21\le r\le160$. At $r=20$ the value lies in $(0.277259,0.277260)$. Asymptotically $(2\ln2-o(1))N/L(4N)\le H_r\le(2\ln2+o(1))N/(L(4N)-1)$. | Paper proof; Finite certificate (checker §E) | [§3.3](#33-the-actual-ls-22-grouped-image-psi) |
| B2.3 | All-prefix count for one outcome of any law with independent shell probabilities $q_s\ge1/s$ eventually, including the passage between shells: a.s. $\sum_{s_0\le t<s}\mu_t/2\le d_D(X)\le C_0(\omega)+2\sum_{s_0\le t\le s}\mu_t$ for every $X\in[3^s,3^{s+1})$. | Paper proof | [§3.4](#34-one-outcome-every-prefix) |
| B2.4 | Via A: $C_\gamma$ has a selector with $d_D(X)=\Theta(X(\log\log X)^\theta/\log X)$ a.s. for each $0<\theta\le1$ ($\theta=1$ for B's probabilities $\ln K/K$). $\Psi$ has selectors with $\Theta(X\log L/\sqrt L)$ (A's square-root envelope), $\Theta(X(\log L)^2/L)$ (A's direct schedule) and $\Theta(X(\log L)^{3/4}/L)$ (a sharper probability), $L=L(X)$. Each serves in every base $b\ge2$. | **Paper proof via A** | [§3.5](#35-corollaries-via-package-a) |
| B2.5 | A-route floors, almost surely for the law alone. With B's probabilities $q=\ln K/K$, the cost is $\ge cX\log\log X/\log X$ for every $C$, and $\omega(X\log L/L)$ when $H_r\gg N/L(4N)$, as for $\Psi$. For every law of A's family, the floors are $\omega(X/\log X)$ and $\omega(X/L)$ respectively, and B's two floors do not hold for that family. Below $2^{256}$ the A1 ratio for $\Psi$ exceeds $4/5$ whenever $K_r\ge3$. | Paper proof (method limitation); Finite certificate | [§3.6](#36-floors-of-the-a-route-and-comparison-with-ls-23) |
| B3.1 | In the LS-22 layout, $U(E_S)=U(\mathrm{col}_S)+\Psi(s)=U(\mathrm{col}_{S\setminus J})+\Psi^{\rm full}(s)$. If this layout realizes $\mathcal T$ at $x$, then a fixed off-$J$ column (label $0$ for the actual diagonal pick) is a group-disjoint selector with at most $\max(0,L-1-l_0)$ elements up to $X$ that must serve the dense reflected family $-x-\Psi^{\rm full}(s)$. Its quantifiers differ from those of Q79 for $\Psi$, so neither can be substituted for the other. No logical independence is claimed. | Paper proof | [§5.2](#52-the-dictionary-and-what-the-partition-actually-asks) |
| B3.2 | Disjoint selectors lie in the mark set $M$, with $d_M\le L(L-1)/2$ and $M\cap[1,2^{256})=\varnothing$. A-route selectors are a.s. neither disjoint nor thin. | Paper proof | [§5.3](#53-disjointness-pushes-selectors-into-the-marks) |
| B3.3 | Circularity: the residual image after moving $D^*$ out depends on $D^*$. A finite $D^*$ changes $\Psi$ only by rational coordinates. For the projected law $D^*=D\cap\mathrm{Res}$, every compact set that contains the modified image almost surely has upper box dimension $\ge\ln2/(2\ln3)$. | Paper proof; Finite certificate | [§5.4](#54-the-circular-dependence-of-the-residual-image) |
| B3.4 | New grouping rule (carry-over): every class stays thin, and no thin or admissible set contains two late groups. So the infinite exact-cancellation unions of Phase 79 §5.3, and their finite modifications, disappear. Q79 for the new image stays open. | Paper proof; Finite certificate ($X\le400001$: $41638$ full late groups) | [§5.5](#55-a-carry-over-grouping-removes-the-oscillating-witness) |
| B3.5 | Entropy floor: the binary image of all but one class of any $\beta$-thin partition has $\ln N(3^{-X})\ge\ln2\,(\lceil X'/2\rceil/\beta(X')-1)$. No layout of a thin partition gets below order $N/\log^*N$. The A route then costs $\omega(X/L)$ a.s., and $\omega(X\log L/L)$ with B's probabilities. | Paper proof | [§5.6](#56-an-entropy-floor-for-every-thin-layout) |

**First remaining gap.** Package A serves every nonempty compact set of upper box dimension zero, at cost $\omega(X/\log X)$ and no better by its method (Prop. 3.6). Even before A, uncountable compact sets outside $\mathbb Q+\mathcal Z$ were served at log-star cost: for a ternary normal $t$ and the square-position Cantor set $P\subset\mathcal Z$, LS-12 at $t$ followed by Lemma 4.2 serves $t+P$ (§2.4). For $C_\gamma$ the first gap now runs from LS-23's necessary count $\log_3(\log_2X/4)-O_D(1)$ to the best A-route costs $\Theta(X(\log\log X)^\theta/\log X)$, $0<\theta\le1$. The A method cannot reach $O(X/\log X)$.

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

**Theorem 2.1** (*Paper proof from External input*). Let $\beta$ be a budget with $\beta(X)\to\infty$. Put $e_i=\min\{e\in\mathbb Z_{\ge1}:\beta(5^e)\ge i\}$, which exists because $\beta$ is nondecreasing and unbounded (a search over real exponents need not attain its infimum), $f(0)=0$, $\delta_0=1$, and for $i\ge1$
$$
f(i)=\max\bigl(f(i-1)+\delta_{i-1},\ e_i\bigr),\qquad \delta_i=f(i)-f(i-1),\qquad D=\{5^{f(i)}:i\ge1\}.
$$
Then

1. $1\le\delta_1\le\delta_2\le\cdots$, so $f$ is strictly increasing with nondecreasing increments from $f(0)=0$, and $f(i)\ge i$;
2. $\beta(5^{f(i)})\ge i$ for every $i\ge1$;
3. $D\subseteq\mathcal O\setminus\{1\}$ is infinite and $d_D(X)\le\min(\beta(X),\log_5X)$ for **every** real $X\ge1$;
4. $U(D)=2\alpha$ with $\alpha=\sum_{i\ge1}5^{-f(i)}3^{-5^{f(i)}}$ normal in base $3$, so $0-U(D)$ is normal in base $3$.

*Proof.* (1) $\delta_i\ge\delta_{i-1}$ because $f(i)\ge f(i-1)+\delta_{i-1}$. (2) $f(i)\ge e_i$ and $\beta$ is nondecreasing. (3) Every $5^{f(i)}$ is odd and at least $5$. Fix $X\ge1$ and let $j=d_D(X)$. If $j=0$ there is nothing to prove, since $\beta\ge0$ and $\log_5X\ge0$. This covers $1\le X<5$ and every $X$ before the first choice, even if $\beta(1)=0$. Otherwise the $j$ smallest elements are at most $X$, so $5^{f(j)}\le X$, $\beta(X)\ge\beta(5^{f(j)})\ge j$ by (2), and $j\le f(j)\le\log_5X$ by (1). No shell or block structure is involved, and no continuity of $\beta$ is used: the bound holds at every real prefix, including equality at a jump. The indices are distinct odd integers at least $5$, by the strict increase of $f$. (4) $a_{5^e}=2\cdot5^{-e}3^{-5^e}$ exactly. Normality of $\alpha$ is Korobov's Theorem 1, and independently Bailey–Crandall's Corollary 4.9(v) via Theorem 4.8 (§2.1). Then apply Lemma 1.0 with $k=-2$. $\square$

*Finite certificate* (checker §B). The construction was run for eight budgets: $L$, $L\circ L$, $L\circ L\circ L$, $\lfloor\log_2\log_2X\rfloor$, a delayed $\log^*$, the linear budget, and two bounded controls. For $\beta=L$ it gives $f=1,2,3,4,7,28225$, where $28225$ is the least $e$ with $5^e>2^{65536}$, and $e_7$ lies beyond the search cap $e\le200000$. For $L\circ L$ it gives $f=1,2,7$, and for $L\circ L\circ L$ it gives $f=1,7$. The compositions use $L(0)=0$, and the double logarithm is clipped as $0$ for $X\le2$ (in particular $0$ at $X=1$) and $\max(0,\lfloor\log_2\log_2X\rfloor)$ for $X\ge2$. A stop of the search means only that the cap was exhausted; the bounded-budget obstruction is proved in §2.3. For each budget the checker verifies (1)–(3) exactly at every jump $X=5^{f(j)}$ generated below the cap, by brute force at every integer $X\le200000$ (a real $X$ has $d_D(X)=d_D(\lfloor X\rfloor)\le\beta(\lfloor X\rfloor)\le\beta(X)$), and checks condition (ii) at every increment. The identity $U(D)=2\alpha$ is checked exactly on four short exponent lists.

### 2.3 The bounded-budget obstruction and the threshold

**Proposition 2.2** (*Paper proof*). If $\beta\le B$ is bounded, every $D$ within $\beta$ has at most $B$ elements, so $U(D)$ is rational. In particular $D=\varnothing$ gives $0$. A rational number has an eventually periodic expansion in every base. If the period is $P$ and $b^r>P$, some word of length $r$ has limiting frequency $0$. So $\pm U(D)$ is not normal in any base.

**Corollary 2.3** (*Paper proof*). For a budget $\beta$, the following are equivalent: (a) some $D\subseteq\mathcal O$ within $\beta$ makes $0-U(D)$ normal in base $3$; (b) $\beta$ is unbounded. There is no slowest admissible growth: $L$ iterated any number of times, the inverse Ackermann function and every other unbounded budget work.

Checker §C computes exactly, for $D=\{5\},\{5,25\},\{3,5,7\},\{5,25,125,625\}$ and both signs, the preperiod (the $3$-adic valuation of the denominator), the period (the order of $3$ modulo the part prime to $3$), the periodicity itself, and a word absent from the periodic part, which therefore has limiting frequency $0$. Such a word may still occur in the preperiod: for $D=\{5\}$ the expansion begins with `00`, the very word absent from the cycle. For $\{5,25,125,625\}$ the preperiod is $625$, the period is $500$, and `000000` is absent from the period.

### 2.4 What the classical selector serves, and what it does not

**Corollary 2.4** (*Paper proof from LS-24 and External input*). For every unbounded budget $\beta$, the set $D$ of Theorem 2.1 makes $y-U(D)$ normal in base $3$ for every $y\in\mathbb Q+\mathcal Z$.

*Proof.* [Phase 79 Lemma 4.2](../../phase79/Selection/README.md#42-b3-a-digit-mass-criterion) (LS-24) with $x=-U(D)$. $\square$

This covers the square-position sets of Phase 79 Theorem 4.1 and every $C_\gamma$ whose ternary digit mass is $o(X)$ (LS-24 Theorem 4.3). In base $3$ the cost of LS-24 therefore drops from $L(X)$ to any unbounded budget.

**Kept separate.**

* *Bases divisible by three.* Theorem 2.1 gives base $3$. Bases $3^t$ follow by the classical base-power equivalence (J. E. Maxfield, Pacific J. Math. **3** (1953), 189–196). That is External input, not rechecked here. For $b=3c$ with $c$ not a power of $3$ (for example $6$, $12$, $15$), Korobov and Bailey–Crandall would need the series $\sum5^{-f}b^{-5^f}$, which is not $U(D)$. **No claim** is made for those bases. LS-12 covers them for countable lists at cost $L$, and Package A covers every compact set of upper box dimension zero in every base at cost $\omega(X/\log X)$ (§6). Whether $\{0\}$ has a selector below $\log^*$ in base $6$ is open.
* *Simultaneous translations.* Theorem 2.1 says nothing about $y\notin\mathbb Q+\mathcal Z$. By [LS-14](../../../docs/results.md#ls-14) one computable $x_*$ forces $d_D(X)\ge L(X)-C_D$ whenever $x_*-U(D)$ is merely simply normal in base $3$. So for single backgrounds the optimal cost already ranges from "any unbounded budget" (at $0$) to "at least $\log^*$ up to a constant" (at $x_*$). **The cost is not determined by the cardinality or the dimension of the background.**
* *Outside $\mathbb Q+\mathcal Z$ at log-star cost.* Take a ternary normal $t$ and the square-position Cantor set $P\subset\mathcal Z$ of Phase 79 Theorem 4.1. Applying Lemma 4.2 to $t$ and to $-t$ shows $t\notin\mathbb Q+\mathcal Z$, so the uncountable compact set $t+P$ lies outside this additive group. LS-12 at the single point $t$ gives an admissible $D$ with $t-U(D)$ normal, and Lemma 4.2 then serves all of $t+P$. So uncountable compact sets outside $\mathbb Q+\mathcal Z$ are served at log-star cost without Package A. What zero and $x_*$ contrast is the cost at one computable point.

### 2.5 Reconciliation with Phase 79 §5.1 and credit

[Phase 79 §5.1](../../phase79/Selection/README.md#51-the-fixed-zero-background) states that the only proven lower bound for $0$ is unboundedness of $d_D$ and that "the optimal cost for zero is open". Its §7, item 2, lists this as unresolved. For zero in base $3$, Corollary 2.3 shows that the lower bound is sharp and settles the question. The feasible budgets are exactly the unbounded ones, and no optimal growth rate exists. Other bases are not covered (§2.4).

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

Let $\Psi=\{\sum_ks_kU(g_k)\}$ be the image of [Phase 78 Theorem 6.1](../../phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out), and let $K(X)$ be the number of groups whose first element is at most $X$. By [Phase 78 Remark 6.3](../../phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out), every mark of stage $s$ satisfies $m\ge2^{8R_s}\ge2^{256}$. So below $2^{256}$ the residual set is every odd integer, and the groups can be computed exactly: $\{1\},\{3\},\{5,7,9\},\{11,13,15\}$, then $8190$ groups of $4$ covering $17..65535$, then groups of $5$ from $65537$. Hence, for integer $65537\le X<2^{256}$ (for real $X$ use $\lfloor X\rfloor$),
$$
K(X)=8194+\Bigl\lfloor\frac{X-65537}{10}\Bigr\rfloor+1 .
$$
Equivalently the count from $65537$ on is $8194+\lceil(\lceil X/2\rceil-32768)/5\rceil$. Checker §E.1 simulates the Phase 78 rule and confirms the formula at every integer $X\le400001$. These are counts of group starts; no claim is made that the entropy equals its upper bound.

**Proposition 3.3** (*Paper proof*). For every integer $X\ge1$, let $c_X$ be the least integer $c\ge1$ with $7\cdot3^c>8(X-c)$, and put $X'=X-c_X$, so $c_X=O(\log X)$ (with $K(x)=0$ for $x<1$). For $X=4\cdot3^r$, $r\ge1$, one has exactly $c_X=r+2$: the left side increases and the right side decreases in $c$, $c=r+1$ fails because $11\cdot3^r>8(r+1)$, and $c=r+2$ holds. Then
$$
K(X')\ln2\ \le\ \ln N_{\rm net}(\Psi,3^{-X})\ \le\ K(X)\ln2 .
$$

*Proof.* *Upper bound.* Fix the bits on the $K(X)$ groups starting at or below $X$, including their elements beyond $X$, and set the rest to $0$; these points lie in $\Psi$. Every untouched term has index $m>X$, so the error is at most $\sum_{m>X}2/(m3^m)\le\tfrac{2}{(X+1)3^{X+1}}\cdot\tfrac32=3^{-X}/(X+1)<3^{-X}$, summing over all larger integers. (This avoids $a_{X+1}$, which is outside the odd domain when $X$ is odd.) *Lower bound.* Two of the $2^{K(X')}$ such points (now with bits fixed only on groups starting up to $X'$) first differ at a group with first element $m\le X'$. Every later odd index weighs at most $a_m/8$ in total, so they are at least $a_m-\tfrac18a_m=\tfrac78a_m$ apart, by (1.1), whatever the interlacing of the groups. The inequality $\tfrac78a_m>2\cdot3^{-X}$ is equivalent to $7\cdot3^{X-m}>8m$. Since $3^{X-m}/m$ decreases in $m$, it holds for all $m\le X'$ by the choice of $c_X$. $\square$

**Numbers** (checker §E.2, $X=4N$, $N=3^r$, $1\le r\le160$, where $4\cdot3^{160}<2^{256}$). For $r=9$, $0.335005\le H_r/N\le0.335041$. For every $21\le r\le160$, $0.277258\le H_r/N\le0.277259$, near the value $\tfrac25\ln2$ of groups of $5$; the checker tests both endpoints at each of these $r$. The range cannot start at $20$: there the group counts are $1394715399\le K(X')$ and $K(X)\le1394715401$, and $0.277259197965\le H_{20}/N\le0.277259198364$ (outward-rounded brackets), so $0.277260$ is a valid upper endpoint from $r=20$ but $0.277259$ is not. Since $3H_r/N>4/5$ for every $1\le r\le160$, **A's ratio $K_r(H_r+\ln N+1)/N$ exceeds $4/5$ for every $K_r\ge3$ throughout this range.** A's envelope $\sqrt{3^s/(H_s+s+1)}$ is then below $\sqrt{15/4}<3$, so the floor $3$ is active throughout; the value $\approx1.90$ describes the five-element regime $21\le r\le160$. The entropy relation is asymptotic and constrains nothing on the finite range $r\le160$; it becomes active only in the tower limit.

**Asymptotics** (*Paper proof*). Groups starting at or below $X'$ lie in a single range $\rho\le L(X')$, have at most $\max(1,\rho)$ elements, and cover the residual elements up to $X'$. At most $L(L-1)/2$ marks lie below $X'$ (Phase 78 Thm 6.1 proof). So $K(X')\ge(\lceil X'/2\rceil-L(X')^2)/L(X')$: the lower count loses $O(\log X)$ sites and $O(L^2)$ marks and divides by at most $L$. For the upper count there are fewer than $\log_2X$ starts in ranges up to $L(X)-2$, at most $L(X)$ capped groups, two partial groups and at most $(X+1)/(2(L(X)-1))$ other starts, so $K(X)\le(X+1)/(2(L(X)-1))+\log_2X+L(X)+2$ for $L(X)\ge3$. Checker §E.3 confirms at six values of $X$ that $(X/2-L^2)/L\le K(X)\le(X+1)/(2(L-1))+\lfloor\log_2X\rfloor+L+2$, a slightly stronger form of both bounds. With $X=4N$ and $X'=4N-O(\log N)$,
$$
\bigl(2\ln2-o(1)\bigr)\frac{N}{L(4N)}\ \le\ H_r(\Psi)\ \le\ \bigl(2\ln2+o(1)\bigr)\frac{N}{L(4N)-1}.
$$
Thus $\Psi$ has upper box dimension $0$, but only by the factor $1/\log^*$.

### 3.4 One outcome, every prefix

Let $(q_s)_{s\ge1}$ be numbers in $[0,1]$ with $q_s\ge1/s$ for $s\ge s_1$. Select each odd $m\ge3$ independently with probability $q_s$, where $3^s\le m<3^{s+1}$; never select $1$. Shell $s\ge1$ contains exactly $3^s$ odd integers (checked for $s\le60$, and in general $\tfrac{3^{s+1}-1}2-\tfrac{3^s-1}2=3^s$), so its count $S_s$ has mean $\mu_s=3^sq_s\ge3^s/s$ for $s\ge s_1$. Every law of Package A's family (§6) qualifies: $K_rq_r\to\infty$ and $K_r\le r/4$ give $q_r\ge4K_rq_r/r\ge1/r$ eventually. In particular B's probabilities $q_s=\ln K_s/K_s$, with nondecreasing integers $3\le K_s\le s/4$ eventually, satisfy $q_s\ge\ln(s/4)/(s/4)\ge1/s$ for large $s$, since $x\mapsto\ln x/x$ decreases on $[e,\infty)$.

**Lemma 3.4** (*Paper proof*). Almost surely there is $s_0=s_0(\omega)$ such that for every real $X\ge3^{s_0}$, with $s=\lfloor\log_3X\rfloor$,
$$
\frac12\sum_{t=s_0}^{s-1}\mu_t\ \le\ d_D(X)\ \le\ C_0(\omega)+2\sum_{t=s_0}^{s}\mu_t,\qquad C_0=\sum_{t<s_0}S_t<\infty .
$$
Consequently $D$ is infinite almost surely, and $d_D(X)/X\to0$ almost surely if $q_s\to0$.

*Proof.* The multiplicative Chernoff bounds for a sum of independent indicators with mean $\mu$ give $\Pr(S\ge2\mu)\le(e/4)^\mu$ and $\Pr(S\le\mu/2)\le e^{-\mu/8}$ (standard; they follow from $\mathbb Ee^{uS}\le\exp(\mu(e^u-1))$ with $u=\pm\ln2$; for example Mitzenmacher–Upfal, *Probability and Computing*, §4.2; theorem numbers not rechecked). Since $\mu_s\ge3^s/s$ eventually, both series over $s$ converge. The first Borel–Cantelli lemma gives $s_0$ with $\mu_t/2<S_t<2\mu_t$ for all $t\ge s_0$; no independence between shells is needed.

*Passage between shells.* For $3^s\le X<3^{s+1}$, every element of $D$ up to $X$ lies in a shell $t\le s$. The complete shells $t\le s-1$ lie in $[1,X)$. The current shell $s$ is counted in full in the upper bound and omitted in the lower bound, and nothing else is involved. At $X=3^{s+1}$ the previous shell enters the lower sum and the new first odd belongs only to the new shell, so the bound is the same function of $s$ on each side of the crossing. No monotonicity of $q_s$ is used. For density, $3^{-s}\sum_{t\le s}3^tq_t\to0$ when $q_t\to0$, because the weights $3^{t-s}$ are geometric. $\square$

Lemma 3.4 is the count for a **single outcome** at **every** prefix. An expectation bound alone would not give it. For its own family Package A proves the sharper almost sure asymptotic ([Selector, A1 and Return to B](../Selector/README.md#return-to-b))
$$
d_D(X)\sim\sum_{t=1}^{s-1}3^tq_t+\Bigl(1+\Bigl\lfloor\frac{X-3^s}{2}\Bigr\rfloor\Bigr)q_s ,
$$
with shells indexed from $1$. Two consequences are used below. *Upper:* splitting at $\lfloor s/2\rfloor$, $d_D(X)=O(\sqrt X+Xq_{\lfloor s/2\rfloor})$. *Previous shell:* $d_D(X)\ge\tfrac12\mu_{s-1}>Xq_{s-1}/18$ once $s-1\ge s_0$.

**The cost is cumulative, not local.** For irregular schedules $d_D(X)$ need not be comparable with $Xq_s$. Take a singleton, $s_j=4\cdot2^{2^j}$ for $j\ge1$, $K_s=s_j/4=2^{2^j}$ on $[s_j,s_{j+1})$, $K_s=3$ for $s<16$, and $q_s=\ln K_s/K_s$. This schedule is nondecreasing, unbounded and eventually at most $s/4$ (from $s\ge12$), and it satisfies A's entropy relation since $H_r=0$. At $X=3^{s_j}$ ($j\ge2$) the previous shell contributes at least $Xq_{s_j-1}/6$ almost surely for large $j$, while $K_{s_j}=K_{s_j-1}^2$ ($j\ge2$) gives $q_{s_j-1}/q_{s_j}=K_{s_j-1}/2\to\infty$. So $d_D(X)/(Xq_s)\to\infty$ along these $X$. Under the regularity condition $q_{\lfloor s/2\rfloor}=O(q_s)$ the two bounds above give $d_D(X)=\Theta(Xq_s)$, because $q_s\le q_{s-1}\le q_{\lfloor s/2\rfloor}$ and $\sqrt X=o(Xq_s)$. Every schedule used in §3.5 and Prop. 3.7 is regular in this sense.

### 3.5 Corollaries via Package A

**Corollary 3.5(a)** (*Paper proof via A*, for $C_\gamma$ with $K_r=\max(3,\lfloor r/4\rfloor)$ and $q_r=\ln K_r/K_r$). Almost surely the selected $D$ serves every $y\in C_\gamma$ in every integer base $b\ge2$ (normality of $y-U(D)$, uniformly in $y$), $1\notin D$, and there are constants $0<c_1<c_2$ such that for $X\ge X_0(\omega)$
$$
c_1\,\frac{X\ln\ln X}{\ln X}\ \le\ d_D(X)\ \le\ c_2\,\frac{X\ln\ln X}{\ln X}.
$$
*Proof.* A's hypotheses (§6) hold: the schedule is nondecreasing, unbounded and at most $r/4$ for $r\ge12$; the entropy relation is Prop. 3.2; $q_r\le\ln3/3<1/2$ decreases weakly to $0$; and $K_rq_r=\ln K_r\to\infty$. *Count* (*Paper proof*). For $s\ge30$, split $\sum_{t\le s}3^tq_t$ at $\lceil s/2\rceil$ and use $q_t\le q_{\lceil s/2\rceil}\le\ln y/y$ with $y=s/8-1\ge e$ for the upper part. This gives $\sum_{t\le s}3^tq_t\le\tfrac32\,3^s\ln y/y+\tfrac{\ln3}{6}3^{\lceil s/2\rceil}$. Since $s/y\le10$ for $s\ge40$, Lemma 3.4 gives $c_2\le30\ln3+o(1)\approx33$. The previous shell gives $c_1$. Checker §D.3–D.4 certifies the deterministic envelope for $40\le s\le300$ (upper bracket of the shell sum against the lower bracket of the envelope), with the normalized upper constant at most $16.813$ and the normalized lower constant $\mu_{s-1}/2$ at least $0.1533$ on that range. These are deterministic bounds. Lemma 3.4 applies them almost surely only once $s-1\ge s_0(\omega)$, and the upper one still carries the finite initial cost $C_0(\omega)$. The lower constant tends to $\tfrac29\ln3$. $\square$

**Corollary 3.5(b)** (*Paper proof via A*, for $\Psi$). Take $K_r=\max(3,\lfloor\sqrt{L(4\cdot3^r)}\rfloor)$ and $q_r=\ln K_r/K_r$. The schedule is nondecreasing, tends to infinity and is at most $\sqrt L\le r/4$ for large $r$. By §3.3,
$$
\frac{K_r(H_r+\ln N+1)}{N}\le\sqrt{L}\Bigl(\frac{2\ln2\,(1+\tfrac1{4N})}{L-1}+\frac{\ln2\,(\log_2(4N)+L+2)+\ln N+1}{N}\Bigr)\to0,\qquad L=L(4N),
$$
where $K_r\le\sqrt L$ is used only for large $r$. So A yields almost surely a $D$ serving all of $\Psi$ in every base with $d_D(X)=\Theta(X\ln L(X)/\sqrt{L(X)})$, by Prop. 3.7(b) (instance S1). A's own default schedule, the tail infimum of $a_s=\min(s/4,\sqrt{3^s/(H_s+s+1)})$, has the same order $K_s\asymp\sqrt L$: by the two-sided bound of §3.3 every future raw width is at least a constant times the current $\sqrt L$, and the current width is at most a constant times it. So it gives the same cost. Sharper schedules are in Prop. 3.7(b).

*Translates and related images.* For each fixed $x$, apply A to the reflected translate $-x-\Psi$ as a new input. Its entropies and hence its law are the same, but the probability-one event depends on $x$. Equal entropies do not give a single event for all real translations. The same estimates apply to the full-class image $\Psi^{\rm full}$ of §5.2 and to the carry-over image of §5.5. Fixing the bits of every class or group started up to $X$ leaves an error at most $3^{-X}/(X+1)$, so their entropies have the same upper order by the birth counts of Phase 78 Theorem 6.1(3) and §5.5, and the same lower order by Prop. 5.6.

### 3.6 Floors of the A route, and comparison with LS-23

In this section a **law of A's family** means independent bits on odd $m\ge3$ with means $q_s$ on shell $s$, where $K_r$ are nondecreasing integers tending to infinity and eventually at most $r/4$, and $q_r\in(0,1/2]$ decreases weakly to $0$ with $K_rq_r\to\infty$ (§6). **B's probabilities** are the special case $q_r=\ln K_r/K_r$.

**Proposition 3.6** (*Paper proof*; a limitation of the method, not a lower bound for selectors). The following are almost sure statements about the law alone. They do not use A's normality theorem.

(a) For **every** background $C$ and every law of A's family, $d_D(X)\ln X/X\to\infty$. With B's probabilities, moreover $d_D(X)\ge c\,X\ln\ln X/\ln X$ for large $X$, for some $c>0$. So the A route never gives a budget $O(X/\ln X)$, let alone $\log^*$.

(b) If $H_r(C)\ge c_0N/L(4N)$ for large $r$, as for $\Psi$ (§3.3), $\Psi^{\rm full}$, the carry-over image and every thin layout (§5.6), then A's entropy relation forces $K_r=o(L(4\cdot3^r))$, and $d_D(X)L(X)/X\to\infty$. With B's probabilities, moreover $d_D(X)\,L(X)/(X\ln L(X))\to\infty$.

(c) The floors for B's probabilities in (a) and (b) do **not** hold for every law of A's family. For $q_s=\sqrt{\ln K_s}/K_s$ (instances of Prop. 3.7), a singleton with $K_s=\max(3,\lfloor s/4\rfloor)$ costs $\Theta(X\sqrt{\ln\ln X}/\ln X)$, and $\Psi$ with schedule S3 costs $\Theta(X(\ln L)^{3/4}/L)$.

*Proof.* (a) $K_sq_s\to\infty$ and $K_s\le s/4$ give $sq_s\ge4K_sq_s\to\infty$. For $3^s\le X<3^{s+1}$ the previous-shell bound gives $d_D(X)\ge Xq_{s-1}/18$, and $\ln X\ge(s-1)\ln3$, so $d_D(X)\ln X/X\ge(\ln3/18)(s-1)q_{s-1}\to\infty$. With B's probabilities, $K_{s-1}\le(s-1)/4$ and the decrease of $\ln u/u$ give $q_{s-1}\ge4\ln((s-1)/4)/(s-1)$, and $s-1\ge\log_3X-2$. (b) $K_rH_r/N\to0$ and $H_r\ge c_0N/L(4N)$ give $K_r\le\varepsilon L(4\cdot3^r)$ eventually, for every $\varepsilon>0$. Put $L'=L(4\cdot3^{s-1})$. Since $4\cdot3^{s-1}<2^X$, $L'\le L(X)+1$. Then $q_{s-1}=K_{s-1}q_{s-1}/K_{s-1}\ge K_{s-1}q_{s-1}/(\varepsilon L')$, which with the previous shell gives $\omega(X/L(X))$. With B's probabilities, $q_{s-1}\ge\ln(\varepsilon L')/(\varepsilon L')$, so the normalized liminf is at least $(1-o(1))/(18\varepsilon)$ for every $\varepsilon$. (c) is Prop. 3.7 with $\varphi(K)=\sqrt{\ln K}$, which is admissible there. Both costs are of smaller order than the corresponding floors for B's probabilities. $\square$

**Proposition 3.7** (*Paper proof via A*; sufficient schedules). Let $\varphi$ be positive and nondecreasing on the integers $K\ge3$, with $\varphi(K)\to\infty$, $\varphi(K)=o(K)$, $\varphi(K)/K$ nonincreasing and $\varphi(3)\le3/2$. Put $q_r=\varphi(K_r)/K_r$.

(a) Let $C$ be nonempty compact with $H_r=o(3^r/r)$ (which implies $\overline{\dim}_B(C)=0$ by bracketing arbitrary precisions between consecutive scales $3^{-4\cdot3^r}$ whose exponents have ratio $3$), for example a finite set or $C_\gamma$ (Prop. 3.1). With $K_r=\max(3,\lfloor r/4\rfloor)$, almost surely $D$ serves $C$ in every base $b\ge2$, $d_D(X)=O(X\varphi(\lfloor\log_3X\rfloor)/\ln X)$, and $d_D(X)\gg X\varphi(\lfloor(\log_3X-2)/4\rfloor)/\ln X$. For $\varphi(K)=(\ln K)^\theta$ with $0<\theta\le1$ this is $d_D(X)=\Theta(X(\ln\ln X)^\theta/\ln X)$.

(b) Let $\psi$ be positive and nondecreasing on the integers $u\ge3$, with $\psi(u)\to\infty$, $\psi(u)=o(u)$ and $u/\psi(u)$ nondecreasing. Let $C$ be nonempty compact with $H_r\le(c+o(1))N/L(4N)$ for some constant $c$ (again implying $\overline{\dim}_B(C)=0$); this holds with $c=2\ln2$ for $\Psi$, $\Psi^{\rm full}$, the carry-over image and all their translates. Put $u_r=L(4\cdot3^r)$, $K_r=\max(3,\lfloor u_r/\psi(u_r)\rfloor)$ if $u_r\ge3$ and $K_r=3$ otherwise. Then almost surely $D$ serves $C$ in every base and $d_D(X)=O(X\varphi(L)\psi(L)/L)$ with $L=L(X)$. Three instances:

| Instance | $\psi(u)$ | $\varphi(K)$ | Cost, almost surely | Origin |
|---|---|---|---|---|
| S1 | $\sqrt u$ | $\ln K$ | $\Theta(X\ln L/\sqrt L)$ | B's square-root choice; same order as A's default envelope |
| S2 | $\ln u$ | $\ln K$ | $\Theta(X(\ln L)^2/L)$ | A's direct schedule (A uses $L(N)$ in place of $L(4N)$) |
| S3 | $(\ln u)^{1/4}$ | $\sqrt{\ln K}$ | $\Theta(X(\ln L)^{3/4}/L)$ | sharper probabilities (B-review) |

*Proof.* *A's hypotheses.* $K_r$ is a nondecreasing integer sequence, since $u_r$ and $u/\psi(u)$ are nondecreasing. It tends to infinity because $\psi(u)=o(u)$, and it is eventually at most $r/4$: in (a) for $r\ge12$, in (b) because $u_r=o(r)$. Then $q_r\le\varphi(3)/3\le1/2$, $q_r$ decreases weakly because $\varphi(K)/K$ is nonincreasing, $q_r\to0$ because $\varphi(K)=o(K)$, and $K_rq_r=\varphi(K_r)\to\infty$. In (a), $K_r(H_r+\ln N+1)/N\le(r/4)(o(3^r/r)+r\ln3+1)/3^r\to0$. In (b), $K_rH_r/N\le(u_r/\psi(u_r))(c+o(1))/u_r\to0$ and $K_r(\ln N+1)/N\to0$. For the images the constant $c=2\ln2$ comes from §3.3 and the birth counts quoted in §3.5. Translates have the same $H_r$.

*Counts.* Use the upper and previous-shell bounds of §3.4. In (a), $K_{\lfloor s/2\rfloor}\ge s/9$ for $s\ge81$, so $q_{\lfloor s/2\rfloor}\le9\varphi(s)/s$ by the monotonicity of $\varphi(K)/K$ and of $\varphi$, and $s\le\log_3X$. For the lower bound, $K_{s-1}\le(s-1)/4$ gives $q_{s-1}\ge4\varphi(\lfloor(s-1)/4\rfloor)/(s-1)$. For $\varphi=(\ln)^\theta$ the two arguments of $\varphi$ give values asymptotic to $(\ln\ln X)^\theta$. In (b), for large $X$ we have $3^{\lfloor s/2\rfloor}\ge\log_2X$, so $u_{\lfloor s/2\rfloor}\ge L(\log_2X)=L-1$; and $4\cdot3^{s-1}<2^X$, so $u_{s-1}\le L+1$. Hence $K_{\lfloor s/2\rfloor}\ge K_*=\lfloor(L-1)/\psi(L-1)\rfloor\ge L/(2\psi(L))$ eventually, and $q_{\lfloor s/2\rfloor}\le\varphi(K_*)/K_*\le2\varphi(L)\psi(L)/L$. This proves the upper bound, since $\sqrt X$ is of smaller order. For the instances, $K_{s-1}\le K^*=\lfloor(L+1)/\psi(L+1)\rfloor$ gives $q_{s-1}\ge\varphi(K^*)\psi(L+1)/(L+1)$. In S1, $\ln K^*/\ln L\to1/2$, so $\varphi(K^*)\asymp\varphi(L)$; in S2–S3, $\ln K^*/\ln L\to1$, so $\varphi(K^*)\sim\varphi(L)$; in all three, $\psi(L+1)\sim\psi(L)$. The previous shell then gives the matching lower order. $\square$

Checker §E.4 tabulates four sample values of the leading entropy term $2\ln2\,K_r/(L-1)$ for each of S1–S3, and checks the monotonicity of the three width schedules for $3\le u\le300$ and of $\ln K/K$ and $\sqrt{\ln K}/K$ for $3\le K\le300$. These finite checks illustrate hypotheses that are proved above for all arguments.

**The two valid $\Psi$ rates.** Both $O(X\ln L/\sqrt L)$ (A1's square-root envelope, or S1) and $O(X(\ln L)^2/L)$ (S2) are valid. They come from different admissible schedules, and the second is smaller by the factor $\ln L/\sqrt L$. A1's envelope is a default choice and is not optimized for $\Psi$. S3 is smaller still. Within A's family nothing reaches $O(X/L)$ (Prop. 3.6(b)), and Prop. 3.7(b) comes within any factor $\varphi(L)\psi(L)$ allowed there.

| Background | Proven lower bound, any serving $D$ | A-route floor (Prop. 3.6) | Best known upper bound | Source |
|---|---|---|---|---|
| $\{0\}$ | unbounded | $\omega(X/\ln X)$ | every unbounded budget (base $3$) | Cor. 2.3 (classical) |
| $\mathbb Q+\mathcal Z$ (uncountable, unbounded) | unbounded | inapplicable (unbounded; law-only floor $\omega(X/\ln X)$ on any §3.6 law) | every unbounded budget (base $3$) | Cor. 2.4 |
| $t+P$ ($t$ base-$3$ normal, uncountable, outside $\mathbb Q+\mathcal Z$) | $0$ ($D=\varnothing$, or $D=\{3\}$ if nonempty required) | $\omega(X/\ln X)$ | $0$ (base $3$, via Lemma 4.2 directly; LS-12 gives $L(X)$) | §2.4, §5.1(i), Lemma 4.2 |
| a countable list containing $x_*$ | $L(X)-C_D$ (LS-14) | — | $L(X)$, all bases divisible by $3$ (LS-12) | Kernel-verified / Paper |
| $C_\gamma$ of LS-23 | $\log_3(\log_2X/4)-O_D(1)$ (LS-23 Thm 3.4) | $\omega(X/\ln X)$ | $\Theta(X(\ln\ln X)^\theta/\ln X)$, $0<\theta\le1$, every base | **Paper proof via A**: Cor. 3.5(a), Prop. 3.7(a) |
| $\Psi$ of LS-22 | unbounded; $D$ is not a finite modification of a union of groups (Phase 79 §5.3) | $\omega(X/L)$ | $\Theta(X(\ln L)^{3/4}/L)$, every base | **Paper proof via A**: Prop. 3.7(b) |
| $C_\beta=U(\mathcal A_\beta)$ of LS-23, $\beta=o(X)$ | not within $\beta$, not even eventually (LS-23; A5) | $\omega(X/\ln X)$ | served via A, since $H_r=o(N)$; cost set by its entropy | **Paper proof via A** |

**For $C_\gamma$ the gap runs from $\log\log X$ to $X(\ln\ln X)^\theta/\ln X$.** The A route cannot go below $\omega(X/\ln X)$ for any background, because of the window cap $K_r\le r/4$ together with $K_rq_r\to\infty$, not because of the entropy $\sqrt N$. No optimality is claimed in either direction, and no lower bound beyond LS-23's is proved here.

## 4. Where the dependence on the background enters

Two quantities govern the cost in this note, and they act separately. *Arithmetic*: membership in $\mathbb Q+\mathcal Z$ makes every unbounded budget suffice in base $3$ (Cor. 2.4), while a single computable $x_*$ already forces $\log^*$ (LS-14). *Entropy at precision $3^{-4N}$*: via A it constrains the admissible widths $K_r$, and with the probabilities $q_r$ the widths determine the cumulative mean $\sum_{t<s}3^tq_t+Jq_s$ (§3.4), not $Xq_s$ alone. For $\{0\}$ the entropy is $0$, yet every law of A's family costs $\omega(X/\ln X)$, far above the classical answer. So entropy controls only the cost **of the A route**. Matching each background with its true cost is open beyond the rows of the table above.

## 5. B3: back to partitions

### 5.1 Notions, kept apart

For a compact background $C$ and $D\subseteq\mathcal O$:

* **(i)** *Unrestricted service of $C$*: one $D$ with $y-U(D)$ normal for every $y\in C$, with no budget.
* **(Q79)** *Q79 for $C$* ([Phase 79 §1](../../phase79/Selection/README.md#1-exact-quantifiers)): (i) with $D$ **admissible**, that is $d_D(X)\le L(X)$ for every $X\ge1$. Since $L(1)=0$, this excludes $1$.
* **(ii)** *Disjointness*: in the LS-22 layout, additionally $D\cap g_k=\varnothing$ for every group, so $D\subseteq M:=\mathcal O\setminus\mathrm{Res}$, the set of column marks.
* **(iii)** *Thin cost*: $d_D(X)\le\max(1,L(X))$, the thin convention of Phase 78, which permits $1$. It differs from admissibility only at $X=1$.
* **(iv)** *Coupled*: $D$ is a union of classes of the same partition, and the backgrounds are produced by the same union $S$.

### 5.2 The dictionary, and what the partition actually asks

**Proposition 5.1** (*Paper proof*, absolute convergence and disjointness). In the partition of Phase 78 Theorem 6.1, let $S\subseteq\mathbb N$, put $s_k=\mathbf 1[j(k)\in S]$, $w_k=U(D_{j(k)})=U(\mathrm{col}_{j(k)})+U(g_k)$ and $\Psi^{\rm full}(s)=\sum_ks_kw_k$. Then
$$
U(E_S)=U(\mathrm{col}_S)+\Psi(s)=U(\mathrm{col}_{S\setminus J})+\Psi^{\rm full}(s).
$$
Call $s$ *oscillating* if it is not eventually constant. For an oscillating $s$ and every $T\subseteq\mathbb N\setminus J$, the set $S=\{j(k):s_k=1\}\cup T$ is a nonempty proper union, because $S\cap J$ is neither empty nor all of $J$. So $\mathcal T$ at $x\in\mathcal X$, for this partition, requires $x+U(\mathrm{col}_T)+\Psi^{\rm full}(s)$ to be normal for **every** such $T$, including $T=\varnothing$, and every oscillating $s$. By Lemma 1.0 this is equivalent to normality of $(-x-\Psi^{\rm full}(s))-U(\mathrm{col}_T)$.

*Consequences.*

* *A necessary condition for this layout.* Labels off $J$ exist in the actual construction: the diagonal selection starts above $0$ ([`Phase77Repair.pick`](../../../NormalityChecker/Phase77Repair.lean#L81), $j(0)=\mathrm{above}(\mathrm{chain}\,1,0)>0$), so $0\notin J$; choosing $R$ inside the even numbers would also leave every odd label off $J$. An arbitrary infinite $J$ need not omit a label. Fix $l_0\notin J$. Its column satisfies (ii), and its count is at most $\max(0,L-1-l_0)$, so it also satisfies (iii). **If this layout realizes $\mathcal T$ at $x$**, then by $T=\{l_0\}$ the fixed column $\mathrm{col}_{l_0}$ must serve, in the sense of (i), every point of the reflected family $\{-x-\Psi^{\rm full}(s):s\text{ oscillating}\}$, and by $T=\varnothing$ the points $x+\Psi^{\rm full}(s)$ must themselves be normal. Every finite bit prefix extends to an oscillating string and $\Psi^{\rm full}$ is continuous, so this family is dense in the compact set $-x-\Psi^{\rm full}(\{0,1\}^{\mathbb N})$, which has upper box dimension $0$ (the argument of Phase 78 Prop. 6.2 applied to the classes $D_{j(k)}$, whose births are $o(X)$). So realizing $\mathcal T$ with this layout requires a group-disjoint selector within the thin bound, fixed before the background is formed, for a dense subset of a dimension-zero compact set. By LS-23 (B1), no such statement holds for arbitrary compact sets of dimension $0$, so any proof must use the structure of $\Psi^{\rm full}$. The target $\mathcal T$ is existential over partitions and does not require the LS-22 layout.
* *No direct substitution with Q79 for $\Psi$.* The quantifiers differ. Q79 asks for one admissible $D$, chosen after $\Psi$, serving every point of $\Psi$. The layout requirement uses column unions fixed by the Phase 76 staircase, the whole family $\mathrm{col}_T$, the points $\Psi^{\rm full}(s)$, which also contain the columns $\mathrm{col}_{J\cap S}$, and oscillating $s$ only. So neither statement can be substituted for the other. This is not a proof of logical independence, and none is claimed.

**Proposition 5.2** (*Paper proof*; complement form for any partition). Let $(D_i)$ be any partition of $\mathcal O$, $i_0$ a label, and $\Phi(s)=\sum_{i\ne i_0}s_iU(D_i)$. For every $x$, $\mathcal T$ at $x$ (all nonempty proper $S$) holds iff, for every $s\ne0$, both $x+\Phi(s)$ and $x+\ell-\Phi(s)$ are normal, where $\ell=\log2=U(\mathcal O)$. Indeed, split according to membership of $i_0$: for $S\ni i_0$, $U(E_S)=\ell-\Phi(\mathbf 1-s')$, and the omitted pattern $\mathbf1-s'$ is nonzero because $S$ is proper.

So a class of the partition never acts as an independent selector: its sum is $\ell-\Phi(\mathbf1)$. "A selector that is part of the partition" is circular by construction. Checker §F.1 verifies the identity on a truncated $5$-class partition.

### 5.3 Disjointness pushes selectors into the marks

**Proposition 5.3** (*Paper proof*).

(a) Each column receives at most one mark per stage $s$ with $l\le s\le L-2$ (Phase 76, as quoted in Phase 78 Thm 6.1), so the mark set satisfies $d_M(X)\le L(X)(L(X)-1)/2$, including $0$ at $L=0,1$, and $M\cap[1,2^{256})=\varnothing$. So **(ii) implies a budget of $(\log^*)^2$**.

(b) For every law of A's family, $\Pr(D\subseteq M)=\prod_{m\in\mathrm{Res},\,m\ge3}(1-p_m)=0$, because $p_m\ge1/s$ on shell $s$ eventually and $\mathrm{Res}$ has density one, so $\sum_{m\in\mathrm{Res}}p_m=\infty$. Almost surely $D\cap\mathrm{Res}$ is infinite, and by Prop. 3.6(a) $d_D(X)>L(X)^2$ eventually. **A-route selectors violate (ii) and (iii) almost surely.**

(c) For any law supported on subsets of $M$, the A2 window $(l_n,u_n]=(n-r-2K,\,n-r+K]$ meets $M$ for at most $(3K+1)\,L(3N)^2$ of the $2N$ cuts $n\in[N,3N)$, which is $o(N)$ for late shells. For all other $n$ there is no fresh random bit, $Z_n$ is $\mathcal F_{l_n}$-measurable and $|\mathbb E(Z_n\mid\mathcal F_{l_n})|=1$, so the cancellation of A3 is unavailable.

This is a limitation of A's mechanism. It is not a proof that no disjoint selector exists.

### 5.4 The circular dependence of the residual image

Move a set $D^*\subseteq\mathrm{Res}\setminus\{1\}$ out of the residual (into new or existing column classes), and regroup $\mathrm{Res}\setminus D^*$.

**Proposition 5.4** (*Paper proof*; Finite certificate §F.4).

(a) *The LS-22 rule regroups only within tower ranges.* Groups close at the end of each range. So the groups of every range not meeting $D^*$ are unchanged as sets, provided the caps $\min(\max(1,\rho),k+1)$ are inactive there before and after the removal. For finite $D^*$ this holds in all but finitely many ranges, because the cap eventually disappears even after the deletion. In that case the old and new images differ in finitely many rational coordinates, up to a reindexing: there is an index shift $\tau$ with $g'_{k-\tau}=g_k$ for large $k$, and for every $s'$ there is $s$ with $\Psi'(s')-\Psi(s)\in\mathbb Q$, and conversely. Normality questions for $\Psi'$ and $\Psi$ therefore coincide. Removing $5$ changes only the groups of range $3$ to $\{7,9,11\},\{13,15\}$ and leaves every other group unchanged. For infinite $D^*$ this argument gives no general correspondence.

(b) *Under the carry-over rule* of §5.5, removing $5$ makes every later group differ from the group with the same index. *Proof.* Measure positions by ranks in the original residual stream. Let $e_k$ and $e'_k$ be the ranks of the last elements of $g_k$ before and after the removal. Then $e_1=\mathrm{rank}(5)<e'_1=\mathrm{rank}(7)$, since $g_1=\{3,5\}$ and $g'_1=\{3,7\}$. Suppose $e'_k>e_k$. After the removed element both streams coincide, so $g'_{k+1}$ starts strictly later than $g_{k+1}$. At each equal offset its element is larger, so its threshold $\min(\max(1,\rho),k+2)$ is weakly larger, because $\rho$ is nondecreasing. By first hitting, $g'_{k+1}$ needs at least as many elements, and $e'_{k+1}>e_{k+1}$. By induction $g'_k\ne g_k$ for every $k\ge1$. This compares equal indices only; checker §F.4 confirms it for the $2500$ same-index groups through $20001$, excluding the final partial group.

(c) *No dimension-zero enclosure.* Let $D^*=D\cap\mathrm{Res}$ be the projection of a law of A's family onto the residual, or sample the projected bits directly; unprojected A does not enforce containment in the residual. Whatever the regrouping rule, the new image contains the all-ones point $U(\mathrm{Res}\setminus D^*)=U(\mathrm{Res})-U(D^*)$. Every finite residual cylinder has positive probability. By continuity and closedness, every compact set that contains the modified image almost surely therefore contains $\{U(\mathrm{Res})-U(F):F\subseteq\mathrm{Res}\setminus\{1\}\}$. Freezing all bits beyond $n-c_n$, with $c_n=O(\log n)$, leaves $\#(\mathrm{Res}\cap[3,n-c_n])=n/2-o(n)$ free bits by the mark bound, and the $\tfrac78a_m$ separation makes the resulting points pairwise more than $2\cdot3^{-n}$ apart. So its upper box dimension is at least $\ln2/(2\ln3)>0.3154$. This uses the unrestricted projected support. It gives no such result for a law confined to a fixed thin budget. **A's theorem cannot be applied to a fixed set that almost surely encloses the modified background.** The background must be fixed before the law, as A's quantifier order already demands.

(d) The obstruction is to the method only. In the coupled requirement for the union of the new class of $D^*$ with all groups of $\mathrm{Res}\setminus D^*$, the selector cancels exactly: $U(D^*)+U(\mathrm{Res}\setminus D^*)=U(\mathrm{Res})$, for the residual and the removed set together.

### 5.5 A carry-over grouping removes the oscillating witness

*Carry-over rule (a new radix for the residual).* Scan $\mathrm{Res}$ upward without closing groups at the ends of ranges. Group $g_k$ closes as soon as its size reaches $\min(\max(1,\rho(e)),k+1)$, where $e$ is the last element added and $\rho(e)=L(e)$ is its tower range ($\rho(1)=0$). Assign $g_k$ to class $j(k)$ as in Theorem 6.1.

**Proposition 5.5** (*Paper proof*; Finite certificate §F.3 through $X=400001$).

1. *Thin.* Suppose $g_k$ has $c$ elements at most $X$. If $c\le1$ then $c\le\min(\max(1,L(X)),k+1)$ trivially. If $c\ge2$, the group stayed open when its $(c-1)$-st element $e$ was added, so $c-1<\min(\max(1,\rho(e)),k+1)$ and $c\le\min(\max(1,L(X)),k+1)\le\min(\max(1,L(X)),l+1)$ with $l=j(k)\ge k$. Adding the column count $\max(0,L(X)-1-l)$, the two cases of the thinness proof of Theorem 6.1 give $d_{D_l}(X)\le\max(1,L(X))$. At $X=1$ the allowance is $1$, which the class $j(0)\ni1$ uses.
2. *Theorem 6.1 persists.* Every group closes by size $k+1$, so groups are finite subsets of $\mathrm{Res}$, and they are assigned along $J$ as before; every class contains an infinite column. Items (2)(a) and (2)(c)–(e) carry over. Item (2)(b) carries over except its example of initial groups, which becomes $\{1\},\{3,5\},\{7,9,11\},\{13,15,17,19\}$. *Births.* At a cutoff $X$ with $L=L(X)$, groups starting in ranges up to $L-2$ start at or below $T_{L-2}<\log_2X$, so there are fewer than $\log_2X$ of them; completed uncapped later groups consume at least $L-1$ residual elements each; at most $L$ groups are capped, and one can be unfinished. Adding the marks for column births gives the inherited upper estimate of item (3) and zero birth density, hence item (4) and Prop. 6.2. Finitely many extras change $\sum_kc_{j(k)}U(g_k)$ only by a rational correction, so the LS-19 normality conclusions persist.
3. *Late groups are full.* For a closed group the threshold is nondecreasing along its elements, so by first hitting its size equals the threshold at its last element. Exclude $g_0=\{1\}$. If $k\ge1$ and $k+1\ge\rho(\text{last})$, the group has exactly $\rho(\text{last})$ elements. Only finitely many groups are capped: for a late group ending in range $\rho$, the completed groups and this one cover the residual through $T_{\rho-1}$ with at most $\rho$ elements each, so $k+1\ge(T_{\rho-1}/2-O(\rho^2))/\rho>\rho$ eventually.
4. *No two late groups in a thin or admissible set.* If $g\ne g'$ are late groups contained in $D$, with $g'$ later, then at $X=\max g'$ we get $d_D(X)\ge|g|+|g'|\ge1+L(X)>\max(1,L(X))$. A finite modification of an infinite union of groups keeps infinitely many intact groups, and all but finitely many of them are late. Hence **every thin (in particular every admissible) $D$ that is a finite modification of a union of groups is finite.**

In the original LS-22 rule the last group of the range $\rho=2^d$ has $4$ elements for large $d$ ([Phase 78 Remark 6.3](../../phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out)), and [Phase 79 §5.3](../../phase79/Selection/README.md#53-the-ls-22-residual-image-and-an-oscillating-union) uses these groups for an infinite admissible union with exact cancellation. Under the carry-over rule, by injectivity of $U$ and the $\tfrac78$ gap, such infinite exact witnesses and the finite-modification mechanism for those unions disappear. Finite witnesses remain, and other rational differences are undecided. **Q79 for the carry-over image remains open**, and by §5.6 its entropy keeps the order $N/\log^*N$. The simulation through $400001$ finds $41640$ groups, the last one, $\{399993,\dots,400001\}$, closed; $41638$ full late groups; three groups straddling a range boundary; and the first groups $\{1\},\{3,5\},\{7,9,11\},\{13,15,17,19\}$. The checker tests thinness at every observed element and tests closure before excluding any group from fullness. It tests neighbouring pairs of late groups; fullness gives the statement for every pair.

### 5.6 An entropy floor for every thin layout

**Proposition 5.6** (*Paper proof*). Let $(D_i)$ be a partition of $\mathcal O$ with $d_{D_i}\le\beta$ for all $i$, where $\beta\ge1$. Let $i_0$ be a label and $\Phi$ the binary image of the other classes. For an integer $X\ge17$ and $X'=X-c_X$ as in Prop. 3.3,
$$
\ln N_{\rm net}\bigl(\Phi,3^{-X}\bigr)\ \ge\ \ln2\Bigl(\frac{\lceil X'/2\rceil}{\beta(X')}-1\Bigr).
$$
For thin partitions ($\beta=\max(1,L)$) this gives $H_r(\Phi)\ge(2\ln2-o(1))N/L(4N)$. The same asymptotic floor holds for every residual image whose groups have at most $\max(1,L)$ elements and cover a set of odd integers of density one, such as the LS-22 or carry-over groups: replace the odd count by $X'/2-o(X')$. For the full classes indexed by $J$, only $O(L^2)$ off-$J$ births can be lost, with the same asymptotic floor.

*Proof.* By Phase 78 Lemma 3.1 with $\beta$ in place of $\max(1,L)$, at least $\lceil X'/2\rceil/\beta(X')$ classes are born at or below $X'$. Drop $i_0$, which discards at most one label. Two patterns first differing at the class born at $m$ differ by at least $w(m)-\sum_{\text{born after }m}U(D_i)\ge a_m-a_m/8$ (Phase 78 (1.1)), irrespective of how the classes interlace, and $\tfrac78a_m>2\cdot3^{-X}$ for $m\le X'$. $\square$

The upper bounds of §§3.3 and 5.5 give the matching order for these specific layouts. No arbitrary thin layout is promised a matching upper bound.

**Consequence** (*Paper proof*, with Prop. 3.6(b)). **No regrouping, radix or layout of a thin partition brings the entropy of its class images below order $N/\log^*N$.** For a law of A's family applied to such an image, A's entropy relation forces $K_r=o(L(4\cdot3^r))$. Almost surely the A-route cost is then $\omega(X/L)$, and $\omega(X\ln L/L)$ with B's probabilities. Either is far above the class budget $L(X)$. So almost surely no draw from such a law is thin, and no class of a thin partition arises as an A-route selector for the image of the other classes. Checker §F.2 verifies the $\tfrac78a_m$ separation exactly for all $32640$ pairs of unions of the first $8$ LS-22 groups.

### 5.7 Obstructions to all-thin partitions, and the open frontier

**Proven obstructions (inherited), each under its stated hypotheses.** [Phase 78 Theorem 4.2](../../phase78/Partitions/README.md#42-the-theorem) (steering under $(\mathrm H_{k,r})$); [LS-18](../../../docs/results.md#ls-18) and Phase 78 Cor. 4.3 (bounded birth gaps); Phase 78 Cor. 4.4 (the LS-16 and LS-19 constructions fail $\mathcal T$); [LS-21](../../../docs/results.md#ls-21) (birth-run hypothesis); Phase 78 Prop. 8.1 (charging the Phase 76 bound separately to each restriction fails). On the other side, Phase 78 Thm 7.1 and Cor. 7.2 ([LS-22](../../../docs/results.md#ls-22)) show that arguments using only the three specified size inequalities cannot refute $\mathcal T$.

**New here** (all are limitations of methods; none proves or refutes $\mathcal T$):

1. Realizing $\mathcal T$ with the LS-22 layout requires a fixed off-$J$ column, a group-disjoint selector within the thin bound, to serve a dense subset of $-x-\Psi^{\rm full}$ (Prop. 5.1).
2. Disjoint selectors have budget $(\log^*)^2$ and lie in $M$, where A's windows are empty. A-route selectors are a.s. neither disjoint nor thin (Prop. 5.3).
3. Moving a selector out of the residual changes the background, and no set that almost surely encloses the modified image has dimension zero (Prop. 5.4).
4. Every thin layout has class-image entropy at least of order $N/\log^*N$, so the A route costs $\omega(X/L)$ almost surely, and $\omega(X\ln L/L)$ with B's probabilities (Props. 5.6, 3.6).
5. The infinite exact-cancellation witnesses of Phase 79 §5.3 are an artifact of the short last groups and vanish under the carry-over rule (Prop. 5.5).

**Open.** $\mathcal T$ itself. Q79 (admissible budget) for $\Psi$, $\Psi^{\rm full}$, the carry-over image and their translates; Package A serves each of them, but at cost $\omega(X/L)$. Whether a fixed column $\mathrm{col}_{l_0}$ serves $-x-\Psi^{\rm full}(s)$ for oscillating $s$. Whether $C_\gamma$ has a selector of cost $O(X/\ln X)$ or smaller, in particular at log-star cost, and closing the gap to LS-23's lower bound. Disjoint selection at log-star cost.

## 6. Interface with Package A

The Wave 1 hypothesis $\mathbf A$ of this note follows from Package A's surviving theorem, which passed Wave 2 with minor revisions only ([A-review](../../../reviews/phase80/A-review.md) §0; revisions R1–R6 applied in [Selector](../Selector/README.md)). This section states the form used here and separates what depends on it.

### 6.1 A's theorem, as used here

**Theorem A** ([Selector, A0–A4, extensions and Return to B](../Selector/README.md#return-to-b); *Paper proof*). Let $C\subset\mathbb R$ be nonempty, compact and of upper box dimension $0$. Let $H_r$ be the natural logarithm of the least size of a net **in $C$** of closed radius $3^{-4N}$, $N=3^r$, or any upper bound for it. Let $K_r$ be nondecreasing integers with $K_r\to\infty$ and $K_r\le r/4$ eventually, and let $0<q_r\le1/2$ decrease weakly to $0$, such that
$$
\frac{K_r(H_r+\ln N+1)}{N}\to0,\qquad K_rq_r\to\infty ,
$$
with the natural logarithm throughout. Select each odd $m\ge3$ independently with probability $p_m=q_s$ for $3^s\le m<3^{s+1}$, and never select $m=1$. Then almost surely

1. $D$ is infinite and $d_D(X)\sim\sum_{s=1}^{r-1}3^sq_s+Jq_r=o(X)$ at every real cutoff, where $3^r\le X<3^{r+1}$ and $J=\#\{m\text{ odd}:3^r\le m\le X\}$;
2. for every integer base $b\ge2$ and every fixed $h\in\mathbb Z\setminus\{0\}$, $\sup_{y\in C}\bigl|M^{-1}\sum_{n<M}e(hb^n(y-U(D)))\bigr|\to0$, so every $y-U(D)$, $y\in C$, is normal in every base $b\ge2$, with uniform word frequencies for each fixed base and word.

*Evidence in A.* The uniform ternary Weyl limit, the count, the powers of three and the all-bases moving-window extension are Paper proofs (the all-bases extension also passed an independent third-provider recheck in `reviews/phase80/A-allbases-recheck.md`). The passage from ternary Weyl limits to ternary normality is a Lean-supported paper proof (`NormalityChecker.normal_of_fourier`), and A's finite window backbone is formalized in `NormalityChecker/Phase80SelectorWindow.lean`. Every base-$3$ conclusion below is independent of the all-bases extension. A's default schedule is the tail infimum of $a_s=\min(s/4,\sqrt{3^s/(H_s+s+1)})$ with floor $3$ and $q_r=\ln K_r/K_r$. Its direct schedule for $\Psi$ is $K_r=\max(3,\lfloor L(N)/\ln L(N)\rfloor)$ with the same probabilities.

### 6.2 Resolution of the Wave 1 interface items

1. *Logarithm and $m=1$.* Natural logarithm throughout (A-review R1; with $\log_2$, $K=3$ would give $q>1/2$). The index $1$ is never selected.
2. *Nets and precision.* Internal nets of closed radius $3^{-4N}$, as in §3.1, or any upper bound for $H_r$. Props. 3.1 and 3.3 are explicit in the precision $3^{-n}$.
3. *Bases.* Base $3$, powers $3^t$, and every integer base $b\ge2$, on one event after a countable intersection.
4. *Extra hypotheses.* None. No containment in $[0,1]$ and no membership of $0$ is required, and $0$ may be adjoined. Translates are new inputs with the same $H_r$, each with its own probability-one event (§3.5).
5. *Intersections.* A's count event, its normality events and the events of Lemma 3.4 have probability one, so countably many of them intersect.

### 6.3 What depends on A

| Result | Depends on Theorem A? | Label |
|---|---|---|
| §2 (B1.1–B1.4), Lemma 1.0 | No | Paper proof from External input; LS-24 |
| Props. 3.1–3.3 (entropies) | No | Paper proof; Finite certificate |
| Lemma 3.4 (count for one outcome) | No: a statement about the law | Paper proof |
| Prop. 3.6 (floors), Prop. 5.3(b) | No: statements about the law, not about normality | Paper proof |
| Props. 5.1–5.6 | No | Paper proof; Finite certificate where marked |
| Cor. 3.5(a), (b), Prop. 3.7, the rows of the §3.6 table marked "via A", the "served by A" remarks | **Yes** | **Paper proof via A** |

If A's proof failed, only the last row would lapse. Its count statements would remain true statements about the law.

### 6.4 Cost formulas

* The cost of every law of A's family is the **cumulative** mean $\sum_{s<r}3^sq_s+Jq_r$ (Theorem A(1); Lemma 3.4 up to constants). The Wave 1 sentence "the cost remains $\Theta(X\ln K/K)$ by Lemma 3.4" is withdrawn: §3.4 gives an admissible schedule for a singleton along which $d_D(X)/(Xq_s)\to\infty$. The local form $\Theta(Xq_s)$ holds under the regularity condition $q_{\lfloor s/2\rfloor}=O(q_s)$, which every schedule of §3.5 and Prop. 3.7 satisfies.
* For $\Psi$, both $O(X\ln L/\sqrt L)$ (A's square-root envelope, or S1) and $O(X(\ln L)^2/L)$ (A's direct schedule S2) are valid. They come from different schedules, and the second is smaller. Sharper probabilities give $\Theta(X(\ln L)^{3/4}/L)$ (S3). Every law of A's family costs $\omega(X/L)$ on $\Psi$, and $\omega(X\ln L/L)$ with B's probabilities (Props. 3.6–3.7).
* For every background, every law of A's family costs $\omega(X/\ln X)$, and with B's probabilities at least $cX\ln\ln X/\ln X$. Whenever $H_r=o(3^r/r)$, for instance for $C_\gamma$, the cost $\Theta(X(\ln\ln X)^\theta/\ln X)$ is attained for each $0<\theta\le1$.

## 7. Evidence per claim

| Claim | Label | Location |
|---|---|---|
| Lemma 1.0 | Paper proof (elementary) | §1 |
| Korobov Thm 1; Bailey–Crandall Thm 4.8, Cor. 4.9(v) | External input (statements verified as in §2.1) | §2.1 |
| Hypothesis check for Korobov and B–C (ii) | Paper proof; Finite certificate ($\delta\le200$) | §2.1; checker §A |
| Theorem 2.1 (any unbounded budget) | Paper proof from External input; direct classical corollary | §2.2; checker §B (below the search cap) |
| Prop. 2.2, Cor. 2.3 (threshold, base $3$) | Paper proof; Finite certificate (four rational controls, both signs) | §2.3; checker §C |
| Cor. 2.4 ($\mathbb Q+\mathcal Z$ at any unbounded budget, base $3$) | Paper proof (LS-24 + External input) | §2.4 |
| $t+P$ outside $\mathbb Q+\mathcal Z$ at log-star cost | Paper proof (LS-12 + LS-24 Lemma 4.2) | §2.4 |
| Bases $3^t$ for the classical selector | External input (Maxfield), not rechecked | §2.4 |
| Props. 3.1–3.3 (entropy of $C_\gamma$ and $\Psi$) | Paper proof; Finite certificate | §§3.2–3.3; checker §§D–E |
| Lemma 3.4 (all prefixes, one outcome) | Paper proof (Chernoff, Borel–Cantelli) | §3.4 |
| Irregular schedule example | Paper proof | §3.4 |
| Cor. 3.5(a), (b); Prop. 3.7 | **Paper proof via A** (A: Paper proof; ternary word step Lean-supported) | §§3.5–3.6; checker §§D.3–D.4, E.4 |
| Prop. 3.6 (A-route floors and their scope) | Paper proof | §3.6 |
| Props. 5.1–5.6 | Paper proof; Finite certificate where marked | §5; checker §F |
| Prop. 5.5(2) (Theorem 6.1 persists under carry-over) | Paper proof (thinness and births rewritten; the other items carry over) | §5.5 |

## 8. Replay

From this folder, with Python 3 and the standard library only:

```sh
python3 -I -B checker.py > out.txt; echo $?      # 0
cmp out.txt expected_output.txt                   # no output
python3 -I -B -O checker.py | cmp - expected_output.txt
```

Every check is an explicit call, never `assert`; the checker parses its own source and fails if it finds an assert statement, so the run with `-O` performs the same checks. Logarithms are certified brackets from correctly rounded `Decimal.ln` at 60 significant digits, widened by $10^{-50}$. Every comparison that certifies an inequality uses the bracket endpoint on the conservative side, and printed bounds round outward at both division and quantization. A run takes two to five seconds. Finite checks certify only their finite statements, and no digit statistics are used as evidence. `expected_output.txt` is stored with LF line endings. On Windows a redirected stdout uses CRLF, so compare after removing carriage returns, and export with `core.autocrlf=false` before replaying elsewhere.

**What the checker covers** (Finite certificate only; it certifies no normality and no almost sure event). §A: four series identities and the cube inequality for increments $1$–$200$. §B: eight budget prefixes with $i\le40$, exponent search cap $200000$, the bound at every generated jump and by brute force at every integer $X\le200000$. §C: four rational controls with both signs. §D: entropy exponents through $r=60$, the envelope through $s=400$, and the shell-sum envelope on $40\le s\le300$ with certified brackets. §E: the group-start formula through $400001$; for $1\le r\le160$ the cutoff $c_X=r+2$, the tail identity, the two-sided entropy bracket and $3H_r/N>4/5$; both decimal endpoints for $21\le r\le160$ and the regression at $r=20$; the group-count bounds at six $X$; four samples of the leading entropy term for each of S1–S3; monotonicity of the S1–S3 widths for $3\le u\le300$ and of $\ln K/K$, $\sqrt{\ln K}/K$ for $3\le K\le300$. §F: $16$ complement patterns, $32640$ separation pairs, the carry-over grouping through $400001$ (thinness at every observed element, closure of the final group, $41638$ full late groups, neighbouring late pairs, three straddling groups), $2500$ same-index regrouped groups with their rank displacement, the enclosure cutoff for $20\le n\le2000$, and the lower bound $\ln2/(2\ln3)>0.3154$.

### 8.1 Hail replay

Recorded on 20 December 2026 on the Linux server Hail (`Linux 7.0.0-43-generic x86_64`, Python 3.14.4), never WSL, and without touching `~/wave3b-timing` or `~/phase79-hail`. The two LF index blobs (`git show :notes/phase80/Costs/checker.py` and `:…/expected_output.txt`) were streamed as base64 over `ssh -o BatchMode=yes hail` into a private directory created with `set -eu; umask 077; T=$(mktemp -d /tmp/p80b-wave3.XXXXXXXX); trap 'rm -rf -- "$T"' EXIT; cd "$T"`. The expected output had first been generated on Hail by the same checker in a separate private directory of the same kind.

```sh
sha256sum checker.py expected_output.txt
python3 -I -B checker.py > plain 2> err1        # exit 0, 2.23 s wall
python3 -I -B -O checker.py > opt 2> err2       # exit 0, 2.33 s wall
cmp plain expected_output.txt                    # identical
cmp opt expected_output.txt                      # identical
cmp plain opt                                    # identical
wc -lc plain opt err1 err2                       # 78 lines, 5861 bytes each; stderr empty
sha256sum plain opt
```

Both exits were $0$, both standard error streams were empty, and both outputs are byte-identical to `expected_output.txt` (78 lines, 5861 bytes, LF, no carriage return, ending `checks: 734  failures: 0` and `ALL CHECKS PASSED`). Afterwards `ls -d /tmp/p80b-wave3.*` found no directory. A local Windows run matches after removing carriage returns.

| File | SHA-256 |
|---|---|
| `checker.py` | `cdbd602271dca7616e0d67477d2c7d3b4352bcfbc9cf1cdffe428dc4dbf2462d` |
| `expected_output.txt`, `plain`, `opt` | `50621e1151fd02137148b33ea2ba63362cc2faa5ef50bd810695c9954aed24e0` |

The Wave 1 replay of the previous checker (`a9770694…093893`, output `d182a72b…53d0c`, 865 checks) is superseded. The check count fell because several per-index checks are now single range checks; no tested statement was dropped.

The external PDFs were read but are not committed. Their SHA-256 digests as downloaded on 20 December 2026: Bailey–Crandall journal-version author PDF `9d1510fc72b6298295a3f10ca6d314936d083bc698982e0386e02bd8c9d9108f`, author manuscript `d6cb4c65494b8447428a480ba9c29139fcedfac47dc3fff029ec4a50a0d8db74`, Korobov full text from Math-Net.ru `301e676013daa639391ba5e65450f2e4e191bad0350fd08c0ba6ba083c3953e8`.

## 9. Repair disposition

Wave 3 repair of every item of [B-review](../../../reviews/phase80/B-review.md), with the A-to-B interface closed against [Selector](../Selector/README.md) as reviewed in [A-review](../../../reviews/phase80/A-review.md).

| Review item | Verdict | Disposition |
|---|---|---|
| B1.1 | ACCEPT WITH MINOR REVISIONS | Theorem 2.1 now minimizes over $e\in\mathbb Z_{\ge1}$ and says why the minimum exists; the zero count for $1\le X<5$ and before the first choice, equality at a jump and the absence of any continuity assumption are explicit. "Beyond any computable range" is now "beyond the search cap". |
| B1 scope (lines 26, 301) | correction | The blanket claim that no mechanism serves an uncountable compact set outside $\mathbb Q+\mathcal Z$ is removed. §2.4 adds $t+P$, served at log-star cost by LS-12 and Lemma 4.2. The first remaining gap is restated (§0). |
| B1.2–B1.4 | ACCEPT | Unchanged in substance. B1.4 and §2.5 now say "for zero in base $3$". |
| B2.1 | ACCEPT | Unchanged. |
| B2.2 | REVISE | The interval is now $21\le r\le160$ for $[0.277258,0.277259]$, with $r=20$ recorded as lying in $(0.277259,0.277260)$ and its group counts stated. "Any computable scale" is replaced by the finite range. The value $1.90$ is attributed to the five-element regime, and the floor $3$ is active throughout. Prop. 3.3 holds for every integer $X\ge1$, with $c_X=r+2$ at $X=4\cdot3^r$; its upper bound now sums over all larger integers, avoiding $a_{X+1}$ at odd $X$. The real-$X$ convention for $K(X)$ and the equivalent ceiling form are stated. |
| B2.3 | ACCEPT | Lemma 3.4 is generalized to every law with $q_s\ge1/s$ eventually (no monotonicity used), which covers A's family. A's sharper asymptotic is quoted. |
| B2.4 | ACCEPT WITH MINOR REVISIONS | The arbitrary auxiliary function is replaced by the explicit hypotheses of Prop. 3.7 on $\psi$ and $\varphi$. "$K_r\le\sqrt L$ only eventually" is explicit. The constants $16.813$ and $0.1533$ are described as deterministic bounds that need $s-1\ge s_0$ and the initial cost $C_0(\omega)$. The §3.6 table cites LS-23 Theorem 3.4 as $\log_3(\log_2X/4)-O_D(1)$ and records the upper bounds via A. |
| B2.5 | REVISE | Prop. 3.6 now separates B's probabilities $q=\ln K/K$, for which the floors $cX\ln\ln X/\ln X$ and $\omega(X\ln L/L)$ hold, from A's family, for which the true floors are $\omega(X/\ln X)$ and $\omega(X/L)$. Prop. 3.6(c) and Prop. 3.7 record the review's counterexamples ($q=\sqrt{\ln K}/K$: $\Theta(X\sqrt{\ln\ln X}/\ln X)$ for a singleton, $\Theta(X(\ln L)^{3/4}/L)$ for $\Psi$). Every floor in §§0, 3.6, 4, 5.6, 5.7 and 6 carries its law condition. |
| §6 line 319 (general local cost) | REJECTED | Withdrawn. §3.4 proves that the cost is the cumulative mean and gives the review's irregular singleton schedule with $d_D(X)/(Xq_s)\to\infty$; $\Theta(Xq_s)$ is stated only under $q_{\lfloor s/2\rfloor}=O(q_s)$. |
| B3.1 | REVISE | §5.1 restores Q79's admissible budget $d_D\le L$, which excludes $1$, and separates unrestricted service (i) from the thin convention (iii). Prop. 5.1 is now a necessary condition **for this layout**. It uses oscillation for nonemptiness and properness, includes $T=\varnothing$, and gives density by prefix extension and continuity. It names an actual off-$J$ label ($0$, since the diagonal pick starts above $0$; or odd labels for $R$ even) and notes that an arbitrary infinite $J$ need not omit one. The two-way non-implication claim is withdrawn in favour of "no direct substitution". The sign in the open list is corrected to $-x-\Psi^{\rm full}(s)$. Prop. 5.2 names the split by membership of $i_0$ and $U(\mathcal O)=\ln2$. |
| B3.2 | ACCEPT | Unchanged. The mark count now notes $0$ at $L=0,1$, and (b) covers every law of A's family. |
| B3.3 | ACCEPT WITH MINOR REVISIONS | (a): the cap disappears even after a finite deletion, and for infinite deletions the text says only that the argument gives no general correspondence. (b): a paper proof by rank displacement replaces the finite check, comparing equal indices. (c): the law is projected, $D^*=D\cap\mathrm{Res}$; the enclosure is for compact sets containing the modified image almost surely, by continuity and closedness; the free-bit count uses the mark bound. No result is claimed for a fixed thin budget. (d): the cancellation is stated for the residual and removed set together. |
| B3.4 | ACCEPT WITH MINOR REVISIONS | Thinness handles $c=0,1$ directly; $X=1$ is noted. "Verbatim" is replaced: item (2)(b)'s example of initial groups changes. The birth count is rederived, with the rational correction for finite extras. $g_0$ is excluded from fullness, and the eventual absence of caps is proved. The finite count is corrected to $41638$ full late groups among $41640$ groups, with the last group closed. The conclusion is limited to infinite witnesses: finite witnesses remain and other rational differences are undecided. |
| B3.5 | ACCEPT WITH MINOR REVISIONS | The floor is stated with $\lceil X'/2\rceil$ and one discarded label, and is independent of interlacing; density-one residual groups and full classes are handled. No matching upper bound is promised for arbitrary thin layouts. The consequence keeps "almost surely" and the law restriction. §5.7 limits Phase 78 Thm 7.1 to the three specified size inequalities. |
| §6 | REVISE | Rewritten as [§6](#6-interface-with-package-a): A's surviving theorem (entropy relation, $K_rq_r\to\infty$, natural logarithm, odd $m\ge3$, internal nets in $C$ or any upper bound, base $3$ and every $b\ge2$), the five interface items resolved, a table of what depends on A, and the two reconciled $\Psi$ rates with the sharper S3. Each translate is a separate input with its own event. |
| Checker | REVISE | No assert statement: the checker parses its own source and checks this. The docstring's "million" is now $200000$. Search stops are labelled as exhaustion of the cap. The conventions $L(0)=0$ and the clipped double logarithm are stated. "Missing" is replaced by "absent from the periodic part", with the $D=\{5\}$ preperiod caveat. D.3 now compares the upper bracket of the shell sum with the lower bracket of the envelope. E.3 uses $X/2$ and $\lfloor\log_2X\rfloor$. E.2 runs from $r=1$ and tests both decimal endpoints at every $21\le r\le160$, with a regression at $20$. E.4 is described as four samples per schedule. F.3 includes every observed element, tests closure before excluding the final group and checks the count $41638$. F.4 adds the rank-displacement check. F.5 prints a strict lower bound. Output and prose are synchronized, `expected_output.txt` is LF, and both modes were replayed on Hail (§8.1). |
