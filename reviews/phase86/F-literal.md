# Phase 86 · F · Challenge of the literal orbit note

*Independent challenge of [`notes/phase86/Logarithm/Literal.md`](../../notes/phase86/Logarithm/Literal.md) at `87efe44589c80641b1c4c78ce5b740bf2dc124bf`. The directory tree `0539cb6486800ed474bd54c6005b5761b247096b` is identical at `f382eead6fd8dce7096cdd0c651ede368664f487`. The two commits have distinct histories and distinct full trees; only the logarithm notes agree. **Cross-model review is not independent human peer review.** Finite checks establish their stated finite facts only. No benchmark status changes.*

[Dispatch §F](../../docs/phase86-dispatch.md#f--direct-attack-on-unchanged-ln-2) · [Literal note](../../notes/phase86/Logarithm/Literal.md) · [Package note](../../notes/phase86/Logarithm/README.md) · [Frozen tests](../../notes/phase86/Logarithm/Interface.md) · [CC-05](../../docs/results.md#cc-05) · [GF-524](../../docs/results.md#gf-524) · [LS-46](../../docs/results.md#ls-46) · [GF-545](../../docs/results.md#gf-545)

## 0. Verdict

**ACCEPT WITH REVISIONS.**

The simultaneous interior visits on the unchanged number reconstruct. For each fixed \(r\ge 2\) the recurrence produces a threshold \(c_r=h_2(r)/2>1/3\), every start with \(\|2^n\ln 2\|\ge c_r\) also satisfies \(\|3\cdot 2^n\ln 2\|\ge 3c_r-1\), and a quiet interval for that event cannot be longer than a fixed multiple of its start. The first two pairs are \((7/17,4/17)\) and \((106/257,61/257)\). The unconditional count is \(\gg_r\log N\). The superlogarithmic and proportional-window forms use Krisman’s unrefereed Theorem 1.2 and must stay marked as such.

This is genuine progress on the original constant: a stricter simultaneous event than the middle-third visits of CC-05, with the same logarithmic order. It does not improve individual bit counts, waiting windows of ratio 34, discrepancy, or any frequency. The LS-46 positive-fraction test remains open. Infinitely many ternary digits 1 remain open. The initialized heads inherit the same logarithmic simultaneous count after a strict threshold gain, and that transfer is a finite-error deduction from the true orbit.

The written return argument is reconstructible, but three steps are too compressed for registration: the induction for \(h_b(r)\) and \(\ell\), the empty initial left run, and the inversion that produces the denominator \(D\) and constant \(C_r\). Those are writeup repairs. No failed implication was found.

| # | Claim | Label | Verdict | First failed step | Repair |
| --- | --- | --- | --- | --- | --- |
| 1 | Thresholds \(c_r\), simultaneous bound \(g_n\ge 3c_r-1\), pairs \((7/17,4/17)\) and \((106/257,61/257)\) | Paper proof | ACCEPT | none | R2 for the missing induction display |
| 2 | Unconditional count \(\gg_r\log N\) of those visits | Paper proof | ACCEPT WITH REVISIONS | none in the mathematics; the inversion producing \(D,C_r\) is only sketched | R3 |
| 3 | Count\(/\log N\to\infty\) and proportional-window divergence | Paper proof using External input S | ACCEPT WITH REVISIONS | the opening label of §1 is **Paper proof** | R1 |
| 4 | Same counts for both literal heads at both multipliers, threshold \(3c_r-1\) | Paper proof; S for the strong forms | ACCEPT WITH REVISIONS | the gap \(c_{r+1}-c_r\) and the factor \(k=3\) are not displayed | R4 |
| 5 | LS-46 constants, constant row, remaining group inequality | Paper proof of an implication; Open count | ACCEPT | none | none |
| 6 | Odd-group identity, residual, two-group cancellation at \(n=34,35\) | Paper proof / finite identity | ACCEPT | none | none |
| 7 | Ternary interior-cylinder test for digit 1 | Paper proof of a sufficient test; S or the \(Q^{-6}\) bound for the converse | ACCEPT | none; neither version proves infinitely many passes | none |
| 8 | Negative controls \(1/5\), \(1/13\), \(3/17\), constant row | Paper proof | ACCEPT | none | none |
| 9 | Finite checker replay | Finite certificate | ACCEPT | none | none |
| 10 | Original-digit frequency, LS-46, ternary ones, benchmark change | Open / scope | ACCEPT | none | none |

**Progress.** Award a scoped original-constant event theorem after R1–R4. Do not award LS-46, positive frequency, discrepancy below 1, ternary recurrence, or any change to BC-09.

## 1. Pins and identity with `f382eead`

- Reviewed commit: `87efe44589c80641b1c4c78ce5b740bf2dc124bf`, tree `2b642e2b5aa7765f16c771f9f0e4cf96d6c49a06`.
- Comparison commit: `f382eead6fd8dce7096cdd0c651ede368664f487`, tree `35bb277f4852fc97a5a8e2504d9b647e59af88a6`.
- `notes/phase86/Logarithm` is `0539cb6486800ed474bd54c6005b5761b247096b` at both pins. Blob SHA-256: `Literal.md` `2c0ea5d76c61355c35aca871bcc87fd3e47df4e58d9da0a7f798970387937f6c`, `README.md` `1a0b75625ee4ad0231f020095b618acfc632abf335ac0e882b23d0e23cc71d52`, `Interface.md` `6462a27928f789c4fca2ac89c25939fb3cb163ab2056b983053fb016e780a9fc`, `checker.py` `4ddc0c66791274c99cf833c0173b255cfad3d9e33ee3f75dd4f05d6752654773`, `expected_output.txt` `959d1adc7a099b401e835aacc474704b26eaedb496f2c71656435a6a84e30c37`.
- The last logarithm commit on each history has the same message and the same two-file diff. The surrounding trees differ, as expected for two integrations of the same notes.

F1 and F2 in the package README were read only where Literal.md cites the frozen cuts and the tail bounds. This review does not accept or reject the surrogate-history claims.

## 2. Reconstruction of the thresholds and the tent return

Write \(a=\ln 2\), \(y_n=\|2^n a\|\) and \(x_n=2y_n\). Then \(x_{n+1}=F_2(x_n)\) with \(F_b(x)=b\min(x,1-x)\). The hit \(y_n\ge c_r\) is \(x_n\ge h_2(r)\).

The recurrence gives exactly

\[
h_2(0)=\tfrac23,\quad
h_2(1)=\tfrac45,\quad
h_2(2)=\tfrac{14}{17},\quad
h_2(3)=\tfrac{212}{257},\quad
h_2(4)=\tfrac{54062}{65537}.
\]

Hence \(c_2=7/17\), \(c_3=106/257\), \(3c_2-1=4/17\) and \(3c_3-1=61/257\). If \(1/3<c_r\le y_n\le 1/2\), then \(\|3\cdot 2^n a\|=3y_n-1\le y_n\), so \(g_n=3y_n-1\ge 3c_r-1\). The interval named in the note, \([106/257,151/257]\), is the corresponding phase window.

The missing induction is short. Base: \(h_b(0)=b/(b+1)<1\). If \(h_{b^2}(r)<1\), then

\[
h_b(r+1)<1-\frac1{2b}+\frac{b-1}{b(b+1)}\cdot\frac12=1-\frac1{b(b+1)}<1.
\]

The same comparison with \(h_{b^2}(0)=b^2/(b^2+1)>1/2\) gives \(h_b(1)>h_b(0)\), and the recurrence preserves a strict increase. For \(r\ge 1\) one therefore has \(h_b(r)>1-1/(2b)\) and \(h_b(r)<1-1/(b(b+1))\), which is exactly \(1/(b+1)<\ell=b(1-h_b(r))<1/2\). In particular \(c_r>1/3\) for every \(r\ge 1\). The sequence \(h_2(r)\) increases to a limit near \(0.824908\), so \(\ell\) stays near \(0.35018>1/3\).

At depth zero a right value in \([1/2,b/(b+1))\) has image greater than \(b/(b+1)\), so it is last. At positive depth a trajectory may start on the right; the initial left run is then empty. After a left return \(x\), the preceding right value \(w<h\) forces \(x=b(1-w)>\ell\). The next value is greater than \(b/(b+1)\), and the following value lies in \((\ell,b/(b+1)]\). On that second-sample subsequence the affine map \(z=1/2+(1/2-w)/d_b\) with \(d_b=(b-1)/(b+1)\) sends \(\ell\) to \(h_{b^2}(r-1)\) and \(b/(b+1)\) to \(0\). The two-step formula \(F_b^2(w)=b-b^2\min(w,1-w)\) holds throughout \((\ell,b/(b+1)]\), and \(z_{\mathrm{next}}=F_{b^2}(z)\). The last pair may be incomplete. A rational grid of 7,799 admissible points for \((b,r)\in\{(2,2),(2,3),(4,1),(4,2),(16,1)\}\) satisfied the conjugacy identities exactly.

The recursive run count is at most \(2r+2\): two runs at depth zero, and at depth \(r\) an initial left run, a right run, then the reduced depth-\(r-1\) trajectory. On the true orbit through index 1,200 every quiet stretch at \(r=2,3,4\) decomposed with no structural failure, and the longest recursive decompositions used 4, 5 and 5 runs. The same decomposition accepted the rational controls \(3/17\), \(1/5\), \(5/17\), \(7/17\), \(8/17\), \(1/7\), \(2/7\) and \(4/9\). The orbit of \(3/17\) cycles through distances \(3,6,5,7\) over 17 and meets \(7/17\), so the quiet inequality is open at the upper endpoint.

A sampled run of \(m\) values on one branch contracts to its fixed point by the factor \(b^{-(m-1)}\). At depth zero the left fixed point gives \(\lvert a-P/2^v\rvert\le 2^{-v-m}\) up to the usual factor 2, and the right fixed point \(2/3\) gives a denominator factor 3. At higher depth the same affine map is inverted: \(\lvert w-w_*\rvert=d_b\lvert z-z_*\rvert\), and \(w\) is a sample of the previous depth. Induction on depth therefore produces a fixed integer \(D_r\) and a constant \(C_r\) with

\[
\bigl\lvert a-P/(D_r 2^v)\bigr\rvert\le C_r\,2^{-v-s(m-1)}.
\]

The note states this inversion in one sentence. The sentence is enough to reconstruct the estimate, and not enough to register the proof without writing the induction. Finite left and right runs of \(\ln 2\) through index 400 all met the expansion bound \(b^{-(m-1)}\).

## 3. Arithmetic estimates and cited inputs

The kernel \(3-x-2/x=(x-1)(2-x)/x\) is the kernel of [`LogTwoLinearForms.lean`](../../NormalityChecker/LogTwoLinearForms.lean). Its maximum on \([1,2]\) is \(3-2\sqrt2\), and it exceeds \(1/6\) on a neighbourhood of \(\sqrt2\), so the integral \(I_p\) is \(\gg 6^{-p}\). The constant term of \((3-x-2/x)^p\) is an integer of absolute value at most \(6^p\); the first eight values are \(3,13,63,321,1683,8989,48639,265729\). Clearing by \(L_p=\mathrm{lcm}(1,\ldots,p)\) and using \(\log L_p=p+o(p)\) gives \(0<D\,2^p L_p I_p<1/2\) eventually, because \(2e(3-2\sqrt2)<1\). The resulting separation is \(\gg 36^{-p}\), hence stronger than \(2^{-6p}\). For a general large denominator \(Q\) the same integral with \(p=\lceil\log_2 Q\rceil\) yields a lower bound \(\gg 36^{-p}\), which is still larger than \(Q^{-6}\). The Lean theorem `dyadic_separation` is a coarser \(2^{-32n}\) estimate obtained from a weaker kernel bound and \(m=4n\); the note’s \(\nu=6\) is a paper adaptation, not a citation of that Lean constant.

Published comparison: Marcovecchio, Acta Arith. 139 (2009), Theorem 1.1, gives \(\mu(\ln 2)<3.57455391\). GF-72 records restricted exponents \(3.527898\) and \(3.377684\). Any of those inputs would shrink the unconditional waiting ratio \(6^{2r+2}\). None of them changes the event or the logarithmic order. CC-05 remains the stronger unconditional statement for binary transitions and middle-third waits of ratio 34.

**External input S.** The live PDF of Krisman, Hexagon `2612.00426v1`, has SHA-256 `07cd587c93d3ac4f8d9ab05e5a5956a231908aa44b0b08fcf0b231988ea1d07f`, matching the register pin. Page 2, Theorem 1.2, states \(\lvert x-p/q\rvert>q^{-1-\varepsilon}\) for every large \(S\)-smooth \(q\), with \(x=u\log s+v\). The pinned [`StatementB`](https://github.com/telaviv/log-base-b-irrationality-exponent/blob/7c531763a45e8d40ad13b902afd3579614e035c6/MuBLog/Statements.lean) is the same clause. For denominator \(D2^p\) and target exponent \(\nu>1\), the excess \((\nu-1)/2\) is admissible. This source is an unrefereed preprint. The Phase 61 replay checked the Lean leaf at commit `7c531763`; this review did not rerun that leaf. Superlogarithmic counts and proportional windows inherit that dependence. The \(\gg\log N\) count does not.

The note’s use of S is correctly separated from the Ridout-form input K cited only in the package README.

## 4. Quantitative growth, heads, and LS-46

A quiet interval \([p,t]\) has at most \(2r+2\) recursive runs. Each run of length controlled by \(v+sm\le\nu v+O_r(1)\) stretches the index by a factor \(\nu\), and at most \(2^r-1\) original indices follow the last sample. Thus \(t\le\nu^{2r+2}p+O_{r,\nu}(1)\). Unconditionally \(\nu=6\) works for late starts. With S every fixed \(\nu>1\) works. Geometric windows then give \(\gg_r\log N\) hits. With S the ratio may be sent to 1, so the count divided by \(\log N\) tends to infinity and every fixed proportional window contains arbitrarily many hits. No estimate with \(r\) growing in \(N\) is claimed, and none follows.

For the initialized heads the note uses depth \(r+1\) on the true orbit. The gap is positive and tiny: \(c_4-c_3=45/16843009\). The LS-46 errors after scaling by \(k2^n\), \(k\in\{1,3\}\), \(n<M\), are bounded by \(\varepsilon_M=3(2/3)^M/R\). Direct comparison of the tail majorants at \(M=27,81,243\) stayed below that envelope. Once \(\varepsilon_M\) is smaller than the threshold gap, including the factor 3, a true visit at level \(r+1\) forces both heads and both multipliers through \(3c_r-1\). The transfer is eventual and uniform on \(n<M\).

The LS-46 implication reconstructs with the Phase 85 constants. A count \(\ge\eta M\) on \(n<M\) and \(M\le N<3M\) gives \(A_N(ka)\ge(\eta/3)(1/8-\varepsilon_M)\), hence \(A_N(a)\ge(\eta/3)(1/8-\varepsilon_M)/k\). LS-41 §3 gives \(E_N=2A_N(a)+o(1)\), so \(\liminf E_N\ge\eta/(12k)\). The inequality \(2NA_N(a)\le 2T_N+2\) and alternation of changes give lower bit frequency at least \(\eta/(48k)\). The constant row is the full series against the zero complement: first-bit agreement is the frequency of zeros of \(a\), and the diagonal character \((k,k)\) is the character of \(ka\). Selecting every class therefore supplies no proper-union bound.

The remaining inequality in §3 is correctly placed. A positive liminf for \(\|\sum_m G_m(n)\|\ge 3/16\) would beat the residual \(1/(n+1)\) and meet the \(1/8\) test; positive transition density would force it. Neither the branch count nor the group recurrence supplies that density.

## 5. Ternary digit and negative controls

For \(v=2n+1\) the omitted mass after scaling by \(3^n\) is strictly less than \(3^{n-v}/(4(v+2))<\rho/12\) with \(\rho=3^{-n}\). A pass of \(1/3+\rho<\{3^n H_3(v)\}<2/3-\rho\) therefore certifies ternary digit 1 at place \(n+1\). With S, distance of \(3^n a\) from every multiple of \(1/3\) exceeds \(2\rho\) eventually. Without S the parameters \(\rho=3^{-6n}\) and \(v=7n+1\) rounded up to odd give clearance \(3^{-5n-6}>2\rho\) for every \(n\ge 7\). Both converses are eventual and neither produces unboundedly many passes.

The control \(1/13=0.\overline{002}_3\) never has trit 1, while its binary expansion is non-constant and periodic, hence has positive change density. A binary transition theorem cannot imply the ternary event. The test is independent of the open packet hypotheses in GF-587.

The control \(1/5\) keeps \(\|2^n/5\|\le 2/5\) and \(\|3\cdot 4^n/5\|=2/5\ge 4/17\) at every start, so the GF-524 lag at \(4/17\) can hold throughout while the doubling distance stays below \(7/17\). The new event is simultaneous at one doubling start.

At \(n=34\) the odd groups 27 and 31 have residues \(20/27\) and \(8/31\), each of distance greater than \(1/5\), while the sum has distance \(1/837\). At \(n=35\) the residues double to \(13/27\) and \(16/31\), and the sum has distance \(2/837\). A residual smaller than \(1/35\) cannot lift that partial sum through \(1/8\). Other groups still decide the full orbit.

## 6. Comparison with CC-05, GF-524 and nearest published results

| Source | Event | Count / wait | Input | Relation to Literal.md |
| --- | --- | --- | --- | --- |
| CC-05 | Binary transitions of \(\ln 2\), and middle-third visits of the rational prefix | \(\lfloor\log_{34}N\rfloor-K\); a hit in every late \([n,34n)\) | Unconditional Lean integral bound | Stronger wait and bit-count theorem; weaker threshold, no simultaneous triple |
| GF-524 | \(y_n\ge 1/3\), and separately \(\|3\cdot 4^n\ln 2\|\ge 4/17\) | Superlogarithmic and proportional-window counts | Krisman Theorem 1.2, same preprint S | Same growth under S at a weaker or different event; the lag control \(1/5\) shows the events differ |
| GF-522 | Restored Taylor heads and lags \(\ge 1/5\) | Logarithmic, finite-measure inputs | CC-05-type integrals / Marcovecchio | Different observables |
| Marcovecchio 2009 | Approximation only | \(\mu(\ln 2)<3.57455391\) | Published | Improves waiting ratios; no simultaneous interior theorem |
| Krisman 2026 | Smooth-denominator exponent 1 | Digit-change counts \(C_b(N)/\log N\to\infty\) | Unrefereed preprint | Input S; already used by GF-524; not a simultaneous tent-return theorem |
| This note | \(y_n\ge c_r\) and \(\|3\cdot 2^n a\|\ge 3c_r-1\) together | \(\gg_r\log N\) unconditionally; superlogarithmic with S | \(\nu=6\) paper integral; S for the strong forms | New event on the unchanged constant; same order as the existing logarithmic counts |

No published theorem located in this challenge gives the simultaneous thresholds \(7/17\) or \(106/257\) for \(\ln 2\). Absence from that search is not a priority claim. The note correctly declines priority for tent maps.

GF-545 remains the nearest initialized-head study: synchronized Taylor and atanh prefixes, signed difference, and rigidity of the literal pair. Literal.md cites GF-524 for the lag and does not cite GF-545 in the head-transfer paragraph. That citation belongs there, even though the new head count is a transfer from the true orbit rather than a new rigidity theorem.

## 7. Hail replay

The raw blobs of `checker.py` and `expected_output.txt` were copied to a private temporary directory on Hail (Linux 7.0.0-43, Python 3.14.4). The directory was removed afterwards. `git archive` was not used.

```sh
python3 -I -B checker.py | cmp - expected_output.txt      # match
python3 -I -B -O checker.py | cmp - expected_output.txt   # match
```

Both modes printed the fixture exactly. SHA-256 of the checker, the fixture and both standard outputs: checker `4ddc0c66791274c99cf833c0173b255cfad3d9e33ee3f75dd4f05d6752654773`, outputs `959d1adc7a099b401e835aacc474704b26eaedb496f2c71656435a6a84e30c37`. The checker raises through `check()`, and the source contains no `assert`, so `-O` drops no test. The printed finite facts include 2,172 two-step return checks, ternary first joint pass 5 and first joint miss 1, and literal counts \((57,65)\) with 16 certified \(106/257\) head hits at \(M=81\), and \((180,187)\) with 41 such hits at \(M=243\). An independent exact recomputation recovered the same four head counts. Those tables are finite measurements.

## 8. Exact repairs

**R1 · Evidence labels.** Keep the opening of §1 as **Paper proof** for the unconditional threshold, simultaneous bound and \(\gg_r\log N\) count. Mark the sentences that send the count divided by \(\log N\) to infinity, and the proportional-window sentences, as **Paper proof using External input S**. Name Krisman, Hexagon `2612.00426v1`, Theorem 1.2, page 2, as unrefereed. Do not describe those strong forms as unconditional.

**R2 · Threshold induction.** After the recurrence, display the comparison \(h_b(1)>h_b(0)\), the envelope \(h_b(r)<1-1/(b(b+1))\) for \(r\ge 1\), and the resulting bounds \(1/(b+1)<\ell<1/2\). Allow an empty initial left run when a quiet trajectory starts on the right.

**R3 · Approximation inversion.** Replace the sentence that begins “Undoing the affine map” by the depth induction of §2: left and right fixed points at depth zero, inversion of \(z=1/2+(1/2-w)/d_b\), and the resulting fixed \(D_r\) and \(C_r\). State that \(D_r\) is absorbed by taking the start large, for both \(\nu=6\) and S.

**R4 · Head transfer.** Record one positive gap, for example \(c_4-c_3=45/16843009\), and state that the scaled head error with multiplier 3 must fall below \(3(c_{r+1}-c_r)\). Cite GF-545 for the initialized pair. Keep the head count as a transfer from the true orbit.

**R5 · Comparison sentence.** After the CC-05 and GF-524 comparison, add that Marcovecchio’s published measure, and the restricted exponents in GF-72, improve only the waiting constants. State that CC-05 remains the stronger unconditional bit-count and ratio-34 wait theorem.

## 9. Remaining open steps

1. Apply R1–R5, then recheck the revised Literal.md. Registration, if the coordinator proceeds, should be a scoped original-constant event theorem with the S-dependent clauses marked, and with BC-09 limited to a `registry_ids` pointer. No status change.
2. LS-46 remains open: one fixed \(k\in\{1,3\}\), one \(\eta>0\), and a common head count at least \(\eta M\) for every large \(j\). The logarithmic simultaneous count does not give that fraction.
3. Positive lower binary frequency of \(\ln 2\), and \(D^+(\ln 2;2)<1\), remain open. The new visits are compatible with a vanishing proportion.
4. Infinitely many ternary digits 1 of \(\ln 2\) remain open. The cylinder test is a certificate, not a recurrence theorem.
5. The group-sum inequality in Literal.md §3 remains the first initialized estimate that would feed LS-46. The two-group cancellation shows that per-group clearance does not survive addition.
6. A varying-depth threshold, a positive-density block estimate, and a Lean formalization of the tent return are all untouched.
7. This challenge did not re-prove F1 or F2. Those surrogate claims need their own review before any history or replacement theorem is registered.

No claim of normality, nonnormality, strict upper discrepancy, or benchmark change follows from the accepted fragment.
