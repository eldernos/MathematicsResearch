# Shorter arrival windows and discrepancy in power radices

## Ordinary E(4)

Let $E(Q)=\sum_{n\ge1}(Q^n-1)^{-1}$. In the ordinary binary expansion of $E(4)$, both `01` and `10` have lower frequency at least $1/2000$. Consequently

~~~math
D^+(E(4);2)\le 999/1000.
~~~

This uses the same coefficients and actual binary carry recurrence as GF-106. The new arithmetic estimate is an exponential tail for the contributions to the least-bit displacement outside the middle sieve band. The output bound is an all-prefix written deduction from that estimate and the formal carry and discrepancy inequalities. [GF-106](../phase31/lambert-reciprocal.md#f4-a-finite-carry-witness-for-the-ordinary-values-at-4-and-2) · [Phase 31 sieve proof](../phase31/reviews/ordinary-e4.md) · [Carry theorem](../../NormalityChecker/LambertTransitionWindows.lean)

Write $V(n)=v_2(\tau(n))$ and $q(n)=kn-V(n)$ for the column of the least set bit of the positive coefficient at source $n$. Use source cutoff $M$, $P_0=1024$, $J=2304$, $z=M^{1/J}$ and displacement cap $B_0=26$. Keep the Phase 31 tests excluding $p^2\mid n$ for $p>P_0$ and excluding middle-prime products exceeding $M^{1/8}$. Their upper discarded fractions are $1/P_0$ and $8/J$, respectively. On sources that pass both tests, the outside-middle term in $V(n)$ is

~~~math
u(n)=\sum_{p\le P_0}v_2(v_p(n)+1)+\sum_{p>z}1_{p\mid n}.
~~~

Keep those with $u(n)\le B_0$. To bound the discarded proportion, let $F(n)=(3/2)^{\sum_{p\le P_0}v_p(n)+\sum_{p>z}1_{p\mid n}}$. This multiplicative majorant for $(3/2)^{u(n)}$ is defined on all $n\le M$. Its divisor convolution $F=1*f$ has nonnegative $f$: the prime-power increments are nonnegative. Bounding each divisibility count by $M/d$ yields

~~~math
\frac1M\sum_{n\le M}F(n)
\le \prod_{p\le P_0}\frac{2p-2}{2p-3}
      \prod_{z<p\le M}\left(1+\frac{1}{2p}\right).
~~~

The second product has limit superior at most $\sqrt J=48$ by the reciprocal-prime Mertens asymptotic at $z=M^{1/J}$ and $1+t\le e^t$. The first product is strictly less than $567/100$ by finite rational multiplication. Markov at the integer threshold 27 therefore gives a retained lower fraction greater than $a=9907/10000$:

~~~math
1-\frac{1}{1024}-\frac{8}{2304}
  -\frac{567}{100}\,48\left(\frac23\right)^{27}>a.
~~~

The Phase 31 upper pair comparison applies to this subset. On a kept pair, the middle products still satisfy their same $M^{1/4}$ bound, the primes dividing the shift still cancel, and the difference of the two outside contributions has absolute value at most $B_0$. In the second-moment upper bound one extends the retained pair sum to the same nonnegative CRT weight sum. In the large-shift tail one uses $V(n)\le\omega(n)+B_0$ on the kept set. The square-weight factor $S=(1-32/(3J))^{-1}$ is $216/215$. With $k=2$ and $G=300$, the lower fraction of width-$G$ windows meeting an anchor is at least

~~~math
\frac{a^2}{2/300+(216/215)(1+26/300)^2}>\frac{8227}{10000}.
~~~

The upper nondead fraction is at most $1.339116/2=0.669558$ by the ordinary popcount mean and carry telescope, including the terminal carry. At every dead column whose next $G$ columns meet an anchor, the binary word must leave its current zero run within $G$ steps. Each complete charged zero run gives one occurrence of each transition and takes at most $G$ charges. The end runs lose at most $2G$ charges. Thus each lower transition frequency is at least $(0.8227-0.669558)/300>1/2000$. The new finite-budget Lean theorem combines the raw count, carry and void count at their full numerical accuracy. Its terminal allowance and the positive margin above give lower transition density at least $1/1000$. The binary discrepancy inequality gives the asserted $D^+$ bound. The proof has no chosen-prefix restriction. [Coefficient mean](../phase24/dense-digit-mass-and-lambert.md) · [Carry budget theorem](../../NormalityChecker/LambertTransitionWindows.lean) · [Discrepancy inequality](../../NormalityChecker/BinaryDiscrepancy.lean) · [Exact constants](../../scripts/phase32_certificates.py)

## A word absent from the periodic blocks

Fix a radix $b\ge2$ and $s\ge1$ and set $B=b^s$. If a length-$s+1$ word whose first and last letters differ has lower base-$b$ frequency $\delta$, then

~~~math
D^+(x;B)\le 1-\min(B^{-2},\delta/2).
~~~

More generally one can take the lower frequency of all starts where digits $s$ positions apart differ. Use canonical digits and orbit indices starting at zero. Let $I$ be a circle arc of length $\ell<B^{-2}$. If $u$ and $Bu\bmod1$ both lie in $I$, then $(B-1)u$ has circle distance at most $\ell$ from zero, so $u$ lies within $\ell/(B-1)$ of a fixed point $j/(B-1)$. For $0<j<B-1$, the fixed point is at distance at least $1/((B-1)B^2)$ from every boundary $v/B^2$. Hence $u$ begins with the same two base-$B$ digits as the fixed point, which are equal. At the circle point zero the nearby two base-$B$ digits are either both zero or both maximal. In all cases the first $2s$ base-$b$ digits repeat a block of length $s$.

Use the first $M$ base-$B$ orbit positions. If the window beginning at base-$b$ shift $sj+r$, $0\le r<s$, violates the period test, the pair of base-$B$ orbit positions $j,j+1$ cannot both belong to $I$. At most $s$ starts charge each pair, and each position outside $I$ is charged by at most two pairs. All starts in the final block cost at most $s$ additional charges. Thus a proportion at least $\delta/2-o(1)$ of the base-$B$ orbit lies outside every short arc, uniformly in that arc, where one may replace $\delta$ by any smaller number before taking the limit. Intervals of length between $B^{-2}$ and $1-B^{-2}$ have absolute discrepancy at most $1-B^{-2}$. For the other intervals apply the short-arc estimate to the interval or to its circle complement. This proves the bound with the same half-open convention as binary discrepancy.

A three-point version grants a longer arc in return for $\delta/3$ rather than $\delta/2$. If three consecutive phases have lifts $v_0,v_1,v_2$ in the same real interval of length $\ell<1/(B+1)$, the two integers $Bv_i-v_{i+1}$ lie in an interval of length at most $(B+1)\ell<1$ and hence equal the same integer $m$. Then

~~~math
\left|v_0-\frac m{B-1}\right|
=\frac{|v_2-v_0|}{B^2-1}<\frac1{(B-1)B^2}.
~~~

The same cylinder argument applies. A point outside the arc can now belong to at most three bad triples. One can therefore replace the guaranteed discrepancy gap by the larger of $\min(B^{-2},\delta/2)$ and $\min((B+1)^{-1},\delta/3)$.

In particular GF-106 supplies positive lower frequencies of $0^s1$ for ordinary $E(2^k)$ at every $1\le s\le k-1$. This gives strict upper discrepancy in each of those observation radices $2^s$, including radix 4 for $E(8)$. The frequency bound in GF-106 can be made explicit using its displayed dead-column margin and the occupied-window formula above for any admissible $k,s$. For example at $k=3,s=2$, use the same $a,B_0,S$ with $G=800$ and diagonal $3/800$. The occupied fraction is greater than $9132/10000$. The lower fraction of dead columns in zero runs of length at least two, before charging occupied windows, is at least $1-[1.339116+(2+0.436088)/2]/3$. Therefore $0^21$ has lower frequency greater than $3/40000$ after subtracting the void fraction and dividing by $G=800$. This gives

~~~math
D^+(E(8);4)\le 1-3/80000 .
~~~

The cross-radix implication uses the period-breaking word rather than binary discrepancy alone. For example, the binary expansion of $1/3$ is periodic of period two and its radix-4 orbit is a fixed point. [Long-run charge](../phase31/reviews/ordinary-e4.md#turning-coverage-into-binary-word-starts)

## Normal translates in every power of two

For every binary normal $y$ and every $k\ge3$, GF-103 supplies positive entropy in every stationary empirical binary digit law of $x=y\pm E(2^k)$. If $p_s$ is such a law's probability of unequal digits $s$ positions apart, its entropy rate is at most $H_2(p_s)$. Indeed the first $s$ bits and the succeeding comparisons with the bit $s$ places earlier determine the word. Apply the Shannon chain bound at finite length and use stationarity before taking the entropy rate.

The GF-103 bound for $k=3$ is $0.005763$ nats per digit and increases with $k$. Since $H_2(1/2000)<0.005763$, taking a subsequence realizing the lower distance-$s$ change frequency gives $\delta\ge1/2000$ for every fixed $s$. The power-radix result yields

~~~math
D^+(y\pm E(2^k);2^s)\le 1-\min(2^{-2s},1/4000)
\qquad (s\ge1,\ k\ge3).
~~~

The entropy transfer and the arithmetic bound involve the translated numbers, while the previous section's intrinsic word proof concerns ordinary Lambert values. [GF-103](../phase31/guarded-translations.md#3-actual-arithmetic-inputs)

## Exact midpoint terms in the signed series

Let $X=E_+(2^k)=E(2^k)-2E(2^{2k})$. In its divisor expansion, the coefficient at $n=2^a m$, with $m$ odd and squarefree, is $(1-a)2^{\omega(m)}$. For $a\in\{4,6\}$ one term contributes at shift $t=k2^a m-\omega(m)-3$ exactly $(1-a)/8$ modulo one. Thus at $a=4$ the term lands at $5/8$, the midpoint of the binary `10` cell, and at $a=6$ at $3/8$, the midpoint of the `01` cell.

For $k=3$, the lower density of distinct such shifts is greater than $1/7000$ for each of the two midpoints, even if one keeps only the good source integers from the ordinary sieve. To see this, apply the good-set tests in the ordinary estimate to the source parameter $m$. The full odd squarefree set has density $4/\pi^2$, from the product of its local divisibility densities. The discarded fraction is at most $1-a_0$ for $a_0=9907/10000$, so the retained odd squarefree fraction is greater than $39/100$. On this subset $V(m)=\omega(m)$. Use width one with slope $K=k2^a$ and offset $-3$ in the same pair comparison. The offset cancels in every pair distance. A source count through $M$ is compared to shifts through $KM$; the diagonal and all-pair upper bounds still use all good sources as a nonnegative majorant. Cauchy–Schwarz then gives the lower fraction

~~~math
\frac{(39/100)^2}{K+(216/215)\,27^2}>\frac1{7000}
~~~

Here $K$ is 48 or 192. This proves a count on the actual signed arithmetic. To certify a completed transition at one of these shifts, it would suffice to show that the remaining terms have circle norm strictly below $1/8$ there. Positive lower density of the completed signed transitions remains open. This isolates the required conditional arithmetic estimate on a positive-density collection of candidate sites. Mira Cult's ordinary $E(2)$ input uses a different midpoint family and a conditional isolation estimate. [E(2) source scope](literature.md) · [Earlier signed full-tail certificate](../phase31/lambert-reciprocal.md#f3-two-block-certificates-for-the-signed-lambert-value)

**Finite check.** Through 8,192 binary digits the exact script finds 69 sites from the valuation-four class and 18 from the valuation-six class under its source cutoff. Independent enclosures of the completed positive reciprocal series certify the intended pair at 54 and 15 of those sites respectively. These are sample counts. [Reproduction](../../scripts/phase32_certificates.py)
