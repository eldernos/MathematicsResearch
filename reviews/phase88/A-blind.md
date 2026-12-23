# Blind review of the binary discrepancy bound

**Verdict.** The implication holds for every sufficiently large integer $N$. Its order is sharp under the stated hypothesis. The evidence is a conditional paper proof with an explicit binary orbit for the matching upper bound. This AI review is not independent human peer review.

The clean starting HEAD was `bfd69d2580c3eaf79b5a867c2144812a8d22ba29`. The tracked `AGENTS.md` matched that revision. The only mathematical sources consulted were [the Phase 60 discrepancy note](../../notes/phase60/w1-a-allradix-logpi-sol.md) and [the candidate discrepancy paper](../../papers/candidate-s-radix-discrepancy-gap-v1/paper.tex), for the circular packing and sparse-digit estimates reconstructed below.

## From the excess budget to separated hits

Use natural logarithms and write $h=106/257$. Let $n_1<n_2<\cdots$ be the positive hit indices. For each allowed integer $d$, set

$$
a=17/d,\qquad e_j=(\log(n_{j+1}/n_j)-a)_+,\qquad E=Cd^4(\log d)^3.
$$

Nonnegativity and the uniform bound on partial sums give $\sum_{j\ge1}e_j\le E$. In particular, the sum over any finite set of distinct gap indices costs at most $E$.

Let $X=\log N$, $T=\lceil\sqrt N\rceil$ and $K=\lfloor X/(2\log 2)\rfloor$. Work at $N$ large enough that $n_1<T<N$ and $1\le K\le T$. Take $t_1$ to be the first hit at or after $T$. After choosing $t_i$, take $t_{i+1}$ to be the first hit at or after $t_i+K$. Let $m$ count the chosen hits strictly below $N$, so $t_{m+1}\ge N$.

Let $r_0$ be the raw hit immediately before $t_1$. Then $r_0<T$, and $\log(t_1/T)\le a+e_{j_0}$ for the index $j_0$ with $n_{j_0}=r_0$. For $1\le i\le m$, let $r_i$ be the raw hit immediately before $t_{i+1}$ and write $n_{j_i}=r_i$. The greedy rule gives $t_i\le r_i<t_i+K$, so

$$
\log(t_{i+1}/t_i)=\log(r_i/t_i)+\log(t_{i+1}/r_i)\le K/T+a+e_{j_i}.
$$

Each $r_i$ lies before $t_{i+1}$ and the next $r_{i+1}$ is at or after $t_{i+1}$. The charged gaps are thus distinct, including the first one. Telescoping gives

$$
\log(N/T)\le\log(t_{m+1}/T)\le (m+1)(17/d+K/T)+E.
$$

This includes $m=0$ and a possible overshoot at either end. A hit at $N$ may finish the telescope and contributes no sampled predecessor block.

Choose $c>0$ with $Cc^4\le 1/8$ and put $d=\lfloor c X^{1/4}/(\log X)^{3/4}\rfloor$. The integer $d$ eventually lies in the hypothesis range. Since $\log d\le\log X$ eventually, $E\le X/8$. Also $K/T\le 1/d$ and $\log(N/T)\ge 3X/8$ eventually. Hence

$$
m+1\ge Xd/72,\qquad m\gg \frac{X^{5/4}}{(\log X)^{3/4}}.
$$

The implicit constant and cutoff can depend on the budget data. The cutoff also absorbs the first positive hit.

## From separated hits to discrepancy

Write $y_j=\{2^jx\}$ and $\|u\|=\min_{k\in\mathbb Z}|u-k|$. For a circular half-open arc $I$ of length $\ell$, write $M(I)$ for the number of sample indices outside $I$, counting every index even when orbit values repeat. Taking complements reverses signed excess and interchanges wrapping arcs with ordinary intervals. Thus the supremum of signed excess over arcs equals $D_N$ and

$$
N(1-D_N)=\inf_I \bigl(N\ell+M(I)\bigr).
$$

If $I$ contains no sampled consecutive pair, each of the $N-1$ adjacent pairs has an outside index and each outside index covers at most two pairs. Hence $M(I)\ge(N-1)/2$. If $I$ contains some $y_u,y_{u+1}$, then $y_{u+1}-y_u\equiv y_u\pmod{1}$ and $\|y_u\|<\ell$. Any $y_j$ in $I$ has $\|y_j-y_u\|<\ell$, so $\|y_j\|<2\ell$.

For any selected $t_i<N$ and any $0\le r<K$, the inequality $\|2^rv\|\le 2^r\|v\|$ gives

$$
\|y_{t_i-r}\|\ge 2^{-r}h\ge 2^{-(K-1)}h.
$$

Set $L=h2^{-(K+1)}$. If $\ell\le L$ and there is a consecutive pair in $I$, all these predecessors are outside $I$, including at the threshold equality $\|y_{t_i}\|=h$. There are $Km$ distinct sample indices because $t_i\ge T\ge K$ and successive selected hits differ by at least $K$. If $\ell>L$, the length costs at least $NL\ge h\sqrt N/2$. Taking the least of the three bounds proves

$$
N(1-D_N)\ge\min\{NL,(N-1)/2,Km\}
\gg\frac{(\log N)^{9/4}}{(\log\log N)^{3/4}}.
$$

## Controls and sharpness

**Exact hit realization.** Given increasing positive integers $s_j$ separated by at least four, set $x=\sum_j 2^{-(s_j+1)}$. The first bit of $y_n$ is $1$ precisely at $n=s_j$. At those indices the remaining bits contribute at most $2^{-5}/(1-2^{-4})=1/30$, so $\|y_n\|\ge7/15>h$. At other indices the first bit is $0$ and the full tail is at most $2^{-2}/(1-2^{-4})=4/15<h$. The positive hits are exactly the prescribed indices.

**Sparse upper bound.** For any such orbit let $H(U)=\#\{j:s_j\le U\}$ and $B=\lceil\log_2 N\rceil$ for $N\ge2$. A tail with its first $B$ bits zero lies in $[0,2^{-B})$, with the strict upper endpoint because the tail has infinitely many zero bits. Each $1$ can affect at most $B$ starts, and all relevant ones have $s_j\le N+B$. Testing that interval gives $N(1-D_N)\le 1+B H(N+B)$.

**Matching budget and discrepancy.** Take $F(j)=j^{4/5}(\log j)^{3/5}$ and $s_j=\lceil \exp(F(j))\rceil$ for integers $j\ge j_*$, with $j_*$ fixed and sufficiently large. Differentiation gives $F'(u)=u^{-1/5}(\log u)^{3/5}(4/5+3/(5\log u))$. It follows that the unrounded consecutive differences of $\exp(F(j))$ tend to infinity and the rounded indices are separated by at least four. The mean-value theorem and $0\le\log s_j-F(j)\le\exp(-F(j))$ give, for some fixed $A>0$,

$$
\log(s_{j+1}/s_j)\le A j^{-1/5}(\log j)^{3/5}.
$$

For $J_d=\lceil b d^5(\log d)^3\rceil$, the product $dJ_d^{-1/5}(\log J_d)^{3/5}$ tends to $5^{3/5}b^{-1/5}$. Choose the fixed $b>0$ large enough that $A5^{3/5}b^{-1/5}<17$. The upper bound on the gaps decreases eventually, so every $j\ge J_d$ has zero excess for all sufficiently large $d$. The earlier excess sum is bounded by the untruncated telescoping sum $\log(s_{J_d}/s_{j_*})=O(F(J_d))=O(d^4(\log d)^3)$. This verifies one fixed budget constant uniformly over all prefixes.

For large $U$, put $Z=\log U$. Substituting $j=\lceil b' Z^{5/4}/(\log Z)^{3/4}\rceil$ into $F$ gives $F(j)/Z\to (b')^{4/5}(5/4)^{3/5}$. With $b'$ large that limit exceeds one. Since $F$ is increasing, $H(U)=O(Z^{5/4}/(\log Z)^{3/4})$. The sparse upper bound therefore matches the claimed lower bound on all large prefixes of this orbit.

**Fixed-scale control.** For any single prescribed $d_0$, take $s_j=\lceil\exp(\eta j)\rceil$ for $j$ sufficiently large, with $0<\eta<17/d_0$. These hits have gaps of at least four in the index variable, and their logarithmic gaps tend to $\eta$. The excess at $d_0$ is identically zero after enlarging the fixed starting index. The sparse upper bound is $O((\log N)^2)$ because $H(U)=O(\log U)$. For every $d>17/\eta$ the excess sum diverges, as required for this orbit to fall outside the uniform hypothesis.
