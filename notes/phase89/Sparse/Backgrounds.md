# Periodic backgrounds preserve the same exclusion

**Paper proof.** The all-qualities obstruction can coexist with every possible stationary binary word law, even along one computable orbit. There is also a computable base-two normal number and, for every cut M, a computable irrational agreeing with it for M digits but with density zero of ones and extreme discrepancy tending to one. **One numerical constant and one onset work for the entire family**, independently of M, of the prescribed word law, and of the rate at which the law changes.

## A local comparison independent of the background

Use the shells, $h_m,q_m$ and sparse bit sequence from the [construction](README.md), with no rescaling. In each shell $(2^m,2^{m+1}]$, $m\ge16$, choose an arbitrary binary background of period dividing $q_m$. Repeat from the left edge of that shell and flip the bit at offset $j q_m$ exactly when the exponent of two in $j$ is even. Allow any first $2^{16}$ digits. Each late shell contains both symbols, since the first and second lattice sites have opposite bits. No endpoint ambiguity occurs.

For every member $x$, every integer $d\ge2$, $D\ge1$ and integer $v\ge1024d(1+\log_2D)$,

~~~math
 \|D2^v x\|\le2^{-v/d}
 \quad\Longrightarrow\quad
 \log v\le 2^{27}d^2\log^2(2d).
~~~

Here unmarked logarithms are natural. This also implies irrationality by taking $D$ equal to a putative denominator. The constant follows by extending the [blind comparison](../../../reviews/phase89/B-blind.md). For completeness let $T=v/d$, $m=\lfloor\log_2v\rfloor$. If $m\ge16$ and both $h_m,h_{m+1}\ge128d$, split the closed interval of shifts from $v$ to $v+\lfloor T/2\rfloor$ at the shell boundary. A piece $[L,R]$ has length at least $T/4-1/2$ in $[A,2A]$, $A=2^k$ for $k=m$ or $m+1$. Then $q=q_k\le T/64$. Choose a nonnegative power of two $p$ (including 1) such that $T/128\le K=pq\le T/64$. Take the first $s\ge L$ congruent to $A+K$ modulo $4K$. We have $s<L+4K$ and $s+2K+1\le R$. The two suffixes at $s,s+K$ see exactly the same background through offset $K+1$.

Their flip masks agree before offset $K$. Indeed at non-grid offsets both masks vanish, and at an intermediate lattice site the two grid indices have the same nonzero residue modulo $p$, hence the same valuation. At $K$ the indices are $(4i+2)p,(4i+3)p$ for the same integer $i\ge0$. Their valuations differ by one. At $K+1$ neither is flipped. Thus the two suffix values differ in absolute value by at least $2^{-K-1}$ and at most $2^{1-K}$, even allowing arbitrary tails. Multiplication by $D$ leaves this absolute difference below $1/2$ since $\log_2 D\le T/1024-1$. It therefore equals its distance from an integer. The proposed exception propagates to both shifts with error at most $2^{-T/2}$ each, impossible as $K+2<T/2$.

For $H=\log_2(2d)$ and $m_0=2^{26}d^2H^2$, $\log_2m_0\le16H$. The lower bound $h_k\ge\sqrt{k}/(4\log_2 k)$ gives $h_k\ge128d$ for $k\ge m_0$ by monotonicity of the latter function there. Thus $m<m_0$ and $\log v<(m_0+1)\log 2$, giving the stated constant. The proof also works with the fixed rescaling of the grid in the sparse construction once the new spacing exceeds two and is divisible by the chosen background period. In particular the leading chain constant can be made as small as required for the eventual Phase 88 comparison.

An arbitrary long **specified** prefix need not be admissible with these constants. Repeating a fixed balanced period of length $P$ through $2v$ makes $\|(2^P-1)2^v x\|\le(2^P-1)2^{-v}$ for every completion, contradicting the estimate with $d=2$ at sufficiently large $v$. The distinction here is between arbitrary strings and prefixes of a particular well-distributed computable number.

## A common rich prefix at every cut

For the normal member use, on shell $m$, a cyclic binary de Bruijn word of order $r=\lfloor\log_2 m\rfloor$. Such a cycle is obtained by an Euler tour on the graph of overlapping $(r-1)$-blocks. Each vertex has two incoming and two outgoing edges, and appending the digits of any target vertex gives a path to it. Start at the zero vertex, always choosing the least unused outgoing label when forming a tour by the usual stack algorithm. Read the resulting cyclic edge labels. Its period $2^r\le m$ divides $q_m$, a power of two at least $2^m/\sqrt m$. The algorithm is uniform and uses polynomial time in the bit length of a queried position since there are at most $m$ edges, and all other operations are on $O(m)$ bits.

Every cyclic $j$-word for fixed $j\le r$ occurs exactly $2^{r-j}$ times per period. For a partial shell, the error in the count from the incomplete period is at most $2^r$. At most $j-1$ starts are disturbed at its right boundary, and each flip affects at most $j$ starts. At a prefix ending in shell $M$ the total error in any fixed word count from $N/2^j$ is at most

~~~math
 O_j(1)+\sum_{m=16}^M(2^r+j+j h_m)=O_j(M^2).
~~~

The constant absorbs all shells of order below $j$ and the initial digits. Starts range from zero to $N-1$, using lookahead. Restricting to the N-digit string drops at most $j-1$ starts. This proves base-two normality including intermediate cutoffs. For example once all words at a fixed depth have the correct limiting frequencies, bracketing intervals by that grid costs at most twice the mesh. Letting the depth increase gives $D_N\to0$.

To match any M digits of this member, keep the backgrounds through the entire shell containing M, and use zero thereafter. The new word differs from the sparse example only in a finite initial segment, hence has the four sparse orders, including the scaled discrepancy gap. Both numbers still satisfy the same implication above **from the very same first index**. Any fixed finite menu of words and any positive tolerance are simultaneously met by all sufficiently long matched prefixes. To match a certificate with lookahead, include that lookahead in M. A still narrower interval containing the normal value in its interior can likewise be met by increasing M. A separately specified arithmetic identity is not part of this construction.

## One orbit with every stationary law as a subsequential limit

Consider the space of one-sided binary sequences and its left shift. For a sequence $z$ let $\mu_N$ assign mass $1/N$ to each of its first N shifted copies, counting multiplicities. Convergence here means convergence on every finite word cylinder. Every subsequential limit is shift invariant by telescoping, with endpoint cost at most $1/N$ on a cylinder.

The periodic word laws of power-of-two period are dense among all invariant probabilities. Here is an elementary argument. For a specified depth $j$ and error $\epsilon$, take a large power of two $L$ with $2j/L<\epsilon/2$. Approximate the length-L marginal in total absolute error below $\epsilon/2$ by probabilities with a common power-of-two denominator $Q$, rounding down and distributing the remaining units. Concatenate $Q$ words of length L with those multiplicities into a cycle. On each interior offset the true marginal at length up to j is the desired one by stationarity. The rounding costs at most $\epsilon/2$ and the crossings at most $j/L$. This proves density without requiring that the given measure be ergodic or computable.

Use epochs numbered $s=1,2,\ldots$, from shell $a_s=16+s^2$ up to but excluding shell $a_{s+1}$. Begin with zero backgrounds. For epoch s put $i=1+\nu_2(s)$ and write $i+1$ in binary without its initial one. Use the first largest power-of-two number of bits of the remaining nonempty string as the repeated period. Every word of power-of-two length occurs in infinitely many epochs, since prepending one to that word specifies a possible $i+1$. The length divides every $q_m$ in its epoch. The background is continuous across shell seams within the epoch because each shell has a whole number of periods.

At the end of epoch s the initial fraction occupied by earlier epochs is $2^{-(2s+1)}$. For any fixed word length j the errors due to seam crossings and to flips are at most $O_j(1+\sum_{m\le a_{s+1}}h_m)$ starts besides that initial segment. Dividing by the total gives a vanishing error even as the chosen periods vary. Every periodic law above is thus a limit, and a diagonal choice of epochs gives every invariant probability. This is a single computable orbit with polynomial query cost in the bit length of the index. The assertion concerns symbolic frequencies. Pushing forward by binary evaluation modulo one also gives all doubling-invariant circle laws, because the canonical digit map is a measurable shift-equivariant lift.

There is more information at the zero epochs. Replace the epoch endpoints by $a_1=17$, $a_{s+1}=2^{a_s}$, keeping the schedule of periods. An input position can locate its epoch by capping the recursion at one above its shell index. At a zero epoch endpoint $N=2^{a_{s+1}}$, the initial segment has length $2^{a_s}=\log_2 N=o(G(N))$. Compare this finite block with the sparse expansion. The number
of ones and changes differ by at most $\log_2 N+2$. The last
$J=\lceil\log_2 N\rceil$ suffixes may see a different future.
Except for those and the initial segment, every shift has the same
first J bits as its sparse counterpart. For visits it suffices to
compare the first four bits. In late sparse shells these contain at
most one one. If it comes first the possible phases lie in
$[1/2,9/16]$, inside the target, and otherwise they lie below
$106/257$. Thus at most $O(\log N)$ starts can change status.
For discrepancy the paired phases are within $2^{-J}$. Enlarging
and shrinking each test interval at both ends and clipping at the
unit endpoints costs at most $2N2^{-J}$ besides the omitted starts.
The two signs and both suprema therefore differ by at most
$O(\log N)$ in unnormalized units. This proves the four sparse
orders along these endpoints even with entirely different later
digits. See the [endpoint review](../../../reviews/phase89/B-challenge.md). Along another subsequence the word laws approach the fair Bernoulli law, hence $D_N\to0$ there by grid bracketing. Since $|D_{N+1}-D_N|\le1/(N+1)$, the discrepancy limit set is exactly $[0,1]$. The construction also allows any finite run of earlier epochs to be replaced by the normal backgrounds, preserving their common prefix and all of these conclusions.

This separates a uniform numerical restriction from an identifying recurrence. It makes no assertion that binary normality extends to independent bases. The approximation implication permits every one of these incompatible outcomes.

## Earlier oscillation results

The unrestricted oscillation property has classical precedents, including
[Olsen (2004)](https://doi.org/10.1017/S0305004104007601) on limiting
word statistics. [Yu, Theorem 1.6](https://arxiv.org/pdf/2612.11441v1#page=4)
also states the coexistence of all stationary laws and simultaneous
finite-prime approximation restrictions. His qualitative bound with
empty numerator support and denominator support at two would already
exclude the relevant large shifts at each fixed d. Indeed write
$q=D2^v$ and use $s_{\{2\}}(q)\ge2^v$. After multiplying the
approximation lower bound by q, the loss is at most
$D^{1+\epsilon}2^{v\epsilon}$ in the denominator. For
$\epsilon=1/(4d)$ and the present cutoff this is strictly less than
$2^{v/d}$. For fixed d a nearest numerator is nonzero at late
shifts. This comparison is conditional on that preprint. Our argument
uses no such premise. The explicit simultaneous dependence on d, the
computable constructions with common prefixes and the sparse rates are
the distinctions here. We claim no priority for oscillation by itself.

## Checks

[Finite comparison](background.py) · [Expected transcript](background_expected.txt). Exhaustion on small grids checks arbitrary backgrounds, the flipped centre, both extremal tails, and the failure when the period condition is removed. The cycle and epoch checks concern finite instances only.
