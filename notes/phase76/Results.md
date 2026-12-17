# Partitions of the logarithm series, and the first-order prime decimal

This note records two groups of results with human-readable proofs. The first concerns one-time selections from the series for $\log 2$ that make whole families of linear forms normal in every base divisible by three. The second is a first-order, uniform-in-the-cutoff description of the digits of the Copeland–Erdős decimal $0.2357111317\ldots$, with exact rational certificates.

**Provenance and review.** The mathematics was developed with substantial AI assistance. Statements marked *Kernel-verified* are checked by the Lean kernel in the modules linked below. Every other proof here is a paper proof. The cross-model reviews behind this note are internal and are not independent human peer review. No claim of priority is made. Nothing here proves that $\log 2$ is normal, or that any particular ternary digit recurs in $\log 2$, $\sqrt2$, $e$ or $\varphi$.

**Public preprints.** The main statements already appear in three shared preprints by Christopher Anderson (December 2026):

- [Normal subsums of the logarithm series at iterated-logarithm cost](https://www.alphaxiv.org/abs/2612.normal-subsums-logarithm) (PDF version 1.4, platform v1), called the *Subsums* preprint below;
- [Normal subsums for every nonempty proper union in a partition of the logarithm series](https://www.alphaxiv.org/abs/2612.normal-partitions-logarithm), the *Partitions* preprint (platform v1);
- [First-order discrepancy of the Copeland–Erdős decimal](https://www.alphaxiv.org/abs/2612.copeland-erdos-discrepancy) (PDF version 1.1, platform v1), the *Prime decimal* preprint.

## Contents of this note

| § | Result | Evidence | Lean | Preprint |
|---|---|---|---|---|
| [2](#2-theorem-1-one-partition-for-all-unions-and-all-bounded-patterns) | One partition for all bounded nonconstant patterns and all proper unions | Kernel-verified existence; the probabilistic form is a paper proof | [Phase76Union](../../NormalityChecker/Phase76Union.lean), [Phase76Pool](../../NormalityChecker/Phase76Pool.lean), [Phase76Partition](../../NormalityChecker/Phase76Partition.lean) | Partitions, Theorems 1–2 |
| [3](#3-theorem-2-a-second-partition-with-every-class-thin) | A second partition with every class thin and every finite integer form normal | Kernel-verified | [Phase76Thin](../../NormalityChecker/Phase76Thin.lean) | Partitions, Theorem 3 |
| [4](#4-theorem-3-a-sparse-part-transcendental-over-a-countable-field) | A sparse subsum transcendental over a countable field containing $\log 2$ | Kernel-verified, with one external input | [Phase76Avoid](../../NormalityChecker/Phase76Avoid.lean) | |
| [5](#5-the-prime-decimal-first-order-profile) | First-order profile, digit intervals and discrepancy enclosures for the prime decimal | Paper proof with classical external inputs, plus finite certificates | | Prime decimal |
| [6](#6-reviewed-extensions-of-theorem-1) | Cost lower bound, computability, joint distribution, rational scalings and finite combinations of unions | Lean-supported paper proof, Kernel-verified, or paper proof | [Phase76Adversary](../../NormalityChecker/Phase76Adversary.lean), [Phase76UnionForms](../../NormalityChecker/Phase76UnionForms.lean) | Partitions §5 for the joint statement |
| [7](#7-limits-of-combining-the-two-partitions) | Limits: the quantifier order, and a binary obstruction to the simplest combination | Kernel-verified and paper proof | [Phase76Adversary](../../NormalityChecker/Phase76Adversary.lean) | |

## 1. Notation

Let $\mathcal O$ be the set of positive odd integers. For $m\in\mathcal O$ put $a_m=2/(m3^m)$, and for $D\subseteq\mathcal O$ put $U(D)=\sum_{m\in D}a_m$. Integrating the geometric series for $2/(1-t^2)$ from $0$ to $1/3$ gives
$$
U(\mathcal O)=\log 2=:\ell .
$$
Let $T_0=1$, $T_{j+1}=2^{T_j}$, and $L(X)=\min\{j:X\le T_j\}$ for real $X\ge1$. Let $d_D(X)=\#\{m\in D:m\le X\}$.

A **partition** is a sequence $(D_i)_{i\ge0}$ of pairwise disjoint infinite subsets of $\mathcal O$ with union $\mathcal O$. Write $W_i=U(D_i)$. Then $W_i>0$ and $\sum_iW_i=\ell$. A base $b$ is **admissible** if $b\ge3$ and $3\mid b$. A real number is **normal in base $b$** if every word of length $r\ge1$ has limiting frequency $b^{-r}$ among the overlapping starting positions. By Weyl's criterion this holds exactly when $\{b^nx\}$ is uniformly distributed modulo one, that is, when
$$
\frac1N\sum_{n<N}e(hb^nx)\to0\qquad(h\in\mathbb Z\setminus\{0\}),\qquad e(t)=\exp(2\pi it).
$$
Nonzero rational multiples of a normal number are normal. Every rational number fails to be normal. In particular $0$ is not normal.

A sequence $c:\mathbb N\to\mathbb Z$ is **bounded** if $\sup|c_i|<\infty$ and **nonconstant** if $c_i\ne c_j$ for some $i,j$. For bounded $c$ the series $\sum_ic_iW_i$ converges absolutely.

## 2. Theorem 1. One partition for all unions and all bounded patterns

**Theorem 1** (*Kernel-verified existence*: [Phase76Union.all_unions](../../NormalityChecker/Phase76Union.lean)). Let $\omega:\mathbb N\to\mathbb N$ be nondecreasing with $\omega(n)\to\infty$. Let $(x_i)_{i\ge0}$ be any list of real numbers containing $0$. There is one partition $(D_i)_{i\ge0}$ such that all of the following hold.

1. For every real $X\ge1$ and every $i\ge1$, $d_{D_i}(X)\le L(X)$, and for the union $E=\bigcup_{i\ge1}D_i$, $d_E(X)\le L(X)\,\omega(\max(1,L(X)))$.
2. For every bounded nonconstant $c$, every $i$ and every admissible $b$, the number $x_i+\sum_{l\ge0}c_lW_l$ is normal in base $b$.
3. Consequently, for every nonempty proper $S\subset\mathbb N$ (arbitrary, even noncomputable) and every admissible $b$, the number $U\big(\bigcup_{i\in S}D_i\big)$ is normal in base $b$.

The partition is chosen first. The list, the pattern $c$, the entry $x_i$ and the base $b$ are chosen afterwards. The Lean statement has no upper bound for $\ell$ among its hypotheses and uses classical existence. It asserts nothing about $\ell$ itself: the full union, with $c$ constant, is excluded, because $c\equiv1$ gives $\sum_iW_i=\ell$.

Part 3 follows from part 2 with $x=0$ and $c=\mathbf 1_S$, which is bounded and nonconstant exactly when $S$ is nonempty and proper.

### 2.1 Reduction

Since $\sum_lW_l=\ell$,
$$
x_i+\sum_{l\ge0}c_lW_l=(x_i+c_0\ell)+\sum_{l\ge1}(c_l-c_0)W_l .
$$
Replace the list by $\{x_i+k\ell:i\ge0,\ k\in\mathbb Z\}$, which is countable and contains $0$. The pattern $d_l=c_l-c_0$ on positive labels is bounded, and it is nonzero somewhere because $c$ is nonconstant. It therefore suffices to find a partition so that for every listed background $y$ and every bounded integer sequence $d$ on the positive labels with some $d_l\ne0$, the number $y+\sum_{l\ge1}d_lW_l$ is normal in every admissible base.

### 2.2 The construction

Work in stages $j=1,2,\ldots$ Put $R_1=32$, $R_{j+1}=2^{R_j}$ and $K_j=\min(j,\omega(j))$. At stage $j$ write $R=R_j$, $K=K_j$, let $p$ be the largest prime $\le R$, and consider the candidate indices
$$
m=p^{8R}u,\qquad u=1+6p(p-1)t\le p^{2R},\ t=0,1,2,\ldots
$$
There are $B\ge p^{2R-2}/6$ of them. Deal the values of $t$ cyclically among the labels $1,\ldots,K$. Each label's pool then has at least $B/(2K)$ candidates. Select one candidate from each pool. Every index $m$ is odd and prime to $3$, because $p\ge5$ and $u\equiv1\pmod 6$. The ranges $[p^{8R},p^{10R}]$ of successive stages are disjoint, because primes do not decrease and $8R_{j+1}>10R_j$.

Label $i\ge1$ receives the selected index at every stage $j$ with $K_j\ge i$. These sets are disjoint and infinite. The class $D_0$ consists of all unselected odd integers. It contains every odd multiple of $3$.

*Counts.* A stage-$j$ index exceeds $T_j$, because it is at least $p^{8R_j}\ge2^{R_j}$ and $R_j\ge T_j$. So if $X$ reaches stage $j$ then $L(X)\ge j+1$. A positive label has at most one selected index per stage, hence at most $j\le L(X)$ through $X$, and the union of positive labels has at most $\sum_{s\le j}K_s\le j\,\omega(j)\le L(X)\,\omega(\max(1,L(X)))$. This proves part 1. Whichever candidate is selected at each stage, the parts of the theorem that concern counts hold. It remains to choose the candidates so that part 2 holds.

### 2.3 Pairwise cancellation

**Lemma 1.** Let $b<p$ be admissible, $H$ a nonzero integer with $|H|\le R^2$, and $u\ne v$ two candidates at the same stage with $m_u=p^{8R}u$, $m_v=p^{8R}v$. For every shell $[M,2M)$ with $p^{16R}\le M$,
$$
\Big|\frac1M\sum_{M\le n<2M}e\big(Hb^n(a_{m_u}-a_{m_v})\big)\Big|\le p^{-4R}.
$$

*Proof.* Write $a_{m_u}-a_{m_v}$ with the common denominator $m_um_v3^{m_u+m_v}$. The numerator contains
$$
m_v3^{m_v}-m_u3^{m_u}=p^{8R}\,(v3^{m_v}-u3^{m_u}).
$$
Because $m_v-m_u=p^{8R}(v-u)$ is divisible by $p^{8R-1}(p-1)$, the order of the unit group modulo $p^{8R}$, we have $3^{m_v}\equiv3^{m_u}\pmod{p^{8R}}$. So $v3^{m_v}-u3^{m_u}\equiv(v-u)3^{m_u}\pmod{p^{8R}}$, and its $p$-adic valuation equals $v_p(v-u)<2R$. The denominator contains $p^{16R}$ exactly, because $p\nmid uv$. So $a_{m_u}-a_{m_v}$ has $p$-adic valuation $-8R+v_p(v-u)$, which lies in $[-8R,-6R)$. The factor $H$ cancels fewer than $R$ further powers of $p$. Since $M$ exceeds $m_u+m_v$ and $\log_2(uv)$, the factor $b^n$ cancels the powers of $3$ and every prime of $uv$ dividing $b$. Hence for $n\ge M$ the number $Hb^n(a_{m_u}-a_{m_v})$ reduces to $A/q$ with $(A,q)=1$,
$$
q=p^aw,\quad 5R<a\le8R,\quad w\mid uv,\quad(w,bp)=1 .
$$

Let $d$ be the order of $b$ modulo $p$ and $t=v_p(b^d-1)$. Then $1\le t<p$. By the binomial theorem the order of $b$ modulo $p^a$ is $dp^{a-t}$. Let $P$ be the order of $b$ modulo $q$, the least common multiple of that and the order modulo $w$. As $p^{a-t}>p^{4R}>w$, the number $b^{P/p}$ is $\equiv1\pmod w$ and modulo $p^{a-1}$ but not modulo $p^a$. Write $b^{P/p}=1+cq/p$ with $p\nmid c$. For fixed $s$ the $p$ phases $Ab^{s+rP/p}/q$, $0\le r<p$, differ modulo one by successive multiples of $cAb^s/p$, because $q\mid(q/p)^2$. Their exponentials sum to zero. The orbit of $n\mapsto Ab^n/q$ has period $P$, so complete periods contribute zero. The incomplete period is shorter than $P<q\le p^{12R}$, and $p^{12R}/M\le p^{-4R}$. $\square$

### 2.4 One outcome for all finite tests

At stage $j$ consider the dyadic shells $[M,2M)$ with $M=2^k$ and $16R^2\le k<16(2^R)^2$. These cover all large exponents $n$ of $b^n$, and there are fewer than $16\cdot4^R$ of them, each with $M\ge p^{16R}$. For each test consisting of

- a listed background $y=x_i$ with $i\le R$, an admissible $b<p$, a frequency $1\le h\le R$, and a grid length $0\le\lambda\le R$,
- an integer vector $a=(a_1,\ldots,a_{K_{j+1}})\in[-R,R]^{K_{j+1}}$ not zero on the first $K$ labels,

put $Y=y+\sum_{l\le K_{j+1}}a_lU(\text{indices chosen for label }l\text{ through stage }j+1)$, with the same coefficient at every stage, and consider
$$
F=\frac1M\sum_{M\le n<M+\lambda M/R}e(hb^nY),
$$
normalized by the full shell length $M$. The next stage's terms are included in $Y$ because they can become visible near the end of a shell.

**Lemma 2.** Condition on every choice except the one at a label $i_0$ on which $a$ is nonzero. If the pool for $i_0$ has $m$ candidates, then the average of $|F|^2$ over that pool is at most $1/m+p^{-4R}$.

*Proof.* The variable part of the phase is $e(Hb^na_{m_u})$ with $H=ha_{i_0}$, so $1\le|H|\le R^2$. Put $v_u(n)=e(Hb^na_{m_u})$ and use the normalized inner product on the shell. The Gram matrix of $(v_u)$ has diagonal $1$ and off-diagonal entries of modulus at most $p^{-4R}$ by Lemma 1. By the row-sum bound its operator norm is at most $1+(m-1)p^{-4R}$. The remaining phases, and the indicator of a partial shell, give one fixed vector $f$ of norm at most one. Then $F=\langle f,v_u\rangle$, and
$$
\sum_u|\langle f,v_u\rangle|^2\le\big(1+(m-1)p^{-4R}\big)\|f\|^2 .
$$
Dividing by $m$ gives the claim. $\square$

Since $m\ge B/(2K)$, Markov's inequality and a union bound over all the finitely many tests show that the probability that some test at stage $j$ has $|F|>1/R$ is at most $5600\,jR^6(2R+1)^{j+1}(4/25)^R<1/16$. This estimate is summable in $j$. Because the bound holds against every fixed choice of the other labels and of the next stage's tuple, the selection can be made stage by stage with one stage of lookahead: average over the next stage's menu, discard the tuples having too many bad continuations, and take the first surviving tuple. The Lean module [Phase76Pool](../../NormalityChecker/Phase76Pool.lean) carries this out with explicit integer arithmetic, including the case where the base shares factors with $uv$, and [Phase76Partition](../../NormalityChecker/Phase76Partition.lean) identifies the resulting truncated characters with the grid of tests. Alternatively, independent uniform choices and Borel–Cantelli give one outcome of probability one. The quantifier matters. A union of events indexed by individual infinite coefficient sequences would be uncountable. The tests above range over finite restrictions of the pattern, so no such union occurs.

### 2.5 From finite tests to every infinite pattern

Fix the outcome. Only now choose a bounded pattern $d$ on positive labels with some $d_l\ne0$, a listed background $y$, an admissible base $b$ and a harmonic $h\ne0$. As $j\to\infty$ the first nonzero label is active, $K_j$ and $p$ tend to infinity, and the bounds $R\ge|d_l|$, $R\ge i$, $R\ge h$ and $b<p$ hold. At every late stage the finite pattern through label $K_{j+1}$ is one of the tests, up to the harmless convention that its entries on the first $K_j$ labels are not all zero.

The indices chosen after stage $j+1$ are all at least $m_*=5^{8R_{j+2}}$ with $R_{j+2}=2^{2^R}$, and are distinct, so the unexposed part of the linear form has modulus at most $2C\sum_{m\ge m_*}3^{-m}=C\,3^{1-m_*}$ for $C=\sup|d_l|$, using $a_m\le2\cdot3^{-m}$ and distinctness of the indices. Multiplied by $2\pi hb^{2M}$ this is $o(1/R)$ uniformly over the shells of the stage, since $\log m_*$ grows like $2^{2^R}$ while $\log(2M)=O(4^R)$. A partial shell differs from a grid prefix by at most $M/R+1$ summands. Summing over shells, and noting that the shells up to the one containing a cutoff $N$ have total length at most $2N$, the averages $\frac1N\sum_{n<N}e(hb^nY)$ have limsup of modulus at most $2/R$ for every sufficiently late stage. Hence the limit is zero, and Weyl's criterion gives normality. Negative $h$ follow by conjugation.

There is no uniform starting stage for all infinite patterns. The stage after which a given pattern is covered depends on the pattern. This proves Theorem 1. $\blacksquare$

**Scope.** The Lean module proves existence with the stated quantifier order. It does not give an algorithm and does not treat $\omega$ or the list as computable. See [§6](#6-reviewed-extensions-of-theorem-1) for the effective version.

## 3. Theorem 2. A second partition with every class thin

**Theorem 2** (*Kernel-verified*: [Phase76Thin.finite_forms](../../NormalityChecker/Phase76Thin.lean)). Let $(x_i)_{i\ge0}$ be any list of reals. There is a partition $(B_i)_{i\ge0}$ such that

1. $d_{B_i}(X)\le\max(1,L(X))$ for every $i\ge0$ and every real $X\ge1$;
2. for every finite set $s$ of labels, every integer vector $(c_l)_{l\in s}$ not all zero, every $i$ and every admissible $b$, the number $x_i+\sum_{l\in s}c_lU(B_l)$ is normal in base $b$.

The Lean statement also records that the classes are positive, infinite and disjoint with $\sum_iU(B_i)=\log2$.

*Proof.* Apply the construction of Theorem 1 with the enlarged list $\{x_i+q:i\ge0,\ q\in\mathbb Q\}$ and with $K_j=j$, the choice made in the Lean module. Every positive class $D_i$ then satisfies $d_{D_i}(X)\le L(X)$ by part 1 of Theorem 1. Relabel $B_i=D_{i+1}$ and then redistribute the residual class $D_0$ by giving the odd integer $2i+1$, if it lies in $D_0$, to $B_i$. Each odd integer receives exactly one label this way. A class $B_i$ receives at most one added index. Through a cutoff $X$ that reaches stage $j$ the class has at most $j$ selected indices and one added index, so $d_{B_i}(X)\le j+1\le L(X)$. Before any stage is reached it has at most one index, which is why the bound is $\max(1,L(X))$.

For a finite form $\sum_{l\in s}c_lU(B_l)$ the added indices contribute a finite rational sum $r$. The rest is $\sum_{l\ge1}d_lW_l$ with $d$ bounded, equal to $c_{l-1}$ for $l-1\in s$ and zero elsewhere, in particular zero at label $0$, and nonzero somewhere. So $d$ is bounded and nonconstant. Theorem 1 with background $x_i+r$ gives normality. $\blacksquare$

**Scope.** The conclusion is for finite forms. The added rational terms need not sum to a rational number over an infinite subcollection, so nothing is claimed for infinite sums over the repaired classes. See [§7](#7-limits-of-combining-the-two-partitions) for what fails if one tries to keep Theorem 1 and Theorem 2 on one partition.

## 4. Theorem 3. A sparse part transcendental over a countable field

**Theorem 3** (*Kernel-verified*: [Phase76Avoid.avoid](../../NormalityChecker/Phase76Avoid.lean), with [Phase76Avoid.Split.independent_iff](../../NormalityChecker/Phase76Avoid.lean) and [appendix_one](../../NormalityChecker/Phase76Avoid.lean)). Let $F\subset\mathbb R$ be a countable subfield containing $\ell=\log2$. There is a nonempty set $D\subset\mathcal O$ with $1\notin D$ and $d_D(X)\le L(X)$ for all $X\ge1$, such that, with $U=U(D)$ and $V=U(\mathcal O\setminus D)$,

- $U,V>0$ and $U+V=\ell$;
- $U$ is transcendental over $F$;
- for every real $z$ algebraic over $F$, all rationals $c\ne d$ and all admissible $b$, the number $z+cU+dV$ is normal in base $b$;
- the pair $(U,V)$ is algebraically independent over $\mathbb Q$ if and only if $\ell$ is transcendental over $\mathbb Q$.

The transcendence of $\log2$ is an *External input*: it follows from the Hermite–Lindemann theorem, which the module takes as an explicit hypothesis `RealHermiteLindemann` and does not prove. The stated equivalence, and everything else in the theorem, is kernel-verified without it.

*Proof.* Let $K$ be the real algebraic closure of $F$. It is countable. List its elements as $z_0,z_1,\ldots$ (with repetitions allowed). The single-subsum theorem of the Subsums preprint ([Phase75Normal.all_words](../../NormalityChecker/Phase75Normal.lean)) gives one $D$ with $d_D(X)\le L(X)$ and $1\notin D$ such that $z_i-U(D)$ is normal in every admissible base, for every $i$.

If $U$ were algebraic over $F$ then $U=z_i$ for some $i$, and $z_i-U=0$ would be normal, which is false. So $U$ is transcendental over $F$.

For $z\in K$ and rationals $c\ne d$,
$$
z+cU+dV=z+d\ell+(c-d)U=(d-c)\Big(\frac{z+d\ell}{d-c}-U\Big),
$$
and $(z+d\ell)/(d-c)\in K$, so the bracket is normal and so is its nonzero rational multiple. The excluded case $c=d$ is genuinely false, since $z=-d\ell$ gives $0$.

For independence, note that $V=\ell-U$ so $\mathbb Q(U,V)=\mathbb Q(U,\ell)$. Since $U$ is transcendental over $F\supseteq\mathbb Q(\ell)$, $U$ is transcendental over $\mathbb Q(\ell)$. If $\ell$ is transcendental over $\mathbb Q$, then $(U,\ell)$, hence $(U,V)$, is algebraically independent over $\mathbb Q$. Conversely if $(U,V)$ is independent over $\mathbb Q$ and $\ell$ were algebraic over $\mathbb Q$, then $\ell-U$ would be algebraic over $\mathbb Q[U]$, contradicting independence of $U$ and $V=\ell-U$. Independence of $U,V$ over $F$ is impossible, because $U+V=\ell\in F$. $\blacksquare$

## 5. The prime decimal: first-order profile

Let $C=0.23571113171923\ldots$ be formed by writing the primes consecutively. Put
$$
F_N(x)=\frac1N\#\{0\le n<N:\{10^nC\}<x\},\qquad E_N(x)=F_N(x)-x ,
$$
the **interval discrepancy** $D_N=\sup_{0\le a<b\le1}|E_N(b)-E_N(a)|$ and the star discrepancy $D^*_N=\sup_x|E_N(x)|$. Let $Z_N$ be the number of zeros among the first $N$ digits and $N_m$ the number of digits of the primes below $10^m$. Let $X$ be the prime containing digit $N$, $k=\lfloor\log_{10}X\rfloor$ and $y=X/10^k\in[1,10]$.

**Notation for the profile.** Let $Y_y$ have density
$$
h_y(v)=\frac{10}{9y}\mathbf 1_{[1/10,1]}(v)+\frac{10}{y}\mathbf 1_{[1/10,\,y/10]}(v),
$$
let $H_y(x)=P(Y_y<x)$, and let $U$ be uniform on $\{1,3,7,9\}$ and independent of $Y_y$. Put
$$
g_y(x)=H_y(x)-x,\qquad f_x(s)=\min(x,s)-xs,\qquad B_y(x)=\tfrac14\sum_{u\in\{1,3,7,9\}}H_y(10x-u)-x,
$$
and
$$
\Phi_y(x)=g_y(x)+\frac1y\sum_{i\ge0}10^{-i}f_x(\{10^iy\})+\sum_{i\ge0}10^{-i}B_y(\{10^ix\}).
$$

**Theorem 4** (*Paper proof with classical external inputs*; Prime decimal preprint, Theorem B). Uniformly for $0\le x\le1$, as $N\to\infty$,
$$
(\log_{10}N)\,E_N(x)=\Phi_y(x)+O\!\Big(\frac{\log k}{k}\Big).
$$
The function $\Phi_y(x)$ is jointly continuous on $[1,10]\times[0,1]$, and $\Phi_1=\Phi_{10}$.

**Theorem 5** (*Paper proof with classical external inputs, plus Finite certificate*; Prime decimal preprint, Theorem A and supplements).

1. The set of subsequential limits of $(\log_{10}N)(1/10-Z_N/N)$ is the closed interval
$$
\Big[\frac{137174211}{1234567900},\ \frac15\Big].
$$
In particular zeros occur strictly less often than $1/10$ at every sufficiently long prefix, although their frequency tends to $1/10$.
2. Both $D_N$ and $D^*_N$ have order exactly $1/\log N$ for large $N$. At the ends of complete decades,
$$
\lim_{m\to\infty}(\log_{10}N_m)\,D_{N_m}=\frac{257269426608790973155337497}{899999999999999999999999910}\approx0.285854918454 .
$$
Along another subsequence the limiting coefficient is at least $319/540$, so $(\log_{10}N)D_N$ does not converge.
3. For each digit $d$ let $\mathrm{lo}_d,\mathrm{hi}_d$ be the least and greatest subsequential limits of $(\log_{10}N)(N_d/N-1/10)$, where $N_d$ counts the digit $d$ among the first $N$ places. The exact values are in the table below. Consequently the digits $1,3,7,9$ eventually exceed frequency $1/10$ at every cutoff, the digits $0,5,6,8$ stay below, and $2$ and $4$ fall on both sides infinitely often. There is no explicit onset.
4. Let $a$ and $b$ be the lower and upper limits of $(\log_{10}N)D_N$. Then
$$
0.26944170\le a\le0.26944174,\qquad0.82075309\le b\le0.82075310 .
$$

| digit | $\mathrm{lo}_d$ | $\mathrm{hi}_d$ |
|---|---|---|
| 0 | $-1/5$ | $-137174211/1234567900$ |
| 1 | $1611111111/10000000000$ | $40368973243/66664074060$ |
| 2 | $-2888888889/20000000000$ | $25555552588/149999966635$ |
| 3 | $1961111111/23000000000$ | $65555554879/199999997180$ |
| 4 | $-6088888889/34000000000$ | $370370372/16666666515$ |
| 5 | $-8388888889/45000000000$ | $-2222222212/149999999885$ |
| 6 | $-10628888889/55600000000$ | $-14444444428/349999999815$ |
| 7 | $3703611111/66670000000$ | $75555555533/399999999860$ |
| 8 | $-15308688889/77778000000$ | $-34444444436/449999999905$ |
| 9 | $9135802469/177777777780$ | $29/180$ |

For digit $0$ the table gives the frequency deficit $1/10-Z_N/N$ in the form $-\mathrm{hi}_0,-\mathrm{lo}_0$ of part 1. The entries are the output of [AllDigits.py](prime-first-order/Primes/AllDigits.py) and agree with the printed supplement of the preprint.

**What the proof uses and what it does not.** Theorem 4 rests on the prime number theorem, the Siegel–Walfisz theorem (with $q\le(\log t)^{52}$ and no effective threshold), Vaughan's estimate for $\sum\Lambda(n)e(an/q)$, and the Erdős–Turán inequality. The certificates below verify finite rational statements only. They do not prove Theorem 4. Normality of $C$ is the classical theorem of Copeland and Erdős, and fixed-word estimates of order $1/\log N$ are due to Nakai and Shiokawa. The point of Theorem 4 is a uniform signed first-order function at every cutoff, including cutoffs inside a prime.

### 5.1 Proof of Theorem 4, in outline

*Normalization.* Complete $X$ at a cost of at most $k+1$ starting positions. The shortfall of the total length from $(k+1)\pi(X)$ digits is $O(X/k)$ by the prime number theorem, so $N/\pi(X)=k+O(1)$. Hence it is enough to bound the centered sum of indicators divided by $\pi(X)$, with error $O(1/k)$ after rescaling by $\log_{10}N=k+O(1)$. Discard primes below $T=10^{k-L}$ with $L=50\log_{10}k$.

*Three regions of positions inside a prime.* Fix a position inside the decimal of a prime $p$, at distance $r$ digits from its left end and $j$ digits from its right end.

- **Left end, $r<L$.** The tail starting there is $\{10^rp/10^{d(p)}\}$, to precision $10^{-(k-2L)}$. The mantissa $p/10^{d(p)}$ of the primes in a decade is, after normalizing by the counting measure, distributed with the density $h_y$ by the prime number theorem. Folding by the integer $10^r$ averages that density. This gives the term $g_y$ at $r=0$ and, at $r\ge1$, the term $10^{-(r-1)}y^{-1}f_x(\{10^{r-1}y\})$.
- **Right end, $1\le j\le L$.** The tail is $((p\bmod10^j)+W_p)/10^j$, where $W_p\in[0,1)$ is the decimal starting at the next prime. For $q=10^j\le(\log t)^{52}$, Siegel–Walfisz shows that the residue of $p$ modulo $q$ is uniform among the reduced residues, independently of the mantissa to the accuracy needed. The next prime is almost always in the same decade with $W_p\approx p/10^{d(p)}$. The reduced residue is $10D+u$ with $D$ uniform on $\{0,\ldots,10^{j-1}-1\}$ and the last digit $u\in\{1,3,7,9\}$ uniform, independent of $D$. Counting complete cells of length $10^{1-j}$ and the one partial cell gives
$$
P\big((R_j+Y_y)/10^j<x\big)-x=10^{1-j}B_y(\{10^{j-1}x\}).
$$
This is the origin of the terms $10^{-i}B_y(\{10^ix\})$. The law of the next leading digits enters through $Y_y$, even though the last digit is independent of it.
- **Middle positions, $j>L$ and $r\ge L$.** Fixing $j$ selects the primes in an interval, and one needs the equidistribution of $p/10^j\bmod1$ over those primes. For $1\le h\le k^4$ the sum $\sum\Lambda(n)e(hn/10^j)$ is bounded by Vaughan's estimate by $O(X/k^{18})$ uniformly, since the denominator of $h/10^j$ in lowest terms lies between $k^{46}$ and $t$. The Erdős–Turán inequality with $J=k^4$ gives a centered error $O(k^{-4}+k^{-17}\log k)$ per position, and there are $O(k)$ middle positions.

Summing the three regions and restoring the normalization gives the claimed formula with the error $O((\log k)/k)$. A sharper $O(1/k)$ is not needed here. The identification of the three contributions with $g_y$, $f_x$ and $B_y$ is the content of the preprint's Sections 3–5, which should be consulted for the uniformity bookkeeping. This outline is not a complete proof.

### 5.2 Proof of Theorem 5 from Theorem 4

*Limit sets.* Every $y_0\in[1,10]$ is a limit of mantissas along $N$: the prime number theorem supplies primes in $10^k[y_0-\epsilon,y_0+\epsilon]$ for all large $k$. In particular the last prime below $10^m$ has mantissa tending to $10$. Taking differences in Theorem 4 costs at most twice the uniform error, so
$$
(\log_{10}N)D_N=\mathrm{osc}_x\,\Phi_y+O\!\Big(\frac{\log k}{k}\Big),
$$
where $\mathrm{osc}\,P=\max P-\min P$; for $D^*_N$ replace $\mathrm{osc}$ by $\max|\Phi_y|$. By continuity of $\Phi_y(x)$ in $y$ on the compact interval, each limit set is the closed interval between the minimum and maximum of the continuous function on $[1,10]$.

*Zeros (part 1).* At $x=1/10$ we have $g_y(1/10)=-1/10$ and $B_y(1/10)=-1/10$, and all later terms of the $B$ series vanish. Put $F(t)=\sum_{i\ge0}10^{-i}f_{1/10}(\{10^it\})$. Because $F_N(1/10)=Z_N/N$ this gives
$$
-\Phi_y(1/10)=\frac15-\frac{F(\{y\})}{y},\qquad0\le F\le\frac9{100}\sum_{i\ge0}10^{-i}=\frac1{10}.
$$
Hence $(\log_{10}N)(1/10-Z_N/N)=\frac15-F(\{y\})/y+o(1)$, which already shows a deficit of order $N/\log N$ for every sufficiently long prefix. The maximum $1/5$ occurs at integer $y$. For a given fractional part $t$ the correction $F(t)/y$ is largest at the smallest allowed integer part $1$, so the minimum over $y\in[1,10]$ is $1/5-c$ with
$$
c=\max_{0\le t\le1}\frac{F(t)}{1+t}.
$$
The exact value $c=109739369/1234567900$ is established by the certificate of §5.3. Then $1/5-c=137174211/1234567900$, giving part 1.

*Discrepancy (part 2).* Both discrepancies are $\gg1/\log N$ by part 1, and $O(1/\log N)$ by Theorem 4. At $y=1$ (equivalently $y=10$, the end of a complete decade) the limiting profile is $\Phi_1=H-x+A$ with $H(x)=(10x-1)_+/9$ and $A(x)=\sum_{i\ge0}10^{-i}B_1(\{10^ix\})$. The certificate of §5.3 gives $\max\Phi_1=1/30$ and $-\min\Phi_1=22726942660879097315533750/89999999999999999999999991$. Their sum is the stated limit of $(\log_{10}N_m)D_{N_m}$, and the larger of the two is the decade star-discrepancy coefficient. At $y=3$ the middle summand vanishes. With $x=3/10$ one has $H_3(3/10)=20/27$ and probability $1/4$ below $x$ from the units law, so $\Phi_3(3/10)=20/27-3/10+1/4-3/10=211/540$. Since $\Phi_3(1/10)=-1/5$, the oscillation at $y=3$ is at least $319/540>0.5907$, which exceeds the decade value. This separates two subsequences without optimizing over all mantissas.

*Digits (part 3).* Subtract the formula for $\Phi_y$ at $x=d/10$ from its value at $x=(d+1)/10$. The leading digit contributes its probability less $1/10$, the last digit contributes $I_d/4-1/10$ with $I_d=\mathbf 1_{d\in\{1,3,7,9\}}$, and the other positions give the centered tent terms $q_d(v)=\min(1/10,\max(0,v-d/10))-v/10$. Writing $y=j+x$ with $j\in\{1,\ldots,9\}$, the limiting digit profile is
$$
A_d+\frac{B+Cx+F_d(x)}{j+x},\qquad A_d=\frac{I_d}4-\frac15,\quad F_d(x)=\sum_{i\ge0}10^{-i}q_d(\{10^ix\}),
$$
with $B=C=0$ for $d=0$ and otherwise $B=1/9+\mathbf 1_{j>d}$, $C=\mathbf 1_{j=d}$. The extreme values over $x\in[0,1]$ and $j$ are computed by exact policy iteration (see §5.3). Each limit interval and its endpoints in the table were obtained this way. The sign conclusions follow: $\mathrm{lo}_d>0$ for $d\in\{1,3,7,9\}$, $\mathrm{hi}_d<0$ for $d\in\{0,5,6,8\}$ and $\mathrm{lo}_d<0<\mathrm{hi}_d$ for $d\in\{2,4\}$.

*Global limits (part 4).* The enclosure of $a$ and $b$ uses integer subdivision with exact error budgets. Put $P_y=y\Phi_y$ and $R_y(x)=yH_y(x)$. The Lipschitz constants of $R_y(x)-yx$ and $yB_y(x)$ in $x$ are at most $12$ and $28$, and each is $1$-Lipschitz in $y$ (see the preprint's Supplement C). Fix $Q=2\cdot10^{14}$ and units $A=36Q^2$. At the center of a decimal cell one evaluates $P_y$ with integer arithmetic, with a rounding and tail allowance $T=\lfloor40QY/10^d\rfloor+32$ (where $Y=Qy$) and a Lipschitz allowance $(7+14d)A/10^d$ over the cell. Splitting undecided cells into ten children proves, for the lower limit $a$, that $\mathrm{osc}$ is at least the claimed bound on every outer cell of a cover of $[1,10]$, and for the upper limit $b$ that $\mathrm{osc}$ is at most the claimed bound on every outer cell. Two point evaluations, at $y=9.767107$ and at $y=3.3333333333$, give the other two bounds. The lower cover uses 2,869 outer cells and 2,382,951 inner evaluations. The upper cover uses 3,938 and 3,541,420 respectively. No optimizing location is asserted. $\blacksquare$

### 5.3 The finite optimization and its certificates

*Reduction.* Put $x=(d+v)/10$ with $d\in\{0,\ldots,9\}$ and $0\le v\le1$. Then $F(x)=f_{1/10}(x)+F(v)/10$, and for $\alpha_i=c+i/10$ the quantity $M_i=\max_{0\le x\le1}\big(F(x)-\alpha_ix\big)$ satisfies the Bellman equations
$$
M_i=\max\Big(\frac{M_{i-9}}{10},\ \max_{1\le d\le9}\frac{1-(\alpha_i+\tfrac1{10})d+M_{i+1}}{10}\Big).
$$
To prove that $c=109739369/1234567900$ is the best constant in $F(x)\le c(1+x)$ it suffices to show $M_0=c$: equality gives the inequality and attainment. The digit $0$ is dropped when $\alpha_i\le-1/10$, only the digit $0$ is kept when $\alpha_i\ge9/10$, and among the nonzero digits only $9$ is kept when $\alpha_i\le-1/10$. All reachable states have $-10\le i\le10$.

For the decade profiles put $V^\sigma(s,t)=\max_x\big(\sigma A(x)+sx/9+tH(x)/2\big)$ for $\sigma=\pm1$. Splitting $x=(d+v)/10$ gives the recursion with reward
$$
r=\sigma\big(c_d/4-d/10\big)+\frac{sd}{90}+\frac{t(d-1)_+}{18},\qquad c_d=\#\{u\in\{1,3,7,9\}:u<d\},
$$
and successor state $(s-9\sigma+5t\mathbf 1_{d>0},\,5\sigma\mathbf 1_{d\in\{1,3,7,9\}})$. The initial states are $(-9\sigma,2\sigma)$ and the value is read off at the start state.

*Certificate.* A **policy** chooses one digit at every state. For each of the three tables, with $21$, $424$ and $458$ states and $111$, $4015$ and $4049$ edges, the program checks that every successor is a state of the table or a prescribed terminal, computes the value of the policy exactly (summing each finite path and each eventual geometric cycle with ratio $10^{-m}$), and verifies that at every state the policy's value equals the maximum over all retained edges of reward plus one tenth of the successor value. The maximum operator contracts the sup norm by a factor at most $1/10$, so a solution of these equalities is the unique solution. The retained digits are justified separately: the effect of changing the digit at fixed $v$ is bounded explicitly, so at large slope only digit $9$, and at very negative slope only digit $0$, can be optimal. For $\sigma=+1$, states $(s,0)$ with $s\le-100$ continue with digit $0$ forever and states $(s,5)$ with $s\ge100$ continue with digit $9$ forever, with values $0$ and $s/9+5/2$.

*What is checked.* The certificates give $M_0=c$, $\max\Phi_1=1/30$, $-\min\Phi_1=22726942660879097315533750/89999999999999999999999991$, the maximizer $t=123456789/1111111111$ of $F(t)/(1+t)$, the maximizer $0.4$ of $\Phi_1$, the minimizer of $\Phi_1$ with decimal expansion $0.7\overline{1071091091091091091091097}$, the ten digit intervals, and the example that at a decade end the two-digit word $11$ has coefficient $1/90+1/36+1/40-3/100=61/1800$.

The programs, their licence, reference outputs, a dual-mode replay script and mutation controls are in [prime-first-order](prime-first-order/README.md). All four programs were replayed under `python3 -I -B -S` and under `python3 -I -B -S -O`, and every output matched its reference output byte for byte. The mutation controls change one constant, policy entry, digit set or claimed bound at a time and require rejection or changed output. These checks cover the finite rational statements of §5.3 and part 4 of Theorem 5 only.

## 6. Reviewed extensions of Theorem 1

### 6.1 A cost lower bound

**Proposition 6** (*Lean-supported paper proof*; [Phase76Adversary.super_logStar_cost_of_basis_labels](../../NormalityChecker/Phase76Adversary.lean)). Let $x_\star$ be the computable real of the worst-case theorem of the Subsums preprint (Theorem 2, [local proof](../phase75/Results.md#5-theorem-c-the-converse)): for every $E\subseteq\mathcal O$, if $x_\star-U(E)$ is simply normal in base $3$ then $d_E(X)\ge L(X)-C_E$ for all large $X$. Suppose a partition $(D_i)$ has the property that $-x_\star+\sum_ic_iU(D_i)$ is normal in base $3$ for every nonconstant $c$ with values in $\{0,1\}$. Then for every $K$ there is $C$ with
$$
d_{\bigcup_{i\ge1}D_i}(X)\ge K\,L(X)-C\qquad\text{for all sufficiently large }X.
$$
In particular $d_E(X)/L(X)\to\infty$ for the union $E$ of the positive classes, so no bounded overhead is possible in Theorem 1 when the list contains $-x_\star$.

*Proof.* For $i\ge1$ take $c=\mathbf 1_{\{i\}}$, a nonconstant $\{0,1\}$-valued sequence. Then $-x_\star+U(D_i)=-(x_\star-U(D_i))$ is normal, so $x_\star-U(D_i)$ is normal, hence simply normal, and $d_{D_i}(X)\ge L(X)-C_i$. The classes are disjoint, so the first $K$ of them give $d_E(X)\ge K\,L(X)-\sum_{i\le K}C_i$. $\square$

The Lean module proves the implication from the displayed hypothesis; the worst-case theorem itself is the paper proof of the Subsums preprint. The proposition makes no claim about a lower bound at $\ell$ alone, and none for unshifted unions.

### 6.2 Computability

**Proposition 7** (*Paper proof*). If the list is uniformly computable and $\omega$ is computable, the partition of Theorem 1 can be taken computable in the following sense: membership of each odd integer in each class is decidable, and the class sums $W_i$ are uniformly computable reals. No effective choice of an arbitrary subset $S$ is asserted.

*Proof sketch.* At each stage the tests range over finitely many rational conditions, evaluated by deterministic rational approximation. Approximate each score within $1/(4R)$ and reject a tuple when its approximation exceeds $2/R$. A rejected tuple then has true score above $1/R$, so rejections lie inside the set counted by the Markov estimate, and an accepted tuple has true score at most $9/(4R)$. No equality of real numbers is ever decided. The search at each stage is finite. Successive index ranges grow past any given $m$, so ownership of $m$ is decided by simulating through those ranges. The tail beyond index $m$ is at most $3^{-m}$, which gives uniform names for the class sums. $\square$

### 6.3 Joint distribution

**Proposition 8** (*Paper proof*; Partitions preprint, Section 5). Let $(D_i)$ be the partition of Theorem 1 and let $S_1,\ldots,S_r$ be pairwise disjoint nonempty sets of labels. Put $V_j=\sum_{i\in S_j}W_i$. If some label is left over, then for every admissible $b$ the vector $(\{b^nV_1\},\ldots,\{b^nV_r\})$ is uniformly distributed in $[0,1)^r$. If the groups exhaust all labels, joint uniformity in base $b$ is equivalent to normality of $\ell$ in base $b$, which is not settled here.

*Proof.* By the multidimensional Weyl criterion it suffices that $\sum_jh_jV_j$ is normal for every nonzero integer vector $h$. This number is $\sum_ic_iW_i$ with $c_i=h_j$ for $i\in S_j$ and $c_i=0$ for unassigned labels. If some label is unassigned, then $c$ is nonconstant for every nonzero $h$ (some $c_i=0$ and some $c_i=h_j\ne0$), and Theorem 1 gives normality. If the groups exhaust the labels, $c$ is nonconstant unless all $h_j$ equal one integer $h$, and in that case the number is $h\ell$. So uniform distribution of the vector holds exactly when $h\ell$ is normal in base $b$ for every nonzero integer $h$, that is, exactly when $\ell$ is normal in base $b$. $\square$

**Corollary** (*Paper proof*; Partitions preprint, Section 5). For every $k\ge1$ the tail $\sum_{i\ge k}W_i$ is normal in every admissible base, yet these tails decrease to zero. So taking limits of normal partial sums does not settle normality of $\ell$.

### 6.4 Rational scalings and combinations of unions

**Proposition 9** (*Kernel-verified*; [Phase76UnionForms.rational_forms](../../NormalityChecker/Phase76UnionForms.lean) and [Phase76UnionForms.union_combo](../../NormalityChecker/Phase76UnionForms.lean)). Under the hypotheses on $\omega$ and on a list containing $0$ as in Theorem 1, there is a partition $(D_i)$ such that, for every admissible base $b$,

1. $r\big(x_i+\sum_lc_lU(D_l)\big)$ is normal for every nonzero rational $r$, every listed $x_i$ and every bounded nonconstant integer sequence $c$;
2. if $S_k\subseteq\mathbb N\setminus\{0\}$ for $k$ in a finite index set $s$, $n_k\in\mathbb Z$, and some $k_0$ with $n_{k_0}\ne0$ has a label lying in $S_{k_0}$ and in no other $S_k$, then $\sum_{k\in s}n_kU\big(\bigcup_{i\in S_k}D_i\big)$ is normal.

*Proof.* Part 1 is Theorem 1 combined with the fact that nonzero rational multiples preserve normality. For part 2 put $c_i=\sum_{k\in s}n_k\mathbf 1_{S_k}(i)$. This is bounded by $\sum|n_k|$, vanishes at label $0$, and takes the value $n_{k_0}\ne0$ at the exclusive label, so it is nonconstant. The sum equals $\sum_ic_iW_i$ by additivity over disjoint classes, and Theorem 1 with the background $0$ applies. $\square$

## 7. Limits of combining the two partitions

### 7.1 The quantifier order cannot be reversed

**Proposition 10** (*Kernel-verified*; [Phase76Adversary.universal_background_refuted](../../NormalityChecker/Phase76Adversary.lean)). For every sequence of sets $(D_i)_{i\ge0}\subset\mathcal O$ there are a real $\beta$ and a bounded nonconstant integer sequence $c$, with $\sum_ic_iU(D_i)$ convergent, such that $\beta+\sum_ic_iU(D_i)$ is not normal in any base.

*Proof.* Take $\beta=-U(D_1)$ and $c=\mathbf 1_{\{1\}}$. The sum is $0$, which is not normal. $\square$

So the list of backgrounds must be prescribed before the partition is chosen. Theorem 1 does this.

### 7.2 Bounded gaps between births

**Proposition 11** (*Kernel-verified*; [Phase76Adversary.bounded_gap_refutes_goalA](../../NormalityChecker/Phase76Adversary.lean)). Suppose a family of classes $D_{\pi(k)}$, $\pi$ injective with $\pi(k)\ne0$, has minima $m_k=\min D_{\pi(k)}$ that are strictly increasing with $m_{k+1}\le m_k+\Delta$ for all $k$. Then for every real $\beta$ there is a nonconstant integer sequence $c$, bounded by $M=2(1+\Delta)3^\Delta$, with $\sum_ic_iU(D_i)$ convergent and $\beta+\sum_ic_iU(D_i)$ not normal in any base. The proof is a greedy digit expansion in the classes' weights, which satisfy a Kakeya-type gap condition $v_k\le M\sum_{s>k}v_s$ when births are bounded apart ([Phase76Adversary.kakeya_greedy_interval](../../NormalityChecker/Phase76Adversary.lean)). The Lean statement is the authority for the exact hypotheses.

### 7.3 The one-repair partition cannot keep all unions normal

**Proposition 12** (*Paper proof*). Let $(D_i)$ be any partition, and let $\mathcal M$ be the set of first indices of its classes. Suppose for some integer $G$ and $\delta>0$ there are arbitrarily large intervals $[A,B]$ of indices with $B-A\ge\delta B$ such that every block of $G$ consecutive integers inside contains a member of $\mathcal M$. Then for every real $x$ some nonempty proper union $E$ of classes has the property that $x+U(E)$ is not even simply normal in a power of $3$.

In particular this applies to the repaired partition of Theorem 2, in which every odd integer $2i+1$ that is not already used becomes the first index of class $i$ and every odd multiple of $3$ is such an index, so $G=6$ works, with $k=12$. That partition has no residual class and no budget on the union, and it cannot also have all proper unions normal. The theorem does not decide what happens for assignments whose first indices are separated by gaps that grow.

*Proof.* Let $w(m)$ be the sum of the class born at $m$. The tail of the odd series after $m$ is bounded by a geometric series of ratio $1/9$, so $a_m\le w(m)\le\frac98a_m$ and, for later births, $w(m')/w(m)\le1/8$. If two successive births differ by at most $G$, then $w(m')/w(m)\ge c:=1/(2\cdot3^G)$ once $m\ge2G$.

Fix $k$ with $3^{-k}<c/16$ and $3^{-k}<c$, for example $k=12$ when $G=6$. For a cut $n=kj$ let $m$ be the first birth with $3^nw(m)\le1/4$. If the preceding birth and this one lie in a good interval and are both late, then $3^nw(m)\in(c/4,1/4]$. Call such a cut *usable*. Two usable cuts never use the same birth, since passing from one to the next multiplies the weight by at least $3^k$. In a good interval, after trimming $O_G(\log B)$ positions at both ends, every multiple of $k$ is usable.

Reserve two classes, include one in the baseline and exclude the other. Add the included sum to $x$ and ignore the finitely many early cuts that would use either reserved class. Process the usable cuts in increasing order and decide, for the class used at the cut, whether to include it in the union. The two possible fractional parts of $3^n(\cdot)$ at that point, before all later choices, differ by more than $c/4$. At most one of them lies in the closed $c/16$-neighborhood of $[0,3^{-k}]$, which has length below $c/4$. Choose the other. The later choices can move the fractional part forward by at most $\sum_{i\ge1}3^{-ki}/4<c/16$ in total. So the next base-$3^k$ digit is never zero at the usable cuts. This leaves windows of proportional length with no zero digit in base $3^k$, which contradicts simple normality in base $3^k$ (and hence normality in base $3$). $\square$

Internal review corrected the threshold in the ratio bound to $m\ge2G$ and showed that $k\ge G+4$ suffices.

## 8. Scope summary

- Kernel-verified here: existence for Theorem 1 with its quantifiers, Theorem 2, Theorem 3 (with Hermite–Lindemann needed to deduce transcendence of $\log 2$ and hence unconditional independence over the rationals), the quantifier counterexample, the bounded-gap refutation, and the implication in Proposition 6. The kernel does not check anything about primes, and does not check the paper-only extensions of §6 and §7.
- Paper proofs: the probabilistic form of Theorem 1, the computability statement, joint distribution and the binary obstruction.
- Paper proof with classical external theorems: Theorems 4 and 5, plus the finite certificates of §5.3.
- Open: whether $\log2$ is normal in any base, the behavior of the full union, whether the one-repair obstruction extends to assignments with growing gaps, and whether a single partition can satisfy both Theorem 1 and Theorem 2.
- None of this has had independent human peer review.

## References

- A. H. Copeland and P. Erdős, *Note on normal numbers*, Bull. Amer. Math. Soc. 52 (1946), 857–860.
- Y. Nakai and I. Shiokawa, *Normality of numbers generated by the values of polynomials at primes*, Acta Arith. 81 (1997), 345–356.
- A. N. Korobov, *Continued fractions of certain normal numbers*, Math. Notes 47 (1990), 128–132.
- D. H. Bailey and R. E. Crandall, *Random generators and normal numbers*, Experimental Mathematics 11 (2002), 527–546.
- H. Weyl, *Über die Gleichverteilung von Zahlen mod. Eins*, Math. Ann. 77 (1916), 313–352.
- H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory*, Cambridge University Press, 2007.
- L. Kuipers and H. Niederreiter, *Uniform Distribution of Sequences*, Wiley, 1974.
- R. C. Vaughan, *The Hardy–Littlewood Method*, 2nd ed., Cambridge University Press, 1997.
- C. Anderson, the three preprints listed at the top of this note.
