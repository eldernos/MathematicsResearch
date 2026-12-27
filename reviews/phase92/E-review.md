# Phase 92 Package E independent review

**ACCEPT WITH MINOR NOTES** · 0 Blocker · 0 Major · 3 Minor

**Kernel-verified.** The mathematical claim is proved as written. One computable selector gives positive odd-slot series values Wᵢ. For every finite injection of labels, the values are algebraically independent over ℚ. Every nonzero polynomial denominator stays nonzero. If P is not a rational constant multiple of Q ≠ 0, the quotient is normal in every integer base b ≥ 2 and has irrationality exponent exactly two. A tuple with nonzero denominators is jointly uniform exactly when no nonzero integer character is a rational constant. I found no missing mathematical premise in this scope.

I reviewed [dispatch §E](../../docs/phase92-dispatch.md#e--uniform-finite-dimensional-normal-fields-in-lean), the [field note](../../notes/phase92/FieldLean/README.md), [replay record](../../notes/phase92/FieldLean/Replay.md) and all four modules at `c5aa356e0ce7af37ff95d4a8c8ed89ac3ed29486` (tree `b5dc7cadc1575ebb64e9bf9f3e8c9f647f845468`). Phase 90 Guard and Phase 91 Field sources are unchanged from the Phase 91 receipt. This independent agent review covers Package E only. Cross-model review is not independent human peer review.

## Findings

**Blocker and Major** — None.

1. **Minor — Search scope.** [README §§2 and 5](../../notes/phase92/FieldLean/README.md#2-four-strictly-separated-levels-of-denominator-onset-effectivity) describe the same function as bounded and unbounded. [Theorem lines 139–206 and 647–790](../../NormalityChecker/Phase92FieldTheorem.lean#L139) distinguish total search through R from eventual success as R increases. The latter lemma takes two evaluated nonvanishing hypotheses. Algebraic independence supplies them in the general quotient proof. Say that increasing the bound eventually succeeds for admissible inputs. A constant pair such as 5/2 never certifies.
2. **Minor — Replay annotations.** [README §4, item 4](../../notes/phase92/FieldLean/README.md#4-edge-cases-sanity-replays-and-negative-controls) and [Theorem lines 57–63, 1220–1259 and 1409](../../NormalityChecker/Phase92FieldTheorem.lean#L1220) need alignment with the checked examples. Replay 4 has five declines. The empty-support constant is in replay 3. The quadratic boxes use U₃, and the pole is at the endpoint. In replay 5 labels 1 and 2 occupy slots 9 and 7 respectively (offsets 3 and 2). Replay 6 has four positive coordinates. These discrepancies affect prose only.
3. **Minor — Replay transcript.** [Replay.md, lines 202–376](../../notes/phase92/FieldLean/Replay.md) gives selected output. All 15 displayed signatures matched verbatim, individually, from 83 successful `#check` commands. All 34 `#print axioms` reports matched after whitespace normalization. The complete Lean log had SHA-256 `f68946fd76ecdac2a1a4d72fc0c7f7a704bc059811d7af286be06129bfd197ca` on two clean LF runs, including one using the documented relative script path. I could not reproduce the recorded `e95f270a661758517a78b53c46d2679f5f05c4755162badd9dd92c8941230838`. Label the excerpt as selected and reflowed, and specify exactly which output is hashed. The original full log is unavailable in the note, so the cause of the digest difference remains unresolved.

## Proof audit

| Obligation | Result | Decisive check |
| --- | --- | --- |
| Selector and witness | Passed | [Budget 269–284, 350–374](../../NormalityChecker/Phase92FieldBudget.lean#L350) and [Spec 50–147](../../NormalityChecker/Phase92FieldSpec.lean#L50) give finite rational scoring and guard comparisons, recursive shell state and lookup at `Nat.log 3 m + 1`. Only m enters `mvFieldLabels`. Neither d nor ι nor a real oracle enters selection. `mvFieldW` is the noncomputable real series on exactly these labels. `mvFieldApproximate` sums the same prefix through u with absolute error at most 1/((u+1)3ᵘ). Each label occurs infinitely often on odd slots. |
| Freshness and pinning | Passed | [Bridge 96–227, 1465–1512](../../NormalityChecker/Phase92FieldBridge.lean#L1465) deduplicates both syntactic supports. The list maximum plus one lies outside them, with empty-list spare 1. Width permanently exceeds s from (3(s+1))³. The first permutation sends axis and spare to 0 and 1. Left composition swaps just those outputs. Injectivity pins every other in-width label at the same offset ≥ 2 in both branches. Out-of-width sums stay unchanged. |
| Actual future | Passed | [Spec 414–605](../../NormalityChecker/Phase92FieldSpec.lean#L414) uses only earlier disclosures, identifies the forced choice on the selected path, inverts the permutation to read the block and advances the very same partial sums. The remaining positive increments across the support share a single tail budget. [Bridge 1238–1255, 1609–1871](../../NormalityChecker/Phase92FieldBridge.lean#L1609) excludes poles, controls all axes above by C and the selected one below in absolute value by c, with 0 < c ≤ C ≤ 2c. Child boxes separate by more than twice the margin. The enlarged parent admits at most one rational threat under the cap. |
| Independence before certification | Passed | [Budget 213–268, 558–668, 1265–1675 and 1713–1818](../../NormalityChecker/Phase92FieldBudget.lean#L1713) embeds every fixed sparse pair eventually. Right multiplication swaps pivot inputs outside J, leaving J fixed. The loss 2 card(J)/(w − card(J)) vanishes. Taylor and prefix bounds give Fourier cancellation for nonzero evaluated Wronskian, including all nonzero integer harmonics. Degree descent keeps the same override. A nonzero derivative is either a nonzero constant or normal in base two by descent, hence cannot vanish. No guard success enters. At most r forced choices discharge the small-budget premise. |
| Rational functions | Passed | [Bridge 568–590, 690–765](../../NormalityChecker/Phase92FieldBridge.lean#L690) cancels a common factor squared. In reduced form, vanishing Wronskians force the denominator to divide each partial derivative. Degree drop forces those derivatives to vanish, then the numerator derivatives vanish too. Characteristic zero gives proportionality. Injective renaming and a common positive multiplier L scale the Wronskian by L² and preserve the quotient. |
| Frequencies and characters | Passed | [NormalIn](../../NormalityChecker/Basic.lean#L23) tests every positive-length half-open cylinder. [JointUniform](../../NormalityChecker/RectangleFrequency.lean#L17) uses simultaneous shifts and every half-open box. [Budget 1833–2065](../../NormalityChecker/Phase92FieldBudget.lean#L1833) uses D = ∏ Qⱼ and Nⱼ = Pⱼ ∏(Qₗ for l ≠ j). All denominator factors remain nonzero after evaluation. Scalar normality of every nonzero character gives joint uniformity by Weyl. Conversely clearing a rational relation makes the shifted sum integral, while a positive-volume box confines it to [1/4,3/4] or its negative. Even the empty tuple is consistent with volume one. The word law allows separate lengths kⱼ and gives frequency b^(−∑ kⱼ). |
| Exact exponent | Passed | [ExponentAtMostTwo](../../NormalityChecker/Phase90GuardTheorem.lean#L131) quantifies over positive rational ε, all integer numerators and every sufficiently large natural denominator. Smaller rational ε suffice for real tolerances. [Bridge 2548–2689](../../NormalityChecker/Phase92FieldBridge.lean#L2548) puts Q+1 fractional parts in Q bins and excludes all positive denominators below any prescribed cutoff by a positive minimum gap for irrational y. Thus strict error below 1/q² occurs for unbounded q. Reduction cannot leave finitely many rationals approaching an irrational. |

[Theorem 82–136 and 734–865](../../NormalityChecker/Phase92FieldTheorem.lean#L819) specializes the general history to `mvOverride` throughout. I checked `mvField_algIndep`, both `_of_not_const_mul` exports, the joint iff, the word law and `mvField_main_theorem` against this same `mvFieldW`. The five explicit estimates, certified estimate and termination lemma also use this witness. There is no change of history between normality and exponent two.

### Effectivity

[Bridge 1930–1949 and 2297–2544](../../NormalityChecker/Phase92FieldBridge.lean#L2297) and [Theorem 219–504](../../NormalityChecker/Phase92FieldTheorem.lean#L219) separate four conclusions.

1. Closed formulas use (code, spare, shell) equal to (0,1,216), (1,2,729), (2,2,729), (3,3,1728) and (4,3,1728) for W₀, product and quotient in two and three variables. The three-variable proofs bound later offer boxes symbolically.
2. A decoded pair and a successful shell certificate give a computable onset. Nested boxes can change the axis while improving the two bounds. The trailing-zero schedule revisits each code. The first cap covering q and its predecessor give the required strict estimate for every q at or above onset.
3. The soundness lemma validates a returned certificate and its bound. The completeness lemma gives success at bound R when shell R certifies. For the nonconstant quotient, independence excludes zeros of Q and a selected Wronskian. The lower and upper estimates converge to the same positive value, giving eventual success.
4. The general upper bound quantifies existentially over the onset for each ε. No polynomial bit-complexity estimate follows or is claimed.

### Six controls

All six [replays](../../NormalityChecker/Phase92FieldTheorem.lean#L894) passed. The local rational boxes are test inputs. The stream conclusions use the general proofs.

- The prefix gives 2/3 + 2/81 = 56/81. Both triples use spare 3. The negative quotient derivative selects axis 1. Branch 0 hits 1 and branch 1 clears the margin.
- Injection [1,4,7] uses support [1,7,4] and spare 8. At U₃ = 1/36 the axis-4 bounds are (2/3)²/(19/36)² = 576/361 and (25/36)²/(1/2)² = 625/324.
- At arity zero there is no derivative index. The cancelling example has zero Wronskians at 0 and 1 and a successful certificate on support [0,2]. Only axis 2 can work.
- The width failure at 729 resolves by 1728. The quadratic test crosses the critical plane, then fails at C/c = 3 and succeeds at 2. The endpoint pole clears after the positive increment. The proportional pair stays constant despite nonempty support.
- Inactive reassignment preserves every active odd indicator. The bad active swap preserves the sum 8/9 + a₃ + a₅ + a₇ = 70066/76545 on both branches, collapsing separation. The inactive swap clears the margin.
- Clearing the positive four-tuple by X₁ gives four distinct monomials, all different from X₁. The individually normal negative pair has character (1,−1) equal to −1.

## Independent Hail replay

I staged the pinned Git blobs with LF endings using `git -c core.autocrlf=false archive`. An initial Windows-converted archive had different bytes and yielded an empty fenced script, so I discarded that attempt. Each run used a fresh temporary Hail directory, a private copy of the Phase 91 Lean build library and the existing package dependencies. I checked the absence of Package E objects before compiling. The temporary directories were removed on exit.

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Linux x86-64. The scope used `systemd-run --user --scope -p MemoryMax=10G -p MemorySwapMax=0` and `LEAN_NUM_THREADS=2`. I ran the following commands in dependency order, with m ranging over Bridge, Budget, Spec and Theorem, then replayed all four modules and ran the LF audit block from Replay.md.

```bash
f=NormalityChecker/Phase92Field$m
o=.lake/build/lib/lean/$f
git hash-object --no-filters "$f.lean"
sha256sum "$f.lean"
lake env lean -j2 -DwarningAsError=true -o "$o.olean" -i "$o.ilean" "$f.lean"
# After compilation, once per module
lake env leanchecker -v NormalityChecker.Phase92Field$m
# Once after all four replays
lake env lean -j2 -DwarningAsError=true ../p92-e-audit.lean
```

| Module | LF source SHA-256 | Compile | Replay | Declarations |
| --- | --- | --- | --- | ---: |
| Bridge | `f85fbd4833ee1107a87874dd7b29ea4431d616c5411bc579eead899c479a2c77` | pass | pass | 316 |
| Budget | `37d7c5e43bf25a72299339c3ae0e55b415debabb7ba5727b5898d136d42fb56b` | pass | pass | 198 |
| Spec | `12667f99a804d8ec2fce8d6f7cfd1c163d2caa848a5a41af0514845f6a177576` | pass | pass | 86 |
| Theorem | `3fad4b8f57a7b91127103ad30340baad9885b91d25c05b587ea5142b86bfae8d` | pass | pass | 98 |

All four Git object IDs and SHA-256 values match Replay.md. The LF audit script matched `ee0c1fc75711f08e73bb4b0627737bde910791dde27886c5a990084a08afa42b`. The script enumerated each module's `constNames`, including private and generated declarations, checked environment membership and ran `Lean.collectAxioms` on **698/698**. Zero warnings, zero `sorry`, zero `native_decide` or `Lean.ofReduceBool`, and no axioms outside `[propext, Classical.choice, Quot.sound]`. Source inspection also found no new axiom or unsafe escape. This is a package replay against prebuilt imports. Full-project integration remains outside this review.

The baseline `python -B scripts/portal.py check` reported five modules without build units (Phase92Converse and the four Field modules), a stale or missing proof-dependency map and eight registry warnings. These phase integration items predate the review and are outside the assigned files.
