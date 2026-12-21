# Phase 81 · B · One partition for every proper union and bounded pattern

*Wave 1 builder note, package B. Base commit `9586cc2cfc0c619e49bd2ea11aaceac77a1eb75a` (tree `0076eecae3c80de586a741cadef2c5a9de17d09a`). Written with substantial AI assistance (Anthropic Opus), independently of Package A: no Package A text was read, and the moving-block estimate was imported only as the explicit hypothesis $(\mathrm H_A)$ of [§4](#4-the-imported-hypothesis-h_a). Repaired in Wave 3 (base `a279c893e2e136b59089bae0df256154f580e281`) against the [Wave 2 review](../../../reviews/phase81/B-review.md), again with AI assistance (Anthropic Opus). Following that review, Wave 3 reads [Package A §3](../Selector/README.md#3-common-moving-block-lemma) and records that it discharges $(\mathrm H_A)$ ([§4.1](#41-discharge-of-h_a-by-package-a-3)). Every repair is listed in [§11](#11-wave-3-repair-log). Cross-model review is not independent human peer review. Finite checks verify finite instances only. No benchmark status changes. Nothing here bears on the normality of $\log2$; the all-ones diagonal stays outside every conclusion.*

[Dispatch](../../../docs/phase81-dispatch.md#b--every-proper-union-of-one-partition) · [Block packet](../../../docs/phase81-blocks.md) · [Phase 76 §2](../../phase76/Results.md#2-theorem-1-one-partition-for-all-unions-and-all-bounded-patterns) · [Phase 78 partitions](../../phase78/Partitions/README.md) · [Phase 80 costs](../../phase80/Costs/README.md) · [Checker](checker.py) · [Expected output](expected_output.txt)

## 0. Summary

Fix a nonempty compact $C\subset\mathbb R$ of upper box dimension zero and put $C_0=C\cup\{0\}$. The **B law** (independent uniform permutations of the labels $0,\dots,w-1$ on every full block of $w$ odd slots) gives one random partition $(D_i)_{i\ge0}$ of all positive odd integers. The verdicts:

| # | Claim | Verdict | Evidence | § |
|---|---|---|---|---|
| B1 | For **every** outcome, the $D_i$ partition $\mathcal O$, each $D_i$ is infinite (label $i$ occurs in shell $t$ exactly when $i<\min(w_t,3^t)$; shell $t$ has a full block exactly when $w_t\le3^t$, which holds eventually), and for $3^r\le X<3^{r+1}$, $\sup_id_{D_i}(X)\le\tfrac32\sqrt X+3X/(2w_{\lfloor r/2\rfloor+1})+r+1$. So every class has density zero, uniformly in $i$. Births number at most $w_r+1=O(\log X)$, so the LS-21 run hypothesis and the bounded-gap hypothesis of LS-18 fail. For $C_\gamma$ each class has $d_{D_i}(X)=\Theta(X/\ln X)$. For $\Psi$ the cost is $\Theta(Xg(L)/L)$. The classes are not thin. | **Proved** | Paper proof (deterministic); Finite certificate (checker §§C, E) | [§2](#2-b1-partition-structure-and-the-common-count) |
| B2 | Binary indicators at $0$: every nonempty proper $S$ makes $U(E_S)$ absolutely normal. The complement identity $U(E_S)+U(E_{\mathbb N\setminus S})=\ln2$ is exact. $S=\varnothing,\mathbb N$ are excluded. | **Proved** (Wave 1: Conditional on $(\mathrm H_A)$) | Paper proof: Theorem 5.1 with $(\mathrm H_A)$ from A §3 ([§4.1](#41-discharge-of-h_a-by-package-a-3)); Finite certificate §F.1 | [§6.1](#61-b2-binary-indicators-at-0) |
| B3 | The same with any background: $y+U(E_S)$ is absolutely normal for every $y\in C$, uniformly in $y$, with $S$ chosen after the partition. | **Proved** (Wave 1: Conditional on $(\mathrm H_A)$) | Paper proof: Theorem 5.1 with A §3 (§4.1) | [§6.2](#62-b3-binary-unions-with-background) |
| B4 | Bounded nonconstant integer patterns. (a) The finite lemma: most-frequent value, distinguished slot, the exact identity $\mathbb E\lvert s^{-1}\sum_{j\in S}z_j\rvert^2=\lvert\mu\rvert^2+\frac{w-s}{s(w-1)}(1-\lvert\mu\rvert^2)$ and the conditional modulus $\le\lvert M_n(d)\rvert+\sqrt{(2H+1)/w}$. (b) The filtration, the active-label bound, the Azuma union bound $4(4N+1)\exp(H_r+w\ln(2H+1)-\varepsilon^2N/(1024K))$ and the countable intersection. Together these give the **reduction theorem**: the Weyl means are bounded by the mean of $\lvert M_n\rvert$. (c) Absolute normality of $y+\sum_ic_iU(D_i)$ for every bounded nonconstant $c$ and $y\in C_0$, uniformly over each stratum $(H,u,v)$. | (a), (b) **Proved**. (c) **Proved** (Wave 1: Conditional on $(\mathrm H_A)$) | (a) Paper proof and Finite certificate §§A, B. (b) Paper proof, starting at the shell $r_0$ of §5; Finite certificate §H.2. (c) Paper proof: (b) with A §3 (§4.1) | [§3](#3-b4a-the-finite-sampling-lemma), [§5](#5-b4b-the-reduction-theorem) |
| B5 | (a) Joint normality, in each integer base, of every fixed finite tuple of distinct class sums, and of union sums over disjoint label sets leaving a label out. (b) **Diagonal control.** For every outcome and every horizon some nonempty proper union has Weyl mean $\ge1-2\pi\varepsilon$ at $y=0$, and its complement tracks $\ln2$. So no convergence uniform over patterns without a fixed disagreement witness holds, and uniform decay on the complements for every fixed $h\ne0$ would imply normality of $\ln2$. Tails $[L,\infty)$ need $\min_{i\ge L}\min D_i\ge m_*$, not one late birth. | (a) **Proved** with an External input (multidimensional Weyl criterion, locator verified). (b) **Proved** | (a) Paper proof with A §3 (§4.1). (b) Paper proof; Finite certificate §§F.3, H.3 | [§7](#7-b5-joint-normality-and-the-diagonal-control) |
| B6 | Exact replay: 114 checks, including the three boundary fixtures of the Wave 2 review (§H), byte-identical under `-I -B` and `-I -B -O` on Hail. Nine Lean 4 candidate signatures elaborate against Mathlib on Hail; none is proved. | Finite certificate; Lean statements Open | [§8](#8-b6-exact-replay-and-lean-targets) |

**Status of $(\mathrm H_A)$.** Wave 1 left open $(\mathrm H_A)$, the shell average $N^{-1}\sum_n\lvert M_n^{(k)}\rvert\to0$ for the deterministically positioned block $J_n$ in the moving window, and proved only the unconditional reduction [Theorem 5.1](#5-b4b-the-reduction-theorem), which bounds the Weyl means by these averages. [Package A §3](../Selector/README.md#3-common-moving-block-lemma) proves this estimate for B's specified block $J_n\subseteq W_n$ under (S), in every integer base, with no further hypothesis. The Wave 2 review checked the comparison of the two interfaces, and [§4.1](#41-discharge-of-h_a-by-package-a-3) records it. The normality conclusions B2–B5(a) are therefore paper proofs of the combined A/B argument. They are exactly as strong as A §3, which, like this note, has had cross-model review only and no independent human peer review. **Remaining gap.** Thinness: the method forces counts of order at least $X/\log X$ per class ([§2.4](#24-method-floors)), so density zero leaves the original all-thin log-star problem $\mathcal T$ ([Phase 78](../../phase78/Partitions/README.md#1-setting-and-conventions)) open.

## 1. Definitions and quantifier order

$\mathcal O$ is the set of positive odd integers, $a_m=2/(m3^m)$, $U(D)=\sum_{m\in D}a_m$, $d_D(X)=\#(D\cap[1,X])$ for real $X\ge1$, $e(t)=e^{2\pi it}$, $\ell=\ln2=U(\mathcal O)$. $T_0=1$, $T_{j+1}=2^{T_j}$, $L(X)=\min\{j:X\le T_j\}$. A real is **normal in base $b$** if the sequence $\{b^ny\}$ is uniformly distributed modulo one. By Weyl's criterion this holds iff $M^{-1}\sum_{n<M}e(hb^ny)\to0$ for every integer $h\ne0$; the passage from these Fourier limits to word frequencies is [`NormalityChecker.normal_of_fourier`](../../../NormalityChecker/Correlations.lean). **Absolutely normal** means normal in every integer base $b\ge2$.

**Background and schedule.** $C$ is nonempty, compact and of upper box dimension zero. $C_0=C\cup\{0\}$ has the same properties, since one extra point raises each net size by at most one. For $r\ge1$ put $N=3^r$ and let $H_r=\ln N_{\rm net}(C_0,3^{-4N})$ be the natural log of the least size of a net in $C_0$ of closed radius $3^{-4N}$. (Here $H_r$ is unrelated to the coefficient bound $H$.) Choose nondecreasing integers $K_r\ge1$, $K_r\to\infty$, with

$$
K_r\le r/4\ \text{ eventually},\qquad \frac{K_r(H_r+\ln N+1)}{N}\longrightarrow0. \tag{S}
$$

The [Phase 80 envelope](../../phase80/Selector/README.md#a1-nets-the-law-and-all-prefix-counts) $K_r=\max(3,\lfloor\inf_{s\ge r}\min(s/4,\sqrt{3^s/(H_s+s+1)})\rfloor)$ satisfies (S). Put $w_r=\max(1,\lfloor K_r/3\rfloor)$, nondecreasing and tending to infinity.

**Shells, blocks and the B law.** Shell $r\ge1$ consists of the $N$ odd integers $m=N+2k$, $0\le k<N$, of $[N,3N)$. It splits in order into $q_r=\lfloor N/w_r\rfloor$ full blocks $\beta_{r,j}=\{N+2k:jw_r\le k<(j+1)w_r\}$ followed by a remainder of $s_r=N-q_rw_r<w_r$ slots. Shell $0$ is $\{1\}$. On the product space $\Omega=\prod_{r,j}\mathrm{Bij}(\{0,\dots,w_r-1\},\beta_{r,j})$ with the uniform product measure, label each $m\in\beta_{r,j}$ by $\lambda(m)=\pi_{r,j}^{-1}(m)$. Give the remainder slot $N+2(q_rw_r+k)$ the label $k$, and put $\lambda(1)=0$. Then $D_i=\lambda^{-1}(i)$. The label of an index is fixed once and for all, for every observation, radix and pattern.

**Patterns.** $c:\mathbb N\to\mathbb Z$ is bounded and nonconstant. For an integer $H\ge1$ and labels $u\ne v$ the **stratum** is $P(H,u,v)=\{c:\sup\lvert c_i\rvert\le H,\ c_u\ne c_v\}$. Every bounded nonconstant $c$ lies in some stratum, for example with $H=\sup\lvert c_i\rvert$ and the lexicographically least disagreeing pair. There are countably many strata.

**Quantifier order.** First $C$, then the schedule (S) and the law, then one outcome $\omega$ in a probability-one event $\Omega^*$ that does not depend on any pattern. Only then are chosen the pattern $c$ (possibly depending on $\omega$, possibly noncomputable), the background $y\in C_0$, the base $b$ and the frequency $h$. There is no intersection over uncountably many patterns. $\Omega^*$ is a countable intersection over $(b,h,H,u,v,\varepsilon)$, with $\varepsilon$ positive rational.

## 2. B1: partition structure and the common count

**Theorem 2.1** (*Paper proof*; deterministic, for every $\omega\in\Omega$).

1. $(D_i)$ is a partition of $\mathcal O$.
2. For every $i$ and every shell $t$ with $w_t>i$, $D_i$ meets each of the $q_t$ full blocks of shell $t$ exactly once. Here $q_t\ge1$ exactly when $w_t\le3^t$. This holds **eventually**, but (S) allows $w_t>3^t$ on early shells, and then $q_t=0$ and the whole shell is a remainder (checker §H.1: $K_t=\max(12,\lfloor t/4\rfloor)$ gives $w_1=4>3$). Label $i$ occurs in shell $t\ge1$ if and only if $i<\min(w_t,3^t)$, and $\min(w_t,3^t)$ is nondecreasing and tends to infinity. In particular every $D_i$ is infinite.
3. For every real $X$ with $3^r\le X<3^{r+1}$, $r\ge1$, and $t_0=\lfloor r/2\rfloor$,
$$
\sup_i d_{D_i}(X)\ \le\ 1+\sum_{t=1}^{r}(q_t+1)\ \le\ 1+r+\frac{3^{t_0+1}-3}{2}+\frac{3^{r+1}-3^{t_0+1}}{2w_{t_0+1}}\ \le\ \frac32\sqrt X+\frac{3X}{2w_{t_0+1}}+r+1 .
$$
For $1\le X<3$, $\sup_id_{D_i}(X)\le1$. Since $w_{t_0+1}\ge w_{t_0}$, this contains the packet's form $\sqrt X+X/w_{\lfloor r/2\rfloor}+r$ up to constants. Hence $\sup_id_{D_i}(X)/X\to0$.
4. *Lower count.* If $t_i=\min\{t:w_t>i\}$ and $X\ge3^r$, then $d_{D_i}(X)\ge\sum_{t_i\le t\le r-1}q_t$.
5. *Births.* $\min D_0=1$. For $i\ge1$ put $t_i^*=\min\{t\ge1:\min(w_t,3^t)>i\}$. Then $\min D_i$ lies in shell $t_i^*$: in its first full block if $q_{t_i^*}\ge1$, and at $3^{t_i^*}+2i$ if $q_{t_i^*}=0$. If $w_t\le3^t$ for every $t$, then $t_i^*=t_i$ and the birth lies in the first full block of shell $t_i$. The number $\beta(X)$ of classes meeting $[1,X]$ is at most $w_r$ for $3^r\le X<3^{r+1}$.

*Proof.* (1) Every odd integer lies in exactly one shell and receives exactly one label: a block slot from the bijection, a remainder slot from its position, and $1$ by convention. (2) $\pi_{r,j}$ is a bijection from $\{0,\dots,w_r-1\}$, so label $i<w_t$ occurs exactly once in each full block. If $q_t\ge1$, the remainder carries the labels $0,\dots,s_t-1$ with $s_t<w_t$. If $q_t=0$, the shell is the remainder, with labels $0,\dots,3^t-1$ and $3^t<w_t$. Either way the labels of shell $t$ are exactly those $<\min(w_t,3^t)$. Eventually $w_t\le K_t\le t/4<3^t$, so $q_t\ge1$, and $w_t\to\infty$, so $w_t>i$ for all large $t$. (3) A full block contains each label at most once, and a remainder carries the distinct labels $0,\dots,s_t-1$. So shell $t$ contributes at most $q_t+1$ elements of any one class, and index $1$ adds one. Shells above $r$ lie beyond $X$, and shell $r$ is counted in full. For $t\le t_0$ use $q_t\le3^t$, so $\sum_{t\le t_0}q_t\le(3^{t_0+1}-3)/2$. For $t>t_0$ use $w_t\ge w_{t_0+1}$ (monotonicity) and $\sum\lfloor a_t/w\rfloor\le\lfloor\sum a_t/w\rfloor$. Finally $3^{t_0}\le3^{r/2}\le\sqrt X$ and $3^{r+1}\le3X$. Density zero follows from $w\to\infty$. (4) Complete shells below $3^r$ lie in $[1,X]$, and by (2) each full block of such a shell with $w_t>i$ contributes one element. (5) By (2), labels in shells $t\le r$ are $<\min(w_t,3^t)\le w_r$, which bounds $\beta(X)$, and label $i\ge1$ first occurs in shell $t_i^*$. If $q_{t_i^*}\ge1$, every label $<w_t$ occurs in the first full block, which precedes the remainder. If $q_{t_i^*}=0$, label $i$ sits at remainder position $i$, that is, at $3^{t_i^*}+2i$. $\square$

The natural-number middle bound is the Lean target `shell_sum_le` ([§8.2](#82-lean-4-candidate-signatures-for-wave-3)). Checker §C builds the law on the real shells $3\le m<3^9$, with three artificial width schedules and three permutation rules. At every odd cutoff it verifies the partition, the block contents, the births, the remainder labels and the count bound. §E.6 checks the natural-number inequality for seven width sequences with $r\le80$. §H.1 runs the oversized initial width $w_1=4>3$ ($q_1=0$) under three permutation rules. It checks the exact birth rule of (5), the upper and lower counts of (3) and (4) and $\beta(X)\le w_r$ at every odd cutoff below $3^6$. It also checks that the unqualified Wave 1 birth clause fails: label 1 is born in a remainder, and label 3 is absent from shell $t_3=1$.

### 2.1 Comparison of births with LS-21, LS-18 and Phase 76 Prop. 12

Say that a birth $m$ serves the cut $n$ for block length $k$ as in [Phase 78 (4.1)](../../phase78/Partitions/README.md#42-the-theorem). Each birth serves at most one lattice cut $kj$, and a birth serving $kj$ is at most $kj+k$. So $\#(U_k\cap[1,J])\le\beta(k(J+1))=O(\log J)$. Then $U_k$ has density zero and the hypothesis $(\mathrm H_{k,r})$ of [LS-21](../../../docs/results.md#ls-21) fails for every $k\ge3$ and $r\ge1$, because the left side of $(\mathrm H_{k,r})$ is $0$. The bounded-gap hypothesis of [LS-18](../../phase76/Results.md#72-bounded-gaps-between-births) requires an infinite chain of births with gaps at most $\Delta$. Births in shells $\le t$ lie below $3^t+2w_t$, and later births lie at or above $3^{t+1}$. So every infinite chain has unbounded gaps. [Phase 76 Prop. 12](../../phase76/Results.md#73-the-one-repair-partition-cannot-keep-all-unions-normal) needs births in every window of $G$ consecutive integers of a proportional interval, which $O(\log X)$ births cannot supply. None of the known obstructions applies (checker §E.3).

The low birth count is what makes the union bound of §5 affordable: only $w_r$ labels are active in shell $r$. Compare a hypothetical union bound in shell $r$ that charges **all** labels born before $3N$. [Phase 78 Lemma 3.1](../../phase78/Partitions/README.md#3-births-in-a-thin-partition) shows that a thin partition has at least $\lceil\lfloor X\rfloor/2\rceil/\max(1,L(X))$ classes meeting $[1,X]$. At $X=3N-1$ this gives at least $(3N-1)/(2L(3N))$ such labels. ($\beta(3N)$ would also count the next shell's first slot $3N$.) An actual truncation stops at the last cut instead, which for fixed $b$ is $3N-O_b(r+K+1)$ by the floor formula of §4. In either case the binary restrictions charge at least $(3\ln2/2-o(1))N/L(3N)$ in the exponent of (5.2), and fixing one disagreeing pair changes this by a constant only. Since $\varepsilon\le1$ and $1536\ln2>1064$, (5.2) could then be summable only if eventually $K_r<L(3N)/1064$. This is a limitation of that charge only, as in [Phase 78 §8](../../phase78/Partitions/README.md#8-charging-the-patterns). The B law itself, in which every class meets every full block, is never thin (§2.4). [Phase 78 B6](../../phase78/Partitions/README.md#8-charging-the-patterns) is the per-restriction form of the same obstruction.

### 2.2 The rapid-decay set $C_\gamma$

For the set $C_\gamma$ of [LS-23](../../../docs/results.md#ls-23), [Phase 80 Prop. 3.1](../../phase80/Costs/README.md#32-the-rapid-decay-set-c_gamma) gives $H_r(C_\gamma)\le\lceil2\sqrt N\rceil\ln2$, hence $H_r(C_0)\le(\lceil2\sqrt N\rceil+1)\ln2$. With $K_r=\max(3,\lfloor r/4\rfloor)$, (S) holds ([Phase 80 Prop. 3.2](../../phase80/Costs/README.md#32-the-rapid-decay-set-c_gamma), plus one point), and $w_r\sim r/12$. Theorem 2.1 gives, **for every outcome** and every fixed $i$,
$$
d_{D_i}(X)=\Theta(X/\ln X).
$$
The upper bound holds uniformly in $i$. On $3^{40}\le X<3^{401}$, checker §E.1 certifies $\sup_id_{D_i}(X)\le74.157\,X/\ln X$ by the split form and $\le25.818\,X/\ln X$ by the direct shell sum, and $d_{D_0}(X)\ge2.221\,X/\ln X$. The three envelopes tend to $36\ln3$, $18\ln3$ and $2\ln3$. For example, $\sum_{t\le r}q_t\sim18\cdot3^r/r$, by reversing the geometric sum and discarding $t\le r/2$. These are limits of the certified envelopes, not sharp constants for the counts. This is the packet's target $O(X/\log X)$ **for the counts**. It removes the extra $\ln\ln X$ factor of the independent-bit route ([Phase 80 Cor. 3.5(a)](../../phase80/Costs/README.md#35-corollaries-via-package-a), $\Theta(X\ln\ln X/\ln X)$). LS-23's necessary count $\log_3(\log_2X/4)-O(1)$ concerns one selector and is far smaller. Wave 1 left the normality statements for this schedule conditional on $(\mathrm H_A)$. With §4.1 they hold as paper proofs.

### 2.3 The grouped residual image $\Psi$

Let $\Psi$ be the **fixed** LS-22 image, fixed before the law. A set rebuilt after the selection is outside this theorem's quantifiers. The non-enclosure assertion of [Phase 80 Prop. 5.4(c)](../../phase80/Costs/README.md#54-the-circular-dependence-of-the-residual-image) (no dimension-zero set encloses such rebuilt images) is proved there only for the earlier projected law with full finite-cylinder support. It is not established for the block permutations of the B law, and nothing here uses it. By [Phase 80 §3.3](../../phase80/Costs/README.md#33-the-actual-ls-22-grouped-image-psi), $(2\ln2-o(1))N/L(4N)\le H_r(\Psi)\le(2\ln2+o(1))N/(L(4N)-1)$. Let $g\ge1$ be nondecreasing with $g\to\infty$ and $t/g(t)$ nondecreasing and tending to infinity, and take $K_r=\max(3,\lfloor L(4\cdot3^r)/g(L(4\cdot3^r))\rfloor)$. This is nondecreasing, tends to infinity, is eventually at most $r/4$, and gives $K_r(H_r+\ln N+1)/N=O(1/g(L))\to0$. If $T_{j-2}\ge4$ and $X>T_{j-1}$ then $\sqrt X>2^{T_{j-2}/2}\ge T_{j-2}$, so $L(3^{r/2})\ge L(3^r)-1$. Also $L(4\cdot3^{t_0+1})\ge L(X)-2$ and $L(4\cdot3^{r-1})\le L(X)+1$. So Theorem 2.1(3), (4) give, for every outcome and fixed $i$,
$$
d_{D_i}(X)=\Theta\bigl(X\,g(L(X))/L(X)\bigr),
$$
with the upper bound uniform in $i$. This is the cost actually justified. It is $\omega(X/L(X))$, and it does **not** prove $o(X/L(X))$. Jumps of $L$ shift the width by at most two tower levels, and $g(L-2)\le g(L)$ and $(L+1)/g(L+1)\le(L+1)/g(L)$ absorb them.

### 2.4 Method floors

(S) and $K_r\le r/4$ force $w_r\le r/12+1$. Then Theorem 2.1(4) gives $d_{D_0}(X)\ge q_{r-1}\ge3^{r-1}/w_{r-1}-1$, which is at least of order $X/\ln X$ **for every background**. When $H_r\gg N/L(4N)$, as for $\Psi$ and for every thin-layout image ([Phase 80 Prop. 5.6](../../phase80/Costs/README.md#56-an-entropy-floor-for-every-thin-layout)), (S) forces $K_r=o(L)$, and so $d_{D_0}(X)=\omega(X/L(X))$. These are limitations of the B law with this union bound, not lower bounds for partitions.

## 3. B4(a): the finite sampling lemma

Fix $w\ge2$, $H\ge1$ and coefficients $c_0,\dots,c_{w-1}\in[-H,H]\cap\mathbb Z$, not all equal. Let $\zeta_j=e(\varphi_j)$ be unit complex numbers attached to the $w$ slots of a block, and let $\pi$ be a uniform bijection from labels to slots. Put $\Phi=e\bigl(\sum_\ell c_\ell\varphi_{\pi(\ell)}\bigr)$.

**Choices, independent of $\pi$.** Let $a$ be a most frequent value, with ties broken by the smallest value, and let $f$ be its multiplicity. (The packet breaks ties by the least realizing label instead. Both rules are deterministic, independent of $\pi$ and of slot order, and either serves. They need not pick the same $d$.) Since $2H+1$ values are available, $f\ge w/(2H+1)$, and $f\le w-1$ because $c$ is nonconstant. Let $\ell^*$ be the smallest label with $c_{\ell^*}\ne a$ and put $d=c_{\ell^*}-a$, so $1\le\lvert d\rvert\le2H$. Let $T=\{\ell:c_\ell=a\}\cup\{\ell^*\}$, $s=\lvert T\rvert=f+1$, and expose $G=(\pi(\ell))_{\ell\notin T}$. Let $S=S_G$ be the set of slots not in the image of $G$.

**Lemma 3.1** (*Paper proof*; checker §B). (i) $S_G$ is a uniform $s$-subset of the block. (ii) Conditional on $G$, $\pi|_T$ is a uniform bijection $T\to S_G$, so $\pi(\ell^*)$ is uniform on $S_G$. (iii)
$$
\mathbb E[\Phi\mid G]=\Xi_G\cdot\frac1s\sum_{j\in S_G}\zeta_j^{\,d},\qquad \Xi_G=e\Bigl(\sum_{\ell\notin T}c_\ell\varphi_{\pi(\ell)}+a\sum_{j\in S_G}\varphi_j\Bigr),\quad\lvert\Xi_G\rvert=1 .
$$

*Proof.* For a fixed injection $g$ of $T^c$ into the slots, the bijections extending $g$ correspond to the $s!$ bijections $T\to S_g$. This number does not depend on $g$, which proves (ii). Each $s$-subset is $S_g$ for exactly $(w-s)!$ injections $g$, which proves (i). For (iii), the labels of $T\setminus\{\ell^*\}$ carry the coefficient $a$ and fill $S_G\setminus\{\pi(\ell^*)\}$. So $\sum_{\ell\in T}c_\ell\varphi_{\pi(\ell)}=a\sum_{j\in S_G}\varphi_j+d\varphi_{\pi(\ell^*)}$, and averaging over the uniform position of $\pi(\ell^*)$ gives (iii). $\square$

**Lemma 3.2** (*Paper proof*; sampling without replacement). Let $S$ be a uniform $s$-subset of $\{0,\dots,w-1\}$, $1\le s\le w$, $w\ge2$, and $z_j\in\mathbb C$. Then
$$
\mathbb E\Bigl\lvert\sum_{j\in S}z_j\Bigr\rvert^2=\frac sw\sum_j\lvert z_j\rvert^2+\frac{s(s-1)}{w(w-1)}\Bigl(\Bigl\lvert\sum_jz_j\Bigr\rvert^2-\sum_j\lvert z_j\rvert^2\Bigr).
$$
If every $\lvert z_j\rvert=1$ and $\mu=w^{-1}\sum_jz_j$, then
$$
\mathbb E\Bigl\lvert\frac1s\sum_{j\in S}z_j\Bigr\rvert^2=\lvert\mu\rvert^2+\frac{w-s}{s(w-1)}\bigl(1-\lvert\mu\rvert^2\bigr).
$$

*Proof.* Expand $\lvert\sum_{j\in S}z_j\rvert^2=\sum_{j,k\in S}z_j\bar z_k$. A given $j$ lies in $\binom{w-1}{s-1}$ of the $\binom ws$ subsets, so $\Pr(j\in S)=s/w$. A given ordered pair $j\ne k$ lies in $\binom{w-2}{s-2}$ of them, so $\Pr(j,k\in S)=s(s-1)/(w(w-1))$. The ordered distinct pairs sum to $\lvert\sum z\rvert^2-\sum\lvert z\rvert^2$. For unit vectors this gives $s+s(s-1)(w^2\lvert\mu\rvert^2-w)/(w(w-1))$. Dividing by $s^2$ gives $[(s-1)w\lvert\mu\rvert^2+w-s]/(s(w-1))$, which equals the right side. $\square$

Checker §A.1 verifies the two counts by enumeration for every $1\le s\le w\le9$. §A.2 verifies the normalized identity as a polynomial identity in $\lvert\mu\rvert^2$ for every $2\le w\le60$, $1\le s\le w$. §A.3 tests 121 (prefix length $w$, subset size $s$) cases cut from five exact Gaussian-rational unit vectors: generic, repeated, negative, $\mu=0$ and $\lvert\mu\rvert=1$. These are 121 cases, not 121 different vectors. These include $s=w$, where the identity gives exactly $\lvert\mu\rvert^2$. The wrong normalization $(w-s)/(sw)$ is rejected.

**Proposition 3.3** (*Paper proof*; the conditional modulus). With $\mu_d=w^{-1}\sum_j\zeta_j^{\,d}$,
$$
\lvert\mathbb E\Phi\rvert\ \le\ \Bigl(\lvert\mu_d\rvert^2+\frac{w-s}{s(w-1)}\bigl(1-\lvert\mu_d\rvert^2\bigr)\Bigr)^{1/2}\ \le\ \lvert\mu_d\rvert+\sqrt{\frac{2H+1}w}\ \le\ \max_{1\le\lvert d'\rvert\le2H}\lvert\mu_{d'}\rvert+\sqrt{\frac{2H+1}w}.
$$

*Proof.* **Average back over the exposure first**: $\lvert\mathbb E\Phi\rvert=\lvert\mathbb E\,\mathbb E[\Phi\mid G]\rvert\le\mathbb E\lvert\mathbb E[\Phi\mid G]\rvert=\mathbb E\lvert s^{-1}\sum_{j\in S_G}\zeta_j^{\,d}\rvert$ by Lemma 3.1. Cauchy–Schwarz and Lemma 3.2, using the uniformity of $S_G$, give the first bound. Then $(w-s)/(w-1)\le1$ and $1-\lvert\mu\rvert^2\le1$, so the second moment is at most $\lvert\mu_d\rvert^2+1/s$. Since $s=f+1>w/(2H+1)$ we get $1/s<(2H+1)/w$, and $\sqrt{x+y}\le\sqrt x+\sqrt y$. The last step dominates the pattern-dependent $d$ by the finite maximum. $\square$

The order of these operations cannot be reversed. No deterministic bound holds for an arbitrary remaining set (checker §B.3). For the slot phases $(1,1,1,-1,-1,-1)$ and the pattern $(0,0,1,1,-1,-1)$ we get $\mu_d=0$, but the worst exposure has $\lvert\mathbb E[\Phi\mid G]\rvert=1>\sqrt{1/2}$. The averaged second moment there is $1/5$. Checker §B.1 verifies every step exactly on whole permutation spaces in 5350 cases: all nonconstant $c\in[-1,1]^w$ and $[-2,2]^w$ with $w\le5$, plus 14 special cases. The special cases are a lone exceptional label with $s=w$, where $\lvert\mathbb E\Phi\rvert=\lvert\mu_d\rvert$ exactly, tied modes, repeated and negative values, and $w=6,7$. In each case it checks the uniformity of $S_G$, the identity $\lvert\mathbb E[\Phi\mid G]\rvert=\lvert s^{-1}\sum_{S_G}\zeta^d\rvert$, the averaged second moment, $\lvert\mathbb E\Phi\rvert^2\le$ it, and $\le\lvert\mu_d\rvert^2+(2H+1)/w$. Phases are units $i^a((3+4i)/5)^b$, so the arithmetic is exact.

## 4. The imported hypothesis H_A

Fix $b\ge2$ and put $\alpha=\log_3b\ (\ge\log_32>1/2)$. In shell $r$ (with $N,K=K_r,w=w_r$) the **observations** are $\mathcal N_r(b)=\{n\in\mathbb N:N\le\alpha n<3N\}$, at most $2N/\alpha+1\le4N+1$ of them. For $n\in\mathcal N_r(b)$, with $x=\alpha n$:
$$
B_n=2\Bigl\lfloor\frac{x-r}2\Bigr\rfloor,\qquad l_n=B_n-2K,\qquad u_n=B_n+K,\qquad W_n=\{B_n-(2i+1):0\le i<K\}.
$$
$W_n$ is the set of odd integers in $(l_n,B_n]$, as in [`Phase80SelectorWindow.card_retained_windowBase`](../../../NormalityChecker/Phase80SelectorWindow.lean). Call $n$ **retained**, $n\in\mathcal R_r(b)$, if $B_n-2K+1\ge N$, that is, if the window lies in shell $r$. For retained $n$ let $J_n$ be the full block of shell $r$ contained in $W_n$ **with the least first index**, and for an integer $k\ne0$ put
$$
M_n^{(k)}=\frac1{w}\sum_{m\in J_n}e\Bigl(\frac{2k\,b^n}{m3^m}\Bigr),\qquad\text{so the packet's }M_n(d)\text{ at frequency }h\text{ is }M_n^{(hd)} .
$$

**Lemma 4.1** (*Paper proof*; checker §D). Assume $r\ge2w-3$, $K<r$ and $K\ge3w$ (all eventual under (S)).
1. *Room.* $K$ consecutive odd slots of the full-block region contain at least $\lfloor K/w\rfloor-1\ge2$ aligned full blocks for every alignment when $K\ge3$ (§D.2: all alignments, $K\le300$). So $J_n$ exists for every retained $n$ whose window avoids the remainder.
2. *No remainder.* $B_n-1\le x-r-1<3N-r-1$, while the remainder starts at $N+2q_rw\ge3N-2w+2$. So $W_n$ never meets a remainder once $r\ge2w-3$.
3. *Exclusions.* Since $B_n$ is nondecreasing in $n$ and $B_n>x-r-2$, the non-retained observations form an initial segment of at most $(r+2K+1)/\alpha+1=O_b(r+K+1)$ observations. Summed over shells $t\le r$ this is $O_b(r^2)=o(N)$. Each is charged $1$, on every prefix, complete or not.
4. *Cuts.* For retained $n$: $l_n<\min J_n$ and $\max J_n\le B_n-1<u_n$, also $u_n<3N$, because $K<r$, and $u_n+1\ge N/2$.
5. *Nesting.* $8\alpha\ge8\log_32>5$ (as $2^8>3^5$), so $B_{n+8K}-B_n>8K\alpha-2\ge3K$ and $u_n\le l_{n+8K}$.

Checker §D.1 certifies items 2–4 at 33,295 retained sample visits (the sample ranges can overlap) for $r\in\{24,28,32,40,48\}$, $K=\lfloor r/4\rfloor$, $w=\max(1,\lfloor K/3\rfloor)$ by floor division (at $r=28$, $K=7$ and $w=2$), and $b\in\{2,3,5,9,10,16\}$. It checks the nesting of item 5 at the 31,231 of these visits whose $n+8K$ still lies in the shell. The floors $\lfloor(\alpha n-r)/2\rfloor$ are certified by 80-digit brackets of $\log_3b$, or exactly for $b=3,9$. The exclusion counts are computed exactly by bisection and agree with item 3; for example $r=48$, $b=2$ excludes 113 starts.

**Hypothesis $(\mathrm H_A)$** (*the premise Wave 1 imported from Package A; proved by A §3, see §4.1*). For the schedule (S) and the deterministic rule $n\mapsto J_n$ above: for every integer $b\ge2$ and every integer $k\ne0$,
$$
\lim_{r\to\infty}\frac1N\sum_{n\in\mathcal R_r(b)}\bigl\lvert M_n^{(k)}\bigr\rvert=0 .\tag{$\mathrm H_A$}
$$

*Remarks on the interface.* (a) $(\mathrm H_A)$ is deterministic. No law enters $M_n^{(k)}$. (b) B uses $(\mathrm H_A)$ only through $\sum_n\max_{1\le\lvert d\rvert\le2H}\lvert M_n^{(hd)}\rvert\le\sum_{1\le\lvert d\rvert\le2H}\sum_n\lvert M_n^{(hd)}\rvert$. This involves finitely many $k$ for fixed $(b,h,H)$, so no uniformity in $k$ is needed. (c) *Other block rules.* The reduction of §5 holds verbatim for any deterministic rule choosing a full block of shell $r$ inside $(l_n,u_n]$ with first index $>l_n$, but only with $(\mathrm H_A)$ replaced by the cancellation estimate **for that rule**. Only rules that choose a full block inside $W_n$ inherit the estimate automatically from A §3 (§4.1). A block that reaches beyond $W_n$ toward $u_n$ can defeat cancellation. Take $b=3$, $C=\{0\}$ and $K=3\max(1,\lfloor r/12\rfloor)=3w$. Whenever a full block starts at an odd $B_n+\delta$ with $w/2\le\delta\le w$, select it; it ends by $B_n+3w-2<u_n$. Otherwise use the rule above. Away from the shell ends $B_n$ advances by 2 every two starts, so the offset of the next aligned block start above $B_n$ cycles through $1,3,\dots,2w-1$ with equal multiplicity, and a positive proportion of starts take the wider block. There every slot $m$ has $3^{n-m}/m\le9\cdot3^{-w/2}$, so $\lvert M_n^{(k)}\rvert\to1$ uniformly for each fixed $k$, and $N^{-1}\sum_n\lvert M_n^{(k)}\rvert$ stays bounded below. This rule is never used here. (d) A's own law is the B coupling (one uniform slot per full block). The $J_n$ factor of its conditional mean is exactly $M_n^{(-h)}$, so A needs the same family of estimates. (e) The packet's proposed route covers moving intervals uniformly by endpoint rounding to $O(J^2)$ fixed intervals, using the second-moment bound $\ll NK^{3/2}$ for subintervals and taking $r\to\infty$ before $J$. That route gives exactly $(\mathrm H_A)$, and A §3 carries it out (§4.1). Wave 1 did not prove $(\mathrm H_A)$. (f) *Fallback, no longer needed after §4.1.* If $(\mathrm H_A)$ were available only for $b=3$, every conclusion below would hold in base $3$. With the weights $\mathbf 1_{t\mid n}$ inserted throughout (absolute bounds only decrease and the martingale bound is unchanged), normalizing by the number of multiples of $t$ and intersecting over $t$, it would also hold in every base $3^t$.

### 4.1 Discharge of H_A by Package A §3

*Paper proof, combining [Package A §3](../Selector/README.md#3-common-moving-block-lemma) with this note. The comparison was checked in the [Wave 2 review](../../../reviews/phase81/B-review.md#2-combined-ab-interface).* Package A uses the same $N=3^r$, odd slots $N+2j$ of $[N,3N)$, blocks at multiples of $w=\max(1,\lfloor K/3\rfloor)$ in slot coordinates, observations $N\le x=\alpha n<3N$, even $B_n$, $l_n=B_n-2K$ and $u_n=B_n+K$. It uses the same eventual schedule $3\le K\le r/4$, $K\to\infty$. B needs (S) only for its own concentration step. A §5's (S′) and $K=o(r)$ are not used, and A §5's improved cost is not transferred. For every integer $b\ge2$, nonzero $h$ and finite $F\subset\mathbb Z\setminus\{0\}$, A §3 proves

$$
\sum_{N\le\alpha n<3N}\max_{d\in F}\lvert M_n(d)\rvert=o(N),\qquad M_n(d)=\frac1w\sum_{m\in J_n}e\Bigl(\frac{2hd\,b^n}{m3^m}\Bigr),
$$

with each start dropped by A charged $1$. The block $J_n$ may be any deterministic choice of a complete block among the retained odds of $(l_n,B_n]$, which form $W_n$, separately at each start and for each $d$. B's least-first-index block is such a choice, and with $h=k$, $d=1$ we get $M_n(1)=M_n^{(k)}$. The bound is an absolute value before summation, for a fixed finite frequency list, so no growing-frequency estimate is used.

*Retained sets.* Put $E=3N-2s_r$. A keeps $n$ with $l_n\ge N$ and $u_n<E$, while B keeps $l_n+1\ge N$. Eventually $u_n<3N-r+K\le E$, because $2s_r<2w\le2K/3$ and $r\ge4K$. So a start kept by B and dropped by A has $l_n=N-1$, by parity, that is $x-r\in[N-1+2K,N+1+2K)$. This interval of length 2 in $x=\alpha n$ contains at most $\lceil2/\alpha\rceil\le4$ starts per shell, each charged $1$. Even without this refinement A bounds all its drops by $O_b(r+K+w+1)=o(N)$. On a B-retained start the first slot coordinate is $(l_n+1-N)/2$. Rounding it up to a multiple of $w$ skips at most $w-1$ slots and leaves at least two full blocks when $K\ge3w$. The last window slot $B_n-1<3N-r-1$ lies below the remainder (Lemma 4.1). Hence, for every $b\ge2$ and every integer $k\ne0$,

$$
\sum_{n\in\mathcal R_r(b)}\bigl\lvert M_n^{(k)}\bigr\rvert\ \le\ \sum_{n\in\mathcal R^A_r(b)}\lvert M_n(1)\rvert+\#\bigl(\mathcal N_r(b)\setminus\mathcal R^A_r(b)\bigr)=o(N),
$$

where $\mathcal R^A_r(b)$ is A's retained set. This is $(\mathrm H_A)$, unconditionally, in every integer base. By remark (b), $\Lambda_b(h,H)=0$ for all $b,h,H$. Every statement below that Wave 1 labelled *Conditional on $(\mathrm H_A)$* is therefore a paper proof of the combined A/B argument. It is exactly as strong as A §3, which has had cross-model review only. No change to the law, the schedule or the asymptotic conclusion is needed.

## 5. B4(b): the reduction theorem

**Start of the argument.** Fix $(b,h,H,u,v,\varepsilon)$. Let $r_0=r_0(u,v)$ be the least shell such that every $r\ge r_0$ has $K_r\ge3$, $K_r\le r/4$ and $w_r>\max(u,v)$. These conditions hold eventually under (S). They imply the hypotheses $r\ge2w-3$, $K<r$ and $K\ge3w$ of Lemma 4.1. Everything below concerns shells $r\ge r_0$. For $r<r_0$ put $E_r=\varnothing$, and Theorem 5.1 charges the observations of those finitely many shells $1$ each. B-retention alone does not give $u_n<3N$ on an early shell with a width jump. Take $C=\{0\}$, $K_t=6$ for $t\le3$ and $K_t=\max(9,\lfloor t/4\rfloor)$ afterwards. In shell 3 the base-3 starts $n=79,80$ are retained, with $B_n=76$, $l_n=64$ and $u_n=82\ge81=3N$. The pair $(0,1)$ is active, since $w_3=2$, and slot $81$, which opens shell 4 with $w_4=3$, carries label $2=w_3$ in two of the six permutations of its block (checker §H.2). Here $r_0=36$.

For a stratum $(H,u,v)$, a restriction $\bar c\in[-H,H]^{w_r}$ with $\bar c_u\ne\bar c_v$, a point $y\in C_0$ and $n\in\mathcal R_r(b)$, put
$$
Z_n=e\Bigl(hb^n\Bigl(y+\sum_{m\in\mathcal O}c_{\lambda(m)}a_m\Bigr)\Bigr),\qquad Z_n^{\rm tr}=e\Bigl(hb^n\Bigl(y+\sum_{m\le u_n}\bar c_{\lambda(m)}a_m\Bigr)\Bigr).
$$

**Active labels.** For $r\ge r_0$, Lemma 4.1(4) gives $u_n<3N$, so every $m\le u_n$ lies in a shell $t\le r$. By Theorem 2.1(2) its label is $<\min(w_t,3^t)\le w_r$, and it is $0$ for $m=1$. So $Z_n^{\rm tr}$ depends on $c$ only through $\bar c=c|_{[0,w_r)}$. Since $w_r>\max(u,v)$, there are at most $(2H+1)^{w_r}$ such restrictions (exactly $(2H+1)^{w_r}-(2H+1)^{w_r-1}$; checker §E.5). Each full block of shell $r$ carries $u$ and $v$, so the coefficients on $J_n$ are not all equal. Checker §E.4 lists entry shells under the $C_\gamma$ schedule: $(0,1)$ enters at $r=24$, $(0,10)$ at $r=132$.

**Truncation.** $\sum_{m>u}a_m\le3^{-u}/(u+1)$, $b^n=3^x$ and $x-u_n=r+\theta_n-K\le r+2-K$ give $b^n\sum_{m>u_n}\lvert c_{\lambda(m)}\rvert a_m\le18H3^{-K}$. So $\lvert Z_n-Z_n^{\rm tr}\rvert\le36\pi\lvert h\rvert H3^{-K}$, uniformly in $y$, $c\in P(H,u,v)$ and $\omega$.

**Filtration.** $\mathcal F_t=\sigma(\pi_{r',j}:\min\beta_{r',j}\le t)$. A block straddling a cut is wholly revealed as soon as its first index is $\le t$. $Z_n^{\rm tr}$ is $\mathcal F_{u_n}$-measurable. $J_n$ has first index $>l_n$, so $\pi_{J_n}$ is independent of $\mathcal F_{l_n}$. The blocks with first index in $(l_n,u_n]$ are mutually independent and independent of $\mathcal F_{l_n}$. By Fubini the version
$$
A_n=e(hb^ny)\,e\Bigl(hb^n\!\!\sum_{\substack{m\le u_n\\ m\ \text{deterministic or in a block with first index}\le l_n}}\!\!\bar c_{\lambda(m)}a_m\Bigr)\prod_{\beta:\ \min\beta\in(l_n,u_n]}\mathbb E_{\pi_\beta}\bigl[\Phi_\beta\bigr]
$$
is $\mathcal F_{l_n}$-measurable and equals $\mathbb E[Z_n^{\rm tr}\mid\mathcal F_{l_n}]$. Here $\Phi_\beta$ is the product over the slots of $\beta$ up to $u_n$. Every factor has modulus $\le1$, and the factor of $J_n$ is exactly the $\mathbb E\Phi$ of §3 with $\varphi_m=hb^na_m$. So Proposition 3.3 gives, **at every $\omega$**,
$$
\lvert A_n\rvert\le\max_{1\le\lvert d\rvert\le2H}\bigl\lvert M_n^{(hd)}\bigr\rvert+\sqrt{(2H+1)/w_r}. \tag{5.1}
$$
Earlier history reveals nothing about $\pi_{J_n}$. The pattern-dependent $d$ is dominated by the maximum.

**Martingale.** Put $V_n=Z_n^{\rm tr}-A_n$, with $\lvert V_n\rvert\le2$. Along each residue class modulo $8K$ of retained $n$, the nesting $u_n\le l_{n+8K}$ and the tower property make the partial sums a martingale with respect to $\mathcal F_{u_n}$. The initial field is $\mathcal F_{l_{n_1}}$, and the martingale is centered at the first step. Progressions need not be independent. Each has at most $(4N+1)/(8K)+1\le N/K$ terms. If a shell prefix $\sum_{n<t}V_n$ exceeds $\varepsilon N$ in modulus, some progression prefix exceeds $\varepsilon N/(8K)$, and then one of the four signed real components exceeds $a=\varepsilon N/(8\sqrt2K)$. Azuma–Hoeffding with increments bounded by $2$ (*External input*: [Zhao, MIT 18.226 Probabilistic Methods in Combinatorics, Fall 2022, Lectures 18–23, Thm 9.2.8, PDF p. 4](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec18-23.pdf#page=4), the one-sided real tail with denominator twice the sum of squared step bounds; locator verified in the Wave 2 review on 2026-12-20; as used in [Phase 80 A4](../../phase80/Selector/README.md#a4-centering-concentration-and-passage-to-all-points)) bounds each such event by $\exp(-a^2K/(8N))=\exp(-\varepsilon^2N/(1024K))$. A progression prefix is determined by its last element, and there are $\le4N+1$ of them. A union over these, over the four components, over a net of $C_0$ (at most $e^{H_r}$ points) and over the restrictions gives the **shell failure bound**
$$
\Pr(E_r)\ \le\ 4(4N+1)\exp\Bigl(H_r+w_r\ln(2H+1)-\frac{\varepsilon^2N}{1024K_r}\Bigr). \tag{5.2}
$$
Here, for $r\ge r_0$, $E_r=E_r(b,h,H,u,v,\varepsilon)$ is the event that some net point, some restriction and some $t$ have $\lvert\sum_{n\in\mathcal R_r(b),\,n<t}V_n\rvert>\varepsilon N$. The bound is within the packet's target $O_b(NK)\exp(\cdots)$. Under (S), $K\ln(4(4N+1))/N\to0$, $KH_r/N\to0$ and $Kw\ln(2H+1)/N\le K^2\ln(2H+1)/(3N)\to0$. So eventually $\Pr(E_r)\le\exp(-\varepsilon^2N/(2048K))\le\exp(-\varepsilon^23^r/(512r))$, which is summable. Checker §E.2 certifies the exponent comparison at $r=40,60$ for $\varepsilon=1/10$, $H\le1000$ under the $C_\gamma$ schedule. **For each fixed restriction the probability bound is computed first, and only then the union over restrictions.** A pattern chosen from the outcome is never conditioned on.

**Countable intersection.** By the first Borel–Cantelli lemma (no independence between shells is needed), for each of the countably many tuples $(b,h,H,u,v,\varepsilon)$ only finitely many $E_r$ occur almost surely. Let $\Omega^*$ be the intersection of these events over all integers $b\ge2$, $h\ne0$, $H\ge1$, labels $u\ne v$ and rationals $\varepsilon>0$. Then $\Pr(\Omega^*)=1$.

**Theorem 5.1** (*Paper proof*; unconditional reduction). On $\Omega^*$, for every $b\ge2$, $h\ne0$ and stratum $(H,u,v)$,
$$
\limsup_{M\to\infty}\ \sup_{c\in P(H,u,v)}\ \sup_{y\in C_0}\Bigl\lvert\frac1M\sum_{n<M}e\Bigl(hb^n\Bigl(y+\sum_ic_iU(D_i)\Bigr)\Bigr)\Bigr\rvert\ \le\ \frac{3\alpha}2\,\Lambda_b(h,H),
$$
$$
\Lambda_b(h,H)=\limsup_{r\to\infty}\frac1N\sum_{n\in\mathcal R_r(b)}\max_{1\le\lvert d\rvert\le2H}\bigl\lvert M_n^{(hd)}\bigr\rvert .
$$

*Proof.* Fix $\omega\in\Omega^*$ and the parameters, and let $\varepsilon>0$ be rational. Since $\sum_i\lvert c_i\rvert U(D_i)<\infty$, $\sum_ic_iU(D_i)=\sum_mc_{\lambda(m)}a_m$. For shells $r\ge\max(r_0,r_1(\omega,\dots,\varepsilon))$, every $c\in P(H,u,v)$, every $y\in C_0$ with net point $y'$ satisfying $\lvert y-y'\rvert\le3^{-4N}$, and every $t$:
$$
\Bigl\lvert\sum_{n\in\mathcal N_r(b),\,n<t}Z_n(y)\Bigr\rvert\le\underbrace{O_b(r+K+1)}_{\text{excluded}}+\underbrace{(4N+1)36\pi\lvert h\rvert H3^{-K}}_{\text{tails}}+\underbrace{\varepsilon N+(4N+1)8\pi\lvert h\rvert3^{-N}}_{\text{martingale, net}}+\underbrace{\sum_{n\in\mathcal R_r}\lvert A_n\rvert}_{(5.1)} .
$$
The net term uses $\lvert e(hb^ny)-e(hb^ny')\rvert\le2\pi\lvert h\rvert3^{3N}3^{-4N}$ for both $Z^{\rm tr}$ and $A$. Divided by $N$, every term except $\varepsilon$ and the $(5.1)$ sum tends to $0$ uniformly. The $(5.1)$ sum is at most $\sum_n\max_d\lvert M_n^{(hd)}\rvert+(4N+1)\sqrt{(2H+1)/w_r}$. So for every $\delta>\Lambda_b(h,H)$, every late shell prefix is at most $\delta N$, uniformly in $c\in P(H,u,v)$, $y$ and $t$. For $3^R\le\alpha M<3^{R+1}$, the complete shells and the partial shell $R$ contribute at most $\delta\sum_{r\le R}3^r\le\tfrac32\delta3^R\le\tfrac32\delta\alpha M$. The observations before shell $\max(r_0,r_1)$ form an initial segment of fixed length, independent of $c$ and $y$. Its sum may depend on $c$ and $y$, but its modulus is at most that length. Divide by $M$ and let $\delta\downarrow\Lambda_b$. $\square$

**Corollary 5.2** (*Paper proof*, with $(\mathrm H_A)$ from A §3 by §4.1; B4(c). Wave 1: Conditional on $(\mathrm H_A)$). By §4.1, $\Lambda_b(h,H)=0$ for all $b,h,H$. Hence almost surely, for **every** bounded nonconstant integer pattern $c$ (chosen after the partition) and every $y\in C_0$, the number $y+\sum_ic_iU(D_i)$ is absolutely normal. For each fixed $(b,h)$ the Weyl means tend to $0$ uniformly in $y\in C_0$ and in $c\in P(H,u,v)$. Word frequencies follow uniformly in $y$, by trigonometric approximation of arc indicators as in [Phase 80 A4](../../phase80/Selector/README.md#a4-centering-concentration-and-passage-to-all-points), and pointwise by `normal_of_fourier`.

**Uniformities, exactly.** The convergence is uniform in $y\in C_0$, and in $c$ within one stratum $(H,u,v)$, for each fixed $(b,h)$, and so for finitely many $(b,h)$ and finitely many strata. No rate is claimed. Each of the following unrestricted uniformities fails at $y=0$: the supremum over the family of the moduli of the Weyl means at horizon $M$ does not tend to $0$ as $M\to\infty$.

* *All nonconstant patterns, or witnesses $(u,v)$ that are not fixed.* Prop. 7.2(1) with $H=1$ and witnesses $(0,L)$, $L\to\infty$.
* *Unbounded $H$ with $(u,v)$ fixed, or unbounded $h$.* Take $c=q\mathbf 1_{\{u\}}$, so $c_u=q\ne0=c_v$. By Dirichlet's simultaneous approximation some integer $q\ge1$ has $\lVert qb^nW_u\rVert<\delta$ for all $n<M$, and the mean at frequency $1$ has modulus $\ge1-2\pi\delta$. The same $q$ as frequency $h=q$ for the fixed pattern $\mathbf 1_{\{u\}}$ handles unbounded $h$.
* *All bases, with fixed pattern and frequency.* Put $z=hW_u$ for $c=\mathbf 1_{\{u\}}$. If $z$ is rational, every base divisible by its denominator makes $b^nz\in\mathbb Z$ for $n\ge1$. Otherwise, as $b$ runs through the integers, $(bz,b^2z,\dots,b^{M-1}z)$ is uniformly distributed modulo one. This follows from Ch. 1 Thms 3.2 and 6.2 of [Kuipers and Niederreiter, *Uniform Distribution of Sequences*, Wiley 1974](https://math.rice.edu/~michael/teaching/426_Spr14/Kuipers_Nied_UD.pdf#page=64) (*External input*), since every nonzero character gives a polynomial in $b$ with irrational leading coefficient. So some base puts every $b^nz$, $1\le n<M$, within $\delta$ of an integer. The index $n=0$ costs at most $2/M$, so the mean has modulus at least $1-2/M-2\pi\delta$.

These arguments concern the unrestricted families. A fixed finite menu of strata, bases and frequencies keeps the uniformity stated above.

**Relation to the A coupling.** In each full block the position of label $0$ is uniform and independent across blocks. So $D^A:=D_0\setminus(\{1\}\cup\{\text{first remainder slot of each shell with }s_r\ge1\})$ has exactly the A law. The deterministic difference is $\rho=\tfrac23+\sum_{r:s_r\ge1}a_{N+2q_rw_r}$, a fixed real that need not be rational. So $y-U(D_0)=(y-\rho)-U(D^A)$, and B's single-class case with $c=-\mathbf 1_{\{0\}}$ is A's theorem for the translated background $C_0-\rho$. The schedule is frozen before the translation, which preserves net sizes, so no rationality of $\rho$ and no invariance of normality under arbitrary addition is needed. The sums are not identical. Under A alone the deterministic term must be carried explicitly.

## 6. B2 and B3: binary indicators

### 6.1 B2: binary indicators at 0

For nonempty proper $S\subset\mathbb N$, $c=\mathbf 1_S\in P(1,u,v)$ with $u\in S$ and $v\notin S$. Corollary 5.2 at $y=0\in C_0$ gives **absolute normality of $U(E_S)=\sum_{i\in S}U(D_i)$** (*Paper proof* with §4.1; Wave 1: Conditional on $(\mathrm H_A)$). *Complement identity.* The positive series rearranges, so $U(E_S)+U(E_{\mathbb N\setminus S})=U(\mathcal O)=\sum_{m\text{ odd}}2/(m3^m)=2\,\mathrm{artanh}(1/3)=\ln2$. Then $U(E_{\mathbb N\setminus S})=\ln2-U(E_S)$, and since $\mathbb N\setminus S$ is again nonempty and proper, the pattern $\mathbf 1_{\mathbb N\setminus S}$ covers it directly. Normality of $U(E_S)$ is never transferred to $\ln2-U(E_S)$ through $\ln2$. Checker §C verifies the truncated identity exactly for every label subset. §F.1 certifies that the odd series and $\sum1/(k2^k)$ give overlapping brackets of width $<10^{-150}$ and $<10^{-100}$. *Excluded.* $S=\varnothing$ gives the rational $0$. $S=\mathbb N$ gives $\ln2$, the all-ones diagonal, about which nothing is claimed.

### 6.2 B3: binary unions with background

For every $y\in C$, $y+U(E_S)$ is absolutely normal, uniformly in $y\in C$ for each $(S,b,h)$, and uniformly over the $S$ with fixed $u\in S$, $v\notin S$ (*Paper proof* with §4.1; Wave 1: Conditional on $(\mathrm H_A)$). $S$ is chosen after the partition and may depend on $\omega$. The background set is fixed before the law. This order is forced ([Phase 76 Prop. 10](../../phase76/Results.md#71-the-quantifier-order-cannot-be-reversed): $y=-U(D_1)$ defeats any partition). It is consistent: the binary image $\{U(E_S)\}$ has a net of size at most $2^{w_r}$ at resolution $3^{-3^{r+1}}$. Freezing $S\cap[0,w_r)$ leaves only the odds from $3N$ on, of total weight at most $\tfrac98a_{3N}<3^{-3N}$. Interpolating neighbouring scales gives upper box dimension zero, so meeting $-C$ is not forced.

## 7. B5: joint normality and the diagonal control

### 7.1 Joint normality

**Proposition 7.1** (*Paper proof* with §4.1 and the External input below; Wave 1: Conditional on $(\mathrm H_A)$). On $\Omega^*$, for every $k\ge1$, distinct labels $i_1,\dots,i_k$ and integer $b\ge2$, the vector sequence $(\{b^nW_{i_1}\},\dots,\{b^nW_{i_k}\})$, $W_i=U(D_i)$, is uniformly distributed in $[0,1)^k$. The same holds for $(U(E_{S_1}),\dots,U(E_{S_k}))$ with pairwise disjoint nonempty $S_j$ whose union is not $\mathbb N$. If the $S_j$ exhaust $\mathbb N$, joint uniform distribution in base $b$ is equivalent to normality of $\ln2$ in base $b$. The direction "joint u.d. $\Rightarrow\ln2$ normal" is unconditional.

*Proof.* *External input:* the multidimensional Weyl criterion, [Kuipers and Niederreiter, *Uniform Distribution of Sequences*, Wiley 1974, Ch. 1 §6, Thm 6.2, Eq. (6.2), printed p. 48](https://math.rice.edu/~michael/teaching/426_Spr14/Kuipers_Nied_UD.pdf#page=64). The Wave 2 review verified this locator on 2026-12-20 against the linked copy. It states exactly the equivalence with cancellation against every nonzero integer vector. This repair cites that verification and did not open the book again. No theorem number in Weyl's 1916 article is relied on. A sequence in $[0,1)^k$ is u.d. iff for every nonzero $\mathbf h\in\mathbb Z^k$ the means of $e(\langle\mathbf h,\cdot\rangle)$ tend to $0$. Fix $\mathbf h\ne0$. Then $\sum_jh_jW_{i_j}=\sum_ic_iW_i$ with $c_{i_j}=h_j$ and $c=0$ elsewhere. This pattern is bounded, and it is nonconstant because it is zero on the infinitely many other labels and equals some $h_j\ne0$. Checker §G verifies the zero padding on 2864 vectors. Corollary 5.2 with frequency $1$ and $y=0$ applies. The event $\Omega^*$ does not depend on $k$, the labels or $\mathbf h$, so the simultaneous quantifier "for all tuples and all $\mathbf h$" is preserved. For unions, $c_i=h_j$ on $S_j$ and $0$ on a leftover label. If the $S_j$ exhaust $\mathbb N$, $c$ is constant exactly when all $h_j$ equal some $h_0$, and then the sum is $h_0\ln2$. So joint uniform distribution gives the scalar tests for $\ln2$, for **any** partition. The converse uses Corollary 5.2 for all nonconstant vectors. Repeated labels would fail the difference test. $\square$

### 7.2 The diagonal control

**Proposition 7.2** (*Paper proof*; unconditional, for every outcome). Let $b\ge2$, $M\ge1$ and $\varepsilon>0$. Let $L$ be any label with $\min D_L\ge m_*$, where $m_*$ is odd with $\tfrac98a_{m_*}b^{M-1}\le\varepsilon$. Such labels exist because births tend to infinity (Theorem 2.1(5)). Then:

1. $c=\mathbf 1_{\{L\}}$ is a nonempty proper binary union, and $\bigl\lvert M^{-1}\sum_{n<M}e(b^nU(D_L))\bigr\rvert\ge1-2\pi\varepsilon$ at $y=0$.
2. $c'=\mathbf 1_{\mathbb N\setminus\{L\}}$ is nonconstant, and $\bigl\lvert M^{-1}\sum_{n<M}e(hb^nU(E_{\mathbb N\setminus\{L\}}))-M^{-1}\sum_{n<M}e(hb^n\ln2)\bigr\rvert\le2\pi\lvert h\rvert\varepsilon$.
3. *Tails.* If $L\ge1$ and $\min_{i\ge L}\min D_i\ge m_*$, then $\mathbf 1_{[L,\infty)}$ behaves as in (1) and $\mathbf 1_{[0,L)}$ as in (2). At each horizon this holds for all sufficiently large $L$, because only finitely many labels are born below $m_*$. The single-birth premise $\min D_L\ge m_*$ does not suffice, since within a width jump a larger label can be born earlier. Take $C=\{0\}$, $K_1=3$ and $K_t=\max(27,\lfloor t/4\rfloor)$ afterwards, and put label 1 at 25 and label 2 at 9 in the single block of shell 2. With $L=1$, $m_*=25$, $b=M=2$ and $\varepsilon=\tfrac94a_{25}$, the number $x=U(E_{[1,\infty)})$ lies in $[a_9,\tfrac98a_9]$. Its Weyl mean has modulus $\cos(\pi x)$, and $1-\cos(\pi x)\ge2x^2\ge2a_9^2>7\varepsilon>2\pi\varepsilon$, so the bound of (1) fails for that tail (checker §H.3; there the repaired premise first holds at $L=9$).

Hence the Weyl means do **not** tend to $0$ uniformly over all nonempty proper unions at $y=0$, even with $H=1$ and $u=0$ fixed in the symmetric disagreement test. The singleton need not contain $0$. If, for every fixed $h\ne0$, they tended to $0$ uniformly over the patterns of (2), or over any family containing them, then $\ln2$ would be normal in base $b$.

*Proof.* $U(D_L)\le\sum_{m\ge m_*}a_m\le\tfrac98a_{m_*}$, because $a_{m+2}\le a_m/9$. So $0\le b^nU(D_L)\le\varepsilon$ for $n<M$, and $\lvert e(t)-1\rvert\le2\pi\lvert t\rvert$. For (2), $U(E_{\mathbb N\setminus\{L\}})=\ln2-U(D_L)$. For (3), every $m$ with $\lambda(m)\ge L$ is at least $\min_{i\ge L}\min D_i\ge m_*$, so $U(E_{[L,\infty)})\le\sum_{m\ge m_*}a_m\le\tfrac98a_{m_*}$, and $U(E_{[0,L)})=\ln2-U(E_{[L,\infty)})$. $\square$

The witnesses are $(u,v)=(0,L)$ with $L\to\infty$. This is why Theorem 5.1 fixes $(u,v)$ in the stratum: the shell where the pair enters must be fixed before the union bound. The desired statement survives in its correct form, one partition with **individual** convergence for every pattern and uniformity only inside fixed strata. Checker §F.3 gives the exact thresholds for $\varepsilon=1/1000$, using a Machin bracket for $2\pi<7$: $m_*=633$ for $b=2$, $M=1000$; $211$ for $b=10$, $M=100$; $505$ for $b=16$, $M=200$.

## 8. B6: exact replay and Lean targets

### 8.1 Replay

From this folder, with Python 3 and the standard library only:

```sh
python3 -I -B checker.py > plain; echo $?      # 0
python3 -I -B -O checker.py > opt; echo $?     # 0
cmp plain expected_output.txt && cmp opt expected_output.txt
```

The checker contains no `assert`. It parses its own source and fails if it finds one, so `-O` performs the same 114 checks. All quantities are integers, `Fraction`s or exact Gaussian rationals. Logarithms are 80-digit `Decimal.ln` brackets widened by $10^{-70}$, every one evaluated inside the 80-digit context. Wave 1's §E.2 evaluated its last $\ln r$ at the default 28 digits, about $6.51\cdot10^{-29}$ below the true value at $r=60$. Wave 3 moved that evaluation inside the context. The printed E.2 inequality also follows from the crude integer bounds of the Wave 2 review. Printed bounds round outward. The checker has no inputs beyond the parameters in its source. `expected_output.txt` is LF (69 lines, 5568 bytes, pinned by the folder's `.gitattributes`) and was generated on Hail. It certifies only its finite statements: no normality, no almost sure event and no limit.

**Hail receipt.** See [§8.3](#83-hail-receipt).

### 8.2 Lean 4 candidate signatures for Wave 3

The following statements elaborate against the Mathlib on Hail (`leanprover/lean4:v4.36.0`, imports `Mathlib.Analysis.Complex.Basic`, `Mathlib.Data.Finset.Powerset`, `Mathlib.GroupTheory.Perm.Basic`, `Mathlib.Order.Monotone.Basic`). With every proof replaced by `sorry`, a scratch file in a private `/tmp` directory gave exactly nine `declaration uses 'sorry'` warnings and exit $0$. The directory was deleted afterwards. **None is proved.** They are kept here, and no `.lean` file is committed. A Wave 3 owner should place them in a fresh module under one build unit.

```lean
namespace NormalityChecker.Phase81Partitions
open Finset

theorem sum_powersetCard_normSq {w s : ℕ} (hs : 2 ≤ s) (hsw : s ≤ w) (z : Fin w → ℂ) :
    ∑ S ∈ (univ : Finset (Fin w)).powersetCard s, Complex.normSq (∑ j ∈ S, z j) =
      ((w - 1).choose (s - 1) : ℝ) * ∑ j, Complex.normSq (z j) +
        ((w - 2).choose (s - 2) : ℝ) *
          (Complex.normSq (∑ j, z j) - ∑ j, Complex.normSq (z j))

theorem avg_normSq_powersetCard {w s : ℕ} (hw : 2 ≤ w) (hs : 1 ≤ s) (hsw : s ≤ w)
    (z : Fin w → ℂ) (hz : ∀ j, Complex.normSq (z j) = 1) :
    (∑ S ∈ (univ : Finset (Fin w)).powersetCard s,
        Complex.normSq ((s : ℂ)⁻¹ * ∑ j ∈ S, z j)) / (w.choose s : ℝ) =
      Complex.normSq ((w : ℂ)⁻¹ * ∑ j, z j) +
        ((w : ℝ) - s) / ((s : ℝ) * ((w : ℝ) - 1)) *
          (1 - Complex.normSq ((w : ℂ)⁻¹ * ∑ j, z j))

theorem exists_frequent_value {w H : ℕ} (c : Fin w → ℤ) (hc : ∀ j, |c j| ≤ H) :
    ∃ a : ℤ, |a| ≤ H ∧ w ≤ (2 * H + 1) * (univ.filter (fun j => c j = a)).card

theorem sampling_loss_lt {w H f : ℕ} (hw : 2 ≤ w) (hf : w ≤ (2 * H + 1) * f) (hfw : f < w) :
    ((w : ℝ) - (f + 1)) / (((f : ℝ) + 1) * ((w : ℝ) - 1)) < (2 * H + 1 : ℝ) / w

def shellLabel (N w : ℕ) (hw : 0 < w) (σ : ℕ → Equiv.Perm (Fin w)) (k : ℕ) : ℕ :=
  if k / w < N / w then ((σ (k / w)) ⟨k % w, Nat.mod_lt _ hw⟩ : ℕ) else k % w

theorem shellLabel_lt (N w : ℕ) (hw : 0 < w) (σ : ℕ → Equiv.Perm (Fin w)) (k : ℕ) :
    shellLabel N w hw σ k < w

theorem card_shellLabel_block (N w : ℕ) (hw : 0 < w) (σ : ℕ → Equiv.Perm (Fin w))
    {j : ℕ} (hj : j < N / w) {i : ℕ} (hi : i < w) :
    ((Ico (j * w) (j * w + w)).filter (fun k => shellLabel N w hw σ k = i)).card = 1

theorem card_shellLabel_le (N w : ℕ) (hw : 0 < w) (σ : ℕ → Equiv.Perm (Fin w)) (i : ℕ) :
    ((range N).filter (fun k => shellLabel N w hw σ k = i)).card ≤ N / w + 1

theorem exists_block_in_window {K w a : ℕ} (hw : 0 < w) (hK : 3 * w ≤ K) :
    ∃ j, a ≤ j * w ∧ j * w + w ≤ a + K

theorem shell_sum_le (w : ℕ → ℕ) (hw : ∀ t, 0 < w t) (hmono : Monotone w) (r : ℕ)
    (hr : 1 ≤ r) :
    ∑ t ∈ Icc 1 r, (3 ^ t / w t + 1) ≤
      r + (3 ^ (r / 2 + 1) - 3) / 2 + (3 ^ (r + 1) - 3 ^ (r / 2 + 1)) / (2 * w (r / 2 + 1))

end NormalityChecker.Phase81Partitions
```

`shellLabel` indexes slot $k$ of a shell: block $k/w$, offset $k\bmod w$, remainder in order. The block's permutation is applied to positions, which is the same uniform law as permuting labels. The count bound of Theorem 2.1(3) is `card_shellLabel_le` summed over shells, plus `shell_sum_le`. The window lemma 4.1(1) is `exists_block_in_window`. Lemma 3.2 is `sum_powersetCard_normSq` and `avg_normSq_powersetCard`. Proposition 3.3's last step is `sampling_loss_lt`. The probabilistic exposure of Lemma 3.1 is not among them. A natural target is the counting statement that the fibres of $\pi\mapsto(\pi(\ell))_{\ell\notin T}$ over **injections** of the outside labels (the image of the restriction map) all have size $s!$, and that each $s$-subset arises from $(w-s)!$ of them. An arbitrary function with collisions has an empty fibre. `exists_block_in_window` asserts one block only. Lemma 4.1's two-block count needs a strengthened form, and shell containment is applied separately.

### 8.3 Hail receipt

*Wave 3 (this revision).* `expected_output.txt` was generated on the Linux server Hail (`Linux 7.0.0-43-generic x86_64`, Python 3.14.4), never WSL, and without touching `~/wave3b-timing`. The LF index blob of `checker.py` was streamed as base64 over `ssh -o BatchMode=yes hail` into a private directory created with `set -eu; umask 077; T=$(mktemp -d /tmp/p81b-gen.XXXXXXXX); trap 'rm -rf -- "$T"' EXIT`. It ran under `python3 -I -B` with exit $0$ and empty standard error, and the output equals a local Windows run after carriage returns are removed. Afterwards `ls -d /tmp/p81b-*` found nothing. The replay of the **committed** blobs in both modes is recorded below.

| File | LF bytes | SHA-256 (LF blob) |
|---|---|---|
| `checker.py` | 44,728 | `61ac92433be742c20bf04d51f2d5cf0ab03d38d203dcad58b1d9294d76be580b` |
| `expected_output.txt` | 5,568 (69 lines) | `b424af498041a9a619959b502b41eb773d35e5a43c822723c0b5bd544a4f487d` |

*Replay of the committed blobs.* On 21 December 2026 at 04:13:24 UTC, the two LF blobs `git show 77081498e1be6b9726198bd68d631d24c9b367ad:notes/phase81/Partitions/<file>` were streamed as base64 over `ssh -o BatchMode=yes hail` into a fresh private `mktemp -d /tmp/p81b-replay.XXXXXXXX` with umask 077. The exit trap removed the directory and verified its absence, and `ls -d /tmp/p81b-*` then found nothing. Hail reported `Linux 7.0.0-43-generic x86_64` and Python 3.14.4. No WSL and no shared timing directory was used.

```sh
sha256sum checker.py expected_output.txt        # the two hashes above
python3 -I -B checker.py > plain 2> err1        # exit 0, 6.79 s wall
python3 -I -B -O checker.py > opt 2> err2       # exit 0, 6.65 s wall
cmp plain expected_output.txt                    # identical
cmp opt expected_output.txt                      # identical
cmp plain opt                                    # identical
wc -lc plain opt err1 err2                       # 69 lines, 5568 bytes each; stderr empty
sha256sum plain opt                              # b424af49...f487d for both
```

Both outputs have no carriage return and end `checks: 114  failures: 0` and `ALL CHECKS PASSED`. This commit changes only this README, so the replayed blobs are those of the final revision.

*Wave 1 (superseded).* On 21 December 2026 at 03:48:59 UTC the Wave 1 blobs, `checker.py` `35633c91…3d1cf0` and `expected_output.txt` `4d51ddc6…f08bdb` (56 lines, 4576 bytes, 109 checks), replayed byte-identically under `-I -B` and `-I -B -O` by the same protocol. The Wave 2 review repeated that replay at 03:52:04 UTC.

## 9. Prior comparison

| Result | Classes | Patterns | Backgrounds | Bases | Status |
|---|---|---|---|---|---|
| [LS-15](../../../docs/results.md#ls-15) (Phase 76 Thm 1) | positive classes thin ($\le L(X)$); class 0 unrestricted in size | all bounded nonconstant | prescribed countable list $\ni0$ | $3\mid b$ | Kernel-verified existence |
| [LS-16](../../../docs/results.md#ls-16) | all thin | nonzero finite forms | prescribed countable list | $3\mid b$ | Kernel-verified |
| [LS-19](../../../docs/results.md#ls-19) | all thin | prescribed bounded patterns, and those eventually constant along one chosen subsequence of labels | prescribed countable list | $3\mid b$ | Kernel-verified |
| [LS-22](../../../docs/results.md#ls-22) | all thin, growing gaps | LS-19's family | prescribed countable list | $3\mid b$ | Paper proof |
| [LS-25](../../../docs/results.md#ls-25) | one selector, density zero | — (single sum) | compact, upper box dimension 0 | $3$ and its powers | Lean-supported paper proof |
| [LS-26](../../../docs/results.md#ls-26) | one selector, density zero | — (single sum) | compact, upper box dimension 0 | all $b\ge2$ | Lean-supported paper proof |
| **This note** with A §3 | **all density zero**, $\sup_i d\ll\sqrt X+X/w_{\lfloor r/2\rfloor+1}+r$, $\Theta(X/\ln X)$ for $C_\gamma$; not thin | all bounded nonconstant (individually), uniform in strata | one fixed compact set of upper box dimension 0, uniform in $y$ | all $b\ge2$ | counts proved; normality a Paper proof (Theorem 5.1 with A §3, §4.1) |

LS-15's class 0 is unrestricted in size. Its construction can choose a slowly growing allowance that gives a density-one class 0, but the allowance inequality alone need not force this. Here no class has positive upper density. The backgrounds are not comparable. LS-15 to LS-22 take a prescribed countable list of translations. This note takes one fixed compact set of upper box dimension zero, with uniformity in $y$. A compact set of dimension zero need not contain a given countable list, so neither family of backgrounds contains the other. The bases pass from $3\mid b$ to all $b\ge2$. The price is classes that are not thin. Phase 78 B5 varies random weights, not partitions, so it does not compare directly.

## 10. Decisive controls and the strongest objection

*Controls.* (i) The worst exposure violates the modulus bound, so averaging back is necessary (§B.3). (ii) A deterministic subset has $\lvert\mathrm{avg}\rvert=1$ although $\mu=0$ (§A.4). (iii) The wrong normalization $(w-s)/(sw)$ is rejected (§A.4). (iv) Late disagreement $\mathbf 1_{\{L\}}$ gives Weyl means near $1$ at $y=0$ (§F.3, Prop. 7.2). (v) Equal entries on all labels reproduce $h\ln2$ (§G). (vi) Exclusion counts at the shell start are computed exactly (§D.1). (vii) The three boundary fixtures of the Wave 2 review (§H): an oversized initial width with $q_1=0$, an early-shell width jump with $u_n\ge3N$ on a retained start, and the jump-label witness against the single-birth tail premise.

*Strongest objection.* In Wave 1 every normality conclusion depended on $(\mathrm H_A)$, a deterministic cancellation estimate for an interval of exponents whose position moves with $n$. The Wave 2 review compared A's estimate with $(\mathrm H_A)$ field by field and found that A §3 discharges it (§4.1). The normality conclusions now rest on the combined paper proof. Its most delicate step is A §3's endpoint rounding to $O(J^2)$ fixed intervals against the subinterval second moment $\ll NK^{3/2}$, with constants independent of the moving endpoint, taking $r\to\infty$ before $J$. That step has had cross-model review only, not independent human peer review. The secondary objection stands: the classes are far from thin, and the method cannot make them thin (§2.1, §2.4).

*Next test.* Formalize the §8.2 targets in a fresh module under one build unit, and add the exposure fibre count over injections. A Lean form of A §3's fixed-interval second moment would remove the main remaining reliance on prose.

## 11. Wave 3 repair log

Each row answers one item of the [Wave 2 review](../../../reviews/phase81/B-review.md) (base `a279c893e2e136b59089bae0df256154f580e281`). No claim was strengthened beyond what the review accepted, and no benchmark status changes.

| Review item | Disposition | Where |
|---|---|---|
| B1 Thm 2.1(2): "$q_t\ge1$" assumed a block in every shell | Qualified to "eventually". Label $i$ occurs in shell $t$ iff $i<\min(w_t,3^t)$. Partition, infinitude and both counts stay universal | §2 (2) and proof; §H.1 |
| B1 Thm 2.1(5): birth shell | Exact birth shell $t_i^*=\min\{t:\min(w_t,3^t)>i\}$, in its first block if $q\ge1$, else at $3^t+2i$. Original form kept when $w_t\le3^t$ throughout | §2 (5) and proof; §H.1 |
| B1 §2.1: hypothetical entropy charge | Charges **all** labels born before $3N$, giving $(3N-1)/(2L(3N))$ labels. The actual last cut is $3N-O_b(r+K+1)$, the binary charge is $(3\ln2/2-o(1))N/L(3N)$, and $K<L(3N)/1064$ remains necessary | §2.1 |
| B1 §2.2: constants | Stated as limits of the three envelopes, with $\sum_{t\le r}q_t\sim18\cdot3^r/r$ | §2.2 |
| B1 §2.3: Phase 80 Prop. 5.4(c) | Non-enclosure confined to the earlier projected law with full finite-cylinder support. It is not claimed for block permutations, and rebuilt images are outside the quantifiers | §2.3 |
| B1 §9: prior comparison | Rows split. LS-15 class 0 unrestricted (density one possible, not forced), LS-16 finite forms, LS-19/22 prescribed patterns with eventual constancy, LS-25 base 3 and powers, LS-26 all bases. **Upper box** dimension. The backgrounds are not comparable | §9 |
| B4(a): tie convention | The modal value rule and the packet's least realizing label are both noted as admissible | §3 |
| B4(b): start of §5 | §5 starts at $r_0$: $K\ge3$, $K\le r/4$, $w>\max(u,v)$. Earlier $E_r=\varnothing$, with those observations charged 1. B-retention alone does not give $u_n<3N$ on an early width jump | §5 start, Active labels, Thm 5.1 proof; §H.2 |
| B4(b): initial segment | It has fixed length, and its sum may vary with $c,y$ | Thm 5.1 proof |
| B4(c), line 191: negative uniformities | Separate arguments: Prop. 7.2(1) for witnesses, Dirichlet for $H$ and $h$, and Kuipers–Niederreiter Ch. 1 Thms 3.2, 6.2 for bases | §5 Uniformities |
| Combined A/B: $(\mathrm H_A)$ | Discharged unconditionally by A §3 for $J_n\subseteq W_n$ under (S), in every base. At most 4 extra B starts per shell, with $l_n=N-1$, are charged $O(1)$ | §4.1; §§0, 5–7, 9, 10 updated |
| Combined A/B: remark §4(c) | Automatic transfer restricted to blocks inside $W_n$. A $b=3$ counterexample shows that blocks reaching toward $u_n$ defeat cancellation | §4 remark (c) |
| Relation to A coupling | The schedule is frozen before the translation by $-\rho$ | §5 |
| B2/B3 §6.2: "points at resolution" | Read as net size, via the frozen-bits argument | §6.2 |
| B5(a): external input | Kuipers–Niederreiter, Wiley 1974, Ch. 1 §6, Thm 6.2, Eq. (6.2), p. 48, replaces the from-memory caveat. Zhao MIT 18.226 Fall 2022 Thm 9.2.8 is cited for Azuma–Hoeffding. Both locators were verified in the Wave 2 review | §§5, 7.1 |
| B5(b) Prop. 7.2(3) | Premise $L\ge1$, $\min_{i\ge L}\min D_i\ge m_*$, with the jump witness (label 2 at 9, label 1 at 25). The proof now uses the premise directly | §7.2; §H.3 |
| B5(b) after Prop. 7.2 | Symmetric disagreement test with $u=0$ fixed. The complement implication needs every fixed $h\ne0$ | §7.2 |
| B6 E.2 precision | The last $\ln r$ moved inside the 80-digit context. The check still passes | checker E.2; §8.1 |
| B6 descriptions | D.1 floor division ($r=28$: $K=7$, $w=2$). A.3 counts 121 prefix/size cases. D.1 has 33,295 sample visits with possible overlaps, and nesting is checked at 31,231 | checker A.3, D.1; §§3, 4 |
| B6 boundary fixtures | §H.1 oversized initial width ($q_1=0$), §H.2 early jump reaching $3N$, §H.3 Prop. 7.2(3) jump witness. 109 to 114 checks, still no `assert` | checker §H |
| B6 §8.2: Lean targets | Fibre count over injections. `exists_block_in_window` asserts one block only | §8.2 |
| Hail replay | Committed LF blobs replayed under `-I -B` and `-I -B -O` | §8.3 |
