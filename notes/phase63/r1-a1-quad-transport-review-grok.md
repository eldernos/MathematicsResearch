# Phase 63 Wave I A1 · Review of signed-zero transport

**Verdict: Accept.**

Cross-provider AI review is internal review, not independent human peer review.

## 1. Review metadata

| Item | Value |
| --- | --- |
| Review id | `R1-A1-QuadTransport-Grok` |
| Reviewer | Grok 4.7, reasoning effort xhigh |
| Harness | Cursor, T3 Code |
| Date | 12 December 2026 |
| Branch | `research/phase-63-classical-digit-distribution` |
| Local replay | Windows CPython 3.13.13 |

Audited files, read only:

| Artifact | Bytes | CR bytes | SHA-256 |
| --- | ---: | ---: | --- |
| `notes/phase63/w1-a1-quad-transport-sol.md` | 18,781 | 0 | `b76d290ecde0f346126f8e926a247f97bb6db97a832384659cb95897cb64bd11` |
| `scripts/phase63_w1_a1_quad_transport_sol.py` | 14,248 | 0 | `1b252f2a3314bcc7383574be4a27c07d6f077e1462436bc0aab90b38866902e3` |

The verifier hash and byte count match the receipt in the note.

## 2. Dual-mode replay and AST

The two required commands were

```
python -I -B scripts/phase63_w1_a1_quad_transport_sol.py
python -I -B -O scripts/phase63_w1_a1_quad_transport_sol.py
```

Both exited 0. Stderr was empty. Stdout was byte-identical across the two modes.

| Stream | Bytes | SHA-256 |
| --- | ---: | --- |
| Stdout | 550 | `33e8933edfb4f8832987f5bc9be546ce78635d071cf446abd0527e30b6249285` |
| Stderr | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

These are the hashes stated in the note. The stdout records 122 gates and the pass `(1, 4, 1, 1)` for \(2-\sqrt2\), and 134 gates, the pass `(3, 8, 5, 1)`, and the diagonal anchor `(5, diagonal)` for \(2-\varphi\). The zero cuts are \(1,4,6,9,10\) and \(5,12,21\). The note's table reports the same cuts, the same gate counts, and the terminal weights \(B_R(R)=1\).

An independent walk of the verifier's syntax tree found no `assert`, no true division, no `float` or `complex` constant, and no name or attribute `eval`, `exec`, or `__import__`. The thirteen embedded rejection fixtures each raise `ValueError`. The six arithmetic fixtures are the false bracket, the transport from a nonzero endpoint, and the overlap key placed on the next column, once per root. Each raises the intended `ValueError`. The genuine bracket, the transport from \(4\) to \(6\), and the overlap key on its own column do not.

The same bracket, wall, gate, and transport checks were recomputed independently through position \(1{,}024\). The library gate check was also run on the literal prefixes through position \(4{,}096\). The only passing ends in that longer window are still \((1,4)\) and \((3,8)\).

The Hail anonymous-file replay reported in the note was not repeated here. The Windows replay uses the interpreter named in the receipt and reproduces its stdout bytes.

## 3. Initialization, walls, and reflection

For \((H,C,\Delta)=(4,2,8)\) and \((3,1,5)\), the polynomial \(F(v)=v^2-Hv+C\) has derivative \(2v-H<0\) on \([0,1]\), with \(F(0)>0>F(1)\). Its unique root there is \(z=(H-\sqrt\Delta)/2\). The first one is at \(e=1\) for \(2-\sqrt2\) and at \(e=2\) for \(2-\varphi\), because those roots lie in \((1/2,1)\) and \((1/4,1/2)\).

The strict bracket \(F(A_m/2^m)>0>F((A_m+1)/2^m)\) is the floor condition for an irrational root. It holds at every \(m\le1024\). The initialization \(T_0=-C\) and the recurrence \(T_m=2T_{m-1}-r_m+Hd_m\) unfold to \(T_m=HA_m-C2^m-L_m\), and
\[
 2^m T_m=(A_m^2-2^m L_m)-D_m.
\]
Both identities hold as integers at every cut. For each left endpoint \(i\), filling every potential partner from \(m-i+1\) through \(m\) contributes \(1-2^{-i}<1\). The normalized square tail is therefore strictly less than \(S(m)\) whenever \(S(m)>0\), and \(D_m>0\) gives \(T_m<S(m)\), including the empty prefix \(T_0=-C\). The root equation gives
\[
 T_m=\sum_{s>m}2^{m-s}r_s-H\{2^mz\}>-H,
\]
because the fractional part lies in \((0,1)\). The walls \(-H<T_m<S(m)\) hold at every cut of both prefixes. Any binary support whose carries remain inside those walls satisfies \(2^{-m}T_m\to -F(v)=0\), hence \(v=z\). That is why the cited BA-285 and BA-289 exits cannot survive the retained hypotheses. The links land on the barrier records at `docs/atlas/barriers.toml` lines 4583 and 4647, and on the Phase 62 global-consistency section.

Reflection is an equality of digits. From \(z+x=2\) and irrationality,
\[
 \lfloor 2^mz\rfloor+\lfloor 2^mx\rfloor=2^{m+1}-1,
\]
and subtracting twice the identity at \(m-1\) yields \(d_m(z)=1-d_m(x)\). Ones of \(z\) are ordinary zeros of \(x\), and zeros of \(z\) are ones of \(x\). The floor sum and the digit complementarity hold at every \(m\le1024\) for both \(\sqrt2\) and \(\varphi\). The opening digits of \(2-\sqrt2\) are \(1,0,0,1,0,1\), so the opening fractional digits of \(\sqrt2\) are \(0,1,1,0,1,0\).

## 4. Gate equivalence and the perturbed endpoints

For consecutive ones \(p<R\) with \(R-p\ge3\), set \(t=R-3\). Every carry on \([p,t]\) is a nonnegative integer. If \(T_m\le-1\), the next two digits are \(0\), because \(m+2\le R-1\), and then \(T_{m+2}\le-4\). For both \(H=3\) and \(H=4\), the value \(-4\) lies on or below the strict lower wall. The edge \(R-p=3\) still leaves two zero digits after \(p\). The prefix contains \(57\) such gaps for \(2-\sqrt2\) and \(59\) for \(2-\varphi\), and every carry on those intervals is nonnegative.

Three steps of the recurrence, using \(d_R=1\), give
\[
 T_R=8T_t-4r_{R-2}-2r_{R-1}-r_R+H.
\]
With \(v=(A_R-1)/2^R\) and \(u=\{2^Rz\}\),
\[
 2^RF(v)=\sqrt\Delta\,(1+u)+2^{-R}(1+u)^2=U_R(\infty)-8T_t.
\]
For these two discriminants one has \(\sqrt\Delta\in(2,3)\). Combined with \(R\ge4\) and \(u\in(0,1)\), the middle quantity lies in \((2,7)\). Its exact rational value lies in \((2,7)\) at every long gap through position \(1{,}024\). Deleting the final \(+H\) makes the identity fail at every such gap, so the hypothesis \(d_R=1\) is necessary, and it is the hypothesis used in the note. Every tested gap also has \(d_p=1\).

The omitted tail after \(h=\lceil\log_2 S(p)\rceil\) is at most \(S(p)2^{-h}\le1\), because each column has at most one partner for a fixed left endpoint. The nonnegative integer \(T_t\) is therefore zero exactly when \(1<U_R(h)<7\). This equivalence holds at all \(122\) and \(134\) gaps. For the index of \(p\) among the ones, `bit_length` equals this \(h\), including the case \(S(p)=1\).

If \(T_t=0\), the zero cuts in the gap are exactly \([\max(p,\sigma(t)),t]\). Here \(\sigma(t)\) is the last positive pair column at most \(t\), or \(0\) if there is none. A zero persists forward across vacant digits, and a positive pair column prevents any earlier zero in the gap from surviving. Clipping at \(N\) gives
\[
 B_R(N)=\bigl[\min(N,R-3)-\max(p,\sigma(R-3))+1\bigr]_+.
\]
For both passing gates this matched the enumerated zeros for every cut \(N\le1028\). That range includes \(N=p\), cuts with the successor \(R>N\), and cuts with \(\sigma\ge\min(N,R-3)\). On \(2-\sqrt2\) the only pass is the initial gap: \(\sigma=0\), \(T_1=0\), and the zero set is \(\{1\}\). On \(2-\varphi\), \(\sigma=t=5\), so the clipped weight is \(1\) for every \(N\ge5\) and \(0\) for every \(N<5\). The passing intervals are a proper subset of the carry zeros. The \(2-\sqrt2\) prefix has five carry zeros and one passing interval, of length \(1\).

The formula for \(B_R(N)\) is the signed-zero sum attached to the passing gates. The same count is obtained with or without the later weight threshold, because the threshold only selects which of these intervals are added.

## 5. Transport, charging, and the initialized square

For carry zeros \(T_a=T_b=0\) and \(a<k\le b\),
\[
 2^{b-k}T_k=\sum_{m=a+1}^k 2^{b-m}(Hd_m-r_m).
\]
The right-hand side determines every intermediate carry from the digits and the pair counts. There is no free local reset. The balance at \(k=b\) holds for every pair of carry zeros in the prefix: ten pairs for \(2-\sqrt2\) and three for \(2-\varphi\). Moving an endpoint inside a zero run adds or removes only positions after the left endpoint. On the interior of the run those positions have \(d_m=r_m=0\), so the normalized balance is unchanged and has no factor equal to the length of the quiet interval.

If the transport interval ends before the passing end \(R_1\), every digit in it is \(0\), and the balance forces every pair column there to vanish. If the first imbalance lies before \(R_1\), it sits at \(R_1-2\) or \(R_1-1\) and satisfies \(T_q=-r_q\). The literal specimen is the zero pair \(T_4=T_6=0\) for \(2-\sqrt2\): the first imbalance is column \(5\), the ordered pairs are \((1,4)\) and \((4,1)\), and \(T_5=-2=-r_5\). For \(2-\varphi\), \(T_5=T_{12}=0\) and the first imbalance is column \(6\), whose only ordered pair is the diagonal \((3,3)\). The note correctly treats these as zero-to-zero examples. Each prefix has only one passing end, through position \(4{,}096\) as well as through \(1{,}024\).

On a passing end, \(U_R(\infty)\in(2,7)\) forces \(4r_{R-2}+2r_{R-1}+r_R<7\), hence \(r_{R-2}\le1\) and \(r_{R-1}\le3\), whenever that weighted combination is the integer part of the gate. If the first imbalance occurs after \(R_1\), then \(r_{R_1}=H\). That is two off-diagonal unordered pairs when \(H=4\), and a diagonal plus one off-diagonal pair when \(H=3\).

For \(r_s\ge3\), the two smallest lower endpoints \(i<j\) determine the witness \((j-i,\,i,\,s-j)\). It recovers \(s\), the two starts are distinct, and the four endpoints lie in the support. Each witness value determines one column, so the charging is injective. All \(1{,}014\) columns with multiplicity at least \(3\) for \(2-\sqrt2\), and all \(1{,}000\) for \(2-\varphi\), produced distinct witnesses through position \(1{,}024\). A column with \(r=2\) has one unordered representation, and a column with \(r=1\) is a diagonal. A charge that consumes two representations therefore uses another column.

For a fixed positive shift, the map sending distinct starts \(i,j\) to \((i,j+h')\) is injective, and every image column has multiplicity at least \(3\). The resulting bound
\[
 D(D-1)\le 2\sum_{s\le 2X}(r_s-2)_++S(X)
\]
holds for every shift at \(X=192\), the range named in the note, and again at \(X=400\).

On a long pass with \(p>e\) and \(t\ge p+e\), the anchor \(q=\sigma(t)\) satisfies \(d_q=0\), \(T_q=0\), and \(r_q=2T_{q-1}\ge2\). The only literal anchor through position \(4{,}096\) is the \(2-\varphi\) column \(q=5\): \(r_5=2\), \(T_4=1\), \(r_4=1\), and the diagonal digit \(d_2=1\). That is the diagonal at column \(4\) named in the note. The next positive pair column is \(\tau=6\), which lies in \([R-2,R+e]=[6,10]\). Whenever the clipped gate weight is positive,
\[
 0\le V_N(q)-B_R(N)\le e+2.
\]
The same bound holds for this anchor at every \(N\). The descent paragraph locates a chargeable column at \(q\) or \(q-1\): a landing at carry \(1\) has odd pair multiplicity, hence an even index, and the next column is odd, so its multiplicity is even. The carry there is \(2-r\in\{0,2\}\), and the value \(2\) would create a later descent from a carry of at least \(2\). The last descent therefore ends at \(0\) with \(r=2\), or else the drop from a carry of at least \(2\) occurs at \(q\) itself. On the literal anchor the last positive carry is \(T_4=1\).

No literal anchor with \(r_q\ge4\) occurs through position \(4{,}096\). The anchor recurrence still forces that case when it occurs: \(r_q\) is even and at least \(4\), so there are at least two off-diagonal unordered representations, and the witness above applies. The overlap check is already exercised by the columns of multiplicity at least \(3\), including the zero columns \(10\) and \(12\), where \(r=4\) and \(T=0\). Their witnesses are \((3,1,6)\) and \((1,2,9)\).

For a row whose previous one is \(p\) and whose next one is \(R\), splitting the prefix square gives
\[
 T_q=2^{q-2p}\bigl(W_p(q)-D_p\bigr).
\]
Thus \(W_p(q)=D_p\) if and only if \(T_q=0\). Both passing rows satisfy the equality, with \(D_p=1\). For fixed \(p\), the weight \(W_p\) drops at every occupied old column, and the condition \(r_q>0\) admits at most one solution. The bit length of \(D_p\) places \(R\) at \(\kappa_p+2\) or \(\kappa_p+3\). The sign of \(F(v+2^{-(\kappa_p+2)})\) selects which value, and \(R-p\ge3\) forces \(\kappa_p\ge p\), so the comparison point stays in \([0,1]\). On the two passing rows, \(\kappa=1\) selects \(R=4\) and \(\kappa=5\) selects \(R=8\). The clipped norm length differs from \(k_N(q)\) by at most \(1\), and the library check of that difference passes on every long gap through position \(4{,}096\).

The first pair that uses a position beyond \(p\) stands at \(R+e\). Hence the global successor is \(\min(\tau_p(q),R+e)\), and the summands in (A1) are the clipped clearances. Under the contrary envelope each of the at most \(S(N)\) selected rows contributes an additive error of at most \(e+2\). That total is \(O(\sqrt N)=o(N^{3/5})\). An upper bound of \((11/200+o(1))N^{3/5}\) on either form of the sum is equivalent to the same coefficient on the gated sum, along any sequence of qualifying cuts.

## 6. Budget arithmetic and evidence labels

The contrary envelope is the hypothesis of the conditional argument. No step in the note assumes the negation of that envelope, and no step resets a carry in order to avoid it.

Under the envelope a short pass contributes at most \(N^{1/10}/100\), and at most \(S(N)\) passes are charged. The leading piece is at most \((c/100)N^{3/5}\). The kernel bound \(c<8/5\), in `NormalityChecker/Phase57QuadraticFamily.lean` at the cited Abel-envelope statement on line 521, gives the coefficient \((8/5)/100=2/125\).

The cited excess inequality supplies the factor \(4\) in front of the gate sum and the product \(4cK_0\). In that product the constant \(c\) cancels, and
\[
 (4cK_0)^5=\frac{2^5}{3^5\cdot 2^3\cdot 40^4\cdot 9}<67^{-5},
\]
so \(4cK_0<1/67\). Assembling the long budget \(11/200\) with the short budget \(2/125\) produces the displayed threshold. The comparison with the energy screen reduces to the rational
\[
 \Bigl(\frac{87}{50}-\frac{59}{50}\Bigr)^4
 -16\Bigl(\frac85\Bigr)^2\Bigl(\frac1{67}+4\Bigl(\frac{11}{200}+\frac2{125}\Bigr)\Bigr)^5
 =\frac{599611688672412176}{1030063710784912109375}>0.
\]
This equality was recomputed from the integers. It matches the Phase 62 display cited by the note, including the coefficients \(87/50\), \(59/50\), and \(2\sqrt{8/5}\). Those energy inputs remain prior paper-proof inputs. This review checked their transcription and the arithmetic that turns them into the slack. It did not rebuild the Phase 62 fiber-capacity table. The registry entry GF-539 is the record at `docs/registry/GF.toml` line 8251, and its scope leaves the literal \(11/200\) bound open.

Labels in the note stay separated. The gate, transport, charging, and initialized-square equivalences are paper proofs. The cofinal energy screen and the contradiction under the envelope are conditional, with the Abel envelope identified as kernel-verified. The verifier output is a finite certificate. Inequality (A1), the coefficient \(11/200\) on the literal roots, and the ordinary-zero overshoot stay open. The note asserts no benchmark transition, so the statuses of `BC-01`, `BC-04`, and `BF-22` remain open. The verifier uses the integer definitions of the two roots and does not read an external digit table.

## 7. Findings

**Critical.** None.

**Major.** None.

**Minor.** None.

**Nit.**

1. The embedded auditor rejects `eval`, `exec`, `float`, `complex`, true division, and `assert`. It accepts the source string `__import__('os')`. The shipped verifier contains no such call, and the independent syntax walk found none.
2. In the anchor case \(r_q\ge4\), the note says the column has two off-diagonal representations. The recurrence gives an even multiplicity of at least \(4\), hence at least two. The witness uses two of them, so the charging step is unaffected.
3. The phrase "signed-zero sum in the assignment" is not given a separate definition. The displayed formula for \(B_R(N)\) is the sum identified with the gate.

## 8. Conclusion

The gate identity, the reflection direction, the transport balance, the initialized-square filter, and the budget slack agree with the raw recurrences and with an independent replay. The endpoint perturbations \(R-p=3\), \(N=p\), \(\sigma(R-3)\ge\min(N,R-3)\), and \(d_R=1\) behave as the stated quantifiers require. The coefficient \(11/200\) remains an open target.
