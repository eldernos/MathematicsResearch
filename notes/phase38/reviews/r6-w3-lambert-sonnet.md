# R6-Sonnet: cross-provider review of the Wave III Lambert exploitation note (Sol)

**Reviewer:** `R6-Sonnet` (Claude Sonnet 5.5, high effort), Phase 38 §11.
**Targets:** [`notes/phase38/w3-lambert-exploitation-sol.md`](../w3-lambert-exploitation-sol.md) and [`scripts/phase38_lambert_exploitation_sol.py`](../../../scripts/phase38_lambert_exploitation_sol.py), commit `fbab01b`. Line numbers below refer to that commit.

**Scope statement.** This is a cross-provider AI review. It is **not** independent human peer review and does not change any evidence label. I re-derived the new Wave III mechanisms from first principles and re-ran the replay. I did **not** re-derive the inherited Phase 36/37 CRT comparison, the Selberg and band-Bonferroni exponent theory, or the Wave I packet-charge lemma; these were treated as inputs, as the note itself treats them.

## Verdict

**ACCEPT WITH REVISIONS: 0 Critical, 4 Moderate, 7 Minor.**

I found no unsound step and no uncharged event in the four target claims. Every headline number replays, and I reproduced three of them by independent code. The Moderate items are status-accuracy and proof-exposition defects, not errors in the stated theorems. They matter because two of the headline claims lean on one mechanism each that the prose describes only briefly.

| # | Target | Result |
|---|---|---|
| 1 | Signed binary simple nonnormality: `E_+(2^k)` for `k ≥ 17`, `E_+^*(2^k)` for `k ≥ 15` | Replays. No uncharged event found at the 0.001125 margin. Two mechanisms are load-bearing (see §2). |
| 2 | Base 4 and base 8 simple nonnormality of `E_+^*(8)` | The argument is sound as a paper proof. Two exposition gaps (M2). |
| 3 | `D⁺` bounds for `E(4)`, `E(8)`, `E(16)`, `E*(2)` | Replay and independent checks agree. Each bound sits exactly between two consecutive single-one periodic orbits (§4). |
| 4 | Replay | Exit 0, 113 s on Hail (the note reports 124.25 s). Every printed number matches the note. |

## 1. Replay (item 4)

I copied `scripts/` to Hail and ran `python3 -B scripts/phase38_lambert_exploitation_sol.py` under Python 3.14.4. The command exited 0 in 1 m 53 s and ended with `PASS: 7 repository modules AST-audited for zero floats; all exact comparisons passed`.

- **Number match.** I compared every figure in the table at note lines 52–76 and in the display at lines 9–14 against stdout. All match, including both endpoints of every enclosure. The ledger sums close to within rounding:
  - ordinary `k=17`: 0.566428501 − 0.020310531 − 0.012753864 − 0.009237257 − 0.034240719 − 0.000000103 + 0.011238967 = 0.501124994, printed as 0.501124998 (outward-rounded);
  - squarefree `k=15`: the same sum gives 0.50177085, printed as 0.501770854.
- **Dependency closure of the AST audit.** Imports of the seven audited files close over those seven files (`phase36_eplus_asymmetry`, `phase36_lambert_ordinary_sol`, `phase36_w2_lambert_discrepancy`, `phase37_ordinary_squarefree_sol`, `phase37_signed_descent_sol`, `phase38_lambert_closure_sol`, and the script).
- **Rounding directions** (all in the right direction):
  - `signed_cdfs` (script L22–39) uses floor division for lower CDF bounds and `ceil_div` for upper bounds.
  - `small_mark_masses` (L110) floors.
  - `void_coefficients` rounds majorant coefficients up and minorant coefficients down after the Poisson factor is multiplied in.
  - `polynomial_upper` (L332–338) is an exact Taylor enclosure with `max(0, ·)`.
  - Printing uses `down`/`up` only for display, and every assertion is on exact `Fraction`s.
- **Float-audit blind spot (m5 below).** The AST audit rejects float literals and `float()`/`complex()` calls. It does not detect `int / int` or a negative integer power, either of which silently yields a float. I found no such expression in the new script, and a stray float would crash `down`/`up`, so I judge this a hardening point only.

## 2. Signed thresholds, `k ≥ 17` and `k ≥ 15` (target 1)

### 2.1 What I audited

I checked the following structural claims against the Wave I packet-charge lemma (events 1–6 of `w1-lambert-closure-sol.md` L41–47).

- **Injectivity.** `(m,h) → j = q0 − a − 1 − h` is injective across horizons, because a cut `j` has a unique first anchor, hence a unique `h`. So summing `hits` over horizons does not double count.
- **Spacing (note L22, L26–32; script L43–59, L133).** At fixed `h`, two selected anchors `q < q'` satisfy `q' − q ≥ h`. The reason is the "no rival anchor in `[j+a+2, q0−1] = [q0−h+1, q0−1]`" condition of the Wave I lemma. This is a rival-anchor exclusion, not the opponent guard as the note wording suggests (m1). For a fixed far opponent the `i`-th nearest selected anchor is at distance at least `D + ih`, so the charge is `Σ_i min(1, U·2^{W−D−f−ih})`. `spaced_kernel` computes this exactly (`full` count plus `value·2^h/(2^h−1)`). The layer sum in `spaced_charge` is valid: the kernel is increasing in `W`, `W ≤ u`, and the last layer uses `K(185) − K(24)` times `P(W > 24)`. The right-bad factor `bad_spacing = 2^{h−1}/(2^h−1) = (1/2)/(1−2^{−h})` (L228) is the same geometric sum started at distance 1. Taking the per-group minimum of the paired and spaced bounds is valid, since each bounds the same expectation.
- **Exact marks 1, 3, 5 (note L34; script L89–135).** Partitioning the opponent population by exact odd mark and applying concavity in `U` group by group is valid (Jensen; the partition is independent of `W`). I checked the mass inputs numerically:
  - Euler products give `E[odd τ(r)] = 1.40246`, so the positive magnitude is 0.70123 ≤ 0.702 and the negative magnitude is 0.51908 ≤ 0.52.
  - Code masses (positive 0.41981 / 0.06823 / 0.004556 for marks 1/3/5; negative 0.17137 / 0.05742 / 0.008625) are all below float estimates of the true masses (0.42125 / 0.06923 / 0.004572 and 0.17196 / 0.05793 / 0.008654). So they are valid lower bounds, with the intended `1 − 1/192` and `e < 12` losses.
  - The residual-group magnitude `0.702 − Σp·u` is a valid upper bound, and `mass × K(magnitude/mass)` is monotone in `mass`, so using the upper bound on residual mass is conservative.
- **Two small squarefree opponents (note L40–46; script L139–158).** I re-derived the inequality. With `x_i ≤ 1/2` and `z < 1/3`, `4Σ_{i<i'}x_i x_{i'} ≥ 2S(S − 1/2)` with `S = 1 − z`. Hence `4Σ_{i<i'}x_i x_{i'} + 3z ≥ 1 + 2z² ≥ 1`. Together with `1 ≤ 3z` when `z ≥ 1/3`, and a unit indicator otherwise, this gives `1[tail ≥ 1] ≤ #units + 4Σ pairs + 3z`. The weights check out: `pair_weight = far_kernel(1, first−cap−1)²/8 = X²/2` with `X = Σ_d min(1/2, 2^{cap−d−f})`; the `o²/k²` factor from two tagged opponents appears after the later `/k`; the diagonal (equal-column) term is included.
- **Core companion (script L177–189).** The band `[L,R]` inner-interval argument is valid. The escape count `(L−W)_+ + (W−R)_+` per source is correct, and it reduces to the Wave I formula at `gap = 0`.
- **Void polynomials.** The `(−1)^j c_j ≥ 0` sign pattern is asserted for every grid, and the factor parity is consistent for tags 1, 2 and 3 (tag 3 flips parity, and `triple_grids` flips the factor type accordingly). The exponent inequalities `Jγ + (E_band+1)/u < 1` hold at `u = 185`, `γ = 1/24`. The thinnest is order 11, with `0.99827`; order 3 has `0.99527`.

### 2.2 Ablation: which new mechanisms carry the thresholds

The load-bearing mechanisms are exact marks for ordinary `k=17` and the squarefree pair term for squarefree `k=15`. I re-ran `signed_bound` on Hail with single mechanisms disabled.

| Variant | Ordinary `k=17`, `f₀⁻` lower bound | Squarefree `k=15`, `f₀⁻` lower bound |
|---|---:|---:|
| baseline | 0.501124998 | 0.501770854 |
| no exact marks (single residual group) | **0.497773 (fails)** | n/a |
| no spacing | 0.501124998 | 0.501770854 |
| no core companion | 0.501124998 | 0.501770854 |
| floor 3 removed (floors 1, 2 only) | 0.501124998 | 0.501770854 |
| only the original lower/upper void grids | 0.500311 | 0.501021 |
| no three-tag pair term | n/a | **0.494663 (fails)** |

With spacing, the core companion and floor 3 all removed, every `k` in the claimed band still gives `f₀⁻ > 1/2` from the new bound alone. That is 18–29 for ordinary and 16–29 for squarefree, with no fallback to the legacy bound. So spacing, core-companion and floor 3 cannot flip any headline claim. They enlarge the proof surface without contributing to the stated thresholds (m3).

### 2.3 Adversarial search for an uncharged event of size ≥ 0.0012

I enumerated every way an anchor can fail to dominate at a certified cut.

- **Anchor miss (`W < f`).** Charged as `s·F_{f−1}/k` per horizon.
- **Anchor overshoot (`W ≥ a+1+h`).** Charged once per anchor as `(W−a−1)_+`, using the upper CDF at `high[:a+1]`.
- **Left good-opponent spill.** Charged `E(b+1−W)_+` once per opponent.
- **Bad opponents in the strip.** Charged `(a+1)·bad/k`.
- **Near opponents `[j+b+2, q0+Δ+1]`.** Excluded by the guard event, so their nominal columns cannot be inside.
- **Far good and right bad opponents.** Charged by the capped, spaced and pair estimates, with the shared threshold.
- **Opponent mark.** A source with odd mark `U` has tail at most `U·2^{j−q_t}`, so its load against the anchor floor is at most `U·2^{W−d−f}`.
- **Opponents at columns beyond the cut.** Contribute nothing once their least column is at most `j`.
- **`W ≤ u` is deterministic** (`m ≤ M`), so the cap at `SIGNED_CUTOFF = 185` loses nothing.
- **Horizon cutoff.** `T_MAX` and the early `break` only discard hits (conservative).
- **`W > 24` tail.** The residual-group call uses `wave1.far_profile`, whose `U = 200` range pairs survival `1 − F₂₄` with kernel increments up to `W = 200`. This is conservative (m6).
- **Thinning** to the tracked mass `p_m ≤ (true mass)` is legitimate by independent thinning.

I found no event with a missing charge, and no rounding direction that is wrong. The 0.001125 margin is therefore supported by exact rational arithmetic and by the correctness of the inherited Phase 36/37 inputs, which I did not re-derive. The residual risk is in those inputs: for example the order-11 exponent slack of 0.0017 assumes the Phase 36 exponent `E_band + 1` is the complete requirement.

## 3. Base-4 and base-8 simple nonnormality of `E_+^*(8)` (target 2)

**Argument (note L82–113).** Each source is one signed unit at column `3m − t(m)`, so the unit density is exactly `1/4`, and the NAF block floors at lengths 2 and 3 are both `1/4`. These floors are kernel-verified: `naf_block_floors` in `SignedBorrowClosure.lean` gives `1/4, 1/4, 9/32`. Reitwiesner NAF existence and minimality are kernel-verified in `NormalityChecker/NafGeometricTransfer.lean` (registry entry GF-44). A strict saving on a positive density of columns therefore forces non-uniform aligned blocks in bases 4 and 8.

**Steps I re-derived.**

- **Paley–Zygmund bound.** `E Y ≥ λ^m/2` and `E Y² ≤ 2m! λ^m (1+λ)^m` give `P(X ≥ m) ≥ (λ/(1+λ))^m /(8·m!) = 5^{−m}/(8·m!) ≥ 1/(8^{m+1} m!) ≥ 2^{−43m−3}`. The overlap bound `Σ_i C(m,i)² i! λ^{2m−i} ≤ m! λ^m (1+λ)^m` holds because `1/(m−i)! ≤ 1`.
- **Discarded-column bound.** `(log(1/β))^L/L! ≤ (3·160/L)^L ≤ 2^{−30L}` with `L = 3m/2`, and `30L = 45m ≥ 43m + 4`. All three inequalities are asserted in `check_radices` (L409–410).
- **NAF compression.** The sum has `|S| ≤ m·2^{L−1}`, so its NAF has length at most `L + 42` and weight at most `⌈(L+42)/2⌉ < m`, with a large saving per group (about `m/4 − 21`). The assertion at L412 is correct.
- **Overlaps and mixed signs.** Overlapping replacement spans, and mixing replaced and untouched units, are handled by the triangle inequality on the number of units, followed by normalization of the multiset to digits in `{−1,0,1}` (each carry step lowers the count) and then NAF minimality. The prefix boundary loss is `O(log N)`.
- **Lower density and strictness.** Using dyadic source blocks with per-block cutoffs, complete blocks cover at least half of any long prefix, so the lower prefix density is at least `2^{−43m−4}/2`. This is positive and independent of `N`.
- **The tie is real.** The raw density is `(1/2 + 1/4)/3 = 1/4` exactly, so any positive saving is strict.

The remaining gap, M2 in §5, is about exposition, not correctness.

## 4. Sharpened discrepancy bounds (target 3)

### 4.1 `E(4)`, `E(8)`, `E(16)` against single-one periodic orbits

I computed the exact extreme-arc discrepancy `D_T` of the orbit of `1/(2^T−1)` by Fractions over all cyclic point blocks, and the implied run-density threshold `t₀ = (occupancy − C/k)/(G−1)` from the replay's occupancy floors, with `C = 1.339116`.

| Series | Bound | `t₀` | Largest allowed `T = ⌊1/t₀⌋` | `D_T` (allowed) | `D_{T+1}` (excluded) |
|---|---:|---:|---:|---:|---:|
| `E(4)`, `G=13` | 0.878996330 | 0.022438 (≈ 1/44.57) | 44 | 0.877841 | 0.879861 |
| `E(8)`, `G=11` | 0.821966245 | 0.038512 (≈ 1/25.97) | 25 | 0.817500 | 0.822115 |
| `E(16)`, `G=10` | 0.805660805 | 0.043949 (≈ 1/22.75) | 22 | 0.801137 | 0.807065 |

Each bound lies strictly between the allowed orbit and the first excluded one, so each is sharp against this family. There is no contradiction with any surviving periodic orbit, and the old Wave I bottleneck `1/(2^46−1)` (`D₄₆ = 0.881793`) is now excluded for `E(4)`.

**BA-70.** The barrier (floor `≤ 1/59` cannot give `D⁺ ≤ 0.9`) is bypassed exactly as its `bypass_conditions` allow: the new proof adds the second-bit occupancy and capped zero-run floor (`t₀ ≈ 1/44.6 > 1/59`), not transition floors alone. The BA-70 witness orbits at `T = 59, 135` fail the capped-run floor. The bounds are also below the GF-178 values (`E(8) < 0.869`, `E(16) < 0.844`).

**Two-bit visibility (note L119–121).** The union of the two eligible intervals is `[j+1, j+G+e]` when `G ≥ e` (`e ≤ 4`, `G ≥ 4`). The escape cost is independent of `e`. The `extra = E e` enclosure is `± 4·missing` since `e ≤ 4`, and the unknown intensity is covered by a Taylor enclosure over the intensity interval.

### 4.2 `D⁺(E*(2); 2) ≤ 1 − 13×10⁻¹²`

I reproduced the critical calculation independently (central moments of Poisson(`2^{30}`) up to order 6 in exact `Fraction`s):

- `E g = 1.4742393`, `E g² = 25.381217`, so the Cauchy–Schwarz deficit is `0.0856295`.
- The guard void is `4.228×10⁻⁷` and the transport and terminal charges are `225/4096 + 1/512`.
- The certified density is `0.0287443398` (the note prints 0.028744339), and `0.0287443398/2^{31} = 1.33851×10⁻¹¹ ≥ 1.3×10⁻¹¹`.

I also re-checked the logic:

- the summed recurrence `Σd = S + c_{j+v} − 2c_j − Σ_mid c_i` gives `S ≥ v − c_{j+v}` for an all-ones first half;
- the zero-carry propagation argument gives `S ≥ v + 1 − c_{j+v}` for an all-zero word whose second window is raw-nonempty (S_v(j+v) > 0);
- the three tests are combined by a union bound (deficit minus Markov transport minus Markov overflow minus guard void);
- `{g > 0} = {x < 0}`, so Cauchy–Schwarz applies, and `poisson_expectation` expands in falling factorials with the correct sign and error handling;
- `2·160·ln 2 + v·trim + 1/4 < 225` holds.

For the arc lemma, a chain of `H` hits forces `|v_n| ≤ 2^{−(H+1)}` (each lift doubles), hence a constant word of length `H`. The count "at most `H` windows per excluded cut" then gives excluded fraction at least `δ/H`. This is a simpler and cleaner route than the geometric-progression sentence in the note (m4). The bound is consistent with single-one orbits: `D_T ≈ 1 − (log₂T + 1)/T` stays below `1 − 1.3×10⁻¹¹` for all `T ≤ 2v/0.0287 ≈ 7.5×10¹⁰`.

## 5. Findings

**Critical: none.**

### Moderate

| ID | Location | Diagnosis | Repair |
|---|---|---|---|
| **M1** | note L180 (also L115) | The Open paragraph lists the ordinary `E_+(8)` classifications "in bases 64 and 128" as open. By Wave I (`w1-lambert-closure-sol.md` L13, L85), the open range for ordinary `E_+(8)` is bases `2^ℓ` with `2 ≤ ℓ ≤ 7`: the floors at `ℓ ≤ 5` (`1/4, 1/4, 9/32, …`) lie below the budget `0.303977546` just as those at `ℓ = 6, 7` do, so nothing in the new note decides them. A reader can infer that bases 4–32 are resolved. | State "ordinary `E_+(8)` in bases `2^ℓ`, `2 ≤ ℓ ≤ 7`"; keep L115's "bases 64 and 128 need saving greater than 0.007102546 / 0.002638260" as the conditional refinement. |
| **M2** | note L92–113, script L402–414 | The base-4/8 proof depends on the Phase 37 finite-order comparison at order `r = 2^{41}` and log-band degree `m₀ = 64r + 128 = 2^{47}+128`. The replay checks only scalar inequalities in `comparison_parameters` and `check_radices`, not the comparison itself. Two points are asserted rather than argued: (a) the strip width must exceed `~m²` for `m = 2^{40}` distinct sources in one column, which holds only as `M → ∞` with `r` fixed (the diagonal terms are `O(m²/√(log log M))`); (b) the same-column count merges both signs and the residue constraint `t ≡ −q (mod 3)` with the parity classes (positive `m` odd, negative `4 | m`). Also, NAF minimality (kernel-verified in `NafGeometricTransfer.lean`) and normalization of a multiset of units to `{−1,0,1}` digits are used but not cited. | Add a lemma stating the Phase 37 comparison at arbitrary fixed order with its error terms, a sentence that `M → ∞` is taken after fixing `m, r, β, γ`, and a citation to the Reitwiesner minimality theorem and `naf_block_floors`. |
| **M3** | note L40–46 vs script L139–158 | The squarefree `k=15` result **depends on §1.2** (without the three-tag pair term the bound is 0.494663 < 1/2, §2.2), yet the prose differs from the code in two ways. (i) The prose says a load is "at least 1 or at most 1/2" and charges loads at least 1 as units. The code additionally charges loads `≥ 1/2` as units for sources with `W > cap` (`cost = w − first + 2` and `z`-term `6·2^{w − max(first, w+2)}`). The code is valid and tighter, so it is not a soundness bug, but the proof as written does not match what is verified. (ii) The three-tag comparison runs the Selberg upper bound at odd total orders 3–11 and the log-band lower bound at even orders 4–10, a parity swap relative to Wave I. The note justifies it in one sentence (L46). The replay does assert the tail `< 1/2` and the exponent inequality at each order, so the numerical side is verified. | Rewrite L40–46 to match the code (units at `1/2` for `W > B`; `z`-term `3·Σ(loads ≤ 1/4)`). Add a sentence on why Selberg upper and band lower bounds hold at both parities, and that `UPPER_U[order//2 − 1]` is reused for odd orders (e.g. `u = 3` for orders 2 and 3). |
| **M4** | note L113 | "At every block length the symmetric free-end two-state floor is sharp" is a paper claim; the replay checks only lengths 2, 3, 6, 7 and `counts[0,1] == counts[1,0]` (script L402–433). It does not check that the crossing multigraph is connected or handle the two-component case. The claim is limitative (no theorem depends on it) but it carries the label "Paper proof + Finite certificate". | Either restrict the label to lengths 2, 3, 6, 7 or add the connectivity and component check; state which part is paper-only. |

### Minor

| ID | Location | Diagnosis | Repair |
|---|---|---|---|
| m1 | note L22 | The spacing is attributed to the "guard", but it comes from the rival-anchor exclusion `[j+a+2, q0−1]` of Wave I condition (1), which excludes anchors at distance `1 … h−1`. | Reword: "no rival anchor in `[q0−h+1, q0−1]`". |
| m2 | script L101; note L34 | `Σ_{p>97} p^{−2} < 1/192` is used (`1 − F(1, 2·96)`) but not asserted. It is true: the sum is about 0.00182, and a rigorous bound is `Σ_{n ≥ 99, n odd} n^{−2} < 1/196 < 1/192`. | Add `assert` with the elementary bound. |
| m3 | note L26–36, L36 | Spacing, the three-mark floor `f = 3`, and the core-occupancy companion are not load-bearing (§2.2). They are included in the min/max, so they must be valid (I found them valid), but a reader will think they carry the thresholds. | State that they are auxiliary and that the bounds hold without them. |
| m4 | note L155 | The "fixed-sign geometric progression with maximum `ℓ/(1 − 2^{1−H}) < 1/2`" sentence is hard to follow. A direct argument works: a chain of `H` hits forces `|v_n| ≤ 2^{−(H+1)}`, hence a constant word. | Replace by the direct argument; keep `ℓ < 1/4`. |
| m5 | script L436–446 | The zero-float audit does not detect `int / int` or a negative integer power. | Add an AST pass for `ast.Div` and `ast.Pow` on non-`Fraction` operands, or assert `isinstance(x, Fraction)` on printed values. |
| m6 | script L131 | The residual group uses `wave1.far_profile`, which ranges `W` to `U = 200`, inconsistent with the cap `185` used elsewhere. It only over-charges (survival `1 − F₂₄(185)`, which is about 10⁻⁹) and does not affect soundness. | Pass `SIGNED_CUTOFF`, or note it. |
| m7 | `docs/registry`, `notes/phase38/research-ledger.md` | The new results (signed thresholds `17`/`15`, base 4/8 of `E_+^*(8)`, the four discrepancy bounds) are not yet registered. `AGENTS.md` requires registry entries with permanent identifiers, `portal.py build` and `check`, and README updates. | Register before the wave is closed; do not change any `BC-xx` status from these results. |

## 6. Other notes

- Evidence labels are consistent with the note's claims: Paper proof + Finite certificate for the thresholds and discrepancy bounds, Kernel-verified only for the NAF floors and signed-floor recurrence.
- The note correctly keeps binary `E_+^*(8)` (`k=3`) open (`[0, 0.985644679]`), and states that finite orbit counts enter no theorem.
- Under the `AGENTS.md` benchmark rule, no `BC-xx` or `BF-xx` status should change on the strength of this note or of this review: neither is a published theorem, and cross-model review is not independent human peer review.

## 7. Commands used

```text
ssh hail 'cd /tmp/r6run && python3 -B scripts/phase38_lambert_exploitation_sol.py'   # exit 0, 113 s
python (Fractions) D_T for single-one orbits T = 21..49                              # §4.1 table
python (exact Poisson central moments to order 6)                                   # §4.2 reproduction
ablation runs of signed_bound on Hail (no spacing / no marks / no core / floors 1,2 / reduced grids / no triple)
```

No file other than this review was changed in the repository.
