# Candidate S sharpness in Lean

`exists_discrepancy_sharpness` gives a single transcendental real for each positive, nondecreasing, divergent rate `G`. The real satisfies `SmoothBound` and the eventual lower bounds for ordinary irrationality exponent two. In both bases 2 and 16, its discrepancy tends to one, its normalized gap tends to infinity, and dividing that normalized gap by `G(N)` gives a sequence tending to zero. All three limits run along the full sequence of prefix lengths. [Lean module](../../NormalityChecker/Phase61DiscrepancySharpness.lean)

## Construction

The proof partitions dyadic shells of hexadecimal positions into equally sized cells, with a power of two many cells in each shell. The delayed evaluation of `G` makes the prefix estimates apply even to spikes beyond the cutoff that a short digit window can see. Each cell chooses a single digit 1. The same spikes occur at four times their hexadecimal positions in binary. Phase 18 supplies the finite sparsity estimate and Phase 60 supplies the divergence of the normalized gap from `SmoothBound`. [Phase 18 estimate](../../NormalityChecker/Phase18Synthetic.lean#L811) · [Phase 60 lower limit](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean#L284)

The independent choices carry Mathlib's infinite product measure. Conditioning on the cells outside a finite window leaves at most one configuration in a bad approximation event. With unrestricted denominators this uses the integer cross-product separation of rationals in a denominator shell. With smooth denominators it uses separation for one fixed denominator followed by a union bound over the possible prime exponent vectors. The resulting shell probabilities have a summable inverse-square majorant. Borel–Cantelli gives the eventual bounds, and atomlessness excludes the countable algebraic reals.

The module formalizes the requested ordinary exponent predicate. The matching lower bound on the irrationality exponent follows from Dirichlet's theorem for the transcendental witness. The optional two-sided finite-prime inequality and a separate Lean declaration of Dirichlet's theorem are outside this module.

## Hail verification

The build ran in `~/phase38-full-gate` at repository commit `dc66de084ebdd7c1cdebc60345387cb59e72e637`, with Lean 4.36.0 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

- The local and Hail copies each have 1,341 lines and 64,651 bytes. Both have SHA-256 `260b00cd018ac8f0d2aa8f00db8ded16fcb823b6efa84829ba3dfac1904e35fd`.
- `lake build NormalityChecker.Phase61DiscrepancySharpness` passed in 8.79 seconds wall time, with zero warnings or errors. Lake reported 6.9 seconds for this module.
- `lake env leanchecker NormalityChecker.Phase61DiscrepancySharpness` exited 0 in 7.15 seconds.
- `lake env lean` on a temporary import and axiom audit exited 0 in 4.43 seconds.
- The source scan found zero occurrences of the forbidden tokens `sorry`, `sorryAx`, `admit`, `axiom`, `unsafe`, `native_decide`, `implemented_by`, and `trustCompiler`.

The audit covers the entire public declaration list. `ordinaryIrrationalityExponentTwo` is a definition and the other two declarations are theorems.

```text
'NormalityChecker.Phase61DiscrepancySharpness.ordinaryIrrationalityExponentTwo' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase61DiscrepancySharpness.sparseValue_discrepancy_sharpness' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase61DiscrepancySharpness.exists_discrepancy_sharpness' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
```
