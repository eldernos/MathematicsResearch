# Phase 93 · Running Results Ledger

**Current verdict (Opening, 27 December 2026):** Opened Phase 93 on `research/phase-93-absolute-normality` from dispatch commit `3072f0828fbd036f84fd2870eabb5c00796429d4` (`tree aa5affd9f872648cc97c8c90efaabb6e2b0352eb`). Wave 1 launching across isolated worktrees (`A-blind-1`, `A-blind-2`, `A1`, `A2`, `C`, `E`, `F`, `G2`), with `B`, `D` (Lean `Phase93Range*`), `G1`/`G3`, `H1`, and `H2` queued for Wave 1b once A's exponential threshold and G2's early verdict stabilize.

**Early owner priorities:**
- **Exponential base-range threshold (`A-blind-1`, `A-blind-2`, `A1`, `A2`):** Independent blind derivations followed by full reconstruction and challenge of $\lim_{N\to\infty} \frac{\log B_x(N,\epsilon)}{N} = \lim_{N\to\infty} \frac{\log B_x^*(N,\epsilon)}{N} = I(\epsilon)$ a.e.
- **Individual-source converse (`G2`):** Independent verification of the three individual-source recovery constructions for early editorial decision on `Collatz 1.0`.
- **Owner publication queue (`I1`):** Reconcile public alphaXiv status (18 public records as of Phase 92 close) and deliver an early, concise owner decision card strictly outside Git.

---

## Baseline & Provenance Pins (27 December 2026)

| Item | Pin / Digest |
| --- | --- |
| Phase 93 dispatch | `3072f0828fbd036f84fd2870eabb5c00796429d4` (`tree aa5affd9f872648cc97c8c90efaabb6e2b0352eb`) |
| Phase 92 receipt | `f7d960d003a24743be47155681524e452f19a5de` (`tree 416d85229f93a4e6674b0d6f3433d4e4035e7d7b`) |
| Phase 92 lock `C` / snapshot `S` | `55ecf91599a75f3a80d8eeb0c378df538180e2ac` / `8ec130fa9fca206136ed82ae8a56cbc2d3566427` |
| Phase 92 dispatch | `e2dc66fd92649cf05a25dd6d4fc6e9c7674de93c` |
| Remote `origin/main` | `c4cac31130434e490ffc1970884824e136cd8652` (merge-base `75c0243a559623b3b23e68ced9c41fbc029798be`, Phase 88 receipt; 140 ahead, 2 behind) |
| Baseline counts | **966** results, **359** barriers, **466** Lean modules (7 acyclic units), **6,698** declarations, **12** figures, 50 BC / 27 BF / 15 EOP / 28 OB |
| Blurb fingerprint baseline | `notes/phase93/Integration/baseline-blurbs.tsv` (966 rows) |
| Release tags & PRs | **21** original release tags intact; **0** open PRs (`#28` latest, merged) |

---

## Package Status

| Package | Exclusive Area | Scope | Status |
| --- | --- | --- | --- |
| **A-blind-1** | `reviews/phase93/A-blind-1.md` | Blind typical-growth estimate for $B_x(N,\epsilon)$ and $B_x^*(N,\epsilon)$ (definitions only) | Wave 1 launching |
| **A-blind-2** | `reviews/phase93/A-blind-2.md` | Blind challenge of candidate rate $I(\epsilon)$ (no construction supplied) | Wave 1 launching |
| **A1** | `notes/phase93/Frontier/` | Metric lower bound, rate function $I(\epsilon)$, persistent quantifiers, small-base tails, varying $\epsilon_N$ | Wave 1 launching |
| **A2** | `notes/phase93/Resonance/` | Matching upper bound via auxiliary trials, degree-$K$ trig polynomials, $O_K(N^2)$ resonance pairs, A3 extensions | Wave 1 launching |
| **B** | `notes/phase93/Effective/` | Effective computable witness attaining A, slow-growth witness (B2), auditable range calculator (B3) | Wave 1b (after A) |
| **C** | `notes/phase93/Images/` | Transformation classification, singular Cantor $X=\sqrt{1+Y}$ & $1/(1+Y)$, exact $\mathbb{Q}+\mathbb{Q}t^2$ exception set, C3 effectivity | Wave 1 launching |
| **D** | `notes/phase93/Geometry/` + `NormalityChecker/Phase93Range*.lean` | Tested implication hierarchy, collapse/separation controls, convergence moduli, Lean 4 formal core | Wave 1b (after A & C) |
| **E** | `notes/phase93/Sources/` + `notes/phase93/Applications/` | Independently motivated examples & literature overlap (E1), unchanged constants & first-bad-radix upper bound (E2) | Wave 1 launching |
| **F** | `notes/phase93/Coupled/` | Coupled $(3,1)$ & $(5,1)$ two-partner stationary slope entropy ($\mathrm{Hyp}_{\mathrm{ent}}$) | Wave 1 launching |
| **G** | `notes/phase93/Encoding/` (+ Lean if needed) | G2 early individual-source converse (Wave 1); G1 all-base normal outputs & G3 poly-time sparse overhead (Wave 1b) | G2 Wave 1 / G1,G3 Wave 1b |
| **H1, H2** | `notes/phase93/Primes/`, `notes/phase93/Binary/` | H1 continuing unreset prime covariance; H2 binary Champernowne residual family R1 | Wave 1b |
| **I** | Shared integration + private owner delivery outside Git | Early owner posting card, registry/site/review/Hail closeout & private manuscripts | Active |

---

## Dated Corrections & Review Log

- **2026-12-27 (Opening):** Verified all Phase 92 and Phase 93 baseline pins (`f7d960d0`, `55ecf915`, `8ec130fa`, `e2dc66fd`, `3072f082`), live remote state (`origin/main = c4cac311`, 0 open PRs, 21 release tags), and 966-row blurb baseline. Preserved all paused routes (`ln 2` `BA-351`/`BA-355`, natural reciprocal primes `BA-352`, Pell, Stoneham, 4/11, $\pi/e$, prime-pool Fourier). Cross-model review is not independent human peer review; finite computations certify only their stated finite facts.
