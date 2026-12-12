# Phase 47 · R1 adversarial review of Wave 1 Lanes A1 and B (Sonnet 5.5)

Base commit `8842c2b25c97c1c841d6f6d3b1a3a407519e8e3a`, branch `research/phase-47-cross-radix-digit-laws`. Reviewed files: `notes/phase47/w1-a1-stoneham-residues-sol.md`, `scripts/phase47_a1_stoneham_residues_sol.py`, `notes/phase47/w1-b-log2-base4-sol.md`, `scripts/phase47_b_log2_base4_sol.py`. No source file was edited.

**This is a cross-provider AI review. It is not independent human peer review, and it does not upgrade any evidence label.** "Verified" below means I re-derived the step by hand or re-computed it exactly in Python.

## Verdicts

| Lane | Verdict | Reason |
| --- | --- | --- |
| A1 | **Accept with minor fixes** | No false theorem or proof step found. One over-reach in the scope of the fixed-suffix obstruction (M-A1-1, midpoint cutoff) and one replay gap (M-A1-2). |
| B | **Accept with minor fixes** | One false displayed identity (M-B1, wrong coefficient). The §4 countermodel survives a line-by-line check. |

No critical findings (`C`) in either lane.

## Script replays

- `python scripts/phase47_a1_stoneham_residues_sol.py` and `python -O …`: exit 0, identical stdout (`cmp`), empty stderr, about 4.6 s. All regression rows and every number quoted in the A1 note (peaks, counts, quarter cutoffs, suffix errors 46/94/38, TV fractions, carries 15214/14961, `v₂` and mod-5 histograms, lift control 15108/9263/`55420155`) match the output.
- `python scripts/phase47_b_log2_base4_sol.py` and `python -O …`: exit 0, identical stdout, empty stderr. Every number quoted in the B §5 list matches (58/58, 59/58, false/missed 3,2/3,3, first 0,2/0,7, 62 parity changes, 78/21/20, the nine floors, splits at 2 and 47, 52 residue hits, 259/53/135, shift 34, 254 order-ceiling agreements).
- AST scan: both scripts contain zero float constants, zero `float()` calls and zero `assert` statements. A1 has no `/` operator at all. B uses `/` only on `Fraction` objects (lines 43, 44, 51, 62, 67, 96, 246, 247). Both scripts signal failure through `RuntimeError` or `SystemExit(message)`, so `-O` cannot disable a check. The claim on A1 line 132 holds.

## Lane A1

### What I verified and could not break

- **Mesh bound (lines 26–34).** Steps of `F = H − j/6` are `+5/6` (digit hit) or `−1/6` (miss), so `|ΔF| ≤ 5/6` for *both* signs. Consecutive mesh points differ by at most `⌈g/m⌉`. The bound `(5/6)⌈g/m⌉ ≤ (5/6)(q/m+1)` is valid at the boundary (`j_m = g`, `j_0 = 0`) and for positive and negative excursions. The two-limit argument and the "excess forces a deficit ≥ 1/5" step are correct.
- **CRT decomposition (lines 40–62).** `A_k ≡ 1 mod 3^e` holds exactly when `e ≤ 4q/5`, i.e. `n ≥ q/5`, and `s_k > q/5` because `6^{q/5} < 3^q`. `P_k = P_{k−1} + 1/D` gives `y_n = {R_n/(q/5) + 2^n/(q3^e)}`, and `A_k − 1 = 5·3^{4q/5}A_{k−1}` gives `z_n ≡ 5R_n + u_n (mod q)`. Both hold for `k ≥ 2`. For `k = 1` there is no `R_n`, but `z_n = u_n` and `y_n = {z_n/q + t_n/3^e}` still holds. The orders of 6 mod `5^a` (`5^{a−1}`) and the `q/5` shift identity `(6^{q/5}−1)t_n/3^e` are correct. The consecutive-level factor `2^{4q}5^{−1}` is correct. The short-block identity `t_{n+m} = 2^m t_n − 3^{e−m}W`, the 3-adic LTE claim `min(a, 1+v₃(m/2))`, the 2-adic and 5-adic statements, and the coprime-period Cartesian-product statement are all correct.
- **Terminal digit-change bound (lines 89–109).** For `d ∈ {0,…,5}` the point `d/5` lies in the closed cylinder of `d^L`, so `|y_n − d/5| ≤ 6^{−L}`. This includes `d = 0` and `d = 5`, where `d/5` is the left or right endpoint. `d/5 ≠ y_n` because `y_n` has reduced denominator exactly `q3^e` (`A_k ≡ 1 mod 3,5`, `2^n` a unit), and both lie on the `1/(q3^e)` grid. Hence `6^L ≤ q3^e < 6^{k+2e/3}`, since `5^k < 6^k` and `27 < 36`. The iteration `2e'+3k > (2e+3k)/3` holds. Clipped runs at both ends are legitimate because a clipped run is still a constant run starting at its start. The chain gives a strict `3^{1+C} > (2(q−u)+3k)/(2(q−v)+3k)`, so the `⌈log₃(1+2M/3k)⌉ − 1` form is correct (strict, so the ceiling is safe). The improved `c = log₃ q` form is also correct: `e'+c ≥ (1−θ)(e+c)`. The period-`p` variant is valid because `6^p − 1 ≡ −1 mod 3` while `y_n` has `3 | den`.
- **Numerical re-check I ran (not in the replay).** (i) The inequality `6^L ≤ q3^e` and `3L < 3k+2e` hold for all 37,750 (run, start) pairs over `k = 1,…,7`, with 0 violations. (ii) The full inequality `3^{1+C(u,v)} ≥ (2(q−u)+3k)/(2(q−v)+3k)` holds on about 29,000 sub-intervals at `q = 3125`, with 0 violations. (iii) The gap digits of `P_k` equal the digits of `P_{k+1}` at the same starts for `k = 1,…,5`.
- **Fixed-suffix lift (lines 111–115).** The model phases form a translate of the `3^{−(e−a)}` grid; all `6^L` cylinders are hit iff `6^L ≤ 3^{e−a}`; agreement at shift `n+e−a` holds because `6^{e−a}·3^{a−e}` is an integer. The script's `lift_control` is exact: `ceil` via `(a+b−1)//b` is correct even for negative numerators, and the common-denominator check uses `q·3^{keep}`, which is the right modulus at that shift.
- **Six-bin counterexample (lines 83).** Recomputed: the sum modulo 1 has digit-0 mass `1/6 + 1/12 = 1/4` and digit-1 mass `1/12`; both marginals and all 36 cells are uniform.
- **Tail guard (line 13).** `2·6^{q+1} < 5·3^{5q}` suffices, since the scaled tail is less than one grid step; it is indeed checked at every level.

### Findings

**M-A1-1 (Moderate) — the fixed-suffix obstruction does not reach the midpoint.** Lines 111–113 take `a = ⌊e/2⌋` and conclude that the class leaves "both signs of the interior discrepancy undetermined". The free prefix then has length `L = ⌊θ(e−a)⌋ ≈ 0.3066 e` (θ = log₆3), and the script confirms this: `width = 9263` against `e = 30216`. The digits at positions `L … e−a` are not free; the model fixes them arbitrarily and the note does not control them. So the obstruction shows undetermined sign only for cutoffs `λ ≲ θ/2 ≈ 0.31`. The midpoint `λ = 1/2` (offset 15108) lies 5845 digits past the free prefix. The Milestone Card's Wave 2 sentence (line 133, "at the fixed midpoint… would also hold in the explicit comparison class where arbitrary macroscopic prefix words occur") and the example `F_{k,0}(⌊g_k/2⌋)` on line 36 are therefore not covered by the stated obstruction. **Fix:** state the exact range `λ ≤ θ(1 − a/e)`. To reach the midpoint take `a ≤ (1 − 1/(2θ))e ≈ 0.184e`, which leaves a true suffix of only 18% of the gap. Either restate lines 113 and 133 with these constants, or state the obstruction only for `λ < θ/2`. The `lift_control` replay could additionally print `width/e`.

**M-A1-2 (Moderate) — the replay does not exercise two core lemmas.** (a) The "independent verifier" `modular_floor_digits` shares `A_k`, `D` and `start` with `remainder_digits`, so it cross-checks the arithmetic of the divmod loop but not that these are the digits of `x`. The tail guard is asserted only as an integer inequality. I confirmed digit equality with `P_{k+1}` for `k ≤ 5`; add that comparison to `replay()`. (b) The terminal lemma `6^L ≤ q3^e` for every maximal run, and the `3^{1+C}` inequality, are never replayed; `check_suffix` tests only the widths 64, 256, 1024, `e`. An exact integer test over all maximal runs and all `(u,v)` windows is cheap (my check above ran in seconds). **Fix:** add both checks to the replay and mention them in line 15.

**M-A1-3 (Moderate, labeling) — §5 lines 117–122 carry no evidence label.** Statements such as "the resulting bound exceeds the trivial `J` on a macroscopic gap" and "distinctness holds up to clearance" are mathematics claims but sit under no label. The AGENTS.md rules require strict separation of evidence labels. **Fix:** prefix the bulleted block with `**Paper proof (negative estimates).**` (each is a short exact computation) or `**Heuristic / not claimed as a theorem**` for the "no bound on twisted coefficients" remarks.

**m-A1-1** (line 9). The `Kernel-verified (GF-365)` label is acceptable for the Lean statement `stoneham_35_radix6` only (registry status `lean+paper`; `classicalDefect 5 2 6 = (5/4)·log 2/log 6 = 1−ρ`, checked). Name the theorem and link its line (L931), not the docstring line L930, and say that the rest of GF-365 is a paper deduction.

**m-A1-2** (lines 31–32). The mesh bound is slightly slack: `j − j_r ≤ ⌈g/m⌉ − 1`, and one-sided steps give `(5/6)` upward but only `(1/6)` downward, so negative deviations have error `≤ (1/6)(⌈g/m⌉−1)`. Not an error; optional sharpening.

**m-A1-3** (line 13). "The ratio to one grid step is at most `2q6^q/(5q3^{5q})`" has a spurious `q` (it cancels against the `q` in the tail denominator) and the checked guard carries an extra factor 6 and `q`. Write the ratio as `2·6^q/(5·3^{5q})` and say the guard is stronger by the factor 6.

**m-A1-4** (lines 55–60). The display with `R_n` should carry the qualifier `k ≥ 2` locally (line 40 states it, but the equations that use `R_n` appear 15 lines later).

**m-A1-5** (line 109). "The ratio stays bounded and GF-418 still gives the divergent interior count" reads as if the terminal inequality supplies that count; it is vacuous when both endpoint distances are proportional to `q`. Reword to say the terminal bound is silent there and GF-418 is the only source.

**m-A1-6.** The terminal bound gives only `Θ(k) = Θ(log q)` changes on windows of length `Θ(q)`. Line 109 says so; keep that qualifier in the milestone card (line 130) too.

## Lane B

### What I verified and could not break

- **Cantor gaps (lines 7–41).** Hull `[1/3,1]`, the level-one gaps `(1/2,7/12)` and `(3/4,5/6)`, the six level-two gaps (recomputed), and `f₂([0,1/3)) = [1/2,7/12)` with `1/2 = 0.2_4` are right. The thresholds `1/4, 5/16, 21/64` are right. The four equivalences hold, including the last-zero argument `1/16 ≤ y_n < 1/4`.
- **Taylor tails and the one-bit identity (lines 45–65).** Bounds on `t_k`, `v_k`, the identity `t_k + v_k = 1/(k+1)`, the tightening by `1/((k+2)(k+3))`, the wrap `c_k = [u_k < t_k]` and `q_k = ⌊2u_k⌋ + 2c_k − c_{k+1}` are right.
- **Residue criterion (lines 76–90).** Equivalence of the three statements is correct. The boundary `n ≥ 6`: `t_{12} < 1/13 < 1/12`, so `1/4 + t < 1/3` with no wrap. "Sufficiently late" in the forward direction can be made explicit: `t_{2n} < 1/(2n+1) < 1/32` for `n ≥ 16`. The strict-margin remark and the `1^{k²}2` model are right (`n = O(k³)`, `t_{2n} ≫ 4^{−k²}`). The triangular-number example gives liminf `1/4`.
- **atanh/Machin identities and boxes (lines 92–99).** `(1/5+1/7)/(1+1/35) = 1/3`, `(1/7+1/17)/(1+1/119) = 1/5`, remainder bounds `h_M < · < h_M/(1−a^{−2})` correct.
- **Legendre section (lines 107–152).**
  - The integral identity `U_m x − V_m = ∫ t^m(1−t)^m/(1+t)^{m+1} dt` holds (checked at `m = 1`: `3 ln 2 − 2`). The `5t²−4t+1 > 0` step, `U_m/U_{m−1} ≥ 3`, the determinant `2/m` (checked at `m = 1, 2`), and the Cauchy–Schwarz bounds are correct.
  - **ODE and convolution.** `(1−6z+z²)H' = (3−z)H + 2` with `H(0) = 0`, solution `H = 2F∫F`, and `V_m = 2Σ U_{j−1}U_{m−j}/j` are correct, with no factor-of-2 or sign bug. (Note on the review brief: the actual values are `U₂ = 13`, `U₃ = 63`, not 19; with these, `V₃ = 131/3`, `ν₂ = 0 = 1 − ⌊log₂3⌋`; `V₄ = 445/2`, `ν₂ = −1 = 1 − 2`; `V₂ = 9`. All agree with the recurrence and with the convolution, and the script verifies the convolution for `m ≤ 64`.)
  - `s_m = max(0, ⌊log₂m⌋ − 1)` is right, because `U_m` is odd and the term `j = 2^{⌊log₂m⌋}` is the unique one with maximal 2-adic denominator. The prime-order statement `U_p ≡ 3`, `U_{p−1} ≡ 1 (mod p)`, `ν_p(V_p) = −1` is right.
  - The grid-guard argument (distance `≥ 1/(12 q_m)`, half-open components, lower endpoint admissible) is correct.
  - The lcm bound via Kummer (`p | C(m,⌊m/2⌋)` when `p^a > ⌈m/2⌉`) is correct, and the linear-depth conclusion `m·log₄(5/4) − O(log m)` follows.
  - **Marcovecchio transfer.** `5(3+2√2) = 29.14… > 29`; `29^{15} > 4^{36}` (15·log₂29 = 72.87 > 72); `(12·4^n)^{18/5}` against `29^{⌈3n/2⌉}/(m+1)` holds for large `n`. A center that equals a grid point is also excluded by the same inequality. The "distinct residues" count `3^L⌈q/4^L⌉ ≥ q^{log₄3}` is correct. The theorem statement itself I did not re-fetch (External input; matches my recollection of `μ(ln 2) ≤ 3.57455391`).
- **§4 countermodel, line by line (lines 156–164).**
  - Binary pairs `01/10` have runs ≤ 2, so `‖2^k y‖ ≥ 1/8` for `k ≥ 2J`; a `{1,2}` sequence with finitely many `21` is eventually constant.
  - Rational spacing: distinct `p/q`, `q < 2^{j+1}`, differ by more than `4^{−j−1}`. An enlarged depth-`(j+2)` hull has length `4^{−j−2}(1/3 + 2·4^{2−d}) < 4^{−j−1}` for `d ≥ 16`, so it holds at most one center.
  - Depth-`m` hulls of `C` (digits 1,2) have length `4^{−m}/3`, and adjacent hulls are `(2/3)4^{−m}` apart. With `m = j+d−2` a deletion interval of length `2·4^{−(j+d)} = 4^{−m}/8` meets at most one such hull; similarly the algebraic deletions (`(1/2)4^{−(i+3)} < (2/3)4^{−(i+3)}`).
  - Deleted mass per band: at most `2^{j+2}` relevant centers times `2^{−(j+d−2)}` each, i.e. `2^{4−d}`. For each `d ≥ 4k+12` there are `2k` values of `j`, giving `64k·2^{−(4k+12)} ≤ 2^{−k−2}`; summed over `k`, at most `1/4`. Algebraic deletions at most `1/8`. Total `< 1`, so a surviving compact set of positive measure exists.
  - `q^{−2−1/k} ≤ 4^{−(j+d)}` holds iff `d ≤ j/(2k)`, which is the definition of `d`. So `μ(ξ) ≤ 2 + 1/k` for every `k`; Dirichlet gives `μ(ξ) = 2`. `ξ` is transcendental because every algebraic number has an open neighborhood deleted. Rational affine maps preserve `μ`. The tail-size schedule `t'_k ∈ (1/(k+2), 1/(k+1) − 1/((k+2)(k+3)))` is a nonempty open interval, and `v'_k = δ_k − t'_k` is automatically in range.
  - The uniqueness paragraph (lines 164) is right: the full identity set forces `y = x`.
- **Evidence labels.** Open, Conditional and External input are used consistently; the Krisman preprint is explicitly "unverified". OB-11 and OB-12 are `Open` in `docs/benchmarks/occurrence-benchmarks.toml`.

### Findings

**M-B1 (Moderate) — false displayed identity, lines 69–72.** The note writes
`⌊4R_{2n} + 4/(2n+1) + 1/(2n+2)⌋ − 4⌊R_{2n}⌋ = ⌊4y_n⌋ + 4c_{2n} − c_{2n+2}`.
From `R_{k+1} = 2R_k + 1/(k+1)`, `R_{2n+2} = 4R_{2n} + 2/(2n+1) + 1/(2n+2)`. The coefficient `4` should be `2`. Counterexamples: `n = 0` (`R₂ = 5/2` vs `9/2`); `n = 3` (`148969/840` vs `149209/840`). The corrected identity is true and is what the script checks (line 190, `next_even_head = 2*next_head + Q(1, k+2)`). Nothing else in the note depends on the wrong coefficient. **Fix:** replace `4/(2n+1)` with `2/(2n+1)` on line 70.

**m-B1** (line 3). "Binary digit recurrence in OB-10 is **Kernel-verified**": OB-10's kernel-verified item is the logarithmic transition count CC-05; infinite occurrence of each binary digit is elementary from irrationality, as OB-10's own notes say. Reword to "OB-10's logarithmic binary transition count (CC-05) is kernel-verified".

**m-B2** (line 158). The step "Thus the measure deleted in the band is at most `2^{4−d}`" omits the count of centers. Insert one clause: "only centers whose deletion interval meets `C` matter; each lies in an enlarged depth-`(j+2)` hull, so there are at most `2^{j+2}` of them, each removing mass at most `2^{−(j+d−2)}`." The arithmetic is correct; the proof is just compressed to the point of looking like a gap.

**m-B3** (line 160). "`‖D2^a y‖ > (D2^a)^{−2}` for all positive integers `D` and all sufficiently large `a`": the uniformity in `D` is true but needs one line. For `p/(D2^a)` in lowest terms with large denominator, use `μ(y) = 2 < 3`; with small reduced denominator, use the positive minimum distance to the finitely many rationals of bounded denominator, which does not depend on `D`.

**m-B4** (line 156). "restricted dyadic exponent one" is undefined here; define it (`‖2^k y‖ ≥ 1/8` for all large `k`) or remove it.

**m-B5** (§5 script scope). The script does not replay the §4 measure estimates, the lcm growth bound, or the Marcovecchio transfer beyond the single comparison `29**15 > 4**36` (line 248). That is expected (they are Paper proof / External input), but line 168's phrase "verifies … the following bounded counts" should not be read as covering them. `check_cantor_gaps` verifies only the level-two gap list and the two boundary memberships.

**m-B6** (line 152). The Krisman reference is a non-arXiv host (`hexagonmath.org/2612.00426v1`); I did not fetch it. Keep it labeled unverified and do not let it feed any benchmark status.

## Scope reminders

- Neither lane changes a benchmark status, and none should be changed from these notes (finite computations and conditional inputs are not evidence for benchmark movement under AGENTS.md).
- All finite counts in both notes are finite measurements only.
- Cross-provider AI review is not independent human peer review.
