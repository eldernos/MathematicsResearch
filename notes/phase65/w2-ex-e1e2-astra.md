# Effective Euler repetitions at variable lags

Phase 65, Wave II, W2-Ex-E1E2-Astra. Base `250deacac3e2a771e6ea40e00ef4a8fb92737f57` on `research/phase-65-classical-repetitions`. [Exact verifier](../../scripts/phase65_w2_ex_e1e2_astra.py).

## 1. The conclusions and their limits

Let \(L=L_e(i,j)\) count matching fractional digits of \(e=\exp(1)\) starting at positions \(i+1,j+1\) in base \(b\), allowing overlap. Use floors, \(0\le i<j,\ r=j-i,\ j>c\). Put \(q=b^j-b^i\), \(C(q)=q\|qe\|\), where the norm is distance to the nearest integer. Write \(Q_k\) for the Padé denominators in §2 and set

\[
 K=K(q)=\max\{k:Q_k\le4q\},\qquad H=H_b(j)=\max\{k:Q_k<4b^j\}.
\]

Set \(N=65536\).

**All-index exclusion.** For each row, \(L<j-c\) whenever either start test passes, subject to exactly the finite exceptions in §1.1 and the additional decimal restriction below. For the sharper test one may replace \(H\) by \(K\). In the binary \(c=3\) row require even \(r\). The last column is convenient when computing no Padé terms.

| Base | \(c\) | Sharper sufficient start test | Simpler sufficient start test |
|---:|---:|---|---|
| 2 | 0 | \(2^i>8(H+1)\) | \(3\cdot2^i\ge2j\) |
| 2 | 1, 2 | \(2^i>16(H+1)\) | \(3\cdot2^i\ge4j\) |
| 2 | 3, even lag | \(2^i>32(H+1)\) | \(3\cdot2^i\ge8j\) |
| 4 | 0 | \(4^i>8(H+1)\) | \(3\cdot4^i\ge4j\) |
| 4 | 1 | \(4^i>16(H+1)\) | \(3\cdot4^i\ge8j\) |
| 6 | 0 | \(2\cdot3^i>H+1\) | \(10\cdot3^i\ge j\) |
| 6 | 1 | \(5\cdot2^i>2(H+2)\) | \(25\cdot2^i\ge2j\) |
| 10 | 0 | \(2\cdot5^i>H+1\) | \(8\cdot5^i\ge j\) |
| 10 | 1 | Same, with the restriction below | Same, with the restriction below |

The sharper uniform threshold \(i_0(j)\) is the first nonnegative integer passing the indicated strict inequality. Equivalently for \(\alpha p^i>X\) it is the number of powers \(1,p,p^2,\ldots\) at most \(\lfloor X/\alpha\rfloor\). This specifies the integer boundary including equality. No constant start index can pass these growing tests for every \(j\). The strip below the test has width \(\log_p j-\log_p\log j+O_b(1)\) since \(\log Q_k=k\log k+O(k)\). Section 5 gives a further exclusion inside the strip. For **each** \(j>65536\), at most **one** start in the domain of a row survives its arithmetic tests, including the decimal restriction. This last statement needs no digit search. Across all \(j\le X\) there are \(O(\log X)\) possible distinct lags and \(O((\log X)^2)\) possible matching pairs per row, even including the strip.

**Decimal \(c=1\).** Let
\[
 D=\mathrm{lcm}(1,\dots,64)=1182266884102822267511361600.
\]
Above the start cutoff a failure for \(j>65536\) requires **all** of the following.

* \(r>1\). Either \(r\equiv1\bmod D,\ i\equiv0\bmod(D/2)\), or \(r\equiv-1\bmod D,\ i\equiv1\bmod(D/2)\).
* \(K\) is even and
  \[
  2(10^j-10^i)=Q_K+17Q_{K-1}\quad\text{or}\quad 17Q_K+Q_{K-1}.
  \]
* The rational near-integer test of §5 passes.

Failure of any one of these conditions suffices for exclusion. Thus the start test alone, with the finite table, works for every \(1\le r\le D-2\) and also for every \(i<D/2\). For unrestricted lags §4 gives an exact computable adjustment to \(i_0(j)\), with at most one additional start to check. The exceptional Padé indices above the cutoff, if any, grow faster than \(K\mapsto K^{5/4}\). **Open.** I do not get an unqualified logarithmic start cutoff for decimal \(c=1\). The gap \(17/2-10\) is negative. The two displayed forms really survive the small-product sieve. No claim that either occurs at a large radix difference is needed.

**Reverse transfer.** The existing decimal growth hypotheses already hold at 64. Replacing them by linear prime-power estimates alone leaves both chord thresholds unchanged. Using the exact denominator improves 4028 and 4602 to 3548 and 4062. A different, signed estimate at \(K\) gives 421 and 449. With the finite check this proves
\[
 C(9\cdot10^n)>418/5\qquad(n\ge2).
\]
It fails for \(n=0,1\). This strengthening is a paper deduction with a finite certificate. The [existing Lean theorem](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L378) has \(n\ge4602\).

### 1.1 All literal exceptions through 65,536

**Finite certificate.** Each entry lists **every** \((i,j,L)\) with \(0\le i<j\le65536,\ j>c,\ L\ge j-c\), including starts outside either sufficient test. For \(j\le c\) every pair satisfies \(L\ge j-c\) trivially. The table includes the unrestricted binary \(c=3\) scan to display the lag-parity distinction.

| Base | \(c\) | Triples |
|---:|---:|---|
| 2 | 0 | (0,3,4) |
| 2 | 1 | (0,2,1), (0,3,4), (1,4,3), (5,6,5) |
| 2 | 2 | (0,3,4), (2,3,1), (1,4,3), (5,6,5) |
| 2 | 3 | (1,4,3), (2,5,2), (5,6,5), (5,7,4), (6,7,4). Only (5,7,4) has even lag. |
| 4 | 0, 1 | None |
| 6 | 0, 1 | None |
| 10 | 0 | None |
| 10 | 1 | (1,5,4) |

For example the decimal strings beginning at positions 2 and 6 both start with 1828. Their next digits are 1 and 4. A claim with \(c=1\) at all decimal pairs would already fail here.

To dispense with the finite exception table while retaining the start and lag conditions, take \(j_0=4,7,7,8\) in order for the four binary targets. In bases 4 and 6 take \(j_0=c+1\), and in decimal take \(j_0=1,6\) respectively. These are convenient cutoffs from the entire scan. Some listed exceptions fail the start tests themselves.

### 1.2 Constant and periodic blocks

Agreement of \(j-c\) digits means exactly period \(r\) on positions \(i+1,\ldots,2j-c\). Period need not be least period. Thus in any applicable row a period-\(r\) block starting at \(i+1\) has length at most \(i+2r-c-1\). For a fixed \(r\), replace \(j\) in the last column by \(i+r\). Once the test passes it keeps passing, since \(p(i+r)\ge i+1+r\) for \(p\ge2\). This is a terminating integer prescription for the first sufficient tail start. For decimal \(c=1\) retain the stated residue restriction, or use \(c=0\) for all lags.

For \(r=1\) the maximal length of a constant run beginning at \(i+1\) is \(1+L_e(i,i+1)\).

* Binary runs have length at most \(i-1\) for \(i\ge2\) except \(i=2,5\), where the lengths are 2 and 6. The simpler test holds from \(i=2\) by induction.
* Quaternary and senary runs have length at most \(i\) for all \(i\ge1\). The last column holds from \(i=2\) and \(i=1\), respectively, and §1.1 covers \(i=1\).
* Decimal runs have length at most \(i-1\) for all \(i\ge2\), already [kernel-verified](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L725). The new floor yields the same consequence in §6.

## 2. The denominator transfer

**Lean-supported paper proof.** The inputs are the [E1 analysis](w1-e1-decimal-effective-opus.md#27-how-small-can-n₀-be), [E1 review](r1-e1-decimal-effective-review-sol.md#the-shorter-lattice-proof), [E1 kernel replay](w3-lean-decimal-effective-sol.md), [E2 arithmetic](w1-e2-euler-lags-astra.md#1-b1-and-the-linear-replacement) and [E2 review](r1-e2-euler-lags-review-neon.md). The following deductions use the recurrences and finite lemmas directly. No eventual conclusion of either track is a premise of the other.

### 2.1 Arithmetic and coincidences

Let \((Q_0,Q_1)=(1,1),\ (E_0,E_1)=(1,3)\). Both satisfy \(V_{k+1}=(4k+2)V_k+V_{k-1}\) for \(k\ge1\). Set \(Q_{-1}=-1\). With \(R_k=Q_ke-E_k\), the [determinant](../../NormalityChecker/ClassicalDigitObstructions.lean#L36), [upper error](../../NormalityChecker/ClassicalDigitObstructions.lean#L193) and [lower error](../../NormalityChecker/Phase64DecimalEuler.lean#L1021) give
\[
 E_{k+1}Q_k-E_kQ_{k+1}=2(-1)^k,\quad
 1\le Q_{k+1}|R_k|<2,\quad (-1)^kR_k>0 .
\]
For the sign use \(Q_{k+1}R_k-Q_kR_{k+1}=2(-1)^k\) and \(Q_k|R_{k+1}|<2\). For \(k\ge1\), \(4k+2<Q_{k+1}/Q_k\le4k+3\). Multiplication gives the growth estimate in §1. Oddness and the determinant give coprimality. The [shift law](../../NormalityChecker/Phase64DecimalEuler.lean#L98) and initial blocks \(1,1,1\bmod3\), \(1,1,2,1,1\bmod5\) give \((Q_k,30)=1\).

Take \(P\) nearest to \(qe\). If \(P/q=E_t/Q_t,\ t\ge1\), then \(q=gQ_t,\ P=gE_t,\ t\le K\). In particular
\[
 C(q)=g^2 Q_t|R_t|\ge g^2/(4t+3). \tag{1}
\]
Any divisor \(d\mid q\) supported on \(2,3,5\) divides \(g\). Thus \(d^2>U(4K+3)\) excludes every coincidence when \(C(q)\le U\). This is the quadratic step. Dropping one factor of \(g\) would lose the desired interface.

### 2.2 Direct chord transfer

Use \(B=9\), or \(B=17\) with \(3\mid q\), and \(A_9=16,\ A_{17}=32\). Suppose \(J\ge4,\ Q_{J+1}\le q,\ 2^v\mid q,\ 2^v>A_B(K+1)\). Define, with \(m=4J+2,\ n=4J+6\),
\[
 g_J(U,x)=\frac{(U/x+2x/n)^2}{2m}+\frac{2x^2}{n},\qquad
 G_J(U)=\max\{g_J(U,1/4),g_J(U,4U)\}.
\]
Then
\[
 C(q)> B/2-G_J(B/2).
 \tag{2}
\]
For a specified \(1\le U<B/2\), the weaker requirement \(G_J(U)\le B/2-U\) suffices for \(C(q)>U\). These statements improve the use of \(16B^2/(J+1)\) in E2 whenever the new error is smaller.

Indeed on the small branch take the respective input \(B/2\) or \(U\) in (1), then in [`pade_lattice_half_integer_sharp`](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L87). It gives \(J+1\le k\le K\), nonzero same-parity integers \(a,h\), \(2q=aQ_k+hQ_{k-1}\) and
\[
 |q(qe-P)-(-1)^{k-1}ah/2|<G_{k-1}(U)\le G_J(U).
\]
The Lean index is \(k-1\). Each term decreases in that index. With \(z=x^2\) the profile is \(\alpha/z+\beta+\gamma z\), so the [chord lemma](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L50) puts the maximum at an endpoint. The product bound \(|ah|\ge B\) follows from §3.1 below. Taking absolute values proves both claims, including equality at the comparison boundary.

### 2.3 A signed estimate at the last index

**Paper proof.** This additional step uses the exact lattice identities before taking absolute values. It works for general denominators. Let \(k=K\ge2,\ U\ge1,\ M>2U\) and assume
\[
 (4k-2)(M-2U)\ge M^2. \tag{3}
\]
If \(C(q)\le U\) and coincidences are excluded, then at this **specified** index \(a>0,\ h\ne0,\ |ah|<M\). There is no \(Q_{J+1}\le q\) hypothesis.

Put \(s=(-1)^{k-1},\ u=q/Q_k,\ z=Q_{k-1}/Q_k,\ w=-sQ_kR_k,\ A=4k-2\) and define
\[
 a=-s(E_{k-1}q-Q_{k-1}P),\qquad h=s(E_kq-Q_kP).
\]
By the determinant \(2u=a+hz\), \(2P=aE_k+hE_{k-1}\), \(a\equiv h\bmod2\), and
\[
 s q(qe-P)=hu-wu^2,\qquad
 u\ge1/4,\quad 0<z<1/A,\quad 0<w<2/(A+4),\quad wu<1/2 .
\]
The last inequality uses \(4q<Q_{k+1}\). Both coefficients are nonzero by noncoincidence. Equation (3) implies \(A\ge8U\) by \((M-4U)^2\ge0\). Also \(|h|\le U/u+wu<4U+1/2\). If \(a\le-1\), then \(h=(2u-a)/z>3A/2\), impossible.

Suppose \(a|h|\ge M\).

* For \(h>0\), put \(t=hu\). Then \(t\ge M/2\) and \(C(q)=t-wu^2>t/2\), hence \(t<2U\). The function \(t-2t^2/(A+4)\) increases up to \(2U\). Since \(u\le t\),
  \[
  C(q)>t-2t^2/(A+4)\ge M/2-M^2/(2(A+4))>U .
  \]
* For \(h=-d<0\), \(du<C(q)\le U\) gives \(d<4U\). Now \(C(q)>ad/2-d^2/(2A)\). For \(d\le M\) this is strictly above \(M/2-M^2/(2A)\ge U\). For \(d>M\) use \(a\ge1\) and monotonicity of \(d/2-d^2/(2A)\) on \([0,4U]\) to obtain the same contradiction.

This proves the assertion. In particular under the linear cut and divisibility conditions of (2), for \(K\ge5\) with \(4K-2\ge 2B\), one may take \(U=B/2-B^2/(2(4K-2))\). It is at least 1, and (3) holds with equality. Thus
\[
 C(q)>B/2-\frac{B^2}{2(4K-2)}. \tag{4}
\]
The scale and sign are doing separate work. Merely tightening a valuation bound in (2) does not yield (4).

## 3. Sieves, effective thresholds and radix specialization

### 3.1 What the congruences prove

Write \(F=aQ_k+hQ_{k-1}=2q\). For (2), if \(|ah|<B\) then \(|h|\le16\) and \(Q_k>16Q_{k-1}\) at \(k\ge5\), so \(a>0\). In §2.3 positivity has already been proved. For each \(1\le a<M,\ 1\le |h|\le\lfloor(M-1)/a\rfloor\), both signs and both index parities, check necessary reachability of \(F\equiv0\) for each indicated modulus. By the shift law the parity-marked pair of consecutive residues has period \(2m\) modulo \(m\). Start at \((Q_0,Q_{-1})=(1,-1)\) and use the recurrence. The [Phase 64 small sweeps](../../NormalityChecker/Phase64DecimalEuler.lean#L529) suffice for the \(256\) rows. The verifier reproduces the following slightly stronger small sweeps.

| \(M\) | Moduli dividing \(2q\) | Total triples | Survivors | Nondiagonal survivors |
|---:|---|---:|---:|---|
| 4 | 8 or the pair 4, 3 | 20 | 2 | None |
| 7 | 8 | 56 | 4 | None |
| 9 | 16 or 256 | 80 | 6 | Seven |
| 16 | 16, 3 | 180 | 8 | Seven |
| 17 | 16, 3 or 256, 3 | 200 | 10 | Seven |
| 23 | 32, 3 | 296 | 12 | Seven and seventeen |

The diagonal rows are \(h=a\) at even \(k\) and \(h=-a\) at odd \(k\), \(a^2<M\). Seven denotes \((1,-7),(7,-1)\) and seventeen denotes \((1,17),(17,1)\), all at even \(k\). Separate reachability at each modulus is necessary only. In particular it cannot certify existence.

Here are the valuation bounds used to eliminate these rows. They follow from [GF-469 as unpacked in E2](w1-e2-euler-lags-astra.md#13-exact-2-parts-and-a-stronger-finite-theorem), the [two seven identities](../../NormalityChecker/ComplementaryRadixBounds.lean#L801), the [3-adic identities](../../NormalityChecker/ComplementaryRadixBounds.lean#L1473) and the [E2 §2.4 5-adic proof](w1-e2-euler-lags-astra.md#24-why-the-observed-5-adic-identities-hold).

* For even \(k\), the 2-part of \((Q_k+Q_{k-1})/2\) is \(2\cdot2^{v_2(k)}\). For odd \(k>1\), that of \((Q_k-Q_{k-1})/2\) is \(4\cdot2^{v_2((k-1)(k+1))}\le8(k+1)\), since one of the neighbors is exactly 2 modulo 4. The opposite half-core is odd. After the scalar \(a\) the bounds are \(8(k+1)\) for \(M=4\), \(16(k+1)\) for \(M=7,9,16\) and \(32(k+1)\) for \(M=17,23\).
* At \(p=3,5\) the respective diagonal valuations of \(q\) are \(v_p(a)+v_p(k)\) and \(v_p(a)+v_p(k^2-1)\). The odd prime power in the core divides a **single even integer** at most \(k+1\), since \(p\) cannot divide both neighbors. Thus twice the prime power is at most \(k+1\). This factor two uses the surviving parity.
* On the seven rows the 2-part of \(q\) is \(2\cdot2^{v_2(k\mp2)}\), the 5-part is \(5^{v_5(k\mp2)}\), with minus for the first row. Here \(k\ge3\) excludes the zero at 2. As \(k\mp2\) is even, \(2\cdot5^{v_5(q)}\le k+2\). In fact if \(v_2(q)\ge3\), then \(4\cdot5^{v_5(q)}\le k+2\), so \(2\cdot5^{v_5(q)}\le k+1\). When \(5\mid q\) one also has \(5\cdot2^{v_2(q)}\le2(k+2)\).

For completeness, the 5-adic input concerns unit ratios \(\rho_k=Q_k/Q_{k-1}\). For \(5\mid u,\ u>0\), the determinant \(X_t=Q_{t+u}Q_{t-1}-Q_tQ_{t+u-1}\) satisfies \(X_{t+1}=4uQ_{t+u}Q_t-X_t\). E2's finite-product seed gives \(X_0/(u(-1)^u)\equiv2\sum_{n=0}^4n!\equiv3\bmod5\). The normalized recurrence cycles through \(3,1,3,3,1\), all units. Thus within a residue class \(v_5(\rho_k-\rho_t)=v_5(k-t)\). The ratio residues at \(0,\ldots,4\) are \(4,1,2,3,1\). The exact ratios at \(0,\pm1,2,-2\) are \(-1,1,7,1/7\), respectively, by \(Q_{-t-1}=-Q_t\). These are the anchors for the stated identities. No second-root assumption at 3 for the seven rows enters.

For (2), \(K\ge5\) and \(2^v>16(K+1)\) imply \(2^v\ge128\), hence \(256\mid2q\). The two \(256\) rows and these 2-parts give \(|ah|\ge B\) by contradiction. This also works for (4). The strict constants 16 and 32 are sharp for general denominators in a floor tending to \(B/2\). At \(k=2^m-1\) for odd \(m\) tending to infinity, \(Q_k-Q_{k-1}\) and twice this number have \(K=k\), 2-parts \(16(k+1),32(k+1)\), and both are multiples of 3. The matched numerators \(E_k-E_{k-1}\) and its double give \(C\to2,8\) by the determinant and vanishing \(Q_kR_k\). See [E2 §1.3](w1-e2-euler-lags-astra.md#13-exact-2-parts-and-a-stronger-finite-theorem). These are general denominators. Sharpness on radix differences remains unproved.

### 3.2 Exact scale comparisons

A match of length \(j-c\) puts \(\{b^ie\},\{b^je\}\) in the same half-open interval of length \(b^{c-j}\). Subtracting the integer parts gives
\[
 \|qe\|<b^{c-j},\qquad C(q)<(1-b^{-r})b^c<b^c=U. \tag{5}
\]
We use \((b-1)b^{j-1}\le q<b^j\), \(v_p(q)=i v_p(b)\) for \(p\mid b\). In bases 4 and 10 every \(q\) is divisible by 3. In base 6 this holds precisely when \(i>0\). In base 2 it holds precisely for even lag.

**Finite certificate.** In the first three numeric columns take \(B=9\) for binary \(c=0,1,2\), otherwise \(B=17\), with the preceding divisibility conditions. They give the least \(J\ge4\) passing respectively \(16B^2/(J+1)\le B/2-U\), \(G_J(B/2)\le B/2-U\), \(G_J(U)\le B/2-U\). The third includes the first \(j\) with \((b-1)b^{j-1}\ge Q_{J+1}\). All three use the E2 start cut \(2^{i v_2(b)}>A_B(H+1)\). The last columns use the smaller product lists from §3.1 or the two extra decimal rows. For the fourth comparison take the least \(J\ge1\) with \(G_J(U)\le M/2-U\), again using \(Q_{J+1}\). For the last comparison take the least \(k\) in (3), then the least \(j\) with \(4(b-1)b^{j-1}\ge Q_k\).

| \(b,c\) | E2 \(J\) | Fixed chord \(J\) | Target chord \(J,j\) | \(M\) | Chord for \(M\), \(J,j\) | Signed \(k,j\) |
|---|---:|---:|---|---:|---|---|
| 2,0 | 370 | 45 | 4,16 | 4 | 7,30 | 3,6 |
| 2,1 | 518 | 64 | 12,57 | 7 | 20,105 | 5,14 |
| 2,2 | 2591 | 323 | 255,2192 | 9 | 255,2192 | 21,103 |
| 2,3 even lag | 9247 | 1155 | 1023,10812 | 17 | 1023,10812 | 73,492 |
| 4,0 | 616 | 76 | 4,8 | 4 | 7,15 | 3,3 |
| 4,1 | 1027 | 127 | 27,76 | 16 | 31,90 | 9,16 |
| 6,0 | 616 | 76 | 4,6 | 4 | 7,12 | 3,2 |
| 6,1 | 1849 | 230 | 114,330 | 16 | 143,431 | 17,30 |
| 10,0 | 616 | 76 | 4,5 | 4 | 7,9 | 3,2 |
| 10,1 | — | — | — | 23 | 532,1543 | 45,82 |

The entries are minima for the specified inequalities. The finite table fills every initial interval. In particular the decimal \(c=1\) numbers describe the reduction **to** the seventeen rows. They do not dispose of them.

### 3.3 Proof of the start tests

At the indicated signed scale take \(k=K\), the \(M\) in the table and \(U=b^c\). For the direct chord comparison for \(M\) use the returned \(k\le K\) and the same arithmetic. On that branch \(|ah|<M\) forces \(a>0\) from \(4k-2>M-1\), and \(4q\le 2(M-1)(Q_k+Q_{k-1})<Q_{k+1}\) at the listed chord indices, so \(k=K\) there too. For the two \(c=1\) rows at 6 and 10 impose \(i\ge4\) when using a small scale in isolation. For \(j>65536\) the tests imply it automatically.

* For bases 2 and 4 the indicated 2-parts contradict every remaining row. The start test implies \(2^{2i v_2(b)}>U(4K+3)\), so (1) excludes coincidence. All required small moduli divide \(2q\).
* For 6 and 10 with \(c=0\), use \(p=3,5\), respectively. The start test forces \(i>0\), so \(4,3\mid2q\). Only the unit diagonal remains. The parity factor two in §3.1 excludes it. In (1) use \(g\ge b^i\ge2p^i>K+1\) and \(K\ge3\).
* For 6 with \(c=1\), \(3\mid q\) allows \(M=16\). Also \(5\mid6^r-1\), so the mixed seven bound excludes both seven rows. The diagonal has \(v_3(a)\le1\), hence \(2\cdot3^{i-1}\le K+1\) would be necessary. For \(i\ge4\), \(2\cdot3^{i-1}\ge5\cdot2^{i-1}>K+2\). Also \(g\ge6^i>(2\cdot3^i/5)(K+2)\) excludes (1). Simply applying \(3^i>K+1\) to both seven rows would lack a justification.
* For 10 with \(c=1\), \(32,3\mid2q\) and \(K\ge45\). As \(g\ge10^i>K+1\), (1) is impossible since \((K+1)^2>10(4K+3)\). The diagonal scalars are at most 4. The diagonal and seven bounds at 5 leave exactly the two possible forms in §4.

For the simpler column, let \(N=65536\). In base order \(2,4,6,10\), directly \(H_b(N)=5091,9516,12007,15079\). Put \(d=12,6,5,4\), respectively. Then \(d(H_b(N)+3)<N\) and \(4H_b(N)+2\ge b^d\). Every further step of the recurrence increases \(Q\) by a factor greater than \(b^d\). For \(N+td\le j\le N+(t+1)d\) this gives \(H_b(j)\le H_b(N)+t+1\), so \(d(H_b(j)+2)<j\). Substitution gives the simple tests, including their non-strict boundaries. Apply §1.1 for all earlier \(j\).

## 4. The extra decimal row and its sparse exceptions

**Paper proof with a finite certificate.** Let \(F(k)=Q_k+17Q_{k-1}\) on signed indices. Reflection gives \(17Q_k+Q_{k-1}=-F(-k)\). For the first row, if \(10^d\equiv1\bmod m\) with \(m\) odd, a necessary condition on \((i,r)\bmod d\) is
\[
 2\cdot10^i(10^r-1)\bmod m\ \in\
 \{F(t)\bmod m:0\le t<2m,\ t\ {\rm even}\}.
 \tag{6}
\]
The second row amounts to applying the same test to \((i+r,-r)\). This uses only the recurrence and shift, with no assumption about which residues digits visit.

The verifier starts with the sole pair modulo 1. At a lift \(d_0\mid d\) it enumerates exactly \((d/d_0)^2\) lifts per surviving pair and deletes only failures of (6). It verifies the full residue period, and reports each modulus that deletes a pair. For \(d=6,30,120,360,2520,5040,55440,720720\) the successive survivor counts are \(7,13,9,8,4,4,4,4\). From 720720 it makes separate lifts by each of
\[
 4,3,5,7,17,19,23,29,31,37,41,43,47,53,59,61 .
\]
Each gives exactly \((0,1),(d/2,1),(1,-1),(1+d/2,-1)\) modulo \(d\). This set is invariant under \((i,r)\mapsto(i+r,-r)\). The choice of sign of \(r\) agrees modulo 720720 in every lift, and the least common multiple of the lifted periods is \(D\). This proves the two residue conditions. A second in-memory check replayed all 24 lifts with their 303 reported modulus entries in reverse order within each lift. It built \(Q_0,\ldots,Q_m\) modulo each odd \(m\), used the residues \((-1)^t(aQ_t+hQ_{t-1})\) for \(1\le t\le m\) to represent even indices by the shift law, and evaluated both orientations directly. It gave the same four final pairs. This was a self-check. The lag \(r=1\) is independently excluded by the E1 window theorem for \(i\ge2\). For \(j>N\) above the start test, the residue conditions force \(i\ge D/2\).

**Why this stops.** For every odd modulus coprime to 10 and a common exponent period, \((i,r)=(0,1)\) gives 18. At the signed anchor \(-1\), \(F(-1)=-18\), and shifting by the odd modulus gives an even index with value 18 modulo it. Analogously \(F(1)=18\) gives \(-18\) at an even index for the other sign. A finite combination of these odd-modulus image tests cannot eliminate all exponent classes. The Phase 64 Jacobi argument for \(9\cdot10^i\) uses its specific multiplier. Substituting \(10^r-1\) there would be unjustified.

**Exact adjustment at a given \(j>N\).** Compute the largest indices with \(Q_k\le 4\cdot9\cdot10^{j-1}\) and \(Q_k<4\cdot10^j\). They differ by at most one by the ratio bound. Thus only one even \(k\) can occur, if any. For \(5\mid q\), the first and second forms require \(k\equiv3,2\bmod5\), respectively, by the ratio residues above. For the applicable form put \(z=F(k)/2\) or \(z=-F(-k)/2\). Check whether \(10^j-z\) is exactly \(10^i\) with \(i_0(j)\le i<j\), then test the lag, residue and §5 conditions. If this leaves an \(i_*\), replace \(i_0(j)\) by \(i_*+1\) for an unconditional tail in \(i\). Otherwise keep it. All smaller starts above the original cutoff except \(i_*\) already pass. Equivalently one may first require \(i_*=v_2(z)=v_5(z)\). This is a finite formula in \(j\) without an unknown asymptotic threshold. It can give an empty tail for a particular \(j\).

**Spacing.** Orient each surviving index as \(x=k\) or \(x=-k\) to have \(F(x)=\pm2q\). Then \(x\equiv3\bmod5\), \(x\) is even, and \(2^{i+1}5^i\mid F(x)\). For two distinct such indices let \(m\) be the smaller start. The determinant of the adjacent pairs is divisible by \(2^{m+1}5^m\), by subtracting cross products with the \(17\)-terms cancelled. Its valuations are \(2+v_2(x-y)\) by [`pade_ratio_distance_two_even`](../../NormalityChecker/ComplementaryRadixBounds.lean#L773) and \(v_5(x-y)\) by §3.1. For signed indices translate both by a sufficiently large multiple of \(2^{m+1}5^m\) to make them positive and preserve divisibility by the shift law. Hence \(10^m/2\mid x-y\). A fixed signed index gives at most one pair since \(q\) determines \(i=v_{10}(q)\) (the exponent of the largest power of 10 dividing \(q\)) and then \(j\). At a given absolute index the two signs cannot both occur by the mod-5 condition.

For two possible absolute indices \(K_1<K_2\), \(2\cdot5^m>K_1+1\), so
\[
 K_1+K_2\ge10^m/2>2^{m-2}(K_1+1).
\]
Since \(m\ge D/2>10\), \(2^{m-2}-1\ge2^{m-3}>(2\cdot5^m)^{1/4}\). Thus \(K_2>K_1^{5/4}\). This gives at most \(O(\log\log X)\) such pairs for \(j\le X\), including both orientations, above the prescribed cutoff. This thinning does not settle whether any occur.

## 5. An explicit test inside the strip

**Paper proof.** This part works even at \(i=0\). Fix a row and \(j>N\). Begin with all starts failing the sharper uniform test. For decimal \(c=1\) also include the at most one additional start identified by the form and residue tests of §4. Choose the first \(t\) with \(Q_t\ge2b^j\). Retain a start only if
\[
 b^{j-c}\min\{z,Q_t-z\}<2Q_t,\qquad z=(qE_t)\bmod Q_t . \tag{7}
\]
This uses one Padé rational for all the starts. It suffices to enumerate the logarithmic strip and at most one extra index. The test is necessary because \(q|e-E_t/Q_t|<2b^j/Q_t^2\le b^{-j}/2\) and (5) holds for a match. Every retained start satisfies \(\|qe\|<3b^{c-j}\).

For any positive integer \(y<b^j\), \(C(y)\ge1/(4H+8)\). Indeed use \(k=K(y)\ge1\) and the determinant identity of §2.3, which still holds at \(k=1\). If \(h=0\) apply (1). Otherwise \(u\ge1/4,\ wu<1/2\) give \(C(y)>1/8\). Here \(4H+8<j\) by §3.3.

Suppose \(i_1<i_2\) both survive (7), and write \(q_t=b^j-b^{i_t}\) for \(t=1,2\). At most one index is outside the uniform strip, so \(i_1\le j/4\). Indeed all the simpler tests hold when \(i>j/4\), by \(2^{j/4}>60j\) for \(j\ge N\) (raise to the fourth power and induct).

* If \(i_2\le3j/4\), take \(y=q_1-q_2\). Then \(0<y<b^{3j/4}\) and \(\|ye\|<6b^{c-j}\).
* Otherwise put \(r_2=j-i_2<j/4\). Take \(y=b^{r_2}q_2-(b^{r_2}-1)q_1=b^{i_1}(b^{r_2}-1)\). Now \(0<y<b^{j/2}\) and \(\|ye\|<6b^{r_2+c-j}\).

Both cases imply \(C(y)<60\cdot2^{-j/4}<1/j\), a contradiction. This proves the single-candidate assertion. It does not assert that any retained candidate actually matches. In particular the small-start strip cannot simply be discarded after the finite scan.

### 5.1 Counting the candidates over all indices

There is also a restriction **between** different later indices. Consider only starts below the sharper uniform cutoff that survive (7), for one fixed row. Fix \(T\ge N\). All such pairs with \(T<j\le5T/4\) have the same lag if there are any.

Indeed take two pairs in the interval and put \(t=\min(j_1,j_2)\). Failure of the uniform cutoff implies failure of the simpler test, hence \(2^{i_\ell}<4j_\ell\le5t\). Thus \(x=\max(i_1,i_2)<t/32\), using \(2^{t/32}>5t\) for all integers \(t\ge N\). This follows by raising to power 32 and inducting, since \((1+1/t)^{32}<2\) there. Suppose after relabeling that \(r_2-r_1=\delta>0\). Then \(\delta\le t/4+x\). With \(q_\ell=b^{i_\ell}(b^{r_\ell}-1)\), the integer
\[
 y=b^{x-i_2}q_2-b^{x-i_1+\delta}q_1=b^x(b^\delta-1)
\]
is positive and less than \(b^t\). Both rational tests imply
\[
 C(y)<6b^{2x+2\delta+c-t}\le60\cdot2^{-3t/8}<1/t ,
\]
contrary to the lower bound at \(t\). This rules out distinct lags in the interval.

Cover \(N<j\le X\) by at most \(1+\lfloor\log_{5/4}(X/N)\rfloor\) consecutive geometric intervals for \(X\ge N\). In each, a fixed lag determines \(j=i+r\) from \(i\), with at most \(1+\lfloor\log_2(4X)\rfloor\) choices for \(i\). This bounds the strip count by the product of these two explicit factors. Add §1.1 and, for decimal \(c=1\), the \(O(\log\log X)\) exceptional pairs from §4. The bounds in §1 follow without assuming the absence of any remaining match.

## 6. Reverse transfer to the decimal floor

The [growth theorem](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L293) gives both \(129(4k+3)<2^n\) and \(8k^2<2^{n-8}\) whenever \(n\ge64,\ Q_k\le36\cdot10^n,\ k>0\). This already handles the Phase 64 noncoincidence and hand bounds. **Failed branch.** Substituting a better valuation estimate for those steps leaves the chord error and the requirement \(Q_{J+1}\le9\cdot10^n\) unchanged. Also, the \(B=17\) estimate by itself cannot prove either decimal floor.

| \(U\) | Least chord \(J\) | First \(n\) using \((4J+3)^{J+1}\) | First \(n\) using \(Q_{J+1}\) | Least signed \(k\) | First \(n\) using \(Q_k\le36\cdot10^n\) |
|---|---:|---:|---:|---:|---:|
| 81 | 1104 | 4028 | 3548 | 175 | 421 |
| \(418/5\) | 1244 | 4602 | 4062 | 185 | 449 |

At \(J-1,J\), the margins \(257/2-U-G_J(U)\), evaluated at the respective indices, are
\[
 (-15145101377/689245181888,\ 1613642175/76791060544)
\]
and
\[
 (-1846328257/68287051200,\ 223233915887/24711114574400).
\]
The original choice \(J=10000\) needs \(n=41682\) with the exact recurrence, against the brief's 50005. These comparisons are all integer or rational calculations.

**New signed proof.** Put \(q=9\cdot10^n\), \(k=K(q)\). Noncoincidence follows at once from (1) and the growth theorem. Section 2.3 with \(M=257\) gives \(a>0,\ 0<a|h|\le256\) if \(C(q)\le U\) at the tabulated signed scales. At \(k\ge260\) this directly contradicts [`coordinates`](../../NormalityChecker/Phase64DecimalEuler.lean#L1145). Keeping that lower-index hypothesis unchanged gives a fallback \(n\ge670\).

For \(175\le k<260\) one must justify the earlier cutoff. In `coordinates` the bound \(k\ge260\) is used for [`positiveCoord`](../../NormalityChecker/Phase64DecimalEuler.lean#L1117) and to discharge \(k\ge3\). Positivity has already been proved, and even \(4k-2>256\) suffices by the recurrence. To spell out the remaining contradiction, use [`checked`](../../NormalityChecker/Phase64DecimalEuler.lean#L574) at \(B=257\) with the natural first coefficient, both signs of the nonzero second, and the product bound. A `hand` row would give \(2^{n-8}\le8k^2\) by [`handBound`](../../NormalityChecker/Phase64DecimalEuler.lean#L984). The actual equality \(F=18\cdot10^n\) gives the required hits at 8, 256, 25 and 27 by [`decimalMods`](../../NormalityChecker/Phase64DecimalEuler.lean#L642) and `hit`. The only remaining alternatives in `row` are excluded by [`noException`](../../NormalityChecker/Phase64DecimalEuler.lean#L1131) at \(k\ge3,\ n\ge8\) and `reject_sound` exactly as in the [final branch](../../NormalityChecker/Phase64DecimalEuler.lean#L1190). Thus no new Jacobi hypothesis is assumed, and no use of the stronger public index premise at \(k<260\) is made.

For \(0\le n<421\) and \(0\le n<449\) respectively, the verifier encloses \(qe\) on one side of an integer in its nearest-integer cell and checks both bounds on \(q|qe-P|\). The only failures of the strict floors are \(0,1\) in both lists. This proves the all-index floor stated in §1. A constant block of \(n\) digits after shift \(n\) gives \(C(9\cdot10^n)\le81\), since \(9\{10^ne\}-d=10^{-n}(9\{10^{2n}e\}-d)\) for its digit \(d\). Hence the change theorem also follows.

## 7. Wave III Lean blueprint

Proposed statements for `NormalityChecker/Phase65EulerVariableLags.lean`. These signatures are a blueprint. No new Lean file, elaboration, build or kernel check is claimed. The first theorem retains the original finite interface. The sharper ones take an upper index bound as input so the caller can supply \(K\) or \(H_b(j)\). The use of `import all` is deliberate for private helpers.

~~~lean
module
public import NormalityChecker.Phase65DecimalEulerEffective
import all NormalityChecker.Phase65DecimalEulerEffective
import all NormalityChecker.Phase64DecimalEuler
import all NormalityChecker.ComplementaryRadixBounds
import all NormalityChecker.ClassicalDigitObstructions
import all NormalityChecker.GlobalArithmeticBounds
import all NormalityChecker.Phase63DoublingWindowDiscrepancy

@[expose] public section
namespace NormalityChecker.Phase65EulerVariableLags
open GlobalArithmeticBounds ClassicalDigitObstructions ComplementaryRadixBounds
open SimpleNormalityKernel Phase64DecimalEuler Phase65DecimalEulerEffective
open Phase63DoublingWindowDiscrepancy (distInt_le_integer)

local notation "D" => padeDenominator
local notation "E" => padeNumerator

def cap (B : ℕ) : ℕ := if B = 9 then 16 else 32
def indexBound (q H : ℕ) : Prop := ∀ k : ℕ, 0 < k → D k ≤ 4*q → k ≤ H
noncomputable def cost (q : ℕ) : ℝ :=
  (q : ℝ) * distInt ((q : ℝ) * Real.exp 1)
noncomputable def chord (U : ℝ) (J : ℕ) : ℝ :=
  max (latticeProfile U J (1/4)) (latticeProfile U J (4*U))

theorem euler_general_floor {B q H v J : ℕ}
    (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ q)
    (hq : 7 ≤ q) (hH : 4*q ≤ 2^(H-1)) (hd : 2^v ∣ q)
    (hv : 8 ≤ v) (hn : 129*(4*H+3) < 2^v) (hs : 8*H^2 < 2^(v-8))
    (hJ : 260 ≤ J) (hD : D (J+1) ≤ q) :
    (B : ℝ)/2 - 64*(129 : ℝ)^2/((J : ℝ)+1) ≤ cost q

theorem coincidence_sq {q v t : ℕ} {p : ℤ}
    (hq : 0 < q) (ht : 0 < t) (hd : 2^v ∣ q)
    (he : (E t : ℤ)*q - (D t : ℤ)*p = 0) :
    D t ≤ q ∧ (2 : ℝ)^(2*v) ≤
      (4*(t : ℝ)+3) * ((q : ℝ) * |(q : ℝ)*Real.exp 1 - p|)

theorem evenDen_linear {t : ℕ} (ht : 0 < t) :
    2 ^ multiplicity 2 (eulerEvenDenominator t) ≤ 8*(t+2)

theorem coordinates_linear {B k q v : ℕ} {a h : ℤ}
    (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ q)
    (hk : 5 ≤ k) (hq : 0 < q) (hd : 2^v ∣ q)
    (hg : cap B * (k+1) < 2^v) (ha : a ≠ 0) (hh : h ≠ 0)
    (he : a * (D k : ℤ) + h * (D (k-1) : ℤ) = 2*(q : ℤ)) :
    (B : ℤ) ≤ |a*h|

theorem euler_general_floor_linear {B q H v J : ℕ}
    (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ q)
    (hq : 7 ≤ q) (hH : indexBound q H) (hd : 2^v ∣ q)
    (hg : cap B * (H+1) < 2^v) (hJ : 4 ≤ J) (hD : D (J+1) ≤ q) :
    (B : ℝ)/2 - 16*(B : ℝ)^2/((J : ℝ)+1) < cost q

theorem euler_general_chord {B q H v J : ℕ} {U : ℝ}
    (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ q)
    (hq : 7 ≤ q) (hH : indexBound q H) (hd : 2^v ∣ q)
    (hg : cap B * (H+1) < 2^v) (hJ : 4 ≤ J) (hD : D (J+1) ≤ q)
    (hu : 1 ≤ U) (hgap : chord U J ≤ (B : ℝ)/2 - U) :
    U < cost q

theorem euler_signed_floor {B q k v : ℕ} {U : ℝ}
    (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ q)
    (hq : 0 < q) (hk : 5 ≤ k) (hlo : D k ≤ 4*q) (hhi : 4*q < D (k+1))
    (hd : 2^v ∣ q) (hg : cap B * (k+1) < 2^v)
    (hu : 1 ≤ U) (hgap : (B : ℝ)^2 ≤ (4*(k : ℝ)-2)*((B : ℝ)-2*U)) :
    U < cost q

theorem wordAt_dist {b i j L : ℕ} {x : ℝ} (hb : 2 ≤ b) (hij : i < j)
    (he : wordAt b L x i = wordAt b L x j) :
    (b : ℝ)^L * distInt (((b^j-b^i : ℕ) : ℝ)*x) < 1

theorem euler_variable_lag_of_floor {b i j c : ℕ}
    (hb : 2 ≤ b) (hij : i < j) (hc : c ≤ j)
    (hf : (b : ℝ)^c ≤ cost (b^j-b^i)) :
    wordAt b (j-c) (Real.exp 1) i ≠ wordAt b (j-c) (Real.exp 1) j

theorem euler_variable_lag {b i j c B H w J : ℕ}
    (hb : 2 ≤ b) (hij : i < j) (hc : c < j) (hw : 2^w ∣ b)
    (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ b^j-b^i)
    (hH : ∀ k : ℕ, 0 < k → D k < 4*b^j → k ≤ H)
    (hg : cap B * (H+1) < 2^(i*w))
    (hJ : 4 ≤ J) (hD : D (J+1) ≤ (b-1)*b^(j-1))
    (hgap : chord ((b : ℝ)^c) J ≤ (B : ℝ)/2 - (b : ℝ)^c) :
    wordAt b (j-c) (Real.exp 1) i ≠ wordAt b (j-c) (Real.exp 1) j
~~~

Implementation order and [review corrections m2 and m3](r1-e2-euler-lags-review-neon.md#5-wave-iii-lean-4-blueprint-audit-5) follow.

1. For `euler_general_floor` obtain `indexBound` from `pade_lower_bound (k-1)` after proving \(H>0\). Reuse `noCoincidence` only here, with \(U=129\). In `coordinates` set `h₁₀ := by intro h; omega` for the implication. Use `form` and `padePrevious_step` at the returned index plus one. Restrict the Phase 63 open as shown to avoid the private `hits` collision.
2. Prove `coincidence_sq` from \(Q_t\mid2q\), oddness, \(q=gQ_t,\ P=gE_t,\ 2^v\mid g\), `lowerError` and the ratio bound. Keep \(g^2\) throughout. At the linear cut the discarded factor in the old noncoincidence proof can be decisive.
3. Prove `evenDen_linear` by the neighboring-factor split in §3.1. In `coordinates_linear` take \(2^{v+1}\mid F\), use `checked` and `hit`, and bound the actual scalar 2-part before cancelling 2. The old `strip` loses eight bits. For the linear floor take \(U=B/2\) in `pade_general_half_integer`. For the chord use the E1 sharp lemma with `latticeProfile_antitone`. For the signed version define the two coefficients at the given \(k\) directly, then use §2.3 and `coordinates_linear`.
4. Use the [word definition](../../NormalityChecker/SimpleNormalityKernel.lean#L65), `shift_bounds` and `Nat.floor_eq_iff`. The witness for [`distInt_le_integer`](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean#L225) is the difference of the two original integer parts. Justify `Nat.cast_sub` by monotonicity. With \(L=j-c\), multiply by \(q\), use \(q<b^j\) and \(j-c+c=j\). Factor \(q=b^i(b^{j-i}-1)\) for `hd`. The last theorem targets the direct chord row. The signed, odd-prime and larger finite sieve refinements need their respective additional lemmas.

## 8. Evidence and replay

| Evidence label | Scope |
|---|---|
| **Kernel-verified** | The cited pre-existing Lean declarations, including the E1 theorem at 4602 and all-index change theorem. The local E1 Lean file has the [recorded Hail hash](w3-lean-decimal-effective-sol.md#verified-source-and-environment) `edb2eddf75ab579f4ec29a26010c030ef28064fcd6562c0a6053bb34966c148e`. |
| **Lean-supported paper proof** | Direct chord transfer, linear coordinate specialization, use of the Phase 64 decimal sieve at the relaxed index. |
| **Paper proof** | Signed reduction, mixed prime bounds, sparse-residue and spacing arguments, rational candidate isolation and all-index deductions using the finite claims below. Self-review only. |
| **Finite certificate** | Integer scale and chord comparisons, modular tables, literal digits, initial decimal floors and bounded identity checks. |
| **Conditional** | No conditional research claim is used to discharge a second one. |
| **External input** | No external Diophantine theorem or catalogue record is needed. |
| **Open** | Eliminating all remaining strip candidates, excluding the two decimal forms for unrestricted lags, or inferring normality or any digit frequencies. |

**Finite assertion tested.** The [verifier](../../scripts/phase65_w2_ex_e1e2_astra.py) reconstructs both recurrences, the threshold comparisons and predecessors, modular periods and lifts. It checks the determinant through 511 (using \(E_kQ_{k-1}-E_{k-1}Q_k\)), valuations through 512 from 3, sign and inversion at three scales per \(2\le k<260\), and the two spacing identities on applicable even pairs through 512. The signed-proof inequalities themselves are proved in §2.3. Testing selected denominators alone could not prove them. The first version of the predecessor check wrongly tested \(J=0\) even when 1 was the minimum allowed positive index. A standalone mod-3 sweep also admitted opposite-parity coefficients. The current guard respects \(J\ge1\), and the sweep uses both 4 and 3, since \(2\mid q\) there.

For \(A_m=\sum_{\ell=0}^m m!/\ell!\) the Taylor tail gives \(A_m<m!e<A_m+1\) for \(m\ge2\) by the geometric majorant \(1/m\). Use \(m=1500\) for the decimal floor checks with exact sign and nearest cell, and \(m=34000\) for 131080 digits per base. The scaled integer floors of both endpoints must agree. Every pair through \(j=27\) is compared directly. For later pairs, agreement of the first 24 digits is necessary because \(j-c>24\). Exact byte-string buckets retain all such pairs, and direct comparisons find a mismatch before truncation for each retained pair. There are 2,147,516,416 pairs per base, of which 501 in binary and 378 in each other base require direct longest-prefix comparisons. The independent \(m=200\) floor-word calculation covers every pair through 64. The verifier also compares binary digit pairs with the first 65540 quaternary digits. No sampling, random seed or external data is used.

**Windows replay.** Windows 11 AMD64, CPython 3.13.13, working directory the repository root at the base revision above with untracked Phase 65 work. The permitted outputs are this note and the verifier, so the receipt is inline. The two concurrent subprocesses captured raw streams in memory. Both completed with exit 0 and zero stderr bytes in 9813 and 9315 ms respectively. The source was byte-identical before and after. Independent AST inspection found zero floating-point or complex literals or constructor calls, zero `ast.Div` and zero `ast.Assert`. The embedded guard rejects 11 source fixtures plus explicit failure, insufficient-precision, wrong-length and negative-gap fixtures under both modes.

~~~powershell
python -I -B scripts/phase65_w2_ex_e1e2_astra.py
python -I -B -O scripts/phase65_w2_ex_e1e2_astra.py
~~~

| Object | SHA-256 |
|---|---|
| Verifier, 16809 bytes | `4772f2421577621df2fed0a6403b6c8b0ac8d3dd535552b9a20a0a48a621d695` |
| Both byte-identical raw stdout streams, 4573 ASCII bytes, 71 LF, zero CR | `374aeefdab6b1be34d8aea11b7580c3bfdf763799a9164e743de907e485e139c` |
| Empty stderr | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Note normalized as below | `50fb4fca247f5fd98ded9579c00477345bdb9a549eb26bf42e519eb750bfc6f3` |

For the note's normalized hash replace the 64 hex digits of its own digest cell by 64 ASCII zeros, with all other UTF-8 bytes unchanged. The final handoff reports the raw digest. Both files use LF and no BOM. No benchmark status, registry entry or Lean statement changed. Cross-model review is internal review and is not independent human peer review.
