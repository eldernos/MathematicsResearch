# A rational arctangent head avoiding the common hexadecimal cofactor of π

- **Target quantifiers.** In base 16, find fixed \(\rho,\eta>0\) and arbitrarily large \(N\) such that some single \(1\le h<N\) gives at least \(\rho N\) starts \(0\le n<N-h\) with \(\|16^{n+h}\pi-16^n\pi\|\ge\eta\). Here \(\|x\|\) is distance to the nearest integer and \(\{x\}=x-\lfloor x\rfloor\). This would give \(D^-(\pi;16)<1\), where \(D_N\) is extreme interval discrepancy of the first \(N\) shifts starting at zero and \(D^-=\liminf D_N\).
- **Previous best.** BA-260 admits one common translate making all pairs exponentially close on each window \([n,n+\lfloor cn\rfloor]\), \(0<c<1/4\). The restored lag-5 certificate gives \(D_{192}(\pi;16)\le769/1000\). The all-base irrationality-exponent bound gives a gap of order at least \((\log N)^2/N\) for large \(N\). [Common cofactor, Theorem 4](../phase56/w2-ex-log-pi-cofactors-astra.md#3-a-single-unresolved-lift-for-a-whole-packet-of-lags) · [Restored lags and finite certificate](../phase56/w1-log-pi-paired-sol.md) · [All-base bound](../phase56/w1-allbase-discrepancy-astra.md)
- **First missing implication.** Even after exact recovery of the missing integer on every specified row, a positive fraction of the recovered pairs must be shown to have separated phases on unbounded prefixes.
- **New input.** Two small rational angles have numerators divisible by any prescribed integer \(P\) and denominators prime to it. A third, explicitly bounded angle closes their sum to \(\pi/4\). Every retained Taylor term stays integral at every prime of \(P\), even when its Taylor index is divisible by that prime.
- **Surviving control.** Independent shifts of the old and new lattices can preserve their signed difference to within \(16^W q/(2(2q+1)^3)\) on a window of length \(W+1\). Exact equality imposes a stronger condition. Integer shifts at the first row leave its circle orbit unchanged.
- **Smallest worthwhile theorem.** **Paper proof.** For every origin \(n\), one rational head on the native scale rejects every nonzero BA-260 shift class, including shifts of composite order. A single fixed series with its complete earlier coefficient history also leaves at most \(\sqrt n\) of those classes throughout infinitely many intervals \([N_i,2N_i]\). **Finite certificate.** At \(N=192\), the exact discrepancy is \(\{16^{151}\pi\}-\{16^{72}\pi\}-1/8\).

## 1. A denominator profile chosen before evaluating the angles

**Theorem 1 (Paper proof).** For integers \(P\ge1,t\ge0\), write \(R_P=\{a/d:a,d\in\mathbb Z,\ d>0,\ (d,P)=1\}\). There is an explicit rational \(F(P,t)\) with
\[
                 0<\pi-F(P,t)<2^{-t}.
\]
Each individual summand in its defining head has reduced denominator prime to \(P\). In fact its reduced numerator is divisible by \(q=2^{t+3}P\). The construction uses only \(P,t\).

Put \(m=2\lceil(t+4)/4\rceil\) and set
\[
 a=\frac q{2q+1},\qquad b=\frac{q^2}{3q^2+3q+1},\qquad
 z=\frac q{q+1},\qquad r=\frac1{2q+1}.
\]
The two tangent additions give \((a+b)/(1-ab)=z\) and \((z+r)/(1-zr)=1\). All arguments are positive, and both products in these denominators are less than one. Thus the angles add on the principal branch and \(\pi/4=\arctan a+\arctan b+\arctan r\). Define
\[
 A_m(x)=\sum_{k=0}^{m-1}\frac{(-1)^k x^{2k+1}}{2k+1},\qquad
 F(P,t)=4\bigl(A_m(a)+A_m(b)\bigr).
\]
For even \(m\), integration of the finite geometric identity for \(1/(1+x^2)\) gives \(0<\arctan x-A_m(x)<x^{2m+1}/(2m+1)\) for \(0<x<1\). Since \(a<1/2,\ b<1/3,\ \arctan r<r\), the total error is less than \(4\cdot 2^{-2m}+2/q<2^{-t}\). In particular the small third angle has an absolute error budget even though none of its Taylor terms enter the head.

For each prime \(p\mid q\), both denominators of \(a,b\) equal 1 modulo \(p\). If \(d=2k+1\), each retained term before the factor 4 has valuation at least \(d\,v_p(q)-v_p(d)\ge v_p(q)\), since \(v_p(d)\le d-1\). This proves the assertion at the level of the individual reduced summands. Even the lattice whose denominator is their lcm has no prime in common with \(P\). The argument works with \(2\mid P\), repeated powers and \(P=1\). The Taylor length grows linearly in \(t+1\). Exact integer powers in the construction have bit length \(O((t+1)(t+\log(2P)))\).

## 2. Which common shifts survive

**Corollary 2 (Paper proof, one absolute origin).** Let \(T_n=\operatorname{lcm}(1,\dots,n)\), \(Q_n\) its largest divisor prime to \(210\), and \(T_0=Q_0=1\). BA-260 supplies \(Q_n\) common shift classes \(j/Q_n\) at the first hexadecimal row \(n\). At offset \(s\) the shift is \(16^sj/Q_n\), corresponding to one translate \(j/(16^nQ_n)\) of the target. Couple the new head \(16^nF(Q_n,t)\) by preserving its exact signed difference with one old head at that row. Retain only the new coefficient-lattice membership. The only surviving class is \(j=0\bmod Q_n\).

Indeed, the signed difference forces the same change, modulo integers if the comparison is made on the circle. If the new coefficient lattice has denominator \(D\), then \((D,Q_n)=1\), so \(j/Q_n\in D^{-1}\mathbb Z\) implies \(Q_n\mid j\). For every prime power \(p^v\Vert Q_n\) this rejects the classes \(v_p(j)<v\). The rejection already holds at the window's first row, for every width. For a single formula over a prescribed packet ending at \(n+W\), use \(P=Q_{n+W}\) and \(t=4(n+W)+k\). At every \(s\in[0,W]\) its scaled error is less than \(2^{-k}\). There is no change of radix or multiplier in the target observable.

One can take \(P=E_n\), the full denominator of the old BBP coefficient lattice. Then \(E_n^{-1}\mathbb Z\cap D^{-1}\mathbb Z=\mathbb Z\). The same argument covers a finite union of earlier prime supports by taking their lcm. An integrality test only at a subset of primes dividing \(Q_n\) removes exactly their full prime-power factors from the permissible denominators under that test. This explains the difference from adjoining a fixed standard Machin truncation. [Earlier BBP–Machin gauge and reciprocal Chudnovsky rigidity](../phase50/w1-c-pi-numerators-sonnet.md)

**Corollary 3 (Paper proof, a single fixed series).** The packet above chooses its angles using the specified support. The following absolutely convergent expansion is fixed once for every origin. It controls even the lattice obtained by keeping *all* its earlier coefficient denominators.

Take \(N_1=11,\ F_0=0,\ \Lambda_0=1\). Recursively set
\[
 P_i=Q_{2N_i},\quad t_i=12N_i+4,\quad F_i=F(P_i,t_i),\quad
 \Lambda_i=\operatorname{lcm}(\Lambda_{i-1},\operatorname{den}(F_i)),\quad
 N_{i+1}=\max(2N_i+1,\Lambda_i^2).
\]
The series \(\sum_{i\ge1}(F_i-F_{i-1})=\pi\) is absolutely convergent by the geometric error bounds. At every \(N_i\le n\le 2N_i\) its head \(16^n F_i\) has error less than \(2^{-4N_i-4}\). For every cut \(k\ge i\), the lcm of the reduced coefficient denominators through \(k\) equals \(\Lambda_k\). Indeed sums and first differences are inverse integral triangular operations. Every \(F_j,\ j\ge i\), is integral at each \(p\mid Q_n\), because \(Q_n\mid P_j\). Consequently
\[
 \gcd(Q_n,\Lambda_k)=\gcd(Q_n,\Lambda_{i-1})\le\sqrt{N_i}.
\]
This equality identifies the surviving primes and their exponents from the finite earlier history. Hexadecimal scaling preserves every odd component. In particular, even using the full coefficient lattice, the old \(Q_n\)-grid meets the new lattice in at most \(\sqrt{N_i}\) circle classes. If its intersection has order \(g\) (hence \(\gcd(g,15)=1\), since \(g\mid Q_n\) and \(Q_n\) is coprime to \(210\)), multiplication by \(15\) permutes that subgroup, so the zero class remains at distance \(0\) while every nonzero class has lag-one distance \(\|15v\|\ge 1/g\ge 1/\sqrt{N_i}\) from zero. Thus this fixed series also defeats the *uniform-in-phase* exponential collapse on nonzero classes across these intervals. The first phase of \(\pi\) is designated, so this class-separation estimate cannot certify a hit on \(\pi\). The recursive intervals can be very widely spaced.

**Proposition 4 (Paper proof, sharp tolerance).** At the first row suppose only the change in the signed old–new difference, modulo one, is required to have magnitude at most \(\epsilon\ge0\). Grant the new head its whole coefficient lattice \(D^{-1}\mathbb Z\), with \((D,Q)=1\), and take the old shift classes \(j/Q\). Exactly
\[
                  \min\bigl(Q,\,1+2\lfloor QD\epsilon\rfloor\bigr)
\]
classes pass. In fact the best error in class \(j\) is \(\|Dj/Q\|/D\). Multiplication by \(D\) permutes the residues modulo \(Q\), so counting them at distance at most \(QD\epsilon\) from zero gives the formula, including equality and the even antipode. For \(Q>1\), the first nonzero class is admitted at exactly \(1/(QD)\).

There is also an explicit near-match respecting the local numerator divisibility of Theorem 1. Fix one head over the packet, with \(Q\mid q\), and put \(d=(2q+1)^3\). The retained cubic term in \(4A_m(a)\) has reduced denominator divisible by \(d\), also after multiplication by \(16^n\). Its numerator uses only factors of \(4q^3\), which are coprime to \(2q+1\). Thus \(D^{-1}\mathbb Z\) contains \(d^{-1}\mathbb Z\). For \(v=j/Q\) choose \(v'=q\lfloor dv/q+1/2\rfloor/d\). Adding \(v'\) to the new head preserves the lattice and membership in \(q R_q\). Independently shift the old heads and target by \(v\) on the first-row scale. At offset \(s\) the two changes differ by at most \(16^s q/(2d)\). Both sequences of changes multiply by 16 at each step. This permits very accurate approximate agreement across a packet. For a nonzero old class the exact signed comparison at the first row still fails. This construction identifies the precision lost if an exchange reports only that two formula differences are small.

## 3. Wave II exchange at the actual shifts

**Theorem 5 (Paper proof).** Write the native BBP coefficient, scaled head and integral numerator as
\[
 c_k=\frac4{8k+1}-\frac2{8k+4}-\frac1{8k+5}-\frac1{8k+6},\qquad
 H_n=\sum_{k=0}^n16^{n-k}c_k,\qquad B_n=E_n H_n,
\]
where \(E_n=\operatorname{lcm}_{k\le n}\operatorname{den}(c_k)\) uses the reduced whole coefficients. Take **any** \(Q\mid E_n\), \(M=E_n/Q\), \(v=[B_n]_M\). Here \([\,\cdot\,]_m\) denotes least residue. The missing circle integer is \(J=[(B_n-v)/M]_Q\), so \(\{H_n\}=(J+v/M)/Q\). No coprimality of \(Q,M\) is needed. [BBP identity, formula (1), External input](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf)

For a signed interformula measurement \(C=H_n-16^nF(Q,t)\), the exact local formula is
\[
                         J=[QC-v/M]_Q.                                      \tag{1}
\]
First combine the two terms inside the brackets over the rationals. Their difference is the integer \((B_n-v)/M\) minus \(Q16^nF(Q,t)\in Q R_Q\). Its reduced denominator is a unit modulo \(Q\), even when \(M\) is a nonunit. Reduction in \(R_Q/Q R_Q\) proves (1). For \(Q=1\) the residue is zero.

The following independent formula takes just \(n,E_n,Q,v\) and the *future* BBP increments. Set \(\ell=\lceil\log_2Q\rceil,\ L=\lceil\ell/4\rceil,\ t=4n+\ell+2\), and compute
\[
 T=\sum_{k=1}^{L}16^{-k}c_{n+k},\qquad
 J=\left[\left\lfloor Q(16^n F(Q,t)-T)-v/M+1/2\right\rfloor\right]_Q.       \tag{2}
\]
In fact the floor recovers the whole unwrapped integer \((B_n-v)/M\). To see this, \(0<c_k<4\) follows by comparing the three subtracted terms with \(4/(8k+1)\). The BBP remainder following \(T\) is strictly between 0 and \((4/15)16^{-L}\). Hence \(Q(16^nF-T-H_n)\) is greater than \(-1/4\) and less than \(4/15\). Rounding therefore recovers the integer with strict clearance on both sides. This is an absolute-origin computation of the carry. Reducing the rationals modulo \(Q\) before taking the real floor would discard it.

For a literal lag \(h\ge1\), put \(U_{n,h}=\sum_{k=1}^h16^{h-k}c_{n+k}\) and \(\tau_n=16^n\pi-H_n\). The signed phase difference is
\[
 (16^h-1)\frac{J+v/M}{Q}+U_{n,h}+\tau_{n+h}-\tau_n \pmod 1.
\]
This formula keeps the signs of both tails and avoids magnifying a first-row rounding error by \(16^h\). **Conditional.** A common lag with \(\rho N\) actual distances at least \(\eta\) on unbounded prefixes gives \(D^-(\pi;16)\le1-\rho\eta\) by the native mean-displacement inequality. Formula (2) evaluates its inputs. The estimate on their frequency is **Open**. [Native variable-lag equivalence](../phase55/w2-ex-pi-bbp-exchange-astra.md#3-cofactors-and-poles-in-aligned-bbp-heads)

**Exchange for C1/C2 (Paper proof).** There is a binary version for \(\log 2\) with the same prescribed denominator exclusions. With \(q,m\) as in Theorem 1 put \(a'=q/(3q+1),\ r'=1/(8q+3)\). Then \((a'+r')/(1+a'r')=1/3\) and
\[
 \log 2=2\bigl(\operatorname{atanh}a'+\operatorname{atanh}r'\bigr),\qquad
 F_{\log}(P,t)=2\sum_{k=0}^{m-1}\frac{(a')^{2k+1}}{2k+1}.
\]
The same termwise valuation applies. The omitted series at \(a'\) is bounded by \((a')^{2m+1}/(1-(a')^2)\), and \(\operatorname{atanh} r'<2r'\). Since \(a'<1/3\), the total positive error is again less than \(4\cdot2^{-2m}+2/q<2^{-t}\).

At even binary row \(i=2n\) let \(G_i=\sum_{3^a\le i,\ a\ge1}2^{i-3^a}/3^a\) and \(Y_i=\sum_{k=1}^i 2^{i-k}/k-G_i\). Put \(E=\operatorname{lcm}(1,\ldots,i)\) with \(E=1\) at zero. Take \(Q\mid E,\ M=E/Q,\ v=[EY_i]_M,\ \ell=\lceil\log_2 Q\rceil\). The literal missing integer of the remainder head is
\[
 J_{\log}=\left[\left\lfloor Q\left(2^i F_{\log}(Q,i+\ell+2)-G_i
          -\sum_{k=1}^{\ell+2}\frac{2^{-k}}{i+k}\right)-v/M+1/2\right\rfloor\right]_Q.   \tag{3}
\]
The omitted binary tail after the displayed sum is bounded by \(2^{-\ell-2}/(i+\ell+3)\). The scaled log-approximation error is less than \(1/(4Q)\). The difference of these errors gives the same unwrapped rounding as in (2). When the exchanged signed difference is \(C=Y_i-(2^i F_{\log}-G_i)\), the local formula reads \(J_{\log}=[Q(C-G_i)-v/M]_Q\). Combining all terms before local reduction accounts for the core head. To recover a digit of the true remainder from \(Y_i\), add the omitted total Taylor tail and subtract the omitted core tail, both on the \(2^i\) scale. [Cofactor and fourth-label conventions](../phase56/w2-ex-log-pi-cofactors-astra.md#2-the-remaining-logarithm-numerator-and-its-carry)

## 4. Exact discrepancy at the inherited prefix

**Finite certificate.** Put \(u_n=\{16^n\pi\}\). For the 192 indices \(0\le n<192\),
\[
 D_{192}(\pi;16)=u_{151}-u_{72}-\frac18,\qquad
 \frac{65397732}{10^9}<D_{192}(\pi;16)<\frac{65397733}{10^9}.
\]
In increasing order, \(u_{72}\) has rank 49 and \(u_{151}\) has rank 74, with one-based ranks. The interval with those endpoints has a deficit approaching the displayed discrepancy when both endpoints are excluded. Its interior contains 24 of the 192 points.

For a sorted sample \(x_1<\cdots<x_N\), the extreme discrepancy is
\[
 \max_i(i/N-x_i)+\max_j(x_j-(j-1)/N).
\]
Indeed interval errors are differences of values of the empirical cumulative distribution minus the identity, and its one-sided extrema occur at sample points. A supremum allows the one-sided endpoints. Here the first maximum is uniquely at rank 49 and the second uniquely at rank 74.

The verifier encloses the unscaled origin twice, once by Theorem 1 and once by a positive BBP tail, and certifies the *same unwrapped dyadic bin* of width \(2^{-40}\) at every actual shift by both methods. Distinct bins fix the sorted ranks. Each of the two scaled score gaps exceeds the maximum bin error of one point. Finally, enumerating every cyclic contiguous span of the 192 left bin endpoints independently recovers the grid discrepancy. The true discrepancy differs from it by less than \(2^{-40}\), since each of the two extremizing phases moves to the right by less than that amount. These comparisons certify the stated endpoints and ranks for this prefix.

## 5. Verification receipt and scope

**Finite certificate.** The [standalone verifier](../../scripts/phase57_w1_d2_pi_cofactors_astra.py) reads its own source for its AST audit. Its arithmetic uses integers and fractions. The audit rejects inexact literals and constructors, true division including augmented division, power syntax, and assertions. Nine negative controls exercise those rules. Run either isolated command from the repository root.

~~~sh
python -I -B scripts/phase57_w1_d2_pi_cofactors_astra.py
python -I -B -O scripts/phase57_w1_d2_pi_cofactors_astra.py
~~~

- At eight parameter values the verifier checks 24 tangent identities, all 768 retained test terms and rational containment by directed integer bounds. Four masks give 408 translated classes and 832 exact tolerance counts. Eighteen small nested stages give 171 comparisons of the full earlier denominator history. These stages test the history identity. The large recursively spaced intervals in Corollary 3 follow by proof.
- Direct BBP arithmetic independently confirms the local residue (1) and the **unwrapped** rounding in (2) on all 192 rows. The largest \(Q_n\) has 249 bits. In 177 rows \((Q_n,E_n/Q_n)>1\), and 180 rows have \(J\ne0\). At \(n=16\) the modulus is 143 and the recovered label is 10. Four additional tests at \(n=0,8,16,32\) recover the entire unwrapped BBP numerator with \(Q=E_n,v=0\). Both logarithm formulas agree with the independent Taylor/core recurrences at all 64 even rows \(2\le i\le128\), with 59 nonzero labels. Dropping \(G_i\) changes the full-modulus local answer at each of \(i=4,16,32,64\).
- Base receipt \(\mathtt{4b81542ecccd4a93427e3f1e45fbecca6b431c0b}\). Windows AMD64 CPython 3.13.13 and Hail Linux x86_64 CPython 3.14.4 each ran both modes. Hail used the identical source bytes in an anonymous memory file. All four processes exited 0 with identical raw stdout and empty stderr.
- Script, 13,644 bytes, SHA-256 \(\mathtt{2422708c499be005258dd0aefa7124255fe3d1e75de486c3c9d1ba29dd33932a}\).
- Stdout, 561 LF-only ASCII bytes, SHA-256 \(\mathtt{8228f296dd5c9a934c5e520692f5869fd6fd68545ae3f48cc7cc85f2bc1b39ab}\).
- Stderr, zero bytes, SHA-256 \(\mathtt{e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}\).

The denominator and rounding theorems received author self-review for term reduction, exact versus approximate coupling, earlier coefficient history, noncoprime complementary factors, and both signed tails. Their evidence label is **Paper proof**. The extremizing ranks and numerical interval have the finite scope stated above. Cross-model review is not independent human peer review. A limiting discrepancy margin and a new native digit-recurrence theorem for \(\pi\) remain **Open**.
