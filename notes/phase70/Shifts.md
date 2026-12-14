# What rational addition changes

**CC-61 · Paper proof with external input.** Fix any of the [five sums](Laws.md) *X* at any stretch *k* ≥ 1. Use its binary limiting measure μ = μ<sub>1/k</sub>. Put *q* = 3ʲ with *j* ≥ 1, *m* = *q*/3 and 3 ∤ *a*. Let ν<sub>q</sub> be uniform on the reduced residues divided by *q*. Write *D* for extreme interval discrepancy, taking the digit limit separately for each fixed number.

The binary orbit of *X* + *a*/*q* has limiting law μ ∗ ν<sub>q</sub>. Every word has positive frequency, its entropy rate and both binary finite-state dimensions equal those of *X*, and

$$
 0<D(\mu*\nu_q)=\frac{D((\times m)_*\mu*\nu_3)}{m}\le\frac2q.
$$

Thus discrepancy can be as small as desired at a fixed positive entropy rate strictly below one. The frequency of a particular digit need not be preserved. At *q* = 3 and *k* = 1, [all five zero frequencies fall below one half](Laws.md).

## The actual point and the lift

Doubling cycles through all units modulo *q*. Indeed 2 has order two modulo three, and cubing raises the 3-adic valuation of 4<sup>3ʳ</sup>−1 by one at each step by the binomial formula. For a fixed period *L*, take simultaneous subsequential limits on each residue of the orbit time modulo *L*. They are invariant under doubling to power *L* and average to μ. Total ergodicity of μ forces every one to equal μ, by extremality. Thus the true time averages give the product joining with the cycle and the sum has the asserted convolution law. No assertion about almost all starting points is needed.

The law is atomless with full support. The joint system is ergodic since a cycle return acts by the ergodic power of doubling. Addition is a factor and cannot increase entropy. Keeping the periodic phase alongside the sum recovers the original point by subtraction, giving the reverse inequality since the phase has entropy zero. This uses measure entropy with the generating binary partition. Alternatively a length-*n* prefix together with the phase gives at most two possible length-*n* prefixes of the other point in either direction. The law is totally ergodic before shifting. After shifting, aligned blocks can see a phase. For an aligned block length *n* the possible starting phases have the uniform law on a subcycle under addition of *n* modulo *L*, and the original *n*-blocks still have law μ by the same residue argument. Consequently their shifted block entropy differs by at most 1 + log₂ *L* from the original. Dividing by *n* and using the [aligned-block characterization](../phase69/entropy/README.md) gives both finite-state dimensions. Positive entropy follows also from the conditional sign bound. Entropy below one rules out normality in every power of two by equivalence of normality in multiplicatively dependent integer bases.

The measure ν<sub>q</sub> is a uniform lift of ν₃ by multiplication by *m*. Convolution preserves invariance by translation through 1/*m*, and pushforward commutes with convolution. Whole periods contribute no excess. The remainder of an arc projects to an arc of *m* times the length and *m* times the mass, and conversely any projected arc can be lifted this way. This proves the identity. The two atoms 1/3 and 2/3 have discrepancy 2/3 and convolution averages their translates. For strict positivity use the nonzero Fourier coefficient at *q* of μ, unchanged by the shift law.

## Two exact scale criteria

Let *r*(*d*) be the number of runs of ones in the ordinary binary integer *d* > 0, with zero boundaries. For any sequence of pairs (*k*,*j*) and the same row, write *D*′ for the discrepancy after shifting. Then

$$
 qD'\longrightarrow 2\quad\Longleftrightarrow\quad r(m)/k\longrightarrow0 ,
 \qquad
 qD'\longrightarrow0\quad\Longleftrightarrow\quad
 r(hm)/k\longrightarrow\infty\ \text{for each fixed integer }h\ge1.
$$

Indeed for the unshifted law the compound Poisson formula gives

$$
 -k\log|\widehat\mu(d)|=\sum_{i\ge1}\mathbb E[1-\cos(2\pi d U/2^i)] .
$$

The right side is at least Pr(|*U*| = 1)(2*r*(*d*)−1), by considering the top two fractional bits at each binary change, including the leading boundary. The probability is positive by the convergent prime product. The sum is at most 4π E|*U*| *r*(*d*), since a run is a difference of powers of two and the sum of distances of 2ᵃ/2ⁱ to integers over positive *i* is one. The same triangle inequality gives E‖*mT*<sub>1/k</sub>‖ ≤ 2 E|*U*| *r*(*m*)/*k*. If this tends to zero the projected translations concentrate at zero. Any fixed small enlargement of [1/3,2/3] then captures mass tending to one, giving the first forward estimate.

Conversely, for excess tending to 2/3 in the projected convolution take positive-excess arcs. Lengths below 1/3 capture at most half the mass and hence are excluded eventually. The lengths must tend to 1/3 and the masses to one. With probability tending to one both translated atoms lie inside the arc. For lengths below 2/3 this requires the translating point to lie in a single arc of length equal to the length excess over 1/3. It follows that |μ̂(*m*)| tends to one, even if the centers move. The lower Fourier estimate proves necessity. For the second equivalence use that discrepancy tends to zero exactly under weak convergence to Haar measure, by the uniform CDF argument. This is equivalent to vanishing of all fixed nonconstant Fourier coefficients by trigonometric approximation. Those of ν₃ have absolute value one or one half, so both Fourier estimates apply.

In particular log *q* = *o*(*k*) gives *qD*′ → 2. At fixed *k*, *qD*′ → 0 as *j* grows. The last assertion uses the [S-unit theorem of Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/abs/math/0409604). If the run count of *h*·3ʲ⁻¹ were bounded infinitely often, pass to a fixed number of distinct signed powers of two and divide their sum by *h*·3ʲ⁻¹. This gives infinitely many distinct solutions in a fixed finite-rank multiplicative group. No subsum vanishes since the largest power exceeds the sum of smaller ones. This contradiction supplies no effective rate here.

For *j* = *k* one gets both *D*′ → 0 and *h* → 0. Indeed the column entropy bounds the rate by the entropy of a Poisson(1/*k*) count plus the mean count times the finite mark entropy. The count entropy is at most the entropy of the geometric law of the same mean by relative entropy. Finite mark entropy follows by comparing to a two-sided geometric distribution using the first moment. The resulting bound is (log₂ *k* + O(1))/*k*. Small interval discrepancy by itself therefore imposes no uniform positive lower bound for entropy in this family.

## Additions approximable in mean

Suppose the orbit of *y* can be approximated with arbitrarily small limsup mean circular distance by periodic sequences of points. Use a sequence of approximations with errors tending to zero. On the inverse limit of the cyclic groups of orders the successive least common multiples of their periods, each approximation becomes a function evaluated under translation by one. Their pairwise mean distances equal their Haar integral distances by periodicity. They are Cauchy in this metric, so have a limit function *g*. The original orbit relation and the factor two Lipschitz bound imply *g*(*z*+1) = 2*g*(*z*) modulo one almost everywhere. Hence its distribution η is a factor of the odometer, with zero entropy because the increasing finite cyclic partitions generate. This step uses mean approximation of the orbit itself. Weak convergence of periodic laws alone would not suffice.

For every Lipschitz test of the pair, replacement by a periodic sequence costs at most its Lipschitz constant times the mean error. For fixed period the residue argument gives the product with the periodic law. Now let the error go to zero and use integral convergence to get μ × η. Addition gives μ ∗ η and entropy is again unchanged by keeping the second coordinate and subtracting. Every word still has positive frequency. For example, take the negative of the sum over square indices of 1/(2<sup>j</sup>−1). Truncate at finitely many squares, which gives a periodic orbit. Expanding each geometric series, the omitted terms at time *n* have circular size at most the sum over *i* ≥ 1 of 2⁻ⁱ times the number of omitted squares dividing *n*+*i*. Averaging over 0 ≤ *n* < *N* gives at most the reciprocal tail of the squares plus O(1/√*N*) by counting multiples up to *N*+*i*. This proves the hypothesis and gives the nonsquare deletion law for the ordinary sum at 2.

The earlier [GF-483](../../docs/results.md#gf-483) gives a general small liminf under rational shifts. [Phase 54](../phase54/w1-w-wildcard-neon.md) supplies related primitive-root grid bounds, and Paper XIII treats additions to a periodic component from the base kernel. Ringer's Lemma A.10 and Remark 9.9 already discuss periodic approximation and zero-entropy additions. Here the arithmetic application, exact lift, two scale criteria and single-bit comparison are the scope of the deduction. The law input remains an external preprint.
