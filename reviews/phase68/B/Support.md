# B · S2 support lower bounds (Brief §5 S2)

> The coordinator replayed this source and the aggregate declaration audit on Hail. The [final log](../Verification/lean-final.log) supersedes worker status text. See [the decision ledger](../Claims.md).

> Final status: compiled and independently replayed by leanchecker on Hail. The [final log](../Verification/lean-final.log) controls over all earlier checkpoint wording. See [the decision ledger](../Claims.md).

**Evidence label: Kernel-verified.** Standalone file `Support.lean`, imports Mathlib only. It compiled on Hail with `cd the worker scratch directory && lake env lean the worker scratch directory`: exit 0, no errors, one deprecation warning (`if_pos`), and no `sorry`. All 17 `#print axioms` lines report `[propext, Classical.choice, Quot.sound]`. SHA-256 `14a31acf69f9545e2ecc7f98a7c924fd7cdfcf9c9147b5254996fb8e8522d1c9`. This was checked by a model, not by an independent human reviewer.

## Statement

For real *y*, set *u*<sub>*j*</sub> = sin(π 3<sup>*j*</sup> *y*), *R*<sub>*j*</sub> = ⌊3<sup>*j*</sup>*y* + 1/2⌋, *r*<sub>*j*</sub> = ‖3<sup>*j*</sup>*y*‖ and *w*<sub>*j*+1</sub> = *R*<sub>*j*+1</sub> − 3*R*<sub>*j*</sub>. Then *W*(*N*) = Σ<sub>*j*<*N*</sub> |*w*<sub>*j*+1</sub>|. Note that *W* excludes the index-zero term |*R*<sub>0</sub>|. For every *N*:

```math
V_{0,N}=\sum_{j<N}|u_j| \ \ge\ \frac{W(N)}{\sqrt2}-\Big(\frac1{\sqrt2}-\frac12\Big),\qquad
B_{0,N}=\sum_{j<N}u_j^2 \ \ge\ \frac{W(N)}{2}-\frac14 .
```

The same bounds hold on every band [*a*, *m*) with *W*<sub>*a*,*m*</sub> = Σ<sub>*a*≤*j*<*m*</sub>|*w*<sub>*j*+1</sub>|. Irrationality is **not** needed. The brief's irrational form is `s2_support_bounds`.

| Lean declaration | Content |
|---|---|
| `band_bounds` | both bounds on `[a, a+n)`, all real `y` |
| `VBand_ge_support`, `BBand_ge_support` | band forms for arbitrary `a, m` (empty band included) |
| `V0_ge_support`, `B0_ge_support`, `s2_support_bounds` | prefix forms (Brief §5 S2) |
| `exists_trit_one_of_band_support_excess` | irrational `y`: if `W_{a,m}/√2 − \|S_{a,m}\| > 1/√2 − 1/2`, then ternary digit 1 occurs at some index `j ∈ [a, m−1)` (one-based place `j+1`) |
| `support_excess_bounded_of_no_trit_one_after` | no digit 1 from index `A` on ⇒ `W(N)/√2 − \|S_{0,N}\| ≤ 2V_{0,A} + (1/√2 − 1/2)` for all `N` |
| `recurrence_of_unbounded_support_excess` | unbounded `W(N)/√2 − \|S_{0,N}\|` ⇒ digit 1 recurs |

Supporting facts that are also verified: *w*<sub>*j*+1</sub> ∈ {−1, 0, 1}. For irrational *y*, *w*<sub>*j*+1</sub> ≠ 0 exactly when *r*<sub>*j*</sub> > 1/6. Low pairs (*w* ≠ 0, *r*<sub>*j*</sub> < 1/4) satisfy *r*<sub>*j*+1</sub> = 1 − 3*r*<sub>*j*</sub> > 1/4 and never occur at consecutive indices. Further facts: sin(π*t*) + sin(π(1−3*t*)) ≥ √2 and sin²(π*t*) + sin²(π(1−3*t*)) ≥ 1 on [1/6, 1/4]. The cosine form of *B* is also verified, along with *W* = *W*<sub>\*</sub>, *W*<sub>init</sub> = |*R*<sub>0</sub>| + *W*, and *W* = the size of the support.

## Proof route (differs from the draft)

Strong induction on band length, peeling indices from the left:

- An index with *w*<sub>*a*+1</sub> = 0, or with *r*<sub>*a*</sub> ≥ 1/4, pays for itself: |*u*<sub>*a*</sub>| ≥ 1/√2 and *u*<sub>*a*</sub><sup>2</sup> ≥ 1/2.
- A low index *a* with *a*+1 inside the band is paired with *a*+1. The pair contributes at least √2 = 2/√2 (resp. 1 = 2/2), and the proof recurses on *a*+2.
- A low index that is the last index of the band has |*u*<sub>*a*</sub>| ≥ 1/2 (resp. *u*<sub>*a*</sub><sup>2</sup> ≥ 1/4). This is the only place where the additive constant is spent. It can happen at most once, at the right end.

The Gemini draft instead proved a "zero-loss unless the last index is an unpaired low index" lemma and then patched the end. That lemma failed in several places on `Nat` index normalisation. The left-peeling induction makes the lemma unnecessary.

## Removed from the draft (not verified here)

Following the instructions, I deleted these nonessential sections that did not compile:

- the telescoping identity `R_band_telescope`
- the √2 and φ counterexamples showing that using *W*<sub>init</sub> without subtracting |*R*<sub>0</sub>| breaks the inequality
- the rounding-carry and 0/2-switch identity (`WBand_eq_switches_of_no_trit_one`)
- the sharpness witnesses: the alternating orbit *y* = 1/4 (where *V* = *W*/√2 and *B* = *W*/2 hold exactly), exact equality at *y* = 1/6 with *N* = 1, and the irrational limit *y* → 1/6<sup>+</sup>
- the natural-number cast `WNat`

None of these is needed for S2 or for the recurrence corollary. The sharpness claims are unverified by this file and should be treated as **Paper proof / Open for Lean**. The unchanged Gemini draft is kept outside the package at `the worker scratch directory`.

## Scope remarks

- The two additive constants are attained in the limit. Take *N* = 1 and let *y* tend to 1/6 from above, so *W* = 1 and *u*<sub>0</sub> → 1/2. Both constants are therefore optimal for single-band statements. This is a paper argument and is no longer in Lean.
- The bridge uses the sign coding: with no digit 1 at places *a*+1, …, *m*−1, all *u*<sub>*j*</sub> for *a* ≤ *j* < *m* share one sign, so |*S*| = *V*. It says nothing about whether the excess *W*/√2 − |*S*| is actually unbounded for any specified constant. That remains the open arithmetic input (Brief §5).
- Literature check for prior occurrences of this estimate: not done in this pass.
