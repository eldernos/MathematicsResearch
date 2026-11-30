# Rectangle moments for the cap-two field selection

**Paper proof.** There is a computably presented real closed field with uniformly computable algebraically independent generators whose continued-fraction digits occur in pairs $11,22$. For every fixed tuple $y=(y_1,\ldots,y_d)$ in the field that is rational-linearly independent modulo the real algebraic numbers, and every integer base $b\ge2$, the extreme rectangle discrepancy of $(\{b^ny_1\},\ldots,\{b^ny_d\})$, $0\le n<N$, satisfies

$$
D_N(y;b)\ll_{y,b}\sqrt{\frac{1+\log\log(4N)}{N}}.
\tag{1}
$$

This removes the full harmonic factor from the bound in the author commit `09f174af8b8009c3512c8bf59e0f6bad740a5414`. It uses a new run of the same cap-two field selection with extra tests. The proof uses Li's estimate as **External input** and the finite-type and computable field inductions of the cited notes. [Author proof](constructive-normality.md) · [GF-126, uniform phases and field induction](../phase33/cap-two.md) · [GF-101, field names and fair selection](../phase31/cap-two-fields.md)

## 1. Mixed frequencies on an algebraic chart

Retain the author's small-value tests so that each preceding field $K$ has finite linear-form type. Fix a matching algebraic tuple chart $f=(f_1,\ldots,f_d)$ on the fresh suffix interval $I$, including the prescribed cylinder map. Let $\mu$ be the fresh cap-two law. For $v\in\mathbb Z^d$ put $D(v)=\|(v\cdot f)'\|_I$, and set

$$
L=\{v\in\mathbb Z^d:D(v)=0\},\qquad z=f(t_0)\in K^d
$$

at a rational interior point $t_0$. The finite-type bound on finitely many derivative evaluation rows and the uniform oscillatory bound of GF-126 give an integer $G\ge2$ with

$$
D(v)\le G\|v\|_\infty,\qquad
D(v)\ge G^{-1}(1+\|v\|_\infty)^{-G}\quad(v\notin L),\qquad
\left|\int e(v\cdot f)\,d\mu\right|\le G D(v)^{-1/G}\quad(v\notin L).
\tag{2}
$$

Here $e(t)=\exp(2\pi i t)$. The last inequality is the derivative-normalized estimate, with the trivial bound for $D(v)\le1$. The real function $D$ is a seminorm on vector coefficients. The lattice $L$ is saturated because $kv\cdot f$ constant for a nonzero integer $k$ implies $v\cdot f$ constant. Write $S_L\subset\mathbb T^d$ for its annihilator, the subgroup on which every character indexed by $L$ equals one. Saturation and integer Smith normal form give an integer matrix $Q$ inducing a parametrization $u\mapsto Q u$ from $\mathbb T^r$ onto $S_L$. Haar measure on $\mathbb T^r$ pushes to Haar measure on $S_L$. Denote averaging over translates by $S_L$ by $P_L$. In Fourier series it keeps the frequencies in $L$.

**Grouping bound.** Fix $b\ge2$ and integers $a,R,q\ge1$. Consider a mixed frequency

$$
w=\sum_{i=1}^{q} b^{n_i}h_i,\qquad n_i\ge a,\qquad \|h_i\|_\infty\le R.
$$

Take an integer $T\ge1$ with $b^T\ge 2G^2 qR(2qR)^G$ and set $W=T(G+2)^q$. If $w\notin L$, then

$$
D(w)\ge \frac{b^{a-GW}}{2G(2qR)^G}.
\tag{3}
$$

Read the indices in decreasing order, starting a group with the first term. For a current group with smallest index $s$ and width $u$ (largest index minus $s$), its sum is $b^s v$ with $\|v\|_\infty\le qR b^u$. If the next index is $s-g$ with $g\le Gu+T$, append that term. The width becomes at most $(G+1)u+T$, so all widths are bounded by $W$. If $g>Gu+T$, finish the group. A finished group with $v\in L$ contributes zero derivative, so start again on the next term. A finished group with $v\notin L$ has derivative norm at least $G^{-1}(2qR)^{-G}b^{s-Gu}$ by (2). All earlier remaining terms together have derivative norm at most $GqR b^{s-g}$, at most half the group's lower bound. The reverse triangle inequality gives (3). At exhaustion the last group has no earlier terms, and if every finished group has derivative zero then $w\in L$. This proof includes repeated indices, exact carries and nonzero constant combinations.

Use $H=2^j$ and $R=H^4$ for the moment transfer. The moment cap $p_*$ and the first retained time $a$ are

$$
E=16\lceil\log_2(G+2)\rceil,\qquad p_*=\lfloor j/E\rfloor,\qquad
a=(j+1)^3 2^{\lceil j/4\rceil}.
$$

For $1\le p\le p_*$, frequencies in a $2p$th moment have $q\le2p$, and a common $T=O_G(j)$ suffices. Since $(G+2)^{2p_*}\le 2^{j/8}$, $W=O_G(j2^{j/8})$. Thus (2) and (3) bound every nonconstant mixed frequency on $a\le n<H$ by

$$
\left|\int e(w\cdot f)\,d\mu\right|\le [1+4H(2R+1)^d]^{-2j}
\tag{4}
$$

for all sufficiently large $j$ on this chart. In addition $a=o(\sqrt H)$.

Let $U$ be Haar on $\mathbb T^r$ and use the reference process $X_n=b^n z+Q(b^nU)$ in $\mathbb T^d$. For $w\in L$, the chart integral is $e(w\cdot z)$ and the reference integral of $e(w\cdot(z+Q U))$ is the same. For $w\notin L$ the reference integral is zero. Suppose $g_n\in[0,1]$ are real trigonometric polynomials of height at most $R$, possibly varying with $n$, each with coefficient sum in absolute value at most $2(2R+1)^d$. Write $c_n=P_L g_n(b^nz)=\mathbb E g_n(X_n)$. Expand the $2p$th moments of the two real sums

$$
\sum_{a\le n<H}(g_n(b^nf)-c_n),\qquad
\sum_{a\le n<H}(g_n(X_n)-c_n).
$$

Each mixed frequency has precisely the form in (3), and the sum of absolute coefficients of this expansion before grouping terms is at most $[1+4H(2R+1)^d]^{2p}$. Equation (4) shows that the moments differ by at most one. The constant combinations agree even if their constant values are irrational.

## 2. Reference moments for smoothed rectangles

Let $F_R$ be the Fejér probability kernel on the circle of degree $R-1$ and let $\phi_u=F_R*1_{[0,u)}$, $0\le u\le1$. For parameters $m\in\{0,\ldots,H\}$ and $u\in[0,1]^d$, put

$$
G_{m,u,n}(x)=1_{n<m}\prod_{i=1}^d\phi_{u_i}(x_i).
$$

These functions take values in $[0,1]$ and are nondecreasing in every parameter. They have Fourier height at most $R$. Their differences $g_n$ for two coordinatewise ordered parameter vectors belong to $[0,1]$ and satisfy the coefficient bound of §1, because the modulus of each Fourier coefficient of either product is at most one. This includes a single product, by using the all-zero parameter for the lower vector. Use only $a\le n<H$ and let $\rho H=\sum_n\mathbb E g_n(X_n)$.

We prove, for all integers $1\le p\le j$,

$$
\left\|\sum_n(g_n(X_n)-\mathbb E g_n(X_n))\right\|_{2p}
\ll_{Q,b,d}\sqrt{pH}\,\rho^{1/4}+(j+1)^5.
\tag{5}
$$

For each $n$, view $g_n(b^nz+Q u)$ as a function of Haar $u$. Write $g_{n,k}$ for its conditional mean on the partition by the first $k$ base-$b$ digits of each coordinate of $u$, and $g_{n,0}=c_n$. There is a bound, uniform in endpoints and shifts,

$$
\|g_n(b^nz+Q\,\cdot)-g_{n,k}\|_1\le C_Q b^{-k}.
\tag{6}
$$

Indeed, couple two samples in the same digit cell, with the first sample Haar and the second conditionally Haar in that cell. For a nonzero row $Q_i$, their images on the circle differ by at most $\|Q_i\|_1 b^{-k}$ in circular distance. The first image is uniform. For an unsmoothed interval the indicators can differ only when this image lies that close to an endpoint, an event of probability at most $4\|Q_i\|_1 b^{-k}$. This bound holds after any common shift. Integrating it against the Fejér probability kernel gives the same bound for $\phi_u$. A zero row contributes zero oscillation. The difference of two products is handled by telescoping each product and using factors bounded by one. Jensen's inequality for the conditional second sample then gives (6). This argument also applies when $S_L$ is a point.

The increment $g_{n,k}-g_{n,k-1}$ has mean zero, absolute value at most one, and variance at most $\min(2c_n,C'_Q b^{1-k})$. The first bound on the variance uses the nonnegativity of the two means, and the second uses (6) at both levels. Evaluate this increment at $b^nU$. It then uses only digit positions $n+1,\ldots,n+k$ of $U$. The increments for $n$ in one residue class modulo $k$ are independent. For independent centered variables bounded in absolute value by one, with sum of variances $V$, the $L^{2p}$ norm of their sum is $O(\sqrt{pV}+p)$ with a universal constant. To see this, expand the exponential series, use $|\mathbb E X^s|\le\mathbb E X^2$ for $s\ge2$, and bound the logarithm of the product of moment generating functions by $O(t^2V)$ for $|t|\le1/2$. Exponential Markov bounds at $t$ proportional to $\min(u/V,1)$ give two-sided tails $2\exp(-c\min(u^2/V,u))$. Integrating gives the norm bound by the factorial estimates for the resulting Gaussian and exponential integrals. If $V=0$ the sum is zero.

By Minkowski and Cauchy–Schwarz across residues the $k$th level costs at most

$$
C\left(\sqrt{kp\min(2\rho H,C'_Q H b^{1-k})}+kp\right).
$$

Use $\min(A,B)\le\sqrt{AB}$ and sum the square-root terms over $k\ge1$ to get $O_{Q,b,d}(\sqrt{pH}\rho^{1/4})$. Truncate the digit levels at $k_0=2p(3j+\lceil\log_2(C_Q+1)\rceil+1)$. The discarded term has norm at most $H(C_Q b^{-k_0})^{1/(2p)}\le H^{-2}$ by (6), boundedness, and Minkowski. The additive costs through $k_0$ are $O_{Q,b,d}(p k_0^2)=O_{Q,b,d}((j+1)^5)$. This proves (5), including varying deterministic time masks and coordinates that are constant on the coset.

## 3. Chaining all rectangles and prefix lengths

For each $j$ use the finite endpoint grid $\{0,H^{-6},2H^{-6},\ldots,1\}$ in every coordinate, together with all prefix lengths $m\le H$. Define the continuous function of the chart suffix

$$
M_j(f)=\max_{m,u}\left|\sum_{0\le n<H}
  \bigl(G_{m,u,n}(b^nf)-P_L G_{m,u,n}(b^nz)\bigr)\right|.
\tag{7}
$$

Put $p_0=1+\lceil\log_2(j+1)\rceil$. We show $\|M_j(f)\|_{2p_0}\ll_{f,b}\sqrt{Hp_0}$. Work first on the late times $a\le n<H$, for large $j$ with $p_0\le p_*$. Bracket the parameters using their cumulative means in the reference process. For each coordinate of the endpoint vector use the monotone function

$$
u_i\longmapsto H^{-1}\sum_{a\le n<H}\mathbb E\phi_{u_i}(X_{n,i}).
$$

For the time parameter use $H^{-1}\sum_{a\le n<H}1_{n<m}$. At level $\ell$ group each of these finite parameter lists according to $\lfloor 2^\ell t\rfloor$ of its cumulative mean $t$. In any nonempty bin use its first and last parameters as brackets. This works also at jumps and plateaus of the mean, including a last bin at $t=1$. For any parameter vector its lower brackets increase and its upper brackets decrease with refinement. Differences along either chain, given the positive orientation, are the ordered differences of §2. Each level $\ell\ge1$ has at most $2(2^\ell+1)^{d+1}$ different chain increments, since each bin has a unique parent in each coordinate. Start both chains at the all-zero function before level zero. At level zero the single-product differences have total mean at most $H$ and there are at most $2(2^0+1)^{d+1}$ of them.

For a chain increment at level $\ell\ge1$ its total mean satisfies $\rho\le(d+1)2^{1-\ell}$. Telescope the difference of its products and time masks, bounding each remaining factor by one. Each marginal change lies in a single parent bin, which gives the stated bound after summing the expectations. At level $j$, the total mean of the difference between the final upper and lower brackets is at most $(d+1)H2^{-j}=d+1$ by the same calculation. For the empirical sum at any parameter use the lower and upper sums of its brackets, and use the bound on their reference mean difference to control the centering. Hence the late maximum in (7) is at most $d+1$ plus the sum of the maxima of absolute centered chain increments at each level $0\le\ell\le j$.

Apply (5) and the transfer in §1 to each increment with $p_\ell=\min(p_0+\ell,p_*)$. Its chart $L^{2p_\ell}$ norm is bounded by

$$
C_{f,b}\bigl(\sqrt{p_\ell H}\,2^{-\ell/4}+(j+1)^5\bigr).
$$

The $L^{2p_0}$ norm of the maximum over all $B_\ell\le2(2^\ell+1)^{d+1}$ increments is bounded by $B_\ell^{1/(2p_\ell)}$ times the individual bound. In the uncapped case $p_\ell\ge 1+\ell$. In the capped case $p_\ell\ge j/(2E)$ for large $j$ and $\ell\le j$. Both bounds keep the factors uniform in $j,\ell$. Summing the norms gives $O_{f,b}(\sqrt{Hp_0}+(j+1)^6)$ by the geometric weight $2^{-\ell/4}$. Restoring the initial times adds at most $a$. The two extra terms are $O_{f,b}(\sqrt H)$, proving the bound on (7). These cumulative-mean brackets serve only to prove the estimate. Evaluating (7) uses the entire fixed finite grid.

## 4. Total tests and the constant directions in the tower

For integers $C,B\ge1$ enter the potential with summands $(M_j(f)/(C\sqrt{Hp_0}))^{2p_0}$, localized to the chart cylinder. Formula (7) is a finite maximum of computable continuous expressions. In each projected polynomial the finite test $h\in L$ is decided by quantifier elimination over the preceding field, and the coefficients and phases can be evaluated to arbitrary precision. The chart derivative bounds and finite frequency cutoffs give effective moduli. The shrinking cylinder diameters give effective quadrature of every finite sum. There is an integer $C$ with the summand expectation at most $2^{-2p_0}\le(j+1)^{-2}$ on the fresh suffix for all $j\ge B$ for some integer $B$.

For any guess $(C,B)$ and error $2^{-s}$, truncate at $J=\max(B,2^{s+v})$ if conditioning on a prescribed prefix of length $v$ (use $v=0$ without conditioning). This is total for every pair. For the good pair the unconditional tail after $J$ is at most $1/J$, and conditioning costs at most $2^v$. In particular the strategy never searches for a valid oscillatory exponent or decides a bracket bin by comparing computable real means. The fair pool of GF-101 D5, with the author's field and type tests retained, makes all valid potentials finite at the selected code. Therefore at every matching chart the selected tuple satisfies $M_j(f)\ll_{f,b}\sqrt{Hp_0}$ pointwise. The existence proof for the good pair leaves its numerical values undetermined. [GF-101, D5](../phase31/cap-two-fields.md#d5-fair-selection-including-unknown-zero-cylinder-masses) · [Author proof, finite-type induction](constructive-normality.md#3-effective-type-and-the-one-missing-calibration)

For a circular rectangle $A$ let $\Phi_{A,j}=F_R^{\otimes d}*1_A$. The chart's pointwise bound applies to these smoothed rectangles with arbitrary endpoints. For an anchored rectangle, rounding to the fixed grid changes its smoothed indicator in supremum norm by at most $d R H^{-6}$, since $\|F_R\|_\infty\le R$. It changes a centered prefix sum by at most $2d H R H^{-6}$. General circular rectangles split into at most $2^d$ ordinary rectangles, and each ordinary rectangle is a signed sum of at most $2^d$ anchored ones. Thus the bound is uniform over these rectangles and times $m\le H$.

Write $K_0=\mathbb R_{\rm alg}$ and $L_0(y)=\{h\in\mathbb Z^d:h\cdot y\in K_0\}$. Maintain the following bound for **all** tuples $y$ at every stage, including dependent tuples.

$$
\sup_{A,\,m\le H}\left|\sum_{n<m}(1-P_{L_0(y)})\Phi_{A,j}(b^ny)\right|
\ll_{y,b}\sqrt{Hp_0}.
\tag{8}
$$

At the algebraic stage the projection is the identity. At a matching chart in the next stage, the local estimate just proved bounds the contribution from $1-P_L$. Indeed $P_L\Phi_{A,j}(b^n y)=P_L\Phi_{A,j}(b^n z)$ by equality of the retained phases. Also

$$
L_0(y)=L\cap L_0(z).
$$

A nonconstant algebraic combination $h\cdot f$ cannot specialize to an element $c\in K$ at the chosen suffix point. Its level set at $c$ on the chart is semialgebraic over $K$, and analyticity and nonconstancy give no interval of solutions. It is therefore finite with all points in $K$ by real closed quantifier elimination. The chosen suffix point is transcendental over $K$, since the generator is and the cylinder change is invertible over the rationals. Constant combinations specialize to their value at $t_0$. This proves the lattice identity.

On trigonometric polynomials the projection identity is $P_L P_{L_0(z)}=P_{L\cap L_0(z)}$. Consequently the remaining term in (8) is exactly

$$
\sum_{n<m} P_L(1-P_{L_0(z)})\Phi_{A,j}(b^nz).
$$

Average the old bound for $z$ over translations by $S_L$. The translation of $\Phi_{A,j}$ is the same smoothing of a translated circular rectangle. The old bound is uniform over those rectangles at the same scale, so it also bounds the average. This proves (8) inductively. The chart lattice preserves its full phases in the transferred moments, and the induction retains all previous nonalgebraic directions without an absolute-value sum over their individual harmonics.

## 5. Returning to unsmoothed boxes

For an eligible tuple $L_0(y)=\{0\}$, so (8) centers each smoothed box at its volume. Take $H/2<N\le H$. Expand or contract every circular interval of a box by $\delta=H^{-1}$ at both endpoints, allowing the full circle or the empty interval. The product Fejér kernel has mass $O_d((R\delta)^{-1})$ outside the shifts with each circular distance less than $\delta$. Indeed $F_R(t)\le1/(4R|t|^2)$ for $0<|t|\le1/2$. Convolving the expanded and contracted boxes thus brackets the unsmoothed indicator with pointwise additive errors $O_d(H^{-3})$, including endpoints. Their volumes differ from the original by at most $2d\delta$. The total bracket and volume error at length $N$ is $O_d(1)$. Divide (8) by $N$ to obtain (1).

## Finite controls

**Finite certificate.** The Hail command `python3 -B scripts/phase34_rectangle_followup.py` checked 1,548 exact mixed-frequency bounds for the derivative span of $(t,\sqrt{2}t,t+c)$ and 1,176 nested cumulative-mean brackets with atoms, plateaus and a terminal bin. The full moment and selection arguments are the paper proof above. [Exact controls](../../scripts/phase34_rectangle_followup.py)
