# Phase 63 Wave I B2 · Absolute heads and common exceptions for ln 2

**Paper proof.** At a fixed origin, even one cofinal sequence of shrinking literal Taylor or unadjusted atanh enclosures forces \(x=\ln 2\). A weaker test can keep both series' positive tail bounds, the exact reduced denominators of every **scaled** head, every numerator modulo its lcm with the powers of six specified primes removed, and every coefficient outside a set of density zero. These tests admit a fixed \(x\) with \(C_q=o(q)\) on every packet pair. The distinction is whether the absolute comparison uses the literal sums, including the discarded integer quotient.

**Paper proof.** An isolated sequence with \(C_q=o(q)\) already rules out simple base-4 normality and gives \(D_{(9q+1)/2}\ge 8/9-o(1)\), sharply. It need not give \(D^+=1\). In the opposite direction, positive upper exception densities against each constant on **separate** sequences of single packets suffice for \(D^-<1\). The sharp threshold for changing a minimizing constant between neighboring tests is \(3/4\) in the normalization \(C_q/q\).

**Open.** These conclusions do not decide which alternative holds for the literal logarithm. No new Kernel-verified or Lean-supported paper proof result is claimed. The arguments below are Paper proof except where explicitly labeled. Cross-model review is not independent human peer review.

## 1. Starts and the literal absolute constraint

Use \(q=3^a\ge27\), \(s=(q+1)/2\), \(N=(9q+1)/2\), \(B_q=[s,s+q)\) in integers and \(I_q=B_q\cup B_{3q}=[s,N)\). For any real \(x\) write

\[
 P_n=\lfloor 4^nx+1/2\rfloor,\qquad z_n=P_{n+1}-4P_n,\qquad
 w_n=4^nx-P_n\in[-1/2,1/2).
\]

Write \(A_d(q)\) for the count of \(z_n\ne d\) on the \(q-1\) internal edges of \(B_q\), \(d\in\{0,1,-1\}\). Put \(C_d(q)=A_d(q)+A_d(3q)\), \(C_q=\min_d C_d(q)\). There are \(4q-2\) edges. Neither the seam nor the outgoing edge of the last row is tested. \(D_M\) denotes extreme interval discrepancy of \(\{4^nx\}\) for \(0\le n<M\), and \(D^-,D^+\) its lower and upper limits.

Take \(X=\ln 2\), \(T_t=\sum_{j=1}^t 2^{-j}/j\), and \(F_r=2\sum_{1\le j\le r,\ j\ {\rm odd}}3^{-j}/j\). The two series equal \(X\) by integration of the geometric series. For odd \(r\),

\[
 0<X-T_t<U_t=\frac{2^{-t}}{t+1},\qquad
 0<X-F_r<V_r=\frac{9}{4(r+2)3^{r+2}} .
\]

A fixed \(x\) in either sequence of literal enclosures at unbounded lengths equals \(X\), even with closed endpoints. The same holds with the two opposite one-sided signs \(x\ge T_t,\ x\le F_r+V_r\) on independent cofinal lengths. Either sign alone leaves an entire side available. Even the following termwise variant is rigid on the tested tail. If every Taylor coefficient in place of \(1/j\) is a positive integer multiple of \(1/j\), the upper tail bound before slot \(j\) forbids a multiple at least two. For atanh, a positive integer multiple of \(2/j\) at each odd slot is similarly forced by the upper bound of \(9/8\) times its first literal omitted term. If imposed only eventually, this fixes only the tail.

For the [Phase 62 B1 absolute head](../phase62/w1-b1-ln2-pairs-sol.md#2-one-absolute-numerator-for-the-two-floors-of-every-pair), use \(i=2n,\ e=3q-1\), the core \(S=\sum_{b\ge1}2^{-3^b}/3^b\) and its prefix \(s_q\) through \(q\). Let \(E_i\) be the lcm through \(i\) omitting the positive powers of three, \(Y_i=2^i(T_i-s_q)\) in this packet and \(J_i=E_iY_i\). Let \(L_e=\mathrm{lcm}(1,\ldots,e)\) and \(\ell\) be positive integer bit length. Use

\[
 t=\max(4q+4\ell(q)+96,\ e+\ell(L_e)+4),\qquad
 l=\lfloor(t+3)/3\rfloor,\qquad r=2l-1 .
\]

Since \(t+1\le3l\), \(V_r<2^{-t-1}/(t+1)\) by geometric decay. Thus \(0<F_r-T_t<U_t\). With **literal** bridge and **unadjusted** \(F_r\), put

\[
 R_i(H)=E_i\left(2^i(F_r-s_q)-2^i(T_t-T_i)-H\right).
\]
\[
 0<R_i(Y_i)=E_i2^i(F_r-T_t)<\frac1{16(t+1)} .
\]

An alternative lattice head \(E_iH\in\mathbb Z\) in the same residual interval equals \(Y_i\), since the residuals differ by an integer. One terminal test and the literal backward recursion recover the packet. With literal tails a total \(x=X+\Delta\) requires \(H=Y_i+2^i\Delta\), so even without the lattice a passing row gives \(|\Delta|<2^{-i}/(16(t+1)E_i)\). If instead the proposed heads and bridges come from the candidate's own convergent Taylor series, the corresponding residual is \(E_i2^i(F_r-T'_t)\). Passing on unbounded packets again forces \(x=X\). Merely labeling an unrelated literal head as a witness for \(x\) gives no such link.

This is rigidity of the origin. It does **not** prove that sparse exceptions are impossible there. For a fixed origin under either full test, existence of sparse exceptions is exactly the unresolved literal question.

## 2. A fixed origin retaining both projected head systems

**Paper proof.** We give a local construction for every \(x\) sufficiently near \(X\). It uses no constant term in either series. Choose a first slot \(m_0\ge201\), odd and not a power of three, beyond any prescribed finite prefix and larger than every member of a prescribed finite set of odd parts. Put \(\Delta=x-X\) and require

\[
 |\Delta|<\frac{3^{-(m_0-1)}}{28m_0^2}.
\]

Use the six primes \(\mathcal P=\{11,13,23,31,73,113\}\) and
\(G_i=\prod_{p\in\mathcal P}p^{\lfloor\log_p i\rfloor}\). Here \(G_i\) refers only to a divisor of an lcm. The three head conventions are as follows.

| Series | Unscaled literal sum through slot i | Multiplier | Lcm D |
|---|---|---|---|
| Taylor | \(T_i\) | \(2^i\) | all indices through \(i\) |
| Taylor without core | \(T_i-s_i\), with \(s_i\) the core through \(i\) | \(2^i\) | \(E_i\) |
| Atanh | \(F_i\), including only odd slots | \(3^i\) | odd indices through \(i\) |

For multiplier \(b^i\) call the scaled head \(H_i\) and its numerator \(J=DH_i\). There are modified sums \(T'_i,F'_i\) converging to the **same** \(x\), retaining the literal core, with these properties simultaneously.

* Every scaled head has \(J'=DH'_i\in\mathbb Z\), \(J'\equiv J\bmod D/G_i\), and \(\gcd(J',D)=\gcd(J,D)\). Thus all reduced scaled denominators are exact. At the six primes both numerators are units when those primes divide \(D\). At all other primes the valuations truncated at the lcm exponents agree. The lost factor is at most \(i^6\).
* The unscaled denominators still divide \(b^iD\). We make no claim of identical cancellation against the additional \(b^i\). The individual changed coefficients use the lcm lattice, with no requirement that their denominators divide the slot index.
* Both series retain their original coefficients except on a common set of \(O(M/\log M)\) slots through \(M\). All even Taylor slots, all powers of three, and all slots on each prescribed odd-part ray are unchanged. In particular every activation and pending term on those rays is literal. The two series have positive coefficients at their allowed slots, differing from the originals by less than \((b+1)/(28i^2)\) before the factor \(b^{-i}\).
* For each head, \(|H'_i-H_i-b^i\Delta|<1/(28(i+1)^2)\). In particular \(0<x-T'_i<U_i\) and \(0<x-F'_r<V_r\) for odd \(r\). At the paired precisions of §1, \(0<F'_r-T'_t<U_t\). These are the same numerical bounds on the **new** sums. Neither \(F'_r\) nor \(T'_t\) is being identified with its literal counterpart.

### Construction and arithmetic checks

For \(p\in\mathcal P\), \(1\le u<p\), the two partial sums

\[
 S_{b,p}(u)=\sum_{j\le u}\frac{b-1}{j b^j}\pmod p
\]

are nonzero, with positive \(j\) throughout and odd \(j\) only for \(b=3\). This small lemma can be checked by starting at zero and adding the successive modular inverses times \(b-1\), skipping even slots for 3. **Finite certificate.** The replay checks primality by trial division and all \(2\sum_p(p-1)=516\) nonzero residues. The paper construction uses this finite lemma.

**Paper proof.** Write \(w=p^{\lfloor\log_p i\rfloor}\) for \(p\le i\). After multiplying the unscaled sum by \(w\), only slots \(wj\) survive modulo \(p\). All are retained in the noncore Taylor sum as well. Since \(b^w\equiv b\bmod p\), the result is \(S_{b,p}(\lfloor i/w\rfloor)\). This proves the literal unit assertion.

Start with unchanged sums before \(m_0\). Given an update slot \(m\), put \(h=\lfloor\log_3(m/200)\rfloor\) and take the next slot \(m'\) to be the least odd nonpower of three strictly above \(m+h\). Then \(h<m'-m\le h+4\), since among two consecutive odd integers at most one is a power of three here. Also \(m'\le11m/10\), for instance by \(h+4\le20\cdot3^h\). Counting slots below \(\sqrt M\) trivially and using the minimum gap above it gives the stated bound. The slots avoid every protected odd part because they are odd and larger than all of them.

On \(m\le i<m'\) prescribe the **unscaled** difference of partial sums to be \(u/(b^mG_m)\), choosing \(u\) separately for each series. This amounts to changing just the coefficient at \(m\), by differencing consecutive partial sums. Among the 32 integers from \(\lfloor b^mG_m\Delta\rfloor-15\) through \(\lfloor b^mG_m\Delta\rfloor+16\), choose the first satisfying the following sieve.

For each \(p\), let \(w\) now be its power at \(m\). While this power stays fixed, exclude

\[
 u\equiv -S_{b,p}(\lfloor i/w\rfloor)b^m(G_m/w)\pmod p .
\]

This is precisely the zero of the new sum after multiplying by \(w\). If the power increases, the change vanishes in the new test modulo \(p\). There are at most two forbidden residues per prime since \(m'-m<w\). Indeed \(w>m/113\) and for \(h\ge1\), \(m/113\ge200\cdot3^h/113\ge h+4\), while for \(h=0\) the individual powers are at least 11. At most \(2\sum_p\lceil32/p\rceil=24\) candidates are excluded. The same choice works with and without the Taylor core. The numerator increment is exactly \((D/G_m)b^{i-m}u\), divisible by \(D/G_i\). This proves the full congruence and gcd claims.

For \(m\ge201\), using powers of the first three primes larger than \(m/p\) and at least the last three primes themselves gives \(G_m>77m^3\). Thus

\[
 b^{i-m}\frac{16}{G_m}
 \le\frac{16\cdot27m}{200G_m}
 <\frac{1}{28(i+1)^2},
\]

using \(i+1\le11m/10\). Before the first slot use the hypothesis on \(\Delta\). The bound proves convergence. Differencing the scaled errors at \(i\) and \(i-1\) proves the coefficient estimate, hence positivity.

The literal Taylor tail scaled at \(i\) is at least \(1/(2(i+1))\), with slack below \(1/(i+1)\) at least \(1/(4(i+1)(i+2))\) from just the second term. For atanh at odd \(r\) the scaled tail is at least \(2/(9(r+2))\), with slack below \(3^rV_r\) at least \(4/(81(r+2)(r+4))\), again from the second term. For \(r\ge201\) this exceeds \(1/(28(r+1)^2)\). Earlier than \(m_0\) even the smallest of these unscaled slacks dominates the assumed \(|\Delta|\) for atanh, by monotonicity and the bound at \(m_0-1\). For the paired precisions, the scaled Taylor tail at \(t\) exceeds \(1/(4(t+1))\), while \(2^tV_r<1/(4(t+1))\) for \(t\ge224\), by \(t+1\le3l\) and the factor \((8/9)^l\). This proves the asserted two-scale envelopes, including the strict residual budget with both new sums.

### Which projections survive

**Paper proof.** The following distinctions concern one fixed total throughout.

1. With literal \(F_r\) and literal bridge in §1, the test of \(R_i(Y'_i)\) **modulo \(E_i/G_i\)** gives exactly the original residual, on every row, by the numerator congruence. The same holds for the Euclidean fractional part. With \(x<X\) the unwrapped residual is also positive eventually, since the head correction is then negative. The small unwrapped upper bound fails eventually. With the candidate's own bridge and literal \(F_r\), the unwrapped sign is still positive eventually but no modular equality is asserted. The opposite orientation is obtained by taking \(x>X\). In either direction all fixed-prefix absolute tests can be preserved by taking \(m_0\) sufficiently late and \(|\Delta|\) sufficiently small. For finitely many strict tests this also follows by taking the minimum positive slack.
2. The preceding construction permits a sparse set of **changes to the recurrence**. If the Taylor tails themselves must be literal at the tested rows, the correction is exactly \(2^i\Delta\). Lattice integrality and the same congruence become \(2^iG_i\Delta\in\mathbb Z\). On all sufficiently late rows this is equivalent to a rational \(\Delta\) with denominator supported on \(\{2\}\cup\mathcal P\). One row forces the support and the growing exponents give the converse. Literal atanh tails with the analogous projection give \(\{3\}\cup\mathcal P\), so both together leave just \(\mathcal P\). An exact initial value and the full literal recurrence leave no freedom at all.
3. Even allowing modified tails, imposing the congruence modulo **\(b^iD/G_i\)** on the numerator of the unscaled head, instead of \(D/G_i\), forces its unscaled change into \(G_i^{-1}\mathbb Z\). Successive changes differ by \(O(b^{-i})\) under the tail envelopes, but a nonzero difference is at least \(1/G_{i+1}\ge(i+1)^{-6}\). Thus the change is eventually a fixed rational if tested at every index, also for bounded gaps by the same argument. This stronger congruence has no arbitrary nearby-origin construction here.
4. If two totals differ by a rational \(\Delta\), **both** can have \(C_q=o(q)\) along the same selected sequence only if \(3\cdot4^n\Delta\) is eventually integral. Indeed §3 below puts both phases arbitrarily close to thirds simultaneously on most rows, whereas nonzero distances of \(3\cdot4^n\Delta\) to integers are bounded below by the reciprocal of its denominator. Conversely an eventual translation by a fixed third rotates the three concentrated phase alternatives, hence preserves sparseness by §3. In particular, with denominator supported on \(\mathcal P\) only integer shifts can share the sparse sequence. This classifies what the literal-tail modular test leaves free. It does not assert that any particular rational translate of \(X\) has sparse exceptions.

### Two unadjusted signs together are rigid

**Paper proof.** Suppose the packet heads have the form \(H_i=2^i(T'_i-s_q)\) with \(0<\alpha_i=2^i(x-T'_i)<1/(i+1)\). Test the two signs

\[
 R_i(H_i)>0,\qquad
 H_{i+2}-H_i-3\cdot2^i(F_r-s_q)>0
\]

on an internal edge, using the **same literal** \(F_r\) in both and the literal bridge in \(R_i\). The first left side divided by \(E_i\) equals \(2^i(F_r-x)+\alpha_i-2^i(T_t-T_i)\). The second is \(3\cdot2^i(x-F_r)+\alpha_i-\alpha_{i+2}\). For literal heads both signs hold because the scaled literal Taylor tail \(\sum_{j\ge1}2^{-j}/(i+j)\) decreases strictly. For any passing candidate they give

\[
 -\frac{2^{-i}}{3(i+1)}< x-F_r <\frac{2^{-i}}{i+1}.
\]

The first test alone permits every fixed \(x<X\) nearby eventually and the second permits every fixed \(x>X\) nearby eventually. Both orientations admit sparse continuations by the construction above and a choice of prefix on the desired side. For a fixed total even the two tests on different cofinal sequences force \(x=X\) by taking limits. If the total is allowed to move, take the last edge of \(B_{3q}\), using that packet's precision. Here \(i=9q-3=2N-4\), so \(2^{-i}/(i+1)+V_r<4^{-N}\) for \(q\ge27\) by §1. Hence \(|x-X|<4^{-N}\), and the half-grid argument of §4 changes at most two tested differences on the whole pair. This conclusion requires no lattice or (K). Replacing \(F_r\) in the forward test by \(F'_r\) would remove its lower bound relative to the literal origin.

### Fixed examples

For a concrete fixed \(x\), take \(m_0=201\), \(a=\lfloor4^{200}X\rfloor\), and

\[
 x=\frac{a-1}{4^{200}}+\sum_{k\ge15}4^{-k^2-1}.
\]

The distance is positive and less than \(2\cdot4^{-200}<3^{-200}/(28\cdot201^2)\). After the prefix there is a 1 just at each zero-based square position \(k^2\) from 225 onward and otherwise a 0. Equation (1) below gives \(C_q=O(\sqrt q)\). For an arbitrary \(m_0\), move the prefix and first square sufficiently far out. This gives a deterministic example without any denominator approximation hypothesis.

**Paper proof using the existing fixed control.** One may additionally keep the full denominator inequality (K) and eventual physical column-0 avoidance. Use the [BA-288 construction](../phase62/w2-ex-ln2-b-astra.md#4-fixed-and-varying-origins) giving a fixed total \(y\) with these properties and \(C_q=o(q)\). Replace its first \(h\) ordinary digits by the integer \(\lfloor4^hX\rfloor-1\) written in \(h\) base-4 places. Then \(0<X-x<2\cdot4^{-h}\), and all total phases from row \(h\) onward are unchanged. The digit positions of the retained tail have not moved. A fixed rational shift \(a/b\) preserves (K), since a failed inequality at \(P/Q\) gives an approximation to \(y\) at denominator \(bQ\) and the fixed factor \(b^{2+\epsilon/2}\) is absorbed by \(Q^{\epsilon/2}\). Here (K) means \(|y-P/Q|>s_D(Q)Q^{-2-\epsilon}\) eventually for every finite prime set \(D\) and \(\epsilon>0\), with \(s_D(Q)\) the full \(D\)-part and unreduced fractions allowed. Apply the two-series construction to this \(x\). The metric existence proof for \(y\) is not an assertion of (K) for the square example.

At row \(n\), the native comparison is between \(\lfloor4\{4^n(3S)\}\rfloor\) and \(\lfloor4\{4^n(x-S)\}\rfloor\). The ordinary digit is \(\lfloor4\{4^nx\}\rfloor\). Their distinction survives the prefix replacement. No new clock word is needed, and no statement on an ordinary digit is deduced from a native hit.

**External input.** [GF-538 and its dependencies](../../docs/registry/GF.toml#L8237) and [BA-288](../../docs/atlas/barriers.toml#L4631) distinguish the use of Krisman's unrefereed denominator theorem for the literal \(X\) from the paper construction of comparison totals. No theorem on (K) for the literal \(X\) is needed for the rigidity, projection or discrepancy proofs here. The Phase 62 [adversarial analysis](../phase62/w1-b2-ln2-adversarial-astra.md#6-what-the-unadjusted-atanh-prefix-determines) supplies the earlier translated-head comparison.

## 3. The sharp overlap threshold and the prefix

**Paper proof.** For the greedy ordinary digit \(a_n=\lfloor4\{4^nx\}\rfloor\), including the terminating convention at ties,

\[
 z_n=a_n+\mathbf 1_{a_{n+1}\ge2}-4\mathbf 1_{a_n\ge2}.
 \tag{1}
\]

Indeed the correction from truncation to half-up rounding is exactly the indicator at \(n\). A run of \(L\) edges with \(z=d\) gives

\[
 |w_n-d/3|\le(5/6)4^{-L}
 \tag{2}
\]

by \(w_{n+1}=4w_n-z_n\). Thus with \(C_d(q)\) exceptions all but at most \(LC_d(q)+2L\) rows of \(I_q\) obey (2). Conversely if all but \(o(q)\) phases approach the same third modulo one, the corresponding centered points are close to \(d/3\) with \(d=0,1,-1\) respectively at \(0,1/3,2/3\). A sufficiently close pair forces the integer \(4w_n-w_{n+1}=d\). These statements hold with \(d\) varying by pair. Take \(q\to\infty\) before \(L\to\infty\).

### Overlap and lack of cancellation

Choose any minimizer \(d_q\). If \(d_q\ne d_{3q}\), every common edge internal to \(B_{3q}\) is exceptional for at least one of them. Hence

\[
 C_q+C_{3q}\ge3q-1,\qquad
 \max\left(\frac{C_q}{q},\frac{C_{3q}}{3q}\right)
 \ge\frac{3q-1}{4q}.
 \tag{3}
\]

The exact minimum possible maximum is \(\lceil3(3q-1)/4\rceil/(3q)\), since the maximum is a multiple of \(1/(3q)\). For equality set \(j=\lfloor(3q-1)/4\rfloor\). Take three successive ordinary packets of all zeros, then \(3q-1-j\) zeros followed by \(j+1\) ones, then all ones. The two counts are \(j,3q-1-j\) and the winners are 0 and 1. The second count is \(\lceil3(3q-1)/4\rceil\) and at least \(3j\). To realize sharp asymptotic changes in **one** fixed expansion, continue after each pure terminal packet by a split packet and the opposite pure packet, reversing the symbols as necessary. Each split is defined with respect to its preceding pure packet size. Each test then comprises one split and one pure packet, so the limsup in (3) is \(3/4\).

There is no subtraction in the same-\(d\) count. The excess of \(C_q\) over \(\min_d A_d(q)+\min_d A_d(3q)\) is between zero and \(q-1\), by using the second packet's minimizer. The upper bound is attained by pure 0 and pure 1 packets. In contrast even the **raw signed sum** can cancel completely. Use \(1^q\) followed by \(2^{q-2}3\,0^{2q+1}\), with exponents denoting repetitions. Their internal differences are \(q-1\) times \(+1\), then \(q-1\) times \(-1\) and \(2q\) zeros, by (1). The sum is zero and \(C_q=2q-2\). These examples can be prescribed on disjoint pairs indefinitely.

Put \(\lambda=\min_d\limsup_q A_d(q)/q\) and \(L_*=\limsup_q C_q/q\). Then

\[
 \min(3/4,3\lambda)\le L_*\le4\lambda .
 \tag{4}
\]

For the upper bound choose the same \(d\) on both packets. If \(L_*<3/4\), (3) makes the minimizer eventually constant. Now \(C_{q/3}\ge A_d(q)\) for that \(d\), proving the lower bound. The alternating pure and split construction above has \(\lambda=1\). For \(0<\rho<1/4\), putting a fraction tending to \(\rho\) of ones and otherwise zeros in every packet gives \(L_*=4\rho\), \(\lambda=\rho\). Doing so in alternate packets and using pure zeros elsewhere gives \(L_*=3\rho\), \(\lambda=\rho\). Thus the two linear coefficients and the cutoff all have witnesses.

### What a sparse subsequence actually forces

Suppose \(C_q=o(q)\) along any sequence, with minimizing \(d_q\). The two packets **separately** concentrate on this same mode, since each nonnegative exception count for \(d_q\) is bounded by \(C_q\). A different winner on an overlapping sparse pair is eventually impossible by (3). Disjoint tests can choose their modes independently.

Equation (1) gives more than phase concentration. Two consecutive \(+1\) differences force the first digit to be 1, since the next digit must be below 2. Two consecutive \(-1\) differences similarly force 2. For mode zero, on tested edges each initial digit 1 or 2 is an exception and so is any direct switch between 0 and 3. Conversely every zero-mode exception either touches a 1 or 2 or is such a switch. Thus all but \(o(q)\) digits in \(I_q\) are 1, or all but \(o(q)\) are 2, or all but \(o(q)\) lie in \(\{0,3\}\) with \(o(q)\) switches, according to the mode. The zero mode does not determine the split between 0 and 3. Alternating runs \(0^k3^k\) for successive \(k\) give equal limiting proportions and sparse exceptions.

At least one ordinary digit therefore has prefix frequency at least \(2q/N-o(1)=4/9-o(1)\) at each selected endpoint, which already precludes simple normality. By (2) an arbitrarily short circular arc contains at least \(4q-o(q)\) of the prefix phases in the iterated limit. Hence \(D_N\ge8/9-o(1)\). Circular arcs may be used because complementing a wrapping arc gives an ordinary interval with the opposite signed deviation.

Here is the exact additional condition for \(D_N\to1\) **at these endpoints**. The following are equivalent under the stated sparse subsequence hypothesis.

* \(D_N\to1\) along it.
* The earlier prefix \(0\le n<s\) has \(o(q)\) internal exceptions to the **same** \(d_q\).
* For every fixed \(j\ge1\), \(C_{q/3^j}=o(q)\) on that sequence, ignoring the finitely many indices before this packet exists.

Indeed \(D_N\to1\) means arcs of length tending to zero contain all but \(o(N)\) points, by complementation. They must approach the mode selected by (2), since they intersect the concentrating part of \(I_q\). Two good consecutive points force \(z=d_q\). This gives the second assertion, which implies the third by restriction and inclusion of the tested pair, paying at most a boundary edge. For the converse fix a depth \(J\). Equation (3) forces agreement through all \(J\) preceding tests. Summing their errors and the finitely many seam edges leaves only \(O(q/3^J)\) earlier rows untreated. Let \(J\) increase after taking the limit. Equation (2) on the whole prefix gives the first assertion.

For **all** sufficiently late tests with \(C_q=o(q)\), the winner stabilizes forever by (3). Geometric summation of single-packet errors yields \(o(M)\) prefix errors for every \(M\), including a partial last packet because its entire packet has length \(O(M)\). Seams cost \(O(\log M)\). This yields \(D_M\to1\). Conversely such a limit implies \(C_q=o(q)\), for instance by the [Phase 62 direct discrepancy bound](../phase62/w2-ex-ln2-b-astra.md#direct-discrepancy-transfer). Thus the exact global criterion and its quantitative consequence are

\[
 D^-<1\quad\Longleftrightarrow\quad \lambda>0,\qquad
 D^-\le1-\min(1/5,\lambda/3).
 \tag{5}
\]

The equivalence follows from (4) and the all-pairs criterion. To get the stronger cutoff in (5), stabilize the mode of **every long prefix** whenever \(D^->4/5\). Recall the Phase 62 arc argument. On a prefix of length \(M\), take an arc of length \(\ell\) missing \(Mv\) points with \(\ell+v<1/5\) arbitrarily close to \(1-D_M\). Lift the arc about a center in \([-1/2,1/2]\). For any two consecutive good points \(y,y'\) in that lift, the integer \(4y-y'\) is within \(5\ell/2<1/2\) of three times the center. It is therefore the same \(d\in\{0,1,-1\}\) for every such pair. Its first point is within \(\ell/3\) of \(d/3\), by \(3y-d=y'-y\), and the second within \(4\ell/3\).

Any two such arcs for the same or adjacent prefix lengths have more than half the shorter prefix good in common for large \(M\). A common consecutive pair forces their modes to agree, since the first point cannot be within \(1/15\) on the circle of two distinct thirds. Thus a single \(d\) works eventually. For \(\ell<1/8\) both endpoints of every good pair are centered representatives, giving at most \(2Mv\) exceptions. Otherwise every good triple works for its first edge, giving at most \(3Mv+1\le2M(\ell+v)+1\) exceptions since \(v<2\ell\). Approach the infimum and take \(M=(3q+1)/2\). Then \(A_d(q)\le2M(1-D_M)+1\), hence \(\lambda\le3(1-D^-)\). This proves (5), including the complementary case \(D^-\le4/5\) by inspection. The cutoff \(1/5\) is attained by the orbit of \(2/5\), alternating with \(3/5\), for which \(\lambda=1\) and \(D^-=4/5\).

Also \(D^+=1\) iff a sequence of sparse pairs satisfying the fixed backward depths condition exists. For necessity take any prefixes with discrepancy tending to one and the largest pair endpoints \(N\) they contain. These endpoints have at least one third of the original lengths. The same shrinking arcs then miss \(o(N)\) points at those endpoints, and the direct bound and preceding equivalence apply.

### Two sharp failures of extrapolation

For words in long runs of 0 and 1 with \(o(M)\) boundaries through \(M\), let \(\theta_M\) be the prefix proportion of zeros. Outside the \(L\) positions before boundaries or the last cut, the phases are within \(4^{-L}\) of 0 or \(1/3\), according to the digit. Optimizing arc mass minus length gives

\[
 D_M=\max(\theta_M,1-\theta_M,2/3)+o(1).
\]

Indeed an arc hitting both small neighborhoods has length at least \(1/3-2\cdot4^{-L}\), and an arc hitting one collects at most its population plus the boundary error. Conversely take a short arc about either point or one covering both. Take the limits in the order of (2).

* Choose \(q_j=3^{j^2}\) for \(j\ge1\), put zeros on \(I_{q_j}\) and ones elsewhere. Each selected \(C_{q_j}=0\), with **the same** winner. Earlier such pairs contribute \(o(q_j)\), so \(\theta_N\to8/9\) and \(D_N\to8/9\) along these endpoints. This proves sharpness even without mode changes.
* Take \(q_j=9^j\) and fill the successive disjoint pairs \(I_{q_j}\) alternately with all zeros and all ones, starting at \(j=0\). Again each selected \(C_{q_j}=0\). At their endpoints the proportions of the most recent symbol tend to \(9/10\), by the geometric sum of lengths \(4q_j,4q_j/81,\ldots\). Between endpoints the proportions are monotone and pass arbitrarily close to one half. Thus \(D^+=9/10\) and \(D^-=2/3\). In particular even infinitely many perfectly frozen tests do not force upper discrepancy one.

## 4. A precision threshold for moving totals

**Paper proof.** A bound on the absolute distance to \(X\) at just one scale is different from simultaneous tests on a fixed total. For a nonnegative integer \(h\), restrict the tested edges to \(n+1<h\), retaining the seam omission, and write \(C_q^{<h}(X)\) for the resulting minimum. Then

\[
 C_q^{<h}(X)-2\ \le\
 \min_{|y-X|<4^{-h}} C_q(y)
 \ \le\ C_q^{<h}(X)+1 .
 \tag{6}
\]

For \(n<h\), distinct half-up boundaries \((k+1/2)4^{-n}\) from all levels are separated by at least \(1/(2\cdot4^{h-1})\) if \(h>0\). They are distinct across levels by parity after scaling. Thus at most one \(P_n\) changes, affecting at most two visible edges. For the upper bound keep the first \(h\) ordinary digits of \(X\) and continue with the constant digit 0, 1 or 2 for the minimizing mode \(0,1,-1\). The visible edges are unchanged by (1), and only the crossing edge can cost one more. This argument needs no clearance hypothesis.

Thus precision only to \(h\le s+o(q)\) permits a moving sparse control, while \(h\ge N-o(q)\) preserves the whole normalized minimum. In between, (6) gives a necessary and sufficient sparse-prefix criterion up to a bounded cost. The orbit of \(2/5\) has \(z=\pm2\) alternately, so every visible edge counts and the linear dependence on the visible length is real. An unadjusted absolute enclosure of diameter at most \(4^{-h}\) containing \(X\) gives the lower bound for its members, also at equality by the strict factor of two in the spacing. The extension giving the upper bound is for a full neighborhood, not necessarily a given one-sided enclosure. No single moving continuation in this construction is asserted to pass infinitely many shrinking absolute tests.

## 5. Finite certificate and reproduction

**Finite certificate.** The [standalone verifier](../../scripts/phase63_w1_b2_ln2_countermodels_astra.py) uses exact integers and fractions. It checks the six-prime sieve, the actual updates at \(m_0=201\), all three head conventions and their gcd and modular identities. It computes 10,668 scaled Taylor heads counting both conventions through 5,334 and 3,557 scaled atanh heads. There are 1,682 and 1,238 changed coefficients respectively. At each update, both endpoints of the independent enclosure for \(\Delta\) give the same floor for the sieve. The code floors the first \(b\) Taylor terms at scale \(2^b\), with \(b=10924\) here denoting bit precision, and adds \(b+1\) units for rounding and the tail. The square sample has an outward one-unit tail. No printed finite sample is used to infer (K).

At packet sizes 27, 81, 243 and 729 the Taylor lengths are 224, 599, 1779 and 5334. The largest odd atanh slots are 149, 399, 1187 and 3557. The literal modular test passes throughout. The full literal bridge and unadjusted residual reject respectively 0, 21, 243 and 729 modified heads. At 243 and 729 the last-edge forward sign is positive for literal heads and negative for the square sample. The replay checks the two-sign precision inequality at all four packet ends. Both sums in each system give the same half-up answers as its independent enclosure. The final pair below uses only the independent dyadic enclosures for the added packet. The ordered triples count exceptions to \(0,1,-1\).

| First q | Edges | Literal | Fixed square sample |
|---:|---:|---|---|
| 27 | 106 | 82, 84, 73 | 82, 84, 73 |
| 81 | 322 | 245, 242, 231 | 128, 280, 272 |
| 243 | 970 | 747, 701, 732 | 79, 932, 946 |
| 729 | 2914 | 2230, 2106, 2197 | 38, 2876, 2914 |

The last three literal triples reproduce [Phase 62](../phase62/w2-ex-ln2-b-astra.md#5-finite-certificate-and-receipt). The initial 200-digit assignment extends into \(B_{243}\). On \(B_{729}\) the 14 exceptional edges for mode zero are precisely the squares \(20^2,\ldots,33^2\). Further checks cover (3) and signed cancellation at nine scales, all 4096 ordinary six-digit words including terminating cases, four finite alternating endpoints via exact empirical discrepancy, and 369 continuations of \(2/5\) for (6). The AST audit has 12 negative fixtures for forbidden arithmetic, assertions, names and calls. Five additional failure probes exercise the live guards, including a corrupted reduced denominator.

~~~sh
python -I -B scripts/phase63_w1_b2_ln2_countermodels_astra.py
python -I -B -O scripts/phase63_w1_b2_ln2_countermodels_astra.py
~~~

Windows CPython 3.13.13 and Hail Linux CPython 3.14.4 each ran both modes. Hail used the identical bytes via an anonymous memory descriptor. All four exits were zero with empty stderr and byte-identical stdout. Source bytes were compared before and after the runs. Both deliverables use LF only.

| Bytes hashed | Length | SHA-256 |
|---|---:|---|
| Verifier | 13833 | `0c7d0cd90d72cd85afc016fb495fbac4dc931d6e759bfa1e9ed5c06ba4d79e18` |
| Stdout per run | 892 | `999f52a19a80b05f566c41091d2c11ded8f3471f17b4760382f153d8a4582d24` |
| Stderr per run | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The local arithmetic catalogue reported its data root missing. These computations use only the two series and the explicit control definitions.

## 6. Wave II exchange

**Conditional.** For B1 it suffices to prove for **each** \(d\) a positive \(\limsup A_d(q)/q\) on literal internal edges. Send three lower margins, the actual precision and the convention at ties. The three sequences may be disjoint. Use (4) and (5) to combine them. The two last-edge signs in §2 control moving origins within two edges. If a method retains only a prefix, report the visible edge count in (6). An estimate based on projected numerators must distinguish the absolute quotient lost in §2 or impose a stronger constraint such as literal coefficients at the sparse update slots.

**Paper proof.** For Track D, the alternating disjoint pairs refute passage from a sparse subsequence to \(D^+=1\). All fixed backward depths restore the implication. Equation (3) gives the exact price of changing modes, and the signed example has zero total drift with \(2q-2\) actual exceptions. For a nonnormality route, one sparse subsequence alone already forces an ordinary digit frequency of at least \(4/9-o(1)\) at selected endpoints, allowing the digit to vary.

**Open.** No such infinite sparse sequence or positive triple of lower margins has been proved here for \(\ln 2\). Literal native recurrence and the ordinary digit laws remain separate open targets. No benchmark or registry change is proposed.
