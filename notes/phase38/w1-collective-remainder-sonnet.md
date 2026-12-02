# Phase 38 · Wave I · Track E — Collective Remainder Theory, Entropy Approximation and the Information Geometry of Representations (Independent Sonnet Approach)

**Agent:** `W1-E-Sonnet` (Claude Sonnet 5.5, high). **Base commit:** `780f4fb`.
**Verification script:** [`scripts/phase38_collective_remainder_sonnet.py`](../../scripts/phase38_collective_remainder_sonnet.py) — standard library only, AST-audited for zero float literals, zero `float()` calls, no `math` import; `python -B scripts/phase38_collective_remainder_sonnet.py` exits `0` in about 25 s; counters **9,927,472 `[exact]`** (dominated by the exhaustive transducer sweeps), **29 `[finite]`**, **20 `[encl]`**.
*Cross-model review is not independent human peer review.* Nothing here modifies `docs/registry/`, `docs/benchmarks/`, `docs/atlas/`, `README.md` or `site/`. Finite digit statistics are finite measurements only.

**Evidence labels.** *Paper proof* (written proof, not kernel-checked); *Finite certificate* (exact finite computation, in the script); *External input* (published theorem used as a black box); *Conditional*; *Open*. Nothing in this note is *Kernel-verified*; where a cited registry result is, I say so.

---

## 0. Headline, scope, honest status

| # | Result | Label | Status |
|---|---|---|---|
| E5.1 | **Additive entropy inequalities.** For `x = y + z`, every start set, every `L`: `H(y^L) ≤ H(x^L) + H(z^L) + log 2` (all three roles). Hence `dim(x) ≥ dim(y) − Dim(z)`, `Dim(x) ≥ Dim(y) − Dim(z)`, `dim(x) ≤ dim(y)+Dim(z)`, `Dim(x) ≤ Dim(y)+Dim(z)`; for every joint limit measure `|h(μ_x) − h(μ_y)| ≤ h(μ_z)` | Paper proof (+ Finite certificate of the finite form) | unconditional; **immediate consequence of known ideas — no novelty claimed** (§9) |
| E5.2 | `x = y_m + z_m`, `y_m` normal, `inf_m Dim(z_m)=0` ⇒ `x` normal; sharp (`dim(x) = 1 − Dim(z)` attained) | Paper proof | unconditional |
| E5.3 | Quantitative floors: every limiting `q`-word law of `x` is within total variation `√(qΔ/2)` of uniform, and `limsup D_N(x) ≤ min_q [2b^{-q} + √(qΔ/2)]`, `Δ = (1−dim y + Dim z) log b` | Paper proof + Finite certificate (`D ≤ TV + 2b^{-q}`) | unconditional |
| E5.4 | Moving windows: all inequalities hold for any common start set; prefix `Dim(z)` controls a window of proportion `θ` only with loss `1/θ`; the loss is real (zero-prefix-dimension number with a full-entropy window family) | Paper proof | unconditional |
| E1–E2 | **Four-level transfer table** (§3) and finite-aggregation theorem `|dim x − dim y| ≤ Dim R ≤ J ≤ Σ Dim z_j` with `J` the joint entropy rate; ℚ-affine classes count once | Paper proof + Finite certificate | unconditional |
| E6 | `d_b(x,y) = Dim_FS(x−y)` is a translation-invariant pseudometric on `ℝ` with kernel `𝒟_b`; ℚ-affine maps are isometries; irrational scaling is not well defined on `ℝ/𝒟_b`; `d_b` is **uniformly continuous in the discrepancy pseudometric** `d⁺` of OP-05 with an explicit modulus (`K_b ⊊ 𝒟_b`), not conversely; **the lower-dimension version violates the triangle inequality**; completeness **Open** | Paper proof | unconditional except completeness |
| E7 | Nested normal decomposition obstruction: if all consecutive finite sums of `Σ y_j` are normal, `Dim(R_m)+Dim(R_n) ≥ 1` for `m≠n`, so **at most one tail has `Dim < 1/2`** and `liminf_m Dim(R_m) ≥ 1/2`; same for the discrepancy pseudometric; family version `Dim(z_m) < γ/2` for at most one `m` | Paper proof; SY-08 reconstruction (cited); CR-07 blocks `Finite certificate` | unconditional theorem; applicability to CR-07 blocks **Conditional** on a statement certified only on 576 blocks |
| E8 | Dense-support deterministic remainders: bounded-coefficient transducer compression; **B-free constants** (squarefree etc.) have `dim = Dim = 0`; rational-grid concentration; typical-language bound; why none of this reaches the CR-07 tails | Paper proof + Finite certificate | unconditional for the stated classes; the CR-07 tails stay **Open** |
| E9 | Cancellation forces information dependence: `H(z_2^L ∣ z_1^L) ≤ H(R^L) + log 2`; dimension-profile conservation `|Dim z_1 − Dim z_2| ≤ Dim R`; minimal (circuit) cancellations of jointly normal rays; Stoneham coefficient pair; cyclotomic cell partial cancellation; Möbius–Lambert *does not qualify* | Paper proof + Finite certificate | unconditional |

**What is NOT established.** Normality, `D⁺<1`, or any dimension bound for `ln 2`, `π`, `e`, … — nothing here changes a benchmark. Completeness of `(ℝ/𝒟_b, d_b)`; closure of `𝒟_b` under multiplication; whether the constant `1/2` of E7 is attained for infinitely many tails; normality of all CR-07 consecutive blocks; any bound for `Dim_FS` of a CR-07 tail. All **Open**.

**Flags for the coordinator.**
1. The assignment cites "Doty–Lutz–Nandakumar 2011". The paper (*Finite-state dimension and real arithmetic*) is ICALP 2006 / *Information and Computation* **205** (2007); I could not match a 2011 version. I cite 2006/2007. Becher–Heiber–Slaman (2015) constructs a computable absolutely normal Liouville number and is not a source for any inequality used here.
2. CR-06 is an *iff* test and `T₂₀+T₂₈+T₃₅` is **not** binary normal, so the CR-07 decomposition does **not** automatically have all finite sub-sums normal; only ordered partial sums are certified by the registry. See §6.
3. I could not read the full text of Bergelson–Downarowicz (arXiv:2506.12929); I rely on the repository's Phase 18/32/35 source notes and on a search abstract that places the addition inequalities for lower/upper orbit entropy in their Proposition 4.9. Wording of that proposition is **unverified by me**.

---

## 1. Conventions and external inputs

Fix an integer radix `b ≥ 2`. For real `x` let `x₁x₂…` be the greedy base-`b` digits of `{x}`; `x_{n+1} = ⌊b{bⁿx}⌋`. For a finite start set `W ⊂ ℕ₀` and `L ≥ 1` let `P_W^L(x)` be the law of `(x_{i+1},…,x_{i+L})` for `i` uniform on `W`, and `H_W^L(x)` its Shannon entropy in nats. Prefix windows are `W=[0,N)`. `dim = dim_FS`, `Dim = Dim_FS`.

* **EXT-1 (block-entropy characterization).** `dim(x) = lim_L liminf_N H^L_{[0,N)}(x)/(L log b)` and `Dim(x)` is the same with `limsup` (Dai–Lathrop–Lutz–Mayordomo 2004; Bourke–Hitchcock–Vinodchandran 2005; Case–Lutz 2021 for aligned vs sliding windows).
* **EXT-2.** `x` is normal in base `b` iff `dim(x)=1` (Schnorr–Stimm 1972; Bourke et al. Thm 6.1).
* **EXT-3.** `dim` and `Dim` are invariant under `x ↦ qx + r` for `q ∈ ℚ∖{0}`, `r ∈ ℚ` (Doty–Lutz–Nandakumar). Lemma 2.3 below reproves the inequality `Dim(qx+r) ≤ Dim(x)` and its `dim` analogue in the present window language.
* **EXT-4 (Wall 1949).** Normality is invariant under nonzero rational scaling and rational translation.
* **EXT-5.** Rauzy 1976 and Bergelson–Downarowicz identify the translations preserving normality of every normal number with the *deterministic* numbers (zero upper noise / zero entropy of every limiting empirical measure). Lemma 1.2 below shows that "zero entropy of every limit measure" is exactly `Dim = 0`; I therefore **define** `𝒟_b := {z : Dim_FS(z)=0}` and use EXT-5 only for the identification of this class with the Rauzy/BD class.

**Lemma 1.1 (every window length floors the dimension).** For every `L`: `liminf_N H^L_{[0,N)}(x)/L ≥ dim(x) log b` and `limsup_N H^L/L ≥ Dim(x) log b`.
*Paper proof.* Write `L' = qL + r`. Splitting the `L'`-window into `q` shifted `L`-windows and one `r`-window, subadditivity gives `H^{L'}_N ≤ q·H^{L}_{N}(\text{shifted starts}) + r log b`; the shifted start sets `[jL,N+jL)` differ from `[0,N)` in at most `L'` elements, so (Fannes) the entropies differ by `o(1)` as `N→∞` for fixed `L'`. Hence `f(L') ≤ f(L) + L log b / L'` for `f(L)=liminf_N H^L/L`, so `limsup_{L'} f(L') ≤ f(L)` for every `L`; the limit of EXT-1 exists and equals `inf_L f(L)`. Same for `limsup`. `∎`

**Lemma 1.2 (limit measures; repaired per `R4-Sol` E1).** Let `Λ(x)` be the set of weak-\* limits of the empirical shift-orbit measures of the digit string. Each `μ ∈ Λ(x)` is shift invariant and `dim(x) log b = inf_{μ∈Λ(x)} h(μ)`, `Dim(x) log b = max_{μ∈Λ(x)} h(μ)`.
*Paper proof.* Cylinder frequencies along a subsequence converge, so `H^L(μ)=lim H^L_{N_i}`. Commuting the two infima over `L` and `μ ∈ Λ(x)` gives `dim(x) log b = inf_L min_{μ∈Λ(x)} H^L(μ)/L = inf_{μ∈Λ(x)} inf_L H^L(μ)/L = inf_{μ∈Λ(x)} h(μ)` (the infimum need not be attained: by Pfister–Sullivan saturation, a compact connected union of segments `[μ_j, ν]` with `h(μ_j) = (log b)/j → 0` has `inf h = 0` while every element has positive entropy). For the maximum, choose `μ_k ∈ Λ(x)` maximizing `H^k/k` and take a weak-\* limit point `μ* ∈ Λ(x)`; the fixed-length splitting argument of Lemma 1.1 yields `H^m(μ*)/m ≥ lim_k max_Λ H^k/k` for every fixed `m`, so `h(μ*) = Dim(x) log b` is attained. `∎`

---

## 2. The carry lemma and the finite-window inequalities

**Lemma 2.1 (carry reconstruction).** Let `x = y + z`. Put `ε_n = 1` if `{bⁿy}+{bⁿz} ≥ 1`, else `0`. Then
```math
x_{n+1} = (y_{n+1}+z_{n+1}+ε_{n+1}) \bmod b, \qquad ε_n = \mathbf 1\{\,y_{n+1}+z_{n+1}+ε_{n+1} \ge b\,\}.
```
Consequently `(y_{i+1},…,y_{i+L})` is a function of `(x_{i+1..i+L}, z_{i+1..i+L}, ε_{i+L})`; recovery runs from the right end by `y_n = (x_n − z_n − ε_n) mod b`.
*Paper proof.* With `s_n={bⁿy}+{bⁿz}` one has `s_n = (y_{n+1}+z_{n+1}+s_{n+1})/b`; write `s_{n+1} = ε_{n+1} + s'`, `s' ∈ [0,1)`. Then `s_n ≥ 1` iff the *integer* `y_{n+1}+z_{n+1}+ε_{n+1} ≥ b`, and `{bⁿx} = {s_n}` gives the digit formula. No edge case arises because the digits are those of the actual reals. `∎`
*Finite certificate.* The script (A1) checks, exhaustively for `(b,L) ∈ {(2,7),(3,4),(4,3),(5,3)}`, that `y` is recovered from `(x,z,carry bit)` for every triple; A3 checks the real-number carry against the digit recursion at 4,200 positions with exact `Fraction`s.

**Theorem 2.2 (finite-window triangle).** For every finite start set `W`, `L ≥ 1` and `x = y + z`,
```math
H_W^L(y) \le H_W^L(x) + H_W^L(z) + \log 2,
```
and the same with the roles permuted (`x` from `(y,z)`, `z` from `(x,y)`).
*Paper proof.* The empirical joint law of `(x^L, z^L, ε)` over `i ∈ W` has the empirical laws of `x^L`, `z^L` as marginals and pushes forward to that of `y^L` (Lemma 2.1); `H(y^L) ≤ H(x^L,z^L,ε) ≤ H(x^L)+H(z^L)+log 2`. `∎`
*Finite certificate.* B1: 1,920 exact checks in the **exponentiated** form `E(a) ≤ 2^N E(b) E(c)`, `E = N^N/∏ n_w^{n_w} = exp(N·H)`, on random rational pairs, windows `L ≤ 4`, prefix and moving start sets `[0,60),[0,100),[25,85),[40,130)`, all three role permutations.

**Theorem 2.3 (multi-operand).** If `x = y + z₁+…+z_m` then `H(y^L) ≤ H(x^L) + H(z₁^L,…,z_m^L) + log(m+1)` and `H(x^L) ≤ H(y^L) + H(z₁^L,…,z_m^L) + log(m+1)`.
*Paper proof.* The carry `c_n = ⌊Σ_i {bⁿu_i}⌋` lies in `[0,m]`; `x_{n+1} = (Σ_i u_{i,n+1}+c_{n+1}) mod b`, `c_n = ⌊(Σ_i u_{i,n+1}+c_{n+1})/b⌋`; reconstruct backwards from `c_{i+L}`. `∎`
*Finite certificate.* A2 (exhaustive, `m=3`, carries stay in `[0,3]`) and B2 (150 exact checks of `E(y) ≤ 3^N E(x) E(z₁,z₂)` and its converse).

**Lemma 2.4 (ℚ-affine conditional bound).** Let `z' ≡ (p/d) z + r` with `p,d ∈ ℤ`, `d ≥ 1`, `p ≠ 0`, `r ∈ ℚ`. There is `K = K(b,p,d,r)` (explicitly `K ≤ |p|·d·2(π_r+s_r+1)`, with `s_r,π_r` the preperiod and period of `r`) such that `H_W^L(z') ≤ H_W^L(z) + log K` for every `W`, `L`.
*Paper proof.* (i) Multiplication by `p>0`: with carry `c_n = ⌊p{bⁿz}⌋ ∈ [0,p−1]`, `(pz)_n = (p z_n + c_n) mod b`, `c_{n−1} = ⌊(p z_n + c_n)/b⌋` — a window of `pz` is determined by the `z`-window and one carry in `[0,p)`. (ii) Division by `d`: `z/d ≡ (z+k)/d` for some `k ∈ [0,d)`; long division with remainder state `ρ_n = (bρ_{n−1}+z_n) mod d` shows a `z/d`-window is determined by the `z`-window and `ρ_i ∈ [0,d)`. (iii) Translation by `r`: the `r`-window at `i` is determined by `i` (for `i < s_r`) or `i mod π_r`, plus one carry. Negation is Theorem 2.2 with `0 = z + (−z)`. Compose. `∎`
*Finite certificate.* B3: for six `(b,p/d,r)` the maximum number of distinct `z'`-windows over all `z = k/b^M` sharing one `z`-window is `3,3,4,4,16,6`, always `≤ K`.

---

## 3. E1–E2: the four levels of cancellation and finite aggregation

Write `x = y + R`, `R = z₁ + … + z_m` (finite) or `R = Σ_{j≥1} z_j` (convergent). `𝒟_b = {Dim = 0}` (EXT-5), `K_b = {z : D_N(z)→1}` (OP-05), `D_N` the extreme interval discrepancy of `z, bz, …, b^{N−1}z`.

* Level 1: `R = 0`. Level 2: `R ∈ ℚ`. Level 3: `Dim(R)=0` (`R ∈ 𝒟_b`). Level 4: `Dim(R) ≤ ε`.

**Transfer table.** ✓ = transfers in both directions; ✗ = fails in general (witness below); entries give what *is* proved.

| property of `x` vs `y` | L1 `R=0` | L2 `R∈ℚ` | L3 `Dim R=0` | L4 `Dim R≤ε` |
|---|---|---|---|---|
| full normality | ✓ | ✓ (Wall) | ✓ (Cor. 3.1) | ✗: only `dim x ≥ dim y − ε`; sharp (§4) |
| `dim`, `Dim` | ✓ | ✓ (DLN) | ✓ equal | `|·| ≤ ε` each |
| every joint limit measure entropy | ✓ | ✓ | equal | `|h(μ_x)−h(μ_y)| ≤ ε log b` |
| membership in `𝒟_b` | ✓ | ✓ | ✓ | ✗ (`Dim x ≤ Dim y + ε`) |
| simple normality | ✓ | **✗** | ✗ | ✗ |
| order-`k` normality, word frequencies | ✓ | **✗** | ✗ | floors only (E5.3) |
| numerical discrepancy limits `D^±` | ✓ | ✗ (unless `R ∈ K_b`) | ✗ | ✗ (bound E5.3 when `y` normal) |
| membership in `K_b` | ✓ | iff `R ∈ K_b∩ℚ` (denominator `∣ b^j(b−1)`) | ✗ (`𝒟_b ⊋ K_b`) | ✗ |

*Witnesses and proofs.*
* **Simple normality is not preserved by Level 2.** Base 2, `y = 2/3 + s`, `s = Σ 2^{-n²}`: adding `s` to `0.1010…` changes the digits only in `O(1)` places around each `n²`, so `y` is irrational and simply normal, while `y + 1/3 ≡ s` has digit frequency `0` for the digit 1. Order-`k` normality: cf. GF-190 (prescribed order-`L` normality with a nonnormal rational translate). Because Level 3 contains Level 2, simple/order-`k` normality also fails at Levels 3–4.
* **Discrepancy.** Level 2: `y=0`, `R=1/3` in base 2; `D_N(0)=1`, `D_N(1/3)→1/2`, consistent with the sharp translation theorem SY-04 (maximum change is `1 − D(R)`). If `R ∈ K_b`, `|D_N(x) − D_N(y)| ≤ 1 − D_N(R) → 0` (SY-04/OP-05) and `K_b` is a group, so `x ∈ K_b ⇔ y ∈ K_b`. Level 3 does not imply this: `1/3` and every Sturmian number lie in `𝒟_b ∖ K_b`.
* **Dimension rows.** Level 2: EXT-3. Levels 3 and 4: Theorem 3.2 below.
* **`K_b ⊂ 𝒟_b`** with an explicit modulus: Proposition 6.4.
* **Lower dimension in `R` gives nothing.** `dim(R)=0` does not control `x`: Example 6.3 produces `u,v` with `dim u = dim v = 0` and `dim(u+v)=1`.

**Corollary 3.1.** If `Dim(R)=0` then `dim(x)=dim(y)`, `Dim(x)=Dim(y)`; in particular `x` is normal iff `y` is.

**Theorem 3.2 (finite aggregation).** Let `x = y + z₁+…+z_m` and `J = lim_L limsup_N H^L_{[0,N)}(z₁,…,z_m)/(L log b)` (joint upper entropy rate). Then
```math
|\dim x - \dim y| \le \mathrm{Dim}(R) \le J \le \sum_j \mathrm{Dim}(z_j), \qquad |\mathrm{Dim}\,x - \mathrm{Dim}\,y| \le \mathrm{Dim}(R).
```
If `z_j = (p_j/d_j) z_{σ(j)} + r_j` (ℚ-affine in a **basis** element `z_{σ(j)}`), `J ≤ Σ_{basis} Dim(z_j)`: ℚ-affinely dependent components count once.
*Paper proof.* `R` is a sum of the `z_j`, so Theorem 2.3 bounds `H(R^L) ≤ H(z^L_{1..m}) + log(m+1)`, giving `Dim(R) ≤ J`; then E5.1 with `x = y + R`. The basis statement is Lemma 2.4 plus the chain rule `H(z₁^L,…,z_m^L) ≤ H(\text{basis}^L) + Σ log K_j`. `∎`
*Sharpness.* `Dim(R) = J = Σ Dim z_j` for carry-free pieces on disjoint deterministic supports (the window of `R` determines every window); `Dim(R) ≪ J` is exactly *cancellation* (§8).
*Additive closure (reconstruction).* `𝒟_b` is a ℚ-vector subspace of `ℝ` containing `ℚ`, closed under `z ↦ bz`, and `K_b ⊂ 𝒟_b`: closure under `+` is Theorem 2.2, under `−` is `0 = z+(−z)`, under rational scaling Lemma 2.4. This is the entropy form of the additive closure of Rauzy's deterministic numbers; GF-103 (guarded translations), GF-141 (rational radix stages with signed errors) and GF-181 (lossless Bernoulli floor transfer) are *finite, arithmetic* refinements with concrete constants and use sparse perturbations (`Dim = 0`) of Level 3 type. Closure under **multiplication** of `𝒟_b` and under infinite sums is not claimed: every real is a convergent sum of `b`-adic rationals, all of which lie in `K_b ⊂ 𝒟_b` — countable subadditivity of `Dim` fails (B-E2 in §10).

---

## 4. E5: the Entropy Approximation Theorem (full synthesis)

**Theorem 4.1.** Let `x = y + z` (real numbers). Then
```math
\dim x \ge \dim y - \mathrm{Dim}\,z,\quad \mathrm{Dim}\,x \ge \mathrm{Dim}\,y - \mathrm{Dim}\,z,\quad
\dim x \le \dim y + \mathrm{Dim}\,z,\quad \mathrm{Dim}\,x \le \mathrm{Dim}\,y + \mathrm{Dim}\,z,
```
and for every subsequence along which the empirical limits of `(x,y,z)` exist jointly, `|h(μ_x) − h(μ_y)| ≤ h(μ_z) ≤ Dim(z) log b`.
*Paper proof.* Divide Theorem 2.2 by `L log b`; take `liminf`/`limsup` over `N`, using `liminf(a−b) ≥ liminf a − limsup b`, `limsup(a−b) ≥ limsup a − limsup b`, `liminf(a+b) ≤ liminf a + limsup b`, `limsup(a+b) ≤ limsup a + limsup b`, then `L→∞` (EXT-1). For limit measures divide the exponentiated cylinder inequality by `L` and let `L→∞`. `∎`

**Corollary 4.2 (the entropy approximation theorem).** If `x = y_m + z_m` for every `m`, each `y_m` normal in base `b`, then `dim(x) ≥ 1 − inf_m Dim(z_m)`. In particular `inf_m Dim(z_m) = 0` ⇒ `x` is normal in base `b`.
*Proof.* Theorem 4.1 and EXT-2. `∎`

**Variants (all Paper proof).**
1. *Nonnormal templates.* `dim(x) ∈ [dim y_m − η_m, dim y_m + η_m]` and `Dim(x) ∈ [Dim y_m − η_m, Dim y_m + η_m]`, `η_m = Dim(z_m)`. If `y_{m_k}` have `(dim,Dim) → (α,β)` and `η_{m_k} → 0` then `(dim x, Dim x) = (α,β)` exactly. The entropy spectra `{h(μ)}` of `x` and `y_m` are `η_m log b`-close in Hausdorff distance (matching joint limits).
2. *Rational-affine invariance.* By Lemma 2.4 the templates may be replaced by `q y_m + r` at cost `log K` per window (constant), so Corollary 4.2 holds with `y_m` replaced by any family in a fixed rational-affine class of normal numbers (also from EXT-3/EXT-4).
3. *Moving windows.* Theorem 2.2 holds for every common start set. If `W_N = [M_N, M_N+N)` and `y` is `W`-normal while `z` has `limsup_N H^L_{W_N}/L ≤ η log b` then `x` has `limsup` window entropy `≥ (1−η)` in the sense of Theorem 4.1. **Prefix `Dim(z)` controls a window only with loss.** Since `P_{[0,M+N)} = (M/(M+N))P_{[0,M)} + (N/(M+N)) P_{[M,M+N)}` and `H` is concave, `H(P_W) ≤ ((M+N)/N)·H(P_{[0,M+N)})`: a window carrying a fraction `θ ≤ N/(M+N)` of the prefix inherits `Dim(z)/θ`. The loss is real: take `z` with random digits only on `[N_k, N_k+√N_k)` (`N_k` growing super-exponentially). Then `Dim(z)=0` (random positions have density `→0` on every prefix) but every window `[N_k, N_k+√N_k)` has full entropy. (This is the same phenomenon as the GF-181 scope remark that sparse-remainder applications hold on prefixes, not arbitrary moving windows.)
4. *Sharpness of Theorem 4.1.* Let `w` be normal and `k ≥ 2`; put `z = −(w|_{kℤ})` (digits `w_n` at multiples of `k`, zero elsewhere, negated). Then `y = w` is normal, `Dim(z) = dim(z) = 1/k` (normality of `w` along the progression `kℤ`), and `x = y+z = w − w|_{kℤ}` has digits `w_n` off `kℤ` and `0` on `kℤ` (digitwise subtraction, no borrow), so `dim(x) = 1 − 1/k = dim(y) − Dim(z)`. With `y = w|_{kℤ^c}`, `z = w|_{kℤ}`, `x = w`: `Dim(x) = 1 = Dim(y)+Dim(z)`. Both outer bounds are attained.
5. *The lower-dimension triangle inequality fails* (Example 6.3), so the lower dimension of `z` cannot replace `Dim(z)` in Theorem 4.1.

**Theorem 4.3 (quantitative consequences).** Let `x = y + z`, `Δ := (1 − dim y + Dim z) log b` (nats). Then for every joint limit `(μ_x,μ_y,μ_z)`:

1. `D_KL(μ_x^{(q)} ‖ U_q) ≤ q (log b − h(μ_x)) ≤ q Δ` for all `q`; hence **Pinsker**: `TV(μ_x^{(q)}, U_q) ≤ √(qΔ/2)`, and every word `w` of length `q` has limiting frequency `≥ b^{-q} − √(qΔ/2)` (for all limit measures, hence `liminf_N` of the frequency of `w` in `x`).
2. **Discrepancy.** For `x` real, every `q`: `D_N(x) ≤ TV(P^{(q)}_N, U_q) + 2b^{-q}`; consequently
```math
\limsup_N D_N(x) \le \min_{q\ge 1}\Big(2 b^{-q} + \sqrt{q\Delta/2}\Big).
```
3. If `y` is normal and `Dim z = η`: `Δ = η log b`, `x` is "`η`-nearly uniform" and `limsup D_N(x) → 0` as `η → 0`. *Worked value:* `b=2`, `η = 1/100`: `Δ ≈ 0.006931`; `q=3` gives every 3-bit word limiting frequency `≥ 1/8 − 0.102 > 0.022`; `q=7` gives `limsup D_N(x) ≤ 0.172`.
4. A bound `≤` per-symbol entropy deficit is the right quantity; there is no lower bound on `D_N` from entropy alone (rationals and Sturmian numbers have `Dim=0` and `D_N` bounded away from 1).

*Paper proof.* (1) By Theorem 4.1 `h(μ_x) ≥ h(μ_y) − h(μ_z) ≥ (dim y − Dim z)log b`. For stationary `μ`, `H^q(μ)/q ↓ h(μ)` so `H^q(μ) ≥ q h(μ)` and `D_KL(μ^q‖U_q) = q log b − H^q(μ) ≤ q δ`; Pinsker. (2) For an interval `I` let `A ⊂ I ⊂ B` be the largest/smallest unions of level-`q` cylinders; `ν_N(A), ν_N(B)` are exact counts of `q`-windows (the point `T^i x` lies in the cylinder of its first `q` digits), so `ν_N(I) − |I| ≤ ν_N(B) − |A| ≤ TV + 2b^{-q}` and symmetrically from below. Pass to a subsequence realizing the `limsup` along which `(x,y,z)` converge jointly. `∎`
*Finite certificate.* C1: 54 exact checks (`D_N` computed exactly over all open/closed intervals with endpoints in the point set, `b ∈ {2,3}`, `q ≤ 3`) of `D_N(z) ≤ TV(P_N^q,U_q) + 2b^{-q}`.

---

## 5. Priority and attribution of E5

* The statement `dim(x) ≥ dim(y) − Dim(z)` is a block-entropy translation of the standard "digitwise sum plus a bounded carry" argument. **Rational** `z` (`Dim z=0`): Wall 1949 for normality, Doty–Lutz–Nandakumar 2006/2007 for both finite-state dimensions. **Arbitrary `z` with entropy language:** Bergelson–Downarowicz (arXiv:2506.12929, Prop. 4.9 as reported by the repository's Phase 18/32/35 notes) give addition inequalities for lower and upper orbit entropy by simultaneous subsequences and joinings, and Rauzy 1976 the characterization of normality-preserving remainders. The Phase 31 note `entropy-transfer.md` and GF-103 (which quotes the Bergelson–Downarowicz joining inequality) already use this circle of ideas.
* **I claim no novelty for Theorem 4.1 or Corollary 4.2.** The items I regard as bookkeeping with possible local value are: the finite-window form with an explicit `log 2` and arbitrary start sets (so moving windows and finite prefixes are covered); the finite-L floor of Lemma 1.1; the quantitative `TV`/`D_N` bound of Theorem 4.3; and the exact sharpness examples. All are immediate once the carry lemma is written down.

---

## 6. E6: information geometry `d_b(x,y) = Dim_FS(x − y)`

**Proposition 6.1 (pseudometric).** (i) `Dim(−z) = Dim(z)`; (ii) `Dim(u+v) ≤ Dim(u)+Dim(v)`; hence `d_b` is a **translation-invariant pseudometric** on `ℝ`, `0 ≤ d_b ≤ 1`, with `d_b(x,y) = 0` iff `x − y ∈ 𝒟_b`. It is a metric on `ℝ/𝒟_b`. Moreover `|dim x − dim y|`, `|Dim x − Dim y| ≤ d_b(x,y)`.
*Paper proof.* (i) Theorem 2.2 with `0 = z + (−z)` and `H(0^L)=0` gives `H((−z)^L) ≤ H(z^L)+log 2`; symmetric. (ii) Theorem 4.1, fourth inequality, which is the carry-transducer addition bound (carry alphabet `{0,1}`). The last claim is Theorem 4.1. `∎`
*Finite certificate.* A1–A3 certify that addition with carry is a bijective-with-one-bit transducer; B1 certifies the finite-window triangle inequality in all roles.

**Proposition 6.2 (operations; repaired per `R4-Sol` E5).** (i) For `q ∈ ℚ∖{0}`, `r ∈ ℚ`: `d_b(qx+r, qy+r) = d_b(x,y)` — ℚ-affine maps are **isometries** (strictly stronger than the Lipschitz constant `|m|` of integer multiplication in the discrepancy pseudometric OP-05); `x ↦ bx` is an isometry (a shift). (ii) Multiplication by an irrational `λ` is **not well defined on `ℝ/𝒟_b`**: with `x=1`, `y=0`, `d_b(x,y)=0` but `d_b(λ, 0) = Dim(λ)`, which is `1` for normal `λ`; so no modulus of continuity exists. (iii) **Closure under products, squaring, and reciprocation all fail (External input + `GF-16`):** Bergelson–Downarowicz (arXiv:2506.12929, §8, Thm 8.2 & Cor. 8.14–8.15) construct binary deterministic numbers whose product is normal and a binary deterministic number whose square has positive entropy (so `𝒟_b` is NOT closed under multiplication or squaring, and a deterministic irrational multiplier need not preserve `𝒟_b`); and `GF-16` gives base-`b` elements of `K_b ⊂ 𝒟_b` whose reciprocals are normal (on the quotient `ℝ/𝒟_b`, squaring and reciprocation also fail in every base: `(x+1)² − x² = 2x+1` for normal `x`, and `1/(x(x+1)) = t` for normal `t>0`). Characterizing which *specific* deterministic irrational multipliers preserve `𝒟_b` remains **Open**. (iv) `d_b` is not continuous for the Euclidean topology, nor the Euclidean topology for `d_b`: `d_b(x + w/bⁿ, x) = Dim(w) = 1` for normal `w` while `w/bⁿ → 0`; and `𝒟_b ∋ k` for every integer `k`, unbounded.
*Paper proof.* (i) Lemma 2.4 and `qx+r − (qy+r) = q(x−y)`. (ii)–(iv) as written. `∎`

**Example 6.3 (the lower dimension is not a pseudometric).** Let `w` be normal, `N_{j+1} ≥ j N_j`, `E = ⋃_k [N_{2k},N_{2k+1})`; `u = w|_E`, `v = w|_{E^c}`. At the prefix `N=N_{2k+2}` the random positions of `u` have density `≤ N_{2k+1}/N_{2k+2}+…→0`, so `dim u = 0`; likewise `dim v = 0`; but `u+v = w` (disjoint supports, no carry) has `dim = 1 > 0+0`. Hence `d̲(x,y) := dim(x−y)` violates the triangle inequality; the strong dimension is the correct distance.

**Proposition 6.4 (comparison with the discrepancy pseudometric, OP-05; repaired per `R4-Sol` E4).** Let `d⁺(x,y) = limsup_N (1 − D_N(x−y))`.
(i) `K_b = ker d⁺ ⊂ 𝒟_b = ker d_b`, strictly (`1/(b+1)` in every base `b`, Sturmian numbers).
(ii) **`d_b` is uniformly continuous with respect to `d⁺` at the diagonal, with modulus** `Dim(z) ≤ Φ(δ)` for `δ = d⁺(z,0)`:
```math
\mathrm{Dim}(z) \le \inf_{\substack{q,m \ge 1 \\ b^{-q} > \delta}}\Big[\frac{\log 2}{q\log b} + m\delta + \frac{H_2(\min(m\delta,1/2))}{m q \log b}\Big] \quad (\text{capped at } 1),
```
which tends to `0` as `δ → 0` (like `log 2/ log(1/δ)`, taking `q ≈ log_b(1/δ)`, `m ≈ δ^{-1/2}`).
(iii) There is **no** converse modulus: in base 2, `d_b(1/3,0) = 0` while `D_N(1/3;2) → 2/3`, so `d⁺(1/3,0) = 1/3` (and in general base `b`, `d_b(1/(b+1),0) = 0` while `d⁺(1/(b+1),0) > 0`).
*Paper proof.* (ii) For large `N` the concentration formula `1 − D = inf_ℓ{1 − Q(ℓ) + ℓ}` (the Phase 19 geometry note) produces an arc of length `ℓ ≤ d_N` containing at least `1 − d_N` of the points `Tⁱ z`, `i<N`. For `b^{-q} ≥ δ` the arc meets at most two level-`q` cylinders, so `≥ 1−δ` of the starts have first `q` digits in a set of two words. For `L = mq`, the window consists of `m` blocks at offsets `qt`; each block is good for all but `δ + qt/N` of the starts; the union bound makes the window "good" (≤ `2^m` words) on all but a proportion `ρ ≤ mδ + o(1)`. Entropy of `P^L` is at most `H_2(ρ) + m log 2 + ρ L log b`; divide by `L log b`. (iii) the example. `∎`
*Consequence.* The identity `(ℝ,d⁺) → (ℝ,d_b)` is uniformly continuous at the origin and, since `d⁺` is a pseudometric and `d_b` a translation-invariant one, everywhere; `K_b` is `d_b`-null so `d_b` descends to `ℝ/K_b`.

**Proposition 6.5 (Besicovitch comparison).** If the digit strings of `x,y` differ in upper density `ρ ≤ 1/2` of positions, `Dim(x−y) ≤ [H_2(ρ) + ρ log(2b−2)]/log b`.
*Paper proof.* The window of `x − y` is a function of (mismatch pattern, the values `x_n − y_n` on mismatches, one borrow bit): on a run of matching digits the borrow is constant (certified exhaustively: A4). Subadditivity and concavity give `H ≤ L H_2(ρ̄) + L ρ̄ log(2b−2) + log 2`. `∎`

**Proposition 6.6 (the sufficient normality criterion).** If `inf_{y ∈ 𝒩^{proved}} d_b(x,y) = 0` then `x` is normal; the set `𝒩_b` of normal numbers is **`d_b`-closed** (a `d_b`-limit of normals has `dim ≥ 1 − d_b(·,·) → 1`) but is **not `d_b`-open** (`Dim` can be `<1` at arbitrarily small `d_b`-distance: Variant 4). The criterion is equivalent to Corollary 4.2; its content lies entirely in *constructing* proved-normal `y_m` with an arithmetically controlled remainder. Cauchy sequences: if `(x_k)` is `d_b`-Cauchy *and* Besicovitch-Cauchy it converges (Proposition 6.5 plus completeness of the Besicovitch space).

**Completeness: Open.** The standard route fails for a structural reason: for `d_b`-summable increments `c_k` one may adjust each `c_k` by an element of `𝒟_b ∩ (small reals)` (`𝒟_b` is dense) to make `Σ c_k` converge in `ℝ`, but `Dim(Σ_{j≥k} c_j)` is **not** bounded by `Σ_{j≥k} Dim(c_j)` (countable subadditivity fails: `w = Σ w_n b^{-n}` is a sum of rationals). Whether a different limit exists is not decided here. `(ℝ/𝒟_b, d_b)` is not separable (a 1-separated family of continuum size exists by a probabilistic Cantor-scheme coding of full-entropy codewords; I give no proof and use no consequence of it).

---

## 7. E7: nested normal decompositions

**Theorem 7.1 (tail obstruction).** Let `x = Σ_{j≥1} y_j` converge, `S_m = y₁+…+y_m`, `R_m = Σ_{j>m} y_j` (`R₀ = x`). Suppose every nonempty consecutive finite sum `y_{a+1}+…+y_n` (`0 ≤ a < n`) is normal in base `b`. Then for `m ≠ n`:
```math
R_m - R_n = y_{m+1}+\dots+y_n \text{ is normal, hence } \mathrm{Dim}(R_m)+\mathrm{Dim}(R_n) \ge \mathrm{Dim}(R_m - R_n) = 1 .
```
Consequently **at most one `m ≥ 0` has `Dim(R_m) < 1/2`**, and `liminf_m Dim(R_m) ≥ 1/2`. In particular **Corollary 4.2 can never be fed by the ordered partial sums `S_m` of such a series**: `inf_m Dim(x − S_m)` can be `0` only at a single index (which is then an exact one-step approximation, not a limit), and `liminf_m Dim(x − S_m) ≥ 1/2`, so the entropy approximation sees at best `dim(x) ≥ 1/2` from these approximants.
*Paper proof.* `R_m − R_n` is a consecutive sum; Proposition 6.1(ii) with `z = R_m`, `z' = −R_n`. `∎`

**Theorem 7.2 (family version, packing).** Let `{y_m}` be reals with `dim(y_m − y_n) ≥ γ > 0` for `m≠n`, `x` any real, `z_m = x − y_m`. Then **at most one `m` has `Dim(z_m) < γ/2`**. Equivalently every `d_b`-ball of radius `r < γ/2` contains at most one point of a `γ`-separated family; so the packing number of `r`-balls (`r < γ/2`) at separation `γ` is `≤ 1`.
*Paper proof.* `z_m − z_n = y_n − y_m`, so `γ ≤ dim(z_m−z_n) ≤ Dim(z_m−z_n) ≤ Dim z_m + Dim z_n`. `∎`
*What cannot be said.* For `r ≥ γ/2` no finite packing bound is claimed: window-entropy counting alone permits unboundedly many (e.g. in the digitwise group `(ℤ/p)^L` there are `p^{L/2}+1` pairwise complementary subspaces of size `p^{L/2}`), and the carry arithmetic is not known to exclude them. **Support-locked model (Paper proof; repaired per `R4-Sol` E7):** for numbers whose digits are supported on *periodic* sets `S_i` (common period `P`, density `s_i = |S_i ∩ [0,P)|/P ≤ r`), note that the naive intermediate bound `Dim(u_i − u_j) ≤ dens(S_i ∪ S_j)` fails in general (e.g., signed ternary-normal differences on even binary digits give `Dim = log 3 / log 4 > 1/2` on density `1/2`), **yet the full-entropy packing bound `K ≤ ⌊1/(1−r)⌋` still holds**: if a residue class mod `P` is absent from `S_i ∪ S_j`, aligning period-`P` chunks at that absent residue yields signed base-`B = b^P` chunk values of absolute value `≤ B/b − 1` (`≤ 2B/b − 1 < B` values per chunk plus one borrow bit), forcing `Dim(u_i − u_j) < 1` strictly! Thus `Dim(u_i − u_j) = 1` still forces `S_i ∪ S_j` to cover all residues mod `P`, so the complements `F_i` are pairwise disjoint and `K · (1 − r) ≤ 1`, i.e. `K ≤ ⌊1/(1 − r)⌋`. At `r = 1/2` the bound is `2` and is attained (D5: `u = w|_{even}`, `v = −w|_{odd}`, `u − v = w`; both have `Dim = 1/2`). D4 verifies the combinatorial count `⌊8/s⌋` exhaustively.

**Reconstruction of SY-08 and the rational-target counterexamples.**
* *BBP rays.* SY-08: `ln 2` (base 2) and `π` (base 16) split into geometric rays such that every finite collection of components is jointly uniform and every nonzero rational combination is normal. So **every consecutive finite sum of the ray series is normal**, and Theorem 7.1 applies to every enumeration of the rays: **the tails of any BBP ray enumeration have `Dim ≥ 1/2` except possibly one**, and `ln 2`, `π` cannot be certified normal by the ordered-partial-sum entropy approximation. (A different family of approximants is unaffected.)
* *Rational targets.* For `R` positive rational and generators `α_i = α_{b,p_i}` (distinct primes `p_i ∤ b`), SY-08 builds `R = Σ c_i α_i` with `e_i = e_{i−1} − c_iα_i ∈ (e_{i−1}/3, 2e_{i−1}/3)`, positive rational `c_i`. All finite sub-sums are normal, but now `R_m = e_m = R − S_m` is **normal** for every `m ≥ 1` (Wall: `S_m` normal, `R` rational): `Dim(R_m) = 1` although `0 < R_m < (2/3)^m R → 0` as a real. The only tail below `1/2` is `R_0 = R` (rational, `Dim 0`) — the exceptional index of Theorem 7.1 realised.
  *Finite certificate (D3):* the script reproduces eight stages for `R = 1`, `b = 2`, `p = 3,5,7,…,23` by exact enclosures of `α_{2,p}` and verifies `0 < e_i`, `e_i` decreasing and `e_8 < 2(2/3)^8`.
  *Moral:* **small as a real number is not small in entropy.** Collective cancellation "at infinity" cannot be detected by any finite stage.
* *Discrepancy form (sharpens the Phase 18 constants).* Under the same hypothesis `d⁺(R_m,R_n) = limsup(1 − D_N(R_m − R_n)) = 1` (a normal number has `D_N→0`); `d⁺` is a symmetric pseudometric satisfying the triangle inequality (OP-05, kernel-verified `asymDist_triangle`), so **at most one tail has `d⁺(R_m,0) < 1/2`**, i.e. `liminf_N D_N(R_m) > 1/2` for at most one `m`. The Phase 18 summation note records `M̄(E_k)+M̄(E_{k+1}) ≥ 1/4` for the mean-circle-distance seminorm and an at-most-one-universal-preserver statement; the constant `1/2` here is for the different quantity `d⁺` and holds for **all** pairs of tails.

**CR-07 (`ln 2 = Σ_{3∤m} T_m`, `T_m = Σ_j 2^{-m3^j}/(m3^j)`).**
* The registry certifies only the **ordered partial sums** `F_K = Σ_{m≤K,3∤m} T_m` as binary normal. CR-06 is an *iff* test (`H_u ≠ 0` for all `u ∈ [S,3S)`), and `T₂₀+T₂₈+T₃₅` is **not** normal (`H_u=0` for the 21 cells `u = 84,…,104` of 70; CR-04's formula `w = R/((p−1)S)` gives atom weight `21/70 = 3/10`; script D1). So not every finite sub-sum is normal, and Theorem 7.1 does not apply to CR-07 outright.
* *Consecutive blocks.* The relevant hypothesis is that every block `Σ_{K<m≤K',3∤m} T_m` is normal. The script (D2) applies the exact CR-06 test to **576** blocks (`0 ≤ K < 22`, `K < K' < 38`; an earlier replay up to `K<70`, `K'<90` covered 3,792 blocks, none failing), and to all ordered partial sums `K < 40`. **None fails.** This is a Finite certificate, not a proof: the parity argument behind the ordered case uses a *unique* maximal 2-adic valuation among the indices, and a block can have ties (e.g. `{10,14}`).
* **Conditional statement:** *if* all consecutive CR-07 blocks are binary normal, then (Theorem 7.1) at most one tail `z_K = ln 2 − F_K` has `Dim < 1/2`: **the strategy "`ln 2 = F_K + z_K` with `Dim z_K → 0`" provably cannot work with the CR-07 partial sums.** I flag this as the sharpest structural consequence of Track E for the `ln 2` programme; it is *conditional* on block normality and leaves every other approximant family untouched.

---

## 8. E8: dense-but-deterministic remainders

GF-182 records that every fixed nonempty CR-07 complementary tail has **density-1 support** of terms (positions `n` whose 3-free part exceeds `K` form a density-1 set). Sparse supports of density `0` give `Dim = 0` easily (digit strings that are `0` off a density-zero set); the question is what survives with dense support. Density of the support does not decide anything: every normal number has dense digit support. The following gives *new arithmetic sufficient conditions* (new to this repository; some ingredients classical) and a precise account of where they stop.

**Theorem 8.1 (bounded-coefficient transducer compression).** Let `c = (c_n)` be integers with `|c_n| ≤ C` and `z = Σ_{n≥1} c_n b^{-n}`. The digit string of `{z}` is the output of a carry transducer reading `c` from the right with carries in `[−C', C']` (`C' ≤ C`), so for every window `H(z^L) ≤ H(c^L) + log(2C+1)`, where `H(c^L)` is the entropy of the `L`-windows of the integer sequence `c`. Hence
```math
\mathrm{Dim}(z) \le \hat h^{+}(c)/\log b,\qquad \dim(z) \le \hat h^{-}(c)/\log b,
```
with `ĥ^±` the upper/lower entropy rates of the coefficient sequence. **If every limit measure of `c` has zero entropy, `z ∈ 𝒟_b` whatever the density of its support.**
*Paper proof.* Same recursion as Lemma 2.1 with the carry `⌊Σ_{m>n} c_m b^{n−m}⌋ ∈ [−C',C']`. `∎`
*Finite certificate.* E4: carries stay in `[0,C]` and the transducer output equals the exact digits (`b ∈ {2,3,10}`, `C ∈ {5,7,12}`, 120 coefficients each).
*Examples with dense support and `Dim = 0`:* Sturmian-coded coefficients (`p(L)=L+1`, E3), Thue–Morse (`p(L) ≤ 4L`, E2), all automatic and regular Toeplitz sequences, and every periodic one (rational). The condition is on **entropy of the coefficient sequence**, not on its support.

**Theorem 8.2 (B-free constants are deterministic; repaired & strengthened per `R4-Sol` E8).** Let `B ⊂ {2,3,…}` satisfy the weaker thinness condition `Σ_{q∈B} 1/q < ∞`, `F_B = {n ≥ 1 : q ∤ n ∀q ∈ B}` and `z_B = Σ_{n∈F_B} b^{-n}` (digits `0/1`, so the digit string is the indicator of `F_B`, or `0^∞` for empty `B` at `b = 2`). Then `dim(z_B) = Dim(z_B) = 0`. This covers `B = {p²}`: the **squarefree constant** (support density `6/π²`), and `B = {p²: p>P₀}` with support density `→ 1` as `P₀ → ∞`.
*Paper proof.* For any cutoff `Q`, let `z_B^{(Q)}` be the periodic indicator of `{n : q ∤ n ∀q ∈ B, q ≤ Q}` (period `P_Q = lcm{q ∈ B : q ≤ Q}`). The discrepancy indicator `e_n = 1[z_B,n ≠ z_B^{(Q)},n]` has upper prefix density at most `ε_Q := Σ_{q ∈ B, q > Q} 1/q` (since multiples of `q` in `[1, N]` number at most `N/q`). Encoding each `L`-window of `z_B` by the periodic phase mod `P_Q` (entropy `≤ log P_Q`) plus the `L`-bit mismatch vector `e_{n+1..n+L}` (whose coordinate-marginal entropy sum is at most `L · H_2(ε_Q)` by subadditivity and Jensen once `ε_Q < 1/2`) gives `limsup_N H^L_{[0,N)}(z_B)/L ≤ (log P_Q)/L + H_2(ε_Q)`. Letting `L → ∞` gives `Dim(z_B) log b ≤ H_2(ε_Q)` for every `Q`, and letting `Q → ∞` (`ε_Q → 0`) proves `Dim(z_B) = dim(z_B) = 0`. `∎`
*Finite certificate (E1, E1b).* For the squarefree constant (prefix `N = 30,000`, `b=2`) the smallest `m` with `H_L ≤ log m` has `bit_length(m)/L = 3/2, 1, 5/6, 7/8, 7/10, 2/3, 9/14` for `L = 2,4,…,14`, against `1` for a pseudo-random control at `L=12`; the window pattern equals the set of positions hit by prime squares at 3,000 starts. This is a *finite measurement*; the proof is the theorem.
*Priority.* The zero entropy of the Mirsky measure of the squarefree flow is classical (Sarnak, *Three lectures on the Möbius function*; Cellarosi–Sinai 2013; Kułaga-Przymus–Lemańczyk–Weiss for B-free systems), and genericity of the indicator for it is also known; combined with Bergelson–Downarowicz's characterization of deterministic numbers this gives the same conclusion. The elementary entropy proof above is self-contained. I did not find the statement "the squarefree constant is deterministic, so it preserves normality of every normal number" in the normality literature, but have not searched exhaustively.

**Proposition 8.3 (rational-grid concentration).** Let `G` be a finite set of rationals. If for every `ε>0` the density of `{n : dist(bⁿz, G) ≥ ε}` is `0` (upper density over prefixes), then `dim(z)=Dim(z)=0`. If moreover `G = {g}` then `z ∈ K_b + ℚ`-type (`D_N → 1`). The support of `z` may be dense (`z = 1/3 + Σ b^{-n_k}`).
*Proof.* Fix `L`, `ε = b^{-L}/2`: off an exceptional set of density `0` the window of `z` at `n` is one of the `≤ 2|G|` words that are the first `L` digits of points of `G` (or a neighbouring cylinder), so `limsup_N H^L ≤ log(2|G|)`; divide by `L`. `∎`

**Proposition 8.4 (typical-language bound; the `GF-192` direction).** If for every large `L` the window law of `x` gives mass `≥ 1−ε` to a language `ℒ_L` with `|ℒ_L| ≤ b^{(1−κ)L}`, then `Dim(x) ≤ 1 − κ + ε + (log 2)/(L log b)`; thus `Dim<1` follows from a *weighted* typical language. I use the weighted Cauchy–Schwarz translation bound GF-192 only as a pointer: it controls translates of a **normal** `y` by a remainder with rational-grid concentration (frequency floors), a different hypothesis from the entropy rates above.

**Where this stops (important).**
1. Theorems 8.1–8.2 need bounded integer coefficients or a hit-structure; the **CR-07 tails** `Σ_{n∈A_K} 2^{-n}/n` have *rational* coefficients `1/n` with period `ord_n(2)` growing with `n` (the cell mechanism of CR-06): a window at position `n` sees a *sum of residues `2^{n+k}/(m3^j) mod 1` of unbounded period*, i.e. the coefficient "sequence" is not a finite-alphabet low-entropy sequence. Nothing in §8 bounds `Dim(z_K)`.
2. By §7 (conditional on block normality), `Dim(z_K) ≥ 1/2` for all but at most one `K`. So the dense-support tails of CR-07 are **not** deterministic and the question "is `Dim(z_K) < 1`" is open.
3. Infinite aggregation: Theorems 8.1–8.2 apply to single series; an *infinite* union of deterministic series can have `Dim 1` (B-E2).

---

## 9. E9: collective cancellation without individual determinism

**Proposition 9.1 (cancellation forces information dependence).** If `z₁ + z₂ = R` then for every start set and `L`
```math
H(z_2^L \mid z_1^L) \le H(R^L) + \log 2,\qquad |\mathrm{Dim}\,z_1 - \mathrm{Dim}\,z_2| \le \mathrm{Dim}\,R,\quad |\dim z_1 - \dim z_2| \le \mathrm{Dim}\,R .
```
For `R = Σ_{j=1}^k z_j` with `k` components, each `Dim z_i ≤ Σ_{j≠i} Dim z_j + Dim R` (polygon inequality).
*Paper proof.* `z₂` is a function of `(z₁^L, R^L, carry)` (Lemma 2.1 with `R = z₁+z₂`); dimension inequalities from Theorem 4.1 with `z₂ = R + (−z₁)`. `∎`
*Consequence (precise form of the "no trivial z₂ = −z₁" demand).* **Every** cancellation of positive-entropy components is, information-theoretically, a relation `z₂ ≈ R − z₁` up to `Dim R` bits per digit. A "genuine" example cannot avoid this; what can be *genuine* is (a) that the two components have independent arithmetic definitions, and (b) that the dependence is supplied by an arithmetic theorem. The script (F2) shows the digit-complement relation concretely: for the Stoneham pair below, the digits of `U` and `V` disagree at `374/375` of 6,000 positions. I list mechanisms with their honest status.

**Example 9.2 (minimal / circuit cancellation with all proper subsums normal — Paper proof, uses SY-08).** Let `A = α_{b,p}`, `B = α_{b,q}` for distinct primes `p,q ∤ b`. By the SY-08 finite compatibility theorem the generators `(A, B)` are jointly uniformly distributed and every nonzero rational combination of `A, B` is normal. Put `z₁ = A+B`, `z₂ = −A`, `z₃ = −B`. Each `z_i` is normal (`Dim = 1`), **every proper nonempty sub-sum is normal** (`z₁+z₂ = B`, `z₁+z₃ = A`, `z₂+z₃ = −A−B`, singletons), yet `z₁+z₂+z₃ = 0` (the dependent output tuple `(z₁, z₂, z₃)` is not jointly uniformly distributed because `z₁ + z₂ + z₃ = 0`). This is a *minimal* three-term cancellation; Proposition 9.1 shows it is optimal (`1 ≤ 1 + 1` etc.). Generalizing to `k` terms with generators `α_i` is immediate.

**Example 9.3 (Stoneham coefficient pair, Level-3 cancellation of two normal numbers — Paper proof + Finite certificate).** For `(b,c) = (2,3)`: `U = Σ_{k≥1} 3^{-k} 2^{-3^k}` (Stoneham's normal number, `2` is a primitive root mod `9`), `V = Σ_{k≥1}(1 − 3^{-k}) 2^{-3^k}`, `λ = Σ_{k≥1} 2^{-3^k}`. Then `U + V = λ` exactly (script F2), `Dim(λ) = 0` (digits `1` on the density-`0` set `{3^k}`; `λ ∈ K₂`), and by Theorem 4.1 `dim V ≥ dim(−U) − Dim(λ) = 1`: **`V` is normal**. Two independent-looking Stoneham series with coefficient functions `3^{-k}` and `1 − 3^{-k}` sum to a deterministic Liouville-type number. Finite measurements (6,000 exact digits): `λ` has 7 ones; all windows `L ≤ 6` of `U` and of `V` occur and no word exceeds 3/2 of its uniform share. *Honest status:* by Proposition 9.1 this is a digit-complement phenomenon, the relation lives in the coefficient identity `3^{-k} + (1−3^{-k}) = 1` and is not deep; it is the cleanest verified instance in a regime where normality is a theorem.

**Example 9.4 (partial cancellation at Level 4 by cyclotomic cells — CR-04/CR-06, Lean-supported registry results, replayed exactly).** `T₂₀,T₂₈,T₃₅` are binary normal; `F = T₂₀+T₂₈+T₃₅` has `H_{84}=…=H_{104}=0` (21 zero cells of 70), so along the prefix lengths `N = S pᵏ` the limiting measure of `2DF` carries an atom of weight `21/70 = 3/10` at `0`; `F` is **not normal** (`D⁺<1`) although every summand has `Dim 1`. This is collective cancellation with **no individual determinism and no determinism of the sum** (GF-177's classification gives rational `(dim,Dim)` with `0<dim<Dim<1` for such `p`-independent combinations; I do not recompute the pair here). **Complete cancellation in this family is impossible for the finite combinations I tested** (no nonzero rational combination of `T_m` has all `H_u=0` in the script's range; I do not claim this in general).

**Non-example 9.5 (Möbius–Lambert — does not qualify).** `Σ_n μ(n)/(b^n−1) = 1/b` (enclosed for `b=2,3,10`) and with `c_±(m) = #{d∣m : μ(d)=±1}`: `c₊(m) − c₋(m) = [m=1]` (verified for `m ≤ 20,000`). So `Z_± = Σ_{μ(n)=±1} 1/(b^n−1)` satisfy `Z₊ − Z₋ = 1/b`, but `c₊, c₋` differ only at `m=1`: the "cancellation" is the single term `1/b`. Their determinism status is **reduced** (`Z_± ∈ 𝒟_b ⇔ W = Σ_{n squarefree}1/(b^n −1) ∈ 𝒟_b`) and **not decided**: the entropy of `W` is open. This is a reduction, not an example.

**Non-example 9.6 (Beatty/disjoint supports with zero-entropy masks; repaired per `R4-Sol` E10).** `⌊nφ⌋` and `⌊nφ²⌋` partition `ℕ` (script F3), so `Σ b^{-⌊nφ⌋} + Σ b^{-⌊nφ²⌋} = 1/(b−1)`; both pieces are Sturmian and deterministic. Note that *disjoint supports alone* **do** permit full cancellation when the masks themselves carry entropy (counterexample per `R4-Sol` E10: in base 3, a binary-normal sequence `a_n` placing ternary digits `a_n` and `1 − a_n` on disjoint supports sums carry-free to `0.111…_3 = 1/2`, with both summands having `Dim = log 2 / log 3`). Restricting to **known periodic or zero-entropy masks** (such as Beatty masks, outside the canonical `(b−1)`-tail) prevents mask-encoded cancellation: the sum window plus the deterministic mask recovers both summand windows, forcing `Dim(sum) ≥ max Dim(piece)`.

---

## 10. Barriers and open problems (Track E)

* **B-E1 (nested normal decompositions).** Theorem 7.1: no series with all consecutive sums normal admits `inf_m Dim(R_m) < 1/2` along two indices; consequently the BBP ray enumerations of `ln 2`, `π` (SY-08) and, *if its consecutive blocks are normal*, the CR-07 decomposition, cannot feed Corollary 4.2.
* **B-E2 (no countable subadditivity).** `Dim(Σ z_j) ≤ Σ Dim(z_j)` fails for infinite sums (normal number = sum of `b`-adic rationals). Corollary 4.2 needs `Dim(z_m)` of the *actual real remainder*; summability of remainder dimensions is not enough.
* **B-E3 (lower dimension).** `dim(u+v) ≤ dim u + dim v` fails (Example 6.3); `d̲` is not a pseudometric.
* **B-E4 (windows).** Prefix `Dim` controls a window only at cost `1/θ`; sparse windows can be full-entropy with `Dim = 0` (§4, variant 3).
* **Open:** (a) completeness of `(ℝ/𝒟_b, d_b)`; (b) characterizing individual deterministic irrational multipliers and radix-specific product/reciprocal closures (binary multiplication and squaring closure fail by Proposition 6.2 and GF-198, and reciprocal closure fails by GF-16); (c) whether `Dim(R_m) = 1/2` can hold for infinitely many tails of a normal-sum series (a family of numbers with pairwise full-entropy differences and all `Dim = 1/2`; my support-locked analysis gives only the sharp pair); (d) normality of every consecutive CR-07 block; (e) any `Dim`/`dim` bound for a CR-07 tail; (f) whether the squarefree-Lambert sum `W` is deterministic.

---

## 11. Verification and reproducibility

`python -B scripts/phase38_collective_remainder_sonnet.py` (about 25 s on Windows, stdlib only) prints per-section results and `SUMMARY: 9927472 [exact] + 29 [finite] + 20 [encl] checks passed; zero floats; exit 0`. Section map: **A** carry reconstruction (Lemmas 2.1, 2.3, Prop 6.5 encoding); **B** exponentiated entropy triangle, multi-operand and ℚ-affine bounds (Theorem 2.2, 2.3, Lemma 2.4); **C** `D_N ≤ TV + 2b^{-q}` (Theorem 4.3); **D** CR-06 blocks, rational-target enclosures, packing (§7); **E** dense-support zero-entropy constants (§8); **F** cancellation mechanisms (§9). The proofs of the asymptotic statements are the written proofs above; the script certifies only the finite lemmas, never an entropy value or a dimension. I ran the script on the local Windows host (pure Python, platform independent); the project's Hail verification gate was not re-run for this note.

*Evidence summary.* Paper proof: all numbered theorems/propositions. Finite certificate: carry transducer sweeps, exponentiated entropy inequalities, `D_N ≤ TV + 2b^{-q}`, CR-06 block replay, rational-target enclosure, packing count, B-free/Thue–Morse/Sturmian window statistics, Möbius and Stoneham identities. External input: EXT-1…EXT-5, Stoneham (1973), SY-08 finite compatibility, CR-04/CR-06, GF-177. Conditional: applicability of Theorem 7.1 to CR-07 (block normality). Open: §10.
*Cross-model review is not independent human peer review.*
