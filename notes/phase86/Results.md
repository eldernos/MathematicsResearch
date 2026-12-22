# Phase 86 · Effective normality, shared series and the original constants

**Current verdict, 22 December 2026.** No new conclusion on the digits of unchanged ln 2, ln 3, π, π² or ζ(3) has been established at this checkpoint. Phase 86 research claims remain **Open** until reviewed. The [Phase 85 handoff](../phase85/Results.md) and [verification receipt](../../reviews/phase85/Verification.md) give the prior evidence. Finite checks establish only their stated finite facts. Cross-model review is not independent human peer review.

The [deterministic transfer](../phase85/Formal/Deterministic.md) proves normality from a bound on the true retained phase sums through every prefix. The [random theorem](../phase85/Formal/README.md) uses a different block width. No random outcome on that schedule can stand in for the computed partition. Taking every class restores the full series, outside the nonconstant-pattern conclusion.

## Questions and interfaces

| Lane | Starting evidence | What must be checked |
| --- | --- | --- |
| A · Lean | LS-44, LS-48 | Compute the actual labels, then prove the retained-prefix bound. Record any unsolved premise with its Lean type. |
| B · Selection | LS-44, LS-47, LS-50 | Separate a finite reassignment (Seed), an early optimizer with a recomputed history (Early), and a wider asymptotic schedule (Wide). |
| C · Separation | LS-49 | Seek a degree recursion independent of a search for the value being bounded. Start with LS-44 at zero background. |
| D · Mixed sources | LS-47 | Order equal-radix contributions by surviving inverse powers. Check the exact earlier terms and the first cancellation. |
| E · Endpoints | LS-38, LS-41 | Verify totals and exceptional rows independently. Use D only for jointly distributed pieces on a compatible law. |
| F · Original ln 2 | LS-46, GF-545, BA-337 | Compare protected digits and restored blocks. Test the actual initialized count separately. |
| G · Reader | 860 registered results | Review a sample before migration. Compare each summary to its statement, scope and proof. |
| H · Diagnostics | [Linux publisher review](../../reviews/phase85/G2-recheck-3.md) | Test sanitized stage receipts and interruption solely with synthetic inputs. |
| I · Publication | Prior candidate decisions | Manual-only inventory, proof review and private preparation. No uploads or authenticated actions. |
| J · Integration | [Dispatch](../../docs/phase86-dispatch.md) | Reconcile proofs and evidence, verify on Hail and prepare a merge assessment. |

## First submissions under review

The following are submitted claims. The separate finite checks do not settle them.

| Work | Source at integration | Evidence to check |
| --- | --- | --- |
| [Early and Seed](Selection/Early/README.md) | `639600a8` | Early gives a strict score choice at slot 15. Its next winner changes from 102 to 021 when the earlier permutation is forced to 012. Seed changes three positions only. Compare their histories before transferring LS-44. |
| [Wide](Selection/Wide/README.md) | `c3223011` | The proposed count is of order *X* log log log *X* / log *X*. The stronger order *X* / log *X* for WideFast has a smaller test family. Review the mesh and costs separately. |
| [Separation](Separation/README.md) | `97fb279d` | A proposed degree recursion gives a uniform precision bound for LS-44 without searching at the target value. Its coefficient-field estimate is under independent review. |
| [Equal-rate sources](Mixed/README.md) | `d96f2222` | The proposed rule keeps both adjacent terms in one packet. Check duplicate sources and the first surviving inverse power before applying the mixed estimate. The [Lean comparison](../../NormalityChecker/Phase86EqualRate.lean) addresses finite steps only. |
| [Reader](Reader/Site/Replay.md) | `3e13a618` | The site prototype was tested on temporary data. Final coverage must use the actual registry. |
| [Recovery diagnostics](ReleaseEngineering/README.md) | `bb2e15c8` | The synthetic replay passed 86 tests per mode with networking disabled. The engineering review is outstanding. |

## Baseline

The [machine-readable comparison](Integration/baseline.json) reads the committed trees. Counts of declarations here come from the manifest. The roster order and content are unchanged between the Phase 85 receipt and dispatch.

| Revision | Results | Barriers | Lean modules | Named theorems and lemmas |
| --- | ---: | ---: | ---: | ---: |
| Main at `78231391` | 797 | 309 | 379 | 5,336 |
| Phase 85 and dispatch | 860 | 337 | 403 | 5,792 |

The fixed rosters contain 50 constants, 27 families, 15 external problems and 28 occurrence targets. The dispatch links the real Phase 85 receipt. The eight inherited portal warnings concern GF-483, GF-526, GF-529, GF-543, GF-549 and GF-557 through GF-559.

## Change history

- **First integrations.** The coordinator replayed Early, Separation and the baseline at `bb2e15c8` in both isolated Python modes on Hail. Both outputs matched each fixture. The offline publisher replay also matched all ten synthetic workflow choices in both modes. The [reviewer map generator](Integration/README.md) produced identical outputs across modes, covering the 63 results and 456 public declarations added between main and dispatch. The live site lacked LS-39 through LS-50 at the initial check.

- **22 December 2026.** The clean dispatch `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`, tree `d2fc5f89bde019bede0769082a802c6ec604016c`, matches the supplied file (SHA-256 `b1c73e1008e85633353a193d2c6660b7627acfb82667e91e9f770345fbd6a951`). Its parent is the Phase 85 receipt `5dc8861ffd65d96256ae3cc0ebbdc63cdee04a5f`, tree `83fe7f25810982413cf88dd1470a807611fa74b1`, after snapshot `22bfd476` and lock `b31fefe0`. The remote Phase 85 branch matched that receipt. Main was `7823139193cb44a1836ba78dd343b43c3e3334b5`, 361 commits behind dispatch. All 21 local tag objects matched the remote. History was complete, with 485 worktrees before the first 13 isolated assignments. Private manuscript history stays separate from research.
- **Baseline replay.** On Hail, Lean 4.36.0 and Python 3.14.4 were available. From the repository root run `python3 -I -B notes/phase86/Integration/inventory.py` and repeat with `-O`. Both outputs matched the baseline SHA-256 `3c59c29abc412b74d9344c108bb3cfdaced295ffd6984b10a3cde8e78a3d0605`. Use `--candidate HEAD` for the subsequent comparison. No evidence label was changed.
