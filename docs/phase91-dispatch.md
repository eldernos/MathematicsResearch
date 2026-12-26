# Phase 91 · Arithmetic transformations, normal fields and extremal digit geometry

*Dispatch for a future run, 26 December 2026. This is one complete brief including the earlier independent Collatz packet, the Phase 90 follow-ups, private editorial work and public closeout. Proposed refinements below are research targets.*

## Coordinator prompt

> Execute Phase 91 from the commit containing docs/phase91-dispatch.md on research/phase-91-dispatch. Read AGENTS.md and this whole brief. Create or safely resume research/phase-91-arithmetic-transformations from the dispatch commit. Run A–H. Start the binary minimizer challenge, independent Collatz reconstruction and integration, field-distance proof, and owner publication review immediately, with the other workstreams proceeding as capacity permits. Prioritize genuine recovery of the unedited input, not merely two directions of editing. Give early decisions on Field, Profile and the proposed Collatz paper. Use isolated worktrees, independent challenges, incremental results and clean Hail verification. Push only the verified Phase 91 research branch with its receipt. Keep unpublished material and owner decisions private. No submission, authenticated publication, external messages, release tags, merge, deployment or Phase 92. A PR requires separate explicit owner authorization. End with a standalone mathematical assessment and a concrete manual posting queue.

[Phase 90 results](../notes/phase90/Results.md) · [Hail receipt](../reviews/phase90/Verification.md) · [Prior work](../notes/phase90/PriorArt/README.md) · [Directions](research-directions.md) · [Standing objectives](research-objectives.md) · [Reader](digest/README.md)

## Decisions that matter

1. Can one eliminate rational minimizing cuts of the binary Champernowne profile by proving a uniqueness or no-opposite-drift theorem? What is actually known about the value of the minimum?
2. Can an arbitrary stream be edited on a set of density zero, preserve its empirical word laws, have a continuing normal Collatz parity partner, and be recovered **exactly** from that partner? At what delay, cost and effective rate?
3. Does the arithmetic of the Phase 90 field prohibit infinite sparse editing between members? Can the complete distance and aligned block laws for pairs be calculated symbolically?
4. Which features of the parity map are sufficient for a general normality-producing transducer? Can one exhibit a genuinely different arithmetic conversion and a failure mechanism?
5. What normality and rational approximation properties can Lean verify on one multivariate selector? Are the binary and ternary Champernowne envelopes structurally different?
6. Does either of the two still-open initialized logarithm arguments beat the previous bound or exclude a genuine family of bad histories? Retire routes that simply repackage the known scalar budget.
7. Which manuscripts should the owner post, revise or hold? What public evidence, critical objections and next questions should a specialist see?

A–C are the lead experiments. D and E should extract a reusable mathematical or formal theorem. F is a separate attack on the profile in another base. G is a bounded investigation of unchanged constants. H runs throughout. Do not let G or a paper decision stall the other work.

## Revisions and independent inputs

Phase 90 pins are dispatch `ab432f5417bc4a3bdcd9e9bd69131ad7add4cfb5`, reviewed sources `63a3e78ee866cc1da6958757c68380dd5f502e9f`, verified proof lock `496fd0284dd25aa0bc5b87e20f1be8374a809568` and receipt `839efdb8fcbd9fd18d306e78540d074de41e467d`, tree `fcd34a35f6d1d5ac6c7d2bde9550558ef2936ea9`. The actual execution base is the **later Phase 91 dispatch commit**. Record that SHA and tree before starting. At drafting main was `c4cac31130434e490ffc1970884824e136cd8652`. Main had two unique commits and the Phase 90 receipt had 80, including Phase 89. Resample refs, ancestry, PRs, worktrees, original tags, toolchains and unrelated edits. Do not reset an occupied checkout or assume that either earlier phase has since merged.

Baseline 950 results, 353 barriers, 456 modules in seven units, 6,356 indexed statements, 50 BC, 27 BF, 15 EOP and 28 OB entries. Phase 90 recorded 511 checks including 457 Lean replays, 1,184 standalone tests, 501 optional historical exclusions and eight inherited registry warnings. These are prior observations, not quotas. Capture fresh fingerprints at dispatch.

Two owner-local sources beside the repository are important. Resolve them from the owner's project root, not the parent of an arbitrary child worktree. Preserve originals. If the execution machine differs, transfer only the authorized mathematical files and checks privately at their pins. Continue independent reconstruction from this brief if unavailable and mark any missing provenance.

- **Phase90-Math-Review/Observations.md**, SHA-256 `257f85b309f3a1329d9c880bf6ed2f99facf5b52f4ebe4f62c9093a1186e9ea7`. This post-phase self-review contains the two proposed deductions for A and C. It is not covered by the Phase 90 Hail receipt.
- **Collatz-Transfer-Research/**, built against Phase 89 receipt `d5dc80de1f326dd239d5dbde65f5d08aabc14926`. Read Results.md, Integration.md, Review.md, STATUS.md and A–F. Sample SHA-256 values are `9b82161c28369be97b7d220c0bd4cdb18b353f00f92d028f5cb511ceb6528f70` for A/Finite-lemma.md, `e188c6843b8fbde128149131a1a8ca5997e91ff370b1d48a4b3cf2af9abdca71` for C/c2_reference.py and `01478b5dc713ee00ad47601ed05c04fe9849251322c4346ce206141c3ac01ed6` for E/CollatzCut.lean. Record any changes and LF conversions. The packet's earlier ban on modifying the project described the side investigation. Phase 91 explicitly includes **reviewed integration**. Import no third-party source cache, private paths, review conversation IDs or unreviewed publication materials.

### Correct the inherited scope before building on it

- LS-82's field is $E=\mathbb Q(W_0,W_1,\ldots)$. Its generators are algebraically independent over $\mathbb Q(\ln 2)$. The assertion of absolute normality and effective exponent two for every irrational element does not include the larger field containing $\ln 2$. Correct any contrary shorthand in current directions or handoffs. Historical receipts remain frozen.
- BC-01 is √2, BC-08 is π, BC-09 is ln 2 and BC-48 is the ordinary decimal concatenation of primes. The binary concatenation, truncated reciprocals, continuing reciprocal sum and its modified orders are distinct objects. No new BC number. Correct mislabeled references in integrated copies.
- GF-648's **exception-free linear onset** implies bounded runs and positive lower transition density, and actually prevents normality. At $D=1$, $d=\lfloor v/20\rfloor$ and $v\ge400$ the estimate forces $\|2^v x\|>2^{-21}$. Check that this excludes constant 21-bit windows. The Fibonacci example obstructs a complexity or normality conclusion. The **superlinear** onset in BA-351 permits zero transition density. GF-632–634 instead match numerical exception budgets. Keep these three statements separate. The [detailed proof, §5](../notes/phase90/Logarithms/README.md) already distinguishes them.
- A prefix bijection between an edited record and its partner does not recover the supplied, unedited input. The words “lossless” and “invertible editor” require a decoder from the delivered output alone, with precisely described public parameters. No assumption of the Collatz conjecture.

## Work allocation and evidence

Follow current T3 and AGENTS.md instructions. Read the owner's routing guide and run the subscription check before multi-child waves and after provider limits. Inspect orchestrator capabilities before first delegation. Use isolated authorized worktrees at pinned bases, current provider options, Claude 5.6 where applicable and available, no Claude through Cursor, and actual model attribution. Prefer a different provider for review. Use completion notifications, no polling loops or sleeps. No nested waves. Check the actual base in each prepared checkout. Give reviewers an accessible commit or complete authorized patch. Keep private work separate from outgoing Git history.

| Owner | Exclusive new paths under notes/phase91 unless indicated | Decisive independent check |
| --- | --- | --- |
| A | Binary/ and assigned profile modules | Uniform drift over the entire active set, including ties |
| B1 | Collatz/Core/, Collatz/Primes/ and new cut modules | Compactness, entropy, provenance, reset and continuing quantifiers |
| B2 | Collatz/Edits/ and assigned edit modules | Injectivity, decoding schedule, collisions and bit cost |
| C | Distance/ | Symbolic pair classification, boundary cases and the edit consequence |
| D | Transducers/ | Generalization beyond Collatz, degeneration controls |
| E | FieldLean/ and assigned Phase91Field modules | Same-history arithmetic and all unproved premises |
| F | Ternary/ | Independent GF-564 specialization and continuum envelopes |
| G | Logs/ | Nonzero-minor survival and true ordinary-time gain |
| H | Coordinator owns all shared records, publication decisions and public evidence | Fresh combined review, independent final range and reader checks |

**Wave 1.** Begin A, B1, B2, C and H as capacity permits. Give the blind A reviewer only the original two Phase 90 arguments and the question about rational minimizers, not the proposed proof. Give a fresh B reviewer the exact theorem and raw proof without the earlier verdict. Record both independent derivations before reconciliation. Start E's dependency and module plan early on Hail. F can specialize the profile without waiting on A. D starts from the precise B1 interface. G must identify a qualifying discriminator before any large computation.

**Wave 2.** Reconcile A and C against the private note. Retest B1's repaired side claims. Integrate B1 and B2 only after matching bit order, offsets and prefix conventions. Compare B+C and B+D, and E against LS-82/83. Give H early paper decisions as soon as the claims at issue are ready. Do not wait on an unrelated conjecture, collaborator response or owner license choice.

**Wave 3.** Fresh reviewers challenge repaired proofs and manuscript claims on the final pins. Review formal types, raw finite inputs and actual publication bytes independently. Integrate the strongest surviving results and limitations. Do not let a failed stretch result erase a supported core theorem.

**Common builder prompt**

> Read AGENTS.md, the mathematical contract and the assigned section. Verify your base and edit only assigned paths. No children, pushes, publication, account operations or outreach. Commit definitions and scope, proof or precise obstruction, nearest prior result, independent examples and failure controls, exact replay scripts and expected output, evidence and smallest open implication. Report base/head SHAs, paths, dependency pins and commands. Keep private materials out of public worktrees.

Maintain `notes/phase91/Results.md` from the start. Put a concise current verdict, strongest theorem, owner implications and first missing estimate above dated corrections. Update after each integration, retraction and substantial repair. Use a new reviewer task for each substantial recheck with the objections and exact pins. Distinguish self-review, independent cross-model reconstruction and human peer review.

## A · Binary Champernowne optimizer rigidity

Read [GF-639](../notes/phase89/Persistence/Profile.md), [the sign correction](../reviews/phase89/Sharp.md), [GF-645](../notes/phase90/Profile/README.md), [the complementary extremizer argument](../notes/phase90/Extremizers/README.md) and [GF-646](../NormalityChecker/Phase90Profile.lean). Use the normalized leading profile $H(t,z)=A(t,z)/(1+t)$ and $A=-F$ from those notes. Set
$\Psi(t)=\max_{0\le z\le1}H(t,z)$,
$Z(t)=\{z:H(t,z)=\Psi(t)\}$ and $M=\min_{0\le t\le1}\Psi(t)$.
Do not interchange extrema. The certified interval is $0.3314557452181704<M<0.33145574521817042$. The strict duality gap excludes a saddle shortcut. The formal enclosure of the series is weaker and does not include the continuum reduction.

### A1. Challenge the post-review deduction first

Target: a rational minimizing cut must have at least two active endpoints with opposite nonzero periodic sweep drifts. Thus a minimizing cut with a unique active endpoint would have **both coordinates irrational**. This alone says nothing about irrationality of M.

1. Re-derive the necessary endpoint condition. At any interior nondyadic rational maximizing z with eventual doubling period s, both one-sided mean cost slopes must vanish. Audit the sign of the recurring kink, the finite preperiod, wraps and the $O(|\delta|)$ sweep variation. Check $st\in\mathbb Z$. An interior dyadic endpoint must be excluded separately by its right derivative growth. Keep the actual certified localization and distinguish a fixed-cut maximum from a minimizer in t.
2. If $t=a/q$ is reduced, interior and nondyadic with eventual period P, then $P<q$ by the order of 2 modulo the odd part. For an active rational $z=c/b$, $q\mid s$ and $s<b$. Thus $b>q$. Check that no active z can equal any iterate of t or any $j/P$. This removes both proposed exceptions in Profile Corollary 5.2. Conversely an irrational t precludes every rational active z by the same endpoint condition.
3. Prove uniform drift even for infinitely many ties. Let $a(z)$ count the P periodic iterates strictly below z. On the compact active set, $z-a(z)/P$ is separated from zero and the finite orbit is avoided. If all signs agree, choose a closed neighborhood with the same margin and perturb t in the descending direction. Sum the first $n=\lfloor\log_2(\eta/|\delta|)\rfloor$ terms keeping the itinerary fixed. Check the expansion
~~~math
 H(t+\delta,z)-H(t,z)
 =\frac{\delta}{1+t+\delta}
    \left(n\left(z-\frac{a(z)}P\right)+O(1)\right).
~~~
   The error must be uniform near all active z. Use the compact complement to exclude a previously inactive challenger becoming globally competitive. Treat dyadic t separately by a small positive increment after its orbit lands at zero. Check signs at every kink. If a premise fails, isolate exactly what remains true for a singleton or a finite active set.
4. Derive the hull test. At a rational minimizing cut the active hull must contain a periodic orbit breakpoint or a rational $j/P$. Check preperiod effects. Use the Phase 90 t and z hulls **together** to test whether this improves denominator exclusions. Do not assume the exact active set is a singleton because it fits in a small interval.

Report this implication promptly to H. It is valuable even if the complete optimizer remains unknown.

### A2. Pursue a structural theorem

- Attack a local no-opposite-drift or no-tie result. Compare competing maxima through the first differing binary itinerary and certify the residual tail relative to the difference. Test the proposed argument on the genuine twin peaks at $t=1/3$ and explain which localization assumption removes that counterexample.
- Independently derive a recursive description of the active branches, using distinct doubling actions in t and z, with both original parameters retained. Try a return map for the observed 51/58/62-bit structures. Recover the excluded level-four candidate and verify how a deeper perturbation beats it. Seek a forward-invariant interval or cone statement with contraction, valid from a specified depth onwards. An observed substitution prefix proves no infinite law.
- Distinguish uniqueness of t, uniqueness of z for fixed t, irrationality of either coordinate, aperiodicity of an itinerary, and irrationality of M. Prove each implication separately. Check whether the minimum is attained at a tie instead of assuming uniqueness. If a tie is forced, characterize its geometry.
- Formalize a finite denominator implication, orbit-avoidance test or uniform envelope comparison in Lean if the proof is stable. Use interval subdivision only to certify a new hypothesis or eliminate a proposed branch. Stop further decimal refinement if no structural separation survives. Preserve the true $2/3$ upper endpoint and the continuum interpretation for both discrepancy conventions.

## B · Integrate the Collatz investigation and prove genuine lossless encoding

The independent packet is a starting point. Ingest the reviewed mathematics, tests and finite core in public-safe form. Do not copy its erroneous BC labels, private references, unverified priority language or blanket use of “reversible”. Record ancestry and all modifications. Reconcile the six Major and fourteen Minor findings in Review.md, particularly the side claim about eventual zeros, the multi-affine complexity bound, the six-free-digit family, source hashes, the aligned entropy bridge and prior attribution.

### B1. Verify the actual probability lemma

Let $T(y)=y/2$ on even inputs and $(3y+1)/2$ on odd inputs. For the first n supplied bits B in chronological order set $X_n=\sum_{i<n}2^i B_i$ and $E_i=T^i(c+mX_n)\bmod2$, with fixed integer offset c and odd slope m. Fractional digits are read in order as the low-to-high bits of an auxiliary 2-adic input. This is not a positive-integer trajectory of a fractional real. For the usual map take $(c,m)=(0,1)$. At a cut i prove
~~~math
 T^i(c+m(X_i+2^i z))=C_i+M_i z,\quad M_i=m3^{J_i},\quad
 E_i=(C_i+M_i B_i)\bmod 2,\quad
 2C_{i+1}=3^{E_i}(C_i+M_i B_i)+E_i ,
~~~
where $J_i$ counts earlier odd departures. A finite prefix fixes the next affine state. Each output bit is freely forceable by one chosen input bit. This is the prefix bijection between B and E.

For complete overlapping starts in a length-n row use normalization $n-l+1$ and notation $f_n(B;u)$ and $f_n(B,E;u,v)$. Verify that if either sampled row has both values of each bit conditionally at least a fixed $\alpha>0$ given **all other bits**, then for each fixed length l and tolerance ε the partner's marginal discrepancies from $2^{-l}$ and joint deviations from $2^{-l}$ times the observed sampled frequency are exponentially unlikely, uniformly in the incoming affine state. Verify product laws without assuming the sampled stream has a limiting frequency.

- Read the pinned [Plasma finite theorem](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/paper/parts/p03_long_parity_words/joint_digits.tex#L609-L626), its later [version](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/paper/parts/p03_long_parity_words/joint_digits.tex), current revisions and rStation 301 v2 and 393 v1 at actual theorem locators. Compare with the packet's proof rather than relying on a statement-only Lean declaration. Check whether any later preprint supersedes the application. Explicitly credit the shared proof mechanisms and the bounded-gap noisy-bit precedent. Do not treat a proof included in this project as a priority claim.
- Reconstruct the stationary cut, compactness, conditional entropy at growing precision, the odd-step change law, the slope's residue cycles, flip domination, entropy-to-product implication and conditional-block concentration. Challenge both sampling directions, biased independent bits, laws with correlated letters and degenerate all-zero inputs. The estimate is uniform for a fixed earlier state, not for selecting a separate adversarial offset after seeing the current word. If only a narrower result survives, classify applications by the precise lemma needed.
- Import and recheck the finite Lean arithmetic as a project module with correct ownership and authorship. Test exact reversal of simultaneous counts and the finite observed-window predicate against a brute-force oracle. Distinguish formal arithmetic from the analytic probability theorem. Re-run the packet's six negative controls and all repaired examples, including the fallback and the auxiliary input $110^\infty$. Do not register every technical lemma as a separate research result.

### B2. Preserve the existing applications

1. For binary primes and [GF-590](../notes/phase78/Primes/README.md) padded reciprocal-prime **block integers**, reset T per word and reverse the k parity bits to align with the ordinary printed digits. Check p = 2, p = 5, reversal, first-bit indexing, arbitrary within-length order and every prefix. Use the exponentially small bad count on uniform k-bit words and a prime-number estimate. Never assume independent input bits for the prime sample. Control multiplicity and all boundary losses. The continuing deterministic prime-order question remains a separate problem.
2. For [GF-595](../notes/phase80/Primes/README.md) and [GF-600](../notes/phase81/Primes/README.md), use the true continuing fractional digits and a single unreset state. Reprove the transfer from maximum prefix mass $2^{-n+o(n)}$ by summing exceptional probabilities. Distinguish arbitrary construction radix from binary observation, random versus increasing order, and sublinear versus fixed positive preserved fraction. At positive fraction audit the unconditional lower bound and the stronger bound relying on extra entropy inputs, including sliding-to-aligned entropy and the role of nonergodic components. Keep any unproved imported leaf conditional. GF-622 fixes all but the last six decimal digits.
3. Reconstruct C2 with blocks of length $\max(1,\lfloor\log_2(s+2)\rfloor)$ at the current position s. For each fixed j show eventual whole-block feasibility of at most $\lfloor M/j\rfloor$ edits and tolerance $1/j$ through length j via independent flips of probability $1/(2j)$. Then search the largest feasible level with a deterministic tie rule. Account for short initial blocks, all starts, state growth, partial final blocks and overlap. Check the effective variant repeating **exact** universally certified lengths. A single length certificate does not imply success for the next length. Include a full accounting of the online certificate search. Separate the optimized complexity from the actual implementation.
4. Reconstruct reverse-direction editing. The user may choose which record is edited, but that does not invert the editing map. Reproduce the decisive collision in the original single-state default C2 with no protected prefix. Inputs $000000000$ and $000000001$ both give $B=E=000000001$ and next state $(2,3)$ after nine bits. Continue with identical suffixes. The proof must say what was lost and why the affine prefix bijection still holds.

### B3. Principal new target: lossless sparse editing

Given any binary source A and protected length P construct an edited B and continuing parity partner E, without resetting the state. Preserve the first P ordinary bits and hence their unique compatible parities. Require all of the following for one rule:
~~~math
 d_H(A_{<N},B_{<N})=o(N),\qquad
 f_N(E;v)\to2^{-l},\qquad
 f_N(A,E;u,v)-2^{-l}f_N(A;u)\to0
~~~
for every fixed length l and words u,v, also with B replacing A. The **decoder must recover A from E** and the fixed public parameters alone. An inverse obtained by first guessing the overwritten bits is invalid. Require exact recurrences at every cut, a polynomial prefix-time implementation relative to source access, query/lookahead and memory accounting and a bound on the prefix of E needed to recover the first N source bits.

**First close the sparse reservation version.** After the protected prefix reserve positions $P+j^2$ for $j\ge1$, or an unambiguous zero-based variant. Force $E_{P+j^2}=A_{j-1}$ by choosing the unique B bit and update the true state. Use C2 in the intervening gaps, splitting at reservations. Bound discarded short fragments by the number of reservations times the maximum block length or prove a better bound. Ensure the maximum reserved source query does not create an enormous lookahead. Prove decoding with quadratic delay. Improve the schedule to $P+\lceil j\log_2(j+2)\rceil$ or a general increasing sparse schedule. For short gaps use the fact that every fixed failed tile length can cost only a bounded number of sites per gap, not that every gap dominates the full log block. Recheck effective uniform rates after accounting for reservations. A construction with computable but unknown rate must be labeled accordingly.

**Then try near-synchronous recovery, $N+o(N)$.** The following candidate goes beyond storing a full copy at squares. Audit this independently. Call source positions and emitted positions the same clock. Copy the protected prefix and enough fixed initial bits to start at $s\ge1$. Initially the backlog r is zero. It subsequently equals the length of the last forced header whose original source bits have not yet been sent.

- At a batch starting at s use $M=\lceil\sqrt{s(r+1)}\rceil$ ordinary positions. Run C2 in complete short blocks with the true state, handling the last short fragment by an explicit rule. Let h be the actual number of mismatches in those M positions. A decoder given E can reconstruct B at every emitted position via the inverse prefix map.
- Immediately append a **forced parity header**. Encode h with $\lceil\log_2(M+1)\rceil$ bits, then the positions of the h mismatches by a fixed enumerative rank in $\lceil\log_2\binom M h\rceil$ bits, then the r original A bits overwritten by the preceding header. Cover h = 0, h = M, invalid ranks and leading zeros. Both encoder and decoder already know s, r and M. Force every header bit of E via the unique B choice. Do not pause either clock or shift the correspondence between A and B. Defer the source bits at this new header to the next one.
- The candidate recurrence is $r'=r+\lceil\log_2(M+1)\rceil+\lceil\log_2\binom M h\rceil$ and $s'=s+M+r'$. Verify exact finite decoding by induction, including source prefixes ending halfway through a header. Every header's original bits must be recovered after one further batch. No auxiliary state from the encoder is transmitted separately.
- Prove $h=o(M)$ uniformly on the long data portions by the state-uniform lemma, including the possible range of s and r before any asymptotic claim. Then the incremental code length is $o(M)$ by binomial entropy. Try summing these increments first to get $r=o(s)$ without assuming anything about the total density of headers. Deduce $M=o(s)$, $r=o(M)$, $r'=o(M)$, and hence negligible total header and boundary cost at **all** cutoffs. Verify polynomial bit complexity of ranking and unranking, full states, buffers, encoder input lookahead and decoder delay. Do not use a future unknown h in the choice of M.
- Distinguish pointwise, input-uniform and effectively computable $o(N)$. Show where the C2.4 tile construction is needed for a computable rate. If near-synchronous recovery fails, provide the earliest failed inequality and strongest proved schedule. As a lower control, recovery of every N-bit source prefix from exactly N parity bits for all inputs would exhaust every finite output word at each N. Establish the impossibility of that uniform requirement with a normal-only output via compactness or consistent prefix maps, spelling out causality assumptions. Do not infer impossibility at every additive overhead from this argument.

Test zero input, alternating input, a source normal in binary, the [GF-634 universal word](../notes/phase89/Sparse/Backgrounds.md), adversarial forced bits, rank corruption, a nonzero protected prefix and opposite signed offsets. Compare the empirical partner law with the **observed** source frequencies, never assuming an arbitrary input has limiting frequencies. A density-zero edit need not preserve the stronger GF-631 arithmetic inequality, a particular sparse order, or the value of a classical constant. Keep the original editor and the new injective variant separately named and tested.

## C · Digit geometry of a computable field

Read [LS-82](../notes/phase90/Field/README.md), [the symbolic presentation](../notes/phase85/Field/README.md), GF-218 in [the GF registry](registry/GF.toml), [the Phase 90 literature discussion](../notes/phase90/PriorArt/README.md) and the owner's Observations.md. Start with a general real subfield E all of whose irrational members are absolutely normal. State which steps require only base-b normality or rational closure. Instantiate on the actual LS-82 construction. Do not reassign these conclusions to LS-44 or the different Lean selector.

For canonical fractional digits let $H_N(x,y;b)$ be the fraction of the first N positions at which they differ. Seek a complete theorem covering every pair in E.

### C1. Rigidity and exact symbolic classification

1. Prove or refute
~~~math
 \liminf_N H_N(x,y;b)=0
 \iff x-y\in\mathbb Z[1/b]
 \iff \text{eventual equality of the digits}.
~~~
   For irrational difference and each positive k, test the lower bound $(1-2b^{-k})/k$. A length-k agreement implies $\|b^n(x-y)\|\le b^{-k}$. Each disagreement spoils at most k complete starts. Track the $k-1$ right-edge starts and take a liminf subsequence. For rational nondyadic differences use the appropriate base-b denominator after stripping all primes of b. State separately the binary $1/4$ consequence. Do not claim a uniform positive constant for all rational shifts.
2. Seek existence and rationality of the limiting Hamming distance and **every aligned pair-word frequency**, with exact evaluation on the field presentation. Two rationals use their eventually periodic expansions. One rational and one irrational use progressions on the normal orbit. For $1,x,y$ rationally independent, use the actual joint criterion or Weyl applied to every integer combination. In the remaining irrational case write $x=q w,\ y=p w+c$ with nonzero integers p,q, $q>0$, $c\in\mathbb Q$ and $w=x/q$. For each phase of $\{b^n c\}$ integrate the cylinder tests on $\{qu\}$ and $\{pu+\mathrm{phase}\}$ over $0\le u<1$. Justify all progression assumptions, negative slopes, endpoints and the finite initial phase. Reduce exact rational functions over identified labels before testing dependence.
3. Try an explicit formula and an optimal separation constant **for irrational differences**. Split by slope relation, not only by numerical proximity. Evaluate equal-digit overlap for reduced positive and negative slopes using exact interval partitions or Fourier coefficients. Compare special cases $y=bx$, $y=-x+c$, identical inputs, long rational periods and complementary digits. Prove sharpness or return rigorous bounds with witnesses. Do not promote a finite search.
4. Stretch: for every finite tuple in E find a basis modulo rational constants, clear denominators and express the joint empirical law as an average over finitely many rational translates of a torus image. Justify equidistribution on the relevant progressions by the same-stream law at base powers. Treat degenerate coordinates concentrated on cylinder boundaries separately. Determine whether rational polytope volume computes every finite block probability, marginal entropy or distance exactly. Distinguish computability of a limit from an effective convergence rate.

### C2. The Collatz intersection

Deduce which sparse-edit pairs in B can both lie in E. Distinguish A versus B, B versus E's parity partner (rename that stream to avoid a field-symbol collision), and two elements constructed by different selectors. Check ambiguous expansions and require genuinely infinitely many changes before asserting nonmembership. A finite change is permitted by the field. Try to force an infinite set of actual edits without changing B's conclusions, for instance by a second disjoint sparse schedule flipping supplied B bits with the state carried exactly. Explain why this does not automatically put a parity partner inside or outside the field.

Consider the converse geometric question: among absolutely normal numbers, does every infinite zero-density edit from a fixed E-member give a normal number outside E? Binary zero-density changes preserve ordinary binary word frequencies. Test what is needed for **absolute** normality; do not extrapolate to independent bases. Identify known theorems on normality-preserving additions, finite-state dimension and zero-entropy perturbations before claiming novelty. Give a proof or an explicit limit on the implication. Aim for one independently useful theorem or formalize the finite mismatch bound if the general implications are immediate.

## D · Beyond the shortcut map

The goal is an abstract, testable criterion explaining why an invertible digit conversion can decorrelate local statistics. Reuse B1's minimum valid lemma and the original source comparison. Decline analogies lacking a specified state and law.

**D1. A concrete next class.** Start with the 2-adic maps that divide even inputs by two and send odd inputs to $(a x+c)/2$ with fixed odd a,c. Compare $a=3,5,7,9,-3$ with $a=\pm1$. Derive the affine cut, unit slope, prefix bijection and the exact update and offset. Test whether the group generated by a modulo $2^r$ having bounded index uniformly in r suffices, combined with the positive probability of moving and the first-bit flip. Prove the requisite order growth from the actual valuations, checking signs and small r. No claim that all odd multipliers have the same cycles as 3.

**D2. State the abstract sufficient hypotheses.** Separate invertible prefix coding, retention of the same family after a cut, stationary state at a random cut, near-full conditional slope entropy, the unit difference in the flip, and uniform conditional averaging. Check the entropy of the recomputed record, not merely growth of a state counter. Identify which hypotheses are essential by identity and other finite-state controls. A deterministic finite-state transducer with constant input gives an eventual periodic output only under a clearly stated autonomous output model. Demonstrate the boundary of any stronger assertion.

**D3. Product outputs and circle of applicability.** Transfer the editor to a second valid map. Test whether one edit can produce individually normal partners for a fixed finite family or a suitably scheduled computable list. State the representation size and time bounds needed before a parameter enters. For a merely computable list use an admission schedule based on actually completed computation. A union bound only gives the separate marginal/product tests. Test duplicate and affinely related outputs before claiming joint independence across partners. A genuine multi-partner theorem needs mixed tests and a new argument. Compare known generalized Collatz literature, particularly previous parity conjugacies, before attributing novelty.

Stop when further generality no longer yields a new concrete conversion, a necessary hypothesis, an effective estimate or a decisive counterexample. Do not divert into cycle or divergence searches. For the unedited continuing prime string isolate the first missing state-count or decorrelation bound, and pursue only if a new input controls the initialized offsets.

## E · Formalize a multivariate guard on one selector

Read [LS-82](../notes/phase90/Field/README.md), [LS-83 and scope](../notes/phase90/Formal/README.md), [guard bridge](../NormalityChecker/Phase90GuardBridge.lean), [the actual theorem](../NormalityChecker/Phase90GuardTheorem.lean) and [prior all-degree words](../notes/phase89/Joint/README.md). Preserve previous algorithms and theorem names. Keep a table for every step showing the exact input stream, computability, effectivity and dependence on the class set.

1. Start with two distinct active generators and a third inactive label. Freeze the permutation orientation, fallback, rational interval arithmetic, cap, tie rule and actual forced history. Formalize the derivative comparison or a direct product guard for $W_0W_1$, then a quotient $W_0/W_1$. Control signs, missing labels, the pole margin, shared future mass, closed intervals and the possibility that an attempted guard must decline. An inactive coordinate must genuinely leave the tested rational expression unchanged.
2. Carry the admissible budget through the actual selection algorithm. Retain the common potential after forced choices, mixed characters, post-selection scope, partial shell, computable stabilization and denominator coverage. For the new stream, prove the needed joint or derivative separation without assuming that the guard eventually succeeds. Check a known positive-term lower bound when possible. A classical existence proof of a threshold, an executable search computing it and a closed-form bound are different claims.
3. Seek the strongest unconditional theorem pairing normality and irrationality exponent two for the same multivariate expression. Start with the product even if the full field is out of reach. Further candidates are every rational image of two generators, and a uniform finite-dimensional theorem. If a different computable selection rule is required, name it and state its actual scope. Never combine normality on one stream with approximation on another.
4. Independently test strengthening LS-83 from polynomial to **rational-function normality** on the verified one-generator stream. Establish the actual missing test menu. Polynomial normality does not itself imply normality after reciprocation. If the old code does not supply the test, preserve that distinction and assess the smallest new menu. No formal complexity claim without a proof.

Provide example evaluations at small parameters, a nontrivial declined guard, a counterexample to dropping the inactive-label check, decisive formal types, compiler logs, axiom and replay evidence. If blocked, deliver the strongest honest conditional bridge and exact missing proposition. No need to repeat a solved degree case solely to add declarations.

## F · Ternary profile and the separation of two discrepancy notions

Re-derive [GF-564 §2](../notes/phase65/w1-x-wildcard-opus.md) and [GF-647](../notes/phase90/Extremizers/README.md#base-three-changes-sign) independently. Here t ranges over **[0,2]**. Do not copy the binary domain, normalization or sign. With $s_i=\{3^i z\}$, $u_i=\{3^i t\}$, $K(u,z)=\min(u,z)-uz$ and $g(s)=(3s-1)_+/2-s$, the proposed signed profile before scaling is

~~~math
 F_3(t,z)=\sum_{i\ge0}3^{-i}
 \left[g(s_i)+\min(t,(3s_i-1)_+)-ts_i+K(u_i,z)\right].
~~~

Set $p(t)=\max_z F_3(t,z)$ and $q(t)=-\min_z F_3(t,z)$. Both are nonnegative by the endpoint zeros. Verify that the extreme and star profiles are respectively $(p+q)/(1+t)$ and $\max(p,q)/(1+t)$, with their distinct limit sets given by the continuous ranges over actual cuts. Reproduce $F_3(1/2,1/2)=3/8$ and $F_3(1/2,1/3)=-1/4$. A pointwise difference at one cut does not compare the two global minima.

**F1. Test the following new sign arguments before any deep search.**

- For $0\le t\le 1/2048$ try to prove $F_3(t,z)\le0$ uniformly. With $\delta=\min(z,1-z)$ the nonsweep summand is at most $-(1/2-2t)\|s_i\|$. Check separately the two halves and the break at $1/3$. The full sweep is bounded by $3\delta/2$. When $\delta\le1/81$ use the first four weighted norms, each equal to δ. Otherwise bound the first six sweep terms by $6t$ using $K(\{3^it\},z)\le3^it$ and the rest by $(3/8)3^{-6}$. Check the constants against the negative term at i = 0 and handle z = 0,1. If correct this gives a whole interval of **equality** of star and extreme discrepancy at leading order.
- For any fixed $1/2<t<2$ try $z=1-3^{-n}$. Up to a bounded number of terminal indices the nonsweep term is $(t-1/2)(1-s_i)$, so the weighted sum over these indices has size $(n-O_t(1))(t-1/2)3^{-n}$. Bound the remainder with its sign. For $z=3^{-n}$ try the opposite sign, controlling the whole sweep by $3z/2$. Check separately $t=1/2$ and $t=2$. If both arguments pass, locate the unresolved cuts in between. Do not assume the sign region is connected.
- Locate the onset or components of strict separation. Test whether the first positive lobe occurs at an exactly representable cut. If the sign arguments fail, exhibit the numerical or algebraic failure exactly and repair the narrowest statement.

**F2. Quantify the two envelopes.** Target rigorous separate minima and maxima, optimizer locations and a classification of equal versus strict cuts. Use explicit series tail bounds and either supporting envelopes or piecewise interval arithmetic. Validate partial-width asymptotics and genuine integer cuts using the earlier all-base formula. Test nondifferentiable endpoints and both sides of every wrap. Require a second independent verifier or kernel proof for headline constants. Give a plot with certified uncertainty, distinguish bounds from samples and compare all four extrema separately. Stop when further precision does not distinguish rival statements. A proved equality interval, separation region or exact obstruction counts even if no full closed form results.

## G · Two unresolved inputs for the actual logarithm

Read [CC-98 and the withdrawn claims](../notes/phase90/Logarithms/README.md), [the repair review](../reviews/phase90/C-recheck.md), [History §D2](../notes/phase89/History/README.md), [CrossBase §F3](../notes/phase89/CrossBase/README.md), [the dimension cost](../notes/phase88/Interpolation/README.md), [the all-qualities control](../notes/phase89/Sparse/README.md) and [periodic backgrounds](../notes/phase89/Sparse/Backgrounds.md). Do not infer that either missing argument was refuted. Use the genuine initial value $x=\ln 2$.

**First document the exact target.** With $P_v$ the specified nearest numerator, signed error $e_v=D2^v x-P_v$, and actual carry $k_v=P_{v+1}-2P_v$, reproduce the exact zero-carry window count, its equivalence to ordinary mean gaps and the incomplete endpoints. An equivalent reformulation alone is CC-98. For positive lower binary transition density, seek a genuine arithmetic upper bound on the fraction of all-zero carry windows for some fixed length, strictly below one in the limit superior. Allow arbitrarily long runs. A uniform exception-free linear onset would prohibit those runs and imply nonnormality. It is a much stronger and different target.

**G1. Mixed-quality minors.** Retain row-label incidence coordinate by coordinate. Determine exactly which feasible assignments can support a nonzero minor before applying absolute values. Separate distinct labels, matching, rank and signed determinant noncancellation. Test an exact finite rank obstruction, such as a forced zero block, deficient subset or repeated dependence, then either prove its persistence at the actual asymptotic parameters or exhibit a counterfamily with full rank. Do not discard the analytic error or assert that combinatorial distinctness guarantees a nonzero determinant. Identify the first consequence that escapes GF-625. Seek an ordinary-time estimate or at least a genuine improvement in the logarithmic occupancy cost and recalculate the resulting exponent.

**G2. Varying-residue overlap.** Recover the signed binary/ternary Bézout relation with the correct scale factors. Track the true initialized numerators across several comparable windows. Test the varying small determinant residue, not just residue one. Account for the full simplex slices and beta-integral comparison from Phase 90. Establish a new compatibility loss or construct an admissible overlap defeating the proposed inference. An isolated simultaneous block already exists under GF-642. The same x across all scales is necessary but may be insufficient.

**Stop rules.** State which implication each control actually tests. Use GF-632/634 for zero lower density, GF-648 for low complexity, BA-351 for slow gaps, GF-642 for paired blocks and the displacement controls for lost initialization. A proposal for positive transition density need not fail on an example which itself has positive density. Stop if the remaining estimate is the known scalar budget, relies on freely varied initialization or cannot move past the tested dimension cost and has no independent consequence. Report the exact obstruction and do not silently reuse a withdrawn closure claim.

Keep natural reciprocal-prime irrationality paused under [BA-352](../notes/phase90/Natural/README.md). B's prime companions are a different question. Do not repeat preceding-prime shifts, local carry tests or increasing finite denominator tables. Keep the earlier Pell, Stoneham, 4/11, π/e branches and permutation-pool Fourier search paused. Do not alter the unmodified LS-44 mechanism in an attempt to claim its outstanding finite-exponent result.

## H · Manuscripts, attribution and integration

### H1. Early owner decisions and release work

Audit the actual delivery and public state. Read [the Phase 90 publication record](../reviews/phase90/Publication.md), [the public index](data/public-preprints.toml), [the release ledger](../papers/alphaxiv-records.toml) and the owner's Phase 90 delivery including Owner-Decisions.md, the manuscript review, versioned worksheets and receipts. Check newer owner choices and public versions before relying on historical records. Use public read-only evidence. No live publisher calls, keys, signed-in account operations, pending-receipt changes, emails or social posts. An inaccessible page is not evidence of absence.

Give an early owner update with one consolidated decision card for unresolved issues, separately by paper. Reuse prior explicit decisions only within their actual scope. A private queue check belongs to the owner. Keep waiting on an author decision separate from waiting on mathematics. Continue independent work. Do not infer an approval from elapsed time.

- **Field 1.0 first.** The initial 13-page local review PDF SHA-256 is `50ab304ef9d28e64abfdd60f769bbda8621f94fbbd13ea6371b2bdaf279b17f4`. The Phase 90 research push has happened. Recheck the evidence links. Reconcile any Field, Guarded or Images release or pending match. Keep the two predecessors out of the separate posting queue. Correct field versus coefficient-field language and same-selector scope. If approved, replace private notices, rebuild cleanly, recheck and produce the exact manual upload copy. Do not delay an otherwise approved baseline merely to add C. If C is a short verified corollary, provide an optional reviewed addition and identify the changed version.
- **Profile 2.0.** The initial 15-page local review PDF SHA-256 is `02987f32490297c41f5e3b18de218380a0f0b91650c7ab279b819ea4bd0cc0d6`. Use the [existing public record](https://www.alphaxiv.org/abs/2612.signed-discrepancy-binary-champernowne) for a revision only. Check the current public version and pending status before advising a version number. Prioritize A1's verdict. If sound and independently rechecked, incorporate the strongest implication with an explicit tie caveat. Do not wait indefinitely for full uniqueness or overstate irrationality of M. Reconcile Figure 10, its labels, printed rights for retained material and new disclosure. Treat a substantial ternary theorem on its own merits.
- **Collatz manuscript.** Produce an actual private draft, with working title *Normal parity records from arbitrary binary sequences by sparse deterministic editing*. Lead with the most distinctive verified contribution, preferably exact recovery. Include the arithmetic cut, shortest correct finite lemma, prior-work attribution, edit construction, proof of all-prefix behavior, bit cost, effective versus efficient distinctions, reverse sampling, the original collision and new decoder, and the prime applications. Compare Plasma, earlier rStation papers and any intervening results. Preserve a valid baseline without speculative extensions. A paper that still imports the concentration step must say so plainly. If novelty or proof scope is too limited, deliver a clearly marked review note and the specific unblock condition. No claim to have resolved the Collatz conjecture.
- **Visits** remains held unless a focused comparison with the posted Discrepancy paper establishes a distinct prescribed-start contribution and the owner chooses a separate edition. **Counts** stays archived. Do not duplicate earlier public records. Check whether C, D or F warrant any further distinct treatment, favoring integration of short corollaries and avoiding fragmentation.

All editorial work is local-only. Create a fresh Phase 91 owner delivery beside earlier folders. Never overwrite originals or push private history. Include START-HERE in HTML and text with unambiguous **post now**, **wait for [specific item]**, **pending**, **already posted** or **do not submit separately** decisions. Distinguish private review copies from actual upload bytes. Never mark a document with a private notice as postable. Provide a separate versioned folder with TeX, sources, reviewed PDF, reader guide, proof map, bibliography, priority/overlap record, version history, hashes and clean double-build evidence for each candidate. Verify page references, visible math, clipping, printed metadata, public links and PDF bytes after all edits. Require mathematical and editorial review of the revised version, and a fresh check of substantive repairs. Keep open human priority and refereeing issues visible.

Provide manual alphaXiv fields, byline and license decisions, five AI contribution ratings with actual roles, model and harness provenance, pending/duplicate reminder, one private announcement draft checked against the URL-inclusive character budget and an optional targeted review question. No fabricated metadata or representation of approval. Only reviewed public-safe status belongs in `reviews/phase91/Publication.md`.

### H2. Research integration and records

Follow [AGENTS.md](../AGENTS.md), [registry schema](registry/SCHEMA.md), [benchmark rules](benchmarks/SCHEMA.md), [the running review instructions](../review/README.md) and [the Phase 90 comparison recipe](../notes/phase90/Integration/README.md). One coordinator owns the common files. Check each merged theorem and dependency against the correct version and algorithm. Document any disagreement and propagate corrections.

- Register each major result with permanent identifier, precise quantifiers, evidence, subject, relations, proof and scope. Decide IDs centrally. Avoid duplicate registrations for imported work. Distinguish pre-existing project proofs, reconstructed outside methods, new deductions, conditional inputs and negative controls. Use `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input` and `Open` correctly. Verify external versions at precise locators. A source statement, its application and a complete independent proof have different standing.
- Preserve the permanent roster and identifiers. Link named nonfinite results to the appropriate records. A normal companion, changed digits or a modified selector does not reclassify the source. Verify inherited formal and written baselines and the misleading shorthand noted above. Respect status rules.
- Supply one short plain-language blurb per result, at most 280 Unicode characters, and maintain the running results ledger. Update the chronology, direction page, relevant README survey, figures through their generator, constraints, graph, atlas, phase metadata and benchmark pointers. Verify existing IDs, anchor continuity, old fingerprints and every intentional exception. Include the Phase 90 receipt in chronology now and the Phase 91 receipt in the next refresh. Do not edit generated outputs by hand. Inspect rendered changed README formulas.
- Build and test the digest, full index, reader search and mobile/no-script routes. Supply a private versioned reader and immutable evidence map. Compare main, Phase 89, Phase 90, dispatch and final candidate using actual ancestry. Do not change historical scripts or baselines to make a new comparison pass. Generate new phase fixtures. Check the current audit runner's expected module set and phase range against the actual additions. Never just lower a gate or silently remove a check.

### H3. Verification and receipt

Use full-history Hail checkouts with tags, pinned packages and correct Lean, Python, Node and TeX. No WSL. For every consequential computation give independent exact predicates, input records, failed controls, replay commands, stdout and hashes. Run all new checkers from isolated scratch in `python3 -I -B` and `python3 -I -B -O` modes. Preserve expected failures, eliminate reliance on removable assertions and verify byte identity. Check old Collatz tests after path adaptation. Use strict arithmetic for asymptotic predicates and label illustrative finite data honestly.

Every new Lean module belongs to a single build unit. Sync after editing audit sources. Audit all public types, compile with fatal warnings and replay the kernel. Standard axioms only. No sorry, hidden axioms, omitted analytic assumptions or swaps of histories. Print the exact type of each new top-level formal result. Run the prescribed suite and any newly required gates in the real project environment.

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

Compare exact cited clauses before promoting sources. Record access limits. Check reader fingerprints against the new baseline with narrow reviewed exceptions, run the inventory, reviewer map, dedicated replays and offline browser acceptance, and compare two clean reader exports. Verify no unexpected regeneration. Commit integrated sources, append the ledger through that pin, write `review/phases/91.html` and revise relevant sections. Preserve release and historical review snapshots. Check profile diagrams, proof links, PDF references and search coverage.

~~~sh
python3 review/build.py --pdf
python3 review/build.py --check
~~~

Commit the reviewed sources and outputs as S, check freshness there and capture the full SHA in shell variable S. Refresh with `python3 scripts/refresh_proof_sources.py apply . "$S" --write`. Review the permitted lock-only changes and commit C. With that same S value in a clean detached full-history Hail checkout of C run

~~~sh
python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff
VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
~~~

Capture clean entry/exit, actual test totals, optional exclusions, runtimes, log hashes, warnings and all repaired failures. Repeat affected source, site, certificate and inventory checks. Repin and retest after source changes. Commit `reviews/phase91/Verification.md` alone on C after success. Verify the exact receipt diff. Audit all outgoing commits, including intermediate versions and deletions, for private materials, source caches, credentials, owner data and unintended scope. Cover every unmerged phase. Push only `research/phase-91-arithmetic-transformations` after verification and audit, confirm the remote tip and inspect representative pinned public files. No force push or release tags.

### H4. Merge and publication boundaries

Refresh live PR state and main at close. Distinguish the Phase 91-only range against Phase 90 from the cumulative unmerged range. If earlier branches were merged, squashed or rewritten, reconcile trees and ancestry before recommending a base. Use a read-only merge probe and document conflicts, unverified changes and the exact outgoing comparison. Prepare a PR packet with title, base, scope, mathematical reading order, attribution, tests, risk and post-merge Pages checks. Check for duplicate PRs and make one recommendation. No PR operation without separate explicit authorization and live T3 procedures. No merge or deployment. Test immutable evidence separately from Pages. Do not wait on owner release decisions to complete the verified research push.

## Final owner report

1. Lead with precise publication decisions for Field, Profile, Collatz and every remaining hold. Include version, actual public or local file, proof status, pending uncertainty, exact action and what changes each hold. State what was sent, posted or changed.
2. Explain the strongest proven finding and the strongest failed claim. Did A prove anything about uniqueness or irrationality, and of which object? Did B recover the original A or only the edited B? State the actual delay, prefix cost, convergence rate and conditioning scope. Include the old collision and an example of exact decoding.
3. Give C's classification, D's new map and failure control, E's exact selector and theorem types, F's sign regions and separate bounds, and G's genuine outcome on ln 2. Identify what remains unresolved for unmodified constants. Give one readable summary per new result, all changed benchmark fields and the first unsupplied premise. Finite tests certify only their stated finite facts. Cross-model review is not independent human peer review.
4. Link the ledger, digest, review, reader, reviewer map, verification receipt and private owner dashboard. Report dispatch/S/C/receipt SHAs, checks, warnings, skips, repairs, remote confirmation, PR recommendation, main and Pages separately. Rank at most three next questions with concrete first tests and stopping rules. Do not launch Phase 92.
