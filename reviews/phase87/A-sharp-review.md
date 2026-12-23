# Phase 87 · A · Sharp-bound review of the independent CC-76 reconstruction

*Review of [`reviews/phase87/A-blind.md`](A-blind.md) at `eb934fda8952948b68fa6d1bc121952894cb006d`, tree `247c5d54afa89a81f39f4422f1e83ddd9ecf942d`, blob `ee60bb63beab6ef647de6ad03d61e4e4e303b1c6`. Instructions read at `90e2b497e79f985eae9718085112eb0fa12d9626`, tree `73474434db33eda8664c182ddb5f3aca87d7ee5a`. **Cross-model review is not independent human peer review.** Finite checks establish their stated finite facts only. No benchmark status changes.*

[Dispatch §A](../../docs/phase87-dispatch.md#a--genuine-binary-returns-and-an-early-manuscript-decision) · [Literal](../../notes/phase86/Logarithm/Literal.md) · [Moving](../../notes/phase86/Logarithm/Moving.md) · [F-moving](../phase86/F-moving.md) · [CC-76](../../docs/registry/CC.toml)

## 0. Verdicts

**Independent reconstruction: ACCEPT WITH REVISIONS.**

The finite descent, the two time-index identities, the terminal sample bound, and the one-run-per-depth charge reconstruct. For every fixed \(\nu>2\) and every real \(x\) satisfying \(|x-P/Q|>Q^{-\nu}\) for all large denominators, a quiet interval \([p,t]\) at depth \(r\) obeys \(t+1<M_r+1\), with the stated recurrence for \(M_i\). At \(\nu=6\) the integer envelope gives the strict bound \(t+1<6^{r+1}p\). The conversion then yields every fixed \(0<\delta<\log_\nu 2\) and a hit count of order \(\log N/\log\log N\) at polynomial tolerance. These statements improve the Phase 86 factor \(36^{r+1}\) and the dispatch candidate factor \(\nu^{r+2}\).

The mathematics of that stronger bound holds. Four writeup repairs remain: the integer slack \(C_i<A_i+1\), the depth-two congruence constant, the Mahler remainder index, and the labelling of the \(\ln 2\) integral. None of those repairs changes the displayed waiting factors.

**Dispatch A1 candidate: CONFIRMED as a valid weaker envelope.**

The printed candidate constants are correct: \(C_6=95/24\) and \(t+1<6^{r+2}(p+4)\). The geometric saving in A1.1 is real. The candidate still uses the coarser Moving denominator and an extra factor \(\nu\), so it is not sharp. Failure of a still stronger saving would have left CC-76 intact; here the older bound is not needed for the new wait.

**Manuscript prompt.** After the writeup repairs below, the sharper wait is **verified for revision**. The original CC-76 paper remains valid independently of that revision. This review does not register a new result and does not change BC-09.

| # | Claim | Label | Verdict | First failed step | Repair |
| --- | --- | --- | --- | --- | --- |
| 1 | Stronger wait \(t+1<M_r+1\) and \(t+1<\nu^{r+1}(p+1)\) | Paper proof | ACCEPT | none in the real recurrence | none |
| 2 | Two-time-index identities | Paper proof | ACCEPT | none | none |
| 3 | Terminal missing samples and one-step identity | Paper proof | ACCEPT | none | none |
| 4 | Endpoint ties, midpoint, empty runs, odd gaps | Paper proof / finite control | ACCEPT | none | none |
| 5 | Integer congruences and \(t+1<6^{r+1}p\) | Paper proof | ACCEPT WITH REVISIONS | \(C_i<A_i\) is false, and the depth-two paragraph uses \(+3\) while \(C_2>3\) | R1 |
| 6 | Generic conversion to deadlines and counts | Paper proof | ACCEPT WITH REVISIONS | remainder written as \(\sum a^{2m}\) | R2 |
| 7 | Elementary \(\ln 2\) integral and PNT specialisation | Paper proof using PNT | ACCEPT WITH REVISIONS | the \(o(m)\) comparison is sketched, and PNT is imported from Literal | R3 |
| 8 | Dispatch A1 candidate with exact constants | Paper proof | ACCEPT | none; the envelope is loose | none |
| 9 | Finite grid 5,610 / 616 / 205 | Finite certificate | ACCEPT | none | none |
| 10 | Positive density, visit at \(\theta\), ternary recurrence, LS-46 | Open / scope | ACCEPT | none | none |

## 1. Pins

- Review base: `90e2b497e79f985eae9718085112eb0fa12d9626`, tree `73474434db33eda8664c182ddb5f3aca87d7ee5a`.
- Dispatch blob `docs/phase87-dispatch.md`: `f0a79813031bce2d2f7d211b9b10d3b3fb6f9a23`.
- Source blobs at the review base: `Literal.md` `ccbc098276f8a58cbc7d31925899f5b262740a68`, `Moving.md` `fdbaf13dfd53e93df6cac44d88eb13e40f5d5550`. Those two files are unchanged from the reconstruction pin `fb8d7fbefbe091c517bdfbc01f02783171a3085d`.
- Reviewed note: commit `eb934fda8952948b68fa6d1bc121952894cb006d`, parent not required for the mathematical comparison. The note itself records base `fb8d7fbe`.
- Marcovecchio, *Acta Arith.* 139 (2009), 147–184, Theorem 1.1(1), retrieved from the IMPAN PDF: \(\mu(\log 2)<3.57455391\). The paper’s definition is the usual irrationality measure, so every denominator bound with exponent \(3.57455391\) is admissible. The elementary argument below does not use that input.

## 2. Stronger bound

Write \(y_n=\|2^n x\|\) and \(w_n=2y_n\). Then \(w_{n+1}=F_2(w_n)\) with \(F_b(w)=b\min(w,1-w)\). The reconstruction’s levels agree with Literal: \(h_b(0)=b/(b+1)\) and \(h_b(k+1)=H_b(h_{b^2}(k))\), and \(c_r=h_2(r)/2\). Exact values include \(c_2=7/17\) and \(c_3=106/257\). The closed form

~~~math
c_r=\frac{b_r+1-T_r}{2(b_r+1)},\qquad T_r=\prod_{j<r}(b_j-1),\qquad b_r=2^{2^r},
~~~

holds, and \(1-h_2(i)=D_{i+1}\).

The decisive saving is that only the root can begin with a left run. After a right run the first return \(w_0<1/2\) is itself the first retained sample of the child, and

~~~math
z_0=\frac12+\frac{1/2-w_0}{d_b}> \frac12.
~~~

Every later initial left run is therefore empty. One approximation charge per depth replaces the two charges that produced the factor \(36\).

The earlier index is essential. At depth \(i\), if the current sample sits at \(n\) with descended value \(z\), then \(q=n-u_i+1\) satisfies \(q\ge p\) and \(2y_q=L_i(z)\). Replacing \(y_q\) by \(c_i=h_2(i)/2\) with the same nearest integer and the same sign produces a denominator dividing

~~~math
Q=2^q(b_i+1)=2^{v_i}\bigl(2+2/b_i\bigr).
~~~

The factor \(2\) in \(2(b_i+1)\) cancels because \(b_i+1-T_i\) is even. The exact error is

~~~math
\bigl|x-P/Q\bigr|=2^{-v_i-1}D_i\lvert z-f_{b_i}\rvert.
~~~

No reduction of \(P/Q\) is required. After \(m\) right steps to a return with child value \(z'\in(1/2,1)\), expansion gives \(\lvert z-f_b\rvert=b^{-m}d_b z'\). The all-denominator hypothesis then yields

~~~math
v_{i+1}<\nu v_i+C_i,\qquad
C_i=\nu\log_2(2+2/b_i)-1+\log_2 D_{i+1}.
~~~

The same \(C_i\) bounds a terminal block, including a singleton and an incomplete final window. The root left run gives \(v_0<\nu p-1\). Padding uses \(D_i>1/8\), hence \(C_i>\nu-4\). The resulting real envelope is

~~~math
t+1<M_r+1=\nu^r(\nu p-1)+\sum_{i<r}\nu^{r-1-i}C_i+1<\nu^{r+1}(p+1).
~~~

The last comparison was checked for \(\nu\in\{2.5,3.57455391,6,8\}\), \(0\le r\le 7\) and several starts \(p\ge 2\).

At \(\nu=6\) the real quantity \(M_r+1\) need not lie below \(6^{r+1}p\). For \(r=1\) and \(p=2\) one has \(M_1+1\approx 73.92>72\). The clean strict bound \(t+1<6^{r+1}p\) therefore depends on the integer envelope, as the note indicates by sending the reader to the integer paragraph.

## 3. Two-time-index identity

The two identities

~~~math
2y_n=\tfrac12+(-1)^i D_i\bigl(z-\tfrac12\bigr),\qquad
2y_{n-u_i+1}=L_i(z)
~~~

were checked on every retained sample of every strictly surviving rational prefix in the grids below. The first identity is the composition of the maps \(g_b(z)=f_b-d_b z\), each fixing \(1/2\). The second identity is the predecessor relation: a selected parent sample has a right predecessor one parent spacing earlier, of value \(H_b(z)\). Descending from depth \(i\) to depth \(i+1\) therefore subtracts \(2u_i-1\) original positions, which is exactly \(u_{i+1}-1\).

The slope of \(L_i\) is \(2D_i/b_i\), and \(L_i(f_{b_i})=h_2(i)\). Those two facts produce the error formula of §2. On the control \(x=51/125\), \(r=2\), the distances through index four are \(51,23,46,33,59\) over \(125\). Starting at zero, the first return is at time \(1\), the next return is at time \(3\), and index \(4\) already meets \(c_2\). The last sample at time \(3\) cannot be discarded.

## 4. Terminal missing samples

If the right run ends at \(l=v_i+(m-1)u_i\), then \(l\le t<l+u_i\). The one-step identity

~~~math
2y_{l+1}=1-2D_i\bigl(w-\tfrac12\bigr)=L_i\bigl(F_b(w)\bigr)
~~~

holds whenever index \(l+1\) exists. The two affine expressions agree at \(f_b\) because \(1-h_2(i)=D_{i+1}\), and both have slope \(-2D_i\).

If \(l<t\), the quiet hypothesis forces \(F_b(w)<h\). At remaining depth zero this is impossible, so a depth-\(r\) right singleton forces \(t=v_r\). If \(l=t\) and the remaining depth is positive, \(1/2\le w<h\) gives \(\lvert w-f_b\rvert\le d_b/2\). If \(l<t\), the two inequalities \(w<h\) and \(F_b(w)<h\) give \(\lvert w-f_b\rvert\le d_b/b\). In every case

~~~math
\lvert w-f_b\rvert\le d_b\,2^{-(t+1-l)}.
~~~

The midpoint realises equality: at \(x=1/4\), \(w=1/2\), one has \(\lvert w-2/3\rvert=1/6=d_2/2\). The subsequent Diophantine comparison remains strict because \(\lvert x-P/Q\rvert>Q^{-\nu}\) is strict. Expanding through the first \(m-1\) right steps then gives the same charge \(t+1<\nu v_i+C_i\). Odd terminal gaps \(t-l\) are included, since the argument uses only \(t+1-l\ge 1\).

## 5. Endpoint ties

The quiet inequality is strict. On the cycle of \(3/17\), the distances are \(3,6,5,7\) over \(17\), and \(7/17=c_2\). Replacing \(y_n<c_2\) by \(y_n\le c_2\) would allow indefinite survival. The same cycle shows that a sample may sit exactly on a finite level only as a hit.

Right samples include the midpoint \(w=1/2\). Odd denominators never produce \(y_n=1/4\), because that would require an odd multiple of the denominator to be divisible by \(4\). Even denominators do produce midpoints. In \(14{,}665\) strictly surviving prefixes with \(4\le d\le 64\), \(271\) contained a midpoint sample, and the root identities and terminal deviation bound held in every such case. Empty first runs, singleton right runs, termination before a further descent, and zero remaining depth all occurred on the rational grids and obeyed the same identities.

## 6. Integer congruences

The four printed powers are exact:

~~~math
2^{C_0}=\frac{243}2,\quad
2^{C_1}=\frac{3125}{128},\quad
2^{C_2}=\frac{4259571}{524288},\quad
2^{C_3}=\frac{50451970187565}{8796093022208}.
~~~

Thus \(C_2>3\) and \(C_i<3\) for \(i\ge 3\). The sequence remains strictly decreasing through depth \(8\). The auxiliary integers \(A_i=(6,4,3,2,2,\ldots)\) do **not** satisfy \(C_i<A_i\). They do satisfy \(C_i<A_i+1\). Combined with the strict real inequality \(v_{i+1}<6v_i+C_i\) and integrality of \(v_{i+1}\), this is enough for \(v_i\le B_i\). The root comparison is \(v_0<6p-1\), hence \(v_0\le 6p-2=B_0\).

The coarser envelope with every increment equal to \(6\) gives

~~~math
t+1\le 6^r\bigl(6p-4/5\bigr)-1/5<6^{r+1}p.
~~~

The printed values at depths zero and one, \(6p-1\) and \(36p-5\), match \(B_0+1\) and \(B_1+1\).

The congruence paragraph needs a local correction at depth two. The note writes, for every \(i\ge 2\),

~~~math
v_{i+1}\le 6E_i-6+3<6E_i
~~~

when \(v_i\le E_i-1\). That \(+3\) is legitimate only for \(C_i<3\), hence for \(i\ge 3\). At \(i=2\) one has \(C_2\approx 3.022>3\), but also \(C_2<4=u_2\). The same conclusions survive:

- if \(v_2\le E_2-1\), then \(v_3<6E_2-6+C_2<6E_2-2\);
- if \(v_2=E_2\), then \(v_3\equiv 0\pmod 4\) and \(v_3<6E_2+C_2<6E_2+4\), so \(v_3\le 6E_2\).

An exhaustive worst-case scan for \(2\le p\le 24\) and depths through \(8\) found no violation of the \(B\)-induction, the \(E\)-induction, or the early-stop alternatives \(t=l\) and \(t>l\). The displayed bound

~~~math
r\ge 2\quad\Longrightarrow\quad t+1\le 6^{r-2}(216p-32)+1
~~~

therefore stands, once the depth-two constant is written as \(4\) rather than \(3\).

## 7. Generic conversion

The product formula for \(c_r\) is exact. The remaining Mahler factors after \(1-a\) lose at most \(\sum_{m\ge 1}a^{2^m}\). The note writes \(\sum_{m\ge 1}a^{2m}\). The second sum is larger, and it still equals \(a^2/(1-a^2)\), so the displayed comparison

~~~math
0<\theta-c_r\le\frac{P_r}{2(1+a)}\,2^{-2s}<\tfrac12\,2^{-2s}
~~~

is correct. High-precision evaluation for \(0\le r\le 7\) confirmed the gap, the claimed majorant, and the older Moving bound \(2^{-2s}\).

The least dyadic \(s\ge L/2\) satisfies \(s<L\) for \(L>2\). A no-hit interval then obeys \(t+1<\nu(p+1)s^\alpha<\nu(p+1)L^\alpha\) with \(\alpha=\log_2\nu\). For every fixed \(0<\delta<\log_\nu 2\), a sufficiently large \(N\) therefore contains a hit below \(N\). The same conversion gives a hit for \(L=\kappa N^{\log_\nu 2}\) when \(\kappa\) is smaller than the stated start-dependent threshold. At \(\nu=6\) this replaces the Phase 86 cutoff \(\log_{36}2\) by \(\log_6 2\).

For polynomial tolerance the note takes disjoint windows \([p_0 K^j,p_0 K^{j+1})\) contained in \([0,N)\), with \(K=\lceil 2\nu L^\alpha\rceil\). Each such window is longer than the wait, so the count is at least \(\lfloor\log(N/p_0)/\log K\rfloor\). That is order \(\log N/\log\log N\). The precise liminf coefficient \(1/\alpha\) requires the two logarithms in \(\log N/\log\log N\) to be read in a compatible base; the order statement does not. The unused half-margin absorbs the two literal-head errors of Literal §2, which the reconstruction correctly treats as an input rather than a newly audited estimate. A hit means \(y_n\ge\theta-\varepsilon\), not \(\lvert y_n-\theta\rvert\le\varepsilon\).

## 8. PNT integral bound

The \(\ln 2\) specialisation reconstructs as a paper argument using the prime number theorem in the form \(\log\operatorname{lcm}(1,\ldots,m)=m+o(m)\). It is not a self-contained proof from first principles, and the note does not claim to be kernel-verified. The opening label is the correct one for the general wait: paper proof, conditional on the stated approximation inequality. The integral section should keep that distinction.

The kernel \(K(z)=3-z-2/z\) is nonnegative on \([1,2]\), vanishes at the endpoints, and has maximum \(3-2\sqrt2=e^{-\lambda}\) at \(\sqrt2\). The integral \(I_m=\int_1^2 K(z)^m\,dz/z\) equals \(A_m\ln 2+B_m/L\). Cauchy’s estimate on \(\lvert z\rvert=\sqrt2\) gives \(\lvert A_m\rvert\le(3+2\sqrt2)^m\). The coefficient of \(z^{-j}\) is divisible by \(2^j\), so \(B_m\in\mathbb Z\). Exact expansion for \(1\le m\le 8\) confirmed integral \(A_m\), integral \(B_m\), and the \(2^j\)-divisibility. The first values are \(A_1=3\), \(A_2=13\), \(A_3=63\).

The choice \(1/(\lambda-1)<d<\nu/(2\lambda)\) and \(m=\lceil d\log Q\rceil\) makes \(0<QLI_m<1/2\) eventually. The distance from \(QLI_m\) to the integer \(LA_m P+QB_m\) is then at least \(QLI_m\), so \(A_m\neq 0\) and

~~~math
\lvert\ln 2-P/Q\rvert\ge I_m/\lvert A_m\rvert>Q^{-\nu}
~~~

for every \(\nu>\mu\), where \(\lambda=\log(3+2\sqrt2)\) and \(\mu=2\lambda/(\lambda-1)\). Numerically \(\mu=4.62210083245\ldots\) and \(\log_\mu 2=0.45278602417\ldots\). Every exponent \(\nu>\mu\) is therefore available for the elementary wait, including \(\nu=6\). No claim is made at the endpoint \(\mu\).

The writeup sketches \(\log I_m=-\lambda m+o(m)\) by a neighbourhood argument and then lets the neighbourhood shrink. That argument is standard, but it is not expanded. The appeal to PNT is the same classical input already used in Literal. The Lean file `NormalityChecker/LogTwoLinearForms.lean` proves a weaker dyadic separation and is not a substitute for this all-denominator exponent. The section is therefore a paper specialisation using PNT, not a self-contained elementary proof and not a kernel proof.

Marcovecchio’s published bound remains a separate stronger input. It is not required for the elementary theorem. It is required for the concrete tolerance \(2^{-\sqrt N}\): that tolerance needs \(\delta=1/2<\log_\nu 2\), hence \(\nu<4\). One has \(\log_{3.57455391}2=0.54413974240\ldots>1/2\), while \(\log_6 2=0.38685280723\ldots<1/2\) and \(\log_\mu 2<1/2\). The elementary integral therefore does not reach \(2^{-\sqrt N}\).

## 9. Dispatch A1, independently

A1 asks for a candidate with one cutoff for all depths, the first left run charged once, and the envelope

~~~math
v_0=\nu p+D,\qquad v_{i+1}=\nu v_i+D\,2^i,\qquad D=3\nu+1,\qquad t+1\le v_{r+1}.
~~~

The geometry in A1.1 is confirmed: the first retained child sample is the return, and it transforms to a right value. Lengths zero and one satisfy \(v+um<\nu v+(3\nu+1)u\) for every \(\nu>2\). For a run of length at least two, the Moving denominator \(Q=2^{v+1}(2^{2u}-1)\) and the coarser error \(2^{-v-u(m-1)}\) give \(v+um<\nu v+(2\nu+1)u+\nu\), which is absorbed by \((3\nu+1)u\).

The recurrence solves as

~~~math
v_{r+1}=\nu^{r+1}(\nu p+D)+D\frac{\nu^{r+1}-2^{r+1}}{\nu-2}.
~~~

At \(\nu=6\), \(D=19\) and

~~~math
C_6=\frac{(3\cdot6+1)(6-1)}{6(6-2)}=\frac{95}{24}.
~~~

The candidate inequality \(t+1<6^{r+2}(p+4)\) holds for every \(r\ge 0\) and \(p\ge 2\), because

~~~math
6^{r+2}(p+4)-v_{r+1}=\tfrac14\,6^{r+1}+\tfrac{19}4\,2^{r+1}>0.
~~~

The same envelope is weaker than the reconstructed wait. For \(p=2\) and \(r=0\), A1 permits \(t+1\le 205\), while the integer reconstruction gives \(t+1\le 11\). For \(p=2\) and \(r=2\), A1 permits \(7684\), the bound \(6^{r+1}p\) gives \(432\), and the congruence bound gives \(401\).

A1.4 is the Moving conversion with the older gap \(2^{-2s}\). A1.5 is confirmed: the elementary cutoff improves from \(\log_{36}2\) to \(\log_6 2\); Marcovecchio’s Theorem 1.1(1) is the published strict inequality \(\mu(\log 2)<3.57455391\); and \(2^{-\sqrt N}\) is available from that input, not from \(\nu=6\) or from the elementary integral.

## 10. Finite replay

The reconstruction’s rational grid was repeated independently: odd \(3\le d\le 55\), \(1\le a\le(d-1)/2\), depths \(0\) through \(4\), and every strictly surviving prefix \([0,t]\) with \(0\le t\le 20\). There were \(5{,}610\) cases, including unreduced repetitions, of which \(616\) were early right terminations with \(l<t\) and \(205\) were full descents ending on a right singleton. The two identities, the denominator formula, the exact error, the expansion along a right run, and the terminal inequalities held in every case. These checks use no approximation hypothesis.

Hail replayed the independent checkers with `python3 -I -B` and `python3 -I -B -O` on Linux 7.0.0-43, Python 3.14.4. The two modes produced identical output. The midpoint checker exited \(0\). The geometry totals above matched on Hail. The finite certificates support only the finite identities and the stated case counts.

## 11. Required repairs

**R1 · Integer slack and depth two.** In the integer paragraph, replace the silent comparison \(C_i<A_i\) by the true statement \(C_i<A_i+1\), and record that the strict inequality \(v_{i+1}<6v_i+C_i\) then yields \(v_{i+1}\le B_{i+1}\). In the congruence paragraph, treat \(i=2\) separately: use \(C_2<4\) and the modulus \(u_2=4\). Keep \(+3\) only for \(i\ge 3\).

**R2 · Mahler remainder.** Replace \(\sum_{m\ge 1}a^{2m}\) by \(\sum_{m\ge 1}a^{2^m}\), and note that the larger geometric sum \(a^2/(1-a^2)\) is only a majorant.

**R3 · Integral labelling.** Keep the general wait conditional on the all-denominator inequality. Label the \(\ln 2\) integral as a paper specialisation using the prime number theorem. Either expand the neighbourhood estimate for \(\log I_m=-\lambda m+o(m)\), or cite Literal’s integral and record the sharper coefficient bound \(\lvert A_m\rvert\le(3+2\sqrt2)^m\). Do not describe that specialisation as self-contained or kernel-verified.

**R4 · Optional clarity.** State explicitly that \(t+1<6^{r+1}p\) is an integer conclusion, since \(M_r+1\) can exceed \(6^{r+1}p\). If the count is divided by \(\log N/\log\log N\), name the logarithm base. Update the reconstruction pin from `fb8d7fbe` to the identical source blobs at `90e2b497` if the note is reused as a phase record.

## 12. Limits

The reconstructed wait applies to any real with a uniform eventual all-denominator exponent \(\nu>2\). For \(\ln 2\), \(\nu=6\) remains available from the elementary integral and PNT, and every \(\nu>\mu\) is available from the same integral. Marcovecchio improves the admissible \(\delta\)-range only as a published external input. Krisman’s unrefereed smooth-denominator estimate is not used.

The argument gives no visit at the exact threshold \(\theta\), no positive density, no specified ternary digit, and no solution of LS-46. The reverse construction shows that prescribed finite run lengths are possible, but it does not produce numbers satisfying the all-denominator hypothesis with a common onset. Fixed prime support still supplies no uniform onset for the varying factors \(b_i+1\). The endpoint \(\delta=\log_\nu 2\) remains open. Cross-model review is not independent human peer review.

No claim of normality, nonnormality, strict upper discrepancy, or benchmark change follows from this review.
