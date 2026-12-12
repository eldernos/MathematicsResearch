# Phase 58 Wave I · Hail search ledger

The three jobs ran from base `cfe6a7ed4c0e967e710e0cd3be28db5c11006695`, with exact sources uploaded to `~/NormalityRuns/phase58/manifests`. All three are sealed. These are finite certificates. [Mathematics, exact inequalities and scope](w1-hail-engine-sol.md)

## Preflight and resources

- Hail had zero active search workers on entry (2026-12-11 00:05:36 UTC). Both Phase 57 snapshots were mode 0444, passed immutable SQLite `integrity_check`, and matched the previous seals exactly: ternary `ab5233c72350a331bd4de2e83aed3f25aea1d7e8026416b9b7d0755096604397`; log `84eac29ba694b804a28b8654199136c88be7df573c56218173f1474b3cf2f6f7`. Neither snapshot nor the production databases were modified.
- Read-only `catalog --local` returned five available databases; `frontiers --local` returned 200 entries, none skipped and no unavailable databases. Unfiltered target queries for `BC-01` and `BC-04` returned zero rows; `BC-09` returned 34,191 certified rows. Independently exported and replayed the `BC-09` rational-log `GF-235` card `0006725d52cd363921ae9b1493bab0995ec11c1a07750cd7f20d356b64c41537`. The replay returned `verified` / `exact_identity_verified`, in compatibility mode. Card source revision `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`, recorded checker `a83fc68f288ec3c44918269649a9623f5503f95102d765c0973a44b14071ef2d`, running checker `a2d906edcd09bfd3dea56e305feb5490620bd5578410b34596bafe717e6f8b4d`. This is a finite rational-log identity, not a distributional result for ln 2. [Preflight receipt](manifests/w1-hail-preflight.json) · [Payload](manifests/catalogue-bc09-export.json) · [Replay](manifests/catalogue-bc09-replay.json)
- Each invocation had a single logical CPU, niceness 10, 1 GiB address-space cap, 128 MiB file-size cap, 145 CPU seconds, and a 150-second timeout with five-second kill grace. Checkpoints use an exclusive writer lock and one synchronous SQLite transaction per stage, with a 16,384-page cap (approximately 64 MiB with the observed 4096-byte pages). Resume validates the cursor, source hashes and stage seals. Phase 58 workers and their imported exact control source passed an AST audit rejecting `float`, `complex`, inexact literals, `ast.Div` and `assert`. Both replay modes exited 0 with empty stderr (`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`) and byte-identical stdout. Zero active workers at final receipt check, 2026-12-11 00:19:53 UTC.

## `p58-log-family-cancel` — CPU 6, 1/4 → 4/4

- **Test and result.** Scanned all 46 requested odd parts and recorded least term preperiods, periods and exact zero classes. Twenty-six parts have periodic zero classes. The exact joint class for equal *J* on {5, 7} is 5 mod 12. Shifted CRT tests of the geometric window *A* < *q*/2^*J* < 2*B*/(5/4) independently recovered {5, 7, 23} with offsets (0, 0, −2), classes 221 and 353 mod 660, and {5, 7, 343, 355} with offsets (0, 0, −6, −6), class 5 mod 2940. Seven odd parts from the scan can extend {5, 7} individually for this window. [Packet](manifests/p58-log-family-cancel-results.json)
- **Positive and adverse controls.** All 23 even starts from 244 through 288 reproduce both literal and filtered digits using truncation 450 and unscaled tail < 2⁻⁴⁵⁰/451. Matches at 252, 262, 266, 272 and 278; no literal/filtered digit changes. The full *B*₂₄₃ cancellation overlap is 38 starts (244 through 318), with ten literal/filtered hits. *B*₇₂₉ and *B*₂₁₈₇ have no {5, 7} integer-head cancellation starts. At *i* = 224…228 both odd modular heads vanish but the 7-ray has nonintegral dyadic part, clearing only at 229. Rays 11, 13 and 17 cannot extend the pair in the tested shifted geometry; composite 15, 21, 25, 35, 49 and other surviving subheads are retained in *Z*. The BA-260 translates give 0/62, 0/183 and 0/548 literal hits, versus 13, 50 and 139 genuine hits on those subwindows. Outside the cancellation overlap, filtering is not neutral: the same translates have 8, 49 and 135 filtered hits and do not certify a literal hit.
- **Decision and infinite step.** Sealed after extending to shifted multi-family CRT and the dyadic boundary fixture. A proportional count of **literal** restored matches on infinitely many packets, or a proportional count of strictly interior filtered matches on the exponentially small removal-error windows, would give the existing discrepancy transfer. Neither the finite hit rates nor the arithmetic existence of an infinite sequence of filter windows gives the required joint incidence.
- **Seals.** Compute `2173924201 ns`; immutable snapshot 90,112 bytes, `9e05fcbd5d6d90f6fd77d0ec628c09860279b91df4ee2ffe788b7185047f4e08`; result file `43bbfb1c20976a0352e343d82ada4f6d12009e171715fbe80594f8197bcea5a6`; each replay stdout `1c30c7318e5c353a6338aa20239bfc391189344a11177ffd2af1234847ff255e`. [Audit receipt](manifests/p58-log-family-cancel-audit.json)

## `p58-ternary-pell` — CPU 7, 2/9 → 9/9

- **Test and result.** 96 continued-fraction convergents each of √5 and √2. Recorded exact *v*₃(*Q*), signs, 3¹⁰ᵐ ≤ *Q*¹⁹ and one-sided error intervals. For the wide band and *m* ≥ 4, √5 had 4,346 certified pairs / 11,045 tested (282 intervals wholly in [1/8,1/6]); √2 had 3,737 / 6,594 (108 wholly in [1/8,1/6]). For [0,1/20000] at *m* ≥ 12, zero certified hits out of 10,306 and 5,871 pairs, respectively. All 4,346 certified √5 wide-band pairs force a middle digit; for √2, wide-band certification only shows a square-residue hit and does not force a middle trit (of 3,737 certified pairs, 2,029 have a middle trit within two places and 1,708 do not). [Packet](manifests/p58-ternary-pell-results.json)
- **Positive and adverse controls.** For √5, *s* = 3 (zero-based), *m* = 4, the approximate phase is 1/8 and genuine residue is 37/81 with next trits `01`. The genuine late small-band fixture at *m* = 32,415 gives `110002`, outside the finite convergent scan. At √2 *s* = 6, *m* = 6, the certified wide-band residue is 205/729 but the next trits are `22`. At the genuine cuts *m* = 4…2048 the exact synchronized floor/norm transition graph has 8,180 states counted across the four trajectories with multiplicity; on the √5 trajectory none violates the √5 wide/small forcing tests (the wide-band outer-two counts on genuine φ, √2, and √8 are 456, 509, and 292). BA-258 is outer-only, with 1,989 sparse and 56 dense eight-trit windows per trajectory. The 12 BA-262 grafts have bounded ordinary gaps (at most 12 in the outputs), no post-graft middle trits, and no trigger of their older root-specific zero-start arc; the full genuine norm condition still rejects each path, and the newer √5 wide band catches the √5 grafts.
- **Lifted graph and mass.** All 5,409 genuine outer edges stayed inside their derivative enclosures, as did all 3,827 sampled BA-262 edges; BA-258 is not genuinely anchored and has seven edges outside per root. The relaxed √5 cells 6881 and 4645 retain the `02` cycle. All 904 genuine √5 cuts with a qualifying fourth-column pair and two following outer trits had unreduced mass greater than 1/2. The alternating and thin-basis controls also pass the lower-mass checks (236 and 472 eligible cuts).
- **Decision and infinite step.** Sealed after adding the lifted cycle and mass tests. Infinitely many certified visits with the **actual** numerator and unbounded cut *m* would yield infinitely many ordinary ones of √5. More convergents at fixed *m* do not address this. The graph observations do not constitute a universal outer-only exclusion.
- **Seals.** Compute `9418487392 ns`; immutable snapshot 77,824 bytes, `bd55691237ca434b13459a53fd46e3fda804fcff13e3e524daa08efe9ab65f7c`; result file `be35f6702cf17c6087811074031bd9db8767102de3a347f74d7f3aeec375670b`; each replay stdout `7c55576607b06d60ecec189276ad7a4645481ed56246976e129b13ca26eeb4b9`. [Audit receipt](manifests/p58-ternary-pell-audit.json)

## `p58-allradix-audit` — CPU 8, 6/12 → 12/12

- **Test and result.** 33 monic irreducible roots in 12 radices: 396 pairs and 50,688 individual cuts. Verified the carry recurrence against a separately truncated Cauchy-product tail, even-base parity, nested windows for every *L* = 0…5, unweighted ordered pair counts, and the finite *K*₍b₎ inequality with correction. There were 68,904 additional endpoint checks of Track C's post-run *K*₍b₎⁺ inequality. For bases 3, 4, 5, 8, 10 the audited *K*₍b₎ → *K*₍b₎⁺ values are 1 → 1, 4/3 → 5/3, 25/26 → 117/118, 8/7 → 11/7 and 10/9 → 14/9. [Packet](manifests/p58-allradix-audit-results.json)
- **Positive and adverse controls.** √8 and √12, negative-trace `X²+11X+29`, even digits above 1 and normalized coefficients *B*₀ up to 10²⁴ pass. Cases with zero and one unordered occupied pair after the empty run were observed; no good post-run cut had two or more pairs in this suite. There are 3,246 sampled intervals below the raw target *K*₍b₎⁺ times the interval length; all pass with the exact error. The smaller root of `X²−2²⁰X+1` has a zero-carry stretch from 20 to 39, rejecting unsigned positivity in that orientation.
- **Decision and infinite step.** Sealed after adding the post-run refinement. Baseline depth ties: 0/1 at base 2 and 1/2 at base 3; strict optimum at 1 for even bases > 2 and at 2 for odd bases > 3. The all-interval inequality with O(*A*(*N*)+1) error plus the pair-volume bound yields the square-root limsup coefficient for the union of nonzero digits, not individual digit frequencies. The finite run checks the proof's inequalities rather than the limiting assertion.
- **Seals.** Compute `9715853149 ns`; immutable snapshot 507,904 bytes, `0fc57a0be4625882a89ed1c78db5b8170ddcdc2372f479bbe3d841f79b81b937`; result file `a34d9dc7389c8c8a77d0c6b14ecabeb9ccf5dee1dfc93409174e993a1d24611b`; each replay stdout `21fd20017350e40a8f485405417730049f09172ba0d7b10fa3a24e80783da389`. [Audit receipt](manifests/p58-allradix-audit-audit.json)

## Exact restart and replay

The earliest launch stopped before opening a checkpoint because the AST guard found `Path`'s overloaded slash in the worker itself. The corrected worker uses `joinpath`. One early Pell attempt stopped at the uniform-band check because the scanner paired cut *m*−1 with the digits after *m*; its two committed CF stages are retained under `jobs/superseded-pell-index`. The final Pell source checked the alignment independently at *m* = 4, 8 and 12. Superseded log and radix experiments were isolated before rerunning with expanded coverage. All three final audit receipts bind the source hashes used for both compute and replay.

| Source | SHA-256 |
|---|---|
| [Worker](../../scripts/phase58_hail_worker.py) | `53bc22538cd970e0d2da127207a2481a2bbe56e3f61438aef7267328313f4861` |
| [Log](../../scripts/phase58_hail_log.py) | `22dcf6b15bc6c695e3461a8d8131a4e63de5df23a2b43d738b9f15216c331e55` |
| [Pell](../../scripts/phase58_hail_pell.py) | `9f5fe3382d9198256a39d5fcd0bc0dfaf5b3b78e2eac1d315bb19454845c92c2` |
| [Radix](../../scripts/phase58_hail_radix.py) | `7b29bffd051ed6ae296e4991690b53ef8d602294cc45003ed7a0f4d855c41067` |
| [Pinned Phase 57 BA-262 control](../../scripts/phase57_w1_a1_ternary_sol.py) | `941f5d6688a639c22b462f2d7ffc51f02e40b0a39f5defc7ff51f27bac9d2873` |

After `ssh hail`, run from the isolated job root. On a committed partial job, omit the split run and resume with the exact same sources; a fresh experiment needs a new job directory and a new snapshot output name. The existing final snapshots cannot be overwritten by `seal`.

```bash
cd ~/NormalityRuns/phase58
w=manifests/phase58_hail_worker.py
# Choose one: p58-log-family-cancel / 6 / 1,
# p58-ternary-pell / 7 / 2, p58-allradix-audit / 8 / 6.
job=p58-log-family-cancel; cpu=6; split=1
bounded() {
  nice -n 10 taskset -c "$cpu" prlimit --as=1073741824 --fsize=134217728 --cpu=145 -- \
    timeout --kill-after=5s 150s "$@"
}
bounded python3 -I -B "$w" "$job" run "jobs/$job" --stages "$split"
bounded python3 -I -B "$w" "$job" status "jobs/$job/checkpoint.sqlite"
bounded python3 -I -B "$w" "$job" run "jobs/$job"
bounded python3 -I -B "$w" "$job" seal "jobs/$job" "snapshots/$job.sqlite"
bounded python3 -I -B "$w" "$job" export "snapshots/$job.sqlite" > "manifests/$job-results.json"
bounded python3 -I -B "$w" "$job" replay "manifests/$job-results.json" \
  > "receipts/$job.plain.json" 2> "receipts/$job.plain.stderr"
bounded python3 -I -B -O "$w" "$job" replay "manifests/$job-results.json" \
  > "receipts/$job.opt.json" 2> "receipts/$job.opt.stderr"
test ! -s "receipts/$job.plain.stderr" && test ! -s "receipts/$job.opt.stderr"
cmp "receipts/$job.plain.json" "receipts/$job.opt.json"
```

Offline replay on a Linux checkout needs only the matching result packet, worker, kernel and, for Pell, the pinned Phase 57 control. To reproduce the production catalogue read on Hail, from `~/arithmetic-research-explorer` at `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d`, use `ARITHMETIC_ENGINE_DATA_DIR=$HOME/NormalitySearch` with `python3 -B scripts/arithmetic_research_engine.py catalog --local`, `frontiers --local`, and `query --local --target-constant BC-09 --status certified --limit 4`. Use `card FULL_ID --local`, `export FULL_ID --local --output CERTIFICATE.json`, and finally `verify CERTIFICATE.json`. The list of rows from the live catalogue is not expected to be immutable.
