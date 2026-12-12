# R1-Hail-Grok: cross-provider review of W1-Hail (Phase 58 Wave I)

**Reviewer:** R1-Hail-Grok (Grok 4.7). **Lane under review:** W1-Hail.
**Branch:** `research/phase-58-classical-digit-distribution`, source base `cfe6a7ed4c0e967e710e0cd3be28db5c11006695`.
**Reviewed:** [engine note](w1-hail-engine-sol.md), [run ledger](search-runs.md), the nine manifests in [manifests](manifests/), `scripts/phase58_hail_worker.py`, `scripts/phase58_hail_log.py`, `scripts/phase58_hail_pell.py`, `scripts/phase58_hail_radix.py`, and the pinned control `scripts/phase57_w1_a1_ternary_sol.py`.

**Scope.** This is a cross-provider AI review. It is not independent human peer review. The replays recompute the sealed packets from the recorded sources. No benchmark status, registry entry, or evidence label was changed. The only file written for this review is this note. Nothing was committed.

## Verdict: Accept with minor fixes

No Critical or Major findings. The three sealed jobs, their positive and adverse controls, and the read-only BC-09 catalogue receipt agree with an independent exact-arithmetic check and with both Hail replay modes. One Minor wording fix belongs in the run ledger. One Nit is listed with it. Every measured count remains a finite certificate.

## Findings

**Minor.** In the Pell section of [search-runs.md](search-runs.md), the 8,180-state sentence says that none of those states violates the √5 wide or small forcing test. The worker applies that escape test only on √5, where both counters are zero across 2,045 cuts. The small-band outer-six count is also zero on φ, √2, and √8. The wide-band outer-two count is not: the packet records 456, 509, and 292 such cuts on those three genuine trajectories. Those counts are in the packet, and the engine note already says the same numerical bands do not have the √5 meaning for √2. The ledger sentence should limit "none" to the √5 trajectory.

**Nit.** The same paragraph says the corresponding √2 band "only shows a square-residue hit" after correctly stating 3,737 certified pairs out of 6,594. Of the certified pairs, 2,029 have a middle trit among the next two and 1,708 do not. The explicit adverse example is right: convergent index 6, cut 6, residue 205/729, next trits `22`. The clause should say that a √2 certificate does not force a middle trit.

## Dual-mode replay

Hail's interpreter is CPython 3.14.4, the preflight version. The worker imports `fcntl`, so the documented replay command is the Linux command. Both modes were run on Hail from `~/NormalityRuns/phase58`, reading the sealed result packets and the manifest copies of the sources. The invocations were `python3 -I -B` and `python3 -I -B -O`. They did not enter `run` or `seal`, and they did not rewrite a snapshot. Stdout was hashed on Hail. Each pair is byte-identical, stderr is empty, and the stdout digest is the digest in the audit receipt. The empty-stderr digest is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

| Job | Flags | Exit | Stdout bytes | Stderr bytes | Stdout SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `p58-log-family-cancel` | `-I -B` | 0 | 156 | 0 | `1c30c7318e5c353a6338aa20239bfc391189344a11177ffd2af1234847ff255e` |
| `p58-log-family-cancel` | `-I -B -O` | 0 | 156 | 0 | `1c30c7318e5c353a6338aa20239bfc391189344a11177ffd2af1234847ff255e` |
| `p58-ternary-pell` | `-I -B` | 0 | 151 | 0 | `7c55576607b06d60ecec189276ad7a4645481ed56246976e129b13ca26eeb4b9` |
| `p58-ternary-pell` | `-I -B -O` | 0 | 151 | 0 | `7c55576607b06d60ecec189276ad7a4645481ed56246976e129b13ca26eeb4b9` |
| `p58-allradix-audit` | `-I -B` | 0 | 154 | 0 | `21fd20017350e40a8f485405417730049f09172ba0d7b10fa3a24e80783da389` |
| `p58-allradix-audit` | `-I -B -O` | 0 | 154 | 0 | `21fd20017350e40a8f485405417730049f09172ba0d7b10fa3a24e80783da389` |

Each replay reported `status` `verified`. The canonical packet digests are `9395f711cad924c2742804cd3b0e92953a909bee6a51c6c6e614b1f85437c3e7` (4 stages), `deaf8c1c50967a3612dc4b01ba86309a9b253ccbde5575a96cba25ff111ddafd` (9 stages), and `323cb25af2e2966825255b741e8f63b5e6c77dcd74ecfaa8d8a1e9718d57fc2c` (12 stages). Those are the digests stored in the three audit receipts. The result files on Hail match the workspace bytes and the recorded packet digests: 152,164 bytes `43bbfb1c…7bcea5a6`, 120,990 bytes `be35f670…c375670b`, and 1,816,823 bytes `a34d9dc7…1d24611b`.

An independent AST walk of the four `scripts/phase58_hail_*.py` files, and of the pinned Phase 57 control, found zero `ast.Div` nodes, zero `ast.Assert` nodes, zero `float` or `complex` constants, and zero `float` or `complex` names or attributes. The guard's negative-test strings are data in the worker. Decoded result packets contain only integers, strings, and nulls. The workspace SHA-256 values are the ledger values, the packet `meta.sources` values, and the Hail manifest copies:

- `scripts/phase58_hail_worker.py`: `53bc22538cd970e0d2da127207a2481a2bbe56e3f61438aef7267328313f4861`
- `scripts/phase58_hail_log.py`: `22dcf6b15bc6c695e3461a8d8131a4e63de5df23a2b43d738b9f15216c331e55`
- `scripts/phase58_hail_pell.py`: `9f5fe3382d9198256a39d5fcd0bc0dfaf5b3b78e2eac1d315bb19454845c92c2`
- `scripts/phase58_hail_radix.py`: `7b29bffd051ed6ae296e4991690b53ef8d602294cc45003ed7a0f4d855c41067`
- `scripts/phase57_w1_a1_ternary_sol.py`: `941f5d6688a639c22b462f2d7ffc51f02e40b0a39f5defc7ff51f27bac9d2873`

## Hail state, snapshots, and the BC-09 card

The process check at 00:31:14 UTC on 2026-12-11, and the repeat at 00:31:57 UTC after the replays, found no Phase 58 search worker. The preflight dashboard, pid 549695, was still the read-only `arithmetic_research_engine.py dashboard` process with `--dir` `$HOME/NormalitySearch` and `--no-allow-requests`.

All three Phase 58 snapshots were opened with `mode=ro&immutable=1`. Each is mode `0444`, returned `PRAGMA integrity_check` equal to `ok`, and matches the recorded size and SHA-256. The same was true after the replays.

| Snapshot | Stages | Bytes | SHA-256 |
| --- | --- | --- | --- |
| `p58-log-family-cancel.sqlite` | 4 | 90,112 | `9e05fcbd5d6d90f6fd77d0ec628c09860279b91df4ee2ffe788b7185047f4e08` |
| `p58-ternary-pell.sqlite` | 9 | 77,824 | `bd55691237ca434b13459a53fd46e3fda804fcff13e3e524daa08efe9ab65f7c` |
| `p58-allradix-audit.sqlite` | 12 | 507,904 | `0fc57a0be4625882a89ed1c78db5b8170ddcdc2372f479bbe3d841f79b81b937` |

Both Phase 57 snapshots are mode `0444`, pass the same immutable integrity check, and still have the preflight hashes. The logarithm snapshot has 8 stages and hash `84eac29ba694b804a28b8654199136c88be7df573c56218173f1474b3cf2f6f7`. The ternary snapshot has 9 stages and hash `ab5233c72350a331bd4de2e83aed3f25aea1d7e8026416b9b7d0755096604397`.

The five production catalogues in `$HOME/NormalitySearch` have no `-wal`, `-journal`, or `-shm` sidecar. Immutable reads give `user_version` 2, `PRAGMA integrity_check` equal to `ok`, and the preflight row counts 14,931, 43,264, 800, 24, and 2,046. Every file under that directory, including the five databases, has modification time on 2026-12-03, before the 00:05:36 UTC preflight. The read of `log-multi.sqlite` left its modification time at 2026-12-03 19:50:18 UTC. The Phase 58 jobs did not modify these catalogues or the Phase 57 snapshots.

The explorer checkout is `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d`, with a clean script tree. Re-running `verify` on the exported certificate returned exit 0 and the stored replay receipt: `status` `verified`, `result_status` `exact_identity_verified`, `compatible` true, running checker `a2d906edcd09bfd3dea56e305feb5490620bd5578410b34596bafe717e6f8b4d`, recorded checker `a83fc68f288ec3c44918269649a9623f5503f95102d765c0973a44b14071ef2d`, and source revision `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`.

The catalogue card id `0006725d52cd363921ae9b1493bab0995ec11c1a07750cd7f20d356b64c41537` is the catalogue digest of [`log-multi.sqlite`, `certificate`, verifier id]. The verifier id `aac4f3395452794cd74b3f9193b15929e1412d48c404e02da43598b0c98bd673` is a `rational-log` row in `log-multi.sqlite`. The canonical certificate stored there is identical to [catalogue-bc09-export.json](manifests/catalogue-bc09-export.json): 12,305 compact bytes, SHA-256 `bdee5968b084d8a5590fc050055fcaeaa30a25085e3e1127b93a1cad22d846f9`. Its evidence label is `Finite certificate`. Its missing hypotheses include a distributional theorem for the complete logarithm. The field `asymptotic_status` records the engine's certified tail identity for this rational-log card. The Hail notes call the card a finite rational-log identity and do not promote it to a digit-distribution theorem for ln 2. The export and replay file hashes match the preflight: `4b46694a1c2b4aefc2b0de9152d38418bf85c4ec4bf5ea3793cae7a16fc2fdd9` and `3f5891586988bc480dce051274825f9d706a6b948868f9f68aab3a9f0cfc9f21`.

The unfiltered BC-01, BC-04, and frontier stdout hashes in the preflight were not re-executed. They describe these same unmodified database files.

## Odd-part cancellation

**Finite certificate, recomputed from the scaled series.** For odd *d* and shift *i*, the head is the sum of \(2^{i-d2^j}/(d2^j)\) over \(j\) with \(d2^j\le i\). An integer head is a sum in lowest terms with denominator 1. On even shifts in \(B_{243}\), \(B_{729}\), and \(B_{2187}\), the {5, 7} integer-head counts are 38, 0, and 0. The 38 starts are exactly the even integers from 244 through 318. The packet's overlap row agrees: `[38, 244, 318, 38, 38]` on \(B_{243}\), and a zero row on the other two packets. There are 46 odd parts from 5 through 101 excluding powers of 3, and 26 of them have a nonempty periodic zero class. The equal-*J* class of {5, 7} is residue 5 modulo 12.

The fractional parts at shifts 224 through 229 are 0 for the 5-head, and 23/32, 7/16, 7/8, 3/4, 1/2, 0 for the 7-head. The 23 even rows from 244 through 288 have literal matches at 252, 262, 266, 272, and 278, and no literal-versus-filtered digit change. On the 38 integer-head rows the packet records 10 literal hits, 10 filtered hits, and 0 digit changes.

The shifted window (7, 8) contains {5, 7, 23} at offsets (0, 0, −2), classes 221 and 353 modulo 660, and {5, 7, 343, 355} at offsets (0, 0, −6, −6), class 5 modulo 2940. Seven scanned odd parts extend {5, 7} inside the tested strip: 23, 31, 41, 47, 59, 83, and 89. The shifted geometries for 11, 13, and 17 have empty residue lists. The BA-260 translate counts are 0/62, 0/183, and 0/548 literal hits, against 13, 50, and 139 genuine hits on those windows, with 8, 49, and 135 filtered hits. The notes keep the required infinite step conditional on a positive-density supply of literal matches. The finite hit rates are not that supply.

## Pell windows

**Finite certificate, with the published examples recomputed from the continued fraction and the integer square root.** Convergent index 3 of √5 is 161/72, norm +1, horizon 7. At cut 4 the phase is 1/8, the square residue is 37/81, and the next six trits are `010021`. Convergent index 6 of √2 is 239/169, norm −1. At cut 6 the phase is 161/169, the square residue is 205/729, and the next six trits are `221222`. The wide-band census is 4,346 certified pairs out of 11,045 for √5, all 4,346 with a middle trit, including 282 error intervals wholly inside [1/8, 1/6]. For √2 it is 3,737 out of 6,594, of which 2,029 have a middle trit, including 108 intervals wholly inside [1/8, 1/6]. The small-band census is 0 out of 10,306 and 0 out of 5,871. The separate √5 fixture at cut 32,415 has leading trillionths 35,217,492, trits `110002`, and residue hash `634c7fb773ff3b957fb47d3c3005f2b6c31c069d003811a3b0e64d95af1b8221`.

Cuts 4 through 2048 give 2,045 states on each genuine trajectory and 8,180 states with multiplicity. Genuine outer edges, previous trit not 1 and depth at least 21, total 1,347 + 1,368 + 1,353 + 1,341 = 5,409, and none fall outside the derivative enclosure. The √5 mass check has 904 eligible outer-two cuts, all with unreduced mass above 1/2. The alternating and thin-basis controls have 236 and 472 eligible cuts, again all above 1/2. The relaxed cells 6881 and 4645 are the images of tails 1/4 and 3/4, with companion tails 5/8 and 7/8.

BA-258 contributes 1,989 sparse and 56 dense eight-trit windows on each of the four trajectories, summing to the 2,045 cuts, with genuine floor count 0 and 7 lifted edges outside the enclosure on each root. The 12 BA-262 grafts have no middle trit, no root-specific zero-start hit, genuine floor count 0, and ordinary gaps at most 12. Their lifted edges total 3,827, all inside the enclosure. Each √5 graft has a positive wide-band outer-two count. The notes do not treat the convergent census or the finite graph as a proof of infinitely many ordinary ones.

## Native-radix audit

**Finite certificate.** The monic list has 33 roots and the radix list has 12 bases, so there are 396 pairs. Cuts 1 through 128 give 396 × 128 = 50,688 cuts. The post-run grid produces 174 intervals on every pair, and 396 × 174 = 68,904 endpoint intervals. The stored \(K_b\) and \(K_b^+\) agree with the closed forms on every base and every root. In particular, bases 3, 4, 5, 8, and 10 give

\(1\to 1\), \(4/3\to 5/3\), \(25/26\to 117/118\), \(8/7\to 11/7\), \(10/9\to 14/9\).

The optimal checked depths are {0, 1} at base 2, {1, 2} at base 3, {1} for every other even base in the suite, and {2} for every other odd base. There are 3,246 intervals whose raw pair count lies below \(K_b^+\) times the interval length. The previous-empty case totals are 45,855 zeros, 135 ones, and 0 cuts with two or more pairs. The smaller root of \(X^2-2^{20}X+1\) has initial carry −1 and a zero-carry stretch on indices 20 through 39. The finite audit checks the inequality with the exact error term. The notes assign the square-root limsup comparison to that inequality plus an envelope argument, and they label the run as a finite check of the inequality.

## Evidence labels

The engine note and the run ledger call all three jobs finite certificates and say they do not establish recurrence, a limiting digit distribution, or a new status for a classical constant. The conditional sentences are implications from an infinite supply of literal matches or of certified √5 cuts with unbounded *m*. The BC-09 card is a finite certificate whose missing hypotheses include a distributional theorem for the complete logarithm. This review does not change those labels.

Cross-provider AI review is not independent human peer review.
