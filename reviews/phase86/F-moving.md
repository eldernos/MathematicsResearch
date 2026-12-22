# Phase 86 · F · Independent recheck of the moving threshold

*Independent recheck of [`notes/phase86/Logarithm/Moving.md`](../../notes/phase86/Logarithm/Moving.md) at `9410781d62e8287ad4dc0be44061f2bbfaf79ae4`, tree `6285c89fce567c903c16ad9b1cd6951fb50123c9`. The same commit revises [`Literal.md`](../../notes/phase86/Logarithm/Literal.md) against [F-literal R1–R5](F-literal.md). **Cross-model review is not independent human peer review.** Finite checks establish their stated finite facts only. No benchmark status changes.*

[Dispatch §F](../../docs/phase86-dispatch.md#f--direct-attack-on-unchanged-ln-2) · [Moving note](../../notes/phase86/Logarithm/Moving.md) · [Literal note](../../notes/phase86/Logarithm/Literal.md) · [F-literal](F-literal.md) · [Package note](../../notes/phase86/Logarithm/README.md) · [LS-46](../../docs/results.md#ls-46) · [GF-545](../../docs/results.md#gf-545)

## 0. Verdict

**ACCEPT WITH REVISIONS.**

The moving-threshold argument reconstructs on the unchanged number \(a=\ln 2\). The finite levels \(c_r\) are exactly the binary values of Akiyama–Kaneko’s discrete spectrum, and their limit \(\theta\) is the Dubickas threshold. A quiet interval at depth \(r\) cannot outlast a factor \(36^{r+1}\) times its start, with the onset independent of \(r\). Choosing \(r\) so that \(\theta-c_r\) is smaller than \(N^{-A}\) or \(2^{-N^\delta}\) then gives the advertised simultaneous visits, including the two literal heads. The count is \(\Omega(\log N/\log\log N)\), hence compatible with density zero. The note correctly declines positive density, visits at or above \(\theta\), LS-46, and ternary recurrence.

No failed implication was found. Four writeup repairs remain: the primary Dubickas locator, the length-one run, containment of the counting windows, and the unfinished Literal inversion requested as F-literal R3. The package README still describes only the fixed thresholds.

| # | Claim | Label | Verdict | First failed step | Repair |
| --- | --- | --- | --- | --- | --- |
| 1 | Product formula for \(c_r\), gap \(0<\theta-c_r<2^{-2s}\), identification with the classical spectrum | Paper proof | ACCEPT WITH REVISIONS | Dubickas is named, but the only locator is Akiyama–Kaneko | R1 |
| 2 | Inverse coordinates, denominator \(Q=2^{v+1}(2^{2u}-1)\), all-denominator estimate | Paper proof | ACCEPT | none in the mathematics | none |
| 3 | Waiting bound \(t+1\le 36^{r+1}(p+4)\) uniform in growing depth | Paper proof | ACCEPT WITH REVISIONS | the chain \(v+um<6v+13u+6\) is written as a consequence of \(Q^{-6}\) even for \(m=1\) | R2 |
| 4 | Polynomial count \(\Omega(\log N/\log\log N)\) and exponential visit below \(N\) | Paper proof | ACCEPT WITH REVISIONS | “intervals fit” does not say that a counted window ends by \(N\) | R3 |
| 5 | Simultaneous triple, both multipliers, both literal heads | Paper proof | ACCEPT | none | none |
| 6 | Stronger visits than any fixed \(c_r\); no positive density asserted | Paper proof / scope | ACCEPT | none; density zero is not proved | none |
| 7 | Literal.md repairs R1, R2, R4, R5 | Writeup | ACCEPT | none | none |
| 8 | Literal.md repair R3, inversion and absorption of \(D_r\) | Writeup | ACCEPT WITH REVISIONS | the depth induction and the large-start absorption are still unwritten | R4 |
| 9 | Finite checker replay | Finite certificate | ACCEPT | none | none |
| 10 | LS-46, positive frequency, ternary ones, visit at \(\theta\), benchmark change | Open / scope | ACCEPT | none | none |

**Progress.** Award a scoped original-constant theorem: simultaneous visits of \(\ln 2\) within \(N^{-A}\) or \(2^{-N^\delta}\) of the Dubickas threshold, with the same tests on both initialized heads. Do not award positive density, a visit at the exact threshold, LS-46, discrepancy below 1, ternary recurrence, or any change to BC-09.

## 1. Pins

- Reviewed commit: `9410781d62e8287ad4dc0be44061f2bbfaf79ae4`, tree `6285c89fce567c903c16ad9b1cd6951fb50123c9`.
- Parent: `e18137d96adcf67073b5b7d64738c7bdf820b76a`. The F-literal review commit `08368a70eed163d8e8a9f23578dce6c983c3d67d` is an ancestor.
- Directory tree `notes/phase86/Logarithm`: `8087de1c4edec564619d113dc801e1d2ce471624`.
- LF blob SHA-256: `Moving.md` `24bb867a3f87fad087383743f8177c7b663a2c63a441739743ee0cde12e9de96`, `Literal.md` `dbf6832093c658c4b166f12be7e0ab85db37d95c840d18adf579ec46ace8c86d`, `check_moving.py` `d1f4d6b4dd89d7709c072615f7fa34140fc1b03d18ca76a5cbc31df1799e378e`, `expected_moving.txt` `39443c1c8fd16e151654eb05b3402d702109898b80099f56c1b74bfc64caa3e1`, `checker.py` `4ddc0c66791274c99cf833c0173b255cfad3d9e33ee3f75dd4f05d6752654773`, `expected_output.txt` `959d1adc7a099b401e835aacc474704b26eaedb496f2c71656435a6a84e30c37`. The last two match the F-literal replay. The Windows working tree stores the same files with CRLF; the replay used the LF blobs.

F1 and F2 in the package README were not re-proved. This recheck reads them only where Literal.md cites the frozen cuts and tail bounds.

## 2. Thresholds against Dubickas and Akiyama–Kaneko

Write \(s=2^r\), \(x=2^{-s}\) and \(P_r=\prod_{i<r}(1-2^{-2^i})\). The note’s formula

\[
c_r=\frac12-\frac{P_r}{4(1+x)}
\]

agrees with \(h_2(r)/2\) for every \(r\le 7\) by exact rational arithmetic, including \(c_2=7/17\), \(c_3=106/257\) and \(c_4=27031/65537\). The same values are \(\frac12 E^{(r)}(1/2)\), where

\[
E^{(k)}(X)=\frac{1+X^{2^k}-(1-X)\prod_{m=0}^{k-1}(1-X^{2^m})}{2X(1+X^{2^k})}
\]

is the finite spectrum function of Akiyama–Kaneko. Direct substitution of \(X=1/2\) recovers \(c_r\).

The limiting threshold is

\[
\theta=\frac12-\frac14\prod_{i=0}^\infty(1-2^{-2^i}).
\]

Dubickas’s function is \(E(X)=\bigl(1-(1-X)\prod_{n\ge0}(1-X^{2^n})\bigr)/(2X)\), and the integer-base constant is \(a^{-1}E(a^{-1})\). For \(a=2\) this is exactly \(\theta\). Numerically \(\theta=0.41245403364010759\ldots\) and \(3\theta-1=0.23736210092032279\ldots\), both strictly above the middle-third thresholds.

The gap estimate reconstructs. The Mahler product \(\Psi(x)=\prod_{j\ge0}(1-x^{2^j})\) is at most \(1-x\), so \(\theta-c_r>0\). The elementary comparison \(\Psi(x)\ge 1-x-x^2/(1-x^2)\) gives

\[
\frac1{1+x}-\Psi(x)\le\frac{x^2}{1+x}+\frac{x^2}{1-x^2}.
\]

For \(0<x\le 1/2\) the right-hand side is at most \(7x^2/3\), hence \(\theta-c_r\le(7/12)2^{-2s}<2^{-2s}\). The same bound held for \(r\le 6\) at 80 decimal places.

**Primary sources.** The Elsevier PDF of Dubickas, *J. Number Theory* 117 (2006), 222–239, DOI `10.1016/j.jnt.2005.07.004`, was not retrieved: the publisher landing page returned only the abstract. That abstract states that the constants are best possible for irrational \(\xi\) when \(q=1\). The integer-base clause used here was checked in two published quotations of the same paper: Akiyama–Kaneko, arXiv:1911.06170v6, p. 3, which records \(\limsup\| \xi a^n\|\ge\eta_0=a^{-1}E(a^{-1})\) and attributes it to Dubickas [10]; and Kaneko, *RIMS Kôkyûroku Bessatsu* B34 (2012), pp. 132–133, formula (3.2), \(D(\xi,p/q)\ge p^{-1}E_1(q/p)\), citing the same JNT paper. For \(p=2\), \(q=1\) this is \(\theta\).

Akiyama–Kaneko, arXiv:1911.06170v6, equation (1.1), is on PDF page 3. Theorem 3.1 is on PDF page 9 and identifies the discrete spectrum below \(\eta_0\) with the values \(a^{-1}E^{(k)}(a^{-1})\). The journal version is *Adv. Math.* 380 (2021), 107547; its pagination is not the cited arXiv pagination. The note’s statement that a qualitative limsup does not count visits before a cutoff is the correct increment. No priority claim is made.

## 3. Inverse coordinates and the uniform waiting bound

The inverse of Literal’s map \(z=1/2+(1/2-w)/d_B\) is

\[
w=\frac B{B+1}-\frac{B-1}{B+1}z,
\]

as printed. Its Lipschitz constant is \((B-1)/(B+1)<1\). If the input denominator is \(Q'\), the output denominator divides \((B+1)Q'\). Unfolding a depth-\(i\) centre \(0\) or \(2^u/(2^u+1)\) therefore produces an \(x\)-coordinate whose denominator divides \(\prod_{j=0}^i(2^{2^j}+1)=2^{2u}-1\). The distance fold contributes one further factor 2, and the shift to index \(v\) contributes \(2^v\). The resulting denominator

\[
Q=2^{v+1}(2^{2u}-1)
\]

was checked exactly for \(0\le i\le 7\): every unfolded centre was integral after multiplication by \(2^{2u}-1\). No reduction of \(P/Q\) is required.

A sampled run of length \(m\ge 2\) places the first sample within \(2^{-u(m-1)}\) of the branch centre. After unfolding and the fold, the note’s bound \(\lvert a-P/Q\rvert\le 2^{-v-u(m-1)}\) is conservative: the fold halves the error, and each inverse contracts. Literal §1 supplies \(\lvert a-P/Q\rvert>Q^{-6}\) for every large denominator. Since \(Q\ge 2^p\) throughout a quiet interval starting at \(p\), one onset works for every depth. Then \(Q<2^{v+2u+1}\) yields

\[
v+um<6v+13u+6\le 6v+19u
\]

for \(u\ge 1\). Two charges at depth \(i\) send \(v\) to at most \(36v+133\cdot 2^i\). Iteration and padding give

\[
t+1\le 36^{r+1}\Biggl(p+\frac{133}{36}\sum_{i=0}^r\Bigl(\frac2{36}\Bigr)^i\Biggr)<36^{r+1}(p+4),
\]

because the infinite geometric sum is \(133/34<4\).

The written chain is incomplete for a run of length \(m=1\). Then the expansion bound is \(1\), so the Diophantine comparison is unavailable. The desired inequality \(v+u<6v+19u\) is nevertheless immediate. Empty runs likewise need their own indexing sentence. Neither gap changes the waiting factor.

The onset is independent of \(r\) precisely because the estimate is uniform in the denominator. A fixed finite set of allowed primes would not cover the depths \(2^{2u}-1\) that appear when \(r\) grows. The control that a rational orbit can meet \(c_r\) exactly is the same \(3/17\) cycle already recorded in Literal.md; the quiet inequality must stay strict.

A high-precision scan of \(\ln 2\) through index 2500 found no quiet stretch violating \(t+1\le 36^{r+1}(p+4)\) for \(0\le r\le 5\). That table is a finite measurement, not a proof of the waiting bound.

## 4. Depth choice, simultaneous heads, and density

For fixed \(A>0\), the least power of two \(s\ge 1+A\log_2 N\) satisfies \(2s\ge 2+2A\log_2 N\), hence \(2^{-2s}\le N^{-2A}/4\le N^{-A}/4\). The printed comparison is therefore true, though a smaller admissible \(s\) would also work. Then \(r=\log_2 s=O(\log\log N)\) and \(R=36^{r+1}\) is bounded by a power of \(\log N\). With \(p_0\ge 4\) above the common onset, each window \([p_j,3Rp_j)\) contains a hit because \(3p_j>p_j+4\). If those windows are required to end by \(N\), their number is exactly \(\lfloor\log(N/p_0)/\log(3R)\rfloor\). The note says only that the intervals fit. A hit guaranteed inside a window that starts below \(N\) and ends after \(N\) need not be a hit below \(N\). The count order is unchanged after the windows are required to lie in \([0,N)\).

For \(0<\delta<\log_{36}2\), the choice \(s\ge 1+N^\delta\) gives \(R=O(N^{\delta\log_2 36})=o(N)\), so the first window sits below \(N\). The threshold \(\log_{36}2\) is exactly the condition \(\delta\log_2 36<1\).

On \([c_r,1/2]\) one has \(c_r>1/3\) for \(r\ge 1\), and \(\|3\cdot 2^n a\|=3y_n-1\). A visit with \(y_n\ge\theta-\varepsilon\) therefore yields \(\|3\cdot 2^n a\|\ge 3\theta-1-3\varepsilon\). For the LS-46 heads at \(N=M=3^j\), Literal §2 bounds the scaled error by \(3(2/3)^N/R_{\mathrm{cut}}\). That quantity is \(O\bigl((2/3)^N\bigr)\). Since \(\log_2(3/2)>0.58> \log_{36}2\), the error is smaller than half of either advertised tolerance for large \(N\). The extra slack \(\theta-c_r\le N^{-A}/4\) then leaves the stated margins on both heads and both multipliers. The same comparison holds with \(2^{-N^\delta}\).

The lower count \(\Omega(\log N/\log\log N)\) is \(o(N)\). The argument therefore supplies no positive density. It also supplies no visit with \(\|2^n a\|\ge\theta\): every constructed visit is at a finite level \(c_r<\theta\). Dubickas already gives \(\limsup\|2^n a\|\ge\theta\), which is a different statement. Ternary recurrence is untouched.

The same waiting proof applies to any real number with the uniform bound \(\lvert x-P/Q\rvert>Q^{-6}\) for large \(Q\). Marcovecchio, *Acta Arith.* 139 (2009), Theorem 1.1, \(\mu(\ln 2)<3.57455391\), would replace the exponent 6 by a smaller number and shrink 36. The note’s use of 6 is valid and unconditional. Input S is not used.

## 5. Literal.md against F-literal R1–R5

| Repair | Status at this pin |
| --- | --- |
| R1 · Evidence labels | Landed. The strong count and proportional-window sentences are marked **Paper proof using External input S**, with Krisman, Hexagon `2612.00426v1`, Theorem 1.2, page 2, named as unrefereed. |
| R2 · Threshold induction | Landed. The comparison \(h_b(1)>h_b(0)\), the replacement bound \(1-1/(b(b+1))\), the inequality \(1/(b+1)<\ell<1/2\), and an empty initial left run are present. |
| R3 · Approximation inversion | Partial. The inverse map, \(C_r=1\) and \(D=2\prod_{j=0}^r(2^{2^j}+1)\) are now written. The depth induction from the two fixed points, and the sentence that \(D_r\) is absorbed by taking the start large, are still missing. |
| R4 · Head transfer | Landed. The gap \(c_4-c_3=45/16843009\) is exact, the factor 3 is stated, and GF-545 is cited. |
| R5 · Comparison sentence | Landed. Marcovecchio, GF-72 and the surviving CC-05 wait are recorded. |

R3 remains a registration obstacle for the fixed-depth Literal theorem. Moving.md rewrites the inversion with a depth-dependent \(Q\), so the moving-threshold proof does not inherit that writeup gap. The package README still advertises only the fixed thresholds \(106/257\) and \(61/257\).

## 6. Hail replay

The LF blobs of `check_moving.py`, `expected_moving.txt`, `checker.py` and `expected_output.txt` were copied to a private temporary directory on Hail (Linux 7.0.0-43, Python 3.14.4). The directory was removed afterwards. `git archive` was not used. A first copy of the Windows working-tree files carried CRLF and failed `cmp` at the first newline; that attempt is discarded. The LF replay is the one reported here.

```sh
python3 -I -B check_moving.py | cmp - expected_moving.txt      # match
python3 -I -B -O check_moving.py | cmp - expected_moving.txt   # match
python3 -I -B checker.py | cmp - expected_output.txt           # match
python3 -I -B -O checker.py | cmp - expected_output.txt        # match
```

All four exits were 0. SHA-256 of both moving outputs: `39443c1c8fd16e151654eb05b3402d702109898b80099f56c1b74bfc64caa3e1`. SHA-256 of both checker outputs: `959d1adc7a099b401e835aacc474704b26eaedb496f2c71656435a6a84e30c37`. Neither source contains `assert`, so `-O` drops no test. The moving fixture records the pairs \((7/17,4/17)\), \((106/257,61/257)\) and \((27031/65537,15556/65537)\), together with 88 product comparisons, 10 denominator levels and 3 boundary cycles. The checker fixture is unchanged from the F-literal replay, including literal counts \((57,65)\) with 16 certified \(106/257\) head hits at \(M=81\), and \((180,187)\) with 41 such hits at \(M=243\).

`check_moving.py` tests the product identity, the denominator product, the geometric remainder and three rational boundary cycles. It does not invert a quiet run of \(\ln 2\), test the waiting bound, or certify a head visit at a moving threshold. Those remain paper steps. An independent exact recomputation recovered \(c_r=\frac12 E^{(r)}(1/2)\) for \(r\le 7\) and the gap \(c_4-c_3=45/16843009\).

## 7. Exact repairs

**R1 · Primary locator.** After naming the Dubickas threshold, cite Dubickas, *J. Number Theory* 117 (2006), 222–239, as the limsup source. Keep Akiyama–Kaneko for equation (1.1) and Theorem 3.1, and state that the cited pages are the arXiv v6 PDF. If the journal version is used, replace those page numbers.

**R2 · Length-one runs.** Separate the cases \(m=1\) and \(m\ge 2\). For \(m=1\), record \(v+u<6v+19u\) without the \(Q^{-6}\) comparison. Write the empty-run convention: an empty run does not advance the sample index, and the same upper bound remains valid.

**R3 · Counting windows.** Require \(3R p_j\le N\) before counting a hit in \([p_j,3Rp_j)\). Then the displayed floor is a lower bound for the number of hits below \(N\).

**R4 · Literal inversion.** Finish F-literal R3: write the depth induction from the left and right fixed points, and state that the fixed \(D_r\) is absorbed by taking the start large, for both \(\nu=6\) and S.

## 8. Remaining open steps

1. Apply R1–R4. Registration, if the coordinator proceeds, should be a scoped original-constant visit theorem with the S-dependent Literal clauses still marked, and with BC-09 limited to a `registry_ids` pointer. No status change.
2. LS-46 remains open. The moving count is still \(o(M)\).
3. Positive lower binary frequency of \(\ln 2\), and \(D^+(\ln 2;2)<1\), remain open. The new visits are compatible with a vanishing proportion.
4. Infinitely many ternary digits 1 of \(\ln 2\) remain open.
5. A visit at the exact threshold \(\theta\), a positive-density block estimate, and a Lean formalization of the tent return are untouched.
6. The package README has not been updated to the moving threshold.
7. This recheck did not re-prove F1 or F2.

No claim of normality, nonnormality, strict upper discrepancy, or benchmark change follows from the accepted fragment.
