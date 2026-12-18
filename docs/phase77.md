# Reading the results through Phase 77

> **Written at Phase 77 (16 December 2026).** The generated [state of the project](state.md) and the [result index](results.md) are kept current; the [record](archive.md) lists the earlier snapshots.

For the original numbers, start with the [ternary questions](research-directions.md). None of the new criteria proves recurrence of a specified ternary digit of log 2, √2 or *e*. The selection results concern different numbers obtained by distributing the terms of a series.

## Three related preprints

These are public preprints by Christopher Anderson. The links and PDF versions were checked on 16 December 2026. The platform labels each record v1. The version printed in a PDF can differ. Cross-model review is internal review. It is not independent human peer review.

| Preprint | What to check here |
| --- | --- |
| [Normal subsums of the logarithm series at iterated-logarithm cost](https://www.alphaxiv.org/abs/2612.normal-subsums-logarithm), PDF 1.4 | [Selection and lower bound](../notes/phase75/Results.md) · [common selector](../NormalityChecker/Phase75Normal.lean) · [joint Weyl criterion](../NormalityChecker/Phase75Diagonal.lean) |
| [Normal subsums for every nonempty proper union in a partition of the logarithm series](https://www.alphaxiv.org/abs/2612.normal-partitions-logarithm) | [Two partition theorems](../notes/phase76/Results.md) · [all proper unions](../NormalityChecker/Phase76Union.lean) · [thin classes](../NormalityChecker/Phase76Thin.lean) |
| [First-order discrepancy of the Copeland–Erdős decimal](https://www.alphaxiv.org/abs/2612.copeland-erdos-discrepancy), PDF 1.1 | [Prime profile](../notes/phase76/Results.md#5-the-prime-decimal-first-order-profile) · [exact optimization and enclosure checks](../notes/phase76/prime-first-order/README.md) |

The prime decimal is the concatenation 0.235711131719…. Copeland and Erdős established its normality in 1946. The first-order calculation measures the remaining discrepancy at finite prefixes, including words crossing a prime boundary. [GF-564](results.md#gf-564) concerns the different decimal obtained by concatenating **all** positive integers.

## What changes when the selection is sparse?

For positive odd *m*, the terms 2/(*m*·3ᵐ) sum to log 2. Let *L*(*X*) be the number of applications of the binary logarithm needed to reach at most 1, starting at *X* ≥ 1. A thin class contains at most max(1, *L*(*X*)) indices through every such *X*. Every normality assertion below holds in every integer base divisible by three.

| Choice fixed first | Choices that work together | Evidence |
| --- | --- | --- |
| A countable list of translations | Subtract the same nonempty subsum, using at most *L*(*X*) terms through *X*, from every input | [Kernel-verified](../NormalityChecker/Phase75Normal.lean). The [worst-case converse](../notes/phase75/Results.md#5-theorem-c-the-converse) is a paper proof with an additive constant depending on the selected set |
| A list containing zero | All bounded nonconstant integer patterns and every nonempty proper union, with one unrestricted residual class | [Kernel-verified](../NormalityChecker/Phase76Union.lean). The probability argument is separate |
| Any countable list | Every nonzero finite integer form, with **all** classes thin | [Kernel-verified](../NormalityChecker/Phase76Thin.lean) |
| Countably many translations and bounded patterns | All nonconstant patterns in that list and every bounded nonconstant pattern eventually constant along one infinite set of labels. All classes are thin | [Kernel-verified repair](../NormalityChecker/Phase77Repair.lean) · [proof](../notes/phase77/Results.md#4-repairing-a-thin-partition) |

In particular there is one such partition for every computable proper union. The partition is not asserted computable. The all-ones pattern always returns the original logarithm. Whether one partition with every class thin can also handle **every** proper union is open. The [obstruction](../NormalityChecker/Phase76Adversary.lean) explains why the ordering of choices matters.

## Arithmetic criteria and their limits

| Proof | Established step | Missing step |
| --- | --- | --- |
| [Exceptional triples](../notes/phase73/Results.md) | A square-root lower count for quadratic integers. A finite rational graph certificate supplies the premise of a kernel-verified cost inequality | An upper estimate on the actual trigonometric sum |
| [Pell and Padé rows](../notes/phase74/Results.md) | Exact parity, residue, grid and correction identities. The signed Lambert application depends on Stefan Ringer’s [external transfer theorem](https://hexagonmath.org/pdf/2612.01141v1) | Unbounded successes for the initialized rows |
| [Signed products](../notes/phase75/Products.md) | A sufficient bound on a ratio over a covering set of cuts | A strict upper bound for the selected orbit |
| [Ternary tags, counts and winding](../notes/phase77/Results.md) | Exact implications for the original series and its half. Finite exchangeability and subpool inequalities | The signed visits or strict packet inequalities for the unmodified number |

Use the [offline proof index](engine/proof/README.md) to inspect a result, trace a condition or replay a finite witness. A registered statement is a reading aid. Its evidence is in its proof, formal type or certificate.
