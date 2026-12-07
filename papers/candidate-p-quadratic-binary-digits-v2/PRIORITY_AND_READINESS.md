# Candidate P v2 · Priority and readiness

Internal draft, 6 December 2026. The Phase 51 literature audit and cross-provider review covered the first manuscript. The Phase 54 update uses the [convolution certificate](../../notes/phase54/w2-ex-q-conv-astra.md), [saturation argument](../../notes/phase54/w1-q-quadratic-sol.md) and [Lean receipt](../../notes/phase54/w3-lean-formalization-sol.md). The v2 candidate is unregistered in `papers/manifest.toml` and has not been submitted externally. Cross-provider AI review is not independent human peer review.

## 1. Prior and adjacent work versus new content

| Source | Relation | Status of the claim in this draft |
|---|---|---|
| Ridout (1957), *Mathematika* 4 | Rational approximation to algebraic numbers | External input; used only for gap spacing between ones |
| Bailey–Borwein–Crandall–Pomerance (2004), *J. Théor. Nombres Bordeaux* 16 | Number of ones of an algebraic number of degree *D* is ≫ *N*<sup>1/*D*</sup> (Thm 7.1) | Prior art: the exponent. Not re-read |
| Rivoal (2008), *J. Aust. Math. Soc.* 85 | Bits-counting function; sharper constants for square roots | Prior art. Not re-read |
| Kaneko (2010), (2012) | Digit changes under divisibility hypotheses; base-*b* changes, the 1/√5 example | Prior art for digit *changes*, not counts; Kaneko 2010 bibliographic data and Kaneko 2012 pp. 148–149 constants 1/√2 and 1/(6√2) confirmed during cross-provider review |
| Bugeaud (2012), §8.3 | Ones of algebraic numbers via Ridout; Theorem E.8 | Prior art for the dyadic Ridout form (explicit Ridout refinement after Thm. 8.5) |
| Vandehey (2018), *Integers* 18, A30 (arXiv:1711.01722) | √2 ones: liminf ≥ √2·√*N*, limsup ≥ 2/√(2√2−1)·√*N* | Prior art (published reference *Integers* 18, A30 confirmed during cross-provider review) |
| Dubickas (2019), *Appl. Anal. Discrete Math.* 13 | Restricted sumset size, binary expansion of √*d* | Closest prior art; the ordered-pair count and convolution mechanism follow it |
| Moser (1960); Güntürk–Nathanson (2006); Yu (2009, 2015) | Finite additive bases (extremal convolution problems) | Adjacent: methods for difference kernels and the Abel density (Moser title/DOI and Yu 2015 DOI confirmed during cross-provider review) |
| Matolcsi–Vinuesa (2010); Cloninger–Steinerberger (2017); Barnard–Steinerberger (2020) | Autoconvolution constants | Adjacent constants, not β<sub>*D*</sub> (Matolcsi–Vinuesa pp. 439–447.e2 and Barnard–Steinerberger DOI `10.1016/j.jnt.2019.07.001` confirmed during cross-provider review) |
| Liam Kruer and Jensen Kohlmeyer (Hexagon preprint `hexagon:2611.00761v1`; **a Hexagon identifier, not an arXiv ID**) | *A uniform square-root lower bound for non-unique sums and a resolution of Erdős problem 14* | Verified against the Hexagon primary manuscript during cross-provider review; compatible with the *o*(*N*) rigidity statement |
| Adamczewski–Bugeaud (2007); Bugeaud–Evertse (2008) | Complexity of algebraic numbers | Context only |

The new content claimed (every item needs a specialist's check):

1. The interval theorem (Theorem D and Proposition 8.1): ordered *D*-tuples summing into (*u*, *v*] number ≥ κ(*v*−*u*) − *o*(*N*) uniformly and without a sparsity assumption, for real algebraic numbers of degree *D*, with κ computed from carries modulo *A*·*D*! (both nonnegative base-*b* and signed unit-residue cases).
2. The reduction of liminf and limsup digit counts to β<sub>*D*</sub> and the transfer inequalities liminf ≥ (κβ<sub>*D*</sub>)<sup>1/*D*</sup>, limsup ≥ κ<sup>1/*D*</sup>/Γ(1+1/*D*).
3. The 406-row certificate β₂ > 117/100 and higher-order bounds β₃ > 231/200, β₄ ≥ β₂ and βₕ > 5667/5000 for each *h* ≥ 5. The strict quadratic liminf exceeds √(117/50) using Ridout and the weak-limit transfer.
4. Abel optimality in restricted classes and the *D* ≥ 3 obstruction.
5. The complement carry identity, the conditional rigidity theorem at Λ = √(8/π), the base-*b* departures and the 1/√5 and ternary-pair bounds.
6. The kernel-verified A16 atomic and eventual interval transfer. For the actual digits, Ridout and discretization of a minimizing measure give the strict liminf at √(1118609/500000).
7. The endpoint defect exponent 3/5 and localized norm deviations, conditional on saturation of a genuine support.
8. The kernel-verified universal base-four digit disjunction for (*x*, 9*x*), including the √2 and φ instances.

Priority for these claims is open. The earlier additive-basis comparisons rely in part on secondary accounts.

## 2. Outstanding human and release checks

- Obtain independent human specialist review of the interval theorem, signed extension, weak-limit transfer, shell certificates, saturation proof, norm localization and base-four recurrence argument.
- Check the primary bibliography and theorem conventions. For the adjacent finite-basis literature, obtain and read Yu (2015), Yu (2009), Habsieger (2014) and Alzahrani (2016) through a library.
- Complete MathSciNet and zbMATH citation-forward searches for the digit-count results, convolution estimates and adjacent additive-basis results. The v1 web-indexed search was bounded.
- Pin the verified Lean source to a release commit. The [verification record](VERIFICATION.md) identifies the Phase 54 module by its source hash. The earlier manuscript review applied to v1. No human specialist has reviewed v2.

## 3. Scope reminder

The results are lower bounds on binary digit counts of single algebraic numbers on the scale *N*<sup>1/*D*</sup>, with ineffective thresholds. They give no positive lower frequency, no normality or disjunctivity, and no exclusion of *C<sub>e</sub>* = *O*(*N*<sup>1/*D*</sup>) for an actual number. Finite digit statistics are finite measurements only.

## 4. Possible venue (suggestion only)

A number-theory venue that publishes on digit expansions of algebraic numbers (for example *Acta Arithmetica*, *Integers*, *J. Number Theory* or *Uniform Distribution Theory*) after the human gates above. The decision belongs to the repository owner.
