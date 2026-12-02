# Phase 41 R3a: independent review of W1-GH-Astra, W1-IJ-Sol and W1-KL-Astra

- **Reviewer:** Claude Sonnet 5.5 (review sub-agent relayed by T3 Code thread `7d172587-0e3d-4eb1-9835-51fa541188ff`).
- **Reviewed commit:** `8a5c56fb2813c36e23e86c9645ab8cc7f9837525` (branch `t3/phase41-r3a-wave1-review`).
- **Scope of edits:** this file only. No reviewed note or script was modified.

> **Disclaimer.** This is a cross-provider AI review. It is **not** independent human peer review. It does not change any evidence label, benchmark status or registry entry, and it must not be cited as peer review.

## 1. Verdicts

| Deliverable | Verdict | Critical | Moderate | Minor |
|---|---|---|---|---|
| `W1-GH-Astra` (log frontiers, rays, H1–H4) | **Accept** (minor repairs recommended) | 0 | 0 | 5 |
| `W1-IJ-Sol` (joint cell laws, packets, resets) | **Accept with repairs** | 0 | 1 | 3 |
| `W1-KL-Astra` (Euler/theta automata) | **Accept** (minor repairs recommended) | 0 | 0 | 4 |

No stated theorem was found false. No numeric claim disagreed with its script. The one Moderate item is an evidence-label inflation, not a mathematical error.

## 2. Computational verification (all three deliverables)

| Check | GH | IJ | KL |
|---|---|---|---|
| `python -B <script>` exit code (Windows) | 0 | 0 | 0 |
| Same run on `hail` (Linux), output identical | yes | yes | yes |
| Independent AST scan (my own tool, not the script's `audit`): float/complex literals, true division, `float`/`math`/`cmath` calls | none | none | none |
| Dynamic check (instrumented run for float-valued intermediates) | 0 floats | 0 floats | 0 floats |
| Script's own audit rejects `/` and `**` | `/` yes; `**` **allowed** (see m-GH-2) | yes | yes (self-tested on snippets) |

IJ's final line `SUMMARY | 10878 exact checks passed, zero floats` was reproduced. `python scripts/portal.py check` passes. `git status` was clean before this file was added. No registry entries exist yet for these deliverables (expected at this stage).

## 3. W1-GH-Astra

Files: `notes/phase41/w1-log-frontiers-rays-astra.md`, `scripts/phase41_log_frontiers_rays_astra.py`.

### 3.1 Verified line by line

- **12-node dyadic ln 2 identity** (note lines 34–55). I re-derived the node list (k,j,h,a) and the Fermat congruence p·S_n ≡ R(p/n) (mod p) independently in exact arithmetic. The band 12n < p ≤ 24n, the full odd-denominator rate 1/10, the shifted binary-depth limsup 3/5 and κ = 120 all reproduce. The six-node comparison constants 18/κ < 3/20 and 195/κ − 1 < 5/8 are correct.
- **Schedule optimality.** The tied-node subset sums 732/72/−360/516 are correct. The real-slope argument is valid for the stated schedule class. The statement is a per-guaranteed-precision-slope optimum and, for reduced depth, an optimum over rational schedules (see m-GH-4).
- **Mixed 3-adic example.** The rate (12 + 6 ln 3)/120 < 5/32 reproduces.
- **G4** (simultaneous local slopes, n_j = C(∏l)^j, endpoint condition) is consistent. **G6** (positive grouping via restricted sums) is consistent with the cited input.
- **G5 fixed-S obstruction and order of limits.** The argument (Matveev, Zsigmondy, Phase 40 E40-3, liminf ≥ 1/2) is coherent, and the order of limits (S fixed, then n → ∞) is stated correctly.
- **H1/H2.** The uncovered-window integer test, the clean/uncovered shell split with 0 < η < τ < pη, and the mixing weights d(z) are right. **BA-111** (b = D = 16, C = p = 3) gives d₋ > 2/5 as claimed; the lower zero-digit frequency > 2/5 is correct. I also tested signed C, τ = 3/2 and m = 2 independently (my `h2_general.py`); all valid parameter tuples passed.
- **H3 (CR-07/ternary consecutive-block discrepancy).** I re-ran the chain (unique-maximal prime q, Teichmüller character, p-adic depth e = k + U − v_p(Z_w), Gauss-sum/CRT completion). The explicit onset J ≥ max(128, S, 8(A+2), 2B) and the bound 100p²(T+1)(J+2)³p^(−J/16) check against the constants the script prints. The finite certificate (56 binary, 50 ternary nonempty blocks) reproduces.
- **H4** (S ≤ γ log N, γ < 1/16, comparison with F_K) is consistent.

### 3.2 Findings

- **m-GH-1 (Minor): replay of H2 narrower than the stated theorem.** `gaps()` in the script (≈ lines 250–271) tests only τ = 1, m = 1, C > 0 and uses `int()` truncation. The note (≈ lines 130–143) states the signed-C floor, ceiling τ, general m and the finite-family version. My independent test passes, so the statement stands, but it is not replayed. *Repair:* add cases such as (b, D, C, p, s, m) = (12, 8, −3, 5, 1, 2) with `//` and exact integer ceilings, or restrict the "Finite certificate" claim to the replayed range.
- **m-GH-2 (Minor): `**` is allowed by the GH audit.** IJ and KL ban it. The dynamic check found no floats. *Repair:* ban `Pow` or route it through a checked integer-power helper.
- **m-GH-3 (Minor): hard-coded summary text.** Several printed summary figures (precision 123, 17017, 72, 206, 120) are literals backed by earlier asserts. *Repair:* print the computed tuples.
- **m-GH-4 (Minor): optimality scope.** Lines ≈ 51–55 should say that rates are per guaranteed precision slope and that reduced-depth optimality is for rational schedules. G5 and the reduced-depth part have no replay and rest on Phase 40 E40-3. State that dependence in the evidence line.
- **m-GH-5 (Minor): "including cell endpoints"** (line 197) versus the code, which checks one k per cell w. *Repair:* reword to match what is run.

**Evidence grades.** Paper proof, Finite certificate and External input are used correctly. No benchmark status is changed from a finite computation.

## 4. W1-IJ-Sol

Files: `notes/phase41/w1-joint-cell-packets-sol.md`, `scripts/phase41_joint_cell_packets_sol.py`.

### 4.1 Verified line by line

- **§4.4 scalar reconciliation.** I recomputed from GF-177's pole data. T₁+2T₂ gives (1/2, 3/4). 3T₁+2T₂ gives (1/4, 1/2). T₂₀+T₂₈+T₃₅ gives (7/10, 7/8). The pole values 2/35, 1/42, 0 on [35,60), [60,84), [84,105) and the run length 21 are correct.
- **Binary joint law of (T₁, T₂).** Primitive relations (1,2) and (3,2), Haar mixture on x + 2y = 0 and 3x + 2y = 0, weight w ∈ [1/4, 1/2], joint dimensions (1,1), mutual-information rate 1, conditional rate 0 and circular box discrepancy D = (1+2w)/24 ∈ [1/16, 1/12] all check. The finite-state and entropy statements rest on BHV 5.4/5.10 as cited.
- **Mixed-order annihilator criterion and maximal rank Σφ(d_p)Σs.** The saturated lattice L_u and connected subtorus H_u argument is correct, and the rank formula reproduces on the scripted cases.
- **Multi-prime log-phase subgroup extension, signed resets, positional obstruction J6.** Consistent; signed labels reproduce.
- **Sparse polynomial Lambert rows, Dim_FS = 0.** The prime-column sparsity (PNT) and the separated-event argument (line 100, External input) are valid.
- **Lean link.** `NormalityChecker/SmoothOrbit.lean:207` (`fixed_support_orbit_estimate`) gives a qualitative fixed-support estimate. The note's use of it is qualitative and matches.

### 4.2 Findings

- **M-IJ-1 (Moderate): "Lean-supported paper proof" is applied too broadly.** Line 11 defines the label as "uses the cited kernel estimate or registry result", and it is attached at lines 53, 82, 114, 138 and 180. Only the fixed-support Fourier step is kernel-verified, and that step is qualitative. The discrepancy closed form, entropy values, flow integrals, signed-label arguments and the scalar reconciliation are paper arguments built on registry results. Under AGENTS.md these are **Paper proof**. Citing a registry result does not make a deduction Lean-supported. *Repair:* define the label strictly (a named Lean declaration carries the step), reserve it for the fixed-support Fourier step, and relabel the remaining paragraphs as Paper proof with the registry inputs named. No mathematics changes.
- **m-IJ-2 (Minor): Mahler citation.** Line 34 links `https://doi.org/10.4171/DMS/8/18`, which resolved (when I checked) to a different Mahler item ("On the measure of all S-numbers"-type reprint), not the p-adic Hermite–Lindemann statement. *Repair:* cite the intended Mahler paper by journal reference (J. reine angew. Math. 166 (1932), the paper on the exponential function and logarithm), and verify that the DOI points at that article before keeping it.
- **m-IJ-3 (Minor): supersession of GF-234 not stated.** GF-234 records "exact dimensions of T₁+2T₂ remain open" and dim_J ∈ [1, 5/4]. The note settles these (joint dimensions (1,1)). It should say so explicitly and flag that registry/ledger updates are pending. In the third §4.4 bullet (line 132 area), "Both GF-233 upper bounds are attained" is true for all three pairs; the wording suggests two.
- A purely editorial point (no finding number): the registry has no entries for the new results yet, so no benchmark or GF status changes follow from this note until they are registered.

**Evidence grades.** External input (Mahler, PNT, BHV) and Finite certificate (10878 exact checks) are correct. Only the Lean-supported label needs repair.

## 5. W1-KL-Astra

Files: `notes/phase41/w1-euler-automata-astra.md`, `scripts/phase41_euler_automata_astra.py`.

### 5.1 Verified line by line

- **Exact order-2 theorem for D^jE(2^(−k))/17** (j ≡ 10 mod 16, k ≡ 0 mod 8; note line 69). Recomputed with exact digits; the family and the quarter-count argument hold.
- **All-odd-denominator synchronized CRT decision procedure.** The head-automaton and orientation/side σ at zero atoms (I_B(v, σ)) are correctly defined. The procedure is sound on all 180 cases I ran (denominators d < 90, j ≤ 6); none was uniform, as the prime-obstruction section predicts.
- **Irrational binary one-frequency.** For {Y} the one-frequency 5/12 + √3/72 and for |Y| the complement 7/12 − √3/72 follow from the √3 polygon-area law for P(D)E + Q(D)E³. I verified the formula by hand and against ~8M actual binary digits of the series at denominators 17 and 35. At denominator 35: D E(1/2)/35 gives 0.49416 (prefix mean) versus the predicted 83/168 ≈ 0.49405, and D(E³)(1/2)/35 gives 0.50350 versus 141/280 ≈ 0.50357. Agreement is within finite-size noise.
- **Prime obstruction.** For primes with 2 primitive, p + 1 | 8W is correct, and the single nonzero doubling orbit is uniform conditional on being visited, with positive zero mass.
- **Square/hexagonal theta orbit laws** (coprime denominator dividing 8/12, constants (h, c)) reproduce.
- **Conditional two-prime short-gap recursion** U(T/4M) ≤ 8M U(T)² is correctly labelled **Conditional**.
- **Higher Euler powers** (CM case): width (r − 2)·log_b(n)/4 and the 2-adic residue structure reproduce.

### 5.2 Findings

- **m-KL-1 (Minor): corrupted text at line 13.** "single-series polynomial differential value in ?1 is irrational" contains a literal `?1` (lost symbol). *Repair:* restore the intended evaluation point and state the conclusion precisely ("irrational, indeed not radix-rational").
- **m-KL-2 (Minor): scope of "such a prime" at line 63.** The sentence "the same argument excludes every power of such a prime" reads as covering all primitive-root primes. It applies to p ≡ 1 (mod 4) only, because the quarter-count fails for p ≡ 3 (mod 4). Powers 9, 27, 121, … are not covered. Numerically no uniform case turned up (d < 90, j ≤ 6). *Repair:* restrict the sentence to p ≡ 1 (mod 4) and list the p ≡ 3 (mod 4) powers as **Open**, or supply the argument.
- **m-KL-3 (Minor): label the 4096-bit prefix pair counts** printed by `actual_binary_prefix` as a finite-size sanity check, not evidence for a limit law.
- **m-KL-4 (Minor): the irrational one-frequency computation is paper-only.** The verifier does not check 5/12 + √3/72 in exact arithmetic. *Repair:* add exact Q(√3) arithmetic to the verifier; the claim is correct as checked by hand and by digits.

**Evidence grades.** Paper proof, Finite certificate, Conditional and Open are used correctly apart from m-KL-2 (an unstated Open case).

## 6. Independent checks performed

- Own AST scanner and an instrumented dynamic float watcher for all three scripts; Windows and `hail` runs diffed.
- Exact re-derivation of the 12-node/six-node frontier rates, the mixed 3-adic rate, and the BA-111 and H2 parameters (including signed C, τ = 3/2, m = 2).
- H3 constant chain recomputed.
- IJ §4.4 rates and the binary joint-law discrepancy formula recomputed from GF-177/GF-233 data.
- KL: digit-level checks of the order-2 family at 17, one-frequency predictions at 17 and 35 (8M bits), a 180-case prime-obstruction search, and theta digit tests.
- Registry (`GF.toml`: GF-177, 190, 211, 232–238, 240) and benchmark files consulted for consistency.

## 7. Limits of this review

Cross-provider AI review is not independent human peer review. Citations were checked by DOI resolution and journal metadata only. Statements resting on external theorems (Mahler, BHV, Matveev, Zsigmondy, PNT, DdSH) were checked for correct use of hypotheses, not re-proved. Finite computations are finite measurements and establish no limit statement.
