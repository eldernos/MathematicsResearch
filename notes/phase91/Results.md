# Phase 91 · Running Results Ledger

**Current verdict:** Wave 1 dispatched from commit `fc901ae5f1647d6aa633f4f55260f3a5a332d71b` (`tree 16f9ffd045fb4cf3efe49bd1d91f6b00ae8a9f2c`) on `research/phase-91-arithmetic-transformations`.

**Strongest theorem so far:** Pending Wave 1–3 independent reconstructions, cross-family reviews, and Hail verification.

**Owner implications (early snapshot):**
- `Field 1.0` (`50ab304ef9d28e64abfdd60f769bbda8621f94fbbd13ea6371b2bdaf279b17f4`): Phase 90 branch pushed; links live at `496fd028`. Pending owner rights/disclosure sign-off, private queue check, and scope-shorthand check (`E = Q(W_0, W_1, ...)` vs coefficient field `Q(ln 2)`).
- `Profile 2.0` (`02987f32490297c41f5e3b18de218380a0f0b91650c7ab279b819ea4bd0cc0d6`): Same-ID revision of `2612.signed-discrepancy-binary-champernowne` (v1). Pending A1's independent verdict on rational-minimizer rigidity and owner sign-off.
- `Collatz` draft: Pending B1/B2 independent reconstruction, lossless encoding verdict, and cross-family review.

**First missing estimate / open boundary:** To be populated as packages A–G report.

---

## Baseline & Provenance Pins (26 December 2026)

| Item | Pin / Digest |
| --- | --- |
| Phase 91 dispatch | `fc901ae5f1647d6aa633f4f55260f3a5a332d71b` (`tree 16f9ffd045fb4cf3efe49bd1d91f6b00ae8a9f2c`) |
| Phase 90 receipt | `839efdb8fcbd9fd18d306e78540d074de41e467d` (`tree fcd34a35f6d1d5ac6c7d2bde9550558ef2936ea9`) |
| Phase 89 receipt | `d5dc80de1f326dd239d5dbde65f5d08aabc14926` (`tree 7d45e3a6a92632a87db9ce2301a812e088f6c42c`) |
| Remote `origin/main` | `c4cac31130434e490ffc1970884824e136cd8652` (`tree bd37fb7d28c51ec5245b4f74fad2ec22cd55d83b`) |
| Baseline counts | 950 results, 353 barriers, 456 Lean modules (7 units), 6,356 declarations, 50 BC / 27 BF / 15 EOP / 28 OB |
| Blurb fingerprint baseline | `notes/phase91/Integration/baseline-blurbs.tsv` (950 rows) |
| Release tags | 21 original tags preserved; zero open PRs at dispatch |

---

## Package Status

| Package | Scope | Status |
| --- | --- | --- |
| **A** (`notes/phase91/Binary/`) | Binary Champernowne optimizer rigidity (blind derivation first, then A2 structural analysis) | Wave 1 dispatched |
| **B1** (`notes/phase91/Collatz/Core/`, `Primes/`, Lean cut module) | Independent Collatz probability lemma & prime/continuing reconstruction + Lean port | Wave 1 dispatched |
| **B2** (`notes/phase91/Collatz/Edits/`) | Genuine lossless sparse Collatz encoding (reservation + near-synchronous $N+o(N)$ decoder) | Wave 1 dispatched |
| **C** (`notes/phase91/Distance/`) | Digit geometry of LS-82 computable field + Collatz sparse-edit intersection | Wave 1 dispatched |
| **D** (`notes/phase91/Transducers/`) | Generalized 2-adic affine transducers beyond shortcut Collatz | Queued after B1 interface |
| **E** (`notes/phase91/FieldLean/`, `NormalityChecker/Phase91Field*.lean`) | Multivariate guard formalization on one selector in Lean 4 on Hail | Wave 1 dispatched |
| **F** (`notes/phase91/Ternary/`) | Ternary Champernowne signed profile and star-vs-extreme separation | Wave 1 dispatched |
| **G** (`notes/phase91/Logs/`) | Two unresolved initialized logarithm mechanisms (`History` §D2, `CrossBase` §F3) | Queued (Wave 1b) |
| **H** (Coordinator) | Manuscripts, attribution, registry/portal/review integration, Hail verification & receipt | Active |

---

## Dated Corrections & Review Log

- **2026-12-26 (Opening):** Inherited scope boundaries verified before Wave 1: `LS-82` field is $E = \mathbb{Q}(W_0, W_1, \dots)$ (generators algebraically independent over $\mathbb{Q}(\ln 2)$; normality/exponent-2 theorem is over $\mathbb{Q}$, not $\mathbb{Q}(\ln 2)$); `BC-01` = $\sqrt{2}$, `BC-08` = $\pi$, `BC-09` = $\ln 2$, `BC-48` = ordinary decimal concatenation of primes; `GF-648` exception-free linear onset vs `BA-351` superlinear onset kept strictly distinct; lossless Collatz encoding requires exact recovery of unedited input $A$ from $E$ alone.
