# Phase 50 · R-A1-Sonnet · Adversarial review of the A1 log 2 numerator note

**Reviewer:** R-A1-Sonnet (Claude Sonnet 5.5, Anthropic).
**Authors reviewed:** Sol (Codex / OpenAI).
**Targets:** `notes/phase50/w1-a1-log2-numerator-sol.md` and `scripts/phase50_a1_log2_numerator_sol.py`.
**Cross-checked against:** `notes/phase50/w1-e-discovery-transfer-neon.md`, `docs/atlas/barriers.toml` (BA-219, BA-221), and the cited Phase 43/45/47/48 notes.

> **Scope of this review.** This is a **cross-provider AI review**. It is **not independent human peer review** and does not change any evidence label, registry entry or benchmark status. My own computations (§6) are **Finite certificates** of the same kind as the author's replay. They are not proofs.

## Verdict: **Accept with minor fixes**

I found **no Critical and no Major findings**. Every claim I re-derived or recomputed held up:

- the polynomial identities,
- the quadrature weights,
- both thresholds, `5/48` and `√5−2`,
- the zero-avoiding witness,
- the Taylor/Legendre algebra,
- the transfer constants,
- the BA-221 defect,
- the dual-mode replay.

There are 6 Minor and 4 Nit findings. They concern precision of statements, the strength of the replay evidence, and cross-references to Neon's later result. None changes a stated conclusion.

---

## 1. The `1/25`, `5/48` and `√5−2` tests (cross-checked against Neon)

I recomputed everything symbolically (sympy, exact in ℚ(√2) and ℚ(√5)) and, where relevant, numerically.

### 1.1 Supplied `1/25` test (§2, `P_d`)

| Item | Result |
|---|---|
| `(u−a)(1+u)³` cosine coefficients, `a=1/√2` | `0.10723, 0.59835, 0.93934, 0.57322, 0.125`, matching the note's `15/8−5a/2, (13−15a)/4, (4−3a)/2, (3−a)/4, 1/8` |
| Mean `μ = 5(2−√2)/64` | `0.045765`, so `μ/(1−μ) = 0.04796 > 1/25` and `26μ = 1.19 > 1` ✓ |
| Sign and ceiling | `P_d ≤ 0` for `u ≤ a`; the factors are increasing on `[a,1]` with maximum `8(1−a)` ✓. `I_d` ⟺ `u ≥ cos(π/4) = a` ✓ |
| Shift identity | `F_4(N)−F_1(N) = (e(4^N x)−e(x))/N` ✓ (bound `2/N`). `e(−4c_d) = e(−(d+½)) = −1` ✓ |

### 1.2 Optimal-mean quartic `Q` and the "sharpened" `5/48`

**Coefficients.** `Q = (u+1)(u−a)(u−b)²` with `b = −a/2`.

| Item | Result |
|---|---|
| `C0..C4` | `0.099112, 0.286612, 0.3125, 0.25, 0.125`, matching the note ✓ |
| `M = Q(1)` | `(5−a)/4 = 1.07322` ✓ |
| `C1+C2+C3+C4 = M−C0` | ✓ |

**Quadrature.** For the 4-node Haar quadrature on `−1, b, a, 1`:

- The Lagrange numerators `−(1+a)/4, a/2, b/2, (1−a)/4` and their denominator signs are right; I re-expanded each by hand.
- The nodal polynomial has mean `−1/8 − ab/2 = 0` since `ab = −1/4`, so exactness extends to degree 4 ✓.
- The weight of the node `u=1` is `C0/M = 0.0923495` ✓.

**Independent LP check (scipy HiGHS).** The maximum mean over all degree ≤4 trigonometric minorants of a quarter interval is:

| Class | LP maximum |
|---|---|
| Cosine-only (symmetric) | `0.0923495313` |
| Full cosine+sine (non-symmetric) | `0.0923495282` |
| Claimed `(3−2a)/(4(5−a))` | `0.0923495156` |

This confirms the **optimal-mean claim** and the symmetrization step.

**Zero count.** The uniqueness argument counts as follows:

- center double zero: 2
- `π` double zero: 2
- `±θ_b` double zeros: 4
- `±π/4` simple zeros: 2

That is 10 zeros against a maximum of 8 for a nonzero degree-≤4 trigonometric polynomial ✓.

**Thresholds** (`K_d = |C1 e(−c_d) − C4|`):

| Digits | `K_d` | `C0/(K_d + 9/16)` | Required | Margin |
|---|---|---|---|---|
| `d = 1,2` | `0.385276` | `0.104573` | `5/48 = 0.104167` | +0.39% ✓ |
| `d = 0,3` | `0.217037` | `0.127142` | `1/8` | ✓ |

The phase bookkeeping `cos(2πc_d) = ±a` for `d∈{0,3}` / `{1,2}` is correct.

The ratio `C0/(M−C0) = (3−2a)/(17−2a) = 0.10175 > 1/10` ✓. The duality argument (remove the centre atom and renormalize to get a measure off the open interval with all four centred moments equal to `−C0/(M−C0)`) is valid for every degree-≤4 minorant, whatever its `M`.

### 1.3 Sharp `√5−2` threshold and the zero-avoiding witness

| Item | Result |
|---|---|
| `G = (u+1)(u−½)(u+v)²`, `v = (σ+1)/4` | coefficients `g0..g4 = 0.279508, 0.577254, 0.452254, 0.279508, 0.125` match the note ✓ |
| `g0 − σ(g1−g4+g2+g3)` | exactly 0 in ℚ(√5) (sympy) ✓ |
| `e(−4c) = −e(−c)` for `c = 1/6` | ✓ |
| `G` vs `[0,1/3)` | `u ≥ cos(π/3) = ½` ✓; `G` vanishes at the endpoints; `G ≤ M0 = (1+v)²` by monotonicity on `[½,1]` ✓ |

**Lookahead step** (`b_L = (1−4^{−L})/3`):

- A phase below `b_L` forces a zero within `L` digits ✓.
- `G ≤ M0·1_{[0,b_L)} + L0·4^{−L}/3` ✓; `1/3 − b_L = 4^{−L}/3` and `G(1/3) = 0`.
- Start counting: each zero is charged by at most `L` starts, and at most `L−1` extend past `N` ✓.
- Hence `f_0^- ≥ (η − L0·4^{−L}/3)/(M0·L)` ✓.

**Avoidance quadrature** (nodes `u = −1, −v, ½`).

Lifting the nodes to the circle gives the fixed point `2/3`, the period-2 pair `7/15 ↔ 13/15`, and the fixed points `0` and `1/3`:

- `−v = cos(3π/5)`.
- `4·(7/15) = 28/15 ≡ 13/15` and `4·(13/15) = 52/15 ≡ 7/15` ✓.
- `7/15 = 0.1313…₄` and `13/15 = 0.3131…₄`.
- `7/15` and `13/15` are symmetric about `1/6` (offsets `+3/10` and `−3/10`) ✓.
- The Lagrange weights come out as `0.262951` (node `−1`), `0.422291` (node `−v`) and `0.314757` (node `½`), summing to 1.

**Equivalence with Neon (`w1-e-discovery-transfer-neon.md`, Theorem 1).**

- The polynomials coincide under `z = −u`. Neon's `(2z+1)(z−1)(2z−(√5−1)/2)²` is Sol's `G` up to a positive factor, since `v = (√5−1)/4`.
- Coefficient ratios are `(g1−g4)/g0 = g2/g0 = φ` and `g3/g0 = 1`, i.e. Neon's `φ, φ, 1` weights with `ℓ¹`-weight `√5+2 = 1/σ` ✓.
- The phases match: `e(−1/6) = −e(−2/3)`, `e(−1/3) = −e(−5/6)`, `e(−1/2) = −1` ✓.
- Neon's coboundary `Q_{4,0} = cos(2π(t−2/3))/√5` is exactly the `F_4 → F_1` identification Sol uses.
- Neon's dual weights are `w_2 = (4√5−5)/15 = 0.262951`, `w_13 = 4 − 8√5/5 = 0.422291` and `w_1 = w_3 = 0.157379`. Sol's node-`½` weight `0.314757` equals `w_1 + w_3`, split equally by symmetry about `1/6`. All three Sol weights agree with Neon's to 15 digits.
- Neon's moments `μ̂(1) = σ e(2/3)`, `μ̂(2) = σ e(5/6)`, `μ̂(3) = σ` match Sol's `−σ e(h/6)` ✓.
- Sol's Chebyshev `T4` moment `+σ` is consistent with `μ̂(4) = μ̂(1)` ✓.
- The stated ln 2 hypothesis (`limsup max_h |F_h^{rat}| < √5−2`) agrees with Neon's §5 ✓.
- Both notes' transfer bounds agree: Sol `2π|h|(1+½log(2N−1))/N` is identical to Neon's `πh(2+ln(2N−1))/N` for `h>0`.

The `√5−2` result is therefore independently reproduced across the two authors. This is as Astra noted in `r-e-fourier-review-astra.md`, and it is still not human review.

**Sharpness proof** (staged word with blocks `2`, `(13)^r`, `3`, `1`). I find no gap in the construction:

- Block lengths proportional to the masses, with the `13` block of even length, give the correct limits.
- Unbounded run lengths of `1, 2, 3` make the word non-eventually-periodic, so `x` is irrational with canonical expansion in `{1,2,3}`.
- A run of `3`s encodes the circle atom at `0`.

---

## 2. Taylor versus Legendre cross numerator, crossover depth, transfer error

### 2.1 Exact algebra

I verified the following (mpmath at 60 digits, exact `Fraction` for the columns):

- `t_k = Σ 2^{−ℓ}/(k+ℓ) ∈ (1/(k+2), 1/(k+1))` (Jensen, convex lower bound; `ℓ=1` gives strict upper bound) ✓.
- `R_{k+1} = 2R_k + 1/(k+1)` ✓.
- `U_m = Σ C(m,j)² 2^j = P_m(3)` (`1, 3, 13, …`) and `V_m` satisfy `(m+1)W_{m+1} = 3(2m+1)W_m − mW_{m−1}` ✓ (the script checks `m ≤ 161`).
- `U_m ln 2 − V_m = ∫₀¹ t^m(1−t)^m/(1+t)^{m+1} dt`. This agrees with numerical quadrature to `10⁻⁵⁸` at `m = 1, 2, 3, 6` ✓.
- Determinant: `m·D_m = (m−1)·D_{m−1}` by the recurrence, so `D_m = 2/m` ✓. Hence `d_{m+1} = 2/((m+1)U_mU_{m+1})`.
- `U_m/U_{m−1} ≥ 3`: the induction closes since `6m−3−(m−1)/3 ≥ 3m ⟺ m ≥ 1`, which the note omits ✓. Then `d_{m+2}/d_{m+1} < 1/9` and `d_{m+1} < E_m < (9/8)d_{m+1}` ✓.
- `E_m < 5^{−m}/U_m` uses `max t(1−t)/(1+t) = 3−2√2 = 0.1716 < 1/5` ✓.
- `H_{k,m}/L_{k,m} = 2^k z_m − R_k = t_k − 2^k E_m`, and its bounds (`1/(k+2) − (9/8)2^k d_{m+1}` etc.) ✓.
- Integrality of `D_kV_m` for `m ≤ k` ✓.
- Prime tag `pH/L ≡ −2^{k−p} (mod p)` for `k/2 < p ≤ k`, `m < p`, `p ∤ U_m` ✓ (`2p > k` leaves the `j = p` summand as the only `p`-pole).
- For `k = 2n`, `m = n`: `4^n E_n < (4/15)^n ≤ 16/225 = 0.0711 < 1/12` for `n ≥ 2`, and `(4/15)^n < 1/(2n+2)` ✓. `n = 1` indeed fails (`4/15 > 1/4`), so the `n ≥ 2` gate is necessary and correct.
- `B_n = 4^n D_{2n} V_n mod D_{2n} U_n`, so `B_n/L = {4^n z_n}` ✓.
- Last-zero converse: `y ∈ [1/16, 1/4)`, and `y − 4^n E_n ≥ 1/32` holds for large `n` ✓.

### 2.2 Crossover depth (§1, "Sharp matching depth")

The Laplace and Gaussian-majorant derivation is correct:

- `λ = 3+2√2`.
- `U_m ~ λ^m √(λ/(4π√2 m))`.
- `d_{m+1} ~ 8π√2 λ^{−2m−2}`.
- `E_m ~ (2π/λ) λ^{−2m}`, using `λ²−1 = 4√2λ` ✓.
- `2^kE_m/t_k ~ λ^{2(s_k−m)}` ✓.

I computed the exact first order `m_*(k)` with `2^k z_m > R_k`, using exact `Fraction` columns, for every `k` from 1 to 360:

- `m_*(k) = ⌈s_k⌉` for **all** `k` with `4 ≤ k ≤ 360`.
- The only deviation is `k = 3` (`m_* = 2`, `⌈s_3⌉ = 1`, `s_3 = 0.9228`), outside "sufficiently large `k`".

So the note's `±ε` window statement is correct, and the empirical depth is exact. See M3.

### 2.3 Transfer error with edge cases `N = 1, 2`

**Analytic.**

- `4^n x = R_{2n} + t_{2n}`, `t_{2n} < 1/(2n+1)` (also at `n = 0`, where `t_0 = ln 2 < 1`).
- `|e(z)−1| ≤ 2π|z|`.
- `Σ_{n<N} 1/(2n+1) = H_{2N} − H_N/2`.
- The integral comparison `Σ_{n=1}^{N−1} 1/(2n+1) ≤ ½ log(2N−1)` ✓.

**Edge cases.**

| `N` | `H_{2N} − H_N/2` (exact) | `1 + ½log(2N−1)` | True `Σ_{n<N} t_{2n}` |
|---|---|---|---|
| 1 | `1.0000` | `1.0000` | `0.6931` |
| 2 | `1.3333` | `1.5493` | `0.9657` |
| 3 | `1.5333` | `1.8047` | `1.1394` |

The `N = 1` bound is tight in the harmonic step (equality `1 ≤ 1`), so the constant `1` cannot be lowered.

**Numerical.** Using exact `R_{2n}` mod 1 and an 80-digit `ln 2`, for `N ∈ {1,2,3,4,8,20,50,200}` and `h ∈ {1,2,3,5}`:

- Chord bound: maximum ratio actual/bound `= 0.371` ✓.
- Signed bound: maximum ratio `= 0.094` ✓.

**Signed second-order form.** I verified the constants:

- `0 < t_{2n} − 1/(2n+2) < 1/((2n+1)(2n+2)) ≤ 1/(2(n+1)²)`.
- `t_{2n}² ≤ 1/(n+1)²`.
- `|e(z)−1−2πiz| ≤ 2π²z²`.
- `Σ_{j≥1} 1/j² ≤ 2`.

These give exactly `(2π|h| + 4π²h²)/N` ✓.

**Differencing identity.** `R_{2n+2} = 4R_{2n} + Δ_n` ✓ and the lag bound `Σ 4^{j−1−ℓ}Δ_{n+ℓ} ≤ (4^j−1)/(2n+1)` ✓.

---

## 3. BA-221 translation defect and BA-219 separation

### 3.1 BA-221

`q = 2^{−n₀}ρ` matches the BA-221 statement (`ρ ∈ D_n^{−1}ℤ`, shifts `R_k + 2^{k−n}ρ`). The defects are all as claimed:

- The Taylor tail is unchanged: `2^k(x+q) − (R_k + 2^kq) = t_k` ✓.
- With `V_m` fixed, `U_m(x+q) − V_m = (U_m x − V_m) + qU_m`, so the **exact defect is `qU_m`** ✓.
- The signed cross difference moves by exactly `−2^kq` ✓.
- With `V_m^q = V_m + qU_m`, we get `z_m^q = z_m + q`. The cross difference, determinant `2/m`, recurrence, `E_m` and `d_m` are all unchanged, and `V_0^q = q` ✓.
- For dyadic `q`, `2^kq ∈ ℤ` for large `k`, so late phases agree while the defect persists. That is consistent with BA-221's "odd part of denom(ρ) > 1" condition for a genuine offset ✓.
- The lattice condition for the shifted columns holds for large `k` because every fixed integer divides `D_k` eventually ✓.

### 3.2 BA-219

The BA-219 witness has digits in `{1,2}` eventually, so phases lie in `[1/3, 2/3]`, which is consistent with `‖2^k y‖ ≥ 1/8` in the atlas entry.

- Phase minus a positive error below `1/12` gives a head phase in `(1/4, 2/3)`. This is outside `[1/32, 1/4)` ✓.
- `Re F_1 ≤ −1/2` eventually, because `cos(2πt) ≤ −1/2` on `[1/3, 2/3]`, so `|F_1| ≥ 1/2 > σ` ✓.
- Anchored-guard separation: the guard along unbounded orders pins `y` within `O(λ^{−2m})` of `z_m`, forcing `y = ln 2`. Under the coset translation of BA-221 it forces `y ∈ ln 2 + ℚ`. Deleting the countable coset from a positive-measure set keeps positive measure ✓.

---

## 4. Independent dual-mode run (Windows, this host)

Commands: `python -B scripts/phase50_a1_log2_numerator_sol.py` and `python -B -O scripts/phase50_a1_log2_numerator_sol.py`, run from the repository root, stdout and stderr captured to separate files in `%TEMP%`.

| Check | `python -B` | `python -B -O` |
|---|---|---|
| Exit code | 0 | 0 |
| stderr | 0 bytes | 0 bytes |
| stdout | 249 bytes | 249 bytes |
| SHA-256 of stdout | `ebe782d6854e6de6faa4f928320f909c7dfeb068a1e860fe7487060f053bba1b` | the same |
| `cmp` of the two stdouts | byte-identical | |

This is the **full** hash and it matches the note. The stdout lines match the note's counts:

- 79 aligned pairs
- 17 guarded Taylor hits
- 684 cross prime tags
- 208 model steps
- 81 tail checks
- 316 head splits
- 2082 prime tags
- 324 lag checks

**AST scan** (`ast.parse`, no execution):

- 0 float or complex constants
- 0 calls to `float`, `complex` or `round`
- 0 `assert` statements
- 0 `__debug__` references
- imports only `fractions.Fraction`, `math.comb` and `math.lcm`

Since there are no `assert`s or `__debug__` references, `-O` cannot change behaviour, and the byte-identical output is expected.

**Dynamic float check (my addition).** The AST scan cannot see `int / int` or `**` with a negative exponent producing a float. I therefore AST-transformed the script so that every `+ − × / **` result was passed through a guard raising on `float` or `complex`, then executed it. The run completed with **3,449,564 arithmetic results, none a float or complex**, and the same three output lines. This supports the note's "zero floats" claim beyond the literal scan. See M5.

---

## 5. Findings by severity

### Critical

None.

### Major

None.

### Minor

**M1. The Taylor-center version of the numerator test needs explicit `n`-thresholds.** (§1, line 48.)

The note says "the same argument applies to `{R_{2n}}`, using `t_{2n}→0`". The forward direction requires `t_{2n} < 1/(2n+1) ≤ 1/12`, i.e. `n ≥ 6`. The script already gates on `n ≥ 6`. The converse direction needs `1/(2n+1) ≤ 1/32`, i.e. `n ≥ 16`, to keep `y − t ≥ 1/32` from `y ≥ 1/16`. This is fine as "all sufficiently late", but the Taylor and Legendre versions have different explicit gates (`n ≥ 6` versus `n ≥ 2`), and the note should state them.

**M2. The "first unresolved location inequality" is equivalent to the open problem it is meant to reduce, and the term-wise equivalence of the two versions is false.** (§1, lines 48–56.)

- The note's own argument shows `[∀N ∃n ≥ N: D/32 ≤ A_{2n} mod D_{2n} < D/4]` ⟺ `[digit 0 occurs infinitely often in ln 2 base 4]`, in both directions. The same holds for the `B_n/L` version. So the inequality is a **reformulation** of open recurrence (consistent with the BA-219 "bypass condition"), not a strictly weaker sufficient condition. Say so in one sentence.
- "Equivalently one may replace the remainder and grid by `B_n` and `L`" is true only as statements about `ln 2` (both are equivalent to infinitely many zeros). It is **not** true term-wise. The two phases differ by `δ_n = t_{2n} − 4^nE_n ≈ 1/(2n)`, and the half-open interval `[1/32, 1/4)` is not stable under this shift: a Taylor phase just below `1/4` can have a Legendre phase just above. The note's sentence "The equivalence concerns unbounded visits" is the right caveat but should be spelled out.

**M3. The replay does not exercise the crossover depth.** (Replay vs §1 "Sharp matching depth".)

The script checks only `λ²−1 = 4√2λ`, not `m_*(k)` against `⌈s_k⌉`. I computed `m_*(k)` for `1 ≤ k ≤ 360` with exact rationals: `m_* = ⌈s_k⌉` for `4 ≤ k ≤ 360`, and `k = 3` is the only deviation. An exact integer-only replay is feasible by comparing `2^k V_m/U_m` with `R_k` and bracketing `s_k` with rational log enclosures. Adding it, or adding a sentence that this claim has no finite replay, would remove the gap between the replay description and the crossover claim.

**M4. Several replay blocks are tautological or vacuous and carry little evidence.**

- The BA-221 "gauge" checks (`fixed_gap == gap − 2^kq`, translated gauge, translated determinant, translated Taylor tail) verify identities that hold by one-line algebra. The shifted-lattice integrality (`D_k·2^kq·U_m ∈ ℤ`) that the note asserts "for all sufficiently large orders" is not replayed (`q = 1/12, −1/20, 1/8` are used for algebra only).
- `check(wrong_model == 79, 'unshifted Legendre excludes periodic avoidance control')` is trivially true: `2/5` is about `0.29` from `ln 2`, while the Legendre bracket has width `~λ^{−2m}`.
- The note describes the replay as covering "gauge defects" and "ray splits", which is accurate. The evidence labels already limit these to a **Finite certificate**, so this is a wording issue, not an error. Consider labelling such blocks as consistency checks.

**M5. The "zero floats" evidence is weaker than it looks.** (Note, last paragraph.)

An AST scan for float literals, `float()` calls and `assert` statements does not detect `int / int` true division. The claim is nonetheless true, as the dynamic guard run in §4 shows (3,449,564 results, none float). Either add such a guard to the replay or reword the claim to "no float literals, calls or asserts".

**M6. No cross-reference from the `5/48` and `1/8` results to Neon's stronger bounds.** (§2; abstract.)

- All-digit: Neon proves `τ*(4,1;{1,2,3}) ≥ 2472/15445 > 4/25` through a 5-step coboundary and De Bruijn certificate, with upper bound `≤ 413/2500`. Sol's `5/48 = 0.10417` is consistent (`5/48 < 0.16 < 0.1652`) but about 1.5 times weaker.
- Digit `0` alone: Sol's `Q`-polynomial gives `1/8`, while Sol's own §3 gives the sharp `σ` and Neon also gives an elementary `1/6` without any coboundary.
- `5/48` is a rounded value below the polynomial's own exact threshold `C0/(K+9/16) = 0.104573`. This is fine, but say it.
- A short pointer to Neon's Theorem 2 (and a sentence that `1/10` is optimal only for the independent-moment triangle test) would prevent readers from taking `5/48` as the Phase 50 state of the art. It would also avoid giving the impression that `1/10` is the best possible ratio once `F_4 ≈ F_1` and coboundaries are allowed.

### Nit

**N1. Wrong attribution in §3, last paragraph.** "the lookahead proof shows `limsup J_N ≤ 0` there" is true but follows more directly: `G ≤ 0` on phases in `[1/3, 2/3]`, so `J_N ≤ 2g4/N`. The lookahead lemma is not needed (and it gives `liminf`).

**N2. Compressed proofs.** The `Paper proof` label is accepted. I checked the steps below, and they are standard and correct, but they are compressed enough that a reader must redo them:

- the induction behind `U_m/U_{m−1} ≥ 3`,
- the block-rounding estimates in the avoidance construction,
- the Laplace/dominated-convergence step for `E_m` (the majorant `(1 − 2√2(1−cosθ)/λ)^m ≤ exp(−…)` needs `1 − 2√2(1−cosθ)/λ ≥ (3−2√2)/λ > 0`).

**N3. Script robustness.**

- `Quadratic.__gt__`'s mixed-sign branch silently assumes a non-square radicand (true for 2 and 5).
- The class defines `__eq__` without `__hash__`, and no `__lt__`, `__le__` or `__ge__`; `<` works only through reflected `__gt__`.
- `prime()` iterates `range(2, p)`.

None of this affects the results.

**N4. Unverified statements.** I did not verify, and cannot from the files:

- the statement that "the arithmetic research catalogue reported a missing data root",
- the `O(n₀/N)` extra error claim for translated heads starting at `k = n₀`,
- the Phase 43 Theorems B1.2/B1.4 and Phase 45 Theorem 4.4 content beyond confirming that they exist and that the seed convention (`3 ∤ m` for binary rays) matches `s(j) = j/3^{ν₃(j)}`.

The cited Phase 47 §§2–3 and Phase 48 §§3–4 headings also exist.

---

## 6. What I did and did not do

**Done (all read-only on the repository):**

- Read both target files, Neon's note (lines 1–209), the BA-219/BA-221 entries in `docs/atlas/barriers.toml`, and the OB-12 occurrence entry (ln 2, radix 4, every digit).
- Ran the replay twice, plus an AST scan and a float-guarded dynamic execution.
- Wrote sympy, mpmath and scipy checks in `%TEMP%\rev` (outside the repository), as summarised above.

**Not done:**

- No file other than this one was created or edited.
- No git command and no `lake build` were run.
- Lean artefacts were not consulted (the note makes no Lean claim).
- No human peer review was performed, and none is claimed.
