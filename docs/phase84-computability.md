# Phase 84 · Can the partition be computed?

[Dispatch](phase84-dispatch.md) · [Single-selector extraction](../notes/phase81/Selector/README.md#7-extraction-rates-and-effectiveness) · [Permutation law](../notes/phase81/Partitions/README.md#1-definitions-and-quantifier-order) · [Nonlinear concentration](../notes/phase82/Nonlinear/README.md#L293)

**Open at dispatch.** Reconstruct this argument independently. The goal is one algorithm returning the label of each positive odd index, not a separate finite witness for each requested accuracy. A finite search may be impractical and still give computability.

## Targets in order

1. Obtain a computable partition with all classes infinite and uniformly of density zero for which every bounded nonconstant integer pattern gives a ternary normal number. Include all nonempty proper binary unions, chosen after the partition.
2. Use one partition for all integer bases. Start with the background {0}. Then allow a prescribed uniformly computable list or certified effective compact covers with a schedule that pays their entropy. Keep each additional assertion separate.
3. Test all polynomials over the fixed field ℚ(ln 2) on the attainable affine spaces of LS-31. Attempt the rational-function extension, algebraic independence by descent, and a computably described path family. A computable partition does not make arbitrary path sums computable. Exhibit one computable path and one resulting irrational if supported.
4. Separate an effective modulus of the centered averages, a modulus for a fixed separated stratum and a rate for final digit frequencies. An algorithm returning labels is already a substantive result. Neither a feasible complexity bound nor a rate uniform over every nonconstant pattern follows.

The field containing every computable real is a counterexample to an unrestricted choice of ground field, by [Phase 83 Fields](../notes/phase83/Fields/README.md). There is no effective enumeration of all computable reals with uniform evaluation. Avoid this by fixing a specific effectively presented field. Include the diagonal compact-background obstruction [BA-315](barriers.md#ba-315).

## A deterministic finite search

Use the exact LS-29 construction with *N* = 3ʳ, *K* = max(3,⌊*r*/4⌋) and width *w* = max(1,⌊*K*/3⌋). Preserve the special index 1, deterministic remainders and shell endpoints. Use arbitrary canonical permutations at early stages where the safe inequalities fail. Check early schedules against the concrete Lean hypotheses separately.

At stage *r*, freeze all earlier permutations. A candidate is a complete tuple of bijections for the current shell only. Truncate at the upper cut so no phase being tested uses a later shell. For an observation *n*, test the centered value

~~~math
Z_n-\mathbb E[Z_n\mid\mathcal F_{l_n}],
~~~

where *Zₙ* is the actual truncated exponential for a **deterministic** finite pattern restriction. Compute the conditional mean by averaging finite completions given the history through the lower cut. The history reveals entire blocks whose first slot has appeared. Even for a candidate fixed by search the mean uses the original auxiliary uniform law on unrevealed blocks. It is not the conditional expectation under a point mass on the chosen candidate.

- Enumerate tests by increasing finite stages. Include every fixed base, nonzero frequency, dimension, coefficient height and polynomial eventually and thereafter. For instance take *b*, |*h*|, *d*, *H* at most *r* and the first *r* polynomial templates of compatible arity. The initial linear proof may set *d* = 1. Enumerate every restriction to the active labels, including any that temporarily look constant. Bound the number by (2*r*+1) raised to *r w* per template. Never enumerate infinite patterns.
- For each candidate take the maximum modulus of the centered partial sums divided by *N*, over all retained prefixes and stage tests. The agent must demonstrate that the score is a uniformly computable real on each finite list. Locate shell edges by integer comparisons, not rounding logarithms. Use certified intervals for phases. Avoid tests for exact transcendental equality.
- Use a deterministic additive 1/*r* approximate minimizer, for example by evaluating every score to error ≤ 1/(4*r*) and selecting the least index with minimum rational approximation. A stage must terminate even if no candidate meets the intended asymptotic bound. Do not wait forever for a strict test at an early stage.
- Fix the chosen current permutations permanently before proceeding. Prove that computing the finitely many stages through any given slot returns a unique label independent of later queries. Derive count bounds from block structure, not from random concentration.

## What must be proved about earlier history

Check whether the Azuma argument of LS-29 and LS-31 gives the following probability bound **for every fixed prior history**. Work on the remaining finite shell product, retaining entire blocks. Prove conditional centering and measurability again on each progression. Do not substitute an adaptively chosen pattern into a single-test probability calculation.

For the zero background, tolerances 1/*r* and the finite tests above, a target bound is

~~~math
\Pr(\text{some centered prefix error exceeds }N/r)
\le \exp\left(O(r^2\log r)-c\,3^r/r^3\right).
~~~

Recompute the exact finite prefactor from the number of active restrictions, frequencies, bases, dimensions, polynomial templates, signs and prefixes. Use *K* ≤ *r*/4 only when valid. Verify the step-8*K* filtration for every tested base, including whether empty prefixes, widths, very large *b* or partial shells change the constants. A bound tending to zero uniformly in the frozen past yields a candidate for every late shell. Approximate minimization should then force centered error at most 2/*r*. An unconditional probability-one theorem alone does not justify this step.

For compact covers do not reuse tolerance 1/*r* if the entropy charge is too large. Use a justified computable tolerance or the fixed-tolerance diagonal argument. Distinguish effective choice from a proof that some schedule exists.

## Return to the actual number

- Reinsert the conditional means using the [moving-block estimate](../notes/phase81/Selector/README.md#3-common-moving-block-lemma). Recheck early discarded positions, tails, the upper cut, finite populations and all prefixes in the last incomplete shell. For each fixed bounded nonconstant pattern pick a fixed witnessing pair of labels. Do not claim uniformity across late disagreement pairs.
- For the nonlinear test use the [frozen-slope estimates](../notes/phase82/Nonlinear/README.md#2-exact-intercept-and-frozen-slope-b2-paper-proof). Apply derivative separation **after** selection. The search must not decide a property of an unknown future sum. Prove that an effectively enumerated family over ℚ(ln 2) has computable evaluations. Test coefficients with negative signs, a zero coefficient and division. Use a certified enumeration of nonzero denominators or proved total regularizations. Do not rely on decidable equality for arbitrary computable reals.
- Reapply least-degree descent only if the deterministic regular-point theorem holds for every required polynomial on that same partition. Explain why no appeal to a separate probability-one event for algebraic independence is needed. Check rational poles, affine degeneracies, and the importance of fixed parameters.
- For an effective modulus show every constant and cutoff. A non-effective implication can coexist with an algorithm computing the partition. Provide a tiny exact or certified implementation with a tractable toy stage, independently enumerated conditional averages, a deliberately biased history, a tie in prefix scores and unequal label-entry times. Mark these as finite controls only.

## Interface with the formalization team

Pass the exact filtration, truncation, prefix length, normalization and all quantifiers to Package B. One trap is [the existing shell assembly](../NormalityChecker/Phase83ShellAssembly.lean#L743): the full target phase can depend on the future, while a truncated phase is measurable now. Check the equality hypothesis on the designated trajectory. If a uniform approximation is necessary, prove a separate error-transfer theorem or use a different exact instantiation. Do not assert equality between the truncated and infinite series.

**Verdict.** Report the strongest genuine computability theorem, any effective modulus, the arithmetic cost of evaluating one slot and the first missing lemma. If the construction fails, isolate the first failure of the proposed selection method. Do not infer general noncomputability from time complexity or failure of one algorithm.
