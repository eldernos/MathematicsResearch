# Ordinary Lambert discrepancy from the lengths of charged zero runs

## A sharper binary bound for E(4)

For the ordinary Lambert value $E(4)=\sum_{n\ge1}(4^n-1)^{-1}$,

~~~math
D^+(E(4);2)\le 1989/2000=0.9945.
~~~

The arithmetic occupancy and carry inputs are the ones proved in GF-113. The improvement comes from retaining how many distinct phases each charged run certifies, and from using the interval length in the discrepancy deficit. This is an all-prefix deduction. It does not classify the single-digit frequency. [Arithmetic input and carry charges](../phase32/lambert-power-radices.md#ordinary-e4)

Let $G=300$ and count a charge at a dead zero column when its next $G$ columns meet a least-bit arrival. The lower density of charges is greater than $8227/10000-669558/1000000$. In a completed zero run of length $m$, all charges lie in its last $G$ places. Thus their number is at most $\min(m,G)$. Importantly, the last $r$ zero positions of this run, or the whole run if $m<r$, are shifts whose next digits begin with $0^h1$ for some $1\le h\le r$. Their phases lie in $[2^{-r-1},1/2)$. Include also the last one in the following completed one run. Its phase begins with `10` and has circle norm at least $1/4$. The marked last-one positions are distinct as the zero runs vary. At most two end zero runs or following one runs can be incomplete, costing boundedly many charges for fixed $G$.

For $1\le r\le G$ each retained run produces $\min(m,r)+1$ distinct phases, at distinct shifts across all runs. This number is at least $(r+1)\min(m,G)/G$. Indeed $\min(m,r)\ge r\min(m,G)/G$ and $1\ge\min(m,G)/G$. Therefore, writing $u_j=\{2^jE(4)\}$ and $c=51/100000$, for every fixed $1\le r\le G$,

~~~math
\liminf_{N\to\infty}\frac{\#\{0\le j<N:\|u_j\|_{\mathbb T}\ge 2^{-r-1}\}}{N}
\ge (r+1)c.
~~~

The constant follows from $(8227/10000-669558/1000000)/300>c$.

Let $I$ be a half-open circle arc of length $\ell<1/3$. If eight consecutive doubling phases belong to it, lift them to $v_0,\ldots,v_7$ in an interval of length $\ell$. Each integer $2v_i-v_{i+1}$ lies in an interval of length $3\ell<1$, so these integers are the same integer $a$. Thus $|v_0-a|\le\ell/(2^7-1)$. Every point in $I$ has circle norm at most $128\ell/127$. If the first $N$ shifts contain no such eight consecutive members, disjoint successive blocks of eight show that at least $\lfloor N/8\rfloor$ shifts lie outside $I$. The bounds are uniform in the placement of $I$.

It suffices to bound the excess $\mu_N(I)-\ell$ over every circle arc, since the deficit of an ordinary interval equals the excess of its circle complement. For $\ell\ge 11/2000$, the trivial excess bound is at most $1989/2000$. For smaller $\ell$, put $d=127/128$ and choose the largest $r\le10$ with $\ell<d2^{-r-1}$. We have $r\ge6$. If there are eight consecutive members of $I$, the norm estimate excludes every certified shift for this $r$, so $1-\mu_N(I)+\ell\ge (r+1)c+\ell-o(1)$. The error is uniform because only five fixed values of $r$ are used. For $6\le r<10$ the maximal choice gives $\ell\ge d2^{-r-2}$, and for $r=10$ use $\ell\ge0$. All five rational lower bounds exceed $11/2000$. If there are no eight consecutive members, the bound from the disjoint blocks suffices. This proves the claimed upper discrepancy bound. The short-arc lift estimate is kernel-verified. [Lean statement](../../NormalityChecker/BinaryDiscrepancy.lean) · [Exact constants and controls](../../scripts/phase33_lambert.py)

## Two words can exclude the same periodic cycle

Fix $b\ge2$, $s\ge1$, $B=b^s$, and a finite collection of base-$b$ words of length at most $s+1$, each of lower frequency at least $\delta>0$. Suppose the collection contains a nonconstant word and no period-$s$ digit sequence contains every word in the collection. Then

~~~math
D^+(x;B)\le 1-\min(B^{-2},\delta/2).
~~~

The assumption concerns cyclic occurrences, allowing a start at every offset of the period. Phase 32 handles a single word absent from all periodic cycles. Here the absent word can depend on the tested arc.

Use the two-point short-arc proof of GF-114. Every pair of successive phases in an arc of length $\ell<B^{-2}$ starts within $\ell/(B-1)$ of a fixed point. All pairs in this same arc must use the same circle fixed point. Indeed the enlarged arc has length at most $\ell+2\ell/(B-1)<1/(B-1)$, which is the fixed-point separation when there is more than one. For a nonzero fixed point the leading two base-$B$ digits are determined exactly, so a word missing from the corresponding periodic cycle cannot start at any of the $s$ offsets under a good pair. At the zero fixed point the two templates are constant. The nonconstant word is missing from both. If there is no good pair, every pair is already chargeable.

For the missing word assigned to the tested arc, each pair with an outside member accounts for at most $s$ word starts, and each outside member meets at most two pairs. Endpoint errors are bounded for fixed $s$. Taking the minimum lower frequency of the finitely many words gives the claimed bound for short arcs and their complementary interval deficits. [Phase 32 two-point geometry](../phase32/lambert-power-radices.md#a-word-absent-from-the-periodic-blocks)

Apply this to $0^{k-1}1$ and `0110` in ordinary $E(2^k)$ for $k\ge112$. GF-106 gives the first word and GF-69 gives the second. For $s=k$, the former requires at least $k-1$ different zero residues modulo $s$ and the latter requires two different one residues. No period $k$ permits both. Hence $D^+(E(2^k);2^k)<1$ for every $k\ge112$. In general, fix $h\ge0$ and choose $k$ large enough that $k\ge h+2$ and the length-$h+2$ word $1^{h+2}$ has positive lower frequency by GF-65. The same two-word argument covers every $k\le s\le k+h$, since the words demand at least $k-1+h+2>s$ distinct residues. These conclusions concern multiplicatively dependent observation radices. They use genuine simultaneous digit constraints on the ordinary series. [Large-stretch word theorem, §1.2](../phase27/lambert-frontier-continuation.md) · [GF-69 threshold](../../docs/results.md#gf-69)
