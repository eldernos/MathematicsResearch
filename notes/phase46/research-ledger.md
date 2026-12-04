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

## Campaign Progress Log

### Stage 0 — Baseline, Reconstruction & Urgent External Preprint Audit (S0.1–S0.3)
- `[completed]` `S0.1` Baseline commits, trees, CI runs (`47302794916`, `47301141233`, `47304377473`, `47307162366`), unchanged `main`, and Hail environment verified.
- `[queued]` `S0-Audit-Phase45-Sol` (`gpt-6.2-sol xhigh`): Independent mathematical reconstruction of `GF-348`, `GF-350`, `GF-353`–`355`, `GF-364`, `GF-365`, `GF-366`–`367`, `GF-379`–`380`, `GF-384`–`385`, `GF-389`–`392` and R8 repair audit (`S0.2`).
- `[queued]` `S0-Hexagon-Audit-Sol` (`gpt-6.2-sol xhigh`): Urgent primary-source & formal-dependency audit of Yin-Kai Yu (`hexagonmath.org/2612.00356v3`) and Shawn Krisman (`hexagonmath.org/2612.00426v1`) and immediate deduction check (`U_N/(log N)^2 -> infinity`, `S0.3`).

### Campaign XI (Track T0 — Owner-Authorized Live Hail Explorer Deployment)
- `[queued]` `W1-T0-DeployExplorer-Sol` (`gpt-6.2-sol high`): Install clean Explorer checkout on Hail pinned to `ea21382`, configure `$HOME/.config/arithmetic-research-engine/config.toml` against read-only `/home/eldernos/NormalitySearch`, deploy durable `systemd --user` service on `127.0.0.1:8764`, configure agent access (Codex + Claude), run full production smoke test (`T0.7`), and record deployment receipt (`T0.8`).

### Campaigns I–X & XII — Wave I Parallel Tracks
- `[queued]` `W1-A-DigitRecurrence-Sol` (`gpt-6.2-sol xhigh`): Campaign I Track A (`A1`–`A6`) classical digit recurrence, sparse interval-hitting, missing-digit exclusion, stationary LP lower frequencies, information thresholds, quantitative counts.
- `[queued]` `W1-A-Alternative-Sonnet` (`claude-sonnet-5-5 high`): Substantively independent mathematical attack on Campaign I & Campaign II (missing-digit exclusion, Cantor sets, symbolic/LP certificates, partial-coverage transfer).
- `[queued]` `W1-BC-StonehamTransfer-Sol` (`gpt-6.2-sol xhigh`): Campaign II Track B (`B1`–`B4`) + Campaign III Track C (`C1`–`C3`) — general `GF-365` transfer theorem, generalized incomplete-cycle estimates, pre-clearing gaps on `α_{2,3}` (bases `20, 40`) & `α_{3,5}` (base `6`), ternary `α_{2,3}` two-pair criterion (`GF-364`).
- `[queued]` `W1-DE-LogOrder-Sol` (`gpt-6.2-sol xhigh`): Campaign IV Track D (`D1`–`D5`) + Campaign V Track E (`E1`–`E2`) — wrap-duration escape, rational-state mean, weighted finite-family decomposition, order-extension ladder, weakest sufficient hypothesis search.
- `[queued]` `W1-O-ExternalProblems-Sol` (`gpt-6.2-sol xhigh`): Campaign VI Track O (`O1`–`O5`) — Erdős `#68`, literal `#264`, `#257` & divisibility-chain subclasses, structural `#406`, Mahler Cantor-set / weak Borel occurrence questions.
- `[queued]` `W1-FG-PartitionsLambertGeneral-Sol` (`gpt-6.2-sol xhigh`): Campaign VII Track F (`F1`–`F5`) + Campaign VIII Track G (`G1`–`G5`) — elementary partitions, `E(2)`/`E^*(2)`/`E(4)`/signed Lambert, polynomial phases, divisibility chains, mixed clocks/theta/Euler, Markov/Bernoulli discrepancy.
- `[queued]` `W1-W1-Wildcard-Sol` (`gpt-6.2-sol xhigh`) & `W1-W2-Wildcard-Sonnet` (`claude-sonnet-5-5 high`): Campaign IX Protected Wildcards (~12%).
- `[queued]` `W1-L1-LeanStoneham-Sol` (`gpt-6.2-sol xhigh`): Campaign X Track L Priority 1 — Complete Lean 4 formalization of **`GF-365`** (finite character sum, incomplete-cycle bound, window coverage, final cross-radix Stoneham discrepancy & positive lower word frequencies!) + machine-readable formalization coverage map (`L1`).
- `[queued]` `W1-L2-LeanConsolidation-Sol` (`gpt-6.2-sol xhigh`): Campaign X Track L Priorities 2–7 — Complete Lean 4 formalization of `GF-384`–`385` (including binary initial-period-2 `a_0 = 2`!), `GF-322` (binary transition/discrepancy equivalence), general partial-coverage/infinite-occurrence transfer theorems, `GF-364` two-pair criterion, and stationary occurrence/certificate bridges (`L4`).
- `[queued]` `W1-P1-StonehamManuscript-Sonnet` (`claude-sonnet-5-5 high`): Campaign III `C4` + Campaign XII Track P — Standalone specialist manuscript **Positive Word Frequencies and Discrepancy Bounds for Stoneham Numbers in Cross-Radix Expansions** (`papers/candidate-n-cross-radix-stoneham-v1/`), Candidate M v2 (`GF-380`), complexity manuscript assessment, `GF-101` priority continuation.
- `[queued]` `W1-P2-BenchmarksGlossarySite-Sonnet` (`claude-sonnet-5-5 high`): Campaign XII `P1`–`P2` + Campaign VI `EOP` expansion — Occurrence benchmark schema expansion (without mutating `BC-01..50` / `BF-01..27` roster IDs!), 9 new glossary definitions, expanded `EOP` catalogue (Mahler, weak Borel, Erdős `#257`), and public website polish with strict private/public separation.
