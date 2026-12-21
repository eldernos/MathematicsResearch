# Phase 82 · G3a · Independent Lean type-to-claim and axiom audit of `Phase82MovingWindow`

**Verdict. PASS WITH MINOR NOTES.** All 24 public declarations of [`NormalityChecker.Phase82MovingWindow`](../../NormalityChecker/Phase82MovingWindow.lean) compile with warnings as errors on Hail. Each depends on a subset of `[propext, Classical.choice, Quot.sound]`. I found no vacuous hypothesis, hidden `sorry` or axiom, hypothesis named after a conclusion, unintended `Nat` truncation, uncontrolled division by zero or sign error in the oriented scaling `ξ·t`. The minor notes are two prose or assembly points that the coordinator should record. Neither is a defect in the module.

**Evidence labels.** Kernel-verified for the statements below, as checked by Lean on Hail. Every link from these statements to the paper proof of LS-28 §3 is **Paper proof**. The Lean module does not formalize the paper's final rate estimate. This is cross-model review (one reviewer, one model). It is not independent human peer review. It makes no priority determination and changes no benchmark status.

## Provenance and target

| Item | Value |
| --- | --- |
| Reviewed commit | `b4c737d4c920ed07684abe885f8bbde4c0234458` |
| Reviewed tree | `5e6ee21fd252e3205db41009f6fd8e25179d51cf` (checked with `git rev-parse HEAD` and `HEAD^{tree}` before any edit; the worktree was clean) |
| Module | `NormalityChecker/Phase82MovingWindow.lean`, 946 lines, all read |
| Committed LF blob SHA-256 | `bcb2f8e2bbc2c4690613ebf5f5cacc6cd9bc6118b882ef827b4d90cf769ead51` |
| Also read | `AGENTS.md`, [`docs/phase82-manuscript.md`](../../docs/phase82-manuscript.md) §G3, [`Phase80SelectorWindow.lean`](../../NormalityChecker/Phase80SelectorWindow.lean), [`Phase81BlockPartitions.lean`](../../NormalityChecker/Phase81BlockPartitions.lean) (the relevant parts, including `grid_endpoints` and `normSq_sum_eq_sum_sum`), [LS-28 §3](../../notes/phase81/Selector/README.md#3-common-moving-block-lemma), and [Package B §3](../../notes/phase82/Nonlinear/README.md) for the real-dilation claim |
| Builder drafts or builder review | Not consulted |

## Hail receipt

Run on Hail over `ssh -o BatchMode=yes hail`. Not WSL. `~/wave3b-timing` untouched (still present). `~/phase82-hail` was used read-only through `lake env lean` and no file in it was written or rebuilt.

1. `git show HEAD:NormalityChecker/Phase82MovingWindow.lean` was streamed into a private `mktemp -d` directory, `/tmp/g3a-audit-GebZ56`. Its SHA-256 on Hail was `bcb2f8e2…ead51`, **identical** to the local committed blob. The line count was 946.
2. `cd ~/phase82-hail && lake env lean -DwarningAsError=true /tmp/g3a-audit-GebZ56/Phase82MovingWindow.lean` printed no output and exited **0**: no warning, error or `sorry`. The toolchain was Lean 4.36.0 with Lake 5.0.0. A grep for `sorry|axiom|native_decide|unsafe|implemented_by|admit|opaque` found nothing in the source.
3. A second scratch copy appended `#print axioms NormalityChecker.Phase82MovingWindow.<name>` for **all 24** public declarations (after `end NormalityChecker.Phase82MovingWindow`). It also compiled with `-DwarningAsError=true` and exited 0. Every one of the 24 lines reported exactly `[propext, Classical.choice, Quot.sound]`. The raw output wraps three of them across lines but is otherwise identical.
4. Scratch cleanup: `rm -rf /tmp/g3a-audit-GebZ56` ran, then `ls -d` on it and on `/tmp/g3a-audit-*` reported **No such file or directory**.

**Environment caveat.** `~/phase82-hail` is at `464dd94ba8af0211262d246bb9f5babe14c28a72`, not at the target. I checked that nothing the module depends on differs: `git diff --name-only 464dd94b..HEAD -- NormalityChecker` lists only `Phase82MovingWindow.lean`, and `lakefile.toml`, `lake-manifest.json` and `lean-toolchain` are unchanged. The SHA-256 of `Phase80SelectorWindow.lean` and `Phase81BlockPartitions.lean` on Hail equals the committed blobs. I did not rebuild the Hail `.olean` dependencies, since the instructions forbid modifying `~/phase82-hail`. So the receipt assumes the existing dependency artifacts there are current. The coordinator's Wave 4 `lake build` of the registered unit will confirm that.

## Imports and unit compatibility

- Imports are `Phase81BlockPartitions` (already in the `NormalityLogSeries` unit, `docs/data/lean-units.toml`, with `Phase80SelectorWindow`) and five Mathlib modules. The unit imports only `NormalityCore`, which holds `Correlations` (`phase`, `norm_phase`, `phase_sub_le`).
- No repository module imports `Phase82MovingWindow` (grep over `*.lean`, `*.toml`, `*.md`). Adding it to `NormalityLogSeries` therefore creates **no cycle**. The `Phase80`/`Phase81` namespaces are opened inside the file and it declares only in `NormalityChecker.Phase82MovingWindow`, so aggregation in `NormalityChecker.lean` and `Audit.lean` cannot cause ambiguity.
- The new Mathlib imports (Diophantine approximation, integrals, floor measurability, integration by parts) only enlarge the unit's closure. They do not alter the unit graph.
- Wave 4 needs to add it to the `NormalityLogSeries` module list, run `python3 scripts/lean_units.py sync` and `check`, regenerate `Audit.lean`, and refresh the declaration manifest. I did none of this.

## Declaration-by-declaration audit

All 24 public declarations, in file order. "Axioms" is the result of `#print axioms`: ✓ means only a subset of `[propext, Classical.choice, Quot.sound]`, with no others.

| # | Declaration | Claim in Lean | Fidelity to prose and edge cases | Axioms |
| --- | --- | --- | --- | --- |
| 1 | `round_interval` | For `a ≤ b ≤ K`, `0<J`, `‖z‖≤1` on `<K`: some grid pair `i ≤ j ≤ J` with `‖Σ_{[a,b)}‖ ≤ ‖Σ_{[iK/J, jK/J)}‖ + 2⌈K/J⌉`. | Matches LS-28 §3 "Moving endpoints". `(K+J-1)/J` is ℕ division of a quantity `≥ K ≥ 0`, so it is the exact ceiling. No truncation problem. The `(v-u:ℕ)` in the internal segment bound equals the `Ico` cardinality. Collapsed and disjoint-interval cases are covered, as the docstring says. | ✓ |
| 2 | `moving_sum_le` | `Σ_{n∈s}‖Σ_{[a n,b n)} z n‖ ≤ \|s\|·2⌈K/J⌉ + √(\|s\|·Σ_{i,j≤J}Σ_n‖Σ_{[iK/J,jK/J)} z n‖²)` | Faithful to "(J+1)² fixed intervals" and Cauchy–Schwarz. Valid for empty `s` and for `J > K`. The only hypotheses are `a ≤ b ≤ K`, `‖z‖ ≤ 1` and `0<J`. Nothing is assumed about the moment bound. | ✓ |
| 3 | `energy` (def) | `‖Σ_{i∈s} phase(f i · t)‖²` | Total. `phase` is `exp(2πi·)`, so the unit is turns, matching the module convention. | ✓ |
| 4 | `energy_le` | `energy ≤ \|s\|²` | Correct (`norm_phase = 1`). | ✓ |
| 5 | `energy_eq_cos` | `energy = Σ_iΣ_j cos(2π(f i − f j)t)` over ordered pairs including `i=j` | Sign and normalization correct. The docstring says ordered pairs including the diagonal, which is true. | ✓ |
| 6 | `integral_energy_int` | For `f` injective on `s` with integer values and integer limits `a,b` (any order): `∫_a^b energy = \|s\|(b−a)` | Distinctness is genuinely used (off-diagonal `cos(2πmt)`, `m≠0`, integrates to 0). Orientation is correct, with no hidden `a ≤ b`. | ✓ |
| 7 | `energy_lipschitz` | `\|E x − E y\| ≤ 4π·\|s\|·(Σ\|f i\|)·\|x−y\|` | Hand derivation agrees: `\|P\| ≤ \|s\|`, `\|Px−Py\| ≤ 2πΣ\|f\|\|x−y\|`, difference of squares. This is the "absolute frequencies" constant the docstring claims. | ✓ |
| 8 | `integral_energy_scale` | `∫_a^b energy s (ξ·f) = ξ⁻¹·∫_{ξa}^{ξb} energy s f`, `ξ≠0` | **Sign check:** `energy s (ξf)(t) = energy s f (ξt)` and the substitution `u = ξt` gives exactly `ξ⁻¹` with oriented limits `ξa, ξb`, for either sign of `ξ` and either order of `a,b`. `ξ≠0` is needed and present. | ✓ |
| 9 | `integral_energy_scale_le` | For `a ≤ b`, `ξ≠0`, distinct integers: `∫_a^b energy s (ξf) ≤ \|s\|(b−a+2/\|ξ\|)` | Matches Package B §3, "(9+2/\|ξ\|)K" once `b−a ≤ 9`. Both signs: for `ξ<0` the proof flips the limits and uses `\|ξ\|`. `2/\|ξ\|` is safe since `ξ≠0`. | ✓ |
| 10 | `exists_mesh_step` | For real `α>0`, `N≥1`: `q ≥ 1`, `q ≤ √N`, `p ∈ ℤ`, `\|qα−2p\| ≤ 2/√N`, `Δ(1+\|A\|) ≤ (α+2)/√N` | Hand check: `Δ·\|A\| = \|qα−2p\|` and `Δ ≤ α/√N`. **See note 1:** LS-28 §3 and Package B §3 state `(α+4)/√N`. Lean is strictly sharper, so it implies the prose. `q>0` makes `2p/q` safe. | ✓ |
| 11 | `mesh_remainder` | With `x=α(z+qk)`, `c=2pz/q−r`, `A=(α−2p/q)N/α`: `2·fract((c+A·x/N)/2) = x − r − windowBase r x` | Computed by hand: `c+A·x/N = x−r−2pk`, so the fractional part is unchanged by the integer shift. This is exactly the Phase 80 cut remainder (`windowBase` from Phase 80, an even `ℤ` base). Exact reset hits are consistent because `fract` is right-continuous on both sides. `N>0` and `q>0` are needed and present. | ✓ |
| 12 | `stationary_width` | `u,v∈[1,3]`, `\|B−1/u\|,\|B−1/v\|≤ε ⇒ v−u ≤ 18ε` | Correct (`v−u ≤ 2ε·uv ≤ 18ε`). It holds trivially when `v<u`, so no ordering is assumed. | ✓ |
| 13 | `stationary_count` | Stationary samples `x+iΔ`, `i∈s`: `\|s\| ≤ 18ε/Δ + 1` | `Δ>0`, `ε≥0` both used. The empty case is handled. `Nat.card_Icc` subtraction is controlled by `a ≤ b`. | ✓ |
| 14 | `meshParameter` (def) | `exp(log 3·2·fract((c+Av)/2))/v` | Total (`v=0` gives 0 by Lean convention). Every lemma applies it only at `v ≥ 1`, and `shellParameter` agrees with it by `mesh_remainder` where used. | ✓ |
| 15 | `meshParameter_lipschitz` | Same floor and `u,v ≥ 1` ⇒ `\|T u − T v\| ≤ 9(log 3·\|A\|+1)\|u−v\|` | Matches: `\|ΔE\| ≤ 9·log 3·\|A\|\|u−v\|` and `E/(uv)` term `≤ 9\|u−v\|`. The bound `E ≤ 9` is proved from `fract<1`. | ✓ |
| 16 | `quadrature_le` | Arithmetic progression `x_{i+1}=x_i+Δ` in `[1,3]`, variation majorant `V` with `\|G u−G v\| ≤ V v−V u`: `\|ΔΣ_{i<n}G(x_i) − ∫_{x_0}^{x_n}G\| ≤ Δ(V x_n − V x_0)` | `Δ≥0` allowed (degenerate case consistent). `V` is a hypothesis-free abstraction, not a disguised conclusion: monotonicity of `V` is derived inside the proof from `\|·\|≥0`. Telescoping needs no continuity at cell boundaries, as the docstring says. | ✓ |
| 17 | `mesh_sum_le` | `ΔΣ_{i≤n}E(T(x_i)) ≤ ∫_1^3 E(T) + Δ(18·C(log 3\|A\|+1)+\|s\|²(\|A\|+2))` with `C=4π\|s\|Σ\|f\|` | Includes the last sample and charges the endpoint gaps via positivity, exactly as the docstring says. I re-derived the resets count: `counter(3)−counter(1) ≤ \|A\|+1` for either sign of `A`, giving the `\|A\|+2` reset cost (including the final sample `+M`). Either direction of an exact reset is handled by the signed `counter`. | ✓ |
| 18 | `nonstationary_integral_le` | On one closed branch with one-sided slope bound `\|g\| ≥ δ`, `g = A log 3 − 1/v`: `∫ E(T) ≤ \|s\|(9+2/\|ξ\|)·3/δ` | Hypotheses `hj` (closed-branch range) and `hj'` (open-branch floor) are genuine. Re-derived: `T∈[1/3,9]` and `D=T·g` satisfy `\|D\| ≥ δ/3`, so the substituted integral is over an interval of length `≤ 9`. Either sign of `ξ` (via #9) and of `A` (via the `∨`). Not vacuous (`δ>0` is satisfiable on any branch away from the stationary point). | ✓ |
| 19 | `mesh_integral_le` | `∫_1^3 E(ξf)(T_{c,A}) dv ≤ 72\|s\|(9+2/\|ξ\|)/ε + 18ε\|s\|²` for `0<ε≤1`, `ξ≠0`, any `c, A` | Re-derived: `δ=(\|A\|+1)ε/6`, branches contribute `2·(\|A\|+2)·3\|s\|(9+2/\|ξ\|)/δ ≤ 72…/ε` since `(\|A\|+2)/(\|A\|+1) ≤ 2`. The middle width is `≤ 18ε` because the bound `\|A\| ≤ 7/3` (shown with `ε ≤ 1`) gives `δ ≤ ε`, so the `ε ≤ 1` hypothesis is used. Uniform in `c, A`, as the docstring claims. | ✓ |
| 20 | `shellParameter` (def) | `3^(x−r−windowBase r x)/(x/N)` | The real-exponent power equals `meshParameter` evaluated at `v=x/N` with the Phase 80 base `windowBase`. Division by `x/N` is harmless where used: `hS` gives `x/N ≥ 1`, and in `denominator_error`, `x ≥ N = 3^r > 0`. | ✓ |
| 21 | `fixed_sum_le` | For `α>0`, `N≥1`, `S` any finite set of starts with `αn/N∈[1,3]`: `Σ_{n∈S}E(ξf)(shellParameter r N (αn)) ≤ (N/α)·B` | Sums over all `q` residue classes with `q/Δ = N/α`. The arbitrary kept-start set `S` is covered by `image (·/q)` and injectivity inside each class. No fixed-interval moment bound is assumed. The sharper `(α+2)` constant is inherited from #10. Closed endpoints `[1,3]` are a harmless superset of `N ≤ αn < 3N`. | ✓ |
| 22 | `moving_lacunary_le` | `Σ_{n∈S}‖Σ_{i∈[a n,b n)} phase(ξ·9^i·shellParameter r N(αn))‖ ≤ \|S\|·2⌈K/J⌉ + √(\|S\|(J+1)²·(N/α)·B_K)` | **Frequencies `ξ·9^i`** are as the header says. The geometric bound `Σ_{j<K}\|ξ9^j\| ≤ \|ξ\|9^K/8` is correct, and `\|s\|≤K` is used monotonically. The intervals are the same fixed `Ico` blocks across all starts, which is the point of LS-28 §3. `ξ≠0` is required and present, as are `0<ε≤1`, `J ≥ 1`, `N ≥ 1`, `α > 0`. Valid for `J>K` as claimed. | ✓ |
| 23 | `denominator_error` | `‖phase(2d·3^(x−m)/m) − phase(6d·9^i·shellParameter r N x)‖ ≤ 108π\|d\|(r+2K+2)/N·9^i` | Re-derived by hand: `x−m = r+θ+2i+1` with `θ∈[0,2)` gives `3^(x−m) = 3N·3^θ·9^i`. The difference is `6d·9^i·3^θ·N(x−m)/(m·x)`. Using `3^θ ≤ 9`, `\|x−m\| ≤ r+2K+2`, `m,x ≥ N`, one gets `108π…`. `d` is real, as the docstring says. The hypotheses `N ≤ x` and `N ≤ m` are real, not conclusion-named. See note 2. | ✓ |
| 24 | `denominator_sum_error` | `‖Σ_{i∈s}phase(2d·3^(x−m i)/m i)‖ ≤ ‖Σ_{i∈s}phase(6d·9^i·shellParameter r N x)‖ + 108π\|d\|(r+2K+2)/N·9^K/8` | Matches LS-28 §3 "Linear denominator", with `Σ_{i<K}9^i ≤ 9^K/8` as in the prose. The `ξ=6d` match to `moving_lacunary_le` is syntactic: `6*d*9^i*·` is `(6*d)*9^i*·`, so `ξ:=6*d` unifies. Downstream needs `d≠0` for `hξ`. | ✓ |

Private helpers (`continuous_energy`, `integral_cos_int`, `integral_energy_le`, `exp_bound`, `exp_diff`, `counter`, `counter_mono`, `counter_bound`, `mesh_integrable`, `split_at`, `sum_branches`, `outer_integral`, `progression_le`) are not public. They are covered by the axiom check on the public declarations that depend on them. I read each. The signed `counter` is monotone for `A<0` (floor reversed) and strictly counts floor changes. `sum_branches` handles a cut at the first branch change correctly without prescribing the value at the cut.

## Checklist results

- **Vacuous hypotheses.** None. Each hypothesis is satisfiable and used: distinctness (`hf`), `ξ≠0`, `0<ε≤1`, `N≥1`, `α>0`, `J>0`, `hS`, `hj`/`hj'`, `hN`, `hm`. Those that look abstract (`G`, `V` in `quadrature_le`, the bands in `nonstationary_integral_le`) are instantiated by `mesh_sum_le` and `outer_integral` in the same file.
- **Hypotheses named after the conclusion.** None. In particular no hypothesis bounds a fixed-interval second moment or a mean over a window.
- **`Nat` truncation.** `(K+J−1)/J` is the exact ceiling for `J>0`. `i*K/J` is intentional floor division and is always bounded by `K` for `i ≤ J`. `b−a`, `b+1−a` are used only under `a ≤ b`, with `omega` discharging the cases. Real quantities use `(K:ℝ)` casts explicitly, and the elaboration of `9^K/8`, `72*K*…` is real.
- **Division by zero.** Every `/` has a nonzero hypothesis (`ξ`, `ε`, `δ`, `Δ`, `N`, `α`, `q`, `x`, `m`) or lies at a total-function point never used in a lemma. See #14 and #20.
- **Sign of `ξ·t`.** Verified by hand and by the proof of #8, #9, #18. The statement uses `ξ·f i` frequencies at parameter `t`, so `energy s (ξ·f)(t) = energy s f (ξ t)`, with `ξ⁻¹` outside and oriented limits. The `ξ<0` branch reverses the bounds, producing `\|ξ\|` in the final constant.
- **Prose fidelity.** Every claim in the module header and per-declaration docstrings matches the statement, with the single sharpening in note 1. In particular "including both incomplete periods", "either sign of a nonzero real dilation", "an exact reset hit is allowed in either direction", "charging floor changes and the last sample", "the number of branches cancels", "for arbitrary kept starts" and "valid even when J > K" are each substantiated. The header's last paragraph (the J-choice, rate and maximum limit) is correctly stated as outside the module.
- **Boundary of the formalization.** The module stops at `moving_lacunary_le` plus `denominator_sum_error`. It does not formalize the step that rewrites the base power with `x=αn`, identifies the retained block with an index interval, divides by `wN`, counts starts, chooses `ε` and `J`, or takes the finite-list maximum. These remain **Paper proof**. The header says so.

## Notes and recommendations

1. **Sharper mesh constant than the prose.** LS-28 §3 ([README line 175](../../notes/phase81/Selector/README.md)) and Package B §3 ([notes/phase82/Nonlinear/README.md line 186](../../notes/phase82/Nonlinear/README.md)) state `Δ(1+|A|) ≤ (α+4)/√N` from `Q = ⌊√N⌋`. Lean proves `(α+2)/√N` (using `1/(⌊√N⌋+1) < 1/√N`), which implies the prose bound. Nothing is wrong. When the coordinator writes the theorem-to-prose table, list the Lean constant as `α+2`, and either leave the paper's `α+4` as a valid weaker statement or tighten it. Also check that downstream paper constants do not silently inherit `α+4` where `α+2` was intended.
2. **`hm : N ≤ m` is a real assembly obligation.** `denominator_error` assumes the retained slot satisfies `m ≥ N`. The Phase 80 shell lemma `lowerCut_ge` provides only `3^r ≤ 2·lowerCut`, which is `m ≳ N/2`, not `m ≥ N`. From the definitions, `m_min = B(x) − (2K−1) > x − r − 2K − 1`, so `x ≥ N + r + 2K + 1` suffices, and the starts with `αn < N + r + 2K + 1` can be charged 1 each (about `(r+2K+1)/α + 1` of them, negligible against `N`). LS-28 §3 says the dropped starts are "at most 4 per shell" for its integer-index cuts, and this count should be restated for general real `α` in the manuscript, using the formula above. The Lean module is correct. It simply does not claim this step.
3. **Cosmetic.** The header lists `energy_lipschitz` under "Fixed interval", but it sits under "Smooth cells and resets" in the file. `exists_mesh_step` also returns `q ≤ √N` and `|qα − 2p| ≤ 2/√N`, which `fixed_sum_le` ignores. This is harmless. No change is needed.
4. **Hail dependency freshness.** See the environment caveat above. The existing artifacts under `~/phase82-hail` were not rebuilt by me. Wave 4's full `lake build` is the real unit check.
5. **No effect on benchmarks, registry or publication claims.** This audit confirms only that the stated finite inequalities are kernel-verified as written. It does not promote any benchmark, and it is not independent human peer review.

## Reproduction

```
git rev-parse HEAD HEAD^{tree}
git show HEAD:NormalityChecker/Phase82MovingWindow.lean | ssh -o BatchMode=yes hail 'cat > "$D/Phase82MovingWindow.lean"'   # D from mktemp -d
ssh hail 'sha256sum "$D/Phase82MovingWindow.lean"'                                    # bcb2f8e2…ead51
ssh hail 'cd ~/phase82-hail && lake env lean -DwarningAsError=true "$D/Phase82MovingWindow.lean"'   # exit 0, empty
# axioms: append `end NormalityChecker.Phase82MovingWindow` and
#   `#print axioms NormalityChecker.Phase82MovingWindow.<name>` for the 24 names, compile the same way.
ssh hail 'rm -rf "$D"'
```

Cross-model review is not independent human peer review.
