# Phase 95 · Computability, representation order and hidden arithmetic dependence

Research dispatch, 28 December 2026. This is an assignment for a future run. All new arguments, including those in the companion working note, are proposals for proof or refutation. Keep them separate from the registered Phase 94 results.

## Coordinator prompt

> Execute Phase 95 from the local commit containing docs/phase95-dispatch.md on research/phase-95-dispatch. Read AGENTS.md and this entire brief. Verify the base, then create or safely resume research/phase-95-representation-order. Run A–I, including problem-only reconstruction, disjoint builder worktrees, fresh independent challenges and complete Hail verification. Lead with the universal trial-index law, the computational cost of finding exceptional bases, and hidden higher-order dependence. Deliver the Typicality corollary and Fourier-boundary editorial decisions early. Maintain the results ledger from the opening. Keep release preparation for the two Phase 94 manuscripts separate. Push only the completed verified Phase 95 research branch after its receipt. No account action, submission, third-party message, PR action, merge, tag, deployment or Phase 96. Finish with the owner report below.

[Phase 94 ledger](../notes/phase94/Results.md) · [Verification](../reviews/phase94/Verification.md) · [Prior dispatch](phase94-dispatch.md) · [Objectives](research-objectives.md) · [Directions](research-directions.md) · [Reader digest](digest/README.md)

## Central question

Can we quantify the cost of discovering the arithmetic structure of a computable real by choosing how to examine it? Separate the number of bases tried, the magnitude of those bases, the computation required to produce them, and the accuracy needed to test them. A rare failure can be very cheap to describe and very expensive to find. Test which properties belong to the real, which to a pair consisting of a real and an observation rule, and which only to a probability law.

1. Does the first failing **index** obey a universal exponential law in every predetermined list of distinct bases, regardless of gaps or order?
2. Can every computable ordering in a specified effective class be handled by a single computable witness, while an unrestricted computable ordering can expose that very witness? How sharply does an output-growth restriction constrain this effect?
3. Which finite collections of powers can jointly pass the full quantitative law while larger collections fail? Can the dependence be hidden at any prescribed finite order?
4. Can the stronger boundary construction in the Phase 94 blind report be certified, and what remains unknown at fixed tolerance? Are the tight first-failure windows precursors of an actual limit distribution?
5. Which conclusions transfer to π, e, ln 2, √2, φ, ζ(3) and arithmetic periods? Keep ordinary digit behavior and adversarial base selection strictly separate.

A–C lead. D–E pursue independent quantitative questions. F–G are bounded investigations with genuine stop rules. H owns formalization. I owns source reconciliation, integration, editorial coordination and closeout. Execute the independent fallback work even when a proposed theorem fails.

## Pins, execution and evidence

Verify Phase 94 dispatch `42d477798221d332b017fc03dbfe5cdf68801013`, reviewed S `707ff03ee4dee4bb0d885b6ad7a155c7d22bc992`, lock C `52369fd811755207488d4846228cd7d1b7175031` and receipt `d0402daebb20ddb8d9c2e33dbdec30315055187f` (tree `05cad4c440883247fd2d629b692f41ab2f495d0a`). Receipt adds only `reviews/phase94/Verification.md`. Record the **later Phase 95 dispatch commit and tree** as the actual base. At drafting main was `c4cac31130434e490ffc1970884824e136cd8652`, merge base `75c0243a559623b3b23e68ced9c41fbc029798be`, main/receipt unique counts 2/227, with 21 remote tag names. Refresh refs, existing PRs, worktrees, raw versus peeled tags, installed toolchain, record counts and public versions. Never reset an occupied checkout or assume a merge occurred.

Phase 94 baseline: 987 registered results, 367 barriers, 470 Lean modules in seven units, 6,906 indexed declarations, eight inherited warnings, 525 full checks including 471 individual replays, 1,184 standalone tests with no skips. These are baselines, never targets. Freeze prior blurb hashes and roster records at dispatch. Check Hail's noninteractive Node PATH. Record actual skipped and excluded jobs.

Follow live T3 and AGENTS.md instructions, including the routing guide and usage check before multi-child waves or after provider limits. Check orchestration capabilities before first delegation. Authorized to use isolated prepared worktrees for disjoint builders and fresh challenges. Prefer a different provider for mathematical review. Use Claude 5.6 for Claude assignments where available, never through Cursor. Preserve actual versions, refusals and limitations. No nested delegations, polling, sleeps, quota workarounds or unsolicited automations. Use completion notifications. All Linux tests, Lean and TeX builds belong on Hail with isolated scratch and exact sources, never WSL.

| Wave | Concurrent work in priority order |
|---|---|
| 1 | A0 and B0 blind briefs at the Phase 94 receipt, A and B builders, C short corollary, D blind-note audit, I publication and prior-art checks. |
| 2 | Compare frozen derivations before revealing the candidate note. B effective construction, C extensions, E fluctuations, F1 parity, F2 ties, G periods and original constants, H stable interfaces. Return early A–D editorial verdicts. |
| 3 | Challenge all material claims, repair at accessible pins, recheck affected consumers. Complete integrated math and Lean review, evidence, manuscripts and verification. |

A0 prompt: “Given GF-674 and GF-678, determine the leading index of the first discrepancy failure in a fixed infinite injective list of integer bases without any shell-count assumption. State your precise exceptional sets. Seek a counterexample before assuming order invariance.”

B0 prompt: “Can a computable irrational imitate almost-everywhere first-failure behavior simultaneously under every computable ordering of the bases? Identify a useful restricted class on which a computable witness could exist. Separate description, output magnitude and computation time.”

Use fresh contexts with the receipt only, no candidate construction, companion, expected answer or downstream notes. Require written first passes. If that separation is unavailable label the work informed. Independent challenge of a proposed proof is still required. Do not silently call a reconstruction blind when the dispatch was visible.

> **Builder.** Confirm the assigned base. Read the common contract and your package. No children, shared edits, pushes, account operations or publication. Own only the agreed notes/phase95 area, corresponding reviews and allocated Lean modules. Return an accessible commit, exact definitions, quantifiers, proof, nearest prior result, dependencies, evidence class, counterexample or failure analysis, smallest missing implication, scripts, expected outputs and replay instructions. Mark what is mathematical, effective, efficient or merely finite.

> **Reviewer.** Attempt falsification first. Check every limit, dependence of constants, degenerate cases, representation convention, arithmetic premise, source and publication overlap. Report blocker, major and minor findings with exact locators and resolution tests. Recheck corrected statements and downstream uses in a fresh assignment with the original brief and objections. Supply an accessible pin or complete authorized patch.

I opens `notes/phase95/Results.md` immediately. Maintain a current readable summary above the dated history of hypotheses, failed claims, repairs and integrations. Keep individual proof notes navigable. Give the owner early verdicts even while long tasks continue. Do not wait for editorial decisions to complete research.

## Common contract

Use [GF-674 lower](../notes/phase94/Fourier/Lower/README.md), [upper](../notes/phase94/Fourier/Upper/README.md), [GF-678](../notes/phase94/FirstFailure/README.md) and [GF-676](../notes/phase94/Typicality/README.md). Sample $\{b^i x\}$, $0\le i<N$, with terminating expansions at radix endpoints. Half-open intervals, extreme discrepancy over all intervals, star over initial intervals. Equality passes. Logarithms are natural unless marked. Let $0<\epsilon<1$ be fixed and

~~~math
I(\epsilon)=\inf_{0<p<1-\epsilon} D_{\rm KL}(p+\epsilon\Vert p),
\qquad T(H)=\sup_{|h|\ge H}|\widehat\mu(h)|.
~~~

Here the entropy is Bernoulli and Fourier frequencies are integers. Use Lebesgue measure and separately any circle probability satisfying for **each** $A>0$, eventually $T(H)\le\exp(-A\sqrt{\log H})$. Do not substitute a single fixed decay constant. Write $\mathcal L=(b_j)_{j\ge1}$ with distinct integers at least two. Define $J_{\mathcal L,x}(N,\epsilon)$ as the least index of strict failure, infinity if absent. Persistent failure at index $j$ means failure at **some** length $M\ge N$ at the same tolerance and base. Name all four versions explicitly. Persistent extreme gives the smallest index and instantaneous star the largest. For an unordered list, the index, the base at that index and the maximum base tried so far are different quantities. Preserve the distinction between $J$ and the last passing index $J-1$ at the first trial.

## A · Universal trial-index law and its limits

### A1. Leading law

Prove or refute, for every fixed list as above, almost surely simultaneously over every fixed real tolerance and the four tests,

~~~math
\lim_{N\to\infty}N^{-1}\log J_{\mathcal L,x}(N,\epsilon)=I(\epsilon).
~~~

A probability-one set can depend on the list. Attempt countable intersection across predetermined lists. Never exchange this with an uncountable choice after seeing the sample.

**Lower side.** For $0<\lambda<I$ handle bases up to $M_N=\lceil e^{\lambda N}\rceil$ by GF-674 at a slightly larger subcritical exponent. Among the first $M_N$ entries at most $M_N$ exceed that cutoff. On those use the entire retained block, $s=\lfloor\delta N\rfloor$, with grid slack $(1-\delta)\rho>\lambda$ and cost $e^{-\rho(N-s)}+C^N T(M_N^s)$. Verify summability, the monotone list-prefix argument for persistence, and all endpoint conventions. The upper numerical size of a base should never enter.

**Upper side.** For $\lambda>I$, among the first $M_N$ retain bases at least $H=\lfloor M_N/2\rfloor$. Check that at least half survive. Use GF-674 A2 at the original fixed-fraction cut with $\lambda'<\lambda$ above $I$, common constant coefficient $a\ge e^{-\lambda'N}$, degree $K$, and passing leakage at most $e^{-2\lambda N}$. Verify its constants and proof where the shell upper endpoint is removed. Orient a pair **numerically** so $b\ge c\ge H$. For a frequency smaller than $H^{s-1}$ from two nonzero rows with leading magnitudes $u,v$ at $i,j$, test

~~~math
|ub^i-vc^j|\le\frac{2K}{c-1}(b^i+c^j),
\qquad
|c-(ub^i/v)^{1/j}|\le 32K/j.
~~~

Derive the opposite signs, tail bound, log ratio and absolute width without assuming $b/c$ bounded. At fixed larger base this should imply $O_K(N^2)$ possible smaller partners. Total ordered pairs suffice. Include diagonals and one-row cases. For $m$ retained bases check the normalized variance bound $O_K(N^2/(ma)+e^{-4\lambda N}/a^2)$, where near pairs cost $O(a)$. Ensure a single Fourier threshold works for arbitrarily large bases. Prove strict star failure, use rational squeezing and state the precise simultaneous version.

### A2. Stress tests and generalizations

- Recover the known numerical-base laws for primes, fixed progressions, perfect powers and powers of one integer. Add doubly exponential and erratically spaced lists, huge power ratios and dense clusters separated by enormous gaps. Include repeated bases and adaptive lists as negative controls.
- For lists with repeats, use the number of distinct bases in a prefix and the enumeration of first appearances. Test the correct growth transformation when the distinct count is $m^{\theta+o(1)}$ and when it oscillates. Distinguish distinct trial budget from reading redundant entries.
- Test families of predetermined finite sets varying with $N$ and a subexponential number of search rules. Identify exactly which argument requires nesting. For persistence a failure at later $M$ must be for the list being tested at $N$. Use the natural-order persistent estimate for small bases and justify any new union over lengths.
- Determine if numerical size contributes to a second-order correction despite the leading index law. Pass this question to E. Report first-failure rank for a single order separately from uniformity over a class.

**Controls.** Independently enumerate signed row frequencies on small noncomparable bases using integers, classify exact and near pairs, and test the actual partner-count lemma. Reject asymmetric counting that bounds larger partners from a fixed smaller one, uncharged diagonal, duplicate trials, omitted leakage, and mistaken inclusion of the shared zeroth coordinate. Stop generalizing if only finite plots support the next claim. Give H the cleanest order-free inequality.

## B · Computability, feasible selection and quantitative separation

### B1. A common property of the classical examples

For one computable irrational $x$, test the following algorithm. At stage $j\ge2$, find a fresh integer $b$ satisfying $0<\{b^i x\}<1/j$ for $1\le i<2^j$. Append it and the least unused base. Justify infinitely many choices by the polynomial Weyl criterion applied to each nonzero integer vector, and actual termination by dovetailed enclosure tests. Include $x$ itself as the exceptional zeroth sample in the discrepancy calculation. Check that every sufficiently large $N$ has an early failure in $O(\log N)$ trials for every fixed tolerance, for all four tests, with **one** computable permutation. Verify both injectivity and surjectivity.

Do this simultaneously for a finite list and for an effectively given uniformly computable sequence of irrationals by serving its first $j$ names at stage $j$. No effective enumeration of all computable irrationals is supplied. Include a rational case separately. Check whether replacing $2^j$ by a faster computable horizon gives a bound below **each preassigned** computable divergent nondecreasing schedule, with a different permutation allowed per schedule. Prove or obstruct a target-independent formulation. Distinguish “each computable order works almost surely” from “each computable target admits a defeating order.” Compare with computable randomness, effective normality, Church selection, permutation randomness and base changes using primary sources. These observations choose bases, not subsequences of the digits in a fixed base.

### B2. Cost of a reordered search

Fix rational tolerance and integer $d\ge1$. For a computable irrational attaining all four natural rates, test that among permutations with output $b_j\le Cj^d$ the smallest possible lower index rate is $I(\epsilon)/d$, with one computable order attaining the limit on all four tests. Prove the lower comparison directly. For attainment, compute the natural first instantaneous star failure $f_N$. Verify termination, sorted-sample comparisons and irrational boundary arguments. Try the schedule

~~~math
m_0=0,\qquad m_N=\max(m_{N-1}+2,\ 2\lceil f_N^{1/d}\rceil).
~~~

Insert $f_N$ at $m_N$ if unused, fill every other slot by the least unused base. Check reused targets, the running maximum and all lengths, not just a subsequence. Include $d=1$, polynomial bounds on the inverse, subpower distortions and arbitrary fast-growing caps. Attempt one order for all rational tolerances by interleaving tasks with explicit slack and preserving the size bound. No inference that an ordinary classical constant has the assumed natural rate.

### B3. The main computational question

Can a computable transcendental number attain the exact law under **all primitive-recursive base orders simultaneously**, yet admit an unrestricted computable permutation with lower and upper index rates zero? First test all polynomial-time permutations. Seek a uniform theorem for any uniformly total computable array of candidate lists. Investigate whether it also covers joint tuples from C.

- Enumerate syntactically total primitive-recursive programs and separately clocked bit machines. Never assume injectivity, surjectivity, totality of an arbitrary program or an effective listing of all total computable maps. To avoid a permutation test, at each finite horizon use the raw prefix only if it consists of distinct bases at least two. A still simpler approach is a computable repair mapping every invalid entry to the least unused base while preserving every genuine injection. Check which runtime class the repair itself belongs to and which part merely needs uniform computability.
- Extract effective, list-independent error budgets from A. Translate them into computable continuous tests using [GF-664](../notes/phase93/Effective/Selection.md) and [GF-676](../notes/phase94/Typicality/Selection.md). For large indices bound the trigonometric test costs separately from the time to write the bases. For small bases shared by infinitely many lists pay once or use summable weights. Enumerate list, tolerance, slack, length and expression rows with an explicit summable budget. Control finite prefixes, rational margins, variable tie conventions, safe support and poles. Show how a selected point, and any claimed uniform onset algorithm, can actually be computed. Never select a random typical point as an algorithm.
- Check the diagonal consequence carefully. If the point attains the exact law under all primitive-recursive orders, its tailored computable permutation cannot be primitive recursive. Can the same point have a primitive-recursive digit or approximation algorithm? Test this against an effective search bound from [GF-667](../notes/phase93/Applications/README.md). Separate bounded precision computation, certified comparison and unbounded search. Do not infer runtime lower bounds from magnitude alone.
- Specify input $j$ in binary by default, output $b_j$ in ordinary binary, cost of access to $x$, bit precision, search, advice, preprocessing, space, output length and whether the inverse must also be efficient. Compare unary, streaming and random-access models separately. Polynomial time in $\log j$ permits outputs larger than every fixed power of $j$. A polynomial bound on $b_j$ alone does not bound runtime. A succinct tower description changes the problem. Include a precisely defined automatic or finite-state class and the effect of a fixed arithmetic order.
- Measure one cost in which the order is independent of the target and one in which the target program is built into it. Give upper and lower bounds with matching quantifiers. Treat minimization over all programs at a single finite horizon as vulnerable to hard-coded successes. If only a uniform-array existence theorem survives, report that theorem, a counterexample to overclaiming, and the exact lost effectiveness.

**Decision.** Give a table of metric, oracle-free, time-bounded and output-bounded claims with proofs or the first failed arrows. No data-dependent search verdict changes an ordinary normality benchmark.

## C · Which collections of powers can conceal a dependence?

### C1. Early decision for Typicality

Start from the exact finite-union **failure** theorem [GF-676](../notes/phase94/Typicality/README.md), including the separate [selection and box proof](../notes/phase94/Typicality/Selection.md). Let $V$ be a finite set of distinct nonzero integer exponents. Let $\mathcal K$ be any family of subsets of $V$ closed under subsets and containing all singletons and the empty set. Prove or refute existence of a computable transcendental $x$ in every nonempty open rational interval such that every nonempty tuple of powers indexed by $S\subseteq V$ has all four exact box rates precisely when $S\in\mathcal K$, and otherwise fails joint normality in base three.

For each minimal excluded subset $T$ prescribe $f_T(t)=\sum_{k\in T}t^k$. Check non-affineness, possible poles, distinct exponents including negatives, and equivalence between ineligibility and containing $T$ by Laurent coefficient uniqueness. Handle the all-allowed family with an unused non-affine monomial. The empty tuple is a convention. Prove the converse downward restriction by projection and the scalar upper law on included coordinates. Specify the status of duplicate powers and exponent zero. No failure claim for a rational affine transform based only on a missing digit of the original.

Supply exact controls on all labeled families through four exponents, plus a five-exponent adversarial example with overlapping minimal exclusions. Exhibit $t+t^2+t^3$ for which every pair passes and the triple fails. Give the short proof, intuitive example and correct dependency to the owner immediately after independent review, with approved manuscript-ready wording. This is a corollary unless a stronger independent contribution is established. A failure of a new inference need not affect GF-676. If the original theorem is affected, stop the affected release and report the precise issue.

### C2. Go beyond the finite corollary

- A single minimal failure of size $k+1$ for arbitrary fixed $k$ is the baseline. Seek uniform quantitative separation on every excluded tuple. Test whether the explicit two-dimensional omitted-box argument survives for a single sum of several powers. For multiple maps distinguish missing boxes at every length from long zero blocks on subsequences. Derive a quantitative box bound from a witnessed scalar defect without asserting an immediate exact rate at the same tolerance.
- Seek countably many prescribed failures, first disjoint triples of exponents escaping to infinity, then a computably locally finite family. For every fixed eligible finite tuple, track the late-stage uniformity of the Fourier exponent, derivative bounds, heights, localization, onset and prior density in GF-676 §8. Increasing the stage lengths cannot cure a degenerating exponent without an estimate. Check testability of eligibility with infinitely many forbidden supports and computable diagonal choices. A useful fallback is one infinite pattern with an explicit witness or a rigorous obstruction to the existing construction.
- Test whether an arbitrary fixed ordering from A preserves the eligible tuple law on the same measures. For mixed directions in the box argument control leading **vector** frequencies, near-pair errors and any localization constants. For the effective B3 array identify exactly what has to be uniform. Distinguish absolute normality, each fixed projected rate, and the genuinely multidimensional box rate. Do not let a growing dimension or tolerance enter unnoticed.
- Cross-check priority and terminology with normal-number preservers, joint normality, prescribed spectra and independence constructions. State what the result adds to the existing published Field paper. Keep original LS-82 and LS-85 algorithms frozen.

## D · The critical Fourier envelope

Read [GF-675](../notes/phase94/Fourier/Boundary/README.md), [the lower argument](../notes/phase94/Fourier/Lower/README.md), [the blind proposal](../reviews/phase94/A0-boundary-blind.md), [A3 repairs](../reviews/phase94/A3-recheck.md) and [the original objections](../reviews/phase94/A3-review.md). The broader blind construction needs its own adversarial audit. Do not cite it as a registered theorem. First decide whether the current expanded BaseRange claims need any correction. A possible improvement alone is not a release blocker.

1. Define for each range $\lambda_-(c,\epsilon)$ as the infimum over laws with $T(H)=O(e^{-c\sqrt{\log H}})$ of the essential infimum of the lower rate. Separate this from a statement about a single law. Distinguish an eventual bound with unit prefactor from big-O at the same $c$. Define the saturation threshold via an infimum, allowing infinity. Give separate definitions for a full limit and the lower rate. Check monotonicity, possible endpoints and continuity before assuming a sharp finite transition.
2. Reconstruct the compactly supported bump, truncation of product Fourier rows, leakage, earlier-stage convolution, normalization, weak convergence, support, singularity, absolute normality and spacing in the blind proposal. Demand explicit constants or a demonstrably feasible recursive choice for every scale. Test the candidate $\lambda_-\le\min(c^2\epsilon,I(\epsilon))$, failure for every $c<\sqrt{I(\epsilon)/\epsilon}$, small-$c$ asymptotic $\lambda_-/c^2\to\epsilon$ and large-$c$ limit. Review separately the claim of simultaneous zero lower rate for every tolerance for arbitrary subcritical envelopes. Record which of the four ranges each proof covers. Check all quantifiers over $c,\epsilon$ and the law.
3. Independently try a finite-degree variant. Place a positive normalized trigonometric bump concentrated in a narrow arc on about $\kappa N$ positions beginning after index zero. Keep $\kappa>\epsilon$ with room for the arc width, test concentration under the tilt, and compare the largest frequency $e^{(\lambda\kappa+o(1))N^2}$ with coefficient dilution $e^{-\lambda N+o(N)}$. Check early-stage spectral separation when the first occupied power is only one. Recover any verified gain over $5/(128\sqrt2)$ at $1/16$ before optimizing. Compare the real cost of the lower bound as the desired rate approaches $I$. In particular a sufficient constant for $I-\eta$ that diverges as $\eta\downarrow0$ does not prove finite saturation.
4. Seek a stronger estimate via multiscale blocking or coefficient cancellation and determine if it changes the permitted parameter range. Stop after one bounded pass without a new inequality. Produce proved inequalities and an explicit residual gap, not an inferred exact constant. Preserve the registered counterexample and global versus eventual distinctions.

## E · First failures beyond the leading term

Start with [GF-678 §§4–9](../notes/phase94/FirstFailure/README.md) and [D review](../reviews/phase94/D-review.md). Verify the fixed positive interval, star and extreme windows separately. The fixed interval has exponent $D_{\rm KL}(p+\epsilon\Vert p)$ and log correction $+\tfrac12\log N$. Star and extreme have exponent $I(\epsilon)$ with corrections zero and $-\log N$ respectively. Tightness in probability is not an almost-sure statement or a limiting distribution.

- Start under Lebesgue measure in natural order with a fixed rational interval and tolerance. Compute the exact normalized first moment for the hit count and the lattice defect from the strict threshold. Keep the shared sample at time zero. Identify its role in a mixture law and distinguish conditional calculations on finite cells from falsely assuming independent digits after conditioning on the real. Test convergent lattice subsequences before any full limit.
- Try a void-probability or factorial-moment proof with explicit control of multiple hits across bases. Account for shared powers, rational ratios, approximate frequency relations and clusters of three or more events. A second-moment estimate alone cannot prove Poisson convergence. Give either a complete subsequential law with constants, a rigorous departure from a proposed law, or the precise higher-order bound still needed. Repeat for star and extreme only if the first case earns the transfer.
- Explore whether the order-free index law admits analogous tight windows for regular or arbitrary orderings. Compare primes, progressions, power subsequences and lists deliberately sharing powers. Try to sharpen the probability of a prime first failure or identify the first residue bias. Do not confuse prime-restricted search with the identity of the unrestricted winner.
- Extend the exact finite calculator with recorded search list, trial rank, actual base magnitude, previous maximum, tolerance and precision, strict margin, censoring, bit lengths, source program and elapsed time. Use independent rational/integer checks and adversarial ties. Predeclare feasible horizons. Use explicit finite comparisons on unchanged sources only. Stop if simulation is the only support for an asymptotic claim.

## F · Two bounded continuations

### F1. Nonfair parity drivers

[GF-681](../notes/phase94/Coupled/README.md) establishes joint slope entropy for the common **digit** row under a two-sided conditional floor. Write the genuine inverse recurrence for a **parity** driver, starting with i.i.d. $p=1/4$ on the first parity row of the $(3,1),(5,1)$ pair. Label driver, other output, time direction, incoming state class, cosets, stationarity and quantifier order at every step. Re-derive which conditional floors survive a causal bijection. A past-only lower bound does not give the two-sided hypothesis.

Replicate the fair and common-digit cases. Test the multi-step carry correction in the inverse recurrence and try to recover $2r-O(1)$ or $2r-o(r)$ for actual cut limits. Investigate the opposite parity driver, a neighborhood of fairness and general floored laws only after the first decision. Explore a criterion for pairs of arithmetic transformations with a common driver. For $r\le10$ where feasible compute finite residue distributions with an auditable exact law and certified entropy enclosures. Reducing the state through division by two loses a bit, so justify Markov closure or track the extra precision. A finite slope collapse is a diagnostic. A counterexample requires an actual admissible process and a growing-precision argument. Stop on a proved obstruction or an explicit missing feedback estimate. Keep individual positive-integer Collatz orbits outside the conclusion.

### F2. Binary Champernowne

Use [GF-682](../notes/phase94/Binary/README.md) with [GF-673](../notes/phase93/Binary/README.md) and the GF-661 family definitions. Retain $p=0$, $Q<4P$, the early cyclic visit and actual active-tilt congruences on the **same** candidate. R1, R3 and R5 remain excluded. Attack the exact five-interval weighted score difference for R2/R4. Derive a period-wide congruence, noncancellation or sign restriction. Reproduce small-period controls, then extend only to test a stated invariant. Separate a congruence solution, a local tie, two globally active peaks, global minimization, uniqueness among irrational cuts and irrationality of the minimum. Stop if the only gain is a longer scan or a weighted alternating sum without global control. Preserve published Profile v2. Report any genuine correction privately at once.

## G · Periods and the classical obstruction

### G1. What does the period-regulator calculation actually buy?

Read [GF-679/680](../notes/phase94/Periods/README.md), [sources](../notes/phase94/Periods/Sources.md) and [GF-555](../notes/phase64/add2-curve-periods-astra.md). Independently verify normalization, real paths, finite-place terms and determinant against the primary literature including Kontsevich–Zagier, Scholl and Bruin. Distinguish a new theorem from an explicit specialization or an independent implementation. Refresh the exact OpenAI Family 382 and 387 dependencies, theorem locators, correction history, independent check status and scope. Treat unavailable or unrefereed inputs under the project evidence policy.

Begin at positive rank one. Isolate exactly what arithmetic relation would force or preclude rationality of $\Omega_E\mathrm{Reg}_E$. Check a non-torsion example with a proved basis or index and a comparison example. Seek a nontrivial conditional reduction or a verified instance from an existing theorem with hypotheses explicitly matched. Test whether known independence statements actually include the height expressions or merely the individual periods. Check the elementary alternative that at least one of the regulator and its period product must be transcendental when the regulator is nonzero. Do not confuse this with identifying which one. Field membership alone supplies no irrationality. Distinguish the unconditional Hamming inequality, the conditional BSD application and the additional assumptions behind digit bounds. Stop if the remaining input is exactly the target algebraic relation. Give a stand-alone publication verdict based on what survives.

### G2. Original numbers and cost

Apply B1 to a named finite set with sourced irrationality and effective approximation algorithms. Give explicit cost accounting for at least one example, such as √2 with rational isolating intervals, and one logarithm or π. Try a predetermined efficient order with a provable nontrivial bound on an unchanged source. Compare target-aware, family-aware and source-independent orders. Test whether effective irrationality measures make the base search primitive recursive. Separate uniform worst-case finite bounds, practical costs, lower rates and actual natural-order digit laws. A permutation encoding the real's program cannot settle its ordinary base-2 normality. Include GF-677's circularity and prefix counterexamples as controls. No inference from difficulty to normality or independence from any axiom system.

Keep initialized Pell, the old logarithm determinant approaches, the 4/11 plateau, Stoneham, π/e, prime-pool Fourier search, natural reciprocal-prime irrationality and continuing-prime covariance paused absent a documented new input overcoming their actual stop rules. A base that happens to be a prime is unrelated to reordering a prime concatenation.

## H · Reusable Lean verification

Read [Phase 94 formal scope](../notes/phase94/Formal/README.md), `NormalityChecker/Phase94FourierLower.lean` and `NormalityChecker/Phase94FourierRange.lean`. Agree names and ownership before editing. Prioritize as follows.

1. Prove an order-free oriented partner lemma, absolute-width bound, finite partner count and the conversion from a bound on smaller neighbours to the ordered near-pair total. Seek at least one substantive concrete estimate, not just a wrapper around a cardinality assumption. Aim to connect this to the finite variance and trial-index comparison. List every remaining analytic hypothesis.
2. Prove a constructive permutation scheduler with no duplicate outputs, surjectivity, deadlines and the relevant finite index bounds. Include collision and boundary cases. Distinguish executable search from a theorem assuming a sequence of successful bases. A natural second task is the transfer from a concentrated block to star failure including the zeroth observation.
3. If capacity permits prove C1's Laurent-support equivalence using finite-support integer combinations, or a typed alternate formalization of the critical block estimate. Clearly distinguish the combinatorial implication from the existence theorem for the chosen real.

Require clean builds, no placeholders or new axioms, exact theorem-to-paper map, public versus generated declarations, audit and independent kernel replays. Independent reviewers should read formal hypotheses and identify any implicit use of the result sought. A partial chain with precise interfaces is preferable to a theorem that assumes its substantive conclusion.

## I · Public evidence, editorial responsibilities and verification

### I1. Reconcile publication state first

The Phase 94 18-record count is a historical snapshot. After that snapshot the owner reported three publications. Signed-out checks found **20 distinct records** with the following downloaded paper hashes. Verify again before updating the current record. Preserve earlier version provenance, v1 links and historical receipts. Do not create release tags. Keep the tagged catalogue distinct from [additional preprints](data/public-preprints.toml). Reconcile pinned public URLs, titles, dates, displayed licenses and actual PDF hashes, and update active intake tests, counts and reader links through their authoritative sources.

| Edition | Version and public identifier | Expected SHA-256 |
|---|---|---|
| Field with Corollary C | [v1](https://www.alphaxiv.org/abs/2612.logarithm-subsums-normality-irrationality-exponent) | `f53f0cd6b2200c25ff815e7bf915d5f6635e207d9f31d9b6b997c6a85ffde1fd` |
| Collatz | [v1](https://www.alphaxiv.org/abs/2612.normal-parity-records-sparse-editing) | `0ea22c8aaabea0bb9e4c3dd771a9cd8e0d3c8f7053277fb89bb170158bc65f5d` |
| Profile | [same-ID v2](https://www.alphaxiv.org/abs/2612.signed-discrepancy-binary-champernowne) | `120fc335df5d49c93577f01ba37b2f0686f30c8044d770a8b0b1e14b5f66495e` |

If other records appear during the run, distinguish new, revised, pending by owner report, unavailable and mismatched. Never infer a private submission from public absence. No authenticated access or third-party communication. Keep historical platform checks as dated observations. Maintain a private decision log separate from the public ledger.

### I2. Manuscript decisions

The separate release-preparation session owns **BaseRange Expanded first and Typicality second**. Preserve both Phase 94 source editions and all prior releases. If that session has not started, still provide the two early mathematical decisions and clean insertions privately. Do not create competing release copies. Notify the owner of any correction affecting those or previously posted editions, distinguishing mandatory corrections from optional improvements. Keep private drafts, model logs, credentials, actor-specific forms, source notes and delivery paths out of Git.

- **BaseRange.** Give a short source-pinned assessment of D and its effect on the accepted weaker result. Do not hold sound publication indefinitely for an unknown optimal constant. Any substantive addition needs its own challenge and final copy review.
- **Typicality.** Deliver a proposed C1 corollary, proof and one example, plus reviewer verdict and integration instructions. If the paper is already out, recommend a later revision only where worthwhile.
- **New manuscript priority.** Assess and, if justified by A/B and the literature, produce a full private paper on first failures, computable orderings and the cost of finding atypical representations. Integrate GF-678 and accepted Phase 95 work. Distinguish leading index law from numerical magnitude, computability from feasible cost, and fluctuation windows from distributions. Include a dependency and overlap table against BaseRange and Typicality. No standalone packaging of an elementary corollary.
- **Other work.** Assess a coherent coupled-transducer sequel only if distinct results justify it. Assess periods on their actual contribution. Keep Field, Collatz and Profile as posted, Visits held, and Counts, Guarded, Images and standalone Corollary C archived. No automatic revisions.

For each justified new paper deliver private TeX, bibliography, reproducible script, independently challenged proof and objections ledger, primary-source and priority table, two-page guide, figures, public evidence pins, two clean byte-identical Hail builds, logs and SHA-256 manifest. Inspect PDF text, metadata, formulas, figures, links and rendered pages. Include a manual worksheet, proposed five-stage AI ratings and actual tool/model roles, draft announcement with URL allowance and an explicit decision per edition. No assumptions of rights, byline, license or owner approval. Provide a fresh private Phase 95 dashboard in HTML and text. Keep owner actions separate from mathematical progress.

### I3. Evidence and integration

Follow [AGENTS.md](../AGENTS.md), [registry](registry/SCHEMA.md), [benchmark rules](benchmarks/SCHEMA.md), [review instructions](../review/README.md) and [the Phase 94 inventory workflow](../notes/phase94/Integration/README.md). All four standing objectives remain active. Record evidence as `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input` or `Open` as appropriate. Finite checks certify only their stated inputs. Cross-model review is not independent human peer review. Screening is not peer review. Record external primary documents, versions, theorem scope and inaccessible comparisons. No unqualified priority claims.

- Register genuine results and method-specific barriers with permanent IDs, groups, quantifiers and justified dependencies. Update phase records, proof graph, chronology, research directions, constraints, surveys, atlas, benchmark pointers and hand-maintained counts. Preserve the 50 BC, 27 BF, 15 EOP and 28 OB entries. Use actual roster identities. No status changes based on a selected real, adversarial permutation, conditional input, finite fit or automated review.
- Maintain the readable digest with one accurate blurb of at most 280 Unicode characters per result. Fingerprint all 987 prior blurbs at dispatch and document any justified corrections. Keep the README inside the actual tested size contract. Check changed math on rendered GitHub Markdown and preserve live links. Avoid duplicating long registries.
- Produce one accessible generated figure comparing trial index, numerical base and representation cost on the same examples. Separate exact finite values, upper budgets and predicted asymptotic rates. Include a small illustration of the joint-failure patterns if helpful. Use the figure generator. Check both variants, labels, mobile widths, clipping and TeX.
- Supply deterministic exact scripts, independent checks, explicit controls and corruptions. Run each isolated with `python3 -I -B` and `python3 -I -B -O`. Verify identical reference streams, exit codes, log hashes and rejection of negative controls. Include tests for impossible orders and incomplete searches. Do not hide censored results, timeouts or inaccessible inputs.
- Create fresh inventory, old-record comparison, reviewer maps against current main and the Phase 94 receipt, and two byte-identical offline reader exports. Test narrow 320px, JS on/off, search, actual relative links, public proof pins and representative rendered pages. Keep the reviewer packet concise and give both incremental and cumulative assembly counts.

### I4. Hail closeout and receipt

Use the current isolated Linux environment on Hail, full history, tags, correct pinned dependencies and clean status. Repeat synchronization after any audit edit. Update runner and audit ranges, regenerate via the documented sources and run the project gates including

~~~sh
python3 scripts/lean_units.py sync
python3 scripts/lean_units.py check
lake build
lake env lean Audit.lean
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
python3 scripts/check_external_inputs.py --online
python3 scripts/figures/build.py
python3 scripts/figures/build.py --check
python3 scripts/portal.py build
python3 scripts/portal.py check --strict --require-blurbs
python3 scripts/reader_digest.py check --strict --on-disk
python3 scripts/site.py build --strict --out site
python3 scripts/site_acceptance.py site
python3 scripts/phase29_constraint_synthesis.py
python3 scripts/phase38_validate_inventory.py
~~~

Verify each external published clause against the citation before promotion. Run the new fingerprint check, inventory and maps in both modes, plus all package-specific verifiers. Do not disable checks, increase timeouts without a documented investigation or edit generated products directly. Commit integration, append `review/commits.tsv` through the correct pin, write `review/phases/95.html` and update the affected chapters while preserving snapshots. Run `python3 review/build.py --pdf` and `python3 review/build.py --check`. Commit reviewed snapshot S, check review freshness at S, set S to its full SHA, then run `python3 scripts/refresh_proof_sources.py apply . "$S" --write`. Inspect the allowed lock-only diff and commit as C. With the same S at a clean detached full-history checkout of C run

~~~sh
python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff
VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
~~~

Report actual counts, Node version and PATH, warnings, skips, exclusions, durations, failures and repairs, exact commands, clean state and log hashes. Repeat S/C and affected checks after substantive changes. Add only `reviews/phase95/Verification.md` as the receipt after success. Check the receipt-only diff and audit the complete outgoing history including intermediate objects, unmerged phases, private drafts, personal paths, secrets, release files and whitespace. Resolve contamination before any push. Push **only** `research/phase-95-representation-order` with the receipt. Confirm remote identity and pinned anonymous evidence. No force push, prior branch changes or new tags.

### I5. Integration recommendation and final report

Recheck main, live PR state, merge bases, equivalent trees, merge probes and Pages independently. Refresh the earlier proposed split at Phase 93 receipt `a871c08d0b1db12933536debbfd81c385c69e1a4`, followed by Phase 94 and the new incremental changes. Compare a smaller stack with one cumulative review using current state. Account for intervening merges and the receipt commit. Supply one private recommendation and ready-to-use PR packet with reading order, risks, scope, tests, rollback and Pages checks. No PR creation, modification, merge or deployment is authorized.

1. Start with the headline mathematical answer, best falsifier, and what is genuinely new. State the list and measure quantifiers, computability and runtime, any onset, and what a computable-order failure does and does not say about ordinary digits.
2. Give a short table of solved, conditional, blocked and open results. Include the first failed proof and repaired versions, key controls, chronology of changes, exact finite and Lean boundaries and each original constant's status. Answer the hidden-dependence and collective-information questions directly.
3. Report the reconciled public records, the two editorial decisions, new private paper candidates, owner actions and precise external changes. Never mark a private review PDF ready for upload.
4. Link the ledger, short digest, review, reader, maps and receipt. Include one short blurb per registered result, full dispatch/S/C/receipt SHAs and trees, verification counts, warnings, skips, remote and actual PR/Pages state. Close with at most three next questions ranked by mathematical value, cheapest decisive test and stopping condition. No Phase 96 launch.
