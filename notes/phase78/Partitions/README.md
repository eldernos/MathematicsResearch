# Phase 78 · B · Can every class be thin for all proper unions?

*Wave 1 builder note, package B. Base commit `498a81b98052169757379039b8c4cbbb1c572985` (tree `fb57c6e372a263d0eba0d1f20bc1ebecb4afa7f4`). Revised in Wave 3 against the referee report [`reviews/phase78/B-review.md`](../../../reviews/phase78/B-review.md) (repair base `03b7da8db2a0f2c3351e84d781c49a79e55fe2d7`). Written with substantial AI assistance. Cross-model review is not independent human peer review. No benchmark status changes. Nothing here bears on the normality of $\log 2$ or on the all-ones diagonal.*

## 0. Summary

**The target stays open: neither it nor its negation is proved here.** The note proves the statements below, which sharpen where it can be decided. B1, B2 and B3(a) are statements about every partition. B3(b) concerns two particular constructions. B4 is an existence statement: for each prescribed list there is one partition with the stated properties. B5 concerns a probabilistic model, not partitions. All patterns are integer valued, all translations come from a list fixed before the partition, and every union $S$ is nonempty and proper.

| # | Claim | Evidence | Section |
|---|---|---|---|
| B1 | Any partition into thin classes has at least $\lceil\lfloor X\rfloor/2\rceil/\max(1,L(X))$ births (class minima) up to $X$. So $2^{\beta(X)}$ distinct binary restrictions are visible below $X$. | Paper proof (elementary) | [§3](#3-births-in-a-thin-partition) |
| B2 | **Steering obstruction (Theorem 4.2).** Let $(D_i)$ be *any* partition with at least two classes and $x$ any real. Fix $k\ge3$, and suppose the lattice cuts $kj$ served by births contain runs of length $r$ whose starts have upper density above $(1-3^{-k})^r$. Then some binary union $S$, nonempty and proper, makes $x+U(\bigcup_{i\in S}D_i)$ not normal in base $3^k$. | Paper proof; constants by Finite certificate | [§4](#4-a-steering-obstruction-for-arbitrary-partitions) |
| B3 | Consequences of B2. (a) A **binary form of LS-18**: in a partition, a chain of births of distinct classes with gaps at most an even $G$ gives a failing nonempty proper binary union in base $3^{G+2}$. (b) *Particular constructions:* the posted Theorem 3 partition and every partition produced by the proof of LS-19 fail the target, already at $x=0$: some nonempty proper binary union is not even simply normal in base $3^6=729$. (c) The obstruction of Phase 76 Proposition 12 is recovered. | Paper proof using the Kernel-verified facts (T) | [§4.3](#43-consequences) |
| B4 | **Growing-gap repair (Theorem 6.1).** For each prescribed countable translation list, infinite $R\subseteq\mathbb N$ and countable list of bounded integer patterns there is one partition into infinite thin classes with the normality, diagonal-selection and rational-identity conclusions of LS-19. Its extras $D_{j(k)}\setminus\mathrm{col}_{j(k)}=g_k$ are finite groups instead of LS-19's singletons. For $L(X)\ge3$ its births number at most $X/(2(L(X)-1))+\log_2X+2L(X)^2+2L(X)+2$. Hence B2 never applies to it, for any $k$ and $r$. The full binary residual image $\Psi(\{0,1\}^{\mathbb N})$ is a compact set of upper box dimension zero, in which the oscillating subsums form a dense subset. | Paper proof from the Kernel-verified facts (T) and the LS-19 proof | [§6](#6-a-thin-repair-whose-births-thin-out) |
| B5 | **No obstruction from the three size inequalities (Theorem 7.1).** Fix any set of births $m_1<m_2<\cdots$ (indexed by $t=1,2,\ldots$) of density zero and a countable translation list. For almost every choice of weights $w_t\in[a_{m_t},\tfrac{65}{64}a_{m_t}]$, every nonempty binary subsum plus every listed translation is normal in every integer base $b\ge2$. These weights satisfy the three size and birth inequalities that B2 uses. So no argument that uses only birth positions, those three inequalities and fixed listed translations can refute the target. | Paper proof | [§7](#7-sizes-alone-cannot-refute-the-target) |
| B6 | **Direct per-restriction charging fails (Proposition 8.1).** In a finite uniform space, events of total probability below one include fewer than $\lvert\Omega\rvert$ nonempty ones. The first two draws of the Phase 76 construction (widths 1 and 2, radii $32$ and $2^{32}$) have $\log_2\lvert\Omega\rvert<318+2\cdot32\cdot2^{33}<2^{40}$, while a thin partition has more than $2^{2^{16380}}$ binary restrictions at the first shell $M=2^{16384}$. Multiplying the Phase 76 per-test bound by that count gives more than $2^{2^{16380}-640}$, so Phase 76 Lemma 2 cannot be applied directly, one restriction at a time. | Paper proof; numbers by Finite certificate | [§8](#8-charging-the-patterns) |
| B7 | **Hostile example.** For the LS-19 partition with no marks below $X$, the union alternating along $J$ is a column form plus $\tfrac12\log2+\arctan(1/3)$ up to tails. With the actual marks the exact residual is $\tfrac12(\ell-U(\mathrm{pool}))$ plus a sign-twisted series. Its normality is not decided. | Exact series identity; Finite certificate (certified intervals) | [§5.2](#52-the-alternating-pattern-on-j) |

**Boundary of the method.** B2 and B5 together give a dichotomy in the model that uses only the three size inequalities. Births satisfying the strict run-density hypothesis (H$_{k,r}$) of §4.2 for some $k,r$ are obstructed (B2). Births of density zero cannot be obstructed by any argument that uses only birth positions, the three inequalities and fixed listed translations (B5). Births of positive density for which (H$_{k,r}$) fails for every $k$ and $r$ fall in neither case. A thin partition can always be arranged to have births of density zero (B4, and the tower-block partition of §3). A universal negative answer would therefore need more of the arithmetic of the actual class sums than these inequalities. A positive answer cannot come from applying the Phase 76 second-moment bound directly to each binary restriction (B6). Other routes, such as grouping restrictions or a deterministic mechanism, are not excluded. The Phase 79 question in §13 is a separate fixed-background test.

## 1. Setting and conventions

$\mathcal O$ is the set of positive odd integers. For $m\in\mathcal O$, $a_m=2/(m3^m)$, and for $D\subseteq\mathcal O$, $U(D)=\sum_{m\in D}a_m$, so $U(\mathcal O)=\log2=:\ell$. $T_0=1$, $T_{j+1}=2^{T_j}$, and $L(X)=\min\{j:X\le T_j\}$ for real $X\ge1$: the binary iteration of LS-12. $d_D(X)=\#\{m\in D:m\le X\}$. A set $D$ is **thin** if $d_D(X)\le\max(1,L(X))$ for all $X\ge1$. Small values: $L(1)=0$, $L(X)=1$ on $(1,2]$, $2$ on $(2,4]$, $3$ on $(4,16]$, $4$ on $(16,65536]$, $5$ on $(65536,2^{65536}]$.

A **partition** is a sequence $(D_i)_{i\in\mathbb N}$ of pairwise disjoint nonempty sets with union $\mathcal O$. The target asks for infinite classes. Theorem 4.2 does not need them. For $S\subseteq\mathbb N$ put $E_S=\bigcup_{i\in S}D_i$. The **birth** of a class is $\min D_i$, and $\mathcal B$ is the set of births. $\beta(X)=\#(\mathcal B\cap[1,X])$ is the number of classes meeting $[1,X]$. An **admissible base** is an integer $b\ge3$ with $3\mid b$. A real $y$ is **normal in base $b$** if every word of length $r\ge1$ occurs among the overlapping digit positions of $\{y\}$ with limiting frequency $b^{-r}$. By Weyl's criterion this is equivalent to $N^{-1}\sum_{n<N}e(hb^ny)\to0$ for every integer $h\ne0$, where $e(t)=e^{2\pi it}$.

**Target ($\mathcal T$).** For every countable $\mathcal X\subset\mathbb R$ with $0\in\mathcal X$ there is one partition of $\mathcal O$ into infinitely many infinite thin classes such that, for every nonempty proper $S\subset\mathbb N$, every $x\in\mathcal X$ and every admissible $b$, the number $x+U(E_S)$ is normal in base $b$. The quantifiers run in this order: list, then partition, then $S$, $x$ and $b$. The set $S$ may be noncomputable and chosen after the partition. The translation must come from the list, as [BA-309](../../../docs/barriers.md#ba-309) requires.

**Two size facts used throughout.** For odd $m$ and $i\ge1$ we have $a_{m+2i}\le9^{-i}a_m$. So the odd indices beyond $m$ contribute at most $a_m\sum_{i\ge1}9^{-i}=a_m/8$. Consequently, if $w(m)$ is the sum of the class born at $m$, then

$$
a_m\le w(m)\le\tfrac98a_m,\qquad\sum_{\text{classes born after }m}U(D_i)\le\tfrac18a_m,\tag{1.1}
$$

because all members of classes born after $m$ exceed $m$. Section A of the checker verifies these constants exactly.

## 2. Task 1: the prior results against the target

| Result | One partition gives | Classes thin? | Patterns covered | Translations | What blocks $\mathcal T$ |
|---|---|---|---|---|---|
| [LS-15](../../../docs/results.md#ls-15), posted Thms 1–2 ([source](../../../papers/public-2612/normal-partitions/source/partition.txt) pp. 1–6; [Phase 76 §2](../../phase76/Results.md#2-theorem-1-one-partition-for-all-unions-and-all-bounded-patterns)) | all bounded nonconstant integer patterns, hence **every** nonempty proper union, arbitrary $S$ | classes $i\ge1$ satisfy $d\le L(X)$; **class 0 does not** (it holds every unselected odd integer, a set of relative density one among the odd integers) | arbitrary nonempty proper unions | prescribed list $\ni0$ with monotone divergent overhead, enlarged by $\mathbb Z\ell$ | class 0 is not thin |
| [LS-16](../../../docs/results.md#ls-16), posted Thm 3 ([Phase 76 §3](../../phase76/Results.md#3-theorem-2-a-second-partition-with-every-class-thin)) | nonzero **finite** integer forms | all, $\max(1,L)$ | finite forms only | list $+\,\mathbb Q$ | infinite unions are not covered; they fail (Cor. 4.4) |
| [LS-18](../../../docs/results.md#ls-18) ([Phase 76 §7.2](../../phase76/Results.md#72-bounded-gaps-between-births)) | obstruction: a chain of births with gaps $\le G$ yields a **signed** pattern bounded by $2(1+G)3^G$, nonnormal in every base | any | — | every real | signed coefficients; a binary form is Cor. 4.3 |
| [LS-19](../../../docs/results.md#ls-19) ([Phase 77 §4](../../phase77/Results.md#4-repairing-a-thin-partition), [Phase77Repair.repair](../../../NormalityChecker/Phase77Repair.lean)) | a prescribed countable list of bounded integer patterns, and every bounded nonconstant integer pattern **eventually constant along $J$** (arbitrary off $J$) | all, $\max(1,L)$ | prescribed countable lists and eventually constant restrictions | prescribed list $+\,\mathbb Z\ell+\mathbb Q$ | patterns oscillating on $J$; some binary union fails (Cor. 4.4) |
| Target $\mathcal T$ | every nonempty proper binary union | all | arbitrary nonempty proper unions | prescribed list $\ni0$ | open |

**The posted partitions and LS-19 are alternatives.** LS-15 keeps every union and gives up thinness of one class. LS-16 and LS-19 keep thinness and lose infinite unions. Corollary 4.4 shows the loss is real: the constructions behind LS-16 and LS-19 fail $\mathcal T$, not merely its proof.

**Role of the residual.** In LS-15 the residual $D_0$ is one class. A pattern $c$ meets it through the single number $c_0$, and $c_0W_0=c_0(\ell-\sum_{i\ge1}W_i)$ folds into the background $x+c_0\ell$ ([Phase 76 §2.1](../../phase76/Results.md#21-reduction)). So the tests at stage $j$ range over finitely many vectors on the labels $1,\dots,K_{j+1}$. In LS-16 and LS-19 the residual is split, at most one element per class: in LS-16 the odd integer $2i+1$ goes to class $i$ **only if it is residual** (not a column mark; `Phase76Partition.B`), and in LS-19 $\mathrm{rep}(n)$ goes to class $j(n)$. The infinite set $J=\{j(0)<j(1)<\cdots\}\subseteq R$ is chosen by diagonalization *before* the columns, so that each listed pattern is eventually constant on $J$. For such patterns the residual contributes $a\,U(\mathrm{Res})$ plus a finite rational sum ([Phase 77 Thm 4.1(5)](../../phase77/Results.md#theorem-41-single-repair)). Section 5.1 locates the term that breaks.

**Kinds of statement, kept apart.** *Finite forms*: LS-16. *Prescribed countable lists*: LS-19 Cor. 4.2(1)–(2) and Cor. 4.3, including all computable unions. *Eventually constant restrictions*: LS-19 Thm 4.1(7), for nonconstant bounded integer patterns, including every nonempty set of odd labels when $R$ is the even labels. *Arbitrary nonempty proper unions*: only LS-15, with the non-thin class 0. In every case the translations come from a list prescribed before the partition, and the excluded unions $S=\varnothing$ and $S=\mathbb N$ stay excluded.


## 3. Births in a thin partition

**Lemma 3.1** (*Paper proof*). Let $(D_i)$ be a partition of $\mathcal O$ into thin classes. For every real $X\ge1$,

$$
\beta(X)\ \ge\ \frac{\lceil\lfloor X\rfloor/2\rceil}{\max(1,L(X))}.
$$

*Proof.* $[1,X]$ contains $\lceil\lfloor X\rfloor/2\rceil$ odd integers. Each lies in a class that meets $[1,X]$, and each such class has at most $\max(1,L(X))$ of them. $\square$

**Lemma 3.2** (*Paper proof*). The $2^{\beta(X)}$ choices of $S$ restricted to the classes born $\le X$ give $2^{\beta(X)}$ distinct sets $E_S\cap[1,X]$ and $2^{\beta(X)}$ distinct partial sums $\sum_{m\in E_S,\,m\le X}a_m$.

*Proof.* Two choices differ at some class, and its birth $m\le X$ lies in one set and not the other. At the least $m$ where the two sets differ, the difference of the partial sums is at least $a_m-\sum_{m'>m}a_{m'}\ge\tfrac78a_m>0$ by (1.1). $\square$

So an argument that controls the shell $[M,2M)$ separately for every binary restriction faces at least $2^{\beta(2M)}\ge2^{M/L(2M)}$ distinct partial sums. Each restriction extends to a nonempty proper union, for example by including one unseen class and excluding another. Section 8 uses this count only for direct per-restriction charging.

**Example 3.3: the tower-block partition** (*Paper proof*; checker §D through $X=200001$). Take the odd integers of each tower range $(T_{\rho-1},T_\rho]$ in increasing order, with range $0$ being $\{1\}$. Range $1=(1,2]$ contains no odd integer. From range $2$ on, first give one each to the classes already created, in order of creation. Cut the rest into consecutive blocks of $\max(1,\rho)$, each block opening a new class. For $\rho\ge2$ range $\rho$ has $(T_\rho-T_{\rho-1})/2\ge T_{\rho-1}/2$ odd sites, and at most $T_{\rho-1}/2$ classes exist before it, so every earlier class receives its site. A class opened in range $\rho$ has at most $\max(1,\rho)$ members there and gains exactly one in each later range of index at least $2$, so its count through $X$ is at most $\max(1,L(X))$. The class of $1$ has $1$ member at $X=1$ and $L(X)$ members for $L(X)\ge1$. Every class is infinite. In range $\rho$, after an initial stretch whose length in sites is twice the number of earlier classes, births are exactly $2\rho$ apart until the last, possibly short, block. For $L(X)\ge3$, births in ranges up to $L(X)-2$ number at most $T_{L(X)-2}<\log_2X$, and later blocks contribute at most $(X+1)/(2(L(X)-1))+2$ births through $X$. Hence $\beta(X)/X\to0$, while $\beta(X)\ge\lceil\lfloor X\rfloor/2\rceil/\max(1,L(X))$ by Lemma 3.1. The class of $1$ is

$$
D_0=\{1,\,3,\,5,\,17,\,65537,\,2^{65536}+1,\dots\}=\{1,F_0\}\cup\{F_{T_i}:i\ge0\},\qquad F_n=2^{2^n}+1 .
$$

For this partition, $\mathcal T$ already demands normality of $\tfrac23+\sum 2/(F3^F)$ over these Fermat numbers. That is a sparse-series question of Korobov and Bailey–Crandall type which current tools do not settle. The example is a stress test for obstructions (§9), not a candidate for $\mathcal T$.

## 4. A steering obstruction for arbitrary partitions

### 4.1 The two-arc lemma

**Lemma 4.1** (*Paper proof*; constants checked exactly in checker §A). Let $k\ge3$, $y_0\in\mathbb R$ and

$$
\frac{6}{5\cdot3^k}<\alpha\le\frac29,\qquad \alpha\le\Delta\le\tfrac98\alpha,\qquad 0\le T_0\le\tfrac{65}{512}\alpha .
$$

Then for $\varepsilon=0$ or for $\varepsilon=1$, the fractional part $\{y_0+\varepsilon\Delta+\tau\}$ avoids $[0,3^{-k})$ for **every** $\tau\in[0,T_0]$.

*Proof.* Suppose both choices fail: $p=\{y_0+\tau_1\}$ and $q=\{y_0+\Delta+\tau_2\}$ both lie in $[0,3^{-k})$. Then $q-p\equiv v\pmod1$ with $v=\Delta+\tau_2-\tau_1\in[\alpha-T_0,\tfrac98\alpha+T_0]$. Now

$$
v\ \ge\ \tfrac{447}{512}\alpha\ >\ \tfrac{447}{512}\cdot\tfrac{6}{5}\,3^{-k}\ >\ 1.047\cdot3^{-k},\qquad v\ \le\ \tfrac{641}{512}\cdot\tfrac29\ <\ 0.279 .
$$

Since $|q-p|<3^{-k}$, the integer $v-(q-p)$ lies strictly between $0$ and $0.279+3^{-k}<1$. This is impossible. $\square$

The constant $6/5$ matters. With $1$ in its place, $v$ can fall below $3^{-k}$ when $T_0=\tfrac{65}{512}\alpha$ (checker §A, negative control). A birth below its window can also leave both options with digit $0$ (checker §C, negative control 1). The extra room $65/512$ over the $64/512=1/8$ of (1.1) lets the same lemma serve the model weights of §7.

### 4.2 The theorem

Say that a birth $m$ **serves** the cut $n$ (for block length $k$) if

$$
\frac{6}{5\cdot3^k}<3^na_m\le\frac29,\qquad\text{equivalently}\qquad m\,3^{m+1}<5\cdot3^{k+n}\ \text{ and }\ 9\cdot3^n\le m\,3^m .\tag{4.1}
$$

The upper and lower ends of this window differ by the factor $5\cdot3^k/27<3^k$, so each birth serves at most one lattice cut $kj$. If $m$ serves $kj$ and $m'$ serves $k(j+1)$, then $m'>m$, because $3^{k(j+1)}a_m>6/5>2/9$. In the variable $e(m)=m+\log_3(m/2)$ we have $3^na_m=3^{n-e(m)}$, and (4.1) says $e(m)\in[\,n+\log_3\tfrac92,\ n+k-\log_3\tfrac65)$. This is an interval of length $k-\log_3\tfrac{27}{5}=k-1.535\ldots$. Consecutive odd $m$ have $e$-spacing in $(2,\,2+2/(m\ln3))$. Let

$$
U_k=\{\,j\ge1:\ \text{some birth serves the cut }kj\,\}.
$$

**Theorem 4.2** (*Paper proof*). Let $(D_i)$ be any partition of $\mathcal O$ into nonempty sets, with at least two classes. Fix $k\ge3$, put $B=3^k$, and suppose that for some $r\ge1$

$$
\limsup_{J\to\infty}\ \frac1J\,\#\{1\le j\le J:\ j,\,j+1,\dots,j+r-1\in U_k\}\ >\ \Big(1-\frac1B\Big)^r .\tag{H$_{k,r}$}
$$

Then for every real $x$ and any two labels $i_1\ne i_2$ there is $S\subset\mathbb N$ with $i_1\in S$ and $i_2\notin S$ such that $x+U(E_S)$ is **not normal in base $B$**. More precisely, its base-$B$ digit $d_{j+1}$ is nonzero for all but finitely many $j\in U_k$. Moreover $S$ may be prescribed arbitrarily on every class other than $i_1,i_2$ whose birth is not one of the selected births below.

*Proof.* For each $j\in U_k$ choose a birth $m(j)$ serving $kj$ that is not the birth of $i_1$ or $i_2$. Any rule will do, for example the least such birth. At most two $j$ lose all candidates this way. Since a birth serving a later cut is larger, the map $j\mapsto m(j)$ is strictly increasing for every choice rule. Decide the classes one at a time in increasing order of their births. Put $i_1$ in and $i_2$ out. At a birth that is not some $m(j)$, decide as prescribed, or exclude. At $m=m(j)$ put $n=kj$. Let

$$
y_0=3^n\Big(x+\sum_{i\text{ decided},\,i\in S}U(D_i)\Big),\qquad\alpha=3^na_m,\qquad\Delta=3^nw(m),
$$

where $T_0=3^n\cdot(\text{total of the classes born after }m)$. Only finitely many classes have been decided, and each enters $y_0$ with all of its members. By (1.1) and (4.1), Lemma 4.1 applies. Choose the option $\varepsilon$ it provides: include the class born at $m$ if $\varepsilon=1$. Every later decision adds some $\tau\in[0,T_0]$ to $3^n$ times the final value. Hence $\{B^j(x+U(E_S))\}=\{3^n(x+U(E_S))\}\notin[0,1/B)$, that is $d_{j+1}\ne0$. This holds simultaneously for all $j\in U_k$ with at most two exceptions.

If $x+U(E_S)$ were normal in base $B$, then the frequency of positions $j$ at which the next $r$ digits are all nonzero would be $(1-1/B)^r$. This is the total frequency of the $(B-1)^r$ words of length $r$ with no zero digit. But every start $j$ of an $r$-run in $U_k$, apart from finitely many, is such a position. So their upper density is at most $(1-1/B)^r$, contradicting (H$_{k,r}$). $\square$

**Scope.** The theorem uses only three facts about the classes: $w(m)\ge a_m$, $w(m)\le\tfrac98a_m$, and a total of at most $\tfrac{65}{512}a_m$ for the classes born after $m$. Thinness and infinitude are not used. The translation is arbitrary, so with $x=0$ it never relies on a translation chosen after the partition. Only the union is chosen after the partition, which $\mathcal T$ allows.

### 4.3 Consequences

**Corollary 4.3: binary LS-18** (*Paper proof*; window coverage checked for $j\in[4,420)$ in checker §B). Let $(D_i)$ be a partition of $\mathcal O$. Suppose some births $m_1<m_2<\cdots$ of distinct classes satisfy $m_{t+1}-m_t\le G$ for all $t$, with $G\ge2$ even. (Gaps between odd integers are even, so an odd bound may be rounded down to the even $G-1$.) Then for every real $x$ there is a nonempty proper binary $S$ such that $x+U(E_S)$ is not normal in base $3^{G+2}$.

*Proof.* Take $k=G+2$. The window (4.1) in the variable $e$ is left closed and right open, of length $k-\log_3\tfrac{27}5=G+\log_3\tfrac53=G+0.465\ldots$. Two consecutive chain members $m<m'$ with $m\ge2G$ have
$$
e(m')-e(m)\le G+\log_3\bigl(1+G/m\bigr)\le G+\log_3\tfrac32<G+\log_3\tfrac53 .
$$
So once the chain has entered the range $m\ge2G$, the first chain member at or above the left endpoint of a late window lies inside it. Hence every late window contains a chain element, $U_k$ is cofinite and (H$_{k,1}$) holds. Theorem 4.2 then gives the union; the chain may discard an initial segment, so the two reserved labels can be taken off the chain. $\square$

The gap hypothesis is kept as in LS-18, the coefficients become $0$ and $1$, and the price is one admissible base $3^{G+2}$ instead of every base. Non-normality in base $3$ follows from the classical equivalence of normality in bases $b$ and $b^k$ (Maxfield 1953). That step is not needed for $\mathcal T$.

**Corollary 4.4: the thin constructions of Phases 76–77 fail $\mathcal T$** (*Paper proof*, using only the Kernel-verified facts (T) of [Phase 77 §4](../../phase77/Results.md#input-from-the-thin-partition-construction)). Let $(D_l)$ be any partition produced by the proof of LS-19 ([Phase 77 Theorem 4.1](../../phase77/Results.md#theorem-41-single-repair); `Phase77Repair.repair`), with any columns satisfying (T), any $J$, and $\mathrm{rep}$ the increasing enumeration of the residual. Or let $(B_i)$ be the posted Theorem 3 partition (`Phase76Thin.finite_forms`, [Phase 76 §3](../../phase76/Results.md#3-theorem-2-a-second-partition-with-every-class-thin)). Then (H$_{6,1}$) holds with density one. So for every real $x$, in particular $x=0$, some nonempty proper binary union $E$ makes $x+U(E)$ not normal in base $729$; indeed the digit $0$ has frequency zero, so $x+U(E)$ is not even simply normal in base $729$.

*Proof for LS-19.* `Phase77Repair.lean` (lines 104–115, 127–154, 389–412) gives increasing $j$, the increasing enumeration $\mathrm{rep}$ of the residual and one extra per selected label. (i) *Residual elements are eventually births.* By (T)(2) a column $l$ starts above $T_{l+1}$, and $j(n)\ge n$ because $j$ is strictly increasing. The union of the columns has at most $L(X)^2$ elements up to $X$ ([Phase 77 §4](../../phase77/Results.md#theorem-41-single-repair), "The residual"). For $u=\mathrm{rep}(n)$ this gives $(u+1)/2=n+1+\#(\mathrm{pool}\cap[1,u])\le n+1+L(u)^2$. Since $L(u)^2=o(u)$, $u\sim2n$, so eventually $u<4n<T_{n+1}\le T_{j(n)+1}<\min\mathrm{col}_{j(n)}$. Hence $\mathrm{rep}(n)$ is the minimum of $D_{j(n)}$. (ii) *Almost every window holds a residual element.* For $j\ge3$ each $k=6$ window contains at least two consecutive odd integers: the $e$-length is $4.465$, consecutive odd integers have $e$-spacing below $2+2/(m\ln3)$, and checker §B verifies $3\le j<520$ exactly. A window with no residual element consists of column elements. The windows are disjoint, so at most $L(7J)^2+O(1)=o(J)$ of the first $J$ windows lack a residual birth. This needs no bound on gaps between residual elements. Thus $U_6$ has density $1>(1-1/729)^1$. *For LS-16* the same argument applies to the residual odd integers. A residual $2i+1$ is attached to $B_i$ (`Phase76Partition.B`) and is its minimum, because every mark of column $i$ comes from a stage $s\ge i$ and exceeds $T_{s+1}>2s+1\ge2i+1$. Marks are excluded, and they number at most $L(X)^2$ below $X$, so again density one of the windows hold a residual birth. $\square$

Choose only residual births as the $m(j)$: by (ii) the cuts that keep a candidate still have density $1$. Then the classes born at column marks are never selected, which includes every label outside $J$. Moreover, density-one many windows contain at least two residual births, and only one is selected, so infinitely many residual classes also stay free even when $J$ has finite complement. Taking $S$ arbitrary on the free classes gives uncountably many failing binary unions. This refutes $\mathcal T$ for these two constructions only. Their own existence theorems (LS-16, LS-19) are untouched, and no translation chosen after the partition is used.

Phase 76 §7.3 (Proposition 12) had asserted the LS-16 case as a paper proof with $k=12$. That proposition is a special case of Theorem 4.2 in which births are $G$-dense on intervals $[A,B]$ with $B-A\ge\delta B$. Trim $O_G(\log B)$ sites at both ends of each interval to absorb $e(m)-m=\log_3(m/2)$. Then every $U_{G+2}$-cut in the trimmed interval is served, and for each fixed $r$ the run starts have **upper** density at least $\delta$; the limiting density need not exist. One chooses $r$ with $(1-3^{-G-2})^r<\delta$. To recover Proposition 12's stronger conclusion, failure of simple normality, use the proportional zero-free stretches of digit positions directly: if the count of zero digits among the first $N$ were $N/3^k+o(N)$, subtracting the counts at the two ends of a stretch of proportional length would give a positive number of zeros inside it.

**Consistency control.** In the LS-15 partition the births are $1$ and the first marks of the positive classes. By `width` $\le s+1$ and `stage_cut` (`Phase76Partition.lean` 19, 158–173), the marks up to $X$ come from stages $s\le L(X)-2$, at most $s+1$ per stage, so there are $O(L(X)^2)$ of them and at most $1+L(X)^2$ births up to $X$, a density of zero. Each served $j$ uses its own birth, so $U_k$ has density zero and (H$_{k,r}$) fails for all $k,r$. This agrees with the kernel-verified LS-15, which makes every nonempty proper union normal.

**Remark 4.5: what steering cannot reach.** Steering fixes at most one base-$3^k$ digit per birth. When $\beta(X)=o(X)$ the steered positions have density zero and say nothing about frequencies. Letting $k$ grow does not help. In the tower-block and growing-gap partitions, births are exactly $2\rho$ apart along each stretch of full blocks or full groups of range $\rho$, so $k=2\rho+2$ makes every cut whose window is bracketed inside such a stretch in the shifted coordinate $e$ usable (after trimming the endpoint shift $e(m)-m=\log_3(m/2)$ as in §4.3). These stretches do not fill the whole range: old classes or early capped groups occupy its start, column marks interrupt it, and a closing block or group at its end can be short (Remark 6.3). Checker §D shows this for $\rho=5$, $k=12$ on the tested interior interval $5835\le j<16663$. But the forbidden event "a zero base-$3^k$ digit" has measure $3^{-k}\to0$, and a single fixed $k$ is defeated as $\rho\to\infty$. Births of positive density for which (H$_{k,r}$) fails for every $k$ and $r$ are not covered.
 The selection theorems of Kamae and Weiss for completely deterministic sets of positive density might reach that case. They are not used or checked here.

## 5. Task 2: the repair term, the alternating pattern, and a failed enlargement

### 5.1 The exact term

In [Phase 77 Theorem 4.1](../../phase77/Results.md#theorem-41-single-repair), with $D_l=\mathrm{col}_l\cup\{\mathrm{rep}(n):j(n)=l\}$, every bounded integer pattern $c$ gives

$$
\sum_lc_lU(D_l)=\sum_lc_lU(\mathrm{col}_l)+\sum_{n\ge0}c_{j(n)}\,a_{\mathrm{rep}(n)} .
$$

The repair needs the second series to equal $a\,U(\mathrm{Res})+q$ with $a\in\mathbb Z$ and $q\in\mathbb Q$. A **sufficient** condition is that the tail

$$
\mathcal R_c(a,N')=\sum_{n\ge N'}\bigl(c_{j(n)}-a\bigr)\,a_{\mathrm{rep}(n)}
$$

vanishes for some integer $a$ and some $N'$. In Lean `Phase77Repair.identity` (lines 276–290) assumes the stronger termwise condition `ha : ∀ n, N ≤ n → c (j n) = a` (which implies vanishing of the tail sum; note even two consecutive residual terms at $1$ and $3$ cancel with coefficients $1$ and $-27$), and its correction `repairError` is a finite sum over `range N`. Neither vanishing of the tail nor termwise eventual constancy is necessary for a rational correction. For example, every odd multiple of $3$ is residual, because marks are prime to $3$ (`Phase76Partition.mark_unit`). Put $V=U(\mathrm{Res})$ and $q=2^{-d}$, with $d\ge1$ larger than the exponent of $2$ in the reduced denominator of $V$ if $V$ is rational, and $d=1$ otherwise. The weights $v_i=a_{6i+3}$ satisfy $v_i/v_{i+1}\le3\cdot3^6=2187$ and $2187v_0>1$, so greedy division (or `Phase76Adversary.lean` 226–230) writes $q=\sum_ie_iv_i$ with integer digits $e_i\in[0,2187]$. Put $c_{j(n)}=e_i$ when $\mathrm{rep}(n)=6i+3$ and $c=0$ elsewhere. The residual series equals $q=0\cdot V+q$. If its tail vanished for some integer $a$, then $q-aV$ would be a finite integer combination of the $a_m$, a rational with odd denominator, which the choice of $d$ (or the irrationality of $V$, separating $a=0$ where $q=2^{-d}$ already has even denominator) excludes.

For binary $c$ that is not eventually constant on $J$, take $a=0$. The tail is the **residual subsum** $U(\mathrm{rep}(N_c))$ with $N_c=\{n\ge N':c_{j(n)}=1\}$, an infinite subsum of distinct terms. A single such oscillating binary pattern can still produce a residual sum in a list fixed before the columns (this does not assert rationality of a binary subsum). For instance, after the selection, let $c_{j(n)}=1$ exactly when $\mathrm{rep}(n)$ is an odd multiple of $3$. This pattern oscillates on $J$, because the pool has density zero and every odd multiple of $3$ is residual, yet its residual sum is $U(\{6i+3:i\ge0\})$, which a singleton list fixed in advance contains. What fails is a guarantee for **all** binary patterns from one countable list fixed before the columns. By the first-difference argument of Lemma 3.2, distinct sets $N_c$ give distinct residual subsums, so the oscillating patterns produce uncountably many values. Checker §E verifies the identity exactly on a truncated toy partition, with $q$ a sum over five groups. It also shows that for the alternating pattern the leftover is a subsum over all groups.

### 5.2 The alternating pattern on $J$

Let $c=1$ on $j(0),j(2),j(4),\dots$, $c=0$ on $j(1),j(3),\dots$, and $c=0$ off $J$. Then

$$
U(E_S)=\sum_{l\in S}U(\mathrm{col}_l)+U(\mathrm{rep}(2\mathbb N)).
$$

Suppose no column element lay below $X$. Then $\mathrm{rep}(n)=2n+1$ there, $\mathrm{rep}(2\mathbb N)$ would consist of the residues $1\bmod4$, and

$$
\sum_{m\equiv1\ (4)}\frac{2}{m3^m}=\operatorname{artanh}\tfrac13+\arctan\tfrac13=\tfrac12\log2+\arctan\tfrac13,
$$

by adding the series of $\operatorname{artanh}$ and $\arctan$ term by term: the sum doubles exactly the terms $m\equiv1\bmod4$, and $\operatorname{artanh}\tfrac13=\tfrac12\log2$. Checker §F confirms the identity to $10^{-150}$ with certified rational intervals, using the independent series $\log2=\sum1/(k2^k)$. The negative control is that residues $3\bmod4$ give $\tfrac12\log2-\arctan\tfrac13$. If marks are absent below $X$, the approximation by this series differs from the residual part only by the odd tail from $X$ on.

*Exact form with the actual marks.* Put $H(m)=\#\{u<m:u\in\mathrm{pool}\}$. A residual $m$ has rank $(m-1)/2-H(m)$, so the even-rank residual sum is
$$
U(\mathrm{rep}(2\mathbb N))=\frac{\ell-U(\mathrm{pool})}{2}+\sum_{m\in\mathrm{Res}}\frac{(-1)^{(m-1)/2+H(m)}}{m\,3^m},
$$
using $U(\mathrm{Res})=\ell-U(\mathrm{pool})$; the selected column form $\sum_{l\in S}U(\mathrm{col}_l)$ is added separately. With no marks this reduces to the display above. Each mark changes the parity of $H$ and so flips the signs of the $\arctan(1/3)$-type series on the following stretch. Whether this number belongs to any countable list selected before the columns, in particular the core list of LS-19, is **unproved**. Corollary 4.4 does not decide it, because its $S$ is adaptive and need not alternate. **Whether the alternating union is normal is not decided.** We record this as inconclusive. Corollary 4.4 shows only that some binary union fails.

### 5.3 A subset selected after the partition

For the LS-16 and LS-19 partitions, Corollary 4.4 gives such a subset explicitly: it is binary, proper and nonempty, works for $x=0$, and fails in base 729. For the partition of Theorem 6.1 the steering has nothing to act on (§6), and no conclusion is drawn.

### 5.4 An enlargement that fails, with its exact failing term

One idea for enlarging LS-19 is to fix the residual layout in advance, so that residual subsums for a countable family of $J$-patterns can join the core background list. Unchosen candidates of the menus must then be placed in residual classes $\lambda(u)$ fixed in advance. When candidate $u$ becomes the mark of label $l$, it leaves class $\lambda(u)$. In a binary pattern $c$ its coefficient becomes $c_l-c_{\lambda(u)}$. That coefficient **vanishes** whenever the two labels receive the same value. On such candidates the phase that the candidate contributes to the Gram estimate of [Phase 76 Lemma 2](../../phase76/Results.md#24-one-outcome-for-all-finite-tests) is zero, so that estimate cannot be applied to them as stated. For each $\lambda$ and each pool there is a binary pattern constant on $\{l\}\cup\lambda(\text{pool}_l)$. This shows only that the direct application of Lemma 2 fails for such a pattern on that pool. It is not a lower bound on the error: constancy on one finite pool need not persist for one fixed pattern across all pools, and another active label may still supply a phase. Relying on the background list instead requires one background for each residual assignment on the pool, that is $2^{\lvert\mathrm{im}\,\lambda\rvert}$ backgrounds, possibly fewer than $2^{\text{pool size}}$ when residual labels repeat. We record this as a failure of this particular route, not as a theorem about $\mathcal T$.


## 6. A thin repair whose births thin out

**Theorem 6.1** (*Paper proof*, using only the Kernel-verified facts (T) and the steps of the LS-19 proof). Let $\mathcal X$ be any countable list of reals, prescribed before the partition, $R\subseteq\mathbb N$ infinite, and $(C_n)$ any countable list of bounded integer patterns. There are a partition $(D_l)$ of $\mathcal O$ into infinite classes, finite nonempty sets $g_k$, and an infinite $J=\{j(0)<j(1)<\cdots\}\subseteq R$ with the following properties.

1. **Every class is thin**: $d_{D_l}(X)\le\max(1,L(X))$ for all $l$ and all $X\ge1$.
2. **Normality, diagonal selection and the rational identity of LS-19 hold, with finite extras.** These are the conclusions of LS-19 other than its singleton structural item (3) ([Phase 77](../../phase77/Results.md#theorem-41-single-repair) Thm 4.1(3), `Phase77Repair.lean` 393–395), which is replaced by (b).
   - (a) *Diagonal selection.* Every $C_n$ is eventually constant on $J$.
   - (b) *Structure.* $D_{j(k)}\setminus\mathrm{col}_{j(k)}=g_k$, a finite set, and $D_l=\mathrm{col}_l$ for $l\notin J$. For large full groups $g_k$ has many elements; for the actual staircase there are no marks through $16$, so the first groups are $\{1\},\{3\},\{5,7,9\}$.
   - (c) *Rational identity.* Every bounded integer pattern $c$ with $c_{j(k)}=a\in\mathbb Z$ for all large $k$ satisfies $\sum_lc_lU(D_l)=a\ell+\sum_l(c_l-a)U(\mathrm{col}_l)+q$ with $q\in\mathbb Q$.
   - (d) *Normality.* For such $c$ that are nonconstant, $x+q'+\sum_lc_lU(D_l)$ is normal in every admissible base, for every $x\in\mathcal X$ and $q'\in\mathbb Q$.
   - (e) In particular, if $R$ is the even labels, $x+U(E_S)$ is normal in every admissible base, for every $x\in\mathcal X$, for every nonempty set $S$ of odd labels and for every **nonempty proper** $S\subset\mathbb N$ such that $J\cap S$ is finite or cofinite **relative to $J$**. (The exclusions matter: $S=\varnothing$ gives $x$, and $S=\mathbb N$ gives $x+\ell$; for the list $\{0\}$ the latter would be the diagonal.)
3. **The births are as few as Lemma 3.1 allows, up to a factor $L/(L-1)$.** For $L(X)\ge3$,

$$
\frac{\lceil\lfloor X\rfloor/2\rceil}{L(X)}\ \le\ \beta(X)\ \le\ \frac{X}{2(L(X)-1)}+\log_2X+2L(X)^2+2L(X)+2 .
$$

4. For every $k\ge3$ and $r\ge1$, (H$_{k,r}$) fails, so Theorem 4.2 does not apply.

*Construction.* Take the columns $\mathrm{col}_l$ given by (T) for the enlarged list $\{x+z\ell+q\}$ (the Phase 76 staircase columns, `Phase76Partition.lean` 616) and the set $J$ of the LS-19 proof, whose diagonal selection (`Phase77Repair.lean` 104–111) does not depend on the columns. Let $\mathrm{Res}=\mathcal O\setminus\bigcup_l\mathrm{col}_l$. Scan $\mathrm{Res}$ upward and cut it into consecutive **groups** $g_0,g_1,\ldots$. Group $g_k$ takes the next $\min(\max(1,\rho),k+1)$ residual elements of the current tower range $\rho$, closing early if the range ends. Put $D_l=\mathrm{col}_l\cup g_k$ if $l=j(k)$, and $D_l=\mathrm{col}_l$ if $l\notin J$.

*Thinness.* We use the actual marks, not only the aggregate bound (T)(3). In `Phase76Partition.lean` (lines 28–30, 47–53, 158–173) column $l$ receives at most one mark per stage, namely `mark s l` at each stage $s$ with $l<\mathrm{width}(s)\le s+1$, so $s\ge l$; and a mark of stage $s$ that is at most $X$ satisfies $s+1<L(X)$ (`stage_cut`), that is $s\le L(X)-2$. So $d_{\mathrm{col}_l}(X)\le\#\{s:l\le s\le L(X)-2\}=\max(0,L(X)-1-l)$. The group of $l=j(k)$ is disjoint from all marks, lies in one range $\rho$ and has at most $\min(\max(1,\rho),k+1)\le\min(\max(1,\rho),l+1)$ elements, since $j(k)\ge k$. If one of its elements is at most $X$ then $\rho\le L(X)$, so through $X$ it contributes at most $\min(\max(1,\rho),l+1)\le\min(\max(1,L(X)),l+1)$. If $L(X)\le l+1$ the column contributes nothing, and the total is at most $\max(1,L(X))$. If $L(X)>l+1$ the total is at most $(l+1)+(L(X)-1-l)=L(X)$. The case $X=1$ is where $\max(1,\cdot)$ is needed (the bound $\min(\rho,l+1)$ would fail at $\rho=0$): the element $1$ is residual by (T)(2), $L(1)=0$, and the class $j(0)$ contains it.

*Partition and infinitude.* The groups are finite and exhaust $\mathrm{Res}$, which is infinite (its relative density among the odd integers is one); the columns partition the pool, and the columns are infinite by (T)(1), so every class is infinite.

*Identity and normality.* Each $g_k$ is finite, so $U(g_k)\in\mathbb Q$. Absolute convergence permits regrouping. If $c_{j(k)}=a$ for $k\ge N'$, then

$$
\sum_lc_lU(D_l)=\sum_lc_lU(\mathrm{col}_l)+\sum_kc_{j(k)}U(g_k)=a\ell+\sum_l(c_l-a)U(\mathrm{col}_l)+\sum_{k<N'}(c_{j(k)}-a)U(g_k).
$$

This uses $U(\mathrm{Res})=\ell-\sum_lU(\mathrm{col}_l)$. The last sum is rational. For nonconstant $c$, $c-a$ is bounded and nonzero somewhere, and `Phase76Union.exists_grid` (lines 50–60) and `Phase76Partition.normal` (lines 520–528), applied to the enlarged countable list $\{x+z\ell+q\}$, absorb the rational error and the shift $q'$. This is the normality mechanism of `Phase77Repair.lean` 360–378 ([Phase 77 Thm 4.1(7)](../../phase77/Results.md#theorem-41-single-repair)) with $\mathrm{rep}(n)$ replaced by $g_k$. For (e), the indicator of a nonempty proper $S$ with $J\cap S$ finite or cofinite relative to $J$ is a nonconstant binary pattern eventually equal to $0$ or $1$ on $J$; the odd-label case is Phase 77 Cor. 4.2 verbatim. No normality conclusion is claimed for patterns that oscillate on $J$.

*Births* (for $L=L(X)\ge3$). A class is born at the first element of its group or at a column mark, so $\beta(X)$ is at most the number of groups meeting $[1,X]$ plus the number of marks up to $X$. Marks: stages $s\le L-2$, at most $s+1$ each, so at most $L^2$. Groups starting in ranges up to $L-2$ start at distinct odd integers at most $T_{L-2}$, so there are at most $T_{L-2}=\log_2T_{L-1}<\log_2X$ of them. In ranges $L-1$ and $L$, the full groups have size $\rho\ge L-1$ and are disjoint, so those that lie inside $[1,X]$ number at most $(X+1)/(2(L-1))$. The remaining groups there are early capped groups, with $k+1<\rho\le L$, of which there are at most $L$ globally, and at most two other groups: the closing group of range $L-1$ and the last group of range $L$ that meets $[1,X]$. Hence
$$
\beta(X)\le\frac{X+1}{2(L-1)}+\log_2X+L^2+L+2\le\frac{X}{2(L-1)}+\log_2X+2L^2+2L+2 ,
$$
and $\beta(X)=o(X)$. The lower bound is Lemma 3.1. *(4):* every $j\in U_k$ uses its own birth $m$, and $e(m)<kj+k$ gives $m\le kj+k$, so $\#(U_k\cap[1,J])\le\beta(kJ+k)=o(J)$. The run starts then have density $0<(1-3^{-k})^r$ for every fixed $k$ and $r$. $\square$

**Finite check** (checker §D, through $X=200001$). The checker builds hostile fixture columns with consecutive odd marks: stage 0: $\{3\}$, stage 1: $\{5,7\}$, stage 2: $\{17,19,21\}$, stage 3: $\{65537,\dots,65543\}$. They satisfy the size condition $\text{mark}>T_{s+1}$ with one mark per label $l\le s$ per stage (checked explicitly), but not the arithmetic conditions of the actual Phase 76 marks. It confirms that every odd integer is assigned (coverage; uniqueness holds by construction), thinness at every $X$, the class of $1$ using the allowance $\max(1,0)$, and both bounds of item 3 at six values of $X$, the upper one in full with $\lfloor\log_2X\rfloor$. Beyond 70000 births are exactly $10=2L$ apart. With $k=6$ the run densities over complete run starts at cuts $6j$, $11668\le j<33326$, are $0.435$, $0.035$, $0$ and $0$, compared with $(1-3^{-6})^r\approx0.999$. For contrast, the LS-19 layout has every $k=6$ cut usable on the same window, both with $J$ avoiding the four visible column labels and with $J$ the odd labels (residual rank $n$ merged into label $2n+1$). These are finite measurements. Item 4 is an asymptotic statement proved above, not certified by the prefix.

**What Theorem 6.1 adds.** The same normality family as LS-19 is covered, with the same exclusions. It is not larger, and the structural extras are finite groups rather than singletons. But the partition now escapes every obstruction of Theorem 4.2 type, whereas every LS-19 construction falls to Corollary 4.4. For oscillating binary patterns on $J$ the leftover is the subsum $\Psi(s)=\sum_ks_kU(g_k)$, $s\in\{0,1\}^{\mathbb N}$.

**Proposition 6.2** (*Paper proof*). The set $\Psi(\{0,1\}^{\mathbb N})$ is compact and has upper box dimension zero.

*Proof.* $\Psi$ is continuous on the compact product space, since $|\Psi(s)-\Psi(s')|\le\sum_{k\ge K}U(g_k)\to0$ when $s,s'$ agree below $K$; so the image is compact. Let $K(X)$ be the number of groups whose first element is at most $X$. By the group count in the proof of item 3, $K(X)=o(X)$. Fix the bits on these groups: $2^{K(X)}$ choices. All other groups lie above $X$, and by (1.1) their total is at most $\tfrac98a_{m_0}\le3^{-\lfloor X\rfloor}$, where $m_0$ is the least odd integer above $X$. So $2^{K(X)}$ intervals of length $3^{-\lfloor X\rfloor}$ cover the set, and at scale $\varepsilon=3^{-n}$ the covering number $N(\varepsilon)$ satisfies $\log N(\varepsilon)/\log(1/\varepsilon)\le K(n)\log2/(n\log3)\to0$. $\square$

**Remark 6.3: the consecutive ratios need not tend to zero** (*Paper proof*). Write $R_s$ for `radius s`. The definitions in `Phase75Bridge.lean` 116–133, 302–339, `Phase75Cancel.lean` 270 and `Phase76Partition.lean` 21–30, 616 give $T_{s+3}<R_s$, $R_s^3<T_{s+4}$ and $2^{8R_s}\le m\le R_s^{10R_s}$ for every mark $m$ of stage $s$. (The first two hold at $R_0=32$ and propagate by exponentiation using $3R_s<R_s^3$.) Since $10R_s\log_2R_s<R_s^3$, every mark of stage $s$ lies strictly inside range $\rho=s+5$, far from both ends, and range $\rho\ge5$ contains exactly $\rho-4$ marks, those of stage $\rho-5$. For $\rho=2^d$ with $d$ large, both half-towers $T_\rho/2$ and $T_{\rho-1}/2$ are multiples of $\rho$, so the residual count of range $\rho$ is
$$
\frac{T_\rho-T_{\rho-1}}{2}-(\rho-4)\equiv4\pmod\rho .
$$
The cap $k+1$ is inactive there, since earlier ranges supplied more than $\rho$ groups. So the last group of range $\rho$ has four elements, starting at $m=T_\rho-7$, and the next group starts at $m+8=T_\rho+1$. Their weight ratio is at least $\tfrac89\,3^{-8}\,m/(m+8)$, which does not tend to zero. Thus group starts can have bounded gaps infinitely often, even with the actual staircase columns and independently of $J$, and $\Psi(\{0,1\}^{\mathbb N})$ is **not** a set with consecutive ratios $U(g_{k+1})/U(g_k)\to0$. Remark 4.5's periodicity holds only along stretches of full groups.


## 7. Sizes alone cannot refute the target

**Theorem 7.1** (*Paper proof*). Let $m_1<m_2<\cdots$ be positive odd integers, indexed by $t=1,2,\ldots$, with $\#\{t:m_t\le X\}=o(X)$, and let $\mathcal X$ be a countable list fixed in advance. Let $\theta_t$ be independent and uniform on $[0,1]$, and put $w_t=a_{m_t}(1+\theta_t/64)$. Almost surely, for every nonempty $S\subseteq\{1,2,\ldots\}$, finite or infinite and possibly chosen after the weights, every $x\in\mathcal X$ and every integer base $b\ge2$, the number $x+\sum_{t\in S}w_t$ is normal in base $b$.

These weights satisfy the three inequalities that Theorem 4.2 uses: $a_m\le w\le\tfrac{65}{64}a_m\le\tfrac98a_m$, and the weights born after $m_t$ total at most $\tfrac{65}{64}\cdot\tfrac18a_{m_t}=\tfrac{65}{512}a_{m_t}$.

*Proof.* Fix $b\ge2$, $x\in\mathcal X$ and an integer $h\ne0$, and put $\lambda=\log_3b$. Work on dyadic blocks $[P,2P)$ with grid prefixes $[P,P+\lfloor iP/R'\rfloor)$, $0\le i\le R'$, normalized by $P$. Here $R'=\lceil1/\varepsilon_P\rceil$ and

$$
\varepsilon_P=\max\bigl(P^{-1/4},\,(\tau(3\lambda P)/P)^{1/4}\bigr)\to0,\qquad\tau(X)=\#\{t:m_t\le X\}.
$$

*Truncation.* Let $Q=\lceil2\lambda P+\log_3(8\pi|h|/\varepsilon_P)\rceil$. Summing $\tfrac{65}{64}a_m$ over all odd $m>Q$ shows that the weights with $m_t>Q$ total at most $\tfrac{65}{64(Q+1)}3^{-Q}\le3^{-Q}$. Since $\sum_{n=P}^{2P-1}b^n\le b^{2P}/(b-1)\le b^{2P}$, this changes each normalized prefix average by at most $2\pi|h|b^{2P}3^{-Q}/P\le\varepsilon_P/4$, uniformly over prefixes and also for $b=2$. So it suffices to control the $2^{\tau(Q)}$ truncated patterns $\sigma$.

*One pattern.* Let $\sigma$ be **active**: its first $1$ sits at $t_0$ with $m_{t_0}\le\lambda P/2$. Then $Y_\sigma=Z+c\,\theta_{t_0}$ with $c=a_{m_{t_0}}/64$ and $Z$ independent of $\theta_{t_0}$. The block average is a fixed function $G$ of $V=\{b^PY_\sigma\}$. The law of $b^PZ+b^Pc\theta$ mod $1$ has density within $1/\Lambda$ of $1$, where $\Lambda=b^Pc\ge b^{P/2}/(32\lambda P)$. So $\Pr(|G(V)|>\tfrac34\varepsilon)\le\mathrm{Leb}\{|G|>\tfrac34\varepsilon\}+1/\Lambda$. For uniform $v$ the base-$b$ digits are i.i.d. Choose $K=\lceil\log_b(8\pi|h|/\varepsilon_P)\rceil$ (so $2\pi|h|b^{-K}\le\varepsilon_P/4$ and $b^K>|h|$ eventually) and truncate $e(hb^iv)$ to the $K$ digits after position $i$, so that each truncated term has mean zero. Splitting into the $K$ residue classes modulo $K$ and applying Hoeffding's inequality separately to the real and imaginary parts within each residue class (where the truncated $K$-digit blocks are independent) gives $\mathrm{Leb}\{|G|>\tfrac34\varepsilon\}\le4K\exp(-\varepsilon^2P/(32K))$.

*Union bound.* The probability that some active $\sigma$ has some grid prefix average above $\tfrac34\varepsilon_P$ is at most

$$
2^{\tau(Q)}(R'+1)\Bigl(4K\,e^{-\varepsilon_P^2P/(32K)}+32\lambda P\,b^{-P/2}\Bigr).
$$

Here $\tau(Q)\le\varepsilon_P^4P$ and $K=O(\log(1/\varepsilon_P))$, so $\varepsilon_P^2P/(32K)-\tau(Q)\ln2\ge\varepsilon_P^2P/(64K)\ge P^{1/2}/(64K)$ for large $P$. The bound is therefore summable over $P=2^q$. By Borel–Cantelli, almost surely only finitely many blocks are bad.

*Conclusion.* Fix a nonempty $S$. Its first element $t_0$ is fixed, so for all large $P$ the truncation of $S$ is active. All grid prefix averages are then at most $\varepsilon_P$. A partial block differs from a grid prefix by at most $P/R'+1$ terms, and the blocks up to $N$ have total length at most $2N$. So $N^{-1}\sum_{n<N}e(hb^nY)\to0$. Taking the countable intersection over $(b,x,h)$ and applying Weyl's criterion completes the proof. $\square$

**Corollary 7.2: limitation of arguments from the three inequalities** (*Paper proof*). Take any argument that, from the birth set and from only the three bounds $w(m)\ge a_m$, $w(m)\le\tfrac98a_m$ and a total of at most $\tfrac{65}{512}a_m$ for later-born classes, produces, for a translation $x$ from a fixed countable list, a nonempty binary $S$ with $x+\sum_{S}w$ non-normal. No such argument applies to a birth set of density zero. Thin partitions with births of density zero exist (Theorem 6.1, Example 3.3). So no obstruction of this kind refutes $\mathcal T$. A universal negative answer must use more of the arithmetic of the class sums than these three inequalities. *Proof.* Theorem 7.1 supplies weights satisfying the three bounds for which no such $S$ exists. $\square$

The limitation is exactly this narrow. Theorem 7.1 is a statement about a model, with the three displayed inequalities and fixed translations. Its weights are not class sums of a partition. The model allows later weights to total $\tfrac{65}{512}a_m$, whereas disjointness of actual classes gives $\tfrac18a_m$, and the model prescribes no full sum, while the classes of a partition always sum to $\ell$. No conclusion about every possible size constraint follows. In particular the model says nothing about $\ell$, and its full sum is normal only because nothing ties it to $\log2$.


## 8. Charging the patterns

**Proposition 8.1** (*Paper proof*; numbers by Finite certificate, checker §G).

1. Let $\Omega$ be a finite set with the uniform measure, and $A_1,\dots,A_N$ events. If $\sum_i\Pr(A_i)<1$, then fewer than $|\Omega|$ of the $A_i$ are nonempty.
2. In the Lean construction (`Phase76Partition.stair`, so $\mathrm{width}(s)=\min(s+1,s+2)=s+1$, stages from $s=0$), the first two draws are a pick of width $1$ from `choices 0` $=$ `entries 31 32` (radius $32$, prime $31$) and a pick of width $2$ from `choices 1` $=$ `entries p' (2^32)` (radius $2^{32}$, prime $p'=\mathrm{primeAt}\,1$ with $5\le p'\le2^{32}$; `Phase75Bridge.lean` 19–33, 116–140, `Phase76Partition.lean` 616). Since $|\mathtt{entries}\,p\,R|\le p^{2R}$ and a pick of width $K$ is an injective $K$-tuple, the space of these two draws satisfies $\log_2|\Omega|<318+2\cdot32\cdot2^{33}=549{,}755{,}814{,}206<2^{40}$, because $31^{64}<2^{318}$ and $|\mathtt{choices}\,1|\le(p')^{2\cdot2^{32}}\le2^{32\cdot2^{33}}$.
3. The first shell exponent of stage $0$ is $16R^2$ with $R=32$, so $M=2^{16384}$. Then $T_4<M<2M<T_5$, so $L(M)=L(2M)=5$, and by Lemmas 3.1–3.2 a thin partition has $\beta(M)\ge\lceil2^{16383}/5\rceil>2^{16380}$, hence more than $2^{2^{16380}}$ distinct binary restrictions visible below $M$.
4. The Phase 76 per-test bound satisfies $2K/B+p^{-4R}\ge31^{-128}>2^{-640}$, so $2^{\beta(2M)}\cdot31^{-128}>2^{2^{16380}-640}$.

*Proof.* (1) Each nonempty event has probability at least $1/|\Omega|$. (2)–(4) are the displayed arithmetic, checked with exact integers in checker §G; the bound for stage $1$ is symbolic and does not materialize its menu. $\square$

(An earlier draft used five copies of $31^{64}$ for "one stage together with its lookahead". That undercounts: by `entries_card` a single stage-1 menu already has at least $(p')^{2^{33}-2}/6>2^{1590}$ entries.)

**What this shows, and what it does not.** The Phase 76 estimate $2K/B+p^{-4R}$ bounds a **second moment** for a test with an active nonzero coefficient and fixed remaining phases ([Phase 76 §2.4](../../phase76/Results.md#24-one-outcome-for-all-finite-tests)); Markov's inequality at $1/R$ adds a factor $R^2$. By (4), charging this estimate separately to each binary restriction visible at the first shell gives a total far above $1$, even using only the term $31^{-128}$. So Phase 76 Lemma 2 cannot be applied directly, one restriction at a time, to all binary unions. By (2)–(3), even the corrected outcome count of the first two draws, below $2^{2^{40}}$, is dwarfed by the more than $2^{2^{16380}}$ restrictions. This is the whole content of Proposition 8.1. It is **not** a lower bound on actual failure probabilities, it does not establish the moment hypothesis for redistributed labels, and it gives no lower bound on the number of bad events that every proof must control: (1) bounds only the number of *nonempty* events, and grouping restrictions, or a common estimate for many of them, can control many restrictions together. No randomness budget for other methods, and no necessity of a randomized residual, is claimed. Theorem 7.1 is a model in which per-restriction charging does close, because each weight carries continuous randomness at its own scale.

**Remark 8.2: the diagonal must stay excluded** (*Paper proof*). Uniform control over *all* restrictions would reach the diagonal. Fix the shell $[M,2M)$, $x=0$ and an integer $h\ne0$. Among the restrictions is the union $S_M$ of every class born at or below $2M$; it is proper, since it misses all later classes. Its value $y_M=U(E_{S_M})$ satisfies $0\le\ell-y_M\le3^{-2M}$, because the omitted classes lie above $2M$. This bound concerns the **values**: it gives no agreement of digits (a number just below $1/3$ differs from $1/3$ in its first ternary digit). What transfers is the Weyl sum. For each prefix of $[M,2M)$, normalized by $M$,
$$
\frac1M\sum_{n=M}^{N}\bigl|e(h3^n\ell)-e(h3^ny_M)\bigr|\le\frac{2\pi|h|}{M}\,3^{-2M}\sum_{n=M}^{2M-1}3^n\le\frac{\pi|h|}{M}.
$$
So uniform ternary Fourier control of these proper unions on every shell would give the same control for $\ell$, hence normality of $\ell$ in base $3$ by summing over dyadic shells. For a general fixed base $b$, take all classes born at or below $\lceil2M\log_3b\rceil$, still a proper finite choice; the same transfer gives base-$b$ control. Any uniform formulation must therefore exclude such restrictions **to avoid also proving diagonal normality** (this transfer is an implication, not an impossibility). Requiring nonconstancy on the classes born at or below $M/2$ is one possible restriction among many. Q79 in §13 is a different, fixed-background question and does not impose it.

## 9. Adversarial stress tests

1. **Growing gaps against Theorem 4.2.** The partitions of Example 3.3 and Theorem 6.1 are thin, with $\beta(X)=O(X/L(X))$, and along each stretch of full blocks or full groups of range $\rho$ consecutive births are $2\rho$ apart. Bounded gaps still recur at the ends of ranges (Remark 6.3), but the births have density zero. For every fixed $k,r$, (H$_{k,r}$) fails. Theorem 4.2 is therefore not a universal obstruction, and no universality is claimed. Along a trimmed interior stretch where windows are bracketed in $e$, a finite prefix can exhibit long runs of served cuts for a large $k$ (checker §D checks $k=12$ at $L=5$ on $5835\le j<16663$). That is exactly why the hypothesis is a $\limsup$ and why a prefix can never certify it.
2. **LS-15 consistency.** Its births have density zero, so Theorem 4.2 is silent there, in agreement with the kernel-verified LS-15.
3. **Small values of $\log^*$.** At $X=1$ the bound needs $\max(1,\cdot)$, as Theorem 6.1 and checker §D confirm. The windows (4.1) are verified to contain two consecutive odd integers for $3\le j<520$ when $k=6$, and $G/2$ consecutive odd integers for $4\le j<420$ when $k=G+2$, $G\le10$. The checker also verifies, at every call, that its window scan starts below every serving index, so each computed window is complete. The proofs give all larger $j$.
4. **Prefixes and infinite extensions in the steering.** Each steered decision is valid for every continuation of the later decisions: Lemma 4.1 quantifies over all $\tau\in[0,T_0]$. Checker §C runs the steering with exact rationals for $x\in\{0,\ 1/7,\ -5/11\}$ on births up to $461$. It steers 77 cuts with no failure, and verifies afterwards that the base-729 digit at each of the 77 cuts is nonzero for every possible tail.
5. **Translations.** Theorem 4.2 and Corollary 4.4 hold for every real $x$, in particular for $x=0$. They never use a translation chosen after the partition. Their coefficients are $0$ and $1$.
6. **Hostile model.** Theorem 7.1 is the hostile example against any obstruction relying only on the three size and birth inequalities of Corollary 7.2 ($a_m\le w(m)\le\tfrac98a_m$ and later-born total $\le\tfrac{65}{512}a_m$) and a fixed countable translation list.

## 10. Comparison with the strongest prior results

| Prior statement (location) | Relation to this note |
|---|---|
| LS-15 / posted Thm 2 (partition.txt pp. 2–6; Phase 76 §2) | All unions, with class 0 not thin and births of density zero. Consistent with Theorem 4.2. The target asks for both properties at once. |
| LS-16 / posted Thm 3 (Phase 76 §3) | Fails $\mathcal T$ (Cor. 4.4, base 729). Phase 76 §7.3 had stated this as a paper proof in base $3^{12}$. |
| Phase 76 Prop. 12 (§7.3) | A special case of Theorem 4.2, which needs only dense runs of usable cuts rather than dense proportional windows. |
| LS-18 (Phase 76 §7.2, `bounded_gap_refutes_goalA`) | Cor. 4.3 is its binary form, with the same gap hypothesis, in base $3^{G+2}$. LS-18 uses signed coefficients and reaches every base. |
| LS-19 (Phase 77 §4, `Phase77Repair.repair`) | Every partition its proof produces fails $\mathcal T$ (Cor. 4.4). Theorem 6.1 keeps its normality, diagonal-selection and rational-identity conclusions, with finite group extras in place of singletons, and escapes Theorem 4.2. |
| BA-309 | Respected: no translation is chosen after the partition. |
| LS-14 (cost of a worst-case translation) | Not used. LS-14 concerns one worst-case background with a possibly $D$-dependent constant. Q79 below asks a fixed-background question for compact sets of upper box dimension zero. |

## 11. Proved here, inherited, still assumed

- **Inherited (Kernel-verified):** the facts (T) about the Phase 76 columns ([Phase 77 §4](../../phase77/Results.md#input-from-the-thin-partition-construction)) together with the sharper per-stage staircase mark bound (`Phase76Partition.lean` lines 28–30, 47–53, 158–173: one mark per active column $l<\mathrm{width}(s)\le s+1$ per stage $s$ with `stage_cut`, giving $d_{\mathrm{col}_l}(X)\le\max(0,L(X)-1-l)$); the LS-19 diagonal choice of $J$; normality of the core forms (T)(4); and the fact that nonzero rational multiples of normal numbers are normal (used by Phase 76 `rational_forms`). Theorem 6.1 uses only these.
- **Proved here (paper proofs), about every partition:** Lemmas 3.1–3.2, Lemma 4.1, Theorem 4.2, Corollary 4.3, Proposition 8.1 (a counting statement about direct charging) and Remark 8.2.
- **Proved here (paper proofs), about particular constructions:** Example 3.3, Corollary 4.4 (the LS-16 and LS-19 constructions), Proposition 6.2 and Remark 6.3 (the construction of Theorem 6.1), and the exact identity of §5.2.
- **Proved here (paper proofs), existence statements:** Theorem 6.1 (one partition for each prescribed translation list, $R$ and pattern list), and Theorem 7.1 with Corollary 7.2 in the continuous model.
- **Finite certificates:** the constants and window coverage of §4, the finite steering run, the thin layouts through $200001$, the truncated repair identity, the $\arctan$ identity to $10^{-150}$, and the arithmetic of Proposition 8.1. Each proves only its finite statement.
- **Classical inputs:** Weyl's criterion, Hoeffding's inequality and Borel–Cantelli in Theorem 7.1, and the equivalence of normality in bases $b$ and $b^k$ (Maxfield 1953), which is used only in a remark.
- **Still assumed or open:** $\mathcal T$ itself; normality of the alternating union of §5.2, and whether its residual belongs to any list fixed before the columns; normality of $U(D_0)$ for the tower-block partition; the regime of births with positive density for which (H$_{k,r}$) fails for every $k,r$; Q79; any implication from Q79 to $\mathcal T$; any Lean formalization of this note.


## 12. Replay

From this folder, with Python 3 and the standard library only:

```sh
python3 -I -B checker.py > out.txt; echo $?      # 0
diff out.txt expected_output.txt                  # no output
python3 -I -B -O checker.py | diff - expected_output.txt
```

Every check is an explicit call, never `assert`, so the run with `-O` performs the same checks. Recorded outcome on 20 December 2026 on the Linux server Hail (x86_64, Python 3.14.4), streaming the committed blobs over SSH:

```sh
git show HEAD:notes/phase78/Partitions/checker.py | ssh hail 'python3 -I -B -'    > out1.txt; echo $?   # 0
git show HEAD:notes/phase78/Partitions/checker.py | ssh hail 'python3 -I -B -O -' > out2.txt; echo $?   # 0
git show HEAD:notes/phase78/Partitions/expected_output.txt | cmp - out1.txt                          # no output
git show HEAD:notes/phase78/Partitions/expected_output.txt | cmp - out2.txt                          # no output
```

Both runs exited with status 0 and empty standard error, and both outputs are byte-identical to `expected_output.txt`. The file has 83 lines, LF line endings, and ends with `ALL CHECKS PASSED`. The run takes about 1 s. On Windows a redirected stdout uses CRLF; compare after normalizing line endings.

| File | SHA-256 |
|---|---|
| `checker.py` | `f44b1c324bf8f68737afa8cf6058cb5219e2d8135a193cde72dcbb5c9fcab083` |
| `expected_output.txt` (LF line endings, as committed) | `212a85c03989f13961e1733e673752a70a4d48f2c1996991b08dfec1e89e1efe` |

Sections of the checker: A, constants of Lemma 4.1 with a negative control; B, the windows (4.1), including progressions with difference $G$ started in $[1,G]$ (delayed chains are covered by the proof only); C, steering with exact rationals, with two controls; D, the layouts of Example 3.3, Theorem 6.1 and LS-19 (two choices of $J$), with explicit fixture checks; E, the repair identity and the alternating pattern of §5.2 ($c=1$ on even $J$-indices); F, the $\arctan$ identity with its control; G, the arithmetic of Proposition 8.1 (two-radius sample space against the restriction count; finite arithmetic only, no universal inference); a final bookkeeping line confirms that every window scan was complete. The line `INFO` in §C records a finite measurement only: a fixed non-adaptive union has 1 zero base-729 digit at the same 77 cuts.


## 13. Phase 79 handoff: one fixed-background test

**Q79 (compact backgrounds of upper box dimension zero at log-star cost).** Let $C\subset\mathbb R$ be compact with upper box dimension zero, fixed before the selection. **Is there one $D\subseteq\mathcal O$ with $d_D(X)\le L(X)$ for all $X\ge1$ (so $1\notin D$) such that $y-U(D)$ is normal in base $3$ for every $y\in C$?**

- *A concrete subcase.* Let $\gamma_1>\gamma_2>\cdots>0$ with $\gamma_{k+1}\le3^{-g(k)}\gamma_k$ and $g(k)\to\infty$, and $C=\{\sum_ks_k\gamma_k:s\in\{0,1\}^{\mathbb N}\}$. This $C$ is compact (uniform convergence on the binary product) and has upper box dimension zero, because $-\log_3\gamma_n$ grows superlinearly and the tail after $n$ is eventually at most $2\gamma_{n+1}$. The first case to settle is $g(k)=2k$.
- *Known.* Yes for countable $C$ ([LS-12](../../../docs/results.md#ls-12), `Phase75Normal.lean` 27–31). No if $C$ may depend on $D$: take $\gamma_1=U(D)>0$ with rapidly decreasing successors, or the zero subsum when $D$ is empty; this is the BA-309 order reversal, unavailable for a fixed list. [LS-14](../../../docs/results.md#ls-14) gives cost at least $L(X)-O(1)$ for one worst-case background, with a possibly $D$-dependent constant.
- *Relation to this note.* The oscillating binary patterns on $J$ in Theorem 6.1 contribute residual sums that lie inside—and are dense in—the full binary residual image $\Psi(\{0,1\}^{\mathbb N})$ (the oscillating subsums alone are not compact, since strings starting with increasingly many zeros and alternating thereafter converge to $0$), where $\Psi(\{0,1\}^{\mathbb N})$ is compact of upper box dimension zero (Proposition 6.2) but does **not** satisfy the ratio condition of the subcase (Remark 6.3). Q79 is an open test of whether one sparse set can be chosen against a fixed background set of this size. No implication from Q79 to $\mathcal T$ is claimed. Q79 asks for one signed subtraction in base $3$, whereas $\mathcal T$ needs coupled disjoint columns, every relevant pattern, the listed translations and all admissible bases, and the residual layout is not independent of the column selection (§5.4).
- *Sizes, without a conclusion.* At precision $3^{-2M}$ the covering number of $C$ is $2^{o(M)}$, while $D$ has at most $L(2M)$ elements below $2M$.
 An upper bound $2^{o(M)}$ gives no lower bound on the number of bad events a proof must handle; for instance $\gamma_k=3^{-T_k}$ uses only $O(L(2M)+1)$ bits at that resolution. Neither count decides Q79.

## References

- H. Weyl, Über die Gleichverteilung von Zahlen mod. Eins, *Math. Ann.* 77 (1916), 313–352. DOI 10.1007/BF01475864. Weyl's criterion, used in §§4, 7.
- W. Hoeffding, Probability inequalities for sums of bounded random variables, *J. Amer. Statist. Assoc.* 58 (1963), 13–30, Theorem 2. Applied in §7 to independent bounded real and imaginary parts.
- J. E. Maxfield, Normal *k*-tuples, *Pacific J. Math.* 3 (1953), 189–196. Normality in base $b$ is equivalent to normality in base $b^k$. Used only in the remark after Cor. 4.3.
- T. Kamae, Subsequences of normal sequences, *Israel J. Math.* 16 (1973), 121–149; B. Weiss, Normal sequences as collectives, Proc. Symp. Topological Dynamics and Ergodic Theory, Univ. of Kentucky (1971). Mentioned in Remark 4.5 as a possible route only. The hypotheses were not checked and nothing here depends on them.
- Repository sources: [partition.txt](../../../papers/public-2612/normal-partitions/source/partition.txt), [post-posting check](../../../papers/public-2612/README.md#post-posting-check), [Phase 76 notes](../../phase76/Results.md), [Phase 77 §4](../../phase77/Results.md#4-repairing-a-thin-partition), [Phase77Repair.lean](../../../NormalityChecker/Phase77Repair.lean), [Phase76Adversary.lean](../../../NormalityChecker/Phase76Adversary.lean), [Phase76Partition.lean](../../../NormalityChecker/Phase76Partition.lean), [Phase76Union.lean](../../../NormalityChecker/Phase76Union.lean), [BA-309](../../../docs/barriers.md#ba-309), and [LS-12 to LS-19](../../../docs/results.md#ls-12).
