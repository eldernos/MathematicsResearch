# Phase 65 Wave III sharp parity verification

**Evidence label** · Kernel-verified

Both Stage A and Stage B compile in [Phase65SharpParity.lean](../../NormalityChecker/Phase65SharpParity.lean). The public interface uses the Phase 64 map, parity contrast, and interval discrepancy bound. The [Wave I proof](w1-w-sharp-parity-opus.md) gives the mathematical context and the [Wave I recheck](r1-w-recheck-astra.md) records the internal audit of the blueprint.

## Results

- **Stage A.** For an even base *b* = 2*m* ≥ 4, an invariant measure with parity *P* + δ above the threshold has positive excess η. Theorems `excess_pos_and_lower` and `excess_lower_tilde` give δ ≤ Φ(η) and δ ≤ Φ̃(η), respectively. The second proof counts interior odd and even slacks, telescopes one recurrence with all even-digit tail contributions, and uses the scaled series identity to bound their weighted sum. The module proves exact closed formulas on the reciprocal-power intervals, continuity on the nonnegative reals, and strict monotonicity on the stated intervals. It also evaluates Ψ at *b*⁻².
- **Stage B.** The Appendix D proof uses a finite sum of clamped branch evaluations to implement the transfer on continuous functions on [0, 1]. It verifies W1–W6, the matching branch values, and the sup-distance contraction factor 2/*b*. The state space is a nonempty closed subtype and the branch identity determines its unique Banach fixed point. The Stieltjes probability in `exists_appendixD_measure` is atomless, gives [0, 1) mass one, is invariant under the fractional-part map, has exact parity *P* + Ψ(*t*), and obeys the discrepancy bound (*P* + Ψ(*t*))/*b* + *t*. Its range of parameters includes both *t* = 0 and *t* = *b*⁻². The half-open tail preimage and its disjoint decomposition are public theorems.
- **Optimal excess.** The definition `eta` takes the infimum of admissible excess bounds, and `comparisonInverse` inverts each comparison on [0, *b*⁻²] over the range used in the proof. Theorem `inverse_sandwich` gives Φ⁻¹(δ) ≤ Φ̃⁻¹(δ) ≤ η(δ) ≤ Ψ⁻¹(δ) for 0 < δ ≤ Ψ(*b*⁻²). Theorems `sharp_parity_law`, `eta_zero`, and `eta_right_derivative` establish the right-hand limit 1/(*bm*) = 1/(2*m*²), the value η(0) = 0, and right derivative zero.

Cross-model review is internal AI review. Independent human peer review is a separate process. This result changes zero classical-constant benchmark statuses.

## Hail verification

The target was built in `/home/eldernos/phase38-full-gate` at base `250deacac3e2a771e6ea40e00ef4a8fb92737f57` on branch `research/phase-65-classical-repetitions` locally. The tracked Hail tree passed `git diff --quiet HEAD` before the build. The local and Hail source files had the same SHA-256, `0537fe3bdfc3d0486ddeb8df1ad27c32d10bea729998816f44ecf3acabeaac5f`. The source and built `.olean` are in the Hail checkout for the Wave III auditor.

| Gate | Wall time | Exit |
| --- | ---: | ---: |
| `lake build NormalityChecker.Phase65SharpParity` | 15.97 s | 0 |
| `lake env leanchecker NormalityChecker.Phase65SharpParity` | 6.38 s | 0 |
| `lake env lean AuditPhase65.lean` | 2.39 s | 0 |

The final build and audit emitted zero warnings and zero errors. The source passed checks for UTF-8 without BOM, zero CR bytes, and forbidden proof-escape tokens. The audit enumerated the imported namespace, matched every source declaration, and ran `#check` and `#print axioms` on all 42 exported definitions and theorems, including four generated equations. The axiom union was `{propext, Classical.choice, Quot.sound}`.

### Build and standalone replay transcript

The two `time -p` reports are shown next to their respective commands. The SSH runner collected standard output and standard error separately.

```text
Hail directory /home/eldernos/phase38-full-gate
Hail base 250deacac3e2a771e6ea40e00ef4a8fb92737f57
Pinned mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
0537fe3bdfc3d0486ddeb8df1ad27c32d10bea729998816f44ecf3acabeaac5f  NormalityChecker/Phase65SharpParity.lean
UTF-8, LF, no BOM. 94261 bytes, 1942 lines. Forbidden-token check passed.

$ time -p lake build NormalityChecker.Phase65SharpParity
✔ [4558/4559] Built NormalityChecker.Phase65SharpParity (14s)
Build completed successfully (4559 jobs).
real 15.97
user 40.60
sys 1.63
Exit 0

$ time -p lake env leanchecker NormalityChecker.Phase65SharpParity
real 6.38
user 2.79
sys 3.62
Exit 0
```

### Exported signatures and axiom transcript

```text
$ lake env lean Exports.lean
38 source declarations; 42 exported definitions and theorems.
Additional exported declarations: NormalityChecker.Phase65SharpParity.Phi.eq_1, NormalityChecker.Phase65SharpParity.PhiTilde.eq_1, NormalityChecker.Phase65SharpParity.Psi.eq_1, NormalityChecker.Phase65SharpParity.S.eq_1

$ time -p lake env lean AuditPhase65.lean
NormalityChecker.Phase65SharpParity.Phi (b : ℝ) (m : ℕ) (t : ℝ) : ℝ
'NormalityChecker.Phase65SharpParity.Phi' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.Phi.eq_1 (b : ℝ) (m : ℕ) (t : ℝ) :
  NormalityChecker.Phase65SharpParity.Phi b m t = b * (↑m - 1) * t + b * ↑m * NormalityChecker.Phase65SharpParity.S b t
'NormalityChecker.Phase65SharpParity.Phi.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.PhiTilde (b : ℝ) (m : ℕ) (t : ℝ) : ℝ
'NormalityChecker.Phase65SharpParity.PhiTilde' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.PhiTilde.eq_1 (b : ℝ) (m : ℕ) (t : ℝ) :
  NormalityChecker.Phase65SharpParity.PhiTilde b m t =
    b * (↑m - 1) * t + (b + ↑m - 1) * NormalityChecker.Phase65SharpParity.S b (b * ↑m * t / (b + ↑m - 1))
'NormalityChecker.Phase65SharpParity.PhiTilde.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.PhiTilde_continuousOn {b : ℝ} (hb : 1 < b) {m : ℕ} (hm : 1 ≤ m) :
  ContinuousOn (NormalityChecker.Phase65SharpParity.PhiTilde b m) (Set.Ici 0)
'NormalityChecker.Phase65SharpParity.PhiTilde_continuousOn' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.PhiTilde_le_Phi {b t : ℝ} {m : ℕ} (hb : 1 < b) (hm : 1 ≤ m) (ht : 0 ≤ t) :
  NormalityChecker.Phase65SharpParity.PhiTilde b m t ≤ NormalityChecker.Phase65SharpParity.Phi b m t
'NormalityChecker.Phase65SharpParity.PhiTilde_le_Phi' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.PhiTilde_strictMonoOn {b : ℝ} {m : ℕ} (hb : 1 < b) (hm : 2 ≤ m) :
  StrictMonoOn (NormalityChecker.Phase65SharpParity.PhiTilde b m) (Set.Ici 0)
'NormalityChecker.Phase65SharpParity.PhiTilde_strictMonoOn' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.PhiTilde_zero {b : ℝ} (hb : 1 < b) (m : ℕ) :
  NormalityChecker.Phase65SharpParity.PhiTilde b m 0 = 0
'NormalityChecker.Phase65SharpParity.PhiTilde_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.Phi_continuousOn {b : ℝ} (hb : 1 < b) (m : ℕ) :
  ContinuousOn (NormalityChecker.Phase65SharpParity.Phi b m) (Set.Ici 0)
'NormalityChecker.Phase65SharpParity.Phi_continuousOn' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.Phi_eq_linear {b t : ℝ} {m : ℕ} (hb : 1 < b) (K : ℕ) (hl : b⁻¹ ^ (K + 2) ≤ t)
  (hu : t ≤ b⁻¹ ^ (K + 1)) :
  NormalityChecker.Phase65SharpParity.Phi b m t = (b * (↑m - 1) + b * ↑m * ↑K) * t + b * ↑m / (b ^ (K + 1) * (b - 1))
'NormalityChecker.Phase65SharpParity.Phi_eq_linear' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.Phi_strictMonoOn {b : ℝ} {m : ℕ} (hb : 1 < b) (hm : 2 ≤ m) :
  StrictMonoOn (NormalityChecker.Phase65SharpParity.Phi b m) (Set.Ici 0)
'NormalityChecker.Phase65SharpParity.Phi_strictMonoOn' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.Phi_zero {b : ℝ} (hb : 1 < b) (m : ℕ) :
  NormalityChecker.Phase65SharpParity.Phi b m 0 = 0
'NormalityChecker.Phase65SharpParity.Phi_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.Psi (b : ℝ) (m : ℕ) (t : ℝ) : ℝ
'NormalityChecker.Phase65SharpParity.Psi' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.Psi.eq_1 (b : ℝ) (m : ℕ) (t : ℝ) :
  NormalityChecker.Phase65SharpParity.Psi b m t = b * ↑m * NormalityChecker.Phase65SharpParity.S b t - b * t
'NormalityChecker.Phase65SharpParity.Psi.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.Psi_continuousOn {b : ℝ} (hb : 1 < b) (m : ℕ) :
  ContinuousOn (NormalityChecker.Phase65SharpParity.Psi b m) (Set.Ici 0)
'NormalityChecker.Phase65SharpParity.Psi_continuousOn' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.Psi_eq_linear {b t : ℝ} {m : ℕ} (hb : 1 < b) (K : ℕ) (hl : b⁻¹ ^ (K + 2) ≤ t)
  (hu : t ≤ b⁻¹ ^ (K + 1)) :
  NormalityChecker.Phase65SharpParity.Psi b m t = (b * ↑m * ↑K - b) * t + b * ↑m / (b ^ (K + 1) * (b - 1))
'NormalityChecker.Phase65SharpParity.Psi_eq_linear' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.Psi_le_PhiTilde {b t : ℝ} {m : ℕ} (hb : 1 < b) (hm : 1 ≤ m) (ht : 0 ≤ t) :
  NormalityChecker.Phase65SharpParity.Psi b m t ≤ NormalityChecker.Phase65SharpParity.PhiTilde b m t
'NormalityChecker.Phase65SharpParity.Psi_le_PhiTilde' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.Psi_strictMonoOn {b : ℝ} {m : ℕ} (hb : 1 < b) (hm : 2 ≤ m) :
  StrictMonoOn (NormalityChecker.Phase65SharpParity.Psi b m) (Set.Icc 0 (b⁻¹ ^ 2))
'NormalityChecker.Phase65SharpParity.Psi_strictMonoOn' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.Psi_top {m : ℕ} (hm : 2 ≤ m) :
  NormalityChecker.Phase65SharpParity.Psi (2 * ↑m) m ((2 * ↑m)⁻¹ ^ 2) =
    (2 * ↑m ^ 2 - 2 * ↑m + 1) / (2 * ↑m * (2 * ↑m - 1))
'NormalityChecker.Phase65SharpParity.Psi_top' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.Psi_zero {b : ℝ} (hb : 1 < b) (m : ℕ) :
  NormalityChecker.Phase65SharpParity.Psi b m 0 = 0
'NormalityChecker.Phase65SharpParity.Psi_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.S (b t : ℝ) : ℝ
'NormalityChecker.Phase65SharpParity.S' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.S.eq_1 (b t : ℝ) :
  NormalityChecker.Phase65SharpParity.S b t = ∑' (n : ℕ), min (b⁻¹ ^ (n + 2)) t
'NormalityChecker.Phase65SharpParity.S.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.S_continuousOn {b : ℝ} (hb : 1 < b) :
  ContinuousOn (NormalityChecker.Phase65SharpParity.S b) (Set.Ici 0)
'NormalityChecker.Phase65SharpParity.S_continuousOn' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.S_eq_linear {b t : ℝ} (hb : 1 < b) (K : ℕ) (hl : b⁻¹ ^ (K + 2) ≤ t)
  (hu : t ≤ b⁻¹ ^ (K + 1)) : NormalityChecker.Phase65SharpParity.S b t = ↑K * t + 1 / (b ^ (K + 1) * (b - 1))
'NormalityChecker.Phase65SharpParity.S_eq_linear' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.S_eq_partial {b t : ℝ} (hb : 1 < b) (N : ℕ) (hN : b⁻¹ ^ (N + 2) ≤ t) :
  NormalityChecker.Phase65SharpParity.S b t = ∑ n ∈ Finset.range N, min (b⁻¹ ^ (n + 2)) t + 1 / (b ^ (N + 1) * (b - 1))
'NormalityChecker.Phase65SharpParity.S_eq_partial' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.S_log_bounds {b t : ℝ} (hb : 2 ≤ b) (ht : 0 < t) (htop : t ≤ b⁻¹ ^ 2) :
  (Real.logb b (1 / t) - 2) * t ≤ NormalityChecker.Phase65SharpParity.S b t ∧
    NormalityChecker.Phase65SharpParity.S b t ≤ (Real.logb b (1 / t) + 1) * t
'NormalityChecker.Phase65SharpParity.S_log_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.S_monotoneOn {b : ℝ} (hb : 1 < b) :
  MonotoneOn (NormalityChecker.Phase65SharpParity.S b) (Set.Ici 0)
'NormalityChecker.Phase65SharpParity.S_monotoneOn' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.S_strictMonoOn {b : ℝ} (hb : 1 < b) :
  StrictMonoOn (NormalityChecker.Phase65SharpParity.S b) (Set.Icc 0 (b⁻¹ ^ 2))
'NormalityChecker.Phase65SharpParity.S_strictMonoOn' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.S_zero {b : ℝ} (hb : 1 < b) : NormalityChecker.Phase65SharpParity.S b 0 = 0
'NormalityChecker.Phase65SharpParity.S_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.comparisonInverse (F : ℝ → ℝ) (r δ : ℝ) : ℝ
'NormalityChecker.Phase65SharpParity.comparisonInverse' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.comparisonInverse_spec {F : ℝ → ℝ} {r δ : ℝ} (hr : 0 ≤ r) (hF : F 0 = 0)
  (hc : ContinuousOn F (Set.Icc 0 r)) (hm : StrictMonoOn F (Set.Icc 0 r)) (hδ : δ ∈ Set.Icc 0 (F r)) :
  NormalityChecker.Phase65SharpParity.comparisonInverse F r δ ∈ Set.Icc 0 r ∧
    F (NormalityChecker.Phase65SharpParity.comparisonInverse F r δ) = δ
'NormalityChecker.Phase65SharpParity.comparisonInverse_spec' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.eta (b m : ℕ) (δ : ℝ) : ℝ
'NormalityChecker.Phase65SharpParity.eta' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.eta_right_derivative {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m) :
  HasDerivWithinAt (NormalityChecker.Phase65SharpParity.eta b m) 0 (Set.Ici 0) 0
'NormalityChecker.Phase65SharpParity.eta_right_derivative' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.eta_zero {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m) :
  NormalityChecker.Phase65SharpParity.eta b m 0 = 0
'NormalityChecker.Phase65SharpParity.eta_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.excessSet (b m : ℕ) (δ : ℝ) : Set ℝ
'NormalityChecker.Phase65SharpParity.excessSet' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.excess_lower_tilde {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m)
  (μ : MeasureTheory.Measure ℝ) [MeasureTheory.IsFiniteMeasure μ]
  (hT : MeasureTheory.MeasurePreserving (NormalityChecker.Phase64ParityThreshold.Tb b) μ μ)
  (hunit : μ (Set.Ico 0 1) = 1) {δ η : ℝ}
  (hδ :
    NormalityChecker.Phase64ParityThreshold.parityContrast b μ = NormalityChecker.Phase64ParityThreshold.P_crit m + δ)
  (hD :
    NormalityChecker.Phase64ParityThreshold.HasDiscrepancyBound μ
      (NormalityChecker.Phase64ParityThreshold.parityContrast b μ / ↑b + η)) :
  δ ≤ NormalityChecker.Phase65SharpParity.PhiTilde (↑b) m η
'NormalityChecker.Phase65SharpParity.excess_lower_tilde' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.excess_pos_and_lower {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m)
  (μ : MeasureTheory.Measure ℝ) [MeasureTheory.IsFiniteMeasure μ]
  (hT : MeasureTheory.MeasurePreserving (NormalityChecker.Phase64ParityThreshold.Tb b) μ μ)
  (hunit : μ (Set.Ico 0 1) = 1) {δ η : ℝ} (hδ0 : 0 < δ)
  (hδ :
    NormalityChecker.Phase64ParityThreshold.parityContrast b μ = NormalityChecker.Phase64ParityThreshold.P_crit m + δ)
  (hD :
    NormalityChecker.Phase64ParityThreshold.HasDiscrepancyBound μ
      (NormalityChecker.Phase64ParityThreshold.parityContrast b μ / ↑b + η)) :
  0 < η ∧ δ ≤ NormalityChecker.Phase65SharpParity.Phi (↑b) m η
'NormalityChecker.Phase65SharpParity.excess_pos_and_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.exists_appendixD_measure {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m) {t : ℝ}
  (ht : 0 ≤ t) (htop : t ≤ (↑b)⁻¹ ^ 2) :
  ∃ μ,
    MeasureTheory.IsProbabilityMeasure μ ∧
      MeasureTheory.NoAtoms μ ∧
        μ (Set.Ico 0 1) = 1 ∧
          MeasureTheory.MeasurePreserving (NormalityChecker.Phase64ParityThreshold.Tb b) μ μ ∧
            NormalityChecker.Phase64ParityThreshold.parityContrast b μ =
                NormalityChecker.Phase64ParityThreshold.P_crit m + NormalityChecker.Phase65SharpParity.Psi (↑b) m t ∧
              NormalityChecker.Phase64ParityThreshold.HasDiscrepancyBound μ
                ((NormalityChecker.Phase64ParityThreshold.P_crit m + NormalityChecker.Phase65SharpParity.Psi (↑b) m t) /
                    ↑b +
                  t)
'NormalityChecker.Phase65SharpParity.exists_appendixD_measure' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65SharpParity.inverse_sandwich {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m) {δ : ℝ} (hδ : 0 < δ)
  (hδtop : δ ≤ NormalityChecker.Phase65SharpParity.Psi (↑b) m ((↑b)⁻¹ ^ 2)) :
  have r := (↑b)⁻¹ ^ 2;
  NormalityChecker.Phase65SharpParity.comparisonInverse (NormalityChecker.Phase65SharpParity.Phi (↑b) m) r δ ≤
      NormalityChecker.Phase65SharpParity.comparisonInverse (NormalityChecker.Phase65SharpParity.PhiTilde (↑b) m) r δ ∧
    NormalityChecker.Phase65SharpParity.comparisonInverse (NormalityChecker.Phase65SharpParity.PhiTilde (↑b) m) r δ ≤
        NormalityChecker.Phase65SharpParity.eta b m δ ∧
      NormalityChecker.Phase65SharpParity.eta b m δ ≤
        NormalityChecker.Phase65SharpParity.comparisonInverse (NormalityChecker.Phase65SharpParity.Psi (↑b) m) r δ
'NormalityChecker.Phase65SharpParity.inverse_sandwich' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.preimage_tail {b : ℕ} (hb : 0 < b) {u : ℝ} (hu : u ∈ Set.Icc 0 1) :
  Set.Ico 0 1 ∩ NormalityChecker.Phase64ParityThreshold.Tb b ⁻¹' Set.Ico (1 - u) 1 =
    ⋃ k ∈ Finset.range b, NormalityChecker.Phase64ParityThreshold.seg b k u
'NormalityChecker.Phase65SharpParity.preimage_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.preimage_tail_disjoint {b : ℕ} (hb : 0 < b) {u : ℝ} (hu : u ∈ Set.Icc 0 1) :
  (↑(Finset.range b)).PairwiseDisjoint fun k => NormalityChecker.Phase64ParityThreshold.seg b k u
'NormalityChecker.Phase65SharpParity.preimage_tail_disjoint' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65SharpParity.sharp_parity_law {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m) :
  Filter.Tendsto (fun δ => NormalityChecker.Phase65SharpParity.eta b m δ * Real.logb (↑b) (1 / δ) / δ)
    (nhdsWithin 0 (Set.Ioi 0)) (nhds (1 / (↑b * ↑m)))
'NormalityChecker.Phase65SharpParity.sharp_parity_law' depends on axioms: [propext, Classical.choice, Quot.sound]
real 2.39
user 1.55
sys 1.23
Exit 0. Checked 42 signatures and axiom reports.
Axiom union: Classical.choice, Quot.sound, propext
2f4a8ad912539704c668721585e9ae59c5c07d27c1bde5e57811e065fed9f696  .lake/build/lib/lean/NormalityChecker/Phase65SharpParity.olean
```
