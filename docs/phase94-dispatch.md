# Phase 94 · Arithmetic structure, Fourier decay and quantitative absolute normality

Research dispatch, 27 December 2026. All extensions here are proposed arguments to prove or refute. The running results ledger must distinguish them from accepted Phase 93 results.

## Coordinator prompt

> Execute Phase 94 from the commit containing docs/phase94-dispatch.md on research/phase-94-dispatch. Read AGENTS.md and the entire dispatch. Verify the base, then create or safely resume research/phase-94-fourier-and-structure. Run A–I with fresh challenges, disjoint worktrees, incremental results and full Hail verification. First launch the independent problem-only challenges, the prior-art audit, effective selection and the arithmetic-state investigation. Report the first mathematical and BaseRange decisions early. Keep going on independent tasks if a conjecture fails. Keep private manuscripts outside Git. Push only the completed, verified Phase 94 research branch with its receipt. No submission, publisher account activity, messages to third parties, PR change, merge, deployment, release tag or Phase 95. Deliver the owner report below.

[Phase 93 ledger](../notes/phase93/Results.md) · [Receipt](../reviews/phase93/Verification.md) · [Research directions](research-directions.md) · [Objectives](research-objectives.md) · [Digest](digest/README.md) · [Public edition log](../reviews/phase93/Publication.md)

## Decisions that matter

1. How little Fourier decay forces the exact almost-everywhere exponential law for the number of bases passing at once? Can one distribute rare failures among many bases so that every Fourier coefficient is individually small?
2. Can a computable number attain the typical rate for every individual power and still fail a two-coordinate digit test? Classify which statistics can expose the hidden relation.
3. Which features of a particular arithmetic definition control a whole forward orbit? Seek a sufficient condition visible in the generating arithmetic, a proof that a specific class of observations loses the required information, or both. Treat this as a lead question even if no classical normality status changes.
4. What governs the location and arithmetic of the first failing base beyond its exponential scale? Which advances on periods, coupled parity and arithmetic recurrences transfer to the original problems?
5. Give clear edition decisions. Prioritize the sharp theorem and its limits over extra numerical tables. Preserve negative results with explicit quantifiers and the first missing implication.

### Start and division of work

Verify Phase 93 dispatch `3072f0828fbd036f84fd2870eabb5c00796429d4`, S2 `867d93c5d29a471241bf542504cc93790d61662d`, C2 `360a13dd82591dd12fe044047d0e976d227b9636` and receipt `a871c08d0b1db12933536debbfd81c385c69e1a4` (tree `da5e9ab461600eeab2aaa8bd0902a7cad58dde99`). Confirm the receipt adds only `reviews/phase93/Verification.md`. Record the **later dispatch commit and tree** as the execution base. At drafting, main was `c4cac31130434e490ffc1970884824e136cd8652`, merge base `75c0243a559623b3b23e68ced9c41fbc029798be`, main/receipt unique commit counts 2/188. Resample live main, actual tags and peeled refs, branches, PRs, worktrees, edition history, toolchain and warnings. Reconcile the handoff's 20 tags against the 21 local and remote tag names seen at drafting. Preserve every tag. Do not reset occupied worktrees.

Baseline 977 results, 363 barriers, 468 modules, 6,799 indexed declarations, 8 inherited warnings, 523 full checks including 469 replays, 501 optional historical exclusions. The separate 1,184-test run skipped five. Identify the gated modules and verify Node on Hail's actual noninteractive PATH before starting. Record genuine deltas. Freeze fingerprints and the four roster snapshots before edits. Use the actual benchmark keys, including BC-01 √2, BC-08 π, BC-09 ln 2, BC-10 ln 3, BC-16 e and BC-48 Copeland–Erdős. Keep the continuing reciprocal-prime sum and auxiliary parity stream separate.

Follow live T3 and AGENTS.md routing instructions. Before multi-child waves or following a provider limit read the owner routing guide and run its subscription check. Inspect orchestration capabilities before first delegated task. Authorized for disjoint builder and fresh reviewer tasks in isolated prepared worktrees. Prefer cross-provider challenge. Use Claude 5.6 for Claude assignments when available and never route Claude through Cursor. Preserve actual versions, refusals and limits. No nested delegations, polling, unrequested automations or speculative provider changes. Wait for completion notifications. Prioritize lead work within available capacity.

| Wave | Owners and outputs |
|---|---|
| 1 | A0 problem-only reviewers, A1 lower bound, A2 upper bound, A3 boundary construction, B effective selection, C original-state question, E sources, I inventory and publication reconciliation. |
| 2 | Compare blind derivations at frozen pins. D first failure, F biased parity, G1 binary ties and G2 prime covariance. H formalizes stable statements. Independent hostile review on each consequential implication. |
| 3 | Rebuild accepted dependencies, recheck fixes in fresh contexts, assign independent integrated math and Lean reviews. I closes evidence, editorial work and verification. |

Assign only `notes/phase94/<area>/`, corresponding `reviews/phase94/` files and agreed `NormalityChecker/Phase94*.lean` to builders. I owns shared files. Create `notes/phase94/Results.md` immediately, then update after each verdict, failure, repair and integration. Include a current plain-language summary above a dated log. Do not defer the ledger until verification.

**Builder brief**

> Read AGENTS.md and your assigned mathematical contract. Confirm your base. No children, common edits, pushes, contact or account actions. Return an accessible commit, exact notation and quantifiers, proof, dependency and nearest-prior-work table, one decisive control, first unsupported implication, scope of computation, replay commands and actual evidence level. Record failed variants. Keep proof obligations that survive a failed conjecture.

**Independent challenge brief**

> Reconstruct from definitions. Seek the strongest counterexample first. Check prior-art overlap, quantifier order, constants, limit exchanges, boundary conventions and dependence on inputs. Identify blockers, major and minor issues by locator with a resolution test. Review corrected claims at their new pin including downstream uses. Record the exact accessible commit or complete permitted patch and the actual model and scope.

For A0 use problem-only prompts below in a fresh context with the Phase 93 receipt as source. Withhold this brief, proposed proof and working note until a written first pass. If genuine separation is unavailable, call the review informed. A reviewer's inability to reproduce a proof is not a counterexample. Require a separate critical reading of the boundary construction after disclosure.

## Common conventions

Use [A1](../notes/phase93/Frontier/README.md), [A2–A3](../notes/phase93/Resonance/README.md) and [GF-665](../notes/phase93/Images/README.md). On the circle sample $\{b^i x\}$ at $0\le i<N$. Extreme discrepancy $D_N$ tests all half-open intervals, star $D_N^\star$ tests initial intervals. Maximal positive excess over circular arcs equals extreme discrepancy. Passing means $\le\epsilon$, failure means $>\epsilon$. In this phase use $B,B_{\rm star}$ for instantaneous contiguous ranges over $2\le b\le B$ and $P,P_{\rm star}$ for every length $M\ge N$ with the same tolerance. Range 1 denotes failure at base 2. State the translation to Phase 93's persistence superscript explicitly. $F=B+1$ is the first failing base. The largest range is instantaneous star, the smallest persistent extreme. Natural logs except where marked. Fixed tolerance precedes the limit.

~~~math
I(\epsilon)=\inf_{0<p<1-\epsilon}D_{\rm KL}(p+\epsilon\Vert p),\qquad 0<\epsilon<1.
~~~

Use Bernoulli relative entropy. Keep a single probability-one set over all four ranges and all real tolerances via rational squeezing. Separate shrinking or moving tolerances, explicit onset, complexity and finite certification. Count orbit samples separately from input bits, especially when $\log b$ is of order $N$. Never deduce behavior of a named constant from a metric result.

## A · Fourier decay and the exact range law

**Problem-only prompts.** Give one reader GF-663 and ask for a lower law under polynomial Fourier decay, including the subexponential bases missed by Proposition 5.4. Give another only the range definitions, the Lebesgue result and the question of constructing a singular measure with Fourier decay, almost sure absolute normality and a slower subsequence. Ask both to state the weakest hypothesis or fastest decay they can achieve.

**Candidate.** For a circle probability $\mu$ put $T(H)=\sup_{|h|\ge H}|\widehat\mu(h)|$ over integers. Test whether

~~~math
\forall A>0,\quad T(H)\le \exp(-A\sqrt{\log H})\quad\hbox{eventually}
\quad\Longrightarrow\quad
\lim_{N\to\infty}N^{-1}\log R_x(N,\epsilon)=I(\epsilon)
~~~

for $\mu$-almost every $x$, all four $R$ and all fixed $e$. Prove polynomial decay first as a separately citable result. The weaker hypothesis and the boundary converse must stand on separate proofs. The private companion working note, if available after the blind stage, contains longer candidate arguments. This dispatch suffices without it. Never copy private artifacts to Git.

### A1 · Lower rate and finite exceptional bounds

1. For each fixed $b,h\ne0$ prove the $O(N)$ second moment of the length-$N$ exponential sum by bounding each off-diagonal pair at larger index $j$ by $O(\exp(-c\sqrt j))$. Use square lengths, Borel–Cantelli, interpolation and Weyl. Only finitely many small bases need this. Reproduce the example in Proposition 5.4 independently. A failed exponential estimate for a fixed base need not obstruct eventual passage.
2. Fix $0<\lambda<\rho<I(d)$ for $d<\epsilon$. Choose small $\delta>0$ with $(1-\delta)\rho>\lambda$ and $\epsilon-\delta>d$. Remove $s=\lfloor\delta N\rfloor$ initial samples. Cover circular arcs outward on a finite grid with $2/g<\epsilon-\delta-d$. Failure implies some retained excess $>d$. Handle endpoint equality, wrap and $p+d\ge1$. For each remaining length $p$ use a positive trigonometric majorant of $\exp(t(1_J-p-d))$ with constant coefficient below $e^{-\rho}$ by strict Bernoulli slack. Bound degrees by $K$, coefficient norms by $C\ge1$.
3. For $b>K$ the lowest nonzero digit rules out nontrivial zero frequency. All nonzero frequencies on a retained block of length $m$ are multiples of $b^s$. Prove the bound $e^{-\rho m}+C^m T(b^s)$ for excess on that block. For polynomial decay use the entire remainder and one fixed large threshold $b_0$ chosen after the slack. Sum over the grid and bases up to $\exp(\lambda N)$. Treat $b<b_0$ separately.
4. For the weaker decay put $u=\log b+\log N$, $m_0=\lceil T_0 u\rceil$ with $\rho T_0>5$. Use the whole remainder when shorter, otherwise blocks of lengths $m_0$ to $2m_0$ by appending any leftover. Verify $u=O_{\lambda,\delta}(\sqrt{s\log b})$ uniformly. Pay coefficient costs on each block with one fixed decay constant. Prove summability of the total bound $O(e^{\lambda N-\rho(N-s)}+N\sum_b (bN)^{-5})$. Verify the single-block boundary, fixed grid, dependence of thresholds and persistence. No independence of the true orbit samples is allowed.

### A2 · Upper rate

Rebuild GF-663 §5.2 using a **small fixed fraction** $s=\lfloor\delta N\rfloor$ in place of the logarithmic cut. Keep enough slack in $p,\tau,\tilde p,\lambda',\lambda$ to separate star passage from the auxiliary tail and preserve $a\ge e^{-\lambda'N}$ for its constant coefficient, $\lambda'<\lambda$. Distinguish auxiliary trials from input digits. In the shell $H=\lceil e^{\lambda N}\rceil$, $H\le b,c<2H$, define near cancellation by frequency magnitude $<H^{s-1}$. Check both zero rows and opposite leading signs. Bound near partners by $O_K(N^2)$ per base via the log interval for $c$ from the leading powers. For other pairs $\log |\xi|\gg N^2$, so the proposed hypothesis should dominate the squared coefficient cost. Derive the summable normalized variance including near pairs, diagonals and passing-base leakage. Preserve GF-663's polynomial upper result even if this extension fails.

### A3 · Counterexample and sharpness

Take $\epsilon=1/16$, $\lambda=1/256<I(\epsilon)$, rapidly growing multiples $N_j$ of 16, $H_j=\lceil\exp(\lambda N_j)\rceil$, $s_j=N_j/16$, $L_j=N_j-s_j$. Test the weak limit of products of the following averaged factors against Lebesgue measure.

~~~math
P_j(x)=H_j^{-1}\sum_{H_j\le b<2H_j}
\prod_{i=s_j}^{N_j-1}(1+\cos(2\pi b^i x)).
~~~

Require $H_j\ge8$, $N_j\ge2^j$, $D_j=(2H_j)^{N_j}$, $H_j^{s_j}>10(1+\sum_{k<j}D_k)$ and $(\log 2)\sum_{k<j} N_k<\lambda N_j/4$. Independently derive the following or find the first failure.

- Positivity, mass one, spectral gaps, stabilization and uniqueness of weak limit. For each frequency and top exponent only $O(1)$ bases should contribute, giving $O(N_j/H_j)$ before convolution. Pay the full earlier coefficient norm. Prove decay $O(\exp(-c\sqrt{\log |h|}))$ for some $c>0$ and almost sure absolute normality.
- For each matched tilt the mean and variance of the late cosine average $C_{j,b}$ should be $1/2$ and $1/(4L_j)$ even with all other stages present. Check signed digits through magnitude three, not just one. Use the continuous penalty $(1/2-\max_b C_{j,b})_+^2$ to pass to the weak limit. Test the bound $25/L_j$ on all late averages $\le2/5$, the full average $>5/16$, and $D_N^\star>5/64$. Infer all four lower rates at most $1/256$ at the designated tolerance and singularity from the Lebesgue law.
- Replace $\log H$ by $N^\kappa$, $\alpha/(1-\alpha)<\kappa<1$, for $0<\alpha<1/2$. Test zero lower rate with decay $\exp(-(\log |h|)^\alpha)$. Distinguish sharpness of the power from any optimal constant at fixed tolerance. Ask whether suitable choices separate upper and lower rates on the same measure.
- Controls must include a single unaveraged base, insufficient separation, small-base collisions, the treatment of a tilted stage versus the average, and incorrect independence across stages. Use exact coefficient dictionaries and a second finite method. Finite identities alone establish no infinite limit.

**A verdict.** Give a matrix by decay class, tolerance, upper/lower direction and effectivity. Separate a theorem for some constant from one for every constant, and a sufficient condition from necessity for a particular measure. Do not weaken a conjecture silently. After these decisions test a shrinking regime only if all degree and tail costs are explicit.

## B · Quantitative typicality with hidden arithmetic relations

Use [GF-665](../notes/phase93/Images/README.md), [curvature estimate](../notes/phase93/Images/Decay.md), [selection](../notes/phase93/Images/Selection.md), [GF-664](../notes/phase93/Effective/Selection.md) and [GF-666](../notes/phase93/Geometry/README.md).

1. **Metric theorem.** For non-affine $f\in\mathbb Q(t)$, take a safe inverse branch $X=g(a+qY)$ for fair ternary Cantor $Y$. For each $R\in\mathbb Q(t)$ outside $E_f=\mathbb Q+\mathbb Qf$, prove the composition has curvature off finitely many exceptions on each compact safe branch. On a countable cover by rescaled cylinders use the polynomial case of A. Intersect over all eligible $R$. The space $E_f$ is the **failure** space, including constants. Distinguish omitted digits for $Y$ from nonnormality for its rational affine images. Handle poles and exceptional endpoints.
2. **Decisive examples.** For $X=\sqrt{1+Y}$, test the exact scalar rates versus $X^2$ omitting ternary 1. For $X=(1+\sqrt{1+4Y})/2$ test every positive and negative integral power individually against $X^2-X=Y$ and joint failure in base three. More strongly, prove or refute that all nonexceptional rational characters of every finite tuple attain the full rate simultaneously. Scalar character rates do not give a uniform multidimensional discrepancy rate. Define and bound any genuinely vector-valued extension separately.
3. **Computability is mandatory to investigate.** Seek one oracle-free computable transcendental witness in any prescribed rational interval, with computable onsets for each eligible expression, rational tolerance and rate error. Convert A1/A2 to continuous nonnegative tests with computable summable integral budgets. Handle small bases by quantitative square-length tests, effective grid approximation and interpolation. Use geometric layers or reindex to the GF-665 selection lemma. Deal explicitly with poles, vanishing curvature, compact localization, safety tests that terminate, algebraic avoidance and the infinite list of branch conditions. A first fallback is the two examples with all powers, then one power, then a metric statement with the precise non-effective step.
4. Test finite unions of exceptional spaces only after single-map success. Check whether the original construction changes laws between scales and whether Fourier constants grow. Never infer that an almost-sure property has a computable realization. Record separately what follows for the original LS-82 and LS-85 selectors without changing them. Compare with Manai and the nearest published nonlinear-image and metric results, including overlaps with earlier project papers.

## C · What information about the original arithmetic survives a change of scale?

This is foundational work. Produce a precise claim that could be false. An inventory of difficult constants alone is insufficient. Compare the generative rule, rational approximation data, scalar orbit statistics and joint observations. Explain which information each proof consumes.

**C1. A deterministic criterion.** Start with one initialized arithmetic source and one solvable control. Use [the ln 2 state equations](../notes/phase90/Results.md), [sparse backgrounds](../notes/phase89/Sparse/Backgrounds.md), [finite propagation](../notes/phase89/Persistence/Profile.md) and [the fair parity argument](../notes/phase93/Coupled/README.md). Specify a state, its update, the observable, and a source-side inequality on successive scales. Seek a verified drift, recurrence, signed cancellation, potential or entropy-production estimate from the generating rule. Require the claimed implication to use ordinary digit time and the actual initial state. Prove it first on a control with a known answer, then identify the exact new inequality needed on the target.

A concrete test is to count the pairs of orbit times at which the states agree to a fixed depth and then evolve differently at a later depth. Separate diagonal and short-lag terms. Derive what a bound on these counts implies for a Fourier mode or word discrepancy by a second-moment or differencing argument. Check whether the proposed source bound already asserts the target. In a parallel check use a signed potential with finite boundary cost and an explicit reward for visits. State what would prevent the sparse controls from satisfying it. A moving ensemble of prefixes must be related to the same fixed number by a proved transfer. A point mass has no Fourier decay. Smoothing at a scale that destroys the statistic cannot supply the missing premise.

**C2. Negative and positive tests.** Include Phase 89's prescribed-prefix collapse and stationary-law examples, the GF-648 Sturmian control, a computable slow witness and B's scalar-versus-joint example. The Sturmian example has positive transition density and cannot by itself refute such density. Exhibit which proposed implications each actually tests. Compare the unmodified values π, ln 2, e, √2, φ and ζ(3) with a proved construction. Give an operational classification by the hypotheses currently available, without attributing a shared intrinsic obstruction, logical independence or normality to the difficulty of our proofs. Separate inherent impossibility in an explicitly defined method class from failure to find a proof.

**C3. Interpolation experiment.** Read the December 25 Artin positive-interpolation theorem with E. Formulate a concrete finite problem for matching a specified list of orbit observations by a nonnegative test. Check the zero-frequency mass, support, signs, conditioning and error after rescaling. Try either a positive dual inequality that constrains genuine histories or two admissible histories with the same observations and different conclusions. Matching derivatives at Artin zeros does not automatically control integer characters at radix powers. End this route if it only repackages Weyl's criterion, scalar bounds, an assumed entropy law or a random parameter. Do not relaunch the retired searches.

## D · First failing bases and fluctuations

Use [the finite caps](../notes/phase93/Applications/README.md) and A. Separate the identity of the first failure from the number of failures in a shell. Work first under Lebesgue measure at fixed tolerance. Record instantaneous/persistent and extreme/star versions separately.

- **D1. Restricted sets.** For a deterministic set of bases with $|\mathcal B\cap[H,2H)|=H^{\theta+o(1)}$ along all large dyadic shells, $0<\theta\le1$, test the proposed first-failure exponent $I(\epsilon)/\theta$. Establish both directions by summing restricted tails and comparing shell size with the near-partner bound. Test primes, fixed progressions and perfect powers. For powers of a fixed integer $\theta=0$ formulate a separate scale or prove escape from every exponential range. Prove or refute transfer under A's decay assumptions, accounting for the changed growth of the shell. Infinitely many failures among primes says nothing by itself about the first failure among all bases.
- **D2. Beyond exponential order.** For one fixed rational threshold interval start with the exact binomial tail on digit cells. Account for ceilings, rounding, and the omitted first sample. Test a $\tfrac12\log N$ correction to the logarithm of the first location for this one test. For the optimized interval scan derive its own candidate correction from the dependence between nearby thresholds. Seek two-sided logarithmic windows, a tight subsequence, or a limiting distribution with explicit arithmetic/lattice qualifications. Do not infer independence or a Gumbel law from the exponential scale. Classify actual multiple hits for pairs of bases sharing powers, small rational ratios or other leading-power resonances. Stop at a rigorous second-factorial-moment obstruction if necessary.
- **D3. Identity diagnostics.** Compare the first bases' primality, factorizations and relationship to convergent denominators under uniform samples, a singular image and fixed constants with certified enclosures. Provide a reproducible bounded calculator for exact first failure and censoring, including best arc, strictness margin, precision, base list and sample convention. Predeclare stopping limits, equality handling and controls. Record unresolved comparisons as unresolved. No finite fit supports a limiting law or benchmark change.

## E · Periods, heights and the December 25 release

Start from [OpenAI's release history](https://github.com/openai/math/blob/main/history.md#december-25-2026), [Family 382](https://github.com/openai/math/blob/main/lean/docs/382.md), [GF-555](../notes/phase64/add2-curve-periods-astra.md), [Phase 88](../notes/phase88/Radices/SharedFibre.md) and [GF-56](../notes/phase26/external-grh-and-lambert-windows.md). Pin actual commits, exact theorem statements, versions, correction history, proof artifacts and dependencies. Audit the eight preprints for relevant input only. Compare December 11, 19 and 25 with prior external GRH sources, and distinguish an additional proof route from a stronger result. Check published sources directly, record access failures and unresolved priority questions. Do not treat announcement, formal statement, proof file, external replay and local kernel verification as interchangeable.

1. **E1. Basic composition.** On elliptic curves over the rationals check the exact leading-coefficient convention $L^*=L^{(r)}(E,1)/r!$, all real components of $\Omega_E$, height pairing, empty determinant, torsion and finite factors. Under the cited BSD formula isolate $L^*/\mathrm{Reg}_E=q_E\Omega_E$ with $q_E>0$ rational. Check the affine algebraic path model for periods and Schneider's nonzero-period theorem. Derive only the justified conditional transcendence, exponent, repetition, digit-complexity and discrepancy conclusions for that quotient. Separate rank zero, prior modular-symbol results and the full coefficient at positive rank. Check ordinary normality equivalence under rational multipliers separately from quantitative range rates.
2. **E2. Regulator membership.** Audit [Bruin, §§2–3](https://doi.org/10.4064/aa160-4-5) and primary local-height formulas against the exact curve-period definition. Try differences of canonical heights at $2P,P$ after moving into the identity component by a multiple. Use quadraticity to recover the height. This may cancel additive constants in the archimedean local height. Test integration of its second derivative on a real interval avoiding the origin, using symmetry at a real half-period, and express the quasi-period term by an integral on a translated loop with algebraic endpoints. Verify every pole, branch, path, conjugation, finite-place log factor, and passage to regular forms on a common affine curve. Polarize and take determinants. Fallback to one family or an explicit obstruction. Membership alone cannot prove irrationality of the product. Give the exact division between classical deductions and external assumptions.
3. **E3. Logarithmic disagreement.** When $q_E\ne1$, prove or refute a uniform $\gg(\log N)^{3/2}/\log\log N$ Hamming lower bound between the first $N$ fractional base-$b$ digits of $\log L^*$ and $\log(\Omega_E\mathrm{Reg}_E)$. Derive the elementary two-matching-digits implication for their difference, handling carries, negative inputs, terminating expansions, $q_E<1$ and the last pair. Compare with GF-654 and the existing logarithm paper. Supply one verified numerical arithmetic example with normalization. For $q_E=1$ show why the statement fails. Make no individual normality inference.
4. **E4. Broader arithmetic input.** Identify any genuine improvement for the older Lambert windows or one explicit Frobenius-defined family. Spell out the uniformity required in conductor, interval length and varying restrictions. Compare with unconditional Chebotarev and the existing GRH-dependent work. Drop a proposed extension if it follows immediately from a cited theorem without a new application. Keep unrefereed external dependencies visible through the final ledger.

## F · Joint entropy beyond fair bits

Read [GF-668](../notes/phase93/Coupled/README.md) and [GF-659](../notes/phase92/Partners/README.md). Reproduce the fair proof's balance, barrier and stopping-time steps before changing the measure. First test a single fixed biased i.i.d. input for the $(3,1),(5,1)$ pair, including $p=1/4$. Record exactly which input coordinate drives the process. Then consider a neighborhood of fairness, independent nonidentical bits and the two-sided conditional-bit regime separately.

Derive a genuine multi-step carry constraint absent from the three-step collapsed balance example. Seek a corrected potential or a block estimate yielding joint slope entropy $2r-o(r)$, then a weaker $(1+c)r$ if needed. A counterexample must be realizable under the claimed input law. A stationary solution to marginalized equations suffices only to exclude that proof method. Test the prior rebound, Gibbs tilt, identical partners, equal-multiplier cosets, arbitrary initial states versus fixed origin, and dependence on bias. Do not multiply conditional character contractions across blocks without a justified recursion. Report exactly which joint word laws or sparse editing conclusions follow. Preserve all fair-input results and the boundary with individual integer Collatz orbits. Stop if only fixed-width constants improve and no new growing-precision estimate or scoped obstruction emerges.

## G · Two bounded arithmetic investigations

**G1 · Binary Champernowne.** Reconstruct [GF-661](../notes/phase92/Binary/README.md) and [GF-673](../notes/phase93/Binary/README.md). Keep the distinction between the cut, active endpoints and the minimum. Try a simultaneous period-divisibility or carry argument for R2–R5. Begin with exact cyclic patterns at $P\le12$ and proper odd divisors $d$ of $2^P-1$ with exact period $P$. Check rotation, length, drift, weights and congruence on the same candidate. These are structural tests, not candidate minimizers at the known denominator scales. Include the full-denominator exclusion, same-piece and mesh controls. Seek an entire excluded family, a new invariant or an actual admissible obstruction. Local tie, global activity and global minimization are three proof obligations. Eliminating rational ties alone does not prove uniqueness among irrational cuts or irrationality of the minimum. Stop if only the number of known common bits improves.

**G2 · Continuing primes.** Start at the exact zero offset and unit slope in [GF-672](../notes/phase93/Primes/README.md). Preserve printing direction, class boundaries, internal bit positions and the unreset state. Test $R_H=\sum_{d=1}^H\sum_{i\le n-d}a_i a_{i+d}$ for the actual bad-slot indicators, $H=\lfloor\log_2 k\rfloor$ at prime width $k$. First prove the equivalence to negligible bad fraction when $H\to\infty$, $H<n$, paying the diagonal. That equivalence is already implicit in GF-672. Compare with the square-root scale, fixed lag, perturbed offset and truncated-state controls through feasible widths up to 24, documenting any smaller cap. Seek a bound on the signed arithmetic input to those indicators from the genuine whole-prefix history. State precisely the needed weighted prime sums and compare their quantifiers to any invoked progression estimate. Uniformity over lifts is already blocked. Stop if the proof discards the origin, appeals only to high conditional entropy or rewrites the desired covariance. Failure to apply GRH or Bombieri–Vinogradov does not prove that those hypotheses cannot imply the target.

Continue the pauses on Pell, original logarithm determinant searches, natural reciprocal-prime irrationality, Stoneham, 4/11, π/e and prime-pool Fourier searches unless an independently verified new input meets the previous reopening conditions. No restart by renaming the target.

## H · Reusable Lean 4 work

Start from [the Phase 93 core](../NormalityChecker/Phase93RangeCore.lean) and [transfer module](../NormalityChecker/Phase93RangeTransfer.lean). Lead target is the algebra and analytic estimate behind A1. Prove zero-frequency uniqueness for bounded integer rows, divisibility after cutting the prefix, finite product coefficient bounds and the block integral inequality for the actual finite Fourier expansion. Include endpoint, constant and small-base controls. Next aim for the passage from summable bounds to all four range conclusions, with a single full-measure set. If A3 survives, add a reusable highest-stage separation and the one-coordinate tilted first/second moment identities. Alternative independent target is E3's two-place comparison including signed inputs.

State the concrete interfaces, any assumed analytic estimates, computability and dependency boundary. Give at least one meaningful theorem connecting a proved estimate to a mathematical observable. Do not present a restatement with the conclusion assumed as formalization. Review the exact Lean text, theorem inventory, axioms, source imports and correspondence to the paper separately. No proof gaps, new axioms or silent weakening. Rebuild and replay on Hail.

## I · Editorial coordination, integration and verification

### I1. Separate manual publication track

The earlier release-preparation assignment can run in parallel using its own private directory. One writer per edition. Never overwrite previous deliveries or an in-progress candidate. Read the actual owner status at start and close. The research run owns new research manuscripts only. Do not wait for editorial sign-off to complete mathematics. If private materials are missing, return exact missing paths privately and finish the public work.

| Edition | Decision rule |
|---|---|
| Field 1.0 with Corollary C | First in the independent manual queue. Preserve the separate paper and Lean selectors and their coefficient fields. No separate Guarded or Images submission. |
| Collatz 1.0 | Second. Keep the unrestricted recovery threshold, sparse editor performance and input-law assumptions distinct. Review any effect of F. No implication for the integer conjecture. |
| Profile 2.0 | Third, existing ID revision only. Audit G1 for a required correction or worthwhile later update. Preserve earlier versions. |
| BaseRange | Hold the 11-page edition pending A. If both sides and the boundary survive independent challenges, prepare one expanded paper. If partial, include only accepted claims and a precise scope paragraph. If an inherited claim fails, block the affected edition and supply a repair plan. Give an explicit publish/revise/hold recommendation even on a negative result. |
| Nonlinear transformations | Assess a distinct paper on prescribed exceptional spaces and quantitative typicality. Require sufficient independent substance, source priority, explicit separation from Manai, BaseRange and Field, and a proof-complete review. Otherwise consolidate the best result or retain as a note. |
| Visits, Counts, separate Corollary C, older variants | Preserve holds and archives. No duplicate submission or automatic revival. |

Privately reconcile public versions and PDFs by anonymous reads. Treat private queue information as unknown unless confirmed by the owner. Record current source accessibility and distinguish Git pins from Pages. No account actions. For each justified new manuscript deliver a self-contained paper, references, TeX, 2-page guide, claim and overlap ledger, referee challenges and repairs, double-clean Hail build with script, logs and hashes, rendered-page inspection, submission fields, accurate five-stage AI disclosure, actual models and roles, and one short announcement draft with URL allowance. Keep all private notices until the release-preparation process replaces them in a separate candidate. No approval inferred from the prior byline. Distinguish mathematical review, rights, final bytes and manual posting. Give a single consolidated private dashboard in HTML and plain text and identify the latest copy per edition. Keep all paths, unpublished artifacts and names of private reviewers out of public data.

### I2. Public record

Follow [AGENTS.md](../AGENTS.md), [registry](registry/SCHEMA.md), [benchmarks](benchmarks/SCHEMA.md), [review](../review/README.md) and [the Phase 93 inventory workflow](../notes/phase93/Integration/README.md). Maintain the four objectives. Classify each result as `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input` or `Open` as appropriate. Finite checks certify finite inputs only. Cross-model review is not independent human peer review. Record materially wrong claims, original objections, repairs and any downstream impact. Check literature against primary texts and locate the exact statements. Do not claim exhaustive priority if databases were inaccessible.

- Register justified results, relations, groups and quantifiers with permanent IDs and genuine method-specific barriers. List modules, results, folders, review and receipts per convention. Preserve all 50 BC, 27 BF, 15 EOP and 28 OB identities. Update links for named benchmarks per rules. No status promotion from constructed substitutes, unrefereed inputs, finite tests or automated review.
- Update directions, ledger, README survey, graphs, constraints, barriers, source records and affected counts. Keep the README within its tested budget and inspect changed math at narrow width. Each new result needs a self-contained blurb of at most 280 Unicode characters. Regenerate digest, reference and site from their proper sources. Verify all 977 prior blurb fingerprints, document necessary corrections separately and preserve links.
- Include one informative generated figure if the evidence warrants it. Distinguish proved regimes, open boundary constants, sample censoring and exact finite data. Check equations, clipping and accessibility. Supply independent exact controls with deterministic scripts and expected output. Run each in isolated scratch under `python3 -I -B` and `python3 -I -B -O`, compare bytes and exit status and demand rejection of deliberate corruptions.
- Produce inventory, offline reader, combined and incremental immutable reviewer maps. Run inventory and maps in both interpreter modes, compare two fresh reader exports byte for byte, check proof links and test search and 320px navigation with and without JS. Record exact versions, warnings, skips, timings, log hashes and access failures. Never change a test threshold simply to pass.

### I3. Reproducible closeout

Use isolated full-history Linux checkouts on Hail via SSH, never WSL, for Lean, manuscripts and Linux tests. Keep separate scratch for each job. Run `lean_units.py sync` again after any audit edits. Refresh all actual phase ranges in the runner, audit and tests. Run the relevant project gates including

~~~sh
python3 scripts/lean_units.py sync
python3 scripts/lean_units.py check
lake build
lake env lean Audit.lean
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
python3 scripts/check_external_inputs.py --online
python3 scripts/figures/build.py
python3 scripts/portal.py build
python3 scripts/portal.py check --strict --require-blurbs
python3 scripts/reader_digest.py check --strict --on-disk
python3 scripts/site.py build --strict --out site
python3 scripts/site_acceptance.py site
python3 scripts/phase29_constraint_synthesis.py
python3 scripts/phase38_validate_inventory.py
~~~

Compare the actual cited clause before changing any external review status. Pin an integration commit, maintain `review/commits.tsv` through the documented pin, write `review/phases/94.html`, update affected chapters and preserve prior snapshots. Run `python3 review/build.py --pdf` and `python3 review/build.py --check`. Commit reviewed sources as S. Check review freshness at S. Set S to that full SHA and run `python3 scripts/refresh_proof_sources.py apply . "$S" --write`. Inspect the permitted lock-only delta and commit it as C. On a clean detached full-history C with S exported run

~~~sh
python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff
VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
~~~

Re-pin and rerun after substantive changes. Capture the clean before/after state. Report executed versus optional historical jobs, individual kernel replays, standalone tests and skip reasons separately. Commit only `reviews/phase94/Verification.md` as the receipt after passing. Confirm the receipt-only diff. Audit the full outgoing range including intermediate object versions, cumulative unmerged phases, private-only data, secrets, unrelated work, whitespace, release archives and tags. Resolve any contamination before pushing. Push only `research/phase-94-fourier-and-structure` with receipt, never force. Check remote identity and representative public pin reads. Leave the local dispatch and all older refs intact.

### I4. Review and handoff

Refresh main, existing PRs and Pages independently. Compare against the actual live main and the Phase 93 receipt, counting the new receipt. Run a read-only merge probe and record the candidate tree. Reconcile any intervening merge or squash. Prepare a private PR packet with comparison sizes, proof-reading order, risks, verification pins, rollback and Pages checks. If Phases 89–93 still await integration, compare one cumulative PR through 94 with presenting the already verified range separately. Recommend one path. There is no PR, merge or deployment authorization in this dispatch.

**Final report to the owner**

1. Give one manual action per edition, current exact file, whether anything changed externally, owner decisions and dependencies. Never label a private draft postable.
2. State the strongest result and strongest surviving objection in ordinary language. Give the A matrix, metric versus effective B examples, first-failure rates, and one concrete observation about collective behavior which scalar tests miss.
3. State what follows for each original number, each period input and each actual initialized orbit. Report what C learned about the limits of the methods. Explain which F/G premises survived and which failed. Separate external, formal, paper and finite evidence.
4. Include one short blurb per new result, links to the ledger, digest, review, maps, reader, exact dispatch/S/C/receipt pins and trees, review repairs, tests, skips, warnings, privacy, remote and actual PR/Pages state. Finish with at most three ranked next questions, each with its first discriminating test and stopping rule. Do not launch Phase 95.
