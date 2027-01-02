# First failing bases at shrinking tolerances

**Theorem (Paper proof).** Let μ be a Borel probability on the circle ℝ/ℤ. Write μ̂(*h*) for the integral of exp(−2πi*h x*) against μ. Suppose that for some finite prefactor and all sufficiently large *H*,

~~~math
\sup_{h\in\mathbb Z,\ |h|\ge H}|\widehat\mu(h)|
  \le C_\mu\exp(-1600\sqrt{\log H}).
~~~

Fix any countable collection of injective lists of integer bases ≥ 2 before sampling. At trial *j* ≥ 1 use the base *b* at position *j* and the *N* points { *b*ⁱ*x* } for 0 ≤ *i* < *N*, with terminating expansions at radix rationals. Discrepancy is the supremum of the absolute difference between empirical mass and length over half-open intervals in [0,1). Star discrepancy uses only intervals starting at zero, extreme discrepancy uses all of them.

For either test let *J*(*N*, ε) be the first trial with discrepancy **strictly greater** than ε, with value ∞ if none. Equality passes. For a sequence of tolerances define
~~~math
J_{\rm frozen}(N)=\inf_{m\ge N}J(m,\epsilon_N),
\qquad
J_{\rm moving}(N)=\inf_{m\ge N}J(m,\epsilon_m).
~~~

There is **one event of full μ-measure** on which the following holds for every prescribed list, both tests and every sequence of positive tolerances tending to zero with
~~~math
s_N=N\epsilon_N^2,\qquad s_N/\log N\longrightarrow\infty.
~~~
On this event
~~~math
\log J(N,\epsilon_N)\sim 2s_N,\qquad
\log J_{\rm frozen}(N)\sim 2s_N,
~~~
~~~math
\log J_{\rm moving}(N)\sim 2\inf_{m\ge N}s_m .
~~~

All logarithms are natural unless marked otherwise. At natural order *b*ⱼ = *j* + 1 the first failing index equals the last consecutive passing base endpoint, with endpoint 1 for failure at base 2. This identification also holds under either persistence convention. A real-line probability with the same bound at integer frequencies qualifies by reduction modulo one, which preserves each character and each sample point since every multiplier is integral.

For example, ε<sub>N</sub> = *N*<sup>−1/4</sup> gives growth 2√*N* for all six logarithms. More generally ε<sub>N</sub> = *N*<sup>−a</sup> with 0 < *a* < 1/2 gives 2*N*<sup>1−2a</sup>. The distinction between the two future tests matters even for nonincreasing tolerances, as the [last example](#simultaneous-schedules-and-persistence) shows.

The [fixed-tolerance theorem GF-740](../../phase103/Thresholds/README.md) allows an onset depending on ε. We prove a uniform comparison and give two applications. The first uses just two omitted sites per local test and works when *s*<sub>N</sub>/(log *N*)² tends to infinity. A moment estimate for small bases and an offset in the forcing test give the stated single-logarithm result. For Lebesgue measure and natural order the [earlier lower bound](../../phase93/Frontier/Shrinking.md) reaches *s*<sub>N</sub>/log log *N* → ∞ and the [matching law](../../phase93/Resonance/README.md) already covers *s*<sub>N</sub>/log *N* → ∞. The point here is the Fourier hypothesis and the prescribed lists. We claim no optimal cutoff, no adaptive choice of lists and no conclusion for any particular named number.

## Uniform comparison

Take an integer *m*, 0 < ε ≤ 1/1000 and *s* = *m*ε² ≥ 1. For any fixed half-open circular arc *J* of length *v* in [0,1], put
~~~math
0\le t\le8\epsilon,\qquad \alpha=e^t-1\le10\epsilon,\qquad
Z_v(t)=1+\alpha v .
~~~
Here exp(*t*) ≤ 1/(1−*t*). Choose any integer 1 ≤ *r* ≤ *m*−2. Retain times *i* = *r*+1,…,*m*−1 and index them by *j* = *i*−*r* from 1 to *n* = *m*−*r*−1. The ordinary choice *r* = 1 drops times 0 and 1.

* **One row.** Count hits *X* of *J* at the points { *b*<sup>a+di</sup> *x* }, with integer *a* ≥ 0, *d* ≥ 1, *d* log *b* ≥ *s*/5 and *b*ᵈ ≥ *m*²⁰.
* **Two rows.** Use ordinary powers (*a* = 0, *d* = 1) of two bases at least *H* = ⌈exp(*s*)⌉, with the **same** *x*. Set *K* = *m*(*m*¹⁴−1). Call the pair good if every nonzero array of integer coefficients of magnitude ≤ *K* at times 2,…,*m*−1 in the two rows, with highest occupied time *D*, satisfies
~~~math
\left|\sum_{i=2}^{m-1}(h_i b_1^i+k_i b_2^i)\right|
\ge H^{D-1}.
~~~
This definition includes arrays supported in a single row. Write *X*₁, *X*₂ for the retained hit counts.

Let *R*₁ and *R*₂ be the following ratios in their respective domains, with good pairs only for the second.
~~~math
R_1=\frac{\mathbb E_\mu e^{tX}}{Z_v(t)^n},
\qquad
R_2=\frac{\mathbb E_\mu e^{t(X_1+X_2)}}{Z_v(t)^{2n}} .
~~~
For either ratio the uniform comparison is
~~~math
|R_i-1|\le C'_\mu\big(m^{-8}+e^{-9\sqrt{sr}}\big).
~~~
All implied constants and the onset in *m* are independent of the other parameters, including the arc, starts, steps and offset. We can enlarge the prefactor once to cover every nonzero integer frequency, using |μ̂| ≤ 1 below the original onset. A bounded range of *m* can always be included by increasing the error constant since both ratios are between zero and exp(16ε*m*).

## Finite noise on the common sample

We give the construction behind the [earlier brackets](../../phase102/Lower/README.md) with the normalization needed here. Put δ = *m*⁻¹² and *M* = *m*¹⁴. Give each retained coordinate an independent additive shift, independent of *x*, with density ψ proportional to
~~~math
\left|M^{-1}\sum_{k=0}^{M-1} e^{2\pi iku}\right|^{2m}.
~~~
This polynomial has degree *K* and after normalization all Fourier coefficients have modulus at most one. For circle distance |*u*| ≤ 1/(6*M*) the average inside has real part at least 1/2, so the integral before normalization is at least 2⁻²ᵐ/(3*M*). For |*u*| > δ the geometric sum and |sin π*u*| ≥ 2|*u*| bound its modulus by 1/(2*M*δ). Hence the probability of **any** excessive shift in at most two rows is at most
~~~math
6mM\,m^{-4m}.
~~~

Write *B*ᵢ for each actual integer multiplier, enumerating both rows together, and *y*ᵢ = *B*ᵢ*x* + *u*ᵢ modulo one. For any bounded measurable function *F* of the shifted vector, expand the finite polynomial density ∏ᵢ ψ(*y*ᵢ−*B*ᵢ*x*) and integrate. With the same negative sign in every Fourier transform, this gives exactly
~~~math
\mathbb E F(y)=
\sum_{|h_i|\le K}\widehat\mu\left(\sum_i h_i B_i\right)
 \widehat F(-\mathbf h)\prod_i\widehat\psi(h_i).
~~~
Boundedness on probability spaces justifies the integrals in either order. The zero vector contributes the integral of *F* against independent uniform length in its coordinates. This reference integral will be called its mean. The other terms use one combined frequency, even for two rows.

Partition the retained indices *j* into blocks [*L*,2*L*) intersected with [1,*n*], for powers of two *L* ≤ *n*. For each block of size *h* ≤ *L* construct nonnegative upper and lower functions of its shifted coordinates. When all shifts are within δ they bound the original exponential weight of that block. For a block function its filtered absolute sum means the sum of |F̂(−**h**)| ∏ᵢ |ψ̂(*h*ᵢ)| over the finite box in the display. Means and filtered absolute sums multiply over disjoint sets of variables. We use these identities only for the reference integral and Fourier coefficients.

## Early blocks

For *L* ≤ (log *m*)⁸ enlarge the arc by 2δ at each end for the upper function, erode by 2δ for the lower one, and take the product of the factors 1 + α 1<sub>arc</sub> on the resulting shifted sites. Use closed enlargement and open erosion, clipping to the whole or empty circle. Equivalently enlarge a lift of the arc and project, or shorten it at both ends before projection. Empty and full arcs may always be treated exactly. This convention handles wrapping and both endpoints, since even a displacement δ leaves a strict margin of δ.

The one-site means are at least one and differ from *Z*ᵥ(*t*) by at most 4αδ. A nonconstant arc coefficient is bounded by 1/(π|*k*|) by integration. After insertion of the noise the one-site absolute sum is at most
~~~math
1+\alpha\left(1+\frac2\pi\sum_{k=1}^K\frac1k\right)
 \le \exp(20\alpha\log m)
~~~
since *K* ≤ *m*¹⁵. Thus the prefix through an early block costs at most 40α*L* log *m* in the logarithm per row. The indicator comparison is pointwise before filtering. No truncated series of an indicator is used as a pointwise bound.

## Late blocks

For *L* > (log *m*)⁸ use the positive expansion over subsets *U* of the block,
~~~math
\prod_i(1+\alpha 1_J(x_i))
 =\sum_U \alpha^{|U|}\prod_{i\in U}1_J(x_i),
~~~
where *x*ᵢ denotes the unshifted coordinate. Bracket each all-hit event on its selected sites alone. The empty subset contributes one throughout.

### Refinement and stopping

Use mesh *w* = 2⁻ˡ at levels ℓ = 5,…,ℓ<sub>f</sub> = ⌈10 log₂ *m*⌉. Before sampling choose a common translation of all these grids so that every center has distance greater than δ from each endpoint of *J*. The excluded proportion is at most 4δ times the sum of the grid sizes, hence *O*(*m*⁻²). This choice is fixed for the entire test of this arc.

At a center *c* use the hat max(1−dist(*y*,*c*)/*w*,0). The hats partition unity by linear interpolation and have integral *w*. A parent equals the central child plus half each adjacent child at the next level, by checking values on the finer grid. Child supports lie in the parent support.

Each hat has absolute Fourier sum one. Indeed at center zero it is the convolution of the indicator of an interval of length *w* with its reflection divided by *w*, so its coefficients are nonnegative and summable by the arc bound. Their sum is the value at zero. To see this directly, convolve with the squared modulus of a length-*Q* geometric sum divided by *Q*. This kernel has coefficients (1−|*k*|/*Q*)₊, integral one and vanishing mass outside any fixed neighborhood of zero as *Q* grows, by the geometric-sum bound. Thus the convolution at zero tends to the hat value by continuity and to the coefficient sum by absolute convergence. Translation changes only phases.

Start with every product of level-five hats on the selected coordinates. At each node enlarge each closed support by δ and test whether the resulting box allows all selected sites to hit *J*.

* If impossible, stop with both labels zero. If certain, stop with both one.
* Otherwise a coordinate is active if its enlarged support meets an endpoint. Inactive membership stays fixed by nesting. All active coordinates have the current level. At the last level stop with upper label one and lower zero.
* At an earlier level flag and stop with labels one and zero if the number active exceeds 32(α*Lw* + log *m*). Otherwise refine all active hats, carrying every scalar from the refinement identity.

Sum the weighted products with each label separately, counting repeated products with their multiplicities. Before labeling they sum to one, even with early stops. Thus each subset bracket lies in [0,1]. If all shifts have size at most δ, any leaf contributing at the shifted point admits the original vector in its enlarged box. Its labels bracket the true event. After summation with the subset weights, both block functions are between 1 and exp(*th*).

### Means and flags

At a fixed preterminal level, a flagged path can be counted using independent center paths on the selected sites. Start uniformly at level five and go to the central child with probability 1/2 or either neighbor with probability 1/4 each. These are exactly the ratios of weighted child integrals to the parent integral. Each new center is uniform, since an old grid point receives the central transition and a midpoint receives two neighbor transitions. Preselect all paths independently and reveal only the steps requested by the refinement. The probability of a revealed history is the integral of its weighted product. Complete inactive paths to the level being counted. Their membership stays fixed, and existence of an all-hit witness persists on those coordinates. Thus the flagged histories form a subevent of an unrestricted experiment at a deterministic level.

On these histories each selected center lies in the closed enlargement of *J* by *w* + δ. Its grid probability *p*₊ is at most min(1,*v* + 3*w*). Indeed the two extra slivers of thickness δ beyond distance *w* have no centers since translation by *w* preserves the grid and endpoints avoid centers by more than δ. Counting on the remaining arc costs at most one mesh beyond its length. This argument on a lift also covers overlap of the slivers and saturation of the circle. Likewise at most two centers are within *w* + δ of either given endpoint, one on each side. Indeed the second center on either side is more than one mesh plus δ away by endpoint avoidance. Active centers therefore have probability at most 4*w*.

Sum the unrestricted enlarged-hit masses with the subset weights. Their sum is (1 + α*p*₊)ʰ. Under normalization by this mass the choices at different sites are independent, each with unselected weight one and selected enlarged-center weight α*p*₊ before normalization. The probability of being selected and active is at most 4α*w*/(1 + α*p*₊). This independence is used before requiring a flag. Relative to *Z*ᵥ(*t*)ʰ the mass inflation is at most exp(3α*Lw*). Exponential Markov at parameter one for the selected-active count bounds the relative flag mass at this level by
~~~math
m^{-32}\exp\big((3+4(e-1)-32)\alpha Lw\big)\le m^{-32}.
~~~

At an unflagged final box every uncertain enlarged support has diameter at most twice the final mesh plus 2δ, hence at most 4*m*⁻¹⁰. Other memberships are constant. Thus an upper label one requires hits at the shifted point on the arc enlarged by 4*m*⁻¹⁰, and hits on the corresponding erosion force a lower label one. Early certain and impossible leaves satisfy these implications too. The upper label always dominates the lower. Integrate using the partition of unity, adding or subtracting the integrated flag mass for the omitted leaves. Summing over subsets, the comparison products have means (1 + α*v*′)ʰ with |*v*′−*v*| ≤ 8*m*⁻¹⁰. Since the logarithmic derivative in length is at most α, each block mean is
~~~math
Z_v(t)^h\left(1+O(\alpha h m^{-10}+m^{-32}\log m)\right).
~~~
There is no division by *v* or ε. In particular the flag estimate remains valid for arbitrarily short arcs.

### Absolute sums

Initially the scalar mass over all products including subset weights is (1 + 32α)ʰ. Each refined coordinate doubles the scalar sum. At each level the flag rule bounds the number actually refined on every continuing branch, and stopped branches keep their weights. The triangle inequality and the hat bound therefore give the following upper bound on the log filtered absolute sum per block.
~~~math
32\alpha L+
32\log 2\sum_{\ell=5}^{\ell_f-1}
 (\alpha L2^{-\ell}+\log m)
\le 34\alpha L+320(\log m)^2 .
~~~
Here the meshes from level five onward sum to 1/16 and ℓ<sub>f</sub>−5 ≤ 10 log₂ *m*. The estimate sums the initial subset weights once, then bounds their multiplication at each step.

## Last occupied block

Take the product of all upper brackets, or all lower brackets. In either case the product of means divided by the reference power of *Z*ᵥ(*t*) is
~~~math
1+O\big(\alpha m\delta+\alpha m^{-9}+m^{-32}(\log m)^2\big)
=1+O(m^{-9}).
~~~
Indeed there are at most 2 log *m* blocks per row for large *m*, and one can sum the absolute changes of log means. Every block mean is at least one.

Group nonzero arrays in the finite identity by the last block *L* with an occupied frequency in either row. Every later block in both rows contributes **exactly its mean**, which cancels upon division by the whole product of means. Earlier and current denominators may be dropped since they are at least one. Bound the remaining sum by the product of the filtered absolute sums through *L*, times the largest applicable Fourier bound for μ.

Put *R* = √(*sL*) = ε√(*mL*). For early *L* the log cost per row is at most 40α*L* log *m*. For late *L* it is at most
~~~math
68\alpha L+640(\log m)^3+40\alpha(\log m)^9,
~~~
using ∑ *L*′ < 2*L* over dyadic starts through *L*. These estimates include the last partial block. In both ranges a common bound is
~~~math
68\alpha L+\eta_m R,\qquad
\eta_m=400\frac{(\log m)^5}{\sqrt m}+\frac{640}{\log m}.
~~~
For early starts use √*L* ≤ (log *m*)⁴, including *L* = 1. For late starts use √*L* > (log *m*)⁴ in the early contribution and *R* ≥ √*L* in the cubic term. Thus ηₘ tends to zero uniformly even at *s* = 1.

If the highest occupied time is *D*, then *D*−1 ≥ *r* + *L*−1. In one row the lower powers total at most *K*/(*b*ᵈ−1) times the leading power, hence less than half by the bandwidth assumption. The absolute frequency is at least
~~~math
b^{a+dD}/2\ge (b^d)^{D-1}\ge \exp(s(D-1)/5).
~~~
For a good pair insert zeros at times 2,…,*r* in both rows, leaving the actual powers unchanged. Goodness gives at least exp(*s*(*D*−1)). In particular no occupied array contributes a zero frequency.

Write *W* = √(*s*(*r* + *L*−1)), so *W* ≥ *R* and *W* ≥ √(*sr*). The available exponents are 1600*W*/√5 and 1600*W*. Since ε*L* ≤ *R*, the main charges per layer are at most 680*R* or 1360*R*. The margins satisfy
~~~math
1600/\sqrt5-680>35,\qquad 1600-1360=240 .
~~~
Once ηₘ ≤ 10, even paying it twice in a pair leaves at least 20*W* in both cases. A layer therefore costs at most
~~~math
C_\mu e^{-10\sqrt{sr}}e^{-10\sqrt{sL}} .
~~~
The dyadic sum is bounded by a constant times exp(−10√(*sr*)), since 2<sup>k/2</sup> ≥ 1 + *k*(√2−1) and *s* ≥ 1. For *r* = 1 this already gives the two-site estimate. Keeping the extra factor from the actual time is useful when *r* grows.

Finally all bracket products and true weights are bounded by exp(16ε*m*). Charge the joint leakage once in the sandwich, at most 6*mM* *m*⁻⁴ᵐ exp(16ε*m*), negligible even before division by the reference power, which is at least one. This proves the [uniform comparison](#uniform-comparison) on the original law.

## Entropy and the supporting tilt

For Bernoulli parameters define
~~~math
D(q\Vert v)=q\log(q/v)+(1-q)\log((1-q)/(1-v)),
\qquad I(\epsilon)=\inf_{0<v<1-\epsilon}D(v+\epsilon\Vert v).
~~~
Twice integrating the second derivative in the first parameter from its minimum gives
~~~math
D(v+\epsilon\Vert v)=
\int_0^\epsilon\frac{\epsilon-u}{(v+u)(1-v-u)}\,du.
~~~
The reciprocal factor is a sum of two strictly convex reciprocals. The derivative of the left side in *v* is
~~~math
\log\frac{(v+\epsilon)(1-v)}{v(1-v-\epsilon)}
-\frac{\epsilon}{v(1-v)} .
~~~
Its endpoint limits are −∞ and +∞, giving a unique interior minimizer *p*. The reciprocal factor is at least four, and at *v* = 1/2 at most 4/(1−4ε²), so
~~~math
2\epsilon^2\le I(\epsilon)\le\frac{2\epsilon^2}{1-4\epsilon^2}.
~~~
In fact 1/4 ≤ *p* ≤ 3/4 since outside that range the product in the denominator is at most (17/64)(47/64) throughout the integral for ε ≤ 1/1000, contradicting the upper bound. For *q* = *p* + ε, stationarity gives
~~~math
\tau=\log\frac{q(1-p)}{p(1-q)}=\frac{\epsilon}{p(1-p)},
\qquad 4\epsilon\le\tau\le16\epsilon/3 .
~~~
At *v* = *p* the convex function τ(*v* + ε) − log *Z*ᵥ(τ) equals *I*(ε) by substitution, and its derivative vanishes since (exp τ−1)/*Z*ₚ(τ) = ε/(*p*(1−*p*)). Thus for all lengths, including 0 and 1,
~~~math
\log Z_v(\tau)-\tau(v+\epsilon)\le -I(\epsilon).
~~~

## Lower bound with two omitted sites

Write *S* = *N*ε² and fix 0 < ρ < 1. Throughout the applications 0 < ε ≤ 1/1000, with a further restriction depending on ρ for the upper bound. We bound the probability of any extreme failure in the first ⌊exp((2−ρ)*S*)⌋ trials. A strict failure supplies a witnessing interval. For a deficit take its circular complement, which is again half-open and has exactly the opposite signed excess even at endpoints. All discrepancy events are Borel since approximating both endpoints from below by rationals, keeping zero fixed, eventually preserves membership of each finite sample and approximates length.

Partition the **full** set of times into progression blocks as specified below. An excess greater than ε on a given arc forces such an excess in some block by the weighted average with weights *m*/*N*. Only now round the lifted start down and end up on the mesh 1/*m* of that block. The original length is less than 1−ε and *m*ε > 2 in our range, so the resulting arc has length *v* < 1. There are at most *m*² choices. Two roundings lose at most two units of count, then dropping the first two sites loses at most two more. The retained count *X* must be at least ⌈*m*(*v* + ε)−4⌉. Infeasible thresholds cost zero. On any qualifying block the one-row comparison at τ with *r* = 1 gives
~~~math
\Pr_\mu(X\ge m(v+\epsilon)-4)
\le C_\mu e^{4\tau-\tau m(v+\epsilon)}Z_v(\tau)^{m-2}
\le C'_\mu e^{-m I(\epsilon)} .
~~~
We used only a bounded upper ratio, *Z*ᵥ(τ) ≥ 1 and a uniform bound on τ.

### The two-logarithm split

Assume *S* ≥ 20000(log *N*)². If *z* = log *b* exceeds *S*, take the whole horizon with step one. Otherwise put
~~~math
u=z+6\log N,\qquad d=\left\lceil\frac{40\log N}{z}\right\rceil,
\qquad m_0=\left\lceil\frac{2u}{\epsilon^2}\right\rceil .
~~~
Partition by residues modulo *d*. A progression of length ≤ *m*₀ stays intact. In a longer one, use consecutive groups of *m*₀ sites, appending any remainder to the last full group. Each block starts at its actual exponent *a*, so the original multiplier *b*ᵃ is retained.

If *d* > 1 then *z* < 40 log *N*, *u* < 46 log *N*, and *d* ≤ 61 log *N* for large *N* since log 2 > 2/3. Thus
~~~math
\frac{dm_0}{N}\le\frac{2du}{S}+\frac dN
\le \frac{2\cdot61\cdot46}{20000}+\frac{61\log N}{N}<\frac12
~~~
eventually. Every progression has length at least ⌊*N*/*d*⌋ ≥ 2*m*₀, so all split. For *d* = 1 an intact progression is precisely the whole horizon.

Each split length satisfies *m*₀ ≤ *m* < 2*m*₀, hence
~~~math
2u\le m\epsilon^2\le4u+2\epsilon^2\le5dz .
~~~
For the last inequality use *dz* ≥ max(*z*,40 log *N*), so 5*dz*−4*z* ≥ 40 log *N*. For *d*=1 this is just *z* ≥ 40 log *N*. For *d*>1 use *dz* ≥ 40 log *N* and *z* < 40 log *N*. For an intact progression *N* ≤ *m*₀ gives the same upper bound. The effective base is at least *N*⁴⁰ in these cases. For *z* > *S*, the full row already has *z* > *N*ε² and *b* ≥ *N*²⁰ eventually. Thus the local scale is at least min(*S*,12 log *N*) and all comparison hypotheses hold uniformly.

A split block costs at most a constant times exp(−4*u*) per rounded arc. Summing over all such bases, at most *N* blocks per base and at most *N*² arcs per block costs at most
~~~math
C_\mu N^3N^{-24}\sum_{b\ge2} b^{-4}.
~~~
For intact and other whole rows use the trial count and *I*(ε) ≥ 2ε². The total lower-side exception probability is therefore
~~~math
O_\mu\big(N^{-21}+N^2e^{-\rho S}\big).
~~~

## Lower bound at the single logarithm

If *S* ≥ *A* log *N* with *A* ≥ 40, the preceding argument still covers bases *b* > *N*⁴⁰. Indeed in this range *d* = 1 whenever *z* ≤ *S*, and for *z* > *S* the whole row qualifies directly. We replace the progression argument for all smaller bases by an even moment bound.

### A polynomial majorant and a uniform moment

For an arc *J* on the 1/*N* grid, enlarge by *N*⁻² at each end, clipping at the full circle, and call the closed result *J*⁺. Put *Q* = *N*⁵ and let *F* be the squared modulus of the length-*Q* geometric sum divided by *Q*. Its integral is one by orthogonality. Integrating the bound 1/(4*Qu*²) for 0 < |*u*| ≤ 1/2 outside radius *N*⁻² gives mass at most 1/(2*N*³). Hence
~~~math
P=1_{J^+}*F+1/(2N^3)\ge 1_J,
\qquad 0\le \int P-|J|\le 3N^{-2}.
~~~
The inequality includes endpoints since the whole radius around each hit lies in the enlargement. Subtract the uniform mean of *P* to form *f*. The added constant cancels on centering. Its supremum norm is at most one since the convolution takes values in [0,1]. Its total variation on the circle is at most two, by averaging the sums of differences along any partition over translates of the indicator. Its degree is less than *Q* and its absolute Fourier sum at most 2*Q*.

For uniform length put *T*(*x*) = { *bx* } and define the averaging operator
~~~math
\mathcal L g(x)=\frac1b\sum_{d=0}^{b-1}g((x+d)/b).
~~~
Splitting the integral into the *b* equal subintervals gives ∫ *g* · (*w* ∘ *T*) = ∫ (ℒ*g*) *w*. Thus length is invariant. The iterated average ℒʲ*f* samples once in each of *b*ʲ equal cells. Its distance from the zero integral is bounded by the sum of the cell oscillations divided by *b*ʲ, at most 2*b*⁻ʲ. Consequently
~~~math
h=\sum_{j\ge1}\mathcal L^j f,\qquad D=f+h-h\circ T
~~~
satisfy ‖*h*‖∞ ≤ 2, ‖*D*‖∞ ≤ 5 and ℒ*D* = 0 by uniform convergence and ℒ(*h* ∘ *T*) = *h*. The sum of *f* over any consecutive sites differs from the sum of *D* by at most four by telescoping.

For any real *t*, convexity on [−5,5] bounds exp(*tD*) by the chord between the endpoints. Averaging over preimages gives ℒ(exp(*tD*)) ≤ cosh(5*t*) ≤ exp(25*t*²/2) by the series. In the integral of the exponential of a sum starting at zero, all terms after the first form a function of *T*(*x*). Apply the integral identity to remove the first term and iterate. Invariance allows any starting time. For a sum *V* of at most *N* consecutive *D* terms this yields
~~~math
\int e^{tV}\le e^{25Nt^2/2},\qquad
\Pr_{\rm length}(|V|\ge u)\le 2e^{-u^2/(50N)}
\quad (u>0),
~~~
using *t* = ±*u*/(25*N*). Integrating the tail against 2*k* *u*²ᵏ⁻¹ gives ∫ |*V*|²ᵏ ≤ 2*k*!(50*N*)ᵏ by integration by parts. For the corresponding sum *Y* of *f*, convexity gives for every integer *k* ≥ 1
~~~math
\int |Y|^{2k}
\le 2^{2k-1}\big(2k!(50N)^k+4^{2k}\big)
\le (400kN)^k .
~~~

### Transfer after an initial offset

Take *k* = ⌈log *N*⌉ and *l* = ⌈(log *N*)⁵⌉. Sum *f* over times *l*,…, *N*−1 to form *Y*. Each character at time *i* has frequency an integer times *b*ⁱ. Thus every frequency of *Y*²ᵏ is divisible by *b*ˡ, even after cancellations. Its constant coefficient is exactly the uniform moment just bounded. The sum of absolute coefficients of *Y* is at most 2*NQ*. Multiplication convolves coefficient sequences, so the corresponding sum for the power is at most (2*NQ*)²ᵏ. Applying the Fourier hypothesis to all nonzero terms gives the following bound for the difference of the μ and length moments.
~~~math
C_\mu(2NQ)^{2k}\exp(-1600\sqrt{l\log 2}) .
~~~
It is smaller than every inverse power of *N* eventually, since the positive log cost is of order (log *N*)² and the saving has order (log *N*)<sup>5/2</sup>. This step makes no distributional assumption on the orbit under μ.

Round an original excess outwards at mesh 1/*N* as before. For its rounded arc the retained centered sum exceeds
~~~math
N\epsilon-2-l-3/N\ge N\epsilon/2
~~~
eventually, uniformly since *N*ε ≥ √(*N* log *N*). The losses pay for rounding, every omitted hit, and the excess mean of *P*. The transfer error divided by (*N*ε/2)²ᵏ still decays faster than any inverse power. Thus Markov bounds the probability per arc by
~~~math
(1600k/S)^k+O_\mu(N^{-60}).
~~~
For *A* ≥ 3200 exp(50) the first term is at most *N*⁻⁵⁰, using log *N* ≤ *k* ≤ 2 log *N*. This large constant is a scale cutoff only. Over at most *N*⁴⁰ bases and *N*² arcs the added cost is *O*<sub>μ</sub>(*N*⁻⁸). Together with the step-one estimates the lower-side exception probability is
~~~math
O_\mu\big(N^{-8}+N^{-21}+N^2e^{-\rho S}\big).
~~~

## Upper bound by a weighted count

Take the first ⌈exp((2+ρ)*S*)⌉ trials. We will force a strict star failure there. Use *r* = 1 for the two-logarithm proof or *r* = ⌈log *N*⌉ for the single-logarithm proof. Keep the full bandwidth *K* = *N*(*N*¹⁴−1) and the full scale *S*, even though only *n* = *N*−*r*−1 sites are tested. In this section *S* ≥ 40 log *N*. Retain bases at least *H* = ⌈exp(*S*)⌉. Injectivity discards at most *H*−2 trials, so the remaining count *M* is asymptotic to exp((2+ρ)*S*) uniformly in the list. We have *H* ≥ *N*⁴⁰ ≥ 4*K*+2 eventually.

### Exceptional pairs

Here is the [ordered partner bound](../../phase102/Upper/README.md) at this cutoff. For a single occupied row the leading power dominates as above, since *K*/(*H*−1) < 1/2. In an exceptional pair with both rows occupied write *b* ≥ *c* for the bases and *i*, *j* for their respective last occupied times. Then *D* = max(*i*,*j*) and
~~~math
H^{D-1}\le c^{D-1}\le (b^i+c^j)/c .
~~~
The sum of the two leading terms therefore has modulus at most θ(*b*ⁱ + *c*ʲ), where θ = 2*K*/(*c*−1) < 1/2, since each lower tail costs at most *K*/(*c*−1) times its top power. The leaders must have opposite signs. With magnitudes *X* = *u b*ⁱ and *Y* = *v c*ʲ, where 1 ≤ *u*,*v* ≤ *K*, we have
~~~math
|X-Y|\le\theta(X+Y)\le\theta(2\min(X,Y)+|X-Y|).
~~~
Thus |*X*/*Y*−1| ≤ 4θ. Taking a positive *j*th root moves the ratio toward one, giving
~~~math
\left|(ub^i/v)^{1/j}-c\right|\le 4\theta c\le16K .
~~~
For each fixed *b*, *i*, *j*, *u*, *v* there are at most 1 + 32*K* integer partners. Reversing the order gives at most 2(1+32*K*)*K*²*N*²*M* exceptional ordered pairs, including diagonals (use opposite unit coefficients at time two). The predicate uses every time from 2 through *N*−1. Padding the omitted sites with zeros as in the [last block estimate](#last-occupied-block) thus works with this same count for both offsets.

### Tilt, band and cap

Take *p*, τ from the entropy calculation and define
~~~math
\epsilon_\rho=\min(10^{-3},\sqrt\rho/8),\quad
\beta=\rho/32,\quad t=\tau+\beta\epsilon,\quad
a=\beta\epsilon/32 .
~~~
Assume 0 < ε ≤ ε<sub>ρ</sub>. All three tilts *t*, *t* ± *a* lie in [0,8ε] by the bounds on τ. Write *g*(*u*) = log *Z*ₚ(*u*) and
~~~math
q_u=g'(u)=p e^u/Z_p(u),\qquad
g''(u)=q_u(1-q_u).
~~~
For 0 ≤ *u* ≤ 8ε we have 1/4 ≤ *q*ᵤ ≤ (3/4)/(1−8ε) < 4/5, so 1/8 ≤ *g*″ ≤ 1/4. Since *q*<sub>τ</sub> = *p* + ε, this gives
~~~math
q_t-a\ge p+\epsilon+3\beta\epsilon/32
>p+\epsilon+\beta\epsilon/16 .
~~~

For each retained base let *X* count hits on [0,*p*) at times *r*+1,…,*N*−1. Use the score
~~~math
Y_b=\exp(tX-ng(t))\,1_{\{|X/n-q_t|\le a\}} .
~~~
Where the score is positive, *X* ≥ *n*(*q*ₜ−*a*) > *N*(*p*+ε) eventually. Indeed *n*βε/16 exceeds *r*+1 uniformly for fixed ρ because *N*ε ≥ √(40*N* log *N*) and *r*+1 ≤ log *N*+2. Thus the retained count alone meets ⌊*N*(*p*+ε)⌋+1, the exact strict threshold for the original sample. No hit is credited to a discarded site.

Put
~~~math
E_r=N^{-8}+e^{-9\sqrt{Sr}},\qquad
c_\rho=\frac7{16}\left(\frac{\rho}{1024}\right)^2 .
~~~
The unrestricted score has expectation 1 + *O*<sub>μ</sub>(*E*<sub>r</sub>) by the comparison with *m* = *N*. On the upper omitted tail multiply by exp(*a*(*X*−*n*(*q*ₜ+*a*))) ≥ 1 and use the comparison at *t*+*a*. On the lower tail use exp(−*a*(*X*−*n*(*q*ₜ−*a*))) and *t*−*a*. In each case the exponent per site is bounded by
~~~math
g(t\pm a)-g(t)\mp a q_t-a^2\le -7a^2/8
~~~
by the upper bound on *g*″. Since *n* ≥ *N*/2 eventually, the omitted weighted expectation is *O*<sub>μ</sub>(exp(−*c*<sub>ρ</sub>*S*)). Consequently
~~~math
\mathbb E_\mu Y_b=1+O_\mu(E_r+e^{-c_\rho S}).
~~~

On the band the log score per retained site is at most *t*(*q*ₜ + *a*)−*g*(*t*). The function *u q*ᵤ−*g*(*u*) equals *I*(ε) at τ and has derivative *u g*″(*u*) ≤ 2ε in the tilt range. Also *ta* ≤ βε²/4. Hence
~~~math
t(q_t+a)-g(t)
\le I(\epsilon)+(2\beta+\beta/4)\epsilon^2
\le (2+\rho/2)\epsilon^2 .
~~~
Indeed 4ε² ≤ ρ/16 gives 2/(1−4ε²) ≤ 2+2ρ/15, and 2/15+9/128 < 1/2. Thus the single-score cap is exp((2+ρ/2)*S*), leaving a gap proportional to *S* in the exponent.

### No-success probability

For a good pair drop both band restrictions. The common-sample comparison gives an upper bound 1 + *O*<sub>μ</sub>(*E*<sub>r</sub>) for the product expectation. For each exceptional pair use just one cap times the other first moment. Writing *Z* for the sum of the *M* scores and *B* = *E*<sub>r</sub> + exp(−*c*<sub>ρ</sub>*S*), we obtain
~~~math
\mathbb E_\mu Z=M(1+O_\mu(B)),
~~~
~~~math
\mathbb E_\mu Z^2
\le M^2(1+O_\mu(E_r))
 +O_\mu(MN^{47}e^{(2+\rho/2)S}),
~~~
since *N*²*K*³ ≤ *N*⁴⁷. The square of the actual mean is at least *M*²(1−*C*<sub>μ</sub>*B*) and eventually at least *M*²/2. Subtracting that square before division and using the variance bound for the event *Z* = 0 gives
~~~math
\Pr_\mu(Z=0)\ll_{\rho,\mu}
N^{-8}+e^{-9\sqrt{Sr}}+e^{-c_\rho S}+N^{47}e^{-\rho S/2}.
~~~
If the entire trial prefix passes star discrepancy then *Z* = 0. For the baseline *r* = 1 the second term is exp(−9√*S*). In the stronger proof the same calculation gives exp(−9√(*Sr*)) with *r* ≥ log *N*, using the original horizon in the separation and the reduced *n* in the score.

## Simultaneous schedules and persistence

Fix a rational 0 < ρ < 1 and one list. At each *N* test all ε = √(*j*/*N*) with integer *j* from the indicated lower cutoff through ε<sub>ρ</sub>²*N*. Either of the following proofs uses at most *N* tolerances per horizon.

* **Two logarithms.** Use *j* ≥ 20000(log *N*)², the progression split and *r* = 1. Even after multiplication by *N*, the lower and upper errors are summable. Indeed exp(−9√*j*) ≤ *N*⁻⁹ and the terms exponential in −*j* absorb every fixed power of *N* for fixed ρ.
* **One logarithm.** Use *j* ≥ *A*<sub>ρ</sub> log *N* with
~~~math
A_\rho=\max\big(40,3200e^{50},110/\rho,5/c_\rho\big).
~~~
Use the small-base moment bound and *r* = ⌈log *N*⌉ for forcing. The term exp(−9√(*jr*)) is at most *N*⁻⁹. Before charging the grid, exp(−*c*<sub>ρ</sub>*j*) ≤ *N*⁻⁵, *N*⁴⁷ exp(−ρ*j*/2) ≤ *N*⁻⁸ and *N*² exp(−ρ*j*) ≤ *N*⁻¹⁰⁸. All errors remain summable after the factor *N*.

The measure of a union of exceptions from any horizon onward is bounded by the corresponding series tail, which tends to zero. Intersect the resulting events over both proofs, all rational slacks and the prescribed countable collection. This constructs one Borel event of full measure **before** choosing a schedule. On it, eventually for each fixed list and slack, at every grid point the extreme index exceeds ⌊exp((2−ρ)*j*)⌋ and the star index is at most ⌈exp((2+ρ)*j*)⌉. Extreme is the smaller index, so both bounds apply to either test.

Increasing tolerance can only remove failing trials, so the first failure index is nondecreasing. For any tolerance whose scale *S* has both adjacent integers on the grid we obtain
~~~math
(2-\rho)\lfloor S\rfloor\le\log J(N,\epsilon)
\le (2+\rho)\lceil S\rceil+\log 2 .
~~~
The lower bound uses the strict inequality for the integer index above the floor. Infinite values are allowed with log ∞ = ∞, and the upper bound ensures eventual finiteness here. For each admissible schedule, the adjacent integers are eventually available since ε<sub>N</sub> tends to zero and *s*<sub>N</sub> divided by the relevant logarithmic power tends to infinity. Applying the display and letting ρ decrease to zero proves the instantaneous law. The two-logarithm argument needs neither the high moments nor a growing offset.

For **frozen persistence**, keep ε<sub>N</sub> at every later horizon *m* ≥ *N*. Both *m*/log *m* and *m*/(log *m*)² increase eventually. Thus *m*ε<sub>N</sub>² divided by the corresponding logarithmic power is uniformly at least the starting quotient, while the tolerance itself stays below ε<sub>ρ</sub>/2 eventually. This leaves room for both adjacent integers for every such *m*. The grid bounds already hold at all these horizons. Their lower envelope is at least (2−ρ)⌊*s*<sub>N</sub>⌋ since *m*ε<sub>N</sub>² ≥ *s*<sub>N</sub>. The instantaneous upper bound at *N* also bounds the frozen infimum.

For **moving persistence**, apply the instantaneous inequalities with εₘ for all *m* ≥ *N*. Taking infima gives, with *w*<sub>N</sub> = inf<sub>*m* ≥ *N*</sub> *s*ₘ,
~~~math
(2-\rho)(w_N-1)\le\log J_{\rm moving}(N)
\le (2+\rho)(w_N+1)+\log 2 .
~~~
The log commutes with these infima since the indices are positive integers or ∞. Both *w*<sub>N</sub> and *s*<sub>N</sub> diverge. Division and then ρ ↓ 0 prove the two persistence assertions.

We may use *s*<sub>N</sub> in the moving equivalent whenever *w*<sub>N</sub> ∼ *s*<sub>N</sub>, in particular for eventually nondecreasing scales. To see why decreasing tolerance alone is insufficient, set *n*₁ = 4, *n*ⱼ₊₁ = *n*ⱼ² and ε<sub>N</sub> = *n*ⱼ<sup>−1/4</sup> for *n*ⱼ ≤ *N* < *n*ⱼ₊₁, with any nonincreasing positive extension to earlier indices. Even the two-logarithm condition holds since *s*<sub>N</sub> ≥ √*n*ⱼ and log *N* ≤ 2 log *n*ⱼ. At *N* = *n*ⱼ²−1 the scale is (*n*ⱼ²−1)/√*n*ⱼ, but the next scale is *n*ⱼ. Thus the ratio of the future infimum to the present scale tends to zero along these endpoints.

## Evidence and scope

The uniform moment comparison, the two probability estimates and the simultaneous limits above are **Paper proof**. The [kernel-verified partner count](../../../NormalityChecker/Phase102Partners.lean) proves the finite exceptional-pair bound independently in `card_exceptionalPairs_le`, with `single_row_separation` for the one-row case. The [earlier conditional transfer](../../../NormalityChecker/Phase102Transfer.lean) has its own summability hypotheses. Neither gives a formal proof of this moving-tolerance theorem. No finite experiment or cross-model review is used as proof of an asymptotic claim. Cross-model review is not independent human peer review.
