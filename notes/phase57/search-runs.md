# Phase 57 Wave I · Hail search ledger

The source base for both jobs was receipt `4b81542ecccd4a93427e3f1e45fbecca6b431c0b` on `research/phase-57-classical-digit-distribution`. Hail ran the three exact local source files uploaded from that checkout. Both jobs are sealed. All measurements in this ledger are finite certificates. [Mathematics and lane findings](w1-hail-engine-sol.md)

## Preflight and resource use

- At 09:56:12 UTC on 2026-12-08 there were zero active Hail search workers. The persistent read-only dashboard was visible. Hail had Linux 7.0.0-43-generic, CPython 3.14.4, SQLite 3.46.1, an AMD Ryzen 7 7730U, 16 logical CPUs, 28,864 MiB available RAM and 1,193,905 MiB free on the run volume.
- Phase 56 `w1-hail-euler.sqlite` and `w1-hail-log.sqlite` were mode 0444. Their immutable integrity checks returned `ok` and their SHA-256 hashes matched the seal at `6c1172b4be15eba4ef4938011f024bae010c7625bdde3b5b7db06c2ec3c68430` and `0e6b5b7e62e128c96bb9390ed5e1478abd47710b7da5431bfe50c1d960343f16`.
- The pinned Phase 56 query checkout at `12f22054afed354b832fb07b5944111a8ea523c9` read the shared production catalogue with `catalog --local` and `frontiers --local`. The catalogue returned five available databases with candidate counts 14,931, 43,264, 800, 24 and 2,046, with zero incomplete or unreadable rows. The frontier response returned 200 entries with zero skipped certificates and zero unavailable databases. Stdout SHA-256 was `fe0b9dea0c8521d072fef449365b55ce06ebc6f5f8c947a50b2fb68959146287` for the catalogue and `0eb5c09aa487516d2a4ba5ff1cc7056d94f05d63d617ebef1c33b5ed73079c09` for frontiers. [Preflight receipt](manifests/w1-hail-preflight.json)
- Each worker used one logical CPU at niceness 10, with both jobs occupying at most two logical CPUs at once. Every invocation used a 1 GiB address-space cap, 145 CPU seconds, 150 wall seconds with a 5-second kill grace, a 128 MiB file cap and a 64 MiB SQLite page cap. The exclusive writer lock rejected a second writer before database creation. SQLite used synchronous transactions with one atomic commit per stage. The seals passed immutable `PRAGMA integrity_check` and row-hash verification. The process check at 10:05:48 UTC found zero active search workers.

## `p57-ternary-conv`

The target is 1/20 ≤ *r*ₘ ≤ 9/20 at a genuine √5 cut with *a*ₘ₊₁ = 0. The stronger target additionally asks for *m* = 2*i* − 2, *a*ᵢ = 2, *W*ₘ₊₁ = 0, *W*ₘ₊₂ = 4 and a nonnegative later-column tail of at most 1/180. The job also tested all three companion/root-specific arcs, the trit-2 diagnostics, carry lifts and norm flags. It ran on CPU 6 and paused at 4/9 before resuming to 9/9. Compute stages took **9,097,166,719 ns** in total. Both successful replay modes exited 0 with empty stderr.

- **Parameters and exact score.** There are 2,045 cuts per root, with 4 ≤ *m* ≤ 2048. For √5, φ, √2 and √8 respectively, the own-arc scores at eligible zero-next-trit cuts were **173/694, 169/706, 200/672, 31/671**. The strong pattern score was **0/2743** at zero-next-trit cuts. It fired once on √2 at a next-trit-1 cut. Exhaustive depth-16 trees at anchor lengths 14, 18, 32 and 128 used run caps 2, 4 and no cap. All 48 survived. [Exact result packet](manifests/p57-ternary-conv-results.json)
- **Controls.** √5 at *m* = 12 passes with *r*ₘ = 51280/531441 and next trits `01`. φ at *m* = 10 and √8 at *m* = 4 fail when the shared diagnostic arc is used as a universal forcing test. The sparse 28·2ᵏ word passes the primary rejection filter at every tested `20` cut. It also matches the diagonal and tail at *m* = 54 before giving next trits `02`. [Exact control details](w1-hail-engine-sol.md#a1-and-a2--ternary-square-residues-and-carry)
- **Decision and infinite scope.** Seal at the stated depth. An unbounded family of genuine zero-next-trit hits in a root’s designated forcing arc proves infinitely many ordinary ones there. For the coordinator pattern specifically, an unbounded family of eligible genuine √5 diagonal cuts would give the required arc hits. A tree argument would need to rule out all late genuine avoidance under a constraint proved for the quadratic, such as its sublinear balanced gaps. The constant-cap trees retained survivors. [Continuation requirements](w1-hail-engine-sol.md#a1-and-a2--ternary-square-residues-and-carry)

The sealed snapshot `~/NormalityRuns/phase57/snapshots/p57-ternary-conv.sqlite` is 17,182,720 bytes with SHA-256 `ab5233c72350a331bd4de2e83aed3f25aea1d7e8026416b9b7d0755096604397`. Packet SHA-256 is `99c16d48f8bbea4ba73c6dd7afcc64a8ae729ed933b02a692bcb4fa71d50035a`. Each replay stdout SHA-256 is `cbdc40939d152cdcb90069c8e45e4e78d92ed1ca2382b7cfb68da37e4d3bd609`. The sealed and offline-regenerated √2 streams both hash to `34fcc725fba0328ce36fc4989c47648a193884cf6ff7d2ac9f5b17d30ab1fbee`. [Run timings and seal](manifests/p57-ternary-conv-audit.json)

## `p57-log2-dyadic`

The target is that the restored remainder lands in the quarter cell of *b*ₙ = [⌊3*G*ᵢ₊₂⌋]₄. A sufficient integer gate with *i* = 2*n* is *b*ₙ*T* ≤ 4*j* and 4(*j* + 1)(*i* + 1) + 4*T* ≤ (*b*ₙ + 1)*T*(*i* + 1). CPU 7 paused at 5/8 and resumed to 8/8. Compute stages took **5,526,796,744 ns** in total. Both successful replay modes exited 0 with empty stderr.

- **Parameters and exact score.** All even shifts from 2 through 6,560 were checked in complete packets *B*₁, *B*₃, …, *B*₂₁₈₇. On all 3,280 rows, the raw and restored scores were **846/3280 and 845/3280**. The *i* ≡ 2 mod 4 single-term subset had **770/3280** of the even rows, above the union bound of 1/6 for that denominator. Its raw and restored scores were **206/770 and 205/770**. Ten genuine rows changed digit after restoration. The integer gate certified **843/3280** rows overall and **204/770** on the designated single-term subset. [Exact result packet](manifests/p57-log2-dyadic-results.json)
- **Controls.** The literal Phase 56 *B*₂₁₈₇ counts of 559 raw and 558 corrected hits are reproduced. Its cut *i* = 5168 changes a raw hit to a corrected miss. The BA-260 packet-dependent translates give zero raw and corrected hits on the 62, 183 and 548 rows of the three control subwindows, while the literal trajectory gives 13, 50 and 139 hits by each test on those same rows. [Carry and translate details](w1-hail-engine-sol.md#c1-and-c2--the-dyadic-coordinate-of-the-logarithm)
- **Decision and infinite scope.** Seal the complete packets. For a fixed γ > 0, a proof of at least γ*q* restored hits on infinitely many complete *B*<sub>*q*</sub> suffices for *D*⁻(ln 2; 4) ≤ 1 − γ/8 by the existing fourth-label transfer. It suffices to prove the count for the displayed sufficient gate, including on the single-term subset alone. The BA-260 control shows that preserving the tested packet-local projections and fresh anchors alone can still give zero hits. [Infinite-scope gate and transfer](w1-hail-engine-sol.md#c1-and-c2--the-dyadic-coordinate-of-the-logarithm)

The sealed snapshot `~/NormalityRuns/phase57/snapshots/p57-log2-dyadic.sqlite` is 13,586,432 bytes with SHA-256 `84eac29ba694b804a28b8654199136c88be7df573c56218173f1474b3cf2f6f7`. Packet SHA-256 is `5b8463cd3d5889a19407d6be40a598133ac0d5173ba7c2715541c9a918f3db6e`. Each replay stdout SHA-256 is `5c9476991fa8de1ce0f7d4450e143c0755be480311f95f02e7f0a95c87971fd5`. The sealed and offline-regenerated *B*₂₄₃ streams both hash to `2f6cbcbee7cc43d56f5690c501110f43719732464e0d7de969a516dfe689de4a`. [Run timings and seal](manifests/p57-log2-dyadic-audit.json)

## Exact restart and replay

The final source hashes were the same before and after the run.

- [Worker and checker](../../scripts/phase57_hail_worker.py) SHA-256 `9abd906f3a3b6205df337d66d43a3548e47f7995d04d1584951fcc8a7ae61d4a`.
- [Ternary kernel](../../scripts/phase57_hail_ternary.py) SHA-256 `a07e980be7e1387a76d84d5b25d2484d27a348d72e9065b8e5b539cb303bba2c`.
- [Logarithm kernel](../../scripts/phase57_hail_log.py) SHA-256 `2ddd28449f8dc87ac3f2ea2c831ce1c478de8f640ccefe907f91856e2d2e5bbf`.
- Preflight, ternary audit and log audit SHA-256 respectively `3a53563ebc60395f08f38c998425349effcda6ed331fd10ed4860b8672c0e261`, `284805c1fd41b27f828c444392dc33500a9cfacd89a95bca5fd8899e16519faf`, `9f8bb011bfb23b2cb977bc9835349de4f37913d19466726baf5b6215dc2913f1`.

The first two engineering exports exposed the same serialization issue in two forms. Python retains integer modulus keys, while JSON uses string keys. Sorting those two forms also gives different orderings. The final producer writes modulus keys as strings before checkpointing, and both final runs began at cursor zero with the final source hashes. The superseded checkpoints and receipts are isolated under `superseded-wire-v1` and `superseded-wire-v2` on Hail.

After `ssh hail`, run the following from the isolated root. The existing sealed jobs are complete. On an interrupted checkpoint, `run` resumes at its committed cursor with the same sources. A fresh rerun or changed mathematical bound needs a fresh private job directory and fresh snapshot name.

```bash
cd ~/NormalityRuns/phase57
w=manifests/phase57_hail_worker.py
bounded() {
  local cpu=$1
  shift
  nice -n 10 taskset -c "$cpu" prlimit --as=1073741824 --fsize=134217728 --cpu=145 -- \
    timeout --kill-after=5s 150s "$@"
}
bounded 6 python3 -I -B "$w" p57-ternary-conv run jobs/p57-ternary-conv --stages 4
bounded 7 python3 -I -B "$w" p57-log2-dyadic run jobs/p57-log2-dyadic --stages 5

# Repeat this block with job=p57-log2-dyadic and cpu=7.
job=p57-ternary-conv
cpu=6
bounded "$cpu" python3 -I -B "$w" "$job" status "jobs/$job/checkpoint.sqlite"
bounded "$cpu" python3 -I -B "$w" "$job" run "jobs/$job"
bounded "$cpu" python3 -I -B "$w" "$job" seal "jobs/$job" "snapshots/$job.sqlite"
bounded "$cpu" python3 -I -B "$w" "$job" export "snapshots/$job.sqlite" --pretty
```

Both jobs replay offline from the repository root with only the three source files and the matching compact packet.

```bash
w=scripts/phase57_hail_worker.py
for job in p57-ternary-conv p57-log2-dyadic; do
  packet="notes/phase57/manifests/$job-results.json"
  python3 -I -B "$w" "$job" replay "$packet"
  python3 -I -B -O "$w" "$job" replay "$packet"
done
python3 -I -B "$w" p57-ternary-conv compute-rows sqrt5
python3 -I -B "$w" p57-log2-dyadic compute-rows B2187
```

The `compute-rows` command regenerates canonical JSON lines without SQLite. On Hail, `rows SNAPSHOT STAGE` extracts the same stream from a sealed database. A genuine ternary row contains *m*, *P*ₘ, two next trits, two convolution coefficients, the residue numerator with denominator 3ᵐ, the remaining tail numerator with that same denominator, the two-cut cross terms, the carry, the nearest norm, the flag window and the companion record. A genuine log row contains *i*, *E*, *V*, *T*, *z*, *j*, active lags, the local residue, the fourth label, raw digit, unreduced corrected cell, lookahead, gate indicator and exact boundary data. Large log integers and rational numerator-denominator pairs use hexadecimal strings. The long log packets end with tagged `single_contingency` and `all_even_contingency` rows, indexed by exact `(T,z)` with four label counts. Stage-level stream hashes for every row are in the packets.
