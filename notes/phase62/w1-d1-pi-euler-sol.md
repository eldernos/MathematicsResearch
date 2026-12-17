# Rounded numerator classes for π and first-hit carries for e

Phase 62 Wave I, W1-D1-PiEuler. Scope BC-08, BC-16, BA-278, and BA-285.

**Open.** The work below gives no change to the classical digit-distribution ledger. For π, a positive upper share of each rounded numerator parity on the same even rows would give simultaneous escape from all fifteen hexadecimal modes. A narrower class on those rows certifies ordinary hexadecimal digit 1. For e, the signed Euler and factorial intervals count the possible successor carries after the actual first hit. A positive lower share of disjoint edges with zero possible carries would improve the discrepancy coefficient. Both unbounded estimates remain open.

## π · Disjoint numerator classes

**External input.** Use the BBP and Machin identities and their signed tail bounds as in [Phase 61, §§1 and 3](../phase61/w1-c-pi-machin-sol.md#1-conventions-and-inputs). The two-sided approximation inequalities also hold for the [strengthened BA-278 control](../phase61/w1-c-pi-machin-sol.md#5-the-same-ba-278-family-satisfies-all-two-sided-bounds).

**Paper proof.** Let \(B=16\), \(H_n=\sum_{j=0}^n B^{n-j}c_j\) be the BBP head, and \(T_n\) the unadjusted lower Machin truncation at the same start \(n\). Here \(c_j=4/(8j+1)-2/(8j+4)-1/(8j+5)-1/(8j+6)\). Let \(E_n\) be the odd least common multiple of the reduced BBP slot denominators through \(n\), and \(A_n=E_n H_n\). Put \(r_n=\lfloor H_n+1/2\rfloor\), \(m_n=\lfloor B^n\pi+1/2\rfloor\), \(e_n=B^n\pi-m_n\), and \(\chi_n=m_n-r_n\). The positive BBP tail is less than \(\beta_n=1/[64(n+1)^2]\), so \(\chi_n\in\{0,1\}\). Let \(d_n=r_n-Br_{n-1}\) and \(g_n=m_n-Bm_{n-1}\).

For integer \(-7\le h\le7\), define \(z_j=e_j-h/15\) and \(w_j=\operatorname{sgn}z_j\). Use the absolute Machin enclosure for \(B^j\pi\) at start \(j\), refining the truncation when it straddles a rounding boundary or \(m_j+h/15\), to certify \(m_j\) and \(w_j\). Irrationality ensures termination at every fixed \(j,h\). Since \(|z_n|\le29/30<1\) and \(16z_{n-1}=g_n-h+z_n\), the sign of \(z_{n-1}\) agrees with that of \(g_n-h\) whenever \(g_n\ne h\). The corrected score is pointwise nonnegative.

\[
 w_{n-1}(d_n-h)+w_{n-1}\chi_n-16w_{n-1}\chi_{n-1}
   = |g_n-h| .
\tag{P1}
\]

In a sum over any selected rows the orientation multiplies both endpoint corrections. Each correction is charged even when the other edge at its crossing is outside the cut. On even \(n\), the pairs \((n-1,n)\) are disjoint, so a crossing row is charged at most once. The number of selected pairs touching a crossing is \(o(N)\) through \(N\). [Phase 61 crossing bounds](../phase61/w1-c-pi-machin-sol.md#4-weighted-escape-and-digit-clearance)

Put \(a_n=A_n\bmod2E_n\) with least nonnegative representative. Rounding commutes with translation by an even integer. Hence \(d_n\equiv r_n\equiv1\pmod2\) exactly on the class

\[
 E_n\le 2a_n<3E_n .
\tag{P2}
\]

For each \(h\), select the class opposite to \(h\bmod2\) on the even rows. On its crossing-free pairs (P1) is at least 1. Let \(O(N)\) count even rows in (P2) and \(V(N)=\lfloor N/2\rfloor-O(N)\). If \(X(N)\) counts even pairs touching a crossing, the corrected sums over all fifteen opposing classes are at least \(\min(O(N),V(N))-X(N)\). For the BBP counts themselves,

\[
 A_0(0,N)\ge O(N),\qquad
 \min_{-7\le h\le7}A_h(0,N)\ge \min(O(N),V(N)),
 \qquad A_h(0,N)=\#\{1\le n\le N:d_n\ne h\}.
\tag{P3}
\]

A candidate inequality for larger Hail runs is \(8\min(O(N),V(N))\ge N\) on an unbounded set of \(N\). By the radix equivalences this would give \(D^-(\pi;16)<1\) and \(D^-(\pi;2)<1\). The weaker \(8O(N)\ge N\) on an unbounded set suffices for the binary conclusion. [Phase 60 radix equivalences](../phase60/w1-e-direct-pie-astra.md#2-which-radix-does-the-statistic-detect)

For a specified ordinary digit, take the guarded class of \(L_n=A_n\bmod16E_n\) given by

\[
 9E_n\le 8L_n\le 11E_n .
\tag{P4}
\]

The residue of \(H_n\) modulo 16 is in \([1+1/8,1+3/8]\). Adding the BBP tail stays in the same floor and rounding cells, so the digit is 1, \(\chi_n=0\), and \(d_n=1\). A crossing at \(n-1\) would force \(d_n=8\), so \(\chi_{n-1}=0\) too. In (P1) at \(h=0\) the orientation is positive since \(g_n=1\). Infinitely many even rows in (P4) would give recurrence of ordinary hexadecimal 1 and of ordinary base-four 1 at the corresponding positions \(2n\). With \(k_j={\bf1}_{e_j<0}\), the unwrapped general ordinary digit formula is \(u_n = d_n+\chi_n-16\chi_{n-1}-k_n+16k_{n-1}\) (exact as integers, since \(k_{n-1}-\chi_{n-1}\) cancels the integer carry shift).

### What the raw residues determine

**Paper proof.** Let \(P_n\) be the product of primes in \((3n,4n]\) and primes \(1\bmod4\) in \((4n+3,8n]\). The protected-prime argument gives \(P_n\mid E_n\) for large \(n\). A rowwise obstruction holds with \(A_n\bmod16\) and all the individual protected prime residues fixed. Choose the largest \(r\ge1\) with \(3^{2r}\le8n+1\). At row \(j=(3^{2r}-1)/8\) the denominator \(8j+1\) contributes \(3^{2r}\) to \(E_n\), since the other three denominators have 3-adic valuations at most 1. Hence \(E_n/P_n\ge3^{2r}>(8n+1)/9\). The compatible residues of \(A_n\) modulo \(16E_n\) form one mesh of spacing \(16P_n\). For sufficiently large \(n\) that spacing is less than \(E_n/4\), so the mesh hits every interval \([(d+1/8)E_n,(d+3/8)E_n]\) for \(0\le d\le15\). The protected prime residues and the raw class modulo 16 therefore permit every guarded digit cell on an individual row. Absolute Machin clearance and BBP recursion impose additional conditions on the literal sequence. [Phase 61 protected primes](../phase61/w1-c-pi-machin-sol.md#3-raw-rationals-and-the-unadjusted-origin)

On the strengthened BA-278 orbit the signed increments \(d_n\) are eventually in \(\{0,8\}\), and the ordinary digits are in \(\{0,8\}\). Both the odd count and the guarded digit-1 count are bounded, including for the congruence-preserving factor-16 splice. That orbit therefore fails both proposed density inequalities and unbounded guarded recurrence. It satisfies (P1) using its own absolute phases and the same crossing corrections. The unadjusted literal Machin intervals fail its absolute origin test even when the raw mod-16 congruence survives. Thus the control tests the sufficiency of the two-sided bounds and the protected numerator data without supplying literal Machin clearance.

## e · The integer window after a first hit

**External input.** Use Euler's continued fraction \(e=[2;1,2,1,1,4,1,\ldots,1,2k,1,\ldots]\). [Source cited in Phase 61](../phase61/w2-ex-phiquad-bdh-astra.md#4-euler-labels-and-literal-signed-edges)

**Paper proof.** Write the convergents as \(h_i/q_i\), \(a=b-1\), \(s=1/(b+1)\), \(Q_j=ab^j\), and \(\gamma_j=bs\,b^{-(1-\delta)j}\) for \(0<\delta\le1/8\). Grouping the three convergent steps gives denominators \((D_{m+1}-D_m)/2,(D_{m+1}+D_m)/2,D_{m+1}\) at \(3m-1,3m,3m+1\), with \(D_0=D_1=1\) and \(D_{m+1}=(4m+2)D_m+D_{m-1}\). The Phase 60 chain starts at \(\lceil(\log N)^2\rceil\), uses \(K=\lfloor\log_b(sN/(\log N)^3)\rfloor-1\), and stops at the first restart at least \(N-1\). [Phase 60 signed refinement](../phase60/w1-e-direct-pie-astra.md#4-a-signed-flag-for-every-euler-arrival)

**Paper proof.** Let \(u\to v\) be an actual greedy edge with both ends departures, first hit \(t=t(u)\), and \(v=t+K\). Set \(D=b^{v-u}\), \(W=b^K\). Certify the nearest integer \(m_u\) and orientation \(\epsilon=\operatorname{sgn}(Q_ue-m_u)\). In oriented successor units put \(Y=\epsilon(Q_ve-Dm_u)\). When \(t>u\), the first-hit condition is exactly \(sW\le Y<bsW\). The unwrapped magnitude before the hit is less than \(s\), so one multiplication puts it below \(bs=1-s\). Its distance from the integer reaches \(s\) precisely when that unwrapped magnitude reaches \(s\). Conversely, the stated band puts all earlier magnitudes below \(s\). When \(t=u\) the band is \([sW,W/2]\).

At each endpoint \(j\in\{u,v\}\), take the two consecutive refined Euler columns at \(k+4,k+5\), where \(q_k\le b^{(1-\delta/2)j}<q_{k+1}\). For each column the signed numerator in successor units is

\[
 \epsilon(Q_vh_i-Dm_uq_i).
\tag{E1}
\]

At \(u\) this is \(D\) times the oriented departure numerator. At \(v\) it has the desired scale with the same anchored integer \(Dm_u\). Dividing by the respective denominators gives an interval of width \(Q_v/(q_iq_{i+1})\) by the adjacent determinant. Intersect both intervals with the enclosure from the factorial truncation \(S_m=A_m/m!\), \(A_0=1\), \(A_m=mA_{m-1}+1\). The tail \(0<e-S_m<1/m!\) for \(m\ge1\) follows by bounding the scaled terms by \((m+1)^{-j}\) for \(j\ge1\). It gives the following signed endpoints, ordered by \(\epsilon\).

\[
 \frac{\epsilon(Q_v A_m-Dm_u m!)}{m!},\qquad
 \frac{\epsilon(Q_v A_m-Dm_u m!+Q_v)}{m!}.
\tag{E2}
\]

Intersect with the first-hit band and \(Y<D\gamma_u\) to obtain \(I\). For large departures, \(\gamma_v<1/2\). A double exception is feasible within these intervals exactly when an integer \(c\) has \(I\cap(c-\gamma_v,c+\gamma_v)\ne\varnothing\). The moving integer then has \(m_v=Dm_u+\epsilon c\), with \(Y-c=\epsilon(Q_ve-m_v)\) for the actual value if the double exception holds. For nonempty \(I\) with infimum \(\ell\) and supremum \(U\), the count is

\[
 \max\{0,\ \lceil U+\gamma_v\rceil-\lfloor\ell-\gamma_v\rfloor-1\}.
\tag{E3}
\]

An empty \(I\) gives zero. Both inequalities on \(c\) are strict because the successor exception is strict. They apply whether the endpoints of \(I\) are included or excluded. A closed outer interval gives an upper bound on the count, so the rule can reject an edge without knowing \(m_v\). At \(b=2,\delta=1/8\), rational lower and upper bounds for \(\gamma_j\) are \((2/3)2^{-\lceil7j/8\rceil}\) and \((2/3)2^{-\lfloor7j/8\rfloor}\).

For example, let \(r\) be the least nonnegative residue of \(\epsilon Q_vA_m\) modulo \(m!\). The integer anchor in (E2) cancels in this residue. One sufficient numerator inequality at an actual successor is

\[
 m!\gamma_v\le r+\min(0,\epsilon Q_v),\qquad
 r+\max(0,\epsilon Q_v)\le m!(1-\gamma_v).
\tag{E4}
\]

After dividing by \(m!\), the whole signed factorial interval stays between two integers and at least \(\gamma_v\) from each. The mixed rule can exclude a carry even when (E4) fails, by clipping the interval before applying (E3).

**Conditional.** Let \(J\) be the number of departures on a complete horizon \(N\), \(R_J\) the number of rejected consecutive departure edges \(u\to v\), and \(\theta\) the exceptional-departure share; the discrepancy coefficient below refers to \(\liminf_{N\to\infty} N(1-D_N(e;b))/\log N\) (or equivalently the Phase 60/61 normalized logarithmic escape rate). To reject an edge it suffices that (E1)–(E2) give an empty \(I\) or \(j+\gamma_v\le\ell\le U\le j+1-\gamma_v\) for an integer \(j\). This is the condition for excluding every integer carry with a nonempty interval. If \(R_J/J\) has lower limit at least \(\eta>0\) on complete horizons, the path has a matching of size at least \(\lceil R_J/2\rceil\). Each matched edge certifies a distinct ordinary departure, giving \(\theta\le1-\eta/2\) and a lower discrepancy coefficient of at least

\[
 \frac{1}{\log b\,[(\eta/2)\log(2-\delta)+(1-\eta/2)\log2]}.
\]

A lower matching share \(\rho>0\) directly gives \(\theta\le1-\rho\). The count uses the \(J-1\) edges whose endpoints both depart, with all \(J\) departures in the denominator. [Phase 61 packing implication](../phase61/w2-ex-phiquad-bdh-astra.md#4-euler-labels-and-literal-signed-edges)

### The same rule on BA-285

**Paper proof.** Use the single Phase 61 sparse orbit \(ax=\sum_j b^{-n_j}\) with the true Euler denominator labels and their eventual avoidance of the Phase 60 annuli and dyadic tubes. Let \(n_j\) be the first future spike at an interior departure \(u\). For large horizons the next hit and departure are \(t=n_j-1\) and \(v=n_j+K-1\). The next spike lies far beyond \(v\), so both signed remainders are positive. In successor units,

\[
 Y=b^{K-1}+\sum_{h>j}b^{v-n_h},\qquad c=b^{K-1}.
\tag{E5}
\]

The positive sum is less than \(1/2\). This is the actual oriented carry, including on reset edges. At an edge with two doubling departures both exceptions hold strictly by the Phase 61 gap estimates. Even exact signed enclosures of the sparse orbit then give a feasible integer in (E3). Only the edges incident to reset departures and the seed edge can reject, giving \(O(\log\log N)\) rejections against \(J\asymp\log N\). This applies the same first-hit and transport rule to the control's actual signed remainders. Its Euler denominator labels supply no Euler numerator enclosure of \(x\). A coefficient gain for literal e still needs a count proportional to \(J\) of edges with empty integer windows from the clipped factorial and convergent residues in (E1)–(E3), or a separate estimate forcing the same share. The \(17/224\) label density supplies neither that share nor a larger forced infinite count here. [Phase 61 construction](../phase61/w1-d1-euler-quad-astra.md#1-what-the-euler-chain-samples)

## Finite verification

**Finite certificate.** The [standalone verifier](../../scripts/phase62_w1_d1_pi_euler_sol.py) uses integers and <code>Fraction</code>, with checks active in optimized mode. It audits its own source for inexact literals and constructors, dynamic execution, bare division, and assertions.

- For π, rows 1–384 verify absolute Machin orientation, both crossing corrections, digit decoding, and the BBP numerator classes. On the even rows through 384 the odd/even counts are 93/99, and three rows pass the guarded hexadecimal 1 class. The minimum of the fifteen corrected gated sums is 393. All four tested cuts \(48,96,192,384\) pass the finite parity inequality. The protected prime mesh hits 5,776 guarded cells. The original sparse control has 0 odd and 180 even quotient rows across even rows 26–384 and zero guarded 1 rows. The factor-16 splice preserves the raw mixed residue and fails the unadjusted absolute clearance from row 24 through 384; across the 181 even rows 24–384 it has one transient odd quotient (at row 80).
- For e at \(b=2,\delta=1/8,N=16384\), the factorial enclosure certifies the complete greedy chain from \(p_0=95,K=1\) to the terminal restart 16,385. The verifier's mixed Euler-and-factorial edge test (intersecting (E1) with a 32-bit dyadic outer box of the factorial cell, where \(m_v\) cancels algebraically in the carry-count window) rejects all 5,399 edges between the 5,400 departures and selects 2,700 disjoint edges. An auxiliary chain with seed 2 and the same \(K\) retains the genuine double exception \(2\to5\) and rejects \(5\to11\).
- On the finite binary BA-285 chain at \(N=65536\), the same rule with signed sparse enclosures rejects four of seven edges and matches two. The larger compressed run checks 3,001 aligned departures on \(N=2^{68100}\). All Euler labels there miss both window families, and only the two incidences of one reset reject, giving matching size one. The denominator comparisons use \(m^m<D_{m+1}<(8m)^m\) with four indices of slack as in Phase 61. At each retained edge the positive remainder fits the integer window at \(2^{K-1}\).

Both <code>python -I -B</code> and <code>python -I -B -O</code> exited zero with empty stderr on Windows and on Hail (using <code>python3</code>). All four stdout streams were byte-identical at 764 bytes. Script SHA-256 is <code>58c93a4532ec62c758d969ed834dbf3f66a38d8937b499ba50d911ee6d9dbed6</code>. Stdout SHA-256 is <code>86b4754c7a7aa256b8cdfb89f829b6c76240c88ff951f879445ade3247b88335</code>.

The finite BA-278 replay checks rational cylinders and splice residues. The all-scale two-sided control comes from the Phase 61 paper proof. The finite Euler counts apply to the stated horizons. Cross-model review is not independent human peer review.
