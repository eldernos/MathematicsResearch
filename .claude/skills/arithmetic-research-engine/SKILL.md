---
name: arithmetic-research-engine
description: Query and independently replay arithmetic research certificates for classical constants, theorem families, and open problems. Use to inspect missing hypotheses, unfinished searches, exact thresholds, and proof-accessibility frontiers, or to submit an explicitly authorized bounded search request.
---

# Arithmetic research engine

Run the commands below from the repository root with Python 3.11 or later.

1. Locate the owner-configured source. `ARITHMETIC_ENGINE_DATA_DIR` points to permanent SQLite research data. `ARITHMETIC_ENGINE_API_URL` points to the owner's query service. When an API is configured, the CLI uses it by default. Use `--local` for direct catalogue reads. Run `python scripts/arithmetic_research_engine.py catalog` to see which databases are available. A missing source or unavailable database leaves coverage unknown. See the [configuration and harness guide](../../../docs/engine/agent-skill.md) for precedence and platform setup.
2. Query with `python scripts/arithmetic_research_engine.py query --target-constant BC-09 --theorem-family GF-283 --open-problem OP-11 --status certified --min-margin 1/16 --max-denom 1000 --normality-order 2`. Choose only the filters that apply. Names such as `"ln 2"` and adapter names also work. Thresholds use exact arithmetic, and the order filter means at least the specified order. Use `--replay-verified true` to find recorded replay receipts. Follow `next_cursor` with the same filters and sort.
3. Inspect `card ID --format markdown`, `jobs` and `frontiers` through the same CLI. Cite the card's mathematical scope, evidence label, missing hypotheses and any incomplete evaluation reasons. Distinguish an unevaluated candidate from a mathematical obstruction. The [query API reference](../../../docs/engine/query-api.md) describes equivalent HTTP calls and frontier comparability.
4. Export with `python scripts/arithmetic_research_engine.py export ID --output CERTIFICATE.json`. Run `python scripts/arithmetic_research_engine.py verify CERTIFICATE.json` independently against the recorded checker. Retain the certificate ID, checker hash, source revision and replay result. Treat stored rows and replay flags as leads until replay succeeds. State when a recorded checker or replayable payload is unavailable.
5. Submit `request-submit REQUEST.json` only when the owner has expressly authorized the search and enabled the queue. Use the bounded, allowlisted request format in the API reference. A queue receipt records a proposal for the owner to evaluate.

Use the read-only catalogue or query API for owner data. Never run writer, migration, ingestion or recovery commands against production databases. Report finite digit measurements as finite measurements and limiting conclusions only when the mathematical proof establishes them.
