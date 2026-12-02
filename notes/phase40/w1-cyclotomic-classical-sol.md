# Phase 40 Wave I · Cyclotomic spectra, prescribed windows and classical constants

## 0. Research scope

- **Exact mathematical target.** Determine the word laws and finite-state dimensions of finite-prime sparse cyclotomic sums. Construct computable equal-dimension examples in the dense family. Resolve additional dyadic Stoneham degrees and tighten the binary mixed-product bound. Test prescribed cap-two windows, the Stoneham reciprocal, weighted cube gaps and cubic sign correlations. Identify denominator reductions that apply to the actual classical constants.
- **Established inputs.** GF-225 and GF-226, the kernel-checked fixed-support orbit estimate, the Phase 16–17 dyadic and mixed Stoneham transfers, GF-101 fair selection and GF-126/GF-179 chart estimates. The published inputs used below include Li, Tao–Teräväinen, the BBP identities, Brent–McMillan and Davison–Shallit. [Phase 39 proofs](../phase39/w1-classical-general-sol.md)
- **Current decisive obstruction.** The sparse law is controlled by simultaneous valuation zeros on the actual log flow. For the other problems, the unresolved steps include growing-depth coincidences of Stoneham shell indices, fixed-start reciprocal sums, logarithmic-size weighted cube gaps, ordinary signed correlations in growing shift ranges, and radix orbit estimates for the full classical values.
- **Proposed method.** Use product Haar laws on the prime coordinates that retain a pole, effective open-interval digit selection, exact dyadic automata and local lifting, opposite runs for the prescribed window, and Gaussian moment interpolation for the classical denominators.
- **Independent alternative.** A direct distribution estimate on the actual digit shifts would bypass denominator bounds. For the mixed product, the Phase 17 bounded-cycle reduction gives a different route via the density of integer prefixes. For the cubic signs, a signed first-arrival estimate could bypass higher factorial moments.
- **Weakest sufficient new theorem.** To close the major remaining reductions it suffices to bound the mixed product's integer-prefix upper density by $4/11$, prove the two fixed-start maximal-prefix estimates in §L2, produce unbounded cube cuts with $3^{e_M}\tau_M\to0$, or control the signed first-arrival event after fixing the cube-shell cutoff and then removing it. For the synchronized classical heads, an orbit estimate with a common tail-compatible scale would allow a transfer.
- **Evidence classification.** The analytic deductions are labeled **Paper proof** or **Lean-supported paper proof** where they use a kernel theorem. A published theorem used as a hypothesis is **External input**. The exact replays are **Finite certificate**. Numerical onsets depending on Li's calibration are **Conditional**. Unresolved asymptotic statements are **Open**. Cross-model review is not independent human peer review.

Wave I was drafted from `9ca1247bc2087d0c22e4133100c07e17d4d059a4`. This revision starts from `d75916ab2fd4f7b3995d94c5d77d8dca1734c4d5` and addresses the R3-Sonnet review of `2fe1bd4f1cfafc179f3aa25839b99ef147f68d3a`.

## K1. Arbitrarily many off-radix primes

**Lean-supported paper proof.** Fix $b\ge2$ and distinct primes $p_1,\ldots,p_r\nmid b$, including $2$ when $b$ is odd. For each $p$, choose distinct positive $p$-free multiples $m$ of $o_p=\operatorname{ord}_p(b)$, with bounded integer weights $c_{p,m}$. Require $N^{o(1)}$ nonzero seeds through $N$ per prime. Set

$$
U_p=(p-1)\sum_m c_{p,m}\sum_{j\ge0}p^{-j} b^{-mp^j}.
$$

Set $s_m=\lfloor\log_p m\rfloor$ and take the real mantissa $t_m=m/p^{s_m}\in[1,p)$. Put $F_p(t)=\sum_m c_{p,m}p^{s_m}(1+(p-1)\mathbf1_{t<t_m})$ in $\mathbb Z_p$, and $R_p=\{t:F_p(t)=0\}$. The sum is uniformly convergent in the $p$-adic norm. At cut $n=p^s t$ the shifted finite prefix $P_{p,n}$ has denominator $p^{\max(0,s-v_p(F_p(t)))}$. Indeed $b^{mp^j}\equiv1\pmod{p^{j+1}}$ by induction using the binomial expansion. Replacing the radix factors in the prior terms by $1$ modulo the needed precision reduces each ray to $(p-1)\sum_{j=0}^d p^{-j}=p-p^{-d}$. The last depth is $d=s-s_m-\mathbf1_{t<t_m}$ when $s_m<s$. Terms with $s_m\ge s$ vanish in $p^sP_{p,n}$ modulo $p^s$. Consequently $p^sP_{p,n}\equiv-b^nF_p(t)\pmod{p^s}$.

On any event-free interval, a Fourier character $h=(h_p)_p\in\mathbb Z^r$ has reduced denominator

$$
\prod_{h_p\ne0} p^{\max(0,s_p-v_p(F_p(t_p))-v_p(h_p))}.
$$

At each prime all other terms are integral locally. This gives the exact cell cancellation rule. Coordinates with denominators tending to infinity are jointly Haar after restriction to a block of length at least $N^\epsilon$ at cuts of size $O(N)$, for any fixed $\epsilon>0$. Indeed every nonzero Fourier mode on these coordinates retains a denominator tending to infinity on the fixed support, bounded by $O(N^r)$. Apply the fixed-support estimate with a polynomial exponent greater than $r/\epsilon$. Any coordinates with bounded denominators can be included by splitting into their finitely many periodic phases, using the appropriate fixed power of $b$ on each progression. The resulting law on that cell is Haar on the growing coordinates times the cycle of the bounded coordinate tuple. These conclusions also hold on arbitrary fixed progressions of cuts. In particular every NN cell, with any number of nonresonant coordinates, has a Haar scalar sum as soon as one of them retains a growing pole. [Kernel-checked fixed-support estimate](../../NormalityChecker/SmoothOrbit.lean#L207)

Let $z_0$ be a noninteger rational of denominator coprime to $b$, let $\nu$ be its radix-cycle law, and put $y=z_0+\sum_p U_p$. Define

$$
Z_N=\frac1N\int_0^N\prod_p \mathbf1_{R_p}(x/p^{\lfloor\log_p x\rfloor})\,dx .
$$

Then every fixed word $w$ has frequency

$$
f_w(N;y)=(1-Z_N)b^{-|w|}+Z_N\nu[w]+o(1).
$$

The same formula holds on any fixed stride, with $\nu$ replaced by the corresponding subcycle. The extreme interval discrepancy is $Z_N D(\nu)+o(1)$.

Here are details for arbitrary cutoffs. Replace the resonance set temporarily by $R_{p,H}=\{F_p\equiv0\pmod{p^H}\}$. These finite step sets decrease to $R_p$. Remove the first $\sqrt N$ cuts and the $O(\log N)$ predecessors of each event. There are $N^{o(1)}$ events through $2N$, and the real tails then tend uniformly to zero, by bounded coefficients and at most one insertion per site per prime. Split further at all events and scaled boundaries of $R_{p,H}$, and into blocks of length $\lfloor N^{1/3}\rfloor$. Short end blocks cost $o(N)$ for fixed $H$. Off simultaneous $R_{p,H}$ at least one pole has depth $s_p-H$ or greater. The cell estimate gives Haar there, with or without the fixed offset $z_0$. The remaining disagreement with actual resonance is bounded in proportion by $O(\sum_p |R_{p,H}\setminus R_p|)+o(1)$. To see this, on each shell count the difference between the finite step sets for $H$ and $s_p$. Its rounding cost, even on fixed strides, is at most a constant per endpoint, totaling $N^{o(1)}$. Its integral cost is bounded by the scaled shell lengths times $|R_{p,H}\setminus R_p|$. The same bound controls replacing $R_{p,H}$ by $R_p$ in $Z_N$. On actual simultaneous resonance the prefix is the rational cycle. None of its atoms is a radix-cylinder endpoint, so the real tails preserve each fixed cylinder eventually. For all arcs, sandwich by arcs enlarged or shrunk by the maximum tail error. The Haar errors are uniform by a finite mesh, and the discrepancy itself changes by at most twice the radius of this sandwich plus the discarded mass. Let $H\to\infty$. This also explains why arbitrary arc counts at the atoms require care.

### Spectrum on the actual log-phase subgroup

Put $\omega_p=1/\log p$ and $G=\overline{\{t\omega\bmod1:t\in\mathbb R\}}\subseteq(\mathbb R/\mathbb Z)^r$. Equivalently its annihilator is $\{h\in\mathbb Z^r:h\cdot\omega=0\}$. With $f(v)=\prod_p\mathbf1_{R_p}(p^{v_p})$, using representatives $0\le v_p<1$, set

$$
Z(v)=\int_0^\infty e^{-u} f(v-u\omega)\,du .
$$

This defines a continuous function even for infinite seed sets. For a coordinate indicator, integration over past periods bounds the weighted translate difference by a constant times its circle $L^1$ translate difference, uniformly in initial phase. A product difference is bounded by the sum of these coordinate differences. The tail from $u>U$ is at most $e^{-U}$. Thus $Z_N=Z(\omega\log N)$ and the integer cut phases are dense in $G$ with every tail dense, since their time mesh tends to zero and the flow on $G$ is minimal.

For an aligned block of length $\ell$, the Haar contribution is uniform and the cycle part has support at most the period of $z_0$. Concavity and the chain rule bound normalized entropy between $1-Z_N-o(1)$ and $1-Z_N+(\log_b(2\pi_0))/\ell+o(1)$, where $\pi_0$ is that period. The aligned entropy characterization gives

$$
(\dim_{\rm FS}y,\operatorname{Dim}_{\rm FS}y)
=(1-\max_G Z,1-\min_G Z).
$$

Every intermediate accumulation value of $1-Z_N$ occurs, since $G$ is connected. The corresponding word and discrepancy accumulation laws follow from the same parameter. For a character of $G$ represented by $h$, $\widehat Z(h)=\widehat f(h)/(1+2\pi i h\cdot\omega)$. The denominator is independent of the representative. Hence if $Z$ is constant, $f$ is almost everywhere constant for Haar measure on $G$, with value $0$ or $1$. Each coordinate projects Haar measure onto the full circle. A nonzero seed with $m>1$ creates its own nonzero jump in a sufficiently deep finite reduction of $F_p$, because the $p$-free seed condition makes all mantissae distinct. If only $m=1$ is active its mass is nonzero throughout. Therefore a nontrivial family cannot have $f=1$ almost everywhere, and equal interior pairs are excluded. No independence of the reciprocal logarithms is required. [Aligned entropy characterization](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf)

**Explicit spectra.** In base $2$ use primes $3,5,7$, with weights $(1,-1)$ on the respective pairs $(10,14)$, $(28,32)$, $(51,54)$. The holes of $R_p$ are precisely $[m_1/p^2,m_2/p^2)$, so the displayed extrema on $G$ are an exact three-prime spectrum formula with explicit intervals. To evaluate the curve, partition $[e^{-U},1]$ at the coordinate shell and hole boundaries in the variable $x=e^{-u}$ and sum the lengths of intervals in simultaneous resonance. The omitted length is at most $e^{-U}$. For a hole of width $a_p$, its one-coordinate past mass at mantissa $t$ is $(a_p/(p-1)+|[1,t)\cap R_p^c|)/t$. The union therefore has mass between $2/27$ and $197/210$ at every phase. A neighborhood of the identity in $G$ misses every hole, and a coordinate projection gives a positive-measure hole. Thus the exact pair satisfies $2/27\le\dim_{\rm FS}y<\operatorname{Dim}_{\rm FS}y\le197/210$. The construction works for any finite prime set by choosing consecutive permitted seeds in a common sufficiently high scale on each axis. Then the holes can be made arbitrarily narrow, and their endpoints can be kept away from $1$ and $p$. A single ray on any one axis instead gives $(1,1)$ for any choices on the other axes.

## K2. Effective equal dimensions and the sharp coefficient threshold

**Paper proof.** For a prime $p\nmid b$ put $B=b^{\operatorname{ord}_p(b)}$ and $a_k=\sum_{j\ge0}p^{-j}B^{-kp^j}$ for $p\nmid k$. The achievement set $\{\sum_{p\nmid k} c_k a_k:0\le c_k\le K,\ c_k\in\mathbb Z\}$ is its full convex hull exactly for positive integers $K\ge K_*(b,p)$, where

$$
K_*(b,p)=
\begin{cases}
B(B-1)+1 & p\text{ odd},\\
B^2+(B-1)/2 & p=2.
\end{cases}
$$

Write $R_k=\sum_{\ell>k,\ p\nmid\ell}a_\ell$. By positivity and decreasing weights, $KR_k<a_k$ at any seed excludes the interval $(KR_k,a_k)$. If $KR_k\ge a_k$ for every seed, the child intervals cover their parent and recursively choosing one gives the full interval since the remaining tail tends to zero.

For odd $p$, the worst leading geometric tail occurs at $k\equiv-1\pmod p$ and has ratio $r=(B^{-2}+\cdots+B^{-p})/(1-B^{-p})$. Its inverse is $B(B-1)+(B-1)^2/(B^{p-1}-1)$, strictly between $K_*-1$ and $K_*$. At those seeds $k\ge p-1$ and $a_k\le B^{-k}(1+B^{-(p-1)k}/(p-1))$. The margin $K_*r-1$ is at least its value at $p=3$, namely $2/(B^3-1)$, which is larger than the tail correction. At other seeds $R_k\ge B^{-k-1}$ and $K_*/B$ dominates the same correction. Along $k\equiv-1\pmod p$ the full ratio $R_k/a_k\to r$, which proves the gap for all smaller $K$.

For $p=2$ the ratio $R_k/a_k$ is a weighted average of $(B^{2^{j+1}}-1)^{-1}$ with weights $2^{-j}B^{-2^jk}$. As $k$ increases the ratio of the weights at a larger and a smaller $j$ strictly decreases. Cross-multiplying the two averages proves that $R_k/a_k$ increases with $k$. Its minimum is at $1$. To bound $a_1/R_1$, set $x=1/(2B)$ and $z=1/(2B^3)$. The total weights beyond $j=1$, after normalization by $B^{-1}$, are at most $z$. With $B$ odd and $B\ge3$,

$$
\frac{(B^2-1)(1+x)}{1+(x+z)/(B^2+1)}
\le \frac{a_1}{R_1}
\le (B^2-1)(1+x+z).
$$

The lower bound exceeds $B^2+B/2-3/2$ since $1/(2B)+(1+x)(x+z)<1/2$ for $B\ge3$. The upper bound is below $B^2+B/2-1/2$. This proves the dyadic threshold and strict overlaps at the claimed bound for every prime.

**Computable construction.** Given a computable $\alpha\in(0,1)$, obtain rational slopes $q_j\to\alpha$ effectively. At stage $j$ take a macroblock length divisible by the denominator of $q_j$ and by $1,\ldots,j$. Use the mask $\lfloor q_j(n+1)\rfloor-\lfloor q_j n\rfloor$. Concatenate one macroblock for every assignment of radix-$b$ digits to its enabled sites, with zero elsewhere. A cycle of this kind has an exact aligned block law for every $\ell\le j$, given by the mixture of uniform distributions on the enabled sites of the masks in its macroblock. Concavity gives entropy at least $q_j\ell\log b$. For the upper bound across stages, the total number of possible length-$\ell$ masks for all slopes and starting phases is polynomial in $\ell$. Indeed the arrangement $\theta+kq=m$ in the unit parameter square has $O(\ell^2)$ lines, hence $O(\ell^4)$ faces including boundaries. Conditional on a mask, entropy is at most the enabled count times $\log b$.

Pad the start of stage $j$ by zeros to the next multiple of $\operatorname{lcm}(1,\ldots,j)$. Repeat its cycle enough that the cumulative length exceeds $2^{j+1}$ times the sum of the next cycle length and next padding bound. These lengths are known from the computable slopes. For any fixed $\ell$, initial stages contribute $o(1)$ in proportion, and partial cycles and padding contribute $o(1)$ uniformly over all cutoffs. The mean enabled count per aligned block tends to $\alpha\ell$. The limiting lower and upper entropies divided by $\ell\log b$ are trapped between $\alpha$ and $\alpha+O(\log\ell/\ell)$. Thus the computable sequence has both dimensions $\alpha$.

Prefix finitely many zeros to put the resulting computable number strictly inside the ray interval. At each step search using certified rational enclosures for a coefficient with residual strictly inside its child interval. Strict overlap guarantees the search terminates and preserves strict interior. The $a_k$ and tails are computable by geometric bounds, so this is a total coefficient rule from a computable name of $\alpha$. This realizes the dimensions within the dense ray representation, where the coefficient rule encodes the prescribed digit entropy.

## K3. Two Stoneham frontiers

### Parameter two

**Lean-supported paper proof with a finite certificate.** Let $b$ be odd and $X=\sum_{j\ge1}2^{-j}b^{-2^j}$. The degree-$d$ dyadic mass is $M_d(t)=\sum_{\sum_i2^{-v_i}\le t}2^{\sum_i v_i}$ over nonnegative integer deficits, in $\mathbb Z_2$. Its values on $[1,2)$ decide whether the leading denominator can disappear. The verifier splits $[1,2)$ by binary digits of the fractional part. In state $(a,n)$ for $M_a(n+f)$, read $f=(c+f')/2$ and sum over the $m\le n$ zero deficits. The resulting state is $(a-m,2(n-m)+c)$ weighted by $\binom am2^{a-m}$. States above their total possible Kraft sum absorb to $(-1)^{a-m}$. At each leaf the left endpoint value is evaluated by the same recurrence. The variation of a live state is divisible by $2^{a-n}$, since any contributing change involves at most $n$ zero deficits. Multiply this bound by the valuation of its row coefficient. If the endpoint loss lies strictly below all live variation orders, the loss is constant on the full half-open leaf. The certificate explicitly covers the entire shell.

For each certified degree the uniform finite loss implies that the normalized true prefix on shell $2^k\le n<2^{k+1}$ agrees with $M_d(n/2^k)$ modulo a fixed sufficiently high power of two for all large $k$. The terms required to that precision have only bounded total deficit, and each odd-radix unit $b^{-2^{k-v}}$ tends to $1$ uniformly on this finite list. Lower polynomial degrees have smaller pole depth by at least $k$ minus a fixed constant. Thus the reduced dyadic denominator grows and is $O(n^d)$ after clearing fixed rational coefficients. There are $O((\log N)^d)$ insertion sites through $N$, and geometric coefficient tails give a vanishing real error after charging the logarithmic predecessors of those sites. The fixed-support orbit theorem on blocks between insertions gives normality for the polynomial. Rational dilation then removes the common denominator. [Dyadic transfer and earlier degrees](../phase17/dyadic-stoneham-classification.md) · [Fixed-support theorem](../../NormalityChecker/SmoothOrbit.lean#L207)

**Finite certificate.** The three shell covers give normality in every odd base for rational polynomials of degree exactly 65, 96 or 129 by the preceding transfer. Degrees 65 and 96 already lie in the range 3 through 120 of [ST-31](../../docs/results.md#st-31). Degree 129 is the new degree beyond that range.

- Degree 65 uses precision 404 and 198 leaves. The minimum and maximum losses are 333 and 403, with first maximizer $131073/131072$.
- Degree 96 uses precision 651 and 259 leaves. The minimum and maximum losses are 550 and 650, with first maximizer $2127/2048$.
- Degree 129 uses precision 917 and 414 leaves. The minimum and maximum losses are 783 and 916, with first maximizer $524289/524288$.

### The actual binary mixed product

**Lean-supported paper proof with a finite certificate.** For $x=\alpha(2,3)\alpha(2,5)$,

$$
D^+(x)\le\frac4{11}+\frac{285}{10^{32}} .
$$

Use the Phase 16 bounded-denominator transfer. At shell $(K,L)$ write $P=3^K$, $Q=5^L$, and let $(a,d)$ count the omitted top-row and top-column levels. At ternary depth $h$ a retained position must have $L\equiv\alpha_3(a,d)\pmod{2\cdot3^{h-1}}$, and at quinary depth $k$ it must have $K\equiv\alpha_5(d,a)\pmod{4\cdot5^{k-1}}$. These residues are obtained from the unique lifted roots on strides $2$ and $4$ of

$$
S_{m-a}+p(S_{m-1}-S_{m-a})+p^d x_m,qquad x_j=q^{-j}2^{-q^j},\quad S_j=\sum_{i=1}^j x_i .
$$

The exact Mahler truncation for $S_{uz}$ at precision $p^D$ uses $\Delta^i g(0)\binom z{i+1}$ for $0\le i\le D-2$, with $g(z)=S_{u(z+1)}-S_{uz}$. The Phase 16 valuation bound $v_p(\Delta^i g(0))\ge i+1$ justifies dropping the rest. Full rectangles have growing denominators.

Use $\eta=10^{-30}$ and $\delta=10^{-31}$. Removing $[0,\delta N)$ costs $\delta$. Removing the boundary strips $P>(1-\eta)n$ and $Q>(1-\eta)n$ costs at most $(11/4)\eta+o(1)$ in proportion. The remaining shapes have $a\le43$, $d\le63$ and comparable positions give index differences $|\Delta K|\le66$, $|\Delta L|\le46$, by the corresponding integer power comparisons. At depths $(18,15)$ the replay lifts both roots for all 2,709 shapes and tests all 3,667,986 unordered pairs. There are 46,437 ternary distances at most 46, with zero among them having quinary distance at most 66. The moduli themselves exclude two distinct shells of one shape. Hence at most one plateau survives on the bulk. Its normalized mass is at most $4/11$ by the single-shape estimate, giving the stated bound for every fixed denominator cap and then for discrepancy. The zero-slack $4/11$ bound remains **Open**. [Phase 16 lifting and geometry](../phase16/mixed-product-precision.md#3-proof-of-theorem-1-certified-multi-depth-non-coincidence-ladder) · [Phase 17 exact integer-prefix reduction](../phase17/mixed-product-orbits.md#exact-reduction-to-integer-prefix-density)

## L1. A logarithmic raw lower bound up to the quarter horizon

**Paper proof using External input.** A fresh GF-101 selection can include the GF-179 tests and the following scalar tests. For every transcendental $y$ in the resulting cap-two field and every radix $b\ge2$, every sufficiently large $T$ admits the simultaneous bounds

$$
M\mathcal D_T(M)\ge
\begin{cases}
(1-1/b)M & 1\le M<L,\\
L/2 & L\le M\le T/4,
\end{cases}
\qquad L=\left\lfloor\tfrac18\log_b H\right\rfloor,
\quad H=2^{\lfloor\log_2 T\rfloor}.
$$

Here $\mathcal D_T(M)$ is the maximum extreme interval discrepancy of a window of exactly $M$ starts among the first $T$. The fields obtained by earlier selections may require a separate argument.

The finite observation is that a run $0^L$ beginning at $i$ and a run $1^L$ beginning at $i+M$ force the counts of $[0,1/b)$ on $[i,i+M)$ and $[i+L,i+L+M)$ to differ by $L$, when $M\ge L$. One of the two errors from $M/b$ is at least $L/2$. If $M<L$, use the initial part of any such zero run.

At dyadic horizon $H$, use all $L\le M\le H/2$. For each $M$, greedily select $i$ in $[H/4,H/2-L]$ so that the pairs of length-$L$ digit intervals at $i$ and $i+M$ are disjoint across chosen starts. Each chosen pair excludes at most $8L$ candidates, so there are $\gg H/L$ pairs. Under Haar measure on the scalar starting point, the indicators for $0^L,1^L$ at these paired starts are independent with mean $b^{-2L}$. Their count has mean $\mu\gg H^{3/4}/L$. Its eighth centered moment is $O(\mu^4)$, by expanding the product and retaining only terms in which no index occurs once. Each distinct index costs at most a constant times its Bernoulli mean.

For use on computable charts, replace each paired indicator by a trigonometric polynomial minorant constructed as follows. Shrink each cylinder interval by $H^{-20}$ at each end and convolve its indicator with a Fejér kernel of degree $\lfloor H^{50}\rfloor$. Outside the unshrunk interval the convolved value is $O(H^{-30})$, from the bound on the kernel tail beyond $H^{-20}$. Multiply the two convolved values at the paired shifts and subtract a certified upper bound on that leakage. This polynomial lies below the paired indicator, has bounded sup norm, and its Haar $L^1$ error is $O(H^{-20})$, by the marginals and the shrinkage. Write $S_M$ for its sum at the selected starts. Under Haar, the resulting eighth centered moment differs from the Bernoulli moment by $O(H^{-12})$ by the difference-of-powers inequality and the $L^1$ error. The polynomial may be made computable with rational coefficient approximations and an additional certified downward error of $H^{-20}$ per pair.

Localize each nonconstant scalar chart on a clopen coding prefix inside its regular interval, as in GF-101. There the angular phase derivative has a positive lower bound and Li gives $|\int e(mg(t))\,d\mu(t)|\le C |m|^{-\epsilon}$ for nonzero integer $m$. Every nonconstant Fourier term in the eighth centered moment is divisible by $b^{\lfloor H/4\rfloor}$ as an integer frequency. This handles cancellation between times without a direction-uniform grouping estimate. The coefficient absolute sum is $H^{O(1)}$ since the degree per cylinder and the number of factors per summand are polynomially bounded. Consequently the same eighth moment bound holds after a summable error on the chart. On that chart

$$
\sum_{M=L}^{H/2}\int |(S_M-\mu)/\mu|^8\,d\mu_{\rm chart}
\ll H^{-2}L^4
$$

for all sufficiently large $H$. In this display $\mu$ in the integrand denotes the reference count mean for the relevant $M$. A total tail cutoff for the fair selection is obtained by guessing the integer onset and an integer multiple of, for example, the geometric majorant $H^{-1}$. Each guess has a total cutoff, also after the factor for conditioning on a coding prefix. At a nonconstant chart choose the GF-101 fair point with all this countable collection of tests in its pool. For a matching guess the total energy is finite. Eventually every $S_M$ is then positive simultaneously, and each positive minorant count supplies the two runs. A scalar chart constant over the previous field carries the inherited result, and the algebraic base field contributes no transcendental scalar. Running these extra tests alongside the original field and GF-179 tests gives the stated fresh selection. Since $H\le T<2H$, the lengths $M\le T/4$ are covered. [GF-101 fair selection](../phase31/cap-two-fields.md#d5-fair-selection-including-unknown-zero-cylinder-masses) · [GF-126 and GF-179](../phase36/w1-cap2-reciprocal-sol.md#j-moving-windows-of-every-length) · [Li, Theorem 1.5](https://doi.org/10.24033/asens.2525)

**Conditional calibration.** On a localized regular chart, take a computable lower bound $m_0>0$ for the angular phase derivative on the cutoff support and a computable upper bound $A_0$ for the sum of the phase and amplitude norms. Extend the phase smoothly past the support of the cutoff, which is one on the support of the localized measure. With the GF-150 integer calibration $Q_{\rm Li}$, the sufficient frequency threshold is

$$
\xi_0=\max(Q_{\rm Li},m_0^{-Q_{\rm Li}},A_0^{Q_{\rm Li}}).
$$

Li then gives the scalar exponent $\epsilon=1/Q_{\rm Li}$ directly on this chart, and the trivial bound at smaller frequencies can use $C=\max(1,\xi_0^\epsilon)$. One explicit Fourier coefficient budget for the window tests is $H^{1000}$ after increasing a fixed onset. Each univariate factor has $O(H^{50})$ bounded coefficients, pairing squares that count, and expansion to degree eight uses at most $O(H^8)$ choices of starts and centering factors. Taking $C b^{-\epsilon H/4}H^{1000}\le H^{-12}$ is sufficient for moment transfer. This gives a computable onset without the GF-179 mixed-direction constants or any loss from a scalar derivative sublevel estimate on the regular chart. A numeric calibration for Li's fixed stationary measure remains **Open**. [GF-150](../phase34/constructive-normality.md#3-effective-type-and-the-one-missing-calibration)

## L2. A stronger reciprocal packet obstruction

**Paper proof.** In the Phase 39 notation $t=3^k$, $B=2^t$, $a=U/(tB)$, $x=1/\alpha(2,3)$, let $J=tB^4/U-tB^2/(3U^2)$ and $Z=J+t/(9U^3)$. The first half is governed by the orbit of $J$, and the second by the orbit of $B^3J$ plus the cubic correction $x^3/(9t^2)$, with total real phase comparison error $O_h(t^{-1})$ in each half at fixed frequency $h$. This follows by expanding the reciprocal of $a+B^{-3}/(3t)$ through degree two in the added term, with exact remainder using $3B^2U+1$, then bounding the remaining Stoneham tail by $O(B^{-9}/t)$.

In the second half compare the prefix Weyl sums with and without the cubic phase. The successive differences of their prefix errors have magnitudes $2|\sin(\pi u)|$ up to the stated total error, where $u=h2^j x^3/(9t^2)$. At the first $j$ with $|u|\ge1/4$, one has $|u|\in[1/4,1/2)$. If $|u|\ge1/3$ its sine magnitude is at least $\sqrt3/2$. Otherwise the next doubled phase lies in $[1/2,2/3)$ in magnitude and gives the same bound. Both indices lie inside the second half for large $t$ since $j=2\log_2 t+O_h(1)$. Thus the maximum absolute prefix comparison error is at least $\sqrt3/2-o(1)$, strengthening $1/\sqrt2-o(1)$.

**Open.** To prove normality by the present comparison it suffices, at every fixed $h\ne0$, to establish $o(t)$ maximal-prefix sums on $e(h2^jJ)$ and on $e(h2^j(B^3J+x^3/(9t^2)))$, each up to $3t$ terms. The proof above limits a uniform quadratic comparison in absolute error. The first-half denominator and the distinct-residue estimate apply at the fixed start but do not give its Weyl cancellation. [GF-226 packet](../phase39/w1-classical-general-sol.md#m1-the-cubic-correction-on-the-reciprocal-stoneham-packet) · [GF-187 return bound](../phase36/w1-cap2-reciprocal-sol.md#k1-distinct-residues-in-the-actual-stoneham-packet)

## L3. The weighted cube and the cost of nonzero local deficits

**Paper proof with the Gauss and Mertens estimates as External input.** Let $r_p(m)$ count triples in $\mathbb F_p$ with sum of cubes $m$. For $p\equiv2\pmod3$ it equals $p^2$. At $p\equiv1\pmod3$ and $m\ne0$,

$$
|r_p(m)-p^2|\le 6p+2\sqrt p\le8p .
$$

With additive orthogonality, expand the cube of the sum of two Gauss sums $G_1\bar\chi(t)+G_2\chi(t)$ for $t\ne0$. The $G_1^3,G_2^3$ terms are constant in $t$, so the additive twist sums to $-1$. These terms contribute at most $2\sqrt p$ after division by $p$. The remaining terms each produce a Gauss sum of size $\sqrt p$ and contribute a combined $6p$. The larger $O(p^{3/2})$ error can thus occur only at the zero target in this argument.

Consider a first-moment CRT strategy assigning disjoint subsets of primes $p>16$ to $K$ offsets, using only nonzero targets at their assigned primes and demanding a factor at most $e^{-1}$ per offset. Since $-\log(r_p(m)/p^2)\le16/p$, the product $W$ of the assigned primes must satisfy $\sum_{p\mid W}1/p\ge K/16$. Split that sum at $\log W$. Above the split there are at most $\log W/\log\log W$ factors. The Mertens bound below the split gives $K/16\le\log\log\log W+O(1)$. Thus the cost of obtaining all the deficits from generic nonzero residues is much higher than the zero-residue cost. A strategy mixing zero and nonzero targets can apply the bound to the subset of offsets served entirely by nonzero targets.

**Open.** The congruence obstruction at $4,5\bmod9$ and the known sublogarithmic gaps still give no unbounded cuts with $3^{e_M}\tau_M\to0$ for $C_1(3)^3$. The real approximant needs a gap of at least $(4/3+\delta)\log_4 M$ under the existing general depth and coefficient bounds, or a corresponding extra depth loss at shorter gaps. The nonzero-target estimate restricts this particular CRT route. [Phase 39 depth test](../phase39/w1-classical-general-sol.md#m2-structural-limits-and-known-unbounded-gaps-for-the-weighted-cube) · [Ghidelli gap theorem](https://arxiv.org/abs/1910.05070)

## L4. All orders of fixed-shift logarithmic signed correlations

**Paper proof using External input.** Keep the Phase 39 notation $f=1*\chi$, $S(n)$ the number of distinct split primes in $n$, $f(n)/|f(n)|=\xi^{t(n)}$ on support, and $\xi=e^{i\pi/3}$. Fix distinct shifts $h_0,\ldots,h_{r-1}$ for any $r\ge2$. At the anchor use the actual sign of either integral projection, and at each other shift use the support indicator of $f$. Restrict to fixed reduced residue classes modulo a multiple of the conductor. The logarithmic average of the product, normalized by $\log X$, tends to zero, even after multiplying by indicators of any fixed collection of exact split counts or split-count differences, uniformly in the integer right sides of these equations. The shifts and moduli are fixed.

Expand the sign in the three odd phase characters. On the support use one multiplicative factor $\xi^{jt(n)}u_0^{S(n)}$ at the anchor and factors $u_i^{S(n)}$ on competitor support, with each $|u_i|=1$. Expand the residue indicators in Dirichlet characters. The product of all the resulting multiplicative functions has values at primes given, up to a Dirichlet character, by $\prod u_i$ on split primes and by $\xi^j,\xi^{-j}$ on the two nonsplit classes. For any comparison Dirichlet character, work modulo the common modulus of all characters. If it does not factor through $\chi$ after absorbing the fixed twists, the mean prime product against it is zero by orthogonality on the kernel of $\chi$. Otherwise the sum of the two nonsplit phases is either $1$ or $-2$, since $j$ is odd. The real part of the mean is at most $2/3$. The prime number theorem in progressions and partial summation show that this product does not weakly pretend to any Dirichlet character. Tao–Teräväinen Corollary 1.6 gives logarithmic cancellation at every fixed vector of twists. Fourier inversion for the exact counts or differences is bounded in absolute value by the integral of the absolute normalized twisted sum. That integral tends to zero by dominated convergence and is independent of the chosen integer right sides.

**Open.** This yields a fixed-shift all-orders result for the true sign. The factorial-moment transfer still requires a quantitative ordinary-mean estimate in the growing shift range or a signed first-arrival result. The logarithmic and ordinary normalizations differ, and the bound has no decay scale for summing over the growing collection of shifts. [Tao–Teräväinen, Corollary 1.6](https://arxiv.org/abs/1708.02610) · [Phase 39 signed window reduction](../phase39/w1-classical-general-sol.md#m3-actual-cubic-signs-conditioned-on-the-split-prime-count)

## M1. A larger π² fibre and two eliminated prime bands

**Paper proof using External input.** Write $C_s(a)=\sum_{n\ge0}4096^{-n}\sum_{j=1}^{24}a_j/(24n+j)^s$. Use the Phase 39 order-two rows $A,B$ for $\pi^2$. Here $A$ lifts $(16,-16,-8,-16,-4,-4,2,0)$ through three copies weighted by $16^{-v}$, and $B=36E_1-36E_2-12E_3+6E_6$, with $(E_d)_j=(2d)^2 2^{-j/2}$ for $2d\mid j$ and zero otherwise. Add the row $C'$ from the dilogarithm identity obtained by subtracting Adegoke's (5.9) from twice (5.12) and multiplying by $48/5$. The identity is

$$
\pi^2=\frac{144}{5}\Re\operatorname{Li}_2(i/2)
-\frac{144}{5}\Re\operatorname{Li}_2((-1+i)/2)
-\frac{48}{5}\Re\operatorname{Li}_2((1+i)/4).
$$

The three dilogarithm indices are embedded at slots $2k,k,3k$ respectively, with numerator factors $4,1,9$ for the change of denominator. All have the same geometric weight on period 24. At odd slots prime to 24, $C'=(9/10)A$ coordinatewise. At odd slots divisible by 3, the third dilogarithm contributes a nonzero extra term and the other odd contribution is still $(9/10)A$. Thus $A,B,C'$ are linearly independent and the $\pi^2$ fibre in their span is an affine plane.

If $C=C'/10$ denotes the old row of value $\pi^2/10$, set $E'=10C'-9A=100C-9A$ and $F'=2B-E'=9A+2B-100C$. Both have value $\pi^2$, since their coefficients on $A,B,C'$ sum to one. At a site $2p$ for $p>3$ prime, after including its row weight, the $A,C',B$ coefficients are respectively $-32\cdot2^{-p},0,144\cdot2^{-p}$. This uses the real parts of the Gaussian powers at odd indices. Therefore $F'$ has zero coefficient at every prime site $p>3$ and every site $2p$ with $p>3$. Its coefficient at every $3p$ with $p>3$ is nonzero, since the extra term there is a nonzero real part of $((1+i)/4)^p$. At native truncation $24N$, the two bands $(12N,24N]$ and $(8N,12N]$ have no such prime denominator factor at all, and in $(6N,8N]$ every sufficiently large prime contributes pole order two from the unique surviving multiple $3p$. The contribution from this band is $4N+o(N)$ to log denominator, by the prime number theorem. [Adegoke, equation (5.15)](https://arxiv.org/html/1603.05810#S5.E15) · [Earlier $A,B$ fibre](../phase39/w1-classical-general-sol.md#j1-an-order-two-value-fibre-and-a-change-of-prime-band)

The same clock gives a general test for any order $s$ and every fixed band $(X/(h+1),X/h]$, where $X=24N$. For $r=p\bmod24$ and $\varepsilon=(2/p)\in\{-1,1\}$, let $j_k$ be the representative of $kr$ in $1,\ldots,24$. Modulo a prime $p$ in that band, the prefix multiplied by $p^s$ has residue

$$
\sum_{k=1}^h \frac{a_{j_k}}{k^s}\,
\varepsilon^k 2^{k(r-1)/2-12\lfloor(kr-1)/24\rfloor}.
$$

For large $p$ the only terms that survive are the $kp$ sites. Euler's criterion reduces $2^{-(p-r)/2}$ to $\varepsilon2^{(r-1)/2}$. This yields finitely many rational tests for a full top pole on any fixed collection of bands. A zero residue generally only means a loss of at least one layer, while the two eliminated bands of $F'$ have identically zero site coefficients. The order-three test uses the period-24, base-4096 row for $672\zeta(3)$ with initial coefficients $(2048,-11264,-1024,11776)$, in the exact form displayed by Borwein and Bradley. Broadhurst's equation (48) gives a related identity for $(7/8)\zeta(3)$ in his $S_{3,1}$ and $S_{3,3}$ series. His equation (49) concerns $\beta(3)=\pi^3/32$. [Borwein–Bradley, p. 6](https://carmamaths.org/resources/jon/Preprints/Papers/Published-InPress/Zeta21/z21.pdf#page=6) · [Broadhurst, equations (17), (48), (49)](https://arxiv.org/abs/math/9803067)

## M2. Synchronized ten-head law and the full-limit constraint

**Lean-supported paper proof.** Enlarge the Phase 39 synchronized eight-head tuple by using two further representations $B,C'$ for $\pi^2$ on the same ray partition. Its order-two rank is now four. To see this, the odd slots of $A,C'$ at a unit and a multiple of 3 first force both coefficients to vanish in a relation with the even rows. The even rows $B,E_1$ are independent by comparing $2$ and $4$. The order-one block retains rank five and the nonzero order-three block retains rank one. The ten coordinates are the five order-one rows for $\log 2,-\log(3/2),-\tfrac12\log(5/4),\arctan(1/2),\pi$, the four order-two rows $E_1,A,B,C'$ (with $E_1$ representing $\operatorname{Li}_2(1/2)$), and the order-three row for $672\zeta(3)$. Rank is computed across separate order slots. The Phase 39 last-pole argument therefore makes all ten heads jointly uniform at each fixed sufficiently large ray cutoff. In particular the differences $B-A$ and $C'-A$ between the three $\pi^2$ heads are jointly uniform, and adjoining further rational forms preserves joint uniformity whenever the whole collection of forms is independent. Both differences tend to zero in the real limit.

There is an exact scale constraint on any estimate intended to transfer these difference coordinates. For a nonzero difference $d_m$ of heads and $b^N|d_m|\le\epsilon<1/2$, all of its first $N$ orbit points lie in the arc of radius $\epsilon$ about zero. Its discrepancy is at least $1-2\epsilon$ by testing that arc. Hence uniform-in-head convergence in any tail-compatible regime is impossible for the full ten coordinates. For a projection to the actual constant space, one needs estimates on a complement of these forced differences, or an explicit treatment of the dependence in the limiting law. [GF-225 synchronized heads](../phase39/w1-classical-general-sol.md#j2-mixed-order-joint-uniformity)

## M3. Gaussian rational log identities with simultaneous moment cancellation

**Paper proof.** Let $w$ be a nontrivial Gaussian rational sufficiently close to $1$, fix $d\ge1$, and let $R(X)$ be the monic polynomial whose distinct roots are $w^k,\bar w^k$ for $1\le k\le d$. Take $w^k\ne1$ so $R(1)\ne0$. Put $P(X)=R(X)(u+v(X-1))$, choosing the rational $u,v$ so that $P(1)=c$ and $P'(1)=a$ for any prescribed rational $c,a$. Write $P(X)=\sum_j q_j X^j$ and $z_j=1-w^j$. Choose $w$ near enough to $1$ that $|z_j|<1$ and $j\arg w\in(-\pi,\pi)$ for $0\le j\le2d+1$. Then

$$
\sum_j q_j\operatorname{Li}_1(z_j)=-a\log w,
\qquad
\sum_j q_j z_j^k=c\quad (1\le k\le d).
$$

Indeed $\operatorname{Li}_1(z_j)=-j\log w$, and the binomial expansion of the $k$th moment evaluates $P$ at $1,w,\ldots,w^k$. Set $c=0$ to cancel both real and imaginary parts of the first $d$ moments. For $w=1+i/16,d=2,a=-1$ this gives five nonzero arguments with moduli below $1/2$ and synthesizes $\log(1+i/16)$. The third moment has both projections nonzero. A desired principal log in the right half-plane can be built from such small factors by subdividing the segment from $1$ to the target and taking successive ratios of adjacent Gaussian rational points. The arguments telescope with zero winding. This includes positive rational logarithms and $\arctan(1/2)$ as the imaginary part of $\log(1+i/2)$, while an endpoint $i$ can use the segment in the closed first quadrant and gives $\pi/2$.

There is actual **denominator transfer** for the native log prefixes. Write $M_k=\sum_j q_j z_j^k$. At a rational prime $p\nmid2$ away from the coefficient denominators, the Frobenius map on $\mathbb Z[i]/p$ fixes $i$ for $p\equiv1\pmod4$ and sends $i$ to $-i$ otherwise. Thus $M_{kp}$ has the corresponding reduction of $M_k$. In a prefix through $X$ with $p^2>X$, only the indices $kp$ can contribute a $p$-pole, and $p\sum_{n\le X}M_n/n$ reduces to $\sum_{k\le X/p} M_{kp}/k$. Every prime $X/(d+1)<p\le X$ outside the fixed exceptional set disappears from both denominators for large $X$ when $c=0$. If both projections of $M_{d+1}$ are nonzero, both poles survive generically in the next band. This is a reduced-denominator statement for the real and imaginary approximants. Larger native truncations still carry fixed-base powers and lower prime bands. An estimate strong enough to transfer to actual digit frequencies is **Open**.

## M4. Matched harmonic, divisor and Brent–McMillan approximants for γ

**Paper proof.** For $n=b^m$ synthesize $\log n=m\log b$ by the preceding log construction with $c=0$, then add a single real zero-log carrier from $a=0,c=1$. This gives an exact log expansion $\log n=\sum_{k\ge1}M_k(m)/k$ whose first $d$ moments equal $1$. The fixed rational arguments and weights have a fixed finite denominator support, independent of $m$. They can be chosen with moduli at most any fixed $\rho\in(0,1/2)$ by subdividing the log factors sufficiently finely. The truncation error through $X$ is $O((m+1)\rho^X/(X+1))$.

For $H_X-\sum_{k\le X}M_k(m)/k$, the polar coefficient at each prime $p>X/(d+1)$ is zero for large $X$ outside the fixed support. In fact $pH_X\equiv H_{\lfloor X/p\rfloor}\pmod p$, and Frobenius for the log sum gives the same coefficient. Taking $X=n$ gives an approximation to $\gamma$ with error $O(1/n)$ after canceling arbitrarily many fixed top bands. For the divisor-summatory approximation $(D(n)/n+1)/2-\log n$, the natural rational part has only radix-prime support. Here one uses $c=0$ throughout to preserve this support in the same high bands for the geometric log prefix. The known $O(n^{-1/2})$ divisor error governs that approximation.

**Paper proof using External input.** In the Brent–McMillan quotient set $K=8n$, $B=\sum_{k=0}^K n^{2k}(K!/k!)^2$, $A=\sum_{k=0}^K n^{2k}(K!/k!)^2H_k$. Use

$$
G_n=\frac{A}{B}-\sum_{k=1}^{8n}\frac{M_k(m)}{k}.
$$

For $K/2<p\le K$, $p\nmid B$ and $p$ outside the fixed exceptional set, $pA/B\equiv1\pmod p$ by the Phase 39 Bessel shell calculation, while $p$ times the new log prefix also reduces to $1$. Thus the order-one poles of $A/B$ at all such unit-Bessel primes disappear in $G_n$. The Brent–McMillan identity and the quotient truncation bound give $G_n-\gamma=\Theta(e^{-4n})$ with eventual positive sign, since the geometric log remainder with $\rho<1/2$ is smaller than $e^{-4n}$. The pole statement is conditional only at primes dividing $B$, where the order-one calculation supplies no conclusion. [Brent and Johansson](https://arxiv.org/abs/1312.0039) · [Phase 39 Bessel shell](../phase39/w1-classical-general-sol.md#k1-eulers-constant-outside-linear-harmonic-extrapolation)

**Paper proof using Sondow's identity as External input.** There is also an exact matched Sondow construction. Use $I_n=\binom{2n}{n}\gamma+L_n-A_n$ and $d_{2n}A_n\in\mathbb Z$ for $d_{2n}=\operatorname{lcm}(1,\ldots,2n)$. The log weights in equation (11) have denominators dividing $\operatorname{lcm}(1,\ldots,n)$. For $n\ge3$ let $\mathcal P$ be the primes in $(n,2n]$. Synthesize each log argument via positive rational factors $w$ near $1$ with $w$ integral and $w-1$ a unit at every prime of $\mathcal P$. Here is a construction. Choose strictly increasing intermediate points on the real multiplicative path from $1$ to the argument, with ratios in a fixed small open interval above $1$. Choose the intermediate rational points in small neighborhoods on that path, with prescribed nonzero residues modulo each prime of $\mathcal P$ and different residues at adjacent points, including the endpoints. There are at least three nonzero choices at each prime, so the intermediate residues can be chosen in order, forbidding the endpoint residue at the last intermediate point. Dyadic rationals in any open interval can realize these prescribed residues by choosing the power of two in the denominator large enough and applying CRT to the numerator. The ratios then have the required local properties. Use $d=1,c=0$ in the log construction for each factor and truncate the resulting form at $2n$, calling it $T_n$.

Let $Z_n$ be the truncation of a fixed real zero-log carrier with $d=1,c=1,a=0$, taking $w=1+2^{-10}$. For every $p\in\mathcal P$ we have $pZ_n\equiv1\pmod p$. Use CRT to select one integer $c_n$ with

$$
c_n\equiv p(A_n-T_n)(pZ_n)^{-1}\pmod{p^2}
\qquad(p\in\mathcal P).
$$

All terms are locally integral after the indicated multiplication by $p$. Then $A_n-T_n-c_nZ_n\in p\mathbb Z_p$ for every prime of $\mathcal P$. The binomial coefficient has order exactly one at these primes. Thus the reduced denominator of $(A_n-T_n-c_nZ_n)/\binom{2n}{n}$ omits the entire band $(n,2n]$, including the primes originally introduced by the normalization. The construction preserves Sondow's error scale. Take all atom moduli below $2^{-8}$, with factor increments bounded below by a fixed positive constant and with $O(\log n)$ factors per log. The absolute coefficient sum in $T_n$ is at most a polynomial in $n$ times $4^n$, from the binomial coefficients in the log weights and the bounded factor weights. Choose $0\le c_n<\prod_{p\in\mathcal P}p^2=\exp((2+o(1))n)$. The geometric remainders through $2n$ are then $o(16^{-n})$ even before division by the binomial coefficient. The exact local removal has a height cost from the intermediate rational points and CRT coefficients. [Sondow, Theorems 1 and 9 and equation (11)](https://arxiv.org/abs/math/0209070)

**Open.** These identities remove top-band contributions while leaving possible high powers of fixed primes and the Bessel factor in the denominator. They do not establish an irrationality-grade bound on the total reduced height. Positive lower finite-state dimension or disjunctivity would prove irrationality. Simple normality alone would not, since a rational purely periodic word can have equally many occurrences of each digit in its period.

## M5. Prescribed-radix Padé residues and Cahen's period congruences

**Paper proof.** For $x\in\{-1,1,2\}$ use the Phase 39 diagonal Padé rows $P_n(x)=Q_n(-x),Q_n(x)$. For a positive integer $M$ coprime to $x$ and $M\mid n$,

$$
P_n(x)\equiv x^n,\qquad Q_n(x)\equiv(-x)^n\pmod M .
$$

Every nonleading term of the falling-factorial formula contains $n$. This gives prime-power lifting on the zero side of the reflection law. For $x=\pm1$ the rows are coprime and the reduced numerator and denominator are both units at all prescribed radix primes on a positive-density progression of indices. For $x=2$ use the integer scaled columns $U_n=2^{-n}P_n(2)$ and $V_n=2^{-n}Q_n(2)$, with recurrence $W_{n+1}=(2n+1)W_n+W_{n-1}$. At odd prime powers the previous congruence applies after division by $2^n$. Modulo $2^a$, the augmented state of the two adjacent columns and the index modulo $2^a$ evolves by a permutation of a finite set. Invertibility follows from the coefficient 1 on $W_{n-1}$. A multiple of its return period is the initial state, with both columns equal to 1. The reduced row then has odd entries and the scaling has removed its full common divisor. Intersect with the odd-modulus progressions. This gives arbitrarily prescribed radix support avoidance for the unbounded reduced denominators of all three constants.

The integral Padé remainder also gives $q_n^2|e^x-P_n/Q_n|\asymp_x n^{-1}$ on these progressions, where $q_n$ is the reduced denominator. Multiply the remainder by $Q_n$ divided by the square of the gcd. The quotient $Q_n/((2n)!/n!)$ tends to $e^{-x/2}$, and the remainder integral is comparable to $(n!)^2/(2n+1)!$. For $|x|=1$ the gcd is 1, while for $x=2$ the factor $2^{2n}$ cancels against the square of the gcd up to a fixed factor. When $\gcd(b,q_n)=1$, the distance from the shifted rational to an integer is at least $1/q_n$ at every shift. Hence $\lfloor b^j e^x\rfloor=\lfloor b^j P_n/Q_n\rfloor$ for every $0\le j\le\log_b(q_n n)-O_x(1)$. This is exact digit-prefix transfer up to the stated height scale. The positivity of the density here refers to approximant indices. A positive-density event on the actual digit positions remains **Open**. [Phase 39 Padé formula and remainder](../phase39/w1-classical-general-sol.md#k2-a-residue-reflection-and-determinant-for-exponential-padé-approximants)

**Paper proof using External input.** Number the convergents to Cahen's constant starting with $q_0=1$ for $[0]$. Davison–Shallit's continued fraction $[0;1,q_0^2,q_1^2,\ldots]$ gives $q_{k+1}=D_k$ for $k\ge1$, where $D_k=\prod_{0\le j<k,\ k-j\text{ odd}}s_j$, with Sylvester terms $s_0=2,s_1=3$ and all later terms congruent to $1\pmod6$. Indeed $q_2=D_1=2$ and $q_3=D_2=3$. Since $s_{k+1}=1+D_kD_{k+1}$, the alternating products obey $D_{k+2}=D_k^2 D_{k+1}+D_k$, the same recurrence as $q_{k+3}$. Thus $D_k\equiv2\pmod6$ for odd $k$ and $D_k\equiv3\pmod6$ for even $k$, excluding every sufficiently large reduced denominator coprime to 6 for approximations of error below $1/(2Q^2)$ by Legendre's criterion. [Davison–Shallit, continued fraction for Cahen’s constant](https://doi.org/10.1007/BF01332350)

More generally fix finite nonempty sets of primes taken from each parity of the Sylvester terms, all off a prescribed radix $b$. Let $L_0,L_1$ be the least common multiples of their orders of $b$, respectively. Every sufficiently late denominator $D_k$ contains the full selected set from one parity. Consequently any sufficiently high-height eventually periodic base-$b$ rational approximation with error below $1/(2Q^2)$ and period length $d$ satisfies $L_0\mid d$ or $L_1\mid d$. Here $Q$ is the reduced denominator, which divides $b^u(b^d-1)$ for preperiod length $u$. The two sets may be chosen to make both $L_i$ arbitrarily large, since within each parity Sylvester terms are pairwise coprime and only finitely many primes have order below a fixed bound. This specifies which period lattices can contain the strong approximants, including exclusions for entire progressions of candidate periods. No fixed-period constraint of this kind gives a lower digit-frequency bound. [Davison–Shallit](https://doi.org/10.1007/BF01332350) · [Phase 39 Cahen denominators](../phase39/w1-classical-general-sol.md#k3k4-cahen-and-algebraic-newton-orbits)

## M6. Changed obligations in the fixed benchmark roster

The following are the roster entries for which the representation graph and Phase 39–40 mechanisms change a specific proof obligation. [Representation graph](../phase38/representation-graph.json) · [Fixed benchmark roster](../../docs/benchmarks/classical-constants.toml)

- **BC-08 and BC-23, π and π/4.** The synchronized-head constraint applies to the BBP path, and Gaussian moment identities yield a separate log path with exact removal of prescribed top bands. For π/4 the rational factor preserves the denominator conclusion outside finitely many primes. Full-value transfer must account for fixed-prime powers and the remaining bands.
- **BC-09, BC-10, BC-11 and BC-13, ln 2, ln 3, ln 10 and arctan(1/2).** Small-factor Gaussian interpolation removes any fixed number of native denominator bands. The exact log relation for ln 10 also has to be respected in any synchronized transfer. The specific unresolved step is an orbit estimate at a scale compatible with the geometric tails of these altered approximants.
- **BC-12 and BC-22, π² and ζ(3).** The corrected π² row $F'$ removes two entire bands in the expanded order-two fibre, and the next band is known to survive. The common-clock residue rule now makes several native bands testable for ζ(3). For both, the fixed-head rank result leaves a full-value estimate on the appropriate quotient of the head space.
- **BC-16–BC-18, e, 1/e and e².** Radix-coprime Padé denominators now occur on explicit index progressions and give a digit-prefix comparison up to $\log_b(q_n n)-O(1)$. The missing step is a digit event of positive density within those actual prefixes.
- **BC-44, Cahen's constant.** Strong periodic approximants obey a union of divisibility conditions on the period length. The arithmetic task is to exploit those restrictions at growing periods to constrain digit statistics.
- **BC-50, the binary mixed Stoneham product.** The discrepancy bound improves to $4/11+285/10^{32}$. The zero-slack question is still the upper-density test for integer prefixes.

The reciprocal of BC-49 and Euler's constant are separate frontiers outside the 50-entry roster. The arguments above assign no new benchmark statuses.

## Exact replay

**Finite certificate.** Run `python -B scripts/phase40_cyclotomic_classical_sol.py`. The script is self-contained and uses integers and `Fraction` for its arithmetic. It audits the source AST for numeric literals, division, import paths and call targets, and checks only finite arithmetic. The analytic transfers and applicability of the external theorems are in the written proofs.

- It checks 300 cyclotomic cuts over two four-prime families, seven radix/prime alphabet thresholds and the explicit three-prime envelope. The thresholds for $(b,p)=(2,3),(2,5),(3,2),(3,7),(4,3),(7,2),(8,7)$ are respectively 13, 241, 10, 530713, 13, 52 and 57.
- It reproduces all three dyadic shell covers and the mixed-product lattice counts in §K3.
- It checks 320 opposite-run identities and greedy packing at three binary horizons (a radix-2 illustration of the general §L1 bound), four actual reciprocal truncation packets, 1,132 nonzero cube residue counts, and nine odd-phase residue comparisons.
- It checks order-two rank four, mixed-order rank ten and 570 BBP shell reductions. For all ten synchronized rows and the two derived rows $E',F'$, it compares eight period-24 blocks with a geometric tail bound against independent rational intervals. The references use the odd log and alternating arctangent series, Machin’s formula for $\pi$ and its square, the defining dilogarithm series, and the Euler transform of the alternating zeta series. Each pair of intervals overlaps and its union has width below $2^{-60}$. The identities give exact equality, and the enclosures certify the implemented normalization to this precision. It checks the five-argument Gaussian witness, 24 Gaussian band reductions, 27 harmonic and 13 Bessel shell cancellations, 54 odd-modulus Padé congruences, five dyadic Padé instances and eight Cahen denominator congruences.
