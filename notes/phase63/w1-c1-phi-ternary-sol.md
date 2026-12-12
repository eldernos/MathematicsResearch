# Phase 63 Wave I C1 · Ternary digit 1 in the golden ratio

**Open.** For every anchor \(M\ge0\), does some \(i\ge M\) satisfy \(\{3^i\varphi\}\in[1/3,2/3)\)? Equivalently, do the greedy ternary trits of \(\varphi\) contain infinitely many ones? A hypothetical last 1 at position \(M\) fixes the actual prefix through that cut. All the identities below apply at every \(M\), including \(M=0\) if there has been no 1.

**Paper proof.** The initialized square gives a congruence equivalent to genuine pair-sum equality and an exact test for an individual 1. The two near-doubling checks at a shared endpoint have an exact difference in which the terminal word cancels. An outer continuation with exact initialized transport can avoid both proposed bin collisions if it loses the genuine floor bracket. With the bracket in place, zero edges do force four-term collisions with multiplicity three. These facts leave the requested pair-sum, post-2 product and balanced-column implications under avoidance open.

Inputs are [Phase 62 A1](../phase62/w1-a1-ternary-shallow-sol.md), [A2](../phase62/w1-a2-ternary-complexity-astra.md), [Wave II exchange](../phase62/w2-ex-ternary-a-astra.md), [GF-537](../../docs/registry/GF.toml#L8225) and [BA-287](../../docs/atlas/barriers.toml#L4615). The Subspace Theorem proof below is re-derived for this lane from the inputs. The finite replay has no role in that proof.

## 1. Absolute floors, initialized squares and the middle interval

**Paper proof.** Put \(x=\varphi\), \(b=-1\), \(c=1\) in \(x^2+bx=c\), and \(\lambda=2x-1=\sqrt5\). Write \(Q_i=3^i\), \(P_i=\lfloor Q_i x\rfloor\), \(u_i=Q_i x-P_i\), \(B_i=2P_i-Q_i\), \(d_i=P_i-3P_{i-1}\) for \(i\ge1\), and
\[
F_i=Q_i^2+P_iQ_i-P_i^2,\qquad B_i^2+4F_i=5Q_i^2 .
\]
The polynomial \(t^2+B_i t-F_i\) is increasing on \([0,1]\), has root \(u_i\in(0,1)\), and has endpoint values \(-F_i\) and \(B_i+1-F_i\). Thus \(0<F_i<B_i+1=2P_i-Q_i+1\). Conversely this bracket for an integer \(P_i\) in the integer cell of \(x\) identifies the floor. In particular
\[
 Z_i=\frac{F_i}{Q_i}=\lambda u_i-\frac{u_i^2}{Q_i},\qquad
 d_{i+1}=1\ \Longleftrightarrow\ 3 B_i+1<9 F_i<6 B_i+4 . \tag{1}
\]
The endpoints in (1) come from \(t=1/3,2/3\) and are strict by irrationality. For \(i=M+k,\ H=3^k,\ v=P_i-HP_M\), expansion gives
\[
 B_i=H B_M+2v,\qquad F_i=H^2F_M-H B_Mv-v^2. \tag{2}
\]
This transports the specified anchor, and also holds with trial floors for a real \(y\) in the same integer cell. At a cut \(i>M\) after 2, \(P_i\equiv v\equiv2\bmod3\). Then \(F_i\equiv2\bmod3\), \(F_i\) is odd, and \(v_5(F_i)=1\) if \(5\mid B_i\) and zero otherwise, by the completed square. The factor left after removing primes of \(6\cdot5\) can have unbounded size and varying prime divisors.

For that same anchor let \(a_j=d_{M+j}\), and define the ordered column \(R_k^{(M)}=\sum_{j=1}^{k-1}a_j a_{k-j}\), the old-square mass \(S_k^{(M)}=\sum_{1\le j,l\le k,\;j+l>k}a_j a_l 3^{k-j-l}\), and the carry \(T_0^{(M)}=F_M\), \(T_k^{(M)}=3T_{k-1}^{(M)}-B_M a_k-R_k^{(M)}\). Splitting \(v^2/H\) at column \(k\) in (2) gives
\[
 F_i=H\big(T_k^{(M)}-S_k^{(M)}\big),\qquad
 I_i=\left\lfloor\frac{D T_k^{(M)}-\lceil D S_k^{(M)}\rceil}{Q_M}\right\rfloor,
 \qquad D=3^\ell. \tag{3}
\]
For the bin identity, when dividing by the integer \(Q_M\), flooring the numerator first preserves the final floor. The incoming carry in (3) is \(F_M\). The update also changes its linear coefficient to \(B_M\). The absolute columns from before \(M\) are retained when computing at anchor zero.

Hereafter \(T_i=T_i^{(0)}, S_i=S_i^{(0)},R_i=R_i^{(0)}\). Under outer avoidance after \(M\) let \(e_j=d_j/2\) for \(j>M\). For every \(i>2M\), define \(g_i=\sum_{j=1}^M d_j e_{i-j}+\mathbf{1}_{2\mid i} e_{i/2}\), with the last term present only for even \(i\). Then
\[
 R_i\equiv4g_i\pmod8,\qquad t_i\equiv3t_{i-1}-d_i-4g_i\pmod8,\qquad
 t_{2M}=T_{2M}\bmod8. \tag{4}
\]
Two late off-diagonal trits contribute a multiple of 8, an early/late pair contributes \(4d_j e_{i-j}\), and the late diagonal contributes \(4e_{i/2}\). The initial residue in (4) therefore still depends on the genuine prefix. Set \(C_i=\lceil D S_i\rceil\). On the genuine orbit \(I_i=D T_i-C_i\) and \(0\le I_i<\lambda D\), so
\[
 I_a+I_b=I_c+I_d\ \Longleftrightarrow\
 C_a+C_b-C_c-C_d\equiv D(t_a+t_b-t_c-t_d)\pmod{8D}. \tag{5}
\]
Both sums lie in \([0,8D)\). This uses the old square at full bin resolution. The carry residue by itself has eight values, while the congruence has \(8D\) classes. In particular (4) does not give a linear bound on the range of (5).

## 2. Near doubling and exact loss of information

**Paper proof.** For \(m\le n\le2m\), set \(A=3^{2m-n}\), \(h=3^{n-m}\), \(w=P_n-hP_m\), and \(r=P_m^2\bmod A\). On the genuine row,
\[
 F_m\equiv-r\pmod A,\qquad
 \frac{F_m}{A}-\lambda w=\lambda u_n-\frac{u_m^2}{A},\qquad
 hu_m=w+u_n . \tag{6}
\]
For equal deficits \(a=2m-n\ge1\) at two post-2 sources \(m,m'\), equality of their residues \(P_m^2,P_{m'}^2\bmod3^a\) holds exactly when their last \(a\) trits agree. The two prefixes are 2 modulo 3, so \(P_m+P_{m'}\) is a unit and divisibility of their square difference reduces to divisibility of \(P_m-P_{m'}\). Thus the residue retains the full suffix of that length on this cut set. There are \(2^{a-1}\) such suffixes available under avoidance when the suffix is wholly past \(M\).

For trial floors of \(y\) with \(u_i(y)=Q_i y-P_i(y)\) and \(\kappa=1+y-y^2\), the exact discrepancy is
\[
 E_{m,n}=\frac{F_m+u_m(y)^2}{A}-\lambda(w+u_n(y))
        =Q_n\kappa+2(y-x)h u_m(y). \tag{7}
\]
An absolute bound on \(E_{m,n}\) along any sequence with \(m\to\infty\) forces \(\kappa=0\), by dividing by \(Q_n\). This identifies \(y=x\) in the given integer cell. Small residues modulo 1 or a larger fixed integer do not provide that bound.

For two source cuts \(m,m+1\) and the same endpoint \(m+1\le n\le2m\), write \(D_m=F_m/A-\lambda w\) and \(D_{m+1}=F_{m+1}/(9A)-\lambda(P_n-(h/3)P_{m+1})\). With \(d=d_{m+1}\) the exact difference on the genuine row is
\[
 D_{m+1}-D_m=\frac{2d u_m}{3A}-\frac{d^2}{9A}. \tag{8}
\]
This follows by inserting \(F_{m+1}=9F_m-3 B_m d-d^2\). Thus the second unrounded constraint with the same endpoint adds no independent long-word term. The earlier-square terms still matter in the rounded tests, for which the projections modulo 1 can lose the entire integer discrepancy.

For the exact-doubling tests \(n=2m\) and \(d_{m+1}=2\), round \(u_j(y)\) down to \(a_j^*=3^{-K}\lfloor3^K u_j(y)\rfloor\) and use the two arguments \(\lambda(w+a_n^*)+(r-(a_i^*)^2)/3^{2i-n}\) for \(i=m,m+1\). The exact argument modulo 1 is \(-E_{i,n}\) by (7). Its difference between sources is \(4\cdot3^{m-1}(y-x)\bmod1\). In the rounded difference the terminal rounding cancels, and the two earlier-square corrections differ by less than \(2\cdot3^{-K}\). So two passes at tolerance \((9/4)3^{-K}\) yield \(\|4\cdot3^{m-1}(y-x)\|<(13/2)3^{-K}\). At successive retained cuts with gap \(g\), the signed errors \(s,s'\) satisfy \(3^g s-s'\in\mathbb Z\). A bound \(3^g(13/2)3^{-K}+(13/2)3^{-K'}\le1\) forces equality to zero. Without that bound, propagation across the gap needs an additional argument. A1 handles bounded gaps or increasing precision, and the Wave II sparse construction separates those cases from fixed-precision passes only on selected cuts.

**Finite certificate.** With the genuine eight-trit anchor, six zeros and then `22`, one graft passes both \(K=4\) tests at \(m=42,148,360\). The selected eligible checkpoints \(39,43,145,149,356,358\) each fail at least one test. The complete depth-726 graft is specified by the local words and masks in the checker. All nine tested floors at \(m,m+1,2m\) for the three passes violate the upper genuine bracket, even though (2) holds from the original anchor. The checker also verifies the congruence \(R_i \equiv 4 g_i \pmod 8\) of (4) on all 710 late columns, and checks the carry-residue identity of (4) at cuts 42, 148, 360, and 720. The infinite sparse-pass construction in the Wave II input, recorded in BA-287, supplies the separate cofinal obstruction.

## 3. Independent derivation of separation

**External input.** Schlickewei's \(p\)-adic Subspace Theorem for primitive integer vectors is used with \(S=\{\infty,3\}\) and \(|3|_3=1/3\). In dimension \(N\ge2\), choose \(N\) linearly independent forms at each place, algebraic at infinity and rational at 3 in this application. The primitive integer vectors for which the product of the \(2N\) absolute values is at most \(\|\mathbf v\|_\infty^{-\epsilon}\) for fixed \(\epsilon>0\) lie in a finite union of proper rational subspaces. This is the equal-number case of (1.1). [Evertse, The p-adic Subspace Theorem, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1)

**Paper proof.** Start with \(t\ge1\) distinct limiting ratios \(r_j/\ell\to\theta_j>0\). Suppose polynomials of bounded total degree \(d\) in the genuine \(u_{r_j}\) give an infinite sequence of values of magnitude \(\le3^{-\delta\ell}\), \(\delta>0\). Each polynomial is nonzero and its coefficients are \(a_\nu+\lambda b_\nu\), with integers \(a_\nu,b_\nu\) of size \(\le3^{o(\ell)}\). Turn those integers into coordinates \(V_{\nu,0},V_{\nu,1}\) for all monomials up to degree \(d\). Let \(X_j,Y_j\) evaluate to \(P_{r_j},3^{r_j}\), so \(E_j=X_j-xY_j\) evaluates to \(-u_{r_j}\). The offending evaluation is now that of the fixed polynomial
\[
 D_0(E,V)=\sum_{|\nu|\le d}(V_{\nu,0}+\lambda V_{\nu,1})(-E)^\nu.
\]

Use the rational polynomials of degree at most \(d+1\) in \(X,Y,V\). Choose an infinite subsequence on which the rank of the span of the rational evaluation vectors is minimal among infinite subsequences. Let \(\mathcal K\) be its common rational evaluation kernel. Any further infinite subsequence has the same kernel. Its scalar extension to \(\mathbb Q(\lambda)\) is the common kernel over that field, by writing each polynomial in the rational basis \(1,\lambda\) before evaluation at rational points. In the quotient choose a rational basis represented by integer polynomials including 1. Its evaluations give primitive integer vectors of height at most \(3^{H\ell}\) for some fixed \(H>0\). The quotient has dimension at least two since \(Y_1\) is unbounded and is independent of 1 there.

Assign weight zero to \(E,V\), and weight \(\theta_j\) to \(Y_j\). An archimedean monomial basis in \(E,Y,V\) has upper size bounds \(3^{\ell w+o(\ell)}\) in grade \(w\). The rational monomials \(X^\alpha Y^\beta V^\gamma\), assigned \(w=\theta\cdot\beta\), have 3-adic size at most \(3^{-\ell w+o(\ell)}\) by integrality of \(X,V\). The two full lists have identical weights. The span of rational monomials of weights above any threshold, extended to \(\mathbb Q(\lambda)\), equals the corresponding span in \(E,Y,V\). Indeed substituting \(X_j=E_j+xY_j\) only raises the weights of the additional terms, and the inverse substitution has the same property.

Choose pivots in \(\mathcal K\) from highest weight down in the archimedean monomials, and from lowest weight up in the rational monomials at 3. The complementary monomials at each place give bases of forms on the quotient. For a threshold \(w\) between consecutive grades, the difference of the counts of deleted weights above \(w\) is
\[
 \dim\mathcal K-\dim(\mathcal K\cap {\cal R}_{\le w})-
                     \dim(\mathcal K\cap {\cal R}_{>w}) .
\]
The first count is the rank of the projection to weights above \(w\). The second is the rank supported entirely above \(w\) by the low-pivot choice and the equality of the two high-weight filtrations. Thus the difference is nonnegative. Summing with the positive grade gaps yields a nonnegative difference \(J\) of the sums of deleted weights. If all these differences vanish, the kernel splits at every threshold, hence splits into grades. This also handles coincident sums of the \(\theta_j\) without separating tied monomials.

The combined product of the quotient forms is at most \(3^{-J\ell+o(\ell)}\). When \(J>0\), this is at most the primitive height to the power \(-J/(2H)\) for all large \(\ell\). The external theorem would give a new rational relation in the quotient on an infinite subsequence, contradicting minimality. We now have \(J=0\) and the kernel in \(E,Y,V\) coordinates is graded.

Let \(L\) denote this graded extended kernel and \(\sigma\) the conjugation of coefficients in these coordinates. The generators in \(X,Y,V\) were rational. Therefore \(\sigma(L)\) is the translate \(\tau(L)\) for \(\tau:E_j\mapsto E_j+(\sigma(x)-x)Y_j\), with \(Y,V\) fixed. Both spaces are graded. For every homogeneous \(f\in L\), the lowest weight component of \(\tau f\) is \(f\), so \(f\in\sigma(L)\). Equal dimension gives \(\tau(L)=L\). Iterating and interpolating in the integer iteration count shows that \(\sum_jY_j\partial_{E_j}\) sends \(L\) to itself, because \(\sigma(x)-x\ne0\). On a homogeneous \(f\), its summands lie in grades increased by the distinct \(\theta_j\). Projecting to those grades proves invariance under each \(Y_j\partial_{E_j}\). This conjugation step uses only a formal field extension. At the 3-adic place the forms still have rational coefficients.

If \(D_0\) were in \(L\), remove terms whose coefficient vanishes identically on the subsequence. Such terms already lie in \(L\). Among the other coefficients choose one of maximal \(E\)-degree with multi-index \(\nu\). Apply \(\prod_j(Y_j\partial_{E_j})^{\nu_j}\). Every other term disappears and the surviving term is a nonzero constant times that coefficient times \(Y^\nu\). Some evaluation is nonzero because the coefficient survives and none of the \(Y_j\) vanish. This contradicts membership in \(L\). The class of \(D_0\) therefore replaces a weight-zero archimedean form in a homogeneous quotient basis. Its small value saves \(3^{-\delta\ell+o(\ell)}\) in the product. The external theorem again gives a new rational relation, a contradiction. In particular the argument allows rational identities such as \(Y_2=Y_1^2\), and small coefficient coordinates with repeated or dependent values.

For a fixed number of cuts \(i_j\in[\ell,C\ell]\), pass to a subsequence with all limiting ratios and the order fixed. Group equal limiting ratios and take the smallest cut \(r_g\) in each group. With \(h_j=i_j-r_g=o(\ell)\), let \(w_j=P_{i_j}-3^{h_j}P_{r_g}\). Then \(u_{i_j}=3^{h_j}u_{r_g}-w_j\), with \(0\le w_j<3^{h_j}\). For \(z_i=3^{-\ell} I_i\), equation (1) gives \(|z_i-\lambda u_i|<2\cdot3^{-\ell}\). Replacing bins by \(\lambda u_i\) in any bounded-degree polynomial with integer coefficients of size at most \(3^{o(\ell)}\) costs \(3^{-\ell+o(\ell)}\). Substituting the group transports still gives coefficients \(a+\lambda b\) of size \(3^{o(\ell)}\), since \(\lambda^2=5\) and the offsets are sublinear. If the bin polynomial value is \(\le3^{-\tau\ell}\) for fixed \(0<\tau<1\), the distinct-ratio result forces the substituted polynomial to be identically zero for all sufficiently large terms on this subsequence. Same-scale cuts have kept their actual intervening trits.

- **Pair sums.** In an additive difference the coefficient of \(U_g\) is \(\lambda\sum_{j\in g} c_j3^{h_j}\). After canceling common cuts, every nonzero \(c_j\) is in \(\{-2,-1,1,2\}\), including diagonals. Divide out the smallest remaining power of 3 in that group. Its coefficient is a unit modulo 3. Thus no nonpermutation equality, or exponential near equality, can persist.
- **Products after 2.** Within each group the affine factors have distinct zeros \(w_j/3^{h_j}\). The first zero is 0. Every later numerator ends in 2, so its reduced denominator is \(3^{h_j}\). A product identity in independent \(U_g\) forces identical multiplicities by root orders after specializing the other variables away from their zeros. This works for any fixed bound on the number of factors. Dividing the norms by their 5-parts, 1 or 5 here, preserves this argument and the pair-sum argument. Pass to fixed divisors in the finitely many slots, clear denominators, and in the sum use that the divisors are units modulo 3.
- **Aligned words.** For four distinct starts, equality of the columnwise pair sums over length \(L\ge\eta\ell\), \(\eta>0\), gives a phase-sum difference less than \(2\cdot3^{-L}\). The result for \(z_i\) excludes these panels for all large \(\ell\). This also excludes equality of the two integer sums of the four \(L\)-trit words.

For an eligible set of \(s\) cuts, ordered sum energy \(>2s^2-s\) is thus sufficient for a contradiction at arbitrarily large scales, as is the corresponding product energy on post-2 cuts. Indeed there are exactly \(2s^2-s\) permutation quadruples even with diagonals. The onset given here is ineffective.

**Paper proof.** The additive multiplicity restriction has a genuine obstruction under the proposed avoidance hypothesis. The distinct-ratio result with just one cut and polynomial \(U\) or \(1-U\) gives \(u_i,1-u_i>3^{-\epsilon i}\) eventually for each \(\epsilon>0\). Thus every run of zeros or twos starting at cut \(i\) has length \(o(i)\). Under eventual avoidance, any fixed proportional window \([\ell,C\ell]\) must contain an unbounded number of zero edges, since a bounded number would leave a proportional run of twos. On a zero edge \(Z_{i+1}=3Z_i\), so \(I_{i+1}-3I_i\in\{0,1,2\}\). Seven such edges completely inside the window give two starts \(i,j\) at distance at least two with the same rounding defect. Consequently
\[
 I_{i+1}+3I_j=3I_i+I_{j+1}. \tag{9}
\]
This is a nonpermutation four-term equality with multiplicities, on the genuine initialized data. Its polynomial becomes an identity by the two zero-edge transports. The three possible rounding defects and (9) are also tested on a genuine sample which makes no avoidance assumption.

## 4. Controls on the collision attack

**Paper proof.** Outer trits alone cannot force the balanced-column alternative. After any fixed finite prefix choose independent fair outer trits. For fixed distinct starts and a columnwise sum relation, divide the digits by 2 and reveal the fresh bits in increasing order. In each successive column the bit at the largest start plus that column occurs with nonzero coefficient and was unavailable in all previous columns, even when the windows overlap. Conditioning on all earlier bits, the chance of satisfying the column is at most \(1/2\). For length \(\lceil\eta\ell\rceil\) and starts in \([\ell,C\ell]\), a union bound is \(O(\ell^4)2^{-\lceil\eta\ell\rceil}\), summable in \(\ell\). The probability of any event beyond a given threshold tends to zero as the threshold tends to infinity. Taking integer \(C>1\) and positive rational \(\eta\) also gives a single full-measure set satisfying all fixed proportional-window tests. This argument imposes no true quadratic floor bracket.

**Paper proof.** There is also a countermodel for the two bin alternatives in the initialized formal framework. After any genuine anchor append enough zeros followed by infinite `02` repetition. Choose the number of zeros so the resulting real \(y\) satisfies \(1<y<x\). With its own floors and the original polynomial \(X^2-X-1\), (2)–(4) hold with the actual anchor coefficients and all earlier square columns. Put \(\kappa=1+y-y^2>0\). Its unwrapped formal norms satisfy
\[
 Z_i(y)=\kappa Q_i+(2y-1)u_i(y)-u_i(y)^2/Q_i .
\]
For sums of the formal bins \(\lfloor3^\ell Z_i(y)\rfloor\), the normalized difference of two nonpermutation pairs is \(\kappa\sum c_i 3^i+O(1)\). The least occupied power has unit coefficient modulo 3, so the main term has magnitude at least \(\kappa3^\ell\) for cuts at least \(\ell\). This works for any fixed \(y<x\) in the integer cell, including the exponential control.

For products, suppose the longest zero run beginning in \([\ell,C\ell]\) has length \(o(\ell)\). The normalized rounded product for a pair \(a\le d\) is \(\kappa^2 Q_aQ_d\big(1+O(3^{-\ell})\big)\). Different exponent sums thus have different products for large \(\ell\). Consider post-2 pairs \((a,d),(b,c)\) with \(a<b\le c<d\), \(a+d=b+c\), and \(h=b-a=d-c\). Write \(w_1=P_b(y)-3^hP_a(y)\) and \(w_2=P_d(y)-3^hP_c(y)\). Their exact transport gives
\[
 Q_d u_a+Q_a u_d-Q_c u_b-Q_b u_c=Q_c w_1-Q_a w_2 .
\]
Here the \(u\)'s are those of \(y\). Since \(b\) is post-2, \(w_1\ge2\). Also \(Q_a w_2<Q_b\le Q_c\). If \(r\) is the number of leading zeros in the first \(h\)-trit word, then \(w_1\ge 2\cdot3^{h-r-1}\). The right side is therefore at least \(Q_c w_1/2\ge Q_d3^{-r-1}\). In the product difference the leading \(\kappa^2 Q_aQ_d\) cancels, and the displayed difference has coefficient \(\kappa(2y-1)>0\). All other terms, including the quadratic corrections and bin rounding, are \(O(Q_d3^{-\ell})\). As \(r=o(\ell)\), the two bin products differ. This includes diagonal pairs \((b,b)\).

The periodic control satisfies the short-zero-run hypothesis and has infinitely many eligible cuts with \(u_i(y)=1/4\). An independent fair outer tail after the same sufficiently long zero prefix almost surely has \(o(\ell)\) zero runs beginning at cuts \([\ell,C\ell]\). Indeed the probability of a run of length at least \(\lceil\eta\ell\rceil\) there is \(O(\ell)2^{-\lceil\eta\ell\rceil}\) for any fixed \(\eta>0\), again summable. The same random control therefore avoids all three collision targets simultaneously, while keeping its true initialized formal square. Both controls fail the genuine floor bracket eventually since \(Z_i(y)\sim\kappa Q_i\). The projected residue modulo 8 can wrap here. The equivalence in (5) uses the genuine range bound.

**Paper proof (prior construction, factor count rechecked).** A2 constructs one middle-free continuation passing every eligible late positive-exit rotation. Let safe words exclude `00202`, `002002`, `0020002`. Keeping the longest suffix that is a proper marker prefix gives seven states \(\emptyset,0,00,002,0020,00200,002000\). The positive eigenvector in that order is
\[
 (1,\rho-1,a,(\rho-1)a,a/\rho^3,a/\rho^2,a/\rho),\qquad a=\rho^2-\rho-1 ,
\]
where \((\rho^4(\rho-1)-1)(\rho^2-\rho-1)=\rho^3\) and \(15/8<\rho<19/10\). Dividing the left side by \(\rho^3\) gives two positive strictly increasing factors there. Comparing the all-ones vector with two positive multiples of this eigenvector bounds the number of length-\(\ell\) safe words above and below by constants times \(\rho^\ell\). A2's stages realize every pair of safe words \(U,V\) around a fixed unique marker and separators. For \(|U|+|V|=\ell-O(1)\), the marker position distinguishes each split and yields \(\gg \ell\rho^\ell\) factors. For an upper bound the sources are separated by gaps at least a constant times their indices. Factors containing two complete markers then start within the first \(O(\ell)\) cuts. Each remaining factor is safe or splits into two safe fragments by deleting the first trit of its sole marker. Summing all splits gives \(O(\ell\rho^\ell)\). The checker independently reconstructs the state transitions from the markers, compares against brute force through length 13 and tests the two rational endpoints of the spectral equation. The prior construction gives the infinitary rotation property and loses the genuine bracket. [Phase 62 A2, Section 3](../phase62/w1-a2-ternary-complexity-astra.md#3-positive-exits-and-a-single-path-with-exponential-complexity)

**External input.** Adamczewski–Bugeaud gives \(p(\ell)/\ell\to\infty\) for the ternary factor complexity of the shifted algebraic irrational \(3^M x-P_M\). **Conditional.** The Phase 62 A2 comparison with genuine bins over all later starts makes an \(O(\ell)\) bound along an unbounded subsequence sufficient under avoidance. The exponential control meets the lower bound while its modular tests pass. A proportional window has only linearly many starts and exponentially many possible bins and words. [Adamczewski–Bugeaud, Theorem 1, p. 549](https://annals.math.princeton.edu/wp-content/uploads/annals-v165-n2-p04.pdf#page=3) · [Phase 62 A2, equation (3)](../phase62/w1-a2-ternary-complexity-astra.md#1-counting-factors-at-every-starting-position)

**Paper proof.** The coordinate cannot be exchanged. Put \(c_i=\lfloor2u_i\rfloor\). For consecutive outer trits \(d_i,d_{i+1}\), the companion digit at position \(i\) equals \(2d_i+c_i-3c_{i-1}=(d_i+d_{i+1})/2\), since \(c_{i-1}=d_i/2,\ c_i=d_{i+1}/2\). Thus every outer switch produces a companion 1, including in the periodic countermodel with zero 1s on its original tail. On the genuine companion \(2\varphi=1+\sqrt5\), its normalized norm is \(4Z_i-2\lambda c_i+(4c_i u_i-c_i^2)/Q_i\) using the companion's quadratic polynomial. The correction depends on the carry. **Kernel-verified** evidence from Phase 56 gives the prior paired recurrence equivalence. Neither that equivalence nor any switch or companion norm calculation gives individual ternary 1 recurrence for \(\varphi\). [Prior Lean statement](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L230)

## 5. Wave II handoff to Track A

**Open.** Use (3) at each genuine anchor with the incoming pair \((F_M,B_M)\). The exact old-square inequality to test for a middle exit is
\[
 \frac{3B_i+1}{9H}\ <\ T_k^{(M)}-S_k^{(M)}\
 <\ \frac{6B_i+4}{9H},\qquad i=M+k,\quad H=3^k .
\]
For the collision route, use (4) with its retained initial residue and aim to force (5) for two different multisets at arbitrarily large \(\ell\) in a fixed \([\ell,C\ell]\), using the actual upper and lower floor bounds at every tested cut. This is an exact congruence among ceilings of the old square. It requires the full integer bound on the unwrapped quantity. For a near-doubling approach, equations (6)–(8) give the signed interval test before reduction modulo a lattice. Equal deficits on post-2 cuts identify the trailing word from the square residue. A successful reduction needs a constraint that survives the terminal cancellation (8), the projected sparse passes, and the multiplicity-three identities (9). Section 4 gives an explicit periodic test for the bin implications and a simultaneous countermodel for all three implications after weakening the unwrapped bracket. The implication forcing a pair collision or a middle exit on the genuine branch remains open.

## 6. Exact replay

**Finite certificate.** The [standalone checker](../../scripts/phase63_w1_c1_phi_ternary_sol.py) uses integers and fractions, with radical comparisons via integer squares and square roots. It rejects ten forbidden AST fixtures and uses explicit failure paths in both interpreter modes.

~~~sh
python -I -B scripts/phase63_w1_c1_phi_ternary_sol.py
python -I -B -O scripts/phase63_w1_c1_phi_ternary_sol.py
~~~

The genuine scan checks all 13,041 anchor and cut pairs with \(0\le M\le i\le160\), 6,400 pairs \(m<n\le\min(2m,160)\) including the shared-endpoint cancellation, 66 adjacent outer pairs for the companion, and 23 eligible rounded double passes. It independently expands the old square from absolute anchor 0 and again from anchors 1, 8, 53 and 100. At precision 40 in cuts 40 through 160 there are 7,381 distinct genuine unordered pair sums and 703 distinct unordered post-2 products, including diagonals. Stripping the 5-part gives 703 distinct sums and 703 distinct products on those eligible cuts. Two zero edges starting at 43 and 54 verify (9). The periodic graft has 7,381 distinct formal sums and 1,891 distinct formal post-2 products in the same window. It verifies the cross-term identity and lower bound in 18,445 equal-exponent product comparisons. The marker graph gives safe-word counts \(31,743,415880,232544134\) at lengths \(5,10,20,30\). The sample provides no effective onset for the Subspace Theorem result.

Windows CPython 3.13.13 and Hail Linux CPython 3.14.4 both returned exit 0 in each mode, with empty stderr and byte-identical stdout across all four runs. The two deliverables and stdout use LF with zero CR bytes. The hashes below are over raw bytes.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Checker | 15,396 | `1e4c0112b8cbef1eff278125a8471adcd4d637a9e6f3b639adf743e3dd5a3205` |
| Each stdout | 590 | `6bb419c4e795af4f07525b889918f7d150ff07c56df9cd381460955ebc94ce31` |
| Each stderr | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The working base is `03e83e6d96c58511c3ecadd76b2fac546b3adad3`. No new **Kernel-verified** or **Lean-supported paper proof** claim is made. Cross-model review is not independent human peer review.

