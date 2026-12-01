# R5 cross-provider adversarial review: Phase 37 signed borrow closure formalization

**Reviewer:** Claude Sonnet 5.5 (Anthropic). **Author of the code under review:** GPT-6.2 Sol (OpenAI).
**Commit reviewed:** `cb0ae5936781f98a0232ba329f9a5b886558ada2` (branch `t3/review-phase37-formalization`).
**Targets:** `NormalityChecker/SignedBorrowClosure.lean` (436 lines, 15 public theorems), the one-line import in `NormalityChecker.lean`, the 15 entries added to `Audit.lean`, and `notes/phase37/formal-phase37.md`.

**Scope statement.** This is a cross-provider AI review. It is **not independent human peer review** and must not be cited as such. It adds AI-review evidence only, and changes no benchmark status or registry label.

## Verdict

**PASS with one Moderate finding (documentation scope and naming) and several Minor findings. No Critical findings.**

Every Lean statement is non-vacuous and means what the notes say, up to the scope gaps in M1. The module compiles with zero warnings and zero errors, and every audited declaration uses only the standard axioms. The Moderate finding is that the notes and the `naf_*` names suggest more of signed-descent Theorem 4 is kernel-verified than actually is. This is repairable in prose and requires no change to the Lean proofs.

## 1. Statement-by-statement fidelity

| Question | Answer |
|---|---|
| Does `signed_prefix_conservation` match Theorem 1 of `w1-signed-descent-sol-gemini.md`? | **Yes, and it is sharper.** I re-derived both inequalities from `d_j(Z) = p_j − m_j + C_j − 2C_{j−1}`, the telescoped sum, and the C_j bounds. The Lean statement gives exactly the terms the paper hides in `O(|C_N|+|C_0|+⌊T_N(M)⌋+⌊T_0(M)⌋)`. These are `2(⌊M₀⌋−⌊M_N⌋) + 2(C₀−C_N)` for the zero-count bound and `2(⌊P₀⌋−⌊P_N⌋) + 2(C_N−C₀)` for the one-count bound. The signs are correct. Index shifts are correct: `j ∈ range N` with `P (j+1)` reads `T_j`, `1 ≤ j ≤ N`, and `binDigit x j` reads `d_{j+1}(x)`. |
| Are the hypotheses vacuous or too strong? | **No.** The hypotheses are the two doubling recurrences and nonnegativity of every tail, including the index-0 tails. Finitely supported natural raw columns give satisfiable instances. The Lean statement drops `Z ∈ (0,1)`. It also never assumes the tails are the convergent series `Σ p̃_n 2^{j−n}`. It holds for any real sequences obeying the recurrence, so it is strictly more general than the paper. |
| Does `naf_block_floors` match Theorem 4 and prove the carry-in-`{0,−1}` step? | **It matches only the arithmetic of `κ(2), κ(3), κ(4)`; it does not prove the carry step.** The theorem divides three `decide`-computed integers by `L·2^L`. The carry-in-`{0,−1}` step is `naf_floor_eq_zero_or_neg_one` (infinite tails only; see Minor m3). No Lean theorem connects NAF carries to the `blockWeight` automaton. See M1. |
| Does `vacca_harmonic_identity` match `R_m = V(2^{m+1}−1) + (m+2)/2^{m+1}` without an off-by-one in `m`? | **Yes.** The `R_m` expression `(m+1)·harmonic(2^m) − m·harmonic(2^{m+1})` is identical to the dossier's definition. The dossier's `V(N)` sums `n = 2..N`; Lean's `vacca N` sums `k = 1..N`, and `Nat.log 2 1 = 0`, so the two agree. I checked the identity and `vacca_dyadic` in exact rational arithmetic for `m = 0..10` with an independent script. |
| Do `carry_window_identity` and `carry_overflow_window_identity` match the floor-free recurrence in `S0-Audit-Sonnet` §5.3? | **Yes.** `carry_window_identity` is exactly identity `(*)`: `c_j = Σ_{i=1}^{W} b^{−i}(R_{j+i} − d_{j+i}) + b^{−W}c_{j+W}`. The Lean hypothesis `R(i+1)+c(i+1) = d(i+1)+b·c(i)` is §5.3's `R_j + c_j = d_j + b c_{j−1}` shifted by one. The overflow identity applies the same telescope to the capped pointwise identity `split_cap`, with `slack i = d(i+1) + b·min(c i,Mc) − min(R(i+1),MR) − min(c(i+1),Mc)`. This is the `e` of §5.3(d). Caps are arbitrary naturals, as the notes claim. Lean needs only `b > 0`, which is more general than `b ≥ 2`. I checked both identities on 2000 random admissible histories with exact fractions, including random `MR, Mc`. |

Supporting checks on the other declarations:

- `floor_sub_bounds` matches the case split in the paper's §1.1 and is proved for all nonnegative reals.
- `binDigit_eq_zero_or_one` is correct for dyadic inputs.
- `signed_digit_succ`, `signed_prefix_sum`: the recurrence forces `2^j T₀ = signedPrefix j + T_j` by induction (`scaled_tail`). So `binDigit` of the real number `P₀ − M₀` is computed exactly, and the proof does not assume `T_j` is the series tail.
- `blockWeight_attained` together with the existing `blockWeight_le_pathCost` gives, for every block, `blockWeight L w =` the free-boundary minimum over binary carry paths. It is strictly the minimum over the constrained set `|d_i + s_i − 2 s_{i−1}| ≤ 1`: the lower bound holds without the constraint and the attained path satisfies it. I confirmed the match with `w_min(B)` of Theorem 4.
  - The bit order is correct: `G k = w / 2^{L−k}`, `G (i+1) % 2` is the `(i+1)`-th bit from the top, and `carryState` reads most significant bit first.
  - No single Lean theorem states `blockWeight L w = w_min`. The equality is the combination of two theorems from different files (Minor m5).
- `naf_block_weight_sums` (2, 6, 18): I recomputed `Σ_B w_min(B)` by brute force over all free-boundary paths and got 2, 6, 18. For `L = 5` the same script gives 46 (not used by Lean). `naf_block_floors` then gives `1/4, 1/4, 9/32`.
- `naf_prefix_abs_le` / `naf_tail_abs_le`: the pair bound `|e₁/2 + e₂/4| ≤ 1/2` under adjacency and the self-similar `/4` recursion are sound. The infinite bound `2/3` follows from `le_of_tendsto`.

## 2. Zero `sorry`, zero custom axioms, no unsafe shortcuts

- A source scan of `SignedBorrowClosure.lean` for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `opaque`, `partial`, `set_option`, heartbeat overrides, `decide +kernel` and `ofReduceBool` had one hit: the word "partial" in the `vacca` docstring ("Vacca partial sum", line 352). There are no code hits.
- `decide` appears in five places: the `Nat.mod_lt` side condition (line 294), a two-case `0 ≤ t ∧ t ≤ 1` goal (line 330), the `Nat.pow_le_pow_right` side condition (line 392), the `Nat.log_eq_iff` side condition (line 397), and the finite computation `blockWeightSum 2 = 2 ∧ blockWeightSum 3 = 6 ∧ blockWeightSum 4 = 18` (line 340). All are kernel-evaluated decidable propositions, not `native_decide`. The audit confirms no `ofReduceBool` or `trustCompiler`.
- The 15 public theorems in the module are exactly the 15 `Audit.lean` entries. The audit does not enumerate `vacca`, `IsCanonicalNAF`, or private lemmas. Their axioms are covered through the theorems that depend on them.

## 3. Hail verification (SSH host `hail`; no WSL)

I used a new scratch directory `~/r5-sonnet-scratch` on Hail (Lean 4.36.0). It holds the committed `NormalityChecker/`, `NormalityChecker.lean`, `Audit.lean`, `lakefile.toml`, `lake-manifest.json`, `lean-toolchain` from `git archive cb0ae59`, plus a copy of the `.lake` build cache from another scratch checkout. No main checkout was touched. The first `lake build NormalityChecker.SignedBorrowClosure` returned in 2s as a cache hit, so I deleted every `SignedBorrowClosure*` build artifact and rebuilt.

| Command | Result |
|---|---|
| `lake build NormalityChecker.SignedBorrowClosure` after deleting its artifacts | Fresh compile (`Built NormalityChecker.SignedBorrowClosure (3.1s)`), exit 0, 0 warnings, 0 errors |
| `lake build` | exit 0, `Build completed successfully (8860 jobs).`, 0 warnings |
| `lake env lean Audit.lean` | exit 0; `Auditing 3286 public theorem declarations.` |
| `lake env leanchecker NormalityChecker.SignedBorrowClosure` | exit 0, empty output |

I parsed the whole audit log and not only the 16 new lines. The axiom census over all 3286 declarations has 3023 with all three standard axioms, 78 with `propext, Quot.sound`, 73 with `propext`, 2 with `Quot.sound`, and 110 axiom-free. Every set is a subset of `{propext, Classical.choice, Quot.sound}`, with no `sorryAx`, `ofReduceBool`, or `trustCompiler`. The 16 `SignedBorrowClosure` lines (15 theorems plus the generated `vacca.eq_1`) all report `[propext, Classical.choice, Quot.sound]`, as `formal-phase37.md` states.

Limit of this reproduction: only `SignedBorrowClosure` was recompiled from source. The other 8,859 jobs came from the copied cache. Lake validates these by content hash, but it is not a full rebuild from nothing (Minor m6).

## 4. Findings

### Moderate

**M1. Theorem 4 is mostly not kernel-verified, but the notes and names suggest it is.**
The Lean module proves only these parts of Theorem 4:

1. the 2/3 tail bound and the `{0,−1}` carry set for infinite NAF-shaped digit sequences;
2. the identification of the existing `blockWeight` with the free-boundary path minimum (`blockWeight_attained` plus `blockWeight_le_pathCost`);
3. the three sums `blockWeightSum 2, 3, 4 = 2, 6, 18` and their normalized values.

It does **not** prove:

- (a) existence of the canonical NAF of `⌊2^N Z⌋` and its ℓ¹-minimality among signed-digit representations (Reitwiesner);
- (b) the bridge from a NAF to a carry path. That is: `IsCanonicalNAF e`, `s_i := −⌊tail_i⌋ ∈ {0,1}`, and `e_i = d_i + s_i − 2s_{i−1}`, hence `Σ|e| ≥ blockWeight`. The identity is derivable from `digit_eq_of_step`, but no Lean theorem states it, and `IsCanonicalNAF` is never used in any theorem about `blockWeight`;
- (c) the asymptotic implication "simple normality in base `2^ℓ` plus `C_N = o(N)` forces `ρ ≥ κ(ℓ)`";
- (d) `κ(12) = 2579/8192` and the resulting simple-nonnormality consequences for `E_+(2^k)` and `E_+^*(2^k)`.

The declarations `naf_block_weight_sums` and `naf_block_floors` have `naf_` names but their statements mention only `blockWeightSum`. The notes' header links "Signed descent, Theorems 1 and 4" and describes "canonical NAF tail and block bounds" as kernel-verified without saying that (a) to (d) remain paper-proof. This breaks the repository's rule to separate evidence labels strictly.

*Repair (documentation only; no Lean change required).* In `formal-phase37.md`:

1. Add a short subsection "Not formalized" stating that (a) to (c) remain **Paper proof** and that `κ(12)` remains a **Finite certificate** from `check_radix_floors()`, plus Theorem 1's limiting form (Minor m1).
2. Reword the header sentence from "canonical nonadjacent form (NAF) tail and block bounds" to something like "the NAF tail bound, the binary carry set it implies, and the exact block-automaton sums at lengths 2, 3, 4".
3. Say in the bullet for `naf_block_floors` that the theorem is arithmetic on the automaton sums and is not by itself the NAF-to-block-floor implication.

Optionally, in Lean: rename `naf_block_weight_sums` and `naf_block_floors` to `blockWeightSum_two_three_four` and `blockWeight_normalized_floors`, or add a docstring stating the scope. Renames require updating `Audit.lean` and the notes. A stronger repair is to add the bridge (b) as a theorem: given `IsCanonicalNAF e`, tail floors `c_i`, and a real `Z` whose binary digits are those of the NAF value, show `e (i+1) = d_{i+1} + (−c_{i+1}) − 2(−c_i)` and `blockWeight L (G L) ≤ Σ_{i<L} |e (i+1)|`. Add the equality `blockWeight L w = w_min` as one named lemma (m5).

### Minor

**m1. Theorem 1's limiting corollary is not formalized.** The `f_0^-`, `f_1^-`, `liminf`/`limsup` statement under `(|C_N|+⌊T_N(P)⌋+⌊T_N(M)⌋)/N → 0` is a paper deduction from the finite theorem. Likewise, instantiating `P_j, M_j` with `tsum` tails of a convergent series (summability, nonnegativity, recurrence) is not proved here. The notes say "the carry prefix bounds are finite", which is accurate. Add one sentence covering both items in the "Not formalized" subsection from M1.

**m2. The `vacca` docstring omits the floor.** Line 352 says "`(-1)^k * log₂(k) / k`" but `Nat.log 2` is `⌊log₂ k⌋`. The notes (line 38) state it correctly. Change the docstring to `⌊log₂ k⌋`.

**m3. No finite-tail floor statement.** `naf_floor_eq_zero_or_neg_one` is proved for infinite tails. Finite tails are covered by `naf_prefix_abs_le` (bound 2/3) and by zero-padding the sequence (zero-padding preserves `IsCanonicalNAF`), but a statement "finite NAF prefix has floor in `{0, −1}`" does not exist. The notes make no such claim. If the Theorem 4 bridge in M1 is added, add this one-line corollary.

**m4. Theorem index, registry and portal are not integrated.** `README.md`, `docs/data/declarations.json` and `docs/registry/*.toml` do not mention `SignedBorrowClosure`. Per `AGENTS.md`, `lake env lean scripts/readme_theorems.lean` (without the update flag) and `python3 scripts/portal.py check` will fail on drift until `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` and the portal build run. The notes (line 60) state that integration is pending outside the formalization commit, so this is an acknowledged process gap, not a hidden defect. I did not run those two scripts.

**m5. `blockWeight = w_min` is not one named theorem.** The identification needs `blockWeight_le_pathCost` (in `ExpansionArchitecture.lean`) and `blockWeight_attained` (new). The docstring of `blockWeight_attained` says so, which is adequate. A single `blockWeight_eq_pathMin` would make Theorem 4's definition of `w_min` directly checkable.

**m6. Reproduction limit and provenance.** The author's evidence in the notes is for `e3efa596` plus an overlay in a scratch path (`~/phase37-f1-sol.ntGq3T`) that is ephemeral and not citable. My reproduction at `cb0ae59` gives the same job count (8860) and axiom results, but only the target module was recompiled from source (§3). For release-grade evidence, run a full clean `lake build` and `leanchecker` over the whole library on Hail from a fresh clone.

**m7. Doc math block readability.** The two displayed inequalities in `formal-phase37.md` use bare `\sum` and `\mathbf{1}`. They render under GitHub's math renderer and the preceding sentence defines the range, so this is acceptable under the `AGENTS.md` style rules. I did not render the page.

## 5. Hypothesis and scope summary

| Declaration | Evidence label supported | Notes |
|---|---|---|
| `floor_sub_bounds`, `binDigit_eq_zero_or_one`, `signed_digit_succ`, `signed_prefix_sum`, `signed_prefix_conservation` | Kernel-verified (finite prefix, abstract recurrence tails) | Matches Theorem 1 items 1 and 2 plus the exact finite-prefix form. The limiting corollary is paper-only (m1). |
| `carry_window_identity`, `carry_overflow_window_identity` | Kernel-verified | Matches §5.3 `(*)` and the capped telescope. No floor or stationarity input. |
| `naf_prefix_abs_le`, `naf_tail_abs_le`, `naf_floor_eq_zero_or_neg_one` | Kernel-verified | NAF-shaped digits only. NAF existence and minimality are not in Lean. |
| `blockWeight_attained` | Kernel-verified | With `blockWeight_le_pathCost`, gives `blockWeight = w_min`. |
| `naf_block_weight_sums`, `naf_block_floors` | Kernel-verified arithmetic for `L = 2, 3, 4` | Not the full Theorem 4 (M1). |
| `vacca_dyadic`, `vacca_harmonic_identity` | Kernel-verified | Exact over ℚ; matches Proposition R1. No irrationality or rate claim. |

Nothing here supports a change to any benchmark status or conclusion. The Vacca identity is Vacca's 1909 partial sum plus an endpoint term, and the notes make no novelty claim.

## 6. Disposition

Accept the Lean module and `Audit.lean` as they stand. Apply the M1 documentation repair before treating `formal-phase37.md` as the scope statement for Theorem 4. The Minor items are optional except m4, which is required before the portal and theorem-index checks can pass. This review used a cross-provider AI model and is not independent human peer review.
