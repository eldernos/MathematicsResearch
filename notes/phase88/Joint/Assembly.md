# Joint boxes and digit words of a value, its square and its cube

**Kernel-verified.** Let λ be the terminating selector `jointLabels` of [Phase88JointBin.lean](../../../NormalityChecker/Phase88JointBin.lean), and let *S* be the set of positive odd integers *m* with λ(*m*) = 0. Put

```math
X=\sum_{m\in S}\frac{2}{m3^m}.
```

Let *b* ≥ 2 be any integer base. Take any word of length *k*, any word of length *l* and any word of length *r* in base *b*. The proportion of positions *n* < *N* at which the first word begins in *X*, the second in *X*² and the third in *X*³, all at the same *n*, tends to

```math
b^{-(k+l+r)}
```

as *N* → ∞. The lengths may differ, and any of them may be zero. More generally, the fractional parts of *b*ⁿ*X*, *b*ⁿ*X*² and *b*ⁿ*X*³ lie together in each half-open box in the unit cube with limiting frequency equal to its volume. The same statements hold for the pair (*X*, *X*²).

For example, in base 2 the digits 0, 1, 1 of *X*, *X*², *X*³ occur together at a common position with frequency 1/8.

There is **no remaining hypothesis**. One selector serves every case. It takes no base, box or word as input.

## Exact declarations

All are in `NormalityChecker.Phase88Joint`, in [Phase88JointWords.lean](../../../NormalityChecker/Phase88JointWords.lean).

| Declaration | Content |
| --- | --- |
| `pair_normal` | `PairNormalIn b X (X ^ 2)` for every *b* ≥ 2 |
| `pair_box` | Area law for every half-open rectangle |
| `pair_words` | Frequency *b*⁻⁽ᵏ⁺ˡ⁾ for every pair of words |
| `triple_uniform` | `JointUniform b ![X, X ^ 2, X ^ 3]` for every *b* ≥ 2 |
| `triple_box` | Volume law for every half-open box |
| `triple_words` | Frequency *b* to the power −(*k* + *l* + *m*) for every triple of words |
| `selector_words` | `triple_words` with the constant given by its series in `jointLabels` |
| `words_of_jointUniform` | General step from `JointUniform` to words in any finite dimension |

```lean
theorem triple_words (b : ℕ) (hb : 2 ≤ b) {k l m u v w : ℕ}
    (hu : u < b ^ k) (hv : v < b ^ l) (hw : w < b ^ m) :
    Tendsto (fun N : ℕ => (((range N).filter (fun n => wordAt b k X n = u ∧
        wordAt b l (X ^ 2) n = v ∧ wordAt b m (X ^ 3) n = w)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ (k + l + m)))
```

Here `wordAt b k x n` is the integer whose base-*b* digits, with leading zeros, are the digits of *x* at positions *n* + 1, …, *n* + *k*. The box theorems write out `Int.fract` and the count, with no auxiliary frequency function in their statements.

## Proof

1. [Phase88JointNormal.lean](../../../NormalityChecker/Phase88JointNormal.lean) proves `joint_fourier` and `triple_fourier` for this *X*. They give vanishing Fourier means at every nonzero integer pair and triple, in every base. [The selector note](README.md) explains the argument.
2. [Phase88Boxes.lean](../../../NormalityChecker/Phase88Boxes.lean) and [Phase88BoxesWords.lean](../../../NormalityChecker/Phase88BoxesWords.lean) prove that such vanishing means imply the box law for arbitrary sequences. [The box note](Boxes.md) gives the proof. The pair uses `box_of_weyl` and `pairNormalIn_of_factored_weyl`. The triple uses `jointUniform_of_weyl` in dimension three. A nonzero integer vector has a nonzero entry, which is the exact hypothesis of `triple_fourier`.
3. A word of length *k* with value *v* begins at position *n* + 1 exactly when the fractional part of *b*ⁿ*x* lies in [*v*/*b*ᵏ, (*v* + 1)/*b*ᵏ). The product of the side lengths gives the word frequency.

The two inputs concern the same constant by construction. Both use `Phase88Joint.X`, which is by definition the class-zero value of `jointLabels`. The audit checks this by `rfl`, and `selector_words` replaces it by the explicit series. A separate bridge module was not needed.

## Scope

- This replaces the paper deduction named under *Scope of the conversion* in [the selector note](README.md), and it discharges the Fourier obligation stated in [the box note](Boxes.md), for the joint selector. Neither statement is asserted for the Phase 87 square selector.
- Normality of *X* and of *X*² separately would not suffice. The audit proves that *X* is normal in every base *b* ≥ 2 while the pair (*X*, *X*) fails `PairNormalIn`.
- The limits are qualitative. There is no rate, no discrepancy bound and no uniformity in the word lengths or the base. The bases are treated one at a time, and nothing is claimed about words in different bases at a common position.
- The selector menu stops at degree three, so nothing is claimed for *X*⁴.
- *X* is a constructed number. No classical constant and no benchmark status is affected. Weyl's criterion is classical, and [LS-44](../../phase85/Efficient/README.md) already gives stronger rational-image conclusions on paper for a different program.
- Computability of *X* rests on the executable definition of `jointLabels` and the tail bound in the selector note. The theorems here do not include a formal statement of computability or a running time.

Cross-model review is not independent human peer review, and this assembly has not yet been reviewed.

## Replay on Hail

The replay used a private directory containing a clean `git -c core.autocrlf=false archive` of base `d0617ef1e2ada7ab69c714e9df6b17eef7fb778e` and a private copy of the built Phase 87 dependencies. The Lean sources of those dependencies and the Lake manifest agree with the base. The five earlier Phase 88 modules were compiled first with fatal warnings, in the order `Boxes`, `BoxesWords` and `JointBin`, `JointResidual`, `JointNormal`. Their sources had these committed blob hashes.

```text
3e8e41b1494f4991f61505fb3a3de6ec8a2ff252  Phase88Boxes.lean
bf870cbd8b6ed75de57da845a50d8e4668b2f45d  Phase88BoxesWords.lean
d8509af51a70b0481ea30c0a7f65117732628244  Phase88JointBin.lean
807ea96c26855a0b4bd9c266d3d648f4f8e72abd  Phase88JointResidual.lean
f28fe5a9c160dc6779629757686f194f309cb797  Phase88JointNormal.lean
```

To repeat that step from the checkout root, with the dependencies in `.lake`:

```bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=4
for m in Boxes BoxesWords JointBin JointResidual JointNormal; do
  f=NormalityChecker/Phase88$m; o=.lake/build/lib/lean/$f
  git hash-object --no-filters "$f.lean"
  lake env lean -DwarningAsError=true -o "$o.olean" -i "$o.ilean" "$f.lean"
done
```

Then save the audit below as `../audit.lean` and run this script from the same root.

```bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=2
f=NormalityChecker/Phase88JointWords; o=.lake/build/lib/lean/$f
git hash-object --no-filters "$f.lean"
lake env lean -DwarningAsError=true -o "$o.olean" -i "$o.ilean" "$f.lean"
echo "Phase88JointWords compiled"
lake env lean -DwarningAsError=true ../audit.lean > ../audit.log 2>&1 & p0=$!
printf '%s\n' Boxes BoxesWords JointBin JointResidual JointNormal JointWords |
  xargs -P 3 -I{} sh -c 'lake env leanchecker -v NormalityChecker.Phase88{} > ../k-{}.log 2>&1' & p1=$!
s=0; wait $p0 || s=1; wait $p1 || s=1
cat ../audit.log
for m in Boxes BoxesWords JointBin JointResidual JointNormal JointWords; do cat "../k-$m.log"; done
exit $s
```

The audit has SHA-256 `df5a529a6892768da5256f45172abb551d4123af4232ccec86df9eb2d287b8a9` with LF line endings.

```lean
import NormalityChecker.Phase88JointWords
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  for m in [`NormalityChecker.Phase88Boxes, `NormalityChecker.Phase88BoxesWords,
            `NormalityChecker.Phase88JointBin, `NormalityChecker.Phase88JointResidual,
            `NormalityChecker.Phase88JointNormal, `NormalityChecker.Phase88JointWords] do
    let some i := env.getModuleIdx? m | throwError "Missing module {m}"
    let names := env.header.moduleData[i.toNat]!.constNames
    if names.isEmpty then throwError "Empty module {m}"
    for n in names do
      unless env.contains n do throwError "Missing declaration {n}"
      let axs ← collectAxioms n
      if axs.any (fun a => !allowed.contains a) then
        throwError "Unexpected dependency for {n}: {axs}"
    logInfo m!"Checked {names.size} declarations in {m}."

open NormalityChecker Phase88Joint Phase88Boxes SimpleNormalityKernel Finset Filter Topology
#check @words_of_jointUniform
#check @pair_normal
#check @pair_box
#check @pair_words
#check @triple_uniform
#check @triple_box
#check @triple_words
#check @selector_words
#print axioms words_of_jointUniform
#print axioms pair_normal
#print axioms pair_box
#print axioms pair_words
#print axioms triple_uniform
#print axioms triple_box
#print axioms triple_words
#print axioms selector_words

-- The constant is the class-zero value of the one joint selector.
example : X = Phase85Deterministic.value jointLabels (Phase85Patterns.singleLabel 0) := rfl

-- Binary digits 0, 1, 1 of X, X², X³ at a common position have frequency 1/8.
example : Tendsto (fun N : ℕ => (((range N).filter (fun n => wordAt 2 1 X n = 0 ∧
    wordAt 2 1 (X ^ 2) n = 1 ∧ wordAt 2 1 (X ^ 3) n = 1)).card : ℝ) / N) atTop (𝓝 (1 / 8)) := by
  have h := triple_words 2 le_rfl (k := 1) (l := 1) (m := 1) (u := 0) (v := 1) (w := 1)
    (by decide) (by decide) (by decide)
  norm_num at h ⊢
  exact h

-- Empty words in the last coordinate return the pair law.
example (b : ℕ) (hb : 2 ≤ b) {k l u v : ℕ} (hu : u < b ^ k) (hv : v < b ^ l) :
    Tendsto (fun N : ℕ => (((range N).filter (fun n => wordAt b k X n = u ∧
      wordAt b l (X ^ 2) n = v ∧ wordAt b 0 (X ^ 3) n = 0)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ (k + l))) :=
  triple_words b hb (m := 0) (w := 0) hu hv (by simp)

-- Normal marginals alone do not suffice: the pair (X, X) fails.
example (b : ℕ) (hb : 2 ≤ b) : NormalIn b X ∧ ¬ PairNormalIn b X X :=
  ⟨linear_normal b hb, not_pairNormalIn_self b X⟩
```

The replay exited 0. Compilation and the audit used fatal warnings. All 170 declarations of the six Phase 88 modules, 11 of them in the new one and including private and generated names, depend only on `propext`, `Classical.choice` and `Quot.sound`. All six `leanchecker` kernel replays passed. The complete output has SHA-256 `7d83307df90f97bfe66c24bbceb062ab79843d8fff30b6861973ee33b068e7d7`.

```text
5eb76a079561ea1be3d55873864cb58e139eb3ce
Phase88JointWords compiled
Checked 24 declarations in NormalityChecker.Phase88Boxes.
Checked 15 declarations in NormalityChecker.Phase88BoxesWords.
Checked 63 declarations in NormalityChecker.Phase88JointBin.
Checked 30 declarations in NormalityChecker.Phase88JointResidual.
Checked 27 declarations in NormalityChecker.Phase88JointNormal.
Checked 11 declarations in NormalityChecker.Phase88JointWords.
@words_of_jointUniform : ∀ {b d : ℕ},
  2 ≤ b →
    ∀ {x : Fin d → ℝ},
      JointUniform b x →
        ∀ (k v : Fin d → ℕ),
          (∀ (i : Fin d), v i < b ^ k i) →
            Tendsto (fun N => ↑(#({n ∈ range N | ∀ (i : Fin d), wordAt b (k i) (x i) n = v i})) / ↑N) atTop
              (𝓝 (1 / ↑b ^ ∑ i, k i))
pair_normal : ∀ (b : ℕ), 2 ≤ b → PairNormalIn b X (X ^ 2)
pair_box : ∀ (b : ℕ),
  2 ≤ b →
    ∀ {a c a' c' : ℝ},
      0 ≤ a →
        a ≤ c →
          c ≤ 1 →
            0 ≤ a' →
              a' ≤ c' →
                c' ≤ 1 →
                  Tendsto
                    (fun N =>
                      ↑(#({n ∈ range N |
                              (a ≤ Int.fract (↑b ^ n * X) ∧ Int.fract (↑b ^ n * X) < c) ∧
                                a' ≤ Int.fract (↑b ^ n * X ^ 2) ∧ Int.fract (↑b ^ n * X ^ 2) < c'})) /
                        ↑N)
                    atTop (𝓝 ((c - a) * (c' - a')))
pair_words : ∀ (b : ℕ),
  2 ≤ b →
    ∀ {k l v w : ℕ},
      v < b ^ k →
        w < b ^ l →
          Tendsto (fun N => ↑(#({n ∈ range N | wordAt b k X n = v ∧ wordAt b l (X ^ 2) n = w})) / ↑N) atTop
            (𝓝 (1 / ↑b ^ (k + l)))
triple_uniform : ∀ (b : ℕ), 2 ≤ b → JointUniform b ![X, X ^ 2, X ^ 3]
triple_box : ∀ (b : ℕ),
  2 ≤ b →
    ∀ {a₁ c₁ a₂ c₂ a₃ c₃ : ℝ},
      0 ≤ a₁ →
        a₁ ≤ c₁ →
          c₁ ≤ 1 →
            0 ≤ a₂ →
              a₂ ≤ c₂ →
                c₂ ≤ 1 →
                  0 ≤ a₃ →
                    a₃ ≤ c₃ →
                      c₃ ≤ 1 →
                        Tendsto
                          (fun N =>
                            ↑(#({n ∈ range N |
                                    (a₁ ≤ Int.fract (↑b ^ n * X) ∧ Int.fract (↑b ^ n * X) < c₁) ∧
                                      (a₂ ≤ Int.fract (↑b ^ n * X ^ 2) ∧ Int.fract (↑b ^ n * X ^ 2) < c₂) ∧
                                        a₃ ≤ Int.fract (↑b ^ n * X ^ 3) ∧ Int.fract (↑b ^ n * X ^ 3) < c₃})) /
                              ↑N)
                          atTop (𝓝 ((c₁ - a₁) * (c₂ - a₂) * (c₃ - a₃)))
triple_words : ∀ (b : ℕ),
  2 ≤ b →
    ∀ {k l m u v w : ℕ},
      u < b ^ k →
        v < b ^ l →
          w < b ^ m →
            Tendsto
              (fun N =>
                ↑(#({n ∈ range N | wordAt b k X n = u ∧ wordAt b l (X ^ 2) n = v ∧ wordAt b m (X ^ 3) n = w})) / ↑N)
              atTop (𝓝 (1 / ↑b ^ (k + l + m)))
selector_words : ∀ (x : ℝ),
  (x = ∑' (m : ℕ), if m % 2 = 1 ∧ jointLabels m = 0 then 2 / (↑m * 3 ^ m) else 0) →
    ∀ (b : ℕ),
      2 ≤ b →
        ∀ (k l m u v w : ℕ),
          u < b ^ k →
            v < b ^ l →
              w < b ^ m →
                Tendsto
                  (fun N =>
                    ↑(#({n ∈ range N | wordAt b k x n = u ∧ wordAt b l (x ^ 2) n = v ∧ wordAt b m (x ^ 3) n = w})) / ↑N)
                  atTop (𝓝 (1 / ↑b ^ (k + l + m)))
'NormalityChecker.Phase88Joint.words_of_jointUniform' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Joint.pair_normal' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Joint.pair_box' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Joint.pair_words' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Joint.triple_uniform' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Joint.triple_box' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Joint.triple_words' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase88Joint.selector_words' depends on axioms: [propext, Classical.choice, Quot.sound]
replaying NormalityChecker.Phase88Boxes
replaying NormalityChecker.Phase88BoxesWords
replaying NormalityChecker.Phase88JointBin
replaying NormalityChecker.Phase88JointResidual
replaying NormalityChecker.Phase88JointNormal
replaying NormalityChecker.Phase88JointWords
```

The project-wide `lake build`, `Audit.lean`, the unit check and `scripts/verify.sh` were not run here and remain for integration. The module has no registry entry or build-unit assignment yet. It imports `Phase88JointNormal`, so it belongs in the unit chosen for that module.
