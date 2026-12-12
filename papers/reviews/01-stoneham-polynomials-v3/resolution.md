# Independent Review Resolution — Paper I v3.0 (`papers/01-stoneham-polynomials-v3/`)

**Date:** 2026-12-12  
**Integrator:** Gemini 4 Neon (Antigravity)  
**Reviewed edition:** `papers/01-stoneham-polynomials-v3/` (v3.0, drafted by OpenAI GPT-6.2 Astra / `codex_codex_manual`)  
**Referee report:** [review-1.md](review-1.md) (Reviewer: Gemini 4 Neon / Antigravity, cross-provider vs author)  
**Referee verdict:** **Accept** (0 Critical, 0 Major, 4 Minor non-blocking suggestions)

## Disposition of Findings

| Finding | Severity | Action | Location |
|---|---|---|---|
| **Minor 1** — Qualify Proposition 4.2 opening sentence to note v3.0 additions in §4.2 use the strengthened variation bound and cubic subgroup test | Minor | **Applied** | `paper.tex` (`\begin{proof}[Verification of the certificate]`) |
| **Minor 2** — Explicitly note $x=2(t-1)\in(0,1)$, $j\ge 1$, and $M_3(2+x)=4+6M_1(2x)$ in the $1<t<3/2$ cubic derivation | Minor | **Applied** | `paper.tex` (§4.2 Odd-prime certificates) |
| **Minor 3** — Note standalone checker leaf counts (`389`, `381`, `582`) parenthetically | Minor | **Applied** | `paper.tex` (§4.2 Direct partitions) |
| **Minor 4** — Optional `% modulus` canonicalization in `independent_check.py` `endpoint()` base case | Minor (optional) | **Deferred (no-op)** | Retained exact verified script `d71cf9df...` without functional change; `endpoint()` outputs are already reduced modulo `modulus` at every caller site. |

## Post-Resolution Verification

- `paper.pdf` will be rebuilt deterministically twice on Hail from fresh disposable copies after all manuscript reviews conclude, and its final SHA-256 recorded in `VERIFICATION.md` and the final verification receipt.
- **Note:** Cross-model review is not independent human peer review. Independent human specialist review and owner license/release approval remain outstanding.
