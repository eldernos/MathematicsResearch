# Phase 94 · Running Results Ledger

Execution branch: `research/phase-94-fourier-and-structure`
Dispatch commit: `42d477798221d332b017fc03dbfe5cdf68801013` (tree `0a9c6e50cb0bfd82e3e624951fe264815c49b884`, parent Phase 93 receipt `a871c08d0b1db12933536debbfd81c385c69e1a4`).

## Current Plain-Language Summary

Phase 94 is in **Wave 2** (with Wave 1 **A3** still completing). All accepted baseline results (`977` results, `363` barriers, `468` Lean modules, `6,799` indexed public declarations, `4` permanent benchmark rosters) remain inherited unchanged from Phase 93 (`a871c08d`).

- **Early Mathematical & Editorial Decision (Polynomial Decay & BaseRange Hold):**
  - **Polynomial Fourier decay (`|μ^(h)| ≪ |h|^{-σ}`, any `σ > 0`):** **PROVED & ACCEPTED** (`A1` Theorem 1, independently proved blind in `A0-1` and `A0-2`, accepted in `A1A2-review.md` with `0 Blocker / 0 Major / 1 Minor`). Together with Phase 93 `GF-663` Theorem 5.3, this gives the exact almost-everywhere law $\lim_{N\to\infty} N^{-1}\log R_x(N,\epsilon) = I(\epsilon)$ across all four ranges and every fixed $\epsilon \in (0,1)$, closing the Phase 93 Proposition 5.4 lower-bound gap cleanly.
  - **Sub-exponential decay (`∀A > 0, T(H) ≤ exp(-A √(log H))` eventually):** **PROVED & ACCEPTED** in both directions (`A1` Theorem 2 + `A2` Theorem 1, accepted in `A1A2-review.md` with `0 Blocker / 0 Major / 2 Minor` total; independently converged blind by `A0-2`).
  - **BaseRange 1.0 hold decision:** **HOLD** the 11-page Phase 93 `BaseRange 1.0` draft and prepare **one expanded BaseRange paper** combining `GF-663`, `GF-664`, accepted `A1` + `A2`, and (pending independent hostile review) the sharpness boundary `A3`. Do not interfere with the independent manual publication track for *Field 1.0*, *Collatz 1.0*, and *Profile 2.0*.
- **Other Wave 1 / Wave 2 status:** `B` (metric + box + full oracle-free computable theorem + finite unions) and `E` (BSD/Schneider composition, every-rank regulator membership, E3 log disagreement, E4 negative) are under independent cross-family hostile review. `C` received `REVISE` (`2 Blocker / 6 Major / 5 Minor` in `C-review.md`) and is under repair. `A3` is completing. Wave 2 packages `D`, `F`, `G1`, `G2`, and `H` (Lean 4) are running.

## Package Status Table

| Package | Focus | Current State | Evidence / Verdict |
| --- | --- | --- | --- |
| A0-1 | Blind problem-only lower law & weakest decay (`grok-4.7`) | Cherry-picked (`e5e97d4a`) | Blind paper proof (poly + `Stretch(ω)`) |
| A0-2 | Blind problem-only boundary singular measure (`claude-sonnet-5-6`) | Cherry-picked (`c1fc750b`) | Blind paper proof (`exp(-c √log H)` threshold, rate-0 `ψ(H)√log H`, upper/lower separation) |
| A1 | Lower Fourier-decay rate (`gpt-6.3-astra`) | Reviewed (`8e04d573`) | **ACCEPT WITH MINOR NOTES** (`0/0/1`, `Paper proof` + `Finite certificate`) |
| A2 | Upper Fourier-decay rate (`gpt-6.3-astra`) | Reviewed (`8e04d573`) | **ACCEPT WITH MINOR NOTES** (`0/0/1`, `Paper proof` + `Finite certificate`) |
| A3 | Boundary singular measure & sharpness (`gemini-4-carbon`) | Running Wave 1 | Proposed (unverified) |
| B | Quantitative typicality & computability (`gpt-6.3-astra`) | Under review (`grok-4.7`) | Proposed (`Paper proof` + `Finite certificate`; pending review) |
| C | Arithmetic-state survival & interpolation (`gemini-4-neon`) | Under repair (`gemini-4-neon`) | `REVISE` (`2 Blocker / 6 Major / 5 Minor` in `C-review.md`) |
| D | First failing bases, restricted sets & fluctuations (`gpt-6.3-astra`) | Running Wave 2 | Proposed (unverified) |
| E | Periods, heights & Dec 25 audit (`gpt-6.3-astra`) | Under review (`gemini-4-neon`) | Proposed (`Conditional` / `Paper proof` / `External input`; pending review) |
| F | Coupled joint slope entropy beyond fair bits (`gpt-6.3-astra`) | Running Wave 2 | Proposed (unverified) |
| G1 | Binary Champernowne residual ties R2–R5 (`gpt-6.3-astra`) | Running Wave 2 | Proposed (unverified) |
| G2 | Continuing primes zero-offset covariance (`gpt-6.3-astra`) | Running Wave 2 | Proposed (unverified) |
| H | Reusable Lean 4 formalization (`gemini-4-carbon`) | Running Wave 2 | Proposed (unverified) |
| I | Integration, ledger, verification & private delivery | Active | In progress |

## Dated Activity Log

- **2026-12-28 01:08 UTC (Wave 0 baseline):** Committed `954b0438` freezing `baseline-blurbs.tsv` (`977` rows), `inventory.py`, `reviewer_map.py`, and initial `Results.md`. Reconciled `21` local/remote tags (`19` annotated + `2` lightweight = `40` remote refs) and Hail's noninteractive `PATH` omission of `node`.
- **2026-12-28 01:10 UTC (Wave 1 launch):** Launched blind `A0-1` (`grok-4.7`) & `A0-2` (`claude-sonnet-5-6`) from detached `a871c08d`, and `A1`, `A2`, `A3`, `B`, `C`, `E` from `954b0438`.
- **2026-12-28 01:19–01:24 UTC (A0 + A1 + A2 landed):** Cherry-picked `A0-lower-blind.md` (`e5e97d4a`), `A1` (`b9366ba0`), `A2` (`54718020`), and `A0-boundary-blind.md` (`c1fc750b`). Blind `A0-2` independently converged on the exact $\exp(-c\sqrt{\log H})$ threshold. Launched cross-family `A1A2-review` (`gemini-4-neon`).
- **2026-12-28 01:26–01:36 UTC (B, C, E landed; C-review REVISE; A1A2 ACCEPTED):** Cherry-picked `C` (`89691644`), `B` (`072c13ac`), `E` (`08b0ee98`). `C-review.md` (`65ad944f`, Codex) returned `REVISE` (`2/6/5`); launched `C-repair`. Launched `B-review` (`grok-4.7`), `E-review` (`gemini-4-neon`), and Wave 2 `F`, `G1`, `G2` (`gpt-6.3-astra`).
- **2026-12-28 01:37 UTC (Early Decision & Wave 2 D/H launch):** Cherry-picked `A1A2-review.md` (`8e04d573`, `gemini-4-neon`: `ACCEPT WITH MINOR NOTES`, `0/0/2`). Issued early decision: **polynomial and $\forall A>0, \exp(-A\sqrt{\log H})$ two-sided laws accepted; hold BaseRange 1.0 for one expanded edition**. Launched Wave 2 `D` (`gpt-6.3-astra`) and `H` (`gemini-4-carbon`, Lean 4).

---

*Finite computational checks certify only their stated finite inputs. Cross-model review is not independent human peer review. AI Track screening is not peer review.*
