# Phase 79 · B · Fixed backgrounds and the cost of selection (Q79)

*Wave 1 builder note, package B. Base commit `465e90843362190854bb282c257bd6ea241ce7fe`. Written with substantial AI assistance (Anthropic Opus). Cross-model review is not independent human peer review. Every new claim here is a **Paper proof** or a **Finite certificate** pending the Wave 2 challenge. No benchmark status changes. Nothing here bears on the normality of $\log 2$, on the all-thin partition target $\mathcal T$ or on the LS-22 residual image, except where stated as a non-implication.*

## 0. Summary

Q79 as posed has a **negative** answer, and so does its rapid-decay subcase $g(k)=2k$. Upper box dimension zero and the ratio hypothesis are both too weak. For the same leading scale there is a **positive** theorem whose hypothesis is a digit-mass density, and the B2 construction violates exactly that hypothesis along a subsequence.

| # | Claim | Verdict on the Q79 packet | Evidence | § |
|---|---|---|---|---|
| B1 | The image $C=U(\mathcal A)$ of all admissible selectors is compact with upper box dimension $0$ and defeats every admissible $D$: $U(D)\in C$ and $U(D)-U(D)=0$. The same holds for the nonempty or infinite selectors, for the convention $\max(1,L)$, and for every budget $\beta(X)=o(X)$, with $\log N(3^{-N})\le\beta(N)(1+\log(N/\beta(N)))$. $C$ is homeomorphic to a Cantor set and is **not** a full binary image $C_\gamma$ for any summable $\gamma\ge0$. | **Confirmed**, with the asymmetry addition | Paper proof; Finite certificate (checker §B) | [§2](#2-b1-the-universal-image) |
| B2 | The fixed sequence of the packet ($N_1=16$, $N_{j+1}=N_j^3$, $A=5N^2$, $B=N^3$) satisfies $0<\gamma_{k+1}\le3^{-2k}\gamma_k$ and $\gamma_k3^{k^2}\to1$, and $C_\gamma$ is compact of upper box dimension $0$. For **every** $D\subseteq\mathcal O$ with infinitely many empty intervals $D\cap(N_j,N_{j+1}]$, the single point $y_D\in C_\gamma$ makes $y_D-U(D)$ not simply normal in base $3$. Every admissible $D$ has such intervals. | **Confirmed**. Two corrections of detail: the error is at most $(N/2+1)3^{-B}$, and the sign at an exactly representable restriction comes from the future encodings. | Paper proof; Finite certificate at $N=16$ and modular checks at $N=4096,\,2^{36}$ (checker §§C–D) | [§3](#3-b2-the-rapid-decay-counterexample) |
| B2-cost | Any $D\subseteq\mathcal O$ (no budget assumed) that serves all of $C_\gamma$, even for simple normality in base $3$, satisfies $d_D(X)\ge\log_3(\log_2X/4)-j_0(D)$ for all large $X$. This is $\gg L(X)$. No countable subset of $C_\gamma$ forces more than $L(X)$ (LS-12). | **Confirmed** as a lower bound. Whether any $D$ at all serves $C_\gamma$ is **open**. | Paper proof; checker §F | [§3.6](#36-the-cost-of-any-selector-that-works) |
| B3 | For $\gamma_k=3^{-k^2}$ exactly, the set $D$ given by LS-12 for the list $\{0\}$ serves every $y\in C_\gamma$: $y-U(D)$ is normal in base $3$ (hence in every base $3^t$). | **Confirmed** | Paper proof from the Kernel-verified LS-12 | [§4.1](#41-b3-square-positions) |
| B3′ | **Digit-mass criterion.** Let $\mathcal Z=\{y:\ \tfrac1X\sum_{n<X}\lVert3^ny\rVert\to0\}$. For every $x$ normal in base $3$ and every $y\in\mathbb Q+\mathcal Z$, $x+y$ is normal in base $3$. If $\mu(p)\ge0$ are integers with $M(X)=\sum_{p\le X}\mu(p)=o(X)$, then every $\sum_p\nu(p)3^{-p}$ with $0\le\nu\le\mu$ lies in $\mathcal Z$. Hence one $D$ (LS-12 at $\{0\}$) serves every $C\subseteq\mathbb Q+\mathcal Z$, compact or not; in particular every $C_\gamma$ whose coefficients have digit mass $o(X)$, e.g. $\gamma_k\asymp3^{-k^2}$ terminating by $k^2+o(k)$, with overlaps, carries and unbounded last places. | New (answers the first classification target) | Paper proof; checker §E illustrations | [§4.2](#42-b3-a-digit-mass-criterion) |
| Sharp | B2 has $\liminf M(X)/X=0$ but $M(B_j)\ge B_j/2$. So $o(X)$ cannot be weakened to a $\liminf$ condition. Ratio, termination and box dimension $0$ hold for B2 and cannot replace the mass condition. | — | Paper proof; checker §D | [§4.3](#43-what-b2-breaks) |

**Strongest surviving form of Q79.** The answer is yes for countable $C$ (LS-12) and for every $C\subseteq\mathbb Q+\mathcal Z$ (B3′). It is no for $U(\mathcal A)$ (B1) and for the ratio subcase (B2). Open cases are compact sets with positive upper digit-mass density that do not contain $U(D)$-type witnesses, for instance the LS-22 residual image $\Psi$ (§5.3).

## 1. Exact quantifiers

$\mathcal O$ is the set of positive odd integers, $a_m=2/(m3^m)$, $U(D)=\sum_{m\in D}a_m$, $d_D(X)=\#(D\cap[1,X])$, $T_0=1$, $T_{j+1}=2^{T_j}$, $L(X)=\min\{j:X\le T_j\}$. These match `Phase75Bridge.count`, `logStar` and `tower` (lines 524–553). $D$ is **admissible** if $d_D(X)\le L(X)$ for all $X\ge1$. Since $L(1)=0$, this excludes $1$. Because $d_D$ is a right-continuous step function and $L$ is constant on $(T_{j-1},T_j]$, admissibility is equivalent to $d_D(m)\le L(m)$ for every $m\in D$ (checker §B uses this form). Normality of a negative number refers to its fractional part, and a terminating point uses the expansion that ends in zeros.

> **Q79.** For every compact $C\subset\mathbb R$ of upper box dimension $0$, does there exist one admissible $D$ such that for every $y\in C$ the number $y-U(D)$ is normal in base $3$?

A refutation fixes $C$ first and then, for **each** admissible $D$, exhibits some $y=y(D)\in C$. The order "$C$, then $D$, then $y$" is respected in §§2–3. The rapid-decay subcase takes $C=C_\gamma=\{\sum_ks_k\gamma_k:s\in\{0,1\}^{\mathbb N}\}$ with $0<\gamma_{k+1}\le3^{-2k}\gamma_k$.

**Strongest prior results.** [LS-12](../../../docs/results.md#ls-12) (`Phase75Normal.all_words`, line 27; Kernel-verified): for every countable list $(X_i)$ there is one nonempty admissible $D$ with $1\notin D$ such that $X_i-U(D)$ is normal in every base $b\ge3$ with $3\mid b$. [LS-14](../../../docs/results.md#ls-14) ([Phase 75 §5](../../phase75/Results.md#5-theorem-c-the-converse); public preprint v1.4, 15 December 2026, Theorem C; Paper proof): one computable $x_*$ forces $d_D(X)\ge L(X)-C_D$ for every $D$ with $x_*-U(D)$ simply normal in base $3$. [BA-309](../../../docs/barriers.md#ba-309) (Kernel-verified via `Phase76Adversary.universal_background_refuted`): a translation chosen after the summands can cancel one summand.

## 2. B1: the universal image

Let $\mathcal A=\{D\subseteq\mathcal O:\ d_D(X)\le L(X)\ \forall X\ge1\}$ and $C=U(\mathcal A)$.

**Theorem 2.1** (*Paper proof*). $C$ is compact and has upper box dimension $0$. For every $D\in\mathcal A$, the point $y=U(D)$ lies in $C$ and $y-U(D)=0$, which is not normal in any base. So Q79 is false.

*Compactness.* Identify sets with indicator sequences in $\{0,1\}^{\mathcal O}$. For each $m$ the condition $d_D(m)\le L(m)$ or $m\notin D$ depends on finitely many coordinates, so its failure set is open. Hence $\mathcal A$ is closed in a compact space. If $D,D'$ agree below $K$ then $|U(D)-U(D')|\le\sum_{m\ge K}a_m\le3^{1-K}$ ([Phase 75 Lemma 1](../../phase75/Results.md#1-conventions)), so $U$ is continuous and $C$ is compact.

*Covering at ternary scales.* Fix $N\ge1$. Write $F=D\cap[1,N]$. Then $|F|\le L(N)$ and
$$
U(F)\le U(D)\le U(F)+\sum_{m>N}a_m\le U(F)+\sum_{m>N}2\cdot3^{-m}=U(F)+3^{-N}.
$$
So intervals $[U(F),U(F)+3^{-N}]$ over admissible restrictions $F$ cover $C$, and
$$
N_C(3^{-N})\le\#\{F\}\le\sum_{i=0}^{L(N)}\binom Ni\le(N+1)^{L(N)}.
$$
The last inequality pads each subset of size at most $L(N)$ to a sorted $L(N)$-tuple from $\{0,\dots,N\}$, which is injective.

*All scales.* For $0<\varepsilon<1$ choose $N=\lceil\log_3(1/\varepsilon)\rceil$, so $3^{-N}\le\varepsilon<3^{1-N}$. Then
$$
\frac{\log N_C(\varepsilon)}{\log(1/\varepsilon)}\le\frac{L(N)\log(N+1)}{(N-1)\log3}\longrightarrow0,
$$
because $L(N)\le\lceil\log_2N\rceil$ (from $T_i\ge2^i$). $\square$

**Selector variants.** Restricting to nonempty or infinite $D$ shrinks the set of selectors that must be defeated, so the same $C$ works. If $1$ is allowed (the all-thin convention $d_D\le\max(1,L)$), use $C'=U(\mathcal A')$ with the same proof. The empty selector is defeated by $0=U(\varnothing)\in C$.

**Proposition 2.2: sublinear budgets** (*Paper proof*). Let $\beta:[1,\infty)\to\mathbb N$ be nondecreasing with $\beta(X)/X\to0$, $\mathcal A_\beta=\{D:d_D\le\beta\}$ and $C_\beta=U(\mathcal A_\beta)$. Then $C_\beta$ is compact of upper box dimension $0$ and defeats every $D\in\mathcal A_\beta$. *Entropy estimate:* for $1\le k\le N$ and $x=k/N$,
$$
\sum_{i\le k}\binom Ni\le x^{-k}(1+x)^N\le\Bigl(\frac{eN}{k}\Bigr)^k,
\qquad
\log N_{C_\beta}(3^{-N})\le\beta(N)\Bigl(1+\log\frac N{\beta(N)}\Bigr)=o(N).
$$
For budgets with $\limsup\beta(X)/X>0$ the estimate gives nothing, and no claim is made.

**Proposition 2.3: B1 gives no binary subsum representation** (*Paper proof; Finite certificate* checker §B.5). $C=U(\mathcal A)$ is not equal to $C_\gamma$ for any sequence $\gamma_k\ge0$ with $\sum\gamma_k<\infty$.

*Proof.* Every $C_\gamma$ is symmetric under $t\mapsto S-t$ with $S=\sum\gamma_k=\max C_\gamma$ (complement the bits). Put $s=a_3+a_5+a_7$. An admissible $D$ has at most three elements in $[1,16]$, none equal to $1$, so $U(D\cap[1,16])\le s$ (checked over all 64 restrictions), and the part above $16$ is at most $3^{-16}$. The set $\{3,5,7\}$ is admissible. So $\max C\in[s,s+3^{-16}]$. The set $\{9\}$ is admissible, so $a_9\in C$. Now $v=\max C-a_9\in[s-a_9,\,s-a_9+3^{-16}]$, and $v\ne U(E)$ for every $E\subseteq\mathcal O$. If $1\in E$ then $U(E)\ge2/3>v$. If $3\notin E$ then $U(E)\le\frac98a_5<v$. If $3\in E$ and $5\notin E$ then $U(E)\le a_3+\frac98a_7<v$. If $3,5\in E$ and $7\notin E$ then $U(E)\le a_3+a_5+\frac98a_9<v$. If $3,5,7\in E$ then $U(E)\ge s>v$. Here $\frac98a_m$ bounds the odd terms from $m$ on, since $9a_{m+2}\le a_m$. So $v\notin C$, and $C$ is not symmetric. $\square$

$U$ is injective on all subsets of $\mathcal O$, because the terms after $a_m$ total at most $a_m/8$. $\mathcal A$ has no isolated points (add or remove one very large element), so $C\cong\mathcal A$ is a Cantor set.

**Relation to BA-309.** BA-309 cancels a summand by a translation chosen **after** the summands. Its bypass condition reads "specify the translations before the partition". B1 does specify $C$ first. But an uncountable compact set of dimension $0$ can contain every candidate $U(D)$ in advance. So the bypass needs countability (LS-12), or a structural hypothesis such as §4. Size alone (upper box dimension $0$) is not enough. This is a candidate refinement of BA-309 for the coordinator. It is not registered here.

**Dependence.** B1 uses only that $a_m\ge0$ with an exponential tail $\sum_{m>N}a_m\le c\,\theta^N$, and the budget $o(X)$. *Failing example when the tail hypothesis is removed:* for coefficients $1/m^2$ the singletons $\{m\}$ are admissible for $m\ge3$, and $\{1/m^2\}$ has upper box dimension $1/3$. Checker §B.6 certifies $500$ points pairwise $\varepsilon$-separated with $N(\varepsilon)^4\ge1/\varepsilon$ at $M=1001$. So $U(\mathcal A)$ is no longer in the class of Q79.

## 3. B2: the rapid-decay counterexample

### 3.1 The fixed sequence

$N_1=16$, $N_{j+1}=N_j^3$, so $N_j=2^{4\cdot3^{j-1}}$ (even). At the scale $N=N_j$ put $A=5N^2$, $B=N^3=N_{j+1}$, and let $h$ be least with $3^h>N+2$. For each odd $m\le N-1$ the slot is $k=N+m-1\in[N,2N-2]$, and
$$
\delta_{N,m}=3^{-B}\bigl\lfloor3^{B-A}\{3^Aa_m\}\bigr\rfloor,\qquad\gamma_k=3^{-k^2}+\delta_{N,m}.
$$
All other $\gamma_k=3^{-k^2}$. Nothing depends on $D$.

1. *Places.* $k^2\le(2N-2)^2<4N^2<A<B$. $\delta_{N,m}\in3^{-B}\mathbb Z\cap[0,3^{-A})$, so the modified coefficient terminates by place $B$, and its two parts occupy disjoint places $k^2$ and $(A,B]$. An earlier group at scale $N'=N_{j-1}$ terminates by $B'=N'^3=N$, and its leading places are below $4N'^2\le N$. The next modified group has indices $\ge N_{j+1}=B$ and leading places $\ge B^2$. Checker §D verifies these for $j\le7$ with exact integers.
2. *Ratio.* $\gamma_k\ge3^{-k^2}$. If $k+1$ is a modified slot then $A-(k+1)^2\ge N^2$, so $\gamma_{k+1}\le(1+3^{-N^2})3^{-(k+1)^2}$. In every case
$$
\frac{\gamma_{k+1}}{\gamma_k}\le(1+3^{-N^2})\,3^{-2k-1}\le3^{-2k},\qquad 1\le\gamma_k3^{k^2}\le1+3^{k^2-A}\le1+3^{-N^2}\to1 .
$$
The packet's bound $2\cdot3^{-2k-1}$ is correct and coarser. Checker §C verifies $0<\gamma_{k+1}\le3^{-2k}\gamma_k$ exactly for $1\le k\le70$.
3. *Compactness and dimension.* $C_\gamma$ is the continuous image of $\{0,1\}^{\mathbb N}$. At scale $3^{-n}$ let $K=\lceil\sqrt n\rceil$. Then $\sum_{k>K}\gamma_k\le2\sum_{k>K}3^{-k^2}\le3^{-n}$ (checked for $n\le300$, and in general from $(K+1)^2\ge n+2\sqrt n+1$). So $2^K$ intervals of length $3^{-n}$ cover $C_\gamma$, including all unused slots, and $\log N(3^{-n})/(n\log3)\le(\sqrt n+1)\log2/(n\log3)\to0$. All scales follow as in §2.

### 3.2 One witness for the whole selector

For $D\subseteq\mathcal O$ let $s_{N_j+m-1}=1$ exactly when $m\in D$ and $m\le N_j$, at **every** $j$. All other bits are $0$. Put $y_D=\sum s_k\gamma_k\in C_\gamma$. The slot $m=1$ is never used by an admissible $D$. It makes the construction also defeat the convention $\max(1,L)$.

### 3.3 Infinitely many empty intervals

**Lemma 3.1** (*Paper proof*). If $D$ is admissible, then $D\cap(N_j,N_{j+1}]=\varnothing$ for infinitely many $j$.

*Proof.* For $e\ge1$, $2^e\le T_i\iff e\le T_{i-1}$, so $L(2^e)=1+L(e)$. Hence
$$
L(N_{j+1})=1+L(4\cdot3^j)\le1+L(2^{2j+2})=2+L(2j+2)\le2+L(2^{j+1})=3+L(j+1)\le3+\lceil\log_2(j+1)\rceil .
$$
If $D$ met every interval $(N_i,N_{i+1}]$ with $i\ge j_0$, then disjointness would give $d_D(N_{j+1})\ge j-j_0+1>3+\lceil\log_2(j+1)\rceil\ge L(N_{j+1})$ for large $j$, contradicting admissibility. $\square$

Checker §A verifies $L(2^e)=1+L(e)$ for $e\le400$ and the displayed chain for $j\le60$. There $L(N_{j+1})\le6$, and $L(N_j)=3,4,5,5,5,5,5,5,5,6$ for $j=1,\dots,10$. The right endpoint $B=N_{j+1}$ belongs to the tested interval.

### 3.4 Cancellation at an empty scale

**Proposition 3.2** (*Paper proof*). Let $D\subseteq\mathcal O$ be **any** set, admissible or not, and $N=N_j$ a scale with $D\cap(N,B]=\varnothing$. There is an integer $r_N$ with
$$
\bigl|\,y_D-U(D)-r_N3^{-A}\bigr|\le\bigl(\tfrac N2+1\bigr)3^{-B}<3^{h-B}.
$$

*Proof.* Write $a_m=3^{-A}\lfloor3^Aa_m\rfloor+\delta_{N,m}+e_{N,m}$ with $0\le e_{N,m}<3^{-B}$. This is exact: $3^{-A}\{3^Aa_m\}=\delta_{N,m}+3^{-B}\{3^{B-A}\{3^Aa_m\}\}$. Split $y_D=P+G+F$. Here $P$ collects earlier scales, $G=\sum_{m\in D,m\le N}(3^{-(N+m-1)^2}+\delta_{N,m})$, and $F$ collects later scales. Split $U(D)=\sum_{m\in D,m\le N}a_m+E$, where $E$ is the sum over $m\in D$ with $m>B$, by the empty interval. Then
$$
y_D-U(D)=\underbrace{P+\sum_{m\in D,\,m\le N}\bigl(3^{-(N+m-1)^2}-3^{-A}\lfloor3^Aa_m\rfloor\bigr)}_{=:r_N3^{-A}}\;+\;F-E-\sum_{m\in D,\,m\le N}e_{N,m}.
$$
$P$ and the leading terms lie in $3^{-A}\mathbb Z$ by item 1. Next, $0\le F\le2\sum_{k\ge B}3^{-k^2}\le3^{-B}$ and $0\le E<\sum_{m>B}2\cdot3^{-m}=3^{-B}$. There are at most $N/2$ odd $m\le N$, so $0\le\sum e<\frac N23^{-B}$. Hence the error lies in $\bigl(-(\frac N2+1)3^{-B},\,3^{-B}\bigr]$. Finally $\frac N2+2<3^h$ (checker §D, $j\le7$, and in general). $\square$

No count bound on $D$ was used. The packet's charge of $N$ rounding errors and the bound $(N+2)3^{-B}$ are valid but coarser.

### 3.5 From the grid to the digits

**Lemma 3.3** (*Paper proof*). Let $z$ be real, $A\ge0$ and $M\ge1$ integers, $3^Az=r+\eta$ with $r\in\mathbb Z$ and $|\eta|<3^{-M}$. Then the ternary digits of $\{z\}$ at places $A+1,\dots,A+M$ are all $0$ if $\eta\ge0$ and all $2$ if $\eta<0$.

*Proof.* The digit of $\{z\}$ at place $A+i$ is the digit of $\{3^Az\}$ at place $i$, since $\{3^{A+i-1}z\}=\{3^{i-1}\{3^Az\}\}$ for integers $A,i\ge1$. This identity holds for negative $z$ too, which takes care of borrowing from the left. If $\eta\ge0$ then $\{3^Az\}=\eta<3^{-M}$, so the first $M$ digits are $0$. This includes $\eta=0$ with the terminating convention. If $\eta<0$ then $\{3^Az\}=1+\eta\in(1-3^{-M},1)$, and $1-3^{-M}=0.\underbrace{2\cdots2}_M$. $\square$

Apply this with $M=B-A-h$. At every empty scale the places $A+1,\dots,B-h$ of $y_D-U(D)$ are constant $0$ or constant $2$, whatever the sign of the error. So among the first $B-h$ digits at most $A$ are ones, a proportion at most $A/(B-h)\le6/N\to0$. By Lemma 3.1, if $D$ is admissible there are infinitely many empty scales. So the lower frequency of the digit $1$ is $0$, and $y_D-U(D)$ is not simply normal in base $3$. **Q79 fails in the subcase $g(k)=2k$.** $\square$

**Finite certificate at $N=16$** (checker §C; $A=1280$, $B=4096$, $h=3$, $B-A-h=2813$). $\delta_{16,m}=0=e_{16,m}$ exactly for $m=1,3,9$ (terminating $a_m$), and both are nonzero for $m=5,7,11,13,15$. All $64$ admissible restrictions $F\subseteq\{3,\dots,15\}$, $|F|\le3$, were tested, allowing an arbitrary tail beyond $4096$. In each, the exact part satisfies $|\eta_0|+3^{A-B}<3^{-2813}$, and places $1281..4093$ are constant. The exact part has $\eta_0=0$ in 4 cases and $\eta_0<0$ in 60. Named finite selectors, with the future encodings $F\in(0,3\cdot3^{-k_0^2}]$, $k_0=4095+\min D$, kept symbolic and a bit-length margin check:

| $D$ | sign of $\eta$ | places $A-3..A$ \| $A+1..A+6$ | role |
|---|---|---|---|
| $\varnothing$ | $0$ (exact integer) | `0000|000000` | empty selector |
| $\{3\}$ | $+$ (only $F>0$) | `0000|000000` | above a grid point |
| $\{3,4099\}$ | $-$ ($E=a_{4099}\gg F$) | `2222|222222` | same $r_N$, below the grid point; the borrow changes places $\le A$ |
| $\{5\}$ | $-$ | `0121|222222` | nonzero rounding |
| $\{9\}$ | $+$ | `0000|000000` | terminating coefficient |
| $\{5,7,11\}$ | $-$ | `0222|222222` | three nonzero roundings |
| $\{5,21\}$ | — | 937 zeros, 938 ones, 938 twos in places $A+1..B-h$ | **negative control**: $21$ lies in the prohibited gap $(16,4096]$ |

The packet's phrase "the sign" needs one clarification. For $\{3\}$ and $\{9\}$ the exact part is $0$, and the sign is decided by the later encodings of $3$ or $9$. This is why the proof does not assume a common sign.

**Later scales** (checker §D). At $N=4096$ ($A=83{,}886{,}080$, $B=68{,}719{,}476{,}736$), modular arithmetic gives $\{3^Aa_m\}=r_m/m'$ with $m=3^em'$ and $r_m=2\cdot3^{A-m-e}\bmod m'$. Both $\delta$ and $e$ are nonzero in $2040$ of the $2048$ slots and vanish exactly at the $8$ powers of $3$. Samples at $N=2^{36}$ agree. The full expansion of the second scale is never formed.

### 3.6 The cost of any selector that works

**Theorem 3.4** (*Paper proof*). Let $D\subseteq\mathcal O$ be any set such that $y-U(D)$ is simply normal in base $3$ for every $y\in C_\gamma$. Then there is $j_0=j_0(D)$ with $D\cap(N_j,N_{j+1}]\ne\varnothing$ for all $j\ge j_0$, and for every $X\ge N_{j_0}$
$$
d_D(X)\ \ge\ J(X)-j_0\ \ge\ \log_3\!\Bigl(\frac{\log_2X}{4}\Bigr)-j_0,\qquad J(X)=\#\{j:N_j\le X\}=1+\Bigl\lfloor\log_3\frac{\log_2X}4\Bigr\rfloor .
$$

*Proof.* By Proposition 3.2 and Lemma 3.3, which use no budget, $y_D-U(D)$ fails simple normality if infinitely many intervals are empty. *Interpolation:* for $N_J\le X<N_{J+1}$ the intervals $(N_i,N_{i+1}]$ with $j_0\le i\le J-1$ lie in $[1,X]$ and each contains an element of $D$. Moreover $N_j\le X\iff4\cdot3^{j-1}\le\log_2X$. $\square$

Along $X=N_j$ the forced count is $j-j_0$, while $L(N_j)\le3+L(j)$. So the bound exceeds $L(X)$ eventually (checker §F: $j>L(N_j)$ for $6\le j\le10$). This gives a second, quantitative proof that no admissible $D$ serves $C_\gamma$.

**Kept separate from LS-14.** LS-14 is about one point $x_*$ with a cost of $L(X)-O_D(1)$. Theorem 3.4 is about an uncountable compact set with a cost of $\log_3\log_2X-O_D(1)$, and its witness $y_D$ depends on $D$. Neither implies the other. By LS-12, every **countable** subset of $C_\gamma$ is served by an admissible $D$. So the $\log\log$ cost comes from the uncountably many witnesses. A lower bound against the whole set says nothing about the optimal cost for $0\in C_\gamma$ (§5.1). **Open:** whether any $D$, of any density, serves $C_\gamma$, and the true order of the minimal cost.

**Dependence.** The budget enters only through Lemma 3.1. The construction uses only $a_m\ge0$ with $\sum_{m>B}a_m\le3^{-B}$: replace $a_m$ by any coefficients $c_m\ge0$ with this tail. Termination is inessential. With $\delta'_{N,m}=3^{-A}\{3^Aa_m\}$ (a nonterminating rational), the same proof runs with $e=0$, because $\delta'<3^{-A}$ keeps the ratio and the bound on $F$. With a slow tail such as $c_m=1/m^2$, $E$ is of order $1/B$ and the cancellation fails, so no refutation is claimed there.

## 4. Positive results on the same leading scale

### 4.1 B3: square positions

**Theorem 4.1** (*Paper proof from Kernel-verified LS-12*). Let $D$ be the admissible set given by `Phase75Normal.all_words` for the constant list $X_i=0$, so $x=-U(D)$ is normal in every base divisible by $3$. For every $s\in\{0,1\}^{\mathbb N}$ and $y=\sum_ks_k3^{-k^2}$, the number $y-U(D)=x+y$ is normal in base $3$, hence in every base $3^t$ (Maxfield).

*Proof.* Fix $h\ge1$ and an integer $H\ne0$. For $n\ge0$, the terms with $k^2\le n$ are integers after multiplying by $3^n$. If no square lies in $(n,n+h]$, then
$$
\lVert3^ny\rVert\le\sum_{k^2\ge n+h+1}3^{n-k^2}\le3^{-h-1}\bigl(1+3^{-3}+3^{-8}+\cdots\bigr)<3^{-h},
$$
since consecutive squares beyond $1$ differ by at least $3$. Call such $n$ good. Among $n<N$, the bad starts lie within $h$ of one of at most $\sqrt{N+h}$ squares, so there are at most $h\sqrt{N+h}$ of them. Using $|e(u+v)-e(u)|\le2\pi\lVert v\rVert$ for good $n$ and $2$ for bad $n$,
$$
\Bigl|\frac1N\sum_{n<N}e\bigl(H3^n(x+y)\bigr)\Bigr|\le\Bigl|\frac1N\sum_{n<N}e(H3^nx)\Bigr|+2\pi|H|3^{-h}+\frac{2h\sqrt{N+h}}N .
$$
Let $N\to\infty$ with $h$ fixed. The first term tends to $0$ by Weyl for $x$, and the last also tends to $0$. Then let $h\to\infty$. Weyl's criterion gives normality of $x+y$. The bound is uniform in $s$. No digitwise addition is used: the circular distance absorbs every carry and borrow. $\square$

Checker §E verifies the bad-start count for $N\le2000$, $h\le6$, and the tail bound for $n<300$, $h\le6$.

### 4.2 B3′: a digit-mass criterion

**Lemma 4.2** (*Paper proof*). Let $\mathcal Z=\{y\in\mathbb R:\ X^{-1}\sum_{n<X}\lVert3^ny\rVert\to0\}$. If $x$ is normal in base $3$ and $y\in\mathbb Q+\mathcal Z$, then $x+y$ is normal in base $3$. $\mathcal Z$ is an additive group, closed under $y\mapsto-y$.

*Proof.* For $y\in\mathcal Z$: $\bigl|\frac1N\sum_{n<N}(e(H3^n(x+y))-e(H3^nx))\bigr|\le\frac{2\pi|H|}N\sum_{n<N}\lVert3^ny\rVert\to0$, then apply Weyl. A rational translate preserves normality ([Phase 75 Lemma 2](../../phase75/Results.md#1-conventions)). The group property follows from $\lVert u+v\rVert\le\lVert u\rVert+\lVert v\rVert$. $\square$

**Theorem 4.3** (*Paper proof*). Let $\mu:\{1,2,\dots\}\to\{0,1,2,\dots\}$ with $M(X)=\sum_{p\le X}\mu(p)=o(X)$. Then $Y_\mu=\{\sum_p\nu(p)3^{-p}:\nu(p)\in\mathbb Z,\ 0\le\nu\le\mu\}\subseteq\mathcal Z$. Consequently the single $D$ of Theorem 4.1 makes $y-U(D)$ normal in base $3$ for **every** $y$ in **every** set $C\subseteq\mathbb Q+\mathcal Z$. This includes every $C_\gamma$ whose coefficients are $\gamma_k=\sum_pc_{k,p}3^{-p}$ with $c_{k,p}\in\mathbb Z_{\ge0}$ and digit mass $\mu(p)=\sum_kc_{k,p}$ satisfying $M(X)=o(X)$.

*Proof.* Put $R_n=\sum_{p>n}\mu(p)3^{n-p}$. Then $3^ny\equiv\sum_{p>n}\nu(p)3^{n-p}\in[0,R_n]\pmod1$, so $\lVert3^ny\rVert\le R_n$. Interchanging sums,
$$
\sum_{n<X}R_n=\sum_p\mu(p)\sum_{n<\min(p,X)}3^{n-p}\le\frac{M(X)}2+\frac12\sum_{p>X}\mu(p)3^{X-p}.
$$
Given $\varepsilon>0$, $\mu(p)\le M(p)\le\varepsilon p$ for $p\ge p_\varepsilon$. So for $X\ge p_\varepsilon$ the last sum is at most $\varepsilon\sum_{i\ge1}(X+i)3^{-i}=\varepsilon(X/2+3/4)$. Hence $X^{-1}\sum_{n<X}R_n\to0$. $\square$

**Corollary 4.4: support intervals** (*Paper proof*). Suppose $0\le\gamma_k<3^{1-f_k}$, $\gamma_k\in3^{-l_k}\mathbb Z$, and
$$
\sum_{k:\,f_k\le X}\bigl(\min(l_k,X)-f_k+1\bigr)=o(X).
$$
Then the digit mass satisfies $M(X)\le2\times$ this sum, and Theorem 4.3 applies. In particular, if $\gamma_k\le c\,3^{-k^2}$ and $\gamma_k$ terminates by $k^2+o(k)$, then $M(X)\le\sum_{k\le\sqrt X+O(1)}2(o(k)+O(1))=o(X)$. Overlapping intervals and carries are allowed: $\mu$ counts multiplicity, and the bound is on real numbers, not digits. This answers the packet's first classification target affirmatively.

**Small total digit mass, hostile tails.** No a priori bound on the last place is needed. For example, $\gamma_k=3^{-k^2}+3^{-(k^2+\ell_k)}$ with arbitrary $\ell_k$ has mass $2$ per coefficient, and $M(X)\le2\sqrt X+2$. Per-coefficient mass may even be unbounded if the total is $o(X)$. Checker §E illustrates the averaged identity and Markov's inequality on truncated masses (through position $2600$, $X=1500$) for squares, long tails $\ell_k=2^k$, and a carry fixture with $\gamma_k=3^{-k^2}+2\cdot3^{-q(k)}$, where $q(k)$ is the least power of $4$ that is at least $4k^2$. The carry fixture has multiplicity up to $17$ at one place. These are finite illustrations. The theorem is the proof.

**The criterion is sufficient, not necessary.** $y=1/2=0.111\ldots_3$ has digit-mass density $1$, yet $x+1/2$ is normal (Lemma 2). Rauzy (*Nombres normaux et processus déterministes*, Acta Arith. 29 (1976), 211–225; announced in Astérisque 24–25 (1975), 263–265) characterizes the $y$ with $x+y$ normal for **every** normal $x$ as the "deterministic" sequences. By Lemma 4.2 that class would contain $\mathbb Q+\mathcal Z$. The exact definition and theorem number were **not checked** against the text (the search located only the bibliographic record). Nothing here depends on it. If confirmed, it would extend Theorem 4.3 from $\mathbb Q+\mathcal Z$ to all deterministic $y$ with the same $D$. Lemma 4.2 is elementary and presumably classical, and no priority is claimed.

**Bases.** Theorems 4.1–4.3 give base $3$ and every base $3^t$. For an admissible base $b=3c$ with $c$ not a power of $3$, $\lVert b^ny\rVert$ is not controlled by ternary digit mass, and no claim is made.

### 4.3 What B2 breaks

By Lemma 4.2, LS-12 and B2 together **force** some $y_D\notin\mathbb Q+\mathcal Z$ for the LS-12 selector $D$. The mechanism is the digit mass of the B2 coefficients (checker §D). The digits of $3^A\delta_{N,5}$ at places $1..B-A$ are the first $B-A$ digits of $r/5$, which have period $4$ and digit sum $4$ per period. So
$$
M(B_j)\ge4\Bigl\lfloor\frac{B_j-A_j}4\Bigr\rfloor\ge\frac{B_j}2\quad(\text{checked }j\le7;\ \text{exact }M(4096)=13771),\qquad M(A_{j+1})<\frac{A_{j+1}}{1000}\quad(j\le6).
$$
In general $M(A_{j+1})/A_{j+1}\le(\sqrt5B+1+N(B-A)+N^2)/(5B^2)\to0$. So $\liminf M(X)/X=0<\tfrac12\le\limsup M(X)/X$. B2 satisfies the geometric ratio, termination of every coefficient, and upper box dimension $0$. It also has the same leading places $k^2$ as B3. **None of these substitutes for the density condition $M(X)=o(X)$, and the $\liminf$ version of that condition is false.**

**Minimal hypotheses for the generalization.** (i) *Effective tail / mass:* $M(X)=o(X)$. Removing it gives B2, and so does weakening it to $\liminf$. The nonterminating variant $\delta'$ of §3.6 also fails, so termination is neither necessary nor the operative hypothesis. (ii) *Spacing:* no separate spacing hypothesis is needed, because the mass condition implies it: $\#\{k:\text{first nonzero place of }\gamma_k\le X\}\le M(X)=o(X)$. Removing spacing therefore removes (i). For instance $\gamma_k=3^{-k}$ has $M(X)=X$, and $C_\gamma$ (ternary digits in $\{0,1\}$) has box dimension $\log2/\log3$, which takes it out of the class of Q79. No failure is claimed for that set.

## 5. After adjudication

### 5.1 The fixed zero background

$C=\{0\}$ has a positive answer at cost $L(X)$ (LS-12). The only proven lower bound for zero is that $d_D$ is unbounded: a finite $D$ gives a rational $U(D)$. A cofinite $D$ would give $\log2$ minus a rational, whose normality is open, so it is neither excluded nor available. Neither LS-14 (a different point $x_*$) nor Theorem 3.4 (a whole set, with $D$-dependent witnesses) bears on zero. The optimal cost for zero is **open**.

### 5.2 Budget versus Taylor coefficients

| Claim | Uses the budget | Uses the coefficients $a_m=2/(m3^m)$ |
|---|---|---|
| B1 | budget $o(X)$ (entropy, Prop. 2.2) | only $a_m\ge0$ with an exponential tail. Fails for $1/m^2$ (box dimension $1/3$). |
| B2 | only through infinitely many empty $(N_j,N_{j+1}]$. Refutes every $\beta$ with $\liminf_X(\beta(X)-\log_3\log_2X)=-\infty$ | only $a_m\ge0$ with $\sum_{m>B}a_m\le3^{-B}$. The $\delta$'s are built from the given coefficients, whatever they are. |
| B2-cost | none (any $D$) | as B2 |
| B3, B3′ | only through LS-12 | only through LS-12, which needs the actual series (`Phase75Normal.all_words`). The perturbation step (Lemma 4.2) is coefficient-free and applies to any normal $x$. |

### 5.3 The LS-22 residual image and an oscillating union

Let $\Psi=\{\sum_ks_kU(g_k)\}$ be the binary residual image of [Phase 78 Theorem 6.1](../../phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out). It is compact of upper box dimension $0$ (Prop. 6.2) and violates the ratio condition (Remark 6.3).

* $\Psi(s)=U(\bigcup_{s_k=1}g_k)$ and $U$ is injective. So $U(D)\in\Psi$ iff $D$ is a union of groups, and B1's mechanism defeats exactly those $D$, together with their finite modifications, whose difference is rational. Other admissible $D$, for instance any $D$ containing a column mark or part of a group of size at least $2$, are not reached.
* B2's mechanism needs coefficients designed after the scales. The $U(g_k)$ are fixed sums of actual Taylor terms, so it does not apply.
* Theorem 4.3 does not apply either. Already $U(\{5,7,9\})$ is a rational whose denominator has the prime factors $5$ and $7$, so $\lVert3^nU(\{5,7,9\})\rVert\ge1/35$ for all large $n$ and it is not in $\mathcal Z$. Lemma 2 still handles that single point, but an infinite union has digit mass of positive density between groups.
* **Q79 for $\Psi$ is open.** The input a positive answer needs is a Weyl bound for $U(E)-U(D)$ uniform over the uncountable family of group unions $E$, at every shell. Phase 78 Proposition 8.1 shows that it cannot be obtained by charging restrictions one at a time.
* The oscillating subsums are dense in $\Psi$ and not compact (Phase 78 §13), so they lie outside the compact class. Any $D$ serving $\Psi$ serves them. A refutation on $\Psi$ need not use an oscillating witness.

**Non-implications.** A hostile compact set alone does **not** refute the all-thin partition target $\mathcal T$. $\mathcal T$ fixes a countable translation list before a partition into thin classes. It asks about every nonempty proper union of classes and every admissible base. Its residual sums are produced by the partition rather than fixed in advance, and the translation order, disjointness and binary coefficients are all different from Q79's single subtraction. B1 and B2 refute Q79 and say nothing about $\mathcal T$, as Phase 78 §13 already disclaims any implication. [LS-21](../../../docs/results.md#ls-21) refutes $\mathcal T$ only for the partitions built by the LS-16 and LS-19 proofs, using infinite unions. It leaves the posted [LS-16](../../../docs/results.md#ls-16) theorem, which concerns finite forms, intact.

## 6. Evidence per claim

| Claim | Label | Location |
|---|---|---|
| Theorem 2.1, Props. 2.2–2.3 (B1) | Paper proof. Finite certificate for the constants, the 64 restrictions, $R(N)$ counts for $N\le200$ and the asymmetry inequalities | §2; checker §B |
| Lemma 3.1, Prop. 3.2, Lemma 3.3, B2 refutation | Paper proof. Finite certificate at $N=16$; exponent and modular checks at $N=4096$, $2^{36}$ and $j\le7$ | §3; checker §§A, C, D |
| Theorem 3.4 (cost) | Paper proof | §3.6; checker §F (finite values) |
| Theorem 4.1 (B3) | Paper proof using LS-12 (Kernel-verified, `Phase75Normal.all_words`) and Weyl's criterion (classical) | §4.1; checker §E |
| Lemma 4.2, Theorem 4.3, Cor. 4.4 (B3′) | Paper proof | §4.2; checker §E (illustrations) |
| Sharpness (§4.3) | Paper proof. Finite certificate for $M(4096)$ and the scale inequalities | checker §D |
| Rauzy characterization | External input, not checked against the text and **not used** | §4.2 |
| §5 statements | Paper proof (elementary) or Open as marked | §5 |

**Literature.** H. Weyl, *Math. Ann.* 77 (1916), 313–352: the equidistribution criterion, used in §4. J. E. Maxfield, *Pacific J. Math.* 3 (1953), 189–196: normality in base $b$ and base $b^k$, used for bases $3^t$. G. Rauzy, *Acta Arith.* 29 (1976), 211–225: context only, as stated. Phase 75 public preprint v1.4, Theorem C (= LS-14): compared in §3.6. T. Kamae, *Israel J. Math.* 16 (1973), 121–149: zero-entropy selection, context only and not used. No claim of novelty is made for Lemma 4.2.

## 7. Unresolved steps

1. The minimal cost of a selector serving the B2 set, and whether any $D$ at all serves it. Only the lower bound $\log_3\log_2X-O_D(1)$ is proved.
2. The optimal cost for the fixed background $0$.
3. Q79 for the LS-22 residual image $\Psi$ and for compact sets with positive upper digit-mass density but no built-in witnesses.
4. Whether Rauzy's deterministic class gives the full positive class with the LS-12 selector, and admissible bases that are not powers of $3$.
5. Lean targets suggested for Wave 3: the grid-to-digit run (Lemma 3.3), the cancellation inequality (Prop. 3.2) at a symbolic scale, and the averaged-tail perturbation (Lemma 4.2 with Theorem 4.3).

**Strongest objection.** B1 and B2 refute Q79 with sets built from the selector class or from the Taylor coefficients themselves, in effect pre-committed versions of BA-309. Q79 as posed has no hypothesis excluding them, so the refutations are valid. But the substantive question survives only in a repaired form that restricts the background's arithmetic. Theorem 4.3 gives one such repair (digit-mass density $0$) with a positive answer, and B2 shows the $\liminf$ version of it is false. The gap between them, positive upper mass density without built-in witnesses as for $\Psi$, is not decided.

**Next discriminating test.** Take the B2 scales but replace $\delta_{N,m}$ by a correction with digit-mass density $\to0$ that still cancels $a_m$ to precision $3^{-B'}$ for a smaller $B'=N^{2+\eta}$. Theorem 4.3 predicts success for the LS-12 selector exactly when the corrections' mass is $o(X)$. Such a family would locate the threshold between the two regimes.

## 8. Replay

From this folder, with Python 3 and the standard library only:

```sh
python3 -I -B checker.py > out.txt; echo $?      # 0
cmp out.txt expected_output.txt                   # no output
python3 -I -B -O checker.py | cmp - expected_output.txt
```

Every check is an explicit call, never `assert`, so the run with `-O` performs the same checks. The run takes about one second. On Windows a redirected stdout uses CRLF, so compare after normalizing line endings. The Hail replay record is in [§8.1](#81-hail-replay).

### 8.1 Hail replay

Recorded on 20 December 2026 on the Linux server Hail (x86_64, Python 3.14.4), streaming the files over SSH (nothing written on Hail):

```sh
git show HEAD:notes/phase79/Selection/checker.py | ssh -o BatchMode=yes hail 'python3 -I -B -'    > out1.txt; echo $?   # 0
git show HEAD:notes/phase79/Selection/checker.py | ssh -o BatchMode=yes hail 'python3 -I -B -O -' > out2.txt; echo $?   # 0
git show HEAD:notes/phase79/Selection/expected_output.txt | cmp - out1.txt                                         # no output
git show HEAD:notes/phase79/Selection/expected_output.txt | cmp - out2.txt                                         # no output
```

Both runs exited with status 0 and empty standard error, and both outputs are byte-identical to `expected_output.txt` (43 lines, LF endings, ending `ALL CHECKS PASSED`, 3559 checks). A local Windows run (Python 3.13) matches after removing carriage returns.

| File | SHA-256 |
|---|---|
| `checker.py` | `826f445476b51a283e95b867c225d7e345ef1192a5ef23a74e2a6e229f3ac90a` |
| `expected_output.txt` | `119eb0dd1ba4e1d81294d3aeb1df41476e552c1ae3cc11f1a17b7bea84c727e6` |
