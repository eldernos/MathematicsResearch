# Digit-frequency persistence at every cutoff

**Paper proof.** A recurrence with effective contraction at every integer scale controls all later prefixes. For the base-*b* Champernowne expansion, a count of consecutive integers gives such a recurrence for extreme interval discrepancy, with contraction factor 1/2 and explicit error tending to zero. A certified initial state also enters the bound at every future cutoff. The [arithmetic proof and certificate interface](Champernowne.md) give the exact binary instance. The [checker](check.py) and [frozen output](expected.txt) supply finite evidence for that instance and the controls.

## C1. What a finite prefix alone guarantees

Let $b\ge2$ and use the fractional base-$b$ expansion with a terminating zero tail at $b$-adic rationals. Digit positions start at zero. For a nonempty word $w$ of length $k$, write $I_w=[v/b^k,(v+1)/b^k)$, with $v$ the integer encoded by $w$. A start at $n$ is counted exactly when $T_b^n x=\{b^n x\}\in I_w$. Use $C_w(s,L)$ for the number of starts in $[s,s+L)$ and $P_w(s,L)=C_w(s,L)/L$ for $L>0$. Write $P_w(N)=P_w(0,N)$. A certificate for $N$ starts needs $N+k-1$ digits. In a string of $H$ digits the entirely contained count is $C_w(0,\max(0,H-k+1))$, with an empty count equal to zero. Counts divided by $H$ and by $H-k+1$ differ by at most $(k-1)/H$ when $H\ge k$.

For $N,M>0$, disjointness of start ranges gives

```math
P_w(N+M)-P_w(N)=\frac{M}{N+M}\big(P_w(N,M)-P_w(N)\big).
```

Given $N+k-1$ digits, put $A=C_w(0,N)$ and let $s$ be the suffix of length $k-1$ of those digits. For $k=1$ the suffix is empty. Each additional digit is an edge in the graph on $(k-1)$-digit suffixes. An edge appends one digit, drops the oldest digit if needed and scores 1 exactly if the completed $k$-word is $w$. The first appended digit completes the start at $N$. This accounts for starts across the observed boundary. Given only $H$ digits with $H\ge k-1$, start the graph with the $\max(0,H-k+1)$ already determined starts. When $H<k-1$, first enumerate completions to $k-1$ digits, at which point no start has been scored. Any further supplied digits force the corresponding edges before optimizing over free edges.

For an exact graph computation, set both values at horizon zero to zero. The minimum at state $s$ and horizon $j+1$ is the minimum over outgoing edges of the edge score plus the minimum at the successor and horizon $j$. Use maximum throughout for the upper value. This induction also gives a witness path. For a finite list of words, take suffixes of length one less than the largest word length and score each edge with a vector. Align the first starts for each word by charging the corresponding forced starts separately, or count words by their ending positions throughout. Vector reachable sets give joint counts, and a fixed linear score yields the exact extrema of that linear combination. Coordinate extrema can occur on different paths.

For a single word let $j_0=k-\ell$, where $\ell$ is the longest prefix of $w$ that is a suffix of $s$. Let $p=k-d$, where $d$ is the length of the longest proper border of $w$, with the empty border allowed. The sharp lower frequency is $A/(N+M)$. The sharp upper frequency is $(A+u)/(N+M)$ with

```math
u=\begin{cases}0&M<j_0,\\1+\lfloor(M-j_0)/p\rfloor&M\ge j_0.\end{cases}
```

The lower witness always appends a digit different from the last digit of $w$. A first hit within fewer than $k$ edges requires the corresponding prefix of $w$ to be a suffix of $s$. Appending the remaining letters after the longest such prefix realizes the first hit in $j_0$ edges. A gap of $h<k$ between consecutive hits requires a border of length $k-h$. After a hit, appending the last $p$ digits of $w$ gives another hit exactly $p$ edges later. This proves the upper formula, and stopping the upper construction after any prescribed number of hits and then avoiding the last digit realizes every intermediate count. A finite witness can be followed by zeros, so the terminating convention preserves attainment.

| Binary word | Minimum hit spacing | First hit from the displayed states |
| --- | ---: | --- |
| `00` | 1 | 1 from `0`, 2 from `1` |
| `01` | 2 | 1 from `0`, 2 from `1` |
| `0101` | 2 | 1 from `010`, 3 from `110`, 4 from `111` |
| `00101` | 5 | 1 from `0010`, 5 from `1111` |

For a half-open interval $I\subseteq[0,1)$ let $H_{s,L}(I)=\sum_{s\le n<s+L}(1_I(T_b^n x)-|I|)$. Extreme discrepancy is $D_L(s)=\sup_I |H_{s,L}(I)|/L$ and $D_N=D_N(0)$. Star discrepancy restricts to $I=[0,t)$, so $D_N^*\le D_N\le2D_N^*$ by taking differences of two star counts. Adding signed centered sums bounds each sign on each interval. The triangle and reverse triangle inequalities for the supremum norm give

```math
|(N+M)D_{N+M}-N D_N|\le M D_M(N)\le M.
```

In particular $1-D_{N+M}\ge N(1-D_N)/(N+M)$. This is retention of earlier mass. The additive bound for fixed-word deviation uses the same count identity with target $b^{-k}$. Binary change density is the average of $1_{[1/4,3/4)}(T_2^n x)$, equivalently the sum of the two word frequencies for `01` and `10`. Its numerator is nondecreasing. These three statistics and normalized Fourier magnitudes measure different properties.

## C2. Three propagation criteria

Let $E_n\in[0,1]$. For empirical averages of a $[0,1]$-valued observable, adding one point changes the average by at most $1/(n+1)$. Subtracting a target and taking absolute values preserves this bound. Taking a supremum of such absolute values also preserves it, so it holds for $D_n$ and for a maximum of finitely many absolute word errors. Fourier averages $n^{-1}\sum_{j<n} e(h T_b^j x)$, with $e(t)=\exp(2\pi i t)$, have a $2/(n+1)$ complex norm bound. Use $L/(n+1)$ for the appropriate Lipschitz constant below.

**Summable deterioration on a geometric chain.** Suppose $E_{2n}\le E_n+\eta(n)$ on the chain $n=2^jN_0$, with $\eta\ge0$. Induction gives $E_{2^jN_0}\le E_{N_0}+\sum_{i<j}\eta(2^iN_0)$. For $C\ge0$, $N_0>1$, $\eta(n)\le C/(\ln n)^2$ and $a=\ln(2^JN_0)$, the tail from $i=J$ is at most

```math
C\left(\frac{1}{a^2}+\frac{1}{a\ln 2}\right).
```

Bound the first term directly and the remainder by the integral of $(a+t\ln 2)^{-2}$ from zero to infinity. With $\log_2$ instead of $\ln$, the corresponding formula is $C((\log_2(2^JN_0))^{-2}+(\log_2(2^JN_0))^{-1})$. A certified upper bound for $E_{N_0}$ plus the tail at $J=0$ less than 1 certifies a permanent gap on the chain. Also $E_{2^jN_0}+\sum_{i\ge j}\eta(2^iN_0)$ is nonincreasing and bounded below. Its limit is the limit of $E_{2^jN_0}$. With $S$ the full error sum, total upward variation is at most $S$ and total downward variation is at most $E_{N_0}+S$. The resulting limit can be positive.

**Every integer scale.** Suppose the recurrence holds at every integer $n\ge N_0$. For $M\ge N_0$, repeatedly floor-halve until the seed $n_0\in[N_0,2N_0)$, then index the reversed chain by $n_0,\ldots,n_j=M$. Thus $n_{i+1}=2n_i$ or $2n_i+1$, and $n_i\ge2^iN_0$. At an odd step add at most $L/(2n_i+1)$. For a nonincreasing majorant $\bar\eta$ or a certified uniform chain sum $S$, this yields

```math
E_M\le A+\sum_{i=0}^{j-1}\left(\bar\eta(2^iN_0)+\frac{L}{2^{i+1}N_0}\right)
\le A+S+L/N_0,
```

where $A$ is an upper bound for every seed in $[N_0,2N_0)$. The closed tail above applies verbatim to the majorant. A certified $A+S+L/N_0<1$ gives the all-prefix gap. An exact finite seed band or a proved bound on that band suffices. For empirical word error or discrepancy with $E_{N_0}\le e_0$, convexity gives the seed-band bound $1-N_0(1-e_0)/(2N_0-1)$. Other Lipschitz observables can use $A\le e_0+L\sum_{i=N_0+1}^{2N_0-1}1/i$.

With only one dyadic chain, the earlier good mass still proves something at intermediate lengths. If $D_n\le1-\gamma$ at each dyadic endpoint $n$, then $D_M\le1-\gamma/2$ for $n\le M<2n$. If binary change density is at least $\tau$ at each endpoint, then it is at least $\tau/2$ there by monotonicity of the count. Conversely endpoint balance alone does not give convergence, even for a digit. Start with `01`, and on every block $[n,2n)$ for $n=2,4,8,\ldots$ append $n/2$ zeros followed by $n/2$ ones. At $n$ and $2n$ the one-frequency is $1/2$, and at $3n/2$ it is $1/3$. This observable has the one-step Lipschitz bound throughout.

**Contraction.** Suppose $E_{2n}\le\rho E_n+\eta(n)$ for every integer $n\ge N_0$, with $0\le\rho<1$, $\eta\ge0$ and $\eta(n)\to0$. On the reversed chain set $g(n)=\eta(n)+L/(2n+1)$. Then

```math
E_M\le\rho^j E_{n_0}+\sum_{i<j}\rho^{j-1-i}g(n_i).
```

For accuracy $\varepsilon>0$, choose $K\ge1$ with $\rho^K\le\varepsilon/2$ and $H\ge N_0$ with $g(n)\le(1-\rho)\varepsilon/2$ for $n\ge H$. Every $M\ge 2^K H$ satisfies $E_M\le\varepsilon$, using just its last $K$ floor-halving steps and $E_{\lfloor M/2^K\rfloor}\le1$. The modulus is computable with effective input. The same argument applies to the norm of a signed centered frequency or a complex Fourier coefficient if $z_{2n}=a_n z_n+r_n$ with $|a_n|\le\rho$ and $|r_n|\le\eta(n)$. A bound on one signed side alone gives only that side. The recurrence at dyadic endpoints alone gives convergence there, subject to the intermediate-prefix control above.

The exact variable-factor bound replaces powers by products of the appropriate $\rho(n_i)$. For example, it suffices that for every $\varepsilon>0$ there are effective $H\ge N_0$ and $K$ such that $g(n)\le(1-\rho(n))\varepsilon/2$ for all $n\ge H$ and the product on every $K$ consecutive reverse-chain edges above $H$ is at most $\varepsilon/2$. The weighted sum of $1-\rho(n_i)$ telescopes to one minus the product. One sufficient product test is $\sum_i(1-\rho(n_i))\ge\ln(2/\varepsilon)$. On a fixed infinite forward chain, divergent total $1-\rho$ and eventual $\eta\le\delta(1-\rho)$ for each $\delta>0$ suffice for convergence on that chain. If total $1-\rho$ is finite and each factor is positive, the zero-forcing equality can retain a positive limit. If $\eta(n)=c(1-\rho(n))$, the constant $E_n=c>0$ survives even with complete product decay. A finite bounded set of exceptional integers can be passed by increasing $H$ beyond its maximum. On a chain, infinitely late unrestricted exceptions can reset the scalar recurrence to 1 after arbitrarily many good steps. A bound on their fraction alone does not imply convergence. Summability of $\eta$ along doubling is unnecessary under fixed contraction. For example $\eta(n)=1/\log_2 n$ for $n\ge2$ still gives the modulus above. The additive criterion may fail even with vanishing nonsummable error, as the next section shows.

Uniform decay for each fixed word yields normality in the chosen base. To see the quantitative distinction, let $G_k$ be the maximum absolute centered mass over all contiguous unions of $k$-cylinders at a given cutoff, computed from their counts. Inner and outer grid intervals give $D_N\le G_k+2b^{-k}$. Thus all words at each fixed length suffice for $D_N\to0$ by first choosing a grid and then its finite convergence onset. Convergence of every nonzero integer Fourier mode also suffices by the Weyl criterion. One word or one mode gives only its own conclusion. A fixed gap below one certifies noncollapse in the given statistic.

## C3. Falsification and controls

An arithmetic proof must bound the increment, contraction residual or local centered count before using any asserted future frequency. An observation above a proposed seed bound rejects that bound. For summable deterioration, one excessive increment or one finite subtotal exceeding the advertised tail budget rejects the proposed estimate. For all-length transfer, a single integer outside the declared seed band and the recurrence's coverage exposes a missing hypothesis. For contraction, one residual above its allowed error or one allowed chain product above the uniform product budget suffices. A result about extreme discrepancy needs a bound for both signs on all intervals or a transfer with a proved grid error. A measured rate on finitely many scales cannot establish its asserted tail.

- **Slow drift.** For dyadic exponents $j\ge4$, choose $q_j$ piecewise linearly in $j$ on $[2^h,2^{h+1}]$, $h\ge2$, alternating between $1/4$ and $3/4$, starting at $1/4$. Put four ones in the first 16 digits. At $n=2^j$ use a block with density $p_j=2q_{j+1}-q_j$, inserting a one when $\lfloor tp_j\rfloor-\lfloor(t-1)p_j\rfloor=1$ for $1\le t\le n$. The slopes have absolute value at most $1/8$, so $p_j\in[0,1]$. Its denominator divides $2^j$, so $P_1(2^j)=q_j$ exactly. For $2^j\le N<2^{j+1}$ one has $|P_1(N)-q_j|\le |q_{j+1}-q_j|+1/N$. The drift between $N$ and $2N$ is at most $5/j$ since $|q_{j+1}-q_j|\le1/j$. In particular the centered absolute error obeys additive deterioration with the vanishing but nonsummable majorant $5/\lfloor\log_2 N\rfloor$. It has subsequential values 0 and $1/4$, and the signed frequency has distinct subsequential limits.
- **Tiny constant bias.** Repeating any word of even length $2m$ containing $m+1$ ones gives limiting one-frequency $1/2+1/(2m)$. For a period of length $2m$, the signed frequency differs from its biased target by at most $2m/N$, so it satisfies additive deterioration with error at most $3m/N$ on every doubling. Summability alone cannot force the uniform target. For the absolute bias with target $1/2$, the same bound follows by the absolute value inequality.
- **Correct digits and a missing word.** The repeating expansion `01` has both digit frequencies $1/2$ and no `00` or `11`. It has change density 1. Single-digit contraction and positive change density do not control normality. In the opposite direction, the binary Champernowne control has discrepancy contraction, so it handles all intervals and all fixed words at once.
- **Wrong continuation with the exact observed state.** After the observed binary Champernowne digits, append zeros forever. For any $\delta>0$, sufficiently late orbit points lie in $[0,\delta)$, so $D_N\to1$, and change density tends to zero. The exact same finite histogram passes the initial test. It is the consecutive-integer successor rule that fails. A verifier has to authenticate the source rule or state its infinite transfer condition separately.

The earlier [CC-38 incomplete-run theorem](../../phase15/projection-and-returns.md#theorem-42-induced-return-equivalences-and-dyadic-cutoff-transfer) identifies a specific lost quantity at dyadic cutoffs, the unfinished run. The endpoint gap above follows directly from retaining earlier data and needs neither a return model nor a bound on the next run. [CC-04](../../../docs/results.md#cc-04) and [GF-322](../../../docs/results.md#gf-322) relate a binary upper discrepancy gap to positive lower transition density. The propagation arguments here supply ways to obtain a gap from quantitative input and distinguish it from convergence. The [Phase 88 arithmetic transfer](../../phase88/Discrepancy/README.md) obtains lower bounds on $N(1-D_N)$ from a packing budget. A lower bound on this unnormalized deficit alone can coexist with $D_N\to1$. The contraction proved here uses a different arithmetic input for a different expansion. No such bound is supplied here for an unchanged classical constant. These arguments give paper proofs and finite certificates. Cross-model review is not independent human peer review.
