# Phase 95 H review — order-free indices, scheduling and Laurent support

**ACCEPT WITH MINOR NOTES · 0 blockers · 0 major · 7 minor.** The Lean statements are proved as written. The lower law needs the stated Fourier decay. The two-sided law additionally needs injectivity and a uniform single-base test. The schedulers take total streams as input. The Laurent results classify supports and transfer a supplied failure of normality. Each module passed independent kernel replay separately. The combined replay command crashed on this checkout.

I reviewed Gemini Carbon's package at `76318f3fff7288ec39db2912a8f20fdc846be6f6` as a fresh OpenAI cross-family reviewer. This was an informed challenge against [dispatch §H](../../docs/phase95-dispatch.md#h--reusable-lean-verification), [Index](../../notes/phase95/Index/README.md), [Order](../../notes/phase95/Order/README.md) and [Hidden](../../notes/phase95/Hidden/README.md). I compared the definitions, theorem hypotheses, proofs and controls in [O](../../NormalityChecker/Phase95OrderIndex.lean) and [S](../../NormalityChecker/Phase95Scheduler.lean) with the [formal inventory](../../notes/phase95/Formal/README.md) and [replay receipt](../../notes/phase95/Formal/Replay.md). Line references below use that revision. Lean kernel checking and cross-model review are not independent human peer review.

## Minor findings and resolution tests

1. **Replay reliability, Replay.md reproduction commands.** The two-target invocation below exited 139 on Hail, including with the documented two threads. A debugger located SIGSEGV in `lean_name_eq` under `Lean.findOLean` during import lookup. I saw no kernel rejection and did not establish the cause. Document separate invocations and require exit zero from each. Both passed on the same artifacts here. The printed replay banners alone cannot establish success.
2. **B1 preconditions, Formal/README.md lines 53 and 233, S:50–53, 1124–1131, 1183–1193.** Restore `j ≥ 2`, `1 ≤ N ≤ 2^j` and especially `ε < 1 − 1/N − 1/j` in the stage summary. Take all hits equal to 2, *x* = 1/2, *j* = 2, *N* = 1 and ε = 1/2. All positive times at the hit are zero, yet every base passes at equality and the index is infinite. The integer test is equivalent to beating the lower bound and only sufficient for actual failure. At the 19/24 control, ε = 1/2 misses the strict test but 5/8 still exceeds ε.
3. **Scope of A1, Formal/README.md lines 19, 50, 152–155.** Keep the full hypothesis list beside the results. The lower budget has `0 < λ < I(ε)`. The upper Borel–Cantelli argument uses the taper, Fourier decay for every positive constant and injectivity. The deterministic count uses the sum and leakage assumptions, nonempty *B* for existence and nonnegative leakage for the stated multiplicity implication. Test the summary against O:2049–2057, 2380–2405 and 2981–3003. Index §3 uses a binomial mode bound without Stirling.
4. **GF-676 attribution, Formal/README.md line 62.** The literal path `notes/phase94/Smooth/README.md` is absent. Link [Typicality](../../notes/phase94/Typicality/README.md) and its [selection proof](../../notes/phase94/Typicality/Selection.md). Specify base **three** for the prescribed scalar failures. S:1734 accepts any base at least two where the failure is supplied. Check against Hidden's realization paragraph.
5. **Oriented counting and width, O:25–38, 1148–1159 and Formal/README.md line 4.** Each unordered off-diagonal near pair occurs once in the smaller-partner sum. Doubling gives both orders. For *B* = {8,16} at `(s,r,K,H) = (2,3,1,6)` the sum is 3 and the ordered count is 4. The identity in Lean is correct. Avoid suggesting that 16*K* is optimal for oriented pairs. There *c* ≥ 6 already gives 8*Kc*/(*c* − 1) ≤ 48*K*/5. The standalone ratio lemma allows *c* = 2.
6. **Declaration references, O:60 and S:30–31.** Replace `measure_retainedUpperSum_lt_half_mean_le` by the final conjunct of `normalized_variance_retainedUpperSum_le`. Both `singleDeadlines_eq_sup` and `singleDeadlines_le_running_max` refer to conjuncts of `singleDeadlines_eq_sup_and_running_max`. Check these names against the inventory or Lean's `#check`.
7. **Truncated tables, Formal/README.md lines 107–108, 117, 120–121, 123–125, 148–149 and 191.** A local MarkdownIt table render lost text at unescaped vertical bars inside code spans in all 11 rows. For example the width cell ends at the opening backtick and *j*. Escape the bars or use `abs` and `card`, then check all three rendered cells for each row.

## Mathematical audit

### A1 — passed for the stated propositions

* **Indices and retention, O:82–444.** The infima run over positive positions with strict failure. Persistence holds the base fixed and allows any later length. Testing a zero-length prefix is vacuous. The empty failure set gives ⊤ and subtracting one leaves ⊤. The first failure at 1 leaves zero passes. The inequalities form two chains from persistent extreme to instantaneous star, with no comparison of the middle terms required. Natural order shifts the first bad base and passing range by one. The control separates prefix length 1, index 2, base 3 and maximum 100. Distinctness is needed only on the prefix for retention. At most max(0, ⌊M/2⌋ − 2) bases are discarded, also covering *M* below 4.
* **Geometry, O:447–1082.** The box uses signed integer rows and actual exponents *s* through *s* + *r* − 1. One nonzero row has magnitude at least *H*^*s* by its lowest occupied place. Two nonzero rows require strict residual below *H*^(*s* − 1). With *b* ≥ *c* ≥ *H* ≥ 4*K* + 2 and *s*, *K* positive, the geometric tails cost at most *K*/(*c* − 1) times the sum of the leading powers. The residual costs at most 1/(2*c*) times that sum. Thus equal leading signs are impossible. With θ = 2*K*/(*c* − 1) < 1/2 the relative excess over the smaller leading magnitude is at most 2θ/(1 − θ) ≤ 4θ. Applying the power-difference inequality at the smaller of *z* and *c* gives the claimed width for either sign of *z* − *c*. The positive center solves the required power identity. The lower integer enclosure clips at zero before exponentiation.
* **Finite counts and controls, O:1083–1465.** Fixing the two offsets and magnitudes leaves diameter at most 32*K*/*j* with *j* ≥ 1. The union over *r*²*K*² fibers counts bases without multiplying by tail choices. For *r* = 0 there is no nonzero row. The diagonal identity separately requires positive *r*, *K*, *H* and works for empty *B*. Symmetry and the diagonal correction give (8), with *s* + *r* ≤ *N*. In reverse, the signed digits remain distinct modulo successive powers of ten and the geometric tail leaves the base above 10 even at *j* = 2 (90, 100, 110). Each cancels the single first power. At *j* = 10 the count is 3⁹ = 19,683 > 65 × 11² = 7,865. The witnesses distinguish shared powers, residual 35 < 36 with no exact cancellation, a residual equal to 10 at cutoff 10 and cancellation at time zero. The boundary claim concerns that witness.
* **Moments, O:1470–2085.** For a probability measure, expansion removes exactly the zero-zero term. The one-row estimate and the far predicate put every remaining frequency at or beyond the cutoff, including equality. Reality permits taking real products. Both coefficient bounds, *A*₁*T* ≤ *E* and *A*₁²*T* ≤ *E*, are explicit. Product error plus two marginal errors costs 3*E*. Near products are bounded by one factor so covariance is at most 5*a*/4 when *E* ≤ *a*/4. With *m* and *a* positive, mean ≥ 3*ma*/4 and variance ≤ (5/2)*C*ₖ*mN*²*a* + 3*Em*² give exactly (9). The event below *ma*/2 has relative deviation at least 1/3, giving the factor 9. If *F* counts failures, the deterministic inequality *ma*/2 ≤ *F* + *mL* gives *F* ≥ *ma*/3 for 0 ≤ *L* ≤ *a*/6.
* **Limits, O:2087–3115.** The lower proof uses the Phase 94 natural-order lower law through the numerical cutoff and a summable single-block union bound above it. Exponent slack absorbs rounding. Nested prefixes give persistence without monotonicity of discrepancy. A repeating list can have infinite index eventually, allowed by `scaledLogRange`. The full-measure Borel set is for each fixed law and list, simultaneously over real tolerances in (0,1). No common onset over lists follows.
* **Conditional upper input, O:2578–2597, 2653–2673, 2981–2992.** For every rational triple with 0 < *r* < 1 and *I*(*r*) < *q′* < *q*, the cut fraction, degree and threshold precede *N*. One coefficient array per sufficiently large *N* works for all bases above the degree and all real inputs. The assumptions concern real values in [0,1], coefficient mass, exponentially small leakage on passage and the constant coefficient. They mention no pair, list, measure, variance or trial index. Index §3 supplies a plausible direct instantiation by the tapered success-pattern expansion, auxiliary binomial tail and mode estimate. That construction remains a paper proof. The Lean transfer derives the pair bounds, summability with positive gaps *q* − *q′* and 4*q* − 2*q′*, and the rational squeeze. I found no circularity.

### B1 and B2 — passed for total input streams

* **Scheduler, S:82–479.** Slot zero is a sentinel. A fresh valid request emits itself. A repeated request has already been met and emits a different least missing base. Missing or invalid requests also fill. The finite search interval has one more member than the used set. Freshness gives injectivity and the prefix size. After *h* fillers the covered interval is [2,*h* + 1]. Unbounded fillers suffice for surjectivity. Always requesting *j* + 2 misses 2, ruling out unconditional surjectivity. Blank odd slots give the inverse bound 2(*b* − 1). Filler size ≤ *j* + 1 proves cap preservation. Necessity for general caps uses monotonicity, and slot one forces the polynomial constant ≥ 2.
* **Deadlines and cost, S:481–1075.** Root correctness uses positive degree and target. The even recursion gives the running maximum formula for positive lengths, with the first root absorbing the term 2*N*. Bounded search needs only ⌊*j*/2⌋ candidate indices. The multi-stream router uses the exact valuation of each even slot, strict growth and *N* ≤ deadline to search one finite stream prefix. The gap contributes at most 2^(*k* + 1) per step. Both masters prove the cap 2*j*^*d*, bijection, inverse bound and arrival by the deadline even for repeated targets. Only the failure transfer assumes a strict failure at the tested length. Finite numerical failure plus surjectivity gives *F* ≤ *L*(*J*) and *J* at most every position of *F*. No rate assumption or termination proof for finding successful targets is hidden here.
* **Concentration, S:1081–1345.** Only times 1 through *N* − 1 are inserted into the half-open count. This charges 1/*N* for the unrestricted zeroth observation. At *N* = 1 the resulting bound is nonpositive. Clearing denominators uses positive *N*, *j*, *c* and signed integer subtraction. Stage 2 starts at slot 1. Blank even slots ensure coverage and a reused hit can only move the witness earlier. At 19/24 in base 9 the three copies of 1/8 give star discrepancy 5/8, below the erroneous 3/4. At 1/4 in base 3 the two observations give equality at 1/4. The Weyl search, certification and natural-rate attainment remain outside these Lean conclusions.
* **Executable controls on Hail.** Independent `#eval` runs gave `[2,3,4,5,6,7,8,9,10,17,11,12]` for the first 12 single-stream slots with degree 2 and repeated 17. The roots and deadlines are 5 and 10, 12. The multi-stream constant-17 run extended that prefix by 13 through 16. Invalid requests 0, 1 followed by repeated 2 and the constant-2 B1 stream both emitted 2 through 7 in six slots. These are finite checks.

### C1 — passed for the algebra and projection

S:1349–1798 evaluates at zero to force the constant term to vanish. A nonzero vector or a coefficient nonzero on *S* forces a nonzero multiplier, hence every member of *T* occurs in *S*. Conversely take the indicator of *T*. Both formulations exclude zero and require nonempty *T*. Empty *S* makes both sides false. Two distinct nonzero exponents force a term outside {0,1}. Downward closure and finite descent recover the excluded sets from their minimal antichain. If there are none, the auxiliary exponent above every absolute value is outside *V*, even for empty *V*. The triple and overlapping five-exponent controls distinguish a union from a joint span.

The real obstruction uses a nonzero indicator row. Injectivity and containment make its projection exactly the given sum, whose nonnormality is a premise. A zero exponent and duplicated exponents give rational projections 1 and 0. This proves no existence theorem for a selected real and no positive box-rate result. Those steps remain in Hidden and GF-676.

## Independent Hail receipt

I cloned the clean Phase 90 checkout into `~/p95-h-review`, fetched a local Git bundle, verified the detached review SHA and copied the dependency cache from the clean checkout. Lean 4.36.0 was `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` and Mathlib was `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The original author base `76e855a872779cce7d218b7ae7ef26040db4c1df` has the same toolchain, manifest and prior checker sources. The audited commit adds exactly the two modules and three Formal files relative to its parent.

All six target oleans were absent before compilation. I built Phase93RangeCore, Phase93RangeTransfer, Phase94FourierLower, Phase94FourierRange, Phase95OrderIndex and Phase95Scheduler in that order with two threads in 10 GiB scopes with swap disabled. For each source stem *f* and output stem *o* under the Lake library directory I ran the following compiler command. All six exited zero with empty diagnostic logs.

```sh
lake env lean -j2 -DwarningAsError=true -o "$o.olean" -i "$o.ilean" "$f.lean"
# Combined invocation exited 139
lake env leanchecker -v NormalityChecker.Phase95OrderIndex NormalityChecker.Phase95Scheduler
# Each separate invocation exited 0
lake env leanchecker -v NormalityChecker.Phase95OrderIndex
lake env leanchecker -v NormalityChecker.Phase95Scheduler
lake env lean -j2 -DwarningAsError=true Independent.lean
```

| Module | Seconds | Source public | Lean public | All | No axioms | Separate replay |
|---|---:|---:|---:|---:|---:|---|
| Phase95OrderIndex | 46.037 | 68 | 73 | 244 | 6 | Pass |
| Phase95Scheduler | 13.045 | 80 | 83 | 256 | 8 | Pass |
| Total | | 148 | 156 | 500 | 14 | Both pass |

* **OrderIndex** — Git blob `490daba36a4734585fc7d75eef66392f7ee8e9d5`, LF SHA-256 `2b04ae1159d4e0672b87adb6adb6a91b22a5f6926aea006f179914ab71266673`.
* **Scheduler** — Git blob `833b930560fcd96efaffdb199cb57cd684306dc3`, LF SHA-256 `0d63c896a9245f1c94ffc7fb3ff8238a729b8f9254ecd2c2e71f75fae7e62bbf`.

The independent audit enumerated each module's `env.header.moduleData[idx.toNat]!.constNames`, checked environment membership, ownership and uniqueness, and ran `Lean.collectAxioms` on every name before accepting the module. Only the public tally excluded `isPrivateName` and `isInternalDetail`. Each module's dependency union was exactly `[propext, Classical.choice, Quot.sound]` up to ordering. Zero new axioms, `sorry`, `sorryAx`, `native_decide`, `Lean.ofReduceBool`, other forbidden dependencies or compiler warnings. All 148 inventory names matched. The eight additional public names were five structure declarations for the taper and three generated `eq_def` declarations. The independent script SHA-256 was `60671f128bc1b1b6f5002c9cf55dccef7263444888eead48ef3debfc428b4ed3`.

Separately, extracting and running the author's script reproduced the recorded script and raw output hashes, including raw log SHA-256 `142647fc32a7bade8f88f5c53122a8349226f542e02dcecfc657451775952372`. Its 6,530 normalized tokens matched. Prepending the two **separate** successful replay lines in the displayed order reproduced all 6,534 tokens and SHA-256 `7c885b731ce1305a05dd4dc26422974ab06bb165ebc06b7a4cf9c59841c8fb70`.

**Integration readiness.** I assigned both modules to `NormalityLogSeries` in memory, checked project import ownership and topologically sorted all 472 modules and seven units. O imports Phase94FourierRange. S imports O and two Mathlib Finsupp modules. No new cross-unit edge or cycle arises. Registration and the full integrated build remain with Package I. I verified the staged tracked files were unchanged, removed the staging checkout and bundle, and confirmed no `~/p95-h-review*` entries remained.

### Independent.lean

```lean
import NormalityChecker.Phase95Scheduler
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let permitted := [``Classical.choice, ``Quot.sound, ``propext]
  let mut seen : NameSet := {}
  for m in [`NormalityChecker.Phase95OrderIndex, `NormalityChecker.Phase95Scheduler] do
    let some idx := env.getModuleIdx? m | throwError "missing module"
    let ns := env.header.moduleData[idx.toNat]!.constNames
    let mut user : Nat := 0
    let mut axUnion : NameSet := {}
    let mut empty : Nat := 0
    for n in ns do
      if seen.contains n || !env.contains n || env.getModuleIdxFor? n != some idx then
        throwError "duplicate, absent or misplaced {n}"
      seen := seen.insert n
      unless isPrivateName n || n.isInternalDetail do
        user := user + 1
        logInfo m!"PUBLIC {n}"
      let used ← collectAxioms n
      if used.isEmpty then empty := empty + 1
      for a in used do
        unless permitted.contains a do throwError "unexpected {a} in {n}"
        axUnion := axUnion.insert a
    unless permitted.all (axUnion.contains ·) do throwError "union mismatch"
    logInfo m!"RESULT {m} public={user} all={ns.size} noAxioms={empty} union={axUnion.toList}"
```
