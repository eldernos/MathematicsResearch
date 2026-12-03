# Engine verification

Certificate replay binds the adapter and normalized input to the checker fingerprint, then recomputes the arithmetic result. The `source_revision.revision` and `dirty_scripts` fields are unauthenticated provenance. Replay checks their format.

## Phase 43 Wave I

On Hail with Python 3.14.4, the full discovery suite passed 433 tests, up from the Phase 42 baseline of 401. The strict portal check passed with 461 registered results. The smoke benchmark reproduced candidate IDs, frontier rows and counters with one and two workers in seven configurations. The Phase 42 frontier configuration returned six certificates from six work units, and the Stern grid returned eight from eight. The rational-log case returned 213 distinct certificates over 340 work units. The Gaussian case returned four over 1,248 assignments.

The Phase 42 tests replay the flagship, the crossing identity, both lower-height identities, the optimized chamber and the 264-column dual. They cover both clock parities, a certified pre-clearing masking case, algebraic quadratic word frequencies, a Kempner–Mahler polygon, and the Stern two-clock zero frequency 43/64. Snapshot tests use only synthetic fixtures. A separate Hail replay generated the 14 shipped regression certificates from the committed 40df7d5 source in an isolated checkout, then imported and reissued all 14 through a sealed schema 1 snapshot. They cover a WAL writer's uncommitted update, import deduplication, false theorem and objective records, transactional rollback and schema migration. [Track T handoff](../../notes/phase43/w1-engine-integration-sol.md) · [Integration tests](../../scripts/test_arithmetic_integration.py)

## Independent engine baseline

The initial workstream replays 14 fixtures from the Phase 40 and Phase 41 corpus. The Taylor and CC-01 odd prime-band rates are 1 and 1/2 nat per native step. The four-node fixture reproduces 102 bits of finite precision and odd denominator 9009 at clock 1. The six-node fixture reproduces odd rate 18 nats per native step and binary depth slope 195. The twelve-node fixture reproduces 1/10 nat per precision bit and shifted binary depth 3/5 bit per precision bit. The BC-24 and BC-25 adapters replay 506 prime congruences in total and apply GF-251's 1/3 nat per native index rate outside the primes 2, 3 and 7. [Regression configuration](examples/regressions.json) · [Exact assertions](../../scripts/test_arithmetic_engine.py)

The bounded Euler/theta grid recovers the order-two Euler derivative and signed Jacobi phi examples. The signed phi law has masses 1/4 at the three-bit words 001, 011, 100 and 110, and limiting extreme discrepancy 2/5. The joint grid includes the false triangular and pentagonal pair with exact rectangle discrepancy 9/16. The Gaussian grid finds the Machin identity and rejects three exact Gaussian unit relations on the wrong angle branch. [Scalar grid](examples/digit-discovery.json) · [Joint grid](examples/joint-discovery.json) · [Gaussian grid](examples/machin.json)

## Performance sample

Windows 11, Python 3.13.13. Times include process startup, verification and SQLite writes. These are single-run measurements in fresh databases. With one and two workers respectively:

- Phase 40–41 regression replay, 14 certificates in 0.68 s and 0.63 s.
- Rational logarithm search, 213 certificates from 340 support, schedule and order work units in 1.20 s and 1.10 s. Exact inconsistency rejected 2,027 target systems and interval tests pruned 520 coefficient subtrees.
- Scalar quadratic discovery, 72 certificates in 0.84 s and 0.75 s.
- Joint quadratic discovery, 32 certificates in 9.80 s and 6.53 s.
- Gaussian search, four identities among 1,248 assignments in 1.05 s and 0.94 s. The modular test eliminated 1,241 assignments.

The benchmark asserted identical candidate IDs for both worker counts in all five workloads. The largest database in this sample was 2,301,952 bytes. The joint profile concentrated time in exact rectangle discrepancy and phase averaging. The logarithm profile spent about 0.56 s in certificate checks and 0.21 s in generation, including 0.12 s for matrix reduction. [Benchmark runner](../../scripts/benchmark_arithmetic_engine.py)

## Verification environment

The independent engine branch reported 402 Python tests passing on Hail using one CPU at low scheduling priority. The strict portal and site build passed, and the generated tools page matched its catalog. The tests exercise SIGINT recovery, killed-worker recovery, duplicate writes, transaction rollback on disk exhaustion, and rejection of tampered certificates. [Engine tests](../../scripts/test_arithmetic_engine.py)

The Phase 41 Lean receipt is the baseline for the existing formal results. The engine's arithmetic is verified by its Python replay checkers and cites existing Lean-supported and paper results with their respective evidence. [Phase 41 receipt](../../notes/phase41/README.md)
