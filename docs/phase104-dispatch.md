# Phase 104 · Moving tolerances, formal Fourier estimates and wider quadratic lifts

**Future research assignment.** Begin only on the owner's execution prompt. The lead question is whether one fixed Fourier decay bound still gives the sharp base-range law as the required accuracy increases with the sample size. The main assurance objective is an end-to-end Lean derivation of the actual forcing-event estimate at the original half-tolerance parameters. Work on those objectives independently.

[Phase 103 results](../notes/phase103/Results.md) · [Review and repairs](../reviews/phase103/Challenge.md) · [Receipt](../reviews/phase103/Verification.md) · [Owner replay](../notes/phase103/OwnerReplay/README.md) · [Directions](research-directions.md) · [Objectives](research-objectives.md) · [Registry](registry/SCHEMA.md) · [Benchmarks](benchmarks/SCHEMA.md)

## 1. Decisions and allocation

| Track | Research effort | Main decision | Useful narrower outcome |
|---|---:|---|---|
| A · Moving tolerance | 35% | Does GF-740 extend to a simultaneous shrinking-tolerance law under a single coefficient? | One direction, an explicit schedule class, or a uniform local comparison with a proved range of use |
| B · Formal composition | 35% protected | Can Lean prove the forcing probability from Fourier decay and then the summability chain at 13? | A real smoothed bracket, prefix or leakage theorem linked to the integrated tree, with its exact remaining interface |
| C · Threshold asymptotics | 15% | Can a sufficient coefficient decrease to zero with fixed ε, or is there a new opposing construction? | A quantitative saving or a rigorous obstruction for an explicitly delimited proof mechanism |
| D · Global algebra | 15% | Which global restrictions on odd moments survive beyond width four over ℚ(√7)? | A general necessary branch condition or a proved exclusion of a wider family |

These shares govern research. Protect verification, independent challenges, source comparison and cleanup separately. A and B proceed even if the other fails. Stabilize the core A proof before any stretch. Reward stronger mathematics and accurately verified links. There is no quota for records, computations or completed conjectures. If time opens, prioritize the fullest B composition and an additional adversarial read of the strongest new claim.

### Custody and scope

Read AGENTS.md, the current runtime instructions and this brief in full. Verify the launch prompt's local `research/phase-104-dispatch` commit, its tree and parent R103 using Git. Preserve the cleanup policy in its ancestry. Create or safely resume `research/phase-104-moving-tolerances` at the indicated starting revision. Do not branch from main or reset an occupied or dirty checkout.

| Anchor | Commit | Tree |
|---|---|---|
| Reviewed S103 | `b1ab26c8c57d681bb6cdc27b4dc6ab7640d3819b` | `86b28bcbed9990c8199bcac28ce5d4e4248f8f92` |
| Verified C103 | `7b2f078d3e5331209c5a41e62f909a1ef9128666` | `6b7d5de79dc110751f69cdfb94a1708aea49f767` |
| Receipt R103 | `57c1729f027ba480c211fdfee2679c20bb890e4c` | `1cc891c28c6813b1dc1cb3c8d3a0ab819382f198` |

Check the recorded S103 → C103 proof-index delta and the single addition `reviews/phase103/Verification.md` at R103. Record actual remote refs, tags, releases, PRs, Pages, worktree lists, disk usage, toolchain and baseline warnings. The closing inventory contains 1,045 statements, 388 barriers, 514 modules in seven units and 7,702 indexed declarations. Save fingerprints for all previous records and the permanent 50 BC, 27 BF, 15 EOP and 28 OB identities before edits. Preserve the Phase 100 freeze and all earlier public proof and private handover materials.

**Research only.** The only authorized external write on execution is the verified Phase 104 research branch push after its receipt and privacy gate. No account action, publisher activity, contact, upload, submission, license decision, PR action, merge, main change, tags, release, deployment, scheduled job, unrelated investigation or Phase 105. No change to existing manuscripts or release materials. Keep all private working arguments, administration, transcripts and host-specific information outside Git. Make public proofs fully reproducible without private inputs.

### Execution order and ownership

Use current project and provider rules. Before multi-child waves or after rate limits read the owner's routing guide and run the required subscription check. Inspect orchestrator capabilities before first delegation. Disjoint implementation and independent review delegation are authorized during execution. Use prepared worktrees and clear file ownership. Prefer reviewers from other providers. For Claude assignments prefer Claude 5.6 when available, never route it through Cursor. Respect refusals and actual provider constraints. No nested waves, polling loops or unrequested automation. Wait for completion notifications and report unavailable passes. Use Hail over SSH for Lean, Linux checks and TeX. Check available space, scratch mounts and quotas before large jobs. Stagger expensive builds to avoid the previous contention and timeout problems.

1. **Wave 0.** Open `notes/phase104/Results.md` with current decisions, assumptions and chronology. Give A0, A1, B0, C0, D0 and F0 only their individual first-pass problems and permitted earlier sources at R103. Obtain dated first answers before revealing the proposal, full brief, worksheets or another verdict. Freeze the independent claim types first. Record accidental exposure as informed work. If isolation is unavailable, say so and continue other work.
2. **Wave 1.** A owns `notes/phase104/Moving/`. Split the uniform comparison from the lower and upper applications after agreeing the interface. B owns `notes/phase104/Brackets/` and distinct Phase104Bracket, Phase104Noise and related modules. C owns `notes/phase104/Cancellation/`. D owns `notes/phase104/BranchValues/`. F owns the replay consumer. The coordinator alone integrates generated files, unit registration, shared imports, review, registries and final gates. Give every worker a reachable pin or complete approved patch. Treat all suggested arguments as candidates to falsify.
3. **First checkpoint.** Report A's strongest uniform estimate with all constant dependencies, the first actual B theorem that compiles at the correct scope, C's measured exponent saving or precise loss and D's first unproved implication. Make and record go/no-go decisions per route. Continue without pausing for routine choices. Stop an exhausted route and pursue the independent routes.
4. **Wave 2.** Independently reconstruct the load-bearing mathematics. Freeze the exact sources under review. Request a hostile audit and an independent proof-to-type comparison. Supply original briefs, objections and repaired sources in fresh rechecks. Resolve, narrow or withdraw all blocker and major claims. Preserve dissent, rejected routes and exact counterexamples with meaningful scope.
5. **Wave 3.** Complete the evidence matrix, owner replay, integrated checks, receipt, research push, anonymous public reproduction and two-host cleanup. The coordinator is responsible for abandoned child worktrees and scratch throughout the phase.

## 2. Mathematical contract

Use integer bases $b\ge2$, $N$ fractional parts of $b^ix$ for $0\le i<N$, terminating expansions and half-open intervals. Star discrepancy tests initial intervals. Extreme discrepancy tests arbitrary intervals. Convert deficits to positive excess on circular arcs with the endpoint convention justified. Equality at the tolerance passes. The first failing trial $J(N,e)$ in a predetermined injective list starts at one, with infinity permitted. Natural order $b_j=j+1$ identifies this index with the last passing consecutive base endpoint. The letter e denotes tolerance here. Use natural logarithms.

For a Borel probability μ on the circle use the eventual bound on the supremum of integer Fourier magnitudes
~~~math
T_\mu(H)\le C_\mu\exp(-c\sqrt{\log H})\quad(H\ge H_\mu),\qquad
I(e)=\inf_{0<p<1-e}D_{\rm KL}(p+e\Vert p).
~~~
A real-line measure may be projected to the circle with a proved correspondence. No absolute continuity is assumed. Track the coefficient c separately from the prefactor and onset. Its position before the measure, slack, schedule and sampled point matters. A finite coefficient for all sufficiently small fixed tolerances gives no quantitative onset for a moving tolerance by itself.

Write $s_N=N\epsilon_N^2$ and distinguish, for each instantaneous test,
~~~math
J_{\rm frozen}(N)=\inf_{m\ge N}J(m,\epsilon_N),\qquad
J_{\rm moving}(N)=\inf_{m\ge N}J(m,\epsilon_m).
~~~
Do not interchange these infima. Two instantaneous and two frozen indices recover the four original tests at a varying prescribed tolerance. Report the two moving versions separately. For fixed N an increased tolerance makes the first failing index nondecreasing.

**Primary A target.** At c=1600, for every such measure and every predetermined countable collection of injective lists, seek one event of full measure on which every sequence of positive tolerances tending to zero with $s_N/(\log N)^2\to\infty$ satisfies, for every prescribed list and each discrepancy type,
~~~math
\log J(N,\epsilon_N)\sim 2s_N,\qquad
\log J_{\rm frozen}(N)\sim 2s_N,\qquad
\log J_{\rm moving}(N)\sim 2\inf_{m\ge N}s_m .
~~~
The last denominator can be replaced by $2s_N$ when the tail infimum is asymptotic to $s_N$, in particular when the scale is eventually nondecreasing. Tolerance monotonicity alone does not suffice. If only preselected schedules can be proved, label that result and its distinct exceptional-set quantifiers. No adaptive choice of base list.

**Stretch A target.** Try $s_N/\log N\to\infty$ with the same c and quantifiers. Compare with the [Phase 93 Lebesgue treatment](../notes/phase93/Frontier/Shrinking.md). A law for smaller tolerances on a different measure class is a separate result. Make no claim of an optimal logarithmic boundary. A concrete test schedule is $\epsilon_N=N^{-1/4}$, for which the proposed logarithmic growth is $2\sqrt N$.

## A · Moving tolerance under critical decay

Read [GF-740](../notes/phase103/Thresholds/README.md), [loss ledger](../notes/phase103/Thresholds/Losses.md), [sparse alternative](../notes/phase103/Thresholds/Sparse.md), [GF-729 lower](../notes/phase102/Lower/README.md), [upper](../notes/phase102/Upper/README.md) and the [partner count](../NormalityChecker/Phase102Partners.lean). After independent answers, examine the two private moving-tolerance proposals as unverified arguments. Rebuild from definitions. Do not cite private text as evidence.

### A1 · The uniform comparison is the first gate

Write $m$ for local length, $s=m\epsilon^2$, $\delta=m^{-12}$, $0\le t\le8\epsilon$, $\alpha=\exp(t)-1$, $Z_v(t)=1+\alpha v$. Retain local times $i=2,\ldots,m-1$ and index them by $j=i-1$. Treat progressions $b^{a+di}$, integer $a\ge0$, $d\ge1$, on the original x. Keep the same x in both rows for pair estimates. Use the Phase 103 bandwidth $m(m^{14}-1)$ and the same good-pair condition at $H=\lceil e^s\rceil$ where used.

Seek the exponential moment divided by $Z_v(t)^{m-2}$ equal to $1+O_\mu(m^{-8}+\exp(-9\sqrt s))$, and a corresponding product estimate divided by $Z_v(t)^{2(m-2)}$ for a good pair. Check uniformity for $0<\epsilon\le10^{-3}$, $s\ge1$, all required v, t, starts and steps with $d\log b\ge s/5$, $b^d\ge m^{20}$. State a weaker valid domain if necessary. The upper direction needs a summable relative error at the forcing horizon. A bounded upper ratio suffices on split lower-side blocks.

1. Give an independent proof of the effect of the finite noise on the original joint distribution. For early blocks starting at $L\le(\log m)^8$ test the enlarged and eroded arc indicators with the noise already inserted. The one-coordinate absolute sum should cost at most $1+C\alpha\log m$ after filtering. Check the prefix charge $O(\alpha L\log m)$, product means, clipping and coverage of wraparound. A truncated Fourier series of a discontinuous indicator is not a pointwise upper bracket.
2. For later blocks use the positive weighted construction. Recheck $34\alpha L+O(\log^2m)$ per block and the aggregate relative flag cost without any $1/\epsilon$ or $1/v$ in hidden constants. Keep the time-dependent translation fixed before sampling. Multiply across branches only after respecting their weights. Audit every big-O in the previous proof for dependence on m, s, ε or v.
3. At the final occupied block all later means have to cancel exactly. Test the one-row cost $680\epsilon L$ and pair cost $1360\epsilon L$ plus the actual remainders against the available decay. Inspect L=1, the change of method, the last partial block and $s$ near its minimum. Sum over powers of two without a full factor m. Charge leakage once at the joint event scale. A shrinking absolute error alone cannot replace a relative estimate.
4. If the proposed comparison fails, isolate the first loss and try a modified cutoff, a stronger scale condition, or the independent factorial construction with its own errors. A proof for all $\epsilon_N=N^{-a}$, fixed $0<a<1/2$, or an explicit more restrictive range is valuable. Never substitute a fixed-tolerance result with an unspecified onset.

### A2 · Lower side and all base sizes

At global N let $S=N\epsilon^2$, $z=\log b$, $u=z+6\log N$. For $z\le S$ test $d=\lceil40\log N/z\rceil$ and $m_0=\lceil2u/\epsilon^2\rceil$. Split by progression and absorb the remainder into the final full block only when the progression is longer than $m_0$. If $d>1$, prove that $du=O((\log N)^2)$ uniformly, and give a common cutoff for $S\ge A(\log N)^2$ guaranteeing that every such progression splits. For $d=1$ distinguish intact and split. If $z>S$ take the whole horizon. Track all floors, minimum local s and omitted indices. Do not assume uniform decay for a pushed-forward law without proof.

Prove the per-arc bound $O_\mu(\exp(-m I(\epsilon)))$ with uniform constant. Pay for outward rounding and the two removed observations at the original strict threshold. Use the weighted average of the full progression blocks before any omissions. Sum the split costs over all bases, blocks and grids. Sum intact and large cases over the first $\lfloor\exp((2-\rho)S)\rfloor$ trials. Require a summable total even after the tolerance grid factor in A4. Freeze $0<\rho<1$ independently of N.

### A3 · Upper side and dependence on slack

Use the minimizing p, tilt τ, $q_t=p\exp(t)/Z_p(t)$ and the GF-740 truncated weight at the exact original count. Test $t=\tau+(\rho/32)\epsilon$ and band radius $a=(\rho/32)\epsilon/32$. Prove all nearby tilts remain in range. Verify the interior margin after losing the first two observations, the two omitted weighted tails and the cap exponent at most $(2+\rho/2)\epsilon^2$ once $\epsilon\le\epsilon_\rho$. Recheck every constant in the binomial entropy comparison.

Keep bases at least $\lceil\exp(S)\rceil$ in the first $\lceil\exp((2+\rho)S)\rceil$ trials. Verify the actual bandwidth condition in GF-730. Require that the pair comparison is relative to the same shared-point experiment. Charge diagonals and poor pairs at one cap times one first moment. Subtract the actual squared mean. Audit the proposed no-success cost
~~~math
O_{\rho,\mu}(N^{-8}+e^{-9\sqrt S}+e^{-c_\rho S}+N^{47}e^{-\rho S/2}).
~~~
In particular, a fixed gap between λ and I cannot be assumed as ε tends to zero. If the rate comparison holds only in probability, report that limitation.

### A4 · Quantifiers, persistence and the optional stronger gate

At each rational slack use $\epsilon=\sqrt{j/N}$ on a deterministic grid with $A_\rho(\log N)^2\le j\le\epsilon_\rho^2N$. Account for at most N choices before applying Borel–Cantelli. Intersect over slacks and prescribed lists. For arbitrary schedules squeeze by adjacent grid points after constructing the common event. For frozen persistence prove availability of the same grid argument at every later m with the original $\epsilon_N$. For moving persistence preserve the tail infimum. Test decreasing step schedules where the future infimum is much smaller than the present scale. Handle any infinite values.

**Stretch after the main comparison.** To remove one logarithm, test high even moments for bases through $N^{40}$ under a bounded-variation transfer-operator decomposition, followed by a Fourier comparison after an initial offset. For larger bases test step one alone. For the upper estimate test omitting $\lceil\log N\rceil+1$ observations only from the auxiliary test to increase the Fourier separation at early coordinates. Recompute the prefix index, threshold and cap. Verify padding by zeros in the GF-730 count. Require summable errors with a grid of size N and $S\ge A_\rho\log N$. Keep the original two-site proof available independently. A proof for $S\gg\log^2N$ with a sufficiently large explicit constant must not be conflated with one at every positive constant or at order $\log N$.

## B · Derive the actual smoothed-event probabilities at coefficient 13

Protect this work even if A succeeds or fails. Operate at fixed tolerance one half, with the original schedules, threshold and coefficient 13. Neither the sharper written coefficients nor the small-tolerance theory are inherited formal conclusions.

Read the [flag proof map](../notes/phase103/Flags/README.md), [H-64 to H-81 definitions](../notes/phase103/OwnerReplay/Expected.md), [supplement](../notes/phase103/OwnerReplay/Supplement.md), [integrated flags](../NormalityChecker/Phase103FlagClosure.lean), [terminal comparison](../NormalityChecker/Phase103FlagTerminal.lean), [common-point integral](../NormalityChecker/Phase103FlagOrbit.lean), [variance](../NormalityChecker/Phase103FlagVariance.lean) and [conditional transfers](../NormalityChecker/Phase102Transfer.lean). Establish the exact implication graph before coding. Identify each hypothesis that still needs a producer. Preserve all old statements and public IDs.

### B1 · Brackets and noise

1. Put $n=N-2\ge100$, keep the minimizing p, $h=\lfloor N(p+1/2)\rfloor+1$ and $a_N=\Pr(\operatorname{Bin}(n,p)\ge h)$. Forcing uses the half-open arc $[0,p)$, level 5, flag constant 25. Covering uses an arc of length v, level 7, flag constant 100 and threshold $\lceil N(v+1/2)-4\rceil$. Keep the two discarded sites in the denominator of the original test.
2. Freeze an independent type for the actual single-row success probability before implementation. Use the exact stopped branches, labels, weights and translation under which the integrated estimate was proved. Prove the pointwise sandwich first for one stopped branch and then for the aggregate. Treat possible, certain, flagged, early impossible and early certain cases. Check wraparound, rotations, endpoint support and the last level. Do not assert rotation invariance of μ or disjointness of overlapping hats.
3. Construct the normalized nonnegative polynomial noise of radius $N^{-12}$ and bandwidth $N(N^{14}-1)$. Prove the normalizer, finite spectrum, coefficient bounds and leakage for one and two rows. State the independent shifts above a single x, with their measurable probability law. Prove convolution and integration interchange using the actual hypotheses. Keep the correct phase sign. Attach terminal length perturbations using the same h and charge joint leakage once, even relative to $a_N^2$.
4. Start with one explicit branch family and a consumer comparing the shifted sample against the unshifted event. If this fails, localize the mismatch in definitions before extending the library. A theorem about a separate product of independent original samples would miss the intended claim.

### B2 · From prefix to probability

- Prove the through-every-time budget for actual realized leaves, including early stops, flags, unfinished refinements and weights. The retained time index in H-80 is the original power minus one. Instantiate the [budget and layer](../NormalityChecker/Phase102Sharp.lean) and [parameterized version](../NormalityChecker/Phase103ThresholdLayer.lean) with the actual cutoffs, inclusive prefix and separation at the last occupied time. Verify the relative zero-product factor on the nose before summing layers.
- For each sufficiently large N, strive to show uniformly for $b\ge\lceil\exp(N/2)\rceil$ that the forcing probability is $a_N(1+O_\mu(N^{-8}))$. A different summable **relative** error rate is useful if the full composition is recomputed. Obtain the good-pair upper comparison with $a_N^2$ while keeping x the same in both rows. Pay for the exceptional pairs using H-57 and the single upper bound, including the diagonal. Instantiate H-81 and sum the actual no-success measure through the ceiling prefix.
- Independently handle the covering estimate beginning at $\exp(6N/25)$, the earlier small-base blocks, integer progressions and the summable floor-prefix bound. Inspect every use of a pre-existing universal-decay theorem. A coefficient of 13 cannot be used as an arbitrary coefficient. Compose the two inputs with GF-732 and record scope at every stage.

**Milestones.** Report separately pointwise brackets, normalized noise, integrated per-leaf comparison, realized budgets, one forcing event, good pair, small bases, `LowerInput`, `UpperInput`, four limits and countable transfer. Aim for the full Lean law. The protected narrower deliverable is the strongest genuine link between the actual tree and original shared orbit with a relative bound. A proof accepting the missing estimate as an input stays conditional. Stop extending a route that loses the zero-mode normalization or establishes only additive inverse-polynomial error at an exponentially small target. Use model-independent components to close other real gaps.

## C · Can the sufficient coefficient decrease with tolerance?

Keep ε fixed first, with c chosen before the rate slack. Use separate infima for lower, upper and full-limit thresholds and for each test. For natural lower and full thresholds [GF-689](../notes/phase95/Critical/README.md) supplies the floor $\sqrt{I(\epsilon)/\epsilon}\sim\sqrt{2\epsilon}$. The established paper ceiling for small fixed tolerances is 1600. Neither a sufficient coefficient nor an infimum implies endpoint behavior. The lower examples do not by themselves settle the upper-only threshold.

1. Freeze a precise last-block inequality from GF-740. At $\log b\asymp\epsilon^2N$ the available exponent is of order $c\epsilon N$. Test recovering a factor tending to zero in the order-$\epsilon N$ relative cost. A bound of order $\epsilon^{3/2}N$ would match the scale of the floor at this layer. It must also hold through the earlier layers with an adequate error budget. Track normalization, degree, prefactor, interval lengths and all slack dependencies.
2. Try cancellation before the absolute sum. One route is to pair occupied frequencies and use a positive semidefinite matrix of Fourier differences. Write the actual entries, diagonal and eigenvalue or quadratic-form bound and control leakage to small differences. Another route is cancellation averaged over bases. Show that the integrated cost really pays for the list union and the exceptional pairs. Name any restriction to natural order, individual arcs or one direction. Do not erase a diagonal loss by counting the same average twice.
3. Independently try to refute the desired scaling. Check [GF-699](../notes/phase96/Saturation/README.md), [GF-711](../notes/phase97/Structural/README.md) and [GF-733](../notes/phase102/Sharpness/README.md). A lower bound on a particular positive majorant or its absolute Fourier mass limits that technique only. To constrain the actual threshold supply a positive normalized law with the complete critical tail and positive exceptional limsup mass, preserving earlier events through the limit. The old joint early-count and negative-part premises are incompatible under uniform positive critical decay.

Accept a proved $o(1)$ sufficient coefficient, a new counterexample scale or a genuinely broader mechanism obstruction. If a gain occurs only on the last block, record the remaining small-base, prefix and rate-slack charges. Stop if only constant tuning remains, if the input assumes unproved square summability or random phases, or if a relaxation is mistaken for the original problem.

## D · Beyond width four in quadratic trace autocorrelations

Use [GF-728](../notes/phase101/TraceSeven/README.md), [GF-734 and GF-735](../notes/phase102/TraceSeven/README.md), [GF-741](../notes/phase103/Lifts/README.md) and their challenges. Write $K=\mathbb Q(\sqrt7)$, $\pi=\sqrt7$, and $A(Y)=g(Y)\bar g(Y^{-1})$ for nonzero Laurent g over K. Put $M_n=[Y^0]A^n$. Combine repeated positions, translate and scale to minimum valuation zero. Justify normalization by a common step. Width is extreme exponent difference after the stated normalization. It differs from support size and from width after reduction.

**Target.** For support contained in six consecutive progression positions, decide whether some positive odd moment must be nonzero. The first new case is width five. A general necessary condition for odd cancellation or a proof excluding the previous ±4 reduction with a new conjugate lag pair is independently worthwhile.

1. **Global test.** Reconstruct the small-root product and joint-monodromy exchange identity at general pole order. Test whether any finite branch value without a negative partner forces a nontrivial normal subgroup preserving the small and large sets separately. Verify the projection and conjugation steps with multiple critical values, the correspondence between blocks and rational factorizations, both possible pole configurations and dilation. A set-level symmetry statement need not control ramification multiplicities or imply symmetry of the coefficients.
2. **Local-to-global test.** For actual outer lags ±5 of higher valuation with reduction $Y^4+Y^{-4}$, locate the unit critical points and the first two escaping roots. Use a justified Newton-polygon or rescaling argument in a common valued extension. Compute the scaled critical values and compare with their negatives. Distinguish coefficient conjugation and residue reduction, check nonsimple possibilities, coincident values, poles and embedding choices. Challenge the private sketch after D0. Do not assume preservation of the old degree-eight action.
3. **Exhaust the actual residue cases.** Normalize every reduction of width at most five, allowing vanishing end terms, arbitrary shifts, shorter reductions and equivalent scalings. Use the earlier Cartier identity, parity bookkeeping and an all-orders certificate where necessary. Require independently checked enumeration and a certificate of completeness. Width-five residue survivors need separate attention. A finite moment sieve can eliminate a candidate with a nonzero witness, never certify all zeros by exhaustion of an arbitrary prefix.
4. **Scope.** An all-orders survivor modulo seven or through every finite precision is a local result. Require an exact polynomial over K, proof of the conjugate autocorrelation and all odd moments for a positive characteristic-zero solution. A base construction, tails and actual discrepancy would need additional arguments. No field-wide claim from bounded width or from one particular reduction. Stop expanding the scan if additional critical points cannot be controlled. State the first unsupported global implication and whether the proven mechanism survives wider support.

## E · Research integrity and source checks

Make bounded, current comparisons against primary literature for the genuine new claims. Compare shrinking discrepancy for Lebesgue and singular measures, lacunary high moments and maximal inequalities, conditional averaging, Fourier brackets and algebraic moment/monodromy criteria. Record statement, reference, version, status, exact hypotheses used and access gaps. No global priority claim from a failed search. Keep a compact source-to-claim table. Use the project's current evidence labels. Finite facts and stability checks remain finite. A substantial written argument remains a paper proof even when its inputs or outputs have nearby Lean links.

### E1 · Bounded arithmetic tensor geometry applicability check

The owner asked about the current public arithmetic tensor geometry releases. Include one short, read-only mathematical relevance assessment within E. No new major research package, download of entire outside projects or outside proof replay is required. Keep the main proofs independent. Read the relevant statements and version history, including the following sources where available.

- [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) and the [Family 382 statement map](https://github.com/openai/math/blob/main/lean/docs/382.md), particularly curve-period approximation and the integer subspace theorem.
- [Simultaneous adelic comparison](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026) and [projective-line height estimates](https://github.com/openai/math/tree/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026).
- [Arithmetic tensor curve guide](https://github.com/openai/math/tree/main/preprints/The-arithmetic-tensor-curve-December-30-2026/guide) only for a stated theorem with relevant uniformity. Check [history](https://github.com/openai/math/blob/main/history.md) for updates. Use immutable source pins for any actual dependency.

Compare against [Phase 65 joint digits](../notes/phase65/w1-add-schanuel-joint-opus.md), [Phase 94 sources](../notes/phase94/Periods/Sources.md), [Phase 95 period audit](../notes/phase95/Periods/README.md), GF-555, GF-560 and GF-679–680. Separate a comparator challenge specification, a supplied solution, the outside host's claimed checks and any actual local replay. Label unrefereed inputs as such. No benchmark or status promotion from this screen.

Test two specific implications. First, for a fixed admissible period x, do simultaneous estimates for $x,\ldots,x^d$ at $q=b^n$ exclude aligned near-integer runs beyond the project's existing proportional-window or repeated-block statements? Write the resulting inequality in n and run length, check all degree, height, exponent and onset dependencies, and compare to the stronger available subspace conclusion. A bound at fixed d cannot be silently iterated with d growing. Second, can an actual tensor with integral entries encode a new incompatibility among the real and local conditions in D, or a signed block estimate in C? Identify the places, tensor powers, shared indices, norms, height and output inequality. A common word such as frequency or monodromy does not give the required correspondence.

Deliver a short verdict for each use, with the strongest valid consequence, prior overlap and the first missing estimate. Stop if the conclusion controls isolated approximations but supplies no new joint arithmetic estimate, or if no concrete tensor construction gives a gain. Do not reopen ln 2 or claim that irrationality exponent two, transcendence or algebraic independence forces digit normality. Keep [the initialized input screen](../notes/phase103/Transfer/README.md), scattered queries, P versus NP, A007846, prime order, Champernowne and unrelated investigations paused.

## F · Verification, independent statements and owner replay

Work from the [Phase 103 consumer](../notes/phase103/OwnerReplay/OwnerReplay.lean) and [manifest](../notes/phase103/OwnerReplay/manifest.json). Extend the public command via a versioned consumer or additive implementation. Preserve the previous command at its own lock. Baseline is 81 headlines and four controls, 84 distinct propositions, 85 definition checks, 150 project module replays, 67 rejected mutations in 63 groups. Compute actual scope afresh. Preserve all inherited conditional premises unless an additional theorem truly discharges them. Check shared definitions, sign, theorem types, index conventions and dependency closure.

An independent reader should write expected claims before inspecting the implementation. Compare entire types, check definitions and verify only subsets of `propext`, `Classical.choice` and `Quot.sound`. No placeholders, unsafe shortcuts, suppressed dependencies, weakened assertions or hidden warning exemptions. Separate the historical Phase70Cosine warning. Track hypotheses in each consumer, especially relative error, time mapping, measure prefactor, stopped-path weights, noise bandwidth and the distinction between the two summability inputs.

Test relevant adverse controls. Include a fixed-ε onset substituted for a uniform bound, failure to charge the grid factor, $s_N$ substituted for the future infimum on a step schedule, one count at the wrong horizon, wrong frequency shift, one independent x per row, leakage per leaf, loss of the zero-mode factor, a mismatched binomial threshold and a local lift promoted to characteristic zero. For each mutation require the intended diagnosis rather than an unrelated parse failure or timeout. A rejected changed type need not be mathematically false.

Reproduce consequential finite calculations with exact integers or certified interval bounds. Give independent mechanisms for decisive examples, clear fixture inputs, outputs, scope, negative controls and smaller failing cases. Run each new checker under `python3 -I -B` and `python3 -I -B -O` on Hail and compare exit codes, stdout and stderr. Check prior fixtures where a conclusion depends on them. Do not use numerical agreement to decide an asymptotic or infinite question.

A separate public-source reader reconstructs each prospective headline without access to private proof memos. Require actual proof, dependency and version locators. Reissue repaired claims to a fresh reviewer with original brief and objections. Distinguish independent derivations from informed review and record unavailable assignments. Automated review and Lean checking are not independent human peer review. No formal status for a moving-tolerance theorem follows from a proof at tolerance one half.

## G · Integration, verification and reproducibility

The coordinator owns the final integration. Apply the phase-close rules in AGENTS.md. Keep the public tree focused on mathematics and reproduction. Retain physical logs, private manifests, review administration, private inputs and any publication impact note outside Git.

1. Update the dated results and assumptions ledger, challenge reports and actual evidence labels. Register major results once in the correct family, with permanent IDs, groups, quantifiers, narrowly typed relations and an accurate blurb within 280 Unicode characters. Add genuine barriers only with scope, mechanism, witness and exclusion. Keep proved statements separate from open questions and exploratory attempts. Link relevant nonfinite records to benchmarks. Mathematical status changes require a theorem meeting the exact field, base and quantifiers. Report evidence changes separately.
2. Add the Phase 104 record, modules, folders, review and available receipts using project conventions. Do not create dangling references to the future receipt. Preserve earlier receipts and list all 1,045 baseline results in the fingerprint reconciliation, with a reviewed exception list for genuine corrections. Check all existing 388 barrier IDs, the four rosters and relevant external inputs. Refresh the research directions and affected hand-written counts. Leave the centennial retrospective as a historical document. Update the readable README survey only as needed. Respect actual byte and word caps, inspect any changed formulas at rendered widths and avoid editing generated products by hand.
3. On Hail verify pinned tools, full history, dependencies, noninteractive PATH including Elan and Node, time and disk budgets, clean worktrees and isolated outputs. Integrate new modules into one build unit each. Run sync again after changes to Audit.lean. Prefer the existing toolchain and document any unavoidable difference. Run the following as applicable to the integrated work, with the project instructions taking precedence if commands have evolved.

~~~bash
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

Compare published statements before changing any review status. Check the actual Lean unit graph, declaration index, atlas, reader schema, site links and evidence paths. Exercise every new module with `lake build --wfail`, `lake env lean -DwarningAsError=true` on the appropriate source or consumer, and `lake env leanchecker -v`. Exercise the full public import closure. Derive counts from actual outputs.

4. Follow [review instructions](../review/README.md). Record the actual integration pin in the review ledger, update `review/commits.tsv`, write `review/phases/104.html`, revise affected sections, build the PDF on Hail and check the generated review. Inspect the changed pages, 320px site with and without JavaScript, search, formulas, links and offline reader. Produce two clean byte-identical reader exports. Compare incremental and cumulative reviewer maps. Check root and phase summaries for overclaims and stale status counts.
5. Run a privacy and scope audit before pinning. Freeze reviewed sources as S. Verify review freshness at S. Run `python3 scripts/refresh_proof_sources.py apply . "$S" --write` and commit only the permitted lock delta as C. Capture actual file names, commit and tree IDs. On a clean detached full-history checkout of that **exact C**, set S and C to the independently recorded full hashes, use fresh writable output locations outside the tree, and run the complete final gate.

~~~bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
test "$(git rev-parse HEAD)" = "$C"
test -z "$(git status --porcelain)"
python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff
VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
OUT="$(mktemp -d)/replay"
bash scripts/owner_replay.sh --expected-rev "$C" --run-negative-fixtures --out-dir "$OUT"
test -z "$(git status --porcelain)"
~~~

Repeat the specific new gates and independent checks on the final sources. Test the advertised owner command with ordinary defaults too. Log versions, timings, actual tests, expected fixtures, excluded optional verifiers, warnings, skips, repaired failures and SHA-256 digests. Require zero unexplained warnings, failures or skips. No weakening tests or hiding phase-specific exclusions. A source or lock change after the gate requires new pins and a fresh full run. Another commit with equivalent files does not substitute.

6. Only after success, add `reviews/phase104/Verification.md` alone as receipt R. Check parent C and the single-file diff. Scan the full outgoing history, commit messages, intermediate blobs and receipt for privacy, credentials, paths and unintended files. Check cumulative and incremental differences and integration feasibility against live main without modifying it. Push only `research/phase-104-moving-tolerances` at R without force. Confirm the remote identity and immutable anonymous access to C, R, proof files and the receipt. Never publish the dispatch branch separately.
7. A fresh operator uses an unused anonymous public clone detached at C, documented prerequisites and the public command, with no private files or project build products. Record the dependency cache status and compare semantic statements, hypotheses, axioms, definition checks, controls and results with the pre-push run. Store post-push evidence privately and record it as post-push. Report any failure as a reproducibility blocker. Do not backdate the receipt or rewrite a pushed pin. Clean only owned scratch, checking absolute paths and Windows junctions before cleanup.

## H · Cleanup and the owner handover

**Mandatory at the end of each assignment.** Take an initial inventory of worktrees, free storage and owned scratch on Windows and Hail. Maintain an ownership ledger through every wave. Give the coordinator reachable commits or complete verified patches and archive unique evidence privately before retiring a worktree. Every agent retires its own workspace once dependent work is complete. The coordinator cleans up abandoned work after failures or cancellations. Keep only the primary checkout, active work, shared dependencies, essential sources, compact verified receipts and the requested final reader. Respect any earlier unreleased research and manuscript holds.

Inspect the path, repository identity, branch, reachable HEAD, staged, unstaged, ignored and untracked content, nested repositories, jobs, locks, mounts and links before removal. Preserve branch refs. Detach junctions and symlinks link-only. Use `git worktree remove` on finished, verified paths, without force. Safely retire redundant checkout copies, intermediate sites, anonymous replay clones and isolated Hail builds after verification. Never delete a sole copy, another job's work, the primary checkout or a shared cache. Verify the final worktree lists and free space on **both** hosts. Record a finished-tree exception only for exceptionally valuable evidence that cannot be preserved otherwise. Report any safety blocker with precise path, reason, owner and next action. No automatic cleanup jobs. Keep post-push cleanup evidence in the private handover without rewriting C or R.

Deliver a private Phase 104 handover and one offline reader alongside the existing deliveries. Include a short start page, a decision sheet, an assumption and constant ledger, challenge outcomes, exact public proof links, commands, digests, scoped negative results, the post-push comparison and a cleanup receipt. No publication package.

### Final report in this order

1. **Did a moving-tolerance theorem survive?** Give the weakest proved scale condition, coefficient and measure class, and exact order of quantifiers. State each direction for instantaneous, frozen and moving persistence and for natural and predetermined lists. Explain the difference from GF-740 and the Lebesgue result. Give an example and the strongest failed simplification.
2. **What now follows in Lean from decay alone?** Give a short tested public command, new declaration names and exact premises. Report the real one-arc comparison, shared orbit, pair, small bases and both summability inputs separately. State explicitly whether the complete law at 13 replays. Map every remaining paper step.
3. **Does any sufficient coefficient tend to zero?** Give the best bound, order, uniformity and bottleneck, separating threshold infima, endpoint attainment and technique-specific limits.
4. **How far did the algebra extend?** State the normalized width and lag conditions, finite and infinite parts of the proof, branch-value symmetry result, exact field scope and any open family. Explain whether any statement concerns ordinary digits of an unchanged classical input.
5. **Does arithmetic tensor geometry help?** Give a short reader-facing verdict with precise theorem links, genuinely new conditional consequences or overlap, and the first missing inference. Identify each unrefereed or unreplayed dependency.
6. Give the public and private evidence map, dispatch/S/C/R hashes and trees, actual gate counts, mutation diagnostics, independent limitations, failures, repairs, warnings, exclusions, public-clone match, cleanup status and both hosts' final inventories. Separate benchmark mathematics from evidence changes. Report remote state and all external actions.
7. Give an owner-only assessment of whether Phases 102–104 merit a standalone Fourier paper alongside Information Cost, specifying the scope that could be defended now and the exact remaining Lean or specialist-review holds. Keep the algebraic work separate. Propose no more than three next questions with decisive tests. End at handover without initiating any proposal.
