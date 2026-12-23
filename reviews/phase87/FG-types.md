# Phase 87 · G1–2 and F type review

**PASS.** At `0d62e6fb2b7bf6bdf2f5fff4044364d8a59d0a2b` the three `Phase87Nonlinear*` modules prove the G2 remainder, history factorization and vanishing approximation error on the odd logarithm series at Bin cuts. They do not prove normality of a square or of *x*² + *xy* + *z*. `normal_of_frozen` is an implication from uncentered frozen cancellation. The reconstruction module proves Boolean moment recovery, the bound 2^(*d*+1) − 2, and the torsion-free equality classification. Polynomial identities, fixed-total costs and triangular exposure remain paper claims. Cross-model review is not independent human peer review.

Reviewed tree `6d2e30d0d48ef33cfccb88155afb1d17f20228bf`. Dispatch [G1–2 and F](../../docs/phase87-dispatch.md). Kernel replay of these modules was already recorded by the builders; this review checks the actual types, imported cuts and series, the G1 compatibility table, and the F notes. Hail `#check` of the public declarations used Lean 4.36.0 on sources whose LF SHA-256 values match the review base.

| Source | LF SHA-256 |
| --- | --- |
| `Phase87Nonlinear.lean` | `96a78d499f51edaafaef687bfb8fb759c2f48f8eb4b0dc325e0ce541ab17e909` |
| `Phase87NonlinearBlocks.lean` | `461651ecb20b50c966873daf13c08bd28be65477c4d7af27b1cb303e3ea60602` |
| `Phase87NonlinearExamples.lean` | `bcb87c47bbe31b80cc06762dd95f12060880fe2b8a1260df3f5279efa28a4bdb` |
| `Phase87Reconstruction.lean` | `d514173219fc6a321bdc3cef823e57823a0095a976b010a58de4f610b069abe0` |

The reconstruction digest matches [Lean.md](../../notes/phase87/Reconstruction/Lean.md). Finite F controls were replayed separately below.

## Verdict by package

| Item | Verdict | What the types actually give |
| --- | --- | --- |
| G1 compatibility table | Pass, with a documentation suggestion | The four selectors share the cube-root schedule and differ in tests, clocks, grids and conclusions. No stream identity is claimed. |
| G2 nonlinear remainder | Pass as a kernel estimate | Scaled remainder, inclusive cuts, straddlers, known product, every retained shell subset, compact-box derivative bounds. |
| G2 square and mixed controls | Pass as approximation | `square_vanish` and `mixed_vanish` compare the true character with the frozen character. They are not digit laws. |
| G2 transfer to normality | Conditional | `normal_of_frozen` needs *o*(*N*) uncentered frozen sums on every retained shell prefix. |
| F Boolean recovery in Lean | Pass | Moment recovery on proper queries, atom threshold, minimum cost, equality cases, attainment. |
| F polynomial and affine paper | Paper proof, not Lean | Formal criterion, fixed-total cost 2^(*s*+2) − 2, lifting test, triangular costs. Irrationality of ln 2 is an explicit input for the triangular rows. |

## G1 · Frozen objects

[Nonlinear/README.md](../../notes/phase87/Nonlinear/README.md) records the common schedule: *N* = 3^*r*, *K* = max(3, ⌊*r*^{1/3}⌋), *w* = ⌊*K*/3⌋, remainder labels, slot 1 labelled 0, and first occurrence of label *i* ≥ 1 in shell (3(*i*+1))³. Width 1 through *r* < 216 forces every earlier positive odd slot to label 0, so label 1 first appears at 3²¹⁶ or 3²¹⁶+2. Those sentences match [LS-44](../../notes/phase85/Efficient/README.md) and the [mixed interface](../../notes/phase86/Mixed/Interface.md).

The table’s four rows match the cited sources:

- Bin uses linear integer rows of height at most *K*, bases 2 through *K*+1, radix 3, shift *r*, *W* = *K*, raw endpoints *j*(1+⌊*N*/*K*⌋) for 0 ≤ *j* ≤ 6*K*, and kernel-verified absolute normality of every bounded nonconstant integer row. No polynomial cost is claimed.
- LS-44 uses the same cuts, retained ranks ⌊*jA*/(32*r*)⌋, lower conditional means, and a paper proof of absolute normality for nonconstant rational restrictions over ℚ(ln 2).
- EqualRate86 uses the first *r* descriptions, *h* = ⌊log_*q* *N*^σ⌋, *W* = *MK*, ranks ⌊*jA*/*r*⌋, and rational images on the reduced affine space, including the five ordinary endpoint coordinates.
- Harmonic86 keeps that grammar on bit 0. Bit 1 uses radix 2 and shift ⌊log₂(*N*/*H*_*N*^*d*)⌋, including a negative shift, with *W* = *MK*. The Phase 86 seven-coordinate conclusion is on this modified stream.

Permutation orientation is stated correctly: paper lists are labels in slot order; Bin stores the inverse map. Agreement of lists does not identify minimizers of different scores. [Phase86EqualRate](../../NormalityChecker/Phase86EqualRate.lean) proves finite prefactor inequalities and does not verify the EqualRate86 selector. A harmonic estimate on Harmonic86 does not transfer to EqualRate86.

The dispatch asked the table to record score family, permutation orientation, early labels, exposure filtration, shell width, integer clock, prefix grid, analytic estimates and exact conclusion. Clock, grid, estimates and conclusion are columns. Orientation, early labels, width and the lower-history filtration sit in the surrounding prose. That is enough to freeze the objects. A later public table can put those four fields in columns without changing any claim.

G2 estimates use the Bin/LS-44 cuts. They are not estimates on EqualRate or harmonic clocks, and they are not estimates for the packet series 2^(−*m*)*A*_*s*(*m*).

## G2 · Exact Lean scope

Namespace `NormalityChecker.Phase87Nonlinear`. The series is the Phase 85 odd sum: `oddTerm` is *c*(λ(*m*)) · 2/(*m* 3^*m*) on odd *m* and 0 otherwise. `through` sums `range (u+1)`, so the cut *u* is inclusive. `lower B r n = Bc r (B.tick n) − 2 K r` and `upper B r n = Bc r (B.tick n) + K r`. `retained` is the Phase 85 predicate *N*+2*K* ≤ *B* and *u* < remainder start. `Mesh.tick` is ⌊α *n*⌋, and `clock_eq` identifies it with ⌊log₃(*b*^*n*)⌋ when 2 ≤ *b*.

```lean
theorem scaled_remainder ... (hn : retained B r n) :
    |(h : ℝ) * (B.b : ℝ)^n *
        (f (partialVec l c (upper B r n)) - frozen l B c f g r n)| ≤
      |(h : ℝ)| * 36 * T * H ^ 2 * 3 ^ (2 * K r) / 3 ^ (3^r - 1)

theorem phase_error ... (hr : 12 ≤ r) (hn : retained B r n)
    (hx : x = fullVec l c ∨ x = partialVec l c (upper B r n)) :
    ‖phase ((h : ℝ) * (B.b : ℝ)^n * f x) -
      phase ((h : ℝ) * (B.b : ℝ)^n * frozen l B c f g r n)‖ ≤ cost H G T h r

theorem prefix_vanish ... :
    ∀ᶠ r in atTop, ∀ S ⊆ B.starts r, ∀ p x, ... →
      (∑ n ∈ S with retained B r n, ‖phase (... f (x n)) - phase (... frozen (p n) ...)‖)
        ≤ ε * 3 ^ r

theorem normal_of_frozen (hb : 2 ≤ B.b) ...
    (hp : ∀ h, h ≠ 0 → ∀ ε > 0, ∀ᶠ r, ∀ M ∈ Icc (start r) (start (r+1)),
      ‖∑ n ∈ Ico (start r) M with retained B r n,
          phase ((h : ℝ) * (B.b : ℝ)^n * frozen l B c f g r n)‖ ≤ ε * 3 ^ r) :
    NormalIn B.b (f (fullVec l c))
```

`frozen` is *f*(*L*) + *g*(*R*)(*U*−*L*), with *R* the inclusive truncation through 3^*r*−1 and *L*, *U* the lower and upper cuts. The intercept uses the whole lower history. `intercept_control` records that replacing *f*(*L*) by *f*(*R*) already fails for a square when *R*² ≠ *L*² and the increment vanishes.

`Bounds` asks for a derivative on the closed sup-norm box of radius *H*, an operator-norm bound *G*, and a Lipschitz gradient with constant *T*. No lower bound on the derivative is required. `of_second_derivative` supplies the Lipschitz field from a second-derivative bound. `cost` is 2π |*h*| (9*GH* + 36*TH*²) / 3^*K*. `phase_error` needs *r* ≥ 12 so that 4*K* ≤ *r* absorbs 3^{2*K*} into 3^{−*K*}. The turn bound `scaled_remainder` does not need that onset.

`prefix_bound` sums absolute errors over retained starts in an arbitrary subset of the shell, allowing the label function and the observation to vary with the start. The constant 5 comes from at most 4*N*+1 shell starts. `prefix_vanish` is the corresponding vanishing statement. Labels may be noncomputable. Frequency *h* may be zero or negative; the estimate still holds.

History lemmas use Bin’s `view`, which reads a stored permutation by its inverse. `agrees u` requires every block whose first slot is at most *u*, including equality. `factor_frozen` writes the frozen character as a known factor of modulus one, fixed by the lower history, times the fresh blocks with *l* < first *j* ≤ *u*. A lower straddler stays in the known factor. An upper straddler contributes only visible slots. `fresh_pivot` places Bin’s pivot strictly after the lower cut and completely before the upper cut. `slice_full` identifies a fully visible block with `blockValue`. `resample` equates the frozen average over one fresh permutation with that block factor. `resample_error` transfers the same comparison to the true truncated nonlinear observation, plus one copy of `cost`. It does not estimate the real-frequency block average.

`straddler_control` is a finite retained ternary start at *r* = 729, *n* = 3⁷²⁹+750, with both straddlers. Direct arithmetic gives *K* = 9, *w* = 3, *l* = *N*+3, *u* = *N*+30, block 0 ending at *N*+4, and block 5 beginning at the upper cut. It is a control, not a limiting argument.

```lean
theorem square_vanish (l : ℕ → ℕ) (B : Mesh) (i : ℕ) (h : ℤ) ...
  -- compares (value l (singleLabel i))^2 with
  -- L^2 + 2 R (U - L) at the actual cuts

theorem mixed_vanish ... mixed (fullVec l c) ... frozen ... mixed mixedD
```

`square_bounds` gives *G* = 2*H*, *T* = 2. `mixed_bounds` gives *G* = 4*H*+1, *T* = 4. The expansions match the displayed remainders in [Arithmetic.md](../../notes/phase87/Nonlinear/Arithmetic.md). `first_term` proves that λ(1) = *i* contributes 2/3 to every truncation through at least 1. The note’s slope bound 4/3 is a paper remark from that estimate; G2 does not need it. `square_vanish` does not assume that class *i* occurs.

### Hidden assumptions and non-claims

The remainder theorems need bounded integer columns and `Bounds`. They need no probability law, no selector, and no normality of the linear sums. `normal_of_frozen` adds 2 ≤ *B*.b and cancellation of the uncentered frozen characters. Linear Bin normality is not an input, and an estimate on another history is not an input.

Nothing in these modules identifies Bin, LS-44, EqualRate86, Harmonic86 or SquareBin. Nothing scores a nonlinear test. Nothing restores a centered selector mean. G3 remains a separate theorem about SquareBin.

## F · Boolean recovery and paper reconstruction

Namespace `NormalityChecker.Phase87Reconstruction`. Weights lie in an additive commutative group. `moment s w r` sums weights of vertices containing *r*. `ProperQueries` requires nonempty proper subsets of a nonempty finite atom set *t*. `Recovers` requires every nonempty *r* ⊆ *t* of size at most *d* to have moment *c*.

```lean
theorem recovery_bound (ht : t.Nonempty) (hp : ProperQueries t s)
    (hc : c ≠ 0) (hr : Recovers t s w c d) :
    2 ^ (d + 1) ≤ s.card + 2

theorem recovery_degree_lt ... : d < t.card

theorem recovery_equality [IsAddTorsionFree A] ...
    (he : s.card + 2 = 2 ^ (d + 1)) :
    ∃ u ⊆ t, u.card = d + 1 ∧ ... grouped cube ... ∧
      ∀ x ∈ s, w x = alternate ((u \ x).card + 1) c

theorem recovery_exists (c : A) (hd : d < t.card) :
    ∃ s w, ProperQueries t s ∧ Recovers t s w c d ∧ s.card + 2 = 2 ^ (d + 1)
```

The printed types in Lean.md match these declarations. `support_bound` is the Phase 86 support lemma in any abelian group, including the empty moment. Balancing inserts the empty vertex with weight *c* − ∑*w* and the full vertex with weight −*c*. Degree 0 has no nonempty tests and costs 0. A zero target is excluded from the lower bound and from equality, and `recovery_exists` still produces a family of size 2^(*d*+1)−2 even then; that family is minimum only for *c* ≠ 0. The docstring of `recovery_exists` says “minimum recovery” without that proviso. The theorem type itself does not.

Equality needs a torsion-free group so that a nonzero weight cannot equal its negative. Complements survive in `support_equality` and are excluded once both endpoints are present. `inclusion_exclusion` attains the bound in any abelian group. The ambient atom type may be infinite.

The module never mentions polynomials, formal vectors, characteristic, affine constraints or numerical values. Lean.md states that deriving `Recovers` from a polynomial identity is the first step outside the module. That separation matches dispatch F1.

[Reconstruction/README.md](../../notes/phase87/Reconstruction/README.md) is a paper proof of the stronger model: exact degree *d* vanishing at zero, the moment criterion, formula (1) for mixed menus, the fixed-total parameter *s*, the lifting test (5), and triangular costs 2, 6, 14, 30, 62 when each leading form is a nonzero pure power of the logarithm coordinate. Other triangular tails can cost 6 at degree 4 and 2 at degree 5. Complementary-pair additivity is a change of menu. Restricted sizes and the integer lattice example are treated separately. No digit law is claimed.

The triangular costs use irrationality of ln 2, as the note says. Public statements of those costs should keep that input visible. The support bound and alternating upper bound remain Phase 86 results; the new Lean content is the recovery interface and the equality classification.

`checker.py` under `python3 -I -B` and `python3 -I -B -O` reproduced [expected.txt](../../notes/phase87/Reconstruction/expected.txt) byte for byte, 924 bytes. Those runs check finite ranks, small extremizers, three size caps, a √2 triangular control, two centered minima and one lattice obstruction. They are finite certificates only.

## Public claim suggestions

Use these formulations, or equivalent ones with the same hypotheses.

- G1. Bin, LS-44, EqualRate86 and Harmonic86 share the cube-root slot schedule and keep distinct tests, clocks, grids and label streams.
- G2. For every history of the odd logarithm series, every bounded integer column family, and every compact-box *C*^{1,1} test, the retained Bin-cut character differs from the frozen character by a quantity whose normalized absolute sum vanishes. The square of one class sum and *x*²+*xy*+*z* are included as controls.
- G2 transfer. Normality of *f*(*X*) in base *b* follows if the uncentered frozen characters cancel on every retained shell prefix. That cancellation is not proved here for a nonlinear test.
- F Lean. For a nonzero target in an additive commutative group, Boolean recovery of all nonempty moments through degree *d* needs at least 2^(*d*+1)−2 proper queries and at least *d*+1 atoms. In a torsion-free group every minimum family is a grouped inclusion–exclusion cube.
- F paper. Keep the paper-proof label for polynomial reconstruction, fixed-total costs and triangular exposure. Do not cite `Phase87Reconstruction` as a kernel proof of those statements.

Do not write that Phase 87 Lean already proves nonlinear normality, square normality on Bin or LS-44, mixed normality, harmonic cancellation on EqualRate86, or a digit law from formal reconstructibility.

## Non-blocking repairs

1. In `recovery_exists`, replace “minimum recovery” by “recovery of size 2^(*d*+1)−2”, or add `c ≠ 0`.
2. Optional G1 table columns for orientation, early labels, width and filtration.
3. When registering F, keep the polynomial and affine statements as paper proofs, with irrationality of ln 2 named, and register the Lean module as Boolean recovery.

No change to the Lean statements is required for G2 or for the Boolean F core.
