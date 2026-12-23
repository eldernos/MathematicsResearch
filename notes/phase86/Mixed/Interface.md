# Shared odd packets for the endpoint calculations

Base 17e083832c2c20e5dfa7fa2a28b810eeb9a65f41. Use exactly the
[LS-47 §1](../../phase85/Mixed/README.md) cube-root law. Label 1 by 0.
For each integer $r\ge1$ put $N=3^r$, $K=\max(3,\lfloor r^{1/3}\rfloor)$,
$w=\lfloor K/3\rfloor$. In increasing order on $N,N+2,\ldots,3N-2$,
each complete block of $w$ slots gets an independent uniform permutation
of $0,\ldots,w-1$. Give the final $t=N\bmod w$ slots labels $0,\ldots,t-1$
in order. One label $\lambda(m)$ owns **both** terms $m,m+1$ across all orders.

For any set $S$ of nonnegative labels, define $L(S),D(S),T(S)$ in that
order by $s=1,2,3$ in

~~~math
X_s(S)=\sum_{m\ {\rm odd},\,m>0,\ \lambda(m)\in S}
2^{-m}\left(m^{-s}+\frac{1}{2(m+1)^s}\right).
~~~

Write $L,D,T$ for the full sums. These are positive-index polylogarithms
at one half by regrouping. The first possible label $i\ge1$ appears
in the first complete block at $r=(3(i+1))^3$.

**Interface to prove.** On a single probability-one event, for every
nonempty proper $S$, the triple has full affine space. Every nonconstant
rational function of the triple over a countable real field fixed before
the draw (include all totals) has vanishing exponential averages along
$b^n$ in every integer base $b\ge2$. Each denominator must be nonzero
as a polynomial on the attainable affine space. For complementary
sets the ambient polynomial $L(S)+L(S^c)-L$ vanishes on this space.
Check each nonzero integer character for tuples. For several sets use
the span of the membership column differences separately in each order,
translated by the totals times the membership column at label zero.
An exhaustive row contributes its true constant, with no cancellation
claim. The same targets apply to the separate deterministic selector
**EqualRate86** with the field generated over the rationals by the
totals of all allowed rational-function sources and packets of positive
rational order, including their radices, periods and residues.
No stream identity with earlier selectors is assumed.

Clock for leading dyadic order $s$ uses $x=n\log_2 b$,
$N\le x<3N$, $h=\lfloor\log_2(N^s)\rfloor$,
$B=2\lfloor(x-h)/2\rfloor$. Use cuts $B-2MK,B+MK$ for each fixed
positive integer $M$, retaining lower cut at least $N$ and upper below
$3N-2t$. No claim of a uniform onset across sets.
