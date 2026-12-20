# Phase 80 · Wave 3 · Selector window

**PASS — proved as written.** The 41 public declarations in
[Phase80SelectorWindow.lean](../../NormalityChecker/Phase80SelectorWindow.lean)
at `34f643674c22a5c03e35c911ef343895714c7046` establish the deterministic
window estimates and the implication from shell-prefix bounds to a vanishing
normalized norm. I compared the types and proofs with the
[selector note](../../notes/phase80/Selector/README.md) and
[earlier paper review](A-review.md). Cross-model review is not independent human peer review.

**Documentation correction for Wave 4.** The module overview says both cuts
lie in [3ʳ, 3ʳ⁺¹). At r = 12, K = 3 and n = N = 3ʳ they are N − 18 and
N − 9. Both are below N. Use “N/2 ≤ lₙ and uₙ < 3N” in the overview
and the comment on `cuts_in_shell`. The Lean type already agrees with A2.

## Type-to-claim checks

1. **Cuts (8, pass).** The integer identity uₙ₋₃ₖ = lₙ uses the same r and
   K throughout a progression. The natural version requires 3K ≤ n before
   subtraction. For N ≤ n < 3N and 4K ≤ r, the growth lemma 3r ≤ N
   supplies this condition and the lower bound above. The example also
   witnesses the hypotheses at the first late shell allowed by 4K ≤ r, K ≥ 3.
2. **Odd indices (13, pass).** For s = n − r the interval is (s − 2K, s].
   The offsets 2i + (s + 1) mod 2, with the remainder taken on s + 1 only,
   have A2's parity s − 1 and range from 0 through at most 2K − 1.
   Membership forces the inverse numerator to be even and nonnegative
   before division and conversion to naturals. Injectivity and coverage
   give a bijection even for negative s, with empty sets at K = 0.
   Conversion of K itself requires nonnegativity. The guard r ≥ 1 protects
   r − 1, and m = N belongs only to the second of the two half-open shells.
3. **Tail (4, pass).** For weights in [0,1], m > u excludes zero and gives
   m ≥ u + 1. The proof establishes summability by domination before
   comparing infinite sums. The geometric mass from u + 1 is 3⁻ᵘ/2,
   cancelling the coefficient 2. Scaling requires u ≤ n. At u = n − r + K,
   K ≤ r ≤ n gives n − u = r − K exactly and 2(u + 1) ≥ N gives
   the bound 2/3ᴷ. All-one weights recover A2.
4. **Bernoulli factors (4, pass).** The phase uses 2π. Substitution of
   z = −2h3^(n−m)/m leaves sin²(πz) unchanged under sign reversal.
   The squared norm is 1 − 4p(1 − p)sin²(πz) for real p,z. For
   0 ≤ p₀ ≤ pₘ ≤ 1/2 the square-root step yields the exponent
   −p₀ times the sum of sine squares over the retained set. The empty
   product gives equality. Taking p₀ = 0 bounds discarded factors by one.
   The schedule and conditional product law remain paper inputs.
5. **Net (2, pass).** The imported `phase_sub_le` cancels the common
   shift U and preserves |h|. With bⁿ ≤ 3^(3N) and distance ≤ 3^(−4N)
   the cost is 2π|h|/3ᴺ per term. Summing at most 2N terms and dividing
   by N gives A4's 4π|h|/3ᴺ. For other bases the paper supplies the scale
   via N ≤ n log₃ b < 3N.
6. **Moving window (7, pass).** For α > 1/2 the floor argument increases
   by 4Kα ≥ 2K, an integer lower bound on its increment. Doubling gives
   at least 4K advance, stronger than the 3K needed for cut nesting.
   Integer floors work across zero. Even B selects offsets 1,3,…,2K − 1
   for K > 0 and none for K = 0. The moving tail and mesh remain on paper.
7. **Prefixes (3, pass).** For a sequence in a seminormed additive
   commutative group, the hypothesis covers every [3ʳ,t) including
   t = 3ʳ and t = 3ʳ⁺¹. With R = floor(log₃ M), completed shells cost
   at most δ3ᴿ/2 and the partial shell at most δ3ᴿ, empty at M = 3ᴿ.
   The initial prefix includes index zero. M ≥ 3^R₀ ensures positivity.
   The threshold may depend on each δ > 0. For target a > 0, δ = a/3
   and slack a/4 give 3a/4 < a. The conclusion is convergence of the
   norm divided by M for one sequence. Uniformity over C and summation
   on rescaled shells require the paper argument.

**Evidence boundary.** Kernel-verified scope ends at these declarations.
The progression-prefix probability union estimate proposed in the note,
Azuma, Borel–Cantelli, A3 cancellation and the common selector conclusion
remain outside this module. No vacuous premise or indexing defect found.

## Hail receipt

I copied the checked-out file by SCP to a private directory on Hail.
Local and remote SHA-256 matched
`d247422ce89081bbb42c0b5b45dd44558cae40d51fb3f6ce0be63f0abdcdda10`.
Using the existing read-only build environment, I ran the following commands.

~~~sh
export PATH="$HOME/.elan/bin:$PATH"
cd ~/phase79-hail
d=/tmp/p80_a_lrev.Y2gLqK
lake env lean -DwarningAsError=true "$d/Phase80SelectorWindow.lean"
lake env lean -DwarningAsError=true "$d/Audit.lean"
~~~

Both exited 0 with zero warnings, errors or `sorry` uses. The second file
was a copy with 41 fully qualified `#print axioms` commands appended,
one per public definition or theorem. The EXIT trap removed both files and
the directory. I confirmed the directory was absent.

| Axioms reported | Count | Declarations |
|---|---:|---|
| None | 3 | `lowerCut`, `upperCut`, `retainedIndex` |
| `propext` | 1 | `upperCut_sub_three_mul` |
| `propext`, `Quot.sound` | 3 | `upperCut_sub_three_mul_nat`, `three_mul_le_pow`, `retainedIndex_injective` |
| `propext`, `Classical.choice`, `Quot.sound` | 34 | All remaining public declarations |

## Wave 4 placement

Recommend **NormalityLogSeries** for the LS selector work, alongside
`Phase76Pool`, which has the same public import. In the
[unit manifest](../../docs/data/lean-units.toml), `Correlations` belongs to
`NormalityCore`. Both `NormalityLogSeries` and `NormalityGeneral` declare
that dependency. The generated `NormalityGeneral.lean` has no direct
`Correlations` import, but the unit can use it through Core. Either placement
is dependency-compatible. Registration and regeneration are intentionally
deferred to the Wave 4 coordinator and do not affect this proof verdict.
