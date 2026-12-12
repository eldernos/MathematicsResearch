# Priority and readiness — Candidate P (unreleased candidate)

Drafted 5 December 2026 (Phase 51, Track P). **No MathSciNet or zbMATH search was performed.** The only literature checks are web searches and the notes `notes/phase51/w1-a1-…`, `w1-a2-…`, `w2-exchange-…`, whose statements were cross-provider reviewed. **Cross-provider AI review is not independent human peer review.** Nothing here has been submitted anywhere.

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
3. The rational certificates β₂ > 110369/100000, β₃ > 1107/1000, β<sub>*D*</sub> > 223/200 (*D* ≥ 4), and the resulting constants 1.485725, 1.49195, 1.91255 (previous repository constant `GF-461` for monic quadratics ≈ 1.4277; Vandehey/Dubickas published constant for ones of √2 is √2).
4. Abel optimality in restricted classes and the *D* ≥ 3 obstruction.
5. The complement carry identity, the conditional rigidity theorem at Λ = √(8/π), the base-*b* departures and the 1/√5 and ternary-pair bounds.
6. The conditional Lean theorems under `RidoutDyadic` (Kernel-verified).

Any of items 1–5 may be known to specialists in the finite-additive-bases or digit-expansion literature; the author of this draft cannot rule that out.

## 2. Readiness

| Gate | State |
|---|---|
| Manuscript text | Written, compiled on Hail (`paper.pdf`), revised after cross-provider review |
| Exact check script | Passes, byte-identical under both flags (`VERIFICATION.md`) |
| Lean | Conditional theorems kernel-verified per Wave II receipt & Phase 51 Hail gate |
| Cross-provider review of this manuscript | Completed by `R3-Paper-Astra` ([`notes/phase51/r3-paper-review-astra.md`](../../notes/phase51/r3-paper-review-astra.md), Verdict: `Revise`; all 10 findings repaired). Not independent human peer review |
| Human specialist reading | **Outstanding** |
| MathSciNet / zbMATH search | **Not done** |
| Bibliography | Primary bibliographic checks on Kaneko 2010/2012, Vandehey 2018, Moser 1960, Yu 2015, Matolcsi–Vinuesa, Cloninger–Steinerberger, Barnard–Steinerberger, and Kruer–Kohlmeyer completed during cross-provider review; full human specialist verification against originals still outstanding |
| Registry | Registered under `GF-461` (Phase 50) and `GF-466`, `GF-467` (Phase 51). `papers/manifest.toml` and `papers/SHA256SUMS` untouched |
| Benchmarks | None change. `BC-01`–`BC-07` stay Open |

Human gates before release: a human number theorist reads the interval theorem, signed extension and weak-limit transfer; MathSciNet and zbMATH searches for the items in §1; human verification of primary bibliography entries; Lean commit pinned at release.

## 3. Scope reminder

The results are lower bounds on binary digit counts of single algebraic numbers on the scale *N*<sup>1/*D*</sup>, with ineffective thresholds. They give no positive lower frequency, no normality or disjunctivity, and no exclusion of *C<sub>e</sub>* = *O*(*N*<sup>1/*D*</sup>) for an actual number. Finite digit statistics are finite measurements only.

## 4. Possible venue (suggestion only)

A number-theory venue that publishes on digit expansions of algebraic numbers (for example *Acta Arithmetica*, *Integers*, *J. Number Theory* or *Uniform Distribution Theory*) after the human gates above. The decision belongs to the repository owner.
