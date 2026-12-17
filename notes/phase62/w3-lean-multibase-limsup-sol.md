# Phase 62 Wave III · Multibase discrepancy limsup

**Evidence** — Kernel-verified. The [Lean module](../../NormalityChecker/Phase62MultiBaseLimsup.lean) proves the elementary bounds and equivalences from [Wave I, §§3–5](w1-c1-multibase-limsup-astra.md), using the existing [displacement packing theorem](../../NormalityChecker/Phase62MultiBaseDiscrepancy.lean). The proof uses no external mathematical input. Independent human peer review is a separate form of evidence from cross-model review.

## Statements

For radices *b*, *c* ≥ 2, write *w*<sub>*b*</sub>(*p*) for v<sub>*p*</sub>(*b*) log *p* / log *b*. The factor *A* is the maximum of 2 and the reciprocals of the two largest advantaged weights. The first weight is maximized among primes for which *w*<sub>*b*</sub>(*p*) > *w*<sub>*c*</sub>(*p*), and the second uses the reverse inequality in the opposite orientation.

- Every irrational has weighted joint limsup at least 1 / log *A*. The joint maximum has limsup at least 1 / ((log *b* + log *c*) log *A*) for multiplicatively independent radices.
- For 6 and 12, *A* = 2 and the lower bound is 1 / (log 72 · log 2). The existing shared-prime theorem supplies an irrational for which the same pair has liminf zero.
- The explicit series with base-*a* unit digits at 4, 16, 256, 65536, and so on is irrational. Its normalized gap tends to zero in every positive power of *a*. Any finite family with no independent pair consists of positive powers of a single integer radix, so one sparse series gives joint convergence to zero.
- Positive joint limsup for every irrational is equivalent to multiplicative independence for a pair and to the presence of an independent pair for a nonempty finite family.

## Proof choices

The formalization uses the nearest integer to *b*ⁿ(*b* − 1)*x* as its prefix numerator. A nonzero jump between successive rounded numerators forces a displacement hit at one of the two indices. The magnitude of the jump is less than *b*, so the numerator at a true jump is indivisible by *b*.

Distinct approximants give the forward doubling windows by rational separation. For equal approximants, the two true marked lengths determine the orientation. The radix with the larger logarithmic scale has a prime with a strict weight advantage and a numerator with valuation bounded below by a positive multiple of its true length. A quiet reflected window would give a nonzero residue of magnitude at most *b*ʲ divisible by a prime power exceeding *b*ʲ. Geometric windows and the imported packing bound give the weighted coefficient at a common horizon. In the converse, a positive series tail proves irrationality after clearing a putative rational denominator. A count of the sparse positions bounds the number of spoiled starts for shifts by each radix power.

## Hail verification

The build used Lean 4.36.0 on Hail and a fresh target in an isolated build directory. The imported discrepancy source matched the Windows copy with SHA-256 `7f6ad21ed5d7d12ceeff3db95e6fbddb85afcb24cac7a7db9371db983f800f14`. The directory reused compiled dependencies. Only the two Wave III deliverables were created in the Windows checkout.

### Build and checker transcript

The dependency messages shown below are informational.

```text
$ lake build NormalityChecker.Phase62MultiBaseLimsup
ℹ [7626/7651] Replayed NormalityChecker.ClassicalDigitObstructions
info: NormalityChecker/ClassicalDigitObstructions.lean:1948:4: Try this:
  [apply] ring_nf
  
  The `ring` tactic failed to close the goal. Use `ring_nf` to obtain a normal form.
    
  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
info: NormalityChecker/ClassicalDigitObstructions.lean:1955:4: Try this:
  [apply] ring_nf
  
  The `ring` tactic failed to close the goal. Use `ring_nf` to obtain a normal form.
    
  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
info: NormalityChecker/ClassicalDigitObstructions.lean:2137:2: Try this:
  [apply] ring_nf
  
  The `ring` tactic failed to close the goal. Use `ring_nf` to obtain a normal form.
    
  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
✔ [7650/7651] Built NormalityChecker.Phase62MultiBaseLimsup (10s)
Build completed successfully (7651 jobs).
lake build: wall=11.90s user=29.30s sys=1.83s exit=0
build errors=0 warnings=0

$ lake env leanchecker NormalityChecker.Phase62MultiBaseLimsup
leanchecker: wall=5.48s user=2.30s sys=3.21s exit=0

$ lake env lean receipt/AxiomAudit.lean
'NormalityChecker.Phase62MultiBaseLimsup.MultIndep' depends on axioms: [propext]
'NormalityChecker.Phase62MultiBaseLimsup.primeWeight' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.advantageWeight' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.limsupScale' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.multIndep_weighted_limsup_ge' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.multIndep_limsup_discrepancy_ge' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.multIndep_limsup_discrepancy_pos' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.sparseReal' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.sparseReal_irrational' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.sparseReal_tendsto_normalizedGap' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.exists_common_radix_of_no_independent_pair' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.dependent_pair_exists_irrational_tendsto_zero' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.dependent_family_exists_irrational_tendsto_zero' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.all_irrational_limsup_pos_iff_multIndep' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.all_irrational_family_limsup_pos_iff_exists_multIndep' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.six_twelve_limsup_discrepancy' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseLimsup.six_twelve_limsup_discrepancy_pos' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
axiom audit: wall=2.73s user=1.47s sys=1.40s exit=0
Audit declarations=17; forbidden-token hits=0
Lean source SHA-256=33bc68ff155dbacc2b65c808e8a1302f850e3f8f97dcbbd306aaecc125ccdc42; bytes=83172; CR=0; final LF=yes
```

### Windows source transcript

```text
NormalityChecker/Phase62MultiBaseLimsup.lean sha256=33bc68ff155dbacc2b65c808e8a1302f850e3f8f97dcbbd306aaecc125ccdc42 bytes=83172 CR=0 final-LF=True
```

The Windows source and the Hail source checked by both build commands have identical SHA-256 digests and byte counts. The forbidden-token scan matched whole words in the Lean source. The receipt and Lean source both use UTF-8 with LF line endings and a final LF.
