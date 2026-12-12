# R2-Ex-LogB1B2-Grok · Cross-provider review of W2-Ex-LogFilterB1B2

**Verdict: Accept.**

Reviewed [notes/phase58/w2-ex-log-b1b2-astra.md](w2-ex-log-b1b2-astra.md) and [scripts/phase58_w2_ex_log_b1b2_astra.py](../../scripts/phase58_w2_ex_log_b1b2_astra.py). No Critical, Major, Minor, or Nit finding. One fixed coprime head produces at most two words for the whole packet. A disagreement on the removal window forces a constant suffix and at least \(7q/32-O(\sqrt q\log^2(2q))\) genuine matches. The conditional bounds \(D^-(X;4)\le5/12\) and \(D^-(X;4)\le37/40\) are the uncontrolled prefix ratios \(i/j\). The fourth-label transfer \(1-\gamma/8\) is a separate estimate; at \(\gamma=7/32\) it equals \(249/256\). The 3-part of the reduced denominator is \(q/3\), and the seeded odd mask is \(M_i/q\). The paired windows have one insertion between them; the projected translate has zero genuine matches on both sides, and the literal fixed anchor keeps only the zero class. The finite certificate replays exactly. `OB-12` stays Open. \(D^-(\ln 2;4)<1\) stays Open. No benchmark status changes.

**Provenance.** This is a cross-provider AI review. It is not independent human peer review. It changes no evidence label, registry entry, or benchmark status. The only file written for this review is this note.

## Exact replay

Local Windows AMD64, CPython 3.13.13, the interpreter named in the lane note. Both processes were started from the repository root. Stdout was captured as the script's raw bytes, without a shell re-encoding.

| Command | Exit | Stderr | Stdout bytes | Stdout SHA-256 |
| --- | --- | --- | --- | --- |
| `python -I -B scripts/phase58_w2_ex_log_b1b2_astra.py` | 0 | empty | 822 | `d4cdeff6c69c6cf581a5c32e2c9b439d5650d6eda0c52f22460b2fce6cbe6f31` |
| `python -I -B -O scripts/phase58_w2_ex_log_b1b2_astra.py` | 0 | empty | 822 | `d4cdeff6c69c6cf581a5c32e2c9b439d5650d6eda0c52f22460b2fce6cbe6f31` |

The two stdouts are byte-identical, LF-terminated ASCII. Stderr is 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. The script file is 17,568 bytes, SHA-256 `7e499176374fd0fa4f74305cba24311ae070c04f6128f2e586652264ceada6e3`. All three hashes match the lane receipt.

An independent walk of the source AST, separate from `safe_source`, finds no `ast.Div`, no `ast.Assert`, no `float` or `complex` name, attribute, or constant. The script's own guard rejects the eight probes `2/3`, `assert 1`, `1.25`, `3j`, `float(2)`, `complex(2)`, `x.float`, and `x.complex`, and it accepts `2//3`. The `-O` run has nothing to strip, and the bytes match.

The replay prints the classes \((660,(221,353))\), \((2940,(5,))\), \((32340,(24113,30581))\), and an empty veto on period \(4620\). At \(q=243\) the anchored tuple is \((47,6,6,0,10,0,2,0)\): six literal matches and six short rational matches on the 30-row window, no short-rational change there, ten overlap matches on 38 rows, zero calibrated control hits, two raw hits at or after 326, and no terminal ambiguity on the 47 rows. The short-tail witnesses are 28 at \(q=243\) and 172 at \(q=2187\). The forced carry is 30/30, the separate boundary leaves a suffix of 213 with hit counts 53, 56, and 56, and both rational words at horizons \(3q\) and \(9q\) reproduce the packet counts 2, 12, 24, and 56.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

None.

## 1. Two words, the constant suffix, and the two discrepancy constants

**Paper proof, re-derived.** Fix \(e=3q-1\) and one coprime head \(f\) with \(0<X-f<2^{-t}\). On \(B_q\) the unscaled core head \(s\) is constant, because the next core index is \(3q\). The geometric majorant gives \(0<S-s<v_S\) with \(v_S=2^{1-3q}/(3q)\). The open enclosure \(x_-<R<x_+\) therefore has scaled length

\[
4\cdot2^e(x_+-x_-)=2\bigl(2/(3q)+2^{3q-t}\bigr)=4/(3q)+2^{3q+1-t}.
\]

The second term is at most \(1/(2Q)\). For \(q\ge9\) the sum is strictly less than 1, so the terminal floors differ by at most one. Reading base-4 digits by integer division from either floor gives one word for every shift through \(e\). The true terminal floor equals one of those two integers, and the fractional part left by that floor is too small to cross another bit. One choice of sign therefore governs the whole packet. Agreement on \(W_q\) certifies every digit there, and with it every literal match and the conditional entropy of that common word.

A digit change at an even shift \(i\in W_q\) occurs only when the lower terminal integer is all ones in its lowest \(e-i\) bits. For every later even shift the bit displacement \(s\) satisfies \(2\le e-i'\le e-i-2\) or lands on the terminal shift itself. In all of those positions the lower word has digit 3 and the upper word has digit 0. On the pure carry \(2^m-1\) versus \(2^m\), every suffix shift \(0,2,\ldots,m-2\) reads \((3,0)\), and the disagreement shift \(m\) itself increases by one. Thus the true suffix \(i+2,i+4,\ldots,e\) is constant. Its length in starts is \((e-i)/2\). Each Stoneham label occupies one quarter of every interval of consecutive packet starts, with error \(O(\sqrt q\log^2(2q))\). That error is the single-progression bound in the proof of Phase 57 C1, Theorem 2, uniform in the endpoints, so it survives after the suffix has been selected from the remainder. The selected-row statement of that theorem has an extra logarithm and is not the estimate used here. The guaranteed match count is the smaller of the two constant-digit label counts:

\[
\min(\#_0,\#_3)\ge(e-i)/8-O(\sqrt q\log^2(2q)).
\]

The shortest suffix in \(W_q\) has \(i\le5q/4\), and

\[
(3q-1-5q/4)/8=7q/32-1/8.
\]

The constant \(1/8\) sits inside the existing error, which is (7).

**The two constants are different and both are right.** The count \(7q/32\) is a quarter of a suffix inside a packet of length \(q\). The conditional bound \(D^-(X;4)\le5/12\) does not come from substituting \(\gamma=7/32\) into \(1-\gamma/8\). That substitution is the older fourth-label transfer: a packet count \(\gamma q\) has prefix density at least \(2\gamma/3\), and Phase 55 (1) then gives

\[
1-3(2\gamma/3)/16=1-\gamma/8.
\]

For this particular \(\gamma\) the result is \(1-7/256=249/256\). The note's \(5/12\) is the other argument, stated in the same paragraph as the hypothesis. On the suffix the digits of \(R\) are all 0 or all 3, so after deleting a fixed number \(K\) of terminal starts the circle distance from \(4^nR\) to zero is at most \(4^{-K}\). Normality of \(S\) makes every proportional segment equidistributed, by subtracting the discrepancies of the two endpoint prefixes. A perturbation of size \(4^{-K}\) changes an interval count by \(O(4^{-K})\) plus that discrepancy. Letting the packet grow and then \(K\to\infty\) makes \(X=S+R\) equidistributed on the same segment. In the prefix ending at binary shift \(e\), the earlier arbitrary portion has relative size \(i/e\). Its limsup on \(W_q\) is

\[
(5q/4)/(3q-1)\to(5/4)/3=5/12,
\]

and the excess over \(5/12\) tends to zero. An arbitrary portion of relative mass \(\alpha\) and an equidistributed portion of mass \(1-\alpha\) give extreme interval discrepancy at most \(\alpha+o(1)\). Hence \(D^-(X;4)\le5/12\) along any infinite ambiguous subsequence. The bound \(5/12\) is stronger than \(249/256\), and it is the constant justified by the carry. Base-4 normality of the Stoneham core remains the labeled external input. Recurrence of the ambiguity is not proved, so the inequality stays Conditional.

The same prefix arithmetic gives the longer-horizon bounds. With the terminal shift at \(N=3^kq\), the uncontrolled ratio is at most \(5/(4\cdot3^k)\). If \(k\to\infty\) through ambiguous packets, the same limit is zero. Each fixed \(k\) is a different predicate, and none of these recurrences is proved.

## 2. Restoration, \(15q/1184\), and \(37/40\)

**Paper proof, re-derived.** A digit change between \(2^iR\) and \(2^iZ_D\) means that the positive tail \(\eta_i\) crosses a quarter. For every later base-4 step \(k\) with \(4^{k+1}\eta_i\le1\), the genuine digit is zero. In every listed family the first omitted original index is \(10u\), and the later staggered indices \(14u\), \(23u/2\), \(343u/32\), and \(355u/32\) all lie beyond it. The tail is \(O_D(2^{i-10u-J})\). The number of base-4 steps from \(i\) to \(10u\) is proportional to \(q\), while \(4\) to that power times the tail is \(O(2^{-J})\). For large packets the genuine zeros therefore run through every even successor up to \(10u\), and those successors lie inside \(B_q\) because \(10u<25q/18<3q\).

The resulting match count is the label-0 count on that string, \((10u-i)/8\) up to the uniform label error. The ratio strip and the right edge of \(W_q\) give

\[
10u-i>50q/37-5q/4=15q/148,
\]

so the count is at least \(15q/1184-O(\sqrt q\log^2(2q))\). This is (3). The same zeros, read as a constant suffix out to binary shift \(10u\), leave an uncontrolled prefix fraction

\[
i/(10u)<(5/4)\cdot(37/5)/10=37/40.
\]

The direct discrepancy argument of §1 then gives \(D^-(X;4)\le37/40\), again Conditional on infinitely many crossings. Both the rational lookahead through \(10u-1\) and one interior rational hit are reductions of this crossing, as written. They still do not produce an infinite sequence of hits.

An independent recurrence of the head residues reproduces the displayed classes: \(\{5,7\}\) at \(5\bmod12\), \(\{5,7,23\}\) at \(221,353\bmod660\), \(\{5,7,343,355\}\) at \(5\bmod2940\), and \(\{5,7,23,343\}\) at \(24113,30581\bmod32340\). The joint class of \(\{5,7,23,355\}\) is empty. The reductions modulo 60 are \(41,53\) on the 23 side and \(5,57\) on the 355 side, so the note's incompatibility is exact. The admissible coefficients lie in \(((5/8)(36/5),37/5)=(9/2,37/5)\) in the limit. For every displayed staggered family the extreme coefficients remain 5 and 7, so B1's strip and the gap \(15/148\) survive. The rays 15 and 17 stay outside those zero classes.

## 3. The denominator \(q/3\) and the mask \(M_i/q\)

**Paper proof, re-derived.** For \(i\in W_q\) one has \(q<i\le5q/4<4q/3\). The only multiple of \(q\) in range is the removed core index \(q\). The multiples of \(P=q/3\) are \(P\), \(2P\), and \(3P=q\). The pure powers \(P\) and \(q\) are removed with the core, and \(2P\) remains. Every other index has smaller 3-valuation, so the retained lcm loses exactly one factor 3 and the reduced denominator of \(Y_i\) has 3-part \(P\). The single leading term is \(2^{i-2P-1}/P\), and \(PY_i\equiv2^{i-2P-1}\pmod3\). For every other odd prime, once the packet exceeds the fixed ray set \(D\), the maximal prime power through \(i\) remains an admissible index. The odd lcm on the window is therefore \(M_i/3\) for all large packets.

Seeding the factor \(3^h\) into the Chinese remainder moves that block out of the rounded mask. At \(h=0\) the mask is \(M_i/3\). At \(h=a-1\) it is \(M_i/q\). The signed rounding gap remains the B2 gap \((-1/4,1/(4(i+D_h+1)))\), including when the single deep head replaces the row-wise heads: \(M_h2^{i-t}\le1/8\). Subtracting an integral ray head does not divide the original grid by 5, 7, or 35. The replay at the 30 shifts of \(W_{243}\) recovers the numerator from all five seeds \(3^0,\ldots,3^4\) and checks that the 3-part is 81.

## 4. One translate across the insertion, and the fixed anchor

**Paper proof, re-derived.** Under \(36/5<q/u<37/5\), the window \(I_-\) lies inside \(W_q\): its left edge satisfies \(35u/4>q\), and its right edge satisfies \(9u<5q/4\). The next effective 5-insertion is \(s_*=10u+J+1\), strictly between \(I_-\) and \(I_+\). Every other next original index in the listed families lies beyond \(21u/2\). The scaled heads therefore differ by exactly one term \(2^{i_+-s_*}/5\), and the omitted tails differ by its negative. The corrected ray lag is zero. On both separated windows \(P_i=L_i\), so the calibrated digit is the digit of \(Y_i^0\).

The sixty odd cells of length \(1/60\), each taken at both fifths \(1/5\) and \(4/5\), give the joint masses \((10,8,4,8)/120\) for every label. The offset-zero cells total \(40/120=1/3\). The conditional distribution \((1/3,4/15,2/15,4/15)\) has entropy strictly above \(\log3\), and the same 60-cell count is also above \(\log(16/5)\). Restoring the fifth returns the twelve off-diagonal pairs \(([v]_4,3-\lfloor v/3\rfloor)\) for \(v=0,\ldots,11\). Each has frequency \(1/12+o(1)\), so both windows have zero genuine matches and conditional entropy tending to \(\log3\). The raw surplus is a property of the uncalibrated head.

Extending the same circle class from \(i_0=q+1\) through \(21u/2\) needs a denominator larger than B2's power-of-two lower bound. Here \(r>12u/5\) and the span is \(<33u/10\). Since \(12/5<33/10\), a bound of shape \(2^r/\mathrm{poly}(r)\) does not beat the span. The prime-number theorem supplies \(\log A=r+o(r)\) in the natural logarithm of DLMF 27.2.3, hence

\[
\log_2 A=(r+o(r))/\log2,\qquad 12/(5\log2)>33/10.
\]

For large packets the translated total stays inside \(1/(200q)\) of an integer on the whole span, which is inside the core clearance \(1/(4q)\). The resulting digit is \(d(-G_i)\) and contributes no genuine match. The entry arc that preserves this clearance contains unboundedly many grid points. This existence statement uses the prime-number theorem as external input; the note cites DLMF 27.2.3 in the paragraph.

The literal adaptive head has denominator coprime to that grid. Preserving the signed comparison forces the shift into the intersection of two coprime lattices, which is the zero class, and the unwrapped numerator fixes the integer lift. Every nonzero translate from this construction fails the fixed anchor. The replay rejects the tested nonzero class at all 47 rows. Rejecting it does not identify the quarter occupied by the literal numerator. An avoiding packet that also meets the literal heads would be a zero-hit statement for \(\ln2\), and neither that statement nor its negation is proved.

## 5. What stays open

The two-word alternative and the restoration alternative are recognizable by integer arithmetic. Each would give infinitely many genuine starts if it held for infinitely many packets. The note proves neither recurrence. A single hit in a packet gives no fixed \(\gamma>0\), so it does not feed \(D^-(X;4)\le1-\gamma/8\). The off-diagonal control meets the entropy bound \(\log3\) at match proportion zero and blocks any inference from the uncalibrated post-insertion surplus.

The count transfer, the two-word enclosure, the denominator reduction, and the anchor exclusion are Paper proof. The bounds \(D^-(X;4)\le5/12\), \(D^-(X;4)\le37/40\), and \(D^-(X;4)\le5/(4\cdot3^k)\) are Conditional. Stoneham normality in base 4 is External input. The prime-number theorem is the external size estimate for the long projected translate. The row counts at \(q\le243\), the class list, and the synthetic carry and witness checks are a Finite certificate. `OB-12` is untouched and stays Open. The unconditional target \(D^-(\ln2;4)<1\) stays Open. No benchmark status changes.
