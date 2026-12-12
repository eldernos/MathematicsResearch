# R1-Hail-Grok: cross-provider review of W1-Hail (Phase 57 Wave I)

**Reviewer:** R1-Hail-Grok (`Grok 4.7`). **Author under review:** W1-Hail (`Sol`).
**Branch:** `research/phase-57-classical-digit-distribution`, source receipt `4b81542ecccd4a93427e3f1e45fbecca6b431c0b`.
**Reviewed:** [engine note](w1-hail-engine-sol.md), [run ledger](search-runs.md), [ternary packet](manifests/p57-ternary-conv-results.json), [logarithm packet](manifests/p57-log2-dyadic-results.json), `scripts/phase57_hail_worker.py`, `scripts/phase57_hail_ternary.py`, and `scripts/phase57_hail_log.py`.

**Scope.** This is a cross-provider AI review. It is not independent human peer review. The replays below recompute the sealed packets. No benchmark status, registry entry, or evidence label was changed. The only file written for this review is this note.

## Verdict: Accept

No Critical, Major, Minor, or Nit findings. Both offline replay modes exit 0 with empty stderr and agree with each other byte for byte. After the Windows CR LF translation is removed, their stdout digests are the sealed receipts. An independent exact-arithmetic census reproduces the ternary arc and pattern scores, the dyadic hit scores, and the BA-260 comparison of 13, 50, 139 with 0, 0, 0. Every measured count stays a finite certificate.

## Dual-mode replay and syntax

Local CPython is 3.13.13. The Hail receipt records CPython 3.14.4. The three source files and both result packets are LF and match the ledger digests. On this host, `print` writes CR LF, so the raw stdout digest differs from the Linux receipt by one CR. Removing that CR leaves the sealed digest. Within each pair the raw stdout is byte-identical, and stderr is empty. `compute-rows` writes through the binary buffer, so those digests match on the raw bytes.

| command | flags | exit | stdout bytes | stderr | LF SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `p57-ternary-conv replay` | `-I -B` | 0 | 215 | 0 | `cbdc40939d152cdcb90069c8e45e4e78d92ed1ca2382b7cfb68da37e4d3bd609` |
| `p57-ternary-conv replay` | `-I -B -O` | 0 | 215 | 0 | `cbdc40939d152cdcb90069c8e45e4e78d92ed1ca2382b7cfb68da37e4d3bd609` |
| `p57-log2-dyadic replay` | `-I -B` | 0 | 214 | 0 | `5c9476991fa8de1ce0f7d4450e143c0755be480311f95f02e7f0a95c87971fd5` |
| `p57-log2-dyadic replay` | `-I -B -O` | 0 | 214 | 0 | `5c9476991fa8de1ce0f7d4450e143c0755be480311f95f02e7f0a95c87971fd5` |

The raw byte-identical hashes are `138e8dfba66b64451d647dbdc0710a699bc24490c12b65f8eb1ddc1b4727d277` for the ternary replay and `9071e6424091484f6fb34d3c33109e961030fa296ab8dbe0a9df295dd7ff8390` for the logarithm replay. Each replay reports `stages_verified` 9 and 8, the worker digest `9abd906f3a3b6205df337d66d43a3548e47f7995d04d1584951fcc8a7ae61d4a`, and the packet digests `99c16d48f8bbea4ba73c6dd7afcc64a8ae729ed933b02a692bcb4fa71d50035a` and `5b8463cd3d5889a19407d6be40a598133ac0d5173ba7c2715541c9a918f3db6e`.

The same two interpreter modes regenerate the canonical row streams. The digests are `9f800059fe22015eec0c5a120b62bbddb34987f5450d3f0729a523025d79efd1` for √5, `34fcc725fba0328ce36fc4989c47648a193884cf6ff7d2ac9f5b17d30ab1fbee` for √2, `2f6cbcbee7cc43d56f5690c501110f43719732464e0d7de969a516dfe689de4a` for \(B_{243}\), and `55562e1c58639ae891c220b71f1eea76f8922df79ab8de1f0d73c3bfaf0330db` for \(B_{2187}\). The preflight, ternary-audit, and logarithm-audit files hash to the three digests printed in the ledger.

The AST audit of the three Hail scripts reports zero `assert` nodes, zero true-division nodes, and zero `float` or `complex` literals, names, and attributes. Their SHA-256 values are

- `scripts/phase57_hail_worker.py`: `9abd906f3a3b6205df337d66d43a3548e47f7995d04d1584951fcc8a7ae61d4a`
- `scripts/phase57_hail_ternary.py`: `a07e980be7e1387a76d84d5b25d2484d27a348d72e9065b8e5b539cb303bba2c`
- `scripts/phase57_hail_log.py`: `2ddd28449f8dc87ac3f2ea2c831ce1c478de8f640ccefe907f91856e2d2e5bbf`

The same three digests are the copies in `~/NormalityRuns/phase57/manifests/` on Hail.

## Hail operational state

The process check at 10:24:34 UTC on 2026-12-08 found no `phase57_hail` or `NormalityRuns/phase57` process. The preflight dashboard, pid 549695, was still the read-only `bwrap` process with `NormalitySearch` mounted read-only. It is the persistent dashboard, and the search-worker count is 0.

Both sealed snapshots were opened with `mode=ro&immutable=1`. Each returned `PRAGMA integrity_check` equal to `ok`, mode `0444`, and the recorded size and SHA-256. The ternary snapshot has 9 committed stages and the logarithm snapshot has 8. Read-only `status` under `-I -B` and under `-I -B -O` returned `{"cursor":9,"total":9}` and `{"cursor":8,"total":8}`. The immutable √2 stream from the ternary snapshot and the immutable \(B_{243}\) stream from the logarithm snapshot reproduce the two digests above. Snapshot modification times remain 10:05:38 UTC and 10:05:34 UTC.

The five production catalogues in `~/NormalitySearch` were read with the same immutable mode. Their `user_version` is 2 and their candidate counts are 14,931, 43,264, 800, 24, and 2,046. Every file under that directory, including the five databases, has modification and status-change time on 2026-12-03, before the 09:56:12 UTC preflight. No `-wal`, `-journal`, or `-shm` sidecar is present. The sealed jobs were left on disk; this review used read-only status and row extraction there, and ran the offline `replay` and `compute-rows` commands from the repository root.

## Ternary convolution and square residues

**Finite certificate, recomputed from the floor definition.** For each root of \(X^2+BX+C\), the worker’s truncation formula returns the integer \(p\) whose norm \(p^2+Bhp+Ch^2\) is negative and whose successor has positive norm, with \(h=3^m\). That sign change is the floor of the positive root, and it holds for every denominator \(3^m\) with \(m\le 2048\). Carries lie in \(\{0,1\}\), balanced trits lie in \(\{-1,0,1\}\), and ordinary trits lie in \(\{0,1,2\}\). Counts below are in the order √5, φ, √2, √8.

On every cut, the direct coefficients \(W_{m+1}\) and \(W_{m+2}\) agree with the worker’s index ranges. With \(n=\lfloor m/2\rfloor\), \(L=3^{m-n}\) and \(V=P_m-LP_n\), every searched cut satisfies \(0\le V<L\) and
\[
P_m^2\equiv 2LP_n V+V^2\pmod{3^m}.
\]
The displayed fractional sum was checked at the named cuts: its fractional part equals \((P_m^2\bmod 3^m)/3^m\).

The zero-next-trit cut counts are 694, 706, 672, 671, summing to 2,743. The root-specific arc hits on those cuts are 173, 169, 200, 31, summing to 573, and each is followed by a 1. The even cuts among them whose trit at \(m\) is 2 number 23, 30, 25, 2. The shared \([1/20,9/20]\) hits at next trit 0 are 173, 196, 288, 246, and at next trit 2 they are 189, 366, 259, 254. The shape \(m=2i-2\), \(a_i=2\), \(W_{m+1}=0\), \(W_{m+2}=4\) occurs once, on √2 at next trit 1, and occurs zero times at next trit 0.

The √5 cut \(m=12\) has residue \(51280/531441\) and trits `01`. That residue lies in \([1/20,9/20]\). The √5 cut \(m=8\) has residue \(19/81\) and trits `21`. The φ cut \(m=10\) has residue \(20890/59049\) and trits `02`; the residue lies in the shared arc and outside \([52/100,73/100]\). The √8 cut \(m=4\) has residue \(34/81\) and trits `00`; the residue lies in the shared arc and outside \([1/100,11/100]\). The √2 cut \(m=4\) has trits `11`, index \(i=3\) with trit 2, coefficients \((W_5,W_6)=(0,4)\), and exact residue \(4/9\), so the later-column contribution is 0.

The identity \(4/9+1/180=9/20\) places the closed diagonal interval inside \([1/20,9/20]\). The sparse word with 2s at \(28\cdot 2^k\) uses the seven positions 28, 56, 112, 224, 448, 896, and 1792. At each of those seven `20` cuts the residue is strictly below \(1/100\). The single-trit word at \(m=54\), \(i=28\) has coefficients \((0,4)\), later contribution 0, residue \(4/9\), and actual trits `02`.

High and low flag counts, using the squared Phase 56 thresholds \((2R)^2\ge(2h+1)^2 D\) and \((6R)^2\le(4h-3)^2 D\), are (686, 220), (665, 216), (679, 243), (692, 236). Every flag meets the stated endpoint. Complete four-position windows have zero missed high flags on a genuine one. The differences between the number of ones and the number of high flags are 2, 2, 3, 0. Window counts are 1,351, 1,352, 1,371, 1,373.

The packet replay recomputes every tree summary. All 48 depth-16 terminals have a positive survivor count. At anchor 128 the no-cap, cap-2, and cap-4 survivor counts are 1,778, 22, 892 for √5; 8,085, 647, 4,893 for φ; 3,856, 172, 2,360 for √2; and 1,348, 90, 526 for √8. In the summary object, `columns` describes the five-entry level rows in the stream, while each `final` triple is the anchor, the run cap, and the depth-16 survivor count. The prose uses that reading.

## Dyadic coordinate and the BA-260 windows

**Finite certificate, recomputed from the series.** Let \(H_i=\sum_{1\le k\le i}2^{i-k}/k\) and let \(G_i\) keep the terms \(k=3,9,27,\ldots\). Then \(Y_i=H_i-G_i\) and \(V_i\) is \(E_i Y_i\) reduced modulo \(E_i\), where \(E_i\) is the least common multiple of \(1,\ldots,i\). This \((E_i,V_i,G_i)\) agrees with the worker’s integer recurrence at every index through the lookahead horizon. The fourth label is \([\lfloor 3G_{i+2}\rfloor]_4\). The active-term sum satisfies the worker’s CRT identity \((j+z)\bmod T\) on every even row, and every single-term row \(i\equiv 2\pmod 4\) satisfies \(j=[T/2-z]_T\).

The eight packets contain 3,280 even rows. Raw and restored hits are 846 and 845. The single-term subset has 770 rows, with raw and restored hits 206 and 205. The sufficient gate
\[
b_n T\le 4j,\qquad 4(j+1)(i+1)+4T\le(b_n+1)T(i+1)
\]
certifies 843 rows overall and 204 single-term rows, and on every certified row the raw digit, the restored digit, and \(b_n\) agree. The ten rows whose unreduced restored cell differs from the raw digit, in the order \((i, \mathrm{single}, b_n, \mathrm{raw}, \mathrm{cell}, \mathrm{steps})\), are (14, 1, 2, 0, 1, 1), (20, 0, 2, 0, 1, 1), (28, 0, 3, 1, 2, 1), (40, 0, 3, 1, 2, 1), (420, 0, 2, 1, 2, 6), (422, 1, 3, 3, 4, 4), (424, 0, 2, 3, 4, 2), (1122, 0, 0, 1, 2, 1), (1536, 0, 2, 0, 1, 1), and (5168, 0, 0, 0, 1, 1). The hit changes are the gain at \(i=420\), the loss at \(i=422\), and the loss at \(i=5168\). On \(B_{2187}\) the raw and restored counts are 559 and 558. The single-term quartile rows, indexed by \(\lfloor 4z/T\rfloor\), are (26, 40, 33, 32), (31, 26, 30, 33), (25, 33, 33, 33), (42, 30, 35, 31).

The deep-packet scores match the note: single-term rows 57/243, 170/729, 513/2187; single-term raw/restored hits 14/13, 43/43, 139/139; all-row raw/restored hits 56/56, 192/192, 559/558; gate scores 55, 192, 558, of which 13, 43, 139 are single-term. The packet replay also recomputes the reported \(2^{-40}\) clearance intervals.

A direct artanh bracket for \(2^{6752}\ln 2\) has width 1 and lies inside the worker’s series bracket. On that bracket the three BA-260 translates are unique. Their windows are \(i=244,\ldots,366\), \(730,\ldots,1094\), and \(2188,\ldots,3282\), with 62, 183, and 548 even rows and 20, 54, and 135 fresh primes. Literal raw and restored hits on those rows are 13 and 13, 50 and 50, 139 and 139. The translated raw and restored hits are 0 and 0 on each window. The recorded clearance inequality \(20q\cdot 4^w<2Q\) holds for each complement \(Q\).

**Checked arithmetic.** The positive even congruences \(i\equiv d\pmod{2^{d+1}}\) have density sum \(1/6\). The union bound therefore keeps density at least \(1/4-1/6=1/12\) in the class \(i\equiv 2\pmod 4\), or \(1/6\) among even shifts. Restricting to \(d\equiv 2\pmod 4\) replaces the sum by \(8/15\), and the retained densities are \(7/60\) and \(7/30\). The finite ratio \(770/3280=77/328\) is greater than \(1/6\). A proportion \(\gamma\) of a complete packet has limiting prefix density \(2\gamma/3\), and the existing factor \(3/16\) gives the stated gap \(\gamma/8\).

## Evidence labels

The cut censuses, flag counts, tree survivor counts, dyadic hit counts, gate counts, correction list, and BA-260 window counts are **Finite certificates**. They are measurements at the stated bounds \(4\le m\le 2048\) and \(2\le i\le 6560\). The inclusion of the diagonal interval in the √5 arc, the active-term criterion, and the union-bound densities are **Paper proof**. The statements that an unbounded genuine family would give infinitely many ordinary hits, and that a positive proportion \(\gamma\) on infinitely many complete packets would give \(D^-(\ln 2;4)\le 1-\gamma/8\), remain targets. The engine note marks those targets **Open**. The ledger’s seal decision is the finite bound that was run. Cross-provider AI review is not independent human peer review.
