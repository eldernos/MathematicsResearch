# Phase 86 · Effective normality, shared series and the original constants

**Current verdict, 22 December 2026.** There is a quantitative result on unchanged ln 2. Among the first *N* binary shifts, at least a constant times log *N* shifts put the fractional part in [106/257, 151/257]. At the same starts its triple stays at distance at least 61/257 from an integer. [The proof](Logarithm/Literal.md) also gives [moving thresholds](Logarithm/Moving.md) with a smaller guaranteed count. These are paper proofs. The stronger proportional-window conclusion uses an unrefereed external input. Positive lower density and infinitely many ternary ones remain open. There is no new digit law here for unchanged ln 3, π, π² or ζ(3).

**Kernel-verified.** The [Bin program](Deterministic/README.md) computes a single partition for which every bounded nonconstant integer weighting gives a sum normal in every integer base. The first nonzero label occurs near 3²¹⁶. This is a different algorithm from [LS-44](../phase85/Efficient/README.md). Its histogram proof discharges [LS-48](../phase85/Formal/Deterministic.md) without choosing a random outcome. It does not prove a polynomial running time. Selecting every class is a constant row and restores ln 2.

See the [previous handoff](../phase85/Results.md) and [verification receipt](../../reviews/phase85/Verification.md). Finite checks establish only their stated finite facts. Cross-model review is not independent human peer review.

## What changed

[All 16 results](../../docs/digest/phases-2.md#phase-86) · [Linear and mixed proofs](../../docs/digest/id/ls-51-75.md) · [Genuine binary shifts](../../docs/digest/id/cc-76-100.md) · [Reader checks](../../reviews/phase86/Reader/README.md) · [External inputs](../../reviews/phase86/ExternalInputs.md)

**Constructed values.** Pair adjacent terms so a single label controls both. For equal exponential rates the first surviving inverse power sets the time window. The [five-coordinate result](Endpoints/README.md) applies to the original equal-rate selection. With a [separate harmonic selection](Endpoints/Harmonic.md), any seven nonempty proper label sets give seven jointly absolutely normal numbers. They can even be the same set. This gives one random theorem and a separate deterministic theorem. Neither identifies two computed streams.

**Why the distinction matters.** For the polynomial allocation one needs at least 2, 6 and 14 different proper unions to expose the formal ln 2, π² and ζ(3) coefficients. For the additive allocation a complementary pair already recovers every total. No independence of those totals is assumed. A bound shared with the negative defect cannot prove cancellation through their common prefix ([BA-339](../../docs/barriers.md#ba-339)).

**What fails for ln 2.** A single shift common to both partial sums can still prescribe any binary word shorter than (1−ε) times the cutoff divided by ln 2, even with the two denominator histories and native low digits preserved ([BA-338](../../docs/barriers.md#ba-338)). It varies across scales. Stop that relaxation. Try instead to sum waiting times on consecutive genuine returns. For each fixed positive power A the [uniform wait](Logarithm/Moving.md) gives at least order log N divided by log log N visits within a margin N to the power −A of the limiting threshold, with the corresponding tripled test. The proof gives no visit exactly at the limit.

**Size and scope.** The inventory reaches 876 results and 339 barriers, up 16 and two from the dispatch. The 413 modules contain 5,867 indexed theorems and lemmas. The fixed benchmark lists and their statuses are unchanged. Only evidence links were added at BC-08, BC-09, BC-10, BC-12 and BC-22. The [directions](../../docs/research-directions.md) give the next tests.

## Reviewed evidence and open questions

| Work | Integration | Evidence and boundary |
| --- | --- | --- |
| [Bin](Deterministic/README.md) | `4398667f` | [Review](../../reviews/phase86/A-review.md) accepted the nine modules. [normal_patterns](../../NormalityChecker/Phase86DetNormal.lean) proves the full linear conclusion. |
| [Seed and Early](Selection/Early/README.md) | `639600a8`, `f32815b5` | [Paper proof](../../reviews/phase86/B1-review.md) and [finite certificate](../../reviews/phase86/B1-computation.md). The earlier birth bound fails for the first two positive labels. |
| [Wide](Selection/Wide/README.md) | `c3223011`, `02472f79` | [Proof](../../reviews/phase86/B2-review.md) and [cost review](../../reviews/phase86/B2-cost.md). The linear-width conclusion has a restricted family. |
| [Separation](Separation/README.md) | `f32815b5` | [Independent recheck](../../reviews/phase86/C-recheck-1.md) upheld the total-degree count and factorial estimate. The [transfers](Separation/Transfers.md) passed a [separate review](../../reviews/phase86/BC-review.md). The bound is primitive recursive and can be immense. |
| [Equal-rate series](Mixed/README.md) | `d96f2222`, `e18137d9` | [Analytic review](../../reviews/phase86/D-review.md) and [selector review](../../reviews/phase86/D-selector.md). Zero background, with separate algorithms. [Finite Lean comparisons](../../NormalityChecker/Phase86EqualRate.lean) support only the algebra. |
| [Initialized heads](Logarithm/README.md) | `87efe445`, `9410781d`, `4bfe7351` | [Literal visits](../../reviews/phase86/F-literal.md), [uniform wait](../../reviews/phase86/F-moving.md), [replacement history](../../reviews/phase86/F-history.md) and [blind reconstruction](../../reviews/phase86/F-independent.md). Substitute heads do not prove a positive frequency for the original. |
| [Allocations](Endpoints/README.md) | `3b15ab2b`, `b5365088`, `2bb7227b` | [Complementary rows](../../reviews/phase86/E-recheck-1.md) and [harmonic recheck](../../reviews/phase86/E-harmonic-recheck.md). For EqualRate86 the harmonic prefix estimate is missing. Polynomial dependence on the harmonic coordinates remains open. |

**Algorithms.** Seed edits individual labels after the original run. Early optimizes at slot 15 and recomputes every subsequent choice. Forcing the identity there changes the next winning permutation from 102 to 021. These are finite facts, including the 128-bit examples. Wide gives a per-class count bounded by a constant times X log log log X / log X. WideFast reaches order X / log X on fewer tests. Neither establishes the all-thin target. The costs are polynomial in the numerical index, with no claim of practical access to late digits.

## Baseline

The [machine-readable comparison](Integration/baseline.json) reads the committed trees. Counts of declarations here come from the manifest. The roster order and content are unchanged between the Phase 85 receipt and dispatch.

| Revision | Results | Barriers | Lean modules | Named theorems and lemmas |
| --- | ---: | ---: | ---: | ---: |
| Main at `78231391` | 797 | 309 | 379 | 5,336 |
| Phase 85 and dispatch | 860 | 337 | 403 | 5,792 |

The fixed rosters contain 50 constants, 27 families, 15 external problems and 28 occurrence targets. The dispatch links the real Phase 85 receipt. The eight inherited portal warnings concern GF-483, GF-526, GF-529, GF-543, GF-549 and GF-557 through GF-559.

## Change history

- **Closeout.** The [reader recheck](../../reviews/phase86/G-recheck.md) accepted the repaired build. The three minor follow-ups in `8eaf21c9` add digest routes, test rejected overlays and keep backups on a second interruption. All 107 reader tests and 27 verification-runner tests passed. The [publisher recheck](../../reviews/phase86/H-recheck-2.md) closed the compound-fault issue with 90 synthetic tests and ten workflow comparisons per mode. No live publication attempt was made. The [outgoing review](../../reviews/phase86/Outgoing.md) identified nonportable print links, fixed in `52dbc5e4`. The initial full run exceeded the 900-second aggregate unit-test budget even though the separate suite passed. The revised budget gives the suite 1,800 seconds and individual Python checks 900. The receipt records the fresh locked run.

- **Integrated candidate.** At `0d52a373` all 876 results, the two barriers and the seven-coordinate extension are registered. At `5c457a8c` the final clarity edits and the first engineering repairs are incorporated. All nine finite transcripts matched in both isolated modes on the unchanged checker sources. The [recovery decision tree](ReleaseEngineering/README.md) is based on synthetic faults only. See [publication status](../../reviews/phase86/Publication.md) and [merge assessment](../../reviews/phase86/MergeReadiness.md). The Phase 86 receipt follows the lock and belongs to the next chronology refresh.

- **Second integration.** The full Hail build at `19603735` passed with 413 modules, 5,867 public theorems and lemmas and 259 newly audited declarations. The original LS-44 nonlinear formalization remains open. The indexed labels in the early example are actual outputs of Early. The toy tree in Bin checks a separate abstract step. The [publisher review](../../reviews/phase86/H-review.md) requested persistence repairs, integrated in `94946ea9` and awaiting recheck. The first [reader sample](../../reviews/phase86/G-pilot.md) was revised before backfill.

- **First integrations.** The coordinator replayed Early, Separation and the baseline at `bb2e15c8` in both isolated Python modes on Hail. Both outputs matched each fixture. The offline publisher replay also matched all ten synthetic workflow choices in both modes. The [reviewer map generator](Integration/README.md) produced identical outputs across modes, covering the 63 results and 456 public declarations added between main and dispatch. The live site lacked LS-39 through LS-50 at the initial check.

- **22 December 2026.** The clean dispatch `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`, tree `d2fc5f89bde019bede0769082a802c6ec604016c`, matches the supplied file (SHA-256 `b1c73e1008e85633353a193d2c6660b7627acfb82667e91e9f770345fbd6a951`). Its parent is the Phase 85 receipt `5dc8861ffd65d96256ae3cc0ebbdc63cdee04a5f`, tree `83fe7f25810982413cf88dd1470a807611fa74b1`, after snapshot `22bfd476` and lock `b31fefe0`. The remote Phase 85 branch matched that receipt. Main was `7823139193cb44a1836ba78dd343b43c3e3334b5`, 361 commits behind dispatch. All 21 local tag objects matched the remote. History was complete, with 485 worktrees before the first 13 isolated assignments. Private manuscript history stays separate from research.
- **Baseline replay.** On Hail, Lean 4.36.0 and Python 3.14.4 were available. From the repository root run `python3 -I -B notes/phase86/Integration/inventory.py` and repeat with `-O`. Both outputs matched the baseline SHA-256 `3c59c29abc412b74d9344c108bb3cfdaced295ffd6984b10a3cde8e78a3d0605`. Use `--candidate HEAD` for the subsequent comparison. No evidence label was changed.
