# Phase 57 Wave III — Lean 4 Formalization: Binary Quadratic Family & Base-4 Parity (`NormalityChecker.Phase57QuadraticFamily`)

- **Module:** [`NormalityChecker/Phase57QuadraticFamily.lean`](../../NormalityChecker/Phase57QuadraticFamily.lean) (`2,067` lines, `37` public theorems, SHA-256 `16e3d58f0fbded06d0b3b3c3a1df2388a90f9fea86ddcb17437ac6060ba75d69`)
- **Build & Kernel Verification Host:** Hail (`~/phase38-full-gate`, Lean `4.36.0`, NEVER WSL)
- **Evidence Label:** `Kernel-verified` (zero external inputs; standard Lean axioms `[propext, Classical.choice, Quot.sound]` only; zero `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by`, or `unsafe`). The $N^{1/10}$ excess reduction is explicitly parameterized by the single named interface `SaturationEndpoint` (whose complete paper proof is in [`notes/phase54/w1-q-quadratic-sol.md`](../phase54/w1-q-quadratic-sol.md) §2 and [`notes/phase57/w1-b-quad-family-sol.md`](w1-b-quad-family-sol.md)); the binary square-root `limsup` ($\sqrt{8/\pi}$) AND the base-4 parity breakthrough ($(\sqrt{8/\pi} + 17/200)/\sqrt{2} > (\sqrt{8/\pi} + 1/12)/\sqrt{2}$) are **100% unconditional inside Lean 4** with ZERO remaining declarations!

---

## 1. Hail Build, Standalone `leanchecker`, & Axiom Audit Receipt

- `lake build NormalityChecker.Phase57QuadraticFamily`: **PASS** (`9.1 s`, `0` warnings, `0` errors)
- `lake env leanchecker NormalityChecker.Phase57QuadraticFamily`: **PASS** (exit `0`, `6.444 s`)
- `#print axioms` across all `37` public theorems: **ALL `37/37` depend ONLY on `[propext, Classical.choice, Quot.sound]`** (`AXIOMS_RC=0`).
- Local vs. Hail SHA-256: exact match `16e3d58f0fbded06d0b3b3c3a1df2388a90f9fea86ddcb17437ac6060ba75d69`.

---

## 2. Summary of Kernel-Verified Public Theorems (`37` total)

1. **Unconditional Monic & Dyadic-Leading Quadratic Family Digit Bounds (Zero External Inputs):**
   - `irreducible_monic_quadratic_digit_bounds`: For **every** monic quadratic $X^2 - sX + p \in \mathbb{Z}[X]$ irreducible over $\mathbb{Q}$ with real roots $x' < x$, establishes `QuadraticDigitBounds x x'`:
     - Binary leading `limsup`: for every $c < \sqrt{8/\pi}$, infinitely many $N$ satisfy simultaneously $c\sqrt{N} < C_1(N; x)$ AND $c\sqrt{N} < C_0(N; x')$.
     - **Base-4 parity breakthrough:** infinitely many $N$ satisfy $((\sqrt{8/\pi} + 17/200)/\sqrt{2})\sqrt{N} < \mathrm{nonzeroCount}\ 4\ x\ N$ AND $((\sqrt{8/\pi} + 17/200)/\sqrt{2})\sqrt{N} < \mathrm{nonmaxCount}\ 4\ x'\ N$, with `base4_coefficient_strict` proving $(\sqrt{8/\pi} + 1/12)/\sqrt{2} < (\sqrt{8/\pi} + 17/200)/\sqrt{2}$.
   - `dyadic_quadratic_digit_bounds`: Extends the exact same unconditional `QuadraticDigitBounds x x'` to every irrational real quadratic pair $x' < x$ with leading coefficient $2^r$ ($2^r X^2 - sX + p = 0$).
   - `sqrt_nonsquare_digit_bounds`: Applies to $\sqrt{m}, -\sqrt{m}$ for **every** nonsquare integer $m \ge 2$ (including nonsquarefree radicands).
   - **Non-vacuity concrete instantiations (all zero-external-input):**
     - `concrete_radical_digit_bounds`: $\sqrt{2}, \sqrt{3}, \sqrt{5}, \sqrt{8}, \sqrt{12}$ and their negatives.
     - `golden_ratio_digit_bounds`: $(\varphi, 1 - \varphi)$.
     - `negative_trace_digit_bounds`: both negative roots $\varphi - 6 < 0$ and $-5 - \varphi < 0$ of $X^2 + 11X + 29 = 0$.
2. **Carry Stability, Abel Envelope & Checked Reduction of the $N^{1/10}$ Overshoot and Aligned Base-$2^k$ Transfer:**
   - `root_translate_positive`, `trace_fract`, `trace_digit_complement`, `positiveCarry_bounds`, `interval_carry_stability`, `pairMass_le_abel_envelope`, `pairDefect_le_envelope`, `overshootConstant_gt_one_over_480` ($1/480 < K_0$), `defect_from_overshoot_envelope`.
   - `quad_ones_excess_of_saturation_endpoint`, `monic_binary_excess_of_saturation_endpoint`, `dyadic_binary_excess_of_saturation_endpoint`: exact kernel-verified reduction of the uniform $N^{1/10}$ excess (`K < K_0`, $K_0 > 1/480$) for both the larger root's ones and smaller conjugate's zeros to the single explicit analytic endpoint predicate `SaturationEndpoint` (`Saturated a → ∃ᶠ X, endpointConstant * X^(3/5) ≤ intervalDefect a 0 (2*X)` — paper proof in `notes/phase54/w1-q-quadratic-sol.md` §2).
   - `aligned_one_count_le`, `binary_excess_at_multiples`, `aligned_excess_of_binary_excess`, `aligned_nonmax_excess_of_binary_excess`: complete base-$2^k$ aligned grouping transfer (`K_0 k^{-9/10}`) from `BinaryOvershoot x`.
3. **Complete Public Theorem Roster (37 declarations):**
   `root_translate_positive`, `trace_fract`, `trace_digit_complement`, `positiveCarry_bounds`, `interval_carry_stability`, `pairMass_le_abel_envelope`, `pairDefect_le_envelope`, `overshootConstant_gt_one_over_480`, `quad_ones_leading_frequently`, `defect_from_overshoot_envelope`, `quad_ones_excess_of_saturation_endpoint`, `binaryOnes_eq_one_count`, `monic_binary_leading_frequently`, `monic_binary_excess_of_saturation_endpoint`, `nonmaxCount_eq_nonzeroCount_neg`, `aligned_one_count_le`, `binary_excess_at_multiples`, `aligned_excess_of_binary_excess`, `aligned_nonmax_excess_of_binary_excess`, `base4_parity_defect`, `monic_base4_nonzero_frequently`, `monic_base4_nonmax_frequently`, `binary_count_dyadic_shift`, `defect_dyadic_shift`, `dyadic_binary_leading_frequently`, `dyadic_binary_excess_of_saturation_endpoint`, `dyadic_base4_nonzero_frequently`, `dyadic_base4_nonmax_frequently`, `quadratic_vieta`, `irrational_of_irreducible_monic_quadratic`, `base4_coefficient_strict`, `irreducible_monic_quadratic_digit_bounds`, `dyadic_quadratic_digit_bounds`, `sqrt_nonsquare_digit_bounds`, `concrete_radical_digit_bounds`, `golden_ratio_digit_bounds`, `negative_trace_digit_bounds`.
