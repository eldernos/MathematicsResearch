# Phase 46 Research Ledger — Digit Recurrence, Partial Distribution and Formal Consolidation

- **Branch:** `research/phase-46-digit-recurrence`
- **Starting revision:** `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d` (tree `73b61ee178013db488aa31ad114d01c0acb3ea18`)
- **Verified Phase 45 baseline:**
  - Full-gate commit `ea9b65c28188f397d4d607edb091113d2d3dc371` (tree `0ebf86d823899c61404d834ece36b7e3a5965775`), CI `Lean verification` `47302794916` (`success`, `26m 44s`).
  - Verifier census commit `13fc265561ddca26ca7b49b2916406dfe832cc16`, CI `Lean verification` `47304377473` (`success`, `22m 25s`).
  - Final receipt commit `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d`, CI `Lean verification` `47307162366` (`success`, `25m 58s`); `Manuscript verification` `47301141233` (`success`, `2m 26s`).
  - `main` == `origin/main` == `9a22456fdad3d39dd9ec19500dc11494a24fa9d7` (no intervening changes).
- **Model & Effort Policy:** GPT-6.2 Sol (`codex_codex_manual`, `xhigh` principal math/formalization/audits; `high` engineering/deployment/repairs; zero Astra) and Claude Sonnet 5.5 (`claudeAgent`, `high` only for independent math, cross-provider reviews, manuscripts, and UI/public presentation). Zero Gemini subagents.
- **Epistemic Discipline:** Cross-provider AI review is **not** independent human peer review. Skipped tests are never reported as passed. Evidence labels (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`) are strictly separated.

## Phase 45 Baseline Inventory & Skipped-Test Audit (S0.1)

| Metric | Phase 45 Baseline |
|---|---:|
| Registered results | 581 (`GF-01`–`GF-401`) |
| Permanent barriers | 184 (`BA-01`–`BA-184`) |
| Indexed public Lean theorems & lemmas | 3,112 |
| Audited public declarations (`Audit.lean`) | 3,899 |
| Audited private/internal declarations | 352 (`191` ArithmeticOptimization + `161` DiscoveryIntegration) |
| Representation graph | 562 nodes / 589 edges |
| Engine capabilities / replayable checkers | 41 / 40 |
| Python tests on Hail | 675 total (`672` passed, `3` skipped — `node` lives under `~/.nvm` outside non-login SSH `PATH`: `test_explorer_ui.ExplorerTests.test_hostile_data_in_real_renderers_and_dashboard_retry`, `test_explorer_ui.ExplorerTests.test_pure_javascript_modules`, `test_site.OpenProblemsPageTests.test_generated_script_shows_the_same_count_in_rows_and_cards_for_a_tracker_search`) |
| External Open Problems (`EOP-01`–`EOP-12`) | 12 |
| Permanent classical / arithmetic-family benchmarks | 50 `BC` / 27 `BF` |

## Chronological record

### Stage 0 and initial Explorer deployment

- **S0.1** (`e8edd3a`). Phase 45 trees, CI and three skip causes checked. [assignment-manifest.toml](assignment-manifest.toml)
- **S0.2** (`8fe4967`, `e3f0cd6`). Nine Phase 45 families reconstructed and R3 repair reconciled. [s0-audit-phase45-sol.md](s0-audit-phase45-sol.md)
- **S0.3** (`7086298`, `e3f0cd6`). Version and dependency audit, conditional GF-402 and GF-441. [s0-hexagon-preprints-audit-sol.md](s0-hexagon-preprints-audit-sol.md)
- **T0** (`7ad2758`, `61ac9b1`). Read-only production smoke passed at ea21382. [t0-hail-deployment-receipt.md](t0-hail-deployment-receipt.md)

### Wave I · mathematical, formal and publication campaigns

- **A** (`ba055f6`, `e3f0cd6`). Guarded returns, stationary duals, Euler counts. [w1-a-digit-recurrence-sol.md](w1-a-digit-recurrence-sol.md)
- **A-Alt** (`db10f6c`, `3a94830`). Affine Cantor graphs, moment forcing, local carries. [w1-a-alternative-sonnet.md](w1-a-alternative-sonnet.md)
- **BC** (`3759991`, `e3f0cd6`). Cycle completion, exact residues and ternary pair estimates. [w1-bc-stoneham-transfer-sol.md](w1-bc-stoneham-transfer-sol.md)
- **DE** (`78a9a6b`, `e3f0cd6`). Corrected mean, reset packets and exact order tests. [w1-de-log-order-sol.md](w1-de-log-order-sol.md)
- **O** (`9152c5e`, `e3f0cd6`). Erdős corridors and shift recovery, Mahler equivalence, sparse supports. [w1-o-external-problems-sol.md](w1-o-external-problems-sol.md)
- **FG** (`28de00f`, `e3f0cd6`). Rotating banks, Lambert frequency and carry laws, phases, mixed clocks, Markov and theta. [w1-fg-partitions-lambert-general-sol.md](w1-fg-partitions-lambert-general-sol.md)
- **W1** (`c9f6a30`, `e3f0cd6`). Sharp integer multiplier threshold and rational packing. [w1-wildcard-sol.md](w1-wildcard-sol.md)
- **W2** (`74dcac1`, `74ee4a5`). Borel and effective discrepancy atlas. [w1-wildcard-sonnet.md](w1-wildcard-sonnet.md)
- **L1** (`19f7040`, `14c0f50`, `c9c1e80`). Classical strict discrepancy, word liminfs and supporting Fourier bound. [w1-l1-lean-stoneham-sol.md](w1-l1-lean-stoneham-sol.md)
- **L2** (`af232b8`, `14c0f50`, `c9c1e80`). Full strict-chain theorem and general window, LP, pair and Hamming bridges. [w1-l2-lean-consolidation-sol.md](w1-l2-lean-consolidation-sol.md)
- **P1** (`41527a7`, `e9bb4bd`). Candidate N, M v2, complexity assessment and GF-101 priority continuation. [w1-p1-manuscripts-sonnet.md](w1-p1-manuscripts-sonnet.md)
- **P2** (`e425ba4`, `74ee4a5`). 28 occurrence rows, three external questions, nine glossary entries and public-site checks. [w1-p2-benchmarks-glossary-site-sonnet.md](w1-p2-benchmarks-glossary-site-sonnet.md)

### Wave II · live replay, adversarial review and five repairs

- **T1** (`b8830da`). Claude Agent harness query and exact replay, owner interactive trust pending. [w2-t1-live-explorer-sonnet.md](w2-t1-live-explorer-sonnet.md)
- **T2** (`ce51f38`, `6bfa398`). Five exact checker families with finite and asymptotic scopes separated. [w2-t234-occurrence-adapters-sol.md](w2-t234-occurrence-adapters-sol.md)
- **T3** (`ce51f38`, `6bfa398`). Exact objective filters and claimed versus computed coverage. [phase46-occurrence-search.md](../../docs/engine/phase46-occurrence-search.md)
- **T4** (`ce51f38`, `6bfa398`). Digest-pinned isolated replay and retryable claims. [scratch.py](../../scripts/arithmetic_engine/scratch.py)
- **R1** (`1aa2f00`). Mathematical reconstruction and finite verifier replay, repaired at e3f0cd6. [r1-review-abcdew1-sonnet.md](r1-review-abcdew1-sonnet.md)
- **R2** (`7d6a451`). Occurrence, privacy, threshold and verifier review, repaired at 74ee4a5. [r2-review-p2-w2-sol.md](r2-review-p2-w2-sol.md)
- **R3** (`cec3d99`). Proof and scope audit, e3f0cd6 repairs and W4-B closure of public wording M-1. [r3-review-fgos0-sonnet.md](r3-review-fgos0-sonnet.md)
- **R4** (`aae7c2d`). Carry, symbolic, moment and transfer audit, repaired at 3a94830. [r4-review-aalt-sol.md](r4-review-aalt-sol.md)
- **R5** (`c9c1e80`). Hail build, axiom audit and two leanchecker passes, coverage alignment assigned to Wave IV. [r5-review-lean-sonnet.md](r5-review-lean-sonnet.md)
- **R6** (`3c4e276`). Exactness, scope and scratch-isolation audit, repaired at 6bfa398. [r6-review-t234-sonnet.md](r6-review-t234-sonnet.md)
- **R7** (`79faeff`). Both manuscript reconstructions, source and PDF review, repaired at e9bb4bd. [r7-review-p1-manuscripts-sol.md](r7-review-p1-manuscripts-sol.md)
- **R1-R3-repair** (`e3f0cd6`). Proof-scope and verifier corrections to Wave I and Stage 0. [r1-review-abcdew1-sonnet.md](r1-review-abcdew1-sonnet.md)
- **R2-repair** (`74ee4a5`). Registry, gap, privacy and atlas corrections. [w1-p2-benchmarks-glossary-site-sonnet.md](w1-p2-benchmarks-glossary-site-sonnet.md)
- **R4-repair** (`3a94830`). Corrected carries, phases and verifier controls. [w1-a-alternative-sonnet.md](w1-a-alternative-sonnet.md)
- **R6-repair** (`6bfa398`). Finite-scope filters, explicit coverage source and scratch retry/claim lifecycle. [w2-t234-occurrence-adapters-sol.md](w2-t234-occurrence-adapters-sol.md)
- **R7-repair** (`e9bb4bd`). Revised statements, references, exact checkers, rebuilt PDFs and priority notes. [w1-p1-manuscripts-sonnet.md](w1-p1-manuscripts-sonnet.md)

### Wave III · escalation and review

- **W3** (`c00f9a7`). Multi-radix Stoneham, ternary recurrence, carry graphs, binary lifts and Euler power radices. [w3-escalation-sol.md](w3-escalation-sol.md)
- **R8** (`5991ec2`). All four fronts accepted, zero Critical and Moderate findings, six Minor. [r8-review-w3-sonnet.md](r8-review-w3-sonnet.md)
- **R8-repair** (`43f6584`). Six Minor fixes with matching ordinary and optimized verifier output. [w3-escalation-sol.md](w3-escalation-sol.md)

### Wave IV · integration

- **W4-0** (`87929b7`). Permanent registry, barriers, coverage and integration boundaries. [w4-synthesis-registry-blueprint-sol.md](w4-synthesis-registry-blueprint-sol.md)
- **W4-A** (`77d105a`). Registry, atlas and inventory sources delivered on the sibling branch. Combined regeneration and release verification remain pending. [w4-synthesis-registry-blueprint-sol.md](w4-synthesis-registry-blueprint-sol.md)
- **W4-B**. The commit containing this manifest is the W4-B prose delivery; final release receipt follows combined Hail and CI gates. [README.md](README.md)

## Mathematical results by campaign

- **I · Classical recurrence.** Paper proof GF-403, GF-406–GF-410 and GF-412 give exact guarded predicates, sharp conditional duals, Euler counts, affine omission tests and carry costs. GF-404 and GF-405 kernel-verify the transfers under their hypotheses. GF-411 is a finite census. BA-185–BA-189, BA-203, BA-205, BA-208, BA-210, BA-212 and BA-213 record target and scope barriers. [Track A](w1-a-digit-recurrence-sol.md) · [Alternative](w1-a-alternative-sonnet.md)
- **II–III · Partial and Stoneham transfer.** Paper proof GF-413–GF-418 gives incomplete-cycle estimates, exact gap models, product-uniform cleared windows, superlogarithmic ternary pair-family counts, signed count transfer and macroscopic gap changes. GF-364 and GF-365 are Lean-supported paper proofs. BA-190–BA-192 isolate the ordered gap and actual ternary estimates. [Track BC](w1-bc-stoneham-transfer-sol.md) · [Wave III](w3-escalation-sol.md)
- **IV–V · Logarithms and order.** Paper proof GF-419–GF-422 gives corrected wrap and seam identities, reset geometry, certificate depth requirements and an integer lift from exact binary order one to any prescribed finite order. GF-402 and GF-441 are Conditional with External input. BA-201–BA-203, BA-207–BA-208, BA-211–BA-212 and BA-215 specify the missing orbit and cofactor control. [Track DE](w1-de-log-order-sol.md) · [Preprint audit](s0-hexagon-preprints-audit-sol.md)
- **VI · Named problems.** Paper proof GF-423–GF-428 supplies higher corridors, shift reconstruction, strict-chain transcendence and summable-support laws, powers-of-two restrictions and Mahler's equivalence. BA-193–BA-195 and BA-206 give exact remaining obligations. EOP-01–EOP-15 retain their original resolution statuses. [Track O](w1-o-external-problems-sol.md) · [Registry](../../docs/benchmarks/open-problems.toml)
- **VII–VIII · Partitions and intrinsic laws.** GF-429–GF-432, GF-434, GF-436 and GF-440 are Paper proofs. GF-433 and GF-435 are Finite certificates at their stated parameters. GF-385's word-frequency computation is chain-relative, with BA-204 exhibiting noneffective chains. BA-196 and BA-214 track bank reuse and the octal triple threshold. [Track FG](w1-fg-partitions-lambert-general-sol.md)
- **IX · Protected discovery.** GF-437–GF-439 are Paper proofs. BA-197–BA-200 and BA-209 record threshold, descriptive and effective barriers. Wave III integrates carry graph and order-lift discoveries without changing the benchmark classifications. [Wildcard ledger](opportunistic-ledger.md)
- **X · Lean.** GF-384, GF-404 and GF-405 have complete kernel coverage. GF-322, GF-364, GF-365 and GF-385 are partial at the registry headline scope. Both modules passed targeted Hail build, full axiom sweep and module leanchecker at R5. [Formal map](formal-phase46.md) · [R5](r5-review-lean-sonnet.md)
- **XI · Explorer.** The read-only Hail service at `ea21382` exposed five databases. T1 replayed live evidence from the Claude Agent harness, while the owner's interactive workspace trust remained pending. T2–T4 are independently integrated on the research branch as finite replay and proof-accessibility tools. R6 records Windows and Hail tests at its reviewed pin, and the repair separates finite objective labels, exact coverage sources and retry lifecycle. [Deployment](t0-hail-deployment-receipt.md) · [Live replay](w2-t1-live-explorer-sonnet.md) · [Adapters](w2-t234-occurrence-adapters-sol.md) · [R6](r6-review-t234-sonnet.md)
- **XII · Publication and navigation.** Candidate N and Candidate M v2 were packaged, reviewed and repaired. R7's reconstruction and finite receipts have manuscript-specific scope. P2's occurrence schema, glossary and external problem additions were audited and repaired. Human specialist and priority gates remain open. [Manuscripts](w1-p1-manuscripts-sonnet.md) · [R7](r7-review-p1-manuscripts-sol.md) · [P2](w1-p2-benchmarks-glossary-site-sonnet.md) · [R2](r2-review-p2-w2-sol.md)

## Integration and verification state

The [Wave IV blueprint](w4-synthesis-registry-blueprint-sol.md) assigns GF-402–GF-441 and BA-185–BA-215. Its combined target is 621 result inventory rows, 215 barriers, 638 graph nodes, 632 graph edges and 104 coverage records. The existing BC-01–BC-50 and BF-01–BF-27 statuses have no upgrades. OB-01–OB-28 track weaker recurrence properties.

These counts describe the intended combined registry, with the R5 kernel audit and R1–R8 receipts scoped to their recorded revisions. The combined generator, Hail release verification and corresponding GitHub Actions CI are integration work. The final verification receipt will record their actual commit, tree, outcomes, reused evidence and skips.
