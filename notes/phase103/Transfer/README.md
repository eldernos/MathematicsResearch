# Fixed-input screen · 1 January 2027

**Stop.** Take relative error as the candidate transfer. Keep x=ln 2, radix 2, horizon L and the initialized Taylor recurrence of [the two-window test](../../phase101/LogGrid/README.md). Write F₀=0 and Fₙ₊₁=2Fₙ+1/(n+1). For a dyadic M, sample n=pj with M≤p<2M prime and M/2≤j<M. Denote the number of cuts by m and put

~~~math
\nu_M=\frac1m\sum_{p,j}\delta_{\{F_{pj}\}}.
~~~

The measure is just shorthand for an average over positions of this one recurrence. The elementary bound 1−cos(2πy)≤2π dist(y,ℤ) shows that a deficit m(1−Re ν̂_M(1))≥c log M on a positive lower fraction of dyadic scales would suffice. Each cut is unique by divisibility of j. Ranges [M²/2,2M²) are disjoint across successive scales. The Taylor truncation costs less than one per scale. The run charge then gives order (log L)² for the ordinary number of changes, since the last dyadic horizon is within a factor four of L. This would beat [CC-90](../../phase88/Radices/SharedFibre.md). The deficit estimate is unproved.

The actual pushforward of a point mass under doubling has Fourier magnitudes one. In the position average, no large-frequency tail hypothesis follows either. A simultaneous approximation of the finitely many rational samples even gives Fourier coefficients equal to one at arbitrarily large multiples of a common denominator. What is needed is signed cancellation in the first frequency, not a count of coincident indices. Reduction at p preserves no lower bound on that deficit.

For the resets at a=M²/2 and a=M² separately the replacement perturbation doubles inside the window. The same congruences and local recurrences hold, but the total distance is bounded, hence so is the proposed deficit on the two windows. A single rational start requires propagation for three times the first window length. Rounding with the first denominator Q gives an accumulated allowance of order 2^(3a)/Q. That upper estimate is useless for producing the counterexample or a lower bound. No improvement from the true zero state has been found. There is no statistical assumption on different starts, new measurement, benchmark change or fixed-number consequence.
