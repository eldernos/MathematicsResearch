# Euler's dyadic floor and ternary digit transitions

**(a) Quantified target.** Write \(C_n=2^n\|2^ne\|\), where the norm is distance to the nearest integer. Can \(3/2\) be a subsequential limit as \(n\to\infty\)? How large a lower bound holds for \(\liminf C_n\)? Does the number \(T_e(N)\) of transitions among the first \(N\) binary digits have leading coefficient greater than one relative to \(\log_2 N\)?

**(b) Closest existing theorem.** The previous floor was \(\liminf C_n\ge3/2\). At reduced dyadic denominators every bounded sequence approaches the set of odd half-integers. The even members of the interleaved convergent denominators are powers of two only at 4 and 32. [Phase 52, §2](../phase52/w1-de-e-pi-stoneham-astra.md) · [Phase 51, §3, exact valuations](../phase51/w1-de-classical-labs-astra.md) · [Lean lattice and floor theorems](../../NormalityChecker/ClassicalDigitObstructions.lean) · [Lean denominator valuations](../../NormalityChecker/GlobalArithmeticBounds.lean)

**(c) First missing implication.** Attaining \(73/2\) is equivalent to infinitely many solutions of \(73D_k+D_{k-1}=2^{n+1}\). Every sufficiently large solution has \(k\) even (\(k\equiv386\bmod4096\)) and \(n\equiv8\bmod5544\) (i.e., \(N=n+1\equiv9\bmod5544\)). For a larger binary transition coefficient, a positive mean of \(\log_2(2n_i/n_{i+1})\) per dyadic block of transition starts is still missing.

**(d) Proposed arithmetic input.** Exact 2-adic distances for \(D_k/D_{k-1}\) locate the possible index classes. At an auxiliary integer \(r\), every odd prime dividing \(k-r\) sees the same signed Padé form as at \(r\). Taking the Jacobi symbol over the odd part of \(k-r\) couples the index and the power-of-two exponent. The analogous 3-adic distance formula at \(0,1,-1\) controls all three ternary digits.

**(e) Strongest counterexample.** \(D_2-7D_1=0\), and the nonzero valuations of this fixed form are unbounded. The first surviving form has \(73D_2+D_1=512\) and arbitrarily high divisibility on the even index class. Every fixed modulus admits solutions at arbitrarily large indices and exponents. For the transition deduction, starts \(n_{i+1}=2n_i-\lceil\log_2 n_i\rceil\) give only \(\log_2 N+O(1)\) transitions.

**(f) Smallest useful success and achieved result.** **Paper proof** with a **Finite certificate** in §4 (all floor and window bounds hold asymptotically for \(n\ge n_0\) with \(n_0\) effective in principle—e.g. \(k>87{,}616\) pins the half-integer at \(U=37\)—though no explicit \(n_0\) is computed). The four product-three forms have valuation 1 or 2. The global lower bound is \(\liminf C_n\ge73/2\). On \(n\not\equiv8\bmod5544\) (the sole surviving class has \(k\equiv386\bmod4096\) and \(N=n+1\equiv9\bmod5544\)), and on shifts where the nearest integer rounds down, the lower bound is \(79/2\). For fixed \(U\), at most \(O_U(1+\log^* N)\) shifts through \(N\) have \(C_n\le U\). Every sufficiently late ternary digit window \([n+1,2n]\) contains a transition. Attainment of \(73/2\) and a larger binary transition coefficient remain **Open**.

Lane W1-E, based on revision fb72071421ae0f843a0f461b8b4a63b7a3ffc7c8. Fractional digit positions start at one.

## 1. Exact 2-adic distances on three index classes

**Paper proof.** Set \(D_0=D_1=1\), \(E_0=1,E_1=3\), and use \(X_{k+1}=(4k+2)X_k+X_{k-1}\) for both sequences. Relative to the regular continued fraction \(e=[2;1,2,1,1,4,1,1,6,\dots]\) with convergents \(h_i/q_i\), these Padé pairs are precisely the subsequence \((E_k,D_k)=(h_{3k-2},q_{3k-2})\) for \(k\ge1\) (satisfying \(E_kD_{k-1}-E_{k-1}D_k=2(-1)^{k-1}\)), while the interleaved convergents have denominators \((D_k\pm D_{k-1})/2\) (the product-one forms). Set \(F_{a,b}(k)=aD_k+bD_{k-1}\). Extend \(D\) backwards by the recurrence, so \(D_{-j-1}=-D_j\) for \(j\ge0\). All \(D_j\) are odd. Put \(R_j=D_j/D_{j-1}\), viewed as a rational with odd denominator. Then

$$
R_{j+1}=4j+2+1/R_j,\qquad R_{-j}=1/R_j,\qquad R_0=-1.
$$

The residues \(D_j\bmod 8\) repeat \(1,1,7,7\), by the recurrence and its coefficient period. Thus \(R_j\equiv1\bmod8\) for odd \(j\) and \(-1\bmod8\) for even \(j\). For odd \(j>1\) the previous even-index valuation of the half-difference gives \(v_2(R_j-1)=3+v_2(j^2-1)\ge6\). Also \(R_1=1\). We put \(v_p(0)=+\infty\). [Exact half-difference and half-sum formulas](../phase51/w1-de-classical-labs-astra.md)

For distinct even integers \(k,t\),

$$
v_2(R_k-R_t)=2+v_2(k-t). \tag{1}
$$

Take \(h>0\) even and let \(\Delta_j=R_{j+h}-R_j\). Subtraction gives

$$
\Delta_{j+1}=4h-\frac{\Delta_j}{R_{j+h}R_j}. \tag{2}
$$

At \(j=1\), \(v_2(\Delta_1)=3+v_2(h(h+2))>2+v_2(h)\). Dividing (2) by \(4h\), the parity of the resulting 2-adic integer flips at each step since both denominator factors are units. The recurrence also runs backwards. Hence \(\Delta_j/(4h)\) is odd at even \(j\), proving (1).

For odd \(a,b\) with \(b\equiv a\bmod8\), and each \(M\ge3\), **exactly one** even residue \(k\bmod 2^{M-2}\) solves \(F_{a,b}(k)\equiv0\bmod 2^M\). Indeed (1) gives an injection from the even index classes onto the units \(R\equiv-1\bmod8\) at this precision, and the two finite sets have equal size. The classes are compatible. Equivalently there is one even 2-adic integer \(z_{a,b}\) with

$$
v_2(F_{a,b}(k))=2+v_2(k-z_{a,b}) \qquad(k\ {\rm even}).
$$

For \(b\not\equiv a\bmod8\) the even-index valuation is \(v_2(b-a)<3\). On odd indices \(F_{a,b}(k)/D_{k-1}\equiv a+b\bmod64\), which determines the valuation whenever \(64\nmid a+b\). In particular \(ab\equiv3,5\bmod8\) gives \(v_2(F_{a,b}(k))\le2\) on **both** parities, with no size restriction on the coefficients. The root formula gives an ordinary logarithmic bound when the root is a known integer \(t\), away from \(k=t\). In general one still needs an estimate on the approximation of the specific 2-adic root by ordinary positive integers.

There is also an exact formula on each odd class. For distinct odd \(k,t\) with \(k\equiv t\bmod4\),

$$
v_2(R_k-R_t)=4+v_2(k-t). \tag{1a}
$$

Take \(4\mid h\), \(h>0\). The seed above now has \(v_2(\Delta_1)=4+v_2(h)\) since \(v_2(h+2)=1\). Put \(V_j=R_{j+h}R_j\). Applying (2) twice gives \(\Delta_{j+2}=4h(1-1/V_{j+1})+\Delta_j/(V_jV_{j+1})\). For odd \(j\) both factors of \(V_{j+1}\) are \(-1\bmod8\). The first term has valuation at least \(5+v_2(h)\), and the second has valuation \(4+v_2(h)\) whenever \(\Delta_j\) does. Propagate in both directions. Each of the two odd classes consequently maps bijectively from its residues modulo \(2^{M-4}\) onto \(1\bmod64\) at precision \(2^M\), for \(M\ge6\). If \(64\mid a+b\), there is a unique root \(z\) on each of the two classes and \(v_2(F_{a,b}(k))=4+v_2(k-z)\) there. This completes the valuation description for every fixed odd pair, including the cases where the unknown root controls the answer.

## 2. All four forms and the next two products

**Paper proof.** At product three the two plus forms \(D_k+3D_{k-1}\) and \(3D_k+D_{k-1}\) both have \(v_2=2\) for odd \(k\), \(1\) for even \(k\). The two minus forms \(D_k-3D_{k-1}\) and \(3D_k-D_{k-1}\) both have \(v_2=1\) for odd \(k\), \(2\) for even \(k\). Substitute \(R_k=\pm1\bmod8\). At product five the plus forms have valuations 1 and 2 at odd and even indices respectively, and the minus forms have valuations 2 and 1.

At product seven, both plus forms have valuation 3 for odd \(k\) and 1 for even \(k\). Both minus forms have valuation 1 for odd \(k\). On even \(k\) one has

$$
v_2(D_k-7D_{k-1})=2+v_2(k-2),\qquad
v_2(7D_k-D_{k-1})=2+v_2(k+2).
$$

The odd-index statements use \(R_k\equiv1\bmod64\). For the even-index differences use \(R_2=7\) and \(R_{-2}=1/7\) in (1). The same argument treats every fixed form with slope \(-b/a=R_t\) at an even integer \(t\).

Here is the complete list of powers obtained **in absolute value**, allowing both signs of \(b\) and taking \(a>0\). At \(k=1\), for product three both plus forms give 4 and both minus forms have magnitude 2. For product five both minus forms have magnitude 4. For product seven both plus forms give 8. At \(k=2\) the only ones are \(D_2-3D_1=4\) and \(D_2-5D_1=2\). For \(k\ge3\) every absolute value under consideration is at least \(D_k-7D_{k-1}>4(k+2)\), whereas each 2-part is at most \(4(k+2)\). The strict inequality at \(k=3\) is \(22>20\). For \(k\ge4\) use \(D_{k-1}\ge7\) and \(D_k-7D_{k-1}\ge(4k-9)D_{k-1}\).

## 3. The dyadic floor and the signed spectrum

**Paper proof.** Put \(q=2^n\), let \(p_n\) be the nearest integer to \(qe\), and first take odd \(p=p_n\). For bounded \(q|qe-p|\le U\), \(U\ge1\), the Phase 52 lattice estimate selects \(k\to\infty\) as \(n\to\infty\), odd integers \(a,b\), and \(\sigma=(-1)^{k-1}\) such that

$$
2q=F_{a,b}(k),\qquad
\left|q(qe-p)-\frac{\sigma ab}{2}\right|<64U^2/k .
$$

The index here is one greater than the index returned by Lean's theorem. Since \(R_k\equiv\sigma\bmod8\), multiplying \(aR_k+b\equiv0\bmod8\) by \(\sigma a\) gives \(\sigma ab\equiv-1\bmod8\) for \(n\ge2\). Thus **every finite signed limit along odd nearest numerators belongs to \((8\mathbb Z-1)/2\)**. This excludes products \(3,5,11,13\) and all future magnitudes congruent to 3 or 5 modulo 8 for the doubled limit. The only candidates of magnitude below \(9/2\) are \(-1/2\) and \(+7/2\). The previous adjacent-denominator classification excludes product one, and §2 excludes product seven. The first positive candidate left is \(15/2\). [Signed lattice estimate](../../NormalityChecker/ClassicalDigitObstructions.lean) · [Prior classification](../../NormalityChecker/GlobalArithmeticBounds.lean)

For even \(p_n\), write \(p_n/2^n=P/Q\) in lowest terms and \(2^n=2^vQ\). Then \(C_n=4^vQ|Qe-P|\). Along any bounded sequence with \(n\to\infty\), \(Q\to\infty\), since each bounded dyadic denominator has positive distance from an integer after multiplication by \(e\), and \(4^v\to\infty\) on a bounded-denominator subsequence. Also \(P\) is nearest to \(Qe\), as \(|Qe-P|=2^{-v}|qe-p_n|\). Thus the reduced bound gives \(\liminf C_n\ge18\) on even nearest numerators. This covers arbitrarily large cancellation, including the initial denominator 1 and the finite exceptions 4 and 32. This first argument already gives the all-shift lower bound \(9/2\).

## 4. A reciprocity sieve and the floor of 73/2

**Paper proof.** Set \(N=n+1\). We will exclude \(F_{a,b}(k)=2^N\) at all sufficiently large \(k\) for \(|ab|\le73\), apart from the single case

$$
(a,b)=(73,1),\qquad k\ {\rm even},\qquad N\equiv9\bmod5544. \tag{3}
$$

Products one through seven were settled in §§2–3. We may suppose \(a>0\) since \(D_k/D_{k-1}\to+\infty\), and \(\gcd(a,b)=1\) since their common odd divisor divides \(2^N\). For even indices §1 requires \(a\equiv b\bmod8\). For odd indices it requires \(a+b\equiv0\bmod64\). Since \(|a|+|b|\le |ab|+1\), at products 9 through 73 we need only \((1,63),(63,1),(1,-65),(65,-1)\) on odd indices, each on two classes. Indeed \(a+b=\pm64\) and a second factor of magnitude at least 3 would give product greater than 73. There are 48 even-index pairs. Formula (1) determines the even index modulo 4096 from divisibility by \(2^{14}\). Formula (1a) determines the index modulo 4096 in each odd class from divisibility by \(2^{16}\).

**Odd-prime interpolation.** Put \(Y(j)=(-1)^jD_j\). The reversed Padé sum has terms

$$
(-1)^\ell\frac{\prod_{i=-\ell+1}^{\ell}(j+i)}{\ell!}
=(-1)^\ell\binom{j+\ell}{2\ell}\frac{(2\ell)!}{\ell!}.
$$

Each term is invariant under \(j\mapsto-j-1\). For \(\ell\ge p\), the integer \((2\ell)!/\ell!\) is divisible by the odd prime \(p\). The other terms are polynomials modulo \(p\). Hence \(j\equiv r\bmod p\) implies \(D_j\equiv(-1)^{j-r}D_r\bmod p\), including at negative anchors. The same identity holds for the adjacent form \(F\). Thus at a fixed odd prime it suffices to enumerate the \(p\) even representatives \(j=0,2,\ldots,2p-2\). Negate their values to obtain the odd-index form at the same residues modulo \(p\). [Reversed Padé sum](../../NormalityChecker/GlobalArithmeticBounds.lean)

**The varying modulus.** Fix a small integer \(r\), and take \(k>r\). Write \(k-r=2^t w\) with \(w>0\) odd, and set \(G=(-1)^{k-r}F_{a,b}(r)\). For every odd prime \(p\mid w\), the interpolation gives \(G\equiv 2^N\bmod p\). In particular \(\gcd(G,w)=1\), and multiplying Legendre symbols with multiplicities gives the necessary equality

$$
\left(\frac{G}{w}\right)_{\!J}=\left(\frac{2}{w}\right)_{\!J}^{N}. \tag{4a}
$$

For each anchor used below, the index modulo 4096 determines both \(t\) and \(w\bmod8\) (the verifier checks \(t+3\le12\)). Factor \(G=(-1)^s2^e c^2\prod_{p\in S}p\), where \(c\) is odd and \(S\) contains the odd primes of odd multiplicity. Put \(\chi_2(w)=(-1)^{(w^2-1)/8}\). Quadratic reciprocity transforms (4a) into

$$
(-1)^{\frac{w-1}{2}(s+\sum_{p\in S}(p-1)/2)}
\chi_2(w)^e\prod_{p\in S}
\left(\frac{(k-r)2^{-t}}{p}\right)
=\chi_2(w)^N .
$$

Here \(2^{-t}\) is taken modulo the indicated prime. **External input.** This uses the standard Jacobi reciprocity and supplementary laws, also valid for composite odd \(w\). The period computations and the full deduction below use only integer arithmetic. [Quadratic reciprocity and both supplementary laws](https://crypto.stanford.edu/pbc/notes/numbertheory/quadrecip.html)

**Finite certificate.** For each row of SMALL_COVERS or ODD_COVERS in the verifier, let \(L\) be its stated exponent period. Check primality of its odd moduli and \(2^L\equiv1\bmod p\). For each \(N\bmod L\), list all residues \(k\bmod p\) giving \(F_{a,b}(k)\equiv2^N\bmod p\) using the even representatives above. An empty list excludes the exponent. For each anchor \(r\), enumerate the Cartesian product of the lists for \(p\in S\) and retain the entries passing (4a). Discard the exponent if the product has no passing tuple. Otherwise project the passing tuples back to the lists before the next anchor. This can keep extra tuples, but every actual solution survives each step. For \(S=\varnothing\) the Cartesian product has one empty tuple. The verifier independently recomputes the square-class symbol over an ordinary positive odd modulus by lifting each tuple and the index modulo 4096 with the Chinese remainder theorem. The proof needs only the necessary conditions. [Complete row data, recurrence and checks](../../scripts/phase53_e_limit_transitions_astra.py)

For example, at \((9,1)\) the even seed is \(k\equiv50\bmod128\). At \(r=3\), \(G=-646=-2\cdot17\cdot19\) and \(w=k-3\equiv7\bmod8\). The two reciprocity signs cancel, giving

$$
\left(\frac{k-3}{17}\right)\left(\frac{k-3}{19}\right)=1 .
$$

At \(N\equiv6\bmod72\), direct enumeration at 17 and 19 forces \(k\equiv2\) at both primes. The symbols at \(-1\) have opposite signs. The full product-nine row uses \(L=504\) and anchors \(-2,3\), and excludes every exponent. An example without an odd prime enumeration is \((3,-5)\). At \(r=-1\), \(G=-2\) and \(w=k+1\equiv7\bmod8\), so the two sides of (4a) are \(-1\) and \(+1\).

The following rows illustrate the larger or lifted periods. All prime lists are recorded literally in the verifier.

- For \((5,-3)\), \(k\equiv2\bmod8\). At \(r=-1\), \(G=2\) and \(w=k+1\equiv3\bmod8\), so \(N\) is odd. At \(r=3\), \(G=-334=-2\cdot167\) and \(w\equiv7\bmod8\), so \(((k-3)/167)=+1\). Checking this restricted index image at 167 and the other prime images eliminates every odd exponent modulo 41832.
- For \((1,25)\) ordinary prime images leave only \(N\equiv5\bmod2520\). At \(r=5\), \(G=-43114=-2\cdot21557\) and \(w=k-5\equiv5\bmod8\). Thus \(((k-5)/21557)=+1\) for these odd exponents. Every lift of 5 to the period 27160560 is excluded by the listed images.
- For \((1,57)\) the first row leaves \(N\equiv6\bmod504\). At \(r=3\), \(G=-470=-2\cdot5\cdot47\) and \(w=k-3\equiv7\bmod8\), so \(((k-3)/5)((k-3)/47)=1\). Enumerate the even index classes modulo **25** to refine their residues modulo 5. The recurrence returns to its initial pair after 50 steps modulo 25, and its coefficients have that period, which verifies coverage directly. Of the 115 lifts of 6 modulo 57960, exactly 58 pass this test. The primes 11, 31, 139, 277, 1289 and 4831 exclude the rest of the candidates by successively filtering those 58 to the empty set.

- For \((1,63)\) on \(k\equiv3\bmod4\), the short row leaves \(N\equiv9\bmod504\). Lift to modulus 5544 and use \(r=-5,4\). Their odd squarefree parts are \(7\cdot19\cdot67\) and \(7\cdot17\cdot23\). The projected residue at 7 from the first rule is retained in the second. All eleven exponent lifts are excluded. On the same odd class, \((65,-1)\) leaves 6, 1854 and 2778 modulo 5544. The period 626472 and \(r=2\) eliminate every lift.

All eight odd-index branches are excluded. Of 48 even-index pairs, only (3) survives. The 56 branches are generated independently from the product bound and compared to the row roster. Since \(N\to\infty\) and \(k\to\infty\) on bounded-error subsequences, the conditions \(N\ge16\) and \(k>\max r\) hold eventually. In fact, at \(k\ge21\), \(a>0\) and \(|ab|\le73\), \(F_{a,b}(k)\ge D_k-73D_{k-1}\ge(4k-75)D_{k-1}>2^{16}\). The verifier checks \(1\le k\le20\) in absolute value for all odd pairs with \(a>0,\ |ab|\le73\), including nonprimitive pairs. Powers occur at \(k=1,2,3,4\) with respectively 47, 21, 3, 1 choices. Hence for \(|ab|<73\) this is a complete classification. At \(k=1,2\) test \(|a+b|\) or \(|7a+b|\) directly. At \(k=3\) the only pairs are \((1,-9),(1,-1),(1,63)\), giving \(8,64,512\), and at \(k=4\) the sole pair is \((1,-15)\), giving \(64\).

**Paper proof, consequences.** The reduced signed spectrum of §3 now has first possible negative magnitude \(73/2\) and first possible positive value \(79/2\). The reduction \(C_n=4^v Q|Qe-P|\) gives a lower bound of \(146\) on even nearest numerators. Hence the global lower bound is **\(73/2\)**, and on \(n\not\equiv8\bmod5544\) it is **\(79/2\)**. Along shifts with \(2^ne-p_n>0\) the bound is also \(79/2\).

Attaining \(73/2\) is equivalent to infinitely many positive-index solutions of \(73D_k+D_{k-1}=2^{n+1}\). For the converse, put \(q=(73D_k+D_{k-1})/2\), \(p=(73E_k+E_{k-1})/2\). The determinant gives \(E_kq-D_kp=\sigma\), so \(p\) is an odd integer at even \(q\). With \(r=q/D_k\) and \(\varepsilon_k=D_ke-E_k\), one gets \(q(qe-p)=\sigma r+r^2D_k\varepsilon_k\). Along unbounded solutions, \(k\) is even, \(r\to73/2\) and \(D_k|\varepsilon_k|<2D_k/D_{k+1}\to0\). Thus \(p\) is eventually nearest and the signed limit is \(-73/2\). Two large solutions with exponents \(n+1<m+1\) at indices \(k,l\) satisfy \(v_2(l-k)=n-1\), by subtracting \(73R_k+1\) and \(73R_l+1\) in (1).

**Paper proof, limitation of fixed congruences.** The surviving equality holds at \(k=2,\ N=9\). Given any fixed modulus \(2^M m\), \(m\) odd, it is soluble modulo that modulus at arbitrarily large \(k,N\). On the even branch choose the index class from (1) making \(2^M\mid F\), increasing \(M\) to at least 3. Modulo \(m\), the reversed-sum terms with \(\ell\ge m\) vanish since \(\ell!\mid(2\ell)!/\ell!\). For the earlier terms, imposing \(k\equiv2\bmod m\,\mathrm{oddpart}((m-1)!)\) preserves both sums modulo \(m\), by clearing their denominators. Here the odd part of a positive integer is its largest odd divisor. The two index moduli are coprime, so one can also arrange \(F\equiv512\bmod m\). Choose \(N\ge M\) congruent to 9 modulo 5544 and modulo the order of 2 modulo \(m\), omitting the latter condition for \(m=1\). A new varying-modulus restriction or an ordinary-size bound on the 2-adic root is still needed for this branch.

More generally, \(C_n\to+\infty\) **if and only if** each fixed odd pair \((a,b)\) gives a power of two in \(|F_{a,b}(k)|\) at only finitely many positive indices. For necessity, reverse both signs to arrange \(a>0\), so \(F>0\) eventually. If \(F=2q\) infinitely often, take \(p=(aE_k+bE_{k-1})/2\). Then \(E_kq-D_kp=\sigma b\), \(q/D_k\to a/2\), and the calculation above shows \(q|qe-p|\to|ab|/2\). For sufficiency, a bounded subsequence reduces to bounded odd-numerator errors with \(Q\to\infty\) by §3. The lattice estimate bounds the odd products, so one pair occurs infinitely often. **Conditional.** For each fixed pair it would suffice to bound its nonzero valuations by \(O_{a,b}(k)\), since \(\log_2|F_{a,b}(k)|=k\log_2 k+O_{a,b}(k)\) by factorial growth. The exact root descriptions of §1 do not establish such a bound.

## 5. Ternary digits and denominators supported on 2 and 3

**Paper proof.** For \(k\ge1\) there are exact identities

$$
v_3(D_k+D_{k-1})=v_3(k),\qquad
v_3(D_k-D_{k-1})=v_3(k^2-1). \tag{4}
$$

The residues of \(D_k\) modulo 3 repeat \(1,1,1,-1,-1,-1\), by six recurrence steps and the coefficient period. Thus every \(D_k\) is a 3-adic unit, and \(R_j\equiv-1\bmod3\) at \(3\mid j\), \(+1\) elsewhere. For \(h>0\) divisible by 3 the adjacent reversed Padé identity gives

$$
\frac{R_h+1}{h}
=\frac{2}{Y(h-1)}\,\sum_{j=0}^{h-1}\frac{(-1)^j}{j!}\prod_{i=1}^j(h^2-i^2).
$$

Indeed \(R_h+1=(Y(h-1)-Y(h))/Y(h-1)\). The products of \(h-i\) and of \(h+i\) are each divisible by \(j!\), so terms \(j\ge3\) vanish modulo 3. At \(j=0,1,2\) the residues are \(1,1,2\), and \(Y(h-1)\equiv1\bmod3\). Consequently \((R_h-R_0)/h\equiv2\bmod3\). In (2) the product \(R_{j+h}R_j\equiv1\bmod3\), so \(\Delta_j/h\equiv2\bmod3\) propagates forwards and backwards. Thus \(v_3(R_k-R_t)=v_3(k-t)\) whenever \(k\ne t\) and \(k\equiv t\bmod3\). Comparing with \(R_0=-1\), \(R_1=R_{-1}=1\) proves (4) on each class, including the zero at \(k=1\). [Adjacent reversed-sum identity](../../NormalityChecker/GlobalArithmeticBounds.lean)

Fix an integer \(s\ge1\). Then

$$
\liminf_{\substack{q=s2^u3^v\to\infty\\ u,v\ge0}} q\|qe\|\ \ge\ 5/2. \tag{5}
$$

The parity hypothesis in the earlier lattice theorem requires a fresh argument. For \(D_j\le q<D_{j+1}\), the integer \(E_jq-D_jp\) is eventually nonzero for every \(p\). Indeed \(\gcd(E_j,D_j)=1\) by the determinant and oddness, and \(\gcd(D_j,6)=1\). Vanishing would force \(D_j\mid s\), impossible as \(j\to\infty\). This also applies at the two neighboring indices for large \(q\). For \(q|qe-p|\le U\), \(U\ge1\), use \(k=j\) if \(q\le4UD_j\). Otherwise

$$
1\le |E_jq-D_jp| < D_jU/q+2q/D_{j+1}<1/4+2q/D_{j+1}.
$$

Taking \(k=j+1\) in the latter case gives \(1/4\le r=q/D_k\le4U\) in both cases. Invert the adjacent columns as in §3. The coordinates \(a=\sigma(D_{k-1}p-E_{k-1}q)\), \(b=\sigma(E_kq-D_kp)\) are nonzero, and both have parity \(p-q\bmod2\). With \(x=D_{k-1}/D_k\), \(\varepsilon_k=D_ke-E_k\), we have \(2r=a+bx\) and \(q(qe-p)=\sigma br+r^2D_k\varepsilon_k\). Hence \(|b|\le U/r+rD_k|\varepsilon_k|\le8U\). The same substitution gives

$$
\left|q(qe-p)-\sigma ab/2\right|
\le b^2x/2+r^2D_k|\varepsilon_k|<64U^2/k.
$$

The only possible products of two nonzero integers of equal parity with \(|ab|<5\) have magnitude 1, 3 or 4. At magnitudes 1 and 4 the form is, up to sign, \(D_k\pm D_{k-1}\) or twice one of these. Its 2-part is \(O(k^2)\) by the Phase 51 valuations (the other half of each pair is odd), and its 3-part is \(O(k^2)\) by (4). At magnitude 3 the 2-part is at most 4 and the 3-part is 1. But the product of the 2- and 3-parts of \(2q\) is at least \(2q/s\), which grows faster than every polynomial in \(k\), since \(q\ge D_k/4\) and the recurrence gives factorial growth. This proves (5).

Let \(H_n^{(3)}\) be the length of the ternary run beginning at fractional position \(n+1\), also when this is inside an existing run. For a run of \(h\) zeros or twos, \(\|3^ne\|<3^{-h}\). For \(h\) ones, the fractional part lies within \(3^{-h}/2\) of \(1/2\), so \(\|2\cdot3^ne\|<3^{-h}\). If \(h\ge n\), then \(q\|qe\|<1\) for the endpoints with \(q=3^n\), or \(<2\) for the middle digit with \(q=2\cdot3^n\). Both contradict (5) eventually. Thus \(H_n^{(3)}\le n-1\) for every sufficiently large \(n\). Taking disjoint digit windows \([2^j+1,2^{j+1}]\) gives at least \(\lfloor\log_2 N\rfloor-O(1)\) ternary transitions in the first \(N\) digits.

## 6. Binary transitions and formalization

**Paper proof, sparsity of bounded scaled distances.** For every fixed \(U\ge1\),

$$
\#\{1\le n\le N:C_n\le U\}=O_U(1+\log^* N),
$$

where \(\log^*\) counts the base-two logarithms needed to reach at most one. For odd nearest numerators, the lattice estimate gives \(|ab|\le2U+1\) at all sufficiently late hits. Assign each hit one of its representations and the index class (even, 1 modulo 4, or 3 modulo 4). There are finitely many choices for fixed \(U\). Two hits \(n<m\) assigned the same pair and class, at \(k,l\), have \(v_2(aR_k+b)=n+1\) and \(v_2(aR_l+b)=m+1\). Subtracting and using (1) or (1a) gives exactly \(v_2(l-k)=n+1-c\), with \(c=2\) or \(4\). Scale selection gives \(D_k\le4\cdot2^n\), while \(D_k\ge2^{k-1}\) for \(k\ge1\). Thus \(k\le n+3\), \(l\le m+3\). For sufficiently large \(n\) the required distance \(2^{n+1-c}\) exceeds \(k\), so \(l\ge k+2^{n+1-c}>2^{n-3}\) and hence \(m\ge l-3\ge2^{n-3}-3\) (in particular \(m-5\ge2^{n-5}\)). Iteration gives the bound per class. For even nearest numerators, the reduction in §3 has bounded \(v\) at fixed \(U\) since \(Q\to\infty\) on late hits and the reduced floor is positive. Each \(v\) contributes a translate of a subset of the odd-numerator hits. This proves the count for all shifts. It permits infinitely many exceptional shifts with rapidly growing gaps.

The same count holds for \(b^n\|b^ne\|\le U\) at every fixed radix \(b=2^\alpha3^\beta>1\). Use the nonzero, same-parity coordinates \((a,b_{\mathrm{coord}})\) from §5 (which may be both odd or both even when \(q,p\) are both odd), whose absolute product is again eventually bounded (so there are finitely many pairs \((a,b_{\mathrm{coord}})\) for fixed \(U\)). Fix a prime \(p\mid b\) (so \(p\in\{2,3\}\)). All \(D_i\) are \(p\)-adic units. Dividing \(aR_k+b_{\mathrm{coord}}=2b^n/D_k\) by \(a\) gives \(v_p(R_k+b_{\mathrm{coord}}/a)=n v_p(b)+v_p(2)-v_p(a)\); for a fixed pair \((a,b_{\mathrm{coord}})\) and common index class (modulo 3 for \(p=3\), or even / 1 mod 4 / 3 mod 4 for \(p=2\)), subtracting two hits \(n<m\) absorbs the fixed constant \(v_p(a)\) and yields \(v_p(l-k)=n v_p(b)+v_p(2)-v_p(a)-c\) (with \(c=0\) for \(p=3\) and \(c\in\{2,4\}\) for \(p=2\)). The later index \(l\) is therefore at least exponential in \(n\), while \(2^{l-1}\le D_l\le4b^m\) bounds \(l\) linearly in \(m\), again giving \(O_{b,U}(1+\log^*N)\) hits.

**Paper proof.** For a binary run of length \(H_n\) beginning at position \(n+1\), \(C_n<2^{n-H_n}\). The global floor therefore gives \(H_n\le n-6\) eventually. At an actual start with \(H_n=n-6\) we have \(32<C_n<64\) and an odd nearest numerator. For a one run the doubled limiting magnitudes must be among \(73,81,89,97,105,113,121\), and for a zero run among \(79,87,95,103,111,119,127\), by the signed congruence in §3 and the floor in §4. If \(t=n+H_n\), the exact identity \(C_n=64(1-\|2^te\|)\) converts these two lists to possible limits for the successor distance. Multiplying the distances by 128 gives \(55,47,39,31,23,15,7\) following a one run and \(49,41,33,25,17,9,1\) following a zero run. A successor of length \(h\) has distance between \(2^{-h-1}\) and \(2^{-h}\). Compactness thus forces its length eventually into \(\{1,2,3,4\}\) after the specified one runs, or \(\{1,2,3,6,7\}\) after the specified zero runs. The endpoint \(1/128\) accounts for both 6 and 7. [Binary run identity](../phase52/w1-de-e-pi-stoneham-astra.md)

**Open.** For growing \(U\), the half-integer error \(64U^2/k\) need not be small. Even a pointwise bound \(C_n\gg n^A\) for fixed \(A>0\) would give only an additive \(A\log_2 n+O(1)\) defect by the single-run inequality. Alternating runs with \(n_{i+1}=2n_i-\lceil B\log_2 n_i\rceil\), \(B>A\), still have \(T(N)=\log_2 N+O(1)\). Their successive losses \(\log_2(2n_i/n_{i+1})=O(\log n_i/n_i)\) are summable after a sufficiently large first start. This example even satisfies a polynomial lower bound for its own scaled distances. Inside a run the residual length decreases by one at each shift and the distance is between \(2^{-H_n-1}\) and \(2^{-H_n}\). The scaled distance on the run is therefore at least \(2^{\lceil B\log_2 n_i\rceil-1}\), while its indices grow by at most a factor of two. This example concerns the count implication alone.

**Conditional.** Suppose fixed \(A,B>0\) gave \(v_2(F_{a,b}(k))\le Ak+B\log_2(2+|a|+|b|)\) for nonzero forms with odd coordinates. Choose \(0<\theta<\min(1,1/B)\). At an actual transition start with \(C_n\le U=2^{\theta n}\), scale selection gives \(D_k\le4\cdot2^n\), so \(k=O(n/\log n)\). Also \(2^n\le4U D_k\) forces \(k\to\infty\), while \(|b|\le8U\) and \(2r=a+bD_{k-1}/D_k\) give \(|a|\le16U\). The hypothesized bound would imply \(n+1\le O(n/\log n)+B\theta n+O(1)\), impossible. It would follow that \(H_n<(1-\theta)n\) at all sufficiently late starts and \(T_e(N)\ge\log N/\log(2-\theta)-O(1)\). A bound whose implied constants depend arbitrarily on the coordinates does not give this deduction.

The factorial expansion permits a direct scale test. Let \(S_j=\sum_{i=0}^j1/i!\). A nonzero value of \(2^n S_j-p\) has magnitude at least \(\gcd(2^n,j!)/j!\), while \(2^n(e-S_j)>2^n/(j+1)!\). For \(j\asymp n/\log n\), separating a nonzero grid point from the tail by this spacing alone would require \(2^n<(j+1)\gcd(2^n,j!)\), impossible since \(v_2(j!)\le j\). Larger \(j\) reduces the tail while also making the grid much finer. This comparison supplies no proportional spacing estimate for actual transition starts. A fixed positive proportional loss in at least one of every bounded number of late starts would already suffice by the block identity in Phase 52 §2.3.

For a Lean proof, first reuse **eulerEvenDenominator_valuation_even**, whose proof uses **pade_polynomial_mod8192**. Represent a ratio difference by \(D_kD_{t-1}-D_tD_{k-1}\), clear odd denominators in (2), and induct modulo \(2^{3+v_2(h)}\) to obtain the two even anchors. Combine this with **eulerEvenDenominator_power_two_iff** and **pade_odd_half_integer** for the intermediate \(9/2\) bound. For \(73/2\), formalize (4a), the period lookup, and the exponent and index filters as necessary-condition lemmas. The finite rows then require evaluated certificates with checked prime periods, square classes and empty residue lists. Use \(U=37\) in the final fixed-bound lattice estimate and the existing finite-denominator reduction for even numerators. For (5), replace the parity-based nonvanishing argument in scale selection by \(D_j\nmid s\), and instantiate **padeDenominator_adjacent** modulo 3. The new results have paper and finite-certificate evidence only. [Lattice estimate and reduction](../../NormalityChecker/ClassicalDigitObstructions.lean) · [Valuations and the mod-8192 certificate](../../NormalityChecker/GlobalArithmeticBounds.lean)

## 7. Exact replay and review scope

**Finite certificate.** The [standalone verifier](../../scripts/phase53_e_limit_transitions_astra.py) computes both Padé columns independently by recurrence and factorial sums through \(k=500\). It visits all 128,000 signed triples with odd \(-15\le a,b\le15\) and \(1\le k\le500\), including 18 zeros. The maximum finite \(v_2\) is 15, at \(k=134\) for \((a,b)=(3,-5),(9,-15)\) and their negatives. It checks the product-three, five and seven formulas, (4), and the distance formulas on 2,145 even, 1,024 odd and 2,795 ternary-class index pairs through index 128 (starting at \(-2\)). The verifier also checks 790 odd-prime congruences, the two odd root classes for \((1,63)\) at precision 11, successive lifts of the product-73 root through precision 96, and all 56 reciprocity branches of §4. Every modular index table is cross-checked against the original one-step recurrence at the actual parity. In the surviving form \(73D_k+D_{k-1}\), the only power through \(k=500\) is \(512\) at \(k=2\). Exact factorial enclosures also locate the first 300 binary and ternary digits. For \(1\le n\le150\), the ternary window \([n+1,2n]\) is constant only at \(n=1,2\).

Replay on Windows 11 AMD64, CPython 3.13.13, from the repository root

~~~powershell
python -I -B scripts/phase53_e_limit_transitions_astra.py
python -I -B -O scripts/phase53_e_limit_transitions_astra.py
~~~

Both processes exited 0 with empty stderr and byte-identical 1,290-byte ASCII stdout (LF). The verifier reads its own source for the embedded AST audit and uses standard-library integer arithmetic. The audit rejects true division, assertions and inexact literals.

- Script SHA-256 before and after both runs was **99e0b7a48b4fe74900ea98a8cb0d575fa179fab0e2c588ff98a741a4dc007ebb**.
- Stdout SHA-256 for both runs was **23e0be90ffa7ce4c032763e86342c33b28d316c656070c8c1d3e76aaedfb8ad3**.

Self-review checked valuation at zero, negative anchors, the signed numerator congruence, reduction of even nearest numerators, the prime and composite index periods, the moving-symbol signs against direct CRT lifts, both directions of the product-73 criterion, the exponent shift \(N=n+1\), and the middle ternary digit. Cross-provider review `R1-E-Opus` (`notes/phase53/r1-e-review-opus.md`) independently rebuilt the entire 56-branch sieve via generic direct CRT Jacobi evaluation (including the three special rows \((5,-3),(1,25),(1,57)\)) and verified direct periodicity of \(R_k\bmod 2^{14}\) and \(2^{16}\) alongside 80,613 interpolation instances. The finiteness of the surviving product-73 equation, divergence of \(C_n\), and a proportional gain for binary transitions remain **Open**. No benchmark status changed. Self-review and cross-model review are not independent human peer review.
