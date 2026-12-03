# Phase 43 Wave I · Track D · Positive arithmetic partitions

**Paper proof.** The original atoms \(1/(n2^n)\) of log 2 admit a positive dyadic partition with

$$
M_N\ll N(\log N)^4
  \frac{(\log\log N)^{14}}{(\log\log\log N)^9}.
$$

Here \(M_N\) is the largest index in any group meeting \([1,N]\). For every fixed open-group cap \(K\ge2\), a record argument gives a necessary log-power \(K/(K-1)\) with limsup constant at least one. A construction with chronological and digit-support multiplicity \(K\) attains the same exponent on the available bank width. There are also positive dyadic groups with \(M_G-R_G=(1-o(1))\log_2 M_G\), where \(M_G\) is the largest group index and \(2^{R_G}\) is its reduced denominator.

Cross-provider AI review is not independent human peer review. The [exact verifier](../../scripts/phase43_partitions_sol.py) certifies the specified finite instances.

## 1. Scalar banks and the actual lift bases (D1)

Write \(L=\log p\), \(l=\log L\), and \(w=\log l\), with natural logs. The scalar bank has indexed entries \(B^m/m\), \(H\le m<2H\), for \(B\ne0\bmod p\). In a fixed reduced class \(a\bmod d\), keep only that class and use \(B^{(m-a)/d}/m\). The convention for \(d=1\) is \(a=0\).

**Paper proof.** For all sufficiently large \(p\) and all \(B\), the full bank covers \(\mathbb F_p\) by subset sums at \(H=\lceil C L^4 l^{14}/w^9\rceil\). For fixed \(d>1\), the reduced-class version covers at \(H=\lceil C_d L^5 l^3\rceil\). The constants \(C,C_d\) can be fixed sufficiently large, and \(2H<p\) eventually. The power-four estimate also works in each fixed reduced class in the large-order case below.

Coverage requires at least \(\lceil\log_2 p\rceil\) available indices by counting subsets, or at least that many indices in a specified reduced class. The estimates here are eventual and do not assign a numeric threshold for all primes.

**Fourier test.** In a group of order \(V\), a missing subset-sum target forces some nontrivial Bernoulli Fourier coefficient to have absolute value at least \(1/(V-1)\), by Fourier inversion. Write the character values as \(\exp(2\pi i y_m/Q)\) using centered integer representatives. The coefficient is a product with absolute factors \(\lvert\cos(\pi y_m/Q)\rvert\). The bound \(\lvert\cos(\pi x)\rvert\le\exp(-2\|x\|^2)\) gives \(E=\sum_m (y_m/Q)^2\le\log(V-1)/2\). Here \(V=Q=p\), and \(y_m\) represents \(tB^{(m-a)/d}/m\) for some \(t\ne0\).

**External input.** In the one-dimensional prime-field case of Breuillard–Varjú, Proposition 24, the centered representatives of \(cR^i\), \(0\le i\le n\), have normalized energy greater than \(1/(8\log(4n))\) unless \(R\) is a root modulo \(p\) of a nonzero integer polynomial of degree at most \(3L\) and log Mahler measure at most \(30Ll/n\). The hypotheses are \(c,R\ne0\) and \(n\ge200Ll\). Dobrowolski bounds the log Mahler measure of a nonzero algebraic integer of degree \(D\) outside the roots of unity below by a positive constant times \((\log\log D/\log D)^3\) at large degree. The prime number theorem supplies the fixed-ratio prime counts here and in §2. [Breuillard–Varjú, §5.2](https://archive.intlpress.com/site/pub/files/_fulltext/journals/acta/2019/0223/0002/ACTA-2019-0223-0002-a001.pdf) · [Dobrowolski](https://doi.org/10.4064/aa-34-4-391-401) · [Selberg](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf)

Take \(n=\lceil c_0Ll^4/w^3\rceil\) with \(c_0\) sufficiently large. Then \(30Ll/n\le (30/c_0)w^3/l^3\), below Dobrowolski's lower bound throughout the eventual degree range up to \(3L\). At bounded degree there is a positive gap by coefficient finiteness. Nonmonic primitive integral factors and nontrivial content cost at least \(\log 2\) in log measure. An integral monic factor of measure one has roots zero or roots of unity. In fact the monic polynomials on the powers of roots in the closed unit disk have uniformly bounded integer coefficients, so all the powers belong to one finite set of roots. A nonzero \(R\) of low energy must therefore satisfy a cyclotomic polynomial \(\Phi_h\) with \(\varphi(h)\le3L\), so its order divides \(h\). For the increasing distinct primes \(q_i\mid h\), \(q_i\ge i+1\), hence \(h/\varphi(h)\le1+\log_2 h\). This first gives \(h=O(L^2)\), then \(h=O(Ll)\). Fix \(C_0\) so low energy forces order at most \(C_0Ll\).

**Large order.** Suppose \(D=\operatorname{ord}_p(B)>C_0Ll\), and put \(J=4d(n+1)\). For each prime \(k\in[H/J,5H/(4J)]\) not dividing \(Dd\), choose \(j_0\in[J,J+d)\) with \(kj_0\equiv a\bmod d\) and set \(j_i=j_0+di\), \(0\le i\le n\). All products \(kj_i\) are in the bank and \(j_i<2J<k\), so the arrays are disjoint. There are \(\gg_d H/(J\log H)\) such primes, after excluding \(O_d(L)\) divisors. The residues \(j_i y_{kj_i}\) form a geometric progression with ratio \(B^k\) of order \(D\) and a nonzero starting value. Centering after multiplication only decreases the absolute values. The progression-energy lower bound gives

$$
E\gg_d \frac{H}{J^3\log H\log(4n)} .
$$

Since \(J\asymp_d Ll^4/w^3\) and both logarithms are \(O(l)\), the right side exceeds \(L/2\) at the stated widths, choosing \(C\) sufficiently large.

**Small order in the full interval.** For \(D\le C_0Ll\), set \(T=H/D\) and use \(m=Dk\) for primes \(k\in[T,2T)\). The twist is one. Fix a small constant \(\epsilon>0\). Only \(O_\epsilon(L^3)=o(T/\log T)\) primes have \(\lvert y_m\rvert>p\epsilon/L\). For the others \(v=k y_m\) is a nonzero integer in a single residue class modulo \(p\) with \(\lvert v\rvert\le2Tp\epsilon/L\). There are \(O(1+T\epsilon/L)\) possibilities for \(v\), and each has \(O(L/\log T)\) prime divisors in the interval. The upper count divided by \(T/\log T\) is \(O(L/T+\epsilon)\), contradicting the prime count with \(\epsilon\) sufficiently small.

In this small-order argument \(T\ge C_1L^3l\) is already enough, with \(C_1\) sufficiently large to keep the bad primes below half the prime count. Thus for any fixed \(0\le\theta<1\), a common width \(\lceil C_1L^{3+\theta}l\rceil\) works for all \(D\le L^\theta\) at large \(p\). This yields a sub-fourth log-power on those orders, including whenever the actual dyadic lift annihilates the large 2-primary part and leaves order at most \(L^\theta\).

**Small order on a reduced class.** Use primes \(k\in[H/(4d),5H/(16d)]\) and the unique \(j\in[4d,5d)\) with \(kj\equiv a\bmod d\). The distinct indices \(m=kj\) are in the bank. Now \(v=m y_m\) lies in at most \(D\) residue classes modulo \(p\). At threshold \(\lvert y_m\rvert\le p\epsilon_d/(DL)\) there are \(O(D+H\epsilon_d/L)\) nonzero candidate integers \(v\). Their divisors bound the count of good primes divided by \(H/\log H\) by \(O(DL/H+\epsilon_d)\), with an absolute constant for sufficiently large \(p\) at each fixed \(d\). Fix \(\epsilon_d\) small compared with \(1/(16d)\). The \(O_{\epsilon_d}(D^2 L^3)=O_{\epsilon_d}(L^5 l^2)\) bad primes occupy an arbitrarily small fraction of the interval count by making \(C_d\) sufficiently large. This is a contradiction and lowers the fixed-class iterated-log power from 20 to 3.

**Actual lift bases.** The dyadic helper at \(q=p^e\) has index \(q2^a m\). The ratio modulo \(p\) is \(2^{-2^a}\) because \(p^e\equiv1\bmod(p-1)\). Its order is \(D_2/\gcd(D_2,2^a)\) for \(D_2=\operatorname{ord}_p(2)\). Although \(D_2\ge\log_2(p+1)\), there is no comparable lower bound on the odd part. For example, every prime divisor of \(2^{2^r}+1\) gives \(D_2=2^{r+1}\) and the ratio becomes one for \(a\ge r+1\). These primes occur for arbitrarily large \(r\) by pairwise coprimality of the Fermat numbers. The lift exponent at a fixed width and stage is prescribed up to bounded choices. For a rational ratio \(\rho\) and prime lift \(\ell\), the analogous order is \(\operatorname{ord}_p(\rho)/\gcd(\operatorname{ord}_p(\rho),\ell^a)\). Thus the construction needs a special family and it includes low orders. Quadratic cardinality guarantees for restricted sumsets of polylogarithmic size are insufficient for coverage of the field. The estimates above improve the iterated logs. A scalar power below four, including via stronger energy or inverse concentration in the special family, remains open.

## 2. Mixed precision, several ratios and composite banks (D2)

**Paper proof.** Fix \(r_0\) coordinates with positive pole orders \(s_i\), \(S=\max_i s_i\), and integer polynomials \(P_i\). Let \(Q=\operatorname{lcm}_i Q_i\) with \(Q_i\ge2\). Assume \(P_i(0)\) and \(B_i\) are units modulo \(Q_i\), and require pairwise coprime moduli among coordinates sharing any one pole order. For \(Q\) sufficiently large put

$$
H=\left\lceil C(\log Q)^{4S+4}\log\log Q\right\rceil .
$$

If the least prime factor of \(Q\) exceeds \(2H\), the vectors \((B_i^mP_i(m)/m^{s_i}\bmod Q_i)_i\) for \(H\le m<2H\) cover the whole product by subset sums. Each target uses one common subset. The constant depends on the fixed orders, degrees and coordinate count. For \(Q_i=p^{A_i}\) with fixed precisions this gives \(O((\log p)^{4S+4}\log\log p)\), down from \(O((\log p)^{4S+5}(\log\log p)^2)\). With growing precisions the \(Q\)-version still imposes its least-prime condition. In the common-ratio situation, invertible triangular changes give further covered polynomial-weighted coordinates, and dependent coordinates can be computed from a basis.

**Proof.** Use the Fourier test with coefficients \(t_i\bmod Q\) obtained by multiplying coefficients modulo \(Q_i\) by \(Q/Q_i\). Lift the ratios to units modulo \(Q\) by the Chinese remainder theorem. Then \(y_m\) represents \(\sum_i t_i B_i^mP_i(m)/m^{s_i}\), and \(E\le r_0\log Q/2\). Drop inactive terms and let \(s\) be the largest active order. Set

$$
d_0=S+\max_i\deg P_i,\qquad
r=\left\lceil 2r_0(d_0+1)\log_2 Q\right\rceil+2,\qquad J=10000r^2 .
$$

The disjoint arrays \(m=kj\) use primes \(k\in[H/J,5H/(4J)]\) and \(J\le j\le\lfloor3J/2\rfloor\). Some array has \(\sum_j(y_{kj}/Q)^2\ll(\log Q)J\log H/H\). With \(z_j=j^s y_{kj}\), the modular sequence is

$$
z_j\equiv F(j)=\sum_i t_i k^{-s_i}(B_i^k)^j j^{s-s_i}P_i(kj)\pmod Q .
$$

The exponential-polynomial degrees are at most \(d_0\). At zero, only the highest active order survives. For a coordinate of this order with nonzero \(t_i\), some prime power dividing \(Q\) detects \(t_i\). No other coordinate of that order can have a nonzero coefficient on that prime-power component, by coprimality of their moduli and the factors \(Q/Q_i\) in the coefficients. The factor \(P_i(0)\) is a unit there. Hence \(F(0)\ne0\bmod Q\). This includes distinct orders, when there is only one surviving coordinate.

For each integer step \(u\ge1\), send the binary vectors \((b_v)_{0\le v\le r}\) to the residues \(\sum_v b_v(B_i^k)^{uv}v^b\bmod Q\), over \(i\) and \(0\le b\le d_0\), using \(v^0=1\). There are at most \(Q^{r_0(d_0+1)}\) images. Subtracting two colliding vectors and trimming gives a relation polynomial \(P_u^*\) of degree at most \(r\), with coefficients \(0,\pm1\) and both end coefficients \(\pm1\). It annihilates \(F\) with step \(u\) by the binomial formula. For shifts within the array, Cauchy–Schwarz bounds the corresponding integer sum by

$$
Q\sqrt{r+1}(2J)^s
 \left(\sum_j(y_{kj}/Q)^2\right)^{1/2}<Q .
$$

The normalized square is \(O((\log Q)J^{2s+1}(r+1)\log H/H)\). Taking \(C\) large enough yields strictness at this width. This saves a factor of \(r\) over bounding each summand by the worst lift. The relation holds over the integers because it is a multiple of \(Q\).

Extend the array to \(Z_j\) on all integers by \(P_1^*(T)\), with \(T\) the shift. The ends are units, giving uniqueness over the integers and modulo \(Q\), so \(Z_j\equiv F(j)\bmod Q\). Let \(u=\lfloor J/(8r)\rfloor\). The sequence \(P_u^*(T^u)Z_j\) satisfies \(P_1^*(T)\) and vanishes on at least \(r\) consecutive array starts, hence vanishes everywhere. On the grid \(ui\), the first array run of \(\deg P_u^*\) entries starts at \(i=\lceil J/u\rceil\le10r\) and has entries bounded by \(Q\). Backward recurrence at most doubles the running absolute sum each step. It follows that \(0<|Z_0|\le2^{10r}rQ\).

For each prime \(\lambda\le J/(4r)\), the array contains \(r\) consecutive multiples \(\lambda i\) with \(\lambda\mid Z_{\lambda i}\) because \(s\ge1\). The companion matrix of the step-one recurrence, raised to power \(\lambda\) and reduced modulo \(\lambda\), gives an invertible recurrence of degree at most \(r\) for the sampled sequence by Cayley–Hamilton. Its zero run forces \(\lambda\mid Z_0\). The log of the resulting primorial is \((1+o(1))2500r\), exceeding \(\log(2^{10r}rQ)\). This is a contradiction.

With overlapping moduli at the same highest order, opposing character coefficients can cancel the constant term even for different ratios. Identical ratios with identical orders and weights can give a diagonal obstruction. Full simultaneous coverage for different ratios at the same order and prime remains open here.

## 3. Global scheduling and fixed prime support (D3)

**Paper proof.** Fix retained primes \(\mathcal S\) containing all prime divisors of \(b\), and a ratio \(0<\rho=u/b<1\) in lowest terms. For finitely many positive rows \(P_i(n)\rho^n/n^{s_i}\) with integral polynomial weights and \(s_i\le S\), a common partition in \(\mathbb Z[1/\mathcal S]\) exists exactly when, for each \(p\mid u\) outside \(\mathcal S\), the sum of negative-valuation atoms in every coordinate is \(p\)-integral. It can preserve every \(\mathcal S\)-smooth index as a singleton. Its deadline is \(M_N\ll N(\log N)^{4S+4}\log\log N\), with the sharper scalar bound of §1 for \(S=1\). The common ratio is used in the exceptional-prime argument. The several-ratio coverage in §2 is a local statement.

The tests are finite since \(v_p(P_i(n)\rho^n/n^{s_i})\ge n v_p(u)-S\log_2 n\) at \(p\mid u\) outside \(\mathcal S\). Adding the finitely many groups meeting a pole shows necessity. For sufficiency put all such terms in the initial seed. Smooth singletons are integral at those primes. No subsequent term is a pole there.

At cutoff \(X\) use all unused nonsingleton indices through \(X\). Let \(U(X)\) be the maximum of one and the bank widths for ordinary \(p\le X\), where ordinary means in the eventual theorem range and with \(2h(p)<p\). Set \(T=XU(X)\); a larger monotone majorant for \(U\) works as well. Process unprotected \(p\nmid bu\) in decreasing order and \(q=p^e\le X\) in decreasing \(e\). For an ordinary step take the first lift \(F=q\ell^a\) with \(Fh(p)>T\), where \(\ell\in\mathcal S\) is fixed, and offer \(Fm\) for \(h(p)\le m<2h(p)\). Then \(Fh(p)\le\ell T\), and the largest unprotected factor of a helper is \(p\) at depth \(e\). Other unprotected primary factors divide \(m<p\). In the basic reciprocal-power coordinate \(j\), multiplication by \(q^j\) gives \(\ell^{-aj}(\rho^F)^m/m^j\). Use precision \(p^j\) to lower the bound from \(ej\) to \((e-1)j\), and expand the original polynomial weights in the basic coordinates plus integral terms. Distinct labels \((p,e)\) give disjoint banks. These steps also apply to an arbitrary finite seed with unprotected primary factors at most \(X\) when the helper window is disjoint from it.

At a fixed exceptional \(p\nmid bu\), form the Vandermonde matrix \(V\) with columns \(v_i=(\ell^{-ij})_{j=1}^S\), \(0\le i<S\), put \(K_0=v_p(\det V)\), and set \(P=p^{S(K_0+1)}\). Its column span modulo \(P\) contains all \(p^{K_0}\)-divisible vectors by the adjugate identity. At depth \(e\) use \(p^{e+K_0}\ell^a>T\), with \(a\equiv i\bmod D\) per column, \(D\ge S\) a fixed multiple of \(\operatorname{ord}_P(\ell)\). The first \(P-1\) such lifts per column give unit multiples of \(v_i\bmod P\) after scaling, and their scalar coefficients have all subset sums modulo \(P\) since translation by a unit enlarges every proper nonempty reached set. The scaled target is divisible by \(p^{K_0}\), so the correction gives the required \(j(K_0+1)\) digits of precision. Only the active unprotected prime divides these helpers, with distinct shifted depths for different steps. Their indices are at most \(C_pT\) because the starting prime power is at most \(p^{K_0}X\) and all lift counts and spacings are fixed. For a scalar coordinate \(K_0=0\). This argument includes \(p=2\) when unprotected. [Phase 42 exceptional-prime construction](../phase42/w1-partitions-astra.md#3-global-deadlines-rational-ratios-and-polynomial-weights)

All helpers fit in \((T,CT]\) with one fixed \(C\). Geometric stage cutoffs \(X_i=X_0R^i\) with \(R>C\) give disjoint helper windows. Earlier helpers are excluded from later seeds. Every index is used by its first covering cutoff, and a group meeting \([1,N]\) has appeared by the first \(X_i\ge N\), with closing index at most \(CX_iU(X_i)\). Thus repeated descents and exceptional primes cost only one width. Positivity and convergence justify regrouping. **Conditional.** Width \(O(\log p)\) for the actual lift ratios with the same below-\(p\) cofactor property gives \(O(N\log N)\). The optimal logarithmic deadline remains open.

## 4. Chronology, digit support and carry (D4)

Let \(u_G=\min G\), and write \([\alpha_G,R_G]\) for the first-to-last nonzero binary columns of its positive dyadic sum. Use \(\Omega(N)=\#\{G:u_G\le N<M_G\}\) and \(\mu(t)=\#\{G:\alpha_G\le t\le R_G\}\). The incoming carry \(C_t\) is the floor of the sum of all binary tails after \(t\), scaled by \(2^t\).

**Paper proof (necessary deadline).** For each fixed \(K\ge2\), any partition of the log-two atoms with fixed finite retained support containing 2 and eventual \(\Omega\le K\) satisfies

$$
\limsup_{N\to\infty}\frac{M_N}{N(\log_2 N)^{K/(K-1)}}\ge 1 .
$$

Use the known universal lower bound \(f(N)=N(\log_2 N-2\log_2\log_2 N-O_{\mathcal S}(1))\). Let \(u_i,m_i\) be the minima and maxima of groups setting successive records in \(M_N\). There are infinitely many, and \(m_i=M_{u_i}=M_{u_{i+1}-1}\). If \(u_{i+K}<m_i\), all \(K+1\) records starting with \(i\) are open at \(u_{i+K}\). Thus \(u_{i+K}\ge m_i\) eventually. If the limsup were less than one, choose \(c<1\) with \(m_i\le c u_i(\log_2 u_i)^a\) eventually, \(a=K/(K-1)\). Comparing to \(f(u_{i+1}-1)\) gives \(u_{i+1}/u_i=O((\log_2 u_i)^a)\), hence equivalent logarithms, and then \(u_{i+1}\le(c+o(1))u_i(\log_2 u_i)^{a-1}\). Iterating \(K-1\) times from \(i+1\) gives \(u_{i+K}\le(c^{K-1}+o(1))u_{i+1}\log_2 u_{i+1}\). But \(u_{i+K}\ge m_i\ge (1-o(1))u_{i+1}\log_2 u_{i+1}\). This proves the bound including its constant. The two-open-group bound is BA-130 in the Phase 42 registry. BA-131 concerns real-error template obstructions. [Fixed-support lower bound, Theorem 3.1(d)](../phase42/w1-partitions-gemini.md) · [Phase 42 two-record proof](../phase42/w3-cross-track-exploitation-astra.md#2-why-the-sharp-overlap-construction-spends-two-bank-widths)

**Paper proof (construction).** Use \(U(X)=\lceil c(\log X)^4(\log\log X)^{14}/(\log\log\log X)^9\rceil\) with fixed \(c\) covering §1 and \(X\) sufficiently large for monotonicity. Complete each stage by §3 and attach the first power of two \(m_i\) above \(CX_iU(X_i)\). It uniquely maximizes \(f(n)=n+v_2(n)\), so the reduced binary depth is \(R_i=m_i+\log_2 m_i\). Fix \(A>1\) with \(A^{K-1}>4C\) and choose \(X_0\) sufficiently large. Set

$$
X_{i+1}=\left\lceil A X_i U(X_i)^{1/(K-1)}\right\rceil .
$$

Helper windows and markers are disjoint because \(X_{i+1}U(X_{i+1})/(X_iU(X_i))\to\infty\). For fixed \(j\), \(U(X_{i+j})\sim U(X_i)\) and \(X_{i+j}\sim A^jX_iU(X_i)^{j/(K-1)}\). Thus \(X_{i+K-1}>R_i\). Also the first helper of stage \(i-K+1\) is above \(X_{i-1}+1\) eventually since the latter cutoff is only \(K-2\) steps beyond \(X_{i-K+1}\). Still earlier markers lie below \(X_{i-1}\). Consequently the stage \(i\) minimum is exactly \(X_{i-1}+1\) eventually. At every stage the minimum is greater than the preceding cutoff. The geometric tail bound gives \(\alpha_i\ge u_i\); the individual atom at \(u_i\) gives \(\alpha_i\le u_i+\lceil\log_2 u_i\rceil\). Stage \(i+K\) starts beyond both endpoints of stage \(i\). Stage \(i+K-1\) starts at \(X_{i+K-2}+1=o(m_i)\) for large \(i\), even with the \(O(\log u_{i+K-1})\) binary offset. Hence both multiplicities are at most \(K\) and both limsups equal \(K\). At column \(R_i+1\) there are at most \(K-1\) packet contributions. Such columns occur arbitrarily late and ensure that every scaled tail is strictly less than \(K\), so \(C_t\le K-1\).

For \(X_{i-1}<N\le X_i\), the last possible group meeting \([1,N]\) has marker \(O(X_iU(X_i))=O(NU(N)^{K/(K-1)})\). For this particular schedule the bound is also attained in order along \(N=X_i+1\), which is the next stage minimum and has deadline \(m_{i+1}\). At \(K=2\) this gives \(N(\log N)^8(\log\log N)^{28}/(\log\log\log N)^{18}\) with carry at most one. At \(K=3,4\) the log-powers are six and \(16/3\). **Conditional.** If \(U(X)=O(\log X)\), the two log-powers match for every fixed cap. **Open.** The optimal upper bound for each cap, including any decrease of the log-power eight at cap two.

## 5. Reduced-depth cancellation (D5)

**Paper proof.** For growing integer \(L\) put \(A_L=L^4\lceil\log_2 L\rceil^{14}\). Pick \(r,s\) with \(5^r\in[A_L,5A_L)\), \(7^s\in[A_L,7A_L)\), and take the unique CRT representative \(E\in[W,2W)\), \(W=2^{L+1}5^{r+1}7^{s+1}\), satisfying

$$
E\equiv 3^{-1}+2^L\pmod{2^{L+1}},\qquad
E\equiv5^r\pmod{5^{r+1}},\qquad
E\equiv1+7^s\pmod{7^{s+1}}.
$$

Then \(E\equiv3\bmod4\), \(v_2(3E-1)=L\), \(v_5(E)=r\), and \(v_7(E-1)=s\). The atoms at \(E-1,E\) have common depth \(E\). Their sum \((3E-1)/(E(E-1)2^E)\) has binary depth exactly \(E-L+1\) and odd denominator greater than one since \(\gcd(3E-1,E)=1\). Every odd primary factor of the two indices is at most \(\max(5^r,7^s,E/5^r,(E-1)/7^s)\le E/A_L\). Complete the pair by the arbitrary-seed version of §3 with \(X=\lceil E/A_L\rceil\). Because \(\log E\asymp L\), the scalar stage width is \(O(A_L/(\log\log L)^9)\). The helpers have indices and depths \(o(E)\), so they clear the odd denominator and preserve the exact binary depth of the top pair. Finally \(\log_2 E=L+8\log_2 L+28\log_2\log_2 L+O(1)\), giving

$$
M_G-R_G=L-1=\log_2 M_G-8\log_2\log_2 M_G
  -28\log_2\log_2\log_2 M_G+O(1).
$$

These positive dyadic groups have \(M_G=\max_{n\in G}f(n)=E\) and embed individually into infinite partitions by reserving the completed group before §3. The coefficient improves the preceding cubic-family coefficient \(1/3\). Both the odd denominator and the binary depth decrease relative to the input denominators.

**Congruences and bounds.** For any finite group put \(E_G=\max_{n\in G}f(n)\), \(D=\operatorname{lcm}_{n\in G}\operatorname{odd}(n)\), and \(T=\sum_{n\in G}(D/\operatorname{odd}(n))2^{E_G-f(n)}\). The odd denominator is one exactly when \(T\equiv0\bmod D\). The binary drop is \(\min(E_G,v_2(T))\); its congruence for at least \(h\le E_G\) bits uses only \(f(n)>E_G-h\). If exactly two atoms lie deeper than \(R_G\), they tie at \(E_G\). For their odd parts \(d_1,d_2\), the drop satisfies \(E_G-R_G\le v_2((d_1+d_2)/\gcd(d_1,d_2))\le\lfloor\log_2 M_G\rfloor+1\), since the remaining atoms are already integral after scaling by \(2^{R_G}\). The first inequality is equality if every other atom is shallower than the reduced binary depth of the pair. The two-atom coefficient one is therefore optimal. The preceding general upper bound with \(k\) deep atoms is \(\binom{k}{2}\log_2 M_G+k-1\). [Phase 42 tail bound, Theorem 2.2](../phase42/w1-partitions-gemini.md)

A group-specific refinement uses the reduced odd denominator \(Q_h\) of the positive sub-tail \(V_h=\{n:f(n)>h\}\), for each \(h\ge R_G\) with \(V_h\ne\varnothing\). Put \(m_h=\min V_h\) and \(h^+=\min_{n\in V_h}f(n)\). The sub-tail has binary depth at most \(h\) by subtraction of the other atoms, so its sum is at least \(1/(2^h Q_h)\). It is strictly less than \(2^{1-m_h}/m_h\) by the geometric bound. Consequently \(2^{h^+-h-1}<Q_h/\operatorname{odd}(m_h)\). Summing the corresponding log bounds over successive distinct levels, starting with \(h=R_G\), gives the Phase 42 bound with the actual \(Q_h\) in place of the lcm. In particular, an odd-denominator saving in a sub-tail lowers the maximum permissible next depth gap. This refines the bound for a specified packet without improving the general quadratic order in \(k\).

**Finite certificate.** Adjoin \(699050,699051\) to the set

    3, 5, 6, 7, 9, 18, 21, 22, 25, 31, 62, 86, 93, 124, 129, 172, 186,
    217, 287, 5419, 10838, 32514, 43352, 48771, 54190, 65028, 75866

The resulting 29-atom packet has denominator \(2^{699031}\), a drop of 20. The two deepest atoms have that same binary depth on their own and a nontrivial odd denominator. Seven CRT replays check the exact primary valuations and cap. **Open.** A family with coefficient greater than one and at least three deep atoms, superlogarithmic drops, and improved general dependence on \(k\).

## 6. Series localization (D6)

**Paper proof (original odd Taylor rows).** At odd \(n\ge1\), the positive Taylor terms for BC-10, BC-25 and BC-26 are respectively \(2^{1-n}/n,\ 2^{-(n+1)/2}/n,\ 2\cdot3^{-(n+1)/2}/n\). The last follows from \(2\operatorname{atanh}(1/\sqrt3)=\log(2+\sqrt3)\) and the Taylor expansion. The other arguments of the inverse hyperbolic tangent are \(1/2\) and \(1/\sqrt2\), respectively. Use a free odd lift \(\ell=3\), so \(F=q3^a\) for every active \(q=p^e\). Use odd \(m\) in the bank for \(Fm\). After scaling by \(q\), each atom modulo \(p\) is a common unit times \(B^{(m-1)/2}/m\). The \(p-1\) unit lifts at exceptional odd \(p\) also stay on the odd ray. The unsplit Taylor rows localize in radix six for BC-10 and BC-25, and radix three for BC-26, with deadline \(O(N(\log N)^5(\log\log N)^3)\) in either row or denominator indices. Retaining additional fixed primes and protecting smooth odd singletons is compatible with these banks. The unsplit dyadic BC-10 and BC-25 Taylor cases remain open.

**Paper proof (higher polylogs).** The common partition of §3 applies to every fixed collection of \(\operatorname{Li}_j(u/b)\) and polynomial-weighted companions at the same ratio, under the finite pole criterion. Retaining \(\{2,3\}\) for argument \(2/3\) absorbs all numerator primes. The exponent is 24 for \(\operatorname{Li}_5(2/3)\) and 28 for \(\operatorname{Li}_6(2/3)\), with one iterated-log factor, simultaneously with all lower orders under the corresponding maximal order.

**Paper proof (mixed whole rows).** Keep each original BBP row, harmonic difference \(b^{-n}(1/n-1/(n+1))\), or adjacent positive BC-24 pair whole and add a separate positive clean series for the helpers. Seed the unused original and clean rows through \(X\) and run §3 on the clean series with cap \(16X\). Use \(2^{-n}/n\) for full BBP, \(b^{-n}/n\) for harmonic differences, or \(3^{-n}/n\) for BC-24. The whole original rows have no primary factors exceeding the cap and stay whole in the resulting one-width deadline. The auxiliary series changes the represented value. [Phase 41 whole-row mixed construction](../phase41/w1-partitions-astra.md#4-whole-rows-delay-and-a-factorial-obstruction)

**Paper proof (positive dissections of the original values).** Number rows by \(n\ge1\), with \(k=n-1\) for BBP and BC-24. A harmonic difference is at least \(b^{-2n}/n\) since \(b^n\ge n+1\), with equality only at \(b=2,n=1\). The BBP bracket is at least \(12/((8k+1)(8k+4))\) by grouping its three negative fractions against the positive one. Thus the whole row is at least \(3\cdot16^{-n}/n^2\), greater than \(256^{-n}/n\). The BC-24 pair \((2/3)9^{-k}(1/(4k+1)-1/(3(4k+3)))\) exceeds \(9^{-n}/n\), and the BC-25 row \(2^{-n}/(2n-1)\) exceeds \(2^{-(n+1)}/n\). Split off the displayed clean term from each row. The remaining terms are positive after omitting the single possible zero. Their off-radix denominators divide the lcm of the original denominators and \(n\) away from the radix. Use the clean terms alone as §3's helper bank, with a common scalar ratio and a front coefficient that is a unit at all unprotected primes. Complete the unused pieces through each cutoff on the same row clock. This gives the scalar one-width deadline in the original radix, including radix 2 for the BBP dissection, radix 3 for BC-24, and radix 2 for BC-25. The pieces can enter different groups.

**Paper proof (synchronized dissection).** Take the five coordinates harmonic differences at base \(b\ge2\), BBP, BC-24 pairs, BC-25 and BC-26. Retain the primes of \(6b\). Split off \(c_{j,n}=(144b)^{-n}/n^j\) in coordinate \(j\). The preceding lower bounds, \(2\cdot3^{-n}/(2n-1)>3^{-n}/n\), and \(n\le2^{n-1}\) give strict positivity of each residual. Its original denominators come from the indicated linear forms, and \(\gcd(n,n+1)=1\) for harmonic differences. Thus, after subtraction, residual poles through \(X\) satisfy the cap \(j\lfloor\log_p(16X)\rfloor\) in coordinate \(j\). At each stage take all unused residual and clean vectors through \(X\) as seed. Take helpers only from the clean vectors and run the ordinary and exceptional joint descents of §§2–3 at cap \(16X\). The partition uses one shared subset of clean vector indices per step. It localizes all five original values with a common \(O(N(\log N)^{24}\log\log N)\) deadline. Any extra fixed primes can be retained and their joint smooth clean indices isolated. Residuals still enter the pole descent at smooth clock indices since the linear denominators can have unprotected primes.

**Paper proof (blocks from the character series).** There is a separate dyadic dissection of BC-24, BC-25 and BC-26 directly from their Dirichlet series. For \(n\ge1\), take one character period per positive row. For BC-24 its row is \(1/t-1/(t+1)\) with \(t=3(n-1)+1\). For BC-25 and BC-26 take \(t=d(n-1)+1\), with \((d,a,b)=(8,2,4)\) and \((12,4,6)\), respectively. The row is

$$
\frac1t-\frac1{t+a}-\frac1{t+b}+\frac1{t+a+b}
=\frac{ab(2t+a+b)}{t(t+a)(t+b)(t+a+b)} .
$$

In each case the sum in original order converges by the periodic signs, and the positive row sums are summable. Each positive row is at least \((12n)^{-4}\) and all denominator primary factors are at most \(12n\). For each individual series split off \(2^{-20n}/n\); it is strictly smaller than the row since \(12^4<2^{20}\) and \(n\le2^{n-1}\). The same single-width descent gives the scalar dyadic deadline. For a common partition take three clean coordinates \(2^{-20n}/n^j\), \(j=1,2,3\), in these three rows and use the simultaneous descent at cap \(12X\). This gives \(O(N(\log N)^{16}\log\log N)\) in radix two, with the option of retaining more primes and protecting smooth clean vectors. These are dissections of the positive character-period blocks. A mixed-series variant keeps each block whole by using a separate clean helper stream.

**Conditional.** Standalone whole BBP, harmonic or BC-24 pair localization would follow from fresh disjoint banks of the corresponding whole rows, giving the scaled subset-sum coverage at every active prime power, with all other unprotected poles at smaller primes and under the seed cap. The co-pole condition is open for those standalone alphabets. The factorial obstruction persists. At a terminal index \(M\), multiplication by \(b^M M!\) forces all prime factors of \(M\) and \(M-1\) into the retained support enlarged by the primes of \(b(b+1)\). Only finitely many consecutive pairs are smooth over any fixed prime set. [Factorial-row proof and smooth-pair input](../phase41/w1-partitions-astra.md#4-whole-rows-delay-and-a-factorial-obstruction)

## Evidence ledger and reproduction

- **Paper proof.** §§1–3 give scalar and mixed-precision banks, composite coverage under a least-prime condition and a global one-width deadline. §4 gives upper and lower bounds for every fixed cap. §§5–6 establish the stated cancellation family and series transfers.
- **Finite certificate.** The verifier scans all smaller candidate widths in its scalar and mixed-precision samples and checks 899 joint residues in a composite example. It sums the 29-atom drop-20 packet, checks the CRT input data at seven levels, and replays marked prefixes with both multiplicities \(K\) for \(K=2,3,4\). It checks whole and dissected BBP examples, two synchronized coordinates, positive character-block dissections, a native BC-26 Taylor packet, a common group for orders 1–3 at \(2/3\), and groups for orders 5 and 6. Its embedded AST audit rejects floating and complex literals and casts, true division, unguarded exponentiation and unapproved imports.
- **Conditional.** Logarithmic-width implications and the standalone whole-row bank criterion are stated at their point of use.
- **External input.** Breuillard–Varjú, Dobrowolski and the PNT enter the scalar proof. The PNT also enters the joint proof. The record bound uses the earlier fixed-support lower bound. The factorial exclusion uses fixed-support smooth-pair finiteness.
- **Open.** A scalar log-power below four, the optimal finite-cap deadlines, equal-order distinct ratios, larger depth drops with more than two deep atoms and the specified unsplit series. No digit-distribution or benchmark status follows from these results.

The finite scalar scan finds least common widths \(7,8,10,12,12\) for \(d=1\) at \(p=17,29,53,101,127\). For \(d=2\) the widths at \(p=53,101,127\) are \(19,21,21\). For \(d=3\) at \(p=101,127\) they are \(33,34\). The other scalar pairs in that grid have no successful common width with \(2H<p\). The mixed precisions \(p,p^2\) with orders 1 and 2 and both ratios in \(\{1,2,3\}\) have least shared width 21 for each of \(p=43,47\). The equal-order weighted composite test has width 14 for moduli 29 and 31.

Run python -B scripts/phase43_partitions_sol.py from the repository root.
