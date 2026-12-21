# Phase 82 · Wave 3 · Package E recheck 1

**REVISE.** The eventual binary half-prefix contraction and the conditional normality argument survive. The proof of Theorem 1.3(3) still prints a false equality in a case it actually uses. The repair log also makes a false threshold claim. Both have local fixes. All five finite checks pass.

I confirmed HEAD `d383cf6155fe4238e89f423fa6c94f5474af064b` and tree `3f758cd4857cbd0f5da3773376c59f2ecdb264e9` with clean status before editing. This is an independent agent recheck of the [Wave 2 findings](E-review.md) against the [repaired note](../../notes/phase82/Primes/README.md) and [checker](../../notes/phase82/Primes/check_prime_entropy_correlations.py). Cross-model review is not independent human peer review. Finite checks prove finite facts only.

## Required corrections

1. **Note L211, small B.** With $B=2^{k/3}\xi^{-1/6}/10$, the correct relation is

   $$ (10B)^{-1/4}=2^{-k/12}\xi^{1/24}<2^{-k/24}\xi^{1/24}. $$

   At $k=12,\xi=1$ we have $B=1.6<2$. The note equates $1/\sqrt 2$ with $1/2$. Replace the equality in the note by $>$ in its printed order. The lower bound by $20^{-1/4}$ follows, which suffices for (1.12). No change to (1.13) is needed.
2. **L124 and L542.** The repair log explicitly claims $\tau_k^{(0)}>1$ throughout $k\ge12$, but $\tau_{12}^{(0)}=64/72=8/9$. Use $k\ge13$ for that observation in both places. At 13 and 14 the numerator is 128 and exceeds both denominators. Every two steps the numerator doubles while the denominator grows by a factor below two. The abundance argument uses no such restriction.

## Disposition by finding

| Finding | Result | Recheck |
| --- | --- | --- |
| E82-1, Lemma 1.1 | PASS | The preceding draw count defines both ends for an empty pool, with $D=1=2^{km}$. Strict size comparison is restricted to nonempty pools and singleton modulus is one. Independence gives the past-conditioned law and measurability gives the tower step. Reduction modulo each odd prime leaves one nonzero term. A period forces every atom to rotate to one, hence is divisible by $D$. This applies to the kernel. Collisions only increase the Parseval floor. |
| E82-2, Proposition 1.2 | REVISE threshold only | The squared test is $65{,}836{,}996>49{,}840{,}128$. Grouping the two edge terms works. [Montgomery and Vaughan, The large sieve (1973), Theorem 2, p. 121, (1.10)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3) applies at modulus and residue one, $x=uy-1>0$, $y\ge4$. The interval includes precisely the pool integers. Splitting the mean at $y/(6k)$ gives the stated fraction above $1/35$. See correction 2. |
| E82-2, Theorem 1.3(1–2) | PASS | Last-pair averaging is exact for two primes. For nonzero $h$ the open circle arc counts images with multiplicity, with kernel value $M$ at its center. The two costs are at most $m/4$ each. An arbitrary direction works at zero mean. Endpoints join the outside half, giving gap at least $1/(4M^2)$. |
| E82-2, Theorem 1.3(3) | REVISE | See correction 1. For $B\ge2$, $B/2<H_*\le Y/10$ fits both differences. The terminal increment is included. The increasing imaginary part gives last minus first in the variation. The corrected $2/H_*\le\sqrt2/\sqrt{H_*}$ covers 2 and 3, with $5\sqrt{40}<32$ and $32+230k<900k$. |
| E82-2, Theorem 1.3(4), Remark 1.4 and §5 | PASS | At 1024 the two comparisons reduce to $61k<2^{255}$ and $3600\cdot61^{1/24}k^{37/24}<2^{28.25}<2^{32}$. Both exponential margins increase thereafter. Conjugation covers negative modes. The bound approaches one. At $H_k$ the smoothing allowance is strictly below $\sqrt{2/H_k}$. The unsupported derivative and VMVT horizons and improved gaps are gone. Extensions remain Open. |
| E82-3, Proposition 2.1 | PASS | The admissible branch sums to $4103/3360$. Adding the open tail to $743/3360$ places each completion in $I\cap K_{1/2}$. Doubling lands in the gap $(1/4,91/96)$. Escape removes the invariant-set argument only. |
| E82-3, Theorem 2.2(1) | PASS | The minimum dilation on later draws is $2^k$ at draw two, shift zero and unit frequency. For fixed width $L$, arc enlargement and complements cost at most $2^{1-L}+LB(N+L)/N$ uniformly. Taking $N$ first preserves both discrepancy limits. |
| E82-3, controls | PASS with notation note | A1 retains the orbit defect. A2 draws only at nonempty starts, sets early second offsets to zero and requires modulus above the band for full coverage. The geometric sum vanishes conditionally. The buffer is vacuous at 4 and 5. Fixed offsets permit the conditional word count, while discarded starts and unfinished slots cost sublinear length. The dimension conclusion concerns the decoupled law only. Neither coupled strict dimension nor balance is excluded. B retains the midpoint versus complete-class distinction. |
| E82-4, Theorem 2.3(1) | PASS | Summing $(\log h)/h$ gives squared logarithmic growth. The complement uses the constant branch when $1-\lambda=1/2=2\delta$. The bound is uniform before the arc supremum. Under the stated mode threshold at 8 it gives $D^+<1/2$ directly. |
| E82-4, Theorem 2.3(2–3) | PASS | Aligned starts form a subset and $M\le qL$. In (2.13) each fixed positive mode has limiting weight $2/(\pi h)>0$ while the bound vanishes with $L$. Tail elimination and Weyl give normality. In (2.16) Cauchy–Schwarz precedes expansion and expectation precedes absolute values, with diagonal $WN$ and lag multiplicity $W-d$. Removing the early and crossing starts leaves the previous class available for the coprime product estimate. The summable subsequence argument remains conditional on UDG. Unconditional strict dimension remains Open. |
| E82-5, (3.1–3.5) | PASS | The active remainder runs from the preceding class end through $N-1$. Full-shuffle PNT decay is for fixed frequency and shift. Half-prefix freezing concerns the first slot of the first nonempty pool when $\lvert h\rvert2^{r-s_k}\to0$. The endpoint estimate is vacuous. Later slots and cancellation across indices remain possible. |
| E82-5, (3.6) | PASS | Each omitted odd prime survives reduction, starting with 3. The exact denominator excludes exact deletion only. The lag-one circle distance at 42 is strictly between $1/1000$ and $11/10000$. No asymptotic approximation conclusion remains. |
| Check 1 | PASS | 17 classes, 765 pools from classes 3–18. The theorem threshold is now tested separately from half the empirical mean. Output limits the stronger class test to tested values. |
| Check 2, transitions and norms | PASS | All 1,062 selected nonsingleton permutations at four offsets give 4,248 exact transitions. Both upper endpoints are compared to the quadratic lower endpoint in all 83 cases. Norm upper versus pair lower passes 53 times. The other 30 use exact swap congruence. Interval overlap is supplemental. The 24 distinct reduced atoms at (7,4) give period 27,433,619 and collision mass 1/24. |
| Check 2, components | PASS | The three caps $512/9,256/5,4096/75$ are strictly below lengths 57, 119, 117. The loop checks the terminal increment and bounds the sum from above. These are standalone component cases, outside the proof's chosen shift window. The separate kernel grid covers 19 interior nodes of 160. |
| Check 3 | PASS | 43 reversed-order expansions, 560 buffered primes, subgroup multiplicities plus zero containment, and 1,792 strings for the three specified length pairs. The rounded-down radius is used consistently with its own tail cost. Both polynomial inequalities use separated endpoints on 60 nodes for each of 4, 8 and 16 for the half arc. |
| Check 4 | PASS | Modulus follows averaging all five shifts and 120, 12 and 1 orders with natural incoming history. Class 10 and 184 shifts remain finite diagnostics. The lag uses the previous slot length for all 57 denominators, including the witness at 42. |
| Check 5 | PASS | No asserts, float literals, float calls, true division operators or CR bytes. Integer and rational arithmetic and explicit failure checks remain active under optimization. |

## Minor notes

- L211 uses strict interior bounds for every integration point. The two extreme corners can attain $X$ and $X+Y$. Use closed bounds there. The factor $1-2^{-k}<1$ still gives the strict upper estimate in L213.
- L302–307 describe the assignments in prose but (2.6) names the reset offset with superscript half and the concatenation uses ctrl. Explicitly identify the indexed ctrl offset with the start draw at $q=1$ and with (2.6) for $k\ge4,q\ge2$. Define the ctrl history as earlier permutations and start draws. The intended independence is clear.

## Hail receipt

On 2026-12-21 UTC I streamed the five committed LF blobs with `git archive HEAD:notes/phase82/Primes` over `ssh -o BatchMode=yes hail` into private `mktemp -d` directory `/tmp/E82.xsiYayEO` (umask 077). Linux 7.0.0-43-generic, Python 3.14.4. Archive extraction warned of timestamps about five seconds ahead. Both checker stderr files were empty.

| Command | Exit | stderr bytes | stdout bytes | cmp against expected_output.txt |
| --- | ---: | ---: | ---: | ---: |
| `python3 -I -B check_prime_entropy_correlations.py` | 0 | 0 | 1894 | 0 |
| `python3 -I -B -O check_prime_entropy_correlations.py` | 0 | 0 | 1894 | 0 |

Both outputs and the reference had SHA-256 `55c9a3470e94725593c609a8308db4201d4399218d2d462eb37ee09009b75b73`. All five archived hashes reverified after replay and all five files had zero CR bytes. The exit trap removed only the private directory and verified its absence with `test ! -e`. SSH exited 0.
