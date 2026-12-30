# Phase 100 Track E — Two-Reader Adjudication of All `97` Remaining Historical `lean+paper` Rows and `24`-Row Drift Audit

This folder records the Phase 100 completion of the historical `lean+paper` statement audit across all **`97`** pre-Phase-93 records left `unassessed` at the close of Phase 99 ([`notes/phase99/Coverage/README.md`](../../phase99/Coverage/README.md) and [`notes/phase99/Coverage/ChangeLedger.md`](../../phase99/Coverage/ChangeLedger.md)), together with a drift check of all **`24`** retained Phase 99 `lean+paper` records and a complete benchmark evidence propagation audit. The machine-actionable specification for Integration (`I`) is [`ChangeLedger.md`](ChangeLedger.md), verified deterministically by [`check_audit_97.py`](check_audit_97.py) against [`expected.txt`](expected.txt).

- **No registry or benchmark edits in Track E:** `docs/registry/*.toml`, `docs/benchmarks/*.toml`, and `docs/atlas/*.toml` are untouched at opening baseline `e974bf7a27416ba63e4e3ad98462f9352af0c045`. Integration (`I`) applies all approved status, wording, metadata, blurb, and benchmark-evidence updates from [`ChangeLedger.md`](ChangeLedger.md).
- **Epistemic boundary:** Cross-model two-reader statement audits and Lean 4 kernel checking are **not** independent human peer review. Finite computations verify only their stated finite predicates. Closing the `97`-row historical `lean+paper` queue completes this evidence-classification audit class only; it makes no claim by itself about all `paper`-only proofs or historical literature priority.
- **No-sampling rule (`97 / 97`):** Every one of the `97` remaining pre-Phase-93 `lean+paper` records was independently audited in full by two separate first-pass readers (`Reader A` and `Reader B`) before any cross-disclosure, then adjudicated row-by-row against the live registry TOML entry, actual Lean 4 declaration signatures in `NormalityChecker/*.lean`, and linked proof notes under the whole-statement short-deduction rule of [`docs/registry/SCHEMA.md`](../../../docs/registry/SCHEMA.md). Unassessed historical `lean+paper` rows remaining: **`0`**.
- **Public-preprint mathematical status:** Zero confirmed mathematical errors or registry wording defects from these `97` rows affect any of the `20` posted public preprints tracked in [`papers/alphaxiv-records.toml`](../../../papers/alphaxiv-records.toml) and [`docs/data/public-preprints.toml`](../../../docs/data/public-preprints.toml).

## 1. Opening Baseline at `e974bf7a2741` and Reconciliation with the Historical `225` Queue

| Metric | Exact Count | Reconciliation / Notes |
| --- | ---: | --- |
| Total opening registry records | `1,026` | Phase 99 baseline `1,020` + `6` Phase 99 additions (`4` `lean` + `2` `paper`) |
| Opening `lean` | `183` | `179` Phase 99 baseline + `4` Phase 99 kernel-verified records (`GF-717`, `GF-718`, `GF-719`, `GF-722`) |
| Opening `lean+paper` | `121` | Exact disjoint sum: **`24`** retained in Phase 99 + **`97`** audited in Phase 100 (`0` Phase 98+ mixed rows) |
| Opening `paper` | `699` | `593` Phase 99 baseline + `104` downgraded in Phase 99 (`100` `D` + `4` `NARROW` kept bundled) + `2` new Phase 99 `paper` records (`GF-720`, `GF-721`) |
| Opening `computation` | `23` | Unchanged (includes `CC-27`, verified as a finite-only negative control) |
| Historical `225` `lean+paper` partition | `225 = 128 + 97` | Phase 99 audited `128` (`24` retained + `104` moved to `paper`); Phase 100 audits the exact `97`-row remainder |
| Phase 100 final `lean+paper` retentions (from `97`) | **`9`** | `7` `retain` + `2` `retain_with_wording_repair` (`CC-35`, adding `input_sources = ["cult-claim-0002"]` and explicit conditionality; `GF-199`, stating sign symmetry, subadditivity and the two at-most-one conclusions) |
| Phase 100 final `paper` downgrades (from `97`) | **`88`** | `55` `downgrade_to_paper` + `33` `downgrade_with_wording_repair` (`100%` of Lean links preserved verbatim). Separately, `20` of the `55` plain downgrades receive a `scope` opening-label alignment; `GF-476` is already counted in `downgrade_with_wording_repair`. |
| Historical records after integration, before new registrations | `1,026` | `183` `lean`, **`33`** `lean+paper` (`24 + 9`), **`787`** `paper` (`699 + 88`), `23` `computation`, **`0`** `unassessed` |

## 2. Independent Two-Reader Vote Matrix and Final Adjudicated Dispositions (`97 / 97` Rows)

Reader A and Reader B agreed on **`63`** of the `97` rows (`52` unanimous `downgrade_to_paper`, `8` unanimous `retain`, `3` unanimous `narrow_wording`) and differed in vote label on **`34`** rows (`9` `retain` vs. `downgrade_to_paper` disagreements, `2` rows involving `hold`, and `23` rows where Reader A voted `narrow_wording` to flag a precision wording fix on a multi-part paper bundle while Reader B voted `downgrade_to_paper` with the boundary note in the side column).

| Reader A \ Reader B | `retain` | `downgrade_to_paper` | `narrow_wording` | `hold` | Row Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| **`retain`** | `8` | `4` | `0` | `0` | **`12`** |
| **`downgrade_to_paper`** | `5` | `52` | `0` | `0` | **`57`** |
| **`narrow_wording`** | `0` | `23` | `3` | `1` | **`27`** |
| **`hold`** | `0` | `1` | `0` | `0` | **`1`** |
| **Column Total** | **`13`** | **`80`** | **`3`** | **`1`** | **`97`** |

### Final Adjudicated Disposition Summary Across All `97` Rows

| Final Disposition Token | Rows (`97`) | Final Registry Status | Summary of Action for Integration (`I`) |
| --- | ---: | :---: | --- |
| `retain` | `7` | `lean+paper` | Keep `status = "lean+paper"` unchanged (`CC-24`, `DS-07`, `GF-112`, `GF-140`, `GF-442`, `GF-449`, `GF-581`). |
| `retain_with_wording_repair` | `2` | `lean+paper` | Keep `status = "lean+paper"` on `CC-35` and `GF-199`; apply the exact `statement` repairs in [`ChangeLedger.md`](ChangeLedger.md) §3.1 (`CC-35` also adds `input_sources = ["cult-claim-0002"]`). |
| `downgrade_to_paper` | `55` | `paper` | Change `status = "lean+paper"` → `"paper"`, preserving **every** `lean = [...]` declaration link and `proof` link verbatim. Of these `55`, `20` also receive a `scope` opening-label alignment ([`ChangeLedger.md`](ChangeLedger.md) §3.6). |
| `downgrade_with_wording_repair` | `33` | `paper` | Change `status = "lean+paper"` → `"paper"` (preserving all `lean` links) **and** apply the exact surgical `statement` / `scope` / `blurb` / `input_sources` repair in [`ChangeLedger.md`](ChangeLedger.md) §§3.2–3.4 (plus companion `BA-249` and per-barrier atlas edits in §3.5). |
| `hold` | `0` | — | Both first-pass `hold` flags (`CC-35` metadata/conditionality; `GF-490` reversed prime-cofactor clause) are resolved cleanly by exact surgical repairs with zero impact on posted preprints. |
| `unassessed` | **`0`** | — | `100%` of the `97`-row remainder (`225 / 225` cumulative historical `lean+paper` records) is now two-reader audited. |

## 3. Summary of Key Adjudications, Wording Repairs, Drift Audit, and Benchmark Impacts

1. **All `9` `retain` vs. `downgrade_to_paper` disagreements resolve to `paper` (preserving all Lean links):** Under [`docs/registry/SCHEMA.md`](../../../docs/registry/SCHEMA.md)'s strict whole-statement short-deduction rule, each of `AC-10`, `CC-14`, `GF-82`, `GF-93`, `GF-103`, `GF-132`, `GF-160`, `GF-451`, and `GF-589` bundles a substantive multi-page analytic, sieve, ergodic/entropy, automaton-adjugate, or infinite sharpness proof outside Lean (see [`ChangeLedger.md`](ChangeLedger.md) §2). `GF-82` and `GF-103` also receive mandatory `blurb` updates (`ChangeLedger.md` §3.3) so no `status = "paper"` blurb triggers `scripts/reader_schema.py`'s formal-verification check.
2. **Resolution of the `2` `hold` rows and high-priority statement/metadata repairs:**
   - **`CC-35` (`retain_with_wording_repair` → `lean+paper`):** `NormalityChecker.FredholmOrbit.fredholm_radial_deficit` has error at most `2` at each endpoint. Each `01` contributes at least one unit of escape, and subtraction gives `cH − 4` on `[N, N+H)`. Under `SCHEMA.md` (matching Phase 99 `GF-131`), resting on an unrefereed external source marks the entry provisional via `input_sources` without changing the repository evidence label; adding `input_sources = ["cult-claim-0002"]` and stating explicit conditionality in `statement` resolves both readers' concerns cleanly.
   - **`GF-199` (`retain_with_wording_repair` → `lean+paper`):** The packing lemma assumes sign symmetry and subadditivity of `Δ`. The repaired statement defines `j` as the maximal 2-adic valuation of the block indices, states the two at-most-one conclusions separately, and records that the dimension-sum bound does not assert that each tail has dimension one.
   - **`GF-490` (`downgrade_with_wording_repair` → `paper`, plus companion `BA-249`):** Clause (3) of `GF-490` (and `BA-249` in `docs/atlas/barriers.toml`) inverted the proved prime-cofactor characterization from [`notes/phase54/w1-pi-linked-bbp-astra.md`](../../phase54/w1-pi-linked-bbp-astra.md) §2 eq. (5): among odd `q > 1`, a positive uniform square-enclosure width **excludes** a third square-test survivor (leaving at most two passing labels) **if and only if `q` is prime**, whereas three square survivors persist to arbitrarily small positive width **if and only if odd `q > 1` is composite**.
   - **Additional confirmed mathematical/formula/metadata repairs (`ChangeLedger.md` §§3.2–3.4):** `GF-18` (repair overloaded `1/(2k)` to the actual 2-piece complementary cover, and for every `N` some piece of an `s`-piece cover has at least `N/s` hits), `GF-519` (specify `d ∈ {2, 5}`, base `b = 3`, and nonzero-cut ternary return definition in Part 1), `GF-558` (fix `PhiTilde` formula to `b(m − 1)t + (b + m − 1) S(bmt/(b + m − 1))` matching `Phase65SharpParity.lean:35`, plus `t > 0` for strict `D(μ_t) < d`), `GF-559` (restrict `adjacent_power_two_linear` display to signed unit `D_{j+1} ± D_j` and state the guarded `coordinates_linear` implication, dropping “sharp”), `GF-589` (specify fractional digits of `mx`, confine `E = 0` to avoidance of a single binary digit, and note that the empty list gives `E = M`), `GF-536` (parenthesize `(∀ x irrational, ...) ↔ ...` and define `R_b(N)`, `M_B(N)`), `GF-549` (separate `b = 2` from `b = 2m ≥ 4` in Part 2), `GF-50` (add `input_sources = ["broadhurst-1998"]` + provisional blurb cue for Broadhurst's `ζ(3)` preprint), `GF-48` (`input_sources = []`), plus `21` hypothesis and quantifier tightenings (`CC-44`, `CC-72`, `GF-39`, `GF-49`, `GF-56`, `GF-59`, `GF-62`, `GF-73`, `GF-176`, `GF-181`, `GF-190`, `GF-193`, `GF-198`, `GF-205`, `GF-214`, `GF-220`, `GF-476`, `GF-482`, `GF-529`, `GF-604`, `LS-35`).
3. **Benchmark evidence propagation (`0` mathematical status changes):** Applying `ChangeLedger.md` leaves **`9`** benchmarks (`BC-33`, `BC-41`, `BF-08`, `BF-09`, `BF-10`, `BF-15`, `BF-17`, `BF-20`, `BF-27`) with zero `lean+paper` entries in `registry_ids`, requiring mechanical downward alignment `evidence = "lean+paper"` → `"paper"` under [`docs/benchmarks/SCHEMA.md`](../../../docs/benchmarks/SCHEMA.md) Rule 8 (plus `BC-50` prose alignment for `ST-29`), with **zero** changes to any mathematical benchmark status (`ChangeLedger.md` §4). `BF-18`, `BF-26` (via `GF-131`), and `EOP-08` (via `GF-216`, `GF-351`, `GF-353`) legitimately retain `lean+paper` / `Lean-supported paper proof`.
4. **`24`-row Phase 99 retained `lean+paper` opening drift comparison (superseded in part by the GF-684 scope correction):** All `24` records retained as `lean+paper` in Phase 99 (`CC-02`, `GF-23`, `GF-85`, `GF-96`, `GF-122`, `GF-131`, `GF-216`, `GF-305`, `GF-307`, `GF-309`, `GF-310`, `GF-312`, `GF-314`, `GF-322`, `GF-351`, `GF-353`, `GF-370`, `GF-512`, `GF-524`, `GF-622`, `GF-674`, `GF-684`, `OP-08`, `ST-21`) were re-audited at `e974bf7a2741` against Phase 99 `a10bd09c0374`: `22` are byte-identical, `GF-674` and `GF-684` cleanly carry the Phase 99 `inputs` sync for `GF-712` and `GF-722`, `GF-23`'s `improves = ["GF-18"]` link relies only on `GF-18`'s kernel-verified `K_b ⊆ K_{b^k}` inclusion, all `187` Lean declaration locators and all proof links resolve cleanly, and all `24` blurbs pass `reader_schema.py` (`ChangeLedger.md` §5).

## 4. Complete `97`-Row Two-Reader Audit Summary Table

| ID | Phase | Opening Locator (`registry \| primary Lean`) | Reader A | Reader B | Final Disposition | Final Status | Repair / Benchmark Impact |
| --- | :---: | --- | :---: | :---: | :---: | :---: | --- |
| `AC-10` | 8 | `docs/registry/AC.toml:287 \| NormalityChecker/ModelCounting.lean:14 (n=1)` | `retain` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `CC-14` | 13 | `docs/registry/CC.toml:430 \| NormalityChecker/GaussianLogarithmCharacters.lean:213 (n=4)` | `downgrade_to_paper` | `retain` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `CC-16` | 13 | `docs/registry/CC.toml:498 \| NormalityChecker/GaussianLogarithmCharacters.lean:268 (n=2)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `CC-17` | 13 | `docs/registry/CC.toml:524 \| NormalityChecker/CorrectedNumeratorIncidence.lean:142 (n=4)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `CC-24` | 14 | `docs/registry/CC.toml:698 \| NormalityChecker/LogarithmPrimaryCharacters.lean:17 (n=4)` | `retain` | `retain` | `retain` | `lean+paper` | unchanged |
| `CC-25` | 14 | `docs/registry/CC.toml:729 \| NormalityChecker/LogarithmPrimaryCharacters.lean:145 (n=3)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `CC-29` | 14 | `docs/registry/CC.toml:830 \| NormalityChecker/ErdosBorweinArrivals.lean:56 (n=2)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `CC-30` | 14 | `docs/registry/CC.toml:859 \| NormalityChecker/ErdosBorweinArrivals.lean:86 (n=1)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `CC-35` | 13 | `docs/registry/CC.toml:940 \| NormalityChecker/FredholmOrbit.lean:136 (n=1)` | `narrow_wording` | `hold` | `retain_with_wording_repair` | `lean+paper` | repair: `statement+input_sources:cult-claim-0002` |
| `CC-44` | 16 | `docs/registry/CC.toml:1089 \| NormalityChecker/ChebyshevPoleApproximation.lean:73 (n=4)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `CC-45` | 16 | `docs/registry/CC.toml:1116 \| NormalityChecker/WeightedLambertIdentities.lean:21 (n=4)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `CC-72` | 80 | `docs/registry/CC.toml:1609 \| NormalityChecker/Phase80LambertObservables.lean:117 (n=5)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `CC-73` | 81 | `docs/registry/CC.toml:1627 \| NormalityChecker/Phase81RatesTransfer.lean:117 (n=4)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `DS-07` | 10 | `docs/registry/DS.toml:212 \| NormalityChecker/SignedShellDiscrepancy.lean:448 (n=1)` | `retain` | `retain` | `retain` | `lean+paper` | unchanged |
| `GF-07` | 20 | `docs/registry/GF.toml:129 \| NormalityChecker/CharacterLambertTransfer.lean:299 (n=5)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-18` | 21 | `docs/registry/GF.toml:363 \| NormalityChecker/ClassicalBarriers.lean:58 (n=6)` | `narrow_wording` | `narrow_wording` | `downgrade_with_wording_repair` | `paper` | repair: `statement+input_sources=[]`; bench: `BF-17(evidence:lean+paper->paper)` |
| `GF-37` | 24 | `docs/registry/GF.toml:794 \| NormalityChecker/Phase24Cores.lean:142 (n=9)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | bench: `BF-08(evidence:lean+paper->paper);BF-09(evidence:lean+paper->paper);BF-27(evidence:lean+paper->paper)` |
| `GF-39` | 24 | `docs/registry/GF.toml:839 \| NormalityChecker/Phase24Cores.lean:1266 (n=2)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement`; bench: `BF-20(evidence:lean+paper->paper)` |
| `GF-44` | 25 | `docs/registry/GF.toml:927 \| NormalityChecker/NafGeometricTransfer.lean:367 (n=19)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | bench: `BF-17(evidence:lean+paper->paper)` |
| `GF-48` | 25 | `docs/registry/GF.toml:1023 \| NormalityChecker/Phase17DiscrepancyBounds.lean:98 (n=3)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement+input_sources=[]`; bench: `BF-15(evidence:lean+paper->paper);BF-17(evidence:lean+paper->paper)` |
| `GF-49` | 26 | `docs/registry/GF.toml:1046 \| NormalityChecker/ToeplitzDeterminants.lean:529 (n=11)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement`; bench: `BF-10(evidence:lean+paper->paper)` |
| `GF-50` | 26 | `docs/registry/GF.toml:1076 \| NormalityChecker/HankelDeterminants.lean:371 (n=10)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `blurb+input_sources=['broadhurst-1998']` |
| `GF-56` | 26 | `docs/registry/GF.toml:1194 \| NormalityChecker/Phase17DiscrepancyBounds.lean:98 (n=3)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement`; bench: `BF-15(evidence:lean+paper->paper);BF-17(evidence:lean+paper->paper)` |
| `GF-59` | 27 | `docs/registry/GF.toml:1295 \| NormalityChecker/ExpansionArchitecture.lean:873 (n=4)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-61` | 27 | `docs/registry/GF.toml:1337 \| NormalityChecker/ExpansionArchitecture.lean:621 (n=6)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | bench: `BF-20(evidence:lean+paper->paper)` |
| `GF-62` | 27 | `docs/registry/GF.toml:1362 \| NormalityChecker/ExpansionArchitecture.lean:1009 (n=5)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-71` | 28 | `docs/registry/GF.toml:1573 \| NormalityChecker/ReciprocalPeriodicity.lean:2134 (n=3)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-73` | 28 | `docs/registry/GF.toml:1613 \| NormalityChecker/PellOstrowskiOrbit.lean:884 (n=4)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-82` | 29 | `docs/registry/GF.toml:1766 \| NormalityChecker/PellOstrowskiOrbit.lean:1259 (n=1)` | `downgrade_to_paper` | `retain` | `downgrade_with_wording_repair` | `paper` | repair: `blurb` |
| `GF-93` | 30 | `docs/registry/GF.toml:1940 \| NormalityChecker/ConstraintSynthesis.lean:1079 (n=1)` | `retain` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-103` | 31 | `docs/registry/GF.toml:2105 \| NormalityChecker/GuardedTranslations.lean:160 (n=3)` | `retain` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `blurb+input_sources=[]` |
| `GF-112` | 32 | `docs/registry/GF.toml:2252 \| NormalityChecker/InnovationInformation.lean:1135 (n=3)` | `retain` | `retain` | `retain` | `lean+paper` | unchanged |
| `GF-132` | 34 | `docs/registry/GF.toml:2584 \| NormalityChecker/LambertTransitionWindows.lean:656 (n=1)` | `retain` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-140` | 34 | `docs/registry/GF.toml:2719 \| NormalityChecker/MarkedListCapacity.lean:74 (n=3)` | `retain` | `retain` | `retain` | `lean+paper` | unchanged |
| `GF-157` | 35 | `docs/registry/GF.toml:3002 \| NormalityChecker/Phase35AffineCertificate.lean:186 (n=5)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-160` | 35 | `docs/registry/GF.toml:3052 \| NormalityChecker/Phase35Resonance.lean:107 (n=4)` | `downgrade_to_paper` | `retain` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-176` | 36 | `docs/registry/GF.toml:3308 \| NormalityChecker/SignedLambertAsymmetry.lean:44 (n=8)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-181` | 36 | `docs/registry/GF.toml:3400 \| NormalityChecker/CyclotomicSpectra.lean:211 (n=1)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement`; bench: `BF-08(evidence:lean+paper->paper)` |
| `GF-188` | 37 | `docs/registry/GF.toml:3518 \| NormalityChecker/SignedBorrowClosure.lean:25 (n=11)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-190` | 37 | `docs/registry/GF.toml:3556 \| NormalityChecker/CyclotomicSpectra.lean:77 (n=1)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-192` | 37 | `docs/registry/GF.toml:3591 \| NormalityChecker/SignedBorrowClosure.lean:171 (n=2)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-193` | 37 | `docs/registry/GF.toml:3610 \| NormalityChecker/SignedBorrowClosure.lean:412 (n=2)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-198` | 38 | `docs/registry/GF.toml:3693 \| NormalityChecker/RepresentationSynthesis.lean:140 (n=6)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-199` | 38 | `docs/registry/GF.toml:3710 \| NormalityChecker/RepresentationSynthesis.lean:194 (n=7)` | `retain` | `retain` | `retain_with_wording_repair` | `lean+paper` | repair: `statement` |
| `GF-203` | 38 | `docs/registry/GF.toml:3777 \| NormalityChecker/RepresentationSynthesis.lean:231 (n=4)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-205` | 38 | `docs/registry/GF.toml:3809 \| NormalityChecker/RepresentationSynthesis.lean:320 (n=2)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-208` | 38 | `docs/registry/GF.toml:3857 \| NormalityChecker/RepresentationSynthesis.lean:717 (n=2)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-209` | 38 | `docs/registry/GF.toml:3873 \| NormalityChecker/SignedBorrowClosure.lean:122 (n=2)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-214` | 39 | `docs/registry/GF.toml:3961 \| NormalityChecker/FrontierEscape.lean:1194 (n=2)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-220` | 39 | `docs/registry/GF.toml:4062 \| NormalityChecker/FrontierEscape.lean:767 (n=2)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-442` | 47 | `docs/registry/GF.toml:7961 \| NormalityChecker/EulerCubeCoverage.lean:1369 (n=14)` | `retain` | `retain` | `retain` | `lean+paper` | unchanged |
| `GF-448` | 47 | `docs/registry/GF.toml:8066 \| NormalityChecker/CrossRadixStoneham.lean:930 (n=1)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-449` | 47 | `docs/registry/GF.toml:8081 \| NormalityChecker/LambertDivisibilitySpectrum.lean:462 (n=12)` | `retain` | `retain` | `retain` | `lean+paper` | unchanged |
| `GF-451` | 48 | `docs/registry/GF.toml:8134 \| NormalityChecker/LambertDivisibilitySpectrum.lean:1648 (n=7)` | `downgrade_to_paper` | `retain` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-452` | 48 | `docs/registry/GF.toml:8159 \| NormalityChecker/LambertDivisibilitySpectrum.lean:870 (n=6)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-457` | 49 | `docs/registry/GF.toml:8289 \| NormalityChecker/LambertPairSeparation.lean:144 (n=4)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-458` | 49 | `docs/registry/GF.toml:8311 \| NormalityChecker/LambertActualDigits.lean:846 (n=4)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-461` | 50 | `docs/registry/GF.toml:8363 \| NormalityChecker/ClassicalDigitBounds.lean:3089 (n=9)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-462` | 50 | `docs/registry/GF.toml:8390 \| NormalityChecker/ClassicalDigitBounds.lean:512 (n=15)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-466` | 51 | `docs/registry/GF.toml:8469 \| NormalityChecker/GlobalArithmeticBounds.lean:743 (n=14)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-469` | 51 | `docs/registry/GF.toml:8534 \| NormalityChecker/GlobalArithmeticBounds.lean:989 (n=7)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | bench: `BC-33(evidence:lean+paper->paper)`; align scope label (§3.6) |
| `GF-470` | 51 | `docs/registry/GF.toml:8560 \| NormalityChecker/GlobalArithmeticBounds.lean:155 (n=5)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-474` | 52 | `docs/registry/GF.toml:8634 \| NormalityChecker/ClassicalDigitObstructions.lean:2511 (n=9)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-476` | 52 | `docs/registry/GF.toml:8678 \| NormalityChecker/ClassicalDigitObstructions.lean:36 (n=5)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement+scope` |
| `GF-477` | 52 | `docs/registry/GF.toml:8702 \| NormalityChecker/ClassicalDigitObstructions.lean:768 (n=6)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-478` | 52 | `docs/registry/GF.toml:8726 \| NormalityChecker/ClassicalDigitObstructions.lean:1261 (n=6)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-482` | 53 | `docs/registry/GF.toml:8798 \| NormalityChecker/ComplementaryRadixBounds.lean:773 (n=16)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement+scope` |
| `GF-483` | 53 | `docs/registry/GF.toml:8833 \| NormalityChecker/ComplementaryRadixBounds.lean:116 (n=8)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | bench: `BC-33(evidence:lean+paper->paper);BC-41(evidence:lean+paper->paper)`; align scope label (§3.6) |
| `GF-488` | 54 | `docs/registry/GF.toml:8928 \| NormalityChecker/Phase54ArithmeticCertificates.lean:370 (n=5)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-489` | 54 | `docs/registry/GF.toml:8952 \| NormalityChecker/Phase54ArithmeticCertificates.lean:960 (n=3)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-490` | 54 | `docs/registry/GF.toml:8974 \| NormalityChecker/Phase54ArithmeticCertificates.lean:817 (n=5)` | `hold` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement+scope+companion_atlas:BA-249` |
| `GF-494` | 55 | `docs/registry/GF.toml:9044 \| NormalityChecker/Phase55ClassicalRecurrence.lean:176 (n=5)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-502` | 56 | `docs/registry/GF.toml:9233 \| NormalityChecker/Phase56ClassicalRecurrence.lean:42 (n=12)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-507` | 57 | `docs/registry/GF.toml:9372 \| NormalityChecker/Phase57TernaryCarry.lean:624 (n=2)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-511` | 57 | `docs/registry/GF.toml:9444 \| NormalityChecker/Phase57TernaryCarry.lean:53 (n=24)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-518` | 59 | `docs/registry/GF.toml:9666 \| NormalityChecker/Phase59NonMonicQuadratic.lean:622 (n=41)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | change status; align scope label (§3.6) |
| `GF-519` | 59 | `docs/registry/GF.toml:9725 \| NormalityChecker/Phase59AbcRadicals.lean:540 (n=19)` | `narrow_wording` | `narrow_wording` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-525` | 60 | `docs/registry/GF.toml:9884 \| NormalityChecker/Phase60Bridges.lean:418 (n=6)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-526` | 60 | `docs/registry/GF.toml:9909 \| NormalityChecker/Phase60Bridges.lean:50 (n=11)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-529` | 60 | `docs/registry/GF.toml:9974 \| NormalityChecker/Phase60Bridges.lean:796 (n=7)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-536` | 62 | `docs/registry/GF.toml:10110 \| NormalityChecker/Phase62MultiBaseDiscrepancy.lean:48 (n=25)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-543` | 63 | `docs/registry/GF.toml:10275 \| NormalityChecker/Phase63DoublingWindowDiscrepancy.lean:42 (n=41)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-549` | 64 | `docs/registry/GF.toml:10452 \| NormalityChecker/Phase64ParityThreshold.lean:520 (n=18)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-557` | 65 | `docs/registry/GF.toml:10620 \| NormalityChecker/Phase65HigherDegreeCarry.lean:147 (n=8)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-558` | 65 | `docs/registry/GF.toml:10646 \| NormalityChecker/Phase65SharpParity.lean:203 (n=7)` | `narrow_wording` | `narrow_wording` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-559` | 65 | `docs/registry/GF.toml:10672 \| NormalityChecker/Phase65EulerVariableLags.lean:50 (n=8)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-581` | 73 | `docs/registry/GF.toml:11033 \| NormalityChecker/Phase73Finite.lean:166 (n=4)` | `retain` | `retain` | `retain` | `lean+paper` | unchanged |
| `GF-589` | 78 | `docs/registry/GF.toml:11151 \| NormalityChecker/Phase78Multipliers.lean:63 (n=8)` | `downgrade_to_paper` | `retain` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `GF-593` | 79 | `docs/registry/GF.toml:11217 \| NormalityChecker/Phase79TailsTransfer.lean:31 (n=12)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-596` | 80 | `docs/registry/GF.toml:11269 \| NormalityChecker/Phase80PrimeOrder.lean:268 (n=1)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-601` | 81 | `docs/registry/GF.toml:11355 \| NormalityChecker/Phase81JointTails.lean:26 (n=1)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-602` | 81 | `docs/registry/GF.toml:11373 \| NormalityChecker/Phase81JointTails.lean:39 (n=3)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `GF-604` | 81 | `docs/registry/GF.toml:11408 \| NormalityChecker/Phase81AnalyticDeform.lean:48 (n=9)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `LS-34` | 83 | `docs/registry/LS.toml:716 \| NormalityChecker/Phase83ShellAssembly.lean:377 (n=8)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `LS-35` | 83 | `docs/registry/LS.toml:734 \| NormalityChecker/Phase83AnalyticAlgebraic.lean:42 (n=8)` | `narrow_wording` | `downgrade_to_paper` | `downgrade_with_wording_repair` | `paper` | repair: `statement` |
| `ST-27` | 14 | `docs/registry/ST.toml:739 \| NormalityChecker/ProductThreeFiveInterpolation.lean:168 (n=5)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | status only (preserve Lean links) |
| `ST-29` | 14 | `docs/registry/ST.toml:810 \| NormalityChecker/ProductThreeFiveNonrectangularOrdinary.lean:246 (n=3)` | `downgrade_to_paper` | `downgrade_to_paper` | `downgrade_to_paper` | `paper` | bench: `BC-50(prose:Lean-supported->paper_with_Lean_core)` |

## 5. Reproducible Verification

Use a full Git checkout containing the opening revision. The default integrated run compares all fields of each historical record with the approved projection. The locations in the table and receipt refer to the opening records. Five new source lists shift some line numbers in the integrated TOML. The receipt excludes later registrations from the historical counts.

The [integrated receipt](expected.txt) records the live declaration manifest. The [original opening receipt](expected-opening.txt) preserves the bytes from the Track E repair at `0bcb5595`. Use `--mode opening` to replay the pinned baseline and its projection with the current verifier and live declaration locators. This mode does not certify the integrated files. Both modes run the same controls. The `--self-test` flag prints just their results.

Run from the repository root.

```sh
python3 -I -B notes/phase100/Coverage/check_audit_97.py --mode opening
python3 -I -B -O notes/phase100/Coverage/check_audit_97.py --mode opening
python3 -I -B notes/phase100/Coverage/check_audit_97.py
python3 -I -B -O notes/phase100/Coverage/check_audit_97.py
python3 -I -B notes/phase100/Coverage/check_audit_97.py --self-test
python3 -I -B -O notes/phase100/Coverage/check_audit_97.py --self-test
```

## Final integration

The [independent recheck](../../../reviews/phase100/E-recheck.md) prompted two follow-up corrections in the [ledger](ChangeLedger.md). The LS-35 title now describes a countable sequence of stages. GF-684 now identifies the countable intersection as a formal consequence. The 24-record comparison above describes the opening state. The final verifier checks these two changes, all four rosters, and 34 negative controls. The current reference bytes are in [expected.txt](expected.txt). Earlier review digests identify their respective inputs.
