# Phase 98 Package D · Independent cross-family adversarial review

**ACCEPT WITH MINOR NOTES · 0 Blocker · 0 Major · 5 Minor**

Reviewed commit `e57a8ceed946cad72aee742b0e0f03ff6a8ecd48`. This is an informed, cross-family adversarial review of Package D after comparison with the frozen D0 first pass and dispatch § D. Cross-model review is not independent human peer review. Finite checks cover only the tested inputs. All line numbers below refer to `notes/phase98/HalfThreshold/` unless a dependency is named.

The quantitative steering lemma, the strictly above one-half star discrepancy theorem for every real quadratic irrational and every horizon \(N\ge 3\), the GF-697 composition at the exact threshold \(1/2\), and the stated scope boundaries survive. Five minor repairs remain in the finite table, the write-up of Lemma D1, and the verifier's self-description.

| Component | Verdict | Reason |
|---|---|---|
| D1 | ACCEPT WITH MINOR NOTES | The irrationality bound, tent tail, Cauchy recursion, closed forms and bit counts check. The written recursion is incomplete at degree 1. |
| D2 | ACCEPT WITH MINOR NOTES | Trace signs, the middle term at time 2, both conjugate directions and all \(N\ge 3\) check. The 18-row table uses a coarser \(k\) than Theorem D2. |
| Scope-and-Bridge | ACCEPT | No \(2^N\) cap, no fixed \(\varepsilon>1/2\), BA-378 intact, no fixed-base digit-density transfer. D0 comparison is accurate. |
| Verifier | ACCEPT WITH MINOR NOTES | Isolated replay matches `expected.txt`. Negative controls fail closed. Two hygiene claims are looser than advertised. |

## Claimed theorems, restated

Fix a real quadratic irrational \(x\) with conjugate \(\bar x\), sign \(s=\mathrm{sign}(x-\bar x)\), a positive integer \(A\) such that \(Ax\) is an algebraic integer, and a norm-\(+1\) unit \(u>1\). Write \(T_k=u^k+u^{-k}\).

**Lemma D1.** Let \(\alpha\) be a real quadratic irrational with integral equation \(a_2\alpha^2+a_1\alpha+a_0=0\), let \(d\ge 1\) be fixed, and let \(c\ge 8\) be a fixed integer. Put \(C=a_2+\lfloor\sqrt{\Delta_\alpha}\rfloor+1\) and \(w=1/(cN)\). Then some integer \(q\) with \(1\le q\le M(\alpha,d,c,N)\) satisfies \(0<\{\alpha q^d\}<w\). The same search applied to \(-\alpha\) produces a fractional part in \((1-w,1)\). The explicit ceilings are \(M=2^{23} C c^6 N^6\) for \(d=2\) and \(M=3\cdot 2^{125} C c^{24} N^{24}\) for \(d=4\). Scanning with exact quadratic arithmetic costs \(O_{\alpha,c}(N^6(\log N)^2)\) bit operations for \(d=2\) and \(O_{\alpha,c}(N^{24}(\log N)^2)\) for \(d=4\).

**Theorem D2.** For every integer \(N\ge 3\), apply D1 to \(\alpha=2s A^2 x\) with \(d=2\) and \(w=1/(16N)\), take the least \(k\) making the conjugate error smaller than \(1/(16N)\), and set \(b_N=Aq(u^k+u^{-k})\). Then
\[
D_N(x;b_N)\ge D_N^\star(x;b_N)\ge\frac{\lfloor N/2\rfloor+1}{N}-\frac1{8N}>\frac12,
\]
with margin at least \(3/(8N)\) for odd \(N\) and \(7/(8N)\) for even \(N\). The output has \(O_x(N\log N)\) bits and is produced in deterministic polynomial time in \(N\), with no digit oracle for \(x\).

**Corollary D3.** Feeding the singleton lists \([b_N]\) for \(N\ge 3\) through GF-697 §4 yields one stateless binary polynomial-time permutation of the integer bases \(\ge 2\), with inverse at most \(2(b-1)\), whose first-failure index at the exact threshold \(1/2\) has logarithmic rate \(0\).

**Comparison.** The frozen D0 argument proves the same strict star bound by a multi-frequency Laurent polynomial whose square already has a norm-\(+1\) constant term, with no search over \(q\). D0 does not prove Lemma D1.

## D1 audit

**Irrationality bound, README 87–96.** Let \(a\) be a nearest integer to \(m\alpha\). Irreducibility makes \(m^2 P(a/m)\) a nonzero integer, so \(|m^2 P(a/m)|\ge 1\). Factoring \(P(X)=a_2(X-\alpha)(X-\bar\alpha)\) and using \(|a/m-\bar\alpha|\le 1/2+\sqrt{\Delta_\alpha}/a_2\) gives
\[
1\le m\|m\alpha\|\bigl(a_2/2+\sqrt{\Delta_\alpha}\bigr)< C m\|m\alpha\|,
\]
because \(C>a_2/2+\sqrt{\Delta_\alpha}\). The leading coefficient \(a_2\) is required for a non-monic equation. For the D2 choice \(\alpha=2s A^2 x\), the number \(A^2 x\) is an algebraic integer, so the equation of \(\alpha\) is monic. The constant satisfies \(C\ge 4\): a quadratic discriminant is \(0\) or \(1\) modulo \(4\), and the least nonsquare positive value is \(5\). Independent exact checks of \(\|m\alpha\|>1/(Cm)\) for seven monic and non-monic equations and \(1\le m\le 300\) all passed. Those finite checks do not prove the bound.

**Tent and Fourier tail, README 98–128.** The tent of width \(w=2r\) is the circular self-convolution of \(r^{-1}\mathbf 1_{[0,r]}\). Its coefficients are \(\widehat T(0)=r\) and \(\widehat T(h)=r e^{-2\pi i hr}\mathrm{sinc}^2(\pi hr)\), hence \(|\widehat T(h)|\le 1/(\pi^2 r h^2)\). Evaluation at the peak gives \(\sum_h|\widehat T(h)|=1\). With \(K=\lceil 8/r^2\rceil=32 c^2 N^2\) and \(\pi>3\),
\[
\sum_{|h|>K}|\widehat T(h)|<\frac{2}{\pi^2 r K}\le\frac{r}{4\pi^2}<\frac r{36}<\frac r4.
\]
The identity \(2/(9 r K)=r/36\) holds for every tested pair \(8\le c\le 32\), \(1\le N\le 40\).

**Weyl differencing, README 130–141.** Zero-extension on a contiguous subinterval of \(\{1,\dots,M\}\) and Cauchy–Schwarz produce
\[
|S_j|^2\le\frac2H+\frac{2(H-1)}H\max_{1\le a<H}|S_{j-1,a}|\le\frac2H+4\max|S_{j-1,a}|,
\]
using \(|I|+H-1<2M\) whenever \(1\le H\le M\). The conservative factor \(4\) is the form used in the induction. The sharper factor \(2\) also closes, but the printed proof does not need it.

**Parameters, final linear coefficient, induction, README 143–193.** The choice \(v_d=r/4\), \(H_j=\lceil 4/v_j^2\rceil\), \(v_{j-1}=v_j^2/8\) makes every \(1/v_j\) and every \(H_j\) an integer. After \(d-1\) forward differences with shifts \(1\le a_j<H_j\), the linear coefficient is \(m=d!\, h\prod_{j=2}^d a_j\in\mathbb Z\setminus\{0\}\). The geometric bound and \(\|m\alpha\|>1/(C|m|)\) give \(|S_1|<v_1\) on every contiguous subinterval, because the sums remain normalized by \(M\). Upward induction yields \(|S_d|\le r/4\) for every mode \(1\le|h|\le K\). The tent average is then strictly larger than \(r/2\), so some \(q\in\{1,\dots,M\}\) hits the open window.

**Closed forms and complexity, README 195–206.** Direct substitution recovers \(M/C=2^{23}c^6 N^6\) for \(d=2\) and \(M/C=3\cdot 2^{125}c^{24}N^{24}\) for \(d=4\). At the D2 constants this is \(2^{47} C N^6\) and \(3\cdot 2^{245} C N^{24}\). Each candidate test uses only integer square roots and comparisons of \(O(\log N)\)-bit integers, hence \(O((\log N)^2)\) schoolbook bit operations. The honesty note is correct: a rigorously polynomial search of degree \(6\) or \(24\) with these leading constants is not a practical exhaustive scan. The lemma is a paper proof, not a Lean theorem.

**Exact quadratic comparisons, README 202–204.** For \(\beta=(P_0+\sigma\sqrt{D_0})/Q\) with \(D_0\) nonsquare, the floor formulae using \(S=\lfloor\sqrt{D_0}\rfloor\) are correct because \(P_0,S,Q\) are integers and the enclosing interval has length \(1/Q\). The subsequent tests of \(0<\{\beta\}<1/W\) and \(1-1/W<\{\beta\}<1\) isolate \(\sigma\sqrt{D_0}\) and square only after the necessary sign checks. An independent enclosure of \(1{,}071\) floors, including negative multipliers, agreed with the formula.

## D2 audit

**Trace pairing, README 247–274.** Norm \(+1\) gives \(\overline{z^m}=z^{-m}\), so \(\mathrm{Tr}(Ax z^m)\in\mathbb Z\) and \(M_{i,m}=(Aq)^i(xz^m+\bar x z^{-m})\in\mathbb Z\). Pairing \(r\) with \(i-r\) produces the conjugate error with sign \(s\). For odd \(i=2j+1\) there is no middle term, every summand is positive, and
\[
0<|\delta_i|\le\frac12(2Aq)^i|x-\bar x|z^{-1}<|x-\bar x|(2Aq)^N/z<1/(16N)
\]
once \(A_0(T_k-1)>16N\sqrt{\Delta_0}(2Aq)^N\). The last inequality uses \(z>T_k-1\). The squared integer form and the coarser sufficient threshold \(T_k\ge 16N\Delta_0(2Aq)^N+2\) are both valid.

**Middle term at time 2, README 276–293.** Expansion of \((z+z^{-1})^2\) retains \(2A^2 q^2 x\). Steering \(\{2s A^2 q^2 x\}\) into \((0,1/(16N))\) places that residual on the same side of \(\mathbb Z\) as \(\delta_2\). The two contributions add without cancellation and satisfy \(0<|\eta_2|<1/(8N)\). This holds for every \(N\ge 3\), including \(N=3\) and \(N=4\).

**Star discrepancy, both signs, all horizons, README 295–318.** The designated set \(\{2\}\cup\{1,3,\dots,2\lfloor N/2\rfloor-1\}\) has size \(\lfloor N/2\rfloor+1\) and excludes time \(0\). For \(s=+1\) every designated sample lies in \((0,1/(8N))\), so the star supremum at \(u=1/(8N)\) gives the claimed lower bound. For \(s=-1\) every designated sample lies in \((1-1/(8N),1)\), so the complementary interval \([0,1-1/(8N))\) contains at most \(N-\lfloor N/2\rfloor-1\) samples and the same numerical bound follows. Odd \(N\) yields \(1/2+3/(8N)\); even \(N\) yields \(1/2+7/(8N)\). At \(N=3\) the floor is \(5/8\); at \(N=4\) it is \(23/32\). The hypothesis \(N\ge 3\) is sharp for this mechanism because time \(2\) is absent from a length-\(2\) orbit.

**Bit length, README 320–323.** Since \(q=O_x(N^6)\), one has \(\log_2(2Aq)=O_x(\log N)\). The selected trace satisfies \(T_k=O_x\bigl(N(2Aq)^N\bigr)\), hence \(k=O_x(N\log N)\) and \(\ell(b_N)\le 6N\log_2 N+O_x(N)\). The displayed minimality upper bound on \(T_k\) held on the independently reconstructed \(\sqrt2\) witnesses at \(N\in\{3,4,5,8,16\}\).

**Independent orbit checks.** Direct floors of \(b^i x\), without the trace formula, confirmed the designated windows and a certified star lower bound strictly above \(1/2\) on the 18 table sources, on the 14 short-horizon sources, and on additional horizons \(N=6,7\) for both roots of \(x^2-2\), \(2x^2-1\), \(x^2-x-1\), \(2x^2-2x-1\), together with \(\sqrt5\). Trace-floor identities matched for the short horizons. These are finite certificates only.

## Scope, D0 comparison, and GF-697

**D0 comparison, README 208–226 and D0-blind.** D0 chooses a least \(m\) so that \(U_{2m}\ge 8N\Delta A^2+1\), builds a \((2\Delta+2)\)-term odd-frequency polynomial with \([Z^0]f_N^2=U_{2m}\), and places the time-\(2\) residual on the same edge with window \(1/(4N)\) and no search over \(q\). The six printed rows, both roots, and bit lengths \(1862,1992,1656,1794,10380,11029\) match D0-blind. D0 is the faster generator and does not supply Lemma D1. D1+D2 supplies the two-term base and the degree-\(4\) steering statement. Both proofs give \(O_x(N\log N)\) bits and a horizon-dependent margin above \(1/2\).

**GF-697 §4, README 328–343.** Empty lists at \(N=1,2\) are allowed. The slot \(s_u=2u\,2^{\lceil\sqrt N\rceil}\) is even and at least \(4u\). Horizons beyond \(\ell(V)^2\) cannot contribute a slot \(\le V\). Instantaneous star failure above \(1/2\) transfers to extreme and persistent scans. The inverse bound \(\pi^{-1}(b)\le 2(b-1)\) is the GF-697 bound. The comparison \(0<1/2\le I(1/2)\) is the already recorded estimate \(I(\varepsilon)\ge 2\varepsilon^2\). The finite schedule check on \(\sqrt2\) through slot \(96\) is a finite certificate of the combinatorial interface, not a proof of the asymptotic compiler.

**Scope boundaries, README 25–31 and 359–367.** Both generators emit \(\Theta_x(N\log N)\) bits, so neither solves the \(b\le 2^N\) two-gap relation. The margin \(1/2+\Theta(1/N)\) defeats the exact threshold \(1/2\) and does not give any fixed \(\varepsilon>1/2\). BA-378 still forbids a vanishing even constant term: D2 has \([Z^0](Z+Z^{-1})^2=2\), and D0 has \(U_{2m}\ge 6\). A nonzero residual may still lie close to an integer on the aligned side. The bases \(b_N\) diverge, so the construction gives only an upper bound on a failing base at each horizon. Phase 88 SharedFibre is a fixed-base theorem. No benchmark status in BC-01…BC-50, BF, EOP or OB changes. The two \(N=100\) height-capped GF-708 surrogates have true star discrepancy below \(1/2\), which is the correct contrast with the uncapped construction.

## Findings

**m1 · The 18-row table is not the output of Theorem D2's least-\(k\) rule.** README 224, 387–392; verify.py 322–338, 809. Theorem D2 selects the least \(k\) with \(A_0(T_k-1)>16N\sqrt{\Delta_0}(2Aq)^N\). The 18 printed rows call the coarser candidate threshold \(T_k\ge 128 N D(2Aq)^N+2\). Both choices make the conjugate error small enough, and both families of bases satisfy the star bound. The printed pairs \((k,\ell(b_N))\) are nevertheless larger. For \(\sqrt2\) at \(N=16\), the theorem rule gives \((k,\ell)=(54,145)\), while the table prints \((55,147)\). All 18 rows differ in the same direction. The short-horizon table already uses the exact rule.

Resolution test: regenerate the 18 rows with the exact threshold, or label the present table as a coarser sufficient certificate and stop quoting those bits as the output of Theorem D2.

**m2 · Lemma D1 claims every fixed degree \(d\ge 1\), but the written recursion starts at \(d\ge 2\).** README 70, 147–150. For \(d=1\) the loop from \(j=d\) down to \(2\) is empty, so \(v_1\) is never defined by \(v_{j-1}=v_j^2/8\). The linear-sum argument still works if one sets \(v_1=r/4\) and \(M\ge C K/v_1\). Dispatch § D requires only \(d=2\) and \(d=4\), both of which are completely written.

Resolution test: either restrict the lemma to \(d\ge 2\), or add the degree-\(1\) initialization and the corresponding search ceiling.

**m3 · The verifier module docstring still says six negative controls.** verify.py 17, 694, 758; README 400. The driver runs seven controls and prints `count=7`. Control 7 is a direct endpoint rejection rather than a `reject(...)` wrapper, but it is fail-closed.

Resolution test: change the two docstring sentences from six to seven, or drop the unused count.

**m4 · The README says the zero-float claim is checked by AST, but `verify.py` never inspects its own syntax tree.** README 373; verify.py 1–26, 765–883. An independent AST walk of the committed source found no floating or complex literals, no `float` or `complex` constructors, and no `assert` statements. True division occurs only on `Fraction` values. A scratch mutation that inserted an unused float literal still reproduced `expected.txt`. Runtime replay therefore does not enforce the advertised AST check.

Resolution test: add an AST scan to the verifier, or rephrase the README sentence as an external hygiene check.

**m5 · The D1 tail stage tests a slack consequence of the printed Fourier bound.** verify.py 266–271; README 119–126. The script replaces \(\pi^2\) by \(9\) and checks only \(2/(9 r K)<r/4\). With \(K=8/r^2\) that surrogate equals \(r/36\), so the test still passes if the lower bound \(9\) is weakened to \(8\). The paper chain through \(r/(4\pi^2)<r/36<r/4\) remains correct. The implemented check does not pin the constants used in that chain. Weakening the surrogate to \(1\) does fail.

Resolution test: assert the exact identity \(2/(9 r K)=r/36\), or compare the tail against \(r/36\) rather than \(r/4\).

## Surviving finite replay

The four package files match their Git blobs, with zero CR bytes and no private, host or local paths. Byte counts and SHA-256 digests are \(40{,}047\) / `35d35075…e217f7` for README, \(38{,}187\) / `e05ce6af…ce17b7` for verify.py, \(3{,}621\) / `d28f98be…c0d93d` for expected.txt, and \(19\) / `d60f352d…85418c` for `.gitattributes`.

In an isolated scratch directory, `python -I -B verify.py` and `python -I -B -O verify.py` both exited \(0\) with empty stderr and stdout identical to `expected.txt` (\(3{,}621\) bytes, SHA-256 `d28f98be3839b3560e33477bc43e8527cc37f06fa2a5eeff9eec80c640c0d93d`). The same byte match was obtained with a second local interpreter and with an independent Linux replay of `python3 -I -B` and `python3 -I -B -O`.

Scratch mutations that altered the \(d=2\) closed form, the steering width, the star threshold, a negative-control tag, the horizon guard, a D0 bit length, the constant \(C\), the designated index set, or the Cauchy factor all failed closed in both modes. Those mutation results cover only the listed edits.

## Evidence labels

Lemma D1, Theorem D2 and Corollary D3 are paper proofs. They are not Lean kernel-verified. The numerical tables and the verifier output are finite certificates for the listed inputs only. No statement here changes a fixed-base normality verdict or a benchmark status.

Cross-model review is not independent human peer review. Finite checks cover only tested inputs.
