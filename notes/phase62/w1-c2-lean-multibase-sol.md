# Phase 62 Wave I · W1-C2 Lean multi-base discrepancy

The [Lean module](../../NormalityChecker/Phase62MultiBaseDiscrepancy.lean) formalizes the golden-ratio and collective-gcd parts of [GF-535, §2](../phase61/w1-w-wildcard-neon.md). It uses the existing radix orbit and extreme discrepancy from Phase 60. Write *R*<sub>*b*</sub>(*N*) for *N*(1 − *D*<sub>*N*</sub>(*x*; *b*))/log² *N* and φ for (1 + √5)/2. The liminf is taken in the extended reals, so the statements include the case of a gap that diverges to positive infinity.

## Formalized results

- For a family of radices at least 2 with collective gcd 1, the liminf of the sum of log *b* · *R*<sub>*b*</sub>(*N*) is at least 1/log φ. For a nonempty set of radices, the liminf of the maximum is at least 1/(log φ · ∑ log *b*), which is positive.
- The coprime-pair statements use `Nat.Coprime`. The concrete `six_ten_fifteen_discrepancy` theorem proves both conclusions for 6, 10, and 15, whose pairwise gcds are 2, 3, and 5.
- A prime dividing every radix gives an irrational with simultaneous max-gap liminf zero. The iff theorem and its indexed version characterize collective gcd 1 by positive max-gap liminf for every irrational. The indexed weighted sum also allows repeated radices.

## Proof

A lag-one displacement hit at time *h* is a point where the distance of (*b* − 1)*b*<sup>*h*</sup>*x* to an integer reaches 1/(*b* + 1). Phase 60 turns any quiet interval into a rational approximation with denominator (*b* − 1)*b*<sup>*p*</sup>, where *p* is the start of the interval. If all radices stay quiet to a common cutoff, the error bound and the pairwise product of denominators force the rationals to coincide. Multiplying the common rational by the product of the (*b* − 1) factors leaves a rational whose denominator divides every *b*<sup>*p*</sup>. Collective gcd 1 makes that denominator 1, contradicting irrationality once the cutoff is large enough.

The common cutoff can use the sum of the two largest shifted cursor values. The packing induction bounds all cursors by φ*Q* and the smaller member of every distinct pair by *Q*. Replacing a cursor preserves the same bounds with *Q* multiplied by φ, using φ² = φ + 1. Each selected hit contributes a disjoint predecessor block. For *K*-spaced hits in a set *H*, the finite packing bound on *N*(1 − *D*<sub>*N*</sub>) is the minimum of *N*/((*b* + 1)*b*<sup>*K*+1</sup>), (*N* − 1)/2, and *K* · |*H*|. The first two terms cover a long comparison arc or an arc with no adjacent orbit points. Logarithmic block widths and the packing count give the weighted liminf.

For the converse, rationals with denominator a power of the common prime are dense and have integral tails in every radix of the family. At a sufficiently large finite cutoff, a neighborhood of each such rational has an arbitrarily small joint normalized gap. The Baire theorem gives an irrational in the intersection of these open dense sets, yielding arbitrarily late cutoffs with max gap tending to zero.

Optional follow-ups are the generalized-plastic bound and the explicit dependent-base full-sequence limit.

## Hail verification receipt

The target was built on `Hail` in `~/phase62-multibase-verified.lKYRE0` with Lake 5.0.0-src+611c117 and Lean 4.36.0. Its Lean dependency sources match the Phase 61 gate at `95cbfa28`. The checkout at `6663f54` adds two Phase 61 notes to that revision. The new target had no compiled artifact before the build.

### Target build

```text
$ lake build NormalityChecker.Phase62MultiBaseDiscrepancy
✔ [7648/7649] Built NormalityChecker.Phase62MultiBaseDiscrepancy (7.5s)
Build completed successfully (7649 jobs).
elapsed=9.62s user=21.11s sys=3.26s exit=0
errors=0
warnings=0
```

### Standalone kernel check

```text
$ lake env leanchecker NormalityChecker.Phase62MultiBaseDiscrepancy
elapsed=6.15s user=2.37s sys=3.77s exit=0
NormalityChecker/Phase62MultiBaseDiscrepancy.lean: OK
```

### Public declaration axiom audit

```text
$ lake env lean receipt/AxiomAudit.lean
'NormalityChecker.Phase62MultiBaseDiscrepancy.normalizedGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.displacementHit' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.maxGap' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.radix_gap_mass_of_packed_hits' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.normalized_gap_of_packed_hits' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.eventually_collective_gcd_weighted_gap' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.collective_gcd_golden_ratio_discrepancy_sum' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.collective_gcd_liminf_max_gap_ge' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.collective_gcd_liminf_max_gap_pos' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.coprime_bases_golden_ratio_discrepancy_sum' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.coprime_bases_liminf_max_gap_pos' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.six_ten_fifteen_discrepancy' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.shared_prime_exists_liminf_max_gap_zero' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.collective_gcd_iff_all_irrational_liminf_max_gap_pos' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.indexed_collective_gcd_golden_ratio_discrepancy_sum' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase62MultiBaseDiscrepancy.indexed_collective_gcd_iff_all_irrational_liminf_max_gap_pos' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
elapsed=5.19s user=1.77s sys=1.88s exit=0
Audited public declarations 16
Nonstandard axioms 0
```

### Forbidden tokens and source parity

The whole-token scan covered `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, and `partial`. Hail checked the source hash before the build and again before and after the kernel check.

```text
Forbidden token hits 0
Windows SHA-256 7f6ad21ed5d7d12ceeff3db95e6fbddb85afcb24cac7a7db9371db983f800f14
Hail source SHA-256 7f6ad21ed5d7d12ceeff3db95e6fbddb85afcb24cac7a7db9371db983f800f14
Hail LF bytes 953, CR bytes 0, final LF yes, BOM no
```

The Windows source has 953 LF bytes, zero CR bytes, a final LF, and no BOM. Both the SHA-256 and line-ending checks use the file bytes directly.
