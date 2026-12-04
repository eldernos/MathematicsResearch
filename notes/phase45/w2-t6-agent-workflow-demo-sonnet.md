# Phase 45 · Campaign IX · Track T6 (Wave II) — live agent workflow on the arithmetic research engine

**Author.** `claude-sonnet-5-5 high`, acting as the research agent, on branch `t3/phase45-t6-agent-workflow-demo` at parent commit `3f6500f`. Windows 11, Python 3.13.13.
**Reproduce.** `python scripts/phase45_t6_workflow_demo_sonnet.py` (about 31 s, exit 0). Script: [phase45_t6_workflow_demo_sonnet.py](../../scripts/phase45_t6_workflow_demo_sonnet.py).

## 0. Scope and evidence labels

This note documents what a research agent actually did with the repo-local [`arithmetic-research-engine` skill](../../.claude/skills/arithmetic-research-engine/SKILL.md): discovery, retrieval, replay, permission boundaries and bounded requests. It establishes **interface and workflow behaviour**. It proves no new theorem.

| Claim in this note | Evidence label |
| --- | --- |
| Engine CLI and HTTP behaviour on scratch fixtures; the friction findings | **Finite certificate** (deterministic script, exit 0) |
| Exported certificates replay with the repository checker; independent Fraction re-derivations agree | **Finite certificate** |
| Retrieved certificates and their scope (Paper proof, Finite certificate) | As recorded on each card; the engine adds no stronger label |
| Remarks on the Hail production copies (§6) | **Finite measurement** of two copied schema-2 databases |
| The research implications in §7 | Suggestions for further work. They are **Open**, not results |

Finite digit statistics are finite measurements. Nothing here bears on normality of ln 2 or on any `BC-*` / `EOP-*` status, and no benchmark classification changes. **Cross-provider AI review is not independent human peer review.** This note and script were produced by one model and have had no human review.

## 1. Skill discovery (Q51)

The agent started in the checkout root and found the skill at both documented discovery locations. A harness without skill discovery can read either file; I read both directly.

| Check (script step 1) | Result |
| --- | --- |
| `.claude/skills/…/SKILL.md` and `.agents/skills/…/SKILL.md` byte-identical | yes, sha256 `1764ab63138bad8baf21d7e4e18b6ba41f2851bec20018d624beefd96028e8b3` |
| Frontmatter `name: arithmetic-research-engine` plus a `description:` | yes |
| Every command the skill names exists in the CLI (`card catalog export frontiers jobs query request-submit verify`) | yes |
| Relative links to `docs/engine/agent-skill.md` and `query-api.md` resolve | yes (2 links) |
| Python ≥ 3.11 | 3.13.13 |

The skill's workflow was followed in order: catalogue → query → card / jobs / frontiers → export → independent `verify` → (opt-in) `request-submit`.

## 2. Seeding and isolation

All fixtures were generated through the engine in a `TemporaryDirectory` with `ARITHMETIC_ENGINE_DATA_DIR` / `ARITHMETIC_ENGINE_STATE_DIR` pointing into it:

```text
python scripts/arithmetic_research_engine.py submit  DATA/research.sqlite docs/engine/examples/{regressions,logarithms,
        phase44-first-order-balance,phase44-order-extension,mixed-clocks-v2,digit-discovery}.json  (+ an inline 3-input theta job)
python scripts/arithmetic_research_engine.py run     DATA/research.sqlite --workers 1 --memory-mib 512 --disk-mib 128
```

Seven jobs, 520 work units, all `completed`, giving 386 certificates: `rational-log` 218, `mixed-degree-word-law` 77, `quadratic-digit-law` 75, `arithmetic-balance-certificate` 3, `gaussian-arctangent` 3, `order-extension-synthesis` 3, `phi-undilated-order` 3, `quadratic-l-value` 3, `polynomial-phase-order` 1. `catalog` reports one database, 386 certificates, 0 unreadable. The permanent data directory held only `research.sqlite`. Its sha256 and file listing were identical before and after every read-only operation, including `api-serve` and the dashboard handler. No sidecar was created.

## 3. Retrieval (Q52)

| Query | Result |
| --- | --- |
| `query --target-constant "ln 2"` and `--target-constant BC-09` | the same 44 rows, so the name and the roster ID are aliases |
| `query --target-constant pi/4` | 1 row, the Machin identity `gaussian-arctangent` (nodes 1/239 and 1/5, coefficients −1 and 4) |
| `query --theorem-family mixed-degree-word-law --normality-order 2` | 2 rows, exactly the two inputs whose width-two table is uniform (§7c) |
| `query --target-constant "ln 2" --theorem-family rational-log --min-margin -11 --max-denom 211655988346880` | 23 rows; equals an independent `Fraction` filter of the unfiltered set |
| `--min-margin -10.99999999999999999999999999999999999999` (38 nines after the point) | strictly fewer rows. The threshold is exact and inclusive, with no float rounding |
| `query --target-constant "ln 2" --limit 10` plus `--cursor next_cursor` | pages concatenate to the full 44 rows, no duplicates |
| `--replay-verified true` / `false` | 0 / 386. A fresh database stores no replay receipts, so these flags are only leads |
| `query --open-problem EOP-01` | **0 rows, no error** (friction F2) |

`problems` lists theorem families whose counts agree with `query` for all nine adapters.

## 4. Cards, frontiers, missing hypotheses and incomplete evaluations (Q58)

**ln 2 card** (catalogue ID `3b7b31bebce0665d24590e4b52e86e28b1b854967b8352c682efb8ff9a704711`, certificate ID `25cb1a3ad0a23d6837d4f5dbf4c31eae16b355b02bc45d3b1dd0c8b43d90172b`). Evidence **Finite certificate**. Model `ln2-taylor`, length 9. Its single missing hypothesis is

> all-scale control of the centered rational state sum and positive wrap duration

**Proof-accessibility frontier** (`frontiers --limit 10`): four objectives (`carry_and_state_symmetry`, `classical_digit_observation`, `finite_order_extension`, `first_order_balance`). The four rows with target `BC-09` carry the open conditions `certified_digit_state_symmetry`, `exact_local_digit_law`, `parameterized_uniformity_certificate`, `remaining_arithmetic_obligation` and `verified_lower_order_uniformity`. The only open arithmetic obligation is the sentence above. `--limit 1` caps rows per objective, as documented.

**Missing-hypothesis census** over all 386 cards (in-process through `ResearchAPI`, the code path behind the HTTP routes):

| Statement | Cards |
| --- | --- |
| a distributional theorem for the complete logarithm | 218 (every `rational-log` card) |
| local rates at off-radix node primes | 98 |
| zero target with staggered cutoffs has no terminal-band checker | 34 |
| matching reduced binary depth lower bound | 12 |
| noncancelling leading real remainder | 8 |
| denominator growth and digit-law theorems | 3 |
| digit-law theorem | 3 |
| proof that all subsequential arithmetic word laws satisfy these premises | 2 |
| all-scale control of the centered rational state sum and positive wrap duration | 1 |
| *(none recorded)* | 159 |

**Unevaluated is not obstructed.** I ran the three-input theta job a second time in a separate scratch database with `--max-half-period 100`. The job ended `domain_enumerated_unevaluated`. `jobs` reported two `EvaluationLimit` receipts, `d = 1000035` (needs half-period 210) and `d = 1003561` (needs 476), each with the reason `theta half-period exceeds 100 rows`. Their cards read `status: incomplete`. `retry-incomplete … --max-half-period 1000` then completed the job with zero incomplete evaluations. Separately, `d = 1001155` and `1001755` hit the default cap of 200000 rows when evaluated directly. The script checks that both raise `EvaluationLimit`. Those two are the same unevaluated pair found in the production copy (§6).

## 5. Export and independent replay (Q60)

Six certificates were exported with `export ID --output FILE` and replayed with `verify FILE`. All six returned `status: verified`, and each HTTP `GET …/export` equals its CLI export. Every one records `checker_sha256 = 7834e5c4…e973b` (the checker in this checkout) and source revision `3f6500fc4d0a73e14187470921dd8eb4f63e1982`. The `dirty_scripts: true` in the script's receipts is because the script itself was untracked at run time; provenance fields are unauthenticated.

| Label | Adapter | `result_status` | Independent, engine-free check (integers and `Fraction` only) |
| --- | --- | --- | --- |
| ln2-taylor-balance | `arithmetic-balance-certificate` | `exact_identity_verified` | rational states frac(2ᵏ·Tₖ) with Tₖ = Σⱼ≤ₖ 1/(j·2ʲ) equal 0, 1/2, 1/3, 11/12, 1/30, 7/30, 64/105, 289/840, 1007/1260. The first nine binary digits of ln 2 from the series enclosure (60 terms, tail < 2⁻⁶⁰) are 1,0,1,1,0,0,0,1,0, four ones. Both match the witness |
| machin-pi-over-4 | `gaussian-arctangent` | `exact_identity_verified` | (1+i/5)⁴·(1+i/239)⁻¹ = 478/625 + 478/625·i, a positive multiple of 1+i, so the angle is π/4 |
| period-0011-order-two | `order-extension-synthesis` | `exact_identity_verified` | cyclic word frequencies of 0011…: width 1: 1/2,1/2; width 2: four words at 1/4; width 3: four words at 1/4 and four absent, so the exact order is 2 |
| theta-window-0 (d = 1002825) | `phi-undilated-order` | `asymptotic_result_certified` | no counts recorded; exact order 1 equals order ceiling 1 (odd-order obstruction) |
| theta-window-1 (d = 1000035) | `phi-undilated-order` | `asymptotic_result_certified` | recorded period 88200; width-2 counts `[22340, 21760, 21760, 22340]` are non-uniform, so exact order 1 against ceiling 3 |
| theta-window-2 (d = 1003561) | `phi-undilated-order` | `asymptotic_result_certified` | recorded period 453152; width-2 counts `[113952, 112624, 112624, 113952]` are non-uniform, so exact order 1 against ceiling 5 |

For the theta rows I re-checked only the internal arithmetic of the recorded counts, namely that all widths cover one period and where uniformity first fails. I did not regenerate the digit stream of φ(−½)/d, so that check is consistency and not independent derivation. Tamper test: flipping the first witness digit of the ln 2 export makes `verify` exit 2 with `certificate differs from exact replay`. Editing the Machin coefficients is rejected with `Gaussian rational unit product differs from one`.

## 6. Read-only check of production copies on Hail

`ssh -o BatchMode=yes hail` worked. I copied only `mixed-clocks.sqlite` (1.4 MB) and `theta-order3.sqlite` (3.7 MB) from `/home/eldernos/NormalitySearch/` to a private `mktemp -d /tmp/t6-sonnet-XXXXXX` using `cp -p`, then `scp`'d those copies to local scratch and removed the Hail directory. The two large databases were not touched, and nothing was opened in place. Source sha256 before and after: `mixed-clocks.sqlite` `a668d719a73cd4f5c5535c3ee2fde306db7e4b6795cd66d67a2af50767935e82`, `theta-order3.sqlite` `8bd3ecf8b62e7640f06e736ee9c5f09f024e01d29be0a578cd26106de9875a59`. The two files were unchanged, no `-wal`, `-shm` or `-journal` sidecar appeared, and `ls -d /tmp/t6-sonnet-*` showed nothing afterwards. My first attempt used a `trap … rm` that deleted the copy before `scp`; the retry used an explicit pull and `rm -rf`.

The local engine indexed both copies (schema 2, 0 unreadable):

- `mixed-clocks.sqlite`: 800 `mixed-degree-word-law` certificates (bases 2, 3, 5, 10, 200 each, width 2), all with exact word-uniformity order 0. `--normality-order 2` returns nothing.
- `theta-order3.sqlite`: 2046 `phi-undilated-order` certificates for odd d in [1000001, 1004095] with max_k = 3. Exact order is 1 for all of them. The recorded order ceiling is 1 for 1982, 3 for 59 and 5 for 5. For all 64 with ceiling above 1 the recorded finite period counts have a non-uniform width-two table, which decides exact order 1. **No order-two or order-three witness exists in this window.** The job reports `domain_enumerated_unevaluated` because the odd candidates **d = 1001155 and d = 1001755** were not evaluated (`theta half-period exceeds 200000 rows`). `jobs` shows `incomplete_evaluation_count: 0` but `incomplete_evaluation_counts: {…: 2}`; the legacy rows have no standalone input, so the two d were recovered as the odd numbers missing from the certificate set (friction F7).
- Cards recorded under the older checker `a83fc68f…ef2d` replay with the current checker because it is in `COMPATIBLE_CHECKERS`. One `verify` of each family returned `verified`.

These are finite measurements of existing search output. No production file was modified.

## 7. How retrieval informed three Phase 45 questions (Q53)

**(a) ln 2 rational-state / carry frontier.** The retrieved card says that nine digits and the exact states above are all that is certified. The frontier names a single open arithmetic obligation, control of the centered state sum and of positive wrap duration for the states uₙ = frac(Rₙ) with Rₙ = 2ⁿTₙ. The census shows that obligation is unique (1 of 386 cards), and the 218 `rational-log` cards share the broader missing "distributional theorem for the complete logarithm". Consequences for the next researcher: more finite digits or more rational-log nodes cannot discharge this frontier. The engine cannot search for the obligation (F6, no allowlisted adapter), so the work is a proof about wrap durations. The barrier recorded in [notes/phase44/w1-arithmetic-balance-sol.md](../phase44/w1-arithmetic-balance-sol.md) §2.3 says the same. This is guidance, not a result, and the status of BC-09 is unchanged.

**(b) Theta order-2/3 witness gap.** Of the 64 d whose obstruction ceiling exceeds 1, all 64 are closed by exact period counts at width two, so the "gap" is a weakness of the ceiling theorem, not of the search. The real hole is the two unevaluated d above and the lack of any witness in [1000001, 1004095]. The next bounded step is a larger half-period budget for exactly those two d, or the window just above. I proposed four odd d, 1004097…1004103 (all four pre-validate locally with exact order 1 and ceiling 1). This does **not** show that no order-two theta witness exists elsewhere.

**(c) Mixed-clock frequency field.** Of the 77 local mixed-clock certificates, 73 record a single-clock width-two table (the other four record a second correction column). These 73 fall into 30 distinct exact frequency vectors. The largest classes have six cards each, for example [1/6, 1/3, 1/3, 1/6] and [3/14, 2/7, 2/7, 3/14]. An order-one example is [1/5, 3/10, 3/10, 1/5] (d = 11). Only two cards have the exactly uniform table [1/4, 1/4, 1/4, 1/4], the two d = 5 clocks with `finite_head` 1 and −2, and their card leaves `exact_word_uniformity_order` unset. Re-evaluating them at widths 3 and 4 with `certify` shows that only four words ever occur, each with frequency 1/4. Eight words are needed for uniformity at width 3, so their exact order is **2**. The width-two card undersells this, and the catalogue's `normality_order` is only a lower bound (friction F8). The width-three request in §8 asks the owner to record that.

## 8. Bounded requests and permission separation (Q54, Q59)

**Read-only default.** `api-serve` without `--allow-requests` answers `GET /api/v1/health` with `requests_enabled: false`, `GET /api/v1/requests` with **403**, and `POST /api/v1/requests` with **403 `request queue requires explicit permission`**. The CLI over that API (`request-submit` with `ARITHMETIC_ENGINE_API_URL`) exits 2 with `HTTP 403`. The dashboard handler built with `make_handler(None, ResearchAPI)` refuses likewise. The permanent data directory stayed byte-identical.

**Opt-in.** A second listener (`--allow-requests`, loopback, fresh scratch state dir) accepted three proposals. Each input was first run through the engine's own `certify` to confirm it is a valid adapter input.

| Name | Adapter | Inputs | Motivation | Receipt (first 12 hex) |
| --- | --- | --- | --- | --- |
| `theta-next-window` | `phi-undilated-order` | d = 1004097, 1004099, 1004101, 1004103, max_k 3 | extend the order-3 window above 1004095 (§7b) | `416b107a4ad7` |
| `ln2-two-node-balance` | `rational-log` | ln 2 = ln(1+1/3) − ln(1−1/3), slopes [1,1], N = 8 and 16 | two-node balance query beside the Taylor node | `0aa313f4e914` |
| `mixed-clock-width-three` | `mixed-degree-word-law` | the two d = 5 uniform clocks at width 3 | record exact order 2 (§7c) | `abd976805ac7` |

First submissions returned **201**. Identical resubmission returned **200** with `duplicate: true` and the same SHA-256 ID (HTTP and CLI agree). `GET /api/v1/requests` listed exactly the three receipts, all `status: queued`, and the receipt files under `research-requests-v1/` match the listing. Rejections: adapter outside the allowlist **400**, `max_wall_seconds` 301 **400**, an `Origin` header **403**, `text/plain` **415**. `request-submit` without opt-in exits 2. The queue only records proposals; nothing was executed.

Not submittable: `polynomial-phase-order` (rejected, not allowlisted) and a Stoneham α₂,₃ base-3 window check (no allowlisted adapter at all, F6).

## 9. Friction and gap log

Severity: **M** a wrong or misleading answer, **L** usability. None was fixed; all are for the Wave II repair commit.

| # | Sev | Finding and evidence | Suggested fix |
| --- | --- | --- | --- |
| F1 | M | `exact_limiting_law` is absent from `STATUSES` ([catalogue.py:27](../../scripts/arithmetic_engine/catalogue.py)), so all 75 `quadratic-digit-law` certificates (Paper proof, no missing hypotheses, no incomplete reasons) are reported `status: incomplete` and appear under `--status incomplete` and `problems` | map it to `certified`. Make unknown engine statuses `unclassified` rather than `incomplete`, and add a regression asserting every status the verifiers emit is mapped |
| F2 | M | The registry loader and link builder accept only `OP-<n>` ([catalogue.py:176, 489](../../scripts/arithmetic_engine/catalogue.py)). `docs/benchmarks/open-problems.toml` uses `EOP-01…EOP-12`, so `problems` returns `open_problem_registry: []` and `query --open-problem EOP-01` returns 0 rows without error. No engine-produced row carries an `open_problem_ids` value (0 of 386), and the skill and docs example is `OP-11` | accept `E?OP-<n>`. Reject unknown or ill-formed IDs with a message. Document how a certificate gets attached to an `EOP-*` |
| F3 | L | `--sort -normality_order` fails in argparse (`expected one argument`); only `--sort=-normality_order` works, yet the skill says "prefix `-`" | document the `=` form, or accept `desc:normality_order` |
| F4 | L | `card` and `export` require the full 64-hex catalogue ID (`invalid certificate identifier` for a prefix); `query` or `jobs` is the only way to obtain one | accept unique prefixes of at least 12 hex digits, with 409 on ambiguity |
| F5 | L | `verify` prints only `{id, result_status, status}`. The agent must read the export to record checker hash and revision, and cannot see that an older checker was accepted via `COMPATIBLE_CHECKERS` ([verifier.py:19](../../scripts/arithmetic_engine/verifier.py)), which the skill does not mention | add `checker_sha256`, `recorded_checker_sha256`, `compatible` and `source_revision` to the output, and mention compatible checkers in the skill |
| F6 | M | `ALLOWED_ADAPTERS` ([requests_queue.py:13](../../scripts/arithmetic_engine/requests_queue.py)) omits the Phase 44/45 adapters (`arithmetic-balance-certificate`, `order-extension-synthesis`, `polynomial-phase-order`) and has nothing for Stoneham base 3, so the frontier objectives in §7a and the polynomial-phase and Stoneham checks of the brief cannot be requested. Validation checks only that `inputs` are objects, so `{"foo":1}` queues for `rational-log`. Over HTTP the specific "outside the allowlist" message is collapsed to `invalid request parameters or body` ([api.py:156](../../scripts/arithmetic_engine/api.py)); only the local CLI shows it | add the adapters. Return `str(error)` for request validation. Publish the allowlist and an input schema in `/health` or `/requests/schema`, and validate inputs with the adapter's own checker on submit |
| F7 | L | A production job can say `domain_enumerated_unevaluated` with `incomplete_evaluation_count: 0` and `incomplete_evaluations: []`; the reasons are only in `incomplete_evaluation_counts`. The agent could not name the unevaluated d from the API | report the legacy aggregate count in the scalar field, and keep the `d` where it is recoverable |
| F8 | L | Exactly uniform width-two mixed-clock cards leave `exact_word_uniformity_order` unset while the catalogue shows `normality_order` 2 as a lower bound only | have the adapter evaluate one width higher when the table is exactly uniform, or state "lower bound" on the card |
| F9 | L | `retry-incomplete` accepts `--max-half-period` but rejects `--workers`, unlike `run`, and the skill does not mention it | name it in the skill or operations guide |

The dashboard server was exercised through its request handler in process, as in the repository tests, not as a standalone `dashboard.py` process. Its CLI uses a fixed default port and a per-user registry, which I did not touch.

## 10. Answers to Q51–Q60

The Phase 45 Q51–Q60 texts are not in the repository at this commit, and the assignment lists topics, not questions. The mapping below follows the assignment's topics. The mapping for Q51 and Q55–Q57 is my reading, and the parenthetical topic is what I answered.

- **Q51 (skill discovery).** Yes. Both manifests are present, identical, valid and point at real commands and docs. Following the skill reproduces the workflow without further guidance, apart from F3–F5.
- **Q52 (retrieval).** Yes. Certificates were retrieved by theorem family, by constant name (`ln 2`) and by roster ID (`BC-09`), by exact `Fraction` thresholds, by order and by status. Retrieval by `EOP-*` fails (F2), and retrieval by `BC-*` works.
- **Q53 (real research use).** Yes, §7: the ln 2 frontier turned out to be a pure proof obligation. The theta window has no order-two or order-three witness and two unevaluated d. The mixed-clock d = 5 pair has exact order 2. None of these is a theorem.
- **Q54 (bounded requests).** Yes. Three requests were queued with deduplication, listing and the stated bounds, and each was pre-validated through the engine's checker. Two natural requests are not expressible (F6).
- **Q55 (interface parity, CLI against HTTP).** CLI over files, CLI over HTTP and `--local` return identical query results. HTTP and CLI exports of all six certificates are equal. HTTP and CLI submissions produce the same receipt ID.
- **Q56 (state and source isolation).** The data directory's sha256 and listing were unchanged through all reads. Operational state (index cache, receipts) lived only in separate state directories.
- **Q57 (exactness).** Margin and denominator filters agree with an independent `Fraction` filter, including a 38-nines boundary. The script parses every engine response with floats rejected and passes an AST audit for float literals, `float()` and numeric `/`.
- **Q58 (incomplete evaluations and missing hypotheses).** Yes. The cards, frontier, census and job receipts distinguish unevaluated candidates (`EvaluationLimit`) from mathematical statements. F1 and F7 weaken that distinction.
- **Q59 (permission separation).** Yes. `POST /api/v1/requests` returns 403 by default on the API and the dashboard, the CLI over HTTP exits 2, and opt-in was needed on the interface that handles the request. Cross-origin, wrong media type, an over-budget request and a non-allowlisted adapter were rejected.
- **Q60 (independent replay).** Yes. Six certificates were exported, replayed with `verify`, and tamper-tested. Three were independently re-derived with integer and `Fraction` arithmetic, and the theta rows had their recorded count arithmetic re-checked. Receipts are in §5.

## 11. Limits

- One model, one session, one Windows host. The Hail check used only two small copied databases, and the Hail test processes running at the time were not mine.
- Cards from production were replayed with this checkout's checker, not the checker of the producing commit. Replay covers what the checker verifies within each stated scope. Theta replay results are not independent derivations.
- The ln 2, theta and mixed-clock remarks are research guidance only and change no result, registry entry or benchmark status.
- **Cross-provider AI review is not independent human peer review.**
