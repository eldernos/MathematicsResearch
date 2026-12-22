# Phase 84 · Package B — concrete Lean `hmean` (base 3, scale α = 1)

Module: [`NormalityChecker/Phase84ConcreteMean.lean`](../../../NormalityChecker/Phase84ConcreteMean.lean)
(target build unit `NormalityLogSeries`; imports `NormalityChecker.Phase83ShellAssembly` and Mathlib only).
Base commit `0038506b2c787044850f7ccb90923564ae89d94f` (tree `f7b291441b341fbaf90616f9e069ced1497ca727`).

Evidence labels used below: **Kernel-verified** (compiled on Hail, `#print axioms` ⊆ `{propext, Classical.choice, Quot.sound}`),
**Paper proof** (not formalised here), **Open**. Cross-model review is not independent human peer review.

## 1. What is proved (Kernel-verified)

For the concrete product law of uniform block permutations, base `b = 3`, observation scale `α = 1`,
frequency `h = −1` and the single designated label `0` (pattern = indicator of label `0`, background
`{0}`, so `H = 1`, net size `1`, `Hr = 0`):

* `hmean_concrete` — almost surely, for every `ε > 0` and all large shells `r`,
  `∑_{n<3^{r+1}−3^r} ‖E[Z_n | 𝒢_{l_n}]‖ ≤ ε·3^r`, with `Z_n = Zs r (3^r+n)` the truncated observation
  and `𝒢 = Gfil` the exposure filtration. This is exactly the `hmean` hypothesis of
  `Phase83ShellAssembly.ae_tendsto_prefix_avg_of_azuma` for this instance.
* `concrete_prefix_average` — the Azuma assembly applied with `hmean := hmean_concrete`:
  almost surely `M⁻¹ ∑_{n<M} Wtr n → 0`, where `Wtr n := Zs (log₃ n) n` is the **stitched truncated process**.
  `hW` holds by construction (`log_three_shell`) and is kept separate from `hmean`.
* `Zs_sub_real_shell_le` — the uniform shell bound for the **actual infinite series**: for every `r ≥ 4`, every start
  `s ≥ 3^r` (the whole shell, safe or not) and every outcome `ω`,
  `‖e(−3^s U) − Zs r s ω‖ ≤ 12π / 3^{K_r}`, where `U = Ureal ω = ∑_{m ∈ D₀(ω)} 2/(m 3^m)`.
  `Wtr_sub_real_tendsto` then gives `‖e(−3^n U) − Wtr n ω‖ → 0` for **every** `ω`.
* `concrete_real_prefix_average` — **the end-to-end real-series statement**: almost surely
  `M⁻¹ ∑_{n<M} e(−3^n U) → 0`, i.e. the Weyl average at base `3`, frequency `h = −1` of the actual series `U(D₀)` for the label class `D₀`
  (Cesàro stability of `concrete_prefix_average` under a perturbation tending to `0`).
  Scope: single base `3`, single frequency `h = −1`, single definitional label `D₀`; see §6.

## 2. Conventions

| object | definition |
| --- | --- |
| `Kc r` | `max 1 (r/4)` (so `Schedule.K_pos`, `hc`, `hcN` hold at `r = 0, 1`) |
| `wc r` | `max 1 (Kc r / 3)`; `qc r = 3^r / wc r` full blocks, remainder `3^r − wc r · qc r` |
| `Blk w` | `Equiv.Perm (Fin w)` with the discrete σ-algebra; `unif w` = normalised counting measure |
| `Om`, `law` | `∀ p : ℕ×ℕ, Blk (wc p.1)`, `Measure.infinitePi (unif ∘ wc ∘ fst)` (unused pairs `j ≥ qc r` are ignored coordinates) |
| block `(r, j)` | first odd index `firstIdx = 3^r + 2 j w_r`; slot `t` carries `slotIdx = 3^r + 2(j w_r + t)` |
| exposure filtration | `Gfil t = σ(π_p : firstIdx p ≤ t)` — a block is revealed **whole** once its first slot index is `≤ t` |
| cuts for start `s` of shell `r` | `B = 2⌊(s−r)/2⌋`, lower cut `lc = B − 2K_r` (ℕ-truncated), upper cut `uc = B + K_r` |
| truncated phase | `Zt n u ω = e(−3^n θ_u(ω))`, `θ_u = ∑_{m ≤ u, m ∈ D₀} a_m`, `a_m = 2/(m 3^m)`; `Zs r s = Zt s (uc r s)` |
| designated block | `J = (r, jb r s)`: the complete block of least first index inside the window (`aF`, `bF` its window-index interval) |

No zero padding: `Zt n u` is `𝒢_u`-measurable (`stronglyMeasurable_Zt`), blocks whose slots are not all `≤ u` contribute only the
slots `≤ u` (`blockTerm`), the remainder slot of a shell enters `detTerm` only when `≤ u`.

## 3. Quantifier report for Package A

* The conditional expectation is an **exact identity** `condExp_Zt` (product of revealed block factors of modulus 1 times the
  block averages of the unrevealed blocks); the only almost-sure qualifier is the choice of version of `E[·|𝒢]`.
  The estimate `‖E[Z|𝒢_l]‖ ≤ ‖∫φ_J‖ = M_n(−1)` (`norm_condExp_Zt_le_block`, `norm_integral_eq_blockMean`) is therefore
  needed for **every fixed past** (it does not depend on the revealed history at all, only on `J` being unrevealed and seen by the truncation).
  Everything is stated `∀ᵐ ω ∂law`; `ae_condExp_bounds` takes the countable intersection over all `(r, s)` (`ae_all_iff`).
* Safe starts (`r ≥ 12`, `3^r + r + 2K_r + 1 ≤ s < 3^{r+1}`): sharp bound `M_n(−1)` (`blockMean r 1 (−1) w aF bF s`).
  All other starts of the shell (at most `r + 2K_r + 1` of them plus all of `r < 12`): bound `1` by `ae_condExp_bounds`, charged once each in `Mfun`; `Mfun_shell_small` shows
  the shell total is `≤ ε 3^r` eventually, via `Phase83ShellAssembly.shell_total_eventually_small`.
* Nesting `uc r (3^r + n) ≤ lc r (3^r + (n + 8K_r))` (`uc_le_lc`) holds for **all** `r, n` (ℕ-subtraction in `lc`; the case `lc = 0` is checked).
  It is a statement about shifted arguments only: for an unshifted pair take `r = 5`, `n = 0`, where `uc 5 0 = 1` and `lc 5 8 = 0`.
* The comparison of `Zs` with the real series (§1, `Zs_sub_real_shell_le`) uses the **existing** cuts; no cut or nesting is changed.
  The truncation `u = uc r s` may omit the terms `a_m` with `m > u`, but they are small *in the scaled sense*: `Zs_sub_real_le` retains the
  denominator `1/(u+1)` of `a_m = 2/(m 3^m)`, and `u + 1 ≥ s − r ≥ 3^r/2`.

## 4. Public declarations and axioms

All 123 source declarations of `NormalityChecker.Phase84ConcreteMean` (78 theorems, 34 definitions, 3 abbreviations, 8 instances; the 8 generated
`.eq_1` equations bring the non-internal count to 131, and 207 constants including internal names) were audited with
`Lean.collectAxioms` on Hail: every one is ⊆ `{propext, Classical.choice, Quot.sound}`; no `sorryAx`, no `Lean.ofReduceBool`, no custom axiom, no `native_decide`.
(The Wave 2 audit of the previous revision counted 118 source declarations; Wave 3 adds `two_mul_succ_le_pow3`, `uc_facts`, `Zs_sub_real_shell_le`,
`Wtr_sub_real_tendsto`, `concrete_real_prefix_average`.)

Main statements (full signatures in the source):

```lean
theorem condExp_Zt (n u l : ℕ) :
    law[Zt n u | Gs (blockSet l)] =ᵐ[law] fun ω =>
      (phase (-((3:ℝ)^n * detTerm u)) * ∏ p ∈ (blocksUpTo u).filter (fun p => firstIdx p ≤ l), phiB n u p (ω p)) *
      ∏ p ∈ (blocksUpTo u).filter (fun p => ¬ firstIdx p ≤ l), ∫ π, phiB n u p π ∂(unif (wc p.1))

theorem norm_integral_eq_blockMean {r s : ℕ} (hr : 12 ≤ r) (hs1 : 3^r + r + 2*Kc r + 1 ≤ s) (hs2 : s < 3^(r+1)) :
    ‖∫ π, phiB s (uc r s) (r, jb r s) π ∂(unif (wc r))‖ = Phase83ShellAssembly.blockMean r 1 ((-1:ℤ):ℝ) (wc r) (aF r) (bF r) s

theorem hmean_concrete : ∀ᵐ ω ∂law, ∀ _i : Unit, ∀ ε : ℝ, 0 < ε → ∀ᶠ r : ℕ in atTop,
    ∑ n ∈ Finset.range (shellCut 1 (r+1) - shellCut 1 r), ‖(law[Zs r (3^r+n) | Gfil (lc r (3^r+n))]) ω‖ ≤ ε * 3^r

theorem concrete_prefix_average : ∀ᵐ ω ∂law, ∀ _i : Unit,
    Tendsto (fun M : ℕ => (M:ℂ)⁻¹ * ∑ n ∈ Finset.range M, Wtr n ω) atTop (𝓝 0)

theorem theta_eq_sum (u : ℕ) (ω : Om) : theta u ω = ∑ m ∈ Finset.range (u+1), tauC ω m
theorem Ureal_sub_theta_le (u : ℕ) (ω : Om) :
    0 ≤ Ureal ω - theta u ω ∧ Ureal ω - theta u ω ≤ 1 / (((u:ℝ)+1) * 3^u)
theorem Zs_sub_real_le (r s : ℕ) (ω : Om) :
    ‖phase (-((3:ℝ)^s * Ureal ω)) - Zs r s ω‖ ≤ 2*π*(3^s * (1 / ((uc r s + 1) * 3^(uc r s))))

theorem uc_facts {r s : ℕ} (hr : 4 ≤ r) (hs1 : 3^r ≤ s) :
    3^r ≤ 2 * (uc r s + 1) ∧ s + Kc r ≤ uc r s + (r + 1) ∧ uc r s ≤ s

theorem Zs_sub_real_shell_le {r s : ℕ} (hr : 4 ≤ r) (hs1 : 3^r ≤ s) (ω : Om) :
    ‖phase (-((3:ℝ)^s * Ureal ω)) - Zs r s ω‖ ≤ 12 * π / (3:ℝ)^(Kc r)

theorem Wtr_sub_real_tendsto (ω : Om) :
    Tendsto (fun n : ℕ => ‖phase (-((3:ℝ)^n * Ureal ω)) - Wtr n ω‖) atTop (𝓝 0)

theorem concrete_real_prefix_average : ∀ᵐ ω ∂law,
    Tendsto (fun M : ℕ => (M:ℂ)⁻¹ * ∑ n ∈ Finset.range M, phase (-(3:ℝ)^n * Ureal ω)) atTop (𝓝 0)
```

Proof of the shell bound (all steps in Lean, `Zs_sub_real_shell_le`): for `r ≥ 4` and `3^r ≤ s < 3^{r+1}` put `u = uc r s`, `K = Kc r`.
Then `u + 1 ≥ s − r + K ≥ 3^r/2` (since `3^r ≥ 2r + 1`) and `s + K ≤ u + r + 1`, so
`3^s/3^u ≤ 3^{r+1−K}`, and `2π · 3^s/((u+1)3^u) ≤ 2π · 3·3^r/(3^K · 3^r/2) = 12π/3^K`.
`Wtr_sub_real_tendsto` uses `K_{⌊log₃ n⌋} → ∞`; `concrete_real_prefix_average` then applies Cesàro stability
(`Filter.Tendsto.cesaro` to the norms) to the difference and adds `concrete_prefix_average`.

Groups: generic exposure calculus (`coordSigma*`, `indep_coord`, `condExp_coord_step`, `condExp_coord_prod`);
block law (`Blk`, `slotOf`, `unif`, `integral_unif`, `integral_slotOf`); model and truncation (`Om`, `law`, `Gfil`, `Zt`, `theta`, `phiB`, `Zt_eq`, `norm_Zt`, `stronglyMeasurable_Zt`);
geometry (`Bc, lc, uc, kap, jb, aF, bF`, `safe_facts`, `jb_facts`, `aF_facts`, `Jb_mem`, `Jb_unrevealed`, `Jb_slots`);
`hmean` (`ae_condExp_bounds`, `Mfun`, `Mfun_shell_small`, `hmean_concrete`); assembly (`Wtr`, `schedC`, `lc_mono`, `uc_le_lc`, `log_three_shell`, `concrete_prefix_average`);
real series (`D0`, `tauC`, `Ureal`, slot-index injectivity lemmas, `theta_eq_sum`, `Ureal_sub_theta_le`, `Zs_sub_real_le`) and its transfer
(`two_mul_succ_le_pow3`, `uc_facts`, `Zs_sub_real_shell_le`, `Wtr_sub_real_tendsto`, `concrete_real_prefix_average`).

## 5. Build note

Two Mathlib modules are required that were not in the Hail warm cache `~/phase83-hail` when this was checked:
`Mathlib.Probability.Independence.InfinitePi` and `Mathlib.Probability.ConditionalExpectation`. They are part of the pinned Mathlib; the coordinator's `lake build` builds them.
(The receipt compiled them into a private overlay; `~/phase83-hail` was not modified.)

## 6. What is NOT proved — remaining hypotheses (Open / Paper proof)

The earlier claim that the transfer from the stitched truncated process to the real series fails with these cuts (a truncation gap of size `3^{r − K_r}`) was wrong:
it dropped the factor `1/(u+1) ≍ 3^{−r}` that `Zs_sub_real_le` already retains. The transfer is **Kernel-verified** (§1) at the existing cuts.
What remains outside the formal statement:

1. **Single pattern, single frequency, single base.** Only the indicator of label `0`, frequency `−1`, base `3`, `α = 1`. Arbitrary bounded nonconstant patterns need `Phase82ExposureMartingale.norm_avg_phase_le`
   (sampling loss `√((2H+1)/w)`, maximum over `|d| ≤ 2H`), a finite restriction family `Λ` of size `≤ netSize·(2H+1)^w`, and the generalised block bound (B4a): **missing** (Paper proof).
   Other frequencies and all bases remain paper proofs.
2. **The label dictionary is definitional.** `D0` (slot of label `0` in each full block ∪ first remainder slot of each shell) is the class used; its relation to a labelling `λ(m)` of all odd `m`
   is not derived here (Paper proof; see the A/B comparison in §7).
3. **No algorithmic content.** The law is the auxiliary uniform law (not a point mass on a chosen candidate); computable selection of a path is Package A/C (Paper proof).
4. Not full normality, no statement about other frequencies or bases, no statement about the unchanged logarithm series.

## 7. Package A / Package B interface (exact early-shell comparison)

* **Same for all `r ≥ 12` (and at `r = 0`).** Package A uses `K_0 = 1` and `K_r = max(3, ⌊r/4⌋)` for `r ≥ 1`; Package B uses `Kc r = max 1 ⌊r/4⌋`.
  These agree at `r = 0` and for every `r ≥ 12` (where `⌊r/4⌋ ≥ 3`), and differ only on the finite prefix `1 ≤ r ≤ 11`
  (A: `K_r = 3`; B: `Kc r = 1` for `1 ≤ r ≤ 7` and `2` for `8 ≤ r ≤ 11`). The widths `wc r = max 1 ⌊Kc r/3⌋` coincide with A's for **all** `r ≥ 0` (both equal `1` for `r ≤ 23`),
  so `Om`, `law`, block boundaries, remainders and `D0` agree on every shell; only the cuts `lc`, `uc` and the retained starts of the shells `1 ≤ r ≤ 11` differ.
* From shell `12` the retained (safe) starts, the designated block `jb` and the window interval `[aF, bF)` of the two packages are identical (Paper proof of the identification;
  Lean states `=ᵐ` and `∀ᵐ`). B stitches *all* starts and pays unit charge for the `r + 2K_r + 1` excluded starts of each shell; A scores retained prefixes only.
* The finite prefix `1 ≤ r ≤ 11` is irrelevant to every almost-sure limit, including `concrete_real_prefix_average`, but a statement about a specific finite initial segment of the stitched process
  has to use B's `Kc`, not A's `K_r`.
* B's global almost-sure limit does not by conditioning give A's failure bound for every frozen past, and the product formula `condExp_Zt` is specific to the linear phase.

## 8. Strongest remaining objection

`concrete_real_prefix_average` is a theorem for one explicit random series (single base, single frequency `h = −1`, single definitional label `D0`, uniform auxiliary law).
It is not a theorem for all frequencies or bases, not full normality, and says nothing about the selection of a computable constant; those remain paper proofs
(Package A/C) and open items. Cross-model review is not independent human peer review.
