# What repetition estimates can force

**Paper proof.** These arguments concern words. They do not claim that a constructed word has the Padé columns of Euler's number.

## 1. The linear threshold

Let $r(n)$ denote shortest prefix length containing a repeat. The function $r(n)-n$ is nondecreasing by truncation. Suppose $c>1$ and $\{n:r(n)\le cn\}$ has density zero. If $r(N)\le(c-\epsilon)N$ with $0<\epsilon<c-1$, every integer in $[(1-\epsilon/(c-1))N,N]$ is exceptional by monotonicity. Arbitrarily large such $N$ are impossible. Thus $\liminf r(n)/n\ge c$.

A run of $g\ge2$ equal digits after position $t$ gives $r(g-1)\le t+g$. For unbounded gaps, apply the preceding lower limit to $g-1$ and then send the error to zero. Bounded gaps contribute zero to the limiting ratio. Thus $\limsup g_j/t_j\le1/(c-1)$. With the [literal change identity](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/notes/phase65/w1-e3a-euler-literal-opus.md#L72-L133), any fixed $c>2$ would force $\mu_*(e;b)<2$. Its converse for lag one is essentially the same run bound. The [formal run conversion](R1.lean) does not prove the missing linear gain.

## 2. A sparse control even for any fixed linear prefix

For $c>1$, choose $1<\rho<\sqrt{c/(c-1)}$. Put digit $b-1$ at positions $a_m=\lfloor\rho^m\rfloor$ from a sufficiently late index and zero elsewhere. The gaps eventually increase strictly beyond every earlier gap, since their successive differences are at least $(\rho-1)^2\rho^{m-2}-2$. Unbounded gaps and infinitely many marks give nonperiodicity.

For $0\le i\le(c-1)n$ take the last mark $a_m\le i+n$. Its predecessor satisfies

$$
a_{m-1}>(i+n)/\rho^2-1\ge i+(c/\rho^2-c+1)n-1.
$$

The coefficient is positive. Thus every such window eventually contains its last two marks. Their gap determines $m$, and their relative positions determine $i$. All length-$n$ windows in the first $\lfloor cn\rfloor$ places are distinct. For $\rho=4/3$, $c=9/4$ the coefficient is $1/64$ as in Appendix B. The [finite replay](check.txt) uses the brief's exact $m=4,\ldots,50$.

There are $O(\log N)$ binary changes and the ternary word omits 1. For $L=\lceil\log_b N\rceil$, only $O(L\log(N+L))$ of the first $N$ shifts see a mark in the first $L$ places. Every other shift lies in $[0,b^{-L})$ since no tail is all $b-1$. Testing this half-open interval gives $1-D_N=O(\log^2 N/N)$. Consequently even a fixed linear gain valid at every late length does not by itself force named recurrence, a positive discrepancy gap or superlogarithmic changes.

## 3. Sharpness even when all near matches start early

This is a different construction from the two initial attempts in [Sharpness.md](Sharpness.md). It proves sharpness of the counting order under the match ceiling and a late-start exclusion. It leaves arithmetic sharpness for $e$ open.

Fix $b\ge2$. Use only the symbols 0 and 1. At stages $s=4^k$ starting sufficiently late put $r_s=\lfloor\log_b s\rfloor$, $h_s=\lceil4\log_2 s\rceil$. Starting with a finite prefix (empty is fine), do the following.

1. Append a fresh binary block to reach length $s$. Require every length-$h_s$ word internal to this new block to occur there just once and never wholly within the old prefix. The lexicographically first valid choice makes the construction deterministic. A uniform random choice fails with probability at most $2s^2\,2^{-h_s}<1$. For two overlapping subwords at distance $d<h_s$, equality imposes period $d$ on $h_s+d$ bits, leaving exactly $d$ free bits. Comparisons with old words cost the same $2^{-h_s}$ each.
2. Copy the entire prefix of length $s$, append its first $r_s$ letters again, and append the binary complement of its letter at position $r_s+1$. The new length is $2s+r_s+1$.

The old prefix at stage $s$ has length $s/2+O(\log s)$. A segment of length $2h_s$ inside the fresh block cannot have an earlier occurrence. Its proposed earlier occurrence could cross the old/fresh boundary only once. Some $h_s$ consecutive letters would lie wholly in one piece, contradicting absence or uniqueness. Similarly a $4h_s$ segment inside the **copied** fresh block can only have an earlier occurrence at distance $s$. Split the earlier occurrence among old, fresh, copied old and copied fresh. One piece has length at least $h_s$, and the only possible source is the corresponding original fresh location. An internal copied occurrence at a different position also contradicts uniqueness.

Choose the unique scale $0.6s\le j<2.4s$. If $L(i,j)\ge0.9j$, the later occurrence contains all positions in $(j,1.9j]$.

* For $j\le0.99s$ it contains a segment of length $2h_s$ wholly inside the fresh block, which is impossible.
* For $0.99s<j<1.10s$ it contains a segment of length $4h_s$ starting near $1.7s$ in the copied fresh block. Hence $j-i=s$.
* For $1.10s\le j<2.4s$ it contains a segment of length $2h_{4s}$ inside the next fresh block. Indeed the intersection with $(2s+r_s+1,4s]$ has length at least $0.09s-O(\log s)$. This too is impossible.

For the surviving lag $s$ we have $j=s+i$ and $L(i,j)=s+r_s-i$ by the breaker. In particular all late pairs satisfy $L(i,j)\le j+\log_b j$, and those with $L\ge j$ have $2i\le r_s$. They obey the even-base logarithmic start restriction. The exclusion of all fixed lags at late near matches also proves nonperiodicity. The finitely many early offsets contribute only finitely many lengths.

At $K=0$ the exceptional set is therefore, up to a finite initial difference, exactly the disjoint union of $[s,s+r_s]$ over the stages. The witness $i=0$ covers each interval. Summing gives

$$
E(X,0)=\frac{(\ln X)^2}{2\ln4\,\ln b}+O_b(\log X).
$$

For stages with $s\ge 20K$ the corresponding intervals extend to $[s-K,s+r_s]$ by the same argument. This proves the logarithm-squared obstruction even with the short-start condition. It uses no assertion about $q\|qx\|$ away from these digit tests. The earlier ratio-two prefix proposal remains unproved as stated. The separator construction in the preliminary note also needs a finite-prefix allowance when $c=1$ there and $r_0$ would otherwise be undefined.

The fresh-block construction and interval split are by the coordinator, following Sonnet's separator and prefix attempts. [Opus's internal check](Referee-Sharp.md) tested the construction. Historical priority is unassessed.
