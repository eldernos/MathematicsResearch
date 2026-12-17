# Phase 63 Wave I B1 review · literal heads for ln 2

**Verdict: Accept.**

Cross-provider AI review is internal review, not independent human peer review.

Reviewer: Grok 4.7 (`R1-B1-Ln2Heads-Grok`). Read-only audit of `notes/phase63/w1-b1-ln2-heads-sol.md` and `scripts/phase63_w1_b1_ln2_heads_sol.py` on `research/phase-63-classical-digit-distribution`. No other phase 63 note was read. The audited files were not modified.

## Findings

**Critical.** None.

**Major.** None.

**Minor.** None.

**Nit.** The source self-audit rejects `ast.Assert`, `ast.Div`, float and complex constants, and the names `float`, `complex`, `eval`, and `exec`. It accepts `operator.truediv` and `compile`. Neither occurs in this source, and all ten stated negative fixtures are rejected. The certificate does not depend on the denylist being a complete Python sandbox.

## Replay

Both commands were run from the repository root with Windows x64 CPython 3.13.13:

```text
python -I -B scripts/phase63_w1_b1_ln2_heads_sol.py
python -I -B -O scripts/phase63_w1_b1_ln2_heads_sol.py
```

Each exited 0. Stderr was empty. Stdout was byte-identical across the two modes, with no CR bytes. The stdout byte length and SHA-256, the empty-stderr SHA-256, and the row-and-support payload SHA-256 match the verification receipt exactly. This review did not open a new Hail session. The verifier source hash in the receipt is the hash of the file that was executed here, and the local stdout is the receipt's stdout.

| Bytes | Length | SHA-256 |
|---|---:|---|
| `scripts/phase63_w1_b1_ln2_heads_sol.py` | 20233 | `4733f3eca2f5adb51c97f7c96e57ceb3c7782bb35284205712afa5ce0d6902d5` |
| `notes/phase63/w1-b1-ln2-heads-sol.md` | 19850 | `e42ce8718357759ad25775d433b248d81ac220363fb0c86cf30f41b9b9d0f5ec` |
| Stdout, each mode | 2771 | `2cb102a8868412c3fb842d70e5e02a311072d0940b9f4aaa1d358b3b0791a2bb` |
| Stderr, each mode | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Row and support payload | streamed | `7056ee69ea5a688cb23a869d5c06c639218c88a25079f880c7a412f93fda4b86` |

Both audited files end in LF and contain 0 CR bytes. An independent AST walk of the verifier found no `Assert`, no `Div`, no float constant, and no complex constant. The ten negative fixtures are rejected, and the explicit failing `require` still fires under `-O` because it is not an `assert`.

## Second-moment target

Let \(X=\ln 2\) and \(q=3^a\ge 27\). The packet \(B_r=[(r+1)/2,(3r-1)/2]\) has \(r\) integer starts when \(r\) is odd. Thus \(B_q\) and \(B_{3q}\) contribute \(q-1\) and \(3q-1\) internal edges. The seam from \((3q-1)/2\) to \((3q+1)/2\) is the single omitted edge, and \(|\mathcal E_q|=4q-2\). The five published unions have edge counts \(322,970,2914,8746,26242\), which are \(4q-2\).

Half-up rounding gives \(x_n\in[-1/2,1/2)\) and \(z_n=\lfloor 4x_n+1/2\rfloor\in\{-2,-1,0,1,2\}\). For \(d\in\{0,\pm 1\}\), \(|z_n-d|\le 2+|d|\le 3\). The comparison \(C_d\le M_d\le(2+|d|)^2 C_d\) follows, and the factor \(9\) is attained on the computed orbit. Expanding the three squares gives

\[
\min_d M_d=M_0+\min\bigl(0,\ 4q-2-2\bigl|\sum z_n\bigr|\bigr).
\]

The same identity held on 200 random words in the alphabet and on every computed packet. The lag identity \((4y_n-y_{n+1})^2=4(y_n-y_{n+1})^2+12y_n^2-3y_{n+1}^2\) with \(y_n=x_n-d/3\) telescopes to the stated packet-entry and packet-terminal form. Each lag-six vertex is charged at most twice, so \(R_q\le 4\sum_{I_q} y_n^2\). With \(|y_n|\le 5/6\) and two terminals,

\[
M_d\ge\frac94 R_q-\frac{50}3,\qquad C_q\ge\frac14 R_q-\frac{50}{27}.
\]

One packet has one terminal, and the verifier's integer test \(27R\le 12\min M_d+100\) is that one-packet bound. The short-word estimate \(\sum W_n\le 8M_d\) is the factor \(2\) from \((u-v)^2\le 2((u-d)^2+(v-d)^2)\) times at most four charges per edge.

If the two length-two words agree, two steps of the recurrence give \(x_{n+2}-x_{n+8}=16(x_n-x_{n+6})\) and \(|x_n-x_{n+6}|<1/16\). Since \(1/16<2/9\), a start with \(\|4^n(4^6-1)X\|\ge 2/9\) has unequal words, so its four comparison edges meet every \(d\in\{0,\pm 1\}\). One step only yields \(1/4>2/9\), so the second application is required. On 8000 rational starts in \([-1/2,1/2)\), including the endpoint \(-1/2\), every carry stayed in \(\{-2,-1,0,1,2\}\) and every agreeing lag-six word pair satisfied the \(1/16\) bound. Vertex-disjoint supports therefore give \(C_q\ge K_q\).

The order identity \(4^6\equiv 1\pmod{105}\) is true. It fails for the next odd part \(11\), since \(4^6\equiv 4\pmod{11}\). It happens to hold for \(13\), which is outside the selected rays \(1,3,5,7\). Between activation cuts the code's numerator multiplies by \(4\), so a support that does not cross a cut returns at lag six. The pure core slot \((3,0)\) is the excluded power of three; later multiples \(3\cdot 2^v\) remain active. Packing inside each packet cannot cross the seam.

An independent half-up of the Taylor series reproduced every rounded value on \(B_{81}\) and reproduced all five union histograms:

| First \(q\) | Edges | \(C_d\) for \(d=0,1,-1\) | \(M_d\) | Packed supports |
|---:|---:|---|---|---:|
| 81 | 322 | \(245,242,231\) | \(467,843,735\) | 37 |
| 243 | 970 | \(747,701,732\) | \(1467,2351,2523\) | 129 |
| 729 | 2914 | \(2230,2106,2197\) | \(4345,7153,7365\) | 400 |
| 2187 | 8746 | \(6567,6574,6537\) | \(13125,21921,21821\) | 1203 |
| 6561 | 26242 | \(19641,19700,19656\) | \(39180,65626,65218\) | 3589 |

The same independent orbit reproduced the six per-packet separated and packed counts, including \(10915\) separated starts and \(2689\) packed supports on \(B_{19683}\). The first packed support there starts at \(n=9842\) and has words \((1,-1)\) and \((0,-2)\). No separated support had equal words. The six lag-square rates \(74,76,81,86,84,83\), each \((1000/q)\) times a \(48\)-bit lower sum and rounded down, are the verifier output. There are \(6561+19683=26244\) rows in the largest union and \(29484\) distinct literal rows.

The Phase 62 transfer is quoted correctly: \(N=(9q+1)/2\), \(2N=9q+1\), and \(1-D_N\ge\min(1/5,(C_q-1)/(2N))\). If \(\limsup R_q/q\ge 1/25\), then \(\limsup C_q/q\ge 1/100\), so \(D^-\le 1-1/900\). The same ceiling follows from \(M_d\ge 9q/100\) or \(K_q\ge q/100\), because \(C_d\ge M_d/9\) and \(C_q\ge K_q\). On the five tested unions the observed exception count is large enough that the transfer's \(1/5\) branch is the binding one. The constant \(1/900\) is the asymptotic consequence of the weak linear threshold, and the note labels that implication **Conditional**.

## Poles, freeze, and the unadjusted head

Both series equal \(X\). The Taylor tail after \(M\) lies in \((U_M/2,U_M)\), and the odd atanh tail is strictly less than \(1/(4(J+2)3^J)\). For \(J\ge M\ge 1\) that quantity is strictly less than \(U_M/2\), so the literal difference satisfies \(0<D<U_M\).

For \(M=2^b\), the maximum of \(k+v_2(k)\) on \(1\le k\le M\) is uniquely \(M+b\) at \(k=M\). For \(J=3^c\), the maximum of \(k+v_3(k)\) on odd \(k\le J\) is uniquely \(J+c\) at \(k=J\). The opposite prefix cannot cancel either pole. Dropping lower-order terms keeps both valuations. Exact fractions give \(v_2(D)=-1034\) and \(v_3(D)=-2194\) at \(M=1024\), \(J=2187\), before and after deleting odd parts \(9,11,13,17\).

For \(p\ge 5\), \(u=p^r\), and \(u\le M\le J<2u\) with \(J\) odd, each prefix has one denominator slot of \(p\)-adic order \(r\). Fermat's identity \(a^{p^r}\equiv a\pmod p\) gives \(2^u\equiv 2\) and \(3^u\equiv 3\), hence

\[
uD'\equiv\frac{2\alpha}3-\frac\tau2\pmod p.
\]

The three nonempty patterns are \(1/6\), \(-1/2\), and \(2/3\), all nonzero for \(p\ge 5\), so each has \(v_p(D')=-r\). Dropping both peaks makes the normalized residue \(0\). This was recomputed for \(p\in\{5,7,11,13,17\}\), \(r=2\), both at the verifier cut \(u+6\) and at the last odd integer below \(2u\). The residues match the verifier line by line, including the zero residue for the empty pattern. The cutoff is sharp: through \(50=2\cdot 25\) the Taylor prefix has two slots of \(5\)-adic order \(2\), namely \(25\) and \(50\).

The moving center \(X_0=(k+d/3)2^{-s}\) with \(k=\lfloor 2^s X\rfloor-1\) and \(s=q+1\) satisfies \(X-X_0\ge(2/3)2^{-s}\). On the union the exponent \(2n-s\) is even, so \(2^{2n-s}\equiv 1\pmod 3\) and every centered phase of \(X_0\) equals \(d/3\). Thus every rounded edge of \(X_0\), including the seam, equals \(d\). At the certified cut, \(2^{28}A_{2187}\) and \(2^{28}\) times the explicit atanh-tail majorant have the same floor, so \(k=\lfloor 2^{s}X\rfloor-1\) is the integer used by the fraction test. The mesh \(L_e/H\) is smaller than \(2^{-e-4}3^{-J}\) and smaller than the radius \(2^{-e}/(54q)\). A negative mesh point places the whole literal interval strictly inside the radius and below the center. The phase perturbation is then strictly less than \(1/(54q)<1/6\), which is inside the half-up margin at distance \(1/6\). The cleared numerator stays congruent modulo the terminal retained lcm, and the \(2\)- and \(3\)-adic valuations remain \((-1034,-2194)\). The same three statements hold for \(d=0,1,-1\). Neighboring mesh points also fit this particular window; the claim is existence of one translation. The positive mesh point of the same magnitude keeps the congruence and both valuations, and it loses the positive sign. The sign is the part that requires \(\Delta<0\).

The terminal comparison \(L_e 2^e D<1/(16(M+1))<L_e 2^e(D-\Delta)\) holds for each certified negative shift. The literal residual sits in the open anchor window, and the translated residual does not. That is the unadjusted rejection. A fixed nonzero shift is eventually larger than \(2^{-e}/(16(M+1)E_e)\) because \(E_e\) grows exponentially, so the same window excludes it on late packets.

The finite clock phase \((-4^j\bmod r)/r\) is the fractional part of the summed core terms. Its numerator is \(2\bmod 3\), and for \(r=3^a\ge 27\) the distance from \(36\) times that phase to \(\mathbb Z\) is at least \(9/r\). The first omitted term contributes at most \(6/r\) after scaling by \(36\), and the tail from slot \(9r\) brings the scaled error strictly below \(7/r\). The unscaled clearance is therefore strictly above \(1/(18r)\). Shifting by \(d/3\) does not change the distance to the \(1/36\) grid. On \(B_{3q}\) the translation moves every scaled phase by strictly less than that clearance, so the ranks and the lift \(V=12d\bmod 36\) are the modal ones. Those three lifts are \(0,12,24\), and each has sector offset \(0\), outside every column gate. The code's column gate agrees with the Phase 62 gate on all \(36\times 36\times 3\) rank pairs.

An independent clock-and-remainder computation reproduced the native counts. On \(B_{19683}\) the column counts are \(4970,4861,4967\), the ordinary digits on column \(0\) are \((1406,1070,1120,1374)\), and the native matched digit differs from the ordinary digit on \(3730\) of those rows. The lifts at \(n=9842\) and \(n=9848\) are \(7\) and \(32\). The ordinary digit, the remainder digit, and the column gate are different functions; the \(3730\) disagreements are a finite witness of that separation. Krisman's denominator bound is cited as **External input** and is not used to force the new spread. The note's point is the opposite: a moving origin would need a uniform threshold, which that theorem does not supply. BA-288 is the inherited fixed-origin barrier, at the cited line of `docs/atlas/barriers.toml`, and the lag identity correctly turns its \(C_q=o(q)\) into \(R_q=o(q)\).

The atanh grid lowers by repeated flooring. Its per-term deficit beyond one unit is covered, for every packet in the run, by the added tail allowance: the deficit is only a few units, while the allowance is \(2^{bits-cut+1}/(cut+1)\). The worst certified clearance exponent is \(17\), on \(B_{19683}\), so every reported half-up, ordinary-digit, remainder-rank, and remainder-quarter decision has clearance at least \(2^{-17}\).

## Evidence labels

The elementary moment, pole, and obstruction arguments are **Paper proof**. The five unions, the prime-residue table, and the \(108\)-row freeze are **Finite certificate**. The discrepancy implications that assume a positive limsup are **Conditional**. Krisman is **External input**. No statement is labeled kernel-verified or Lean-supported.

\(C_q\ge q/100\) infinitely often is not claimed. The verifier only checks it on five unions, where it holds. A positive fraction of exceptions remains **Open**, and with it \(D^-(\ln 2;4)<1\). Unbounded literal column-\(0\) hits remain **Open**. The finite column-\(0\) counts are measurements on \(B_{19683}\), not an infinite lower bound.

## Checklist

1. The common lag-six bound, the index count \(4q-2\), the seam omission, and \(|z_n-d|\le 3\) rederive as stated. The negative mesh translation preserves the sign, both valuations, and the cleared congruences. The positive translate keeps the valuations and the congruence and loses the sign. The unadjusted window contains the literal residual and excludes the translated one. The \(2/9\) separation is strictly stronger than one recurrence step and strictly weaker than two. The ray modulus \(105\) is essential for odd part \(11\) and is not claimed for every larger odd part.
2. Both interpreter modes match the receipt. The source AST has no float, complex, true division, or assertion. The negative fixtures fail closed.
3. The five evidence labels stay apart. The two infinite statements named in the audit brief remain open.
4. Verdict: **Accept**.
