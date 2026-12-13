# Phase 65 Wave III Cross-Provider Hail Lean 4 Audit (`R3-Lean-JointDigits-Neon`)

**Referee:** Gemini 4 Neon (xhigh) — independent cross-provider read-only audit of OpenAI Sol's Lean 4 formalization `NormalityChecker/Phase65JointDigits.lean` and verification receipt `notes/phase65/w3-lean-joint-digits-sol.md` against the upstream specification `notes/phase65/w1-add-schanuel-joint-opus.md` (§§2–4 and §8).

> **Review Scope & Epistemic Notice:** Cross-provider AI review is internal review and **not independent human peer review**. All checks on `NormalityChecker/Phase65JointDigits.lean`, `notes/phase65/w3-lean-joint-digits-sol.md`, and remote build server `Hail` (`~/phase38-full-gate`) were strictly read-only; no source file, `.olean`, or git state was modified on Hail or locally (aside from writing this report).

---

## 1. Verdict & Finding Summary

| Field | Result |
|---|---|
| **Verdict** | **Accept with minor fixes** |
| **Finding counts** | **0 Critical / 0 Major / 2 Minor / 1 Nit** |
| **Mathematical faithfulness & non-vacuity** | **Pass** — all 12 public definitions and all 30 public theorems across Parts A–D faithfully formalize `w1-add-schanuel-joint-opus.md` (§§2–4, §8) with zero hidden weakenings, zero vacuity, and all external hypotheses passed strictly as explicit `Prop` parameters. |
| **Hail kernel replay (`leanchecker`)** | **Pass** — `exit=0`, `elapsed=6.24s`, `user=2.89s`, `sys=3.38s` on existing `.olean`. |
| **Exhaustive axiom & safety audit** | **Pass** — `288/288` constants (`258` kernel theorems, `30` definitions), `0` unsafe constants, `0` custom axioms, `0` unexpected axiom dependencies (strictly `⊆ {propext, Classical.choice, Quot.sound}`). |
| **Byte-exact identity & encoding** | **Pass** — local and Hail `.lean` SHA-256 match `4ec3f4fce69cb12e26764799616f3d7bdddaafcead160a949e887f81b2e68b24` (`95,567` bytes, `2,050` lines, `0` CR bytes, no BOM); Hail `.olean` SHA-256 matches `cf06ca2c1cc9981e58cc912afcb8262cb6b7198daef33227cb8da8c4f2bf45f2` (`153,008` bytes), unchanged before and after audit. |
| **Forbidden-token scan** | **1 Minor finding (`R3-JD-01`)** — `set_option maxHeartbeats 1000000 in` at `L1493` (kernel-soundness benign, but listed in forbidden-token policy and misreported as `forbidden tokens=0` in `w3-lean-joint-digits-sol.md` L5 & L68). All other 12 forbidden tokens have `0` hits. |

---

## 2. Detailed Findings

### `R3-JD-01` (Minor) — Listed forbidden token `set_option` present at L1493; misreported as `forbidden tokens=0` in Sol's receipt

- **Locations:**
  - `NormalityChecker/Phase65JointDigits.lean:1493`: `set_option maxHeartbeats 1000000 in` (scoped solely to `private theorem algIndependent_of_complex_adjoin_trdeg`).
  - `notes/phase65/w3-lean-joint-digits-sol.md:5`: *"The source scan found zero forbidden tokens."*
  - `notes/phase65/w3-lean-joint-digits-sol.md:68`: `source 95567 bytes; CR=0; BOM=0; forbidden tokens=0`
- **Assessment:** `set_option maxHeartbeats 1000000 in` only increases the elaborator heartbeat budget for a single private lemma involving `IntermediateField` / `Algebra.trdeg` typeclass synthesis. It does **not** weaken kernel checking or introduce compiler trust (`leanchecker` replays the compiled kernel terms under default settings with `exit=0`, and all 288 constants have `isUnsafe = false` and standard axioms only). However, `set_option` is explicitly included in the mandatory forbidden-token scan list, and `w3-lean-joint-digits-sol.md` inaccurately reports `forbidden tokens=0`.
- **Recommended fix:** Refactor `algIndependent_of_complex_adjoin_trdeg` to elaborate within default heartbeats and remove `set_option maxHeartbeats 1000000 in`, or document the single `maxHeartbeats` directive explicitly in `w3-lean-joint-digits-sol.md` if permitted by project policy.

### `R3-JD-02` (Minor) — Lean 4 `module` visibility gap: `departures` lacks `@[expose]`, and `normals` is opaque with `normals_nonzero` marked `private`

- **Locations:**
  - `NormalityChecker/Phase65JointDigits.lean:785–801` (`def normals`, `private theorem normals_nonzero`).
  - `NormalityChecker/Phase65JointDigits.lean:822–824` (`noncomputable def departures`).
- **Empirical verification on Hail (Probes 2A & 2B-1):**
  - Ten of the twelve public definitions carry `@[expose]`, while `normals` and `departures` do not (their generated `.eq_1` lemmas are `_private`).
  - Under a legacy non-`module` import (`import NormalityChecker.Phase65JointDigits`), both `unfold departures` and `unfold normals` succeed (`exit=0`).
  - Under a Lean 4 `module` import (`module` + `import NormalityChecker.Phase65JointDigits`, without `import all` — the standard format used across `NormalityChecker/Phase64*.lean` and `NormalityChecker/Phase65*.lean`), **both** `unfold departures` and `unfold normals` fail (`Tactic 'unfold' failed to unfold ...`).
  - Consequently, in a downstream `module`:
    1. `departures` is an opaque function whose counting formula cannot be inspected or unfolded even though its body references only public symbols (`col`, `Finset.range`, `Finset.filter`, `Finset.card`).
    2. Because `normals` is opaque **and** `normals_nonzero` (`L794`) is `private` (with no public bridge lemma `(∀ a : Fin d → ℤ, a ≠ 0 → MuStarLE b (∑ j, (a j : ℝ) * Y j) 1) → MuFamily b d Y`), a downstream `module` that proves `MuStarLE b (a · Y) 1` for all nonzero integer vectors `a` (e.g., from CurvePeriods `C`, Ridout, or Baker) **cannot** establish `MuFamily b d Y` to invoke `window_affFull`, `window_multiplicity`, `departures_div_log_tendsto`, `chain_has_spanning_window`, `window_affFull_of_mixed`, `curvePeriod_window_multiplicity`, or `e_pi_log2_chain_spanning` without resorting to `import all`.
- **Assessment:** Does not compromise soundness, mathematical faithfulness, or non-vacuity of the audited module itself, so graded **Minor** rather than Major, but it should be fixed before downstream `module` integration.
- **Recommended fix:** Add `@[expose]` to `departures` (`L822`), export `normals_nonzero` publicly (removing `private` at `L794`), and optionally add public convenience lemmas `muFamily_of_muStar_all` and `normals_zero : normals b 0 = ∅`.

### `R3-JD-03` (Nit) — Minor cleanliness and receipt-documentation notes

- `NormalityChecker/Phase65JointDigits.lean:822`: `noncomputable` on `departures` is redundant inside `noncomputable section` (`L17`).
- `NormalityChecker/Phase65JointDigits.lean:341`: `_hS : S.Finite` in `exists_hyperplane_of_not_affFull` is unused in the proof (deliberately retained to match the §8 blueprint signature; mathematically strictly stronger since finite-dimensionality of `Fin d → ℚ` suffices without `S.Finite`).
- `notes/phase65/w3-lean-joint-digits-sol.md:3`: notes "30 public theorems" against the blueprint's 28 without explicitly calling out the 2 bonus Part D convenience corollaries (`e_pi_log2_chain_spanning` and `add_pi_log2_disagree_uniform`); both are mathematically faithful to `w1` §§3–4 and take external premises strictly as explicit `Prop` parameters.
- **Verified non-issue (`open scoped Classical` at `L1001`):** Probe 2A confirmed via `pp.explicit` and direct downstream unification without `open scoped Classical` that computable `Decidable` instances take precedence over `Classical.propDecidable` in the public statements of `disagree_div_log_uniform`, `add_pi_log2_disagree_uniform`, `window_multiplicity`, `curvePeriod_window_multiplicity`, and `obstruction`.

---

## 3. Byte-Exact Identity, Encoding & Forbidden-Token Scan

### 3.1 Before / After Fingerprints & Git Status

| Artifact | Location | Before SHA-256 | After SHA-256 | Size | Encoding |
|---|---|---|---|---:|---|
| `NormalityChecker/Phase65JointDigits.lean` | Local (`C:\Users\chaos\MathematicsResearch`) | `4ec3f4fce69cb12e26764799616f3d7bdddaafcead160a949e887f81b2e68b24` | `4ec3f4fce69cb12e26764799616f3d7bdddaafcead160a949e887f81b2e68b24` | 95,567 B (2,050 lines) | Pure LF (`CR=0`, `BOM=False`) |
| `NormalityChecker/Phase65JointDigits.lean` | Hail (`~/phase38-full-gate`) | `4ec3f4fce69cb12e26764799616f3d7bdddaafcead160a949e887f81b2e68b24` | `4ec3f4fce69cb12e26764799616f3d7bdddaafcead160a949e887f81b2e68b24` | 95,567 B (2,050 lines) | Pure LF (`CR=0`, `BOM=False`, head `6d6f64`, tail `0x0a`) |
| `.lake/build/lib/lean/NormalityChecker/Phase65JointDigits.olean` | Hail (`~/phase38-full-gate`) | `cf06ca2c1cc9981e58cc912afcb8262cb6b7198daef33227cb8da8c4f2bf45f2` | `cf06ca2c1cc9981e58cc912afcb8262cb6b7198daef33227cb8da8c4f2bf45f2` | 153,008 B | Compiled Lean 4.36.0 `.olean` |

- Hail `HEAD`: `250deacac3e2a771e6ea40e00ef4a8fb92737f57`
- Local branch: `research/phase-65-classical-repetitions`
- Hail `git status --short` was **byte-identical before and after** all read-only commands:
  ```text
  ?? NormalityChecker/Phase65DecimalEulerEffective.lean
  ?? NormalityChecker/Phase65EulerVariableLags.lean
  ?? NormalityChecker/Phase65HigherDegreeCarry.lean
  ?? NormalityChecker/Phase65JointDigits.lean
  ?? NormalityChecker/Phase65SharpParity.lean
  ```

### 3.2 Forbidden-Token Scan (`NormalityChecker/Phase65JointDigits.lean`)

Scanned both by whole-word regex and raw substring match (also checked `sorryAx`, `dbg_trace`, `CSimp`, `init_quot`):

| Token | Hits | Details |
|---|---:|---|
| `sorry` / `sorryAx` | 0 | Clean |
| `admit` | 0 | Clean |
| `axiom` | 0 | Clean |
| `native_decide` | 0 | Clean |
| `unsafe` | 0 | Clean |
| `implemented_by` | 0 | Clean |
| `extern` | 0 | Clean |
| `partial` | 0 | Clean |
| `set_option` | **1** | **L1493:** `set_option maxHeartbeats 1000000 in` (see `R3-JD-01`) |
| `local instance` | 0 | Clean |
| `lcProof` | 0 | Clean |
| `ofReduceBool` | 0 | Clean |
| `trustCompiler` | 0 | Clean |

---

## 4. Line-by-Line Mathematical Faithfulness & Non-Vacuity Audit

### 4.1 Public Definitions (12 / 12)

| # | Definition | Lines | Spec Ref | Exposed (`@[expose]`) | Faithfulness & Edge-Case Audit |
|---|---|---:|---|---|---|
| 1 | `digit` | L26 | §2 / §8 L486 | Yes | `wordAt b 1 x m = ⌊b * fract (b^m * x)⌋₊`, exact `(m+1)`-th greedy fractional digit; verified on `0, 1/2, 1/4, -1/4`. |
| 2 | `col` | L29–30 | §2 / §8 L489 | Yes | `fun j => digit b (X j) (n + s j)` cast to `ℤ`; exact shifted column at position `n+1`. |
| 3 | `Recurrent` | L32–33 | §2 / §8 L492 | Yes | `{v | ∃ᶠ n in atTop, c n = v}`; exact infinitely-often column set. |
| 4 | `AffFull` | L36–38 | §2 / §8 L496 | Yes | Integer-determinant witness `∃ v : Fin (d+1) → Fin d → ℤ, (∀ i, v i ∈ S) ∧ det(v(i+1) - v 0) ≠ 0`; equivalent to `affineSpan ℚ (ratCol '' S) = ⊤` (`affFull_iff_affineSpan`), and at `d = 0` reduces cleanly to `S.Nonempty`. Positive & negative witnesses verified in Probe 2E. |
| 5 | `QIndepOne` | L41–42 | §2 / §8 L501 | Yes | `∀ (a : Fin d → ℤ) (r : ℚ), ∑ a_j X_j = r → a = 0`; exact integer form of ℚ-linear independence of `1, X_0, …, X_{d-1}`. Verified true on `![√2]`, false on `![1/3]`. |
| 6 | `windowCols` | L583–584 | §3 / §8 L535 | Yes | `(fun i => col b X 0 (n + i)) '' Set.Iio L`; exact column set on `W(n, L)` = positions `n+1, …, n+L` (`∅` at `L = 0`). |
| 7 | `normals` | L785–789 | §3 / §8 L540 | **No** (`R3-JD-02`) | Finite `Finset` of primitive nonzero hyperplane equations `(a, c)` through `d` affinely independent points of `{0, …, b-1}^d` (`∅` if `d = 0`). Mathematically faithful; opaque to downstream `module`s (`R3-JD-02`). |
| 8 | `MuFamily` | L791–792 | §3 / §8 L542 | Yes | `∀ ac ∈ normals b d, MuStarLE b (∑ a_j Y_j) 1`; matches hypothesis `(M_Y)`. Unconditionally inhabited (`MuFamily 2 1 ![1/3]`, `MuFamily 2 0 Fin.elim0`) in Probe 2E. |
| 9 | `departures` | L822–824 | §3 / §8 L545 | **No** (`R3-JD-02`) | `((Finset.range N).filter fun m => ∑ a_j col_m j ≠ c).card`; matches `Dep_H(N)` over positions `1, …, N`. Missing `@[expose]` (`R3-JD-02`). |
| 10 | `chainStep` | L826–828 | §3.7 / §8 L551 | Yes | `n_0 ↦ n_0`, `n_{k+1} = ⌊(1 + θ) n_k⌋₊`; exact general geometric chain. |
| 11 | `chain` | L830 | §3.6 / §8 L555 | Yes | `chainStep (ρ / 2)`; exact fixed-step `ρ/2` chain. |
| 12 | `SchanuelStatement` | L1432–1435 | §1 / §8 L668 | Yes | `∀ (n : ℕ) (z : Fin n → ℂ), LinearIndependent ℚ z → (n : Cardinal) ≤ Algebra.trdeg ℚ (IntermediateField.adjoin ℚ (Set.range z ∪ Set.range (Complex.exp ∘ z)))`. Verified against Mathlib's `Algebra.trdeg` (`⨆ ι, Cardinal.mk ↑↑ι` over algebraically independent subsets) and OpenAI's pinned statement: exact complex Schanuel conjecture with zero vacuity (trivially holds at `n = 0`, implies `e, π, log 2` transcendence at `n = 1` and algebraic independence at `n = 3`). |

### 4.2 Public Theorems (30 / 30)

| # | Part | Theorem | Lines | Spec Ref | Faithfulness, Hostile Proof Audit & Non-Vacuity |
|---|---|---|---:|---|---|
| 1 | A | `qIndepOne_of_independentModAlgebraic` | L44–56 | §8 L504 | Exact bridge from `CapTwoJointWeyl.IndependentModAlgebraic` to `QIndepOne` via `isAlgebraic_algebraMap`. |
| 2 | A | `eventually_mem_recurrent` | L78–83 | §2 / §8 L507 | Exact finite-alphabet tail-recurrence lemma for columns in `[0, B)^d`. |
| 3 | A | `exists_hyperplane_of_not_affFull` | L341–382 | §2 / §8 L510 | Exact rational-functional + denominator-clearing hyperplane extraction for nonempty deficient `S`. (`_hS` unused; `R3-JD-03`.) |
| 4 | A | `fract_eq_tsum_digit` | L428–451 | §2 / §8 L514 | Telescopes `digit_head` to `Int.fract (b^s x) = ∑' m, d_{s+m}/b^{m+1}`; valid for all `x : ℝ` (including `x < 0`) and `s : ℕ`. |
| 5 | A | `recurrent_affFull_signed` | L477–566 | Thm 2.2 / §8 L522 | Arbitrary fixed offsets `s : Fin d → ℕ`, arbitrary bounded-error integer heads `|b^n X_j - R_n j| ≤ C` with signed differences `R(n+s_j+1,j) - b R(n+s_j,j)`. Proved cleanly via constant-block head recurrence `head_const_block` + `scaled_error_tendsto` → `U = J/(b-1) ∈ ℚ`, contradicting `hX` on `a' j = a j * b^{N+s_j} ≠ 0`. Instantiated on `![√2]`, `s = ![5]` in Probe 2E. |
| 6 | A | `recurrent_affFull` | L568–576 | Thm 2.1 / §8 L518 | Arbitrary fixed offsets `s : Fin d → ℕ`; direct specialization of `recurrent_affFull_signed` with `R = intPrefix`, `C = 1`. Instantiated on `![√2]`, `s = ![7]` in Probe 2E. |
| 7 | A | `sparse_sharp` | L1755–1857 | Thm 2.3 / §8 L528 | **Hostile check passed 100%:** genuinely proves BOTH `AlgebraicIndependent ℚ X` (by inductive cardinality selection outside countable algebraic closures via `Algebraic.countable` + `Cardinal.cantor`) AND exact equality `Recurrent (col b X s) = insert 0 (Set.range fun j => Pi.single j 1)` for **every** `s : Fin d → ℕ` (with `d = 0` also exact!). Digits sit at even powers `2^{dk+j+1}`, so odd positions are always `0 < b - 1` (preventing `(b-1)^∞` ambiguity); for `n ≥ ∑ s_j`, dyadic spacing forbids two simultaneous `1`s; reverse inclusion follows slickly from `recurrent_affFull` since every proper subset of `{0, e_0, …, e_{d-1}}` lies on a hyperplane (`∑ v_i = 1` or `v_j = 0`). Zero hidden weakening! Instantiated at `d = 0`, `b = 2`, and `b = 10, d = 3` in Probe 2E. |
| 8 | B | `subset_hyperplane_of_not_affFull` | L803–820 | Lem 3.2 / §8 L558 | Guarded by `hd : 0 < d` (properly handles `S = ∅` via `extend_grid_basis` extending from `U ⊆ ratCol '' S` inside `grid b d` to `d` affinely independent grid points). |
| 9 | B | `radixDist_le_of_window` | L832–867 | Lem 3.1 / §8 L563 | Exact bound `radixDist b (∑ a_j Y_j) n ≤ (|c| + (b-1) ∑ |a_j|) b^{-L}` via `head_const_block` and `weighted_error`. |
| 10 | B | `window_affFull` | L906–924 | Thm 3.3 / §8 L569 | Every late `ρ`-window (`L ≥ ρ n`) is `AffFull` under `MuFamily b d Y`; handles `d = 0` explicitly. Unconditionally instantiated on `Y = ![1/3]` in Probe 2E. |
| 11 | B | `qIndepOne_of_muStar_all` | L928–951 | §3.3 Rmk / §8 L584 | All nonzero integer combinations satisfying `MuStarLE ... 1` implies `QIndepOne Y` (clearing `r.den` gives integer projection with `radixDist = 0`). |
| 12 | B | `departures_div_log_tendsto` | L1101–1117 | Cor 3.5 / §8 L580 | Proves `Tendsto (departures b Y ac.1 ac.2 N / Real.log N) atTop atTop` for every `ac ∈ normals b d` via `prefixCount_growth` (`ρ = 1/(2K)`). Since `normals b d` is finite, minimum over `H ∈ 𝓗` follows immediately. Unconditionally instantiated on `Y = ![1/3]` in Probe 2E. |
| 13 | B | `chain_has_spanning_window_threshold` | L1185–1263 | Thm 3.7 / §8 L596 | **Exact threshold guard verified:** `0 ≤ ρ_Y`, `ρ_Y < ρ`, `0 < θ`, **`θ < (ρ - ρ_Y) / (1 + ρ_Y)`**. Picks intermediate `r ∈ (ρ_Y, (ρ - θ)/(1 + θ))`, verifies strictly increasing chain + contiguous overlaps `|O_k| ≥ r · p_{k+1}`, proves adjacent deficient windows share a unique hyperplane via `planes_agree_of_overlap` (lifting spanning `Y`-overlap), and contradicts `recurrent_affFull` for `Fin.cons x Y`. Unconditionally instantiated at `d = 0, ρ_Y = 1, ρ = 2, θ = 1/3 < 1/2` in Probe 2E. |
| 14 | B | `chain_has_spanning_window` | L1265–1271 | Thm 3.6 / §8 L589 | Specializes `chain_has_spanning_window_threshold` at `ρ_Y = 0, θ = ρ/2`. Unconditionally instantiated at `d = 0, x = √2` in Probe 2E. |
| 15 | B | `window_affFull_of_mixed` | L1273–1297 | Thm 3.8(i) / §8 L606 | **Exact `ac.1 0 ≠ 0` split verified:** `hmix` quantifies **only** over mixed normals `ac.1 0 ≠ 0`; the non-mixed case `ac.1 0 = 0` is closed directly via `leading_ne_zero_of_overlap` + `window_affFull hb hY hρ`, without even needing sign-matching into `normals b d`. Unconditionally instantiated at `d = 0, x = 1/3` in Probe 2E. |
| 16 | B | `window_multiplicity` | L1306–1418 | Cor 3.4 / §8 L574 | **Quantifier order verified:** `(M : ℕ)` is fixed **before** `∀ᶠ n : ℕ in atTop`. Partitions `[n, ⌊(1+ρ)n⌋₊)` into `Q = (M-1)b^d + 1` disjoint subwindows of width `w = ⌊ρn/Q⌋₊`, each a `ρ/(2Q(1+ρ))`-window; cleanly handles `M = 0` and `d = 0` edge cases. Unconditionally instantiated on `Y = ![1/3], M = 3` in Probe 2E. |
| 17 | B | `obstruction` | L1881–2046 | Thm 3.10 / §8 L615 | **All four conclusions verified:** (0) `QIndepOne ![x, y]` (edited digits avoid `(b-1)^∞` via `hy 1` on edit-free `[t_k, 2 t_k)` gaps; uncountable injective family avoids countable `ℚ + ℚy`; `hy` gives `QIndepOne ![y]`); (1) `∀ ρ > 0, ∃ᶠ n, ¬ AffFull (windowCols b ![x, y] n (⌊(1+ρ)n⌋₊ - n))` (at `n = t_k`, gap `(t_k, ⌊(1+ρ)t_k⌋₊]` is edit-free and lies on diagonal `x_m = y_m`); (2) `∀ C > 0, ∀ᶠ n, ∀ L ≤ C n, ¬ AffFull {v | 2 ≤ count(v)}` (strict monotonicity + `t_{p+1} > (1+C)t_p` ensures at most one edit in `(n, n+L]`, so every off-diagonal column occurs `≤ 1` time); (3) `∀ N, departures b ![x, y] ![1, -1] 0 N ≤ {m < N | ∃ k < N, t k = m + 1}.card` (exact diagonal departure bound along `t`). Hypotheses for `t k = 2^(k^2)` verified unconditionally in Probe 2E. |
| 18 | C | `diffHead_abs_lt` | L89–97 | §4.5 / §8 L657 | Exact `|b^n y - (intPrefix b (x+y) n - intPrefix b x n)| < 1` from `Int.fract ∈ [0, 1)`. |
| 19 | C | `diffHead_step` | L99–104 | §4.5 / §8 L661 | Exact signed-difference recurrence `D(n+1) - b D(n) = d_n(x+y) - d_n(x)`. |
| 20 | C | `distInt_lt_of_agree` | L114–136 | Thm 4.1 / §8 L631 | Agreement over length-`L` window implies `distInt (b^n y) < b^{-L}` (works for all `x, y : ℝ`, including `L = 0`). |
| 21 | C | `exists_agree_of_distInt_lt` | L162–191 | Thm 4.2 / §8 L636 | Attainment: sets `u = max 0 (-δ)`, `x = u / b^n`, making both `b^n x` and `b^n(x+y) - z` lie in `[0, b^{-L})`, uniformly handling `δ > 0`, `δ < 0`, and `δ = 0` (`b^n y ∈ ℤ`)! Verified for `y = 3/4` (`δ < 0`) and `y = 1` (`δ = 0`) in Probe 2E. |
| 22 | C | `agree_uniform_iff` | L193–229 | Cor 4.3 / §8 L641 | Exact equivalence between uniform-in-`x` agreement bound (`∀ᶠ n, ∀ x, ∀ L > ε n, ∃ i < L, d_{n+i}(x+y) ≠ d_{n+i}(x)`) and `(b-1)`-free distance lower bound `b^{-ε n} ≤ distInt (b^n y)`. |
| 23 | C | `distInt_lower_of_muStarLE` | L231–260 | Cor 4.3 / §8 L646 | Absorbs `(b - 1)` from `radixDist` into `ε/2` to deduce the `(b-1)`-free lower bound from `MuStarLE b y 1`. |
| 24 | C | `disagree_div_log_uniform` | L1087–1099 | Thm 4.4 / §8 L650 | **Uniformity in `x` verified:** `∀ᶠ N in atTop, ∀ x : ℝ, K * Real.log N ≤ count(x, N)`. Cut-off depends solely on `(b, y, hy, K)`, never on `x`. Unconditionally instantiated on `y = 1/3` in Probe 2E. |
| 25 | D | `e_pi_log2_algebraicIndependent` | L1515–1590 | §1 / §8 L673 | **Hostile check passed 100%:** Takes `(hS : SchanuelStatement)` explicitly (no axiom). Proves `Transcendental ℚ (Complex.exp 1)` from `hS` at `n = 1, z = ![1]` (`schanuel_exp_one`), then proves `Irrational (Real.log 2)` without cheating via `log 2 = p/q ⇒ (Complex.exp 1)^p = 2^q` (`schanuel_log_two_irrational`), deduces `LinearIndependent ℚ ![1, π i, log 2]`, transfers `3 ≤ trdeg` through relative algebraic closure `algebraicClosure K ℂ` (containing `i`, `exp 1`, `-1`, `2`) using `trdeg_add_eq` + `trdeg_eq_zero`, invokes `isTranscendenceBasis_of_le_trdeg_of_finite`, and pulls back along `Complex.ofRealHom`. |
| 26 | D | `e_pi_columns` | L1592–1595 | §2 / §8 L676 | Explicit `Prop` parameter `hEPi : AlgebraicIndependent ℚ ![Real.exp 1, Real.pi]`, arbitrary offset `s : Fin 2 → ℕ`. |
| 27 | D | `monomial_columns` | L1597–1604 | §2 / §8 L680 | Explicit `Prop` parameter `hS : SchanuelStatement`, injective nonzero exponent map `e`, arbitrary offset `s : Fin d → ℕ`. Instantiated for `(e, π^2)` in base 10 with `s = ![0, 3]` in Probe 2E. |
| 28 | D | `curvePeriod_window_multiplicity` | L1420–1425 | §3 / §8 L687 | Explicit `Prop` parameter `hC : MuFamily b 3 ![Real.pi, Real.log 2, Real.pi * Real.log 2]` (no C-axiom). |
| 29 | D | `e_pi_log2_chain_spanning` | L1606–1611 | §3 (bonus) | Explicit `Prop` parameters `hS : SchanuelStatement` and `hY : MuFamily b 2 ![Real.pi, Real.log 2]`; `Fin.cons (Real.exp 1) ![Real.pi, Real.log 2]` is defeq to `![Real.exp 1, Real.pi, Real.log 2]`. |
| 30 | D | `add_pi_log2_disagree_uniform` | L1119–1124 | §4 (bonus) | Explicit `Prop` parameter `hy : MuStarLE b (Real.pi * Real.log 2) 1`; uniform in `x : ℝ`. |

---

## 5. Independent Read-Only Hail Verification Transcripts

All commands ran strictly read-only in `~/phase38-full-gate` on `Hail` via `ssh hail "tr -d '\r' | bash -s"` (no `lake build`, no file writes on Hail).

### 5.1 Hail Kernel Replay (`leanchecker`)

```text
=== LEAN VERSION ===
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
=== LEANCHECKER ===
Hail leanchecker start: 2026-12-13T15:07:20Z
leanchecker elapsed=6.24s user=2.89s sys=3.38s exit=0
```

### 5.2 Module Visibility & Decidability Probes (Probes 2A & 2B-1)

```text
=== PROBE 2A: MODULE VISIBILITY & DECIDABLE INSTANCES ===
departures : ℕ → {d : ℕ} → (Fin d → ℝ) → (Fin d → ℤ) → ℤ → ℕ → ℕ
normals : ℕ → (d : ℕ) → Finset ((Fin d → ℤ) × ℤ)
def Algebra.trdeg.{v, u_2} : (R : Type u_2) →
  (A : Type v) → [inst : CommRing R] → [inst_1 : CommRing A] → [Algebra R A] → Cardinal.{v} :=
fun R A [CommRing R] [CommRing A] [Algebra R A] => ⨆ ι, Cardinal.mk ↑↑ι
<stdin>:13:9: error: Tactic `unfold` failed to unfold `departures` in
  departures 2 ![0] ![1] 0 0 = 0
<stdin>:18:9: error: Tactic `unfold` failed to unfold `normals` in
  normals 2 0 = ∅
-- Both `disagree_div_log_uniform` and `window_multiplicity` unified cleanly without `open scoped Classical`.

=== PROBE 2B-1: NON-MODULE IMPORTER VISIBILITY ===
NON-MODULE EXIT=0
```

### 5.3 Independent Non-Vacuity Suite (Probe 2E)

Verified unconditionally (and with explicit `Prop` parameters for Part D): concrete `digit` values (`0, 1/2, 1/4, -1/4`), positive & negative `AffFull` and `QIndepOne` witnesses, `recurrent_affFull` and `recurrent_affFull_signed` on `![√2]` with nontrivial offsets, `sparse_sharp` (`d = 0`, `b = 10, d = 3`), unconditional `MuFamily 2 1 ![1/3]` driving `window_affFull`, `window_multiplicity`, `departures_div_log_tendsto`, and `window_affFull_of_mixed`, unconditional `chain_has_spanning_window` and `chain_has_spanning_window_threshold` (`ρ_Y = 1, ρ = 2, θ = 1/3`), `obstruction` hypotheses verified unconditionally for `t k = 2^(k^2)`, `exists_agree_of_distInt_lt` for `δ < 0` (`y = 3/4`) and `δ = 0` (`y = 1`), `disagree_div_log_uniform` on `y = 1/3`, `SchanuelStatement` at `n = 0`, and explicit-premise Part D applications (`e_pi_log2_chain_spanning`, `add_pi_log2_disagree_uniform`, `monomial_columns`).

```text
=== PROBE 2E: CLEAN EXIT-0 NON-VACUITY SUITE ===
Hail non-vacuity start: 2026-12-13T15:14:46Z
ALL INDEPENDENT NON-VACUITY CHECKS PASSED!
nonvacuity elapsed=2.98s user=3.36s sys=1.00s exit=0
=== FINAL GIT STATUS & HASH CHECK ===
?? NormalityChecker/Phase65DecimalEulerEffective.lean
?? NormalityChecker/Phase65EulerVariableLags.lean
?? NormalityChecker/Phase65HigherDegreeCarry.lean
?? NormalityChecker/Phase65JointDigits.lean
?? NormalityChecker/Phase65SharpParity.lean
4ec3f4fce69cb12e26764799616f3d7bdddaafcead160a949e887f81b2e68b24  NormalityChecker/Phase65JointDigits.lean
cf06ca2c1cc9981e58cc912afcb8262cb6b7198daef33227cb8da8c4f2bf45f2  .lake/build/lib/lean/NormalityChecker/Phase65JointDigits.olean
```

### 5.4 Complete Exhaustive Constant & Axiom Audit Transcript (`288/288` Constants)

Bidirectionally cross-checked `env.constants` (`getModuleIdxFor? name == some idx`) against `env.header.moduleData[idx.toNat]!.constNames` via `import all NormalityChecker.Phase65JointDigits`, asserting `isUnsafe == false`, zero `.axiomInfo` declarations, and `collectAxioms name ⊆ {propext, Classical.choice, Quot.sound}` for every constant.

```text
Hail exhaustive audit start: 2026-12-13T15:10:06Z
=== ALL CONSTANTS (288) ===
theorem | NormalityChecker.Phase64MonicQuadraticAndWindows.radixDist.eq_1 | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.AffFull | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.AffFull._proof_1 | [propext]
definition | NormalityChecker.Phase65JointDigits.MuFamily | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.QIndepOne | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.Recurrent | [propext, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.SchanuelStatement | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.SchanuelStatement._proof_1 | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.add_pi_log2_disagree_uniform | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.agree_uniform_iff | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.chain | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.chain._proof_1 | [propext]
definition | NormalityChecker.Phase65JointDigits.chainStep | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.chainStep._f | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.chainStep._sunfold | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.chainStep._unsafe_rec | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.chainStep.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.chainStep.eq_2 | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.chainStep.match_1 | []
theorem | NormalityChecker.Phase65JointDigits.chain_has_spanning_window | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.col | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.col.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.curvePeriod_window_multiplicity | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.departures | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.departures_div_log_tendsto | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.diffHead_abs_lt | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.diffHead_step | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.digit | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.digit.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.disagree_div_log_uniform | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.distInt_lower_of_muStarLE | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.distInt_lt_of_agree | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.e_pi_columns | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.e_pi_log2_algebraicIndependent | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.e_pi_log2_chain_spanning | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.eventually_mem_recurrent | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.exists_hyperplane_of_not_affFull | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.fract_eq_tsum_digit | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.monomial_columns | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.normals | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.obstruction | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.qIndepOne_of_independentModAlgebraic | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.radixDist_le_of_window | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.recurrent_affFull | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.recurrent_affFull_signed | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.sparse_sharp | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.subset_hyperplane_of_not_affFull | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.windowCols | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.window_affFull | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.window_affFull_of_mixed | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.window_multiplicity | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.affFull_iff_affineSpan | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.affFull_iff_affineSpan._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.affFull_mono | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.affFull_off_hyperplane | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.affineIndependent_ratCol_iff | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.agree_uniform_iff._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.algIndependent_of_complex_adjoin_trdeg | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chainEnd | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_10 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_11 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_12 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_13 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_14 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_3 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_4 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_5 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_6 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_7 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_8 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_9 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.cons_col_dot | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.deficient_of_card | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.departures.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.departures_div_log_tendsto._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.departures_div_log_tendsto._proof_1_3 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.departures_div_log_tendsto._proof_1_4 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_head | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_lt | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_lt._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_ofDigits | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_ofDigits._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_zero_of_head | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_zero_of_head._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_zero_of_head._proof_1_2 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_zero_of_head._proof_1_3 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_zero_of_head._proof_1_4 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.disagree_div_log_uniform._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.disagree_div_log_uniform._proof_1_2 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.distInt_le_abs | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.distInt_lower_of_muStarLE._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.distInt_lt_of_agree._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.distInt_lt_of_agree._proof_1_2 | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.dotLinear | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.dotLinear._proof_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.dotLinear._proof_2 | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.dotPlane | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.editedDigits | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.editedDigits.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.endpoint_le | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.endpoint_mono | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventual_chain_geometry | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventual_chain_geometry._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventual_fixed_window | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_mem_recurrent_of_finite | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_off_plane | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_off_plane._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_radix_beats_constant | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_radix_beats_constant._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_radix_beats_constant._simp_1_2 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_sparse_gap | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_1 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_2 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_3 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_4 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_5 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_6 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_7 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_algIndependent_in | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_distInt_eq | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_grid_normal | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_grid_normal._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_int_scale | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_primitive_normal | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_primitive_normal._simp_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.extend_grid_basis | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.extend_grid_basis._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.extend_grid_basis._proof_1_2 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.extend_grid_basis._proof_1_3 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.extend_grid_basis._proof_1_4 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.extend_grid_basis._proof_1_5 | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.grid | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.grid._proof_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.grid.eq_1 | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.gridBases | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.grid_affFull | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.grid_affFull._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.grid_affFull._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.head_const_block | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.head_const_block._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.head_const_block._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.head_error | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.leading_ne_zero_of_overlap | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.lt_endpoint_add_one | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.mem_dotPlane | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.mem_grid | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.no_sparse_edit | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.no_sparse_edit._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.no_sparse_edit._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.no_sparse_edit._proof_1_3 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.normals._proof_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.normals.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.normals_nonzero | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.not_countable_range_subsets | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_17 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_18 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_19 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_20 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_21 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_22 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_23 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_24 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_25 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_26 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_27 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_3 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_4 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_5 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_9 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._simp_1_15 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._simp_1_16 | []
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction.match_1_10 | []
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction.match_1_13 | []
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction.match_1_7 | []
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_lt_one_of_small | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_lt_one_of_small._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_lt_one_of_small._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_lt_one_of_small._proof_1_3 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_2 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_3 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_4 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_5 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_6 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_7 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_8 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.planes_agree_of_overlap | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.planes_agree_of_overlap._simp_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_10 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_11 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_12 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_13 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_14 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_15 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_16 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_17 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_18 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_4 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_5 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_6 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_7 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_8 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_9 | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.primitiveNormal | []
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_algebraicIndependent | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_2 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_3 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_4 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_5 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_6 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_7 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_8 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.radixDist_le_of_window._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.radixDist_le_of_window._simp_1_3 | [propext, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ratCol | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ratCol_injective | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._proof_1_2 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._proof_1_4 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._proof_1_5 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_10 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_11 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_12 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_3 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_6 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_7 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_8 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_9 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.scaled_error_tendsto | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.scaled_error_tendsto._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.schanuel_exp_one | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.schanuel_log_two_irrational | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.schanuel_log_two_irrational._proof_1_1 | [propext, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits._proof_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits._proof_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits._proof_3 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits._proof_4 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits_small | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits_small._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits_small._proof_1_3 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits_small._proof_1_5 | [propext, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparsePlace | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparsePlace.eq_1 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparsePlace_injective | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparsePlace_injective._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_positions_distinct | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_positions_distinct._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_real_injective | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_real_injective.match_1_1 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_sharp._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_sharp._proof_1_2 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_sharp._proof_1_3 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_sharp._proof_1_4 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.weighted_error | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.weighted_error._simp_1_1 | []
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_affFull._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_affFull._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_affFull_of_mixed._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_in_grid | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_14 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_15 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_16 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_17 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_18 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_19 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_20 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_21 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_5 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_6 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_10 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_11 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_12 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_13 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_7 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_8 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_9 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_spans_zero | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.Real.ofDigitsTerm.eq_1 | [propext, Classical.choice, Quot.sound]
EXHAUSTIVE AUDIT PASSED: total=288/288, theorems=258, defs=30, other=0, unsafe=0, customAxioms=0, badAxiomDeps=0
exhaustive_audit elapsed=3.20s user=2.28s sys=0.96s exit=0
```
