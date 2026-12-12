# The dyadic part of the literal logarithm numerator

**Phase 57, Wave I, C1.** Base receipt \(\mathtt{4b81542ecccd4a93427e3f1e45fbecca6b431c0b}\). Evidence below is a **Paper proof** or a **Finite certificate** as marked. The distribution of the literal signed fourth-label hits remains **Open**.

- **Target quantifiers.** Find a fixed \(\gamma>0\) and infinitely many \(q=3^m\) with at least \(\gamma q\) literal signed hits on the complete packet \(B_q=[(q+1)/2,(3q+1)/2)\) of integer starts \(n\).
- **Previous best.** Phase 56 gives the exact cell test and absolute prime anchors. A packet-dependent rational translate (BA-260) passes every fresh anchor and has zero corrected hits on a proportional subinterval. The literal \(B_{2187}\) has 558 corrected hits. [Paired representations, §II](../phase56/w1-log-pi-paired-sol.md) · [Absolute anchors, cell test and packet control, §§1–2, 4](../phase56/w2-ex-log-pi-cofactors-astra.md)
- **First missing implication.** On a positive-density set of rows the dyadic component is exactly half its modulus, and each target label has relative frequency \(1/4\). A lower bound for the *joint* diagonal mass of the restored odd component and the label is still missing.
- **New input.** The disjoint congruences in (2) give the exact density. Linearizing powers of 4 modulo a ternary prime power gives a uniform estimate for labels on those rows, including packet-dependent dyadic digit predictors. Theorem 3 eliminates every physically distinct BA-260 translate when the earlier absolute anchors are restored.
- **Surviving control.** Under fresh anchors and the entire dyadic law, BA-260 realizes all twelve off-diagonal digit pairs with equal asymptotic weights and zero diagonal mass on the single-term rows of its window. Under all past anchors and the Legendre condition, a shift passing the dyadic test at a row has the literal circle phase there and at every later row.
- **Smallest worthwhile theorem.** An unbounded sequence of certified literal single-term hits would force infinitely many genuine hits. A fixed positive packet proportion gives the requested discrepancy improvement. Section 5 gives a sufficient inequality in terms of the complementary coordinate and the signed carry.

## 1. Which shifts have a single dyadic term?

**Paper proof.** Write \(x=\ln 2\) and \(S=\sum_{a\ge1}2^{-3^a}/3^a\). At a positive even binary shift \(i=2n\), let \(H_i=\sum_{k=1}^i2^{i-k}/k\), let \(G_i\) be the subsum on \(k=3^a,\ a\ge1\), and put \(Y_i=H_i-G_i\). Write \(E=E_i=\operatorname{lcm}(1,\ldots,i)=TM\), \(h=\lfloor\log_2 i\rfloor,\ T=2^h\), and \(A=EY_i\). Brackets \([z]_d\) denote the least residue. Let \(\mathcal S\) consist of the positive \(i\equiv2\bmod4\) for which only the term \(k=i\) survives in \(A\bmod T\).

The valuation of the summand \(2^t E/(i-t)\), where \(0\le t<i\), is exactly \(h+t-v_2(i-t)\). It survives precisely when \(t<v_2(i-t)\), which requires \(t<h\). Every deleted term has odd denominator and vanishes. When \(i\) is even, an odd \(t\) also has odd denominator. For even \(t\ge2\) the exact obstruction is
\[
 i=t+2^{t+1}k,\qquad k\ge1.                                      \tag{1}
\]
The restriction \(k\ge1\) matters. Allowing \(i=t\) in every infinite congruence class would remove each candidate at its own index. The terminal term at \(i\equiv2\bmod4\) is \(E/i=(T/2)(M/(i/2))\), an odd multiple of \(T/2\). Thus \(A\equiv T/2\bmod T\) throughout \(\mathcal S\).

**Theorem 1 (Paper proof).** The natural density among all integer shifts and the exact interval formula are
\[
 \delta=\frac14-\sum_{t\in\mathcal S}2^{-t-1},\qquad
 \#(\mathcal S\cap[L,U])
 =\left\lfloor\frac{U+2}{4}\right\rfloor-\left\lfloor\frac{L+1}{4}\right\rfloor
 -\sum_{t\in\mathcal S}\bigl(F_t(U)-F_t(L-1)\bigr),                 \tag{2}
\]
where \(1\le L\le U\) are integers and \(F_t(z)=\max(0,\lfloor(z-t)/2^{t+1}\rfloor)\). The discrepancy from \(\delta(U-L+1)\) is at most \(2\lfloor\log_2 U\rfloor+3\). The density among even shifts \(i=2n\) is \(2\delta\).

Indeed, on a failed candidate take the *least* older \(t\) satisfying (1). Then \(t\equiv2\bmod4\). If \(t\) had an older surviving \(s\), then \(i\equiv t\equiv s\bmod 2^{s+1}\) and \(i>s\), a contradiction. Thus \(t\in\mathcal S\). Conversely every ray (1) based at such a \(t\) consists of failed candidates, and two such rays cannot intersect. An intersection with \(s<t\) would make \(s\) an older surviving term at \(t\). This proves the exact count, including its endpoints. Put \(H=\lfloor\log_2 U\rfloor\). Only \(t<H\) can occur. For each such \(t\), counting its full arithmetic progression costs at most one endpoint unit relative to the length divided by \(2^{t+1}\), and removing the initial point \(t\) costs at most one more. The omitted series with \(t\ge H\) costs at most \((U-L+1)2^{-H}<2\). This proves the discrepancy and the existence of the density.

The proposed union bound is valid. The even offsets cost at most \(\sum_{k\ge1}2^{-2k-1}=1/6\), leaving at least \(1/12\) of all shifts and \(1/6\) of the even shifts. For a sharper bound, (1) for \(t=2\) removes density \(1/8\). Every remaining \(t\in\mathcal S\) is \(6\bmod8\), and \(t=134\) is already removed by \(t=6\). Hence
\[
 \delta\ \ge\ \frac18-\frac{2^{-7}}{1-2^{-8}}+2^{-135}
 =\frac{239}{2040}+2^{-135}.
\]
Formula (2) computes the density to arbitrary precision by testing the finitely many \(t\) below a chosen cutoff. Testing \(t\le150\) leaves error at most \(2^{-151}\). Applying (2) to the binary shifts from \(q+1\) through \(3q-1\) gives \(2\delta q+O(\log q)\) single-term rows in a complete \(B_q\). The same endpoint estimate applies to subintervals.

## 2. The literal lift, the signed tail and the one possible carry

**Paper proof.** Set \(V=[A]_E,\ v=[A]_M\), and write \(V=v+Mj\), \(0\le j<T\). For every row, and then on the single-term rows, respectively,
\[
 j=[(A-v)M^{-1}]_T,\qquad
 j=[T/2-vM^{-1}]_T\quad(i\in\mathcal S).
 \tag{3}
\]
The inverse in (3) is taken modulo \(T\). In particular \(\{Y_i\}=(j+v/M)/T\), so \(j=\lfloor T\{Y_i\}\rfloor\) and \(v/M=\{TY_i\}\).

Let \(R_i=2^ix-H_i\), \(C_i=2^iS-G_i\), and \(\tau_i=R_i-C_i\). The correction for the remainder is the difference of these two positive tails. The retained Taylor terms give \(0<\tau_i<R_i<1/(i+1)\). With \(d(z)=[\lfloor4z\rfloor]_4\), the genuine digit and its selected label are
\[
 c_n=d(Y_i+\tau_i),\qquad b_n=[\lfloor 3G_{i+2}\rfloor]_4 .
\]
The core label agrees with \(d(3\cdot 2^iS)\) by the signed core bound. For \(q\ge9\) this also follows directly from the endpoint calculation in §3. [Full label proof including the initial cuts](../phase56/w1-log-pi-paired-sol.md)

When \(T\ge4\), put \(W=T/4\) and \(d_0=\lfloor j/W\rfloor\). The raw digit equals \(d_0\) exactly. Since \(0\le v/M<1\) and \(T\tau_i<1\), the genuine digit is
\[
 c_n=\left[d_0+
 {\bf1}_{\,j\equiv W-1\bmod W}\,
 {\bf1}_{\,v/M+T\tau_i\ge1}\right]_4.                              \tag{4}
\]
This includes wraparound and equality at an upper boundary. A sign-free comparison to the nearest quarter would lose the direction of the carry. The open interval with lower endpoint \(2^{-u}Y_{i+u}\) and width \(2^{-u}/(i+u+1)\) certifies the signed digit to any given lookahead \(u\) whenever its endpoints lie in the closure of one quarter cell. These statements concern the unwrapped real remainder before reduction.

For a jump \(i'=i+d\) define \(T'=2^{\lfloor\log_2 i'\rfloor}\), \(s=2^d T'/T\), and \(L=Y_{i'}-2^dY_i\), a rational sum over the \(d\) new indices. With the primed notation at \(i'\), the exact carry recurrence is
\[
 \frac{v'}{M'}=\{s v/M+T'L\},\qquad
 j'=[s j+\lfloor s v/M+T'L\rfloor]_{T'}.                            \tag{5}
\]
It follows by taking the fractional and integer parts of \(T'Y_{i'}\). This works for a jump of 4, a power of 2, or the varying gap to the next single-term row. Except for \(i=2\), single-term rows are \(6\bmod8\), so advancing by 4 cannot link two of them. Equation (5) still needs the *least* representative \(v/M\) in its floor.

## 3. An incomplete-sum estimate for the labels on the selected rows

**Theorem 2 (Paper proof).** For an interval \(J\) of integral starts in \(B_q\), write \(\mathcal N(J)=\{n\in J:2n\in\mathcal S\}\). Uniformly for every residue class \(D\) modulo a power of 2, each interval \(I\subset[0,1)\), and \(q=3^m\ge9\),
\[
 \#\{n\in\mathcal N(J)\cap D:\{G_{2n}\}\in I\}
 = |I|\,\#(\mathcal N(J)\cap D)+O(\sqrt q\log^3(2q)).               \tag{6}
\]
The implied constant is absolute. In particular each \(b_n\) has count \(\#\mathcal N(J)/4+O(\sqrt q\log^3(2q))\) on \(\mathcal N(J)\). On a complete packet the main term per label is \(\delta q/2\).

**Proof.** Throughout \(B_q\), \(qG_{2n}\) is an integer prime to 3. Its last term is a unit and all older terms have a factor of 3. Its residue modulo \(q\) advances by multiplication by 4 between consecutive starts within the packet. On its last start \(i=3q-1\) one has \(3G_{i+2}=12G_i+2/q\). The lattice step of \(12G_i\) is \(3/q\), so the extra term preserves the floor. Elsewhere \(3G_{i+2}=12G_i\). Also \(C_i<1/(6q)+2^{-6q}/(9q)<1/(5q)\), by isolating the term at \(3q\) and bounding all terms from \(9q\) by a geometric series. Thus \(12C_i<3/q\), which gives the true label on the same intervals. Each label consists of three twelfths of the unit interval.

First count a single progression of starts of dyadic stride \(d\), of length \(N\le q\). Its residues have the form \(a4^{dt}\bmod q\), \(0\le t<N\), with \(3\nmid a\). For a Fourier frequency \(k\ne0\bmod q\), reduce \(k a/q\) to \(u/3^e\), \(3\nmid u\). Suppose \(e\ge2\). Put
\[
 \ell=\lceil e/2\rceil,\quad L=3^{\ell-1},\quad B=3^{e-\ell}.
\]
Cubing a number \(1+3^s w\), \(3\nmid w,\ s\ge1\), increases the valuation of its difference from 1 by exactly one. Raising it to a positive power coprime to 3 preserves that valuation. Starting from \(4=1+3\) gives \(4^{dL}=1+c3^\ell\) with \(3\nmid c\). Split \(t=r+Lv,\ 0\le r<L\). Modulo \(3^e\), the binomial expansion is linear in \(v\), so each inner exponential sum is geometric with slope \(b/B\), \(b=[uc4^{dr}]_B\). Its magnitude is at most \(B/(2\min(b,B-b))\), by the sine bound for a geometric series. All \(b\) are units. The same valuation argument gives the order of \(4^d\bmod B\) as \(B/3\), including order 1 at \(B=3\). Each slope occurs at most \(L/(B/3)=3^{2\ell-e}\le3\) times. Summing the reciprocal distances gives \(O(B\log(2B))=O(\sqrt q\log(2q))\) for every such frequency and any length \(N\).

For an interval of residues, its normalized Fourier coefficient at \(1\le k<q\) has magnitude at most \(1/(2\min(k,q-k))\), again by summing a geometric series. The two frequencies of reduced modulus 3 have coefficient \(O(1/q)\), and their orbit sums are bounded by \(N\). The zero coefficient differs from the real interval length by \(O(1/q)\). Fourier inversion now gives error \(O(\sqrt q\log^2(2q)+N/q)\) on the progression. This estimate is uniform in the starting unit, the stride and the endpoints.

In \(B_q\), (2) expresses the selected rows as the baseline progression in \(n\) with \(O(\log q)\) disjoint progressions removed. Each removed ray starts at \(t+2^{t+1}\) in the binary coordinate, so an interval cutoff simply shortens the progression. Intersecting with \(D\) produces a progression of dyadic stride or the empty set. Sum the progression estimates to obtain (6).

## 4. What the packet-dependent translates can satisfy

**Theorem 3 (Paper proof, all completed anchors).** Fix an even row \(i_0\ge6\). Impose its literal row lattice, every completed absolute pair at primes \(3<p\le i_0-1\), and the Legendre condition \(\Delta\in9\mathbb Z_{(3)}\) on a common rational translate. Let \(T_0=2^{\lfloor\log_2 i_0\rfloor}\) and \(K=9\prod_{3<p\le i_0}p\), a product over primes. The scaled shift \(\eta=2^{i_0}\Delta\) ranges over \((K/T_0)\mathbb Z\). If the literal dyadic residue is observed at offset \(s\ge0\) in base-4 starts, **exactly \(\gcd(T_0,4^s)\) of the initial \(T_0\) circle lifts survive**. Each survivor has the literal \(V\) and the literal corrected digit at offset \(s\) and every subsequent row. Without any later observation, a translate passing the initial requirements can change at most \(\lceil(\log_2 T_0)/2\rceil\) corrected digits on a packet beginning there.

Indeed each absolute prime test requires \(\Delta\in p\mathbb Z_{(p)}\). The row lattice bounds the denominator of \(\eta\) by \(E_{i_0}\). Together the conditions remove every odd denominator prime and require divisibility of the numerator by \(K\), giving exactly the stated progression. Its circle grid has \(T_0\) points. At \(i'=i_0+2s\) the numerator increment is \(E_{i'}4^s\eta\). This preserves the dyadic residue precisely when \((E_{i'}/T_{i'})4^s\eta\) is integral. The first factor is odd and the reduced denominator of \(\eta\) is dyadic. Thus \(4^s\eta\) must itself be integral. Multiplication by \(4^s\) on the initial grid has the stated kernel, and an integral phase shift remains integral thereafter. At \(s=0\) there is one circle phase, with real shifts \(\eta\in K\mathbb Z\). If the only available dyadic measurements are the single-term ones, (2) guarantees one in every sufficiently large proportional window. The first such measurement fixes the phase from that row onward. If only the primes \(p>3\) and the dyadic observation at \(s=0\) are imposed, the remaining circle grid has order \(3^{v_3(E_{i_0})}\). This distinction specifies exactly where the Legendre condition is used. [Absolute tests and all-past corollary](../phase56/w2-ex-log-pi-cofactors-astra.md#1-an-absolute-logarithm-congruence-at-every-prime)

In particular BA-260 chooses \(\eta=z/Q\) at packet entry, with \(Q\mid E_{i_0}\) coprime to 210. Every propagated shift preserves the full dyadic numerator modulo \(T_{i'}\). If its reduced denominator is \(d>1\), **any prime dividing \(d\)** is a completed old prime at packet entry and vetoes this translate. This argument allows a different \(z,Q\) on every packet and needs no mod-nine condition for the BA-260 family. When \(d=1\) its physical digit trajectory already agrees with the literal one. Integer changes of origin can still alter absolute tests. No conclusion about the number of literal hits is needed for this exclusion.

**Proposition (Paper proof, fresh anchors).** On the proportional subwindows of sufficiently large packets in BA-260, its translated corrected digit paired with \(b_n\) has count zero on each diagonal pair. Each individual off-diagonal pair has count
\[
 \frac{\#\mathcal N(J)}{12}+O(\sqrt q\log^3(2q))
\]
on the selected rows of that subwindow \(J\). The same asymptotic counts hold for the translated raw quarter \(\lfloor4j/T\rfloor\). Thus even the exact limiting marginal quarter frequencies of both coordinates there are compatible with zero genuine hits for the translated target.

To prove this, take the BA-260 translate with total phase within \(1/(20q)\) of zero at every packet row. This hypothesis holds in the published window of length \(1+\lfloor c(q+1)/2\rfloor\), for fixed \(0<c<1\) and all sufficiently large \(q\). Put \(z=\{G_i\}\). Its distance from a quarter boundary is at least \(1/(4q)\). The signed core tail is smaller than \(1/(5q)\), so its translated corrected remainder digit is \(d(-z)\). Write \(r=\lfloor12z\rfloor\). Since \(q\ge9\) and \(qG_i\) is a unit at 3, \(z\) lies strictly inside one of the twelve cells. Its pair is
\[
 (d(-z),b_n)=(3-\lfloor r/3\rfloor,\ [r]_4),\qquad 0\le r<12 .
\]
These are exactly the twelve off-diagonal pairs. Apply (6) to each twelfth. For the raw digit the scaled total Taylor tail adds uncertainty \(<1/(i+1)\). Away from the four quarter boundaries by \(2/q\) it has the same prediction. Each boundary neighborhood contains at most five \(q\)-grid points and each is visited at most three times per complete packet, by the order \(q/3\) of 4. This costs at most 60 rows. The off-diagonal statement concerns the translated target with its own initial value. [Construction and signed clearance](../phase56/w2-ex-log-pi-cofactors-astra.md#4-a-logarithm-window-passing-all-of-its-fresh-absolute-anchors)

## 5. A joint restriction for the literal digits and Wave II exchange

**Paper proof.** Let \(P\) be a power of 2, let \(f_q\) be any digit-valued function on residues modulo \(P\), and put \(N_J=\#\mathcal N(J)\). The table \(f_q\) can depend on the entire observed packet. Among the selected rows let \(H_J=\#\{c_n=b_n\}\) and \(D_f=\#\{c_n\ne f_q(n\bmod P)\}\). Then
\[
 H_J+D_f\ \ge\ N_J/4-O(P\sqrt q\log^3(2q)).                       \tag{7}
\]
Indeed every \(b_n=f_q(n\bmod P)\) contributes to at least one count, and (6) on the \(P\) classes counts these matches. In particular for \(P=o(\sqrt q/\log^3(2q))\), a zero-hit trajectory must disagree with **every** such predictor on at least \(N_J/4-o(q)\) selected rows. Conversely a literal predictor with at most \(N_J/4-\epsilon q\) disagreements on infinitely many complete packets, for fixed \(\epsilon>0\), would yield at least \((\epsilon-o(1))q\) genuine hits. By (4) one may upper-bound \(D_f\) by the number of raw disagreements plus the number of rows in the last dyadic bin of their raw quarter. This is a sufficient condition on \(vM^{-1}\bmod T\) with its possible signed carry. Neither (5) nor the incomplete sum in (6) gives this upper bound for the literal numerator.

**Exchange with C2 and D2 (Paper proof).** Use the shifted head \(Y_i=H_i-G_i\) in (3)–(5). The absolute prime anchors instead use \(2^{-i}Y_i\). Supply \(i,E,T,M,V,v,j,b_n\), the lower and upper *unwrapped* endpoints for \(2^i(x-S)\), and the signs \(+R_i,-C_i\). For any exact integer numerator \(A\) in the lattice \(E=TM\), the complement identities (3) and (5) use the least representative. More generally if \(E=CD\) and \((C,D)=1\), exchange \(w=[A]_C\) and \(u=[(A-w)C^{-1}]_D\). The exact phase is \((u+w/C)/D\), to which the relevant **signed** error is added before taking the radix digit. At a shift between representations one must put both heads and their tails on the same scale.

For a direct odd-prime expression let \(P=p^{v_p(E)}\) for odd \(p\mid E\), and reduce rationals whose denominator is prime to \(p\) by modular inversion. Compute
\[
 a_P=[P Y_i]_P
 =\left[\sum_{\substack{1\le k\le i,\ p\mid k\\ k\notin\{3,9,\ldots\}}}
                 2^{i-k}P/k\right]_P,\qquad u_P=[T a_P]_P .
\]
All terms with \(p\nmid k\) vanish in this local reduction. Put \(L_i=\sum_{P\mid\mid M}u_P/P\), summing once per maximal odd prime power. Multiplication by \(M\) shows \(M L_i\equiv A\bmod M\), hence \(v/M=\{L_i\}\). Reducing \(v=M L_i-M\lfloor L_i\rfloor\) at 2 gives the exact complement
\[
 [v M^{-1}]_T=
 \left[\sum_{P\mid\mid M}u_P P^{-1}-\lfloor L_i\rfloor\right]_T .    \tag{8}
\]
Equivalently \(\{Y_i\}=\{[AM^{-1}]_T/T+\sum_{P\mid\mid M}a_P/P\}\), since multiplying by \(E\) gives \(A\) modulo each prime-power block. On \(\mathcal S\) the first summand is exactly \(1/2\). Formula (8) exhibits the carry that separate odd-prime residues leave to be computed. It applies also when \(M=1\), with empty sums. A prospective joint estimate must control these literal sums against the ternary core orbit. The BA-260 computation shows how marginal tests alone can miss this dependence.

**Conditional.** A literal \(\gamma q\) bound on infinitely many complete packets gives upper prefix hit density at least \(2\gamma/3\), since the prefix length at packet end is \((3q+1)/2\). The Phase 55 transfer gives \(D^-(\ln 2;4)\le1-\gamma/8\), or \(1-3\lambda/16\) from upper prefix density \(\lambda\). This step uses normality of the Stoneham core. **Open.** We establish neither infinitely many genuine literal hits nor an asymptotic discrepancy improvement. [Fourth-label transfer](../phase55/w1-log-remainder-astra.md#2-three-fixed-points-and-a-fourth-digit) · [Stoneham normality, Theorem 1, external input](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf)

## 6. Exact replay and scope

**Finite certificate.** The verifier constructs the retained numerator by a lattice recurrence, independently resums every term at every even \(i\le1000\) and at selected larger shifts through 8200, and tests (3)–(5) on all 4,100 even rows through 8200. It evaluates (8) from local prime-pole sums at 17 specified rows. The signed floor is certified both by a 24-step retained Taylor lookahead and by separate outward fixed-point enclosures for \(2\operatorname{atanh}(1/3)\) and \(S\). It checks every target floor against the independent core enclosure. The two enclosures certify the same digit at every tested row, including all eleven raw-to-corrected changes. The code also checks (2) on endpoint windows including one across \(2^{80}\), and the additive progression and slope multiplicities used in (6) on 120 ternary-modulus, stride and multiplier combinations. On the literal selected rows of \(B_{2187}\) it checks the counting inequality underlying (7) over all period-16 digit tables by maximizing separately in each residue class. [Standalone verifier](../../scripts/phase57_w1_c1_log2_astra.py)

- At \(B_{243}\), 57 single-term rows contain 14 raw hits and 13 corrected hits. The full packet has 56 corrected hits. At \(B_{2187}\), 513 single-term rows contain 139 corrected hits and the whole packet contains 558.
- The exact BA-260 translate at starts 122 through 183 passes all 20 fresh absolute prime anchors and every dyadic residue throughout. The script re-evaluates the absolute congruences, finding 51 failed earlier primes, including the denominator witness 11. There are 15 single-term rows in that interval. The translated trajectory has zero raw and zero corrected hits on all 62 starts, while the literal trajectory has 13 corrected hits there.
- In the label-only calculation at \(B_{59049}\), the four selected counts are \(3458,3453,3436,3489\) (summing to \(13{,}836\) single-term rows). A digit table of period 16, even when chosen after observing the packet, matches between 3342 and 3553 labels on these selected rows. On the single-term rows of the whole packet \(B_{59049}\), the twelve hypothetical pairs \((d(-G_i),b_n)\) occur between 1100 and 1176 times apiece. The existence theorem for the BA-260 translate covers its proportional subwindow.

Run from the project root with either command.

~~~sh
python -I -B scripts/phase57_w1_c1_log2_astra.py
python -I -B -O scripts/phase57_w1_c1_log2_astra.py
~~~

Both modes ran on Windows AMD64 CPython 3.13.13 and on Hail Linux x86_64 CPython 3.14.4. Hail executed the same source bytes from a memory-backed file descriptor. The four processes exited zero with byte-for-byte identical ASCII/LF stdout and empty stderr. Elapsed wall times were 17.26–17.32 seconds on Windows and 12.70–12.75 seconds on Hail, with both modes launched concurrently. The source bytes matched before and after the four runs. The embedded AST audit checks the source and exercises nine negative controls for forbidden constructors, literals, true division and removable assertions.

- Script SHA-256 (18,803 bytes) is \(\mathtt{a70d42b105564669a064cfa50375ace01ee4fa6ed4ceeb717538a44fd2a8a46a}\).
- Stdout SHA-256 (1,577 bytes) is \(\mathtt{9e16a2953fa5e9c61013c9e2a4d80c852e9eddfa85833b20012afc8e3a85d144}\).
- Stderr SHA-256 (0 bytes) is \(\mathtt{e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}\).

Review provenance is author self-review of the analytic arguments and exact replay of the stated finite assertions. Cross-model review is not independent human peer review.
