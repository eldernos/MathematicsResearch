# Phase 44 Track T · Computational proof accessibility

The search engine now provides a proof-accessibility frontier alongside the representation Pareto frontier. The objective-specific vectors and the exact receipts are exposed by [`report`, `query` and the loopback monitor](../../docs/engine/README.md). SQLite continues to use the existing certificate table and schema. New certificates store vectors with their arithmetic evidence, and reports derive vectors from older certificates. A finite check of a classical expansion remains a **Finite certificate** regardless of window length.

## T2 · Hypotheses and conclusions

The frontier compares candidates by set inclusion of verified conditions and supported conclusions, and reverse inclusion of missing conditions and named arithmetic obligations. It only compares within the declared target, radix, scope, objective and evidence class. Equal vectors record multiplicity and a deterministic certificate representative. Costs such as bit precision, clearing depth and coefficient or support counts retain their original units. An exact representation of ln 2 can contribute to a finite observation even while the carry-duration law needed for simple normality is **Open**.

## T3 · Exact finite-order tests

For a prescribed stationary lower law, the free coordinates are the cells with both endpoint digits below the last digit. This gives *b*<sup>*k*−2</sup>(*b*−1)<sup>2</sup> coordinates, with the binary count 2<sup>*k*−2</sup>. Tight arithmetic constraints reduce the affine dimension. The receipt stores sparse duals, a point and the reduced basis. Replay rebuilds the ordered constraints and checks the witness independently of Fourier–Motzkin search. A stationary countermodel refutes implication by the given premises. Linking those premises to limits of an arithmetic sequence is a separate proof obligation. [Track C proof and receipt contract](w1-order-extension-sol.md)

The periodic model `0011` gives every binary pair frequency 1/4 and gives `000` frequency zero. An order-two query returns a lower bound, and an order-three query returns exact order two. The rational multiplier example checks that 13/65 has exact order two while 1/65 has exact order one. Cross-radix output shows both the number of cells and coordinate dimension. The power-radix bound uses all starting phases and covered windows, as in Track C.

## T4 and T5 · Balance identities and native families

The balance adapter verifies disjoint groups, modular half-turns, strict wrap thresholds, the Taylor carry relation, independent packet budgets and local boundary-aware transfer. Its symbolic factorial and square cases apply the exact proofs in the note to the stated constructions. The polynomial phase adapter checks irreducibility and isolation before comparing exact frequency polynomials. In the binary degree-two example with phase 1/√2, the primitive relation gives uniform triples and the exact `0000` frequency is 13/6 − 3/√2. [Arithmetic balance proof](w1-arithmetic-balance-sol.md) · [Polynomial phase proof](w1-wildcard-sol.md)

The sieve replays exact ownership or coefficient identities for scalar rays, tagged sources and Lambert pairs. The binary seven-ray example at layer one gives a 3-integral packet prefix on the integer interval [126, 135). Carry and seam examples use submitted rational models, with their own evidence and recorded bounds. Certification of aggregate stationarity, threshold balance or another sufficient summation theorem remains **Open** for the classical decomposition. [Finite-family proof and aggregate obligations](w1-finite-family-sol.md)

## T6 · Broader representations

The `nullspace_cached` enumerator indexes support, moment and schedule positions for checkpointing, then uses the RREF pivots to recover weights from the free coordinates. The eight-node example contains a multiplicative cycle and a one-dimensional coefficient nullspace. Its coarse cutoff groups enumerate the exact finite schedule cells. Prime-support masks exclude an unsupported target prime, and inconsistent moment or identity systems have a replayable row combination giving 0 = 1. These are linear exclusions within the specified domain. Enumeration can still grow with support count and with the dimension of the coefficient nullspace. [Search regimes and adapter parameters](../../docs/engine/capabilities.md#phase-44-proof-accessibility)

## T7 · Wave II discovery and R6 resolution

The capability catalog grew from 30 to 35 entries, with 34 replayable certificate checkers. `divisibility-chain-reflection` checks the reflection integer, sparse word frequencies, polylogarithmic count bound, outward-rounded discrepancy and universal nonnormality cap for strict divisibility chains. The `gould-discrepancy` adapter returns the exact limit at odd denominators. The `kempner-multiradix-order` adapter certifies the single-clock examples, including order five in radix 3 and order one in radix 243. The `theta-prime-power-core` adapter checks the descending prime-power core, order ceiling and closed-row criteria. The finite `taylor-transition-recurrence` certificate replayed 1,044 order-one successes among 1,049 independently enclosed transitions at shifts 2 through 2049. Positive lower transition density and *D*⁺(ln 2; 2) < 1 remain **Open**. [Adapter inputs, proof links and evidence](../../docs/engine/capabilities.md#wave-ii-discovery)

- **R6 M1–M3** keep supplied classical identities, including BBP, visible as **External input** in the finite sieve scopes. Submitted carry identities appear in their own binary rational-model scope and leave the carry-free classical certificate eligible for the frontier. Finite Taylor windows, packet budgets, transfers and state-group bounds leave the limiting digit law open.
- **R6 M4–M5** run a suite by the exact IDs in its submission receipt and check the arithmetic modules and their imported research code with a permanent AST and runtime probe. The probe rejects float operands or results, integer true division and negative integer powers. It exercises the augmented operators and accepts exact rational division and modular inverses.
- **R6 m1–m4** document ordinary SQLite WAL sidecar behavior and verify sidecar-free DELETE reads, label unauthenticated provenance, cap displayed frontier entries per objective with omission counts, and give the same per-objective counts in exported Markdown.
- **R6 m5–m9** label scalar highlights as descriptive and include the recorded lower-order metric, reject Phase 44 issuance under compatible older checkers, handle missing solver receipts with a validation error, restrict cell-representative rates to the selected slope, and serve dashboard requests concurrently with a cached directory index.

Cross-model review is not independent human peer review. [R6 audit](r6-review-track-t-sonnet.md)

## T8 and T9 · Deployment and verification

The monitor accepts a single job, a directory or an explicit list of databases. Each monitored job links to its arithmetic and proof evidence. Files are queried read-only over loopback. The launch helper queues the four-job overnight suite, and the optional systemd user unit runs the same helper under supervision. [Operations and Ubuntu launch guide](../../docs/engine/operations.md#launch-a-suite-on-ubuntu)

The integration suite runs `submit`, bounded `run`, `export` and `verify` for all five shipped examples and exercises the five Wave II adapters through the same job and replay commands. The overnight smoke run commits one work unit for each digit-law job and eight for the broad log job. Adversarial checks include bad duals, nonstationary tables, reducible phase polynomials, false modular symmetries, overlapping sieve predicates, faulty packet budgets, tampered Wave II witnesses and out-of-scope monitor routes. [Track T regression tests](../../scripts/test_arithmetic_phase44.py)

- Windows ran 112 tests from `test_arithmetic_*.py`, with 110 passes and the two Linux-only signal and procfs tests skipped.
- Hail ran the same 112 tests in a throwaway clone at the Phase 44 base `87694fc` plus the task patch, with 112 passes and zero skips. On both hosts the launch regression completed two current-checker jobs while leaving the queued older-checker job untouched.
- `portal.py check --strict` passed on both hosts with 479 registered results and zero errors or warnings. `git diff --check` and the staged diff check passed. The dashboard JavaScript passed `node --check`.
- The exact ln 2 Taylor probe measured 262 ones in 512 binary digits, with five positive wraps, zero negative wraps and no unresolved floors. The broad log example replayed eight-node representations and exact linear exclusions on all three schedules. These are **Finite certificates**.
