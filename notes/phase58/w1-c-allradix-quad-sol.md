# Phase 58 W1-C · Nonzero digits in every integer radix

Base `cfe6a7ed4c0e967e710e0cd3be28db5c11006695`. Digits are greedy fractional digits, one-based, also for negative numbers.

- **Exact conclusion (Paper proof, zero external arithmetic inputs).** For each integer \(b\ge2\) and each fixed ordered pair \(x>x'\) of real roots of a monic irreducible integer quadratic, let \(A(N)\) count the nonzero base-\(b\) digits through \(N\) of \(x\), equivalently the digits below \(b-1\) of \(x'\). If \(P(N)\) counts the ordered pairs of nonzero positions with sum at most \(N\), then for every \(0\le u\le v\le N\),
  \[
  P(v)-P(u)\ \ge\ K_b^+(v-u)-O_{x,b}(A(N)+1).
  \]
  Consequently \(\liminf A(N)/\sqrt N\ge\sqrt{K_b^+}\) and \(\limsup A(N)/\sqrt N\ge2\sqrt{K_b^+/\pi}\). The interval statement also gives \(\liminf A(N)/\sqrt N\ge\sqrt{\beta_2 K_b^+}>\sqrt{(585561/500000)K_b^+}\) by the existing paper transfer and 435-leaf certificate below.
- **Best prior repository comparison.** Phase 51 gave the endpoint pair-density constant \(\gcd(b,2)/(b-1)\) in both orientations using Ridout, plus upgrades by binary grouping. Phase 57 gave the \(K_{k,L}\) bound for aligned binary blocks and a paper \(N^{1/10}\) excess at the binary leading threshold. Its weaker base-four leading bound is kernel-verified. See §5 for the comparison at the *optimal* \(L\) and for the later liminf certificate used here. No literature priority claim.
- **First missing implication in the prior all-radix estimate.** Positivity and the least carry at most cuts give only \(\gcd(b,2)/(b-1)\). A missing pair column must force growth, with the charge paid in unordered, not ordered, pairs. The proposed counting argument does not account for the carry immediately after an empty run.
- **New input.** Nested windows prove the proposed constants; a second charge uses the product bound at the first occupied column after an empty run when it contains only one unordered pair. A multiply-by-\(a\) prefix comparison uses digit-weight subadditivity instead of counting every position of the carry window.
- **Falsifying control.** The smaller root of \(X^2-b^mX+1\) has genuine zero carries at every cut \(m,\ldots,2m-1\). Pointwise positivity is false in the opposite orientation. This varies the root with \(m\); it does not refute an \(o(N)\) loss for a fixed root.
- **Smallest useful success.** Prove the proposed constants without arithmetic approximation input, e.g. base four with \(K_4=4/3\), then charge the post-run column to replace it by \(K_4^+=5/3\). This improves a digit-count bound at order \(\sqrt N\); it does not force any particular nonzero digit to recur or give a positive frequency.

The constants are
\[
K_b=\begin{cases}
b/(b-1)&b\ {\rm even},\\[2pt]
2b^2/((b-1)(2b+3))&b\ {\rm odd},
\end{cases}
\qquad
K_b^+=\begin{cases}
(3b-2)/(2(b-1))&b\ {\rm even},\\[2pt]
(b^2+D_b)/\bigl((b-1)(2b+3)/2+D_b\bigr)&b\ {\rm odd},\\
\end{cases}
\quad D_b=b^3-2(b-1)^2-1\quad(b\text{ odd}).
\]
The two agree at \(b=2,3\) and \(K_b^+>K_b\) at every \(b\ge4\). Neither is claimed optimal for actual quadratic digits.

## 1. Normalization, tails and parity

Write the polynomial as \(X^2-sX+p\) and \(d=\lfloor x\rfloor\), \(y=x-d\). Its discriminant \(\Delta=s^2-4p>0\) is nonsquare and is 0 or 1 modulo 4, so \(\Delta\ge5\). Thus
\[
y^2+By=C,\qquad
B=2d-s=\sqrt\Delta-2y>0,\quad C=-d^2+sd-p=y(y+B)>0.
\]
Both are integral and \(C<B+1\), so \(1\le C\le B\). The radical equation \(X^2-d_0=0\) has zero linear coefficient **before** translation; for \(x=\sqrt{d_0}\) the normalized coefficient is \(2\lfloor\sqrt{d_0}\rfloor>0\). For \(X^2+11X+29\), \(x=\varphi-6\), \(\lfloor x\rfloor=-5\), and \((B,C)=(1,1)\). For \(\sqrt8,\sqrt{12}\) the normalized pairs are \((4,4),(6,3)\); squarefreeness is unnecessary.

Let \(a_m=\lfloor b^m y\rfloor-b\lfloor b^{m-1}y\rfloor\) for \(m\ge1\). Put \(r_m=\sum_{i+j=m;\ i,j\ge1}a_i a_j\), both orders included. Absolute convergence gives \(C=\sum_{m\ge1} b^{-m}(r_m+Ba_m)\). Therefore
\[
T_m=\sum_{j\ge1}b^{-j}(r_{m+j}+Ba_{m+j}),\qquad
T_0=C,\qquad T_m=bT_{m-1}-r_m-Ba_m.
\tag{1}
\]
These are integers by the recurrence. The tail is positive because \(B>0\) and irrationality implies arbitrarily late nonzero digits. There are at most \(A(m)+j\) possible nonzero first endpoints in column \(m+j\); the geometric sums give
\[
1\le T_m\le (b-1)A(m)+b+B\qquad(m\ge0).
\tag{2}
\]
Indeed \(\sum_{j\ge1} b^{-j}=1/(b-1)\), \(\sum_{j\ge1} j b^{-j}=b/(b-1)^2\); the total digit-tail weight is at most 1. The bound includes cut zero.

In an even base, \(T_m\equiv Ba_m+\mathbf1_{2\mid m}a_{m/2}\pmod 2\) at \(m\ge1\); the diagonal contributes its **parity**, since \(a^2\equiv a\). Off-diagonal products occur twice, and the term \(bT_{m-1}\) is even. Thus \(T_m=1\) is possible only when the linear product \(Ba_m\) is odd or \(m=2j\) and \(a_j\) is odd, with both odd canceling. More precisely, the set of odd carries in \([1,N]\) is the symmetric difference of these two sets. The count of carries equal to 1 in \([0,N]\) is at most
\[
\mathbf1_{C=1}+\big|\{m\le N:Ba_m\ {\rm odd}\}\ \triangle\
 \{2j\le N:a_j\ {\rm odd}\}\big|
\le 1+A(N)+A(\lfloor N/2\rfloor).
\]
If \(B\) is even there is no linear parity exception. For window bookkeeping, all nonzero digit positions must still be excluded, in either parity. For odd \(b\) use the baseline \(h=1\) at every positive carry. For even \(b\) use \(h=2\) away from the listed exceptions. No parity claim for odd \(b\) is needed.

## 2. Window sums, exact boundary and the post-run improvement

Fix \(b,L\), where \(L\ge0\), and \(I=(u,v]\subseteq[0,N]\) with integer endpoints. For \(m\in I\), let \(q_m\) count unordered nonzero pairs in column \(m\), including the diagonal, and set \(q_m=0\) outside \(I\) for the window arguments only. Put \(Z=\#\{m\in I:q_m>0\}\), \(U=\sum_{m\in I}q_m\), \(P=P(v)-P(u)\). Then
\[
Z\le U,\qquad 2U=P+\#\{j:2j\in I,\ a_j\ne0\}
   \le P+A(\lfloor v/2\rfloor)\le P+A(N).
\tag{3}
\]
An occupied column \(k\) spoils at most \(j\) cuts for the last-\(j\) window \([m-j+1,m]\): only \(k\le m\le k+j-1\). Thus at most \(jZ\le jU\) cuts are spoiled. Define the baseline
\[
W_m=h+h(b-1)\sum_{j=1}^L b^{j-1}
   \mathbf1_{\{q_{m-j+1}=\cdots=q_m=0\}},
\qquad
\Gamma=h(b-1)\sum_{j=1}^L j b^{j-1}.
\]
The empty conditions nest. If the largest empty window is of length \(i\) (possibly 0), then \(W_m=h b^i\), not a sum of the \(h b^j\). In particular \(\sum_{m\in I}W_m\ge h b^L|I|-\Gamma Z\).

For a bound that also prepares the extra charge, call a cut \(m\in I\) good if \(m\ge u+L+2\) and \([m-L-1,m]\) meets neither a nonzero digit position nor, when \(b\) is even, a column \(2j\) with \(a_j\) odd. At most
\[
M=(L+1)+(L+2)(A(N)+A(\lfloor N/2\rfloor))
 \ \le\ 3(L+2)(A(N)+1)
\]
cuts are bad (the \(A(\lfloor N/2\rfloor)\) term may be omitted in odd base). All needed steps at a good cut are genuinely inside \(I\), and \(T_{m-j}\ge h\) for \(0\le j\le L+1\). An empty last-\(j\) window gives \(T_m=b^jT_{m-j}\) by (1), since both polynomial contributions vanish there. So \(T_m\ge W_m\) at good cuts. Bad cuts cost at most \(hb^L\) each. Taking \(I=(0,N]\) proves the exact requested window lower bound with \(U_N\) in place of \(Z\) and \(O_{b,L}(A(N)+1)\). The argument is uniform over \(I\), with no asymptotic sparsity at this stage.

For the refinement take \(L\ge1\), and write
\[
D=\max\{0,\min(h(b-1)b^L,\ h(b^{L+1}-1)-2(b-1)^2)\}.
\]
Suppose the previous \(L\) columns \([m-L,m-1]\) are empty and \(m\) is good. Then \(T_{m-1}\ge h b^L\).

- If \(q_m=0\), then \(T_m\ge h b^{L+1}\) and \(W_m=h b^L\).
- If \(q_m=1\), the unique unordered pair contributes at most \(2(b-1)^2\) to \(r_m\), even if it is diagonal. Now \(a_m=0\), \(W_m=h\), and \(T_m\ge h b^{L+1}-2(b-1)^2\).
- If \(q_m\ge2\), charge the excess to \((q_m-1)_+\); \(T_m-W_m\ge0\) already.

Consequently, writing \(J_m\) for the previous-\(L\)-empty indicator and retaining \(T_m-W_m\ge0\) when there is no extra charge, at every good cut
\[
T_m-W_m+D(q_m-1)_+\ge D J_m.
\]
If the minimum defining \(D\) is negative, \(D=0\) and this uses only the baseline. At a bad cut subtract at most \(hb^L+D\) on the right, by positivity. There are at most \(LZ\) cuts with \(J_m=0\), since a column \(k\) now spoils cuts \(k+1,\ldots,k+L\). The collision cost sums to \(D(U-Z)\). Therefore
\[
\begin{aligned}
\sum_{m\in I}T_m
&\ge (hb^L+D)|I|-[\Gamma+D(L-1)]Z-DU-(hb^L+D)M\\
&\ge (hb^L+D)|I|-(\Gamma+DL)U-(hb^L+D)M .
\end{aligned}
\tag{4}
\]
The last step uses \(L\ge1\); the baseline has \(D=0\) and also works at \(L=0\).

The exact summed recurrence, including the two endpoints, is
\[
\sum_{m\in I} r_m=(b-1)\sum_{m\in I}T_m+b(T_u-T_v)-B\sum_{m\in I}a_m.
\tag{5}
\]
Here \(b(T_u-T_v)-B\sum a_m\ge -b((b-1)A(N)+b+B)-B(b-1)A(N)\) by (2). The weighted pair count on the left is at most \((b-1)^2P\), since each ordered pair has weight at most \((b-1)^2\). Equations (3)–(5) thus give
\[
P(v)-P(u)\ge K(b,L,D)(v-u)-O_{b,B,L}(A(N)+1),\qquad
K(b,L,D)=\frac{hb^L+D}{(b-1)+(\Gamma+DL)/2}.
\tag{6}
\]
All estimates hold at \(N=0\) with the finite inequality interpreted literally, and at \(v=u\).

**Optimizing the proposed route (\(D=0\)).** Use \((b-1)^2\sum_{j=1}^L j b^{j-1}=b^L((b-1)L-1)+1\). After removing the numerator factor \(b^L\), minimizing the denominator is equivalent to minimizing
\[
f(L)=h((b-1)L-1)+(2(b-1)^2+h)b^{-L}.
\]
The sign of \(f(L+1)-f(L)\) is the sign of \(h-(2(b-1)^2+h)/b^{L+1}\). In even base it is strictly positive for \(L\ge1\), since \(2((b-1)^2+1)<2b^2\). The step from 0 to 1 lowers \(f\) except at \(b=2\), where it ties. In odd base the step from 0 to 1 lowers \(f\) for every \(b\ge3\), the step from 1 to 2 lowers it if \(b>3\) and ties at \(b=3\); all later steps increase it since \(2(b-1)^2+1<b^3\). This establishes all depths, not just 1–3. Substitution gives \(K_b\) above. With the extra charge at the *same* depths, even \(b\) gives \(D=4(b-1)\) and odd \(b\) gives \(D=D_b\) (the two alternatives tie at \(b=3\)). Substitution gives \(K_b^+\). In odd base the improvement follows from \(b^2<(b-1)(2b+3)/2\) for \(b>3\) and adding the same positive \(D_b\) to numerator and denominator. No optimization claim is made for arbitrary additional carry tests.

## 3. Prefix limits, explicit examples and the two orientations

With \(u=0,\ v=N\), \(P(N)\le A(N)^2\). If the error in (6) is bounded by \(F(A(N)+1)\) for \(F\ge0\), then \((A(N)+F+1)^2\ge A(N)^2+F(A(N)+1)\ge K_b^+N\). This gives even \(A(N)\ge\sqrt{K_b^+N}-F-1\). For the upper-limit deduction assume a finite limsup and choose a **positive** \(H\) strictly above it. For every real \(t\ge0\),
\[
A(\lfloor t\rfloor)\le H\sqrt t+M_0
\]
with fixed \(M_0\ge0\), by hardening the bound at the finitely many exceptional initial integers. Counting ordered pairs in rows gives
\[
\begin{aligned}
P(N)&\le \sum_{i\in E,\ i\le N}(H\sqrt{N-i}+M_0),\\
\sum_{i\in E,\ i\le N}\sqrt{N-i}
&=\int_0^{\sqrt N} A(\lfloor N-t^2\rfloor)\,dt
\le H\pi N/4+M_0\sqrt N .
\end{aligned}
\]
The exact layer identity uses \(\sqrt{N-i}=\int_0^{\sqrt N}\mathbf1_{t^2\le N-i}\,dt\); endpoints and \(i=N\) contribute no extra mass. Thus \(P(N)\le H^2\pi N/4+2HM_0\sqrt N+M_0^2\). By (6), \(K_b^+\le H^2\pi/4\). Decrease \(H\) to the limsup; an infinite limsup already satisfies the conclusion. This is the Phase 57 quarter-circle geometry with \(N\), not \(N+1\), for direct radix digits.

The stronger liminf follows from the uniform interval estimate. Along a subsequence realizing a finite liminf, take a weak limit \(\mu\) of \(N^{-1/2}\sum_{i\in E,\ i\le N}\delta_{i/N}\) on \([0,1]\), of mass the liminf. The squares converge weakly (test continuous functions of the sum via uniform approximation on the product). In any closed interval inside \((0,1)\), apply (6) to slightly smaller rounded half-open intervals, then pass to the closed-set upper bound for the subsequential limsup of the mass and expand the inner interval. This gives \(\mu*\mu\ge K_b^+\,dt\) on \([0,1]\) by regularity (Lebesgue endpoints have zero mass). The definition of \(\beta_2\), the mass squared infimum for \(\mu*\mu\ge dt\), gives the gain by scaling \(\mu\) by \(1/\sqrt{K_b^+}\). The bound on \(\beta_2\) is from the [Phase 57 manuscript](../../papers/candidate-p-quadratic-binary-digits-v5/paper.tex), Theorem C and Proposition `transfer` (Paper proof with Finite certificate), not a new verification of that certificate.

The smaller root satisfies \(\{x'\}=1-y\) since \(x+x'=s\) and \(x\) is irrational. For every \(n\ge0\), \(\lfloor b^n(1-y)\rfloor=b^n-1-\lfloor b^ny\rfloor\), including \(n=0\); consecutive differences complement digits. All count statements transfer exactly, with the same witnessing lengths. For \(\sqrt2,-\sqrt2\) and \(\varphi,1-\varphi\), the first root's nonzero count and the second root's nonmaximal count have the following explicit **lower bounds** (the stronger liminf uses \(\beta_2\) as just described):

| Base | \(K_b\) | \(K_b^+\) | elementary liminf bound | limsup bound |
|---|---:|---:|---:|---:|
| 2 | \(2\) | \(2\) | \(\sqrt2\) | \(2\sqrt{2/\pi}\) |
| 3 | \(1\) | \(1\) | \(1\) | \(2/\sqrt\pi\) |
| 4 | \(4/3\) | \(5/3\) | \(\sqrt{5/3}\) | \(2\sqrt{5/(3\pi)}\) |
| 5 | \(25/26\) | \(117/118\) | \(\sqrt{117/118}\) | \(2\sqrt{117/(118\pi)}\) |
| 6 | \(6/5\) | \(8/5\) | \(\sqrt{8/5}\) | \(2\sqrt{8/(5\pi)}\) |
| 8 | \(8/7\) | \(11/7\) | \(\sqrt{11/7}\) | \(2\sqrt{11/(7\pi)}\) |
| 10 | \(10/9\) | \(14/9\) | \(\sqrt{14/9}\) | \(2\sqrt{14/(9\pi)}\) |

With \(N\to\infty\) first, \(K_b\to1\) as \(b\to\infty\). Thus the liminf over integer \(b\to\infty\) of the inner digit-count liminfs is at least 1 (in fact at least \(\sqrt{\beta_2}\)), and the liminf over \(b\) of the inner limsups is at least \(2/\sqrt\pi\). For the subsequence of even bases \(K_b^+\to3/2\), giving the stronger respective bounds \(\sqrt{3/2}\) (or \(\sqrt{3\beta_2/2}\)) and \(\sqrt{6/\pi}\). For odd bases \(K_b^+\to1\). No joint \(b,N\) assertion or uniform onset is needed.

### Opposite orientation of the same root

**Paper proof with External input (Ridout).** The *same* \(K_b^+\) digit limits hold for the nonmaximal digits of the larger root, equivalently nonzero digits of the smaller root, if we use Ridout. The all-interval statement in this orientation loses \(o(N)\) on scales with \(A(N)=o(N)\), sufficient when either limit is finite. For this orientation use \(1-y\) in the translated monic polynomial: \(B_{\rm rev}=-B-2\), \(C_{\rm rev}=C-B-1\). Equation (1) is still exact with these coefficients; denoting the new linear coefficient again by \(B\), we have \(T_m\ge-|B|\) and \(|T_m|\le (b-1)A(m)+b+|B|\). Replace bad cuts in §2 by those already excluded plus neighborhoods of cuts with \(T_m\le0\). Thus it suffices to prove that these nonpositive cuts are \(o(N)\) on sparse scales.

If \(p<R\) are consecutive nonzero positions, Ridout gives \(R/p\to1\): truncation at \(p\) has error at most \(b^{1-R}\) and reduced denominator at most \(b^p\), supported on primes dividing \(b\). Reduced denominators are unbounded as the truncations approach an irrational. Infinitely many \(R\ge(1+\varepsilon)p\) would give error strictly smaller than the reduced denominator to the power \(-1-\varepsilon/2\), contradicting the fixed-prime form of Ridout (see [Phase 51](../phase51/w1-a2-quadratics-words-deg-astra.md)). In the gap \(p\le m<R\), the magnitude of the signed linear tail in (1) is bounded by \(|B|b^{1+m-R}\). Fix \(g\) with \(b^g>b|B|\) and choose \(q\) the last nonzero position at most \(R-p-g\) whenever this is large. For \(p\le m<p+q\) the pair \((p,q)\) contributes at least \(b^{m-(p+q)}\ge b^{m-R+g}\) and strictly dominates that linear tail. By the ratio estimate, \(q\ge(1-\varepsilon)(R-p-g)\) for all large \(R-p-g\). Thus at most \(\varepsilon(R-p)+O_\varepsilon(1)\) cuts per complete gap are nonpositive, including short gaps after increasing the constant. The initial incomplete gap has bounded length, the final one is \(o(N)\), and there are at most \(A(N)\) complete gaps. Divide by \(N\) and send \(\varepsilon\) to zero. The signed lower bound \(T_m\ge-|B|\) and the upper bound on \(|T_m|\) then pay for exceptional cuts and (5). This does **not** give the \(O(A(N)+1)\) interval error, an effective onset, or a zero-loss bound on the \(N^{3/5}\) scale of the binary overshoot.

For the control take \(q=b^m,\ m\ge2\). The smaller root \(z\) of \(X^2-qX+1\) is irrational because \(q^2-4\) lies strictly between \((q-1)^2\) and \(q^2\). It satisfies \(1/q<z<2/q\) and \(z-1/q=z^2/q<4/q^3<b/q^2\). Its greedy prefix through \(2m-1\) therefore has its only nonzero digit 1 at position \(m\). The signed recurrence starts at \(T_0=-1\); \(T_m=-q+q=0\), then \(T_{m+1}=\cdots=T_{2m-1}=0\). This rules out a uniformly positive baseline or a proof that counts all exceptions just from digits and diagonals. Whether the opposite-orientation refined bound is provable without external arithmetic inputs remains **Open here**.

## 4. Nonmonic polynomials and the exact multiplier loss

**Paper proof.** Let \(aX^2+b_1X+c\) be irreducible over \(\mathbb Q\), \(a\in\mathbb Z_{>0}\), with ordered real roots. If \(a\mid b^t\) for some integer \(t\ge0\), put \(W=b^t\). The scaled pair \(Wx,Wx'\) solves the monic integer polynomial \(X^2+(Wb_1/a)X+W^2c/a\). Irrationality is preserved and multiplication by \(b^t\) **deletes** the first \(t\) fractional digits; it does not round them. Both normalized limits are unchanged by this fixed shift and the bounded count correction. This transfers the full coefficients, for either sign of the roots; no claim of unshifted digitwise complementation for the original rational trace is needed. The same shift also transfers any binary second-order conclusion for the corresponding orientation when \(b=2\).

For arbitrary \(a\), \(ax\) is monic integral via \(X^2+b_1X+ac\). Write \(s=\lceil\log_b a\rceil\) (least \(s\ge0\) with \(a\le b^s\)). A nonzero output digit at \(m\) must have a nonzero input digit in \([m,m+s]\): otherwise \(a_m(x)=0\) and \(\lfloor a\{b^m x\}\rfloor=0\) by the next \(s\) zero digits and the strict bound \(\{b^m x\}<b^{-s}\). The identity at each cut \(\lfloor b^m a x\rfloor=a\lfloor b^m x\rfloor+\lfloor a\{b^m x\}\rfloor\) then gives output digit zero at \(m\) (the corresponding carry at \(m-1\) also vanishes). Charging each input position at most \(s+1\) times proves the exact proposed inequality \(A(N;ax)\le (s+1)A(N+s;x)\).

A sharper coefficient is
\[
W_b(a)=\max_{1\le d<b} w_b(ad),
\]
where \(w_b(n)\) is the number of nonzero base-\(b\) digits of a nonnegative integer. The number of digits of \(ad\) is at most \(s+1\), so \(W_b(a)\le s+1\); it can be strictly smaller (e.g. \(b=10,a=10\) gives 1; \(b=2,a=9\) gives 2). The weight is subadditive under addition: adding a single nonzero digit times a power of \(b\) increases it by at most one. If its column overflows, the old digit was nonzero and the outgoing carry clears a run of maximal digits and can create at most one new nonzero digit. Adding the digits of the summand proves subadditivity. Applying it to the low \(N\) positions in
\[
\lfloor b^N ax\rfloor
=a\lfloor x\rfloor b^N+a\sum_{i=1}^N a_i(x)b^{N-i}+\lfloor a\{b^N x\}\rfloor
\]
gives \(A(N;ax)\le W_b(a)A(N;x)+w_b(\lfloor a\{b^N x\}\rfloor)\), the last term \(O_{a,b}(1)\). The first term disappears modulo \(b^N\), including for negative \(\lfloor x\rfloor\). Reduction modulo \(b^N\) of the nonnegative remaining terms discards high digits, so cannot increase the weight. This does not require a lookahead. As a *universal multiplication inequality* the leading coefficient \(W_b(a)\) is sharp: choose a digit attaining the maximum, place it at infinitely many positions spaced by growing gaps greater than the length of \(ad\), and start beyond that length. The product has disjoint copies of \(ad\) in its expansion and through the occupied input cuts its count is \(W_b(a)\) times the input count. For example quadratic-in-index positions give an irrational input by nonperiodicity. This does not make the construction a quadratic, or \(W_b(a)\) an optimal divisor for quadratics.

Hence for the larger root the liminf bound is \(\sqrt{K_b^+}/W_b(a)\) (or \(\sqrt{\beta_2 K_b^+}/W_b(a)\)), and the limsup bound is \(2\sqrt{K_b^+/\pi}/W_b(a)\). Take the same-\(N\) lower/upper limits of the multiplier inequality; no squaring of the weight factor occurs in the final counts. For nonmaximal digits of the smaller root apply the argument to \(-x'\), the larger root of the sign-reflected polynomial, using greedy complementation for irrational numbers. More generally one may use any \(m>0\) with \(a\mid m b^t\) for some \(t\ge0\) and replace \(W_b(a)\) by \(W_b(m)\), by first applying the zero-loss theorem to \(mx\) and then transferring back. This permits dropping all prime factors of \(a\) supported on primes of \(b\) for the choice of multiplier.

## 5. Prior work and dyadic audit

The [Phase 51 notes](../phase51/w1-a2-quadratics-words-deg-astra.md) give the endpoint \(\kappa=\gcd(b,2)/(b-1)\), derived by ordinary carry residues and signed positivity via Ridout. This is \(K(b,0,0)\), and is strictly improved by the new coefficient at \(b>2\); Phase 51 also treats interior departures and higher degree, which are outside this result. Its original liminf gain is the Fourier factor \(1+1/(4\pi(\pi+1))\), updated in the notes to the Phase 51 \(\beta_2>110369/100000\); the manuscript now has \(585561/500000\). The interval transfer works with the new coefficient. Base-four endpoint grouping in Phase 51 raises \(\kappa\) to 1. In binary, the Phase 57 second-order paper theorem at leading constant \(\sqrt{8/\pi}\) remains strictly more informative than a leading-only limsup (with the same leading coefficient).

In the [Phase 57 exchange note](../phase57/w2-ex-quad-ab-astra.md) and [manuscript, aligned empty-run charge](../../papers/candidate-p-quadratic-binary-digits-v5/paper.tex), a pair of blocks \(i,j\) of width \(k\ge2\) has bit columns in \([k(i+j-2)+2,k(i+j)]\). Through \(kN\) this implies **\(i+j\le N+1\)**, not \(N\); \(i+j=N+1\) genuinely can contribute. Such a block pair can spoil at most \(2k+j_0-2\) cuts of a window of width \(j_0\), by adding \(j_0-1\) to the right endpoint and counting inclusively. Summed ordered bit-product mass is at most \(k^2P_N\), with at most \(A_k(N)\) diagonal block pairs when converting \(2U_N\) to \(P_N\). Using \(S(kN)\le kA_k(N)\) for the bit count, and (5) with \(b=2\), gives
\[
K_{k,L}=\frac{k2^{L+1}}{k^2+\sum_{j=1}^L2^{j-1}(2k+j-2)}
       =\frac{2k}{2k+L-3+(k^2-2k+3)2^{-L}}.
\]
The quarter-circle envelope uses \(N+1\) in the argument, with \(O(\sqrt N+1)\) error and the same leading coefficient. In the closed form, the denominator difference from \(L\) to \(L+1\) is \(1-(k^2-2k+3)2^{-(L+1)}\). One maximizing depth over \(L\ge1\) is \(\max(1,\lceil\log_2(k^2-2k+3)\rceil-1)\), with a tie to the next depth when \(k^2-2k+3=2^{L+1}\). This yields \(8/7\) for \(k=2\), \(12/13\) for \(k=3\). For \(k\ge3\) the denominator exceeds \(2k\) at every depth: for \(L=1,2\) use \(k^2-2k+3\ge6\), and for \(L\ge3\) use the positive exponential term. Thus direct radix \(2^k\) strictly beats the optimized aligned bound at every \(k\ge2\). For \(L=\lceil2\log_2 k\rceil\), the exponential term is at most 1 and \(L=O(\log k)\); hence \(K_{k,L}\to1\). This proves the iterated Phase 57 lower bound \(2/\sqrt\pi\), not a bound for joint growth of \(k,N\). The new even-radix refinement improves this iterated bound to \(\sqrt{6/\pi}\).

For a leading coefficient \(2^r\) and radix \(2^k\), use \(W=(2^k)^{\lceil r/k\rceil}\), not necessarily \(2^r\). Then \(W\) is divisible by \(2^r\), the scaled roots are monic integral, and their radix-\(2^k\) counts delete an **integral number of full blocks**. This gives both the Phase 57 aligned leading result and our stronger direct-radix result without changing alignment. Directly transferring blocks after a shift of \(r\) bits when \(k\nmid r\) would not be justified. In binary, \(k=1\) permits the exact \(r\)-bit shift used in Phase 57. At \(b=4\), the Phase 57 kernel coefficient \((\sqrt{8/\pi}+17/200)/\sqrt2\) is weaker than its paper \(2\sqrt{8/(7\pi)}\), itself weaker than \(2\sqrt{4/(3\pi)}\) and \(2\sqrt{5/(3\pi)}\). The Phase 57 kernel theorems do not verify either new coefficient.

## 6. Lean 4 blueprint

Use the existing public `Phase57QuadraticFamily.root_translate_positive`, `trace_digit_complement`, `nonzeroCount`, `nonmaxCount`, `quadratic_vieta` and `irrational_of_irreducible_monic_quadratic`. Copy/generalize the private digit-tail and Abel layer helpers in the Phase 57 module; do not identify the weighted digit convolution with the binary support convolution. The following definitions use one-based coefficients with index 0 unused, and the same `Ico u v` convention as the existing `intervalPairMass`.

```lean
open Filter Finset Real
open scoped BigOperators Topology
open NormalityChecker.ClassicalDigitBounds
open NormalityChecker.SimpleNormalityKernel
open NormalityChecker.Phase57QuadraticFamily

noncomputable def radixCoeff (b : ℕ) (x : ℝ) : ℕ → ℤ
  | 0 => 0
  | n + 1 => (wordAt b 1 x n : ℤ)

def supportCoeff (a : ℕ → ℤ) (i : ℕ) : ℤ := if a i = 0 then 0 else 1

def radixCarry (b : ℕ) (B C : ℤ) (a : ℕ → ℤ) : ℕ → ℤ
  | 0 => C
  | n + 1 => (b : ℤ) * radixCarry b B C a n - squareCoefficient a (n + 1) - B * a (n + 1)

def radixBase (b : ℕ) : ℕ := if b % 2 = 0 then 2 else 1

def radixDepth (b : ℕ) : ℕ := if b % 2 = 0 then 1 else 2

def windowCharge (b L : ℕ) : ℕ :=
  radixBase b * (b - 1) * (∑ j ∈ Icc 1 L, j * b ^ (j - 1))

def postRunBump (b L : ℕ) : ℕ :=
  min (radixBase b * (b - 1) * b ^ L)
    (radixBase b * (b ^ (L + 1) - 1) - 2 * (b - 1)^2)

def pairNum (b L D : ℕ) : ℕ := 2 * (b - 1) * (radixBase b * b ^ L + D)

def pairDen (b L D : ℕ) : ℕ :=
  (b - 1) * (2 * (b - 1) + windowCharge b L + D * L)

noncomputable def radixK (b : ℕ) : ℝ :=
  let L := radixDepth b
  let D := postRunBump b L
  (pairNum b L D : ℝ) / pairDen b L D

def pairInterval (a : ℕ → ℤ) (u v : ℕ) : ℤ :=
  intervalPairMass (supportCoeff a) u v

def sqrtCountBounds (K : ℝ) (A : ℕ → ℕ) : Prop :=
  (∀ c : ℝ, c < Real.sqrt K →
    ∀ᶠ N : ℕ in atTop, c * Real.sqrt N < (A N : ℝ)) ∧
  (∀ c : ℝ, c < 2 * Real.sqrt (K / Real.pi) →
    ∃ᶠ N : ℕ in atTop, c * Real.sqrt N < (A N : ℝ))
```

Signatures to prove (not declarations claimed to compile or be proved here):

```lean
theorem radixCarry_bounds {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : Irrational y) (hy0 : 0 ≤ y) (hy1 : y < 1)
    {B C : ℤ} (hB : 0 < B) (he : y ^ 2 + (B : ℝ) * y = C) (m : ℕ) :
    1 ≤ radixCarry b B C (radixCoeff b y) m ∧
      radixCarry b B C (radixCoeff b y) m ≤
        ((b : ℤ) - 1) * (nonzeroCount b y m : ℤ) + (b : ℤ) + B

theorem radixCarry_even_of_regular {b m : ℕ} {a : ℕ → ℤ} {B C : ℤ}
    (hb : b % 2 = 0) (hm : 0 < m) (h0 : a 0 = 0) (hd : a m = 0)
    (hdiag : m % 2 = 0 → a (m / 2) % 2 = 0) :
    radixCarry b B C a m % 2 = 0

theorem radix_pairInterval {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : Irrational y) (hy0 : 0 ≤ y) (hy1 : y < 1)
    {B C : ℤ} (hB : 0 < B) (he : y ^ 2 + (B : ℝ) * y = C)
    {L : ℕ} (hL : 1 ≤ L) {D : ℕ} (hD : D ≤ postRunBump b L) :
    ∃ F : ℕ, ∀ {u v N : ℕ}, u ≤ v → v ≤ N →
      (pairNum b L D : ℤ) * ((v : ℤ) - u) ≤
        (pairDen b L D : ℤ) * pairInterval (radixCoeff b y) u v +
        (F : ℤ) * ((nonzeroCount b y N : ℤ) + 1)

theorem monic_allRadix_bounds {b : ℕ} (hb : 2 ≤ b) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) :
    sqrtCountBounds (radixK b) (nonzeroCount b x) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b x')

theorem localized_monic_allRadix_bounds {b a t : ℕ} (hb : 2 ≤ b) (ha : 0 < a)
    (hdvd : a ∣ b ^ t) {s p : ℤ} {x x' : ℝ} (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    sqrtCountBounds (radixK b) (nonzeroCount b x) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b x')
```

Implementation details:

1. Establish `radixCoeff b (Int.fract x) = radixCoeff b x` via `wordAt` plus the integer-translation floor rule. Derive the greedy digit `HasSum` from telescoping finite floors; specialize the Phase 57 binary convolution `HasSum` proof replacing \(2\) by \(b\). Multiply weighted coefficients by \((b^{-1})^m\) and identify the integral recurrence with the real tail by induction. Bound with the two geometric sums. For parity use the involution \(i\mapsto m-i\) on positive indices; pair nonfixed terms and reduce the singleton square modulo 2. Keep carry and subtraction in `ℤ`, counts in `ℕ`.
2. Make unordered witness sets by filtering \(i\le j\) on the positive triangle. The diagonal is bounded by injecting \((i,i)\mapsto i\). Count spoiled cuts by a bounded union (or inject each spoiled cut into `(column, offset)` by choosing its least occupied column); for previous windows offset runs from 1 to \(L\), not from 0. Take the baseline from the longest nested empty window or a sum on `Icc 1 L`. At good cuts, use induction on the recurrence for empty runs, then the three cases \(q_m=0,1,\ge2\). If `postRunBump b L = 0`, there is no lower bound on the unsubtracted natural expression to cast: handle `D = 0` separately. Use the same `sum_range_sub` telescoping as (5), and clear denominators as in `pairNum`, `pairDen`. All errors can be bounded by an explicit \(F\): with \(Q=\Gamma+DL\), \(G=hb^L+D\), \(V=b((b-1)+b+B)+B(b-1)\), take \((b-1)(Q+6G(L+2))+2V\). Prove the closed form for `radixK` separately by `ring` and the parity split; no global window optimality lemma is required to use it.
3. Use `binaryOnes (supportCoeff a) = ↑(nonzeroCount b y N)` for `a = radixCoeff b y`, and `binaryPairs` for `pairInterval a 0 N`. For liminf, negate eventual strictness at any smaller positive \(c\); on those unbounded cuts use \(P\le A^2\) and \((A+1)/N\to0\) restricted by the upper envelope \(A\le c\sqrt N\). For limsup, generalize `pairMass_le_abel_envelope` from `leadingConstant` to \(H\ge0\); `layer_sum_le` already takes a variable majorant. It yields \(\pi H^2 N/4+2H\sqrt N D_0+D_0^2\) on the binary *support* stream. At \(c\le0\), avoid a strict-at-zero trap by proving the assertions for a positive threshold below the positive claimed constant and then weakening. Ratios are only manipulated for \(N>0\). For the stronger liminf, separate the weak-limit transfer and \(\beta_2\) interface; the 435-leaf value is paper/finite evidence, not a lemma to import from the kernel.
4. Prove `nonzeroCount b x'`/`nonmaxCount b x'` shifts by reusing the floor identity under \((b:\mathbb R)^t\), and apply `trace_digit_complement` to the **scaled** integral trace. The localized leading-coefficient theorem takes Vieta data, or can wrap `quadratic_vieta` for the two root equations. The general multiplier transfer can follow as a separate discrete digit-weight lemma; the all-radix monic proof does not depend on it.

### The binary `SaturationEndpoint` is a separate formalization

At [Phase57QuadraticFamily](../../NormalityChecker/Phase57QuadraticFamily.lean#L660) this is a predicate implication, not a proved theorem for all binary supports. It is not needed for (6) or any leading all-radix result. To discharge it without an axiom, a sufficient signature (restrict to the actual binary domain) is:

```lean
theorem saturationEndpoint_of_bits {a : ℕ → ℤ}
    (ha0 : a 0 = 0) (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) :
    SaturationEndpoint a
```

The [endpoint proposition](../../papers/candidate-p-quadratic-binary-digits-v5/paper.tex) breaks into the following independent lemmas:

1. From `Saturated a`, prove \(F(t)^2\sim 2/(1-t)\) for \(F(z)=\sum_{i\ge1}a_i z^i\), via Abel summation of the defect upper bound. Obtain \(S(N)/\sqrt N\to\sqrt{8/\pi}\) by the compact moment proof: use the measures \(N^{-1/2}\sum_i a_i e^{-i/N}\delta_{\exp(-i/N)}\), normalize each moment of degree \(k\) using \(F(\exp(-(k+1)/N))\), and identify the limit as the pushforward of \(\sqrt{2/\pi}e^{-t}t^{-1/2}\,dt\). Uniform polynomial approximation gives convergence on continuous tests since total masses converge. Approximate \(u^{-1}\mathbf1_{[e^{-1},1]}(u)\) above and below by continuous functions; the boundary carries no atom. Do not assume a Tauberian result for actual quadratics.
2. For \(0<t<1\), prove the Parseval identity for \(F(te^{i\theta})^2-2te^{i\theta}/(1-te^{i\theta})\) by finite orthogonality and uniform convergence. The normalized angular \(L^1\) norm of \(F(te^{i\theta})^2\) is \(F(t^2)\); bound the reference term's \(L^1\) norm by \(O(1+\log(1/(1-t)))\) using \(|1-te^{i\theta}|^2=(1-t)^2+2t(1-\cos\theta)\) on \([-\pi,\pi]\). The reverse triangle inequality and \(L^2\ge L^1\) give \(\liminf_{s\uparrow1}(1-s)\sum_{j\ge1}(r_j-2)^2 s^j\ge2\) at \(s=t^2\). If partial sums were eventually bounded by any \(dN\) with \(d<2\), Abel summation would give the same Abel limsup at most \(d\). Truncate the columns \(r_j\le K\) using \((r_j-2)^2\le\max(2,K-2)|r_j-2|\) there, and leave \(19N/10\) energy on arbitrarily large cuts by taking an intermediate constant strictly between \(19/10\) and 2 first.
3. Define \(D_N\) as the maximum positive-shift overlap over \(1\le h\le N\), **not** including \(h=0\). Prove \(D_N(D_N-1)\le3\Lambda(2N)\) using the injection from distinct \(i,j\) in a common shift fiber to \((i,j+h)\); at that sum the swap of \(i,j\) supplies a second distinct unordered representation, so \(r\ge3\). Distinct sum fibers through \(N\) intersect in at most \(D_N\) positions. For \(m_N=16\sqrt{D_N\sqrt N}\), the Bonferroni bound \(\sum |F_s|\le S(N)+\binom{M}{2}D_N\) rules out \(\lceil3S(N)/m_N\rceil\) centers of size \(\ge m_N\): if \(m_N>S(N)\) there are none; otherwise \(\binom{\lceil3S/m_N\rceil}{2}\le6S^2/m_N^2\) and \(S/\sqrt N<2\) eventually. For the actual number \(M<\lceil3S/m_N\rceil\), use \(M<3S/m_N\) to bound their total multiplicity by \(S(N)+9S(N)^2/(512\sqrt N)<1.7\sqrt N\) eventually. Use \(r_s\le1+2(S(s-1)-S(\lfloor s/2\rfloor))\) and the uniform asymptotic errors for \(s\le N\) to get \(r_s<\sqrt N\) eventually for all such \(s\). The capped-squares bound for nonnegative entries each \(\le1\) of total at most \(1.7\) is \(1+0.7^2<1.5\), by merging/redistributing any two unsaturated entries. This removes the high columns; at least \(2N/5\) intermediate energy remains.
4. Put \(\Lambda=\Lambda(2N)\). At those cuts \(D_N>0\) eventually (infinite support), \(D_N\le3\sqrt\Lambda\), and the intermediate absolute defect is at least \((2/5)N/m_N\). Hence \(\Lambda\ge N^{3/4}/(40\sqrt3\,\Lambda^{1/4})\), giving exactly the existing `endpointConstant` and the power \(3/5\). Reuse the current reduction at \(2N\); this factor of 2 must **not** be dropped. The analytic moment/Parseval lemmas are the substantial new Lean work; the combinatorial inequalities are independent of them once their asymptotic consequences are packaged.

## 7. Exact finite replay and scope

**Finite certificate.** The [Python verifier](../../scripts/phase58_w1_c_allradix_sol.py) computes digits and negative-root floors using integer square roots and strict discriminant brackets. It tests positive tail identities with integer-scaled truncation errors, the telescoping boundary, the window and refined charges, ordered-to-unordered conversion and the multiplier identities. Tested roots include \(\sqrt2,\varphi,\sqrt8,\sqrt{12}\), the negative-trace example, and the roots of \(X^2+10^6X-1\) and \(X^2+10^6X-10^6\) near the two ends of the unit interval. The parity replay includes even nonzero digits on diagonal columns. It separately checks the Phase 57 block geometry and the genuine signed zero-run control. The AST checker rejects seven inexact or optimization-dependent test mutations; runtime failures use explicit exceptions, not `assert`.

Windows CPython 3.13.13, both isolated commands exited 0 with empty stderr and byte-identical stdout:

```sh
python -I -B scripts/phase58_w1_c_allradix_sol.py
python -I -B -O scripts/phase58_w1_c_allradix_sol.py
```

- Script SHA-256: `74980f433835141012bbb8669ba5578d044e1238b6ce5b3fb06d424b7fd17494`
- Stdout SHA-256: `c1f141d0f6bef6a29c9d659976acc4c34c5e92f05c5692ad4faa22b5e4baad7d` (413 bytes, 6 CRLF lines).
- Replay: 10808 cuts, 10528 intervals/depths, 865 even nonzero diagonal edges, 15168 multiplier prefix checks, 41209 aligned bit pairs, and 224 genuine zero carries in the signed controls.

**Paper proof** labels the new infinite deductions. **External input** labels Ridout for the reverse orientation only. **Kernel-verified** refers only to the named existing Lean declarations; neither the proposed blueprint nor the new all-radix result is kernel-verified or a new Lean-supported paper proof. The endpoint implication is **Conditional** on abstract saturation; no actual quadratic is asserted to be saturated. The finite replay does not establish asymptotic digit frequencies, normality or nonnormality. Cross-model review is not independent human peer review. No benchmark or registry status changes.
