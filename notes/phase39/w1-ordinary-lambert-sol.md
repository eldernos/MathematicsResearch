# Ordinary Lambert occupancy from complete visible bit profiles

Phase 39 Wave I, Track B. Base commit 62524d8.

For $k\ge 2$, put $E(2^k)=\sum_{n\ge 1}(2^{kn}-1)^{-1}$. Write $D^+(x;2)$ for the limsup of the extreme interval discrepancy of the phases $\{2^j x\}$, $0\le j<N$. Write $c_j$ for the ordinary nonnegative carry at binary cut $j$ and $\rho=C/k$, where $C\in[1.339103,1.339116]$ is the mean popcount of $\tau(n)$.

**Paper proof.** Treating the visible bits of a source as one union of intervals gives a raw occupancy comparison at any fixed power-of-two modulus. The loss is a sum of one-source escape probabilities. The carry telescope, capped zero runs and short-arc tests give the discrepancy bounds. A separate disjoint pairing argument gives an improved lower bound for the immediate carry mean of $E(4)$.

**Finite certificate.** The exact rational replay certifies the following outward-rounded bounds from the paper inequalities.

| Series | Phase 38 upper bound | Phase 39 upper bound | Requested milestone |
|---|---:|---:|---:|
| $E(4)$ | 0.878996330 | **0.874018518** | $<0.85$ |
| $E(8)$ | 0.821966245 | **0.815685117** | $<0.80$ |
| $E(16)$ | 0.805660805 | **0.797686552** | $<0.80$ |

For $E(4)$ every cluster value of the carry mean lies in $[3.245\cdot10^{-18},0.645875130]$. The lower bound already applies to the mean of the immediate carries $\lfloor B_j/2\rfloor$, where $B_j$ is the true raw column multiplicity. [Exact replay](../../scripts/phase39_ordinary_lambert_sol.py)

**Kernel-verified.** The finite nonnegative carry recurrence and floor bounds have proofs in [CarryClosure.lean](../../NormalityChecker/CarryClosure.lean). The occupancy, pairing and asymptotic discrepancy deductions here are paper proofs. Cross-model review is not independent human peer review.

**External input.** The arithmetic comparisons use the weighted and reciprocal-prime Mertens estimates. The displacement calculation uses the prime-factorization limit law described in the Phase 37 proof.

## 1. Visible footprints and their escape cost

Write $\tau(n)=2^{v_2(\tau(n))}U(n)$ with $U(n)$ odd. Expanding the reciprocal series gives $\sum_{n\ge1}\tau(n)2^{-kn}$. The least set bit of the coefficient contributes to column $q=kn-v_2(\tau(n))$. A set bit at offset $s$ in $U(n)$ contributes to column $q-s$. Binary columns increase to the right.

Take $P=2^{16}$ and a modulus $2^b$. In classes with every $v_p(n)<24$ for $p\le P$, use the least positive odd representative $a$ of $\prod_{p\le P}\operatorname{odd}(1+v_p(n))$ modulo $2^b$. Use offset zero in the excluded classes. Away from squares of primes above $P$, every retained offset of $a$ is a true set bit because each larger prime factor contributes a factor of two to $\tau(n)$.

On a fixed-ratio source block ending at $M$ put $z=M^{1/u}$. For the nominal column $q_0$ take $kn$ minus the exact valuation contribution through a larger fixed smooth cutoff $P'$ and minus the unweighted prime count on $(P',z]$. Cap the valuations through $P'$ to get a fixed period. Off the square exceptions, $q_0=kn-v_2(\tau_{\le z}(n))$ and $q=q_0-W$, where $W=\omega_{>z}(n)$.

For width $G$ define the set $F_a$ of eligible true least-column offsets and the set $A_a$ of offsets robust to all displacements in an integer band $[L,R]$:
$$
F_a=\bigcup_{s\text{ set in }a}[1+s,G+s]_{\mathbb Z},
\qquad A_a=\bigcap_{w=L}^R(F_a+w).
$$
Merge overlapping or touching intervals in $F_a$. A component $[a_i,b_i]$ gives $[a_i+R,b_i+L]$ in $A_a$ if the latter is nonempty. Indeed $t-R,\ldots,t-L$ must lie in one component of $F_a$. Different bits of the same source may witness survival at different displacements. At nominal offset $t=q_0-j$ the retained bits actually hit the raw window when $t-W\in F_a$.

For profile $a$, set $\ell_a=\sum_{t\in A_a}\Pr(t-W\notin F_a)$. The success condition on $W$ is a union of disjoint intervals, one per component of $F_a$. The replay intersects each interval with $[0,24]$ and credits the nonnegative lower bound given by the difference of the lower CDF at the right endpoint and the upper CDF one below the left endpoint. With $F_{-1}=0$, the one-source CDF satisfies
$$
uF_r(u)=\int_{u-1}^u F_r(t)\,dt+\int_0^{u-1}F_{r-1}(t)\,dt
\quad(u>1),\qquad F_r(u)=1\quad(0<u\le1,\ r\ge0).
$$
The law holds after fixing smooth valuations. Dividing by their fixed factor changes the effective cutoff ratio by $o(1)$. Subtracting the asymptotics at the two endpoints gives the law on a fixed-ratio block. Monotonicity in $u$ gives left and right sums with directed rounding. [One-source law and grid proof](../phase37/w1-signed-descent-sol-gemini.md#2-one-source-stick-breaking-omitted-prime-law)

Let $X_j$ count retained nominal **sources** with offsets in their own $A_a$. If the raw window is empty and $X_j>0$, at least one counted source fails. Summing over sources costs at most the mean of $\ell_a$ per source, divided by $k$, since a source has one candidate cut per offset $t$. No joint law for omitted factors enters this charge. A prime-square exception above $P$ spoils at most $\max_a|A_a|$ starts. Its upper density among sources is at most $\sum_{p>P}p^{-2}<1/(2(P-1))$ by the sum over odd integers. If $v$ is an upper bound for the nominal void, the raw occupancy satisfies
$$
O_G:=\liminf_{N\to\infty}\Pr_N(B_{j+1}+\cdots+B_{j+G}>0)
\ \ge\ 1-v-\frac{\mathbb E_a\ell_a+\max_a|A_a|/(2(P-1))}{k}.
$$
Here $\Pr_N$ uses uniform $0\le j<N$. To transfer fixed-ratio block estimates to a prefix, subdivide the source prefix into a fixed number of consecutive dyadic pieces measured backwards from its endpoint. The omitted fraction tends to zero as the number grows. Each boundary has negligible cost because bit shifts are $O_k(\log M)$.

The CRT convolution uses $\Pr(v_p(n)=e)=(1-p^{-1})p^{-e}$, multiplying the corresponding odd factors modulo $2^b$ and rounding every intermediate mass down at denominator $2^{56}$. For the residual mass, the least-bit interval alone gives length at least $(G+L-R)_+$. Its maximum possible length and escape charge are bounded by the separate maxima over the profiles. Thus the residual mass costs at most linearly in the number of eligible starts.

At width 10 and doubled cap 12, residue 33 has offsets $0,5$. A shift of four drops 36 units of doubled ramp score, above the common quadratic allowance $2\cdot4^2=32$. Different exposed edges can consume the allowance together. In the older second-moment estimate, more high bits can also increase the diagonal squared weight and the maximum penalties on missing mass. With the union indicator, falling factorials count distinct sources, and each source consumes at most one unit per failed start. [Earlier ramp and loss calculation](../phase37/w1-ordinary-squarefree-sol.md#keeping-all-set-bits-visible-in-the-crt-residue)

## 2. The nominal void calculation

**Paper proof.** For bounded profiles and offsets, the nominal intensity is $\lambda=\mathbb E_a|A_a|/k$. Keep middle-prime hit products of individual sources at most $M^\gamma$, with $\gamma=1/20$, and use a sufficiently wide central strip. With $\epsilon=10^{-7}$ the inherited arithmetic comparisons give the following factors.
$$
\begin{aligned}
\limsup_N\mathbb E_N(X_j)_i&\le\lambda^i(1+\epsilon)/(1-t_i) &&(i\text{ even}),\\
\liminf_N\mathbb E_N(X_j)_i&\ge\lambda^i(1-e_i-i t_1-(i+2)\epsilon) &&(i\text{ odd}).
\end{aligned}
$$
At an even order use $y_i=(1-i\gamma)/2-1/10000$ and the Chernoff–Selberg tail $t_i$ at parameter $y_i u$, with the inherited tilt at that order. At odd orders the Chernoff tail $t_1$ bounds the one-source product cutoff at parameter $\gamma u$ and tilt $33/10$. The log-band Bonferroni error $e_i$ uses divisor $d$ and first even degree $m$, with modulus exponent
$$
E_{\rm band}=\frac{m}{1-1/d}+\frac{2/d}{(1-1/d)^2}.
$$
The replay checks $i\gamma+(E_{\rm band}+1)/u<1$ for the lower factors and $i\gamma+2y_i<1$ for the upper factors. These give power-saving CRT endpoint errors after summing the strip tuples. All orders use the same retained stream. The band parameters vary only in the lower comparison. [Log-band and Chernoff–Selberg estimates](../phase36/w1-eplus-simple-nonnormality-gemini.md#23-self-contained-two-sided-crt-comparison-and-the-j-tuple-moment-theorem)

Fix the cut residue modulo the smooth period times $k$. Specify a periodic valuation class and an eligible offset for each tagged source. The smooth contributions and fixed offsets translate the targets of the vector of middle-prime counts by bounded amounts. The uniform Gaussian local estimate and the Riemann sum over each residue class give its density times $1/k$ per physical offset. Repeated sites cost $o(1)$ at every fixed order. Summing the finite class and offset lists therefore multiplies to $\lambda^i$. All square exceptions above $P$ can stay in the comparison until the separate escape charge. A larger smooth cutoff, high valuation caps and a wider strip allow their comparison slacks to be prescribed before the prefix limit. The order-one lower factor uses the same CRT comparison at order one. [Unanchored comparison with periodic valuations](../phase38/w1-lambert-closure-sol.md)

For consecutive root pairs $(r,r+1)$, the product of $(1-x/r)(1-x/(r+1))$ over the pairs majorizes $1_{x=0}$ at every nonnegative integer $x$. Forward differences check that its falling-factorial coefficients alternate in sign for every tested grid. Positive coefficients take upper moment factors and negative coefficients take lower factors. The resulting polynomial upper bounds the void. A Taylor expansion with directed signs encloses it over the complete intensity interval arising from the missing mass.

**Finite certificate.** The final sweep uses modulus 128, cutoffs $u=115,120,125,135$, widths $5,\ldots,18$ and bands $0\le L\le9$, $L\le R\le14$. At the strongest transition widths, the fixed-band comparison is as follows.

| Series | $u$ | $G$ | Band | Mod 32 occupancy floor | Mod 64 | Mod 128 |
|---|---:|---:|---|---:|---:|---:|
| $E(4)$ | 125 | 12 | $[2,8]$ | 0.930040062 | 0.930069446 | 0.930069578 |
| $E(8)$ | 115 | 10 | $[3,7]$ | 0.811757539 | 0.811822598 | 0.811828094 |
| $E(16)$ | 115 | 9 | $[3,6]$ | 0.707560801 | 0.707646983 | 0.707655552 |

The fixed-band comparison isolates the small gain past mod 32. Changing the nominal sieve cutoff and its compatible moment grid accounts for most of the total improvement.

## 3. Carry transfer, arcs and periodic comparisons

The carry and completed digit obey
$$
c_j=\left\lfloor\sum_{i\ge1}2^{-i}B_{j+i}\right\rfloor,\qquad
B_j+c_j=d_j+2c_{j-1}.
$$
The raw mean tends to $C/k$ by the popcount mean and the $O_k(\log(n+2))$ source shifts. Each raw column, and hence each endpoint carry, is $O_k(\log(j+2))$. The prefix mean of $d_j+c_j$ therefore tends to $\rho$.

If an occupied raw window has completed word $0^G$, then $c_j>0$. Zero initial carry with zero completed digits would force all intervening raw entries and carries to vanish. Completed-hit starts count the ones and the sum of $\min(m,G-1)$ over the complete zero runs of lengths $m$, up to bounded endpoints. The lower mean of the capped sum is at least $O_G-\rho$. Thus the three lower transition frequencies are at least $0.023682870$, $0.040606232$ and $0.046609569$, respectively.

At circle norm threshold $2^{-r-1}$ each complete zero run supplies its last $\min(m,r)$ zero phases and the following one run supplies its last one phase. These norms are at least $2^{-r-1}$. The number per run is at least $\min(m,G-1)(1+\min(r,G-1))/(G-1)$. Maximizing over widths independently at each radius gives a lower radial density $b_r$.

Suppose $H$ consecutive phases lie in a half-open circle arc of length $\ell<1/4$. Take their real lifts $v_i$ in one interval of length $\ell$, including when the arc wraps. The integers $2v_i-v_{i+1}$ are in an interval of length $3\ell<1$, so they equal an integer $a$. Then $v_i-a=2^i(v_0-a)$ and $|v_0-a|\le\ell/(2^{H-1}-1)$. Every point of the arc has circle norm at most $\ell/(1-2^{1-H})$. Thus if $\ell<(1-2^{1-H})2^{-r-1}$, an $H$-chain puts all phases counted in $b_r$ outside the arc. Without an $H$-chain the excluded fraction is at least $1/H-o(1)$.

For $r\ge2$, absence of a five-hit chain already excludes $1/5-o(1)$. If a five-hit chain occurs at the indicated length, every point of the arc has circle norm below $2^{-r}$. All its phases begin with $r$ identical bits. Within a digit run the norm doubles between consecutive phases, so the hits in that run are consecutive and followed by at least $r-1$ nonhits in the same run. With no $H$-chain the excluded fraction is then at least $(r-1)/(H+r-2)-o(1)$. In either case use
$$
e(H,r)=\max\left(\frac1H,\min\left(\frac15,\frac{r-1}{H+r-2}\right)\right)\ (r\ge2),
\qquad e(H,1)=1/H.
$$
The gap of the arc excess from one is at least $\ell+\min(e(H,r),b_r)-o(1)$. Take the best test for $1\le r\le8$ and $2\le H\le64$. This lower gap is minimized at zero, a length threshold where a test ceases to apply, or $1/4$. Larger arcs have gap at least $1/4$. The circle complement converts excess into deficit. All these bounds are uniform in the arc. [Phase 37 short-arc tests](../phase37/w1-ordinary-squarefree-sol.md#capped-run-counts-and-separated-chains-inside-arcs)

For $x_T=1/(2^T-1)$ the circle gaps between successive phases are $2^i/(2^T-1)$ in increasing order for $0\le i<T$, including the wrapping gap. The least span covering $a$ consecutive phases uses the $a-1$ smallest gaps. In the supremum the two endpoints may approach the first and last phases of that set. The exact limiting discrepancy is therefore
$$
D_T=\max_{1\le a\le T}\left(\frac aT-\frac{2^{a-1}-1}{2^T-1}\right).
$$

| Threshold | Lower periodic comparator | Upper periodic comparator |
|---|---|---|
| Phase 39 $E(4)$ bound | $T=42$, [0.873511904, 0.873511905] | $T=43$, [0.875726744, 0.875726745] |
| Phase 39 $E(8)$ bound | $T=24$, [0.812500055, 0.812500056] | $T=25$, [0.817500027, 0.817500028] |
| Phase 39 $E(16)$ bound | $T=21$, [0.794643304, 0.794643305] | $T=22$, [0.801136587, 0.801136588] |
| $0.85$ milestone | $T=33$, [0.847537878, 0.847537879] | $T=34$, [0.851102941, 0.851102942] |
| $0.80$ milestone | $T=21$, [0.794643304, 0.794643305] | $T=22$, [0.801136587, 0.801136588] |

**Conditional.** The exact width-$G$ carry credit is the lower prefix mean of $c_j$ minus the indicator that the raw window is occupied and the completed window is all zero. It is nonnegative and can be added to $O_G-\rho$ in the run inequality. It includes the excess carry layers and the carry on completed-hit windows. A uniform credit over the tested widths greater than $0.060992545$ for $E(4)$ or $0.046826525$ for $E(8)$ suffices to cross the respective milestone. At each length cutoff the replay asks for a surviving test whose exclusion and credited radial floor meet the required deficit. It takes the maximum of these least sufficient credits and rounds up.

## 4. Ordinary carry comparison at stretch two

### 4.1. A source-disjoint immediate lower bound

Use the local Gaussian and CRT estimates of GF-136 with fixed smooth valuations in the nominal column. Set $K=17$, $u=22K$, and partition the nominal row into disjoint bins of width $v=4$. Allow all smooth residue classes whose valuations are bounded through a sufficiently large fixed prime cutoff $P'\ge2^{24}$. Each source belongs to at most one nominal bin. We work on a fixed-ratio source block ending at $M$ and omit a vanishing endpoint strip.

For a $K$-tuple of distinct sources assigned to one bin, let $t_i\in\{0,1,2,3\}$ denote their offsets. In the Gaussian strip each local target has model probability at least $6/11-o(1)$ of surviving the joint middle-prime product trim at $M^{1/10}$. In fact the conditional logarithmic hit-product mean is at most $K\log z+o(\log z)$. The uniform local Gaussian, summed over the fixed smooth residue classes, gives equal intensity per tag $t_i$ in the limit. Choose the Gaussian strip and exponent caps so this untrimmed intensity per offset is at least $99/(100k)$. Its upper bound is $1/k$.

The inherited relative CRT error is $\eta=1/1000$. At order $K$ the CRT exponent is $1/10+(8K+4)/u+1/2<1$, including the allowance for summing single-site auxiliary prime-power tests. Overlaps of two tuples use $1/5+(16K+4)/u<1$. Conditional on a retained atom, the omitted primes $z<p\le\sqrt M$ have mean count at most $\frac{1+\eta}{1-\eta}\log(u/2)+o(1)$ at each site by the auxiliary tests. At most one prime greater than $\sqrt M$ divides a site. The conditional square exception has upper probability at most $\frac{1+\eta}{1-\eta}(11/6)K/(P'-1)+o(1)<10^{-5}$. Through $z$ this uses the refinement to $p^2$. Beyond $z$ the unconditioned square count is power-small relative to the local atom. [GF-136 product trim, auxiliary tests and overlap](../phase34/many-source.md#omitted-corrections-overlaps-and-disjointness)

First compare the proxy corrected columns $q_0-W_i$ on all retained tuples. If they are distinct, the integers $v-1-t_i+W_i$ are distinct and nonnegative, so their mean is at least $(K-1)/2$. The conditional mean of $W_i$ is at most $\mu+o(1)$ for $\mu=1+\frac{1+\eta}{1-\eta}\log(u/2)$. Markov bounds the failure probability using $\mu$ plus the mean of $v-1-t_i$. Subtract the square exception to get true least-bit collisions. The positive part of this success lower bound is convex in the average offset. The product Gaussian sum gives equal tag intensities with negligible diagonals, so the average of $v-1-t_i$ is $(v-1)/2$. The first-moment lower fraction can use
$$
s=1-\frac{\mu+(v-1)/2}{(K-1)/2}-10^{-5}.
$$
This gains the intensity of a four-column bin while charging the average edge displacement.

Let $\lambda=v/2=2$ and let $Z$ count successful unordered tuples. The first moment has lower bound $A$ and the second moment upper bound $B$:
$$
A=(1-\eta)\frac6{11}s\frac{(99\lambda/100)^K}{K!},
\qquad
B=(1+\eta)\sum_{t=0}^K\frac{\lambda^{K+t}}{(K-t)!(t!)^2}.
$$
The overlap term has $K-t$ common sites and two separately labeled sets of $t$ new sites. Cauchy–Schwarz gives successful-bin density at least $A^2/B$ per bin. Select one true colliding pair per successful bin. The bins use disjoint sources, so if several pairs land at the same true column, $\lfloor B_j/2\rfloor$ counts each. Applying the construction to any fixed number of dyadic subblocks of the prefix covers a fraction tending to one as that number grows. Thus the immediate carry mean has lower limit at least $A^2/(vB)\ge3.245\cdot10^{-18}$. This improves the prior quantitative floor of $10^{-61}$. [Prior bound](../phase36/w1-lambert-ordinary-sol.md#2-submesoscopic-bundles-have-a-vanishing-carry-budget)

### 4.2. Propagation, recovery and the remaining gap

The upper bound comes from $f_1^-\ge(O_G-C_{\rm up}/2)/(G-1)$ at the chosen width and $f_1(N)=C/2-\mathbb E_Nc_j+o(1)$. Writing $B_j=2a+b$ and $c_j=2q+p$ with $b,p\in\{0,1\}$ gives the disjoint carry budget
$$
c_{j-1}=a+q+bp,\qquad d_j=(b+p)\bmod2.
$$
It uses true raw parity even above any clipping cap. The pair packing counts the $a$ term. A horizon sum that already counts those immediate carries would double count them if the budgets were added.

For $H$ columns let $V_H(j)=\sum_{i=1}^H2^{H-i}B_{j+i}$. The truncated carry is $\lfloor V_H/2^H\rfloor$, and the full carry is $\lfloor(V_H+c_{j+H})/2^H\rfloor$. For the lower mean count the first horizon $i$ at which $V_i\ge t2^i$ for each layer $t$. At layer one the horizon-one event is $B_{j+1}\ge2$. The new horizon-two events are $(B_{j+1}=1,B_{j+2}\ge2)$ and $(B_{j+1}=0,B_{j+2}\ge4)$. The remaining finite-window terms follow by the same integer thresholds.

For the upper mean, if $c_{j+H}\le M_0<2^H$ then an extra carry requires $V_H\bmod 2^H\ge2^H-M_0$. On the event $c_{j+H}>M_0$ the extra floor is at most $1+2^{-H}c_{j+H}$. If $U$ is the upper bound on the full carry mean, the upper mean of the finite carry plus the upper residue-tail frequency and $U(2^{-H}+(M_0+1)^{-1})$ therefore bounds the full mean.

**Conditional.** A lower mean of $\lfloor V_4/16\rfloor$ strictly above $0.169558$ suffices for $f_1^+<1/2$. At $H=16$ and $M_0=2047$, an upper mean of $\lfloor V_{16}/65536\rfloor$ plus an upper frequency of residues at least 63489 strictly below $0.169226276$ suffices for $f_1^->1/2$. This sufficient cutoff is rounded down. The existing subcritical recovery theorem supplies arbitrarily small mean truncation errors when $H$ grows after the prefix limit. [Subcritical carry recovery](../phase37/w1-ordinary-squarefree-sol.md#2-recovery-at-the-critical-stretch-and-consequences-for-gaps)

**Open.** The critical carry mean is $\kappa_*=C/2-1/2\in[0.1695515,0.169558]$. With the outward-rounded carry interval, the high-side certificate falls short by **0.169557999999999996755** and the low-side certificate by **0.476323630**. The high-side test has the smaller numerical gap. The joint four-column layer probabilities or the raw and incoming parity terms would supply the additional information. The nominal factorial comparisons and the one-source displacement law leave those joint weights undetermined.

The raw mean, the width-five through width-18 occupancy floors and the numerical carry lower bound permit both signs in abstract rows. Use blocks of ten columns with raw mass $m\in\{6,7\}$, taking a balanced sequence of block masses of average $10\rho$ by successive differences of $\lfloor j(10\rho-6)\rfloor$ plus six. One block type places a raw bit in each of its first $m$ columns. The other puts unit loads at columns $2,\ldots,m-1$ and load two at column $m$. The latter represents one completed bit at column one, since the weighted sum is $2^{-1}$. Both types have zero boundary carry. The raw zero runs have length at most five and a width-five void can occur at most once per block. Each block of the latter type has one immediate carry and carry sum $m-1$. Using it in all blocks gives carry mean $\rho-1/10$. Using it every eighth block gives carry mean at most $6/80$. The balanced totals give uniformly bounded raw mass deviations in long windows. These controls address the scalar bounds listed here.

**Finite measurement.** At the first 65,536 cuts of $E(4)$, raw multiplicities $0,1,2,3$ occur $28{,}899$, $29{,}453$, $7{,}146$ and $38$ times. The full carry sum is 11,359. Truncated sums for horizons $1,2,4,8,16$ are 7,184, 9,917, 11,182, 11,354 and 11,359. The odd/odd and higher incoming-layer charges are 4,175 and 0. The width-four mean $11182/65536$ exceeds the safe cutoff on this prefix. The replay sieves through a guard and encloses the remaining reciprocal-series tail using $\tau(n)\le n$. Both terminal enclosures give identical carries and digits throughout the prefix. These finite measurements are separate from the asymptotic comparisons.

Run `python -B scripts/phase39_ordinary_lambert_sol.py`. The replay uses integer and Fraction arithmetic and audits the ASTs of the eight participating repository modules for zero floats. [Certificate](../../scripts/phase39_ordinary_lambert_sol.py)
