# The exact descriptive complexity of the discrepancy classes: *D*⁺ < 1 and *D*⁻ > 0 are Σ⁰₂-complete, membership in *K*₂ is Π⁰₃-complete, and the discrepancy limits are not limit-computable even under a two-value promise

**Assignment `W1-W2-Wildcard-Sonnet` (Phase 45, Campaign VIII, Track W, Protected Wildcard #2, `claude-sonnet-5-5`, `high`).** Deliverables: this note and [`scripts/phase45_wildcard_sonnet.py`](../../scripts/phase45_wildcard_sonnet.py) (exact integers and `Fraction` only; an embedded AST audit rejects float and complex literals, true division and `math` imports; 2,429 exact checks, about 2 s; replay with `python -B scripts/phase45_wildcard_sonnet.py`). No other file is touched: no registry entry, no benchmark status, no Lean file.

**Epistemic status.** Everything below is a `Paper proof`, except where a named `External input` is invoked (Wadge-completeness of two standard sets; enumeration facts from computability theory) and the `Finite certificate` items listed in §7. **Cross-provider AI review is not independent human peer review**, and nothing here has been reviewed by anyone. Priority against the literature is *not* established: I did not find these statements in the repository (the closest are AC-11 and GF-49, compared in §6), but I have not searched the descriptive-set-theory or normal-number literature beyond recalling Ki–Linton (1994). Treat every "new" below as "not found in the repository".

## 0. Why this theme (and what I discarded)

I first explored exact limit measures of automatic constants. The Thue–Morse orbit measure has `D_∞(τ; 2) = max G − min G ≈ 0.350184` with `G(x) = ν[0,x) − x`, and I found numerically (word frequencies by the halving recursion, branch-and-bound over dyadic cylinders) that the maximiser of `G` is the shifted constant `0.t₁t₂t₃…`. Both facts are already in the repository (GF-279: `D_∞(τ₂;2) = Y₂ ∈ [0.350183865439, 0.350183865440]`), so I **discard that line as a rediscovery** and record only that my independent computation agrees with GF-279 to the digits I computed (`0.3501838…`; the maximiser observation is mine and unproved here, and is not claimed).

The theme below is orthogonal: not *which number* a constant's discrepancy is, but *how hard it is to decide*, in the exact sense of the Borel and arithmetical hierarchies, whether a digit sequence lies in the classes the four objectives care about.

## 1. Setting and statements

Work in base 2 on Cantor space `2^ω` (digit sequences `x = x₁x₂…`, product topology). The orbit points are `yₙ(x) = Σ_{k≥1} x_{n+k} 2^{-k}`, `n ≥ 0`, and for a finite multiset `P` of `[0,1]`

```math
D(P) = \sup_{0 \le u < v \le 1} \Bigl| \tfrac{\#(P \cap [u,v))}{|P|} - (v - u) \Bigr|, \qquad D_N(x) = D(\{y_0, \dots, y_{N-1}\}).
```

Put `D⁺ = limsup D_N`, `D⁻ = liminf D_N`, and `K = {x : D_N(x) → 1}` (the numerical translation kernel `K₂`). Classes are the usual Borel classes: `Σ⁰₂` = countable unions of closed sets (`F_σ`), `Π⁰₂` = countable intersections of open sets (`G_δ`), `Π⁰₃` = countable intersections of `Σ⁰₂` sets, `Σ⁰₃` = their complements. *Complete* means: every set of the class continuously (Wadge) reduces to it.

**Theorem A (upper bounds).** Each map `x ↦ D_N(x)` is continuous on `2^ω`. Consequently

- `{D⁺ < 1}` and `{D⁻ > 0}` are `Σ⁰₂`;
- `{D⁺ = 1}` and `{D⁻ = 0}` are `Π⁰₂`;
- `K = {D_N → 1}` is `Π⁰₃`, and `{x : D⁻ < 1} = 2^ω ∖ K` is `Σ⁰₃`.

(`{D_N → 0}`, the normal numbers, is `Π⁰₃` by the same argument; that it is `Π⁰₃`-complete is Ki–Linton's theorem, an `External input`.)

**Theorem B (Σ⁰₂-hardness).** There are continuous maps `f₁, f₂ : 2^ω → 2^ω`, computable, with image in non-eventually-constant sequences, such that for `z ∈ 2^ω` with *finitely many 1s* (`z ∈ Fin`):

| | `z ∈ Fin` | `z ∉ Fin` |
|---|---|---|
| `x = f₁(z)` | `D_N(x) → 2/3`, so `D⁺ = 2/3 < 1` | `D⁺(x) = 1` |
| `x = f₂(z)` | `D_N(x) → 2/3`, so `D⁻ = 2/3 > 0` | `D⁻(x) = 0` |

Since `Fin` is `Σ⁰₂`-complete (`External input`: Kechris, *Classical Descriptive Set Theory*, 23.A), **`{D⁺ < 1}` and `{D⁻ > 0}` are `Σ⁰₂`-complete**; in particular neither is `Π⁰₂`, so neither is a `G_δ`, while their complements `{D⁺ = 1}` and `{D⁻ = 0}` are `Π⁰₂`-complete. Moreover `{D⁺ < c}` is `Σ⁰₂`-hard for every `c ∈ (2/3, 1]` (same `f₁`).

**Theorem C (Π⁰₃-completeness of the kernel).** There is a continuous computable `f₃ : 2^{ℕ≥1 × ℕ≥1} → 2^ω` such that for `z = (z(m,n))`:

```math
\text{every row } z(m,\cdot) \text{ has finitely many 1s} \iff f_3(z) \in K, \qquad \text{otherwise } D^-(f_3(z)) \le 1 - 2^{-m-2} < 1 \text{ for a row } m \text{ with infinitely many 1s.}
```

Since `C₃ = {z : ∀m ∀^∞n z(m,n) = 0}` is `Π⁰₃`-complete (Kechris 23.A), **`K = K₂` is `Π⁰₃`-complete**; equivalently `{D⁻ < 1}` is `Σ⁰₃`-complete.

**Corollary D (effective form; the certifiability boundary).** Let `x_e` be the real named by a total computable digit oracle `φ_e`. Then, on total indices,

1. `{e : D⁺(x_e) < 1}` and `{e : D⁻(x_e) > 0}` are `Σ⁰₂`-complete, and `{e : x_e ∈ K}` is `Π⁰₃`-complete.
2. **Not limit-computable under a two-value promise.** There is no computable `g(e, s)` with `lim_s g(e,s) = D⁺(x_e)` for all `e` in the computable family `{e : D⁺(x_e) ∈ {2/3, 1}}`; likewise none for `D⁻` on `{e : D⁻(x_e) ∈ {0, 2/3}}`.
3. `{e : x_e ∈ K}` is not `Σ⁰₃` (so not recognisable by any "exists a stage, for all later stages, there is a finite witness" certificate scheme, and in particular neither c.e. nor co-c.e.).

**Corollary E (category; folklore-style, not claimed new).** `{D⁺ = 1}` and `{D⁻ = 0}` are comeager; `{D⁺ < 1}`, `{D⁻ > 0}`, `K` and the normal numbers are meagre.

## 2. Lemmas

**Lemma 1 (Lipschitz).** If `P = (p_i)` and `P' = (p'_i)` are `N`-point multisets with `|p_i − p'_i| ≤ δ`, then `|D(P) − D(P')| ≤ 2δ`.

*Proof.* Fix `I = [u,v)` and set `I⁺ = [u−δ, v+δ) ∩ [0,1]`, `I⁻ = [u+δ, v−δ)` (empty if `v − u ≤ 2δ`). Every `p_i ∈ I` has `p'_i ∈ I⁺`, so `μ_P(I) ≤ μ_{P'}(I⁺)`, and `λ(I⁺) ≤ λ(I) + 2δ`; hence `μ_P(I) − λ(I) ≤ μ_{P'}(I⁺) − λ(I⁺) + 2δ ≤ D(P') + 2δ`. Every `p'_i ∈ I⁻` has `p_i ∈ I`, so `μ_P(I) ≥ μ_{P'}(I⁻)` and `λ(I) ≤ λ(I⁻) + 2δ`; hence `λ(I) − μ_P(I) ≤ λ(I⁻) − μ_{P'}(I⁻) + 2δ ≤ D(P') + 2δ` (if `I⁻` is empty, `λ(I) − μ_P(I) ≤ 2δ`). Exchange `P, P'`. ∎

**Lemma 2 (continuity, convexity, trivial bound).** (a) `x ↦ yₙ(x)` is continuous (if `x, x'` agree on the first `n+k` digits then `|yₙ − y'ₙ| ≤ 2^{-k}`), so by Lemma 1 `D_N` is continuous. (b) For probability measures `μ = Σ pᵢ μᵢ`, `D(μ) ≤ Σ pᵢ D(μᵢ)`, where `D(μ) = sup_I |μ(I) − λ(I)| ≤ 1`. (c) For every `j ≥ 1`, `D(P) ≥ #{p ∈ P : p < 2^{-j}}/|P| − 2^{-j}` (take `I = [0, 2^{-j})`). (d) If `x, x'` differ only in the first `s` digits, then `|D_N(x) − D_N(x')| ≤ s/N`. (Only `s` points differ, so `|μ(I) − μ'(I)| ≤ s/N` for each `I`.) ∎

**Lemma 3 (de Bruijn blocks).** Let `w` be a cyclic binary de Bruijn word of order `r` (length `2^r`, each `r`-word occurring exactly once cyclically). Let `B = wᵠ · w[0..r−2]` (`q` copies, then the first `r−1` letters), of length `q·2^r + r − 1`. If `B` occupies digit positions `P+1, …, P+|B|`, then the `M = q·2^r` orbit points `y_P, …, y_{P+M−1}` have `r`-digit prefixes in which every `r`-word occurs exactly `q` times, whatever follows `B`, and `D({y_P, …, y_{P+M−1}}) ≤ 2^{1−r}`.

*Proof.* Position `P+u` (`0 ≤ u < M`) reads the cyclic window of `w` starting at `u mod 2^r`; all `2^r` windows occur, each `q` times. So each level-`r` dyadic interval contains exactly `q` of the `M` points. An interval `[u,v)` contains `c` of the `2^r` dyadic intervals fully and meets at most 2 more, so `c/2^r ≤ μ([u,v)) ≤ (c+2)/2^r` and `c/2^r ≤ λ ≤ (c+2)/2^r`; hence `|μ − λ| ≤ 2^{1−r}`. ∎

**Lemma 4 (the period-two tail).** For `x = (01)^∞`, `{yₙ} = {1/3, 2/3}` alternately and `D_N(x) → 2/3`; for `x` with a finite prefix `w` of length `s` followed by `(01)^∞`, `|D_N(x) − 2/3| ≤ (s+1)/N`.

*Proof.* The measure `½δ_{1/3} + ½δ_{2/3}` has `D = 2/3` (`I = [1/3, 2/3+ε)` gives `1 − 1/3`; no interval does better, since each gap has length `1/3` and the full-mass interval has length `≥ 1/3`). For odd `N` the multiplicities differ by 1, contributing `≤ 1/N`. Lemma 2(d) handles the prefix, after replacing `x` by the purely periodic `x'` that agrees with `x` beyond position `s` (`x' = (01)^∞` or `(10)^∞`, which differs from `x` in the first `s` digits). ∎

## 3. Proof of Theorem A

By Lemma 2(a) each `{D_N ≤ 1−ε}` and `{D_N ≥ ε}` is closed. Then

```math
\{D^+ < 1\} = \bigcup_{i \ge 1} \bigcup_{N_0} \bigcap_{N \ge N_0} \{D_N \le 1 - \tfrac1i\}, \qquad \{D^- > 0\} = \bigcup_{i \ge 1} \bigcup_{N_0} \bigcap_{N \ge N_0} \{D_N \ge \tfrac1i\},
```

both countable unions of closed sets, `Σ⁰₂`. Also `K = ⋂_i ⋃_{N₀} ⋂_{N≥N₀} {D_N ≥ 1 − 1/i}`, which is `Π⁰₃`. Complements give the `Π⁰₂` and `Σ⁰₃` statements. ∎

## 4. Proof of Theorem B

**Reduction `f₁`.** Let `z ∈ 2^ω`. Define blocks `U_k` recursively, with `L_k = |U₁⋯U_k|`, `L₀ = 0`:

```math
U_k = 01 \ (z_k = 0), \qquad U_k = 0^{m_k}\,1 \ (z_k = 1), \quad m_k = k\,(L_{k-1} + 1),
```

and `f₁(z) = U₁U₂U₃⋯`. A prefix of `z` of length `k` determines `U₁⋯U_k`, so `f₁` is continuous; it is computable; every block contains a `0` and a `1`, so the image is non-eventually-constant (non-dyadic). Also `L_k ≥ 2k`.

*(i) `z ∈ Fin`.* Then `f₁(z)` is a finite prefix followed by `(01)^∞`, so `D_N → 2/3` (Lemma 4), `D⁺ = 2/3 < 1`.

*(ii) `z ∉ Fin`.* Take `k ≥ 2` with `z_k = 1`, `L = L_{k−1} ≥ 2k − 2`, and `N = L + m_k`. The digits `0^{m_k}` fill positions `L+1, …, L+m_k`, so each `n` with `L ≤ n ≤ L + m_k − k` has `yₙ < 2^{-k}`: at least `m_k − k` points. By Lemma 2(c)

```math
D_N \ge \frac{m_k - k}{N} - 2^{-k} = 1 - \frac{L + k}{(k+1)L + k} - 2^{-k} \ge 1 - \frac{2}{k+1} - 2^{-k},
```

using `(L+k)/((k+1)L+k) ≤ (1/(k+1))(1 + k/L) ≤ 2/(k+1)` for `L ≥ 2k − 2`. This holds for infinitely many `k`, so `D⁺ = 1`.

**Reduction `f₂`.** Same recursion with the block `U_k = 01` for `z_k = 0` and, for `z_k = 1`, `U_k = B_k · 1` where `B_k` is the Lemma 3 block with `r = k` and `q = max(1, ⌈k L_{k−1}/2^k⌉)`; `f₂(z) = U₁U₂⋯`.

*(i) `z ∈ Fin`:* again a finite prefix and then `(01)^∞`: `D⁻ = D⁺ = 2/3 > 0`.

*(ii) `z ∉ Fin`:* for `z_k = 1`, `L = L_{k−1}`, let `N = L + q 2^k`, so `q 2^k ≥ kL` and `L/N ≤ 1/(k+1)`. The `N` points are the `L` earlier points (any measure, `D ≤ 1`) and the `q2^k` block points of Lemma 3 (`D ≤ 2^{1−k}`). By Lemma 2(b)

```math
D_N \le \frac{L}{N}\cdot 1 + \frac{q 2^k}{N} \cdot 2^{1-k} \le \frac{1}{k+1} + 2^{1-k} \longrightarrow 0,
```

so `D⁻ = 0`.

**Threshold remark.** For `c ∈ (2/3, 1]`, `f₁(z) ∈ {D⁺ < c}` iff `z ∈ Fin`. ∎

## 5. Proof of Theorem C

**Enumeration.** Fix the diagonal bijection `t ↦ (m_t, n_t)` of `ℕ≥1` onto `ℕ≥1 × ℕ≥1` (stages run through the diagonals `m + n = 2, 3, …`; the script checks it is injective and surjective on 38 diagonals).

**Construction.** Given `z`, define stages `t = 1, 2, …` with `L₀ = 0`:

- filler `0^{φ_t}`, `φ_t = t(L_{t−1} + 1)`; put `P_t = L_{t−1} + φ_t`;
- if `z(m_t, n_t) = 1`: a burst `B_t` (Lemma 3 with `r = r_t = max(2, ⌊(log₂ P_t)/2⌋)`, i.e. `4^{r} ≤ P_t` when `P_t ≥ 16`, and `q_t = ⌈P_t / ((2^{m+1} − 1)2^{r})⌉`, where `m = m_t`), of length `b_t = q_t 2^{r} + r − 1`; if `z(m_t,n_t) = 0`, `B_t` is empty;
- the terminator `1`.

`f₃(z) = ` the concatenation. It is continuous and computable, and the image has infinitely many 0s and 1s. Note `L_t ≥ (t+1)L_{t−1} + t`, so `L_t ≥ t!`, `r_t → ∞`, and for `z(m_t,n_t) = 1`, using `q_t 2^r < P_t/(2^{m+1}−1) + 2^r`,

```math
\frac{b_t}{P_t} \le \frac{1}{2^{m+1}-1} + \frac{2^{r}+r}{P_t} \le \frac{1}{2^{m+1}-1} + \frac{2}{2^{r}}. \qquad (\ast)
```

**(ii) Some row `m` has infinitely many 1s ⇒ `f₃(z) ∉ K`.** For each of the infinitely many stages `t` with `m_t = m` and `z(m_t,n_t) = 1`, and `t` large enough that `r_t ≥ 2`, let `N = P_t + q_t2^r`. The first `P_t` points have `D ≤ 1`; the last `q_t 2^r` have `D ≤ 2^{1−r} ≤ 1/2` (Lemma 3, the block being followed by anything). The block fraction is `q2^r/N ≥ 1/2^{m+1}` (because `q2^r ≥ P_t/(2^{m+1}−1)`). By Lemma 2(b) `D_N ≤ 1 − (q2^r/N)(1 − 2^{1−r}) ≤ 1 − 2^{-m-2}`. So `D⁻ ≤ 1 − 2^{-m-2} < 1`.

**(i) Every row finite ⇒ `f₃(z) ∈ K`.** Fix `m₀ ≥ 0`. Only finitely many stages `t` have `z(m_t,n_t) = 1` and `m_t ≤ m₀` (finitely many rows, each finite). Choose `t₀` beyond all of them and with `r_t ≥ m₀ + 2` for `t ≥ t₀`. For `t ≥ t₀` with a burst we have `m_t ≥ m₀ + 1`, so `(∗)` gives `b_t ≤ 2^{-m₀} P_t` (`1/(2^{m₀+2}−1) ≤ 2^{-m₀-1}` and `2/2^r ≤ 2^{-m₀-1}`).

Let `N ∈ (L_{t−1}, L_t]` with `t > t₀`, and `j = t`. Call `n < N` *bad* if some digit among positions `n+1, …, n+j` is `1`. Every other `n` has `yₙ < 2^{-j}`, so Lemma 2(c) gives

```math
D_N \ge 1 - \frac{\mathrm{Bad}(N)}{N} - 2^{-t}.
```

In stage `s ≤ t` the non-bad positions include every `n` with `L_{s−1} ≤ n ≤ L_{s−1} + φ_s − j`; the bad positions in the stage are at most `j + b_s` (the last `j−1` filler positions, the burst, and the terminator). Therefore

```math
\mathrm{Bad}(N) \le C_0 + \sum_{t_0 \le s < t} b_s + b_t' + t^2,
```

with `C₀ = Σ_{s<t₀} b_s` a constant (in stage `s ≤ t` the bad positions number at most `j + b_s` (the whole stage if `φ_s < j`), which accounts for the `t²`) and `b_t' ≤ b_t` the part of stage `t`'s burst inside `N`. For `s ≥ t₀`, `b_s ≤ 2^{-m₀} P_s ≤ 2^{-m₀} L_s`, and `L_s ≤ L_{t−1}/(t(t−1)⋯(s+2))` (from `L_s ≥ (s+1)L_{s−1}`) gives `Σ_{s<t} L_s ≤ 2 L_{t−1}`; `L_{t−1} < N`. If `b_t' > 0` then `N ≥ P_t` and `b_t' ≤ 2^{-m₀}P_t ≤ 2^{-m₀}N`. As `N ≥ L_{t−1} ≥ (t−1)!`, `(C₀ + t²)/N → 0`. Hence

```math
\liminf_N D_N \ge 1 - 3\cdot 2^{-m₀}.
```

Since `m₀` is arbitrary, `D_N → 1`. ∎

Together with `C₃` being `Π⁰₃`-complete this proves Theorem C.

## 6. Proof of Corollaries and comparison with the repository

**Corollary D.** The maps `f₁, f₂, f₃` are uniformly computable (the stage lengths, `m_k`, `r_t`, `q_t` and de Bruijn words are computable). (1) *Fin.* `Fin_ω = {e : W_e finite}` is `Σ⁰₂`-complete (Soare). Put `z_e(k) = 1` iff `W_{e,k+1} ≠ W_{e,k}`; then `e ∈ Fin_ω ⇔ z_e ∈ Fin`, so `e ↦ f₁(z_e)` and `e ↦ f₂(z_e)` reduce `Fin_ω` to the two index sets; the upper bounds are Theorem A, effective because `D_N(x_e)` is a uniformly computable real (approximate orbit points to `2^{-s}` and apply Lemma 1, the finite-point formula being exact on rationals) and `D_N ≤ c` is `Π⁰₁`, `D_N < c` is `Σ⁰₁`. *Kernel.* The complement of `Cof = {e : W_e \text{ cofinite}}` (`Σ⁰₃`-complete) is `{e : ℕ∖W_e \text{ infinite}}`, `Π⁰₃`-complete. Let `c_m(n)` be the `(m−1)`-th smallest (0-indexed) element of `ℕ∖W_{e,n}`; it is nondecreasing in `n`, bounded iff `|ℕ∖W_e| ≥ m`, and a bounded nondecreasing integer sequence changes finitely often, an unbounded one infinitely often. With `z_e(m,n) = 1` iff `c_m(n+1) ≠ c_m(n)`, all rows of `z_e` are finite iff the complement is infinite, and `e ↦ f₃(z_e)` is the reduction. (2) If `g(e,s) → D⁺(x_e)` on the promise family, then `{e: D⁺ < 1} = {e : lim g(e,s) < 1}` would be `Δ⁰₂` by the limit lemma, contradicting `Σ⁰₂`-hardness (a `Σ⁰₂`-complete set is not `Δ⁰₂`); same for `D⁻` with `f₂`. (3) A `Π⁰₃`-complete set is not `Σ⁰₃` (the hierarchy is proper). ∎

**Corollary E.** `K_{N₀,ε} = ⋂_{N≥N₀}{D_N ≤ 1−ε}` is closed; in any cylinder `[w]` the extension `w0^M` with `M` huge gives some `N ≥ N₀` with `D_N > 1 − ε` (as in §4), so the cylinder contains a point outside `K_{N₀,ε}` and `K_{N₀,ε}` is nowhere dense: `{D⁺ < 1}` is meagre. Similarly with a long Lemma 3 block `D_N < ε` and `{D_N ≥ ε}` are nowhere dense: `{D⁻ > 0}` is meagre. Finally `K ⊆ {D⁻ > 0}` and every normal number lies in `{D⁺ < 1}`, so `K` and the normal numbers are meagre as well. (This is folklore for the typical behaviour and is included only to place the completeness results.) ∎

**Comparison.**

- **AC-11** proves that recognising *normality* of digit-oracle codes is neither computable nor c.e. nor co-c.e. even under the promise `D ∈ {0,1}`. Theorems B–C refine this *for the other three classes of the standing objectives* and show where each sits in the hierarchy; for `K` the exact level is `Π⁰₃` (so, e.g., not `Σ⁰₃`, which AC-11's c.e./co-c.e. statements do not give).
- **GF-49** has `{a_* = 1}` `Π⁰₃`-complete and a Kleene-recursion non-effectivity statement; Theorem B(2) is a different non-effectivity statement (no limit-computable approximation of `D^±` even under the two-value promise `{2/3,1}` or `{0, 2/3}`), with a direct reduction rather than a diagonalisation.
- **Ki–Linton (1994)** is the normality case. I am not aware of the exact levels for `{D⁺<1}`, `{D⁻>0}` and `K`; this is "not found in the repository", not a priority claim.

## 7. Scope, evidence labels and what the script verifies

| Statement | Label |
|---|---|
| Lemmas 1–4, Theorems A, B, C, Corollaries D, E | `Paper proof` |
| Wadge-completeness of `Fin` and `C₃`; completeness of `Fin_ω` and `Cof`; limit lemma; Ki–Linton | `External input` |
| Block-level numerical instances of the reductions (below) | `Finite certificate` |
| `b ≥ 3`, real-line (rather than digit-sequence) formulations, completeness of `{D⁺ < c}` for `c ≤ 2/3`, simple normality, disjunctive nonnormality | `Open` (see §8) |

`scripts/phase45_wildcard_sonnet.py` verifies, in exact arithmetic (orbit points truncated to `S = 40` bits, giving `2^{1−S}` enclosures of `D_N` by Lemma 1):

1. **L1** the `O(N log N)` extremal formula for `D(P)` equals a brute-force supremum over a `1/(2m)` grid (60 random tie-containing configurations, error window `[0, 1/(2m)]`);
2. **L2** the `2δ` Lipschitz bound on 200 random perturbations;
3. **L3** de Bruijn words of order `1..12` (each word exactly once) and the bound `D ≤ 2^{1−r}` for `q`-fold blocks with arbitrary continuation (`r = 2..8`, `q = 1,2,3,5`);
4. **L4** `D({1/3,2/3}) = 2/3` and the finite-prefix perturbation;
5. **R1** `D_N ≥ 1 − 2/(k+1) − 2^{-k}` at the explicit `N` for `k = 3,5,6,7,8` (`N` up to `70136`), and `|D_N − 2/3| ≤ (s+1)/N` for the `Fin` case with prefix length `s`;
6. **R2** `D_N ≤ 1/(k+1) + 2^{1−r}` at `N = L + q2^r` for the firing stages, `q2^r ≥ kL`, and the `Fin` case;
7. **R3** the diagonal enumeration (injective on 2000 stages, covers 38 diagonals); at three explicit burst stages `t = 4, 5, 7` (rows `1, 2, 1`, `N` up to `145055`): burst fraction `≥ 2^{-m-1}`, `D_N ≤ 1 − 2^{-m-2}` (measured `0.673, 0.814, 0.747` against the bounds `0.875, 0.9375, 0.875`), the chain bound `D ≤ 1 − frac(1 − 2^{1−r})`, and the lower bound `D_N ≥ 1 − Bad/N − 2^{-t}` at the end of every filler `t = 1..7`;
8. **E** the index-set maps: `Fin` from toy c.e. sets (finite, infinite) and the `m`-th-complement rows for a coinfinite and a cofinite set (row stabilisation vs. changing at every stage).

These are consistency certificates for the finite blocks; they do not replace the asymptotic proofs (which concern infinite sequences), and they do not test the `r_t → ∞` regime since the lengths needed are astronomical.

## 8. Negative findings and limits

- **Rediscovery (§0).** The Thue–Morse limiting discrepancy is GF-279. I record only an independent numerical agreement.
- **Cantor space, not the real line.** The reductions land on sequences that are not eventually constant, hence on non-dyadic reals, where `x ↦ digit sequence` is a homeomorphism onto its image. So *hardness* transfers to `[0,1]`. The *upper bounds* were proved on digit sequences. For the real line with b-adic rationals included (a countable set) the upper-bound classes need not be literally preserved, and I have not worked this out, so I do not state the real-line version as a theorem.
- **Base 2 only.** The same construction should work over any alphabet (de Bruijn words over `b` symbols; tail `(0 1)^∞` replaced by a periodic tail with `D < 1`), but I did not verify it and do not claim it.
- **Thresholds.** `{D⁺ < c}` hardness for `c ∈ (2/3, 1]` follows from the period-two tail. For smaller `c` one would need a tail with `D < c` (for example a normal tail with an effective rate), which introduces the normal-number machinery I avoided; open here.
- **Other classes.** Positions of simple normality (expected `Π⁰₃`-complete), of disjunctive nonnormality (`Π⁰₂ ∩ Σ⁰₃`), and of `{D⁻ > 0}` ∩ `{D⁺ < 1}` in the difference hierarchy are open here.
- **No consequence for named constants.** Nothing here decides `D⁺(ln 2; 2) < 1`, normality of `π`, or any benchmark. Hardness theorems of this kind constrain *recognition procedures on codes*, not individual explicit numbers (an explicit number may well be decided by a special argument).

## 9. Suggested registry entry (for the coordinator; not written)

- Family: `AC` (limitations). Title: *Exact Borel complexity of the discrepancy classes: `{D⁺<1}` and `{D⁻>0}` are Σ⁰₂-complete, `K₂` is Π⁰₃-complete, and `D^±` are not limit-computable under a two-value promise*. Evidence: `Paper proof` with `External input` (completeness of `Fin`, `C₃`, `Fin_ω`, `Cof`, limit lemma) and `Finite certificate` (script).
- Related: AC-11, GF-49. Authorises zero benchmark status changes.
- Lean follow-up (optional): the computable-reduction layer `ComputableNormalityUndecidability.lean` (AC-11) already has `s-m-n`/switching infrastructure that could host `Fin ≤ {D⁺<1}`; the combinatorics of Lemma 3 would need a fresh formalisation.

**Cross-provider AI review is not independent human peer review.** Nothing here has been checked by a human specialist, and the descriptive-set-theoretic statements in particular should be read by one before any publication use.
