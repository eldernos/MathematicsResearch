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
- `GET /api/v1/problems` groups counts by constant, theorem or adapter, and explicitly recorded open-problem ID. When present, `docs/benchmarks/open-problems.toml` can supply `[[problem]]` records with an `id` such as `OP-11` and descriptive fields. Use `problems` from the CLI.
- `GET /api/v1/jobs` reports recorded job status, enumeration progress and current or legacy evaluation receipts. `limit` caps each displayed receipt list per job. Counts include items beyond the cap. Use `jobs` without a database argument.
- `GET /api/v1/requests` lists authorized queue receipts. `POST /api/v1/requests` queues a bounded proposal. Use `request-list` or `request-submit REQUEST.json`. Both routes return 403 by default.

IDs in search results are catalogue IDs. The original verifier ID is also available as `certificate_id`. If that ID occurs in several databases, use the catalogue ID to select the exact source row. Incomplete evaluation receipts have catalogue IDs and may have inspectable inputs. Export requires an actual schema-1 certificate. The API carries recorded replay flags and original checker provenance. The standalone verifier checks the original payload against the recorded checker.

## Exact search

Filters combine with AND. URL-encode values when constructing a request.

- `target_constant` matches a `BC-*` identifier or a constant name, including `ln 2`. `theorem_family` matches a recorded theorem ID or an adapter. `open_problem` matches an explicitly attached `OP-*` ID.
- `status` accepts `certified`, `incomplete`, `obstructed` or `failed`. Cards retain the original engine status and evidence. A result can certify a finite identity and still list missing hypotheses for further conclusions.
- `replay_verified` accepts `true` or `false`. It filters stored replay evidence, including ingestion receipts. Use standalone replay to verify a claim independently.
- `min_margin` specifies the minimum recorded exact margin or guaranteed lower endpoint. Use a signed integer, terminating decimal or rational such as `1/16`. The index uses `Fraction`. An applicable margin can describe a finite window.
- `max_denom` is an inclusive integer ceiling on the recorded denominator. The index prefers an explicit result or witness denominator and uses a known input or prefix denominator where appropriate. `normality_order` is an inclusive minimum on the largest recorded normality or word-uniformity order. Refer to the card for its exact radix, starts, model and scope. Unknown metrics are excluded when filtered.
- `sort` accepts `id`, `margin`, `denom` and `normality_order`. Prefix `-` for descending order. Missing values come last and ties use the catalogue ID.
- `limit` defaults to 50 and accepts 1–200. Use `offset` or the returned `next_cursor` for the next page. Pass the same filters and sort with the cursor. A changed index or different filters produce a 409 and require a fresh query.

```sh
curl -G http://127.0.0.1:8764/api/v1/certificates \
  --data-urlencode "target_constant=ln 2" \
  --data-urlencode "min_margin=1/16" \
  --data-urlencode "max_denom=1000" \
  --data-urlencode "normality_order=2"
```

The proof-accessibility comparison uses verified conditions, missing conditions, open arithmetic obligations and supported conclusions. It compares profiles only inside the same objective, adapter, model, checker fingerprint and mathematical scope. Equal profiles share a representative with an equivalence count. Scope records include evidence, target, radix and applicable restrictions. No frontier rank establishes a mathematical claim beyond the corresponding certificate.

## Source and state isolation

The catalogue enumerates regular `.sqlite`, `.sqlite3` and `.db` files directly under the configured data directory. It rejects linked database files and sidecars. Paths in HTTP requests are opaque identifiers, and queries use fixed SQL with bound values. SQLite reads checkpointed files with `mode=ro&immutable=1`. When committed WAL frames may be pending, it copies the database and WAL to a private temporary directory, checks source file signatures again, and opens the copy with `mode=ro`. Unstable copies, active rollback journals and inaccessible files are reported as unavailable. The catalogue creates no source sidecars.

The index caches metadata and row counts by source file identity, modification time, size and sidecar change. It reindexes a changed database independently, persists summaries under the operational state directory when writable, and falls back to process memory. State stays outside the permanent data directory. The versioned API supports older and current physical table layouts by inspecting optional tables and columns. A newer or malformed certificate payload may have incomplete metadata or lack a replayable export.

The listener denies non-loopback binds unless `--allow-non-loopback` is supplied. The server has no built-in user authentication or TLS. Use loopback for queues. Expose read-only endpoints beyond loopback only within an owner-controlled access boundary.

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

The allowlist lives in [requests_queue.py](../../scripts/arithmetic_engine/requests_queue.py). Each request can specify at most 256 exact, explicit inputs and a wall budget of at most 300 seconds. The canonical exact JSON body determines the SHA-256 receipt ID. The first submission returns 201 and identical resubmissions return 200 with the same ID. Queue receipts are published atomically under `ARITHMETIC_ENGINE_STATE_DIR`. The service accepts adapter identifiers and data only, with no commands, SQL, code execution or automatic job dispatch. An authorized operator reviews the proposed inputs and applies the recorded caps on an isolated search run.
