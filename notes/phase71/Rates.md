# How fast does the lifted discrepancy decay?

Write *X*ₖ for a [Lambert sum from one of the five rows](../phase70/Laws.md) at parameter 2ᵏ, with integer *k* ≥ 1. For positive integer *j*, put *q* = 3ʲ and *m* = *q*/3. For any integer *a* prime to three, write *D*ₖ,ⱼ for the limiting extreme interval discrepancy of the fractional parts of 2ⁱ(*X*ₖ + *a*/*q*) in base two. Set δ = 1 for a minus denominator and 3/4 for a plus denominator. All logarithms without a base are natural.

**Order of limits.** Take the number of observed digits to infinity first, for each fixed choice of input. The following rates concern the resulting numbers *qD*ₖ,ⱼ as the exponent *j* changes. They give no effective sample size in the original expansion.

## Results

1. Write *T* = log *j*/(*k* log log *j*) and
$$
 A_*=\sum_{d\ge1}(1-\cos(2\pi/2^d)).
$$
For each fixed 0 < *c* < $\delta A_*$ there is an effective constant such that, for *j* ≥ 3 and all *k*,
$$
 3^jD_{k,j}\ll_c \exp(-cT).
$$
Here $A_*=3.3946\ldots$. Thus every exponent is covered even for a varying stretch with *k* = *o*(log *j*/log log *j*). See [word laws](Words.md) for the stronger assertion on blocks.
2. In a window of *J* ≥ 2 consecutive positive exponents, starting anywhere, let *M* = ⌊log₂ *J*⌋ + 2, λ = δ/*k*, ρ = (1+exp(−2λ))/2. For any block length *r* ≥ 1 take
$$
 A=B_r^{\lfloor M/r\rfloor}\rho^{M\bmod r},\quad
 B_r=2^{-r}\sum_{z=0}^{2^r-1}
 \exp\!\left[-\lambda\sum_{i=1}^r(1-\cos(2\pi z/2^i))\right].
$$
Then for each integer *s* ≥ 0
$$
 \frac1J\sum_{j=s+1}^{s+J}3^jD_{k,j}
 \le\min\{2,147(1+\log(1/A))A\}.
$$
One may also use the same bound with *k* replaced by a common upper bound on all stretches in that window. In particular a maximum stretch of *o*(log *J*) suffices for convergence to zero, by *r* = 1. At stretch one the mean is $O((1+\log J)J^{-\alpha})$ with α = 0.901 for the three minus rows and α = 0.792 for the two plus rows. These are certified admissible exponents, with no optimality claim.

**Evidence.** The arithmetic input is Stefan Ringer's [preprint, Theorem 3.6](https://hexagonmath.org/pdf/2612.01141v1) as specialized in [CC-51](../phase69/lambert/README.md). The orbit and rational translation argument is [CC-61](../phase70/Shifts.md). The pointwise estimate also uses a theorem on logarithmic forms. The average needs no such theorem. The [Lean module](../../NormalityChecker/Phase71Averages.lean) proves the finite orbit and one-step lifting inequalities. The analytic transfers and block improvement are paper proofs, and the two last numerical exponents use a finite certificate. Internal AI checks are distinct from independent human review.

## Reduction and smoothing

Let μ be the unshifted law and let σ be its image under multiplication by *m*, convolved with equal masses at 1/3 and 2/3. Rotation through the unit residues and the exact lift give *qD*ₖ,ⱼ = 3*D*(σ) ≤ 2. With *U* the signed odd mark, including the possible zero, and *g*(*u*) = 1−cos(2π*u*), one has

$$
 |\widehat\sigma(h)|\le|\widehat\mu(hm)|
 =\exp\!\left[-\frac1k\sum_{i\ge1}\mathbb E\,g(hmU/2^i)\right].
$$

Indeed take the independent compound Poisson columns and multiply their characteristic functions. Absolute convergence follows from E|*U*| < 4 and the geometric weights. The mark law and signed floor are detailed in [CC-59](../phase70/Laws.md). The equal masses have Fourier factor one or −1/2.

For *H* ≥ 1, majorize a half-open circular interval by enlarging it at each end by 1/(2*H*) then averaging over the centered box of length 1/*H*. A full enlargement uses the constant one. The mean cost is at most 1/*H*. The nonconstant Fourier coefficients are bounded by min(1/*h*, *H*/*h*²) in absolute value, by integrating both intervals. Absolute summability and complements therefore give
$$
 D(\sigma)\le H^{-1}+2\sum_{h\ge1}\min(1/h,H/h^2)|\widehat\sigma(h)|.
 \tag{1}
$$
The weight sum is at most 3 + log *H* by integral comparison, including *H* near one.

## All exponents through separated binary windows

Here are the details for the first estimate. We may assume *T* large, using 2 otherwise. Fix
$$
 c<c_1<c_2<\delta A_*,\qquad H=\exp(c_1T).
$$
Choose a constant mark cutoff *K* and integer *R* ≥ 2 large enough that
$$
 \delta_0 A_R>c_2,\quad \delta_0=\Pr(1\le |U|\le K),\quad
 A_R=\sum_{i=0}^{R-1}g(2^{-i}(1/2-2^{-R-1})).
$$
This is effective since δ₀ ≥ δ−4/*K*, and $A_R\uparrow A_*$. Also $A_*<4$ by the first two terms and $1-\cos t\le t^2/2$ thereafter.

Put *D* = ⌈log₂ *m*⌉, *s* = ⌈log₂(*K H*²)⌉, *W* = 2*s*+4. Use the [separation lemma in §6.1](Words.md#61-a-separation-lemma) with good starts *t* for which all integer multipliers through 2ˢ give distance at least 2¹⁻ᵂ from an integer at *x*ₜ = 2ᵗ⁻ᴰ*m*. Retain **5R extra positions on each side**. In its greedy proof start at 5*R*, stop at *D*−*W*−5*R* and skip *W*+10*R* after success. The same recursion on the next search position holds with *W* enlarged to *W*+10*R*, since a run of bad starts finishing at *v* still satisfies *v* ≤ *C*(*t*+*s*+1) log *j*. Thus the number of disjoint padded windows is at least
$$
 \frac{\log(D/(C_R(W+10R)))}{\log(C_R\log j)}-1
  =(1-o(1))\frac{\log j}{\log\log j}
$$
as a lower estimate. All implied errors can be bounded uniformly since *s* ≤ O(1+log *j*) with constants fixed. The only deep input is the effective linear-forms estimate in [Bugeaud, Theorem 1.1 (1.2)](https://arxiv.org/pdf/2209.00275), for the nonzero real logarithm of a quotient of positive rationals. Its effective constant is left symbolic.

For each 1 ≤ *h* ≤ *H*² and retained nonzero mark, the central word of *W* bits of {*h*|*U*|*x*ₜ} has a change. A change between bits *a*+1 and *a*+2 costs at least one at time *a*. If the padded word has at least four changes their cost exceeds $A_R$. Otherwise move from the indicated change to the next while gaps are at most *R*. There are at most two moves, and the last change is followed by at least *R* identical bits, with room also for *R*−1 preceding times. At that change the distance to an integer is at least 1/2−2⁻ᴿ⁻¹. Going back *i* places loses at most a factor 2ⁱ in this lower bound. The *R* costs sum to at least $A_R$. All these times correspond to distinct positive denominator indices in the Fourier sum, and signs do not matter.

Summing over windows and averaging the marks gives $|\widehat\sigma(h)|\le e^{-c_2T}$ for all the indicated frequencies once *j* is large. In (1) the tail beyond *H*² costs at most 4/*H*. The low part costs at most 2(1+2 log *H*) exp(−*c*₂*T*). This proves the claim. No computation of the huge threshold is required for the limiting statement.

## Consecutive exponents

Remove the power of two from *h*, leaving an odd integer *h*₀. Initial zero costs drop out of the infinite series exactly. Condition on a nonzero mark *V*. Discard all levels beyond *M* and apply Jensen to the sum of costs, reusing the same *V* at every retained level. This bounds the coefficient by the mean of
$$
 g_M(h_0V3^{j-1}),\qquad
 g_M(z)=\exp\!\left(-\lambda\sum_{i=1}^M g(z/2^i)\right).
$$
For varying stretches first replace their rates by the common minimum, using monotonicity of the exponential and the common conditional mark law in the row.

For *M* ≥ 3, the order of 3 modulo 2ᴹ is 2ᴹ⁻². Start from the valuation of 9−1 and square, gaining one power of two each time. Multiplication by any odd integer, including a negative one, preserves distinctness. Each full period visits a subset of the residues, so its mean of the nonnegative weight is at most 4$B_M$. Any window fits into two periods with the first period no longer than the window. Its average is at most 8$B_M$. These finite steps are checked in Lean, including `orderOf_three`, `window_sum_le`, `orbit_window_le_of_sum` and `orbit_mean_cos_le`. Only the last of these uses the one-level cosine bound.

For the improvement put $w(x)=e^{-\lambda g(x)}$ and
$$
 {\cal L}f(x)=\tfrac12\{w(x/2)f(x/2)+w((x+1)/2)f((x+1)/2)\}.
$$
Iteration over the two preimages at each level gives $B_r=({\cal L}^r1)(0)$. The Fourier coefficients of *w* are nonnegative and summable, by expanding the two exponentials with arguments (λ/2) exp(±2π*i x*) and multiplying by exp(−λ). The operator multiplies by *w*, keeps even Fourier indices and halves them. These properties persist, so the maximum is at zero. Positivity gives $B_{r+s}\le B_r B_s$. In particular $B_1=\rho$, and direct substitution gives
$$
 B_2=(\rho+e^{-3\lambda})/2<\rho^2.
$$
Indeed $4(\rho^2-B_2)=e^{-2\lambda}(1-e^{-\lambda})^2$. These two-level norm exponents at *k* = 1 are approximately 0.847797 and 0.740013. Now $B_M$ ≤ *A*. Average (1) by nonnegativity and use *H* = 1/*A*. The resulting bound is $3A(1+16(3+\log(1/A)))$ before weakening the logarithmic coefficient. The convergence statement follows from log(1/ρ) ≍ 1/*k* for the two fixed choices of δ. More generally for an odd generator with order ≥ 2ᴹ/*C* one incurs the corresponding index *C* instead of four whenever the observed window covers a period. For odd marks the argument uses only the conditional support and the rate.

## Finite certificate for the block improvement

Run `python3 -I -B blocks.py` and repeat with `-O`. [The checker](blocks.py) lower-bounds the Fourier coefficients of *w* at scale *Q* = 2²⁶⁰ by keeping through 52 jumps of a symmetric signed Poisson walk. For exp(−λ) use the alternating polynomial through degree 83. The retained mass deficit includes every omitted term. At each level the exact coefficient vector has ℓ¹ mass ≤ 1. Multiplication followed by projection propagates the previous ℓ¹ error at cost at most one, adds at most the missing weight mass and loses less than one scale unit per inexact integer division. The computed sum plus the accumulated error is therefore an upper enclosure. In the final comparison the upper numerator *u* satisfies
$$
 u^{1000} 2^{64d}< Q^{1000}
$$
for *d* = 901 and 792 respectively. Thus $B_{64}\le 2^{-64d/1000}$. Complete blocks give the stated exponents. The first and second levels also agree with direct divisibility counts, and an excess-mass input must fail. This certificate uses no simulated digits.
