# Binary Taylor innovations of ln 2

The rational arithmetic of the Taylor sums gives a three-symbol sequence. At the offset-two frontier, positive lower density of the symbol 0 is **equivalent** to strict upper binary discrepancy below one. Lower density $10^{-4}$ of the union of symbols 0 and 2, or $1/20000$ of the symbol 2 alone, suffices for $D^+\le0.9999$. Binary normality of the neutral/nonneutral indicator is equivalent to binary normality of the limit. The crossing proportion would oscillate under normality. If it converges at offset two, then $D^+\ge19/34560$.

**Evidence.** The transfers, calibrations and equivalence below have paper proofs. The predictions for the actual arithmetic counts under normality are conditional. The finite counts at the end use rational arithmetic. A positive lower density for either arithmetic escape criterion at the prescribed initial state of $\ln 2$ remains open. The established binary transition inequality is kernel-verified. [CC-04 and the Phase 29 frontier](../phase29/challenge-packets/02-ln2-global-coupling.md) · [Denominator results](../classical-approximants.md) · [Exact replay](../../scripts/phase30_log_two_innovations.py)

## 1. Tail calibration at every fixed offset

Write $x=\ln2$, $S_m=\sum_{i=1}^m2^{-i}/i$, $T_m=x-S_m$, $k=\lfloor\log_2 n\rfloor$, $B=2^k$, $u=n/B$, $m=m_r(n)=n-k+r$, $A=2^{-r}$ and $R_n=2^nT_m$. We use $n\ge1$ with $m\ge0$. A word starting at shift $n$ begins with digit $d_{n+1}$.

Let $J$ have probabilities $\Pr(J=j)=2^{-j}$, $j\ge1$. Its mean is 2 and its variance is 2. Then $R_n=AB\,\mathbb E[1/(m+J)]$. In particular

$$
\frac{AB}{m+2}< R_n < \frac{AB}{m+1},\qquad
0<R_n-\frac{AB}{m+2}\le \frac{2AB}{(m+2)^2(m+1)} .
$$

The first bounds follow from strict Jensen and the positive mass on $J>1$. For the remainder expand $1/(m+j)$ exactly as $1/(m+2)-(j-2)/(m+2)^2+(j-2)^2/((m+2)^2(m+j))$. Thus at all admissible $n$,

$$
\left|R_n-\frac A u\right|
\le \frac A u\,\frac{\max(|k-r-2|,|k-r-1|)}{m+1}.
$$

For every fixed integer $r$, $n\ge\max(16,4(|r|+1))$ ensures $k\le n/4,\ m+1\ge n/2$. The error is at most $2A(k+|r|+2)/n$, uniformly over the whole block and its partial prefixes.

Two useful calibrations are

$$
\begin{array}{ll}
r=1,\ n\ge4: & 1/4<R_n<4/7,\\
r=2,\ n\ge8: & 1/8<R_n<4/15.
\end{array}
$$

For the lower bounds insert $n\le2B-1$ in $AB/(n-k+r+2)$. For the upper bounds maximize $AB/(n-k+r+1)$ first at $n=B$. The ratios $(k-r-1)/2^k$ attain their maxima at $k=r+2,r+3$. Offset 3 likewise gives $R_n>1/16$ for $n\ge16$. For every fixed $r\ge1$, $k\ge r+1$ ensures $R_n>A/2$ and $R_n<b_n\le A/(1-2^{-r-2})<1$, with $b_n=AB/(m+1)$. The limiting range of offset $r$ over late blocks has closure $[A/2,A]$.

## 2. Exact orbit, denominators and the three symbols

Set $P_n=\lfloor2^n S_m\rfloor,\ \theta_n=\{2^nS_m\},\ y_n=\{2^nx\}$. Write $b_n=AB/(m+1)$ and let $\beta_n=b_n$ if $n+1\ne2B$, zero otherwise. Inside a block $m_r(n+1)=m+1$. At the last index it equals $m$, including when computing the innovation across that boundary. Direct multiplication gives

$$
a_n=P_{n+1}-2P_n=\lfloor2\theta_n+\beta_n\rfloor,\quad
\theta_{n+1}=\{2\theta_n+\beta_n\},\quad
R_{n+1}=2R_n-\beta_n,\quad y_n=\{\theta_n+R_n\}.
$$

At offsets 1 and 2 the upper calibration proof gives $0\le\beta_n<1$ throughout its stated range. The alphabet is $\{0,1,2\}$. For other offsets the recurrence is exact wherever defined, with its actual alphabet. In particular negative offsets need not be calibrated. On an interior step $b_n-b_{n+1}=AB/((m+1)(m+2))$ when the next step is also interior. The state at the boundary is the ordinary double of the preceding rational state.

**Denominator and local update.** Put $L_m=\mathrm{lcm}(1,\ldots,m)$ with $L_0=1$ and $H_m=\sum_{i\le m}(L_m/i)2^{m-i}$. Take $Q=2^{(m-n)_+}L_m,\ V=2^{(n-m)_+}H_m$, where $z_+=\max(z,0)$. The reduced denominator of $\theta_n$ is exactly $Q/\gcd(Q,V)$. Its numerator is $(V\bmod Q)/\gcd(Q,V)$. For example, on an interior step write $2\theta_n$ and $\beta_n$ over their reduced denominators. At a prime $p$, unequal pole orders (positive denominator valuations) leave the larger pole intact. At equal positive order $h$, add their residues after multiplication by $p^h$ in the local ring. A sum that is a unit retains the pole. Its valuation $j>0$ reduces the order to $\max(0,h-j)$. Subtracting the integral innovation preserves all poles. At a held step, doubling removes one factor of 2 from an even reduced denominator and preserves the odd part.

There is also a closed check for every odd prime $p\le m$. Set $e=\lfloor\log_p m\rfloor,\ t=\lfloor m/p^e\rfloor<p$. Then

$$
p^e\theta_n\equiv 2^n\sum_{s=1}^{t}\frac{2^{-s}}s\pmod p .
$$

Only indices $i=s p^e$ can contribute, and $2^{p^e}\equiv2\bmod p$. Thus full denominator order $e$ survives exactly when $p$ does not divide the reduced numerator of $S_t$. The known log-denominator rate for the ordinary BBP state $2^mS_m$ transfers to $\theta_n$, since the power-of-two adjustment changes its log denominator by at most $|n-m|\log2$. Hence $\log\mathrm{den}(\theta_n)/n\to1$. [BBP denominator theorem](../classical-approximants.md)

At offset 2 the **entire dyadic denominator** has a particularly short description. For $k\ge4$ its order is 2 at $n=B+k-2$, 1 at $B+k-1$ and $3B/2+k-2$, and 0 elsewhere in the block. Indeed a term can have a dyadic pole only when $v_2(i)>n-i\ge k-2$, so $i$ must be a multiple of $B/2$. The term $i=B/2$ or smaller is too far away. The candidates $B,3B/2$ give precisely the displayed sites, each with a unique pole. More generally for fixed positive $r$, large $k$ requires $2^{k-r+1}\mid i$ and $k-r\le n-i<k$. The candidate neighborhoods eventually separate. This gives $O(r2^r)$ even-denominator sites per block. For $r\le0$ there are none for large $k$.

**The real intervals behind the rational symbols.** For $0<R_n,R_{n+1}<1,\ 0\le\beta_n\le1$, put $s=R_{n+1}/2$. Then $s\le R_n\le s+1/2$. Directly substituting $\theta_n=\{y_n-R_n\}$ gives the half-open partition

$$
\begin{aligned}
a_n=2 &\iff y_n\in[s,R_n),\\
a_n=0 &\iff y_n\in[R_n,s+1/2),\\
a_n\ne1 &\iff y_n\in[s,s+1/2).
\end{aligned}
$$

In particular the nonneutral set has phase length exactly $1/2$ for every step, including a held step, where the symbol-2 interval is empty. In terms of the correction state $c_n=\lfloor2^nx\rfloor-P_n=\mathbf1_{y_n<R_n}$,

$$
a_n=2c_n+d_{n+1}-c_{n+1}.
$$

**Fourier comparison.** For any fixed nonzero integer $h$, with $e(t)=\exp(2\pi it)$, $e(h\theta_n)=e(hy_n)e(-hR_n)$. The total variation of the last factor on a calibrated block is at most $2\pi|h|$, since $R_n$ decreases there. If either sequence of characters has prefix sums $o(N)$, summation by parts on $[B,M)$, $B\le M\le2B$, bounds the other sum there by $(1+2\pi|h|)o(B)$, uniformly in $M$. Geometric summation over the completed blocks and the last partial block gives $o(N)$. This works in both directions, hence the rational phases are uniformly distributed exactly when $x$ is binary normal. It gives no cancellation estimate at the specific Taylor initial state.

## 3. Nonneutral events and discrepancy

Consider any binary lower frontier $P_n=\lfloor2^n x-R_n\rfloor$ with $\eta\le R_n\le1-\eta$ eventually. For $y_n<\eta/2$, $d_{n+1}=0$ and $c_n=c_{n+1}=1$. For $y_n>1-\eta/2$, $d_{n+1}=1$ and $c_n=c_{n+1}=0$. In either case $a_n=1$, independently of any forcing hypothesis. Thus a nonneutral event marks a separated pair, with circular distance $d(y_n,y_{n+1})=\|y_n\|\ge\delta=\eta/2$.

Let $p$ be the lower density of marks with $\|y_n\|\ge\delta$. For an arc $I$ of length at least $\delta$ its excess is at most $1-\delta$. In a shorter arc a marked pair cannot have both endpoints inside. If $M$ marks occur before $N$, at least $(M-1)/2$ of the first $N$ points lie outside $I$, since one exterior point meets at most two pairs. Discarding a fixed initial segment costs $O(1/N)$. Apply the same excess argument to the complementary circular arc to bound an interval deficit. This proves

$$
D^+(x;2)\le 1-\min(\delta,p/2).
$$

There is a sharper bound for sparse marks. If an arc of length $\ell<\delta/2$ contains consecutive orbit points $y_j,y_{j+1}$, then $\|y_j\|\le\ell$, and every point in that arc has norm at most $2\ell<\delta$. So the arc contains no marks. Otherwise it contains at most $\lceil N/2\rceil$ of the orbit points. Longer arcs have excess at most $1-\delta/2$. Complementation again covers deficits. Together these bounds give

$$
D^+(x;2)\le 1-\max\{\min(\delta,p/2),\,\min(\delta/2,p)\}.
$$

For offset 2 take $\eta=1/8,\ \delta=1/16$. Thus the proposed $p\ge1/5000$ suffices and even gives $D^+\le0.9998$. Already $p\ge1/10000$ suffices for $0.9999$.

**Counting one rational symbol.** Every occurrence of the true word 01 at $n\ge8$ produces a symbol 0 at $n$ or $n+1$. Indeed $1/4\le y_n<1/2$. If $y_n\ge R_n$ it already gives a 0. Otherwise $1/2\le y_{n+1}<8/15<1/2+1/16$, giving a 0 next. The pairs of candidate indices are disjoint at distinct occurrences of 01. Conversely every nonneutral phase lies in $[1/16,1/2+2/15)$, so its next four bits include a transition. If $\chi$ counts adjacent digit changes, these injections and the alternation of 01 and 10 give, up to absolute endpoint constants,

$$
\chi/2-O(1)\ \le\ \#(a_n=0)\ \le\ \#(a_n\ne1)\ \le\ 3\chi+O(1).
$$

CC-04 therefore gives equivalence of positive lower density in either arithmetic count with $D^+(x;2)<1$, and $D^+\le\max(2/3,1-p/3)$ for the nonneutral count. The kernel-verified transition estimate for $\ln2$ gives $\#(a_n=0)\ge\frac12\lfloor\log_{34}N\rfloor-O(1)$ at the actual frontier. This transfers an existing intrinsic estimate to arithmetic events. The stronger logarithmic coefficients reported at Phase 29 also transfer with the factor $1/2$. [Kernel-verified transition count](../../NormalityChecker/LogTwoTransitions.lean) · [Phase 29 dyadic bounds](../phase29/challenge-packets/02-ln2-global-coupling.md)

The kernel-verified general theorem in GF-84 gives $D^+\le 1-\min(\eta/2,p)$ for lower nonneutral density $p$ under its residual margin. This also gives the offset-two $1/10000$ milestone above. [Lean statement](../../NormalityChecker/ConvergenceDynamics.lean)

## 4. Single-term crossings and their word consequences

Keep the digit position fixed while adding just term $m+1$. The removed scaled tail is $w_n=AB/(2(m+1))=b_n/2$, including at a dyadic boundary. Put $R'_n=2^nT_{m+1}$, the offset-$(r+1)$ error at that same position. When $0<R'_n<R_n<1$,

$$
C_n=\lfloor2^nS_{m+1}\rfloor-\lfloor2^nS_m\rfloor
=\mathbf1_{[R'_n,R_n)}(y_n).
$$

The two floors are consecutive possible integer prefixes. Off a held step $R'_n=R_{n+1}/2$, hence $C_n=\mathbf1_{a_n=2}$. At a held step $a_n=2$ is impossible but $C_n$ still tests the **next term**. There are at most $O(\log N)$ such differences up to $N$. For an actual boundary example, at $n=15,r=3$ the held step and the fixed-position crossing both occur, as the script checks directly from $S_{15},S_{16}$.

For $r=1,2$ large $k$ gives $R'_n>A/4$. Also $R_n\le A$ except possibly when $n<B+k-r-1$, by the upper tail bound. The exceptional heads contain $O((\log N)^2)$ shifts up to $N$. Away from them a crossing therefore certifies a word in the following sets, with the first word starting at the tested shift.

- At offset 1 the interval $[1/8,1/2)$ is the disjoint union of 001 and 01.
- At offset 2 the interval $[1/16,1/4)$ is the disjoint union of 0001 and 001.

If $q=\liminf N^{-1}\sum_{n<N}C_n$, the sum of the indicated word frequencies has lower limit at least $q$. At offset 2 this gives $D^-\ge q-3/16$ by interval excess. There is a stronger transfer to individual words and upper discrepancy. At offset 2, $a_n=2$ is exactly a state exit $c_n=1,\ c_{n+1}=0$, with $d_{n+1}=0$. During a zero run the state cannot enter 1 from 0, since $y_{n+1}=2y_n\ge2R_n\ge R_{n+1}$ if $c_n=0$. Thus each exit lies in a distinct zero run. Outside the exceptional block heads that run contains at least two zeros by the word certificate. Each such completed run supplies one 001, one 100, one 01, one 10 and at least one 00. Clipping the two end runs costs $O(1)$. At offset 1 the same reasoning supplies one 01 and one 10 per crossing outside the exceptional heads, since there $R_n\le1/2$ and the crossing with $a_n=2$ is an exit. The no-entry rule throughout a zero run remains valid even at exceptional sites.

In particular $\liminf\chi/N\ge2q$ at either offset. By CC-04,

$$
D^+(x;2)\le\max(2/3,1-2q).
$$

Lower density $q\ge1/20000$ of **single** next-term crossings suffices for $D^+\le0.9999$. This hypothesis tests rational Taylor floors only. Its linear lower bound for the true sequence is open. The periodic orbit of $1/3$ avoids the entire possible offset-two crossing band $[1/16,4/15)$. The rational lower frontier $S_n=1/3-2^{-n}/4$ has $R_n=\beta_n=1/4$ at every step. Its true bits alternate and its symbol-2 count is zero.

## 5. Normality control on completed and partial blocks

Assume $x$ is binary normal, equivalently $y_n$ is uniformly distributed. Fix $r=1$ or 2. For $B=2^k$ and $1\le v\le2$, the crossing count satisfies

$$
\sum_{B\le n<vB}C_n
=B\,\frac A2\log v+o(B) \qquad\text{uniformly in }v.
$$

Here and below the logarithm without a subscript is natural. The mark is $u=n/B$. The limiting phase interval is $[A/(2u),A/u)$, of length $A/(2u)$. The explicit bounds in §1 approximate its endpoints uniformly. To justify moving the interval, set $E(M)=M D_M(x;2)=o(M)$. For **every** fixed interval $I$ and all integer endpoints $B\le i\le j\le2B$,

$$
\left|\#\{i\le n<j:y_n\in I\}-(j-i)|I|\right|
\le E(i)+E(j)=o(B)
$$

uniformly even on short pieces, with absolute error normalized by $B$. Partition $[1,2]$ into $H$ equal cells. Freeze the interval at a cell endpoint and enlarge or shrink it by $O(1/H)+o_k(1)$ at its two ends. The two fixed test intervals sandwich every true interval in that cell. Empty shrinkages can be taken empty. The preceding prefix estimate applies also to the clipped final cell. The total counting error divided by $B$ is $O(1/H)+o_{k,H}(1)$, including the Riemann-sum error and integer endpoints. Take $k\to\infty$ first, then $H\to\infty$. This proof also works for a union of a fixed finite number of intervals with continuously moving endpoints, or for fixed finite Boolean combinations of such tests and their fixed doubling preimages. Differences between the true and frozen tests lie in the union of small endpoint neighborhoods.

Summing the completed blocks gives $(A/2)(\log2) B+o(B)$ before shift $B$, since the earlier block sizes sum to $B-1$. Geometric summation of the little-oh errors follows by discarding finitely many early blocks and bounding each later error by $\epsilon 2^j$. Along **all** integer endpoints $N=vB$, $1\le v<2$,

$$
\frac1N\sum_{n<N} C_n
=\frac A2\,\frac{\log(2v)}v+o(1).
$$

Thus the completed-block mean and the dyadic-prefix limit are $2^{-r-1}\log2$. The all-prefix lower and upper limits are $2^{-r-1}\log2$ and $2^{-r}/e$. The maximum occurs at $v=e/2$ and the two ends have the same minimum. In particular a claimed single limiting crossing frequency, even with the completed-block constant, would contradict the normality prediction. The fraction of symbols 2 has the same profile. The nonneutral interval has length $1/2$ at each frozen mark, so symbols 1 have frequency $1/2$ and the symbol-0 profile is $1/2$ minus the crossing profile.

The conditional **event** calculation extends to all fixed integer offsets. For any positive increment of scaled size $w_n$, the event of at least one crossing in phase $\theta_n$ has length $\min(1,w_n)$, and is the whole circle when $w_n\ge1$. Rotate by $R_n$ to test the normal phase $y_n$. Both the rotation and increment have uniform block limits $A/u$ and $A/(2u)$. The same grid proof gives the integral of $\min(1,A/(2u))$. For $r\ge-1$ the displayed crossing profile is unchanged. For $r\le-2$ all sufficiently late steps cross unconditionally, since $AB/(2(m+1))>1$ when $k$ is large and $n<2B$. A sufficiently negative offset can skip several integer prefixes in one step.

**A quantitative nonnormality criterion.** At any fixed $r\ge1$, if the rational crossing sequence $C_n$ has a natural density, whatever its value, then

$$
D^+(x;2)\ge\frac{19}{8640}\,2^{-r}.
$$

Indeed, fix $s=1/8$. A convergent prefix proportion gives the same limiting local crossing proportion on each of $[B,(1+s)B)$ and $[(2-s)B,2B)$, by subtracting prefix sums. In the first window the phase intervals all contain $[A/2+\epsilon,A/(1+s)-\epsilon)$ for sufficiently large $B$. In the second they all lie in $[A/4-\epsilon,A/(2-s)+\epsilon)$ for sufficiently small fixed $\epsilon>0$ and large $B$. These claims use §1 alone. Write $D=D^+(x;2)$. For either fixed test interval, subtract its two prefix counts. In the first window the absolute discrepancy cost divided by $B$ is at most $(2+s)(D+o(1))$, and in the second it is at most $(4-s)(D+o(1))$, by the definition of limsup. Comparing the lower estimate for the first count with the upper estimate for the second and letting $\epsilon\downarrow0$ gives

$$
6D\ge sA\left(\frac1{1+s}-\frac1{2-s}-\frac14\right)=\frac{19A}{1440}.
$$

This deduction needs no proposed value of the density. Existence of that density for the actual Taylor sequence remains open.

For a stabilization delay fix an offset $r\ge1$ and let $J_n$ be the first $j\ge0$ for which $\lfloor2^n S_{m+j}\rfloor=\lfloor2^nx\rfloor$. Such a $j$ exists since $x=\ln2$ is irrational and the partial sums increase. For fixed $j$, $J_n>j$ is exactly $y_n<2^n T_{m+j}$. The same proof gives the all-prefix tail profile $A\,2^{-j}\log(2v)/v+o_j(1)$. Subtracting successive tails gives the individual positive-delay profiles. The $j=0$ to $j=1$ difference recovers the single-term count. Summing errors in $j$ would require separate tail control.

### A normality criterion using only the raw innovation bits

Set $h_n=a_n\bmod2$, equal to $\mathbf1_{a_n=1}$ throughout the calibrated range. For every fixed $r\ge1$, binary normality of $x=\ln2$ is equivalent to ordinary binary normality of the infinite bit sequence $h_n$. In particular normality would give frequency $2^{-L}$ for **every** length-$L$ neutral/nonneutral pattern, with all-prefix convergence. This is an arithmetic test of normality. Establishing its input at the prescribed rational orbit remains a classical problem.

**Forward implication.** For any fixed half-circle $[s,s+1/2)$ exactly one of the two preimages of each $z$ under doubling belongs to it (half-open convention). Consequently a uniform phase maps to a fair membership bit and a uniform doubled phase independent of that bit. Applying the inverse-branch calculation $L$ times gives Lebesgue measure $2^{-L}$ to every prescribed length-$L$ membership pattern, even with different deterministic half-circles at successive steps. To transfer this calculation to the actual phases, throw out the $O(L)$ boundary-near shifts per block. The $L$ moving endpoints from §2 differ by $o_{k,L}(1)$ from those at the common frozen mark $u=n/B$. Their preimages under the first $L$ fixed powers of doubling form finitely many intervals. The grid argument above gives $2^{-L}$ times the length of every partial block, with uniform $o_L(B)$ error. Geometric summation gives the claimed all-prefix frequencies.

**Converse.** We give the finite counting argument because the carry comparison uses future digits. Condition on the true length-$L$ digit word starting at $n$, and write $t=y_{n+L}$. For $j=1,\ldots,L$, the phases $y_{n+j}$ equal affine functions $z_j(t)=(b_j+t)/2^{L-j}$, where $b_j$ is the integer encoded by the remaining $L-j$ bits (in particular $z_L=t$). Their slopes are distinct. The identity of §2 gives

$$
h_{n+j-1}=d_{n+j}\ \mathbin{\mathrm{xor}}\ \mathbf1_{z_j(t)<R_{n+j}}.
$$

If all thresholds equal a common real number $s$, the $L$ straight lines $s=z_j(t)$ split the $(t,s)$-plane into at most $K_L=1+L(L+1)/2$ open regions. There are at most this many resulting masks for the given word. Equality gives the same mask as a sufficiently small downward perturbation of $s$.

For fixed $L$, true threshold vectors give one of these common-threshold masks outside a set of shifts of density zero. To see this, omit the $O(L)$ sites per block crossing a boundary. All $R_{n+j}$ then differ from $s_n=A/u$ by at most $\epsilon_k\to0$ uniformly. At the observed $t$, failure to find a common threshold separating true positive comparisons from negative ones requires a positive index $i$ and negative index $j$ with $z_i(t)\ge z_j(t)$. Both ordinates then lie within $\epsilon_k$ of $s_n$. The two lines have distinct slopes, so their intersection ordinate lies within $O_L(\epsilon_k)$ of $s_n$ (allow intersections outside the unit square). There are finitely many intersection ordinates for fixed $L$, even after taking all $2^L$ possible words. The function $A/u$ has derivative of magnitude at least $A/4$ on $[1,2]$, so the proportion of block positions within these neighborhoods tends to zero, with absolute $o_L(B)$ loss on any partial block. Sum over blocks. This argument uses the deterministic mark spacing and does not assume the digits are uniformly distributed.

Choose a uniform index among the first $N$ positions and write $H_N(d^L)$, $H_N(h^L)$ for the Shannon entropies of the two empirical word laws in natural units. Given the true word and an indicator of the exceptional set, the mask has at most $K_L$ choices at ordinary sites and at most $2^L$ choices at exceptional sites. The exceptional indicator has entropy $o_L(1)$, so

$$
H_N(h^L)\le H_N(d^L)+\log K_L+o_L(1).
$$

If $h$ is normal, the left side tends to $L\log2$. Fix $q$ and take $L=mq$. Entropy subadditivity gives $H_N(d^L)\le mH_N(d^q)+o_{m,q}(1)$, since discarding or adding a fixed number of endpoint samples changes the marginal law by $O_{m,q}(1/N)$. Let $N\to\infty$, then $m\to\infty$. It follows that $H_N(d^q)\to q\log2$. On a finite simplex the unique maximizer is the uniform law, so all $q$-bit words achieve their normal frequencies.

## 6. Neutral windows, global coverage and resets

For length $L$ let $F_{n,L}=\sum_{j=0}^{L-1}2^{L-1-j}\beta_{n+j}=2^LR_n-R_{n+L}$. With $0\le\beta_i\le1$, an entire neutral window has the following rational certificate.

$$
a_n=\cdots=a_{n+L-1}=1
\quad\Longleftrightarrow\quad
\frac{2^L-1-F_{n,L}}{2^L}\le\theta_n<
\frac{2^L-F_{n,L}}{2^L}.
$$

Iterate the recurrence. The integer $\lfloor2^L\theta_n+F_{n,L}\rfloor$ equals the weighted innovation sum. If it is $2^L-1$, its odd parity forces the last symbol to equal 1, then division by two forces each predecessor to equal 1. The endpoints lie in $[0,1]$, and the interval length is exactly $2^{-L}$. Adding $R_n$ shows its intrinsic counterpart is the circular interval

$$
[0,2^{-L}R_{n+L})\ \cup\
[1-2^{-L}(1-R_{n+L}),1).
$$

Thus a long neutral window pins the orbit to a narrow neighborhood of the integer. Forward residual neutral lengths can be computed entirely from rational states. Each extra step halves the length of the surviving phase interval. This statement concerns widths. The particular initial state need not split its visits in these proportions.

**A partition bound compatible with GF-81.** Count only marks at which $\|y_n\|\ge\delta$. For an interval of indices $[a,b)$ with $m$ marks, the first mark is at distance $j\le b-a-m$ from $a$ if $m>0$. Doubling gives $\|y_{a+j}\|\le2^j\|y_a\|$. With $K=\log_2(1/(2\delta))\ge0$ this yields

$$
\min\!\left(b-a,\log_2\frac1{2\|y_a\|}\right)
\le b-a-(m-K)_+ .
$$

The empty-mark case follows by clipping. Hence for **every** partition into $s$ intervals ending at $N$, the negative binary logarithm of the GF-81 product is at most $N-M_N+Ks$, where $M_N$ counts all marks before $N$. An omitted initial segment has at least as much length as omitted marks. More sharply, the saved exponent is at least the sum of $(m-K)_+$ over the partition. This gives an independently testable sufficient product bound, e.g. $M_N>(K+1)k_N$ implies product $>2^{-(N-k_N)}$ for all $s\le k_N$. With offset 2, $K=3$. The direct discrepancy and single-symbol bounds above need less counting for the numerical milestone. [GF-81 product and its application](../phase29/classical-targeted-frontiers.md#33-the-global-product-criterion-on-a-fixed-orbit)

An alternative sufficient input concerns the coverage of long neutral windows. Let $U_{N,L}$ be the number of all-neutral length-$L$ windows contained in $[0,N)$. A mark can hit at most $L$ windows, so

$$
M_N\ge (N-L+1-U_{N,L})/L \qquad(N\ge L).
$$

Here the marks are the nonneutral symbols. A fixed $L$ and $\limsup U_{N,L}/N\le1-\gamma$ therefore give $p\ge\gamma/L$. The test includes the trailing partial run, which may dominate at some endpoints. Nonneutral pairs at a fixed positive lag also give a sufficient lower bound for $M_N$, since the first site of each pair is distinct. Neither observation proves the required many-window input. Geometric reset counts $O(\log N)$ satisfy $U_{N,L}=N-O_L(\log N)$ at every fixed length.

**An exact-forcing reset obstruction.** Starting at any large $n_0$, the real state $\{-R_{n_0}\}$ under the *actual* rational forcing follows $\{-R_n\}$ across every subsequent boundary, giving all neutral symbols. For a rational block model choose $Q$ equal to the odd part of $L_{m_r(n_0)}$. Translate the true starting rational state by $z/Q$, with $z=-\lfloor Qy_{n_0}\rfloor$. The new projected phase is in $[0,1/Q)$ and after $j$ steps its norm is at most $2^j/Q$. Every step with $2^j/Q<\eta/2$ is neutral by §3. All intra-block forcing terms are exact. For large $n_0$ the shifted denominators still divide $L_{m_r(n)}$, by divisibility and the exact recurrence, including at held steps. At every odd prime absent from $Q$, the translation has no pole and preserves each later leading pole residue. By the prime number theorem $\log Q=n_0+o(n_0)$. Thus rational resets on blocks from $n_i$ to $\lfloor\rho n_i\rfloor$ can hide every innovation between resets for any $1<\rho<1+1/\log2$ eventually. These rational resets change the prescribed Taylor state, and the real all-neutral start is irrational. They explain why following the correct forcing for many steps, with divisibility and new-prime tests, falls short of a global count. [Earlier BBP translations and prime data](../phase14/transition-windows.md) · [GF-47, GF-55 and GF-81 reset barriers](../phase29/challenge-packets/02-ln2-global-coupling.md)

**Unbounded delays require separate control.** Even normal digits need not have uniformly integrable forward zero-run lengths. Insert $\lfloor2^{3k/4}\rfloor$ zeros just before digit $2^k$ of any binary normal sequence. The inserted digits and the cut points have density zero, preserving the frequencies of each fixed word. Near the end of the inserted run, the sum of residual lengths over its positions is at least a constant times $2^{3k/2}$, whereas the total prefix length is $O(2^k)$. For a rational-frontier example, use the resulting real $z$ and take $S_l=(\lfloor2^{l+2}z\rfloor-1)/2^{l+2}$ and initial stage $l=n$. These increasing lower approximants have scaled residuals in $[2^{-j-2},2^{-j-1})$ at stage $l=n+j$. A shift starting with $h$ zeros has $y_n<2^{-h}$ and delay greater than $h-2$ for $h\ge2$. Thus fixed-delay frequencies alone cannot justify a mean-delay law. This example uses the completed digits by design and serves only as a countermodel.

## 7. Finite arithmetic at the actual initial state

**Finite certificate.** The following command reproduces the counts on Hail with standard-library Python.

    python3 scripts/phase30_log_two_innovations.py

The script uses the integer numerator of each state over a common lcm. The two event counts use only the rational Taylor sums. A separate outward-rounded $2\,\mathrm{atanh}(1/3)$ enclosure certifies all true prefix floors used to test the carry and word implications. A direct sum at each block start checks the propagated rational state. The run checks 2,268 odd-prime residues at offset 1 and 2,270 at offset 2, along with the complete offset-two dyadic-pole law on the sampled range. A rational reset at 192 produces 108 consecutive neutral steps through the dyadic boundary at 256. All endpoints below are half-open.

| Offset | Shifts | Symbol 0 | Symbol 1 | Symbol 2 | Single-term crossings | Longest neutral run in range |
|---|---|---:|---:|---:|---:|---:|
| 1 | [16,12288) | 3892 | 6170 | 2210 | 2210 | 12 |
| 2 | [16,12288) | 5026 | 6112 | 1134 | 1134 | 12 |
| 2 | [2048,4096) | 880 | 969 | 199 | 199 | 12 |
| 2 | [4096,8192) | 1718 | 2014 | 364 | 364 | 11 |
| 2 | [8192,12288) | 1581 | 2118 | 397 | 397 | 12 |

The four successive quarter-block crossing counts on $[2048,4096)$, each over 512 positions, are $130,99,82,63$ at offset 1 and $64,59,45,31$ at offset 2. On $[16,12288)$ the offset-two counts of contained all-neutral windows of lengths $1,4,8,12$ are $6112,717,36,2$. The corresponding nonneutral-pair counts at lags $1,8,64,256$ are $3046,3113,3082,3042$, each over $12272-\mathrm{lag}$ pairs. The matching totals for symbols 2 and crossings record what happened at the finitely many held steps in this sample.

**Open arithmetic input.** The actual residues satisfy all the prime-local restrictions in §2. To improve the classical benchmark one still needs, for example, a uniform linear lower count for the visits in §3, a linear count of state exits in §4, or the global window coverage bound in §6 at the actual initial numerator. The exact lower bound $\gg\log N$ for symbol 0 and these finite counts do not reach any of those thresholds. No classical benchmark change follows.
