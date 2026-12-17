# Phase 63 Wave III · Quadratic overshoot on Hail

**Kernel-verified.** For each irrational real *y* in (0, 1) satisfying
2ʳ*y*² + *by* = *C*, with natural *r*, *b* and positive natural *C*, and
for every natural *N*, there exists *n* ≥ *N* such that the number of ones
in the first *n* greedy fractional binary digits of *y* satisfies

```math
S_y(n)>\sqrt{\frac{8n}{\pi}}+\frac{n^{1/4}}{44}.
```

The [Lean module](../../NormalityChecker/Phase63QuadraticOvershoot.lean) proves this independently for √2, φ = (1 + √5)/2,
and the fractional part of √*m* for every positive nonsquare natural *m*.
The witnesses need not be simultaneous. There is no external mathematical
input or assumption about the statistics of the digits.

**Conditional.** The kernel also checks the reflected implication. For a
root *z* in [0, 1) of *z*² − *Hz* + *C* = 0 with integers 0 < *H* ≤ 4 and
*C* > 0, assume that eventually
*S*(*n*) ≤ √(8*n*/π) + *K* *n*^(1/10) + *D* with fixed *K*, *D* ≥ 0.
Then every sufficiently large even *N* has long weight greater than
*N*^(3/4)/27. The theorem proves the implication for the actual greedy
digits. Whether the contrary envelope holds for either reflected row
remains open here.

## Statement and convention checks

The source uses the repository's `SimpleNormalityKernel.wordCount 2 1 x 1 n`
directly in all four headline statements. The imported declarations below
were inspected with Lean on Hail.

```text
def NormalityChecker.SimpleNormalityKernel.wordCount : ℕ → ℕ → ℝ → ℕ → ℕ → ℕ :=
fun b L x v N => {n ∈ Finset.range N | ⌊↑b ^ L * shift b x n⌋₊ = v}.card
def NormalityChecker.SimpleNormalityKernel.wordAt : ℕ → ℕ → ℝ → ℕ → ℕ :=
fun b L x n => ⌊↑b ^ L * shift b x n⌋₊
def NormalityChecker.shift : ℕ → ℝ → ℕ → ℝ :=
fun b x n => Int.fract (↑b ^ n * x)
def NormalityChecker.ClassicalDigitBounds.binaryCoefficient : ℝ → ℕ → ℤ :=
fun y x =>
  match x with
  | 0 => 0
  | n.succ => ↑(wordAt 2 1 y n)
def NormalityChecker.ClassicalDigitBounds.goldenRatio : ℝ :=
(1 + √5) / 2
NormalityChecker.Phase57QuadraticFamily.binaryOnes_eq_one_count (x : ℝ) (N : ℕ) :
  binaryOnes (binaryCoefficient x) N = ↑(wordCount 2 1 x 1 N)
```

Thus index *j* of `wordAt` selects fractional position *j* + 1. Index 0
of the one-indexed coefficient sequence is unused. Taking the fractional
part leaves the bits unchanged. The formal transfer uses
[Phase 57's exact count identity](../../NormalityChecker/Phase57QuadraticFamily.lean#L803)
and [dyadic shift identity](../../NormalityChecker/Phase57QuadraticFamily.lean#L1602).
Here are the four signatures as printed from the built module.

```text
NormalityChecker.Phase63QuadraticOvershoot.dyadic_binaryOnes_overshoot_quarter {y : ℝ} (hy : Irrational y) (hy₀ : 0 < y)
  (_hy₁ : y < 1) {r b C : ℕ} (_hC : 0 < C) (hquad : 2 ^ r * y ^ 2 + ↑b * y = ↑C) (N : ℕ) :
  ∃ n ≥ N, √(8 * ↑n / π) + ↑n ^ (1 / 4) / 44 < ↑(wordCount 2 1 y 1 n)
NormalityChecker.Phase63QuadraticOvershoot.sqrt_nat_binaryOnes_overshoot_quarter {m : ℕ} (hm : 0 < m) (hn : ¬IsSquare m)
  (N : ℕ) : ∃ n ≥ N, √(8 * ↑n / π) + ↑n ^ (1 / 4) / 44 < ↑(wordCount 2 1 (Int.fract √↑m) 1 n)
NormalityChecker.Phase63QuadraticOvershoot.sqrt2_binaryOnes_overshoot_quarter (N : ℕ) :
  ∃ n ≥ N, √(8 * ↑n / π) + ↑n ^ (1 / 4) / 44 < ↑(wordCount 2 1 (√2) 1 n)
NormalityChecker.Phase63QuadraticOvershoot.phi_binaryOnes_overshoot_quarter (N : ℕ) :
  ∃ n ≥ N, √(8 * ↑n / π) + ↑n ^ (1 / 4) / 44 < ↑(wordCount 2 1 goldenRatio 1 n)
```

The parameters `_hy₁` and `_hC` retain the specified domain. The proof
needs only positivity and irrationality of *y*, nonnegativity of *b* and
the equation to identify the larger scaled root. In particular it never
divides by *b*. A separate in-memory Lean check on Hail passed for
*r* = 1, *b* = 0, *C* = 1 and *y* = √2/2. This checks a nonmonic case.
The two named constants have no hypotheses beyond the cut *N*.

## Proof and scope

The source arguments are [Wave II §§1–4 and §8](w2-ex-quad-ternary-ac-astra.md)
and [Wave I A2 §§1–4](w1-a2-quad-dyadic-astra.md). The following checks
are a self-review. Cross-model review is not independent human peer review.

| Obligation | Kernel-checked evidence |
| --- | --- |
| Finite transposition (1) | [`reciprocal_transposition`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L298) counts both endpoints of a rectangle and divides by the actual transposed multiplicity minus one. A zero denominator has no rectangle. The degree term is *d*(*d* − 1)/2. |
| Deletion (2) | [`excess_count`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L529) recomputes degrees in each smaller set. Its potential adds one unit for each bad sum carrying a diagonal. Each removed bad incidence then costs at least two units. The displayed conclusion allows the paper's full 2 ∣*V*∣ slack. |
| Uniform Abel deficit | [`abel_profile_deficit`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L717) proves that a deficit 2*cz* costs at least (*cz*)². [`uniform_abel_profile`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L746) gives uniform little-oh control for any positive *c* along any sequence of cuts tending to infinity. |
| Row 1 | [`row_one_excess`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1080) gives *A*(2*X*) > *q*³/4 when *X* = *q*⁴, *q* ≥ 10¹⁶, the digit allowance is at most *q* and the uniform mass shortfall is at most *q*³ through *X*. |
| Ordinary family | [`dyadic_binaryOnes_overshoot_quarter`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1230), [`sqrt_nat_binaryOnes_overshoot_quarter`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1264), [`sqrt2_binaryOnes_overshoot_quarter`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1274) and [`phi_binaryOnes_overshoot_quarter`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1291) use the strict threshold above. |
| Infinite controls | [`carry_walls_root`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1347) forces the equation. [`carry_walls_unique`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1389) proves uniqueness of the represented value for *H* ≥ 2. |
| Reflected weight | [`reflected_carry_bound`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1530), [`deep_iff_pass`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1584) and [`reflected_long_eventually`](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1773) give the finite charge, successor test and conditional long-weight inequality. |

### Finite and analytic details

The support is an arbitrary `Finset ℕ`, possibly empty or containing zero.
For (1) the cutoff bounds its elements. For (2) it bounds all pair sums.
The real *J* can be any nonnegative upper bound on the closed neighbourhood
sizes, in particular their maximum, taken as zero for the empty set.
No limiting argument enters either finite theorem.

The [64-cell calculation](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L801) uses a lower sum in the square-root
coordinate. Integer widths in units of 1/64000 sum to 556163, with all
64 inequalities and the total evaluated by kernel reduction. This gives
at least 0.344*X* close pairs for the explicit uniform error in the proof.
The [upper estimate](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L957) uses ⌈*X*/8⌉, degree cap 11*q*/10 and
neighbourhood bound 0.805*q*². It contradicts that lower bound for
*A*(2*X*) ≤ *q*³/4. The table calculation is part of the universal proof.

In the ordinary orientation the [column identity](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1102)
combines Phase 57's [carry stability](../../NormalityChecker/Phase57QuadraticFamily.lean#L302)
with twice the positive part equal to the absolute value plus the signed
value. The [Abel envelope](../../NormalityChecker/Phase57QuadraticFamily.lean#L521)
then bounds the mass. The contrary digit allowance at 2*X*, including any
fixed additive shift, is eventually at most 17*q*/625 since
2^(1/4) ≤ 119/100. The leading upper coefficient is at most
4(8/5)(71/50)(17/625), leaving room below 1/4 for the lower-order terms.
The proof [scales by 2ʳ and translates by the floor](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1198).
It absorbs the fixed shift into the additive allowance, preserving 1/44.

### Reflected details

The imported [carry recursion](../../NormalityChecker/ClassicalDigitBounds.lean#L638)
starts at −*C* and has the update *T*ᵢ = 2*T*ᵢ₋₁ − *r*ᵢ + *Hd*ᵢ.
The strict walls −*H* < *T*ᵢ < *S*(*i*) force 2⁻ⁱ*T*ᵢ to tend to zero.
The Cauchy product of the convergent binary series gives the required
quadratic. Uniqueness here concerns the value, so the theorem makes no
claim that two binary expansions of a dyadic rational must be identical.

For the finite positive excess the verified inequality is

```math
A(n)\le 2(P(n)-2n)+4G(n)+98S(n)+84.
```

The finite argument only needs the lower wall at every cut and the
endpoint estimate *T*ₙ ≤ *S*(*n*) + 2. [The tail calculation](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1716)
derives both from the equation for the real root. The conditional
theorem does not require them as extra hypotheses.

A unit of `deep` means a zero carry followed by two zero digits.
For the actual next occupied position *R*, `deep_iff_pass` proves that
this is equivalent to *i* ≤ *R* − 3, a pass at *R* − 3, and vanishing of all
pair columns strictly after *i* through *R* − 3. Thus the paid cuts in a
gap starting at *p* run from max(*p*, σ(*R* − 3)) to min(*N*, *R* − 3).
Grouping by *S*(*i*) keeps exactly the cuts with that occupied predecessor
together. The initial segment before the first digit has negative carry.
The tests use the infinite sequence, including the successor past *N*.
Only groups strictly above *N*^(1/10)/100 contribute to `longGapWeight`.
The [short-weight estimate](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1559) allows one extra group.
The proof of the [even-cut comparison](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1633) uses
2^(3/4) ≤ 1.682. The result applies to the two reflected polynomials with
(*H*, *C*) = (4, 2) and (3, 1), with their envelope hypothesis retained.

## Hail verification receipt

The local branch was `research/phase-63-classical-digit-distribution`,
base `03e83e6d96c58511c3ecadd76b2fac546b3adad3`. The SHA-256 below
identifies the new, uncommitted Lean file. The only source copied to
Hail was `NormalityChecker/Phase63QuadraticOvershoot.lean`. The local
and Hail copies of the imported Phase 57 file also matched at SHA-256
`16e3d58f0fbded06d0b3b3c3a1df2388a90f9fea86ddcb17437ac6060ba75d69`.

| Check | Local Windows | Hail Linux |
| --- | --- | --- |
| Lean SHA-256 | `708ac9a49277478c34a623a11ee5e935a24e6e47a17576f0f29cb2e52d605b00` | Same |
| Bytes | 87,787 | 87,787 |
| LF bytes | 1,826 | 1,826 |
| CR bytes | 0 | 0 |
| Forbidden substrings | 0 | 0 |

The scan included comments and checked
`sorry|axiom|native_decide|unsafe|implemented_by|partial`.
No repository audit, root import, registry or other shared file was changed.
This was a module-level build and replay.

The final locked run on `hail` started 2026-12-12 19:27:37 UTC and ended
19:27:59 UTC. The executable reported

```text
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
```

| Command | Exit | Wall | User | System | Result |
| --- | ---: | ---: | ---: | ---: | --- |
| `lake build NormalityChecker.Phase63QuadraticOvershoot` | 0 | 11.800 s | 66.240 s | 2.362 s | Built, 7,609 jobs, 0 warnings, 0 errors |
| `lake env leanchecker NormalityChecker.Phase63QuadraticOvershoot` | 0 | 6.996 s | 3.532 s | 3.490 s | Successful replay, silent |
| `lake env lean --stdin` | 0 | 2.602 s | 1.473 s | 1.329 s | 27 public declarations checked |

For reproduction on Hail, the following command generates the same
in-memory audit from the public source declarations. All Lake commands
run under the shared lock in the same checkout.

```bash
flock /tmp/p63-lake.lock bash -lc '
  set -e
  export PATH=~/.elan/bin:$PATH
  cd ~/phase38-full-gate
  lake env lean --version
  time lake build NormalityChecker.Phase63QuadraticOvershoot
  time lake env leanchecker NormalityChecker.Phase63QuadraticOvershoot
  {
    echo "import NormalityChecker.Phase63QuadraticOvershoot"
    sed -nE "s/^(def|theorem) ([A-Za-z0-9_]+).*/#print axioms NormalityChecker.Phase63QuadraticOvershoot.\\2/p" NormalityChecker/Phase63QuadraticOvershoot.lean
  } | time lake env lean --stdin
'
```

### Exact axiom output

All 13 definitions and 14 theorems appear in source order. The set of
dependencies is contained in `[propext, Classical.choice, Quot.sound]`.
The following is the unmodified Lean output for these declarations.

```text
'NormalityChecker.Phase63QuadraticOvershoot.fiber' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.bad' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.starts' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.closePairs' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.extra' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.excess' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.reciprocal_transposition' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.near' depends on axioms: [propext, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.excess_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.abel_profile_deficit' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.uniform_abel_profile' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.columnExcess' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.row_one_excess' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.dyadic_binaryOnes_overshoot_quarter' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.sqrt_nat_binaryOnes_overshoot_quarter' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.sqrt2_binaryOnes_overshoot_quarter' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.phi_binaryOnes_overshoot_quarter' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.bitValue' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.carry_walls_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.carry_walls_unique' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.deep' does not depend on any axioms
'NormalityChecker.Phase63QuadraticOvershoot.gapWeight' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.reflected_carry_bound' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.gapPart' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.longGapWeight' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.deep_iff_pass' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase63QuadraticOvershoot.reflected_long_eventually' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
```
