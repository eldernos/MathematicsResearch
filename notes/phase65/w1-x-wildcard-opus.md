# Phase 65 · W1 · Team X (protected independent wildcard, Opus): the exact discrepancy profile of Champernowne's constant

- Branch: `research/phase-65-classical-repetitions`; base commit `250deacac3e2a771e6ea40e00ef4a8fb92737f57`.
- Deliverables: this note and `scripts/phase65_w1_x_wildcard_opus.py`. No other file was read from the
  Phase 65 sibling tracks, and no other file was edited.
- Benchmark touched: BC-47 (Champernowne, base 10), objective (3) "quantify digit distributions"
  (exact discrepancy, sharp constants, limit sets). **No benchmark status changes.** BC-47 is already
  `proved_normal`, and nothing here alters a status.
- External input used: **none.** All proofs below are elementary and self-contained. The verifier
  certifies the finite computations exactly with rational arithmetic.
- Cross-model review, if any is performed later, is **not** independent human peer review.

## 0. Verdict

The discrepancy of Champernowne's constant has been known since Schiffer (1986) to be of exact order
1/log N. This note determines the **whole second-order law** for every base b ≥ 2:

* D_N(C_b) is given to within O(k²b^{−k}) by an explicit Takagi-type profile Φ_{b,y}. Here k is
  the number of digits of the integer M being written at position N+1, and y = M/b^{k−1} ∈ [1,b) is its
  normalized size (Theorem A).
* The set of limit points of (log_b N)·D_N(C_b) is exactly the interval [min F_b, max F_b] of an
  explicit continuous function F_b (Corollary B). In base 10 this interval is nondegenerate (its ends
  differ by a factor above 10.3), so the normalized discrepancy does **not** converge.
* At the ends of the digit-length blocks the constant is exact. The base-10 constant is
  **1097393690/9999999999**, not the fixed-point guess 80/729, and the binary constant is the maximum
  2/3 of the Takagi function (Theorem C).
* In base 10 the lim sup lies in [0.645723467, 0.6937] and the lim inf lies in [0.0625711, 0.062579054]
  (Theorem D).

All four are unconditional and use zero external input. They are measurable infinite statements about
the actual digits of a named constant (BC-47).

## 1. Statements and evidence labels

| ID | Assertion | Evidence label |
|---|---|---|
| A1 | Comparison lemma (Section 3.1) | Paper proof |
| A2 | Lemma 1: \|Δ_N(t) − b^{k−1}Φ_{b,y}(t)\| < k² + 3k for all b ≥ 2, N ≥ 1, t ∈ [0,1) | Paper proof (zero external input) |
| A3 | 1,280,357 exact pointwise checks of A2, all N up to 38,888 (b=10), 45,056 (b=2) and 14,215 (b=3) | Finite certificate |
| A4 | Theorem A: \|N·D_N(C_b) − b^{k−1}·osc Φ_{b,y}\| < 2k² + 6k | Paper proof |
| B1 | F_b is continuous on [1,b], F_b(1) = F_b(b), and F_b ≥ (3 − b/(b−1))/b³ > 0 | Paper proof |
| B2 | Corollary B: the limit set of (log_b N)·D_N(C_b) is [min F_b, max F_b] | Paper proof |
| C1 | Block reduction: Γ_b ≥ min B_b/(1 − b^{−b}), with equality on b-periodic minimizers | Paper proof |
| C2 | β₂ = 2/3; Γ₂ is minus the Takagi function | Paper proof (by hand) and Finite certificate |
| C3 | β_b = b(b−2)/(b−1)³ + b/((b−1)²(b^b−1)) for 2 ≤ b ≤ 16 | Paper proof (C1) plus Finite certificate (exact branch and bound) |
| C4 | β₁₀ = 1097393690/9999999999; 80/729 = −Γ₁₀(1/9) is not the minimum | Paper proof plus Finite certificate |
| C5 | Theorem C: D_{S_k}(C_b) = β_b/(k − 1/(b−1)) + O(k²b^{−k}) at the block ends N = S_k | Paper proof (from A4 and the block-end identities; C3 supplies the closed form for 2 ≤ b ≤ 16) |
| C6 | Formula C3 for all b ≥ 17 | Open (conjecture) |
| D1 | F₁₀(10/3) ∈ [0.645723467, 0.645723468], with max Φ_{10,10/3} = Φ(1/3) = 460/243 | Finite certificate |
| D2 | lim sup (log₁₀N)·D_N(C₁₀) ≥ 0.645723467 | Paper proof (B2) plus Finite certificate (D1) |
| D3 | lim sup (log₁₀N)·D_N(C₁₀) ≤ 0.6937 | Paper proof plus exact arithmetic check |
| D4 | lim inf (log₁₀N)·D_N(C₁₀) ≤ F₁₀(1.035217) ≤ 0.062579054 | Paper proof plus Finite certificate |
| D5 | lim inf (log₁₀N)·D_N(C₁₀) ≥ 0.0625711, so D_N(C₁₀) > 0.06257/log₁₀N for **all** large N | Paper proof plus Finite certificate (240 intervals tested, 225 accepted leaves) |
| D6 | max F₁₀ = F₁₀(10/3) | Open (numerical evidence only) |
| D7 | The exact value of min F₁₀ (≈ 0.06258 near y ≈ 1.03522) | Open |

The label "Finite certificate" always means an exact rational computation with a stated finite scope.
The finite digit statistics in A3 and in Section 7 are finite measurements only. They are falsification
tests, not asymptotic evidence. Every asymptotic claim rests on the paper proofs.

## 2. Setting and notation

Fix a base b ≥ 2.

* **Digits and points.** Let w = w₁w₂w₃… be the concatenation of the base-b expansions of 1, 2, 3, …,
  and let C_b = Σ_j w_j b^{−j}. The points are u_n = {bⁿC_b} = 0.w_{n+1}w_{n+2}… for n ≥ 0.
* **Discrepancy.** Write A_N(t) = #{0 ≤ n < N : u_n < t} and Δ_N(t) = A_N(t) − Nt. Then
  D_N = sup over 0 ≤ u < v ≤ 1 of |#{n < N : u_n ∈ [u,v)}/N − (v−u)|. Since Δ_N(0) = Δ_N(1) = 0,
  N·D_N = sup_t Δ_N(t) − inf_t Δ_N(t).
* **Integer counts.** ℓ(m) is the number of base-b digits of m, and S(m) = Σ_{1≤j<m} ℓ(j) counts the
  digits of 1, …, m−1. If ℓ(m) = k, then S(m) = km − (b^k−1)/(b−1).
* **The data of N.** Given N ≥ 1, let M = M(N) be the integer whose expansion contains position N+1, so
  S(M) ≤ N < S(M) + ℓ(M). Put k = ℓ(M), r = N − S(M) ∈ {0, …, k−1} and y = y_N = M/b^{k−1} ∈ [1,b).
  Then
  N = b^{k−1}(k·y − b/(b−1)) + 1/(b−1) + r.
* **Base-b shift.** T x = {bx}. The mantissa of n is μ(n) = n·b^{−ℓ(n)} ∈ [1/b, 1).
* **Profile functions** (s, t ∈ [0,1], 1 ≤ y ≤ b, (·)₊ = max(·,0)):
  * g(s) = (bs−1)₊/(b−1) − s, the distribution function of Unif[1/b,1) minus the identity. So g = −s on
    [0,1/b] and g = (s−1)/(b−1) on [1/b,1].
  * G_y(s) = min((bs−1)₊, y−1) − (y−1)s.
  * h_y = g + G_y = R_y(s) − y·s. Here R_y(s) = (bs−1)₊/(b−1) + min((bs−1)₊, y−1) is the limit of
    b^{1−k}·#{1 ≤ n ≤ M : μ(n) < s}, the mantissa distribution of the integers up to M.
  * H_y(t) = Σ_{d≥0} b^{−d} h_y(T^d t).
  * ψ_f(t) = min(t,f) − f·t, a tent of height f(1−f) at t = f, with ψ₀ = ψ₁ = 0.
  * Ψ_y(t) = Σ_{j≥0} b^{−j} ψ_{{y b^j}}(t), the "partial sweep" term. If y = M/b^{k−1} then
    {yb^j} = 0 for j ≥ k−1 and the sum is finite.
  * Φ_y = Φ_{b,y} = H_y + Ψ_y. It is continuous with Φ_y(0) = Φ_y(1⁻) = 0.
  * osc Φ_y = max Φ_y − min Φ_y, and F_b(y) = osc Φ_{b,y} / y.
  * Γ_b = Φ_{b,1} = Σ_d b^{−d} g(T^d t). Since g ≤ 0, Γ_b ≤ 0 = Γ_b(0). Put β_b = −min Γ_b = osc Γ_b = F_b(1).

## 3. Theorem A (exact second-order law)

**Theorem A.** For every b ≥ 2, every N ≥ 1 and every t ∈ [0,1),

  |Δ_N(t) − b^{k−1}·Φ_{b,y}(t)| < k² + 3k   (Lemma 1),

and consequently

  |N·D_N(C_b) − b^{k−1}·osc Φ_{b,y}| < 2k² + 6k,   N = b^{k−1}(ky − b/(b−1)) + 1/(b−1) + r.

Hence D_N(C_b) = osc Φ_{b,y}/(ky − b/(b−1)) + O(k²b^{−k}), and since k = log_b N + O(log log N),

  (log_b N)·D_N(C_b) = F_b(y_N) + O(log log N / log N).

The rest of this section proves Lemma 1. The deduction of Theorem A is immediate: the bound is uniform in
t, and Φ_y is continuous, so it attains its maximum and minimum.

### 3.1 Comparison lemma

For m ≥ 1 let θ_m = 0.(m+1)(m+2)(m+3)… in base b, i.e. the point u_n at the first digit of m+1.
Then θ_m = (m+1 + θ_{m+1})·b^{−ℓ(m+1)}, and θ_{m+1} ∈ (0,1): the leading digit of m+2 is nonzero, and
the digit 0 occurs infinitely often. Hence

  θ_m ∈ (μ(m+1), μ(m+1) + b^{−ℓ(m+1)}).                                                    (3.1)

Take the point at the i-th digit of m and put λ = ℓ(m) − i + 1 (the number of digits of m from the
i-th onward). It equals u = (s + θ_m)·b^{−λ} with s = m mod b^λ. Write b^λ t = a + τ with a = ⌊b^λ t⌋.
Because 0 < θ_m < 1 and 0 ≤ τ < 1,

  u < t  ⟺  s < a, or (s = a and θ_m < τ).                                                  (3.2)

### 3.2 Decomposition by depth

The first N points are the points at all digits of 1, …, M−1 together with the first r digits of M.
Group the former by λ. The group G_λ consists of one point for each m with b^{λ−1} ≤ m < M, and λ runs
over 1, …, k. Hence

  Δ_N(t) = Σ_{λ=1}^{k} δ_λ(t) + E_M(t),   δ_λ = Σ_{b^{λ−1} ≤ m < M} (1[u_λ(m) < t] − t),   |E_M| ≤ r ≤ k−1.

As a check, Σ_λ (M − b^{λ−1}) + r = kM − (b^k−1)/(b−1) + r = N.

### 3.3 The top depth λ = k

Here s = m and a = ⌊b^k t⌋. By (3.2),
A = #{b^{k−1} ≤ m < M : m < a} + 1[b^{k−1} ≤ a < M, θ_a < τ]. The first term is
min((a − b^{k−1})₊, M − b^{k−1}), which differs from b^{k−1}min((bt−1)₊, y−1) by at most τ < 1. Hence

  δ_k(t) = b^{k−1}G_y(t) + e_k,   |e_k| ≤ 1.

### 3.4 Depths λ < k: three pieces

Write M = Q·b^λ + R with 0 ≤ R < b^λ, and f = R·b^{−λ} = {y·b^{k−1−λ}}. Note Q ≥ 1. Splitting
[b^{λ−1}, M) into [b^{λ−1}, b^λ), [b^λ, Qb^λ) and [Qb^λ, M), counting the expected value
(M − b^{λ−1})t = (b−1)b^{λ−1}t + (Q−1)(a+τ) + Rt, and applying (3.2) gives

  δ_λ = [(a − b^{λ−1})₊ − (b−1)b^{λ−1}t] + [min(a,R) − Rt] + [K_λ − (Q−1)τ],

where K_λ = #{b^{λ−1} ≤ m < M : m ≡ a (mod b^λ), θ_m < τ}. Since a = b^λt − τ:

* The first bracket ("leading positions") is (b−1)b^{λ−1}g(t) + e₁ with e₁ ∈ (−1, 0].
* The second bracket ("partial sweep") is b^λψ_f(t) + e₂ with e₂ ∈ (−1, 0].

### 3.5 Mantissa sampling: the count K_λ

Put n = m + 1. Then n runs over the residue class a+1 (mod b^λ) in (b^{λ−1}, M]. Group by L = ℓ(n):

* **L = λ.** At most one n, giving a contribution e₃ ∈ {0, 1}.
* **λ+1 ≤ L ≤ k−1.** The class meets [b^{L−1}, b^L) in exactly (b−1)b^{L−1−λ} integers. Their
  mantissas form the grid 1/b + b^{λ−L}(α + j), j = 0, …, (b−1)b^{L−1−λ} − 1, for some α ∈ [0,1).
  * Counting grid points below τ gives b^{L−1−λ}(bτ−1)₊ up to an error in (−1, 1).
  * By (3.1), θ lies within b^{−L} above μ, and b^{−L} is less than the mesh b^{λ−L}. So replacing
    "μ < τ" by "θ < τ" loses at most one point.
  * The count is b^{L−1−λ}(bτ−1)₊ + ε_L with ε_L ∈ (−2, 1).
* **L = k.** The class meets [b^{k−1}, M], and the mantissas form the same grid truncated at y/b. The
  count is b^{k−1−λ}min((bτ−1)₊, y−1) + ε_k with ε_k ∈ (−2, 1].

Since Σ_{L=λ+1}^{k−1} b^{L−1−λ} = (b^{k−1−λ} − 1)/(b−1),

  K_λ = b^{k−1−λ}R_y(τ) − (bτ−1)₊/(b−1) + e₃ + Σ_L ε_L.

With Q − 1 = y·b^{k−1−λ} − f − 1 and p = k − λ, we keep track of signs:

  K_λ − (Q−1)τ = b^{k−1−λ}h_y(τ) + [(f+1)τ − (bτ−1)₊/(b−1) + e₃] + Σ_L ε_L.

Since 0 ≤ (bτ−1)₊/(b−1) ≤ τ, f ∈ [0,1), τ ∈ [0,1) and e₃ ∈ [0,1], the bracket lies in [0, 3). Adding
−2p < Σ_L ε_L ≤ p and the two negative rounding errors −2 < e₁ + e₂ ≤ 0 gives −2p − 2 < E_λ < p + 3,
and in particular |E_λ| < 3 + 2(k−λ). Altogether, with τ = T^λ t,

  δ_λ(t) = (b−1)b^{λ−1}g(t) + b^λψ_{{yb^{k−1−λ}}}(t) + b^{k−1−λ}h_y(T^λ t) + E_λ,   |E_λ| < 3 + 2(k−λ).

### 3.6 Summation and the error budget

Sum over λ:

* **Leading terms.** Σ_{λ<k}(b−1)b^{λ−1}g(t) + b^{k−1}G_y(t) = b^{k−1}h_y(t) − g(t).
* **Mantissa terms.** Σ_{λ<k} b^{k−1−λ}h_y(T^λ t) = b^{k−1}(H_y(t) − h_y(t)) − b^{k−1}Σ_{λ≥k}b^{−λ}h_y(T^λ t).
  Since 0 ≤ R_y ≤ y and 0 ≤ ys ≤ y, |h_y| ≤ y < b, so the tail is at most y/(b−1) < 2 in absolute value.
* **Partial-sweep terms.** Put j = k−1−λ. Then Σ_{λ<k} b^λψ_{{yb^{k−1−λ}}}(t) = b^{k−1}Σ_{j=0}^{k−2}b^{−j}ψ_{{yb^j}}(t)
  = b^{k−1}Ψ_y(t), because {yb^j} = {M·b^{j−k+1}} = 0 for j ≥ k−1.

Therefore Δ_N(t) = b^{k−1}Φ_y(t) + E(t), with

  |E| < Σ_{λ=1}^{k−1}(3 + 2(k−λ)) + 1 + (k−1) + 2 + 1/2 = k² + 3k − 1/2 < k² + 3k.

This proves Lemma 1. ∎

*Remark.* The exact checks in Section 7 show maximal observed errors of 0.81, 3.00, 4.85 and 6.79
for k = 1, …, 4 in base 10, and 12.99 at k = 12 in base 2. This suggests that the true error is O(k).
That suggestion is a finite measurement and is not claimed.

## 4. Corollary B (the limit set; a lower bound for all N)

**Corollary B.** For every b ≥ 2:

1. F_b is continuous on [1,b], F_b(1) = F_b(b) = β_b, and F_b(y) ≥ (3 − b/(b−1))/b³ ≥ b^{−3} > 0.
2. The set of limit points of (log_b N)·D_N(C_b), N → ∞, is exactly the interval [min F_b, max F_b].
3. For every ε > 0 and all sufficiently large N (effective),
   (min F_b − ε)/log_b N ≤ D_N(C_b) ≤ (max F_b + ε)/log_b N. Both constants are optimal.

*Proof.*

*(1) Continuity.*
* For fixed s, y ↦ h_y(s) is 1-Lipschitz, so |H_y − H_{y'}| ≤ (b/(b−1))|y − y'| uniformly in t.
* x ↦ ψ_{{x}}(t) is 1-Lipschitz and continuous across integers (because ψ₀ = ψ₁ = 0), and
  0 ≤ ψ ≤ 1/4. Hence |Ψ_y − Ψ_{y'}| ≤ Σ_j min(|y−y'|, b^{−j}/4), which is
  O(δ·log(1/δ)) for δ = |y−y'|.
* So y ↦ Φ_y is continuous in the sup norm, and F_b is continuous.

*(1) Endpoints and positivity.*
* h_b = b·g and {b·b^j} = 0, so Φ_b = bΦ_1 and F_b(b) = F_b(1).
* For positivity take t = b^{−3}. Then H_y(t) = −3y·b^{−3}, and Ψ_y(t) ≤ t·b/(b−1) because
  ψ_f(t) ≤ t(1−f). Since Φ_y(0) = 0, osc Φ_y ≥ −Φ_y(b^{−3}) ≥ b^{−3}(3y − b/(b−1)).

*(2) The limit set.* For each k the values y_N with ℓ(M(N)) = k exhaust the grid b^{1−k}ℤ ∩ [1,b).
* Every y ∈ [1,b] is therefore a limit of y_{N_k} with k → ∞. By Theorem A and continuity,
  (log_b N_k)·D_{N_k} → F_b(y).
* Conversely, along any sequence N_i → ∞, pass to a subsequence with y_{N_i} → y* ∈ [1,b].
  The limit of (log_b N_i)·D_{N_i} is then F_b(y*), using F_b(b) = F_b(1) when y* = b.
* The continuous image of [1,b] is the closed interval [min F_b, max F_b].

*(3)* This follows from (2) and Theorem A. ∎

In base 10 the ratio max F₁₀/min F₁₀ exceeds 10.3. So the classical statement D_N ≍ 1/log N hides a
tenfold oscillation driven by the position of N inside its digit-length block. Moreover the lower bound
of order 1/log N holds for **every** large N, not only infinitely many.

*Remark (star discrepancy).* The same lemma gives
(log_b N)·D*_N(C_b) = max_t|Φ_{b,y_N}(t)|/y_N + o(1), by the same proof. This is recorded without
numerical constants.

## 5. Theorem C (exact block-end constants)

Let S_k = S(b^k) = (k − 1/(b−1))·b^k + 1/(b−1) be the number of digits of 1, …, b^k − 1. At N = S_k we
have M = b^k, ℓ(M) = k+1, y = 1, r = 0 and Φ_{b,1} = Γ_b, because Ψ_1 = 0. Theorem A gives

  |S_k·D_{S_k}(C_b) − b^k·β_b| < 2(k+1)² + 6(k+1),   so   D_{S_k}(C_b) = β_b/(k − 1/(b−1)) + O(k²b^{−k}).

### 5.1 Block reduction (C1)

Let B_b(x) = Σ_{i=0}^{b−1} b^{−i}g(T^i x). Regrouping the absolutely convergent series gives
Γ_b(x) = Σ_{n≥0} b^{−bn}B_b(T^{bn}x) ≥ min B_b/(1 − b^{−b}). If x* has period b and minimizes B_b,
equality holds. So β_b = −B_b(x*)/(1 − b^{−b}). ∎

B_b is continuous and piecewise linear: its pieces are cut by the b-adic cylinders of depth b and by the
points where T^i x = 1/b. Hence min B_b is a finite exact computation (Section 5.3).

### 5.2 Base 2 by hand (C2)

For b = 2, g(s) = −dist(s, ℤ), so Γ₂ = −τ_T, where τ_T is the Takagi function.

**Pair inequality.** Put φ = dist(·, ℤ). On [0,1/4], φ(x) + φ(2x)/2 = 2x ≤ 1/2. On [1/4,1/2] it equals
x + (1 − 2x)/2 = 1/2. The inequality extends to all x by symmetry. Hence B₂ ≥ −1/2 and Γ₂ ≥ −(1/2)/(3/4) = −2/3.

**Equality.** Equality holds at 1/3 = 0.(01) repeating, so **β₂ = 2/3** (the classical maximum of the
Takagi function). Theorem C then reads

  D_{S_k}(C₂) = (2/3)/(k−1) + O(k²2^{−k}),   S_k = (k−1)2^k + 1,

and the full profile at these N is Δ_{S_k}(t) = −2^k·τ_T(t) + O(k²): **the discrepancy function of the binary
Champernowne word at block ends is −2^k times the Takagi function.**

### 5.3 Bases 3 to 16 (C3), and base 10 (C4)

The verifier minimizes B_b exactly by branch and bound over b-adic cylinders.
* On a cylinder of depth D < b the partial sum Σ_{i<D} is piecewise linear in x. It is minimized
  exactly at the endpoints and at the breakpoints T^i x = 1/b, and the remaining terms are bounded below
  by Σ_{i≥D} b^{−i}·(−1/b).
* At depth b the value is exact.
* All arithmetic is in Q. The search terminates only when every open cylinder has lower bound at least
  the incumbent, so the reported minimum is exact.

For every 2 ≤ b ≤ 16 the minimum equals B_b(t_b*), where t_b* = 0.(1^{b−2} 0 1) repeating (period b),
and

  **β_b = b(b−2)/(b−1)³ + b/((b−1)²(b^b − 1)).**

Values: β₂ = 2/3, β₃ = 21/52, β₄ = 76/255, β₅ = 1465/6248, β₆ = 8958/46655, β₇ = 88963/549028,
β₈ = 2347832/16777215, β₉ = 95341761/774840976, β₁₁ = 56491710781/570623341220,
β₁₂ = 803855787972/8916100448255, β₁₆ = 408105745433179216/6148914691236517205, and

  **β₁₀ = 1097393690/9999999999 = 0.1097393690 1097393690… = 80/729 + 10/(81·(10^{10} − 1)).**

So, for the actual digits of Champernowne's constant,

  lim_{k→∞} (k − 1/9)·D_{S_k}(C₁₀) = 1097393690/9999999999,   S_k = (9k − 1)10^k/9 + 1/9.

**The fixed-point guess is false (C4).** The orbit of 1/9 = 0.111… gives the "natural" value
Γ₁₀(1/9) = −80/729. However Γ₁₀(0.111111111) = −80/729 − 1/(729·10⁹) is already smaller. One
minimizing point is the 10-periodic orbit 0.(1111111101), whose single digit 0 per period buys a better
"near 1/10" position at small cost. (The minimizer is nonunique: 0.(1111111102), and any orbit whose
successive 10-digit blocks alternate between `1111111101` and `1111111102`, also attains the minimum.)

*Self-correction log.* An earlier exploratory exact search (periods ≤ 6) suggested min Γ_b = −b(b−2)/(b−1)³
at the constant-digit orbit 1/(b−1) for all b ≥ 8. Exact evaluation refuted this for every
8 ≤ b ≤ 16, because a period-b minimizer attains the certified value for each tested base.

**Conjecture C6 (Open).** The formula for β_b holds for every b ≥ 2. In the cases inspected (b ≤ 12) the
branch and bound closes after `2b` heap pops (including one leaf and the final stopping pop; `2b−2`
child-generating expansions, traversing prefixes `1^d` and `1^{d−1}0`), which suggests a uniform proof.

## 6. Theorem D (base-10 limit constants)

**Theorem D.**
* lim sup_{N→∞} (log₁₀N)·D_N(C₁₀) = max F₁₀ ∈ [0.645723467, 0.6937].
* lim inf_{N→∞} (log₁₀N)·D_N(C₁₀) = min F₁₀ ∈ [0.0625711, 0.062579054].

In particular, for all sufficiently large N,

  0.06257/log₁₀N < D_N(C₁₀) < 0.6937/log₁₀N.

No constant larger than 0.062579054 works on the left, and no constant smaller than 0.645723467 works
on the right.

*Proof.* By Corollary B it suffices to bound F₁₀ = F_{10}.

1. **Lower bound for max F₁₀ (D1, D2).** For y = 10/3 every {y·10^j} equals 1/3, so
   Ψ_{10/3} = (10/9)ψ_{1/3}.
   * Exact branch and bound gives max Φ_{10/3} = Φ_{10/3}(1/3) = 460/243. The upper bound returned
     equals this value.
   * The minimum lies in [−0.259407444471, −0.259407444470], with witness t = 10010001001/10^{11}.
   * Hence F₁₀(10/3) ∈ [0.645723467, 0.645723468].
   * A hand-checkable lower bound is (Φ(1/3) − Φ(1/10 + 1/9999))/(10/3) ≥ 0.645723467, where
     Φ(1/10 + 1/9999) = −0.259407444451….
2. **Upper bound 0.6937 (D3).**
   * We have Φ_y ≤ (10/9)·max h_y + (10/9)/4 and Φ_y ≥ (10/9)·min h_y, using 0 ≤ Ψ_y ≤ Σ_j 10^{−j}/4.
   * Here min h_y = −y/10 and max h_y = max(0, (10/9)(y−1) − y²/10).
   * If the second argument is ≤ 0, then F ≤ (10/9)(1/10 + 1/(4y)) ≤ 7/18.
   * Otherwise F ≤ (10/9)(109/90 − y/10 − 31/(36y)) ≤ (10/9)(109/90 − 2·0.2934) < 0.69368, using
     AM–GM and 0.2934² ≤ 31/360.
3. **Upper bound for min F₁₀ (D4).** At y = 1.035217, exact branch and bound gives max Φ = 0 exactly
   and min Φ ∈ [−0.064782900004, −0.064782900002]. So F₁₀(1.035217) ≤ 0.062579054. (At y = 207/200:
   max Φ = 0, F ∈ [0.062801932, 0.062801933].)
4. **Uniform lower bound 0.0625711 (D5).** Cover [1,10] by intervals I = [y₀, y₀ + 10^{−m}] with
   y₀ ∈ 10^{−m}ℤ.
   * For fixed s, y ↦ h_y(s) is concave and piecewise linear. So on I, h_y(s) lies between the minimum
     of its endpoint values and the maximum of its endpoint values and its kink value h_{10s}(s) (when
     10s ∈ I).
   * For j < m, {y·10^j} moves linearly through [a_j, a_j + 10^{j−m}] ⊂ [0,1]. Since f ↦ ψ_f(t) is
     concave, ψ is bounded by its endpoint values and its peak at f = t.
   * For j ≥ m, 0 ≤ ψ ≤ t(1−t).
   * This yields exact rational bounds L(t; I) ≤ Φ_y(t) ≤ U(t; I) for all y ∈ I, at 16 fixed rational
     candidates t: 1/10, 1/10 + 1/9999, 1/9, 1/3, 3/5, 2/3, 1/100, 11/100, 1/90, and j/10 for j = 2, …, 9
     except 6.
   * Then osc Φ_y ≥ max(max_t L, 0) − min(min_t U, 0), because Φ_y(0) = 0.
   * Adaptive decimal refinement up to m = 9, with acceptance threshold 0.06255, closes [1,10] after
     testing 240 intervals (15 split, 225 accepted leaves). Every accepted leaf is certified at 0.0625711
     or more (floor-rounded). The weakest is [1.03522, 1.03523]. Hence min F₁₀ ≥ 0.0625711. ∎

*Conjectures (Open).*
* max F₁₀ = F₁₀(10/3) = 0.6457234…. The maximum is achieved where the mantissa peak at y/10 = 1/3
  aligns with every partial-sweep tent.
* min F₁₀ ≈ 0.06258, near y ≈ 1.03522. There the maximum of Φ_y switches from t = 0 to t = 3/5. Floating
  scans and exact branch and bound at about 40 values of y agree to 10⁻⁹, but this is numerical
  evidence only.

## 7. Falsification tests and countermodels (all exact; all passed)

1. **Naive constant refuted.** Γ₁₀(1/9) = −80/729 is not the minimum (Section 5.3, exact).
2. **Lemma 1, pointwise.** The check covers every N < 38,889 in base 10 (k ≤ 4, 15 test points), every
   N < 45,057 in base 2 (k ≤ 12, 12 points) and every N < 14,216 in base 3 (k ≤ 7, 11 points).
   * Altogether these are 1,280,357 exact comparisons of the true count A_N(t) with b^{k−1}Φ_y(t).
   * The true counts come from exact digit windows; t is terminating, so no ties occur.
   * The scaled integer model was cross-checked against an independent Fraction evaluation of Φ_y.
   * The maximal error ratio was about 0.30 of the proven bound (k = 2, base 10). All were within the bound.
3. **Block-end discrepancy, exact enclosures.** Every point {bⁿC_b} with n < S_k was sorted by exact
   windows, with distinctness checked. N·D_N was enclosed to within 2N·b^{−W}.
   * Base 2 (k ≤ 14), base 3 (k ≤ 8) and base 10 (k ≤ 4) all satisfy |N·D_N − b^kβ_b| < 2(k+1)² + 6(k+1).
   * Over the printed ranges the normalized values (k − 1/(b−1))·D_N decrease toward β_b: base 2
     0.6756 → 0.6686 for k = 11..14 (β₂ = 0.6667); base 3 0.4284 → 0.4055 for k = 5..8 (β₃ = 0.40385);
     base 10 0.1271 → 0.11015 for k = 2..4 (β₁₀ = 0.10974).
4. **Mid-block discrepancy.** Two base-10 cases:
   * M = 10350 (y = 207/200, N = 40,639): N·D_N ∈ [653.598, 653.599] against model 10⁴·osc Φ_y ∈ [650.000, 650.001].
   * M = 33333 (N = 155,554): [21523.219, 21523.220] against [21522.640, 21522.641].
   * The allowed error is 80 in both cases.
5. **Ablation.** Dropping the partial-sweep term Ψ makes the model miss N·D_N by more than 381 (M = 10350)
   and 1727 (M = 33333), far outside the error bound. Both the mantissa term H and the sweep term Ψ
   are necessary.
6. **Boundary cases.**
   * Φ_b = bΦ₁, so F(b) = F(1) and there is no jump across block boundaries.
   * Φ_y(0) = 0.
   * Φ_y(1/100) ≤ −(2y − 10/9)/100 < 0 (strict positivity of F).
   * k = 1 (N < b) is included in the pointwise scan.
   * The block ends (r = 0, y = 1) and the top of a block (y → b⁻) are covered.
7. **Quantifiers.** The lower bound D5 holds for all large N, not merely infinitely many. For any
   minimizing or maximizing parameter of F₁₀, the grid construction in Corollary B gives a subsequence
   converging to the corresponding extremal value; the numerical intervals in Theorem D enclose those
   values.

## 8. Scope (what is not claimed)

* Only the Champernowne constants C_b are treated. Nothing is claimed about any other benchmark constant.
* No benchmark status changes. Finite statistics are never used as asymptotic evidence. The asymptotic
  statements are paper proofs, and the finite certificates enter only as exact evaluations of explicit
  finite-dimensional extremal problems.
* The exact values of max F₁₀, of min F₁₀ and of β_b for b ≥ 17 remain open.
* The repository registry was not edited (the brief allows only these two files). Registration under an
  `OP`, `DS` or `CC` family is left to the integrator.

## 9. Literature and priority (provisional)

* **Schiffer (1986, Acta Arith. 47)** proved D_N(C_b) ≍ 1/log N (full text not directly accessed).
* **Becher and Graus (2024 preprint, arXiv:2407.13114v1)** give an elementary proof with explicit
  constants: Theorem 1 gives an upper bound for cofinitely many N, and Theorem 2 states a lower bound with
  constant `1/(3·10³)` for infinitely many N (with the proof noting the cofinite quantifier).
* **Becher and Graus (later journal version, Amer. Math. Monthly 2025, author-hosted `champ.pdf`)**
  state both the upper and lower bounds for all sufficiently large N (Theorems 9–10), with lower constant
  `1/(2·10³)` (Remark 12 extends the order estimates to every base). Theorem D is a quantitative and
  structural refinement of these two-sided bounds.
* Nakai and Shiokawa extended the order-of-magnitude result to polynomial and other Champernowne-type
  sequences.
* None of the sources found states an exact asymptotic constant, the profile Φ_{b,y}, the limit-set
  interval, or the block-end constants β_b. The Takagi identification in base 2 was not found either.
* **Priority is provisional** pending a human literature check.

## 10. Lean 4 blueprint (not compiled; not kernel-verified)

The following components are Lean-ready, in increasing cost:
* (L1) the base-2 pair inequality and Γ₂ ≥ −2/3;
* (L2) the block reduction;
* (L3) the comparison lemma (3.2);
* (L4) replay of the branch-and-bound certificate for b = 10. The certificate has about 20 expanded
  nodes, each with 10 children carrying explicit rational bounds, and is suitable for `norm_num`.

Lemma 1 itself is a long but elementary counting argument (Lean-supported paper proof target).

```lean
import Mathlib

open scoped BigOperators

/-- The base map `T x = {b x}`. -/
noncomputable def bmap (b : ℕ) (x : ℝ) : ℝ := Int.fract ((b : ℝ) * x)

/-- `g(s) = (b s - 1)_+ / (b - 1) - s`. -/
noncomputable def g0 (b : ℕ) (s : ℝ) : ℝ := max ((b : ℝ) * s - 1) 0 / ((b : ℝ) - 1) - s

noncomputable def Gamma (b : ℕ) (x : ℝ) : ℝ :=
  ∑' d : ℕ, ((b : ℝ)⁻¹) ^ d * g0 b ((bmap b)^[d] x)

noncomputable def blockSum (b : ℕ) (x : ℝ) : ℝ :=
  ∑ i ∈ Finset.range b, ((b : ℝ)⁻¹) ^ i * g0 b ((bmap b)^[i] x)

/-- (L2) Block reduction. -/
theorem gamma_ge_of_blockSum_ge (b : ℕ) (hb : 2 ≤ b) (m : ℝ)
    (hm : ∀ x, m ≤ blockSum b x) (x : ℝ) :
    m / (1 - ((b : ℝ)⁻¹) ^ b) ≤ Gamma b x := by
  sorry

/-- (L1) Base-2 pair inequality, with `dist(x, ℤ) = - g0 2 (fract x)`. -/
theorem pair_bound (x : ℝ) :
    -(g0 2 (Int.fract x)) - (g0 2 (Int.fract (2 * x))) / 2 ≤ 1 / 2 := by
  sorry

theorem beta_two : (⨅ x ∈ Set.Ico (0 : ℝ) 1, Gamma 2 x) = -(2 / 3 : ℝ) := by
  sorry

/-- (C4) target: the base-10 block-end constant, via (L2) and the replayed certificate (L4). -/
theorem beta_ten : (⨅ x ∈ Set.Ico (0 : ℝ) 1, Gamma 10 x) = -(1097393690 / 9999999999 : ℝ) := by
  sorry
```

## 11. Reproduction

* Script: `scripts/phase65_w1_x_wildcard_opus.py`. It uses only stdlib int/Fraction arithmetic and an
  embedded AST self-check that rejects float/complex literals and constructors, `ast.Div` and `assert`.
  Output is binary LF.
* Commands: `python -I -B scripts/phase65_w1_x_wildcard_opus.py` and
  `python -I -B -O scripts/phase65_w1_x_wildcard_opus.py`.
* Result (post-audit tightened PASS predicates for `R1-X` M3/N1, script `26,506` bytes, SHA-256 `4b19bb555c28cbbec25f505ac6e01cbc83c36cf9b0550ad03997e5b8aeaa11a1`):
  * Exit code 0 and empty stderr in both modes (`-I -B` and `-I -B -O`).
  * 21 checks, 0 failed.
  * Stdout is byte-identical across the two modes: **4,638 bytes**, SHA-256
    **`d83a22974be953105eaac848544477032141c988cf3e6602c629539167b2e09f`** (replacing the pre-repair `4,627`-byte hash `5f4597ffa3a1b3efee24bfc97eadf125896fad44d3354ecdbdee4c1eeb3fc0ec` audited in `r1-x-wildcard-review-sol.md`).
* Platforms: Windows with Python 3.13.13 (about 11 s per run; the pre-repair run also matched byte-for-byte on Linux Python 3.14.4, and the tightened script will be replayed on Linux in the Wave IV release gate). All 5 Minor and 3 Nit findings from `r1-x-wildcard-review-sol.md` have been incorporated.
