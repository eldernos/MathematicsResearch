# Phase 98 · Formal foundations and arithmetic synchronization

Research dispatch, 29 December 2026. This is an assignment for a future execution from the dispatch commit. Proposed extensions require independent proof or refutation. Our principal objective is to convert written arguments into precise, replayable theorems the owner can inspect without a research staff.

## Coordinator prompt

> Execute Phase 98 from the local commit containing docs/phase98-dispatch.md on research/phase-98-dispatch. Read AGENTS.md and the complete dispatch. Verify the pin and create or safely resume research/phase-98-formal-foundations. Run A–I. Prioritize discharging UpperTaperTestHypothesis, applying it to the actual rate theorems and formalizing GF-708. Commission fresh problem-only derivations of the quadratic extensions and independent checks of what every Lean statement proves. Audit the five active manuscripts, all 20 published records and the registry evidence labels. Keep the complexity investigation bounded. Report the first proof-closure and publication-risk decisions early. Maintain an incremental ledger. Finish with a clean full Hail verification at the exact final lock, a receipt-only commit, privacy audit and push of the verified Phase 98 research branch only. Private preparation only through Phase 100. No upload, submission, publisher login, contact, PR change, merge, release tag, deployment or Phase 99.

[Phase 97 results](../notes/phase97/Results.md) · [Verification](../reviews/phase97/Verification.md) · [Formal scope](../notes/phase97/Formal/README.md) · [Directions](research-directions.md) · [Objectives](research-objectives.md) · [Digest](digest/README.md)

## Decisions and priorities

1. Can the formal library prove the sharp upper test and therefore the full two-sided metric law, in the precise form used in the manuscripts, without importing an analytic hypothesis that the papers themselves undertake to prove?
2. Can the kernel verify the quadratic trace construction, the actual choice of integer base, and the resulting discrepancy? How much further can conjugate pairing and steering take us at and beyond the one-half threshold?
3. Which of our techniques analyze the digits of the original number in a fixed base? Which expose structure by varying the base, prove statements about ensembles or construct new numbers? Require one concrete attempted bridge and a falsifier for each advertised transfer.
4. For every major publication claim, can the owner locate its exact theorem and see what remains outside Lean? Which claims should be narrowed, held or corrected? What can a reader verify from a clean checkout?
5. Are any natural finite exceptional-base questions NP-complete or total search problems? Distinguish these formulations and seek efficient algorithms under the same assumptions. This is a secondary investigation.

Allocate effort approximately 50% to closing formal proof chains, 20% to independent reconstruction and literature, 20% to arithmetic synchronization, and 10% to private publication preparation and integration. These are priorities, not a reason to stop near completion. Keep the complexity comparison inside the bounded secondary budget. Redirect stalled exploratory work to formal proof closure. No target for discovery counts or number of declarations.

## Pins, baseline and custody

Verify Phase 97 dispatch `ab7ea7a007bdc2f157a0f92597a3821cef00c7a8`, reviewed S `3db6c4ce6cd0c908e758ceaee3885f66dc71b84a`, lock C `d8565dd4548cf274bdf4c66d1da45c4a33cafdb8` and receipt `35f0a26e83e52f8ecee339281fd2070e106a7316` (tree `0a7173f365c9d765b846635d66242c82a05f4775`). Check the receipt adds only `reviews/phase97/Verification.md`. Use the **later Phase 98 dispatch commit and tree** as the actual execution base. At drafting main was `c4cac31130434e490ffc1970884824e136cd8652`, merge base `75c0243a559623b3b23e68ced9c41fbc029798be`, main/receipt unique counts 2/336, 21 remote tag names. Resample actual refs, ancestry, PRs, tags versus peeled refs, worktrees, toolchain, warnings and publication state. Never reset an occupied worktree.

Baseline 1,015 registered statements, 380 barriers, 476 Lean modules in seven units and 8 inherited registry warnings. Measure the actual declaration manifest, build and test counts. The Phase 97 receipt separates the earlier 531-check run on matching code from final-lock checks after a scrub. Preserve that distinction. Phase 98 must run **the complete suite on its exact final lock**. Freeze old record, text, evidence, roster and public-version fingerprints at dispatch before writing.

Starting registry totals by status: 177 lean, 236 lean+paper, 579 paper and 23 computation. Of 49 new statements in Phases 93–97, 13 are lean+paper and 36 paper. Confirm against live data. These are counts of records, never a percentage of proof steps or assurance of manuscript coverage. The old [formalization snapshot](atlas/formalization-coverage.toml) explicitly has incomplete later coverage.

## Execution and review

Follow live T3 and AGENTS.md routing. Before multi-child waves or after a provider limit read the owner routing guide and run the prescribed usage check. Inspect orchestration capabilities before the first delegated task. Authorized to use disjoint prepared worktrees for builders, reviewers and rechecks. Prefer a different provider for independent challenge. Use Claude 5.6 when available for Claude assignments and never through Cursor. Preserve actual provider, version and scope. Respect access limits and refusals. No nested delegation, unrequested automations, polling loops or sleeps. Use completion notifications. On Hail use isolated exact Linux source trees for Lean, Linux verification and TeX. No WSL. Avoid competing writes to the same build artifacts.

I opens `notes/phase98/Results.md` immediately. Maintain a current short verdict above the dated log of integrations, failures and repairs. Start an assumption ledger with fields for printed claim, desired Lean type, old assumptions, new proof roots, remaining assumptions, first missing implication, reviewer verdict and replay pin. Private manuscript details stay in the private ledger. Only I owns common files, including registry, README, build units, generated files, site and review. Each builder owns a distinct notes area and agreed module paths. Coordinate explicit interfaces before parallel Lean work. Supply downstream workers a reachable integration pin. Never replace missing dependencies by temporary axioms in the accepted branch.

| Wave | Work in priority order |
|---|---|
| 1 | A0 statement audit and A1–A3 parallel analytic modules, C baseline trace formalization, D0/E0 blind arithmetic, F coverage baseline and G independent publication reconstructions. |
| 2 | A4 composition, B downstream conclusions, independent A–C signature challenge, D/E proposed arguments and controls, G article reviews and H bounded complexity. Return an early owner matrix. |
| 3 | After repairs, reconnect every dependent statement. Fresh mathematical and formal rechecks, publication dispositions, independent clean replay and I integration. |

**Problem-only assignments.** Give only the relevant prompt, applicable owner instructions and accessible Phase 97 or earlier inputs. Obtain a dated first pass before revealing candidates or working notes. A reviewer exposed to the proposals is an informed reviewer. Do not mislabel isolation.

- **A0.** From the actual Phase 95 upper-test definition and the Phase 94 and 95 paper proofs, design an independent Lean proof plan. Identify any mismatch between hypotheses and intended conclusions before inspecting builders' work.
- **D0.** For every real quadratic irrational, can a polynomial-time choice of one integer base give strictly more than one-half star discrepancy at each sufficiently large horizon? Allow polynomial bit length. Test whether the existing parity argument is a theorem obstruction or a method restriction.
- **E0.** Starting at GF-708 §3.1, find or obstruct a horizon-dependent integer-base construction concentrating a strictly larger fraction of observations than one half for √2 and the golden ratio. Separate circular and one-sided conclusions.
- **G0.** Independently reconstruct the exact intermediate description rate of GF-696 from the machine conventions and problem statement. Account for all competing outputs and horizons. Freeze the derivation before disclosing the proof or reviews.

> **Builder brief.** Verify the base and agreed interfaces. No shared edits, children, pushes, publication or account actions. Return a reachable commit with declarations, assumptions in plain language, proofs, failing alternatives, controls, exact commands, first unsupported implication and evidence scope. Do not transfer a conclusion between selectors, constants, frequencies, measures or computational models without a theorem.

> **Challenge brief.** First read only the intended assertion. Restate it in mathematical language. Then inspect the declaration, every definition on which its interpretation depends, hypotheses and transitive proof roots. Try vacuous cases, reversed inequalities, wrong quantifier order and weaker variants. Separate errors in a proof from mismatches between a valid theorem and the claimed one. Provide exact locators, severity and resolution tests. Recheck changes with the prior objections at the new pin.

## A · Lead Lean task — remove the single-base upper-test assumption

Read [the exact structure](../NormalityChecker/Phase95OrderIndex.lean#L2578), [GF-674 §§2–3](../notes/phase94/Fourier/Upper/README.md), [GF-684](../notes/phase95/Index/README.md), [the lower library](../NormalityChecker/Phase94FourierLower.lean) and [GF-694's formal scope](../notes/phase96/Formal/README.md). Use the repository's actual types, normalization of complex phases, shifted frequency, constant coefficient, L1 norm, discrepancy, Bernoulli rate and floors. Preserve the old transfer statements. Work in new Phase98 modules. Search the existing library and pinned Mathlib before reproducing results.

**Target.** Prove `NormalityChecker.Phase95Order.UpperTaperTestHypothesis ε lam lam'` from $0<\epsilon<1$ and $I(\epsilon)<\lambda'<\lambda$. At minimum prove it at every rational triple coerced to reals required by both existing callers. The caller supplies both exponents. The written proof's freedom to choose its own intermediate exponent does not change the target.

For fixed parameters choose one $\delta\in(0,1)$, positive integer K and onset independent of N, b, x and the measure. For all later N let $s=\lfloor\delta N\rfloor$, $r=N-s$, both positive. A single coefficient function on integer frequency rows of length r must work for **every** integer $b>K$ and every x. Prove in Lean the complete structure, including:

- H-U1. The retained polynomial is real and in $[0,1]$, and the sum of absolute coefficients is at most $(6K)^N$.
- H-U2. Whenever star discrepancy at horizon N is at most $\epsilon$, the polynomial is at most $\exp(-2\lambda N)$.
- H-U3. The zero vector coefficient is real and between $\exp(-\lambda' N)$ and one.

### A1. Continuous taper and strict parameters

Choose $0<p<1-\epsilon$ using the infimum with strict slack. Choose $\tau>p+\epsilon$ below one, a mean near p, and an internal exponent strictly below the supplied $\lambda'$. Leave enough room for rounding and the binomial prefactor. Choose $0<\sigma<\tau-p-\epsilon$ and $\delta$ so $N(p+\epsilon)\le r(\tau-\sigma)$. Choose leakage $\eta$ small enough after these choices. Show eventual positivity of retained and discarded lengths.

Construct a finite real trigonometric polynomial f with $0\le f\le1$, tiny leakage outside $[0,p)$, and mean in a safe neighborhood for $D(\tau\Vert\int f)<\lambda'$. Use either the inner trapezoid and Fejér convolution or the existing continuous periodic approximation machinery. An alternative is to approximate a continuous inner taper within h, take the real part, then shift by h and divide by $1+2h$. Prove leakage, coefficient and mean bounds after rescaling. The target asks for a degree bound, not a nonzero top harmonic. Validate the cut, endpoints and whole circle. Supply the constant term as an actual integral and bound each coefficient for f and $1-f$ by one, via orthogonality or another proved estimate.

### A2. Finite Bernoulli tail and leakage

For $k=\lceil\tau r\rceil$ express the test as the sum over success subsets of size at least k, multiplying the factors f or $1-f$. Prove nonnegativity and the full mass-one identity. All randomness here is auxiliary. The actual orbit is fixed. Prove that at passage, at least $\sigma r$ successes are outside the interval. Either use a finite Chernoff bound or charge each admissible pattern by $\eta^{\sigma r}$ and the total by $2^r\eta^{\sigma r}$. In the second route choose leakage to pay both the factor $2^r$ and the prescribed $\exp(-2\lambda N)$. Use integer powers if that simplifies Lean. Check ceiling and possible equality at the discrepancy threshold. No product independence among true orbit points.

### A3. Constant coefficient and tensor expansion

Prove the following in compatible interfaces, using separate builders if capacity permits.

- At common mean $p_0$ the all-zero row is the binomial tail. Keep one term at k. For $v=k/r$ eventually interior, prove the kth atom at parameter v is maximal by adjacent ratios or a comparable exact finite proof. Its mass is at least $1/(r+1)$. Transfer to $p_0$ via the exact likelihood ratio $\exp(-rD(v\Vert p_0))$. Pay $\log(r+1)$ with a strictly smaller intermediate exponent. Handle $k=r$ by an actual eventual threshold. Prove the upper bound one separately.
- Expand products on `Fin r → ℤ` through the exact `freqBox`, with `shiftedRadixFreq` and `retainedUpperPoly`. Sum over patterns before or after the finite Fourier expansion. Show the zero **vector** coefficient, not just an integral after evaluating b. Bound L1 by $2^r(2K+1)^r\le(6K)^N$. Check row collisions do not invalidate that bound. Keep the same coefficients across bases.

### A4. Assembly and exit test

Provide a single constructor of the original structure and a rational-triple theorem matching the caller literally. No new proposition wrapping the missing hypothesis, opaque witness predicate, extra type-class assumption or theorem on a different discrepancy convention counts as closure. Use a separately compiled consumer file to invoke the constructor at arbitrary admissible inputs and print types and axioms. Confirm no theorem in the chain depends on a user-supplied taper, undeclared entropy assertion, assumed binomial asymptotic or unrestricted oracle.

If closure stalls, split off the minimal analytic or finite missing lemma, prove all unaffected links, send the owner an explicit failed proof obligation and give another builder a different route. Keep the existing conditional transfer. A blocked statement is not verified. Do not spend the run accumulating unrelated finite lemmas.

## B · Complete the downstream statements and provide a reproducibility entry point

1. Apply A to [the two-sided order theorem](../NormalityChecker/Phase95OrderIndex.lean#L2982) and [the two-sided description theorem](../NormalityChecker/Phase96DescriptionCost.lean#L1559). Preserve the actual probability, Fourier, admissibility, injection and machine premises. Produce new declarations requiring no `htaper`. Check the order theorem's list is fixed before taking almost every point. Check the timed cost theorem's literal-copy and eventual clock premises and which conclusion is simultaneous in the clock. Instantiate a literal machine only at its supported scope.
2. Specialize to natural order $b_j=j+1$ for $j\ge1$. Prove the actual conversion from first failing indices to the four contiguous range definitions, including infinity and the first base. Establish the Lebesgue specialization, including the correct probability restriction, and the polynomial-decay corollary if absent. Distinguish the fixed-tolerance theorem from shrinking tolerances, parametric entropy formulas, computable witnesses and singular counterexamples. List exactly which portions of GF-663, GF-674, GF-684, GF-694 and the active papers can change status.
3. Have a fresh reviewer independently translate the printed claims and Lean types, including underlying definitions and quantifiers. Test an empty or non-probability domain, constant or invalid list, noncanonical initial index, star versus extreme, failing at N versus some later M, and omitted clock charge. Verify the same x, list, measure, pointwise set and parameter order. Preserve non-claims on Turing-machine existence and runtime unless independently formalized.
4. Produce a small owner-facing replay entry point using existing project build units and pinned dependencies. Give copyable Hail commands from clean checkout to compile the consumer, display `#check` and `#print axioms` for representative headline statements, replay the relevant modules with `leanchecker` and run the dependency audit. Include exact expected declarations, a readable mathematical translation, scope of each test, and failure behavior. Demonstrate that a missing or renamed theorem and an unauthorized axiom are detected in isolated negative fixtures. No unsafe proof stubs in the accepted tree.

## C · Second Lean track — the original quadratic trace theorem

Start at [GF-708 §§1–2](../notes/phase97/NativeSearch/README.md), [F recheck](../reviews/phase97/F-recheck.md) and the actual discrepancy definitions. Deliver an end-to-end theorem on at least one concrete quadratic source if mathematically attainable. Keep the general case as the primary objective. Independent work on C must not wait for A.

- For integer $A>0$ with Ax an algebraic integer in a real quadratic field and fixed positive norm-one unit $u>1$, define the integer trace recurrence $T_0=2$, $T_1=u+u^{-1}$, $T_{k+1}=T_1T_k-T_{k-1}$. Prove integrality, the identity at each k and unbounded growth. Account for both roots, nonmonic x and the necessary factor A. Separate the existence of a suitable unit, affirmative conditional theorem given unit data, and a genuinely unconditional theorem for every real quadratic irrational. A missing unit-existence theorem must be recorded.
- Formalize the odd-index conjugate pairing and binomial error with the correct sign and all constants, including the last odd sample. Prove the threshold is reached by an explicit terminating choice, $b=A T_k$ is a valid base, and all odd observations lie on the same side of zero. Convert the count into the actual star and extreme inequalities, paying the zeroth observation and parity of N. Verify the limit for fixed tolerances below one half. Do not identify a shrinking interval with a fixed limiting digit law.
- An elementary entry route uses the positive integer sequences $\mathrm{Tr}(u^n)$ and $\mathrm{Tr}(Axu^n)$ with verified initial data and recurrences. For √2 use $u=3+2\sqrt2$, for φ use $u=\varphi^2$. Close those initial data and conjugacy identities in Lean rather than postulating them. A field-general theorem can use this interface while the concrete cases are unconditional.
- Keep the height-capped $b\le2^N$ surrogate in a separate theorem for monic inputs. Prove the sharp scope of the verifier comparisons, including strict $>3/8$ surrogate versus true $>1/2$. Check the two N=100 values by independent arithmetic. Confirm what the GF-697 finite schedule proves versus the remaining Turing-machine complexity argument. Prove a concrete bit-length estimate or finite iteration bound if resources permit.
- Require a separate reviewer to identify any formal premise that already contains the desired orbit concentration. A certificate for one horizon is distinct from a theorem about every sufficiently large N. Test a negative root, nonmonic scaling, norm sign changes and a deliberate missing central term.

## D · Strictly above one half for all real quadratic irrationals

First obtain D0. Then examine the following proposed extension without committing the private note. Work with a fixed real quadratic irrational x, conjugate $\bar x$, fixed integer $A>0$ as in C, $s=\mathrm{sign}(x-\bar x)$ and norm-one unit $u>1$. The candidate output requires $O_x(N\log N)$ bits, with no promise $b\le2^N$.

### D1. Quantitative steering lemma

For each fixed quadratic irrational $\alpha$ and fixed degree $d=2$ or 4, find $1\le q\le\mathrm{poly}_\alpha(N)$ with $0<\{\alpha q^d\}<1/(cN)$, for the required fixed constants c. Prove a termination bound by an independent method, then compare with the candidate.

Use the elementary quadratic lower bound $\|m\alpha\|\ge1/(Cm)$ from the integral minimal polynomial, including the nearest integer and conjugate-distance constant. Test a triangular tent of width $w=1/(cN)$, mean $r=w/2$, absolute coefficient sum one and Fourier tail beyond $K=\lceil8/r^2\rceil$ below $r/4$. For each mode through K, test normalized exponential sums bounded by $r/4$ via finite differencing. Candidate parameters are $v_d=r/4$, $H_j=\lceil4/v_j^2\rceil$, $v_{j-1}=v_j^2/8$ down to $j=2$, and $M\ge\max(\max H_j,Cd!K\prod H_j/v_1)$. Recheck the Cauchy inequality $|S_j|^2\le2/H_j+4\max |S_{j-1}|$ on arbitrary subintervals normalized by M, nonzero final linear coefficients and rounding. Require positive tent average and exact quadratic comparisons, including sign and real embeddings. State bit operations as well as search count. A polynomial with a huge degree is not practical by definition. Test a sharper bound or direct Pell choice only after the implication is secure.

### D2. One steered even sample

Apply D1 with $\alpha=2s A^2x$, $d=2$ and $w=1/(16N)$. Take $z=u^k$, $b=Aq(z+z^{-1})$ and choose k with $|x-\bar x|(2Aq)^N/z<1/(16N)$. Check every integer and sign in the trace pairing. Time 2 retains the nonzero middle term $2A^2 q^2 x$; force it to the same edge as the odd times. Test for every $N\ge3$

~~~math
D_N^\star(x;b)\ge\frac{\lfloor N/2\rfloor+1}{N}-\frac{1}{8N}>\frac12.
~~~

Check negative conjugate direction by terminal complements and all short N. If accepted, compose with GF-697 for one efficient permutation at the exact threshold, with the actual output and inverse bounds. Prove only the strict horizon-dependent margin stated. This does not automatically give any fixed tolerance above one half. Formal priority: certify the finite counting and middle-term identities and connect them to C. Mark D1 as an external paper step unless actually proved in Lean.

## E · Mixed norms and maximal concentration

Obtain E0 before disclosure. The example in GF-708 §3.1 is a starting point. The proposed step is to move the second frequency with the horizon. Require a challenger independent of D's author. No claim of generality beyond the verified field hypotheses.

1. Assume a unit $u>1$ of norm minus one. Let k be odd, $z=u^k$, m even and $m\ge N$. Put $f(Z)=Z-Z^{-1}+Z^m+Z^{-m}$ and $b=Aq f(z)$. Prove b is an integer base via the two traces. Write $f(Z)^i=\sum_t c_t Z^t$. Verify $c_{-t}=(-1)^t c_t$ and for $1\le i<N$ the circle error from $(Aq)^i c_0 x$ is at most $|x-\bar x|(4Aq)^N/z$. Sign changes are allowed. No implication of one-sided clustering.
2. Prove that $i<m$ rules out any cancellation between unequal total small and large frequencies. Derive for even $i=2s$

~~~math
[Z^0]f(Z)^{2s}=\binom{2s}{s}\sum_{j=0}^s(-1)^j\binom{s}{j}^2
=\binom{2s}{s}[v^s]\, (1-v^2)^s .
~~~

Show odd powers have zero constant term, the coefficient vanishes exactly off multiples of four through the relevant horizon, and time 4 leaves $-12$. Test m below the safe cut, odd m, even k and the difference between norm-one and norm-minus-one units. Formalize the finite Laurent identity or a sufficient symmetric pairing interface after C if available.

3. For $q=1$, $m$ the least even integer at least N, choose k so the bound is below $1/(32N)$. Check that the $N-\lceil N/4\rceil$ clustered samples give extreme discrepancy at least $3/4-O(1/N)$ with $O_x(N^2)$ output bits. For $N\ge5$ try D1 with $\alpha=-12A^4x$, $d=4$, $w=1/(32N)$ and recompute k. Charge the whole circular arc of length $1/(8N)$ and prove or refute

~~~math
D_N(x;b)\ge\frac{N-\lceil N/4\rceil+1}{N}-\frac{1}{8N}
\ge \frac34+\frac{1}{8N}.
~~~

Check all four horizon residue classes, multiplier, bit complexity, binary schedule and persistence. The proposed output length is $O_x(N^2\log N)$. Do not claim the same result for star, under the height cap $2^N$, or for every quadratic field. Reconstruct the 16 mixed, 18 one-sided and two surrogate finite examples by independent exact arithmetic. Include actual orbit floors, one-sided tests and a check without the trace formula.

4. **Bounded stretch.** Ask for a structural criterion for horizon-uniform vanishing density beyond three quarters. Test a specified multi-frequency or multivariate Laurent family and its conjugation constraints before proposing $7/8$, $15/16$ or convergence to one. Require bounds on degree, height, output length, evaluation cost and the fraction of controlled indices. Test lower bounds on *actual* residual size separately from formal nonvanishing. Compare at least one field without a norm-minus-one unit and one higher-degree Pisot example if a concrete mechanism survives. A single simultaneous rational approximation without control of its last orbit sample is insufficient. Stop if only isolated extra hits or unbounded output costs survive.

### Common D/E classification and bridge

Deliver a chart by field, unit, orbit direction, time set, tolerance, discrepancy convention, horizon range, size of base in bits, bit complexity, number of candidates and evidence. State explicitly when the base is allowed to depend on N. Distinguish exposure of a changing representation from a fixed-base digit-density theorem. Do not resurrect paused Pell, Stoneham, 4/11, π/e, prime-order or isolated logarithm-head searches. Give a one-page comparison with the fixed-base [Phase 88 theorem](../notes/phase88/Radices/SharedFibre.md). Test whether the new trace data impose a verifiable necessary condition on a fixed-base orbit, or quantify the exact missing relation. Finding a bad base only constrains an upper range; proving diverging lower passing ranges at every fixed tolerance would require new information. Reject any inference that replaces one fixed base by a sequence.

## F · Evidence integrity, public record and active manuscript audit

This is a core deliverable. Reconcile actual Lean types and claims rather than inferring coverage from links. Begin from [the schema](registry/SCHEMA.md), [GF-703–711 module scope](../notes/phase97/Formal/README.md), [formal replay](../notes/phase97/Formal/Replay.md), the live manifest and the private register. Preserve all original editions. Never put private source excerpts, unposted manuscript titles beyond approved public status, personal paths, or reviewer correspondence in public Git.

### F1. Registry and evidence labels

- Recompute statuses and phase listings from source and record hashes. Resolve the 177 lean entries to actual declarations and check the principal signatures and axiom scopes by risk. Triage **all 236 lean+paper** records for exact remaining deductions, starting with the 13 from Phases 93–97. Validate the current count of paper entries carrying supporting Lean references. Audit all recent results and all entries used by the active or posted papers at statement level. Flag missing, mismatched and stale declarations. Preserve an honest queue of items that received only structural checks.
- Enforce the existing meaning of lean+paper, a kernel-verified core with a **short written deduction**. If the missing work includes an infinite selection, delicate analytic estimate, new asymptotic law or complexity reduction, spell it out and decide whether the registered claim warrants paper status or separately scoped records. No assumption that a single helper proves the main claim. Keep useful supporting Lean references. Never inflate coverage by relabeling, selective splitting, removing counterclaims or counting replays as mathematical results.
- Use two independent readers for disputed promotions and changes of scope. Preserve permanent IDs, old receipts and historical attribution. Record old and proposed status, exact theorem, justification, revision, impact on downstream statements, reviewer and final decision. Apply supported corrections through authoritative sources with documented intentional fingerprint changes. If evidence is incomplete flag the status as requiring review rather than claiming it is audited. Do not relax mechanical controls or silently edit history.
- Build a reproducible coverage report with machine-checkable locators for public results and a separate private publication overlay. Check missing hypothesis, wrong source revision, missing declaration, misleading finite-only entry and accidental conditional-to-unconditional promotion as negative controls. Publish counts by statement status, not an invented percentage of mathematical proof.

### F2. Five drafts and 20 prior public records

Use the private Phase 97 ledger of **47 scoped claims**, 18 issue rows and seven review priorities, including the three mathematical wording changes. These are starting counts. Add any missing principal assertion or later proposed extension separately. Inspect the exact frozen text and copy differences, recording hash and location. Do not assume GF-703 through GF-711 automatically apply to an earlier manuscript.

For every active row record the exact mathematical proposition in ordinary language; definitions, constants, quantifier order and exceptional set; whether it is finite, asymptotic, effective or efficient; theorem path and printout; every real premise left over; every imported theorem and its status; review decision, owner-readable test and first unproved link. For every public record identify the live posted version and its earlier revisions, printed claims of formal verification, headline statement and actual evidence. Deep-read statements with the largest claims or gaps first, then all headline statements as capacity permits. Identify exactly which were checked. Do not claim full verification of all PDFs from checksum agreement. If a material public error is found, immediately give the owner a private impact memo and the minimum correction, without posting anything.

Classify each item independently on two axes: mathematical validity at its stated premises, and extent of formalization. Distinguish exact end-to-end theorem, conditional theorem with named input, partial formal support with substantive paper gaps, paper only, finite certificate only and unassessed. A paper proof can be correct while not meeting the owner's release standard. Each unresolved headline needs a recommended action: formalize, narrow, obtain qualified human review, or hold. Never count an AI referee as a human one.

## G · Fresh mathematical reconstruction, literature and teach-back

Independent of the Lean builders, carry out the Phase 97 private review plan. Use written first passes, strongest falsifiers and stated dependency boundaries. Every review needs an exact source pin and a separate record of what a human author must understand. Separate paper reconstruction, coverage audit and editorial checking.

1. **OrderCost.** G0 reconstructs [GF-696 §4](../notes/phase96/Resources/README.md) from definitions, including every competing capped or long output, stride interference, truncation, future horizons, effective sums and decoder overhead. Distinguish GF-695's full-rate point, GF-696's intermediate point, [GF-703](../notes/phase97/ThreeRates/README.md) and [GF-704](../notes/phase97/Depth/README.md). Audit the original selectors before considering any later extension. The output cap is a bit length. Full prefix-complexity rate is weaker than bounded prefix-free deficiency. Do not promote a probability-one result to an algorithm.
2. **OrderCost complexity and scope.** Independently reconstruct [GF-697 §§4–7](../notes/phase96/BinarySearch/README.md) with the original grid criterion, then compare the robust [GF-705](../notes/phase97/Complexity/README.md) proof. Check binary rank and inverse, unary horizon, worst-case bit cost, crossover hypotheses and pre-onset exceptions. Verify the precise lower-order moment inputs from the overlap ledger. Recommend one coherent paper versus separately supported parts, with proof dependencies explicit.
3. **Fluctuations.** Re-derive [GF-700](../notes/phase96/Fluctuations/README.md) at arbitrarily small positive Fourier exponent, single shared shift, deletion, late persistence, rare-event relative error and the fourth centered moment. Independently test [GF-707](../notes/phase97/Fluctuations/README.md) including the adaptive triangular hats, residual ambiguity and early stopping. The earlier overlay predates this result. Preserve the polynomial case if the extension fails. Distinguish instantaneous, persistent, star, extreme, fixed-interval, order and prime inputs. Document any dependence on PNT or progressions.
4. **Typicality.** Reconstruct [GF-676](../notes/phase94/Typicality/Selection.md), including the five near-pair terms, localization margins, effective nested choice and forced constraints, and [GF-687](../notes/phase95/Hidden/README.md) projection and minimal exclusions. Verify the pair-versus-triple box example. Keep the countable, vector and ordering extensions in GF-688 separate. Check TY-1 through TY-3 at the actual working-copy hashes.
5. **BaseRange.** In addition to A and B, independently reconstruct the singular boundary example in [GF-675](../notes/phase94/Fourier/Boundary/README.md), including coefficient bounds, weak-limit passage and exact limsup scope. Compare GF-689 and GF-699 to the printed quantifiers. Verify the source of each Figure 13 example and Figure 14 label. Separate lower rate, exact rate and open fixed-constant saturation.
6. **Coupled sequel.** Check the actual two-sided conditional floor versus a past-only law, marked drift reset, carry information, invariant restrictions and subgroup exclusions through [GF-701](../notes/phase96/Coupled/README.md). Re-derive the biased $3/256$ example and check the chapter cross-references. Keep GF-709 separate, especially the almost-everywhere intercept versus prescribed zero. Nothing about individual integer Collatz orbits.
7. **Source and permissions record.** Compare actual primary texts and versions for each claimed improvement. Start from the source lists and DOI links in the private handoff and [prior-art notes](../notes/phase97/PriorArt/README.md). Record statement locators, access gaps, preprint versus published differences, priority alternatives, shared text, figure provenance and factual AI roles. Check the previously flagged public license-label discrepancy by signed-out reads and preserve both observations. No inference of authorization from an observed label. No authenticated access or third-party contact. Record human review only if actually supplied.

For each paper produce a short owner guide explaining the principal theorem, one worked example, the hardest proof step, what Lean checks, what it assumes, the most credible remaining objection and an accurate sentence the owner can use to describe it. Provide precise questions for a future human specialist, unsent. If no new proof or relevant formalization appears, keep critical Fourier saturation, coupled generalization, binary Champernowne tie searches and all unrelated extensions consolidated for this phase.

## H · Bounded complexity classification

Read [GF-705 and BA-376](../notes/phase97/Complexity/README.md), [the plain guide](../notes/phase97/Complexity/PlainExplainer.md), [GF-697](../notes/phase96/BinarySearch/README.md) and the earlier primary literature. This is a correctness and classification assignment, not a general P versus NP campaign. Test efficient algorithms and lower-bound claims against the same computational model.

- Separate: checking a proposed base; existence at unary N only; bounded prefix completion with N unary and prefix as variable data; finding any witness; finding the least witness; total search with a justified finite fallback; and an infinite fixed-base normality assertion. State padding, precision, fixed versus input real, approximation algorithm, runtime measure and witnessing gap. Correct any statement conflating the exact discrepancy with the finite surrogate.
- Audit the two-threshold proof: $2\le b\le2^N$, precision $N(N-1)+5$, extreme circular error $\le1/16$, computed $>3/8$, true $>5/16$. Verify the prefix decision, at most $N+2$ queries, list compiler, inverse and quantifiers on infinitely-often availability versus eventual totality. No unconditional lower bound or finite-horizon benchmark follows from the typical rate. Distinguish a no-hit answer from a total-relation dummy.
- Reconcile [Mahaney's sparse-set obstruction](https://arxiv.org/abs/1610.05825) for the tally projection under polynomial many-one reductions, and [Megiddo–Papadimitriou](https://theory.stanford.edu/~megiddo/pdf/papadimX.pdf) for search reductions. Explain why TFNP existence can be trivial and a variable prefix can change difficulty. Use a control where an easy unconditional witness coexists with difficult constrained completions. No unsupported NP-hardness, no equivalence to solving ordinary normality and no claim that P ≠ NP implies exponential time.
- One bounded new attempt: a polynomial-time solver for a nontrivial restricted prefix range, or an explicit reduction for the actual variable-prefix language using only its arithmetic predicate. If studying an engineered real or native quadratic family, separate that statement from fixed π. No arbitrary Boolean payload in the predicate, advice, promised answer or target algorithm. GF-708 supplies easy examples for the unrestricted task, not a prefix-completion solver. Stop when the reduction requires the answer in advance, changes the problem, or repeats exponential enumeration. Deliver the model table even on failure.

## I · Integration, private preparation and final Hail evidence

### I1. Publication remains deferred

The owner has no independent mathematical staff. The priority is reproducible end-to-end verification to the extent possible, with explicit limits. No earlier immediate-release prompt is active. No public posting, platform login, messaging, submission, tag or launch of another session. Keep every existing delivery and historical receipt untouched. Use a fresh dated private Phase 98 directory outside Git. Follow the private handoff and actual latest owner decisions. Preserve original and corrected files separately with SHA-256 bindings. Check working copies and proposed wording changes against mathematical proof locators. Private Hail rendering is authorized for checking changes. Rehearsal is not release clearance.

Required private deliverables: updated register, per-theorem assumption and coverage ledger, prior-publication audit, issue map with all 18 baseline rows plus discoveries, independent reconstruction reports, scope and priority comparisons, working-copy diffs, author teach-back sheets, replay instructions, overlap matrix, decision dashboard and a concrete Phase 99 backlog. Every item must point to a durable source and actual reviewed revision. Mark unreviewed claims explicitly. Do not imply passed checks of a paper that was not rebuilt. Prioritize end-to-end results over the number of papers.

**Phase 99 plan only:** join remaining theorem chains into exact printed claims, narrow or defer unsupported results, independently read every proposed master statement and rehearse private builds. **Phase 100 plan only:** freeze exact sources, proofs and final replay together with an owner-readable evidence packet. **After Phase 100 only:** separate owner-initiated publication dispatch, even if all candidates are ready sooner. Approval is per edition. End-to-end Lean and statement equivalence is the preferred assurance. If a substantive gap remains without qualified human review, recommend a narrower supported edition or hold. No automatic submission.

### I2. Public record

Follow [AGENTS.md](../AGENTS.md), [registry and evidence rules](registry/SCHEMA.md), [benchmarks](benchmarks/SCHEMA.md), [review instructions](../review/README.md) and [Phase 97 comparison workflow](../notes/phase97/Integration/README.md). Use `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input` and `Open` precisely. Finite computations certify only stated finite facts. Cross-model review and kernel replay are not independent human peer review. Screening is not peer review.

- Register only genuine theorems, supported upgrades and scoped barriers, preserving identifiers, groups, typed relations and correct dependencies. Maintain the four standing objectives, phase record and all 50 BC, 27 BF, 15 EOP and 28 OB identities. No benchmark changes from a changing radix, selected witness, group average, conditional input, opinion or finite computation. Identify original-number versus auxiliary results in the title and blurb.
- Update directions, counts, chronology, proof graph, constraints, barriers, atlas and front-page survey. Respect the README size limit and verify rendered formulas and links. Regenerate the short digest and full reference; every new result gets a blurb of at most 280 Unicode characters. Compare all 1,015 prior fingerprints. Document justified evidence corrections using a separate change ledger. Historical records must remain reproducible. Distinguish public releases from working branches and dates.
- Provide a compact public evidence view explaining the strongest newly closed theorem with a concrete proof link, the actual premises and a remaining open step. If a figure helps, use the figure generator. Distinguish true and surrogate discrepancy, samples, base bits and time, one-sided and circular bounds. Check both themes and actual narrow rendering.
- Provide independent exact checkers and controls for consequential computations. Run in isolated scratch with `python3 -I -B` and `python3 -I -B -O`. Compare output bytes, exit codes, log hashes and negative controls. Preserve the evidence boundary even when a complete finite range is certified. Run inventory and immutable reviewer maps at both live main and Phase 97 receipt comparisons. Repeat two clean offline reader exports and compare bytes. Inspect actual proof links and search, 320px with and without JS and representative pinned destinations. Never put private material into public history.

### I3. Lean and final-lock gate

Use isolated full-history Hail checkouts. Confirm actual Lean toolchain, Mathlib revision, Lake units, Node PATH, Python, release tags and dependencies. Audit only standard axioms `propext`, `Classical.choice` and `Quot.sound` or a subset. No `sorry`, `admit`, unapproved axioms, unsafe proof bypass, unchecked prebuilt replacements or hidden oracle. Run warnings as errors on new modules, standalone kernel replays, axiom checks and a fresh consumer file importing only committed sources. Report named public, indexed and generated counts separately. A build success is separate from the independent statement verdict.

Update actual phase ranges in the runner, audits and tests. Run sync again after changing Audit.lean; never edit generated files directly. Run the project gates including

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

Compare actual published source clauses before changing status. Document inaccessible sources. Do not disable tests or silently change timeouts. Complete deterministic replay and evidence checks. Audit private files, author paths, secrets, credits and whitespace across all outgoing intermediate commits **before final pinning**. Commit integration, append `review/commits.tsv` through the documented pin, prepare `review/phases/98.html` and update affected chapters. Preserve earlier snapshots. Run `python3 review/build.py --pdf` and `python3 review/build.py --check`. Commit reviewed sources as S; check review freshness there. With S its full SHA run `python3 scripts/refresh_proof_sources.py apply . "$S" --write`. Inspect the permitted five-file lock delta or document a verified workflow change. Commit lock only as C.

On **the final exact C** in a clean detached Hail checkout with full history and S set run

~~~sh
python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff
VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
~~~

Record tool versions, checks, log hashes, timings, warnings, skipped tests, optional exclusions, failures and repairs, clean before/after status and independent replay pins. If anything in the verified history or source changes, including a privacy scrub or changed proof pin, refresh S/C and rerun the full final-lock gate. No equivalence substitution. Do not count an unexecuted job as passed. After success add only `reviews/phase98/Verification.md` as receipt, verify the one-file diff, rescan cumulative and incremental history, and push only `research/phase-98-formal-foundations` with receipt. Never force push, rewrite past phases or change release tags. Confirm remote identity and representative pinned evidence.

### I4. Integration decision and mandatory final answer

Refresh main, existing PRs and live Pages separately. Reconcile intervening merges, squash histories and actual merge bases. Run read-only merge probes, compare trees and prepare a private review packet with proof-reading order, risks, actual test scope, rollback and Pages checks. Refresh the previous stack options with actual unmerged changes. No PR actions, merge or deployment are authorized.

1. **First answer the owner's verification question.** Which headline claims can now be independently replayed end to end? Name the exact theorem, proof pin and remaining premises. Give a before/after coverage matrix for each draft and each audited public edition. State what was only structurally checked. Provide the shortest genuine verification procedure and a one-paragraph interpretation of the output.
2. Report A's upper-test verdict, each B consequence, GF-708 and the two proposed improvements. Give exact thresholds, bit caps, horizon quantifiers, measure and time conventions. Identify the strongest failed simplification and the missing bridge to fixed bases. Explain the bounded complexity verdict without suggesting a P versus NP resolution.
3. Link the evidence change log, exact proof and audit sources, printed-claim ledger, private review index, ledger, digest, running review, reader and reviewer maps. Include one blurb per new result, Lean versus paper versus finite boundaries and original-number impact. State each draft's hold, narrow, formalize or review action, and any public risk requiring owner attention.
4. Include dispatch/S/C/receipt SHAs and trees, actual Hail commands and counts, warnings and skips, privacy, remote, PR/Pages facts and external actions. Preserve publication deferral. End with at most three ranked Phase 99 closure tasks and their decisive acceptance tests. Do not launch Phase 99.
