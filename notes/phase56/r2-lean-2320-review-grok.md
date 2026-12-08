# R2-Lean2320-Grok · Adversarial audit of the 23/20 closure

**Reviewer:** R2-Lean2320-Grok (`grok-4.7 xhigh`). **Author under review:** W2-Lean-2320 (`gpt-6.2-sol xhigh`).
**Reviewed:** [NormalityChecker/Phase56Quadratic2320.lean](C:/Users/chaos/MathematicsResearch/NormalityChecker/Phase56Quadratic2320.lean) and [notes/phase56/w2-lean-2320-closure-sol.md](C:/Users/chaos/MathematicsResearch/notes/phase56/w2-lean-2320-closure-sol.md), against [NormalityChecker/Phase55ClassicalRecurrence.lean](C:/Users/chaos/MathematicsResearch/NormalityChecker/Phase55ClassicalRecurrence.lean) and the `RidoutDyadic` predicate in [NormalityChecker/ClassicalDigitBounds.lean](C:/Users/chaos/MathematicsResearch/NormalityChecker/ClassicalDigitBounds.lean).

**Scope.** Cross-provider AI review of the Lean source. This is not independent human peer review. The only file written for this review is this note.

## Verdict: Accept

No Critical, Major, or Minor findings. One Nit records the scope of a coefficient citation. The nineteen public theorems are the module's full public theorem list. Each has axiom set `[propext, Classical.choice, Quot.sound]`. `sorryAx` does not appear.

| Check | Result |
| --- | --- |
| SHA-256 of `NormalityChecker/Phase56Quadratic2320.lean` | `d30eb628d39b0c167b31728ce33dca26f1ebf4fa6845ee1222dbfd8da55c9f1f` on the Windows workspace and on Hail |
| Hail checkout | `~/phase38-full-gate`, Git `6feb54b15bc84bd15a0b4faca36d0ae255abe6eb`, Lean 4.36.0 |
| `#print axioms` via `lake env lean --stdin` | exit 0; all 19 theorems use only `propext`, `Classical.choice`, `Quot.sound` |
| `lake env leanchecker NormalityChecker.Phase56Quadratic2320` | exit 0, empty checker output; real 141.22 s, user 136.45 s, system 4.77 s |
| Replayed `.olean` | `a9a57847e280c444745dc096779096185eabfd1095f370f3569f6b1509276bb1` |

The source hash, Git revision, Lean version, and `.olean` hash are the ones named in the closure receipt. The `.olean` on disk is newer than that source and is the artifact `leanchecker` replayed.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

The closure note says that \(10/23\) lies below \(435/1000\), \(500000/1118609\), and \(4585/10000\), and points at `finite_additive_two_basis_23_20_coefficient`. That declaration proves only \(10/23 < 435/1000\). The other two comparisons are true by cross-multiplication,

\[
10\cdot 1118609 = 11186090 < 11500000 = 23\cdot 500000,
\]

\[
10\cdot 10000 = 100000 < 105455 = 23\cdot 4585,
\]

and the receipt already records them as a separate session. The unconditional theorem states the coefficient \(10/23\) itself.

## 1. Forbidden tokens

`NormalityChecker/Phase56Quadratic2320.lean` contains no `sorry`, `admit`, `axiom` declaration, `native_decide`, `ofReduceBool`, `implemented_by`, `unsafe`, or `extern`. Finite exhaustion is `decide +kernel`. The same search on the Hail copy of this hash returned no matches.

## 2. The two atomic propositions

`atomicApproxExclusion23_20` is a proof of `AtomicApproxExclusion23_20`, and `atomicMidpointExclusion23_20` is a proof of `AtomicMidpointExclusion23_20`. Those propositions are the Phase 55 definitions: nonnegative weights, locations in \([0,1]\), and the stated domination hypothesis. The approximate hypothesis is the continuous test of height and Lipschitz constant \(10^9\), with integral slack \(10^{-6}\). The midpoint hypothesis is nonnegativity of the test on \([0,2]\), for every grid size \(N\ge 7\), with diagonal error mass. The conclusions are \(23/20 < M\) and \(23/20 < M+4E\).

The public proofs take those hypotheses and nothing further. From a failing mass bound they build `fourierColumn` and select one of the 24 rows. `approximate_column_norm` returns

\[
\lVert Z(F)-I(F)\rVert \le M-1+10^{-6}.
\]

Under \(M\le 23/20\) the right side is at most \(150001/10^6\). `midpoint_column_norm` returns \(M-1+2E\). Under \(M+4E\le 23/20\) and \(E\ge 0\) this is at most \(3/20\), which is strictly below \(150001/10^6\). The analytic dual inequality is applied at that fixed budget. Its secant, boundary, tangent, and signed-projection cases are the private lemmas `projection_arc`, `projection_boundary_nonneg`, `upper_norm_tangent`, and `projection_le`, tied to the stored sectors by `validDualTerm`. The real residual coefficients are the grouped secants, signed projections, and tangent ratios. `row_reserve` bounds their absolute deviation from the stored residual weights by the row's `coefficientError`, and the same coefficients and reserve are used for both references. The summed interval costs sit under the stored integer constant at scale \(32768\).

The resulting row inequality is the hypothesis of `atomic_approx_dominating_23_20_of_reserved_row` and of `atomic_midpoint_dominating_23_20_of_reserved_row`. The approximate theorem calls Phase 55's `atomic_approx_dominating_23_20_of_row`. That Phase 55 theorem takes the domination hypothesis and one Fourier row; the exclusion proposition is the conclusion proved here. The grouping identities `row_difference_group` and `row_residual_group` convert the dual sum into the unrounded carrier at scale \(32768\), with phase \(0\) on every difference wave. The strictness comes from the Phase 55 mesh certificate

\[
(C+D)\cdot 1000000 + \max(0,D+R)\cdot 150001 + 32768 < 0,
\]

which gives negative slack against \(150001/10^6\) in the approximate case and against \(3/20\) in the midpoint case. The factor \(4\) in \(M+4E\) is the sum of the error budget \(B\) and the three further copies proved from the negated residual mesh. The argument is a proof of the stated propositions.

## 3. The finite two-basis theorem

`finite_additive_two_basis_23_20_unconditional` assumes only that every integer \(m\le n\) is a sum of two elements of \(A\). Its conclusion is

\[
n+1 < \frac{10}{23}\bigl(k^2+4k\bigr), \qquad k = |A|.
\]

The proof applies `finite_additive_two_basis_23_20_of_midpoint` to `atomicMidpointExclusion23_20`. In Phase 55 the atomic input is used for grid size \(N\ge 7\). For \(N\le 6\) the same theorem uses the constant midpoint test and the cardinality split. There is no external arithmetic hypothesis.

## 4. The two binary-digit theorems

`sqrt_two_binary_digits_strict_23_20` and `golden_ratio_binary_digits_strict_23_20` each assume only `RidoutDyadic` at \(\sqrt 2\) or at the golden ratio. That is the predicate defined by

\[
\forall q>0,\;\exists M,\;\forall n\ge M,\;\forall p\text{ odd},\quad
1 \le 2^{(q+1)n}\,\bigl|y-p/2^n\bigr|^q
\]

in `ClassicalDigitBounds.RidoutDyadic`. The same definition is the hypothesis of `sqrt_two_binary_digits_strict_of_dyadic` and of `sqrt_two_binary_digits_strict_111_of_dyadic`.

For every symbol \(e<2\), the conclusion is that eventually

\[
\frac{C_e(N)}{\sqrt N} > \sqrt{23/10},
\]

where \(C_e(N)\) is `wordCount 2 1`, the number of greedy base-2 digits equal to \(e\) among the first \(N\) fractional digits. The symbol \(e=1\) is the fractional orbit and \(e=0\) is its complement; both are inside the Phase 55 transfer. Irrationality and the monic quadratic equations are proved in that transfer. `doublingKappa 1 = 2` rewrites \(\sqrt{(23/20)\cdot 2}\) as \(\sqrt{23/10}\).

Phase 55's `sqrt_twenty_three_tenths_gt_decimal` proves \(1516575/10^6 < \sqrt{23/10}\). The square comparison \(1516575^2 = 2299999730625 < 2300000000000 = 23\cdot 10^{11}\) agrees. Thus \(C_e(N)/\sqrt N > \sqrt{23/10} > 1.516575\). The digit theorems remain conditional on `RidoutDyadic`, as the closure note says. The atomic and two-basis theorems have no such hypothesis.

## 5. Midpoint grids at \(N=7,8\) and the sinc bound for \(N\ge 9\)

For \(N\ge 9\), every stored frequency \(F\) satisfies \(0<F\le 272<32N\). At

\[
u = \pi F/(32N),
\]

the interval column is \((\sin u)/u\) times the midpoint column. The radial gap \(d=u/\sin u-1\) obeys

\[
u^2/8 \le d \le (u^2/6)/s(F),
\]

where \(s(F)=(3/5)\min\bigl(1,(288-F)/F\bigr)>0\) is the rational lower factor `sincLower`. Kind 2 turns the lower bound into a gain on a nonnegative cosine. Kind 7 turns the upper bound into a cost on the norm of the gap. Kind 8 is a multiple of 32 strictly below \(32N\), so both the interval column and the midpoint column vanish. After the common factor \((\pi/(32N))^2\), `largeCorrection_check` proves that the rational upper sum is nonpositive on each of the 24 rows.

For \(N=7\) and \(N=8\) the proof sums a cosine enclosure of the midpoint grid at every dual frequency. `smallCorrection_check` proves that this rational upper sum is nonpositive on each row, for both heights. The sum includes row 0 at frequencies 230, 248, 266, and 272, and row 1 at 224, 244, and 256. Frequency 224 equals \(32\cdot 7\), where `midpoint_column_alias` gives real part \(-1\), and frequency 256 equals \(32\cdot 8\). Those alias terms are inside the same checked sum. The enclosure is the degree-30 Taylor polynomial of cosine, with remainder from `Complex.exp_bound'` at order 32, a 20-digit enclosure of \(\pi\), and a final truncation of \(10^{-15}\), collected under tolerance \(10^{-14}\).

The Wave I review left these \(N=7\) and \(N=8\) frequencies inside an unproved row inequality. They are now discharged with the rest of the row.

## 6. The nineteen public theorems

`compact_selector_23_20`, `differenceColumn`, `midpoint_column_alias`, `midpoint_integer_cos_zero`, `midpoint_cosine_reference_compare`, `approximate_column_norm`, `midpoint_column_norm`, `compact_residual_coefficient_error`, `compact_residual_upper_of_reserve`, `signed_interval_residual_carrier`, `signed_midpoint_residual_carrier`, `atomic_approx_dominating_23_20_of_reserved_row`, `compact_midpoint_error_cost_of_reserve`, `atomic_midpoint_dominating_23_20_of_reserved_row`, `atomicApproxExclusion23_20`, `atomicMidpointExclusion23_20`, `finite_additive_two_basis_23_20_unconditional`, `sqrt_two_binary_digits_strict_23_20`, `golden_ratio_binary_digits_strict_23_20`.
