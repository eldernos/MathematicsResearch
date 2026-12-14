# Sharp exceptional densities under a uniform lag ceiling

**Paper proof.** Let $w$ be an infinite word over a finite alphabet. For offsets $0\le i<j$, let $L(i,j)$ be the common-prefix length starting at positions $i+1,j+1$. Let $r(n)$ be the shortest prefix length that contains two occurrences of a length-$n$ factor. Occurrences may overlap. Assume

$$
L(i,j)\le j-i+h(j),\qquad h(j)=o(j)
$$

uniformly in $i$. For every $0<\delta<1/2$ the set $E_\delta=\{n\ge1:r(n)\le(2+\delta)n\}$ has upper natural density at most $2\delta/(1+\delta)$. One explicit binary word attains equality simultaneously for every such $\delta$, with uniform error $O(\log(j+2))$ in the ceiling. The binary word can be written over any prescribed alphabet containing two distinct symbols. The example also has lower natural density $\delta$ for $E_\delta$.

## 1. Upper bound for arbitrary words

Write $q=\delta/(1+\delta)$, and let $H(Y)=\max_{0\le i<j\le Y}(L(i,j)-(j-i))_+$, with empty maximum zero. The assumption implies $H(Y)=o(Y)$ by bounding the finitely many early pairs separately. Put $M(j)=\max_{0\le i<j}L(i,j)$. Retain a second offset $j$ if $M(j)$ is a strict record, using zero as the initial maximum, and $j\le(1+\delta)M(j)$. Then $E_\delta$ is the union, over retained offsets, of the integer intervals
$$
[\lceil j/(1+\delta)\rceil,M(j)].
$$
Indeed $r(n)=n+\min\{j:M(j)\ge n\}$, and the first $j$ with $M(j)\ge n$ has to be a strict record. Conversely each length in the interval has a witness at $j$.

Take two retained offsets $j<J$, with record lengths $n=M(j)<N=M(J)$ and first offsets $i,I$ attaining them. Set $d=j-i$, $D=J-I$, $\Delta=J-j$, and $F=H(4j)$. We show for all sufficiently large $j$, uniformly in $J$,
$$
\Delta\ge n-2i-F.
\tag{1}
$$
If $J\ge2j$, then $\Delta\ge j\ge n+i-H(j)$, which gives (1). Now take $J<2j$. The earlier occurrences occupy half-open intervals of offsets $[i,i+n)$ and $[I,I+N)$, where offset $x$ stands for the letter at position $x+1$. Let $m=\max(i,I)$ and $c=\min(i+n,I+N)-m$. If $d\ne D$ and $c>0$, the common segment gives a match at offsets $m+d,m+D$ of length $c$. The larger of these offsets is at most $2J\le4j$. Consequently
$$
c\le |D-d|+F.
\tag{2}
$$
This inequality also holds if $c\le0$.

- If $D=d$, then $I=i+\Delta$. For $\Delta\le n$ the two equalities with shift $d$ cover the contiguous interval $[i,I+N)$, giving $L(i,j)\ge\Delta+N>n$. Hence $\Delta>n$.
- If $D>d$ and $I\ge i$, then $c=n-(I-i)$ and $D-d=\Delta-(I-i)$. Equation (2) gives $\Delta\ge n-F$.
- If $I<i$, put $a=i-I$. Then $D-d=\Delta+a>0$, and $c\ge n-a$ because $N>n$. Equation (2) gives $\Delta\ge n-2a-F\ge n-2i-F$.
- If $D<d$, then $I>i$ and (2) gives $n\le2(I-i)-\Delta+F$. The ceiling and retention imply $I\le J-N+H(J)\le qJ+F$. Thus $n\le(2q-1)J+j+3F\le2qj+3F\le2\delta n+3F$. This is impossible for sufficiently large $j$ since $n\ge j/(1+\delta)$, $F=o(j)$ and $2\delta<1$.

Since $i\le j-n+F$, (1) implies $\Delta\ge n-2(j-n)-3F$. In particular $\Delta\ge(1-2\delta)n-3F$, so consecutive sufficiently late retained offsets are separated by a fixed multiplicative factor greater than one. The same inequality bounds the interval width $u=n-j/(1+\delta)$ by
$$
u\le q\Delta+F.
\tag{3}
$$
In fact $u/q=n-(j-n)/\delta$, and $j-n\ge-F$. As $1/\delta-2>0$, the gap lower bound gives $\Delta\ge u/q-(1+1/\delta)F$, which is (3).

For an integer cut $X$, let $j_*$ be the last retained offset with $j_*\le(1+\delta)X$, if one exists. The sum of cardinalities of preceding retained intervals is at most $qj_*+o(X)$ by (3), telescoping the gaps and adding at most one for each interval's endpoints. To justify the error, the sum of the offsets up to $j_*$ is $O_\delta(X)$ by geometric separation, their number is $O_\delta(\log(2X))$, and $H(4j)/j\to0$. Early offsets contribute only $O(1)$. If $j_*\le X$, the last interval has length at most $qj_*+H(j_*)+1$, since $M(j_*)\le j_*+H(j_*)$. The total is at most $2qX+o(X)$. If $j_*>X$, its contribution up to $X$ is at most $X-(1-q)j_*+1$, so the total is at most $X-(1-2q)j_*+o(X)\le2qX+o(X)$. The empty union has count zero. This proves the upper bound.

## 2. A binary word with recognizable separators

Let $W_0=1$. For $t\ge1$, put $S_t=10^t1$ and $W_t=W_{t-1}S_tW_{t-1}$, where $0^t$ means $t$ zeros. The nested prefixes define $w$. Their lengths and planted lags are
$$
\ell_k=|W_k|=5\cdot2^k-k-4,\qquad
s_k=\ell_k+|S_{k+1}|=5\cdot2^k-1.
$$
In $W_{k+1}$, both factors of length $\ell_k$ beginning at offsets $0,s_k$ are $W_k$. The lags satisfy $s_{k+1}=2s_k+1$.

For each $k$, the recursive construction partitions $w$ into copies of $W_k$ alternating with single separators $S_t$ with $t>k$. This follows by induction for $W_m$, $m\ge k$, and those partitions agree on nested prefixes. Every occurrence of the pattern $10^t1$ is a whole separator of level $t$, since it includes both ends of a maximal zero run of length $t$. Each copy of $W_t$ contains exactly one $S_t$, always at the same relative position, and the partition at $t$ has no $S_t$ between copies. Hence distinct occurrences of $S_t$ start at distance at least $\ell_t$. The first $S_t$ starts at the one-based position $\ell_{t-1}+1\ge2^{t-1}+1$.

For any $0\le i<j$, put $d=j-i$ and choose $k$ with $\ell_k\le d<\ell_{k+1}$. The later occurrence in an $(i,j)$ match cannot contain a whole separator $S_t$ of level $t>k$. Its copy shifted left by $d$ would be another occurrence of $S_t$, at distance $d<\ell_{k+1}\le\ell_t$. This argument applies at every offset, including overlaps and matches starting inside a separator.

For an explicit bound set $b=\lceil\log_2(j+2)\rceil$. In the partition at level $k$, the first separator starting at or after position $u=j+1$ begins at some position $p$ with
$$
p-u\le\ell_k+b+3.
$$
If $u$ is in a $W_k$ block, there are at most $\ell_k$ letters before the next separator. If it is inside a separator starting before $u$, that separator has level at most $b+1$ by the bound on its first possible position. Its remaining suffix has length at most $b+3$, and only one $W_k$ block follows it before the next separator. If $u$ is a separator start, take $p=u$. Now $p-1\le2j+b+3\le 2^{b+2}$, so the separator at $p$ has level at most $b+3$ and length at most $b+5$. The later factor of length $\ell_k+2b+8$ beginning at $u$ therefore contains that whole separator. It follows that
$$
L(i,j)\le \ell_k+B(j)\le j-i+B(j),
\qquad B(j)=2\lceil\log_2(j+2)\rceil+8 .
\tag{4}
$$
In particular all $L(i,j)$ are finite, so $w$ is non-eventually-periodic. The logarithmic allowance is of the right order for this word. Starting at the first two zeros of the first $S_t$ gives lag one with $L=t-1$ at a second offset of order $2^t$.

## 3. Density of the construction

The planted match gives every integer in
$$
I_k=[\lceil s_k/(1+\delta)\rceil,\ell_k]
$$
as an element of $E_\delta$. For $0<\delta<1$, these intervals are nonempty and disjoint for all sufficiently large $k$, because $s_k/\ell_k\to1$ and $\ell_{k+1}/\ell_k\to2$. The length of $I_k$ is $q\ell_k+O_\delta(k+1)$. At $X=\ell_m$, their cumulative size is $2q\ell_m+O_\delta((m+1)^2)$, using the explicit formula for $\ell_k$. This proves the required lower bound for the upper density and, together with Section 1, establishes sharpness for $0<\delta<1/2$.

There is also a direct check of the density on the constructed word. For $n\in E_\delta$ with $n\le X$, choose a witness $j\le(1+\delta)n$ and the $k$ in (4). Then
$$
\left\lceil\frac{\ell_k}{1+\delta}\right\rceil\le n\le
\ell_k+B(\lfloor(1+\delta)X\rfloor).
$$
There are $O_\delta(\log(2X))$ possible $k$, since $\ell_k\le j\le(1+\delta)X$. For each $k$, this interval adds $O_\delta(\log(2X))$ lengths to $I_k$ inside $[1,X]$, using $s_k-\ell_k=k+3$. The exceptional count thus differs from the count in the planted intervals by $O_\delta(\log^2(2X))$. The planted count divided by $X$ increases across intervals and decreases across gaps. Its limiting peaks occur at $X=\ell_m$ and equal $2q$. Its limiting troughs occur just before $\lceil s_{m+1}/(1+\delta)\rceil$ and equal $q(1+\delta)=\delta$. This gives both densities for the constructed word throughout $0<\delta<1$. The all-word upper bound proved here uses $0<\delta<1/2$.

The Phase 66 [control](../Integration-plan.md) used a different ceiling and scale ratio for a logarithm-squared count. Here the deterministic maximal zero runs make separator identity testable at arbitrary offsets while retaining the ratio-two scales. Both results concern abstract words. Historical priority remains unassessed.

## 4. Finite replay

**Finite certificate.** The replay computes all truncated common-prefix lengths in $W_{11}$ using a descending scan for each lag. It checks (4) with $\ell_k$ against every offset pair. For each tested $\delta$ it computes the exact exceptional count at $X=2547$, checks every planted length and tests the upper interval inclusion. The prefix contains all windows needed at that cut. The infinite conclusion follows from the paper proof above.

Run the following code on standard input with both `python3 -I -B -` and `python3 -I -B -O -`. Both runs on Hail used Python 3.14.4 and returned identical output.

~~~python
from bisect import bisect_right
from hashlib import sha256

word = "1"
ell = [1]
for t in range(1, 12):
    word = word + "1" + "0" * t + "1" + word
    ell.append(len(word))
N = len(word)
allowance = [2 * (j + 1).bit_length() + 8 for j in range(N)]
best = [0] * N
excess = 0
for d in range(1, N):
    k = bisect_right(ell, d) - 1
    match = 0
    for j in range(N - 1, d - 1, -1):
        match = match + 1 if word[j - d] == word[j] else 0
        if match > ell[k] + allowance[j]:
            raise RuntimeError(("ceiling", j - d, j, match))
        excess = max(excess, match - d)
        best[j] = max(best[j], match)

X = ell[9]
first = [N] * (X + 1)
largest = 0
for j, height in enumerate(best):
    for n in range(largest + 1, min(X, height) + 1):
        first[n] = j
    largest = max(largest, height)

print("prefix", N, sha256(word.encode("ascii")).hexdigest())
print("pairs", N * (N - 1) // 2, "max truncated L-d", excess)
for a, b in [(1, 10), (1, 4), (49, 100), (1, 2), (3, 4)]:
    if X + (a + b) * X // b > N:
        raise RuntimeError("incomplete prefix for density check")
    actual = planted = 0
    for n in range(1, X + 1):
        cap = (a + b) * n // b
        eligible = first[n] <= cap
        guaranteed = any(5 * 2**k - 1 <= cap and n <= m
                         for k, m in enumerate(ell[:-1]))
        in_envelope = any(m <= cap and n <= m + allowance[cap]
                          for m in ell)
        if (guaranteed and not eligible) or (eligible and not in_envelope):
            raise RuntimeError(("interval coverage", a, b, n))
        actual += eligible
        planted += guaranteed
    print("delta", a, b, "X", X, "actual", actual, "planted", planted)
~~~

~~~text
prefix 10225 08c57a1222c1e7748e8373c9a2fcfe22a63faac6ea8b669333a7d532b078ca53
pairs 52270200 max truncated L-d 9
delta 1 10 X 2547 actual 450 planted 405
delta 1 4 X 2547 actual 1003 planted 953
delta 49 100 X 2547 actual 1665 planted 1610
delta 1 2 X 2547 actual 1693 planted 1636
delta 3 4 X 2547 actual 2180 planted 2118
~~~
