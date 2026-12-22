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
* Nesting `uc r n ≤ lc r (n+8K_r)` (`uc_le_lc`) holds for **all** `r, n` (ℕ-subtraction in `lc`; the case `lc = 0` is checked).

## 4. Public declarations and axioms

All 118 non-internal declarations of `NormalityChecker.Phase84ConcreteMean` (defs, instances, theorems) were audited with
`Lean.collectAxioms` on Hail: every one is ⊆ `{propext, Classical.choice, Quot.sound}`; no `sorryAx`, no `Lean.ofReduceBool`, no custom axiom, no `native_decide`.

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
```

Groups: generic exposure calculus (`coordSigma*`, `indep_coord`, `condExp_coord_step`, `condExp_coord_prod`);
block law (`Blk`, `slotOf`, `unif`, `integral_unif`, `integral_slotOf`); model and truncation (`Om`, `law`, `Gfil`, `Zt`, `theta`, `phiB`, `Zt_eq`, `norm_Zt`, `stronglyMeasurable_Zt`);
geometry (`Bc, lc, uc, kap, jb, aF, bF`, `safe_facts`, `jb_facts`, `aF_facts`, `Jb_mem`, `Jb_unrevealed`, `Jb_slots`);
`hmean` (`ae_condExp_bounds`, `Mfun`, `Mfun_shell_small`, `hmean_concrete`); assembly (`Wtr`, `schedC`, `lc_mono`, `uc_le_lc`, `log_three_shell`, `concrete_prefix_average`);
real series (`D0`, `tauC`, `Ureal`, slot-index injectivity lemmas, `theta_eq_sum`, `Ureal_sub_theta_le`, `Zs_sub_real_le`).

## 5. Build note

Two Mathlib modules are required that were not in the Hail warm cache `~/phase83-hail` when this was checked:
`Mathlib.Probability.Independence.InfinitePi` and `Mathlib.Probability.ConditionalExpectation`. They are part of the pinned Mathlib; the coordinator's `lake build` builds them.
(The receipt compiled them into a private overlay; `~/phase83-hail` was not modified.)

## 6. What is NOT proved — remaining hypotheses (Open / Paper proof)

1. **Transfer from the stitched truncated process to the real series is not available with these cuts.**
   `Zs_sub_real_le` bounds the phase gap by `2π · 3^s/((u+1)3^u)` with `u = uc r s ≈ s − r + K_r`; this is of size `≳ 3^{r−K_r}`, **not** `o(1)`.
   Terms `a_m`, `m ∈ (u, s + K]`, of the label class change the phase of `3^s U` by an `O(1)` amount and are future-dependent. Enlarging `u` to `s + K` would violate `uc ≤ lc(n+8K)` (needs `r ≤ 5K_r` while `4K_r ≤ r`).
   Hence `concrete_prefix_average` is a theorem about `Wtr`, **not** about `phase(−3^n U(D₀))`. Closing this gap needs a new argument (a different exact instantiation or a paper-level transfer), per the note in `docs/phase84-computability.md`.
2. **Single pattern, single frequency, single base.** Only the indicator of label `0`, frequency `−1`, base `3`, `α = 1`. Arbitrary bounded nonconstant patterns need `Phase82ExposureMartingale.norm_avg_phase_le`
   (sampling loss `√((2H+1)/w)`, maximum over `|d| ≤ 2H`), a finite restriction family `Λ` of size `≤ netSize·(2H+1)^w`, and the generalised block bound (B4a): **missing**.
3. **The label dictionary is definitional.** `D0` (slot of label `0` in each full block ∪ first remainder slot of each shell) is the class used; its relation to a labelling `λ(m)` of all odd `m` is not derived here.
4. **No algorithmic content.** The law is the auxiliary uniform law (not a point mass on a chosen candidate); computability of the selector is Package A/C.
5. Not full normality, no statement about other frequencies or bases.

## 7. Strongest objection

`hmean` is discharged, but for a process (`Wtr`) whose observations are truncated at `B + K ≈ s − r + K`, whereas the digit at position `s` of the real series also sees
blocks up to `s + K`. The exposure/nesting structure that makes Azuma work forbids a larger cut, so the almost-sure Weyl average proved here is **not** a theorem about the actual
constant. Any use of `concrete_prefix_average` for a statement about the real series needs the missing transfer in §6.1.
