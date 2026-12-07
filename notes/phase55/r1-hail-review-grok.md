# R1-Hail-Grok: cross-provider review of W1-Hail (Phase 55 Wave I)

**Reviewer:** R1-Hail-Grok (`grok-4.7`, xAI). **Author under review:** W1-Hail (`gpt-6.2-sol`, OpenAI).
**Branch:** `research/phase-55-classical-recurrence-and-discrepancy`.
**Reviewed:** [search ledger](search-runs.md), [engine note](w1-hail-engine-sol.md), `scripts/phase55_hail_{q_worker,e_worker,common}.py`, and [manifests](manifests/).

**Scope.** This is a cross-provider AI review. It is not independent human peer review. The runs below are read-only replays of finite certificates. No benchmark status, registry entry, or evidence label was changed. The only file written for this review is this note.

## Verdict: Accept with minor fixes

No Critical or Major findings. The 410-leaf certificate gives a strictly negative exact bound on a complete depth-7 partition, with worst ceiling −19 millionths, so the Phase 54 shell argument yields β₂ > 23413/20000. The Euler packet covers all 9,761,706 compatible ternary classes, preserves the three positive solutions, and excludes the stated dyadic seed class. One sentence in the engine note misstates the ternary column at 13. The certificates themselves stand.

## Quadratic certificate

Checker `scripts/phase54_w2_ex_q_astra.py`, SHA-256 `d7648ac5598dfaef82cb72d28167a75b45aceb244c049b8e47f236560751ed35`, matches every quadratic packet. Its AST audit and Machin calibration passed. The Phase 54 spec hash is `4d2321d8225e9caa1de2f16379d9c0dd1365c557328c522a3d174e737ae90ff6`.

**Independent replay of** [q-near-frontier.json](manifests/q-near-frontier.json) (SHA-256 `b83cd70c212664535bb344e522081ae73705523d7a7fbcf6f299f144bf2682db`). The call used that file's `cover` and `row_bound`, with JSON loaded under a float-rejecting parser. Settings are *d* = 3413/20000, mesh 3072, *H* = 32, scale 10,000, and 410 integer-weight rows. The rows are identical to the last stage of [q-jensen-shell-repair-final.json](manifests/q-jensen-shell-repair-final.json). Row 345 has sector `[[14,2],[26,2],[34,2],[50,2],[0,8],[16,8],[16,8]]`.

- `cover` returned depth 7 and 64⁷ = 4,398,046,511,104 cells.
- A second check, bitwise arc masks and pairwise intersections, found the same volume and zero overlapping leaves. Every arc had popcount 2*h* with *h* in {1, 2, 4, 8, 16}.
- All 410 bounds are `Fraction` values and all are negative. The worst is row 345. Its rational upper bound matches the stored fraction character for character, and −20 < 10⁶ times that bound ≤ −19, so the ceiling is −19 millionths.
- Thus *B* = 1 + *d* = 23413/20000 = 1.17065, and the stored witness is accepted.

The same witness, replayed through `scripts/phase55_hail_q_worker.py` under `python -I -B` and `python -I -B -O`, exited 0 with empty stderr. After converting Windows CRLF to LF, stdout SHA-256 is `965f8d2ac705716a135b88a5129f382dba71075be47658a88e147a38f67c2879`, the sealed receipt. Local CPython is 3.13.13. Hail's audit manifest records CPython 3.14.4 for the same stdout hash.

**Ranked leaves in** [q-jensen-shell-final.json](manifests/q-jensen-shell-final.json), recomputed by the same dual-mode replay (stdout SHA-256 `c253899f57078d46e37034584dd82040a2b4835341d92e731d746d73dd8f2bca` in both modes). Every stage has depth 7 and 64⁷ cells.

| Stage | *d* | Mesh | *H* | Rows | Nonnegative leaves | Worst ceiling (millionths) |
|---|---|---:|---:|---:|---:|---:|
| Old cover | 341/2000 | 1024 | 16 | 406 | 3 | +99 |
| Closed cover | 341/2000 | 1536 | 16 | 406 | 0 | −103 |
| Main search | 171/1000 | 1536 | 24 | 411 | 1 | +608 at row 346 |
| Main search | 7/40 | 3072 | 32 | 414 | 168 | +9162 at row 305 |
| Main search | 9/50 | 3072 | 32 | 415 | 253 | +20893 at row 306 |

The old-cover nonnegative rows are 341, 333, and 103, with ceilings +99, +71, and +44. The portable file [q-11705.json](manifests/q-11705.json) is the closed 406-row stage, including the bound −103. The repair replay (both modes, stdout SHA-256 `af4bb59c5590fc665d4081f4a3f5b59da2067d1fe9c2fb030995226f823a3064`) leaves one nonnegative leaf at *d* = 171/1000: row 345, ceiling +493, on the 410-row cover used above.

## Euler packet

Checker `scripts/phase54_w2_ex_e_sol.py`, SHA-256 `c2e58fb83424f97bb212a37d26d97c03a3b701b8c680de534ddf91822130be6f`. Orders of 3 modulo 13, 37, 17, 409, and 255209 are exactly 3, 18, 16, 204, and 255208. The small period is lcm(8, 3, 18, 16, 204) = 2448 and the large period is 255208. Their gcd is 8, and lcm is 78,093,648.

The compatible domain is *n* ≡ 4 (mod 8). It contains 78,093,648/8 = 9,761,706 classes. The factored ranges `range(4, 2448, 8)` and `range(4, 255208, 8)` have 306 and 31,901 entries. Every pair is compatible modulo 8, the moduli meet the CRT hypothesis, and the product is 9,761,706. That is a complete set of representatives, with no missing class and no repeated class. The four large-prime sign masks partition those 31,901 exponents. The stored survivor total recomputes as 307,122. Component visits are 306 + 31,901 = 32,207.

The pre-anchor solution is preserved on its own: *D*₃ + 13*D*₂ = 162 = 2·3⁴, both anchors have positive unit denominator 1, and both Jacobi symbols are +1. The tail class *n* ≡ 4 (mod 78,093,648) has an empty literal join.

A second representative of each of the four large-prime masks was joined, through the Phase 54 anchor relation, with all 306 small-period classes. All 1,224 literal joins matched the factored packet, 48 of them nonempty. No small class omitted from the survivor rows produced a nonempty literal join.

**Dyadic branch.** With *D*₋₁ = −1, *D*₀ = 1, and *D*ₖ₊₁ = (4*k*+2)*D*ₖ + *D*ₖ₋₁, the denominators are *D*₁ = 1, *D*₂ = 7, *D*₃ = 71, and *D*₄ = 1001. Both stored solutions hold: 7*D*₂ − 41*D*₁ = 8 = 2³ and 7*D*₄ − 41*D*₃ = 4096 = 2¹². The packet's early witnesses give positive unit denominators 7 and 5, each with Jacobi symbol +1.

The prime 59,308,553 has order of 2 equal to 14,827,138. The excluded modulus lcm(591988320, 14827138, 172) equals 188,716,089,073,105,440. Recomputing the *r* = 9 column at exponent 12 gives index residues 1 (mod 3), 4 (mod 173), and 4 (mod 59,308,553). Joined with *k* ≡ 3076 (mod 4096), the unique positive representative is 31,519,886,343,172 modulo 126,079,545,372,672, and the moving denominator is 157,599,431,715,835. An independent Jacobi symbol of the signed kernel on that denominator is −1, while the even power of 2 contributes +1. The literal anchor relation is empty, so *N* ≡ 12 (mod 188,716,089,073,105,440) is excluded on this index leaf. The multiplier *t* = 0 lies in large sign mask 2 and small sign mask 1, a pair absent from the allowed list, so the lift survivor count does not put this class back.

The two visited slices *t* ≡ 0, 1 (mod 173) contain 2·42,853·43 = 3,685,358 joint classes and 85,706 + 43 = 85,749 component visits. The sign masks partition those sets. The seven allowed mask pairs contain 968,735 classes. The unvisited slices are exactly 2 through 172. All 16 literal mask-pair joins, one from each pair of sign masks, agree with that rule. The *r* = 7 stage stays deferred because the *r* = 9 seed join is empty.

Both worker modes replayed [euler-open-branches-final.json](manifests/euler-open-branches-final.json) with exit 0, empty stderr, and LF-normalized stdout SHA-256 `d1145a1b3dadb49485d2171670b5a6696f80b51ad291dd64f31fead768f4c0cf`.

## Replay, locks, and host state

On this Windows host every replay stdout uses CRLF. Replacing CRLF by LF makes each stream byte-identical to the committed `.jsonl` receipt and to the other Python mode. Hail's recorded streams are already LF. The eight computation-audit manifests under `receipts/audit-runs/` on Hail have the SHA-256 values stored in [exact-replay-receipts.json](manifests/exact-replay-receipts.json). The frontier manifest records exit 0, empty stderr (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`), and the same stdout hash.

The checker sources contain no `float`, `complex`, or `assert`. Replay loads packets with a float-rejecting parser and evaluates the checkers. The quadratic discovery LP uses floating HiGHS; those floats are outside the replay path, and the certified object is the rounded integer weight vector.

Single-writer rejection was reproduced locally (`msvcrt`) and on Hail (`fcntl`): a second opener raises `ValueError` while the first holds `writer.lock`. The workers pass SQLite page caps of 64 MiB and 48 MiB. The Euler worker refuses a lift above 150,000 local classes, and each HiGHS call is given a three-second limit.

Read-only Hail snapshots, each with `PRAGMA integrity_check = ok`:

| Snapshot | Bytes | Cursor | SHA-256 |
|---|---:|---:|---|
| `q-jensen-shell-wave1.sqlite` | 454,656 | 3 | `8b547779b6cdbed37abb8a42e32df70a817eb0ba823e29102930eb2d9ae4c52a` |
| `q-jensen-shell-final.sqlite` | 1,003,520 | 5 | `6e0aa2ef194e312e1b7a8ee84355fa20010e5f7c44a8e859b3dec8814bd2faed` |
| `q-jensen-shell-repair-final.sqlite` | 462,848 | 3 | `ed8f649eb9be61810962e0028f1014b1b3e11e8451558a15351be51613b613ec` |
| `euler-open-branches-final.sqlite` | 917,504 | 5 | `0d4a16ba28ec6b325464b9672e2216b83ff5f16fe57ae9b2c3e4cc3361e75e8d` |

Hail `code/phase55_hail_q_worker.py` hashes to the main packet's worker, `f7213929…`. `code-v2` hashes to the repair packet's worker, `afa50327…`. `code-v3` hashes to the committed workers, `caada8fa…` and `de2201e9…`. Checker, common, checkpoint, spec, and plan hashes in the packets match the files reviewed here. The committed worker is the replay worker; it reproduces the packets sealed under the earlier search workers.

`~/phase38-full-gate` is clean at `963f0f3592bd89d76ec3077549c71da071d96572`. Its directory mtime and the mtime of `~/NormalitySearch` are both before the 2026-12-07 18:51 UTC search. The paired-log control, run with `python -B scripts/arithmetic_research_engine.py paired-log replay`, exited 0 with empty stderr. The six decisions are `PROMOTE, REJECT, REJECT, UNDECIDED, PROMOTE, REJECT`. The LF-normalized stdout SHA-256 is `9caa676b8d72eef7dbcae3a2ff6a4e8edaa7873216cfa03d51d30b2fbb42de01`, the Phase 54 value. The pinned plan and result hashes match as well.

## Evidence labels

The bound β₂ > 23413/20000 is the Phase 54 shell inequality and attainment argument, applied to this 410-leaf certificate: every leaf of a complete angular partition has a strictly negative exact bound at *d* = 3413/20000. The engine note's label, paper proof with finite certificate, matches that scope. The same note leaves *d* = 171/1000, 7/40, and 9/50 unresolved, with the nonnegative leaf counts above. Nothing here is kernel-verified, and no benchmark status moves.

The Euler statements are finite certificates about explicit residue classes. The remaining 171 dyadic slices, the 968,735 survivors inside the two visited slices, and the other signed leaves stay open. The note already says that cross-provider AI review is not independent human peer review. This review is the same kind of check.

## Findings

### Critical

None.

### Major

None.

### Minor

**m1. The seed-class sentence splits one column into two anchors.** In [w1-hail-engine-sol.md](w1-hail-engine-sol.md), the paragraph on *k* ≥ 1731 says that at *n* ≡ 4 (mod 78,093,648) the *r* = 4 projection at 13 is {2, 9, 10} and the *r* = −9 projection is {3, 5, 7}. The recomputed column at 13 is {2, 3, 5, 7, 9, 10} for both anchors, and the local signs agree: −1 on {2, 9, 10} and +1 on {3, 5, 7}. The factored survivor row for this small class keeps only {2, 9, 10}, each with required sign −1. The literal join of the full class *n* ≡ 4 (mod 78,093,648) is empty, and (*k*, *n*) = (3, 4) remains a separate positive witness. Replace the two-projection sentence with that column, the common local signs, and the empty join. [search-runs.md](search-runs.md) already states the empty join without the incorrect sets.

### Nit

None.

## Caveat

Cross-provider AI review is a form of AI review. It is not independent human peer review. The infinite bound β₂ > 23413/20000 rests on the Phase 54 paper argument plus the finite replay above. The Euler exclusions are exact statements about the residue classes named here.
