# Research history

> **Snapshot at Phase 46.** This document has not been updated since. For current results see the [state of the project](state.md), [docs/results.md](results.md) and the [running review](../review/Review.html).

The project began with an attempt to understand the binary digits of ln 2 through the arithmetic of its rational approximations. It grew into the study of when arithmetic structure forces or prevents normality. This page records the verified checkpoints. The mathematics itself is presented by topic in the [README](../README.md) and the [result index](results.md), independently of this chronology.

Each checkpoint is a commit on which the full [verification](verification.md) passed. The tags are permanent.

| Checkpoint | Commit | Date | Main advance |
| --- | --- | --- | --- |
| 1 | [`40aaa6d`](https://github.com/eldernos/MathematicsResearch/tree/research-checkpoint-1) | 2026-11-23 | Prime cancellation and denominator growth for ln 2 |
| 2 | [`4b8eec0`](https://github.com/eldernos/MathematicsResearch/tree/research-checkpoint-2) | 2026-11-23 | Binary classification of finite component sums; nonnormal sums of normal numbers in every radix; corrected tails for ln 2 |
| 3 | [`a11e0aa`](https://github.com/eldernos/MathematicsResearch/tree/research-checkpoint-3) | 2026-11-23 | Cyclotomic classification of prime-parameter Stoneham sums and their subsequential distributions |
| 4 | [`8a3ab43`](https://github.com/eldernos/MathematicsResearch/tree/research-checkpoint-4) | 2026-11-23 | Binary discrepancy and digit transitions; middle-third visits for ln 2 |
| 5 | [`91b4a2d`](https://github.com/eldernos/MathematicsResearch/tree/research-checkpoint-5) | 2026-11-23 | Binary normality of the {2, 5} localized logarithm |
| 6 | [`bce780b`](https://github.com/eldernos/MathematicsResearch/tree/research-checkpoint-6) | 2026-11-23 | Mixed two-generator localized logarithms |
| 7 | [`881bd64`](https://github.com/eldernos/MathematicsResearch/tree/research-checkpoint-7) | 2026-11-23 | Discrepancy rates for mixed localized logarithms; composite generators |
| 8 | [`8bf9f04`](https://github.com/eldernos/MathematicsResearch/tree/research-checkpoint-8) | 2026-11-24 | Exact arithmetic discrepancy on finite supports; prime survival in logarithm models |
| 9 | [`6fe8408`](https://github.com/eldernos/MathematicsResearch/tree/research-checkpoint-9) | 2026-11-24 | Research survey and complete theorem directory |
| 10 | [`ab0e612`](https://github.com/eldernos/MathematicsResearch/tree/research-checkpoint-10) | 2026-11-24 | Signed-shell discrepancy, half-rate ln 2 series, joint prime failures |
| 11 | [`a09e011`](https://github.com/eldernos/MathematicsResearch/tree/research-checkpoint-11) | 2026-11-24 | Polynomial images of Stoneham numbers; the finite-support dichotomy; signed spectrum and translations |

After Checkpoint 11 the joint uniformity of distinct Stoneham powers ([ST-05](results.md#st-05)) was formalized during manuscript preparation, and the repository was reorganized as a research portal.

## Detailed phase records

The research notes keep the original phase statements, verification and review records, including results later superseded.

- [Phase 11 results and evidence](../notes/results.md#phase-11)
- [Phase 10 results and evidence](../notes/results.md#phase-10)
- [Comparisons with the literature by phase](../notes/reviewers.md#phase-10-comparisons)

## Later research checkpoints

- **Phases 13–19.** Arithmetic classifications of Stoneham and Lambert expansions, rational-orbit limits, exact discrepancy spectra, and synthetic expansions. [Phase 13](../notes/phase13/README.md) · [Phase 17](../notes/phase17/README.md) · [Phase 18](../notes/phase18/README.md) · [Phase 19](../notes/phase19/README.md)
- **Phases 20–29.** Generating-function digit laws, protected denominators, reciprocity, constructive normality and joint constraint certificates. These stages developed the permanent benchmark and atlas records. [Phase 20](../notes/phase20/README.md) · [Phase 24](../notes/phase24/README.md) · [Phase 28](../notes/phase28/README.md) · [Phase 29](../notes/phase29/README.md)
- **Phase 30.** Calibrated convergence and exact innovation certificates. [Phase 30](../notes/phase30/README.md)
- **Phase 31.** Arithmetic innovation laws, a computable cap-two field tower and marked entropy transfer. [Phase 31](../notes/phase31/README.md)
- **Phase 32.** Power-radix discrepancy, arithmetic information laws and factorial carry invariance. [Phase 32](../notes/phase32/README.md)
- **Phase 33.** Many-source Lambert collisions, an effective quantitative selection, and actual arithmetic word and discrepancy estimates. [Phase 33](../notes/phase33/README.md) · [Consolidation record](../notes/consolidation-phase33/README.md)

## Phases 34–61 and the former README chronicle

Detailed phase-by-phase summaries from Phases 34–61 are preserved with all original proof links, evidence labels and historical bounds:

- **Phases 41–61 (verbatim former README chronicle).** [Phase-by-phase chronicle](history-phases.md):
  - [Phases 58–61](history-phases.md#phase-61): all-radix discrepancy-gap divergence for π and log 2, sparse bases-2/16 sharpness and closed external Lean drivers, all-radix quadratic nonzero-digit laws, unconditional binary *N*<sup>1/10</sup> overshoot, non-monic and conditional *abc* radical modules, and multi-base discrepancy-sum laws.
  - [Phases 50–57](history-phases.md#phase-57): quadratic binary convolution bounds (`23/20` in Lean, 435-leaf certificate on paper), sharp Farey word-recurrence multipliers, Euler dyadic and ternary Padé floors, and orbit-collapsed Fourier thresholds.
  - [Phases 47–49](history-phases.md#phase-49): kernel-verified Jacobi triple product and exact binary word coverage of Euler's cubed product, divisibility-chain Lambert actual-digit spectra and Cantor pair-frequency fibres.
  - [Phases 41–46](history-phases.md#phase-46): strict Lambert chain simple nonnormality, cross-radix Stoneham power-saving discrepancy, arithmetic balance, positive dyadic logarithm partitions, and finite-order *q*-series automata.
- **Phases 33–46 and Theorems I–V (principal statements).** [Principal results](principal-results.md): [Phase 46](principal-results.md#phase-46-results) · [Phase 45](principal-results.md#phase-45-results) · [Phase 44](principal-results.md#phase-44-results) · [Phase 43](principal-results.md#phase-43-results) · [Phase 42](principal-results.md#phase-42-results) · [Phase 34](principal-results.md#phase-34-results) · [Through Phase 33](principal-results.md#results-through-phase-33) · [Flagship statements](principal-results.md#flagship-statements) · [Theorems I–V](principal-results.md#principal-theorems).

## README anchor compatibility

When the front-page [README](../README.md) was condensed into a mathematical reference, permanent section anchors referenced across the repository and external links were retained directly on the README:

- Retained natively as README headings: [`#results-by-topic`](../README.md#results-by-topic), [`#research-papers`](../README.md#research-papers), [`#reproduce-and-review`](../README.md#reproduce-and-review), [`#complete-declaration-directory`](../README.md#complete-declaration-directory), [`#research-objectives`](../README.md#research-objectives), [`#mathematical-tools`](../README.md#mathematical-tools), [`#open-problems-and-limitations`](../README.md#open-problems-and-limitations), [`#corrections-prior-art-and-collaboration`](../README.md#corrections-prior-art-and-collaboration), and [`#how-the-research-was-done`](../README.md#how-the-research-was-done).
- Retained via explicit HTML compatibility anchors in the README's collapsed history index: `#classical-targets-status`, `#attribution-citation-and-contributing`, `#distribution-terminology`, `#reading-paths`, `#two-statements-to-begin-with`, `#two-frontiers-force-an-exact-word-frequency`, `#principal-theorems`, `#flagship-statements`, `#phase-34-results`, `#results-through-phase-33`, `#theorem-i-polynomial-images-of-stoneham-numbers` through `#theorem-v-discrepancy-under-translation-and-addition`, and `#phase-42-results-across-the-four-research-objectives` through `#phase-46-results-across-the-four-research-objectives`.
- **Documented GitHub Markdown exception for long Unicode phase-heading slugs (Phases 47–61).** In the former README, the headings for Phases 47–61 and the Erdős–Borwein lead generated long GitHub slugs containing Unicode characters (`π`, `φ`, `β₂`, `²`, `–`, `ő`). Because GitHub's HTML sanitizer strips or normalizes non-ASCII `id` attributes differently from generated heading slugs, those legacy headings live verbatim with their native GitHub slugs in [docs/history-phases.md](history-phases.md), alongside short stable anchors [`#phase-47-48`](history-phases.md#phase-47-48) through [`#phase-61`](history-phases.md#phase-61) and [`#the-ordinary-erdősborwein-values-e4-e8-e16-and-critical-e2`](history-phases.md#the-ordinary-erdősborwein-values-e4-e8-e16-and-critical-e2).

The full development history is in the [commit log](https://github.com/eldernos/MathematicsResearch/commits/main). The research conversation that guided the early phases is [archived as a shared transcript](https://chatgpt.com/share/6b04aebe-d930-83e9-9175-772054b7d221).
