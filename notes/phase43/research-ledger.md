# Phase 43 Research Ledger

- **Branch:** `research/phase-43-intrinsic-discovery-release`
- **Starting receipt commit:** `b25ee4f655c9362c70478028b3d3f03fd16108d6` (full-gate `20df915da5b16ba7548c9eaa8d7c7234adaefd30`, tree `ef9f561885f55cb0703a1e7548e8850f7c9b31ab`)
- **Policy note:** Cross-provider AI review is not independent human peer review. Evidence classifications (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`) are strictly separated throughout.

## Stage 0 baseline verification

- Confirmed `b25ee4f` adds only `notes/phase42/verification.md` (+42 lines) over `20df915`.
- Confirmed `1fd57f7..20df915` modifies only `README.md`, `docs/data/declarations.json`, and `docs/theorems.md` (zero `papers/` diff), verifying CI correspondence (`Lean verification` run `47042761551` on `20df915`, `Manuscript verification` run `47038724384` on `1fd57f7`).
- The Stage 0 local `main` was at `944e0c466978dc636f348552058a4ef65c9ed8be` (`0` commits ahead, `591` commits behind Phase 42 receipt `b25ee4f`).
- Confirmed independent arithmetic engine branch `development/arithmetic-research-engine` is at `40df7d5` (`31` files over `343979c`, running live in separate checkout `C:/Users/chaos/MathematicsResearch-arithmetic-engine`, untouched).
- Baseline counts: 461 registered results (`GF-01`–`GF-281`), 135 barriers (`BA-01`–`BA-135`), 2,907 indexed public Lean theorems, 3,643 audited public + 191 private/internal `ArithmeticOptimization` declarations, 398 graph nodes, 504 edges, 32 synthesis CLI actions, 141 synthesis tests / 401 unit tests, 15 archived manuscripts + 3 Phase 42 compiled draft candidates, 50 `BC` / 27 `BF` benchmarks.

## Progress and audit trail

An assignment marked complete delivered its artifacts. Each review verdict below describes the revision actually read. A repair commit records the response to a finding. [Full release-line SHAs and assignments](assignment-manifest.toml)

| Stage | Delivery and release-line commit | Review or repair |
| --- | --- | --- |
| Stage 0 | Baseline and ledgers `428e434`; elementary bank, CM and Lambert source audit `c8d554b`. [Source audit](s0-audit-banks-automata-cm-sol.md) | [R1](r1-review-wildcards-s0-gemini.md) `d0cc84b`: Sound (0/0/2) for the audit. |
| Wave I A/C | Numerator recurrences, exceptional cutoffs and Legendre windows `2705fde`. [Proof](w1-intrinsic-transfer-sol.md) | [R3](r3-review-campaign1-sonnet.md) `b226a71`: Sound with repairs. `0194e42` corrects the 12-node exceptional density and references. |
| Wave I B | Growing heads, four-ray sums and native ternary rays `15b4c6c`. [Proof](w1-rays-remainders-gemini.md) | R3: Sound with repairs. `9c992cb` addresses the critical simultaneous CRT congruence and narrows the complete-differencing barrier. |
| Wave I D | Deadline, overlap, reduced depth and localization `4ca96fe`. [Proof](w1-partitions-sol.md) | [R2](r2-review-dghjt-gemini.md) `2f5c97e`: Sound (0/0/2). |
| Wave I E/F | Mixed clocks, theta, Euler and automatic/morphic distributions `251e15d`. [Proof](w1-automata-discrepancy-gemini.md) | [R4](r4-review-ef-sol.md) `3bde7c4`: Blocked / Major gap (four critical findings). `3e8fde5` addresses cancelled heads, theta peeling, holonomy closure and composite-radix clocks. No second review of the complete repaired text is recorded. |
| Wave I G/H/J | Critical discrepancy, collision entropy, octal pricing and cap-*M* windows `214ebf4`. [Proof](w1-lambert-frontiers-sol.md) | R2: Sound (0/0/2). |
| Wave I W1 | Lacunary discrepancy and rearrangement `57c4073`. [Proof](w1-wildcard-sol.md) | R1: Sound (0/0/2). |
| Wave I W2 | Increment-doubling prefix and digit frequencies `2dacc79`. [Proof](w1-wildcard-sonnet.md) | R1: Sound with repairs (0/2/5). `8574112` supplies the carry-balance dimension proof and the binary run-boundary base case. |
| Wave I T | Offline engine source integration `6e73342`. [Handoff](w1-engine-integration-sol.md) | R2: Sound with repairs (0/2/3); repaired in `e781b02`. |
| Wave I U | Searchable glossary `5c7ba2c`. [Audit](w1-glossary-audit-sonnet.md) | [R5](r5-review-u-p1-p3-gemini.md) `f448468`: Sound with repairs (0/3/5); repaired in `1e48fde`. |
| Wave I P1 | Papers A and B `fb6e64e`. [Packages and checks](publication-batch.md) | R5: A Sound with repairs (1/3/5); B Revise before release (2/1/4). `ea74ba4` repairs both, with a PNT-free bank in B. |
| Wave I P2 | Papers C and D `2c2469f`. [Packages and checks](publication-batch.md) | [R6](r6-review-papercd-gemini.md) `ad68ba9`: both Sound with repairs (0/1/7 and 0/1/4). `b2d263f` fills C's base-three bounds and narrows D's external-input dependency. |
| Wave I P3 | E `975830e`, VII v2 `8906743`, §P2 `03a711d`. [Assessment](p2-additional-manuscripts-sonnet.md) | R5: E Revise before release (1/4/3), VII Sound with repairs (0/2/1), §P2 Sound (0/0/1). `c96b3ff` rescopes E to proved statements and revises VII and the assessment. |
| Wave II Lean | Authored 67 public theorems `31a4f27`. [Formal map](formal-phase43.md) | [R7](r7-review-lean-engine-sonnet.md) `27aa902`: Sound with repairs (0/2/6). `a2922d0` repairs shell fidelity, adds nondivisibility and primality, and strengthens pricing. L-M1 is the integration index refresh. |
| Wave II engine | Seven new adapters and ten-input example `9167542`. [Wave II handoff](w2-engine-feedback-sol.md) | R7: Sound with repairs (0/0/5). `a2922d0` expands exactness coverage, adds a seeded differential test, and clarifies evidence and CLI limits. |
| Wave II publication | Batch and readiness guides `cb1e58e`. [Publication batch](publication-batch.md) · [Main release](main-release-readiness.md) | Guide compares the Hail and local receipts with the remaining final-tip, submission and deployment gates. |
| Wave III exploitation | Quotients, theta exclusion, cap deadlines, Legendre coupling and Mephisto Waltz `ce70881`. [Proof](w3-cross-track-exploitation-sol.md) | [R8](r8-review-w3-exploitation-gemini.md) `ceefcb9`: Sound with repairs (0/1/6). `8d47f04` adds the promised three-cycle case and repairs finite graph coverage, quantifiers and bounds. |
| Wave III synthesis | Registry and atlas blueprint and 77-record benchmark audit `1b58ada`. [Blueprint](w3-synthesis-registry-blueprint-gemini.md) | Assigned to Gemini 4 Neon high; completed by Claude Sonnet 5.5 high following HTTP 503. The blueprint predates the R7 and R8 integration pass. |
| Wave IV | Complete [Q1–Q56 checkpoint](README.md), [theorem scope map](formal-phase43.md), ledgers and prose surveys. Registry, site and generated-index changes are a parallel integration. | Documentation is pinned by this delivery commit. The combined Hail, CI and index-regeneration receipt belongs in `notes/phase43/verification.md`. |

## Evidence by result family

| IDs | Result and evidence |
| --- | --- |
| GF-282 | Elementary scalar and joint banks are **Paper proof**, with only elementary Chebyshev estimates for the prime supply. The 0.994440814 replay is a **Finite certificate** paired with GF-273's written transfer. The corrected Breuillard–Varjú citation is **External input** on the separate analytic route. [Stage 0](s0-audit-banks-automata-cm-sol.md) |
| GF-283–GF-286 / BA-136, BA-137, BA-141 | **Kernel-verified** modular numerator, spacing, active-unit and CRT ingredients. **Paper proof** for actual local windows, growing heads and the native ternary distributions. The 19-power branch of the countable dichotomy is a **Lean-supported paper proof**. Matching the entire classical orbits by a common-window estimate remains **Open**. [A/C proof](w1-intrinsic-transfer-sol.md) · [B proof](w1-rays-remainders-gemini.md) |
| GF-287–GF-288 / BA-138 | **Paper proof** for global deadlines, localizations and the elementary cap schedule. **Lean-supported paper proof** for the overlap lower bound with the analytic lower-deadline input. The finite 29-atom depth calculation is **Kernel-verified**. [D proof](w1-partitions-sol.md) · [Elementary cap schedule](w3-cross-track-exploitation-sol.md) |
| GF-289–GF-293 / BA-139, BA-143 | **Paper proof** for exact mixed-clock, theta, automatic, Kempner–Mahler and Stern laws. **Kernel-verified** ingredients prove radical minimal polynomials, exact theta arithmetic, Euler zero rows, Rudin–Shapiro carry exclusions and Gould identities. Scanned denominator ranges and decimal discrepancy enclosures are **Finite certificates**. The Euler-fourth completed-digit consequence remains **Conditional** on the required carry control. [E/F proof and replay](w1-automata-discrepancy-gemini.md) · [Theta exclusion](w3-cross-track-exploitation-sol.md) |
| GF-294–GF-295 / BA-140 | **Paper proof** with **Finite certificate** for the directed bound 0.994137369; **Lean-supported paper proof** for the collision gap from its slice lemma. Li's Fourier decay is **External input** for the cap-*M* window theorem. The octal finite-packet price is **Kernel-verified**. Arithmetic packing, critical carry sign and positive entropy are **Open**. [G/H/J proofs](w1-lambert-frontiers-sol.md) |
| GF-296–GF-298 / BA-142 | **Paper proof** for gap asymptotics, window frequencies, positive-frequency disjunctivity, atomlessness and quotient tiling. **Kernel-verified** shell, prefix, carry and finite Fermat identities. The digit-frequency enclosure as a conclusion about the whole infinite expansion is a **Lean-supported paper proof**. Numerical enclosures are **Finite certificates**. [Lacunary proof](w1-wildcard-sol.md) · [Prefix proofs](w1-wildcard-sonnet.md) · [Quotient proofs](w3-cross-track-exploitation-sol.md) |
| GF-299 | **Finite certificate** for exact adapter behavior, import and replay. The mathematical theorems invoked by a verifier have the evidence class of their sources. [Engine verification](../../docs/engine/verification.md) |

## Closeout inventory and verification

| Item | Baseline | Phase 43 closeout |
| --- | ---: | ---: |
| Registered results | 461, through GF-281 | 479, through GF-299 |
| Permanent barriers | 135 | 143 |
| Graph | 398 nodes, 504 edges | 411 nodes, 516 edges |
| Indexed public theorems | 2,907 | 2,974 after regeneration |
| Audited public declarations | 3,643 | 3,725 including 15 new generated declarations |
| Audited internal/private ArithmeticOptimization declarations | 191 | 191 |
| Permanent benchmarks | 50 BC, 27 BF | 50 BC, 27 BF, zero status changes |
| Site glossary | — | 75 entries |
| Engine | Separate source at `40df7d5` | 25 adapters, 14 legacy fixture reissues, 10 example certificates; 470 Hail Python tests passed |
| Candidate publication packages | Three compiled Phase 42 drafts | Six Phase 43 Hail builds, alongside 15 protected released packages |

- On Hail, a scratch index refresh counted 2,974 theorems. A scratch checkout with the registry blueprint, refreshed index and `IntrinsicDiscovery` topic applied passed `portal.py check --strict` (479 results, 385 Markdown files) and the strict site build (37 files). The parallel integration delivers those registry and generated files to the release branch. [Blueprint validation and benchmark audit](w3-synthesis-registry-blueprint-gemini.md)
- R7 ran Hail on `31a4f27`: 8,872 jobs in the targeted build, 3,724 public audit declarations, 191 internal/private audit declarations, zero forbidden axiom hits and a successful kernel replay. The generated index was stale at that revision. [R7 receipts](r7-review-lean-engine-sonnet.md)
- The documentation handoff reran `lake build NormalityChecker.IntrinsicDiscovery NormalityChecker`, `lake env lean Audit.lean` and `lake env leanchecker NormalityChecker.IntrinsicDiscovery` on Hail using the repaired Lean blobs at `1b58ada` and the Phase 42 dependencies. The targeted build completed in 8,872 jobs. The audit reported 3,725 public and 191 internal/private declarations with zero hits for `sorryAx`, `Lean.ofReduceBool` and `trustCompiler`. The module replay passed. [Audit source](../../Audit.lean) · [Theorem scope](formal-phase43.md)
- Track T reported 433 Hail tests at import and 469 after Wave II. R7 independently ran the arithmetic subset and replayed all 10 example certificates. The repaired `1b58ada` tree passed all 470 tests with `python3 -B -m unittest discover -s scripts -p "test_*.py"` in an isolated Hail checkout. The combined integration gate, full declaration refresh and CI have their own receipt at `notes/phase43/verification.md`. [Import receipt](w1-engine-integration-sol.md) · [Wave II tests](w2-engine-feedback-sol.md)
- The release guide distinguishes the historical local `main` at `944e0c4` from remote `main` at `8a24992` when checked for that guide. Its strict site build and 15-manuscript pin check apply to its recorded tip. Publication and deployment are separate external events. [Release base and protected files](main-release-readiness.md)
