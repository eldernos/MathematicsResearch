# Constructive normality with higher moments and shorter prime schedules

**Paper proof.** There is a computably presented real closed field with a uniformly computable sequence of algebraically independent paired cap-two generators such that every eligible fixed $d$-tuple $y$ and integer base $b\ge2$ satisfy

$$
D_N(y;b)\le C_{y,b}\frac{(\log(2N))^d\sqrt{1+\log\log(4N)}}{\sqrt N},\qquad N\ge1.
\tag{1}
$$

Eligibility means rational-linear independence modulo the real algebraic numbers. Here $D_N(y;b)$ is the extreme rectangle discrepancy of the points $(\{b^ny_1\},\ldots,\{b^ny_d\})$ for $0\le n<N$. This strengthens the pointwise exponent $d+3/2+\epsilon$ in GF-126 for a new selection. All candidate tail cutoffs are total. The construction can also compute linear-form type bounds uniformly from field names. A single integer calibration for the fixed stationary measure in Li's theorem suffices to compute numerical constants in (1) uniformly. Li proves that such an integer exists, and the present proof leaves its numerical value undetermined.

The construction also works on an explicit paired subshift where the generators satisfy $q\|qx\|\ge (3+4^{-L-1})^{-1}$ at every $q\ge1$, for any prescribed integer $L\ge1$. Two explicit series introduce every prime coprime to the radix on order-dependent schedules below the corresponding complete-period scales. The second series gives a discrepancy rate for every rational polynomial up to any prescribed degree.

**Evidence and baseline.** These are written proofs using Li's published oscillatory estimate, Erdős–Turán–Koksma, the field presentation and selection of GF-101, and the short-orbit lemma of GF-25. The arithmetic checks at the end constitute a **Finite certificate**. The baseline is `8a24992de91233bd61a7badc9ec9b1374fbc6367` (`research-phase33`). The new arguments have an author check. Cross-model review is not independent human peer review. [GF-101 and GF-102](../phase31/cap-two-fields.md) · [GF-126 proof](../phase33/cap-two.md) · [GF-126 review](../phase33/reviews/classical-and-cap-two.md) · [Li, Theorem 1.5, v2](https://arxiv.org/pdf/1811.06484v2#page=4) · [Li's published article](https://doi.org/10.24033/asens.2525)

## 1. A maximal bound with growing moments

Write $e(t)=\exp(2\pi i t)$. Suppose a fixed local chart $f=(f_1,\ldots,f_d)$, on the fresh suffix with its coded law $\mu$, has the GF-126 bound

$$
\left|\int e(t h\cdot f)\,d\mu\right|\le G H^G |t|^{-1/G}
\tag{2}
$$

for some integer $G\ge1$, all integer heights $1\le\|h\|_\infty\le H$, all $|t|\ge1$, and $h\cdot f$ nonconstant. Set $H=2^j$, $j\ge1$, and $p_j=1+\lceil\log_2(j+1)\rceil$. For the maximal unnormalized sum

$$
M_{j,h}(f)=\max_{0\le m\le H}\left|\sum_{0\le n<m}e(b^n h\cdot f)\right|
$$

we prove $\|M_{j,h}(f)\|_{2p_j}\le256G^2\sqrt{p_jH}$, uniformly over these directions and bases.

First take $U$ uniform on $[0,1]$. The variables $e(b^n U)$ have conditional mean zero given the base-$b$ digits of $U$ after position $n+1$. Conditional on those digits, the digit at position $n+1$ rotates the phase through the $b$th roots of unity. For either the real or imaginary coordinate $X\in[-1,1]$, convexity gives the conditional estimate $\mathbb E e^{tX}\le\cosh(t)\le e^{t^2/2}$. Integrating the digits from the earliest index of a consecutive segment through its latest gives this exponential estimate with $t^2/2$ multiplied by the segment length $l$. Applying the two-sided bound to both coordinates gives $\mathbb P(|Z|>u)\le4\exp(-u^2/(4l))$ for the complex sum $Z$ on the segment. Integration yields

$$
\mathbb E|Z|^{2p}\le4(4l)^p p!\le(16pl)^p.
\tag{3}
$$

In the chart put $p=p_j$ and temporarily omit the indices below $a=G((G+2p+1)j+G)$. For a sum over a late segment, expand its $2p$th moment into terms with frequency

$$
t=b^{n_1}+\cdots+b^{n_p}-b^{n'_1}-\cdots-b^{n'_p}.
$$

Every zero term contributes exactly one, as in (3), including any arithmetic collisions other than index permutations. Each nonzero frequency is a multiple of $b^a$, so (2) gives a contribution of modulus at most $H^{-(2p+1)}$. There are at most $H^{2p}$ terms. Thus the moment differs from the Haar moment by at most one. A nonempty late segment of length $l$ has $L^{2p}$ norm at most $5\sqrt{pl}$.

Set the omitted initial terms to zero and decompose an arbitrary prefix of $[0,H)$ into at most one dyadic interval of each length. The maximum of these prefix sums is bounded by the sum, over $k=0,\ldots,j$, of the largest magnitude among the $2^k$ dyadic intervals of length $H2^{-k}$. On level $k$ the $L^{2p}$ norm of this largest magnitude is at most

$$
5\sqrt{pH}\,2^{-k(p-1)/(2p)}\le5\sqrt{pH}\,2^{-k/4}.
$$

An interval which crosses the starting index uses its late intersection in the moment bound. Minkowski's inequality and the geometric series give a norm at most $40\sqrt{pH}$. The discarded terms contribute at most $a\le7G^2j^2$. Since $j^2\le16\,2^{j/2}$ for $j\ge1$, restoring them proves the claimed constant. This bound holds also when the omitted initial segment covers $[0,H)$. The $L^{2p}$ maximum saves the factor $j$ in the root of the former second moment. The rising choice of $p$ also allows summation over the dyadic levels $j$ with a $\sqrt{\log(j+1)}$ normalization.

## 2. Total candidate tails and field induction

For a chart let $\omega_h=\prod_i\max(1,|h_i|)^{-1}$ and $W_j(f)$ be the sum of $\omega_hM_{j,h}(f)$ over $0<\|h\|_\infty\le H$ with $h\cdot f$ nonconstant. GF-126 decides the omission on each algebraic chart. The weight sum is at most $3^d(j+1)^d$. Therefore for each integer guess $G\ge1$ use the summands

$$
V_{G,j}=\left(\frac{W_j(f)}{512G^2 3^d(j+1)^d\sqrt{p_jH}}\right)^{2p_j}.
\tag{4}
$$

When (2) holds, Minkowski gives $\mathbb E V_{G,j}\le 2^{-2p_j}\le (j+1)^{-2}$. For an unconditional code the cutoff $J=2^s$ leaves expected tail at most $2^{-s}$. Localize each summand to the chart prefix, evaluating on its suffix inside that prefix and assigning zero outside. If selection starts conditioned on a prescribed pair-prefix of length $v$, use $J=2^{s+v}$. Every $G$ has a finite, computable strategy with this cutoff even if (2) fails for that $G$. Each finite sum is continuous on the code and its cylinder integral has effective quadrature by the cylinder diameters. The QE tests and chart evaluator of GF-101 also work with constant branches, using a simple vertical root and an upper derivative bound. [GF-101, D1 and D5](../phase31/cap-two-fields.md) · [GF-126, §§2–4](../phase33/cap-two.md)

Here is a bound on the fair selection that will also be used below. In the notation of GF-101 D5, let $r$ be the index of a strategy in the pool with weight $2^{-r}$ and let $v_\varnothing$ be the initial conditional expectation of one plus its whole potential. On a valid cutoff the pointwise value of one plus the potential is at most $2^{r+1}v_\varnothing$. Indeed the pool is bounded by $4/3$ since $\sum_{k\ge0}2\delta_k=1/4$, and the telescoping lower comparison with conditional means retains a factor at least $7/8$ since $\sum_{k\ge0}\delta_k=1/8$. A cylinder mean of every finite partial potential converges to its point value. In (4), $v_\varnothing\le1+2^v$ suffices, so the bound on $W_j$ at the selected point is explicit in the valid $G$, the strategy index and the prescribed prefix. For example multiply the denominator in (4) by $2^{r+1}(1+2^v)$. This bound yields an $O$ estimate directly, without estimating the rate at which individual summands tend to zero.

Maintain this weighted bound for **every** finite tuple in the tower, restricting directions to $h\cdot y\notin\mathbb R_{\rm alg}$. The assertion is vacuous at the algebraic starting field. At a new stage represent the tuple on a common matching chart. Its nonconstant directions are controlled by (4). If $h\cdot f$ is constant, evaluate the entire tuple at one rational suffix point $t_0$ to obtain $z=f(t_0)$ in the preceding field. Then $h\cdot z=h\cdot y$, and the inherited contribution is at most the old restricted weighted sum for $z$ with the identical $j,b,d$ and weights. The new bound is the sum of the two constants. At an eligible tuple all nonzero directions are included. For $H/2<N\le H$, apply Erdős–Turán–Koksma with cutoff $H$. This gives $O_d(1/H+W_j/N)$, using inclusion and exclusion for arbitrary rectangles, hence (1). Keeping the GF-101 scalar and recurrence tests ensures the stated field coverage and the sharp initial-$11$ conclusions when using the original fair paired shift. [Erdős–Turán–Koksma](https://web.maths.unsw.edu.au/~josefdick/preprints/KuipersNied_book.pdf)

## 3. Effective type and the one missing calibration

The small-value tests of GF-126 give finite linear-form type at each stage. Their exponent and the localization of finite exceptions can both be made computable. Use field names as in GF-101 D2. For a given tuple $z$ the objective is to return rational $c>0$ and integer $A\ge1$ with

$$
|h\cdot z|\ge c(1+\|h\|_\infty)^{-A}\quad(h\in\mathbb Z^d, h\cdot z\ne0).
\tag{5}
$$

For real algebraic numbers take a common integer multiplier making all coordinates integral, using the leading coefficients of their defining integer polynomials. A product of the polynomial degrees bounds the compositum degree and Cauchy bounds control all conjugates of the multiplied coordinates. The norm argument in GF-126 then yields effective $c,A$.

For the inductive step the following chart calculations are effective.

1. Enumerate rational nodes in the interior of $I$ and form the evaluation rows of the analytic algebraic functions. Values are elements of $K$, with names obtained by searching the field presentation for the unique isolated root. Compute their finite nullspace over $K$ and use QE to check whether each of its basis combinations vanishes on $I$. Once that happens, the nullspace over $\mathbb R$ is precisely the common vanishing space. Termination follows because finitely many rational evaluations detect the span. Apply this separately to the original functions and their derivatives. The same computation supplies an independent subfamily and finitely many evaluation rows detecting it. The zero space requires no tests. Consequently (5) in the input field gives effective lower bounds for $\|h\cdot f\|_I$ and $\|(h\cdot f)'\|_I$ when the corresponding function is nonzero.
2. In either span, use coefficients of maximum modulus one in the independent subfamily. Find an integer $m\ge1$ and rational $c_*>0$ by QE such that at every point of $I$ some derivative of order at most $m$ of each normalized combination has modulus at least $c_*$. These are finite real algebraic sentences since implicit differentiation represents the derivatives by rational functions on the algebraic graph. Analyticity and compactness guarantee success. Similarly find a uniform rational upper bound for the derivatives up to order $m+1$. Subdivide $I$ into intervals short enough that a derivative exceeding $c_*$ at the center has modulus at least $c_*/2$ throughout. For a fixed combination, on each such interval the sublevel set at height $\delta<c_*/2$ is empty in derivative order zero, or has at most $2m+1$ components by Rolle's theorem. A component in derivative order $k\ge1$ has length at most $(C_k\delta/c_*)^{1/k}$ by the equispaced divided-difference bound of GF-126. The measure has a computable Frostman bound $\mu(J)\le C|J|^s$ with rational $s>0$, by the rational separation and derivative lower bound of the cylinder maps. Summing the bound on components gives computable $C',\kappa>0$ in the sublevel estimate for normalized coefficient combinations. Norms in the independent subfamily can be compared effectively with the coefficient norm, using the upper bounds and a left inverse of the finite evaluation matrix. This gives the same conclusion with supremum normalization.

For shell $H=2^j\le\|h\|_\infty<2H$ use the GF-126 cutoff $\max(0,\min(1,2-H^R|h\cdot f|))$ for $h\cdot f\not\equiv0$, and **multiply each cutoff by $H$**. The preceding computations give $\kappa,c,A$ and an expectation bound $B H^{d+1-\kappa(R-A)}$, with a computable integer $B$ for a chosen $R$. Choose $R$ so that the exponent is at most $-2$. Now the global tail after level $J$ is at most $B2^{-J}$, which gives a certified total cutoff and a computable bound on $v_\varnothing$, including prefix conditioning. Include this strategy alongside (4) and the other tests. The fair-pool bound limits the whole weighted potential by a computable $U$. Each violation at height shell $H$ costs at least $H$. Thus every possible violation has $H\le U$. Above these shells the lower bound is $H^{-R}$. Below them decide exact zero from the new field presentation and find a positive rational lower bound on each nonzero modulus by approximation. This computes (5) with exponent $R$ after decreasing the constant. Identically zero chart combinations specialize to zero. The construction of the new generator needs only the **old** field's procedure for (5). After selection, the procedure for the new field finds a matching chart for a named tuple by searching its enumerated branches, testing the polynomial and isolator conditions on the given elements, and checking a sufficiently long computed prefix. Algebraic chart coverage guarantees termination. Thus the effective type induction has no dependence on the unknown Fourier constants.

**Numerical effectivity of (1).** Fix the coded measure. Let $Q\ge2$ be an integer for which Li's Theorem 1.5 with Hölder exponent one is valid for $\xi\ge Q$ with derivative threshold $\xi^{-1/Q}$, norm allowance $\xi^{1/Q}$ and decay $\xi^{-1/Q}$. Such a $Q$ exists by decreasing both exponents and increasing the original frequency threshold. In GF-126's proof normalize the direction by $L_h=\|(h\cdot f)'\|_I$ and take the derivative cutoff at $\delta=\xi^{-1/(2Q)}$. The constants in the normalized phase $C^2$ bound and the $O(\delta^{-1})$ amplitude Lipschitz bound have computable upper bounds. Indeed the preceding evaluation matrices bound normalized derivative coefficients, and QE bounds those basis functions and their derivatives on a slightly larger rational interval. The affine-to-angular change and the cutoff derivatives can use rational upper bounds, for example with fixed polynomial transition cutoffs of the needed regularity in that affine chart. Use the computable upper bounds to solve the norm inequality $C_1+C_2\xi^{1/(2Q)}\le\xi^{1/Q}$. On $I$ the angular derivative is the affine derivative times a fixed smooth factor bounded away from zero. Applied to the derivative span, step 2 controls the discarded mass by a computable multiple of $\xi^{-\kappa/(2Q)}$. Include the trivial bound for smaller $\xi$. Use the effective lower bound on $L_h$ to obtain a valid integer $G$ in (2) from $Q$ and the chart data. Constants in (1) then follow from the bound on (4), the inherited bound at the preceding tuple, and the dimension constant in Erdős–Turán–Koksma.

The selection algorithm itself uses all guesses in (4) and is independent of $Q$. If $F(N)$ is the scale in (1), supplying one valid $Q$ gives a uniform routine for its numerical constant and for the onset of $D_N/(F(N)\psi(N))\le\epsilon$ for any supplied computable increasing unbounded $\psi$. Taking the maximum of the computed constants gives a common bound for any supplied finite list of named tuples and bases. In the existential sense, hardcoding a single fixed $Q$ proves that a uniform computable bound exists for this presentation and measure. The proof leaves the calibration numerical value open. It supplies no efficiency estimate for the quadratures, the field names or the search.

**Arbitrary coefficient fields.** This calibration issue concerns one fixed measure and the selected finite-type tower. The Liouville coefficient obstruction in GF-126 concerns a different quantifier. For every positive computable $r(N)\to0$ it gives a computable transcendental $\alpha$ and times $N_j$ such that $D_{N_j}((x,\alpha x);2)/r(N_j)\to\infty$ for every $x\in I$. The near-constant integer direction $(-p_j,q_j)$ has phase bounded through $N_j$ by construction, forcing $D_{N_j}\gg q_j^{-2}$. Its base field $\operatorname{rc}(\mathbb Q(\alpha))$ fails (5) on $(1,\alpha)$. Numerical calibration of Li's theorem would leave this counterexample intact. [GF-126, §5](../phase33/cap-two.md)

## 4. Quantitative analytic images and a more restrictive subshift

**Analytic vectors.** GF-101 D6 already selects absolute normality for certified scalar analytic images. Here prescribe a c.e. family of real analytic vectors $g$ on connected open intervals, with the local evaluator and interval certificates of D6 and a promise that $1,g_1,\ldots,g_d$ are real-linearly independent on each interval. Append tests (4) for each vector composed with every nonconstant algebraic branch $a$, on the compact subcharts where $a$ stays in the domain. For a matched composition, its derivative span has no nonzero constant phase direction. A real linear combination constant after composition is constant on an interval in the image of $a$, hence constant on the domain by analyticity. Norm equivalence gives $\|(h\cdot(g\circ a))'\|_I\ge c\|h\|_\infty$, also after composing with the matching cylinder map. GF-126's uniform phase estimate, with compactness in that derivative span, proves (2); each finite summand uses only the supplied evaluators and moduli. This also handles isolated critical points of any of the directions without excluding them from the code. It follows that $g(y)$ satisfies (1) for every transcendental $y$ of the selected field in the domain. For example use $g(t)=(t,e^{r_1t},\ldots,e^{r_mt})$ for distinct nonzero rational $r_i$. Differentiating twice and using the Vandermonde matrix for the distinct $r_i$ proves the required independence. This gives a simultaneous joint rate for prescribed analytic tuples and makes no field-closure assertion about their values. [GF-101 analytic charts](../phase31/cap-two-fields.md#d6-prescribed-analytic-functions-and-critical-points)

**Separated $22$ pairs.** Let $T_1,T_2$ be the cap-two projective maps of GF-126 and choose the equiprobable branches

$$
T_1^{2L+1},\qquad T_1^L\circ T_2\circ T_1^L.
$$

They have disjoint images with positive separation by applying $T_1^L$ to cylinders with different next pair. Their matrices $A^{2L+1}$ and $A^LBA^L$ are positive symmetric determinant-one matrices. They have distinct eigenlines: an eigenline common to $A$ and $A^LBA^L$ would be an eigenline of $B$. The two traceless symmetric directions in the Lie algebra are therefore independent, and their nonzero skew commutator completes a basis of $\mathfrak{sl}_2$. The GF-126 argument for Li's stationary-measure hypotheses, the cylinder Frostman bound and the rational local charts now applies to this system. Scalar normality tests, if included separately, follow from the same Li estimate on the regular GF-101 algebraic charts. The uniform field presentation and (1) follow as above for each fixed $L$.

Write $M=[0;\overline1]=(\sqrt5-1)/2$, and $s_a(t)=1/(a+t)$. At a convergent pivot in a pair $aa$ the reciprocal error product is $a+u+s_a(v)$ or $a+s_a(u)+v$, with $u,v$ the left and right complete-pair tails (and with the empty left tail zero). Every such tail is in $[0,M]$: both pair maps send this interval into itself. Around each $22$ pair there are at least $L$ full $11$ pairs on both sides, so $|u-M|,|v-M|\le4^{-L}$. Since $s_2(M)=1-M$ and $|s'_2|\le1/4$ on $[0,M]$, either error denominator at a $2$ pivot is at most $3+4^{-L-1}$. At a $1$ pivot it is at most $2+M<3$. For $q=1$, $x\in[1/2,M]$ gives the stronger lower bound $1-M$. For any other denominator reduce its nearest rational to lowest terms. Its approximation product is multiplied by the square of that reduction factor. A reduced product below $1/2$ is already a convergent by Legendre's criterion. This proves the claimed all-denominator bound, approaching $1/3$ as $L$ increases.

As a limitation of this measure argument, codes in which successive $22$ pairs have gaps tending to infinity form a set of Hausdorff dimension zero. For each fixed $L$ they eventually have at most $1+n/L$ occurrences in any suffix prefix of length $n$, so their number of length-$n$ suffix cylinders is bounded by $\sum_{k\le1+n/L}\binom{n}{k}$. For $L\ge3$ this is at most $\exp(n(H(1/L)+o(1)))$, where $H$ denotes binary entropy with natural logs. Each cylinder has diameter $O(4^{-n})$. Countably many initial prefixes and then $L\to\infty$ give the dimension claim. A probability of polynomial Fourier decay has finite $s$-energy for some $s>0$ by the Fourier energy identity, so cannot give full measure to these codes. A selection of even one normal point at this exact sparsity would need another argument. [Fourier energy identity, Mattila, *Fourier Analysis and Hausdorff Dimension*, §3.5](https://doi.org/10.1017/CBO9781316227619)

## 5. An all-prime schedule below the complete-period scale

**Paper proof.** Fix the radix $b\ge2$ and an odd prime $p\nmid b$. List the primes $\ell_1<\ell_2<\cdots$ not dividing $pb$, put $R_j=\prod_{i\le j}\ell_i$, and define

$$
\begin{aligned}
\tau_j&=\operatorname{lcm}(\operatorname{ord}_p b,\operatorname{ord}_{R_j} b),\
m_j&=\max(2,\lfloor (\log_2(j+1))/4\rfloor),\
L_j&=\left\lceil\sum_{i=1}^j m_i^{-1}\right\rceil,qquad B_j=\tau_j p^{L_j}.
\end{aligned}
$$

Set $S_1=0$, $S_{j+1}=S_j+B_{j+1}$, and take

$$
W=\sum_{j\ge1}\frac{b^{-S_j}}{p^j\ell_j}.
\tag{6}
$$

The reduced denominator of the shifted $j$th prefix on $[S_j,S_{j+1})$ is exactly $p^jR_j$. All primes coprime to $b$ persist. If $S_K\le N<S_{K+1}$, then for some $c>0$ the all-prefix interval discrepancy satisfies

$$
D_N(W;b)\ll_{b,p}\exp\left(-c\frac{\sqrt{K+1}}{\log(K+2)}\right).
\tag{7}
$$

In terms of $N$ this implies $D_N(W;b)\ll_{b,p}\exp(-c'\sqrt{\log(2N)}/(1+\log\log(4N))^{3/2})$. The arrival $S_j$ and the shell length $B_{j+1}$ are both $o(\operatorname{ord}_{p^jR_j} b)$. This compares schedules at the same protected depth and prime list.

**Denominators and orders.** In the shifted $j$th prefix, the last term has strictly largest $p$-depth. Each auxiliary prime divides exactly one denominator with unit numerator. This gives the exact denominator at all shifts $n\ge S_j$ modeling that prefix, since $b$ is a unit there. Define $A_j=v_p(b^{\tau_j}-1)$. Lifting the exponent gives

$$
A_j=v_p(b^{\operatorname{ord}_p b}-1)+v_p(\tau_j)
\le v_p(b^{\operatorname{ord}_p b}-1)+\max_{i\le j}\log_p \ell_i
=O_{b,p}(\log(j+1)).
$$

The prime-size bound $\ell_j=O_{b,p}(j\log(j+1))$ suffices. For all large $j$ the full period is $\tau_j p^{j-A_j}$. The nested auxiliary moduli give $\tau_i\mid\tau_j$ for $i\le j$, and $\tau_{j+1}/\tau_j\le\ell_{j+1}$. Also $L_j\asymp j/\log(j+1)$, by splitting the upper sum at $\sqrt j$ and bounding the lower sum by $j/m_j$. Hence $S_j\le j B_j$ and $B_{j+1}\le \ell_{j+1} \tau_j p^{L_{j+1}}$ are both below the full period by an exponential factor in $j$. The primorial bound gives $\log S_{K+1}=O_{b,p}(K\log(K+1))$, which gives the stated conversion from $K$ to $N$.

**Short partial orbits.** Let $T$ be the length of any consecutive piece of the shifted $j$th prefix with shifts at least $S_j$. For $1\le h\le p^{\lfloor j/2\rfloor}$, split the summation into the $\tau_j$ exponent classes modulo $\tau_j$. The auxiliary component of the CRT phase is constant along each class. In the $p$-part, after cancelling the $p$-power in $h$, the frequency numerator is a unit and the denominator is $p^e$ with $j/2\le e\le j$. Put

$$
M_0=\max(p^{L_j},\lceil T/\tau_j\rceil),\qquad \theta_j=1/m_j.
$$

For all sufficiently large $j$, $M_0\ge p^{2m_j+9}$, $A_j\le(3/16)\log_p M_0-1$, and $A_j<e\le\theta_j^{-1}\log_p M_0$. These follow from $m_j=O(\log(j+1))$, $L_j\ge j/m_j$ and the order bound on $A_j$. Lemma A of GF-25 applies to the common $M_0$ even when an individual slice has far fewer summands. It gives a bound of $9\tau_j M_0^{1-\delta_j}$ for the whole Weyl sum, where $\delta_j=2^{-2m_j-3}\gg(j+1)^{-1/2}$. As $\tau_j M_0\le T+B_j+\tau_j$, this is $\ll(T+B_j) p^{-L_j\delta_j}$. Erdős–Turán at cutoff $p^{\lfloor j/2\rfloor}$ absorbs the harmonic sum $O_p(j)$ into a smaller exponential saving. Thus the unnormalized interval counting error for any such piece is

$$
\ll_{b,p}(T+B_j)\exp\left(-c\frac{\sqrt{j+1}}{\log(j+2)}\right).
$$

This treatment uses a common maximum length to bound the error of short final pieces. No full orbit needs to occur. [GF-25, Lemma A and CRT splitting](../phase22/short-orbits-and-irrationality.md)

**Transfer and arbitrary cutoffs.** The tail after the $j$th prefix is at most $2b^{-S_{j+1}}$. Discard the last $j$ shifts of shell $j$, at a cost $O(K^2)$ in a prefix through shell $K$. On the rest, the absolute displacement on the circle is at most $2b^{-j}$. Enlarge and shrink the test interval by this distance, using at most two linear intervals if it wraps. This transfers the model counting estimate with at most twice the error plus $O(Tb^{-j})$. When the prefix ends in shell $K$, the shells before $s=\lfloor K/2\rfloor$ have length at most $S_s\le K B_s$. Since $L_K-L_s\ge(K-s)/m_K-1$ and $B_K\le N$, their proportion is exponentially small in $K/\log K$. On the remaining shells $j\ge s$, the lengths sum to at most $N$ and $\sum_{j=s}^K B_j\le K B_K\le K N$. The factor $K$ is absorbed into the saving in (7). The buffers also satisfy (7) after normalization since $N\ge B_K\ge p^{L_K}$. This proves (7) for every cutoff.

**Comparison with Dot and earlier all-prime results.** For $b=2,p=3$, take any infinite list of distinct **odd** primes $\ell_j\equiv2\pmod3$. Then $A_j=1$, so the proof of (7) in terms of $K$ applies without a size assumption on this restricted list. In the reconstructed Dot construction $S_j\ge(j-1)^2\,3^jR_j$, whereas (6) uses $S_j\le j\tau_j3^{L_j}$ with $\tau_j\le2R_j$. This gives an exponential saving in the arrival index $j$. Dot's private report was unavailable. The comparison uses the reconstruction recorded in Phase 32. With the increasing all-prime list, GF-15's Ford–Luca–Pomerance order upper bound also gives $\log S_j=O(j\log\log j\log\log\log j)$, which is $o(j(\log\log j)^2)$, the sufficient linear-normality clock displayed there. [Dot reconstruction](../phase32/literature.md#dots-recovered-construction) · [GF-15, Proposition 5.1](../phase21/multivariate-and-dense-allprime.md#5-dense-introduction-one-new-prime-per-index)

The coefficients and subgeometric protected overhead in (6) give the linear rate. The next construction changes the coefficients and uses a geometric lower bound on consecutive clock ratios to treat polynomial images. [GF-10, protected poles](../phase20/all-prime-polynomials.md) · [GF-25, polynomial and finite-exponent constructions](../phase22/short-orbits-and-irrationality.md)

## 6. Polynomial images with a prime at every term

**Paper proof.** Keep the increasing all-prime list of §5, fix a degree ceiling $r\ge1$ and a rational $1<\lambda<p$. Put

$$
\tau^{(r)}_j=\operatorname{lcm}(\operatorname{ord}_p b,\operatorname{ord}_{R_j^r} b),\qquad
n_0=0,\qquad n_j=\max\{n_{j-1}+1,\lceil\lambda^j\rceil\tau^{(r)}_j\}.
$$

Eventually $n_j=\lceil\lambda^j\rceil\tau^{(r)}_j$, since the unadjusted clock has an eventual ratio bounded away from one. Let $u_j$ be the least positive solution of

$$
u_j\equiv \ell_j b^{n_j}\pmod{p^j},\qquad u_j\equiv1\pmod{\ell_j},
$$

and set $Z=\sum_{j\ge1}u_j b^{-n_j}/(p^j\ell_j)$. Its shifted source prefix has exact denominator $p^j R_j$ on shell $j$. For every nonconstant rational polynomial $P$ of degree at most $r$, the discrepancy of $P(Z)$ satisfies (7) with $K$ the shell index of this new clock, with constants allowed to depend on $P$ and $\lambda$. The bound in terms of $N$ in §5 also follows since $\log n_{K+1}=O_{b,p,r,\lambda}(K\log(K+1))$. At this degree ceiling the arrival and the shell length are exponentially smaller than the period modulo the common model modulus $p^{rj}R_j^r$. The comparison concerns the common modulus. Cancellation in a particular polynomial can shrink its actual auxiliary order.

**Exact protected depth.** The CRT solution is a unit at $p$ and $\ell_j$, and $0<u_j<p^j\ell_j$. Thus the source denominator argument in §5 applies. The twist gives $b^{-n_j}u_j/\ell_j\equiv1\pmod{p^j}$ in $\mathbb Z_p$. Put $q=\deg P$. In the convolution of the top degree, a tuple of indices $i_1,\ldots,i_q$ appears at shift $n$ exactly when $\sum_a n_{i_a}\le n$. For $n_j\le n<n_{j+1}$ write $h_a=j-i_a$. Extend $n_i$ by zero for $i\le0$, to define the full upward-closed subset $U$ of $\mathbb N_0^q$ satisfying $\sum_a n_{j-h_a}\le n$. For some fixed $a_0$ it contains $(a_0,\ldots,a_0)$ in every sufficiently late shell, since $n_{j-a_0}/n_j\le 2\lambda^{-a_0}$ and $a_0$ can be chosen with $2q\lambda^{-a_0}<1$.

GF-33's anchored upper-set lemma gives a uniform integer $B$ such that $\sum_{h\in U} p^{|h|}\not\equiv0\pmod{p^B}$. Its argument uses Dickson's lemma and inclusion and exclusion, giving a generating series $F(x)/(1-x)^q$ with $F(1)=1$. Thus $F(p)\equiv1\pmod{p-1}$ is nonzero for odd $p$. Compactness of the family with the prescribed anchor supplies the uniform $B$ because reduction modulo $p^B$ reads only finitely many coordinates. For $j\ge2B$, every tuple with $|h|<B$ has only positive indices and all twists have precision at least $B$. The normalized top-degree contribution, after multiplying by $p^{qj}b^{-n}$, is therefore congruent to this sum modulo $p^B$. Higher losses vanish modulo $p^B$, as do lower-degree terms after increasing $j$ for the fixed polynomial. Including the leading coefficient and clearing rational denominators changes the needed precision by at most a fixed amount. Thus the shifted prefix of $P(Z)$, after a fixed radix shift to clear the part of the coefficient denominator supported on $b$, has $p$-depth $qj+O_P(1)$ at every sufficiently late shift. Its remaining denominator divides $R_j^r M$ for a fixed $M$ coprime to $bp$. [GF-33, anchored upper sets and the CRT twist](../phase23/nonlinear-multivariate-and-denser-mu.md#7-all-degrees-every-off-radix-prime-and-exact-exponent-two)

**Short orbits and cutoff.** On an interval between consecutive insertion positions, a shifted prefix follows multiplication by $b$. The CRT splitting of §5 works with step $\tau'_j=C_P\tau^{(r)}_j$ for an integer $C_P$ depending only on the denominator of $P$. For example $M\operatorname{ord}_M b$ suffices, taking the order to be one at $M=1$. Indeed the order of $b$ modulo the least common multiple of $R_j^r$ and $M$ divides $\tau^{(r)}_j\operatorname{ord}_M b$, and raising to the fixed factor $M$ covers the remaining prime powers in the product. The principal-unit depth is $O_{b,p,P}(\log(j+1))$ because the extra order at $\ell_i^r$ divides $\ell_i^{r-1}$ times its order at $\ell_i$. For $h\le p^{\lfloor j/2\rfloor}$ the exponent after cancelling $v_p(h)$ is at least $j/2-O_P(1)$ and at most $rj+C'_P$. Take

$$
M_0=\max\{p^{\lceil(rj+C'_P)/m_j\rceil},\lceil T/\tau'_j\rceil\}
$$

for a run of length $T$. The hypotheses of GF-25 Lemma A hold as in §5. The extra length budget $\tau'_j p^{\lceil(rj+C'_P)/m_j\rceil}$ is $o(n_j)$ because $m_j\to\infty$ and $n_j\ge\lambda^j\tau_j^{(r)}$. The same $\delta_j$ and Erdős–Turán bound give a count error $\ll (T+n_j)\exp(-c\sqrt{j+1}/\log(j+2))$ for every run.

Up to $N$ in shell $K$, the convolution has $O_P((K+1)^r)$ insertion positions, so it has at most this many runs after also splitting by shells. To transfer from the rational model, remove a buffer of length $C''_{P,b}\log(N+2)$ before each insertion through $N$ plus one such buffer past $N$. There are still $O_P((K+1)^r)$ relevant insertions since $n_{K+2}/n_{K+1}$ is bounded below by a constant greater than one for large $K$. Ordered tuples contributing to a coefficient at position $s$ number at most $O_P((s+1)^r)$, since every clock index there is at most $s+1$. The scaled tail beyond the buffer is then $O_P(N^{-1})$ for a sufficiently large fixed $C''_{P,b}$. Interval enlargement as in §5 transfers the counting bound. Early shells $j<K/2$ occupy $O(N\lambda^{-K/2})$ positions. On the rest, the lengths sum to at most $N$, and the extra budget summed over runs is $O_P((K+1)^r N)$. The stretched exponential absorbs these powers of $K$. The normalized buffer cost also fits the bound since $N\ge\lambda^K$. A fixed initial radix shift changes discrepancy by $O_P(1/N)$, finishing the proof.

Finally $v_p(b^{\tau^{(r)}_j}-1)=O(\log(j+1))$, so the common model modulus has order $\tau_j^{(r)}p^{rj-O(\log(j+1))}$ for large $j$. The step in auxiliary order from $j$ to $j+1$ is at most $\ell_{j+1}^r$. Since $\lambda<p\le p^r$, the arrival and shell length satisfy the asserted exponential saving relative to the common period. This adapts GF-33's anchored argument to a prime introduction at every term and to the exact auxiliary orders. It imposes no property of $\operatorname{ord}_{\ell^r}b$ beyond the usual lifting upper bound. The $j\log j$ scale for degrees above one and the polynomial-schedule equality boundary are unresolved by this calculation. [GF-15, order budgets](../phase21/multivariate-and-dense-allprime.md#8-where-the-primes-can-appear)

## 7. Verification and follow-up

The Hail run of `python3 -B scripts/phase34_constructive_normality.py` passed 192 exact moment convolutions, 4,096 bounds on the first retained iterate, nine tail checks, 12 separated-pair matrix checks, 65,536 clock-budget levels, 192 exact shifted denominators and minimal periods, and 66 normalized polynomial-prefix congruences. These are finite arithmetic checks. The proofs of the infinite field selection and the discrepancy rates are given above. [Finite controls](../../scripts/phase34_constructive_normality.py)

The main remaining analytic problem is the factor $(\log N)^d$ in (1). The argument transfers moments for a single harmonic before applying the harmonic triangle inequality. Mixing different harmonics in one moment introduces phases $\sum_i b^{n_i}h_i\cdot f$ with vector height as large as $b^{\max_i n_i}H$. A scalar power lower bound at height $H$ cannot be applied to that combined vector. On a chart with $1,f_1,\ldots,f_d$ real-linearly independent, its derivative norm instead controls the norm of the combined vector, so every nonzero vector divisible by a high power of $b$ is quantitatively large. This is a direct test case for transferring bracketed rectangle-count moments. For general algebraic field charts, a further step must control the constant combinations and preserve them on passage to the previous field.

A separate arithmetic follow-up is to remove the geometric lower bound on consecutive clock ratios in §6. When ratios approach one, the anchor may move with $j$. A bound on the modulus of nonvanishing in terms of that moving anchor would quantify how much protected depth survives. Improving absolute prime-arrival scales would also require new control of the auxiliary order or a way to dispense with complete CRT slicing.
