# Phase 78 · B · Can every class be thin for all proper unions?

*Wave 1 builder note, package B. Base commit `498a81b98052169757379039b8c4cbbb1c572985` (tree `fb57c6e372a263d0eba0d1f20bc1ebecb4afa7f4`). Written with substantial AI assistance. Cross-model review is not independent human peer review. No benchmark status changes. Nothing here bears on the normality of $\log 2$ or on the all-ones diagonal.*

## 0. Summary

**The target stays open: neither it nor its negation is proved here.** The note proves four things that sharpen where it can be decided.

| # | Claim | Evidence | Section |
|---|---|---|---|
| B1 | Any partition into thin classes has at least $\lceil\lfloor X\rfloor/2\rceil/\max(1,L(X))$ births (class minima) up to $X$. So $2^{\beta(X)}$ distinct binary restrictions are visible below $X$. | Paper proof (elementary) | [§3](#3-births-in-a-thin-partition) |
| B2 | **Steering obstruction (Theorem 4.2).** Let $(D_i)$ be *any* partition and $x$ any real. Fix $k\ge3$, and suppose the lattice cuts $kj$ served by births contain runs of length $r$ whose starts have upper density above $(1-3^{-k})^r$. Then some binary union $S$, nonempty and proper, makes $x+U(\bigcup_{i\in S}D_i)$ not normal in base $3^k$. | Paper proof; constants by Finite certificate | [§4](#4-a-steering-obstruction-for-arbitrary-partitions) |
| B3 | Consequences of B2. (a) A **binary form of LS-18**: a chain of births with gaps at most $G$ gives a failing binary union in base $3^{G+2}$. (b) The posted Theorem 3 partition and **every partition produced by the LS-19 repair** fail the target, already at $x=0$, in base $3^6=729$. (c) The obstruction of Phase 76 Proposition 12 is recovered. | Paper proof using the Kernel-verified facts (T) | [§4.3](#43-consequences) |
| B4 | **Growing-gap repair (Theorem 6.1).** One thin partition satisfies every conclusion of LS-19. Its births number at most $X/(2(L(X)-1))+\log_2X+2L(X)^2+2L(X)+2$. Hence B2 never applies to it, for any $k$ and $r$. | Paper proof from the Kernel-verified facts (T) and the LS-19 proof | [§6](#6-a-thin-repair-whose-births-thin-out) |
| B5 | **No obstruction from sizes alone (Theorem 7.1).** Fix any birth set of density zero. For almost every choice of weights $w_t\in[a_{m_t},\tfrac{65}{64}a_{m_t}]$, every nonempty binary subsum plus every listed translation is normal in every base $b\ge2$. These weights satisfy every property B2 uses. So an argument that sees only birth positions and weight sizes cannot refute the target. | Paper proof | [§7](#7-sizes-alone-cannot-refute-the-target) |
| B6 | **Cost of charging patterns (Proposition 8.1).** A union bound over binary restrictions needs more outcomes than nonempty bad events. At stage 1 of the Phase 76 menus there are at most $2^{1590}$ outcomes but at least $2^{2^{16380}}$ restrictions. | Paper proof; numbers by Finite certificate | [§8](#8-charging-the-patterns) |
| B7 | **Hostile example.** For the LS-19 partition with no marks below $X$, the union alternating along $J$ is a column form plus $\tfrac12\log2+\arctan(1/3)$ up to tails. Its normality is not decided. | Exact series identity; Finite certificate (certified intervals) | [§5.2](#52-the-alternating-pattern-on-j) |

**Boundary of the method.** B2 and B5 together give a dichotomy in the model that uses only sizes. Clumps of births with positive density are obstructed (B2). Births of density zero cannot be obstructed by any argument from sizes alone (B5). Births of positive density without dense clumps fall in neither case. A thin partition can always be arranged to have births of density zero (B4, and the tower-block partition of §3). A universal negative answer would therefore need arithmetic of the actual class sums beyond their sizes. A positive answer would need more randomness than the Phase 76 menus can supply (B6), or a deterministic mechanism. The Phase 79 question in §13 isolates this cost.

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
| [LS-15](../../../docs/results.md#ls-15), posted Thms 1–2 ([source](../../../papers/public-2612/normal-partitions/source/partition.txt) pp. 1–6; [Phase 76 §2](../../phase76/Results.md#2-theorem-1-one-partition-for-all-unions-and-all-bounded-patterns)) | all bounded nonconstant integer patterns, hence **every** nonempty proper union, arbitrary $S$ | classes $i\ge1$ satisfy $d\le L(X)$; **class 0 does not** (it holds every unselected odd integer, a set of density 1) | arbitrary unions | prescribed list $\ni0$, enlarged by $\mathbb Z\ell$ | class 0 is not thin |
| [LS-16](../../../docs/results.md#ls-16), posted Thm 3 ([Phase 76 §3](../../phase76/Results.md#3-theorem-2-a-second-partition-with-every-class-thin)) | nonzero **finite** integer forms | all, $\max(1,L)$ | finite forms only | list $+\,\mathbb Q$ | infinite unions are not covered; they fail (Cor. 4.4) |
| [LS-18](../../../docs/results.md#ls-18) ([Phase 76 §7.2](../../phase76/Results.md#72-bounded-gaps-between-births)) | obstruction: a chain of births with gaps $\le G$ yields a **signed** pattern bounded by $2(1+G)3^G$, nonnormal in every base | any | — | every real | signed coefficients; a binary form is Cor. 4.3 |
| [LS-19](../../../docs/results.md#ls-19) ([Phase 77 §4](../../phase77/Results.md#4-repairing-a-thin-partition), [Phase77Repair.repair](../../../NormalityChecker/Phase77Repair.lean)) | a prescribed countable list of patterns, and every bounded nonconstant pattern **eventually constant along $J$** (arbitrary off $J$) | all, $\max(1,L)$ | prescribed countable lists and eventually constant restrictions | list $+\,\mathbb Z\ell+\mathbb Q$ | patterns oscillating on $J$; some binary union fails (Cor. 4.4) |
| Target $\mathcal T$ | every nonempty proper binary union | all | arbitrary unions | prescribed list $\ni0$ | open |

**The posted partitions and LS-19 are alternatives.** LS-15 keeps every union and gives up thinness of one class. LS-16 and LS-19 keep thinness and lose infinite unions. Corollary 4.4 shows the loss is real: the constructions behind LS-16 and LS-19 fail $\mathcal T$, not merely its proof.

**Role of the residual.** In LS-15 the residual $D_0$ is one class. A pattern $c$ meets it through the single number $c_0$, and $c_0W_0=c_0(\ell-\sum_{i\ge1}W_i)$ folds into the background $x+c_0\ell$ ([Phase 76 §2.1](../../phase76/Results.md#21-reduction)). So the tests at stage $j$ range over finitely many vectors on the labels $1,\dots,K_{j+1}$. In LS-16 and LS-19 the residual is split, one element per class: the odd integer $2i+1$ to class $i$ in LS-16, and $\mathrm{rep}(n)$ to class $j(n)$ in LS-19. The infinite set $J=\{j(0)<j(1)<\cdots\}\subseteq R$ is chosen by diagonalization *before* the columns, so that each listed pattern is eventually constant on $J$. For such patterns the residual contributes $a\,U(\mathrm{Res})$ plus a finite rational sum ([Phase 77 Thm 4.1(5)](../../phase77/Results.md#theorem-41-single-repair)). Section 5.1 locates the term that breaks.

**Kinds of statement, kept apart.** *Finite forms*: LS-16. *Prescribed countable lists*: LS-19 Cor. 4.2(1)–(2) and Cor. 4.3, including all computable unions. *Eventually constant restrictions*: LS-19 Thm 4.1(7), including every nonempty set of odd labels when $R$ is the even labels. *Arbitrary unions*: only LS-15, with the non-thin class 0.

## 3. Births in a thin partition

**Lemma 3.1** (*Paper proof*). Let $(D_i)$ be a partition of $\mathcal O$ into thin classes. For every real $X\ge1$,

$$
\beta(X)\ \ge\ \frac{\lceil\lfloor X\rfloor/2\rceil}{\max(1,L(X))}.
$$

*Proof.* $[1,X]$ contains $\lceil\lfloor X\rfloor/2\rceil$ odd integers. Each lies in a class that meets $[1,X]$, and each such class has at most $\max(1,L(X))$ of them. $\square$

**Lemma 3.2** (*Paper proof*). The $2^{\beta(X)}$ choices of $S$ restricted to the classes born $\le X$ give $2^{\beta(X)}$ distinct sets $E_S\cap[1,X]$ and $2^{\beta(X)}$ distinct partial sums $\sum_{m\in E_S,\,m\le X}a_m$.

*Proof.* Two choices differ at some class, and its birth $m\le X$ lies in one set and not the other. At the least $m$ where the two sets differ, the difference of the partial sums is at least $a_m-\sum_{m'>m}a_{m'}\ge\tfrac78a_m>0$ by (1.1). $\square$

So any argument that controls the shell $[M,2M)$ for every binary union must control at least $2^{\beta(2M)}\ge2^{M/L(2M)}$ distinct partial sums. Section 8 uses this.

**Example 3.3: the tower-block partition** (*Paper proof*; checker §D through $X=200001$). Take the odd integers of each tower range $(T_{\rho-1},T_\rho]$ in increasing order, with range $0$ being $\{1\}$. First give one each to the classes already created, in order of creation. Cut the rest into consecutive blocks of $\max(1,\rho)$, each block opening a new class. A class opened in range $\rho$ has at most $\rho$ members there and gains one in each later range, so its count through $X$ is at most $\max(1,L(X))$. Every class is infinite, and births in range $\rho$ are exactly $2\rho$ apart beyond an initial stretch of length about $T_{\rho-1}$. Hence $\beta(X)/X\to0$ while $\beta(X)\ge X/(2L(X))$. The class of $1$ is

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

Then for every real $x$ and any two labels $i_1\ne i_2$ there is $S\subset\mathbb N$ with $i_1\in S$ and $i_2\notin S$ such that $x+U(E_S)$ is **not normal in base $B$**. More precisely, its base-$B$ digit $d_{j+1}$ is nonzero for all but finitely many $j\in U_k$. Moreover $S$ may be prescribed arbitrarily on every class whose birth is not one of the selected births below.

*Proof.* For each $j\in U_k$ choose a birth $m(j)$ serving $kj$ that is not the birth of $i_1$ or $i_2$. Any rule will do, for example the least such birth. At most two $j$ lose all candidates this way. Since a birth serving a later cut is larger, the map $j\mapsto m(j)$ is strictly increasing for every choice rule. Decide the classes one at a time in increasing order of their births. Put $i_1$ in and $i_2$ out. At a birth that is not some $m(j)$, decide as prescribed, or exclude. At $m=m(j)$ put $n=kj$. Let

$$
y_0=3^n\Big(x+\sum_{i\text{ decided},\,i\in S}U(D_i)\Big),\qquad\alpha=3^na_m,\qquad\Delta=3^nw(m),
$$

where $T_0=3^n\cdot(\text{total of the classes born after }m)$. Only finitely many classes have been decided, and each enters $y_0$ with all of its members. By (1.1) and (4.1), Lemma 4.1 applies. Choose the option $\varepsilon$ it provides: include the class born at $m$ if $\varepsilon=1$. Every later decision adds some $\tau\in[0,T_0]$ to $3^n$ times the final value. Hence $\{B^j(x+U(E_S))\}=\{3^n(x+U(E_S))\}\notin[0,1/B)$, that is $d_{j+1}\ne0$. This holds simultaneously for all $j\in U_k$ with at most two exceptions.

If $x+U(E_S)$ were normal in base $B$, then the frequency of positions $j$ at which the next $r$ digits are all nonzero would be $(1-1/B)^r$. This is the total frequency of the $(B-1)^r$ words of length $r$ with no zero digit. But every start $j$ of an $r$-run in $U_k$, apart from finitely many, is such a position. So their upper density is at most $(1-1/B)^r$, contradicting (H$_{k,r}$). $\square$

**Scope.** The theorem uses only three facts about the classes: $w(m)\ge a_m$, $w(m)\le\tfrac98a_m$, and a total of at most $\tfrac{65}{512}a_m$ for the classes born after $m$. Thinness and infinitude are not used. The translation is arbitrary, so with $x=0$ it never relies on a translation chosen after the partition. Only the union is chosen after the partition, which $\mathcal T$ allows.

### 4.3 Consequences

**Corollary 4.3: binary LS-18** (*Paper proof*; window coverage checked for $j\in[4,420)$ in checker §B). Suppose some births $m_1<m_2<\cdots$ of distinct classes satisfy $m_{t+1}-m_t\le G$ for all $t$, with $G\ge2$ even. Then for every real $x$ there is a nonempty proper binary $S$ such that $x+U(E_S)$ is not normal in base $3^{G+2}$.

*Proof.* Take $k=G+2$. Each window has $e$-length $G+0.465\ldots$ and spacing below $2+2/(m\ln3)$. So for $m\ge2G$ it contains at least $G/2$ consecutive odd integers. A chain with gaps $\le G$ that skipped $G/2$ consecutive odd integers would need a gap of at least $G+2$. So every late window contains a chain element, $U_k$ is cofinite and (H$_{k,1}$) holds. $\square$

The gap hypothesis is kept as in LS-18, the coefficients become $0$ and $1$, and the price is one admissible base $3^{G+2}$ instead of every base. Non-normality in base $3$ follows from the classical equivalence of normality in bases $b$ and $b^k$ (Maxfield 1953). That step is not needed for $\mathcal T$.

**Corollary 4.4: the thin constructions of Phases 76–77 fail $\mathcal T$** (*Paper proof*, using only the Kernel-verified facts (T) of [Phase 77 §4](../../phase77/Results.md#input-from-the-thin-partition-construction)). Let $(D_l)$ be any partition produced by the proof of LS-19 ([Phase 77 Theorem 4.1](../../phase77/Results.md#theorem-41-single-repair); `Phase77Repair.repair`), with any columns satisfying (T), any $J$, and $\mathrm{rep}$ the increasing enumeration of the residual. Or let $(B_i)$ be the posted Theorem 3 partition (`Phase76Thin.finite_forms`, [Phase 76 §3](../../phase76/Results.md#3-theorem-2-a-second-partition-with-every-class-thin)). Then (H$_{6,1}$) holds. So for every real $x$, in particular $x=0$, some nonempty proper binary union $E$ makes $x+U(E)$ not normal in base $729$.

*Proof for LS-19.* (i) *Residual elements are eventually births.* By (T)(2) a column $l$ starts above $T_{l+1}$, and $j(n)\ge n$ because $j$ is strictly increasing. The union of the columns has at most $L(X)^2$ elements up to $X$ ([Phase 77 §4](../../phase77/Results.md#theorem-41-single-repair), "The residual"). So $\mathrm{rep}(n)\le2n+1+2L(\mathrm{rep}(n))^2<4n<T_{n+1}$ for large $n$. Hence $\mathrm{rep}(n)$ is the minimum of $D_{j(n)}$. (ii) *Almost every window holds a residual element.* For $j\ge3$ each $k=6$ window contains at least two consecutive odd integers: the $e$-length is $4.465$, and checker §B verifies $j<520$ exactly. A window with no residual element consists of column elements. The windows are disjoint, so at most $L(7J)^2+O(1)=o(J)$ of the first $J$ windows lack a birth. Thus $U_6$ has density $1>(1-1/729)^1$. *For LS-16* the same argument applies to the Phase 76 residual $D_0$. Its elements $2i+1$ are births of $B_i$ once $2i+1<\min D_{i+1}$, which holds for large $i$. $\square$

Choose only residual births as the $m(j)$: by (ii) the cuts that keep a candidate still have density $1$. Then the classes born at column marks are never selected, which includes every label outside $J$. Taking $S$ arbitrary on them gives uncountably many failing binary unions. Phase 76 §7.3 (Proposition 12) had asserted the LS-16 case as a paper proof with $k=12$. That proposition is itself the special case of Theorem 4.2 in which births are $G$-dense on intervals $[A,B]$ with $B-A\ge\delta B$. Then every late $U_{G+2}$-cut in those intervals is served, the run starts have density at least $\delta-o(1)$ for every $r$, and one chooses $r$ with $(1-3^{-G-2})^r<\delta/2$.

**Consistency control.** In the LS-15 partition the births are $1$ and the first marks of the positive classes. That is at most $1+L(X)\,\omega(L(X))$ births up to $X$, a density of zero. Each served $j$ uses its own birth, so $U_k$ has density zero and (H$_{k,r}$) fails for all $k,r$. This agrees with the kernel-verified LS-15, which makes every proper union normal.

**Remark 4.5: what steering cannot reach.** Steering fixes at most one base-$3^k$ digit per birth. When $\beta(X)=o(X)$ the steered positions have density zero and say nothing about frequencies. Letting $k$ grow does not help. In the tower-block and growing-gap partitions, births within range $\rho$ are $2\rho$-periodic, so $k=2\rho+2$ makes every cut of that range usable. Checker §D shows this for $\rho=5$, $k=12$. But the forbidden event "a zero base-$3^k$ digit" has measure $3^{-k}\to0$, and a single fixed $k$ is defeated as $\rho\to\infty$. Births of positive density with unbounded gaps and no dense clumps are not covered. The selection theorems of Kamae and Weiss for completely deterministic sets of positive density might reach that case. They are not used or checked here.

## 5. Task 2: the repair term, the alternating pattern, and a failed enlargement

### 5.1 The exact term

In [Phase 77 Theorem 4.1](../../phase77/Results.md#theorem-41-single-repair), with $D_l=\mathrm{col}_l\cup\{\mathrm{rep}(n):j(n)=l\}$, every bounded $c$ gives

$$
\sum_lc_lU(D_l)=\sum_lc_lU(\mathrm{col}_l)+\sum_{n\ge0}c_{j(n)}\,a_{\mathrm{rep}(n)} .
$$

The repair needs the second series to equal $a\,U(\mathrm{Res})+q$ with $q\in\mathbb Q$. That happens exactly when the tail

$$
\mathcal R_c(a,N')=\sum_{n\ge N'}\bigl(c_{j(n)}-a\bigr)\,a_{\mathrm{rep}(n)}
$$

vanishes for some integer $a$ and some $N'$. In Lean this is the hypothesis `ha : ∀ n, N ≤ n → c (j n) = a` of `Phase77Repair.identity`, whose correction `repairError` is a finite sum over `range N`. For binary $c$ that is not eventually constant on $J$, take $a=0$. The tail is the **residual subsum** $U(\mathrm{rep}(N_c))$ with $N_c=\{n:c_{j(n)}=1\}$, an infinite subsum of distinct terms. It lies in no countable family prescribed before the columns, because $\mathrm{rep}$ depends on the columns. Checker §E verifies the identity exactly on a truncated toy partition, with $q$ a sum over five groups. It also shows that for the alternating pattern the leftover is a subsum over all groups.

### 5.2 The alternating pattern on $J$

Let $c=1$ on $j(0),j(2),j(4),\dots$, $c=0$ on $j(1),j(3),\dots$, and $c=0$ off $J$. Then

$$
U(E_S)=\sum_{l\in S}U(\mathrm{col}_l)+U(\mathrm{rep}(2\mathbb N)).
$$

Suppose no column element lay below $X$. Then $\mathrm{rep}(n)=2n+1$ there, $\mathrm{rep}(2\mathbb N)$ would consist of the residues $1\bmod4$, and

$$
\sum_{m\equiv1\ (4)}\frac{2}{m3^m}=\operatorname{artanh}\tfrac13+\arctan\tfrac13=\tfrac12\log2+\arctan\tfrac13,
$$

by adding the series of $\operatorname{artanh}$ and $\arctan$ term by term. Checker §F confirms the identity to $10^{-150}$ with certified rational intervals, using the independent series $\log2=\sum1/(k2^k)$. The negative control is that residues $3\bmod4$ give $\tfrac12\log2-\arctan\tfrac13$. Each column element shifts the enumeration by one and swaps the two residue classes on the following stretch. So in the actual construction the leftover is $\tfrac12\log2$ plus $\arctan(1/3)$-type partial sums with signs flipping at the marks. The core list of LS-19 does not contain this number, and Corollary 4.4 does not decide it, because its $S$ is adaptive and need not alternate. **Whether the alternating union is normal is not decided.** We record this as inconclusive. Corollary 4.4 shows only that some binary union fails.

### 5.3 A subset selected after the partition

For the LS-16 and LS-19 partitions, Corollary 4.4 gives such a subset explicitly: it is binary, proper and nonempty, works for $x=0$, and fails in base 729. For the partition of Theorem 6.1 the steering has nothing to act on (§6), and no conclusion is drawn.

### 5.4 An enlargement that fails, with its exact failing term

One idea for enlarging LS-19 is to fix the residual layout in advance, so that residual subsums for a countable family of $J$-patterns can join the core background list. Unchosen candidates of the menus must then be placed in residual classes $\lambda(u)$ fixed in advance. When candidate $u$ becomes the mark of label $l$, it leaves class $\lambda(u)$. In a binary pattern $c$ its coefficient becomes $c_l-c_{\lambda(u)}$. That coefficient **vanishes** whenever the two labels receive the same value. On such candidates the variable phase in the Gram estimate of [Phase 76 Lemma 2](../../phase76/Results.md#24-one-outcome-for-all-finite-tests) disappears, and the average of $|F|^2$ over the pool keeps a fixed proportion of the unconditioned $|F_0|^2$. No choice of $\lambda$ avoids this for all patterns at once: for each $\lambda$ there is a binary pattern constant on $\{l\}\cup\lambda(\text{pool}_l)$. Relying on the background list instead requires $2^{(\text{pool size})}$ backgrounds, which is the barrier of §8. We record this route as closed for this method, not as a theorem about $\mathcal T$.

## 6. A thin repair whose births thin out

**Theorem 6.1** (*Paper proof*, using only the Kernel-verified facts (T) and the steps of the LS-19 proof). Let $\mathcal X$ be any countable list, $R\subseteq\mathbb N$ infinite, and $(C_n)$ any countable list of bounded integer patterns. There are a partition $(D_l)$ of $\mathcal O$ into infinite classes, finite sets $g_k$, and an infinite $J=\{j(0)<j(1)<\cdots\}\subseteq R$ with the following properties.

1. **Every class is thin**: $d_{D_l}(X)\le\max(1,L(X))$ for all $l$ and all $X\ge1$.
2. **The conclusions of LS-19 hold.** Every $C_n$ is eventually constant on $J$. Every bounded $c$ that is eventually equal to $a$ on $J$ satisfies $\sum_lc_lU(D_l)=a\ell+\sum_l(c_l-a)U(\mathrm{col}_l)+q$ with $q\in\mathbb Q$. For such $c$ that are nonconstant, $x+q'+\sum_lc_lU(D_l)$ is normal in every admissible base, for every $x\in\mathcal X$ and $q'\in\mathbb Q$. In particular, if $R$ is the even labels, $x+U(E_S)$ is normal for every nonempty set $S$ of odd labels and for every $S$ with $J\cap S$ finite or cofinite.
3. **The births are as few as Lemma 3.1 allows, up to a factor $L/(L-1)$.** For $L(X)\ge3$,

$$
\frac{\lceil\lfloor X\rfloor/2\rceil}{L(X)}\ \le\ \beta(X)\ \le\ \frac{X}{2(L(X)-1)}+\log_2X+2L(X)^2+2L(X)+2 .
$$

4. For every $k\ge3$ and $r\ge1$, (H$_{k,r}$) fails, so Theorem 4.2 does not apply.

*Construction.* Take the columns $\mathrm{col}_l$ given by (T) for the enlarged list $\{x+z\ell+q\}$ and the set $J$ of the LS-19 proof, which does not depend on the columns. Let $\mathrm{Res}=\mathcal O\setminus\bigcup_l\mathrm{col}_l$. Scan $\mathrm{Res}$ upward and cut it into consecutive **groups** $g_0,g_1,\ldots$. Group $g_k$ takes the next $\min(\max(1,\rho),k+1)$ residual elements of the current tower range $\rho$, closing early if the range ends. Put $D_l=\mathrm{col}_l\cup g_k$ if $l=j(k)$, and $D_l=\mathrm{col}_l$ if $l\notin J$.

*Thinness.* By (T)(2)–(3) a mark of column $l$ comes from a stage $s\ge l$ and exceeds $T_{s+1}$. So $d_{\mathrm{col}_l}(X)\le\#\{s:l\le s\le L(X)-2\}=\max(0,L(X)-1-l)$. The group of $l=j(k)$ lies in one range $\rho$ and has at most $\min(\max(1,\rho),k+1)\le\min(\max(1,\rho),l+1)$ elements, since $j(k)\ge k$. Through $X$ it contributes at most $\max(1,L(X))$ if $X$ lies in range $\rho$, and at most $\min(\rho,l+1)\le\min(L(X),l+1)$ afterwards. If $L(X)\le l+1$ the column contributes nothing, and the total is at most $\max(1,L(X))$. If $L(X)>l+1$ the total is at most $(l+1)+(L(X)-1-l)=L(X)$. The case $X=1$ needs $\max(1,\cdot)$: the element $1$ is residual by (T)(2), $L(1)=0$, and the class $j(0)$ contains it.

*Partition and infinitude.* The groups partition $\mathrm{Res}$, the columns partition the pool, and the columns are infinite by (T)(1).

*Identity and normality.* Each $g_k$ is finite, so $U(g_k)\in\mathbb Q$. If $c_{j(k)}=a$ for $k\ge N'$, then

$$
\sum_lc_lU(D_l)=\sum_lc_lU(\mathrm{col}_l)+\sum_kc_{j(k)}U(g_k)=a\ell+\sum_l(c_l-a)U(\mathrm{col}_l)+\sum_{k<N'}(c_{j(k)}-a)U(g_k).
$$

This uses $U(\mathrm{Res})=\ell-\sum_lU(\mathrm{col}_l)$. The last sum is rational, and normality follows from (T)(4) exactly as in [Phase 77 Thm 4.1(7)](../../phase77/Results.md#theorem-41-single-repair) with $\mathrm{rep}(n)$ replaced by $g_k$. The statement about odd labels is Phase 77 Cor. 4.2 verbatim.

*Births.* A class is born at the first element of its group or at a column mark. The marks up to $X$ number at most $L(X)^2$. Groups in range $\rho$ have exactly $\rho$ elements, except at most one closing group per range and the groups with $k+1<\rho$, of which there are fewer than $\rho$. Summing over $\rho\le L=L(X)$ with $T_{L-2}=\log_2T_{L-1}<\log_2X$ and $T_{L-1}<X$ gives the upper bound. The lower bound is Lemma 3.1. Hence $\beta(X)\le(\tfrac12+o(1))X/(L(X)-1)$. *(4):* every $j\in U_k$ uses a distinct birth $m\le kj+k$, so $\#(U_k\cap[1,J])\le\beta(kJ+k)=o(J)$. The run starts then have density $0<(1-3^{-k})^r$. $\square$

**Finite check** (checker §D, through $X=200001$). The checker builds hostile columns satisfying (T)(2)–(3) with consecutive odd marks: stage 0: $\{3\}$, stage 1: $\{5,7\}$, stage 2: $\{17,19,21\}$, stage 3: $\{65537,\dots,65543\}$. It confirms the partition of the odd integers, thinness at every $X$, the class of $1$ using the allowance $\max(1,0)$, and both bounds of item 3 at six values of $X$. Beyond 70000 births are exactly $10=2L$ apart. With $k=6$ the run densities are $0.435$, $0.035$, $0$ and $0$, compared with $(1-3^{-6})^r\approx0.999$. For contrast, the LS-19 layout has every $k=6$ cut usable on the same window. These are finite measurements. Item 4 is an asymptotic statement proved above, not certified by the prefix.

**What Theorem 6.1 adds.** The same family as LS-19 is covered. It is not larger. But the partition now escapes every obstruction of Theorem 4.2 type, whereas every LS-19 construction falls to Corollary 4.4. For oscillating binary patterns on $J$ the leftover is the subsum $\Psi(s)=\sum_ks_kU(g_k)$. The ratios satisfy $U(g_{k+1})/U(g_k)\approx3^{-2\rho}$, so the set $\{\Psi(s)\}$ is compact of box dimension $0$.

## 7. Sizes alone cannot refute the target

**Theorem 7.1** (*Paper proof*). Let $m_1<m_2<\cdots$ be odd integers with $\#\{t:m_t\le X\}=o(X)$, and let $\mathcal X$ be countable. Let $\theta_t$ be independent and uniform on $[0,1]$, and put $w_t=a_{m_t}(1+\theta_t/64)$. Almost surely, for every nonempty $S\subseteq\mathbb N$, finite or infinite, every $x\in\mathcal X$ and every integer base $b\ge2$, the number $x+\sum_{t\in S}w_t$ is normal in base $b$.

These weights satisfy everything Theorem 4.2 uses: $a_m\le w\le\tfrac{65}{64}a_m\le\tfrac98a_m$, and the weights born after $m_t$ total at most $\tfrac{65}{64}\cdot\tfrac18a_{m_t}=\tfrac{65}{512}a_{m_t}$.

*Proof.* Fix $b$, $x$ and $h\ne0$, and put $\lambda=\log_3b$. Work on dyadic blocks $[P,2P)$ with grid prefixes $[P,P+\lfloor iP/R'\rfloor)$, $0\le i\le R'$, normalized by $P$. Here $R'=\lceil1/\varepsilon_P\rceil$ and

$$
\varepsilon_P=\max\bigl(P^{-1/4},\,(\tau(3\lambda P)/P)^{1/4}\bigr)\to0,\qquad\tau(X)=\#\{t:m_t\le X\}.
$$

*Truncation.* Let $Q=\lceil2\lambda P+\log_3(8\pi|h|/\varepsilon_P)\rceil$. The weights with $m_t>Q$ total at most $3^{-Q}$ by (1.1). This changes each normalized prefix average by at most $2\pi|h|b^{2P}3^{-Q}/P\le\varepsilon_P/4$. So it suffices to control the $2^{\tau(Q)}$ truncated patterns $\sigma$.

*One pattern.* Let $\sigma$ be **active**: its first $1$ sits at $t_0$ with $m_{t_0}\le\lambda P/2$. Then $Y_\sigma=Z+c\,\theta_{t_0}$ with $c=a_{m_{t_0}}/64$ and $Z$ independent of $\theta_{t_0}$. The block average is a fixed function $G$ of $V=\{b^PY_\sigma\}$. The law of $b^PZ+b^Pc\theta$ mod $1$ has density within $1/\Lambda$ of $1$, where $\Lambda=b^Pc\ge b^{P/2}/(32\lambda P)$. So $\Pr(|G(V)|>\tfrac34\varepsilon)\le\mathrm{Leb}\{|G|>\tfrac34\varepsilon\}+1/\Lambda$. For uniform $v$ the base-$b$ digits are i.i.d. Truncate $e(hb^iv)$ to the $K$ digits after position $i$, with error at most $2\pi|h|b^{-K}\le\varepsilon/4$ and $b^K>|h|$, so that each truncated term has mean zero. Then Hoeffding's inequality on each residue class mod $K$ gives $\mathrm{Leb}\{|G|>\tfrac34\varepsilon\}\le4K\exp(-\varepsilon^2P/(32K))$.

*Union bound.* The probability that some active $\sigma$ has some grid prefix average above $\tfrac34\varepsilon_P$ is at most

$$
2^{\tau(Q)}(R'+1)\Bigl(4K\,e^{-\varepsilon_P^2P/(32K)}+32\lambda P\,b^{-P/2}\Bigr).
$$

Here $\tau(Q)\le\varepsilon_P^4P$ and $K=O(\log(1/\varepsilon_P))$, so $\varepsilon_P^2P/(32K)-\tau(Q)\ln2\ge\varepsilon_P^2P/(64K)\ge P^{1/2}/(64K)$ for large $P$. The bound is therefore summable over $P=2^q$. By Borel–Cantelli, almost surely only finitely many blocks are bad.

*Conclusion.* Fix a nonempty $S$. Its first element $t_0$ is fixed, so for all large $P$ the truncation of $S$ is active. All grid prefix averages are then at most $\varepsilon_P$. A partial block differs from a grid prefix by at most $P/R'+1$ terms, and the blocks up to $N$ have total length at most $2N$. So $N^{-1}\sum_{n<N}e(hb^nY)\to0$. Taking the countable intersection over $(b,x,h)$ and applying Weyl's criterion completes the proof. $\square$

**Corollary 7.2: limitation of size-only arguments** (*Paper proof*). Take any argument that, from the birth set and from the bounds $w(m)\ge a_m$, $w(m)\le\tfrac98a_m$ and a total of at most $\tfrac{65}{512}a_m$ for later-born classes, produces a nonempty binary $S$ with $x+\sum_{S}w$ non-normal. No such argument applies to a birth set of density zero. Thin partitions with births of density zero exist (Theorem 6.1, Example 3.3). So no obstruction of this kind refutes $\mathcal T$. A universal negative answer must use more of the arithmetic of the class sums than their sizes. *Proof.* Theorem 7.1 supplies admissible weights for which no such $S$ exists. $\square$

Theorem 7.1 is a statement about a model. Its weights are not class sums of a partition. In particular it says nothing about $\ell$, and its full sum is normal only because nothing ties it to $\log2$.

## 8. Charging the patterns

**Proposition 8.1** (*Paper proof*; numbers by Finite certificate, checker §G). Let $\Omega$ be a finite set with the uniform measure, and $A_1,\dots,A_N$ events. If $\sum_i\Pr(A_i)<1$, then fewer than $|\Omega|$ of the $A_i$ are nonempty. At stage 1 of the Phase 76 construction ($R=32$, $p=31$, $K_s=s+1$ as in the Lean module), one stage together with its lookahead has $|\Omega|\le(p^{2R})^5<2^{1590}$ outcomes. The first shell has $M=2^{16R^2}=2^{16384}$ and $L(M)=5$. By Lemmas 3.1–3.2, a thin partition has at least $2^{\lceil2^{16383}/5\rceil}$ distinct binary restrictions visible there.

*Proof.* Each nonempty event has probability at least $1/|\Omega|$. $\square$

So a union bound over binary restrictions can succeed at a shell only by showing that all but fewer than $2^{1590}$ of at least $2^{2^{16380}}$ restrictions pass for **every** selection. That amounts to a deterministic proof. Equivalently, the per-test Phase 76 bound $2K/B+p^{-4R}\ge31^{-128}$ would have to be multiplied by $2^{\beta(2M)}$, and the product exceeds $1$ by a factor larger than $2^{2^{16380}-640}$. This is the precise cost of "charging the number of patterns against the actual error bound". The Phase 76 menus are too small by a doubly exponential factor. Any successful charging needs at least $\beta(2M)\log2\ge(M/L(2M))\log2$ bits of selection randomness *per shell*. Only a residual randomized at density of order $1/L$ can supply this, not sparse marks. Theorem 7.1 shows the charging closes when each class carries continuous randomness at its own scale.

**Remark 8.2: the diagonal must stay excluded.** Uniform shell control over *all* restrictions $\sigma$ would include, at each shell $M$, a union containing every class born at or below $2M$ and missing only later ones. Such $S$ are proper, and their shell digits agree with those of $\ell$ up to $3^{-2M}$. So uniform control over all $\sigma$ would prove $\ell$ normal. Any uniform formulation must restrict to restrictions that are nonconstant on the classes born at or below $M/2$. The question in §13 is posed that way.

## 9. Adversarial stress tests

1. **Growing gaps against Theorem 4.2.** The partitions of Example 3.3 and Theorem 6.1 are thin, with $\beta(X)=O(X/L(X))$ and gaps between births tending to infinity in each range. For every fixed $k,r$, (H$_{k,r}$) fails. Theorem 4.2 is therefore not a universal obstruction, and no universality is claimed. Within one range the births are periodic, so a finite prefix can satisfy the hypothesis for a large $k$: checker §D, $k=12$ at $L=5$. That is exactly why the hypothesis is a $\limsup$ and why a prefix certifies nothing.
2. **LS-15 consistency.** Its births have density zero, so Theorem 4.2 is silent there, in agreement with the kernel-verified LS-15.
3. **Small values of $\log^*$.** At $X=1$ the bound needs $\max(1,\cdot)$, as Theorem 6.1 and checker §D confirm. The windows (4.1) are verified to contain two consecutive odd integers for $3\le j<520$ when $k=6$, and $G/2$ consecutive odd integers for $4\le j<420$ when $k=G+2$, $G\le10$. The proofs give all larger $j$.
4. **Prefixes and infinite extensions in the steering.** Each steered decision is valid for every continuation of the later decisions: Lemma 4.1 quantifies over all $\tau\in[0,T_0]$. Checker §C runs the steering with exact rationals for $x\in\{0,\ 1/7,\ -5/11\}$ on births up to $461$. It steers 77 cuts with no failure, and verifies afterwards that the base-729 digit at each of the 77 cuts is nonzero for every possible tail.
5. **Translations.** Theorem 4.2 and Corollary 4.4 hold for every real $x$, in particular for $x=0$. They never use a translation chosen after the partition. Their coefficients are $0$ and $1$.
6. **Hostile model.** Theorem 7.1 is the hostile example against any size-only obstruction.

## 10. Comparison with the strongest prior results

| Prior statement (location) | Relation to this note |
|---|---|
| LS-15 / posted Thm 2 (partition.txt pp. 2–6; Phase 76 §2) | All unions, with class 0 not thin and births of density zero. Consistent with Theorem 4.2. The target asks for both properties at once. |
| LS-16 / posted Thm 3 (Phase 76 §3) | Fails $\mathcal T$ (Cor. 4.4, base 729). Phase 76 §7.3 had stated this as a paper proof in base $3^{12}$. |
| Phase 76 Prop. 12 (§7.3) | A special case of Theorem 4.2, which needs only dense runs of usable cuts rather than dense proportional windows. |
| LS-18 (Phase 76 §7.2, `bounded_gap_refutes_goalA`) | Cor. 4.3 is its binary form, with the same gap hypothesis, in base $3^{G+2}$. LS-18 uses signed coefficients and reaches every base. |
| LS-19 (Phase 77 §4, `Phase77Repair.repair`) | Every partition its proof produces fails $\mathcal T$ (Cor. 4.4). Theorem 6.1 keeps all its conclusions and escapes Theorem 4.2. |
| BA-309 | Respected: no translation is chosen after the partition. |
| LS-14 (cost of a worst-case translation) | Not used. Q79 below is its analogue for sets of backgrounds of dimension zero. |

## 11. Proved here, inherited, still assumed

- **Inherited (Kernel-verified):** the facts (T) about the Phase 76 columns ([Phase 77 §4](../../phase77/Results.md#input-from-the-thin-partition-construction)); the LS-19 diagonal choice of $J$; normality of the core forms (T)(4); and the fact that nonzero rational multiples of normal numbers are normal (used by Phase 76 `rational_forms`). Theorem 6.1 uses only these.
- **Proved here (paper proofs):** Lemmas 3.1–3.2, Example 3.3, Lemma 4.1, Theorem 4.2, Corollaries 4.3–4.4, Theorem 6.1, Theorem 7.1, Corollary 7.2, Proposition 8.1 and Remark 8.2.
- **Finite certificates:** the constants and window coverage of §4, the finite steering run, the thin layouts through $200001$, the truncated repair identity, the $\arctan$ identity to $10^{-150}$, and the cost numbers. Each proves only its finite statement.
- **Classical inputs:** Weyl's criterion, Hoeffding's inequality and Borel–Cantelli in Theorem 7.1, and the equivalence of normality in bases $b$ and $b^k$ (Maxfield 1953), which is used only in a remark.
- **Still assumed or open:** $\mathcal T$ itself; normality of the alternating union of §5.2; normality of $U(D_0)$ for the tower-block partition; the regime of births with positive density and no dense clumps; any Lean formalization of this note.

## 12. Replay

From this folder, with Python 3.12 or 3.13 and the standard library only:

```sh
python3 -I -B checker.py > out.txt; echo $?      # 0
diff out.txt expected_output.txt                  # no output
python3 -I -B -O checker.py | diff - expected_output.txt
```

Recorded outcome on 20 December 2026: exit status 0 under Python 3.13.13 and 3.12.2, with and without `-O`. All three outputs match `expected_output.txt` after normalizing line endings (Windows writes CRLF to a redirected stdout; the committed file and Linux output use LF). The file has 75 lines and ends with `ALL CHECKS PASSED`. The run takes about 1 s.

| File | SHA-256 |
|---|---|
| `checker.py` | `96bcf7101c1f14cb722f0a02edc87853a82078c6d487fb621db3b2f1eba6186a` |
| `expected_output.txt` (LF line endings, as committed) | `e59ac796e1875b6a63701a466c77245994ca641d502055c4eab72c5b93514e67` |

Sections of the checker: A, constants of Lemma 4.1 with a negative control; B, the windows (4.1); C, steering with exact rationals, with two controls; D, the layouts of Example 3.3, Theorem 6.1 and LS-19; E, the repair identity; F, the $\arctan$ identity with its control; G, Proposition 8.1. The line `INFO` in §C records a finite measurement only: a fixed non-adaptive union has 1 zero base-729 digit at the same 77 cuts.

## 13. Phase 79 handoff: one fixed-background cost question

**Q79 (dimension-zero backgrounds at log-star cost).** Let $\gamma_1>\gamma_2>\cdots>0$ with $\gamma_{k+1}\le3^{-g(k)}\gamma_k$ and $g(k)\to\infty$. Then $C=\{\sum_ks_k\gamma_k:s\in\{0,1\}^{\mathbb N}\}$ is compact of box dimension $0$. Fix $C$ before the selection. **Is there one $D\subseteq\mathcal O$ with $d_D(X)\le L(X)$ for all $X\ge1$ such that $y-U(D)$ is normal in base $3$ for every $y\in C$?**

- Known: yes for countable $C$ (LS-12). No if $C$ may depend on $D$: take $y=U(D)$, the BA-309 mechanism. Cost at least $L(X)-O(1)$ for one worst-case $y$ (LS-14).
- Why this question: the oscillating binary patterns on $J$ in Theorem 6.1 contribute exactly a set of this kind, $\Psi(s)=\sum_ks_kU(g_k)$ with $g(k)\approx2L$. A positive answer is the missing input for $\mathcal T$ on growing-gap layouts, after the residual layout is made independent of the column selection. That independence is the obstacle recorded in §5.4.
- Discriminating first test: the covering number of $C$ at precision $3^{-2M}$ is $2^{o(M)}$, but the selection has at most $L(2M)\log_2(2M)$ bits below $2M$. By Proposition 8.1 a union bound cannot decide Q79. A proof must be deterministic for all but a negligible part of $C$ at each shell, or a counterexample must exploit the dimension-zero structure. The first case to settle is $g(k)=2k$.

## References

- H. Weyl, Über die Gleichverteilung von Zahlen mod. Eins, *Math. Ann.* 77 (1916), 313–352. DOI 10.1007/BF01475864. Weyl's criterion, used in §§4, 7.
- W. Hoeffding, Probability inequalities for sums of bounded random variables, *J. Amer. Statist. Assoc.* 58 (1963), 13–30, Theorem 2. Applied in §7 to independent bounded real and imaginary parts.
- J. E. Maxfield, Normal *k*-tuples, *Pacific J. Math.* 3 (1953), 189–196. Normality in base $b$ is equivalent to normality in base $b^k$. Used only in the remark after Cor. 4.3.
- T. Kamae, Subsequences of normal sequences, *Israel J. Math.* 16 (1973), 121–149; B. Weiss, Normal sequences as collectives, Proc. Symp. Topological Dynamics and Ergodic Theory, Univ. of Kentucky (1971). Mentioned in Remark 4.5 as a possible route only. The hypotheses were not checked and nothing here depends on them.
- Repository sources: [partition.txt](../../../papers/public-2612/normal-partitions/source/partition.txt), [post-posting check](../../../papers/public-2612/README.md#post-posting-check), [Phase 76 notes](../../phase76/Results.md), [Phase 77 §4](../../phase77/Results.md#4-repairing-a-thin-partition), [Phase77Repair.lean](../../../NormalityChecker/Phase77Repair.lean), [Phase76Adversary.lean](../../../NormalityChecker/Phase76Adversary.lean), [Phase76Partition.lean](../../../NormalityChecker/Phase76Partition.lean), [Phase76Union.lean](../../../NormalityChecker/Phase76Union.lean), [BA-309](../../../docs/barriers.md#ba-309), and [LS-12 to LS-19](../../../docs/results.md#ls-12).
