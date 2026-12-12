# Phase 63 Wave I Hail search ledger

Branch `research/phase-63-classical-digit-distribution`, base revision `03e83e6d96c58511c3ecadd76b2fac546b3adad3`. This ledger preregisters finite falsification tests on existing digit ranges. Hail paths below are relative to `~/NormalityRuns/phase63/`. The worker source is pinned by SHA-256 in each manifest. [Standalone worker](../../scripts/phase63_hail_worker.py)

## Preregistered tests

Each test has one discovery stage and one holdout stage. The holdouts are disjoint from the discovery inputs for the new statistic. Prior phases used some of the same raw digits. The thresholds, controls and both ranges are fixed before the first search. A single counterexample rejects the corresponding universal finite inequality. Finish the prescribed table to retain the other tests, then stop at the registered endpoint. No range extension is scheduled.

### Track A · Reflected binary quadratics

`manifests/p63-quad.json`. Use every even cut *N* from 16,384 through 16,512 for discovery and 32,768 through 32,896 for holdout. The energy screen is *N* = 2*X* and 50∑(*r*ₛ − 2)² ≥ 87*X*, with 1 ≤ *s* ≤ *X*. Use the true successor *R* of each support predecessor *p*, the last nonempty column σ at or before *R* − 3, and the clipped weight *B*ᵣ = max(0, min(*N*, *R* − 3) − max(*p*, σ) + 1). Check the numerical gate against *T*ᵣ₋₃ = 0 and check −*H* < *T*ₘ < *S*(*m*) through the last tested prefix, including a successor guard if required. Use (*H*,*C*) = (4,2) and (3,1).

For *L* = *N*^(1/10)/100, count signed-zero weights in each bin 2ʲ*L* < *B*ᵣ ≤ 2ʲ⁺¹*L*, *j* ≥ 0. Test (8*n*ⱼ 4ʲ)² ≤ 121*N* in each bin and (200*G*long)⁵ ≤ 11⁵*N*³, where *G*long sums the signed-zero passing weights above *L*. The bin profile bounds the sum by 11*N*^(3/5)/200 if it holds for every bin at a cut, by summing the geometric series. Also retain ungated bins and total passing weight *G*. Countermodels use BA-285 at *M* = 4 and 5 with cuts (4*M*)⁴, and finite prefix splices replacing positions 1–8 by the two Phase 62 planted prefixes. The splices test the absorbing exit mechanism and reuse the BA-285 body. [Gap gate](../phase62/w1-d2-quad-gate-astra.md) · [Carry consistency and weight budget](../phase62/w2-ex-quad-pie-sol.md)

### Track B · Literal ln 2

`manifests/p63-ln2.json`. Use common packets (*B*₍q₎, *B*₍3q₎) at *q* = 81 for discovery and *q* = 729 for holdout. The packet *B*₍q₎ has vertices from (*q* + 1)/2 through (3*q* − 1)/2. Omit the one seam. For *P*ₙ = ⌊4ⁿ*x* + 1/2⌋ and *z*ₙ = *P*ₙ₊₁ − 4*P*ₙ, test min₍d ∈ {0,1,−1}₎ ∑(*z*ₙ − *d*)² ≥ 4*q* across the 4*q* − 2 internal edges and strict superiority of the literal minimum against each control. The fixed controls are 1/3 and 1/3 + 4*S*, where *S* is the sum of Taylor terms at the positive powers of three. The translated control is ln 2 + 1/4. At each packet terminal compare the strict absolute unadjusted-tail inequality 0 < *R*ᵢ < 1/[16(*T* + 1)] on the literal and shifted heads. The residual is *E*ᵢ2ⁱ(*f* − *C*ₜ), with *f* the unadjusted 2 atanh(1/3) truncation and *C*ₜ the ordinary Taylor sum through *T*. Translating only the proposed Taylor head by an unscaled Δ subtracts *E*ᵢ2ⁱΔ from this residual.

On each internal edge compare the centered signed numerators after multiplication by 4ⁿ⁺¹, on their pre-reduction lattices, for Taylor rays with odd parts 9, 11, 13, 15, 17, 19, 21, 23 and the corresponding single odd-index atanh summands. Record signs and numerator and denominator valuations at 2 and 3, with zero numerator stored separately. This probes the proposed agreement beyond the first four odd parts on explicitly specified rays. [Absolute residual and common-packet transfer](../phase62/w1-b2-ln2-adversarial-astra.md#6-what-the-unadjusted-atanh-prefix-determines)

### Tracks C, D and G · Targeted checks

Track C enters the shared catalogue inventory through √2, √5 and φ. The two bounded falsification jobs requested here concern π and e.

`manifests/p63-pi.json`. Discovery rows 1–192 and holdout rows 193–384. On each row build the BBP head on the odd denominator *E*ₙ and test that 9*E*ₙ ≤ 8(*A*ₙ mod 16*E*ₙ) ≤ 11*E*ₙ implies ordinary digit 1, rounded increment 1 and no BBP rounding crossing at either endpoint. Count odd and even rounded quotients *O*, *V* on even rows and test 8 min(*O*, *V*) ≥ block length and at least one guarded even row. Record crossings against the certified Machin calculation. The finite countermodel uses the BA-278 spike cylinder at 26, 48, 96, 192, 384 and 768 with a lower-head surrogate on the same *E*ₙ lattice after subtracting the literal BBP tail. Test parity, guards and the unadjusted absolute Machin comparison on it. [BBP and Machin formulas](../phase62/w1-d1-pi-euler-sol.md)

`manifests/p63-e.json`. Discovery *T* ∈ {8,16,24,32} and holdout *T* ∈ {64,96,128}. Use bases 2, 3, 4, 6, 8, 9, 12 and base 10 as the comparator. Let *A*ₚ = *b*ᵖ ‖(*b* − 1)*b*ᵖ*x*‖, *W*ₜ = *T*(1 − *D*₍[T,2T)₎) = *M* + *T*ℓ at a minimizing covering arc, and *B*ₜ = *W*ₜ − (1/2) log₍b₎ *T*. Check *W*ₜ ≤ *h* + *T A*₍T+h₎ *b*⁻²ʰ for every 0 ≤ *h* < *T* and the sharper multiplier [1 − *b*⁻⁽ᵀ⁻¹⁻ʰ⁾]/[*b*(*b* − 1)] on its second term. For first and last hits *s*, *t*, set *h* = *s* − *T*. When 2*M* < *T* − 1 and (*b*^(M+1) + 1)*b*ℓ < 1, check the two inverse inequalities *A*ₛ ≤ *b*^(2+M+h) ℓ (which is algebraically identical to the exact power form of the stated *B*ₜ inequality via *b*^(2*B*ₜ) *b*^(−2*u*) = *b*^(2*M*)/*T* for *u* = *T*ℓ) and the sharper *A*ₛ(*b*^(t−s) − 1) ≤ *b*ˢ(*b* − 1)ℓ. Tabulate the finite test 2(*b* − 1)*A*ₚ ≥ 5 across the observed starts, including base 10. A near-fixed rational *x* = *b*⁻⁽²ᵀ⁺⁴⁾ exercises the inverse gate and attains equality in the sharper comparison at *h* = 0. [Lean smooth-23 input](../../NormalityChecker/ComplementaryRadixBounds.lean#L2089)

### Resource and persistence limits

One pinned logical CPU per job, 8 for A, 7 for B, 6 for D and 9 for G. Niceness at least 10. Each invocation uses `timeout` at 80 seconds with a five-second kill grace and `prlimit` at 75 CPU seconds, 512 MiB address space and 32 MiB per file. Writable databases use `PRAGMA max_page_count=4096` with 4,096-byte pages, a delete journal and full synchronization. An exclusive `flock` guards each writer. The worker commits each stage in a single SQLite transaction and atomically replaces its heartbeat on stage and progress transitions. The Hail launcher checks for a committed heartbeat after each invocation. A sealed snapshot is published by exclusive link from an integrity-checked mode-`0444` backup.

Before the second execution, the π runner was corrected to pass its affine control interval in ascending order. The e control was reduced to *x* = *b*^(−2*T*−4−bitlength(*T*)), which forces the full rational window’s cost below one and makes discarding a point strictly more expensive. The literal tests, thresholds and ranges were retained. First-attempt manifests, checkpoints, snapshots and receipts were preserved in the corresponding `attempt1/` directories.

The second π attempt showed that an enclosure tight enough for ordinary digit rounding can still straddle a grid point on the much finer *E*ₙ lattice. The final worker sets the absolute Machin precision from the largest *E*ₙ and certifies width below 2⁻¹²⁸ even after multiplying by 16ʰⁱ *E*ₕᵢ. This changes the enclosure precision only. The second attempt is preserved under the corresponding `attempt2/` directories.

## Read-only inventory

Hail preflight at 17:42:38 UTC on 2026-12-12 found zero live search processes, 16 logical CPUs, 57 GiB RAM with 25 GiB available, and 1.2 TiB of reported free disk. Hail reports disk size in human-readable units. Python was 3.14.4 and SQLite 3.46.1. The census includes prior-phase workers and engine writer commands. The owner’s read-only dashboard was running. The entry receipt is `receipts/resources.entry.txt` and the zero-worker census is `receipts/processes.entry.txt`.

The owner CLI at `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d` opened `~/NormalitySearch` with `--local` for `catalog`, `jobs`, `frontiers`, `query`, `card` and `export`. The five catalogued databases were available. The CLI enumerated 14,931 candidates in `ln2-grind.sqlite`, 43,264 in `log-multi.sqlite`, 800 in `mixed-clocks.sqlite`, 24 in `smoke.sqlite` and 2,046 in `theta-order3.sqlite`. The jobs view showed four completed jobs, one enumerated but unevaluated job at 2,048/2,048, and one incomplete search at 29,504/691,866. At limit 20 the four frontier objectives each showed 20 rows and omitted 2,857, with zero skipped certificates. Target queries returned zero cards for √2, √5, φ and e, one for π and 34,191 for ln 2. Queries for GF-539, GF-537, GF-482, BA-289 and BA-278 returned zero. These counts describe the local catalogue’s coverage. The records and their hashes are in `manifests/catalogue*.json`, `manifests/*-query.json` and `receipts/catalogue.sha256`.

**Finite certificate.** Both cited cards report recorded source revision `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`, `dirty_scripts=false`, recorded checker `a83fc68f288ec3c44918269649a9623f5503f95102d765c0973a44b14071ef2d` and replay checker `a2d906edcd09bfd3dea56e305feb5490620bd5578410b34596bafe717e6f8b4d`. Both stored replay flags were unverified. Fresh `verify` runs returned `verified`, `exact_identity_verified` and `compatible=true`. The cards and exports are under `manifests/BC-08-*.json` and `manifests/BC-09-*.json` and the fresh results are `receipts/BC-08-replay.json` and `receipts/BC-09-replay.json`.

| Track and catalogue ID | Verified scope | Missing hypotheses |
| --- | --- | --- |
| D · `084ec23db04329026199fae562ca08c6de83f4e70a88bac51aa0afeecc90f6a5` | π = 4 arctan(1/3) + 4 arctan(1/2) by Gaussian unit product one and a cleared principal angle in (−3,3). Replay certificate `5a5d36e384ad6cbfa9ab0ace479981f8cfcf0142b5b41a29c5ef521c9430a603`. | Denominator growth and digit-law theorems. |
| B · `0006725d52cd363921ae9b1493bab0995ec11c1a07750cd7f20d356b64c41537` | ln 2 = 4 ln(1/4) − (9/2) ln(1/3) − (13/2) ln(3/4) − 2 ln(4/3), with base-2 finite prefix arithmetic at shift 16, denominator 29,611,062,904,629,032,386,560, exact period 286,978,140 and reported finite observation window 0. Replay certificate `aac4f3395452794cd74b3f9193b15929e1412d48c404e02da43598b0c98bd673`. | A distributional theorem for the complete logarithm and local rates at off-radix node primes. |

Cross-model review is internal review and does not constitute independent human peer review.


## Results and falsification witnesses

### Track A

**Finite certificate.** All 65 cuts per root per split passed the energy screen and had total signed-zero passing weight *G* = 1, all of it above *L*. Every sampled cut passed the aggregate budget. Every sampled cut violated the proposed uniform bin envelope at *j* = 5 with *n*₅ = 1. For instance *N* = 16,384 gives (8 · 4⁵)² = 67,108,864 while 121*N* = 1,982,464. The integer-scale bin failure is compatible with the aggregate bound and applies to the finite envelope as stated. All genuine prefixes checked passed global carry consistency and the numerical and signed gates agreed.

The BA-285 controls qualified for the energy cut. Their numerical passing weights were 856 and 2,037 for *M* = 4 and 5, with signed-zero weight 0 on both recurrences. The prefix-spliced numerical weights were 855 and 2,036. On those splices the signed-zero weights were 1 for (*H*,*C*) = (4,2) and 0 for (3,1). Their absorbing exits were respectively (*m*,*T*ₘ,*S*(*m*)) = (10,−4,5) and (8,5,4). The unmodified BA-285 exits were (3,2,2) and (1,1,1). This isolates the gap between the numerical gate on the control support and genuine global carry consistency.

**Open.** The cofinal bound for literal long passing weights and the resulting opposite-orientation overshoot still require a proof. The finite all-cut dyadic inequality above has already failed. Further samples of that same inequality are unnecessary to reject it.

### Track B

**Finite certificate.** The moments below are ordered by *d* = 0, 1, −1. The literal minimum passed 4*q* in both splits. The fixed-core control had a larger minimum in both splits. The dyadic shift gave identical moments, as adding 1/4 makes an integral change in 4ⁿ*x* for every measured start and preserves each rounded difference. Strict separation by the moments is false on both of these controls. The absolute terminal test accepted all four literal heads and returned a negative residual on every shifted head with the anchor held fixed.

| Common packet start *q* | Literal and dyadic shift | Fixed-core | One-third |
| ---: | --- | --- | --- |
| 81 | (467, 843, 735) | (484, 822, 790) | (322, 0, 1,288) |
| 729 | (4,345, 7,153, 7,365) | (4,372, 7,302, 7,270) | (2,914, 0, 11,656) |

The exact smallest literal exception count over the three modes on each common packet was 231 and 2,106, respectively. Odd-ray diagnostics give a direct mismatch beyond odd part 7. At odd part 9 the signed centered numerators agreed on 35/80 and 379/728 edges in *B*₈₁ and *B*₇₂₉, and their raw numerator 2-adic valuations agreed on 4 and 1 of those edges. The raw numerator 3-adic valuations agreed on every edge for odd part 9. The packet records contain all eight odd parts and the per-edge valuation tuples.

**Open.** The positive unbounded common-packet moment margin for literal ln 2 and its discrepancy consequence require a separate arithmetic estimate. The finite separation test already fails, and the integer translation shows it would fail on every sufficiently late packet if the control remains ln 2 + 1/4.

### Track D

**Finite certificate.** All seven literal guarded rows satisfied the digit-1, rounded-increment and crossing conditions. The guarded rows were 17, 77 and 146 in discovery and 202, 250, 299 and 335 in holdout. Every split passed the preregistered parity inequality. No literal BBP or unadjusted Machin half-up crossing occurred on the measured rows. The finite BA-278 surrogate had no odd rounded quotient on even rows, no guarded even row, and four then one even pairs touching a rounding crossing. It met the unadjusted absolute Machin clearance on zero rows.

| Split | Even rows | Odd quotients | Even quotients | Guarded even rows |
| --- | ---: | ---: | ---: | --- |
| 1–192 | 96 | 47 | 49 | 146 |
| 193–384 | 96 | 46 | 50 | 202, 250 |

**Open.** These blocks give no unbounded even-row parity estimate or prescribed digit recurrence for π.

### Track G

**Finite certificate.** Both forward inequalities passed across 2,944 starting offsets in 56 literal e windows. The inverse condition was false in every literal window, including all seven base-10 windows. In the 56 near-fixed rational controls, the inverse condition applied and both inverse inequalities passed. These controls attained the sharper forward bound at *h* = 0. No sampled start in any of the eight bases fell below the threshold 5 for 2(*b* − 1)*A*ₚ. The packet records exact affine endpoint evaluations `[W(e_lo), W(e_hi)]` for the rational enclosure of *W*ₜ (which appear in descending order `W(e_lo) > W(e_hi)` whenever the minimizing arc has negative slope `n_j < n_i`, covering 32/56 literal *e* windows and 11/16 summary entries; the enclosed interval is `[min, max]`), with *B*ₜ obtained by subtracting (1/2) log₍b₎ *T*. The inverse test uses the exact cancellation *b*^(2B_T) *b*^(−2u) = *b*^(2M)/*T* for *u* = *T*ℓ (identically matching the first checked inverse inequality) and uses no numerical logarithm.

| Base | Missing points at the minimizing arc, discovery min–max | Holdout min–max |
| ---: | ---: | ---: |
| 2 | 1–8 | 11–19 |
| 3 | 2–16 | 14–76 |
| 4 | 2–11 | 31–40 |
| 6 | 2–12 | 13–34 |
| 8 | 4–15 | 27–62 |
| 9 | 3–21 | 34–82 |
| 12 | 0–10 | 18–83 |
| 10 | 3–11 | 21–66 |

**Kernel-verified.** At *q* = (*b* − 1)*b*ᵖ the existing smooth-23 floor gives liminf *A*ₚ ≥ 5/[2(*b* − 1)] for the seven smooth bases by taking the fixed cofactor *b* − 1. Base 10 introduces a growing power of 5 and lies outside this input. Its table entry is a finite comparison. [Lean statement](../../NormalityChecker/ComplementaryRadixBounds.lean#L2089)

Execution stopped at the registered endpoints. The two failed finite proposals already have witnesses. The surviving cofinal or density claims require control of unbounded ranges, and a larger digit record alone cannot supply that control.

## Reproducibility receipts

All four jobs exited successfully on Hail with the final worker `4021c44711104bb359d26dfa6de3d8f399fa74fcd98f971c472f11699969fc8d`. The cap and launch wrapper is `manifests/launch-wave1.sh`, SHA-256 `5d8d72ee893770cf2ef3301733fb2924f4335978edb08e39fe043d68df626b80`. Each job exited after committing discovery, then a fresh PID retained the discovery hash and exact elapsed time and computed holdout. For example the quadratic receipt records 2557475 → 2557497, discovery stage SHA-256 `bc8fd54501dec581da9b810869e6a6695fe911a9bae5643da500803476aa981a` and 930,784,730 ns unchanged after restart. The live observation in `receipts/heartbeats.observed.txt` saw the bounded optimized ln 2 replay and the two committed job heartbeats at 17:49:05 UTC. An earlier live receipt in `receipts/attempt1/` captured the in-progress holdout heartbeat at packet 2,187.

Each mode-`0444` seal independently passed immutable `PRAGMA integrity_check`. All four deterministic exports and their detail hashes agreed with both `python3 -I -B` and `python3 -I -B -O` recomputations. Both replays exited 0 for every job, with byte-identical stdout and empty stderr. The AST audit rejected 22 negative fixtures per invocation and checked the worker for inexact literals and operations, `ast.Div` and `assert`. The SHA-256 of all eight stderr streams is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. The final audit `receipts/final-audit.json` has SHA-256 `d0814b6307ff37fcbee8fbce652996949e0b1fb318d05ac75cf276603932450f`. The read-only catalogue hash index `receipts/catalogue.sha256` has SHA-256 `01cd219a3340d045708f77344e991c9d463b4a5fc0e11d37539ba5510b58cf15`.

| Job | Manifest SHA-256 | Snapshot bytes | Snapshot SHA-256 |
| --- | --- | ---: | --- |
| `p63-quad` | `914f10fbe9e426f98a2143f5537111a8630be2b74180931b6904882df90281aa` | 81,920 | `8f086deb37072ef0642cf4e3d90b49739e9e369810267f992ef8e3a4e877523e` |
| `p63-ln2` | `1b4d2569b0167851c2887350e6c1ec83e7582b76ed1e79a3f60488907d6d9b19` | 987,136 | `8ccbd95b49e7e0c476873e083986c5bfc5d7663cd32242bae18e3ed1b7ef234e` |
| `p63-pi` | `1d1f95aaa6d9d27baa22b3f236b51e42973e17c01e93c5f8e6cc14f1ca652ced` | 114,688 | `34c97bdeea035146e6b17597478a08cf99bc0bda7e51e5e24c04c04de46b9c04` |
| `p63-e` | `bcf7d6e1c0244a58261c06a01d04f84001e11b453d528dcb681162fbe0b71933` | 172,032 | `82122f7d6508f18f133a362e39f0ffdc6ce6aa327149c29ada7490cfc5dbe3d0` |

Files follow `manifests/<job>.json`, `snapshots/<job>.sqlite` and `receipts/<job>.<kind>`. Each `receipts/<job>.sha256` also lists the seal receipt and both streams individually.

| Job | Packet SHA-256 | Restart receipt SHA-256 | Replay stdout bytes and SHA-256 |
| --- | --- | --- | --- |
| `p63-quad` | `27e14401ebae22171e1fb7dcb5534c327f828582e5f06ade46882913c870a19e` | `49fa7423943782f6b2da94bf5e5faffe86f508887e78485282cc8575b5e1e9e8` | 215 · `4c70d387ee53431b908394943844d1f3183d6dfa20fa2990fdeaa94ffb6a801b` |
| `p63-ln2` | `82255a32fde9ce25d53ad470ad61511bd4ddf9a3628a4fe62ad1fab30b757f61` | `fcba5f725601d465c36b605e1e02791d86ce9f5f3a564eceb83b8b01b8e99d65` | 214 · `beef60f3efae485f7207b9c0fd5596ee25f5803215cc4174aaefb83c462a3d36` |
| `p63-pi` | `2c6198ce5d3b30502212d61e1f263c052c00a8bc3444c970ad3ccd6b87ab5d33` | `d9c78859a9555929906730496f2dff8f96da74ca0612f2728fc69510d0538212` | 213 · `10dbb7693b83c8b56c6d077d5894fb7f76dbc7e98ec08d31623a96faa72cbf4b` |
| `p63-e` | `99f5e5f7779b800e57871f5fc80041ccd8693063d6d2005f1121888edb5331c7` | `62de3d4b5e2187867536eb63108dc80e78b96de183a449586c82c01271551b8f` | 212 · `c884cde15d0ee789c40a25834baeeb2df5bf1169766b7dfc3d51b19b767bfb09` |

### Prior seals and exit census

At exit on 2026-12-12 at 17:49:26 UTC, `ps` found zero search workers. The immutable checks of all 13 prior snapshots returned `ok`, mode `0444` and byte-identical entry and exit inventories. Both inventories hash to `b56562a688b7c4cbd236f98663bb65b09779a3db55eb23bb4b66ed43e2d08e7d`. The inventories are `receipts/prior-seals.entry.json` and `receipts/prior-seals.exit.json`. The process evidence is `receipts/processes.entry.txt` and `receipts/processes.exit.txt`.

| Prior snapshot | SHA-256 at entry and exit |
| --- | --- |
| `p61-ln2-cells.sqlite` | `2ffc4d296314ae524885a370864e8593e5a6aa78c52f74396e3aedcc7fa7e89f` |
| `p61-phi-exits.sqlite` | `e61ed15976609667c6552dfb3f98a1bea9a0a4e3ebe5d0058f60326cf29240db` |
| `p61-pi-machin-bbp.sqlite` | `3bc0de1059f7f584f941ec5a6d2afa44c3d784b1297a1ab992155db909be4ec2` |
| `p61-quad-mod-charge.sqlite` | `c68cbdfdbcdd08acd59e34c8d5c79b0499e8c70df1f679e0585d1e4290dc98ae` |
| `p62-ln2-pairs.sqlite` | `23e2dcbdd2f1b3734501ef258b73e1717e7646f96fe6f6a23251dff4552cef24` |
| `p62-ln2-pairs-v2.sqlite` | `419b16fea513ceda7fb4bfab6e3aa058bfcecb659ff8e599fc2796c5185e6bc7` |
| `p62-multibase.sqlite` | `82ece9ef5efd826d50bae9e4ff70ff0af618f8ac2ff27e57a12bbbef73077c4d` |
| `p62-multibase-v2.sqlite` | `70c56b3a773d4b7d131466b7262e4798469c8703dcb63de3c22813d536fefe94` |
| `p62-multibase-v3.sqlite` | `011f4c4d052dca8e050a2bf2ac5026bfe57ee80aa5684011a3c57b2eaf9e4593` |
| `p62-quad-gate.sqlite` | `677091739080820755a2925e13db808a019f6c0ab2fc647a161672a3eff1945c` |
| `p62-quad-gate-v3.sqlite` | `8d3c0880c025acbec745345b023d9c5b70212119d19c8a17123585708d9b5341` |
| `p62-ternary-shallow.sqlite` | `408538eb6664e8d2f6dc26ca62c7d2c84d3429c511329fbd69e176b58a18f387` |
| `p62-ternary-shallow-v2.sqlite` | `2fa3a4d4d60854a876eaf0b779a7a98c1634c700b054e9f85a92de7553896654` |

### Archived attempts

Each path is relative to the Phase 63 directory on Hail. The first worker hashes to `961267097188ba08405529f6c43baae3df7b40344c534cc2a5ea2420940b6b7c` and the second to `7941448a93c5bcd7928a40d0cc6c2f21aa201626035c59dbb1b1808762c8f012`. Their per-job checksum files were retained in the corresponding receipt directories.

| File | SHA-256 |
| --- | --- |
| `manifests/attempt1/p63-quad.json` | `953812ae2e026737f0b6c6f3203bcb69d247cbe68dc1c40d7daaeaef0cd1a6e7` |
| `manifests/attempt1/p63-ln2.json` | `32007834a7e3ba4ffc39730c29e08a7fe87b3a5646bb94e106c67b00994cd098` |
| `manifests/attempt1/p63-pi.json` | `12097f7134c6e8e3aefc7b5590c97800fce7537d620d67e543e56700565aeb9c` |
| `manifests/attempt1/p63-e.json` | `033a1c591a176d1262fe4fec2979f33175f4b71e12800f80ad21976a8780c0ec` |
| `snapshots/attempt1/p63-quad.sqlite` | `5790ae242b2b5b5b75ad8028ede1072b6d46a463c7c2529a6d01106e1e462220` |
| `snapshots/attempt1/p63-ln2.sqlite` | `2a19b9b908106de6aafaba9885496e117aed27bc26c8a3639574511683713c2a` |
| `receipts/attempt1/p63-quad.restart.json` | `18946a0b32c7e8e2036057f92f91af1895056ef686879e8a0c46b2fc06400d54` |
| `receipts/attempt1/p63-ln2.restart.json` | `55f05553e359a2235b5b396654292840cc8796c0c40c5ae6e97ea27e0f3ce5f9` |
| `manifests/attempt2/p63-quad.json` | `da610ed847afef4b6ad3cc535ccb32e1e47c9b074dc8496a9ff50bdd35afb419` |
| `manifests/attempt2/p63-ln2.json` | `15e4c10332b67e8a244df9cd900d93674204b94e44a8bfc9a98c3c4b9e581292` |
| `manifests/attempt2/p63-pi.json` | `a158ed5d04086975039849c2fbd57bca37b18ab80fa43363de4667bb68535d04` |
| `manifests/attempt2/p63-e.json` | `6fc222ec97aae6d70724416062abd0d88a24f60b4a06aeca569593f800177611` |
| `snapshots/attempt2/p63-quad.sqlite` | `f0591c392df74c94877eaa670276359d99b27ef7e81590d822ad7e0f02f82342` |
| `snapshots/attempt2/p63-ln2.sqlite` | `e608f6b44e5104fd29847b60f327c709e6cd0cac301cc42f77046932b0db2468` |
| `snapshots/attempt2/p63-e.sqlite` | `7c1ca2d007a98ff40368cba7a3328c975b07c8b1d48e4ba4655d474d0984ab54` |
| `receipts/attempt2/p63-quad.restart.json` | `358066c905f419d4469c9f1676fa6a817baea8975c20f925dfa7f0e9ead708ab` |
| `receipts/attempt2/p63-ln2.restart.json` | `7bf043bc5836b8086af8de961cd00605808891b5c7bd600d7c1931102f5ffee7` |
| `receipts/attempt2/p63-e.restart.json` | `9852e1a1c0b224612dda7185f66dfa7c95c427124baa620a24b36ff3fc8cfdc5` |

### Replay on Hail

From `ssh hail`, run the existing worker against the sealed packets without creating new digit records.

```bash
cd ~/NormalityRuns/phase63
set -euo pipefail
worker=manifests/phase63_hail_worker.py
bounded() {
  taskset -c "$cpu" nice -n 10 timeout -k 5s 80s \
    prlimit --cpu=75:75 --as=536870912:536870912 --fsize=33554432:33554432 -- "$@"
}
for pair in p63-quad:8 p63-ln2:7 p63-pi:6 p63-e:9; do
  IFS=: read -r job cpu <<< "$pair"
  sha256sum -c --quiet "receipts/$job.sha256"
  bounded python3 -I -B "$worker" "$job" export "snapshots/$job.sqlite" |
    cmp - "receipts/$job.packet.json"
  bounded python3 -I -B "$worker" "$job" replay "receipts/$job.packet.json" |
    cmp - "receipts/$job.plain.stdout"
  bounded python3 -I -B -O "$worker" "$job" replay "receipts/$job.packet.json" |
    cmp - "receipts/$job.opt.stdout"
done
```

