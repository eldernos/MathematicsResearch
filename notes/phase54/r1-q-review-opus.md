# Phase 54 R1-Q-Opus — Adversarial review of W1-Q

**Object of review.** [W1-Q note](w1-q-quadratic-sol.md) and [verifier](../../scripts/phase54_w1_q_sol.py), uncommitted working-tree state on `research/phase-54-arithmetic-certificate-search` (base `7e0812e`). The verifier SHA-256 is `8426bb69…274c9c`.

**Status of this review.** This is a cross-provider AI review (Claude Opus 5.5 auditing a lane written by another model). It is **not** independent human peer review, and it does not change any evidence label or benchmark status. No repository file other than this one was edited. No commit, push, `lake build` or Hail run was performed.

## Verdict

**Accept with minor fixes. One Major scope fix is required before merge.**

I found no mathematical error. I re-derived every row inequality, error enclosure, transfer and asymptotic argument in §§1–3 by hand. Two independent finite checks of my own agree with the certificates: a float64 re-implementation of inequality (2) on a 32× finer mesh, and an exhaustive product-cell count for the sector covers. Each exact verifier enclosure lies above the corresponding float value, and the critical sector is the same in both. The approximate-domination argument for 2283/2000 is correct as a paper statement.

The Major finding is about scope. The 18-row "Lean handoff" is not in the format of the existing Lean carrier theorem, and its margin does not survive that theorem's 1/256 mesh error budget (see §4). The note should say so explicitly.

## 1. Findings

### Critical

None.

### Major

**MJ-1. The "compact Lean handoff" is not compatible with the existing Lean carrier as it stands** (note lines 8, 166–168). The note says the 18 rows exclude squared mass ≤ 2283/2000 "under the current Lean carrier theorem's approximate-domination hypothesis". That is true **of the hypothesis** `hDom` of `atomic_approx_dominating_111` (see §4). However, the certificate cannot be supplied to the existing Lean machinery, and the text only says "candidate for extending". Concretely:

1. `QuadraticRow` has only caps, quadrant secants (factor 1415/1000) and lower projections. The compact rows also use kind 4 (quadratic tangents for non-even modes: 14 terms) and kind 5 (half-plane multipliers: 11 terms). Neither has a Lean counterpart or soundness lemma.
2. Lean `WaveTerm` phases are multiples of π/8 (`trigMesh` offset `128·h` at resolution π/1024). Of the compact lower-projection angles, 94 are odd multiples of π/16 and cannot be represented.
3. The Lean sector selection is hard-wired to quadrants of the mode-1 and mode-2 coefficients (`compactIndex (compactQuadrant (Z 8)) (compactQuadrant (Z 16)) : Fin 7`). The compact cover uses octant and quarter sectors such as (20,8), (52,8) and (36,8), which are not aligned with quadrants, through **three** modes.
4. `compactColumn_le_bound` hard-codes `111/100` and `Fin 7`.
5. **Mesh.** Lean samples at 1/256 with interpolation error `10f²/(128·256²)`. I patched only the interpolation term of the verifier's enclosure to simulate coarser meshes. The worst compact bound becomes **+264** millionths at the 1/512 budget and **+2602** millionths at the 1/256 budget, against −321 at 1/1024. A Lean port therefore needs a 1/1024 mesh (four times the existing `decide +kernel` sample load per row) or a sharper interpolation enclosure.

*Required fix:* in §4 of the note, replace "Lean handoff" with wording such as "compact certificate for a future Lean extension". List items 1–5 as the required extensions. Item 5 matters most, because the existing mesh provably cannot certify these rows.

### Minor

**MN-1. "Independently replays the Phase 52 exclusion at β₂ > 5743/5000"** (line 20). Phase 52 published 2297/2000, which is the d = 297/2000 row, reproduced at −1302. The value 5743/5000 does not appear in any Phase 52 or Phase 53 note. It is a new, slightly stronger margin, −880 at d = 743/5000, obtained from the same 85 legacy rows. The new margin is valid, since the verifier reproduces it exactly and my float re-derivation gives −1530. Reword it as a strengthening from the Phase 52 rows, not as a replay.

**MN-2. The BA-237 "multiplicity 126 by construction" is not checked by this verifier** (line 145). `binary_controls` finds "the first pulse" heuristically, as `start+5` where `start` is the first annulus index whose eight neighbouring columns are ordinary. It then checks only that the genuine fiber at that point has size below 126 (it is 4). The synthetic multiplicity and the identification of this index with the pulse are inherited from the Phase 53 verifier. That verifier reconstructed all 1024 peaks of height 126 and found a genuine maximum of 12. Cite Phase 53 for the 126, or reconstruct the synthetic column at the chosen index.

**MN-3. The identity checks for (5) do not discriminate, and the localization claim has no finite exercise.** Equation (5) is an algebraic identity, and I re-derived it. It holds for every bit set, so the 36 checks cannot fail for split bits or BA-237. Only the carry-magnitude, synthetic-carry and fiber-size assertions discriminate. The conditional localization "T*₂ₖ > 2 at an even cut one or two places before each intermediate centre" is a short paper argument. I verified it: rⱼ/4 > 6 and the linear tail is at least −max(0,−B) ≥ −4. It is not exercised anywhere. Say this in the Controls paragraph.

**MN-4. Evidence label of the additive-basis corollary** (line 76). It depends on the β₂ > 1163/1000 certificate. Label it "**Paper proof with Finite certificate**" to match §1 and §4.

**MN-5. "Add at most k/N mass at those points"** (line 76). The argument is correct only if the mass is added on the **convolution** side: ν_N = μ_N∗μ_N + η_N with η_N ≥ 0 and ‖η_N‖ ≤ k/(2N) → 0. It is not added to μ_N. One clause would remove the ambiguity.

### Nit

- **NT-1.** `binary_controls` prints the literal string `two-cut=36`. The count is correct (4 orientations × 3 cuts × 3 models), but it is not computed.
- **NT-2.** Line 31 gives (2,3,2) increments of "400, 206, 1082". The verifier's ceiling-rounded `legacy_parts` gives 401, 207, 1082, and the bound itself rises by 1689. State the rounding convention or quote the verifier's values. The (2,2,3,3) figures 401, 147, 1140 reproduce exactly.
- **NT-3.** Line 31 says "positive bounds identify failed exclusions". At d = 3/20, my float re-derivation gives a *negative* value for row (2,2,2,3). Its +323 is the cost of the enclosure, while (2,3,2) and (2,2,3,3) are positive even in float. Call these "failed certificate rows" rather than genuine failures.
- **NT-4.** Line 115, "For maximum at most 17/20, multiply total by maximum…", is a redundant alternative: the maximum is below (2−√2)·c < 0.96, and the bound 1 + (7/10)² < 3/2 already suffices. Consider deleting it.
- **NT-5.** The `#L2508` anchor lands on the docstring of `atomic_approx_dominating_111`. That is acceptable, but a declaration-name link is more stable.

## 2. Re-derivation of the mathematics

### §1 Strict sector bounds (**Paper proof with Finite certificate**: confirmed)

- **Row inequality (2).** Write w = −(the verifier's "difference" polynomial). This is an even cosine polynomial, and |x−y| ≤ min(t, 2−t) for x, y ∈ [0,1]. Shell bounds a_j ≥ sup over [0, j/H] of (−w) give w(x−y) + a(x+y) ≥ 0. Either adjacent shell may be chosen at a common endpoint, and the verifier's `b` takes the maximum over both closed sub-intervals. Then ∫a dσ = (1/H)Σa_j, and ∫(V+a) dρ ≤ δ·max(0, sup(V+a)) ≤ d·max(0, ·) for 0 ≤ δ ≤ d. The code computes exactly `constant + sum(a)/H + d·max(0, b)`.
- **Term-by-term validity.** σ̂(f) = e^{iπf/8}·8 sin(πf/8)/(πf), so the code's `phase = 4f + 32·((f//8) mod 2)` (in units of π/32) and `sine = |cos(π(16−4f)/32)|` are right. I checked each estimate.
  - Cap: |ρ̂| ≤ δ.
  - Secant: inside a closed sector of half-width h·π/32 with h < 16, |ρ̂| ≤ sec(hπ/32)·Re(e^{−ic}ρ̂). For even modes σ̂(8k) = 0 exactly.
  - Half-plane: |h − c| = 16 − half forces Re(e^{−ih}ρ̂) ≥ 0 on the sector, so adding it to the right-hand side is valid. The wrap-around values 36 and 68 are handled by periodicity.
  - Lower projection: |h| ≤ 12 gives cos ≥ cos(3π/8) > 0, so replacing s by lo is valid. The sign in `point(f, phase−h, −w)` matches φ = θ − hπ/32.
  - Quadratic tangent: hi + d²/(2·lo) ≥ s + d²/(2s).
  - Jensen (1): (1 − δ/d)z + ∫(z + d e^{iπft}) dρ/d = z + ρ̂, followed by the triangle inequality. This needs ρ ≥ 0 and is used only in the true-domination hybrid. The code verifies `kind != 6` for the compact rows.
- **Jensen enclosure.** The triangle inequality gives |z + d e^{iψ}| − s ≤ |s₋e^{iθ} + d e^{iψ}| − s₋. The code uses the larger quantity (isqrt + 1)/P + (hi − lo) − lo with a ceiling, which is valid and conservative. Between mesh points, the second derivative of the complex chord has norm d(πF/4)², the norm is convex, and the result is divided by d. That gives an error ≤ π²F²/(128·1024²) ≤ `interpolation(F)`.
- **Trigonometry.** Machin brackets are checked. In the Taylor recurrence the argument error is ≤ about 1 unit at 10⁻¹², the tail (8/5)²⁴/24! < 10⁻¹², and the floor errors are damped by a factor ≤ 0.214 after the first step. My crude total is under 20 units, against `TRIG_ERROR = 100`. The coefficient-rounding, sample, phase-grouping and interval-midpoint error terms are all present and correctly signed.
- **Cover and compactness.** Elementary arcs [j, j+1] are covered by closed sectors, so a boundary ray lies in any adjacent sector, and a zero coefficient lies in every sector. The prefix-tree checker rejects both empty groups and overlapping interiors, and I re-verified it by exhaustive count (§3). The Abel density is feasible with squared mass 4/π. Weak-* compactness on [0,1] together with the product approximation of h(x+y) gives a minimizer. Excluding the **closed** condition μ([0,1])² ≤ 1 + d therefore gives β₂ > 1 + d strictly. There is no gap for atomic measures, for zero tail (δ = 0), or for mass on (1, 2].

### Transfers

- **Binary digits (External input: Ridout).** Put atoms of weight 1/√(2N) at i/N (κ = 2). The convolution then has mass ≥ (v−u)/N − o(1) on dyadic intervals. Portmanteau on closed intervals gives μ∗μ ≥ σ, so μ([0,1])² = lim C²/(2N) ≥ β₂ and liminf C/√N ≥ √(2β₂) > √(1163/500) > 1.52512, as checked in the script. The Ridout statement as used (S-unit denominators, exponent 1+ε) is correct, and the label is correct.
- **Additive 2-bases.** The conventions match [the candidate paper](../../papers/candidate-q-additive-bases-v1/paper.tex): A ⊂ ℤ≥0, 2A ⊇ [0,n], and k counts 0. Discarding elements above n is harmless. Atoms at (a + 1/4)/N give midpoints (j + 1/2)/N. Off-diagonal representations carry mass ≥ 1/N, and at most k purely diagonal midpoints need an added mass of 1/(2N) each (see MN-5). The squared mass k²/(2N) tends to 1/(2τ), so τ ≤ 1/(2β₂) < 500/1163 = 0.42992… < 0.43. The number 1/(2β₂) is stated correctly as a non-strict bound for the limsup, followed by strict comparisons.

### §2 Binary saturation (**Conditional, Paper proof**: confirmed)

- **Inequality (4), with no ε loss.** D(D−1) ≤ 3Λ(2N): for each s, the c_s ordered pairs from S_h give ≥ max(c_s, 3) distinct ordered representations of s, so c_s ≤ 3(r_s − 2). Hence D ≤ 3√Λ(2N) once Λ(2N) ≥ 1. The intermediate absolute defect is ≥ (2/5)N/m_N = N^{3/4}/(40√D). Combining the two gives Λ(2N)^{5/4} ≥ N^{3/4}/(40√3), so (4) holds exactly, with no logarithm and no hidden subsequence beyond the infinitely many good N.
- **The (3) energy split.**
  - Pairwise fiber intersections are ≤ D (by reflection).
  - Bonferroni with M = ⌈3S/m⌉ and 4m² > 9SD gives fewer than 3S/m high centres.
  - Their total is ≤ S + 9S²/(512√N), so the total over √N is ≤ c + 9c²/512 < 1.645 < 17/10, with c = √(8/π) < 8/5.
  - The uniform maximum is ≤ (2 − √2)c < 0.96. A convex maximum then gives a high-column energy ≤ 1.49N < 3N/2.
  - Parseval: ‖F(z)²‖₁ = F(t²) ~ (1−t)^{−1/2}, the L¹ norm of 2z/(1−z) is O(log), and ‖·‖₂ ≥ ‖·‖₁. This gives an Abel liminf ≥ 2, and hence infinitely many cuts with squared tail ≥ 19N/10.
  - Columns with r ≤ K contribute ≤ max(2, K−2)Λ = o(N).
  - The Abel profile moments are √(2/(k+1)), and S(N)/√N → √(8/π).

  All of these steps are correct.
- **(5) and localization.** I re-derived (5) symbolically, including the old-old/new split and X_{m,n}. The relation T*ₙ − Uₙ = −2ⁿP(y) and the clean-cut constraint are correct. The localization (K ≥ 24, |B| ≤ 4, at most two centres per even cut, ≥ √N/(1280D) cuts) is correct (see MN-3).
- **Controls.** For split bits through 4ʲ − 1, the cross pairs give 2(2ʲ−1)² and the even side gives (2ʲ−1)², since the maximum even-only sum is 2(4ʲ−1)/3 < 4ʲ − 1. That is a linear surplus, so saturation fails. Also y ≥ 3/4, which exceeds all four roots (0.382, 0.414, 0.586, 0.618). BA-237: the synthetic carry at 128 is not 2 and the genuine fiber is 4 ≪ 126 (see MN-2). Neither control contradicts the conditional statement: split bits violate the hypothesis, and BA-237's columns are not genuine convolutions.

### §3 Balanced ternary (**Paper proof**: confirmed, including sharpness)

- a = tⱼ + 3^g tᵢ + 3^{g+1}A_{i−1}, so a² ≡ 1 + 2tᵢtⱼ3^g (mod 3^{g+1}) because 2g ≥ g + 1. Also U − a² = B3ʲa + C3^{2j} with j ≥ g + 1. Hence v₃(Q_n) = 2v, v₃(U−1) = g, and the residue is 2 for equal signs and 1 for opposite signs.
- Sharpness: (3^g ± 1)² ≡ 1 (mod 3^g), and the two prefixes realize the two sign relations. The parity claims are correct.
- I verified the "Gray rule" equivalence independently. Writing x in ordinary ternary by borrowing from balanced digits, cₙ = tₙ − βₙ (mod 3), where βₙ = 1 exactly when the next nonzero balanced digit is −1. So cₙ = 1 exactly when tₙ ≠ 0 and the next nonzero digit has the same sign.
- The finite witnesses √2: (1,2,+1) and φ: (1,3,−1) agree with a hand computation. A₁ = 4 and A₂ = 13 for √2. A₁ = 5, A₂ = 15 and A₃ = 44 for φ.
- The Open items are correctly labeled.

## 3. Verification replay receipt

Host: Windows 11 AMD64, CPython 3.13.13 (Anaconda). Commands run from the repository root:

```text
python -I -B scripts/phase54_w1_q_sol.py      -> exit 0, stderr 0 bytes, 13.6 s
python -I -B -O scripts/phase54_w1_q_sol.py   -> exit 0, stderr 0 bytes, 14.6 s
```

- Verifier SHA-256: `8426bb69a2fb483481a89ba6c534ce6fb09b73c01744a5a074265e279a274c9c`. **Matches.**
- Stdout in both modes: 777 bytes, 10 LF, 0 CR, byte-identical (`cmp`). SHA-256 `d5ffa695da884127c3e970ef35c24ffa91d488bcd7b89a5a65498c36ddb1de65`. **Matches.**
- Phase 52 input, LF-normalized: `678a3909a421fbeaf5421481ff74744437e0e241d7cfff1dffa43eb74002a45b`. **Matches.** The file is clean in git and was last changed in `e885d65`.
- Printed results: legacy −1302 / −880 / +808 / +5027, with the pinned positive rows. Hybrid at d = 163/1000: 139 rows, 95 new, depth 4, −151. Ablation: −151 (Jensen) and +64588 (tangent). Compact at d = 283/2000: 18 rows, depth 3, −321, approximate −318. Ternary: 340 and 355 true pairs, 249 synthetic pairs per polynomial.

**Independent AST audit**, using my own walker rather than the embedded one:

- no `float` or `complex` literals, no `ast.Div`, no `ast.Assert`;
- no negative-exponent `**`, and no `float`, `complex`, `round`, `eval` or `exec` names;
- imports are exactly `ast`, `sys`, `fractions.Fraction`, `functools.cache`, `hashlib.sha256`, `math.{factorial, isqrt}` and `pathlib.Path`;
- there is no `__debug__` dependence, which is consistent with identical `-O` output;
- every `require` raises on failure, so no row or sector is silently skipped. The hybrid keeps only legacy rows below −1/1000, and the cover is then re-checked on the retained set.

**Independent numerical cross-check** (float64; my own implementation of (2) from the note's mathematics; mesh 1/32768; no error terms). Only the row literals were read from the verifier, through `ast.literal_eval`.

| Family | Float maximum (millionths) | Exact enclosure | Consistent |
|---|---|---|---|
| 95 strong rows, d = 163/1000, H = 8 | −771.1, same critical sector | −151 | yes |
| 44 retained legacy rows, same d | −1454.2 | below −1000 | yes |
| 18 compact rows, d = 283/2000 | −516.1 | −321 | yes |
| Compact rows at d′ = d + 10⁻⁶, plus 10⁻⁶ | −513.2 | −318 | yes |
| Jensen ablation (Jensen / tangent) | −771 / +63967 | −151 / +64588 | yes |
| Legacy rows at d = 297/2000, 743/5000, 149/1000, 3/20 | −1952, −1530, +157, +4375 | −1302, −880, +808, +5027 | yes |

Float slack thresholds: the strong family first exceeds 0 near d ≈ 0.1634, and the compact family near d ≈ 0.1417. The certified values are therefore thin but genuine margins.

**Independent cover check.** I counted exhaustively how many rows contain each product cell of 64 elementary arcs per mode. For the compact family (64³ cells) the minimum and maximum count are both 1. For the 139-row hybrid (64⁴ cells) they are both 1. Both families are exact partitions, which agrees with the verifier's prefix-tree checker.

## 4. Lean-compatibility check

The declaration is `theorem atomic_approx_dominating_111` in `NormalityChecker/ClassicalDigitObstructions.lean`, from about line 2508. Its hypothesis is: for every continuous f : ℝ → ℝ with 0 ≤ f ≤ 10⁹ and Lipschitz constant ≤ 10⁹,

```text
∫₀¹ f ≤ Σᵢ Σⱼ wᵢ wⱼ f(xᵢ + xⱼ) + 10⁻⁶
```

for a finite nonnegative atomic μ on [0,1].

**Paper-level compatibility: confirmed.** Write ρ = μ∗μ − σ (signed) and δ = M − 1.

- The test 1 − Re(ū e^{iπft}) with |u| = 1 has values in [0,2] and Lipschitz constant ≤ 48π/4 < 38. It gives |ρ̂(f)| ≤ δ + ε for every f, even or not, because the argument never uses ∫₀¹ e^{iπft} dt. This bounds the caps and the tangent's |ρ̂|² term at d′.
- The secant, half-plane and lower-projection estimates are linear in ρ and need no positivity. For even modes ν̂ = ρ̂ exactly.
- The test b − a − V, clamped to [0,2], is nonnegative because the verifier's b is an upper enclosure of sup(V + a). Its amplitude and Lipschitz constant are ≪ 10⁹ (at most 22 terms, f ≤ 48, residual weights ≤ √2). It gives ∫(V+a) dρ ≤ bδ + ε ≤ d′b + ε.
- No Jensen term occurs (verified).
- The verifier's `stronger_bound(·, d+ε, 1, 1000) + ε = −318` millionths therefore excludes M ≤ 2283/2000 under `hDom`.

**Kernel-level compatibility: no** (MJ-1). The existing theorem is a closed statement about seven hard-coded quadrant rows at 111/100. The new rows need new term kinds (tangent, half-plane), finer phases (π/32), new sector machinery (three modes, non-quadrant arcs, the 64-cell cover) and a 1/1024 mesh. At 1/256 the margin becomes +2602 millionths. So 2283/2000 is **Paper proof with Finite certificate** only. Nothing in this lane is Kernel-verified or a Lean-supported paper proof, and the note correctly makes no such claim.

## 5. Evidence-label summary

| Claim | Label in note | Reviewer assessment |
|---|---|---|
| β₂ > 1163/1000 (139 rows) | Paper proof with Finite certificate | Correct |
| β₂ > 2283/2000 (18 rows; exact and approximate hypotheses) | Paper proof with Finite certificate; "Lean handoff" | Correct, but narrow "Lean handoff" (MJ-1) |
| β₂ > 5743/5000 from legacy rows | "replays Phase 52" | Valid; reword as a new margin (MN-1) |
| liminf C_d/√N ≥ √(2β₂) > 1.52512 | Paper proof with External input (Ridout) | Correct |
| limsup n₂(k)/k² ≤ 1/(2β₂) < 500/1163 | Paper proof | Add "with Finite certificate" (MN-4) |
| Equations (3)–(4), Λ(2N) ≫ N^{3/5} | Conditional, Paper proof | Correct; no ε loss |
| Identity (5) and clean-cut constraint | Paper proof | Correct |
| Even-cut norm localization | Conditional | Correct; not finitely exercised (MN-3) |
| Ternary (6) and sharpness | Paper proof | Correct |
| First equal-sign pairs; 340, 355 and 249 pair checks | Finite certificate | Correct (finite measurements only) |
| Infinite equal-sign recurrence, exponent above 3/5, strictness of √(8/π) | Open | Correct |

No benchmark status should change on the basis of this lane or this review.
