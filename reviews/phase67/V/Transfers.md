# From integer approximation to the density of repetition lengths

## 1. Every finite lower threshold

**Paper proof.** For every infinite word on a finite alphabet and every fixed real $c>1$, these three statements are equivalent.

1. $\liminf r(n)/n\ge c$, with $r$ the length of the shortest prefix with a repeated length-$n$ block.
2. Almost every length in the sense of natural density has $r(n)>cn$.
3. For each prescribed $h:\mathbb N\to\mathbb N$ with $h(n)=o(n)$, almost every length has $r(n)>cn+h(n)$.

The implication from 3 to 2 is immediate. If $r(N)\le(c-\epsilon)N$ infinitely often, truncation gives $r(n)-n\le r(N)-N$ and then $r(n)\le cn$ throughout $[(1-\epsilon/(c-1))N,N]$. Choose $0<\epsilon<c-1$ to contradict 2. This direction for all $c$ and the whole equivalence at $c=2$ are [kernel-verified](../R/General.lean).

For the forward implication put $A=1/(c-1)>0$. Under 1 no two tails agree forever. Their matching lengths obey $L(i,j)\le Aj+o(j)$ uniformly in $0\le i<j$. Indeed $r(L)\le j+L$ for a positive match, so for every sufficiently small $\epsilon>0$ one has $L\le j/(c-1-\epsilon)$ once $L$ is large. Bounded lengths cause no issue. Thus
$$
F(Y)=1+\max_{i<j\le Y}(L(i,j)-Aj)_+=o(Y)
$$
by separating a finite initial segment. Likewise $\max_{n\le X}h(n)=o(X)$ without monotonicity. Every bad length $n\le X$ has a witness with $j\le Y=\lceil(c-1)X+\max_{n\le X}h(n)\rceil$ and $n\ge Aj-K$ for $K=A\max_{n\le X}h(n)$.

Here is the overlap step for **any** positive slope. Choose $0<\xi<A^3/(3A^2+3A+1)$ and fix $\epsilon>0$. For two witnesses of lengths $n,m$ with $\epsilon X\le j\le J\le(1+\xi)j$, put $\Delta=J-j$, $M=\min(n-\Delta,m)$ and $F=F(Y)$. For large $X$ we have
$$
M\ge Aj-K-\Delta>0,\qquad (A+1)^2 M>(2A+1)(AJ+F).
$$
The second inequality follows by substitution, with leading slack at least $[A^3-(3A^2+3A+1)\xi]j$.

Equal lags concatenate. For different lags write $p<P$ in increasing order. The overlap beginning at $J$ has copies at $J-P$ and $J-p$, so $Ap\le AJ+F-M=:B$. The overlap has period $p$ if $p<M$, and transporting it to $J-P$ gives $AP\le B+(A+1)p$. The latter inequality also holds if $p\ge M$ since $P\le J$. Therefore $P\le (2A+1)B/A^2<M$. To extend the older match through the second one's end, process each new position in increasing order. Shift that position and its partner back by the later lag, using the later match for both. The resulting pair is already covered by the older equality. This gives $\Delta+m\le Aj+F$.

Hence in each interval of ratio $1+\xi$ the least second offset $j_*$ places every bad length in $[Aj_*-K,Aj_*+F]$. Finitely many intervals depending on $\epsilon,c$ cover $[\epsilon X,Y]$. They cost $o(X)$ lengths. Smaller offsets cost at most $A\epsilon X+F+1$ lengths. Let $\epsilon$ decrease to zero. This proves 3. The case $A<1$ is included. No claimed sharp jump ratio is needed.

## 2. Two quantitative hypotheses

For the ordinary uniform ceiling $L(i,j)\le j+o(j)$, write $E_\delta=\{n:r(n)\le(2+\delta)n\}$. The [formal proportional theorem](../R/General.lean) gives
$$
\overline d(E_\delta)\le\min(1,7\delta/(1+\delta)).
$$
This improves the proposed $\delta(8+4\delta)/(1-3\delta)$ where that bound is informative. The key estimate for distinct earliest offsets $j<J$ at lengths $n<m$ is $4n<3j+6(J-j)+3F$, for the strict excess ceiling $F$ through $J$. This is a statement about every word satisfying the hypothesis, including the digits of $e$ by the prior Padé estimate.

For the stronger uniform **lag** ceiling $L(i,j)\le j-i+o(j)$ the [sharp paper result](../Reviews/construction.md) gives
$$
\overline d(E_\delta)\le 2\delta/(1+\delta),\qquad 0<\delta<1/2.
$$
A single binary word attains equality throughout that range. The proof uses strict records of the maximum matching length at each second offset. The competing lag ordering that might defeat the spacing estimate implies $n\le 2\delta n+o(n)$ for two qualifying records. This is why the objection in [the other review](../Reviews/density.md) about nonqualifying records is immaterial. The example is sharp for this word hypothesis, without any assertion that it satisfies a full rational approximation theorem. At $\delta=1/4$ the bound is $2/5$. This gives a positive fraction of lengths exceeding a fixed linear threshold. It does not give density one there.

## 3. Scope for real numbers

A length-$L$ match gives $|qx-p|<b^{-L}$ for $q=b^j-b^i$ by subtracting the two floors. If for every $\epsilon>0$ all sufficiently large denominators satisfy $|x-p/q|\ge q^{-\mu-\epsilon}$, then $L<(\mu-1+\epsilon)j$. Here $q\ge b^{j-1}$, so the cutoff is uniform. Apply §1 with $c=1+1/(\mu-1)$. At $\mu=2$ the transfer is formalized under the exact hypothesis **RationalFloor**. A denominator-form Ridout bound $|x-p/q|\ge s_D(q)q^{-2-\epsilon}$ for $D$ the primes dividing $b$ gives $s_D(q)=b^i$ exactly, hence the stronger lag ceiling. A bound restricted to denominators entirely supported on $D$ does not suffice.

* **Euler's number.** The earlier standalone count and density result applies, with the new ordinary proportional improvement. The required full lag ceiling has not been established here.
* **Quadratics.** For $\sqrt2,\varphi$ the direct norm proof is in [General.lean](../R/General.lean). It gives $L(i,j)\le j$ for every base at least three and $L(i,j)\le j+1$ in binary, as well as an explicit logarithmic count at fixed allowance. See the [ternary run theorem](../Q/Doubling.md) for the distinct lag-one application.
* **Every irrational algebraic number.** A stronger published input supersedes using Roth alone. [Adamczewski, Proposition ABL, pp. 3095–3096](https://adamczewski.perso.math.cnrs.fr/HS.pdf#page=12) restates the transcendence criterion from the subspace theorem. The digit word has Diophantine exponent one. A match yields a prefix $UV^{1+L/(j-i)}$ with $|U|=i$, $|V|=j-i$, and length ratio $(j+L)/j$. If $r(n)\le Cn$ at unbounded lengths for fixed $C>1$, these prefixes have ratios at least $1+1/(C-1)$, impossible. Thus $r(n)/n\to\infty$. This is a deduction from earlier published mathematics. It subsumes all fixed proportional tests eventually, without supplying the small explicit cutoffs above.
* **Natural logarithm of two and π.** At the published approximation bounds, §1 gives density one for every sublinear additive allowance above the respective thresholds $1+1/2.57455391$ and $1+1/6.103205334138$ from [Marcovecchio, Theorem 1.1](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=1) and [Zeilberger–Zudilin](https://arxiv.org/abs/1912.06345). At threshold two the statement uses unrefereed **External input** from [Liu–Jiang–Zhang v3, Theorem 1](https://arxiv.org/pdf/2610.10192v3#page=2) and [OpenAI's selected π statement](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/017.md). For the sharper $2\delta/(1+\delta)$ conclusion the separate inputs are [Krisman, Theorem 1.1, version 1](https://hexagonmath.org/pdf/2612.00577v1#page=2) and [Yu, Theorem 1.1](https://arxiv.org/pdf/2612.11441v1#page=3). These applications are **Conditional** on the stated external inputs, with no local replay of their external formalizations. Yu's first repeated factor position omits the length of the word. Yu's limsup at least two translates to at least three in prefix-length notation and is a different quantifier.

The ordinary all-threshold argument adapts the Phase 66 single-interval proof. The coordinator proposed the lag-sensitive density bound and telescoping argument. Sol proved the record version and sharp example. Opus supplied a second examination of spacing. See [the source ledger](sources.md) for underlying pins and limits.
