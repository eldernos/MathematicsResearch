# Phase 59 Wave I Hail search ledger

**Finite certificate.** Mathematical baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`, branch `research/phase-59-classical-digit-distribution`, checkout receipt `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`. The three final jobs are complete and sealed. The research lanes retain responsibility for proof and benchmark conclusions. [Mathematical findings and Wave II handoffs](w1-hail-engine-sol.md)

## Preflight and resource limits

- Hail had zero matching search workers on entry at 09:13:42 UTC on 2026-12-11. The three Phase 58 snapshots matched their published SHA-256 seals and were mode `0444`. After the searches they still matched, and all three returned `ok` from SQLite `integrity_check` opened with `mode=ro&immutable=1`. The final worker scan found zero matching processes at 09:27:33 UTC. [Preflight and final receipt](manifests/w1-hail-preflight.json)
- The owner checkout `~/arithmetic-research-explorer` was at `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d`. The CLI used `--local` for all reads against `~/NormalitySearch`. Five databases were available. The frontier returned 200 rows with zero skips and zero unavailable databases. Queries returned 0, 0, 1, 34,191 and 0 rows for `BC-01`, `BC-04`, `BC-08`, `BC-09` and `BC-16` respectively. Two payloads were exported into the isolated Phase 59 tree and independently replayed.
- `BC-08` card `084ec23db04329026199fae562ca08c6de83f4e70a88bac51aa0afeecc90f6a5` verifies the Gaussian identity 4 arctan(1/3) + 4 arctan(1/2) = π. Denominator growth and digit-law theorems are missing. [Export](manifests/BC-08-catalogue-export.json) · [Replay](manifests/BC-08-catalogue-replay.json)
- `BC-09` card `0006725d52cd363921ae9b1493bab0995ec11c1a07750cd7f20d356b64c41537` verifies a rational-log identity and its specified finite arithmetic at radix 2, shift 16 (`GF-235`). It lists a distributional theorem for the complete logarithm and local rates at off-radix node primes as missing. [Export](manifests/BC-09-catalogue-export.json) · [Replay](manifests/BC-09-catalogue-replay.json)
- Both replays returned `verified` and `exact_identity_verified` in compatibility mode. Both card sources were at `9a22456fdad3d39dd9ec19500dc11494a24fa9d7` with recorded checker `a83fc68f288ec3c44918269649a9623f5503f95102d765c0973a44b14071ef2d`. The running checker was `a2d906edcd09bfd3dea56e305feb5490620bd5578410b34596bafe717e6f8b4d`. [Full card metadata](manifests/w1-hail-preflight.json)
- Each bounded invocation ran with one logical CPU, niceness 10, 1 GiB address space, 128 MiB file size, 145 CPU seconds, and a 150-second timeout with five seconds of kill grace. The worker takes an exclusive writer lock and commits each stage in a synchronous SQLite transaction, with a 16,384-page cap. It prints heartbeats before computation and after the commit, validates source hashes and stage seals on resume, and seals a new immutable snapshot after an integrity check. CPython was 3.14.4 and SQLite was 3.46.1.
- Each of the four Phase 59 scripts uses LF bytes and passed the embedded AST audit, which rejects true division, `assert`, inexact literals and constructors. The worker also audits the two pinned Phase 58 dependencies. All four standalone audits and all three full packet replays exited 0 in both `python3 -I -B` and `python3 -I -B -O`, with byte-identical stdout and empty stderr. The empty stderr SHA-256 is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. [Standalone hashes](manifests/w1-hail-preflight.json)
- A separate Hail check reconstructed all 1,197 ternary rows from their words, all 3,276 Stoneham labels from the explicit clock, and 11 log rows by direct rational summation. It also verified the arithmetic of all 102 multiplier witnesses and recomputed the first 49 reflected carries in each of the 12 fixed-root and radix pairs by direct convolution. [Cross-check receipt](manifests/w1-hail-crosscheck.json)

## `p59-ternary-multicut-div` · CPU 7 · 2/6 → 6/6

- **Test.** Exact floors at cuts 2–400 for √5, √2 and φ, with return words read from the first 400 trits. The packet records 1,197 rows with fixed-prime valuations, exhaustive square-divisor tests through 257, and exact bins for the log ratio. It checks 1,964 linked windows per root and another 140 and 143 consecutive nonzero return triples for √5 and √2. The latter contain 19 and 8 square-norm descents respectively. The long-gap trit-trigger antecedents did not occur in this range.
- **Controls.** The genuine `2889/1292` and the unit seed 1 both miss cuts 0–13 and lie in the explicit exceptional cover. Of 576 units, 248 hit by cut 13 and 561 lie in the cover. Positive rational visits for the specified seed are observed on other Pell indices. The three BA-267 bridges pass their respective mod-8, mod-16 and mod-32 recurrence checks and exceed the fixed √5 floor bound. Four varying quadratics pass exact floors with the odd-norm `1,3` carry cycle.
- **Decision.** Retain paired gaps, prime parts and signed CRT branches as diagnostics. The full-period and cover counts leave the specified early-cut question open. The ratio and divisibility samples carry no limiting inference.
- **Seals.** Compute `268323390 ns`. Snapshot `4d8f40adbeac4c15ac61bd664b877fed0cf5d6d0596008918942d209deddd1fe`, 1,241,088 bytes. Packet `4b107c2dfe8538b2971f5e97d30920a458fbb124cec9ee4aa419c818f25abf35`. Each replay stdout `2b47211c7424af0115ab6b32432a873f7da6f897f69b8f5ceb83c41cc62a702b`. [Result packet](manifests/p59-ternary-multicut-div-v2-results.json) · [Audit](manifests/p59-ternary-multicut-div-v2-audit.json)

## `p59-log-same-origin` · CPU 6 · 2/6 → 6/6

- **Test.** Full packets and removal windows at `q = 9, 27, 81, 243, 729, 2187`. The packet includes each short rational digit, forward label word, literal digit, both candidate digits, filtered digit, and the signed Fourier sums. At `q = 2187`, `B_q` has 559 short hits, 390 eligible short hits and 558 genuine hits. The one false short hit is at binary shift 5168, with forward labels `2,1,2,2`. Both fixed-head words agree throughout all six packets. A separate Taylor truncation and a directed atanh enclosure agree on the literal terminal floor in each packet.
- **Controls.** The `q = 243` fixture lies outside the filter ratio strip and nevertheless has 30 integer-head rows in `W_q` and 38 in `B_q`. The original-grid BA-268 construction yields zero hits on its certified prefix of each packet where the grid admits a nonzero class, including the published shifts 244–336 at `q = 243`. The original grid at `q = 9` is trivial. An enlarged grid with the same fresh-prime numerator divisibility gives zero hits on every full packet. The enlarged-grid runs use a wider set of allowed origins than the original Phase 58 lattice.
- **Decision.** Retain original short hits and label eligibility as separate counts, including literal rows outside the filter strip. The data certify finite matches and finite counterexamples to unrestricted short-hit restoration. They leave recurrence of eligible hits and two-word disagreement open.
- **Seals.** Compute `17855196406 ns`. Snapshot `978da8b96c532330105e79b5bc2abb973e5ad96578ec8666c5670bc985c6c6f3`, 659,456 bytes. Packet `726039431cbaaaaa8c23da750b2e0378a71fd999f35a7f1d1a6e4104e583030d`. Each replay stdout `d51560e3581ae29751fde8a0bb3dd974d4c976d135c6631c95730773e04bcf2b`. [Result packet](manifests/p59-log-same-origin-results.json) · [Audit](manifests/p59-log-same-origin-audit.json)

## `p59-quad-nonmonic-audit` · CPU 8 · 6/12 → 12/12

- **Test.** All 102 combinations of 17 leading coefficients and six bases have an exact global optimum for the universal multiplication weight. Both conjugates are tested on 403,714 signed-floor and minimum-shift cuts. The paid-prefix variant matches the D1 comparison for the larger and negated smaller roots on 199,345 paired cuts and verifies 392,280 strict implications against the Phase 58 `23/20` threshold by squaring positive exact quantities.
- **Controls.** Each fixed root and signed orientation was checked through cut 8192 in each base. In binary the reflected √2 has zero carries at `1, 4, 6, 9, 10` and reflected φ at `5, 12, 21`. In the 24 varying-polynomial tests, the smaller root has exactly the BA-271 zero stretch `m,…,2m−1`, including `m = 500` in every base.
- **Decision.** The optimum and fixed-prefix checks support the D1 transfer at the sampled cuts. Fixed-root pointwise positivity fails. The varying-root controls expose a separate uniformity obstruction and the scans leave the fixed-root tail charge open.
- **Seals.** Compute `4532524892 ns`. Snapshot `765147dfd6af53269b46f3d7cd4ea6e37065a8d681ba6f3c26bb6568310c31bc`, 573,440 bytes. Packet `3cf33f546d83bc0527b39e20e8d100f0edad67d0e460c740ebd9ef0dd5e314e9`. Each replay stdout `6814bf582578a7031afbf0b7199b210b67d07772dc8c1ef85c2fbeaebc4f773d`. [Result packet](manifests/p59-quad-nonmonic-audit-v3-results.json) · [Audit](manifests/p59-quad-nonmonic-audit-v3-audit.json)

## Exact restart and offline replay

The first ternary run was sealed before adding consecutive nonzero return triples and the actual trit words at Pell hits. The first quadratic run was sealed with bounds on some multiplier minima. A second sealed run closed those minima. The final run adds the paid paired shift and tests the strict comparison. The earlier SQLite seals remain separate in the Hail snapshot directory. Final packet names carry the corresponding slot IDs. The three computation manifests record the finite assertions, observed timings and validated input hashes. [Ternary manifest](manifests/p59-ternary-multicut-div-v2-computation.json) · [Log manifest](manifests/p59-log-same-origin-computation.json) · [Quadratic manifest](manifests/p59-quad-nonmonic-audit-v3-computation.json)

To restart on Hail, use `ssh hail` and the existing LF source bytes in `~/NormalityRuns/phase59/manifests`. To initialize a fresh run, choose a new `slot` and include the split command. To resume an interrupted run, omit the split command and keep the same slot and source bytes. `seal` requires a new snapshot path and refuses to overwrite a final snapshot. If an interrupted seal left a `.pending` file, use a fresh snapshot path with the same completed checkpoint.

```bash
cd ~/NormalityRuns/phase59
w=manifests/phase59_hail_worker.py
# Final slots and launch options
# p59-ternary-multicut-div / p59-ternary-multicut-div-v2 / 7 / 2
# p59-log-same-origin / p59-log-same-origin / 6 / 2
# p59-quad-nonmonic-audit / p59-quad-nonmonic-audit-v3 / 8 / 6
job=p59-log-same-origin
slot=p59-log-same-origin-repeat
cpu=6
split=2
set -euo pipefail
bounded() {
  nice -n 10 taskset -c "$cpu" prlimit --as=1073741824 --fsize=134217728 --cpu=145 -- \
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

To replay without production access or a SQLite snapshot, run from a Linux checkout with LF sources. The ternary worker also expects the two pinned Phase 58 control scripts in `scripts/`. Repeat each command with `-O` after `-B` to reproduce the optimization comparison.

```bash
python3 -I -B scripts/phase59_hail_worker.py p59-ternary-multicut-div replay notes/phase59/manifests/p59-ternary-multicut-div-v2-results.json
python3 -I -B scripts/phase59_hail_worker.py p59-log-same-origin replay notes/phase59/manifests/p59-log-same-origin-results.json
python3 -I -B scripts/phase59_hail_worker.py p59-quad-nonmonic-audit replay notes/phase59/manifests/p59-quad-nonmonic-audit-v3-results.json
```

For a read-only catalogue replay on Hail, use `cd ~/arithmetic-research-explorer` and `export ARITHMETIC_ENGINE_DATA_DIR="$HOME/NormalitySearch"`. Use `python3 -B scripts/arithmetic_research_engine.py catalog --local`, `frontiers --local`, and `query --local --target-constant BC-09 --limit 1`. Replace the target ID for the other four recorded queries. Use `card FULL_ID --local`, `export FULL_ID --local --output "$HOME/NormalityRuns/phase59/manifests/NAME.json"` and `verify "$HOME/NormalityRuns/phase59/manifests/NAME.json"` with the same CLI. The two supplied exports permit independent checker replay without repeating the live queries.
