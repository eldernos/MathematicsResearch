# Phase 89 · Arithmetic rigidity and statistical persistence

[Dispatch](../../docs/phase89-dispatch.md) · [Inventory](Integration/baseline.json) · [Prior receipt](../../reviews/phase88/Verification.md)

**A long balanced prefix can precede total loss of balance.** Even requiring one computable orbit and a uniform approximation bound at every quality does not force a positive density of changes. A finite certificate has lasting force when an independent rule controls the future. This phase gives an arithmetic example and a formal one.

## The boundary between observation and proof

- [Delayed changes](Transitions/README.md) distinguish the first inserted digit from the onset of a macroscopic bias. An index automaton can hide a delay exponential in its state budget. A differential equation with its initial data fixed at an ordinary point can identify its analytic solution, but knowing a short digit history is a weaker input. [Analytic rules and carries](Analytic/README.md).
- [The sparse orbit](Sparse/README.md) works simultaneously for integer d ≥ 2, D ≥ 1 and v ≥ 1024d(1 + log₂D). At distance at most 2 raised to −v/d from an integer for D·2ᵛx, the log of v is bounded by a constant times d² log²(2d). The [independent derivation](../../reviews/phase89/B-blind.md) gives constant 2²⁷, sharpening the sufficient 2⁴⁰ recorded in GF-632. Binary ones, changes and interior visits have order G = (log N)³ᐟ² / log log N. The scaled discrepancy deficit has order G log N. The exceptional logarithmic mass has order d² log² d for each fixed multiplier.
- [Periodic backgrounds](Sparse/Backgrounds.md) preserve the same constant and onset. One computable normal number has a sparse companion agreeing through any chosen cut. One other computable orbit realizes every stationary binary law subsequentially. This is a stronger restriction than ruling out an improvement at a single quality. Arbitrary specified prefixes may require a later onset.
- [Sharp word envelopes and propagation](Persistence/README.md) distinguish measuring powers of two from controlling every later cutoff. A checked cost of deterioration can preserve a margin. Contraction with vanishing error gives convergence. The [binary recurrence](Certificates/Lean.md) checks an actual window and propagates it by a proved identity. The [discrepancy calculation](Persistence/Profile.md) is a separate paper argument. The upper limit after scaling by log₂ N is two thirds for both interval conventions. The [corrected sign proof and deadlines](../../reviews/phase89/CH-final.md) passed a fresh reconstruction. A histogram distinguishes histories followed by the same successor rule. For the true concatenation its rule alone also suffices.
- [Actual numbers](Applications/README.md) and [future deadlines](Applications/Deadlines.md) give an explicit scaled deficit for every cutoff from 40. They retain an additive contribution from the certified prefix. The guaranteed fraction still goes to zero. Neither positive lower transition density nor a fixed discrepancy margin has been proved for these seven binary orbits.
- [Signed history](History/README.md) reduces the Taylor denominator allowance and excludes a mixed-quality tuple without changing the order. The [comparison across bases](CrossBase/README.md) constructs synchronized binary and ternary blocks near the separation threshold. It does not produce simultaneous all-prefix collapse. The logarithm consequence using the unrefereed restricted-approximation theorem remains conditional.
- [Natural reciprocal primes](Natural/README.md) require proving that each fixed divisor fails arbitrarily late on true slots. Irrationality is open. [Guarded rational images](Guarded/README.md) have effective exponent two on a new history. The [original class](Guarded/Fixed.md) retains a single possible obstruction at each height. [All joint powers](Joint/README.md) are verified in Lean for another terminating selector. No equality of those streams is assumed.

## An actual finite comparison

The certified first 64 binary places of e contain 32 ones and 41 changes. Keep them unchanged. The next 32 digits below are exact finite values. The two alternative rows continue by the explicit rules in [Applications](Applications/README.md#same-observed-prefix-opposite-futures).

| Continuation | Next 32 fractional digits | Eventual behavior |
| --- | --- | --- |
| Actual e | 10111111011100010101100010000000 | Binary frequencies open |
| Alternating | 01010101010101010101010101010101 | Change density one |
| Sparse | 01010001000000010000000000000001 | Change density zero |

Both models pass GF-464 for s ≥ 0 and GF-469 for s ≥ 1 except s = 5. They do not satisfy the defining factorial rule. The [separate all-quality continuation](../../reviews/phase89/EFH.md) strengthens the sparse comparison. The [finite certificates](Certificates/README.md) distinguish digit lookahead and actual arithmetic.

## All result records

- [CC-94](../../docs/results.md#cc-94) · The first forty binary shifts give a permanent contribution to the discrepancy estimate for π, e, ln 2, ln 3, arctan(1/2), √2 and the golden ratio. The contribution alone shrinks as a fraction of the later sample.
- [CC-95](../../docs/results.md#cc-95) · Every certified initial deficit can be augmented by separated later changes. The arithmetic gives numerical deadlines for all seven constants while leaving open whether a positive fraction of digits change.
- [CC-96](../../docs/results.md#cc-96) · The first 64 binary digits of e allow two continuations meeting the tested change windows. One changes almost everywhere in the limit and the other has change density zero.
- [CC-97](../../docs/results.md#cc-97) · One determinant handles a mixture of stronger and weaker accuracies for ln 2 and π. A smaller allowance for Taylor denominators still leaves the same order of digit-change guarantees.
- [GF-630](../../docs/results.md#gf-630) · The same long prefix can precede a gradual loss of balance, rapidly growing gaps or repeated changes of regime. For finite automata the number of states bounds how late two rules first disagree.
- [GF-631](../../docs/results.md#gf-631) · Two nearby words that differ only at their central digit obstruct a single exceptionally accurate starting approximation. Lean checks the comparison and its distance contradiction.
- [GF-632](../../docs/results.md#gf-632) · One computable irrational meets the numerical exclusion at all qualities and still has change density zero with discrepancy tending to one. The exceptional logarithmic lengths attain the predicted order.
- [GF-633](../../docs/results.md#gf-633) · A computable binary normal number has arbitrarily long prefixes that can also begin a sparse irrational. The two obey exactly the same approximation restriction, including its starting point.
- [GF-634](../../docs/results.md#gf-634) · One binary expansion obeys the uniform approximation restriction while every stationary word distribution occurs as a subsequential limit. Its discrepancy has every value between zero and one as a limit point.
- [GF-635](../../docs/results.md#gf-635) · The suffix of a measured prefix determines the exact smallest and largest counts a later block can contribute. A finite word graph accounts for overlapping copies.
- [GF-636](../../docs/results.md#gf-636) · A checked range and a summable bound on later deterioration can give a permanent margin. A contraction with vanishing error also controls the cutoffs between successive doublings.
- [GF-637](../../docs/results.md#gf-637) · After the binary expansion of 42, every prefix in the concatenation of positive binary integers has more ones than zeros, including cutoffs inside an integer. Lean verifies the recurrence and its initialization.
- [GF-638](../../docs/results.md#gf-638) · Counting residues within the integers gives an explicit contraction for Champernowne concatenation in its defining base. It covers starts inside a number and words crossing a carry.
- [GF-639](../../docs/results.md#gf-639) · For binary Champernowne, multiplying either star or extreme interval discrepancy by the base-two logarithm of the sample size gives upper limit two thirds. The leading term is smaller inside each width.
- [GF-640](../../docs/results.md#gf-640) · An initial word histogram plus exact succession of later binary integers can certify discrepancy below 1/94 at every subsequent cutoff. Without a condition on the earlier digits the same tail can start far above that threshold.
- [GF-641](../../docs/results.md#gf-641) · At an ordinary point an equation and a finite list of initial derivatives can fix the full Taylor series. Varying those data can still encode a long digit history and allow a permanently different tail.
- [GF-642](../../docs/results.md#gf-642) · Every open prefix interval admits a computable irrational with simultaneous long zero blocks in bases two and three. Their lengths can approach the starting indices from below.
- [GF-643](../../docs/results.md#gf-643) · Under a fixed denominator restriction, two adjacent passing tests must give the same rational even when the decimal length of the prime changes. The missing step is to force later failures on the actual ordered sum.
- [GF-644](../../docs/results.md#gf-644) · Exact interval calculations certify finite binary and decimal word counts. The checks reject modified digits and bounds that leave the final overlapping starts undecided.
- [LS-78](../../docs/results.md#ls-78) · One computable sum has jointly uniform powers through every fixed degree in every integer base. Simultaneous words may have unequal lengths, and the same selection works for all degrees.
- [LS-79](../../docs/results.md#ls-79) · A rational polynomial evaluated at this selected sum is normal in every integer base exactly when it is nonconstant. Lean also proves transcendence of the selected sum.
- [LS-80](../../docs/results.md#ls-80) · One computed sum has jointly normal powers and every nonconstant rational function of it has irrationality exponent two. Each function and error tolerance have a computable denominator threshold.
- [LS-81](../../docs/results.md#ls-81) · At each height a short computed prefix of the original first class leaves at most one reduced fraction that could obstruct the desired escape. Ruling it out at all heights remains open.

## Evidence and release scope

[Integration and replay](Integration/README.md) · [Literature](../../reviews/phase89/Literature.md) · [Public editions](../../reviews/phase89/Publication.md) · [Review order](../../reviews/phase89/MergeReadiness.md)

## Questions to test next

1. Can a signed estimate force a positive ordinary density of changes for ln 2? Test the same estimate on the periodic backgrounds. Stop at any step invariant under those substitutions.
2. What is the lower end of the scaled binary Champernowne interval? Use the continuous profile to bound extrema over dyadic rectangles, with summable tail estimates. Stop if candidate separations vanish within the tail errors.
3. For each fixed denominator cap, can the genuine prime history be shown to fail arbitrarily late? First test an estimate on adjacent true residues. Stop if discarding the final pair preserves the argument.

## Change history

- **Registry review.** The local obstruction concerns the difference of two shifted products. Clarified the distance statement, the dyadic scales, the existence quantifier, the error budget and the selector definition. The machine-checked statements are unchanged.

- **Integration at 35aaa734.** Strict generation accepted 942 summaries with no unapproved change to the 919 earlier records. The first checks exposed an out-of-order pair of quantifiers, now canonical. All 14 finite checkers, including the independent signed grid calculation, matched their fixtures on Linux. The [last review](../../reviews/phase89/AB-final.md) accepts the sparse and delayed-transition repairs. The [external-input audit](../../reviews/phase89/ExternalInputs.md) records the outstanding published-clause comparison. No prior release was changed.

- **Correction at 00a9c73e.** Both the [first review](../../reviews/phase89/Profile.md) and [second review](../../reviews/phase89/Sharp.md) found the proposed pointwise sign of B false. The [corrected proof](Persistence/Profile.md) telescopes a bound on the combined cost. GF-564 had already given the profile and completed-width values. The binary sign and sharp limsup require the extra argument. The finite seed matters for arbitrary earlier histories followed by the same succession rule. It does not improve the established error term for the original expansion.
- **Arithmetic and formal checks.** [Signed slots](Natural/README.md) and [mixed qualities](History/README.md) passed the [independent reconstruction](../../reviews/phase89/DI1.md). The [new guarded selector](Guarded/README.md) passed [review](../../reviews/phase89/I2.md). The [formal audit](../../reviews/phase89/GI3.md) confirms the power tuple and the distinct binary recurrence. The combined build at 93ec81ed verified all twelve modules. Earlier [partial audit](../../reviews/phase89/I3.md) and [initialization review](../../reviews/phase89/CG.md) are retained at their own pins.

- **Independent verdicts.** The [blind construction check](../../reviews/phase89/B-blind.md) and [full challenge](../../reviews/phase89/B-challenge.md) confirm that one orbit saturates every large quality. The [periodic backgrounds](Sparse/Backgrounds.md) support normal, sparse and universally oscillating examples under identical numerical exclusions. The endpoint and cutoff repairs are included. The [interval review](../../reviews/phase89/CG.md) shows why 1/9 alone does not demonstrate a benefit from the seed. The [signed-history audit](../../reviews/phase89/DI1.md) separates the new determinant savings and exact slot test from the remaining open questions.
- **Integration.** The Phase 88 receipt entered main by merge c4cac311 with its tree unchanged. The Phase 89 base remains the original dispatch on the receipt. The first integrated Lean run uses 93ec81ed. The [transition review](../../reviews/phase89/A.md) caught the earliest distance-two exception.

- **Opening, 23 December.** The clean tree 045d59237d26884a4271377d211244062034fa08 at 44e76ecf6e7057de095171fda54229e70e298da3 descends directly from receipt 75c0243a, lock dee9ec83 and snapshot 476f2277. Main 3e93272f matched the tree at common ancestor 3224ea6d. Draft 28 covered draft 27. Opening inventory had 715 worktrees and 21 tags. The full-history Linux baseline had Lean 4.36.0, Python 3.14.4, Node 24.22.1 and pdfTeX 1.40.29. Strict checks found 919 results, 673 Markdown files and the same eight warnings as before.
- **Control replay.** The supplied note, checker and fixture matched their dispatch hashes. The isolated ordinary and optimized runs both returned the expected SHA-256 330e56abde9a710620acfafd011a74888dad1ae7d6f64fa934fceb49d33b1a8d. The orbit inequalities require proof beyond these samples.

Cross-model review is not independent human peer review. Finite checks verify only their inputs.
