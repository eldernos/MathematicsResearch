# Reusable Lean 4 Formalization of Binary Slot Encoding, Least-Unused Repair, Stateless Local Permutations, and Description-Cost Transfers

**Phase 96 Package H · Kernel-verified.** The two Lean 4.36 modules [`NormalityChecker/Phase96SlotScheduler.lean`](../../../NormalityChecker/Phase96SlotScheduler.lean) and [`NormalityChecker/Phase96DescriptionCost.lean`](../../../NormalityChecker/Phase96DescriptionCost.lean) provide a reusable, self-contained kernel-verified formalization of:

1. **Priority 1 — Package B1 (`notes/phase96/Resources/README.md` §§2, 7):**
   - Concrete executable MSB-first binary words (`natToBits`, `bitLen`, `bitsToNat`, `bitLen N = Nat.log2 N + 1` for `N ≥ 1`) and unary-prefixed binary slot encoding `slotWord N p = 1^m 0 w p` (`encodeSlot`, `slotDeadline N p = 2 * encodeSlot N p`), preserving empty programs `[]` and leading zeros `false :: ...` with no prefix-free restriction.
   - Total concrete parser `parseSlotWord` and slot decoder `decodeSlot : ℕ → Option (ℕ × List Bool)` with exact round-trip `decodeSlot (encodeSlot N p) = some (N, p)` (`1 ≤ N`), iff characterization `decodeSlot s = some (N, p) ↔ 1 ≤ N ∧ s = encodeSlot N p`, full injectivity across all horizons and program lengths, exact numerical upper bounds `encodeSlot N p < 2 ^ (|p| + 2 m + 1)` (`m = bitLen N`) and `slotDeadline N p < 2 ^ (|p| + 2 ⌊log_2 N⌋ + 4)`, invalid-slot rejection characterization `decodeSlot_eq_none_iff`, and concrete controls (`[10, 20, 40]` leading-zero suite, 11 malformed words, and Cantor quadratic-pairing blowup `264706 ≥ 8192`).
   - Concrete even-slot raw assignment (`interleaveEvenSlots`, `evenSlotRaw`) with odd-trial dummy `0` and executable **least-unused base repair** (`repairedPrefix`, `repairedSet`, `repairedOrder : (ℕ → ℕ) → ℕ → ℕ`, bridged identically to `Phase95Order.schedOutput`), proving totality (`≥ 2`), injectivity, full 0-indexed bijection `Function.Bijective` onto `{b : ℕ // 2 ≤ b}` ($\mathbb{N} \to \mathbb{Z}_{\ge 2}$) with sharp inverse `pos ≤ 2 b - 3 ≤ 2 (b - 1)`, explicit invalid-program (`< 2`), reused-base collision, and fresh-base branch theorems, collision-safe deadline preservation (`j ≤ 2 s` and `J ≤ slotDeadline N p < 2 ^ (|p| + 2 ⌊log_2 N⌋ + 4)`), and `Resources/verify.py`'s collision trace (`100` fresh at `10`, `100` colliding at `20`, `2` colliding with odd filler `b_1 = 2` at `40`, and invalid/timeout `0` at `22`).

2. **Priority 2 — Packages A1, A2, A3 & B1 (`notes/phase96/Description/README.md` §§1–4, 7–8; `notes/phase96/Resources/README.md` §§1–3, 6):**
   - Exact finite binary program enumeration (`(programsOfLen n).card = 2^n`, `(programsOfLenLe L).card = 2^(L + 1) - 1 < 2^(L + 1)`), abstract optional single-output cap `≤ 2^(L + 1) - 1 ≤ 2^(L + 1)`, and `k`-output list-machine cap `≤ k (2^(L + 1) - 1)`.
   - Abstract finite description-machine interface (`MachineRun`, `DescriptionMachine`, `plainEval`, `timedEval`, `plainOutputs`, `timedOutputs`, cumulative horizon unions `cumulativePlainOutputs` / `cumulativeTimedOutputs` of cardinality `≤ M (2^(L + 1) - 1)`, and output-writing step floor `ChargesOutputBits`), unrestricted and clock-bounded description costs (`plainDescCost`, `timedDescCost`) in `ℕ∞`, exact finite-cutoff characterizations, four-scan dominance chains (`C_PE ≤ C_E ≤ C_S`, `C_PE ≤ C_PS ≤ C_S`), tolerance and clock monotonicities, additive compiler-simulation transfer, and a concrete horizon-increase control showing `plainPersistentExtremeCost` can strictly increase from `0` at `N = 1` to `⊤` at `N = 2` (failure of antitonicity in `N`).
   - `LiteralBranch` (inhabited by executable `referenceLiteralMachine` with `c_lit = 1` and `stepBound N b = bitLen b + 2`), proving the **successful-code vs. literal-winner sandwich** `C_x(N, ε) ≤ C_x^t(N, ε) ≤ bitLen b + c_lit` whenever `b ≥ 2` fails and `stepBound N b ≤ t(N)`, exact leading-bit rank-to-base carry `bitLen (J + 1) = bitLen J + 1 ↔ ∃ k ≥ 1, J + 1 = 2^k`, and **order-to-description transfer** (`CompiledOrderDecoder`, `tailBitsAfterLeadingOne`) via a length/run decoder interface (implemented on paper by a fixed header + `tailBitsAfterLeadingOne`) encoding trial `j ≥ 1` in `⌊log_2 j⌋ + c_ord` bits whenever the decoder step bound fits through trial `J`.
   - **Repaired-order-from-descriptions & master rate transfers** (`timedMachineOrder`, `plainMachineOrder`, `scaledDescCost`, `binaryRateA`): connecting `Phase96SlotScheduler` directly to `Phase95OrderIndex` to prove pointwise B1 `liminf` transfer (`pointwise_timedDescCost_liminf_ge_of_timedMachineOrder`), pointwise literal `limsup` and superlinear-clock adequacy (`pointwise_descCost_limsup_le_of_naturalStarTrialIndex`, `adequate_clock_of_superlinear`), the **unconditional measure-theoretic lower description-cost law** (`ae_subexponential_plain_and_timed_descCost_lower_law`), and the **simultaneous all-adequate-clocks two-sided convergence law** (`ae_subexponential_plain_and_timed_descCost_twoSided_law` under `Phase95Order.UpperTaperTestHypothesis`).
   - **Uniform lower-tail union estimate (A2 core):** `measure_biUnion_candidate_failures_le` and `prob_biUnion_candidate_failures_le` prove `μ(⋃_{b ∈ S} G_b) ≤ 2 C · 2^(-u) + E_small` for any finite candidate set `S` whenever the cutoff is nonnegative (`θ = log_2 h_N - u ≥ 0`) and `card S ≤ 2^(⌊θ⌋₊ + 1)`, while `measure_descCost_lower_tail_le` transfers directly to `Pr(C_x < log_2 h_N - u) ≤ Pr(C_x ≤ log_2 h_N - u) ≤ 2 C · 2^(-u) + E_small` across **all** real shifts `u : ℝ` (since both cost events are empty when `θ < 0`, and `θ = 0` allows only the empty program for the weak event).

3. **Priority 3 — Package C1 §4 (`notes/phase96/BinarySearch/README.md` §4):**
   - Stateless local collision-free rank-and-selection / sparse-swap permutation (`freeRank`, `freeSelect`, `ActivePairTable`, `localPerm`, `localInv`, `IsSparseRequestStream`, `localActiveTable`, `streamLocalPerm`, `streamLocalInv`), proving Galois mutual-inverse identities `Q_A(R_A(v)) = v` (`v ∉ A`) and `R_A(Q_A(k)) = k`, free-count floors `R_S(2 k) ≥ k` and `R_T(2 k - 1) ≥ k`, two-sided inversion, full bijection onto `ℤ_{≥ 2}`, exact inverse bound `≤ 2 (b - 1)`, off-active cap `b_j ≤ 2 j`, local slot-cutoff stability (`4 j` forward, `2 (b - 1)` inverse — computing no earlier permutation outputs; request indices up to `⌊V / 4⌋` are read to retain only slots `≤ V`, while efficient generation and binary search remain on paper), request-deadline preservation across active, small/boundary (`2 t_u ≤ s_u`), and duplicate requests, and `BinarySearch/verify.py` controls (half-slot boundary `s = 4, t ∈ {2, 3}` and 257-bit output `2^256 + 1` at trial `1024`).

- **Replay and kernel audit receipt:** [`Replay.md`](Replay.md) (**630** total declarations audited across both modules, including **287** user-visible public declarations across **198** source-level public declarations: **115** in `Phase96SlotScheduler` and **83** in `Phase96DescriptionCost`).
- **Base commit:** `e012886d5c19185fff1f12a80607eb79680182f0` (tree `7cfae6f83e39ed5b6ba386998220cc5975dd0b68`)
- **Axioms / warnings / `sorry` / `native_decide`:** Only standard Lean 4 axioms `[propext, Classical.choice, Quot.sound]`; `0` compiler warnings under `lake build --wfail` and `-DwarningAsError=true`, `0` `sorry`, `0` `axiom`, `0` `native_decide`, and `0` `Lean.ofReduceBool`, verified on **Hail** via individual `lake env leanchecker -v` runs and `Lean.collectAxioms`.

---

## 1. Evidence Scope and Boundaries

| Artifact / Result Layer | Evidence Label | Scope and Explicit Non-Claims |
| --- | --- | --- |
| [`Phase96SlotScheduler.lean`](../../../NormalityChecker/Phase96SlotScheduler.lean), [`Phase96DescriptionCost.lean`](../../../NormalityChecker/Phase96DescriptionCost.lean), [`Replay.md`](Replay.md) | **Kernel-verified** | Machine-checked in Lean 4.36 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) on Hail from `[propext, Classical.choice, Quot.sound]` only. Upgrade B1's binary slot codec, total parser, least-unused repair bijection, and collision-safe log-rank deadline, C1 §4's stateless local rank-and-selection permutation, and A1–A3's finite output-set bounds, literal-winner sandwich, order/description rate transfers, and A2 lower-tail union estimate to kernel-verified theorems. |
| [Package A (`Description/README.md`)](../Description/README.md) | **Lean-supported paper proof** (**Kernel-verified** on finite word/output counts, literal sandwich, unconditional lower metric law, conditional two-sided metric law, and A2 lower-tail union transfer) | `Phase96DescriptionCost` kernel-verifies `(programsOfLenLe L).card = 2^(L + 1) - 1`, output caps, literal-winner sandwich, unconditional `liminf C_x(N, ε)/N ≥ a(ε)`, two-sided `C_x(N, ε)/N → a(ε)` and `C_x^t(N, ε)/N → a(ε)` given `UpperTaperTestHypothesis`, and the A2 finite-set/lower-tail union bound. Universal Turing machine optimality, computable irrational open-box search (`C_x = O_x(1)`), Lebesgue Stirling/Gaussian per-base failure bounds `Pr(G_b) ≤ B / h_N`, prefix-free tree allocation (`K_x`), and certificate checker transcripts remain paper proofs in `Description/README.md`. |
| [Package B (`Resources/README.md`)](../Resources/README.md) | **Lean-supported paper proof** (**Kernel-verified** on the complete §2/§7 slot encoding, least-unused repair bijection, deadline `J < 2^(len(p) + 2 ⌊log_2 N⌋ + 4)`, and pointwise §3 Eq. (2) `liminf` deduction) | `Phase96SlotScheduler` and `Phase96DescriptionCost` kernel-verify every obligation of `Resources/README.md` §7 plus the asymptotic deduction of `liminf C_x^t(N, ε)/N ≥ I(ε)/ln 2` from the rank law on `timedMachineOrder U t`. Multitape Turing machine bounded-step primitive recursion, GF-686 effective diagonal point selection, and B2's `1/16` intermediate-limit and noncomputable forced-window constructions (§§4–5) remain paper proofs in `Resources/README.md`. |
| [Package C1 (`BinarySearch/README.md`)](../BinarySearch/README.md) | **Lean-supported paper proof** (**Kernel-verified** on §2 trial-tail order-to-description transfer and the complete §4 stateless local sparse-swap permutation) | `Phase96SlotScheduler` §3 and `Phase96DescriptionCost` §2 kernel-verify `freeRank`/`freeSelect`, `ActivePairTable`, `localPerm`/`localInv`, stateless cutoff-bounded `streamLocalPerm`/`streamLocalInv`, inverse `≤ 2(b - 1)`, off-active cap `≤ 2 j`, and request-deadline compliance. Multitape bit-complexity polynomial runtime accounting in `log(2 j)`, §3 parity ladders, §5 separation precision budgets, and conditional `P = NP` reductions remain paper proofs in `BinarySearch/README.md`. |
| [`Description/verify.py`](../Description/verify.py), [`Resources/verify.py`](../Resources/verify.py), [`BinarySearch/verify.py`](../BinarySearch/verify.py) | **Finite certificate** | Finite bounded checks only; finite certificates never establish asymptotic limits, complexity class separations, or benchmark status changes (`BC-01`–`BC-50` unchanged). |

Cross-model review and automated checking are not independent human peer review.

---

## 2. Acyclic Build-Unit Placement and Package Isolation

To preserve strict Wave 2 worktree isolation for Package I integration, **zero existing repository files** (`lakefile.toml`, `Audit.lean`, `docs/data/lean-units.toml`, `NormalityChecker.lean`, `NormalityLogSeries.lean`, `NormalityChecker/Phase93*`, `NormalityChecker/Phase94*`, `NormalityChecker/Phase95*`) were touched in Package H. Only the five owned Package H files (`NormalityChecker/Phase96SlotScheduler.lean`, `NormalityChecker/Phase96DescriptionCost.lean`, `notes/phase96/Formal/.gitattributes`, `notes/phase96/Formal/README.md`, `notes/phase96/Formal/Replay.md`) were created.

Both modules follow Lean 4.36's `module` / `public import` / `@[expose] public section` / `set_option autoImplicit false` convention in namespace `NormalityChecker.Phase96Cost`:

1. `NormalityChecker.Phase96SlotScheduler` imports only `NormalityChecker.Phase95Scheduler` (unit `NormalityLogSeries`).
2. `NormalityChecker.Phase96DescriptionCost` imports only `NormalityChecker.Phase96SlotScheduler`, `Mathlib.Analysis.SpecialFunctions.Log.Base`, and `Mathlib.Analysis.SpecialFunctions.Pow.Real`.

Because `NormalityLogSeries` already contains `Phase93RangeCore`, `Phase94FourierRange`, `Phase95OrderIndex`, and `Phase95Scheduler`, both `Phase96SlotScheduler` and `Phase96DescriptionCost` drop directly into `NormalityLogSeries` during Package I `python3 scripts/lean_units.py sync` with zero new cross-unit edges and zero dependency cycles.

---

## 3. Exact List of Named Premises Left on Paper (Zero Hidden Circularity)

Every theorem in `Phase96SlotScheduler` and `Phase96DescriptionCost` states its exact mathematical hypotheses without assuming any unproved machine or analytic conclusion:

1. **Universal Turing Machine Semantics, Primitive-Recursive Bounded Simulation & Halting Undecidability (`Resources/README.md` §§1–3, 6; `Description/README.md` §§1–2):**
   - `DescriptionMachine` represents any partial evaluator `run : ℕ → Program → Option MachineRun` returning an integer candidate `base` and elapsed `steps` on halting runs. We do **not** claim a formalized universal multitape Turing machine, halting-problem undecidability proof, syntactic primitive-recursive tree interpreter, or Hennie–Stearns `O(T log T)` simulation theorem in Lean.
   - Instead, `LiteralBranch U` (proved inhabited via the concrete executable `referenceLiteralMachine` with `c_lit = 1` and `stepBound N b = bitLen b + 2`), `ChargesOutputBits U`, `CompiledOrderDecoder U L`, and the explicit compiler hypothesis of `machine_simulation_cost_transfer` isolate the exact properties used by the finite and asymptotic transfers.
   - `repairedOrder` (`Phase96SlotScheduler`) and `localPerm`/`streamLocalPerm` are defined by concrete executable structural/bounded recursion in Lean (`0` `Classical.choice` in `slot_encoding_and_cantor_blowup_controls`); proving that bounded Turing simulation + `repairedOrder` belongs to the syntactic class of primitive-recursive arithmetic functions over `ℕ` remains on paper in `Resources/README.md` §2.

2. **GF-686 Effective Diagonal Point Selection, Open-Box Weyl Search & B2 Intermediate/Noncomputable Points (`Resources/README.md` §§3–5; `Description/README.md` §3):**
   - `pointwise_timedDescCost_liminf_ge_of_timedMachineOrder` proves deterministically that for *any* real `x` on which `timedMachineOrder U t` satisfies `liminf N⁻¹ log J_PE ≥ I(ε)`, all four timed description costs satisfy `liminf C_x^t(N, ε) / N ≥ I(ε) / ln 2 = a(ε)`. Constructing one computable transcendental real `x` simultaneously meeting all rows of a jointly total computable clock array + primitive-recursive orders (via GF-686), proving `C_x(N, ε) = O_x(1)` via polynomial Weyl equidistribution in `(0, 1/N)^(N - 1)`, and constructing B2's `1/16` intermediate-rate witness (`Resources/README.md` §4) and continuum many noncomputable forced-window normal reals (`Resources/README.md` §5) remain paper proofs.

3. **Single-Base Tapered Upper Test `Phase95Order.UpperTaperTestHypothesis` (`Description/README.md` §2):**
   - `ae_subexponential_plain_and_timed_descCost_lower_law` requires **no** analytic hypothesis beyond subexponential Fourier decay (`∀ A > 0, T(H) ≤ exp(-A √(log H))` eventually): by passing `plainMachineOrder U` into `Phase95Order.ae_subexponential_orderFree_lower_trialIndex_law`, it yields one full-measure Borel set `Ω` on which `a(ε) ≤ liminf C_x(N, ε)/N ≤ liminf C_x^t(N, ε)/N` holds unconditionally across all `ε ∈ (0, 1)`, all four scans, and **every** clock `t : ℕ → ℕ`.
   - `ae_subexponential_plain_and_timed_descCost_twoSided_law` uses `Phase95Order.UpperTaperTestHypothesis` (`notes/phase95/Formal/README.md` §3 `(H-U1)–(H-U3)`) solely to obtain the natural-order upper trial-index bound `limsup N⁻¹ log J_S(naturalBaseList) ≤ I(ε)` feeding `LiteralBranch U`. Fixed-interval `(u, u + p)` KL substitutions (`Description/README.md` §2), prefix-free coding `K_x = m + K(m | N) + O_Pr(1)` (`Description/README.md` §5), and certificate-checker complexity (`Description/README.md` §6) remain paper proofs.

4. **Lebesgue Per-Base Failure Density `Pr(G_b) ≤ B / h_N`, Small-Base Exception `O(e^(-η N))`, and Upper-Tail Tightness (`Description/README.md` §4):**
   - `measure_biUnion_candidate_failures_le`, `prob_biUnion_candidate_failures_le`, and `measure_descCost_lower_tail_le` prove the exact A2 union bound `≤ 2 C · 2^(-u) + E_small` from the stated small-base exception measure `E_small` and uniform large-base per-base failure bound `C / h_N`. Proving `E_small = O(e^(-η N))` and `sup_{b ≥ e^(γ N)} Pr(G_b) ≤ B / h_N` (`h_N = e^(N L) N^(-α)`) under Lebesgue measure via digit-cell Chernoff and Stirling/Gaussian estimates, along with GF-690 §6's upper-tail rank tightness `(4)`, remain paper proofs in `Description/README.md` §4.

5. **Multitape Bit-Complexity Polynomial Runtime Accounting & Conditional `P = NP` Reductions (`BinarySearch/README.md` §§1, 3–7):**
   - `streamLocalPerm_master` proves concretely that `streamLocalPerm reqs hreqs j` computes no earlier permutation outputs and retains only requests up to slot cutoff `4 j` (reading request indices `1 ≤ u ≤ j`, i.e., `1 .. ⌊V / 4⌋`, so e.g. slots `1024 u` at `j = 1` read request `1` and yield an empty active table) and `streamLocalInv reqs hreqs b` retains only requests up to slot cutoff `2 (b - 1)` (`1 ≤ u ≤ (b - 1)/2`), forming an exact bijection onto `ℤ_{≥ 2}` meeting all request deadlines `≤ s_u`. Charging multitape Turing bit operations in `(log(2 j))^{O(1)}` (efficient request generation and binary search on rank/selection) on horizon generators through `ℓ(V)^2`, §3's two-color parity-ladder bijection, §5's `8 B^2 + B + 6` separation precision budget, and §5's conditional `P = NP` search equivalences remain paper proofs in `BinarySearch/README.md`.

---

## 4. Paper-to-Lean Correspondence Highlights

| Source Specification | Paper / Dispatch Obligation | Kernel-Verified Lean Declaration(s) |
| --- | --- | --- |
| `Resources/README.md` §§2, 7 (`bits`, `val`) | Canonical MSB-first binary words: `0 < N → bitLen N = ⌊log_2 N⌋ + 1`, `val (bits N) = N`, canonical `true :: tl` round-trip | `natToBits`, `bitLen`, `bitsToNat`, `bitLen_spec_and_log2`, `natToBits_length_of_pos`, `bitsToNat_natToBits`, `natToBits_bitsToNat_true_cons` |
| `Resources/README.md` §§2, 7 (`code`, `parse`, `deadline`) | Slot encoding `1^m 0 w p` preserving `[]` and leading zeros; `parse z = some (N, p) ↔ 1 ≤ N ∧ z = code N p`; injectivity; `encodeSlot < 2^(len(p) + 2 m + 1)`; `deadline < 2^(len(p) + 2 ⌊log_2 N⌋ + 4)` | `slotWord`, `encodeSlot`, `slotDeadline`, `parseSlotWord`, `decodeSlot`, `encodeSlot_bounds_and_bits`, `parseSlotWord_eq_some_iff`, `decodeSlot_encodeSlot`, `decodeSlot_eq_some_iff`, `decodeSlot_eq_none_iff`, `encodeSlot_injective`, `slotDeadline_spec`, `slotDeadline_injective` |
| `Resources/verify.py` (`check_slots`) | `[deadline(1, "")] = 10, "0" ↦ 20, "00" ↦ 40`; 11 malformed words rejected; Cantor pairing `k = 2^9` blowup `264706 ≥ 8192` | `slot_encoding_and_cantor_blowup_controls` |
| `Resources/README.md` §§2, 7 (`gap`, `pref`, `emit`, `raw`) | Least-unused base repair: totality `≥ 2`, `Nodup`, injectivity, invalid (`< 2`) / collision / fresh branches, `b ∈ pref (2 b - 3)`, full bijection $\mathbb{N} \to \mathbb{Z}_{\ge 2}$, deadline `J < 2^(len(p) + 2 ⌊log_2 N⌋ + 4)` | `leastUnusedInList_spec`, `repairedPrefix`, `repairedOrder`, `repairedOrderBij`, `repairedOrder_of_lt_two`, `repairedOrder_of_reused`, `repairedOrder_of_fresh`, `repairedOrder_deadline_of_two_le`, `repairedOrder_bijective_and_inverse_of_odd_lt_two`, `evenSlotRaw`, `slotRepairedOrder_master`, `slotRepairedOrder_first_failure_lt`, `trialIndex_slotRepairedOrder_lt_pow`, `b1_collision_and_filler_trace_control` |
| `BinarySearch/README.md` §4 ("Finite interface for H") | `R_A(v)`, `Q_A(k)`, `Q_A(R_A(v)) = v` (`v ∉ A`), `R_A(Q_A(k)) = k`, `R_S(2 k) ≥ k`, `R_T(2 k - 1) ≥ k`, complementary mutual inverses, `localPerm` / `localInv` bijection, `localInv b ≤ 2(b - 1)`, `b_j ≤ 2 j` off active slots, cutoff-bounded `4 j` / `2(b - 1)` stream tables & request deadlines | `freeRank`, `freeSelect`, `freeSelect_spec`, `freeSelect_le_and_eq_bounded`, `freeSelect_freeRank`, `complement_rank_select_inverses`, `ActivePairTable`, `ActivePairTable.freeRank_activeSlots_two_mul`, `ActivePairTable.freeRank_activeTargets_two_mul_sub_one`, `localPerm_master`, `IsSparseRequestStream`, `localActiveTable`, `mem_localActiveTable_iff`, `streamLocalPerm_master`, `c1_half_slot_and_large_output_controls` |
| `Description/README.md` §§2, 7, 8 item 1 | `#{p : len(p) ≤ L} = 2^(L + 1) - 1`; `card(S_L(N)) ≤ 2^(L + 1) - 1 ≤ 2^(L + 1)`; cumulative persistent union `≤ M (2^(L + 1) - 1)`; `k`-list cap `≤ k (2^(L + 1) - 1)` | `programsOfLen`, `programsOfLenLe`, `card_programsOfLen`, `card_programsOfLenLe`, `card_optionOutputs_le`, `card_listOutputs_le`, `plainOutputs`, `timedOutputs`, `cumulativePlainOutputs`, `cumulativeTimedOutputs`, `outputs_properties_and_card_bounds` |
| `Description/README.md` §§1–2, 8 item 2 & `BinarySearch/README.md` §2 | Finite-cutoff hit/void characterizations; four-scan chain; clock/tolerance monotonicity; compiler simulation `C_U^{h ∘ t} ≤ C_V^t + d`; literal-winner sandwich `C_x ≤ C_x^t ≤ bitLen b + c_lit` (assuming `stepBound N b ≤ t N`); rank-to-base carry; trial-tail order-to-description `C_x^t ≤ ⌊log_2 J⌋ + c_ord` (assuming decoder step bound fits through trial `J`; fixed-header layout is a paper implementation of `CompiledOrderDecoder`) | `plainDescCost_le_natCast_iff`, `natCast_lt_plainDescCost_iff`, `timedDescCost_le_natCast_iff`, `natCast_lt_timedDescCost_iff`, `four_descCosts_chain_and_mono_eps`, `machine_simulation_cost_transfer`, `LiteralBranch`, `referenceLiteralMachine`, `literal_winner_cost_sandwich`, `bitLen_succ_carry_iff`, `tailBitsAfterLeadingOne_spec`, `CompiledOrderDecoder`, `order_to_descCost_transfer` |
| `Description/README.md` §2 & `Resources/README.md` §3 | Pointwise B1 Eq. (2) `liminf C_x^t / N ≥ I(ε)/ln 2`; superlinear clock adequacy; unconditional `μ`-a.e. lower law `a(ε) ≤ liminf C_x / N ≤ liminf C_x^t / N`; simultaneous all-adequate-clocks two-sided law `C_x / N → a(ε)` & `C_x^t / N → a(ε)` | `timedMachineOrder`, `plainMachineOrder`, `trialIndex_machineOrder_lt_of_descCost_le`, `liminf_scaledDescCost_ge_of_log_rank_bound`, `pointwise_timedDescCost_liminf_ge_of_timedMachineOrder`, `pointwise_descCost_limsup_le_of_naturalStarTrialIndex`, `adequate_clock_of_superlinear`, `ae_subexponential_plain_and_timed_descCost_lower_law`, `ae_subexponential_plain_and_timed_descCost_twoSided_law` |
| `Description/README.md` §4 Eq. (2)–(3) & §8 item 3 | Uniform lower-tail union estimate: for `θ = log_2 h_N - u ≥ 0`, `card(S) ≤ 2^(⌊θ⌋₊ + 1)` + small-base mass `≤ E_small` + large-base per-base mass `≤ C / h_N` `⇒ Pr(⋃_{b ∈ S} G_b) ≤ 2 C · 2^(-u) + E_small`; and for **all** `u ∈ ℝ`, `Pr(C_x < log_2 h_N - u) ≤ Pr(C_x ≤ log_2 h_N - u) ≤ 2 C · 2^(-u) + E_small` | `measure_biUnion_split_small_large_le`, `two_pow_floor_logb_add_one_le`, `measure_biUnion_candidate_failures_le`, `prob_biUnion_candidate_failures_le`, `descCostLtReal`, `descCostLeReal`, `measure_descCost_lower_tail_le` |

---

## 5. Complete Source-Level Public Declaration Inventory (198 Public Declarations)

### 5.1 [`NormalityChecker/Phase96SlotScheduler.lean`](../../../NormalityChecker/Phase96SlotScheduler.lean) (115 Source-Level Public Declarations; 143 User-Visible Public / 367 Total)

#### §1. Canonical Binary Words, Bit Length, and B1 Binary Slot Encoding `1^m 0 w p` (40 declarations)

| Lean Declaration | Kind | Role |
| --- | --- | --- |
| `Program` | `abbrev` | Binary program / word type `List Bool`. |
| `natToBitsAux` | `def` | Structural-recursion helper for MSB-first binary expansion. |
| `natToBits` | `def` | Canonical MSB-first binary expansion (`0 ↦ []`, `N ≥ 1 ↦ true :: ...`). |
| `bitLen` | `def` | Binary bit-length `(natToBits n).length`. |
| `bitsToNat` | `def` | MSB-first binary evaluation `List Bool → ℕ`. |
| `natToBits_zero` | `theorem` | `natToBits 0 = []`. |
| `bitLen_zero` | `theorem` | `bitLen 0 = 0`. |
| `bitsToNat_nil` | `theorem` | `bitsToNat [] = 0`. |
| `natToBits_pos` | `theorem` | Step equation `0 < n → natToBits n = natToBits (n / 2) ++ [decide (n % 2 = 1)]`. |
| `bitsToNat_append` | `theorem` | `bitsToNat (u ++ v) = bitsToNat u * 2 ^ v.length + bitsToNat v`. |
| `bitsToNat_cons` | `theorem` | `bitsToNat (b :: tl) = (if b then 1 else 0) * 2 ^ tl.length + bitsToNat tl`. |
| `bitsToNat_snoc` | `theorem` | `bitsToNat (u ++ [b]) = 2 * bitsToNat u + (if b then 1 else 0)`. |
| `bitsToNat_lt_two_pow` | `theorem` | `bitsToNat w < 2 ^ w.length`. |
| `two_pow_le_bitsToNat_true_cons` | `theorem` | `2 ^ tl.length ≤ bitsToNat (true :: tl) < 2 ^ (tl.length + 1)`. |
| `natToBits_eq_true_cons` | `theorem` | `0 < N → ∃ tl, natToBits N = true :: tl`. |
| `bitsToNat_natToBits` | `theorem` | `bitsToNat (natToBits N) = N` for all `N : ℕ`. |
| `natToBits_bitsToNat_true_cons` | `theorem` | Canonical word round-trip `natToBits (bitsToNat (true :: tl)) = true :: tl`. |
| `bitLen_spec_and_log2` | `theorem` | `0 < N → 1 ≤ bitLen N ∧ 2 ^ (bitLen N - 1) ≤ N < 2 ^ bitLen N ∧ bitLen N = Nat.log2 N + 1`. |
| `natToBits_length_of_pos` | `theorem` | `0 < N → (natToBits N).length = Nat.log2 N + 1`. |
| `slotWord` | `def` | Unary-prefixed slot word `1^m 0 w p` (`w = natToBits N`, `m = len(w)`). |
| `encodeSlot` | `def` | Positive integer slot code for `(N, p)` (`0` at `N = 0`). |
| `slotDeadline` | `def` | Even 1-based trial deadline `2 * encodeSlot N p`. |
| `stripUnaryOnes` | `def` | Leading-`true` unary prefix stripper up to first `false`. |
| `parseSlotWord` | `def` | Total word parser `List Bool → Option (ℕ × Program)`. |
| `decodeSlot` | `def` | Total integer slot decoder `ℕ → Option (ℕ × Program)`. |
| `encodeSlot_zero` | `theorem` | `encodeSlot 0 p = 0`. |
| `encodeSlot_of_pos` | `theorem` | `1 ≤ N → encodeSlot N p = bitsToNat (slotWord N p)`. |
| `slotWord_eq_true_cons` | `theorem` | Leading `true` and exact length `len(p) + 2 m + 1 = len(p) + 2 ⌊log_2 N⌋ + 3` of `slotWord N p`. |
| `encodeSlot_bounds_and_bits` | `theorem` | Positivity, `natToBits` preservation, bit-length, and `2^(len(p) + 2 m) ≤ encodeSlot N p < 2^(len(p) + 2 m + 1)`. |
| `parseSlotWord_slotWord` | `theorem` | Word round-trip `1 ≤ N → parseSlotWord (slotWord N p) = some (N, p)`. |
| `parseSlotWord_eq_some_iff` | `theorem` | Exact characterization `parseSlotWord z = some (N, p) ↔ 1 ≤ N ∧ z = slotWord N p`. |
| `decodeSlot_encodeSlot` | `theorem` | **Exact slot round-trip:** `1 ≤ N → decodeSlot (encodeSlot N p) = some (N, p)`. |
| `decodeSlot_eq_some_iff` | `theorem` | `decodeSlot s = some (N, p) ↔ 1 ≤ N ∧ s = encodeSlot N p`. |
| `decodeSlot_eq_none_iff` | `theorem` | Invalid-slot rejection characterization `decodeSlot s = none ↔ ∀ N p, 1 ≤ N → s ≠ encodeSlot N p`. |
| `decodeSlot_zero` | `theorem` | `decodeSlot 0 = none`. |
| `decodeSlot_encodeSlot_zero` | `theorem` | `decodeSlot (encodeSlot 0 p) = none`. |
| `encodeSlot_injective` | `theorem` | Full injectivity of `encodeSlot` on `1 ≤ N`. |
| `slotDeadline_spec` | `theorem` | Parity, bit-length `len(p) + 2 ⌊log_2 N⌋ + 4`, and bound `slotDeadline N p < 2^(len(p) + 2 ⌊log_2 N⌋ + 4)`. |
| `slotDeadline_injective` | `theorem` | Full injectivity of `slotDeadline` on `1 ≤ N`. |
| `slot_encoding_and_cantor_blowup_controls` | `theorem` | Concrete `[10, 20, 40]` leading-zero suite, 11 malformed words, and Cantor `264706 ≥ 8192` blowup control. |

#### §2. Least-Unused Base Repair (`repairedOrder`), Full Bijection & Collision-Safe Deadlines (37 declarations)

| Lean Declaration | Kind | Role |
| --- | --- | --- |
| `rawToOption` | `def` | Maps raw `ℕ → ℕ` to optional requests (`none` when `< 2`). |
| `leastUnusedInList` | `def` | Least base `b ≥ 2` absent from a prefix `List ℕ`. |
| `repairStep` | `def` | Single fresh-or-least-unused step on `Finset ℕ`. |
| `repairedPrefix` | `def` | Executable repaired prefix `[b_1, ..., b_j]`. |
| `repairedSet` | `def` | Emitted prefix `Finset ℕ` through trial `j`. |
| `repairedOrder` | `def` | Executable 1-based repaired base sequence `(ℕ → ℕ) → ℕ → ℕ`. |
| `repairedOrderZero` | `def` | 0-indexed sequence `n ↦ repairedOrder raw (n + 1)` (`≥ 2` everywhere). |
| `repairedOrderBij` | `def` | 0-indexed subtype map `ℕ → {b : ℕ // 2 ≤ b}` ($\mathbb{N} \to \mathbb{Z}_{\ge 2}$). |
| `leastUnusedInList_spec` | `theorem` | `2 ≤ gap S ≤ S.length + 2`, `gap S ∉ S`, and minimality over `b ≥ 2`. |
| `repairedPrefix_eq_schedPrefix` | `theorem` | Exact bridge to `Phase95Order.schedPrefix`. |
| `repairedSet_eq_schedSet` | `theorem` | Exact bridge to `Phase95Order.schedSet`. |
| `repairedOrder_eq_schedOutput` | `theorem` | Exact bridge to `Phase95Order.schedOutput`. |
| `repairedPrefix_length_and_nodup` | `theorem` | `(repairedPrefix raw j).length = j ∧ (repairedPrefix raw j).Nodup`. |
| `mem_repairedPrefix_iff` | `theorem` | `b ∈ repairedPrefix raw j ↔ ∃ 1 ≤ i ≤ j, repairedOrder raw i = b`. |
| `two_le_repairedOrder` | `theorem` | Totality `1 ≤ j → 2 ≤ repairedOrder raw j`. |
| `repairedOrder_injective_on_pos` | `theorem` | 1-based injectivity `1 ≤ i → 1 ≤ j → repairedOrder raw i = repairedOrder raw j → i = j`. |
| `repairedOrderZero_two_le_and_injective` | `theorem` | `Function.Injective (repairedOrderZero raw)` and `Function.Injective (repairedOrderBij raw)`. |
| `repairedOrder_of_lt_two` | `theorem` | **Invalid-program path:** `raw (j + 1) < 2 → repairedOrder raw (j + 1) = leastUnusedInList (repairedPrefix raw j)`. |
| `repairedOrder_of_reused` | `theorem` | **Reused-base collision path:** emits least unused base `≠ raw (j + 1)` while `raw (j + 1)` sits at unique `pos ≤ j`. |
| `repairedOrder_of_fresh` | `theorem` | **Fresh-base path:** emits `raw (j + 1)` when `≥ 2` and absent from prefix. |
| `repairedOrder_deadline_of_two_le` | `theorem` | Collision-safe deadline `1 ≤ j → 2 ≤ raw j → ∃! pos ≤ j, repairedOrder raw pos = raw j`. |
| `repairedOrder_bijective_and_inverse_of_odd_lt_two` | `theorem` | Sharp `pos ≤ 2 b - 3` coverage, `Function.Surjective`, and `Function.Bijective (repairedOrderBij raw)`. |
| `interleaveEvenSlots` | `def` | Places raw slot `s ≥ 1` at `2 s` and dummy `0` at `0` and all odd trials. |
| `interleaveEvenSlots_zero` | `theorem` | `interleaveEvenSlots rawSlot 0 = 0`. |
| `interleaveEvenSlots_odd` | `theorem` | `interleaveEvenSlots rawSlot (2 * h + 1) = 0`. |
| `interleaveEvenSlots_two_mul` | `theorem` | `1 ≤ s → interleaveEvenSlots rawSlot (2 * s) = rawSlot s`. |
| `repairedOrder_interleaveEvenSlots_deadline` | `theorem` | Every base `rawSlot s ≥ 2` (`s ≥ 1`) appears at unique `j ≤ 2 * s`. |
| `evenSlotRaw` | `def` | B1 decoded even-slot raw stream `(ℕ → Program → ℕ) → ℕ → ℕ`. |
| `slotRepairedOrder` | `def` | B1 repaired permutation `repairedOrder (evenSlotRaw out)`. |
| `evenSlotRaw_zero` | `theorem` | `evenSlotRaw out 0 = 0`. |
| `evenSlotRaw_odd` | `theorem` | `evenSlotRaw out (2 * h + 1) = 0`. |
| `evenSlotRaw_of_decodeSlot_none` | `theorem` | `decodeSlot s = none → evenSlotRaw out (2 * s) = 0`. |
| `evenSlotRaw_at_deadline` | `theorem` | `1 ≤ N → evenSlotRaw out (slotDeadline N p) = out N p`. |
| `slotRepairedOrder_master` | `theorem` | **B1 Slot-Scheduler Master Theorem:** full bijection, `pos ≤ 2 b - 3`, invalid path, and deadline `< 2^(len(p) + 2 ⌊log_2 N⌋ + 4)`. |
| `slotRepairedOrder_first_failure_lt` | `theorem` | Finite `Fails : ℕ → Prop` first-failure rank transfer (`Resources/README.md` §7). |
| `trialIndex_slotRepairedOrder_lt_pow` | `theorem` | Direct `Phase95Order.trialIndex` & `persistentTrialIndex` transfer `< 2^(len(p) + 2 ⌊log_2 N⌋ + 4)`. |
| `b1_collision_and_filler_trace_control` | `theorem` | Concrete B1 fresh, request-collision, odd-filler-collision, and timeout trace (`Resources/verify.py`). |

#### §3. Priority 3 — C1 §4 Stateless Local Rank-and-Selection / Sparse-Swap Permutation (38 declarations)

| Lean Declaration | Kind | Role |
| --- | --- | --- |
| `freeRank` | `def` | Free-position count `R_A(v) = #([1, v] \ A)`. |
| `freeRank_zero` | `theorem` | `freeRank A 0 = 0`. |
| `freeRank_eq_sub_inter` | `theorem` | `freeRank A v = v - #([1, v] ∩ A)`. |
| `freeRank_succ` | `theorem` | Step recurrence `freeRank A (v + 1) = freeRank A v + (if v + 1 ∈ A then 0 else 1)`. |
| `freeRank_mono` | `theorem` | Monotonicity `u ≤ v → freeRank A u ≤ freeRank A v`. |
| `freeRank_add_card_ge` | `theorem` | `k ≤ freeRank A (k + A.card)`. |
| `freeSelect_cand_nonempty` | `theorem` | Nonemptiness of selection candidates in `[1, k + A.card]`. |
| `freeSelect` | `def` | Free-position selector `Q_A(k)` = least `v ≥ 1` with `R_A(v) ≥ k`. |
| `freeSelect_zero` | `theorem` | `freeSelect A 0 = 0`. |
| `freeSelect_spec` | `theorem` | `1 ≤ Q_A(k)`, `Q_A(k) ∉ A`, `R_A(Q_A(k)) = k`, and minimality. |
| `freeSelect_le_and_eq_bounded` | `theorem` | Bounded `[1, B]` search equivalence whenever `1 ≤ k ≤ R_A(B)`. |
| `freeSelect_freeRank` | `theorem` | `1 ≤ v → v ∉ A → 1 ≤ R_A(v) ∧ Q_A(R_A(v)) = v`. |
| `complement_rank_select_inverses` | `theorem` | Mutual-inverse theorem for `j ↦ Q_T(R_S(j))` and `t ↦ Q_S(R_T(t))`. |
| `ActivePairTable` | `structure` | Validated finite active `(slot, target)` table (`s` even, `s < 2 t`, projections injective, `4 u ≤ s_u`). |
| `ActivePairTable.activeSlots` | `def` | Active slot set `S`. |
| `ActivePairTable.activeTargets` | `def` | Active target set `T`. |
| `ActivePairTable.slots_nodup` | `theorem` | `(tab.pairs.map Prod.fst).Nodup`. |
| `ActivePairTable.slots_pos` | `theorem` | `p ∈ tab.pairs → 4 ≤ p.1 ∧ 1 ≤ p.1`. |
| `ActivePairTable.freeRank_activeSlots_two_mul` | `theorem` | **C1 §4 free-slot floor:** `k ≤ freeRank S (2 * k)`. |
| `ActivePairTable.freeRank_activeTargets_two_mul_sub_one` | `theorem` | **C1 §4 free-target floor:** `1 ≤ k → k ≤ freeRank T (2 * k - 1)`. |
| `localPerm` | `def` | Finite-table C1 §4 forward permutation `j ↦ b_j`. |
| `localInv` | `def` | Finite-table C1 §4 inverse `b ↦ j`. |
| `localPermBij` | `def` | 0-indexed subtype wrapper `ℕ → {b : ℕ // 2 ≤ b}`. |
| `localPerm_master` | `theorem` | **Finite-Table Master Theorem:** two-sided inverses, `Function.Bijective`, `localInv b ≤ 2(b - 1)`, and `b_j ≤ 2 j` off `S`. |
| `IsSparseRequestStream` | `structure` | Infinite sparse request-stream invariants (`s_u` even, strictly increasing, `4 u ≤ s_u`, `1 ≤ t_u`). |
| `IsGloballyActivePair` | `def` | Cutoff-independent global activation predicate (`s_u < 2 t_u` at first occurrence of `t_u`). |
| `buildActivePrefix` | `def` | Executable bounded prefix activator scanning `1..n`. |
| `localActivePairs` | `def` | Local active-pair list up to slot cutoff `V` (scanning only `1 .. V / 4`). |
| `mem_buildActivePrefix_seen` | `theorem` | Exact `seen`-set characterization across `1..n`. |
| `filter_preserves_slot_sparse` | `theorem` | Filtering preserves `4 * (idx + k) ≤ s_{idx}`. |
| `buildActivePrefix_invariants` | `theorem` | Complete correctness & `4 u` sparsity invariants of `buildActivePrefix`. |
| `localActiveTable` | `def` | Validated local `ActivePairTable` up to cutoff `V`. |
| `mem_localActiveTable_iff` | `theorem` | **Local stability:** `p ∈ (localActiveTable V).pairs ↔ IsGloballyActivePair p ∧ p.1 ≤ V`. |
| `streamLocalPerm` | `def` | Stateless forward permutation using only cutoff `4 * j` (`u ≤ j`). |
| `streamLocalInv` | `def` | Stateless inverse using only cutoff `2 * (b - 1)`. |
| `streamLocalPermBij` | `def` | 0-indexed subtype bijection `ℕ → {b : ℕ // 2 ≤ b}`. |
| `streamLocalPerm_master` | `theorem` | **C1 §4 Stateless Stream Master Theorem:** two-sided inverses, `Function.Bijective`, `inv ≤ 2(b - 1)`, `b_j ≤ 2 j` off active, and request deadlines `≤ s_u`. |
| `c1_half_slot_and_large_output_controls` | `theorem` | Concrete half-slot boundary (`s = 4, t ∈ {2, 3}`) and 257-bit output (`2^256 + 1` at `1024`) controls. |

---

### 5.2 [`NormalityChecker/Phase96DescriptionCost.lean`](../../../NormalityChecker/Phase96DescriptionCost.lean) (83 Source-Level Public Declarations; 144 User-Visible Public / 263 Total)

#### §1. Finite Binary Program Enumeration & Exact Output-Set Cardinality (12 declarations)

| Lean Declaration | Kind | Role |
| --- | --- | --- |
| `programsOfLen` | `def` | Exact `Finset Program` of all binary programs of length `n`. |
| `programsOfLenLe` | `def` | Exact `Finset Program` of all binary programs of length `≤ L`. |
| `mem_programsOfLen_iff` | `theorem` | `p ∈ programsOfLen n ↔ p.length = n`. |
| `card_programsOfLen` | `theorem` | `(programsOfLen n).card = 2 ^ n`. |
| `disjoint_programsOfLen` | `theorem` | `m ≠ n → Disjoint (programsOfLen m) (programsOfLen n)`. |
| `mem_programsOfLenLe_iff` | `theorem` | `p ∈ programsOfLenLe L ↔ p.length ≤ L`. |
| `programsOfLenLe_mono` | `theorem` | `L₁ ≤ L₂ → programsOfLenLe L₁ ⊆ programsOfLenLe L₂`. |
| `card_programsOfLenLe` | `theorem` | **Exact through-length count:** `(programsOfLenLe L).card = 2 ^ (L + 1) - 1 < 2 ^ (L + 1)`. |
| `optionOutputs` | `def` | Image `Finset ℕ` of an optional evaluator `Program → Option ℕ` on `programsOfLenLe L`. |
| `mem_optionOutputs_iff` | `theorem` | `b ∈ optionOutputs f L ↔ ∃ p, p.length ≤ L ∧ f p = some b`. |
| `card_optionOutputs_le` | `theorem` | `(optionOutputs f L).card ≤ 2 ^ (L + 1) - 1 < 2 ^ (L + 1)`. |
| `card_listOutputs_le` | `theorem` | `k`-output list-machine cap `≤ k * (2 ^ (L + 1) - 1) ≤ k * 2 ^ (L + 1)`. |

#### §2. Abstract Description-Machine Interface, Literal-Copy Sandwich & Order-to-Description Transfer (35 declarations)

| Lean Declaration | Kind | Role |
| --- | --- | --- |
| `MachineRun` | `structure` | Halting outcome `(base : ℕ, steps : ℕ)`. |
| `DescriptionMachine` | `structure` | Abstract partial description machine `run : ℕ → Program → Option MachineRun`. |
| `DescriptionMachine.plainEval` | `def` | Unrestricted valid-base (`≥ 2`) evaluator. |
| `DescriptionMachine.timedEval` | `def` | Step-budgeted valid-base (`≥ 2`, `steps ≤ budget`) evaluator. |
| `plainOutputs` | `def` | Predetermined finite output set `S_L(N)` through length `L`. |
| `timedOutputs` | `def` | Timed finite output set through length `L` within `budget`. |
| `cumulativePlainOutputs` | `def` | Persistent union `⋃_{1 ≤ N ≤ M} plainOutputs U N L`. |
| `cumulativeTimedOutputs` | `def` | Persistent timed union `⋃_{1 ≤ N ≤ M} timedOutputs U (t N) N L`. |
| `plainEval_two_le` | `theorem` | `U.plainEval N p = some b → 2 ≤ b`. |
| `timedEval_two_le_and_plainEval` | `theorem` | `U.timedEval budget N p = some b → 2 ≤ b ∧ U.plainEval N p = some b`. |
| `timedEval_mono_budget` | `theorem` | Clock monotonicity of `timedEval`. |
| `outputs_properties_and_card_bounds` | `theorem` | Membership, monotonicities, `card ≤ 2^(L + 1) - 1`, and cumulative `card ≤ M (2^(L + 1) - 1)`. |
| `ChargesOutputBits` | `def` | Output-writing step floor `bitLen r.base ≤ r.steps`. |
| `not_mem_timedOutputs_of_lt_bitLen` | `theorem` | Under `ChargesOutputBits`, `budget < bitLen b → b ∉ timedOutputs U budget N L`. |
| `plainDescCost` | `def` | Unrestricted minimum program length in `ℕ∞` (`⊤` if empty). |
| `timedDescCost` | `def` | Timed minimum program length in `ℕ∞` (`⊤` if empty). |
| `plainDescCost_le_natCast_iff` | `theorem` | `plainDescCost U Fails N ≤ L ↔ ∃ b ∈ plainOutputs U N L, Fails b`. |
| `natCast_lt_plainDescCost_iff` | `theorem` | `L < plainDescCost U Fails N ↔ ∀ b ∈ plainOutputs U N L, ¬ Fails b`. |
| `timedDescCost_le_natCast_iff` | `theorem` | `timedDescCost U t Fails N ≤ L ↔ ∃ b ∈ timedOutputs U (t N) N L, Fails b`. |
| `natCast_lt_timedDescCost_iff` | `theorem` | `L < timedDescCost U t Fails N ↔ ∀ b ∈ timedOutputs U (t N) N L, ¬ Fails b`. |
| `plainDescCost_le_timedDescCost` | `theorem` | `plainDescCost U Fails N ≤ timedDescCost U t Fails N`. |
| `timedDescCost_antitone_clock` | `theorem` | `(∀ N, t₁ N ≤ t₂ N) → timedDescCost U t₂ Fails N ≤ timedDescCost U t₁ Fails N`. |
| `plainDescCost_antitone_pred` | `theorem` | Predicate relaxation monotonicity for `plainDescCost`. |
| `timedDescCost_antitone_pred` | `theorem` | Predicate relaxation monotonicity for `timedDescCost`. |
| `machine_simulation_cost_transfer` | `theorem` | Additive compiler simulation `plainDescCost U ≤ plainDescCost V + d` and `timedDescCost U (h ∘ t) ≤ timedDescCost V t + d`. |
| `LiteralBranch` | `structure` | Literal-copy branch specification (`bitLen b + c_lit` bits, `≤ stepBound N b` steps). |
| `referenceLiteralMachine` | `def` | Concrete executable prefix-`false` literal-copy machine (`Resources/README.md` §1). |
| `referenceLiteralBranch` | `def` | Inhabited `LiteralBranch referenceLiteralMachine` (`c_lit = 1`, `stepBound = bitLen b + 2`). |
| `referenceLiteralMachine_chargesOutputBits` | `theorem` | `ChargesOutputBits referenceLiteralMachine`. |
| `literal_winner_cost_sandwich` | `theorem` | **Successful-code vs. literal-winner sandwich:** `plainDescCost ≤ timedDescCost ≤ bitLen b + c_lit`. |
| `bitLen_succ_carry_iff` | `theorem` | Leading-bit carry law `bitLen J ≤ bitLen (J + 1) ≤ bitLen J + 1`, equality iff `J + 1 = 2^k`. |
| `tailBitsAfterLeadingOne` | `def` | Strips leading `1` of `j ≥ 1` (`[]` at `1`, `[false, false, false]` at `8`; `C1` §2). |
| `tailBitsAfterLeadingOne_spec` | `theorem` | Exact length `Nat.log2 j` and reconstruction `bitsToNat (true :: tail) = j`. |
| `CompiledOrderDecoder` | `structure` | Length/run order decoder interface (`Nat.log2 j + c_ord` bits; fixed-header layout is a paper implementation). |
| `order_to_descCost_transfer` | `theorem` | **Order-to-description transfer:** `trialIndex ≤ J` and decoder step budget through `J` imply `timedDescCost ≤ Nat.log2 J + c_ord`. |

#### §3. Discrepancy Description-Cost Functionals, Repaired-Order Transfer & Master Rate Laws (29 declarations)

| Lean Declaration | Kind | Role |
| --- | --- | --- |
| `IsExtremeFailure` | `def` | `2 ≤ b ∧ ε < radixDiscrepancy b x N`. |
| `IsStarFailure` | `def` | `2 ≤ b ∧ ε < starDiscrepancy b x N`. |
| `IsPersistentExtremeFailure` | `def` | `2 ≤ b ∧ ∃ M ≥ N, ε < radixDiscrepancy b x M`. |
| `IsPersistentStarFailure` | `def` | `2 ≤ b ∧ ∃ M ≥ N, ε < starDiscrepancy b x M`. |
| `IsFixedIntervalFailure` | `def` | Positive excess `> ε` on half-open `[a, c)`. |
| `plainExtremeCost` | `abbrev` | Unrestricted instantaneous extreme cost `C_{x, E}(N, ε)`. |
| `plainStarCost` | `abbrev` | Unrestricted instantaneous star cost `C_{x, S}(N, ε)`. |
| `plainPersistentExtremeCost` | `abbrev` | Unrestricted persistent extreme cost `C_{x, PE}(N, ε)`. |
| `plainPersistentStarCost` | `abbrev` | Unrestricted persistent star cost `C_{x, PS}(N, ε)`. |
| `timedExtremeCost` | `abbrev` | Timed instantaneous extreme cost `C_{x, E}^t(N, ε)`. |
| `timedStarCost` | `abbrev` | Timed instantaneous star cost `C_{x, S}^t(N, ε)`. |
| `timedPersistentExtremeCost` | `abbrev` | Timed persistent extreme cost `C_{x, PE}^t(N, ε)`. |
| `timedPersistentStarCost` | `abbrev` | Timed persistent star cost `C_{x, PS}^t(N, ε)`. |
| `four_descCosts_chain_and_mono_eps` | `theorem` | Complete four-scan dominance `C_PE ≤ C_E ≤ C_S`, `C_PE ≤ C_PS ≤ C_S` and `ε`-monotonicity. |
| `persistent_descCost_nonmonotone_in_N_control` | `theorem` | Concrete horizon-increase control (failure of antitonicity): `plainPersistentExtremeCost = 0` at `N = 1` and `= ⊤` at `N = 2`. |
| `machineTimedSlotOut` | `def` | Raw slot map `(N, p) ↦ (U.timedEval (t N) N p).getD 0`. |
| `timedMachineOrder` | `def` | B1 repaired permutation `slotRepairedOrder (machineTimedSlotOut U t)`. |
| `machinePlainSlotOut` | `def` | Predetermined raw slot map `(N, p) ↦ (U.plainEval N p).getD 0`. |
| `plainMachineOrder` | `def` | Predetermined full permutation `slotRepairedOrder (machinePlainSlotOut U)`. |
| `trialIndex_machineOrder_lt_of_descCost_le` | `theorem` | Finite B1 rank-to-cost bound `cost ≤ c → J < 2^(c + 2 ⌊log_2 N⌋ + 4)`. |
| `binaryRateA` | `def` | Binary entropy rate `a(ε) = I(ε) / ln 2`. |
| `scaledDescCost` | `def` | `EReal`-valued normalized rate `C(N) / N` (`⊤` when `C(N) = ⊤`). |
| `scaledDescCost_mono` | `theorem` | Pointwise monotonicity of `scaledDescCost`. |
| `liminf_scaledDescCost_ge_of_log_rank_bound` | `theorem` | Core asymptotic `liminf` transfer from `J < 2^(c + 2 ⌊log_2 N⌋ + 4)`. |
| `pointwise_timedDescCost_liminf_ge_of_timedMachineOrder` | `theorem` | **Pointwise B1 Eq. (2) transfer:** `liminf N⁻¹ log J_PE(timedMachineOrder U t) ≥ lam ⇒ liminf C_x^t / N ≥ lam / ln 2` across all four scans. |
| `pointwise_descCost_limsup_le_of_naturalStarTrialIndex` | `theorem` | Pointwise literal `limsup` upper transfer across plain and adequate-clock costs. |
| `adequate_clock_of_superlinear` | `theorem` | Superlinear clocks `t(N) / N → ∞` eventually fit `A (1 + bitLen N + bitLen F_*)`. |
| `ae_subexponential_plain_and_timed_descCost_lower_law` | `theorem` | **Unconditional A1/B1 lower description-cost law** across all `ε ∈ (0, 1)`, all four scans, and all clocks `t`. |
| `ae_subexponential_plain_and_timed_descCost_twoSided_law` | `theorem` | **Simultaneous two-sided A1 convergence law** across all `ε ∈ (0, 1)`, all four scans, and all adequate clocks `t` (given `UpperTaperTestHypothesis`). |

#### §4. Uniform Lower-Tail Union Estimate (A2 Core) (7 declarations)

| Lean Declaration | Kind | Role |
| --- | --- | --- |
| `measure_biUnion_split_small_large_le` | `theorem` | Finite-set small/large failure split `μ(⋃_{b ∈ S} G_b) ≤ v * card(S \ S_small) + E_small ≤ v * card(S) + E_small`. |
| `two_pow_floor_logb_add_one_le` | `theorem` | Exact power bound `2^(⌊log_2 h_N - u⌋₊ + 1) ≤ 2 h_N · 2^(-u)` for `0 ≤ log_2 h_N - u`. |
| `measure_biUnion_candidate_failures_le` | `theorem` | **A2 candidate-set union bound (`ℝ≥0∞`, requires `0 ≤ log_2 h_N - u`):** `μ(⋃_{b ∈ S} G_b) ≤ ENNReal.ofReal (2 C · 2^(-u) + E_small)`. |
| `prob_biUnion_candidate_failures_le` | `theorem` | **A2 candidate-set union bound (`.toReal`, requires `0 ≤ log_2 h_N - u`):** `(μ(⋃_{b ∈ S} G_b)).toReal ≤ 2 C · 2^(-u) + E_small`. |
| `descCostLtReal` | `def` | Strict real threshold predicate `∃ c : ℕ, cost ≤ c ∧ (c : ℝ) < θ`. |
| `descCostLeReal` | `def` | Weak real threshold predicate `∃ c : ℕ, cost ≤ c ∧ (c : ℝ) ≤ θ`. |
| `measure_descCost_lower_tail_le` | `theorem` | **A2 description-cost lower-tail bound across all `u ∈ ℝ`:** `μ{C_x < log_2 h_N - u} ≤ μ{C_x ≤ log_2 h_N - u} ≤ 2 C · 2^(-u) + E_small` for both `plainDescCost` and `timedDescCost`. |
