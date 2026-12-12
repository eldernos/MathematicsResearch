# R1-A1 · Phase 58 Wave I Track A1 review (Grok)

**Reviewer:** R1-A1-Grok (Grok 4.7, xhigh), cross-provider adversarial review of `W1-A1-TernaryUnion`.
**Audited files:** [w1-a1-ternary-union-sol.md](C:/Users/chaos/MathematicsResearch/notes/phase58/w1-a1-ternary-union-sol.md), [phase58_w1_a1_ternary_sol.py](C:/Users/chaos/MathematicsResearch/scripts/phase58_w1_a1_ternary_sol.py). This review edits neither file.
**Scope:** sharp endpoints of both forcing tests, nonvanishing of the raw and reflected square residues, the modular bridge and the floor-bound separation, the cut-`100000` scan, the exact replay, and the evidence labels. No benchmark status is changed. No commit.

This is a cross-provider AI review. It is not independent human peer review.

## Verdict

**Accept with minor fixes.**

No Critical or Major finding. The two-trit band (1), the six-trit band (2), both nonvanishing arguments, and the mod-\(2^k\) bridge are correct, and the bridge genuinely fails \(0<D_m<2P_m+1\). The replay and an independent square-root scan agree on the eight small-band cuts and on \(40013\) large-band cuts. [OB-02](C:/Users/chaos/MathematicsResearch/docs/benchmarks/occurrence-benchmarks.toml) stays **Open**. The one repair is local: the denominator-\(4\) separation has a second sign pattern, and that pattern also clears \(4/81\).

| # | Severity | Where | Finding |
| --- | --- | --- | --- |
| 1 | Minor | §4, \(q=4\) | The written difference is only the opposite-sign form \(\pm(1/8-y)\). The same-sign form \(\pm(y+1/8)\) occurs as well. On \([11/5,9/4]\) its half-circle distance is at least \(1/8>4/81\), so those classes also hit \([4/81,1/2]\). |
| 2 | Nit | §1, conditional paragraph | \(v<14/250<2/27\) forces the next two trits to be \(0\) and leaves the third trit in \(\{0,1\}\), since \(27\cdot 14/250=189/125<2\). Eventual omission is what sets that third trit to \(0\). |
| 3 | Nit | §1, band (2) | The ceiling claim \(\{1,2,3,4\}\) is missing the comparison that excludes ceiling \(5\). It holds: the upper proxy of the right endpoint is strictly less than \(5-D_+\). |
| 4 | Nit | §3, bracket for \(2\zeta\) | Band avoidance for a general bridge invokes the verifier interval \(D_--2\cdot 3^{-20}<2\zeta<D_+\). Membership is true for every anchor of depth at least \(20\), because \(\{3^{20}\sqrt5\}<4068979378/7796686943<0.522\), but that comparison is not written down. |

## 1. Forcing endpoints

Notation is as in the note: \(h=3^m\), \(x=\sqrt5\), \(d=2x\), \(P_m=\lfloor hx\rfloor\), \(u_m=hx-P_m\), \(D_m=5h^2-P_m^2\), and \(r_m=(P_m^2\bmod h)/h\). The identities \(D_m=hf_h(u_m)\) and \(r_m=\{-f_h(u_m)\}=\lceil f_h(u_m)\rceil-f_h(u_m)\) are exact, and so are the prefix recurrences. The floor condition is \(0<D_m<2P_m+1\).

On an outer two-trit cylinder \(u=(j+v)/9\), \(j\in\{0,2,6,8\}\), the shift \(f_h(u)-j/2=v/2-e_h(u)\) is strictly increasing in \(u\). Its range over the four open cylinders is the single interval \((-e_h(8/9),\,1/2-e_h(1/9))\). Reflection gives outer residues in

\[
(0,\,e_h(8/9))\cup(1/2+e_h(1/9),\,1).
\]

The closed band (1) is therefore a genuine two-trit exclusion for \(m\ge4\). Both endpoints stay valid for an irrational tail, and the approaches through the cylinders \(22\) and \(00\) make them sharp for real tails. With the enclosure \(D_-<d<D_+\) from \(\lfloor10^{14}\sqrt{20}\rfloor=447213595499957\),

\[
e_h(8/9)\le 4-\Bigl(D_--\frac2{3^{20}}\Bigr)\frac89+\frac{64}{81\cdot81}<\frac4{81},
\]

and \(1/2+e_h(1/9)>1-D_+/9>503/1000>1/2\). So (1) contains \([4/81,1/2]\) for every \(m\ge4\), and it contains \([25,503]/1000\) for every \(m\ge12\).

For the six-trit test, \(326^2\cdot5=531380<531441=729^2\), so \(163d<729\) and \(j-f_h(s_j)\) increases on \(j=1,2,3,4\). The right endpoint of (2) is exactly the \(j=1\) gap. At \(h\ge3^{12}\) the four comparisons \(f_h(s_j)<j<f_h(t_j)\) hold with derivative as small as \(D_--2\cdot3^{-20}\), and the cylinders of \(163,326,489,652\) are \(020001\), \(110002\), \(200010\), \(220011\). The predecessor \(162\) is \(020000\). An upper proxy of the right endpoint still exceeds \(1/20000\), and it is strictly smaller than \(5-D_+\), which is why ceiling \(5\) cannot meet (2). Equality at \(s_1=163/729\) is the ambiguous endpoint of \(020001\) and \(0200002222\ldots\); irrationality keeps the genuine tail off that point, so the closed endpoint still forces a \(1\).

Under eventual omission the same shift gives \(1/2<r_m<521/750\) at every late cut with \(a_{m+3}=2\). The proxy \(e_h(1)<9/2-D_-+3^{-12}<7/250\) is exact, and \(2/3+7/250=521/750\). Each such \(2\) charges its own cut. Irrationality plus omission produces infinitely many \(0\)s and infinitely many \(2\)s, so either \(1\) recurs or the strict interval occurs cofinally.

## 2. Nonvanishing

If \(r_m=0\), then \(3^{\lceil m/2\rceil}\) divides \(P_m\). For \(n=\lfloor m/2\rfloor\) the quotient is the genuine prefix \(P_n\), and \(0<3^nx-P_n<3^{n-m}\). Thus \(D_n\in\{1,2,3,4\}\) when \(m\) is even and \(D_n=1\) when \(m\) is odd. Squares modulo \(9\) are \(\{0,1,4,7\}\), so \(-P_n^2\bmod9\) lies in \(\{0,2,5,8\}\). The odd case dies. The even case collapses to \(D_n=2\), hence \(P_n^2\equiv3\pmod8\), which is impossible. The reflected statement is the same argument for \(P_m+1\). Modulo \(9\) the positive defect \(\Delta\) is \(1\) or \(4\); modulo \(8\) an odd square leaves only \(\Delta=4\). Then \((U-2)(U+2)=5\cdot9^n\) with positive coprime odd factors differing by \(4\), and the only solution with \(n\ge1\) is \(U=7\), \(n=1\), hence \(m=2\). Direct floors confirm residue \(0\) for the reflection at \(m=2\) (\(P_2=20\)) and no raw zero on \(2\le m\le40\), nor any reflected zero on \(3\le m\le40\). The scan below extends both statements through cut \(100000\). There is still no positive lower bound, as the note says.

The column calculus in §2 matches the square of the fractional prefix. A pair of late \(2\)s contributes \(8/81\) at \(m=i+j-4\), and a diagonal contributes \(4/81\). Under omission that mass sits above the left end of (1), so \(S_m>1/2+e_h(1/9)\), wraps included. The geometric weights \(1/2\) and \(1/(2\cdot3^H)\), and the tail bound \(2m/3^H\), are the stated geometric series. The thin basis is the integers whose \(1\)-bits lie in the even places or the odd places. Splitting bits represents every nonnegative integer, the support up to \(N\) has order \(\sqrt N\), and every cut \(m\ge2t-1\) has a column \(m+1\) inside the prefix. The verifier’s loop is exactly the \(505\) cuts from \(7\) through \(511\). These examples bound mass. They are not avoidance proofs.

## 3. Modular bridges

For an outer word of length \(H\) and value \(z\), the tail \((z+1/4)/3^H\) is that word followed by \(0202\ldots\), because \(0202\ldots=1/4\). The Pell powers of \(9+4\sqrt5\) satisfy \(A^2-5B^2=1\), with \(A\) odd and \(B\) even, and \(|d-2A/B|<1/(2B^2)\). The grid of spacing \(M/q\) with \(q=MB/2\) is a complete set of residues because \(\gcd(A,q)=1\). The phase error is strictly less than \(1/(2\cdot3^H)\) once \(B\ge8Ms\) and \(h>16s(q+3)^2\). The rounding is at most \(1/B\), the Pell discrepancy contributes less than \(M/(4B)\), and the height error contributes less than \(1/(8s)\). For \(M\ge8\) those three terms are strictly less than \(11/(64s)<1/(2s)\). Restricting the graft carry to one parity doubles the mesh and replaces \(1/B\) by \(2/B\); the same estimate is then strictly less than \(3/(16s)<1/(2s)\). An outer trit preserves the carry because it is even, while \(h\) is odd.

Equation (3) is the expansion of \(h_t\zeta^2\). The companion \((\zeta-1)/2\) has the same integer data and carry \(c=(P-h_t)\bmod2\), and \(T_t+3^\ell MJ\) is the unreduced head plus the quadratic tail, hence the same class modulo \(M\). Since the selected prefix is at least three units below \(\lfloor hx\rfloor\), every later common cut has \((P+1)/h_t<x\), so \(D_t>2P+1\).

The same construction was run for both carries on words of length \(1\), \(2\), and \(4\) and moduli \(8\), \(16\), and \(32\), and through the audited checker for \((20,[0,2]^3,8)\) and \((24,[2,0]^2,16)\). Every phase gap was strictly inside \(1/(2s)\), every \(2\zeta\) lay above \(D_--2\cdot3^{-20}\), and the resulting left endpoint stayed below \(4/81\). The three published bridges come out of the replay: grafts \(52\), \(84\), and \(124\) at anchors \(20\), \(56\), and \(90\). The small-band side does not need the tight bracket. Because \(J<0\), one has \(2\zeta<d<D_+\), and the six-trit gap only shrinks as the derivative grows.

The limit cycle is the tail pair \(1/4,3/4\) with letters \(0,2\). On the \(1/1000\) grid the lifted cells are \(6881\) and \(4645\), both phases lie in \((503/1000,1)\), and the companion tails are \(5/8\) and \(7/8\) with carry \(1\). A \(2\)-cycle admits no strict ranking. The note’s separation between this limiting cycle and one integer orbit that follows it forever is accurate.

## 4. Denominator \(4\)

The lattice statement for \(K\ge3\) is correct: \([4/81,1/2]\) has length \(73/162>1/3\ge1/K\), so every translate meets the interior, and \(u^2/h\to0\) keeps infinitely many hits. Terminating rationals have \(r_m=0\) for all large cuts. Avoidance of the union does force \(K\le2\), and \(K\le2\) is exactly \(q^2\mid 2(3^p-1)\). The divisor enumeration in the verifier is that set.

For \(q=4\) the tails alternate between \(1/4\) and \(3/4\), and \(hy^2\bmod1/2\) alternates by \(\pm1/8\). The linear term \(-2yu\) contributes \(\mp y\) or \(\pm y\) according to the parity of the ternary valuation and the class of the numerator modulo \(4\). Both linkages occur. For \(y=58481/26244\) (numerator \(1\bmod4\)) the measured half-circle gap equals the gap of \(y-1/8\). For \(y=58483/26244\) (numerator \(3\bmod4\), valuation \(8\)) it equals the gap of \(y+1/8\), and the large band is hit at cuts \(16,19,20,23,\ldots\).

On \([11/5,9/4]\) the opposite-sign image lies in \([3/40,1/8]\) after reduction modulo \(1/2\), so its distance to \(0\) is at least \(3/40\). The same-sign image lies in \([13/40,3/8]\), so its distance to the nearest multiple of \(1/2\) is at least \(1/8\). Both exceed \(4/81\), since \(3/40-4/81=83/3240\) and \(1/8>4/81\). The diameter argument therefore covers every class, and every such rational hits the closed large band infinitely often. The prose only names \(\pm1/8\mp y\). Adding the same-sign line completes §4. The finite screen is unaffected: the replay tests \(203\) reduced fractions of period at most \(24\) and retains only the cycles \(1/4\) and \(3/4\).

## 5. Replay, scan, and labels

Independent AST walk of the verifier source, and of the six negative fixtures plus the two allowed controls `Fraction(1, 2)` and `1 // 2`, rejects `float`, `complex`, `ast.Div`, and `assert`, and accepts the source.

Both required commands were run on this host with CPython 3.13.13 (Anaconda, 64-bit):

```text
python -I -B scripts/phase58_w1_a1_ternary_sol.py
python -I -B -O scripts/phase58_w1_a1_ternary_sol.py
```

Each exited \(0\) with empty stderr. The stdout files are byte-identical, \(742\) bytes, CRLF, SHA-256 `cd24be1952816c88ab9439a3ab9b1b1d2a40f0664c26e931111c409f9b3d42f3`. The script file is \(13258\) bytes, SHA-256 `0090403680ed618c6155faac285fa8d0f6b3405ecf9269c225d05e08c7a2dd6f`. Both digests match the note.

A second scan, audited against `isqrt` every \(1024\) cuts and at the reported small hits, found the same eight cuts and the same \(40013\) large-band cuts. Every small hit has a \(1\) in the next six trits, and every large hit has a \(1\) in the next two. The words are

\[
\begin{align*}
32415&\colon 110002,\\
52432&\colon 220011,\\
66087&\colon 200010,\\
71044&\colon 020001,\\
77331&\colon 110002,\\
83146&\colon 020001,\\
83147&\colon 200010,\\
89852&\colon 110002.
\end{align*}
\]

Direct square roots reproduce \(110002\), \(020001\), \(200010\), and \(110002\) at \(32415\), \(83146\), \(83147\), and \(89852\). The kernel witness at cut \(8\) is reproduced: \(P_8=14670\), residue \(1539/6561\), following trits `21`. The opening fractional trits are `020101002112`.

The infinite statements are Paper proof. The omission dichotomy is Conditional. The scan and the period screen are Finite certificate. The target \(\forall K\,\exists m>K\) remains Open, and OB-02 remains Open. Nothing here promotes a finite count or a conditional theorem to a benchmark status.
