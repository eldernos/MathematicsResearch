# Phase 101 · Arithmetic synchronization and effective representation bounds

**Execution brief for a separate research session.** This document prepares the assignment. Execution begins when the owner hands it to a coordinator. Publication and repository integration into main remain separate decisions.

## The question and the decisions

Can the arithmetic starting value of ln 2 force binary digit changes at many widely separated positions, even where a locally consistent replacement history would fail? In parallel, close the quantitative gap between the size of a quadratic witness and its strict discrepancy margin. Test whether a field excluded by the current short constructions admits a genuinely different mechanism.

| Track | Share of research effort | Strong outcome | Decision if blocked |
|---|---:|---|---|
| A · Binary ln 2 | 40% maximum before reallocation | A stronger all-large-horizon lower bound on actual digit changes | Review after the first quarter of A. Stop unless a quantitative use of the incoming state survives the adversarial tests. |
| B · Quadratic height | 45% protected | One Lean witness with strict three-quarter discrepancy and controlled bit length, starting with √2 | Isolate the missing analytic estimate and prove the strongest independent components. |
| C · New field mechanism | 15% | A valid construction for √7 or an all-length obstruction in a specified new family | Stop at the first unresolved structural step. No escalation of coefficient scans alone. |

These are priorities within research time. Reserve time separately for review, integration and verification. If A stops at its first review, move the balance primarily to B, its independent proof check and the owner replay. Do not fill the budget with unrelated work. A negative decision can be the correct outcome. There is no result-count target.

[Previous results](../notes/phase100/Results.md) · [Verification](../reviews/phase100/Verification.md) · [Centennial retrospective](retrospective/retrospective-100.md) · [Objectives](research-objectives.md) · [Research directions](research-directions.md) · [Benchmark rules](benchmarks/SCHEMA.md) · [Registry rules](registry/SCHEMA.md)

## 0 · Authority, pins and working arrangements

Read AGENTS.md, the applicable environment instructions and the whole brief. Verify the following objects with Git. Stop only affected work if the base differs. Preserve unrelated changes and occupied branches. Do not reset or rewrite history.

| Phase 100 anchor | Commit | Tree |
|---|---|---|
| Reviewed S | `33f046961284984f11b539ffb379b850faee0e98` | `fdce3ebfea88d0e10e58891196c0a9ce74a902c2` |
| Verified C | `7a86357654d42df17701f2dac8c03a41de1c6b05` | `e82dec247879d47e064ce8c596db0fc1f567589e` |
| Receipt R | `ae9d327effebec464e7b1186475c1c1423b09a71` | `c70a97de95e2a34b7da5ff5017edfe2e40c8566a` |

Confirm R is a direct child of C adding only `reviews/phase100/Verification.md`. The **execution base** is the subsequent local `research/phase-101-dispatch` commit named in the launch prompt. Check its tree and parent R, then create or safely resume `research/phase-101-arithmetic-synchronization` there. Keep the local dispatch branch as received. Record exact hashes and trees. Check actual remote refs, worktrees, tags, releases, PRs and Pages read-only. Never build a new phase from the substantially older main.

The closing inventory is 1,029 registered statements (186 Lean, 33 mixed, 787 paper, 23 computation), 384 barriers, 488 modules and 7,607 indexed declarations. The 225-row historical mixed audit is closed. The 50 BC, 27 BF, 15 EOP and 28 OB identities remain fixed. Save baseline fingerprints, existing portal warnings and source assumptions before edits. Prior counts give comparisons, never acceptance quotas.

**Research only.** Keep the Phase 100 proof objects, review editions, freeze register, previous handovers, publication workspace and A007846 work intact. No account access, uploads, submission, outreach, license decisions, author attestation, publisher changes, PR operation, merge, main update, release, tag, deployment, queue submission, scheduled task or Phase 102. The only remote write under the execution brief is the verified Phase 101 research branch after the receipt and privacy gate. Flag a genuine correction promptly with a reproducer and separate private impact note. Do not change an existing manuscript. Public research files must stand alone without private inputs.

Follow current routing instructions. Before multi-child waves or after provider rate limits read the owner routing guide and run the required subscription check. Inspect orchestrator capabilities before the first delegate. Use disjoint prepared worktrees for implementation where authorized, no nested delegations. Use Claude 5.6 for Claude assignments where available, never through Cursor. Respect refusals and provider constraints. Prefer a fresh reviewer from a different provider. Wait for completion notifications. Isolate each Hail job and use Hail over SSH for Linux builds, Lean, verification and any TeX. No WSL. Keep private paths, routing details, request IDs, transcripts, credentials and runtime internals out of public files.

### Waves and ownership

1. **Baseline and independent first passes.** Coordinator records the branch and opens `notes/phase101/Results.md` with decisions, chronology and assumptions. Give A0, B0 and C0 only their problem briefs and indicated prior sources at Phase 100 R. Freeze their answers before releasing proposed arguments. A statement reader writes the expected B theorem before seeing the implementation. Record informed reviews honestly if separation is impossible.
2. **Parallel development.** A owns `notes/phase101/LogGrid/` and any Phase101Log modules. B owns `notes/phase101/QuarticHeight/` and Phase101Quartic modules. Split the analytic and height work at an agreed lemma signature. C owns `notes/phase101/TraceSeven/` and any Phase101Trace modules. D owns replay additions. Only the coordinator integrates shared imports, registry, audits, site, reviews and generated files. Supply actual reachable proof pins and exact patches where needed.
3. **First decision.** Write the A continuation decision before spending the remaining 30% of the overall research budget. Record the exact proposed inequality and identify the line at which it fails on a reset. Record the B interface and the C normalization before their larger proofs. Send the owner a short progress note with the decisions. Continue without waiting for routine approval.
4. **Challenge and consolidation.** Freeze each candidate and obtain independent mathematical and formal correspondence reviews. Recheck substantial repairs in fresh contexts with the original objections. Integrate only defensible claims, then complete the public replay, handover and exact-lock process below.

Each builder returns the strongest result, all quantifiers, proof and dependency links, finite controls, failed attempts worth preserving, first unresolved implication and a pin. Reviewers actively search for false statements, wrong signs, swapped quantifiers, mismatched witnesses, hidden hypotheses and prior results that subsume the claim. Record exact locators, severity, remedy and acceptance test. Narrow or remove claims with unresolved major findings. Cross-model review and Lean checking are distinct from independent human peer review.

### Conventions and baseline search

Use terminating expansions at radix rationals. For $b\ge2$ use $\{b^i x\}$ for $0\le i<N$ with the zeroth observation. Star discrepancy uses initial half-open intervals and extreme discrepancy uses all half-open intervals. Justify any transfer from circular arcs. Use natural logs except for bit counts. For positive n, bit length is $1+\lfloor\log_2 n\rfloor$. Write $\|y\|$ for distance to the nearest integer. A moving base only governs the specified horizon in that representation.

Read the appropriate previous notes, formal declarations and actual cited inputs before claiming a new theorem. Use the arithmetic research engine read-only where configured. Check the catalog, then relevant BC-09, BC-01, BC-04 and matching theorem-family records. Replay any certificate relied upon from a supported payload, recording verifier, scope and hash. An absent store means unknown coverage. Never initialize or alter a production store. Perform a bounded literature comparison for each serious claim, tracing cited papers to exact statements and checking versions, hypotheses and overlaps. Record search terms, dates and access gaps. No global priority claim.

## A · Retain the initial value in the binary expansion of ln 2

**Success standard.** Improve the [CC-90 lower bound](../notes/phase88/Radices/SharedFibre.md) for the unchanged number in the fixed base 2, at every sufficiently large horizon. A weaker subsequence result must be labeled separately. No deduction of positive density, normality or nonnormality from sublinear lower bounds.

Read [CC-03 and CC-98](registry/CC.toml), [prime cancellation](../NormalityChecker/PrimeCancellation.lean), [denominator growth](../NormalityChecker/DenominatorGrowth.lean), [History §D2](../notes/phase89/History/README.md), [sparse controls](../notes/phase89/Sparse/Backgrounds.md), [initialized residues](../notes/phase90/Logarithms/README.md) and [GF-677](../notes/phase94/Results.md). Check CC-01's alternate truncation if used. Distinguish what survives at a prime in a reduced denominator from an estimate in the ordinary real metric.

### A1 · Independently establish the reduction

Let $T_x(L)$ count adjacent unequal pairs among the first L binary fractional digits, excluding a transition past the last bit. Let $M=2^s$, $s\ge2$. Use primes $M\le p<2M$ and integers $M/2\le j<M$. Define

~~~math
F_0=0,\qquad F_n=\sum_{k=1}^n\frac{2^{n-k}}k,\qquad
B(M)=\sum_{p,j}\|F_{pj}\|.
~~~

Check all of the following before use.

- For every real x and positive L, $\sum_{0\le n<L}\|2^nx\|\le T_x(L)+1$. Charge a term at the start of r remaining equal bits by $2^{-r}$ and sum run by run, including the last unfinished run.
- The positions $pj$ are unique since $j<M\le p$. They lie in $[M^2/2,2M^2)$, with disjoint half-open ranges at successive dyadic scales. Check both endpoints and the first grid.
- $F_{n+1}=2F_n+1/(n+1)$ and $0<2^n\ln2-F_n<1/(n+1)$. The distance function is 1-Lipschitz. Fewer than or equal to $M^2/2$ samples cost less than one unit of total truncation error per scale.
- Hence for every integer $S\ge2$,

~~~math
T_{\ln2}(2\cdot4^S)+1\ \ge\ \sum_{s=2}^S\bigl(B(2^s)-1\bigr).
~~~

**Open step.** Seek $\sum_{s=2}^S B(2^s)\gg S^2$ for all sufficiently large S. A bound $B(2^s)\gg s$ on a positive lower proportion of scales suffices after summing. Prove the passage to all large N using monotonicity and the ratio four. This would yield $T_{\ln2}(N)\gg(\log N)^2$. Measure weaker results against $S^{3/2}/\log S$ after subtracting the accumulated errors. A ratio tending to infinity establishes an order gain. A large constant or occasional record does not.

### A2 · Arithmetic input and the missing estimate

For $1\le j<p$, verify the following statement in the localization at p, reducing only rationals whose denominator is prime to p after the indicated multiplication.

~~~math
p F_{pj}=\sum_{\ell=1}^j\frac{2^{p(j-\ell)}}{\ell}
 +p\sum_{\substack{1\le k\le pj\\p\nmid k}}\frac{2^{pj-k}}k
 \equiv F_j\pmod p.
~~~

Use Fermat's little theorem. Audit `scaled_mod` and `prime_cancellation` first. Treat this relation as inherited or elementary where appropriate. The opportunity is its joint use over p and j. Separate the pieces in ordinary real arithmetic before reducing. Write explicitly which information a reduction destroys and what forces signs or carries to fit together across products.

Try two tests in order. First fix j and track whether a single earlier numerator restricts how often the complementary contributions can cancel it across primes. Then retain the exact incoming rational at consecutive cuts, writing

~~~math
F_v=2^{v-u}F_u+\sum_{k=u+1}^v 2^{v-k}/k
\qquad (0\le u<v).
~~~

Test a signed or weighted estimate that shares this state across many rows. Charge overlaps and all omitted tails. Give an explicit loss budget converting its conclusion to A1. Do not assume independent residues, use an invented distribution on the initial state, or replace a desired lower bound by its equivalent without an independent proof.

### A3 · Adversarial reset and first review

For $a=M^2/2$ and separately $a=M^2$, take $Q$ to be $\mathrm{lcm}(1,\ldots,a)$ stripped of every full prime power belonging to primes in $[M,2M)$. Justify $\log Q=a+o(a)$ from Chebyshev growth and a removed mass $O(M\log M)$. For the bound needed here a sufficient lower estimate from CC-03 and divisibility also works.

Choose an integer d so that $\|2^a\ln2+d/Q\|\le1/(2Q)$. On $a\le n<2a$ use

~~~math
F'_n=F_n+2^{n-a}d/Q .
~~~

Keep the small $F_j$ fixed. Verify the recurrence inside the window, the divisibility of denominators by the allowed lcm in the direction $\mathrm{den}(F'_n)\mid\mathrm{lcm}(1,\ldots,n)$, and all the sampled prime congruences. Show

~~~math
\|F'_n\|\le 2^{n-a}/(2Q)+1/(n+1).
~~~

Even summed over the full window the cost stays bounded. The two independent resets cover the grid. This example permits arbitrary starts in the two windows. It may break exact reduced-denominator identities, the incoming recurrence, or the common state at their join. Do not grant it constraints it does not satisfy. Distinguish a relaxed local model, a single free start advancing through both windows, and the actual sequence from zero. Failure to extend the example to a single state proves no estimate for ln 2.

**Exact controls.** Begin at M = 4, 8, 16, 32. Compare rational recurrence against independently scaled integer sums, verify sample uniqueness, clipping and tail charges, and certify d with rational enclosures refined until a nearest choice is decided. No floating comparisons. A tiny reset may be trivial. Exhibit a documented nonzero perturbation before claiming a broken join. Include wrong-index, duplicate-pair, altered start and denominator-direction mutations. For $p=5,j=3$, $F_3=16/3$ reduces to 2 modulo 5 and $5F_{16}$ reduces to 4. The shift by one can coincide when the original residue vanishes, so use a witnessed failure.

**Continue A only** after an independent reader identifies a quantitative inequality or sublemma with a proved gain using a constraint the reset violates, and the builder shows how the remaining loss could beat CC-90. If all usable estimates survive the resets, reduce to scalar approximation bounds or require the conclusion as an assumption, stop the main attack. Preserve the sharpest precise limitation, with a theorem only if it adds real scope beyond existing barriers. No longer digit runs. Prioritize a Lean reduction using existing `logPrefix` and transition definitions if it serves an accepted result. Explicitly distinguish a conditional transfer from the open lower bound.

## B · Strict three quarters with a bound on the same base

This is the protected formal deliverable. Start with √2, then the golden ratio. Read [Phase 98 D1](../notes/phase98/HalfThreshold/README.md), [mixed traces](../notes/phase98/MixedTraces/README.md), [qualitative steering](../NormalityChecker/Phase99WeylSteering.lean), [the mixed Lean engine](../NormalityChecker/Phase99MixedTraces.lean), [bounded indices](../NormalityChecker/Phase100QuadraticSize.lean), and [Phase 100 steering](../NormalityChecker/Phase100SteeringClosure.lean).

### B1 · Freeze the exact target first

For each fixed x with the required data, seek a natural K fixed before N such that

~~~math
\forall N\ge5\quad\exists b\in\mathbb N,\quad b\ge2,\quad
\ell(b)\le K N^2(1+\lceil\log_2(N+1)\rceil),\quad
D_N(x;b)>\frac34+\frac1{8N}.
~~~

Use the actual extreme `radixDiscrepancy`. A named √2 theorem must have no unproved data or steering hypothesis. Express ceilings with exact natural operations and include any bridge to the displayed bit length. The predicate $b\le2^E$ permits $E+1$ bits. Prove a conversion, absorbing the extra bit in K if necessary. The chosen b may vary with N.

This height order already has a paper proof in GF-715 for norm-minus-one unit data. Credit the new contribution as end-to-end formalization unless something stronger is proved. GF-718 already proves the qualitative strict result. GF-725 already proves a quadratic bit estimate for a different threshold. Check whether the algebraic data structures themselves imply the quadratic lower estimate before generalizing. Do not silently strengthen the assumptions of existing theorems.

### B2 · Analytic interface and independent routes

For the original mixed engine with multiplier A, set $\alpha=-12A^4x$. Prove for positive N a bound

~~~math
\exists\, q\in\mathbb N,\qquad
1\le q\le C_\alpha N^d,\qquad 0<\{\alpha q^4\}<1/(32N).
~~~

Here d and the positive constant must be independent of N. Track whether they are effective. A fixed polynomial of any proved degree suffices for B1. Prove the input $\|m\alpha\|>1/(Cm)$ for positive integers m using the nonzero integer obtained by evaluating a quadratic at the nearest rational with denominator m. Account for the leading coefficient, signs, conjugates and the case of a negative coefficient. Establish a reusable lemma under the explicit estimate and discharge it for the actual coefficient. Mere irrationality and the ultrafilter recurrence do not supply this time bound.

**Primary route.** Rebuild D1 with the shifted triangular tent, bounded shifts, differencing on arbitrary contiguous subintervals, and a final linear geometric sum. Check the normalization by the original total length at every differencing stage. Verify all losses and integer roundings before relying on the written ceiling $3\cdot2^{125}C c^{24}N^{24}$ at $c=32$. This is a proof bound, never a request to scan that many integers.

**Alternative finite route to check independently.** If infinite-series formalization dominates the effort, try a finite shifted Fejér kernel. Write $e(t)=\exp(2\pi i t)$, $w=1/(32N)$, and take an integer $H\ge 4/w^2$. Test

~~~math
K_H(t)=H^{-1}\left|\sum_{r=0}^{H-1}e(r(t-w/2))\right|^2 .
~~~

Outside the open target interval modulo one, the distance to the center is at least $w/2$. Check the resulting geometric bound $K_H\le 1/(Hw^2)\le1/4$, including the endpoints. Its constant coefficient is 1 and the sum of the absolute nonconstant coefficients is $H-1$. A uniform bound $1/(2H)$ on the normalized frequency sums for $1\le h<H$ forces a sample average greater than $1/2$. Derive a polynomial length sufficient for that bound using three differences and the quadratic lower estimate at every nonzero product frequency. Track the factor 24 and all shifts. Use the simplest sound route. Do not carry D1's exponent into this alternative without proving it. If using a symmetric nearest-integer interval instead, prove exactly what the downstream sign and discrepancy lemmas require.

### B3 · Preserve the witness through the height proof

Develop this part in parallel under B2's exact interface. Reuse `NormNegOneUnitData.bounded_index` as a pattern, replacing the budget for $4A$ by one for $4Aq$. With $m=2\lceil N/2\rceil$ choose odd k after q. Require both

~~~math
|x-\bar x|(4Aq)^N/u^k<1/(32N),\qquad
u^k\le 2^{C' N(1+\lceil\log_2(N+1)\rceil)}.
~~~

Carry that exact k, q and m through `base_spec`, `steered_hits`, the extra hit at time four and the circular interval count. Extract the bounded-index variant of `steered_index` if needed. Calling a lemma that chooses an uncontrolled k a second time loses the result. Check all four residue classes of N, especially 5 through 8, time zero, strict arc endpoints and possible aliasing. Give an exact symbolic certificate path for large witnesses where materializing the base is infeasible.

**Order of extensions.** Close √2 first, then φ, then the strongest correct data-level result. If time permits, try √34 and √3 with their own [opposite-norm formulas](../notes/phase99/OppositeNorms/README.md), denominator clearing, polynomial coefficient, signed residual and post-q guard. Compare the search-free √34 route. Transferring a norm-minus-one unit proof directly to those fields is invalid. A true stretch is removing the log loss, lowering the exponent, or reaching a stronger threshold at a comparable height. Keep the $2^N$ cap, bit complexity, algorithmic runtime and star discrepancy as separate claims.

**B verdict.** Report separately the quantitative recurrence, bounded conditional composition, unconditional named specializations, quality of the height bound and any algorithmic claim. A downstream theorem conditional on polynomial steering remains conditional even if the paper establishes the input. Preserve successful independent lemmas if a joint proof stalls. No renamed copies of prior results.

## C · The √7 test beyond short norm constructions

Read [GF-721 and BA-383](../notes/phase99/TraceClassification/README.md), [the independent classification attempt](../reviews/phase99/D0-blind.md) and BA-381. Work over $K=\mathbb Q(\sqrt7)$, using the nontrivial field conjugation. For a nonzero Laurent polynomial g over K set

~~~math
A(Y)=g(Y)\bar g(Y^{-1}),\qquad P(X,Y)=Xg(Y)+X^{-1}\bar g(Y^{-1}).
~~~

At even time $2s$ the two-variable central coefficient of $P^{2s}$ is $\binom{2s}s[Y^0]A^s$. Odd times vanish by X parity. Vanishing at all odd s would cover the time classes needed for the unsteered three-quarter mechanism. A strict bound still needs extra control. Distinguish formal zeros, small residuals, true finite discrepancy and a uniform improvement above three quarters.

1. Recheck the modulo-7 descent excluding rational norms −1 and −2. Normalize translation, common step, reversal and nonzero scaling, recording what each operation preserves. Avoid reciprocal, independent paired or disjoint-block families already covered. Start with genuinely unequal gaps or nonreciprocal support of four or more terms. A short unequal-gap case may be used as a diagnostic.
2. **Proposed preliminary exclusion.** If A has only odd exponents after normalization, then $A(-Y)=-A(Y)$. At 1, if $g(1)\ne0$, the ratio $g(-1)/g(1)$ has norm −1. If it vanishes, compare multiplicities at ±1, cancel the common power of $Y^2-1$ in g, and check that the autocorrelation of the removed factor is even. Prove each implication or supply a counterexample. A proof about odd support does not settle vanishing of all odd moments. Compare to the analogous test when the lag set is contained in a proper sublattice. Do not apply the filter to a compressed A without proving the required factorization.
3. Reduce $[Y^0]A$, $[Y^0]A^3$ and $[Y^0]A^5$ over exact quadratic pairs. Account for repeated-index resonances and signs. Independently recompute by convolution and direct expansion. Include a known norm −1 and norm −2 positive control, a nonvanishing reciprocal example and the previously missed signed four-step resonance. Freeze one support class and a small search budget before enumerating. No larger scans solely for more zeros.
4. A candidate must yield a proof for all relevant orders. Test a symmetry, coefficient recurrence or a proved obstruction for the full family. If successful, clear denominators and supply a nonaliasing specialization to integer bases, rigorous tail estimates, actual hit counts and the exact conclusion for √7. Check boundary heights directly. No field-wide claim from one input. Surpassing $3/4+\eta$ for fixed positive η is a separate problem.
5. Stop if the method needs unproved cancellation in arbitrary moments or tests only bounded supports and heights. Record the precise scope and the first failed identity. Formalize a general obstruction or constructive bridge where tractable, without displacing B.

## D · Assurance, replay and finite evidence

**Evidence policy.** Use the project's seven evidence labels. Every new headline gets an expected mathematical specification written independently of the proof, an exact declaration or proof locator, quantified assumptions, direction of implication, named controls and the strongest nearby statement left open. Resolve hidden premises before promotion. Use Lean for central results wherever possible. Preserve genuine paper achievements as paper proofs. Pin external inputs with versions and theorem numbers. Finite data support only the enumerated claims. Never infer logical impossibility, computational hardness or statistical behavior from an unsuccessful search.

Preserve the [Phase 100 replay](../notes/phase100/OwnerReplay/README.md) at its own C. Extend the public one-command path in Phase 101 with a versioned consumer or additive runner. Maintain compatibility with the original command at the old pin. Carry forward all 48 headline declarations, four controls, 51 distinct propositions, 25 definition checks and 20 negative mutations at their proper scopes. Keep the earlier conditional premises of H-24, H-25, H-29 and X-01 visible. Report distinct propositions, controls, mutations, groups and imported modules separately.

For the new formal results use independently authored expected types, definitional comparison to the complete declaration, definition checks, strict compilation, axiom checks and individual kernel replay of the public project closure. Include the actual digit convention, distance, Taylor state, discrepancy, size, quantifier order and all data constructors relevant to each new theorem. Prevent circular expected types defined by copying the implementation or referring to the theorem being checked. Permit only subsets of `propext`, `Classical.choice` and `Quot.sound`. No placeholders, axiom additions, unsafe shortcuts, suppressed warnings or silently omitted checks.

Require specific rejected controls for every delivered layer. Include two independently existential bases, K chosen after N, non-strict inequality, missing horizon, missing q cap, $2^E$ versus E bits, switched steering sign, star in place of extreme, promotion of a conditional A bound and odd support substituted for odd moments. Test only relevant controls and explain omissions. Distinguish a formula mismatch detected by the checker from a mathematical counterexample. A mutant that fails for an unrelated parse error does not count.

Every consequential finite claim needs checked inputs, deterministic fixtures, exact integer or certified rational arithmetic, expected scope and corruption tests. Run isolated scripts with `python3 -I -B` and `python3 -I -B -O`. Compare return codes, stdout bytes and stderr. Use an independent implementation for decisive examples. Archive the smallest counterexample to any withdrawn assertion. Provide an owner-readable worked example per successful track, identifying the finite and universal steps.

## E · Integration, verification and reproducibility

The coordinator owns the final integration. Apply the phase-close rules in AGENTS.md. Keep the public tree focused on mathematics and reproduction. Retain physical logs, private manifests, review administration, private inputs and any publication impact note outside Git.

1. Update the dated results and assumptions ledger, challenge reports and actual evidence labels. Register major results once in the correct family, with permanent IDs, groups, quantifiers, narrowly typed relations and an accurate blurb within 280 Unicode characters. Add genuine barriers only with scope, mechanism, witness and exclusion. Keep proved statements separate from open questions and exploratory attempts. Link relevant nonfinite records to benchmarks. Mathematical status changes require a theorem meeting the exact field, base and quantifiers. Report evidence changes separately.
2. Add the Phase 101 record, modules, folders, review and available receipts using project conventions. Do not create dangling references to the future receipt. Preserve earlier receipts and list all 1,029 baseline results in the fingerprint reconciliation, with a reviewed exception list for genuine corrections. Check all existing 384 barrier IDs, the four rosters and relevant external inputs. Refresh the research directions and affected hand-written counts. Leave the centennial retrospective as a historical document. Update the readable README survey only as needed. Respect actual byte and word caps, inspect any changed formulas at rendered widths and avoid editing generated products by hand.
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

4. Follow [review instructions](../review/README.md). Record the actual integration pin in the review ledger, update `review/commits.tsv`, write `review/phases/101.html`, revise affected sections, build the PDF on Hail and check the generated review. Inspect the changed pages, 320px site with and without JavaScript, search, formulas, links and offline reader. Produce two clean byte-identical reader exports. Compare incremental and cumulative reviewer maps. Check root and phase summaries for overclaims and stale status counts.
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

6. Only after success, add `reviews/phase101/Verification.md` alone as receipt R. Check parent C and the single-file diff. Scan the full outgoing history, commit messages, intermediate blobs and receipt for privacy, credentials, paths and unintended files. Check cumulative and incremental differences and integration feasibility against live main without modifying it. Push only `research/phase-101-arithmetic-synchronization` at R without force. Confirm the remote identity and immutable anonymous access to C, R, proof files and the receipt. Never publish the dispatch branch separately.
7. A fresh operator uses an unused anonymous public clone detached at C, documented prerequisites and the public command, with no private files or project build products. Record the dependency cache status and compare semantic statements, hypotheses, axioms, definition checks, controls and results with the pre-push run. Store post-push evidence privately and record it as post-push. Report any failure as a reproducibility blocker. Do not backdate the receipt or rewrite a pushed pin. Clean only owned scratch, checking absolute paths and Windows junctions before cleanup.

## Owner handover and next decision

Provide a private Phase 101 handover and a separate offline reader alongside earlier deliveries, without touching publication materials. Include a short start page, per-claim table, independent reader outcomes, strong failed attempts, reproducible proof and test commands, hashes, public-clone comparison, reviewer maps and exact new proof links. State plainly where the formal result ends. No draft publication bundle.

In the final owner report answer these questions first.

1. **Did anything improve for the actual binary digits of ln 2?** State the old and new asymptotic orders, any subsequence or conditional scope, the first decisive inequality, whether both resets and the common-start test were addressed, and the decision to continue or stop. If no gain, say so first.
2. **Is there a single bounded base with strict discrepancy above three quarters?** Give the literal theorem per input, the q bound, height, minimum N, discrepancy type and Lean replay ID. Separate new mathematics from formalization, polynomial height from bit-time and changing bases from fixed-base information.
3. **What was learned about √7?** State the surviving family, excluded mechanisms, all-orders status, arithmetic lift and remaining counterexample or premise.
4. **What can the owner independently reproduce?** Give the tested one-command procedure at exact C and the public-clone outcome. Report counts, controls, paper gaps, inherited warnings, failures and fixes. List benchmark changes, dispatch/S/C/R pins and trees, private paths, research-branch identity and actual main, tag, PR, Pages and external-action state.
5. Rank up to three subsequent questions with a first discriminating test and stop condition. Reopen fixed-base work only with a genuine use of initialization. Keep critical Fourier saturation as the next independent analysis option and scattered-bit access as a separate information-theory option. Defer P versus NP implications without a new algorithm or reduction. Keep ordinary prime order, additional Champernowne scans, unrelated classical searches and A007846 outside scope. Finish with the evidence and the decision. No next phase or publication action.
