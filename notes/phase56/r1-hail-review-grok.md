# R1-Hail-Grok: cross-provider review of W1-Hail (Phase 56 Wave I)

**Reviewer:** R1-Hail-Grok (`grok-4.7`). **Author under review:** W1-Hail (`gpt-6.2-sol`).
**Branch:** `research/phase-56-classical-digit-recurrence`, checkout `12f22054afed354b832fb07b5944111a8ea523c9`.
**Reviewed:** [engine note](w1-hail-engine-sol.md), [run ledger](search-runs.md), `scripts/phase56_hail_worker.py`, `scripts/phase56_hail_euler.py`, `scripts/phase56_hail_log.py`, and the Hail packets in `manifests/`.

**Scope.** This is a cross-provider AI review. It is not independent human peer review. The replays below recompute the sealed packets. No benchmark status, registry entry, or evidence label was changed. The only file written for this review is this note.

## Verdict: Accept

No Critical, Major, or Minor findings. One Nit records inherited syntax on the paired-log path. The late row \(-321=(3,107)\) keeps the seed \((k,N,n)=(2,7,6)\) and excludes all 37 late exponent lifts. The signed roster through magnitude 357 leaves \(-353\) and \(+359\) as the first open products, so the paper transfer gives absolute and rounding-up floors \(353/2\) and rounding-down floor \(359/2\). The log job reproduces the paired-log SHA-256, all 511 Lambert controls, and 256 singleton Taylor carries. Attainment stays **Open**.

## Euler dyadic floors

**Finite certificate, recomputed independently of `phase56_hail_euler.py`.** The recurrence \(D_0=D_1=1\), \(D_{k+1}=(4k+2)D_k+D_{k-1}\), \(D_{-1}=-1\) gives \(D_2=7\), \(D_3=71\), \(D_4=1001\). Then \(F_{3,107}(2)=128=2^7\), so \(N=7\) and the dyadic shift is \(n=6\). \(F(3)=962\) and \(F(4)=10600\). The form is strictly increasing for \(1\le k\le 8\), and the only positive power of two at \(0\le k\le 7\) is \(k=2\). Every later solution therefore has \(N\ge 14\).

On one returned cycle modulo 64, even indices satisfy \(D_k\equiv -D_{k-1}\pmod 8\) and odd indices satisfy \(D_k\equiv D_{k-1}\pmod{64}\). Those are the row congruences \(b\equiv a\pmod 8\) and \(a+b\equiv 0\pmod{64}\). For every odd magnitude through 357 and both signs, a primitive row exists exactly when the signed product is 7 modulo 8. There were no mismatches. The admissible values through 357 are exactly the residue class 7 modulo 8 from \(-1\) through \(-353\). In particular \(+353\), both signs of 355 and 357, and \(-359\) have no primitive row. The next admissible products after the closed roster are \(-353\) (two rows) and \(+359\) (two rows).

The even-index zeros of \(F_{3,107}\) modulo 256 are exactly \(k\equiv 34\pmod{64}\). The seed \(k=2\) lies outside that class. For every such late index, \(w=k-3\) is positive, odd, and 7 modulo 8, and \(N=7+110880i\) is odd. **External input** is Jacobi reciprocity with the supplementary laws. With \(G=-962=-2\cdot 13\cdot 37\), the identity \((G/w)=(2/w)^N\) reduces to
\[
\left(\frac{k-3}{13}\right)\left(\frac{k-3}{37}\right)=-1.
\]
The complete even columns over \(2^7\) are \(k\equiv 2,6\pmod{13}\) and \(k\equiv 2,6,18,29,33\pmod{37}\). Both residues at 13 have character \(+1\). At 37 only \(k\equiv 18\) has character \(-1\). Direct evaluation of \((-962/w)\) and \((2/w)\) on the positive Chinese-remainder representatives of \(k\equiv 34\pmod{64}\) accepts only the pairs \((2,18)\) and \((6,18)\).

The primes 149, 223, 593, 1481, and 1777 each have multiplier period exactly 37. Their even-index images reduce the 37 lifts of \(N\equiv 7\pmod{110880}\) through 26, 17, 10, and 5 classes to \(\{0\}\). Thus every surviving exponent satisfies \(2^N\equiv 128\pmod{37^2}\). The even column modulo \(37^2\) is
\[
2,6,329,413,510,958,1102,1149,
\]
which contains the early index 2 and reduces to \(\{2,6,29,33\}\) modulo 37. It does not contain the character residue 18. The late class and the square column are therefore incompatible, while the seed still satisfies \(F(2)=128\).

The inverse-cycle projection, imposing the quadratic non-residue condition before the fixed primes and taking those primes in reverse order, retains the same 19 lifts
\[
1,2,3,4,8,13,17,18,19,20,22,25,26,28,29,30,32,33,36
\]
and then leaves the empty set. The seed lift 0 is absent from those 19 classes.

**Finite certificate, signed roster.** An independent odd-prime sieve below 1200, with exponent period 110880, was run on every admissible row of every signed product from \(-305\) through \(+351\). The emptied products are \(-305\), \(+311\), \(-313\), \(+319\), \(+327\), \(-329\), \(+335\), \(-337\), and \(+343\), including every row of \(-321\) except even \((3,107)\), whose only survivor is \(N\equiv 7\pmod{110880}\). The five surviving rows of \(-345\) and the two surviving rows of \(+351\) are the rows named in the engine note, with the same exponent classes:

| signed row | surviving \(N\bmod 110880\) | late index classes | anchor value |
| --- | --- | --- | --- |
| \((5,-69)\), odd | \(6,27726,55446\) | \(1403,2573\pmod{4096}\) | \(4864=2^8\cdot 19\) |
| \((15,23)\), even | \(7\) | \(15010\pmod{16384}\) | \(-1226=-2\cdot 613\) |
| \((23,15)\), even | \(3,27723,55443\) | \(1374\pmod{16384}\) | \(176=2^4\cdot 11\) |
| \((69,5)\), even | \(6\) | \(12816\pmod{16384}\) | \(-74=-2\cdot 37\) |
| \((69,-5)\), odd | \(6,27726,55446\) | \(1523,2693\pmod{4096}\) | \(4864\) |
| \((13,-27)\), even | \(6\) | \(15474\pmod{16384}\) | \(-734=-2\cdot 367\) |
| \((27,-13)\), even | \(6\) | \(910\pmod{16384}\) | \(-1826=-2\cdot 11\cdot 83\) |

Each late root is disjoint from its anchor. For every surviving exponent and every late root, the odd anchor primes give a complete even or odd column, and the Jacobi identity \((G/w)=(2/w)^N\) fails on every Chinese-remainder class. Positive-index powers of two in \(1\le k\le 8\) are \((15,23)\) at \((2,7)\), \((69,-5)\) at \((1,6)\), and \((13,-27)\) at \((2,6)\). Two further nonnegative solutions, \(F_{23,15}(0)=8\) and \(F_{69,5}(0)=64\), sit outside the positive-index scan \(k\ge 1\) and outside the late root classes. They do not reopen a late branch.

The products \(+295\), \(-297\), and \(+303\) are the only admissible signed products strictly between 289 and 305. Their modular covers were re-executed by the inherited replay, which also reran the Phase 54 roster (272 leaves, 351 sieve stages), the \(+279\) moving cover, and the \(+287\) bridge: 38 fixed-prime stages and an empty anchor-9 join.

**Paper proof.** On a bounded odd-numerator subsequence the Padé index tends to infinity, and \(2Y_n\) tends to the signed product of a fixed admissible row. Every such product of absolute value less than 353 is excluded for large index, and every positive product less than 359 is excluded. An even nearest numerator cancels at least one factor of two and multiplies the reduced error by at least four. The inherited odd-numerator floor \(287/2\) therefore contributes at least \(574\), which lies above both \(353/2\) and \(359/2\). The three floors follow. They are not attainment statements.

## Lambert and literal \(\ln 2\)

**Finite certificate.** An independent unshifted recurrence for
\[
\sum_{1\le d\le N}\frac{d^r}{2^d-1}
\]
was compared with the cofactor \(J=2^{D/2}+1\), where \(D\) is the greatest power of two at most \(N\). For all 511 values \(N=2,\ldots,512\), the only head denominator sharing a prime factor with \(J\) is \(d=D\); the two literal residues match \(-D^r 2^{N\bmod D}/2\) modulo \(J\); the reduced denominator of \(H_3-D^2 H_1\) is coprime to \(J\); doubling both heads cancels the cofactor; doubling only the cubic head leaves a unit cofactor; and the coefficient \(D^2+1\) keeps the full cofactor. All 17 carry samples are singletons. At \(N=512\) the carry is \(1057818\) and the reduced denominator has \(79552\) bits, matching the packet. The tail bound uses \(1/(2^j-1)\le 2^{1-j}\) and the geometric moments 2 and 26. The note’s statement that this identity is not a fixed-multiplier recurrence theorem is accurate.

**Finite certificate.** The paired-log replay inside the log worker returned all six decisions and stdout SHA-256 `9caa676b8d72eef7dbcae3a2ff6a4e8edaa7873216cfa03d51d30b2fbb42de01`.

**Finite certificate.** The literal base-4 Taylor recurrence, omitting only the indices \(3,9,27,81,243\), was rerun for all 256 even indices through 512. Every same-seed residue \(V_i\) is an integer in \([0,E_i)\). Direct summation agrees at \(2,6,18,54,162,486,512\). All 256 restored carry sets are singletons. The seven head corrections are \(0\to 1\) at 14 and 20, \(1\to 2\) at 28, 40, and 420, and \(3\to 0\) at 422 and 424. These are finite truncations. They are not an asymptotic digit-frequency claim. The first ambiguous base-4 widths of the paired Legendre brackets are \(10,25,71,208,619\) at orders \(3,9,27,81,243\). The uniform same-seed congruence for an infinite family of starts remains **Open**.

## Dual-mode replay and syntax

Local CPython is 3.13.13. The Hail receipt records CPython 3.14.4. Windows text mode writes CR LF, so the raw stdout hashes differ from the Linux receipts by one CR per line. After converting CR LF to LF, both modes match the sealed receipts. Within each pair the raw stdout is byte-identical, and stderr is empty.

| profile | flags | exit | stdout bytes | stderr | LF SHA-256 |
| --- | --- | --- | --- | --- | --- |
| euler | `-I -B` | 0 | 1165 | 0 | `49b47a98c1f55825eddfba282b2f4e0e77f946383e435d3088efc7244362eece` |
| euler | `-I -B -O` | 0 | 1165 | 0 | `49b47a98c1f55825eddfba282b2f4e0e77f946383e435d3088efc7244362eece` |
| log | `-I -B` | 0 | 474 | 0 | `40ea755ad95ab5fdc26704eaa436e43c6487fe006ceee4f362a0c805d0662ca0` |
| log | `-I -B -O` | 0 | 474 | 0 | `40ea755ad95ab5fdc26704eaa436e43c6487fe006ceee4f362a0c805d0662ca0` |

The raw byte-identical hashes are `3997293afa301113dfb9a6173b51b2cb87412143356b9dbd1755b4aaa9a3a73e` for Euler and `f2be17e7cf45373fb025a25f2fedec2ccedb83bf706a6a2668cacaec12cb633b` for the log job. The log replay used an LF copy of the pinned checkout because three worktree files have CR LF; their git blobs match the packet. The replay’s source-hash check passed for both profiles.

The three Phase 56 worker files have no `assert`, no true-division node, and no `float` or `complex` literal or name. Their SHA-256 values are

- `scripts/phase56_hail_worker.py`: `235ab03e9f5eda3fd19e60a23da0dd09e7919b5af1e85cd562b1a5d251f3b17c`
- `scripts/phase56_hail_euler.py`: `8d397f8387777f36ce18114c459d45f3c1878412db7e2aad7a9f1f6a205f11c1`
- `scripts/phase56_hail_log.py`: `f214fa2e7c1643a38bc5a727224ef7ee6275903a42d57c642a0ba6d98a60a14a`

Exported packet SHA-256 values, recomputed locally, are `10f8b7297da0a078134c929d0d736966dc60cb7526c7ccea1fbbb6d7c97fefd1` for the Euler results and `d3c69d7840996ef4ba10dd1482fdca602a8de2848617a5d7b9bcc7cf7fc07bf4` for the log results. The catalogue stdout file matches `fe0b9dea0c8521d072fef449365b55ce06ebc6f5f8c947a50b2fb68959146287`. The Hail SQLite snapshots named in the ledger are not in this worktree, so those two snapshot hashes were not recomputed. The packet replays do not read them.

## Findings

**Nit.** The new Phase 56 files meet the zero-float, zero-`assert`, zero-true-division scan. The inherited paired-log replay path does not. `scripts/arithmetic_engine/paired_log.py` contains one true division of exact fractions, `scripts/arithmetic_engine/discovery.py` contains nine, and `scripts/phase43_intrinsic_transfer_sol.py` contains asserts, including two in `linear_legendre` that run during the six historical decisions. The non-optimized and optimized log replays produced the same stdout, so those asserts held and did not change the sealed decisions. The wrapper’s own audit scans the worker and the Phase 56 profile only.

## Evidence labels

The row exclusions, the 511 Lambert controls, the paired-log SHA-256, and the 256 Taylor carry intervals are **Finite certificates**. The Taylor intervals are finite truncation measurements and carry no asymptotic frequency. The passage from the closed roster to the three floors, including the even-numerator factor of four, is a **Paper proof**. Jacobi reciprocity and its supplementary laws are **External input**. Attainment of either floor, and a uniform same-seed law for infinitely many logarithmic starts, are **Open**. Cross-provider AI review is not independent human peer review.
