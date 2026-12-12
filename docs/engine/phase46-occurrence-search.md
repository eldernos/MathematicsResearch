# Occurrence certificates and scratch searches

Phase 46 adds five replayable checkers. Every word is an array of integers in digit order, including leading zeroes. Bases run from 2 to 36. Rational certificate inputs use JSON integers or fraction strings such as `"2/3"`. The optional `open_problem` attaches an EOP-01 through EOP-15 research label. A label records relevance to a question. It carries no assertion about the question's status.

## Checker inputs

### Guarded word hits and return schedules

`phase46-digit-word-hit` accepts `base`, `word` and a `box` with `lo`, `hi` and Boolean `upper_closed`. The lower endpoint is closed. The optional `start` and `stop` select an inclusive start and exclusive stop. The defaults inspect start 0 alone. A word at shift *j* starts with the digit at position *j* + 1. The optional `stride` and `phase` restrict starts to one congruence class. At most 256 starts can be inspected below shift 2048.

The finite receipt gives the forced hits, forced misses, unresolved starts and count bounds over every real in the submitted box. When the finest scaled interval contains at most 4096 possible integers, the checker uses their shared carries to compute exact count extrema. Linking a box to a named real requires an enclosure proof.

Replace `box`, `start` and `stop` with `cube_offset` to check the Euler product cube schedule in the stated radix. The checker solves the signed coefficient congruence for a fixed offset. A successful receipt gives starting levels in an arithmetic progression and a triangular start rule. The exact floor identity supplies the all-prefix lower count for every word, including the constant words made entirely of 0 or *b* − 1. Theorem 11 excludes those two words from its sharp asymptotic formula because constant runs can supply additional hits. If the selected offset has no qualifying alignment class, the receipt records the missing return condition. [Digit recurrence and Euler cube proof](../../notes/phase46/w1-a-digit-recurrence-sol.md)

### Stationary lower-frequency duals

`phase46-stationary-lp` accepts `base`, `word`, `width`, `alpha`, `beta` and `primal`. Variables are the length-`width` words in radix-code order, with at most 256 variables. The objective sums masses of variables whose prefix is `word`. The equality rows start with total mass 1, followed for widths greater than one by one outgoing-minus-incoming row for each length-`width - 1` word, in radix-code order. Keep the redundant flow rows in the submitted `alpha`.

Append `equalities` and `inequalities` as arrays of `[row, rhs]` pairs. Inequalities have orientation *row · f* ≥ *rhs*. With only the automatic rows, a stationary measure supported on a constant sequence avoiding the word has objective zero. A positive margin therefore requires additional rows. Use `justification` to identify the arithmetic claim or proof locator that would place every actual cluster point in the polytope. The checker verifies feasible primal masses, nonnegative inequality prices, each dual coordinate inequality and a strictly positive rational margin. The receipt is conditional on the additional rows for the actual orbit. [Stationary polytopes and rational dual proofs](../../notes/phase46/w1-a-digit-recurrence-sol.md#a4-stationary-polytopes-and-rational-dual-proofs)

### Partial coverage and seams

`phase46-coverage-transfer` accepts `base`, `word`, `prefix` and disjoint `windows`. Each window gives a zero-based `start`, its model `digits`, and optional `uncertain` offsets relative to that window. A count through `prefix` uses starts below `prefix` and can read digits beyond it. The checker reports clipped interior starts, starts whose words cross a seam, uncovered starts and stitched seams with all letters certified. A word can cross several joins and is counted by its starting index. Uncertain letters permit exact forced-miss tests as well as conservative upper and lower bounds on all completions of the certified digits.

With `coverage` = ρ, optional `model_frequency` = *p* (default *b*⁻ᴸ) and a `justification`, the receipt also verifies the conditional bound *f*⁻ ≥ ρ*p*. The remaining hypotheses are all-prefix lower coverage after clipping, a model count ≥ *p* times usable starts minus *o*(*N*) and *o*(*N*) transfer losses. The finite windows supply exact local accounting. [Stoneham window transfer](../../notes/phase46/w1-bc-stoneham-transfer-sol.md#1-transfer-on-clipped-windows-b1)

### Order lifts and concentration

`phase46-order-lift` accepts `base`, `multiplier`, `length`, `numerator`, `source_order` and `destination_order`. A period stands for `numerator / (base^length − 1)`. The checker reduces the multiplied numerator modulo the denominator and verifies both exact cyclic orders, including nonuniformity at the next width. The count law applies at every prefix in the limit for the two rational periods. This replays length-32 binary lifts from orders 2 and 3 to order 4 using multipliers 53 and 89. [Arithmetic order ladders](../../notes/phase46/w1-de-log-order-sol.md#5-arithmetic-order-ladders-e)

For a concentration certificate supply `base`, `multiplier` and optional `width` (default 1). Supply `prices` in radix-code order and an optional fixed `phase` (default zero), or supply `phase_prices` with one vector for each fixed phase *k*/(*b* − 1), in increasing *k*. Each cycle must cost at least its length at the submitted prices. The result gives a radius, an upper bound and the coefficients of the excess cylinder error and the reciprocal-prefix correction. With prices for all phases, it also gives the discrepancy limsup upper bound for width-normal inputs. Grid size, number of prices and common cycle length are bounded. [Multiplier concentration and discrepancy](../../notes/phase46/w1-wildcard-sol.md)

### Forbidden-word models

`phase46-missing-digit-model` accepts `base`, a forbidden `word`, and a canonical periodic `period`. An optional `alphabet` restricts the digits, and `block_length` selects a finite block length at least the word length. The checker tests avoidance across the period seam and counts all internally avoiding blocks via prefix states. For *A* admissible length-*m* blocks, submultiplicativity gives entropy ≤ log(*A*)/*m* < log(*b*). The forbidden cylinder gives a discrepancy lower bound of *b*⁻ᴸ for any real whose canonical expansion lies in the subshift. If the alphabet contains two choices and excludes a letter of the forbidden word, the receipt also supplies an irrational model with markers at the triangular positions. The markers have unbounded gaps and recur infinitely, which rules out eventual periodicity. [Restricted digits and obstructions](../../notes/phase46/w1-a-digit-recurrence-sol.md#a3-restricted-digits-and-arithmetic-obstructions)

## Finding proofs and open conditions

Use the same selectors on `frontiers` and on the catalogue form of `query`. The API equivalents are `GET /api/v1/frontiers` and `GET /api/v1/certificates`, with underscores in parameter names.

```sh
python scripts/arithmetic_research_engine.py frontiers --local --radix 3 \
  --target-digit 1 --objective infinite_occurrence --open-problem EOP-14
python scripts/arithmetic_research_engine.py query --local --radix 3 \
  --target-word 012 --objective finite_lower_frequency --conclusion-scope finite \
  --coverage-scope finite --min-coverage 3/5
```

`target_digit` matches single-digit objectives and uses a decimal digit value (0 through 35). `target_word` matches the entire word and accepts compact radix symbols or comma-separated decimal digit values. The finite objectives are `finite_occurrence`, `finite_lower_count` and `finite_lower_frequency`. The last is the guaranteed count divided by the number of prefix starts. The asymptotic research objectives are `infinite_occurrence`, `lower_count`, `positive_lower_frequency`, `strict_discrepancy`, `first_order_normality`, `higher_order_normality` and `nonnormality`. Existing proof-accessibility objectives remain available.

`conclusion_scope` selects `finite`, `conditional` or `paper` results. `coverage_scope` selects the same labels on recorded coverage where available. Phase 46 provides `finite` coverage from measured windows and `conditional` coverage from a submitted all-prefix premise. `min_coverage` applies an inclusive exact threshold in [0, 1] to computed `finite_coverage` by default. With an explicit `coverage_scope`, it applies to the `coverage` recorded for that scope. A conditional transfer row can show both values, including an asserted coverage of 1 alongside measured coverage of 0.

`scope_kind` identifies the mathematical subject as `finite_window`, `real_number_family`, `rational_period` or `subshift_model`. Order-lift results establish exact orders for the submitted rational periods. Applying those frequency conclusions to a named real requires an arithmetic proof of the requisite limiting frequencies. A forbidden-word model applies to a named real once its canonical expansion is proved to belong to the subshift. The profiles record those open conditions beside the conclusions they support.

## Running a bounded scratch manifest

Run `python scripts/arithmetic_research_engine.py scratch-run MANIFEST.json`. Set `checker_revision` to the current checker SHA-256, available in the `checker_sha256` field of a local certificate replay. In a checkout with no certificate, run `python -c "from arithmetic_engine.verifier import fingerprint; print(fingerprint())"` from `scripts/`.

```json
{
  "schema": 1,
  "objective": "finite_lower_count",
  "search_domain": {
    "adapter": "phase46-digit-word-hit",
    "inputs": [
      {"base": 2, "word": [0, 0], "box": {"lo": "1/5", "hi": "1/4", "upper_closed": false}}
    ]
  },
  "resource_budget": {"max_candidates": 1, "max_wall_seconds": 20, "max_certificate_bytes": 16384},
  "checker_revision": "REPLACE_WITH_CURRENT_SHA256",
  "acceptance_criteria": {
    "evidence": "Finite certificate",
    "minimum": {"metric": "count_lower", "value": 1}
  },
  "output_format": "arithmetic-engine-certificate-v1"
}
```

The manifest is bounded to 64 KiB, 256 submitted candidates, 300 worker wall seconds and at most 2 MiB of accepted certificate JSON. A manifest with `Finite certificate` evidence must choose a finite objective. An optional exact minimum may select `count_lower`, `lower_frequency`, `conditional_lower_frequency`, `finite_coverage`, `finite_lower_frequency`, `destination_order` or `discrepancy_lower`. The parent checks each certificate ID, re-executes the checker and byte-verifies the certificate before publishing any batch. A timeout, certificate budget failure or rejected worker response is recorded in the scratch database receipt.

Each attempt uses a fresh SQLite database under the scratch root. The default root is `phase46-scratch-v1/runs` under the configured operational state directory. `--scratch-dir` selects another root outside permanent storage. The command rejects the configured production root (including `ARITHMETIC_ENGINE_DATA_DIR`), its descendants and linked scratch paths. An OS lock serializes runs and claim maintenance for that operational state. A claim blocks the same checker, objective, adapter, candidate set and acceptance criteria across scratch roots once its completed receipt is stored. An unfinished, failed or over-budget attempt may be retried with the same or a larger budget. Its previous receipt remains at the path it returned. Use the regular `verify` command to replay any exported certificate.

Run `python scripts/arithmetic_research_engine.py scratch-claims list` to inspect the local registry, which holds up to 1024 claims. Use `scratch-claims prune-failed` to remove unfinished claims or `scratch-claims clear-scratch-claims` to also forget completed claims and permit resubmission. Maintenance removes only claim metadata in `phase46-scratch-v1/claims`. It preserves scratch databases and certificate files.
