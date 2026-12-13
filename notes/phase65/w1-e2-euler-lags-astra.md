# Euler's number at variable lags and denominators with a large prime power

Phase 65, Wave I, W1-E2-EulerLags. Base `250deacac3e2a771e6ea40e00ef4a8fb92737f57` on `research/phase-65-classical-repetitions`. [Exact verifier](../../scripts/phase65_w1_e2_euler_lags_opus.py), originally drafted by Opus, revised and audited here.

Let \(e=\exp(1)\), \(\|x\|=\min_{z\in\mathbb Z}|x-z|\), \(P=P(q)\) the nearest integer to \(qe\), and \(C(q)=q\|qe\|\) for a positive integer \(q\). Write \(v_p(0)=+\infty\). In an integer base \(b\ge2\), \(L_x(i,j)\) is the number of consecutive equal fractional digits starting at positions \(i+1,j+1\), \(0\le i<j\), allowing overlap and using the expansion given by floors. Put \(r=j-i\). The length is finite for \(x=e\) by irrationality.

**Verdicts.** B1 holds as stated. In B2, for fixed even \(b\), fixed \(\epsilon>0\) and all sufficiently large \(j\), simultaneously for every \(i<j\),

\[
 i\,v_2(b)\ge (1+\epsilon)\log_2 j
 \quad\Longrightarrow\quad L_e(i,j)<j-c
\]

for every nonnegative integer \(c\) with \(2b^c<B\), where \(B=17\) if \(3\mid b^j-b^i\) and \(B=9\) otherwise. The exact sufficient cuts below leave a smaller strip of width \((\log_2 j-\log_2\log_2 j+O_b(1))/v_2(b)\), with a further improvement in some bases. Small \(i\), including zero, remains outside the general conclusion. B3 holds uniformly in real \(U\ge1\) for \(2,3,5\). For other primes we give the precise scope of the extension and a failure of one proposed injectivity argument.

| Evidence | Scope |
|---|---|
| **Kernel-verified** | Existing Padé estimates, valuations and sieves at the linked declarations of [GF-469](../../docs/registry/GF.toml#L6854) and [GF-547](../../docs/registry/GF.toml#L8420) |
| **Lean-supported paper proof** | B1, its sharper finite version and B2, using only the indicated prior declarations and paper deductions |
| **Paper proof** | B3, the auxiliary 5-adic argument and the count over lags. The interpolation builds on [GF-550](../../docs/registry/GF.toml#L8509) |
| **Finite certificate** | Only the specified integer and rational checks in §7. No extrapolation from digit statistics |
| **External input** | Literature comparisons in §4 only. No external approximation theorem is needed for B1–B3 |
| **Conditional** | The obstruction in §3.5 assuming sufficiently many highly divisible Padé denominators |
| **Open** | Removing the small-start strip, the unrestricted general-prime count in the absence of a unit or multiplicity argument, and the stronger unrestricted Phase 64 repeat estimate |

## 1. B1 and the linear replacement

### 1.1 Common arithmetic inputs

Use \(Q_k=D_k=\) `padeDenominator k` and \(E_k=\) `padeNumerator k`, with \(Q_0=Q_1=E_0=1,\ E_1=3\). Both rows satisfy \(V_{k+1}=(4k+2)V_k+V_{k-1}\) for \(k\ge1\). They are odd. The determinant \(E_{k+1}Q_k-E_kQ_{k+1}=2(-1)^k\) gives \((E_k,Q_k)=1\). With \(R_k=Q_ke-E_k\),

\[
 1\le Q_{k+1}|R_k|<2,\qquad
 4k-2<Q_k/Q_{k-1}\le4k-1\quad(k\ge2).
\]

The error bounds use [`pade_error_lt`](../../NormalityChecker/ClassicalDigitObstructions.lean#L193), [`pade_determinant`](../../NormalityChecker/ClassicalDigitObstructions.lean#L36) and [`lowerError`](../../NormalityChecker/Phase64DecimalEuler.lean#L1021). Indeed \(Q_{k+1}R_k-Q_kR_{k+1}=2(-1)^k\) and \(2Q_k/Q_{k+2}\le1\). The ratio bound follows directly from the recurrence. Thus \(Q_k\ge2^{k-1}\) for \(k\ge1\), and \(\log Q_k=k\log k+O(k)\) by multiplying the ratio bounds and comparing \(\sum\log t\) to its integral.

Let \(K=K(q)=\max\{k:Q_k\le4q\}\). Any integer \(H\) with \(4q\le2^{H-1}\) gives \(K\le H\). For a coincidence \(P/q=E_t/Q_t\), \(t\ge1\), one has \(q=gQ_t,\ P=gE_t,\ t\le K\), where \(g=(P,q)\), and

\[
 C(q)=g^2 Q_t|R_t|\ge \frac{g^2}{4t+3}. \tag{1}
\]

The use of nearestness here is at \(q\). No assertion about the nearest integer to an arbitrary multiple of \(Q_te\) is needed.

Here is the exact other branch of the reduction. If \(U\ge1,\ q\ge7,\ C(q)\le U,\ J\ge1,\ Q_{J+1}\le q\) and \(E_tq-Q_tP\ne0\) for all \(t\ge J\), the [general half-integer lemma](../../NormalityChecker/ComplementaryRadixBounds.lean#L1592) supplies an index \(J+1\le k\le K\) and nonzero signed integers \(a,h\) of equal parity such that

\[
 Q_k/4\le q\le4UQ_k,\qquad F(k)=aQ_k+hQ_{k-1}=2q,
 \qquad \left|q(qe-P)-(-1)^{k-1}ah/2\right|<64U^2/k. \tag{2}
\]

To see the indexing, choose the largest \(t\) with \(Q_t\le q\). Take \(k=t\) if \(q\le4UQ_t\), else \(k=t+1\). In the second case \(1\le |E_tq-Q_tP|<1/4+2q/Q_{t+1}\). This proves the scale bounds. Set \(s=(-1)^{k-1},\ a=-s(E_{k-1}q-Q_{k-1}P),\ h=s(E_kq-Q_kP)\). Inversion gives the denominator identity and the matching numerator identity. With \(u=q/Q_k,\ z=Q_{k-1}/Q_k\), the signed quantity is \(suh+u^2Q_k R_k\). Subtracting \(sah/2\) leaves \(sh^2z/2+u^2Q_kR_k\). Here \(|h|\le U/u+uQ_k|R_k|\le8U\), \(z\le1/(4k-2)\), \(Q_k|R_k|<2/(4k+2)\). These give (2). In Lean the existential index is \(k-1\), including in the exponent of \(-1\).

### 1.2 The requested finite theorem

Assume \(B=9\), or \(B=17\) and \(3\mid q\). Take integers \(q\ge7,\ J\ge260,\ v\ge8\) with \(Q_{J+1}\le q,\ 2^v\mid q\), and

\[
 4q\le2^{H-1},\qquad 129(4H+3)<2^v,\qquad 8H^2<2^{v-8}.
\]
Then
\[
 C(q)\ge B/2-\frac{64\cdot129^2}{J+1}. \tag{3}
\]

If \(C(q)\ge B/2\) we are done. Otherwise take \(U=129\). In (1), \(2^v\mid g\) by oddness, so \(C(q)\ge 2^{2v}/(4H+3)>129\), impossible. Apply (2). The [coordinate theorem](../../NormalityChecker/Phase64DecimalEuler.lean#L1145) with \(n=v\), \(k\) as here and \(8k^2\le8H^2<2^{v-8}\) gives \(|ah|\ge B\). Its hypothesis with antecedent \(B=257\) holds by contradiction. Only the 9 and 17 branches are used. The reverse triangle inequality in (2) gives (3), even strictly. At \(J=260\) the right side is negative. It first becomes positive at \(J=236672\) for 9 and \(125296\) for 17. Neither a decimal representation of \(q\) nor a fixed multiplier is used.

### 1.3 Exact 2-parts and a stronger finite theorem

Set \(A_9=16,\ A_{17}=32\). Keep \(q\ge7,\ Q_{J+1}\le q\) and the condition on \(B\). It suffices to have \(J\ge4\) and

\[
 A_B(K+1)<2^v,\quad 2^v\mid q
 \quad\Longrightarrow\quad
 C(q)>B/2-\frac{16B^2}{J+1}. \tag{4}
\]

In particular \(K\) may be replaced in the hypothesis by \(H\). Use (1) with \(2^{2v}>(16(K+1))^2>(B/2)(4K+3)\) and (2) with \(U=B/2\) on the only interesting branch \(C(q)<B/2\). Since \(K\ge5\), \(2^v\ge128\), so \(256\mid2q\).

Suppose \(|ah|<B\). Then \(|a|,|h|\le16\) and \(k\ge5\) implies \(Q_k>16Q_{k-1}\), so \(a>0\). The [`small9` and `small17` rows](../../NormalityChecker/Phase64DecimalEuler.lean#L529), via `checked` and `hit`, leave precisely the following possibilities as an upper list.

* \(h=\pm a\) with \(a^2<B\).
* \(k\) even and \((a,h)=(1,-7)\) or \((7,-1)\). Indeed the common factor \(g_0\) of either shape must satisfy \(7g_0^2<B\).

An independent finite reduction is to enumerate \(1\le a<B,\ 1\le |h|\le\lfloor(B-1)/a\rfloor\), both signs and both parities. For each modulus \(m=8,3,256\), use [the shift congruence](../../NormalityChecker/Phase64DecimalEuler.lean#L98) to run a full period \(2m\) of the parity-marked state. The replay uses two periods starting at 3. Outside the listed shapes, reject impossibility of \(F=0\bmod m\) successively, using 3 only for \(B=17\). Separate modular reachability is just a necessary condition. The totals (all, listed, rejected at 8, 3, 256) are \((80,10,68,0,2)\) and \((200,18,164,16,2)\).

For the diagonal shapes put \(t=k-1\) and \(V_t=\) [`eulerEvenDenominator t`](../../NormalityChecker/GlobalArithmeticBounds.lean#L977). The [even](../../NormalityChecker/GlobalArithmeticBounds.lean#L1447) and [odd](../../NormalityChecker/GlobalArithmeticBounds.lean#L1610) formulas give

| Index | Large core \(2V_t\) | \(v_2(V_t)\) | Other core |
|---|---|---|---|
| \(t\) odd, \(k\) even | \(Q_k+Q_{k-1}\) | \(1+v_2(k)\) | difference has valuation 1 |
| \(t>0\) even, \(k\) odd | \(Q_k-Q_{k-1}\) | \(2+v_2((k-1)(k+1))\) | sum has valuation 1 |

The [complement lemma](../../NormalityChecker/ComplementaryRadixBounds.lean#L1855) handles the last column. In the second row exactly one of \(t,t+2\) is 2 modulo 4. Thus the 2-part of their product is at most \(2(t+2)\), and in both rows \(2^{v_2(V_t)}\le8(t+2)=8(k+1)\). This elementary observation also occurs in [Phase 58 §2](../phase58/w1-d-euler-pi-astra.md#2-counting-distinct-rows-with-a-large-local-factor). Both signed cores therefore have 2-part at most \(16(k+1)\). Since \(2q=a(Q_k\pm Q_{k-1})\), divide by two and multiply by the 2-part of \(a\), at most 2 or 4 respectively. This gives \(2^{v_2(q)}\le A_B(k+1)\).

The [two seven forms](../../NormalityChecker/ComplementaryRadixBounds.lean#L801) have valuations \(2+v_2(k-2)\) and \(2+v_2(k+2)\) in the stated order for even \(k\). The zero at \(k=2\) is excluded. After dividing by two the 2-part is at most \(2(k+2)\). All cases contradict (4)'s hypothesis, proving \(|ah|\ge B\). Now use (2). Retaining instead the older loss of eight bits from `strip` gives the easy sufficient test \(4096(H+1)<2^v\) since \(256\cdot16=4096\). It also implies the original noncoincidence test \(129(4H+3)<2^v\).

**Sharpness for general denominators.** The coefficients 16 and 32 in (4) cannot be decreased, nor can equality be allowed. Let \(k=2^m-1\) with odd \(m\to\infty\), \(q_9=Q_k-Q_{k-1},\ q_{17}=2q_9\). The ratio bounds give \(K(q_9)=K(q_{17})=k\) for large \(m\), and \(3\mid q_{17}\) because \(k\equiv1\bmod3\) and the \(Q\) residues repeat \(1,1,1,-1,-1,-1\). The table gives \(2^{v_2(q_B)}=A_B(k+1)\). Moreover \(Q_k R_{k-1}=2(-1)^{k-1}+Q_{k-1}R_k\) and \(Q_kR_k\to0\), so using \(E_k-E_{k-1}\) and its double as numerators gives errors tending to zero and \(C(q_9)\to2,\ C(q_{17})\to8\). Choose \(J=k-2\) in both cases. These families concern arbitrary denominators. They give no infinite family of radix differences or matching words.

## 2. B2, including the exceptional strip

### 2.1 From two words to one denominator

For \(x\in\mathbb R\) agreement of \(L\ge0\) digits puts \(\{b^ix\},\{b^jx\}\) in the same half-open interval of length \(b^{-L}\). Subtract the two integer parts. With \(q=b^j-b^i=b^i(b^r-1)\),

\[
 q\|qx\|\le q\,|\{b^jx\}-\{b^ix\}|<(1-b^{-r})b^{j-L}<b^{j-L}. \tag{5}
\]

There is no independence requirement on the positions. For \(j\ge c\), the event \(L_x(i,i+r)\ge j-c\) is exactly period \(r\) on positions \(i+1,\ldots,2i+2r-c\). There are \(j-c\) comparisons with their translates by \(r\). Period here does not mean least period. If \(j=c\) the comparisons are empty, and the eventual exclusion is used only for \(j>c\).

### 2.2 An effective uniform statement

Fix even \(b\ge2\), \(w=v_2(b)\), and \(T=b^c<B/2\). For \(b\equiv1\bmod3\) one always has \(3\mid q\). For \(b\equiv0\bmod3\) this holds exactly if \(i>0\), and for \(b\equiv2\bmod3\) exactly if \(r\) is even. One can always use \(B=9\). Write

\[
 \Delta=B/2-T,\qquad
 J=\max(4,\lceil16B^2/\Delta\rceil-1),\qquad
 K_b(j)=\max\{k: Q_k<4b^j\}.
\]

If \(b^{j-1}\ge Q_{J+1}\) and \(2^{iw}>A_B(K_b(j)+1)\), then \(L_e(i,j)<j-c\). Indeed \(b^{j-1}\le q<b^j\), \(K(q)\le K_b(j)\), and \(v_2(q)=iw\) exactly since \(b^r-1\) is odd. Equation (4) gives \(C(q)>B/2-16B^2/(J+1)\ge T\), whereas a match would give \(C(q)<T\). For (3) instead take \(J=\max(260,\lceil64\cdot129^2/\Delta\rceil-1)\) and both of its growth tests. Equality of the resulting lower bound with \(T\) is sufficient because (5) is strict.

The sufficient cut leaves the integer strip

\[
 0\le i<\left\lceil\frac{1+\lfloor\log_2(A_B(K_b(j)+1))\rfloor}{w}\right\rceil. \tag{6}
\]

For a single pair use \(K(q)\) itself. The recurrence gives \(K_b(j)\sim j\log b/\log j\), by bracketing with \(Q_{K_b(j)},Q_{K_b(j)+1}\) and inverting \(k\log k\). Hence the numerator in (6) is \(\log_2 j-\log_2\log_2 j+O_b(1)\). Alternatively \(H=\lceil\log_2 b\rceil j+3\) works directly in (3) or (4). Thus \(iw\ge(2+\epsilon)\log_2 j\) eventually suffices in (3) and \(iw\ge(1+\epsilon)\log_2 j\) in (4). Even \(iw\ge\log_2 j\) eventually suffices by (6). The size threshold and all cuts are simultaneous over the possible lags. For fixed \(b\) there are only finitely many choices of \(B,c\).

* At \(i=0\), \(q=b^j-1\) is odd. Neither a growing 2-part nor the B3 hypothesis for a prime of \(b\) follows. Fixed small positive \(i\) also lies in the strip eventually.
* At \(i=j-1\) the period is 1, so the forbidden constant word starts at \(j\) and ends at \(2j-c\). This includes the overlap case of maximal extent. For any fixed \(r\), \(s=b^r-1\) is fixed and the eventual GF-547 theorem would already suffice. A threshold depending on \(s\) cannot justify this uniform statement.
* In base 2 one may take \(c=2\) for odd \(r\), \(c=3\) for even \(r\). Base 4 allows \(c=1\) for every \(r\). Base 10 always has \(3\mid q\) and allows \(c=0\). Its special \(257/2\) result for \(9\cdot10^i\) applies when \(r=1\). It does not extend by substitution to general \(10^r-1\). Every even base allows \(c=0\).

### 2.3 Smaller cuts for a specified target

Choose \(J=128T^2-1\), and suppose \(b^{j-1}\ge Q_{J+1}\). If \(C(q)<T\) and a coincidence is excluded, apply (2) with \(U=T\). Then \(|ah|/2<T+1/2\) and \(|ah|\le2T\) by integrality. For the even-base targets above, \(T\in\{1,2,4,6,8\}\). In (6) we may replace \(A_B\) by \(8,16,16,16,32\), respectively. Indeed the same sieve applies since \(2T<B\), \(K\ge128\) guarantees \(256\mid 2q\) under the new cut, and the diagonal multiplier now satisfies \(a^2\le2T\). The seven forms still contribute at most \(2(k+2)\). Noncoincidence follows from (1) since \((8(K+1))^2>T(4K+3)\). One can take the better applicable cut when both size tests hold.

There is also a local test. With these \(J,T\), any surviving small row has \(K(q)=k\), since \(Q_k\le4q=2F(k)\le64Q_k<Q_{k+1}\). For the diagonal and seven shapes one can thus test the **exact** valuations at this single index from §1.3 after including the scalar and dividing by two. This may improve substantially on the worst-case strip. For example, for \(T=1\) equal parity already forces \(a=1,\ h=\pm1\), without any sieve, and for even \(K\) the large half-core has 2-part at most \(2K\). The other half-core is odd.

For \(T=1\) we obtain a useful additional statement in **any** base. Let \(p\in\{2,3,5\}\) divide \(b\), and put \(A(2)=8,\ A(3)=A(5)=1\). Then

\[
 b^{j-1}\ge Q_{128},\qquad
 p^{i v_p(b)}> A(p)(K_b(j)+1)
 \quad\Longrightarrow\quad L_e(i,j)<j. \tag{7}
\]

All \(Q_t\) are units at \(p\) (§3.1), so (1) excludes coincidences since \((K+1)^2>4K+3\) here. For odd \(p=3,5\) the two cores have valuations \(v_p(k)\) and \(v_p(k^2-1)\). At most one of \(k-1,k+1\) is divisible by \(p\), and the 2 in \(2q\) is a unit. This proves (7). At 3 see [`pade_valuation_three_add` and `pade_valuation_three_sub`](../../NormalityChecker/ComplementaryRadixBounds.lean#L1473). The proof at 5 follows below. The smallest uniform sufficient strip supplied by these prime tests is their intersection, i.e. use the minimum cut over eligible primes. In decimal this includes \(5^i>K_{10}(j)+1\), improving the leading coefficient in units of \(\log_2 j\) to \(1/\log_2 5\). For a local test in (7), exclude (1) first by \(p^{2iv_p(b)}\ge4K+3\), then check only the two valuations at \(K\). These are sufficient conditions. No minimality among all digit arguments is claimed.

### 2.4 Why the observed 5-adic identities hold

**Paper proof.** Reuse the [Phase 54 ratio calculation](../phase54/w2-ex-e-recip-sol.md#6-base-5-and-other-radix-inputs), including its [seed](../phase54/w2-ex-e-recip-sol.md#1-what-the-ratio-determines). Extend \(Q_{-n-1}=-Q_n\) and write \(\rho_t=Q_t/Q_{t-1}\). For \(u>0\) divisible by 5 put \(\eta=(-1)^u,\ X_t=Q_{t+u}Q_{t-1}-Q_tQ_{t+u-1}\). Then

\[
 X_{t+1}=4uQ_{t+u}Q_t-X_t,\qquad
 X_0=2u\eta\sum_{n=0}^{u-1}(-1)^n\binom{u-1}{n}\prod_{s=1}^n(u+s).
\]

For the seed subtract \(S(u-1)\) from \(S(u)\) in §3.3. The two products of length \(2j\) share \(2j-1\) factors and the remaining endpoints differ by \(2j\). Reindex \(n=j-1\) and use \(X_0=-Q_u-Q_{u-1}\). Modulo 5 the sum reduces to \(\sum_{n=0}^4 n!\equiv4\). The [signed shift congruence](../../NormalityChecker/Phase64DecimalEuler.lean#L169) gives \(Q_{t+u}\equiv\eta Q_t\bmod5\), so \(X_t/(u\eta)\) runs through \(3,1,3,3,1\bmod5\) and returns to 3 by \(z\mapsto4Q_t^2-z\). This works backwards too. Hence \(v_5(\rho_k-\rho_t)=v_5(k-t)\) within one class modulo 5. The ratio residues in order are \(4,1,2,3,1\). The exact values at \(0,1,-1,2,-2\) are \(-1,1,1,7,1/7\). Comparing with these anchors and using the unit denominators gives, for \(k\ge2\), in order,

\[
 \begin{split}
 v_5(Q_k+Q_{k-1})&=v_5(k),\qquad v_5(Q_k-Q_{k-1})=v_5(k^2-1),\\
 v_5(Q_k-7Q_{k-1})&=v_5(k-2),\qquad v_5(7Q_k-Q_{k-1})=v_5(k+2).
 \end{split}
\]

Thus for the full small-row argument of (4), \(2^7\mid q\) and \(5^{v_5(q)}>K+2\) also suffice whenever \((K+2)^2>(B/2)(4K+3)\). The diagonal multipliers are at most 4 and both seven forms have scalar one. The offset 2 in \(K+2\) comes from the reflected anchor \(-2\). There is no analogous inference from a unique root class at 3 for the seven forms.

## 3. B3, all denominators at once

**Paper proof.** Fix a prime \(\ell\in\{2,3,5\}\), \(0<\alpha\le1,\ \theta>0\). Write \(H_q=h(q)=\log_2q\), reserving \(h\) alone for a coordinate. Write \(\log^* X\) for the number of base-two logarithms needed to reach at most 1. For \(U,X\ge1\) count all positive integers \(q\) with

\[
 C_0 U\log_2(2U)\le H_q\le X,\qquad
 v_\ell(q)\ge\theta H_q^\alpha,\qquad C(q)\le U. \tag{8}
\]

A valid explicit constant uses \(M=M_\ell,\ D=d_\ell\) defined in §3.3. Set
\[
 c_*=\min(1,\theta/(4D)),\qquad
 C_0=\max\left(600,\left(\frac{32}{\alpha^2 c_*^2}\right)^{2/\alpha}\right).
\]
For a natural logarithm in the cutoff use \(C_0/\ln2\). An upper bound for the count is
\[
 2D\ell^2\big(16U(1+\ln(4U))+1\big)(1+\log^* X). \tag{9}
\]
In particular the implied constant is independent of \(U,X\). The lower height limit is part of this claim. For unrestricted denominators there can be exponentially many integers below a given height.

### 3.1 Reduction and coincidences

For \(Q\ge1,\ P'\in\mathbb Z\) use \(t=K(Q)\). For \(s=t,t+1\), \(Q|R_s|<1/2\), and at least one \(QE_s-P'Q_s\) is nonzero by the determinant. Then \(Q_s|Qe-P'|>1/2\), while \(Q_s\le4Q(4t+3)\), \(t\le\log_2 Q+3\). Apply this with \(Q=q/g,\ P'=P/g,\ g=(P,q)\). Since \(C(q)=g^2Q|Qe-P'|\),

\[
 g^2<8U(4H_q+15)\le64U H_q \qquad(H_q\ge4). \tag{10}
\]

In particular \(g<H_q\) in (8). Oddness covers 2. Modulo 3 and 5 the first blocks of \(Q_k\) are respectively \(1,1,1\) and \(1,1,2,1,1\). A shift by the prime negates either block by the shift congruence. Thus none of the three primes divides any \(Q_k\). In a coincidence \(q=gQ_t\), so \(\ell^{v_\ell(q)}\mid g\). This contradicts (10) because \(\theta H_q^\alpha>\log_2 H_q\).

Here and below the inequalities for the cutoff follow from a single estimate. Write \(H=H_q\) temporarily. For \(H\ge C_0\), using \(\log_2 x\le x\) for \(x\ge1\),

\[
 \log_2(H/c_*)\le \frac{3}{\alpha c_*} H^{\alpha/2}\le \alpha c_* H^\alpha.
 \tag{11}
\]
Indeed use \(x=H^{\alpha/2}\) and \(x=1/c_*\) separately. Also \(\theta\ge4Dc_*\), \(D\ge1\). This proves the asserted contradiction even at \(\ell=2\).

### 3.2 Bounding the coordinate product uniformly

Apply (2) with \(J=1\). If \(k<64U\), the recurrence gives \(Q_k\le\prod_{1\le t<k}(4t+3)<(4k)^{k-1}\) for \(k\ge2\). Therefore

\[
 H_q<\log_2(4U)+64U\log_2(256U)\le514U\log_2(2U),
\]

impossible. This argument includes nonintegral \(U\). Thus \(k\ge64U\), \(|ah|/2<U+64U^2/k\le2U\), and \(k\le H_q+3\). There are at most \(4\sum_{a=1}^{\lfloor4U\rfloor}\lfloor4U/a\rfloor\le16U(1+\ln(4U))\) signed pairs. Count the pair once across **all** denominators. Choose one witness per hit, so multiple choices do not increase the count.

### 3.3 Uniform coefficient bounds on each class

Here is a check of [GF-550 §§2–3](../phase64/w1-e2-euler-allbases-astra.md#2-interpolation-on-the-closed-disk) for any prime \(\ell\). Write \(v=v_\ell,\ k=s+\ell^2 t,\ 1\le s\le\ell^2,\ t\ge0\). Put \(w=\min(v(a),v(h))\le\log_\ell(4U)\), \(a'=a/\ell^w,\ h'=h/\ell^w\). Define

\[
 S(z)=\sum_{n\ge0}\frac{(-1)^n}{n!}\prod_{u=1-n}^{n}(z+u),
 \qquad f(t)=a'S(k)-h'S(k-1).
\]

For integer \(z\ge0\) the sum terminates at \(n=z\) and equals \((-1)^zQ_z\) by [`padeDenominator_eq_signed_sum`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1133). Thus \(f(t)=(-1)^k F(k)/\ell^w\), including for odd \(\ell\) when the sign varies. In particular
\(v(f(t))=v(2q)-w\ge\theta H_q^\alpha-\log_2(4U)\).

In each product, a linear factor with constant term \(u'\) contributes at least \(\min(2,v(u'))\) to every coefficient of that factor, since the slope is \(\ell^2\). Among \(2n\) consecutive constant terms count the multiples of \(\ell\) and additionally those of \(\ell^2\), also when a constant vanishes. After division by \(n!\) every coefficient has valuation at least

\[
 B_n=\lfloor2n/\ell\rfloor+\lfloor2n/\ell^2\rfloor-v(n!)
 >\sigma n-2,\qquad \sigma=\frac{\ell^2-2}{\ell^2(\ell-1)}.
\]

Indeed \(v(n!)=\sum_{m\ge1}\lfloor n/\ell^m\rfloor\le n/(\ell-1)\le2n/\ell\), so \(B_n\ge0\) as well. These bounds apply to both columns. They give uniform convergence in the maximum coefficient norm to a restricted series \(f=\sum c_m t^m\) with integral coefficients tending to zero in \(\mathbb Z_\ell\).

Define
\[
 M_\ell=\max_{1\le s\le\ell^2}v(Q_sQ_{s+\ell^2-1}-Q_{s+\ell^2}Q_{s-1}),
 \qquad d_\ell=2\left\lfloor\frac{M_\ell+2}{\sigma}\right\rfloor.
\]
All determinants are nonzero by strict increase of \(Q_s/Q_{s-1}\) from \(s=1\). The matrix taking \((a',h')\) to \(f(0),f(1)\) has that determinant up to sign. Multiplying by its integral adjugate gives the determinant times the vector, with at least one unit coordinate in the vector. Thus \(f\ne0\) and \(m=\min_j v(c_j)\le M_\ell\), since both evaluations have valuation at least \(m\). If \(n>(M_\ell+2)/\sigma\), the entire term has valuation \(>M_\ell\). Earlier terms have degree at most \(2\lfloor(M_\ell+2)/\sigma\rfloor\). Therefore
\(d=\max\{j:v(c_j)=m\}\le d_\ell\). **The actual \(m,d\) can depend on the pair and class. Their bounds depend only on \(\ell\).** The argument needs neither a root separation constant nor a choice of a ball varying with \(U\).

| \(\ell\) | \(\sigma\) | \(M_\ell\) | \(d_\ell\) | Smaller bound \(\max\{2n:B_n\le M_\ell\}\) |
|---|---|---|---|---|
| 2 | \(1/2\) | 6 | 32 | 18 |
| 3 | \(7/18\) | 2 | 20 | 8 |
| 5 | \(23/100\) | 2 | 34 | 24 |

The finite maxima are recomputed in §7. Equations (8)–(9) can use the definitions alone.

### 3.4 From successive hits to iterated logarithms

Group by the original signed pair and class \(s\), ordering by increasing \(H_q\). Distinct hits in one group have distinct \(t\), because \(k\) fixes \(F(k)=2q\). There is no need for \(t\) to be monotone. For any consecutive \(d+1\) hits let \(H,H'\) be the least and greatest heights. Every corresponding \(f(t_i)\) has valuation at least \(A=\theta H^\alpha-\log_2(4U)\). By \(H\ge600U,\ M\le D\), (11) and \(\theta\ge4Dc_*\),

\[
 \log_2(4U)+M\le \log_2 H+D\le 2D c_* H^\alpha\le\theta H^\alpha/2.
\]
So \(A-m\ge\theta H^\alpha/2>0\). If \(d=0\), the constant coefficient dominates at every integral node, excluding any hit.

Otherwise the divided difference
\[
 \sum_{i=0}^{d}\frac{f(t_i)}{\prod_{j\ne i}(t_i-t_j)}
\]
has valuation exactly \(m\). On a monomial of degree \(n\) it is the degree-\(d\) coefficient of the remainder modulo the monic node polynomial, by Lagrange interpolation. This is zero for \(n<d\), one for \(n=d\), and integral for \(n>d\). Pass to the limit with these fixed distinct nodes. All contributions beyond degree \(d\) have valuation strictly greater than \(m\). Consequently at least one denominator has valuation at least \(A-m\), and some difference has \(v(t_i-t_j)\ge(A-m)/d\). Since the nodes are distinct ordinary integers, the real size of their difference is at least \(\ell^{(A-m)/d}\). The bounds for \(k\) give

\[
 H'+3\ge |k_i-k_j|\ge2^{\theta H^\alpha/(2D)}
 \ge 2^{2c_*H^\alpha},\qquad H'\ge2^{c_*H^\alpha}.
\]

The last step uses \(2^{c_*H^\alpha}\ge H\ge600\). Split the ordered list by ordinal modulo \(d\). Successive heights in each sublist obey this last inequality. It need not give \(H'\ge2^H\) in one step. In **two** steps, (11) gives
\[
 H''\ge2^{c_*\,2^{\alpha c_*H^\alpha}}\ge2^H.
\]
Taking alternate entries gives at most \(2D\) lists per pair and class, each of length at most \(1+\log^* X\) by iterating the inverse logarithm down to 1. Empty and short lists satisfy the same bound. Summing proves (9). The spare pair in (9) allows the next extension.

**Direct cross-check for the three requested primes.** One can even set \(D=1\) in the cutoff and replace \(2D\ell^2\) by \(2m_\ell\) in (9), where \(m_2=4,\ m_3=3,\ m_5=5\). This is a separate spacing argument, without claiming that every series has degree one. Group by pair and index modulo \(m_\ell\). If two successive hits have indices \(k,l\), the adjugate applied to the two integer rows \((Q_k,Q_{k-1}),(Q_l,Q_{l-1})\) and the normalized pair gives
\[
 \theta H^\alpha-\log_2(4U)\le v_\ell(Q_kQ_{l-1}-Q_lQ_{k-1})
 \le 4+v_\ell(k-l).
\]
The upper bound uses the [even and odd distance formulas](../../NormalityChecker/ComplementaryRadixBounds.lean#L773) for 2, the [ternary cross factor](../../NormalityChecker/ComplementaryRadixBounds.lean#L1435) for 3, and §2.4 for 5. The latter two give equality with \(v_\ell(k-l)\). With the new \(D=1\) in (11), \(\log_2(4U)+4\le2\log_2 H\le2c_*H^\alpha\). Thus \(H'+3\ge2^{2c_*H^\alpha}\) already for successive hits in each class. The same two-step argument applies.

### 3.5 Other primes and the numerator caveat

All noncoincident hits work for every fixed prime. The unrestricted proof also works whenever \(\ell\) divides no \(Q_t\). For odd primes the signed shift and reflection \(Q_{-t-1}=-Q_t\) give \(Q_{\ell-1-t}\equiv Q_t\bmod\ell\). Testing \(0\le t\le(\ell-1)/2\) suffices. For example 17 and 19 pass, whereas \(Q_2=7,\ Q_4=1001=7\cdot11\cdot13\).

For a coincidence at any prime, \(q=gQ_t\) and (10) give \(v_\ell(Q_t)\ge\theta H_q^\alpha-\log_2 H_q\) at each individual hit \(q_i\). Apply (11) at each \(H_{q_i}\) individually (before replacing \(H_{q_i}\ge H\)) to obtain \(v_\ell(Q_{t_i})-m\ge \theta H_{q_i}^\alpha/2\ge \theta H^\alpha/2\), using the additional pair \((1,0)\) with \(k=t\) just as above. One representative per distinct reduced Padé fraction suffices, since distinct \(t\ge1\) give distinct denominators. This includes counting only reduced hits \((P,q)=1\) and allows any uniformly bounded multiplicity at the corresponding cost. It also proves the bound for the number of **distinct** reduced fractions represented by (8).

The restriction \(\ell\nmid P\) alone gives \(v_\ell(g)=0\), which does not fix \(g\). Already at \(\ell=7\), \(19/7=38/14\) gives two nearest fractions with \(7\nmid P\), both \(C<10\). This refutes the proposed injectivity step, without refuting the asymptotic claim. At the purely 7-power denominators of Phase 64, \(19/7=133/49\) instead illustrates a repeat removed by full-base primitivity.

**Conditional obstruction.** Suppose arbitrarily large \(k\) satisfy \(v_\ell(Q_k)\ge\theta(\log_2(Q_k\sqrt k))^\alpha\). For \(1\le g\le\sqrt k\) prime to \(\ell\), \(P(gQ_k)=gE_k\) for large \(k\) by the strict error bound. Then \(\ell\nmid P(gQ_k)\) by coprimality and \(C(gQ_k)<2k/(4k+2)<1\). Taking \(X=\log_2(Q_k\sqrt k)\) gives order \(\sqrt k\) such hits above the fixed \(U=1\) cutoff, exceeding (9) since \(X=O(k\log k)\). Existence of such indices is not asserted. Thus this extension requires real control of the multipliers or an additional valuation result.

### 3.6 Payoff for pairs over all lags

Suppose \((b,30)>1\). Fix a common prime \(\ell\) and take \(\theta=v_\ell(b)/(\log_2 b)^\alpha\). For \(i\ge j^\alpha,\ j\le X\), the denominator \(q=b^j-b^i\) satisfies
\[
 (j-1)\log_2 b\le H_q<j\log_2 b,\qquad
 v_\ell(q)=i v_\ell(b)\ge\theta H_q^\alpha .
\]
The map \((i,j)\mapsto q\) is injective. The largest exponent of the **whole base** dividing \(q\) recovers \(i\), then \(q+b^i\) recovers \(j\). Apply (9) with \(X\log_2 b\) in place of \(X\). Uniformly for real \(U\ge1\) there are
\[
 O_{b,\alpha}\big(U\log(2U)(1+\log^* X)\big)
\]
pairs with \(j\ge1+C_0 U\log_2(2U)/\log_2 b\) and \(L_e(i,j)\ge j-\log_b U\), by (5). The same count holds with the word condition replaced by \(C(q)\le U\). For fixed integer deficit \(d_0\ge0\) take \(U=b^{d_0}\) and absorb the finitely many early pairs to obtain \(O_{b,\alpha,d_0}(1+\log^* X)\) through \(X\) for \(L_e(i,j)\ge j-d_0\). For varying \(U\) the trivial early cost is \(O_{b,\alpha}((U\log(2U))^2)\), not a single initial interval of shifts. At \(\alpha=1\) the pair condition is empty, though B3 itself is substantive. Replacing \(j^\alpha\) by \(\lambda j^\alpha\), \(\lambda>0\), simply multiplies \(\theta\) by \(\lambda\). The other-prime qualifications in §3.5 carry over.

GF-550 fixes \(s\) in \(q=sb^n\). Applying it separately with \(s=b^r-1\) does not sum uniformly over \(r\). Here every lag enters the same coordinate lists. This is useful even for deficits beyond B2 and for odd bases such as 3 and 5. A first-repeat statistic alone records only the earliest second start. Even the elementary determinant spacing for distinct fractions at two qualifying pairs with \(j'\ge j\) gives only
\(b^{\min(i,i')}\le |Pq'-P'q|\le U(q'/q+q/q')\le 4Ub^{j'-j}\)
using \(q=b^j-b^i\ge\tfrac12 b^j\) (since \(b\ge2, i<j\)) and \(q'<b^{j'}\). This provides an additive gap of order \(j^\alpha\) at fixed \(U\), with repeated fractions still to handle. The iterated-logarithm count uses the Padé indices and local divisibility.

For a purely combinatorial comparison, define \(f_0=0,\ f_1=01,\ f_{n+1}=f_nf_{n-1}\) and \(F_n=|f_n|\). The limit word is aperiodic since the fraction of ones in these prefixes tends to the irrational limit of \(F_{n-2}/F_n\). For \(n\ge1\) the products \(f_nf_{n-1}\) and \(f_{n-1}f_n\) agree through all but their last two letters, by induction after removing the common prefix \(f_{n-1}\) in the step from \(n-1\) to \(n\). Both products occur at shifts 0 and \(F_n\) in \(f_{n+2}=f_nf_{n-1}f_n\). Thus \(L(i,i+F_n)\ge i+F_n\) for \(2i\le F_{n-1}-2\). For fixed \(0<\alpha<1\), imposing \(i\ge(2F_n)^\alpha\) still leaves order \(F_n\) such pairs with \(j\le2F_n\) and \(i\ge j^\alpha\). Aperiodicity alone permits far more pairs than (9).

## 4. Literature and priority audit

**External input for comparison only.** Checked 2026-12-13. The question was whether a known approximation theorem for \(e\) already gives a positive half-integer-scale floor for all denominators with this 2-part, or a uniform count at valuation \(\gg(\log q)^\alpha\), hence a statement about *all* long pairs with a moving first start. I searched the public web, arXiv versions, publisher and author copies, Numdam and DLMF. A second pass by the same searcher followed Davis's references and citing papers, the leaping-convergent bibliography, Sondow's conjecture and the bibliography of Bugeaud–Kim. Search terms included “restricted rationals”, “smooth denominators”, “S-parts”, “p-adic convergents of e”, “Bessel polynomials Padé”, “leaping convergents”, “decimal runs”, “digit changes”, “return time”, “initial non-repetitive complexity”, “approximation rationnelle de l'exponentielle”, “dénominateurs puissances de 2”, “Irrationalitätsmaße”, “Kettenbruch”, “Näherungsbrüche” and “Teilbarkeit”. This was a bounded search without exhaustive MathSciNet or zbMATH coverage.

### Approximation and recurrence

* C. S. Davis, [*Rational approximations to e*](https://doi.org/10.1017/S1446788700021480), J. Austral. Math. Soc. A **25** (1978), 497–502, [Theorem 1, p. 498, proof p. 501](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0A59D34AF70DE5ED9A5F3FB1E3703976/S1446788700021480a.pdf/div-class-title-rational-approximations-to-span-class-italic-e-span-div.pdf#page=2). The two inequalities with \(1/2\pm\epsilon\) give \(\liminf C(q)\log q/\log\log q=1/2\) over unrestricted denominators. This is stronger than (10) for the basic size of the gcd. Combined with (5) it gives \(L_e(i,j)<j+\log_b j-\log_b\log j+O_b(1)\) uniformly, including \(i=0\). Its lower bound for \(C(q)\) tends to zero. The fixed positive floors on the restricted set and the B3 count require additional information.
* K. Mahler, [*On rational approximations of the exponential function at rational points*](https://doi.org/10.1017/S0004972700041010), Bull. Austral. Math. Soc. **10** (1974), 325–335, p. 325, gives the effective \(2+\delta\) comparison at positive rational exponents and documents J. Popken, Math. Z. **29** (1929), 525–541, and Mahler, J. reine angew. Math. **166** (1932), 118–150. Davis p. 498 attributes the unrestricted order up to constants to P. Bundschuh, *Irrationalitätsmaße für* \(e^a\), Math. Ann. **192** (1971), 229–242. For these older German sources I checked the attribution through later papers, without verifying their entire original statements. The broader [Fischler–Rivoal manuscript](https://rivoal.perso.math.cnrs.fr/articles/Eexponent.pdf#page=2), 3 July 2025, Theorem 1, p. 2, gives the \(2+\epsilon\) lower bound for irrational values of rational-coefficient E-functions at rational arguments. These exponent estimates alone do not distinguish (8).
* C. Elsner, T. Komatsu and I. Shiokawa, [*Approximation of values of hypergeometric functions by restricted rationals*](https://www.numdam.org/item/10.5802/jtnb.593.pdf#page=2), J. Théor. Nombres Bordeaux **19** (2007), 393–404, p. 394 (1.2)–(1.3), give the leaping-convergent recurrence. Their \(s=1\) rows are \(E_k,Q_k\) here. Their Theorems 1.1–1.3, p. 397, impose square conditions on pairs for hyperbolic functions. See also [*On convergents formed from Diophantine equations*](https://hrcak.srce.hr/file/68577#page=2), Glasnik Mat. **44** (2009), 267–284, p. 268, and [Komatsu's Kyoto proceedings](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1319-12.pdf), RIMS Kôkyûroku **1319** (2003), 85–94, for the arithmetic context. The recurrence and special-function encoding are **known after translation of notation**. In [DLMF 18.34.1](https://dlmf.nist.gov/18.34.E1), \(y_k(-2;2)=S(k)=(-1)^k Q_k\) by expansion of the terminating series.
* J. Sondow, [arXiv:0704.1282v2](https://arxiv.org/pdf/0704.1282v2#page=2), Theorem 1, p. 2, gives \(|e-p/q|>1/(S_0(q)+1)!\) for \(q>1\), where \(S_0(q)\) is the least \(n\) with \(q\mid n!\). On \(q=2^m\), \(S_0(q)\ge m\), so the resulting lower bound on \(C(q)\) tends to zero. B. C. Berndt, S. Kim and A. Zaharescu, [Adv. Math. **248** (2013), 1298–1331](https://doi.org/10.1016/j.aim.2013.08.010), use \(p\)-adic properties of convergents in resolving coincidences with Taylor sums. I checked the [abstract and bibliographic record](https://experts.illinois.edu/en/publications/diophantine-approximation-of-the-exponential-function-and-sondows/) and its follow-up, without a full-text audit of the 2013 paper.
* The closest interpolation precedent located is V. Paşol and A. Zaharescu, [*Sondow's conjecture, convergents to e, and p-adic analytic functions*](https://doi.org/10.1007/s00209-019-02303-y), Math. Z. **292** (2019), 499–511, [§§2, 4.2–4.3, pp. 501–502, 507–508](https://www.academia.edu/129166500/Sondow_s_conjecture_convergents_to_e_and_p_adic_analytic_functions). Their \(q_0=0,q_1=1\) convention gives \(Q_k=q_{3k-1}\) for \(k\ge1\), so the even and odd \(k\) subsequences are \(f_1(u)=q_{6u-1}\) and \(f_{-2}(u)=q_{6u+2}\). They derive local analyticity at odd primes and finiteness of zeros for their functions. Local analyticity of fixed linear combinations on parity classes follows. Their Strassmann discussion is a real overlap. A uniform bound on the last minimal coefficient as the pair varies and a height count such as (9) still need an argument. The present proof gives both explicitly and includes 2.
* Y. Bugeaud and J.-H. Evertse, [arXiv:1611.00485v1](https://arxiv.org/pdf/1611.00485v1), (1.1), p. 1 and Theorem 1.1, p. 3, [Mathematika **63** (2017), 840–851](https://doi.org/10.1112/S0025579317000298), study \(S\)-parts in nondegenerate linear recurrences with fixed coefficients. Our \(4k+2\) varies and the denominators grow faster than exponentially, ruling out any such fixed-coefficient recurrence. Smoothness of the entire denominator is also stronger than a single large part with arbitrary cofactor. Algebraic-number approximation with restricted denominators cannot be applied by treating \(e\) as algebraic.

### Repetitions, digit changes and word complexity

* B. Adamczewski, [arXiv:1205.0961v1](https://arxiv.org/pdf/1205.0961v1#page=3), Theorem 1 and Corollary 2, p. 3, gives \(p(n)-n\to\infty\) in every base for irrationality exponent 2, in particular for \(e\). Here \(p(n)\) counts **distinct** length-\(n\) factors of the whole word.
* Y. Bugeaud and D. H. Kim, [arXiv:1510.00282v1](https://arxiv.org/pdf/1510.00282v1#page=4), Theorems 1.4–1.5, p. 4, give lower bounds \(9/8,8/7\) for \(\liminf,\limsup\) of \(p(n)/n\) for \(e\). Their [arXiv:2510.02059v2](https://arxiv.org/pdf/2510.02059v2#page=3), 20 April 2026, Theorem 1.4, p. 3, improves these to \(8/7,(1+\sqrt2)/2\) at exponent 2. [Math. Scand. **132** (2026), 319–333](https://journals.msp.org/mscand/article/view/2982) confirms publication and DOI. The theorem numbering and constants here were checked in v2. The journal PDFs require a subscription.
* In the latter paper, pp. 3–4, \(r(n)=n+\min\{j:\exists i<j,\ L_x(i,j)\ge n\}\). Thus \(r(n)-n\) is exactly the initial non-repetitive complexity of [Nicholson–Rampersad, arXiv:1507.08206v3](https://arxiv.org/pdf/1507.08206v3#page=2), p. 2. Bugeaud–Kim's [arXiv:1510.00279v3](https://arxiv.org/pdf/1510.00279v3#page=9), Theorem 4.2, p. 9, gives \(\mu\ge\mathrm{rep}/(\mathrm{rep}-1)\) for non-eventually-periodic digit words, hence \(\liminf r(n)/n\ge2\) for \(e\). This is an asymptotic ratio for the first return. B2 is an additive exclusion for every qualifying pair and retains a strip, so it does not supply an unrestricted additive improvement for \(r(n)\) or a new lower bound for \(p(n)\). H. Kaneko, [*On the binary digits of algebraic numbers*](https://doi.org/10.1017/S1446788710001503), J. Aust. Math. Soc. **89** (2010), 233–244, Theorem 1.1, requires algebraicity and a polynomial coefficient condition. Its binary digit-change result has a different domain. Decimal run data and the fixed-period arithmetic in GF-547 also concern fewer pairs.

**Priority verdict.** The classical recurrence, rational approximation via repeated words, dyadic linear estimate in isolation, and odd-prime analytic interpolation have precedents. The results above strengthen the repository's fixed-multiplier conclusions by an explicit finite interface, simultaneous variable-lag exclusion and one height count over arbitrary cofactors. For those combined statements the comparison found **partial or adjacent results only**. Neither the searches nor the proofs establish historical priority. In particular I have not ruled out another formulation in older congruence literature or in the inaccessible full texts.

## 5. Wave III Lean 4 blueprint

This is a proposed file `NormalityChecker/Phase65EulerVariableLags.lean`, with **no** new declaration or build claimed. Follow the existing module layout and use `import all` for files whose private helpers are required, as in [Phase64DecimalEuler](../../NormalityChecker/Phase64DecimalEuler.lean#L1). An ordinary import alone does not make private declarations a public API.

~~~lean
module
public import NormalityChecker.Phase64DecimalEuler
import all NormalityChecker.Phase64DecimalEuler
import all NormalityChecker.ComplementaryRadixBounds
import all NormalityChecker.ClassicalDigitObstructions
import all NormalityChecker.GlobalArithmeticBounds
import all NormalityChecker.Phase63DoublingWindowDiscrepancy

@[expose] public section
namespace NormalityChecker.Phase65EulerVariableLags
open GlobalArithmeticBounds ClassicalDigitObstructions ComplementaryRadixBounds
open Phase64DecimalEuler SimpleNormalityKernel Phase63DoublingWindowDiscrepancy
local notation "D" => padeDenominator
~~~

A proposed first statement, with a natural exponent and real division, is

~~~lean
theorem euler_general_floor {B q H v J : ℕ}
    (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ q)
    (hq : 7 ≤ q) (hH : 4*q ≤ 2^(H-1)) (hd : 2^v ∣ q)
    (hv : 8 ≤ v) (hn : 129*(4*H+3) < 2^v) (hs : 8*H^2 < 2^(v-8))
    (hJ : 260 ≤ J) (hD : D (J+1) ≤ q) :
    (B : ℝ)/2 - 64*(129 : ℝ)^2/((J : ℝ)+1) ≤
      (q : ℝ) * distInt ((q : ℝ) * Real.exp 1)
~~~

1. Prove `∀ k : ℕ, 0 < k → D k ≤ 4*q → k ≤ H`. Use [`pade_lower_bound (k-1)`](../../NormalityChecker/ComplementaryRadixBounds.lean#L933), `Nat.sub_add_cancel` and `Nat.pow_le_pow_iff_right`. Derive `0 < H` from `hq,hH` before undoing subtraction. The nearby `pade_index_bound` instead takes `D k ≤ 4 * 2^n` and gives `k ≤ n+3`.
2. Follow [`evenFloor`](../../NormalityChecker/Phase64DecimalEuler.lean#L1203) starting at `distInt_eq_abs_integer`. In the counterexample branch obtain `hs' : (q : ℝ)*|(q : ℝ)*Real.exp 1-p| ≤ 129`. Call [`noCoincidence`](../../NormalityChecker/Phase64DecimalEuler.lean#L1043) with `n := v` and the bound in step 1 for its `hg`. Supply this for every `i ≥ J` to `pade_general_half_integer (U := 129)`. Destructure as `⟨t,a,h,ht,ha,hh,hpar,hl,hu,hcoord,herr⟩`. Convert `hl` to `D (t+1) ≤ 4*q` by clearing 4 and `exact_mod_cast`.
3. Use `coordinates (B := B) (n := v) (k := t+1)` with `hb := by omega`, `h₁₀ := by intro h; omega`, and `hg` by monotonicity. Its last argument is `by rw [form, padePrevious_step]; exact hcoord.symm` in Lean syntax. Keep the sign `(-1 : ℝ)^t` until taking absolute values. Bound the error by `div_le_div_of_nonneg_left` using `J ≤ t` and apply `abs_sub_abs_le_abs_sub` as in `evenFloor`. No `growth`, filter, decimal congruences or Jacobi argument is needed.
4. For a low-risk linear version, prove `2 ^ multiplicity 2 (eulerEvenDenominator t) ≤ 8*(t+2)` for `0 < t`. In the even branch split `t % 4`, factor off the integer with multiplicity one, then use `Nat.le_of_dvd` on the remaining 2-part. Reuse the proof of [`pade_adjacent_power_two_bound`](../../NormalityChecker/ComplementaryRadixBounds.lean#L1895) through `hr`, replacing its last bound by `16*(t+2)`. Mirror [`handBound`](../../NormalityChecker/Phase64DecimalEuler.lean#L984) with `2^(v-8) ≤ 16*(k+1)` and keep the first two branches of `coordinates`. This gives the \(4096(H+1)\) version with the original error. To reach (4), use `2^(v+1) ∣ form a h k`, bound the scalar's multiplicity by 1 or 2 or 0 as in §1.3, use the sharper product-size positivity argument in place of `positiveCoord`, and **do not reuse `Phase64DecimalEuler.noCoincidence` linearly** (it discards one factor of \(g\ge 2^v\) and fails on \(A_B(K+1)<2^v\le(B/2)(4K+3)\)); instead prove the quadratic Eq. (1) coincidence lemma directly (`2^(2*v) > (B/2)*(4*K+3)` for `U := (B : ℝ)/2`). A bound `∀ k > 0, D k ≤ 4*q → k ≤ H` as a parameter allows either \(K\) or \(H\). Also import/open only `Phase63DoublingWindowDiscrepancy (distInt_le_integer)` to avoid a private `hits` name collision with `Phase64DecimalEuler.lean`. (Minor findings m1–m3 and Nit n3 from `r1-e2-euler-lags-review-neon.md` have been incorporated into this note without altering the verified script.)
5. State the word lemma with `wordAt b L x i = wordAt b L x j`, `2 ≤ b`, `i < j`, and conclusion `(b : ℝ)^L * distInt (((b^j-b^i : ℕ) : ℝ)*x) < 1`. The [definition](../../NormalityChecker/SimpleNormalityKernel.lean#L65), `shift_bounds` and `Nat.floor_eq_iff` give the two half-open bounds. Subtract the floors of the original shifts as the integer witness to [`distInt_le_integer`](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean#L225). Justify `Nat.cast_sub` with power monotonicity. For digitwise hypotheses, induct on `L` using [`word_append`](../../NormalityChecker/ComplementaryRadixBounds.lean#L236) and `wordAt_lt` at length zero.
6. Specialize to `L := j-c` with `c ≤ j`. Multiply the strict inequality by `q` and use `q < b^j`, `pow_add` and `j-c+c=j`. The finite exclusion hypothesis is `(b : ℝ)^c ≤ (B : ℝ)/2 - 64*(129 : ℝ)^2/((J : ℝ)+1)` for (3). Obtain `2^(i*w) ∣ b^j-b^i` from `2^w ∣ b` by factoring `b^i*(b^(j-i)-1)`. This avoids logarithms, limits and a longest-match definition in the first formal target.

## 6. Wave IV record correction

The [original §4, lines 95–104](../phase64/w1-e2-euler-allbases-astra.md#L95-L104) has the correct grouping at lines 97–99 and the correct first-occurrence test at 101. **Line 103 still fails** [R1-E2, M1 and m1](../phase64/r1-e2-euler-allbases-review-opus.md#major). The headline and [GF-550's count and scope](../../docs/registry/GF.toml#L8514-L8515) already carry the safe bound. For fixed \(q_n=sb^n\) the size \(\log\log(2q_{n_0})\) has order \(\log(2+n_0)\), up to additive constants and for large \(n_0\). Calling this second expression looser obscured a lost logarithm. A repeat \(n_0+\delta\) costs \(b^{2\delta}C_{n_0}\), so the bound from §1 of that note gives no smaller order.

**Suggested verbatim replacement of the paragraph at line 103** (the historical files are untouched in this lane).

> At fixed \(U\), every repeat of a first coincident shift \(n_0\) satisfies \(b^{2(n-n_0)}C_{n_0}\le U\). By (2) this gives \(n-n_0=O_{b,s,U}(\log(2+n_0))\), since \(q_{n_0}=sb^{n_0}\). Within each of finitely many lists of first occurrences, exponential spacing eventually at least doubles \(\log(2+n_0)\). Their total cost through \(X\) is therefore \(O_{b,s,U}(\log(2+X))\). This is the unrestricted bound for arbitrary bases at fixed \(U\). The uniform \(O_{b,s}(U\log(2U)(1+\log^* X))\) bound holds for primitive shifts \(b\nmid P_n\) in every base, with \(n=0\) always addable at cost one, and for all shifts when \(\gcd(b,30)>1\). **Open.** For bases prime to 30 the unrestricted \(O_{b,s,U}(1+\log\log(3+X))\) estimate is not established by this argument.

Keep the existing general-base loss in Phase 64 §5. If editing the registry summary, qualify its fixed-center sentence as well. The [actual §5](../phase64/w1-e2-euler-allbases-astra.md#5-auditing-the-center-and-its-fibers) proves the fixed-center iterated-logarithm bound for \((b,30)>1\) and \(O_{b,H}(\log(2+X))\) in general. The criterion for primitivity in that note concerns shifts along a single fixed multiplier. It cannot remove the collision in §3.5 here.

## 7. Finite verification and limits

**Finite certificate.** The Opus draft (44,671 bytes, SHA-256 `bc66427c60954e2f07a4fc5bae9ab84a5f50850ed41f8e11d97f5095c5eabfe0`) first reproduced in both modes. Its assertions of small \(C(q)\) in two families compared a lower endpoint with an upper target. The current [script](../../scripts/phase65_w1_e2_euler_lags_opus.py) compares the upper endpoint, verifies decimal floors from both endpoints, tests the signs and coordinates by inversion and checks the Phase 64 repeat examples for nearestness. It also checks the 5-adic seed and cycle, both interpolation columns through the cutoff, and the target-specific cuts. Failures raise exceptions under either interpreter mode.

The enclosure is \(A/m!<e<(A+1)/m!\) from the factorial series through \(m=4000\) (400 for small boxes). Its tail after multiplication by \(m!\) is bounded by \(\sum_{s\ge1}(m+1)^{-s}=1/m<1\). Nearest-integer and sign intervals are checked before the absolute value. Digit extraction requires equal scaled floors at both endpoints.

* [A–D] The recurrence is stored through 2600, the determinant through \(k=2599\), signed errors through 400, and interleaved valuations for \(1\le t<2600\). Equality in \(2^{v_2(V_t)}\le8(t+2)\) occurs there at \(t=2^m-2\) for \(2\le m\le11\). The form sweep covers 415,004 positive even forms, including multiplicities, with \(5\le k<2599,\ a>0,\ 1\le a|h|\le40\). It is separate from the complete modular reduction in §1.3. At \(q=2^{4001}-2^{100}\) and \(2^{6400}-2^{100}\) the certified floors from (4) are \(747/742\) and \(1241/1234\), respectively.
* [E] For (7), \(j_0\) is the least \(j\) with \(b^{j-1}\ge Q_{128}\). Entries give the least \(i\) passing at least one of the prime cuts, independently of the size check. The larger (3) thresholds in stdout use an upper bound from 64-factor products. They are labelled as bounds.

| Base | \(j_0\) | \(i\) at \(j=10^3\) | \(i\) at \(10^4\) | \(i\) at \(10^5\) |
|---|---|---|---|---|
| 2 | 969 | 11 | 13 | 16 |
| 4 | 485 | 6 | 7 | 9 |
| 6 | 376 | 6 | 8 | 9 |
| 10 | 293 | 4 | 5 | 7 |

* [F] Each of bases \(2,4,6,10\) uses 2520 digits, all 720,600 pairs through \(j=1200\), with a mismatch before truncation for each. The only \(L\ge j\) in these data is binary \((i,j,L)=(0,3,4)\). Binary \((5,6,5)\) has \(q=32\) and \(C(32)\) rounded down to six places is \(0.479407\). These illustrate the boundary. The direct distance comparison checks 7,320 pairs through \(j=60\), and the period equivalence is tested through \(j=80,\ 0\le c\le\min(j,2)\).
* [G] All residue classes for the determinant maxima in §3.3 are checked. The prime-unit test covers primes through 400. For the direct spacing proof all same-class distinct index pairs through 200 are tested, 4,900 at 2, 6,567 at 3 and 3,900 at 5. The Fibonacci prefix identity and both occurrences are checked for \(1\le n\le15\). The 12 sample pairs over all classes for each of \(2,3,5\) have maximum observed degree 1. Only the proved bound \(D\) is used in (9). The integer scale and signed-pair checks cover respectively \(1\le U\le256\) and \(1\le U\le1024\). At \(i^2\ge j,\ L\ge j\), the Fibonacci word beginning `01001` gives 112, 212, 556 pairs through \(j=300,600,1200\), while binary \(e\) gives zero at each cutoff. This is a finite comparison only.

### Reproduction receipt

Windows 11 AMD64, CPython 3.13.13, from the worktree root, no input files besides the verifier and no random sampling.

~~~powershell
python -I -B scripts/phase65_w1_e2_euler_lags_opus.py
python -I -B -O scripts/phase65_w1_e2_euler_lags_opus.py
~~~

Both exit codes were 0. Each stderr had 0 bytes. The captured raw stdout streams were byte-identical, 13,693 ASCII bytes, 157 LF, zero CR. Each reported 5,145,940 successful calls to `check` after the embedded source audit. The count includes repeated invariant checks. The two runs took 23,652 and 23,576 ms respectively when launched concurrently.

| Object | SHA-256 |
|---|---|
| Verifier, 49,981 bytes, unchanged before and after both runs | `9614e97e10b77d94880fd7eea2722f3e8a1d36f792ef1f05731259fffaf80a0f` |
| Raw stdout, either mode | `5b5095bff4b12236faecdc9350f0ffeaac1507306fe0d9f2b5df6710a3890ef2` |
| Empty stderr | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| This note, 51,345 bytes, normalized as below | `513a3e3cb1008308fd46b19732938490ab4e911fba0fe9942936984fc7c5d727` |

To avoid a self-referential digest, replace the 64 hexadecimal digits of the last cell by 64 ASCII zeroes before hashing the note as raw UTF-8. The accompanying handoff gives the final unmodified file SHA-256. A separate AST walk found zero float or complex literals or constructors, zero `ast.Div` and zero `ast.Assert` in the verifier. Both files use LF only, without a BOM.

This is a research note and self-audit of the proofs and revised script. No Lean statement, registry entry or benchmark status changed. The results do not establish digit frequencies, normality of BC-16, or the outstanding OB-15 and OB-16 conclusions. Cross-model review is not independent human peer review.
