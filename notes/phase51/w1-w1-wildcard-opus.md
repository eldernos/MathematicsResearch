# Phase 51 · Wave I · Lane W1-W1 — Protected Wildcard #1 (Opus)

## Pisot-base gap absorption: the golden-ratio digits of the Fibonacci–Lucas theta constants

- **Lane:** W1-W1 (Campaign VII, Protected Wildcard #1), branch `research/phase-51-global-arithmetic-constraints`.
- **Owned files:** this note and `scripts/phase51_w1_wildcard_opus.py`.
- **Verifier:** `python -B scripts/phase51_w1_wildcard_opus.py`. It uses exact `int`/`Fraction` arithmetic only, with no floats and no `assert`. Output is byte-identical under `python -B` and `python -B -O`. The run makes 228,100 exact checks and ends with `RECEIPT sha256(stdout-before-receipt)=6c12d6150e44226185e294aa76fe43d817d38fa577de474b24e51f079d2847d9 lines=112`. The sha256 of the full stdout, receipt line included, is `aae46ac18f8bbd333b8e21a64018cafbce9f323f32b7adc1475e4ba7ab462bee`.
- **Review status:** no cross-provider review yet. Any later cross-model review is not independent human peer review.

### Evidence summary

| Item | Statement | Label |
|---|---|---|
| Theorem A | Gap-absorption transfer in base α_P (root of x² − Px − 1): sparse nonnegative integer series have sparse greedy α-expansions, with the explicit bound Z(M) ≤ s(M)[K_P + 3 log_α(1 + κ₁M/s(M))] + O(log M). Each long gap holds a nonzero digit. | **Paper proof** (self-contained, elementary) + **Finite certificate** (S2, S5) |
| Theorem B(i) | For each P ≥ 1, W_P = Σ 1/(αⁿ + α⁻ⁿ), V*_P = Σ 1/V₂ₙ and U_P = Σ 1/U₂ₙ₋₁ have Z(M) ≪ M (log log M)/√(log M) in base α_P. The digit 0 has frequency 1, the α-orbit is δ₀-generic, the constants are not α_P-normal, and 1 − D_M ≪ (log log M)²/√(log M). | **Paper proof** + **External input** (Landau 1908; Rényi–Parry bounded density, used for the rate of 1 − D_M only) |
| Theorem B(ii) | Z(M) ≫ M^{3/4} for all three families. | **Paper proof** (elementary) |
| Theorem B(iii) | Z(M) ≫ M/√(log M) for W_P and V*_P, so M/√(log M) ≪ Z(M) ≪ M (log log M)/√(log M). | **Paper proof** + **External input** (Hooley 1971, 3/2-moment of gaps between sums of two squares; primary-text check pending) |
| B(iii) for U_P | The same lower bound for Landau's Σ 1/F₂ₙ₋₁. | **Conditional** on a Hooley-type 3/2-moment for gaps of S ∩ (1 + 4ℤ); otherwise **Open** |
| Theorem C | Sharpness. (1) The nonnegativity hypothesis cannot be dropped: an explicit ±1-coefficient series with support O(√M) has digit-1 frequency 1/2. (2) The factor log(M/s) cannot be removed. | **Paper proof** + **Finite certificate** (S7) |
| Proposition D | Method barrier. In the positive-conjugate Pisot base φ², the absorbing set contains the nonzero T-fixed point 1/φ = (0.111…)_{φ²}, so Theorem A does not transfer verbatim. | **Paper proof** + **Finite certificate** |
| Proposition E | The ψ = U₁ + (√5) Σ τ(m_odd) φ⁻²ᵐ decomposition. | **Paper proof**. It reproduces Phase 22, `notes/phase22/classical-targets-and-recon.md` Prop. 4.2, and is **not new** |
| Tables in §6 | Z(M), s(M) for M ≤ 6000. | **Finite certificate** (finite measurements only, no asymptotic evidence) |

**Benchmark impact: none.** None of W_P, V*_P or U_P is on the 50-constant roster. `BC-42` (ψ) has `radices_scope = "all integer bases b ≥ 2"`, and nothing here concerns integer radices or ψ's own digits. No status in `docs/benchmarks/classical-constants.toml` changes. Nothing is Kernel-verified, and no Lean was written in this lane.

---

## 0. Why this direction, and the duplication audit

`BC-42` (reciprocal Fibonacci constant ψ) has "no distributional result in any base". Its recorded barrier (GF-28; registry line `GF.toml:494`) is *irrational-base φ² misalignment*: the series is a Lambert series in powers of φ⁻¹, and integer radices never align with them. Phase 22 (Prop. 4.2) wrote ψ/√5 = Σ c(N) φ⁻ᴺ, with c(N) = r₂(N)/4 on odd N and τ_odd(N) on even N. It then remarked, without proof, that the odd ("theta") part "has support density 0, the analogue of L_{χ₄}(b) ∈ K_b".

This lane takes the misalignment barrier at face value and moves to the **aligned radix**, the Pisot unit itself. Audit:

- `docs/results.md`, `docs/registry/*.toml`, `docs/benchmarks/*.toml`: no result proves a digit statement in a non-integer (β-, Pisot or golden-ratio) base. The only "Pisot" hits are remarks on `BC-06` and literature lists (Madritsch–Scheerer–Tichy, Kaneko, Hochman–Shmerkin).
- The integer-base analogue is fully treated: `BC-40` L_{χ₄}(2) and `BC-34` Θ₃(1/2)² have 1 − D_N ∼ (K/(2 log 2))(log log N)/√(log N) (GF-05, CC-46). Theorem B is the first Pisot-base counterpart. The integer-base proofs do not transfer, because in a non-integer base the early coefficients do not drop out as an integer part (see §1.3).
- The other Phase 51 tracks (quadratic autoconvolution, ln 2, Ostrowski automata, Stoneham, e/π, Wildcard #2) are disjoint from this lane.

## 1. Setting

### 1.1 The bases α_P

Fix an integer P ≥ 1 and let α = α_P = (P + √D)/2 with D = P² + 4. This is the root > 1 of x² − Px − 1, so α₁ = φ and α₂ = 1 + √2. Facts used (S1 of the verifier checks them for P ≤ 300):

- α is a unit with conjugate α′ = −1/α. So 1/α = α − P ∈ ℤ[α] and √D = α + 1/α ∈ ℤ[α].
- P < α < P + 1.
- The norm N(a + bα) = (a + bα)(a + bα′) = a² + Pab − b² is a rational integer. Hence **|w| · |w′| ≥ 1 for every nonzero w ∈ ℤ[α]** (the *norm gap*).
- Put R\* := Pα/(α − 1). Then R\* = α + 1 for every P, since Pα = α² − 1.

### 1.2 Greedy α-expansions

Let T(y) = αy − ⌊αy⌋ on [0, 1). For y ∈ [0, 1) the greedy digits are d_k = ⌊α T^{k−1}(y)⌋ ∈ {0, …, P}, with y = Σ d_k α⁻ᵏ. The digit strings that occur are exactly those in which every digit P is followed by a 0 (Parry; d_α(1) = P1). For x ≥ 0 we expand α⁻ᴷx for the least K ≥ 0 with α⁻ᴷx < 1. Shifting by K does not change any density. Write

```math
Z(M) = \#\{1 \le k \le M : d_k \neq 0\}.
```

T has a unique absolutely continuous invariant probability μ_α (Rényi 1957, Parry 1960), and its density is bounded above and below. Call y *α-normal* if its orbit is μ_α-generic. Since μ_α([1/α, 1)) > 0, an α-normal y has nonzero digits with positive frequency. The *α-discrepancy* is D_M(y) = sup_{0≤t≤1} |M⁻¹ #{0 ≤ k < M : T^k y < t} − μ_α[0, t)|. The value D_M → 1 is the Pisot analogue of the repository's class K_b.

### 1.3 The state decomposition

Let y = Σ_{N≥1} c_N α⁻ᴺ < 1 with integers c_N ≥ 0, and assume C(N) := Σ_{n≤N} c_n ≤ κN. For u ≥ 0 put

```math
V_u = \sum_{N \le u} c_N \alpha^{u-N},\qquad G_u = \sum_{k \le u} d_k \alpha^{u-k},\qquad
\varepsilon_u = \sum_{N > u} c_N \alpha^{u-N} \ \ge 0,\qquad z_u = V_u - G_u \in \mathbb Z[\alpha].
```

Then α^u y = G_u + T^u y, so

```math
T^u y = z_u + \varepsilon_u ,\qquad z_{u} = \alpha z_{u-1} + c_u - d_u,\qquad \varepsilon_u = \alpha\varepsilon_{u-1} - c_u,\qquad z_0 = 0 .
```

In an integer base, z_u would be an integer in [−ε_u, 1), hence 0. That is the whole content of the integer-base sparse transfer. In base α, z_u is an algebraic integer that can sit anywhere in [0, 1). The problem is to show that it **dies** inside every long gap of the support. Two ingredients do this: the conjugate z′_u contracts by the factor 1/α, and the norm gap rules out small nonzero values.

## 2. Theorem A: gap absorption

Set S⁻(u) = Σ_{N≤u} c_N α^{N−u}, S⁺(u) = Σ_{N≥u} c_N α^{u−N} and S(u) = S⁻(u) + S⁺(u). Let s(M) be the number of N ≤ M with c_N ≠ 0.

**Lemma 1 (conjugate memory).** For every u, |z′_u| ≤ R\* + S⁻(u) = α + 1 + S⁻(u).

*Proof.* Since z′_u = −z′_{u−1}/α + c_u − d_u and |c_u − d_u| ≤ max(c_u, P) ≤ c_u + P, induction from z′₀ = 0 gives |z′_u| ≤ Σ_{k≤u} α^{k−u}(c_k + P) ≤ S⁻(u) + Pα/(α − 1). ∎

**Lemma 2 (validity).** Suppose |z′_u| ≤ A and ε_u(Pα + A) < 1. Then z_u ∈ [0, 1), d_{u+1} = ⌊α z_u⌋, and if c_{u+1} = 0 then z_{u+1} = T(z_u).

*Proof.* Here z_u = T^u y − ε_u ∈ [−ε_u, 1). A nonzero z_u ∈ [−ε_u, 0) would satisfy |z_u| ≥ 1/|z′_u| ≥ 1/A > ε_u. So z_u ≥ 0. The two digits ⌊α(z_u + ε_u)⌋ and ⌊α z_u⌋ differ only if some integer k with 1 ≤ k ≤ P has w := k/α − z_u ∈ (0, ε_u]. But w ∈ ℤ[α] with |w′| = |−kα − z′_u| ≤ Pα + A, so the norm gap gives w ≥ 1/(Pα + A) > ε_u. Finally z_{u+1} = αz_u + c_{u+1} − d_{u+1}. ∎

**Lemma 3 (three-point absorbing set).** Let F_P = {z ∈ ℤ[α] : 0 ≤ z < 1, |z′| ≤ α + 2}. Then F_P = {0, 1/α, 1 − 1/α}, with T(1/α) = 0 (digit 1) and T(1 − 1/α) = 1/α (digit P − 1). So T²(F_P) = {0}.

*Proof.* For z = a + bα we have z − z′ = b√D, so |b| < (α + 3)/√D. For P ≥ 2 this is < 2, because α + 3 < 2α + 2/α ⟺ (α − 1)(α − 2) > 0 and α₂ > 2. So |b| ≤ 1:

- b = 0 forces z = 0.
- b = 1 forces a = −P, giving z = 1/α with |z′| = P + 1/α = α.
- b = −1 forces a = P + 1, giving z = 1 − 1/α with |z′| = α + 1.

For P = 1, |b| ≤ 2. The candidates 2φ − 3 and 4 − 2φ have |z′| = 4.236… and 5.236… > φ + 2, so they are excluded. The T-values are direct computations. S2 of the verifier enumerates F_P for every P ≤ 300. ∎

**Theorem A.** Let α = α_P and y = Σ_{N≥1} c_N α⁻ᴺ < 1 with c_N ∈ ℤ_{≥0} and C(N) ≤ κN. Let N₀ < N₁ be consecutive support points (or N₀ = 0). Put A = α + 1 + S⁻(N₀) (with A = α + 1 if N₀ = 0), j₀ = ⌈log_α S⁻(N₀)⌉ (with j₀ = 0 if N₀ = 0), and Λ = log_α(S⁺(N₁)(Pα + A)).

1. **(gap bound)** The number of nonzero digits at positions in (N₀, N₁] is at most j₀ + 3 + Λ ≤ K_P + 2 log_α(1 + S⁻(N₀)) + log_α S⁺(N₁), where K_P = 4 + log_α(Pα + α + 1).
2. **(long gaps)** If N₁ − N₀ > j₀ + 2 + Λ, then z_{N₀+j₀+2} = 0. The digits are 0 from position N₀ + j₀ + 3 up to position N₁ − log_α S⁺(N₁) − 1, and at least one digit in (N₀ + j₀ + 2, N₁] is nonzero.
3. **(global bound)** For M ≥ M₀(α, κ),

```math
Z(M) \;\le\; s(M)\Bigl(K_P + 3\log_\alpha\Bigl(1 + \frac{\kappa_1 M}{s(M)}\Bigr)\Bigr) + O(\log M),
\qquad \kappa_1 = \frac{\alpha\,\kappa}{\alpha-1}\Bigl(2 + \frac1\alpha + \frac1{\alpha-1}\Bigr).
```

The right side is increasing in s(M), so an upper bound for s(M) may be substituted. In particular s(M) = o(M) implies Z(M) = o(M). Then for every m, #{k < M : T^k y ≥ α⁻ᵐ} ≤ m Z(M + m), so the orbit is δ₀-generic, D_M(y) → 1, and y is not α-normal.

4. **(lower bound)** Z(M) is at least the number of gaps in (0, M] that satisfy the hypothesis of (2).

*Proof.* Inside the gap, c_u = 0 for N₀ < u < N₁, and ε_u = α^{u−N₁} S⁺(N₁) is increasing.

**Step 1: the conjugate bound holds on the whole gap.** Lemma 1 gives |z′_{N₀}| ≤ A. In the gap |z′_u| ≤ |z′_{u−1}|/α + P ≤ A, because A ≥ R\*. More precisely,

```math
|z'_{N_0+j}| \le R^* + \alpha^{-j} S^-(N_0) .
```

**Step 2: z dies in the long-gap case.** Lemma 2 applies at u exactly when u < N₁ − Λ. If N₁ − N₀ > j₀ + 2 + Λ, Lemma 2 holds at u = N₀, …, N₀ + j₀ + 1, and z follows T exactly. At j = j₀ the bound from Step 1 is |z′| ≤ R\* + 1 = α + 2, so z_{N₀+j₀} ∈ F_P. Lemma 3 then gives z_{N₀+j₀+2} = 0. From then on T^u y = ε_u, so d_{u+1} = 0 and z_{u+1} = 0 as long as ε_u < 1/α, that is, for u < N₁ − 1 − log_α S⁺(N₁).

**Step 3: count the nonzero digits.** In the long-gap case the nonzero digits lie in (N₀, N₀ + j₀ + 2] ∪ [N₁ − log_α S⁺(N₁), N₁]. That is at most j₀ + 3 + log_α S⁺ ≤ j₀ + 3 + Λ positions. In the short case the gap itself has length ≤ j₀ + 2 + Λ. The bound in terms of K_P uses j₀ ≤ log_α S⁻ + 1 and a + S ≤ a(1 + S) for a ≥ 1. This proves (1).

**Step 4: a nonzero digit in each long gap.** With u\* = N₀ + j₀ + 2 < N₁ we have T^{u\*}y = ε_{u\*} ≥ α^{u\*−N₁}. If all digits u\* + 1, …, N₁ were 0, then T^{N₁}y = α^{N₁−u\*} T^{u\*}y ≥ 1, which is impossible. This proves (2), and (4) follows because the intervals (N₀, N₁] are disjoint.

**Step 5: sum over gaps.** For (3), sum (1) over the gaps meeting (0, M]. Each support point N appears once as N₁ and once as N₀, which costs at most K_P + 3 log_α(1 + S(N)). The last partial gap costs O(log M), because S⁺(N) ≤ κ₂N under C(N) ≤ κN, so a next support point beyond 2M contributes only its first j₀ + 2 positions. By Jensen,

```math
\sum_{N} \log(1 + S(N)) \le s\log\Bigl(1 + \frac1s\sum_N S(N)\Bigr) .
```

Next, Σ_{N≤M} S⁻(N) ≤ (α/(α − 1)) C(M) and Σ_{N≤M} S⁺(N) ≤ (α/(α − 1))(C(M) + Σ_{j≥1} c_{M+j}α⁻ʲ). Abel summation bounds the last sum by κ(M/α + 1/(α − 1)). Together, Σ_N S(N) ≤ κ₁M. Finally, if T^k y ≥ α⁻ᵐ, then one of the digits d_{k+1}, …, d_{k+m} is nonzero. The density of μ_α is bounded, so μ_α[0, α⁻ᵐ) → 0, and therefore D_M → 1. ∎

**What is new in the mechanism.** In an integer base, a long support gap kills the carry immediately. In base α the carry state z_u ∈ ℤ[α] survives, and its lifetime is controlled by its *conjugate*: about log_α S⁻ steps of contraction bring it into the three-point set F_P, and two more steps bring it to 0. The norm gap guarantees that the analytic tail ε_u never perturbs this exact algebraic dynamics before the next support point. Jensen then turns the logarithmic per-point cost into the global s·log(M/s) bound. Theorem C(2) shows this bound is sharp.

## 3. Theorem B: the Fibonacci–Lucas theta constants

### 3.1 Identities (Paper proof; S3 and S4 of the verifier)

Let U_n, V_n be the Lucas sequences of x² − Px − 1:

- U₀ = 0, U₁ = 1, V₀ = 2, V₁ = P.
- P = 1 gives F_n and L_n. P = 2 gives the Pell numbers P_n and the Pell–Lucas numbers Q_n.

Since α′ = −1/α:

- α^j + α^{−j} = √D U_j for odd j.
- α^j + α^{−j} = V_j for even j.

Let c(m) = Σ_{d|m} χ₄(d). This equals r₂(m)/4 by Jacobi, which is used only for interpretation. Expanding 1/(1 + α^{−2j}) geometrically and collecting n(2k + 1) = m gives

```math
W_P := \sum_{n\ge1}\frac{1}{\alpha^n+\alpha^{-n}} = \sum_{N\ge1} c(N)\,\alpha^{-N},\qquad
V^*_P := \sum_{n\ge1}\frac1{V_{2n}} = \sum_{N\ge1} c(N)\,\alpha^{-2N},
```

```math
U_P := \sum_{n\ge1}\frac1{U_{2n-1}} = \Bigl(\alpha+\frac1\alpha\Bigr)\sum_{m\ \mathrm{odd}} c(m)\,\alpha^{-m}
= \sum_{m\ \mathrm{odd}} c(m)\bigl(\alpha^{1-m}+\alpha^{-1-m}\bigr).
```

In theta form, with q = 1/α:

- W_P = (θ₃(q)² − 1)/4.
- V\*_P = (θ₃(q²)² − 1)/4.
- U_P = (√D/4) θ₂(q²)².

For P = 1 these are classical constants of Landau (1899):

- **U₁ = Σ 1/F₂ₙ₋₁ = 1.82451515…**
- **V\*₁ = Σ 1/L₂ₙ = 0.56617767…**
- **W₁ = Σ_{n≥1} 1/(φⁿ + φ⁻ⁿ) = ½ Σ_{n≥1} sech(n log φ) = 1.38212565…**

W₁ also equals Σ_{n even} 1/L_n + (1/√5) Σ_{n odd} 1/F_n. For P = 2 the families give U₂ = Σ 1/P₂ₙ₋₁ = 1.24162540… and W₂ = 0.64115582….

S5 of the verifier checks each value against the direct reciprocal sum to < 2⁻²⁴⁰.

### 3.2 Coefficient facts

- c is multiplicative, with c(pᵉ) = e + 1, 1 or [e even] according as p ≡ 1 (mod 4), p = 2 or p ≡ 3 (mod 4). Hence c ≥ 0, and c(m) > 0 exactly on S, the set of sums of two squares.
- Σ_{m≤N} c(m) = Σ_{d≤N} χ₄(d)⌊N/d⌋ ≤ N, since the sum alternates with decreasing terms. So κ ≤ 2 for all three families.
- c(m) ≤ τ(m) ≤ m.
- The odd elements of S are ≡ 1 (mod 4).

**Gap lemma (elementary).** Every odd element a of S is followed by another within 4√2 (a + 1)^{1/4} + 5.

*Proof.* Take x = a + 1 and k = ⌊√x⌋, so r = x − k² ≤ 2k. Choose j ∈ {⌈√r⌉, ⌈√r⌉ + 1} with j ≢ k (mod 2). Then k² + j² is odd and lies in [x, x + 4√(2k) + 4]. ∎

S4 of the verifier checks all of these up to 9000. The largest observed value of (gap − 5)⁴/(a + 1) is 135.2, against the bound 1024.

**Landau (1908)** (External input): #(S ∩ [1, M]) ∼ K M/√(log M), where K = 0.7642… is the Landau–Ramanujan constant.

### 3.3 Statement

**Theorem B.** Let P ≥ 1 and α = α_P. Let x be one of W_P, V\*_P, U_P, and let Z(M) count the nonzero digits among the first M greedy α-digits of x.

1. Z(M) ≪_P M (log log M)/√(log M). Hence the digit 0 has frequency 1, the T_α-orbit of x is δ₀-generic, and x is **not α-normal**. Moreover 1 − D_M(x) ≪ (log log M)²/√(log M).
2. Z(M) ≫ M^{3/4} unconditionally.
3. For W_P and V\*_P, using Hooley's gap moment (External input), Z(M) ≫ M/√(log M). Hence

```math
\frac{M}{\sqrt{\log M}} \;\ll\; Z(M) \;\ll\; \frac{M\log\log M}{\sqrt{\log M}} .
```

The orders match the binary law for `BC-40` (GF-05) up to the factor log log M. In particular, Landau's Σ 1/L₂ₙ and the golden sech-sum ½ Σ sech(n log φ) have golden-ratio digits whose ones have density exactly of order 1/√(log M) up to log log M.

*Proof.*

**(1)** Apply Theorem A(3) with the support of §3.1:

- S + K for W_P.
- 2S for V\*_P.
- (S_odd ± 1) + K for U_P.

In each case s(M) ≪ M/√(log M) (Landau). Theorem A gives Z ≤ s(K_P + 3 log_α(1 + κ₁M/s)) + O(log M) ≪ M (log log M)/√(log M). For the discrepancy:

```math
1 - D_M \le \mu_\alpha[0,\alpha^{-m}) + \frac{m\,Z(M+m)}{M} \ll \alpha^{-m} + \frac{m\,Z(M+m)}{M} .
```

Take m ≍ log_α(M/Z).

**(2)** Long gaps contain distinct nonzero digits (Theorem A(4)). The short gaps have total length ≤ Σ_N (K_P + 3 log_α(1 + S(N))) = o(M), by the Jensen computation in Theorem A. The last support point below M is ≥ M − O(M^{1/4}) by the gap lemma. So the long gaps cover at least M/2 positions. Each gap has length O(M^{1/4}), so there are ≫ M^{3/4} long gaps.

**(3)** Let g_i be the support gaps up to M. For W_P these are gaps of S. For V\*_P they are twice the gaps of S. By Hölder,

```math
\#\{\text{long gaps}\} \ge \frac{\bigl(\sum_{\mathrm{long}} g_i\bigr)^3}{\bigl(\sum_i g_i^{3/2}\bigr)^2} \ge \frac{(M/2)^3}{\bigl(C\,M(\log M)^{1/4}\bigr)^2} ,
```

where Hooley's theorem (*Acta Math.* 127 (1971), §9, p. 296, verified against the original text in [r1-bc2w-anthropic-review-astra.md](r1-bc2w-anthropic-review-astra.md)) gives Σ_{s_{n+1}≤x} (s_{n+1} − s_n)^{3/2} ≪ x (log x)^{1/4} (with the one crossing gap absorbed by the elementary gap bound). ∎

**Scope of (3) for U_P (updated per R1-BC2W-Astra Finding 5).** The support of U_P is built from S_odd = S ∩ (1 + 4ℤ). Hooley's 1971 theorem alone does not state a progression-restricted 3/2-moment for S_odd; however, as identified in cross-provider review, the lower bound requires only *some* moment p > 1 at the matching logarithmic scale: Matomäki–Radziwiłł (*Multiplicative functions in short intervals II*, arXiv:2007.04290v1, Corollary 1.2(ii), **External input**) at p = 4/3 gives Σ g^{4/3} ≪ X(log X)^{1/6} for the multiplicative set S_odd (primes ≡ 1 mod 4, density 1/2), whence Hölder yields Z(M) ≫ M/√(log M) for U_P as well (via that separate external input, while the exact odd-support 3/2-moment remains unverified here). The upper bound (1), Z(M) ≫ M^{3/4} (2), and the frequency-0, non-normality, and D_M → 1 statements for U_P depend only on Landau (1908).

## 4. Sharpness and barriers

**Theorem C(1) (nonnegativity is necessary).** Let

```math
x = \sum_{k\ge1} \bigl(\varphi^{-k^2} - \varphi^{-(k^2+2k)}\bigr) .
```

Its coefficients are ±1 on 2⌊√M⌋ + O(1) positions up to M, so the support is O(√M) and Σ|c_N| = O(√M). Yet the greedy φ-digits of x are 1 exactly at the positions k² + 1, k² + 3, …, k² + 2k − 1. So Z(M)/M → 1/2. That is larger than the Parry frequency (5 − √5)/10 of the digit 1, and in particular x is not φ-normal and not δ₀-generic.

*Proof.* From 1 − φ^{−2b} = Σ_{j≤b} φ^{−(2j−1)} we get x = Σ_k Σ_{j≤k} φ^{−(k²+2j−1)}. The blocks are separated by 00, since (k + 1)² + 1 − (k² + 2k − 1) = 3.

Greedy criterion for φ: a 0–1 string with no 11 that does not end in (10)^∞ has value < 1. Indeed, the supremum S of such values satisfies S ≤ max(S/φ, 1/φ + S/φ²). Hence S ≤ 1, with equality only for (10)^∞. If every tail of the string has value < 1, the string is the greedy expansion. ∎

The verifier (S7(b)) runs the exact greedy algorithm on the truncation at k ≤ 22 and recovers 253 ones in 528 digits.

**Theorem C(2) (the factor log(M/s) is needed).** Let g ≥ 16, t = ⌊(log_φ g)/4⌋ and c = Σ_{i=1}^{t} L₄ᵢ, and put x_g = Σ_{j≥1} c φ^{−jg}. Then:

- κ ≤ 3, since c ≤ 1.18 g + 1.
- s(M) = ⌊M/g⌋.
- The greedy φ-digits of x_g are 1 exactly at the positions jg ± 4i.

Hence Z(M) ≥ ((1/2) log_φ(M/s(M)) − 3)(s(M) − 1) for M ≥ g, using 2t ≥ (1/2) log_φ g − 2 and M/s(M) ≤ 2g. No bound Z ≤ C·s(M) can therefore hold uniformly over the class {c_N ≥ 0, κ ≤ 3}.

*Proof.* L₄ᵢ = φ^{4i} + φ^{−4i}. The digit-1 positions are ≥ 2 apart, because 8t + 2 ≤ g. The greedy criterion of C(1) applies. ∎

S7(c) of the verifier checks (g, t) = (12, 1), (20, 2), (40, 4), (66, 8) and (130, 16) with the exact greedy algorithm.

**Proposition D (method barrier in base φ²).** Let β = φ² = φ + 1, the root of x² − 3x + 1. Its conjugate 1/β is positive. In this base the conjugate recursion has fixed point R\*_β = 2β/(β − 1) = 2φ, and the point z\* = β − 2 = 1/φ satisfies T_β(z\*) = z\* with digit 1, and |z\*′| = φ < R\*_β. The set F_β = {z ∈ ℤ[β] ∩ [0, 1) : |z′| ≤ 2φ + 1} has four points. Two of them, 1/φ among them, never reach 0. So Lemma 3, and with it the proof of Theorem A, fails in base φ². The base φ² is the natural base of V\*₁ and of the even part of ψ.

Whether finite nonnegative sums still absorb in base φ² (Akiyama's positive-finiteness property) with logarithmic transient length, and whether V\*₁ ∈ K_{φ²}, are **Open**. This is a limitation of the method, not a theorem about digits.

**Proposition E (ψ splits into a degenerate part and a Lambert part; reproduces Phase 22 Prop. 4.2).**

```math
\psi = U_1 + \sqrt5\sum_{m\ge1}\tau(m_{\mathrm{odd}})\,\varphi^{-2m},\qquad
\frac{\psi}{\sqrt5} = \sum_{N\ge1} c^*(N)\,\varphi^{-N},
```

where c\*(N) = c(N) for odd N and c\*(N) = τ(N_odd) for even N. S4 of the verifier checks the coefficients up to 3000, and S6 checks the value to 2⁻²⁴⁰. By Theorem B, the summand U₁ has degenerate golden-ratio digits. The other summand is an odd-divisor Lambert series of **Erdős–Borwein type** in base φ² (compare `BC-38` E_odd). Its support is every even position.

## 5. Phase 51 §E4 handoff block

1. **The new mechanism.** *Pisot gap absorption.* In base α_P (x² − Px − 1), the greedy remainder of y = Σ c_N α⁻ᴺ splits as T^u y = z_u + ε_u, with an algebraic-integer carry state z_u ∈ ℤ[α] and an analytic tail ε_u ≥ 0.
   - The conjugate contracts: |z′| → |z′|/α + P.
   - The norm gap |w||w′| ≥ 1 shields the exact dynamics from the tail.
   - The three-point absorbing set F_P = {0, 1/α, 1 − 1/α} has T² = 0.

   Together these force z_u = 0 within log_α S⁻ + 2 steps of every support point. Jensen gives Z(M) ≤ s(M)[K_P + 3 log_α(1 + κ₁M/s(M))] + O(log M). This is sharp in shape (Theorem C(2)).
2. **Exact hypotheses.**
   - (H0) The base is α_P, a quadratic Pisot unit with *negative* conjugate. This is used only through Lemma 3.
   - (H1) c_N ∈ ℤ_{≥0}. This is necessary (Theorem C(1)).
   - (H2) C(N) = Σ_{n≤N} c_n ≤ κN.
   - (H3) s(M) = o(M) for the frequency-zero, non-normality and D_M → 1 conclusions. A quantitative s(M) gives the rate.
   - For the lower bound: long gaps (Theorem A(4)) and a gap-moment input on the support.
3. **Target constants.**
   - Landau's Σ 1/F₂ₙ₋₁ and Σ 1/L₂ₙ.
   - The golden sech-sum ½ Σ sech(n log φ) = (θ₃(1/φ)² − 1)/4.
   - Their Pell analogues and the whole families W_P, V\*_P, U_P for every P ≥ 1.
   - More generally, any theta- or Lambert-type value Σ a(N) α^{−kN} with a ≥ 0 supported on a density-zero set, for example θ₃(α⁻¹) and CM-type coefficient supports.
4. **Harder classical application.**
   - (a) `BC-42`, ψ = Σ 1/F_n, in base φ (or φ²): does ψ have positive lower frequency of nonzero digits, D⁺ < 1, or ψ ∉ K_φ?
   - (b) The same constants U₁, V\*₁, W₁ in an *integer* base, where nothing is known.
5. **First missing hypothesis.**
   - (a) For ψ, (H3) fails. By Proposition E every even position carries τ(N_odd) ≥ 1, so the support has full density on even positions. Gaps never get long, and the carry state z_u is never forced to 0. What is needed is a *statistical* theory of the ℤ[φ]-valued carry state driven by odd-divisor coefficients: the φ-analogue of the divisor-carry analysis behind GF-57 and GF-127 for `BC-37`/`BC-38`. Concretely, the first missing input is a lower bound on how often z_u leaves F_φ when the gaps are bounded. Proposition D adds that in base φ² even (H0) fails.
   - (b) For integer radices, (H0) fails at the root. The state z_u becomes a real number with no lattice and no norm gap. This is exactly GF-28's misalignment barrier.

## 6. Finite certificate (verifier output summary)

S1–S4 check the arithmetic of §1, Lemma 3 for P ≤ 300, the Lucas identities, the coefficient identities, Jacobi's r₂ = 4c, c ≥ 0, the support of c, C(N) ≤ N and the odd-S gap lemma.

S5 certifies the first 6000 greedy digits of each family exactly, using interval enclosures at scale 2³⁶⁰ with an explicit tail bound. Every digit is unambiguous, and greedy admissibility (excluding suffixes (P0)^∞) holds. Lemma 1 (requiring ε_u < 1) is checked at every position. Using rounded-up upper enclosures (`ceillog`), S5 checks a slightly more conservative per-gap allowance and stricter long-gap threshold, verifying z = 0 at the tested deadline and a nonzero digit in each tested long gap (while the paper proof establishes the sharper real threshold and locates a nonzero digit *after* absorption; note also that S7(c) checks the Lucas displacement identity on independently chosen pairs such as (g, t) = (130, 16) rather than only the t = ⌊(log_φ g)/4⌋ schedule).

| constant (base) | Z(1000) / s(1000) | Z(6000) / s(6000) | Z(6000)/6000 |
|---|---|---|---|
| W₁ = ½Σ sech(n log φ) (φ) | 280 / 329 | 1628 / 1707 | 0.2713 |
| V\*₁ = Σ 1/L₂ₙ (φ) | 255 / 177 | 1445 / 899 | 0.2408 |
| U₁ = Σ 1/F₂ₙ₋₁ (φ) | 290 / 306 | 1607 / 1616 | 0.2678 |
| U₂ = Σ 1/P₂ₙ₋₁ (1+√2) | 384 / 306 | 2118 / 1616 | 0.3530 |
| W₂ (1+√2) | 407 / 329 | 2393 / 1707 | 0.3988 |
| ψ (φ), contrast | 276 / 804 | 811 / 2344 (M = 3000) | 0.2703 |

**Reading the table honestly.** These are finite measurements only. The proved decay is of order (log log M)/√(log M), and at M = 6000 the support of S still has density about 0.28. So Z/M has barely begun to fall: for W₁ it goes 0.282 → 0.271 over M = 500…6000. At this scale ψ cannot be told apart from W₁ or U₁. The theorem, not the table, distinguishes them, and the table is no evidence about ψ. What the finite data do confirm is the *mechanism*: Z(M) tracks s(M) with Z/s between 0.8 and 1.6, and every per-gap bound holds.

S7 checks Theorem C(1) and C(2) and Proposition D exactly.

## 7. External inputs and priority

- **Landau (1908):** #(S ∩ [1, x]) ∼ Kx/√(log x). Used for the rates in Theorem B. Frequency zero alone needs only that S has density 0.
- **Rényi (1957), Parry (1960):** the absolutely continuous T_α-invariant measure has bounded density, and the admissibility criterion holds. Used only for the D_M rate, and admissibility is also checked directly.
- **Hooley (1971), Acta Math. 127, §9, p. 296:** Σ_{s_{n+1}≤x} (s_{n+1} − s_n)^γ ≪ x (log x)^{(γ−1)/2} for 0 ≤ γ < 5/3, used at γ = 3/2. Verified against the primary text in cross-provider review [r1-bc2w-anthropic-review-astra.md](r1-bc2w-anthropic-review-astra.md). For U_P, Matomäki–Radziwiłł (arXiv:2007.04290v1, Corollary 1.2(ii)) at p = 4/3 supplies the analogous odd-support gap moment.
- **Jacobi (1829):** r₂ = 4c. Interpretive only. Every proof uses c = Σ χ₄(d) directly.
- **Priority.** Frougny–Solomyak (1992) showed that quadratic Pisot units with negative conjugate have finite expansions for ℤ[α]_{≥0}, property (F). Theorem A is a quantitative, uniform-in-the-tail strengthening of that phenomenon for infinite sparse series. I did not find it in the literature consulted, and the repository has no Pisot-base digit result. Priority beyond the repository is **unverified** pending a human literature check, in particular of the Madritsch–Scheerer–Tichy and Kaneko lines on Pisot-base normality.

Cross-model review, when performed, is not independent human peer review.
