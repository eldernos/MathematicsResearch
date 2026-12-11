# Phase 60 Wave I Hail search ledger

**Finite certificate.** The branch is `research/phase-60-classical-digit-distribution`, based on Phase 59 receipt `28da3c13618aadf70d8c002d9a2c02e8aaaef29e` and verified mathematics commit `3d2f23779f8f7aca95a7f16a57007949ee0d33fb`. This lane made no commits. [Findings and Wave II handoffs](w1-hail-engine-sol.md)

## Preflight and read-only catalogue

- Hail had zero matching worker processes at entry, 2026-12-11 20:59:12 UTC, and on exit, 21:11:00 UTC. All three Phase 59 snapshots matched their published hashes at both checks. Their file mode was `0444`, and their SQLite `integrity_check` returned `ok` under `mode=ro&immutable=1`. The exit check also revalidated the three final Phase 60 snapshots and the exported packet SHA-256 values. [Preflight and exit receipt](manifests/w1-hail-preflight.json)
- The owner CLI at `~/arithmetic-research-explorer` revision `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d` read `~/NormalitySearch` with `--local`. Five databases were available. The frontier reported 200 rows and no skipped certificates or unavailable databases. Query totals for `BC-01`, `BC-04`, `BC-08`, `BC-09`, and `BC-16` were 0, 0, 1, 34,191 and 0. The JSON queries retain the first card and cursor where available. [Catalogue](manifests/catalogue-catalog.json) · [Frontiers](manifests/catalogue-frontiers.json)
- Exported and independently replayed catalogue card `084ec23db04329026199fae562ca08c6de83f4e70a88bac51aa0afeecc90f6a5` for `BC-08`. It certifies the Gaussian identity \(4\arctan(1/3)+4\arctan(1/2)=\pi\). Denominator growth and a digit-law theorem are missing. [Card](manifests/BC-08-catalogue-card.json) · [Export](manifests/BC-08-catalogue-export.json) · [Replay](manifests/BC-08-catalogue-replay.json)
- Exported and independently replayed catalogue card `0006725d52cd363921ae9b1493bab0995ec11c1a07750cd7f20d356b64c41537` for `BC-09`. It certifies the rational-log identity and specified finite arithmetic at radix 2, shift 16 (`GF-235`). The missing hypotheses are a distributional theorem for the complete logarithm and local rates at off-radix node primes. [Card](manifests/BC-09-catalogue-card.json) · [Export](manifests/BC-09-catalogue-export.json) · [Replay](manifests/BC-09-catalogue-replay.json)
- Both card replays returned `verified` and `exact_identity_verified` in compatibility mode. The recorded source revision was `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`. The recorded checker SHA-256 was `a83fc68f288ec3c44918269649a9623f5503f95102d765c0973a44b14071ef2d`. The live checker SHA-256 was `a2d906edcd09bfd3dea56e305feb5490620bd5578410b34596bafe717e6f8b4d`. Cross-provider review is not independent human peer review.

## Checkpoints and replay

Each bounded invocation used one logical CPU, niceness 10, 1 GiB address space, 128 MiB file size, a 145-second CPU cap and a 150-second wall timeout with five seconds of kill grace. Hail ran Python 3.14.4 and SQLite 3.46.1. The worker uses an exclusive writer lock, a 16,384-page database cap and one synchronous transaction per completed stage. It prints start and commit heartbeats and checks the parameters, LF source seals and each completed stage hash before resuming. The split and final receipts confirm that earlier stage hashes and timings stayed identical. A new snapshot is published from an integrity-checked SQLite backup in mode `0444`.

All five Phase 60 Python sources and the pinned Phase 59 log helper pass the embedded zero-float audit. The audit rejects floating and complex literals and constructors, true division and assertions, and rejects all eight intentional mutations for each source. The three full packet replays and the cross-check exit zero and have identical stdout under `python3 -I -B` and `python3 -I -B -O`. Every replay stderr is empty, with SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The cross-check independently reads the clock on all 3,276 logarithm rows and directly sums the raw and short Taylor heads on 13 rows, including binary shift 5168. It checks the paired floor inequalities through cut 2,048 and verifies witnesses for 32 interior and 72 boundary-only cyclic components across all omission cases. It checks 55 convolution rows per root and radix and independently removes the common coordinate square from every homogeneous floor gcd. The cross-check SHA-256 is `6bf582eb3daa501ac52270c491a4dbe67c570977fdcd5487907486b3f75232ca`. [Cross-check and all source digests](manifests/w1-hail-crosscheck.json)

### `p60-ln2-same-rows` · CPU 6 · 2/6 → 6/6

Stop after the last even shift in \(B_{2187}\), with all rows in packets \(9,27,81,243,729,2187\) committed. Each stage stores exact shifts, clock blocks, raw and short heads, separation and joint entropy comparisons. The direct Taylor and atanh enclosures agree for every native terminal word. Final slot `p60-ln2-same-rows-v3`. The first sealed slot contains the projected comparison on its clearance rows. A second run stopped at the \(q=243\) fixture when it extended the projected grid to the full packet. The final run uses the published \(\lceil(q+1)/3\rceil\) BA-268 grid and evaluates that lift on the entire packet whenever there is a nonzero class.

- Compute 7,445,076,321 ns. Snapshot 1,265,664 bytes, SHA-256 `775e23e8b4bd4680dce6ab2b1a2a829f69f644949adb0c31f7e655a91b57f498`.
- Packet SHA-256 `0630a959f74fb9d3bfb6fa3ad6277faaae5bb6244a00bc792475e6c3b8fa84b0`. Each replay stdout SHA-256 `864b73d3df847c8889300a2e03daf7934dd298c8c6245d7e04a9a51d26d68463`. [Packet](manifests/p60-ln2-same-rows-results.json) · [Receipt](manifests/p60-ln2-same-rows-receipt.json)

### `p60-phi-paired-floors` · CPU 7 · 3/6 → 6/6

Stop after cuts 0–2,048, all 54 graph cases at their length-32 itinerary census, and 32 convergents per family through four cuts beyond each denominator-squared horizon. The internal graph census uses the entire forward-closed partition and classifies every cyclic component. Final slot `p60-phi-paired-floors-v2` adds exact witnesses and unique internal successors for the rejected boundary-only cycles.

- Compute 13,626,805,936 ns. Snapshot 3,039,232 bytes, SHA-256 `8173a6bc3862cf5a4bd95cc07a5b201bf0549178a5d266b55e10644e4df987e0`.
- Packet SHA-256 `01f227762dbd77b2751254a987dff8bf5171781c49413abe51a7c195b53b2db9`. Each replay stdout SHA-256 `860daea52b9877247adf25966a6cef3e0874055d9ed1a9ce38bf528adade90a8`. [Packet](manifests/p60-phi-paired-floors-results.json) · [Receipt](manifests/p60-phi-paired-floors-receipt.json)

### `p60-quad-opp-carry` · CPU 8 · 4/9 → 9/9

Stop after the four carry scans through cut 32,768 and five floor-gcd scans through cut 512. The trial-factor cap is 10,000, with any remaining unresolved factor retained explicitly. Final slot `p60-quad-opp-carry`.

- Compute 2,309,075,159 ns. Snapshot 3,919,872 bytes, SHA-256 `e51782ac09f692226f1256b92bc78f06c98b9c51b47611d1ad08f641049a6907`.
- Packet SHA-256 `670125b0bfdd0617ef5fe72822150a8b5a44718ae573391946745dcd158318bf`. Each replay stdout SHA-256 `8e165b084854c7ff9fa719c4a91f997e62d0200d9c026c2c174ec2a98735b433`. [Packet](manifests/p60-quad-opp-carry-results.json) · [Receipt](manifests/p60-quad-opp-carry-receipt.json)

## Exact restart and offline replay

Run the following on Hail via `ssh hail`. The existing LF source bytes are in `~/NormalityRuns/phase60/manifests`. For a fresh run choose a new `slot` and include the first two bounded commands to capture the split. For an interrupted run keep its existing slot and skip those two commands. If a destination already contains a SQLite seal, choose a fresh destination. Sealing refuses to overwrite an existing file. A restart retains the previously committed stages and redoes any interrupted stage.

```bash
cd ~/NormalityRuns/phase60
set -euo pipefail
w=manifests/phase60_hail_worker.py

# job / final slot / CPU / split count
# p60-ln2-same-rows / p60-ln2-same-rows-v3 / 6 / 2
# p60-phi-paired-floors / p60-phi-paired-floors-v2 / 7 / 3
# p60-quad-opp-carry / p60-quad-opp-carry / 8 / 4
job=p60-ln2-same-rows
slot=p60-ln2-same-rows-repeat
cpu=6
split=2

bounded() {
  taskset -c "$cpu" nice -n 10 prlimit --as=1073741824 --fsize=134217728 --cpu=145 -- \
    timeout --kill-after=5s 150s "$@"
}

bounded python3 -I -B "$w" "$job" run "jobs/$slot" --stages "$split" | tee "receipts/$slot.split.ndjson"
bounded python3 -I -B "$w" "$job" status "jobs/$slot/checkpoint.sqlite" > "receipts/$slot.split.status.json"
bounded python3 -I -B "$w" "$job" run "jobs/$slot" | tee "receipts/$slot.resume.ndjson"
bounded python3 -I -B "$w" "$job" status "jobs/$slot/checkpoint.sqlite" > "receipts/$slot.status.json"
bounded python3 -I -B "$w" "$job" seal "jobs/$slot" "snapshots/$slot.sqlite" > "receipts/$slot.seal.json"
bounded python3 -I -B "$w" "$job" export "snapshots/$slot.sqlite" > "manifests/$slot-results.json"
bounded python3 -I -B "$w" "$job" replay "manifests/$slot-results.json" > "receipts/$slot.plain.json" 2> "receipts/$slot.plain.stderr"
bounded python3 -I -B -O "$w" "$job" replay "manifests/$slot-results.json" > "receipts/$slot.opt.json" 2> "receipts/$slot.opt.stderr"
test ! -s "receipts/$slot.plain.stderr" && test ! -s "receipts/$slot.opt.stderr"
cmp "receipts/$slot.plain.json" "receipts/$slot.opt.json"
```

For offline packet replay from a Linux checkout, use the following commands. Repeat each with `-O` after `-B`. The log worker needs the existing pinned `scripts/phase59_hail_log.py` next to the Phase 60 scripts. Packet replay uses no SQLite snapshot or catalogue.

```bash
python3 -I -B scripts/phase60_hail_worker.py p60-ln2-same-rows replay notes/phase60/manifests/p60-ln2-same-rows-results.json
python3 -I -B scripts/phase60_hail_worker.py p60-phi-paired-floors replay notes/phase60/manifests/p60-phi-paired-floors-results.json
python3 -I -B scripts/phase60_hail_worker.py p60-quad-opp-carry replay notes/phase60/manifests/p60-quad-opp-carry-results.json
python3 -I -B scripts/phase60_hail_crosscheck.py notes/phase60/manifests
```

To repeat the read-only owner queries, use `cd ~/arithmetic-research-explorer` and `export ARITHMETIC_ENGINE_DATA_DIR="$HOME/NormalitySearch"`. Use `python3 -B scripts/arithmetic_research_engine.py catalog --local`, then substitute `frontiers --local` and `query --local --target-constant BC-09 --limit 1`. Substitute any of the five recorded target IDs for that query. To replay an exported card, run the same CLI with `verify CERTIFICATE.json` and the corresponding export.
