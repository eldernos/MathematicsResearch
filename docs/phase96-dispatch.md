# Phase 96 · The information cost of exceptional representations

Research dispatch, 28 December 2026. This is an assignment for a future run. Every extension proposed here requires proof or refutation. Preserve the evidence boundary between this dispatch, the private candidate arguments and the registered results through Phase 95.

## Coordinator prompt

> Execute Phase 96 from the commit containing docs/phase96-dispatch.md on research/phase-96-dispatch. Read AGENTS.md and this complete brief. Verify the pin, then create or safely resume research/phase-96-information-cost. Run A–I with problem-only derivations, independent challenges, disjoint worktrees, early owner decisions and full Hail closeout. Lead with the cost of naming any failing base, the time versus description separation and the binary polynomial-time question. Test the distributional transfer in E independently of those. Maintain an incremental results ledger. Keep all editorial work private and coordinate the separate BaseRange and Typicality release session without overwriting its files. Push only the verified Phase 96 research branch after its receipt. No submissions, account activity, third-party contact, PR actions, merges, deployments, tag changes or Phase 97.

[Phase 95 results](../notes/phase95/Results.md) · [Verification](../reviews/phase95/Verification.md) · [Prior brief](phase95-dispatch.md) · [Research objectives](research-objectives.md) · [Directions](research-directions.md) · [Reader digest](digest/README.md)

## Questions to decide

1. How many bits are required to specify **any** base at which a real fails a discrepancy test? How much extra computation is needed if the answer must have a short description? Distinguish the cost of naming a base, finding one uniformly, and certifying that it works.
2. Can one computable transcendental real have constant unrestricted description cost and full typical linear cost under every primitive-recursive time limit? Can one classify the separation for weaker resource classes or exhibit intermediate behavior?
3. For a rapidly computable real, can an algorithm given a **binary** trial index expose an atypical representation sufficiently early? Which parts of that problem concern finding outputs, and which concern organizing them as a permutation?
4. Can the fluctuation and prime-winner laws survive a change of sampling measure? At fixed tolerance is there a finite critical Fourier constant beyond which the exact leading law is forced?
5. Can the coupled parity results be organized into a structural theorem on arithmetic transformations? Do the remaining binary profile obstructions admit a whole-family exclusion? Which conclusions are actually available on unmodified classical constants?

A–C are the lead programme. D and E own separate Fourier questions. F and G are bounded continuations. H supplies reusable formal verification. I owns integration, public provenance and the private editorial decisions. A negative or qualified result is useful when it pinpoints the missing information. Do not measure success by a count of declarations or fixed-base benchmark changes.

## Start, responsibilities and independent review

Verify Phase 95 dispatch `a8d0fbcaef1298664b1b450fdec321ce885a53d5`, S `6778c57b03b0bfe8b1ca5f35de31b0a6278be28e`, C `935260a174b7fea5488c3b09f8e253cdaaa763ac`, and receipt `05d256be909cf3089cf84c827a5b905072cbd24a` with tree `7937bb2901cafdbe7c6d98580527c28abd4f08a2`. Receipt adds only `reviews/phase95/Verification.md`. Record the **later Phase 96 dispatch commit and tree** as the execution base. At drafting, main was `c4cac31130434e490ffc1970884824e136cd8652`, merge base `75c0243a559623b3b23e68ced9c41fbc029798be`, unique commits 2/264 and 21 remote tag names. Refresh actual refs, tag names versus peeled refs, worktrees, PRs, publication inventory, toolchain, warning list and release status. Never reset an occupied checkout.

Baseline 997 results, 371 barriers, 472 modules in seven units, 7,010 indexed statements, 527 full passes, 1,184 standalone tests without skips, eight inherited portal warnings. Capture all old blurb fingerprints and the four roster snapshots at dispatch. Treat historical totals as comparisons. Check the actual Hail noninteractive PATH for Node, Python, Lean and TeX.

Follow live T3 and AGENTS.md instructions. Before multi-child waves and after provider rate limits read the owner routing guide and run its subscription check. Inspect orchestration capabilities before first delegation. Authorized to fan out disjoint builders and fresh reviewers in isolated prepared worktrees. Prefer different providers for challenge. Use Claude 5.6 for Claude assignments when available, never via Cursor. Track actual models, provider limitations and refusals. No nested delegation, polling loops, sleeps, unrequested automations or provider workarounds. Use completion notifications and returned waiting instructions. Use isolated exact source copies on Hail for Linux testing, Lean and TeX, never WSL.

| Wave | Work in priority order as capacity permits |
|---|---|
| 1 | A0, B0, E0 fresh problem-only readers at the Phase 95 receipt. A proof team, B resources, C1 binary search, E transfer and I literature/edition inventory. |
| 2 | Freeze first derivations before disclosing proposed methods. Compare proofs, run C2 classical tests, D saturation, F coupled classification, G profile, H formal interfaces. Give the owner an early description-cost and publication verdict. |
| 3 | Separate attacks on strong claims and fresh rechecks of changes. Review mathematical composition, Lean scope and private manuscripts. I completes evidence, verification and receipt. |

Isolate the following problem-only prompts from the rest of the dispatch and private note. Give the reader only the relevant prompt, instructions and Phase 95 or earlier sources. Record a written first pass before showing candidates. If the environment exposes the candidates call the review informed.

- **A0.** Given the Phase 95 first-failure laws, characterize the shortest plain program with N as auxiliary input that outputs any failing integer base. Determine first-order and, if possible, fluctuation-scale results. Audit which finite sets may depend on the target.
- **B0.** Compare the same description problem with time limits on the machine. Determine the strongest quantifiers supported by the effective selection theorem. Seek counterexamples and separate order evaluation from search.
- **E0.** Determine which Phase 95 first-failure distribution laws should hold under a singular circle measure with polynomial Fourier decay. Reconstruct the main term or exhibit an obstruction. Explicitly account for the first observation.

> **Builder.** Read AGENTS.md and your contract. Verify the exact base. Own only the assigned notes/phase96 area, assigned review files and authorized Lean modules. No children, pushes or common edits. Return a commit accessible to the coordinator, definitions and quantifiers, proof or scoped obstruction, input table, closest prior result, decisive controls, first unresolved implication, exact scripts and replay evidence. Preserve rejected attempts and their failure mechanisms.

> **Reviewer.** Attempt falsification before accepting a proof. Check time models, output encoding, conditioning, strict/equality cases, finite-to-infinite transitions, growth of all parameters and uniformity. Give blocker, major and minor findings with locators and a resolution test. Recheck corrected and downstream statements in fresh contexts at accessible pins or with complete permitted patches. Record evidence and any inaccessible references.

I opens `notes/phase96/Results.md` at the start, with a short current answer above the dated history. Update after every material result, failure, repair and integration. Shared files belong to I. Continue independent work through negative verdicts and editorial holds. Only accepted inputs may be used without an explicit condition.

## Common mathematical and machine contract

Use [GF-684](../notes/phase95/Index/README.md), [GF-685](../notes/phase95/Order/README.md), [GF-686](../notes/phase95/Order/Effective/README.md), [GF-690](../notes/phase95/Fluctuations/README.md), [GF-674](../notes/phase94/Fourier/Lower/README.md) and its [upper theorem](../notes/phase94/Fourier/Upper/README.md).

On the circle take $y_i=\{b^i x\}$ for $0\le i<N$ in integer base $b\ge2$. Use half-open intervals and terminating expansions. Extreme discrepancy tests all intervals, star tests initial intervals. Failure is strictly greater than fixed $0<\epsilon<1$. Equality passes. Instantaneous failure is at N. Persistent-range failure means **some** length $M\ge N$ fails at that base and the same tolerance. For the finer Lebesgue statements also test positive excess on a fixed rational interval of length $p$ with $p+\epsilon<1$, under both time conventions. Never conflate probability of a hit, probability of winning, index, magnitude and cost.

Natural logs for rates and entropy, binary lengths for programs. Define

~~~math
I(\epsilon)=\inf_{0<p<1-\epsilon}D_{\rm KL}(p+\epsilon\Vert p),
\qquad a(\epsilon)=I(\epsilon)/\ln 2 .
~~~

Use $L=I(\epsilon)$ for either scan and $L=D_{\rm KL}(p+\epsilon\Vert p)$ for the one-sided interval test. The universal Fourier class consists of circle probabilities with $T(H)=\sup_{|h|\ge H}|\widehat\mu(h)|\le\exp(-A\sqrt{\log H})$ eventually **for each** $A>0$, at integer frequencies. Every polynomial Fourier-decay measure belongs. A bound with one constant has different implications.

Fix a plain optimal partial description machine $U(p,N)$ with auxiliary positive integer N in canonical binary. Include a fixed prefix for directly copying the remaining program bits to the ordinary binary output in linear time. An answer must halt with exactly one canonical base. Invalid, partial and nonhalting outputs contribute nothing. Programs may vary with N. No oracle for x, stored tables, precomputed advice or free succinct outputs. A fixed description may contain an algorithm for a computable x. Define, for each test,

~~~math
C_x(N,\epsilon)=\min\{|p|:U(p,N)\text{ outputs a failing base}\}.
~~~

Write $C_x^t$ if the machine must finish within $t(N)$ bit steps including output. Use infinity for an empty minimum. The private argument calls this D. Use C or another explicitly distinct symbol to avoid confusion with discrepancy. Threshold and test affect which outputs count, they are not free machine inputs. Treat any extra side information separately. State the machine convention for runtime claims. Plain versus self-delimiting coding, complexity conditional on N versus unconditional complexity, and clocks in N versus its binary length are separate comparisons.

## A · Information required to name a failure

### A1. Metric and individual costs

Prove or refute a single full-measure conclusion under each GF-684 law: $C_x(N,\epsilon)/N\to a(\epsilon)$ simultaneously for all fixed real tolerances and all four scans. Require the same result for clocks permitting the literal upper code, for example $t(N)/N\to\infty$.

1. For rational $r<a(\epsilon)$ count the possible outputs of all programs of length at most $\lfloor rN\rfloor$. Use the finite-set clause of GF-684 §6 with strict slack in natural-log units. Verify that the set is predetermined even when halting is undecidable, that persistence refers to the same set at all later lengths and that the full-measure argument requires no enumeration of a completed set. Check the quantifiers over programs, machines and parameter data.
2. Use the literal code for the numerical first instantaneous star failure. Check off-by-one and leading-bit costs. Obtain all tolerances by countable squeezing, keeping any finer probability statement separate. Check that the timed sandwich is simultaneous for all adequate clocks, even if their onsets differ.
3. For each computable irrational test whether one fixed program can, on input $N\ge2$, find $0<\{b^i x\}<1/N$ for $1\le i<N$. Justify termination, precision, strict certification and the zeroth observation. Derive the all-four constant unrestricted bound, including rational and very short horizon controls. Do not infer it for an arbitrary fixed interval without checking its sign and feasibility. Compare computing the least numerical winner with merely naming a working base.
4. Clarify whether the resulting full-measure property is machine-invariant up to additive constants. Separate noncomputable points with cheap answers from points whose entire expansion is compressible. Seek a pointwise bound using a prefix of x with explicit precision, and determine exactly what that implies about complexity of digits. A zero asymptotic description rate need not identify an algorithm for the real.

### A2. Tight cost windows and finer distinctions

At a fixed tolerance under Lebesgue measure test for each of the six GF-690 tests

~~~math
 C_x(N,\epsilon)=\log_2 h_N+O_{\Pr}(1),\qquad
 h_N=\exp(NL)N^{-\alpha},
~~~

with $\alpha=-1/2,0,1$ for the fixed positive test, star and extreme respectively. Verify the sign of the log corrections. Use GF-690 §1's small-base union and large-base **per-trial** bound to seek $\Pr(C_x<\log_2 h_N-u)\le C2^{-u}+O(e^{-\eta N})$ uniformly in the length deficit. For the upper tail track the literal winner using the tight natural location. Distinguish tightness, limiting law, summable loss and almost-sure bounds. Test an almost-sure logarithmic slack by Borel–Cantelli. Do not extrapolate the Lebesgue prefactors to Fourier laws until E. Test whether changing the plain machine alters any candidate centered limit. Treat prefix-free codes with the conditioning convention made explicit.

### A3. What is actually being paid for?

Define a second cost for a program returning a failed interval or box, a witnessing length and a strict rational margin. State how an independent checker gains certified approximations of x and which bits and time are charged. Keep verification, naming and computing a minimum separate. Compare a finite tradeoff using a program plus an advice string or trial number. Establish any valid information inequality with parsing overhead and a matching example if possible. Test allowing k outputs, varying descriptions at each horizon, preassigned base families, a changing tolerance and an adaptive read of x. Identify which relaxations invalidate the counting proof. Do not claim to compute unrestricted Kolmogorov complexity. Measure only explicit upper descriptions, finite clock-bounded searches and proved lower bounds.

## B · Time, description length and resource classes

### B1. A single computable witness with separation across clocks

Use one GF-686 witness built for all primitive-recursive orders, including natural order, in any prescribed open rational interval. Determine if this same point satisfies, for every primitive-recursive $t$, every scan and every fixed tolerance,

~~~math
\liminf_{N\to\infty} C_x^t(N,\epsilon)/N\ge a(\epsilon),
\qquad C_x(N,\epsilon)=O_x(1).
~~~

Seek equality as a limit for adequate clocks. Verify the following candidate reduction independently.

- For fixed $t$, enumerate bounded simulations for all pairs $(N,p)$. With $w$ the binary expansion of N and $m=|w|$, use the slot with binary string $1^m0wp$. Preserve empty programs and leading zeros. Invalid slots output a dummy. Put raw entries at even positions and dummies at odd ones. Repair duplicates, invalid entries and blanks by the least unused base. Prove totality, primitive recursion, injectivity, coverage, inverse bounds and preservation of an answer by its original deadline, including collisions. The crude estimate to check is $\log_2 J\le|p|+2\lfloor\log_2 N\rfloor+4$.
- Avoid losing a constant factor in the exponent by pairing a program number quadratically. Establish the order independently of the answer, x and the tolerance. Confirm simultaneous applicability of the array theorem, without a primitive-recursive universal evaluator for all primitive-recursive programs. Check constants depending on $t$ and the universal machine. Use the direct literal branch for the matching upper bound.
- Fix $0<r<a(\epsilon)$. Does the minimum time among **all** programs of length $\le rN$ outputting any failure eventually exceed each primitive-recursive function? Establish nonemptiness for large N separately. Give the right quantifier order. A fixed terminating search for the witness supplies a total computable clock, so a claim against all computable clocks on that same point would be false.
- Independently reproduce the 65,472 slot checks for $1\le N\le64$ and lengths 0 through 9. Add deliberately malformed codes, duplicate targets, leading/empty strings, cutoffs one step short, output-cost controls and an incorrect pairing. Give H exact finite interfaces. Tests do not establish the asymptotic argument.

### B2. Stronger hierarchies and their limits

Investigate any uniformly total computable array of clocks, including jointly computable time bounds faster than primitive recursion. Generate the corresponding orders first and only then choose the point. Seek a precise separation between two specified resource classes and a simultaneous computable witness with eligible joint tuples via GF-688. Do not infer one universal point for all arrays. Compare these independent objectives:

1. A uniform computable rate onset per clock and rational tolerance/slack for a specified family, with explicit handling of the literal clock threshold.
2. One witness exhibiting a strictly intermediate normalized description cost between zero and $a(\epsilon)$ at a specified clock. Test blocking or encoding a fraction of the identity of a winning base. Reject arguments that presume an oracle for winning bases or assume information about x after selection.
3. A noncomputable real with bounded cost, or a structural restriction on the set of such reals. Try a computable family of aligned forced windows along sparse scales or bases. Distinguish all lengths from a subsequence and four scans from the extreme case. Ask whether any such example can be absolutely normal.
4. Establish which aspects survive changes of efficient machine, padding, alternate coding and simulations with overhead. Compare with time-bounded Kolmogorov complexity, depth, resource-bounded randomness and complexity of specifying a member of a set. Start with [Daylight–Koolen–Vitányi](https://arxiv.org/abs/0809.2965), follow primary sources and report true overlaps. Separate a new arithmetic application of a known counting argument from a new general theorem.

If an intermediate-class claim fails, give a proof of the strongest uniform-array statement and the exact additional selection estimate needed. Do not spend the phase computing longer but uninformative prefixes.

## C · Binary polynomial-time search and original sources

### C1. The outstanding computational question

Use [GF-686 §7](../notes/phase95/Order/Effective/README.md) and [GF-693](../notes/phase95/Periods/README.md). A real is polynomial-time approximable here when an error $2^{-p}$ is obtained in time polynomial in p. An order is a single stateless, deterministic machine receiving $j$ in canonical binary and writing $b_j$ in ordinary binary in time polynomial in $\log(2j)$. Charge all output, arithmetic, rejected candidates, target evaluations and preprocessing. No nonuniform advice or unit-cost gigantic integers. Distinguish injections from permutations, inverse cost, unary runtime, bit complexity and output magnitude.

Ask whether every polynomial-time computable irrational admits a binary polynomial-time order defeating the exact typical law. Natural order already suffices if any required natural law fails. On the remaining hypothetical class prioritize a strict early hit below $I(\epsilon)$ in natural-log rank for one rational tolerance on infinitely many lengths. Distinguish this from a zero rate, every length, and abnormally late hits. A lower rate proved for short descriptions addresses only early hits.

- If a fixed efficient order hits by $2^{rN}$ with $r<a(\epsilon)$, encode the successful index to get a program of length $rN+O(1)$ running in time polynomial in N on a machine with appropriate simulation overhead. Give the exact efficient-machine assumption. Investigate the converse first for programs that have unique, efficiently recognizable outputs or an efficient inverse. Try disjoint reserved index ranges with an explicit collision rule or a sparse set of locally recognizable swaps. The least-unused repair in B1 generally costs exponential time in the bit length of its input. Prove injectivity, coverage and deadlines separately.
- Look for an efficient uniform exceptional-base generator using only polynomially many approximation bits at horizon N. A generator outputting polynomially many bits can still produce an exponentially large base. Test whether a suitably recognizable family can be interleaved with ordinary bases at sparse indices without scanning a full prefix. Derive a precise sufficient condition even if the general implication is open.
- A second route is to construct a polynomial-time real that resists a specified efficient order class. Explain how checking enough early trial statistics can be done within the claimed budget. The existing GF-686 diagonal algorithm does not give a polynomial-time real. Try a named restricted model such as fixed-width transducers or enumerations with explicit displacement bounds. State if resistance simply follows from the GF-685 size cap.
- Reproduce the $2N(N-1)+5$ precision repair for $b\le 4^N$, including the $N=16,b=2^{32}$ negative control. Revisit the older unary method to determine what exact claim it proves. Brute-force scanning $2^{\Omega(N)}$ bases at a trial with $O(N)$ input bits is not a binary polynomial-time solution. Stop a route immediately on this reduction unless a new structural shortcut is proved.

### C2. Five native arithmetic sources

Give a separate entry for π, e, ln 2, √2 and φ. Compare a shared general-purpose construction with a genuinely source-specific one. Start with an algebraic enclosure or Pell/Fibonacci approximant for √2 and φ, factorial tails or continued fractions for e, a certified logarithm series for ln 2, and a specified Machin-type or other certified approximation for π. State the recurrence, exact error and input bits required at each step. Use approximation identities only where they add something beyond the existing primitive-recursive bound.

Test whether arithmetic structure predicts **where** to look, for instance through a nontrivial sufficient condition involving a convergent denominator and the residues of powers of the candidate base. Check that a long concentrated orbit is actually preserved at the required precision. A good rational approximation to x alone does not bound errors after multiplying by $b^{N-1}$. Compare the number of candidates, actual largest output, bit cost and horizon against GF-667/685/686/693. Reproduce a finite example for each source with independent enclosures, certified separation or an honest unresolved comparison. Compare against wrong-source and matched-prefix controls. Include a shared order for a prescribed finite family if possible. Distinguish a faster proof of termination from an executable fast order.

Produce a plain-language answer about the common property of these sources, any genuine proved differences, and which results are only about the search model. No fixed-base normality, simple normality, nonnormality, independence or transcendence inference from an adaptive search. No resurrection of the stopped Pell or logarithm recurrence programmes under a different name.

## D · Does finite Fourier saturation exist?

Reconstruct [GF-689 §§1, 3–4](../notes/phase95/Critical/README.md), [D sign-off](../reviews/phase95/D-signoff.md) and [GF-675](../notes/phase94/Fourier/Boundary/README.md). Keep the global, eventual and implicit-constant envelopes distinct. Use the precise infimum over measures and essential infimum of the lower rate for each range. Do not replace worst-case lower-rate saturation by a two-sided limit.

1. Fix $\epsilon=1/2$ first. Verify the known small-c equivalent $\lambda_{-,R}(c,\epsilon)\sim\epsilon c^2$, the saturation floor $\sqrt{I(\epsilon)/\epsilon}$ and the large-c gap bound with its actual quantifiers. Decide whether any finite c suffices at this tolerance or whether counterexamples exist at arbitrarily large fixed c. Treat the four ranges separately.
2. On the positive side test a nonlinear control of exceptional mass using intersections of time slices, cancellation across Fourier rows or a conditional estimate exploiting positivity of the measure. Identify precisely the step evading BA-370. A coefficientwise Wiener norm estimate or a cut whose required c diverges as the slack vanishes does not settle the question.
3. On the negative side seek a correlated perturbation over many bases that lowers the rate by even a c-dependent tiny amount while preserving the claimed global envelope. Verify every stage's mass, coefficient dilution, occupied frequencies, weak limit and singularity. Check the previous square-integrability obstruction when the proposed number of bases outruns the single-stage concentration cost. A construction forcing only a finite reduction of the initial scale does not suffice.
4. Stop after one bounded pass without a new inequality or genuinely different construction. Report any new bound uniformly in its stated parameters and the first failed implication. Keep the prior BaseRange editorial clearance unless a defect is found.

## E · Fluctuations under a change of measure

Follow [GF-690 §§1–7](../notes/phase95/Fluctuations/README.md) and [GF-678](../notes/phase94/FirstFailure/README.md). Work first under $|\widehat\mu(h)|\le C|h|^{-\sigma}$ for some $\sigma>0$. Use Lebesgue and a smooth nonuniform density as controls, then the two curved Cantor images from GF-665. First check a fixed positive interval with rational endpoints in natural order at one rational tolerance. Next address star, extreme, persistence, marked primes and residue classes. The universal square-root-log class and arbitrary orders are separate extensions.

### E1. Preserve the common first observation

Write $a_N$ for the independent-uniform single-trial probability and $r_N(t)$ for its version with time zero fixed at t. They depend on the test and time convention. Recheck the lattice correction and first point before taking limits. Let $W$ be the limiting predictor in GF-690 §5. Test the candidate

~~~math
\lim_N\int g(x)\,1_{\{a_N F>z\}}\,d\mu(x)
=\int g(t)\exp(-zW(t))\,d\mu(t)
~~~

for fixed $z>0$ and an explicitly justified class of functions g. Use the **actual** law of the first point. Its mass on the test interval may vanish even for a Fourier-decaying law. Do not claim a nondegenerate two-component mixture in that case. Extreme discrepancy has the distinct candidate $W=1$. Check whether the positive-time rare-event cost remains $a_N$ with relative error $o(1)$. An $o(N)$ error on the log scale is insufficient. Account for the persistence union and its truncation separately.

### E2. A candidate transfer argument for independent challenge

A large cut that works for the leading rate can destroy the prefactor. Try two different estimates on the shell $H N^{-A}\le b_l\le H N^A$ with $\log H\sim LN$ and fixed tuple length k. The following steps are conjectural.

- **Most tuples.** Smooth the positive-time coordinates as in GF-690 using bandwidth polynomial in N and a displacement much smaller than the lattice scale. Keep x as one shared variable. Test whether, outside $H^{k-1+\eta}N^{O(1)}$ tuples for arbitrarily small fixed $\eta>0$, every nonzero bounded row combination of positive powers has frequency at least $P^\eta$, where P is the largest occupied power. At fixed top indices and coefficients, freeze all bases except the leading one. Bound the lower powers by $P N^{O(1)}/H$. Use a derivative or log interval to count the remaining integer choices, treating first powers explicitly. Prove the exceptional count, including repeated base positions, rather than assuming independence.
- **Frequency cost.** Group the remaining rows by their highest occupied time j. Polynomial bandwidth gives $\exp(O_k(j\log N))$ rows up to j, while polynomial decay at frequency at least $P^\eta$ can pay $\exp(-\Omega_{\sigma,\eta}(jN))$. Verify this with actual degree bounds. Handle pure zeroth-coordinate rows exactly against $\mu$, and check zero-time polynomial weighting, shifts and coefficient norms. Test smoothing the common coordinate separately. A useful target is a uniform density error for the smoothed positive-time variables jointly with a smoothed common point. Integrate that error over a set of volume $O(a_N^k)$ after proving a suitable sandwich. An absolute exponentially small density error alone need not be $o(a_N^k)$. Prove the necessary boundary control near jumps of the predictor for singular $\mu$.
- **Exceptional tuples.** For their aggregate contribution a coarse exponential bound can afford a small fixed fraction of discarded positions. Strengthen GF-690 §3's deletion argument from zero relations to a suitable *near*-relation threshold. Check the determinant losses, nonidentical shell sizes, signed leading terms and the first remaining power after deletion. Choose the cut, slack and degree so the total exceptional expectation vanishes after counting all tuples. A bare count of exceptional tuples without this bound is inadequate.
- **Outside the main shell.** Prove negligible short-base and long persistence contributions on the prefactor scale. Paying a shifted common point twice, or silently using Lebesgue cylinder independence on the singular measure, invalidates the transfer. Show exactly which estimates can give the extra savings for the prime-winner asymptotic and which give only a void law.
- If the full result stalls, first prove the absolutely continuous comparison via the weighted Lebesgue result, then isolate the strongest singular case or a counterexample. Do not present the absolutely continuous specialization as an advance on the singular problem. Stop an approach that changes the Poisson mean with no way to recover the constant.

### E3. Independent checks

Reconstruct the full Lebesgue proof of the marked fourth moment and the claimed $\Theta(1/N)$ prime-winner estimate and asymptotic with the prime number theorem. Verify what holds in natural order versus arbitrary trial windows. Test the bound with exact small searches, shifted grids and certified conditional distributions. Check whether the program-length fluctuation result in A needs the full marked theorem or only uniform single-base bounds and tightness. Give the editorial team a concrete recommendation on whether to separate the fluctuation theory from OrderCost.

## F · Coupled arithmetic transformations and a sequel

Read [GF-668](../notes/phase93/Coupled/README.md), [GF-681](../notes/phase94/Coupled/README.md), [GF-691](../notes/phase95/Coupled/README.md) and the GF-659 counterexamples. First reconstruct the theorem for $(3,1),(5,1)$ for each of the three driving rows. Record the fixed incoming cosets, two-sided conditional floor, random-cut limit, relative slope, multi-step carry identity, entropy and actual product conclusions. Distinguish a finite residue law, a stationary cut limit, concentration and a pointwise orbit.

1. Propose an explicit class of multiplier pairs or affine recurrences for which the relative-slope return bound, single-flip argument and carry correction all hold. Compare with the exact generality already proved. Seek a necessary or sufficient structural condition and at least one genuinely new case. Address shared powers, coincident or equivalent rows, coset overlap, negative multipliers and degenerate restrictions. A counterexample to a weakened premise is valuable.
2. Investigate a three-partner extension only after pairwise scope is clear. Test a mixed character invisible to every pair, rank of the lift directions, subgroup size and entropy deficit. Pairwise independence alone cannot settle a triple. Match against GF-687's collective-failure phenomenon without importing a digit theorem into a different dynamical system.
3. Test loss of the conditional floor through genuine admissible inputs. Never infer the floor from a one-bit bias or a past-only bound. Require an actual invariant process before refuting a theorem on real cut limits. No conclusion for individual integer Collatz trajectories. Stop if only a fixed-modulus improvement or a renamed instance of GF-691 survives.
4. Prepare a private, independently challenged coupled-transducer sequel based on the supported results across Phases 93–95, with any accepted extension isolated. Distinguish from the published editing and recovery paper. Include one understandable example with a biased driver, state what the sampling does, and avoid any claim to the Collatz conjecture.

## G · Binary Champernowne and the remaining stops

Rebuild [GF-692](../notes/phase95/Binary/README.md) from [GF-682](../notes/phase94/Binary/README.md) and tie classifications GF-661/673. Freeze the purely periodic restriction, $Q<4P$, early cyclic visit, $3^e$ exclusion, squarefree coprime R2 condition and precise R4 repeated-prime-power bound. Keep the period, denominator, endpoint and sweep periods and the agreement length distinct.

First test whether the two-residue sign identity prevents opposite-drift active endpoints on all squarefree R2 cycles with $\gcd(P,d)=1$. Start with an orbit of all units and determine the surviving condition for a proper subgroup. For R4 use the repeated-prime floor and actual weighted scores to target an entire remaining subfamily. Include an exact small independent reconstruction with a known excluded example. Stop if no structural improvement survives beyond a longer scan. A local score tie, activity at the global maximum, rationality of a minimizing cut, uniqueness of an irrational cut and irrationality of the minimum are different questions. Preserve Profile v2 unless a real correction is identified.

Outside C2, keep the original logarithm, Pell, Stoneham, 4/11, π/e, natural reciprocal-prime and continuing-prime searches paused. Keep rank-one elliptic period-regulator irrationality paused. Reopen only on a new, specifically identified arithmetic premise that passes the previous controls. The prime identity of a winning **base** is a separate question.

## H · Reusable Lean 4 verification

Read [the Phase 95 formal scope](../notes/phase95/Formal/README.md), `NormalityChecker/Phase95OrderIndex.lean` and `NormalityChecker/Phase95Scheduler.lean`. Agree interfaces with A, B and I before implementation. Prioritize a theorem where the hard finite content is proved concretely.

1. Formalize binary slot encoding, total parsing with empty and leading-zero payloads, injectivity, linear-in-program-length bit cost, even-slot assignment and least-unused repair. Connect a successful bounded description to an actual trial deadline. Prove the bound with explicit constants and check the invalid-program path and reused-base path. State whether a bounded evaluator, primitive recursion of the repair and total machine semantics are formally supplied or paper interfaces.
2. Formalize finite-set output counts, the successful-code versus literal-winner inequality, and as much of the liminf or rate transfer as feasible. A theorem for abstract finite output sets should state its true hypotheses. Do not describe it as a verified universal Turing machine, halting decision or full metric proof.
3. Stretch target: the uniform description lower-tail union estimate, a new partner-count bound for E or a reusable finite collision-free order construction from C. Choose by mathematical value after A–C review.

Require exact correspondence table, named premises left on paper, clean warning checks, standard axioms only, no placeholders or proof bypass, independent Lean reading, kernel replays and public versus generated counts. Use Hail only. Keep unrelated formal work out of shared files until integrated by I.

## I · Editorial decisions, integration and evidence

### I1. Prior work and publication choices

Check primary sources for the description problem, complexity of producing a member of a relation, time-bounded compression, depth and algorithmic randomness, discrepancy and exponential hitting times, Fourier decay, and the nearest transducer and Champernowne results. Search terms, versions, clauses inspected, overlapping statements, unavailable sources and true novelty limits belong in the record. Use primary academic and archival sources alongside repository notes. Distinguish already known mathematics, direct corollaries, a new application and an independently proved strengthening. Do not claim exhaustive priority from an inaccessible catalogue.

Reconcile the 20-record Phase 95 baseline against current anonymous public evidence before and after the run. Verify current titles, versions, hashes of available PDFs, dates, licenses and links separately. Preserve Field v1, Collatz v1, Profile v2 and earlier version provenance. A new public record or corrected version must be checked before updating [additional records](data/public-preprints.toml). Do not edit the tagged release history. A public absence does not establish the owner's private queue status. No authenticated account action, external contact or upload.

| Work | Decision and owner |
|---|---|
| BaseRange Expanded, then Typicality | Separate manual release session. GF-689 gave no BaseRange hold, GF-687 is a reviewed optional corollary for Typicality. Reconcile current status without writing to those deliveries. Notify owner immediately of an actual mathematical correction. |
| OrderCost | Rework the 19-page private edition after A–C verdicts. Add accepted description-cost results with full quantifiers, calibrated title and scope. Require a real public bibliography, independent priority search and a new proof review. Replace Figure 15's internal B1/B3 labels and unrelated panel or use a dedicated order-cost figure with GF-686 credit. Clarify the overlapping base partition and remove dead shortcuts. Preserve the previous edition. Keep the owner review hold explicit. |
| First-failure fluctuations | Assess a separate self-contained paper using GF-678/690 and E. If the distribution theory is sufficiently distinct and complete, prepare it with a clean division of claims and only the common lemmas needed by OrderCost. Otherwise keep one coherent manuscript and a justified scope decision. Do not duplicate the main arguments in competing drafts. |
| Coupled continuing parity | Prepare the substantive sequel from F with fresh cross-family challenge. Keep the earlier editing paper unchanged. |
| Critical Fourier envelope | Reassess only after D. Keep the strengthened boundary note separate if there is no new, well-supported article. |
| Other work | No revival of Visits, Counts, Guarded, Images, an isolated C1 paper or a rank-one periods paper. No automatic revisions. |

Create a fresh **private** Phase 96 delivery outside Git. Preserve historical builds and proof inputs. Include a short submission-order decision sheet, START-HERE in HTML and plain text, paper, sources, references, claim ledger, dependency and overlap map, reader guide, objection and recheck records, reproducible script, logs, hash manifest and direct links. For every new or revised edition run two independent clean Hail builds, require byte agreement and inspect the rendered text, figures, equations, page references, metadata, licenses and links. Include manual form fields, proposed five-stage AI ratings and actual tools with roles, plus a short unsent X draft with URL allowance. Do not assume the previous byline, consent, rights, license, disclosure or platform grant transfers. No private-marked copy may be recommended for upload. Do not make mathematical progress contingent on unavailable owner decisions.

### I2. Public evidence and readers

Follow [AGENTS.md](../AGENTS.md), [registry schema](registry/SCHEMA.md), [benchmark rules](benchmarks/SCHEMA.md), [review workflow](../review/README.md) and [the Phase 95 comparison scripts](../notes/phase95/Integration/README.md). Use `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input` and `Open` precisely. Finite computations establish the checked finite facts only. Cross-model review is not independent human peer review. AI Track screening is not peer review.

- Register supported results and narrowly proved barriers, with permanent identifiers, scope, quantifiers, justified typed relations and correct phase links. Maintain all 50 BC, 27 BF, 15 EOP and 28 OB identities and the four objectives. No promotion for a computed prefix, an adaptive ordering, a constructed substitute, a conditional theorem or an automated review. Use actual keys, including BC-01 √2, BC-04 φ, BC-08 π, BC-09 ln 2 and BC-16 e.
- Update directions, results ledger, proof graph, constraints, barriers, chronology, atlas and hand-maintained counts. Keep a self-contained front-page theorem and links for all families. The Phase 95 README was 63,739 bytes against a 64,000-byte contract. Edit the survey economically, retain worked proofs in linked notes, respect rendered formula requirements and verify size early. No test relaxation.
- Every new result gets an accessible blurb of at most 280 Unicode characters. Keep a single authoritative registry and regenerate the full reference, digest and site. Compare fingerprints for all 997 prior entries and explain every intentional change. Distinguish 1,000 registered statements from 1,000 independent discoveries if that count is crossed.
- Supply a generated figure illustrating bit cost, trial index, output size, and computation time for the same task. Distinguish rigorous asymptotic bounds from finite diagnostics and censoring. Do not plot uncomputable minima as measurements. Inspect both figure variants, math, labels, legends, references and mobile rendering.
- Each consequential finite computation needs exact inputs, scripts, fixtures, independent method where feasible, positive controls and rejected mutations. Replay in isolated scratch using `python3 -I -B` and `python3 -I -B -O`. Compare byte streams, exit codes and hashes. Record unresolved comparisons honestly. No silent changes to test timeouts.
- Rebuild the inventory and immutable reviewer maps against live main and the Phase 95 receipt. Run both interpreter modes. Export two fresh offline reader bundles and compare bytes. Inspect actual proof links, search, local links, narrow layouts and 320px JS and no-JS behavior. Keep machine paths, private manuscripts, owner forms, working notes, model logs and credentials out of public history.

### I3. Hail source, lock, verification and receipt

Use isolated full-history Linux checkouts on Hail with exact commits, tags and clean status. Update true ranges and counts in audits, runner and tests. Repeat lean_units sync after Audit.lean changes and never edit generated outputs directly. Run the relevant project gates, including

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

Compare published theorem clauses before any change of external status. Run all dedicated replays, new fingerprint checks, inventory and maps. Commit integration, append `review/commits.tsv` through the documented pin, write `review/phases/96.html` and revise affected chapters. Preserve earlier snapshots. Run `python3 review/build.py --pdf` and `python3 review/build.py --check`. Commit the reviewed snapshot S, confirm freshness there, record its full SHA as S, and run `python3 scripts/refresh_proof_sources.py apply . "$S" --write`. Inspect the permitted lock-only delta and commit as C. In a clean detached full-history checkout of C with that same S run

~~~sh
python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff
VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
~~~

Capture actual tools, commands, warnings, skipped tests, optional exclusions, time, hashes, clean before/after status, all failures and repairs. Refresh S/C and rerun after substantive changes. Add `reviews/phase96/Verification.md` alone as the receipt after success. Check the receipt-only diff. Audit the complete outgoing history including intermediate objects, prior unmerged phases, private data, personal paths, unrelated changes, release files, tags and whitespace. Resolve any contamination before push. Push only `research/phase-96-information-cost` including receipt. Confirm exact remote identity and representative public evidence pins. Never force push.

### I4. Integration recommendation and final report

Check live main, existing PRs and Pages separately. Reconcile any intervening merges or squash commits. Prepare a private PR packet comparing the earlier proposed stack at Phase 93, 94 and 95 receipts plus the Phase 96 incremental work with a cumulative or smaller alternative. Give actual merge bases, commit and path counts through the receipt, read-only merge probes, changed verification scope, reviewer order, risks, rollback and Pages checklist. A merge probe is not a test of a different merged tree. Recommend one approach. No PR, merge or deployment is authorized.

1. First answer the owner's question in ordinary language. Give the strongest proved description-cost law, the strongest counterexample and the exact difference between output length, runtime, description and trial index. State what was established for ordinary digits.
2. Supply a decision matrix for A–H with explicit clock, measure, list, tolerance and onset quantifiers. Include failed routes, strongest arithmetic example, independent objections and repairs, critical saturation verdict, fluctuation predictor and scope of transducer results.
3. Give the actual publication order, one manual action per edition, exact local paths, pending decisions and all external changes. Identify conditional and human-review gaps without burying the recommendation.
4. Include one short blurb per registered result, exact proof links, ledger, digest, running review, reader, maps, dispatch/S/C/receipt pins and trees, Hail counts, log hashes, warnings, skips, privacy, remote, PR and Pages status. Finish with up to three ranked next questions, a decisive first test and a stopping rule for each. Do not launch Phase 97.
