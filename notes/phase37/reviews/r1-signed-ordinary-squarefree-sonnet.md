# Phase 37 R1 cross-provider adversarial review: signed Lambert descent (Track A) and ordinary/squarefree Lambert (Tracks B, D)

Reviewer: Claude Sonnet 5.5. Authors under review: GPT-6.2 Sol and Gemini 4 Neon. Repository baseline: `e3efa59`.

**Scope disclaimer.** This is a cross-provider AI review. It is **not independent human peer review**. A finding of "no Critical issue" means that one model, working from first principles and re-running the scripts, found no fatal error. It does not mean the results are refereed.

Reviewed files:

- `notes/phase37/w1-signed-descent-sol-gemini.md` with `scripts/phase37_signed_descent_sol.py` (Track A).
- `notes/phase37/w1-ordinary-squarefree-sol.md` with `scripts/phase37_ordinary_squarefree_sol.py` (Tracks B and D).

Neither the reviewed notes and scripts nor `docs/registry/`, `docs/benchmarks/`, `README.md` or `site/` were edited.

---

## 0. Verdict

| Target | Critical | Moderate | Minor | Verdict |
|---|---:|---:|---:|---|
| Track A (Theorems 1–4, Prop. 2.1, §3) | 0 | 3 | 7 | **Accept with repairs.** The mathematics survived every independent check I could make. The Moderate items are proof-presentation gaps, one of which (Theorem 4 for all ℓ) is an over-claim relative to the certified evidence. The stated conclusions are true. |
| Tracks B, D (§1–§4) | 0 | 0 | 5 | **Accept, conditional on the inherited inputs.** The new deductions are internally coherent. The unconditional claims depend on GF-136, GF-165, GF-176, GF-178, GF-186 and the Phase 36 helper functions. I did not re-derive those. |

No Critical finding. Both scripts exit 0 and every printed number matches the notes (§1).

---

## 1. Reproduction

Commands run from the worktree root:

```
python -B scripts/phase37_signed_descent_sol.py          # exit 0, about 44 s
python -B scripts/phase37_ordinary_squarefree_sol.py     # exit 0
```

### Track A printed numbers versus the note

| Quantity | Script output | Note | Match |
|---|---|---|---|
| `C_{s2,odd}`, `raw_+`, `raw_-` | 1.177436, 0.588718, 0.350914 | 1.177436, 0.588718, 0.350914 | ✓ |
| `F_0..F_6(200)` upper bounds | ≤1e-18 (prints 0.000001 at 6 digits), 0.008986, 0.056467, 0.174574, 0.360341, 0.569321, 0.749426 | same | ✓ |
| `E(200)` | 113.291225 | 113.291225 | ✓ |
| `E_+(2^k)`, k ≥ 20 | 0.500740 (min at k=20) for k in [20,29]; 0.525609 for k ≥ 30 | same | ✓ |
| `E_+^*(2^k)`, k ≥ 19 | 0.506081 (min at k=19) for k in [19,29]; 0.533806 for k ≥ 30 | same | ✓ |
| 10 fixed-k `f_1` enclosures (k = 20, 30, 50, 78, 100, 200, 500 ordinary; 19, 78, 100 squarefree) | e.g. [0.198262, 0.499260] width 0.300998; [0.201296, 0.493919] width 0.292623 | Theorem 3 table | ✓ all ten rows |
| Case counts | 30368 exact cases, 658 Bernstein/threshold/bracket checks, 230409 grid entries | §5 | ✓ |

The counts are consistent: 3⁸·4 = 26 244 carry cases plus 4+8+16+4096 = 4124 radix blocks gives 30 368. The grid count (25 601 grid points) × 9 arrays gives 230 409. The 658 Bernstein checks decompose as 48·13+1 = 625, plus 11, 12 and 10.

### Tracks B, D printed numbers versus the note

| Quantity | Script output | Note | Match |
|---|---|---|---|
| `D_59` | 30642491864628854788/34011184385901985733 = 0.90095 | `55/59 − (2^54−1)/(2^59−1)` > 9/10 ≥ `D_58` | ✓ |
| `E(4)`: `O_16`, `D⁺` | 0.8361023, 0.928861 (exact rational printed) | 0.8361023, < 0.928861 | ✓ |
| `E(8)`: `O_11`, `D⁺` | 0.6971584, 0.868436 | 0.6971584, < 0.868436 | ✓ |
| `E(16)`: `O_10`, `D⁺` | 0.6168711, 0.843470 | 0.6168711, < 0.843470 | ✓ |
| Three conditional gaps | 0.100010, 0.101139, 0.101806, each > 1/10 | §3 "Conditional" | ✓ |
| Carry and pile tests; transport counts and Poisson centred moments | passed | §4 | ✓ |

The (G, cap, J) triples and the `t_0` floors in §3 agree with the `cases` tuple in the script.

---

## 2. Independent checks I ran (none of these is part of the repository)

These are in my scratchpad. They are checks of the reviewed claims, not certificates.

1. **Independent canonical-NAF floor DP.** I recomputed κ(ℓ) with a separate dynamic program over the pair of state costs (w₀, w₁), counting blocks by distribution. It reproduces κ(2)=κ(3)=1/4, κ(4)=9/32 and κ(12)=2579/8192 exactly. It also gives κ(5)=23/80 and a monotone table through ℓ=40:

   | ℓ | κ(ℓ) |
   |---|---|
   | 5 | 0.2875 |
   | 6 | 0.296875 |
   | 11 | 0.313121 |
   | 12 | 0.314819 |
   | 16 | 0.319445 |
   | 23 | 0.323671 |
   | 40 | 0.327778 |

   Note that κ(11) = 0.313121 < 0.313211 = 0.939632/3, so ℓ = 12 is exactly the first ℓ at which the E₊(8) comparison works.
2. **Theorem 1 numerically.** For E₊*(2²⁰) with N = 3·10⁵ I built the bit-expanded streams P and M and their unwrapped tails. The digits of Z = P − M lie in {0,1}. The inequality `f₀ ≥ frac{T_P ≥ T_M} + f₁(M) − avg p̃` is verified. It holds with equality up to 10⁻¹⁵ (0.746953…) because T_M ≈ 0 here. This confirms the identity and the sign conventions, including the "P in the role of M with the other stream zero" usage.
3. **Poisson–Dirichlet(1) Monte Carlo for Prop. 2.1.** I stick-broke 4·10⁶ samples and counted parts greater than 1/200:

   | Quantity | Monte Carlo | Certified upper bound |
   |---|---|---|
   | E[W] | 5.2975 | log 200 = 5.2983 |
   | P(W ≤ 1) | 0.00901 | 0.008986 |
   | P(W ≤ 2) | 0.05642 | 0.056467 |
   | P(W ≤ 3) | 0.17424 | 0.174574 |
   | P(W ≤ 4) | 0.36003 | 0.360341 |
   | P(W ≤ 5) | 0.56864 | 0.569321 |
   | P(W ≤ 6) | 0.74862 | 0.749426 |
   | E[2^W] | 112.44 | 113.29 |

   Every comparison is consistent with an upper bound within Monte Carlo error. The one near-tie is P(W≤1) = 0.00901 against 0.008986. That is 0.5σ (σ ≈ 4.7·10⁻⁵), so it is consistent but not a decisive confirmation of that single entry. This independently supports the stick-breaking model and the discretisation.
4. **Slack sensitivity of Theorem 2.** I re-ran `adaptive_cut_bound` and `all_larger_bound` with `BAD_SLACK` changed:

   | BAD_SLACK | E₊ k=20 | E₊ k≥30 | E₊* k=19 | E₊* k≥30 |
   |---|---|---|---|---|
   | 1e-10 (script) | 0.500740 | 0.525609 | 0.506081 | 0.533806 |
   | 1e-7 | 0.500715 | 0.525583 | 0.506056 | 0.533780 |
   | 1e-5 | 0.498203 | 0.522967 | 0.503542 | 0.531164 |

   The k = 20 case fails at 1e-5 (see finding A-m5).
5. **Finite digit measurements (not proofs).** Using 6·10⁵ bits of the c(m)-expansion: ones-frequencies of 0.260 for E₊(2²⁰), 0.254 for E₊(2⁵⁰) and 0.253 for E₊*(2¹⁹). Base-4 digit "00" has frequency 0.548 for E₊(16), and base-16 digits of E₊*(8) are far from uniform. All of this is comfortably inside the certified enclosures and base-nonnormality claims. These are finite measurements only and carry no evidential weight for the theorems.

---

## 3. Track A audit

### 3.1 Theorem 1 (signed-floor carry conservation): **correct**

- T_j(Z) = T̃_j(P) − T̃_j(M); `2^j Z − T_j(Z)` is an integer; `C₀ = ⌊Z⌋ = 0`. So `d_j = p̃_j − m̃_j + C_j − 2C_{j−1}` holds exactly. I re-derived it from `floor(2^j Z) − 2 floor(2^{j−1}Z)` and it agrees with the note's derivation through `⌊2T_{j−1}⌋`.
- The telescoping sum `Σ(C_j − 2C_{j−1}) = −ΣC_j + 2C_N − 2C₀` is correct.
- The two-case bound `−⌊m⌋ − 1_{p<m} ≤ ⌊p−m⌋ ≤ ⌊p⌋ − 1_{p<m}` is correct. Case p<m uses p ≥ 0, so p−m ≥ −m and ⌊−m⌋ ≥ −⌊m⌋−1.
- The f₀⁻ and f₁⁻ consequences follow, using `liminf(a+b+c) ≥ liminf a + liminf b − limsup c`. The auxiliary identity `Σ(m̃_j − ⌊T̃_j(M)⌋) = Σd_j(M) + 2⌊T̃₀(M)⌋ − 2⌊T̃_N(M)⌋` is right.
- `check_signed_floor_carries` exercises the identity and both bounds on 26 244 cases.
- **A-m1 (Minor).** The note says the identity for d_j(M) is obtained "with P = 0". Literally P = 0 gives Z = −M ∉ (0,1). The correct statement is: take the stream M in the role of the positive stream and the opposing stream zero. The identity `d_j = a_j + ⌊T_j⌋ − 2⌊T_{j−1}⌋` is a statement about `d_j := ⌊2^j X⌋ − 2⌊2^{j−1}X⌋` for any X ≥ 0, so M ≥ 1 is harmless. Fix the wording.

### 3.2 §1.2–§1.3 (bit expansion, popcount Euler product): **correct**

- The coefficient formulas c₊(m) = (1−v₂(m))τ(odd m) and c₊*(m) ∈ {2^{ω(odd m)}, 0, −2^{ω(odd m)+1}} are right. I re-derived both from the alternating expansion of 1/(2^{kn}+1) and the divisor structure of m.
- The densities 1/(2k) and 1/(4k) for E₊* (U = 1, one bit per atom) are right.
- For E₊, U(m) = odd(|1−a|)·odd(τ(r)). Submultiplicativity `s₂(ab) ≤ s₂(a)s₂(b)` is true (expand the product of two sums of powers of 2, then carries only reduce the count). The multiplicative majorant `g(p^e) = s₂(odd(e+1))` has h = μ∗g with h(p)=0, h(p²)=1, |h(p^e)| ≤ e+1. So Σ|h(d)|/d converges and g has a mean over odd r equal to the Euler product.
- The factor expansion `1 + p⁻² − p⁻³ + (1−1/p)Σ_{e≥4}(g−1)p⁻ᵉ < 1 + p⁻²` for p > 10⁴ is correct. The tail `Σ_{p>10⁴}p⁻² < 1/(2(10⁴−1))` is valid. `exp(x) ≤ 1/(1−x)` is applied in the right direction. The geometric tail `((E+2)p − (E+1))/(p^E(p−1)²)` for `Σ_{e>E}(e+1)p⁻ᵉ` is right. All roundings in `certify_s2_constants` are upward.
- `raw_− = C_{s2,odd} Σ_{a≥2} s₂(odd(a−1))/2^{a+1}`, with tail `42/2⁴¹ = Σ_{a≥41} a/2^{a+1}`, is right. `ρ ≤ (raw₊+raw₋)/k = 0.939632/k` is right.
- **A-m2 (Minor).** The claim `|C_N| + ⌊T̃_N(P)⌋ + ⌊T̃_N(M)⌋ = O(N^{1/2})` is asserted without proof. Only o(N) is needed. It follows from |c(m)| ≤ τ(m) ≪ N^ε and the geometric decay of tail columns. Replace "O(N^{1/2})" by "O(N^ε)" or add the two-line argument.

### 3.3 Proposition 2.1 (stick-breaking) and `mark_enclosures`: **correct modulo existence of the limits**

- The derivation of `uF_r(u) = ∫_{u−1}^u F_r + ∫_0^{u−1}F_{r−1}` is the classical log-weighting argument.
  - Σ log m = Σ_{p^k|m} log p.
  - The p ≤ z case preserves ω_{>z} at ratio t ∈ [u−1,u].
  - The p > z case increments ω_{>z} at t ∈ [0,u−1].
  - Mertens' first theorem supplies the change of variable σ = log p = (log z)(u−t).
  - Prime powers cost O(1/log M).
- F₀ is the Dickman function (u F₀ = ∫_{u−1}^u F₀). This is a nice sanity check on the equation.
- The E-equation (weight 2 for p>z) gives `uE' = E(u−1)` and E ≤ u: since E' ≤ (u−1)/u < 1, E(u) ≤ 1 + (u−1) = u by induction. `uF_r' = F_{r−1}(u−1) − F_r(u−1) ≤ 0` is correct, using F_{r−1} ≤ F_r.
- Part 3 identities (`E(W−a−1)₊`, `E(b+1−W)₊`, `E|W−(b+1)|`) are correct tail-sum identities. E[W] = log u requires uniform integrability, and that holds because W ≤ ⌊u⌋.
- Conditioning on a fixed P-smooth part and the dyadic block only perturbs u by o(1). For good m, U(m) depends only on m_{≤P}, so the bound `Σ U 2^W ≤ opponent_magnitude·E(u)` is a product of independent factors.
- **Rounding directions in `mark_enclosures`: all correct.**
  - F_r is non-increasing, so the left-endpoint Riemann sum over [t_i, t_{i+1}] is an upper bound. Both the F_r and F_{r−1} integrals use left endpoints.
  - E is non-decreasing, so the right-endpoint sum is an upper bound. Moving E(t_n) to the left side and dividing by n−1 is legitimate.
  - I traced the code indices:
    - `Σ_{i=n−G}^{n−1}U_r(t_i) = sums[n] − sums[n−G]`
    - `Σ_{i=0}^{n−G−1}U_{r−1}(t_i) = prev_sums[n−G]`
    - `Σ_{i=1}^{n−1}E(t_i) = exp_sums[n] − SCALE`
    - `Σ_{i=1}^{n−G}E(t_i) = exp_sums[n−G+1] − SCALE`
    - All use `ceil_div`.
  - Only previously computed upper bounds enter, so there is no circularity.
- **A-M3 (Moderate).** The proof of Prop. 2.1 derives the integral equations assuming the limits F_r(u) and E(u) exist, and the differentiations assume continuity. No existence argument is given. Repair, either:
  - (a) cite the classical result: the limiting law of the normalised logs of the largest prime factors is Poisson–Dirichlet(1) (Billingsley 1972; Donnelly–Grimmett 1993; Knuth–Trabb Pardo), so F_r(u) = P(PD₁ has ≤ r parts > 1/u) and E(u) = E[2^{#parts>1/u}]; or
  - (b) prove convergence by induction on ⌊u⌋ from the same recursion with explicit O(1/log M) errors.
  
  My Monte Carlo (§2, item 3) agrees with the enclosures in either case. This is Moderate rather than Minor only because the existence is silent in a note that labels Prop. 2.1 a Paper proof.

### 3.4 §3 geometry: **correct; no off-by-one found**

- **Window cardinality.** [q₀ − a − h + b + 1, q₀ + Δ + 1] has (q₀+Δ+1) − (q₀−a−h+b+1) + 1 = h + a + Δ − b + 1 columns. This matches the script's `offset = o(a + buf − b + 1)` together with `(3/4)h`.
- **Rate algebra.** s(h−1)/k + sv/k + o(h+a+Δ−b+1)/k = t_h(Δ) − s/k + sv/k, using s + o = 3/4. ✓
- **Injectivity (Lemma 3.1).** The proof works but is stated sloppily. A correct write-up: suppose (m,h) ≠ (m₂,h₂) with j(m,h) = j(m₂,h₂). If q₀(m) > q₀(m₂) then h > h₂ and q₀(m₂) ∈ [q₀(m)−h+1, q₀(m)−1], which I(m,h) condition 1 forbids. If q₀(m) = q₀(m₂) then h = h₂, and condition 1 with strict priorities (a.s. distinct) selects one. This is independent of how Δ_h varies, because condition 1 does not involve Δ. (A-m3, Minor: add this proof.)
- **Sieve polynomial.** I verified that p(x) = (1−x)Π(1−x/r), r ∈ {2,3,5,6,8,9,11,12,14,15,17,18}, has p(n) ≤ 0 for all integers n ≥ 1. The signs are as follows: for n=4,7,10,13,16 an odd number (3,5,7,9,11) of negative factors, p(n)=0 at the roots, and 13 negative factors for n ≥ 19. The pairing of lower factors with odd order and upper factors with even order is correct: odd j means f_j < 0 means an upper bound on the factorial moment, i.e. J = j+1 even, i.e. an upper sieve factor. Anchor goodness is built into `factors[0] = 1 − 4·single − 2·EPS` (J=1), which multiplies the constant term c₀.
- **Monotonicity and positivity.** `prove_monotone`: the Bernstein form on 48 subintervals of [0,6] is correctly implemented (Taylor shift in `powers`, `C(i,j)/C(n,j)` weights), and checks −p_adj′ ≥ 0 and p_adj(6) > 0. Together these give positivity and non-increase on [0,6].

### 3.5 §3.3 five-mode accounting

I checked that the five modes plus the sieve exclusion exhaust T_j^{opp} (case list: good opponents q₀ ≤ j+b+1 [mode 3]; q₀ in the window [excluded by I]; q₀ ≥ q₀(m)+Δ+2 [mode 5, far]; bad opponents q_act ≤ j [contribute 0]; q_act ∈ [j+1, q₀(m)] [mode 4]; q_act ≥ q₀(m)+1 [mode 5, right]).

- **Mode 1** (W(m) = 0): density s·F₀/k per h (script `w0_drop = s·cdf[0]` in `per_step`). ✓ The W ≥ 1 floor gives T^{anchor} ≥ 2^{W}·2^{j−q₀} ≥ 2·2^{j−q₀}.
- **Mode 2** (anchor overshoots): `q_act ≤ j ⇔ h ≤ W − a − 1`; at most (W−a−1)₊ lost values of h; expectation s/k·(log u − a − 1 + ΣF_r). ✓
- **Mode 3** (left good opponents spill): j ∈ [q₀(m′)−b−1, q₀(m′)−W(m′)−1], so (b+1−W)₊ columns, independent of Δ; expectation o/k·ΣF_r. ✓
- **Mode 4** (bad opponent in [j+1, q₀(m)]): each bad m′ ruins at most H+a+1 columns j, hence at most that many (m,h) pairs by injectivity; total (H+a+1)(bad)/k. In the script `bad` is charged once per h plus `(a+1)·bad` at the end. ✓ This is conservative: the true bad-opponent density per column is o·bad/k, and the anchor-goodness deficit is already in `factors[0]`, so `s + o = 3/4 < 1` leaves slack.
- **Mode 5** (far good and right bad, strict inequality). The split 2 = 2(1−τ) + 2τ, with the non-strict failure events `X ≥ c`, gives T^{opp} < 2·2^{j−q₀} ≤ T^{anchor}. The strictness is correct and covers the negative case, which needs strict T_M > T_P.
- **A-M2 (Moderate): the transfer of density bounds to surviving anchors is not stated.** Modes 4 and 5 assert "Markov failure rate at step h at most …", but the Markov bound is applied to a sum over surviving anchors (m,h), whose expectation is not controlled by the opponent density without an argument. The argument exists and is valid, and conclusions survive, but the note never gives it:
  - For fixed h the map q₀(m) ↦ j is a bijection, and by injectivity each column has at most one surviving anchor.
  - Far good tail: each opponent m′ pairs with the unique column q₀(m′) − d, d ≥ Δ+2, so Σ_{m surviving} Σ_{m′ far} U 2^{W} 2^{−d} ≤ Σ_{m′} U 2^{W} Σ_{d ≥ Δ+2} 2^{−d}. This yields exactly `mag·E/(k 2^{Δ+2}(1−τ))`.
  - Right bad tail: for fixed m′ the surviving anchors lie at distinct columns q < q_act(m′), so Σ_q 2^{q−q_act(m′)} < 1.
  
  **Repair:** add this fixed-h bijection paragraph. Without it a reader will suspect an unproved independence between anchor survival and opponent magnitudes.
- Modes 1–5 plus the sieve use Phase 36 inputs (single, H₀ < 7/2, the Selberg/band-Bonferroni factors). I did not re-derive those. Note that `U` is bounded for good atoms only through the P-smooth part. For bad non-squarefree atoms the magnitude is covered by `BAD_SLACK`, with the P-selection issue noted in A-m5.

### 3.6 §3.4 `companion_floor`: **correct**

- The block-occupancy inequality `1_{occupied} ≤ Σ_{j∈B_u} d_j(M) + c_{u−1}(M)` is right. If all digits in the block are 0 and some m_{j₀} ≥ 1, then c_{j₀−1} = (m_{j₀}+c_{j₀})/2 ≥ 1/2, hence ≥ 1, and the argument propagates down to c_{u−1}.
- Averaging with carry conservation gives `(L−1)f₁⁻(M) ≥ liminf occupancy − limsup avg m̃`. ✓
- Even-order Bonferroni `1_{N≥1} ≥ Σ_{j=1}^{2r}(−1)^{j−1}C(N,j)`, with odd j getting lower sieve factors and even j getting upper sieve factors, is correct. This is exactly what `factors[j−1]` does in the code.
- The shift from proxy `q₀−(b+1)` to `q_act` empties at most |W−(b+1)| blocks per opponent (a one-sided symmetric-difference count), so `(o/k)E|W−(b+1)|` with Prop. 2.1(3). ✓ The code takes the minimum over b′ ∈ [2,7] of valid upper bounds, which is legitimate.

### 3.7 §3.5 `all_larger_bound`: **correct**

I re-derived the Riemann comparison for a positive, non-increasing p_adj:
`P(t_h) − P(t_h − s/k′) ≥ (s/k′)p(t_h)`; `(3/(4k′))p(t_h) ≥ ∫_{t_h}^{t_{h+1}}p`; and the final step `h = H(k′)` is valid because `t_H ≤ T_max < t_H + 3/(4k′)`. Then `H(k′)/k′ ≤ T_max/(3/4)` and `t₁ ≤ first = (3/4 + offset)/K₀` give the closed form, which the script implements verbatim. Dropping the companion term (≥ 0) is conservative.

- **A-m4 (Minor).** The closed form is asserted for every integer k′ ≥ 30 with k′-independent constants (`single`, `factors`, p_adj, Δ). That is right provided the Phase 36 local theorem holds for every fixed k′ with the same slack parameters, which is what the Phase 36 construction claims. State this dependency explicitly.

### 3.8 Theorem 4 (canonical-NAF radix floors)

**Correct as far as certified.**

- The NAF argument is sound.
  - NAF minimises the ℓ¹ weight among signed-digit representations with repeated powers allowed, and `Σ|s_j| + |C_N| ≥ Σ|e_j|`.
  - The tail bound 2/3 < 1 puts the floor carry in {0, −1}.
  - The binary-digit equation `e_i = d_i + s_i − 2s_{i−1}` follows from `b_i − E_i = c_i`, using the integer prefix `⌊I_N/2^{N−i}⌋`.
  - The free endpoint states `s₀, s_ℓ ∈ {0,1}` are a valid relaxation.
- κ values were reproduced independently (§2, item 1).
- The signed-density bounds (0.234908 < 1/4 for E₊ at k ≥ 4; 3/16 for E₊* at k ≥ 4; E₊*(8) at exactly 1/4; E₊(8) at 0.313211 < 2579/8192 = 0.314819) are right.
- **A-M1 (Moderate): over-claim relative to certified evidence.** The theorem states simple nonnormality "in base 4, 8, 16, and **every** base 2^ℓ (ℓ ≥ 2)" (item 1), "base 16 and **every** base 2^ℓ (ℓ ≥ 4)" (item 2), and "base 2¹² (and **every** base 2^ℓ with ℓ ≥ 12)" (item 3). The script certifies only ℓ ∈ {2, 3, 4, 12}. The statements are TRUE (see below), but the proof as written does not establish them for other ℓ.

  **Repair, in four steps.**
  1. **Superadditivity lemma.** w_min(B₁B₂) ≥ w_min(B₁) + w_min(B₂). Any admissible (s₀,…,s_{ℓ₁+ℓ₂}) restricts to admissible assignments on each part (the interface state s_{ℓ₁} is shared and the endpoints of each part are free in the definition). Hence ℓκ(ℓ) is superadditive: (ℓ₁+ℓ₂)κ(ℓ₁+ℓ₂) ≥ ℓ₁κ(ℓ₁) + ℓ₂κ(ℓ₂).
  2. Every ℓ ≥ 2 is a sum of 2's and 3's, so κ(ℓ) ≥ 1/4 for all ℓ ≥ 2 (item 1).
  3. For ℓ ≥ 6, write ℓ = 4 + (ℓ−4) with ℓ−4 ≥ 2. Then κ(ℓ) ≥ (4·9/32 + (ℓ−4)/4)/ℓ > 1/4. Add the direct values κ(4) = 9/32 and κ(5) = 23/80 (both > 1/4) to get κ(ℓ) > 1/4 for every ℓ ≥ 4 (item 2, which needs strictness since ρ = 1/4 exactly).
  4. Compute κ(ℓ) exactly for 12 ≤ ℓ ≤ 23 by the pair-state DP (polynomial time); the minimum is κ(12) = 0.314819 > 0.313211. Every integer ℓ ≥ 12 is a sum of parts in [12,23], so superadditivity gives κ(ℓ) ≥ min_{12≤ℓ′≤23} κ(ℓ′) = κ(12) for all ℓ ≥ 12 (item 3).

  My table (§2, item 1) confirms κ is increasing for ℓ ≤ 40, consistent with this repair.

---

## 4. Tracks B and D audit

### 4.1 §1 (power-saving deviations and squarefree Gaussian fluctuations): **coherent; one-line items only**

I audited the logic of the moment comparison and the transfer from the truncated to the actual stream.

- **Chebyshev strip argument is sufficient.** The far-source hit probability is bounded under P_N (average over cuts j), not for a fixed j: each source hits at most v cuts, so the average of far hits is ≤ (v/k)·P(|U−μ_z| ≥ T√L − v) ≪ W/T². My first worry was that a Chebyshev bound for the sum over sources diverges. That worry applies to a fixed j but not to the cut average used here.
- **Product cutoff.** The product of hit primes in (P, z] at most x^{1/(8r)}, by Markov on E log(product) ≤ Σ_{p≤z} log p/p ≪ β log x, costs O(rβ) per source. With r sources the joint hit modulus is at most x^{1/8}, consistent with the error exponent −1 + 1/8 + (2m₀+4)β + o(1) in step 3.
- **Choices β = W^{−2r−8}/(100r), T = W^{r+4}.** These give the comparison error `O(W^{s−r−4})` in order s ≤ r (error before rounding W^d(β + W^{−r−4} + T^{−2})), so Markov on the centred 2m-th moment with r = 2m gives W^{−m} for fixed k, a, m.
- **Transfer to the actual stream (§1, "Transferring").**
  - Squarefree: the left displacement per source is at most π(5) + Y(n). Moving one point left by u changes at most 2min(u,W) window indicators over all cuts. So the average |S_W^{true} − S_W^{approx}| per cut is O(log(1/β)/k) = O(r log W/k), and its ratio to √(W/k) → 0 provided r grows slowly with W.
  - Ordinary: the mark is the popcount of L_P(n) = Π_{p≤P}(1+v_p(n)), with exceptions (p² above P, cap e₀) discarded. Each exceptional or over-displaced bit affects O(W) cuts, and `τ(n) = L_P(n)·2^{U+Y}` is exact off the exceptions. The two-sided window comparison (j+B₀, j+W] ⊂ true ⊂ (j, j+W+B₀] costs O(log W) in the mean.
- **Double-limit quantifiers.** The diagonal argument (choose r(W) → ∞ slowly, thresholds W_r beyond which all fixed-order errors are ≤ 1/r, argue by contradiction along a sequence of failing (W, N)) is a valid pattern for `lim_W limsup_N`. The Gaussian moments are determined by their moments. Normalised centred compound-Poisson moments tend to Gaussian ones since only pair partitions attain the top degree (the script checks the partition counts: leading coefficient (2m−1)!! and degree m for orders up to 16).
- **Order of limits is correctly disclosed.** The CLT regime requires N → ∞ before W. This cannot be tested numerically at accessible N (√(loglog N) is about 1.6). So I treat this section as "Paper proof, unverified numerically", which is how it is labelled.
- **B-m1 (Minor).** The truncated-model comparison (steps 1–4) rests on the GF-136 fixed-dimensional local inversion and the log-band CRT sieve in the independent-prime-residue model, applied to r = r(W) → ∞ distinct sources with constants `O_{k,r}`. The diagonal argument handles growth in r correctly, but the note should state explicitly that GF-136 is used only for each fixed r.
- **B-m2 (Minor).** The constant `C ∈ [1.339103, 1.339116]` is taken as given (it is established in Phase 24/34/35 and also hard-coded in the script; the script does not verify it). A finite check I ran (mean of `popcount(τ(n))` over n ≤ 2·10⁶ is 1.33899) is consistent. The note should cite its source rather than call it "the ordinary divisor-popcount mean" bare.

### 4.2 §2 (exclusion of the all-ones raw component; seam closure; k ≥ 2 recovery): **correct given GF-186 and the §1 estimates**

- **Exclusion of `ν(A ≡ 1)`.** For every joint limit ν along a subsequence, cylinder probabilities converge. All-ones raw ⊂ {S_W = W} for every W. By the Gaussian comparison, P_N(S_W = W) ≤ P_N(|normalised| ≤ ε) → Φ(ε) − Φ(−ε) ≈ 0.8ε as W → ∞ along limsup_N. Then ε ↓ 0 gives `lim_W limsup_N P_N(S_W = W) = 0`, hence `ν(A ≡ 1) = 0` for every ν. This is a valid use of the double limit.
- **Raw mean one in every ergodic component.** This follows from §1: ν(|S_W − ρW| > aW) ≪ W^{−m}, and the ergodic theorem forces every component to have mean ρ. The claim that no component can avoid raw holes follows: an invariant component with A ≥ 1 and mean 1 must equal 1.
- **Seam closure.** GF-186 gives the exact error `lim_W limsup_N E_N(c_j − c_j^{[W]}) = max_ν ν(A ≡ 1, d ≡ 0)`. Excluding A ≡ 1 closes it to 0. The note correctly states that simple normality of E*(2) remains **Open**, consistent with Phase 36 ("even a proof excluding the all-zero seam would only turn the full mean into fixed-width expectations").
- **Completed-word and gap estimates at k ≥ 2.** I re-derived the carry propagation. A completed 0^{2H} block forces either a raw void in the second half (central carry 0, giving H raw zeros against a fixed positive mean ρ) or all outgoing carries in the first half ≥ 1 with raw mass ≥ H + 1 − c_{j+H} > ρH(1+a) for ρ < 1. A completed 1^H block forces raw mass ≥ H − c_{j+H}. Both exceed ρH by a fixed fraction outside a carry-tail event of probability O(H^{−m}), and the carry tail follows from the geometric raw tail (a raw entry ≥ M lies inside a window of width M/(4(1+ρ)) with a fixed proportional deviation) and Jensen. This needs `0 < ρ < 1`, which holds for k ≥ 2 (ordinary ρ = C/2 ≈ 0.670; squarefree ρ ≤ 1/2). The inequality `g·1_{g>2H} ≤ 2(g−H)₊` and the total-gap-length identity are correct, giving uniform integrability of the gap law with mean 1/f.
- **B-m3 (Minor).** The key sentence "GF-186 identifies both constant completed components with the two carry choices on the raw all-ones event" is correct as a restatement, but the reduction `max_ν ν(A ≡ 1, d ≡ 0)` to `ν(A ≡ 1)` implicitly uses `{A ≡ 1, d ≡ 0} ⊂ {A ≡ 1}` only. State that no further property of d is needed.

### 4.3 §3 (D⁺ bounds and the BA-70 barrier)

- **BA-70.** The periodic orbit measure of 1/(2⁵⁹−1) has `D₅₉ = 55/59 − (2⁵⁴−1)/(2⁵⁹−1) = 0.90095 > 9/10 ≥ D₅₈` (max over arcs of 55 consecutive phases; 56 and 57 phases give 0.887 and 0.841). The mixture with weight 1/2048 of the fair Bernoulli measure has discrepancy exactly (1 − 1/2048)·D₅₉ = 0.90051 > 9/10, since λ(I) − |I| = (1−ε)(μ(I) − |I|) for λ = (1−ε)μ + ε·Leb. Words: the periodic cycle has `000:56, 001:1, 010:1, 100:1` per period; the mixture has full support and both transition frequencies (1−ε)/59 + ε/4 > 1/59. The margin over 0.9 is tiny (5·10⁻⁴), but exact arithmetic is used and the script asserts it. The note correctly says this is an invariant-measure barrier, not an orbit.
- **Chain lemma and arc geometry (my re-derivation).**
  - Lift the H consecutive hit phases to the same real interval of length ℓ < 1/4. The adjacent differences 2v_i − v_{i+1} lie in a real interval of length 3ℓ < 1, hence equal one integer n. Then v_i − n doubles, so |v₀ − n| ≤ ℓ/(2^{H−1}−1) and the whole arc lies within ℓ/(1−2^{1−H}) of n. ✓
  - Dichotomy per prefix: either an H-chain (or a five-chain) pins the arc inside the radius-2^{−r−1} ball (resp. radius < 2^{−r}), or the exclusion fraction is at least e(H,r) = max(1/H, min(1/5, (r−1)/(H+r−2))). The latter uses that after a maximal string of at most H−1 hits, the next r−1 shifts stay in the leading-digit run and cannot return to the arc (doubling of norm, with no wraparound as long as norm < 1/2). ✓
  - The b_r count: phases with leading zeros a ≤ r have norm ≥ 2^{−r−1}, hence are non-hits when the arc has radius < 2^{−r−1}. The per-run count `min(m,r)+1 ≥ (r+1)min(m,G−1)/(G−1)` holds (I checked the inequality `(m+1)(G−1) ≥ mG`).
  - `phase_gap` minimises G(ℓ) = ℓ + max_{tests: ℓ < length} g over the left-limit edges; this is the correct minimum of a piecewise-increasing function whose maximum drops at thresholds `(2^{H−1}−1)/2^{H+r}`.
  - The conversion to O_G > C/k + (G−1)t₀: occupied windows ≤ (ones + capped-run charge) + carry, ones + carry = raw mean = C/k, giving capped-run density ≥ O_G − C/k.
- **Second-moment occupancy (GF-178 transfer).** I checked the two structural points that the max-over-offset kernels could break.
  - The off-diagonal term needs only the total mass of the cross-correlation of two kernels over all translations, which is the product of their masses (true for any kernels).
  - The occupancy bound `P(S_corr > 0) ≥ (E S_corr)²/E S_corr² ≥ (E S_corr)²/E S_prov²` is valid because the corrected score is the provisional weight restricted to a subset of marks, so corrected ≤ provisional pointwise, while corrected > 0 implies a true bit lies in the window.
  - The mass bookkeeping is right: scores are doubled, so the first-moment loss is 2·E[h²] = 2·shift_cost and the displacement test `0 ≤ mass − retained ≤ 2·shift²` for |shift| ≤ span, with the total mass `≤ 2(span+1)²` used beyond span.
  - The CRT residue distribution (code `local[odd_part % modulus] += (p−1)p^{cap−factor}`) rounds down at 2⁻⁵⁶, and the missing mass is assigned to the maximum (upper) first and second sums, as stated.
  
  I did not re-derive the sieve factors `exponential_loss(...)` and `check_displacement(...)` (imported from `phase36_w2_lambert_discrepancy.py`), nor the Phase 36 GF-178 pair calculation itself.
- **B-m4 (Minor).** The note should state in one sentence that the occupancy bound is for the corrected-vs-provisional score as in my bullet above, since the sentence "The second moment uses the provisional scores" reads as if provisional scores enter the first moment.
- **B-m5 (Minor).** The tolerances in §3 ("0.0111", "0.07114") are consistent with the script; the "Conditional" inputs are correctly labelled Conditional and no benchmark status is claimed. Fine as is. The note might list explicitly which published/registered result each unconditional claim rests on (GF-178, GF-186, GF-165, GF-135, GF-136), since that is not recorded on the front matter.

### 4.4 §4 (carry closure tests and isolation): **correct**

I re-derived the identities `c_{j−1} = a + q + bp`, `d_j = (b+p) mod 2`, `c_{j−1} ≥ a + 1_{b=1, c_j ≥ 1}`, the disjoint horizon layers, the upper comparison `limsup E(c_j − c_j^{[H]}) ≤ P(V_H mod 2^H ≥ 2^H − M) + K M^{−s} + 2^{−H}ρ`, and the isolated-pile word `10^h1` for `m = 2^{h+1}+1` with guards. The threshold arithmetic is correct: for E(4), `C/2 − 1/2 ∈ [0.1695515, 0.169558]`; for E(2), `C − 1/2 ∈ [0.839103, 0.839116]`; `11/100 + 6/100 = 17/100 > 0.169558`. The script checks all of these over all raw words of length 4 with entries in {0,…,4}.

---

## 5. Not independently verified

- Phase 36 local Gaussian factorial-moment theorem (GF-176) and its parameters (u = 200, γ = 1/26, the Selberg/band-Bonferroni constants `single`, `factors`, `H₀ < 7/2`, `C_{U,odd}`, `C_{U,+}`).
- GF-136, GF-135, GF-165, GF-178, GF-186, GF-137/BA-73 and Phase 35 stationary limits, as inputs.
- `exponential_loss`, `check_displacement` and the finite CRT replay inside `phase36_w2_lambert_discrepancy.py`.
- The closed-form of `rat_*` helper functions (the AST audit shows only that they use no floats; I did not audit their rounding directions).
- The numerical value C ∈ [1.339103, 1.339116] (I checked only that a finite truncated mean is consistent).

---

## 6. Complete findings list

**Critical:** none.

**Moderate:**

- **A-M1.** Theorem 4: "every base 2^ℓ" claims exceed the certified ℓ ∈ {2,3,4,12}. The claims are true. Repair: superadditivity of ℓκ(ℓ) plus κ(5) and κ(12..23) (§3.8).
- **A-M2.** §3.3 modes 4–5: the Markov bound is applied to a sum over surviving anchors without the fixed-h bijection argument that makes it valid. Repair in §3.5.
- **A-M3.** Prop. 2.1: existence and continuity of the limits F_r, E are not argued. Repair: cite the Poisson–Dirichlet(1) limit law, or prove convergence by induction on ⌊u⌋ (§3.3).

**Minor:**

- **A-m1.** "P = 0" wording in Theorem 1 proof.
- **A-m2.** `O(N^{1/2})` boundary bound unproved (only o(N) needed).
- **A-m3.** Lemma 3.1 proof imprecise; use the two-case argument in §3.4.
- **A-m4.** State explicitly that Theorem 2 for all k ≥ 30 relies on Phase 36's local theorem holding at each fixed k with k-independent constants.
- **A-m5.** `BAD_SLACK = 10⁻¹⁰` differs from Phase 36's `eps_P = 10⁻⁷` with no stated P-selection rule. The k = 20 margin is only 7.4·10⁻⁴ over 1/2, and the bound fails at 10⁻⁵. State "P is chosen after k so that all finite-P slack is ≤ 10⁻⁷" (my perturbation shows the conclusion survives at 10⁻⁷).
- **A-m6.** Theorem 3 table: "narrower by > 2.4×" at k = 100 does not say what it is compared to; give the Phase 36 interval explicitly.
- **A-m7.** The note header lists "A1, A3, A5" as track labels; cross-reference them to the Phase 37 assignment manifest so the note is self-describing.
- **B-m1 … B-m5.** See §4.1–§4.3: (1) GF-136 used only for each fixed r; (2) cite the source of the constant C; (3) one sentence on the {A ≡ 1, d ≡ 0} ⊂ {A ≡ 1} reduction; (4) clarify the corrected versus provisional score in the second-moment sentence; (5) list inherited registry inputs explicitly.

---

## 7. Evidence-label hygiene

- Track A labels (Theorem 1 Paper proof + exact; Theorems 2–4 Paper proof + Finite certificate) are fair, with the A-M1 caveat for Theorem 4.
- Tracks B/D label asymptotic claims as Paper proof and the discrepancy bounds as Paper proof with exact finite replay; that is accurate. The `E(4)` 0.9 milestone, simple normality of E(2), E(4), E*(2), and prescribed isolated pile frequencies are correctly left Open. The "Conditional" paragraph is correctly flagged Conditional.
- Nothing in either note changes a benchmark status from finite computation, heuristics or cross-model review.

**Reminder.** This review is a cross-provider AI review and is not independent human peer review. The Moderate repairs above should be carried out and re-audited before any result is promoted in the registry.
