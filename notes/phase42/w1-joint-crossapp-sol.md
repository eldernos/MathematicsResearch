# Phase 42 · Wave I · Campaigns V and VI · Tracks G and H

Assignment `W1-GH-JointCrossApp-Sol`, based on `eb33c1803a9f890a88fc9037f0f5de27de94f154`.

## §6 structured header

- **Exact mathematical target.** Compute the entropy ranks and redundancy of correlated ray tuples. Find low-information collective remainders or an obstruction to their transfer. Normalize classical denominator costs by actual correct radix digits. Improve the Stoneham, cubic Lambert and cap-$M$ frontiers and identify applications in the fixed benchmarks.
- **Established inputs.** GF-258 supplies the cell moment law and rank integral, GF-199 supplies nested-tail packing, GF-233 supplies the ordinary log height, and GF-260–262 supply the Stoneham, classical and cap-$M$ transfers. The mixed product uses ST-35 and the single-plateau bound from Phase 16. [GF registry](../../docs/registry/GF.toml) · [Phase 41 joint cells](../phase41/w1-joint-cell-packets-sol.md) · [Phase 41 frontiers](../phase41/w1-stoneham-classical-sol.md)
- **Current decisive obstruction.** A sparse reset schedule with growing denominators can carry full digit entropy. The classical log's natural phase keeps its growing odd height after finite ray removal. Comparable Stoneham shells at arbitrarily high depths, the prescribed reciprocal start, and a cubic cut with small depth-weighted real tail require further control.
- **Proposed method.** Rationalize cyclotomic moment rows and use independent choices in subspaces. Construct unweighted positive resets by pairing equal reciprocal sums. Evaluate arithmetic costs on seam-safe subsequences. Lift both local roots for mixed shells, and use the cap-$M$ pressure comparison and direction-uniform Fourier decay.
- **Independent alternative.** For a full logarithm remainder, bound its number of aligned phase cylinders directly. For the mixed product use integer-prefix density. For the cube use small positive weighted tails without requiring an empty support interval.
- **Weakest sufficient new theorem.** A positive lower density of covered aligned starts, with phase language exponent $<1$ uniformly as the word length grows, suffices for a strict upper bound on strong dimension. For binary reciprocal Stoneham, a single prescribed rational orbit estimate on each scaled prefix suffices, as specified in §5. A sequence of cube cuts with $3^{e_M}\tau_M\to0$ suffices for irrationality.
- **Evidence classification.** **Paper proof** identifies deductions below, including deductions from prior Lean-supported results. **Finite certificate** identifies exact replay. **External input** identifies published results invoked in the deductions. **Conditional** marks statements with an unresolved hypothesis and **Open** marks unresolved conclusions. Cross-model review is not independent human peer review.

## 1. G1–G2 · Joint ranks and rational coefficient constraints

**Paper proof.** Let $V=\mathbb Q^d$ be the coefficient space on a finite list of rays $T_{p,m,s}=\sum_{j\ge0}(mp^j)^{-s}b^{-mp^j}$, with $p\nmid b$. For a cell $u$, define $B_u:V\to W_u$ by adjoining the coordinates of all moments

$$
 \sum_m a_{p,m,s}\zeta_p^{-m}c_m(u)^{-a},
 \qquad 1\le a\le s,\qquad
 c_m(u)=mp^{\max\{j:mp^j\le u_p\}} .
$$

Here $\zeta_p$ is the Teichmüller component of $b$ at odd $p$, with $\zeta_2=1$ in the even-prime expansion. Use a rational power basis of $\mathbb Q(\zeta_p)$ for each block. This gives an explicit rational matrix. For a prescribed matrix $A$ whose columns specify the output coordinates, the projected local rank on a subset $I$ is $\rho_I(u)=\operatorname{rank}(B_uA_I)$. Rational offsets change residue phases and leave these ranks fixed. GF-258 gives the saturated integer annihilator $\ker(B_uA)\cap\mathbb Z^r$, Haar on its cosets, and $O(1/L)$ error in the entropy per length-$L$ radix block normalized by $L\log b$. The constants in the block error may depend on the fixed tuple. A rank loss on a relatively open phase cell prevents joint uniformity since the limiting law puts positive mass on a finite union of proper cosets. Full rank on all cells of positive residence time gives Haar. [GF-258 proof, including mixed orders and torsion phases](../phase41/w1-joint-cell-packets-sol.md)

For rational coefficient subspaces $V_i\subset V$, a set $I$ of slots can be made independent on cell $u$ exactly when

$$
  \dim_{\mathbb Q}\sum_{i\in J}B_u V_i\ \ge\ |J|
  \quad\text{for every }J\subseteq I .
$$

Necessity follows by taking the span of the selected images. For sufficiency, induct on the number of slots. If a nonempty proper subset is tight, choose an independent transversal there and quotient by its span. The inequalities for the union with the tight subset give the inequalities for the quotient. If all proper nonempty subsets have slack, choose any nonzero image in one slot and quotient by its line. All remaining subset dimensions drop by at most one. The one-slot case is direct. An affine condition $a_i\in v_i+V_i$ is also decidable. Use the linear span of the affine set in the dimension test, since a minor is multilinear in the $a_i$, and a minor nonzero on their spans must be nonzero on some choices in the affine sets.

A single choice works simultaneously for every pair $(u,I)$ passing the test. For each such pair take one minor that is a nonzero polynomial in the independently variable rational coefficients in bases of the $V_i$. Multiply the chosen minors. If the sum of their degrees is $D$, the product has a nonzero value on $\{0,\ldots,D\}$ in each parameter, by successive univariate interpolation. The rank and minor tests therefore decide redundancy on each cell and give a finite construction of a matrix that attains all simultaneous generic ranks. Prescribed coefficients use the represented linear matroid on each cell directly. Joint normal subtuples are selected by the common independence tests on the cells met for a positive length of time on the actual log flow. Running the tests on the whole product of the prime cells gives a sufficient certificate for any number of primes.

**Paper proof · Effective entropy extrema.** With $S_p\ge\max m$, use mantissae $t_p\in[S_p,pS_p]$ with the endpoints identified, and let $R_I(t)$ be the past average of the local rank from GF-258. Thus $R_I(t)=\int_0^1\rho_I(t\cdot x)\,dx$, where each coordinate $xt_p$ is rescaled by powers of its own prime into its shell. The joint dimension pair is $(\min R_I,\max R_I)$ on the actual closure of the rank flow. The rate spectrum fills this interval by continuity and connectedness. The conditional and mutual information rates follow by the corresponding linear combinations of projected ranks inside the integral.

For one or two primes this gives an algorithm with a rational error certificate. The two-prime rank flow is dense in the product since $\log p/\log q$ is irrational for distinct primes. Delete $x<\epsilon$ for rational $\epsilon>0$, at an error at most $|I|\epsilon$. The surviving breakpoints in $x$ are among $u_p p^j/t_p$, $\epsilon$, and 1, with only finitely many integer $j$. In the reciprocal coordinates $y_p=1/t_p$ every breakpoint is affine with rational coefficients. Cut the rational box by the finitely many ordering hyperplanes. On each resulting polytope the truncated integral is affine, so its extrema occur at rational vertices. This also gives certified outer bounds on the extrema over the actual subgroup for more primes. In that case the exact extremum formula retains the actual flow closure. I leave the general effective decision of joint cell reachability for three or more primes open. [Phase 41 log-phase law](../phase41/w1-joint-cell-packets-sol.md#3-several-primes-and-the-actual-prefix-spectrum-i5)

**Paper proof · A mixed-order four-tuple with exact spectra.** Work in base 2. Put $X=T_{3,1,1}$, $Y=T_{3,2,1}$, $Z=T_{3,1,2}$, and $W=4(28T_{5,28,1}-32T_{5,32,1})$. Consider

$$
    (X+W,\;Y+W,\;X+Y+W,\;Z).
$$

On the initial three coordinates the prime-3 row is $(a,c,a+c)$ where $a=-1/c_1$, $c=1/c_2$. Here $a,c,a+c$ are nonzero and pairwise distinct in every cell: the ratio $c_2/c_1$ is $2$ or $2/3$. The second-order rows contribute precisely the fourth coordinate. At prime 5 both seeds have torsion exponent zero modulo 4. Its row adds the direction $(1,1,1,0)$ precisely when the latest powers on the two seeds differ. Use the admissible prime-5 shell $[32,160)$ and express the flow in mantissae $t\in[25,125)$. At cutoffs $u_5=5^j t$ with $j\ge1$, both seeds have occurred and the rank-addition mask is $[28,32)$ in the mantissa. The initial cutoffs $u_5<32$ contribute a vanishing proportion. Thus every marginal is normal. If $j$ of the first three coordinates are selected and $k\in\{0,1\}$ indicates the fourth, the projected rank is $\mathbf1_{j>0}+k+\mathbf1_{j\ge2}\mathbf1_{[28,32)}$. The past mask proportion at mantissa $t$ is $(1+|[25,t)\cap[28,32)|)/t$. Its minimum is $1/28$ and maximum $5/32$. Consequently the whole tuple has

$$
 (\dim_J,\operatorname{Dim}_J)=(2+1/28,\ 2+5/32)
$$

in bits per binary position. Every pair among the first three has rates from $1+1/28$ to $1+5/32$, with mutual-information rates from $27/32$ to $27/28$ bits per position. Each pair involving $Z$ is jointly normal. In particular the conditional information rate of the third coordinate given the first two is zero throughout the spectrum. Adding further coordinates supported at distinct new primes gives arbitrarily long normal-marginal tuples with each extra rank identically one. [Prime-5 mask construction](../phase40/w1-cyclotomic-classical-sol.md#spectrum-on-the-actual-log-phase-subgroup)

**Finite certificate.** The replay checks all 8,192 projections on the two integer cell grids. It then computes the prime-5 mask from the latest events on both rays for cutoffs in $[32,5^{26})$. At the event and shell boundaries for $N\in[5^e,5^{e+1}]$, $8\le e\le25$, it computes the finite-prefix extrema and recovers the exact limiting endpoints $1/28$ and $5/32$ by restoring the geometric mass of earlier shells.

## 2. G3–G4 · Positive collective resets and growing lattices

**Paper proof · Four unweighted log rays.** In base 2 let $T_m=T_{3,m,1}$. These are the disjoint positive sub-sums of the Taylor series $\log 2=\sum_{3\nmid m}T_m$. For integer $n\ge1$ put

$$
 (u,v,w,z)=(12n+1,12n+7,12n+13,12n+25),\quad q=uv wz .
$$

Take the four seeds $(q+d)/2$ for $d=u^2wz,v^2wz,uv w^2,uv z^2$. All seeds are $1\bmod3$. The first pair is even and the second odd, since $q\equiv3\bmod4$ and the respective divisors are $1$ and $3\bmod4$. For each complementary divisor pair $d,d'$, $dd'=q^2$ implies $2/(q+d)+2/(q+d')=2/q$. The signed sum $\sum_m(-1)^m/m$ therefore vanishes. Write $m_-=\min m$, $m_+=\max m$, and $\Delta=m_+-m_-$. The spread satisfies $m_+/m_-<2$ for $n\ge1$ and tends to 1. Indeed $d/q$ runs over $u/v,v/u,w/z,z/w$, all in $(1/2,2)$ with each reciprocal pair giving seed ratio $\max(d/q,q/d)<2$. The extrema also come from one reciprocal pair. No proper nonempty subset has zero signed sum. For one seed this is immediate. Two seeds of opposite parity have distinct denominators, and two seeds of equal parity give terms of the same sign. The three-seed sum is the negative of the remaining singleton.

On every completed layer $j$, $2^{-m3^j}\equiv(-1)^m\bmod 3^{j+1}$, by applying the binomial theorem to the principal unit. Thus the layer's rational sum is 3-integral after the factor $3^{-j}$ is included. Multiplying by the fixed gauge $\operatorname{lcm}(m)$ and shifting by the end position $m_+3^j$ gives an integer packet. The rank is zero during gaps between successive layers and one inside $[m_-3^j,m_+3^j)$. By the scalar case of §1 the unweighted positive sub-sum $U_n=\sum_mT_m$ has the exact pair

$$
    (\dim_{\rm FS},\operatorname{Dim}_{\rm FS})(U_n)
     =\left(\frac{\Delta}{2m_-},\frac{3\Delta}{2m_+}\right).
$$

Both rates are positive and tend to zero as $n\to\infty$. Each constituent ray is normal. The proof uses the common one-dimensional pole and its cancellation. For an actually jointly normal tuple no nonzero fixed rational gauge has this effect: after clearing denominators the resulting nonzero integer character pushes Haar to Haar. More generally, if a jointly normal $r$-tuple is decomposed coordinatewise as $H+R$, then $\dim_J(H)+\operatorname{Dim}_J(R)\ge r$. A word in a sum is specified by the two addend words and a bounded carry choice. Apply the aligned entropy inequality along the subsequence minimizing the head rate. This makes explicit the joint entropy budget even when the remainder has dependent coordinates. GF-199 still bounds distinct nested power-of-two tails of the complete Taylor series by pairwise strong-dimension sum at least one. The four-ray groups are finite sub-sums with a different selection criterion. [GF-199 and GF-258](../../docs/registry/GF.toml)

**Finite certificate.** The replay checks exact packet integrality at five scales and nonvanishing of the signed sum on every proper nonempty subset for each of thirty groups.

**Paper proof · A growing-grid transfer test.** Fix an aligned word length $L$. Suppose the aligned starts where the shifted remainder is within $C b^{-L}$ in circle distance of a set of $M_L$ phases have lower density $d_L$ over prefixes of length $N$ as $N\to\infty$. The set can be any union of finite rational grids or partial grids and may change with $L$. At such starts there are at most $(2\lceil C\rceil+3)M_L$ possible $L$-words. On all other starts there are $b^L$ possibilities. The binary entropy of the split costs at most $\log 2$, so

$$
 \operatorname{Dim}_{\rm FS}(R)
 \le 1-d(1-\alpha),\qquad
 d=\liminf_L d_L,\quad
 \alpha=\limsup_L\frac{\log M_L}{L\log b}<1.
$$

This includes approximate resets and defective starts. For instance $M_L\le\sum_{q\in\mathcal Q_L} q$ when the phase set is a union of complete grids indexed by denominators $\mathcal Q_L$. Residual carries require only the stated circle distance, so the criterion also applies when only a bounded part of the denominator grid is occupied at each precision. If a normal head is available, the aligned entropy inequality gives lower dimension of the sum at least $d(1-\alpha)$. Zero strong dimension of the remainder suffices for normality transfer using finite-state entropy at maximal lower dimension. [Aligned entropy characterization](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf)

Sparse defects plus a subpower denominator at each cut can still produce a normal number. An explicit example is $R=\sum_{k\ge1}3^{-k}2^{-E_k}$, $E_k=2^{2^k}$. For $E_k\le n<E_{k+1}$ its shifted prefix has exact denominator $3^k$, since its last term has unit numerator modulo 3 and all earlier terms have smaller ternary depth. The shift tail is $O(3^{-k})$. The doubling orbit occupies the whole unit group modulo $3^k$: 2 is primitive modulo 9 and the order lifts by a factor 3 at each step by the binomial theorem. The full cycles converge to Haar with interval error $O(3^{-k})$, while an incomplete cycle costs $O(3^k)$ in the number of starts. For $N\in[E_K,E_{K+1})$ the total incomplete-cycle cost is $O(3^K)=o(N)$. Discarding any fixed number of early blocks proves normality. In this example the denominator is $n^{o(1)}$ and each prefix phase evolves by exact doubling except at $O(\log\log N)$ injections through $N$. The growing-grid test uses cylinder complexity in the order $N\to\infty$ first, $L\to\infty$ second.

**Paper proof · Classical obstruction.** For the natural Taylor remainder of $\log 2$ after any fixed finite ray extraction or rational gauge adjustment, the log odd denominator of the shifted prefix is still $N+o(N)$. At each prime the denominator height of a difference is at least the positive part of the height of the original minus that of the removed term, as follows from the denominator bound for a sum. The whole removed shifted prefix has log odd height $O(\log N)$. The same argument applies to any correction having $o(N)$ log odd height, including moving corrections whose denominators divide a fixed-support product with $o(N)$ log height. More directly, the retained prime mass in $(N/2,N]$ alone is $(1/2+o(1))N$ in the natural geometry whenever that interval lies outside the correction's support, since the term at each such prime is its only multiple. At fixed word length this precludes exact membership of any late cut in the proposed finite union of rational grids. The unresolved hypothesis for approximate grids is whether their $b^{-L}$ neighborhoods cover a fixed positive lower density of aligned starts with $M_L\le b^{(1-\epsilon)L}$. The height bound leaves that question open. [GF-233 height law](../phase40/w1-packets-information-sonnet.md#4-barriers-for-classical-tails-g3)

**Open.** A strong-dimension bound below one for the full classical remainder after subtracting a normal finite head, and binary normality of $\log 2$, remain unresolved.

## 3. H1 · Classical costs per correct digit

**Paper proof · Digit transfer convention.** For rational approximants $S_X\to x$ with $|x-S_X|=\exp(-\lambda X+O(\log X))$, let $\ell_X$ count common leading fractional radix-$b$ digits. Assume $x$ is irrational, the integer parts agree eventually, and successive native cutoffs satisfy $X'-X=o(X)$. Then $\ell_X\le(\lambda X+O(\log X))/\log b$, and along an unbounded subsequence equality holds to first order. For fixed $0<\eta<1$ put $m_X=\lfloor(1-\eta)\lambda X/\log b\rfloor$. If all sufficiently late comparisons failed at length $m_X$, each gives a grid point of denominator $b^{m_X}$ within $|x-S_X|$ of $x$. Two consecutive such grid points lie on the finer grid, and their separation is $o(b^{-m_{X'}})$. They must coincide. Their error tends to zero, which would make $x$ rational. Diagonalize in $\eta$ to obtain the claimed subsequence. A denominator asymptotic $\log Q_X\sim cX$ on the cutoff sequence thus costs $c\log b/\lambda$ nats per common digit along the subsequence. If only a bound on an individual prime depth is available, apply the same comparison to that part of the cost.

### BC-23 and BC-26 · First odd-band elimination and full cost

**Paper proof.** Write $A(t)=\arctan t$ and $H(t)=2\operatorname{atanh}(\sqrt3\,t)/\sqrt3$ for the arguments below. The addition laws give

$$
\begin{aligned}
 \pi/4 &= A(1/2)+A(1/3)=2A(1/3)+A(1/7),\\
 L(1,\chi_{12}) &= H(1/3)=H(1/5)+H(1/6).
\end{aligned}
$$

The first uses $A(1/2)=A(1/3)+A(1/7)$ and the positive acute branch. For the second, $(1/5+1/6)/(1+3/(5\cdot6))=1/3$ and $H(1/3)=\log(2+\sqrt3)/\sqrt3$. At odd $m=2j+1$, the following two rows have these values and vanish at $m=1$.

$$
\begin{aligned}
 a_m&=\frac{-17(-1/4)^j+12(-1/9)^j+5(-1/49)^j}{m},\\
 l_m&=\frac{(22/3)(1/3)^j-4(3/25)^j-(10/3)(1/12)^j}{m}.
\end{aligned}
$$

The first is 35 times the faster arctangent identity minus 34 times the slower. The second is 11 times the native hyperbolic identity minus 10 times the split. The normalized magnitude factor after removing the leading geometric term lies between $1/2$ and 1 for $j\ge1$ in both rows. The first row therefore alternates with strictly decreasing magnitudes and starts positive at $m=3$. The second stays positive for all $m\ge3$. All odd partial sums at cut $m\ge3$ are positive. The true truncation errors are $\Theta(2^{-X}/X)$ and $\Theta(3^{-X/2}/X)$ at odd native cut $X$. The alternating-row lower bound uses the leading omitted term minus the next.

For primes $\sqrt X<p\le X$ outside the fixed supports, the multiple $m=ps$ contributes $p a_{ps}\equiv(-1/p)a_s$, or $p l_{ps}\equiv(3/p)l_s\bmod p$, with the symbols Legendre symbols. Each geometric ratio is the corresponding square class times a rational square, and $s$ is odd. Thus the first band $(X/3,X]$ has no contribution. Below it each fixed shell $\lfloor X/p\rfloor=h\ge3$ retains the pole for all sufficiently large primes because the indicated rational partial sum is nonzero. Fixed shell summation by the prime number theorem, then taking more shells, yields log denominator $X/3+o(X)$ away from the fixed supports. At primes $\le\sqrt X$ outside those supports the lcm bound gives total $O(\sqrt X\log X)$. [Phase 41 half-exponent band transfer](../phase41/w3-cross-track-exploitation-astra.md#prime-bands-that-cancel-identically)

The fixed-prime contributions are visible on a dense enough cutoff sequence for actual digit transfer. In the arctangent row take odd $X\equiv1\bmod42^k$ with $3^k\gg\log X$. For $p=3,7$ only the associated single node has a linear $p$-depth. Its term at the cut dominates all earlier terms at $X-2d$: for $2d<p^k$ the earlier valuation of $X-2d$ is $v_p(2d-1)<2d$, and for $2d\ge p^k$ the leading-depth drop exceeds $\log_p X$. In the binary place all $m$ are odd and one node is dominant. The depths at $2,3,7$ are $X-1,X-2,X-1$, respectively, for all sufficiently large such cuts.

For the hyperbolic row take $X=2J+1$ with $30^k\mid J$ and $3^k\gg\log X$. The binary and quinary leading depths are $2J-1$ and $2J$. At 3 the two nodes of slope $J$ combine in the numerator as $22\cdot4^j-10$, divisible by 3 for every $j$ and of exact valuation one for $j=J\equiv0\bmod3$. For $j=J-d<J$, the depth is at most $J-d+v_3(2J+1-2d)$, which is below $J$ by the same congruence argument and $v_3(2d-1)<d$. The remaining node is 3-integral apart from its index. The final depth at 3 is $J$. For either cutoff rule, take $k$ on a dyadic epoch $2^e\le X<2^{e+1}$ large enough that $3^k\ge(e+1)^2$, with $k=O(\log e)$. This gives polylogarithmic gaps inside and across epochs. Irrationality used in the digit comparison follows for $\pi/4$ from transcendence of $\pi$, and for $L(1,\chi_{12})$ from Hermite–Lindemann applied to its logarithm of an algebraic number.

Consequently the **full** costs in nats per common binary digit along seam-safe subsequences are

$$
 \begin{array}{c|c|c}
   &\text{away from fixed primes}&\text{full}\\ \hline
 \pi/4 &1/3&\log42+1/3\\
 L(1,\chi_{12}) &2\log2/(3\log3)&
       2\log2\,(\log2+\tfrac12\log3+\log5+1/3)/\log3 .
 \end{array}
$$

In base $b$ multiply these costs by $\log b/\log2$. Eliminating the prime band in these two rows comes with new fixed-prime costs. For instance the native row for $L(1,\chi_{12})$ has full coefficient $\tfrac12\log3+1$ per $X$ by the same pole proof, at the same real tail scale, whereas the new row has coefficient $\log2+\tfrac12\log3+\log5+1/3$.

**Finite certificate.** The script checks 288 polar congruences, positivity of bounded prefix sums, and six fixed-place depths at sample cutoffs.

### BC-16–18 · Exact Padé coprimality classes

**Paper proof.** Let $Q_n(x)$ be the Phase 39 diagonal Padé denominator and $q_n(x)$ its positive reduced denominator for $x=-1,1,2$. For each odd $p\mid b$, set

$$
 S_{x,p}=\{r\in\{0,\ldots,p-1\}:\ Q_{\min(r,p-1-r)}(x)\ne0\bmod p\}.
$$

For all $n\ge2$, $\gcd(q_n(x),b)=1$ holds exactly on the CRT classes with $n\bmod p\in S_{x,p}$ at every odd $p\mid b$, with the additional restriction $n\bmod3\in\{0,2\}$ when $x=2$ and $2\mid b$. The reflection polynomial gives the odd-prime test and the consecutive-row determinant excludes any odd common factor of the unreduced numerator and denominator. For $x=\pm1$ both are odd. For $x=2$ put $V_n=2^{-n}Q_n(2)$; it satisfies $V_{n+1}=(2n+1)V_n+V_{n-1}$ with $V_0=1,V_1=0$. Modulo 4 one period is $(1,0,1,1,0,1,3,0,3,3,0,3)$. This is a complete period because the adjacent pair and the coefficient parity class return after 12 steps. The exact gcd of the unreduced row is $2^n$ off $n\equiv1\bmod3$ and $2^{n+1}$ on it. Thus at the latter indices the reduced denominator remains even. Every odd-prime allowed set contains 0, so multiples of the combined CRT modulus give a progression with unbounded $q_n$. Prime powers in $b$ impose only the displayed tests. [Phase 39 Padé reflection and gcd](../phase39/w1-classical-general-sol.md#k2-a-residue-reflection-and-determinant-for-exponential-padé-approximants)

On each allowed progression the integral remainder gives $|e^x-P_n/Q_n|=\Theta(1/(nq_n^2))$ and $\log q_n=n\log n+O(n)$. Hence at least $L_n=\lfloor\log_b(nq_n)-C_x\rfloor$ common leading digits are certified by the distance $1/q_n$ from any shifted rational to an integer. The full and off-radix costs per digit **at this certified length** both tend to $\log b$ nats. The seam-safe subsequence argument also applies with error exponent $2\log q_n+\log n+O(1)$ in place of $\lambda X$, since gaps of the log heights on a fixed CRT progression are $O(\log n)$. It gives a subsequence with $(2+o(1))\log_b q_n$ common digits and cost $(\log b)/2$. This subsequence is obtained by irrationality, without a numerical onset. The uniform $L_n$ guarantee rules out eventually periodic competitors with $u+d\le\log_b L_n-\log_b\log L_n-O(1)$ by the rational separation inequality $b^{u+d}<b^{L_n}/q_n$. Here $u,d$ are the preperiod and positive period. [Phase 40 remainder estimates](../phase40/w1-cyclotomic-classical-sol.md#m5-prescribed-radix-padé-residues-and-cahens-period-congruences) · [GF-261 scope](../../docs/registry/GF.toml)

**Finite certificate.** The script tests 2,310 odd-prime reductions and the binary residue test through $n=71$.

### BC-12 and BC-22 · BBP cost on a common digit scale

**Paper proof.** For the Phase 41 rows $G,T,W$, the native cut is $X=120N$. The next block begins at a scale $2^{-X/2}$. A nonzero repeated row has tail $\Theta(2^{-X/2}X^{-s-j_0})$, where $j_0$ is the first nonzero moment of the exponentially decaying sequence of coefficients beyond the cut after removing the common $2^{-X/2}$. Such a moment exists since the exponential generating function is analytic near zero and the series in $e^t$ cannot vanish identically. Expanding $(X+j)^{-s}$ through order $j_0$ gives the tail estimate by summability of the weighted moments. The three values are irrational by the classical results for $\pi$ and $\zeta(3)$. Along seam-safe subsequences with $(1+o(1))X/2$ common binary digits, the GF-261 odd costs are respectively $4/5,6,3$ nats per digit. Native binary depth is at most $X/2+O(\log X)$, as follows by clearing each term's binary geometric weight and the index factor. Thus the full cost is at most the odd cost plus $\log2+o(1)$ per correct digit. Shifting by the common digit length leaves at most $o(X)$ binary log-height. These costs apply to native approximants. Joint cancellation of Weyl sums on a tail-compatible diagonal remains **Open**. [Phase 41 four-band and order-three proofs](../phase41/w1-stoneham-classical-sol.md#5-p1-and-p2--four-prime-bands-for-pi2-order-three-and-the-bbp-quotient)

The log-denominator costs per common binary digit come from the ratios $(2X/5)/(X/2)=4/5$, $(3X)/(X/2)=6$, and $(3X/2)/(X/2)=3$. One bit equals $\ln 2\approx0.693$ nats, so divide these costs by $\ln 2$ to express them in bits of log-denominator per common binary digit. The ratios measure denominator size at the stated approximation accuracy.

**External input.** The band asymptotics use the prime number theorem. The irrationality comparisons use Lindemann and Apéry, and the BBP values use the published Adegoke and Borwein–Bradley identities listed in the Phase 41 proof. [Prime number theorem](https://dlmf.nist.gov/27.2) · [Phase 41 external inputs](../phase41/w1-stoneham-classical-sol.md#5-p1-and-p2--four-prime-bands-for-pi2-order-three-and-the-bbp-quotient)

## 4. H2 · Parameter-two polynomial degrees and mixed Stoneham shells

**Paper proof · Why cyclic descent depends on the degree.** For an odd prime $p$ write $d=\sum_i d_i p^i$. Partition the $d$ labeled coordinates of the leading Kraft mass into $d_i$ blocks of size $p^i$. Rotate each block independently. Every orbit of size greater than one has size divisible by $p$, and each orbit has a constant total deficit. Thus the Kraft orthant numerator, or its generating series in the total deficit, reduces modulo $p$ to the contribution of tuples constant on each block. After replacing the weight parameter by 2, the fixed block of size $p^i$ has weight $2^{p^i v}\equiv2^v\bmod p$ and consumes $p^i 2^{-v}$ of the budget. The substitution at 2 is valid because the orthant generating function is rational with denominator a power of $1-z$, as is the fixed-block generating function with denominators $1-z^{p^i}$. These factors are units modulo $p$. This gives the weighted base-$p$ digit reduction for every $d$. If $d=e p^r$ with $e<p$, dividing the budget by $p^r$ recovers the single smaller shell of degree $e$. For $d=2^r$ an odd prime cannot give a common reduction factor. At $p=2$ direct evaluation kills all terms with positive total deficit, so its fixed-point residue gives zero throughout the shell for $d\ge2$. Dividing first by the common power of 2 requires control of the free-orbit contributions. [Phase 17 descent and free-orbit obstruction](../phase17/dyadic-stoneham-classification.md#a18-powers-of-two-degree-128-and-the-mechanism-of-the-maximal-loss)

**Paper proof · Degree 130 and a further cyclic-descent family.** In every odd radix $b\ge3$, every rational polynomial of exact degree $130$ or $4\cdot178481^r$, $r\ge0$, has a normal value at $\alpha(b,2)=\sum_{j\ge1}2^{-j}b^{-2^j}$. The new pair $(4,178481)$ gives new degrees for $r\ge1$ by the first-order descent of Phase 17 Theorem 4. Phase 17 Certificate 5.1 already gives degree 4 (the case $r=0$) and families $4\cdot p^r$ at other primes. [Phase 17 classification](../phase17/dyadic-stoneham-classification.md)

**Finite certificate.** For degree $130$, the replay partitions $[1,2)$ into 331 dyadic cells at precision $2^{921}$. The least and greatest binary losses are 791 and 920, and the latter is first attained at $259/256$. A live term in state $(a,n)$ has at least $a-n$ positive deficit coordinates. The Phase 17 minimum orbit valuation at the first power of two at least $n+1$ gives a second bound. The larger bound controls variation throughout that live interval and justifies cutting the partition whenever the evaluated valuation is smaller than the remaining variation. At a prefix containing the $130$-th binary one including the integer digit, Kraft sums of 130 powers cannot distinguish further digits. The script checks the interval coverage and excludes a zero residue on every leaf.

For the descent family, the replay is specific to $(e,p)=(4,178481)$. Trial division certifies $178481$ prime and the degree-four mod-$178481$ automaton has 27,100 reachable rows, all with nonzero output. The live transition at binary digit $c$ replaces $M_a(n+f)$ by its zero-deficit count terms $\binom a m 2^{a-m} M_{a-m}(2(n-m)+c+f')$. A state at or above its full budget absorbs to $(-1)^{a-m}$. Dyadic cuts cover all outputs because a Kraft cut truncates after its fourth binary one. Cyclic descent therefore gives no zero at any shell cut in degree $4\cdot178481^r$, with the scaling multiplier a unit. For each fixed degree the truncation space is compact and the mass is 2-adically continuous there, so nonvanishing gives a bounded loss. Both conclusions use the prior leading-pole transfer to polynomial normality. The degree-256 partition attempt at precision $2^{2304}$ ended before coverage was certified. Degree 256 and the general power-of-two family remain **Open**. [Leading-pole normality transfer](../phase17/dyadic-stoneham-classification.md#part-a1-the-leading-mass)

**Paper proof · Comparable shells.** For $x=\alpha(2,3)\alpha(2,5)$ the certificate here gives

$$
    D^+(x;2)\ \le\ \frac4{11}+\frac{285}{10^{47}}.
$$

Use the Phase 16 bounded-denominator transfer and retain the bulk of a prefix after deleting $n<\delta N$ and the strips $3^K>(1-\eta)n$ or $5^L>(1-\eta)n$, where $3^K,5^L$ are the largest powers at most $n$. Set $\eta=10^{-45}$, $\delta=10^{-46}$. The strip cost is at most $(11/4)\eta+o(1)$ by the geometric sums of axis powers. The retained shape deficits satisfy $a\le65$, $d\le95$, since every opposite-axis power at most $\eta n$ is included, and the possible offsets of retained shells satisfy $|\Delta L|\le67,\ |\Delta K|\le98$. These are the exact power-floor bounds in the replay.

For any fixed denominator cap, growing powers on both axes force the root residues $L=\alpha_3(a,d)\bmod 2\cdot3^{22}$ and $K=\alpha_5(d,a)\bmod 4\cdot5^{18}$ at every sufficiently late retained position. Rectangles have growing denominators. For the nonrectangular roots use the unique lifts on the torsion sheets and the Mahler coefficients of the block sums. At modulus $p^D$, terms from the $(D-1)$-st block difference onward vanish by the known valuation bound.

**Finite certificate.** The script lifts all 6,175 shapes and compares the 175,492 pairs within circular ternary distance 67, using sorted residues and one wraparound copy. The large ternary pair count reflects the structure of the lifted roots. The quinary test exhausts those pairs and finds none within circular quinary distance 98. The large moduli exclude offsets between two retained shells of the same shape.

**Paper proof.** Thus at most one bounded-denominator plateau remains in the bulk, where its normalized mass is at most the single-plateau maximum $4/11$. Reinstating the discarded strips and applying the mixture theorem gives the asserted discrepancy bound. [Prior multi-depth transfer and strip estimates](../phase40/w1-cyclotomic-classical-sol.md#the-actual-binary-mixed-product) · [ST-35 mixture and integer-prefix criterion](../phase17/mixed-product-orbits.md#exact-reduction-to-integer-prefix-density)

**Open.** A grid whose ranges grow without bound, or a uniform non-coincidence argument for the local roots, would remove this slack. The value of $D^+$ remains open. The existing lower discrepancy $D^-=0$ and the equivalence between the zero-slack bound and the corresponding integer-prefix upper density use actual prefix laws.

## 5. H3 · Prescribed-start reciprocal sums and cubic qualifying gaps

**Paper proof · A single rational comparison across both reciprocal packets.** Let $t=3^k$, $B=2^t$, and $a_k=U/(tB)$ be the $k$-th partial sum for $\alpha=\alpha(2,3)$. The next partial sum is $V/(3tB^3)$, $V=3UB^2+1$. For $n\in[3t,9t)$ the reciprocal agrees in Weyl phase with $3tB^3/V$ at total error $O_h(1/t)$ summed over the interval. Indeed $\alpha-a_{k+1}=O(t^{-1}2^{-9t})$, and reciprocal is Lipschitz on the range of these approximants. Summing the geometric shift errors proves the claim uniformly over all subprefixes. In particular the required fixed-frequency test on the two consecutive packets is equivalent to the single prescribed-start test

$$
 \sup_{m\le6t}\left|\sum_{0\le u<m}\exp(2\pi i h2^u R/V)\right|=o(t),
 \qquad R\equiv3tB^6\bmod V,
$$

for each nonzero integer $h$. The intervals tile successive scales. Uniform prefix cancellation on those intervals implies the Weyl criterion by summing a geometric series of lengths. Conversely the Weyl criterion at all cutoffs bounds the differences of prefix sums uniformly for $3t\le N\le9t$. [Phase 41 split-packet comparison](../phase41/w1-stoneham-classical-sol.md#3-m3--full-reciprocal-phases-at-each-fixed-packet-order)

For every fixed integer $s\ge2$, the $2s$-th moment of the maximal prefix sum over uniform $R\bmod V$ is $O_{s,h}(t^s)$. Put $q=V/\gcd(V,h)$ and split into a bounded number of intervals with span smaller than $\log_2(q/(2s))$, which is $3t+O_{s,h}(\log t)$. By orthogonality the moment of each subinterval sum counts solutions to equality of two sums of $s$ powers of 2 modulo $q$. Divide out the power for the left endpoint, a unit. The short span makes the congruence an equality of integers. For a given sum of $s$ powers, repeatedly merge equal powers to reach the canonical binary expansion. A representation with $s$ terms can be recovered by at most $s-1$ inverse splits, each with at most $s$ choices, followed by reordering. The number of solutions on an interval of length $L$ is consequently $O_s(L^s)$. For the maximum over prefixes, partition a containing dyadic interval of length comparable to $L$ into blocks at each scale. One block of each scale suffices for any prefix. At level $j$ the $L^{2s}$-norm of the largest block sum is $O_s(L^{1/2}2^{-j(s-1)/(2s)})$ by summing the block moment bounds. Minkowski and summation over the scales give $O_s(L^{1/2})$; summing over the bounded initial split gives the asserted moment. In particular the proportion of starts failing the bound $\epsilon t$ is $O_{s,h,\epsilon}(t^{-s})$ for every fixed $s$. This controls an average over starts. The needed exclusion of the specified residue $R$ from these exceptional sets remains **Open**.

**Paper proof · A residue-sensitive necessary gap test.** Write $C_1(3)^3=\sum_m c_m4^{-m}$ with $c_m=\sum 3^{-v_3(xyz)}$ over ordered positive triples having $x^3+y^3+z^3=m$. Let $R_M$ be the scaled rational prefix, $3^{e_M}$ its reduced denominator, and $\tau_M$ its positive shifted tail. Set $u(m)=\min(r,9-r)$ for $r=m\bmod9$ in $\{0,1,2,3,6,7,8\}$. Every contributing triple has at least $u(m)$ coordinates prime to 3, since cubes modulo 9 are $0,1,-1$ and a prime-to-3 coordinate contributes one of the latter two signs. Hence whenever $c_m>0$,

$$
 c_m\ge m^{-(3-u(m))/3}.
$$

If $m=M+g$ is a supported future site with $0<g\le M$ and $M$ lies on a full-depth plateau $3\cdot27^a\le M<29\cdot27^a$, then $3^{e_M}=27^a\ge M/29$. Consequently

$$
     3^{e_M}\tau_M\ \ge\ C\,M^{u(m)/3}4^{-g}
$$

for an absolute $C>0$ and all large $M$. In those bands a qualifying sequence of cuts must delay every supported site of residues $\pm3$, $\pm2$ and $\pm1\bmod9$ by $\log_4 M+\omega(1)$, $(2/3)\log_4 M+\omega(1)$ and $(1/3)\log_4 M+\omega(1)$, respectively. Any site with $g>M$ already satisfies these lower bounds. For residues $\pm3$ every representation is entirely prime to 3 and contributes weight one. This rules out qualifying constructions that produce a long gap only in the large-denominator part of the coefficient sequence but leave a near supported $\pm3$ site in these bands. It sharpens the coefficient-sensitive lower test without imposing any conjecture on cubic representation counts. [GF-74 depth bands and general tail upper bound](../phase41/w1-stoneham-classical-sol.md#o2-exact-depth-on-multiplicatively-long-bands)

**External input.** Ghidelli's Theorem 1.1 gives unbounded support gaps at a sublogarithmic scale in its search horizon. It imposes no relation to the denominator depth at the preceding cut. [Ghidelli](https://arxiv.org/abs/1910.05070)

**Open.** It remains to find unbounded cuts with $3^{e_M}\tau_M\to0$. The sufficient general upper test remains $3^{e_M}(M+g)^{1/3+\epsilon}4^{-g}\to0$, with $g$ the next supported gap. The new lower test identifies which residue classes of the first future support the construction must control on full-depth bands. Irrationality of the cubic value is open.

## 6. H4 · Quantitative cap-$M$ alphabet comparison and joint laws

**Paper proof · A strict quantitative alphabet comparison.** Let $\varnothing\ne A\subsetneq B\subseteq\{1,\ldots,M\}$ and let $d_A,d_B$ be the Hausdorff dimensions of the respective continued-fraction compact sets. Put $\rho=(M+1)^{-2}$ and $k=|B\setminus A|$. Then

$$
    d_B-d_A\ \ge\
    \frac{\log(1+k\rho/(4|A|))}{2\log(M+1)} .
$$

Use the common interval $I=[1/(M+1),1/(1+1/(M+1))]$ and $T_a(x)=1/(a+x)$. The derivatives have absolute values between $\rho$ and $(\max I)^2<1$, and the branch intervals are disjoint with positive gaps. Each word matrix has bottom row $c,d$ with $0<c\le d$, since right multiplication by a digit sends it to $(d,c+ad)$. Hence derivatives of a word vary by at most a factor 4 on $I$. For $\mathcal L_{A,s}f=\sum_{a\in A}|T_a'|^s f\circ T_a$, the quantity $F_n=\mathcal L_{A,s}^n1$ therefore varies by at most $4^s$. It follows that

$$
 \mathcal L_{B,s}F_n\ge
 \left(1+\frac{k\rho^s}{4^s|A|}\right)F_{n+1}.
$$

By induction the pressure difference at exponent $s$ is at least the log of the displayed factor. Here pressure is the exponential growth rate of the sum of supremum word derivatives to power $s$. The upper and lower product inequalities with distortion $4^s$ imply existence of the rate and give uniform upper and lower bounds on that sum at pressure zero. The pressure zero is the dimension: for larger $s$ use the word intervals as exponentially cheap covers. At the root, assign to every length-$n$ word mass proportional to its supremum derivative to that power. A subsequential limit assigns each cylinder mass at most a constant times its diameter to the root power, using the two-sided product and partition-sum bounds. Stopping cylinders of size comparable to a given interval length are disjoint and meet that interval in bounded number, by the uniform lower contraction ratio and bounded distortion. Thus the limit measure gives the matching lower dimension. From $s=d_A$ to $d_B$ the derivative lower bound gives $P_B(d_B)\ge P_B(d_A)+(d_B-d_A)\log\rho$. Now use $0\le s\le1$ in the pressure increment to obtain the asserted comparison. This is a comparison of the support sets and needs no quantified Fourier exponent.

**Paper proof · Mixed-radix joint normality.** Use any positive Bernoulli weights on an unpaired alphabet with at least two digits, and its stationary law $\nu$. Fix real analytic $f_1,\ldots,f_r$ on a connected neighborhood of the common interval, with integer bases $b_1,\ldots,b_r$. For each group $I_B=\{i:b_i=B\}$, assume no nonzero integer combination of the functions in the group is constant. Then for $\nu$-almost every $x$ the sequence $(b_i^n f_i(x)\bmod1)_{i=1}^r$ is uniformly distributed on the $r$-torus. The conclusion also holds simultaneously for any countable collection of such tuples. This gives usual joint normality when the bases coincide. A zero constant forces a torus relation. A nonzero constant produces a deterministic radix character that can be treated by its own scalar Weyl test.

For fixed integer frequency $h\ne0$, let $B$ be the highest base with some $h_i\ne0$ and $g_B=\sum_{i\in I_B}h_if_i$. In the second moment the difference phase at $n>m$ has derivative

$$
 (B^n-B^m)g_B'+\sum_{b<B}(b^n-b^m)g_b'.
$$

The sup norm is $\gg_h B^n$ uniformly in $m<n$ for all sufficiently large $n$, since $B^n-B^m\ge(1-1/B)B^n$ and $g_B'\ne0$. The direction-uniform GF-262 bound thus makes the integral $O_h(B^{-\eta n})$, even with real-linear dependences between different base groups. The diagonal and finitely many small $n$ give total second moment $O_h(N)$ for the unnormalized Weyl sum. Markov and Borel–Cantelli on $N=j^2$, then the unit size of each summand to fill the gaps, prove almost-sure cancellation. The Weyl criterion and countability finish the proof. For example, $x,x^2,\ldots,x^r$ yield such a tuple without restricting the assignment of integer bases, since the monomials in each group are independent modulo constants. The argument does not select any given classical number on the compact set.

**External input.** Li's Fourier decay enters through GF-262. Its exponents and onset thresholds are non-effective. [Li, Theorem 1.5](https://arxiv.org/abs/1811.06484) · [GF-262 direction-uniform argument](../phase41/w3-cross-track-exploitation-astra.md#5-unpaired-bounded-continued-fractions-and-prescribed-windows)

**Finite certificate.** For every alphabet of at least two digits in $\{1,\ldots,6\}$, the script encloses its dimension using rigorous bounds on iterates of the transfer operator at dyadic exponents. A singleton has dimension zero. The word derivatives make the iterates decreasing in $x$, so evaluating their image arguments at adjacent rational grid points gives upper and lower bounds. Directed integer rounding encloses each derivative weight. A uniform lower bound greater than 1 certifies positive pressure by repeated application of the positive operator. A uniform upper bound less than 1 certifies negative pressure by the same argument. The dimension brackets certify the displayed gap bound for all 846 nested alphabet and cap choices with $2\le M\le6$. The replay also checks the nine residue floors used for the cubic lower test.

## 7. H5 · Reverse applicability in the fixed benchmark rosters

The following are changes in what the Phase 41–42 tools furnish, or in the precise hypothesis needed to apply them. The fixed rosters are [BC-01–50](../../docs/benchmarks/classical-constants.toml) and [BF-01–27](../../docs/benchmarks/arithmetic-families.toml). Evidence here concerns the indicated representations and proof gates.

- **BC-09 / BF-06 / BF-23 · Paper proof.** The four-ray construction gives original positive sub-sums of $\log 2$ with arbitrarily small strong dimension, and gives exactly integral completed packets after one rational gauge. The full Taylor remainder still requires the aligned approximate-grid hypothesis in §2. The sparse injection counterexample shows why smaller individual moduli and a count of resets alone cannot supply it.
- **BC-10 and BC-11 / BF-23 · Paper proof.** A simultaneous cutoff in $\log3=2\sum_{m\ {\rm odd}}2^{-m}/m$ and in $\log10=\log2+2\operatorname{atanh}(2/3)$ gives concrete new comparison rows. In the second row the term at $m$ is $2^{-m}/m+2\mathbf1_{m\ {\rm odd}}(2/3)^m/m$. For $p>\sqrt X$ off the fixed support, Frobenius maps the polar residue at $m=ps$ to the positive row at $s$, because the odd mask is unchanged. Each fixed shell has nonzero rational sum. The log denominator of either prefix outside its fixed support is $X+o(X)$. The exponential tail rates are respectively $\log2$ and $\log(3/2)$, so the corresponding costs per correct binary digit on seam-safe subsequences are $1$ and $\log2/\log(3/2)$. Subtracting any fixed family of cyclotomic components changes these log heights by at most $O(\log X)$. The same aligned cylinder gate as in §2 is needed for the complete remainders.
- **BC-12, BC-22 / BF-24 · Paper proof.** The odd costs of the four-band $\pi^2$ row and the two order-three $\zeta(3)$ rows are $4/5,6,3$ nats of log-denominator per common binary digit. **Open.** The $o(X)$ residual binary log-height after the digit shift does not provide the missing projected Weyl estimate for the full BBP tuple. GF-261's tail-compatible diagonal still has to control all nonzero projected frequencies in the eight distinct coordinates. [Projected BBP transfer](../phase41/w1-stoneham-classical-sol.md#5-p1-and-p2--four-prime-bands-for-pi2-order-three-and-the-bbp-quotient)
- **BC-13 / BF-23 · Paper proof.** The half-exponent pole argument applies to the single node $\arctan(1/2)=\sum_{m\ {\rm odd}}(-1)^{(m-1)/2}2^{-m}/m$. Every odd truncation is positive by alternating decrease. The same shell reduction as for BC-23 gives $\log Q_{\rm odd}\sim X$, and the last term gives exact binary depth $X$. Thus the full cost per correct binary digit along the seam-safe subsequence is $1+\log2$. The irrationality input is Hermite–Lindemann, since $\exp(2i\arctan(1/2))$ is algebraic. A periodic-orbit comparison would still need a cancellation estimate at the native cutoff length.
- **BC-16–18 · Paper proof.** The precise CRT denominator exclusion and the two different correct-digit rates are in §3. Any application to digit frequencies would need a positive-density event on the radix positions in the transferred prefixes, as opposed to a congruence selecting approximant indices.
- **BC-23 and BC-26 / BF-06 and BF-23 · Paper proof.** Both quadratic square classes now have explicit positive rational partial sums after elimination of the first odd prime band. Section 3 specifies the fixed-prime overhead as well as the normalized saving. The arithmetic denominator landscape is determined for these rows on the specified cutoff sequences. A packet or fixed-support Fourier transfer would additionally have to control the surviving off-support denominators at the actual digit scale.
- **BC-42 · Paper proof.** The GF-261 reduced Fibonacci prefix height is $(3\log\phi/\pi^2+o(1))N^2$ and its real error is $\Theta(\phi^{-N})$. Any common leading radix-$b$ prefix has length at most $(\log\phi/\log b)N+O(1)$, so the full cost per correct digit, where defined, is at least $(3\log b/\pi^2+o(1))N$. The same lower asymptotic applies off fixed radix primes, whose total contribution is $O_b(N)$ since each divides denominators with valuations at most $\log F_N/\log p$. This quantifies the obstruction in the integer radix even with correct digit transfer. The Pisot-base Lambert representation would need an independent integer-radix comparison theorem. [GF-261 height proof and exact Lambert representation](../phase41/w1-stoneham-classical-sol.md#bc-42-full-quadratic-log-height-for-reciprocal-fibonacci-prefixes)
- **BC-44 · Paper proof.** Along GF-261's even Egyptian prefixes for Cahen's constant with reduced denominator $Q$, the tail is $\Theta(Q^{-3})$, since the next Sylvester denominator is $\Theta(Q^3)$ and subsequent terms decay faster. Its common prefix length is between $2\log_b Q-O(1)$ and $3\log_b Q+O(1)$. The full and off-radix costs per common digit are therefore between $(\log b)/3-o(1)$ and $(\log b)/2+o(1)$. A growing-grid dimension transfer must bound the phase cylinders in those actual lengths, since pairwise coprimality forbids an eventual bounded end-of-packet denominator. [Cahen packet result](../phase41/w1-stoneham-classical-sol.md#cahens-constant)
- **BC-49 / BF-01 and BF-10 · Conditional.** Normality of the reciprocal of the binary Stoneham control follows exactly from the single prescribed-start test in §5. The new all-even-moment bound quantifies the exceptional set of starts that remains to be excluded. For use on the kernel reciprocals of BF-10, the comparison would require a truncation sequence with coprime rational denominators, a shift interval cover, and summed amplified reciprocal errors tending to zero. The binary Stoneham calculation supplies these properties for its own control.
- **BC-50 / BF-03 · Paper proof.** The comparable-shell grid in §4 lowers the slack in the proven upper discrepancy bound by 15 orders of magnitude. **Open.** ST-35 pins zero slack to the actual integer-prefix density, with different-shape collisions at growing depths the pending issue.
- **BF-02 · Paper proof.** Degree $130$ and the family $4\cdot178481^r$ pass the leading-pole normality test for every odd radix. The new pair $(4,178481)$ extends the Phase 17 first-order descent to these degrees for $r\ge1$. Phase 17 Theorem 4 supplies the mechanism, and Certificate 5.1 covers degree 4. The weighted base-$p$ digit reduction specifies the residue calculation when a single end-to-end cyclic descent is unavailable. [Phase 17 classification](../phase17/dyadic-stoneham-classification.md)
- **BF-04, BF-05 and BF-19 · Paper proof.** Signed/gauged ray sums can be tested by rational rank rather than by scalar denominator cancellation separately. The four-tuple furnishes a correlated arithmetic example with jointly normal pairs involving the higher order, and the sparse-injection construction gives an explicit normal valuation-weighted schedule whose natural denominator at cut $n$ is $n^{o(1)}$.
- **BF-20 · Paper proof.** The unpaired measure of GF-262 yields mixed-radix joint laws for analytic tuples by the largest-base test within each frequency. Quantitative comparison of the cap alphabets is provided by the support pressure, with no assertion of effective Fourier decay. An application to prescribed algebraic or classical points would require a pointwise argument beyond the almost-sure test.
- **BF-26 · Paper proof.** The full-depth Lambert cube gate now distinguishes near arrivals at residues $\pm3,\pm2,\pm1\bmod9$ by three different logarithmic lengths. **Open.** An unweighted gap at the known sublogarithmic scale leaves all three potential obstructions on full-depth bands.

## 8. Reproduction

Run `python -B scripts/phase42_joint_crossapp_sol.py` from the root. The finite replay uses integers and `fractions.Fraction` throughout and audits its own source before running. It checks cell ranks and mask-flow extrema, positive resets, quadratic band residues, reduced Padé coprimality, mixed-product root separation, reciprocal prefix comparisons, cubic residues, cap alphabet dimension gaps and the two dyadic mass certificates. The two files do not register benchmark status changes.
