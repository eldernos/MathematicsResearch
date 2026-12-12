# Phase 45 adaptive arithmetic suite

The Python template emits an exact JSON manifest. It includes a baseline search spanning all six Track S adapters and a single adaptive pass. The suite is designed for a dedicated scratch directory on Ubuntu or Hail. Its checkpoints and certificates use the normal engine SQLite schema. [Track S proof and evidence notes](../../notes/phase45/w2-s-search-adapters-sol.md)

Render the manifest from a checkout with Python 3.11 or later. This command only prints JSON.

```bash
PYTHONPATH=scripts python3 -m arithmetic_engine.phase45_suites
```

## Search and resource limits

- S1 varies radix, degree and coefficient tuples. It evaluates cyclic words for rational phases and algebraic cylinder volumes for the supported irrational phases. It stops at the first exact contrast, a word-size cap, or a strip-vertex budget.
- S2 varies the radix and divisibility periods. A follow-up appends one period using the declared continuation and increases word width when the common discrepancy enclosure is wider than `1/16`.
- S3 varies the binary logarithm sample and guard order, and includes a rational collective-carry instance in base 3. It raises the moment order and exit lookahead when a guard or exit remains unresolved.
- S4 evaluates finite carry windows in ternary and composite observation radices. A follow-up advances one Stoneham level for ternary blocks or unresolved words.
- S5 compares periodic shifts and weights, including the dense factorial-minus-one series and a squared-index subseries. A finite denominator exclusion in a dense run triggers one longer sample.
- S6 samples structured supports of sizes 9 through 12. A follow-up raises the free-variable visit cap when the small pass leaves part of the declared coefficient grid unvisited.

`phase45_suites.py` fixes one worker, 512 MiB of virtual address space, 200 CPU seconds, 300 wall seconds, a 64 MiB SQLite budget, and 128 evaluations per invocation. Individual certificates must be smaller than 1 MiB. The runner commits one work unit at a time. Resource-limited evaluations are recorded as unevaluated receipts. `complete` indicates that the finite schedule was enumerated. The per-job `status` and `stats` show whether every candidate was evaluated.

## Scratch execution and resume

For an authorized scratch run, use a clean checkout at the intended commit and a private directory directly below `/tmp`.

```bash
suite_dir=$(mktemp -d /tmp/phase45-suite.XXXXXXXX)
PYTHONPATH=scripts python3 -m arithmetic_engine.phase45_suites --scratch "$suite_dir"
```

Use the same command, directory, and commit to resume after interruption. `--max-tasks` can lower the work per invocation without changing the manifest. Registration binds the job to its original checker fingerprint, Git revision and suite execution hash. Reusing the directory from another source revision fails before the writer opens. The baseline and the follow-up plan are deterministic, and checkpoint publication is transactional. If interruption occurs during initial database creation before provenance is committed, start with a fresh scratch directory.

The template opens only `phase45.sqlite` under the supplied scratch directory. It never reads service configuration or the production catalogue to choose work. Inspect results with the catalogue in read-only mode by setting its data directory to the scratch directory and using a separate catalogue state directory. Export and replay certificates from the recorded checkout. [Query API and certificate replay](query-api.md)
