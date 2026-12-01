# Phase 37 Research Ledger

- **Branch:** `research/phase-37-arithmetic-classification`
- **Verified starting commit:** `f6359514be5f1463a670c40d8b5e9aef6cb6b4b1` (Hail full-gate pass `00eedfde3810496630955ca793c5ac678513ae34`)
- **Coordinator:** Gemini 4 Neon (High)
- **Safeguard:** Cross-provider AI review is not independent human peer review.

## Stage 0 — Phase 36 Cleanup & Heavyweight Audits

| ID | Scope | Model | Status | Notes |
| --- | --- | --- | --- | --- |
| S0-Cleanup | Sections 3.1–3.6 scope/reporting corrections across `README.md`, `docs/principal-results.md`, `notes/phase36/README.md`, `docs/registry/GF.toml`, `docs/benchmarks/*.toml` | Gemini 4 Neon (High) | Completed | `portal.py check --strict` passed cleanly |
| S0-Audit-Sonnet | Heavyweight independent reconstruction of GF-176, GF-179, GF-180 (incl. critical seam) | Claude Sonnet 5.5 (High) | Running | Worktree delegate |
| S0-Audit-Sol | Heavyweight independent reconstruction of GF-177, GF-181 | GPT-6.2 Sol (xhigh) | Running | Worktree delegate |

## Wave I — Parallel Independent Discovery

| ID | Tracks | Model | Status | Notes |
| --- | --- | --- | --- | --- |
| W1-A-Gemini | A1–A4 Signed Lambert threshold descent | Gemini 4 Neon (High) | In progress | Direct original research by coordinator |
| W1-A-Sol | A1–A5 Signed Lambert threshold descent & fixed-stretch laws | GPT-6.2 Sol (xhigh) | Running | Worktree delegate |
| W1-AC-Sonnet | A2/A4/A5 & C1–C3 Local signed transducers & common-clock $Z = P - M$ | Claude Sonnet 5.5 (High) | Running | Worktree delegate |
| W1-BD-Sol | B1–B4 Ordinary $E(4) \le 0.9$ & carry closure; D1–D4 Squarefree piles & $E^*(2)$ seam | GPT-6.2 Sol (xhigh) | Running | Worktree delegate |
| W1-E-Sol | E1–E5 $\ln 2$ actual-orbit breakthrough & H1–H4 classical constants | GPT-6.2 Sol (xhigh) | Running | Worktree delegate |
| W1-FG-Sonnet | F1–F6 Euler–Mascheroni $\gamma$ frontier & G1–G2 Cahen/Sylvester arithmetic | Claude Sonnet 5.5 (High) | Running | Worktree delegate |
| W1-IK-Sonnet | I1–I4 Arbitrary-order cyclotomic normality & spectra; K1–K3 transfer & closure | Claude Sonnet 5.5 (High) | Running | Worktree delegate |
| W1-JL-Sol | J1–J3 Signed arithmetic point processes & cubic-character seam; L1–L3 cap-two & reciprocal Stoneham | GPT-6.2 Sol (xhigh) | Running | Worktree delegate |
| W1-M-Sonnet | M Literature, GGPY, Kalisch et al. `2610.13919`, publication priority audit | Claude Sonnet 5.5 (High) | Running | Worktree delegate |
