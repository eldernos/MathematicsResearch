# Phase 36 Wave II, R5: adversarial audit of `W1-JK-Sol` and `W1-B-Sol`

Reviewer: Claude Sonnet 5.5 (High), cross-provider reconstruction slot R5. Baseline: worktree `t3/audit-cap2-lambert-proofs` at `9b5617d`.
Scope: [w1-cap2-reciprocal-sol.md](../w1-cap2-reciprocal-sol.md) (Tracks K, J) and [w1-lambert-ordinary-sol.md](../w1-lambert-ordinary-sol.md) (Track B), against the inherited lemmas in [phase35/constructions-and-reciprocals.md](../../phase35/constructions-and-reciprocals.md), [phase34/rectangle-followup.md](../../phase34/rectangle-followup.md), [phase34/constructive-normality.md](../../phase34/constructive-normality.md), [phase34/reciprocal-modular.md](../../phase34/reciprocal-modular.md), [phase35/lambert-aggregation.md](../../phase35/lambert-aggregation.md), plus the GF-136 and GF-106 passages they cite.
This is a cross-model review. It is not independent human peer review. No benchmark status, registry entry or Lean declaration was touched.

## Verdict

| Note | Verdict | Critical | Moderate | Minor |
|---|---|---|---|---|
| `W1-JK-Sol` (K1, K2, K3, J) | **Sound. Accept after two statement-level repairs.** | 0 | 1 | 4 |
| `W1-B-Sol` (ordinary Lambert) | **Sound. Accept after two statement-level repairs.** | 0 | 2 | 2 |

I found no error that invalidates a headline claim. Every Moderate item is a displayed inequality or hypothesis that is false or unsupported *as written*, with a one-line repair. I reconstructed the central arguments independently (shell assignment, the K1 return bound, the reverse martingale, the K3 template and the Lambert numerics). Inherited external inputs (Li's oscillatory estimate, Matomäki–Radziwiłł, the GF-106 sieve and GF-136, the GF-152 §2–3 chaining) were *not* re-proved. They are used with the same hypotheses as in the cited notes.

## How this was checked

- Read both notes, both scripts and the inherited lemmas.
- Ran `python -B scripts/phase36_cap2_reciprocal_sol.py` and `python -B scripts/phase36_lambert_ordinary_sol.py` to completion (exit 0). Every printed number quoted in the notes matches: 35 Stoneham packets; Euler `S=307819`, `W±=500998/499002`, excess `347057/345124`, counts `53731/53459`; 57 cubic events and the 13-entry capped profile; 4,082 aligned blocks and 288 grid checks; Lambert one/carry counts at all stretches (`9933/3435`, `493041/176415`, `251847/417611`, …); `coverage > 8311/10000`, `transition ≥ 1347/125000`, `D⁺ ≤ 1524526133/1638400000`, floor `> 10^-61`.
- **Provenance caveat:** these ran under Windows Python 3.13 in the review worktree (integer and `Fraction` arithmetic only), *not* as a Hail replay. They are not Linux/Hail verification in the sense of `AGENTS.md`.
- Wrote three independent checks, run in the scratchpad (not committed):
  - an independent vectorised recomputation of the mod-27 cubic event list at `a = 5, 6` (full triple loops, no divisibility prefilter);
  - a direct check of the K1 impossibility identity for `s = 1..8`, `k = 1..6`;
  - an independent recomputation of the Lambert coverage and displacement constants.

## Findings

Severity: **Critical** = headline claim fails; **Moderate** = a stated step or hypothesis is wrong or unsupported as written, headline survives; **Minor** = wording, scope, robustness or process.

### Moderate

**R5-B-1 (Moderate). Lambert §4: the displayed coverage bound does not imply the transition floor.**
The note displays `O > 0.8311` and then asserts the lower transition frequency is `(O − C/2)/15 > 10776/10^6`. With `C/2 ≤ 0.669558`, `0.8311` only gives `(0.8311 − 0.669558)/15 = 0.0107695 < 0.010776`. The exact value (recomputed) is `O = 0.83121355…`, giving `c = 0.01077704`, which passes. The script asserts the exact quantity, so the claim is true but the chain in the prose is invalid. The margin over `0.010776` is only `1.0·10^-6`, so rounded constants matter.
*Repair:* state `O > 0.8312` in the note and in the script's `coverage > Fraction(8311, 10000)` assertion and printout. Then `(0.8312 − 0.669558)/15 = 0.0107761 > 0.010776`, and the strict-rational chain is closed. For reference, the displacement bound is `2.249321 < 2.2494` (margin `8·10^-5`) and `V = 1.58144`.

**R5-B-2 (Moderate). Lambert §3: the `O(1/W)` carry-recovery display is stated without the hypothesis it needs.**
`limsup E_N(c_j − c_j^{(W)}) ≪_{a,k} 1/W` is displayed for all `a, k`. The proof takes `r = ⌊W/2⌋` and uses `P_N(x_j < 2^{-r}) = O(1/r)`, which is the zero-run upper-frequency estimate and holds only when `ρ_a = C_a/k < 1` (the "Consequences when ρ_a<1" paragraph). For `a = 1, k = 1`, `ρ_1 > 1`, and the note itself says the full-recovery deductions are open there (Phase 35 only has the qualitative one-sided statement). So the display is unsupported at `k = 1`.
*Repair:* prefix the display with "if `ρ_a < 1` (for `a = 1`: `k ≥ 2`)", and add "for `ρ_a ≥ 1` only the qualitative Phase 35 statement is available".

**R5-JK-1 (Moderate). K3 cubic template: the threshold `a ≥ h+1` is not the threshold for the capped-drop conclusion.**
The event bijection (every surviving triple has all valuations `≥ f = a − h − 1`; template at `a' = h+1` rescaled by `D = 27^f`) is correct for all `a ≥ h+1`. I verified it independently at `h = 3`, `a = 5, 6` (57 events, exact match). But the closing sentence "the valuation capped at `h` equals that of the cumulative template sum" needs `4^D ≡ 1 (mod 3^h)`, i.e. `v_3(4^D − 1) = 1 + 3f ≥ h`, i.e. `a ≥ ⌈(4h+2)/3⌉`. For every `h ≥ 2` that exceeds `h+1` (`h=2`: `a ≥ 4`, but `a = 3` has `f = 0`, `D = 1`, and `4^{M−m}` is not constant mod 9). The conditional "If `1+3f ≥ h`" scopes only the `4^D` sentence, so the general-`h` conclusion reads as unconditional. The published instance (`h = 3`, "every `a ≥ 5`") is correct: `a = 4` has `f = 0` and fails, and the profile uses `f ≥ 1`.
*Repair:* state the shift-invariant conclusion for `a ≥ max(h+1, ⌈(4h+2)/3⌉)`; keep the event-list statement for `a ≥ h+1`.

### Minor

**R5-JK-2 (Minor). K1: "when `log(Q/D) ≫ t`" is inaccurate.** For `Q = U_k^3`, `D = U_k^2`, `Q/D = U_k`, so `log_2(Q/D) = t + log_2 t + O(1)`, which is `≈ t`, not `≫ t`. The aliasing count is still `O_h(1)` (lags `l` with `Q/D | h(2^l − 1)` have `l ≥ t − O_h(1)`; at most about 12 per index in a window of length `6t`). Change to "`log_2(Q/D) ≥ ct`".

**R5-JK-3 (Minor). Script coverage is structural only (cap-two script).** The reverse-martingale and radix-grid checks are exact finite-model sanity tests (they use bounds `3` and `3/b^{…}`). They do not test `C_0`, the Azuma constant `8`, the variance sum `12C_0²L_B`, the root/`w = 0` assignment or the `2^{(7d+2)j}` count. The K1 return bound `r > 4t + log_2(q^s/h)` is not tested directly, only distinctness for `h ∈ {1,2,3,7,31}` and the mod-`X²` congruence. Suggested additions: assert `v_2((1+V)^s(sV−1)+1) = 4t + v_2(C(s+1,2))` and `≥ V²` for `s ≤ 8` (my check: true for `k ≤ 6`); assert `ord_2(193) = 96`.

**R5-JK-4 (Minor). Evidence label.** The cubic paragraph is labelled "Finite certificate with uniform consequence by the preceding paper proof". Prefer "Paper proof (template and shift invariance) + Finite certificate (`h = 3` event list and profile)", consistent with the label vocabulary.

**R5-JK-5 (Minor). Scope of the numerical-rate paragraph.** The `C_{y,b}`-dependent rate (e.g. `√3 C_{y,b}(log 4T)^{-η/2}`) is correctly marked **Conditional**. Also record that the constant carries a factor `2^{(r+2)/2}` from the fair-pool index `r` (via the capital bound), so it is computable but astronomically large. The note says there is no practical bound but does not say the constant is exponential in the pool index.

**R5-B-3 (Minor). Lambert §2: unproved remark.** The sentence "the same argument … links with `h > A√log log M` by a quantity tending to zero when `A → ∞`" has no displayed argument and is not used by the vanishing theorem (which only needs `h ≤ D`). Either supply the exponential-tilt estimate or delete it. It feeds the §1 narrative that "predominance of fixed source gaps disappears", which already follows from the theorem proper.

**R5-B-4 (Minor, process). Registry reconciliation.** [`docs/registry/GF.toml`](../../../docs/registry/GF.toml) (around line 2505), `README.md`, `docs/results.md` and `docs/principal-results.md` still state the Phase 35 bound (`37/5000`, `D⁺ ≤ 9705969/10240000 < 0.94785`). If integrated, the new `10776/10^6`, `D⁺ ≤ 1524526133/1638400000 < 0.9305` must enter as a new registry identifier with explicit supersession of the old statement (identifiers are permanent), followed by `scripts/portal.py build/check`. The `Open` status of the `0.9` milestone is unchanged.

## Audit checklist (what was verified, and how)

### J: all-length moving windows

- **Shell assignment, `w > 0`.** If `2^k | w`, `0 < w < 2^j`: then `2^k ≤ w < 2^j`, so `k < j`; `2^k | 2^j`, so `w ≤ 2^j − 2^k` and `w + 2^k ≤ 2^j`. If `2^{j-1} ≤ w`, the block is inside `[H/2, H)`. **Correct.** The script's 4,082 checks agree.
- **`w = 0`.** `[0, 2^k)` is the root at scale `j = k` (`P_{k,k} = s_k`). It is a *long* block, since `k > s_k` for large `k`. Windows meeting a root block use its prefix tests, whose `a_j`-discard costs `a_j ≤ √H`. **Correct.** `u > 0` windows inside a root are differences of root prefixes.
- **Window reduction.** `k = ⌈log_2 M⌉`: at most two aligned blocks, each portion a difference of block prefixes; shell index `≤ ⌈log_2 T⌉` (start `< T`). `P_{j,k} ≤ s_j + log_2(T/M) + 1 ≤ 8(1 + log(T/M) + log log 4T)` (natural logs), with a large margin. Length-one windows are trivial. **Correct.**
- **Transfer.** `a_j − GW_j ≥ …` is exactly `log_b D ≥ G log_b G + 2Gj log_b B_j`, derived from (2)–(3) of GF-152. The coefficient sum `L_B(2(2R+1)^d + 1) ≤ B_j` holds. **Correct.**
- **Haar suffix coupling `C_0 b^{-m}`.** Same leading digit vector `a`, independent Haar suffix `w`: the Haar image is uniform and the two images are within `‖Q_i‖_1 b^{-m}`. The endpoint-crossing probability is `≤ 4‖Q_i‖_1 b^{-m}`, uniformly in translates, including the Fejér mixture (mixture over shifts, with the image independent of the shift). Telescoping gives `Σ_i`; ordered differences double it, so `C_0 = 1 + 8Σ‖Q_i‖_1`. `i = n` is covered because `C_0 ≥ 2`. **Correct.**
- **Decreasing filtration and Azuma.** `X_n` is `F_n`-measurable, so `D_i = E(S|F_i) − E(S|F_{i+1})` vanishes for `i < w`. `D_i` is a bounded reverse-martingale difference with `|D_i| ≤ 1.5C_0 Σ_{n ≤ i} b^{-(i-n)} ≤ 3C_0`. Tail squares: `9C_0²L_B + 3C_0² ≤ 12C_0²L_B`. `E(S|F_I) → 0` uniformly. Azuma gives `P(|S|>u) ≤ 2e^{-u²/(2V)}`, so `‖S‖_{2p} ≤ 2√(pV) = 6.93C_0√(pL_B) ≤ 8C_0√(pL_B)`. **Correct.**
- **Union bound.** `q ≥ P/(4E)` because `j ≤ P + k ≤ 2P` when `k ≤ P`, and `P ≤ s_j + j ≤ 2j`, `p_* ≥ j/(2E)`. Count of functions `≈ 2^{(6d+1)j+1} ≤ 2^{(7d+2)j}`. Factor `≤ 2^{4E(7d+2)}`. **Correct.** This is the genuine new step that removes Phase 35's `T^ε` restriction, which came from the `(j+1)^5` additive digit-layer cost and `a_j`.
- **Long blocks (`k > P`, so `k > j/2`).** Block starts are `≥ H/2 ≥ a_j` except the root, so no discard cost except at the root. The additive polynomial in `j` is absorbed by `√L_B ≥ 2^{j/4}`. The digit-layer bound, chain sum `Σ 2^{-ℓ/4}√(P+ℓ) ≪ √P`, the union factors `2^{4E(d+2)}` and `2^{2E}` re-derive from GF-152 §2–3. **Correct.**
- **Fair total test.** `(Z_j/C')^{2s_j}` with `C' ≥ 2C` has expectation `≤ 2^{-2s_j} ≤ (j+1)^{-2}/4`; cutoff `max(J_0, 2^{s+v})` is total; `(j+1)^{1/(2s_j)} ≤ 2^{1/2}`. **Correct,** modulo GF-101 (inherited).
- **Dependent transcendental coordinates, unsmoothing.** Coordinate projection of `S_{L_0(y)}` is onto iff no nonzero multiple of `e_i` lies in the saturated lattice `L_0(y)`, iff `y_i` is transcendental. So every translate has uniform marginals and the boundary-strip mass of `P_L(1_{A^+} − 1_{A^-})` is `≤ Σ_i 4/H`. Fejér tails are `O(H^{-3})` pointwise, so the `O_d(1)` unsmoothing error holds (`L_B ≤ H`). The pair `(y, cy+a)` example gives `L_0 = {h_1 + ch_2 = 0}`, matching the stated coset relation. **Correct.**
- **Haar lower bounds.** `b^{-M} ≥ T^{-c}` and `exp(−⌊T/M⌋T^{-c})` are summable on dyadic horizons; the binomial block deviation holds with `c_b` small enough that `C_bc_b² < 1/2` (the `√(log B)` cross-term is `o(log B)`); the LIL is external. **Correct.** The matching selected-field lower bound is correctly left Open.
- **Effective constants.** A recipe, conditional on `Q_Li`; the log arithmetic `1 + log(T/M) + log log 4T ≤ 3 log 4T` for `M ≥ (log 4T)^{1+η}` checks. **Correct** (see R5-JK-5).

### K1 (reciprocal Stoneham)

- **Return bound `r > 4t + log_2(q^s/h)`.** Verified in full. Size gives `r > 2t`. `q ≡ 1 (mod X)` gives `m ≡ −h (mod X)`, so `m ≥ X − h` and `r > 5t`. Then `m ≡ h(sV−1) (mod X²)` with `0 < h(sV−1) < X²`; equality forces `2^r = (1+V)^s(sV−1) + 1 = C(s+1,2)V² + O(V³)`, whose 2-adic valuation is `4t + v_2(C(s+1,2))` while its size exceeds `V² ≈ 2^{6t}`, impossible. Hence `m ≥ X²` and the bound follows. **Correct.** Independently confirmed numerically (`k ≤ 6`, `s ≤ 8`).
- **Corollaries.** `s = 1` gives `7t + log_2 t + O(1)`. Taylor modulus: `13t/3 + 3log_2 t`. Both **correct**.
- **Shadow comparison.** `256πh/t` follows from GF-154 by the geometric sum. **Correct.** Taylor comparison: `A/U³ − 3t2^{6t}/q = (t/9)/(qU³)` re-derived from `(V+1)(V²−V+1) = V³+1`, and the constant `2πh(24⁴/27)t^{-3}` from `q ≥ 3t2^{3t}/24`, `U ≥ t2^t/24`. **Correct.**
- **Orthogonality/prefix mean square.** `q | h(2^l − 1)` is excluded for `l < 6t` by the return bound. `O(t(1+log t)²)` by dyadic decomposition. **Correct.**
- **Coherent-lift obstruction.** `a ≤ D` is a unit mod `Q`; `|Σ_{j<L} e(h2^ja/Q)| ≥ L − 2π|h|` with `L = ⌊log_2(Q/D)⌋`; `gcd(A, U_k) = 1`; the `Q/D | h(2^i − 2^j)` lag count is `O_h(1)`. **Correct** (wording: R5-JK-2).

### K2 (Euler square)

- Overshoot identity `Σ(g−H)_+ = N∫_{ρH}^∞ V`, the `ρ`-error, the tail bound `(y−R)_+ ≤ y^γ R^{1−γ}`, the choice of rational `u ∈ (κ, κ+c/4)` and the monotone converse: **correct.**
- The sign-to-word identity (Phase 25: `f_{0^L} + f_{1^L} = 1 + o(1)`, `f_{0^L} = W_+/N + o(1)`, `f_{1^L} = W_-/N + o(1)`) gives: zero overshoot of one sign along a subsequence forces `W_σ/N ≤ 1/(2K) + o(1) ≈ 0.23`, so `f_1` or `f_0` is far from `1/2`. So simple normality forces positive overshoot of both signs. **Correct.** (In fact it forces overshoot `≥ 1/2 − 1/(2K) ≈ 0.27` each, which the note could state.) The `1_{Z=0} = 1 − Z + (Z−1)_+` reformulation is valid for integer `Z ≥ 0`.
- Finite certificate numbers reproduced exactly. No advance on the benchmark status is claimed, consistently.

### K3 (Lambert and cubic)

- **Prescribed classes fill an interval.** Re-derived: forced `H_{r+1} ∈ [3^{r+1}/2, 3^{r+1}]` for large `r`; required `|H_r| ≤ (4/6 + 1/4)3^r + m_r/2 ≤ 3^r`; pair error `≤ m_r/(2·12^r) ≤ 4^{-(r+1)}/6` iff `m_r ≤ 3^r/12`, so the induction closes. **Correct,** assuming `m_r/3^r → 0` (the hypothesis as stated). The script's 56 steps with actual residues at `3, 5` pass.
- **Cubic template at `a ≥ h+1`.** Event bijection verified independently (see R5-JK-1 for the threshold of the profile statement). The 13-entry profile is reproduced exactly; windows `[820,881)` and `[953,972)` contain both exact drop two and drops `≥ 3`.
- **Rational model.** Adding base-4 digits `d_m ∈ {0..3}` for `m > R` leaves every `R_M` fractional part invariant and sweeps `[0, 4^{-R}]`; the envelope `c_m ≤ m^{2/3} + 3` holds. **Correct.**
- **Open criterion.** `q 3^{e_M} τ_M ∈ Z_{>0}` if `Y = p/q`, since `3^{e_M}R_M ∈ Z` and `τ_M > 0`. **Correct.**

### B: ordinary Lambert

- **Occupancy sieve.** The product-loss exponential tests `t = 3` (264·10⁻⁶) and `t = 2` (109·10⁻⁶), `B(t) = Σ t^m/(m·m!)` with a certified tail, and the Selberg missing factor `1/H_Y` against the model probability of product `> M^{3/16}`: **correct,** and the script asserts the right direction.
- **Displacement cost.** Rewritten as `μ + (4−μ)² − V`, with `μ = log 44 ∈ (3.5, 4)` where the function is increasing; `V = 1.58144` from `r_i ≤ 1/(i+1) ≤ log((i+1)/i)` and `i + j ≥ K` forcing `pq > M`: **correct.** The `≤ h²` endpoint loss is exact for `|h| ≤ 5` and `≤ h²` thereafter (checked for `|h| ≤ 16`, and `L = 107 ≤ h²` beyond). The Cauchy–Schwarz form `(a_0L − 2.2494)²/(2B + SL²)` is correct.
- **Carry-output charging.** Forward induction (`d = 0` on the window with raw mass `> 0` implies `c_j ≥ 1`); `#{starts} = ones + Σ min(m, G−1)`; `ones = (C/2)N − Σc` and `#{c>0} ≤ Σc` give `Σ min(m,15) ≥ (O − C/2)N`; `(r+1)min(m,15)/15 ≤ min(m,r) + 1` for `r ≤ 15`. **Correct.**
- **Arc geometry.** The fourteen-phase chain forces all points within `ℓ/d`, `d = 8191/8192`, of one integer (adjacent lifts `2v_i − v_{i+1}` are one integer; `|v_1 − m| ≤ ℓ/(2^{13}−1)`). Largest `r ∈ [2,7]` with `ℓ < d2^{-r-1}` exists since `g < d/8`. The minimum of `(r+1)c + d2^{-r-2}` over `r ≤ 6` and `8c` is at `r = 4`: `5c + d/64`. The no-chain bound `1/14 > g`. The complement trick covers deficits. **Correct.** `D⁺ ≤ 1 − 5·10776/10⁶ − 8191/524288 = 1524526133/1638400000 < 0.9305` (exact equality asserted by the script).
- **Raw-window `O(1/H)` deviation.** The variance argument is sound: `S_J − 1 = O(e^{-cH})` at `J = H`, the diagonal is `O(1/H)`, the first-moment error `O(1/H)`; Chebyshev plus Markov for exceptional mass. At every stretch `k ≥ 1`, `a ≥ 1` (this is the new quantitative upgrade of Phase 35's qualitative ordinary-case statement). **Correct.**
- **Mean carry recovery.** Floor-difference bound `≤ t + 1_{x_j<2^{-r}} + 1_{t≥2^{-r}}`, `E t → 2^{-W}ρ_a`, Markov `2^{-W/2}`: **correct for `ρ_a < 1`** (R5-B-2).
- **Bundle zero-carry theorem.** `s ≤ 2·pairs + 2·dropped` (including `g ≤ 2C(g,2)`); local mass `≤ Ws` plus tail `t`; the `s ≤ 1` branch (`x < 1`; for `t ≥ 2^{-r}` carry `≤ (1+2^r)t`; for `t < 2^{-r}` the first `r` bits must all be set, charge `≤` popcount, `0` if popcount `< r`); `Σ G·1[G ≥ r] ≤ Σ G²/r`; limit order `N→∞`, `ε→0`, `W→∞`, `r→∞`. Pair count `O(MD/√log log M) + o(M)` from the GF-106 local inversion. **Correct,** also at `k = 1`. Consistency with GF-136 (positive density at diameter `Θ(√log log M)`) holds.
- **Strict floor `> 10^-61`.** Constants reproduced: `1 + (1001/999)(log 396 + 11/6) < 8.85` and Markov `1 − 8.85/9 = 1/60`; `λ ≥ 99/(100k)`; second moment with `λ ≤ 1/k`; GF-136 states source-disjointness across bases (a source determines its base `s − (f_z(s) − b)/k`), so one pair per successful base is source-disjoint and carries add by floor superadditivity. My order-of-magnitude check: `a ≈ 10^{-54.6}`, `b ≈ 2·10^{-50}`, floor `≈ 1.3·10^{-60}`, margin about 13. **Correct.**
- **Section 1 diagnostics and Section 5 controls.** Every quoted count matches the run. The parity identity `f_1 = P(R odd) + P(R even, c odd) − P(R odd, c odd)` reproduces `493041` from `(445763, 111785, 64507)`. The modified fair control's mass accounting (`ρ − A − B = 1/2`, `F(E2^L − 1) = ρ − 1/2`) is consistent. **Correct.**

## Residual risk and what was not independently re-proved

- Li's direction-uniform oscillatory estimate, Matomäki–Radziwiłł, the GF-106 Selberg/Gaussian inversion and the GF-101 fair-selection machinery are inherited. This review checks that they are applied under their stated hypotheses and that the new quantifiers (`p ≤ p_*`, `L_B ≤ H`, `k > j/2`) stay inside them.
- GF-152 §2–3 (digit layers and cumulative-mean chaining) is re-derived only structurally. A computational audit of the chaining counts (`2(2^ℓ+1)^{d+1}` increments) has not been done here.
- Cross-model review is not independent human peer review. Nothing here upgrades an evidence label.
