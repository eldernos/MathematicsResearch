# First-reader review of GF-401–GF-615

At `043f1d06d681a393a67b6020563a7d1e86d9e00e` I read all 215 summaries against the relevant claims and scope in the [GF registry](../../../docs/registry/GF.toml) under [G2](../../../docs/phase86-dispatch.md). I checked the object, quantifiers, rates and evidence for the selected conclusion. A concrete special case can stand on its own. IDs absent from the issue list retain their summaries.

| Batch | Read | Retain | Replace |
| --- | ---: | ---: | ---: |
| GF-401–GF-429 | 29 | 25 | 4 |
| GF-430–GF-459 | 30 | 27 | 3 |
| GF-460–GF-483 | 24 | 23 | 1 |
| GF-484–GF-515 | 32 | 31 | 1 |
| GF-516–GF-545 | 30 | 29 | 1 |
| GF-546–GF-580 | 35 | 28 | 7 |
| GF-581–GF-615 | 35 | 31 | 4 |
| Total | 215 | 194 | 21 |

## Evidence and limits

I checked the denominator and starting index in [the factorial note](../../../notes/phase46/w1-o-external-problems-sol.md), the theta series for GF-546 against [BC-33](../../../docs/benchmarks/classical-constants.toml), and the reciprocal blocks in GF-593 against GF-591. GF-442 separates the formal coverage bound from the paper limits. GF-524 and GF-530 retain the unrefereed inputs. GF-545 reports six finite positions only. This is an editorial comparison, with no proof replay or external source verification. Cross-model review is not independent human peer review.

## Issues by ID

- GF-401 — Require infinitely many changes so the spacing premise cannot hold vacuously.
- GF-411 — Identify what the 56 cases classify and give the grid.
- GF-415 — Restore q ≥ 2 and remove ambiguity about the exponent.
- GF-423 — Put the subtraction inside the denominator and distinguish the two directions.
- GF-435 — Give the digit distribution that produces the numerical answer.
- GF-442 — Separate the paper oscillation limits from the formal result.
- GF-454 — The initial head must be chosen to fit the window.
- GF-477 — Clarify that the paired blocks slide one place at a time.
- GF-509 — Distinguish rational truncations from the arctangent values.
- GF-530 — Replace an unexplained Lean composition with the precise external dependency.
- GF-551 — Identify cuts as prefix lengths and the two counts as simultaneous.
- GF-554 — State the positive lower bound and specify the direction of scaling.
- GF-558 — Name the quantity being minimized and specify the critical contrast.
- GF-565 — Specify unordered pairs within each window and group the numerator.
- GF-569 — Specify the cosine arguments so the bound can be evaluated.
- GF-571 — Replace an unnamed inequality with the actual test.
- GF-574 — The separation excludes integral combinations and the match concerns consecutive digits at bounded offsets.
- GF-593 — Specify which blocks define the remainder.
- GF-597 — Distinguish algebraic degree from the index of a radical.
- GF-611 — Exclude simultaneous low weights in every sufficiently late adjacent pair.
- GF-612 — Avoid suggesting that the sufficient decay condition is necessary.

## Validation

`python -B scripts/reader_schema.py import fixes/GF-c-reader.json --replace` accepted all 21 editorial patch `GF-c-reader.json` (see [integration](README.md)) in dry-run mode against GF.toml alone. The longest replacement has 279 Unicode characters. The registry is unchanged.
