# Phase 37 · Assignment & Verification Ledger

Branch: `research/phase-37-arithmetic-classification` (from Phase 36 verified head `f6359514be5f1463a670c40d8b5e9aef6cb6b4b1`).
Coordinator: Gemini 4 Neon (High). Cross-provider AI review is **not** independent human peer review.

| ID | Wave | Tracks | Builder / Reviewer | Commit | Status & Verdict |
|---|---|---|---|---|---|
| `S0-Cleanup` | Stage 0 | Phase 36 scope cleanups & portal sync | Gemini 4 Neon | `2a17ac2` | Complete (`portal.py check --strict` exit 0) |
| `S0-Audit-Sol` | Stage 0 | Heavyweight audit `GF-177`, `GF-181` | GPT-6.2 Sol xhigh | `a914bc6` | Survived (0 Critical, 4 Moderate; all repaired in `e3efa59`) |
| `S0-Audit-Sonnet` | Stage 0 | Heavyweight audit `GF-176`, `GF-179`, `GF-180` | Claude Sonnet 5.5 High | `1a932d9` | Survived (0 Critical, 2 Moderate; all repaired in `e3efa59`) |
| `W1-A-Sol-Gemini` | Wave I | Track A (`k≥20 / k≥19`, canonical-NAF radix floors) | GPT-6.2 Sol + Gemini 4 Neon | `4bd44f9` | Complete (`R1`: 0 Critical, 3 Moderate repaired in `35f7d6e`) |
| `W1-AC-Sonnet` | Wave I | Tracks A2/A4/A5 & C (exact parity, Poisson model) | Claude Sonnet 5.5 High | `649dd2a` | Complete (`R3`: 1 Critical, 1 Moderate repaired in `35f7d6e`) |
| `W1-BD-Sol` | Wave I | Tracks B & D (`E*(2)` seam closure, `E(4)<0.928861`) | GPT-6.2 Sol xhigh | `ed035d1` | Complete (`R1`: 0 Critical, 0 Moderate) |
| `W1-E-Sol` | Wave I | Tracks E & H (4th ln 2 clock, `p=79`, Apéry tree) | GPT-6.2 Sol xhigh | `ed035d1` | Complete (`R2`: 0 Critical, 0 Moderate) |
| `W1-FG-Sonnet` | Wave I | Tracks F & G (Euler–Mascheroni γ & Cahen `BC-44`) | Claude Sonnet 5.5 High | `9933dce` | Complete (`R3`: 0 Critical, 3 Moderate repaired in `35f7d6e`) |
| `W1-IK-Sonnet` | Wave I | Tracks I & K (`U+r_L`, `p∣d`, weighted K1, K3) | Claude Sonnet 5.5 High | `cb0ae59` | Complete (`R4`: 1 Critical, 4 Moderate repaired in `5713707`) |
| `W1-JL-Sol` | Wave I | Tracks J & L (point process, `θ∈[0,1]`, cubic, `C_1(3)^3`) | GPT-6.2 Sol xhigh | `ed035d1` | Complete (`R2`: 0 Critical, 1 Moderate repaired in `35f7d6e`) |
| `W1-M-Sonnet` | Wave I | Track M (GGPY, Kalisch `2610.13919v1`, Vacca, A–E) | Claude Sonnet 5.5 High | `693eab2` | Complete (`R3`: 0 Critical, 0 Moderate) |
| `W2-F1-Sol` | Wave II | Lean 4 `SignedBorrowClosure.lean` (15 theorems) | GPT-6.2 Sol xhigh | `1f0bb43` | Complete (`R5`: 0 Critical, 1 Moderate repaired in `35f7d6e`; Hail `lake build` + `Audit.lean` + `leanchecker` pass) |
| `Tools` | Wave II | `research_tools.py closure --mode naf-floor` | Gemini 4 Neon | `97747e7` | Complete (`unittest` 9/9 pass) |
| `R1`–`R5` | Review | Independent cross-provider adversarial reviews | Sonnet High / Gemini High | `b996000`, `7950642`, `84fdb71`, `91b51e9`, `ad2686e` | All 5 complete; 100% of Critical & Moderate findings repaired & re-verified (`35f7d6e`, `5713707`) |
