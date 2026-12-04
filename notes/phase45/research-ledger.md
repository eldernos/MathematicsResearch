# Phase 45 Research Ledger — Arithmetic Discovery Integration and Named-Problem Resolution

- **Branch:** `research/phase-45-discovery-integration`
- **Baseline:** Phase 44 final receipt `fe02fa5f5837fac2fb73bfb2631565d0c3b98145` (full-gate commit `1dc85b9bc6ee29385079a2bc30b5fb887809d164`, tree `e99bcbe4880cd248a7910a3760a4cafa99df6b83`; GitHub Actions `Lean verification` run `47232228515` and `Manuscript verification` run `47232025641` both `success`; `main` at `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`).
- **Model & Effort Policy:** GPT-6.2 Sol (`codex_codex_manual`, `xhigh` for principal mathematical research, formalization, and audits; `high` for engineering, UI implementation, and repairs; zero Astra) and Claude Sonnet 5.5 (`claudeAgent`, `high` only for alternative mathematical attacks, protected wildcard exploration, adversarial cross-provider reviews, manuscripts, UI design, and Open Problems site integration). Zero Gemini subagents.
- **Epistemic Discipline:** Cross-provider AI review is **not** independent human peer review. Evidence labels (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`) and external open-problem status labels (`Open`, `Partially resolved`, `Conditional`, `Internal analogue only`, `Resolved with formal proof`, `Resolved in written proof`) are maintained strictly separately.
- **Non-Interference:** Owner's live Ubuntu search environment (`/home/eldernos/dev/mathresearch/MathematicsResearch` and `/home/eldernos/NormalitySearch/` on Hail) and local engine worktree (`C:/Users/chaos/MathematicsResearch-arithmetic-engine`) are strictly read-only / untouched.

## Baseline Inventory (Start of Phase 45)

| Metric | Phase 44 Baseline |
|---|---:|
| Registered results | 526 (`GF-01`–`GF-346`) |
| Registered barriers | 159 (`BA-01`–`BA-159`) |
| Named public Lean theorems (`docs/theorems.md`) | 3,051 |
| Audited declarations (`Audit.lean`) | 3,827 public + 191 private/internal (`sorryAx=0`, `ofReduceBool=0`, `trustCompiler=0`) |
| Classical benchmarks (`BC-01`–`BC-50`) | 50 (immutable roster) |
| Arithmetic family benchmarks (`BF-01`–`BF-27`) | 27 |
| External Open Problems registry (`docs/benchmarks/open-problems.toml`) | To be created in Phase 45 (Track O / Track R) |
| Representation graph | 477 nodes, 542 edges |
| Engine capabilities / replayable checkers | 35 / 34 |
| Hail full verification gate | 340/340 fresh checks (`379 s`), 558/558 Python unit tests |

## Campaign Progress Log

### Stage 0 — Baseline, Source Audit and Integration (§2–§3)
- `[completed]` Baseline verified (`fe02fa5f`, `1dc85b9`, tree `e99bcbe`, `main` `9a22456`, CI `47232228515` & `47232025641`). Branch `research/phase-45-discovery-integration` created and initialized.
- `[queued]` `S0-Audit-Phase44-Sol` (`gpt-6.2-sol xhigh`): Independent mathematical reconstruction & scope audit of `GF-300`–`308`, `GF-311`–`322`, `GF-341`–`346` (§3.1–§3.7).

### Campaign I — Classical First-Order Normality (Tracks A & B)
- `[queued]` `W1-AB-WrapRecurrence-Sol` (`gpt-6.2-sol xhigh`): Duration-weighted wrap control (`A1`–`A5`) and odd-denominator logarithm recurrence (`B1`–`B4`).
- `[queued]` `W1-ABC-Alternative-Sonnet` (`claude-sonnet-5-5 high`): Substantively independent mathematical attack on Campaigns I & II.

### Campaign II — Finite-Family Stoneham Decomposition (Track C)
- `[queued]` `W1-C-CollectiveCarry-Sol` (`gpt-6.2-sol xhigh`): Collective remainder of `ln 2 = A + R_1 + R_2 + R_3`, first-order collective carry, weighted reset groups, large-prime remainder, ternary `2/3 + 2 alpha(3,5)`, countable aggregation (`C1`–`C6`).

### Campaigns III & V — Order Extension & Classical Transfer Beyond `ln 2` (Tracks D & E)
- `[queued]` `W1-DE-OrderClassical-Sol` (`gpt-6.2-sol xhigh`): Order-extension exploitation, binary Walsh correlations, order-improving arithmetic transforms, minimal proof-obligation sheets (`D1`–`D4`), and intrinsic transfer beyond `ln 2` (`E1`–`E4`).

### Campaign IV — Externally Documented Open Problems (Track O) & Campaign XII (Track R)
- `[queued]` `W1-O1-OpenProblems-StonehamErdos-Sol` (`gpt-6.2-sol xhigh`): Mathematical attacks & exact implication audits for Bailey–Borwein ternary normality of `alpha_{2,3}` (`O4`), Stoneham nonnormal radix catalogue (`O5`), Erdős #68 (`O6`), Erdős #264 factorial part vs Kovač–Tao (`O7`), Erdős #406 (`O8`), implication audit (`O9`), Formal Conjectures compatibility (`O10`).
- `[queued]` `W1-O2-OPRegistry-Site-Sonnet` (`claude-sonnet-5-5 high`): Create `docs/benchmarks/open-problems.toml` + schema/validator (`O1`–`O3`) and integrate `/open-problems/` into the public GitHub Pages site (`R1`–`R4`) with strict public/private separation.

### Campaign VI — Arithmetic Partitions & Lambert Classification (Tracks F & G)
- `[queued]` `W1-FG-PartitionsLambert-Sol` (`gpt-6.2-sol xhigh`): Elementary partition bank width below exponent 6, deadline toward `O(N log N)`, factorial cross-applications (`F1`–`F4`), critical `E^*(2)` weighted flux mean, `E(4)`, signed stretches 15 & 14 via `GF-330`, collective recoding, collision entropy (`G1`–`G5`).

### Campaign VII — Polynomial Phases, Mixed Clocks, Divisibility Chains & Reciprocal Fermat (Tracks H & J)
- `[queued]` `W1-HJ-PhasesChains-Sol` (`gpt-6.2-sol xhigh`): Polynomial-phase exact normality order tables & criteria, mixed-clock frequency fields, second theta core / order-3 witness, Euler `E^2` (`H1`–`H5`); divisibility-chain Lambert closed forms, reciprocal Fermat priority audit vs Sude, Gould/Stern/Kempner, structural Stoneham retention (`J1`–`J4`).

### Campaign VIII — Protected Wildcard Discovery (Track W)
- `[queued]` `W1-W1-Wildcard-Sol` (`gpt-6.2-sol xhigh`) & `W1-W2-Wildcard-Sonnet` (`claude-sonnet-5-5 high`): Independent original mathematical exploration (see `notes/phase45/opportunistic-ledger.md`).

### Campaigns IX, X, XI — Shared Agent Skill, Query API, Arithmetic Research Explorer UI & New Adapters (Tracks T, U, S)
- `[queued]` `W1-T-EngineSkillAPI-Sol` (`gpt-6.2-sol high`): Portable repo-local skill `arithmetic-research-engine` (`T1`), permanent data config (`T2`), read-only multi-DB certificate catalogue & query API (`T3`–`T5`, `T7`–`T9`), security tests (`V4`).
- `[queued]` `W1-U-ExplorerDesign-Sonnet` (`claude-sonnet-5-5 high`): UX & visual specification for the Arithmetic Research Explorer (`U1`–`U5`), feeding Wave II implementation (`W2-U-ExplorerImpl-Sol`).
- `[planned Wave II]` `W2-S-SearchAdapters-Sol` (`gpt-6.2-sol high`): New proof-driven search adapters (`S1`–`S7`) built on top of `W1-T`'s finalized catalogue/API.

### Campaign XIII — Manuscripts, Priority & Publication (Track P)
- `[queued]` `W1-P-Manuscripts-Priority-Sonnet` (`claude-sonnet-5-5 high`): Reassess primary batch A–D (`P1`), expand Candidate L (`P2`), prepare standalone `GF-341` polynomial-phase manuscript (`P3`), `GF-101` constructive cap-2 field priority audit (`P5`), publication readiness packets (`P6`).
