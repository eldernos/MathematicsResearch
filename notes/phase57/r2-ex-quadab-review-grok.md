# R2-Ex-QuadAB-Grok review of two-trit carries and higher-radix leading coefficients

**Reviewer:** R2-Ex-QuadAB-Grok (Grok 4.7), cross-provider audit of W2-Ex-QuadAB.
**Targets:** [w2-ex-quad-ab-astra.md](w2-ex-quad-ab-astra.md), [phase57_w2_ex_quad_ab_astra.py](../../scripts/phase57_w2_ex_quad_ab_astra.py).
**Scope:** The four-root lifted and raw bands, the synchronized two-trit cap and the period-8 one-trit lock, the projected 13-trit caps and the 16 archived grafts, the base-\(2^k\) leading coefficient with its empty-run charge, the conditional base-9 pair counts and mod-3 escape, the reflected zero-carry fix, and the evidence labels. This is a cross-provider AI review. It is not independent human peer review, and it changes no evidence label, registry entry, or benchmark status.

## Verdict

**Accept.**

No Critical, Major, or Minor findings. One Nit is recorded below; it does not affect a stated bound. The lifted bands, the caps of 2 and 1, the constant \(K_{k,L}\) in (5), the coefficients \(27/34\), \(6/5\), and \(3/2\), and the strict improvements over \(1/96\) and \(7/48\) all re-derive exactly. The boundary, carry, and endpoint terms in §3 stay inside the \(O(A_k(N))\) error and do not enter the leading coefficient. `OB-02` remains **Open**.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

**N-1. The projected caps are introduced with the bold label Conditional.** The integers 665, 882, 915, and 1464 are unconditional outputs of the 4000-cell relaxation. The next sentence already calls that computation a finite certificate, and §5 files the replay as a **Finite certificate**. The hypothetical avoider is only the reading of the cap.

## What was re-derived

**Lifted bands and the raw \(\sqrt8\) obstruction.** With \(h=3^m\), \(P=\lfloor ht\rfloor\), and \(v=ht-P\), the identity \(Q/h+G(v)=0\) holds for \(G(v)=Dv-v^2/h\). The enclosure (1) is the image of \(-G(v)/p\) on an outer cylinder: \(d=\lfloor10^{12}D\rfloor\) gives the lower end from \(D<(d+1)/10^{12}\) and \(v<(z+1)/s\), and the upper end from \(D\ge d/10^{12}\), \(v\ge z/s\), and \(v^2/h\le(z+1)^2/(s^2 h_0)\). Irrationality omits the cylinder endpoints, so a strict separation from every integer translate of the closed band is a genuine obstruction to an all-outer continuation.

For \(\sqrt8\), \(D=\sqrt{32}\) lies in \((5.65,5.66)\). Before the \(v^2/h\) correction the cylinders \(00\), \(02\), and \(20\) project to
\[
[0,D/9],\quad[2D/9-1,3D/9-1],\quad[6D/9-3,1)\cup[0,7D/9-4].
\]
The tight seam, between the right end of \(02\) and the left piece of \(20\), has length \(2-D/3\). Since \(161^2=25921>23328=32\cdot729\),
\[
2-\sqrt{32}/3>1/81.
\]
Subtracting \(v^2/h\) moves that left end further left. The right end, at \(v=1/3\), moves left by at most \(1/(9h)\le1/729\), which is less than the unperturbed overlap. The other seams are several times longer than \(1/81\). An inner enclosure of the three images at \(h=81\), using \(5656/1000<\sqrt{32}<5657/1000\), still covers the circle. The raw phase therefore has no two-trit gap coming from those cylinders alone. The three-trit band \([1,19]/1000\) is a separate exclusion, checked by the same enclosure at \(h_0=81\). The four lifted bands and the eight raw pair bands are the same enclosure at \(h_0=3^4\) or \(3^{12}\), including the replay of \([4/81,1/2]\).

**Pair charge.** For \(a_i=a_j=2\) and \(m=i+j-4\), the column weight is \(4/81\) on a diagonal and \(8/81\) for the two orders of a distinct pair. Both lie in the \(\sqrt5\) band \([25,503]/1000\). If the next \(\ell\) trits are outer, \(\{S_m\}\) misses that band, and \(S_m\ge b\) with every other term nonnegative, so \(S_m\) clears the upper endpoint. The resulting excess is
\[
503/1000-8/81=65/162+3/1000.
\]
The same comparison places \(4/81\) and \(8/81\) in the \(\varphi\), \(\sqrt2\), and \(\sqrt8\) cells of the table.

**Two-trit cap.** On a genuine depth-\(n\ge20\) cylinder, \(0<F'<D+2\cdot3^{-20}\). The four derivatives are \(2\sqrt5\), \(\sqrt5\), \(2\sqrt2\), and \(\sqrt{32}\), each strictly below the corresponding \(3p\) with \(p\in\{1,4\}\). One outer digit therefore moves \(3^a F\) by less than \(p\), so each of the two outer first digits contributes at most one root of \(3^a F(\xi)\in p\mathbb Z\). Adjacent witnesses that share \(m+2\) digits have \(3^{m+1}F\)-values differing by less than \(p\) and lying in \(p\mathbb Z\), hence they coincide. One such root witnesses every later window, and the half-open endpoint is included by the ceiling test. The cap is 2 for every \(s\ge2\).

The joint period matches the doubling. For \(\xi=2\eta+K\),
\[
h F_y(\xi)=4\,h F_x(\eta)
\]
in both pairs \((K,\sqrt5,\varphi-1)\) and \((K,\sqrt8,\sqrt2)\). A small-row integer value is exactly a large-row multiple of 4.

**Integral carry and the one-trit lock.** The head
\[
T_m=-\sum_{i+j\le m}a_ia_j3^{m-i-j}-BP-C\,3^m
\]
is an integer, \(T_0=-F(a_0)\), and \(T_m=3T_{m-1}-c_m\) with \(c_m=(2a_0+B)a_m+R_m\). For outer digits past \(L\) and \(m\ge2L\), the length-\(L\) square produces \(-3^{m-2L}Q_L\). Each late diagonal contributes \(-4\cdot3^{m-2i}\equiv-4\pmod8\). The two orders of a distinct late pair contribute \(-8\equiv0\). Both orders of an early–late pair contribute \(-4a_j3^{m-i-j}\equiv-4a_j\pmod8\). The late linear term is exactly \(-2B\sum 3^{m-i}\). That is (4), including odd \(B\). The script's 11,520 checks are this congruence on all four rows, both early trits, and every outer suffix of length 6.

On a genuine anchor, \(F'<8\), so \(3^a F\) varies by less than 8 across the whole cylinder. The period-8 test therefore has at most one root. Level 0 is attained at the true root, and the number of passing outer strings of length \(s\) is the indicator that those \(s\) genuine trits are outer. For the positive root, \(0<G(v)<D\le\sqrt{32}<6\), so \((\lambda_m-\lfloor S_m\rfloor)\bmod8\) is \(\lceil G(v)\rceil\in\{1,\ldots,6\}\).

The finite windows attain 2 and 1 at depths 45364, 1476, 21278, and 9132, with labels \((-1,0)\), \((0,2)\), \((0,2)\), and \((-1,0)\). Attainment for every large \(k\) is not claimed. At the sixteen archived grafts the first projected-band failures are
\[
(0,0,0,1),\ (16,0,8,15),\ (5,1,14,10),\ (1,8,6,6),
\]
and the first joint two-trit failures are
\[
(0,0,0,0),\ (1,0,0,2),\ (1,0,0,2),\ (0,0,4,0).
\]
All sixteen length-16 trees at anchors 14, 18, 32, and 128 are empty. The open paragraph is accurate: a bridge still allows one shifted quadratic, Mahler's membership question stays open, and the argument supplies neither a universal graft rejection nor an infinite projected survivor.

**Binary leading coefficient.** The two displays of \(K_{k,L}\) agree. With \(\sum_{j=1}^L 2^{j-1}=2^L-1\) and \(\sum_{j=1}^L j\,2^{j-1}=1+(L-1)2^L\),
\[
\sum_{j=1}^L 2^{j-1}(2k+j-2)=(2k+L-3)2^L-2k+3,
\]
which is the denominator identity under (5). Direct substitution gives \(K_{2,1}=8/7\) and \(K_{3,2}=12/13\).

The carry (6) is the tail of \(y^2+By=C\). Integrality starts from the positive integer \(C=y(y+B)\), and \(T_m\ge1\) because a zero tail would be dyadic. The bound \(r_{m+h}\le S(m+h-1)\) gives \(T_m\le S(m)+B+2\). A cut with \(T_m=1\) has \(r_m+Ba_m\) odd, so the diagonal or the bit \(a_m\) is present, and there are at most \(1+2S(M)\) such cuts on \([0,M]\).

Block columns from an unordered pair lie in an integer interval of span \(2k-1\), so they meet at most \(2k+j-2\) windows of length \(j\). Off-diagonal order does not add columns. Hence a window of length \(j\) is nonempty for at most \((2k+j-2)U_N\) cuts, and \(\sum_{n\le M}r_n\le k^2 P_N\), with the endpoint blocks \(b+d=N+1\) included and the blocks \(b+d\ge N+2\) excluded because their least column is \(M+2\). The script's 18,720 masks are this cover for \(k\le4\), three blocks, and \(j\le4\); the general span is the argument above.

On a retained cut the last \(L\) bits vanish, so an empty pair window of length \(j\) doubles the carry exactly. If \(q\) is the longest such window, \(T_n\ge2^{q+1}\). The nesting
\[
2+\sum_{j=1}^q 2^j=2^{q+1}=2^{L+1}-\sum_{j=q+1}^L 2^j
\]
produces
\[
\sum_{n=1}^M T_n\ge 2^{L+1}M-\sum_{j=1}^L 2^j(2k+j-2)U_N-O_L(S(M)+1).
\]
The exceptional cuts are the initial segment, the \(O(S(M))\) one-bits, and the \(O(S(M))\) cuts with \(T=1\), each spoiling at most \(L+1\) indices. Summing (6) gives
\[
\sum_{n=1}^M r_n=\sum_{n=1}^M T_n+2(T_0-T_M)-BS(M).
\]
Here \(|T_M|\le S(M)+B+2\) and \(S(M)\le k A_k(N)\), so \(2(T_0-T_M)-BS(M)\) and the empty-window error are \(O_{B,k,L}(A_k(N)+1)\). With \(2U_N\le P_N+A_k(N)\) they move into the denominator and leave
\[
P_N\ge K_{k,L}N-O_{B,k,L}(A_k(N)+1).
\]
No truncated window, diagonal block, or carry-\(1\) term contributes a multiple of \(N\).

The quarter-circle step is exact: \(\int_0^{\sqrt x}\sqrt{x-t^2}\,dt=\pi x/4\). If the limsup is finite and \(H\) lies strictly above it, \(P_N\le H^2\pi N/4+O(\sqrt N)\). Comparing with (7) yields (5). For \(L=2\),
\[
K_{k,2}=\frac{8k}{k^2+6k-1}>\frac2k
\]
because the denominator \(2k-1+(k^2-2k+3)/4\) is smaller than \(k^2\) precisely when \(3(k^2-2k+3)>8\), which holds for every integer \(k\ge2\). Thus \(2\sqrt{K_{k,2}/\pi}>\sqrt{8/(\pi k)}\). The base-4 and base-8 specializations are \(2\sqrt{8/(7\pi)}\) and \(2\sqrt{12/(13\pi)}\).

The comparison with \((c+1/12)/\sqrt2\) is strict. The alternating tails give
\[
\pi/4>1/2-1/24+1/160-1/896+1/3-1/81>25/32,
\]
so \(c<8/5\). The quarter disk in the unit square gives \(c^2>2\). The rational inequality \(2(8/7-1)>2(1/12)(8/5)+1/144\) has difference \(61/5040\). Replacing the leading 2 by \(c^2\) and \(8/5\) by \(c\) preserves the inequality, and
\[
c^2(8/7-1)>(c+1/12)^2
\]
is the same statement as \(c\sqrt{8/7}>c+1/12\). Dividing by \(\sqrt2\) is the base-4 claim.

The conjugate transfer is an identity of digits. Since \(s\in\mathbb Z\), \(\{\alpha'\}=1-y\), and
\[
\lfloor b^n(1-y)\rfloor=b^n-1-\lfloor b^n y\rfloor
\]
for non-terminating \(y\). Successive differences send each digit \(d\) to \(b-1-d\). Nonzero digits of \(\alpha\) are exactly the non-maximal digits of \(\alpha'\).

**Base-9 counts.** The reflected polynomials are \(X^2-6X+4\), \(X^2-3X+1\), \(X^2-4X+2\), and \(X^2-6X+1\), each with derivative bounded by \(\sqrt{32}<6\). The forward carries are positive because \(S_m\ge0\) and \(G(v)>0\). In either sign, \(T_m>-7v_m\), so a negative carry forces \(v_m>1/7\) and a nonzero trit within two places. Those trits, together with the early prefix, bound the negative cuts and \(|T_m|\) by \(O_H(Z(X)+1)\). Summing \(3v_m=b_{m+1}+v_{m+1}\) gives (9).

For radicals, even \(B\) removes the linear term modulo 4 and (4) collapses to \(T_m\equiv3^{m-2H}(d-U^2)\pmod4\). The four rows give the printed table: \(\sqrt5\) is odd or \(0\bmod4\) according to the parity of \(U\), \(\sqrt2\) is \(2\bmod4\) or odd, and \(\sqrt8\) is \(0\bmod4\) or odd. For \(\varphi-1\), both \(Q_m\) are odd for every odd height. At \(m\ge2H\) every surviving product has a late factor 2, and the two orders share the exponent \(3^{2m-i-j}\), so \(3^m S_m\equiv0\pmod4\) and \(T_m\) is odd in both parities of \(U\).

The block-column span is 3, so one unordered pair meets at most \(j+2\) windows. Four ordered trit pairs, each of product 4, contribute at most 16 to \(\sum R_n\). The charge \(p+\sum_{j=1}^q 2p\,3^{j-1}=p\,3^q\) is at most \(T_n\) on a positive retained cut. Over the \(2(v-u)\) cuts in \((2u,2v]\),
\[
\sum T_n\ge 2p\,3^L(v-u)-p\,3^L J_0-p P\sum_{j=1}^L 3^{j-1}(j+2)-O(M).
\]
The summed recurrence contributes the factor 2 in front of \(\sum T_n\), and \(U\le(P+M)/2\) puts \(2p\sum 3^{j-1}(j+2)\) into the denominator. The result is (10). The weight sum equals \(((2L+3)3^L-3)/4\), so \(K'_{1,3}=108/136=27/34\) and \(K'_{4,1}=48/40=6/5\).

Modulo 8, \(3^2\equiv1\), and the positive representatives have orbit maxima 3, 6, and 4 on the three types in (11). Spacing at least 2 makes a column weight \(8\sum 3^{m-k}\) at most 3 when the preceding cut is selected and at most 1 otherwise. Adjacent columns cannot both receive weight 3. For multiplicities \(1,2,1\) every admissible pattern totals at most 8, including \(3,1,3\). Each ordered block pair therefore contributes at most 4 to the selected sum of \(S_m\), which is (12). The class \(2\bmod4\) has no late zero, and \(6/4=3/2\). The 32 mask checks are this budget for a single global parity; the spacing argument covers a parity change between runs. Forward carries never vanish. Reflected carries of odd or \(2\bmod4\) type vanish only before the fixed threshold. The only lossy reflected classes are \(\sqrt5\) with \(U\) odd and \(\sqrt8\) with \(U\) even.

For (13), stepping by 3 multiplies residues by \(3^3\equiv3\pmod8\), so each progression sees an orbit pair. The means 2, 6, 4, 4, and 8 are at least \(2\nu\). A unit at column \(k\) has progression weight \(3^{3-d_r(k)}/26\). Multiplying the resulting sum of \(S_m\) by \(26/4\) produces the coefficient \(13\nu/3\) and the zero penalty 52. The ordered weights at \(r=2a\) are exactly
\[
x^2+18xy+6xz+3y^2+2yz+9z^2.
\]
Raising the first class to \(2-b\) increases this form. At that slice the form is \(4+32b-14b^2\) when the third class is empty, and the endpoint difference \(6b(b-2x)\) is negative for \(b<4/3\). Both roots \(\delta_\nu\) lie below \(1/5\) because \(4+32/5-14/25=246/25\) already exceeds \(26/3\). The old points satisfy \(4+32/96=13/3\) and \(4+32\cdot7/48=26/3\), so the \(-14b^2\) term is the strict gain. Early products sit in the \(O(M_X)\) error and do not change these coefficients.

**Reflected zero loss.** The full tail is
\[
T_m=\sum_{i+j>m}a_ia_j3^{m-i-j}+\sum_{k>m}A a_k3^{m-k}.
\]
In a gap \(p<R\) the linear magnitude is at most \(3|A|3^{m-R}\). Ridout, applied to the fixed quadratic \(t\) and the denominators \(3^p\), gives \(R/p\to1\). This is the only external input in the argument, and the note marks it. For \(3^g>3|A|\) and \(q\) the last nonzero position at most \(R-p-g\), the square at column \(p+q\) is at least \(3^{m-(p+q)}\) on \(p\le m<p+q\), which is at least \(3^g3^{m-R}\) and strictly larger than the linear bound. The uncovered end of a long gap is at most \(\epsilon(R-p)+O(g)\). Short gaps, the initial gap, and the incomplete final gap contribute \(o(X)\) once \(M_X=O(\sqrt X)\). Thus \(J_0=o(N)\) on the stated scales, and the loss-free forms of (10) and (14) extend to the two exceptional reflected rows under this external input. The note also keeps the elementary conditional form that assumes \(o(N)\) zeros directly. The representative 8 bounds a positive multiple of 8, which is the distinction drawn after (12).

## Evidence labels

The band exclusions, the caps of 2 and 1, the digit-reading rule, the binary theorem (5), and the algebraic comparisons are **Paper proof**, with zero external inputs in §3. The uniform enclosures, the sharpness windows, the graft offsets, the 4000-cell caps, and the replay are a **Finite certificate**. The base-9 statements are **Conditional** on eventual omission of ternary 1 and on the stated sparse scales. Forward rows, and every reflected row whose late type is odd or \(2\bmod4\), need no external input for the loss-free coefficients. The two reflected zero classes use either the explicit \(o(N)\) zero hypothesis or the marked **External input** (Ridout, through the spacing argument of W1-A2 §4). Prescribed ternary 1s are not proved. [`OB-02`](../../docs/benchmarks/occurrence-benchmarks.toml) remains **Open** in the occurrence benchmark, with evidence label Open. No benchmark or registry status changes.

## Replay

The audited script is 16,645 bytes, LF endings, no CR, SHA-256 `dc97d4133bafce8dd99ef0d5e4cd8b6147fbaf7c53b5e8f890ff143f510207e5`. An independent `ast` walk counted 5,066 nodes: no `ast.Div`, no `ast.Assert`, no float or complex constant, and no `float`, `complex`, `eval`, or `exec` name or attribute. The script's own audit rejects the six mutations, and both processes below print `AST mutations 6`.

Windows x86-64, CPython 3.13.13, and Hail Linux, CPython 3.14.4, each from those script bytes:

```text
python -I -B    scripts/phase57_w2_ex_quad_ab_astra.py    exit 0   stdout 654 bytes   stderr 0
python -I -B -O scripts/phase57_w2_ex_quad_ab_astra.py    exit 0   stdout 654 bytes   stderr 0
```

All four stdout buffers are byte-identical, LF-only, SHA-256 `8d88f2dcef1e4de1bb9463842ec2cfd58405889ed84250721f7a4059ace95783`. Empty stderr has SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The transcript reports projected caps `665 882 915 1464`, lifted hits `(0,184,217)`, `(0,207,199)`, `(130,120,125)`, `(108,128,146)`, Hail baselines `173 169 200 31`, the sixteen graft offsets above, empty trees at all four Hail anchors, sharp labels `(-1,0)`, `(0,2)`, `(0,2)`, `(-1,0)`, 11,520 carry classes, 18,720 covers, and the rationals `8/7`, `12/13`, `27/34`, `6/5`, `3/2`. These are the values stated in the note.

Cross-provider AI review is not independent human peer review.
