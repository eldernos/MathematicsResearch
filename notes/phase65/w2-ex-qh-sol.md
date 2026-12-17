# Phase 65 Wave II · Collision and carry exchange between Q and H

**Paper proof.** For √2 let \(W_*(n)\) count the nonzero balanced ternary digits in fractional positions \(1,\ldots,n\), with nearest-integer rounding at each cut. Then

\[
\liminf_{n\to\infty}\frac{W_*(n)}{n^{1/3}}
\ \ge\ \left[6+\frac65\left(\sqrt[3]{2/3}+\sqrt[3]{1/6}\right)\right]^{1/3}
\ >\ 1.975422.
\tag{1}
\]

This strengthens Q2's \(\sqrt[3]6\) lower limit. The proof uses Q2's interval estimate and the weak-limit argument of H with the actual triple map and a cyclic counting constraint. It uses neither the GF-496 sector certificate nor an external arithmetic theorem. **Conditional.** If the ternary digit 1 eventually disappears in √2, each switch orientation separately has lower limit, after division by \(n^{1/3}\), at least half the radical in (1), strictly above \(0.987711\).

**Paper proof.** A clean reflected quadratic carry chain retains exactly \(1/2\) of its column excess at baseline 2. In both Q1 and H the recurrence permits large spikes whose quadratic energy is of order the window length and whose linear excess is sublinear. For the binary zeros of the three higher-degree roots, the all-interval argument transfers with an explicit zero-carry loss. The cubic mod-4 identities also transfer, but the zero-carry charging rule for √2 fails on the literal ternary prefixes of both cubics.

Branch `research/phase-65-classical-repetitions`, base `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. Audited inputs are [Q1](w1-q1-reflected-quad-opus.md) and [its review](r1-q1-reflected-quad-review-grok.md), [Q2](w1-q2-ternary-quad-astra.md) and [its review](r1-q2-ternary-quad-review-neon.md), and [H](w1-h-higher-degree-sol.md) and [its review](r1-h-higher-degree-review-opus.md).

## 1. H → Q2 · The distinguished index in the triple budget

### The interval measure

**Paper proof.** Use Q2's initialized carry \(U_k\), rounded prefix parity \(t_k\), balanced digits \(w_k\), weights \(u_k=|w_k|\), and \(W(n)=\sum_{k=0}^n u_k=W_*(n)+1\). For √2 all the weights are 0 or 1, including \(u_0=1\). The exact mod-4 lift in Q2 (10) says that \(U_k=0\) implies \(t_{\lfloor k/2\rfloor}=0\) and there is \(i>k/2\) with \(u_i=t_{k-i}=1\). The two carries at \(2(k-i)\) and \(2(k-i)+1\) are then odd. Q2 pays for those carries on intervals using the unsigned pair counts \(D_s=\sum_{j+h=s}u_j u_h\). In particular, on every integer interval \(I=[a,b)\) with \(0\le a\le b\le n\),

\[
 L(I)=\sum_{a\le k<b}\sum_{k/2<i\le k}u_i(D_{2(k-i)+1}+D_{2(k-i)+2})
 \ \ge\ 4(b-a)-2W(n)^2-(W(n)+2)^2 .
 \tag{2}
\]

Here the pair term \(R(I)\) in Q2 (11) costs at most \(W(n)^2\) because its column range ends at \(b\). Each pair in the displayed formula has \(1\le j+h\le 2i\). Conversely, for such a triple the unique eligible column is

\[
 k=i+\left\lfloor\frac{j+h-1}{2}\right\rfloor.
 \tag{3}
\]

It satisfies \(k/2<i\le k\) and \(\max(i,j,h)\le k+1\). The indices are unsigned, and the signs in the mod-4 step have already been used to find a witness. Neither a signed sum \(i+j-h\) nor an ordinary sum \(i+j+h\) describes the column. The half-index charge produces the map \(F(x,y,z)=x+(y+z)/2\), with the first index eligible only if \(2x\ge y+z\).

Write \(\ell=\liminf W(n)/n^{1/3}\) and suppose it is finite. Along a realizing subsequence let

\[
 \nu_n=n^{-1/3}\sum_{i=0}^n u_i\delta_{i/n}\ \longrightarrow\ \nu,\qquad
 \mu_n=\nu_n^{\otimes3}\ \longrightarrow\ \mu=\nu^{\otimes3}.
\]

All limits are weak on compact sets, \(\nu([0,1])=\ell\), and product convergence follows by approximation by finite sums of products of continuous functions. Let \(\Lambda_n\le\mu_n\) consist of the terms selected by (3) with \(k<n\). Pass to a further subsequence with \(\Lambda_n\to\Lambda\). Then \(\Lambda\le\mu\), and its support satisfies \(2x\ge y+z\) and \(F\le1\). On each selected triple \(F-k/n\) is \(1/(2n)\) or \(1/n\). The error in (2) is \(O(n^{2/3})\) uniformly over all windows. Thus

\[
 F_*\Lambda\ \ge\ 4\,dt\big|_{[0,1]}.
 \tag{4}
\]

For example, summing (2) against nonnegative lower step approximations to a continuous test proves (4) for the measures at \(k/n\). The uniform \(1/n\) displacement leaves their weak limit equal to \(F_*\Lambda\). This avoids a continuity assumption at the endpoints or on the boundary \(2x=y+z\).

Let \(\pi\) cyclically rotate the indices. Off the full diagonal at most two rotations satisfy \(2x\ge y+z\), and the full diagonal has \(\mu_n\)-mass \(W(n)/n=o(1)\). Passing the finite cyclic inequality to the limit gives

\[
 \Lambda+\pi_*\Lambda+\pi_*^2\Lambda\ \le\ 2\mu.
 \tag{5}
\]

Thus an associated variational problem minimizes \(\nu([0,1])^3\) subject to the support condition, (4) and (5), with an auxiliary measure \(\Lambda\le\nu^{\otimes3}\). The GF-496 bound \(\beta_3>289/250\) is for ordinary triple convolution. The selected triples in (3) can land at distinct cuts from their ordinary sums. For example \((i,j,h)=(4,3,1)\) lands at 5 and has ordinary sum 8. The measure domination in (4) therefore does not establish the ordinary convolution hypothesis with coefficient 6. Likewise an unsigned convolution with coordinate dilations would forget (5). These are separate finite and limiting constraints.

### A quantitative rotation deficit

**Paper proof.** In any triple with \(x>2\max(y,z)\), only the rotation distinguished by \(x\) is eligible. This loses one of the two allowable rotations in (5). The three rotated regions with a unique high coordinate are disjoint and have equal \(\mu_n\)-mass. The full diagonal contributes an additive \(o(1)\). Since \(x>2\max(y,z)\) defines an open subset relative to the cube, portmanteau gives

\[
 4\ \le\ \Lambda([0,1]^3)
 \ \le\ \frac23\ell^3-\int_{[0,1]}\nu([0,x/2))^2\,d\nu(x).
 \tag{6}
\]

The use of the open lower range prevents equalities at twice a lower coordinate from being charged. By the definition of \(\ell\), for \(s>0\), \(W(\lfloor sn\rfloor)/n^{1/3}\ge(\ell-o(1))s^{1/3}\). The closed-set weak-limit bound for \([0,s]\), followed by \(s\uparrow x/2\), gives \(\nu([0,x/2))\ge\ell(x/2)^{1/3}\) for \(x>0\). With \(p=2/3\) and \(M=\int x^p\,d\nu(x)\), (6) becomes

\[
 4\ \le\ \frac23\ell^3-2^{-p}\ell^2 M .
 \tag{7}
\]

**Paper proof.** To bound the moment in (7), consider the sum of \(F^p\) over the eligible distinguished positions of a triple with sorted coordinates \(x\ge y\ge z\), off the full diagonal. Put

\[
 A=(2/3)^p+(1/3)^p,\qquad C_0=\frac{2^{1-p}(3/2)^p}{A}.
\]

If only \(x\) is eligible, \(F_x^p\le x^p+((y+z)/2)^p\le x^p+y^p+z^p\) by subadditivity. If two positions are eligible they are \(x,y\), including a tie of the top two positions, and \(x\le2y-z\le2y\). With \(s=x+y>0\) and \(t=z/s\le1/2\), concavity gives

\[
\begin{aligned}
 x^p+y^p+z^p &\ge s^p(A+t^p),\\
 F_x^p+F_y^p &\le 2^{1-p}s^p(3/2+t)^p
 \le C_0s^p(A+t^p).
\end{aligned}
\]

For the first line \(x/s\in[1/2,2/3]\) and the concave symmetric sum attains its minimum there at \(2/3\). For the last step \((1+2t/3)^p\le 1+(2p/3)t\) and \(A(2p/3)t\le t^p\), since \(A\le2\), \(2p/3=4/9\), and \(t\le1\). Also \(C_0\ge1\) by \(A\le 2^{1-p}\). Dropping the column cutoff increases this weighted sum. Average the three rotations in the finite cube, ignore the full diagonal at cost \(O(W(n)/n)\), and pass to the limit. The result, combined with (4), is

\[
 \frac{12}{5}=4\int_0^1 t^p\,dt\ \le\ \int F^p\,d\Lambda\ \le\ C_0\ell^2M .
 \tag{8}
\]

Equations (7) and (8) give \(\ell^3\ge6+18/(5C_0\,2^{2/3})\), which simplifies to (1). If \(\ell=+\infty\), (1) is immediate. Since \(W-W_*=1\), the normalization in (1) is unchanged. The proof of (8) uses the full interval domination and the shape of the selected triple. Total prefix mass alone gives no lower bound on \(\int F^p\,d\Lambda\).

**Conditional.** On an eventual 0/2 tail, \(w_i=(d_{i+1}-d_i)/2\) except for a fixed initial segment. The two switch orientations alternate and their counts differ by \(O(1)\) even after allowing the last index shift. Thus each count equals \(W_*(n)/2+O(1)\). Q2's norm interpretation identifies these switches with the separate valuation-2 counts on the tail. **Open.** Eventual omission of the middle trit and the exact optimum of the constrained triple problem remain unresolved. The φ half-index proportion estimate and Q2's two unit-error controls do not enter (1).

## 2. H → Q1 · Retention and the spike obstruction

**Paper proof.** For the two reflected quadratics, write \(T_s=2T_{s-1}-r_s+Ha_s\), with \(H=4,3\) respectively, and \(r_s\ge0\). On a clean Q1 step with \(a_s=0\) and both \(T_{s-1},T_s\ge2\),

\[
 r_s\ \ge\ 2+\tfrac12(r_s-2)_++T_{s-1}-T_s .
 \tag{9}
\]

Indeed \(r_s-2=2(T_{s-1}-2)-(T_s-2)\) gives \((r_s-2)_+\le2(T_{s-1}-2)\). The closed trajectory \(2\to4\to2\) uses \(r_s=0,6\), has mass 6 over two steps, and has excess 4. It attains \(1/2\), even with the clean even-column constraint. H's mod-3 constraint after scaling enforces \(x\to 2x-3w\) in positive integers. Its \(1\to2\to4\to8\to1\) trajectory has total mass \(15g\) and excess \(12g\) over four steps with baseline \(3g/2\), where \(g=2\) or 8. That gives H's different sharp coefficient \(3/4\). If the excess is measured in the carry itself, the identity \(r_s=2+(T_{s-1}-2)+T_{s-1}-T_s+Ha_s\) has coefficient 1 on the signed carry excess, and hence coefficient 1 on its positive part once the negative part is charged exactly. A constant even carry above 2 attains coefficient 1.

**Paper proof from Kernel-verified input.** In an interval of Q1 steps \((U,V]\) let \(B\) count edges with either endpoint a trouble cut, \(J\) count the remaining runs, and \(G_I\) count deep preceding cuts in \([U,V)\). Q1's module-private Lean lemma `regular` gives \(a_s=0\) and each endpoint either deep with \(T=0\) or at \(T\ge2\) on those runs. From zero a clean step must stay at zero, so a run has at most one exit from the positive states. Put \(D_s=r_s-2-\tfrac12(r_s-2)_+-(T_{s-1}-T_s)\). A clean step from zero has \(D_s=-2\), a clean step into zero from a positive value has \(D_s=-1\), and (9) covers the other clean steps. On an edge touching trouble, \(D_s=T_s/2-1+Ha_s/2\) if \(r_s\ge2\), or \(D_s=T_{s-1}-2+Ha_s\) otherwise. In both cases the lower wall gives \(D_s\ge-(H+1)\). Summing yields

\[
 \sum_{U<s\le V}r_s\ge 2(V-U-G_I)+\tfrac12\sum_{U<s\le V}(r_s-2)_+
 +T_U-T_V-(H+1)B-J .
 \tag{10}
\]

Here \(B+J=O(1+S(V+2))\) by Q1's trouble count. The walls bound the endpoint cost by \(O(1+S(V))\). The zero self-loop pays exactly the deep loss in (10); a sharper coefficient on positive excess cannot remove it. Under Q1's envelope the prefix form rearranges to an upper bound on excess of \(2(P(V)-2V)+4G(V)+O(\sqrt V)\), reproducing the direction of its existing bound. It supplies no independent upper bound on \(G_{\rm long}\).

**Paper proof.** A cap \(M_X\) on nonnegative deviations gives \(\sum d_s^2\le M_X\sum d_s\). A lower bound of order \(X\) on the quadratic energy forces only order \(X/M_X\) in linear mass under that hypothesis. For \(0<\alpha\le1\), order \(X^{1-\alpha}\) peaks of height order \(X^{\alpha/2}\) are consistent with both linear energy and sublinear absolute mass \(O(X^{1-\alpha/2})\). For a recurrence-compatible model, take \(L=2^h\), an integer number \(m\ge1\) of peaks, and \(X=16mL^2\). In a window in the final half of \([0,X]\), splice \(m\) copies of

\[
 2\to4\to\cdots\to 2L\to2
\]

into the constant-2 path. Take \(a_s=0\) in that window and let \(r_s=2T_{s-1}-T_s\). The columns are even and nonnegative, and a wall level \(S=3L<\sqrt X\) accommodates the entire window for both values of \(H\). Such a level can be supplied by \(3L\) earlier bits with their diagonals outside the window. The path has total deviation \(O(mL)\) in \(L^1\) and \(\Theta(mL^2)\) in squared \(L^2\), with one peak of size \(2L-2\) per cycle. Choosing \(m=1\) permits the Q1 energy lower bound within even the \(O(X^{3/5})\) remainder of its \(L^1\) bound. Varying \(m\) as a power of \(L\) realizes the stated peak scale for \(0<\alpha\le1\). This construction specifies a local recurrence, the clean column parity, the walls, and endpoint carries. It does not realize the columns as the pair convolution of those earlier bits.

**Paper proof.** In H's settled system take odd \(h\ge3\) and replace a segment of the ordinary \(1\leftrightarrow2\) cycle by \(1\to2\to\cdots\to L\to1\). On the reset, \((2L-1)/3\) is integral. The segment uses \(h+1\) steps, so its endpoints match a segment of the ordinary cycle. Its extra squared carry deviations over that reference profile have order \(g^2 L^2\) per peak, while its column excess is \(g(2L-4)\). For fixed \(g\) this gives the same concentration mechanism with positive carries. H's stronger genuine-convolution model is the block of \(m_0\) consecutive occupied indices, with energy \(\Theta(m_0^{2d-1})\) and total mass \(m_0^d\); for \(d=3,4\), \(d^2<(d-1)(2d-1)\), so the excess is below H's sparse-cut error scale. That block does not give Q1's initialized reflected convolution or the concurrent wall constraints. The explicit reflected cycles above verify the local wall version separately.

**Conditional.** Q1's Theorem D comes from GF-539 and the contrary envelope. The energy coefficient is \(87/500=(87/50)/10\) on cofinal cuts. With a cap \(BX^{1/4}\) on the maximum reflected carry at those cuts, Q1 obtains \(G(X)\ge(87/(2000B)-o(1))X^{3/4}\). Its wall allows a larger cap and its error term is \(O(X^{3/5})\). Even the improved cap would give a lower bound on irregularity. **Open.** The upper bound \(G_{\rm long}(N)\le(1/27-\delta)N^{3/4}\) on unboundedly many even cuts under the envelope, and H's uniformly linear local excess hypothesis, still require independent input.

## 3. Q → H · Cubic balanced trits and reflected binary zeros

### Cubic mod-4 identities

**Paper proof.** Write \(y=x-1\), where \(x=\sqrt[3]2\) or \(\rho\). Their equations are \(y^3+3y^2+b y=1\) with \(b=3,2\). Let \(D=1-3z\), let \(X(z)\) be the balanced ternary series for \(y\), and let \(N=X/D\) be the series of nearest integers to \(3^k y\). Write \(N=T+2E\), where \(T\) is the series of rounded prefix parities \(t_k\). The initialized carry series is \(U=(1-X^3-3X^2-bX)/D\). Exact expansion gives

\[
 U\equiv D^{-1}-D^2T^3-3DT^2-bT-2(D^2T^2+b)E\pmod 4.
 \tag{11}
\]

For the square, \(N^2\equiv T^2\bmod4\), the invariance used by Q2. For the cube the mixed term \(6T^2E\) survives modulo 4. The linear term also sees \(E\) when \(b\) is odd. The coefficient of \(z^k\) modulo 2 is

\[
 U_k\equiv1-t_{\lfloor k/2\rfloor}-bt_k-\sum_{2i+j=k}(w_i\bmod2)t_j\pmod2 .
 \tag{12}
\]

This uses \(D^2T^3\equiv X(z^2)T(z)\bmod2\), so the cubic term involves a mixed sum. The formal series \(X=\pm z\) give the same parity stream \(T\) but different initialized carries modulo 4, at \(k=1\) for \(b=3\) and \(k=3\) for \(b=2\).

**Finite certificate.** For ∛2 at \(k=1\) and for \(\rho\) at \(k=2\) the literal carry is zero, with no \(i>k/2\) satisfying \(w_i\ne0\) and \(t_{k-i}=1\). At these cuts the half-index parities are 0 and 1, respectively. For \(\rho\) at \(k=8\) the half-index parity and carry are both zero. Its candidate indices 5 and 7 give \(r=k-i=3,1\), with \(U_6=U_2=0\), so neither candidate supplies a pair of odd carries. These cuts refute the direct Q2 charging rule in degree 3, including for the cubic with even \(b\). **Open.** A replacement selector giving a useful cubic interval budget by this mod-4 route.

### The reflected all-interval estimate

**Paper proof.** Let \(z=1-\{x\}\) for the three higher-degree roots, so its ones count the zeros of \(x\). Substitution in the original monic polynomial gives the following monic reflected equations \(f(z)=0\).

| Root | \(f(z)\) | \(K_d\) | \(C_f\) |
|---|---|---:|---:|
| ∛2 | \(z^3-6z^2+12z-6\) | 3 | 998 |
| \(\rho\) | \(z^3-6z^2+11z-5\) | 3 | 945 |
| √2 + √3 | \(z^4-16z^3+86z^2-176z+97\) | 12 | 65,113 |

Let \(f(z)=b_0+\sum_{h=1}^d b_h z^h\), \(b_d=1\), and use \(S(V)\) for the reflected one-count. Set \(r_j=c_j^{(d)}\), the ordered \(d\)-tuple count, \(L_j=\sum_{h<d,\ h\ge1} b_h c_j^{(h)}\), and \(T_j=2T_{j-1}-r_j-L_j\) initialized at \(-b_0\). For \(I=(U,V]\) put \(Z_I=\#\{U\le j<V:T_j=0\}\). Then every integer interval \(0\le U\le V\) satisfies

\[
 \sum_{U<j\le V}r_j
 \ \ge\ K_d(V-U-Z_I)-C_f(1+S(V)^{d-1}).
 \tag{13}
\]

The exact real-tail identity is \(T_j=\sum_{k\ge1}2^{-k}(r_{j+k}+L_{j+k})\). Delete columns hit by any lower term or repeated coordinate. For each lower degree there are at most \(S(V)^{d-1}\) tuples through \(V\). A repeated-coordinate sum is determined by the repeated index and the remaining \(d-2\) indices, giving at most another \(S(V)^{d-1}\) columns. Thus the number \(B\) of deleted columns is at most \(dS(V)^{d-1}\). On a clean run \((a,b]\) we have \(L_j=0\) and \(r_j=3g w_j\) with \(w_j\) a nonnegative integer, since each unordered tuple of distinct indices has \(d!\) permutations and \(d!=3g\) for \(g=2,8\).

Set \(e=\log_2g\) and \(K_d=3g/2\). Discard the first \(\min(e,b-a)\) preceding indices in \([a,b)\), regardless of sign. The clean recurrence gives \(T_{a+t}\equiv 2^t T_a\pmod g\), so every remaining carry is divisible by \(g\). Since \(T_j\le 2T_{j-1}\), the positive remaining carries form an initial segment. Pair consecutive positive carries and discard at most one unpaired positive carry per run. In scaled units \(T_j/g\), a pair with first entry 1 has second entry congruent to 2 modulo 3 and positive, so its sum is at least 3. If the first entry is at least 2, the second is at least 1. Each pair therefore contributes at least \(3g=2K_d\).

Each remaining negative carry has \(-T_j\ge g=2K_d/3\), hence \(T_j\ge K_d-\tfrac52(-T_j)\). Zero carries are charged to \(Z_I\). At a deleted edge or a discarded index the preceding carry contributes at least \(-\tfrac52(-T_j)_+\). With \(J\le B+1\) clean runs and \(D_I^-=\sum_{U\le j<V}(-T_j)_+\), summing gives the local bound

\[
 \sum_{U\le j<V}T_j
 \ \ge\ K_d\bigl(V-U-Z_I-B-(e+1)J\bigr)-\tfrac52 D_I^- .
\]

Let \(A=\sum_{h=1}^d|b_h|\), \(A_<=A-1\), \(M_q=\sum_{k\ge1}2^{-k}(1+k)^q\), and \(Q=1+S(V)^{d-1}\). As in H, tail coefficients use \(c_{V+k}^{(h)}\le Q(1+k)^{d-1}\), from fixing \(h-1\) entries and using \(S(V+k)\le S(V)+k\). Then \(T_V\le AM_{d-1}Q\) and \(T_U\ge-A_<M_{d-1}Q\). In the sum of negative carries, each \(|L_j|\) with \(j\le V\) has total weight at most 1, and each \(|L_{V+k}|\) has weight at most \(2^{-k}\). Therefore \(D_I^-\le A_<(1+M_{d-1})Q\), and the absolute lower-term mass through \(V\) is at most \(A_<Q\). Telescope once on \(I\):

\[
 \sum_{U<j\le V}r_j
 =\sum_{U\le j<V}T_j+T_U-T_V-\sum_{U<j\le V}L_j .
\]

Since \(B+(e+1)J\le(e+2)B+e+1\le((e+2)d+e+1)Q\), the cost of deleting columns and indices is at most \(K_d((e+2)d+e+1)Q\). The endpoint cost is at most \((A+A_<)M_{d-1}Q\), and the negative-carry penalty and lower-term mass cost at most \(A_<(\tfrac52(M_{d-1}+1)+1)Q\). This proves (13) with

\[
 C_f=K_d((e+2)d+e+1)+(A+A_<)M_{d-1}
       +A_<\bigl(\tfrac52(M_{d-1}+1)+1\bigr).
\]

For \(m_q=\sum_{k\ge1}2^{-k}k^q\), shifting the index gives \(m_0=1\) and \(m_q=1+\sum_{i=0}^{q-1}\binom qi m_i\) for \(q\ge1\). Thus \(m_1=2\), \(m_2=1+1+2\cdot2=6\), and \(m_3=1+1+3\cdot2+3\cdot6=26\). Expanding \((1+k)^q\) gives \(M_2=1+2\cdot2+6=11\) and \(M_3=1+3\cdot2+3\cdot6+26=51\). The values \(M_{d-1}+1=12,52\) make the last factor in parentheses \(31,131\), respectively.

| Root | \(A_<\) | Columns and indices | Endpoints | Negative carries and lower terms | \(C_f\) |
|---|---:|---:|---:|---:|---:|
| ∛2 | \(12+6=18\) | \(3(3\cdot3+2)=33\) | \(37\cdot11=407\) | \(18\cdot31=558\) | 998 |
| \(\rho\) | \(11+6=17\) | \(3(3\cdot3+2)=33\) | \(35\cdot11=385\) | \(17\cdot31=527\) | 945 |
| √2 + √3 | \(176+86+16=278\) | \(12(5\cdot4+4)=288\) | \(557\cdot51=28{,}407\) | \(278\cdot131=36{,}418\) | 65,113 |

**Paper proof.** The all-zero segment is permitted by the clean-column recurrence and satisfies its divisibility and sign bounds. There is also an exact old-column identity. Write \(z_j=\sum_{i\le j}a_i2^{-i}\) and \(R_s^{\le j}\) for the signed polynomial column using only indices at most \(j\). Evaluating the finite polynomial at \(z_j\) and splitting its columns at \(s=j\) gives

\[
 T_j=-2^j f(z_j)+\sum_{s>j}2^{j-s}R_s^{\le j}.
\]

A zero carry thus requires exact balance of the old columns against the prefix norm. A fixed-width boundary strip near future occupied positions can absorb only \(O(1+S(V+c))\) cuts for fixed width \(c\). In Q1 the zero cuts outside the width-two strip are exactly the deep cuts. This identifies the analogous zero-loss term in (13) without a bound on the number of such balances for the higher-degree roots. **Conditional.** On a sequence of sparse cuts with \(Z_{(0,N]}=o(N)\), (13) gives the same limiting convolution domination as H at degree \(d\). **External input.** The separate signed interval argument using Ridout does give the full coefficients for both digit orientations. No Ridout input or conditional zero-count estimate is used to establish (13). [Candidate P v7, Theorem B](../../papers/candidate-p-quadratic-binary-digits-v7/paper.tex#L88), [Theorem D](../../papers/candidate-p-quadratic-binary-digits-v7/paper.tex#L97)

## 4. Evidence and exact replay

The new deductions above are **Paper proof**, the decimal enclosures and finite runs are **Finite certificate**, and hypotheses attached to eventual omission, Q1's contrary envelope and the removal of reflected zero loss are **Conditional**. Q1's inputs are the **Kernel-verified**, module-private Lean lemmas [reflected_walls](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1716), [regular](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1464) and [trouble_sum](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1419). GF-496 is registered as a **Lean-supported paper proof** package, with a **Finite certificate** for the cubic sector threshold, and is used here only to identify the failed direct substitution. Ridout is **External input** for the historical signed route. The recurrence and concentration models delimit inference from the stated inequalities. They make no digit-frequency assertion. No benchmark status changes. Cross-provider AI review is internal review and is not independent human peer review.

The [exact verifier](../../scripts/phase65_w2_ex_qh_sol.py) uses integers and rational arithmetic. It tests all \(4{,}656\) nonempty intervals with endpoints in \([0,96]\) per relevant literal root, including the stronger Q2 (11) underlying (2), and (10) and (13) in their respective cases. It independently constructs ordered columns from exact polynomial floor brackets, checks the translated equations and the cubic mod-4 and mod-2 identities, and records literal counterexamples to the cubic charging rule. The sorted triple checks use scaled integer cube-root enclosures, with \(133/100>C_0\) for these finite comparisons. Synthetic carry edges, cycles and spike profiles check the retention and concentration calculations. The three reflected higher-degree prefixes have no clean columns through 96. Signed samples cover clean runs with positive, zero and negative carries, including four starts that first reach divisibility by \(g\) at step \(e\). The three negative-carry regressions check every subinterval against the repaired bound and confirm failure of the old bound on each full interval. The embedded AST guard rejects inexact literals and constructors, division, assertions, unapproved imports and unchecked power expressions. An explicit exception fixture runs in both modes. These checks concern the stated finite domains. The analytic arguments supply the conclusions outside those domains.

Run from the repository root with Windows CPython 3.13.13.

```powershell
python -I -B scripts/phase65_w2_ex_qh_sol.py
python -I -B -O scripts/phase65_w2_ex_qh_sol.py
```

| Artifact | Bytes | LF bytes | SHA-256 |
|---|---:|---:|---|
| Verifier source | 24,580 | 539 | `c950b93b53472f34f08281feb858e259452896099cc4c5508952187df8b62e34` |
| Stdout, both modes | 763 | 12 | `27170cb4ee888dffffc4efd9712cb8d6ebf3911c85927885dc17a1df136ebb6f` |

Both modes exited 0 with empty stderr and byte-identical stdout. The note, verifier source and stdout have zero CR bytes and no BOM. An independent AST pass counted zero float or complex literals, constructors, names or attributes, zero true divisions and zero assertion statements. The verifier completed 334,489 checks, plus 13 AST rejection fixtures. Its 20,776 sorted triple cases, 49,279 retention edges and 30 spike profiles are finite checks of the stated identities and inequalities.

| Literal root | Reflected binary zero carries through 96 | Balanced ternary \(W_*(96)\) |
|---|---|---:|
| √2 | 1, 4, 6, 9, 10 | 66 |
| φ | 5, 12, 21 | 67 |
| ∛2 | 1 | 63 |
| \(\rho\) | none through 96 | 64 |
| √2 + √3 | 31, 43 | — |

### Repair Ledger

| Finding | Repair and verification |
|---|---|
| C1 | Note lines 181–212 prove the local penalty \(-\tfrac52D_I^-\) and spell out the three sums giving 998, 945 and 65,113. Verifier lines 300–337 check the doubled local bound and compute the error terms. Lines 524–526 check the constants exactly. |
| M1 | Verifier lines 444–465 check settled residues and every sample subinterval. Lines 474–482 exercise four nondivisible starts. Lines 484–501 check exact sums and bounds for both clean cubic examples and the clean quartic example. Each full interval fails the old bound and passes the repaired bound. |
| N1 | Note line 220 links Candidate P v7 to Theorem B at `#L88` and Theorem D at `#L97`. |
| N2 | Note lines 22, 119, 137 and 224 clarify the interval endpoints, require odd \(h\ge3\) in the spike construction, and identify the three module-private Lean lemmas. |
