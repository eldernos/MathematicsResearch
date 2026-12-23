# Phase 87 · Arithmetic rigidity, effective transcendence and reciprocal-prime expansions

*Dispatch for a future run. Prepared 22 December 2026. This single brief includes research, independent review, publication support, documentation, verification and the merge decision. Proposed deductions are targets pending review.*

## Coordinator prompt

> Execute Phase 87 from the commit containing docs/phase87-dispatch.md on research/phase-87-dispatch. Read AGENTS.md and this entire file. Create or safely resume research/phase-87-arithmetic-rigidity from that commit. Run all eight packages A–H. Start the blind waiting-time reconstruction, the initialized reciprocal-prime test, the deterministic sparse construction and the private publication inventory in the first wave. Give the owner an early decision on the waiting-time paper. Use isolated worktrees, fresh challenges, incremental results and clean Hail verification. Complete and push only the verified Phase 87 research branch with its receipt. Keep unpublished drafts and owner files separate. Prepare manual publication materials and a consolidated reviewer packet. No submissions, account activity, social posts, outreach, tag changes, merge, deployment or Phase 88. A draft PR requires separate explicit authorization. Finish with both a mathematical assessment and the publication state even if the last task was editorial.

[Phase 86 results](../notes/phase86/Results.md) · [Verification](../reviews/phase86/Verification.md) · [Merge assessment](../reviews/phase86/MergeReadiness.md) · [Publication history](../reviews/phase86/Publication.md) · [Directions](research-directions.md) · [Digest](digest/README.md) · [Standing objectives](research-objectives.md)

## Decisions owed to the owner

1. Which waiting bound holds for the actual binary shifts of ln 2? Does it improve the **number** of visits, the **accuracy** of a guaranteed visit, or both? Can a new argument obtain an unconditional superlogarithmic count for a fixed target?
2. Can eventual periodicity of the natural-order reciprocal sum be contradicted using its actual incoming offsets? What period and preperiod pairs are excluded if the argument remains finite?
3. Can we explicitly compute transcendental sums as close as desired to natural order, with a prescribed initial order, only six free decimal digits and very sparse changes? Which parts of the published reciprocal paper now have independent proofs or Lean verification?
4. Which orbit estimates transfer directly to unchanged constants? What assumptions, constants, effective onsets and quantifiers apply to each?
5. How small can a nonzero linear form in the class sums be? Can we obtain a useful precision guarantee or a finite irrationality exponent for any fixed constructed value?
6. Which polynomial reconstruction problems actually have cost $2^{d+1}-2$? Are all minimum configurations equivalent to inclusion–exclusion?
7. What nonlinear deterministic statement is proved in Lean? What remains for the seven-coordinate construction on the original selector?
8. Which papers have been posted, which files are safe to use, which are held, and what can a reader verify at an immutable public revision before any merge?

## Start from a reproducible snapshot

Verify the Phase 86 chain. Dispatch `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`, reviewed sources `e8ec808671ffd4fcbecf769590b7a64f05a0e89e`, lock `a415c2057a6e02647dadd51e2837a850562f4e96` and receipt `3224ea6d25436cbdf68397de40024426ac1456fa` (tree `fc6d1eb75f5497293e4655fcbed126f41ecf7fcb`). Start execution from the **later Phase 87 dispatch commit**. Record that SHA and tree. At drafting, remote main was `7823139193cb44a1836ba78dd343b43c3e3334b5`, 456 commits behind the Phase 86 receipt. Refresh live refs, ancestry, worktrees, tags, toolchains and existing warnings. Keep a clean full-history Hail checkout for verification. Never reset an occupied branch or mix concurrent work into a proof pin.

Record a baseline of 876 registered results, 339 barriers, 413 Lean modules and 5,867 indexed statements, with 50 BC, 27 BF, 15 EOP and 28 OB entries. Capture a fresh machine-readable inventory. The 468 full checks, 414 Lean replays, 1,183 standalone tests, 501 optional historical exclusions and eight existing registry warnings are prior evidence, not quotas.

The owner's **Phase86-Math-Review** folder beside the project contains two proposed proof notes, a TeX insertion, `check.py` and `output.txt`. The checker's SHA-256 was `807832f971b467f196c3993fc99dc306bcdc455ea43aebe8ca8ef3572060331e`. Compare line endings when replaying on Linux. Keep the originals intact. Treat them as leads. Sections A–C below include the necessary mathematics if the folder is unavailable. Reimplement controls in phase-owned files. Private manuscript and review folders never enter the outgoing Git history.

## Execution, dependencies and evidence

Use current T3 and AGENTS.md routing instructions. Before multi-child waves and after a provider limit read the owner's routing guide and run the prescribed subscription check. Check orchestrator capabilities before the first delegation. Use isolated worktree tasks for disjoint assignments, prefer a different provider for review, use Claude 5.6 for Claude assignments where available, never via Cursor, and preserve historical model names. Use returned completion instructions and notifications. No polling loops, sleeps or unsolicited automations.

| Package | Exclusive new work under notes/phase87 unless specified | First challenge |
| --- | --- | --- |
| A | Visits/ | Blind derivation from CC-76, index and sharpness audit |
| B | Natural/ | Independent residue calculation and period quantifiers |
| C | Reciprocal/ and assigned new Lean modules | Atomlessness, computability, tail and denominator audit |
| D | Transfer/ | Primary-source and uniform-onset audit independent of A |
| E | Separation/ | Lower-bound controls and bit-complexity audit |
| F | Reconstruction/ | Independent algebraic proof and counterexamples |
| G | Nonlinear/ and assigned new Lean modules | Kernel types, history alignment and explicit constants |
| H | Coordinator owns shared records, review, release and integration | Fresh publication, site and full-range review |

**Wave 1.** Launch the first four priorities in the prompt as capacity permits. In parallel prepare D's source table, E's baseline, F's exact claim and G's interface. The blind A reviewer receives the old statement, original derivation and task of minimizing the per-depth charge, without the candidate proof or verdict. Send a separate reconstruction prompt with just those inputs. After the answer is committed compare it with the candidate below. Give every other reviewer the original brief and relevant objections.

**Wave 2.** Resolve A's proof before admitting it to D or the manual paper. Compare B and C definitions independently of their outcomes. Integrate G's arithmetic interfaces before dependent Lean work. Run E and F even if other packages stall. Recheck all substantive fixes against accessible commits or complete authorized patches. Return early findings on papers to the owner without waiting for phase closure.

**Wave 3.** Reconcile proofs, code, labels and private text against exact pins. Run the outgoing and merge assessments in H, then regenerate and verify. Continue independent work if a paper, source, owner choice or theorem is blocked.

**Common builder instruction**

> Verify the supplied base and read AGENTS.md. Work within the assigned paths. No nested delegation, pushes, credentials, live publishing or messages. Commit a self-contained proof note with definitions, quantifiers, nearest prior result, mathematical difference, hypotheses, decisive controls, failed implications and first open step. Provide exact inputs, scripts and expected output for consequential finite claims. Return base and head SHAs, reviewed paths, replay commands, evidence and limitations. Separate any private editorial material completely from the research branch.

Maintain `notes/phase87/Results.md` from the start. Lead with a current one-page verdict for the owner. Add one short paragraph per result, link longer proofs and append dated corrections below. Update after every integration, substantive correction and gate change. Use the project's evidence categories. An outside result remains conditional where required by the source rules. A successful finite computation is never a limiting argument. **Cross-model review is not independent human peer review.**

Reopen only the initialized natural-order question by the specific new tests below. Keep the old permutation-pool Fourier route, relaxed logarithm heads, initialized Pell, ternary Stoneham, 4/11 plateau and π/e branch searches paused unless their recorded missing input actually changes. Do not spend the phase rerunning large computations on a closed route.

## A · Genuine binary returns and an early manuscript decision

Read [Literal](../notes/phase86/Logarithm/Literal.md), [Moving](../notes/phase86/Logarithm/Moving.md), [the previous audit](../reviews/phase86/F-moving.md) and the [Kempner control in GF-28](registry/GF.toml). The genuine initial value is $x=\ln 2$. Define $y_n=\|2^n x\|$, distance to the nearest integer. At $1/3\le y_n\le1/2$, the triple distance is exactly $3y_n-1$. This is a single interval event. The two tests do not give independent probabilities. In particular $c_3=106/257$ forces $61/257$ at the triple.

### A1 · Audit the one-run refinement first

For $s=2^r$ use

~~~math
 c_r=\frac12-\frac{\prod_{i<r}(1-2^{-2^i})}{4(1+2^{-s})},
 \qquad
 \theta=\frac12-\frac14\prod_{i\ge0}(1-2^{-2^i}).
~~~

For $p\le n\le t$ suppose $y_n<c_r$ throughout. The Phase 86 bound was $t+1<36^{r+1}(p+4)$ for all sufficiently large p independently of r. Investigate the following **candidate**, including constants and strict inequalities. For every fixed $\nu>2$ satisfying $|x-P/Q|>Q^{-\nu}$ for all integers P and all sufficiently large positive Q, seek

~~~math
 t+1<\nu^{r+2}(p+C_\nu),
 \qquad C_\nu=\frac{(3\nu+1)(\nu-1)}{\nu(\nu-2)} .
~~~

1. Re-derive the finite tent-map descent on $2y_n$ with $F_b(w)=b\min(w,1-w)$. Follow the first return to $w_0<1/2$ after the right run. Check whether the first retained point **is** that return and transforms to $z_0=1/2+(1/2-w_0)/d_b>1/2$, $d_b=(b-1)/(b+1)$. If so every descended initial left run is empty. Test the exact midpoint, zero remaining depth, empty first run, termination before descent, singleton, odd terminal gap and equality at a forbidden height.
2. For spacing $u=2^i$, a run of m samples starting at v, verify the approximation error $2^{-v-u(m-1)}$ and denominator $Q=2^{v+1}(2^{2u}-1)$, including unreduced fractions. Check $v+um<\nu v+(3\nu+1)u$ directly for lengths zero and one. Use one cutoff for all depths.
3. Charge the first left run once. For $D=3\nu+1$ use $v_0=\nu p+D$ and $v_{i+1}=\nu v_i+D2^i$ for $0\le i\le r$. Check the next-time convention and $t+1\le v_{r+1}$. Confirm or correct $C_6=95/24$ and $t+1<6^{r+2}(p+4)$. A failure of the saving leaves CC-76 intact unless the old proof separately fails.
4. Prove the conversion to deadlines using $0<\theta-c_r<2^{-2s}$, a dyadic s at least $1+\log_2(1/\epsilon)$ and $R=\nu^2s^{\log_2\nu}$. Include integer rounding, incomplete final windows, and the error margin for both literal heads at $N=3^j$. The target is at least order $\log N/\log\log N$ hits for $\epsilon=N^{-A}$ for every fixed $A>0$ and one hit for $\epsilon=2^{-N^\delta}$ for each fixed $0<\delta<\log_\nu 2$. A hit means $y_n\ge\theta-\epsilon$, not absolute distance to θ at most ε.
5. Compare the elementary cutoff $\log_6 2$ with the earlier $\log_{36}2$. Audit [Marcovecchio, Theorem 1.1(1)](https://www.impan.pl/shop/publication/transaction/download/product/82234) independently. Test the concrete tolerance $2^{-\sqrt N}$ using $\nu=3.57455391$ and keep the elementary proof independent. D owns the wider transfer and unrefereed extensions.

Reproduce the designed depth-five descents and rational grids with independent code. Extend with a symbolic worst-case family or a proof of the run-count lemma. Request a fresh review of the exact repaired mathematics. Give H and the owner a prompt verdict of **verified for revision**, **repair needed** or **retain earlier bound**, with the exact version checked and first uncertainty. The original paper is not invalidated by a possible improvement.

### A2 · Count more visits to a fixed target

For $V(N)=\#\{0\le n<N:y_n\ge106/257\}$ seek **unconditional** $V(N)/\log N\to\infty$, then an explicit $\Omega((\log N)^{1+\eta})$, power growth, or positive lower density. Report separately what follows from [Krisman's fixed smooth-denominator input](https://hexagonmath.org/pdf/2612.00426v1) if still provisional. Check every quantifier of any alternative input.

- First prove the obstruction. For $x=\sum_{j\ge0}2^{-2^j}$ and any fixed $1/3<c<1/2$, verify that the count is $\log_2 N+O_c(1)$ by locating the next one. For the least power of two D with $2^D>4Q$, compare the truncation of reduced denominator $2^D$ with $P/Q$ and bound its omitted tail by $2\cdot2^{-2D}$. Check the lower bound $1/(32Q^3)$. Thus a mere improvement of the coarse exponent to 3.57455391 cannot by itself give faster fixed-level counts. Compare with the stronger known GF-28 input. Do not infer optimality for the moving target.
- Write consecutive actual hit times $n_j$, gaps $g_j=n_{j+1}-n_j$ and log growth $\log(1+g_j/n_j)$ after a positive starting time. Telescoping makes a mean tending to zero the relevant superlogarithmic target. For positive lower density seek a bounded upper mean of the actual gaps. State these equivalences precisely. Develop an estimate on the number of large relative gaps among successive disjoint waits, rather than assuming a pointwise improvement. Compare the frequency of $g_j>\epsilon n_j$ with the uniform bounded-ratio estimate.
- Pursue two independent arithmetic routes. First retain the initialized dyadic and odd Taylor numerator updates across consecutive long misses. Exploit the linked approximants with their fixed finite multipliers at depth three. Test determinant or divided-difference constraints against both sparse and shifted controls. Second try integral linear forms tailored to the fixed denominator factors, or common divisibility across repeated runs. Quantify the loss from each subtraction and keep the true signed errors. A fresh numerator or an independently chosen offset at every cut falls under LS-57–59.
- Try one signed estimate on the actual head outside the common-prefix regime of [LS-63](../notes/phase86/Endpoints/README.md). Compare the negative defect. Reject any estimate already symmetric enough to reproduce BA-339. Keep a genuine specified ternary digit as a separate stretch objective. Binary transitions cannot be counted as that result.

If no arithmetic improvement survives, deliver the exact missing estimate and smallest countermodel. Stop constant-factor polishing as a route to density. Record a sharper waiting theorem independently of this outcome.

## B · Irrationality of the natural-order reciprocal Copeland–Erdős sum

Read [GF-595](../notes/phase80/Primes/README.md), [GF-600](../notes/phase81/Primes/README.md), [GF-615](../notes/phase84/Primes/README.md) and the [author-reported preprint](https://www.alphaxiv.org/abs/2612.reciprocal-prime-restricted-permutations). This is a distinct number from BC-48, the truncated reciprocal concatenation, the prime-position sum and the random permutation variable. Use the descriptive name provisionally. Do not add a BC entry.

### B1 · A test forced by periodicity

Let $p_i$ be the increasing primes, $k_i$ their digit lengths in base $b\ge2$, $A_i=b^{k_i-1}/p_i$, $S_i=\sum_{\ell\le i}k_\ell$, $S_0=0$, $V_i=\sum_{\ell\le i} b^{-S_{\ell-1}}A_\ell$, $V_0=0$, $U=\lim V_i$. The decimal target begins $0.53556787473329158140799188049858\ldots$. Recheck via an enclosure. Write $\Phi_i=\{b^{S_i}V_i\}$ and $T_i=b^{S_{i-1}}(U-V_{i-1})$.

Assume that after L digits the expansion has period h, including terminating expansions with $h=1$. For consecutive $p_j,p_{j+1},p_{j+2}$ of common length k, $h\mid k$, $S_{j-1}\ge L$, $B=b^k>2b$, put $g_j=A_j-A_{j+1}$. Prove or correct the two proposed tests

~~~math
 g_j-\frac2{B^2}<\Delta_j<g_j+\frac2B,
 \qquad \Delta_j=\{\Phi_j-\Phi_{j-1}\},
 \qquad
 \sum_{j=j_0}^{j_1-2}\Delta_j<1 .
~~~

Here $j_0,\ldots,j_1$ is a whole qualifying length class with at least three primes, already beyond the preperiod. Verify the end indices. Two approaches should agree.

1. Periodicity forces equality modulo one of the two shifts of U. Use $T_i=A_i+b^{-k_i}T_{i+1}$ and $0<T_i<2$ to show $\Delta_j=\{T_j-T_{j+1}\}$. Check $T_{j+1}-T_{j+2}>-2/B$, $g_j>1/(bB)$, $g_j<1-1/b$ and nonwrapping before summing. Verify how a contiguous subinterval works if the preperiod ends within the class. Do not include the last pair without a separate boundary argument.
2. Compute from the actual finite past by
   $\Delta_j=\{(B-1)b^{S_{j-1}}V_{j-1}+BA_j\}$.
   Verify indexing independently by the forward recurrence. Derive the exact circular ordering requirement and a sharper travel bound if available. Check whether the condition is only necessary. Test synthetic rational completions with the correct period and preperiod, and a straddling-boundary failure. Never infer an iff from an upper bound on a tail.

### B2 · A finite certificate with an asymptotic objective

Reconstruct the review's decimal test using the first triple at each length 2 through 7. The expected preperiod cutoffs are **4, 46, 475, 4719, 46534, 459970**. The observed first increments are approximately 0.33766234, 0.45851936, 0.92253629, 0.21411924, 0.10926892, 0.33070793. Use fresh integer enclosures, not these decimals, for every comparison. Cross-check exact rational recursion at small k. Prove the rounding ledger across all primes, including wrap, primes dividing b and the total number of rounded terms. Record explicit excluded pairs $(h,L)$, never just “period h ruled out”. For example a violation at k = 6 addresses periods dividing 6 only when the preperiod is short enough.

Develop a streaming implementation for additional **discriminating** tests. Compare the narrow interval with the less precise one-turn test. Check interior triples, first and last eligible triples, small bases and lengths with fewer than three primes. Bound work and memory before larger runs. Longer tables alone are not an advance.

### B3 · Try to remove the period quantifier

A sufficient theorem is that for **each** $h\ge1$ arbitrarily large multiples k of h have a violating triple or at least one full turn. Infinitely many violations on the factorial lengths $k=m!$ would suffice. Infinitely many arbitrary bad k do not suffice. Do not attempt a factorial-scale enumeration.

- Attack long increasing circular arcs using the initialized recurrence. Compare adjacent increments and sums over groups of slots, including the exact contribution inherited from the previous class. Try to rule out the ordered traversal by a coarse sign or variation inequality. The hypothesis is extremely rigid even when the entire class is allowed one arbitrary initial phase.
- Independently, propagate narrow allowed intervals for the incoming phase backward across several slots, then intersect with the true initial value. Quantify the number, widths and placement of the surviving intervals. Test whether arbitrary initial phases always permit a survivor and whether the genuine inherited numerator changes that answer. A freely chosen starting phase that cancels the future is a required control.
- Compare the resulting condition to directly asking if a prescribed shifted multiple of U is near an integer. Identify what is gained by many inequalities on the same past. Keep estimates on a random order or on average over phases separate. If neither argument gains arithmetic information, state the barrier and stop the route at phase close. An irrationality claim requires a fresh independent proof, exact treatment of every period and preperiod, and comparison to the earlier negative controls before registration.

## C · Computable transcendental neighbors and the published reciprocal theorem

Use the same slots as B. Changes here are permitted only inside the prescribed pools. No conclusion about an altered order counts toward B.

### C1 · Audit and formalize the existing claims

Reconstruct the all-cut interval estimate on the real line. For histories of J draws use the product of falling factorials $H_J$ with the actual number drawn from each pool. Audit $S_J\le n<S_{J+1}$, one incomplete pool, the shifted head, constant branching bound per slot, the lower mass using $J+2$ slots, and uniform control of the logarithmic loss. Compare the every-support-point result with GF-600, which already gives the dimension law. Separate Hausdorff, packing, box, local and finite-state dimensions. Account for fractional parts and possible multiple codings. Register only genuine differences from the existing results.

Investigate the exact atomlessness criterion for independent uniform within-pool permutations. Leave two orientations fair in each of m different nonsingleton pools after conditioning on the unordered pair and the rest. At two consecutive slots i and i+1 of equal length k with primes $p<q$, check the positive swap gain

~~~math
 d_i=b^{-S_{i-1}}(1-b^{-k})\, b^{k-1}(1/p-1/q).
~~~

The level sets of a sum of positive gains form antichains, including coincidences of subset sums. Prove the central-binomial probability estimate, pass through conditioning, and prove the finite-pool converse. Check that [D. H. J. Polymath, Theorem 1.4(ii)](https://arxiv.org/pdf/1407.4897) gives arbitrarily late triples of consecutive primes of span at most 398130. For $b^d>398130$, a triple meets at most two aligned width-$b^d$ intervals. Check equality conventions and digit-length boundaries. This yields infinitely many nontrivial pools for $s_k=\max(0,k-d)$, hence almost-sure transcendence, even with zero box dimension. Six digits suffice in decimal. No minimality claim. Compare binary one-free-digit collapse and the actual open question for one free decimal digit.

Formal target in new Phase87Reciprocal modules: exact swap gain, finite antichain mass (or a proved equivalent), and three-to-two aligned-interval pigeonhole including the length guard. Attempt the infinite measure implication. Expose any remaining published gap input as a premise. Distinguish the kernel scope from the complete written theorem. Include B's finite nonwrapping lemma if compatible.

### C2 · Construct a deterministic transcendental number

Target a total algorithm, given an initial number of prime slots and positive rational tolerance, that preserves that prefix and constructs a transcendental continuing sum within tolerance of $U_{10}^{\rm nat}$. Permit only disjoint swaps inside aligned million-wide pools with all longer leading prime digits fixed. Give an effective bound on free tail variation and preserve the number of occurrences of every prime.

1. Enumerate real algebraic numbers with isolating intervals and an effective refinement procedure. Justify coverage, duplicates and endpoints. Work at completed pool boundaries. Leave intervening pools natural and find the next sufficiently late nonsingleton pool by unbounded but terminating prime enumeration using the published input.
2. Compute the exact gain for its first two slots. Extend both candidate histories identically until the uniform tail enclosure has diameter below one fourth of that gain. Prove the two closed enclosures disjoint. Refine the current algebraic interval until one candidate is certifiably excluded from it. Freeze a safe candidate and the common continuation. Prove that later choices preserve every exclusion and that the algorithm decides each queried slot in finite time.
3. Quantify sparsity. Require the i-th actual change to be beyond any prescribed computable increasing lower bound and seek an arbitrary unbounded nondecreasing computable budget on changed positions. Account for both slots of a swap, finite initial budgets, and a branch that never needs to move because its natural value is itself transcendental. Add forced swaps at separate late stages if infinitely many actual changes are promised. Distinguish computation of a Cauchy name, individual digits, and a practical bound. Reproduce early stages with actual primes and exact isolations, plus small synthetic tests where necessary.

### C3 · Stronger paired construction

Try for two computable, individually transcendental orders at that same proximity whose difference is nonzero and Liouville. Only designated difference swaps may contribute to the difference, always with one sign. At each such swap reduce the partial difference to $P_i/Q_i$ and make the next possible difference smaller in total than $\min(2^{-i},Q_i^{-i})$, strengthening guards as necessary. Prove positivity of the residual, irrationality and unbounded reduced denominators, including any $Q_i=1$ cases. Avoid assuming growth just because a new term was added. Interleave common later swaps for diagonalization against algebraic numbers separately in each coordinate. Verify that these common changes cancel exactly in the difference and cannot undo previous exclusions. A transcendental difference alone proves neither individual coordinate transcendental. If the paired construction fails, preserve C2 and identify the incompatible requirements.

## D · A quantitative theorem for unchanged numbers

Reconstruct A on an arbitrary real x with an eventual all-denominator bound. Independently audit the arithmetic inputs in a table with version, primary theorem, exponent conventions, rational scaling, effectivity, peer-review status, and any known corrections. Confirm the distinction between the classical [Dubickas spectrum and Akiyama–Kaneko levels](https://arxiv.org/pdf/1911.06170v6) and a quantitative deadline. Compare existing project claims before stating a gain.

- Prove a common conservative result for ln 2, ln 3, π, π² and ζ(3), **separately**, using $\nu=8$ if justified. A1 would then give every fixed $0<\delta<1/3$, logarithmically many fixed-level visits and $\Omega_A(\log N/\log\log N)$ visits at polynomial tolerance. Without A1 use the surviving bound and recalculate the exponent. State any stronger row-specific cutoff. Do not assert simultaneous starts across different constants or import the ln 2 truncations to another number.
- Starting locators in addition to A are [ln 3](https://doi.org/10.1016/j.jnt.2014.03.007), [Zeilberger–Zudilin for π](https://arxiv.org/abs/1912.06345), [Zudilin for ζ(2)](https://arxiv.org/abs/1310.1526), and [Rhin–Viola for ζ(3)](https://www.impan.pl/shop/en/publication/transaction/download/product/82430). Check the published clauses. Transfer π² from $6\zeta(2)$ with sufficient exponent slack. Use outward rounding. Consider e and quadratic irrationals as controls. Separate a finite irrationality exponent, an explicit sufficient exponent and a computable onset.
- Keep [Liu–Jiang–Zhang v3, Theorem 1](https://arxiv.org/abs/2610.10192v3) in a separate source-audited row. If applicable, $\mu=2$ permits choosing $\nu>2$ after fixing $0<\delta<1$. This is conditional while unrefereed. Never substitute $\nu=2$ in $C_\nu$ or infer the endpoint $\delta=1$. Krisman's smooth-denominator theorem permits a fixed finite prime set. The products $2^{2u}-1$ at varying depths require separate control.
- As a boundary test for badly approximable x, derive the recurrence with $|x-P/Q|\ge c/Q^2$ including the additive loss depending on c. Sum the resonant geometric terms directly. Test a waiting factor of order $(p+r+1)2^r$ on the full interval and tolerance $2^{-c' N/\log N}$ for some sufficiently small positive $c'$. Compare with GF-28. If viable give a fully explicit example for a quadratic irrational.
- Formalize at least the scalar recurrence or the first-return invariant in new Phase87Visits modules if feasible. Check small cases independently of A. Do not call a formal conditional theorem a kernel proof for a particular constant without all inputs.

## E · Effective transcendence and usable precision

Start from [LS-54](../notes/phase86/Separation/README.md), [LS-60](../notes/phase86/Separation/Transfers.md), [the coefficient bound](../notes/phase86/Separation/Log.md), [LS-49](../notes/phase85/Field/README.md), [Early](../notes/phase86/Selection/Early/README.md) and [Wide](../notes/phase86/Selection/Wide/README.md). Fix a selector before naming its values. Begin with LS-44 and
$W_i=\sum_{\lambda(m)=i}2/(m3^m)$ over odd m.

**E1. Audit the losses.** Reproduce the §5 example with exact or symbolic integers and give a cost table for $P=a_0+\sum_{i\le I}a_i' W_i$ of height H. Use distinct labels and one declared encoding of coefficients, exponents and indices. Split the losses from label births, generic coding, first nonzero derivative, separation threshold, grid, mean estimate and conversion from a small Weyl sum to an absolute-value bound. Give one simplified closed upper bound on the bit precision needed for nonzero linear forms and compare it with the old primitive recursion. Do not attempt to materialize tower-size integers.

**E2. Try three different improvements.**

- In the linear case replace the generic derivative descent by the actual integer score difference between two labels, allowing a coefficient-zero class outside the finite support. Account for constant terms, translations and all relevant dependencies on height. Search for a bound of fixed exponential height in the linear parameters.
- Test direct dominance at the first occupied odd slot m. The ratio of the unrestricted future mass to its leading weight is strictly below $\sum_{j\ge1}9^{-j}=1/8$. Make a correct explicit separation statement for integer combinations in the dominance range, including the equality boundary, the first constant term and possible near-cancellation. For larger heights try clusters of initial slots, exact rational prefix denominators and explicit tail safeguards. Identify which cancellation patterns prevent extension.
- For fixed I, especially one fixed $W_i$, ask whether the resulting bound for $|qW_i-p|$ can be made polynomial in $1/q$ from below for all large q. That would imply a finite irrationality measure. Bound the loss when translating from a linear form to $|W_i-p/q|$. Normality alone is insufficient. Use late births and explicit rational truncations to rule out impossible uniform claims, distinguishing fixed i from a varying index. If a power bound is out of reach, establish the best explicit intermediate bound.

**E3. Consequences.** Propagate each accepted gain to the reciprocal of a nonzero form, a rational expression, or a radix boundary with a concrete guard-bit budget. Compare at least one genuinely early selector and the original large-birth selector where transfers are justified. Check condition numbers, signed enclosures, poles and costs in numerical index versus encoded length. Give a runnable modest example and a matching near-cancellation control. A change in precision prescription is not a speedup until the evaluation cost is accounted for.

## F · Reconstruction geometry beyond the first three totals

Read [LS-61 through LS-63, especially §5](../notes/phase86/Endpoints/README.md), [the recheck](../reviews/phase86/E-recheck-1.md) and [the mixed proof](../notes/phase86/Mixed/README.md). Phase 86 already proves the all-degree Boolean support lemma and the inclusion–exclusion upper bound. The open work is the exact reduction from exposure to moment conditions, extremizers, and more general systems. Do not register the generic support induction again as a new discovery.

### F1 · State a precise problem

Use finitely many nonempty atoms and independent formal vectors $X_i$ in characteristic zero. A proper query evaluates an allowed polynomial on $\sum_{i\in S}X_i$ for a nonempty proper atom set S. Charge each distinct S once after merging repetitions. Specify exactly which outputs, integer characters, rational coefficients, auxiliary lower-degree queries and offsets are allowed. Keep separate recovery of a full formal polynomial, a nonzero coefficient of a total on a constrained affine space and an equality between actual numbers. Never presume algebraic independence of the full constants.

For one fixed polynomial $f$ of exact total degree d with $f(0)=0$, test the identity
$\sum_S w_S f(\sum_{i\in S}X_i)=f(\sum_i X_i)$.
Try specializing $X_i=t_i v$ along a direction with nonzero degree-d coefficient. Compare coefficients of products of powers of the independent $t_i$ to force all Boolean moments through degree d. Check the necessity of each hypothesis, then address triangular families extending the three Phase 86 maps. A scalar identity alone does not settle that more permissive model.

### F2 · Equality cases and robustness

Use the old argument as a baseline. Subtract the all-ones mass, balance at zero and obtain a nonzero signed measure annihilating squarefree moments through d. If valid, the support lower bound gives at least $2^{d+1}-2$ distinct proper queries. Inclusion–exclusion on $d+1$ atoms suggests sharpness and costs 30 and 62 for d = 4 and 5. Check $d=1,2,3$ and the insufficient-atom cases exactly.

Pursue the following proposed equality proof independently. A minimal signed measure on $2^{d+1}$ vertices cannot also annihilate every degree $d+1$ moment. Project to a witnessing set of $d+1$ coordinates. Show that the pushforward is a nonzero alternating parity weight on the entire small cube. Equality would force one original vertex above each image. For every other coordinate considered as a Boolean function of that cube, use the mixed moments to test whether all Walsh coefficients of order at least two vanish. Check whether degree at most one forces a constant, a coordinate or its complement. Determine what the two distinguished endpoints force. Classify all minimizers up to grouping atoms, symmetry and normalization, or produce an explicit counterexample. Inspect negative weights and lower-coordinate cancellations.

Then test at least one actual extension where the same argument need not apply. Examples are a vector with two independent top components, a restricted family of query sets, an affine constraint among atoms, or additional access to lower-degree summaries. Include the additive complementary-pair counterexample. Compare with Boolean trades, minimum support of functions on the cube, coding-theoretic duality and polarization using primary sources. Distinguish known combinatorics from any new application. Use exact rank or integer linear checks with small certificates and, where tractable, formalize the finite lower bound. Do not infer a digit law merely from formal reconstructibility.

## G · Verified nonlinear selection and harmonic extensions

Use [Bin](../notes/phase86/Deterministic/README.md), [Phase86DetNormal](../NormalityChecker/Phase86DetNormal.lean), [LS-44](../notes/phase85/Efficient/README.md), [EqualRate86](../notes/phase86/Mixed/Selector.md), [the harmonic extension](../notes/phase86/Endpoints/Harmonic.md) and [Phase86EqualRate](../NormalityChecker/Phase86EqualRate.lean).

**G1. Freeze the object.** Give a compatibility table for Bin, LS-44, EqualRate86 and the modified harmonic selector. Record the score family, permutation orientation, early labels, exposure filtration, shell width, integer clock, prefix grid, analytic estimates and exact conclusion. Bin is a terminating verified linear algorithm. Neither its polynomial time nor equality with the efficient nonlinear, early or harmonic rules follows. Use assigned new Phase87 modules. Keep old theorem types unchanged.

**G2. First nonlinear proof in Lean.** Begin with a square of a single class sum and then $x^2+xy+z$ as a mixed control. Formalize the exact expansion of the retained phase into the known value, frozen first derivative and remainder. Prove a usable **scaled** remainder at the actual retained cuts, with frequency and radix explicit, inclusive truncation, blocks straddling the cut, the known product, earlier history and every prefix. Sum it to a vanishing normalized error. Extend to a compact box with a quantitative derivative bound if possible. A formal Taylor identity with unproved smallness is a partial result only.

**G3. Seek a complete nonlinear theorem.** Choose the algorithm whose scores actually cover the square test. Prove inclusion of each fixed test, rational evaluation/rounding, centering, restoration of real-frequency conditional means, eventual derivative separation and output normality. For a single positive class, use a verified positive term rather than assuming a nonzero derivative. Aim first for the square of one specified class at base 3 for every nonzero integer frequency, then every base. If the algorithm changes, give a new name and check termination and consistency from scratch. Do not infer square normality from linear normality. Return the exact final type, remaining premises, proof-dependency graph, warning-as-error logs, axiom audit and independent kernel replay.

**G4. In parallel, one missing harmonic test.** On the *original* EqualRate86 stream, attempt a centered every-prefix estimate for one coordinate weighted by $H_n/(n2^n)$, with $H_n=\sum_{i\le n}1/i$. Identify the missing score or approximate it by existing tests with a uniform error through the true clock. If approximation is proposed, quantify how its code length grows relative to the admitted family and why the normalized sum of errors vanishes. Test $H_n^2$ only after identifying the mechanism. A law on another history does not settle this. Separately investigate a polynomial involving a harmonic and an ordinary coordinate on the modified selector, guarding the first surviving scale and singular derivatives. Report the largest tuple, functions, common event and algorithm actually proved. Preserve the existing five- and seven-coordinate distinctions.

## H · Manuscripts, results, verification and merge readiness

Run the publication inventory immediately alongside research. Keep mathematical status separate from hosting status. One coordinator owns shared edits and the final response.

### H1 · Reconcile the actual versions

Use [the publication ledger](../papers/alphaxiv-records.toml), [release history](../papers/RELEASES.md), [prior disposition](../reviews/phase86/Publication.md), public author and paper records and the owner's local delivery folders. Use public read-only access. Do not request API credentials, use authenticated account tools, submit anything, change a pending safeguard or contact anyone. Later owner reports may supersede the dispatch snapshot. Record what is reported, what is publicly observable and which PDF bytes were confirmed separately.

- [Reciprocal-prime expansions](https://www.alphaxiv.org/abs/2612.reciprocal-prime-restricted-permutations) is **author-reported published**, with a local publication record in the reciprocal-prime delivery. Treat it as an existing record. Retrieve public metadata and PDF if accessible, compare title, authors, version, date, license and hash against the local reviewed copy. If the hosted PDF differs, compare actual statements before attributing C's results to a public version. Record the owner report even if access fails. Do not duplicate the submission or conflate this paper with the older prime decimal paper.
- [The logarithm sequel](https://www.alphaxiv.org/abs/2612.sequel-log2-rational-subsums) was already matched in Phase 86. It must not be resubmitted. A public match does not identify which step of an earlier API call failed.
- In the Phase 86 home-directory delivery, read START-HERE, per-paper status, production receipts and checksums before using the older review notes. At dispatch the four current owner copies **were named v1.0**, not anonymous v0.2. Reconcile the Flagship, Equal, Farey and Visits folders individually. The owner may be publishing concurrently. Look for title variants, old candidate names and existing versions. Confirm the actual live record before preparing any replacement as a revision. Preserve the five-coordinate scope of Equal, the separate algorithm scopes of Flagship, and the priority caveat and previous project date of Farey.
- Update public proof and publication pointers where verified. Check the publisher's schema and read-only duplicate protection. If the release registry requires a tagged release that does not exist, record verified public links in a compatible status/index and document the remaining mapping. Never fabricate release IDs, tags, hosting decisions or submission dates. Do not change released archives or expose private files to satisfy a schema. Include only public-safe information in `reviews/phase87/Publication.md`.

### H2 · Waiting-time paper and other private deliverables

1. Compare the original Visits version with A's assessed theorem. If the gain passes independent challenges, build a **new private revision** while preserving v1.0 byte-for-byte. Make the elementary result self-contained. State the stronger published-input corollary separately. Keep unrefereed claims out of the unconditional theorem. Add the Kempner limitation and a compact general-input statement where they improve the paper. Include D's transfers only after checking every cited primary clause. A stronger version is optional if evidence is incomplete. A rejected improvement is not a reason to withdraw a valid weaker paper.
2. Update the abstract, theorem, return-time proof, conversion of R, endpoint cases, scope, finite examples, references, reader's guide, announcement and all tests together. Seek a blind reconstruction of the changed step, independent reader review of the revised text, review of source attribution and a recheck of the actual bytes. Report an early, standalone decision to the owner. If already posted, classify the delivery as a potential revision of the existing record. If unpublished, identify the single recommended file after duplicate review.
3. Assess whether C2–C3 or another independently substantial result merits an additional manuscript. Compare against the existing reciprocal paper and all prior submissions. Prefer a revision for an overlapping result and one coherent follow-up for a genuinely separate contribution. Prepare full private drafts for high-priority candidates that clear the mathematical audit. Do not manufacture a paper quota. Never imply release authority from earlier version decisions.
4. Put all new manual kits in a new private Phase 87 delivery beside earlier owner deliveries, completely outside research history. Preserve prior sources, files, rights and bylines. Supply an ordered local START-HERE in HTML and text, one owner folder per selected version, source, PDF, two-page referee guide, claims and priority table, hash manifest, review and build records. Use clean reproducible TeX builds on Hail, compare two independent builds, inspect rendered pages, hyperlinks, metadata and mathematical symbols. Check exported bytes against the reviewed file.
5. Provide paper-specific manual alphaXiv form text, copyable title and abstract, current categories if selectable, byline, license and rights checklist, evidence URLs, duplicate status, AI contribution worksheet with idea/literature/experiments/analysis/writing and actual tool roles, and one interesting Twitter/X draft plus optional reply per paper within 280 weighted characters with a link. Use true contribution history and current platform terminology. Carry forward confirmed facts only to the scope authorized. Bundle genuinely missing decisions once and continue independent work. Mark unapproved or unresolved materials as held. Never upload, send announcements or use a live publisher call.

### H3 · One complete research record

Update [the permanent registry](registry/SCHEMA.md), phase data, benchmarks under [their schema](benchmarks/SCHEMA.md), typed relations, barriers, inventory, review, research directions, and any newly stale hand-written survey. Verify subject, quantifiers, evidence and source pin for every ID. No status changes on heuristic, finite or conditional evidence. Keep the four rosters frozen. Preserve all prior published releases. Formalize a verified finite core as such, even if the adjacent paper argument is much stronger.

Write a distinct plain-language `blurb` of at most 280 Unicode characters for every new result. Include the base, object and condition where needed. Regenerate the [short digest](digest/README.md), deep-linked catalogue and full registry. Do not hand-edit generated files. Compare all Phase 86 record fingerprints against a dispatch baseline. Review each intentional change and never mass-allow differences just to clear the check. Preserve all old anchors and keep subject pages within budget. Verify the mobile, no-script and searchable views with real rendered content, mathematical notation and working links. Include a compact summary of all new outcomes on the Phase 87 review page. Follow the README rendering rules for changed formulas.

Adapt [the inventory and reviewer map](../notes/phase86/Integration/README.md) to this phase and actual base. Keep the historical baseline reproducible. Produce a private offline reader bundle and a reviewer map against the pushed receipt with relative offline routes and immutable public links. Test two clean exports for byte equality and inspect links for early results, changed results, proof modules, the two new research directions and all posted papers. Make sure the owner can read the summary without opening the long registry.

### H4 · Hail closeout and research push

Follow [AGENTS.md](../AGENTS.md) and [the running review protocol](../review/README.md). Use the pinned project setup and isolated Hail checkouts with the required tags, Lean, Mathlib, Python, TeX and Node. Record actual versions. No Windows or WSL substitution for the required verification. Maintain disjoint Lean namespaces and one owning unit per new module. Edit unit metadata and audits as directed, then sync. Re-run generation after every substantive change.

~~~sh
python3 scripts/lean_units.py sync
python3 scripts/lean_units.py check
lake build
lake env lean Audit.lean
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
python3 scripts/check_external_inputs.py --online
python3 scripts/portal.py build
python3 scripts/portal.py check --strict --require-blurbs
python3 scripts/reader_digest.py check --strict --on-disk
python3 scripts/site.py build --strict --out site
python3 scripts/site_acceptance.py site
python3 scripts/phase29_constraint_synthesis.py
python3 scripts/phase38_validate_inventory.py
~~~

Use `scripts/reader_schema.py fingerprint` with the dispatch baseline. Compare each external clause to the actual published version before any status promotion. Treat unavailable evidence as unverified. Recompute changed figures using their generator. Audit new Lean public declarations with fatal warnings and kernel replay, using standard axioms only. Run new Python certificate checks in clean directories with `python3 -I -B` and `python3 -I -B -O`. Compare exit codes, expected output bytes, independent controls and hashes. Never depend on removable assertions. Account for optional historical verifiers and test skips explicitly. Do not silently widen a timeout or remove a slow check.

Commit integrated sources. Append the phase's commits to `review/commits.tsv`, revise affected sections, write `review/phases/87.html` and regenerate the review. Verify counts, PDF routes, summary text and chronology. Preserve prior review snapshots.

~~~sh
python3 review/build.py --pdf
python3 review/build.py --check
~~~

Commit the refreshed review as **S** and check freshness at S. Capture the full SHA in the shell variable S. Run `python3 scripts/refresh_proof_sources.py apply . "$S" --write`. Inspect and commit only the permitted proof-index delta as **C**. In a clean full-history detached Hail checkout of C, with the same S variable, run

~~~sh
python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff
VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
~~~

Also replay final site, reader, certificate and inventory gates. Check clean status before and after. Fix failures at the source, record them, re-pin and reverify affected evidence. Only after success add `reviews/phase87/Verification.md` as the single receipt commit. Follow the existing next-chronology convention for the receipt link. Include SHA/tree identities, exact counts, log hashes, timings, source status, warnings, skips, limitations and final audit. Prove the receipt-only diff.

Audit every outgoing commit against freshly sampled main for credentials, private paths, manuscript leakage, unintended CI changes, tag/release changes and unrelated work. Include deleted and intermediate files as well as the final snapshot. Resolve any contamination without exposing it. Push only `research/phase-87-arithmetic-rigidity` after successful verification and receipt, with no force push. Verify the local and remote tips match. Preserve main, the dispatch ref, prior branches, private refs and tags.

### H5 · Consolidated PR decision

Prepare a public-safe PR title and body, reviewed range, proof-reading order, baseline deltas, tests, limitations, risk and rollback notes, and post-merge Pages checklist. Include all still-unmerged phases since main, expected 78–87 if main has not moved. Refresh the earlier packet instead of assuming the old merge probe applies. Compare merge base, ancestry, actual trees, outgoing history and whitespace. If main advanced, distinguish a clean merge from a tested integration tree and check the latter separately. Check for an existing PR before proposing a duplicate.

A PR alone does not update Pages. Test current public URLs independently of the local build. Give pinned proof URLs now and a post-deployment checklist for the digest, CC-76, LS-51, latest results, reviewer map, paper links and mobile rendering. Make a definite recommendation. Ask once for owner approval if opening a draft is warranted and not yet authorized. Without that approval leave the packet ready locally. If approved, follow live T3 PR creation, linking and monitoring requirements. No merge, tag, manual deployment or public outreach is authorized here. Do not delay the authorized research closeout for a PR decision.

## Required final handoff

Deliver one self-contained owner response even if publication questions were the last work item.

1. Lead with what changed for the **actual numbers**. Separate closer returns, more frequent returns, a specified recurrent digit, finite period exclusions, irrationality and normality. Give one concrete example. State explicitly whether the natural-order reciprocal number is classified.
2. Report A's early manuscript decision again, with the proved range of δ, inputs, status of the counting problem and the sharpness control. Give separate verdicts on computable neighbors, transfer to each constant, effective bounds, extremizers, nonlinear Lean and harmonic work.
3. Include a short human summary per new registered result with evidence and proof links. Explain the most decisive failed approach. Link the ledger, digest, offline reader, reviewer map, reviews and receipt. State any benchmark changes individually. Finite computations establish only their finite claims. Cross-model review is not independent human peer review.
4. Give a separate publication table with actual recorded status, public URL where known, verified local version, recommended file, guide, AI disclosure, announcement and blocker. Distinguish prior owner publication from anything done this phase. Keep private links in the owner response only.
5. Give dispatch, S, C and pushed tip identities, exact check totals, warnings, skips, recovered failures and any unresolved gate. State PR recommendation, authorization, action and actual Pages state separately. Rank the next questions with first tests and stop conditions. Do not launch another phase.
