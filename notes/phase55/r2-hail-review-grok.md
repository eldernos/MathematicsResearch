# R2-Hail-Grok: cross-provider review of W2-Hail (Phase 55 Wave II)

**Reviewer:** R2-Hail-Grok (`grok-4.7`, xAI). **Author under review:** W2-Hail (`gpt-6.2-sol`, OpenAI).
**Branch:** `research/phase-55-classical-recurrence-and-discrepancy`.
**Reviewed:** [engine note](w2-hail-engine-sol.md), [search ledger](search-runs.md) (Wave II), `scripts/phase55_hail_q_w2.py`, `scripts/phase55_hail_e_w2.py`, and the `manifests/w2-*` packets.

**Scope.** This is a cross-provider AI review. It is not independent human peer review. The runs below are read-only replays of finite certificates. No benchmark status, registry entry, or evidence label was changed. The only file written for this review is this note. The live Hail quadratic search was left running.

## Verdict: Accept

No Critical, Major, or Minor findings. The 435-leaf certificate is a complete depth-8 partition with a strictly negative exact bound on every leaf, so the Phase 54 shell argument yields β₂ > 585561/500000. The ternary closure empties every late index leaf of (1, 13), keeps (k, n) = (3, 4), and raises the endpoint floor to 8, with zero-run successors `212`, `220`, and `221`. The dyadic closure empties the late class of (7, −41), keeps (2, 3) and (4, 12), and raises the large-index floor to 305/2 with Wave I and to 321/2 with the audited Wave II exchange exclusions.

## Quadratic certificate

Checker `scripts/phase54_w2_ex_q_astra.py`, SHA-256 `d7648ac5598dfaef82cb72d28167a75b45aceb244c049b8e47f236560751ed35`. Its AST audit and Machin calibration passed. The Phase 54 spec hash is `4d2321d8225e9caa1de2f16379d9c0dd1365c557328c522a3d174e737ae90ff6`.

**Independent replay of** [w2-q-best.json](manifests/w2-q-best.json) (SHA-256 `993430be3a374541ee26db740d4f3c7465ea4dba8a34f8cf1c82c3c78523b577`). JSON was loaded with a float-rejecting parser. The object contains no float or complex value. Settings are *d* = 85561/500000, mesh 3072, *H* = 32, scale 10,000, and 435 integer-weight rows. Each bound was recomputed by that file's `row_bound` at degree 2 and exponent 1. The same file's `cover` was called separately from a second partition test: circular arc masks, pairwise intersections, and the sum of leaf volumes.

- Every arc has half-width in {1, 2, 4, 8, 16} and popcount 2*h*. Pairwise intersections are empty. The volumes sum to 64⁸ = 281,474,976,710,656. `cover` returns the same depth, 8, and the same cell count. The 435 leaves are a partition: no gap and no overlap.
- All 435 bounds are `Fraction` values and all are negative. The worst is row 374. Its rational upper bound matches the stored fraction character for character. The value lies strictly between −1/10⁶ and 0, so the ceiling in millionths is 0 while the numerator stays negative.
- Thus *B* = 1 + *d* = 585561/500000 = 1.171122. Then 2*B* = 585561/250000, so √(2*B*) = √585561/500, and 1/(2*B*) = 250000/585561. The packet's transfer field matches these three rationals.

The same witness, replayed through `scripts/phase55_hail_q_w2.py` under `python -I -B` and `python -I -B -O`, exited 0 with empty stderr. After converting Windows CRLF to LF, stdout is 498 bytes and SHA-256 `b9f5f67b45ccd90b4e2b30f79bc749b4d9d8f78e92ed38b4aacd7730580c0ae4` in both modes, the sealed receipt. Local CPython is 3.13.13. Hail's audit manifest records CPython 3.14.4 for the same stdout hash.

The replay functions in `phase55_hail_q_w2.py` and in `replay_record`, `evaluate_cover`, `assess`, `rank`, and `validate_plan` contain no `float`, `complex`, or `assert`. The discovery LP in `Search` uses floating HiGHS. Those floats are outside the replay path. The certified object is the integer weight vector and the exact bounds above.

## Ternary branch (1, 13)

The positive-index scan through *k* = 25 returns only (3, 4). Direct evaluation gives *F*(3) = 162 = 2·3⁴. The difference *F*(*k*+1) − *F*(*k*) equals (4*k*+14)*Dₖ* − 12*Dₖ₋₁* and is positive for 1 ≤ *k* ≤ 11, hence for every *k* ≥ 1 by the same positive-coefficient identity. *F*(4) = 1924 exceeds 2·3⁶ = 1458, so every solution with *k* ≥ 4 has exponent at least 7 and falls under the precision-729 root. That root is exactly 651 modulo 729. The index *k* = 3 is 3 modulo 729, so the seed sits outside the late class.

The four Phase 54 leaves with empty records for signed product +13 are *k* ≡ 3, 435, 867, 1299 (mod 1728). Chinese remainder with 651 modulo 729 produces

6483, 18147, 29811, 41475

modulo 46656, in the order stored by the packet. Each two-adic projection is *n* ≡ 4 (mod 8). Anchor signatures, including the stripped denominator modulo 4 and the fixed sign, agree on these four leaves and on the Wave I reference class. Fixed-prime columns at the 26 primes are identical for the reference index and for a lifted index, since each prime is coprime to 46656.

The inherited exponent set was rebuilt from the Wave I factored rows. It has 307,122 distinct classes, every one congruent to 4 modulo 8, and the four slices (0, 100000), (100000, 200000), (200000, 300000), (300000, 307122) are that set in order. On the leaf recorded in the packet, anchors −1, 1, and 2 leave each slice count unchanged, and the 26 fixed primes then leave every slice empty. That is one leaf. The full compatible domain is the 9,761,706 classes *n* ≡ 4 (mod 78,093,648). Applying those 26 primes to all of them leaves exactly the twelve exponents stored in [w2-e-orthogonal.json](manifests/w2-e-orthogonal.json), including the seed exponent 4.

Each of those twelve exponents was joined, through all five literal anchors, with each of the four late index leaves: 48 joins. Every join is empty. The seed itself, evaluated at *k* = 3 rather than on a late leaf, passes anchors 4, −9, −1, 1, and 2 with positive unit denominator 1 and Jacobi symbol +1. No compatible late class was omitted, and no positive-index solution other than (3, 4) remains.

**Floor and successors.** The Phase 54 verifier was replayed under `python -I -B`. It exited 0 with empty stderr and stdout SHA-256 `eac65e3ec2bce4cba901e96b514e666ef964a3d73159ab0aee03538784940919`. It reports 304 of 386 ternary leaves closed, with open doubled limits +16 on even-even coordinates and +13, +17, −19, −23 on odd coordinates. The admissible products with absolute value strictly between 13 and 16 are only ±16, and the open even-even leaves all carry sign +16. There is no primitive odd pair of product 15: 3 divides 15, and +15 is not 1 modulo 4. Pairs (1, 15) and (−1, 15) are already outside the endpoint roster. After the late +13 leaves are removed, the positive products start at +16 and the negative floor remains 19/2, so the endpoint floor is 8.

At a zero run of length *n*−2 the scaled tail is 9*t* with 0 < 9*t* < 9, so only doubled limits strictly below 18 can appear. The surviving ones are 16 and 17. The first three ternary digits are `201` at 13/18, `221` at 17/18, `212` immediately below 8/9, and `220` immediately above 8/9. Removing 13/18 leaves `212`, `220`, and `221`. This identification is eventual, with the Phase 54 ineffective threshold.

## Dyadic branch (7, −41)

The positive-index scan through *k* = 25 returns only (2, 3) and (4, 12). The difference *F*(*k*+1) − *F*(*k*) equals (28*k*−34)*Dₖ* + 48*Dₖ₋₁* and is positive for *k* ≥ 2. *F*(5) = 85,582 exceeds 2¹⁶, so every solution with *k* ≥ 5 has *N* ≥ 17. The even roots of *F*(*k*) ≡ 0 (mod 16384) in one full period are exactly *k* ≡ 3076 (mod 4096). The companion equation (31, −9) has the single root 1382, and the same Phase 54 replay reports that branch closed. Large solutions of (7, −41) therefore lie on the class emptied below. The two seeds have indices 2 and 4, outside that class.

The packet has 46 stages, in the plan order: controls, four ternary slices, nine primes for factor 43, nine for 173, twenty for 42,853, then anchor 9, anchor 7, and the result. Each factor begins with a complete set of residues. The stored chains are nested and always retain 0. Independent recomputation of the 43-chain and the 173-chain reproduces the packet, and each ends at {0}. The 42,853-chain ends at

0, 16653, 17006, 19429, 26232, 29734.

Chinese remainder of those residues with 0 modulo 43 and 0 modulo 173 reproduces the six multipliers stored in the packet. Their exponents are the six values in the anchor-9 projection. The anchor requires target sign +1. Three of the six columns at *p*₉ = 59,308,553 are empty. The other three have local characters {−1} only. All six literal joins are empty. The order of 2 at *p*₉ is 14,827,138, as claimed. The seed witnesses at anchor 9 have symbols +1.

**Anchor-7 fix.** *F*(7) = 56,379,842 = 2·28,189,921, and 28,189,921 is prime. The batch record for anchor 7 has no prime-support field. Passing that record to the anchor loader raises `TypeError`. The revised worker passes the support (2, 28,189,921) explicitly, and the loader accepts it. The sealed v1 snapshot stops at cursor 44, which is the committed anchor-9 stage; the v2 snapshot reaches cursor 46. An independent square walk modulo *p*² reproduces the prime projection {4, 76822}, retains 76822, and recovers the Wave I coefficients

16384, 18010534, 18811888, 10050265, 2185356, 24852796

with Jacobi symbols −1, −1, +1 on the first three discriminant values. The nonzero slope excludes (p−1)/2 = 14,094,960 classes and leaves (p+1)/2 = 14,094,961. Because the anchor-9 join is already empty, the combined survivor count is 0. The early witnesses still pass: at anchor 7, (2, 3) has unit denominator 5 and symbol −1, and (4, 12) has unit denominator 3 and symbol +1. In each case the symbol equals the Jacobi symbol of the power of 2, so the literal control holds. The symbol −1 is the character of that small denominator. It is the recorded witness, and the equation 7*D*₂ − 41*D*₁ = 2³ still holds.

Both isolated replays of [w2-euler-results.json](manifests/w2-euler-results.json) (SHA-256 `8a60bbf973c48276c8f3c70b48e5358acb663e3c3a48bc7c5667e2a1455c9a38`) exited 0 with empty stderr. LF-normalized stdout is 5,608 bytes and SHA-256 `76a5c1cc396f597509f104f830e0c2b718f9b2389c27ca76945eb783966a9612` under `python -I -B` and under `python -I -B -O`. The worker, the Euler checker, and `phase55_w1_e_sol.py` pass their integer AST audits. Replay evaluates those modules. It does not use the quadratic LP.

**Floors.** The signed products strictly between doubled magnitudes 289 and 305 and congruent to 7 modulo 8 are exactly −297, +295, and +303. The Wave I modular replay prints that those three, and the ternary product +83, are closed. With (7, −41) removed for large *N*, the next candidates are −305 and +311. The unsigned floor is 305/2 and the rounding-down floor is 311/2. That is the transfer stated in the engine note.

The Wave II exchange certificate was replayed as well. Its admissible row counts at (−305, +311, −313, +319, −321, +327, +335, +343) are (4, 2, 2, 6, 6, 4, 4, 2). Every mask is empty except the even row (3, 107) at −321, with *N* ≡ 7 (mod 110880). Combined with the closure of (7, −41), the unsigned floor is 321/2. The positive candidates 311, 319, 327, 335, and 343 are closed, so the rounding-down floor is 351/2. An even nearest numerator still scales the reduced error by at least 4. The engine note states the Wave I floors. The sharper pair is the same closure read together with the exchange certificate. Neither floor is an attainment statement.

## Replay, snapshots, and the live search

Input hashes for the quadratic and Euler workers, checkers, plans, inherited packets, checkpoint library, and spec files match the audit manifests byte for byte, with no CR bytes in those files.

Read-only Hail snapshots, each opened with `mode=ro` and `PRAGMA integrity_check = ok`:

| Snapshot | Bytes | Cursor | SHA-256 |
|---|---:|---:|---|
| `w2-q-initial.sqlite` | 352,256 | 2 | `ba96c2b47a1b33d14afb056346a2015e4dece9d24eff833adfef2fb6e21a126d` |
| `w2-q-cursor3.sqlite` | 544,768 | 3 | `9bdba66506dde8e63c123965e2fccc676137887bda1e5e11fdb5256618871704` |
| `w2-e-v1-cursor44.sqlite` | 466,944 | 44 | `63fcc416bcd52de65e30cbf1f56cf88dfe293c76b86e8d164e55548987cb6135` |
| `w2-euler-results.sqlite` | 471,040 | 46 | `8aa3a1ddb469fbf90aacab666cc82ecbd8053ffc598ac408702575aa692e5348` |

At the read-only check, Hail PID 1519298 was still the quadratic search: niceness 10, about one core, RSS near 1 percent, elapsed 51 minutes. It had committed three unsuccessful stages after the sealed 1.171122 cover: excess 43/250 (*B* = 1.172) with 48 nonnegative leaves and ceiling +1194 millionths; excess 69/400 (*B* = 1.1725) with 62 leaves and ceiling +1843; excess 173/1000 (*B* = 1.173) with 91 leaves and ceiling +2367. The process was then in the final planned stage, excess 7/40. Those failures leave the sealed inequality unchanged. The job was not interrupted, and its live database was not opened.

## Evidence labels

The bound β₂ > 585561/500000 is a **Paper proof** with a **Finite certificate**: the Phase 54 Jensen-shell and attainment arguments, applied to a complete angular partition whose exact bounds are strictly negative, with **External input** from Ridout through the Phase 51 interval inequality. The digit coefficient √585561/500 and the additive 2-basis ceiling 250000/585561 have that same scope. Nothing here is kernel-verified, and no benchmark status moves.

The ternary and dyadic emptiness statements are **Finite certificates** about explicit residue classes. The moving-symbol steps use Jacobi reciprocity and the supplementary laws as **External input**. The floor sentences are **Paper proof** on top of those certificates and the inherited Phase 54 and Wave I rosters. The Wave II exchange exclusions used for 321/2 are a separate **Finite certificate**, replayed in this review. Attainment of either floor, and the optimal quadratic threshold, stay **Open**.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

None.

## Caveat

Cross-provider AI review is a form of AI review. It is not independent human peer review. The infinite bound β₂ > 585561/500000 rests on the Phase 54 paper argument plus the finite replay above. The Euler exclusions are exact statements about the residue classes named here. The floor 305/2 is the Wave I transfer after this closure. The floor 321/2 also uses the replayed exchange certificate. Neither review nor the finite searches proves that those floors are attained.
