# Phase 58 W3-Lean-SaturationEndpoint review · Grok 4.7 xhigh

**Verdict: Accept.**

Audited, read-only: `NormalityChecker/Phase58SaturationEndpoint.lean`, `notes/phase58/w3-lean-saturation-sol.md`, and the Phase 57 interface in `NormalityChecker/Phase57QuadraticFamily.lean`. This file is the only write. No Lean file was edited. Nothing was committed.

No Critical, Major, Minor, or Nit findings. Cross-provider AI review is not independent human peer review.

## Hash and forbidden tokens

Local bytes and the Hail copy `~/phase38-full-gate/NormalityChecker/Phase58SaturationEndpoint.lean` are the same file: 111314 bytes, SHA-256 `e1bcfc18f89885b8106b4488f9479fc541165294e89f464032137f5c0628137d`. That is the digest recorded in the solution note. The file is CRLF (2100 line breaks). A scan of those bytes found zero occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by`, and `unsafe`, including as substrings. There is no `set_option`, linter suppression, or `Ridout` token in the module.

## Hail build, `leanchecker`, and axioms

Hail Lean is 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, toolchain `leanprover/lean4:v4.36.0`, with `PATH` prefixed by `$HOME/.elan/bin`. The tree is `~/phase38-full-gate`. Before the build, only these three artifacts of this module were removed:

- `.lake/build/lib/lean/NormalityChecker/Phase58SaturationEndpoint.olean`
- `.lake/build/lib/lean/NormalityChecker/Phase58SaturationEndpoint.ilean`
- `.lake/build/ir/NormalityChecker/Phase58SaturationEndpoint.c`

`.lake` was not reset. The build log names a single rebuilt module, `NormalityChecker.Phase58SaturationEndpoint` (7.7s inside the job). Timings are from `/usr/bin/time -p`.

| Check | Result | Real / user / sys seconds |
|---|---|---|
| `lake build NormalityChecker.Phase58SaturationEndpoint` | Exit 0. Log is the success line and one `Built` line. No `warning` line and no `error` line. | `9.40 / 42.03 / 2.07` |
| `lake env leanchecker NormalityChecker.Phase58SaturationEndpoint` | Exit 0. No diagnostic text. | `6.11 / 2.69 / 3.45` |
| `lake env lean --stdin` | Exit 0. `#print axioms` on all 29 public theorems and both public definitions. No lemma declarations exist in the module. No file was left in the repository root. | `2.68 / 1.62 / 1.38` |

The stdin script also printed the Phase 57 definitions and `#check` output for the excess theorems, so the third timing covers that elaboration as well as the axiom roster. Every one of the 31 declarations depends on exactly `[propext, Classical.choice, Quot.sound]`. `sorryAx` does not appear.

## The endpoint is the Phase 57 predicate

Lean prints `SaturationEndpoint` as the Phase 57 definition. For a coefficient stream \(a\), write \(r_j\) for `squareCoefficient a j` and

```math
\Lambda(N) = \sum_{j=1}^{N} |r_j - 2|.
```

`Saturated a` is \(\Lambda(N)/N \to 0\). `SaturationEndpoint a` is the implication that this forces

```math
(40\sqrt{3})^{-4/5}\, X^{3/5} \le \Lambda(2X)
```

for an unbounded set of cuts \(X\). The constant is Phase 57's `endpointConstant`. The module does not redeclare the predicate.

`saturationEndpoint_proved` concludes that predicate from the genuine binary conditions \(a_0 = 0\) and \(0 \le a_i \le 1\). `binary_saturationEndpoint` has an empty hypothesis list: for every real \(x\), the greedy stream `binaryCoefficient x` satisfies Phase 57's `SaturationEndpoint`.

The finite packing step proves the same shape with the larger constant \((36\sqrt{3})^{-4/5}\). Because the exponent \(-4/5\) is negative and \(36\sqrt{3} < 40\sqrt{3}\), that stronger lower bound specializes to `endpointConstant`. The exported predicate remains the original \(40\sqrt{3}\) form. The numerical room in the packing is visible in the source: squared defect \(19N/10\), heavy columns at most \(7N/4\), hence \(m\Lambda(2N) \ge 3N/20\) with \(m = 5\sqrt{D\sqrt{N}}\) and \(D = 3\sqrt{\Lambda(2N)}\), which closes at \(36\sqrt{3}\) and leaves slack under \(40\sqrt{3}\).

The analytic inputs that feed this step are the stated ones. Under saturation, \(\sqrt{1-t}\sum_j a_j t^j \to \sqrt{2}\), the exponential moments are \(\sqrt{2/d}\), and \(S(N)/\sqrt{N} \to \sqrt{8/\pi}\), which is `leadingConstant`. The circle argument puts the scaled reference in \(L^2\) by \(4\) and its scaled \(L^1\) norm under \(1/100\), then forces the Abel mean of squared column error above \(192/100\). An eventual squared-defect cap of \(19N/10\) contradicts that lower bound, so the cap \(19N/10\) holds on unbounded cuts. Those cuts, together with the eventual caps \(S(N) \le (8/5)\sqrt{N}\) and \(r_j \le \sqrt{N}\), are what the finite step consumes.

## Unconditional excess

`overshootConstant` is the Phase 57 constant

```math
K_0 = (40\sqrt{3})^{-4/5}\, 2^{-3/5} / (6\sqrt{8/\pi}).
```

Phase 57 already has \(1/480 < K_0\). The packing margin produces a strictly larger coefficient, `strengthenedOvershootConstant`. A value strictly between \(K_0\) and that larger coefficient absorbs a fixed binary shift and the padding to a multiple of the block length \(k\). The exported exact statements therefore sit at \(K_0\) and at \(K_0 k^{-9/10}\) themselves.

`QuadraticOvershoot x x'` says that every \(K < K_0\) has one unbounded sequence of cuts on which both the binary one-count of \(x\) and the binary zero-count of \(x'\) exceed \(\sqrt{8N/\pi} + K N^{1/10}\), and that for every \(k \ge 1\) and every \(K < K_0 k^{-9/10}\) the nonzero base-\(2^k\) count of \(x\) and the nonmaximal base-\(2^k\) count of \(x'\) each exceed their aligned main term on an unbounded set of cuts. The two binary orientations share cuts. The two aligned orientations are stated separately. `ExactQuadraticOvershoot` is the same pair of claims at \(K = K_0\) and at \(K = K_0 k^{-9/10}\).

Elaborated types:

| Theorem | Hypotheses in the type | Conclusion |
|---|---|---|
| `monic_quadratic_overshoot`, `monic_quadratic_exact_overshoot` | Irrational larger root, ordered roots, integer sum and product | `QuadraticOvershoot` or `ExactQuadraticOvershoot` |
| `dyadic_quadratic_overshoot`, `dyadic_quadratic_exact_overshoot` | Same, with sum and product scaled by \(2^r\) | Same two predicates |
| `irreducible_monic_*`, `irreducible_dyadic_*` | Irreducibility over \(\mathbb{Q}\), root ordering, the two root equations | Same two predicates |
| `sqrt_nonsquare_quadratic_*` | \(m \ge 2\) and \(m\) not a square | Overshoot of \(\sqrt{m}\) against \(-\sqrt{m}\) |
| `binary_one_over_480_of_overshoot` | `QuadraticOvershoot` | Common-cut excess of coefficient \(1/480\) |
| `aligned_one_over_480_of_overshoot` | `QuadraticOvershoot` and \(k > 0\) | Both aligned excesses at \((1/480) k^{-9/10}\) |
| `monic_quadratic_overshoot_of_endpoint`, `dyadic_quadratic_overshoot_of_endpoint` | The algebraic data, plus one `SaturationEndpoint` hypothesis on \(x\) or on \(2^r x\) | `QuadraticOvershoot` |

The two `*_of_endpoint` theorems are the isolated bridge. The family theorems discharge that bridge by `binary_saturationEndpoint`. Their types contain no `SaturationEndpoint` hypothesis and no `RidoutDyadic` hypothesis.

The seven closed witnesses are hypothesis-free. `concrete_radical_quadratic_overshoot` and `concrete_radical_quadratic_exact_overshoot` are the five conjunctions for \(\sqrt{2}\), \(\sqrt{3}\), \(\sqrt{5}\), \(\sqrt{8}\), and \(\sqrt{12}\), each paired with its negative. Non-square checks are the integer gaps \(1^2 < 2,3 < 2^2\), \(2^2 < 5,8 < 3^2\), and \(3^2 < 12 < 4^2\). `golden_ratio_quadratic_overshoot` and its exact form are \(\varphi = (1+\sqrt{5})/2\) against \(1-\varphi\). `negative_trace_quadratic_overshoot` and its exact form prove that both \(\varphi-6\) and \(-5-\varphi\) are negative and satisfy the corresponding overshoot predicate. The proof supplies trace \(-11\) and product \(29\) to the monic theorem, which is the Vieta data of \(X^2 + 11X + 29\).

These conclusions are frequent strict inequalities. They are not the proposition `True`, and the recorded axiom set does not include an axiom that could discharge them by assuming a contradiction. The dyadic statements are implications whose algebraic hypotheses are met by the monic witnesses at \(r = 0\), and the proof uses those hypotheses in the Phase 57 scaling argument.

## Findings

**Critical.** None.

**Major.** None.

**Minor.** None.

**Nit.** None.
