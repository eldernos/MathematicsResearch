# One terminating selector for every finite tuple of powers

**Kernel-verified.** Let λ be [`NormalityChecker.Phase89Joint.jointLabels`](../../../NormalityChecker/Phase89JointBin.lean). Define

```math
X=\sum_{m\in S}\frac{2}{m3^m},
\qquad S=\{m\ge1:m\text{ odd},\ \lambda(m)=0\}.
```

For every integer base *b* ≥ 2 and every finite *D*, the vectors of fractional parts of *b*ⁿ times (*X*, *X*², …, *X*ᴰ) visit every half-open box in the unit cube with limiting frequency equal to its volume. **The same λ serves all degrees and bases.** The terminating algorithm takes only the slot index as input.

For each coordinate choose a word of length *k*ᵢ with value *v*ᵢ in base *b*, allowing leading zeros, unequal lengths and empty words. The limiting proportion of common starts is

```math
b^{-\sum_i k_i}.
```

Position *n* means the first digit of the word is digit *n* + 1 after the radix point. Overlaps count. The interval for a word is [*v*/*b*ᵏ, (*v*+1)/*b*ᵏ), choosing terminating expansions at ambiguous endpoints. With maximum length *L*, the first *N* starts require at most *N* + max(*L*−1, 0) digits. To count words entirely inside the first *N* digits, take the first max(0, *N*−max(*L*−1, 0)) starts. This loses at most max(*L*−1, 0) hits. `powers_inside` proves the same limit with denominator *N* for this count, including the empty tuple.

**Polynomial extension, kernel-verified.** For each *b* ≥ 2 and each rational polynomial *P*, the number *P*(*X*) is normal in base *b* exactly when *P* is nonconstant. In particular *X* is transcendental. A finite tuple of rational polynomials has the joint box and word laws at *X* if every nonzero integer combination of the polynomials is nonconstant. This hypothesis is a condition on their coefficients alone. The power tuple needs no such premise in its Lean statement.

## Statements and evidence

All names below are in `NormalityChecker.Phase89Joint`. The [replay and controls](Replay.md) check the exact types, the choice of series and the axiom dependencies.

| Source | Declarations | Content |
| --- | --- | --- |
| [Selector](../../../NormalityChecker/Phase89JointBin.lean) | `jointLabels`, `jointStable`, `jointGrid_total`, `jointSynthesis` | Termination, stable history, embedding a fixed signed row and centered score bounds |
| [Approximation](../../../NormalityChecker/Phase89JointResidual.lean) | `X_series`, `approximate_error`, `poly_error`, `residual_bound` | Exact series, computable truncation, nonlinear and mesh comparison |
| [Modes](../../../NormalityChecker/Phase89JointNormal.lean) | `slope_ne`, `powers_fourier`, `powers_normal` | No derivative premise remains for a nonzero integer row |
| [Boxes and words](../../../NormalityChecker/Phase89JointWords.lean) | `powers_uniform`, `powers_box`, `powers_words`, `powers_inside`, `fourth_uniform`, `fourth_words` | Every finite dimension and an explicit four-coordinate specialization |
| [Polynomials](../../../NormalityChecker/Phase89JointPolynomial.lean) | `polynomial_normal_iff`, `X_transcendental`, `polynomial_uniform`, `polynomial_words` | Rational polynomial images of the same value |

```lean
variable {D : ℕ}

theorem powers_fourier (b : ℕ) (hb : 2 ≤ b) (c : Fin D → ℤ) (hc : c ≠ 0) :
    Tendsto (mean (fun n => phase ((b : ℝ)^n * ∑ i, (c i : ℝ) * X^(i.val+1))))
      atTop (𝓝 0)

theorem powers_uniform (b : ℕ) (hb : 2 ≤ b) (D : ℕ) :
    JointUniform b (fun i : Fin D => X^(i.val+1))

theorem powers_words (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (k v : Fin D → ℕ)
    (hv : ∀ i, v i < b ^ k i) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => ∀ i, wordAt b (k i) (X^(i.val+1)) n = v i)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ i, k i))

theorem fourth_uniform (b : ℕ) (hb : 2 ≤ b) :
    JointUniform b ![X, X^2, X^3, X^4]

theorem polynomial_normal_iff (b : ℕ) (hb : 2 ≤ b) (P : Polynomial ℚ) :
    NormalIn b (Polynomial.aeval X P) ↔ 0 < P.natDegree

theorem polynomial_uniform (b : ℕ) (hb : 2 ≤ b) {d : ℕ} (P : Fin d → Polynomial ℚ)
    (hP : ∀ t : Fin d → ℤ, t ≠ 0 →
      0 < (∑ i, Polynomial.C (t i : ℚ) * P i).natDegree) :
    JointUniform b (fun i => Polynomial.aeval X (P i))
```

## Proof outline

### Selecting one history

In shell *r*, put *A* = 3ʳ, *K* = max(3, ⌊∛*r*⌋), *w* = ⌊*K*/3⌋ and *q* = ⌊*A*/*w*⌋. Split the odd slots in [*A*, 3*A*) into *q* full blocks of *w* consecutive odd slots and a remainder. Each full block assigns labels 0 through *w*−1 by a permutation. The remainder uses the slot offset. At width one use the identity. The state preserves every slot below *A*. The label at positive *m* needs only the state through shell ⌊log₃ *m*⌋. The [inclusive rational partial sum](../../../NormalityChecker/Phase87SquareBin.lean) through *u* has absolute error at most 1/((*u*+1)3ᵘ) by `approximate_error`.

The new menu uses [Phase 86's test set](../../../NormalityChecker/Phase86DetBin.lean). Row entries now multiply successive powers of the **same** partial sum. Include bases 2 through *K*+1, all *w* coefficients from −*K* to *K*, all *K* bins and endpoints *j*(1+⌊*A*/*K*⌋) for 0 ≤ *j* ≤ 6*K*. A fixed row of length *D* and base *b* is covered as soon as *K* ≥ max(20, 3*D*, *b*, maxᵢ |*c*ᵢ|). In `jointGrid_total` the injection of the first *D* entries and zero padding preserve the rational polynomial for every argument. Thus they preserve every bin on every path, before averaging or selection. `K_tendsto` and finiteness give eventual inclusion in every later shell.

Use the exact [clock, cuts and pivot](../../../NormalityChecker/Phase86DetBin.lean). For *s* = ⌊log₃(*b*ⁿ)⌋ and *B* = 2⌊(*s*−*r*)/2⌋ put *L* = *B*−2*K* and *u* = *B*+*K*. Retain starts below the given endpoint with *A* ≤ *s* < 3*A*, *L* ≥ *A* and *u* below the remainder. For path *y* let *U*ᵧ be the partial sum through *u*. For the row polynomial *P*, score the indicator of bin ⌊*K*{*b*ⁿ*P*(*U*ᵧ)}⌋ minus its average over replacements of the pivot permutation alone. This uses exact rationals even for negative turns. Sum these differences over retained starts. The [finite tree](../../../NormalityChecker/Phase86DetTree.lean) minimizes the sum of squared forecasts over all tests at each disclosure, using the first minimizing inverse permutation in lexicographic order. A forecast averages over all remaining completions.

The root forecasts vanish by pivot centering. A disclosure affects at most 8*K* starts by the same incidence bound as for linear tests. Only the cut and pivot matter, since the polynomial reads no later slot. A forecast changes by at most 16*K*. With *T* = *K*²(2*K*+1)ʷ(6*K*+1), the selected score squared is at most *qT*(16*K*)². The [existing budget](../../../NormalityChecker/Phase86DetGrid.lean) gives *T*(16*K*)²*K*⁴ ≤ *A* for *K* ≥ 20. Hence each score is at most *A*/*K*² in modulus. Weighting bins by the phases at their left endpoints bounds the centered sum by *A*/*K*. No estimate uniform in the degree of the nonlinear remainder is needed.

### Comparing with a fixed derivative

For the selected path *x* and every pivot replacement *y*, history stability and the series tail give, for *r* ≥ 12,

```math
b^n|X-U_x|\le 9/3^K,\qquad
|U_y-X|\le 3/3^L,\qquad b^n(U_y-X)^2\le 9/3^K.
```

Freeze *s*₀ = *P*′(*X*) in the proof. The selector never reads this derivative. To bound the tangent remainder of power *j*+1, take *H*₀ = 0 and

```math
H_{j+1}=(3+|X|)H_j+|(j+1)X^j|.
```

Multiplication by *u* changes the old remainder to *u* times that remainder plus (*j*+1)*X*ʲ(*u*−*X*)². Thus on |*u*−*X*| ≤ 3 the new bound is *H*ⱼ₊₁(*u*−*X*)². For *P* set *H* = Σⱼ |*c*ⱼ|*H*ⱼ with indices starting at zero. With *C*(*t*) = 18π|*t*|/3ᴷ, the total error per retained start beyond the pivot mean is at most

```math
\ell_r=C(s_0)+2(C(H)+2\pi/K).
```

The first term compares the true phase with the selected tangent. The second covers both the selected bin approximation and its replacement average. The modulus of the tangent average is bounded by the [real mesh mass](../../../NormalityChecker/Phase87SquareMesh.lean) at the fixed slope via [`tangent_mean`](../../../NormalityChecker/Phase87SquareMean.lean). For |*s*₀| ≥ 1, `real_mesh_small` makes the sum of these masses over the shell *o*(*A*). For any retained prefix endpoint ≤ 6*A*, `all_retained` adds at most (5ℓᵣ + 3/*K*)*A*, including grid rounding. The [discarded starts](../../../NormalityChecker/Phase85Deterministic.lean) contribute *o*(*A*). The [shell summation](../../../NormalityChecker/Phase83ShellAssembly.lean) now handles every cutoff.

### Excluding zero slopes and passing to words

For a small nonzero slope, multiply the row by *b*ᵏ to reach modulus at least one. This is another fixed integer row on the same history. It shifts the original character by *k* starts, changing its mean by at most 2*k*/*N*. Applying the argument to every nonzero integer multiple gives scalar normality when the slope is nonzero.

Induct on row length. The derivative is *c*₀ plus the polynomial with shorter row (2*c*₁, 3*c*₂, …) and zero constant. If this row vanishes, *c*₀ is nonzero. Otherwise the induction hypothesis gives a nonzero slope for the shorter row. Its value at *X* is already normal in base two, so [it cannot be rational](../../../NormalityChecker/Phase76Adversary.lean). In particular it cannot be −*c*₀. This proves `slope_ne` without assuming transcendence.

The [finite-dimensional Weyl criterion](../../../NormalityChecker/Phase88BoxesWords.lean) gives the boxes and [the cylinder conversion](../../../NormalityChecker/Phase88JointWords.lean) gives the words. For rational polynomials, clear the positive common denominator, then use [integer scaling and rational translation](../../../NormalityChecker/FourierTest.lean). A constant polynomial fails by rationality. A polynomial relation would force a nonconstant normal image to be zero, proving transcendence. For tuples apply [the scalar normality criterion](../../../NormalityChecker/JointWeyl.lean) to every integer combination.

## Controls and limits

- The [audit](Replay.md) checks the signed row (1, −2, 0, −1). In base two the simultaneous words 1, empty, 10 and 011 in the first four powers have frequency 1/64. These are consequences of limit theorems.
- The zero row has zero centered score and true mean tending to **one**. The pair (*X*, *X*) has normal marginals but fails the paired word law. The two polynomials in this pair violate the combination hypothesis.
- [Phase 88](../../phase88/Joint/Assembly.md) proves the cubic case for its own fixed menu. The present selector recomputes every score from its own history. No equality with that selector or with a guarded selector is asserted. [Phase 85](../../phase85/Efficient/README.md) has broader image results on paper for a different program. No priority claim is made.
- The limits are for each fixed dimension, base and set of words. No rate, simultaneous mixed-base law, polynomial running time, irrationality exponent or rational-function result is proved. The exhaustive tree can be enormous. No effect on an unchanged classical constant or benchmark follows from this construction. No further Lean predicate is required for the stated powers theorem. Cross-model review is not independent human peer review.
