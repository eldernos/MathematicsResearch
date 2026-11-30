# Native BBP crossings, quadratic return defects and Markov–Apéry denominators

On the actual dyadic orbits of $\sqrt2,\sqrt3,\phi$, a congruence to the square of an entire signed return block can bound the outgoing gap in terms of the **first** index of the block. For the Markov–Apéry truncations $S_M$ of $\zeta(3)$, $\log\operatorname{den}(S_M)/M$ converges to $4$ in natural density, including along the even truncations used as lower approximants. Here $\log$ denotes the natural logarithm. For π, a native hexadecimal next-row crossing can be certified by rational floors alone. A common rational translation can place that crossing anywhere in a linear-length BBP row window while keeping its reduced denominators, all row increments and the local principal parts outside a specified prime band.

The baseline is the consolidated Phase 33 release `research-phase33` at `8a24992de91233bd61a7badc9ec9b1374fbc6367`. The assertions below are **Paper proof** and **Finite certificate** as marked. Cross-model review is not independent human peer review. [Phase 33 source and controls](../phase33/pi-quadratics.md) · [Exact replay](../../scripts/phase34_classical.py)

## 1. π at native hexadecimal shifts

### Calibration and the actual crossing observable

**Paper proof.** Let $A_m=\sum_{k=0}^{m-1}16^{-k}B_k$ be the lower BBP truncation, where

$$
B_k=\frac4{8k+1}-\frac2{8k+4}-\frac1{8k+5}-\frac1{8k+6}>0.
$$

Use the strict GF-90 bounds $L_m<T_m<U_m$ for $T_m=\pi-A_m$, with $L_m=16^{1-m}/(8m+98/15)^2$ and $U_m=16^{1-m}/(8m+1)^2$. For $n\ge2$ let $m=m(n)$ be the least positive integer with $16^nU_m\le1/16$, equivalently $16^{n+2-m}\le(8m+1)^2$. This gives $2\le m\le n$ (use $m=n$ and $n\ge2$ for the upper bound). At this stage, with $r_n=16^nT_m$,

$$
\frac{1}{4096}<
\frac{(8m-7)^2}{256(8m+98/15)^2}<r_n<\frac1{16}.
$$

The middle comparison uses the failure of the test at $m-1$. The ratio $(8m-7)/(8m+98/15)$ is increasing in $m$ and exceeds $1/4$ at $m=2$. The schedule advances by at most one at every shift because $16U_{m+1}<U_m$. Its hold shifts satisfy an exact law:

$$
m(n+1)=m(n)
\quad\Longleftrightarrow\quad r_n<16^{-2}
\quad\Longleftrightarrow\quad n=2^{2u-3}+u-3,\qquad u\in\mathbb Z,\ u\ge3.
$$

Set $u=n+3-m$. Minimality gives $4^u>8m-7$. A hold is equivalent to $4^u\le8m+1$. Since $u\ge3$, $4^u$ is a multiple of 8, and those two inequalities force $4^u=8m$. Conversely with $m=2^{2u-3}$ and $n=m+u-3$, the stage-$m$ test passes and the stage-$(m-1)$ test fails, and the hold test passes. At a hold $r_n<16^nU_m=(8m)^2/[256(8m+1)^2]<16^{-2}$. If $r_n\le16^{-2}$, the strict lower bound $16^nL_m<r_n$ gives $4^u<8m+98/15$. Together with $4^u>8m-7$ this again forces $4^u=8m$. Therefore the error is strictly above $16^{-2}$ at every advance.

Put $y_n=\{16^n\pi\}$, $P_n=\lfloor16^n A_m\rfloor$, $C_n=\lfloor16^n\pi\rfloor-P_n$, and $r'_n=16^n T_{m+1}$. At the fixed shift $n$ the next-row crossing is

$$
X_n=\lfloor16^n A_{m+1}\rfloor-P_n
=\mathbf 1_{\{r'_n\le y_n<r_n\}}.
$$

Indeed $C_n=\mathbf 1_{\{y_n<r_n\}}$, and the correction from the next row is $\mathbf 1_{\{y_n<r'_n\}}$. In particular $X_n=1$ certifies the next hexadecimal digit zero. If $Q_m=\operatorname{den}(16^n A_m)$ and $V=Q_m16^n A_m$, write $H$ for the least positive residue of $-V\bmod Q_m$. The exact test is $H\le Q_m 16^{n-m}B_m$. The positive residue convention also handles $Q_m=1$ and integral prefixes.

At an advance step, $X_n=1$ exactly when $C_n=1$ and $C_{n+1}=0$. When $C_n=1$, the true next digit is zero and a corrected floor at scale $16^{n+1}$ is equivalent to crossing the same integer boundary at scale $16^n$. When $C_n=0$, the next row cannot cross at the old scale. Equivalently, at advance steps the entirely rational innovation $P_{n+1}-16P_n$ equals 16 exactly at a crossing. To see the latter, use the identity

$$
d_{n+1}=P_{n+1}-16P_n+C_{n+1}-16C_n.
$$

If $C_n=0$ then the innovation is at most 15, and if $C_n=1$ it equals $16-C_{n+1}$. At a hold, $C_n=1$ implies $C_{n+1}=1$ by scaling both the remainder and the phase by 16. A crossing at a hold also persists as a crossing at the next shift by the same scaling of both interval endpoints. The exact hold law gives no consecutive holds, so such a crossing duplicates one at an advance. On every zero digit, $y_{n+1}=16y_n$ and $r_{n+1}\le16r_n$, so the corrections form an initial segment of that zero run.

Each complete zero run of length at least three forces an advance crossing. Each complete zero run of length two starting at an advance does as well. In either case its first shift is corrected by the bounds above, and the shift with the next nonzero digit is uncorrected. A complete run of at least two zeros escaping a crossing must therefore start at one of the explicit holds and have length exactly two. In that case $y_n\ge r_n>16^{-2}-O(1/n)$, using the calibration lower bound and $m=n-O(\log n)$. Thus $1-\{16^{n+2}\pi\}=O(1/n)$ and the following run of hexadecimal F's has length at least $\log_{16}n-O(1)$. If $R_\ell(N)$ counts completed maximal zero runs of length at least $\ell$ among the first $N$ hexadecimal digits, the number of crossings at shifts $2\le n<N$ lies between $R_2(N)-O(\log N)$ and $R_1(N)+O(\log N)$, and is also at least $R_3(N)-O(1)$. Each run contributes at most one crossing at advances, with the holds and the boundaries accounting for the additive terms. [GF-90 tail and native clock](../phase30/pi-factorial-algebraic.md#1-the-bbp-frontier-and-its-four-denominators)

### Crossing placement with prescribed rows and most prime-local data

**Paper proof using the prime number theorem in the fixed class $1\bmod4$.** Fix a sufficiently large actual stage $m=m(n)$ and set $J=\lfloor m/16\rfloor$. Consider $A_j$ for $m\le j\le m+J+1$, and define

$$
\mathcal P_m=\{p\text{ prime}:6m<p<7m,\ p\equiv1\pmod4\},
\qquad H_m=\prod_{p\in\mathcal P_m}p.
$$

For each $j$ with $m\le j\le m+J$, there is a common rational translation $t=i/H_m$ such that at shift $n$ the only crossing in this window is from $A_j+t$ to $A_{j+1}+t$. Another translation yields no crossing. All these comparison paths have the following properties.

- Every $A_j+t$ has the same full reduced denominator as $A_j$ in the stated window. The same then holds at any integer-radix shift.
- Every increment is the original BBP row increment. With comparison limit $\pi+t$, every error is the original BBP tail, including its sign, scale and calibration.
- At every prime outside $\mathcal P_m$, the difference is $p$-integral. Hence the full principal part, meaning the class in $\mathbb Q/\mathbb Z_{(p)}$, is the same. This applies to unshifted prefixes and any nonnegative integer-radix shift.

For the proof, $p\in\mathcal P_m$ is congruent to 1 or 5 modulo 8, so exactly one of the old linear denominators is $p$. It occurs in a row $k<m$, in the slot with weight 4 or $-1$, respectively. Every denominator $8k+a$ used anywhere in the whole window is below $2p$, since $8(m+J)+6<12m$ for large $m$. There is no later multiple of $p$. Thus $p$ has depth exactly one throughout this window. If $w$ denotes the weight at its slot, then $p16^nA_j\equiv w16^{n-k}\pmod p$ for the whole window. For preservation of the denominator after a translation, each such prime rules out exactly one residue for $i\bmod p$, independently of $j$. No primes outside the band impose a restriction.

At scale $16^n$ the initial fractional phase after translation runs over a shifted grid of mesh $1/H_m$ since $H_m$ is odd. Define $s_j=16^n(A_j-A_m)$. In this window $0=s_m<s_{m+1}<\cdots<s_{m+J+1}<r_n<1/16$. The phase intervals for crossing at $j$ are exactly $[1-s_{j+1},1-s_j)$. The interval $[0,1/2)$ gives no crossing. For any one of these arcs of length $\ell$, inclusion–exclusion over the single forbidden class at each prime gives

$$
H_m\ell\prod_{p\mid H_m}(1-1/p)+O(2^{|\mathcal P_m|})
$$

admissible grid points. To apply this count, unwrap the grid on an arc of length at most one. Because multiplication by $16^n$ permutes the grid, it carries each forbidden class for $i$ to a single forbidden class for the grid index. The GF-90 lower bound for $B_j$ and $16^{n-m}\gg m^2$ from calibration give $s_{j+1}-s_j\gg16^{-J}$ uniformly in the window. Here $\log H_m=(1/2+o(1))m$, $|\mathcal P_m|=O(m/\log m)$, and $\prod_{p\mid H_m}(1-1/p)=1-o(1)$. Since $(\log16)/16<1/2$, the main term exceeds the error for every arc. The same proof works for any fixed band $(am,bm)$ inside $(6m,7m)$ and window coefficient $\eta>0$ with $\eta\log16<(b-a)/2$, with the linear forms still below $2p$.

This is a local comparison at one chosen scale. The translation can depend on the chosen scale and row. Each translated limit has the same ordinary irrationality exponent as π, since adding $i/H_m$ to a reduced rational changes its reduced denominator by a factor between $1/H_m$ and $H_m$ and preserves the approximation error. To prove a new intrinsic recurrence for π, one needs information that distinguishes the original numerator from these translations. One target is an estimate for the least positive residues $H$ at actual stages on infinitely many disjoint windows. Another is a coupling across shifts that incorporates their full initial states. [Earlier full-denominator countermodels](../phase31/classical-innovation-frontiers.md#how-much-denominator-data-survives-a-change-of-limit) · [GF-130 decimal controls](../phase33/pi-quadratics.md#π-and-the-actual-ordered-band) · [Bailey–Borwein–Plouffe, Math. Comp. 66 (1997), 903–913](https://doi.org/10.1090/S0025-5718-97-00856-9)

**Finite certificate.** On every shift $2\le n\le2048$, exact arithmetic checks both BBP floors and calibrates the tail against an independent Machin enclosure. It finds 34 crossings. The first eight shifts are $34,47,75,148,169,197,226,333$, and none of the crossings is at the four holds. At $n=259$ with $m=256$, it constructs and checks all 18 crossing or no-crossing choices among the prefixes from stage 256 through 273, using 19 erased primes.

## 2. Quadratic defects from complete signed return blocks

Use $c=8,12,5$ for $\alpha=\sqrt2,\sqrt3,\phi$ respectively, with $\phi=(1+\sqrt5)/2$. Write $n_i\ge1$ for the actual ground visits, $G_i=n_{i+1}-n_i$, $v_n$ for the nearest odd integer to $\sqrt c\,2^n$, $D_n=v_n^2-c4^n$ and $J_n=|D_n|$. The ground intervals are $(3-2\sqrt2,2-\sqrt2)$, $(2-\sqrt3,6-3\sqrt3)$ and $(2-\phi,4-2\phi)$. The GF-129 update is $v_{n_{i+1}}=2^{G_i}v_{n_i}+\varepsilon_i$ with $\varepsilon_i=\pm1$. The GF-91 bounds apply at each visit, in particular $2^{G_i}J_{n_i}/2^{n_i}\le64$. [GF-129 signed update](../phase33/pi-quadratics.md#consecutive-ground-returns-and-common-prime-factors) · [GF-91 gap comparison](../phase30/pi-factorial-algebraic.md#4-square-root-defects-pell-starts-and-the-orbit-of-1)

### An earlier-index constraint on the outgoing gap

**Paper proof.** The only square magnitudes $J_n$ at $n\ge1$ in these three orbits are $J_1=1$ for $c=12$ and $J_2=1$ for $c=5$. Indeed $D_n\equiv1\bmod8$ except at $c=5,n=1$ where $D_n=5$. This excludes negative squares. If $D_n=u^2>0$ then $u,v_n$ are odd and $(v_n-u)/2,(v_n+u)/2$ are positive integers of opposite parity with product $c4^{n-1}$. For $c=8$ their sum must be $1+2^{2n+1}$. For $c=12$ it is at least $3+2^{2n}$, and for $c=5,n\ge3$ it is at least $5+2^{2n-2}$. These lower bounds exceed $\sqrt c\,2^n+1$ respectively for $n\ge1,2,3$. For $c=5$ the inequality at $n=3$ is $21>8\sqrt5+1$. Direct evaluation at the remaining shifts gives the stated exceptions.

For actual visits $n_i<n_j$ let $L=n_j-n_i$ and let

$$
A=\sum_{k=i}^{j-1}\varepsilon_k2^{n_j-n_{k+1}}.
$$

Then $v_{n_j}=2^L v_{n_i}+A$ and, since $2n_j\ge L+1$,

$$
D_{n_j}\equiv A^2\pmod{2^{L+1}}.
$$

Exclude the two early square exceptions. The congruent integers $D_{n_j}$ and $A^2$ are unequal, so $|D_{n_j}-A^2|\ge2^{L+1}$. In particular

$$
A^2\le2^L\quad\Longrightarrow\quad
\frac{J_{n_j}}{2^{n_j}}\ge2^{-n_i},
\qquad G_j\le n_i+6.
$$

The square test always holds for $j=i+1$ (then $A=\pm1$). It holds for **every** return $n_j$ with $L\le 2G_i-2$, since all the occupied exponents of $A$ lie in $[0,L-G_i]$, so $|A|\le2^{L-G_i+1}-1$. Thus a block that starts with a long gap gives the same outgoing-gap ceiling through a whole range of later returns. For $j=i+2$ the condition is $G_{i+1}\le G_i-2$. Across any finite collection of these pairs $(i,j)$ the product of $J_{n_j}/2^{n_j}$, counted with multiplicity, is bounded below by $2^{-\sum_{(i,j)} n_i}$. The bound with the actual square test also permits signed cancellations in a longer block.

### A shell count conditioned on the incoming gap

**Paper proof using the GF-105 sieve.** In a shell $K\le n\le B\le2K-4$ with $K\ge4$, select $R$ returns whose incoming gaps are at least $h\ge1$. Their signed defects are distinct by GF-105, and each has the form $D=1+2^{h+1}w$ with $w\ne0$. Consequently

$$
\left(\prod_{\text{selected }n}\frac{J_n}{2^n}\right)^{1/R}
\gg \frac{2^h R\sqrt{\log(2R)}}{2^{(\sum n)/R}}.
$$

If the outgoing gaps are also at least $k\ge1$, the number of selected returns satisfies

$$
R\ll \frac{1+2^{B-h-k}}{\sqrt{\log(2+2^{B-h-k})}}.
$$

To prove these statements, GF-105 excludes each inert odd prime from $D$. Hence $w$ avoids the class $-2^{-h-1}\bmod p$ for each of those primes. The uniform translated-interval count of GF-105 works for these classes with the same constant. For each squarefree inert modulus $d$ use the unique simultaneous forbidden-class translate $a_d=-2^{-h-1}\bmod d$. Then $\gcd(w-a_d,d)=1$. The sums over reduced fractions used in Cauchy–Schwarz acquire unit phases from $a_d$, and the large-sieve sum of squares is unchanged. Thus any interval of $X\ge1$ integers contains $O(X/\sqrt{\log(2X)})$ possible $w$, with the bound independent of $h$ and the interval. In increasing order of $|w|$, the $r$-th magnitude is $\gg r\sqrt{\log(2r)}$. Use $|1+2^{h+1}w|\ge2^h|w|$ and multiply. The outgoing condition uses $|D|\le64\cdot2^{B-k}$ from GF-91, so those $w$ lie in an interval of length $O(1+2^{B-h-k})$. [GF-105 distinctness and translated large sieve](../phase31/classical-innovation-frontiers.md#fixed-orbit-norm-products-and-height-tails)

The shell bound becomes informative when the combined depths approach the shell index. The earlier-index bound also permits gaps of size $\log n$ throughout a sparse return sequence. To establish strict upper discrepancy one still needs an all-prefix bound for the **mean per return** of $G_i$, or a uniform integrability estimate for the return-normalized logarithmic defects. The elapsed-time sine product in GF-129 and the proportional-depth count from Ridout address different averages.

Rational-affine dimension invariance would transfer any positive fixed-base finite-state dimension bound proved for an individual representative. Doty–Lutz–Nandakumar cover both finite-state dimension and its strong version for nonzero rational scaling and rational translation, with the same integer radix on both sides. GF-105's pointwise alternative between representatives can choose different representatives at different shifts. These estimates supply no positive dimension bound for any one representative. A strict discrepancy or simple-normality transfer would require its own argument. [Doty–Lutz–Nandakumar, ICALP 2006, Theorem 4.3](https://www.cs.ucdavis.edu/~doty/papers/fsdra-icalp.pdf) · [Rational-affine control in GF-105](../phase31/classical-innovation-frontiers.md#fixed-orbit-norm-products-and-height-tails)

**Finite certificate.** Integer square roots and the Phase 33 ground tests give 3,372, 4,376 and 3,154 ground visits up to shift 8,192, in the order $c=8,12,5$. The script checks every completed outgoing gap against each of up to 15 preceding returns using the full signed congruence, including 957, 1,107 and 765 bounds, respectively, using a block of at least two gaps and the span condition. Those counts include several distinct earlier indices for some outgoing gaps.

## 3. Reduced denominators of the Markov–Apéry frontier

Let $u_j=5(-1)^{j-1}/[2j^3\binom{2j}{j}]$, $S_M=\sum_{j=1}^M u_j$, $S_0=0$, and $q_M=\operatorname{den}(S_M)$. The Markov–Apéry identity gives $\lim S_M=\zeta(3)$. The even truncations increase, with tail comparable to $4^{-M}M^{-5/2}$ by the alternating bounds and Stirling's formula. For binary shift $N$, use the least even $M$ for which $|u_{M+1}|\le2^{-N-1}$. This has $M=N/2+O(\log N)$ and bounded stage multiplicities. Apéry proved irrationality, and transcendence and simple normality remain open. The statements below concern the **actual reduced denominators** of this specific series. They use no irrationality-exponent bound. [Markov–Apéry source ledger, EA-07](../../docs/atlas/expansions.toml) · [Paired lower frontier](../phase30/pi-factorial-algebraic.md#5-a-paired-positive-frontier-for-the-markovapéry-series)

### The first three layers at a prime

**Paper proof.** Let $p>5$ be prime and $2M<p^2$. Work locally at $p$, and write $A=\lfloor M/p\rfloor$. GF-72 gives $p^3S_M\equiv S_A\pmod p$. The sharper identity is

$$
p^3S_M\equiv S_A+
\frac52p^2\sum_{\substack{ap+r\le M\\(p+1)/2\le r<p\\a\ge0}}
\frac{(-1)^{a+r}(a!)^2(r!)^2}
     {r^3(2a+1)!(2r-p)!}\pmod{p^3}.
$$

The denominators in the correction are prime to $p$, because $2(ap+r)<p^2$ and $2r>p$ imply $2a+1<p$. To prove the identity, split the sum by the $p$-adic valuation of the summands. For $j=ap$ with $a\ge1$, the units in the factorial ratio give

$$
\binom{2ap}{ap}\equiv\binom{2a}{a}\pmod{p^3}.
$$

Indeed each block $\prod_{r=1}^{p-1}(\ell p+r)$ equals $(p-1)!\pmod{p^3}$ after expanding in $\ell p$. The sum of the reciprocals of $r$ is $0\bmod p^2$ by pairing $r$ with $p-r$ and using $\sum_{r=1}^{p-1}r^{-2}\equiv0\pmod p$. The second elementary symmetric polynomial of the reciprocals is $0\bmod p$ by the same sum-of-squares identity. The $(p-1)!$ factors cancel and the residual factorials of multiples of $p$ supply $\binom{2a}{a}$, a unit. Also $(-1)^{ap-1}=(-1)^{a-1}$. These summands therefore contribute $S_A\bmod p^3$. For $j=ap+r$ with $r\ne0$, the binomial carries a single factor $p$ exactly when $2r>p$, by taking floors in the factorial valuations. In this case Wilson's theorem reduces its unit to

$$
\frac1p\binom{2(ap+r)}{ap+r}
\equiv-\frac{(2a+1)!(2r-p)!}{(a!)^2(r!)^2}\pmod p.
$$

Multiplication by $p^3$ leaves the displayed $p^2$ correction. The other summands are integral at $p$ and vanish at this precision. [GF-72 original cubic congruence](../phase28/classical-expansion-exploitation.md#42-apérys-constant-zeta3-bc-22-unary-quiet-band-vs-all-band-apéry-ea-07-vs-ea-31)

### The upper denominator rate holds in natural density

**Paper proof using the prime number theorem.** For $p>5$ the exceptional indices

$$
\{M:p/2<M<p,\ p\nmid q_M\}
$$

number $O(p^{2/3})$, with an absolute constant. To prove this, work in $\mathbb F_p$. On the upper half of the interval all $w_j=p u_j\bmod p$ are units. The scaled prefix $pS_M$ is integral at $p$, and $p\nmid q_M$ exactly when $pS_M=0\bmod p$. Two such zeros at distance $d$ require the sum of the intervening $d$ scaled terms to vanish. The ratio

$$
\frac{w_{j+1}}{w_j}=-\frac{j^3}{2(j+1)^2(2j+1)}
$$

holds inside the upper half. For $2d<p$, dividing the sum by its first term gives the rational function in the first index $x$

$$
F_d(x)=\sum_{i=0}^{d-1}(-1)^i
\prod_{t=0}^{i-1}\frac{(x+t)^3}{2(x+t+1)^2(2x+2t+1)}.
$$

For $d=1$ this equals 1. For $d\ge2$ the last term has a simple pole at $x=-d+3/2$ that no earlier term has. The linear factors involved remain distinct there from the other denominator roots and from all numerator roots under $2d<p$. Thus after clearing the full denominator a nonzero polynomial of degree at most $3(d-1)$ remains. The denominator is a unit at every admissible starting index of an intervening block. At most $3(d-1)$ zero pairs in the interval can have this fixed gap. Count *consecutive* zero pairs by gaps up to $L=\lfloor p^{1/3}\rfloor$, costing $O(L^2)$, and gaps larger than $L$, at most $p/L$ since these gaps are disjoint. This proves the exception estimate, including endpoints by increasing the constant.

Write $E_M=\sum_{M<p\le2M,\ p\mid q_M}\log p$ and let $\vartheta(x)=\sum_{p\le x}\log p$. The contribution from $p>M$ to $\log q_M$ is exactly $E_M$, because the binomial denominator carries at most one such prime power. The missing contribution satisfies

$$
\sum_{M\le X}\big(\vartheta(2M)-\vartheta(M)-E_M\big)
\ll \sum_{p\le2X}p^{2/3}\log p\ll X^{5/3}.
$$

For primes $p\le M$, GF-72 already gives total contribution $3M+o(M)$. For clarity, the upper bound follows by taking at most depth three for $\sqrt{2M}<p\le M$ and using factorial valuations for a total $O(\sqrt M\log M)$ below that range. For the lower bound, fix $K$. In every quotient band $1\le\lfloor M/p\rfloor\le K$ all sufficiently large primes have depth exactly three by the cubic congruence and positivity of the finitely many $S_1,\ldots,S_K$. These primes account for $3(1-1/(K+1))M+o_K(M)$, and then $K$ tends to infinity.

It follows that $\log q_M/M$ converges to $4$ **in natural density**. For each $\epsilon>0$, the upper-band loss greater than $\epsilon M$ affects $O_\epsilon(X^{2/3})$ stages $M\le X$, by applying the sum bound on each dyadic shell. The prime number theorem supplies $\vartheta(2M)-\vartheta(M)=M+o(M)$. The exceptional set for the ratio has density zero, and the same is true within the even stages. Thus

$$
\limsup_{m\to\infty}\frac{\log q_{2m}}{2m}=4.
$$

Along the paired binary frontier, $\log q_{M(N)}/N$ converges to $2$ in natural density of shifts, since the schedule has bounded multiplicity and $M(N)/N\to1/2$. The same conclusion holds for the reduced denominator of $2^N S_{M(N)}$, since scaling by $2^N$ preserves every odd prime and the removed $2$-part of $q_M$ has logarithm $O(\log M)$. This pins down the upper end of the Phase 28 sandwich even at the actual lower approximants. The limit along **all** stages remains open. A pointwise $o(M)$ estimate for the weighted missing primes in $(M,2M]$ is sufficient for that limit. The rational-orbit obstruction is quantitative for a density-one set of stages. It leaves the actual real residues and binary digit frequencies open. [GF-72 denominator sandwich](../phase28/classical-expansion-exploitation.md#42-apérys-constant-zeta3-bc-22-unary-quiet-band-vs-all-band-apéry-ea-07-vs-ea-31)

**Finite certificate.** Exact evaluation through $M=1024$ checks 5,128 cubic-layer congruences at primes $7\le p\le47$. It also checks the bound on consecutive cancellation pairs for every prime $7\le p\le1024$ across its entire upper half. In that range the largest exception count is four, attained at $p=197$.

## Scope and next tests

- **π.** Infinite recurrence of a specified hexadecimal word remains open here. The native test uses the fixed actual BBP numerators, and the finite crossing count comes from those numerators. The same row forcing with freely chosen comparison translations admits all the crossing placements proved above. Track G is auditing the external irrationality-exponent claim. The generic approximation argument for a constant run of length $L$ after position $n$ yields $L\le(\mu-1+\epsilon)n+O(1)$ from an exponent bound $\mu$ and a denominator dividing $16^n$. That consequence is linear even at exponent two, and involves neither BBP remainders nor their numerators.
- **Quadratics.** A useful next target is a bound on the total normalized depth after conditioning on complete signed return words, uniform in return prefixes and the word lengths. The present arithmetic constrains where large defects or long outgoing gaps can sit in a block and the sparsity of pairs at very high combined depths. The question of positive lower finite-state dimension for any one actual representative remains open here.
- **ζ(3).** The density-one denominator result uses short-gap separation of cancellation indices at each prime. An exact pointwise estimate in the transposed direction, fixing a truncation and counting its cancelling primes, is the next denominator question. For a digit theorem the remaining target is a statistic of the **real** rational phases on the paired frontier, such as a positive lower count of actual calibrated crossings.

The prime number theorem inputs are the classical ordinary theorem $\vartheta(x)\sim x$ and its fixed-progression form $\sum_{p\le x,\ p\equiv1\ (4)}\log p\sim x/2$, as in Davenport, *Multiplicative Number Theory*, 3rd ed. (2000), chapters on the prime number theorem and primes in progressions. The quadratic shell bound inherits the fixed-field Mertens and additive large-sieve inputs recorded in GF-105. All finite replays use only integers and rational endpoints. The results add arithmetic restrictions and barriers under standing objective 4. Normality, nonnormality and asymptotic digit-distribution statuses for the benchmark constants are unchanged.
