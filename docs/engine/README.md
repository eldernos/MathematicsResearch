# Arithmetic research engine

The engine searches finitely specified arithmetic representation domains and saves independently replayable certificates in SQLite. Python 3.11 or later and Git are sufficient. Search and replay run locally without network or LLM calls.

## Trace a proof or replay a witness

The [offline proof index](proof/README.md) reads the registry, declarations, barriers and notes from a pinned source set. It uses a separate SQLite file. Start there for an implication or a finite replay. The search commands below use the original job store.

## Run a search

From the repository root, substitute your own database path if desired.

~~~sh
python scripts/arithmetic_research_engine.py adapters
python scripts/arithmetic_research_engine.py submit research.sqlite docs/engine/examples/regressions.json
python scripts/arithmetic_research_engine.py submit research.sqlite docs/engine/examples/logarithms.json
python scripts/arithmetic_research_engine.py submit research.sqlite docs/engine/examples/digit-discovery.json
python scripts/arithmetic_research_engine.py run research.sqlite --workers 2 --memory-mib 512 --disk-mib 128
python scripts/arithmetic_research_engine.py jobs research.sqlite
~~~

The regression job checks the Taylor, CC-01, four-node, six-node and twelve-node logarithm representations, Machin identities, BC-24 through BC-26, and scalar and joint quadratic digit laws. The other jobs search from bounds and discover candidates without consulting the fixture answers. Further examples cover a [two-coordinate digit law](examples/joint-discovery.json) and [Machin-type search](examples/machin.json).

Use the job ID from submission and a candidate ID from the report to export and check a result.

~~~sh
python scripts/arithmetic_research_engine.py report research.sqlite JOB_ID --config --limit 20
python scripts/arithmetic_research_engine.py query research.sqlite --limit 20
python scripts/arithmetic_research_engine.py export research.sqlite CANDIDATE_ID candidate.json
python scripts/arithmetic_research_engine.py verify candidate.json
~~~

The report shows the checkpoint, coverage, rejection counts, unresolved candidate identities and Pareto highlights. `query` (also `analyze`) scans all stored certificates, including handoff imports. Add `--job` to rank the candidates associated with one job. Each ranking includes exact intervals and the submitted representation parameters. It distinguishes native-clock and precision-normalized rates, finite windows, asymptotic limits and certified bounds. Queue priority is descending and ties follow submission order. With no job specified, the runner processes the pending queue as it stood at invocation. Use `--max-tasks` to stop at a reproducible checkpoint in the first selected job.

`report` and `query` also show the proof-accessibility frontier. Each entry gives an objective, scope, hypothesis vector, missing conditions and supported conclusions. For a classical value such as ln 2, a certified representation, a finite digit window and a carry formula can all be available while the limiting digit law remains open. The certificate identifies that outstanding obligation.

## Search domains

- **Rational logarithms.** Supply a positive rational as `"ln 17/12"`, a prime-exponent object such as `{"2":"1/2","3":"-1"}`, or an array of `[argument, weight]` pairs. The empty object denotes zero. The factorizer has a trial-divisor budget. A factorization beyond that budget stops with an explicit limit.
- **Alphabet and coefficients.** Supply explicit nodes *x* with 0 < |*x*| < 1. The generator can add all reduced *x* = *a*/*d* within inclusive numerator and denominator bounds, optionally with smooth *d* and smooth *d* + *a*. Candidate terms are weights times ln(1 + *x*). Choose inclusive support sizes, moment orders, and either explicit nonzero coefficients or a reduced numerator and denominator height box. Select `exact_order` to require a nonzero first unconstrained moment. The Vandermonde test excludes impossible support sizes.
- **Schedules and bands.** `slopes` enumerates common schedules. `schedules` adds exact slope vectors keyed by support size, in increasing node order. Each slope *s* uses cutoff floor(*sN*). `zero_bands` adds a rational linear equation at each specified positive prime-band coordinate. Include each right endpoint required by a whole-band claim. The certificate records the tested points. `evaluation` selects the radix, native clock *N*, shift, cutoff cap and matched-window cap. With `"enumeration_mode": "separated_cached"` a worker can reuse the support's exact identity and moment reduction across schedules.
- **Digit laws.** The `left` and optional `right` grids have one axis per parameter. The engine evaluates their ordered product over the listed radices. Each axis is an explicit list. Use named Euler and theta families or a `quadratic` family with custom integer branch parameters. Set word widths, stride and offset in `evaluation`. Scaling is reduced before checking coprimality with the radix. Scalar normality order refers to overlapping word starts at stride one. A larger stride gives the corresponding start-position progression. Each joint law concerns a pair of simultaneously observed coordinates.
- **Gaussian arctangents.** Specify rational argument nodes, targets `"pi"`, `"pi/4"` or a rational arctangent argument, maximum support and absolute nonzero integer coefficient bound. The exact verifier also accepts rational weights, with a cap on cleared exponents. Optional `cutoff` in direct verification measures a finite common Taylor prefix for nodes of modulus less than one.
- **Quadratic L-values.** Direct verification selects `target` from BC-24 through BC-26 and chooses `form` as `"native"` or, for BC-24/25, `"banded"`. The `cutoff` is the maximum native odd index and `prime_bound` bounds the finite congruence replay.

A bounded search certifies coverage of the specified domain. Resource limits and candidate-evaluation limits are reported alongside coverage. Search results carry their evidence classes and applicable theorem hypotheses. Normality of the classical logarithms remains open. Cross-provider AI review is not independent human peer review.

- **Direct and grid searches.** A `verify` job supplies explicit `adapter` and `input` records. A `grid` job supplies one `adapter`, optional `fixed` fields and an `axes` object. Each axis is a list of exact values. The same grid can vary targets, coefficient vectors, schedules or clock parameters. The [mixed-clock grid](examples/mixed-clocks-v2.json) varies coprime denominators, signed periodic coefficients, finite heads and exponent degrees. `minimum_normality_order` opts into exclusions proved for the requested order. Reports count the eliminated candidates and identify the theorems used. See also the [Phase 42 frontier and exclusion fixtures](examples/phase42-frontier.json) and the [Stern clock grid](examples/stern-discovery.json).
- **New arithmetic and law adapters.** The [adapter reference](capabilities.md) documents Gaussian and quadratic-field logs, BBP and polylogarithm representations, the eight Phase 42 replay surfaces, and which theorem hypotheses the engine can certify.

## Phase 44 examples

- [First-order balance](examples/phase44-first-order-balance.json) checks finite ln 2 carries, a rational modular pairing and a factorial-pair construction of exact order one.
- [Finite-family sieve](examples/phase44-finite-family-sieve.json) allocates binary ln 2 rays, verifies a staggered reset and measures a rational collective carry witness.
- [Order extension](examples/phase44-order-extension.json) compares stationary extensions across radices, checks periodic word counts and evaluates an algebraic polynomial phase.
- [Broad logarithm search](examples/phase44-broad-log-search.json) searches eight-node rational supports with three cutoff groups and certifies inconsistent systems.
- [Overnight suite](examples/phase44-overnight-suite.json) submits separate balance, order-extension, polynomial-phase and log jobs to one priority queue. See the [Ubuntu launch guide](operations.md#launch-a-suite-on-ubuntu).

## Import a sealed snapshot

Supply a SQLite backup produced on the source system, then import it into a separate research database. For a database you control, the `snapshot` command uses SQLite's online backup API. Copy the published snapshot file to the import machine after the backup completes.

~~~sh
python scripts/arithmetic_research_engine.py snapshot local-run.sqlite sealed.sqlite
python scripts/arithmetic_research_engine.py ingest-snapshot sealed.sqlite handoff.sqlite --limit 10
~~~

An import reconstructs each certificate from its exact inputs. It records the original job configuration and source revision, adds compatible candidates to the destination frontier once, and prints a JSON handoff. Use `--job` to narrow the import. The handoff reports the source cursor as provenance. Refer to [migration and rollback](migration-and-rollback.md) for historical source handling and recovery.

## Deployment and recovery

Use a dedicated local machine for sustained searches. Start with two workers, 512 MiB total runner memory and a 128 MiB SQLite budget. Run one coordinator per local database for predictable resource use. [Operations](operations.md) covers background jobs, dashboard listeners, status and resource reports, graceful stops, and migration of old checkpoints.

~~~sh
python3 scripts/arithmetic_research_engine.py ops start research.sqlite docs/engine/examples/ln2-grind.json \
  --workers 2 --memory-mib 512 --disk-mib 128
python3 scripts/arithmetic_research_engine.py ops ps
python3 scripts/arithmetic_research_engine.py status research.sqlite JOB_ID
python3 scripts/arithmetic_research_engine.py ops stop --job JOB_ID
python3 scripts/arithmetic_research_engine.py ops resume research.sqlite --job JOB_ID
~~~

Each transaction commits certificates and frontier updates with the corresponding work-unit cursor or coefficient rank. An exhausted certificate allowance reduces the batch and then checkpoints a single unit in bounded chunks. An indivisible certificate larger than the allowance produces a `resource_limited` report with the byte count and a resume command. Exit code 3 indicates a paused or resource-limited job or a fully enumerated domain with unevaluated candidates. Exit code 130 indicates an interrupt.

Use `retry-incomplete research.sqlite --job JOB_ID --max-half-period 250000` for a saved theta evaluation. It reruns the saved inputs and leaves the enumeration cursor at its committed position. [Operations](operations.md)

Hail is appropriate for a short isolated smoke test with one worker, low scheduling priority and explicit memory and disk caps. Sustained deployment on Hail should be scheduled around Lean, with an assigned CPU or cgroup and its own data directory. The engine runs from the Python sources and a separate SQLite database. For example, in an isolated Hail checkout with an assigned CPU:

~~~sh
nice -n 15 taskset -c 15 python3 scripts/arithmetic_research_engine.py run research.sqlite \
  --workers 1 --memory-mib 256 --disk-mib 64
~~~

Use the assigned CPU number in place of 15. For durable storage, back up a stopped database or use SQLite's backup API.

## Watch an ln 2 run locally

The dashboard reads committed certificates and plots the two binary denominator costs per bit of actual precision. The dashed line shows the search's own two-dimensional frontier. The solid line includes the reference fixtures when supplied. Select a point to inspect its schedule and download the certificate. Bound-only profiles are outside this chart's comparison scope.

~~~sh
python scripts/arithmetic_research_engine.py submit research.sqlite docs/engine/examples/ln2-grind.json
python scripts/arithmetic_research_engine.py dashboard research.sqlite JOB_ID
~~~

Open [the dashboard](http://127.0.0.1:8765/) while the search runs in another terminal. Add --references SEED_JOB_ID for a separate job with the five ln 2 regression fixtures. The browser refreshes every five seconds. For an owner-controlled database, pass `--recover-journal` so SQLite can recover an interrupted transaction even when the engine is stopped. The dashboard still runs query-only SQL. The dashboard reads SQLite in short batches and releases the read lock before processing the certificates. After startup, it may take several refreshes to display every certificate already in the database.

For a multi-worker run, serve the coordinator's published snapshot. The browser can read progress and download the plotted certificates while the engine commits. Add the same --references job to the producer using --dashboard-references SEED_JOB_ID if desired.

~~~sh
python scripts/arithmetic_research_engine.py run research.sqlite --job JOB_ID --workers 4 --publish-dashboard frontier.live.json
python scripts/arithmetic_research_engine.py dashboard research.sqlite JOB_ID --published-snapshot frontier.live.json
~~~

If the database and dashboard are on Hail, bind the dashboard there to loopback and forward the same port from the local machine.

~~~sh
ssh -N -L 127.0.0.1:8765:127.0.0.1:8765 hail
~~~

The shipped grind configuration covers 1,071,612 work units across a bounded dyadic alphabet, support sizes up to three and multiple rational schedules. Its progress count refers to support, schedule and moment cases. Use an explicit time limit and one low-priority worker on a shared machine.

## Reproduce benchmark timings

~~~sh
python scripts/benchmark_arithmetic_engine.py --workers 1 2
python scripts/benchmark_arithmetic_engine.py --profile logarithms
python -m unittest discover -s scripts -p 'test_arithmetic_engine.py'
~~~

Run Linux checks on Hail from Windows, as specified by the repository build policy. The benchmark uses fresh databases, measures execution including worker startup and storage, and asserts that candidate IDs, frontier entries and counters match across worker counts. The profile runs only the mathematical work units.

[Architecture, schema and adapter guide](architecture.md) · [Performance and verification receipt](verification.md) · [Arithmetic Research Explorer specification](explorer-ui-spec.md)
