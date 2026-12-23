# One sparse binary orbit at every approximation quality

**Paper proof.** There is a single computable irrational $x$ whose one count, change count and visits to $[106/257,151/257]$ all have order $G(N)=(\log N)^{3/2}/\log\log N$. Its extreme discrepancy satisfies $N(1-D_N(x;2))\asymp G(N)\log N$. For every integer $d\ge2$, $D\ge1$ and $v\ge1024d(1+\log_2D)$,

~~~math
\|D2^v x\|\le 2^{-v/d}\quad\Longrightarrow\quad
\log v\le 2^{40}d^2\log^2(2d).
~~~

For each fixed $D$, the logarithmic mass of the exceptions meeting the cutoff has order $d^2\log^2 d$ as $d\to\infty$. For the literal Phase 88 parameters the orbit excludes the specified tuple for all sufficiently large $d$, even with varying multipliers satisfying their individual cutoffs. An arbitrary prefix can be imposed with a prefix-dependent cutoff. Arbitrarily long approximately word-balanced prefixes also exist with the **same** numerical constants and onset.

Unsubscripted logs are natural. Digits start at position 1, with the terminating choice at dyadic endpoints. Write $T_b^n x=\{b^n x\}$. For $N$ starts a $k$-digit word can require $N+k-1$ digits. Within the first $N$ digits there are $\max(0,N-k+1)$ starts. Changes here count adjacent pairs entirely inside those digits. Visits and discrepancy use $0\le n<N$. Discrepancy is the supremum of the absolute difference between empirical mass and length over $[u,t)$, allowing $t=1$. The target interval is closed, and its endpoints are rational, so neither is hit by the irrational orbit.

## Construction and prefix statistics

The first $2^{16}$ digits are zero. In shell $(2^m,2^{m+1}]$, $m\ge16$, put

~~~math
r=\lfloor\log_2 m\rfloor,\qquad
h_m=2^{\max(0,\lfloor r/2\rfloor-\lceil\log_2 r\rceil)},\qquad q_m=2^m/h_m.
~~~

At $2^m+jq_m$ for $1\le j\le h_m$, the digit is one precisely when $\nu_2(j)$ is even. Here $\nu_2$ counts factors of two. All other digits are zero. The spacing is integral. At a jump in $r$ the floor and ceiling in the exponent each increase by zero or one. Thus $h_{m+1}/h_m\in\{1/2,1,2\}$ and $q_{m+1}/q_m\in\{1,2,4\}$. For every $m\ge16$,

~~~math
h_m\ge\frac{\sqrt m}{4r}\ge\frac{\log 2}{4}\frac{\sqrt m}{\log m},
\qquad h_m\le\max(1,\sqrt m/r).
~~~

Use $2^{\lfloor r/2\rfloor}\ge\sqrt m/2$ and $2^{\lceil\log_2r\rceil}\le2r$. Odd $j$ give at least $h_m/2$ ones. Each shell gives at most $h_m$ ones, including an unfinished shell. For $S=\lfloor\log_2N\rfloor$, complete shells $\lceil S/2\rceil$ through $S-1$ give $\gg S^{3/2}/\log S$ ones. Summing through $S$ gives the upper bound by using $h_m\ll\sqrt S/\log S$ on $[\sqrt S,S]$ and $O(S^{3/4})$ for the sum over earlier shells. This includes exact powers of two since the seam belongs to the preceding shell.

Successive ones are at least four positions apart. At a seam the first possible new one is one new spacing past it. Changes count twice the ones, less the one indicators at the two ends. If the first bit of a tail is one, its value lies in $[1/2,8/15]$ by the geometric sum with spacing four. If the first bit is zero, the tail is at most $4/15$. Visits to the specified interval therefore count the ones exactly. Infinitely many ones and unbounded gaps exclude eventual periodicity, proving irrationality. The frequency of one and change density tend to zero, and 11 never occurs.

For random access at $i>2^{16}$, compute $m=\lfloor\log_2(i-1)\rfloor$. Divisibility of $i-2^m$ by $q_m$ is a trailing-bit test. On the grid the parity of the trailing-zero count of $(i-2^m)/q_m$ gives the answer. Binary scans, shifts and arithmetic on smaller indices take $O(L)$ bit operations for an $L$-bit index. Computing positions separately emits $N$ bits in $O(N\log(N+1))$ bit operations. There is no digit oracle or encoded switch length.

## Exclusion from a single initial approximation

Take $2^m\le v<2^{m+1}$ with $m\ge16$. Exclusion holds when $h_m\ge192d$, so the proposed $2048d$ also suffices. The proof allows overwriting the first $M$ bits if $M-v\le v/(8d)$. In $(v,v+\lfloor v/(2d)\rfloor]$ discard positions at or below $M$ in that case. At least $v/(3d)$ positions remain since $v/d\ge1024$. There is at most one shell seam. A single-shell piece has length $L\ge v/(6d)$. Write it as $(a,a+L]$ relative to that shell. Its spacing satisfies $q\le4v/h_m$.

Let $B$ be the greatest power of two at most $L/(8q)$, which is at least one. Put $w=Bq$, so $L/16<w\le L/8$. Choose the least $j\equiv B\pmod{4B}$ with $jq>a+w$. Then

~~~math
a+w<jq\le a+5w,\qquad (j+B)q\le a+6w,\qquad a+7w\le a+L .
~~~

Both centers and all offsets $|t|<w$ lie inside the piece. Their lattice indices remain positive, including at a shell origin. The center valuations are $\log_2 B$ and $\log_2B+1$. For $0<|s|<B$, the valuations of $j+s$ and $j+B+s$ both equal $\nu_2(|s|)$, by factoring out the lower power of two. This includes negative $s$ and requires no neighbor for $B=1$. Off-lattice offsets give two zeros. The two words of radius $w-1$ differ exactly at their centers.

Put $\ell=\lceil\log_2D\rceil+2$. Let $t_1,t_2$ be the two absolute centers minus $\ell$. Since

~~~math
\ell\le3(1+\log_2D)\le3v/(1024d)<v/(96d)<w,
~~~

we have $v\le t_i\le v+\lfloor v/(2d)\rfloor$. Through bit $\ell+w-1$ the tails at the two shifts differ just at bit $\ell$. Their difference is $\pm2^{-\ell}$ with absolute error at most $2^{-(\ell+w-1)}$, including both extremes of the residual tails. Write $z=D2^{-\ell}\in(1/8,1/4]$. Since $w>v/(96d)>10$, after multiplication the absolute difference lies strictly between $1/16$ and $1/2$. The modular distance has the same lower bound. Yet one exceptional value at $v$ gives

~~~math
\|D2^{t_i}x\|\le 2^{t_i-v}\|D2^v x\|\le2^{-v/(2d)}.
~~~

The modular distance of their difference is at most $2\cdot2^{-v/(2d)}\le2^{-511}$, a contradiction. Both propagated shifts use the same $D$.

An exceptional shift in a constructed shell now satisfies $\sqrt m<768dr$. Even with the proposed weaker threshold the bound is $\sqrt m<8192dr$, hence $2^{r/2}<8192dr$. For $r\ge16$, $\log_2 r\le r/4$ gives $r<52+4\log_2d$, and $r\le56\log_2(2d)$ also holds for $r<16$. Therefore $\log v<(m+1)\log2\le2^{40}d^2\log^2(2d)$. Earlier shifts satisfy the log cap directly.

## Literal Phase 88 comparison and rescaling

Write $m_d$ for interpolation dimension. [Spread](../../phase88/Interpolation/Spread.md) retains the parameters in [Frequency (8)](../../phase87/Visits/Frequency.md#4-a-quantitative-exception-theorem-for-ln-2), and [Shared Fibre](../../phase88/Radices/SharedFibre.md) uses the same ones for its stated class.

~~~math
t_0=1/(100d),\quad m_d=\lceil100t_0^{-2}\log(1/t_0)\rceil,\quad
\sigma=1/(20(m_d+1)),\quad R=2m_d(m_d+2)/(\sigma\theta),
\quad R_d=10R,\quad U_d=R_d(1+w_0+v_0+K)t_0^{-10}.
~~~

Here $\theta\to1$, $w_0=(1-t_0+t_0^2)^{-m_d}$, $K/w_0=o(1)$ and $v_0/w_0=2K\theta^{m_d}=o(1)$. Thus $m_d\sim10^6d^2\log d$, $\log R_d\sim6\log d$, $\log U_d\sim10^4d\log d$ and $(m_d-1)\log R_d\sim6\cdot10^6d^2\log^2 d$.

The coarse $2^{40}$ cap alone gives no leading-constant comparison. From $\sqrt m<768dr$ and $m=O(d^2\log^2 d)$, use $\log m\le(2+o(1))\log d$ uniformly over exceptional shifts. This gives

~~~math
\limsup_{d\to\infty}\ \sup_{D,v\ {\rm exceptional}}
\frac{\log v}{d^2\log^2 d}
\le \frac{4\cdot768^2}{\log2}<3.41\cdot10^6 .
~~~

Each Phase 88 tuple index meets the sparse cutoff for large $d$, since the displayed parameters give $U_d\ge1024d/\log 2$ eventually and $(1+\log D)/\log 2\ge 1+\log_2 D$. This covers either convention for the multiplier cutoff. A tuple of length $m_d$ with ratios at least $R_d$ would have $\log v_{m_d}\ge(m_d-1)\log R_d$, strictly above the sparse cap eventually. At ratios at least $d$ chains have length at most $1+(4\cdot768^2/\log2+o(1))d^2\log d$. At ratios at least $R_d$ the leading upper constant is divided by six. The arithmetic tuple uses a common multiplier. The sparse exclusion allows varying multipliers with each index meeting its own cutoff, or a common lower bound using the maximum multiplier. This comparison is asymptotic and gives no numerical onset for the arithmetic theorem.

For fixed integer $a\ge0$, replace $h_m$ by $2^a h_m$ from any fixed starting shell large enough for every subsequent spacing to be integral and at least four. Use zeros before that shell. All spacing comparisons hold inside the new range. The leading upper constants for the log cap, log mass and chain lengths are multiplied by $4^{-a}$. Early shifts cannot affect these leading constants. The proposed $2048d$ threshold alone gives the leading log-cap upper constant $4\cdot8192^2/\log2$ before rescaling, so $a=4$ suffices for the Phase 88 comparison even at that threshold. One fixed $a$ works over the whole eventual range, and no such rescaling changes the log-mass order.

The sparse cutoff uses $1024d(1+\log_2D)$. For each multiplier the total exceptional clock is at most the log cap plus $O(1)$ by harmonic summation. This matches the order of the common-multiplier cover cost in [Packing](../../phase88/Interpolation/Packing.md) with the [Spread](../../phase88/Interpolation/Spread.md) improvement. [GF-626](../../../docs/results.md#gf-626) has a sharper fixed-quality comparison, filling arbitrarily close to $(m-1)\log R$ by varying the orbit with the parameters. The present all-quality lower bound shows order saturation for one orbit. The optimal leading fraction of that cover cost and saturation on narrower windows remain open here.

## Discrepancy in both directions

Put $K_+=\lceil\log_2 N\rceil$. At most $K_+$ starts per one through bit $N+K_+-1$ have a one among the next $K_+$ bits. The other shifts belong to $[0,2^{-K_+})$, so $N(1-D_N)\ll G(N)\log N$ using $N2^{-K_+}\le1$.

Put $K_-=\lfloor(\log_2N)/2\rfloor$ and choose the ones in shells $\lceil S/2\rceil\le m<S$ for $S=\lfloor\log_2N\rfloor$. Their mutual distances exceed $K_-$ for large $N$, including across seams. The $K_-$ starts $p-t$, $1\le t\le K_-$, preceding each selected one at $p\le N$ lie in $[0,N)$ and are disjoint. Their next one is at position $t$ since any previous one is more than $K_-$ places away. These tails belong to $[N^{-1/2},8/15]$. They give $\gg G(N)\log N$ starts, while the concentration argument gives $N-O(G(N)\log N)$ starts in $[0,1/N)$.

A circular half-open arc shorter than $1/(2\sqrt N)$ misses one of these two groups for large $N$. Their circular separation exceeds that length on both sides. The positive discrepancy of a shorter arc is bounded by one minus the smaller empirical mass. For any longer arc it is bounded by one minus $1/(2\sqrt N)$. The negative discrepancy of a linear interval equals the positive discrepancy of its circular complement. Taking suprema gives $N(1-D_N)\gg G(N)\log N$ and $D_N\to1$.

## Logarithmic saturation and powers of two

Fix $D$. Use all integer shells $cd^2\log^2 d\le m\le2cd^2\log^2 d$ with $c=1/128$. Eventually $r\ge\log d/\log2$, so $h_m\le d/8$. In each cell use starts

~~~math
v=2^m+jq_m+s,\qquad 0\le j<h_m,\qquad 0\le s<q_m/2 .
~~~

There are at least $q_m/2$ following zero bits and $v\ge1024d(1+\log_2D)$ for sufficiently large $d$. Since $q_m/2-v/d>2\cdot2^m/d>\log_2 D$, these are strict exceptions. Each shell has $2^{m-1}$ such starts and contributes at least $1/4$ to $\sum 1/v$. This proves the lower order. The log cap gives the upper order. For $\log R_d\asymp\log d$, take $2^m$ on every $\lceil\log_2R_d\rceil$-th shell in that range. This gives $\gg d^2\log d$ witnesses with ratios at least $R_d$. For the rescaling, choose $c=4^{-a}/128$ to get the same proof with a lower constant scaled by $4^{-a}$. Thus the Phase 88 separation hypotheses simultaneously at all qualities do not imply an $o(d^2\log^2 d)$ bound on the log mass for a common multiplier.

For $b=2^k$, $k\ge1$ fixed, set $v=kn$. The exact transferred hypothesis is $n\ge(1024d/k)(1+k\log_bD)$ and $\|Db^n x\|\le b^{-n/d}$. The conclusion is $\log n\le 2^{40}d^2\log^2(2d)-\log k$. Restricting the saturation cells to multiples of $k$ still gives $\gg_k2^m$ starts per shell and the same mass order for $\sum1/n$. For spaced witnesses use $v=k\lceil2^m/k\rceil$ on shells at step $\lceil\log_2 R_d\rceil+1$. The less-than-$k$ rounding loss is smaller than the available factor two for large $d$.

In base $2^k$ the digits group $k$ binary bits. All sufficiently late groups contain at most one one and nonzero groups are separated by zero groups. The nonzero digit and change counts have order $G(N)$ for fixed $k$. For discrepancy, apply the arc counts on the binary starts $0,k,\ldots,k(N-1)$, taking shells relative to $\lfloor\log_2(kN)\rfloor$. For concentration each one meets at most $K_+$ sampled windows. For escape each late predecessor window at $p\le kN$ contains at least $\lfloor K_-/k\rfloor$ sampled starts and the windows remain disjoint. This gives the same discrepancy order with constants depending on $k$. The binary visit count is for all binary starts, and the sampled orbit need not have that visit count. These arguments give no estimate in multiplicatively independent bases.

## Arbitrary prefixes and the same-onset question

For an arbitrary $M$-bit integer prefix $P$, overwriting exactly those bits leaves $T_2^v x$ unchanged for $v\ge M$. The earliest cutoff guaranteed by this identity is $\max(M,\lceil1024d(1+\log_2D)\rceil)$. The log cap is unchanged there. For the affine splice $y=(P+x)/2^M$ instead, $T_2^v y=T_2^{v-M}x$ for $v\ge M$. The source threshold is weaker than the requested threshold at $v$. The original proof transfers starting at $M+\lceil1024d(1+\log_2D)\rceil$, with $\log(v-M)$ in place of $\log v$. In particular $v\le M+\exp(2^{40}d^2\log^2(2d))$ for these exceptions. Intersecting with $v\ge2M$ gives the original form in $\log v$ with an additive $\log2$ on the cap. Under either operation a finite initial segment contributes at most $M$ to the count comparison, and at most $M$ to the difference in unnormalized counts of any test interval at the same cutoff $N\ge M$. For the splice this compares the first $N-M$ original shifts plus $M$ new shifts with the first $N$ original shifts. Taking suprema gives the same additive discrepancy comparison for $ND_N$. The asymptotic orders, irrationality and eventual sparsity survive.

**Existence with unaltered constants.** Fix a maximum word length $J$ and an absolute frequency tolerance $\delta>0$. For every sufficiently large $M$ there is an $M$-bit overwrite whose inside-string frequencies for all words of lengths at most $J$ differ from the uniform frequencies by less than $\delta$, and whose infinite continuation satisfies the displayed theorem with the original $1024$ and $2^{40}$.

To prove this, choose the $M$ bits uniformly and independently in a finite probability space. Whenever $v\ge M$ or $M-v\le v/(8d)$, the exclusion proof already works for every overwrite. In the remaining case an offending shift above the log cap would have $v\ge2^{28}$ and $d\le\sqrt v$. We bound a superset of bad events by imposing just these two inequalities, $M-v>v/(8d)$, and the original onset. Write $K=M-v$. At shift $v$ the tail is uniform over the grid $(j+\alpha)/2^K$ for $0\le j<2^K$, with fixed $\alpha=T_2^M x$. After multiplication by $D$ the circle grid has $2^K/\gcd(D,2^K)$ points of equal mass. A circular arc of length $2\epsilon$ has mass at most $2\epsilon+2\gcd(D,2^K)/2^K$, including endpoints. Here $\epsilon=2^{-v/d}$ and the onset gives $D\le2^{v/(1024d)}$. Summing over multipliers bounds the probability for one pair $(v,d)$ by

~~~math
2^{v/(1024d)}\left(2^{1-v/d}+2^{1+v/(1024d)-K}\right)
\le4\cdot2^{-v/(10d)} .
~~~

The sum over the remaining pairs is at most $\sum_{v\ge2^{28}}4v2^{-\sqrt v/10}<1/4$. Indeed group by $n=\lfloor\sqrt v\rfloor\ge2^{14}$. Each group contributes at most $96n^3 2^{-n/10}$, and $n^3\le 2^{n/20}$ at this lower endpoint and thereafter (the log slope of $n^3$ is $3/n$). The resulting geometric sum is less than $1/4$.

For a fixed $k$-word there are $T=M-k+1$ inside-string starts, with expectation $2^{-k}$ for each indicator and independence for starts at distance at least $k$. Bounding the remaining covariances by one gives variance at most $(2k-1)/T$ for the mean. Chebyshev and the finite union over all tested words bound the failure probability by $O_{J,\delta}(1/M)$. For large $M$ the sum of the two failure probabilities is less than one. This is a probability argument about choosing a finite string, with no random model for a particular constant. A witness can also be found by dovetailing strict comparisons on the finite set of grid conditions used in the union bound. The integer onset test is $D^{1024d}\le2^{v-1024d}$ once $v\ge1024d$. Certified binary intervals for the fixed tail and bounds for $2^{-v/d}$ eventually certify each strict inequality on a good prefix. For prescribed computable rational tolerance the finite word tests are rational.

**Failure for all prescribed prefixes.** Fix any numerical cap constant $C>0$, the original onset, a finite maximum word length and any positive tolerance. Choose an integer $d$ large relative to the reciprocal tolerance, and an arbitrarily large integer $v$ with $v\ge1024d$ and $\log v>C d^2\log^2(2d)$. Take a $v$-digit prefix of a repeated binary de Bruijn cycle of the maximum word length. Such a cycle follows an Euler circuit of the graph on words one shorter, with two incoming and two outgoing edges per vertex and a path between any two vertices by appending the target's digits. Each short word has exactly its uniform cyclic frequency. Inside-string errors tend to zero at fixed order as $v\to\infty$. Append $\lceil v/d\rceil+1$ zeros. For each fixed word length $k$ this adds at most $\lceil v/d\rceil+1$ starts, including all starts crossing the seam, so the change in its frequency is at most $(\lceil v/d\rceil+1)/(v-k+1)$. The enlarged prefix still passes the prescribed tests for large $d,v$. Every continuation nevertheless has $\|2^v y\|\le2^{-\lceil v/d\rceil-1}<2^{-v/d}$. Therefore universal same-onset splicing fails even if each prescribed prefix passes any specified finite family of word tests to fixed tolerance.

## Controls and limits of the implication

**Parity removed.** Put ones at every lattice point instead. The local paired words agree at their centers as well as their neighbors. In fact the resulting orbit violates the uniform-in-$D$ log cap at fixed $d=2$. For $v=2^m$ its first $hq=v$ following bits equal those of the periodic binary tail $1/(2^q-1)$ with one at each multiple of $q=q_m$. Take $D=2^q-1$. Their difference is at most $2^{-v}$, so the modular distance after multiplication is less than $2^{q-v}\le2^{-v/2}$ once $h\ge2$. The onset holds for all sufficiently large $m$, since $v/(q+1)\to\infty$. These exceptions use changing multipliers. The all-lattice control still has the same orders of counts and discrepancy gap.

**Comparison controls.** The Kempner expansion with ones at powers of two has an infinite family of exceptions already at $D=1,d=2$, by the gap of length $v$ after each one at $v=2^m$. It has only $\asymp\log N$ ones. The forced-prefix examples above share the operation of finite prefix replacement with [dispatch A](../../../docs/phase89-dispatch.md#a--mechanisms-of-a-late-statistical-transition). The sparse rule itself instead applies a valuation rule on every shell, with no externally selected switch parameter. [GF-530](../../../docs/results.md#gf-530) supplies different witnesses with ordinary exponent two, transcendence and all-base lower discrepancy-gap growth, plus upper collapse for specified dependent bases. The sparse construction gives explicit binary all-quality exclusion and a two-sided count and gap order. In particular its power-of-two discrepancy gaps divided by $(\log N)^2$ diverge. Its proof gives no ordinary irrationality exponent, transcendence or all-base denominator bound.

**Precise obstruction.** The all-quality exception/cutoff implication, the literal eventual Phase 88 binary separation parameters, log-mass order, growth of fixed-target visits and the associated sparse order of discrepancy gap coexist with simple nonnormality, an absent word, zero change density and $D_N\to1$. Even a finite certified balanced prefix can coexist with these conclusions at the same sparse constants and onset. This obstructs deducing a fixed permanent margin from these numerical hypotheses alone. It does not obstruct imposing the actual logarithm equation, genuine initialized numerators across tuples, or a coupled determinant with heterogeneous qualities or multipliers. Separate excluded tuples do not give joint estimates on signs, centers, divisibility or determinant errors for a mixed tuple. The construction supplies no synchronized independent-base bound. The smallest missing step for a positive persistence conclusion is a restriction using such additional arithmetic or generating-state data that excludes these sparse continuations and quantifies its effect at all later cutoffs.

[The exact checker](checker.py), [LF output](expected.txt) and [replay details](Replay.md) are finite evidence for the boundary arithmetic and controls. The limiting claims above are paper proofs.
