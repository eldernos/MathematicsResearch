# Phase 45 Review R3 · Track T (`W1-T`) skill and API audit

Reviewer: `claude-sonnet-5-5` (high effort), acting as the cross-provider reviewer for the Sol-built Track T.
Subject commit: `c40d004` ("Expose arithmetic search as a shared agent research capability"), worktree clean at review start.
Scope: the skill manifests, `docs/engine/{agent-skill,query-api}.md`, `scripts/arithmetic_engine/{config,catalogue,api,requests_queue,cli,dashboard}.py` (plus `verifier.py`, `proof_accessibility.py` and `sqlite_access.py` where the audited code calls into them), `scripts/test_arithmetic_api_skill.py` and `notes/phase45/w1-t-engine-skill-api-sol.md`.
No audited file was modified. Probe scripts and every scratch database lived in fresh temporary directories. `/home/eldernos/NormalitySearch/` and `MathematicsResearch-arithmetic-engine` were not touched. No host other than this Windows 11 machine (Python 3.13.13) was used.

## Verdict

**Accept with two Moderate findings and several Minor ones. No Critical finding.**

The security perimeter holds under every attack I tried: loopback binding, the default-deny write path, link and traversal rejection, bound-parameter SQL, zero source sidecars and zero source mtime changes, and a queue that never executes anything. The independent replay path works from a clean environment and rejects tampered and foreign-checker certificates.

The two Moderate findings are epistemic and operational:

1. The indexed `margin` can overstate what a certificate recorded, so `--min-margin` can admit a certificate that explicitly records a lower margin (M1).
2. The request queue has per-request caps but no aggregate cap, and `GET /api/v1/requests` is unbounded (M2).

Neither blocks the Track T claims as worded. M1 should be fixed, or the `margin` semantics documented, before an agent uses `--min-margin` to support a mathematical statement.

**Cross-provider AI review is not independent human peer review.** Everything below is one model's reading plus runtime probes. It does not substitute for human inspection of the code or a security audit.

## Evidence run

| Check | Result |
|---|---|
| `python -m unittest discover -s scripts -p "test_arithmetic*.py"` | 124 tests, OK, 2 skipped, 351 s on Windows |
| `test_arithmetic_api_skill.py` alone, verbose | 12 of 12 pass. The symlink test ran and was not skipped, because symlinks are available on this host |
| Scratch probes (`probe1`–`probe7`, outside the repo) | Results in the sections below |

The two skips are in other suites. I did not identify them and they are not Track T tests.

## Security and isolation (`V4`, `T2`, `T5`)

Verified clean, each by a runtime probe unless marked "code reading":

- **Read-only default.** With requests not enabled, `POST` and `GET /api/v1/requests` both return 403 through `ResearchAPI` and through a live loopback server. A client-side `request-submit` returns `HTTP 403: request queue requires explicit permission`. `PUT` and `DELETE` return 501, and `POST /api/v1/certificates` returns 405. The 403 is issued before the request body is read.
- **Loopback.** `api-serve --host 0.0.0.0` is refused without `--allow-non-loopback`. `create_server` also refuses a non-loopback listener when requests are enabled. The dashboard hard-codes `127.0.0.1`. The Host header is validated, which gives DNS-rebinding protection: `evil.example` and a wrong port return 400, while `localhost` and `127.0.0.1:<port>` return 200.
- **Browser write protection.** `POST` with an `Origin` header or `Sec-Fetch-Site: cross-site` returns 403. `text/plain` and form content types return 415. `Transfer-Encoding: chunked` returns 400, and a `Content-Length` of 70000 returns 413.
- **Path and identifier handling.**
  - Certificate IDs must match `[0-9a-f]{64}`.
  - `%2e%2e`, `/../`, `//`, `\`, `#` and a request target over 8 KiB all return 400 or 404.
  - Repeated parameters, more than 24 parameters, malformed percent-encoding and invalid UTF-8 return 400.
  - Database names are never taken from the client. The catalogue enumerates only direct children of the data directory.
  - A symlink named `sym.db` and a junction named `evil.db` are listed as `unavailable` and never opened.
  - A junction substituted for `research-requests-v1`, and a state directory reached through a junction into the data directory, are both rejected. The junction target stayed empty.
  - `export --output` uses `open(..., "x")`, so it never overwrites. It also refuses a destination inside the data directory.
- **SQL.** Every statement uses fixed text with bound values. The only f-strings are `PRAGMA busy_timeout` with an integer and `main.{table}` with literal internal table names (code reading). `target_constant="'; DROP TABLE candidates;--"` returned 0 rows and the candidate count stayed 3.
- **Query-parameter DoS.** Every parameter is bounded: limit 1–200, rationals at most 256 digits plus 256 fractional digits, text at most 256 characters, offset at most 10^15. All maximal values were accepted without delay. All out-of-range, `NaN`, `1e3`, `1/0`, 257-digit and negative values were rejected.
- **Zero sidecars, zero mtime change.**
  - Plain rollback-mode database: every read endpoint left size, mtime in nanoseconds and SHA-256 unchanged, and the directory listing stayed exactly `['a.sqlite']`.
  - WAL database with an open writer and 24,752 bytes of uncommitted-to-main WAL frames: the catalogue indexed it, ran `frontiers` and `jobs`, and size, mtime and hash of the `.sqlite`, `-wal` and `-shm` files were identical afterwards. No new file appeared.
  - No `arithmetic-catalogue-*` temporary directory was left behind.
  - The index cache is written only under the state directory.
- **No code execution.** The queue stores validated JSON under an operational state directory and nothing consumes it in this code. Code-like strings, SQL and shell metacharacters in `inputs` were stored as inert data. The request body cap is 65,536 bytes. Duplicate JSON keys, floats, `NaN`, bad UTF-8 and nesting that would hit the recursion limit were all rejected as `request body must contain exact UTF-8 JSON`. The 64 KiB cap bound the 100,000-deep case.
- **Allowlist and caps.**
  - An unknown adapter, an extra key, a boolean `max_candidates`, `max_wall_seconds` of 301 and 257 inputs were all rejected.
  - The first submission returns 201. A request that differs only in key order deduplicates to the same SHA-256 ID and returns 200 with `duplicate: true`.
  - Receipts are published by hard link. No `.request-*` temporary file was left behind.
  - A 64,000-digit integer submitted with the digit limit disabled (as `cli.main` does) was handled in 0.04 s.

### Findings

**M2 · Moderate · Queue has no aggregate cap and the list endpoint is unbounded.**
Only the per-request caps exist (256 inputs, 300 s, 64 KiB). I submitted 303 distinct 50 KB requests. `GET /api/v1/requests`, and `request-list`, then returned one response of 15,125,397 bytes, and the server read every receipt to build it. There is no cap on receipt count or total bytes, no pagination, and no rate limit. The queue is opt-in and loopback-only, which limits exposure to local processes and to an agent that loops on `request-submit`. The `query-api.md` claim "bounded, deduplicated" is true per request and false for the queue as a whole.
Recommendation: add a maximum receipt count and total byte budget, return 429 or 507 beyond them, and paginate `request-list`.

**m1 · Minor · Receipt poisoning.**
An empty `<hex>.json` (what a crash between `link` and the data reaching disk could leave, since nothing is fsynced) makes `list()` raise `JSONDecodeError`, which becomes a 400 for every listing. Re-submitting that exact request then fails permanently with `existing request receipt differs from the submitted request`. A directory named `<hex>.json` also breaks the listing. Recommendation: fsync before linking, and have the listing skip and report unreadable receipts.

**m2 · Minor · The state-directory index cache is trusted without authentication.**
I edited the cache so one row had `replay_verified: true`, and `?replay_verified=true` returned it (total 1, against 0 before the edit). Deleting `target_constants` from a cached row made `GET /api/v1/certificates` return `404 unknown certificate`, because `handle_http` maps every `KeyError` to 404. Writing to the state directory is already inside the owner's trust boundary, so this is not an escalation. It does mean a stale or corrupt cache silently inflates replay evidence, or produces a misleading 404. Recommendation: add an integrity check (a digest bound to the source signature) or validate required row keys on load. Do not map unrelated `KeyError`s to 404.

**m3 · Minor · Hard links to databases outside the data directory are not detected.**
`plain_file` rejects symlinks and reparse points but cannot see hard links. A hard link to a database stored elsewhere was listed as `available`. The reads stay read-only, and creating the link needs write access to the data directory. The "linked database files are rejected" claim in `query-api.md` therefore covers symlinks, junctions and reparse points only.

**m4 · Minor · The dashboard handler has no socket timeout, and neither server caps threads.**
`create_server`'s handler sets `timeout = 10`. The dashboard handler (`dashboard.py:336`) sets none, so with `--allow-requests` a `POST` that declares a `Content-Length` and then stalls holds a thread indefinitely. It is loopback-only, so the impact is local. `ThreadingHTTPServer` has no thread cap in either server.

**m5 · Minor · Read-amplification when a source has pending WAL frames.**
`read_source` copies the whole database and its WAL to a temporary directory on every `card`, `export`, `jobs` and `frontiers` call (code reading, not measured). A large live database makes each of these a full-file copy under the system temporary directory. The temporary-directory overlap check is good. The documentation does not mention the cost.

**m6 · Minor · `api-serve --port 99999` prints a raw `OverflowError` traceback.**
This is cosmetic.

**m7 · Minor · Non-loopback use is nearly unusable.**
The Host check accepts only the exact bind address (plus `localhost` for loopback). A server bound to `0.0.0.0` rejects clients that name a real interface address or a DNS name. This is conservative and partly documented. `request_api` also accepts any `api_url` host and reads the response without a size bound. Both are owner configuration.

## Mathematical and epistemic exactness (`T3`, `T8`, `T9`)

Verified:

- **Rational filtering is exact.** `exact()` accepts only an integer, `numerator/denominator` or a terminating decimal of at most 256 digits. Exponent forms (`1e3`), `NaN`, floats and booleans are rejected. Values become `Fraction`, and both `min_margin` and `max_denom` compare with `Fraction`.
  - Probe: a stored margin of `10000000000000000000001/10000000000000000000000` (1 + 10⁻²²) is returned by `min_margin=1`, by `1.0000000000000000000001` (equal) and by `0.99999999999999999999999` (below). The 22-decimal values would collapse under a float.
  - A stored raw JSON float (`0.5`) is rejected by `decode` (`reject_inexact`), and that row is counted in `unreadable_count`. It is not coerced.
  - Margins are stored as strings. `sort=margin` and `sort=-margin` compare by `Fraction`, with missing values last and ties broken by catalogue ID.
- **Honest incompleteness on cards.**
  - A receipt with no certificate renders as `incomplete`, evidence `Open`, `Missing hypotheses: null`, `Verified hypotheses: []`, `Replay: unverified`, `command: null`, with the recorded failure reason (`ran out of memory`) in `Incomplete evaluation reasons`.
  - `export` of a receipt exits 2 with `this row has no certificate in the supported replay schema`.
  - A real certificate shows `missing_hypotheses: ["a distributional theorem for the complete logarithm"]`, scope "Finite certificate", and the `status=certified` label does not hide that.
  - Unknown metrics are excluded from filters and are `null` on the card.
- **Jobs.** The status `domain_enumerated_unevaluated` is derived when the cursor equals the total, the job is complete, and receipts, legacy deferred rows or unevaluated stats exist. `evaluation_completed` is false in that case, so exhausted enumeration and finished evaluation are kept separate (code reading only; I did not construct a job fixture for this state).
- **Frontiers do not mix model families.** The comparison key is `(adapter, checker, model, scope)`, and the scope carries target, radix, starts, stride, order and finite domain. Two otherwise identical `rational-log` certificates with `b=2` and `b=3` landed in separate comparison groups (radix 2 and 3) for all four objectives. A certificate with no recorded checker hash becomes its own singleton group and is never compared (code reading).
- **Export replays independently.**
  - `export <catalogue id> --output CERT.json`, then `verify CERT.json` from a different working directory with every `ARITHMETIC_*` variable removed: exit 0, `status: verified`.
  - The same export through a live `api-serve` subprocess was byte-identical to the local export.
  - A certificate with `result.status` edited exits 2 with `certificate differs from exact replay`.
  - A certificate with a foreign `checker_sha256` exits 2 with `certificate requires its recorded checker source`.

Findings:

**M1 · Moderate · The indexed `margin` is the maximum over heterogeneous margin sources and can overstate the recorded margin.**
`result_metrics` collects the certificate's explicit `result.margin` and every `signed_precision_minus_clearing_margin` metric, then stores `max(margins)`. `min_margin` and the card's `exact_bounds.margin` use that single value.
Probe: I stored a certificate whose `result.margin` is `"-1"`. The catalogue reported `margin: "0"`, and `min_margin=0` returned it, although the certificate records a margin of −1.
A real `rational-log` certificate already carries two margin-type metrics, `matched_window_minus_shifted_clearing` and `actual_precision_floor_minus_unshifted_clearing`. If they ever differ, the card shows the larger without saying which quantity it is or that another source disagrees.
The documentation says `min_margin` is "the minimum recorded exact margin or guaranteed lower endpoint". Taking the maximum across several definitions, silently overriding an explicit value, is the opposite of conservative. `normality_order` has the same pattern (the largest of several recorded orders). Its documentation says so, but it still does not carry the radix, starts and model on the card's bounds.
Recommendation: index the explicit `result.margin` when present, otherwise the minimum over applicable metrics. Alternatively, store each metric name and value, filter on any one metric by name, and show the source metric beside `exact_bounds`.

**m8 · Minor · Orphan receipts are invisible in `/api/v1/jobs`.**
Jobs are enumerated from the `jobs` table. An `incomplete_evaluations` row whose `job_id` has no `jobs` row appears in `query` and in its card, but the receipt is attached to no job in `/api/v1/jobs`, which returned an empty list. The schema declares the foreign key, and SQLite does not enforce it unless `PRAGMA foreign_keys=ON`. Snapshots or ingested copies may therefore contain orphans. Recommendation: list jobs referenced by receipts or runtime rows even when the `jobs` row is missing, with a `job_row_missing` flag.

**m9 · Minor · Silent omissions in frontiers.**
In `frontiers()`, a certificate whose profile construction raises one of the `BAD_ROW` exceptions is skipped without being counted. `unreadable_count` only covers rows that fail to decode. The frontier also lists unreplayed rows beside replayed ones with no replay flag, and it trusts the recorded `proof_accessibility` field. The documentation does say that no frontier rank establishes a mathematical claim, so this is Minor.

**m10 · Minor · The `max_candidates` and "exact, explicit inputs" wording overstates validation.**
`validate()` checks only that each input is a JSON object, which `decode` already restricts to exact scalars. An input such as `{"x": "A…(60000)"}` was accepted. Nothing validates inputs against an adapter schema. The documentation's "at most 256 exact, explicit inputs" should say "JSON objects of exact scalars, unvalidated against the adapter."

**m11 · Minor · `normality_order>` and `min_normality_order` are accepted aliases not listed in `query-api.md`.**
`normality_order>=2` parses as the key `normality_order>`. Harmless, but it is undocumented API surface.

## Skill discoverability and usability (`T1`, `T6`)

Verified:

- Both manifests are tracked regular files (`git ls-files -s` shows identical blob `6634d5c…`, mode 100644) at `.agents/skills/arithmetic-research-engine/SKILL.md` and `.claude/skills/arithmetic-research-engine/SKILL.md`. They are byte-identical, 2,870 bytes.
- The frontmatter is `name: arithmetic-research-engine` (matches the directory) and a one-sentence `description` that states both what the skill does and when to use it. These are the required fields for both harnesses, and no unsupported keys are present. `../../../docs/engine/…` resolves to the repository root from either location. The test asserts this.
- **No machine-specific paths.** A search of the skills, `docs/engine/`, `config.py`, `catalogue.py`, `api.py` and `requests_queue.py` for `eldernos`, `chaos`, `/home/` and `C:\` found nothing. Paths are `~`-relative or environment-derived. The default data directory name `~/NormalitySearch` is an owner convention but not an absolute path.
- **Every command in the skill ran successfully from the repository root** against a scratch fixture, in a clean environment except for the intended `ARITHMETIC_ENGINE_DATA_DIR`/`ARITHMETIC_ENGINE_STATE_DIR`:
  - `catalog`.
  - The full example `query` line, with all filters and `--normality-order 2`, exit 0 (zero matches on the fixture, which is the correct answer).
  - `--replay-verified true`.
  - `card ID --format markdown`.
  - `jobs`.
  - `frontiers --objective …`.
  - `export ID --output CERT.json`, then `verify CERT.json`.
  - `request-submit` and `request-list`: both exit 2 with `request queue requires explicit permission` by default, and both work with `--allow-requests`.
  - The same set worked through `ARITHMETIC_ENGINE_API_URL` pointed at a real `api-serve` subprocess, and `--local` overrode it.
- A missing data directory returns exit 0 with `data_root_status: "missing"` and `total: 0`. The skill's instruction that a missing source "leaves coverage unknown" matches and is necessary, because an agent reading only `total` would otherwise conclude there is no evidence.

Observations:

**m12 · Minor · The skill leaves the meaning of `ID` implicit.**
`card ID`, `export ID` and `verify CERTIFICATE.json` use three different kinds of identifier. The CLI requires the 64-hex catalogue ID, which is the `id` field of a `query` result. The skill never says so, and `card <certificate_id>` works only while the original ID is unique across databases (otherwise a 409). One sentence would remove the ambiguity.

**m13 · Minor · "Run from the repository root" versus discovery from a subdirectory.**
`agent-skill.md` states that both harnesses discover the skill from a subdirectory of the checkout, and the skill says commands run from the repository root. An agent started in a subdirectory has to change directory first. The skill could say `cd "$(git rev-parse --show-toplevel)"`.

**Not verified.** I did not launch Codex or Claude Code, and I did not fetch the two documentation URLs cited in `agent-skill.md`. The "follows real discovery conventions" conclusion rests on the repository layout, the frontmatter fields and the directory names matching what I know of both tools. Confirm both URLs, and that each tool lists the skill, before citing this.

## Test-coverage observations

The twelve Track T tests cover config precedence, loopback and dashboard wiring, exact thresholds and pagination, selector injection, index reuse without writes, busy and unwritable state, WAL and WAL-free source integrity, link rejection, export and replay, provenance and frontier compatibility, queue bounds and deduplication, and manifest identity.
They do not cover aggregate queue growth (M2), explicit-versus-computed margin disagreement (M1), orphan receipts (m8), receipt poisoning (m1), or a poisoned or corrupt index cache (m2). Everything above was run on Windows only. The 124-test pass on Hail is the author's claim in `w1-t-engine-skill-api-sol.md` and I did not reproduce it.

## Summary table

| ID | Severity | Area | One-line |
|---|---|---|---|
| M1 | Moderate | Exactness | Indexed `margin` is the maximum over heterogeneous sources and overrides an explicit lower recorded margin |
| M2 | Moderate | Queue | No aggregate cap, and `GET /requests` is unbounded (15 MB for 303 receipts) |
| m1 | Minor | Queue | Empty or non-regular receipt poisons listing and dedupe |
| m2 | Minor | Cache | Unauthenticated index cache can inflate `replay_verified`, and a corrupt row yields a misleading 404 |
| m3 | Minor | Isolation | Hard-linked databases are accepted |
| m4 | Minor | DoS | Dashboard handler has no socket timeout, and neither server caps threads |
| m5 | Minor | Performance | Full-database copy per call when WAL frames are pending |
| m6 | Minor | CLI | Raw traceback on an out-of-range `--port` |
| m7 | Minor | Usability | Non-loopback Host matching is exact-bind-only, and the client has no response bound |
| m8 | Minor | Jobs | Orphan receipts invisible in `/jobs` |
| m9 | Minor | Frontiers | Silent skips, and no replay flag on rows |
| m10 | Minor | Docs | "Exact, explicit inputs" is only JSON-object validation |
| m11 | Minor | Docs | Undocumented filter aliases |
| m12 | Minor | Skill | `ID` kind not stated |
| m13 | Minor | Skill | Repository-root requirement versus subdirectory discovery |

Scope reminder: these results concern the interface, storage and skill packaging. The audited material supplies no mathematical evidence about classical constants, and nothing here changes any benchmark status or evidence label. This is cross-provider AI review, not independent human peer review.
