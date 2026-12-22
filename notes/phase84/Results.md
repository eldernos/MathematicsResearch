# Phase 84 · Live Results & Checkpoint Ledger

*Last updated: 21 December 2026 (Wave 1 integration checkpoint) · Coordinator-owned live record for `research/phase-84-computable-partitions`.*
*Cross-model review is not independent human peer review. Finite computations establish only their stated finite facts. Unreviewed Wave 1 proposals remain **Open** until independent cross-provider review and repair complete.*

---

## 1. Dispatch Identity, Branch Lineage & Toolchain

| Item | Verified value |
| --- | --- |
| Dispatch commit (`research/phase-84-dispatch`) | `0038506b2c787044850f7ccb90923564ae89d94f` (tree `f7b291441b341fbaf90616f9e069ced1497ca727`) |
| Phase 83 ancestry | `6d1d85f02e88f32e8e1422d5f54800f5b393bc3b` (Snapshot `S = d96ba2f3`, Proof-Index Lock `C = c9804fad`) — verified ancestor (`exit 0`) |
| Comparison ref (`origin/main`) | `7823139193cb44a1836ba78dd343b43c3e3334b5` (merge base == `origin/main`; `origin/main..0038506b` = 245 commits; read-only `merge-tree` clean) |
| Active research branch | `research/phase-84-computable-partitions` (Wave 1 integrated base `4d3499025ed1b08b8471e8e027946d02828080ea`) |
| Preserved local preprint v0.5 | `local/phase-83-manuscript` at `79b531c6976121514719e002bda94ae4e02c5905` (tree `1a308908d674513446c083c1be2674cdfb08cf93`; `paper.pdf` SHA-256 `3d67c5e4383e84d36355d12a30748b8758f4bee84c4267bdd7e777bae4175205`) |
| Local v0.6 preprint branch (NEVER pushed/merged) | `local/phase-84-manuscript-w1` at `7136357b3adf9fb5489a80dd6e65c0d25a102a25` (tree `536587e84a12b3c4c22ec677c208175d2c390f98`; `paper.pdf` 57 pp., SHA-256 `7de002099910f7793b4bbb602360680e1db037d50546d2fdf0c60e68af55dc73`) |
| Pinned tags preserved | `manuscripts-v2.1.0`, `research-phase77`, `research-phase33`, `manuscripts-v2.0.0`, `manuscripts-v1.1.0`, `manuscripts-v1.0.0`, `research-checkpoint-7`…`18` |
| Hail toolchain (`ssh -o BatchMode=yes hail`) | `Linux 7.0.0-43-generic x86_64`, `Lean 4.36.0`, `Lake 5.0.0`, `pdfTeX 3.141592653-2.6-1.40.29`, `Python 3.14.4`, `Node v24.22.1` |
| Pinned Lean dependencies (`lake-manifest.json`) | `mathlib` (`v4.36.0`, `fc4f59e5`), `batteries` (`b4b25a38`), `aesop` (`66ff77cf`), `Qq` (`ff055a2f`), `importGraph` (`8370c640`), `proofwidgets` (`2f0f3520`), `plausible` (`054b228c`), `LeanSearchClient` (`4fb58e74`), `Cli` (`50810f72`) |
| Baseline checks at dispatch | `portal.py check --strict` PASS (`846` results, `594` Markdown files, 8 pre-existing legacy GF warnings); `test_alphaxiv_publish.py` PASS (`24/24`) |

---

## 2. Starting-State Inventory (verified by Package H at `0038506b`)

| Record | `origin/main` | Phase 84 dispatch | Delta (Phases 78–83) |
| --- | ---: | ---: | ---: |
| Registered results | 797 | 846 | +49 (zero missing/duplicated) |
| Barriers | 309 | 333 | +24 |
| Lean modules | 379 | 397 | +18 |
| Manifest declarations | 5,336 | 5,607 | +271 |
| Classical constants `BC-01`…`BC-50` | 50 | 50 | 0 status changes (48 links added) |
| Arithmetic families `BF-01`…`BF-27` | 27 | 27 | 0 status changes |
| Open problems `EOP-01`…`EOP-15` | 15 | 15 | 0 status changes (3 links added to `EOP-01`) |
| Occurrence benchmarks `OB-01`…`OB-28` | 28 | 28 | 0 |
| Benchmark TOML metadata dates | Phase 77 | Phase 77 (`17 Dec 2026`) | Refresh in Wave 4 after statement audit |
| Pending `review/commits.tsv` rows | — | `c9804fad`, `6d1d85f0`, `0038506b` | Append in Wave 4 |

---

## 3. Package Claim Ledger — Wave 1 Checkpoint (All New Claims `Open` Pending Wave 2 Review)

| Package | Claim (Wave 1 proposal) | Strongest prior result | Change | Quantifiers | Evidence (current) | Integrated SHA | Strongest objection / Wave 2 focus | Formal declaration | Next missing step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **A** (`Computable/`) | Computable block-permutation partition achieving all-base linear `LS-29`, `ℚ(ln 2)` polynomial/rational `LS-31`, deterministic descent, computable path irrational, centered bound `≤ 2/r` from stage 32 (`exp(Θ(m log log m))` bit time/slot) | `LS-29`, `LS-31`; Phase 81 §7 | Wave 1 draft committed + Hail checker PASS | Single algorithm returning label per odd index `m`; zero background + computable lists + entropy-controlled effective covers; fixed field `ℚ(ln 2)` | **Open** (pending Wave 2 Antigravity reconstruction & A/B reconciliation; Wave 1 checker is `Finite certificate`) | `27b8ea61` (from `05844b59`) | Check `|D|·9^K ≤ √N` budget at `K = ⌊r/4⌋` (`|hk| ≥ 2`), prior-shell lower cuts, joint conditional mean for nonlinear tests, descent independence from probability-1 event | None yet | Wave 2 Antigravity reconstruction + combined A/B filtration/cut audit |
| **A-blind** (`reviews/phase84/A-independent.md`) | Independent blind confirmation that the fixed-past search construction survives across all 4 targets; identifies 16 Wave 2 stress tests | `LS-29`, `LS-31` | Blind report committed + Hail check PASS | Derived strictly from `0038506b` without reading A | **Open** (cross-model blind audit; not human peer review) | `00ece1cc` (from `32404049`) | Flags `K = ⌊r/4⌋` failure for `|D| ≥ 2` (fixed by `⌊r/5⌋`), `r = 0` requiring `K = 1`, prior-shell lower cut clamping, and `BA-325` wording check | None | Cross-check all 16 items against Package A in Wave 2 |
| **B** (`Formal/`, `Phase84ConcreteMean.lean`) | Concrete `Measure.infinitePi` probability space & filtration discharging `hmean_concrete` and `concrete_prefix_average` for base `3`, `α = 1`, `h = -1`, single label `0` (118 decls, Hail `-DwarningAsError=true` PASS, clean axioms) | `Phase83ShellAssembly.ae_tendsto_prefix_avg_of_azuma` | Wave 1 Lean module committed + Hail compile/axiom audit PASS | Base `3`, `α = 1`, `h = -1`, definitional label-0 class `D0`; stitched truncated process `Wtr` | **Open** (pending Wave 2 Astra Lean audit & real-series truncation check) | `4d349902` (from `a42b720f`) | Builder reports `3^{r-K_r}` truncation gap preventing transfer to real series — Wave 2 must audit `Ureal_sub_theta_le` / `Zs_sub_real_le` for missing `1/m` factor at `m ≈ n - r ≈ 3^r` and check A/B cut alignment | `hmean_concrete`, `concrete_prefix_average`, `condExp_Zt`, `norm_integral_eq_blockMean` (pending review & unit build) | Wave 2 Astra Lean audit + combined A/B cut reconciliation; close real-series transfer if `1/m` resolves it |
| **C1** (`Logarithm/`) | Exact binary carry identity (`liminf C_N`, `1 - limsup C_N`), every-prefix agreement formula vs `2‖2^n a‖`, `LS-38`/`GF-322` overlap audit, `v_3(Q) = M + j` at `M = 3^j`, **no advance on original `ln 2` digit law** | `GF-322`, `LS-38`, `CC-05`, `GF-524` | Wave 1 draft committed + Hail checker PASS | Actual complementary pair `(z, a-z)`; hostile controls `a = 0, 1, 1/3, 1/2, 1/5` | **Open** (pending Wave 2 Carbon review & diagonal valuation check; checker is `Finite certificate`) | `a8f268f6` (from `7d2cccf1`) | Alternative numerators match `Q`, `P mod 3^{⌊M/12⌋}`, and Taylor tail while approaching rational controls; missing `ηM` initialized residue estimate | None | Wave 2 Carbon review + independent check of `v_3(Q) = M + j` |
| **C2** (`Transfer/`) | Linear & nonlinear block-permutation transfer to all odd logarithm series `log((q+1)/(q-1))` (`q ≥ 2`, incl. `ln 3`) and paired Machin `π` series; `o(K)` window obstruction for factorial series of `e` | `LS-29`, `LS-31` | Wave 1 draft committed + Hail checker PASS | All integer observation bases `b ≥ 2`; whole paired terms for Machin; unchanged `ln 3, π, e` remain `Open` | **Open** (pending Wave 2 Carbon review; checker is `Finite certificate`) | `6f957c93` (from `d2dc986d`) | Large-`q` / `b = 2` exposure stride scaling `1/log_q b` and Machin alternating-sign frozen-slope splitting require independent check | None | Wave 2 Carbon review + direct-vs-transferred audit |
| **D** (`Stoneham/`) | New numerator-free coset criterion (Theorem 2), 2-adic logarithm window form (Theorem 3, `u ↦ 3λ^{-1} + 3Q^2 u`), weight `≥ 2` (Prop 4), and isolated open step → **PAUSE** under stop rule | `GF-611`, `GF-606`, `BA-322`, `BA-327` | Wave 1 draft committed + Hail checker PASS | Prescribed `α_{2,3}` numerator recursion; `EOP-01` & `BC-49` unchanged (`Open`) | **Open** (pending Wave 2 Astra review; checker is `Finite certificate`) | `0f28cd0c` (from `69b794c1`) | Uniform coset criterion is stronger than prescribed-seed target; README cites Stewart from memory (must verify or remove unverified external input!) | None | Wave 2 Astra review; fix Stewart citation; apply pause stop rule |
| **E** (`Thin/`) | All-thin law `𝓛_cohort` surviving `LS-19` alternating adversary in all bases `b ≥ 2` (with cohort-collapse adversary on post-selected unions); positive-density all-thin escape from `(H_{k,r})` refuted by modulated progression steering `(H_{k,M,a,r})`; universal `Ω(X/ln X)` / `ω(√X)` exposure-lag cost floor beyond `BA-320`; existential `𝒯` stays `Open` | `LS-19`, `BA-311`, `BA-320`, Phase 80 §5.6 | Wave 1 draft committed + Hail checker PASS (`562,699` checks) | All-thin `|I_k ∩ [1,X]| ≤ max(1, log* X)`; arbitrary lag-`Δ_r` filtrations `𝔐(Δ)` | **Open** (pending Wave 2 Opus review; checker is `Finite certificate`) | `08893f2a` (from `d9d65d76`) | Cost floor obstructs `hmean`/progression-Azuma mechanisms, not non-martingale rational-period constructions; verify every step of `(H_{k,M,a,r})` and `𝔐(Δ)` | None | Wave 2 Opus 5.5 review |
| **F** (`Primes/`) | Full-permanent far-swap reduction `exp(-L_q(A)/11)` across all shifts incl. partial pool cuts + abstract CRT short-orbit vs full-period rarity barrier → **PAUSE** (hard one-phase stop rule) | `GF-612`, `BA-333` | Wave 1 draft committed + Hail checker PASS | Half-prefix model, `1 ≤ h ≤ 8`, lags `< k^3`; `BC-48` & natural order unchanged | **Open** (pending Wave 2 Neon review; checker is `Finite certificate`) | `3a182510` (from `a171bd6c`) | Fixed multiplier `1` remains open despite uniform CRT dilation rarity | None | Wave 2 Neon review + confirm PAUSE disposition |
| **G** (Local preprint `v0.6` + `ReleaseEng/`) | **G1:** Corrected v0.6 on local-only `local/phase-84-manuscript-w1` (`7136357b`, 57 pp. `paper.pdf` `7de00209…`, 2 pp. `guide.pdf` `85be75c6…`, 3x Hail byte-identical). **G2 (complete):** Analyst `ACCEPT WITH MINOR REVISIONS` (`bb822aca`), Algebraist `ACCEPT` (`049ea10c`), First-Reader & Release `ACCEPT WITH MINOR REVISIONS` (`d2377416`). **G4-eng:** `scripts/alphaxiv_publish.py` + 39/39 offline tests (`a319f331`). | Phase 83 v0.5 (`79b531c6`) & `scripts/alphaxiv_publish.py` | G1 built & G2 reviewed locally; G4-eng integrated + Hail 39/39 PASS | Private local lineage ONLY; zero manuscript files on research branch; release gated on author decisions & secure key | **G2 reviewed (minor revisions)**; **G4-eng Open** pending Wave 2 security review; **Release BLOCKED** on author decision card & byline | `a319f331` (G4-eng); local `7136357b` (G1, NOT on research branch) | 2 minor wording fixes (p. 1 prefix columns, guide upper-cut note), 14 author decisions incl. Page-1 byline, Appendix B public locator, keep `outreach_drafts.md`/`build.log` out of snapshot | None | Wave 2 independent security review of G4-eng; Wave 3 v0.6.1 polish & offline dry-run snapshot; concise author decision card |
| **H** (`Integration/`) | Machine-verified baseline inventory (`846 = 797 + 49` results, `333` barriers, `397` modules, `5,607` decls), 4-benchmark date audit, read-only `merge-tree` clean, and templates | Phase 83 H & Lock `c9804fad` | Wave 1 baseline verified + Hail PASS (`6,434` bytes) | Live comparison `origin/main..0038506b` | **Baseline verified** (`Finite certificate`); final closeout `Open` | `0d0840ba` (from `1cd34bb4`) | Must re-run after Wave 4 registrations & Lock `C` | None | Wave 2 verification of H audit + Wave 4 `MergeReadiness.md` |

---

## 4. Correction History

- **2026-12-21 (Wave 1 integration):** Initialized live ledger from Package H's verified `0038506b` baseline and recorded all 10 integrated Wave 1 research commits (`27b8ea61`…`4d349902`) plus local-only G1/G2 status. Zero benchmark statuses changed; zero new registry IDs assigned prior to Wave 2 review.
