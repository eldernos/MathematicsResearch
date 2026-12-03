# Phase 44 arithmetic engine resource recovery

The reported Ubuntu runs left `ln2-grind` at 226,464 of 1,071,612 committed units and `log-multi` at 27,520 of 691,866. The reported `theta-order3` and `mixed-clocks` runs reached 2,048 of 2,048 and 800 of 800. These figures come from the supplied incident observations.

## Cause and repair

The old coordinator committed each nonterminal batch as `incomplete_search` with an empty detail field. It recorded neither a process identity nor a heartbeat. Consequently the `ln2-grind` checkpoint could establish how much work committed, but it could not identify why the coordinator stopped. Schema 3 records the process lifetime token, run ID, heartbeat, commit time, rate and structured stop reason. A migrated checkpoint with missing detail explicitly identifies the unavailable legacy execution record.

The `log-multi` error came from the serializer's per-unit allowance. The old scheduler divided configured memory among the coordinator, workers, and batch slots, with an eightfold reserve for working memory. A single coefficient system could emit more bytes than its assigned slot. The worker then discarded the uncommitted results and returned a limit to the coordinator. Retrying the same batch and limits repeated the failure.

The new scheduler retries an overflowing batch at a smaller width. At one work unit it commits bounded certificate chunks. The rank in the unpruned coefficient tree determines the first uncommitted position, even if the exact pruning rules skipped intervening subtrees. The same transaction updates that rank, accumulated tree visits, candidate memberships, Pareto profiles and counters. A whole-unit commit clears the rank and advances the main cursor. A single certificate that cannot fit produces a byte-specific stop and resume command.

Linux stop checks use the boot ID, process start time and exact command line from procfs, with the job lease matched against the database. Signals go through a process descriptor bound to the verified coordinator. Windows uses a verified creation time and command line with a token-bound cooperative stop. A replacement lease fences older coordinators out of publication and heartbeat writes. Schema 3 separately records candidate positions that exhausted checker limits, so reaching the last work unit can still leave a job with unevaluated candidates.

## Regression scope

The logarithm fixture produces 56 exact certificates from four work units. The recovered and unconstrained runs compare their serialized certificate contents and IDs, counts, full frontier memberships and final checkpoint. The interruption test stops after the first persisted coefficient rank and checks the resumed result against the unconstrained run. Independent certificate replay is exercised on both outputs. A separate fixture reproduces the case where reducing a batch is sufficient.

The operational tests use private databases and processes. They exercise all eight states, reports, HTTP dashboard data on loopback, detached launch, graceful stop and exact resume, dead PIDs, start-time mismatch, heartbeat expiry, and a stop refusal for an unrelated Python process. The tests exercise schema 1 and 2 read-only compatibility and rollback, and verify that the Phase 43 scheduler fingerprint can resume when the checker fingerprint agrees. The original Ubuntu databases and live checkout were outside the verification scope.

## Verification receipts

- Windows ran `python -B -m unittest discover -s scripts -p "test_arithmetic_*.py"`. Of 63 tests, 61 passed and two existing Linux-only tests skipped. The Windows cooperative stop and process-identity tests ran.
- Hail ran `python3 -B -m unittest discover -s scripts -p "test_arithmetic_*.py"` with 63 passes, zero failures and zero skips. Linux signal delivery used the actual procfs identity and process descriptor. Only changed files were overlaid on a scratch clone of `~/phase38-full-gate` at `9a22456`, whose arithmetic-engine baseline matched `f0bf225`. The scratch clone at `/tmp/phase44-engine-ops-test` was removed afterward.
- `PYTHONUTF8=1 python -B scripts/portal.py check --strict`, `node --check scripts/arithmetic_engine/dashboard.js`, and `git diff --check` passed.

[Arithmetic engine operations](../../docs/engine/operations.md) · [Migration and rollback](../../docs/engine/migration-and-rollback.md)
