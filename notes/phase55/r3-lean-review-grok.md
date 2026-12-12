# R3-Lean-Grok · Adversarial review of W3-Lean-Sol

**Verdict: Accept.**

Reviewed [NormalityChecker/Phase55ClassicalRecurrence.lean](C:/Users/chaos/MathematicsResearch/NormalityChecker/Phase55ClassicalRecurrence.lean) and [notes/phase55/w3-lean-formalization-sol.md](C:/Users/chaos/MathematicsResearch/notes/phase55/w3-lean-formalization-sol.md) on `research/phase-55-classical-recurrence-and-discrepancy`. No Critical, Major, Minor, or Nit findings. This cross-provider AI review is not independent human peer review.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

None.

## 1. Forbidden tokens, hash, and Hail replay

The Lean module contains no `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, or `extern`. The mesh bounds are kernel `decide +kernel` checks on `Bool` grids, not compiler-trusted reduction. `import all` is used only to call the existing private word lemmas `word_append` and `constant_ternary_word`.

SHA-256 of `NormalityChecker/Phase55ClassicalRecurrence.lean` is `c00b12cccb4699d5e794bd2ca383acc86d367eb7d0a69201c6fa5900c3dc4259` on Windows and on Hail. That is the hash recorded in the formalization note.

Hail `~/phase38-full-gate` is at `963f0f3592bd89d76ec3077549c71da071d96572`, as the note says. The only untracked path before and after the replay was the module under test. `lake env leanchecker NormalityChecker.Phase55ClassicalRecurrence` exited 0 with empty checker output. `/usr/bin/time -p` reported real 151.35, user 146.43, sys 4.90. A fresh `#print axioms` of the twenty-two public theorems and definitions listed below depends only on `propext`, `Classical.choice`, and `Quot.sound`. `sorryAx` does not appear. The temporary axiom file was removed. The checkout was left as it was found.

## 2. Displacement and the integer-multiplier transfer

`sampleDisc` and `radixDiscrepancy` are the repository definitions. `radixDiscrepancy_eq_sampleDisc` is definitional. For a sample in `[0,1)`, lag `1 ≤ h < N`, and circular distance `distInt`,

\[
A_{N,h}=\frac1N\sum_{j<N-h}\lVert u_{j+h}-u_j\rVert,
\]

the proved inequality is \(D_N+A_{N,h}\le 1\). Both missed-arc indicator sums are bounded by the same count on `range N`, including when \(2h>N\). There is no endpoint correction. The arc form of an interval excess is `interval_eq_arc_excess`, so the bound is exactly \(A_{N,h}\le 1-D_N\) for the repository discrepancy.

`discDist_natMul_le` is the Lipschitz bound \(1-D_N(cx)\le c\,(1-D_N(x))\) from [DiscrepancyGeometry.lean](C:/Users/chaos/MathematicsResearch/NormalityChecker/DiscrepancyGeometry.lean). Combined with \(A_{N,h}(cx)\ge\delta\), it is \(D_N(x;b)\le 1-\delta/c\). The hypotheses are the positive integer \(c\), the lag range, and the displacement lower bound. The ternary orbit of \(1/4\) at \(N=3\), \(h=1\) is proved to attain \(D_3+A_{3,1}=1\), with the two points \(1/4\) and one point \(3/4\). The inequality is not vacuous.

## 3. Farey word recurrence in every base

`exists_mul_word_recurrent_farey` quantifies in the required order. For every base \(b\ge 2\), every length \(L\ge 1\), every code \(w<b^L\), and every irrational \(x\), some positive integer \(m\) satisfies

\[
m\le
\begin{cases}
\lceil 16Q/7\rceil-1 & (b=2),\\
bQ-1 & (b\ge 3),
\end{cases}
\qquad Q=b^L,
\]

and the canonical word `wordAt b L (m*x)` equals \(w\) for infinitely many starts. There is no external arithmetic hypothesis. The constant \(16/7\) is the base-two value that makes the two-denominator test strict; the cross term is a square \((7v-6)^2\) and is zero at \(v=6/7\). An infinite run of missed cylinders would multiply a nonzero rational error by \(b\) while keeping it bounded, contradicting irrationality. The argument allows the codes \(0\) and \(Q-1\).

`exists_mul_all_digits_recurrent` packages the word \(012\cdots(b-1)\) of length \(b\). One positive multiple at most \(9\) in base two, and at most \(b\cdot b^b-1\) otherwise, has every digit \(d<b\) recurrent. For base two the length-two cylinder has \(Q=4\), and \(\lceil 64/7\rceil-1=9\).

## 4. Ternary \(2/9\) deviation and the Euler successor

For every real prefix frequency \(p\) and every real ratio \(r\ge 0\),

\[
\frac{2r}{3(2+r)}\le\max\bigl(\lvert p-1/3\rvert,\ \lvert (p+r)/(1+r)-1/3\rvert\bigr).
\]

Equality at \(r=1\) is attained at \(p=1/9\), with value \(2/9\). If a fixed ternary digit has runs whose length over the start tends to \(1\) along starts tending to infinity, the limsup frequency deviation is at least \(2/9\), and the orbit is not simply normal in base \(3\). The digit is required to lie in \(\{0,1,2\}\). The run hypotheses are satisfiable: the zero orbit has every digit equal to \(0\).

The Euler theorem is separate and is not an unconditional non-normality statement for \(e\). Eventually in \(n\), a run of the canonical ternary digit \(2\) of length \(n-2\) in `Real.exp 1`, read by `wordAt`, forces the next three-digit code to be at most \(16\). The proof uses the Phase 54 upper floor at distance \(7/2-1/12\). With \(B=3^{n-2}\) and shift \(t\) at the start of the run, the successor shift is \(1-B(1-t)\) and the floor bound gives \(27\) times that shift strictly below \(17\), hence a code at most \(16\). The statement is bound to `Real.exp 1`. It does not assert that such a boundary run occurs. The note leaves that existence open, and it leaves the depth-nine third-digit theorem for arbitrary distinct boundary symbols as **Open formalization**. A code bound of \(16\) does not by itself force a third alphabet symbol.

## 5. The twenty-four real rows and the conditional \(23/20\) transfers

`compact_mesh_certificate_23_20` and `compact_real_mesh_bounds_23_20` are unconditional. They cover all twenty-four rows, with meshes \(32,64,128,256,512\). The integer certificate includes the negative signed slack. The real bounds run over the closed intervals \([0,1]\) and \([0,2]\), include interpolation, and subtract the coefficient reserve from the residual upper bound. The packed cosine table is proved against `Real.cos` on the first quadrant, including both endpoints \(0\) and \(4096\), and then by reflection and period. The note’s **Kernel-verified** label for these wave bounds matches the theorems.

`atomic_approx_dominating_23_20_of_row` assumes an admissible real Fourier row. `finite_additive_two_basis_23_20_of_midpoint` assumes `AtomicMidpointExclusion23_20`. `binaryOnes_eventually_strict_23_20_of_interval_of_atomic` assumes `AtomicApproxExclusion23_20`. The binary-digit theorems for \(\sqrt 2\) and the golden ratio assume that approximate exclusion and `RidoutDyadic`. None of these is stated as an unconditional kernel theorem. The comparisons \(10/23<435/1000\) and \(1516575/1000000<\sqrt{23/10}\) are unconditional arithmetic theorems. The note marks the missing row selection, the Fourier carrier and its coefficient reserve for the actual atomic measure, and the midpoint exclusion as **Open formalization**, and it marks `RidoutDyadic` as external input. Those labels are accurate.

The formalization note already says that its own audit is an implementation self-review and that cross-model review is not independent human peer review. This review is the same kind of evidence: a cross-provider read of the source and a replay of the Hail checker, not independent human peer review.
