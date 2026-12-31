# A restriction on singular constructions

## Thresholds

**Paper proof.** Let I be the half-tolerance rate in the [lower theorem](../Lower/README.md). The threshold for lower saturation is the infimum of the positive coefficients for which every admissible probability has almost-sure lower rate at least I. The upper and full-limit questions have their corresponding quantifiers. The class in the theorem permits a finite prefactor C and onset H₀, both dependent on the measure. At a given c this contains the eventual unit-prefactor class, which in turn contains the global unit-prefactor class. A strict decrease in c absorbs C eventually. It need not give unit prefactor at c.

[GF-689](../../phase95/Critical/README.md) and [GF-699](../../phase96/Saturation/README.md) give counterexamples in the global class for each c<√(2I), simultaneously for all four lower rates in natural order. The explicit [GF-711 §3.1](../../phase97/Structural/README.md) witness at 101/100 gives rate at most 2661/5000<I and lies below the floor. The new upper bound on the lower and full-limit thresholds for each natural scan is 13, including that sufficient endpoint. The optimal coefficient, behavior at the floor and attainment of the infimum remain open. The lower examples alone say nothing about failure of the limsup upper bound. Lebesgue measure has zero nonconstant coefficients and the matching rate, so at c≥13 the infimum over laws of their essential lower rates is exactly I. The same conclusion holds for each fixed admissible list at these sufficient coefficients. The natural-order counterexample need not fail in every list.

The previous estimate at c≥140000 takes η=exp(2−exp(c/10000)). In GF-699 Theorem 1.3, log log(e²/η)=c/10000. At 140000 the needed inequality holds since I≤D(3/4‖1/4)<1, log 6000000<16 and 140000/4473>31. The difference c/4473−c/10000 increases thereafter. This gives a positive deficit allowance at every finite c. It cannot be sent to zero at a fixed c. The [new proof](../Upper/README.md) uses only two rows at fixed polynomial accuracy.

## The negative-part assumption has a cost

An independent objection yields a stronger restriction than optimizing the old variational ratio. Recall the dictionary of [GF-711 Theorem 3.2](../../phase97/Structural/README.md). An early fraction κ of the samples must have hit fraction at least q>p for a fixed arc of length 0<p<1/2. Put

~~~math
u=\kappa(q-p)/(1-p),\qquad r=(p+1/2-\kappa q)/(1-\kappa).
~~~

The late cost E is zero if r≤p, infinite if r>1 and (1−κ)D(r‖p) otherwise. For fixed 0<λ≤I the ratio (λ−E)/√(uλ) is strictly below √(2I) throughout this cube by the cited variational inequality. If E≥λ the numerator is already nonpositive. Complementation converts the corresponding deficit case to the same excess case. This estimate concerns a specified dilution mechanism.

**Stronger scoped exclusion.** Even one fixed interior tail fraction α suffices for a contradiction between the early success and negative-part hypotheses under uniform critical decay with any c>0. No polynomial degree, late multiplicity or stage independence is required. The laws may all be one and the same final law.

More precisely, H=⌈exp(λN)⌉, m=⌊κN⌋, s=⌈αm⌉, n=m−s+1, with 0<α<(q−p)/(1−p), along any sequence N tending to infinity. Put g=(q−p−α(1−p))/(2(1−α))>0. Fix a smooth real majorant ψ of the hit indicator with mean p+g/2, set f=ψ−(p+g/2), and write

~~~math
A_b(x)=n^{-1}\sum_{i=s}^m f(b^i x),\qquad H\le b<2H.
~~~

Let ν_N be probabilities with a common bound T(H′)≤C exp(−c√log H′) above a common onset. Suppose that for a fixed θ>0 and numbers K_N>0, on a set of ν_N-mass at least θ at least K_N distinct bases in [H,2H) have ≥q(m+1) early hits at times 0 through m. Then for large N it is impossible that

~~~math
\sum_b\mathbb E_{\nu_N}(A_b)_-\le\theta g K_N/4.
~~~

All base sums here are over H ≤ b < 2H. The subscript minus denotes the positive magnitude of the negative part. Removing at most s hits leaves a hit fraction at least (q−α)/(1−α)−O(1/N)=p+2g−O(1/N). Hence A_b≥g/2 at a qualifying base. Summing positive parts and deducting the assumed negative parts gives ∑ E A_b ≥θg K_N/4.

In fact the centered mean is exponentially small while the average squared size is of order at least 1/n. Let L be the absolute Fourier sum of f, M its supremum norm and V its Haar square integral. Smoothness gives L finite. Both M and V are positive since f is positive on the hit arc. The absolute Fourier sums of A_b and A_b² are ≤L and ≤L². Their nonzero modes are multiples of bˢ, so integration against ν_N differs from integration against Haar by at most O(exp(−c′N)) uniformly in b for some c′>0, since s log b grows at least quadratically. The Haar mean is zero. The diagonal terms of the Haar second moment give V/n. For a gap d≥1 the matching nonzero Fourier indices have ratio −bᵈ. The absolute integral is at most L times the supremum of |f̂(k)| for |k|≥bᵈ, which is O_f(b^(−d)) by integration by parts. Thus E A_b²≥V/(2n) eventually. From 2(A_b)_−=|A_b|−A_b and |A_b|≥A_b²/M we obtain

~~~math
\sum_b\mathbb E_{\nu_N}(A_b)_-\ge HV/(8Mn).
~~~

The negative-part premise forces K_N at least a constant times H/n, whereas the positive signed sum forces K_N=O(H exp(−c′N)). This is impossible. The same proof works for a reflected deficit with the complementary arc. It requires fixed parameters and does not cover a vanishing g or moving smoothing function without uniform estimates. The stage-uniform implication in GF-711 Theorem 3.2(2) is therefore vacuous at every positive c. Its numerical inequality in part (1) and the separate witness in Proposition 3.1 are unaffected.

## Attempt to escape

The earlier scheme assumes nonnegative normalized stage densities of degree below H^(m+1), exceptional mass bounded below, count at least exp(EN−o(N)), all-base negative-part control and uniform decay at each stage. Adaptive selection alone does not imply the count. A candidate avoiding stagewise decay must prove an estimate at the final law. If the same success and negative-part premises persist there, the preceding argument applies directly.

Consider instead adding a signed mean-zero correction Q to a positive average P of early bumps. One must have Q≥−P, retain mass on the exceptional event, bound the low modes of Q so that previous event integrals are preserved and cancel each high mode to within the final envelope. For a previous trigonometric test of degree R and absolute sum L₀, an error allowance ε requires, for example, max over |h|≤R of |Q̂(h)| ≤ ε/L₀. On the high band the target is |P̂(h)+Q̂(h)|≤C exp(−c√log |h|), including the convolution losses from all previous factors. Uniform random translation of a common normalized bump B does not cancel its two-site difference coefficient |B̂(1)|². Products can leak into low frequencies and disturb normalization as in [GF-699 §4](../../phase96/Saturation/README.md). No simultaneous positivity and cancellation bound was obtained. A weak limit alone does not transfer moving exceptional events, and a uniform L² bound would instead give an absolutely continuous limit. No new singular counterexample or lower threshold is claimed.
