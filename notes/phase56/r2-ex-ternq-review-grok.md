# R2-Ex-TernQ-Grok review of W2-Ex-TernQ

**Reviewer.** R2-Ex-TernQ-Grok (`grok-4.7`), cross-provider adversarial review of Wave II exchange lane `W2-Ex-TernQ` (`gpt-6.2-sol`).

**Audited files.** [Lane note](w2-ex-ternary-norm-carry-sol.md) and [verifier](../../scripts/phase56_w2_ex_ternary_q_sol.py). Cross-read against [Wave I](w1-ternary-quadratics-astra.md), [R1-TernQ-Grok](r1-ternq-review-grok.md), and the cited declarations in `NormalityChecker.SimpleNormalityKernel`, `NormalityChecker.GlobalArithmeticBounds`, and `NormalityChecker.ClassicalDigitBounds`.

**Status.** Cross-provider AI review is not independent human peer review. It does not change an evidence label, a registration, or a benchmark status. No file other than this review was edited. No commit, push, Lean build, or Hail run was performed.

## Verdict

**Accept.**

No Critical, Major, Minor, or Nit defect. The four-root square test keeps the prefix cross term and the quadratic error \(z^2/h\). The same-cut lift, the caps \(939\) and \(960\), the joint-omission argument, and the control \(28\cdot 2^k\) re-derive. Both verifier modes replay the published bytes. OB-02 stays **Open**.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

None.

## Replay

Windows, CPython 3.13.13 (Anaconda, MSC v.1942 64-bit), raw `subprocess` capture. A shell text redirect was not used. Both

```text
python -I -B scripts/phase56_w2_ex_ternary_q_sol.py
python -I -B -O scripts/phase56_w2_ex_ternary_q_sol.py
```

exited 0. Stdout was byte-identical ASCII, 1060 bytes, and stderr was empty. This review did not repeat the note's Hail run.

- Script SHA-256 — `91ccd04ce9199180624ade2f40205c97b025d2c9c8d86eee6269a487a5d81893` (17,237 bytes, LF, zero CR)
- Stdout SHA-256 — `b36a4762fb0c8a44ce91d2edd4c5d1e9e5edd955f76b41140a642ff725e59634`
- Empty stderr SHA-256 — `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

These are the hashes printed in the note. An independent `ast` walk found zero `ast.Div`, zero `ast.Assert`, and zero float constants. The embedded audit reports 9 rejected syntax mutations. A separate census, using a breakpoint evaluation rather than the verifier's sweep, reproduced every printed minimum.

| Root | broad, fine, run 0, run 2, extra |
|---|---|
| \(\varphi\) | 38, 43, 3, 3, 54 |
| \(\sqrt2\) | 63, 67, 5, 4, 11 |
| \(\sqrt5\) | 80, 83, 8, 7, 2 |
| \(\sqrt8\) | 15, 20, 0, 0, 44 |

The run-restricted dictionaries have 28 and 27 words. The Thue–Morse control is rejected at 140, 191, 276, and 62 cuts, with first depths 24, 15, 18, and 63. The golden witness is the Wave I fraction with denominator \(3^{48}\). The sparse control reports 15 opposite pairs and 8 eligible cuts inside depth 4096.

## 1. Four-root square residue

For \(t\) the larger root of \(X^2+BX+C\), \(D=2t+B\), \(q=3^n\), and \(h=q^2\), the identity \(M^2\equiv 2qPV+V^2\pmod h\) is true for every base-3 floor sequence. The polynomial content is the mixed term. For \(d=2,5,8\) it equals \(dq^2-P^2\). For \(\varphi-1\) the floor is \(q^2-P^2-M-1\). A separate integer-square enclosure, at a scale \(3^{n+40}\), pinned that integer or floor at \(n=1,2,14,18,24\) on all four rows, together with \(0\le V<q\) and the cross term. The verifier's own enclosure runs through \(n=2047\) and passed on replay.

On a cut with next digit 0, \(0<v<1/3\) and \(w=Dv-v^2/h\). The closed arcs \([52,73]/100\), \([39,67]/100\), \([5,45]/100\), and \([1,11]/100\) pull \(w\) into the corresponding \(J\). Integer comparison of \(D^2\in\{5,8,20,32\}\) gives, for each row,

\[
D/9<\inf J,\qquad \sup J<2D/9-1/729,\qquad D/3<1+\inf J.
\]

The last bound keeps \(w\) out of \(J+1\), including for \(\sqrt8\), where \(D/3<1.89\). Thus \(1/9<v<2/9\), so the digit at \(m+2\) is 1. The same brackets give the low-flag margin at gap 1 and the high-flag margin at gap 2. A gap of 3 or more is impossible once \(v>1/9\). The pattern `20` forces the balanced digit \(-1\) for any real, by the floor recurrence, so the flag reading applies to all four roots.

### The quadratic error

\[
\frac{(M_0+z)^2-M_0^2}{h}-\lambda z
=z\Bigl(2\Bigl(\frac{M_0}{h}-t\Bigr)+\frac{z}{h}+(2t-\lambda)\Bigr).
\]

The triangle inequality replaces the first two summands by the distances of the two endpoints. The second distance contains \(z/h\), so the product contains \(z^2/h\). Both endpoints lie in the genuine depth-\(n\) cylinder, and the slope brackets give \(0<2t-\lambda<10^{-8}\) on every row. With \(Z=19682\),

\[
\frac{2Z}{3^{14}}+\frac{Z}{10^8}
=\frac{2015269197929}{239148450000000}
<\frac{9}{1000},
\]

\[
\frac{2Z}{3^{18}}+\frac{Z}{10^8}
=\frac{5780805032249}{19371024450000000}
<\frac{3}{10000}.
\]

The depth-18 slack is \(30502302751/19371024450000000\). The same absolute error is smaller than half a period on the circles of length 1 and 2, so one trim serves both. The half-open trimmed census is a lower bound on the closed arcs. The minima 38, 63, 80, and 15 therefore support the caps \(986^k\), \(961^k\), \(944^k\), and \(1009^k\). For \(\sqrt8\) the run-restricted counts are 0, as stated; the cap uses the unrestricted count 15.

## 2. Same-cut lift and joint omission

For \(y=2x+K\), the floor carry \(c=\lfloor 2\{hx\}\rfloor\) lies in \(\{0,1\}\) and \(c^2=c\). Expanding \(F_y(2X+K)=4F_x(X)\) gives

\[
Q_y(M_y)=4Q_x(M_x)+c(4M_x+2Bh)+c,
\]

so \(Q_y(M_y)\equiv c\pmod 2\). Both companions have \(B_y=0\), so \(Q_y(M_y)\equiv M_y^2\pmod h\). Since \(h\) is odd, these two residues determine \(Q_y(M_y)\) modulo \(2h\). At a `20` cut, \(0<w=Dv-v^2/h<D/3<2\), hence \(w=2-s\) with \(s=(Q_y(M_y)\bmod 2h)/h\).

The added \(w\)-arcs for \(\sqrt5\) and \(\sqrt8\) lie strictly between \(D/9\) and \(2D/9-1/729\), and they are strictly disjoint from the primary \(w\)-preimages. Trimming by \(3/10000\) on the period-2 circle is the depth-18 error. Every translation loses at least 83 and 2 suffixes for \(\sqrt5\), and at least 20 and 44 for \(\sqrt8\). The sets are disjoint, so the losses add: \(1024-83-2=939\) and \(1024-20-44=960\).

The twelve-trit counts \(3870\) and \(3817\) use the same addition. A primary hit kills the four outer completions of the following two trits, and a new hit kills one `2000` word. The preimage is trimmed in the \(r_x\) coordinate by the full depth-18 error, which is the right margin under multiplication by 4. On `2000`, the companion digits at \(m+1\) and \(m+2\) are 0, while \(r_y=\{4r_x\}\) in the companion arc forces the second of those digits to be 1.

The six legal carry rows partition the nonzero balanced digits of \(x\) into the ordinary ones of \(x\) and the ordinary ones of \(y\). Digit 1 of \(x\) is \(|\tau|>1/3\). Digit 1 of \(y\) is \(1/6<|\tau|<1/3\), including the range where the nearest-integer carry \(\delta\) is \(\pm1\). Joint omission forces \(|\tau|<1/6\) at every late place, hence every later balanced digit is 0, hence \(x\) is rational. The two members of either pair cannot both omit 1. One member still might. Adding the two Wave I window bounds gives

\[
0\le S_x(N)-H_x(N)-H_y(N)\le 6+4\bigl(1+\lfloor\log_2 N\rfloor\bigr).
\]

Ridout remains external input, used only for finiteness of misses and for \(j-i=o(i)\) on the root that still carries the ones.

## 3. The control \(28\cdot 2^k\)

The word with a 2 at each \(m_k=28\cdot 2^k\) is irrational because the gaps double. Its carry is 1 exactly where the next digit is 2, so the balanced digits are \(+1\) at \(m_k-1\) and \(-1\) at \(m_k\). An independent reconstruction through position 224 reproduced those eight nonzero places and no others. For each successive pair and all four polynomials, \((Q_j-1)\bmod 3^{g+1}=3^g\). The \(B\) and \(C\) terms vanish because the earlier index is at least 1, and \(-2\cdot 3^g\equiv 3^g\pmod{3^{g+1}}\) because the signs alternate.

Every `20` cut is one of these even positions. The square residue is \(4S+4/3^{m_k}\). The strict bound \(S<3^{1-28}\) gives a residue below \(16/3^{28}\), and \(6400<3^{28}\) gives \(4r<1/100\). The value sits outside all four primary arcs and outside both companion arcs. The cuts \(n=14\cdot 2^k\) are infinite and begin at 14. The long balanced gaps satisfy \((j-i)/i\to 1\), so they violate the sublinear Ridout restriction. The exact mixed-term identity is rigid: dividing by \(q^2\) and passing to the limit forces the quadratic. The arc test is not. OB-02 remains open because the genuine branch is not forced into a charged cylinder.

## 4. Wave III specification

`wordAt 3 1 x n` is the digit at paper position \(n+1\), since `shift` extracts \(\{3^n x\}\) and the length-1 word multiplies by 3. The cited line `SimpleNormalityKernel.lean` line 65 matches. The carry \(c_n=\lfloor 2\cdot 3^n x\rfloor-2\lfloor 3^n x\rfloor\) equals \(\lfloor 2\{3^n x\}\rfloor\in\{0,1\}\) for every real \(x\). The digit relation \(e=2a+c_{n+1}-3c_n\) is the floor recurrence. The six surviving rows are the ones in the note: upward flips are \((a,e)=(0,1)\), downward flips are \((2,1)\), equal carries give an even doubled digit, constant carry 0 allows \(\{0,1\}\), and constant carry 1 allows \(\{1,2\}\).

The telescoping count \(F_0-F_2=c_N-c_0\) is exact at \(N=0\) and for positive \(N\). The smaller count is \(\lfloor M/2\rfloor\). A one-orientation suffix flips at most once, so infinitely many flips produce both orientations. Thus both outer digits recur in \(x\) exactly when 1 recurs in \(2x\). Full alphabet recurrence also requires 1 in \(x\).

Now \(2\cdot\texttt{goldenRatio}=1+\sqrt5\) and \(2\sqrt2=\sqrt8\). Integer translation preserves words. The lemma `wordAt_add_int` is private at `GlobalArithmeticBounds.lean` line 3370, and `goldenRatio` is defined at `ClassicalDigitBounds.lean` line 1693. The initial carries are \(c_0(\varphi)=1\) and \(c_0(\sqrt2)=0\), so the odd-numbered companion ones select 2 and then 0 respectively. The specification matches the code it names.

## 5. Evidence labels

Sections 1–3 of the lane note, apart from the Ridout paragraph and the finite censuses, are **Paper proof**. The dictionary minima, the Thue–Morse rejection counts, the eight sparse cuts inside depth 4096, and the mixed-term enclosures are **Finite certificate**. Finiteness of missed high flags and the sublinear gap law are **External input**, as labeled. The statement that a named root meets its charged arc infinitely often, and OB-02 in full, stay **Open**. No benchmark status is changed. The note's sentence that cross-model review is not independent human peer review is accurate.
