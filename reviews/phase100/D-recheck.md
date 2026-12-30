# Phase 100 Track D recheck

Commit: `447e52e197c65e14e12e37e1b70dc16d295a933e`. Scope: [dispatch §D](../../docs/phase100-dispatch.md), the [first review](D-review.md) and the [repair note](D-repair.md). This is a model review informed by both, not independent human peer review.

## Verdict

**Accept. M1, M2 and m1 to m6 are closed. No new Blocker or Major finding.** Acceptance covers the replay sources. It does not replace the lock-C run or the public-clone replay D0.

## What was checked

- **M1.** `steering-horizon` removes `5 ≤ N` from H-38 and requires `Type mismatch`. The fixture list also has the norm-sign and star-for-extreme controls on the new rows. There are 16 groups and 20 rejections by source count.
- **M2, records.** The library fields of `NormNegOneUnitData`, `QuadraticUnitData`, `QuadraticOrderData`, `OppositeNormData` and `NormNegTwoData` were read against the five consumer equivalences. They agree field by field and state the intended data: the stated unit trace relation, integral traces, order membership and norm equations, with no steering multiplier. The reverse directions use `@mk` with every field, so an added or strengthened premise cannot elaborate. A weakened or removed field breaks one of the two directions or the constructor.
- **M2, definitions.** `InOrder`, `pconjHom`, `bernoulliKL`, `bernoulliRateI`, `phi` and `bitLen` agree with the independent formulas. `bernoulliRateI` is the infimum over 0 < p < 1 − ε in the common contract, and `binaryRateA` divides it by ln 2.
- **m1, m2.** H-34 and H-35 titles name the record data. H-39 to H-42 state the paper step for clearing denominators.
- **m3.** The manifest, runner and guide report 52 declarations and 51 propositions, with an `rfl` check that H-36 and H-37 have equal types.
- **m4.** H-44 now rejects both the bit-length form and the materially false *b* ≤ *E* form.
- **m5, m6.** The scope line, the skipped-fixture message and the omission sentences are restored. The root README links the Phase 100 replay.
- **Runner.** Read in full with the shell wrapper. Both SHA-256 pins match the files. The fixture anchors for H-29, H-36, H-38, H-39, H-44 and X-01 each occur once. The manifest split is now 7/2/55/33.

Run for this recheck, on Windows without Lean: `manifest()` passed (52 claims, 25 definition comparisons), and `test_phase100_integration.py` passed (2 tests). No Lean compilation, fixture run, kernel replay or Linux test was repeated. Claims that the fixtures and equivalences compile rest on the repair note and the coordinator's gates.

## Residual risks

1. **Not every shared definition is compared.** M2's named items are covered, but many other project definitions in claim types are trusted by name. Examples are `NormalIn` (under `AbsoluteNormal`), the range, trial-index and cost functions, `Scan`, `PrintedRangeKind`, `fourierCoeff`, `traceSeq`, `cappedIndex`, `AcceptsTwoGap`, `SchanuelStatement` and the helpers in C-01, H-26 and H-27. A change to one can keep every type comparison passing. The revision pin and human reading are the guard.
2. **Two interface records used as hypotheses have no equivalence.** An added field in `DescriptionMachine` or `LiteralBranch` would weaken H-05 and H-10 without detection by the consumer. H-09 instantiates a concrete literal machine, but does not protect the generality of those two rows.
3. **Identity of H-36 and H-37.** Their types are equal, so swapping their declarations is detected only by the digest. Only this one pair is checked for equality; the count of 51 assumes the other propositions differ.
4. **Trust boundary.** Comparison proofs are in the digest-locked consumer and are not axiom-audited or replayed by `leanchecker`. Dependency build products, the toolchain and host tools are trusted. Dirty-source and wrong-dependency refusals have no negative fixture.
5. **Not assessed.** The lock-C run with fixtures, D0, validation of a private article wrapper and two-reader coverage of every headline. `article_claims` indexes replay IDs by topic and contains no article claim text.
6. **Scope of the mathematics.** The new rows are changing-base, finite-horizon statements. Coordinate rows start from integer coordinates. No runtime bound, fixed-base normality result or manuscript clearance follows.
