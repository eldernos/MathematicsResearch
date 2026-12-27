# Why the true overhead cannot replace its running maximum

**Paper proof.** There is a total computable continuous injection $F$ with every output binary normal and

~~~math
 \sum_j2^{-r(2^j)}=\infty,\qquad r(n)=L(n)-n.
~~~

Here $L$ is the actual uniform recovery length of [the converse](README.md). We will only **upper** bound $r$ on these scales, which gives the required lower bound on the sum. This is an unrestricted encoder with very large lookahead.

For motivation, with decreasing allowances the average child size can lie strictly below a noninteger ceiling without losing a whole unit. For three parent words, input increment 3 and allowances falling from 1 to 0, each word has four possible extensions. Delete one per word. Nine slots remain and eight children can each have size one. The normalized drop from $3/2$ to 1 is only $1/2$. The following construction makes such small drops recur often.

## 1. A descending list of dyadic rationals

Index the list by $j$ starting at $j_5=1024$. For stage $s\ge5$ let

~~~math
 D_s=s+2^s,\qquad
 j_{s+1}=j_s+2^{2^s-1}.
~~~

List all points from $2^{-s}$ down to $2^{-s-1}$ in steps of $2^{-D_s}$, sharing the last endpoint with the next stage. This gives exactly $j_{s+1}-j_s$ transitions. Reduce the fractions and write

~~~math
 q_j=k_j2^{-h_j},\qquad k_j\ \text{odd}.
~~~

At $j_s$ we have $k_j=1,h_j=s$. For $j_s\le j<j_{s+1}$ both endpoint exponents $h_j,h_{j+1}$ are at most $D_s\le j/4$. Indeed $4D_5\le1024$, and $2^{2^s-1}\ge4D_{s+1}$ for $s\ge5$ (already $2^s-1\ge s+4$). At interior points each reduced exponent $h=s+2,\ldots,D_s$ occurs $2^{h-s-2}$ times by counting odd numerators strictly between $2^{h-s-1}$ and $2^{h-s}$. Thus

~~~math
 \sum_{j_s<j<j_{s+1}} 2^{-h_j}
 = (D_s-s-1)2^{-s-2}
 = \frac{2^s-1}{2^{s+2}}.
~~~

The stage sums stay bounded away from zero, although the total drop of the $q_j$ is finite.

## 2. Enough good suffixes at every step

Set $n_j=2^j$, $m_j=n_j+h_j$, and let $M=m_{j+1}-m_j$ at step $j$. Then $2^{j-1}\le M\le 2^{j+1}$. We need at least a fraction $1-2^{-D_s}$ of all $M$-bit words to pass the following tests. At prefix lengths $t=\lfloor a M/j\rfloor$ for $1\le a\le j$, check every binary word of every width $1\le l\le\lfloor\log_2 j\rfloor$. Require its overlapping count divided by $t-l+1$ to differ from $2^{-l}$ by at most $1/j$.

Under fair independent bits each indicator has the stated mean. Each of the $t-l+1$ starts has at most $2l-1$ possibly dependent starts including itself, with covariance in absolute value at most one. Hence the variance of the frequency is at most $(2l-1)/(t-l+1)$. As $t-l+1\ge M/(2j)$ and $l\le j$, the failure probability per test is at most $4j^4/M$ by Chebyshev. There are at most $2j^2$ tests. The rejected fraction is bounded by

~~~math
 8j^6/M\le16j^6 2^{-j}\le 2^{-j/4}\le 2^{-D_s}.
~~~

The middle bound follows from $4+6\log_2 j\le3j/4$ at 1024 and increasing slack thereafter.

Every concatenation of passing suffixes after any initial $m_{1024}$ bits is normal. To see this, fix a width $l$ and a word. From some step onward its count in any partial suffix of length $t$ differs from $t2^{-l}$ by at most $2M/j+1+l$. Indeed round down to the preceding test length (allow zero). The tested discrepancy against that length is at most $M/j+l$, and the additional positions change the signed discrepancy by at most $\lceil M/j\rceil$. At seams there are at most $l-1$ crossing starts each. At an output cutoff in step $J$ the completed suffix lengths sum to at most the cutoff, and $M_J$ is at most twice the cutoff. The finitely many early steps contribute a fixed error, late relative errors are arbitrarily small, and $O(lJ)$ seam and rounding errors divided by $2^J$ vanish. Changing the denominator to the number of complete windows changes nothing in the limit. This argument also constructs a computable normal filler by taking the lexicographically first passing suffix each time.

## 3. Assigning the prefixes and obtaining a continuous map

At level $j$ assign to each source prefix of length $n_j$ a pool of $k_j$ output words of length $m_j$, disjoint between sources. Initially append $h_j$ zero bits to each source prefix, since $k_j=1$. At each transition extend the $k_j$ words by all passing suffixes. There are enough slots to assign $k_{j+1}$ of these extensions to each of the $2^{n_{j+1}-n_j}$ source descendants, since

~~~math
 k_j(1-2^{-D_s})2^{m_{j+1}-m_j}
 \ge 2^{n_{j+1}-n_j}k_{j+1}.
~~~

After cancellation this is $q_j(1-2^{-D_s})\ge q_{j+1}$, which holds because $q_j\le1$ and the grid step is $2^{-D_s}$. Use lexicographic order of slots and descendants and discard excess. The pools are permissions. There is no need for every assigned slot to occur in the eventual image.

For an infinite source, each stage endpoint $j_s$ now specifies a **single** output prefix. These prefixes extend one another by construction, since every later pool projects inside the earlier pool of its source ancestor. They define one output whose prefix at every intermediate level belongs to its assigned pool. Its successive suffixes pass the tests, proving normality. To compute any output bit, read the finite source prefix through the next singleton level and carry out the finite assignments up to that level. This proves total computability and continuity without requiring an infinite choice of a path or an efficient search.

Disjointness implies $L(2^j)\le2^j+h_j$, hence $2^{-r(2^j)}\ge2^{-h_j}$. The stage sums in §1 give divergence. At the singleton levels $r(2^{j_s})\le s$ while $\log_2 j_s\ge2^{s-1}-1$ for $s>5$. Thus even the pointwise lower estimate above the double logarithm for the running maximum fails for $r$. There is no conflict with $r(n)\to\infty$. Between sampled levels the construction guarantees recovery by the next level, which can leave a large delay. It supplies no comparably small all-cutoff deadline.
