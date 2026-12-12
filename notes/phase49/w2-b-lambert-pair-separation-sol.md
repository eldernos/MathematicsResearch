# Phase 49 Wave 2B — Kernel-verified Lambert pair separation

For the explicit chains A and B, the canonical binary one-frequency of each real Lambert sum converges to $10/17$. The limiting overlapping frequencies of binary `11` satisfy

$$
p_{11}(x_A)<\frac{3337}{10240}<\frac{163}{500}<\frac{47}{144}<p_{11}(x_B).
$$

**Kernel-verified.** The [Lean module](../../NormalityChecker/LambertPairSeparation.lean) proves the displayed inequalities, the two one-frequency limits, and the existential result `exists_lambert_pair_separation`. The explicit and existential separation theorems both state the two pair-frequency limits. The universal convergence theorem covers every natural prefix length for every valid chain. It includes a formulation counting only pairs wholly contained in the first $N$ digits, with normalization by $N$. The other formulation takes the first $N$ canonical starts and uses one digit of lookahead.

## Carry and limiting laws

`cyclicPairCount_step_add` gives the exact additive identity, and `cyclicPairCount_step` gives its subtraction form. Counting the cyclic joins before the edit gives $m_i C_i$. The carry erases the $t_i-1$ pairs with both digits in the trailing run, with truncated subtraction at $t_i=0$. The unchanged left neighbor of the flipped zero gives the only possible gain. The proof reads that bit from the next word, so it also handles the level-one carry across the join between two copies.

For $k\ge2$, the exact step bounds the absolute difference of consecutive level means by $(k-1)/a_{k+1}$. The estimate
$$(k-1)/a_{k+1}+(k+1)/a_{k+1}\le k/a_k$$
telescopes to the bound `lambertPairFreq_tail_bound`. The finite-period means converge by completeness. The uniform actual-to-periodic error from the [actual-digits module](../../NormalityChecker/LambertActualDigits.lean) and convergence of each fixed-period average give convergence along all actual prefix lengths. The Lean `module` publicly imports the actual-digits module and uses `import all` for the private proof helpers from both upstream Lambert modules.

The witness definitions fill successive blocks and use carry causality to show that each chosen carry agrees with the carry of the completed chain. The one-frequency proof uses the fixed block residual $9/17$ for chain A. For chain B, the residual $1/17$ of the adaptive blocks maps to $9/17$ across its first block. The replay starts with $C_1=0$ and uses the recurrence, verified valuations, and the eight low bits supplied by the common prefix word $w_3=103$. It evaluates the finite counts by small-integer arithmetic.

- At level 11, A has denominator $327680$ and count $106757$. B has denominator $414720$ and count $135365$.
- At level 12, A has denominator $13762560$ and count $4483792$. B has denominator $20736000$ and count $6768248$. The public theorems `chainA_level12` and `chainB_level12` certify these values. The tail bound at level 12 proves the stronger rational endpoints.

The original arguments are **Paper proof** and the earlier numerical replays are **Finite certificate**. Cross-model review is not independent human peer review. [Lane A proof](w1-a1-pair-separation-opus.md) · [Lane A replay](w1-a2-pair-replay-astra.md)

## Pair review resolution

The public module import probe resolves M1. Findings m1 and m2 are addressed by exporting the level-12 counts and the additive carry identity. The `lambertPairFreq` docstring scopes the limit to valid chains (m3). Both headline theorems state the wholly-contained-prefix limits (m4). [Cross-model pair review](r-b-pair-review-opus.md)

## Hail verification

The gate ran in `~/phase38-full-gate` with the Elan and Node paths prepended. Lake reported `5.0.0-src+611c117`. Lean reported version `4.36.0`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, on `x86_64-unknown-linux-gnu`.

The local and Hail SHA-256 sums matched for all three source files. The two upstream hashes match the pre-edit checks.

```text
0f0fee6d3a77598dda67a371e3e0f69306c32a2f9e0a791ec73907fa7acd1c4d  NormalityChecker/LambertPairSeparation.lean
5512405e5262bf9528c180056e34875b618163f0f547a6e61ff08b220500ed23  NormalityChecker/LambertActualDigits.lean
ff37c1387d2843e9b49f834801c4f3720d1a86d31dfa5c01ec2101948b85f2dd  NormalityChecker/LambertDivisibilitySpectrum.lean
```

The forbidden-token scan found zero matches. The build, kernel replay, public import probe, and declaration audit each exited 0. The checker and import probe produced no output. The probe contained exactly `module` and `public import NormalityChecker.LambertPairSeparation`. The audit used the same public import and printed the axiom sets for all 29 public declarations, including 21 theorems and 8 definitions.

```text
$ lake build NormalityChecker.LambertPairSeparation
✔ [8094/8095] Built NormalityChecker.LambertPairSeparation (3.2s)
Build completed successfully (8095 jobs).
Build exit 0.
$ lake env leanchecker NormalityChecker.LambertPairSeparation
Leanchecker exit 0.
$ lake env lean /tmp/test_module_import.lean
Public module import probe exit 0.
$ lake env lean /tmp/check_lambert_pair.lean
'NormalityChecker.LambertPairSeparation.cyclicPairCount' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.carryLeftBit' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.cyclicPairCount_step_add' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertPairSeparation.cyclicPairCount_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.cyclicPairFreq' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.actualPairFreq' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.lambertPairFreq' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.tendsto_cyclicPairFreq' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertPairSeparation.lambertPairFreq_tail_bound' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertPairSeparation.tendsto_lambertReal_pairFreq' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertPairSeparation.actualPairPrefixFreq' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.tendsto_lambertReal_pairPrefixFreq' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertPairSeparation.chainA' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.chainB' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.chainA_valid' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.chainB_valid' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.chains_stem' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.chainA_block' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.chainB_first_block' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.chainB_block' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.tendsto_chainA_oneFreq' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertPairSeparation.tendsto_chainB_oneFreq' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertPairSeparation.chainA_level11' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.chainB_level11' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.chainA_level12' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.chainB_level12' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.LambertPairSeparation.pairFreq_separation_strong' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertPairSeparation.chain_pair_separation' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.LambertPairSeparation.exists_lambert_pair_separation' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
Axiom audit exit 0. Verified 29 public declarations with exactly the three expected axioms.
All three Hail scratch files are absent.
```

Review findings m1 and m4 are addressed in the [Wave 1B note](w1-b-lambert-actual-digits-sol.md). Finding m5 is addressed by removing the Wave 1B scratch file. The two audit files `/tmp/check_lambert_pair.lean` and `/tmp/check_lambert_actual.lean` and the import probe `/tmp/test_module_import.lean` were checked absent on Hail.
