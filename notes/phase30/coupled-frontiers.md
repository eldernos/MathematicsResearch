# Coupled rational frontiers and digit intervals

Two rational approximations to the same real can put their integer prefixes on opposite sides of an integer. The gap identifies a half-open interval containing the true orbit point. For $\ln 2$, splitting the $m$-th Taylor summand into $m$ equal parts gives a fixed series whose prefixes disagree with the two-stride prefixes at least on the order of $(\log N)^2$ times before shift $N$. The proof uses the established transition-window theorem for $\ln 2$. A separate arithmetic control obtains an exact word frequency from two modular schedules. Each schedule alone permits an irrational countermodel that misses the word with limiting frequency one.

**Evidence.** Theorems 1–4 below are **Paper proof**. The two-stride identity and transition-window input are **Kernel-verified**. All enumerations are **Finite certificate**. Neither the Taylor–atanh limiting disagreement frequency nor a positive lower transition density for $\ln 2$ is established. Whether $\pi$ has infinitely many decimal sevens remains **Open**. The new frontier proofs are given in this note. Cross-model review is not independent human peer review.

## C1. Comparing prefixes

Fix an integer $b\ge2$, a real $x$, and a shift $n\ge0$. Write $X=b^n x=P+u$, with $P=\lfloor X\rfloor$ and $0\le u<1$. For any rational approximation $A$ in the original units, let $Y_A=b^n A$, $p_A=\lfloor Y_A\rfloor$ and $r_A=X-Y_A$. A scaled rational approximation given directly can serve as $Y_A$. The next $L$ digits start at fractional digit $n+1$. Their integer value is $\lfloor b^L u\rfloor$, with terminating expansions at radix rationals.

**Theorem 1 (crossing with signed errors).** For $r_i=h_i+s_i$, $h_i=\lfloor r_i\rfloor$, $0\le s_i<1$,

$$
p_B-p_A=h_A-h_B+\mathbf1_{\{u<s_A\}}-\mathbf1_{\{u<s_B\}}.
$$

Indeed $\lfloor P+u-r_i\rfloor=P-h_i-\mathbf1_{\{u<s_i\}}$. Equivalently for $r_B\le r_A$, the difference counts all integers in $(u-r_A,u-r_B]$. Interchanging $A,B$ negates the count. This works for upper or straddling approximants and arbitrary real errors. A signed pair of errors in $(-1,1)$ can have prefix difference **two**. For instance $u=1/2$, $r_A=3/4$, $r_B=-3/4$ give floors $P-1$ and $P+1$.

For $0\le r_B\le r_A\le1$ the formula becomes

$$
p_B-p_A=\mathbf1_{[r_B,r_A)}(u).
$$

The lower endpoint is included even when $u=r_B=0$. At $r_A=r_B$ the interval is empty. Ordering the rational approximants orders the errors in reverse, even when their tail enclosures overlap. If independent certified bounds are $\ell_i\le r_i\le h'_i$, a crossing places $u$ in $[\ell_B,h'_A)$, and every $u\in[h'_B,\ell_A)$ forces a crossing (an inverted interval is empty). In particular a crossing certifies a word $w$ whenever its outer interval is contained in the cylinder $[w/b^L,(w+1)/b^L)$. Equality of the two floors generally leaves a union of two intervals. Taking counts on any set of shifts preserves both inclusions.

The test itself needs no value of $x$. For $Y_A=p/q\le Y_B=s/t$ in lowest terms with $q,t>0$ and $\Delta=(sq-pt)/(qt)<1$, the crossing is equivalent to

$$
t(p\bmod q)+(sq-pt)\ \ge\ qt.
$$

It follows by testing $\{Y_A\}+\Delta\ge1$. The identity $\{Y_B\}=\{\{Y_A\}+\Delta\}$ gives the dependence between the two phases explicitly.

At successive shifts set $c_i(n)=P_n-p_i(n)$, $v_i(n)=p_i(n+1)-b p_i(n)$ and $d_{n+1}=P_{n+1}-bP_n$. Then

$$
v_i(n)=d_{n+1}+b\,c_i(n)-c_i(n+1).
$$

Thus every path uses the same digit at a given shift. With ordered unit lower errors the pair $(c_A,c_B)$ is one of $(0,0),(1,0),(1,1)$, and $c_A-c_B=p_B-p_A$. An arbitrary concatenation of locally legal states still needs a common real satisfying the error inequalities. The finite enumeration below enforces that requirement.

## C4. What an ordered error ladder measures

**Theorem 2 (finite partition and discrepancy).** Suppose $0=r_0(n)\le r_1(n)\le\cdots\le r_k(n)\le r_{k+1}(n)=1$, and $p_i(n)=\lfloor b^nx-r_i(n)\rfloor$. Then $p_i(n)-p_{i+1}(n)$ is the indicator of cell $[r_i(n),r_{i+1}(n))$. Exactly one difference equals one. This follows from Theorem 1 or by telescoping, since $p_0=P_n$ and $p_{k+1}=P_n-1$. The two endpoint prefixes are ideal anchors. A rational computation must supply them or account for the missing exterior information.

Let the fixed target grid be $0=t_0<\cdots<t_{k+1}=1$ with mesh $h$. Suppose $|r_i(n)-t_i|\le e$ on a sample of $N$ shifts with empirical orbit measure $\nu$. Write $F(t)=\nu([0,t))$, $C_i=N^{-1}\sum_n\mathbf1_{\{u_n<r_i(n)\}}$, and $E=\max_i(C_i-t_i)-\min_i(C_i-t_i)$. The anchored differences supply the $C_i$ by summing cells. The extreme discrepancy $D=\sup_{a<b}|\nu([a,b))-(b-a)|$ satisfies

$$
\max(0,E-2e)\ \le D\ \le\ \min(1,E+2(h+e)).
$$

For the proof write $G(t)=F(t)-t$. Then $D=\sup G-\inf G$, including one-sided limiting values as needed. Monotonicity gives $F(\max(0,t_i-e))\le C_i\le F(\min(1,t_i+e))$. Hence $C_i-t_i$ is between $\inf G-e$ and $\sup G+e$. Conversely bracket each $t$ by grid thresholds beyond $t-e$ and $t+e$, using the exact anchors at 0 and 1 when near the extremes. This bounds $G(t)$ between $\min_i(C_i-t_i)-h-e$ and $\max_i(C_i-t_i)+h+e$. Subtract the bounds. In particular the error from an exact finite grid is at most $2h$. If calibration fails on at most a fraction $\eta$ of shifts, replacing their thresholds by the target grid changes each $C_i$ by at most $\eta$, adding $2\eta$ to each error allowance.

The observed fringe counts give a second error bound. The fixed and moving tests at $t_i$ can differ only when $u_n\in[t_i-e,t_i+e)$, clipped to the domain. A cell has at most the sum of the two endpoint-fringe masses as its count error. For $e_n\to0$, on a subsequence where $\nu_N$ converges weakly on $[0,1]$ to $\mu$, every limit of an interior $C_i$ belongs to $[\mu([0,t_i)),\mu([0,t_i])]$. Apply the preceding squeeze first with any fixed positive neighborhood and then shrink through continuity points. The compact interval convention allows a weak atom at 1 from points approaching 1. The exact anchors still have counts 0 and 1. At an interior atom one cannot discard the fringe: in base 3, $x=1/2$ has constant phase $1/2$. The rational errors $1/2\pm2^{-n-2}$ give opposite tests at **every** shift despite tending to the same threshold.

Without either endpoint prefix, adjacent rational differences identify the inner cells. They leave the split of the residual mass $R=1-\sum_{i=1}^{k-1}(C_{i+1}-C_i)$ between the outer cells unknown. For a conservative upper bound put $C_1=z$, propagate the inner differences, and append fixed counts 0 and 1. Take the larger value of $E(z)$ at $z=0$ and $z=R$ in the displayed upper bound. The range of affine functions is convex, so its maximum on that segment occurs at an endpoint. For an exact pointwise example in base 3, retaining only the inner cell $[1/4,1/2)$ gives the same zero count for constant phases 0 and $1/2$.

Along a sequence of grids with $h\to0$, errors $e\to0$ and discrepancy of the observed cumulative counts $E\to0$ force uniform distribution. The same holds by first taking long-sample limits for each fixed grid and then refining. For unanchored grids whose inner cell frequencies tend to their lengths, the two outer cells together carry asymptotically at most $2h$, so the missing split vanishes on refinement. Conversely uniformly distributed orbit points give the expected counts for every fixed grid with vanishing calibration error by the fringe bound. In base $b$ this is the usual orbit criterion for normality. An arithmetic proof still needs estimates of the crossing counts.

## C2. Six rational paths to the same logarithm

All scales here are binary. Each finite experiment reports the rational approximation $Y$ and an independently justified interval for $2^n\ln2-Y$. The proof of equality comes from the analytic identities below. Agreement of computed digits plays no role in it. Write $L_j=\mathrm{lcm}(1,\ldots,j)$ with $L_0=1$.

1. **Taylor.** Integrating the geometric series for $1/(2-t)$ gives $\ln2=\sum_{j\ge1}1/(j2^j)$. Retain $m$ terms $S_m$. With $a=1/((m+1)2^{m+1})$, the next term, the remainder $R_m$ satisfies
   $$
   L_m^*=\frac{2^{-m}}{m+2}\ \le R_m=2^{-m}\sum_{j\ge1}\frac{2^{-j}}{m+j}< U_m=\frac{2^{-m}}{m+1}=2a .
   $$
   The lower bound follows from convexity of $1/t$ and $\sum j2^{-j}=2$. The scaled prefix has denominator dividing $2^{\max(0,m-n)}L_m$. Each odd prime $m/2<p\le m$ survives through the unique term $j=p$. The unshifted numerator obeys the finite sum above, or equivalently $2^{m+1}S_{m+1}=2(2^mS_m)+1/(m+1)$.
2. **Atanh.** Integrating $2/(1-t^2)$ from $0$ to $1/3$ gives $\log((1+1/3)/(1-1/3))=\ln2$. Its $m$-term sum adds $a=2/((2m+1)3^{2m+1})$ at the next step. The remainder lies in $[a,9a/8]$ because successive ratios are less than $1/9$. For $m\ge1$ the denominator divides $3^{2m-1}\mathrm{lcm}(1,3,\ldots,2m-1)$. Each odd prime $p\ne3$ with $(2m-1)/3<p\le2m-1$ occurs in just one odd denominator. Multiplication by $2^n$ preserves this pole. Both Taylor and atanh choose the **first** stage with $2^nU_m\le1$ for the natural comparison.
3. **CC-01.** The equality is $2\log(4/3)+\log(9/8)=\ln2$. Its series is $\sum_{j\ge1}(2\cdot4^{-j}-(-1/8)^j)/j$. Retain binary exponents at most $n$ in each stride and multiply by $2^n$. Equivalently the term at exponent $k$ is $W_k/(k2^k)$ with $W_k=4\mathbf1_{2\mid k}-3(-1)^{k/3}\mathbf1_{3\mid k}$ (the second term is evaluated only at multiples of 3). The weights on residues $0,1,2,3,4,5\bmod6$ are $1,0,4,3,4,0$. Thus $Y_{n+1}=2Y_n+W_{n+1}/(n+1)$ and $0\le2^n\ln2-Y_n\le4/(n+1)$. The shifted denominator divides $L_{\lfloor n/2\rfloor}$, and every odd prime $2p\le n<3p$ survives. [Lean statement, tail and survival proofs](../../NormalityChecker/StridedLogarithm.lean)
4. **GF-60 fixed polynomial.** For $P(a)=2^k$, $\|P\|_{[0,1]}<2^k$, let $Q=(2^k-P)/(a-t)$. The term at stage $j$ is $2^{-k(j+1)}\int_0^1 QP^j\,dt$ (monomials integrate to $1/(i+1)$). The finite geometric identity leaves the exact remainder $\int_0^1(P/2^k)^m\,dt/(a-t)$. For $a=2$ the sum is $\ln2$. The test uses $P=t(t-1)$, $k=1$, $Q=1+t$, and $\|P/2\|=1/8$. Choose the first **even** $m\ge0$ with $2^n(1/8)^m\le1$. The scaled remainder then lies in $[0,2^n(1/8)^m]$. Odd truncations lie above the limit. If $d=\deg P$, the shifted denominator divides $2^{\max(0,km-n)}L_{dm}$. GF-60 proves a quiet-band pole for $p>3$, $(2m-1)/3<p\le m$. [GF-60, §§2–3](../phase27/classical-expansion-discovery.md)
5. **GF-60 fixed multipole.** Add the pole integrals for $a=3,4$, whose values $\log(3/2)$ and $\log(4/3)$ sum to $\ln2$. The degree-two signed-greedy polynomials (in order of increasing powers) are $(8,-32,24)$ at $a=3$, $k=7$, and $(0,-32,40)$ at $a=4$, $k=9$. Their shifted-Chebyshev coefficient absolute sums bound their sup norms by 8 and 10, respectively. Use the same moment formula per pole. At each pole take the first even $m_i$ with $2^n s_i^{m_i}\le1$, where $s_i$ is its norm bound divided by $2^{k_i}$. The sum has nonnegative scaled error at most $2^n\max_i s_i^{m_i}$ since the two positive integrals sum to $\ln2<1$. The combined denominator divides $2^{\max_i(0,k_im_i-n)}L_{\max_i d_im_i}$. GF-72's simultaneous quiet-band theorem gives surviving primes for fixed nonzero multipole sums under its linear truncation schedules. Individual prime-survival conclusions need not persist under addition without this extra argument. [GF-72, Theorem D1.3](../phase28/classical-expansion-exploitation.md)
6. **GF-72 shifted adaptive approximant.** At shift $n$ use $A=\max(2,\lfloor\sqrt n\rfloor)$ and poles $A+1,\ldots,2A$. Their integrals telescope to $\log(2A/A)=\ln2$. In D2.2 take the least $J\ge1$ with $(4A)^{J+1}\ge 2^{k+2}$ for $k=n+\lceil\log_2(4A(J+1)(n+1))\rceil$. For each pole choose the least $J_a\ge1$ with $T_{J_a+1}(2a-1)>2^{k+1}$. Expand $2^k$ by signed greedy division in the $T_j(2a-1)$ and use those integer coefficients on $T_j(2t-1)$ to obtain $P_a$. Here $M_a=1$. The actual shifted rational is $Y_n=2^{n-k}\sum_a\int_0^1(2^k-P_a(t))/(a-t)\,dt$. It has denominator dividing $2^{k-n}L_{\max J_a}$. Since $\max\|P_a\|\le4A(J+1)$, its **signed** error has absolute value $<1/(n+1)$. For the lower-prefix comparison use $Y_n-1/(n+1)$ with scaled error in $[0,2/(n+1)]$. This explicitly changes its denominator by at most a factor $n+1$. The polynomial-time construction gives $\log\operatorname{den}(Y_n)=O(n/\log n)$. Its clearing estimate gives no reduced-denominator lower bound or cross-shift congruence. [GF-72, Theorems D2.2–D2.3](../phase28/classical-expansion-exploitation.md)

The signed and lower versions of each comparison follow from Theorem 1. Even truncations and the GF-72 offset above make all six tested errors lie in $[0,1]$ on the reported window, so every unsigned prefix difference is at most one. Separate prime information cannot force the integer crossing test. For example set $x=0$ and choose scaled errors $\lfloor0.78p\rfloor/p$ and $\lceil0.71q\rceil/q$ at arbitrarily large distinct primes $p,q$. These rational lower frontiers have separate uncancelled primes and a positive error gap, yet both floors are always $-1$. This countermodel concerns prime support and gap size. Applying CRT to the actual numerators requires information about their **ordered residues** on the actual sequence of shifts.

## C3. A lower bound on actual logarithm disagreements

**Theorem 3 (fixed subdivisions of Taylor versus CC-01).** Split Taylor term $a=1/((m+1)2^{m+1})$ into $q_m$ identical rational summands. At the stage $S_m+ja/q_m$, $0\le j<q_m$, choose the first stage whose upper error $U_{m,j}=U_m-ja/q_m$ satisfies $2^nU_{m,j}\le1$. Let $p_T(n)$ be the resulting scaled floor and $p_C(n)$ the CC-01 floor.

- For $q_m=4$, every sufficiently late shift whose next two bits differ has $p_C(n)-p_T(n)=1$. The number of disagreements before $N$ is at least $\lfloor\log_{34}N\rfloor-O(1)$.
- For $q_m=m+1$, let $H(N)=\sum_{n_0\le n<N}(p_C(n)-p_T(n))$ with any sufficiently large fixed $n_0$. Then
  $$
  \liminf_{N\to\infty}\frac{H(N)}{(\log_2 N)^2}\ \ge\ \frac1{2\log_2 34}.
  $$

Both are fixed positive rational series summing to $\ln2$. The stopping rule only reads terms and rational error bounds. The arithmetic conclusion counts comparisons of two rational sums. It inherits a transition theorem for the limit and yields no improvement in the known intrinsic transition lower bound.

*Proof.* At a chosen stage the previous upper bound exceeds $2^{-n}$. For $q_m=4$ and $j=1,2,3$, the ratio of the lower bound $L_m^*-ja/4$ to the previous upper bound is
$$
\frac{(m+1)/(m+2)-j/8}{1-(j-1)/8}.
$$
For $j=0$ the ratio is $4m/(5(m+2))$, using the preceding term's last subdivision. For $m\ge32$ all four ratios exceed $3/4$. Thus $3/4<r_T\le1$, whereas $r_C\le4/(n+1)\le1/4$ for $n\ge15$. Binary transitions have $u_n\in[1/4,3/4)$, entirely inside the crossing band. CC-05 supplies the count. [Kernel-verified window and logarithmic count](../../NormalityChecker/LogTwoTransitions.lean)

For growing subdivisions, $U_{m,j}\ge U_m/2$ implies $m>n/2$ for all sufficiently large $n$, since $2^{n/2}>n+2$. For $j>0$, the difference between the previous upper bound and the present lower bound is $a/q_m+U_m/(m+2)$. Since $2^nU_m\le2$, this gives
$$
r_T>1-\frac1{m+1}-\frac2{m+2}>1-\frac6n.
$$
For $j=0$, the previous upper bound is $2^{-m}(1+1/m)/m$. The ratio of $L_m^*$ to this bound is $m/((m+2)(1+1/m))>1-3/m$, with the same conclusion. Thus every $u_n\in[6/n,1-6/n)$ gives a crossing.

For each sufficiently large $s=68^k$, CC-05 supplies a transition $t\in[s,34s)$. Write $\|z\|$ for distance to the nearest integer. Since $\|2^tx\|\ge1/4$ and $\|2^jz\|\le2^j\|z\|$, for $0\le j\le\lfloor\log_2(s/64)\rfloor$ the point $u_{t-j}$ has distance at least $2^{-j-2}\ge16/s$ from both endpoints. Also $t-j\ge s/2$, so this exceeds $6/(t-j)$. All these shifts contribute, inside disjoint shells $[s/2,34s)$. Summing $1+\lfloor\log_2(s/64)\rfloor$ over $34\cdot68^k\le N$ proves the coefficient. The square-logarithmic mechanism is related to the earlier intrinsic discrepancy-gap proof. [CC-19](../phase13/logarithm-transitions.md)

**Sharpness given just the window and calibration estimates.** Let $S=\sum_{j\ge0}2^{-2^j}$, let $S_{\le2n}$ retain exponents at most $2n$, and take rational scaled frontiers $Y_B=2^n S_{\le2n}-2/n$ and $Y_A=2^n S_{\le2n}-1+2/n$. The remaining scaled tail is in $(0,2^{-n})$. Hence eventually $2/n<r_B<4/n$ and $1-6/n<r_A<1$. The separated ones give a transition in every sufficiently late $[s,34s)$. If $e$ is the least power of two strictly larger than $n$, then $u_n<2^{n-e+1}$. Every crossing requires $u_n\ge r_B>2/n$, so $e-n<\log_2 n$. There are $O(\log N)$ possible exponents $e\le N+\log_2 N$ and $O(\log N)$ eligible shifts per exponent. The preceding lower-bound proof applies verbatim and this upper bound gives order exactly $(\log N)^2$. A better lower order for the logarithm pair must use additional information about its orbit or its arithmetic paths.

**The original Taylor–atanh experiment.** On $2048\le n<4096$ the natural cutoffs $2^nU_m\le1$ give 742 unequal prefixes. In order of atanh minus Taylor equal to $-1,0,+1$ the counts are $(63,1306,679)$. The decoder's stricter cutoffs $2^nU_m\le1/2$ give **386**, with counts $(37,1662,349)$. At separately chosen $2^{-20}$-scale stages both paths certify the identical quadrant at all 2,048 shifts, with counts $(510,530,529,479)$. Distinct coarse floors and identical tight enclosures are compatible. Theorem 3 concerns different pairs and clocks. Neither prime support nor its proof supplies an asymptotic lower count for the original Taylor–atanh pair. [Original probe](../../scripts/phase29_convergence_dynamics_probe.py)

**Sharp coefficient for the local hypotheses.** In the shell argument just given, replace 68 by any real $\lambda>34$ and start at $s_k=\lceil\lambda^k\rceil$. The gap $s_{k+1}-34s_k$ eventually exceeds the entire $O(\log s_{k+1})$ backward reach of the next packet. Summing disjoint completed packets gives a liminf of at least $1/(2\log_2\lambda)$; let $\lambda$ decrease to 34. Conversely use exponents $e_j=34^j$ in the same sparse construction. Every interval $[s,34s)$ contains a transition: for $e_j\le s<e_{j+1}$ it contains $e_{j+1}-1$. The truncated phase for $e_{j-1}\le n<e_j$ is zero if $e_j>2n$, and otherwise $2^{n-e_j}$. The crossing test at $n=e_j-h$ is $2^{h+1}\le e_j-h$, giving $\log_2 e_j+O(1)$ crossings per gap. Summation gives limiting coefficient $1/(2\log_2 34)$ for the control. Sharpness concerns the transition-window and error-margin information. The actual Taylor–CC-01 count could grow faster. [Independent derivation](reviews/log-two-coupling.md)

**Decimal seven.** Work at the decimal shift $10^n$ even when the summands use another radix. Suppose lower rational sums $P_n,Q_n$ approximate $\pi$ with separately certified scaled errors in $[0,1/100]$. Use the scaled rational frontiers $Y_A=10^nP_n-78/100$ and $Y_B=10^nQ_n-71/100$. Then $r_A\in[.78,.79]$ and $r_B\in[.71,.72]$. Every crossing certifies digit $n+1$ is 7, and $u_n\in[.72,.78)$ suffices for a crossing. More generally $0.70\le r_B\le r_A\le0.80$ suffices in the outward direction; inward coverage requires a bound on **both** interior endpoints. The decoder's unit-half hypothesis is incompatible with this decimal target at the same shift. The offsets here are deliberately imposed, so a frequency proof would require new estimates on the rational crossing event.

The test uses the positive base-16 BBP series for $P_n$ and the Machin identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ for $Q_n$. The BBP bracket decomposes into positive decreasing differences of reciprocals, so the first omitted term times $16/15$ bounds the tail. Outward alternating bounds on each signed Machin summand, combined with their signs, give lower and upper rational sums of total width at most $10^{-n}/100$. The Machin identity follows by the tangent addition formula on the principal branch. In the first 40 decimal shifts the calibrated crossing certifies fractional digit 39. Unboundedly many such crossings would prove infinitely many sevens. Their lower density bounds the lower frequency of the digit from below. A finite sample supplies neither estimate.

## C5. Two arithmetic inputs that force an output word

**Theorem 4 (independent modular schedules).** For $c,d\in\{0,1\}$ consider $x=c/3+d/7$. It has two lower-frontier representations. Evaluate the second summand exactly and insert the terms $c\,2^{-2j}$, $j\ge1$, at even shifts. Alternatively evaluate the first summand exactly and insert $d\,2^{-3j}$ at shifts divisible by three. In both cases retain insertions through $n$. The geometric series prove equality without inspecting the expansion of $x$. Put

$$
a_n=c\,2^{n\bmod2},\qquad b_n=d\,2^{n\bmod3}.
$$

The two scaled errors are $a_n/3,b_n/7$. The fractional parts of the corresponding rational prefixes are $b_n/7,a_n/3$ respectively, since the scaled inserted terms are integers. Thus the two observable arithmetic inputs are the mod-3 prefix phase from the second representation and the mod-7 prefix phase from the first. The shared orbit phase is $\{a_n/3+b_n/7\}$. The input data used below consist of the cycles of these phases. Knowing an entire rational approximating sequence of course determines its limit.

In the common finite-state model one coordinate doubles modulo 3 on $\{0,1,2\}$ and the other doubles modulo 7 on $\{0,1,2,4\}$. Every state has exactly one successor and one predecessor. Its twelve states split into four cycles of lengths $1,2,3,6$. Coprimality of periods 2 and 3 gives one six-cycle on all nonzero pairs. The binary word **01111** has cylinder $[15/32,16/32)$. The only point of the grid $j/21$ in this interval is $10/21$, and the congruences $7a+3b\equiv10\bmod21$ force $(a,b)=(1,1)$. The full joint state path therefore gives this word once per six shifts when $c=d=1$.

For the exact word-frequency region, give the four cycles arbitrary nonnegative stationary masses summing to one. Let $s,t$ be the probabilities that respectively $a,b$ are nonzero. Their separate arithmetic laws give $s=1$ and $t=1$ in the control. For arbitrary admissible $s,t$, writing $z$ for joint nonzero mass gives four masses $1-s-t+z,s-z,t-z,z$. Uniformity around each cycle follows from flow balance, hence the full projected interval of word frequencies is

$$
\frac{\max(0,s+t-1)}{6}\ \le f_{01111}\le\frac{\min(s,t)}6 .
$$

Every value in the interval is attained in the stationary model. The dual lower inequality $6f_{01111}\ge s+t-1$ has slack exactly the zero-zero cycle mass. Each separate law permits the full range $[0,1/6]$. Together they give $\{1/6\}$. The explicit separate countermodels are $x=1/3$ and $x=1/7$, which retain the respective nonzero schedule and never visit the cylinder. The finite script enumerates the twelve five-step output paths and passes all eight min/max programs (no marginal, either marginal, both) through the GF-76 rational simplex and independent primal/dual verifier. The extrema above are attained by the actual arithmetic controls. Interior convex mixtures describe stationary measures. [Phase 29 constraint model](../phase29/distributional-constraint-synthesis.md)

Two extensions clarify the source of the gain.

- **Both omitted inputs can stay nonzero.** Take $x=c/7+d/31$ with $c,d\in\{1,3\}$. Use the geometric series with strides 3 and 5 as before. To keep unit lower errors even for coefficient 3, add $\lfloor c\,2^{n\bmod3}/7\rfloor$ to the first scaled prefix, and similarly for $d/31$ in the other path. These are component carries computed by integer division. They leave the prefix phases unchanged. The residues are $a=c2^n\bmod7$ and $b=d2^n\bmod31$. Each nonzero coefficient chooses a three-cycle or five-cycle, with the coefficient-3 cycle disjoint from the coefficient-1 cycle in each modulus. The 60 joint states split into four cycles of length 15. The eight-bit word **00101100** singles out $38/217$ on the $1/217$ grid, because $\lfloor256(38/217)\rfloor=44$ and $1/256<1/217$. Reducing $31a+7b\equiv38\bmod217$ gives $(a,b)=(1,1)$. The control $(1,1)$ has frequency $1/15$. Both $(1,3)$ and $(3,1)$ have frequency zero, genuine varying arithmetic phases on both paths, and the required single marginal in each case.
- **Irrational controls and countermodels.** Add $S=\sum_{j\ge0}2^{-2^j}$ to any of the first four controls. Its isolated ones and unbounded intervening gaps make $S$ irrational. Add the finite common prefix of $S$ through exponent $n+10$ to both rational frontiers. Its remaining scaled error is less than $2^{-10}$, so both frontiers still have unit lower errors. Subtracting this known common prefix recovers the same two modular inputs. Except when an exponent lies in $(n,n+10]$, the scaled common prefix is integral and the extra fractional displacement is less than $2^{-10}$. Every point of the $1/21$ grid has distance at least $1/(21\cdot32)>2^{-10}$ from the two word endpoints, including circular distance. At most $10(1+\lfloor\log_2(N+10)\rfloor)$ shifts $n<N$ are exceptional. The word count therefore differs from the rational count by $O(\log N)$. The irrational $S+10/21$ has limiting frequency exactly $1/6$. The numbers $S+1/3$ and $S+1/7$ have limiting frequency zero. All three input series, including the exceptional positions, are specified without reference to digits of the final number.

**An exact zero-gain example.** Replace each term $t_m$ of a convergent rational series by the two terms $t_m/3$ and $2t_m/3$. At every originally observed term boundary both rational sums and certified tails coincide. Sampling both processes only at these boundaries duplicates each constraint, all corrections, and every feasible word-frequency region. Observing the intermediate stages changes the observation rule, as Theorem 3 illustrates.

### Exact paths for every logarithm pair

For each shift $n$ and representation $i$, suppose the scaled rational enclosure of $2^n x$ is $[l_{i,n},h_{i,n}]$. For any finite set of observations intersect $[2^{-n}l_{i,n},2^{-n}h_{i,n}]$ over all indices to get $[l,h]$. To enumerate two-bit words starting at shifts $s,\ldots,t$, enumerate **all** integers

$$
\lfloor 2^{t+2}l\rfloor\ \le k\le\ \lfloor2^{t+2}h\rfloor.
$$

Every such integer is realized by a point of the closed intersection. Right shifts of $k$ give all prefixes, hence all correction vectors and all overlapping two-bit histograms in that finite observation model. Conversely any feasible real gives one of these integers. A priori closed analytic enclosures can admit an endpoint excluded by a sharper theorem. This enumeration describes the information in the specified enclosures. The script checks the common-digit innovation identity on every enumerated path and verifies that each paired path projects into both single-path sets.

The following finite counts use $32\le n<96$. Each cell gives *unequal prefixes / number of feasible paths / possible number of 01 starts*. Path counts add the alternatives in sixteen separate four-start windows. The minimum and maximum 01 counts add the corresponding extrema, allowing different choices between windows. Consecutive five-bit windows share one endpoint bit. The whole-window calculation below enforces this consistency. Labels T, H, C, P, M, Y denote Taylor, atanh, CC-01, the single kernel, the fixed multipole, and the lower version of GF-72 in the six definitions above.

| Pair with | T | H | C | P | M | Y |
|---|---|---|---|---|---|---|
| T | – / 18 / 14 | 28 / 16 / 14 | 37 / 17 / 14 | 36 / 18 / 14 | 40 / 18 / 14 | 37 / 18 / 14 |
| H | | – / 18 / 14–15 | 13 / 18 / 14–15 | 12 / 18 / 14–15 | 16 / 16 / 14 | 13 / 18 / 14–15 |
| C | | | – / 19 / 14–15 | 1 / 19 / 14–15 | 3 / 17 / 14 | 0 / 19 / 14–15 |
| P | | | | – / 32 / 11–16 | 4 / 24 / 13–16 | 1 / 20 / 14–15 |
| M | | | | | – / 36 / 13–20 | 3 / 18 / 14 |
| Y | | | | | | – / 20 / 14–15 |

For a single real across all shifts, the script prints the exact set of histograms in order $(00,01,10,11)$ for all 21 rows. For example, H alone permits $(10,15,15,24)$ and $(13,14,15,22)$. M alone permits $(11,15,16,22)$, $(12,15,15,22)$ and $(13,14,15,22)$. Together H and M force **$(13,14,15,22)$**. This is a strict finite gain over both individual enclosures. C and Y retain both of H's listed histograms even when imposed together. The four-piece Taylor and CC-01 pair has 49 disagreements at the 56 shifts $40\le n<96$, which include all 25 transitions. The growing-subdivision pair has 52 disagreements on those shifts. On the original 2,048-shift probe window it has 2,045 disagreements, including all 1,059 transitions.

Run `python -B scripts/phase30_coupled_frontiers.py` for all paths, counts, and checks. The script executes **55,234** direct exact checks, on Windows and Hail, in addition to the assertions in the imported kernel and LP routines. These include 23,853 signed grid identities, 8,238 common-digit innovation checks, and all 15 logarithm pairs. The classical estimates that would change a benchmark are a lower count of crossings inside a **fixed target word** tending to infinity, or a suitable uniform positive proportion. The shrinking-margin square-logarithmic theorem concerns a widening interval and supplies neither estimate. [Exact computation](../../scripts/phase30_coupled_frontiers.py)
