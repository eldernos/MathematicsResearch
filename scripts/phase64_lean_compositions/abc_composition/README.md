# Closing the Phase 59 rational *abc* premise with OpenAI's released proof

[`Phase64AbcComposition.lean`](Phase64AbcComposition.lean) proves `Phase59C1.RationalABC`, the explicit premise of 13 theorems in [`NormalityChecker/Phase59AbcRadicals.lean`](../../../NormalityChecker/Phase59AbcRadicals.lean). The proof uses `OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` from [openai/math at `0a7d702b`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean). The driver then restates all 13 theorems without the premise. One instance of the restated results: for every base *b* ≥ 2 and every positive nonsquare *d*, with *q* = *b*<sup>*m*</sup>, *P* = ⌊*q*√*d*⌋ and *D* = *dq*² − *P*²,

```math
\frac{\log \mathrm{rad}(P)}{\log q} \to 1, \qquad \frac{\log \mathrm{rad}(D)}{\log q} \to 1 \qquad (m \to \infty).
```

**Evidence label: `External input`.** The proof is OpenAI's. Their `formalization.yaml` records review status `unchecked`. [Andrew Sutherland's independent checks](https://math.mit.edu/~drew/abc/) report that the ClassicalABC challenge, which contains this declaration, passes every check. On Hail, the 507-module import closure compiled from source, the three top-level modules (`OAI.NumberTheory.ABC.Main`, `NormalityChecker.Phase59AbcRadicals`, and `Phase64AbcComposition`) passed standalone `leanchecker` replay, and a separate per-module sweep passed 506 of 507 modules (`OAI.NumberTheory.ABC.Polar` exceeded available memory under `leanchecker`). Paths passed to the runner must not contain spaces or Make-special characters. This is not human peer review of OpenAI's argument.

## Bridge

The external statement is

```lean
theorem abc.variants.lt_constant_mul (ε : ℝ) (hε : 0 < ε) : ∃ K,
    ∀ (a b c : ℕ), 0 < a → 0 < b → 0 < c → ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    c < K * (radical <| a * b * c : ℝ)^(1 + ε)
```

It gives no sign for `K`. The bridge `rationalABC` uses `max 1 K`. It derives `0 < a + b` and builds the pairwise coprimality of `{a, b, a + b}` from `Nat.Coprime a b` (`pairwise_coprime_triple`, also for `a = b = 1`). It weakens the strict inequality to the local non-strict one (`bound_mono`). `OAI.NumberTheory.ABC.radical` and `Phase59C1.rad` are both `n.primeFactors.prod id`, so `rad_eq_radical` is `rfl`. The driver also proves `Phase59C1.RationalABC ↔ OAI.NumberTheory.ABC.Conjecture`, OpenAI's own predicate in `ABC/Basic.lean`.

## Port

The Phase 59 module compiles unchanged under Lean 4.34.1 and Mathlib `d13f23b7` with `-DwarningAsError=true`, so there is no port diff. Byte-identical source: SHA-256 `e76b5a15…053ce`, the git blob recorded in GF-519.

## Replay

On Linux, run

```bash
bash scripts/phase64_lean_compositions/abc_composition/run_composition.sh \
  WORK_DIR /path/to/openai-math /path/to/built/.lake/packages [/path/to/MathematicsResearch]
```

The second argument is a checkout of openai/math at `0a7d702ba75db81ba09de7600adeefcd637588c1`. Only `lean/` is read, so a sparse checkout of `lean/` suffices. The third argument is a `.lake/packages` directory holding a built Lean 4.34.1 Mathlib stack at `d13f23b723b8a846827a245b89c10fc7d3f11612`. The built Krisman checkout from the [Phase 61 compositions](../../phase61_lean_compositions/README.md) qualifies. Its batteries, aesop, Qq, plausible, proofwidgets, importGraph, LeanSearchClient and Cli pins equal those in OpenAI's `lake-manifest.json`.

The runner compiles the 507 repository modules in the import closure of `OAI.NumberTheory.ABC.Main` from source with `lean -DautoImplicit=false`. That closure uses only Mathlib, not the other 34 of OpenAI's 35 Lake requirements or their compatibility patches. The runner then compiles the Phase 59 module and the driver, checks every `#print axioms` report, and runs `leanchecker` on the three top modules. All checkouts are read in place and never written. Use an LF checkout of this repository: a CRLF Windows copy compiles too but has a different source hash.
