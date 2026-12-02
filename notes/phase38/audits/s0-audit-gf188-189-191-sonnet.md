# Phase 38 Stage 0 audit: GF-188, GF-189, GF-191 (Sonnet 5.5 High)

Auditor: `S0-Audit-Sonnet` (Claude Sonnet 5.5 High, Anthropic). Base commit `780f4fb`. Authors under audit: Sol/Gemini (Phase 37).

**Scope notice.** This is a cross-provider AI adversarial review. It is **not** independent human peer review and does not change any evidence label by itself. Nothing below promotes, demotes or re-labels a registered result; it records what was checked, what replayed, and what should be repaired.

Audited artefacts (read in full, not via R1/R2 summaries):

| Result | Note | Script |
|---|---|---|
| GF-188 | `notes/phase37/w1-signed-descent-sol-gemini.md` (362 lines) | `scripts/phase37_signed_descent_sol.py` |
| GF-189 | `notes/phase37/w1-ordinary-squarefree-sol.md` (180 lines) | `scripts/phase37_ordinary_squarefree_sol.py` |
| GF-191 | `notes/phase37/w1-pointprocess-reciprocal-sol.md` (240 lines) | `scripts/phase37_pointprocess_reciprocal_sol.py` |

Inherited inputs consulted: Phase 36 `scripts/phase36_eplus_asymmetry.py`, `scripts/phase36_w2_lambert_discrepancy.py`, `notes/phase36/w1-eplus-simple-nonnormality-gemini.md`, registry entries GF-176/179/186/188/189/191 in `docs/registry/GF.toml`, and the Phase 37 R1 note and the Stage 0 GF-176/179/180 audit (for consistency only).

## Verdict

**All three results stand as stated at their registered evidence level.** Conditional and External-input parts remain labelled as such.

- **Critical: 0.**
- **Moderate: 2** (one for GF-188, one proof-density item for GF-189).
- **Minor: 7.**

No finding invalidates a published conclusion. The two Moderate items are gaps in written justification (a theorem used but not stated in the form needed; a compressed derivation), not detected errors. Repairs are listed per finding.

## 1. Replay log (all three scripts, `python -B`)

Run from the repo root on the Windows host (pure Python, no Lean).

| Script | Exit | Output (abridged) | Matches note? |
|---|---|---|---|
| `phase37_signed_descent_sol.py` | 0, ~45 s | `C_{s2,odd} <= 1.177436`, `raw_+ <= 0.588718`, `raw_- <= 0.350914`; ordinary `f0 >= 0.500740` (k=20..29), `>= 0.525609` (k>=30); second row `f0 >= 0.506081` (k=19..29), `>= 0.533806` (k>=30); `f1` enclosures at k=19..500; `PASS: 30405 exact carry/radix cases, 658 Bernstein/threshold/bracket checks, 230409 outward-rounded grid entries` | Yes |
| `phase37_ordinary_squarefree_sol.py` | 0, ~3 s | `BA-70: D_59 = 30642491864628854788/34011184385901985733`; `E(4)/E(8)/E(16)` occupancies and `D+` bounds; three `Conditional discrepancy gap` lines; carry-identity and Poisson-moment passes | Yes |
| `phase37_pointprocess_reciprocal_sol.py` | 0, ~2 s | isolation 1538; words 440; bundles 216; cubic parity 1728; Stoneham lifts 21; collisions 27; gap `(752805, 752905, 19683, 13600586798161131821594042829095259751157187732967879822)` | Yes |

**Zero-float / outward-rounding discipline.**
- Static: `phase37_pointprocess_reciprocal_sol.py:228-233` asserts there are no `float`/`complex` AST constants. The other two scripts use `Fraction`/integers throughout.
- Dynamic: I instrumented all three runs (wrapping `float`, `math` transcendental entry points and `Fraction.__float__`) and observed **no float construction or float arithmetic on certified paths** in any of them. The only decimal rendering is `frac_to_dec_up` / `//` truncation in print statements (`phase37_signed_descent_sol.py:426`, `phase37_ordinary_squarefree_sol.py:148`), which round in the stated conservative direction.
- Grid enclosures in script 1 (`mark_enclosures`, lines 126-148; `certify_s2_constants`, 87-123) are outward-rounded rational bounds on a G=128 grid at scale 10^18. I re-derived the stick-breaking recursion independently (see 2.1) and the enclosures contain my values.

## 2. Independent re-derivations

### 2.1 GF-188 (signed Lambert / signed-floor descent)

1. **Coefficient formulas.** `c_+(m) = (1 - v_2(m)) tau(odd(m))` and the squarefree counterpart (`c = 2^omega(odd)` for odd m, `0` for m ≡ 2 mod 4, `-2^(omega+1)` for 4 | m) recomputed by brute force; they match the note (Prop. 2.1, lines 179-205).
2. **Carry conservation** `d_j = p~_j - m~_j + C_j - 2 C_{j-1}` re-derived from signed-floor arithmetic. `check_signed_floor_carries` (329-342) agrees with my own exhaustive replay.
3. **Stick-breaking functions.** `u F_r(u) = ∫_{u-1}^u F_r + ∫_0^{u-1} F_{r-1}` and `u E(u) = ∫_0^u E + ∫_0^{u-1} E` re-solved numerically (independent quadrature, not the script's grid). `F_0(200)` and `E[2^W] <= 113.291225` are consistent with the enclosures. The Poisson–Dirichlet(1) origin (Billingsley 1972) is correctly cited as External input.
4. **Isolation implication.** I coded the five-failure-mode implication (note lines 285-336) as a stand-alone combinatorial checker on about 70,000 randomly generated (anchor, opponents, h) configurations using the stated definitions of `I(m,h)`, `Δ_h`, `W`, `q_actual` and the bad/good split. Whenever none of the five modes fired, `T_anchor > T_opp` held in every case. Injectivity of `(m,h) -> j = q_0 - a - 1 - h` and of `m -> q_0(m)` among surviving isolated anchors holds.
5. **Degree-13 nonpositivity polynomial.** Roots {2,3,5,6,8,9,11,12,14,15,17,18} recovered by exact rational root testing. Nonpositivity on [0,6] at 1/β = 200 follows from the stated factorisation. Bernstein monotonicity on 48 segments re-checked in exact arithmetic (`prove_monotone`, 188-203).
6. **Canonical-NAF block floors.** My own vectorised DP (separate implementation, bitmask over all 2^ℓ words) reproduces `naf_floor_dp` (345-362) **exactly for ℓ = 2..23** (for example κ(12) = 2579/8192, κ(16) = 167481/524288, κ(23) = 31224263/96468992). The minimum of κ over ℓ = 12..23 is 0.31482, above the 0.31321 threshold used in the radix check, so `check_radix_floors` (365-390) is sound.
7. **Companion floor / Bonferroni.** Selberg-upper on even tuple orders and band-Bonferroni lower on odd orders (Phase 36 GF-176 local Gaussian factorial-moment theorem, γ = 1/26, 1/β = 200, T_max = 6). The arithmetic of `companion_floor` (257-277) and `adaptive_cut_bound` (280-314) re-derived; the final floors `f0 >= 0.500740 / 0.506081` replay to the digit.
8. **Submultiplicative popcount Euler product** `C_{s2,odd} <= 1.177436`: local factors re-derived; the bound is conservative.

### 2.2 GF-189 (ordinary / squarefree raw counts, carries, arc-chain discrepancy)

1. **Raw-count concentration and Gaussian fluctuations** (note §1, lines 14-56): GF-136 truncated comparison plus compound-Poisson moments. The `check_transport_and_poisson_moments` identities (`|before Δ after| = 2 min(width, displacement)`; leading coefficient `(s-1)!!` of the centred Poisson moment) re-derived by hand and by script.
2. **Ergodic-component argument for the E*(2) seam** (GF-186) is consistent with its stated conditional nature; the note keeps the seam under a `Conditional` label.
3. **Carry/digit identities** (§4, lines 137-171): `cut[start] == arrival//2 + incoming//2 + parity` and the finite-carry versus cut inequality re-derived. The isolated-pile residue `carries([0]*(gap+1)+[size])` tested for gap ≤ 12 and for terminal carry 1.
4. **BA-70 / arc-chain discrepancy.** `periodic_discrepancy(59) = 30642491864628854788/34011184385901985733 > 9/10 >= periodic_discrepancy(58)`, with mixture perturbation `(1 - 1/2048) D_59 > 9/10`, recomputed independently. `phase_gap` (83-96) re-implemented from the prose and matches on all radial-floor inputs, including the three conditional lines (each gap `> 1/10`).
5. **Occupancy / `coverage`** (71-80): CRT residue masses (`residue_masses`, 19-48) re-derived with a separate floor-division loop; `sum(masses) > 1 - 10^-6` holds; occupancy lower bounds `O_16 >= 0.8361023`, `O_11 >= 0.6971584`, `O_10 >= 0.6168711` reproduce.

### 2.3 GF-191 (point-process theorem, reciprocal/Stoneham lifts, cubic gap)

1. **L1 (Theorem 6, GF-179 input).** Theorem 6 uses the moving-window circular-rectangle count with error `<= C_{y,b} sqrt(M (1 + log(T/M) + loglog 4T))` at `M = T/4`, `L_0 = 0`. I checked this against the registered GF-179 statement; the use is within the stated range. The Li uniform oscillatory estimate remains **External input** (no upgrade).
2. **Word laws / interior digits.** `check_words_and_residues`: the identity `floor(b^L * frac) = digit * (b^L - 1)/(b-1)` over `head` and `sign` cases, and the residue `-(b-2) mod (b-1) = 1`, re-derived.
3. **Cyclic bundle distributions** (`check_bundle_words`): counting `|counts| = b^L`, each class of size `b^(size-L)`, with the omitted constant word removed; the `1/b^size` deviation bound holds.
4. **Cubic-character parity** (`check_cubic_parity`, 1728 profiles): my own Eisenstein-integer computation agrees. The seam condition (7) is correctly left **Open**.
5. **Stoneham lifts** (`check_stoneham_lifts`, 21 lifts, 27 collision identities): identities `(a+ε)·shadow − 1 = (ε/a)^3`, the lift congruence and the collision-excess identity `equal_pairs = prefix^2/width + excess` re-derived exactly.
6. **Finite gap certificate** for `C_1(3)^3` (`check_cube_gap`): independent triple loop with a separate valuation computation reproduces `values[]`. Gap `(752805, 752905)`, depth denominator `19683` and the excluded-denominator cutoff `13600586798161131821594042829095259751157187732967879822` all match. This is a **Finite certificate** and is not used as more.

## 3. Findings

Severity: Critical = published conclusion wrong or unsupported; Moderate = proof gap or misleading claim whose repair is needed before the result is cited as a clean theorem; Minor = presentation, definition or scope hygiene.

### Moderate

**M1 (GF-188): local factorial-moment theorem is used in a class-dependent-window form that is not stated.**
- *Where:* `notes/phase37/w1-signed-descent-sol-gemini.md` §3.1-3.5 (lines 243-336), companion/Bonferroni step; implemented in `scripts/phase37_signed_descent_sol.py:257-277` (`companion_floor`) and `280-314` (`adaptive_cut_bound`).
- *Diagnosis:* The companion floor and adaptive buffer `Δ_h ∈ [6,21]` apply the Phase 36 GF-176 local Gaussian factorial-moment theorem (γ = 1/26, 1/β = 200, T_max = 6) to windows whose endpoints depend on the anchor class (through `Δ_h`, `a`, `b`, `W(m)`). GF-176 is stated for class-independent windows. The step "apply GF-176 uniformly over the class-dependent windows and sum" is plausible (each window has length at most the T_max-controlled maximum and the class index set is finite) but the uniformity in the class parameter is asserted, not proved.
- *Repair:* Add a short lemma: "Let a finite family of windows, each of length at most L, be indexed by a class label ranging over a set of size at most K(β). Then the GF-176 error terms sum over the family with at most a factor K(β)", with K(β) given explicitly for 1/β = 200. Alternatively register a uniform corollary of GF-176. No numerical change is expected: the certified floors already absorb a (1+ε) slack that appears to dominate the factor, but the note should show this.
- *Impact on evidence label:* none (remains Paper proof with Finite-certificate arithmetic). Recommended before Phase 38 builds on the `f0` floors.

**M2 (GF-189): §1 raw-count transfer is highly compressed.**
- *Where:* `notes/phase37/w1-ordinary-squarefree-sol.md` §1, "Finite-order comparison for the truncated stream" and "Transferring to the actual source expansions" (lines 32-56).
- *Diagnosis:* The passage from the GF-136 truncated comparison to the untruncated source expansion, including the sieve-loss and product-loss constants used in `check_ordinary_discrepancy` (`phase37_ordinary_squarefree_sol.py:134-148`), is stated in two short paragraphs. I could reconstruct every step, and the inherited `exponential_loss` / `check_displacement` asserts validate the numerics, but a reader cannot verify the link between the printed constants and the prose without reading the script.
- *Repair:* Add one displayed chain of inequalities (truncation error ≤ product loss, sieve error ≤ sieve loss, shift ≤ cost) with the constants for k = 2, 3, 4 tabulated next to the script's tuple (`stretch, width, cap, J, product, sieve, shift, transition, ceiling`).
- *Impact:* proof density only; no mathematical error found.

### Minor

**m1 (GF-188): `η_bad` is used but never defined.** `w1-signed-descent-sol-gemini.md:298` and `:306` use `η_bad`. The only definition is the script's `BAD_SLACK = F(1, 10**10)` (`phase37_signed_descent_sol.py:43`, used at 239, 251, 290). *Repair:* define `η_bad := 10^-10` (the finite-P slack for the bad-atom count) at first use and cross-reference `BAD_SLACK`.

**m2 (GF-188): failure-mode text versus script bookkeeping.** The note's mode (3) bounds the left-opponent spill by `(b + 1 - W(m'))_+` columns; the script's `fixed_budgets` (243-254) folds modes (2) and (3) into `short_raw`. Equivalent but unlabelled. *Repair:* one sentence mapping modes (1)-(5) to `w0_drop`, `short_raw`, `bad` and `far`.

**m3 (GF-188): evidence label not in the note header.** The preamble (line 4) lists "coordinator audit fixes" but there is no explicit `Evidence label:` line (Paper proof; floors are Finite certificate). *Repair:* add one, consistent with `docs/registry/SCHEMA.md`.

**m4 (GF-189): the script's closing output does not restate that three lines are conditional.** The three `Conditional discrepancy gap` lines are individually labelled, but nothing at the end says they rest on the stated higher-word floors and are not proved. *Repair:* add a closing print or note sentence to that effect.

**m5 (GF-189): BA-70 perturbation margin is not stated.** `(1 - 1/2048) D_59 > 9/10` holds, but `D_59 ≈ 0.9009` against 0.9 is a thin margin. State the margin (about 9·10^-4) so that "exceeds 9/10" is not read as robust to larger perturbations. *Repair:* print `D_59 - 9/10` in the script.

**m6 (GF-191): mislabelled finite check.** `check_isolation` asserts `abs(estimate - signs[0]) <= comb(size, depth + 2)` (script line 25), an inequality over all sign patterns up to size 7, but the output label reads "Signed isolation identities". *Repair:* rename to "Signed isolation inequalities".

**m7 (GF-191): scope of the cubic gap certificate.** `check_cube_gap` computes over degrees at most 10^6 (`limit = 1_000_000`, line 181). The excluded-denominator cutoff is a **Finite certificate** about the specific gap `(752805, 752905)`, not a statement about all of `C_1(3)^3`. The note says this; the registry sentence should repeat it (not edited here). *Repair:* add "Finite certificate; limit 10^6" to the registry statement scope.

## 4. Evidence-label scope (no promotions or demotions)

| Component | Label preserved |
|---|---|
| GF-188 signed-descent proof | Paper proof (Phase 36 GF-176 as input; see M1) |
| GF-188 numerical floors / enclosures | Finite certificate (exact rational, outward-rounded) |
| Billingsley 1972 Poisson–Dirichlet(1) | External input |
| GF-189 raw-count and carry results | Paper proof; arithmetic is Finite certificate |
| GF-189 E*(2) seam, higher-word-floor gaps | Conditional |
| BA-70 value `D_59` | Finite certificate (exact) |
| GF-191 point-process / word-law theorem | Paper proof |
| GF-191 Li oscillatory estimate (via GF-179) | External input |
| GF-191 cubic seam condition (7) | Open |
| GF-191 cube gap cutoff | Finite certificate |

Finite digit statistics in these notes are treated only as finite measurements. No benchmark status or registry entry was modified by this audit.

## 5. Disclaimer

This report was produced by an AI model (Claude Sonnet 5.5) for cross-provider adversarial review. It is not independent human peer review, and its verdict does not substitute for one. The replays establish that the scripts produce the printed outputs; beyond the independent re-derivations listed in section 2 they do not establish that the prose arguments are correct.
