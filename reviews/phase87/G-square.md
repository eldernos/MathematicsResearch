# Phase 87 G3 · SquareBin square normality

**PASS.** At `2b308f095e7949a5dc0570e58d09eab41dcfa628` the six `Phase87Square*` modules prove that the square of the class-zero odd series of one terminating selector is normal in every integer base `b ≥ 2`. The types of `square_normal` and `ternary_square` match [Square.md](../../notes/phase87/Nonlinear/Square.md). There is no extra cancellation, derivative-oracle or linear-normality premise. Cross-model review is not independent human peer review.

Independent Hail replay of the committed blobs, with fatal warnings, a 136-declaration axiom audit and `leanchecker` on each module, exited 0. The only axioms are `propext`, `Classical.choice` and `Quot.sound`.

## Pin and scope

Reviewed tree `55a6fd17d2a2a05bd8a3ce399f6c5c5238b05c62`. The six Lean blobs are identical to the hashes recorded in Square.md:

| Module | Blob |
| --- | --- |
| `Phase87SquareMesh.lean` | `c6b2ac955db0d03bb5c9ef3b482be13a96cc342f` |
| `Phase87SquareBin.lean` | `ebe4f5de3fa9a8ca197b21a3460d0a4c485a23b6` |
| `Phase87SquareMean.lean` | `4a3e6c06fe4f86d0e2db7553091ade1f783c0f5a` |
| `Phase87SquareTail.lean` | `aa1a5897ceca4da364dc8247bc0f2492bbbb25b0` |
| `Phase87SquareResidual.lean` | `9b840a2570c0e3797c4892b0ac97bbe2d2a26b38` |
| `Phase87SquareNormal.lean` | `116678c35af07be0be70c2d67ea2d2c755e85f89` |

Dispatch [G3](../../docs/phase87-dispatch.md) asks for a complete nonlinear theorem: scores covering the square test, inclusion of each fixed test, rational evaluation, centering, restoration of real-frequency conditional means, eventual derivative separation and output normality. The first target is the square of one specified class at base 3, then every base. This review checks those obligations against the Lean types, the imported series and selector definitions, and an isolated kernel replay. It does not register results, change benchmarks or review G4.

## Exact types

```lean
theorem square_normal (b : ℕ) (hb : 2 ≤ b) :
    NormalIn b ((value sqLabels (singleLabel 0)) ^ 2)

theorem ternary_square :
    NormalIn 3 ((value sqLabels (singleLabel 0)) ^ 2)
```

`value label c` is the Phase 85 odd series `∑ oddTerm`, with `oddTerm m = c(λ(m)) · 2/(m 3^m)` for odd `m` and `0` otherwise. Class zero is `singleLabel 0`. `NormalIn` is the overlapping-word predicate of [Basic.lean](../../NormalityChecker/Basic.lean). `square_normal` instantiates `radix b hb`, so `α = log b / log 3` and the same `sqLabels` is used for every base. `ternary_square` is the base-3 specialization. `square_fourier` is the Weyl input: for every mesh with `2 ≤ B.b` and every nonzero integer frequency, the Cesàro means of `phase (h · B.b^n · X^2)` tend to 0.

The printed types match Square.md. The note’s displayed `square_normal` is the same statement with the namespaces abbreviated.

## Hidden assumptions

`square_normal` has only the base and `2 ≤ b`. `square_fourier` adds a mesh, `2 ≤ B.b` and `h ≠ 0`. Frequency zero is correctly excluded: the character is then identically 1.

The comparison slope `D = 2 h X` is a proof parameter. The selector never reads `X` or `D`. No hypothesis that `X` is normal is used. Linear Bin normality is not an input. The infinite occurrence of every label is a paper remark in Square.md and is not required: `λ(1) = 0` and the first term `2/3` already give `X ≥ 2/3`.

Imported estimates that originally required a nonzero integer frequency were recopied for real `D` with the explicit bound `1 ≤ |D|`. The moving-window and denominator lemmas already accepted a real multiplier. The remaining numerical uses of integrality in Phase 83 are `|D| ≥ 1` and `6 ≤ |6D|`, both consequences of that bound.

## Odd series, inclusive cuts and all bases

`partialQ l u` sums the same odd terms through index `u` inclusive, in `ℚ`. `sqActual_eq` identifies its real cast with `through`. Even indices, including `0`, contribute nothing. The observation cut is Bin’s `cut r b n = Bc r (clock b n) + K r`, with `clock b n = Nat.log 3 (b^n)`. Starts are the retained shell indices `n < M` with `N ≤ s < 3N`, `N ≤ L` and `u < E`.

Absolute convergence of `X` is `summable_oddTerm` for the bounded indicator `singleLabel 0`. The Lean theorem is normality of `X^2` in each base `b ≥ 2`. That is the project’s all-base reading of the note’s absolute-normality sentence.

## Derivative lower bound

`first_term` proves that the `m = 1` summand is `2/3`. Every later odd term is nonnegative, so `X_lower` gives `2/3 ≤ X`. For `h ≠ 0` one has `|h| ≥ 1`, hence `separated` proves `1 ≤ |2 h X|`. Square.md records the sharper paper bound `|D| ≥ 4/3`. The mesh argument uses only `1 ≤ |D|`. The same real frequency is used on the selected path and on every pivot resampling.

## Computable selector alignment

SquareBin reuses Bin’s shell parameters, `view`, pivot, tree and lexicographic tie rule, and replaces the test family by signed square scores. `SqTests r` has cardinality `K^2 (2K+1)(6K+1)`. Bases run from 2 through `K+1`, frequencies from `-K` through `K`, grid indices through `6K` and bins through `K-1`. Scores, centering and `descend` are rational. `sqChoose` takes the identity path when `width = 1`. For `K ≥ 20` one has `width ≥ 6`, which is the range used by the energy bound.

`sqState` recomputes the history from the zero state. `sqLabels m = sqState (Nat.log 3 m + 1) m`. `sqStable` proves that later shells do not change an earlier label. `#eval` returns `sqLabels 1 = sqLabels 3 = sqLabels 7 = 0`. There is no claim that these labels equal Bin, LS-44 or EqualRate86.

Each fixed base `b` and nonzero frequency `h` enter the family once `K ≥ max(20, b, |h|)`. Extra tests for base `K+1` only enlarge the energy budget. `sqBudget` compares the square family with Bin’s larger family and reuses `Phase86Det.budget`.

## Histories and endpoints

On a retained start the inclusive cut is strictly less than `3^{r+1}`. `history` therefore identifies the selected path truncation with the final `sqLabels` truncation. A pivot replacement agrees with the selected path, hence with the final stream, through the lower cut `L = B - 2K`. `replaced_tail` compares the replacement through the upper cut with `X` by three tails of size `1/3^L`. `scaled_tail` bounds `b^n |X - U_x|` by `9/3^K`. `scaled_square` bounds `b^n (U_y - X)^2` by `9/3^K` for `r ≥ 12`. Both estimates include the selected path.

The one-slot formula uses `change_block` and uniformity of the image of label 0. The resulting mean is the real-frequency block mean of Mesh, including slot reversal. Unsafe starts are charged 1. `residual_bound` restores the true character from the centered bin reconstruction without dropping the conditional mean.

`every_prefix` covers every endpoint from `start r` through `start (r+1)`, including the empty and complete shell prefixes. Grid rounding costs at most one stride, and `small_stride` gives `stride ≤ 2N/K` for `K ≥ 20`. Unretained starts are discarded by the Phase 85 estimate. The shell-prefix lemma then yields the Cesàro limit, and `normal_of_fourier` gives the digit law.

The finite controls `partialQ sqLabels 1 = 2/3` and `sqTurn 0 3 0 (-1) sqLabels = -3136/6561` match Square.md. They check arithmetic, including a signed turn outside the retained set. They are not a limiting argument.

## Hail replay

The isolated directory was a `git archive` of `2b308f09` with LF line endings. The first Windows archive wrote CRLF and was discarded before compilation. `.lake` was copied from `~/p86-coord-17e08383/final-a415c2057a` by `cp -a --reflink=auto`. After the copy, the donor HEAD remained `a415c2057a6e02647dadd51e2837a850562f4e96`, and the donor `.lake` mtime and inode were unchanged. Relative to that pin, the only `NormalityChecker` changes in `HEAD` are the six new modules, so the copied oleans of the imported Phase 86 environment apply. Lean 4.36.0 was selected by `lean-toolchain`.

```text
lake env lean -j2 -DwarningAsError=true -o ".lake/build/lib/lean/$f.olean" "$f.lean"
```

All six compiler invocations exited 0 with no warnings. The audit counted 30, 58, 6, 17, 15 and 10 declarations. `leanchecker -v` replayed each of the six modules. A source scan found no `sorry`, `admit`, extra `axiom`, `native_decide` or `unsafe`.

## Remaining premises and non-blocking gaps

The kernel theorem has no remaining mathematical premise. The following are outside that theorem and are already marked as such, or are phase-integration work rather than a defect in G3:

- Infinite occurrence of every SquareBin label is a paper deduction in Square.md.
- Computability of a Cauchy name for `X` follows on paper from computable labels and `value_tail`; Lean does not package a `Computable` instance.
- Mixed tests, later singleton classes, original Bin labels, LS-44 labels and unchanged logarithms are excluded in Square.md.
- The six modules are not yet listed in `docs/data/lean-units.toml`. Isolated `lake env lean` compilation does not require that registration.

No correction to the Lean statements or to the Square.md theorem type is required for G3.
