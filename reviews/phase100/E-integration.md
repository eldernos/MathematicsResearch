# Phase 100 · Integration of the historical evidence audit

> **Version note.** The receipts below describe the original integration input. After the [independent recheck](E-recheck.md), the closing comparison also checks the two atlas qualifications, LS-35’s title, GF-684’s scope and all four rosters. The [integrated reference output](../../notes/phase100/Coverage/expected.txt) is 23,850 bytes, SHA-256 `30ed8e4e2802ca53bb88054f36cca065535434e66f991980415599a98e6c6eef`. The 34-control self-test is 1,328 bytes, SHA-256 `540b2d633969d78177d97c37cc509d7ece998bc057f39a2227eee6bb2389ed52`. Each pair of isolated Python runs matched with and without optimization.


The [corrected ledger](../../notes/phase100/Coverage/ChangeLedger.md) accounts for all 97 remaining historical mixed records. The 1,026 historical results now comprise 183 kernel-verified, 33 Lean-supported paper proofs, 787 paper proofs and 23 computations. New Phase 100 registrations are counted separately.

## Comparison with the proposal

I reconstructed the projection with the unmodified Track E checker and ledger from `d9c6ff70` against `e974bf7a`. All eight edited TOML files agree with that projection after parsing. The integration base was `0bcb5595`. The two readers agreed on 63 rows and differed on 34. All 97 rows have a decision. Seven mixed records are unchanged, two retain mixed status with repairs, 55 move to paper without a substantive wording repair and 33 move to paper with repairs. Twenty of the 55 also change their opening scope label.

- Exactly 90 historical records changed. The field totals are 88 statuses, 32 statements, 23 scopes, five source lists and three blurbs. The other 936 records are unchanged. All 660 declaration links and 324 proof references on the 97 rows retain their order.
- Of the 24 Phase 99 retentions, 22 agree with `a10bd09c0374` in every field. Only the inputs of GF-674 and GF-684 changed since that revision. All 24 agree with the Phase 100 opening records.
- Two BC and seven BF evidence labels move to paper. BC-50 changes two descriptions of ST-29 while keeping its radix evidence. All mathematical statuses and all EOP and OB records are unchanged.
- Of 32 mixed barriers touching a downgrade, 29 now cite only paper records. Of these 29, BA-226 and BA-286 retain mixed status on their own Lean evidence and 27 move to paper. BA-249 corrects its name, statement and witness. In the square test the positive exclusion width belongs to prime cofactors. The separate digit tests use primes 11 and 23.

## Recheck of the [review findings](E-review.md)

| Finding | Integration evidence |
| --- | --- |
| B1, M8 | The [checker](../../notes/phase100/Coverage/check_audit_97.py) defaults to integrated comparison. It checks every historical result field, the complete BC and BF records and every historical barrier. BC-01, BC-02 and BC-04 can also link newly registered GF results. The ledger digest protects the proposed replacements and rationales even if a matching TOML edit is made. Opening replay remains available separately. |
| M1 | The nine retained explanations identify the formal cores and the remaining deductions. GF-581 uses `Phase73Transfer.rational_graph_bound` in [Phase73Finite](../../NormalityChecker/Phase73Finite.lean#L166) with a separate finite certificate. The graph replay reproduced 729 edges, 1,458 halves and 27,702 checks. The CC-35 heading now points to opening line 940. |
| M2 | GF-199 states [sign symmetry and subadditivity](../../NormalityChecker/RepresentationSynthesis.lean#L194), defines the maximal valuation and separates the two exceptional sets. The lower bound concerns the dimension sum. |
| M3–M5 | GF-589 tests [fractional digits of the product](../../NormalityChecker/Phase78Multipliers.lean#L432) and distinguishes the empty list from a single binary digit. GF-39 requires an infinite simple continued fraction. CC-44 assigns the slope to the affine denominator. |
| M6 | GF-559 includes both [coordinate cutoffs](../../NormalityChecker/Phase65EulerVariableLags.lean#L311). At the review witness, 553216 is divisible by 256 and has residue 1 modulo 3, so the stronger implication does not apply. |
| M7 | All 21 scope openings agree with the downgrade, including GF-476. The summary now identifies these scope edits. The two atlas exceptions use the fixed-grid and digit witnesses, and the common-power and shared-prime converses, respectively. |
| m1–m2 | Controls 04 and 12 call the production baseline validator. The complete projection includes all three edited blurbs, which also pass the reader schema. |
| m3–m4 | For GF-73 the 42-step counts at denominator 21 are 13, 13, 13, 15 and 15 for numerators 1, 2, 4, 5 and 10. The Pell criterion is an equivalence. GF-604 separates the [exact partial-sum denominator exponent](../../notes/phase81/Analytic/README.md#explicit-exceptional-residue-classes-at-2-and-3) from the odd coefficient class and the four classes modulo 9. |
| m5–m6 | Section 3.4 has 21 rows. GF-18 quantifies the covering piece separately for each N. At the extra case t = 1, divisor 1 belongs to the odd class at every positive integer. |

## Replay

Python 3.13.13 with `-I -B` and `-I -B -O` produced identical bytes for each pair, exit 0 and empty stderr. The [integrated receipt](../../notes/phase100/Coverage/expected.txt) uses the 7,607-declaration manifest. The [opening receipt](../../notes/phase100/Coverage/expected-opening.txt) preserves the original Track E output at the integration base. The current opening replay includes the additional controls.

| Run | Bytes | SHA-256 |
| --- | ---: | --- |
| Integrated | 23,724 | `b6a4736d84a7c2781dda2c0f411548fa10a0780f7a795a52300b70e912fc2bb1` |
| Opening replay | 23,722 | `7213459f37d2840e0b95f46c3343b5d14eef12e04cd73908a503c121d71b97ea` |
| Self-tests, 30 controls | 1,210 | `774286cbbbae64c4a61bcfcf9d33a25a244edb640aec1f0d83c7a84a7aac05c2` |

The 59 benchmark tests and two classical snapshot tests passed. The historical roster scan passed all 184 checks in both modes after recording the two evidence changes. The live portal check reported stale generated pages. In a separate copy, `python -B scripts/portal.py build` succeeded. `python -B scripts/portal.py check` still exited 1. Phase and topic mappings are missing for `Phase100QuadraticSize` and `Phase100SteeringClosure`, the retrospective section 9 link has a missing anchor, and the proof dependency figure data need regeneration. GF-526 still carries its audit warning. Generated pages, figures and phase wiring remain with the coordinator.

## Scope limits

Two inherited atlas phrases fall outside the prescribed replacements. [BA-28](../../docs/atlas/barriers.toml#L473) omits the [nonzero frequency guard](../../NormalityChecker/ToeplitzDeterminants.lean#L1701) from its Lean scope. At frequency zero a Gram matrix of size at least two has rank at most one. [BA-83](../../docs/atlas/barriers.toml#L1354) still abbreviates the assumptions on the cost and combines the two exceptional-set statements. Read those clauses with the hypotheses and separate conclusions of GF-199. Both fields are preserved for separate review.

This integration checked source locators and proof boundaries without a new Lean build or an independent literature audit. Finite checks certify only the tested instances. Cross-model review is not independent human peer review.
