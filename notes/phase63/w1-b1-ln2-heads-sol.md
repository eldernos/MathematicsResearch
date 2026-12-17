# Phase 63 Wave I B1 · Absolute Taylor and unadjusted atanh heads for ln 2

**Paper proof.** A squared lag-six phase norm gives a common second-moment lower bound for all three rounded constants. Before reduction, the two literal prefixes have exact prime-power poles at suitable cuts. The poles at 2 and 3 and the leading residue at a prime \(p\ge5\) survive changes to specified lower-order terms. A packet-dependent rational translation can preserve the positive signed difference, its 2- and 3-adic valuations, and its entire cleared numerator modulo every retained lcm, while making every rounded edge constant. The strict unadjusted residual rejects this translation.

**Finite certificate.** Independent Taylor, unadjusted atanh, and restored absolute Taylor heads agree on every tested rounded, rank, digit and borrow decision. Both proposed linear thresholds pass on the five tested two-packet unions, including the new terminal packet \(B_{19683}\).

**Open.** A common infinite subsequence with a positive fraction of exceptions and unbounded literal column-0 hits remain open. This lane makes no **Kernel-verified** or **Lean-supported paper proof** claim. Cross-model review is not independent human peer review.

## 1. A simultaneous second-moment target

**Paper proof.** Let \(X=\ln 2\), \(q=3^a\ge27\), and \(B_r=[(r+1)/2,(3r-1)/2]\) in integer starts. Write \(I_q=B_q\cup B_{3q}\), and let \(\mathcal E_q\) be the set of left endpoints of the \(4q-2\) internal edges of the two packets. The seam is omitted. Define

\[
 P_n=\lfloor4^n X+1/2\rfloor,\qquad x_n=4^nX-P_n,\qquad
 z_n=P_{n+1}-4P_n=4x_n-x_{n+1}.
\]

Thus \(x_n\in[-1/2,1/2)\) and \(z_n\in\{-2,-1,0,1,2\}\). For each \(d=0,1,-1\) let \(C_d=\#\{n\in\mathcal E_q:z_n\ne d\}\) and \(M_d=\sum_{n\in\mathcal E_q}(z_n-d)^2\). Then

\[
 C_d\le M_d\le (2+|d|)^2 C_d,\qquad
 \min_d M_d=M_0+\min\!\left(0,\ 4q-2-2\left|\sum_{\mathcal E_q} z_n\right|\right).
\]

The minimum identity follows by expanding the squares. It permits a single comparison using the signed sum and the raw second moment, with both taken over the same edges.

Put \(y_n=x_n-d/3\). The identity \((4y_n-y_{n+1})^2=4(y_n-y_{n+1})^2+12y_n^2-3y_{n+1}^2\) gives

\[
 M_d=4\sum_{\mathcal E_q}(y_n-y_{n+1})^2
   +9\sum_{I_q}y_n^2
   +3\sum_{\text{packet entries}}y_n^2
   -12\sum_{\text{packet terminals}}y_n^2.
\]

For any collection of lag-six starts contained in the packet interiors with \(n+6\) also in the same packet, define \(R_q=\sum_n\|4^n(4^6-1)X\|^2\), where \(\|\cdot\|\) denotes distance to the nearest integer. Each vertex is an endpoint at most twice. Since the phase difference modulo one is \(y_{n+6}-y_n\), we have \(R_q\le4\sum_{I_q}y_n^2\). With \(|y_n|\le5/6\) the result is

\[
 M_d\ge\frac94 R_q-\frac{50}{3},\qquad
 C_q=\min_d C_d\ge\frac14 R_q-\frac{50}{27}.
\]

One can also sum the short-word energy \(W_n=(z_n-z_{n+6})^2+(z_{n+1}-z_{n+7})^2\) over the starts with \(n+8\) still in the packet. Applying \((u-v)^2\le2((u-d)^2+(v-d)^2)\) twice and charging each edge at most four times gives \(\sum W_n\le8M_d\) for all \(d\). These estimates use no external approximation theorem.

For the disjoint alternative use the six vertices \(n+\{0,1,2,6,7,8\}\) as one support. If \(\|4^n(4^6-1)X\|\ge2/9\), equality of the two two-edge words would give \(|x_n-x_{n+6}|<1/16\) by applying the recurrence twice. Consequently a separated support contains an exception to each constant simultaneously. A packing of \(K_q\) such supports gives \(C_q\ge K_q\). The replay uses \(R_q\) and \(W_n\) on all starts fitting the support, and its packing uses only supports that cross neither the seam nor an activation cut of the \(1,3,5,7\) rays. For a retained slot \(k=d2^v\), its activation occurs at the first start with \(2n\ge k+v\). Between cuts the active numerator over 105 multiplies by 4 at each start, and \(4^6\equiv1\pmod {105}\).

**Conditional.** A positive \(\limsup R_q/q\), a positive common linear lower bound for the three \(M_d\), or a positive \(\limsup K_q/q\) suffices for \(D^-(X;4)<1\). In particular \(\limsup R_q/q\ge1/25\) gives \(D^-(X;4)\le1-1/900\). The same bound follows from \(M_d\ge9q/100\) for all \(d\), or \(K_q\ge q/100\), on infinitely many common \(q\). In each case the Phase 62 transfer

\[
 1-D_N\ge \min\left(\frac15,\frac{C_q-1}{2N}\right),\qquad N=(9q+1)/2,
\]

applies with \(2N=9q+1\). The previously established superlogarithmic counts provide divergence, with no positive linear lower bound. [GF-538](../../docs/registry/GF.toml#L8237) · [Phase 62 transfer](../phase62/w2-ex-ln2-b-astra.md#direct-discrepancy-transfer)

## 2. Subtract the literal prefixes before taking residues

**Paper proof.** For \(M\ge1\) and odd \(J\ge M\) set

\[
 T_M=\sum_{k=1}^M\frac1{k2^k},\qquad
 A_J=2\sum_{\substack{1\le k\le J\\k\text{ odd}}}\frac1{k3^k},
 \qquad D=A_J-T_M,\qquad U_M=\frac{2^{-M}}{M+1}.
\]

Both series sum to \(X\), by the power series for \(-\log(1-t)\) at \(t=1/2\) and for \(2\operatorname{atanh}(t)\) at \(t=1/3\). The Taylor tail lies in \((U_M/2,U_M)\) by taking its first term and then bounding the whole geometric tail. The atanh tail is at most \(1/(4(J+2)3^J)<U_M/2\) by the same method with ratio \(1/9\). In particular \(0<D<U_M\). This sign is a claim about the two complete finite prefixes as real rationals.

Take \(M=2^b\) and \(J=3^c\ge M\). The maximum of \(k+v_2(k)\) for \(k\le M\) is uniquely \(M+b\) at \(k=M\). The atanh denominators are odd. The maximum of \(k+v_3(k)\) for odd \(k\le J\) is uniquely \(J+c\) at \(k=J\), and the Taylor denominators have 3-adic order at most \(\lfloor\log_3 M\rfloor\). Therefore

\[
 v_2(D)=-(M+b),\qquad v_3(D)=-(J+c).
\]

The same valuations hold if either prefix drops any of its lower-order terms, keeping these two distinguished summands. For instance dropping slots with odd parts \(9,11,13,17\) preserves both at \(M=1024,\ J=2187\). The sign claim above is for the literal pair, since dropping terms changes the real comparison.

There is also a residue for primes beyond the selected rays. Fix \(p\ge5\), put \(u=p^r\) with \(r\ge1\), and take \(u\le M\le J<2u\), \(J\) odd. Each prefix has precisely one slot of \(p\)-adic denominator order \(r\), namely \(u\). Preserve or delete these slots according to \(\tau,\alpha\in\{0,1\}\) in the Taylor and atanh prefixes, and arbitrarily delete other terms. For the resulting signed difference \(D'\), the rational \(uD'\) has denominator prime to \(p\) in lowest terms. Its reduction is

\[
 uD'\equiv \frac{2\alpha}{3}-\frac{\tau}{2}\pmod p.
\]

Indeed \(2^{p^r}\equiv2\) and \(3^{p^r}\equiv3\pmod p\). The three nonempty peak patterns give \(1/6,-1/2,2/3\), respectively, so \(v_p(D')=-r\) in each case. If both peaks are dropped, the normalized residue vanishes. For the literal pair the \(1/6\) residue and the positive sign hold together. These are reductions of the pre-reduction rational difference, after removing the specified \(p\)-power from its pole.

## 3. The absolute head and an exact obstruction for residue-only use

**Paper proof.** Let \(S=\sum_{k=3,9,\ldots}2^{-k}/k\), and let \(\sigma_r\) be its prefix through slot \(r\). On \(B_r\) use \(i=2n\) and

\[
 Y_i=\sum_{\substack{k\le i\\ k\neq3,9,\ldots}}\frac{2^{i-k}}k,\qquad
 E_i=\operatorname{lcm}\{k\le i:k\neq3,9,\ldots\}.
\]

At all these rows \(2^iT_i=Y_i+2^i\sigma_r\). With the same \(M,J\), subtract the finite Taylor suffix after \(i\) from the unadjusted atanh prefix and retain the real residual

\[
 \mathcal A_i(H)=E_i\left[2^i(A_J-\sigma_r)-\sum_{i<k\le M}\frac{2^{i-k}}k-H\right].
\]

Let \(e\) be the terminal binary index of the packet or packet union and \(L_e=\operatorname{lcm}(1,\ldots,e)\). If \(M\ge e+\operatorname{bitlength}(L_e)+4\), the literal head satisfies \(0<\mathcal A_i(Y_i)=E_i2^iD<1/(16(M+1))\). At the terminal row this open window recovers the unique candidate on \(E_e^{-1}\mathbb Z\). Within each packet all intervening slots are retained, so applying \(Y_{i-1}=(Y_i-1/i)/2\) to the terminal head determines every offset used by the lag tests. One can then enclose the full Taylor tail at each row to certify the exact half-up decision and the gates on these same starts. For a shifted head \(Y_i+2^i\Delta\) the unnormalized residual is \(2^i(D-\Delta)\). If the two heads pass the same residual window at \(e\), then \(|2^e\Delta|<1/(16(M+1)E_e)\). In particular a fixed nonzero shift fails on late packets.

There is an obstruction even if the sign and the full reduced numerator are used together. For the entire union take a common cut \(M=2^b\ge e+\operatorname{bitlength}(L_e)+4\), \(e=9q-1\), and \(J=3^c\ge M\). A common denominator of the two prefixes is

\[
 H=2^{M+b}3^{J+c}\left(\operatorname{lcm}(1,\ldots,J)\right)_{(6)},
\]

where the subscript \((6)\) means removal of the factors at 2 and 3. Then \(HD\) is an integer coprime to 6. Choose \(\Delta\) on the rational grid with mesh \(E_e/H\). The cleared difference \(H(D-\Delta)\) is congruent to \(HD\) modulo \(E_e\), hence modulo **every** \(E_i\) in the union, even after multiplying both numerators by \(2^i\). It stays coprime to 6 as \(6\mid E_e\). Thus the two valuations are preserved. Choosing \(\Delta<0\) also preserves the positive residual sign and the strictly increasing unnormalized residual \(2^i(D-\Delta)\).

For any \(d=0,1,-1\), write \(s=q+1\) and choose a center \(X_0=(k+d/3)2^{-s}\) with \(k=\lfloor 2^sX\rfloor-1\). Then \(X-X_0\ge(2/3)2^{-s}\) and every centered phase of \(X_0\) on the union equals \(d/3\). The mesh is \(<2^{-e-4}3^{-J}\). It is smaller than the radius \(2^{-e}/(54q)\), so one can choose a negative rational \(\Delta\) with \(X+\Delta\) strictly within this radius of \(X_0\). The centered phases are all within \(1/(54q)\) of \(d/3\). Their half-up integers agree with the center's, giving \(z_n=d\) on both packets, including the seam. In particular \(C_q=0\) and \(M_d=0\).

For the native gate the clock in each \(B_r\) has finite phase \((-4^j\bmod r)/r\) at \(n=(r+1)/2+j\). Indeed \(2^{r-k}\equiv1\pmod k\) for each positive power \(k\) of 3 through \(r\), and \(\sum r/k=(r-1)/2\). The finite phase has distance at least \(9/(36r)\) to the \(1/36\) grid, since its numerator is \(2\bmod3\) and \(r\ge27\). The first omitted clock term contributes at most \(6/r\) after scaling by 36. The terms starting at slot \(9r\) bring the scaled tail to less than \(7/r\). Thus the true clearance exceeds \(1/(18r)\). On the translated union the remainder ranks are those for the exact modal center, because the perturbation of every scaled total phase is \(<1/(54q)\). With \(G=\lfloor36\{4^nS\}\rfloor\), \(B=\lfloor36\{4^n(X+\Delta-S)\}\rfloor\), and \(V=(G+B+1)\bmod36\), this gives \(V=12d\bmod36\) and no hits in columns \(0,3,6\). The terminal test rejects the translation because its displacement from \(X\) is at least \((2/3)2^{-s}-2^{-e}/(54q)\), exceeding the allowable shift.

This construction preserves the sign and the cleared congruences of the residual attached to a translated head. It changes the absolute magnitude. It makes no identification of a translated head with the literal Taylor summands. The exact arithmetic obstruction is to using these projections of the signed pre-reduction difference to force spread. [Phase 62 clock and exact native sector](../phase62/w1-b1-ln2-pairs-sol.md#1-the-native-sector-and-the-same-label-alternative)

**External input and inherited Paper proof.** In Phase 62, (K) is Krisman's denominator-form bound for \(X\) and each fixed rational translate, with a threshold that may depend on the origin. Applying it at the moving \(X+\Delta\) on the frozen chain would require a uniform threshold which the theorem does not supply. BA-288 instead gives a **single fixed total** satisfying the full inequality, avoiding column 0 everywhere, with \(C_q=o(q)\) and \(D_N\to1\). Its minimizing \(M_d\le9C_q\), any disjoint packing is at most \(C_q\), and the lag identity above gives \(R_q=o(q)\). The controls preserve the selected Taylor rays and pending coefficients under an additive change to the head. Replacing \(A_J\) by \(A_J+\Delta\) would also preserve the whole residual for that shifted head. Keeping \(A_J\) unadjusted excludes each distinct fixed control eventually. Uniqueness yields no count of the literal scaled remainders away from any modal center. The fixed isolated-column controls also prevent pooling columns \(0,3,6\) as native evidence. [BA-288](../../docs/atlas/barriers.toml#L4631) · [B2 unadjusted head and moving lattice imitation](../phase62/w1-b2-ln2-adversarial-astra.md#6-what-the-unadjusted-atanh-prefix-determines) · [Phase 62 fixed and varying origins](../phase62/w2-ex-ln2-b-astra.md#4-fixed-and-varying-origins)

## 4. Native decisions and finite contract

**Paper proof.** Write \(D_x=\lfloor4^{n+1}X\rfloor\), \(D_s=\lfloor4^{n+1}S\rfloor\), and \(b=\mathbf1_{\{4^{n+1}X\}<\{4^{n+1}S\}}\). For the unshifted origin the native comparison is

\[
 (D_x-D_s-b)\bmod4=\lfloor G/3\rfloor\bmod4 .
\]

The ordinary base-4 digit is \(D_x\bmod4\). The native comparison uses the remainder digit and its borrow, so a native hit, a matched digit, and an ordinary digit are distinct data. On columns \(3t\), \(t=0,1,2\), the shifted remainder digit is \(\lfloor(B-12t)/9\rfloor\bmod4\). The replay compares this directly to the equivalent sector gate, while retaining the ordinary-digit histogram on column-0 hits alone.

**Finite certificate.** The finite domain comprises every row in \(B_{81},B_{243},B_{729},B_{2187},B_{6561},B_{19683}\). The five consecutive unions use only internal edges. There are no sampled or dropped literal starts. For each packet the code brackets both literal prefixes by downward integer rounding of their summands and adding one unit per term to the upper bound. It checks the strict signed prefix gap, recovers the unique terminal numerator and independently constructs that integer by Taylor recurrence. Every row then has three absolute decisions, from the Taylor prefix with a positive tail bound, the unadjusted atanh prefix with a positive tail bound, and the restored rational head plus a 64-term Taylor tail enclosure. The strict half-up, ordinary and remainder quarter floors, core and remainder ranks, and borrow agree. The packed supports also have certified circular separation at least \(2/9\), lift distance at least seven, unequal signed words and equal activated residues. \(R_q\) is bounded below by directed 48-bit distance intervals, and the comparison with \(\min_d M_d\) is made in integer units.

The tuples below are ordered by \(d=0,1,-1\). The packing is the sum of the two independent greedy packings with earlier left endpoints chosen first.

| First packet \(q\) | Internal edges | \(C_d\) | \(M_d\) | Disjoint separated supports |
|---:|---:|---|---|---:|
| 81 | 322 | \(245,242,231\) | \(467,843,735\) | 37 |
| 243 | 970 | \(747,701,732\) | \(1467,2351,2523\) | 129 |
| 729 | 2914 | \(2230,2106,2197\) | \(4345,7153,7365\) | 400 |
| 2187 | 8746 | \(6567,6574,6537\) | \(13125,21921,21821\) | 1203 |
| 6561 | 26242 | \(19641,19700,19656\) | \(39180,65626,65218\) | 3589 |

There are 26,244 rows in the largest union and 29,484 distinct literal rows in the whole replay. On \(B_{19683}\), there are 10,915 eligible separated starts and 2,689 packed supports. The first packed support starts at \(n=9842\) and has words \((1,-1)\), \((0,-2)\) and initial lift values 7 and 32. For the atanh and restored head enclosures over all six packets, clearance for the half-up, ordinary, remainder rank and remainder quarter decisions is at least \(2^{-17}\) in the corresponding scaled floor arguments. The native counts on \(B_{19683}\) are \(4970,4861,4967\) in columns \(0,3,6\). The ordinary digit histogram on its column-0 hits is \((1406,1070,1120,1374)\). On 3,730 of those rows the native matched digit differs from the ordinary digit. The lag-square lower bounds per packet, multiplied by \(1000/q\) and rounded down, are \(74,76,81,86,84,83\) in increasing \(q\).

The separate Fraction checks cover \(p=5,7,11,13,17\) with \(r=2\), in all four peak patterns after masking lower-order terms. The clear-numerator freeze uses \(B_{27}\cup B_{81}\), \(M=1024\), \(J=2187\), and 108 rows per translated origin. It verifies each of the three constants on all 107 edges including the seam. In all three cases the valuations are \((-1034,-2194)\), the cleared numerator is unchanged modulo the terminal retained lcm, all three column counts vanish, and the terminal literal window rejects the shifted head. These rational translates are finite constructions. The infinite fixed BA-288 controls are used by proof in §3.

### Verification receipt

Run the [standalone verifier](../../scripts/phase63_w1_b1_ln2_heads_sol.py) from the repository root.

~~~sh
python -I -B scripts/phase63_w1_b1_ln2_heads_sol.py
python -I -B -O scripts/phase63_w1_b1_ln2_heads_sol.py
~~~

**Finite certificate.** Both modes completed on Windows x64 CPython 3.13.13 and Hail Linux x86_64 CPython 3.14.4. Hail received the same source over SSH through an anonymous memory descriptor and used the corresponding python3 flags. The four replays exited 0 with empty stderr and byte-identical stdout. Wall times for the concurrent runs, including SSH for the Hail runs, were 70,220 and 70,267 ms on Windows and 77,618 and 77,623 ms on Hail. The verifier source was byte-identical before and after. The embedded audit checks its own source, rejects ten negative AST fixtures covering floating and complex arithmetic, true division, assertions and dynamic execution, and checks an explicit failing requirement under both optimization modes. No seed is used.

| Bytes hashed | Byte length | SHA-256 |
|---|---:|---|
| Verifier source | 20233 | `4733f3eca2f5adb51c97f7c96e57ceb3c7782bb35284205712afa5ce0d6902d5` |
| Stdout per run | 2771 | `2cb102a8868412c3fb842d70e5e02a311072d0940b9f4aaa1d358b3b0791a2bb` |
| Stderr per run | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Ordered row and support payload | streamed | `7056ee69ea5a688cb23a869d5c06c639218c88a25079f880c7a412f93fda4b86` |

Base revision `03e83e6d96c58511c3ecadd76b2fac546b3adad3` with the two uncommitted lane files. The local arithmetic catalogue reported its data root missing. The replay uses only its source and the standard library. The two deliverables use LF line endings and have zero CR bytes.

## 5. Wave II handoff to Track D

**Conditional.** The square identity and the disjoint support charging use only correctly rounded original phases, so both apply with \(X=\pi\). Exchange one absolute interval \(L<X<U\) per packet, with a specified integer denominator, plus a separate interval from the restored head wherever the representation permits. At every exact start \(n\), test that \(4^n[L,U]+1/2\) lies strictly inside one unit cell. Send the worst certified clearance, the ordered \(P_n,z_n\) stream with a hash, the signed sum and \(M_0\) on the two interiors, and the seam convention. For each lag-six packing send all six starts, both words and the certified circle-distance lower bound, along with the total admissible starts and number of disjoint supports. A scaled lag-square lower bound or a support lower bound must survive on the **same** two-packet subsequence as the absolute decisions. An interval meeting a rounding boundary requires a sharper absolute enclosure for that same start. Track D can exchange a sharper directed bound for this step without any use of the Stoneham clock or native columns.

**Open.** The first missing estimate for B1 is a linear lower bound for the squared lag signal of the literal absolute head, or a direct linear lower bound for the minimum rounded second moment. The pole calculations and the fixed and moving control tests give no such estimate.
