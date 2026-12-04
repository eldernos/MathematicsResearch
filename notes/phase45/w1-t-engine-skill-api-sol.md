# Phase 45 Wave 1 · Shared arithmetic research engine

Campaign IX exposes the arithmetic engine through a repo-local Codex and Claude Code skill, a multi-database research catalogue, and a versioned HTTP API. Campaign XIV V4 exercises the shared interface and its boundaries with production-shaped fixtures.

- The catalogue reads Phase 43 candidate rows and Phase 44 provenance, job runtime and incomplete evaluation tables. It preserves checker and ingestion provenance. The existing sealed-snapshot ingestion path continues to own certificate reissuance after replay.
- A source with pending WAL frames is read through a private copy. A checkpointed database is opened read-only with sidecar creation disabled. Indexing uses file signatures and per-database row counts, with a cache under operational state.
- Exact rational comparisons use Python fractions. Proof-accessibility comparisons use the existing hypothesis order within compatible objectives, model families and mathematical scopes.
- Certificate cards carry the original evidence label, hypotheses, precise failed evaluation reasons when available, and the independent verifier command. A receipt without a certificate payload stays visible through the catalogue and job status.
- Queue proposals are opt-in, bounded, deduplicated and held under operational state. Search execution remains an owner operation.

The regression fixtures establish interface and storage behavior. A compatibility smoke check on Hail indexed 2,070 certificates from temporary copies of two schema-2 production databases, with zero unreadable rows. The production files were only copied. These checks supply no mathematical evidence about classical constants. Cross-provider AI review is not independent human peer review.

All 124 arithmetic engine tests passed on Hail with `python3 -m unittest discover -s scripts -p "test_arithmetic*.py"`. The 12 shared-interface tests also passed on Windows, and both skill manifests passed frontmatter validation.

[Skill setup](../../docs/engine/agent-skill.md) · [API contract](../../docs/engine/query-api.md) · [Regression tests](../../scripts/test_arithmetic_api_skill.py)
