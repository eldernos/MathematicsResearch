# Phase 89 · Arithmetic rigidity and persistence of digit distributions

*Dispatch for a future run, 23 December 2026. This is the complete brief, including the private editorial work and public verification. The proposed arguments below are hypotheses to test.*

## Coordinator prompt

> Execute Phase 89 from the commit containing docs/phase89-dispatch.md on research/phase-89-dispatch. Read AGENTS.md and this entire file. Create or safely resume research/phase-89-digit-persistence from that commit. Run A–H and the three continuing investigations in I, with independent reconstruction, incremental integration and closeout under J. Start the all-qualities audit, the persistence theorem, the signed logarithm test, the cross-base test and the finite certificate interface in the first wave as capacity permits. Report the first verdict on the sparse control and its precise scope early. Prioritize actual arithmetic information that can rule out a future collapse. Use isolated worktrees and clean Hail verification. Push only the verified research branch with its receipt. Prepare private manual publication kits and a reviewer packet. No operation on existing PRs, live publishing, account access, external messages, tags, merges, deployment or Phase 90. A new PR needs separate explicit owner authorization. Finish with a mathematical assessment and a separate publication and repository report.

[Phase 88 results](../notes/phase88/Results.md) · [Verification](../reviews/phase88/Verification.md) · [Directions](research-directions.md) · [Objectives and conventions](research-objectives.md) · [Reader](digest/README.md) · [Publication record](../reviews/phase88/Publication.md)

## The question behind this phase

Suppose a short exact rule has produced a very long prefix with nearly balanced digits and words. **Which features of the rule and its actual arithmetic state constrain how badly the next block, or any future prefix, can depart from that history?** Seek a theorem in which a certified finite observation contributes logically to an infinite conclusion. Also identify the weakest hypotheses under which a long apparently disordered prefix is still compatible with later order.

Separate five phenomena throughout the phase.

- A locally abrupt change in the next block, even one followed by recovery.
- A gradual drift of cumulative frequencies, possibly without a limit.
- Extreme collapse, such as zero density of changes, discrepancy approaching one or permanent avoidance of a digit.
- A small fixed bias, or a word bias despite correct single-digit frequencies.
- A change of behavior in one representation that need not occur in another.

A finite string can pass specified tests. Absolute normality is an infinite property. Do not report a trillion-digit computation without the actual certified inputs, base, tested statistics and error budget. The motivating example is not a data set supplied to this run. Never infer a probability for the tail of a fixed constant from a random model without identifying that model and a proved transfer.

### Decisions owed to the owner

1. Can one fixed computable expansion meet the Phase 88 binary exception estimates at every quality and still collapse? What happens after matching an arbitrary prescribed prefix?
2. Can the tested generating rules undergo a late switch without an explicit cutoff? Which arithmetic or descriptive resource pays for the delay?
3. Is there an independently checkable persistence inequality whose hypotheses are weaker than the conclusion and which controls **every** future cutoff? What is the weakest useful output it certifies?
4. Can signed errors, actual initial numerators, analytic equations or multiplicatively independent bases distinguish a classical constant from surviving counterexamples?
5. What is proved for the unchanged π, e, ln 2, ln 3, √2 and golden ratio? Include arctan(1/2) as a comparison. What remains model-only, conditional, or finite?
6. What survived for natural reciprocal-prime irrationality, guarded nonlinear values and formal joint powers? Which manuscripts merit manual publication or revision?

## Pins and working agreements

Start with the Phase 88 chain. Dispatch `bfd69d2580c3eaf79b5a867c2144812a8d22ba29`, reviewed S `476f2277372e4eb50dafcade8591ffde87de01a3`, lock C `dee9ec83eaf8a94b8ee0ffadf6d4b7f05d3ee9cb` and receipt `75c0243a559623b3b23e68ced9c41fbc029798be`, tree `bd37fb7d28c51ec5245b4f74fad2ec22cd55d83b`. The **later Phase 89 dispatch commit** is the execution base. Pin that SHA and tree, all task bases, remote tips, merge bases, active worktrees, toolchains, tags, warnings and available review artifacts. Preserve concurrent work. Verify ancestry before resuming.

At drafting [combined PR #28](https://github.com/eldernos/MathematicsResearch/pull/28) was an open draft on the Phase 88 receipt against main `3e93272f23a0cbbb05ea41b0cbbae4b2e45eadba`. [PR #27](https://github.com/eldernos/MathematicsResearch/pull/27) concerns the earlier Phase 87 range. Refresh the facts without acting on either PR. Do not assume which phases are on main. Baseline 919 results, 346 barriers, 439 Lean modules, 6,075 indexed statements and 50 BC, 27 BF, 15 EOP, 28 OB records. The prior 494 checks, 440 Lean replays, 1,184 standalone tests, 501 optional historical exclusions and eight registry warnings are prior evidence, not quotas.

### Common mathematical contract

Use the project's fractional expansion convention, including the terminating choice. Write $T_b^n x=\{b^n x\}$ and $e(t)=\exp(2\pi i t)$. For a word w of length k let $I_w$ be its half-open cylinder, $C_w(s,L)$ its number of overlapping starts at $s\le n<s+L$, and $P_w(s,L)=C_w(s,L)/L$. Write $P_w(N)=P_w(0,N)$. Certificates for N starts may need $N+k-1$ digits. Explicitly convert to counts entirely inside an N-digit string. Define $D_N$ as extreme interval discrepancy of the first N shifts. Distinguish interval discrepancy, star discrepancy, absolute word error, change density, and Fourier sums. State all conventions at ambiguous endpoints.

Keep these levels distinct in every theorem and table:

| Level | Input retained | Control that should survive or fail |
| --- | --- | --- |
| 0 | Arbitrary real with a fixed finite prefix | Every continuation in its cylinder |
| 1 | Specified computability, complexity and description bounds | Explicit delayed rules and finite-prefix alterations |
| 2 | Numerical approximation and run bounds | Kempner, GF-530 and the all-qualities proposal |
| 3 | Exact arithmetic class with specified complexity and initialization | Same-class and same-budget perturbations |
| 4 | The single actual constant with its inherited state | No free replacement numerator, phase, center or input |

For a positive propagation theorem record the class, allowed state, input precision, onset, all constants, exception budget and exact output. For a negative result identify **which quantified implication** fails and what extra information the example lacks. Extreme collapse being allowed by a relaxed class says nothing about the plausibility of that behavior for a particular constant.

## Assignment and review plan

Follow present AGENTS.md, provider and T3 rules. Before multi-child waves or after a provider limit read the owner's routing guide and run the prescribed subscription check. Check orchestrator capabilities before the first delegation. Use isolated worktree tasks for disjoint assignments, exact bases and completion notifications. Prefer a different provider for challenge review, Claude 5.6 where applicable and available, and no Claude via Cursor. Preserve historical provider names. No nested waves, polling loops, sleeps or recurring automations. Use isolated exact Hail checkouts for Lean, Linux tests and TeX. No WSL. Keep the private delivery outside the outgoing history.

| Package | Exclusive new paths under notes/phase89, plus assigned new Lean modules | First challenge |
| --- | --- | --- |
| A · Mechanisms | Transitions/ | Hidden parameters, cost model and non-switching controls |
| B · All qualities | Sparse/ | Blind exclusion proof, saturation and sharp quantifiers |
| C · Persistence | Persistence/ | Between-scale losses and circularity |
| D · Initialized arithmetic | History/ | Signs, joint approximants and genuine improvements |
| E · Analytic rules | Analytic/ | Differential-class membership and complexity |
| F · Independent radices | CrossBase/ | Dependent-base controls, simultaneous versus marginal |
| G · Certificates | Certificates/ | Outward rounding and infinite transfer |
| H · Actual constants | Applications/ | Literal instantiation and baseline comparison |
| I · Continuing work | Natural/, Guarded/, Joint/ in three separate tasks | True grid, nonlinear avoidance, kernel types |
| J · Integration and editorial | Coordinator owns shared sources, generated outputs, private delivery and receipts | Full-range review and independent mathematical challenge |

**Wave 1.** Begin B's blind reconstruction, C's theorem, D's initialized estimate, F's synchronized scales and G's exact interfaces, respecting capacity. The B blind reviewer gets the claimed bound and binary construction, not the proposed argument or previous verdict. Assign A and E independently. Start H's comparison inventory and J's public/private status reconciliation. Reserve Hail capacity for I's formal work. No builder waits on a specialized manuscript task.

**Wave 2.** Give all builders B's accepted hypotheses and limitations, including any corrections. Run C+G on positive and negative controls. Compare D, E and F against the same candidates. Transfer only proved inputs to H. Integrate I's separate advances on their own merits. For each dependency freeze the statement and SHA before using it. If a control fails, preserve the strongest verified restriction and repair the example independently of research on the original constants.

**Wave 3.** Fresh reviewers reconstruct the strongest combined result for each actual constant and try to satisfy its premises with a bad tail. Challenge every rate, change of quantifier and asserted effectivity. Resolve objections before integrating, recheck all substantive repairs and finish J. An unavailable reviewer or pending owner decision must not halt independent work.

**Builder prompt to include with each assignment**

> Read AGENTS.md and the supplied mathematical contract. Verify the exact base. Work only in assigned paths, no children, pushes, credentials, uploads or messages. Commit definitions, theorem or obstruction, proof, decisive positive and negative controls, comparison to the closest prior results and a reproducible finite checker where appropriate. Report base/head SHAs, paths, inputs, replay commands, evidence, failures and the smallest missing implication. Separate private editorial work from all Git history intended for publication.

Use fresh independent review tasks and rechecks at accessible commits or with complete authorized patches. Include the brief, objections and exact source versions. Blind reviews must first record their independent derivations. Cross-model review is not independent human peer review. Finite computations verify finite instances only.

## A · Mechanisms of a late statistical transition

Compare [the earlier normality switch](../notes/phase18/principal.md), [transition gaps](../notes/phase15/projection-and-returns.md), [low innovations](../notes/phase30/binary-low-innovations.md) and [the discrepancy sharpness paper](../papers/candidate-s-radix-discrepancy-gap-v1/paper.tex). Establish a precise vocabulary for transition time, duration, local amplitude, cumulative amplitude, recovery and persistence. A catalogue alone is insufficient.

**A1. Three constructions with a common tested prefix.** Let $a_n$ be the digits of a prescribed computable input and move digit n to position $f(n)$, filling unused positions with zeros. Prove monotonicity, absence of carries, exact matched length, inverse count through N, asymptotic density and complexity for the following.

- $f(n)=n+\lfloor n^2/M^2\rfloor$. For $M=10^{12}$ the guaranteed match ends at position $M-1$. Determine when the inserted digits become a positive fraction, as distinct from the first insertion. Analyze local windows and the eventual density.
- $f(n)=n+\lfloor 2^{n-M}\rfloor$. Calculate the first loss of agreement and the width of the transition to large gaps. Do not assert a first differing output digit when a moved source digit is zero. Give an efficient comparison or inversion without allocating the enormous power.
- Construct a **single** computable rule with alternating long balanced and highly biased regimes, no final permanent switch, and prescribed liminf and limsup for one frequency. Prove behavior inside stages. Use a certified finite block construction for balance. Give a separate fixed tiny bias and a balanced-single-digit but forbidden-word example. Compare all three phenomena under the same statistics.

Include an explicit cutoff version, a competing-growth version and a genuine fixed recurrence or finite-state mechanism. Account for M wherever it hides in coefficients, initial data, program length, precision or state count. A formula without an if-statement may still encode the cutoff. Give bit costs in emitted length, bit length of the queried position, source-digit oracle cost and uniform cost in M. Distinguish arbitrary digit oracles from explicit polynomial-time constructions.

**A2. Complexity of the generator.** Determine the best elementary bound on delayed departure in a fixed finite-state generator, distinguishing an autonomous finite machine, one reading base-b digits of the index, and one with an unbounded counter. Test a de Bruijn cycle that passes every block test up to order k and fails at order $k+1$. Count states and prove what can and cannot be inferred from agreement. Test whether a fixed-size simple recurrence plus bounded-height initialization gives a resource-dependent horizon. If a class has finitely many candidates, distinguish uniqueness of the input from a theorem about its limiting law.

**A3. Preserve a real observation.** For a supplied or independently certified prefix of a target constant, build two explicit continuations with the identical prefix and radically different futures. Compare short description lengths and how much arithmetic complexity the prefix splice adds. Include a rational affine splice $(P+\{z\})/b^M$, where P is the observed M-digit integer. Transfer all valid tail properties with their exact loss. Test whether dependence of a theorem's onset on M makes it vacuous at the matched prefix. Use a modest exact example and a symbolic arbitrary-M result. No trillion-digit run is necessary.

## B · One sparse orbit at all approximation qualities

Audit the unregistered **All-qualities** proposal. The owner's Phase88-Math-Review folder beside the project contains All-qualities.md, check.py and output.txt. Expected SHA-256 values respectively are `40498223cf1e6c9cd2163e6960e87715e30ded438f28f3f271103cbf84b4e909`, `f6e2bf4ba53fd941736b42279eeeb1bcfd0a84b751f9ab8aaab29bc070437fecf` and `330e56abde9a710620acfafd011a74888dad1ae7d6f64fa934fceb49d33b1a8d`. Preserve those originals. Everything necessary to reconstruct the candidate follows below. Produce independent repo-local evidence with no private paths.

Use [GF-626](../notes/phase88/Interpolation/Packing.md), [Spread](../notes/phase88/Interpolation/Spread.md), [the actual exception input](../notes/phase88/Radices/SharedFibre.md) and GF-530. All claims in B are proposed until reviewed.

### B1 · Quantifiers and construction

Let $G(N)=(\log N)^{3/2}/\log\log N$ for large N. Seek **one fixed computable irrational** x with binary one count, change count and visits to $[106/257,151/257]$ all $\asymp G(N)$, and $N(1-D_N(x;2))\asymp G(N)\log N$. Require for every integer $d\ge2$, $D\ge1$ and $v\ge1024d(1+\log_2D)$ the implication

~~~math
 \|D2^v x\|\le 2^{-v/d}\quad\Longrightarrow\quad
 \log v\le C d^2\log^2(2d)
~~~

with an absolute C. The multiplier D may vary at different indices subject to this cutoff. Distinguish this from the common D in an arithmetic tuple.

For each $m\ge16$ use one-based positions $(2^m,2^{m+1}]$. Put

~~~math
 r=\lfloor\log_2 m\rfloor,\qquad
 h_m=2^{\max(0,\lfloor r/2\rfloor-\lceil\log_2 r\rceil)},\qquad
 q_m=2^m/h_m .
~~~

At $2^m+jq_m$, $1\le j\le h_m$, write one exactly when the exponent of 2 in j is even. All other positions are zero. Check $h_m\asymp\sqrt m/\log m$, changes at the jumps in r, two-sided ratios for $h_m,q_m$, integer endpoints and all unfinished shells. Verify the limiting failure of simple normality, nonperiodicity, an explicit digit algorithm and cost. Do not infer transcendence or an ordinary exponent from these statements.

### B2 · Decisive local proof to challenge

Assume $2^m\le v<2^{m+1}$ and $h_m\ge2048d$. In the positions from $v+1$ to $v+\lfloor v/(2d)\rfloor$ take a contiguous single-shell piece of length $L\ge v/(6d)$. Express this as $(a,a+L]$ relative to that shell. Check $q\le4v/h_m$. Let B be the greatest power of two at most $L/(8q)$ and $w=Bq$. Take the first $j\equiv B\bmod4B$ with $jq>a+w$. Verify both lattice centers $jq,(j+B)q$ and all their required neighbors lie inside the piece.

- The two central valuations differ by one. For $0<|s|<B$, the valuations of $j+s$ and $j+B+s$ both equal that of $|s|$. Check the case $B=1$, nonlattice displacements, negative s and shell origins. Conclude that the two long words differ at one position only.
- Subtract $\ell=\lceil\log_2D\rceil+2$ from the absolute central positions. Prove the resulting two shift indices lie inside the permitted propagation range. After the two shifts the fractional parts differ by $\pm2^{-\ell}$ up to error $2^{-(\ell+w-1)}$. Check both extremal tails, the factor D, modular wrap, the strict lower distance $1/16$, and the opposing upper bound from propagating a **single** exceptional value. The same D must be used inside this pair.
- Invert $h_m<2048d$ carefully. Compare the resulting chain length at ratios at least d with the actual m, R and U used in Phase 88, including constants and strictness. Test a fixed rescaling $h_m\mapsto2^a h_m$ after an adequate starting shell. State which leading constants can be made small and whether one fixed a suffices for the claimed comparison. Derive the exact dependent-base consequence via $v=kn$ for base $2^k$. Do not extend automatically to independent bases or all affine transformations.

### B3 · Sharpness and the missing information

Prove both discrepancy inequalities directly, including upper concentration from the next $\lceil\log_2N\rceil$ zero bits and lower escape from disjoint predecessor windows near late isolated ones. For fixed D, test whether the logarithmic mass $\sum 1/v$ of exceptional shifts really has order $d^2\log^2d$ for every large d. Use shells with $m$ between $cd^2\log^2d$ and $2cd^2\log^2d$ for a small fixed c, the first half of lattice gaps and the actual lower cutoff. Derive the spaced lower witness when $\log R_d\asymp\log d$. Test the possibility that unequal multipliers or qualities in **one coupled determinant** add hypotheses the counterexample does not satisfy.

Give a precise limitation statement listing all estimates matched and all hypotheses absent. Transfer to any prescribed binary prefix and track the earliest valid cutoff. Challenge whether a finite balanced prefix plus the **same numerical constants and onset** is attainable. Compare to A's mechanisms. Formalize the parity cancellation and propagated-distance contradiction in Lean if possible. Replay the old tests and add independent boundary tests, including a construction with the parity defect removed. If any step fails, report the exact surviving scope early. Do not let the candidate become an assumed barrier.

## C · Persistence as a theorem about all later prefixes

This is the central positive target. Use [CC-38](../notes/phase15/projection-and-returns.md), [GF-322 and CC-04 in the registry](results.md), [Phase 88 discrepancy](../notes/phase88/Discrepancy/README.md) and [the Lean transfer](../notes/phase88/Discrepancy/Lean.md). Begin with a single word, or the binary transition indicator, then a finite collection, then boxes or extreme discrepancy. A theorem about one word cannot silently be turned into uniform discrepancy.

**C1. Quantify purely combinatorial persistence.** Prove the exact identity

~~~math
 P_w(N+M)-P_w(N)=\frac{M}{N+M}\big(P_w(N,M)-P_w(N)\big).
~~~

Obtain the sharp possible frequency envelope given the prefix. For overlapping patterns use the suffix state and a finite word graph, accounting for self-overlaps and forced boundary starts. Compare different words including 00, 01, 0101 and a longer unbordered word. For extreme discrepancy derive an appropriate subadditivity bound and check both signs. Separate the trivial cost of diluting earlier digits from any bound using the generator.

**C2. Build and stress-test three propagation criteria.** For a specified statistic $E_n\in[0,1]$ representing badness, derive precise hypotheses and effective consequences.

1. **Summable deterioration.** Suppose every scale from a certified $N_0$ obeys $E_{2n}\le E_n+\eta(n)$ with a computable tail on the sum of the errors at geometric scales. For the test $\eta(n)=C/(\log n)^2$ derive a closed tail bound by integral comparison. Specify C, onset, logarithm base and all finite losses. Give the inequality on the initial observation that certifies a permanent margin below one. A bound with an unknown C cannot certify a concrete prefix.
2. **Cover all lengths.** If the estimate is available at every integer n, combine it with a proved one-step Lipschitz bound such as $|E_{n+1}-E_n|\le1/(n+1)$ where valid. Descend from arbitrary M by floor halving to $[N_0,2N_0)$, pay odd-index errors and use a monotone error envelope or a proved uniform tail. Determine what can instead be concluded with **only** the dyadic subsequence known. Construct a word whose dyadic frequencies are balanced but whose intermediate prefixes drift. Conversely test whether a fixed gap below maximal discrepancy or positive transition density on dyadic endpoints already implies a weaker all-prefix gap by retaining the earlier good mass. Distinguish persistence below one from convergence to zero.
3. **Contraction.** Analyze $E_{2n}\le\rho E_n+\eta(n)$ with $0\le\rho<1$ and $\eta(n)\to0$, and the corresponding relation for a signed frequency or Fourier coefficient. Prove all-prefix convergence with a usable modulus where inputs are effective. Test a nonconstant contraction factor, a bounded set of bad scales, and an additive error with divergent geometric sum. Show explicitly when normality follows, when one only obtains noncollapse and when no inference is valid.

**C3. Avoid circular conditions.** Any already-normal orbit supplies some vanishing error by definition. Disallow an error bound defined by the future supremum or an onset obtained by first assuming the desired conclusion. Require a separately verifiable arithmetic inequality, finite invariant, recurrence or drift argument. For each candidate give the weakest property that would refute it. Test a slow drift between two distributions, a tiny constant bias, and an expansion with correct one-digit frequencies but a missing word. Distinguish bounded variation of the scale sequence from convergence to the expected value.

**C4. Positive control with content.** Prove and instantiate the strongest propagation criterion for at least one genuine independent generator. Try reciprocal-prime block concatenations from [GF-590](../notes/phase78/Primes/README.md), a structured concatenation of all base-b integers or an established arithmetic normal family with explicit block counts. Separate terms entirely inside words, crossings, carries and partial final blocks. Seek a bound in which a better certified starting state improves the future guarantee. Compare against a proof that never uses the prefix. A cooked example whose algorithm directly enforces the desired balance is a test fixture, not the final positive control. Deliver a precise interface to G, including a failure mode and every constant.

## D · Keep the initialized numerators and signed errors

Use [the genuine orbit proof](../notes/phase87/Visits/Frequency.md), [the two histories](../notes/phase85/Recombination/README.md), [the displacement barrier](../notes/phase86/Logarithm/README.md), [the full-basis argument](../notes/phase88/Interpolation/Spread.md), [the dimension cost](../notes/phase88/Interpolation/README.md), [common fibers](../notes/phase88/Radices/SharedFibre.md), [the independent resolution](../reviews/phase88/ABD-resolution.md) and [the prior-art audit](../notes/phase88/PriorArt/README.md). Prioritize ln 2 with $\exp(x)=2$, then π with $\exp(2ix)=1$. Preserve all credit to earlier methods.

### D1 · Locate exactly where history disappears

Write $P_n=\lfloor D b^n x+1/2\rfloor$, $e_n=D b^n x-P_n\in[-1/2,1/2)$ and $k_n=P_{n+1}-bP_n$. Check $e_{n+1}=be_n-k_n$. For binary, record the precise cases $k_n=-1,0,1$ and ties. For $w>v$,

~~~math
 P_w-b^{w-v}P_v=b^{w-v}e_v-e_w
     =\sum_{j=v}^{w-1} b^{w-1-j} k_j .
~~~

This telescoping relation alone is available to B. State exactly where the use of $e^{\gamma x}$, a primitive numerator, its translation, a signed determinant or a shared denominator provides more. Draw a dependency table through every inequality in the existing determinant proof. Mark when reducing residues, taking absolute values, forgetting the sign, treating centers as arbitrary or extracting a separated subsequence removes information.

### D2 · Three distinct attempts

- **One determinant, several qualities.** Track the same initialized tuple $(v_i,P_{v_i},e_{v_i})$ with varying accuracies $1+1/d_i$. Before optimizing, prove the local jet, volume, spacing and integer-divisibility constraints with nonuniform costs. Include opposite greedy bases, the special no-coloop argument and repeated multiplicative centers. A family of one-quality inequalities, summed afterwards, must first survive B. Establish a cross-term or a joint exclusion that the sparse control fails.
- **Signed determinant or recurrence.** Use the exact neighboring numerators or the difference between the dyadic and odd Taylor remainders at synchronized cuts. Seek an estimate depending on the actual signs or common integer part that is lost under the existing absolute-value bound. Test whether reordering or an independent change of signs is truly allowed. Recovering the original cancellation condition in another notation is a reduction only. Replay the Phase 86 displacement adversary at the precise history retained.
- **Alternative dimension cost.** Describe the hypothesis responsible for the order $d^2\log d$ dimension floor in GF-625. Test a different determinant normalization, cost of denominator clearing, row family or local multiplicity estimate that changes a specific premise of the obstruction. Retain both integer and analytic margins and the order in which H, centers, quality and observation cutoff are chosen. Do not introduce a growing parameter inside an unspecified eventual assertion. A gain in the log-log term, a gain in the leading power and a positive power of N are three different goals.

### D3 · Scorecard

Start from $V(N)\gg G(N)$ and $N(1-D_N)\gg G(N)\log_b N$ in the registered ranges. Seek a history-dependent reduction of the aggregate cost $O(d^2(\log d)^2)$ at fixed quality or a new inequality for the next block given the actual preceding state. Explicitly recompute the first usable scale and all rounding costs. Re-evaluate any improved exponent on a terminal interval, at a growing depth and for a fixed base. The criterion for positive transition density concerns the **ordinary** mean of actual gaps, including the unfinished gap. Control of the mean of their logarithmic ratios is much weaker. If every route still accepts the same bad tail, deliver the obstruction and move effort to C, F and H rather than optimizing a constant.

## E · Rigidity of the generating rule

Study the **definition of the input** independently of its digit statistics. Compare [the analytic deformation work](../notes/phase80/Analytic/README.md), [higher-order changes](../notes/phase81/Analytic/README.md), [the later audit](../notes/phase82/Analytic/README.md), [analytic images](../notes/phase83/AnalyticImages/README.md) and [series transfer](../notes/phase84/Transfer/README.md). A theorem about coefficients is not a theorem about digits of the sum.

**E1. Fix the class before the prefix.** For each class record permitted equation order, degree, coefficient height, evaluation point, initial data, singularity margin and cost of rational or algebraic operations. Compare at least rational functions, algebraic functions, a justified G-function and E-function example, a recurrence with polynomial coefficients and a lacunary or automatic construction. Verify membership at the exact normalization used. Do not equate all D-finite functions with G- or E-functions. Document primary precedents and identify any result obtained directly by scaling or translation.

**E2. Strong adversaries.** Examine rational affine transformations and polynomial additions preserving the function class. For an analytic solution F and rational evaluation point, compare replacing the endpoint by a rational translate, scaling a known tail, and adding a term vanishing at the endpoint. Check separately what happens to coefficient complexity, initial conditions, order, height, the endpoint and its digit tail. Give a nontrivial bounded-rule example with a long delay or an explicit lower bound on parameters needed to hide that delay. A finite table encoded in a single enormous integer counts in full. Distinguish a fixed differential operator with variable data from the unique solution with fixed data. A nonzero solution with a prescribed arbitrarily long zero jet at an ordinary point may be impossible at fixed order. Prove that coefficient statement, then explain or disprove the desired carry transfer.

**E3. A direct mechanism test.** For $a_n=1/(n2^n)$ in ln 2 and $a_n=1/n!$ in e, derive the real radix tail and carry update when the cut tracks the desired accuracy. Include one representation of π and the quadratic relation for √2 or φ. Seek a quantitative restriction on biased stretches from the exact recurring arithmetic state. Challenge it against a slow competing term, a rational splice and a near-zero cancellation. Test a proposed bound against two representations of the **same** number to tell which inputs are intrinsic. Retain a rigorous obstruction if the state grows so quickly that the current prefix cannot control it.

**E4. Literature.** Investigate effective irrationality measures, digit complexity of automatic and morphic sequences, Mahler equations, G- and E-functions, lacunarity and transcendence, and precise rigidity results actually needed. Use primary versions and exact hypotheses. A proof that a number is not automatic, not eventually periodic, or not algebraic does not prohibit extreme sparse digits or vanishing density. Do not presume any blanket normality theorem for analytic values.

## F · Cross-base compatibility

Start with the same x in bases 2 and 3. Compare [all-radix discrepancy](../notes/phase60/w1-a-allradix-logpi-sol.md), [the current arithmetic input](../notes/phase88/Radices/SharedFibre.md), and [the dependent-base sharpness construction](../papers/candidate-s-radix-discrepancy-gap-v1/paper.tex). Keep separate the following objects.

- Two marginal orbits $\{2^m x\}$ and $\{3^n x\}$.
- The paired sequence $(\{2^m x\},\{3^{n(m)}x\})$ at comparable information lengths $n(m)=\lfloor m\log_3 2\rfloor$ or another explicitly justified synchronization.
- The semigroup orbit $\{2^m3^n x\}$ over a rectangle, including the slice $m=n$.
- The Cartesian product over all pairs of the two marginal orbits. A count on this last product may simply factor into the two marginal counts.

**F1. Cheapest tests.** Compare a long near-integer run at exponent m in binary and exponent n in ternary. The rational approximants with denominators $2^m,3^n$ are either equal or differ by at least $2^{-m}3^{-n}$. Derive the exact upper errors with signs and endpoint conventions. Include the equality case, offset periodic targets and noncoprime denominators. Identify the first regime not already excluded by ordinary rational approximation. A proof excluding only two runs longer than the full starting scales may already follow from known one-base input.

**F2. Simultaneous sparse regimes.** Test the conjectural incompatibility, then actively try to construct a counterexample. Study one shared sequence of near-synchronized sparse blocks, then lower and upper densities separately. Search for results on sums of digits in multiplicatively independent bases, simultaneous approximation, S-unit methods, invariant sets, intersections of missing-digit sets and normality in one base but not another. Compare direct elementary arguments to the precise strongest existing theorems. Verify whether a result concerns integers, real orbits, a.e. points, a specified point or a closed invariant set. Never infer that two small-dimensional sets cannot share a particular point, or that qualitative density of a joint semigroup implies a marginal frequency.

**F3. Arithmetic target.** Try an exclusion on the number or total length of large **joint** misses in comparable windows for a genuine logarithm. Investigate a common determinant for a mixed list of dyadic and triadic approximants. Track common divisors on disjoint rows and columns, and identify where replacing a single power of the base by the product of two powers loses the integer lower bound. Independently test a block-entropy or carry restriction on a common finite approximation. Compare genuinely coupled estimates with applying CC-90 twice. Rule out double counting the same exponent under dependent bases. Require a test on $2,4$ or $2,16$ where the new argument should not gain independence.

**F4. Decisive control and finite checks.** Compute certified sample windows for B's orbit in base 3, using exact geometric remainder bounds, and vice versa for a ternary version. Control both near-integer and cylinder-boundary errors. Do not interpret the absence of a visible pattern as normality. If the first differences are hidden by zero initial shells, use a smaller separately labelled fixture. Test affine copies with matched starting digits. A conclusion for a family of separate x's cannot settle compatibility for one x. Return a specific mathematical incompatibility, an example surviving the specified conditions, or the first missing joint estimate.

## G · Certified finite initialization and Lean

Design the smallest useful interface together with C and H. Start with a word or transition count, then extend to interval discrepancy or a finite Fourier menu. Use [prior Lean packing](../NormalityChecker/Phase56ClassicalRecurrence.lean), [Phase 88 formal transfer](../notes/phase88/Discrepancy/Lean.md) and [the previous counting controls](../notes/phase87/Visits/README.md). Reserve new Phase89Persistence and Phase89Certificate module names, coordinate with B and I.

**G1. Input certificate.** A record must contain the defining series or arithmetic rule, base, exact start, number of starts, word length and value including leading zeros, enclosure endpoints, strict/weak inequalities, tail proof, extraction algorithm and the phase convention. Give a decimal example and a binary example. Certify that a rational enclosure lies in one cylinder before emitting a digit. If it straddles a boundary refine it or give rigorous count intervals, including repeated endpoints. A prefix of length N does not determine the last $k-1$ starts of an overlapping k-word. Check carries at all-zero and all-maximal strings. Never certify extreme discrepancy from a finite alphabet histogram alone. For orbit intervals prove sorting, endpoints, uncertainty and any grid approximation error.

**G2. State and induction.** Specify a first valid index, a predicate on the inherited arithmetic state, its certified initialization and an explicit transfer rule covering all future scales. Prove the finite weighted update and a general propagation lemma in Lean. Prioritize a quantitative all-prefix bound from the floor-halving or retained-mass argument. Then instantiate at least one theorem with a real definition and an independently proved transition bound. Keep a formal implication and its arithmetic discharge separately named. A record containing all desired future facts as a field is unacceptable.

**G3. Strong negative controls.** Give two indistinguishable certified prefixes with opposite futures under the weakest hypotheses, then check exactly which stronger field of the certificate separates them. Include one off-by-one carry, a false small-precision claim, a dyadic-only drift and an incorrectly used asymptotic onset. Require the checker to reject corrupted inputs, including under Python optimization. Compare exact interval extraction with a second independently implemented rational calculation. Freeze stdout and hashes for small portable inputs. Use generated code only when the generator itself is checked.

**G4. Practicality.** Choose a moderate verifiable prefix before scaling up. Quantify memory, bit complexity and the certified margin obtained per additional digit. Report the prefix length that would be needed if constants permit a nonvacuous result. If an unknown constant prevents application at any given length, say so and identify the exact missing estimate. Attach ordinary, fatal-warning, axiom and kernel replay reports to new Lean work. No claim that a bootstrap applies to π merely because its conditional theorem compiled.

## H · Classical applications and owner-facing decisions

Use a table indexed by **number, representation, base, statistic, evidence and onset**. Work on actual numbers throughout. Before any search read [the four objectives](research-objectives.md), the applicable [benchmark schema](benchmarks/SCHEMA.md), CC-04, CC-05, CC-38, CC-76–93, GF-319, GF-322, GF-401, GF-464, GF-473, GF-530, GF-539 and GF-562 where relevant. Read the source statements at the pinned revision. These IDs are comparisons, not extra premises. Query existing arithmetic certificates read-only through the project skill if relevant. Missing catalogue access means unknown coverage. No production writes or unrequested search jobs.

| Literal target | First discriminating question |
| --- | --- |
| ln 2 | Can the initialized two-head or signed return state make a later deterioration more expensive than B permits? |
| ln 3 | Do the same bounds with a different exact logarithm center distinguish a generic numerical constraint from a logarithm-specific one? |
| π | Does the repeated-fiber input support an estimate keeping the real error or a coupling between the Machin and exponential representations? |
| arctan(1/2) | What survives when the Gaussian center is nontrivial? Does comparison with π change any exact loss? |
| e | Can factorial denominators, the true shifted tail or the continued fraction constrain a biased stretch? Check the known failure of the geometric-window route. |
| √2 | Can the quadratic relation retain information across digit blocks beyond the known approximation and balanced-ternary bounds? |
| Golden ratio φ | Test the quadratic identity and Fibonacci recurrence against the same statistic in integer radix and a natural representation. A simple representation in its own base is not integer-base evidence. |

**H1.** Give one genuine test per number and pursue the strongest routes in depth. Separate the previous quantitative baseline, any new upper bound on maximum deterioration, the new waiting estimate if any, whether the starting prefix was actually used, and the first gap. First attempt to prove a positive lower transition density or $D^+<1$ for one genuine binary orbit. By GF-322 these are connected. For weaker wins seek a better asymptotic count, a nontrivial interval envelope on every later scale, or a gain conditional on a quantitatively stated new arithmetic estimate. Report the obstacle if there is no gain.

**H2. Important distinction.** A theorem of the form “from every sufficiently large N” is a genuine asymptotic result but not necessarily an effective certificate for a chosen starting N. A statement that a single digit is frequent in one base need not imply normality or answer the standing question about a specified ternary digit. Do not upgrade BC, BF, OB or EOP status from conditional results. Do not conflate transitions, block diversity, entropy, discrepancy, positive frequency, convergence and the actual limiting values.

**H3. What to tell the owner.** Give a short plain-language account of how each surviving transition could occur, which mechanism the strongest arithmetic hypothesis prevents, and what would have to change in the arithmetic state to permit the next worse behavior. Include a side-by-side pair of certified prefixes and continuations. Label computed data, illustrative models and proven asymptotics separately. Avoid graphics that accidentally plot a lower bound with an unknown implied constant as an observed digit count. A negative result that rules out use of a whole class of purported certificates is a valid outcome.

## I · Independent continuing research

Run these as separate bounded workstreams with their own reviewers. They should not displace A–H or hold up H's assessment.

### I1 · Reciprocal-prime stabilization with the true numerator

Read [the two-class dichotomy](../notes/phase87/Natural/Arcs.md), [the Phase 88 certificate](../notes/phase88/Natural/README.md), [stabilization](../notes/phase88/Natural/Stabilization.md) and [the free-quotient control](../notes/phase88/Natural/Avoidance.md). Keep the increasing list of primes in its actual order. The target is irrationality of $U_b=\sum_j b^{k_j-1-S_{j-1}}/p_j$ for b = 10, where $k_j$ is the length of $p_j$ and $S_j$ the cumulative slot length. Do not substitute the classical decimal, a permutation, or a finite truncation. Re-derive the signed endpoints, including the first exceptional class.

Under rationality the minimum denominators $Q_k$ eventually equal $d/\mathrm{rad}(d)$ with d the denominator part coprime to b. Assume an arbitrary fixed candidate q and seek an impossibility of the **entire initialized numerator and carry recurrence** for all sufficiently late classes. Keep both the off-base primes and the exact base-power quotient. Check consecutive classes and matched partial tails. Isolate a single relation that does not merely telescope to the presumed rationality. Try to force arbitrarily large minimum denominators or exclude every stabilized q. Test any lemma with the Phase 88 quotient-flexibility examples. If it still admits opposite outcomes, stop this route and give the precise future input required. Larger finite minima or an average over orders are insufficient. Keep the prime-pool Fourier programme paused.

### I2 · A guarded nonlinear construction

Read [the guarded partition](../notes/phase88/Measures/README.md), [the old algorithm](../notes/phase88/Measures/Fixed.md) and [nonlinear image estimates](../notes/phase85/Efficient/README.md). Keep two distinct objectives.

1. For an existing selector, test whether the true label stream enforces rational escape within $O(\log q)$ shifted places for denominators coprime to three. A change of the stream ends this particular claim.
2. For a **new common selector**, seek joint absolute normality of $(X,X^2,\ldots,X^d)$ for every fixed finite d and irrationality exponent two with effective onset for all nonconstant rational-coefficient polynomials $P(X)$. Start with one class-zero X and $X^2$. Then diagonalize. Rational functions off poles are a stretch goal.

At a reserved late block, compare two separated enclosures of X produced by swapping the first two relevant labels. On a compact interval with $0<c\le|P'|\le C$ they give separated image intervals of controlled width. Use the guarded proof's small-denominator spacing with the **image** width, not the original width. Specify rational bounds on the derivative, monotonicity, image distortion and the integer cost of locating the threatened rational. Treat a critical point, an identically constant output, a pole and a sign reversal explicitly.

Resolve the apparent circle: the selector cannot wait indefinitely for an unknown output to be proved transcendental before its next choice. Try scheduled finite tests with certified derivative/pole margins, a default choice on undecided stages and a proof of eventual success from the independently retained normality or algebraic independence. Check every post-selected input claim against the countable effective schedule. For a fixed expression, prove the ratio of its successive guard positions tends to one and the cumulative guard cost stays within the true potential budget. Show how to compute an onset after stabilization, or state precisely where effectivity fails. Compare with the older cap-two and normal-field papers before claiming novelty.

### I3 · Joint powers in Lean

Use [the cubic assembly](../notes/phase88/Joint/Assembly.md), [joint bins](../NormalityChecker/Phase88JointBin.lean) and [joint normality](../NormalityChecker/Phase88JointNormal.lean). Target a single terminating selector whose X has jointly uniform powers through every fixed degree. First require a fully verified fourth-power case with all lower coordinates, mixed characters, negative coefficients, all observation bases and simultaneous boxes with unequal word lengths. Do not infer a new score from the previous stream.

Try a slowly growing degree menu, proving eventual inclusion, exact decision and prefix stability and re-estimating all energy, mesh and nonlinear remainder costs. Descend on degree **on that same history**. A vanishing derivative of a nonconstant integer polynomial at X would give a lower-degree relation, contradicting the already obtained joint modes or fixed nonzero constant derivative. Avoid pre-assuming algebraic independence. Keep the degree-uniform Weyl criterion, the proof for a fixed maximum degree, the joint word transfer and any separate paper deduction distinct. A fourth-power marginal, or one algorithm for each d, is a partial result only. Do not identify a Lean selector with I2 absent an explicit proof. Report exact theorem types and the smallest remaining Lean predicate.

Keep earlier initialized Pell, ternary Stoneham, π/e branch, 4/11 plateau and relaxed-head programmes paused unless a newly verified input addresses their named obstruction. Quadratic comparisons in E and H must retain new state or stop.

## J · Literature, publication support and verified integration

### J1 · Prior art and private owner delivery

Start immediately with [the public status](../reviews/phase88/Publication.md), [verified public preprints](data/public-preprints.toml), [release ledger](../papers/alphaxiv-records.toml), [prior comparisons](../notes/phase88/PriorArt/README.md), [release history](../papers/RELEASES.md) and applicable private deliveries. Check current primary research before anchoring a novelty claim. Verify dates, exact versions, quantitative assumptions, theorem locators and what each extension actually changes. Keep source authentication, direct hypotheses, translated deductions, technical precedent and genuine gaps separate. State database and language coverage. Neither a negative search nor a Git date proves priority. Archive no protected full text in the public tree.

Reconcile actual new posts and pending decisions independently of old files. At Phase 88 handoff the proposed manual candidates were Discrepancy, Guarded, Visits and Neighbors. Counts v1.1 was a corrected alternative on hold for overlap and Counts v1.0 was superseded. Public status may have changed. Compare title, platform ID and version, license, date, exact PDF hash and any revised claims. Use public access only. A failed retrieval is not proof of absence. Keep the reciprocal random-order preprint distinct from the deterministic sequel and the classical prime decimal paper. Keep public links outside the tagged manifest if the actual release schema requires missing tags. Do not fabricate mappings, clear a safeguard or recommend duplicate submission.

Assess Phase 89 candidates after proof review. Give special scrutiny to the all-qualities limitation and a genuinely arithmetic persistence theorem. Compare them with GF-530, GF-626, the earlier discrepancy manuscript, the Phase 88 revisions and current external results. Prepare a full private manuscript for each distinct high-priority outcome that passes the audit. Prefer a revision where there is extensive overlap. If no new candidate qualifies, give the precise hold reason and the smallest mathematical repair. Keep all private material outside outgoing research history. Never overwrite a signed-off or posted edition.

Use a new local Phase 89 delivery beside the earlier owner folders, with an ordered START-HERE in HTML and plain text. For each selected paper supply TeX, references, reviewed PDF, two-page reader guide, claim and overlap ledgers, proof map, clean reproducible Hail builds, visual inspection and a checksum manifest. Check every external link, formula, PDF property, citation and guide locator against the final bytes. Include manual alphaXiv form values, a duplicate check, confirmed version-specific author decisions, a five-stage AI contribution worksheet and actual tool roles, plus a restrained Twitter/X draft and optional reply within 280 weighted characters with a link. Mark preprints accurately. Bundle outstanding decisions once. No API key, live publishing, account actions, outreach, social posts or acceptance of hosting terms. If preparing specialist questions, retain them as unsent private drafts with one specific request and a verified proof locator each.

### J2 · Shared sources and results library

One coordinator owns registry integration, benchmarks, common Lean units, generated outputs, review and receipts. Follow [AGENTS.md](../AGENTS.md), [registry schema](registry/SCHEMA.md), [benchmark rules](benchmarks/SCHEMA.md), [the reader](digest/README.md) and [the previous inventory and reviewer map](../notes/phase88/Integration/README.md). Reconcile proof pins before dependent merges. If a high-impact error is found, alert the owner promptly, preserve the affected claim and its correction in the audit, and recheck every dependent result and manuscript.

- Register each result with permanent ID, subject, exact quantifiers, evidence, scope, proof and typed relations. Keep the four rosters unchanged. Add relevant nonfinite result pointers to named benchmarks. Evidence categories are `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input` and `Open`. Respect the project's rules for unrefereed dependencies. No status upgrades based on experiments, conditional transfers or AI reviews. Preserve old formal baselines beside stronger written statements.
- Add a plain-language one-line `blurb` of at most 280 Unicode characters for every new result. Generate the complete registry, short digest, subject and phase routes, and static catalogue from the canonical records. Check IDs, links, anchor compatibility, digest size budgets and all old fingerprints. Review narrowly justified exceptions individually. Do not edit generated files by hand.
- Refresh the phase chronology, directions, graph, barriers, atlas, constraints, counts, benchmark pages, README survey and figures as applicable. Use the figure generator and inspect actual rendered mathematics and mobile layouts for changed formulas. Include the owner summary, controls, unsuccessful implications and remaining dependencies. Leave earlier verification receipts intact. Link Phase 88 in the chronology now, recording the later receipt-only step separately.
- Build an updated phase inventory, immutable reviewer map and two matching offline reader exports. Use the real main, old receipt and new dispatch as separate comparisons. Check no-script browsing, narrow widths, search, direct proof links, offline paths and selected public URLs. Keep local file URIs and private release details out of the public site, review and outgoing history.

### J3 · Required verification on Hail

Use detached full-history Linux checkouts with pinned dependencies, required tags, the intended Lean, TeX, Node and Python versions, and no Windows or WSL replacement. Preserve prior fixtures. Assign each new Lean module to exactly one build unit. Sync after changes to Audit.lean. Include fatal-warning compiles, public theorem types, exact remaining hypotheses, standard-axiom checks and kernel replay. No sorry, custom axioms, weakened tests or assumed future estimates hidden in structures. An implication in Lean does not discharge an analytic premise by itself.

For every new finite claim provide exact inputs, positive and failing controls, a reproducible checker and expected output. Run from a clean scratch directory via `python3 -I -B` and `python3 -I -B -O`, compare exit statuses, stdout and hashes, and verify negative controls. Do not rely on removable assertions. Use an independent reconstruction for consequential arithmetic. Report resource limits, comparison versions and unresolved boundaries.

Run the applicable generation and verification sequence. Re-run affected steps after substantive changes.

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

Use `scripts/reader_schema.py fingerprint` against the fresh dispatch baseline, the new inventory and map scripts in both modes, reader bundle checks, offline browser acceptance, regenerated-file comparisons and dedicated checker replays. Resolve online alerts by direct published-clause comparisons. Record unavailable versions and warnings. Do not silently relax timeouts or remove checks.

Commit integrated sources, append the running ledger through that pin, write `review/phases/89.html` and update affected sections following [the review instructions](../review/README.md). Verify escaped summaries, PDF anchors, public source links and archival boundaries.

~~~sh
python3 review/build.py --pdf
python3 review/build.py --check
~~~

Commit reviewed sources and outputs as **S**. Verify freshness at S and capture its full SHA in the shell variable S. Run `python3 scripts/refresh_proof_sources.py apply . "$S" --write`. Inspect and commit only the permitted proof-index delta as **C**. In a clean full-history checkout of C with that S value run

~~~sh
python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff
VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
~~~

Record clean entry and exit, hashes, timings, actual counts, warnings, skips, optional historical exclusions and any earlier failures and corrections. Repeat final site, reader, inventory and replay gates on the correct pin. Re-pin and verify if the source changes. Only after success commit `reviews/phase89/Verification.md` alone as the receipt. Prove its exact diff and audit every outgoing commit, including deleted and intermediate files, for credentials, private paths, release files, unintended CI changes, unrelated edits and sensitive material. Resolve any contamination without exposing it. Push only `research/phase-89-digit-persistence` with its receipt and confirm the remote SHA. No force push, changes to earlier branches or tag changes.

### J4 · PR decision

Refresh main and both prior PRs at close. If #28 is merged, verify actual content and ancestry including any squash, then compare Phase 89 with current main. If it remains open, produce a Phase 89-only comparison against its actual head and the full as-yet unmerged comparison against live main. Account for #27 without counting it twice. If either moved or closed unmerged, explain the correct base before proposing a new PR. Check history, whitespace, actual tree, conflicts, test status and reviewer links. A clean merge probe is not a test of a different merge tree.

Prepare a ready-to-paste PR packet with base, scope, theorem and barrier summaries, earlier dependencies, proof-reading order, tests, known limitations, rollback considerations and post-merge Pages checklist. Do not create or change a PR without separate explicit owner authorization. If later authorized, follow live T3 creation, linking and monitoring requirements. Do not merge or deploy. Verify pinned content separately from the hosted site and do not imply a PR refreshes Pages. No need to wait for approval to finish the verified branch.

## Mandatory final response

End with one self-contained response, even if the last work was editorial or administrative.

1. Answer the user's question directly. Can a computable number change statistical behavior after an enormous apparently balanced prefix? Which restrictions actually prevented it? Identify the smallest meaningful mechanism admitted and the strongest mechanism excluded. Distinguish the tested generator from a story about π.
2. Report B's all-qualities verdict and its exact quantifiers. State whether any proof used multiple independent bases, the true signed history or the specific exponential identity. Give at least one counterexample that survives and one proposed test that failed.
3. For each unchanged constant state the old baseline, new unconditional result if any, conditional result if any, finite observation, effective onset and open gap. Explicitly say whether a verified finite prefix now contributes to a permanent bound. Report intermediate-cutoff coverage and the strongest remaining obstacle. Separate frequency, discrepancy and normality.
4. Give the true natural-order reciprocal verdict, the guard theorem with exact selector identity, and the strongest joint-power statement in Lean. Supply one short readable summary per new registered result, strongest barrier and every benchmark change. Cross-model review is not independent human peer review. Finite checks certify only their stated finite facts.
5. Provide the ledger, digest, proof links, offline reader, reviewer map and receipt. Include a separate owner publication table with live URLs or local files, exact versions, decisions, AI and announcement routes and remaining blockers. State what was and was not sent.
6. Give dispatch, S, C and remote receipt identities, verification totals, errors corrected, skips and outstanding concerns. State the status of #27, #28, any new PR, main and Pages separately. Rank the next questions by mathematical value with first tests and stop conditions. Do not start Phase 90.
