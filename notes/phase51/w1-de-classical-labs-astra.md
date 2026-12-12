# Phase 51 · Classical constants and growing Stoneham gaps

## Results and scope

**Paper proof (no named external theorems; uses only elementary Weyl equidistribution, Fejér kernels, and 3-adic Strassmann isolation; revised after [`R1-DEC1-Sonnet`](r1-dec1-labs-log2-review-sonnet.md)).** Put \(q_k=5^k\), let \(s_k\) be the least integer with \(6^{s_k}\ge q_k3^{q_k}\), and put \(M_k=\lfloor\log_3 k\rfloor\). Read the base-six expansion of \(\alpha_{3,5}=\sum_{i\ge1}(5^i3^{5^i})^{-1}\) at shifts \(n\), with digit \(\lfloor6\{6^nx\}\rfloor\). For **every fixed word** \(w\) of length \(\ell\), its overlapping count in the **last \(M_k\) digits of the actual pre-clearing gap** \([s_k,q_k)\), divided by \(M_k\), tends to \(6^{-\ell}\) **in natural density over the level index \(k\)**. For each fixed tolerance the fraction of exceptional levels through \(K\) tends to zero. The conclusion holds simultaneously for any finite list of words. On a set of density one all six single-digit counts in the actual gap exceed \(M_k/12\). For every fixed multiplicity \(n\) there exist \(M\) and \(k_0(M)\) such that every window of \(2\cdot3^M\) consecutive levels starting at \(k\ge k_0(M)\) contains a level in which every single digit occurs at least \(n\) times in the last \(M\) gap positions. The corresponding theorem for \(\alpha_{2,3}\) in base six uses \(M_k=\lfloor\log_2 k\rfloor\). No benchmark status change follows.

**Paper proof with a finite polynomial certificate.** The only powers of two among Euler's regular convergent denominators for \(e\) are \(1,4,32\). For every \(N\ge1\) except \(N=5\), both binary digits occur at positions \(N+1,\ldots,2N+1\). At \(N=5\) the six positions are equal. Moreover \(\min_{N\ge1}2^N\lVert2^Ne\rVert=32(87-32e)\), attained only at \(N=5\). The proof evaluates the exact 2-adic valuation of every even denominator interleaved between the diagonal Padé denominators.

**Paper proof.** A positive central-binomial series for \(\pi^2\) paired with the additive BBP chain for \(\pi\) removes the rational translation ambiguity and gives a terminating integer-square interval test. For the theta benchmark the proportion of prefix positions starting a zero word of length \(\lfloor\lambda\sqrt N\rfloor\) tends to \((1-\lambda/2)_+^2\) for every fixed \(\lambda>0\).

The base revision is e1c35de9375dceb15171bb92bacfbbf40539c2d4. The [Phase 49 dictionary and two-gap obstruction](../phase49/w1-d-stoneham-twogap-neon.md), [Phase 50 Padé reduction](../phase50/w1-d-e-factorial-pade-opus.md), [Phase 50 BBP gauge](../phase50/w1-c-pi-numerators-sonnet.md), and [BA-224, BA-228 and BA-229](../../docs/atlas/barriers.toml) give the comparison points.

## 1. Actual Stoneham digits and the averaging variable

Write \(P_k=A_k/(q_k3^{q_k})\) for the first \(k\) summands and \(g_k=q_k-s_k\). Then \(g_k/q_k\to\log_6 2\). The complementary constant \(\log_6 3\) describes \(s_k/q_k\). For \(m\le g_k\), let \(X_{k,m}\) be the least residue of \(\lfloor6^{q_k}x\rfloor\) modulo \(6^m\). Its padded digits are the shifts \(q_k-m,\ldots,q_k-1\). Discard finitely many initial levels when their gaps are too short.

The numerator recurrence is \(A_1=1,\ A_{k+1}=1+5\,3^{4q_k}A_k\). Euler's congruence \(3^{4q_k}\equiv1\bmod 5q_k\) follows by multiplying all unit residues by 3 and canceling their product. The recurrence then gives \(4A_k\equiv-1\bmod q_k\) by induction. The scaled positive omitted tail is less than \(2\,6^{q_k}/(5q_k3^{5q_k})<1/q_k\) by geometric comparison. Truncation gives the true endpoint floor. Set \(\rho_k=[-2^{q_k-2}]_{q_k}\), where brackets take the least nonnegative residue. This is the remainder of \(2^{q_k}A_k\) modulo \(q_k\). The congruence \(2^{4q_k}\equiv1\bmod 5q_k\) gives \(\rho_{k+1}=\rho_k+a_kq_k\) with \(0\le a_k\le4\). Since \(g_k<4q_k/5\) (already \(6^{q_k/5}<3^{q_k}\)), the numerator recurrence gives \(2^{q_k}A_k\equiv2^{q_k}\bmod 6^{g_k}\), including \(A_1=1\). Subtract the two endpoint congruences \(q_kX_{k,m}+\rho_k\equiv2^{q_k}\bmod6^m\) at consecutive levels. At every common depth,
\[
  5X_{k+1,m}\equiv X_{k,m}-a_k+C_{m,k}\pmod{6^m},
  \qquad C_{m,k}=[(2^{5q_k}-2^{q_k})/q_k]_{6^m}.
\]
Division in this residue means multiplication by a unit inverse.

For a width \(W\) at offset \(r\), put \(m=r+W\), \(v_k=\lfloor X_{k,m}/6^r\rfloor\), \(u_k=X_{k,m}\bmod6^r\), \(c_k=\lfloor C_{m,k}/6^r\rfloor\). The slice identity is
\[
  5v_{k+1}\equiv v_k+c_k+\kappa_k\pmod{6^W},\qquad
  \kappa_k=(u_k-5u_{k+1}-a_k+(C_{m,k}\bmod6^r))/6^r.
\]
The numerator is divisible by \(6^r\), strictly greater than \(-5\cdot6^r\) and strictly less than \(2\cdot6^r\). The six possibilities \(-4,\ldots,1\) include \(r=0\). Allow these carries to be chosen adversarially at every step.

### 1.1 Joint distribution of consecutive forcing slices (Paper proof)

Fix \(L\ge1\). Over any full block of \(T_m=2\cdot3^{m-1}\) levels with \(5^k\ge m\), the vector
\[
 (C_{m,k},C_{m,k+1},\ldots,C_{m,k+L-1})/6^m
\]
converges in distribution to uniform volume on the real unit cube of dimension \(L\) as \(m\to\infty\). In particular the top \(W\) digits of its coordinates have the limiting law of independent uniform residues modulo \(6^W\) for **fixed** \(W,L\). *(In fact \(F_0'(z)\equiv 0\pmod 9\) on units, so \(k\mapsto C_{m,k}\) has minimal period \(2\cdot 3^{m-3}\) for \(m\ge 3\), which divides \(T_m\).)*

The values \(x=5^k\bmod 3^m\) traverse all units once in \(T_m\) steps. Indeed \(5\equiv-1\bmod3\), \(v_3(25-1)=1\), and cubing \(1+3^ju\) with \(3\nmid u,\ j\ge1\) increases the valuation of its difference from 1 by one; powers coprime to 3 preserve that valuation. Put \(U=-2=1-3\). For odd exponents \(e\), \(2^e=-U^e\). For \(0\le i<L\) introduce
\[
 F_i(x)=\frac{U^{5^ix}-U^{5^{i+1}x}}{5^ix}.
\]
These functions agree modulo \(3^m\) with the consecutive forcing residues at \(x=5^k\). The forcing vanishes modulo \(2^m\), so its normalized real coordinate is **exactly** \([2^{-m}F_i(x)]_{3^m}/3^m\). The factor \(2^{-m}\) is a varying 3-adic unit.

Here \(U^z=\exp(\lambda z)\), \(\lambda=\sum_{n\ge1}(-1)^{n+1}(-3)^n/n\), has \(v_3(\lambda)=1\). All terms of the logarithm after the first are divisible by 9. The exponential and logarithm are inverse here by the formal series identities (differentiate and check the constant terms). Substitution converges since \(v_3(n!)\le n/2\). The series for \(F_i\) after canceling \(x\) has integral coefficients tending to zero 3-adically, as does its derivative. Translation about any \(z\in\mathbb Z_3\) by the binomial formula retains these properties. In particular input modulo \(3^m\) suffices and \(F(z+t)=F(z)+tF'(z)\bmod t^2\) for integral linear combinations and nonzero \(t\in3\mathbb Z_3\).

For any nonzero integer frequency vector \(h\), put \(F=\sum h_i F_i\). Its derivative is not identically zero. Otherwise \(xF(x)\) is linear as a formal series. It is a linear combination of \(\exp(\lambda5^j x)\), \(0\le j\le L\), with at least one nonzero coefficient (take the first index with \(h_i\ne0\)). Comparing powers \(2,\ldots,L+2\) gives a Vandermonde matrix in the distinct \(5^j\), times invertible row and column factors in \(\mathbb Q_3\). It forces all coefficients to vanish.

The zeros of \(F'\) in \(\mathbb Z_3\) are finite. At a zero its translated series has a first nonzero term, since translating back recovers the original nonzero series. On a sufficiently small punctured ball that term strictly dominates the higher ones by integrality of the coefficients. Infinite zeros would have an accumulation point by successive selection of a common residue modulo \(3,9,\ldots\), contradicting isolation and continuity. Thus the fraction of unit residues where \(3^b\mid F'(x)\) tends to zero as \(b\to\infty\). Cover the finitely many zeros by arbitrarily small residue balls. On their complement the valuations are bounded by the same successive-residue argument.

For the complete character average set \(b=\lfloor m/2\rfloor,\ j=m-b\). Group unit inputs as \(x=z+3^jt,\ 0\le t<3^b\). The quadratic remainder vanishes modulo \(3^m\); the inner character sum is a geometric progression with ratio \(\exp(2\pi i[2^{-m}F'(z)]_{3^b}/3^b)\). Its average is zero unless \(3^b\mid F'(z)\), since \(2^{-m}\) is a unit. The exceptional fraction tends to zero. Every nonconstant Fourier character therefore has average tending to zero.

To recover boxes, squeeze their indicators between continuous periodic functions tapering in strips of arbitrarily small volume at the boundaries. Convolve these functions with products of \(n^{-1}|1+e^{2\pi it}+\cdots+e^{2\pi i(n-1)t}|^2\). Each kernel has integral one and its integral outside any fixed neighborhood of zero tends to zero by the geometric sum formula. The resulting trigonometric polynomials approximate the continuous functions uniformly. This proves the box limits including half-open digit cells.

### 1.2 From forcing to the digits of one row (Paper proof)

Fix a word \(w\), its length \(\ell\), and a tolerance \(\epsilon>0\). Call a width-\(W\) word bad if its internal overlapping count divided by \(W\) differs from \(6^{-\ell}\) by more than \(\epsilon\). For a uniform word the bad probability \(p_W\to0\). The expected count is \((W-\ell+1)6^{-\ell}\); only overlapping positions can have nonzero covariance, so the variance is at most \(2\ell W\).

For \(L\) edges and \(L+1\) rows, prescribe a carry at each edge. Each row tuple uniquely specifies its forcing tuple modulo \(6^W\). Under uniform forcing the probability that **some** allowed path has at least \(a\) bad rows is bounded by
\[
  6^W\,6^L\,\binom{L+1}{a}\,p_W^a.                 \tag{1}
\]
Mark \(a\) row indices, allow all \(6^L\) carry sequences, count at most \((6^W)^{L+1}p_W^a\) row tuples per choice and divide by \((6^W)^L\). This uses no independence of the true digits, 5-adic remainder or carries.

Given \(0<\eta<1\), take \(W\) arbitrarily large with \(12p_W^\eta<1\), then \(L\) large enough to make (1) less than \(\eta\) for \(a=\lceil\eta(L+1)\rceil\). By §1.1, there exists \(m_0=m_0(W,L,\eta)\) such that for every top depth \(m=r+W\ge m_0\) the fraction of starts permitting such a path in a full period \(T_m\) is \(<2\eta\) (uniformly in \(m\ge m_0\), because the bad-path event is a fixed finite union of digit boxes). At every other start the actual fraction of bad rows is less than \(\eta\). Thus the average bad-row fraction is at most \(3\eta\). Simply increasing the GF-459 period would leave this implication missing.

In each epoch \(3^M\le k<3^{M+1}\), divide the last \(M\) positions into disjoint width-\(W\) slices from the right. For all large \(M\) these fit inside the genuine gaps, including the next \(L\) rows. For each top depth \(m\le M\), the epoch length \(2\cdot3^M\) is a multiple of \(T_m\). Averaging \(L+1\) consecutive rows in place of a single row changes the epoch mean by at most \(2L/(2\cdot3^M)\), since only endpoint rows are exchanged and the indicator is bounded by one. Compute these extra rows at the same depth. The finitely many small top depths \(m<m_0(W,L,\eta)\) excluded by §1.1 and the leftover \(<W\) digits occupy a vanishing fraction \(O_{W,L,\eta}(1/M)\) of the suffix.

Since each good slice contributes error at most \(\epsilon\) and each bad slice contributes at most \(1+6^{-\ell}\le 2\) to \(|\text{count}/W - 6^{-\ell}|\), the epoch mean absolute difference between the normalized full-suffix count and \(6^{-\ell}\) is at most \(\epsilon+3\eta(1+6^{-\ell})+(\ell-1)/W+O_{W,L,\eta}(1/M)+L/3^M\). The boundary term bounds starts crossing slice edges. Choose \(\epsilon,\eta\) small and \(W\) large, then fix \(L\) and \(m_0(W,L,\eta)\), then let \(M\to\infty\). Markov's inequality gives a vanishing exceptional fraction per epoch. For a prefix ending within an epoch, its exceptional count there is at most that in the full epoch, whose length is at most twice the prefix endpoint. Summing the preceding geometric epoch lengths gives natural density zero. Finite intersections follow by the union bound.

For an explicit selection rule take the least \(k\in[3^M,3^{M+1})\) where every digit occurs at least \(M/12\) times in its terminal \(M\) positions, skipping empty epochs. All sufficiently large epochs succeed and the dictionary decides the tests by integers. For bounded waiting at **fixed** multiplicity \(n\), freeze a sufficiently large \(M\) instead and take \(k_0(M)\) large enough that all gaps at levels \(k\ge k_0(M)\) cover the terminal \(M\) positions (including the \(L\)-step lookahead). On any interval of length \(2\cdot3^M\) starting at \(k\ge k_0(M)\), the period averages and endpoint loss hold identically, independently of the starting phase. Choose mean errors sufficiently small for the six single digits and take a union bound to get one common good level in every such interval. The waiting bound \(2\cdot 3^M\) may depend on multiplicity. The proof applies to any finite list of words. A positive lower bound for the limsup of the counts divided by \(g_k\), or frequency control across a full gap, remains **Open**.

## 2. A second Stoneham constant (Paper proof)

For \(\alpha_{2,3}=\sum_{i\ge1}(3^i2^{3^i})^{-1}\) in base six put \(q=3^k,\ s=\lceil\log_6(q2^q)\rceil,\ g=q-s\). At \(q\) the truncated series scales to the integer \(3^{q-k}A_k\); the remaining positive tail is \(<2(6/8)^q/(3q)<1\). The numerator recurrence is \(A_{k+1}=1+3\,2^{2q}A_k\). Since \(6^{q/3}<2^q\), \(g<2q/3\); also \(s\ge k\) since \(6^k\le3^k2^q\). Thus for \(1\le m\le g\) the true suffix is zero modulo \(3^m\) and is \(3^{q-k}\bmod2^m\), including \(A_1=1\). Its normalized location is
\[
 X_{k,m}/6^m=[3^{3^k-k-m}]_{2^m}/2^m.
\]
Hence \(X_{k+1,m}\equiv3^{2q-1}X_{k,m}\bmod6^m\) at common depths. Termination of the scaled rational prefix eliminates the unknown remainder here.

For \(m\ge3\), \(k\mapsto3^k-k\) permutes residues modulo \(2^{m-2}\). An odd input difference gives an odd output difference. For an even difference \(h>0\), \(v_2(3^h-1)=2+v_2(h)\), by \(3^2-1=8\) and repeated squaring (odd powers preserve the valuation). Subtraction of \(h\) preserves its exact valuation. The same calculation gives order \(2^{m-2}\) for 3 modulo \(2^m\). Its subgroup consists of precisely the residues \(1,3\bmod8\), by cardinality and reduction modulo 8. Thus the exact real grid in a period samples both progressions uniformly. Its fixed-width top digits tend to uniform by interval counting. The width-\(W\) bad fraction tends to \(p_W\) as the top depth tends to infinity. Sum over slices as in §1.2, in epochs \([2^M,2^{M+1})\) divisible in length by every period \(2^{m-2}\), to obtain the same density-limit word law. Base-three normality remains **Open**.

## 3. Exact dyadic valuations for Euler's convergents (Paper proof)

Use the Phase 50 notation \(D_0=D_1=1,\ D_{k+1}=(4k+2)D_k+D_{k-1}\), and write \(q_j\) for the denominator of convergent \(j\), starting with \(q_0=1\). The continued fraction gives
\[
 q_{3k-2}=D_k,\quad q_{3k-1}=(D_{k+1}-D_k)/2,\quad
 q_{3k}=(D_{k+1}+D_k)/2,\qquad k\ge1.
\]
Indeed the two partial quotients after \(2k\) are both one, so addition of the preceding denominators gives these half-sums. All \(D_k\) are odd. In each displayed pair precisely one denominator is even. Denote it by \(B_k\). Then
\[
 \begin{array}{ll}
 B_k=(D_{k+1}+D_k)/2,\quad v_2(B_k)=1+v_2(k+1) & (k\ {\rm odd}),\\
 B_k=(D_{k+1}-D_k)/2,\quad v_2(B_k)=2+v_2(k(k+2)) & (k\ {\rm even}).
 \end{array}
\]
The input identifying these columns with convergents is Euler's regular continued fraction (**External input**, also used by GF-464). [Euler's continued fraction and its convergents](https://mathworld.wolfram.com/eContinuedFraction.html)

To prove the valuation, reverse the index in the diagonal Padé polynomial:
\[
 Y(k)=(-1)^kD_k=\sum_{l=0}^k(-1)^l\frac{(k+l)!}{(k-l)!\,l!}.
\]
Extend each summand by its falling-factorial polynomial in \(k\), which vanishes for \(l>k\) at nonnegative integers. Set \(n=k+1\). Adding and subtracting the two adjacent products gives
\[
 \begin{split}
 (Y(n)-Y(n-1))/2
   &=-n\sum_{j\ge0}\frac{(-1)^j}{j!}\prod_{i=1}^j(n^2-i^2),\\
 (Y(n)+Y(n-1))/2
   &=1+n^2\sum_{l\ge1}\frac{(-1)^l}{l!}\prod_{i=1}^{l-1}(n^2-i^2).
 \end{split}
\]
Both sums terminate. In the product at order \(l\) the common factors are \(n\prod_{i=1}^{l-1}(n^2-i^2)\); the two leftover factors are \(n+l\) and \(n-l\).

If \(k\) is odd, \(n\) is even, and the first line equals the half-sum of the \(D\)'s. Its inner sum is 2 modulo 4. The terms at \(j=0,1\) give \(2-n^2\). The \(j=2\) term is even, and the signed \(j=3\) term is its negative times \((n^2-9)/3\), an odd 2-adic unit, so the two cancel modulo 4. For \(j\ge4\), each of the two products \(\prod(n-i)\) and \(\prod(n+i)\) is divisible by \(j!\) (a run of \(j\) consecutive integers). After division by \(j!\) each term is divisible by \(4\). This proves the first valuation.

If \(k\) is even, \(n\ge3\) is odd. The negative of the second line gives the half-difference of the \(D\)'s. Divide the second line by \(n^2-1\) to get
\[
 H(n)=-1+n^2\sum_{l\ge2}\frac{(-1)^l}{l!}\prod_{i=2}^{l-1}(n^2-i^2).
\]
Every term with \(l\ge14\) vanishes modulo 8 in the 2-adic integers: each odd \(i\) contributes a multiple of 8, giving valuation at least \(3(\lfloor l/2\rfloor-1)-(l-1)\ge3\). For the initial terms substitute \(n^2=1+8t\). Write \(f=13!\) and \(P_2=1+8t,\ P_{l+1}=P_l(1-l^2+8t)\). The following finite integer polynomial identity is a certificate for **every odd \(n\)**:
\[
 -f+\sum_{l=2}^{13}(-1)^l(f/l!)P_l(t)\equiv4096\pmod{8192}
 \quad\text{coefficientwise}.
\]
It follows by the displayed multiplications; the verifier checks all thirteen coefficients. Since \(v_2(f)=10\), \(H(n)\equiv4\bmod8\). Consequently the half-difference has valuation \(2+v_2(n^2-1)\), as claimed. In both parity cases the partner differs by the odd \(D_k\).

For \(k\ge3\), \(2^{v_2(B_k)}\le4k(k+2)\). But \(D_3=71\), and the positive recurrence gives \(D_k\ge2(k+2)\) by induction from \(k=3\). Even the smaller half-difference exceeds \((4k+1)D_k/2\), hence exceeds \(4k(k+2)\). Therefore \(B_k\) has a nontrivial odd factor at every \(k\ge3\). Directly \(B_1=4,\ B_2=32\), and all other odd denominators except the initial ones exceed 1. This proves the classification.

**Consequence for actual digits.** Let \(H_N\) count the initial constant binary run after shift \(N\). If \(H_N\ge N+1\), there is an integer \(p\) with \(|e-p/2^N|<1/(2\cdot4^N)\). The restricted bound (`GF-183`) and Legendre's convergent criterion (**External input**, as used in [GF-464, §2(c)](../phase50/w1-d-e-factorial-pade-opus.md)) force \(2^N\) itself to be the reduced denominator of a convergent. Hence \(N=2\) or \(5\). Direct rational enclosure by \(\sum_{i=0}^{14}1/i!<e<\sum_{i=0}^{14}1/i!+2/15!\) gives \(H_2=2,\ H_5=6\). This decides the last possible maximal-run exception at **all** positions, and simultaneously shows that `GF-464`'s all-\(N\) window \(N+1,\ldots,2N+2\) is **sharp at \(N=5\)** (six equal bits at positions \(6,\ldots,11\), seven not). The load-bearing step beyond BA-229 uses the explicit Padé coefficients for \(e\). A superlogarithmic transition count remains **Open**.

**Sharp dyadic approximation constant.** For \(N\ge1,\ N\ne5\) one has \(2^N\lVert2^Ne\rVert>1/2\). In fact the preceding derivation only used \(|e-p/2^N|<1/(2\cdot4^N)\), irrespective of run length. If \(p/2^N\) reduces to \(p'/2^M\) with \(1\le M<N\), GF-183 gives error \(>1/(3\cdot4^M)>1/(2\cdot4^N)\); integer approximants are farther away since \(3-e>1/8\). Legendre's convergent criterion (**External input**) therefore forces an actual denominator \(2^N\) at any exception. Equality with the rational threshold is impossible by irrationality. At \(N=2\), \(4(11-4e)>1/2\); at \(N=5\), \(0<32(87-32e)<1/2\), using the same factorial enclosure. Thus the sharp constant in \(|e-p/2^N|\ge c/4^N\) for all \(N\ge1,\ p\in\mathbb Z\) is \(c=32(87-32e)\), with the unique minimizing pair \((N,p)=(5,87)\). The asymptotic lower bound \(1/2\) need not be sharp.

For the centered Phase 50 residue there is also an exact adjacent-column test. At fixed \(N\) let \(R_k=2^NE_k-u_kD_k\) with \(u_k\) the nearest integer to \(2^NE_k/D_k\); \(E_0=1,E_1=3\) satisfy the same recurrence. Then
\[
 D_kR_{k+1}-D_{k+1}R_k=(-1)^k2^{N+1}+(u_k-u_{k+1})D_kD_{k+1}.
\]
This follows from the two-column determinant by substitution and retains the exact wrap term. If \(|R_k|/D_k+|R_{k+1}|/D_{k+1}+2^{N+1}/(D_kD_{k+1})<1\), the nearest integers coincide by the triangle inequality. In that regime \(\max(|R_k|/D_k,|R_{k+1}|/D_{k+1})\ge 2^N/(D_kD_{k+1})\). The all-position run improvement above uses the stronger information in the even denominators.

## 4. A rigid pair with rational interval endpoints for π (Paper proof)

Define \(a_j=18/(j^2\binom{2j}j)\), \(S_J=\sum_{j=1}^Ja_j\). Then
\[
  S_J<\pi^2<S_J+\tfrac43a_{J+1}.
\]
Indeed \(2\arcsin^2(z/2)=\sum_{j\ge1} z^{2j}/(j^2\binom{2j}j)\): the two sides solve \((4-z^2)f''-zf'=4,\ f(0)=f'(0)=0\), by coefficient comparison on \(|z|<2\). Substitute \(z=1\). The term ratio \(j^2/[2(j+1)(2j+1)]<1/4\) gives the enclosure. [Background on the central-binomial identity](https://www.mdpi.com/2073-8994/16/9/1145)

Use BA-228's admissible unbounded additive BBP chain for a real \(y\), hence \(y=\pi+u\) for rational \(u\). Couple this to an unbounded chain with these central-binomial increments, rational starting ordinate and the displayed shrinking error window for \(y^2\). Its limit has \(y^2=\pi^2+v\) with rational \(v\), since the ordinate differs from \(S_J\) by a constant rational. Then \(2u\pi=v-u^2\). Irrationality of \(\pi\) (**External input**) forces \(u=v=0\). The true pair realizes the constraints. This replaces the reciprocal chain's algebraic prefactor by a positive rational series and only needs irrationality for rigidity.

At radix \(b\) and shift \(n\), for \(c=1\) or \(27\) compute
\[
 t=\left\lfloor\sqrt{\left\lfloor b^{2n}S_J/c\right\rfloor}\right\rfloor .
\]
If \(b^{2n}(S_J+4a_{J+1}/3)\le c(t+1)^2\), then \(t=\lfloor b^n\pi/\sqrt c\rfloor\). Both checks are integer operations after clearing denominators; \(t\bmod b\) gives the digit at position \(n\ge1\). For \(c=1\) termination at every fixed \(n\) uses irrationality of \(\pi\); for \(c=27\) it follows from transcendence of \(\pi\) (**External input**). The latter evaluates BC-24 using its registry identity. The increments, the sign of the tail and the numerator comparison are target specific. Infinitely many landings in a given digit interval at varying \(n\) remain **Open**; rigidity alone supplies no such estimate.

## 5. Other benchmarks and the Lambert transfer

The permanent roster assigns \(\pi^2\) to **BC-12**, \(\zeta(3)\) to **BC-22**, reciprocal Fibonacci to **BC-42**, and Cahen to **BC-44**. BC-10 is \(\ln3\), and BC-33/34 are theta and its square. The checks here follow the named constants and use the permanent identifiers. [Benchmark roster](../../docs/benchmarks/classical-constants.toml)

**Paper proof · BC-33.** Let \(Z(N,L)\) count \(0^L\) wholly inside the first \(N\) fractional binary digits of \(\Theta_3(1/2)\). For \(N\ge3,\ 1\le L\le N,\ h=\lfloor\sqrt{N+1}\rfloor\),
\[
 Z(N,L)=\sum_{r=1}^{h-1}(2r-L+1)_+
       +(N-(h^2-1)-L+1)_+,\qquad t_+=\max(t,0).
\]
Indeed \(\Theta_3(1/2)=2+\sum_{r\ge2}2^{-(r^2-1)}\) has marks at \(r^2-1\). There are two initial zeros and, after mark \(r^2-1\), exactly \(2r\) zeros before the next mark. The final partial interval has length \(N-(h^2-1)\). Each zero interval contributes its number of legal starts. For \(L/\sqrt N\to\lambda\ge0\), division by \(N\) gives a Riemann sum for \(\int_0^1(2x-\lambda)_+dx=(1-\lambda/2)_+^2\); the final interval contributes \(O(N^{-1/2})\). This gives the transition from fixed words to zero words on the square-root scale. BC-34 has multiple representations at a single exponent when the series is squared, so the same gap formula fails there.

**Open · classical approximants.** For Cahen, the Sylvester denominators \(d=s_k-1\) obey \(d'=d(d+1)\). Its new factor \(d+1\), coprime to all older factors, precludes a fixed multiplier in the consecutive numerator-and-carry argument of §1. For reciprocal Fibonacci the coefficient in Binet's geometric correction is \(-\phi^{-2}\); no positive power of \(\phi\) is a rational integer, by quadratic conjugation. Thus its natural clock cannot be an integer-radix power on a common geometric schedule. For Apéry's \(\zeta(3)\), shrinking rational enclosures locate a fixed digit, but the usual additive partial sums and a shrinking translated tail admit rational translations if the initial ordinate also moves. An independent relation excluding these translations and a numerator estimate across varying positions are missing in this route. For \(\pi^2\) and \(L(1,\chi_{-3})\) §4 supplies the fixed-position test. No occurrence or discrepancy conclusion for these five named targets follows from these tests.

**Kernel-verified (prior result).** GF-455/456 transfer prefix floors and ordered carries to actual digits for binary Lambert exponents \(a_1=2,\ a_{i+1}=m_i a_i,\ m_i\ge2\). Different chains can interact when added. The exponent set for the squarefree Lambert sum \(E^*(2)\) includes 2 and 3, and that for \(E(4)\) read in binary includes 4 and 6. Neither pair is comparable by divisibility. The repeated-block prefix identity for a single nested chain therefore cannot be applied to the full sum. [GF-455 and GF-456](../../docs/registry/GF.toml)

**Paper proof (prior identity), Open (ordered mean).** The positive-packet identity *does* transfer with the true terminal carry. If \(A_j\) is the number of physical binary units at column \(j\), the carry is \(c_j=\lfloor\sum_{h\ge1}2^{-h}A_{j+h}\rfloor\); the digit at \(j\) is \(A_j+c_j-2c_{j-1}\). For \(E^*(2)\) a unit at each \(m\) moves left by \(\omega(m)\). The crossing flux \(F_j=\#\{m>j:m-\omega(m)\le j\}\) gives \(A_j=1+F_j-F_{j-1}\). Substitution yields \(c_j=1+\lfloor(\sum_{h\ge1}2^{-h}F_{j+h}-F_j)/2\rfloor\). Since endpoints are \(O(\log N)\), the digit mean is \(1-N^{-1}\sum_{j<N}c_j+o(1)\). The first missing estimate for strict bias is a one-sided separation of this ordered carry mean from \(1/2\). For \(E(4)\) each source \(m\) places the set bits of \(\tau(m)\) left of or at \(2m\); the corresponding threshold for the carry mean is \((C_\tau-1)/2\), with \(C_\tau\) the mean popcount of \(\tau(m)\). Packet popcounts alone do not determine either ordered mean. [Completed-packet identities and counterexamples](../phase44/w1-partitions-lambert-sol.md)

## 6. Verification record

**Finite certificate.** The [integer and rational verifier](../../scripts/phase51_de_classical_labs_astra.py) checks the two endpoint dictionaries against direct rational prefixes through level 5, every positive-width slice carry at the checked consecutive levels up to depth 33, the full ternary forcing periods (minimal period \(2\cdot 3^{m-3}\)) at depths 4–9, the binary transfer grid at depths 3–14, an exact three-coordinate character cancellation for \(h=(1,-2,3)\) on every unit input at depths 8–11 (note: in `R1-DEC1-Sonnet`, an independent check at \(h=(1,-1)\) additionally exercised the nonzero exceptional-set branch with \(3^{-m/2}\) decay), and two exhaustively counted three-row bijection sanity controls for the carry-path encoding behind (1). It checks the universal Padé polynomial coefficientwise, compares the valuation formula with 400 consecutive Euler pairs generated independently, encloses the two exceptional candidates directly, certifies the first 20 decimals of both square-root targets, and compares the exact theta count with direct words for every \(3\le N\le104,\ 1\le L\le N\). The phase histograms and digit observations are finite measurements. The proof of joint equidistribution and the order of limits in §1 supply the asymptotic conclusions.

Local replay under python -B and python -B -O produced identical stdout (529 bytes on Windows, SHA-256 41a48460fbbc147dc24b171aaa0579e84f603ca4c3db8fd5a44bb704e16c19d7), empty stderr, and exit code zero. AST inspection found zero assert statements and zero float/complex literals; the only true division has a Fraction operand. Script SHA-256 39c7a577a4d1c03c862911ad4d4de90a9ae229dee3204d422875467acd205502.

**Review scope.** Self-review addressed the varying inverse unit in the character, all six signed carries, fixed-dimension limits before the epoch limit, word starts on slice boundaries, and the dyadic denominator exception. No new result is labeled Kernel-verified or Lean-supported paper proof. There are no conditional inputs in §1 or §2. The continued fraction and irrationality inputs for the classical targets are identified above. Cross-model review is not independent human peer review.
