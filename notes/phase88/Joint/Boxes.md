# From joint Weyl sums to boxes and paired words

The [assembly](Assembly.md) now supplies the Fourier hypotheses for the actual cubic selector.

**Kernel-verified, conditional on the Fourier input.** Let *u* and *v* be any two real sequences. Suppose that for every pair of integers (*h*, *k*) other than (0, 0)

```math
\frac1N\sum_{n<N}e^{2\pi i(hu_n+kv_n)}\longrightarrow0 .
```

Then for all 0 ≤ *a* ≤ *c* ≤ 1 and 0 ≤ *a*′ ≤ *c*′ ≤ 1, the proportion of *n* < *N* for which the fractional part of *u*ₙ lies in [*a*, *c*) and, at the same *n*, that of *v*ₙ lies in [*a*′, *c*′) tends to (*c* − *a*)(*c*′ − *a*′).

Taking *u*ₙ = *b*ⁿ*x* and *v*ₙ = *b*ⁿ*y* gives the digit form. For an integer base *b* ≥ 2, each word of length *k* in *x* and each word of length *l* in *y* start at the same position with limiting frequency *b*⁻ᵏ*b*⁻ˡ. The lengths may differ, and either may be zero.

This is the analytic half of the joint square problem. It proves nothing about a particular selector. The convergence hypothesis for *X* and *X*² has to come from the separate selector work.

## Exact interface

The declarations are in `NormalityChecker.Phase88Boxes`, in [Phase88Boxes.lean](../../../NormalityChecker/Phase88Boxes.lean) (analysis) and [Phase88BoxesWords.lean](../../../NormalityChecker/Phase88BoxesWords.lean) (radix orbits). `mean`, `phase`, `shift`, `frequency`, `NormalIn`, `rectangleFrequency`, `JointUniform` and `wordAt` are the existing definitions, unchanged.

```lean
def boxFrequency (u v : ℕ → ℝ) (a c a' c' : ℝ) (N : ℕ) : ℝ :=
  ((range N).filter (fun n => (a ≤ u n ∧ u n < c) ∧ a' ≤ v n ∧ v n < c')).card / (N : ℝ)

theorem box_of_weyl (u v : ℕ → ℝ)
    (H : ∀ h k : ℤ, h ≠ 0 ∨ k ≠ 0 →
      Tendsto (mean (fun n => phase (h * u n + k * v n))) atTop (𝓝 0))
    {a c a' c' : ℝ} (ha : 0 ≤ a) (hac : a ≤ c) (hc : c ≤ 1)
    (ha' : 0 ≤ a') (hac' : a' ≤ c') (hc' : c' ≤ 1) :
    Tendsto (boxFrequency (fun n => Int.fract (u n)) (fun n => Int.fract (v n)) a c a' c')
      atTop (𝓝 ((c - a) * (c' - a')))

def PairNormalIn (b : ℕ) (x y : ℝ) : Prop :=
  2 ≤ b ∧ ∀ k l m m' : ℕ, m < b ^ k → m' < b ^ l →
    Tendsto (boxFrequency (shift b x) (shift b y)
        (m / (b : ℝ) ^ k) ((m + 1) / (b : ℝ) ^ k) (m' / (b : ℝ) ^ l) ((m' + 1) / (b : ℝ) ^ l))
      atTop (𝓝 (1 / (b : ℝ) ^ k * (1 / (b : ℝ) ^ l)))

theorem pairNormalIn_of_factored_weyl {b : ℕ} (hb : 2 ≤ b) (x y : ℝ)
    (H : ∀ h k : ℤ, h ≠ 0 ∨ k ≠ 0 →
      Tendsto (mean (fun n => phase ((b : ℝ) ^ n * (h * x + k * y)))) atTop (𝓝 0)) :
    PairNormalIn b x y
```

| Declaration | Content |
| --- | --- |
| `rectangle_of_weyl` | The criterion for arbitrary real sequences in every finite dimension *d* |
| `jointUniform_of_weyl` | The radix orbit in dimension *d*, concluding the existing `JointUniform` |
| `pairNormalIn_of_weyl` | The bridge with phase *h*(*b*ⁿ*x*) + *k*(*b*ⁿ*y*) |
| `PairNormalIn.words` | Frequencies of the literal words read by `wordAt` |
| `PairNormalIn.left`, `right`, `symm` | Each coordinate satisfies `NormalIn`, and the coordinates may be exchanged |
| `not_pairNormalIn_self` | `PairNormalIn b x x` is false for every *b* and *x* |

A word is encoded by an integer *m* < *b*ᵏ with leading zeros, on a half-open cylinder, exactly as in `NormalIn`. At radix rationals this selects the terminating expansion.

## Fitting the Phase 87 square

Phase 87's [square_fourier](../../../NormalityChecker/Phase87SquareNormal.lean) supplies only the row *h* = 0, and only for that stream. For whichever single selector the joint construction produces, with class-zero value `X`, the remaining obligation in base *b* is exactly

```lean
∀ h k : ℤ, h ≠ 0 ∨ k ≠ 0 →
  Tendsto (mean (fun n => phase ((b : ℝ) ^ n * (h * X + k * X ^ 2)))) atTop (𝓝 0)
```

Then `pairNormalIn_of_factored_weyl hb X (X ^ 2)` gives the paired words. The quantifier over bases stays outside, so one selector may serve all *b*. The audit below checks this fit on the Phase 87 value, **with the Fourier statement as an explicit hypothesis**. It is not a claim that the Phase 87 stream satisfies it. The hypothesis of `pairNormalIn_of_weyl` is also definitionally [Phase 75's](../../../NormalityChecker/Phase75Diagonal.lean) `JointWeyl b x y`.

## Proof

1. Write *T* for the product of *d* circles. A nonzero integer vector *t* has some nonzero coordinate, so the integral of its character over *T* factors and vanishes. The hypothesis is therefore convergence of the empirical mean of each nonzero character to its integral. The zero character has mean one for *N* ≥ 1.
2. Linearity extends this to trigonometric polynomials. They are uniformly dense in the continuous functions on *T* (Mathlib's `UnitAddTorus.span_mFourier_closure_eq_top`), and an ε/3 estimate gives every continuous function.
3. For δ > 0 bound the indicator of a box between products of the lower and upper trapezoids in [Weyl.lean](../../../NormalityChecker/Analysis/Weyl.lean). With side lengths *s*ᵢ the integrals are at least the product of max(0, *s*ᵢ − 2δ) and at most the product of *s*ᵢ + 2δ. Letting *N* → ∞ and then δ → 0 gives the volume.
4. Cylinders of lengths *k* and *l* have sides *b*⁻ᵏ and *b*⁻ˡ, which gives the word statement.

## Prior comparison

This is Weyl's classical multidimensional criterion. No mathematical novelty is claimed. The existing [rectangle_of_scalar_normal](../../../NormalityChecker/JointWeyl.lean) already gives `JointUniform` for radix orbits when every nonzero integer combination of the coordinates is normal. For orbits its hypothesis follows from the one here by applying the Fourier hypothesis to all multiples of a pair. The additions are the version for arbitrary sequences, the direct Fourier hypothesis, and the paired-word definition with its literal reading. The earlier module keeps its general steps private, so the density and trapezoid arguments are repeated with adjustments instead of changing it.

## Controls and remaining hypotheses

- **Two normal marginals are insufficient.** Take *x* = *y*. The digits 0 and 1 never occur together, so `PairNormalIn` fails. The audit instantiates this with the Phase 87 square, which is normal in every base.
- **The hypothesis detects that failure.** For *x* = *y* the pair (1, −1) has every phase equal to one, and the audit proves that `JointWeyl b x x` is false.
- **The zero pair must be excluded.** Its mean is one for every *N* ≥ 1.
- The result is qualitative. It gives no rate, no discrepancy bound and no uniformity in the word lengths. The converse, from paired words to Fourier sums, is not proved here.
- The only remaining input for the joint square is the displayed Fourier obligation. The smallest next test is its mixed row *h* = *k* = 1 on the new selector, together with the pure linear rows on the **same** stream.

No registry entry, build-unit assignment, generated file or benchmark status changes here. Both modules import only NormalityCore modules, so they can be assigned to that unit at integration. Cross-model review is not independent human peer review, and no review of this package has yet been made.

## Replay on Hail

Base `fa73d60f7b49455953a164a74c8ae4d362bd58f6`. The two Lean files are pinned at `68c88a68d07e315adf13715f0b6eeaebbacc8107`, tree `f29d823a92eaa2c189712b69c8539f6dd5f7ba2c`. The replay used a clean `git -c core.autocrlf=false archive` of that commit, so the two hashes printed below are the committed blobs. A first replay compiled copies whose line endings had been converted to CRLF, with the same outcome apart from those hashes, and this one replaces it. It ran in a private directory with a private copy of the built Phase 87 dependencies. The Lean sources of those dependencies agree with the base. Lean is version 4.36.0. The project-wide `lake build`, `Audit.lean` and `scripts/verify.sh` were not run in this package and remain for integration.

Save the audit as `../audit.lean` and run the following from the checkout root with the dependencies in `.lake`.

```bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=2
modules=(Phase88Boxes Phase88BoxesWords)
for m in "${modules[@]}"; do
  f=NormalityChecker/$m; o=.lake/build/lib/lean/$f
  git hash-object --no-filters "$f.lean"
  lake env lean -j2 -DwarningAsError=true -o "$o.olean" -i "$o.ilean" "$f.lean"
  echo "$m compiled"
done
lake env lean -j2 -DwarningAsError=true ../audit.lean > ../audit.log 2>&1 & p0=$!
lake env leanchecker -v NormalityChecker.Phase88Boxes > ../k1.log 2>&1 & p1=$!
lake env leanchecker -v NormalityChecker.Phase88BoxesWords > ../k2.log 2>&1 & p2=$!
s=0; wait $p0 || s=1; wait $p1 || s=1; wait $p2 || s=1
cat ../audit.log ../k1.log ../k2.log
exit $s
```

The audit file, SHA-256 `c6e86f2b6bfab3c5723572a899640975b2e48772157ed9b1e3226254628402f9` with LF line endings:

```lean
import NormalityChecker.Phase88BoxesWords
import NormalityChecker.Phase75Diagonal
import NormalityChecker.Phase87SquareNormal
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  for m in [`NormalityChecker.Phase88Boxes, `NormalityChecker.Phase88BoxesWords] do
    let some i := env.getModuleIdx? m | throwError "Missing module {m}"
    let names := env.header.moduleData[i.toNat]!.constNames
    if names.isEmpty then throwError "Empty module {m}"
    for n in names do
      unless env.contains n do throwError "Missing declaration {n}"
      let axs ← collectAxioms n
      if axs.any (fun a => !allowed.contains a) then
        throwError "Unexpected dependency for {n}: {axs}"
    logInfo m!"Checked {names.size} declarations in {m}."

open NormalityChecker Phase88Boxes Filter Topology
#check @rectangle_of_weyl
#check @box_of_weyl
#check @jointUniform_of_weyl
#check @pairNormalIn_of_weyl
#check @pairNormalIn_of_factored_weyl
#check @PairNormalIn.words
#check @not_pairNormalIn_self
#print axioms rectangle_of_weyl
#print axioms box_of_weyl
#print axioms jointUniform_of_weyl
#print axioms PairNormalIn.words
#print axioms pairNormalIn_of_factored_weyl
#print axioms not_pairNormalIn_self

-- Phase 75's `JointWeyl` is definitionally the hypothesis.
example {b : ℕ} (hb : 2 ≤ b) {x y : ℝ} (H : Phase75Diagonal.JointWeyl b x y) :
    PairNormalIn b x y := pairNormalIn_of_weyl hb x y H

-- The Phase 87 class-zero value and its square: only the Fourier input is missing.
example (b : ℕ) (hb : 2 ≤ b)
    (H : ∀ h k : ℤ, h ≠ 0 ∨ k ≠ 0 → Tendsto (mean (fun n => phase ((b : ℝ) ^ n *
      (h * Phase87Square.X + k * Phase87Square.X ^ 2)))) atTop (𝓝 0)) :
    PairNormalIn b (Phase85Deterministic.value Phase87Square.sqLabels
        (Phase85Patterns.singleLabel 0))
      ((Phase85Deterministic.value Phase87Square.sqLabels
        (Phase85Patterns.singleLabel 0)) ^ 2) :=
  pairNormalIn_of_factored_weyl hb _ _ H

-- Agreement with the earlier scalar criterion.
example {b : ℕ} (hb : 2 ≤ b) {x y : ℝ}
    (N : ∀ h k : ℤ, h ≠ 0 ∨ k ≠ 0 → NormalIn b (h * x + k * y)) : PairNormalIn b x y :=
  pairNormalIn_of_factored_weyl hb x y fun h k hk => by
    simpa using fourier_of_normal (N h k hk) 1 one_ne_zero

-- Equal coordinates fail the hypothesis itself, at the pair (1,-1).
example (b : ℕ) (x : ℝ) : ¬ Phase75Diagonal.JointWeyl b x x := by
  intro H
  have h := H 1 (-1) (Or.inl one_ne_zero)
  have e : Phase75Diagonal.mixed b x x 1 (-1) = fun _ => 1 := by
    funext n; simp [Phase75Diagonal.mixed, phase]
  rw [e] at h
  have one : Tendsto (mean (fun _ => 1)) atTop (𝓝 (1 : ℂ)) := by
    apply (tendsto_const_nhds (x := (1 : ℂ))).congr'
    filter_upwards [eventually_gt_atTop 0] with n hn
    simp [mean, hn.ne']
  exact (one_ne_zero : (1 : ℂ) ≠ 0) (tendsto_nhds_unique one h)

-- Two normal marginals are insufficient, with the Phase 87 square as an actual witness.
example (b : ℕ) (hb : 2 ≤ b) :
    ¬ ∀ x y : ℝ, NormalIn b x → NormalIn b y → PairNormalIn b x y := fun H =>
  not_pairNormalIn_self b _
    (H _ _ (Phase87Square.square_normal b hb) (Phase87Square.square_normal b hb))
```

The replay exited 0. Compilation and the audit used fatal warnings, the 39 declarations of the two modules (including private and generated ones) depend only on the three standard axioms, and both kernel replays passed. The complete output has SHA-256 `7a7118e118ac2d38c60c0115cd96cb830c129d84eead678d777b736dd46b4302`.

```text
3e8e41b1494f4991f61505fb3a3de6ec8a2ff252
Phase88Boxes compiled
bf870cbd8b6ed75de57da845a50d8e4668b2f45d
Phase88BoxesWords compiled
Checked 24 declarations in NormalityChecker.Phase88Boxes.
Checked 15 declarations in NormalityChecker.Phase88BoxesWords.
@rectangle_of_weyl : ∀ {d : ℕ} (u : ℕ → Fin d → ℝ),
  (∀ (t : Fin d → ℤ), t ≠ 0 → Tendsto (mean fun n => phase (∑ i, ↑(t i) * u n i)) atTop (𝓝 0)) →
    ∀ (a c : Fin d → ℝ),
      (∀ (i : Fin d), 0 ≤ a i) →
        (∀ (i : Fin d), a i ≤ c i) →
          (∀ (i : Fin d), c i ≤ 1) →
            Tendsto (rectangleFrequency (fun n i => Int.fract (u n i)) a c) atTop (𝓝 (∏ i, (c i - a i)))
box_of_weyl : ∀ (u v : ℕ → ℝ),
  (∀ (h k : ℤ), h ≠ 0 ∨ k ≠ 0 → Tendsto (mean fun n => phase (↑h * u n + ↑k * v n)) atTop (𝓝 0)) →
    ∀ {a c a' c' : ℝ},
      0 ≤ a →
        a ≤ c →
          c ≤ 1 →
            0 ≤ a' →
              a' ≤ c' →
                c' ≤ 1 →
                  Tendsto (boxFrequency (fun n => Int.fract (u n)) (fun n => Int.fract (v n)) a c a' c') atTop
                    (𝓝 ((c - a) * (c' - a')))
@jointUniform_of_weyl : ∀ {b d : ℕ} (x : Fin d → ℝ),
  (∀ (t : Fin d → ℤ), t ≠ 0 → Tendsto (mean fun n => phase (∑ i, ↑(t i) * (↑b ^ n * x i))) atTop (𝓝 0)) →
    JointUniform b x
@pairNormalIn_of_weyl : ∀ {b : ℕ},
  2 ≤ b →
    ∀ (x y : ℝ),
      (∀ (h k : ℤ), h ≠ 0 ∨ k ≠ 0 → Tendsto (mean fun n => phase (↑h * (↑b ^ n * x) + ↑k * (↑b ^ n * y))) atTop (𝓝 0)) →
        PairNormalIn b x y
@pairNormalIn_of_factored_weyl : ∀ {b : ℕ},
  2 ≤ b →
    ∀ (x y : ℝ),
      (∀ (h k : ℤ), h ≠ 0 ∨ k ≠ 0 → Tendsto (mean fun n => phase (↑b ^ n * (↑h * x + ↑k * y))) atTop (𝓝 0)) →
        PairNormalIn b x y
@PairNormalIn.words : ∀ {b : ℕ} {x y : ℝ},
  PairNormalIn b x y →
    ∀ {k l m m' : ℕ},
      m < b ^ k →
        m' < b ^ l →
          Tendsto
            (fun N =>
              ↑{n ∈ Finset.range N |
                      SimpleNormalityKernel.wordAt b k x n = m ∧ SimpleNormalityKernel.wordAt b l y n = m'}.card /
                ↑N)
            atTop (𝓝 (1 / ↑b ^ k * (1 / ↑b ^ l)))
not_pairNormalIn_self : ∀ (b : ℕ) (x : ℝ), ¬PairNormalIn b x x
'NormalityChecker.Phase88Boxes.rectangle_of_weyl' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Boxes.box_of_weyl' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Boxes.jointUniform_of_weyl' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Boxes.PairNormalIn.words' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Boxes.pairNormalIn_of_factored_weyl' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Boxes.not_pairNormalIn_self' depends on axioms: [propext, Classical.choice, Quot.sound]
replaying NormalityChecker.Phase88Boxes
replaying NormalityChecker.Phase88BoxesWords
```
