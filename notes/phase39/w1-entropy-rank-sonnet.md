# Phase 39 · Wave I · Tracks G & H — General Entropy-Rank Obstruction, Normal Heads at Controlled Cost, Quotient Geometry, and Rational-Coefficient Entropy Transfer (Independent Sonnet Approach)

**Agent:** `W1-GH-Sonnet` (Claude Sonnet 5.5, high). **Base commit:** `62524d8`.
**Verification script:** [`scripts/phase39_entropy_rank_sonnet.py`](../../scripts/phase39_entropy_rank_sonnet.py) — standard library only, AST-audited (no float or complex literal, no `float()`, no `math`/`random`/`decimal` import, no true division); `python -B scripts/phase39_entropy_rank_sonnet.py` exits `0` in about 11 s on the local Windows host; counters **283,992 `[exact]`** and **300 `[encl]`**.
*Cross-model review is not independent human peer review.* Nothing here modifies `docs/registry/`, `docs/benchmarks/`, `docs/atlas/`, `README.md`, `papers/` or `site/`. Finite computations are finite measurements only. The Hail Linux gate was **not** run for this note (Python only; no Lean was touched).

**Evidence labels.** *Paper proof* (written proof, not kernel-checked); *Finite certificate* (exact finite computation in the script); *External input* (published theorem used as a black box); *Conditional*; *Open*. Nothing here is *Kernel-verified*. Section labels below ("ER", "NH", "QG", "RT", "CC") are local to this note; they are **not** registry identifiers.

---

## 0. Headline, scope, honest status

| # | Result | Label | Status |
|---|---|---|---|
| ER-1 | **Carry lemma for integer-linear forms**: for `v = Σ cᵢtᵢ`, `c ∈ ℤˢ`, the digit recursion `v_n = (D_n+κ_n) mod b`, `κ_{n−1} = ⌊(D_n+κ_n)/b⌋` has carry in `[−C⁻, C⁺−1]`, exactly `‖c‖₁` values when both signs occur | Paper proof + Finite certificate (A) | unconditional; standard idea, made explicit |
| ER-2 | **General Entropy-Rank Theorem, finite window.** `x = yᵢ+zᵢ`, `A ∈ ℤ^{r×m}` with zero row sums: for every start set `W`, every `L`, every row subset `K`: `H_W^L((Ay)_K) ≤ H_W^L(z_{σ(K)}) + Σ_{k∈K} log‖a_k‖₁ ≤ Σ_{i∈σ(K)} H_W^L(zᵢ) + Σ_{k∈K} log‖a_k‖₁` | Paper proof + Finite certificate (B, 960 cases) | unconditional |
| ER-3 | **Asymptotic form.** `Dim_J((Ay)_K) ≤ Dim_J(z_{σ(K)}) ≤ Σ_{i∈σ(K)} Dim zᵢ`; if `Ay` is **jointly uniform**, `Σ_{i=1}^m Dim zᵢ ≥ r`, i.e. `Σ(1−Dim zᵢ) ≤ m−r`; at most `m−r` remainders are deterministic | Paper proof | unconditional (hypothesis: joint uniformity of `Ay`) |
| ER-4 | **Linear independence of rows does not give joint uniformity.** Weyl lemma (joint normality ⇔ every nonzero integer combination normal); witnesses: `Ay = 0` with normal equal heads; **base 5**: `u` normal, `v = 2u` digitwise ⇒ `u, v` and every `c₁u+c₂v` with `c₁+2c₂ ≢ 0 (mod 5)` normal, but `u+2v` has digits in `{0,1,2}` | Paper proof + Finite certificate (C1, C2) | unconditional |
| ER-5 | **Hall / contrapolymatroid form.** If `Ay` is jointly uniform, then for every `V ⊆ [m]`: `Σ_{i∈V} Dim zᵢ ≥ r − rk_A(V^c)`, `rk_A` the ℚ-rank of column submatrices; strictly stronger than `Σ ≥ r` | Paper proof + Finite certificate (E) | unconditional |
| ER-6 | **Weighted entropy inequality = matroid greedy.** For `θ ≥ 0`: `Σ θᵢ Dim zᵢ ≥ min_{bases B of M(A)} θ(B)` | Paper proof + Finite certificate (E) | unconditional |
| ER-7 | **Polymatroid / conditional / partial-rank forms** for joint limit measures; certified partial rank `γ_K` | Paper proof | unconditional |
| ER-8 | **Sharpness and equality classification.** For *every* full-rank `A` the bound `Σ Dim zᵢ = r` is attained with all heads normal; when `Σ Dim zᵢ = r` the profile lies in the base polytope of `M(A)`; for `b`-regular `A` every **rational** point of the base polytope is attained | Paper proof + Finite certificate (F) | unconditional for the stated classes; irrational profiles not treated |
| NH-1 | **Slice heads** `yᵢ = u + v|_{Sᵢ}` (`(u,v)` jointly normal, `Sᵢ ⊆ ℤ/P`): every `yᵢ` is normal and `d_b(yᵢ,yⱼ) = |Sᵢ△Sⱼ|/P` exactly. So `(ℝ/𝒟_b, d_b)` contains isometric copies of every normalized Hamming cube; realized distance matrices = cut cone of total mass ≤ 1 | Paper proof + Finite certificate (D) | unconditional (uses EXT-7) |
| NH-2 | **Walsh family**: `2^k` normal heads with all pairwise `d_b = 1/2`; with `Sᵢ` disjoint of density `δ/2`: `⌊2/δ⌋` heads with pairwise cost `δ`, all within `δ/2` of the common centre `u`: the packing threshold of Phase 38 §7 is **attained** | Paper proof + Finite certificate (D2) | unconditional |
| NH-3 | **Cyclic-tiling barrier.** Digit-set heads (i.i.d. base-`B` blocks with `|Aᵢ| = √B`): a tiling pair gives a normal difference, but **at most two** digit sets are pairwise tiling in `ℤ/B`, for *every* `B`. The digitwise (`(ℤ/p)^P`) "spread" picture is **wrong** for real arithmetic: the naive base-2 triple fails (C3) | Paper proof (DFT / cyclotomic) + Finite certificate (C3, C4) | unconditional for the mechanism; non-tiling mechanisms **Open** |
| QG-1 | `(ℝ/𝒟_b, d_b)` is **not totally bounded** (Walsh) and **not separable** (continuum family at pairwise distance 1/2) | Paper proof (generic-`v` lemma in outline) | NH-1 + outline |
| QG-2 | **Splice Theorem**: a `d_b`-Cauchy sequence admitting a *uniform window profile* converges. Completeness itself reduces to: *do 𝒟_b-adjusted representatives with uniform profile always exist?* | Paper proof | conditional criterion; **completeness Open** |
| QG-3 | `d_b(x, 𝒩_b) ≥ 1 − dim x`, with equality for periodic digit-slices; `𝒩_b` is `d_b`-closed; the multiplier set `M_b = {λ : λ𝒟_b ⊆ 𝒟_b}` is a subring of `𝒟_b` containing ℚ | Paper proof | unconditional; `M_b ≠ ℚ` **Open** |
| RT-1 | **Phase formula** for rational (indeed real) coefficients: window of `z = Σ c_m b^{−m}` is within 3 candidates of a function of (`c`-window of length `L+K₀`, leading `L+K₀` digits of the *past phase* `θ_n = {Σ_{m≤n} c_m b^{n−m}}`); two-sided: `|Dim z − Ψ(c)| ≤ ĥ(c)` | Paper proof + Finite certificate (H1, 2,160 cases) | unconditional |
| RT-2 | **b-adic delay lattices**: `c_m = a_m/(D b^{k_m})` with bounded numerators and bounded collision multiplicity: `Dim z ≤ ĥ(c′)/log b`; genuinely non-lattice (denominators `b^k` unbounded) | Paper proof + Finite certificate (H2) | unconditional; extends Phase 38 Thm 8.1 beyond fixed lattices |
| RT-3 | Rényi-½ **representative budget**: `H(π) ≤ 2 log Σ√π_g`; Barrier: the coefficients `1/n` of a CR-07 tail have `N` distinct windows, so every coefficient-entropy bound is vacuous; **every real number** is a density-0 rational-coefficient series with unbounded b-adic denominators | Paper proof + Finite certificate (H4, H5) | unconditional |
| CC-1 | **Deficit theorem**: `ρ` independent rational relations `Mw = R` give `Dim_J(w) ≤ k − ρ + Dim_J(R)`; circuits have `Dim_J = k−1`; proper-subsum normality ≠ joint normality of the full tuple | Paper proof + Finite certificate (G) | unconditional |
| CC-2 | **Multi-axis identity** `Σ_{J⊆[s]} (−1)^{|J|} Q_m(q^{p_J})/p_J = q^m/m` for several prime axes | Paper proof + Finite certificate (J, 9,200 coefficients) | exact identity; normality of the new components **Conditional / not established** |

**What is NOT established.** Normality, `D⁺ < 1` or any dimension bound for `ln 2`, `π`, `e`, … — no benchmark changes. Completeness of `(ℝ/𝒟_b, d_b)`. Whether three or more reals can have `Dim = 1/2` each with pairwise normal differences (NH-3 only excludes the digit-set-tiling mechanism). Any `Dim_FS < 1` bound for a CR-07 tail. Normality of any multi-axis component beyond what the registry already certifies. All **Open**.

**Priority.** I claim no novelty for ER-1 and the first inequality of ER-2: it is the multi-operand carry argument already in Phase 38 (Thm 2.3). The items I regard as new bookkeeping with possible local value: the row-subset/`‖a_k‖₁` accounting, the **Hall/contrapolymatroid form (ER-5), the weighted greedy form (ER-6) and the equality classification (ER-8)**, the exact slice-head metric (NH-1), the tiling barrier (NH-3), the splice criterion (QG-2) and the phase formula (RT-1). I have not searched the literature exhaustively.

---

## 1. Conventions and external inputs

Fix `b ≥ 2`. For a tuple of reals `t = (t₁,…,t_s)` let `t_{j,n}` be the `n`-th digit of `{t_j}` (floor convention). For a finite start set `W ⊂ ℕ₀` and `L ≥ 1`, `H_W^L(t)` is the Shannon entropy (nats) of the empirical law of the **joint window** `((t_{j,n+1},…,t_{j,n+L}))_{j≤s}`, `n` uniform on `W`. Write `E_W(t) = exp(|W|·H_W^L(t)) = N^N/∏ n_w^{n_w}`, `N = |W|`. Put
`f_t(L) = limsup_N H^L_{[0,N)}(t)/(L log b)`, `Dim_J(t) = lim_L f_t(L) = inf_L f_t(L)`, and `dim_J` with `liminf`. For `s = 1` these are `Dim_FS`, `dim_FS`; `Dim = Dim_FS`.

* **EXT-1** (block-entropy characterization; Dai–Lathrop–Lutz–Mayordomo 2004, Bourke–Hitchcock–Vinodchandran 2005, Case–Lutz). It holds for any finite alphabet; applied to the alphabet `[b]^s` of digit *vectors* it defines `dim_J, Dim_J`. `f_t(L) ≥ Dim_J(t)` for every `L` (Phase 38 Lemma 1.1). `Dim_J(t) ≤ Σ_j Dim(t_j)`; `Dim_J(t) ≥ max_j Dim(t_j)`.
* **EXT-2** `x` is normal iff `dim x = 1`. A tuple is **jointly normal** (jointly uniform) iff all joint window frequencies tend to `b^{−sL}` iff `dim_J(t) = s` iff `(bⁿt)` is equidistributed in `𝕋ˢ`.
* **EXT-3, EXT-4** (Wall; Doty–Lutz–Nandakumar): `ℚ`-affine invariance of normality and of both dimensions.
* **EXT-5** Rauzy, Bergelson–Downarowicz: `𝒟_b := {z : Dim z = 0}` is the class of normality-preserving translations. Closure of `𝒟_b` under `+`, `−` and rational scaling (Phase 38 §3).
* **EXT-6 (Weyl criterion).** `(bⁿu)` is equidistributed in `𝕋^r` iff `(1/N)Σ e(h·bⁿu) → 0` for all `h ∈ ℤ^r∖0`.
* **EXT-7 (progressions; Niven–Zuckerman, Wall).** If a sequence over a finite alphabet is normal (all words equally frequent), then for every `P` and every residue `ρ` all words are equally frequent along starts `n ≡ ρ (mod P)`. Equivalently normality in base `b` ⇔ in base `b^P`; the same for jointly normal tuples (apply it to the alphabet `[b]^s`).
* **EXT-8 (Lévy, Jessen–Wintner).** A series `Σ X_m` of independent non-degenerate integer-valued random variables with `Σ_m (1−max_x P(X_m=x)) = ∞` has no atoms.

---

## 2. Carry lemmas

**Lemma 2.1 (integer-linear carry).** Let `c ∈ ℤˢ∖0`, `C⁺ = Σ_{cᵢ>0} cᵢ`, `C⁻ = Σ_{cᵢ<0} |cᵢ|`, reals `tᵢ` with digits `d_{i,n}`, and `v = Σ cᵢtᵢ`. Put `D_n = Σ cᵢ d_{i,n}` and `κ_n = ⌊Σ cᵢ{bⁿtᵢ}⌋`. Then
```math
v_n = (D_n+κ_n) \bmod b,\qquad κ_{n-1} = \lfloor (D_n+κ_n)/b \rfloor,\qquad κ_n \in [-C^-, C^+ -1]\ \text{(if } C^+>0).
```
If both signs occur, the interval has exactly `‖c‖₁` integers. Consequently the `L`-window of `v` at start `n` is a function of the `L`-window of `(D_m)` and the single carry `κ_{n+L}`, hence of the joint window of `(t_j)_{cⱼ≠0}` and `κ_{n+L}`.
*Paper proof.* Put `σ_n = Σ cᵢ{bⁿtᵢ}`. Since `{b^{n−1}tᵢ} = (d_{i,n}+{bⁿtᵢ})/b`, we get `σ_{n−1} = (D_n+σ_n)/b`. Because every `cᵢ` is an integer, `b^{n−1}v ≡ σ_{n−1} (mod 1)`, so `v_n = ⌊b{σ_{n−1}}⌋`. Now `D_n+σ_n = (D_n+κ_n)+{σ_n}` with `{σ_n} ∈ [0,1)`, whence `κ_{n−1} = ⌊(D_n+κ_n)/b⌋` and `b{σ_{n−1}} = (D_n+κ_n − bκ_{n−1}) + {σ_n}`; the integer part is `(D_n+κ_n) mod b`. Range: each term `cᵢ{bⁿtᵢ}` lies in `[0,cᵢ)` (`cᵢ>0`) or `(cᵢ,0]` (`cᵢ<0`), so `σ_n ∈ (−C⁻, C⁺)`; preservation of the interval under the recursion is the elementary inequality `−bC⁻ ≤ D+κ ≤ bC⁺−1` for `D ∈ [−(b−1)C⁻,(b−1)C⁺]`. `∎`
*Finite certificate (A1, A2).* A1: 42,966 exhaustive `(b, C⁻, C⁺, κ, D)` cases preserve the interval. A2: 400 random `(b, c, b-adic reals)`: transducer digits equal exact `Fraction` digits, carries stay in range, and `(D-window, right carry) → output window` is a well-defined function (2,794 distinct keys).

**Lemma 2.2 (bounded integer series; Phase 38 Thm 8.1).** For `|D_n| ≤ Dmax` the same recursion holds for `w = Σ D_n b^{−n}`, with carry in a bounded interval; used in §§2.3, 5, 8.

**Lemma 2.3 (bijective carry pushforward).** Let `ξ_n = (α_n,β_n)` be a normal sequence over `𝒜×ℬ` (finite alphabets), fix `P`, and for `ρ ∈ ℤ/P`, `k ≤ r` let `D^{(k)}_ρ(α,β) ∈ ℤ` be bounded. Put `w_k = Σ_n D^{(k)}_{n mod P}(α_n,β_n) b^{−n}`. Assume for every `ρ` and `β` that `α ↦ (D^{(k)}_ρ(α,β) mod b)_{k≤r}` is a bijection `𝒜 → (ℤ/b)^r`. Then `(w₁,…,w_r)` is **jointly normal** in base `b`.
*Paper proof.* By Lemma 2.1 (rows treated separately), the `L`-window of `w` at `n` is `Φ(α-window, β-window, κ)` with `κ = (κ^{(k)}_{n+L})_k` a function of the future `ξ_{n+L+1},…`. For fixed `(β-window, κ)` and phase, recovery from the right (`D mod b = out − κ` gives `α` by the bijection; then `D` is an integer function of `(α,β)`, giving the next carry) shows `α-window ↦ output window` is injective, hence a bijection `𝒜^L → (ℤ/b)^{rL}`. Normality of `ξ` makes the empirical measure of the shifted orbit converge weakly to the uniform Bernoulli measure `μ` (along each residue class, EXT-7); the events `{κ=k}` are `μ`-continuity sets because the bijection hypothesis makes each `D^{(k)}_ρ` non-constant, so by EXT-8 no `σ_k` has an atom at an integer. Hence `freq(window = ξ₀, κ = k) → |𝒜×ℬ|^{−L} q_k` with `Σ_k q_k = 1`, and `freq(output = ω) = Σ_{β,k} q_k |𝒜×ℬ|^{−L} = |𝒜|^{−L} = b^{−rL}`. `∎`
*Finite certificates.* D4 (160 cases): for fixed `v`-window and `u`-future, `u`-window ↦ `y`-window is a bijection. F2 below checks the multi-row version.

*Lemma 2.4 (Weyl lemma for tuples).* A tuple `u ∈ ℝ^r` is jointly normal iff every nonzero integer combination `c·u` is normal. Hence (i) if `B ∈ ℤ^{r'×r}` has independent rows and `u` is jointly normal, `Bu` is jointly normal; (ii) jointly normal `u` has components that are ℚ-independent with `1`, and any nonzero rational combination is normal; (iii) joint normality of `Ay` forces the rows of `A` to be ℚ-independent.
*Proof.* (⇒) `θ ↦ c·θ` is a surjective homomorphism `𝕋^r → 𝕋`, so it pushes Haar to Haar. (⇐) For `h ≠ 0`, `Σ e(h·bⁿu) = Σ e(bⁿ(h·u))` and `h·u` is normal, so Weyl sums with frequency `1` vanish; apply EXT-6. (i)–(iii) follow. `∎`

---

## 3. G1 — The General Entropy-Rank Theorem

**Setting (S).** Reals `x, y₁,…,y_m`; `zᵢ := x − yᵢ`; `A ∈ ℤ^{r×m}` with rows `a_k ≠ 0` and `Σᵢ A_{k,i} = 0`. Then, as an exact identity of reals,
```math
(Ay)_k \;=\; \sum_i A_{k,i}(x - z_i) \;=\; \sum_i (-A_{k,i})\, z_i .
```
For a row set `K` write `σ(K) = ∪_{k∈K} supp(a_k)` and `Λ(K) = Σ_{k∈K} log‖a_k‖₁` (each row has both signs because its sum is zero, so Lemma 2.1 gives exactly `‖a_k‖₁` carry values).

**Theorem 3.1 (finite window).** For every finite `W`, `L ≥ 1`, `K ⊆ [r]`:
```math
H_W^L\big((Ay)_K\big) \;\le\; H_W^L\big(z_{\sigma(K)}\big) + \Lambda(K) \;\le\; \sum_{i\in\sigma(K)} H_W^L(z_i) + \Lambda(K).
```
Equivalently `E_W((Ay)_K) ≤ ∏_{k∈K}‖a_k‖₁^{|W|} · E_W(z_{σ(K)})`.
*Paper proof.* Apply Lemma 2.1 to each row `k ∈ K` with coefficients `(−A_{k,i})_i`. The joint window of `(Ay)_K` is a function of the joint window of `z_{σ(K)}` and the carry vector `(κ^{(k)}_{n+L})_{k∈K}`. For a function `Φ` of two random variables, `H(Φ(X,Κ)) ≤ H(X,Κ) ≤ H(X)+H(Κ) ≤ H(X)+Σ_k log‖a_k‖₁`. The second inequality is subadditivity of joint entropy. `∎`
*Finite certificate (B).* 960 exact `(A, b, L, W)` cases (`m ∈ {3,4}`, `r ≤ 3`, entries in `[−3,3]`, prefix and moving start sets, random `b`-adic `x, yᵢ`): `E(Ay) ≤ (∏‖a_k‖₁)^N E(z) ≤ (∏‖a_k‖₁)^N ∏ E(zᵢ)` as integer inequalities; the identity `Ay = −Az` is checked in `Fraction`s.

**Theorem 3.2 (asymptotic General Entropy-Rank Theorem).** In Setting (S), for every `K ⊆ [r]`:

1. `Dim_J((Ay)_K) ≤ Dim_J(z_{σ(K)}) ≤ Σ_{i∈σ(K)} Dim zᵢ`.
2. `dim_J((Ay)_K) ≤ min_{j∈σ(K)} [dim zⱼ + Σ_{i∈σ(K), i≠j} Dim zᵢ]`.
3. **If `(Ay)_K` is jointly uniform**, `Σ_{i∈σ(K)} Dim zᵢ ≥ |K|`. In particular, if `Ay` is jointly uniform, `Σ_{i=1}^m Dim zᵢ ≥ r`, i.e. `Σ_{i=1}^m (1 − Dim zᵢ) ≤ m − r`, and **at most `m − r` of the remainders `zᵢ` can have `Dim zᵢ = 0`**.

*Paper proof.* Divide Theorem 3.1 by `L log b`; take `limsup_N` (resp. `liminf_N`, using `liminf(a+b) ≤ liminf a + limsup b`); let `L → ∞` (EXT-1). The constant `Λ(K)/(L log b) → 0`. For 3, joint uniformity gives `Dim_J = |K|`. If `s` remainders have `Dim = 0` then `r ≤ Σ Dim ≤ m − s`. `∎`

**Remark 3.3 (recovering Phase 38).** With `A` the `(m−1)×m` matrix of rows `eᵢ − e₁` (`2 ≤ i ≤ m`), `‖a_k‖₁ = 2`, and one gets Phase 38's budget `Σ_{i≤m}(1−Dim zᵢ) ≤ 1` whenever the differences `yᵢ − y₁` are jointly uniform (the SY-08 hypothesis). With `r = 1` and `A = (1,−1)` this is `separated_heads_tail_cost` of `RepresentationSynthesis.lean`, which handles only that two-column case.

**Corollary 3.4 (quantitative form).** `Σ_i Dim zᵢ ≥ r` implies `max_i Dim zᵢ ≥ r/m`, and for every `ε > 0` at most `⌊(m−r)/ε⌋` remainders satisfy `Dim zᵢ ≤ 1 − ε` (each such index contributes deficit `≥ ε`, and the total deficit `Σ(1−Dim zᵢ)` is `≤ m − r`).

### 3.5 Linear independence of rows does **not** give joint uniformity

The hypothesis of Theorem 3.2(3) concerns the *numbers* `Ay`, not the *rows* of `A`.

**Example 3.5a (trivial).** `m = 3`, `A = [[1,−1,0],[0,1,−1]]` (independent rows), `y = (2u, u, 0)`: `Ay = (u,u)`, so the joint window support is `b^L ≪ b^{2L}` (script C1, `b=2`, `M=10`). Also `y₁=y₂=y₃=w` normal gives `Ay = 0` and `Σ Dim zᵢ = 0 < r = 2` with `x = w`: normal heads and independent rows are not enough.

**Example 3.5b (all small combinations normal, tuple not jointly normal).** Base `b = 5`. Let `u` be normal in base 5 with digits `Xₙ` and `v := Σ (2Xₙ mod 5) 5^{−n}`. Then:
* `u` and `v` are normal (letter-to-letter bijection of a normal sequence);
* for `(c₁,c₂) ≠ 0` with `c₁+2c₂ ≢ 0 (mod 5)`, `c₁u+c₂v` is **normal**: it is `ΣDₙ5^{−n}` with `Dₙ = c₁Xₙ + c₂(2Xₙ mod 5) ≡ (c₁+2c₂)Xₙ (mod 5)`, so Lemma 2.3 (`𝒜=[5]`, trivial `ℬ`, `r=1`) applies;
* `u + 2v = Σ 5qₙ5^{−n}` with `qₙ = [0,1,2,1,2][Xₙ]`, so `{u+2v}` has all digits in `{0,1,2}`: it is **not normal**, and `Dim(u+2v) = H(q)/log 5 = 1 − (4/5)·log 2/log 5 ≈ 0.655` (the window law of `q` is the pushforward of the uniform law).

Hence by Lemma 2.4 the pair `(u,v)` is **not jointly normal**, although `u, v, u±v` and every combination with `c₁+2c₂ ≢ 0 (mod 5)` are normal: **no finite list of small combinations certifies joint uniformity**. With heads `y = (x′+u+v, x′+v, x′)` (`x′` normal and jointly normal with the digits `Xₙ`) and `A = [[1,−1,0],[0,1,−1]]`, `Ay = (u,v)` is not jointly uniform while all heads and all pairwise head differences are normal.
*Finite certificate (C2).* All `5⁴` seeds `T = 4`, all `|c₁|,|c₂| ≤ 6` (168 combinations): the map seed ↦ `{c₁u+c₂v}` is injective iff `c₁+2c₂ ≢ 0 (mod 5)` (non-injective for the others), and `u+2v` has digits in `{0,1,2}` for every seed.

### 3.6 Hall form (the contrapolymatroid refinement)

Assume the rows of `A` are ℚ-independent (forced by joint uniformity of `Ay`, Lemma 2.4(iii)). Let `M(A)` be the column matroid of `A` over ℚ, `rk_A(U) = rank of the submatrix on columns U`.

**Theorem 3.6 (Hall form).** If `Ay` is jointly uniform, then for every `V ⊆ [m]`
```math
\sum_{i\in V} \mathrm{Dim}\, z_i \;\ge\; r_V := r - \mathrm{rk}_A(V^c).
```
In particular `d := (Dim zᵢ)ᵢ` lies in the **contrapolymatroid** `𝒞(A) = {d ≥ 0 : d(V) ≥ r − rk_A(V^c) ∀V}`, which is the dominant of the base polytope `B(M(A))`.
*Paper proof.* `r_V = dim{w ∈ ℚ^r : wᵀA supported in V}` (rank–nullity for the left kernel of the submatrix `A_{V^c}`). Choose an integer matrix `B` whose rows form a ℚ-basis of that space. `B(Ay)` is jointly uniform (Lemma 2.4(i)), `BA` has independent rows supported in `V` and zero row sums (`A·1 = 0`), and `B(Ay) = −(BA)z`. Apply Theorem 3.2(3) to `BA`: `Σ_{i∈V} Dim zᵢ ≥ r_V`. The identification `𝒞(A) = dom B(M)` is Edmonds' theory (`V ↦ r − rk(V^c)` is supermodular; verified in E2). `∎`
*Finite certificate (E).* For 13 matrices (differences `U(2,3)`, `U(3,4)`; disjoint pairs; `(1,−2,1)`; a `3×5` mixed matrix; the star; a dense `2×5`; six random zero-row-sum `2×5`): (E1) `r_V` equals the dimension of an explicitly computed left-kernel basis whose vectors satisfy "wᵀA supported in V" — all `2^m` sets `V`; (E2) supermodularity of `V ↦ r − rk(V^c)` — all pairs; (E3) every basis indicator satisfies all constraints with sum `r`.

**Corollary 3.7 (weighted entropy inequality = matroid greedy).** If `Ay` is jointly uniform and `θ ∈ ℝ^m_{≥0}`,
```math
\sum_i \theta_i\,\mathrm{Dim}\,z_i \;\ge\; \min_{B\ \text{basis of}\ M(A)} \theta(B),
```
the minimum being attained by the greedy algorithm (sort columns by `θ`, keep a column iff it raises the rank).
*Paper proof.* With `d = Dim z`, `Σθᵢdᵢ = ∫₀^∞ d({θ>s}) ds ≥ ∫₀^∞ (r − rk({θ≤s})) ds`. For the greedy basis `B*`, `|B* ∩ {θ≤s}| = rk({θ≤s})`, so the integrand is `|B* ∩ {θ>s}|` and the integral is `θ(B*)`; no basis does better (matroid greedy optimality). `∎`
*Finite certificate (E4).* 25 random weight vectors per matrix: greedy weight = brute-force minimum over all bases; the inequality `θ·d ≥ θ(B*)` holds for random `d` dominating a convex combination of base indicators.

**Example 3.8.** For `A = [[1,−1,0,0],[0,0,1,−1]]` the bases are `{i,j}` with `i ∈ {1,2}`, `j ∈ {3,4}`, so 𝒞(A) = `{d₁+d₂ ≥ 1, d₃+d₄ ≥ 1}` (each row separately). For `A = [[1,−2,1]]` the only constraint is `d₁+d₂+d₃ ≥ 1`. For `A = U(m−1,m)` (all differences) one has `d(V) ≥ |V| − 1`, i.e. exactly Phase 38's single budget `Σ(1−dᵢ) ≤ 1`.

---

## 4. G2 — Partial joint-information rank, polymatroids, sharpness

**Theorem 4.1 (certified partial rank).** In Setting (S), let `γ_K := Dim_J((Ay)_K)` (or any certified lower bound for it; the *upper* rate suffices, so a certified *lower* rate `h_*` is weaker than needed). Then `Σ_{i∈σ(K)} Dim zᵢ ≥ γ_K` for all `K`. In particular, if the joint rate of `Ay` is `r − δ` then `Σ_i (1−Dim zᵢ) ≤ m − r + δ`.
*Proof.* Theorem 3.2(1). `∎` For the difference matrix: joint deficit `δ` of the head differences relaxes the Phase 38 budget `1` to `1+δ`.

**Theorem 4.2 (polymatroid and conditional forms).** Let `(N_i)` be a subsequence along which the empirical laws of all joint windows of `(z₁,…,z_m)` converge (compactness, diagonal argument), with limit shift-invariant measure `μ`, and `f_μ(S) := h(μ_S)/log b` (entropy rate of the coordinates `S`). Then:

1. `f_μ` is a polymatroid on `[m]` (`f(∅)=0`, monotone, submodular, `f({i}) ≤ 1`), and `f_μ({i}) ≤ Dim zᵢ`.
2. If `Ay` is jointly uniform: `f_μ(V) ≥ r − rk_A(V^c)` for all `V`; hence `Σ_{i∈V} Dim zᵢ ≥ Σ_{i∈V} f_μ({i}) ≥ f_μ(V) ≥ r − rk_A(V^c)`.
3. (**Conditional entropy**) for every `i`: `h_μ(zᵢ | z_{[m]∖i})/log b = f_μ([m]) − f_μ([m]∖i) ≥ r − Σ_{j≠i} Dim zⱼ`. So if the other remainders have total dimension `< r`, `zᵢ` carries at least that much information *given all the others*.

*Paper proof.* (1) For each `(N,L)`, `S ↦ H^L(z_S)/L` is a polymatroid (Shannon's inequalities); monotonicity and submodularity pass to the pointwise limit `N_i → ∞`, then `L → ∞` (`H^L(μ)/L ↓ h(μ)`). (2) Theorem 3.1 along `N_i`: `|K|L log b = lim H^L((Ay)_K) ≤ H^L(μ_{σ(K)}) + Λ(K)`; divide by `L` and let `L→∞`; the Hall step is as in 3.6. (3) Chain rule and (2): `f([m]) ≥ r` and `f([m]∖i) ≤ Σ_{j≠i} f({j}) ≤ Σ_{j≠i} Dim zⱼ`. `∎`

**Theorem 4.3 (sharpness for every full-rank `A`).** Let `A ∈ ℤ^{r×m}` have zero row sums and rank `r`, and let `S` be a set of `r` columns with `det A_S ≠ 0`. Let `(x, t₁,…,t_r)` be jointly normal and put `z_S := −A_S^{−1}t`, `zᵢ := 0` for `i ∉ S`, `yᵢ := x − zᵢ`. Then `Ay = t` is jointly normal, every `yᵢ` is normal, `Dim zᵢ = 1` for `i ∈ S` and `0` otherwise, so `Σ_i Dim zᵢ = r` **exactly**: Theorem 3.2(3) is sharp for every full-rank `A`.
*Paper proof.* `Ay = −Az = −A_Sz_S = t`. Each `zᵢ`, `i∈S`, is a nonzero rational combination of jointly normal numbers, hence normal (Lemma 2.4(ii)); each `yᵢ = x − zᵢ` likewise (the tuple `(x,t)` is jointly normal), and `yᵢ = x` for `i ∉ S`. `∎`
*Finite certificate (F1).* 125 exact checks (four matrices, every nonsingular `S`): `Ay = t` in `Fraction`s.

**Theorem 4.4 (equality classification).** Assume `Ay` is jointly uniform and the rows of `A` are independent.

1. (**Necessity**) If `Σ_i Dim zᵢ = r` then `d = Dim z ∈ B(M(A))`, i.e. `d(U) ≤ rk_A(U)` for all `U` and `d([m]) = r`.
2. (**Sufficiency for `b`-regular `A`**) Call `A` *b-regular* if every nonzero `r×r` minor is coprime to `b` (e.g. totally unimodular `A`, for every `b`). Then every **rational** point `d` of `B(M(A))` is attained: there are reals `x, yᵢ, zᵢ` with all `yᵢ` normal, `Ay` jointly normal and `Dim zᵢ = dᵢ`.

*Paper proof.* (1) `d(U^c) = r − d(U) ≤ r − (r − rk_A(U^c)) = rk_A(U^c)` by Theorem 3.6 with `V = U`. (2) A rational point of the integral polymatroid polytope is a rational convex combination `d = Σ_S λ_S 1_S` of base indicators; let `P` be a common denominator and partition `ℤ/P` into classes `C_S` of size `λ_S P`. Let `(x, t)` be jointly normal (e.g. interleave the digits of one normal number) and let `τ_n ∈ (ℤ/b)^r` be the digits of `t` at position `n`. For `n` in class `C_S` put `z_{S,n} := lift(−A_S^{−1}τ_n mod b)` (`A_S` is invertible mod `b`), and `zᵢ,n := 0` for `i ∉ S`; `zᵢ := Σ_n zᵢ,n b^{−n}`. Rows of `A_S^{−1}` mod `b` are unimodular, so each coordinate of `z_S` is uniform on `ℤ/b`. By construction `D^{(k)}_n = Σᵢ(−A_{k,i}) zᵢ,n ≡ τ^{(k)}_n (mod b)`, so Lemma 2.3 (`𝒜 = (ℤ/b)^r`, `α = τ`) gives joint normality of `Ay`, and `yᵢ = x − zᵢ` is normal by Lemma 2.3 with `α = xₙ`. Digit supports give `Dim zᵢ ≤ dᵢ` (phase entropy `≤ log P`), and Theorem 3.2(3) gives `Σ Dim zᵢ ≥ r = Σ dᵢ`; hence `Dim zᵢ = dᵢ` for all `i`. `∎`
*Finite certificate (F2).* `A = U(2,3)` with classes `{01},{02},{12}` cycling (profile `d = (2/3,2/3,2/3)`): for `b ∈ {2,3,5}`, every phase `ρ`, and four random tails, the 2-vector window of `Ay` is a bijection of all `b^{2W}` seed windows (17,016 seed evaluations).

**Remark 4.5.** Irrational profiles need position classes of irrational density (Sturmian/Beatty masks), and then normality *along those classes* is not implied by normality of `t`; I do not claim the irrational case. For `A` that is not `b`-regular the classification may fail for specific `b` (the construction needs unit minors).

### 4.6 Is an abstract finite-window version clean enough for Lean 4 (Wave II)?

Yes, in three layers; Mathlib has `Matroid` and `Matrix.rank`, but I did not check whether Shannon entropy of empirical measures is available, so the first two layers are entropy-free.

1. **Carry layer (pure `ℤ`, easy).** `carry_step_mem`: if `−Cm ≤ κ ≤ Cp−1` and `−(b−1)Cm ≤ D ≤ (b−1)Cp` then `−Cm ≤ ⌊(D+κ)/b⌋ ≤ Cp−1` (`Int.fdiv`/`ediv`; script A1 is a finite check of exactly this); plus the digit recursion for `Σ cᵢtᵢ` over `ℝ` using `Int.fract`/`Int.floor` (the proof of Lemma 2.1 is a 10-line calculation).
2. **Abstract rank layer (order theory + `Finset`, easy-medium).** Over a type `α` with additive structure, a functional `F : (Fin r → α) → ℝ` ("joint information of a tuple") and `Δ : α → ℝ`, hypotheses `hlin : F((fun k => Σᵢ (−A k i) • z i)) ≤ Σᵢ Δ (z i) + Λ` for integer matrices and the identity `Σᵢ A k i = 0`, conclude `Σᵢ Δ (z i) ≥ F(Ay) − Λ`. This is the `r`-row generalization of the existing `information_*` lemmas (`separated_heads_tail_cost` is `r = 1`, `A = (1,−1)`). The Hall form is then a statement about `Matroid`/`Matrix.rank` of column submatrices and the left kernel (rank–nullity, `LinearMap.finrank_range_add_finrank_ker`), and the greedy corollary is the standard matroid-greedy / Abel-summation argument (E4 is a finite check of it).
3. **Entropy layer (harder, defer).** The finite-window inequality `H(Φ(X,Κ)) ≤ H(X) + log|Κ|` needs Shannon entropy of finite empirical laws; the exponentiated form `E(Φ(X,Κ)) ≤ |Κ|^N E(X)` used by the script is a statement about multinomial coefficients and can be done with `Nat` arithmetic if Shannon entropy is not available. The asymptotic passage (`limsup`/`liminf`, `Dim_J = lim_L f(L)`) should stay as an explicit hypothesis, as Phase 38's formalization does.

---

## 5. G3 — Normal heads at controlled information cost

**Warning.** Perturbations of a normal number by a number of small dimension need **not** preserve normality unless they are *independent* of the digits: `y = u − u|_S` is digitwise carry-free with `Dim y = 1 − dens(S) < 1`, although `Dim(u|_S) = dens(S)` is small. Every normality claim below is proved via Lemma 2.3.

**Lemma 5.1 (recovery lemma).** Let `S, S′ ⊆ ℤ/P` and `v` any real; put `τ = v|_S`, `τ′ = v|_{S′}` (digit of `v` at `n` kept if `(n mod P)` lies in the set, else `0`). In `w = τ − τ′` the digit-difference is `Dₙ = εₙ vₙ` with `εₙ = +1` on `S∖S′`, `−1` on `S′∖S`, `0` elsewhere. Then the values `vₙ` for `n` in the window and in `S△S′` are a function of the output window, the phase `n mod P`, and the single carry `κ_{n+L} ∈ {−1,0}`.
*Paper proof.* Right to left: `D_n ≡ out_n − κ_n (mod b)` and `vₙ ∈ [0,b−1]`, so `vₙ = ±(out_n − κ_n) mod b` is determined (sign known from the phase), hence `Dₙ` as an integer, hence `κ_{n−1}` by Lemma 2.1. `∎`
*Finite certificate (D1).* `b ∈ {2,3,4}`, `P ∈ {2,3,4}`, 540 random mask pairs, windows `L ≤ 3` at three right ends: 9,720 position-level recoveries agree with the true `v`.

**Theorem 5.2 (slice heads; NH-1).** Let `(u,v)` be jointly normal in base `b` and `S₁,…,S_m ⊆ ℤ/P`. Put `yᵢ := u + v|_{Sᵢ}` (digits of `v` kept on residues in `Sᵢ`). Then:
1. every `yᵢ` is **normal**;
2. `d_b(yᵢ,yⱼ) = Dim(yᵢ−yⱼ) = dim(yᵢ−yⱼ) = |Sᵢ△Sⱼ|/P`;
3. `yᵢ − yⱼ ∈ 𝒟_b` iff `Sᵢ = Sⱼ`; so the heads are pairwise distinct modulo `𝒟_b` exactly when the sets are distinct.

*Paper proof.* (1) Lemma 2.3 with `ξₙ = (uₙ,vₙ)` (normal over `[b]²` since `(u,v)` is jointly normal), `α = uₙ`, `β = vₙ`, `D_ρ(α,β) = α + 1_{ρ∈Sᵢ}β`: `α ↦ D mod b` is a bijection for each `β`. (2) `yᵢ − yⱼ = v|_{Sᵢ} − v|_{Sⱼ}`. *Upper bound:* by Lemma 5.1 the window is a function of the phase (`≤ log P`), the `v`-digits on `Sᵢ△Sⱼ` inside the window (`≤ (L|△|/P + P) log b`) and one carry (`log 2`), so `Dim ≤ |△|/P`. *Lower bound:* by Lemma 5.1 again, the `v`-values on `△∩window` are recovered from `(out, phase, κ)`, and by EXT-7 they are uniform given the phase, so `H(out) ≥ (L|△|/P − P) log b − log P − log 2`. The same bounds hold with `liminf`, giving `dim`. (3) is immediate. `∎`

**Corollary 5.3 (metric realization and Walsh families).**
* The map `S ↦ u + v|_S` from subsets of `ℤ/P` is an isometric embedding of the normalized Hamming cube `({0,1}^P, Hamming/P)` into `(ℝ/𝒟_b, d_b)`, **by normal numbers**, for every `P`.
* A finite pseudometric `d` is realized by slice heads iff `d = Σ_T λ_T δ(T)` is a nonnegative combination of cut metrics with `Σ λ_T ≤ 1` (cut cone of total mass ≤ 1, rational `λ`). All 3-point metrics of perimeter ≤ 2 are realized (cut weights `(dᵢⱼ+dᵢₖ−dⱼₖ)/2`); every 4-point metric is ℓ¹-embeddable (Deza–Laurent), so the same holds subject to the mass condition.
* **Walsh family.** For `P = 2^k` and `S_a = {x : ⟨a,x⟩ odd}`, `a ∈ 𝔽₂^k`, the `2^k` heads `y_a` are normal with **all pairwise `d_b = 1/2`** (`|S_a△S_{a′}| = |S_{a⊕a′}| = P/2`).
* **Low cost.** With pairwise disjoint `Sᵢ` of density `δ/2` one gets `⌊2/δ⌋` normal heads with `d_b(yᵢ,yⱼ) = δ` for `i ≠ j`, all at distance exactly `δ/2` from the common centre `x = u` (take `zᵢ = x − yᵢ = −v|_{Sᵢ}`, `Dim = δ/2`).

*Finite certificates.* D2: Walsh sets for `k = 1…5`, all pairs: `2|S_a△S_{a′}| = 2^k`. D5: 200 random rational 3-point metrics of perimeter ≤ 2 (denominator 8) realized exactly by slice sets in `ℤ/16`.

**Remark 5.4 (the Phase 38 packing threshold is sharp).** Phase 38 (Thm 7.2) shows that an *open* `d_b`-ball of radius `< γ/2` contains at most one point of a `γ`-separated family. The last bullet shows that the *closed* ball of radius `γ/2` can contain `⌊2/γ⌋` of them (`γ = δ`), and the Walsh family shows `2^k` normal points at pairwise distance `1/2`. I make no claim about the minimal radius of a ball containing the Walsh family.

### 5.5 The cyclic-tiling barrier (NH-3)

The "digitwise group" heuristic of Phase 38 §7 suggests many pairwise complementary half-dimensional numbers. Real arithmetic is *carry* arithmetic, whose group at block length `q` is the **cyclic** group `ℤ/B`, `B = b^q`, not `(ℤ/b)^q`.

**Negative example (script C3).** Base 2, period 2, digit pairs `(x,0)`, `(0,c)`, `(e,e)`: the three sets `A₁={0,2}`, `A₂={0,1}`, `A₃={0,3} ⊂ ℤ/4`. The differences `A₁−A₂ = {0,3,2,1}` and `A₁−A₃ = {0,1,2,3}` tile `ℤ/4`, but `A₂−A₃ = {0,1,1,2}` does not: with `T = 1,2,3` periods the values `{z₂−z₃} mod 1` over all seeds take **fewer than `4^T` distinct values**, while `z₁−z₂`, `z₁−z₃` are injective. The digitwise "spread triple" is therefore **not** an example, and I withdraw the idea.

**Proposition 5.6 (tiling pairs give normal differences).** Let `B = b^q`, `A, A′ ⊆ [0,B−1]` with `|A| = |A′| = √B` and `A − A′` a complete residue system mod `B` (equivalently `A ⊕ (−A′) = ℤ/B`). Let `(ξₙ)` be normal over `A×A′`, and `z = Σ aₙB^{−n}`, `z′ = Σ a′ₙB^{−n}` with `ξₙ = (aₙ,a′ₙ)`. Then `Dim z = Dim z′ = 1/2` and `z − z′` is normal.
*Proof.* Lemma 2.3 in base `B` (`𝒜 = A×A′`, `|𝒜| = B`, `D = a − a′`, a bijection mod `B`); normality in base `B = b^q` equals normality in base `b` (EXT-7). The window entropy of `z` is `L log√B`. `∎` (Example: `A = {0,2}`, `A′ = {0,1}` in `ℤ/4` is the even/odd split.)

**Theorem 5.7 (cyclic-tiling barrier).** For every `B` there are **at most two** subsets of `ℤ/B` of size `√B` that are pairwise tiling in the sense of 5.6 (any three pairwise-tiling sets would be needed for three numbers with pairwise tiling differences).
*Paper proof.* `A ⊕ A′ = ℤ/B` iff `|A||A′| = B` and `A(ζ)A′(ζ) = 0` for every `B`-th root of unity `ζ ≠ 1` (DFT), i.e. for each `d | B`, `d > 1`, `Φ_d | A(x)` or `Φ_d | A′(x)` in `ℤ[x]`. Fix a prime `p | B`, `p^n ∥ B`, and let `S_p(A) = {s ≤ n : Φ_{p^s} | A}`. Since `Φ_{p^s}(1) = p` and the `Φ_{p^s}` are coprime monic, `p^{|S_p(A)|}` divides `A(1) = |A|`, so `v_p(|A|) ≥ |S_p(A)|`. Tiling gives `S_p(A) ∪ S_p(A′) = {1,…,n}` and `v_p|A| + v_p|A′| = n`, forcing `S_p(A) ⊔ S_p(A′) = {1,…,n}` with `|S_p(A)| = v_p|A|`. For three sets of size `√B`, `|S_p| = n/2 ≥ 1` for all three, and pairwise complementarity gives `S_p(A₂) = S_p(A₁)^c = S_p(A₃)`, contradicting `S_p(A₂) ⊔ S_p(A₃) = {1,…,n}`. `∎`
*Finite certificate (C4).* `ℤ/4`, `ℤ/9`, `ℤ/16`: all normalized `√B`-subsets containing `0` (3, 28, 455 sets), 2 / 9 / 128 tiling pairs, **no pairwise-tiling triple**; on every tiling edge the factors `Φ_{p^t}` are split exactly as in the proof.

**Scope of 5.7 (important).** It excludes three numbers with `Dim = 1/2` and pairwise normal differences **only through digit-set tilings** (i.i.d. base-`B` digit blocks and the injective-difference mechanism). It does **not** prove that another mechanism (non-injective but equidistributing, non-block, carry-dependent) cannot exist: Phase 38 Open (c) — a family of tails all of dimension `1/2` with pairwise normal differences — **stays Open**. The support-locked bound `⌊1/(1−r)⌋` of Phase 38 is thus *not* an artifact of the support-locked assumption alone: it persists for every digit-set model over any cyclic group.

---

## 6. G4 — Quotient geometry `(ℝ/𝒟_b, d_b)`

Throughout `d_b(x,y) = Dim(x−y)` (Phase 38 Prop 6.1).

**Theorem 6.1 (not totally bounded).** The Walsh family (Cor. 5.3) is an infinite sequence of finite `1/2`-separated sets of sizes `2^k`; hence `(ℝ/𝒟_b, d_b)` has no finite `ε`-net for `ε < 1/4`. *Paper proof* from Theorem 5.2 and Corollary 5.3 (+ Finite certificate D2).

**Theorem 6.2 (not separable).** There is a continuum-size family of normal numbers with pairwise `d_b = 1/2`; therefore `(ℝ/𝒟_b, d_b)` is **not separable** (this proves what Phase 38 §6 left without proof).
*Paper proof (generic-`v` lemma in outline).* For `α ∈ 2^ℕ` let `S_α = {n : ⟨α,bits(n)⟩ odd}`; `S_α△S_β = S_{α⊕β}`. Prefix discrepancy of `S_γ` is `≤ 2^{j_γ}` (first support index `j_γ`) and window patterns are `≤ 8L` (pairs of consecutive aligned blocks; D3 certifies both on random `γ`). Take `(u,v)` Lebesgue-generic and `Y_α = u + v|_{S_α}`. Upper bound `Dim(Y_α−Y_β) ≤ 1/2` is deterministic (mask complexity `o(L)`). Lower bound: by Lemma 5.1, the `v`-digits on `S_γ`-positions are recovered from `(out, mask pattern, κ)`, so it suffices that for a.e. `v`, *simultaneously for all `γ`*, the digits of `v` are uniform along every mask-pattern class; at scale `N` the classes depend on at most `log₂ N + L` bits of `γ`, i.e. on `≤ N` distinct sets, and Hoeffding with a union bound of size `N·2^L` is summable (Borel–Cantelli). Normality of every `Y_α` likewise holds for a.e. `(u,v)`. `∎` *The generic lemma is given in outline only; the finite-`P` statements (6.1, 5.2) are fully proved.*

### 6.3 Completeness: a reduction and a splice criterion

**Definition (uniform window profile, (U)).** A sequence `(a_k)` has *uniform profile* if there are `η_k → 0` and `L_k` with `sup_{j>k} f_{a_j−a_k}(L_k) ≤ η_k`, where `f(L) = limsup_N H^L_{[0,N)}/(L log b)`.

**Theorem 6.3 (splice theorem).** Let `(a_k)` be `d_b`-Cauchy with `Dim(a_j − a_k) ≤ ε_k` (`j > k`, `ε_k → 0`) and satisfy (U). Then there is a real `y` with `Dim(y − a_k) ≤ Cη_k + o_k(1)` for every `k`; in particular `a_k → y` in `d_b`. (Assume the spliced digit string does not end in `(b−1)^∞`, e.g. infinitely many blocks contain a digit `≠ b−1`.)
*Paper proof.* Since `f(L′) ≤ f(L) + L/L′`, we may replace `L_k` by `L′_k = L_k⌈1/η_k⌉` and assume `f_{a_j−a_k}(L′_k) ≤ 2η_k` for all `j > k`. Choose `N_1 < N_2 < …`, `N_{j+1} ≥ jN_j`, so large that for every `k < j` and every `M ≥ N_j`: `H^{L′_k}_{[0,M)}(a_j − a_k) ≤ (2η_k + η_k)L′_k log b`, and `N_j ≥ j²max_{k<j}L′_k`. Let `y` have digits `yₙ = (a_j)ₙ` for `N_j ≤ n < N_{j+1}`.
*Boundary lemma (script I, 3,000 cases).* Let `Dₙ = (a_j)ₙ − (a_k)ₙ`; borrow bits lie in `{−1,0}` and are *absorbed* at any `n` with `Dₙ ≠ 0` (`⌊(D+κ)/b⌋` is then independent of `κ ∈ {−1,0}`), while at `Dₙ = 0` the borrow is propagated. Hence the digits of `y − a_k` and of `a_j − a_k` coincide at all `n < m₀`, `m₀` the last index before the splice with `Dₙ ≠ 0`, and on `(m₀, N_{j+1})` both are constant `0` or `b−1`.
*Entropy estimate.* For a prefix `[0,N)`, `N ∈ [N_J, N_{J+1}]`, let `Q` be the window law of `y − a_k` and `Q°` the aggregate over blocks of the window laws of `a_j − a_k`. Starts within `L` of a splice carry mass `β ≤ JL/N`; windows inside the constant runs are `0^L` or `(b−1)^L` in both laws, and merging those two words costs `≤ log 2`; so `H(Q) ≤ H(Q°) + log 2 + βL log b + H_2(β)` (Fannes). Then `H(Q°) ≤ Σ_j w_j H(R_j) + H(w)` where `R_j` is the law over block `j`, `w_j` its weight; `H(w) ≤ log 3 + 1` because old blocks have total weight `≤ 1/J`. Concavity gives `w_jH(R_j) ≤ w_j (1−N_j/M_j)^{−1} H^L_{[0,M_j)}(a_j−a_k)` and `w_j ≤ (M_j−N_j)/N`, so `Σ_j w_jH(R_j) ≤ (1+1/k) max_j H^L_{[0,M_j)}(a_j−a_k)` — the partial last block gives exactly `H^L_{[0,N)}(a_J−a_k)` since `w_J = 1 − N_J/N`. Collect: `f_{y−a_k}(L′_k) ≤ (1+1/k)·3η_k + O(1/L′_k)`, and `Dim ≤ f(L)` for every `L`. `∎`
*Finite certificate (I).* 3,000 random `(b, a_k, a_j, a_{j′}, s)`: digits of `y−a_k` and `a_j−a_k` agree left of `m₀` and are constant `0/(b−1)` runs right of it.

**Proposition 6.4 ((U) is not invariant under 𝒟_b).** Let `a_j` be rational with period `P_j → ∞` whose digits form a de Bruijn-like word of order `log_b P_j`: `Dim(a_j−a_k) = 0` but `f_{a_j−a_k}(L) = 1` for `L ≤ log_b P_j − O(1)`; (U) fails. Yet the sequence is `d_b`-constant (all `a_j ≡ 0` in the quotient) and converges. **Consequently completeness of `(ℝ/𝒟_b, d_b)` is equivalent to:** *every `d_b`-Cauchy sequence has a subsequence admitting 𝒟_b-adjusted representatives `a_j + e_j` (`e_j ∈ 𝒟_b`) with uniform profile.* (Sufficiency is Theorem 6.3; necessity is *not* claimed.)
* Besicovitch-controlled increments satisfy (U) automatically: if the digit strings of `a_j, a_k` differ in upper density `≤ ρ_k`, then for **every** `L` the window entropy is `≤ L[H₂(ρ_k)+ρ_k log(2b−2)] + log 2` (Phase 38 Prop 6.5), so `η_k ≈ [H₂(ρ_k)+ρ_k log(2b−2)]/log b`: the known Besicovitch-completeness is the special case.
* **Completeness itself: Open.** I found no Cauchy sequence without a limit and no proof of completeness; the exact missing statement is the uniform-representative question above.

**Proposition 6.5 (distance to the normal class; closures).**
1. For every `x`: `d_b(x, 𝒩_b) = inf_{y normal} Dim(x−y) ≥ 1 − dim x` (Phase 38 Thm 4.1 with `y` normal).
2. Equality holds for periodic digit-slices: `x = ũ|_S` (`ũ` normal, `S ⊆ ℤ/P` of density `δ`) has `dim x = Dim x = δ`; with `(ũ,w)` jointly normal, `y = ũ|_S + w|_{S^c}` is the interleaving of two independent normal digit streams, hence normal (Lemma 2.3), and `y−x = w|_{S^c}` has `Dim = 1−δ`. So `d_b(x,𝒩_b) = 1 − δ`.
3. `𝒩_b` is `d_b`-closed (Phase 38 Prop 6.6), so the `d_b`-closure of any family of proved-normal numbers (slice heads, Walsh families, template families) lies in `𝒩_b`: a `d_b`-limit of certified heads is **normal**, whereas their Euclidean closure is all of `ℝ`. Combined with Theorem 6.3, a `d_b`-Cauchy sequence of proved normal heads with uniform profile has a normal limit.

*Proof.* (1) from Phase 38 Thm 4.1; (2) as stated; (3) from closedness. `∎`

**Proposition 6.6 (deterministic multipliers; consistent with Phase 38 §3.3).** Let `M_b := {λ ∈ ℝ : λ𝒟_b ⊆ 𝒟_b}`. Then (i) `M_b` is a **subring** of ℝ; (ii) `M_b ⊇ ℚ`; (iii) `M_b ⊆ 𝒟_b` (take `x = 1`); (iv) for `λ ∈ M_b`, `λ` acts on `𝒟_b` but **not** necessarily continuously on `ℝ/𝒟_b` (irrational scaling is not defined on the quotient, Phase 38 Prop 6.2(ii)); (v) by Bergelson–Downarowicz (binary) `𝒟_2 ⊄ M_2`: there are deterministic `λ, x` with `λx` normal, so `M_2 ⊊ 𝒟_2`, in accordance with §3.3. **Whether `M_b ≠ ℚ` is Open.** *Proof.* (i): `(λ+μ)𝒟 ⊆ λ𝒟+μ𝒟 ⊆ 𝒟` (additivity of `𝒟_b`) and `(λμ)𝒟 = λ(μ𝒟) ⊆ 𝒟`; (ii) EXT-3; (iii) `1 ∈ 𝒟_b`; (v) is the cited external input. `∎`

---

## 7. H1, H2, H4, H5 — Rational-coefficient entropy transfer

Throughout `z = Σ_{m≥1} c_m b^{−m}`, `|c_m| ≤ C`. Phase 38 Theorem 8.1 treats **integer** `c_m` (and, by Lemma 2.4 there, a fixed denominator lattice `D^{-1}ℤ`). BA-86 shows that a fixed denominator lattice cannot carry the CR-07 tail. I ask what survives beyond a fixed lattice, without circularity.

**Theorem 7.1 (phase formula; RT-1).** Put `s_n = Σ_{j≥1} c_{n+j}b^{−j}` and the **past phase** `θ_n := {Σ_{m≤n} c_m b^{n−m}}` (so `{bⁿz} = {θ_n + s_n}`). Fix `K₀` with `(1 + C/(b−1)) b^{−K₀} < 1/2`, and set `Θ_n^L := ⌊b^{L+K₀}θ_n⌋`, `w_n := (c_{n+1},…,c_{n+L+K₀})` (an arbitrary real vector). Then the integer `I_n := ⌊b^L(θ_n+s_n)⌋` satisfies `|I_n − I^*(w_n,Θ_n^L)| ≤ 1` with `I^* = ⌊b^L(Θ_n^L b^{−(L+K₀)} + Σ_{j≤L+K₀} c_{n+j}b^{−j})⌋`, and the `L`-window of `z` at `n` is `I_n mod b^L`. Hence for every `W`
```math
H^L_W(z) \;\le\; H_W\big(w_n, \Theta^L_n\big) + \log 3 \;\le\; H_W(w_n) + H_W(\Theta^L_n) + \log 3 .
```
Conversely, `Θ^L_n` is determined, up to a bounded number of candidates, by the `z`-window and the `c`-window of length `L+K₁`, so `H_W(Θ_n^L) ≤ H_W(z\text{-window}) + H_W(c\text{-window}) + O(1)`.
Define `ĥ(c) = lim_L limsup_N H_{[0,N)}(c\text{-windows of length } L)/(L log b)` (entropy of the empirical law of windows of the *real-valued* sequence `c`) and the **phase rate** `Ψ(c) = lim_L limsup_N H_{[0,N)}(Θ_n^L)/(L log b)`. Then
```math
\mathrm{Dim}\,z \le \hat h(c)+\Psi(c),\qquad \Psi(c) \le \mathrm{Dim}\,z + \hat h(c),\qquad\text{so}\qquad |\mathrm{Dim}\,z - \Psi(c)| \le \hat h(c).
```
In particular, **if `ĥ(c) = 0` then `Dim z = Ψ(c)`**, and `Ψ(c)` depends only on the *finite rational partial sums* `Σ_{m≤n} c_m b^{n−m}` modulo 1 (their `(L+K₀)`-digit tops).
*Paper proof.* `b^nz = b^nP_n + s_n` with `P_n = Σ_{m≤n}c_mb^{−m}` and `b^nP_n ≡ θ_n (mod 1)`. Write `s_n = Σ_{j≤L+K₀}c_{n+j}b^{−j} + t` with `|t| ≤ Cb^{−(L+K₀)}/(b−1)` and `θ_n = (Θ_n^L + ϑ)b^{−(L+K₀)}`, `ϑ ∈ [0,1)`. Then `b^L(θ_n+s_n) = b^L(known part) + ϑb^{−K₀} + b^Lt`, an error of absolute value `< 1/2`; so `⌊·⌋` takes at most 3 values (`I^* − 1, I^*, I^*+1`). The digits of `{x}` are `⌊b^Lx⌋ mod b^L` for every real `x`. The entropy bound is `H(f(X)) ≤ H(X) + log 3`. The converse: `θ_n = {bⁿz − s_n}`, and `{bⁿz}`, `s_n` are known to precision `b^{−(L+K₀+2)}` from windows of length `L+K₀+K₁`. Normalize and let `L → ∞`. `∎`
*Finite certificate (H1).* 2,160 exact `(b, L, n)` cases with random rational coefficients (`b ∈ {2,3}`, denominators in `{1,2,3,5,7,11,12,13}`, `|c| ≤ 3`): the true integer `I_n` and `I^*` differ by at most 1.

**Corollary 7.2 (fixed lattices).** If `c_m ∈ Q^{−1}ℤ`, then `θ_n ∈ Q^{−1}ℤ/ℤ` takes `≤ Q` values, so `Ψ = 0` and `Dim z ≤ ĥ(c)` — Phase 38 Thm 8.1 and the denominator-lattice case, now via a single formula.

**Theorem 7.3 (b-adic delay lattices; RT-2 — beyond fixed lattices).** Let `c_m = a_m/(D b^{k_m})` with `a_m ∈ ℤ`, `|a_m| ≤ A`, `D ≥ 1` fixed, delays `k_m ≥ 0` arbitrary (denominators `D b^{k_m}` **unbounded**), and suppose each `p` is hit by at most `μ` indices `m` with `m + k_m = p`. Then `z = D^{−1} Σ_p c′_p b^{−p}` with `c′_p = Σ_{m+k_m=p} a_m`, `|c′_p| ≤ μA`, and
```math
\mathrm{Dim}\, z \;\le\; \hat h(c'),
```
where `ĥ(c′)` is the block-entropy rate of the bounded integer sequence `c′`, normalized by `log b` as in Theorem 7.1.
Examples with `ĥ(c′) = 0`: delays `k_m = ⌊√m⌋` with `a_m` Sturmian/automatic/periodic; `k_m` a Beatty sequence. These are genuinely non-lattice series; the BA-86 obstruction does not apply because the prime denominators `p ∤ bD` are absent.
*Proof.* Re-indexing gives the identity; Phase 38 Thm 8.1 and Lemma 2.4 (division by `D`). `∎`
*Finite certificate (H2, H3).* H2: 100 exact re-indexing identities (`b ∈ {2,3,10}`, `D = 7`, random delays and numerators). H3: the finite-window inequality `E(z) ≤ (2C+1)^N E(c)` for bounded integer series, 360 cases.

**Example 7.4 (bounded numerators are essential; every real is a rational-coefficient series).** Every `x ∈ (0,1)` equals `Σ_k r_k b^{−m_k}` with `m_k = k²` and `r_k = Σ_{j≤m_{k+1}−m_k} x_{m_k+j}b^{−j} ∈ b^{−(m_{k+1}−m_k)}ℤ`, `|r_k| < 1`: a **density-zero support**, bounded rational coefficients with unbounded b-adic denominators, and arbitrary `Dim x` (e.g. normal). So support density, boundedness of `|c_m|` and b-adic denominators alone give no entropy bound; the bounded-numerator hypothesis of Theorem 7.3 is exactly what is missing here.

**Proposition 7.5 (weighted representative budgets, Σ√π; RT-3).** For any probability law `π` on a countable set `H(π) ≤ 2 log Σ_g √π_g` (Rényi order ½ dominates Shannon). If a set `G` of "representatives" carries mass `π(G) ≥ 1 − ε` and the alphabet has `≤ b^L` words, then
```math
H(\pi) \le H_2(\varepsilon) + 2\log\sum_{g\in G}\sqrt{\pi_g} + \varepsilon L\log b + \log\tfrac{1}{1-\varepsilon}.
```
Consequently, if the `L`-window law of `z` admits representative sets `G_L` with `Σ_{g∈G_L}√π_g ≤ b^{κL/2}` and `π(G_L^c) → 0`, then `Dim z ≤ κ`. The same quantity `Σ√π_g` controls the weighted translation/discrepancy bound of Phase 37 (K1), so a representative budget bounds *both* discrepancy and entropy.
*Proof.* Jensen: `H = 2E[log π^{−1/2}] ≤ 2 log E[π^{−1/2}] = 2 log Σ√π`. The rest is the grouping identity `H(π) ≤ H₂(ε) + (1−ε)H(π|G) + εH(π|G^c)` with `π|_G = π/π(G)`. `∎`
*Finite certificate (H4).* 300 count vectors (perfect-square counts so that `√n` is exact): `exp(NH) ≤ (S²/N)^N`, `S = Σ√n_g`, as exact integer inequalities.

**Barrier 7.6 (CR-07 coefficients).** For `c_n = 1/n` (the coefficient pattern of a chronological CR-07 tail, after any fixed mask of density one) all `L`-windows of `c` are pairwise distinct, so `H^L_{[0,N)}(c) = log N → ∞`: `ĥ(c) = ∞` and every bound of the type `Dim z ≤ ĥ(c)` is **vacuous** for CR-07 tails. (Script H5: `N = 200, 1000`, `L ≤ 3`, `N` distinct windows each.) Quantizing the coefficients does not help: the truncation error `Σ(c_m − ĉ_m)b^{−m}` is a number `b^{−P}e′` with `Dim e′` unrestricted (the same problem one scale lower). The phase formula shows the entropy must sit in `Ψ(c)`, i.e. in the top digits of `{Σ_{m≤n}2^{n−m}/m}`, whose reduced denominators have `log ≈ n` (BA-86); I could not bound `Ψ` there. **No `Dim_FS < 1` bound for a CR-07 tail follows from this section.**

---

## 8. H4, H5 — Collective cancellation and information deficit

**Theorem 8.1 (deficit theorem; CC-1).** Let `w₁,…,w_k` be reals and `M ∈ ℚ^{ρ×k}` of rank `ρ` with `Mw = R ∈ ℝ^ρ`. Then
```math
\mathrm{Dim}_J(w) \;\le\; k - \rho + \mathrm{Dim}_J(R)\;\le\; k-\rho+\sum_j \mathrm{Dim}\,R_j .
```
So the **joint deficit** `k − Dim_J(w) ≥ ρ − Dim_J(R)`; for a rational right side (`R ∈ ℚ^ρ`) it is `≥ ρ`.
*Paper proof.* Pick `ρ` columns `S` with `det M_S ≠ 0`; then `w_S = M_S^{−1}(R − M_{S^c}w_{S^c})`. Clear denominators with an integer `Δ`: each coordinate of `Δw_S` is an integer combination of `R` and `w_{S^c}`, so by Lemma 2.1 its window is a function of their joint window and bounded carries, and `w_S` follows from `Δw_S` by long division (Phase 38 Lemma 2.4, `Δ` states). Hence `H^L(w) ≤ H^L(w_{S^c}) + H^L(R) + O(1)`; normalize. `∎`

**Corollary 8.2 (proper sub-sums vs joint normality).** Let `w₁,…,w_k` satisfy a rational relation `Σ λᵢwᵢ = r_0 ∈ ℚ`, all `λᵢ ≠ 0` (a circuit if no proper subrelation). Then:
1. the full tuple is **never** jointly normal: `Dim_J ≤ k−1` (Lemma 2.4 gives the same via the non-normal combination `0`);
2. a proper sub-sum `Σ_{i∈T}λᵢwᵢ = r_0 − Σ_{i∉T}λᵢwᵢ` is normal iff the complementary sub-sum is (EXT-3), so "every nonempty proper sub-sum is normal" is a statement about subsets up to complement;
3. if every `(k−1)`-subtuple is jointly normal (e.g. the generators of Phase 38 Ex. 9.2, SY-08), then every proper sub-sum with nonzero rational coefficients is normal (Lemma 2.4) **and** `Dim_J = k−1` exactly. Thus *proper-subsum normality never upgrades to joint normality of the full tuple*, and the deficit is exactly `1`, the minimum allowed by 8.1.

*Finite certificate (G).* The circuit `(g₁, g₂, −(g₁+g₂))`, `b = 2`, all `2^{14}` seed pairs, `L = 3`, all starts: the joint support has **192** windows `= 3·b^{2L}` and `< b^{3L} = 512` (Lemma 2.1 with `c = (1,1,1)`, carry in `[0,2]`).

**Proposition 8.3 (multi-axis identity; CC-2).** Let `p₁,…,p_s` be distinct primes, `m` coprime to all `pᵢ`, `Q_m(q) := Σ_{j∈ℕ^s} q^{m p^j}/(m p^j)` (with `p^j = ∏ pᵢ^{jᵢ}`), `p_J = ∏_{i∈J}pᵢ`. Then as formal power series, and numerically for `|q|<1`,
```math
\sum_{J\subseteq[s]} (-1)^{|J|}\,\frac{Q_m(q^{p_J})}{p_J} \;=\; \frac{q^m}{m}.
```
*Paper proof.* The coefficient of `qⁿ` in `Q_m(q^e)/e` is `1/n` if `n = e·m·p^j` for some `j ∈ ℕ^s` and `0` otherwise. For `n = m·∏pᵢ^{kᵢ}`, `n` occurs in the `J`-term iff `J ⊆ K := {i : kᵢ ≥ 1}`, so the sum is `(1/n)Σ_{J⊆K}(−1)^{|J|} = (1/n)[K = ∅]`, i.e. `1/m` at `n = m` and `0` elsewhere. Absolute convergence for `|q|<1` justifies the rearrangement. `∎`
*Finite certificate (J).* Coefficient identity through degree 400 for the axis sets `{3}, {3,5}, {3,5,7}, {2,3}, {3,5,11}` and all `m ≤ 8` coprime to the axes (9,200 coefficients).
Specializing `s = 1`, `p = 3`, `q = 1/2` recovers the shift identity `P_m(q) − P_m(q³)/3 = q^m/m` behind Phase 38's circuit `A+B+C = 5/8`.
**Conditional consequence.** For `q = 1/b′` the right side is rational, so the `2^s` components `w_J := Q_m(q^{p_J})/p_J` satisfy one rational relation. *If* the proper subtuples of `(w_J)` are jointly normal then (8.2(3)) all proper sub-sums are normal and `Dim_J = 2^s − 1`. **The normality of the new components (`s ≥ 2`, or axis ≠ 3, or base ≠ 2) is not established here; the registry certifies only the `s = 1`, axis 3, base-2 family.** Functional equations such as `Li₂(x) + Li₂(1−x) = π²/6 − ln x ln(1−x)` and mixed polylog orders `P^{(k)}_m(q) − 3^{−k}P^{(k)}_m(q³) = q^m/m^k` give one rational relation *per order* (hence rank = number of orders under 8.1) but the reflection/Landen type equations involve products (`ln²2`) and are **not** rational-linear relations among tracked generators, so 8.1 gives no deficit from them.

**Proposition 8.4 (partial-deficit consequences for tails; H5).** If the head differences `(yᵢ − y₁)_{i≥2}` have joint deficit `δ` (`Dim_J = m−1−δ`), Theorem 4.1 gives `Σ_{i≤m}(1−Dim zᵢ) ≤ 1+δ`. If the heads themselves satisfy a rational relation `Σ λᵢyᵢ = r_0` with `Σλᵢ = 0`, then the tails satisfy `Σλᵢzᵢ = −r_0 ∈ ℚ`, a Level-2 relation: the tail tuple has joint deficit `≥ 1` by 8.1, i.e. `Dim_J(z_{supp λ}) ≤ |supp λ| − 1`, and tails can still individually be normal. **The partial deficit of the CR-07 block differences is unknown** (it is the joint-normality question for consecutive blocks), so no CR-07 consequence follows.

---

## 9. Barriers, weakest remaining gaps, Wave II targets

**Barriers (this note).**
* **B-G1.** Joint uniformity of `Ay` is a hypothesis about numbers; independent rows, normal heads, even all small-height combinations are insufficient (Ex. 3.5b).
* **B-G2.** Cyclic-tiling barrier (Thm 5.7): digit-set mechanism yields ≤ 2 pairwise-complementary half-dimensional numbers, for every base.
* **B-Q.** Completeness reduces to the uniform-representative question (Prop 6.4); the `d_b`-geometry is wild (not totally bounded, not separable).
* **B-H.** Coefficient-entropy bounds are vacuous for `1/n` coefficients; unbounded b-adic denominators with unbounded numerators represent every real (Ex. 7.4); the only hypothesis-free information is the phase rate `Ψ`, which for CR-07 is uncontrolled.
* **B-C.** The multi-axis identity is exact, but each new component's normality is a missing input.

**Weakest remaining gaps (all Open).**
1. Completeness of `(ℝ/𝒟_b, d_b)`; the 𝒟_b-adjusted uniform-profile question.
2. Whether non-tiling mechanisms give three or more numbers with `Dim = 1/2` and pairwise normal differences (Phase 38 Open (c)).
3. Irrational equality profiles (Thm 4.4) and `A` that are not `b`-regular.
4. `M_b ≠ ℚ`?
5. Any `Ψ`-bound (equivalently a `Dim < 1` bound) for a CR-07 tail.
6. The generic-`v` lemma behind non-separability is only outlined.
7. Normality of multi-axis components; joint deficit of CR-07 consecutive blocks.

**Wave II Lean candidates (priority order).** (1) `carry_step_mem` and the integer-linear digit recursion (layer 1 of §4.6); (2) the abstract `r`-row entropy-rank lemma over an abstract joint-information functional, generalizing `separated_heads_tail_cost`; (3) the Hall/greedy corollaries over `Matroid`; (4) the cyclotomic tiling lemma `Φ_{p^s}(1) = p` ⇒ `≤ 2` complementary sets (pure algebra); (5) the splice boundary lemma (borrow absorption, a finite combinatorial statement).

---

## 10. Verification and reproducibility

`python -B scripts/phase39_entropy_rank_sonnet.py` (≈ 11 s, stdlib only) prints per-section results and `SUMMARY: 283992 [exact] + 0 [finite] + 300 [encl] checks passed; zero floats; exit 0`. Section map: **0** AST audit; **A** carry lemma (ER-1, 42,966 + 400 cases); **B** exponentiated entropy-rank inequality (ER-2, 960 cases); **C** independence ≠ joint uniformity, base-5 witness, base-2 digitwise-triple *failure*, tiling barrier in `ℤ/4, ℤ/9, ℤ/16` with cyclotomic structure (ER-4, NH-3); **D** recovery lemma, Walsh family, non-periodic masks, normality bijection, cut decomposition (NH-1, NH-2, QG-1); **E** Hall/contrapolymatroid, left-kernel dimension, supermodularity, greedy (ER-5, ER-6); **F** sharpness and the periodic position-class model (ER-8); **G** circuit deficit (CC-1); **H** phase formula, delay lattices, entropy chain, Rényi budget, `1/n` window distinctness (RT-1…RT-3); **I** splice boundary lemma (QG-2); **J** multi-axis identity (CC-2). The script certifies finite lemmas only; **no asymptotic statement, no dimension, no entropy rate and no normality of any real is certified numerically.** The Hail gate was not re-run.

*Evidence summary.* **Paper proof:** all numbered results. **Finite certificate:** carry sweeps, exponentiated inequalities, bijections of window maps, tiling enumerations, matroid/Hall checks, boundary lemma, identities. **External input:** EXT-1…EXT-8; Deza–Laurent (4-point metrics ℓ¹); Bergelson–Downarowicz (binary product/square). **Conditional:** normality of multi-axis components; applicability of anything to CR-07. **Open:** §9.
*Cross-model review is not independent human peer review.*
