# First-reader review of GF-01 through GF-200

Reviewed at `043f1d06d681a393a67b6020563a7d1e86d9e00e` under Phase 86 G2. All 200 IDs have a summary, statement and scope in [GF.toml](../../../docs/registry/GF.toml). I read the summaries in order, compared them with statement and scope excerpts, and revisited longer passages for disputed readings. I checked the claim selected for each summary without requiring it to cover every clause of a multi-result record.

| Inclusive range | Read | Replacements | Retained |
| --- | ---: | ---: | ---: |
| GF-01–10 | 10 | 0 | 10 |
| GF-11–50 | 40 | 6 | 34 |
| GF-51–100 | 50 | 7 | 43 |
| GF-101–150 | 50 | 9 | 41 |
| GF-151–200 | 50 | 3 | 47 |
| Total | 200 | 25 | 175 |

The registry labels are 16 `lean`, 67 `lean+paper` and 117 `paper`. I revisited all eight IDs flagged by the schema for provisional sources (GF-43, GF-53, GF-56, GF-69, GF-127, GF-193, GF-197 and GF-198). For example, GF-193 attaches the preprint to the recurrence comparison, while GF-127 has its own written reconstruction. GF-17 was checked against [Theorem D3.7](../../../notes/phase21/partitions-and-higher-modular.md#L150). GF-107 explicitly counts overlapping bits in the series with parameter 64.

This is a clarity and claim-scope review. It does not reprove results or verify external sources. Finite checks establish only finite facts. Cross-model review is not independent human peer review.

## Proposed changes

- GF-11 — The phrase “weight positions t times i” obscures the exponent and coefficient.
- GF-14 — Make clear which parameter varies across the sums.
- GF-17 — Theorem D3.7 truncates the pentagonal series, not the product over factors.
- GF-25 — Separate the coefficient from the position and make the rate exponent legible.
- GF-47 — Specify existence of perturbations and distinguish their digits from those of the original sums.
- GF-48 — Quantify over a fixed word before taking late windows. A finite window cannot contain every word.
- GF-56 — Separate the proven range from the conditional extension and put the word first.
- GF-64 — Identify the three sums and put the word before the window threshold.
- GF-65 — A threshold depending on the word does not rule out a common threshold.
- GF-69 — Separate the liminf and limsup from a claim of convergence and identify the squarefree sum.
- GF-81 — Restore the restriction on the number of run starts.
- GF-87 — The two bounds concern different events. Name both.
- GF-88 — The floor and offset matter for the numerical error bracket.
- GF-101 — Include the computable embedding and identify the new elements.
- GF-102 — Replace “suitably independent” with the actual independence test.
- GF-105 — An upper estimate for absolute defects in one shell is not an asymptotic count.
- GF-107 — 64 specifies the denominator parameter. The counted word is binary.
- GF-120 — Specify the offset, nonnegative bound and upper adjacent collision statistic.
- GF-125 — The phase, not the numerator or reciprocal alone, approaches an integer.
- GF-126 — The field is constructed, not arbitrary.
- GF-127 — Distinguish the written reconstruction from simply reporting an unrefereed claim.
- GF-150 — Make the existential field choice explicit.
- GF-152 — The stronger rate holds on a new selection of the field.
- GF-190 — Failure of uniformity need not give a limiting frequency.
- GF-194 — The improved entropy ceiling is restricted to a clock interval.

## Validation

`python -B scripts/reader_schema.py import fixes/GF-a-reader.json --replace` accepted all 25 keyed replacements in dry-run mode. No registry changes were written.
