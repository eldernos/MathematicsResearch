# The exact descriptive complexity of the discrepancy classes: *D*⁺ < 1 and *D*⁻ > 0 are Σ⁰₂-complete, membership in *K*₂ is Π⁰₃-complete, and the discrepancy limits are not limit-computable even under a two-value promise

**Assignment `W1-W2-Wildcard-Sonnet` (Phase 45, Campaign VIII, Track W, Protected Wildcard #2, `claude-sonnet-5-5`, `high`).** Deliverables: this note and [`scripts/phase45_wildcard_sonnet.py`](../../scripts/phase45_wildcard_sonnet.py) (exact integers and `Fraction` only; an embedded AST audit rejects float and complex literals, true division, `math` imports, negative literal exponents and literal-true checks; 2,525 exact checks, about 2 s; replay with `python -B scripts/phase45_wildcard_sonnet.py`). No other file is touched: no registry entry, no benchmark status, no Lean file.

**Epistemic status.** Everything below is a `Paper proof`, except where a named `External input` is invoked (Wadge-completeness of standard sets, enumeration facts from computability theory, the limit lemma, Ki–Linton) and the `Finite certificate` items listed in §7. **Cross-provider AI review is not independent human peer review**, and nothing here has been reviewed by anyone. Priority against the literature is *not* established: I did not find these statements in the repository (the closest are AC-11 and GF-49, compared in §6), and I have searched the descriptive-set-theory and normal-number literature only as far as recalling Ki–Linton (1994), whose results overlap with part of this note (see §6 and §8). Treat every "new" below as "not found in the repository".

## 0. Why this theme (and what I discarded)

I first explored exact limit measures of automatic constants. The Thue–Morse orbit measure has `D_∞(τ; 2) = max G − min G ≈ 0.350184` with `G(x) = ν[0,x) − x`, and I found numerically (word frequencies by the halving recursion, branch-and-bound over dyadic cylinders) that the maximiser of `G` is the shifted constant `0.t₁t₂t₃…`. Both facts are already in the repository (GF-279: `D_∞(τ₂;2) = Y₂ ∈ [0.350183865439, 0.350183865440]`, which already proves the Thue–Morse discrepancy value that §0 evaluates numerically), so I **discard that line as a rediscovery** and record only that my independent computation agrees with GF-279 to the digits I computed (`0.3501838…`; the maximiser observation is mine and unproved here, and is not claimed).

The theme below is orthogonal: not *which number* a constant's discrepancy is, but *how hard it is to decide*, in the exact sense of the Borel and arithmetical hierarchies, whether a digit sequence lies in the classes the four objectives care about.

## 1. Setting and statements

Work in base 2 on Cantor space `2^ω` (digit sequences `x = x₁x₂…`, product topology). The orbit points are `yₙ(x) = Σ_{k≥1} x_{n+k} 2^{-k}`, `n ≥ 0`; they lie in `[0,1]`, and `yₙ = 1` exactly when the suffix after `n` is all 1s. For a finite multiset `P` of `[0,1]` (points at 1 are never counted by a half-open interval)

```math
D(P) = \sup_{0 \le u < v \le 1} \Bigl| \tfrac{\#(P \cap [u,v))}{|P|} - (v - u) \Bigr|, \qquad D_N(x) = D(\{y_0, \dots, y_{N-1}\}).
```

Put `D⁺ = limsup D_N`, `D⁻ = liminf D_N`, and `K = {x : D_N(x) → 1}` (the numerical translation kernel `K₂`). Classes are the usual Borel classes: `Σ⁰₂` = countable unions of closed sets (`F_σ`), `Π⁰₂` = countable intersections of open sets (`G_δ`), `Π⁰₃` = countable intersections of `Σ⁰₂` sets, `Σ⁰₃` = their complements. *Complete* means Wadge-complete: every set of the class in a zero-dimensional Polish space continuously reduces to it.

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

Since `Fin` is `Σ⁰₂`-complete (`External input`: Kechris, *Classical Descriptive Set Theory*, §23.A, where it is the set `Q₂`), **`{D⁺ < 1}` and `{D⁻ > 0}` are `Σ⁰₂`-complete**; in particular neither is `Π⁰₂`, so neither is a `G_δ`, while their complements `{D⁺ = 1}` and `{D⁻ = 0}` are `Π⁰₂`-complete. Moreover `{D⁺ < c}` is `Σ⁰₂`-hard for **every** `c ∈ (0, 1]`: for `c > 2/3` by `f₁` itself, and for every `c` by the variant `f₁^{(r)}` with a periodic de Bruijn tail of order `r`, `2^{1−r} < c` (Threshold remark in §4).

**Theorem C (Π⁰₃-completeness of the kernel).** There is a continuous computable `f₃ : 2^{ℕ≥1 × ℕ≥1} → 2^ω` such that for `z = (z(m,n))`:

```math
\text{every row } z(m,\cdot) \text{ has finitely many 1s} \iff f_3(z) \in K, \qquad \text{otherwise } D^-(f_3(z)) \le 1 - 2^{-m-2} < 1 \text{ for a row } m \text{ with infinitely many 1s.}
```

Since `P₃ = {z : ∀m ∀^∞n z(m,n) = 0}` is `Π⁰₃`-complete (Kechris §23.A), **`K = K₂` is `Π⁰₃`-complete**; equivalently `{D⁻ < 1}` is `Σ⁰₃`-complete. (Kechris's `C₃` in Exercise 23.2 is a different complete set; the set used here is his `P₃`.)

**Corollary D (effective form; the certifiability boundary).** Let `φ_e` be a program and call `e` *valid* if `φ_e` is total with values in `{0,1}`; then `x_e` is the digit sequence it names. The set 𝒱 of valid indices is `Π⁰₂` and not decidable, so every statement below is **relative to the promise `e ∈ 𝒱`**.

1. *Promise completeness.* There are `Σ⁰₂` sets `A⁺, A⁻` and a `Π⁰₃` set `A_K` of indices with `A⁺ ∩ 𝒱 = {e ∈ 𝒱 : D⁺(x_e) < 1}`, `A⁻ ∩ 𝒱 = {e ∈ 𝒱 : D⁻(x_e) > 0}`, `A_K ∩ 𝒱 = {e ∈ 𝒱 : x_e ∈ K}` (strict inequalities have `Σ⁰₂` separators on this domain), and there are total computable maps `h₁, h₂, h₃` whose values are always valid codes such that, for the `Σ⁰₂`-complete set `Fin_ω = {e : W_e finite}` and the `Π⁰₃`-complete set `{e : ℕ∖W_e infinite}`, `e ∈ Fin_ω ⇔ D⁺(x_{h₁(e)}) < 1 ⇔ D⁻(x_{h₂(e)}) > 0` and `ℕ∖W_e infinite ⇔ x_{h₃(e)} ∈ K`. Hence the three promise problems are `Σ⁰₂`-, `Σ⁰₂`- and `Π⁰₃`-complete.
2. **Not limit-computable under a two-value promise.** There is no computable `g(e, s)` with `lim_s g(e,s) = D⁺(x_e)` for all `e` in the family `{e ∈ 𝒱 : D⁺(x_e) ∈ {2/3, 1}}`; likewise none for `D⁻` on `{e ∈ 𝒱 : D⁻(x_e) ∈ {0, 2/3}}`. (The promise family itself need not be decidable.)
3. *No `Σ⁰₃` separator.* No `Σ⁰₃` set `S` of indices satisfies `S ∩ 𝒱 = {e ∈ 𝒱 : x_e ∈ K}`; in particular no certificate scheme of the form "there is a stage such that for all later stages there is a finite witness" (`∃∀∃`), and neither c.e. nor co-c.e. recognition, decides `K` on the promise.
4. *Ordinary index sets.* The sets that include the totality requirement, `I⁺ = {e ∈ 𝒱 : D⁺(x_e) < 1}` and `I⁻ = {e ∈ 𝒱 : D⁻(x_e) > 0}`, are `Π⁰₂`-hard (so not `Σ⁰₂`), and `I_K = {e ∈ 𝒱 : x_e ∈ K}` is `Π⁰₃`-complete.

**Corollary E (category; folklore-style, not claimed new).** `{D⁺ = 1}` and `{D⁻ = 0}` are comeager; `{D⁺ < 1}`, `{D⁻ > 0}`, `K` and the normal numbers are meagre.

## 2. Lemmas

**Lemma 1 (Lipschitz).** If `P = (p_i)` and `P' = (p'_i)` are `N`-point multisets in `[0,1]` with `|p_i − p'_i| ≤ δ`, then `|D(P) − D(P')| ≤ 2δ`.

*Proof.* Fix `I = [u,v)`; we show `μ_P(I) − λ(I) ≤ D(P') + 2δ` and `λ(I) − μ_P(I) ≤ D(P') + 2δ`; exchanging `P, P'` gives the other direction.

*Excess.* If `v + δ ≤ 1`, put `I⁺ = [max(0, u−δ), v+δ)`, a valid half-open interval. Every `p_i ∈ I` has `p'_i ∈ I⁺`, so `μ_P(I) ≤ μ_{P'}(I⁺)`, and `λ(I⁺) ≤ λ(I) + 2δ`; hence `μ_P(I) − λ(I) ≤ μ_{P'}(I⁺) − λ(I⁺) + 2δ ≤ D(P') + 2δ`.
If `v + δ > 1` (possible in full digit space, where a suffix of all 1s has value 1), the expanded interval would be closed on the right at 1, which is incompatible with the half-open definition. Put `a = max(0, u − δ)`. Every `p'_i < a` comes from `p_i < u`, so `μ_{P'}([0,a)) ≤ 1 − μ_P(I)`, and the interval `[0,a)` gives `D(P') ≥ a − μ_{P'}([0,a)) ≥ a − 1 + μ_P(I)` (if `a = 0` this is `D(P') ≥ 0 ≥ μ_P(I) − 1`). Hence `μ_P(I) − λ(I) ≤ D(P') + (1 + u − v − a)`, and `1 + u − v − a = (1 − v) + (u − a) < δ + δ`.

*Deficit.* Put `I⁻ = [u+δ, v−δ)`, empty if `v − u ≤ 2δ`. Every `p'_i ∈ I⁻` has `p_i ∈ I`, so `μ_P(I) ≥ μ_{P'}(I⁻)`, and `λ(I) ≤ λ(I⁻) + 2δ`; hence `λ(I) − μ_P(I) ≤ λ(I⁻) − μ_{P'}(I⁻) + 2δ ≤ D(P') + 2δ`. If `I⁻` is empty, `λ(I) − μ_P(I) ≤ λ(I) ≤ 2δ`. ∎

**Lemma 2 (continuity, convexity, trivial bound).** (a) `x ↦ yₙ(x)` is continuous (if `x, x'` agree on the first `n+k` digits then `|yₙ − y'ₙ| ≤ 2^{-k}`), so by Lemma 1 `D_N` is continuous. (b) For probability measures `μ = Σ pᵢ μᵢ`, `D(μ) ≤ Σ pᵢ D(μᵢ)`, where `D(μ) = sup_I |μ(I) − λ(I)| ≤ 1` (convexity of the absolute value). (c) For every `j ≥ 1`, `D(P) ≥ #{p ∈ P : p < 2^{-j}}/|P| − 2^{-j}` (take `I = [0, 2^{-j})`). (d) If `x, x'` differ only in the first `s` digits, then `|D_N(x) − D_N(x')| ≤ s/N`. (Only `s` points differ, so `|μ(I) − μ'(I)| ≤ s/N` for each `I`.) ∎

**Lemma 3 (de Bruijn blocks).** Let `w` be a cyclic binary de Bruijn word of order `r` (length `2^r`, each `r`-word occurring exactly once cyclically; one exists for every `r ≥ 1`, uniformly computably, by an Euler tour of the balanced strongly connected graph whose vertices are the `(r−1)`-words and whose edges are the `r`-words). Let `B = wᵠ · w[0..r−2]` (`q` copies, then the first `r−1` letters), of length `q·2^r + r − 1`. If `B` occupies digit positions `P+1, …, P+|B|`, then the `M = q·2^r` orbit points `y_P, …, y_{P+M−1}` satisfy `D({y_P, …, y_{P+M−1}}) ≤ 2^{1−r}`, **whatever follows `B`**.

*Proof.* *Continuations with infinitely many 0s.* Position `P+u` (`0 ≤ u < M`) reads the cyclic window of `w` starting at `u mod 2^r`; all `2^r` windows occur, each `q` times. With infinitely many 0s in the continuation no orbit point is a dyadic rational, so each lies in the half-open level-`r` cell given by its `r`-digit prefix, and each of the `2^r` cells contains exactly `q` of the `M` points. An interval `[u,v)` contains `c` of the cells fully and meets at most 2 more, so `c/2^r ≤ μ([u,v)) ≤ (c+2)/2^r` and `c/2^r ≤ λ ≤ (c+2)/2^r`; hence `|μ − λ| ≤ 2^{1−r}`.
*Other continuations.* The half-open count can fail when the continuation is all 1s: for `r = 2`, `w = 0011`, `q = 1`, the block `00110` followed by `1^∞` gives the points `7/32, 7/16, 7/8, 3/4`, whose level-2 cell counts are `(1,1,0,2)` because the point with prefix `10` equals `3/4`. Every continuation is a limit of continuations with infinitely many 0s (change a digit at distance `j`, moving each of the `M` points by at most `2^{-j}`), so Lemma 1 gives `D ≤ 2^{1−r} + 2·2^{-j}` for all `j`, i.e. `D ≤ 2^{1−r}`. The images of the reductions below already contain infinitely many 0s and 1s, so the cell count applies to them directly. ∎

**Lemma 4 (the period-two tail).** For `x = (01)^∞`, `{yₙ} = {1/3, 2/3}` alternately and `D_N(x) → 2/3`; for `x` with a finite prefix `w` of length `s` followed by `(01)^∞`, `|D_N(x) − 2/3| ≤ (s+1)/N`.

*Proof.* Let `μ = ½δ_{1/3} + ½δ_{2/3}`. An interval containing both points has length at least `1/3`, so its error is at most `1 − 1/3 = 2/3`, approached by `[1/3, 2/3 + ε)` as `ε → 0`; an interval containing neither has length at most `1/3` (the gaps `[0,1/3)`, `(1/3, 2/3)`, `(2/3, 1)` have length `1/3`); an interval containing exactly one point has error at most `1/2`. So `D(μ) = 2/3` (a supremum, not attained). For `N` points the multiplicities differ by at most one, which costs at most `1/(2N)`. For a prefix `w` of length `s`, let `x'` be the purely periodic sequence (`(01)^∞` or `(10)^∞`, according to the parity of `s`) that agrees with `x` beyond position `s`; it differs from `x` only in the first `s` digits, so by Lemma 2(d) `|D_N(x) − D_N(x')| ≤ s/N`, and `|D_N(x') − 2/3| ≤ 1/(2N)`. ∎

## 3. Proof of Theorem A

By Lemma 2(a) each `{D_N ≤ 1−ε}` and `{D_N ≥ ε}` is closed (the extreme discrepancy of the finite multiset, with multiplicities, is continuous). Clopenness is not needed and can fail: at `x = (01)^∞`, `D_2 = 2/3`, while points immediately below `1/3` have `D_2 ≥ 1 − x > 2/3`, so the sublevel set at `2/3` is not open. Now `D⁺ < 1` iff for some `i` the eventual bound `D_N ≤ 1 − 1/i` holds (if `limsup D_N < 1` choose `1/i` smaller than the gap; conversely an eventual bound gives `limsup ≤ 1 − 1/i`), and `D⁻ > 0` iff for some `i`, eventually `D_N ≥ 1/i`. Therefore

```math
\{D^+ < 1\} = \bigcup_{i \ge 1} \bigcup_{N_0} \bigcap_{N \ge N_0} \{D_N \le 1 - \tfrac1i\}, \qquad \{D^- > 0\} = \bigcup_{i \ge 1} \bigcup_{N_0} \bigcap_{N \ge N_0} \{D_N \ge \tfrac1i\},
```

both countable unions of closed sets, `Σ⁰₂`. For `K` *every* margin is required: `K = ⋂_i ⋃_{N₀} ⋂_{N≥N₀} {D_N ≥ 1 − 1/i}`, which is `Π⁰₃`. Complements give the `Π⁰₂` and `Σ⁰₃` statements, and the same argument with `{D_N ≤ 1/i}` gives the `Π⁰₃` upper bound for the normal numbers. ∎

## 4. Proof of Theorem B

**Reduction `f₁`.** Let `z ∈ 2^ω`. Define blocks `U_k` recursively, with `L_k = |U₁⋯U_k|`, `L₀ = 0`:

```math
U_k = 01 \ (z_k = 0), \qquad U_k = 0^{m_k}\,1 \ (z_k = 1), \quad m_k = k\,(L_{k-1} + 1),
```

and `f₁(z) = U₁U₂U₃⋯`. A prefix of `z` of length `k` determines `U₁⋯U_k`, so `f₁` is continuous; it is computable; every block contains a `0` and a `1`, so the image is non-eventually-constant (non-dyadic). Also `L_k ≥ 2k`.

*(i) `z ∈ Fin`.* Then `f₁(z)` is a finite prefix followed by `(01)^∞`, so `D_N → 2/3` (Lemma 4), `D⁺ = 2/3 < 1`.

*(ii) `z ∉ Fin`.* Take `k ≥ 2` with `z_k = 1`, `L = L_{k−1} ≥ 2k − 2`, and `N = L + m_k`. The digits `0^{m_k}` fill positions `L+1, …, L+m_k`, so each `n` with `L ≤ n ≤ L + m_k − k` (inclusive: `m_k − k + 1` shifts, of which the weaker count `m_k − k` suffices) has `yₙ < 2^{-k}`. By Lemma 2(c)

```math
D_N \ge \frac{m_k - k}{N} - 2^{-k} = 1 - \frac{L + k}{(k+1)L + k} - 2^{-k} \ge 1 - \frac{2}{k+1} - 2^{-k},
```

using `(L+k)/((k+1)L+k) ≤ (1/(k+1))(1 + k/L) ≤ 2/(k+1)` for `L ≥ 2k − 2 ≥ k`. This holds for infinitely many `k`, so `D⁺ = 1`.

**Reduction `f₂`.** Same recursion with the block `U_k = 01` for `z_k = 0` and, for `z_k = 1`, `U_k = B_k · 1` where `B_k` is the Lemma 3 block with `r = k` and `q = max(1, ⌈k L_{k−1}/2^k⌉)`; `f₂(z) = U₁U₂⋯`.

*(i) `z ∈ Fin`:* again a finite prefix and then `(01)^∞`: `D⁻ = D⁺ = 2/3 > 0`.

*(ii) `z ∉ Fin`:* for `z_k = 1`, `L = L_{k−1}`, let `N = L + q 2^k`, so `q 2^k ≥ kL` and `L/N ≤ 1/(k+1)`. The `N` points are the `L` earlier points (any measure, `D ≤ 1`; they may read across the block boundary, which does not matter) and the `q2^k` block points of Lemma 3: their windows start at positions `L, …, L + q2^k − 1` and read digits up to `L + q2^k + k − 1`, inside the block `B_k` of length `q2^k + k − 1`, so `D ≤ 2^{1−k}`. By Lemma 2(b)

```math
D_N \le \frac{L}{N}\cdot 1 + \frac{q 2^k}{N} \cdot 2^{1-k} \le \frac{1}{k+1} + 2^{1-k} \longrightarrow 0,
```

so `D⁻ = 0`. With finitely many firings in either construction the remaining tail is exactly periodic, so both promises of the table hold.

**Threshold remark (all `c ∈ (0,1]`).** Fix `r ≥ 2` with `2^{1−r} < c` and let `f₁^{(r)}` be `f₁` with the block `U_k = w` (one period of a de Bruijn word of order `r`) in place of `01` when `z_k = 0`. If `z ∈ Fin`, the sequence is a finite prefix of length `s` followed by `w^∞`. Of the `N − s` tail points, the first `q2^r` (`N − s = q2^r + ρ`, `ρ < 2^r`) have each `r`-prefix exactly `q` times (the tail has infinitely many 0s), so `D ≤ 2^{1−r}` by Lemma 3 and Lemma 2(b) gives `D_N ≤ 2^{1−r} + (s + 2^r)/N`, hence `D⁺ ≤ 2^{1−r} < c`. If `z ∉ Fin`, the zero-block argument of (ii) is unchanged (every block has length at least 2, so `L_k ≥ 2k`), so `D⁺ = 1`. Thus `z ∈ Fin ⇔ f₁^{(r)}(z) ∈ {D⁺ < c}` for every `c ∈ (0,1]`. ∎

## 5. Proof of Theorem C

**Enumeration.** Fix the diagonal bijection `t ↦ (m_t, n_t)` of `ℕ≥1` onto `ℕ≥1 × ℕ≥1` (stages run through the diagonals `m + n = 2, 3, …`; the script checks, on finitely many stages, that it is injective and hits every pair on 38 diagonals).

**Construction.** Given `z`, define stages `t = 1, 2, …` with `L₀ = 0`:

- filler `0^{φ_t}`, `φ_t = t(L_{t−1} + 1)`; put `P_t = L_{t−1} + φ_t`;
- if `z(m_t, n_t) = 1`: a burst `B_t` (Lemma 3 with `r = r_t = max(2, ⌊(log₂ P_t)/2⌋)`, i.e. `4^{r} ≤ P_t` when `P_t ≥ 16`, and `q_t = ⌈P_t / ((2^{m+1} − 1)2^{r})⌉`, where `m = m_t`), of length `b_t = q_t 2^{r} + r − 1`; if `z(m_t,n_t) = 0`, `B_t` is empty;
- the terminator `1`.

`f₃(z) = ` the concatenation. It is continuous and computable, and the image has infinitely many 0s and 1s. Note `L_t ≥ (t+1)L_{t−1} + t`, so `L_t ≥ t!`, `P_t → ∞`, and `r_t → ∞` uniformly in the input. For `z(m_t,n_t) = 1` and **`P_t ≥ 16`**, using `q_t 2^r < P_t/(2^{m+1}−1) + 2^r` and `4^r ≤ P_t`, `r ≤ 2^r`,

```math
\frac{b_t}{P_t} \le \frac{1}{2^{m+1}-1} + \frac{2^{r}+r}{P_t} \le \frac{1}{2^{m+1}-1} + \frac{2}{2^{r}}. \qquad (\ast)
```

The last inequality needs `P_t ≥ 16`: for example a burst at `t = 1` has `P_1 = 1`, `r_1 = 2`, `b_1 = 5`, and `(∗)` is false there. `(∗)` is used only for late stages, as the row-finite proof below permits.

**(ii) Some row `m` has infinitely many 1s ⇒ `f₃(z) ∉ K`.** For each of the infinitely many stages `t` with `m_t = m` and `z(m_t,n_t) = 1` (here `r = r_t ≥ 2` always, and no bound on `P_t` is needed), let `N = P_t + q_t2^r`. The first `P_t` points have `D ≤ 1`; the last `q_t 2^r` have `D ≤ 2^{1−r} ≤ 1/2` (Lemma 3, the block being followed by anything). The block fraction is `q2^r/N ≥ 1/2^{m+1}` (because `q2^r ≥ P_t/(2^{m+1}−1)`). By Lemma 2(b) `D_N ≤ 1 − (q2^r/N)(1 − 2^{1−r}) ≤ 1 − 2^{-m-2}`: at this unbounded set of `N` the upper gap is at least `2^{-m-2}`. So `D⁻ ≤ 1 − 2^{-m-2} < 1`.

**(i) Every row finite ⇒ `f₃(z) ∈ K`.** Fix `m₀ ≥ 0`. Only finitely many stages `t` have `z(m_t,n_t) = 1` and `m_t ≤ m₀` (finitely many rows, each finite). Choose `t₀` beyond all of them, with `P_t ≥ 16` and `r_t ≥ m₀ + 2` for `t ≥ t₀`. For `t ≥ t₀` with a burst we have `m_t ≥ m₀ + 1`, so `(∗)` gives `b_t ≤ 2^{-m₀} P_t` (`1/(2^{m₀+2}−1) ≤ 2^{-m₀-1}` and `2/2^r ≤ 2^{-m₀-1}`).

Let `N ∈ (L_{t−1}, L_t]` be an **arbitrary** prefix with `t > t₀`, and `j = t`. Call `n < N` *bad* if some digit among positions `n+1, …, n+j` is `1`. Every other `n` has `yₙ < 2^{-j}`, so Lemma 2(c) gives

```math
D_N \ge 1 - \frac{\mathrm{Bad}(N)}{N} - 2^{-t}.
```

In stage `s ≤ t` the non-bad positions include every `n` with `L_{s−1} ≤ n ≤ L_{s−1} + φ_s − j`, *even when their windows cross `N`* (the digits exist; they are filler zeros). The other positions of a completed stage `s ≥ t₀` cost at most `j + b_s` (the last `j−1` filler positions, the burst, and the terminator); for the current stage `t` they cost at most `j + b'_t`, where `b'_t ≤ b_t` is the part of the burst inside `N`. Stages `s < t₀` cost in total at most `C₀ = L_{t₀}`, a constant. Therefore

```math
\mathrm{Bad}(N) \le C_0 + \sum_{t_0 \le s < t} b_s + b_t' + t^2 .
```

For `s ≥ t₀`, `b_s ≤ 2^{-m₀} P_s ≤ 2^{-m₀} L_s`, and `L_s ≤ L_{t−1}/(t(t−1)⋯(s+2))` (from `L_s ≥ (s+1)L_{s−1}`, so the terms at least halve) gives `Σ_{s<t} L_s ≤ 2 L_{t−1} < 2N`. A partial burst contributes only if `N ≥ P_t`, and then `b_t' ≤ 2^{-m₀}P_t ≤ 2^{-m₀}N`. As `N ≥ L_{t−1} ≥ (t−1)!`, the early bursts and end allowances satisfy `(C₀ + t²)/N → 0` by the factorial lower bound, also when `N` is just inside a new stage. Hence

```math
\liminf_N D_N \ge 1 - 3\cdot 2^{-m₀}.
```

Since `m₀` is arbitrary, `D_N → 1`. ∎

Together with `P₃` being `Π⁰₃`-complete this proves Theorem C.

## 6. Proof of Corollaries and comparison with the repository

**Corollary D.** The maps `f₁, f₂, f₃` are uniformly computable (the stage lengths, `m_k`, `r_t`, `q_t` and de Bruijn words are computable), and always return valid codes (a total program whose values are `0` and `1`).

*Reductions (D(1), lower bounds).* `Fin_ω = {e : W_e finite}` is `Σ⁰₂`-complete (Soare). Put `z_e(k) = 1` iff `W_{e,k+1} ≠ W_{e,k}`; then `e ∈ Fin_ω ⇔ z_e ∈ Fin` (strict increases of the c.e. stage approximation occur finitely often exactly when the set is finite), so `h₁(e) = f₁(z_e)` and `h₂(e) = f₂(z_e)` reduce `Fin_ω` to the two index sets. For the kernel, `Cof = {e : W_e cofinite}` is `Σ⁰₃`-complete, so `{e : ℕ∖W_e infinite}` is `Π⁰₃`-complete. Let `c_m(n)` be the `m`-th smallest element of `ℕ∖W_{e,n}`; it is nondecreasing in `n`, bounded exactly when at least `m` elements remain missing permanently, and a bounded nondecreasing integer sequence changes finitely often while an unbounded one changes infinitely often. With `z_e(m,n) = 1` iff `c_m(n+1) ≠ c_m(n)`, every row of `z_e` is finite exactly for coinfinite `W_e`, and `h₃(e) = f₃(z_e)` is the reduction. All three compile uniformly into total digit programs. [Soare, *Turing Computability*, Chapters 3–4]

*Separators (D(1), upper bounds).* For valid `e`, `D_N(x_e)` is a uniformly computable real: approximate the orbit points to `2^{-s}` and apply Lemma 1, the finite-point formula being exact on rationals. A strict violation of a weak rational threshold, `D_N(x_e) > c`, is witnessed by a finite calculation at sufficient precision, so the weak tests `D_N ≤ c` and `D_N ≥ c` have `Π⁰₁` extensions to all indices (for every stage at which the needed digits are computed, the finite estimate satisfies the inequality up to its error); on valid indices they agree with the true tests. The universal variables merge with the tail quantifier `∀N ≥ N₀`. The displayed formulas of Theorem A then give a `Σ⁰₂` separator for `{D⁺ < 1}` and `{D⁻ > 0}` (`∃i ∃N₀ ∀N ≥ N₀ ∀s [Π⁰₁-matrix]`) and a `Π⁰₃` separator for `K` (`∀i ∃N₀ ∀N ≥ N₀ ∀s [Π⁰₁-matrix]`). Together with the reductions this proves D(1).

*D(4), totality.* The sets `I⁺, I⁻` that require totality cannot be `Σ⁰₂`: given `e`, let `ψ_e(n)` output the `n`-th bit of `(01)^∞` after `φ_e(n)` halts and diverge otherwise. Then `ψ_e` is valid iff `φ_e` is total, and a valid `ψ_e` names `(01)^∞` with `D⁺ = 2/3 < 1` and `D⁻ = 2/3 > 0`. So `e ↦ ψ_e` reduces the `Π⁰₂`-complete totality set to each of `I⁺, I⁻`. Adding totality to the kernel index set stays within `Π⁰₃` (`Π⁰₂ ∧ Π⁰₃`), and `h₃` shows it is `Π⁰₃`-complete.

*D(2), limit lemma.* A comparison of a real limit with a threshold at one promised value does not directly give a limit-computable Boolean test: for instance `1 − 2^{-|W_{e,s}|}` has limit strictly below `1` precisely on `Fin_ω`, yet `Fin_ω` is not `Δ⁰₂`. So compose instead. Suppose `g(e,s) → D⁺(x_e)` on the two-value promise family. Then `g'(e,s) = g(h₁(e), s)` converges to `D⁺(x_{h₁(e)}) ∈ {2/3, 1}`, a positive distance `1/6` from the cutoff `5/6`. The Boolean guesses `[g'(e,s) < 5/6]` are computable (`g` is rational-valued), stabilize, and their limit is the characteristic function of `Fin_ω`. By the Shoenfield limit lemma `Fin_ω` would be `Δ⁰₂`, contradicting `Σ⁰₂`-completeness. For `D⁻` use `h₂` and the cutoff `1/3` between `0` and `2/3`. The entire index promise need not be computable: `g` is only evaluated on the valid codes `h_i(e)`. [Soare, Limit Lemma 3.6.2]

*D(3).* If `S` were a `Σ⁰₃` set with `S ∩ 𝒱 = {e ∈ 𝒱 : x_e ∈ K}`, then `{e : ℕ∖W_e infinite} = h₃^{-1}(S)` would be `Σ⁰₃`, but a `Π⁰₃`-complete set is not `Σ⁰₃` (the hierarchy is proper). Every c.e. or co-c.e. set is `Σ⁰₃`, which excludes those recognitions as well. ∎

**Corollary E.** For `ε > 0` and `N₀`, the eventual intersection `E_{N₀,ε} = ⋂_{N≥N₀}{D_N ≥ ε}` is closed and **nowhere dense**: in any cylinder `[w]` extend `w` by a Lemma 3 block with `q` so large that the first `|w|` points are negligible, so some `N ≥ N₀` has `D_N < ε` for every continuation of `[w·B]`; that open subset of the cylinder misses `E_{N₀,ε}`. (A single finite-`N` superlevel set `{D_N ≥ ε}` need not be nowhere dense, so the eventual intersection is the right set.) Hence `{D⁻ > 0} = ⋃_{i,N₀} E_{N₀,1/i}` is meagre. Dually `K_{N₀,ε} = ⋂_{N≥N₀}{D_N ≤ 1−ε}` is closed, and the long-zero extension `w0^M` with `M` huge gives some `N ≥ N₀` with `D_N > 1 − ε` (as in §4) for every point of the extended cylinder, so it breaks every closed eventual upper bound: each `K_{N₀,ε}` is nowhere dense and `{D⁺ < 1}` is meagre. Complements give the comeager statements. Finally `K ⊆ {D⁻ > 0}` and every normal number lies in `{D⁺ < 1}`, so `K` and the normal numbers are meagre as well. (This is folklore for the typical behaviour and is included only to place the completeness results.) ∎

**Completeness conventions.** Wadge completeness is taken over zero-dimensional Polish source spaces. Kechris §23.A gives `Fin` as the `Σ⁰₂`-complete set `Q₂` and the set `P₃` of matrices with all rows finite as `Π⁰₃`-complete; the set he calls `C₃` in Exercise 23.2 is a different complete set and is not used here. [Kechris, *Classical Descriptive Set Theory*, §23.A]

**Comparison.**

- **Ki–Linton (1994)** prove `Π⁰₃`-completeness of the set of normal numbers *and* of simple normality, so the "simple normality" case is not open (cited as `External input`; see also §8). Their density-zero theorem (the set of `A ⊆ ℕ` of density zero is `Π⁰₃`-complete) also gives an independent route to the **`K₂` classification**. The transition-pair upper bound `D_N ≤ 1 − min(1/4, t_N/2)` ([Phase 44 transition criterion](../phase44/w1-classical-intrinsic-sol.md#a-single-explicit-arithmetic-theorem-suffices-for-strict-discrepancy), `t_N` the transition density) and the constant-block lower bound give `D_N → 1` exactly when the transition density tends to `0`; this holds for non-eventually-constant digit sequences by the orbit argument, and both limits also have the required values for eventually constant sequences. The successive-difference map `x ↦ (x_n ⊕ x_{n+1})_n` is continuous and has a continuous right inverse (fix the first digit). Hence `K₂` is `Π⁰₃`-complete already by Ki–Linton's density-zero theorem and that criterion. What Theorem C adds is the explicit reduction with its quantitative deficit `D⁻ ≤ 1 − 2^{-m-2}`, computable non-dyadic outputs, and the promise-level corollaries D(1)–D(4). The `Σ⁰₂`-completeness of `{D⁺<1}` and `{D⁻>0}` and the limit-computability result are not in Ki–Linton and were not found elsewhere.
- **AC-11** studies the decidability of binary normality on digit-oracle program codes under a promise that the named real is transcendental with limiting discrepancy in `{0,1}`: recognition is neither computable nor c.e. nor co-c.e. Theorems B–C classify the Borel levels of three further classes, and D(2) concerns approximating `D^±` itself on a two-value promise, with no transcendence claim for the output codes.
- **GF-49** has `{a_* = 1}` `Π⁰₃`-complete and a Kleene-recursion non-effectivity statement (no algorithm chooses an optimal Toeplitz schedule uniformly in `e`). Corollary D(2) is a different non-effectivity statement (no limit-computable approximation of `D^±` even under the two-value promise `{2/3,1}` or `{0, 2/3}`), with a direct reduction rather than a diagonalisation.
- **GF-279** already proves the Thue–Morse discrepancy evaluated numerically in §0.

[AC registry](../../docs/registry/AC.toml) · [GF registry](../../docs/registry/GF.toml) · [Ki–Linton, *Normal numbers and subsets of ℕ with given densities*](https://doi.org/10.4064/fm-144-2-163-179)

## 7. Scope, evidence labels and what the script verifies

| Statement | Label |
|---|---|
| Lemmas 1–4, Theorems A, B, C, Corollaries D, E | `Paper proof` |
| Wadge-completeness of `Fin` and `P₃`; completeness of `Fin_ω` and `Cof`; limit lemma; Ki–Linton | `External input` |
| Block-level numerical instances of the reductions (below) | `Finite certificate` |
| `b ≥ 3`, upper-bound classes on the real line with `b`-adic rationals, exact difference-hierarchy levels | `Open` (see §8) |

`scripts/phase45_wildcard_sonnet.py` verifies, in exact arithmetic (the `S = 40`-bit digit truncation of each orbit point satisfies `0 ≤ yₙ − aₙ/2^S ≤ 2^{-S}`, so by Lemma 1 the exact discrepancy of the truncated multiset gives an enclosure `[lo, hi]` of `D_N` of width `2^{2−S}`; every inequality is certified on the safe endpoint, `lo` for lower bounds and `hi` for upper bounds, without relaxation):

1. **L1** the optimized `O(N log N)` extremal routine equals the quadratic rational reference formula exactly (80 random dyadic multisets with ties), and the reference formula equals a brute-force supremum over a `1/(2m)` grid (60 random configurations with ties and points at 1, error window `[0, 1/(2m)]`). The formula takes the spread of a consecutive group for the positive excess and the gap between endpoint points or the sentinels `0, 1` for the deficit; ties cannot make a candidate exceed the supremum, and a group containing points at 1 is bounded by the deficit on the complementary initial interval;
2. **L2** the `2δ` Lipschitz bound on 200 random perturbations;
3. **L3** de Bruijn words of order `1..12` (each word exactly once), the bound `D ≤ 2^{1−r}` for `q`-fold blocks with random continuations (`r = 2..8`, `q = 1,2,3,5`), and the all-1s continuation example `00110 1^∞` (points `7/32, 7/16, 7/8, 3/4`, cell counts `(1,1,0,2)`, `D ≤ 1/2` still, and one point per cell for the continuations `1^M 0 1^∞`);
4. **L4** `D({1/3,2/3}) = 2/3` (within `2^{1−S}` on the truncation) and the finite-prefix perturbation;
5. **R1** `D_N ≥ 1 − 2/(k+1) − 2^{-k}` at the explicit `N` for `k = 3,5,6,7,8` (`N` up to `70136`); the `Fin` case with the certified enclosure inside `[2/3 − (s+1)/N, 2/3 + (s+1)/N]`; and the de Bruijn tails of order `r = 3,4,5` with the certified bound `D_N ≤ 2^{1−r} + (s + 2^r)/N` at `N = 700, 1500`;
6. **R2** `D_N ≤ 1/(k+1) + 2^{1−r}` at `N = L + q2^r` for the firing stages (upper endpoint, no slack), `q2^r ≥ kL`, and the `Fin` case;
7. **R3** the diagonal enumeration (a finite instance: injective on 2000 stages, covers 38 diagonals; the firing pairs sit at stages `4, 5, 7`); at the three burst stages `t = 4, 5, 7` (rows `1, 2, 1`, `N = 276, 1935, 145055`): burst fraction `≥ 2^{-m-1}`, `D_N ≤ 1 − 2^{-m-2}` (the exact upper endpoints round up to `0.673, 0.815, 0.747` at three decimals, against the bounds `0.875, 0.9375, 0.875`), the unrelaxed chain bound `D ≤ 1 − frac(1 − 2^{1−r})`, and the lower endpoint `lo ≥ 1 − Bad/N − 2^{-t}` at the end of every filler `t = 1..7`;
8. **E** finite toy instances of the index-set maps: `Fin` from toy c.e. sets (finite, infinite) and the `m`-th-complement rows for a coinfinite and a cofinite set (row stabilisation vs. changing at every stage).

These are consistency certificates for the finite blocks; they do not replace the asymptotic proofs (which concern infinite sequences), and they do not test the `r_t → ∞` regime since the lengths needed are astronomical. The embedded AST audit and an independent scan find no float or complex literals, true division, negative literal powers, or literal-true check arguments.

## 8. Negative findings and limits

- **Rediscovery (§0).** The Thue–Morse limiting discrepancy is GF-279. I record only an independent numerical agreement.
- **Cantor space and the real line.** The reductions land on sequences that are not eventually constant, hence on non-dyadic reals, where the digit-value map `x ↦ Σ xₙ 2^{-n}` is continuous and agrees with the digit-sequence quantities. Composing it with `f₁, f₂, f₃` transfers **hardness** to the real-line sets: the reductions only need that continuous map and agreement on the images. The *upper bounds* were proved on digit sequences; on the real line with `b`-adic rationals included (a countable set, two expansions each) the upper-bound classes need not be literally preserved, and I have not worked this out, so I do not state the real-line upper bounds as a theorem.
- **Base 2 only.** The same construction should work over any alphabet (de Bruijn words over `b` symbols; the periodic de Bruijn tail of the Threshold remark replaces `(0 1)^∞`), but I did not verify it and do not claim it.
- **Thresholds.** `{D⁺ < c}` is `Σ⁰₂`-hard for every `c ∈ (0,1]` (Threshold remark in §4); the matching upper bound for `c < 1` and exact completeness of `{D⁺ < c}` for `c < 1` are not proved here.
- **Other classes.** Simple normality is `Π⁰₃`-complete by Ki–Linton (`External input`). For disjunctive nonnormality the expression gives only an upper bound: disjunctivity is `G_δ` and nonnormality is `Σ⁰₃`, so the class lies in `Σ⁰₃`; no exact difference-hierarchy level is proved, and none for `{D⁻ > 0} ∩ {D⁺ < 1}`.
- **No consequence for named constants.** Nothing here decides `D⁺(ln 2; 2) < 1`, normality of `π`, or any benchmark. Hardness theorems of this kind constrain *recognition procedures on codes*, not individual explicit numbers (an explicit number may well be decided by a special argument).

## 9. Suggested registry entry (for the coordinator; not written)

- Family: `AC` (limitations). Title: *Exact Borel complexity of the discrepancy classes: `{D⁺<1}` and `{D⁻>0}` are Σ⁰₂-complete, `K₂` is Π⁰₃-complete (a second proof of a Ki–Linton consequence), and `D^±` are not limit-computable under a two-value promise*. Evidence: `Paper proof` with `External input` (completeness of `Fin`, `P₃`, `Fin_ω`, `Cof`, limit lemma, Ki–Linton) and `Finite certificate` (script).
- Related: AC-11, GF-49, GF-279. Authorises zero benchmark status changes.
- Lean follow-up (optional): the computable-reduction layer `ComputableNormalityUndecidability.lean` (AC-11) already has `s-m-n`/switching infrastructure that could host `Fin ≤ {D⁺<1}`; the combinatorics of Lemma 3 would need a fresh formalisation.

**Cross-provider AI review is not independent human peer review.** Nothing here has been checked by a human specialist, and the descriptive-set-theoretic statements in particular should be read by one before any publication use.
