# Phase 90 D · Independent formal and mathematical audit

**ACCEPT — proved as written for the Lean statements.** On the single class-zero value *X* of `guardLabels`, every finite initial tuple of positive powers is jointly uniform in every integer base *b* ≥ 2. A rational polynomial evaluated at *X* is normal in that base exactly when its degree is positive. *X* is transcendental over ℚ. Every rational polynomial pair *P*, *Q* with *Q* ≠ 0 and *P′Q − PQ′* ≠ 0 gives a defined irrational image *y* = *P*(*X*)/*Q*(*X*) satisfying, for each rational ε > 0, the strict bound |*y* − *a*/*q*| > 1/*q*^(2+ε) for all integers *a* and all sufficiently large natural *q*. The two explicit thresholds for *X* and *X*² are unconditional. The lower bound giving exponent exactly two is a Dirichlet deduction, also checked separately below.

**Revision** `196e663460cb3d47e5af06d94da78ec12ee643f2`, parent `718c04d75c17a78ecedf718ffca3e48774bee32f`. Independent review agent, separate checkout and fresh Hail replay against [dispatch D](../../docs/phase90-dispatch.md#d--make-the-verified-normality-and-guard-proofs-meet). Evidence for the package statements is **Kernel-verified**. Automated or cross-model review is not independent human peer review.

## Findings

No Blocker or Major findings. Four Minor findings concern descriptions. None changes a bound, hypothesis, selector choice or proof.

1. **Minor — scope of the bundle.** [Formal README, line 21](../../notes/phase90/Formal/README.md#L21) says all conclusions are bundled. [`guard_main_theorem`](../../NormalityChecker/Phase90GuardTheorem.lean#L430) has six conjuncts. It gives power joint uniformity, the scalar polynomial equivalence, transcendence, two explicit approximation bounds and the rational-image triple. The simultaneous word laws, polynomial-tuple laws, certified-shell onset and linear-form conversion are separate declarations. The master docstring also mentions the word law. Describe these as corollaries or companion theorems on the same *X*. Exact exponent equality uses Dirichlet outside the bundle.
2. **Minor — uncapped Python comparison.** [Formal README, line 43](../../notes/phase90/Formal/README.md#L43) equates `findThreat` to [`simplest`](../../notes/phase89/Guarded/guarded.py#L73). On [1/3, 1/3] with cap 2 the length is zero, yet Lean returns `none` and `simplest` returns 1/3. Compare with [`threatened` after the denominator check](../../notes/phase89/Guarded/guarded.py#L100). The Lean proof has no Python dependency.
3. **Minor — algorithm versus output identity.** [Formal README, lines 27–33](../../notes/phase90/Formal/README.md#L27-L33) identifies a distinct selector. The rules differ from Phase 89 Joint, but no differing output index relative to `jointLabels` is established by the package. Say “different selection rule” to avoid implying stream inequality. The Bool forced-choice replay is a synthetic tree. The paper Guarded stream really does differ at slot 9, where its seed gives 2 and Lean gives 0.
4. **Minor — counting lemma docstring.** [`forcedSteps_le_filter_card`](../../NormalityChecker/Phase90GuardBudget.lean#L87) describes the interval [*q*−*k*, *q*), while the displayed filter only requires *j* ≥ *q*−*k*. For *q* = *k* = 1 and *R* = {1}, its right side counts one index outside the tree. State the actual upper bound or restrict *R* to `range q` in the description. The concrete ranks are all below `count r`, and the proof only needs the bound by |*R*|.

## Dependency and obligation checks

| Obligation | Assessment | Decisive evidence |
| --- | --- | --- |
| Executable choice and history | Passed | Phase 86 tree and bins → Phase 89 scores → perturbed descent → guarded state and stable labels |
| Arbitrary forced moves | Passed | Uniform forecast increments → mixed energy induction → normalized test bound → shell prefixes |
| All degrees | Passed | Pivot residual on the perturbed real → nonzero slope by dimension induction → Weyl, words, rational polynomials and transcendence |
| Rational guard | Passed | Phase 87 partial sums → nested boxes → Horner and mean value theorem → strict margin for every completion → actual selected block |
| Eventual coverage | Passed | Ruler schedule and both gap estimates → first covering cap → strict power bound |
| Same-real conclusions | Passed | Transcendence and shrinking intervals → eventual joint certificate → certified onset → irrationality |
| Build, types, axioms, controls | Passed | Four fresh builds and kernel replays, exhaustive declaration scan, independent type, code and boundary probes |
| Prose alignment | Passed with Minor findings | Scope and wording above. Replay hashes reproduced |

These arrows use internal Lean proofs and the pinned Lean/mathlib libraries. No theorem from Package B, paper selector, finite replay or unproved arithmetic premise feeds the combined theorem. General rational-image normality, multivariate fields, practical runtime and project-wide integration are outside D.

### Selector and filtration

I checked [Phase 86 tree](../../NormalityChecker/Phase86DetTree.lean), [bin geometry](../../NormalityChecker/Phase86DetBin.lean), [Phase 89 Joint](../../NormalityChecker/Phase89JointBin.lean), [Budget](../../NormalityChecker/Phase90GuardBudget.lean#L377) and [Spec](../../NormalityChecker/Phase90GuardSpec.lean#L40). For *A* = 3^*r*, *K* = max(3, floor(cube root of *r*)), *w* = floor(*K*/3), the tree has floor(*A*/*w*) full blocks. At odd position *A* + 2(*wj* + *t*) the label is the inverse permutation at *t*. The incomplete remainder uses the increasing offsets. Width one gives the identity through shell 215. At larger widths the initial path is identity and descent updates blocks in increasing order. `pick` takes the first minimum in the sorted inverse-permutation list order.

The tests still use bases 2 through *K*+1, all integer rows in [−*K*, *K*] of length *w* for powers 1 through *w*, grid indices 0 through 6·*K* with stride floor(*A*/*K*)+1, and *K* bins. `jointTurn` uses the inclusive rational `partialQ` at `cut`. The clock is the integer base-three logarithm of *b*^*n*. Binning floors *K* times the fractional part. The pivot average is subtracted before summing retained starts. The later proof only needs *b* ≤ *K* eventually, so the extra tested base is harmless.

`perturbedState` recurses on shells, `descendWith` and `forecast` on remaining depth. Decoding decreases the input via unpairing, trailing-zero recursion divides by two, list arithmetic is structural and the threat scan is finite. Reserved blocks invert floor(*t*·count/*r*) and use the 2-adic valuation of *t*+1. No reservation or failed certification means greedy. A successful test forces identity or swap(0,1), including identity on no threat or a distance tie. Every `some` counts, even if it agrees with greedy.

`guardOverride_congr` uses only positions before the block. `descendWith_lt` protects disclosed blocks. `descendWith_forced_eq` uses causality to recover the actual decision from the final path. `guardStable` and `partialQ_view_eq` identify the prefix on that path with the final labels, including at shell boundaries. The shell state used by both scores and guards is `perturbedState guardOverride`. There is no substitution of the unguarded state. I independently checked by `rfl` that `guardX = Phase85Deterministic.value guardLabels (Phase85Patterns.singleLabel 0)`. This is the sum of 2/(*m*·3^*m*) over positive odd class-zero slots. Summability and the error bound 1/((*u*+1)·3^*u*) for the inclusive approximation rule out a spurious trivial infinite sum.

`#print axioms guardLabels` **does** include `Classical.choice`, as do `guardOverride`, `certify` and `effectiveOnset`. Axiom collection includes proofs. To check execution separately I traversed Lean compiler IR from those four roots and `guardApproximate`, following full and partial applications through branches and join points. All 370 names resolved, with 335 bodies and 35 external primitives confined to Nat, Int, Array and USize. The traversal found no runtime choice, real comparison or sorry dependency. The noncomputable real, polynomial interpretation, analytic estimates and classical least-index proof are outside the executable decisions. This establishes the intended finite algorithm in the usual unbounded-resource sense. Even the first reserved shell is impractical to run in full.

### Energy, residual and derivative descent

The auxiliary forecast uniformly fills the undisclosed suffix, regardless of future reservations. It keeps the disclosed prefix fixed. This is the score tree's conditional mean, with no assumption that the deterministic guarded path is distributed uniformly. Pivot centering cancels at the root. [`jointTotal_step`](../../NormalityChecker/Phase89JointBin.lean#L120) quantifies over every past, path and child. At most 8·*K* terms change by at most 2 each.

With *s* tests and increment bound *L*, a greedy step adds at most *s*·*L*² to energy by averaging child squares. Any forced child adds at most √*s*·*L* to the square root by Cauchy–Schwarz. [The induction](../../NormalityChecker/Phase90GuardBudget.lean#L265) shifts the remaining greedy cost under the radical, giving √(*E* + (*k*−*f*)·*s*·*L*²) + *f*·√*s*·*L* after *k* steps with *f* forced. It includes zero steps, all forced and adjacent forced positions. No causality assumption is needed for this bound.

For *K* ≥ 20, [the test budget](../../NormalityChecker/Phase86DetGrid.lean#L17) gives *s*·(16*K*)²·*K*⁴ ≤ *A*. Thus each absolute score times *K*² is at most *A* + *f*√*A*. Summing *K* bins and dividing by *A* gives 1/*K* + *f*/(*K*√*A*) for reconstruction. `BudgetSmall` requires the second term to tend to zero. For the real guard, ranks lie in the image of `range r`, hence *f* ≤ *r* ≤ √*A*. The separate slot inverse proves injectivity. The general theorem allows arbitrary locations among full blocks under the vanishing budget.

[`perturbed_history` through `perturbed_every_prefix`](../../NormalityChecker/Phase90GuardBudget.lean#L597) retain the actual past. A hypothetical pivot replacement agrees through the lower cut. The scaled squared error and the original scaled tail each cost at most 9/3^*K*. Taylor control at the same perturbed *X* and the uniform `tangent_mean` handle all replacements, including a forced pivot. Interpolation, discarded starts and the mesh bound restore every prefix. A fixed base-power shift enlarges a nonzero slope to magnitude at least one, changing the mean by at most 2 times the shift length divided by the prefix length.

[`perturbed_slope_ne`](../../NormalityChecker/Phase90GuardBudget.lean#L980) splits the derivative as *c*₀ plus the polynomial with entries (*i*+2)*c*ᵢ₊₁. Dimension zero has no nonzero row. A zero lower row forces *c*₀ ≠ 0. Otherwise the induction hypothesis gives the lower row a nonzero slope, hence base-two normality. Cancellation would give the rational −*c*₀, impossible. This precedes transcendence and uses no guard success. Weyl, clearing denominators and rational translation yield the stated laws. A nonconstant polynomial cannot vanish because zero is rational, and a nonzero constant cannot vanish either.

### Finite guard and coverage

In [Bridge](../../NormalityChecker/Phase90GuardBridge.lean), write *aₘ* = 2/(*m*·3^*m*). Odd tails have the closed bound (9/8)*aₘ*. The strict inequality 9*aₘ₊₂* < *aₘ* gives nesting. The chosen full block contributes exactly *aₘ* or *aₘ₊₂*, with the next tail starting at *m*+2*w*. For *w* ≥ 2 the two closed children have gap greater than (7/8)*aₘ*. [`guard_offer_margin`](../../NormalityChecker/Phase90GuardSpec.lean#L224) proves membership for the actual series by advancing through the entire permutation, including its nonzero labels.

Horner multiplication takes all four corners. `signedBounds` rejects zero even at an endpoint. The coefficient-list Wronskian represents *P′Q − PQ′*. [`certify_mono` and `certify_spec`](../../NormalityChecker/Phase90GuardBridge.lean#L614) use valid nested intervals, exclude poles and give globally oriented secant bounds with 0 < *c* ≤ 1 ≤ *C* by the mean value theorem. Both orientations and coincident arguments are covered. Shrinking improves the lower bound and decreases the upper bound weakly. Endpoint images therefore enclose all completions even for decreasing functions.

For margin *g* = *caₘ*/4 and positive cap *H*, the enlarged closed image has length at most (13/8)*Caₘ* < 2*Caₘ* ≤ 1/*H*². Distinct reduced rationals would have nonzero integral cross-difference and distance at least 1/*H*². Equality of lengths would be unsafe already for [0,1] at cap 1. The scan includes both endpoints and denominators 1 through *H*. Reduction cannot increase the denominator. Outside the enlarged interval the distance is strictly greater than *g*. Inside, uniqueness and image separation greater than 2*g* force the more distant child, including a tie, to clear *g* strictly. A zero cap admits no eligible positive denominator. [`approx_iff_linear_form`](../../NormalityChecker/Phase90GuardBridge.lean#L1027) explicitly requires *q* > 0 and multiplies the threshold by *q*, reducing the exponent from 2+ε to 1+ε.

For index *i*, put *T* = 2^(*i*+1). Offers begin at *t* = 2^*i*−1 and advance by *T* or restart next shell. The within-shell and join bounds account for rounding and width changes. At [the start shell](../../NormalityChecker/Phase90GuardBridge.lean#L1679), the maximum of 216, *rL*+1, 6*T* and ceil(24*T*/ε), consecutive slots satisfy *m′* ≤ (1+δ)*m* with δ = 6*T*/*r* ≤ min(1, ε/4). Strictly increasing slots give unbounded conservative caps using *C*₀. The onset is the maximum of the first conservative cap plus one, 1 and ceil(16*C*₀²/*c*₀)^ceil(2/ε).

The first covering cap thus has a predecessor. Its failure to cover *q* gives *aₘ* > 1/(2*C*₀*q*²), strictly even after floor and integer square root. The weight transfer gives *aₘ′* ≥ *aₘ*^(1+δ) > 1/(4*C*₀²*q*^(2+ε/2)). The onset ensures *q*^(ε/2) ≥ 16*C*₀²/*c*₀. Hence the next margin exceeds 1/*q*^(2+ε), and its actual cap is at least the conservative cap. The hypothesis of `denominator_coverage_effective` is supplied for every offer by certificate nesting and actual firing.

### Types and scope

* [`JointUniform`](../../NormalityChecker/RectangleFrequency.lean#L17) counts simultaneous fractional shifts at the same 0 ≤ *n* < *N* in every half-open rectangle, normalized by *N*, tending to volume. [`NormalIn`](../../NormalityChecker/Basic.lean#L23) requires *b* ≥ 2 and every positive word length and valid code with frequency *b*^(−*k*). Zero dimension is harmless. Positive dimensions are unrestricted. The word theorems use floor(*b*^*k*·shift), limit *b*^(−Σ*k*) and, for inside starts, remove max(*k*)−1 trailing starts with natural subtraction. Polynomial tuples require every nonzero integer combination to be nonconstant.
* `Transcendental ℚ` negates existence of a nonzero rational polynomial vanishing at the value. `Irrational` excludes the range of rational cast. [`ExponentAtMostTwo`](../../NormalityChecker/Phase90GuardTheorem.lean#L131) places the existential natural threshold after ε and before both *a* and *q*. No coprimality condition is imposed. Its abstract threshold can always be enlarged to at least 1. Every concrete onset is already ≥ 1, checked separately in Lean. Positive rational ε suffice by taking a smaller positive rational for any real tolerance. Scaled representations of a putative rational violate the strict bound at arbitrarily large denominators.
* [The two explicit theorems](../../NormalityChecker/Phase90GuardTheorem.lean#L235) use `effectiveOnset 0 216 1 1 ε` and `effectiveOnset 1 216 1 2 ε` respectively. The identity certifies everywhere. The square certifies on the slot-3 box [2/3,25/36], then inherits the conservative constants 1 and 2. These are separate thresholds.
* [General images](../../NormalityChecker/Phase90GuardTheorem.lean#L323) use a common positive integer multiplier, scaling the Wronskian by its square. In characteristic zero the Wronskian condition detects nonconstancy, including after common factors cancel. For a reduced pair, vanishing would force each nonzero polynomial to divide its derivative, hence to be constant. Transcendence excludes zeros of the denominator and Wronskian at *X*. Both Horner endpoints converge, giving simultaneous sign separation eventually. The proof obtains a certifying shell internally. The general theorem exports an existential onset. Given a decoded pair and certificate, `guard_certified_exponent_effective` exposes the formula. Sequential certificate search terminates mathematically, with no packaged Lean search function or complexity guarantee.

## Independent Hail receipt

Fresh Hail directory `/home/eldernos/p90-d-review-196e6634.wPxXFsZa/audit`. I cloned `/home/eldernos/p89-coord-44e76ecf/combined` with `--no-hardlinks` at `93ec81ed9aeebbcb9f2ee967a2321b768f01966c`, copied its built `.lake` with `cp -a --reflink=auto`, and confirmed no prior Phase90 artifacts. Only the four new modules differ under `NormalityChecker` between that pin and the audit target. Toolchain and manifest match. I copied the worktree sources, normalized CRLF to LF and verified all four raw Git blobs against the target tree. The base in [Replay](../../notes/phase90/Formal/Replay.md) is an earlier ancestor. This replay reused the Phase 89 dependencies.

Lean 4.36.0, x86_64 Linux, `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. I ran the following with shell error and pipeline checking, extracting the fenced Lean audit block from Replay verbatim with LF endings.

```bash
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=4
for m in Budget Bridge Spec Theorem; do
  f=NormalityChecker/Phase90Guard$m
  o=.lake/build/lib/lean/$f
  git hash-object --no-filters "$f.lean"
  lake env lean -DwarningAsError=true -o "$o.olean" -i "$o.ilean" "$f.lean"
done
for m in Budget Bridge Spec Theorem; do
  lake env leanchecker -v NormalityChecker.Phase90Guard$m
done
LEAN_NUM_THREADS=3 lake env lean -DwarningAsError=true ../p90-d-audit.lean
```

| Module | Raw Git blob | Declarations | Build / replay / axioms |
| --- | --- | ---: | --- |
| Budget | `1d7132dc5a924ae4ac6dda09cb6bc107e520cb5f` | 153 | pass / pass / pass |
| Bridge | `ceb25acf9de152cbb4b40521b76bad57b3953f46` | 347 | pass / pass / pass |
| Spec | `4b209980007c9a3030d02779e3d34bca9083fff4` | 57 | pass / pass / pass |
| Theorem | `77cac1c62d7588d6ee89560c44f07fafb4d0e28b` | 59 | pass / pass / pass |

All four compiler logs were empty. All four verbose replays exited 0. All 616 declarations passed `Lean.collectAxioms`. Zero warnings, zero sorry dependencies, zero nonstandard axioms. The reproduced script SHA-256 was `15c69483bd9d50fc74f07b1bd03ad58c86cce3e2b2a36cb6b46b0d3ab2e16ff1` and the log SHA-256 was `4650ff70613dbf3d75769f49196cf3a52980e8de62fb0bec547f3339ec99eead`. Both match Replay.

I separately ran fatal-warning Lean probes in the isolated directory. Direct `#check` and `#print axioms` on the master, general image and both explicit approximation theorems gave the types above and exactly `[propext, Classical.choice, Quot.sound]`. I checked the reciprocal instance and square linear-form conversion. A supplemental application of mathlib `Real.infinite_rat_abs_sub_lt_one_div_den_sq_of_irrational` to the image theorem produced infinitely many rationals *r* with error < 1/den(*r*)², with the same three axioms. This check supplies the lower-bound interpretation separately from the audited exports.

All five replay proofs matched their stated controls. Additional evaluations gave 56/81 through slot 3, both negative-endpoint threats at −1/2, no threat on [1/3,1/3] until cap 3, branch zero on a tie, and a reciprocal certificate (1/4,1) on [1,2] with rejection on [0,1]. Shell 216 ranks for indices 0 and 215 inverted correctly and block 1 was unreserved. The centered-square decision at slot 5 returned true. This local width-two fixture precedes all scheduled guards. The ordinary-step replay checks fallback, without evaluating a whole large score tree.

**No gap remains in the stated formal conjunction.** The four wording corrections can be made during integration. Retain the distinction between the exported upper bound and the Dirichlet deduction when registering the result.
