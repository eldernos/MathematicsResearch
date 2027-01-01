# Independent expectations for Phase 103

Frozen on 2027-01-01 before reading the new Lean sources. Inputs were the first
reader's Phase 102 reconstruction, the dispatch, the earlier paper proof and
the supplied target statements at `0c643701976b186ea18bfdab4e7e4e57aabd38d8`.
The numerical bounds and target names were disclosed. The reconstruction below
specifies the mathematics independently of the implementing types.

## Integrated flags

Write N = n + 2 with integer n ≥ 100. Index the retained observations by
0 ≤ i < n, corresponding to times i + 2. Put I = inf D(u+1/2 ‖ u) over
0 < u < 1/2, using natural logarithms and Bernoulli relative entropy.
For integers h let

~~~math
A(n,p,h) = \sum_{k=h}^{n} {n\choose k}p^k(1-p)^{n-k}.
~~~

An empty sum is zero. Rotate the prescribed half-open arc to [0,v).
Use L = ⌈10 log₂ N⌉ and enlargement ε = N⁻¹². Choose one translation θ for
the entire test before sampling. Modulo one the centers at level l are
θ + j/2ˡ, 0 ≤ j < 2ˡ. Each must miss both endpoints by more than ε through L.
With θ reduced modulo the mesh, the first excluded index is
⌈(v−θ)2ˡ⌉. The cut may be 0 or 2ˡ. If the same θ is used without reduction,
take indices modulo 2ˡ with the corresponding origin.

Let M(a,D,v,h,θ) sum over flagged stopped products with their multiplicities.
The contribution of each leaf is the product over i of the accumulated
refinement scalar times the integral on [0,1) of
max(1−2ˡ dist(x,center),0), using circle distance and that coordinate's
stopped level l. Start with every level-a product, scalar one.

1. **Forcing.** There exists one p ∈ [5/16,1/3] attaining I. For every n ≥ 100
   some valid θ gives, with h = ⌊N(p+1/2)⌋+1 and M = M(5,25,p,h,θ),
   both M N¹⁸ ≤ 10 A(n,p,h) and M N²⁴ ≤ 10 exp(28/3−NI).
2. **Covering.** For every n ≥ 100 and every 0 < v < 1 some valid θ gives
   M(7,100,v,⌈N(v+1/2)−4⌉,θ) N⁹⁹ ≤ 10 exp(28/3−NI).

These targets replace the first reader's eventual, all-shifts path estimates.
There is no uniqueness requirement or claim about sampling a common orbit.

## Independent interfaces

* **Leaf integral.** Each hat integrates to 2⁻ˡ. Refinement at the next mesh
  uses indices 2j, 2j−1, 2j+1 cyclically and scalars 1, 1/2, 1/2 respectively.
  Including the new integral gives conditional masses 1/2, 1/4, 1/4.
  For every parent level the pushforward of uniform centers is uniform.
  The sum of integrated flagged leaves equals the stopped mass under these
  transitions, including every repeated history.
* **Stopping.** Enlarge closed supports by ε. Count possible hits by intersection,
  certain hits by inclusion and active coordinates by contact with either endpoint.
  Stop if fewer than h are possible or at least h are certain. An undecided
  terminal node is unflagged. Earlier, flag precisely on strict excess of
  D(N 2⁻ˡ + log N) active coordinates. Otherwise refine all active factors.
  A frozen coordinate keeps its status and contributes no further refinement
  cost. Completing its hidden path must give the same total flagged mass,
  without an extra descendant multiplier.
* **Terminal comparison.** For interior forcing p and a perturbation p′
  by at most 8 N⁻¹⁰, compare the mass at each fixed k ≤ n multiplicatively
  with that at p, in both directions with factors exp(O(N⁻⁹)).
  Summation, if used, retains h computed from p, even for erosion.
* **Finite Fourier layer.** For finite coordinates with retained times tᵢ,
  levels lᵢ, integer cutoff K and row coefficients fᵢ, take a finite set of
  vectors with entries in [−K,K] vanishing when tᵢ > T. Their integer
  frequencies have magnitude ≥ exp(γNT), above the onset for Fourier decay
  C exp(−c√log|h|) of a measure on ℝ. Assume nonnegative parameters,
  ∑_{tᵢ≤T} lᵢ ≤ B√(NT), each row's absolute sum ≤ 2ˡⁱ |fᵢ(0)| and
  B log 2 + δ ≤ c√γ. The norm of the sum of coefficient products times the
  Fourier coefficient is ≤ C exp(−δ√(NT)) ∏ᵢ |fᵢ(0)|. Here T = d−1 in the
  application. No assertion that the actual leaves satisfy every premise.

Check changed weights, frozen branches, terminal inclusion, threshold rounding,
the original success probability, loss of relative factors and normalization.
Keep all previous conditional statements intact. These checks cannot by
themselves establish either summability hypothesis from Fourier decay.
