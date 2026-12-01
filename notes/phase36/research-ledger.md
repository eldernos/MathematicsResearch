# Phase 36 research and assignment ledger

Phase 36 starts from the verified Phase 35 head `4f395ec6d521132d9c0a890c9ed2c083138691c0` on branch `research/phase-36-constraint-closure`. The Phase 35 full Hail gate commit is `0acb7484555c40ce0429fb73cda10b2de04f071f` (tree `eb2934a3e9a9f0711683219e779bd9f2f536957b`); commits `910a8f8`, `e6647da`, and `4f395ec` add only review dispositions, documentation, mobile layout fixes, and a site regression test (Lean sources, proofs, and dependency pins are unchanged).

- **Research coordinator:** Gemini 4 Neon (High) via Antigravity (`antigravity/gemini-4-neon`, `thought_level=high`).
- **Primary research models:** GPT-6.2 Sol (`codex/gpt-6.2-sol`, `reasoningEffort=xhigh`) and Claude Sonnet 5.5 (`claudeAgent/claude-sonnet-5-5`, `effort=high`).
- **Evidence policy:** Strict separation of `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, and `Open`. Cross-provider AI review is not independent human peer review.

## Wave I assignments (active)

| ID | Tracks | Model & effort | Isolation | Status | Deliverable |
|---|---|---|---|---|---|
| `W1-A-Gemini` | Track A (Global constraint closure) | Gemini 4 Neon High | Main Phase 36 branch | `completed (ee56085, 534727f)` | `notes/phase36/constraint-closure.md`, `scripts/phase36_constraint_closure.py`, `scripts/research_tools.py` |
| `W1-B-Sol` | Track B (Ordinary E(4)/E(2) analytic) | GPT-6.2 Sol xhigh | Worktree | `completed (436feabe)` | `notes/phase36/w1-lambert-ordinary-sol.md`, `scripts/phase36_lambert_ordinary_sol.py` |
| `W1-B-Sonnet` | Tracks B & D (Structural/transducer/LP) | Claude Sonnet 5.5 High | Worktree | `completed (ae39b7b2)` | `notes/phase36/w1-lambert-structural-sonnet.md`, `scripts/phase36_lambert_structural_sonnet.py` |
| `W1-CD-Sol` | Tracks C & D (Squarefree diagonal & signed analytic) | GPT-6.2 Sol xhigh | Worktree | `recovered & verified` | `notes/phase36/w1-squarefree-signed-sol.md`, `scripts/phase36_squarefree_signed_sol.py` |
| `W1-E-Sol` | Track E (ln 2 analytic: Taylor mean, growing-D, CR-07) | GPT-6.2 Sol xhigh | Worktree | `completed (4a9e8bac)` | `notes/phase36/w1-log2-analytic-sol.md`, `scripts/phase36_log2_analytic_sol.py` |
| `W1-E-Sonnet` | Track E (ln 2 creative representations & multi-clock entropy) | Claude Sonnet 5.5 High | Worktree | `completed (14991c1b)` | `notes/phase36/w1-log2-creative-sonnet.md`, `scripts/phase36_log2_creative_sonnet.py` |
| `W1-FG-Sol` | Tracks F & G (e factorial escape, pi, zeta(3), quadratics) | GPT-6.2 Sol xhigh | Worktree | `recovered & verified` | `notes/phase36/w1-classical-efg-sol.md`, `scripts/phase36_classical_efg_sol.py` |
| `W1-HI-Sonnet` | Tracks H & I (Cyclotomic spectra, deterministic transfer, entropy floor) | Claude Sonnet 5.5 High | Worktree | `completed (a76d1fdc)` | `notes/phase36/w1-spectra-transfer-sonnet.md`, `scripts/phase36_spectra_transfer_sonnet.py` |
| `W1-JK-Sol` | Tracks K & J (Reciprocal Stoneham/Lambert, E_2^2, cap-two windows) | GPT-6.2 Sol xhigh | Worktree | `recovered & verified` | `notes/phase36/w1-cap2-reciprocal-sol.md`, `scripts/phase36_cap2_reciprocal_sol.py` |
| `W1-L-Sonnet` | Track L (Literature/Menon audit & 50-constant exploratory scan) | Claude Sonnet 5.5 High | Worktree | `completed (c681fb49)` | `notes/phase36/w1-literature-exploratory-sonnet.md`, `scripts/phase36_exploratory_sonnet.py` |
| `W1-D-Gemini` | Track D+ ($E_+(2^k)$ binary simple nonnormality & 1/3 asymptotic law) | Gemini 4 Neon High | Worktree | `completed (5326ed50)` | `notes/phase36/w1-eplus-simple-nonnormality-gemini.md`, `scripts/phase36_eplus_asymmetry.py` |

## Wave II assignments (active)

| ID | Scope | Model & effort | Isolation | Status | Deliverable |
|---|---|---|---|---|---|
| `W2-R1-Sonnet` | Adversarial reconstruction of `W1-CD-Sol` ($E_+(2^k) \to 1/3$, $E^*(2^k)$ gaps, $E^*(2)$ seam) | Claude Sonnet 5.5 High | Worktree | `completed & repaired (50216af -> fc2cee9): 0 Critical, 5 Moderate, 6 Minor — all headline theorems survived` | `notes/phase36/reviews/r1-squarefree-signed-sonnet.md` |
| `W2-R2-Sol` | Adversarial reconstruction of `W1-HI-Sonnet` (cyclotomic realization H1–H5, transfer I1–I3) | GPT-6.2 Sol xhigh | Worktree | `completed & repaired (6836567b -> fc2cee9): H1–H3, U/13, sqrt(d), I3.1, I1.1 survived; H4/H5/I3.3/I2.2 repaired` | `notes/phase36/reviews/r2-spectra-transfer-sol.md` |
| `W2-R3-Sonnet` | Adversarial reconstruction of `W1-E-Sol` ($\ln 2$) & `W1-FG-Sol` ($e, 1/e, e^2, \pi, \zeta(3)$, quadratics, Cahen) | Claude Sonnet 5.5 High | Worktree | `completed & repaired (c184c31d): 0 Critical, 2 Moderate (G3 index shift, F2 lemmas), 7 Minor — Cahen & ln 2 & e all survived` | `notes/phase36/reviews/r3-classical-efg-e-sonnet.md` |
| `W2-R4-Sol` | Adversarial reconstruction of `W1-E-Sonnet` & `W1-B-Sonnet` + Wave II Track B $E(4)/E(8)/E(16)$ discrepancy sharpening | GPT-6.2 Sol xhigh | Worktree | `completed & repaired (33481234): D+(E(4))<0.929, D+(E(8))<0.869, D+(E(16))<0.844; R4 repairs applied` | `notes/phase36/reviews/r4-sonnet-tracks-be-sol.md`, `notes/phase36/w2-lambert-stretch-discrepancy-sol.md`, `scripts/phase36_w2_lambert_discrepancy.py` |
| `W2-R5-Sonnet` | Adversarial reconstruction of `W1-JK-Sol` (all-length cap-two, reciprocals) & `W1-B-Sol` ($E(4)$) | Claude Sonnet 5.5 High | Worktree | `completed & repaired (a98528a -> fc2cee9): 0 Critical, 3 Moderate, 6 Minor — all headline theorems survived` | `notes/phase36/reviews/r5-cap2-lambert-sonnet.md` |
| `W2-F1-Sol` | Lean 4 kernel formalization on Hail (`CarryClosure`, `SignedLambertAsymmetry`, `CyclotomicSpectra`, length-13 affine witness) | GPT-6.2 Sol xhigh | Worktree | `completed (71ed40fa): 8,858 jobs, 3,270 audited (+24), all 3 leanchecker replays passed` | `NormalityChecker/{CarryClosure,SignedLambertAsymmetry,CyclotomicSpectra}.lean`, `notes/phase36/formal-phase36.md` |
| `W2-R6-Sol` | Adversarial reconstruction of `W1-D-Gemini` ($E_+(2^k)$ explicit $k_0 = 78$, $E_+^*(2^k)$ $k_0 = 76$, dyadic-rational spectrum) | GPT-6.2 Sol xhigh | Worktree | `completed & repaired (9376b924 -> e5f2cf0): k>=78 & k>=76 & Thm 1 SURVIVED; 1 Critical (cubic-char downgraded to Open), 4 Moderate repaired` | `notes/phase36/reviews/r6-eplus-asymmetry-sol.md` |
| `W2-R7-Sonnet` | Adversarial reconstruction of `W2-R4-Sol` ($E(4)/E(8)/E(16)$ discrepancy) & `W1-A-Gemini` (Track A closure) | Claude Sonnet 5.5 High | Worktree | `completed & repaired (a2776032): 0 Critical; W2 discrepancy 0 Moderate (verified on Hail); Track A 3 Moderate repaired` | `notes/phase36/reviews/r7-stretch-closure-sonnet.md` |

## Formalization and cross-provider review ledger

*All Wave II cross-provider reviews (`R1`–`R7`) and Lean 4 kernel formalization (`F1`) are complete, and every substantive finding has been repaired. Cross-model review is not independent human peer review; independent human peer review remains outstanding.*
