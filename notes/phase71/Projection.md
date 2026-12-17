# Which Pell projections can have a thin limiting distribution?

**Paper proof.** Let *p* + *q*√2 = (1 + √2)ˡ at row *l* ≥ 1, let *P* = *pq*, ε = (−1)ˡ, *j* = ⌊log₃ *P*⌋, *t* = 3ʲ and τ = *t*/*P*. Use the actual point

$$
 a_l=\{tp/q\}=\{t q_{l-1}/q_l\}.
$$

Take any consecutive blocks of rows whose lengths tend to infinity. One may retain only one parity and restrict τ to a fixed positive-length interval inside [1/3,1], normalizing by the number of retained rows. For **each fixed real** *c* ≠ 1/2, every subsequential limiting probability of

$$
 \{a_l-c\epsilon\tau\}
$$

gives zero mass to every Borel set of Hausdorff dimension less than one. In particular almost every point for each such law is normal in every integer base. This concerns points drawn from the limiting law. Each uncorrected residue at a finite row is rational. No uniformity of the row law itself follows.

The excluded coefficient 1/2 has arithmetic significance. At precisely that coefficient the rotation term cancels, leaving the ternary orbit of √2 up to vanishing error. In particular the test for the trit of 2√2 uses twice the exceptional projection. A positive result in every other direction cannot settle that test.

## 1. Selection by a rotation

Put α = 2 log₃(1+√2), γ = −log₃(4√2). Then 1 < α < 2 and

$$
 \log_3 P_l=\alpha l+\gamma+\log_3(1-(1+\sqrt2)^{-4l}).
$$

Rational α would give (1+√2) to a positive even power equal to a positive power of three, contradicting field norms. Irrational rotation thus makes the fractional part of the unperturbed expression uniform, separately on both parities and uniformly in the starting index. For clarity, each nonconstant exponential average has numerator of modulus at most two divided by the block length and a fixed nonzero geometric denominator. Trigonometric approximation and interval bracketing give the assertion. The exponentially decaying perturbation can change a floor or cross a fixed scale boundary only on a zero-density subset of any such blocks, by first avoiding a fixed neighborhood of the boundary and then shrinking it. The share with 9/20 ≤ τ ≤ 11/20 is log₃(11/9) within either parity, half that among all rows for one specified parity.

For the unperturbed cut *i* = ⌊α*l*+γ⌋ let θᵢ = (γ−*i*) mod 2α on the circle of circumference 2α. The intervals [0,1) and [α,α+1) pick out respectively even and odd rows. Indeed θᵢ equals the fractional part of α*l*+γ plus 0 or α. Conversely the interval test recovers a unique row. End effects in passing from a row block to the corresponding consecutive times *i* are bounded. On either interval write *u* for the local coordinate in [0,1), so τ = 3⁻ᵘ + *o*(1) outside the negligible set.

The exact norm identity gives

$$
 \frac{tp}{q}-t\sqrt2=\epsilon\tau\,\frac{p}{p+\sqrt2q}
 =\frac{\epsilon\tau}{2}+\frac{\tau}{2(p+\sqrt2q)^2}.
$$

Thus on each selected phase interval the limit under study is the distribution of

$$
 \{X+g(\theta)\},\qquad g(\theta)=(1/2-c)\epsilon\,3^{-u},
$$

where *X* is the real coded by the future trits of √2 at time *i*. The derivative of *g* is bounded away from zero there. One must allow dependence between the trits and θ.

## 2. The information estimate

Use the phase and the two-sided trit sequence viewed from time *i*, extending the original digits arbitrarily to negative times. Take a further weak limit on the compact product along the consecutive time blocks. The limit is invariant under rotation by −1 and left shift, by cancellation of endpoints. Its phase marginal is uniform. Its digit process need not have any prescribed frequency law. Restrict to the selected interval **after** taking this limit. Interval boundaries are null for the phase marginal, and summing the future trits with weights 3⁻¹,3⁻²,… is continuous into the circle, including at ambiguous expansions.

Here is a proof valid for any such stationary joint process. Use natural logarithms. Let *X*ᵢ now denote the individual symbols, *W*ₙ their word at times 0,…,*n*−1, and ℱ the past at times strictly below zero. Write *h* for the entropy rate, equal by the chain rule and bounded martingale convergence of conditional probabilities to *H*(*X*₀ | ℱ). For any finite partition *B* of the phase circle into intervals and any fixed *d*, the length-*n* itinerary has at most O<sub>B</sub>(*n*) names up to null sets, by counting rotated endpoints. Hence

$$
 H(W_n)\le O_B(\log(n+1))+d\log3+
 (n-d)H(X_0\mid X_{-d},\ldots,X_{-1},B(\theta)).
$$

This charges the entire phase itinerary once, then drops all but the indicated information for each symbol. Divide by *n*, let *n* grow, and refine *B* and the past to obtain

$$
 h\le H(X_0\mid\mathcal F,\theta)\le h .
$$

Strict concavity of entropy gives equality of the conditional symbol probabilities with and without θ, almost surely. By stationarity and invertibility of the rotation, successive conditioning gives the same equality for the full future word conditional on the past.

For completeness we prove the almost-sure likelihood estimate needed for Hausdorff dimension. Write *p* for probabilities under the stationary law, evaluated at the observed word. For each fixed *d*, let *Q*<sub>d</sub> be the word probability assigning the first *d* symbols independent uniform probabilities, then using the actual conditional probabilities given just the preceding *d* symbols. Choose arbitrary stochastic transitions on null histories. At the observed words all ratios below are defined almost surely.

For each ε > 0, each of the two ratios

$$
 \frac{p(W_n\mid\theta)}{p(W_n\mid\theta,\mathcal F)},\qquad
 \frac{Q_d(W_n)}{p(W_n)}
$$

is eventually at most exp(ε*n*) almost surely. Indeed its expectation is at most one by summing over the words of positive denominator probability, conditioning on θ and ℱ for the first ratio. Apply Markov and the summable geometric bound. The log of the remaining ratio *p*(*W*ₙ | ℱ) / *Q*<sub>d</sub>(*W*ₙ) is, apart from the fixed initial segment, the sum of translates of

$$
 L_d=\log\frac{p(X_0\mid\mathcal F)}{p(X_0\mid X_{-d},\ldots,X_{-1})}.
$$

Both information functions are integrable. By the pointwise ergodic theorem the average tends to a random variable of mean *H*(*X*₀ | last *d*) − *h*. This variable is nonnegative almost surely by the same expectation argument for the reciprocal word ratio *Q*<sub>d</sub>(*W*ₙ) / *p*(*W*ₙ | ℱ). Since the means tend to zero, the infimum of this countable family of nonnegative limits is zero almost surely. Multiplying the three ratios and taking countably many ε tending to zero proves

$$
 \limsup_{n\to\infty}\frac1n\log\frac{p(W_n\mid\theta)}{p(W_n)}\le0 .
$$

This reasoning uses no ergodicity of the digit process and no independence of the two coordinates. The external probability inputs are the bounded martingale convergence theorem, Borel–Cantelli and Birkhoff's pointwise ergodic theorem, applied to the stationary limit.

## 3. From likelihood to intervals

Fix ε > 0 and restrict to the samples on the phase interval where the last likelihood ratio is bounded by exp(ε*n*) for all *n* ≥ *n*₀. Increasing *n*₀ exhausts the selected samples up to a null set. For a fixed word *w* of length *n*, the possible *X* lie within a closed interval of length 3⁻ⁿ. To land in an arbitrary arc of length 3⁻ⁿ, *g*(θ) modulo one must therefore lie in an arc of length at most 2·3⁻ⁿ. Its phase preimage has uniform measure at most *K*·3⁻ⁿ by monotonicity, bounded range and the derivative bound. On the restricted event, the integral for this word is bounded by

$$
 K\,3^{-n}e^{\varepsilon n}p(W_n=w).
$$

Sum over *w*. Normalization on the original selected interval costs a fixed factor. Covering by intervals, the restricted measure annihilates every set of Hausdorff dimension below 1−ε/log 3. First exhaust the samples, then take ε down to zero. Mixing the two parities gives the same result.

To see absolute normality, fix a radix, a word and a rational positive tolerance. Numbers with infinitely many prefix frequency deviations beyond that tolerance form a set of Hausdorff dimension strictly below one. Split starts by residue modulo word length. Within each class the indicators are independent under uniform digits, and the exponential Markov bound for Bernoulli sums gives an exponentially small fraction of bad cylinders. Summing the corresponding powers of their lengths gives the dimension bound. Take the countable union of these null events. This last argument does not require the **union** to have dimension below one.

## 4. A sharp limitation of the argument

At the exceptional coefficient, eventual absence of 1 from 2√2 would put the doubled future in the ternary Cantor set, of dimension log₃ 2. No other coefficient here can have such a limiting law, even on one positive scale interval. But in the rotation construction we could replace √2 on the tape by any irrational with all trits in {0,1}. It then avoids the high trit, its double omits 1, and the same argument gives full-dimensional projections at every nonexceptional slope. A constant all-zero tape even gives an absolutely continuous distribution supported on a proper interval at slope zero. The fake has no reason to realize the actual Pell numerator. Thus dimension does not prove that the folded region is visited. The unresolved estimate concerns precisely the exceptional direction.

The result concerns weak laws of residue samples. For example, the fraction landing **in a fixed compact set** of dimension below one tends to zero by weak compactness and the closed-set bound. There is no such claim for all nonclosed null sets. The rationals themselves contain every unshifted residue.
