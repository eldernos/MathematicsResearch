# Phase 37 · Wave I · Tracks A2/A4/A5 & C — Exact Column-Parity Identity, Joint `Z = P − M` Transducer, and a Certified Small-Stretch Digit Law for `E₊(2^k)`

**Agent:** `W1-AC-Sonnet` (Claude Sonnet 5.5). **Base commit:** `2a17ac2`.
**Historical assignment record note (Phase 38 Stage 0):** This Wave I note was written concurrently with Track A's threshold descent and retains the earlier Phase 36 threshold `k₀ = 78` (`GF-176`) as a historical baseline; the current project conclusion is `GF-188` (unconditional binary simple nonnormality for `E₊(2^k)` at `k ≥ 20` and `E₊∗(2^k)` at `k ≥ 19`, plus unconditional power-of-two radix simple nonnormality via canonical-NAF block floors, strictly separated from this note's conditional fixed-stretch Poisson-model predictions and unproved fixed-`k` limiting frequencies).
**Verification script:** [`scripts/phase37_signed_transducer_sonnet.py`](../../scripts/phase37_signed_transducer_sonnet.py) (standard library only, AST-audited for zero float literals / `float()` calls / `math` imports; `python -B scripts/phase37_signed_transducer_sonnet.py` exits `0` in about 90 s; counters **33,184 `[exact]`**, **202 `[encl]`**, **13 `[finite]`**).
*Cross-model review is not independent human peer review.* Nothing here modifies `docs/registry/`, `docs/benchmarks/`, `README.md` or `site/`.

## 0. Headline, scope and honest status

| # | Result | Label | Status |
|---|---|---|---|
| T1 | `Z = E₊(2^k) = P − M`, `P = Σ_{m odd} τ(m)Q^{-m}`, `M = E(Q⁴)`; **disjoint source supports**; the dead `2 mod 4` column and the `4∣m` negative cluster are *literal source layout*, not corrections | Paper proof + Finite certificate (6,000-index exact replay) | unconditional |
| T2 | **Exact column-parity identity** for the actual orbit: with `R_j` the signed odd-mark load of column `j` and `ι_j = ⌊T_j⌋` the integer part of the tail, `d_j ≡ R_j + ι_j (mod 2)`, `ι_{j−1} = ⌊(R_j+ι_j)/2⌋`, hence `f₁(N) = ½ − (1/2N) Σ (−1)^{R_j+ι_j}` | Paper proof + Finite certificate (exact big-integer replay, `k∈{1,2,3,4,8}`) | unconditional |
| T3 | **Sign-antisymmetry / balanced-control theorem** for the Poisson-limit chain: reversing all source signs sends `f₁ ↦ 1 − f₁`; every sign-symmetric law is exactly balanced; closed form `f₁ = (1 − e^{−3/(2k)} g_k)/2`, `g_k = E(−1)^{⌊T⌋}` | Paper proof (about the model) | unconditional as a statement about the model |
| T4 | **Certified model enclosures** `f₁^{Poi}(k) ≤ 0.481163 < ½` for every `1 ≤ k ≤ 77` (`k=3`: `[0.405322, 0.412294]`, `k=1`: `[0.474502, 0.481163]`); consistent with GF-176's unconditional brackets at `k=78,100` and with the `1/3` limit | Finite certificate **about the model** | model only |
| T5 | **Conditional corollaries.** (a) Under the fixed-window hypothesis `H_win(k)` (§5, fixed `W(k)` and `L=127` with `ε_N` and `η_N` small enough to clear `½ − f₁^{Poi}(k)`), `limsup f₁(E₊(2^k); N) < ½`, so `E₊(2^k)` is not simply normal in base 2 (for all `1 ≤ k ≤ 77` this would give `k₀ = 1`); (b) under the stronger all-window hypothesis `H_Poi(k)` (`W → ∞`, `L → ∞`, `ε_N → 0`, `η_N → 0` using unclipped persistence `p_true^*`), `f₁(E₊(2^k); N) → f₁^{Poi}(k) < ½` and `limsup f₁ − liminf f₁ = 0`. | **Conditional** | **not proved here** |
| T6 | The marginal-only relaxation of the transducer (drop independence of `R_j` and `ι_j`, keep both parity marginals) contains `f₁ = ½`: independence of the current column load from the future tail is the *single* missing ingredient | Finite certificate | unconditional |

**What is NOT established.** Simple nonnormality of `E₊(2)`, `E₊(4)`, `E₊(8)` or any `1 ≤ k ≤ 77` is **still Open**. The unconditional threshold stays `k₀ = 78` (GF-176). T4/T5 are conditional on a local-limit input `H_win(k)` that I did not prove and that is *not* tested by finite data (§8: the actual orbit at 60,000 columns has visibly correlated `R_j`, `ι_j` and is far from the model value for `k ≥ 2`). I treat T5 as a precisely reduced target, not as a theorem.

**Labelling flag for the coordinator.** `notes/phase36/README.md` §4 says "`BA-72` records the surviving balanced signed-only controls". In `docs/atlas/barriers.toml`, `BA-72` is the *full-language union-bound barrier for irrational grid-translation remainders* (`GF-181`). The balanced signed-only controls live under `BA-23` (`0 ↔ 1` involution) and in the `GF-168` scope sentence. I did not touch the atlas; the README pointer looks mislabelled.

---

## 1. Exact structure of `Z = P − M` (Track C1 input)

Let `Q = 2^k`, `τ` the divisor function, and `c₊(m) = Σ_{t∣m}(−1)^{t−1} = (1 − v₂(m))τ(odd(m))` as in GF-176.

**Theorem 1 (disjoint-support decomposition).** For every `m ≥ 1`

```math
c_+(m) = \tau(m)\,\mathbf 1_{m\ \mathrm{odd}} \;-\; \tau(m/4)\,\mathbf 1_{4\mid m}
       = \tau(m) - 2\tau(m/2)\,\mathbf 1_{2\mid m}.
```

Hence `E₊(Q) = P − M` with `P = Σ_{m odd} τ(m)Q^{-m} ≥ 0` and `M = E(Q⁴) = Σ_{m'} τ(m')Q^{-4m'} > 0`; the source index sets of `P` and `M` are disjoint (odd versus multiples of 4), and the index class `m ≡ 2 (mod 4)` carries no source.

*Proof.* For odd `m` only the `P` term survives. For `m = 2^a·r` (`r` odd, `a ≥ 1`): `τ(m) − 2τ(m/2) = (a+1)τ(r) − 2aτ(r) = (1−a)τ(r)`, which is `0` for `a = 1`; and `τ(m/4) = (a−1)τ(r)` for `a ≥ 2`. `∎` (The script checks all three coefficient formulas, the sign classes, and disjointness for `m ≤ 6,000`.)

**Contrast with `Z = X − Y`.** `X = E(Q)` and `Y = 2E(Q²)` have a *common* source at every even index (6,000-index check: all `m/2` even indices), with exact cancellation at `m ≡ 2 (mod 4)` and partial cancellation at `4∣m`. These are the "common-addend / internal rollover corrections" of GF-168/GF-186. In the `P − M` form they are absent: two independent-looking nonnegative streams are compared. The joint transducer therefore does not need to track common sources if it is built on `P − M`; the `X − Y` bookkeeping reappears only in §7 (Track C) as a *second*, equivalent borrow statistic.

## 2. The exact column-parity identity (Track A2 — exact local classifier)

**Layout.** For each source `m` with `c = c₊(m) ≠ 0` write `c = ±2^{v}U` with `U` odd and place `±U` in the **least-bit column** `q(m) = km − v`. Put `R_j = Σ_{q(m)=j} sign(c_m) U_m ∈ ℤ` (an odd number of sources in column `j` forces `R_j` odd). Then `Z = Σ_{j≥1} R_j 2^{-j}` absolutely, and define the tail `T_j = Σ_{i>j} R_i 2^{j−i}` and `ι_j = ⌊T_j⌋`.

**Theorem 2 (exact, unconditional).** For every `j ≥ 1`

```math
d_j \equiv R_j + \iota_j \pmod 2, \qquad
\iota_{j-1} = \Big\lfloor \tfrac{R_j + \iota_j}{2}\Big\rfloor ,
```

where `d_j` is the `j`-th binary digit of the fractional part of `Z`. Consequently

```math
f_1(Z;N) \;=\; \frac12 \;-\; \frac1{2N}\sum_{j=1}^{N} (-1)^{R_j+\iota_j}.
```

*Proof.* `2^jZ = Σ_{i≤j}R_i2^{j−i} + T_j`, so `⌊2^jZ⌋ = Σ_{i≤j}R_i2^{j−i} + ι_j ≡ R_j + ι_j (mod 2)`. The recursion is `T_{j−1} = (R_j+T_j)/2` with `⌊(n+u)/2⌋ = ⌊n/2⌋` for integer `n`, `u ∈ [0,1)`. `∎`

*Replay.* The script recomputes `R_j`, `ι_j` (from exact integer suffix sums over all sources with `q(m) > j`) and the true digit, and checks both statements on the first 150 columns for `k ∈ {1,2,3,4,8}` (finite exact replay of the identity, not an asymptotic claim).

**Classifier reading.** A two-point tail uncertainty `ι_j ∈ {a, a+1}` propagates through column `j` iff `R_j + a` is odd, i.e. **iff the lower-scenario digit is 1** (a carry ripples only through 1-digits). So "borrow-absorbed" = the first 0-digit of the lower scenario; "favourable/harmless" = tail integer part decided with the same sign; "cancelled" = opposite-sign sources in one column giving `R_j` even. The script's exact finite-window classifier (Part F) starts from the two tail values `(−1, 0)` and tracks the coupled carries with common raw columns; the decided-negative / decided-nonnegative / open masses are, e.g. for `k=3`: after `w = 8` columns `neg ≥ 0.289`, `pos ≥ 0.558`, `open ≤ 0.153`; after `w = 32`: `neg ≥ 0.341`, `pos ≥ 0.657`, `open ≤ 0.001`, and the decided-negative limit is checked to agree with the stationary `P(ι < 0) ∈ [0.3383, 0.3454]` (Part F assertion, `[encl]`). These are statements about the model law of §3.

**Consequence (exactly where the asymmetry sits).** `f₁ = ½` iff the Cesàro average of `(−1)^{R_j}(−1)^{ι_j}` vanishes. Two facts about `ι_j` are unconditional: `ι_j < 0 ⇔ T_j < 0`, and the sign of `T_j` is the sign of the dominant source of the tail. The `2 mod 4` dead column and the `4∣m` cluster set the relative *abundance* of positive versus negative sources at `1/2 : 1/4`.

## 3. The joint transducer in the decoherence limit (Tracks A2/C1)

**Model.** Fix `k`. Let `(R_x)_{x ≥ 1}` be i.i.d. with `R = R₊ − R₋`, `R₊` compound Poisson of intensity `Λ₊ = 1/(2k)` with marks `U ~ Ω₊` (odd part of `τ(m)`, `m` odd) and `R₋` independent compound Poisson of intensity `Λ₋ = 1/(4k)` with marks `U ~ Ω₋` (odd part of `τ(m')`, `m'` arbitrary). The mark laws are the natural-density laws `U = Π_p odd(e_p+1)`, `P(e_p = e) = (1−1/p)p^{−e}` independent over primes (for `Ω₊` the prime `2` is absent). Let `T = Σ_{x≥1}R_x2^{−x}`, `ι = ⌊T⌋`, and `f₁^{Poi}(k) := P(R₀ + ι odd)` with `R₀ ~ R` independent of `ι`.

**Why this is the right object.** Source `m` has least-bit column `km − v₂(c₊(m))`, and `v₂(c₊(m))` contains `ω_{>P}(m)`, a count that has a Gaussian local limit with variance `~ log log N → ∞` (Erdős–Kac, Sathe–Selberg) while the `±U` marks depend only on small-prime exponent profiles. As `N → ∞` at fixed `k` the shifts decohere column positions at unit scale, giving per-column intensity `density/k` per class and independent marks — the same ω-decoherence that drives GF-176. The repository's GF-176 uses it only through finite-order local factorial moments and a polynomial minorant, which is why it needs `k ≥ 78`. Here the full law is used.

**Hypothesis `H_Poi(k)`** (see §5 for the finite-window form actually needed): the Cesàro empirical law of the column loads `(R_j)_{j}` of the actual orbit converges, in total variation on windows of fixed length, to the i.i.d. law above.

**Theorem 3 (closed form and sign antisymmetry; Paper proof about the model).**
(a) `R₀ ⊥ ι` and `E(−1)^{R₀} = e^{−2(Λ₊+Λ₋)} = e^{−3/(2k)}`, hence

```math
f_1^{\mathrm{Poi}}(k) \;=\; \frac12 - \frac{e^{-3/(2k)}}2\, g_k,\qquad g_k := \mathbb E\,(-1)^{\lfloor T\rfloor}.
```

(b) `P(T ∈ ℤ) = 0`. (c) If every source sign is reversed (`Λ₊,Ω₊ ↔ Λ₋,Ω₋`), then `T ↦ −T`, `⌊−T⌋ = −⌊T⌋ − 1` a.s., `g_k ↦ −g_k` and `f₁ ↦ 1 − f₁`. In particular any *sign-symmetric* source law (`Λ₊ = Λ₋`, `Ω₊ = Ω₋`) is exactly balanced.

*Proof.* (a) `R₀` has odd marks, so its parity is the parity of the number of sources at the column: Poisson of mean `Λ₊+Λ₋`, giving `E(−1)^{R₀} = e^{−2Λ}`; `ι` depends only on columns `x ≥ 1`, independent of `R₀`; `P(R₀+ι odd) = ½(1 − E(−1)^{R₀}E(−1)^ι)`. (b) If `T₀ ∈ ℤ` then `T₁ = 2T₀ − R₁ ∈ ℤ`, so `E₀ = {T₀∈ℤ} ⊆ E₁ = {T₁∈ℤ}`; both have the same probability by stationarity, so `E₀` is shift-invariant mod null sets, hence of probability 0 or 1 by Kolmogorov's 0–1 law; probability 1 would force `T₁ ≡ R₁ (mod 2)` a.s., impossible because `R₁` is independent of `T₁` with `0 < P(R odd) < 1`. (c) is immediate from (b). `∎`

This is the model-level realization of the `0 ↔ 1` involution barrier (BA-23) and it pinpoints what the signed-only aggregate controls discarded: they are exactly the **sign-symmetric** members of this family, on which `g_k ≡ 0`.

**Exact asymmetry retained by the joint `P − M` + dead-column + `4∣m` transducer.** (i) Intensity: `Λ₊ : Λ₋ = 2 : 1`, i.e. `P(T<0) → Λ₋/(Λ₊+Λ₋) = 1/3` in the sparse limit (certified numerically: `P(ι<0) ∈ [0.3170, 0.3505]` at `k=16`, `[0.3383, 0.3454]` at `k=3`); (ii) the **mark laws differ**: `E[U] ≤ 1.4089` on odd sources versus `≤ 2.0859` on the negative class, and `P(U=1)` is `0.8425` versus `0.6878`; (iii) the **comparison borrow** `I_j = 1_{{2^jP}<{2^jM}}` links the two streams exactly: `f₁(Z) = f₁(P) − f₁(M) + ⟨I⟩`, with `ι_Z = ι_P − ι_M − I`. Only the *sign structure* of the source layout, not any weight statistic, enters `g_k`; the certified values `g_k ∈ [0.1921, 0.2053]` (`k=1`), `[0.2937, 0.3077]` (`k=3`), `[0.2988, 0.3658]` (`k=16`) are strictly positive.

## 4. Certified enclosures of the model (Finite certificate, model only)

**Engine** (script Parts C–D). Marks: exact Fraction pmf of `odd(e_p+1)` per prime `p ≤ 20,000`, multiplicative convolution capped at `U ≤ 127`, outward fixed-point rounding at `2^{−96}`. Compound-Poisson pmf of `R₊`, `R₋` by Panjer recursion with lower/upper recursions. Carry chain on the box `|ι| ≤ L = 127` driven by the clipped law `R'` (`R' = R` if both parts and the difference lie in the box, else `0`); iterates by exact big-integer Kronecker convolution with lower and upper rounding.

**Error budget (all rational, outward).** Let `δ_c ≥ P(R ≠ R')` (union bound over sources: `Λ₊ε₊ + Λ₋ε₋ + P(box failure)`, with `ε` per-source mismatch `≤ P(U_{>20000} ≠ 1) + P(U above cap) + overflow`, `P(U_{>P_c} ≠ 1) < 1/P_c`), `p* ≥ max(P(R'even), P(R'odd))`, `J = 8`.

1. **Coalescence (monotone coupling).** Chain maps are monotone, `Δ ↦ ⌈Δ/2⌉` contracts carry gaps, and a unit gap `a, a+1` persists through a column iff `R' + a` is odd, with probability `≤ p*`. So two chains started in the box and driven by the same `R'` have `P(not coalesced after n) ≤ p*^{n−J}` and `TV(π^{(n)}, π') ≤ γ_n := p*^{n−J}`.
2. **Truncation.** Telescoping, `TV(πK^n, πK'^n) ≤ nδ_c`.
3. **Tail.** `P(|ι|>L) ≤ P(|T|>L) ≤ E|R|³/L³ ≤ (κ₃+3κ₂κ₁+κ₁³)/L³ =: η`, `κ_j = Λ₊E[U^j]+Λ₋E[U^j]`, with rigorous `E[U^s]` upper bounds from the product formula (`E[U³] ≤ 27.918` odd class, `≤ 386.772` ordinary class).
4. Total: `TV(π, π^{(n)}) ≤ nδ_c + 2η + 2γ_n`, and `|f₁^{Poi} − f(π^{(n)})| ≤ TV + δ_c`.

(Note: for `Ω_±` truncated at `u ≤ 127` and primes `≤ 20,000` the finite mean popcount of `U` over the ordinary law is `∈ [1.339023, 1.339044]`, consistent with the GF-36 constant `C ∈ [1.339103, 1.339116]`; this is a `[finite]` cross-check of the mark law, not part of any bound.)

**Table (excerpt; all `k = 1…77` are in the script, upper endpoint of every row `< ½`).**

| `k` | certified `f₁^{Poi}(k)` | `½ − upper` |
|---:|---|---:|
| 1 | `[0.474502, 0.481163]` | 0.0188 |
| 2 | `[0.430348, 0.438406]` | 0.0615 |
| 3 | `[0.405322, 0.412294]` | 0.0877 |
| 4 | `[0.378025, 0.407918]` | 0.0920 |
| 8 | `[0.348550, 0.381454]` | 0.1185 |
| 16 | `[0.332006, 0.365435]` | 0.1345 |
| 32 | `[0.323003, 0.356778]` | 0.1432 |
| 64 | `[0.318298, 0.352267]` | 0.1477 |
| 77 | `[0.317513, 0.351476]` | 0.1485 |
| 78 | `[0.317575, 0.351343]` | (GF-176: `[0.243439, 0.499198]`) |
| 100 | `[0.316640, 0.350559]` | (GF-176: `[0.260153, 0.467461]`) |
| 200 | `[0.295824, 0.363014]` | contains `1/3` |

**Corroboration, not proof.** The model values at `k = 78, 100` sit inside the *unconditionally proved* GF-176 brackets, and at `k = 200` the enclosure contains the proved large-`k` limit `1/3`. A sign-symmetric control at `k = 3` is certified balanced (`[0.495120, 0.504760]`), the sign-reversed model gives `[0.586099, 0.596099]` against `1 − f₁ ∈ [0.587706, 0.594678]` (Theorem 3(c) checked numerically), and the independent decoherence simulation (iid uniform column shifts of width 500, exact integers, 3 seeds, `[finite]`) gives `0.4758 / 0.4107 / 0.3662` at `k = 1/3/8` versus model midpoints `0.4778 / 0.4088 / 0.3650`: this validates the algebra of §3, not the arithmetic input.

## 5. What would make T4 unconditional: the finite-window reduction

**Proposition 5 (reduction; Paper proof sketch).** Fix `k`, window length `W = n(k)` from §4 (e.g. `W = 38` at `k=3`, `W = 22` at `k=1`, `W = 62` at `k=8`, `W = 502` at `k=77`) and box `L`. Let `F_j(a)` be the result of running the carry recursion for `W` columns down from `ι_{j+W} = a`. By monotonicity, on `A_j = {|ι_{j+W}| ≤ L}` one has `F_j(−L) ≤ ι_j ≤ F_j(L)`, and on `C_j = {F_j(−L) = F_j(L)}` (a function of the window `R_{j+1..j+W}` only) `ι_j = F_j(−L)` is determined. Therefore `|f₁(N) − avg_j 1[R_j + F_j(−L) odd]| ≤ avg 1(A_j^c) + avg 1(C_j^c)`, and the averaged functional is a bounded function of the window `(R_j, …, R_{j+W})`. If the Cesàro window law is within total variation `ε_N` of the i.i.d. law, then

```math
|f_1(N) - f_1^{\mathrm{Poi}}(k)| \;\le\; 2\varepsilon_N + \eta_N + \eta + 2(\gamma_W + W\delta_c),
```

with `η_N = avg 1(A_j^c)` the actual-orbit tail mass, `η`, `γ_W`, `δ_c` as in §4.

So `H_win(k)` (at fixed `W(k)` and `L = 127`) suffices for **`limsup f₁(E₊(2^k); N) < ½`** whenever `2ε + η_∞ + η + 2(γ_W + Wδ_c) < ½ − f₁^{Poi}(k)` (fixed `W, L` leaves a positive tail/coalescence floor `η + 2(γ_W + Wδ_c)`), while exact convergence `f₁(N) → f₁^{Poi}(k)` and zero oscillation require the stronger all-window hypothesis `H_Poi(k)` letting `W → ∞` and `L → ∞` (using unclipped persistence `p_true^*`, as noted in [R3](reviews/r3-transducer-gamma-cahen-lit-gemini.md)). Specifically `H_win(k)` asks for: **(H1)** the Cesàro window law of length `W(k)+1` of the actual column loads is within `ε` of the i.i.d. compound-Poisson law (this is exactly the type of finite-tuple local-atom statement GF-136 supplies, but at *all* orders in the window, not at orders `≤ 11`), and **(H2)** a uniform-integrability bound for `avg 1(|T_j| > L)` on the actual orbit (GF-165 gives the first-moment tail control; a third-moment or exponential-moment form would give `η_N ≲ 10^{-5}` at `L=127`). **I did not verify that GF-136/GF-165 deliver (H1) at all orders; that audit is the single most valuable next step.**

## 6. Answer to the key creative question; Farkas content

*What exact arithmetic asymmetry does the joint `Z = P − M` + `2 mod 4` dead-column + `4∣m` transducer retain that signed-only aggregates discarded?* The aggregates (first-moment weights, NAF budgets, `BA-23` involution-invariant statistics) cannot see `g_k`, because `g_k` is **odd under the global sign flip** (Theorem 3(c)). The joint transducer retains the *signed parity law of the future tail integer part*: positive sources are twice as abundant as negative ones, their marks are lighter, and the borrow indicator `I` couples the two streams. Concretely the tail has `P(T<0) ≈ 1/3`, giving `E(−1)^{ι} ≈ 0.19 ... 0.33` instead of `0`.

*Exact Farkas certificates.* Within the model the stationary polytope for `(R_j, ι_{j−1}, ι_j)` with the exact marginal of `R` fixed collapses to a **single point** (unique stationary law of the contracting carry chain), so the "dual certificate" excluding `f₁ = ½` is the explicit pair (iterate `π^{(n)}`, error budget of §4). The *relaxed* polytope in which `R_j` is not required independent of `ι_j` (only both parity marginals fixed: `P(R odd) = (1−e^{−3/(2k)})/2 ≈ 0.197` and `P(ι odd) = (1−g₃)/2 ≈ 0.35` at `k=3`, dropping carry-stationarity) has `f₁ ∈ [0.157, 0.542]` on the certified inner intersection (union `[0.149, 0.550]`, per [R3](reviews/r3-transducer-gamma-cahen-lit-gemini.md)) at `k=3` and still contains `½`, so no certificate exists without independence; likewise every sign-symmetric aggregate law is balanced (Theorem 3(c)). **Therefore a certificate at `k ≤ 50, ≤ 32, ≤ 16` or `E₊(8)` exists exactly when the independence/window statement `H_win` is available; there is no weaker unconditional route among the constraint families tried (first moments, period-4 sign pattern, UI/overflow closure, parity marginals).**

## 7. Track C2–C3: `E₊(8)` common-clock inequalities

GF-168: simple normality of `E₊(8)` requires `K_Y − K_X + ⟨I⟩ → 1/2 − C/6 ∈ [0.27681, 0.27682]`, where `⟨I⟩` is the mean `X−Y` borrow and `K` the mean carries.

Model values at `k = 3` (Part H, `[encl]`, model only):

| statistic | certified enclosure |
|---|---|
| `f₁(X)` (ordinary `E(8)`) | `[0.315743, 0.326662]` |
| `f₁(Y)` (`2E(64)`) | `[0.185073, 0.195568]` |
| `f₁(P)` | `[0.165759, 0.175456]` |
| `f₁(M)` (`E(4096)`) | `[0.097912, 0.108513]` |
| borrow mean `⟨I⟩_{X−Y}` | `[0.2637, 0.2922]` |
| borrow mean `⟨I'⟩_{P−M}` | `[0.3277, 0.3551]` |
| **`K_Y − K_X + ⟨I⟩`** | **`[0.18213, 0.18911]`** versus normality target `0.27681` |

Sharpest sufficient inequality identified: **`limsup (K_Y − K_X + ⟨I⟩) ≤ 0.2768 − ε`** (equivalently `⟨I'⟩_{P−M} ≤ 1/2 − f₁(P) + f₁(M) − ε` in the `P − M` form, whose normality target is `[0.4224, 0.4427]`) suffices for simple nonnormality of `E₊(8)`; the model sits `≥ 0.0877` below the `X−Y` target and `≥ 0.067` below the `P−M` target. All balanced signed-only controls surviving GF-168 have this combination *at* the target; the model has it far below.

**Do the actual `P`, `M` divisor-arrival bounds satisfy it?** For the *actual* orbit there is no unconditional bound of this strength: the only inputs are GF-168's mean bounds and GF-36/GF-145's termwise budgets, which do not constrain `⟨I⟩`. The inequality is therefore **not** verified for the actual orbit; it follows from `H_win(3)` (window `W = 38`) by Proposition 5.

*Lead for Track B (model only).* The same chain for the ordinary series gives certified model values `E(2): [0.489213, 0.495691]`, `E(4): [0.402365, 0.406722]`, `E(16): [0.260723, 0.264293]`, `E(256): [0.147154, 0.150271]`, all respecting the proved raw bound `f₁ ≤ C/k` at `k ≥ 3`; i.e. the Poisson-limit heuristic predicts **non**normality of `E(4)` and `E(2)`. This is a model prediction and must not be recorded as a result about those constants.

## 8. Finite measurements (isolated; never used in a proof)

Actual orbit, first 60,000 columns: `f₁(E₊(2^k)) = 0.4940, 0.4044, 0.3355, 0.3042, 0.2765` for `k = 1,2,3,4,8`. Against the model enclosures (§4) these sit *above* for `k=1` and increasingly *below* for `k ≥ 2`: the finite-`N` regime is not the decohered limit (the `1/4` finite-scale picture of GF-176). The independence diagnostic on the actual orbit (`[finite]`):

| `k` | `avg(−1)^{R_j}` | `avg(−1)^{ι_j}` | `avg(−1)^{R_j+ι_j}` | product of averages |
|---:|---:|---:|---:|---:|
| 1 | 0.0905 | 0.2984 | 0.0118 | 0.0270 |
| 2 | 0.3524 | 0.4101 | 0.1915 | 0.1445 |
| 3 | 0.5155 | 0.4929 | 0.3292 | 0.2541 |
| 8 | 0.8125 | 0.5094 | 0.4470 | 0.4139 |

`R_j` and `ι_j` are positively correlated at 60,000 columns (model: independent, `avg(−1)^R = e^{−3/(2k)}`, e.g. `0.606` at `k=3`). The deviation is expected: spread of `ω` of order `√(log log N) ≈ 1.5`, far below the decoherence regime. The data therefore **neither support nor refute** `H_win`; they only show its content is genuinely asymptotic.

## 9. Failed and abandoned routes (recorded honestly)

1. **Base-`Q` slot model with unit coefficients.** Treating `c(m)` as a small integer digit of base `Q = 2^k` (`D_m = (c(m)+ι_m) mod Q`) gives per-block popcount `pop(τ₁) + 0 + pop(τ₃−1) + (k − pop(|c₄|−1))`, hence `f₁ ≈ 1/4` — the finite-scale illusion. It fails because at fixed `k` and `N → ∞` the odd-part-times-`2^{ω}` structure puts packets at random columns, not on a `k`-grid; abandoned for the least-bit-column layout of §2.
2. **Square-wave Fourier series for `g_k`.** `g_k = (4/π)Σ_{n odd} Im φ_T(πn)/n` is only conditionally convergent because `T` has atoms-in-all-but-name at large `k`; no rigorous truncation. Replaced by the chain.
3. **Single-window determination of `ι_j`** by `⌊(n_W+ι_W)/2^W⌋`: fails, because `n_W mod 2^W` concentrates near `0` (the dominant raw column is `0`), so the carry is not determined by magnitude; coalescence is governed by parity persistence (`p*`), not magnitude.
4. **Unconditional LP with aggregate constraints** (first moments, period-4 sign pattern, UI closure, parity marginals): balanced stationary laws survive (§6), so no Farkas certificate exists at this level of constraint.
5. **No unconditional improvement** of `k₀ = 78` and no unconditional narrowing of `limsup f₁ − liminf f₁` at any fixed `k ≤ 77` was achieved.

## 10. Reproduction

```
python -B scripts/phase37_signed_transducer_sonnet.py
```

prints the replay log, the mark-law enclosures, the `k = 1…77` table, the GF-176 consistency block, the closed-form/sign-probability block, the symmetric/antisymmetric controls, the finite-window classifier, the `E₊(8)` decomposition, the ordinary lead, and the finite diagnostics; it ends with `ALL CHECKS PASSED`. No Lean was changed or built for this note; the Theorem 2 identity and the Theorem 3(b)(c) antisymmetry are the natural candidates for kernel verification. The `lake`/Hail gate was not run because no Lean or registry file was modified.
