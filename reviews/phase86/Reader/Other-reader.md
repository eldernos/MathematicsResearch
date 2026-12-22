# Phase 86 first reading outside GF

Reviewed the 260 summaries at `043f1d06d681a393a67b6020563a7d1e86d9e00e` in registry batches against the statements and scope qualifications. I checked what a reader could infer about the object, quantifiers, evidence and endpoint. The ranges below are inclusive. The 246 entries without an issue below need no change on this pass.

| IDs | Read | Replacements |
| --- | ---: | ---: |
| AC-01–11 | 11 | 1 |
| CC-01–77 | 77 | 3 |
| CR-01–07 | 7 | 0 |
| DS-01–11 | 11 | 0 |
| LS-01–63 | 63 | 7 |
| MW-01–10 | 10 | 1 |
| OP-01–22 | 22 | 1 |
| ST-01–35 | 35 | 1 |
| SY-01–24 | 24 | 0 |
| Total | 260 | 14 |

## Issues by ID

- **AC-05** The failed-cell formula is unnamed and gives no usable criterion. State the sufficient proportion test.
- **CC-25** The original leaves the prime sampling implicit. Specify the moving band, order restriction and window scale.
- **CC-73** The preprint identifies a limit. It does not transfer the synthetic onset to the arithmetic sum.
- **CC-77** “Arbitrarily many” inside each finite window misplaces the quantifier. State growth with the window location.
- **LS-35** Being algebraic over F alone is impossible here outside the real-closed field F. Name the generated field.
- **LS-36** Nonlinear consequences of affine identities still exist. Identify what generates the relations.
- **LS-52** “Visible” gives no mathematical conclusion. Describe the reassignment and the effect of the first strict choice.
- **LS-58** “About” obscures the fixed margin and the power-of-three restriction. The critical length is undecided.
- **LS-61** Specify the five coordinates and the universal choice of unions. Distinguish constructed values from the totals.
- **LS-62** “Allowed space” hides the formal nature of recovery. Specify the fixed totals and formal coefficient.
- **LS-63** Name the bounded quantity and the precise loss in the specified comparison.
- **MW-08** The numerator field and nonempty family matter to the equivalence.
- **OP-15** The ratio uses two insertion positions, not an index divided by a position. Quantify over every c.
- **ST-29** Containing a rectangle is weaker than the entire retained set being rectangular. Separate the two evidence levels.

## Specialist check of LS-61 through LS-63

I checked the [endpoint note](../../../notes/phase86/Endpoints/README.md) against all three paper claims.

- **LS-61, §4.** In a constant character, varying the first-order inputs eliminates the cubic and quadratic coefficients in turn. Varying orders three, two and one then eliminates the remaining entries by slopes 8/7, 12 and 1. Each proper nonempty set admits the required variation even if sets repeat. The random event and deterministic construction are separate. Full sets and the extra harmonic coordinates are outside this claim.
- **LS-62, §5.** After adding masses at the empty and full vertices, the signed weights annihilate all moments through degree d. Splitting on a varying bit leaves two nonzero slices annihilating moments through degree d−1. Induction gives at least 2^(d+1) vertices. Removing at most two gives 2, 6 and 14, attained by inclusion–exclusion on d+1 atoms. These are formal coefficients. No independence assumption on the totals enters, and an additive complementary pair behaves differently.
- **LS-63, §6 B2–B3.** For shared length J′ the difference phases lie within ε of one on the first J′ shifts. For n below J′ the common bound B satisfies B+ε ≥ 1. Otherwise nB ≥ J′(1−ε)−(n−J′), so adding the discarded terms and the prefix error gives at least J′ before division by J′. This rules out only that transfer.

The editorial patch `Other-reader.json` (see [integration](README.md)) is a dry-run patch. Registry sources remain unchanged. This review checks summary fidelity and the three cited arguments. It does not independently verify external preprints or rerun Lean. Cross-model review is not independent human peer review.
