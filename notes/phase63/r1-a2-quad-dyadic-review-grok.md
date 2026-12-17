# Cross-provider review of reflected dyadic quadratics

Phase 63 Wave I, lane A2. Reviewer: Grok 4.7 (xAI), high reasoning, Windows CPython 3.13.13 AMD64. Read-only audit of `notes/phase63/w1-a2-quad-dyadic-astra.md` and `scripts/phase63_w1_a2_quad_dyadic_astra.py` at base `03e83e6d96c58511c3ecadd76b2fac546b3adad3`. No other phase-63 note was read. No file besides this review was written.

Cross-provider AI review is internal review, not independent human peer review.

**Verdict: Accept with minor fixes.**

The four headline claims survive hostile re-derivation. The unconditional power is an infinitely-often lower bound on the fractional ones of \(\sqrt2\) and of \(\varphi\), with exponent \(1/6\) and constant \(1/160\). The reflected term \(K_0 n^{1/10}\) stays inside the contrary envelope, which this note does not adopt as a theorem. No Critical or Major defect. One Minor evidence-label fix is listed below.

## 1. The long-weight lower bound

Under the contrary envelope

\[
 S(n)\le c\sqrt n+K_0 n^{1/10}+O(1),\qquad
 c=\sqrt{8/\pi},\quad
 K_0=\frac{(40\sqrt3)^{-4/5}}{6c\,2^{3/5}},
\]

every sufficiently large even cut satisfies \(G_{\rm long}(N)>N^{2/3}/96\).

The counting theorem in §3 is an arbitrary-support statement. With \(M=2A(2X)+S(X)\), each column of ordered multiplicity \(r\ge4\) contributes at most \(2(r-2)\) to the total degree, and each column of multiplicity \(3\) is odd, hence has a diagonal. Distinct diagonals inject those columns into the support, so the degree is at most \(M\). After deleting vertices of degree above \(\tau\), recomputed bad columns still have maximum degree at most \(\tau\) and total degree at most \(M\). For a shift \(h>0\), each of the other \(k_h-1\) starts produces a distinct bad sum in \(I_x\cap I_{x+h}\), because the two unordered representations \(\{x,u+h\}\) and \(\{x+h,u\}\) differ whenever \(h>0\) and \(x\ne u\). Thus \(k_h\le\tau+1\). The same shift bound limits \(|F_s\cap F_t|\). The rectangle count then gives

\[
 3\sum_{h>0}(k_h-2)_+\le\frac{\tau^2 M}{4},
\]

and the number of pairs at distance at most \(X/8\) is at most the displayed combination of \(X/4\), \(\tau^2 M/12\), and the restored deleted pairs. The fixed 512-cell grid has 35,666 boxes. Since \(\pi<22/7\), one has \(c^2>28/11\), and the normalized pair count exceeds \(1/4+34719/360448+o(1)\). The choice \(\tau=(3/2)X^{1/6}\) and the bound \(c/2<4/5\) produce the positive margin \(17087/81100800\). So \(A(2X)>X^{2/3}/15\) eventually along any unbounded sequence obeying the uniform square-root profile.

The passage from the envelope to that profile uses the exact summation-by-parts identity

\[
 \sum_{a\in E,\,a<i}\sqrt{i-a}
 =\int_0^i\frac{S(v)}{2\sqrt{i-v}}\,dv
\]

for the right-continuous step \(S\). Inserting \(S\le c\sqrt v+D\) produces \(P(i)\le2i+2c\sqrt i\,D+D^2\), because \(c^2\pi/4=2\). A uniform deficit \(\varepsilon\sqrt X\) on a terminal interval of length \(\varepsilon^2 X/(4c^2)\) costs at least \(\varepsilon^2 X/4\) in \(P(i)\). Together with \(P(i)\ge2i-o(X)\), this is the two-sided profile.

The coefficient 4 in the defect inequality is the reflected carry payment. With \(s_m=T_m-2\) and \(e_m=(2-T_m)_+\), parity confines \(T_m=1\) to a digit or a diagonal, and \(T_m\le-1\) occurs only on the initial segment or the last two cuts of a gap, each \(O(1)\) long before the wall \(T>-H\) breaks. Columns with \(T_m=0\) contribute \(e_m=2\) and number \(G(n)+O(S(n)+1)\). Interior columns of each such run have \(r_m=0\), so they drop out of the sum over \(r_m>2\). That restricted sum therefore absorbs only \(O(S(n)+1)\) of negative mass. Substituting the unrestricted telescope then yields

\[
 A(n)\le2\bigl(P(n)-2n\bigr)+4G(n)+O\bigl(S(n)+1\bigr).
\]

The kernel-verified Abel envelope supplies the matching upper bound on \(P\). Under the envelope the secondary term \(4cK_0 n^{3/5}\) is \(o(n^{2/3})\). The short weights are at most \((2/125+o(1))N^{3/5}\), since \(c<8/5\) gives \(c/100<2/125\).

If \(G_{\rm long}(N)\le N^{2/3}/96\) on an even cut \(N=2X\), then \(A(2X)\le(4/96+o(1))(2X)^{2/3}\). The comparison \(96^3>4\cdot60^3\) is exactly \(2^{2/3}/24<1/15\). The resulting \(A(2X)<X^{2/3}/15\) contradicts §3. Hence every sufficiently large even cut satisfies the strict bound \(N^{2/3}/96\). The same argument shows that \(G_{\rm long}(N)=o(N^{2/3})\) along any unbounded sequence of even cuts is incompatible with the envelope. An upper bound of order \(N^{3/5}\) is a stronger statement than \(o(N^{2/3})\), because \(3/5<2/3\). The weaker upper bound is already enough to rule the envelope out. The explicit shell form with denominator 320 is the same comparison, using \(2\cdot(5/3)/320=1/96\) and \(\zeta(2)<5/3\).

The implied constants in the \(O(S+1)\) terms are absolute. They contribute \(o(N^{2/3})\) and do not consume the fixed gap between \(2^{2/3}/24\) and \(1/15\). The threshold is eventually strict and non-effective, which is the quantifier the note states.

## 2. Ordinary ones of \(\sqrt2\) and of \(\varphi\)

The unconditional statement is about the fractional bits of the ordinary numbers. For \(x\in\{\sqrt2,\varphi\}\) put \(y=x-1\). Then \(y^2+By=1\) with \(B=2\) and \(B=1\) respectively, and the fractional bits of \(x\) are the bits of \(y\). They are the complements of the bits of \(z=2-x=1-y\). The overshoot is a lower bound on the ones of \(y\), hence on the ones of \(\sqrt2\) and of \(\varphi\).

The positive carries \(U_0=1\) and \(U_m=\sum_{j\ge1}2^{-j}(r_{m+j}(y)+Be_{m+j})\) satisfy \(1\le U_m\le S_y(m)+B+2\). Thus \(u_m=U_m-2\ge-1\), and \(u_m<0\) only at columns with \(U_m=1\). Modulo 2, \(r_m\) reduces to the diagonal bit. For \(B=2\), \(U_m\) is odd only on a diagonal. For \(B=1\), \(U_m\) is odd only when the column digit and the diagonal bit have opposite parity. In both cases the odd columns, and therefore the columns with \(U_m=1\), number \(O(S_y(n)+1)\). The negative parts of \(u_m\) cost \(O(S_y(n)+1)\) in the unrestricted sum and in the sum over \(r_m>2\). The minus sign in \(r_m-2=2u_{m-1}-u_m-Be_m\) keeps the same \(O(S_y)\) upper bound. One gets

\[
 P_y(n)\ge2n-O\bigl(S_y(n)+1\bigr),\qquad
 A_y(n)\le2\bigl(P_y(n)-2n\bigr)+O\bigl(S_y(n)+1\bigr).
\]

Assume \(S_y(n)\le c\sqrt n+n^{1/6}/160\) for every large \(n\). The allowance \(D=(2X)^{1/6}/160+O(1)\) is then legal through \(2X\), and \(D=o(\sqrt X)\). The profile argument gives the hypothesis of §3 for \(y\). The Abel bound at scale \(2X\) gives

\[
 A_y(2X)\le\bigl(4c\,2^{2/3}/160+o(1)\bigr)X^{2/3}.
\]

Both \(c\) and \(2^{2/3}\) are strictly less than \(8/5\), and

\[
 \frac1{15}-4\Bigl(\frac85\Bigr)^2\frac1{160}=\frac1{375}>0.
\]

Thus \(A_y(2X)<X^{2/3}/15\) for large \(X\), contradicting §3. The \(O(S_y)\) term is \(O(\sqrt X)=o(X^{2/3})\) for any fixed implied constant, so the constant \(1/160\) survives. The negation is the stated overshoot on an unbounded set of \(n\): infinitely often, which is the quantifier written in the note.

The exponent \(1/6\) is the one forced by balancing \(X^{1/2}D\) against the \(X^{2/3}\) excess from §3. It is a second-order overshoot above \(c\sqrt n\). Bailey–Borwein–Crandall–Pomerance supply a main term of order \(n^{1/2}\) for algebraic irrationals. Candidate P, as recorded in GF-539, would convert a proved upper bound \((11/200+o(1))N^{3/5}\) on the reflected long weight into an opposite-orientation excess of order \(n^{1/10}\). That upper bound stays open in this note. The positive-carry argument bounds ones of \(y\). An envelope violation for \(z\) would be a lower bound on the zeros of \(x\). The note keeps those two orientations apart, and it assumes no common subsequence of the two rows.

The finite prefixes sit far above the bound and do not prove the infinitary statement. At \(N=262144\), the reflected one-counts are \(131100\) and \(131113\), so the ordinary one-counts are \(131044\) and \(131031\).

## 3. Global control

The walls \(-H<T_m<S(m)\) at every \(m\), with \(T_0=-C\), force the represented real \(\alpha\) to satisfy \(F(\alpha)=0\). Indeed

\[
 2^{-m}T_m=-C+H\sum_{i\le m}d_i2^{-i}-\sum_{s\le m}r_s2^{-s},
\]

and \(|T_m|\le\max(H,S(m))\) sends the left side to zero. Absolute convergence of the binary square then gives \(F(\alpha)=0\). On \([0,1]\), \(F\) has the unique root \(z\). The root is irrational, so the expansion is unique. The quadratic equation is the equation of this infinite sum. Each finite prefix is controlled by the bracket and the carry recurrence, rather than by a truncated copy of \(F(z)=0\).

The bracket \(F(a_m/2^m)>0>F((a_m+1)/2^m)\) is equivalent to \(a_m=\lfloor2^mz\rfloor\), because \(F\) decreases on \([0,1]\). The genuine root meets the lower wall by the tail formula \(T_m=\sum_{s>m}2^{m-s}r_s-H\{2^mz\}\), using \(0<\{2^mz\}<1\). It meets the upper wall because \(F(a_m/2^m)>0\) subtracts a positive quantity from the prefix square, and the remaining pairs with both indices at most \(m\) and sum above \(m\) contribute strictly less than \(S(m)\) after summing the geometric series in the second index. Walls alone already exclude every other infinite expansion. Intersecting with the envelope leaves either the empty set or this one sequence, and that sequence is the control at every cut.

The failure propagation matches the planted prefixes. \(T_m\le-H\) implies \(T_{m+1}\le-H\). If \(T_m\ge S(m)\) and \(T_m>0\), then \(r_{m+1}\le S(m)\) gives \(T_{m+1}\ge S(m+1)\) and \(T_{m+1}>0\). Independent recursion on the stated supports exits at \((m,T_m,S(m))=(10,-4,5)\) for \(H=4\) and \((8,5,4)\) for \(H=3\), matching the modified witnesses recorded under BA-289. Those prefixes are infeasible. They are not used as controls.

## 4. Dyadic shells on the genuine roots

Through cut \(262144\), each genuine row has a single passing gap: \(1\to4\) for \(2-\sqrt2\), and \(3\to8\) for \(2-\varphi\). An independent direct convolution through column 4096 reproduces the radix-\(2^{24}\) square on every column, the same zero sets \(\{1,4,6,9,10\}\) and \(\{5,12,21\}\), and the same unique passes. The zero run is \([\max(p,\sigma(R-3)),R-3]\) when \(T_{R-3}=0\), and it is empty otherwise. For \(H=4\), \(\sigma(1)=0\), so the weight of \(1\to4\) equals 1 at every \(N\ge1\). For \(H=3\), \(\sigma(5)=5\), so the weight of \(3\to8\) is 0 at \(N=4\) and 1 at \(N=6\).

The successor is the next genuine one-bit. The checker computes 64 extra bits, tests the bracket on every prefix through 262,208, and requires a one-bit past the cut. Clipping uses that actual \(R\) when \(R>N\). The open gap contributes positive weight at \(N=2\) for \(H=4\), where \(R=4\), and at \(N=6\) for \(H=3\), where \(R=8\). In both rows the script records `terminal_paid=1`.

In this range \(L=N^{1/10}/100<1\), so every positive weight is long. With \(G=1\), the proposed count \(n_j\le N^{3/5}/[64 t_j(j+1)^2]\) fails for the last time at the even cut 88,816, where the occupied shell changes from 5 to 4, and \((200G)^5>11^5 N^3\) fails for the last time at 124. Both thresholds were recomputed from the single weight 1 and agree with the script. All 131,072 even cuts of each row satisfy \(50\mathcal E(N/2)\ge87\cdot(N/2)\). These are finite measurements. At \(N=262144\), \(N^{2/3}/96=4096/96>1=G(N)\). That finite comparison is consistent with the conditional status of (1), because on this prefix \(S(N)\) is about \(N/2\). No finite prefix with an unspecified additive constant settles the envelope.

The rational screen that would make the original shell counts sufficient is the exact positive fraction in (5). The fifth-power comparison \((2/3)^5 67^5<40^4\cdot9\cdot8\) is \(4cK_0<1/67\). On the cuts (10), \(K=2^{21}\) charges at most \((1/4+o(1))G(N)\) to the heavy multiplicities, and the remaining long weight is at least \((1/128-o(1))N^{2/3}\). The constants \(10/1536+1/1024=23/3072<1/128\), \(8\cdot2^{16}\cdot4=2^{21}\), and \(820>4096/5\) all check. The test (14) is left unproved, as the note says.

## 5. Replay, AST, and line endings

Both audited files are pure LF.

| File | Bytes | CR | SHA-256 |
| --- | ---: | ---: | --- |
| `notes/phase63/w1-a2-quad-dyadic-astra.md` | 25,622 | 0 | `25169b74ce25f32ef7c19481b80813566a31fca6209bfa84be0d9a266eb7ac57` |
| `scripts/phase63_w1_a2_quad_dyadic_astra.py` | 10,756 | 0 | `b3584c796d495a34d3a3494185980d1aba78d576e388170b8fb713f21c87c193` |

Local commands, from the repository root:

```text
python -I -B scripts/phase63_w1_a2_quad_dyadic_astra.py
python -I -B -O scripts/phase63_w1_a2_quad_dyadic_astra.py
```

Each exited 0. Stdout was byte-identical across the two modes: 711 bytes, SHA-256 `8c2cc70c08f738695a9536525563e9ef15d35de7f3e8c894afcf4fd90445631d`. Stderr was empty: 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. These are the hashes stated in the note. This audit did not repeat the Hail run. The source hash was unchanged by the replay.

The table rows match the stdout exactly, including \(S\), \(\mathcal E(N/2)\), \(G=1\), shell indices 5 and 4, 32,762 and 32,893 eligible gaps, 2,719 positive triple-subsets, and 10,118 repeated terminal lengths. An independent AST walk found no `ast.Div`, no `ast.Assert`, no float literal, no complex literal, and no negative or non-literal power. The 14 negative fixtures are present. Under `-O` the same certificates print, so the live checks are `ValueError` paths.

## 6. Evidence labels

| Claim | Label in the note | Audit |
| --- | --- | --- |
| Long-weight bound (1), via §3 and (4) | Opening line says Paper proof; §4 says Lean-supported paper proof | Mathematics holds. The Abel upper bound is kernel-verified (`pairMass_le_abel_envelope`, `NormalityChecker/Phase57QuadraticFamily.lean` line 521). See Minor 1. |
| Cofinal cuts (10) | Paper proof | The growth and localization arithmetic holds, given (1) and the Phase 62 Abel liminf \(7/4\). It inherits the Abel input through (1). |
| Ordinary \(n^{1/6}/160\) overshoot | Lean-supported paper proof | Holds for fractional ones of \(\sqrt2\) and of \(\varphi\), infinitely often. |
| Shell bounds, (14), and the original \(11/200\) budget | Conditional or Open | Left conditional or open. |
| Ridout spacing | External input | Named, and kept separate from (1), (7), and (10). |
| Cuts through 262,144 | Finite certificate | Replayed. Does not settle the envelope, BC-01, or BC-04. |

BC-01 is \(\sqrt2\) and BC-04 is \(\varphi\). The ordinary overshoot is compatible with about \(n/2\) ones. The note claims no benchmark change and no new Lean verification. GF-539 is the registry block at the linked line. BA-285 and BA-289 are the linked barrier blocks, and the planted exits match their witnesses.

## Findings

**Critical.** None.

**Major.** None.

**Minor.**

1. The opening labels of (1) and of the cofinal growth statement say Paper proof. The proof of (1) invokes (4), whose upper bound on \(P(n)\) is the kernel-verified Abel envelope, and §4 already marks that application Lean-supported paper proof. The growth statement uses (1). The opening labels should say Lean-supported paper proof, in line with the body and with `pairMass_le_abel_envelope`.

**Nit.**

1. The ordinary finite check uses \(0<U_m\le m+2+H\). The paper wall is \(1\le U_m\le S_y(m)+B+2\). Positivity is checked. The asymptotic argument does not read the looser finite ceiling.
2. The remark that an exponent strictly between \(2/3\) and \(3/4\) meets neither comparison is right. The endpoint \(3/4\) is the BA-289 adversary exponent and is not re-derived in this note.
3. The exceptional budget \((7/2400+o(1))N^{3/5}\) fits under \(11/200\) because \(\zeta(2)\le5989/3600\) leaves a further gap \(11/115200\) after \(10/192+7/2400=11/200\). The sentence holds with that strict gap included.

## Disposition

Accept the theorems, the orientation split, the uniqueness statement, the finite certificate, and the open status of the \(11/200\) long-weight bound. The only change requested is the opening evidence label in Minor 1.
