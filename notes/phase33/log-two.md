# Long neutral windows and arithmetic phase differences for ln 2

At the prescribed Taylor state of $x=\ln 2$, two low bits of the rational integer prefix give a fixed-length collision test equivalent to strict binary discrepancy $D^+(x;2)<1$. Its finite collision probability $Q_4(N)$ satisfies $\liminf N(1-Q_4(N))/\log_2 N\ge2/\log_2(3.377684)>1.138929$. A positive constant gap remains open.

The proportion of starts $n<N$ whose next $n$ innovations are all neutral has limit superior at most $0.579423$. More generally, for each $\lambda>0$, windows of length $\lceil\lambda n\rceil$ have all-neutral upper density at most $(1-\lambda/2.377684)_+$. This estimate concerns growing windows.

A different bit, read from two rational Taylor states separated by $\lfloor\log_2 n\rfloor$ steps, has an exact upper adjacent-word collision probability of $5/16$. The same value occurs on the completely neutral real solution of the Taylor recurrence. This gives an explicit obstruction to substituting a Fourier estimate for this phase difference into the GF-112 innovation test.

**Evidence.** The proofs have grade **Paper proof**. The numerical lower bounds use GF-72, whose inputs include the prime number theorem. The phase difference law uses the classical van der Corput derivative test. Finite checks have the separate label **Finite certificate**. The fixed positive adjacent innovation collision deficit and $D^+(\ln 2;2)<1$ remain **Open**. [GF-72, Theorem D3.1](../phase28/classical-expansion-exploitation.md) · [GF-112 collision test](../phase32/coupled-information.md#sharp-two-letter-collision-certificate)

## The prescribed state

Write $B=2^k\le n<2B$, $m=n-k+2$, $S_m=\sum_{j=1}^m2^{-j}/j$, $P_n+\theta_n=2^nS_m$ with $P_n$ integral and $0\le\theta_n<1$, and $R_n=2^n(x-S_m)$. Put $y_n=\{2^nx\}$ and let $\|z\|$ denote distance to the nearest integer. At shift $8$, $P_8=177$ and $\theta_8=23/105$. With $\beta_n=B/[4(m+1)]$ inside the block and $\beta_{2B-1}=0$, the exact recurrence is

$$
a_n=\lfloor 2\theta_n+\beta_n\rfloor,\qquad
\theta_{n+1}=2\theta_n+\beta_n-a_n,\qquad
R_{n+1}=2R_n-\beta_n .
$$

The neutral symbol is $a_n=1$. We use $1/8<R_n<4/15$ and $y_n=\{\theta_n+R_n\}$. [GF-88 calibration](../phase30/log-two-innovations.md) · [GF-98–99 window arithmetic](../phase31/log-two-arithmetic.md)

## Collision of two low prefix bits

Set $r_n=P_n\bmod4$. Let $w_j$ be its frequency at $8\le n<N$, $T=N-8$, $U=T(1-w_3)$, and $M=\#\{8\le n<N:a_n\ne1\}$. Write $Q_4(N)=\sum_{j=0}^3w_j^2$ for the probability that two independent uniform starts have the same residue.

This is a paired-offset test. For $n>8$ outside a hold, the upper bit of $r_n$ is the parity of $\lfloor 2^{n-1}S_{m_3(n-1)}\rfloor$, where $m_3(i)=i-\lfloor\log_2 i\rfloor+3$. Indeed $m_3(n-1)=m(n)$, so multiplying the earlier scaled sum by two preserves exactly this bit. When the step $n-1\to n$ holds its stage, use $P_{n-1}\bmod2$ for the upper bit. In every case the lower bit is $P_n\bmod2$. This convention keeps the finite logarithmic estimate valid across all holds.

Let $\chi_N$ count true adjacent digit changes among the first $N$ binary digits. Then

$$
\chi_N-O(1)\le U,\qquad M-O(1)\le U\le 2M+O(1).
$$

Indeed $\lfloor 2^nx\rfloor-P_n\in\{0,1\}$. A digit change ending at $n$ means the true prefix ends in $01$ or $10$. Subtracting the carry leaves residue $0,1$ or $2$. Each nonneutral $a_n$ makes $P_{n+1}$ even. Conversely two successive neutral steps make $P_{n+2}=4P_n+3$.

The other three residues each have frequency bounded away from one. Two successive copies of a residue $j$ require $a_n\equiv-j\pmod4$. This is impossible for $j=1$. For $j=2$ it requires $a_n=2$, which gives $\theta_{n+1}<\beta_n\le4/15$ and therefore $a_{n+1}=0$. For $j=0$ it requires $a_n=0$. Five consecutive zero symbols are impossible: there is at most one hold in such an interval, every other $\beta$ exceeds $1/8$, and even deleting the largest weight from the five-step forcing leaves $2^4-1=15$ units of weight. Five zeros would give $\theta_{n+5}>15/8$. Thus the largest run lengths for residues $0,1,2$ are bounded by $5,1,2$, respectively. Each of their frequencies is at most $5/6+O(1/T)$.

Writing $p=\liminf M/T$, the finite estimates and $Q_4\le\max_j w_j$ give

$$
\min(1/6,p)\ \le\ 1-\limsup_N Q_4(N)\ \le\ 4p.
$$

For the right inequality use $Q_4\ge w_3^2$ and $U\le2M+O(1)$. By GF-88, $p>0$ is equivalent to $D^+(x;2)<1$. This proves necessity and sufficiency for the two low prefix bits. The adjacent parity words in GF-112 use one offset at successive shifts and define a different collision experiment.

A single signed mean isolates the same atom. Put $C_N=T^{-1}\sum_{8\le n<N}i^{P_n}$. Then $1+\Im C_N=1-w_3+w_1\in[U/T,2U/T]$. Hence $\liminf_N(1+\Im C_N)>0$ is another equivalent arithmetic criterion. The fixed character still depends on the prescribed path, unlike the logarithmic-lag character below.

Finally GF-72 gives $\liminf \chi_N/\log_2 N\ge1/\log_2(3.377684)$, by counting runs with the endpoint ratio proved below. Along any subsequence where $N(1-Q_4(N))/\log_2 N$ stays bounded, one has $Q_4(N)\to1$, forcing $w_3\to1$ by the preceding bounds on the three other atoms. With $u=U/T$, the remaining squared masses sum to at most $u^2$, so $1-Q_4(N)\ge2u(1-u)$. Substitution gives the coefficient $2/\log_2(3.377684)>1.138929$. This transfers the known transition scale to a fixed arithmetic collision observable on the actual initial state. [GF-72 bare transition coefficient](../phase28/classical-expansion-exploitation.md) · [GF-88 discrepancy transfer](../phase30/log-two-innovations.md#3-nonneutral-events-and-discrepancy)

## A sharp bound from the lengths of constant digit runs

Let $K=3.377684$. For $L(n)=\lceil\lambda n\rceil$, each of the following sets of starts has upper ordinary density at most $(1-\lambda/(K-1))_+$:

1. $\|\theta_n-(1-R_n)\|\le 2^{-\lambda n}$.
2. $a_n=\cdots=a_{n+L(n)-1}=1$.

Both sets are finite when $\lambda>K-1$. The second condition can be checked with integers alone by $P_{n+L(n)}-2^{L(n)}P_n=2^{L(n)}-1$. Iterating the recurrence shows this equality is necessary. Conversely, parity forces the last ternary symbol to be $1$, and division by two repeats the argument.

**Proof.** The distance in the first set is $\|2^nx\|$. In the second set the neutral recurrence gives

$$
\theta_n+R_n-1=2^{-L(n)}(\theta_{n+L(n)}+R_{n+L(n)}-1).
$$

The absolute value on the right is less than $2^{-L(n)}$. It suffices to bound the first set.

Partition the shift indices into maximal intervals $[s,t)$ on which the leading bit of $y_n$ stays constant. For $n\in[s,t)$ the first $J=t-n$ bits following shift $n$ are equal and the next one differs. Irrationality gives

$$
2^{-J-1}<\|2^nx\|<2^{-J}.
$$

For every $K'>K$, GF-72 gives $\|2^sx\|\ge 2^{-(K'-1)s}$ at all sufficiently large starts. Hence $t\le K's$. If $\lambda>K-1$, choose $K'<1+\lambda$ to obtain eventual emptiness directly.

Take $0<r<r'<\min(\lambda,K'-1)$. A visit to the first set implies $J+1>\lambda n$ and hence $J>r'n$ for large $n$. In a completed late run, every index from $\max(s,\lceil t/(1+r')\rceil)$ to $t-1$ misses the set. Since $\lceil t/(1+r')\rceil\le t/(1+r)$ eventually, at least

$$
\min\left(t-s,\frac{rt}{1+r}\right)
\ \ge\ g(t-s),\qquad
g=\frac{rK'}{(1+r)(K'-1)}
$$

indices miss. Here $g<1$ and $t/(t-s)\ge K'/(K'-1)$. At a cutoff $s\le N\le t$ the completed runs contribute at least $gs-O(1)$ misses. The current run contributes at least $(N-K's/(1+r))_+$ since $K'/(1+r)>1$. The sum of these bounds is at least $rN/(K'-1)-O(1)$, by splitting at $N=K's/(1+r)$. Let $r$ increase to $\min(\lambda,K'-1)$ and $K'$ decrease to $K$. This proves the claim including equality at $\lambda=K-1$.

For sharpness of the density function given the run cap alone, take an irrational binary expansion with alternating digit runs starting at $s_j=\lfloor K^j\rfloor$, discarding finitely many initial repetitions. For $0<\lambda<K-1$ the visits in $[s_j,s_{j+1})$ end within $O(1)$ of $s_{j+1}/(1+\lambda)$ by the two bounds on $\|2^nx\|$. At this cutoff the preceding runs have missed $\frac{\lambda}{1+\lambda}\sum_{i\le j}s_i+O(j)$ starts, up to a bounded initial contribution. Dividing by the cutoff gives $\lambda/(K-1)+o(1)$. The corresponding forced Taylor path, started at $\theta_8'=\{2^8x'-R_8\}$ for this example $x'$, has the same asymptotic neutral-window profile: $\|2^nx'\|<2^{-L}/8$ suffices for $L$ neutral steps, by doubling and the residual margin. This example concerns sharpness under a run cap. The bound for the actual Taylor state uses GF-72.

At $\lambda=1$ the lower density of windows containing a nonneutral symbol is at least $1/2.377684>0.420577$. A single late symbol can serve a number of these windows proportional to its position. The geometric-run example exhibits this overlap and has only $O(\log N)$ digit changes.

## The phase difference at logarithmic lags

Let $d=\lfloor c\log_2 B\rfloor$ on a dyadic block for fixed $c>0$, and form the circle variable

$$
Z_{n,c}=\{\theta_{n+d}-2^d\theta_n\}.
$$

For any finite list of **distinct** positive slopes $c_1,\ldots,c_l$, the vectors $(n/B,Z_{n,c_1},\ldots,Z_{n,c_l})$ on $B\le n<2B$ converge in distribution to the product of Lebesgue probability on $[1,2]$ and Haar probability on the $l$-torus. In particular each scalar phase difference is uniformly distributed on ordinary prefixes.

**Proof.** Discard the last $O(\log B)$ starts, which may cross a hold. Iteration gives $Z_{n,c}=\{F_d(n)\}$ with

$$
F_d(t)=\frac{B}{4}\sum_{j=0}^{d-1}\frac{2^{d-1-j}}{t-k+3+j}.
$$

For each fixed derivative order $i\ge0$, every term in $(-1)^i F_d^{(i)}$ has the same sign and all denominators are comparable to $B$. Thus $(-1)^i F_d^{(i)}(t)\asymp_i 2^d B^{-i}$ on the block once $d\ge1$. In a nonconstant integer linear combination of the phases, the largest slope $c$ with nonzero coefficient dominates each fixed derivative, uniformly. For $0<c<2$ the second derivative test bounds the character sum on any subinterval by

$$
O\left(B^{c/2}+B^{1-c/2}\right)=o(B).
$$

The implied constants can depend on the character and slopes. For $c\ge2$ take $r=\lfloor c\rfloor-1$. After $r$ differences with fixed positive integer lags, the second derivative is an $r$-fold integral of the original $(r+2)$nd derivative over a box with those side lengths. It has fixed sign and magnitude comparable to $B^{c-r-2}$, with $1\le c-r<2$. The same second derivative bound is $o(B)$ for every fixed list of lags. Applying van der Corput's differencing inequality $r$ times gives $o(B)$ for the undifferenced sum: at each application take the block limit with the averaging cutoff $H$ fixed and then let $H$ grow. Fixed-lag endpoint losses are bounded. The argument works on every fixed proportional subinterval. The Weyl criterion on each subinterval proves the asserted joint limit. Partial blocks in ordinary prefixes follow by approximation of the endpoint with a finite mesh, and completed block errors sum geometrically to $o(N)$. [Graham and Kolesnik, Theorem 2.2](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf) · [Robert, Sections 3.1 and 3.3](https://perso.univ-st-etienne.fr/rool6510/robert-2015-indag.pdf)

### An exact adjacent-bit law at the critical slope

Put $Z_n=Z_{n,1}$ and $b_n=\lfloor 2Z_n\rfloor$. For $N=vB$, $1\le v\le2$, define

$$
\tau(v)=\frac{3}{4v}-\frac{1}{2v^2}.
$$

Up to an error tending uniformly to zero as $B\to\infty$, the four adjacent word frequencies in the order $00,01,10,11$ on $8\le n<N$ are

$$
\left(\frac{1-\tau(v)}2,\frac{\tau(v)}2,\frac{\tau(v)}2,\frac{1-\tau(v)}2\right).
$$

Indeed $2^d=B$ here, and at $u=n/B$ subtraction of successive reciprocal summands gives, off the final $O(k)$ starts,

$$
F_k(n+1)-F_k(n)
=-\frac B4\sum_{j<k}\frac{2^{k-1-j}}{(n-k+3+j)(n-k+4+j)}
=-\frac{1}{4u^2}+O(k/B).
$$

The joint limit makes $Z_n$ uniform given $u$. The adjacent leading bits of a uniform phase and its translate by $-1/(4u^2)$ differ with probability $1/(2u^2)$. The boundaries of this two-bit test have product measure zero. Each marginal is fair and the two directed changes have equal mass. A whole block contributes a change proportion $\int_1^2 du/(2u^2)=1/4$. The preceding completed blocks have total length $B+O(1)$ and the last partial block adds $B\int_1^v du/(2u^2)+o(B)$ changes. Division by $vB$ gives $\tau(v)$, uniformly by monotonicity of the cumulative counts and continuity of their limits.

The range of $\tau$ is $[1/4,9/32]$, with the maximum at $v=4/3$. The collision probability of two independently sampled adjacent words has all-prefix limit superior $((1-1/4)^2+(1/4)^2)/2=5/16$. Along dyadic endpoints the limiting frequencies are $(3/8,1/8,1/8,3/8)$.

As a binary expansion in its own right, $0.b_8 b_9\ldots$ is simply normal. Its frequency of $00$ oscillates with $v$, so the expansion is nonnormal. Its extreme interval discrepancy has $D^-\ge7/64$, since the mass of $[0,1/4)$ is at least $23/64-o(1)$. Its lower transition density $1/4$ gives $D^+\le3/4$ by CC-04. These conclusions refer to the number formed from the lag bits. [CC-04 transition estimate](../../NormalityChecker/SharpDiscrepancy.lean)

This exact cancellation removes the intrinsic doubling phase: $Z_{n,c}=\{2^dR_n-R_{n+d}\}$ also across a hold. Consequently the same law holds at the real initial state $1-R_8$, where $a_n=1$ at every shift and the actual innovation collision probability is one. On concatenated reset paths with $O(\log N)$ joins through $N$, at most $O((\log N)^2)$ sampled lag windows touch a join for any fixed list of slopes. Even their mixed character limits and adjacent-bit law agree. A certificate for the original collision target must retain information about the prescribed starting state. [Reset paths preserving paired prime residues](../phase31/log-two-arithmetic.md#7-global-run-coverage-and-the-remaining-reset-models)

## Exact finite checks

Run `python3 -B scripts/phase33_log_two.py` from the repository root. For $8\le n<4096$, rational integer-prefix differences and a direct count of neutral runs agree on every tested window. An independently enclosed binary prefix of $2\,\mathrm{atanh}(1/3)$ checks the graph-distance comparison, including the three-bit sufficient margin. At lengths $\lceil n/64\rceil$, $\lceil n/4\rceil$ and $n$, respectively, the actual all-neutral counts were $64,2,0$ and the counts within $2^{-L}$ of the moving graph were $112,4,0$.

The paired-offset calculation checks the upper-bit convention at every hold, as well as the inclusion of every true digit change in the non-$3$ residue count. At $N=4096$ the four residue counts were $(1045,1041,1059,943)$ and $Q_4=1046609/4177936$.

The lag calculation verifies every sampled state difference directly against its finite forcing sum, including windows crossing a hold. The critical-lag adjacent-bit counts were $(767,261,261,751)$ at $N=2048$, $(982,390,390,960)$ at $N=2730$, and $(1534,519,519,1516)$ at $N=4096$. At the last cutoff the collision probability was $2595067/8355872$. The eight equal-width bins of $Z_n$ on $2048\le n<4096$ contained $264,245,263,253,264,257,241,261$ starts. These are finite counts for the indicated cutoffs. The default command passed on Hail. [Exact arithmetic script](../../scripts/phase33_log_two.py)
