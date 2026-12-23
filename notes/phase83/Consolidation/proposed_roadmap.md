# Proposed research roadmap for Phases 84–89

*Proposal from the second programme review · 21 December 2026 · Drafted at `35d810c3913df5d945d4c54dfc4d6655a5b9c95a` by Phase 83 Package H for Wave 4 integration. Nothing here is launched. The coordinator pins the Phase 83 close commit as the starting point, assigns permanent identifiers to the Phase 83 claims cited here by package tag, and decides which parts enter the second review, `docs/research-directions.md` and a dated successor to `docs/research-roadmap.md`. Links are relative to `notes/phase83/Consolidation/` and need rebasing when the text moves to `docs/`. All proposed claims below are Open unless a result or external source is cited for that precise claim. Cross-model review is not independent human peer review.*

[Second review proposal](README.md) · [Track decisions](README.md#3-decision-table-for-every-track) · [Ranked agenda](README.md#4-phase-84-prioritized-agenda) · [Phase 78–83 roadmap](../../../docs/research-roadmap.md) · [Standing objectives](../../../docs/research-objectives.md)

**What did six phases of representation change buy?** From Phase 78 to Phase 83 the project learned a great deal about numbers it selects. One partition of the odd terms of ln 2 makes every post-selected nonconstant rational, analytic or real-algebraic expression of its class sums absolutely normal. The fields those sums generate have dimension zero, and one class sum factors every prescribed classical target into a jointly normal pair. Over the same six phases no status of the 50 benchmark constants or 27 families changed. The intrinsic lines produced explicit onsets, sharp reductions and proved limitations of methods. The next programme should spend its effort where a single named lemma separates the project from a statement about a fixed arithmetic object. It should consolidate where only refinements remain.

## Decisions after the second review

- **Keep the recurrence route paused.** GF-592 and BA-312 stand. Reopen only on an unconditional, arbitrarily late success for one sign or coordinate on a genuine orbit, coming from new arithmetic of the initialized numerators.
- **Stop extending the partition field.** Rational, analytic and real-algebraic closures, the *F*(*C*) coefficients under (S), the nonlinear conclusions under (S′) and the common classical factor are proved at paper level. Ambient precedents (Kuba; Mycielski, in the formulation of Hirschfeldt–Jockusch–Schupp) already give a bare field of absolutely normal irrationals. Further closures add length without reach. Write up, link and wait for referees. The exception is effectivity, which has no ambient counterpart.
- **Make one Stoneham lemma the lead question.** For the actual initialized α<sub>2,3</sub>, Phase 83 reduced positive outer-defect density to a single modular exclusion for one seed. This is the programme's best-posed statement about a fixed classical-looking number.
- **Give the prime-pool line one more phase, under a stop rule.** The remaining lemma is a short dyadic-orbit revisit bound. If one phase yields neither the lemma nor a counterexample, pause it as Track 1 was paused.
- **Formalize the missing hypothesis, not more corollaries.** The main log-series chain is conditional in Lean on `hmean`. Discharging it for the concrete law is worth more than new formal corollaries.
- **Pause, retire and monitor explicitly.** Pause natural prime order, the 3-adic growth lemma for π/*e* and the Stoneham-product plateau. Retire the modular BF-13/BF-14 line from the active plan. Monitor the Lambert sources at each close without automation.

## Track decisions

| Track | Decision | First missing lemma or reopening test |
| --- | --- | --- |
| 1 · Recurrence wall (GF-592, BA-312) | Pause | New initialized arithmetic giving an unconditional late success |
| 2a · Selection core | Continue | All-thin log* law controlling 0/1 patterns oscillating on the residual subsequence |
| 2b · Partition fields and extensions (Phase 83 A–E) | Consolidate | Referee or priority result changing the novelty assessment; computable partition; joint (S)/(S′) envelope with B and C re-proved |
| 2c · Effectivity | Continue | Effective shell failure bound and computable block choice over ℚ(ln 2) |
| 3 · Ternary Stoneham (EOP-01) | Continue (lead) | *v*<sub>*</sub> ∉ 𝓛<sub>k</sub> ∩ 𝓛<sub>k+1</sub> at caps ⌊*L*<sub>i</sub>/64⌋ for all large *k* |
| 3′ · Stoneham product BC-50 | Pause | Reduction of the 4/11 zero-slack question to the sign of one finitely computable quantity |
| 4 · Lambert dependency and rates | Consolidate (conditional) | Escalate on a new Ringer version, publication or refutation, or on an effective pushed-score estimate for the actual orbit |
| 5a · Joint tails and coverage | Consolidate | A new tuple whose horizon needs a linear-form bound beyond the norm argument |
| 5b · Prime pools, random orders | Continue one phase | Short dyadic-orbit revisit bound |
| 5b′ · Natural prime order | Pause | A deterministic estimate on the true prime offsets |
| 5c · Algebraic bases and Liouville exponents | Consolidate (optional small target) | Eventual quartic gap estimate for *n*<sub>k</sub> = *c*·*k*! |
| 5d · π/*e* and 3-adic branches | Pause | A 3-adic measure for one actual root, or a separate matched-Padé denominator theorem |
| 5e · Classical dossiers | Consolidate | A refereed effective measure with finite exponent for *e*<sup>π</sup> or 2<sup>√2</sup> |
| 5f · Modular BF-13/BF-14, BC-29 | Retire | A transfer lemma for coefficient supports of width *N*√(log *N*) |
| 6 · Formalization | Continue (refocused) | `hmean` for the concrete LS-29 law |
| 7 · Outside review and release | Consolidate (author-gated) | A referee objection pauses the affected track |

## Sequence and decisions

As before, the first question in each row has priority. A paired study proceeds independently unless it names an earlier input. At each close carry forward a proved statement, a counterexample, an explicit conditional implication or a registered limitation. A failed attempt alone leaves the question Open.

| Phase | Primary question | Paired study | Decision at close |
| --- | --- | --- | --- |
| 84 | Prove or obstruct the two-level Stoneham exclusion. Test one all-thin log* law against the residual-oscillation adversary. | Discharge or precisely bound `hmean` in Lean. Attempt a computable partition for the linear LS-29 conclusions. Run one phase on the prime-pool revisit bound. | Which of the four leads produced a theorem, a counterexample or a registered reduction? Apply the prime-pool stop rule. |
| 85 | Continue whichever of Stoneham and all-thin reached a written reduction. If the Stoneham exclusion is proved, aim it at the middle-pair estimate. | Continue the effectivity line if Phase 84 gave the linear case. Formal follow-up on the LS-30 independence assembly. | Has any lead produced a statement about a fixed arithmetic object? |
| 86 | Reassess against referee and priority feedback, if any has arrived. | Optional: the quartic gap estimate; refresh the dossiers if new sources are published. | Interim audit of the four objectives and the benchmark suite. |
| 87–88 | Set at the Phase 86 audit | — | — |
| 89 | Third programme review and next agenda | Benchmark and objectives audit | Restart, consolidate or retire each track under its stop rule |

## Phase 84 starting work

### 1. The initialized ternary Stoneham seed

Use the [Phase 83 F1 note](../Joint/README.md#4-recovering-an-initialized-stoneham-numerator-from-light-blocks). Take α<sub>2,3</sub> = Σ<sub>i≥1</sub> 1/(3<sup>i</sup>*Q*<sub>i</sub>) with *Q*<sub>i</sub> = 2<sup>3<sup>i</sup></sup>, the GF-606 cuts and the exact numerator recursion *A*<sub>1</sub> = 1, *A*<sub>i+1</sub> = 1 + 3*Q*<sub>i</sub>²*A*<sub>i</sub>. A short balanced ternary word inverts to at most one antecedent on its grid, and the low-weight exceptional fraction on the last-update grid is *O*(3<sup>−*L*<sub>k</sub>/8</sup>). The first missing lemma is the two-level exclusion, for all sufficiently large *k*,

```math
v_* \notin \mathcal L_k \cap \mathcal L_{k+1}, \qquad C_i = \lfloor L_i/64 \rfloor ,
```

or the weaker form that forces at least one full section weight above its cap for the prescribed survivor. Either would give positive outer-defect lower density with gap two in the GF-606 weight criterion.

Write down the hostile controls first. Shifted starts and clipped prefixes already fail (BA-322, BA-327). Free-antecedent rarity does not exclude one fixed seed. Relaxing the caps to 22 and 71 keeps *v*<sub>*</sub> = 24 in the intersection. The centered carry need not equal a carry in ordinary ternary concatenation.

**Stop after Phase 84** with one of three outcomes: a proof; an explicit integer sequence obeying the same recurrences and transition carries that lies in every intersection, registered as a limitation of the two-level test; or a written reduction to a *new* named modular inequality (not merely a restatement of Phase 83 F1's inverse-test inequalities), after which the item pauses. Testing further starts beyond *k* = 6 does not count as progress.

### 2. One all-thin partition for every proper union

Use the odd terms 2/(*m*·3<sup>*m*</sup>) of ln 2, with translations fixed before the partition and every class of size at most max(1, log* *X*) through *X*. LS-16 and LS-19 give thin classes with finite forms and stabilizing patterns. LS-29 serves every proper union, but its block law has the floor Ω(*X*/ln *X*) (BA-320), so a new law is needed. Test it first against a 0/1 pattern alternating on the LS-19 residual subsequence, then against a family selected after the partition. Keep BA-311 in view: size-only arguments cannot refute thin normal partitions at density zero.

**Stop after Phase 84** with a theorem, an adversary for a stated gap regime registered as a barrier, or a proof that every law of a named class costs at least the B-law floor.

### 3. Formalize `hmean`

`ae_tendsto_prefix_avg_of_azuma` in `Phase83ShellAssembly` passes from shells to all prefixes conditional on `hmean`. That hypothesis bounds the sum, over the actual shell length, of the norms of conditional means at the base index. For the concrete product of uniform block-permutation laws, prove the pointwise comparison ‖E[*Z*<sub>n</sub> | 𝒢<sub>l(n)</sub>]‖ ≤ |*M*<sub>n</sub>(−1)| and the eventual shell-sum bound. Respect the G3a findings: no zero padding past the shell, hypotheses quantified eventually, and no conflict with `Schedule.K_pos` at *r* = 0, 1.

**Stop after Phase 84** with a kernel-verified `hmean` for one test function at α = 1, or with a precise list of the missing Mathlib constructions recorded in the formal companion. No new axioms, placeholders or weakened tests.

### 4. A computable partition

A1(e) shows that for the field of all computable reals no computable partition lies in the event, and BA-325 shows that almost-sure algebraic independence over such fields is not effective. So fix *F* = ℚ(ln 2) and aim only at normality. The first missing lemma is an effective shell failure bound: a computable schedule and a computable choice of block permutations meeting every test in a computable enumeration of the countable list, with a computable modulus for every prefix bound. The formal `summable_shellFailureBound` is the starting point. LS-26's diagonal compact background is the control.

**Stop after Phase 84** with a computable partition for the linear LS-29 conclusions in one base, or with a proof that LS-31's descent needs a non-effective choice for some prescribed countable list.

### 5. Prime pools, one phase only

Using the coupled correlation factorization and the (2κ − 1)-shift escape of [Phase 83 F2](../Primes/README.md#6-first-missing-lemma), try to improve the escape average to *O*<sub>h</sub>(*k*<sup>−3</sup>) for 1 ≤ *h* ≤ 8, lags below *k*³ and macroscopic intra-class lengths. Use either a multi-block revisit bound on the CRT torus or full-permanent anti-concentration on eventually large pools. Do not rely on single-pair or terminal-slot averaging, which the simultaneous CRT obstruction defeats. Keep typical permutations, natural order and the Copeland–Erdős decimal separate.

**Stop after Phase 84.** Without the lemma or a counterexample, register the reduction and pause the track.

## Paused and retired tracks

| Track | Reopening test |
| --- | --- |
| Recurrence wall (GF-592, BA-312) | An unconditional, arbitrarily late success for one sign or coordinate on a genuine Pell or Padé orbit, from new initialized arithmetic |
| Natural prime order | A deterministic estimate on the true prime offsets of the Phase 83 F2 kind, or a published short-interval equidistribution theorem for 2<sup>*n*</sup>/*p* over primes in dyadic shells |
| π/*e* 3-adic branches (GF-599, GF-604, GF-609) | A 3-adic transcendence or approximation measure for one of the four actual roots, or a separate matched-Padé denominator theorem. Transcendence of π/*e* now follows qualitatively from an external kernel-checked theorem and gives no measure. |
| Stoneham product BC-50 | A reduction of the 4/11 zero-slack plateau question to the sign of one explicit, finitely computable quantity |
| Modular BF-13/BF-14 and BC-29 (retired) | A transfer lemma for coefficient supports of radix width *N*√(log *N*), or an external theorem on *K*<sub>2</sub> membership |

## Continuing commitments

**Consolidation.** Register the Phase 83 claims with the scopes and limitation components listed in the [second review proposal](README.md#14-proposed-phase-83-registrations-by-package-tag). Carry the combined theorem's caveat everywhere it is quoted: the field is fixed before the draw, and post-selected parameters such as *c* = ln 2/*z* destroy any common event. Correct the stale roadmap sentence about *e*<sup>π</sup>, 2<sup>√2</sup>, Γ(1/4) and Γ(1/3), the inward rounding of μ(π), and the BC-10/BC-09 slip in the real-closure note.

**Sources.** Apply the register actions from Phase 83 F4: split the two OpenAI claims, add family 382 with its verification receipt, record the Bugeaud and Borwein–Bradley publications after comparing the cited clauses, and pin Arndt v3. Run `check_external_inputs.py --online` once at each phase close. Reassess dependent results immediately if Ringer, Ding–Li–Zhang or the OpenAI gap manuscript changes.

**Review and release.** The revised sequel and the guide stay on the local lineage. Independent human refereeing and MathSciNet/zbMATH priority searches remain the gating items, and agents cannot supply them. A substantive referee objection takes precedence over new work on the affected track.

**Benchmarks.** Keep the 50-constant roster fixed. Change a status only when a registered result or a named published theorem establishes it, never from finite computations, conditional theorems, heuristics or cross-model review.

## What would change this plan

A proof of the two-level Stoneham exclusion would justify a two-phase programme aimed at the middle pair and at ternary normality of α<sub>2,3</sub>. A counterexample to it would make the gap-two weight criterion a registered limitation and move the lead to the all-thin question. An accepted referee objection to LS-29–LS-31 would put repair and formalization first. A publication or refutation of Ringer's Theorem 3.6 would make the Lambert track urgent. None of these outcomes is predicted. Each track is arranged to end in a theorem or a registered limitation.
