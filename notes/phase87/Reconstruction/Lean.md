# Minimum Boolean recovery in Lean

**Kernel-verified.** Let *t* be a nonempty finite set of atoms. Give each distinct
nonempty proper subset *x* in a family *s* a weight *w*(*x*) in an additive
commutative group, and fix a nonzero target *c*. For every nonempty subset
*r* of *t* with at most *d* atoms, require

```math
\sum_{x\in s,\ r\subseteq x} w(x) = c.
```

For each natural *d*, recovery is possible exactly when |*t*| ≥ *d* + 1.
The minimum number of queries is 2^(*d* + 1) − 2. In a torsion-free group
every minimum family comes from partitioning *t* into *d* + 1 nonempty groups.
Take every nonempty proper union of groups once. If a union omits *m* groups,
give it weight (−1)^(*m* + 1) *c*. All such choices work.

The [Phase 86 argument, §5](../../phase86/Endpoints/README.md#5-exceptional-rows-polynomial-versus-additive-e2)
already gives the all-degree support bound and the alternating construction.
The [recheck](../../../reviews/phase86/E-recheck-1.md) tests the first small
cases. This [Lean module](../../../NormalityChecker/Phase87Reconstruction.lean)
proves the bounds, classifies minimum supports by exchanging coordinates,
and verifies both directions of the recovery classification.

## Formal interface

The namespace is `NormalityChecker.Phase87Reconstruction`. The following
statements use the module's implicit variables. The ambient type of atoms may
be infinite. A vertex is a finite subset, and `moment s w r` is the sum above,
also defined at the empty set. The function `alternate n a` negates *a* exactly
*n* times.

```lean
open Finset

variable {α A : Type*} [DecidableEq α] [AddCommGroup A]
  {s : Finset (Finset α)} {w : Finset α → A} {t u v : Finset α} {d : ℕ} {c : A}

def ProperQueries (t : Finset α) (s : Finset (Finset α)) : Prop :=
  ∀ x ∈ s, x.Nonempty ∧ x ⊂ t

def Recovers (t : Finset α) (s : Finset (Finset α)) (w : Finset α → A) (c : A) (d : ℕ) : Prop :=
  ∀ r : Finset α, r ⊆ t → r.Nonempty → r.card ≤ d → moment s w r = c

theorem support_bound (hn : ∃ x ∈ s, w x ≠ 0)
    (hz : ∀ r : Finset α, r.card ≤ d → moment s w r = 0) :
    2 ^ (d + 1) ≤ s.card

theorem recovery_bound (ht : t.Nonempty) (hp : ProperQueries t s)
    (hc : c ≠ 0) (hr : Recovers t s w c d) :
    2 ^ (d + 1) ≤ s.card + 2

theorem recovery_degree_lt (ht : t.Nonempty) (hp : ProperQueries t s)
    (hc : c ≠ 0) (hr : Recovers t s w c d) : d < t.card

theorem recovery_exists (c : A) (hd : d < t.card) :
    ∃ (s : Finset (Finset α)) (w : Finset α → A),
      ProperQueries t s ∧ Recovers t s w c d ∧ s.card + 2 = 2 ^ (d + 1)
```

The two equality statements below give the exact coordinate and sign conclusions.
In the first, the constant coordinates are precisely the ones exempted by the
two existence premises. In the second, the family gains the empty and full
vertices before projection. The converse `inclusion_exclusion` assumes the
displayed cube, copy and sign conditions, together with `ht` and `hp`, and
proves `Recovers t s w c d ∧ s.card + 2 = 2 ^ (d + 1)`. It needs neither
torsion-freeness nor a nonzero target.

```lean
theorem support_equality [IsAddTorsionFree A] (hw : ∃ x ∈ s, w x ≠ 0)
    (hz : ∀ r : Finset α, r.card ≤ d → moment s w r = 0)
    (he : s.card = 2 ^ (d + 1)) :
    ∃ u : Finset α, u.card = d + 1 ∧ moment s w u ≠ 0 ∧
      s.image (fun x => x ∩ u) = u.powerset ∧
      Set.InjOn (fun x => x ∩ u) (s : Set (Finset α)) ∧
      (∀ i : α, (∃ x ∈ s, i ∈ x) → (∃ y ∈ s, i ∉ y) →
        ∃ j ∈ u, (∀ z ∈ s, i ∈ z ↔ j ∈ z) ∨ (∀ z ∈ s, i ∈ z ↔ j ∉ z)) ∧
      ∀ x ∈ s, w x = alternate (u \ x).card (moment s w u)

theorem recovery_equality [IsAddTorsionFree A] (ht : t.Nonempty) (hp : ProperQueries t s)
    (hc : c ≠ 0) (hr : Recovers t s w c d) (he : s.card + 2 = 2 ^ (d + 1)) :
    ∃ u ⊆ t, u.card = d + 1 ∧
      (insert ∅ (insert t s)).image (fun x => x ∩ u) = u.powerset ∧
      Set.InjOn (fun x => x ∩ u) (↑(insert ∅ (insert t s)) : Set (Finset α)) ∧
      (∀ i ∈ t, ∃ j ∈ u, ∀ x ∈ s, i ∈ x ↔ j ∈ x) ∧
      ∀ x ∈ s, w x = alternate ((u \ x).card + 1) c
```

## Proof

**Support.** Discard zero weights. A vertex of largest cardinality witnesses a
nonzero moment because it has no other superset left. Choose a set *u* of
minimum cardinality with nonzero moment *M*(*u*). If all moments through
degree *d*, including the constant moment, vanish, then |*u*| ≥ *d* + 1.
For each *y* ⊆ *u*, `fiber_sum` gives

```math
\sum_{x\in s,\ x\cap u=y} w(x) = (-1)^{|u|-|y|} M(u).
```

Indeed, start with the bits in *y* required and forbid the remaining bits
of *u* one at a time. Forbidding a bit subtracts the mass with that bit
required from the unrestricted mass. Induction leaves just the term for *u*
because every proper submoment vanishes. Thus all 2^|*u*| patterns occur.

**Equality.** At the bound, |*u*| = *d* + 1 and each pattern lifts uniquely.
Each vertex has nonzero weight. Let *i* be a varying coordinate outside *u*.
Some pivot *j* in *u* can be exchanged for *i* while keeping the moment
nonzero. Otherwise restrict the measure to vertices containing *i*. Every
proper submoment on *u* still vanishes. For size at most *d* − 1 this follows
by adjoining *i*, and for size *d* it follows from the assumed failure of
every exchange. The fiber formula on this restricted measure makes the
missing fiber force all fibers to have zero weight, contradicting the
retained vertex.

Both pivot sets now give alternating formulas for the same weights. At any
vertex where *i* and *j* agree the two top moments must coincide. At a
disagreement they must be negatives of each other. A nonzero weight in a
torsion-free group cannot equal its negative. Hence the coordinates agree
everywhere or disagree everywhere. When the empty and full vertices occur,
every coordinate of *t* varies and the empty vertex excludes complements.
This is `endpoint_equality`.

**Recovery.** Insert the full vertex with weight −*c* and the empty vertex
with weight *c* − ∑ *w*(*x*). All required moments now vanish, including
degree zero. Moments involving atoms outside *t* are already zero. Apply
the support bound and subtract the two added slots. Testing *r* = *t*
directly excludes |*t*| ≤ *d*. At equality, the full vertex fixes the
alternating normalization. The copies of each pivot form one group, and the
bijection onto its power set leaves no omitted union or spare query.

**Converse.** For any test *r*, its atoms occupy at most *d* groups.
Toggle an unused group. The two signs cancel in the augmented cube, the
empty vertex fails the nonempty test, and the full vertex contributes −*c*.
To construct a minimum family, select *d* + 1 pivots and assign every
remaining atom to the first chosen group.

## Controls and limits

Degree zero has no nonempty tests and costs zero. Degrees 1 through 5 give
2, 6, 14, 30 and 62 queries by substitution. A complementary pair with both
weights *c* passes every singleton test. It fails the pair test on atoms in
different groups. A zero target admits the empty family in every degree.
Repeated queries are merged by summing their weights, and zero weights
are allowed in the input.

The first step outside this module is deriving `Recovers` from a specified
polynomial identity. In particular, constancy on a constrained affine space
or equality of particular numerical values supplies no such premise by
itself. The [mixed construction](../../phase86/Mixed/README.md) has its own
affine restrictions. The Lean results here imply no digit law or algebraic
independence statement.

## Standalone replay

The source was checked on Hail using Lean 4.36.0, in an isolated archive
of base `90e2b497e79f985eae9718085112eb0fa12d9626` with the new module
overlaid and a private copy of the built dependencies. From the repository
root with those dependencies available, run the following commands.

```sh
set -eu
module=NormalityChecker.Phase87Reconstruction
src=NormalityChecker/Phase87Reconstruction.lean
out=.lake/build/lib/lean/NormalityChecker/Phase87Reconstruction.olean
export LEAN_NUM_THREADS=2
lake env lean -j2 -DwarningAsError=true -o "$out" "$src"
audit=$(mktemp --suffix=.lean)
{
  echo "import $module"
  echo "open $module"
  awk '/^(def|theorem) / {print "#print axioms", $2}' "$src"
} > "$audit"
lake env lean -j2 -DwarningAsError=true "$audit"
lake env leanchecker -v "$module"
sha256sum "$src"
```

Compilation and kernel replay passed. The nine public theorems and four of
the five public definitions reported only `propext`, `Classical.choice` and
`Quot.sound`. The definition `alternate` reported only `propext`. The LF
source SHA-256 was
`d514173219fc6a321bdc3cef823e57823a0095a976b010a58de4f610b069abe0`.
This checks the individual module. Phase-wide integration and verification
are separate. Cross-model review is not independent human peer review.
