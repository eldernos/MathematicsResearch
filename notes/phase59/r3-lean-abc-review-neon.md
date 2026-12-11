# Phase 59 Wave III Audit · R3-Lean-AbcRadicals-Neon

**Verdict:** **Accept**  
**Findings summary:** 0 Critical · 0 Major · 0 Minor · 3 Nit (non-blocking)  
**Scope:** Cross-provider read-only Hail Lean & mathematical-faithfulness audit of `NormalityChecker/Phase59AbcRadicals.lean`, `notes/phase59/w3-lean-abc-sol.md`, and source proof `notes/phase59/w1-c-subspace-abc-sol.md` on `eldernos/MathematicsResearch` (local branch `research/phase-59-classical-digit-distribution`, local `HEAD` `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`; Hail checkout `~/phase38-full-gate` at Phase 58 math baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`).

> **Peer-review caveat:** This report is a cross-provider automated AI audit and is **not** independent human peer review. All `abc` results in `NormalityChecker/Phase59AbcRadicals.lean` remain strictly **Conditional** on the unproved `Phase59C1.RationalABC` premise.

---

## 1. File Integrity & SHA-256 Parity

| File | Location | Size | SHA-256 | Match |
|---|---|---:|---|---|
| `NormalityChecker/Phase59AbcRadicals.lean` | Local (Windows) | 42,775 B (829 lines) | `e76b5a15cb99c23406294c72ceaaba02e4e8ae421cb53523bafd2b9d916053ce` | Exact |
| `NormalityChecker/Phase59AbcRadicals.lean` | Hail (`~/phase38-full-gate`) | 42,775 B (829 lines) | `e76b5a15cb99c23406294c72ceaaba02e4e8ae421cb53523bafd2b9d916053ce` | Exact |
| `notes/phase59/w3-lean-abc-sol.md` | Local (Windows) | 10,041 B (126 lines) | `b59e711c8cf03a8c4199c01c2f0aa663b5e3798f322978a7eecdcf068bba685a` | — |
| `notes/phase59/w1-c-subspace-abc-sol.md` | Local (Windows) | 25,979 B (271 lines) | `7ee58639e6dc35c2a020227749f5df56f5b14cfd0036a1067da7b8644385320f` | — |

The local and Hail copies of `NormalityChecker/Phase59AbcRadicals.lean` match byte-for-byte, and both match the SHA-256 recorded in `notes/phase59/w3-lean-abc-sol.md`.

---

## 2. Forbidden-Token & Declaration Inventory

- **Forbidden-token scan** (`sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by`, `unsafe`, plus auxiliary check for `extern`, `partial`, `lcProof`, `set_option`): **0 matches** (both whole-token and substring) on both local and Hail copies.
- **Declaration counts** in `NormalityChecker/Phase59AbcRadicals.lean`:
  - **9** public definitions (`rad`, `RationalABC`, `signedNorm`, `sqrtPrefix`, `shiftedPrefix`, `RadicalExponentOne`, `phiPrefix`, `phiNumerator`, `phiNorm`), **0** private definitions.
  - **19** public theorems (**13** conditional `abc_*` theorems + **6** unconditional floor/norm/value theorems) and **23** private theorems (total **42** source theorems).
  - **4** Lean-generated public equation lemmas (`rad.eq_1`, `shiftedPrefix.eq_1`, `signedNorm.eq_1`, `phiNorm.eq_1`), yielding **32** public exported declarations (and **88** total constants in the compiled module including private helpers and compiler-generated proof/simp terms).
  - Every count matches `notes/phase59/w3-lean-abc-sol.md`.

---

## 3. Hail Clean Rebuild, `leanchecker`, and Independent `#print axioms` Audit

All commands ran on `hail` (`~/phase38-full-gate`) with `export PATH="$HOME/.elan/bin:$PATH"`:
- **Toolchain confirmed on Hail:** Lean `4.36.0` (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Release), Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, repo `HEAD` `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2` (all matching `w3-lean-abc-sol.md`).
- **Targeted artifact removal:** Deleted only `.lake/build/lib/lean/NormalityChecker/Phase59AbcRadicals.olean`, `.lake/build/lib/lean/NormalityChecker/Phase59AbcRadicals.ilean`, and `.lake/build/ir/NormalityChecker/Phase59AbcRadicals.c` (pre-delete mtimes `03:57:26`; post-rebuild mtimes `04:04:56`, confirming a genuine rebuild).

| Check | Exit | Warnings / Errors | Wall (`real`) | `user` | `sys` | Result |
|---|---:|---|---:|---:|---:|---|
| `lake build NormalityChecker.Phase59AbcRadicals` | `0` | 0 warnings, 0 errors (module compile `3.9 s`) | `5.46 s` | `15.03 s` | `1.79 s` | Pass |
| `lake env leanchecker NormalityChecker.Phase59AbcRadicals` | `0` | 0 errors | `5.81 s` | `2.03 s` | `3.80 s` | Pass |
| Independent `#print axioms` + `Lean.collectAxioms` (`lake env lean --stdin`) | `0` | 0 errors | `2.99 s` | `1.76 s` | `1.45 s` | Pass |
| Live `#check` diff vs `w3-lean-abc-sol.md` (32 exports, 96 lines) | `0` | 0 diffs | — | — | — | Exact match (`96/96`) |

**Axiom audit details:**
- Explicit `#print axioms` ran via `lake env lean --stdin` on all **9** public definitions, all **19** public theorems, and all **4** generated `.eq_1` lemmas, followed by a programmatic `Lean.collectAxioms` sweep over all **88** constants in `NormalityChecker.Phase59AbcRadicals`.
- Every constant depended exclusively on subsets of `[propext, Classical.choice, Quot.sound]` (`ALL_AXIOMS_ALLOWED=true`), reproducing the exact split reported in `w3-lean-abc-sol.md` (`[propext]` for `signedNorm`, `sqrtPrefix`, `shiftedPrefix`, `phiPrefix`, `phiNumerator`, `phiNorm`, `shiftedPrefix.eq_1`, `signedNorm.eq_1`, `phiNorm.eq_1`; `[propext, Classical.choice, Quot.sound]` for the remaining 23 public exports).

---

## 4. Mathematical Faithfulness & Conditional Hygiene Audit

1. **`rad : ℕ → ℕ` (line 23):** Defined as `n.primeFactors.prod id`, the standard product of distinct prime factors of `n` (kernel-checked on concrete values `rad 1 = 1`, `rad 12 = 6`, `rad 72 = 6` via `--stdin`). The total value `rad 0 = 1` never contaminates any bound: `RationalABC` enforces `0 < a`, `0 < b` (so `a * b * c ≥ 2`), `abc_radical_power_bounds` enforces `0 < n` and `D ≠ 0`, and in `abc_shifted_sqrt_radical_tendsto` the shifted numerator is eventually strictly positive so finitely many nonpositive early cuts do not affect `Filter.atTop`.
2. **`RationalABC : Prop` (lines 26–29):**
   `∀ ε : ℝ, 0 < ε → ∃ K : ℝ, 0 < K ∧ ∀ a b c : ℕ, 0 < a → 0 < b → Nat.Coprime a b → a + b = c → (c : ℝ) ≤ K * (rad (a * b * c) : ℝ) ^ (1 + ε)`.
   - Genuinely the standard ordinary rational `abc` conjecture (Masser–Oesterlé).
   - Quantifier order is correct (`K` depends only on `ε`, uniform over triples); `0 < ε` properly excludes the false `ε = 0` bound; `a = b = 1, c = 2` is satisfied whenever `K ≥ 1`.
   - Independently verified via `lake env lean --stdin` (`rationalABC_iff_pairwise`) to be logically equivalent to the redundant-premise formulation adding `0 < c`, `Nat.Coprime a c`, and `Nat.Coprime b c`.
   - Defined as a plain `Prop` with no `axiom` declaration anywhere.
3. **Explicit conditional hygiene:** All **13** conditional theorems (`abc_radical_power_bounds`, `abc_quadratic_radical_tendsto`, `abc_sqrt_radical_power_bounds`, `abc_sqrt_radical_tendsto`, `abc_shifted_sqrt_radical_tendsto`, `abc_phi_radical_tendsto`, `abc_sqrt_no_large_square_divisors`, `abc_sqrt_two_radical_tendsto`, `abc_sqrt_five_radical_tendsto`, `abc_sqrt_eight_radical_tendsto`, `abc_sqrt_twelve_radical_tendsto`, `abc_decimal_sqrt_radical_tendsto`, `abc_decimal_phi_radical_tendsto`) carry `(habc : RationalABC)` explicitly as their first argument. The other **6** public theorems (`sqrtPrefix_floor`, `signedNorm_ne_zero`, `sqrt_floor_norm_pos`, `shifted_sqrt_norm_ne_zero`, `phiPrefix_floor`, `phiCut_signed_values`) are genuinely unconditional identities/non-vanishing results.
4. **Square-root cuts $P_m = \lfloor b^m \sqrt{d} \rfloor$ and norms $D_m = d b^{2m} - P_m^2$:**
   - `sqrtPrefix d q := Nat.sqrt (d * q ^ 2)` is proved equal to `⌊(q : ℝ) * Real.sqrt d⌋` for all `d, q : ℕ` (`sqrtPrefix_floor`).
   - `signedNorm d q n := (d : ℤ) * (q : ℤ) ^ 2 - n ^ 2` is proved strictly positive at `n = sqrtPrefix d q` whenever `0 < d`, `¬ IsSquare d`, `0 < q` (`sqrt_floor_norm_pos`), so taking `.natAbs` in the unshifted theorems recovers exact $D_m$ without sign change.
   - `normalized_triple` divides out $g = \gcd(n, q)$, takes the full $h = \gcd(a^2, d v^2) = \gcd(a^2, d) \mid d$ (handling arbitrary prime powers in nonsquarefree radicands), and `difference_triple` orders $(A, B, C)$ for both signs of $D$ while preserving $v^2 \le C$. The resulting exponents `2 * ε / (1 + 3 * ε)` and `2 / (1 + 3 * ε)` match Section C1 of `w1-c-subspace-abc-sol.md` exactly.
5. **Shifted prefixes and norms:** `shiftedPrefix d q j := (sqrtPrefix d q : ℤ) + j` retains its integer sign rather than clamping via `.toNat` (an improvement over the Wave I blueprint), `shifted_sqrt_norm_ne_zero` proves non-vanishing for all $m \in \mathbb{N}$ and $j \in \mathbb{Z}$, and `abc_shifted_sqrt_radical_tendsto` proves `RadicalExponentOne` for both `|P_m + j|` (eventually equal to `P_m + j > 0`) and `|D_{m,j}|` (covering both $D_{m,j} > 0$ for $j \le 0$ and $D_{m,j} < 0$ for $j \ge 1$).
6. **Golden ratio $\varphi = (1 + \sqrt{5})/2$:**
   - `phiPrefix q := (sqrtPrefix 5 q + q) / 2` is proved equal to `⌊(q : ℝ) * ((1 + Real.sqrt 5) / 2)⌋` for all `q : ℕ` (`phiPrefix_floor`).
   - `phiNumerator q := (2 * (phiPrefix q : ℤ) - q).natAbs` and `phiNorm q := ((q : ℤ) ^ 2 + p * q - p ^ 2).natAbs` are proved equal (as integers) to $Z_q = 2 p_q - q$ and $F_q = q^2 + p_q q - p_q^2$ for every $q > 0$ (`phiCut_signed_values`, with positivity established in `phi_cut_data`).
   - `abc_phi_radical_tendsto` proves `RadicalExponentOne` for `Z_m = phiNumerator (b ^ m)` and `F_m = phiNorm (b ^ m)` via $5 q^2 - Z^2 = 4 F$ and $\operatorname{rad}(4F) \le \operatorname{rad}(4)\operatorname{rad}(F)$, and explicitly states (lines 681–682 and `w3-lean-abc-sol.md` line 11) that a radical limit for $p_m$ itself is **not** proved here.
7. **Square-divisor exclusion:** `abc_sqrt_no_large_square_divisors` establishes `∀ᶠ m in atTop, ∀ s : ℕ, ((b : ℝ) ^ m) ^ η ≤ (s : ℝ) → ¬ s ^ 2 ∣ P_m ∧ ¬ s ^ 2 ∣ D_m.natAbs`, which covers both $P_m$ and $D_m$ (strictly strengthening the $D_m$-only statement in C2 of `w1-c-subspace-abc-sol.md`) and directly excludes such square divisors along any cofinal sequence (independently checked in Lean via `Filter.not_frequently`).
8. **Non-vacuous concrete instances:** All requested concrete specializations are present and cleanly discharge `0 < d`, `¬ IsSquare d`, and `2 ≤ b`: $\sqrt{2}$ (`abc_sqrt_two_radical_tendsto`), $\sqrt{5}$ (`abc_sqrt_five_radical_tendsto`), $d = 8$ (`abc_sqrt_eight_radical_tendsto`, nonsquarefree), $d = 12$ (`abc_sqrt_twelve_radical_tendsto`, nonsquarefree), base $10$ (`abc_decimal_sqrt_radical_tendsto`), $\varphi$ in any base $b \ge 2$ (`abc_phi_radical_tendsto`), and $\varphi$ in base $10$ (`abc_decimal_phi_radical_tendsto`, taking only `habc : RationalABC`).
9. **Documentation hygiene (`notes/phase59/w3-lean-abc-sol.md`):**
   - Strictly labels the deliverable **`Conditional`** (line 3) and explicitly states that `RationalABC` remains an unproved assumption.
   - Explicitly notes that Alpöge's December 7, 2026 release contains statements with proof placeholders only, with links to the archive and statement inventory (line 3).
   - Explicitly states that cross-model review is not independent human peer review (line 5).
   - All scope claims, Hail metadata, counts, axiom lists, and exported `#check` signatures match the verified Lean artifact verbatim.

---

## 5. Classified Findings

### Critical
None.

### Major
None.

### Minor
None.

### Nit (non-blocking)
1. **Nit-1 · Namespace convention (`NormalityChecker/Phase59AbcRadicals.lean:17`):** The module uses `namespace Phase59C1`, which follows the Wave I blueprint (`notes/phase59/w1-c-subspace-abc-sol.md:116`) verbatim and is compatible with `scripts/readme_theorems.lean` (which filters on module prefix `NormalityChecker`, not namespace). Note for integration only: sibling Phase 57–59 files (`Phase57QuadraticFamily`, `Phase57TernaryCarry`, `Phase58AllRadixQuadratic`, `Phase58SaturationEndpoint`, `Phase59NonMonicQuadratic`) use `namespace NormalityChecker.<ModuleName>`.
2. **Nit-2 · Pending integration wiring (expected for Wave III):** Consistent with Wave III disjoint ownership, `NormalityChecker/Phase59AbcRadicals.lean` is currently untracked and not yet imported in `NormalityChecker.lean` or registered in `Audit.lean` or `docs/registry/`. Integration will need to wire those files and preserve the **`Conditional`** evidence label across registry, README, and portal entries.
3. **Nit-3 · Conservative blanket label & minor extra hypothesis:** `w3-lean-abc-sol.md` applies the conservative label `Conditional` to the whole module even though 6 of the 19 public theorems (`sqrtPrefix_floor`, `signedNorm_ne_zero`, `sqrt_floor_norm_pos`, `shifted_sqrt_norm_ne_zero`, `phiPrefix_floor`, `phiCut_signed_values`) are unconditional; and `shifted_sqrt_norm_ne_zero` takes `hb : 2 ≤ b` where `0 < b` suffices (uniform with the module's radix convention). Neither affects soundness or usability.
