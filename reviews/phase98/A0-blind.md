# A0 · Discharging the Phase 95 upper test (blind proof plan)

**2026-12-29 · Independent first pass, before comparison with any builder's work.** This is a Lean proof plan with paper arguments. Nothing here is a repository theorem. It changes no registry entry, evidence label or benchmark status. Cross-model review is not independent human peer review.

- **Base verified before writing:** `git rev-parse HEAD` returned `35f0a26e83e52f8ecee339281fd2070e106a7316`, with a clean tree.
- **Read:** [Phase95OrderIndex.lean](../../NormalityChecker/Phase95OrderIndex.lean), [Phase94FourierLower.lean](../../NormalityChecker/Phase94FourierLower.lean), [Phase94FourierRange.lean](../../NormalityChecker/Phase94FourierRange.lean), [Phase96DescriptionCost.lean](../../NormalityChecker/Phase96DescriptionCost.lean), [Weyl.lean](../../NormalityChecker/Analysis/Weyl.lean), the [Phase 94 upper proof](../../notes/phase94/Fourier/Upper/README.md), the [Phase 95 index proof](../../notes/phase95/Index/README.md), the [Phase 95 formal inventory](../../notes/phase95/Formal/README.md), and the registry entries GF-674, GF-684 and GF-696. The opening of the Phase 97 A0 report was seen for its format.
- **Not read:** any Phase 98 dispatch, working note, proposed proof or other review. No outside literature was needed.

## 1. Verdict

**The hypothesis is provable, with its exact present wording, for all real parameters satisfying**

~~~math
0<\epsilon<1,\qquad I(\epsilon)<\lambda'<\lambda.
~~~

The target theorem is

~~~lean
theorem upperTaperTestHypothesis_holds {ε lam lam' : ℝ}
    (hε0 : 0 < ε) (hε1 : ε < 1)
    (hI : bernoulliRateI ε < lam') (hll : lam' < lam) :
    UpperTaperTestHypothesis ε lam lam'
~~~

It supplies the `htaper` argument of both conditional laws, in Phase 95 and Phase 96, without changing either statement.

**Feasibility check.** To test the plan I wrote the whole proof in a private scratch directory, outside the repository, and compiled it against the 19 modules on which `Phase95OrderIndex` depends, rebuilt from the base revision with Lean 4.36.0 and the pinned Mathlib. The target compiled, contains no `sorry`, and uses only `propext`, `Classical.choice` and `Quot.sound`. So did the instantiated two-sided law and the negative control of §6. That run was not a `lake build`, a repository audit or a `leanchecker` run, and the scratch source is not part of this commit. Treat it as evidence that the plan works, not as a `Kernel-verified` label.

**Three simplifications over the paper proofs.** None weakens the target.

1. No Fejér kernel, inner margin or explicit degree is needed. The public trapezoid `Weyl.trapLo` and density of trigonometric polynomials suffice.
2. No auxiliary random variables are needed. Leakage is a finite weighted sum over subsets.
3. No bound on individual Fourier coefficients is needed. Raising the degree absorbs any constant coefficient norm into the factor 6*K*.

## 2. Hypotheses against intended conclusions

| # | Point | Consequence |
|---|---|---|
| M1 | `UpperTaperTestHypothesis ε lam lam'` carries **no** relation among its three parameters. | It is not a theorem for arbitrary parameters. The four inequalities above must be hypotheses of the discharge. |
| M2 | `bernoulliRateI` is a real `sInf`, so it equals 0 when ε ≥ 1 because the index set is empty. | "I(ε) < λ′ < λ" alone is **not** enough. The hypothesis is false at every ε ≥ 1 with λ′ < 2λ (§6, C1). The bound ε < 1 must be explicit. |
| M3 | The callers quantify over rational triples and already include 0 < r < 1. | They are correctly stated. A theorem for real parameters specializes by casts. |
| M4 | The structure asks for reality and range only when *b* > *K*. | The construction gives them for every natural *b*. The restriction *b* > *K* matters only later, when the row coefficient α(0) is identified with a mean. |
| M5 | α(0) is a **row** coefficient, not a grouped Fourier coefficient. | (H-U3) is a finite identity and a binomial estimate. It should not be proved by integrating. At *b* ≤ *K* other rows can also have frequency zero. |
| M6 | The names and docstrings mention a tapered Fejér test, mean *p* − 3*w* and a degree given by a formula. | The fields require none of these. A density proof discharges the field but does **not** formalize those explicit constants. |
| M7 | *K* and δ are chosen before *N*. The coefficients α may depend on *N*. | The one-coordinate polynomial must be fixed first. Only the threshold *k* and the product length vary with *N*. |
| M8 | The Lean law concerns the first ⌈exp(λ*N*)⌉ entries of one fixed injective list. The Phase 94 note finds a failing base in **every late shell** [*H*, 2*H*). | Discharging the hypothesis does not formalize the shell statement, menus varying with *N*, repeated lists, or the almost-sure count *ma*/3. The finite variance and counting lemmas are reusable, but the Borel–Cantelli wrapper is private and specific to list prefixes. |
| M9 | "Two-sided" still assumes injectivity, bases at least 2 and Fourier decay for **every** *A* > 0. | After discharge the law is free of the test hypothesis, not free of hypotheses. It selects no named constant. |
| M10 | The first block argument is called `s` in Phase 95 and `r` in `shiftedRadixFreq r m b h`. | In `shiftedRadixFreq s r b h`, *s* is the start and *r* is the length. Swapping them can still typecheck. |

I found no gap in the paper derivations of the Phase 95 estimates (4) and (5). The mismatches concern interface and scope.

## 3. Order of choices

This order avoids a circular choice between the mean of the polynomial and its leakage. Let *D* be `bernoulliKL`.

1. From I(ε) < λ′ and `exists_lt_of_csInf_lt`, take 0 < *p* < 1 − ε with *D*(*p*+ε‖*p*) < λ′. Put *u* = *p* + ε.
2. By continuity in the first argument, choose τ₂ in (*u*, 1) with *D*(τ₂‖*p*) < λ′.
3. By continuity in the second argument, choose ω > 0 with ω ≤ *p*/2 and ω ≤ ε, so that *D*(τ₂‖*m*) < λ′ whenever |*m* − *p*| ≤ ω. **Fix ω before the leakage parameter.**
4. Put τ = (*u*+τ₂)/2, σ = (τ−*u*)/2 and δ = (τ−*u*)/(τ+*u*). Then 0 < δ < 1 and, exactly,

~~~math
(1-\delta)(\tau-\sigma)=u.
~~~

5. Put Λ = 2λ/(1−δ), *t* = (Λ + log 2)/σ and η = exp(−*t*). No entropy asymptotics are used to choose η.
6. Choose the one-coordinate polynomial *f* with leakage η and mean *m* within ω of *p* (§4, L1).
7. Choose its final degree *K* (§4, L2), and only then *N*₀.

For *N* ≥ *N*₀ use *s* = ⌊δ*N*⌋, *r* = *N* − *s* and *k* = ⌈τ*r*⌉. With κ₀ = *D*(τ₂‖*m*) and *a* = λ′ − κ₀ > 0, it suffices that *N* is at least each of

~~~math
\frac1\delta,\qquad \frac1{(1-\delta)(\tau_2-\tau)},\qquad \frac2{a^2},\qquad 1.
~~~

The first gives *s* ≥ 1. The second gives τ*r* ≤ *k* ≤ τ₂*r*, hence 0 < *k* < *r*. The third gives *r* + 1 ≤ exp(*aN*) from `Real.quadratic_le_exp_of_nonneg`.

## 4. Lemma graph

### L1. One-coordinate polynomial

For 0 < *p* < 1 and η, ω > 0 there are *K* ≥ 1 and coefficients *c* such that `trigPoly K c` is real, lies in [0,1] everywhere, is at most η at every *y* in [*p*, 1), and satisfies |*c*(0) − *p*| ≤ ω with *c*(0) real.

*Proof.* Let *G* = `Weyl.trapLo 0 p (ω/8)`, so 0 ≤ *G* ≤ 1 and *G* = 0 on [*p*, 1). Let κ = min(η/2, ω/8, 1/4). Approximate (1−2κ)*G* + κ uniformly within κ by a trigonometric polynomial and take its real part.

- The range is [0,1] because the target lies in [κ, 1−κ].
- Off the arc the value is at most 2κ ≤ η. This includes *y* = *p*.
- The integral of *G* lies between *p* − ω/4 and *p*. The mean therefore differs from *p* by at most ω/4 + 2κ ≤ ω.

*Available:* `trapLo_nonneg`, `trapLo_le_one`, `trapLo_eq_zero_outside`, `le_integral_trapLo`, `symmetrizeCoeffs`, `padCoeffs`, `const_re_eq_integral_re`, `span_fourier_closure_eq_top`.

*Missing:* `span_fourier_rep` is private to `Phase94FourierLower`. Restate it in the new module as a public uniform-approximation lemma. This leaves the audited file untouched.

*Do not reuse* `exists_trig_majorant_for_arc`. It is an outer majorant with values above 1, and its off-arc value is not a prescribed small η.

### L2. Degree and coefficient norm

Let *c̄*(*h*) = 1_{*h*=0} − *c*(*h*), the coefficients of 1 − *f*. Let *C* be the sum of the two coefficient norms at the initial degree *K*₀. Set *K* = max(*K*₀, ⌈*C*⌉) and pad *c* by zeros. Padding commutes with complementation because zero is always in the frequency window, and it preserves both norms. Thus their sum is at most 6*K*.

*Alternative:* each coefficient of a function with values in [0,1] has modulus at most 1, so the sum is at most 4*K* + 2 ≤ 6*K*. This is also valid but needs an extra integral bound.

### L3. The threshold sum

For *q*₁,…,*q*ᵣ in a commutative ring define, over subsets *A* of the coordinates,

~~~math
W_k(q)=\sum_{|A|\ge k}\ \prod_{i\in A}q_i\prod_{i\notin A}(1-q_i).
~~~

Prove `∏ (p i + q i) = ∑ A, ∏ (if i ∈ A then p i else q i)` once, from `Finset.prod_add`. It gives 0 ≤ *W* ≤ 1 for *q* in [0,1], the coefficient-norm bound, and the leakage bound. Work with a generic ring so that the real and complex versions share one definition, with a cast lemma between them.

### L4. Exact expansion

Set

~~~math
\alpha_h=\sum_{|A|\ge k}\ \prod_{i\in A}c(h_i)\prod_{i\notin A}\bar c(h_i).
~~~

Then for every *b* and *x*,

~~~math
\sum_{h\in[-K,K]^r}\alpha_h\,e(\xi_b(h)x)=W_k\bigl(f(b^{s}x),\ldots,f(b^{s+r-1}x)\bigr).
~~~

This follows from `Finset.prod_univ_sum`. The existing `trigBlockProd_eq_sum_rows` treats one repeated coefficient family, so it is a model for the proof but cannot be applied: factors here depend on *A* and *i*. The triangle inequality gives a coefficient norm at most (6*K*)^*r* ≤ (6*K*)^*N*. This proves (H-U1).

### L5. Leakage without coins

Let *V* be the retained times with {*b*^(*s*+*i*)*x*} < *p*. If *q_i* ≤ η off *V* and |*V*| + σ*r* ≤ *k*, then

~~~math
W_k(q)\le\Bigl(e^{-t\sigma}\bigl(1+\eta(e^t-1)\bigr)\Bigr)^r.
~~~

*Proof.* If |*A*| ≥ *k* then |*A* \ *V*| ≥ σ*r*. Multiply the *A* term by exp(*t*(|*A* \ *V*| − σ*r*)) ≥ 1 and sum over **all** *A*. The sum factors. A coordinate in *V* contributes 1, and any other contributes at most 1 + η(e^*t* − 1).

Star passage gives |*V*| ≤ *N*(*p*+ε) = *Nu* from `anchored_le_starDiscrepancy` at the endpoint *p* and an injection of retained times into all times. Since *r* ≥ (1−δ)*N*, step 4 of §3 gives *Nu* ≤ (τ−σ)*r*, hence |*V*| + σ*r* ≤ τ*r* ≤ *k*. With η = e^(−*t*) the displayed base is at most 2e^(−*t*σ) = e^(−Λ), so

~~~math
W_b(x)\le e^{-\Lambda r}\le e^{-2\lambda N}.
~~~

This proves (H-U2), including equality in the passage test.

### L6. Constant coefficient

At the zero row, α(0) = *W_k*(*m*,…,*m*). Its subsets of size exactly *k* give

~~~math
\alpha_0\ge\binom rk m^k(1-m)^{r-k}.
~~~

For *q* = *k*/*r* with 0 < *k* < *r*, show that the binomial mass at parameter *q* is maximal at *k*. Use `Nat.choose_succ_right_eq` and compare adjacent masses by the sign of *r*(*k*−*j*−1) + *k*. Since the *r* + 1 masses sum to 1, the mass at *k* is at least 1/(*r*+1). Changing the parameter to *m* gives

~~~math
\alpha_0\ge\frac{e^{-rD(q\Vert m)}}{r+1}.
~~~

Because *m* ≤ τ ≤ *q* ≤ τ₂ < 1, `bernoulliKL_mono_first` gives *D*(*q*‖*m*) ≤ κ₀. Also κ₀ ≥ 0 by `two_mul_sq_le_bernoulliKL`, so *r* may be replaced by *N*. The choice of *N*₀ yields α(0) ≥ e^(−λ′*N*). This proves (H-U3), with no limit argument and no use of the discarded factor 1 − δ.

### L7. Assembly and consequences

~~~text
L1 → L2 ─┬→ L4 → (H-U1)
L3 ──────┤
         ├→ L5 → (H-U2)
         └→ L6 → (H-U3)
all three → upperTaperTestHypothesis_holds → Phase 95 law → Phase 96 law
~~~

Then add, as separate corollaries,

- the Phase 95 two-sided law without `htaper`, for every injective list of bases at least 2;
- the Phase 96 description-cost law without `htaper`;
- the natural-order law for the four Phase 94 ranges. Pointwise `baseRange D N ε = trialIndex D naturalBaseList N ε`, by `passingPrefixLen_naturalBaseList_add_one` and `one_le_trialIndex`. The persistent case follows in the same way from the two first-bad-base identities.

## 5. Implementation advice

- Put everything in one new module importing `Phase95OrderIndex`. Do not edit the Phase 94–96 modules or change the structure.
- Prove L3–L6 for free variables *s*, *r*, *k*. Substitute *r* = *N* − ⌊δ*N*⌋ only at the end, since the type `Fin r → ℤ` depends on it.
- Keep the numerical steps as small lemmas. In the scratch run, broad `nlinarith` calls inside the final assembly exhausted the default heartbeats, while isolated lemmas did not.
- State the final theorem for real parameters. Keep `hε1` visible in it.
- Expected size is roughly 700 lines, dominated by L1, L3–L5 and the mode lemma.

## 6. Controls

- **C1. ε ≥ 1 must be excluded.** Every star discrepancy is at most 1, so every point passes. Then *W_b* ≤ e^(−2λ*N*) everywhere. Integrating over Lebesgue measure at *b* = *K* + 1 gives α(0) ≤ e^(−2λ*N*). This contradicts (H-U3) whenever λ′ < 2λ. The statement `1 ≤ ε → lam' < 2 * lam → ¬ UpperTaperTestHypothesis ε lam lam'` also compiled in scratch and is worth keeping as a regression theorem.
- **C2. The rate cannot be lowered (paper argument).** Take Lebesgue measure and one base above both *K* and the fixed grid degree of the lower proof. The probability of star failure is at most a constant times e^(−*cN*) for each *c* < I(ε). Hence α(0) = E *W_b* is at most that plus e^(−2λ*N*), so the hypothesis forces λ′ ≥ min(I(ε), 2λ). A proposed discharge that never uses I(ε) < λ′ must be wrong.
- **C3. Negative tolerance is vacuous.** For ε < 0 no point passes, and the constant test *W* = 1 works whenever λ′ ≥ 0. Success there tests nothing.
- **C4. Zero leakage is impossible.** A trigonometric polynomial vanishing on an interval is identically zero. The target must allow η > 0.
- **C5. The endpoint counts.** The arc is half-open, so *y* = *p* is outside it and must satisfy the η bound. A test continuous on the circle that equals 1 on all of [0, *p*) fails there.
- **C6. The cut must be charged.** The proof needs *N*(*p*+ε) ≤ *r*(τ−σ). Replacing *N* by *r* on the left would assume that the discarded prefix received its share of visits.
- **C7. Statement check.** Inspect the elaborated type and axioms of the final theorem. An instance of the structure taken as an argument, or an added assumption that α exists, would leave the gap in place.

## 7. Assumptions, objection and first unsupported step

**Assumptions used.** Only 0 < ε < 1, I(ε) < λ′ < λ, the definitions at the base revision, and Mathlib. The test construction uses no measure μ, Fourier decay, list, pair count or independence of digits. Classical choice is used.

**Strongest objection.** The density step proves existence without a usable value of *K* or *N*₀. The result therefore closes the Lean implication but does not formalize the explicit taper, its mean *p* − 3*w*, or its degree formula. It cannot support an effective onset, a computable selector or a finite certificate. If a later package needs those, the Fejér construction must be formalized separately. I recommend density here because the present structure and both downstream laws ask only for existence.

**First unsupported step at the base revision.** The first missing link is L1: a real polynomial with values in [0,1], small values throughout [*p*, 1), and mean close to *p*. The public library there has an outer exponential majorant and only a private span representation. The next missing links are the inhomogeneous expansion L4, the leakage sum L5 and the binomial lower bound L6. The scratch proof found no later obstruction to the stated target.

**First unsupported extension after discharge.** The first claim of the notes still outside Lean is failure in every late shell, together with the almost-sure count in M8. The registry should not describe either as kernel-verified because of this theorem.

## 8. Acceptance tests for the comparison

1. The theorem has exactly the four parameter hypotheses of §1, or fewer with a proof that respects C1 and C2.
2. The definition of `UpperTaperTestHypothesis` is unchanged from the base revision.
3. δ and *K* are fixed before *N*, and α does not depend on *b* or *x*.
4. Leakage is proved for every real *x* and every *b* > *K*, with equality passing.
5. The two-sided corollaries no longer mention `htaper`, but still state decay and injectivity.
6. `lake build`, the axiom audit and `leanchecker` are run on the integrated module. This report ran none of them.
