# Phase 46 W2-T1 · Live Explorer research usage (Claude Sonnet 5.5, high)

Private operational and research record for the repository owner. Agent: `claude-sonnet-5-5` at `high` effort in the Claude Agent harness (T3 Code), working in a Windows git worktree and reaching Hail over `ssh -o BatchMode=yes hail`. Run on 2026-12-04 between about 17:17 and 17:27 UTC (Hail wall clock 11:17–11:27 CST).

**Epistemic scope.** Every certificate below is a stored finite or paper-level record that I retrieved and, for six rows, replayed. Retrieval is not a new theorem and nothing here changes a registry status or benchmark status. Cross-provider AI review is not independent human peer review. This note was written by one Claude instance and has had no review.

The brief named two questions, Q42 and Q43, but did not quote their text. I could not find them in `notes/phase46/`, `docs/` or the ledgers. I therefore recorded what the live catalogue supports for `ln 2`, `theta-order3` and `mixed-clocks`, and I do not claim to have answered either question by number.

## 1. T0.6 · Claude harness skill discovery

- The project skill `arithmetic-research-engine` appeared in this Claude Agent session's available-skill listing, with the description text of the frontmatter in `.claude/skills/arithmetic-research-engine/SKILL.md` ("Query and independently replay arithmetic research certificates for classical constants, theorem families, and open problems …").
- I invoked it through the harness `Skill` tool with `skill: "arithmetic-research-engine"`. The harness returned `Launching skill: arithmetic-research-engine`, with base directory `…\t3-b501c73e-3e7c2e29f8bc5463\.claude\skills\arithmetic-research-engine`, and loaded the five-step body (catalog, query, card/jobs/frontiers, export/verify, request-submit).
- `git hash-object .claude/skills/arithmetic-research-engine/SKILL.md` printed `ac132329fc2421b62a09c101caa3cd5ebf6faf46`, the blob ID recorded in the T0 receipt.
- I read the skill and `notes/phase46/t0-hail-deployment-receipt.md` before any query.

What this does and does not show. It shows discovery and invocation of the skill inside the Claude Agent harness, and a working Windows-to-Hail route. It does not exercise the owner's interactive Claude Code workspace-trust prompt, which the T0 receipt left unset. I did not touch `~/.claude.json`, either on Windows or on Hail.

## 2. Read-only access pattern

Every Hail command below was a read. The checkout `/home/eldernos/arithmetic-research-explorer` stayed detached at `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d` with zero modified files, before and after. The service stayed `active` with `NRestarts=0` and `ActiveEnterTimestamp=Fri 2026-12-04 11:06:32 CST`. On Hail the CLI is configured by `config.toml` to use the loopback API, so every `query`, `card`, `export`, `jobs` and `frontiers` call below went through `http://127.0.0.1:8764`. I did not use `--local`.

Commands, with `E='/usr/bin/python3 -B scripts/arithmetic_research_engine.py'` and `cd ~/arithmetic-research-explorer`:

```sh
ssh -o BatchMode=yes hail 'cd ~/arithmetic-research-explorer && git rev-parse HEAD && git status --short | wc -l'
ssh -o BatchMode=yes hail 'find /home/eldernos/NormalitySearch -printf "%y %m %i %s %T@ %C@ %p\n" | sort -k7'   # before and after
curl -s http://127.0.0.1:8764/api/v1/health
curl -s http://127.0.0.1:8764/api/v1/databases
curl -s http://127.0.0.1:8764/api/v1/problems
curl -s http://127.0.0.1:8764/api/v1/frontiers
curl -s -G http://127.0.0.1:8764/api/v1/certificates --data-urlencode target_constant=BC-09 --data-urlencode min_margin=88 --data-urlencode limit=5
curl -s -G http://127.0.0.1:8764/api/v1/certificates --data-urlencode theorem_family=GF-235 --data-urlencode min_margin=39 \
     --data-urlencode max_denom=7000000000000000000000000000 --data-urlencode sort=-margin --data-urlencode limit=3
curl -s -G http://127.0.0.1:8764/api/v1/certificates --data-urlencode open_problem=EOP-01
curl -s -i -X POST -H 'Content-Type: application/json' -d '{}' http://127.0.0.1:8764/api/v1/requests
$E catalog
$E jobs
$E frontiers --limit 100 [--objective OBJ]
$E query --target-constant BC-09 --sort=-margin --limit 5
$E query --target-constant "ln 2" --sort=-margin --limit 1
$E query --target-constant BC-09 --min-margin M --limit 1                       # M = 0,1,10,20,23,24,39,40,88,89
$E query --target-constant BC-09 --min-margin 0 --max-denom D --limit 1         # D = 10^3, 10^6, 10^12, 10^18, 10^24, 10^30
$E query --target-constant BC-09 --max-denom D --limit 1                        # D = 10^3 … 10^24
$E query --target-constant BC-09 --sort=denom|--sort=-denom --limit 3
$E query --target-constant BC-09 --replay-verified true --limit 3
$E query --open-problem EOP-01 … EOP-12 --limit 1
$E query --theorem-family phi-undilated-order [--sort=-normality_order|--sort=denom|--normality-order 3|4] --limit N
$E query --theorem-family mixed-degree-word-law [--sort=-normality_order|--normality-order 1|2|3|4] --limit N
$E query --replay-verified true|false --limit 1 ;  $E query --status certified --limit 1
$E query --target-constant BC-24|BC-25|BC-26|BC-08|1/2|pi/4 --limit 3
$E card 0001e281f5d7 --format markdown ; $E card 001cd9aad9fe … ; $E card eb27b9eb247b …
D=$(mktemp -d /tmp/p46-w2-t1.XXXXXX); $E export ID --output $D/ID.json ; $E verify $D/ID.json   # six IDs; then rm -f $D/*.json; rmdir $D
```

One command failed and I did not retry it unchanged. `query` with a positional database ID returned argparse exit 2, so per-database tallies come from the `database` field of returned rows. `--limit 2100` returned `HTTP 400: invalid request parameters or body`, so I paged with `--limit 100` or `--limit 200` and `--cursor`.

## 3. Live catalogue state

`GET /api/v1/health` → HTTP 200, `{"status":"ok","api_version":1,"source_read_only":true,"requests_enabled":false}`. `GET /api/v1/databases` → HTTP 200 (0.0067 s on this repeat call). CLI `catalog` agreed. All five sources were `available`, `schema_version` 2, with zero `incomplete_count` and zero `unreadable_count`.

| Source | Catalogue rows | Job status at this pin |
| --- | ---: | --- |
| `ln2-grind.sqlite` | 14,931 | complete, 1,071,612 of 1,071,612 work units |
| `log-multi.sqlite` | 43,264 | `incomplete_search`, 29,504 of 691,866 (4.26%), "certificate output exceeds this work unit's byte budget" |
| `theta-order3.sqlite` | 2,046 | `domain_enumerated_unevaluated`, 2,048 of 2,048 enumerated, 2 evaluations incomplete: "theta half-period exceeds 200000 rows" |
| `mixed-clocks.sqlite` | 800 | complete, 800 of 800 |
| `smoke.sqlite` | 24 | two jobs complete, 14 of 14 and 10 of 10 |
| **Total** | **61,065** | |

Totals agree with the T0 receipt. `status: certified` returned 61,065 rows, and `replay_verified: false` returned 61,065 rows while `replay_verified: true` returned 0. The catalogue therefore holds no stored replay receipt for any row. Every replay statement in §5 comes from my own six exports.

`/api/v1/problems` returned HTTP 200 with 10 `target_constant` IDs, 15 `theorem_family` IDs, 12 `open_problem` IDs and the 12-entry open-problem registry. Counts of certified rows were: `BC-09` 34,191, `{"3":"1"}` 19,465, `{"5":"1"}` 2,295, `{"2":"1","5":"1"}` 2,250, `GF-235` and `rational-log` 58,200 each, `phi-undilated-order` 2,047, `mixed-degree-word-law` 801.

CLI `query --target-constant "ln 2"` and `--target-constant BC-09` both returned 34,191 rows. CLI and HTTP returned the same single row for `BC-09`, `min_margin=88`. The queried API also returned HTTP 200 with 0 rows for `open_problem=EOP-01`.

### Read-only confirmation

```
POST /api/v1/requests   body {}   →   HTTP/1.0 403 Forbidden
{"error": "request queue requires explicit permission"}
```

Repeated twice, once through `-w "%{http_code}"` and once through `curl -i`. Response headers included `Cache-Control: no-store` and `Content-Security-Policy: default-src 'none'`. I did not try `request-submit` or any writer, migration, ingestion or recovery command.

### Production tree unchanged

I took `find /home/eldernos/NormalitySearch -printf "%y %m %i %s %T@ %C@ %p\n"` before the first query and after the last. The two outputs were identical (22 lines plus the trailer, `diff` exit 0, SHA-256 of both 22-line manifests `57f491b6c90c215631f7ef263cf059e8da444e918eda9b0e32f80fb49162e10a`). Every directory and file had the same type, mode, inode, byte size, nanosecond mtime and ctime. `find … -name '*-wal' -o -name '*-shm'` returned 0 before and after. I did not hash file contents, so this is a metadata comparison and not the byte-level manifest of the T0 receipt. The service writes its own derived index under `~/.local/state/arithmetic-research-engine/research-index-v1/`, which is outside the production data directory and which I did not inspect or alter. The temporary directory `/tmp/p46-w2-t1.G01l0H` was removed (`rmdir` exit 0, `ls` reported no such path).

## 4. Retrieved certificates and provenance

All rows below have `status: certified`, `replay_verified: false` in the catalogue, `source_revision.revision` `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`, `dirty_scripts: false` and recorded checker `a83fc68f288ec3c44918269649a9623f5503f95102d765c0973a44b14071ef2d`. "ID" is the first 12 hexadecimal digits of the 64-digit catalogue ID, which I used as the unique prefix.

| ID | Source | Adapter | Evidence label | Scope | Margin or order | Denominator |
| --- | --- | --- | --- | --- | --- | --- |
| `ab002c1ff828` | `smoke.sqlite` | `legendre-window` n = 18 | Finite certificate | `ln 2` = `BC-09` | margin 88 | 687428691868783865 |
| `2b81e9e1ddea` | `log-multi.sqlite` | `rational-log`, `GF-235` | Finite certificate | `ln 2`, shift 16, N = 16 | margin 39 | 6387696761595950589857948880 |
| `02edf5678271` | `log-multi.sqlite` | `rational-log`, `GF-235` | Finite certificate | `ln 2`, shift 16, N = 16 | margin 23 | 6387696761595950589857948880 |
| `eb27b9eb247b` | `smoke.sqlite` | `phi-undilated-order`, d = 164365 | Paper proof | binary, `max_k` = 3 | exact order 2 | 164365 |
| `001cd9aad9fe` | `theta-order3.sqlite` | `phi-undilated-order`, d = 1002825 | Paper proof | binary, `max_k` = 3 | exact order 1 | 1002825 |
| `0001e281f5d7` | `mixed-clocks.sqlite` | `mixed-degree-word-law`, base 5, width 2 | Paper proof | all starts, streams −n⁶, −n⁵ | exact word-uniformity order 0 | 1 |

Full catalogue IDs and verifier `certificate_id` values from the replay:

- `ab002c1ff828ab8dde82308836ee186616c604c14383e77578f032f492837c7e`, verifier `25ff2865eb6f242996b00cc94424addee06638118aa4dc9107ed195a06f21618`.
- `2b81e9e1ddea046dab5dc61c557bbd38f61a098b8ee815f23f2415a44e07e571`, verifier `30982115be92515f35428c7722d618d1d3c65c65dcb1360ef6f58bcb8fbd2327`.
- `02edf5678271…`, verifier `9f32e94022c17f3a43d208a40ff6a5897f86f627f465097cef0ef4e6fd53a6a8`.
- `eb27b9eb247b…`, verifier `9f43c60a3989a065e0bcbd14eb7d04339e5fc04598411c9a7ac4999b803c1f80`.
- `001cd9aad9fe24aa74c5949b4741ba24e56cc2b19058e1afc623210b460cad68`, verifier `09eb71fa83ce8614385c1eae545b76694e0f1cbeafe79d4b574d140036536161`.
- `0001e281f5d78a34f98efd583acc2327d17d7733788ead936981aecdc55ae0f1`, verifier `43dfd0757960e0292faedbed5a40d6851c87e40a0f448ccc2d5d2c4b82c958b4`.

Cards for the three order-bearing rows (`0001e281f5d7`, `001cd9aad9fe`, `eb27b9eb247b`) listed empty missing hypotheses and empty incomplete-evaluation reasons. The two `rational-log` rows and the `legendre-window` row list missing hypotheses, and the shared set for `rational-log` is: "a distributional theorem for the complete logarithm", "noncancelling leading real remainder", "matching reduced binary depth lower bound" and "local rates at off-radix node primes". The `legendre-window` row lists "global digit distribution for the target".

## 5. Replay verification receipts

Each export succeeded (exit 0) and each `verify` printed `status: verified` and `compatible: true`, exit 0, with the active checker `a2d906edcd09bfd3dea56e305feb5490620bd5578410b34596bafe717e6f8b4d` and the recorded checker above. This is a compatibility-mode replay, because the two checker hashes differ.

| ID | Export SHA-256 | `result_status` |
| --- | --- | --- |
| `ab002c1ff828` | `de473e007660612a18c3b43b7f52d02cab7a5caa10d01d8fa9f682e618a8a54e` | `exact_finite_arithmetic_result` |
| `2b81e9e1ddea` | `ac8138997b1539e20f7f22881a2f86700d1ba3cfc83ed661693d6d1ffb3bc53c` | `exact_identity_verified` |
| `02edf5678271` | `75e1e3e69780f2e87ce6938550e20eeb0912dfb96e39bae42c86ece9373c9112` | `exact_identity_verified` |
| `eb27b9eb247b` | `105d403c81f9c0cd413b3ba82f6f7eb8c01b806fd2aff29ece1d2dbebf876805` | `asymptotic_result_certified` |
| `001cd9aad9fe` | `fa9e7e48038bbd35540010c432e7231987850175bf94f5ffc963e438ecdf8f55` | `asymptotic_result_certified` |
| `0001e281f5d7` | `64f429b280fbaa29cd81d3c35a4706ee2e75e007042198f24a3a4affa44bbdc2` | `asymptotic_result_certified` |

### Independent exact checks (Windows, Python `-I`, `fractions` and `sympy`)

I exported each JSON to Windows and recomputed the following. I used my own exact enclosure of `ln 2` from the series Σ 1/(k·2ᵏ) with 420 terms and a rigorous tail bound, and did not use the engine's code.

- **`2b81e9e1ddea`.** With coefficients (−1, −2, 4) and nodes (−1/9, −2/27, 1/9), the combination Σ cᵢ·log(1+xᵢ) has prime-exponent vector {2: 1}, so it equals `ln 2` exactly. The sum with cutoff 16 per node equals the recorded prefix 4427614000572126183626739323/6387696761595950589857948880 exactly. The denominator equals 2⁴ times the recorded odd denominator 399231047599746911866121805. The recorded signed error enclosure contains `ln 2` minus the prefix (about 1.6718×10⁻¹⁷, so −log₂|error| = 55.73, consistent with precision 55 bits). Binary digits of `ln 2` and the prefix agree through position 55 and first differ at position 56. After the shift of 16 this leaves 39 digits, matching the recorded margin 55 − 16 = 39.
- **`02edf5678271`.** Coefficients (−2, −1, 2), nodes (−2/9, −1/9, 1/27). Same checks passed: exponent vector {2: 1}, exact prefix match, enclosure contains the error, −log₂|error| = 39.64, first differing position 40, window 40 − 1 − 16 = 23.
- **`ab002c1ff828`.** The approximation 3811914076838871501/5499429534950270920 is in lowest terms and its denominator is 8 × 687428691868783865, matching `clearing_shift` 3 and the recorded coprime denominator, which factors as 5·7·11·13·17·31·127·2052150637. The recorded target enclosure contains `ln 2` (width about 2×10⁻¹⁶⁵) and the recorded absolute error interval contains |`ln 2` − approximation|. −log₂ of the error is 91.46, so 2⁻⁹¹ bounds it and 2⁻⁹² does not, matching `precision_floor` 91. Margin 88 = 91 − 3. I did not independently regenerate the 28 recorded 61-bit words, which I only checked are 28 distinct values.
- **`eb27b9eb247b`.** d = 164365 = 5·71·463 and the multiplicative order of 2 modulo d is 4620, the recorded `radix_order`. The recorded table size 10,672,200 equals 4620 × 2310. The width-1, width-2 and width-3 count vectors each sum to 10,672,200. Widths 1 and 2 are uniform and width 3 is not, with counts 1,334,385 and 1,333,665, so exact order 2 follows from the recorded counts. I did not regenerate the table from the definition of the family, so the counts themselves rest on the engine's replay.
- **`001cd9aad9fe`.** d = 1002825 = 3²·5²·4457. The orders of 2 are 20 modulo 25, 4 modulo 5, 1114 modulo 4457, 3342 modulo 40113, 6684 modulo 200565 and 6 modulo 9. These match the recorded peel chain 1002825 → 200565 → 40113 → 9 and the recorded `radix_order` 6 and `complementary_order` 3342.
- **`0001e281f5d7`.** I did not independently reproduce the law from the clock definition. I only note that the recorded frequencies (`{"24": {"1": "1"}}`, one width-2 base-5 word of value 24 with frequency 1) sum to 1, and the recorded exact word-uniformity order is 0.

These checks support the finite arithmetic in the rows. They do not extend any row to a statement about all digits.

## 6. Sharpest existing certificates

### `ln 2` (`BC-09`, 34,191 rows)

Margin is precision bits minus clearing shift, per the query API reference. Thresholds are exact and inclusive.

| `--min-margin` | 0 | 1 | 10 | 20 | 23 | 24 | 39 | 40 | 88 | 89 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rows | 204 | 93 | 53 | 6 | 5 | 4 | 2 | 1 | 1 | 0 |

- The 204 rows with margin ≥ 0 are 0.60% of 34,191. They split 198 `log-multi`, 3 `ln2-grind`, 3 `smoke`, and 203 `rational-log` plus one `legendre-window`. The top margins are 88, 39, 27, 27, 23, 20, 19, 17, 15, 15, 14, 14 and the median is 0. The margin 88 row is the only `legendre-window` and is the only row from a different adapter in that list.
- The best `rational-log` margin is 39 (`2b81e9e1ddea`), followed by 27 (`113394e0a41d…`, denominator 104656023741988054464232634449920, and `1f3ab6de3374…`, denominator 972487765021526768222208), then 23 (`02edf5678271`).
- No `BC-09` row has `--max-denom 1000`, with or without a margin filter. The smallest denominator overall is 16384 (margin −11, `ln2-grind`). The smallest denominator with margin ≥ 0 is 245760 (margin 0, `smoke`). With `--min-margin 0`, counts for `--max-denom` 10⁶, 10¹², 10¹⁸, 10²⁴ and 10³⁰ are 2, 22, 72, 162 and 188. The largest denominator in the catalogue is a 68-digit number at margin −186.
- Rows for other targets: `BC-24` has two (`quadratic-l-value` margin −2 and a `legendre-window` with margin 132, both in `smoke`); `BC-25` and `BC-26` have one `quadratic-l-value` row each (margins −24 and −18); `BC-08`, `1/2` and `pi/4` have one `gaussian-arctangent` row each with no margin.

### `theta-order3` (adapter `phi-undilated-order`, 2,047 rows)

- The theta database covers odd d from 1,000,001 to 1,004,095 (2,048 values; step 2). 2,046 rows have exact order 1 and none has order 2 or higher. `--normality-order 2` returns 1 row (`eb27b9eb247b`, d = 164365, in `smoke`), and `--normality-order 3` and 4 return 0.
- The two unevaluated moduli are d = 1,001,155 and d = 1,001,755 (the 2,048-value domain minus the 2,046 rows, from paging the catalogue). The jobs record the reason "theta half-period exceeds 200000 rows". They are unevaluated candidates and not obstructions.
- The `--theorem-family`, `--min-margin` and `--max-denom` filters give no information for this adapter, since its rows have no margin and `--theorem-family` is empty for its theorem IDs.

### `mixed-clocks` (adapter `mixed-degree-word-law`, 801 rows)

- `--sort=-normality_order` returned order 0 in the first five rows, and `--normality-order 1` returned 0 rows (also for 2, 3 and 4). All 801 rows, including the one in `smoke`, therefore have exact word-uniformity order 0 under the recorded definition.
- The configuration (`configs/mixed-clocks.json`, read only) fixes `d = 1` and `width = 2` and varies `base` over {2, 3, 5, 10} and pairs of monomial streams with coefficients ±1.

### Open-problem linkage

`--open-problem EOP-01` through `EOP-12` each return 0 rows. The registry in `/api/v1/problems` lists all 12 and includes `EOP-01` (ternary normality of the binary Stoneham number, status "Open", internal evidence "Paper proof"). No stored certificate is linked to any registered open problem.

## 7. Mathematical insights and remaining proof obligations

These are observations about the stored catalogue and not new theorems. None is registered or counted as a result.

1. **Finite windows are small beside the periods they must govern (Track A, Track D).** The sharpest `rational-log` rows give 39 usable binary digits after clearing, against an orbit period of 531,776,287,179,150,065,755,740 (about 5.3×10²³) and an odd denominator of about 4.0×10²⁶. The best `legendre-window` row gives 88. The catalogue lists "a distributional theorem for the complete logarithm" as missing for 34,190 of the 34,191 `BC-09` rows, and "local rates at off-radix node primes" for 18,846. Closing either needs a theorem about the whole sequence. No quantity in the catalogue can supply it by extending the finite window.
2. **The top `ln 2` windows are not independent evidence (Track D).** `2b81e9e1ddea` and `02edf5678271` share the same shifted denominator 6387696761595950589857948880 and the same orbit period. The card of `2b81e9e1ddea` retains the off-radix prime 3 with exponent 48 and lists 3 as an exceptional node prime. I did not inspect that field for `02edf5678271`. For an order-extension ladder, these two rows are two schedules over one denominator structure, not two structures.
3. **`ln 2` search coverage is partial where the best rows live (Track A, Track D).** `log-multi` stopped at 29,504 of 691,866 work units (4.26%) on a certificate byte budget, and 198 of the 204 non-negative-margin rows come from it. The "sharpest" `rational-log` margin of 39 is therefore the sharpest in an incomplete search and not over its domain. Whether margins above 39 exist in the remaining 95.7% of the domain is unknown.
4. **A single `legendre-window` row sets the `ln 2` record (Track A).** Margin 88 comes from one n = 18 row in the 24-row `smoke` database. The adapter accepts n from 1 to 64, and the catalogue stores one `ln 2` row. The frontier entries for `BC-09` (all four objectives) are that same row, with "global digit distribution for the target" as the arithmetic obligation. Whether margin grows with n is not answerable from the catalogue. A bounded n-sweep would answer it, but the request queue is disabled and I have no owner authorization, so I submitted nothing.
5. **Frontier records carry open hypotheses even for exact finite rows (Track A).** For `ab002c1ff828`, each of the four objectives marks `exact_classical_target_identity` open or not applicable, and lists the arithmetic obligation "global digit distribution for the target", with no supported conclusions. The frontier lists 2,877 entries per objective (100 shown, 2,777 omitted, with `--limit 100`), and all 400 shown entries have `replay_verified: false`; 356 of the 400 belong to `mixed-degree-word-law`.
6. **The `mixed-clocks` slice is non-discriminating for order (Track G).** All 801 rows have exact order 0 and the sample card records a law concentrated on one width-2 word. The completed 800-row grid shows only that this parameter slice (`d = 1`, width 2, ±1 coefficients on monomials, four bases) has no row with positive order. It is a finite negative within this grid and not an obstruction for mixed clocks in general. A positive-order search needs `d > 1`, other coefficient patterns or other widths, and I did not check which of those the adapter can express.
7. **`theta-order3` shows order 1 as the default and order 2 as a rarity (Track G, Track D).** Within 2,046 evaluated moduli near 10⁶, every exact order is 1, and the single order-2 row (d = 164365 = 5·71·463, 4620-step period, half-period 2310) is stored in `smoke`, outside the theta grid's range (d from 1,000,001 up). Row `001cd9aad9fe` shows the mechanism recorded for order 1: peeling the primes 5 and 4457 leaves odd core 9. A criterion for when exact order exceeds 1 for d in a family is open here. Two moduli (1,001,155 and 1,001,755, both divisible by 5) remain unevaluated at the 200,000-row half-period cap and would need either a higher cap or a structural argument.
8. **No certificate bears on a registered open problem (Track D, Track G).** `EOP-01` to `EOP-12` have no linked rows. The ternary Stoneham question `EOP-01` cannot be advanced from this catalogue, and any statement about it needs a new proof and a registry entry.
9. **Replay coverage is on demand only (all tracks).** No row has a stored replay receipt. My six replays are all compatible-mode replays across the checker change `a83fc68f…` to `a2d906ed…`. A citation to any other row is a lead until someone replays it.

## 8. Missing obligations for Phase 46 Tracks A, D and G

- **Track A (digit recurrence, partial distribution).** Obtain a distributional statement for `ln 2` beyond finite windows. Replace "global digit distribution for the target" in the `BC-09` frontier entries by a proof. Decide, with owner authorization, whether a bounded `legendre-window` n-sweep and a completed `log-multi` search change the margin record.
- **Track D (order ladder, rational-state mean).** For `GF-235` rows, supply the four missing hypotheses of the `rational-log` family, in particular "matching reduced binary depth lower bound" (464 `BC-09` rows) and "noncancelling leading real remainder" (153 rows), and treat the two top-margin rows as one denominator structure.
- **Track G (mixed clocks, theta, Euler).** Extend the clock grid beyond the order-0 slice. Resolve the two unevaluated theta moduli. State a criterion for exact order ≥ 2 in the `phi-undilated-order` family. The `euler-poly-operator` rows (2) carry open `certified_digit_state_symmetry`, `verified_first_order_carry_identity` and `exact_local_digit_law` conditions in the `carry_and_state_symmetry` frontier (seen for two of the rows in the first page I read).

## 9. Repository checks

Only this file was added. `PYTHONUTF8=1 python scripts/portal.py check --strict`, `git diff --check` and `git status --short` are reported in the final hand-off and not in this note, because their result depends on the commit.

Certificate rows are finite observations. Interpret the recorded status, source revision and checker within each certificate's stated scope. Cross-provider AI review is not independent human peer review.
