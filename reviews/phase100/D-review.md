# Phase 100 Track D review: owner replay and controls

Audited commit: `75488f5d37269f0562bdc89bbc91308670d33e55`. The replay sources are unchanged at `0bcb55957aae69603ea3903680ade8a6c4da7f21`. Brief: dispatch §D and §A, the common contract, the challenge brief and `AGENTS.md`. This is a model review, not independent human peer review.

## Verdict

**The 15 new Lean types are accepted. The bundle needs two Major repairs before lock C.** No Blocker was found. The new types state the intended mathematics with no hidden steering witness. The gaps are a required negative control that the bundle does not keep, and shared definitions that the consumer does not compare.

## Method and independence

Expectations were written before any Lean type, note or runner was read. The reviewer had seen the dispatch, the commit's file list and the replay row IDs and titles, so the pass is informed on titles.

Recorded expectations:

- Samples are the fractional parts of *bⁱx* for 0 ≤ *i* < *N*. Intervals are half-open, extreme discrepancy uses all intervals, star discrepancy uses initial intervals, and the inequalities are strict.
- H-34 and H-35: compatible unit, order and norm −1 or norm −2 data, irrational *x*, *N* ≥ 5. No multiplier premise.
- H-36 to H-38: √34 (twice) and √3 from *N* ≥ 5 alone. The two √34 rows cannot be told apart by type.
- H-39 to H-42: nonsquare *D* and a norm −1 or −2 witness. No integrality, Pell or order premise.
- H-43 to H-45: *K* chosen before *N*, one base meeting both star bounds and the cap 2^(*KN*⌈log₂(*N*+1)⌉), with literal *K* = 24 and 60 for √2 and φ.
- H-46 to H-48: an explicit cap with *K* independent of *N*, extreme discrepancy above 3/4 − 13/(16*N*) from *N* ≥ 2, with literal *K* = 13 and 12.
- Bundle: the 37 earlier rows unchanged, separate counts, fail-closed pins, the listed negative controls, and text and JSON reports that cannot be read as manuscript clearance.

## Comparison with the actual types

| Rows | Result |
| --- | --- |
| H-34, H-35 | Match. The records hold unit, order and norm data only. |
| H-36, H-37, H-38 | Match. The only premise is 5 ≤ *N*. H-36 and H-37 are the same proposition. |
| H-39 to H-42 | Match in cleared integer form (*a*² − *Db*² = −*d*², *p*² − *Dq*² = −2*r*²). |
| H-43 to H-45 | Match, with exponent *KN*(⌈log₂(*N*+1)⌉+1). The manifest states the +1. |
| H-46 to H-48 | Match, with cap 2^(*KN*²). |

H-01 to H-33, C-01 and X-01 to X-03 keep their targets, formulas, helper predicates and manifest text from the Phase 99 pin `09aa744a`. The Phase 99 directory is untouched, and the runner script at that pin still selects it.

## Checks run on Hail

A fresh checkout of the audited commit was built with `lake build --wfail` on the consumer's project imports, using a copy of cached dependencies.

- The unmodified consumer compiled with `-DwarningAsError=true`: 52 claim lines and 14 definition comparisons. The runner's manifest validation passed and both pinned digests matched.
- A separately written extreme-discrepancy specification accepted the √34 (both) and √3 declarations.
- A rational-coordinate form of H-39 and H-40 follows from the integer rows: for nonsquare *D* ≥ 2, rationals *r*, *s* ≠ 0, *a*, *c* with *a*² − *Dc*² ∈ {−1, −2}, the bound holds for *x* = *r* + *s*√*D* and every *N* ≥ 5.
- The dispatch's cap 2^(*KN*⌈log₂(*N*+1)⌉) follows from H-43 by doubling *K*, so the +1 costs only a constant.
- `bernoulliRateI` equals the entropy infimum and `phi` equals (1+√5)/2, both by `rfl`. Concrete √34, √3 and √2 records exist, so H-34, H-35 and H-46 are not vacuous.
- The reviewer's derivations used only `propext`, `Classical.choice` and `Quot.sound` (axiom print taken on the coordinate form).
- Removing `5 ≤ N` from H-36, and changing the H-44 numerical cap to a bit cap, are each rejected with `Type mismatch`.
- Retargeting H-36 to the H-37 declaration compiles, as expected for identical propositions. Only the consumer digest guards that pairing.

The full owner replay, per-module kernel replay and 15-control fixture run were not repeated. The coordinator had already confirmed the pre-lock full run. The public-clone replay D0 has not been assessed.

## Findings

### Major

**M1. No retained missing-horizon control for the new steering claims.** §A asks for a wrong sign, a missing horizon restriction and a star-for-extreme substitution when the new rows join the consumer. `norm-sign` and `one-sided-vs-circular` cover two. The only horizon fixture, `hypothesis`, edits the Phase 99 strict-half helper. [A-review](A-review.md) reports a one-time horizon check, which the replay does not repeat.
*Acceptance:* a fixture drops `5 ≤ N` from a new row (H-36, or the `strict` rows) and requires `Type mismatch`. The mutation above already behaves this way.

**M2. Definitions behind the statements are not compared.** §D asks for tests of shared predicates and the quantifiers inside them. H-20, H-32, H-34, H-35 and H-46 take `NormNegOneUnitData`, `QuadraticUnitData`, `QuadraticOrderData`, `OppositeNormData` or `NormNegTwoData` as hypotheses, and the consumer names these records without restating them. An added field, such as a steering witness, would leave every comparison passing. `bernoulliRateI`, the *I*(ε) of the common contract, is also uncompared (only `binaryRateA` = *I*/ln 2 is), as are `phi` and `bitLen`. The revision and digest pins do not test what these library names mean. The current definitions were inspected and are as intended.
*Acceptance:* compare `bernoulliRateI` (with `bernoulliKL`), `phi` and `bitLen` with independent formulas. For each record, prove `Nonempty` equivalent to an independently written existential over its fields, so that a new field breaks one direction. Cover `InOrder` and `pconjHom` likewise. Repin the digests and rerun.

### Minor

- **m1. Titles.** H-34 and H-35 have the same title, "For irrational x, some integer base …", which omits the record hypotheses and the norm sign. The assumptions field states them. Name the data in each title.
- **m2. Paper step not stated per row.** The H-39 and H-40 `proof_boundary` text does not say that passing from a rational field witness to integer coordinates is outside those declarations. Either say so or add the rational-coordinate form checked above.
- **m3. Counts.** H-37 is a second proof of H-36 counted as a headline. Report distinct propositions (51) beside unique declarations (52), or move H-37 to the controls.
- **m4. Numeric against bit cap.** `bitLen b ≤ E` means *b* < 2^*E*, nearly the same as *b* ≤ 2^*E*. The control passes as an identity test. Add the materially false confusion *b* ≤ 24*N*(⌈log₂(*N*+1)⌉+1).
- **m5. Scope cues weakened.** The Phase 99 report opened with "Selected formal claims only". The Phase 100 header and console line ("PASS — 52/52 propositions …") omit it, and without fixtures the console prints "0 rejected negative controls" rather than "skipped" (only `report.txt` says skipped). The manifest also dropped the Phase 99 sentences that a conditional implication leaves a proof obligation and that two drafts have only selected formal cores. Restore these cues.
- **m6. Pointers and tests.** The root README's "Single-command owner replay" link still targets Phase 99, and no unit test exercises the new runner's statement or article-map validation. §D asks for current pointers and tests to be updated.

### Notes

- `article_claims` is a five-topic index of replay IDs. It carries no article claim text or claim IDs. Validation of a private wrapper against archived files is outside this commit and was not assessed.
- `promotion`, `omission` and `swap` exercise only the manifest digest (inherited from Phase 99). Dirty-source and wrong-dependency refusals exist in the runner code and have no fixture of their own.
- Dependency build products copied from `.lake/packages` are trusted and are not replayed by the kernel. The guide states this boundary.
- The manifest and guide still give the classification split 8/1/56/32 and say Track I application is pending. The coordinator is updating the split to 7/2/55/33. The manifest is digest-locked, so that edit needs a new `MANIFEST_SHA` and a fresh run.

## Scope

The new rows are changing-base finite-horizon statements. They give no fixed-base normality or nonnormality result, no search or runtime bound and no benchmark change. A passing replay does not establish the written portions of mixed records or clear any manuscript.
