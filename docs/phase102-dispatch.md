# Phase 102 · Critical Fourier decay and quadratic trace obstructions

**Research dispatch for a future execution session.** Begin only when the owner hands the assignment to the coordinator. Publication, repository integration into main, and the A007846 investigation remain separate.

## 1. The decision we want

For a fixed discrepancy tolerance, must a probability measure meet infinitely many progressively stronger Fourier bounds to exhibit the usual exponential base-range law? Or can **one finite decay coefficient** suffice? Start at tolerance one half. Resolve the lower rate first. Try for the two-sided law independently. A second project asks whether the obstruction for √7 persists beyond four coefficients of minimum valuation.

| Allocation of research effort | Question | Minimum worthwhile output |
|---|---|---|
| 40% · A | Does one finite coefficient force the sharp lower rate? | A theorem with one coefficient independent of rate slack, or an explicit limitation on that mechanism. |
| 20% · B | Can one force a failure by the matching horizon using two rows? | A two-row estimate with summable relative error, or an exact account of the first missing bound. |
| 15% · C | Can a singular law cross the known obstruction? | A counterexample beyond the known class or a structural restriction on a genuinely larger class. |
| 20% · D | Can the √7 obstruction be made structural? | A new support-independent test, an exact five-term result for arbitrary gaps, or a genuine surviving mechanism with a proof of its scope. |
| 5% maximum · E | Is there new information on fixed inputs or query access? | A short go/no-go assessment. Do no further experiments without the specific entry conditions below. |

These are preferences for discovery time. Formalization, independent review, reproducibility and cleanup are protected throughout. Reserve roughly one third of total effort for those tasks, with more available if a candidate proof emerges. If A and B close, redirect most of C to adversarial verification, explicit constants and the sharpness question. If one fails, preserve independent progress on the other. No quota for results, scans or running time.

[Prior results](../notes/phase101/Results.md) · [Receipt](../reviews/phase101/Verification.md) · [Prior owner replay](../notes/phase101/OwnerReplay/README.md) · [Centennial assessment](retrospective/retrospective-100.md) · [Directions](research-directions.md) · [Objectives](research-objectives.md) · [Registry rules](registry/SCHEMA.md) · [Benchmarks](benchmarks/SCHEMA.md)

## 2. Starting state and authority

Read the current instructions and AGENTS.md in full. Verify these objects with Git. The local instructions commit after the receipt is intentional. Use the later dispatch commit supplied in the launch prompt, with that instructions commit as parent.

| Anchor | Commit | Tree |
|---|---|---|
| Reviewed S101 | `8925c521fbd52c0c376d20b281d765747f449ee0` | `001caf0c050a59d9de15901284750595bd74a238` |
| Verified C101 | `e9d7052c8602c65eb7c6b25443ed9f14a89e77d2` | `cf1846470db96340a6f928aec04e1b02f132decc` |
| Receipt R101 | `7b5e166a4a273f17762374eff225c7d25d6c33d5` | `c8a3eff9a0ac1e1288ce090c43982069eeb27b59` |
| Local cleanup policy | `067138efc2ac7dda29459d8b37c21e0e70d76984` | `f472d2feee90b5c2c9cffdcfc654af8ac066bebf` |

Confirm the last two deltas are respectively the single Phase 101 receipt and AGENTS.md alone. Check the parent and tree of `research/phase-102-dispatch`. From that exact local dispatch create or safely resume `research/phase-102-critical-fourier`. Keep the instructions commit in its ancestry. Do not reset a dirty or occupied checkout. Record actual remote refs, main, tags, releases, PR and Pages state read-only. No private inputs are needed to reproduce public results.

Baseline at R101 is 1,032 statements, 385 barriers, 494 Lean modules in seven units and 7,620 indexed declarations. Record the actual current evidence counts, statement and blurb fingerprints, benchmark fields and warning set. The 50 BC, 27 BF, 15 EOP and 28 OB identities are permanent. The historical audit is closed. Keep existing snapshots and receipts intact.

**Only the verified Phase 102 research branch may be pushed, after the receipt and privacy gate.** No uploads, author or license decisions, publisher actions, messages to others, account operations, PR actions, merges, tags, releases, main update, deployment, scheduled tasks, external search jobs or next phase. Keep the Phase 100 publication handover and all prior deliveries unchanged. Record any actual error with source locations and reproduction evidence privately for the owner. Do not assemble or update a manuscript or infer submission clearance.

### Organization and independence

Follow the current routing instructions. Before multi-child waves and after provider rate limits, read the local routing guide and run the required usage check. Inspect orchestrator capabilities before first delegation. Disjoint worktree implementation and fresh independent reviews are authorized during execution. Use Claude 5.6 for any Claude assignments where available, never via Cursor. Respect provider and tool restrictions. Prefer a different provider for the challenge. No nested waves or polling loops. Use completion notifications. Give each worker a reachable revision or complete authorized patch. The coordinator alone integrates shared files and pushes.

- **Wave 0.** Open `notes/phase102/Results.md` with the current decisions first and a dated chronology. Record the pins, goals and stop rules. Obtain problem-only first passes A0, B0 and D0 at R101 before showing the candidate proof or this brief. Have an independent statement reader F0 write expected types from mathematical targets before seeing the proposed implementation. Record a prior exposure or unavailable independent pass honestly. Do not pass off an informed check as blind.
- **Wave 1.** A owns `notes/phase102/Lower/`. B owns `notes/phase102/Upper/`. C owns `notes/phase102/Sharpness/`. D owns `notes/phase102/TraceSeven/`. Give each distinct module names. Formal leads agree on the shared interface early. After the independent answers are frozen, disclose the private candidate argument to its assigned reviewers. Reconstruct public mathematics from primary definitions with full proof dependencies.
- **Wave 2.** At the first substantive checkpoint report which constants have been fixed, which estimates are conditional and whether any slack dependence or false transfer remains. Advance or redirect each route with reasons. F owns the new Lean composition, semantic checks and replay. Let the coordinator handle the E screening and integration. Compare serious candidates with primary literature, including precise theorem numbers, current versions, hypotheses, citations and access gaps. No priority claim from an empty search.
- **Wave 3.** Freeze proof candidates. Challenge the exact statements and the key estimates independently. Classify defects by severity with locators, reproducer and acceptance criterion. Give a fresh recheck the original brief, objections and repaired sources. Resolve every blocker or major finding or narrow the result. Preserve disagreement in the audit. Continue to the exact-lock gate, anonymous replay and cleanup.

## 3. Target contract

On the circle sample $\{b^ix\}$ at $0\le i<N$ for integer $b\ge2$. Include the shared zeroth sample. Use terminating expansions. Extreme discrepancy is the supremum of absolute empirical mass minus length over half-open intervals. Star discrepancy restricts to initial intervals. Justify any use of positive excess over circular arcs by complements, including wrapping and endpoints. A pass means discrepancy at most $\epsilon$. Equality passes.

Write B and B-star for the largest consecutive base endpoint through which bases starting at 2 pass at N. Use 1 if base 2 fails, infinity if all pass. P and P-star require the same bases to pass for every later length including N with the same tolerance. Use natural logs. Define

~~~math
I=I(1/2)=\inf_{0<p<1/2}
\left[(p+1/2)\log\frac{p+1/2}{p}+
(1/2-p)\log\frac{1/2-p}{1-p}\right].
~~~

Let $T_\mu(H)=\sup_{h\in\mathbb Z,\ |h|\ge H}|\widehat\mu(h)|$. Use the class of Borel probability measures satisfying

~~~math
T_\mu(H)\le C_\mu\exp(-c\sqrt{\log H})\qquad(H\ge H_\mu)
~~~

for finite positive constants $C_\mu,H_\mu$ with $H_\mu\ge1$. Keep this class, eventual prefactor one, and global prefactor one separate. A strict decrease of c can absorb a prefactor. It does not establish a statement at the identical endpoint.

**A, primary theorem.** There exists $0<c_0<\infty$ such that for every measure in this class at $c_0$, almost every x satisfies

~~~math
\liminf_{N\to\infty}\frac{\log B_x(N,1/2)}{N}\ge I.
~~~

The class infimum of the essential infima is then exactly I since Lebesgue measure belongs. Check the instantaneous-to-persistent lower-rate identity and the star inequalities. **B, companion theorem.** Seek a single finite coefficient giving the limsup at most I for B-star. Combining the two at the larger coefficient yields all four limits. Proving A alone leaves the upper question open. A two-sided result may use a different sufficient coefficient from A. An upper bound on a saturation threshold need not be optimal or attained at its infimum.

In both targets the same coefficient must work as positive rate slack η tends to zero. Onsets may depend on the measure and η. Prove the countable intersection step. If successful, test a single predetermined injective list, then countable collections and each other fixed tolerance with its own coefficient. Define trial index by the first failing trial, including the infinite case. Check the off-by-one convention against the actual Lean range definition. A list may be nonmonotone and arbitrarily fast growing. It is fixed before sampling x. Do not interchange all lists and almost every x.

### Read before claiming progress

- [GF-674 lower law](../notes/phase94/Fourier/Lower/README.md) and [upper law](../notes/phase94/Fourier/Upper/README.md). Identify every use of the universal decay assumption. In the current Lean library inspect [Phase94FourierRange](../NormalityChecker/Phase94FourierRange.lean) and [Phase98HeadlineClosures](../NormalityChecker/Phase98HeadlineClosures.lean).
- [GF-689](../notes/phase95/Critical/README.md) and [GF-699](../notes/phase96/Saturation/README.md). For $c\ge140000$ check the written deficit bound $e^2\exp(-\exp(c/10000))$. A strictly positive allowance, however tiny, cannot prove exact saturation. Avoid BA-370 and BA-373.
- [GF-707 §§2–7](../notes/phase97/Fluctuations/README.md), [GF-711 §3](../notes/phase97/Structural/README.md) and the actual [barrier definitions](atlas/barriers.toml). The final fluctuation theory invoked stronger quantifiers. Audit the constants actually needed for a **fixed** moment and fixed polynomial accuracy. Do not transfer the whole theory by analogy.
- The known floor for each lower-rate saturation threshold is $\sqrt{2I}\approx1.0317925265$. The explicit global witness at $c=101/100$ and lower rate at most $2661/5000<I$ lies strictly below that floor. Its existence and a finite sufficient coefficient would be consistent. Reproduce the distinctions before attempting optimization.

## A · A finite coefficient for the lower rate

**First discriminating test.** Can one prove a uniform one-row estimate with an exponential rate I, polynomial losses allowed, for all $b\ge e^{\gamma N}$ with one fixed $\gamma>0$? Use a separate small-base theorem only below that level. If the argument chooses γ or its decay coefficient anew at each slack, identify the dependence and repair it before claiming closure.

1. Extract a uniform small positive exponent from the written GF-674 Corollary 2.1 at coefficient 1 or prove it directly. Fix $0<\gamma<I/2$ strictly below it. Check that γ can be fixed before the measure and the slack. If the formal statement gives only pointwise positivity, expose the quantitative intermediate proof.
2. Convert a failing interval to an arc on a grid of mesh $1/N$. Account for two discarded observations and rounding in the count, at total constant cost. Use a fixed arc per test. This permits a separate boundary calculation for each of polynomially many arcs. Avoid a union bound over an exponential family of adaptive boxes.
3. Reconstruct the positive triangular-hat refinement of GF-707 with polynomial terminal resolution. Prune impossible nodes and stop expensive refinements with an explicit error flag. Prove a bound on the sum of resolutions through **each** possible highest occupied time d, of order $\sqrt{Nd}$ with one absolute constant at the chosen tolerance. Show that flagged product-length mass costs $e^{-NI}$ times at most a polynomial. Demand a much smaller relative error for the forcing interval used by B. Prove the tilt and endpoint estimates for infeasible counts, empty and wrapping arcs, inactive coordinates and the unfinished final level.
4. Establish the actual Fourier comparison against the singular law. Track the finite smoothing kernel, its frequency support and leakage, the weight of each product, the cost of coordinates above d, the comparison relative to each product's integral and the sum of all leaf weights. Show the exponent can be chosen once to dominate every d. An additive inverse-polynomial error before summing exponentially many bases is insufficient.
5. Apply the bound up to $e^{(I-\eta)N}$ for each fixed positive η below I. Write the summability and measure-one steps. If it works, extract an explicit finite upper bound, even if conservative, and document dependencies of every constant. Try a sharper bound only after independent checks of the proof.

**Fallback.** If the adaptive comparison fails, isolate the first problematic flag or frequency layer. Attempt a different boundary decomposition with a quantitative budget under the tilted product measure or a rigorous estimate exploiting correlations of the Fourier coefficients of a positive measure. Replacing the original full product by a pointwise majorant with the same diverging absolute coefficient cost is already covered. Prove a new limited result only when the loss is quantified and the comparison with the prior rate is meaningful.

## B · The upper rate via two rows

**First discriminating test.** After dropping observations 0 and 1, is the number of exceptional ordered pairs in a set of M distinct large bases at most M times a polynomial in N, with a fixed separation exponent? Check this even for very unequal bases. If it works only within a dyadic shell, prioritize the natural-order theorem. Do not import an all-moment statement.

1. Fix the star interval of minimizing length $p_*$. Among times 2 through $N-1$ require at least $\lfloor N(p_*+1/2)\rfloor+1$ hits. This forces strict star failure for the original N observations. Write $a_N$ for the exact product-length binomial probability. Prove a uniform lower bound of order $N^{-1/2}e^{-NI}$ for sufficiently large N. Keep the rounding and the loss of two trials explicit.
2. For a chosen polynomial bandwidth K and $0<\xi<\gamma/2$, call a pair good if every nonzero integer frequency pattern with magnitudes at most K, highest time d and times starting at 2 has absolute combined frequency at least $e^{\xi Nd}$. Test the reverse ordering, resonant common powers, one empty row, extreme ratios and pairs with nearly equal bases. Reintroduce time 1 as a control. Count possible smaller partners from the larger base and the top choices only. A bound $M e^{\xi N+o(N)}$ with fixed ξ loses the arbitrarily small slack.
3. On singles and good pairs obtain **summable relative** probability errors for the fixed forcing event and its double occurrence. Carry all common variables, shifts and endpoint bands. One-sided bounds are sufficient if their directions close the variance argument. Preserve $a_N$ itself rather than replacing it by a crude exponential estimate in the leading terms. Keep every choice of accuracy and c independent of slack.
4. For $M\asymp e^{(I+\eta)N}$ count successes. Charge each bad pair by a proved one-row bound and include the diagonal. Seek normalized variance bounded by a summable error plus $\mathrm{poly}(N)/(M a_N)$. Sum the zero-count probabilities before intersecting slacks. An in-probability bound alone is weaker. Check whether the natural-order argument extends to a fixed list by discarding only the finitely many bases below $e^{\gamma N}$ at that N.
5. If the relative two-row comparison stalls, test a direct positive second-moment argument with a fixed interval and one shell, retaining the single-row lower law independently. If a correlation loss remains, quantify the residual gap. No inference of Poisson limits, Gumbel laws or universal fluctuation transfer from controlling two moments.

## C · Try to falsify the theorem and measure the gap

Begin independently with a hostile example and a full hypothesis audit. The most valuable disproof would produce, for arbitrarily large finite c, a law in the specified class whose lower rate is strictly below I on a set of positive mass. A witness beating the known floor by a strict margin already improves the result. A witness at one c only bounds the threshold from below. A counterexample to B needs a distinct upper-rate violation.

For every proposed construction test [GF-711 Theorem 3.2](../notes/phase97/Structural/README.md) before running a search. Write its exact parameter dictionary including early fraction $\kappa$, arc length p, early fraction of hits q, effective depth $u=\kappa(q-p)/(1-p)$, shell exponent λ, and the late cost

~~~math
r=(p+1/2-\kappa q)/(1-\kappa),\qquad
E_{\rm late}=(1-\kappa)D_{\rm KL}(r\Vert p)
~~~

when $p<r\le1$, with zero for $r\le p$ and infinity for $r>1$. Include the reflected deficit case. Test the degree restriction, count lower bound, all-base negative-part control, stage-uniform Fourier estimate and the passage to the limit separately. The ceiling on $(\lambda-E_{\rm late})/\sqrt{u\lambda}$ concerns the specified construction. No general upper bound on c follows. A direct sweep of the same three parameters is redundant.

Try a candidate with a genuine change in hypotheses, such as cancellation between stages that is proved only for the final law, or correlated early and late selection that breaks the previous counting premise. At the first step compute the newly required bound on both low-frequency leakage and high-frequency contributions. Prove positivity, normalization, actual decay at every sufficiently large frequency, protection of earlier exceptional events, and a positive measure limsup set. Check that an alleged singular limit has not gained a uniform square-integrable density. A choice depending on the sampled x must be accounted for. Avoid inferring singular mass or recurrence from isolated finite stages.

If A or B survives, use its explicit coefficient to challenge the proposed counterexample line by line. A contradiction is a priority audit. Otherwise seek a theorem for an enlarged obstruction class or sharpen the finite upper bound within the new approach. Distinguish the sufficient coefficient, infimum of sufficient coefficients, behavior at its endpoint, and the known construction floor. Stop any route which merely optimizes the old relaxed ceiling, assumes independent post-selection or repeats an excluded Wiener estimate.

## D · Beyond four minimum-valuation terms for √7

Read [GF-721](../notes/phase99/TraceClassification/README.md), [GF-728](../notes/phase101/TraceSeven/README.md), [the exact implementation](../notes/phase101/TraceSeven/verify.py) and [the prior challenge record](../reviews/phase101/Challenge.md). Recover the previous four-term result independently before extending it. The prior additional challenge was unavailable. Explicitly audit its elimination before using it in any new theorem.

Over $\mathbb Q(\sqrt7)$, normalize g by the minimum valuation at $\pi=\sqrt7$ and reduce modulo π to nonzero $h\in\mathbb F_7[Y,Y^{-1}]$. Put $A=h(Y)h(Y^{-1})$ and $M_n=[Y^0]A^n$. A nonzero residue at an odd order obstructs the characteristic-zero construction. A zero residue alone is inconclusive. Five terms means exactly five surviving coefficients, permitting arbitrarily many higher-valuation terms. Confirm the treatment of repeated exponents before reduction.

**D1 · Structural test first.** Seek an identity or finite-dimensional criterion for *all* odd moments for any one h. Test the following proposed Cartier-operator reduction. Normalize h to width W. On Laurent polynomials supported in $[-W,W]$ define

~~~math
\mathcal C_7\left(\sum a_jY^j\right)=\sum a_{7j}Y^j,\qquad
L_r(f)=\mathcal C_7(f A^r),\qquad 0\le r<7 .
~~~

Prove the support bound and the exact identity $[Y^0]f A^{7m+r}=[Y^0]L_r(f)A^m$ by Frobenius. Start with 1 and read digits from least significant. Track parity in two separate copies of the vector space since 7 is odd. Test whether the invariant linear span reachable by the seven transitions decides vanishing at every odd order by evaluating the odd component at exponent zero. Prove termination, the treatment of leading zeros and a certificate format. A basis-vector failure needs an actual digit word with nonzero output. Allow direct reconstruction from spanning words. Check this method against independent brute-force moments on small examples and the four-term survivors. Investigate prior constant-term and automaton literature before calling the method new.

**D2 · Uniformity in the gaps.** A dimension bound growing with W gives a decision for one polynomial. The new challenge is a theorem independent of the spacing of five terms. Normalize coefficient patterns using the first moment, scale, reversal and only justified sign symmetries. Work with the four positive gaps. Use relations among equal exponents of powers to partition supports by rank. Before enumeration, prove coverage of boundary faces, lower ranks, positivity and exceptional resonances. Try a symbolic elimination or an invariant over all gaps. Use the D1 test on genuinely isolated candidates. If finite verification is decisive, provide an independent enumerator with a different derivation, exact certificates, rejected corruptions and a statement identifying the infinite part of the proof. Reproduce the prior 66, 30, 8, 0 survivor chain at the specified stages as a regression check, without treating it as a new result.

If an all-odd-zero h survives, first verify the invariant certificate and then test a higher valuation lift. Separate finite-field survival, a characteristic-zero solution, an integer base construction, and an actual discrepancy theorem. If five terms are excluded, identify the obstruction that might generalize. Do not increment support counts mechanically. If gap-uniformity fails, preserve the decision method with its exact dependence, or attempt the remaining lag class $4(2\mathbb Z+1)$ only with a distinct argument. Stop expansion when it amounts to an unbounded scan. No fixed-base claim about √7 follows.

## E · Screen the paused questions

Spend at most one brief pass. Record each decision and return unused time to A–D and F.

- [Binary ln 2](../notes/phase101/LogGrid/README.md). No resumption unless a specific estimate depends on the actual incoming state determined from zero, fails for both independently reset windows, is tested on a single freely chosen rational start at the join, and could improve the CC-90 order after all losses. A bound distinguishing free starts is an intermediate question. No longer prefix measurements or repetition of the prime congruence alone.
- [Scattered bits](../notes/phase97/PrefixGame/README.md). Consider a sharply stated matched-fiber experiment with identical target, horizon, probability law, output allowance and charged access. Include query indices, prior advice and transcript dependence. Proceed beyond a note only if a new proved comparison is immediately available. A separate phase would be needed for a full attack.
- No P versus NP conclusion without a new algorithmic theorem or reduction. Keep initialized primes, Pell scans, Champernowne scans, additional steering-exponent tuning and other unrelated searches paused. Treat the fixed-constant measure theorem as metric mathematics. Point masses at a prescribed classical real do not satisfy the decay hypothesis.

## F · Formalization, challenge and independent replay

Make the most consequential new argument checkable in Lean. Agree the types before implementation and work in parallel with discovery. Inspect the actual Phase 94, 95, 98, 99 and 101 definitions. Preserve earlier theorem meanings. Use the same discrepancy functions, half-open endpoints, first-failure conventions and measure spaces or prove the conversion.

1. **Target end-to-end certification.** Try to close the fixed-coefficient lower law, then the two-sided theorem under its true assumptions. A result accepting a one-row tail bound, a two-row comparison or a uniform small-base input as a hypothesis is a conditional transfer. Expose that hypothesis in every summary. Audit against accidentally reusing a theorem requiring decay for every coefficient.
2. **Prioritize the hardest reusable steps.** A fixed finite budget for the dyadic resolution tree through every prefix, comparison with the zero coefficient of a weighted product, a two-row partner count with d at least two, or the exact variance-to-rate bridge are worthwhile. If the full analytic proof stays on paper, seek a central formal result on an actual unproved link. Avoid filling the replay with trivial restatements. For D, target the Frobenius transition, parity tracking and invariant-subspace certificate verifier or the normalization and reduction lemma.
3. **Independent readback.** Author expected formulas separately from candidate source. Compare the types of entire declarations by definitional equality. Check shared definitions and all assumptions, including the order of c, η, the measure, list and point. Audit standard axioms only, allowing subsets of `propext`, `Classical.choice` and `Quot.sound`. No new axioms, placeholders, unsafe shortcuts, admission tactics or warning suppression. Confirm that the publicly advertised consumer imports and individually kernel-replays every project dependency in its actual closure.
4. **Inherited coverage.** Preserve the Phase 101 command at its own C. Extend the public one-command runner with a versioned consumer or additive implementation on the new branch. Carry forward 53 headlines plus four controls, 56 distinct propositions, 27 definition checks and 29 rejected mutations in 25 groups. The prior 130 module replays are a baseline. Keep the conditional premises of H-24, H-25, H-29 and X-01 visible. Record actual changes, including legitimate shared propositions. Separate the inherited Phase70Cosine warning from all new output.
5. **Mutations.** Include whichever controls apply to the delivered claims. Switch a common c to a slack-dependent c, change liminf to limit, confuse a prefactor with global unit decay, drop strictness, charge overlapping boxes as disjoint, replace a relative error by an absolute one, reinsert time 1 in the separation test, charge bad pairs at the product rate without proof, reverse the Cartier digit order, omit parity or promote a residue-zero witness to characteristic zero. Require meaningful rejection diagnostics. Distinguish a type mismatch, a true counterexample, and a rejected proof strategy.
6. **Finite checks.** Reproduce selected GF-707, GF-711 and GF-728 fixtures from the pinned sources. Use exact integers or certified rational enclosures for every load-bearing calculation. Independent mechanisms must not share the table being checked. Include small worked examples for the owner and scoped failures. Run each decisive checker in isolated `python3 -I -B` and `python3 -I -B -O` modes on Hail. Compare byte-exact outputs, exit status and stderr with the reviewed fixture, including self-tests. Check finite witnesses in both directions. No decimals alone decide strict inequalities or asymptotic statements.

Keep evidence labels distinct across Kernel-verified, Lean-supported paper proof, Paper proof, Finite certificate, Conditional, External input and Open. A paper statement that uses a substantial written bridge stays a paper result regardless of nearby Lean links. Qualified human mathematical review is separate from automated cross-model review and Lean replay.

## G · Integration, verification and reproducibility

The coordinator owns the final integration. Apply the phase-close rules in AGENTS.md. Keep the public tree focused on mathematics and reproduction. Retain physical logs, private manifests, review administration, private inputs and any publication impact note outside Git.

1. Update the dated results and assumptions ledger, challenge reports and actual evidence labels. Register major results once in the correct family, with permanent IDs, groups, quantifiers, narrowly typed relations and an accurate blurb within 280 Unicode characters. Add genuine barriers only with scope, mechanism, witness and exclusion. Keep proved statements separate from open questions and exploratory attempts. Link relevant nonfinite records to benchmarks. Mathematical status changes require a theorem meeting the exact field, base and quantifiers. Report evidence changes separately.
2. Add the Phase 102 record, modules, folders, review and available receipts using project conventions. Do not create dangling references to the future receipt. Preserve earlier receipts and list all 1,032 baseline results in the fingerprint reconciliation, with a reviewed exception list for genuine corrections. Check all existing 385 barrier IDs, the four rosters and relevant external inputs. Refresh the research directions and affected hand-written counts. Leave the centennial retrospective as a historical document. Update the readable README survey only as needed. Respect actual byte and word caps, inspect any changed formulas at rendered widths and avoid editing generated products by hand.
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

4. Follow [review instructions](../review/README.md). Record the actual integration pin in the review ledger, update `review/commits.tsv`, write `review/phases/102.html`, revise affected sections, build the PDF on Hail and check the generated review. Inspect the changed pages, 320px site with and without JavaScript, search, formulas, links and offline reader. Produce two clean byte-identical reader exports. Compare incremental and cumulative reviewer maps. Check root and phase summaries for overclaims and stale status counts.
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

6. Only after success, add `reviews/phase102/Verification.md` alone as receipt R. Check parent C and the single-file diff. Scan the full outgoing history, commit messages, intermediate blobs and receipt for privacy, credentials, paths and unintended files. Check cumulative and incremental differences and integration feasibility against live main without modifying it. Push only `research/phase-102-critical-fourier` at R without force. Confirm the remote identity and immutable anonymous access to C, R, proof files and the receipt. Never publish the dispatch branch separately.
7. A fresh operator uses an unused anonymous public clone detached at C, documented prerequisites and the public command, with no private files or project build products. Record the dependency cache status and compare semantic statements, hypotheses, axioms, definition checks, controls and results with the pre-push run. Store post-push evidence privately and record it as post-push. Report any failure as a reproducibility blocker. Do not backdate the receipt or rewrite a pushed pin. Clean only owned scratch, checking absolute paths and Windows junctions before cleanup.

## H · Cleanup and the owner handover

**Mandatory at the end of each assignment.** Take an initial inventory of worktrees, free storage and owned scratch on Windows and Hail. Maintain an ownership ledger through every wave. Give the coordinator reachable commits or complete verified patches and archive unique evidence privately before retiring a worktree. Every agent retires its own workspace once dependent work is complete. The coordinator cleans up abandoned work after failures or cancellations. Keep only the primary checkout, active work, shared dependencies, essential sources, compact verified receipts and the requested final reader. Respect any earlier unreleased research and manuscript holds.

Inspect the path, repository identity, branch, reachable HEAD, staged, unstaged, ignored and untracked content, nested repositories, jobs, locks, mounts and links before removal. Preserve branch refs. Detach junctions and symlinks link-only. Use `git worktree remove` on finished, verified paths, without force. Safely retire redundant checkout copies, intermediate sites, anonymous replay clones and isolated Hail builds after verification. Never delete a sole copy, another job's work, the primary checkout or a shared cache. Verify the final worktree lists and free space on **both** hosts. Record a finished-tree exception only for exceptionally valuable evidence that cannot be preserved otherwise. Report any safety blocker with precise path, reason, owner and next action. No automatic cleanup jobs. Keep post-push cleanup evidence in the private handover without rewriting C or R.

Deliver a private Phase 102 handover and one offline reader alongside the existing deliveries. Include a short start page, a decision sheet, an assumption and constant ledger, challenge outcomes, exact public proof links, commands, digests, scoped negative results, the post-push comparison and a cleanup receipt. No publication package.

### Final report in this order

1. **Is there a finite sufficient Fourier coefficient at tolerance one half?** Answer separately for the lower rate and full limit, extreme and star, natural order and any stronger scope. State a proved sufficient bound or the first unresolved step, what happens at the known floor and whether optimality is open. Explain the distinction between one fixed c and all c without presuming the reader has seen this brief.
2. **Did the proposed one-row and pair arguments work?** State the precise role of the first two observations, resolution budget, flag estimate, bad-pair count, slack dependence and assumptions. Include the strongest objection that survived and how it changes the conclusion.
3. **What changed for √7 and for classical constants?** State which coefficients, gaps, orders and fields were covered. Separate the finite-field test, any exact construction and any true fixed-base advance. Give the E screen and benchmark dispositions.
4. **What can the owner verify?** Provide the tested public command at exact C, named headline types, conditional and paper gaps, axiom and mutation reports, independent reviewer limitations, public-clone match, summary of tests, omissions, failures and repairs. Give the base, dispatch, S, C and R commits and trees, private and public evidence locations, remaining worktrees, free space and external-action status.
5. Rank at most three next research choices by the missing mathematical input, cheapest discriminating check and stop condition. Finish at handover. No subsequent phase, publication or integration action.
