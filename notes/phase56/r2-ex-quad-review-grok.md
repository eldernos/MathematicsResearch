# R2-Ex-Quad-Grok · Adversarial review of W2-Ex-Quad

**Verdict: Accept with minor fixes.**

Reviewed [notes/phase56/w2-ex-quad-rescaling-astra.md](w2-ex-quad-rescaling-astra.md) and [scripts/phase56_w2_ex_quad_astra.py](../../scripts/phase56_w2_ex_quad_astra.py), against [notes/phase54/w1-q-quadratic-sol.md](../phase54/w1-q-quadratic-sol.md), [notes/phase54/w2-ex-q-conv-astra.md](../phase54/w2-ex-q-conv-astra.md), and [notes/phase56/w1-quad-discrete-dual-sol.md](w1-quad-discrete-dual-sol.md). The headline limsup is an unconditional paper proof for the two one-counts. Phase 54's bound \(\Lambda(2X)\ge(40\sqrt3)^{-4/5}X^{3/5}\) is the saturation input, and that input does not use Ridout. No Critical or Major finding. One Minor label correction and two Nits are recorded below. This cross-provider AI review is not independent human peer review.

On Windows, CPython 3.13.13, both `python -I -B` and `python -I -B -O` exited 0, wrote empty stderr, and produced the same 666-byte LF stdout (11 LF, 0 CR). The script hash, stdout hash, and base revision `12f22054afed354b832fb07b5944111a8ea523c9` match the lane receipt. Hail was not re-run in this review.

| Object | SHA-256 |
| --- | --- |
| `scripts/phase56_w2_ex_quad_astra.py` | `7925814e72d982e1aa99bc1423abff807218e75828abfde889d5d6fde1af4599` |
| Verifier stdout | `7eca0b4a51441b6b1cb4cb84a4abfdaa6fac78e549573afd82d8e53a9d81946e` |
| Empty stderr | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

An independent syntax walk of the same bytes found no `ast.Assert`, no `ast.Div`, no `float` or `complex` literals, and no forbidden numeric names. The embedded audit's nine mutation strings are the nine listed in the source.

## Findings

### Critical

None.

### Major

None.

### Minor

1. **Evidence label on the \(9/100\) threshold.** The paragraph is headed **Conditional · Paper proof**. The comparison that \(\theta=9/100\) forces the liminf strictly above \(\sqrt{8/\pi}\) uses \(\beta_2>585561/500000\). That lower bound is the Phase 55 shell certificate, a paper proof with a finite certificate. The abstract inequality \(M\ge\sqrt{2(1+\theta)\beta_2}\) can keep the present label. The numerical sentence should be labeled **Conditional · Paper proof with Finite certificate**. The certificate is a bound on \(\beta_2\). This sentence does not use Ridout.

### Nit

1. **The step \(c<5/3\).** The chain \(40\sqrt3<70\), \(70^4<30^5\), \(2^{3/5}<8/5\), and \(c<5/3\) is strict, and the product of the three rational majorants is exactly 480, so the displayed constant is strictly larger than \(1/480\). The step \(c<5/3\) is \(\pi>72/25\). The note does not write that comparison. The verifier proves \(\sqrt{8/3}<5/3\) and, earlier in the same run, \(\pi>157/50>72/25\). The overshoot assertion does not cite the Machin bound. The inequality is true. A direct high-precision evaluation of the unsimplified constant is about \(0.00235281\), and \(480\) times that value is about \(1.129\).

2. **Wording of the complementary \(o(N)\) tail count.** Phase 51 gives the nonpositive-tail bound along every sequence with \(S(N)=o(N)\), using Ridout for the gap ratio, not only along one sparse subsequence. The sum \(\sum(2-T_n)_+=o(N)\) is outlined rather than expanded: nonpositive tails contribute \(O(1)\) each, and a tail equal to 1 is an odd integer tail. The paragraph is correctly marked **External input**, and it does not feed inequality (2) or the unconditional limsup.

## 1. The \(N^{1/10}\) limsup

**Paper proof, unconditional, for the one-counts only.** Let \(y=\sqrt2-1\) or \(y=\varphi-1\), so \(y^2+By=1\) with \(B=2\) or \(B=1\), and let \(S(N)\) be the number of ones in the first \(N\) fractional bits. The same statement for the complementary orientations, equivalently for the zero-counts of these two expansions, is not proved. Inequality (2) is stated only for the positive orientations. The complementary paragraph is an external-input sketch of the conditional liminf transfer.

### Carries, both endpoints, and every column value

Write \(T_0=1\) and
\[
T_n=\sum_{h\ge1}2^{-h}(r_{n+h}+Ba_{n+h})=2T_{n-1}-r_n-Ba_n.
\]
The generating function of \(y^2+By\) is 1, so the tail formula at \(n=0\) is 1. The recurrence preserves integrality. Because \(y\) is not dyadic and \(B>0\), some later bit is 1, hence \(T_n\ge1\).

Ordered pairs with sum \(n+h\) split into first index at most \(n\) and first index above \(n\). The first class contributes at most \(S(n)\). The second has at most \(h-1\) indices. Thus \(r_{n+h}\le S(n)+h-1\), and
\[
T_n\le S(n)+B+1.
\]
The note uses the weaker \(r_{n+h}\le S(n)+h\), hence \(T_n\le S(n)+B+2\). That upper bound is valid. Put \(s_n=T_n-2\), so \(-1\le s_n\le S(n)+B\), and put \(e_n=\mathbf1_{\{T_n=1\}}\) and \(d_n=(2-r_n)_+\). The identity
\[
r_n-2=2s_{n-1}-s_n-Ba_n
\]
is the recurrence rearranged. It holds for every integer \(r_n\ge0\).

If \(r_n\le1\), then \(d_n=2-r_n\) and \(s_n=2s_{n-1}+d_n-Ba_n\). Since \(s_{n-1}\ge-e_{n-1}\),
\[
s_n\ge d_n-2e_{n-1}-Ba_n,
\]
which is stronger than the displayed lower bound. If \(r_n\ge2\), then \(d_n=0\) and \(s_n\ge-e_n\), while the extra nonpositive terms \(-2e_{n-1}-Ba_n\) only weaken the lower bound. The case \(r_n=0\) is the subcase \(d_n=2\) of \(r_n\le1\). Columns \(3,4,\ldots\) are the subcase \(d_n=0\). Both endpoints of an interval enter only through \(s_l\) and \(s_u\); neither is dropped.

Parity: off-diagonal ordered pairs contribute an even number, so \(r_n\) is odd only for an occupied diagonal. Thus \(T_n\) and \(r_n+Ba_n\) have the same parity. For \(B\in\{1,2\}\) and \(n>0\), an odd tail forces \(a_n=1\) or an occupied diagonal. Therefore
\[
\sum_{n=0}^{N}e_n\le1+2S(N).
\]
The \(n=0\) term is the initial tail \(T_0=1\).

For \(I=(l,u]\subset[0,N]\), combine the two relations. The linear terms \(\pm Ba_n\) cancel, and
\[
d_n-(r_n-2)\le 2(s_n-s_{n-1})+2e_{n-1}+e_n+2Ba_n.
\]
Summing gives
\[
H_I-(V_I-2|I|)\le 2(s_u-s_l)+2\sum_{n=l}^{u-1}e_n+\sum_{n=l+1}^{u}e_n+2B\sum_{n\in I}a_n.
\]
The boundary is at most \(2(S(N)+B+1)\). The three tail indicators are at most \(3(1+2S(N))\). The digit sum is at most \(S(N)\). The total is
\[
(8+2B)S(N)+2B+5=A_B(N).
\]
Hence \(V_I-2|I|\ge H_I-A_B(N)\). The exact column identity
\[
|r-2|=(r-2)+2(2-r)_+
\]
gives \(\Lambda_I=V_I-2|I|+2H_I\). Substituting \(H_I\le(V_I-2|I|)+A_B(N)\) produces
\[
\Lambda_I\le 3(V_I-2|I|)+2A_B(N).
\]
The coefficient 2 on \(A_B(N)\) is the coefficient in front of \(H_I\), not a third copy of the error. For an interval that ends at \(u\), the same algebra with \(S(u)\) in place of \(S(N)\) is also valid. The verifier checks that sharper form on all \(512\cdot513/2=131328\) nonempty intervals through 512, for both \(B=2\) and \(B=1\).

### Why \(O(\sqrt N)\) does not cancel \(N^{3/5}\)

Let \(D(N)=\max_{0\le j\le N}(S(j)-c\sqrt j)_+\) and \(c=\sqrt{8/\pi}\). The step function \(S(\lfloor t\rfloor)\) is at most \(D(N)+c\sqrt t\) on \([0,N]\). The comparison measure has an atom \(D(N)\) at 0 and density \(c/(2\sqrt t)\). For a nonnegative decreasing test, domination of distribution functions passes to the integrals by writing the test as an integral of initial segments. Apply that in each coordinate to \(\mathbf1_{\{x+y\le N\}}\).

The atom-atom contribution is \(D(N)^2\). Each atom-density pairing contributes \(c\sqrt N\,D(N)\). The density-density integral is
\[
\frac{c^2}{2}\int_0^N\sqrt{\frac{N-x}{x}}\,dx=\frac{c^2}{2}\,N\,B\bigl(\tfrac12,\tfrac32\bigr)=\frac{\pi c^2 N}{4}.
\]
Since \(c^2=8/\pi\), this mass is exactly \(2N\). Therefore
\[
V(N)\le 2N+2c\sqrt N\,D(N)+D(N)^2,
\]
and (1) on the initial interval gives (2):
\[
\Lambda(N)\le 6c\sqrt N\,D(N)+3D(N)^2+2A_B(N).
\]
The factor \(6c\) is \(3\cdot 2c\). There is no extra factor of 2 hidden in the triangle.

Suppose \(S(n)\le c\sqrt n+Kn^{1/10}\) for all large \(n\). The finite initial maximum is an additive \(O(1)\), so \(D(N)\le KN^{1/10}+O(1)\). Also \(A_B(N)=O(S(N))=O(N^{1/2})\). Then
\[
\Lambda(N)\le 6cK\,N^{3/5}+O(N^{1/2}),
\]
because \(\sqrt N\cdot N^{1/10}=N^{3/5}\), while \(D(N)^2=O(N^{1/5})\) and \(\sqrt N\cdot O(1)=O(N^{1/2})\). In particular \(\Lambda(N)=o(N)\). Dividing by \(N^{3/5}\) sends the square-root error to 0, since \(1/2<3/5\). Thus
\[
\limsup_{N\to\infty}\frac{\Lambda(N)}{N^{3/5}}\le 6cK.
\]
The same conclusion can be read from the rearranged charge
\[
V(N)-2N\ge\frac13\Lambda(N)-\frac23 A_B(N).
\]
A lower bound of order \(N^{3/5}\) on \(\Lambda(N)\) remains a lower bound of order \(N^{3/5}\) after an \(O(N^{1/2})\) subtraction. The square-root error is smaller than the main term. It does not erase it.

### Phase 54 supplies the matching lower bound, without Ridout

Phase 54, inequality (4), is conditional on \(\Lambda(N)=o(N)\) for an arbitrary genuine convolution support. Its proof is the squared-tail Parseval bound, the Abel profile implied by saturation, and the column-energy packing. Ridout is used in that note only for the separate liminf transfer \(\liminf C_d(N;x)/\sqrt N\ge\sqrt{2\beta_2}\). The endpoint defect does not use it, and it does not use the quadratic norm identity. The norm identity is the source of the new upper bound (2).

The envelope was just shown to force saturation. Phase 54 therefore applies to these two bit sequences with no remaining hypothesis: for infinitely many \(X\),
\[
\Lambda(2X)\ge(40\sqrt3)^{-4/5}X^{3/5}.
\]
Set \(M=2X\). Then
\[
\frac{\Lambda(M)}{M^{3/5}}\ge(40\sqrt3)^{-4/5}\,2^{-3/5}.
\]
The factor \(2^{3/5}\) is exactly \((2X)^{3/5}/X^{3/5}\). Combining the two limsup bounds gives
\[
K\ge\frac{(40\sqrt3)^{-4/5}}{6c\,2^{3/5}}.
\]
Every larger eventual envelope is also impossible, and an infinite limsup of \((S(N)-c\sqrt N)/N^{1/10}\) satisfies the claim. This is a lower bound for the limsup of the excess. It is compatible with \(S(N)/\sqrt N\to c\), because \(N^{1/10}=o(\sqrt N)\). It does not raise \(\limsup S(N)/\sqrt N\) strictly above \(c\), and it does not raise the liminf. Both of those stronger statements stay open, as the note says for the liminf.

The rational under-estimate was rechecked from the four comparisons named in the note, together with \(\pi>72/25\). All four comparisons are strict, and
\[
30\cdot 6\cdot\frac53\cdot\frac85=480,
\]
so the displayed constant is strictly larger than \(1/480\).

## 2. Shared first holes, the \(9/100\) threshold, and the Abel control

**Conditional · Paper proof.** Under \(\Lambda(N)=o(N)\) in a positive orientation, Phase 55 already gives density one for clean cuts \(T_{2m}=2\), because
\[
\#\{m\le N:T_{2m}\ne2\}\le\tfrac23\Lambda(2N)+O_B(S(2N)+1).
\]
Saturation also gives \(S(n)\sim c\sqrt n\), hence \(g_n=o(n)\) uniformly. On a regular step
\[
a_{m+1}=a_{2m+1}=a_{2m+2}=0,\qquad r_{2m+1}=r_{2m+2}=2,
\]
the mixed endpoint set is unchanged: the new lower point and the two new upper points are empty. A far pair cannot land in column \(2m+1\), and the only far candidate in column \(2m+2\) uses the empty point \(2m+1\). A near pair is impossible in column \(2m+1\) and, in column \(2m+2\), would be the empty diagonal \(m+1\). Thus each of those columns is one unordered mixed pair, so the one-sided counts are \(f_m(1)=f_m(2)=1\). Therefore \(f_{m+1}(h)=f_m(h+2)\) and \(W_{m+1}=4W_m-3\). The first missing absolute column is fixed, and its distance stays positive for as many regular steps as that distance allows. The carry over those two columns is \(T_{2m+2}=4T_{2m}-6\), so a clean cut stays clean. With \(a_{m+1}=0\) and two zero bits at scale \(2m\), one has \(z_{m+1}=2z_m\), \(z_{2m+2}=4z_{2m}\), and \(D_{m+1}=D_m\). Both displayed \(4^{-m}\) quantities are invariant, so each regular step repeats the same norm identity.

Failed regular-step conditions through \(Y\) are charged one by one to \(S(2Y+2)\) or \(\Lambda(2Y+2)\). For fixed \(L\), deleting starts with an irregular step in the next \(L\) places removes \(o(Y)\) indices. On each surviving large clean run, Wave I places the first missing mixed column inside the tightened window, and the endpoint exclusion gives \(r_n\le1\) there. Earlier mixed columns in that window contribute at least 2 to \(r_n\). The same column is the first missing column at every cut of the run, and it lies in each of those tightened windows. The growing-length condition \(L_X(S(6X+2)+\Lambda(6X+2)+1)=o(X)\) has room for \(L_X\to\infty\) under saturation. A single column in the annulus \(X\le m\le 2X\) has \(o(X)\) preimages because the distance is \(g_{2m}=o(X)\). The number of distinct charged columns on that annulus therefore tends to infinity. That is weaker than a positive density. The note leaves a positive lower density open. That division of claims is correct.

The literal block of \(k=4t\) ones ending at \(15t\) has \(k^2\) ordered pairs in \(2k-1\) columns. Since \(|r-2|\ge r-2\),
\[
\Lambda(2X)\ge k^2-2(2k-1)
\]
whenever that block ends at \(X\). Extra ones outside the block cannot decrease this lower bound. Proportional copies have \(k\) linear in \(X\), so they are incompatible with saturation. Translated copies require \(k=o(\sqrt X)\).

**The \(9/100\) threshold.** Along a finite liminf \(M\), an interval of \(r_n\le1\) contributes \(2\) to \(H_I\) when \(r_n=0\) and \(1\) when \(r_n=1\). A column with \(r_n=1\) has an occupied diagonal, so there are at most \(S(N)\) such columns. Thus \(H_I\ge 2\#\{r_n\le1\}-S(N)\). Formula (1) and \(A_B(N)=O(\sqrt N)\) turn a lower density \(\theta\) of distinct deficient columns into convolution mass at least \(2(1+\theta)\) times length, for the normalization \(N^{-1/2}\sum\delta_{i/N}\). Scaling out \(\sqrt{2(1+\theta)}\) yields \(M\ge\sqrt{2(1+\theta)\beta_2}\).

For \(\theta=9/100\) and \(\beta_2>585561/500000\), the product \((109/100)(585561/500000)\) exceeds \(4/\pi\). A Machin lower bound \(\pi>157/50\) already proves it: that product times the lower bound exceeds 4 by about \(0.0103\). Hence \(M>c\). The same \(157/50\) bound also clears the older threshold \(\beta_2>117/100\). The argument is conditional on the column-density hypothesis. It is not an unconditional liminf.

**Abel control.** The \(k\)-th unrounded Abel position is \(\pi k^2/8\). Rounding up to the multiple \(q_k=2^{1+\lfloor\log_2 k\rfloor/2}\) moves it by \(O(\sqrt k)\), while successive unrounded positions differ by order \(k\). Every accepted point with index \(k\) lies at or beyond \(\pi k^2/8\), so \(S(N)\le c\sqrt N\) for every \(N\), including before the sequence becomes strictly increasing. The staircase discrepancy is \(O(1)\), hence \(D(N)=0\) and \(S(N)=c\sqrt N+O(1)\). In the normalization \((2N)^{-1/2}\), the limit density \(t^{-1/2}/\sqrt{\pi}\) has squared mass \(4/\pi\), and its autoconvolution has density 1 on \((0,1)\) because
\[
\int_0^1 u^{-1/2}(1-u)^{-1/2}\,du=\pi.
\]
There is no atom at either endpoint, so \(V(N)/N\to 2\).

Every position is a multiple of a power of two that tends to infinity. For each fixed power \(q\), all but finitely many positions are multiples of \(q\). Sums that use one of the finitely many exceptions meet \(O_q(\sqrt N)\) columns. The sumset therefore has upper density at most \(1/q\) for every \(q\), hence density zero. Empty columns contribute 2 to \(H\), so \(H_{(0,N]}=2N-o(N)\) and
\[
\Lambda(N)=V(N)-2N+2H_{(0,N]}=4N+o(N).
\]
For every support, \(\Lambda(N)\le V(N)+2N\). The limit 4 is therefore the largest possible limit compatible with \(V(N)/N\to 2\). This support has \(D(N)=0\) but \(\Lambda(N)\sim 4N\), so it fails (2). It is not a quadratic carry sequence. The verifier's prefix through 65536 has 407 occupied positions, 10766 occupied sum columns, and absolute defect 217835, matching the note. Those three integers are a finite measurement.

## 3. Degree 12 and the witness of mass \(17238/15625\)

**Paper proof with Finite certificate.** The atoms, weights, and mass match Wave I. The weights sum to 1, the mass excess is \(1613/15625=103232/10^6\), and every atom lies in \((1,2)\). Centered sum moments are
\[
b_k=\frac1M\left(\frac{(-1)^k}{k+1}+(M-1)\sum_j w_j(x_j-1)^k\right).
\]
If \(X,Y\) are the centered root variables, then \(X+Y=2(s-1)\). Expanding and solving for the pure root moment produces (3). The reconstructed original mean is exactly
\[
\frac{1232164877191873}{4309500000000000}<\frac13.
\]
The value \(1/3\) is the mean of the probability density \(t^{-1/2}/2\) on \((0,1]\). Both \(6\times6\) matrices \((m_{i+j}\pm m_{i+j+1})_{0\le i,j\le5}\) have six strictly positive Schur pivots. That is the Wave I localizing argument through degree 11, rechecked here in exact rational arithmetic. A real positive measure on \((-1,1)\) therefore realizes these moments through degree 11, and no test of those moments can separate the witness from convolution squares.

The Chebyshev recurrence gives \(T_6(x)=32x^6-48x^4+18x^2-1\) and the polynomial identity \(T_6^2=(1+T_{12})/2\). The moment evaluation satisfies \(-9<\ell(T_6^2)<-8\) and
\[
\left\lfloor 10^8\,\ell(T_6^2)\right\rfloor=-865878106.
\]
Every probability measure on \([-1,1]\) would give a nonnegative value. Degree 12 is minimal for this residual.

For the box of radius \(2^{-34}\) in the twelve coordinates \(b_1,\ldots,b_{12}\), the recurrence
\[
e_k=2^{k-1}r+\frac12\sum_{j=1}^{k-1}\binom kj\bigl(2|m_j|e_{k-j}+e_je_{k-j}\bigr)
\]
dominates the perturbation of (3). Symmetry of the binomial coefficients is what turns the two cross terms into the factor 2 in front of \(|m_j|\). Weighting by the absolute monomial coefficients of \(T_6^2\) produces a uniform upper bound. That bound is at most \(-786408/10^6\). The verifier's printed ceiling in millionths is \(-786408\), which is this upper bound read at the integer grid. The separate Lipschitz radius \(2^{-54}\) is a smaller box used only to keep the linear term below 1. The note's separating radius is \(2^{-34}\).

The Taylor majorant uses
\[
K=\frac12\sum_\alpha|p_\alpha|\,|\alpha|(|\alpha|-1)=45835121387307500
\]
on the 160 monomials of \(P(b)=\ell(T_6^2)\). On the cube \([-1,1]^{12}\), the second directional derivative of a monomial of degree \(d\) is at most \(d(d-1)\|h\|_\infty^2\), and \(\|h\|_\infty^2\le\sum_j h_j^2\). The remainder is therefore at most \(K\sum_j(b_j-w_j)^2\). The symmetric kernel \(F(s,t)\) integrates to that majorant against any \(\nu^{\otimes2}\). For a probability convolution square the majorant is at least \(P(b)\ge0\). On the witness the shifts vanish and the integral equals \(P(w)<0\). Scaling a non-probability square multiplies the integral by the square of the mass. This is an integrated separator of bidegree \((12,12)\). The note does not claim a pointwise Gram decomposition of \(F\). The verifier's three atomic controls, two endpoints and one unequal two-atom root, reproduce the integral identity and the inequality \(P\ge0\) on those controls. They are checks of the algebra, not a general positivity proof.

## 4. Replay

From the repository root, both of the following exited 0 with empty stderr and byte-identical stdout:

```text
python -I -B scripts/phase56_w2_ex_quad_astra.py
python -I -B -O scripts/phase56_w2_ex_quad_astra.py
```

The stdout records 131328 intervals for each root, shared first-hole transport at \(t=2,7,23\), the Abel triple \((65536,407,10766,217835)\), six plus six positive degree-11 pivots, the mean fraction above, the floor \(-865878106\), 160 monomials, \(K=45835121387307500\), local radius \(2^{-34}\), upper ceiling \(-786408\) millionths, and the two rational comparisons. Those printed values were recomputed from the definitions, in exact fractions, without calling the verifier's functions. The floor, the mean, the pivot signs, the Chebyshev identity, the monomial count, \(K\), and the box bound all agree.
