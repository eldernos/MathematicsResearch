# R1-Hail-Sonnet: cross-provider review of W1-Hail (Phase 54 Wave I)

**Reviewer:** R1-Hail-Sonnet (`claude-sonnet-5-5`, Anthropic). **Author under review:** W1-Hail (`gpt-6.2-sol`, OpenAI).
**Base:** `7e0812e972c416fdc47b9e98d7b6292c8d66d113` on `research/phase-54-arithmetic-certificate-search`. The Hail artifacts under review are untracked in the working tree.
**Reviewed:** `notes/phase54/w1-hail-engine-sol.md`, `notes/phase54/search-runs.md`, `notes/phase54/manifests/*`, `scripts/phase54_hail_{q_worker,q_diagnostics,legendre}.py`.

**Scope and evidence status.** This is a cross-provider AI review. It is **not** independent human peer review. Everything I ran is a local, read-only **Finite certificate** replay. I changed no file except this one, committed nothing, and touched nothing on Hail. Hail-only facts are listed under "Reported, not verified". Nothing I found changes any evidence label, registry entry or benchmark status.

## Verdict: Accept with minor fixes

No Critical or Major findings. Every exported witness passes the pinned Phase 52 checker with a strictly negative exact bound and an exhaustive sector cover, in both normal and `-O` modes. The calibration numbers, the Legendre controls and the 95-pair comparison reproduce byte-for-byte. The Minor items below are operational or provenance hygiene, plus the `?` glitch you asked me to flag.

## Local witness replay receipt

Environment: local Windows host, CPython 3.13.13 (Hail used 3.14.4). Replay used the pinned checker `scripts/phase52_w2_ex_q_sol.py`, SHA-256 `678a3909a421fbeaf5421481ff74744437e0e241d7cfff1dffa43eb74002a45b`. That matches `CHECKER_SHA` in the worker, the diagnostics script and the ledger.

The worker could not be launched directly on Windows, because it fails at its top-level `import fcntl` (finding m1). I ran the **unmodified** worker through a scratchpad launcher, `C:\Users\chaos\AppData\Local\Temp\claude\dd2668bf9699e17b\c6ea9dff-339a-4781-b938-d7fcc80a94ee\scratchpad\run_worker.py`. It injects an empty `fcntl` stub and calls `runpy.run_path` on the worker with `run_name="__main__"`. The `replay` path never uses `fcntl`. Each witness was replayed with `python -I -B` and with `python -I -B -O`.

| Witness (SHA-256 prefix) | Cursor | `d` | Sectors | Rows | Depth | Max bits | Terms | Worst row | Ceiling (millionths) | `-I -B` | `-I -B -O` |
|---|---:|---|---:|---:|---:|---:|---:|---|---:|:---:|:---:|
| `q-149_1000@8` (`1ee6ea36`) | 2 | 149/1000 | 8 | 85 | 4 | 18 | 2631 | 33 `(2,3,2)` | −56 | accepted, rc 0 | accepted, rc 0 |
| `q-31_200@8` (`e914536d`) | 9 | 31/200 | 8 | 148 | 5 | 18 | 3856 | 64 `(2,4,6)` | −264 | accepted, rc 0 | accepted, rc 0 |
| `q-7_50@8` (`dd7aab74`) | 18 | 7/50 | 8 | 36 | 3 | 13 | 584 | 34 `(2,3,3)` | −2 | accepted, rc 0 | accepted, rc 0 |
| `q-743_5000@8` (`7daee300`) | 6 | 743/5000 | 8 | 85 | 4 | 16 | 1547 | 27 `(2,2,1)` | 0 (exact bound negative) | accepted, rc 0 | accepted, rc 0 |
| `q-3_20@8` (`57af11aa`) | 20 | 3/20 | 8 | 99 | 5 | 16 | 1843 | 29 `(2,2,6)` | 0 (exact bound negative) | accepted, rc 0 | accepted, rc 0 |
| `q-14_125@4-lean-kinds` (`50e588d5`) | 1 (probe DB) | 14/125 | 4 | 7 | 2 | 10 | 97 | 4 `(1,1)` | −1 | accepted, rc 0 | accepted, rc 0 |

Full SHA-256 values of the local copies:

- `q-149_1000@8.json`: `1ee6ea363b9610b97f33431cc123e554704e0dedb355deb20c2f77c73fcd5074`
- `q-31_200@8.json`: `e914536d81e4e244f1d02d30bda58ddda7e81e4b4f435a7f53a8df45b779943c`
- `q-7_50@8.json`: `dd7aab74f542e17a5fbbf8e2083d6e85508b4d168ad6a61ccef994355a8646bf`
- `q-743_5000@8.json`: `7daee300bddb4e9445986a9b825e44ec499a482edb92d8357e13cf5b61cb14d2`
- `q-3_20@8.json`: `57af11aae2abf656bf5d8aea0790de89bf033950935090578309b752a4592a42`
- `q-14_125@4-lean-kinds.json`: `50e588d57cbb30a3e13a807edd088c20be401ea1f9727d0de1bbe243d8ccf41d`

The replay compares its own `encode(result)` to the witness's stored `verification` byte-for-byte, including the exact `Fraction` `worst_bound` string. So the stored exact bounds, row counts, depths, bit sizes and kind sets were reproduced, not merely re-accepted. All six rows of the table match the figures in `w1-hail-engine-sol.md` (rows, depth, bits, terms, ceilings). The thresholds `5743/5000`, `231/200` and `139/125` are `1 + d` for the replayed `d` values.

**Calibration** (`scripts/phase54_hail_q_diagnostics.py`, run locally with `python -I -B`):

- The checker audit, trigonometric calibration and 85-row depth-4 cover passed.
- Ceilings in millionths were `297/2000: −1302`, `743/5000: −880`, `149/1000: +808`, `3/20: +5027`. The script's own `EXPECTED` assertion enforced these.
- At `149/1000` exactly two rows are nonnegative: row 56 `(2,2,3,3)` with +808, and row 33 `(2,3,2)` with +436. The next row, 48 `(2,2,2,3)`, has −3921.
- At `3/20` three rows are nonnegative: 56 (+5027), 33 (+4658) and 48 (+323). The ledger says only that row 56 controls all four thresholds and that row 33 is also nonnegative at `149/1000`. It never says row 48 is nonnegative at `3/20`, though the table in the note shows +323.
- All 30 rows in the two "fifteen worst rows" tables (index, exact fraction, ceiling) match my recomputation. Both quoted nonnegative-row blocks (`bound`, `upper`, `lower`) match rows 56 and 33 exactly.
- With CRLF stripped, my output has SHA-256 `62deb1a9061b8450112e45fbf2ffbe5776c86cc23e3c7aca2d7499e586d5a1d9`. This **equals** the ledger's `receipts/q-rows.json` hash.

**Legendre pilot** (not strictly requested, but cheap to check):

- `legendre-controls.json` has SHA-256 `f663185f…`, equal to the ledger.
- Submitting it to a fresh local database gives job ID `da3ea0ae506ed2cb9ec8f750c953b271b138604358df54ddef2ecec89c540d56`, **identical** to the Hail job ID in the ledger. The job ID is derived from the manifest, so Hail ran this manifest.
- The eight units completed with cursor 8/8. I exported eight cards, and all eight verified with the engine's stock checker SHA `32dc53f4…`.
- `phase54_hail_legendre.py` then ran against the cards. With CRLF stripped, its output SHA-256 is `8ef2be4eba1e8052bd6131716ef381ba47e65823f7182fd91e45931284e5291e`. This **equals** the ledger's `receipts/legendre-matched.json` hash, so the whole 95-pair comparison is byte-identical to Hail's.
- The gcds with the three-node denominator are `140, 34020, 3780, 280` at `q=9` and `78278200, 171194423400, 19021602600, 156556400` at `q=27`. All reduced numerators and denominators in the note match.
- All 95 displayed cells (signed error, digit boundary distance, two-digit boundary distance) match within rounding.
- The Phase 53 source SHA `6b9c9b09…` matches the local file. Windows `(6–10)` and `(15–28)` are the intersection `⌈(q+1)/2⌉..⌊(3q−5)/2⌋` with `⌈(p+1)/2⌉..p−1`, which I recomputed.
- Three-node values were also recomputed independently from Phase 53 functions, and they match.

I could **not** compare `legendre-controls.json` against the literal §III JSON in the original task brief, because §III is not in the repository or the notes I could read. The evidence above shows the manifest is exactly what Hail ran. It is also structurally valid for the `legendre-window` adapter: target `ln 2`, base 4, and `n ∈ {8,9,10,18,26,27,28,54} = {q−1, q, q+1, 2q}` for `q ∈ {9, 27}`. That is consistent with the CHECKPOINT lane description. The coordinator should diff it against the §III text.

## Findings

### Critical
None.

### Major
None.

### Minor

**m1. The worker is Linux-only even for read-only subcommands.**
`scripts/phase54_hail_q_worker.py:4` has `import fcntl` at module level. On Windows, `replay`, `status` and `export` die with `ModuleNotFoundError` before argument parsing (reproduced). Only `run` needs `fcntl`, at line 367.
- Fix: do not edit the committed file in place. The live Hail job binds `worker_sha256` into its metadata and refuses to resume under a different worker (lines 380–385), and the ledger pins `2d21132a…`. Either document "Linux-only; replay locally via a stub", or publish a separate portable replay entry point, for example in the Wave III handoff.

**m2. Witness provenance is thin, and the exports are not hash-pinned in the ledger.**
- The ledger records SHA-256 for the checkpoints, receipts and manifests, but not for the six exported witness files. It records only the hash of the Hail-side index `receipts/q-handoff.sha256`.
- The local copies cannot be tied to that index from the repository. The six SHA-256 values above should be added to the ledger.
- The witness JSON carries `job`, `cursor`, `d`, `checker_sha256` and `verification`. It carries no manifest SHA, worker SHA or database ID.
- `JOB` is a constant, so the probe witness `q-14_125@4-lean-kinds` (cursor 1 of `q-lean-kinds-probe`) is labelled `P54-Q-Sector-Opt`, the same job name as the main run. Its content cannot say which database it came from.
- The ledger mentions "seven witnesses" exported from the cursor-15 snapshot and "six" at handoff (cursor 29). It does not list the keys in either set. The six local files include one probe-DB witness, so the sets are different subsets.
- This does not weaken the mathematics, since each witness replays on its own. It weakens the audit trail.

**m3. Operational edge cases in `run()`.**
- *Heartbeat stops on SIGTERM.* `signal.signal(SIGTERM, …)` sets the same `stopped` event that stops the heartbeat thread. After SIGTERM the heartbeat stops at once, but a long stage in progress keeps running and can commit. A watcher would see a stale heartbeat on a live process.
- *Failures leave no trace.* If a stage raises (for example the `lean_only` whitelist `ValueError`, or `evaluate`'s "zero lower weights"), `finally` writes `status: "interrupted"`. The cursor does not advance, and no exception text is recorded in `checkpoint.json`. A restart re-runs the same deterministic stage and fails the same way, which is a "poison stage" stall. A `failed` status with the exception text and cursor would help.
- *Lock failure is a raw traceback.* A second writer is correctly excluded by `LOCK_EX|LOCK_NB`, but the failure is a bare `BlockingIOError`, not a message naming the lock file.
- Checkpointing itself is sound. The trial row and the `best` update commit in one `with db:` transaction. The cursor is derived from `MAX(cursor)` of `trials`, and `cursor` is the primary key, so there is no duplicate work on resume and no skipped stage.

**m4. The ledger is stale in one place, and one manifest is unhashed.**
`search-runs.md:129` says "The Euler batch awaits W1-E's run-domain and witness manifest." `manifests/euler-moving-mod-batch.json` now exists. It has `status: "prepared"`, `owner: "W1-Hail"`, base `7e0812e9`, `verifier_sha256` `4b562bde…` (which matches the local `phase54_w1_e_astra.py`), and the scope line "Wave II search request only. No Hail execution is represented by this file." Its SHA-256 is `d8f5c2f2a6ff5758b813ff2c4e25a716ffd3028421dd767d54bc61b6790444b3`. Please update the ledger line and record the hash. Its `completed` key (`closed_through_product: 277`, 272 branches, 351 stages) is W1-E's reported coverage. I did not audit it, and it sits under a file that says nothing ran, so a name like `w1e_reported` would be clearer.

**m5. Formatting glitch: `?` in the Legendre table headers (the encoding issue you asked me to flag).**
`w1-hail-engine-sol.md` lines 101 and 139 contain `| Head | Shift | Signed scaled error ? | Digit boundary distance ? | Two-digit boundary distance ? |`. Each header line carries three literal `0x3F` bytes. The file is valid UTF-8 without a BOM, and other non-ASCII characters (`−`, `Δ`) survived elsewhere in the file. So this is not a display problem. The symbol was lost to lossy transcoding in the table generator (a non-UTF-8 locale or encoding on Hail, so an unencodable glyph became `?`) before the text reached the file. I take the intended character to be `≈`, as you said, or a similar unit marker; the file does not say which.
- Fix: replace the three `?` with explicit definitions that match the prose at line 85, for example `Signed scaled error 4^n (ln 2 − R)`, `Digit boundary distance (4^n R to ℤ)` and `Two-digit boundary distance (4^n R to (1/16)ℤ)`.
- Make the generator write UTF-8 explicitly, or set `PYTHONIOENCODING=utf-8` on Hail. The generator is not in the repository.
- Because the content in every row matches, this changes no numbers.

### Nit

- **n1.** `scripts/phase54_hail_legendre.py:61` only checks that each card's target enclosure overlaps the 201-term atanh bracket. A rigorous enclosure must contain the bracket's `ln 2`, so overlap is necessary but weak. A containment test against `ln 2` would be stronger.
- **n2.** In the 95-pair table, "Signed scaled error" displays the **lower** endpoint of the exact error interval. The note says the displayed values are rounded but does not say they are lower endpoints. The interval is tight enough that this makes no visible difference.
- **n3.** `w1-hail-engine-sol.md:234` says the `14/125` probe "kept the original seven-sector cover". It is a **4-sector** (quadrant) cover with **7 rows**.
- **n4.** The file name `…@4-lean-kinds.json` and the phrase "existing Lean certificate's upper kinds" could be read as Lean-checked. The `14/125` witness is a Python-replayed **Finite certificate**. The note's first paragraph already keeps the Lean benchmark at `111/100`. I would repeat "not Lean-checked" next to `139/125`.
- **n5.** `import time` in the worker is unused.
- **n6.** `Checker.basis_column` temporarily rebinds `upper_envelope` inside the pinned checker's namespace during discovery. It restores the original in a `finally` block, and the exact `evaluate` path always runs on the unpatched checker, so acceptance is not affected. It is worth keeping discovery and acceptance in separate `Checker` instances, so the property is visible in the code.
- **n7.** The "Wave II adapter and scoring hook" section has no evidence label. It is a design note and could be labelled so.
- **n8.** The ledger's `P54-Q-Calib` and `P54-Log-Legendre-Pilot` sections give no UTC start or end times, though the inventory and Q-Sector-Opt sections do. The ledger lacks a restart command only for the completed probe, which is fine since it finished.

## Checklist results

1. **Exact replay.** All six witnesses replay strictly negative with exhaustive `sector_cover`, in both modes. Calibration is reproduced, including the two failing rows at `149/1000`. **Pass.**
2. **Code hygiene.**
   - *Exact acceptance:* the replay path uses only the standard library and `Fraction`/`int`. The pinned checker has no float literals, `assert`, `/` or `__debug__` (enforced by its own `audit_source`), so `-O` cannot change behaviour. NumPy and SciPy are imported lazily inside `Discovery.__init__`, so discovery is cleanly separated from acceptance. `evaluate` also revalidates integer types, sector range and nonzero lower weights, and the checker's `require` calls reject nonpositive weights and bad kinds. **Pass.**
   - *Checkpointing and locking:* **Pass**, with m3.
   - *Ledger metadata:* hosts, UTC timestamps for the long run, DB and job IDs, SHA-256 values, committed cursors, budgets, sealed snapshots and restart commands are present. Gaps are m2, m4 and n8.
   - *Evidence labels:* each section is `Finite certificate` or operational. The consequence `β₂ > 231/200` is explicitly tied to the Phase 52 **Paper proof** transfer plus compactness. Nothing is called `Kernel-verified`. No benchmark ID `BC-nn`, registry entry or status is touched. Self-review and cross-model review are disclaimed as not independent human peer review. **Pass.**
3. **`?` glitch:** literal `0x3F` from lossy transcoding, not a rendering bug (m5).

## Reported, not verified (Hail-only)

I could not check these locally:

- The host inventory, PIDs and detached-process observations.
- The sealed SQLite snapshots and their integrity and hash claims.
- Resource limits, timings and the `receipts/*` files other than the two I reproduced byte-for-byte (`q-rows.json`, `legendre-matched.json`).
- The failed-stage claims (for example the five higher quadrant excesses, "prefix `(1,1)` controlling each trial"). No failed witnesses are exported, so these rest on the Hail database.
- That the six local witness files equal the files in Hail's `receipts/q-handoff` (m2).

## Recommended minimum fixes before commit

1. Update `search-runs.md:129` and add the hashes in m2 and m4.
2. Repair the `?` headers (m5).
3. Correct the "seven-sector" wording (n3).
4. Leave `phase54_hail_q_worker.py` byte-identical, so the live job can still resume. Handle m1 and m3 in the Wave III handoff or in a separate portable replay file.
