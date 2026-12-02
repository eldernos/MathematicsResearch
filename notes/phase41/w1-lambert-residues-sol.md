# Packed Lambert residues, boundary flux and marked source constraints

Phase 41, Wave I, Campaign III, Tracks D–F (`W1-DEF-Sol`). Synthesis base `00f764897eaef5185b944621fa8a4efed9649efa`. Replay `python -B scripts/phase41_lambert_residues_sol.py`. Cross-model review is not independent human peer review.

## §8 structured research header

- **Exact mathematical target.** Decide each strict direction of the critical carry-mean test in terms of the bounded packed residue, exclude the stationary dither witnesses of `BA-105`, develop a boundary-flux inequality for nonlinear weighted observables, and improve critical discrepancy and carry recovery. Narrow the positive-frequency gap family, test `11`, `101`, `1001`, and find a growing-width entropy input. Identify new arithmetic constraints for the ordinary Lambert values at stretches 2, 3 and 4 that exclude the explicit `BA-107` witnesses and address the requested discrepancy and carry milestones.
- **Established inputs.** Use the Phase 40 retained nominal factorial comparison and directed-window lemma, the exact carry telescope and reset identity, and the ordinary fixed-squarefull-part matching theorem. [Critical comparison](../phase40/w1-critical-squarefree-astra.md#11-higher-moment-trimming) · [Directed windows](../phase40/w3-cross-track-exploitation-astra.md#2-critical-squarefree-windows-and-ordinary-marked-packing) · [Dither and carry recovery](../phase40/w1-critical-squarefree-sonnet.md) · [Ordinary witnesses](../phase40/w1-ordinary-lambert-sol.md#3-stationary-witnesses-for-the-strengthened-information) · [Fixed-squarefull-part matching](../phase34/many-source.md)
- **Current decisive obstruction.** Unit-scale Fourier coefficients need the omitted-prime flux modulo powers of two jointly with the retained nominal arrivals. The arithmetic concentration that excludes dither on growing windows is outside the fixed-window limit in `BA-105`. For ordinary values, the new joint raw constraints exclude the named `BA-107` witness families in §5. The carry credit required by the discrepancy tests remains open.
- **Proposed method.** Use cyclic Fourier inversion for the bounded prices, a support-function bound on discrete weight derivatives, and transport-tail estimates with rational exponential tilts. Use a square of a low-degree binomial kernel to bound the event that all recovery trials fail. A single ordinary source with a long consecutive bit footprint yields a raw constraint even when endpoint multiplicities are unbounded.
- **Independent alternative.** Test alternating cylinder coefficients of the unique candidate dither residual law. For entropy, expose source banks from right to left and estimate the conditional uncertainty of low-order packed residues. For ordinary values, match two sources with squarefull part 4 to force neighboring double columns.
- **Weakest sufficient new theorem.** For the high carry direction a fixed-width Fourier sum greater than $1/2$ suffices and some fixed width must succeed if the lower carry limit exceeds $1/2$. The low carry direction can use a width-eight price mean above $135/256$, or a recovered floor mean plus its error below $1/2$. A negative limiting alternating cylinder coefficient excludes dither on that cluster law. A positive density of blocks with conditional residue uncertainty suffices for positive lower entropy rate. For the named words the Phase 40 interior core inequality suffices.
- **Evidence classification.** Sections 1–6 label the mathematical deductions and inherited Phase 40 comparisons **Paper proof**, their rational evaluations and direct prefix measurements **Finite certificate**, published inputs **External input**, and unresolved targets **Open**. No new Lean result or benchmark status is asserted.

**Results.** The critical discrepancy satisfies $D^+(E^*(2);2)\le 0.997785627983$. Carry recovery at width 134,400 has upper error 0.001969634163. The combined lower frequency of $10^g1$ for $1\le g<550$ is at least 0.000000000019973. For windows growing faster than $\log\log N$ the actual raw block law has total variation distance tending to one from every independent fair-bit convolution. Two arithmetic joint occupancy constraints each exclude the named `BA-107` witness families in §5. The general `BA-107` question remains open for stationary laws outside those families.

Throughout the critical raw count is

~~~math
A_j=\#\{m\ge1:m-\omega(m)=j\},\qquad
E^*(2)=\sum_{n\ge1}\frac{\mu(n)^2}{2^n-1}=\sum_{m\ge1}2^{\omega(m)-m}.
~~~

All positive integers contribute, including $m=1$. For uniform cuts $0\le j<N$ use $\mathbb E_N$, and let $Y_j=\sum_{i\ge1}2^{-i}A_{j+i}$, $c_j=\lfloor Y_j\rfloor$, $d_i=A_i+c_i-2c_{i-1}$. The raw and real tail prefix means tend to one. At a carry-mean cluster value $\kappa$ the one-frequency is $1-\kappa$. Every parameter in a prefix-limit assertion is fixed before $N\to\infty$, except where a varying width $w(N)$ is specified. The upper extreme discrepancy $D^+(x;2)$ uses half-open circle arcs and the upper prefix limit of the supremal excess of doubling-orbit hit frequency over arc length.

## 1. Critical packed characters and both carry directions (D1–D4)

**Paper proof.** Put $M=2^w$, $V=\sum_{i=1}^w2^{w-i}A_{j+i}$, $R=V\bmod M$, $X=c_{j+w}$ and $F=\lfloor V/M\rfloor$. Set $\zeta=\exp(2\pi i/M)$ and $\widehat p(h)=\mathbb E_N\zeta^{hR}$. Fourier inversion of the integer ramp gives

~~~math
\mathbb E_N\frac{R}{M}=\frac{M-1}{2M}-\frac1M\sum_{h=1}^{M-1}\frac{\widehat p(h)}{1-\zeta^{-h}},\qquad
\mathbb E_N F=1-M^{-1}-\mathbb E_N\frac{R}{M}+o_w(1).
~~~

Here $o_w(1)$ tends to zero as $N\to\infty$ for each fixed $w$. Any subsequent $w\to\infty$ limit is taken after the prefix limit. For the first equality, differentiate the finite geometric sum to obtain $\sum_{r=0}^{M-1}r z^r=-M/(1-z)$ at $z=\zeta^{-h}\ne1$. The sum is real by conjugation. A lower prefix limit of the sum strictly above $1/2$ gives $\liminf_N\mathbb E_N c_j>1/2$, because $F\le c_j$. The Phase 40 uniform recovery error tends to zero with width, so some width must succeed if the lower carry limit exceeds $1/2$.

For $1/M\le u<1$, a first extra carry requires $X\ge M-R$, and each later one costs another $M$. Therefore

~~~math
c_j-F=\left\lfloor\frac{R+X}{M}\right\rfloor\le uX+(1-u(M-R))_+.
~~~

Write $P_u(r)=r/M-(1-u(M-r))_+$. Shift invariance of fixed-width prefix limits gives $(1-u)\kappa\le1-M^{-1}-\liminf_N\mathbb E_N P_u(R)$ for every cluster value. At $w=8, u=1/16$ the strict high-carry test is $\limsup\mathbb E_N(R/256)<127/256$, and the strict low-carry test is $\liminf\mathbb E_N P_u(R)>135/256$. The latter handles arbitrary dependence of $X$ on $R$. For the alternative low-carry route, a width with $\limsup_N\mathbb E_N F+\varepsilon_w<1/2$ suffices, where $\varepsilon_w$ is a uniform upper recovery error tending to zero. [Phase 40 carry tests and convergence](../phase40/w1-critical-squarefree-astra.md#4-what-would-decide-the-carry-mean-sign)

**Paper proof.** For a width-$w$ law on nonnegative integer vectors there is a unique candidate for the law of $Y$ in $A=B+Y$, with $B$ a vector of independent fair bits independent of $Y$. Its coefficients are

~~~math
q(\mathbf a)=2^w\sum_{0\le b_i\le a_i}(-1)^{\sum_i(a_i-b_i)}\Pr(A=\mathbf b).
~~~

Divide the multivariate probability generating function by $\prod_i(1+z_i)/2$. The division is valid absolutely at $0\le z_i<1$. If all coefficients are nonnegative, monotone convergence as the coordinates increase to one gives total mass one. Conversely, a single negative coefficient refutes the convolution. If every width passes for a stationary raw law of mean one, marginalizing the candidate residual laws commutes with convolution, and uniqueness makes them consistent. They extend to a stationary residual process of mean $1/2$. Dither also forces every conditional parity bias of $A_i$ given an event of positive probability on the other columns to vanish. Indeed, $B_i$ is independent of those columns and $Y_i$. Another sufficient refutation is a nonzero Fourier coefficient of $R$ at any $h\ne0$, since $V_w(B)$ is uniform modulo $2^w$ independently of $Y$. These implications work for each stationary cluster law.

**Paper proof, arithmetic dither separation at growing widths.** Let $w=w(N)\le N$ with $w/(1+\log\log N)\to\infty$. Let $P_N$ be the actual $w$-column raw law. Uniformly over independent dither convolutions $Q_N$ on that width, with arbitrary nonnegative integral residual vectors,

~~~math
\|P_N-Q_N\|_{\rm TV}\ \ge\ 1-O\left(\left(\frac{1+\log\log N}{w}\right)^{1/4}\right).
~~~

To prove this, use $m-t$ as the nominal arrival, with nonnegative integer $t$ nearest to $\sum_{p\le (3N)^{1/3}}1/p$. Each nominal interval has exactly $w$ arrivals. For all large $N$, only $m\le3N$ can affect these windows since $\omega(m)\le\log_2m$. Counting the two possible boundary crossings of each moved source gives

~~~math
\mathbb E_N\left|\sum_{i=1}^w A_{j+i}-w\right|\le\frac2N\sum_{m\le3N}|\omega(m)-t|=O(\sqrt{1+\log\log N}).
~~~

For the last estimate, the count of primes through $(3N)^{1/3}$ has mean within $O(N^{-2/3})$ of the reciprocal sum and variance $O(1+\log\log N)$ by the divisor counts for $p$ and $pp'$. The total rounding error in the second moment is $O(N^{-1/3})$. At most two larger primes can divide any $m\le3N$. Mertens and Cauchy–Schwarz now give the bound. Under $Q_N$ the block sum, conditional on the residual vector, is its total plus $\mathrm{Bin}(w,1/2)$. The largest binomial atom is at most $1/\sqrt{\lfloor w/2\rfloor+1}$ by induction on the central even atom, using the ratio $(2n+1)/(2n+2)$ and taking an average for odd widths. The probability of lying within $h$ of $w$ under $Q_N$ is $O((1+h)/\sqrt w)$. Under $P_N$ the same event has complement of probability $O(\sqrt{1+\log\log N}/h)$. Choose $h$ of order $[w(1+\log\log N)]^{1/4}$. This separation is about actual arithmetic windows on the stated scales. Passing to a stationary raw law would require taking the prefix limit at fixed $w$, where the error above gives no separation. [Mertens estimates](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/)

**Finite certificate.** Section 6 records finite violations of dither, including a negative inverse coefficient, and the actual values of both width-eight carry prices. **Open.** No fixed-width prefix-limit dither exclusion or carry sign is proved.

## 2. Discrete-derivative boundary-flux transport (D5)

**Paper proof.** Allow signed source weights $b_s$, and nominal and physical sites $u_s,v_s\in\mathbb Z$. Let $Z_i=\sum_{u_s=i}b_s$ and $A_i=\sum_{v_s=i}b_s$ in this transport statement. Define the signed flux across the cut after column $x$ by

~~~math
F_x=\sum_s b_s(1_{v_s\le x}-1_{u_s\le x}).
~~~

For every finitely supported vector profile $a_i\in\mathbb R^r$, the change in the vector of weighted counts is exactly

~~~math
\sum_i a_i(A_i-Z_i)=\sum_x F_x(a_x-a_{x+1}).
~~~

The equality follows from $A_i-Z_i=F_i-F_{i-1}$ in each column and extends to summable profiles if the two sums converge absolutely. Let $K$ be a bounded set of covectors containing zero, with $h_K(d)=\sup_{g\in K}g\cdot d$. Suppose $\Phi(z+d)-\Phi(z)\le h_K(d)$ on the domain of the comparison. This holds for a differentiable $\Phi$ with gradients in $K$ on the joining segments, and directly for clipped Lipschitz functions via their slope bounds. Then

~~~math
\Phi\left(\sum_i a_i A_i\right)-\Phi\left(\sum_i a_i Z_i\right)
\le\sum_x\big[F_x^+h_K(a_x-a_{x+1})+F_x^-h_K(a_{x+1}-a_x)\big].
~~~

Apply subadditivity of the support function after computing the *net* flux. For absolute loss use $K\cup(-K)$. The signs can be kept through averaging. The sum of each sign of the flux over cuts is bounded by the sum of the corresponding signed motions over sources, by counting one crossing per cut traversed. For example a positive-weight source moving $b$ sites to the left pays $b|b_s|$ to the positive budget, while a negative-weight source moving the same distance pays to the negative budget. Fixed translated profiles incur vanishing endpoint errors when the total endpoints' contribution is $o(N)$. For a scalar increasing $L$-Lipschitz test, opposite signs of the profile's jumps have equal total size, so its upper gain is bounded in mean by $L/2$ times the total variation times the sum of the two flux budgets. A test on the difference of adjacent translates of a smooth profile uses second discrete differences of that profile. For a vector contrast, project the jumps into the contrast before computing the norm.

The same argument has a cyclic variant. For the critical packed weights $a_i=2^{w-i}$ on $1\le i\le w$ and zero elsewhere, put $V^0=\sum a_iZ_i$. At a character $h$ the exact correction is

~~~math
\mathbb E_N\zeta^{hV}-\mathbb E_N\zeta^{hV^0}
=\mathbb E_N\left[\zeta^{hV^0}\left(\zeta^{h\sum_x F_x(a_x-a_{x+1})}-1\right)\right].
~~~

The triangle inequality for products of unit complex numbers bounds its modulus by $\sum_x \mathbb E_N|F_x|\,|1-\zeta^{h(a_x-a_{x+1})}|$ for integer weights and flux. If $h$ has character order $2^s$, only the last $s$ columns and their boundaries can matter modulo that order. The formula identifies the conditional flux law needed by the character method and avoids charging edges where the phase change vanishes. The unsigned flux budget alone does not resolve the unit-scale signs.

For ordinary coefficients, apply the transport to each visible bit of a retained mark. For squarefree critical coefficients the only bit is displaced by the omitted prime count. For signed coefficients use the bit's sign, and for character-weighted marks apply the vector form to real and imaginary parts. Source deletions, insertions and mark changes are handled by adding their vector increments before the support-function bound. These are transport deductions with a supplied mark or displacement bound. They use no joint independence of the omitted primes. [Ordinary marked sites](../phase40/w1-ordinary-lambert-sol.md#12-packing-visible-bits-in-a-nominal-bin) · [Signed marked sites](../phase40/w1-signed-lambert-astra.md)

## 3. Exact trials for discrepancy and recovery (D6)

**Paper proof (inherited from Phase 40).** Use the retained nominal factorial comparison with relative error $\delta=2(re+2^{-(4a-2r-2)})$, discarded density at most $2e$, $a=64r+128$, $L=2^q/(8r)$ and $e=8\lfloor L\rfloor!/L^{\lfloor L\rfloor}$. It applies at order at most $r$ under $1/8+(2a+5)/2^q<1$ to disjoint nominal bins and their fixed translates. Use the directed-window implication and the upper variance estimate for $T=\omega_{>N^{1/2^q}}(m)$, namely $\limsup\operatorname{Var}(T)\le q\log2-(\log2)^2$. The pair correction removes pairs of primes both above $\sqrt N$. [Trim and factorial comparison](../phase40/w1-critical-squarefree-astra.md#11-higher-moment-trimming) · [Directed trial and variance correction](../phase40/w3-cross-track-exploitation-astra.md#2-critical-squarefree-windows-and-ordinary-marked-packing)

**Paper proof, smaller comparison orders and a terminal bound.** For $m$ bins of width $\lambda$, set $A=m\lambda$. Here $A$ denotes the total reference intensity only. For count rectangles with per-bin limits at most $\lambda$, use Bonferroni on the total remaining hits after choosing the prescribed retained sites. With upper even degree $K$ and lower degree $K+1$, the relative factorial comparison needs only order $r=A+K+1$. Summing over all selected count vectors gives an absolute error at most

~~~math
\exp(A)\frac{A^{K+1}}{(K+1)!}+\delta\exp(2A).
~~~

The first term follows from the exponential series remainder under independent Poisson reference counts. For the second, expand the truncated series in factorials and bound the sum of their absolute mean contributions by $\exp(A)\exp(A)$. The estimate is uniform for subsets of the same $m$ bins. The verifier uses $K=4A$ for large $A$ and $8A$ for small $A$. Since $n!\ge(n/\exp(1))^n$, $\exp(1)<11/4$, $(11/4)^2<8$ and $(11/16)^4<1/4$, the reference truncation at $4A$ is less than $2^{-A/2}$. At $8A$ it is less than $2^{-13A/2}$. Also $k!/L^k\le\exp(1-k)k$ for $k=\lfloor L\rfloor$, by integrating $\log x$ and bounding the last term of the sum separately. This is at most $3k(3/8)^k$, and $(3/8)^5<2^{-7}$. Thus integer exponent inequalities certify a common absolute error $\epsilon$ and discarded density at most $\epsilon$.

For rational tilt $b_0=1+t/q\ge2$ with integer $t$, expansion in positive prime-divisor terms and Mertens give $\limsup\mathbb E b_0^T\le 2^t$. For a nominal buffer of $b$ columns the upper crossing count per cut is bounded by

~~~math
\Psi(q,b,t)=2^t b_0^{-(b+1)},\qquad \limsup\mathbb E(T-b)_+\le\Psi(q,b,t).
~~~

The inequality uses $n b_0^{-n}\le b_0^{-1}$ for integers $n\ge1$. The same bound works on either edge when the inner or outer bin is shifted by the buffer in the direction opposite to the motion. For an upper bound on $\mathbb E(A_j-M_0)_+$, cover a raw column by a right-padded nominal bin of width $1+b$. Use $(n-M_0)_+\le {n\choose r}/{M_0\choose r-1}$ for $r-1\le M_0$ and charge the discarded arrivals and the crossings separately. Jensen then gives $\mathbb E(Y_j-M_0)_+\le\mathbb E(A_j-M_0)_+$ in upper prefix limit. Dividing its bound by $2^J-M_0$ bounds $\mathbb P(Y_j\ge2^J)$ for $M_0<2^J$. To justify the infinite Jensen sum in prefixes, one may first truncate at a fixed width. The upper means of the remaining geometric tails are bounded by their geometric mass times a common constant. In fact the total over cuts of $A_{j+i}$ is at most $N+O(\log(N+i+2))$ by the deterministic arrival displacement. This gives a summable majorant after including the geometric weights.

For a raw guard of width $G$ use a retained nominal interior of width $\ell$, right-aligned, so that a positive interior count survives in the guard unless a source crosses the left buffer $G-\ell$. The upper guard-void probability is at most $e^{-\ell}+\epsilon+\Psi(q,G-\ell,t)$.

### Directed discrepancy trial

**Paper proof.** Use a trial of width $v=390$ with a following guard of 52 and ramp $g(z)=\min(1,(-z)_+/28)$. The degree-eight interpolant $p$ at $-61,-60,-35,-21,0,26,27,56,57$ minorizes this ramp on the integer domain $z\ge-v$. For the retained recentered nominal count $Z$ at $(q,t_0)=(12,8)$, let $C_p$ be the sum of the absolute Poisson mean contributions of the factorial-basis terms of $p(Z-v)$, and $M_p$ the Poisson mean itself. The expected clipped physical deficit has lower bound $28(M_p-\delta C_p)-\mathbb E|T-t_0|-v(2e)$ by §2, with $\limsup\mathbb E|T-t_0|<2.818$. On a trial omitting `01` with a nonvoid guard, the directed lemma gives $S_v+c_{j+v}\ge v$. Deduct at most $1/28$ for the mean terminal carry and the guard-void ceiling for the guard. This gives a positive floor $d$ for seeing `01` in $H=442$ consecutive digits.

In a successive one-run and zero-run pair of lengths $a,b$, the contribution to the count of directed $H$-windows is $\min(a+b,H-1)$. Its mixed $s$-window contribution is $\min(a,s-1)+\min(b,s-1)$, at least $s\min(a+b,H-1)/(H-1)$ for $2\le s<H$. Thus the lower mixed-window frequency at those widths is at least $s d/(H-1)$. For a circle arc of length $\ell<1/3$ containing 32 consecutive doubling hits, lifts make $2v_i-v_{i+1}$ one constant integer. The arc lies within circle norm $\ell/(1-2^{-31})$ of zero, by the geometric progression of the centered lifts. For $\ell<(1-2^{-31})2^{-s}$ all hits then have constant initial $s$ bits. In the absence of a chain of 32 hits the excluded fraction is at least $1/32-o(1)$. Use consecutive length bands, the mixed floor $d$ for the smallest lengths, and length alone above $(1-2^{-31})/4$. This yields the tested discrepancy ceiling. Each `01` accounts for at most $H-1$ directed starts, so $1-d/(H-1)$ bounds the upper carry mean. For a lower carry bound, $(v-S_v)_+\le\sum_{i=1}^v(1-d_{j+i})+c_{j+v}$ by the telescope. This gives lower mean at least $[28(M_p-\delta C_p)-\mathbb E|T-t_0|-v(2e)]/(v+1)$.

**Finite certificate.** The polynomial inequality is checked to 199 and then by nonnegative forward differences of its signed error at 200. The guard uses $(\ell,q,t)=(16,17,36)$. The resulting directed floor is **0.078988367667**, the discrepancy ceiling is **0.997785627983**, and the carry cluster interval is contained in **[0.008214011445, 0.999820888056]**. The two terminal tail ceilings used below at $J=6,7$ are **0.000000614326388** and **0.000000000000000455**, respectively.

### Recovery by a binomial square

**Paper proof.** Use $m$ bins of width $\lambda$, each with a busy trial of width $v=\lambda-b-J$. A trial is busy when every starting carry in it is positive, implying $S_v+c_{j+v}\ge v$. Outside the tail exception just bounded, the terminal carry is at most the mass of the next $J$ raw columns. Except for the probability $\lambda\epsilon+\Psi(q,b,t)$ charged to discarded sources and transport, the $v+J$ raw columns are covered by their retained nominal outer bin. A retained count below $v$ therefore contradicts a busy trial if no exception occurs.

Let $I_i$ indicate this low-count event and let $X_0=\sum_{i=1}^m I_i$. For the Bernoulli reference with $p=\Pr(\mathrm{Pois}(\lambda)<v)$ define

~~~math
K_d=\sum_{|S|\le d}\prod_{i\in S}\frac{p-I_i}{1-p},\qquad
T_d=\sum_{h=0}^d{m\choose h}\left(\frac p{1-p}\right)^h.
~~~

The square $(K_d/T_d)^2$ majorizes $1_{X_0=0}$ pointwise because $K_d=T_d$ at zero. Under the reference, terms indexed by distinct sets are orthogonal by the centered factors, so its expectation is $1/T_d$. In the arithmetic comparison the expanded square is multilinear after replacing all $I_i^a$ by $I_i$ for $a\ge1$. The sum of absolute coefficients is at most $[\sum_{h=0}^d{m\choose h}((1+p)/(1-p))^h]^2$. This uses $T_d\ge1$. Comparing intersections only through order $2d$ transfers the majorant with error at most $\epsilon$ times this squared norm. Independence is used only to compute the reference norm and expectation.

A zero carry anywhere among the starting cuts of the full window resets the backward carry recurrence, so positive recovery error requires a busy window. The exact pointwise error is at most its positivity indicator plus $c_{j+W}2^{-W}$. Consequently the recovery upper mean is bounded by $1/T_d$, the comparison error, $m$ times the per-bin transport and terminal charges, and $2^{-W}$, at $W=m\lambda$. [Reset identity](../phase40/w1-critical-squarefree-astra.md#3-recovery-by-ruling-out-a-busy-carry-window)

**Finite certificate.** Use $(\lambda,m,d,q,b,t,J)=(2800,48,10,38,54,41,6)$ and comparison error $2^{-110}$. Only intersections of at most 20 low-count events enter. The verifier encloses $p$ from both sides, uses the lower enclosure in $T_d$ and the upper in the absolute coefficient bound. The upper recovery error is **0.001969634163** at width **134,400**, improving 0.001970270 at width 297,500.

**Open.** The discrepancy thresholds $0.995$ and $0.99$ remain beyond the directed-window floor obtained here.

## 4. Gap families, exact cores and conditional entropy (E1–E3)

**Paper proof.** Place two consecutive directed trials of total width $2\lambda$, each using one outer nominal bin. Both retained counts are below $v$ with lower probability $p^2-\epsilon$. Deduct two copies of the terminal, transport and guard-void charges. The guards are the final $b+J$ raw columns of each trial. If both tests succeed there is a `01` in each trial. The one in the first transition precedes the zero of the second, so somewhere between them there is a complete positive zero run flanked by ones. Each such run can account for at most $2\lambda$ window starts. The result gives a lower frequency sum over $1\le g<2\lambda$.

**Finite certificate.** Use $J=7$ and $(\lambda,q,b,t)=(275,25,48,46)$ with guard parameters $(18,17,38)$. The combined lower frequency is **0.000000000019973** at $g<550$. A second choice $(325,26,45,40)$ with guard parameters $(16,17,36)$ gives **0.000000001766032** at $g<650$. Each rectangle comparison uses error $2^{-60}$.

**Paper proof.** For the word of width $s$ represented by $a$, the carry core for $R_w$ is $[aB,(a+1)B-K)$ at $B=2^{w-s}$ and $0\le K<B$. If $R_w$ lies in the core and $c_{j+w}\le K$, adding the terminal carry keeps the completed word in the same $s$-bit bin. A fixed-width lower core probability strictly exceeding $1/(K+1)$ suffices for positive lower word frequency, by the terminal mean bound. The replay tests $(s,a)=(2,3),(3,5),(4,9)$ using $(w,K)=(12,64)$ on an exact finite prefix. [Phase 40 core criterion and converse](../phase40/w1-critical-squarefree-astra.md#5-bounded-gaps-and-prescribed-words)

**Paper proof, entropy from conditional packed residues.** Split a width-$w$ raw window into consecutive blocks. For block $i$ of width $r_i$, let $L_i$ be its local packed residue and $U_i$ the vector of all raw columns strictly to its right. The bits of $R_w$ in block $i$ equal $L_i$ plus the carry from packing $U_i$, reduced modulo $2^{r_i}$. Moreover the lower-order bits of $R_w$ are a function of $U_i$. Reading the packed bits from right to left therefore gives

~~~math
H(R_w)\ge\sum_i H(L_i\mid U_i).
~~~

One can condition on a further common source record in each summand. For example, an arithmetic bank of source choices for each block would suffice if after revealing the right-hand raw suffix and the bank record it left a uniformly positive average conditional entropy in a positive proportion of bounded-width blocks. If a deterministic set of $q_w$ blocks has every conditional residue atom given the full suffix at most $1-\eta$, iterating conditional probabilities bounds each atom of $R_w$ by $(1-\eta)^{q_w}$. The condition uses the actual integer residue following all marked transport, so no independence of different banks is required. This implication follows even with strongly dependent bank records. Conditional on the terminal carry, $D_w$ and $R_w$ determine one another. Cross-entropy against masses $2^{-a-1}$ bounds the entropy of that carry by $1+\mathbb E c_{j+w}$, which is bounded independently of fixed $w$ in the prefix limit. Thus positive linear growth of the right-hand side gives positive lower finite-state dimension by the sliding-block characterization. [Phase 40 entropy transfer and finite-window barrier](../phase40/w1-ordinary-lambert-sol.md#4-packed-residues-at-growing-lengths-and-the-exact-local-obstruction) · [Sliding-block characterization](https://arxiv.org/abs/1701.09060)

**Open.** The two trial tests select a finite family of words. The named words still require prefix-limit residue-core control. To get an entropy rate from source banks requires conditional residue uncertainty at arbitrarily large fixed widths, with the prefix limit taken first. The nominal count comparisons and the growing-width dither separation give no such bound.

## 5. Joint raw constraints for ordinary $E(4)$, $E(8)$ and $E(16)$ (F1–F3)

**Paper proof.** Write $E(2^k)=\sum_{m\ge1}\tau(m)2^{-km}$ and let $B_j$ count all its raw binary bits at column $j$. For any fixed $L\ge2$ define $\mathcal O_L(j)=1_{B_{j-L+1},\ldots,B_j\ge1}$. There is an arithmetic constraint involving both occupancy and multiplicity,

~~~math
\liminf_N\mathbb E_N\big[2\mathcal O_L(j)+(B_j-2)_+\big]
\ \ge\ \frac{5}{18k\,2^{2^L-2}}.
~~~

Take $m=2^{2^L-2}t$ with $t$ odd squarefree. Then $\tau(m)=(2^L-1)2^{\omega(t)}$, a consecutive string of $L$ raw bits ending at $j=km-\omega(t)$. At each endpoint, if $a$ of these sources end there, $B_j\ge a$ and $a>0$ forces $\mathcal O_L=1$. The displayed charge dominates $a$ even for arbitrary multiplicity. The odd squarefree integers have lower density at least $1/2-\frac12\sum_{n\ge3}n^{-2}\ge5/18$, by excluding odd multiples of odd prime squares and bounding the sum by $1/9+\int_3^\infty x^{-2}\,dx$. The total divisor-count rounding error is $O(\sqrt X)$ in a source prefix to $X$. Every eligible $m\le N/k$ contributes at a column at most $N$, and the possible right endpoint error is negligible since the displacements are $O(\log N)$.

There is also a positive lower joint frequency

~~~math
\liminf_N\mathbb P_N(B_j\ge2,\ B_{j+1}\ge2)>0\qquad(k=2,3,4).
~~~

Use the Phase 34 matching theorem with multiplicity two and squarefull part 4 on $(X/2,X]$, where $X=\lfloor(N-1)/k\rfloor$. For each fixed $k$ it gives a constant $d_k>0$ and, for every sufficiently large $N$, a collection of at least $d_k N$ source-disjoint pairs with identical true least-bit columns. Write $C_N(j)$ for the number of these pairs ending at column $j$. All their endpoints lie in $[0,N-1]$ for large $N$, since the displacement is $O(\log X)$. A source in this class is $m=4s$ with $s$ odd squarefree and has coefficient $3\cdot2^{\omega(s)}$. Its two raw bits lie at its least-bit column and the preceding column, so each occupied endpoint supplies an adjacent double after shifting the tested cut by one. [Phase 34, fixed-squarefull-part matching](../phase34/many-source.md#1-scalar-matching-theorem)

**Pair-count truncation lemma (Paper proof).** Fix a sufficiently large integer $q$, put $u=2^q$ and $z=X^{1/u}$, and use the order-two strip and product trim from §3 on the nominal proxy $km-\omega_{\le z}(s)$. Write $\eta_q=16\lfloor u/16\rfloor!/(u/16)^{\lfloor u/16\rfloor}$ for the upper discarded fraction. The fixed smooth tag requires $v_2(m)=2$ and $v_p(m)\le1$ at the odd primes through the fixed sieve cutoff. It includes every true squarefull-part-4 source. Incorporate these small hits in the fixed class translations. Allowing larger-prime square exceptions in the nominal count only enlarges its upper bound for this class. Let $Q_N(j)$ count matched pairs at $j$ with both sources retained and put $R_N(j)=C_N(j)-Q_N(j)$.

Every true source through $X$ moves from its proxy to its physical column by $\omega_{>z}(s)\le u$, since the product of any $u+1$ such primes exceeds $X$. Thus $2Q_N(j)\le Z_N(j)$, the retained nominal count in $[j,j+u]$. Only a discarded source can cause the loss of a matched pair, and source disjointness charges each discarded source at most once. Consequently

~~~math
\limsup_{N\to\infty}\mathbb E_N R_N\le\eta_q/k,\qquad
\limsup_{N\to\infty}\mathbb E_N Q_N^2
\le \frac{1+\delta_q}{4}(\lambda_q+\lambda_q^2),
\quad \lambda_q=\frac{u+1}{k}\,d,\quad 0<d\le1.
~~~

Here $d$ is the density of the smooth tag, and $\delta_q$ is the order-two relative error in §3. The moment bound uses $Z_N^2=(Z_N)_2+Z_N$ and the marked nominal comparison on the fixed bin of $u+1$ columns. The fixed valuation restrictions give residue densities in the Gaussian sum, and their fixed translations leave the CRT exponent unchanged. Endpoint strips of width $O(\log X)+u$ can be omitted in this estimate: the proxy count is restricted to interior sources of the matching shell, and the matching can first drop its $O(\log X)+u$ boundary source indices at either end, preserving the lower bound after reducing $d_k$ if necessary. Averaging the comparison on the physical shell and using zero pair counts elsewhere gives the displayed upper bound for the full prefix. With $q$ fixed, $\delta_q<1$ for all sufficiently large choices of $q$. For all sufficiently large $N$ the qualifying pair count therefore has the uniform second-moment bound $\mathbb E_N Q_N^2\le K_q$, where

~~~math
K_q=(u+1)/k+((u+1)/k)^2 .
~~~

The lemma also gives uniform integrability of the original matched counts in the prefix limit. For $M>0$, use $(C_N-M)_+\le(Q_N-M)_++R_N$ and $(Q_N-M)_+\le Q_N^2/M$. Then $\limsup_N\mathbb E_N(C_N-M)_+\le K_q/M+\eta_q/k$. Send $M\to\infty$ at fixed $q$ and then $q\to\infty$, using $\eta_q\to0$. Since $C_N1_{C_N>2M}\le2(C_N-M)_+$, the upper mean in the tail tends to zero.

For the density conclusion, choose one fixed $q$ with $\eta_q/k<d_k/4$. For all sufficiently large $N$ we then have $\mathbb E_N Q_N\ge d_k/2$. Cauchy–Schwarz yields $\mathbb P_N(Q_N>0)\ge d_k^2/(4K_q)>0$. A one-column shift changes the tested prefix frequency by at most $1/N$. This proves the lower frequency of adjacent doubles. [Order-two fixed-mark nominal comparison](../phase40/w1-ordinary-lambert-sol.md#12-packing-visible-bits-in-a-nominal-bin) · [High-moment strip and product trim](../phase40/w1-critical-squarefree-astra.md#11-higher-moment-trimming)

The named high-discrepancy `BA-107` witnesses have mean $\rho=1339103/(10^6k)$ and principal periods $(38,39)$, $(21,22)$ and $(18,19)$ for $k=2,3,4$, respectively. The first period has share $62/100$, $12/100$ or $30/100$ in the corresponding principal mixture. At period $n$ the two variants use the integers $a$ bracketing $\rho n-1$ in the proportions giving that mean. Each raw tile is $0\,1^{a-1}2\,0^{n-a-1}$ with $a<27$ and at least one trailing zero. The auxiliary component has weight $10^{-5}$ and uses tiles `100` and `012`, with share $(3\rho-1)/2$ on the latter. Both adjacent doubles and the $L=27$ occupancy-plus-excess observable vanish in these components, including across tile boundaries, regardless of the order of variants. The separate low-carry stretch-two witness has the same auxiliary component and a balanced zero-carry binary main row of slope $\rho$. This main row has no doubles or 27 consecutive occupied columns, since its raw mass in 27 balanced columns is at most $\lceil27\rho\rceil<27$. Each joint constraint thus excludes the named high-discrepancy mixtures and the named low-carry mixture. General `BA-107` remains open for stationary laws outside these witness families. [Phase 40 stationary witnesses](../phase40/w1-ordinary-lambert-sol.md#3-stationary-witnesses-for-the-strengthened-information) · [Barrier atlas](../../docs/atlas/barriers.toml)

**Open.** The requested discrepancy ceilings $0.85$, $0.80$ and $0.75$ remain open under the new stationary constraints. The $E(4)$ carry floor remains the Phase 40 value $6.637247\times10^{-12}$. A lower mean of the genuine width-four floor above $0.169558$ would settle the high-carry target. The new joint constraints leave that weighted-floor estimate open. [Phase 40 numerical carry and discrepancies](../phase40/w3-cross-track-exploitation-astra.md#ordinary-series)

## 6. Finite replay and scope

**Finite certificate.** The verifier uses integers and exact fractions. Its script-local AST audit checks arithmetic, calls, imports, and forbidden name and attribute references, including those assigned to aliases. The shared audit rejects dynamic attribute lookup via `getattr`. Poisson tails are enclosed by alternating sums for $e^{-1}$ and rounded outward. The replay checks 196,864 upper-carry inequalities, 1,024 packed-block identities, 5,184 signed transports with a nonlinear vector test, the polynomial mesh and exact tail certificate, the rectangle exponent budgets, and the two types of ordinary witness tiles. The half-line polynomial and transport arguments are paper deductions. [Verifier](../../scripts/phase41_lambert_residues_sol.py)

On $N=262,144$ actual cuts the width-eight raw residue has all 255 nontrivial characters nonzero. This is checked exactly by folding its histogram modulo the cyclotomic polynomial $Z^{d/2}+1$ for character order $d$, with $d$ a power of two. The parity bias is $4383/131072$, and the dither inverse marginal coefficient at 3 is $-4151/65536$. The mean normalized residue is at least 0.572835698723, the truncated floor mean is at least 0.423263549804, and the upper-carry price mean is at most 0.519629493356. Neither width-eight sign threshold is met by these measurements. The actual finite carry mean is $111179/262144$. These measurements and the core counts below concern this finite block alone. They support no asymptotic statement about $D^+$ or $D^-$.

For `11`, `101` and `1001` the measured core counts are 78,107, 30,603 and 10,327. Their finite completed frequency floors after the terminal charge are 0.282563312237, 0.101349933330 and 0.024003131573. For the finite terminal charge, sources through $N+w+100$ each contribute at most one to the sum over sampled cuts. For larger $m$ use $2^{\omega(m)}\le m$ and $\sum_{m>M}m2^{-m}=(M+2)2^{-M}$, giving total additional contribution below one. The replay also encloses the last carry by the deterministic geometric bound and propagates both endpoints backward to verify exact finite digits on the measured range. These are finite measurements, including the dither violation. They supply no prefix-limit evidence.

**External input.** The analytic ingredients are Mertens' prime sums, the repository's retained factorial and marked comparisons and its directed trial and recovery identities, and the sliding-block entropy characterization. These are used at the strengths linked above. No benchmark status is changed.
