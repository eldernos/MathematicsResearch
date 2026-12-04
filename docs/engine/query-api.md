# Arithmetic research query API

Serve the versioned API from the repository root.

```sh
python scripts/arithmetic_research_engine.py api-serve --data-dir ~/NormalitySearch
```

The default origin is `http://127.0.0.1:8764`. The dashboard also serves these routes on its existing loopback port. See [the skill guide](agent-skill.md) for the configuration and portable commands.

## Routes

- `GET /api/v1/health` reports the API version, source read-only policy and whether requests are enabled.
- `GET /api/v1/databases` lists source filenames, availability, SQLite schema versions and counts. `catalog` is the CLI equivalent.
- `GET /api/v1/certificates` returns indexed matches and pagination metadata. Use `query` from the CLI.
- `GET /api/v1/certificates/ID` returns the full research card. Use `card ID --format markdown` for Markdown or omit the format flag for JSON.
- `GET /api/v1/certificates/ID/export` returns standalone verifier JSON. Save it as `CERTIFICATE.json` and run `python scripts/arithmetic_research_engine.py verify CERTIFICATE.json`. The equivalent CLI export is `export ID --output CERTIFICATE.json`.
- `GET /api/v1/frontiers` returns proof-accessibility frontiers. Filter with `objective` and cap displayed rows per objective with `limit`. Use `frontiers --objective OBJECTIVE` from the CLI.
- `GET /api/v1/problems` groups counts by constant, theorem or adapter, and explicitly recorded open-problem ID. `open_problem_registry` exposes the tracked `EOP-*` records from `docs/benchmarks/open-problems.toml`, including those with zero matching certificates. `missing_hypothesis_counts` counts certificates per distinct recorded hypothesis, both across the catalogue and within each group. Use `problems` from the CLI.
- `GET /api/v1/jobs` reports recorded job status, enumeration progress and current or legacy evaluation receipts. `limit` caps each displayed receipt list per job. The sum of `incomplete_evaluation_counts` equals `incomplete_evaluation_count` and includes aggregate-only reasons with no per-candidate details. Receipts expose `d` when the input records it. A job referenced by a receipt or runtime row without a job record has `job_row_missing: true`.
- `GET /api/v1/requests` lists authorized queue receipts. `POST /api/v1/requests` queues a bounded proposal. Use `request-list` or `request-submit REQUEST.json`. Both methods return 403 by default. `GET /api/v1/requests/schema` lists the allowed adapters, their top-level input fields and queue limits.

The `id` in search results is a 64-character lowercase hexadecimal catalogue ID. The original verifier ID is available as `certificate_id`. Card and export accept either kind of ID or a unique prefix of at least eight lowercase hexadecimal characters. An ambiguous prefix returns 409. Use the full catalogue ID for copies in different databases. Incomplete evaluation receipts have catalogue IDs and may have inspectable inputs. Export requires a schema-1 certificate.

Standalone `verify` takes the exported JSON file and reports the verifier ID, result status, active `checker_sha256` and recorded `source_revision`. It also reports `recorded_checker_sha256` and whether it used a supported historical checker in compatibility mode.

## Exact search

Filters combine with AND. URL-encode values when constructing a request.

- `target_constant` matches a `BC-*` identifier or a constant name, including `ln 2`. `theorem_family` matches a recorded theorem ID or an adapter. `open_problem` accepts a registered or explicitly recorded `EOP-*` or `OP-*` identifier. Adapters attach their certificates through metadata such as `result.open_problem_ids`. A registry entry alone contributes zero certificate matches.
- `status` accepts `certified`, `incomplete`, `obstructed`, `failed` or `unclassified`. Cards retain the original engine status and evidence. A result can certify a finite identity and still list missing hypotheses for further conclusions.
- `replay_verified` accepts `true` or `false`. It filters stored replay evidence, including ingestion receipts. Use standalone replay to verify a claim independently.
- `min_margin` applies an inclusive threshold to the explicit result margin when available. Otherwise the catalogue uses the smallest applicable exact margin or lower endpoint. Use a signed integer, terminating decimal or rational such as `1/16`. An applicable margin can describe a finite window.
- `max_denom` is an inclusive integer ceiling on the recorded denominator. The index prefers an explicit result or witness denominator and uses a known input or prefix denominator where appropriate. `normality_order` is an inclusive minimum on the largest recorded normality or word-uniformity order. HTTP also accepts the legacy aliases `min_normality_order` and `normality_order%3E`. The card indicates whether its order is a lower bound and carries the radix, starts, model and scope. Unknown metrics are excluded when filtered.
- `sort` accepts `id`, `margin`, `denom` and `normality_order`. Prefix `-` for descending order, using the equals form in the CLI, for example `--sort=-normality_order`. Missing values come last and ties use the catalogue ID.
- `limit` defaults to 50 and accepts 1–200. Use `offset` or the returned `next_cursor` for the next page. Pass the same filters and sort with the cursor. A changed index or different filters produce a 409 and require a fresh query.

```sh
curl -G http://127.0.0.1:8764/api/v1/certificates \
  --data-urlencode "target_constant=ln 2" \
  --data-urlencode "min_margin=1/16" \
  --data-urlencode "max_denom=1000" \
  --data-urlencode "normality_order=2"
```

The frontier derives proof-accessibility profiles from the certificate input and result. It compares profiles within the same objective, adapter, model, checker fingerprint and mathematical scope. Equal profiles share a representative with an equivalence count and that representative's recorded `replay_verified` flag. `skipped_certificate_count` counts certificates that could not be decoded or profiled. Consult the certificate and replay it before relying on its mathematical claims.

## Source and state isolation

The catalogue enumerates regular `.sqlite`, `.sqlite3` and `.db` files directly under the configured data directory. It rejects symlinks, junctions, reparse points and hard links for database files and sidecars. Paths in HTTP requests are opaque identifiers, and queries use fixed SQL with bound values. SQLite reads checkpointed files with `mode=ro&immutable=1`. When committed WAL frames may be pending, each direct source read copies the full database and WAL to a private temporary directory, checks source file signatures again, and opens the copy with `mode=ro`. On a large live source, repeated card, export, job and frontier reads can incur that copy cost. Unstable copies, active rollback journals and inaccessible files are reported as unavailable. The catalogue creates no source sidecars.

The index caches metadata and row counts by source file identity, modification time, size and sidecar change. It reindexes a changed database independently, persists checksummed summaries under the operational state directory when writable, and falls back to process memory. A positive replay flag from disk is corroborated against the source database. State stays outside the permanent data directory. The versioned API supports older and current physical table layouts by inspecting optional tables and columns. A newer or malformed certificate payload may have incomplete metadata or lack a replayable export.

The listener denies non-loopback binds unless `--allow-non-loopback` is supplied. Connect by numeric address on a non-loopback listener. For a wildcard bind, the Host header can name the local numeric interface through which the connection arrived. The standalone listener caps simultaneous connections at 16. The shared API routes cap concurrent processing at 16 and time out stalled request body reads. The CLI HTTP client reads at most 32 MiB per response. Use loopback for queues. Expose read-only endpoints beyond loopback only within an owner-controlled access boundary with any required authentication and TLS.

## Requests

The operator must opt in with `--allow-requests` or `ARITHMETIC_ENGINE_ALLOW_REQUESTS=1`. Only a loopback listener can expose the request queue. HTTP submission accepts `application/json` from API clients. The body cap is 65,536 bytes.

```json
{
  "adapter": "rational-log",
  "inputs": [{"target": "ln 2", "nodes": ["-1/2"], "coefficients": [-1], "slopes": [1], "N": 8}],
  "max_candidates": 1,
  "max_wall_seconds": 30
}
```

Each request can specify at most 256 input objects and a wall budget of at most 300 seconds. The service checks exact JSON and the adapter's required and allowed top-level fields. An authorized operator checks mathematical inputs and applies the recorded caps during a separately run search. Invalid input, including an adapter outside the allowlist, returns 400 with the validation error. [Adapter allowlist and field rules](../../scripts/arithmetic_engine/requests_queue.py)

The canonical exact JSON body determines the SHA-256 receipt ID. The first submission returns 201 and identical resubmissions return 200 with the same ID, including when the queue is full. The queue publishes receipts atomically under `ARITHMETIC_ENGINE_STATE_DIR` and returns 507 for new requests beyond 512 receipts or 4 MiB of receipt files.

Listing uses `limit` (1–50, default 25) and `offset` (0–512, default 0). Follow `next_offset` until it is null. Slots are sorted by receipt ID and include any unreadable receipts in `unreadable_receipt_ids`. The equivalent CLI flags are `request-list --limit 25 --offset 0`. If the queue changes while listing, start over for a consistent scan.
