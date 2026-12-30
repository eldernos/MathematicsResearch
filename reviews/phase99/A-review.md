# Phase 99 Wave 2 Track A · Independent formal, translation and Hail Lean audit

**ACCEPT WITH MINOR NOTES · 0 Blocker · 0 Major · 2 Minor**

Reviewed commit `c5d882ec05e380b476acd5d7fee1aef114de1dcf`. This is an informed adversarial review of Track A after reading the intended assertion, the Phase 99 dispatch §A, the Lean module, the owner note, the frozen D0 first pass and the Phase 98 half-threshold paper. Cross-model review is not independent human peer review. Lean kernel checking is not independent human peer review. Finite arithmetic checks cover only the tested inputs.

The unconditional changing-base theorem, the zero-hypothesis specializations for \(\sqrt{2}\) and \(\varphi\), the reusable Laurent interface, and the honestly conditional D2 bridge survive. Two documentation notes remain in the owner README.

| Component | Verdict | Decisive check |
|---|---|---|
| A1-Interface | ACCEPT | Laurent evaluation, symmetry, \(\ell^1\) bound, central extraction, paired traces and error propagation use no discrepancy premise. |
| A2-Unconditional | ACCEPT | `quadratic_irrational_strict_half` needs only \(A\ge 1\), irrationality and the quadratic equation. The D0 margin is \(1/(4N)\). |
| Concrete-Sqrt2-Phi | ACCEPT | Both specializations have the zero-hypothesis signature \(\forall N\ge 3,\exists b\ge 2,\ldots\). |
| D2-Bridge-Controls | ACCEPT | The steering window, sign and \(1/(8N)\) charge match D2. The bridge stays conditional. All five requested controls are present. |
| Docs-Scope | ACCEPT WITH MINOR NOTES | Paper-versus-Lean boundaries are honest. Two README correspondence notes remain. |
| Hail-Replay | ACCEPT | Isolated build, warning-as-error, kernel replay and exhaustive axiom audit passed. Scratch directory removed. |

## Intended assertion

GF-714 asks: for every real quadratic irrational \(x\) and every integer \(N\ge 3\), there exists an integer base \(b\ge 2\) with
\[
\frac12 < D_N^\star(x;b).
\]
The Track A target is the D0 form of that bound,
\[
\frac{\lfloor N/2\rfloor+1}{N}-\frac1{4N} < D_N^\star(x;b),
\]
together with the same strict half-bound for extreme discrepancy, zero-hypothesis specializations at \(\sqrt{2}\) and \(\varphi\), a reusable Laurent/trace interface, and a D2 steering bridge that remains conditional until a Lean Weyl lemma supplies the multiplier.

Observations are the fractional parts of \(b^i x\) at \(0\le i<N\), including time zero. Star discrepancy tests initial half-open intervals. Extreme discrepancy tests all half-open intervals. The sample convention in `Basic.lean` and `Phase93RangeCore.lean` matches that reading.

## A1 · Reusable Laurent / trace interface

`Laurent` is `AddMonoidAlgebra ℤ ℤ` (`Phase99StrictHalf.lean:22`). Evaluation at a nonzero real is a ring homomorphism (`:24–43`). `Symmetric` is coefficient equality under \(j\mapsto -j\) (`:47`). `l1Norm` is the sum of absolute coefficients (`:49`). The convolution estimate `l1Norm_mul_le` holds for signed coefficients (`:61–77`). `paired_expansion` extracts `central p = p.coeff 0` and pairs the remaining frequencies (`:99–127`).

`OddShape` records symmetry, nonnegative coefficients, a positive frequency-\(1\) coefficient, and odd support (`:130–134`). Powers keep those shape facts, including a positive coefficient at frequency \(i\) in the \(i\)-th power (`:136–162`). Odd powers therefore have vanishing central coefficient (`:171–176`). For an odd-shape polynomial the absolute coefficient sum of the \(i\)-th power equals the evaluation at \(1\) (`:164–169`).

The quadratic data enter only after the Laurent layer. `QuadraticUnitData` still asserts integer traces of \(A x u^n\) and contains no orbit or discrepancy field (`Phase98QuadraticTrace.lean:186–196`). `paired_trace`, `trace_expansion`, `tail_bounds` and `observation` propagate the conjugate error with the sign of \(x-\bar x\) (`Phase99StrictHalf.lean:246–330`). The tail of every positive power \(1\le i<N\) is strictly positive and at most \(g H^{N-1}/u^k\).

Non-vacuity checks include `central_zero_control` (`:237–238`), `poly_square` (`:225–235`) and the later generator. An independent expansion of the \(\sqrt{2}\) polynomial with \((a,c,\Delta)=(3,1,8)\) recovered central square coefficient \(34=U_2\). The two-term polynomial with coefficient \(5\) recovered central square coefficient \(50\). Those finite expansions check the printed identity; they do not replace the Lean proof.

No Laurent definition or lemma takes star discrepancy, a steering window, or a unit-existence typeclass as a premise.

## A2 · Unconditional all-quadratic D0 closure

The public theorem is
```
theorem quadratic_irrational_strict_half {A : ℕ} {B C : ℤ} (hA : 1 ≤ A)
    (hx : Irrational x) (h : (A : ℝ) * x ^ 2 + B * x + C = 0) :
    ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ 1 / 2 < starDiscrepancy b x N ∧
      1 / 2 < radixDiscrepancy b x N ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b x N
```
(`Phase99StrictHalf.lean:627–636`). The only mathematical inputs are the leading-coefficient bound, irrationality and the integral quadratic equation. Unit data and Pell witnesses are constructed inside the proof by `exists_pell_data` (`:447–520`), which repeats the Phase 98 Pell argument and retains \(t,v\). There is no steering hypothesis.

`N ≥ 3` is required. `b ≥ 2` is proved by `polyBase_ge` (`:557–561`). Star and extreme conclusions both appear. The charged D0 margin is \(1/(4N)\). `half_lt_margin` proves that this margin already exceeds \(1/2\) (`:425–432`). Independent exact arithmetic for \(3\le N\le 40\) confirmed
\[
\frac{\lfloor N/2\rfloor+1}{N}-\frac1{4N}
=
\begin{cases}
1/2+3/(4N) & N\text{ even},\\
1/2+1/(4N) & N\text{ odd}.
\end{cases}
\]
Time zero is the fractional part of \(x\) and is excluded from `hits` (`:345–347`). The designated set is \(\{2\}\cup\{1,3,\ldots\}\) below \(N\), with cardinality \(\lfloor N/2\rfloor+1\) (`:334–343`). Independent enumeration recovered \(\{1,2\}\) at \(N=3\) and \(\{1,2,3\}\) at \(N=4\).

The sign `side` is \(+1\) when \(\bar x<x\) and \(-1\) otherwise (`:296`). Negative-conjugate samples use the complementary star interval (`:368–375`). Non-monic inputs keep the original multiplier \(A\) (`:673–680`).

The D0 parameters are chosen as follows. `halfScale` produces an even index \(2m\) large enough that the square residual \(A^2 g/u^{2m}\) is below \(1/(8N)\) (`:413–423`, `:582–595`). `pell_power` writes \(u^m=a+c\sqrt{\Delta}\) with \(a,c\ge 1\) (`:522–541`). The polynomial
\[
f(Z)=a(Z+Z^{-1})+c\sum_{h=1}^{\Delta}(Z^{2h+1}+Z^{-(2h+1)})
\]
has odd support, vanishing odd central coefficients, and square central coefficient \(2(a^2+\Delta c^2)=U_{2m}\) (`:189–235`, `:543–551`). A later trace index \(k\) makes every designated tail smaller than \(1/(8N)\). At time two the two same-side errors add to a quantity strictly below \(1/(4N)\) (`:377–396`). `d0_generator` exposes this construction (`:598–624`).

The Lean choice of \(m\) and \(k\) uses the actual gap \(g=|x-\bar x|\) and real ceilings. That is a valid existence proof. It is a different generator from the D0 paper’s discriminant thresholds.

## Zero-hypothesis specializations

```
theorem sqrt_two_strict_half :
    ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ 1 / 2 < starDiscrepancy b (Real.sqrt 2) N ∧
      1 / 2 < radixDiscrepancy b (Real.sqrt 2) N ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b (Real.sqrt 2) N
```
(`:640–645`) applies the general theorem to \(x^2-2=0\).

```
theorem phi_strict_half :
    ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ 1 / 2 < starDiscrepancy b phi N ∧
      1 / 2 < radixDiscrepancy b phi N ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b phi N
```
(`:647–658`) applies it to \(x^2-x-1=0\), after proving irrationality of \(\sqrt{5}\) and hence of \(\varphi=(1+\sqrt{5})/2\). Neither signature carries unit, Pell or steering data.

## D2 · Conditional steering bridge and controls

```
theorem conditional_steering {N q : ℕ} (hN : 3 ≤ N) (hq : 1 ≤ q)
    (h : 0 < Int.fract (2 * side D * (D.A : ℝ) ^ 2 * x * (q : ℝ) ^ 2) ∧
      Int.fract (2 * side D * (D.A : ℝ) ^ 2 * x * (q : ℝ) ^ 2) < 1 / (16 * (N : ℝ))) :
    ∃ k : ℕ, 1 ≤ k ∧ 2 ≤ D.A * q * (traceSeq D.t₁ k).toNat ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (8 * N) <
        starDiscrepancy (D.A * q * (traceSeq D.t₁ k).toNat) x N
```
(`:710–747`). The window is exactly \(0<\{2 s A^2 x q^2\}<1/(16N)\) with \(s=\) `side D`. The two-term polynomial is `poly q 0 0`, whose square has central coefficient \(2q^2\). The signed residual is reconstructed from the floor and the given positive fractional part, so the middle-term error has the same sign as the conjugate tails. Each of the two errors is charged less than \(1/(16N)\), giving the D2 margin \(1/(8N)\). `steering_ne` derives \(\bar x\neq x\) from the open window (`:694–707`).

The owner note labels this declaration a kernel-verified implication conditional on the supplied multiplier, and records that existence of \(q\) remains a separate input (`README.md:160–181`). No Lean Weyl lemma is claimed.

Controls requested by the review brief:

| Control | Locator | Result |
|---|---|---|
| Index \(0\) | `initial_control` `:345–347`; `central_zero_control` `:237–238` | Time zero equals \(\{x\}\), has central coefficient \(1\), and is absent from `hits`. |
| Time \(2\) | `poly_square`, `square_trace`, `middle_residual` `:225–235`, `:543–551`, `:582–595` | The square keeps central coefficient \(U_{2m}\) and a second same-side error. |
| \(-\sqrt{2}\) | `negative_side_control`, `neg_sqrt_two_control` `:660–671` | The sign is \(-1\), and the strict half-bound holds at that root. |
| \(\sqrt{2}/2\) | `nonmonic_control` `:673–680` | The equation \(2x^2-1=0\) is used with multiplier \(2\). |
| \(N=3\) | `short_horizon_control` `:682–690` | Forced times are exactly \(1\) and \(2\), and the \(\sqrt{2}\) star bound exceeds \(7/12\). |

## Documentation, scope and correspondence

The owner note states the D0 margin, the sample convention, and the kernel-verified status of the D0 theorem (`README.md:1–16`). It attributes bit complexity and the GF-697 compiler to paper deductions (`:193–199`). It records that the base varies with \(N\), that there is no \(2^N\) cap, that the margin above \(1/2\) shrinks with \(N\), and that no fixed-base digit claim or benchmark change follows (`:201–204`). D0 is credited with the search-free \(1/(4N)\) charge. D2 is credited with the sharper \(1/(8N)\) charge under a supplied multiplier. Those attributions match the Lean theorems and the Phase 98 papers.

Committed Git blobs of `NormalityChecker/Phase99StrictHalf.lean` and `notes/phase99/StrictHalf/README.md` contain zero CR bytes. The README working copy likewise contains zero CR bytes. Neither file contains a private, host or local path, and neither contains a local-file URI. The source module contains no `sorry`, `admit` or extra axiom.

The README declaration counts match an independent source census and the Hail environment audit: 64 public source declarations, 95 visible names, 71 visible theorems, 178 total constants, and overlapping axiom counts 178 / 150 / 177.

## Independent Hail replay

The reviewed tree was copied to a disposable directory. A private Lake cache was attached. The module name was added only to that scratch `lakefile.toml`. Lean 4.36.0 and Lake 5.0.0 were used. The following commands succeeded:

- `lake build --wfail NormalityChecker.Phase99StrictHalf`
- `lake env lean -DwarningAsError=true NormalityChecker/Phase99StrictHalf.lean`
- `lake env leanchecker -v NormalityChecker.Phase99StrictHalf`

An exhaustive `Lean.collectAxioms` walk over every constant of `NormalityChecker.Phase99StrictHalf` found only `{propext, Classical.choice, Quot.sound}`. The walk reported 178 total constants, 95 visible names, 71 visible theorems, 79 private names and 4 internal names. Every one of the 178 constants depends on `propext`. 150 depend on `Classical.choice`. 177 depend on `Quot.sound`. The `sorryAx` count was 0. The source scan found 64 public declarations: 48 theorems, 13 definitions, 2 structures and 1 abbreviation.

The scratch directory was deleted. A subsequent existence check confirmed that the directory was absent.

## Findings

**m1 · The printed general signature omits the implicit real argument.** `notes/phase99/StrictHalf/README.md:31–42`. The note correctly records the section variable `{x : ℝ}`. The displayed signature of `quadratic_irrational_strict_half` then uses `x` without binding it. In Lean the theorem is quantified over that implicit real. The omission does not change the proved statement.

Resolution test: print `{x : ℝ}` in the displayed signature, or state that every displayed theorem mentioning `x` is universally quantified over that section variable.

Downstream impact: a reader comparing the note with `#check` sees one extra implicit binder. The kernel theorem is unchanged.

**m2 · The Hail receipt names the Wave 0 freeze as its replay base.** `notes/phase99/StrictHalf/README.md:207–209`. The isolated builder replay is recorded at `eb2eff04c5f8a7b7a6ac23d3aed79384bead77bf` with the new module added. The commit under review is `c5d882ec05e380b476acd5d7fee1aef114de1dcf`. The replay instructions themselves remain usable on a disposable copy of the current tree. The named SHA is a historical receipt, and it is not the commit that contains the module.

Resolution test: record the commit that contains `Phase99StrictHalf.lean`, or state that the receipt describes a pre-commit overlay on the Wave 0 freeze.

Downstream impact: an owner reconstructing the builder’s exact checkout from the named SHA still has to add the module by hand. The independent replay at the reviewed commit passed.

## Evidence labels

`quadratic_irrational_strict_half`, `sqrt_two_strict_half`, `phi_strict_half` and the listed controls are kernel-verified Lean theorems. `conditional_steering` is a kernel-verified implication from unit data and a supplied multiplier. Bit complexity, the GF-697 compiler and existence of a D2 multiplier remain paper or open inputs, as the owner note states. Independent arithmetic checks of margins, hit sets and two square constant terms are finite certificates for those inputs only.

Cross-model review is not independent human peer review. Lean kernel checking is not independent human peer review.
