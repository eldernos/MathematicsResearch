# Phase 100 · Verified Arithmetic Representation and Programme Consolidation — Results & Assumption Ledger

For √3 and √34 and every integer *N* ≥ 5, there is an integer base *b* ≥ 2 in which the first *N* observations have extreme discrepancy greater than 3/4 + 1/(8*N*). We count the fractional parts of *b*ⁱ*x* from *i* = 0. Extreme discrepancy is the supremum over half-open intervals of the absolute difference between the observed fraction and the interval length. The base can change with *N*. No conclusion about normality in a fixed base follows.

[Steering proof](SteeringClosure/README.md) · [Base sizes and worked example](QuadraticSize/README.md) · [Replay](OwnerReplay/README.md) · [Historical audit](Coverage/ChangeLedger.md) · [Retrospective](../../docs/retrospective/retrospective-100.md)

> **Branch:** `research/phase-100-verified-arithmetic`
> **Dispatch pin:** `1b3ce0676e97a6639fcb9f7eadc6a3e9ca47cb26` (tree `4cd3c26c934b4926ae5ba7e3e959479f46d925b0`, parent Phase 99 receipt `65a3bf843b7c07d71e77f7608e8ef91a53c0d4b8`, tree `79bd24a6d86858a838d3fc0d256e399199309350`).
> **Opening baseline:** `1,026` registered statements (`183` `lean`, `121` `lean+paper`, `699` `paper`, `23` `computation`), `384` barriers, `486` Lean modules in `7` acyclic units, `7,586` indexed public declarations, `50` BC / `27` BF / `15` EOP / `28` OB permanent benchmarks, `97` remaining pre-Phase-93 `lean+paper` rows (`24` retained from Phase 99's `128`-row audit).

## What the proofs require

| Result | Hypotheses and conclusion | Evidence and limits |
| --- | --- | --- |
| GF-723 · H-34–42 | Irrationality, compatible order and opposite-norm or norm −2 data suffice for the strict bound above. A rational norm −1 or −2 witness supplies the data in quadratic coordinates. √34 and √3 need only the horizon bound. | [Kernel-verified](../../NormalityChecker/Phase100SteeringClosure.lean). The fourth-power recurrence is qualitative. H-24, H-25 and H-29 retain their original premises. There is no bound here on how long a search takes. |
| GF-724 · H-43–45 | Every real quadratic irrational admits a base giving star discrepancy above 1/2 for *N* ≥ 3, with base at most 2 raised to *KN*(⌈log₂(*N* + 1)⌉ + 1). Star discrepancy tests intervals starting at zero. | [Kernel-verified](../../NormalityChecker/Phase100QuadraticSize.lean). *K* depends on the fixed data. One may take 24 for √2 and 60 for φ. |
| GF-725 · H-46–48 | With norm −1 unit data, for *N* ≥ 2 a base at most 2 raised to *KN*² gives extreme discrepancy above 3/4 − 13/(16*N*). | [Kernel-verified](../../NormalityChecker/Phase100QuadraticSize.lean). *K* can be 13 for √2 or 12 for φ. The lower bound approaches 3/4 from below. |

The size and discrepancy inequalities refer to the same base in each theorem. They give no bit-time estimate. The signed construction uses a circular arc, so a star-discrepancy strengthening requires another argument. [Finite certificates](QuadraticSize/expected.txt) cover only the listed inputs. The [written search and star bounds](../phase99/OppositeNorms/README.md) retain their own hypotheses and evidence labels.

## Inventory after integration

The register contains 1,029 results. Of these, 186 are kernel-verified, 33 have a formal core and short written deduction, 787 use paper proofs and 23 are computations. There are 384 barriers and 7,607 indexed public theorems and lemmas across 488 modules. The two new modules contribute 10 and 11 named declarations to the index. Their individual audits also include internal and generated names, giving 40 and 62 respectively.

The [inventory comparison](Integration/README.md) found changes to 90 of the 1,026 previous result records and 29 barrier records. Among the 90, there were 88 evidence changes, 32 statement changes, 23 scope changes, five source-list changes and three blurb changes. These sets overlap. Nine benchmark evidence labels changed, BC-50 now describes its written step and BC-01, BC-02 and BC-04 link the new results. All 120 benchmark identities and mathematical statuses remain in place.

## Reading the evidence

The [consumer](OwnerReplay/OwnerReplay.lean) compares 48 headline declarations and four controls with separately written propositions. H-36 and H-37 prove the same formula by different norm witnesses. A type comparison checks the chosen definitions. It cannot decide whether every sentence of an exposition describes them accurately. The [manifest](OwnerReplay/manifest.json) lists assumptions and omissions. In particular, countable lists must be fixed in advance and the literal machine has an explicit clock. No general complexity separation follows.

Two readers assessed each of the 97 remaining mixed entries. They agreed on 63 initial labels. The [adjudication](Coverage/README.md) retained seven unchanged and two with corrections, and classified 55 as paper proofs and 33 as paper proofs with wording repairs. Together with the previous 128 decisions, this accounts for all 225 historical entries, with 33 retained and 192 moved to paper. This closes one classification exercise. It does not certify every written proof. Cross-model review is not independent human peer review.

## Dated record

- **30 December 2026 · Opening.** Verified the dispatch, the preceding receipt-only change and the [inventory](Integration/README.md). First passes used the preceding receipt or supplied statements before solution disclosure. The [steering challenge](../../reviews/phase100/A0-blind.md) and [quadratic challenge](../../reviews/phase100/C0-blind.md) separate existence from effective construction.
- **30 December · Proofs.** Integrated the signed counts, two coordinate bridges, both √34 denominators and the height bounds. The [steering audit](../../reviews/phase100/A-review.md) and [size audit](../../reviews/phase100/C1-review.md) checked the modules on Hail. The integrated audit range now ends at 100. The original preflight missed a two-digit pattern in the verification runner, corrected in a2f4125c.
- **30 December · Challenges.** The [first retrospective review](../../reviews/phase100/G-review.md) and [recheck](../../reviews/phase100/G-recheck.md) identified quantifier, figure and source-link problems. The [classification review](../../reviews/phase100/E-review.md) found that the initial verifier only accepted the opening state. The repair added an integrated comparison and corrected, among others, the assumptions in GF-199 and the exceptional cases of GF-589.
- **30 December · Replay.** A preliminary Hail build at the replay builder’s tree checked 52 types, 14 definitions, 124 modules and 15 negative fixtures. The final revision requires its own run. The verification receipt is a separate commit after the proof-source lock.
- **30 December · Integration.** Applied all 97 decisions, nine benchmark evidence alignments and the companion barrier corrections. The [integration check](../../reviews/phase100/E-integration.md) identified two further scope gaps. The [addendum](Coverage/ChangeLedger.md) records the nonzero frequency guard in BA-28 and separates the two exceptional-index statements in BA-83. Added the main GF-526 carry lemma to the axiom audit. A new H-38 horizon mutation supplements the original 15 fixture groups.
- **30 December · External inputs.** GF-193 concerns the rank-three calculation in [Kalisch et al. v1](https://arxiv.org/abs/2610.13919v1), Theorem 1. [Version 2](https://arxiv.org/abs/2610.13919v2), Theorem 3.5, treats ranks at least three and positive rational parameters with a logarithmic shift. The historical check does not cover that whole extension. For the [Borwein–Bradley formula](https://arxiv.org/abs/math/0502034), the journal text remained inaccessible for a row-by-row comparison. Neither source was upgraded.
- **30 December · Retrospective.** The [repair report](../../reviews/phase100/G-repair.md) separates the original review from the integrated edition. The archived evidence at `cce0a6d6` supports the relative and immutable reading routes. The revised criterion in Era IV quantifies over every irrational. Figure H marks the converse as open.
