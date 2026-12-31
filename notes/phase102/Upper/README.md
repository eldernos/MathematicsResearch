# Two rows give the matching upper rate

**Paper proof.** Use the notation, hypotheses and [single-row and product estimates](../Lower/README.md). For any predetermined countable collection of injective lists, the same coefficient 13 gives almost-sure upper rate at most I for the instantaneous star index. Combining the bounds gives all four limits. Neither the coefficient nor any of the smoothing or refinement parameters depends on rate slack.

## The top two terms

Let B be any set of m distinct bases at least H=⌈exp(N/2)⌉. The noise bandwidth K=N(N¹⁴−1) is polynomial. A pair is exceptional if a pattern of integer coefficients of magnitude ≤K at times 2 through N−1 has highest occupied time d and gives a sum of absolute value strictly below H^(d−1). A single occupied row cannot do this. Its top power bᵈ dominates lower powers of total magnitude at most K bᵈ/(b−1), leaving at least bᵈ/2 ≥ H^(d−1) for large N.

For two occupied rows order the bases b>c and call their last occupied times i and j. Set P=max(bⁱ,cʲ) and d=max(i,j). The residual threshold satisfies

~~~math
H^{d-1}\le c^{d-1}\le P/c.
~~~

This also works when b and c are very different. The lower terms cost at most 2KP/(c−1). Thus the sum of the two leaders has magnitude at most 3KP/(c−1), less than P since c≥H and H grows exponentially. The signs are opposite. Let X=ubⁱ, Y=vcʲ be their magnitudes with 1≤u,v≤K. Then |X−Y|≤3K max(X,Y)/(c−1). Eventually c−1≥6K, so min(X,Y)≥max(X,Y)/2. In particular |X/Y−1|≤6K/(c−1). The inequality |z^(1/j)−1|≤|z−1| for z>0 now gives

~~~math
|(ub^i/v)^{1/j}-c|\le 6Kc/(c-1)\le12K .
~~~

Thus each fixed b,i,j,u,v leaves at most 1+24K smaller integer candidates. Summing only these choices, reversing the orientation and including the diagonal gives O(m N²K³) exceptional ordered pairs. No independent choice of every lower frequency is charged. The [Lean count](../../../NormalityChecker/Phase102Partners.lean) gives 2(1+32K)K²N²m directly, including the diagonal when N≥3, at H≥4K+2. Its predicate requires both nonzero rows and uses precisely the occupied top time. A good pair satisfies separation exp(N(d−1)/2), as required for the [sharper layer](../../../NormalityChecker/Phase102Sharp.lean).

An exact common-power coincidence can occur. For example b=a³ and c=a² give b²=c³. It is charged to the exceptional pairs. Restoring time 1 and requesting separation exp(ξNd) with fixed positive ξ gives exponentially many candidate neighbors on a long consecutive block just from |b−c|<exp(ξN). Keeping the d−1 exponent at d=1 instead would give no Fourier saving there. Omitting time zero also avoids a shared deterministic coordinate between rows.

## From a second moment to every horizon

Fix λ>I. Keep the bases at least H among the first ⌈exp(λN)⌉ trials. Injectivity discards at most H−2 bases at that N, even on a nonmonotone list. Since I>1/2, the retained m is asymptotic to exp(λN). Write Z for the number of retained bases satisfying the forcing count. With a=a_N, the single and good-pair estimates yield

~~~math
\mathbb E Z=ma(1+O(N^{-8})),\qquad
\mathbb E Z^2\le m^2a^2(1+O(N^{-8}))+O(m N^2 K^3 a).
~~~

Each exceptional intersection is bounded by one constituent probability O(a), including the diagonal. No product bound is used there. Subtract the square of the actual mean before division. For large N,

~~~math
\Pr(Z=0)\le\frac{\operatorname{Var} Z}{(\mathbb E Z)^2}
\ll N^{-8}+\frac{N^2 K^3}{ma}
\ll N^{-8}+N^{5/2}K^3 e^{-(\lambda-I)N}.
~~~

This is summable. In particular, the probability that all trials through the ceiling pass the star test is summable. By Borel–Cantelli there is eventually a strict star failure by that ceiling at every N. The point, measure and slack may affect the onset. Intersect over rational λ>I tending to I and over the prescribed countable lists.

Persistent extreme is bounded above by both instantaneous extreme and persistent star. Each of these is bounded above by instantaneous star, since a future failure includes a present one and star tests fewer intervals. The lower bound on persistent extreme and upper bound on instantaneous star squeeze all four normalized logarithms to I. The lower bound for persistence can also be expressed as equality of the two lower limits for a sequence of indices and its future infimum. Every eventually valid positive exponential lower envelope is increasing, hence passes to the future infimum. The reverse inequality follows pointwise, and rate zero is automatic from indices ≥1. This includes infinite values. The upper conclusion implies eventual finiteness.

The [formal transfer](../../../NormalityChecker/Phase102Transfer.lean) assumes summability. The two probabilistic estimates and their application to these sets still require the written proofs. A list chosen after observing x is outside the theorem. We have proved no higher-moment or fluctuation law at coefficient 13.

## Other fixed tolerances

For each fixed 0<ε<1 the same method gives a finite coefficient depending on ε. Here are the parameter choices. Minimize D(v+ε‖v) on 0<v<1−ε. The preceding integral with upper endpoint ε shows strict convexity. The derivative tends to negative infinity at zero and positive infinity at the upper endpoint. Thus the optimal tilt is finite and positive and the supporting inequality holds with this I and ε. The rounding loss is still four and the binomial calculation uses the new interior p and q. Take a common γ strictly below I/2 and the explicit positive small-base exponent obtained as follows.

Use d₀=ε/2, discard ⌊εN/4⌋ terms, and fix g with 2/g<ε/4. For the finite grid choose a positive tilt 4d₀, whose centered Bernoulli mean after subtracting d₀ is ≤exp(−2d₀²). Choose a fixed Fejér degree and enlargement with leakage small enough to keep the means ≤exp(−ρ), ρ=d₀². Let C₀≥1 bound the absolute sums. Use blocks as in the [small-base proof](../Lower/README.md) with m₀=⌈2u/ρ⌉, u=log b+6 log N. Use a fixed progression step making 2 to that power greater than twice the degree plus two for the finitely many small bases. Choose 0<γ<(1−ε/4)ρ as well. For b≤exp(γN) and s=⌊εN/4⌋, u/√(s log b) is bounded eventually by 1+√(4γ/ε), uniformly. Every nonzero frequency is a nonzero integer multiple of bˢ by inspection of its lowest nonzero digit on a progression. Thus choosing c larger than (1+√(4γ/ε))(1+2(2/ρ+1)log C₀) pays for all coefficients with error at most a constant times exp(−u). Split and intact constant terms are summable as before.

At large bases use the same γ on both sides, the same δ and final level, and initial level 5 for both tests. Take D greater than 20+3(exp τ−1)+4(e−1)exp τ. The translated-grid flag bound then holds with room to spare. The elementary estimate min(T,DN2^(-l))≤√(DNT)2^(-l/2) gives a common prefix constant B=6+√D ∑_{l≥5}2^(-l/2) eventually. Enlarge c so c√γ>2B log 2+1. With H=⌈exp(γN)⌉ the same pair count and second moment apply. Thus one finite c works for each tolerance, with the tolerance fixed first. No uniform bound over all tolerances is claimed.
