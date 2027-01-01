# Independent target records for the two additional comparisons

**1 January 2027.** This addendum records the two separate statement readings made from the earlier public library before their readers saw the new implementations. It was written after the comparisons. The first reader specified unshifted powers. The shift below is a documented translation for the retained sample, not a claim that the reader originally wrote a shifted formula. The second reader specified the abstract probability-space inequality. Neither used the other reader's result.

## H-80 · One point throughout

Take a finite index set with nonnegative integer budget times tᵢ, levels lᵢ and bases bᵢ. The same base or time may occur more than once. For a Borel probability μ on the real line and nonnegative C suppose the Fourier coefficient at integer u of magnitude at least H is at most C exp(−13√log |u|) in magnitude. Let Pᵢ(x) be the sum of aᵢ(h) exp(2πihx) over −K≤h≤K. The sum of the magnitudes of these coefficients is at most 2 to the power lᵢ times |aᵢ(0)|.

At each distinct budget time d require H≤exp(γNd) and a sum of levels over tᵢ≤d at most B√(Nd), with (γ,B) either (6/25,43/5) or (1/2,66/5). Each nonzero in-band row h has last time d=max{tᵢ : hᵢ≠0}. Require

~~~math
\left|\sum_i h_i b_i^{t_i+1}\right|\ge \exp(\gamma Nd).
~~~

Then with D the set of distinct budget times,

~~~math
\left|\int\prod_i P_i(b_i^{t_i+1}x)\,d\mu(x)-\prod_i a_i(0)\right|
\le\left(\sum_{d\in D}C\exp(-\sqrt{Nd}/40)\right)\prod_i |a_i(0)|.
~~~

In the first reading both exponents were tᵢ. The retained times start at two, so the comparison uses tᵢ+1 in both places and leaves the budget indexed by tᵢ. No second independent x is available. With two equal bases and equal times, opposite modes have zero signed frequency. Independent integrations would lose that constant contribution.

## H-81 · Finite no-success inequality

Let m positive trials be distinct integer bases at least H≥4K+2 with K≥1. Use one probability space and measurable events E_b. For a>0 and 0≤δ≤1/2 assume each event probability lies between a(1−δ) and a(1+δ). For each ordered pair of different bases outside the exceptional set of H-57 assume intersection probability at most a²(1+δ). Let Z count the occurring events. Then

~~~math
\Pr(Z=0)\le3\delta+
\frac{3(1+2(1+32K)K^2N^2)}{2ma}.
~~~

Indeed center the count at ma, use the single lower bound in the first moment and the pair upper bounds in the second. Each diagonal or exceptional pair costs at most 3a/2. This is finite and requires no independence or summability. At N=0, K=1, H=6, a single fair coin with a=1/2 and δ=0 disproves deleting the diagonal allowance.
