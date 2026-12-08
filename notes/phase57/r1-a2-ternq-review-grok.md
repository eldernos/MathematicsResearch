# R1-A2-TernQ-Grok review of W1-A2-TernQ

**Reviewer.** R1-A2-TernQ-Grok (`Grok 4.7`), cross-provider review of `W1-A2-TernQ` (`Astra xhigh`) on `research/phase-57-classical-digit-distribution`.

**Audited files.** [Lane note](w1-a2-ternary-square-astra.md) and [verifier](../../scripts/phase57_w1_a2_ternary_astra.py). Read only. The Phase 56 arc \([5,45]/100\) for \(\sqrt5\) was read from [Phase 56, §1](../phase56/w2-ex-ternary-norm-carry-sol.md). No other repository file was edited. No commit.

**Status.** Cross-provider AI review is not independent human peer review. It does not change an evidence label, a registration, or a benchmark status. `OB-02` stays **Open**.

## Verdict

**Accept.**

No Critical, Major, or Minor defect. The coordinator slack \(1/180\), the implication (2) at every \(m\ge4\) on all four outer branches, the excess \(65/162\), and the mod-3 count \(1/96\) re-derive in exact arithmetic. An independent integer scan agrees with the finite certificate, and both replay modes reproduce the stated digests on Windows and on Hail. Two Nits are below.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

**N-1.** In §2 the clause “force \(S_m>1/2\) because \(S_m\ge4/9\)” omits the appeal to (2). The diagonal contribution \(4/9\) equals \(1/2-1/18\), so that lower bound by itself sits below \(1/2\). The chain that actually proves the claim is the one used for \(65/162\): if the next two digits are outer and \(S_m\le1/2\), then \(r_m=S_m\in[4/9,1/2]\), contradicting (2). Hence \(S_m>1/2\), and the excess over the diagonal exceeds \(1/18\). The next sentence already records that excess. The inequality stands.

**N-2.** The reflected six-digit paragraph invokes the four forward square comparisons for the wider interval \(729[j-1/20000,j+1/20000]/D\). Those comparisons do contain that interval. Placing \(v\) inside it uses the tail: \(v^2/h<3^{-12}<1/20000\), so \(v>(j-1/20000)/D\). The integer \(3^{12}=531441>20000\) is the missing line. The forward argument already displays its own tail.

## Replay

Windows CPython 3.13.13 and Hail Linux CPython 3.14.4 each ran

```text
python -I -B scripts/phase57_w1_a2_ternary_astra.py
python -I -B -O scripts/phase57_w1_a2_ternary_astra.py
```

On Hail the same source bytes were written to a temporary file and removed afterward. All four runs finished with empty stderr and byte-identical stdout: 660 bytes, 10 LF, zero CR.

- Script SHA-256 — `0fa0d2e97b1db6203de2653b2b1249f605480f322b5aba38fd0a27e63f76ad5f` (13,002 bytes, 329 LF, zero CR).
- Stdout SHA-256 — `b9bd5e424536c1b25ad3c07bc8b961b7c46d6144f7d1f7edbc73ee2854905e48`.
- Empty stderr SHA-256 — `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

These are the digests printed in the note. An independent `ast` walk of the script source found zero `ast.Assert`, zero `ast.Div`, zero `float` or `complex` constants, and zero `float` or `complex` names or attributes. The same walk rejects all eight embedded mutations. The certificate lines agree with a direct count of the loops: \(1{,}092=\sum_{m=1}^{6}3^m\) words, \(8{,}320=4\cdot64\cdot65/2\) interval rows, \(41{,}472=3^3\cdot2^6\cdot3\cdot2\cdot4\) prefix congruences, \(8\cdot256\) diagonal cylinders, 18 dyadic cuts, and the printed control sizes 509 and 11,725.

A separate integer recurrence for \(\sqrt5\), cross-checked at every depth by `isqrt(5h^2)`, reproduced the single deep hit and the two-trit census. Reimplementing the column recurrence and formula (7) on all \(41{,}472\) three-trit prefixes matched the carry modulo 8, including every early trit in \(\{0,1,2\}\) and the integer part \(a_0=2\).

## 1. Coordinator deduction

For \(\sqrt5\), \(D=2\sqrt5\) and \(D^2=20\). The Phase 56 arc \([5,45]/100=[1/20,9/20]\) puts \(w_m\) in a translate of \(J=[11/20,19/20]\). The three comparisons in the note are the Phase 56 tests for that arc. Squaring gives them:

\[
\frac{20}{9}<\frac{961}{400},\qquad
\frac{20}{81}<\frac{121}{400},\qquad
13871^2<20\cdot3240^2.
\]

The first is \(D/3<1+11/20\). The second is \(D/9<11/20\). The third is \(19/20<2D/9-1/729\). For \(h\ge81\) and \(v<1/3\), one has \(v^2/h<1/(9h)\le1/729\). The map \(v\mapsto Dv-v^2/h\) is increasing, so \(v\ge2/9\) forces \(w>2D/9-1/729>19/20\). Combined with \(w<D/3\), the only surviving translate is \(J\) itself, and \(1/9<v<2/9\). Thus \(a_{m+1}=0\) forces \(a_{m+2}=1\).

On the column side, \(i\ge3\), \(a_i=2\) and \(m=2i-2\ge4\) put the diagonal value 4 at column \(m+2\), with weight \(1/9\). The stated hypotheses \(W_{m+1}(m)=0\), \(W_{m+2}(m)=4\) and \(0\le E\le1/180\) give

\[
\frac49\le S_m\le\frac49+\frac1{180}=\frac9{20}<1,
\]

because \(9/20-4/9=1/180\). There is no wrap, so \(r_m=S_m\in[4/9,9/20]\subset[1/20,9/20]\). Equality is allowed: at the upper end, \(w=11/20\) and \(D/9<11/20\) still forces \(v>1/9\); at the lower end, \(w=5/9\) lies inside \(J\). The slack \(1/180\) is exactly the distance from the diagonal \(4/9\) up to the old endpoint \(9/20\). The deduction holds as written.

## 2. The interval \([4/81,1/2]\) at every \(m\ge4\)

The four outer pairs \((a_{m+1},a_{m+2})\) are \((0,0)\), \((0,2)\), \((2,0)\) and \((2,2)\). They are the open intervals \(j/9<v<(j+1)/9\) for \(j\in\{0,2,6,8\}\). Each such \(j\) is even, so \(j/2\) is an integer. Since \(D<9/2\), the coefficient \(D/9-1/2\) is negative. The lower bound of \(w-j/2\) is therefore smallest at \(j=8\), and the upper bound is largest at \(j=0\):

\[
\frac{8D}{9}-4-\frac{64}{81h}
<w-\frac j2<
\frac D9-\frac1{81h}.
\]

The left subtraction is \((8/9)^2/h\), and the right subtraction is \((1/9)^2/h\). Both branches with \(a_{m+1}=2\), namely \(j=6\) and \(j=8\), lie inside this uniform enclosure, as do both branches with \(a_{m+1}=0\). The lower endpoint \(\alpha\) lies in \((-1,0)\) and the upper endpoint \(\beta\) lies in \((0,1/2)\), so

\[
r_m\in[0,-\alpha)\cup(1-\beta,1).
\]

The closed gap \([-\alpha,1-\beta]\) is avoided. For \(m\ge4\) the dangerous left endpoint is \(h=81\), and \(D>447/100\) gives

\[
4-\frac{8}{9}\cdot\frac{447}{100}+\frac{64}{6561}
=\frac{5974}{164025}
<\frac4{81},
\]

with slack \(2126/164025\). The dangerous right endpoint is the large-\(h\) limit: \(1-D/9>1/2\) because \(20<(9/2)^2\). The positive tail \(1/(81h)\) moves that endpoint further above \(1/2\). Hence \([4/81,1/2]\) lies in the open gap, and equality at either published endpoint is covered.

The same comparison was repeated branch by branch, not only through the uniform endpoints. With the enclosure \(4472135954999/10^{12}<D<4472135955000/10^{12}\), each \(j\in\{0,2,6,8\}\) at each \(m\in\{4,5,6,7,8,9,10,11,12,13,20,100\}\) has upper proxy strictly below \(1/2\) and, when its lower proxy is negative, absolute value strictly below \(4/81\). The \(m=4\) case is the tightest left endpoint.

On the genuine expansion the same implication holds at every cut \(4\le m\le32766\): whenever \(r_m\in[4/81,1/2]\), the next two digits contain a 1. There are \(3{,}285\) such cuts with \(a_{m+1}=0\) and \(3{,}297\) with \(a_{m+1}=2\), and the second digit is 1 in every one of them. The first two witnesses are \((m,a_{m+1},a_{m+2})=(4,0,1)\) and \((8,2,1)\). No cut in this range has both following digits outer while \(r_m\) lies in the closed interval.

The six-digit test is the same square comparison. For \(0<w<D<9/2\) and \(r_m\le1/20000\), the integer \(j=\lceil w\rceil\) lies in \(\{1,2,3,4\}\): the translate \(j=5\) would require \(w\ge5-1/20000>D\). Then

\[
\frac{j-1/20000}{D}<v<\frac{j+3^{-12}}{D},
\]

because \(w=Dv-v^2/h\) and \(v^2/h<3^{-12}\). For \(k=163j\) and each \(j=1,2,3,4\),

\[
20k^2<\bigl(729(j-1/20000)\bigr)^2
\quad\text{and}\quad
\bigl(729(j+3^{-12})\bigr)^2<20(k+1)^2.
\]

The verifier’s wider upper cap \(1/20000>3^{-12}\) also clears \((k+1)\sqrt{20}\). Thus \(163j<729v<163j+1\). The six-trit words of \(163,326,489,652\) are \(020001\), \(110002\), \(200010\) and \(220011\), and each contains a 1. The value \(r_m=0\) is included, since \(w\) is then the integer \(j\) and \(v>j/D\).

For the reflection \(y=3-\sqrt5\), the unwrapped value is \(Dv+v^2/h=j+r_m(y)\) with \(0\le j\le4\). For \(j\ge1\), the tail bound \(v^2/h<3^{-12}<1/20000\) puts \(v\) inside \(((j-1/20000)/D,(j+1/20000)/D)\), which the same four comparisons send into \((163j,163j+1)\). For \(j=0\), \(v<1/(20000D)\) and \(59049^2<20\cdot20000^2\), so \(v<3^{-10}\) and the next ten reflected digits are 0. Those are ten digits 2 of \(\sqrt5\). This is the exception stated in the note.

## 3. Weighted excess \(65/162\)

Let \(i,j\ge4\) be positions of the digit 2 and set \(m=i+j-4\ge4\). Then \(i\le m\), \(j\le m\) and \(i+j=m+4\le2m\), so both ordered indices lie in the prefix and the column lies in \(S_m\). Its weight is \(3^{-4}=1/81\). A diagonal contributes \(4/81\). A distinct pair contributes \(8/81\), counting both orders. Every other product of ternary digits is nonnegative, so it can only raise \(S_m\).

The integer part \(a_0=2\) does not enter \(S_m\). In \(P_m^2/h\) the cross term \(2a_0\sum_{t=1}^m a_t3^{m-t}\) is an integer. At a genuine prefix of length 12, \((a_0 h+\mathrm{pref})^2\equiv\mathrm{pref}^2\pmod h\). An early digit \(1\) likewise cannot cancel the pair. On the synthetic prefix with \(a_2=1\), \(a_6=a_{10}=2\) and all other fractional digits 0, the cut \(m=12\) has pair mass exactly \(8/81\) and total mass \(652/6561\), the difference being the later diagonal \(4/6561\). The column \(m+4\) can meet an early index \(e\) only for \(e\ge4\); any such product is nonnegative. The hypothesis \(i,j\ge4\) is the condition that makes both endpoints fit.

Under eventual omission of 1, take the pair late enough that \(a_{m+1},a_{m+2}\in\{0,2\}\). Formula (2) then forbids \(r_m\in[4/81,1/2]\). If \(S_m\le1/2\), there is no wrap and \(r_m=S_m\) lies in that interval, because \(S_m\ge4/81\). This contradiction forces \(S_m>1/2\) whether or not \(S_m\) wraps past an integer. Removing the unordered pair therefore leaves more than

\[
\frac12-\frac4{81}=\frac{73}{162}
\]

on a diagonal and more than

\[
\frac12-\frac8{81}=\frac{65}{162}
\]

on a distinct pair. The summary bound \(65/162\) is the smaller of those two excesses. Pairs that share a sum only add further positive mass at the same cut.

## 4. Anti-concentration \(1/96\)

Formula (7) was checked by an independent expansion, not only by the shipped verifier. Late–late off-diagonal products are multiples of 8. A late diagonal contributes 4. An early–late pair with early index \(j\), including the integer place \(j=0\), contributes \(4b_j\). The linear coefficient contributes \(2B_t\). Every power of 3 is odd, and \(4\) times an odd integer is \(4\bmod8\), so the place of the column does not change the congruence. For forward \(\sqrt5\), \(b_0=2\) and \(B=0\), and each late 2 contributes \(4b_0=8\equiv0\pmod8\). The integer part changes neither \(\lambda_m\) nor \(S_m\).

For odd \(U=P_L(\sqrt5)\), the head is \(4\bmod8\) before the bracket, so the residue is \(0\) or \(4\bmod8\) and \(\lambda_m\in\{4,8\}\). Sampled odd prefixes attain both. For even \(U\), the head is \(3^m\bmod4\), with least positive residues 1 on even \(m\) and 3 on odd \(m\). The representative in \(\{1,\ldots,8\}\) is \(5\) or \(7\) for some even prefixes; both still dominate 1 and 3. The lower means used in the note are therefore 4 and 2, and the corresponding pair masses are \(\kappa_e=2\) and \(\kappa_e=1\). On a single class modulo an odd \(q\), consecutive selected cuts change parity, so the same means apply to each class up to an \(O(1)\) boundary.

For \(q=3\) and \(r=2a\), a pair inside the class \(a\) has weight \(3^{3-d_r}=1\). Every other ordered pair has weight \(1\), \(3\) or \(9\). There are at most \(2BM-B^2\le2BM\) ordered pairs that meet the outside count \(B\). Charging those an extra \(8\) above the base weight 1 gives

\[
\Sigma\le M^2+16BM.
\]

The carry side of (8) supplies \(\Sigma\ge13\kappa_e N/3-o(N)\). The deleted buffer of length \(\lceil3\log_3(N+2)\rceil\) costs \(O(\log N)\) on the right and \(O(1/N^2)\) from columns beyond the interval, since \(3^J\ge(N+2)^3\) and the squared digit sum is \(O(N)\). Early–late pairs, including the place \(j=0\), contribute \(O_L(\sqrt N)\) altogether. Dividing by \(M\asymp\sqrt N\) turns that error into \(O(1)\), which is absorbed by the \(o(\sqrt N)\) term in the final count.

Substitute \(M\le(2+o(1))\sqrt N\), so \(M^2\le(4+o(1))N\). For \(\kappa_e=1\),

\[
16BM\ge\frac{13N}{3}-4N-o(N)=\frac N3-o(N),
\]

and \(B\ge(1/96-o(1))\sqrt N\). For the odd-prefix color \(\kappa_e=2\),

\[
16BM\ge\frac{26N}{3}-4N-o(N)=\frac{14N}{3}-o(N),
\]

and \(B\ge(7/48-o(1))\sqrt N\). Both constants are exactly the ones stated. The reflected color uses the positivity argument of §4, whose spacing step cites Bennett–Bugeaud and Ridout as external input. The forward color is elementary. Square-root sparsity and eventual omission remain hypotheses of the count.

## 5. Finite scan, exchange interface, and labels

The independent scan finds one cut with \(12\le m\le32768\) and \(r_m\le1/20000\): \(m=32415\), with \(\lceil w\rceil=2\) and six-trit value \(326\). That integer is \(110002\) in base 3, and the following digit produced by the recurrence is 1. Over \(4\le m\le384\) the closed interval \([4/81,1/2]\) occurs at 136 cuts, split \(29\), \(65\) and \(42\) according as the next digit is \(0\), \(1\) or \(2\). These are finite measurements. They match the certificate and do not assert infinitely many ones.

Section 7 passes the prefix, the signed derivative, the unreduced columns and the exact weight in (8). Extending by one digit adds \(2aa_j\) on the new cross columns and \(a^2\) on the new diagonal. A tail past column \(m+H\) is at most \(\sum_{t>H}4m\cdot3^{-t}=2m\cdot3^{-H}\). The two orientations use the two signs of the square residue. The interface agrees with (1), (7) and (8).

The new interval, the excess, and the six-digit cylinder are paper proofs. The word search, the genuine cuts, and the printed census are finite certificates. Sections 4 and 5 are conditional on eventual omission, and the reflected positivity step is marked external input. The doubling equivalence cited at `NormalityChecker/Phase56ClassicalRecurrence.lean` line 213 is `ternary_outer_recurrence_iff`: both outer digits recur in \(x\) exactly when digit 1 recurs in \(2x\). The note uses it only as a reduction and says that reduction has not been carried out. Prescribed ternary recurrence, including `OB-02`, remains open. No benchmark status changes.

Cross-provider AI review is not independent human peer review.
