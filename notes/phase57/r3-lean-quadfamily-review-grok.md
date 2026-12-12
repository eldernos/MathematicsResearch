# R3-Lean-QuadFamily-Grok · Read-only Hail audit of the quadratic-family module

**Verdict: Accept.**

Audited [NormalityChecker/Phase57QuadraticFamily.lean](../../NormalityChecker/Phase57QuadraticFamily.lean) and [notes/phase57/w3-lean-quad-family-sol.md](w3-lean-quad-family-sol.md) against [NormalityChecker/SimpleNormalityKernel.lean](../../NormalityChecker/SimpleNormalityKernel.lean), [NormalityChecker/ClassicalDigitBounds.lean](../../NormalityChecker/ClassicalDigitBounds.lean), [notes/phase57/w1-b-quad-family-sol.md](w1-b-quad-family-sol.md), and the endpoint statement in [notes/phase54/w1-q-quadratic-sol.md](../phase54/w1-q-quadratic-sol.md) §2. The module is a kernel-verified formalization of the unconditional binary limsup and the base-4 leading bound, together with a conditional reduction of the \(N^{1/10}\) excess to one named interface. No Critical, Major, or Minor finding. One Nit is recorded below. This cross-provider AI review is not independent human peer review.

The audited Lean file was not modified. The only file written for this review is this note.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

1. **The module is outside the default library target.** `lakefile.toml` sets `defaultTargets = ["NormalityChecker"]`, and `NormalityChecker.lean` does not import `NormalityChecker.Phase57QuadraticFamily`. `Audit.lean` does not name it. The direct target `lake build NormalityChecker.Phase57QuadraticFamily` and `lake env leanchecker NormalityChecker.Phase57QuadraticFamily` do replay the module. A bare `lake build`, the README theorem index, and a whole-library axiom pass do not.

## 1. Source identity and forbidden tokens

| Check | Result |
| --- | --- |
| Local SHA-256 | `16e3d58f0fbded06d0b3b3c3a1df2388a90f9fea86ddcb17437ac6060ba75d69` |
| Hail SHA-256, `~/phase38-full-gate/NormalityChecker/Phase57QuadraticFamily.lean` | same digest |
| Lines | `2067` on Hail, matching the note |
| `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by`, `unsafe` | zero occurrences on both copies |

The Hail tree is branch `phase56-final` at `b7123b76723c036204ee905e2da5aa63d40df88f`. The module is untracked there. The bytes are the bytes named in the note. Lean on Hail is `4.36.0`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.

## 2. Hail build, `leanchecker`, and axioms

The module artifacts under `.lake/build` were deleted and the target was built again, so the success line is a fresh elaboration of this source.

| Command | Result |
| --- | --- |
| `lake build NormalityChecker.Phase57QuadraticFamily` | exit 0, `Built NormalityChecker.Phase57QuadraticFamily (10s)`, `Build completed successfully`. Wall time `12.66 s`. The log contains no `warning:` line |
| `lake env leanchecker NormalityChecker.Phase57QuadraticFamily` | exit 0, no diagnostic output. Wall time `7.10 s` (user `3.30 s`, sys `3.81 s`) |
| `#print axioms` on the 37 public theorems, via `lake env lean --stdin` | exit 0. Each of the 37 names prints exactly `[propext, Classical.choice, Quot.sound]` |

The 37 names are the roster in the note, in that order, from `root_translate_positive` through `negative_trace_digit_bounds`. `sorryAx` does not appear. No project axiom appears. `Classical.choice` is the permitted choice axiom; it is reported for every one of these 37 theorems.

The note's own timers (`9.1 s` and `6.444 s`) are the same successful outcome on a warm cache. This replay did not try to reproduce those two numbers.

## 3. Indexing against the kernel and the paper

`wordAt` and `wordCount` are the kernel definitions: the length-`L` greedy word at shift `n` is \(\lfloor b^L \{b^n x\}\rfloor\), and `wordCount b L x v N` counts those words for \(n < N\). `binaryCoefficient y 0 = 0` and `binaryCoefficient y (n+1) = wordAt 2 1 y n`. `binaryOnes a N` sums \(a(1)+\cdots+a(N)\). The theorem `binaryOnes_eq_one_count` is the equality of that sum with `wordCount 2 1 x 1 N`. These are the first \(N\) fractional bits. The same count is \(S(N)\) in the paper, where bit positions start at \(1\).

`squareCoefficient a k` is the ordered convolution, diagonal included. With \(a(0)=0\) it is the paper's \(r_k\). `intervalDefect a l u` sums \(|r_{n+1}-2|\) over \(n \in [l,u)\), which is the paper's \(\Lambda_I\) on the integer interval \((l,u]\). In particular `intervalDefect a 0 N` is \(\Lambda(N)\) for columns \(1\) through \(N\). Column \(1\) is empty, so the sum is at least \(2\). That is the "empty first column" used in the phase 57 write-up of the endpoint. `binaryPairs a N` is the same range of \(r_k\), hence \(V(N)\).

`quadraticCarry a (-B) (-C)` is the paper's carry: the value at \(0\) is \(C\), and the step is \(T_{n}=2T_{n-1}-r_n-Ba_n\). `positiveCarry_bounds` is \(1 \le T_n \le S(n)+B+2\), including the initial cut. `carryAllowance` is \(A_B(N)=(8+2B)S(N)+2B+5\). `interval_carry_stability` is the interval inequality \(\Lambda_I \le 3(V_I-2|I|)+2A_B(N)\). `pairMass_le_abel_envelope` and `pairDefect_le_envelope` are the two halves of the paper's display (4), with the quarter-circle identity \(c^2 \cdot \pi/4 = 2\) coming from `leadingConstant ^ 2 = 8/π`.

The constant definitions match the paper:

- `leadingConstant` \(= \sqrt{8/\pi}\).
- `endpointConstant` \(= (40\sqrt{3})^{-4/5}\).
- `overshootConstant` \(= \gamma/(6c)\) with \(\gamma = (40\sqrt{3})^{-4/5}\,2^{-3/5}\).

`overshootConstant_gt_one_over_480` is the rational comparison \(K_0 > 1/480\). It uses \(40\sqrt{3} < 70\), \((40\sqrt{3})^{4/5} < 30\), \(2^{3/5} < 8/5\), and \(c < 5/3\). The last bound follows from \(c < 8/5\), and \(c < 8/5\) is `Real.pi_gt_d2`, which is the Mathlib theorem \(3.14 < \pi\). Since \(25/8 = 3.125 < 3.14\), this is enough for \(\sqrt{8/\pi} < 8/5\). The proof is not a floating comparison.

`root_translate_positive` is the floor translation for an irrational real root of \(X^2-sX+p\), with no sign hypothesis on \(x\) or on \(s\). It produces \(y=\{x\}\in(0,1)\), integers \(B=2\lfloor x\rfloor-s\) and \(C=-f(\lfloor x\rfloor)\), and the relations \(0<B\), \(0<C\), \(C\le B\), and \(y^2+By=C\). The excluded nonpositive cases are \(B=-1\) and \(B=0\), both impossible for an integer value of \(y(y+B)\). Negative roots use the same fractional bits as their fractional parts. `trace_fract` and `trace_digit_complement` give \(\{x'\}=1-\{x\}\) and digit sum \(b-1\) whenever \(x+x'\) is an integer and \(x\) is irrational. In base \(2\), `binaryCount_trace_complement` is \(C_1(N;x,2)=C_0(N;x',2)\) at every \(N\).

`defect_dyadic_shift` is the paper's prefix deletion: through length \(2r+N\),

\[
\Lambda_x(2r+N) \le \Lambda_{2^r x}(N) + 4r + 2r\, S_x(2r+N).
\]

`binary_count_dyadic_shift` is the exact digit cut \(C_d(r+N;x,2)=C_d(r;x,2)+C_d(N;2^r x,2)\). Both identities use `shift`, so they hold for negative \(x\).

## 4. What `QuadraticDigitBounds` proves

The definition is three conjuncts:

- for every \(c < \sqrt{8/\pi}\), one and the same unbounded set of \(N\) satisfies both \(c\sqrt{N} <\) `wordCount 2 1 x 1 N` and \(c\sqrt{N} <\) `wordCount 2 1 x' 0 N`;
- unboundedly many \(N\) satisfy \(((\sqrt{8/\pi}+17/200)/\sqrt{2})\sqrt{N} <\) `nonzeroCount 4 x N`;
- unboundedly many \(N\) satisfy the same lower bound for `nonmaxCount 4 x' N`.

`irreducible_monic_quadratic_digit_bounds` and `dyadic_quadratic_digit_bounds` prove this package. Their proofs call `monic_binary_leading_frequently` or `dyadic_binary_leading_frequently`, then the two base-4 theorems. None of those four theorems takes `SaturationEndpoint`. `RidoutGap` is not used. The pair-mass input of `binaryOnes_sqrt_eight_pi_of_pairs` is proved inside `quad_ones_leading_frequently` from the carry inequality and the false square-root envelope. The strict inequality at a prescribed \(c\) is obtained by placing an intermediate coefficient between \(c\) and \(\sqrt{8/\pi}\); the imported theorem supplies a non-strict comparison at that intermediate value.

The base-4 coefficient is the one in the theorem, \(17/200\), and it is stronger than \(1/12\). `base4_coefficient_strict` is the comparison of those two additives. The contradiction itself is `base4_frequently_of_defect_bound`. Assuming the nonzero count stays at most \((c+17/200)\sqrt{N}/\sqrt{2}\), the block identities give \(S(2N)+U(N)\le (c+17/200)\sqrt{2N}\). The parity theorem is the paper's display (9),

\[
\Lambda(2N) \ge 2N - 2P - US(2N) + U^2/2,
\]

and the envelope supplies \(\Lambda(2N)/ (2N) \le 6cd+3d^2+1/200\). The losses \(1/1000\) from sampling even lengths and \(1/200\) from the digit-\(3\) mass are inside the proved numerical inequality

\[
6c\cdot\frac{17}{200} + 3\left(\frac{17}{200}\right)^2 + \frac{1}{100} + \left(\frac{17}{200}+\frac{1}{1000}\right)\left(c+\frac{17}{200}\right) < 1
\]

whenever \(c<8/5\). At the majorant \(c=8/5\) the left side equals \(198517/200000\). The kernel proof is `linarith` from `leadingConstant < 8/5`, so the strict gap is part of the formal proof.

For an integral trace the two base-4 counts are the same function of \(N\). `nonmaxCount_eq_nonzeroCount_neg` identifies departures from \(3\) for \(x'\) with nonzero digits of \(-x'\), and \(-x'=x-s\) has the same greedy expansion as \(x\). The monic sentence in the note, one unbounded set of \(N\) serving both base-4 inequalities, is this identification together with either frequently quantifier. The dyadic theorem states the same `QuadraticDigitBounds` package. Its proof moves the quadratic constraint from \(2^r x\) back to \(x\) by `defect_dyadic_shift`; an odd \(r\) changes the later block alignment and is absorbed as the \(O_r(S(N))\) error, which is \(o(N)\) under the square-root envelope.

## 5. The three concrete theorems

Each concrete theorem is a closed application of `dyadic_quadratic_digit_bounds` at \(r=0\). The hypotheses that the general theorem leaves open are discharged in the file.

`concrete_radical_digit_bounds` is five applications of `sqrt_nonsquare_digit_bounds`. For \(m\in\{2,3,5,8,12\}\) the file proves \(k^2 < m < (k+1)^2\) by `decide`, with \(k\in\{1,1,2,2,3\}\), and concludes that \(m\) is not a square. `irrational_sqrt_natCast_iff` gives the irrationality of \(\sqrt{m}\). The equation is \(X^2-m=0\), hence Vieta sum \(0\) and product \(-m\), with the negative root \(-\sqrt{m}\). The nonsquarefree values \(8\) and \(12\) are included on the same path. Leading coefficient \(2^0=1\) is the monic case.

`golden_ratio_digit_bounds` uses \(\varphi=(1+\sqrt{5})/2\). The file proves that \(\sqrt{5}\) is irrational, that \(1<\varphi<2\), and that \(\varphi^2-\varphi-1=0\). The ordered pair is \(\varphi > 1-\varphi\), with integer trace \(1\) and product \(-1\). Both polynomial equations are closed by `nlinarith` from that quadratic relation.

`negative_trace_digit_bounds` is the ordered pair \(\varphi-6 > -5-\varphi\), both negative, for \(X^2+11X+29\). From \(1<\varphi<2\) one has \(\varphi-6\in(-5,-4)\) and \(-5-\varphi\in(-7,-6)\). The trace is \(-11\) and the product is \(29\). Substituting \(\varphi^2=\varphi+1\) turns both root equations into \(\varphi^2-\varphi-1=0\). Irrationality of the larger root is irrationality of \(\varphi\). The floor translation of that larger root is \(\lfloor\varphi-6\rfloor=-5\), \(B=2(-5)-(-11)=1\), and \(C=1\), which is the pair \((B,C)=(1,1)\) in the phase 57 note. The digit theorem does not add a second binary convention for a negative value: `monic_binary_leading_frequently` counts `wordCount` of the roots, and those counts are the counts of the fractional parts.

None of the three proofs assumes `Irreducible` as an undischarged hypothesis, and none mentions `SaturationEndpoint`.

## 6. `SaturationEndpoint` and the excess theorems

`Saturated a` is \(\Lambda(N)=o(N)\). `SaturationEndpoint a` is the implication

\[
\Lambda(N)=o(N) \Rightarrow \exists^\infty X,\ (40\sqrt{3})^{-4/5} X^{3/5} \le \Lambda(2X),
\]

with \(\Lambda(2X)=\) `intervalDefect a 0 (2*X)`. That is the phase 57 statement of the phase 54 endpoint (4), for columns \(1\) through \(2X\). The factor, the exponent, the doubling of the length, and the saturation hypothesis all agree. The predicate is an interface. Its paper proof remains in the phase 54 and phase 57 notes. It is not assumed by `QuadraticDigitBounds`.

The implication is the hypothesis the reduction needs. `defect_from_overshoot_envelope` shows that an envelope \(S(N)\le c\sqrt{N}+KN^{1/10}\) already forces saturation, with the paper's error shape \(6cK\,N^{3/5}+H\sqrt{N}\) and

\[
H=6cM+3(K+M)^2+2(8+2B)(c+K+M)+4B+10.
\]

`quad_ones_excess_of_saturation_endpoint` then compares that upper bound at length \(2X\) with the endpoint. The identity \((2X)^{3/5}=2^{3/5}X^{3/5}\) makes every \(K<K_0\) contradictory. If a support failed saturation, it could not obey the envelope, and the excess statement would already hold. The implication form does not create a vacuous excess theorem.

The note separates these layers in the opening evidence paragraph and again in the roster: the square-root limsup and the base-4 bound are unconditional, and `quad_ones_excess_of_saturation_endpoint`, `monic_binary_excess_of_saturation_endpoint`, and `dyadic_binary_excess_of_saturation_endpoint` are the checked reduction to `SaturationEndpoint`. That description matches the file.

## 7. Scope of the verdict

The unconditional statements `QuadraticDigitBounds` records are proved for every irreducible monic integer quadratic with two real roots, for every irrational pair with leading coefficient \(2^r\), and for the five radicals, the golden ratio, and \(X^2+11X+29\). The \(N^{1/10}\) excess remains exactly the phase 54 endpoint, named and unused by those unconditional theorems. The Nit above is about library wiring, and it does not affect the kernel replay of this module.
