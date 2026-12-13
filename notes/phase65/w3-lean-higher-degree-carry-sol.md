# Phase 65 Wave III higher-degree binary carry

**Kernel-verified.** The [Lean module](../../NormalityChecker/Phase65HigherDegreeCarry.lean) proves the three fractional-part equations and the exact greedy binary carry recurrence, truncation identity, tail series, positivity and explicit polynomial cap. The digital intervals count ordered tuples of one-based binary one-positions, with repetitions. The underlying digits use `wordAt 2 1`, and the support through $V$ has cardinality $S(V)$ given by `wordCount 2 1`.

For every $0\le U\le V$, the kernel verifies
$$
K_d(V-U)\le \sum_{U<j\le V}r_j+C_f(1+S(V)^{d-1}).
$$

| Root | Degree | $K_d$ | $C_f$ | Carry cap $A_f$ |
|---|---:|---:|---:|---:|
| ∛2 | 3 | 3 | 116 | 77 |
| Plastic constant ρ | 3 | 3 | 104 | 66 |
| √2 + √3 | 4 | 12 | 5747 | 5355 |

`interval_excess` retains three quarters of the ordered mass above $d!$ with an explicit error. The reduced-chain theorem gives the exact potential boundary term for nonnegative integer weights. The closed two-step chain $1\to2\to1$ attains the baseline and has zero excess. The closed four-step chain $1\to2\to4\to8\to1$ has weights $(0,0,0,5)$ and attains the three-quarter coefficient with positive excess. The module also verifies both exact rational power comparisons via `norm_num`.

The recurrence truncates the convolution by **total index**. Its exact carry is $2^j(C-\sum_{n\le j}2^{-n}R_n)$. To evaluate at $P_j/2^j$ with $P_j=\lfloor2^jy\rfloor$, `carry_eq_prefix_remainder_add` adds the contributions of tuples whose entries all lie in the prefix and whose total index exceeds $j$. At $j=2$ for ∛2, `cbrtTwo_prefix_remainder_at_two` gives the scaled dyadic-prefix remainder $3/16$, strictly below the integer carry. This is the correction to the dyadic-prefix equality in the implementation brief. [Audited carry argument](w1-h-higher-degree-sol.md) · [Referee report](r1-h-higher-degree-review-opus.md)

**Lean-supported paper proof.** The kernel-verified finite interval theorem supplies the carry input to the composed digit-count bound. The weak-limit transfer to $(K_d\beta_d)^{1/d}$ remains a **Paper proof**. The **Finite certificate** input includes the GF-496 435-leaf quadratic sector cover, used for the quartic threshold through the paper divisor comparison. The transfer and sector exclusions are outside this module’s kernel-verified scope. Cross-model review is internal AI review only. [Weak-limit and sector argument](w1-h-higher-degree-sol.md#2-normalization-and-reconciliation) · [GF-496 sector replay](../phase55/r2-hail-review-grok.md)

## Hail replay

The Windows source was synchronized byte-for-byte to `~/phase38-full-gate`. Hail ran at detached base `250deacac3e2a771e6ea40e00ef4a8fb92737f57` with a clean tracked tree. The exact source and built `.olean` are available there for the read-only cross-provider audit.

| Check | Result | Wall time |
|---|---|---:|
| `lake build NormalityChecker.Phase65HigherDegreeCarry` | Exit 0, zero warnings and errors | 6.38 s |
| `lake env leanchecker NormalityChecker.Phase65HigherDegreeCarry` | Exit 0 | 6.07 s |
| `#check` and `#print axioms` | 59 signatures and axiom reports, exit 0 | 2.67 s |

The audit enumerated the imported namespace and checked all 44 source-level public definitions and theorems and their exposed compiler-generated declarations. It enforced the allowlist `{propext, Classical.choice, Quot.sound}` on every audit entry and checked the module for unsafe, partial and axiom declarations. The signature transcript sets `linter.auxLemma false` only in its stdin audit so it can explicitly inspect generated declarations. The build uses the source’s ordinary linter settings.

- Source SHA-256 `a4486ebd571514b329e9b02ea0466761b437fd3ae7a6b73ed1e9a44bf4d1f2f0`
- Hail `.olean` SHA-256 `299ddfa7b7640c1f9557117337833d4afe7e74b4072e13fdb5cf96bdf4728a68`

## Full verification transcript and exact signature audit

```text
Local source SHA-256: a4486ebd571514b329e9b02ea0466761b437fd3ae7a6b73ed1e9a44bf4d1f2f0
$ date -u +%FT%TZ
2026-12-13T13:01:58Z
$ hostname
Hail
$ pwd
/home/eldernos/phase38-full-gate
$ git rev-parse --abbrev-ref HEAD
HEAD
$ git rev-parse HEAD
250deacac3e2a771e6ea40e00ef4a8fb92737f57
$ git status --porcelain --untracked-files=no
[empty]
$ git status --short
?? NormalityChecker/Phase65DecimalEulerEffective.lean
?? NormalityChecker/Phase65HigherDegreeCarry.lean
$ lean --version
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
$ sha256sum -c (local source SHA-256)
NormalityChecker/Phase65HigherDegreeCarry.lean: OK
a4486ebd571514b329e9b02ea0466761b437fd3ae7a6b73ed1e9a44bf4d1f2f0  NormalityChecker/Phase65HigherDegreeCarry.lean
Source bytes=62682, LF=1362, CR=0, BOM=absent, forbidden tokens=0
$ lake build NormalityChecker.Phase65HigherDegreeCarry
✔ [7610/7611] Built NormalityChecker.Phase65HigherDegreeCarry (4.7s)
Build completed successfully (7611 jobs).
elapsed=6.38s user=24.20s sys=1.84s exit=0
$ lake env leanchecker NormalityChecker.Phase65HigherDegreeCarry
elapsed=6.07s user=2.61s sys=3.48s exit=0
$ lake env lean --stdin [enumerate public definitions and theorems, enforce axiom allowlist]
NormalityChecker.Phase65HigherDegreeCarry.card_onePositions
NormalityChecker.Phase65HigherDegreeCarry.carry
NormalityChecker.Phase65HigherDegreeCarry.carry.eq_1
NormalityChecker.Phase65HigherDegreeCarry.carry_cap
NormalityChecker.Phase65HigherDegreeCarry.carry_eq_prefix_remainder_add
NormalityChecker.Phase65HigherDegreeCarry.carry_eq_truncated_columns
NormalityChecker.Phase65HigherDegreeCarry.carry_pos
NormalityChecker.Phase65HigherDegreeCarry.carry_succ
NormalityChecker.Phase65HigherDegreeCarry.carry_tail_hasSum
NormalityChecker.Phase65HigherDegreeCarry.carry_zero
NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo
NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo._proof_1
NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo._proof_2
NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo_fractional_polynomial
NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo_interval_lower
NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo_prefix_remainder_at_two
NormalityChecker.Phase65HigherDegreeCarry.cubicTwoCoeffs
NormalityChecker.Phase65HigherDegreeCarry.cubicTwoCoeffs.eq_1
NormalityChecker.Phase65HigherDegreeCarry.cubic_radical_comparison
NormalityChecker.Phase65HigherDegreeCarry.interval_excess
NormalityChecker.Phase65HigherDegreeCarry.interval_lower
NormalityChecker.Phase65HigherDegreeCarry.lowerColumn
NormalityChecker.Phase65HigherDegreeCarry.lowerColumn.eq_1
NormalityChecker.Phase65HigherDegreeCarry.onePositions
NormalityChecker.Phase65HigherDegreeCarry.onePositions.eq_1
NormalityChecker.Phase65HigherDegreeCarry.orderedColumn
NormalityChecker.Phase65HigherDegreeCarry.orderedColumn.eq_1
NormalityChecker.Phase65HigherDegreeCarry.plastic
NormalityChecker.Phase65HigherDegreeCarry.plasticCoeffs
NormalityChecker.Phase65HigherDegreeCarry.plasticCoeffs.eq_1
NormalityChecker.Phase65HigherDegreeCarry.plastic_exists
NormalityChecker.Phase65HigherDegreeCarry.plastic_fractional_polynomial
NormalityChecker.Phase65HigherDegreeCarry.plastic_interval_lower
NormalityChecker.Phase65HigherDegreeCarry.plastic_unique
NormalityChecker.Phase65HigherDegreeCarry.polyValue
NormalityChecker.Phase65HigherDegreeCarry.polyValue.eq_1
NormalityChecker.Phase65HigherDegreeCarry.polyValue_irrational
NormalityChecker.Phase65HigherDegreeCarry.potential
NormalityChecker.Phase65HigherDegreeCarry.potential.eq_1
NormalityChecker.Phase65HigherDegreeCarry.prefixColumn
NormalityChecker.Phase65HigherDegreeCarry.prefixColumn.eq_1
NormalityChecker.Phase65HigherDegreeCarry.quarticCoeffs
NormalityChecker.Phase65HigherDegreeCarry.quarticCoeffs.eq_1
NormalityChecker.Phase65HigherDegreeCarry.quartic_radical_comparison
NormalityChecker.Phase65HigherDegreeCarry.reduced_charge
NormalityChecker.Phase65HigherDegreeCarry.reduced_excess_coefficient_le
NormalityChecker.Phase65HigherDegreeCarry.reduced_excess_interval
NormalityChecker.Phase65HigherDegreeCarry.reduced_pair
NormalityChecker.Phase65HigherDegreeCarry.reduced_preceding_pairs
NormalityChecker.Phase65HigherDegreeCarry.reduced_sharp_cycles
NormalityChecker.Phase65HigherDegreeCarry.sqrtTwoAddSqrtThree
NormalityChecker.Phase65HigherDegreeCarry.sqrtTwoAddSqrtThree_fractional_polynomial
NormalityChecker.Phase65HigherDegreeCarry.sqrtTwoAddSqrtThree_interval_lower
NormalityChecker.Phase65HigherDegreeCarry.tupleSum
NormalityChecker.Phase65HigherDegreeCarry.tupleSum.eq_1
NormalityChecker.Phase65HigherDegreeCarry.tuples
NormalityChecker.Phase65HigherDegreeCarry.tuples.eq_1
NormalityChecker.Phase65HigherDegreeCarry.weightedColumn
NormalityChecker.Phase65HigherDegreeCarry.weightedColumn.eq_1
Axiom allowlist verified for 59 public declarations. No unsafe, partial or axiom declarations in the module.
$ lake env lean --stdin [#check and #print axioms for every enumerated declaration]
NormalityChecker.Phase65HigherDegreeCarry.card_onePositions (y : ℝ) (N : ℕ) :
  (NormalityChecker.Phase65HigherDegreeCarry.onePositions y N).card =
    NormalityChecker.SimpleNormalityKernel.wordCount 2 1 y 1 N
'NormalityChecker.Phase65HigherDegreeCarry.card_onePositions' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.carry (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (C : ℕ) : ℕ → ℤ
'NormalityChecker.Phase65HigherDegreeCarry.carry' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.carry.eq_1 (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (C t : ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.carry y d b C t =
    Nat.rec (↑C) (fun j T => 2 * T - ↑(NormalityChecker.Phase65HigherDegreeCarry.weightedColumn y d b (j + 1))) t
'NormalityChecker.Phase65HigherDegreeCarry.carry.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.carry_cap {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1) {q : ℕ} (hq : q = 2 ∨ q = 3)
  {b : ℕ → ℕ} {C : ℕ} (hC : NormalityChecker.Phase65HigherDegreeCarry.polyValue (q + 1) b y = ↑C) (j : ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.carry y (q + 1) b C j ≤
    ↑((if q = 2 then 11 else 51) * (1 + ∑ h ∈ Finset.range q, b h) *
        (1 + NormalityChecker.SimpleNormalityKernel.wordCount 2 1 y 1 j ^ q))
'NormalityChecker.Phase65HigherDegreeCarry.carry_cap' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.carry_eq_prefix_remainder_add {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1) {d : ℕ}
  (hd : 0 < d) (b : ℕ → ℕ) (C j : ℕ) :
  ↑(NormalityChecker.Phase65HigherDegreeCarry.carry y d b C j) =
    2 ^ j *
        (↑C -
          NormalityChecker.Phase65HigherDegreeCarry.polyValue d b
            (↑(NormalityChecker.ConvergenceDynamics.intPrefix 2 y j) / 2 ^ j)) +
      2 ^ j * ∑ n ∈ Finset.Ioc j (d * j), ↑(NormalityChecker.Phase65HigherDegreeCarry.prefixColumn y d b j n) / 2 ^ n
'NormalityChecker.Phase65HigherDegreeCarry.carry_eq_prefix_remainder_add' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.carry_eq_truncated_columns (y : ℝ) {d : ℕ} (hd : 0 < d) (b : ℕ → ℕ)
  (C j : ℕ) :
  ↑(NormalityChecker.Phase65HigherDegreeCarry.carry y d b C j) =
    2 ^ j *
      (↑C - ∑ n ∈ Finset.range (j + 1), ↑(NormalityChecker.Phase65HigherDegreeCarry.weightedColumn y d b n) / 2 ^ n)
'NormalityChecker.Phase65HigherDegreeCarry.carry_eq_truncated_columns' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.carry_pos {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1) {d : ℕ}
  (hd : 0 < d) {b : ℕ → ℕ} {C : ℕ} (hC : NormalityChecker.Phase65HigherDegreeCarry.polyValue d b y = ↑C) (j : ℕ) :
  1 ≤ NormalityChecker.Phase65HigherDegreeCarry.carry y d b C j
'NormalityChecker.Phase65HigherDegreeCarry.carry_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.carry_succ (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (C j : ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.carry y d b C (j + 1) =
    2 * NormalityChecker.Phase65HigherDegreeCarry.carry y d b C j -
      ↑(NormalityChecker.Phase65HigherDegreeCarry.weightedColumn y d b (j + 1))
'NormalityChecker.Phase65HigherDegreeCarry.carry_succ' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.carry_tail_hasSum {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1) {d : ℕ} (hd : 0 < d)
  {b : ℕ → ℕ} {C : ℕ} (hC : NormalityChecker.Phase65HigherDegreeCarry.polyValue d b y = ↑C) (j : ℕ) :
  HasSum (fun k => ↑(NormalityChecker.Phase65HigherDegreeCarry.weightedColumn y d b (j + k + 1)) / 2 ^ (k + 1))
    ↑(NormalityChecker.Phase65HigherDegreeCarry.carry y d b C j)
'NormalityChecker.Phase65HigherDegreeCarry.carry_tail_hasSum' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.carry_zero (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (C : ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.carry y d b C 0 = ↑C
'NormalityChecker.Phase65HigherDegreeCarry.carry_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo : ℝ
'NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo._proof_1 : (1 + 1).AtLeastTwo
'NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo._proof_1' depends on axioms: [propext]
NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo._proof_2 : (2 + 1).AtLeastTwo
'NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo._proof_2' depends on axioms: [propext]
NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo_fractional_polynomial :
  have y := Int.fract NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo;
  y = NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo - 1 ∧ 0 < y ∧ y < 1 ∧ y ^ 3 + 3 * y ^ 2 + 3 * y = 1
'NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo_fractional_polynomial' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo_interval_lower {U V : ℕ} (hUV : U ≤ V) :
  3 * (V - U) ≤
    ∑ j ∈ Finset.Ioc U V,
        NormalityChecker.Phase65HigherDegreeCarry.orderedColumn NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo 3 j +
      116 *
        (1 +
          NormalityChecker.SimpleNormalityKernel.wordCount 2 1 NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo 1 V ^
            2)
'NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo_interval_lower' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo_prefix_remainder_at_two :
  have y := Int.fract NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo;
  have r :=
    2 ^ 2 *
      (1 -
        NormalityChecker.Phase65HigherDegreeCarry.polyValue 3 NormalityChecker.Phase65HigherDegreeCarry.cubicTwoCoeffs
          (↑(NormalityChecker.ConvergenceDynamics.intPrefix 2 y 2) / 2 ^ 2));
  r = 3 / 16 ∧
    r <
      ↑(NormalityChecker.Phase65HigherDegreeCarry.carry y 3 NormalityChecker.Phase65HigherDegreeCarry.cubicTwoCoeffs 1
          2)
'NormalityChecker.Phase65HigherDegreeCarry.cbrtTwo_prefix_remainder_at_two' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.cubicTwoCoeffs : ℕ → ℕ
'NormalityChecker.Phase65HigherDegreeCarry.cubicTwoCoeffs' does not depend on any axioms
NormalityChecker.Phase65HigherDegreeCarry.cubicTwoCoeffs.eq_1 (x✝ : ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.cubicTwoCoeffs x✝ = 3
'NormalityChecker.Phase65HigherDegreeCarry.cubicTwoCoeffs.eq_1' does not depend on any axioms
NormalityChecker.Phase65HigherDegreeCarry.cubic_radical_comparison : (1513653 / 1000000) ^ 3 < 867 / 250
'NormalityChecker.Phase65HigherDegreeCarry.cubic_radical_comparison' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.interval_excess {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
  {k e : ℕ} (hk : k = 1 ∨ k = 2) (hfact : (k + 2).factorial = 3 * 2 ^ e) {b : ℕ → ℕ} {C : ℕ}
  (hC : NormalityChecker.Phase65HigherDegreeCarry.polyValue (k + 2) b y = ↑C) {U V : ℕ} (hUV : U ≤ V) :
  have g := 2 ^ e;
  have S := ↑(NormalityChecker.SimpleNormalityKernel.wordCount 2 1 y 1 V);
  have L := ∑ h ∈ Finset.range (k + 1), ↑(b h);
  have A := (if k + 1 = 2 then 11 else 51) * (1 + L);
  6 * g * (↑V - ↑U) +
      3 * ∑ j ∈ Finset.Ioc U V, max (↑(NormalityChecker.Phase65HigherDegreeCarry.orderedColumn y (k + 2) j) - 3 * g) 0 ≤
    4 * ∑ j ∈ Finset.Ioc U V, ↑(NormalityChecker.Phase65HigherDegreeCarry.orderedColumn y (k + 2) j) +
            12 * g * (↑e + (↑e + 1) * (↑k + 2) * S ^ (k + 1)) +
          2 * A * (1 + S ^ (k + 1)) +
        6 * g +
      4 * L * S ^ (k + 1)
'NormalityChecker.Phase65HigherDegreeCarry.interval_excess' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.interval_lower {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
  {k e K C_f : ℕ} (hk : k = 1 ∨ k = 2) (hfact : (k + 2).factorial = 3 * 2 ^ e) (hK : 2 * K = 3 * 2 ^ e) {b : ℕ → ℕ}
  {C : ℕ} (hC : NormalityChecker.Phase65HigherDegreeCarry.polyValue (k + 2) b y = ↑C)
  (herror :
    12 * 2 ^ e * (e + (e + 1) * (k + 2)) +
            2 * ((if k + 1 = 2 then 11 else 51) * (1 + ∑ h ∈ Finset.range (k + 1), b h)) +
          6 * 2 ^ e +
        4 * ∑ h ∈ Finset.range (k + 1), b h ≤
      4 * C_f)
  {U V : ℕ} (hUV : U ≤ V) :
  K * (V - U) ≤
    ∑ j ∈ Finset.Ioc U V, NormalityChecker.Phase65HigherDegreeCarry.orderedColumn y (k + 2) j +
      C_f * (1 + NormalityChecker.SimpleNormalityKernel.wordCount 2 1 y 1 V ^ (k + 1))
'NormalityChecker.Phase65HigherDegreeCarry.interval_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.lowerColumn (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (j : ℕ) : ℕ
'NormalityChecker.Phase65HigherDegreeCarry.lowerColumn' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.lowerColumn.eq_1 (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (j : ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.lowerColumn y d b j =
    ∑ h ∈ Finset.range (d - 1), b h * NormalityChecker.Phase65HigherDegreeCarry.orderedColumn y (h + 1) j
'NormalityChecker.Phase65HigherDegreeCarry.lowerColumn.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.onePositions (y : ℝ) (N : ℕ) : Finset ℕ
'NormalityChecker.Phase65HigherDegreeCarry.onePositions' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.onePositions.eq_1 (y : ℝ) (N : ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.onePositions y N =
    Finset.image Nat.succ ({i ∈ Finset.range N | NormalityChecker.SimpleNormalityKernel.wordAt 2 1 y i = 1})
'NormalityChecker.Phase65HigherDegreeCarry.onePositions.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.orderedColumn (y : ℝ) (h j : ℕ) : ℕ
'NormalityChecker.Phase65HigherDegreeCarry.orderedColumn' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.orderedColumn.eq_1 (y : ℝ) (h j : ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.orderedColumn y h j =
    (NormalityChecker.Phase65HigherDegreeCarry.tuples (NormalityChecker.Phase65HigherDegreeCarry.onePositions y j) h
        j).card
'NormalityChecker.Phase65HigherDegreeCarry.orderedColumn.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.plastic : ℝ
'NormalityChecker.Phase65HigherDegreeCarry.plastic' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.plasticCoeffs (h : ℕ) : ℕ
'NormalityChecker.Phase65HigherDegreeCarry.plasticCoeffs' does not depend on any axioms
NormalityChecker.Phase65HigherDegreeCarry.plasticCoeffs.eq_1 (h : ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.plasticCoeffs h = if h = 0 then 2 else 3
'NormalityChecker.Phase65HigherDegreeCarry.plasticCoeffs.eq_1' does not depend on any axioms
NormalityChecker.Phase65HigherDegreeCarry.plastic_exists : ∃ x, 1 < x ∧ x < 2 ∧ x ^ 3 = x + 1
'NormalityChecker.Phase65HigherDegreeCarry.plastic_exists' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.plastic_fractional_polynomial :
  have y := Int.fract NormalityChecker.Phase65HigherDegreeCarry.plastic;
  y = NormalityChecker.Phase65HigherDegreeCarry.plastic - 1 ∧ 0 < y ∧ y < 1 ∧ y ^ 3 + 3 * y ^ 2 + 2 * y = 1
'NormalityChecker.Phase65HigherDegreeCarry.plastic_fractional_polynomial' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.plastic_interval_lower {U V : ℕ} (hUV : U ≤ V) :
  3 * (V - U) ≤
    ∑ j ∈ Finset.Ioc U V,
        NormalityChecker.Phase65HigherDegreeCarry.orderedColumn NormalityChecker.Phase65HigherDegreeCarry.plastic 3 j +
      104 *
        (1 +
          NormalityChecker.SimpleNormalityKernel.wordCount 2 1 NormalityChecker.Phase65HigherDegreeCarry.plastic 1 V ^
            2)
'NormalityChecker.Phase65HigherDegreeCarry.plastic_interval_lower' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.plastic_unique (x : ℝ) :
  x ^ 3 = x + 1 ↔ x = NormalityChecker.Phase65HigherDegreeCarry.plastic
'NormalityChecker.Phase65HigherDegreeCarry.plastic_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.polyValue (d : ℕ) (b : ℕ → ℕ) (z : ℝ) : ℝ
'NormalityChecker.Phase65HigherDegreeCarry.polyValue' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.polyValue.eq_1 (d : ℕ) (b : ℕ → ℕ) (z : ℝ) :
  NormalityChecker.Phase65HigherDegreeCarry.polyValue d b z = z ^ d + ∑ h ∈ Finset.range (d - 1), ↑(b h) * z ^ (h + 1)
'NormalityChecker.Phase65HigherDegreeCarry.polyValue.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.polyValue_irrational {y : ℝ} (hy₀ : 0 < y) (hy₁ : y < 1) {d : ℕ} (hd : 0 < d)
  {b : ℕ → ℕ} {c : ℕ} (hy : NormalityChecker.Phase65HigherDegreeCarry.polyValue d b y = ↑c) : Irrational y
'NormalityChecker.Phase65HigherDegreeCarry.polyValue_irrational' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.potential (v : ℤ) : ℤ
'NormalityChecker.Phase65HigherDegreeCarry.potential' does not depend on any axioms
NormalityChecker.Phase65HigherDegreeCarry.potential.eq_1 (v : ℤ) :
  NormalityChecker.Phase65HigherDegreeCarry.potential v = if v = 1 then 4 else if v = 4 then -2 else 0
'NormalityChecker.Phase65HigherDegreeCarry.potential.eq_1' does not depend on any axioms
NormalityChecker.Phase65HigherDegreeCarry.prefixColumn (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (N j : ℕ) : ℕ
'NormalityChecker.Phase65HigherDegreeCarry.prefixColumn' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.prefixColumn.eq_1 (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (N j : ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.prefixColumn y d b N j =
    (NormalityChecker.Phase65HigherDegreeCarry.tuples (NormalityChecker.Phase65HigherDegreeCarry.onePositions y N) d
          j).card +
      ∑ h ∈ Finset.range (d - 1),
        b h *
          (NormalityChecker.Phase65HigherDegreeCarry.tuples (NormalityChecker.Phase65HigherDegreeCarry.onePositions y N)
              (h + 1) j).card
'NormalityChecker.Phase65HigherDegreeCarry.prefixColumn.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.quarticCoeffs (h : ℕ) : ℕ
'NormalityChecker.Phase65HigherDegreeCarry.quarticCoeffs' does not depend on any axioms
NormalityChecker.Phase65HigherDegreeCarry.quarticCoeffs.eq_1 (h : ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.quarticCoeffs h = if h = 0 then 48 else if h = 1 then 44 else 12
'NormalityChecker.Phase65HigherDegreeCarry.quarticCoeffs.eq_1' does not depend on any axioms
NormalityChecker.Phase65HigherDegreeCarry.quartic_radical_comparison : (1936180 / 1000000) ^ 4 < 1756683 / 125000
'NormalityChecker.Phase65HigherDegreeCarry.quartic_radical_comparison' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.reduced_charge {x y w : ℤ} (hx : 1 ≤ x) (hy : 1 ≤ y) (hw : 0 ≤ w)
  (h : y = 2 * x - 3 * w) :
  6 + 9 * max (w - 1) 0 ≤
    6 * x - 2 * y + NormalityChecker.Phase65HigherDegreeCarry.potential x -
      NormalityChecker.Phase65HigherDegreeCarry.potential y
'NormalityChecker.Phase65HigherDegreeCarry.reduced_charge' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.reduced_excess_coefficient_le (c : ℝ)
  (h :
    ∀ (v w : ℕ → ℤ),
      v 4 = v 0 →
        (∀ (j : ℕ), 1 ≤ v j ∧ 0 ≤ w j ∧ v (j + 1) = 2 * v j - 3 * w j) →
          6 + 3 * c * ↑(∑ j ∈ Finset.range 4, max (w j - 1) 0) ≤ 3 * ↑(∑ j ∈ Finset.range 4, w j)) :
  c ≤ 3 / 4
'NormalityChecker.Phase65HigherDegreeCarry.reduced_excess_coefficient_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.reduced_excess_interval {v w : ℕ → ℤ} {U V : ℕ} (hUV : U ≤ V)
  (hv : ∀ (j : ℕ), 1 ≤ v j) (hw : ∀ (j : ℕ), 0 ≤ w j) (step : ∀ (j : ℕ), v (j + 1) = 2 * v j - 3 * w j) :
  6 * (↑V - ↑U) + 9 * ∑ j ∈ Finset.Ico U V, max (w j - 1) 0 + 2 * (v U - v V) -
        NormalityChecker.Phase65HigherDegreeCarry.potential (v U) +
      NormalityChecker.Phase65HigherDegreeCarry.potential (v V) ≤
    12 * ∑ j ∈ Finset.Ico U V, w j
'NormalityChecker.Phase65HigherDegreeCarry.reduced_excess_interval' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.reduced_pair {x y w : ℤ} (hx : 1 ≤ x) (hy : 1 ≤ y) (h : y = 2 * x - 3 * w) :
  3 ≤ x + y
'NormalityChecker.Phase65HigherDegreeCarry.reduced_pair' depends on axioms: [propext, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.reduced_preceding_pairs {v w : ℕ → ℤ} (hv : ∀ (j : ℕ), 1 ≤ v j)
  (step : ∀ (j : ℕ), v (j + 1) = 2 * v j - 3 * w j) (m : ℕ) : 3 * ↑m ≤ ∑ j ∈ Finset.range (2 * m), v j
'NormalityChecker.Phase65HigherDegreeCarry.reduced_preceding_pairs' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.reduced_sharp_cycles :
  (∃ v w,
      v 2 = v 0 ∧
        (∀ (j : ℕ), 1 ≤ v j ∧ 0 ≤ w j ∧ v (j + 1) = 2 * v j - 3 * w j) ∧
          ∑ j ∈ Finset.range 2, w j = 1 ∧ ∑ j ∈ Finset.range 2, max (w j - 1) 0 = 0) ∧
    ∃ v w,
      v 4 = v 0 ∧
        (∀ (j : ℕ), 1 ≤ v j ∧ 0 ≤ w j ∧ v (j + 1) = 2 * v j - 3 * w j) ∧
          ∑ j ∈ Finset.range 4, w j = 5 ∧ ∑ j ∈ Finset.range 4, max (w j - 1) 0 = 4
'NormalityChecker.Phase65HigherDegreeCarry.reduced_sharp_cycles' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.sqrtTwoAddSqrtThree : ℝ
'NormalityChecker.Phase65HigherDegreeCarry.sqrtTwoAddSqrtThree' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.sqrtTwoAddSqrtThree_fractional_polynomial :
  have y := Int.fract NormalityChecker.Phase65HigherDegreeCarry.sqrtTwoAddSqrtThree;
  y = NormalityChecker.Phase65HigherDegreeCarry.sqrtTwoAddSqrtThree - 3 ∧
    0 < y ∧ y < 1 ∧ y ^ 4 + 12 * y ^ 3 + 44 * y ^ 2 + 48 * y = 8
'NormalityChecker.Phase65HigherDegreeCarry.sqrtTwoAddSqrtThree_fractional_polynomial' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.sqrtTwoAddSqrtThree_interval_lower {U V : ℕ} (hUV : U ≤ V) :
  12 * (V - U) ≤
    ∑ j ∈ Finset.Ioc U V,
        NormalityChecker.Phase65HigherDegreeCarry.orderedColumn
          NormalityChecker.Phase65HigherDegreeCarry.sqrtTwoAddSqrtThree 4 j +
      5747 *
        (1 +
          NormalityChecker.SimpleNormalityKernel.wordCount 2 1
              NormalityChecker.Phase65HigherDegreeCarry.sqrtTwoAddSqrtThree 1 V ^
            3)
'NormalityChecker.Phase65HigherDegreeCarry.sqrtTwoAddSqrtThree_interval_lower' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.tupleSum {h : ℕ} (a : Fin h → ℕ) : ℕ
'NormalityChecker.Phase65HigherDegreeCarry.tupleSum' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.tupleSum.eq_1 {h : ℕ} (a : Fin h → ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.tupleSum a = ∑ i, a i
'NormalityChecker.Phase65HigherDegreeCarry.tupleSum.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.tuples (E : Finset ℕ) (h j : ℕ) : Finset (Fin h → ℕ)
'NormalityChecker.Phase65HigherDegreeCarry.tuples' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.tuples.eq_1 (E : Finset ℕ) (h j : ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.tuples E h j =
    {a ∈ Fintype.piFinset fun x => E | NormalityChecker.Phase65HigherDegreeCarry.tupleSum a = j}
'NormalityChecker.Phase65HigherDegreeCarry.tuples.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.weightedColumn (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (j : ℕ) : ℕ
'NormalityChecker.Phase65HigherDegreeCarry.weightedColumn' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65HigherDegreeCarry.weightedColumn.eq_1 (y : ℝ) (d : ℕ) (b : ℕ → ℕ) (j : ℕ) :
  NormalityChecker.Phase65HigherDegreeCarry.weightedColumn y d b j =
    NormalityChecker.Phase65HigherDegreeCarry.orderedColumn y d j +
      NormalityChecker.Phase65HigherDegreeCarry.lowerColumn y d b j
'NormalityChecker.Phase65HigherDegreeCarry.weightedColumn.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
elapsed=2.67s user=1.77s sys=1.43s exit=0
Checked 59 signatures and axiom reports.
$ sha256sum .lake/build/lib/lean/NormalityChecker/Phase65HigherDegreeCarry.olean
299ddfa7b7640c1f9557117337833d4afe7e74b4072e13fdb5cf96bdf4728a68  .lake/build/lib/lean/NormalityChecker/Phase65HigherDegreeCarry.olean
Sibling source unchanged during replay.
$ git status --porcelain --untracked-files=no
[empty]
```
