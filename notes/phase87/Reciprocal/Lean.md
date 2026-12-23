# Reciprocal slots and independent permutations in Lean

All names below belong to `NormalityChecker.Phase87Reciprocal`.
The results concern the unrounded sum on the real line. They do not concern
the concatenation of truncated reciprocal words. The Phase 78
[block lemmas](../../phase78/Primes/README.md) supply the digit-length
definition. [GF-600](../../phase81/Primes/README.md) treats dimension.
Zero dimension alone leaves open whether a probability law has atoms.

## Finite arithmetic

[Finite module](../../../NormalityChecker/Phase87ReciprocalFinite.lean)

For base *b* ≥ 2, offset *S* ≥ 0 and common length *k* ≥ 1, `pair` is the
sum of two consecutive reciprocal contributions. For real 0 < *p* < *q*,
`swap_gain` proves that putting *p* first gains exactly

```math
b^{-S}(1-b^{-k}) b^{k-1}(1/p-1/q)>0.
```

For *p* < *q* < *r*, *p* ≥ *b*ᵈ and *r* − *p* < *b*ᵈ, `aligned_triple`
puts an adjacent pair in the same half-open interval of width *b*ᵈ and
proves equality of their digit lengths. Indeed, the outer integer quotients
differ by at most one. Taking the base-*b* logarithm rounded down of either
equal quotient recovers the original logarithm minus *d*. The lower guard
prevents truncation at zero from losing length information. For instance,
9, 10 and 100 in base ten with width 100 show why a guard matters.
Only 9 and 10 have equal quotients, and their lengths differ.

`late_prime_pairs` assumes arbitrarily late prime triples of span at most
398130. It gives pairs with arbitrarily large common quotient whenever
*b*ᵈ > 398130. Consecutiveness is unnecessary. The numerical gap clause is
an external premise throughout. In particular 10⁶ > 398130 is sufficient.
This comparison gives no minimality conclusion.

### The initialized test

For a common length write *a* = *b*ᵏ⁻¹ and *B* = *b*ᵏ. In `gap_margins`,
*a* > 2, *p* ≥ *a*, *q* ≥ *p* + 1 and *q* < *B* give strict lower and
upper margins for *g* = *a*/*p* − *a*/*q*. The lower bound follows from
*pq* < *B*². The upper bound uses *a*/*q* > 2/*B*.

In `nonwrapping`, *u*, *v* are the two successive scaled finite heads.
The tails *x*, *y*, *z* satisfy the three recurrences with denominators
*p*, *q*, *r* and next tail 0 < *w* < 2. The third denominator satisfies
*q* < *r* < *B*. Equality of the fractional parts of *u* + *x* and
*v* + *y* gives the congruence. The proof bounds *y* − *z* strictly
between −2/*B* and 2. Hence

```math
g-2/B^2 < x-y < g+2/B,\qquad
0 < x-y < 1,\qquad
\{\{v\}-\{u\}\}=x-y .
```

`travel` sums the resulting differences along a contiguous run of *n*
increments. If the first tail is below 1 + 2/*B* and the last exceeds
*a*/*B*, the sum is below 1 − (*a* − 2)/*B*. For slots from *j*₀ through
*j*₁ take *n* = *j*₁ − *j*₀ − 1. The final increment starts at *j*₁ − 2.
The application must supply the tail and periodicity premises. Passing
these necessary tests gives no converse. In particular this does not
classify the natural-order number.

## Counting and averaging

[Mass module](../../../NormalityChecker/Phase87ReciprocalMass.lean)

Let each coordinate have a nonempty finite discrete choice space, with
the product of the uniform laws. Sum one real contribution per coordinate
and assume summability for every sequence of choices. Select any finite
set of *m* coordinates with a bijection of each choice space that always
changes its contribution. Then `mass_bound` proves for every real *x*

```math
2^m\Pr(X=x)\leq \binom{m}{\lfloor m/2\rfloor}.
```

Fix the starting choices. Apply the bijections on each possible subset of
the selected coordinates. Toggle membership of every coordinate on which
the change decreases the value. This relabels the cube bijectively and
makes the sum strictly increasing for inclusion. By `level_bound` and
Sperner's theorem a level has at most the middle-layer size. This includes
ties between incomparable subsets, as when two gains coincide. Each fixed
subset acts by a measure-preserving change of the infinite product.
Integrating the finite count gives the displayed inequality without
conditioning on a particular infinite tail.

For *m* = 2*n*, write *Cₙ* for the middle binomial coefficient.
The recurrence (*n* + 1)*Cₙ₊₁* = 2(2*n* + 1)*Cₙ* gives
(*n* + 1)*Cₙ*² ≤ 16ⁿ by induction. The induction step uses
16(*n* + 1)³ − 4(2*n* + 1)²(*n* + 2) = 12*n* + 8.
A positive point mass *p* would therefore
satisfy (*n* + 1)*p*² ≤ 1 for every *n*. This proves `null_singletons`.
To get `noAtoms_of_infinite`, suppose some positive measurable set is an
atom. Each rational lower half-line then has a fixed membership answer
on that set outside a null exception. Removing their countable union
leaves at most one real point, a contradiction. The separate
`ae_transcendental` uses countability of the real algebraic numbers.
For the converse, `finite_support` factors the value through a finite
product when all but finitely many coordinates are constant.

## Exact permutation criterion

[Pool module](../../../NormalityChecker/Phase87ReciprocalPools.lean)

A `Pools b` record specifies a positive length *kᵢ*, an offset *Sᵢ*, and
*nᵢ* distinct natural denominators *pᵢⱼ* ≥ *b*<sup>*kᵢ* − 1</sup>
for each pool *i* ≥ 0. Empty pools are allowed. The slot starts
*Sᵢ* + *kᵢ j* must be distinct across all slots. For each independent
uniform permutation πᵢ of the indices 0 ≤ *j* < *nᵢ*, the sum is

```math
X=\sum_{i\ge0}\sum_{j<n_i}
 b^{-(S_i+k_i j)}\frac{b^{k_i-1}}{p_{i,\pi_i(j)}}.
```

`Pools.summable` dominates the summands by distinct terms of the geometric
series. Right composition with the transposition of slots 0 and 1 preserves
the uniform law and changes the contribution for every permutation of a
nonsingleton pool, by `swap_gain`. With only finitely many such pools the
other permutations are unique. The two conclusions are **Kernel-verified**.
To restate the types in a downstream file, open `MeasureTheory` and
`NormalityChecker.Phase87Reciprocal` and use
`attribute [local instance] Pools.ordersSpace Pools.ordersSingleton`.

```lean
theorem Pools.noAtoms_iff {b : ℕ} (P : Pools b) :
    NoAtoms P.law ↔ {i | 2 ≤ P.n i}.Infinite

theorem Pools.transcendental {b : ℕ} (P : Pools b) (hi : {i | 2 ≤ P.n i}.Infinite) :
    ∀ᵐ ω ∂poolLaw P.Orders, Transcendental ℚ (total P.contribution ω)
```

## Prime specialization

[Prime module](../../../NormalityChecker/Phase87ReciprocalPrimes.lean)

`primePools hb d` explicitly enumerates the primes. Below *b*ᵈ the
label is the length minus one. Otherwise it is *d* plus the quotient
by *b*ᵈ. Labels are nondecreasing on primes and label *d* is always unused.
Each class is enumerated in increasing order and its starting offset is
the total length of all earlier classes. The range, digit length, order
of labels and injectivity of slot starts are proved. Thus a common quotient
for a late pair supplies an actual nonsingleton pool. The statement
`Pools.aligned` also allows any other pool system containing all sufficiently
late primes in their respective pools under a strictly increasing relabeling.

The specialization is **Conditional**. The kernel verifies the implication
from the following explicit premise.

```lean
def PrimeTriples : Prop :=
  ∀ L : ℕ, ∃ p q r : ℕ, L ≤ p ∧ p.Prime ∧ q.Prime ∧ r.Prime ∧
    p < q ∧ q < r ∧ r - p ≤ 398130

theorem aligned_primes {b d : ℕ} (hb : 2 ≤ b) (hw : 398130 < b ^ d)
    (gap : PrimeTriples) :
    NoAtoms (primePools hb d).law ∧
    (∀ᵐ ω ∂poolLaw (primePools hb d).Orders,
      Transcendental ℚ (total (primePools hb d).contribution ω))

theorem decimal_six (gap : PrimeTriples) :
    NoAtoms (primePools (b := 10) (by decide) 6).law ∧
    (∀ᵐ ω ∂poolLaw (primePools (b := 10) (by decide) 6).Orders,
      Transcendental ℚ (total (primePools (b := 10) (by decide) 6).contribution ω))
```

The first missing input for an unconditional kernel proof is
`PrimeTriples`. One free decimal digit would require infinitely many
nonsingleton aligned width-ten pools for this criterion. No such conclusion
follows from the displayed width comparison. The almost-everywhere statement
selects no computable permutation and gives no information about a specified
single permutation. The dimension estimates and deterministic constructions
are outside these modules. Cross-model review is not independent human peer
review.

## Module replay

Hail, Lean 4.36.0, sources `7cfddf1a6cef1bbf3791680e65b6dbfd7e978dc8`.
All four files passed with fatal warnings and all four kernel replays
succeeded. The following commands reproduce the check in an isolated
working copy with the pinned dependencies. The verification run reused
built dependencies from the Phase 86 cache and built missing imports.
The generated `types.log` gives the exact types and axiom reports for the
24 public theorems and 16 other named declarations. Its SHA-256 was
`2b4903d2db560006a299e0b2add2278572b4e15ec5158bdd666a795de8215c76`.
All 40 reports used at most `propext`, `Classical.choice` and `Quot.sound`.
This is a module check. The integrated unit build and repository audits
belong to phase verification.

```sh
set -eu
export LEAN_NUM_THREADS=2
lake build NormalityChecker.Phase78PrimeBlocks Mathlib.Combinatorics.SetFamily.LYM \
  Mathlib.Probability.ProductMeasure Mathlib.Probability.UniformOn \
  Mathlib.Data.Nat.Choose.Central Mathlib.MeasureTheory.Measure.Typeclasses.NoAtoms \
  Mathlib.Algebra.AlgebraicCard
export LEAN_PATH="$(lake env printenv LEAN_PATH)"
sha256sum NormalityChecker/Phase87Reciprocal*.lean
for s in Finite Mass Pools Primes; do
  m=NormalityChecker/Phase87Reciprocal$s
  lean -j2 -DwarningAsError=true -o .lake/build/lib/lean/$m.olean $m.lean
  echo "$s passed"
done
python3 - <<'PY'
import re,pathlib
ns='NormalityChecker.Phase87Reciprocal'
out=['import '+ns+'Primes','open '+ns]
for p in sorted(pathlib.Path('NormalityChecker').glob('Phase87Reciprocal*.lean')):
    for n in re.findall(r'^(?:theorem|instance|local instance|noncomputable def|def|abbrev) (\w+)', p.read_text(), re.M):
        q = ('Pools.' if p.stem.endswith('Pools') else '')+n
        out.extend(['#check '+q,'#print axioms '+q])
pathlib.Path('ReciprocalAudit.lean').write_text('\n'.join(out)+'\n')
PY
lean -j2 -DwarningAsError=true ReciprocalAudit.lean > types.log || { cat types.log; exit 1; }
grep 'axioms' types.log
for s in Finite Mass Pools Primes; do
  leanchecker -v NormalityChecker.Phase87Reciprocal$s > $s.log 2>&1 || { tail -30 $s.log; exit 1; }
  tail -3 $s.log
done
sha256sum types.log Finite.log Mass.log Pools.log Primes.log
```
