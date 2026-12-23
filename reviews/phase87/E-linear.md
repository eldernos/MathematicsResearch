# Phase 87 E · Independent review of ternary linear separation

**Verdict: ACCEPT WITH MINOR REPAIRS.** The ternary interval estimate for bounded nonconstant integer rows on the zero-background LS-44 stream and on Early survives independent reconstruction. The compressed digit coding, the charge ledger, the Early history split, the constants in the displayed majorants, the ternary digit guard and the impossibility controls all check. Two written steps need a precise repair that does not change the surviving inequalities: the oscillatory integral is stated as a boundary-only integration by parts, and the Early example records \(\beta=6\) from \(Q>1/64\) without writing the closed comparison \(22/1215>2^{-6}\). No finite irrationality exponent, no polynomial lower bound in \(1/q\), and no transfer to Wide or WideFast are proved. Cross-model review is not independent human peer review. Finite computations establish only the finite facts they print.

| Item | Value |
| --- | --- |
| Dispatch pin | `61c1f961a099337307864ce2c99eb99e0443957a`, tree `26f4c1af8ab2de99ecd15fc02fcda5c866daa64f` |
| Reviewed commit | `f282d34259e975dc2308e112a9dace78e512178a`, tree `b1a33725df298ad780fb0e99f062e8150c6c21b1` |
| Reviewed blobs | Linear.md `617591365c47d9d5550dc0068b6887ef7ca05fc2` · README.md `3cca1df309fca647e60b706c1b6a729003876207` |
| Candidate parent | `fb8d7fbefbe091c517bdfbc01f02783171a3085d` |
| Selector pins | LS-44, Early and LS-54 files identical at the candidate parent and at the dispatch pin |
| Instructions | [AGENTS.md](../../AGENTS.md) · [dispatch E](../../docs/phase87-dispatch.md#e--effective-transcendence-and-usable-precision) |
| Compared with | [LS-44](../../notes/phase85/Efficient/README.md) · [Early](../../notes/phase86/Selection/Early/README.md) · [LS-54](../../notes/phase86/Separation/README.md) · [Transfers](../../notes/phase86/Separation/Transfers.md) · [LS-49](../../notes/phase85/Field/README.md) |
| Write scope | This file only |

This is a fresh mathematical review of the two notes at the reviewed commit, read by `git show`. The original selectors were re-read from the pinned trees. Independent arithmetic used the LS-44 cut and block rules, the LS-44 unary syntax, and the Early opening labels. Hail, Linux 7.0.0-43-generic, Python 3.14.4, replayed the README example in isolated mode.

## 1. Strongest surviving result

Fix the zero-background LS-44 partition, or Early on its own history. Write \(W_i\) for the sum of \(2/(m3^m)\) over odd slots of label \(i\). Let \(c_i\) be a bounded nonconstant integer row, \(H\ge\max_i|c_i|\), and \(J=\min\{i:c_i\ne c_0\}\). An integer constant may be added freely. Then a sufficient stage is
\[
r=\max\bigl(6,3(J+1),H\bigr)^3,\qquad N=3^r,
\]
and every integer \(p\) satisfies
\[
\biggl|\sum_i c_i W_i-p\biggr|>3^{-(N+\lceil128N/r\rceil+2)}\ge2^{-3N}.
\]
The same onset works for every collected linear form \(a_0+\sum a'_j W_{i_j}\) of height \(H\) in distinct labels at most \(I\), with \(J\le I+1\).

A compressed stage also survives. If \(t\) is the binary length of \(H\) and \(k=\max(2,\lceil t^{1/3}\rceil)\), the digit test of Linear §1 is legal at an explicit \(r_k\), and the bit budget is at most
\[
3\cdot3^{\max\{27(J+1)^3,\,2^{O(t^{2/3})}\}}.
\]
For one fixed label the stage needed for coefficient \(q\) is \(q^{o(1)}\). The precision remains exponential in that stage. For denominators \(q=3^a u\) in the range of Linear §4, the distance from \(W_i\) to \(p/q\) exceeds \(q^{-1}3^{-L_r-L_{r+1}-2}\). For \(u=1\) this is a ternary digit guard with excess \(O(a/\log a)\) and an explicit onset.

The following remain open, as the notes themselves record: a finite irrationality measure for a fixed \(W_i\), a power lower bound in \(1/q\) for unrestricted denominators, a dominance-range separation theorem for integer combinations, and any transfer of the ternary interval bound to Wide or WideFast.

## 2. Selector hypotheses

LS-44 tests, at stage \(r\ge216\), every base \(2\le b\le r\), every frequency \(1\le|h|\le r\), every dimension \(1\le d\le K\) and every column of height at most \(K\), with \(K=\lfloor r^{1/3}\rfloor\) and \(w=\lfloor K/3\rfloor\). The first template is the projection. Later templates are the first \(r-1\) length-lexicographic strings, parsed as two unary polynomials and a cutoff. The centered true prefix is at most \(2N/r\) from stage 216. Omissions in any prefix are at most \(O_r=2(r+3K+2w+2)+2\).

Early uses the same schedule from shell 3. Labels 0, 1 and 2 first appear at slots 1, 11 and 13. The opening blocks are 012, 120 and 102, so label 1 occupies slots 11, 15 and 21 through slot 54. Stages 3 through 215 are forced. At \(216\le r<729\) the width is two and Early tests three columns. From 729 the LS-44 list is restored on the Early past. The restart lemma supplies the same \(2/r\) centered bound, uniformly in a prescribed history of labels below the current width. Width 1 through stage 215 forces every LS-44 label to 0, so LS-44 has no label 1 through slot 54.

The candidate uses these interfaces correctly. Projection is the dimension-one test at frequency \(h\). Digit coding uses dimension \(k+2\ge4\), so its onset \(r\ge2^{2k^2+10k+9}\ge2^{37}\) lies after Early has restored the full LS-44 list. The note correctly refuses to score a private sparse list: changing the minimization family could change the history. Columns may change with the stage, which LS-44 allows.

The fresh-block geometry was checked against the LS-44 rule that rounds the slot index \((l+1-N)/2\) up to a multiple of \(w\). On sampled retained starts at stages 216, 217, 343, 344, 728, 729, 730, 1000, 1331 and 1332, the first full block strictly above \(l\) lies in \((l,B]\), the reverse indices satisfy \(K-2w+1\le j<K\), the last used slot is at most \(l+4w-3\), and a residue class modulo \(2w\) keeps \(\theta\) and the index set fixed. The lower endpoint is tight: after at most \(w-1\) skipped slots the smallest retained index is at least \(K-2w+1\).

## 3. Charge estimates

The interchange identity is the two-point average of labels 0 and \(J\) in that fresh block. The turn difference is
\[
D_n=(c_J-c_0)3^n(a_m-a_{m'}).
\]
The identity \(3^n a_m=6\cdot3^\theta9^j N/m\) is the LS-44 ternary specialisation. Replacing \(D_n\) by \(C/v\) with
\[
C=6(c_J-c_0)3^\theta(9^j-9^{j'})
\]
is legitimate on a fixed residue class. The range of \(j\) gives
\[
48\cdot9^{K/3}\le|C|\le36H9^K\le3^{3K}
\]
once \(120H\le3^K\). Both denominators are at least \(N\), and \(0<n-m\le r+2K+2\le2r\).

A direct expansion gives
\[
|D_n-C/v|\le8H\cdot9^K(r+2K+2)/N.
\]
The Lipschitz factor \(2\pi<7\) then yields a phase error strictly below \(r\,3^{3K}/N\). The displayed constant 28 is therefore conservative. On 3200 Decimal samples at stage 216 the observed ratio to the claimed bound stayed below \(0.0012\).

The mesh argument splits into \(2w\) residue classes of spacing \(\Delta=2w/N\). Left rectangles, the last sample, and \(|f'|\le7|C|\) give the mesh error \(\Delta(1+14|C|)\). Summing the classes cancels \(\Delta\) against \(2w/N\). With \(M\ge128N/r\), the pair-cosine average is at most
\[
\frac1{1000}+\frac r{128}\Biggl(\frac9{48\pi\,9^{K/3}}+E_m\Biggr).
\]
The successive-ratio check \(\,r/9^{K/3}<(K+1)^3/9^{K/3}<5\) holds for every integer \(K\ge6\), with maximum \(343/81\) at \(K=6\). The main term is then less than \(45/(6144\pi)<0.0024\). The two error terms are each at most \(100r^2 3^{-r/2}<1/1000\) from stage 216, using \(3K\le r/2\). The cosine sum is therefore below \(1/50\). Cauchy–Schwarz yields \(\sqrt{51/100}<72/100\).

The tail past \(u\) is at most \(H3^{-u}/(u+1)\) even after summing all integers above \(u\). The scaled phase error is at most \(21H3^{-K}\le21/120\). Omissions cost at most \(10r^2/(128N)\). The comparison \(O_r\le10r\) holds for every stage from 216 through 4999. Prefix subtraction costs \(4N/r\), hence at most \(4/128\) after division by \(M\). The sum of charges is
\[
\frac{72}{100}+\frac{21}{120}+\frac1{1000}+\frac4{128}=0.92725<\frac{15}{16}.
\]
This proves the interval bound (1).

If \(|3^a X-p|\le3^{-l-2}\) on an interval of length \(l\), every tested turn is within \(1/27\) of an integer. Then \(\cos(2\pi/27)>1-32/729>15/16\), contradicting (1). Scaling by \(3^N\) gives (3). The conversion \(3^5<2^8\) and \(L_r\le128N/216+1\) give \(\beta\le3N\).

## 4. Polynomial coding of height \(H^{o(1)}\)

The digit template uses signed base-\(K\) digits, \(k\) digit rows and two constant rows of entries \(K\) and \(1\). On every completion at the inclusive cut, \(U=KV\) and \(V\ge2/3\), so
\[
Q=V^{k-1}\ge(2/3)^{k-1}\ge2^{1-k}.
\]
The splice \(j=k-1\) therefore evaluates the reciprocal, and the fraction equals the truncated linear form even through a block cut. The full logarithm cannot replace the truncated \(V\).

The LS-44 unary lengths were rebuilt from the syntax of LS-44 §1. For each \(2\le k\le9\) the numerator, denominator and splice occupy exactly \(2k^2+7k+1\), \(2k+7\) and \(k\) bits, total \(2k^2+10k+8\). All strings through that length sit among the first \(r-1\) strings once \(r\ge2^{2k^2+10k+9}\). The closed choice
\[
K_k=\max(6,3(J+1),k+2,t+7,2^{\lceil t/k\rceil}),\qquad
r_k=\max(K_k^3,2^{2k^2+10k+9})
\]
meets \(H<K^k\), \(k+2\le K\), \(w>J\) and \(120H\le3^K\). With \(k\sim t^{1/3}\) the stage is \(2^{O(t^{2/3})}=H^{o(1)}\). For the tested heights \(1,6,10,100,10^6,2^{20}\) this onset is already larger than 729, so Early’s three-column window is irrelevant to digit coding.

Projection with \(h=1\) remains available at \(r_1=\max(6,3(J+1),H)^3\). The comparison \(120K\le3^K\) holds from \(K=6\), where \(720\le729\), and the ratio \(120K/3^K\) decreases thereafter. The simple README onset is this \(r_1\).

## 5. Ternary digit guard and unrestricted denominators

For \(q=3^a u\) and \(X=u W_i\), the interval bound on \([a,a+L_r)\) gives
\[
|q W_i-p|>3^{-L_r-2}
\]
when that interval lies in the shell. If it does not, the next shell starts at \(3N\) and the extra multiplier \(3^{3N-a}\) loses fewer than \(L_r\) shifts, which is why (5) carries \(L_r+L_{r+1}\). The comparison \(L_r+L_{r+1}\le512N/r+2\) is valid, and replacing \(N\) by \(a\ge N\) only weakens the displayed lower bound. For \(u\le r\) and large \(a\), projection at frequency \(u\) is legal because \(u\le r\) and \(120(K+1)^3\le3^K\) eventually. Digit coding covers binary length \(O((\log r)^{3/2})\). In that restricted range the extra factor \(3^{-O(a/r)}\) is \(q^{-o(1)}\), so the bound is of order \(q^{-1-o(1)}\).

For \(u=1\), the distance to the ternary grid exceeds \(3^{-a-L_r-L_{r+1}-2}\). An enclosure of smaller width determines the first \(a\) ternary digits. The excess is \(O(a/\log a)\). This is a guard-bit statement for ternary extraction of a fixed leaf. It does not improve the LS-44 evaluation exponent in the numerical slot index.

For unrestricted \(q\), the notes apply (3) to the row of height \(q\) and divide by \(q\). The compressed stage still leaves a superpolynomial precision cost. A prime \(q>r\) cannot be absorbed into the LS-44 frequency cap, and the digit test requires both \(k=O(\sqrt{\log r})\) and \(q<K^k\). Ordinary normality supplies no such deadline. This limitation is correctly scoped.

## 6. Constants, evaluation and the finite example

The LS-54 §5 instance was recomputed from the displayed formulae: \(c=29\), \(U=289380\), \(Z=21718127\), and \(32Z>2^{29}\). The old exponent remains \(16\cdot3^{(32Z)^{24}}+2\). At the same box the new simple onset is \(r=216\), and \(3\cdot3^{216}\) bits suffice before evaluation guards. The cost table correctly attributes the saving to test inclusion and the interchange mean, with the same centered grid.

The evaluation ledger in README §3 is consistent. Truncation error \(H_F3^{-m}/(m+1)\le H_F2^{-m}\) uses disjoint labels. The sign test \(m=\beta+1+\mathrm{bl}(\max(1,H_F))\) keeps the enclosure from crossing zero. The quotient bound
\[
\biggl|\frac{\widehat P}{\widehat Q}-\frac PQ\biggr|
\le2^{1-m}(2^\beta H_P+2^{2\beta}V_P H_Q)
\]
follows by comparing \(P/Q\) with \(P/\widehat Q\) and then with \(\widehat P/\widehat Q\), using \(|\widehat Q|\ge2^{-\beta-1}\). The cutoff \(m=t+2\beta+\mathrm{bl}(2C)\) makes that quantity strictly smaller than \(2^{-t}\). Radix extraction uses height \(H'=\max(1,u H_P+(u V_P2^\beta+1)H_Q)\) and distance at least \(2^{-\beta'}/(u V_Q)\).

The finite example \(Q=DW_1-2\), \(D=11\cdot3^{11}\), was replayed on Hail. Isolated plain and optimised runs both exited 0, agreed, and printed
```text
Early 54 57853307 57853307
LS-44 54 -524289 -524288
```
The example file SHA-256 was `b9076482060acb53abafcef346b52898011c58954275228c073112b870181c9b`. Both outputs had 52 bytes and SHA-256 `215969d7615acdb8f86dbc1b59d8eb2276556c01c600d96cc26e8bf8a431e4fa`. On Early, truncation through 11 vanishes and the term at slot 15 contributes \(22/1215\). Later Early labels through 54 add only slot 21. On LS-44 the same form equals \(-2\) through slot 54. The enclosure width is below \(2^{-20}\). Early’s floor is settled. The LS-44 enclosure straddles \(-1/2\), and the true value \(Q>-2\) selects the lower floor. Absolute precision alone would miss that side. No late selector choices were required.

## 7. Impossibility controls

Late births remain an obstruction to uniform bounds. For LS-44 and for Early labels \(i\ge3\), label \(i\) first appears in the first block of stage \([3(i+1)]^3\). The leading weight and the geometric tail give
\[
\frac2{(N+2i)3^{N+2i}}\le W_i\le\frac9{4N3^N}.
\]
The leading term \(N\log_2 3\) in the new bit bound is therefore of the same order as \(-\log_2 W_i\) for late labels of bounded height. Choosing \(q=3^a\) and then a late \(i\) makes \(q W_i\) small against the unreduced fraction \(0/q\). A common positive lower bound for every integer pair is impossible. For fixed \(i\) the late-birth argument stops at one finite scale.

The partial sum of \(W_0\) through \(N-2\), \(N=3^{216}\), is a nearby rational whose tail is at most \(9/(4N3^N)\). Smallness in the slot variable is a statement about an unreduced denominator. Dirichlet’s box principle still produces \(0<|q W_i-p|<1/Q\) with \(1\le q\le Q\) for a fixed irrational leaf, so height dependence cannot disappear.

Seed transfers by the rational displacement of Transfers §1 and the clearing factor 1215. A genuine finite edit with integral \(D\Delta\) is covered by the same clearing rule. Wide and WideFast keep their own score families. The notes correctly refuse to import (1) onto those streams.

## 8. Precise repairs

**R1. Oscillatory integral.** Linear §3 writes
\[
\biggl|\int_a^b e(C/v)\,dv\biggr|\le\frac{2b^2}{2\pi|C|}
\]
as a consequence of integration by parts, with \(\varphi(v)=C/v\). The two boundary terms of
\[
\int_a^b e(\varphi)\,dv=\Biggl[\frac{e(\varphi)}{2\pi i\,\varphi'}\Biggr]_a^b-\int_a^b e(\varphi)\,\frac{d}{dv}\Bigl(\frac1{2\pi i\,\varphi'}\Bigr)\,dv
\]
are bounded by \((a^2+b^2)/(2\pi|C|)\). The remaining integral of \(|(\varphi')^{-1}'|\) contributes at most \((b^2-a^2)/(2\pi|C|)\). The sum is exactly \(b^2/(\pi|C|)=2b^2/(2\pi|C|)\). The displayed bound is therefore true on every \([a,b]\subset[1,3]\), and the later constant \(9/(\pi|C|)\) stands. The written sentence should include the variation term. Numerical quadrature on \([1,3]\) and on a proper subinterval stayed below the displayed majorant, which is supporting evidence only.

**R2. Early example gap.** README §4 records \(\beta=6\) because the Early truncation through slot 15 is \(22/1215>1/64\) and later terms are nonnegative. The evaluation ledger needs the closed bound \(|Q|\ge2^{-6}\). Write \(22/1215>2^{-6}\) explicitly. The inequality is true: \(22\cdot64=1408>1215\). The Hail replay already used \(\beta=6\) and succeeded. The LS-44 side of the same example has \(|Q|>1\), so \(\beta=6\) is conservative there as well.

No other repair is required for the surviving inequalities. Optional clarifications, which do not change the theorem, are to repeat that digit coding starts after stage 729, and to keep the simple onset \(r_1\) as the default numerical prescription.

## 9. Dispatch coverage and limits

| Dispatch item | Outcome at this commit |
| --- | --- |
| E1 cost table and §5 constants | Reproduced. Losses are split as requested. |
| E2 linear score difference | Survives as the interchange of labels 0 and \(J\). |
| E2 compressed height | Survives as stage \(H^{o(1)}\) for fixed labels. |
| E2 dominance range | Birth bounds are used as controls. No separate dominance separation theorem is claimed. |
| E2 finite irrationality measure | Open, correctly. Intermediate bounds are the ternary range and the compressed unrestricted estimate. |
| E3 reciprocal, radix, Early comparison, example | Present. Evaluation cost in the slot index is unchanged. |
| Wide transfer | Not claimed. |

The notes remain paper proofs. They use the LS-44 and Early paper estimates as inputs. They do not register a new Lean theorem, do not change a benchmark, and do not decide digits of unchanged \(\ln 2\). A successful finite prefix is a finite certificate only.

## 10. Disposition

Accept the ternary interval theorem, the compressed linear onset, the restricted-denominator bound, the ternary digit guard, the evaluation ledger and the impossibility controls, after the two repairs in §8. The strongest surviving numerical statement for a collected linear form is the simple gap \(2^{-3N}\) at stage \(\max(6,3(J+1),H)^3\), together with the compressed stage \(\max(27(J+1)^3,2^{O((\log H)^{2/3})})\). The first open step remains a lower bound for \(|q W_i-p|\) that stays polynomial in \(1/q\) for every large denominator.
