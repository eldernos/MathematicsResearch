# Euler's ternary runs and dyadic signed errors

1. **Desired theorem.** Every ternary digit of \(e=\exp(1)\) occurs infinitely often. Determine what the signed Padé lattice implies at actual digit starts, and test the next dyadic signed products.
2. **Previous best result.** Phase 54 gives eventual ternary run caps \(n-2,n-2,n-3\) at position \(n+1\), in digit order \(0,1,2\). Its zero and one runs at length \(n-2\) have three-digit successor laws. The dyadic global floor is \(287/2\), with \((7,-41)\) the sole candidate at that magnitude. [Phase 54 paper proof and certificates](../phase54/w2-ex-e-recip-sol.md) · [Phase 54 kernel-verified twos cap](../../NormalityChecker/Phase54ArithmeticCertificates.lean#L1030)
3. **First missing implication.** Excluding a small set of signed products restricts long runs. A missing digit does not in itself supply a long run, and the Padé indices of successive actual starts need not be adjacent.
4. **New arithmetic input.** Keep the first correction to the signed product and the congruence of the tail at position \(2n+1\). At an actual start the Padé coordinates are 3-adic units. In the dyadic square lift, retain the full affine dependence of the quadratic discriminant on the exponent class.
5. **Strongest counterexample.** On every two-letter alphabet there is an explicit aperiodic word with runs \(H=n-2\log_3 n\) at infinitely many sparse starts. Both of its scaled distances are \(\gg n^2\), so it satisfies the run caps and all fixed-error exclusions eventually. The short-run graph also has an aperiodic path for every alphabet.
6. **Smallest useful success.** **Paper proof** with a **Finite certificate**. Infinitely many boundary runs force recurrence of 2 and a single digit's limsup frequency error at least \(2/9\). If 2 eventually disappears, zero runs satisfy \(H\le n-4\) and one runs have a logarithmic deficit. If 1 eventually disappears, one of the two endpoint digits also has a logarithmic deficit. The signed dyadic products \(+295,-297,+303\) are excluded, and a quadratic character excludes \(14{,}094{,}960\) of the \(28{,}189{,}921\) exponent lifts of the remaining product 287.

Wave I, W1-E. Base receipt `9407400e45ae9e3b33778b608d69cd4a0f5775ef` and verified math commit `963f0f3592bd89d76ec3077549c71da071d96572`. Positions are one-based fractional positions. A run beginning at \(n+1\) is the maximal constant initial segment of that tail. An **actual start** also requires a preceding different digit. The eventual bounds below do not supply explicit thresholds in \(n\).

## 1. Boundary runs and simple normality

**Paper proof.** A zero run of length \(n-2\) is eventually followed by one of \(201,212,220,221\), and a one run of this length by \(002,222\). Each word contains 2. If the last 2 occurs at position \(M\), take \(n\) beyond both \(M\) and the Phase 54 threshold. Then \(H=n-2\) is impossible for 0 and 1, so each has \(H\le n-3\). Conversely, an infinite set of boundary starts is unbounded. The occurrences of 2 in their successor words are at positions at least \(2n-1\), so 2 recurs. At least one of the boundary symbols 0 and 1 occurs as the run symbol at an unbounded set of starts. [Phase 54 run and successor proof](../phase54/w2-ex-e-recip-sol.md#5-run-lengths-and-successors)

Fix the repeated digit and put \(r=H/n\). If its frequency through \(n\) is \(p\), the frequency through \(n+H\) is \(p'=(p+r)/(1+r)\). Then

\[
 (1+r)(p'-1/3)-(p-1/3)=2r/3.
\]

If both errors have absolute value at most \(c\), the right side is at most \((2+r)c\). Thus their maximum is at least \(2r/(3(2+r))\). For \(r>0\), equality requires \(p-1/3=-c\) and \(p'-1/3=c\), and occurs exactly at \(p=(2-r)/(3(2+r))\) when that value is allowed. For \(r=0\), equality is exactly \(p=1/3\). This gives the sharp minimum over real \(p\in[0,1]\) for \(0\le r\le2\). For \(r>2\) the displayed inequality still holds, and the sharp minimum on \([0,1]\) is \(r/(1+r)-1/3\) at \(p=0\). Here the ending frequency is already above \(2/3\) at \(p=0\) and increases in \(p\). The rational grid of actual prefix counts may prevent exact equality at fixed \(n,H\). For \(H=n-2\), \(r\to1\) and the bound tends to \(2/9\). Choose the same digit along the unbounded subsequence and the larger-error prefix at each start. The chosen prefix lengths tend to infinity. Its absolute frequency error therefore has limsup at least \(2/9\), which contradicts simple normality. **Open.** The occurrence of infinitely many boundary runs and the exclusion of a two-symbol ternary tail for \(e\) remain unresolved.

## 2. Signed tails, four-digit cylinders and missing symbols

**Kernel-verified input.** For Padé denominators \(D_0=D_1=1\), numerators \(E_0=1,E_1=3\), and their recurrence \(V_{k+1}=(4k+2)V_k+V_{k-1}\), put \(\epsilon_k=D_ke-E_k\). These errors have sign \((-1)^k\) and satisfy \(|\epsilon_k|<2/D_{k+1}\). The adjacent determinant is \(E_kD_{k-1}-E_{k-1}D_k=2(-1)^{k-1}\). The stronger Phase 54 signed rosters used below have **Paper proof** and **Finite certificate** evidence. [Kernel proofs](../../NormalityChecker/ClassicalDigitObstructions.lean#L36) · [Phase 54 signed rosters](../phase54/w2-ex-e-recip-sol.md#4-ternary-roster-and-floors)

Let \(A_n=\lfloor3^ne\rfloor\), \(x_n=\{3^ne\}\), \(d=n-H\), and \(t=\{3^{n+H}e\}\). Write \(Y=q(qe-p)\) for the indicated numerator and denominator. For 0 take \((p,q)=(A_n,3^n)\), for 2 take \((A_n+1,3^n)\), and for 1 take \((2A_n+1,2\cdot3^n)\). Direct evaluation gives

\[
 2Y=2\cdot3^d t\quad(0),\qquad
 2Y=8\cdot3^d(t-1/2)\quad(1),\qquad
 2Y=2\cdot3^d(t-1)\quad(2).
\]

**Paper proof.** For bounded \(Y\), the adjacent lattice gives \(2q=aD_k+bD_{k-1}\), \(2p=aE_k+bE_{k-1}\), \(k\to\infty\), and only finitely many possible pairs \((a,b)\). With \(\sigma=(-1)^{k-1}\), \(R=q/D_k\) and \(P=\sigma ab\), the exact identity and the limit at fixed pair and parity are

\[
 2Y-P=\sigma b^2 D_{k-1}/D_k+2R^2D_k\epsilon_k,
 \qquad 4k(2Y-P)\longrightarrow \sigma(b^2-a^2).
\]

Indeed \(2R=a+bD_{k-1}/D_k\), and the determinant gives \(Y=\sigma bR+R^2D_k\epsilon_k\). The denominator recurrence gives \(4kD_{k-1}/D_k\to1\) and \(D_{k+1}/(4kD_k)\to1\). The alternating signs in the error determinant give \(D_{k+1}|\epsilon_k|+D_k|\epsilon_{k+1}|=2\), with the second term tending to zero by the error bound. Hence \(4kD_k|\epsilon_k|\to2\) and \(R\to a/2\). For fixed \(a,b\) with unequal absolute values, the correction eventually has a definite sign. For example, at the zero-run boundary \(H=n-2\) the \(+16\) product gives \(t\to8/9\). A pair approaching from above gives `2200` and then a zero run of length \(\log_3 k+O(1)\) after `22`. From below it gives `2122` and a two run of that length after `21`. This follows by comparing the distance \(\asymp 1/k\) to the endpoint with successive cylinder lengths. [Adjacent-lattice estimate](../phase53/w1-e-limit-transitions-astra.md#5-ternary-digits-and-denominators-supported-on-2-and-3)

At \(d=2,3\), cancellation by 3 cannot occur eventually, even for starts inside a run. It would scale the reduced floor by at least 9, giving \(9(13/2)>27\) for an endpoint or \(9(29/2)>54\) for an odd middle numerator. The two coordinates are therefore units modulo 3. For endpoints, odd coordinates give \(P\equiv1\bmod4\), and even-even coordinates give \(8\mid P\) because \(a/2,b/2\) have opposite parity. For the middle digit, the odd numerator and even denominator force odd coordinates and \(P\equiv3\bmod8\). Apply those rules beyond the Phase 54 finite rosters. The resulting four-digit restrictions at \(d=3\), obtained by intersecting the exact tail limits with the closed cylinders from each side and deleting \(+83\) by §6, are:

- **0** → `1121 1202 1210 2001 2012 2020 2021 2201 2221`.
- **1** → `0002 0022 0102 0122 0202 0222 2002 2022 2102 2202 2222`.
- **2** → `0101 0121 0202 0210 1001 1012 1020 1021 1201 1221`.

**Paper proof with a finite cylinder check.** For a fixed alphabet \(A\subset\{0,1,2\}\), the space of infinite \(A\)-digit strings is compact and its image under the convergent ternary series is closed. This includes both expansions of a terminating ternary rational when their digits are permitted. Therefore the limit of late successor tails must lie in this closed digit set and in the closed cylinder of the other symbol. Testing full rational expansions, including their two possible sides, gives the following necessary conditions at \(d=2,3\).

- **Missing 2, alphabet \(\{0,1\}\).** There is no admissible limit at either offset for either symbol. In particular \(H\le n-4\) eventually for zero runs. Section 3 gives a stronger bound for ones.
- **Missing 0, alphabet \(\{1,2\}\).** For ones at \(d=2\), only \(+35\) remains and the next four digits are `2221`. At \(d=3\), only \(+107\) remains after ruling out \(+83\), giving `2222`. For twos at \(d=3\), only \(-19\) remains, giving `1221`.
- **Missing 1, alphabet \(\{0,2\}\).** For zeros at \(d=2\) only \(+16\) remains, and the tail must approach \(8/9\) from above, giving `2200`. At \(d=3\), only \(+40\) remains, with limit \(20/27\) from above, giving `2020`. For twos at \(d=3\), only \(-40\) remains, with limit \(7/27\) from below, giving `0202`. These sides are forced by the alphabet and hence by the sign of \(\sigma(b^2-a^2)\). The even-even coordinate case at both endpoints is essential.

The finite remainder test uses the repeated rational remainder to detect a periodic expansion. For a terminating remainder it tests the terminating expansion with zeros and its alternate expansion with twos. For example, \(7/27=0.021000\ldots=0.020222\ldots\) has only its left expansion in \(\{0,2\}\). All surviving limits are necessary candidates. No assertion of attainment follows.

## 3. Growing error and interrupted runs

**Paper proof.** The Phase 53 choice of lattice scale works with variable \(U\ge1\) provided \(|Y|\le U\), both relevant integer determinants are nonzero, and \(q\to\infty\). Here the determinants are nonzero once \(D_{j-1}>1\) for the bracketing index \(j\): \(D_i\) is coprime to 6 and to \(E_i\), so \(D_i\mid q\) is impossible for the neighboring large indices. The scale gives \(1/4\le q/D_k\le4U\), \(|b|\le8U\), \(|a|\le16U\) and \(|Y-P/2|<64U^2/k\) as in the fixed-bound proof. With \(U=2\cdot3^d\), a sufficient modular-precision condition is

\[
 k>4608\cdot3^{2d}\quad\Longrightarrow\quad |2Y-P|<1/9.
\]

At an actual start, \(3\nmid p\). For 0 the final prefix digit is 1 or 2. For 2 the last digit before adding 1 is 0 or 1. For 1 the last digit of \(A_n\) is 0 or 2, so \(2A_n+1\not\equiv0\bmod3\). Since both Padé columns have denominator units modulo 3 and determinant a unit, \(a,b\) are units modulo 3. Let the successor consist of a word of length \(L\), followed by a run of length \(K\) of any fixed digit. Assume \(1\le L<d\). If the word represents the integer \(J\) and the next run has center \(c\in\{0,1/2,1\}\), then \(|t-(J+c)/3^L|<3^{-L-K}\). Substituting this rational center for \(t\) gives an integer \(P_0\) divisible by 3 in the formula for \(2Y\). Thus \(|P-P_0|\ge1\). For an endpoint \(K\ge d-L+1\) would give \(|2Y-P_0|<2/3\). For the middle digit \(K\ge d-L+2\) would give \(|2Y-P_0|<8/9\). Both contradict the precision estimate. Hence \(K\le d-L\) at endpoints and \(K\le d-L+1\) in the middle. For \(L=1\) this covers interrupted patterns such as `0^H 1 0^K`, `0^H 2 0^K` and `1^H 0 1^K`. The inequality concerns a run following the intervening word; the digits of that word need not be distinct.

**Missing 2.** For a 1-run, let \(v=\{3^dt\}=\{3^{2n}e\}\). The middle formula gives \(2Y\equiv 8v-4\pmod 8\), with congruence meaning that the difference lies in \(8\mathbb Z\). Since \(P\equiv3\bmod8\), the precision estimate forces \(8v\) within \(1/9\) of \(7+8\mathbb Z\). A late \(\{0,1\}\) tail gives \(v\in[0,1/2]\), so its distance to that residue class is at least 1. This uses the odd middle numerator and does not require an actual start.

**Missing 1.** At an endpoint with odd coordinates, \(2Y\) is within \(1/9\) of an odd integer, so \(v\) lies within \(1/18\) of \(1/2\). A \(\{0,2\}\) tail lies in \([0,1/3]\cup[2/3,1]\), at distance at least \(1/6\). For all sufficiently large \(n\), \(A_n\bmod2\) is constant because \(A_{n+1}=3A_n+\text{digit}_{n+1}\) and the late digits are even. The floor and ceiling numerators \(A_n,A_n+1\) then have fixed opposite parities. With odd \(q=3^n\), the **even numerator** gives the odd coordinates, so this condition applies to one fixed endpoint digit. The other endpoint can have even coordinates, including the cylinders in §2.

**Missing 0.** For a middle run the same precision forces \(v\) near \(7/8=0.\overline{21}_3\), which belongs to the \(\{1,2\}\) digit set. The endpoint ceiling and middle approximation still use the different denominators \(3^n\) and \(2\cdot3^n\). The middle residue alone gives no corresponding contradiction for this alphabet.

In each of the two excluded cases, the resulting logarithmic bound is

\[
 H\le n-\tfrac12\log_3(n/\log n)+O(1).
\]

Indeed, if \(d\ge\tfrac12\log_3 n\) it already holds. Otherwise \(U\le2\sqrt n\), \(D_k\le4q\) and \(q\le4UD_k\). The recurrence gives \(2^{k-1}\le D_k\le(4k+3)^k\), so \(k=O(n)\) and \(k\gg n/\log n\). Failure of the precision condition then forces \(3^{2d}\gg n/\log n\). This only bounds runs, including in a hypothetical missing-digit tail.

## 4. Joining actual starts and the surviving words

**Paper proof.** Normalize the coefficient row at each actual start to be primitive. Its gcd before normalization is either 1 or 2, since it divides \(2q\), neither coefficient is divisible by 3, and either the coefficients are odd or the endpoint target is \(2\cdot3^n\). The normalized target is \(c3^n\), \(c\in\{1,2,4\}\). For distinct actual starts with consecutive indices \(k,k+1\), use rows \((a,b),(a',b')\) of heights \(B,B'\) and let \(u=(4k+2)a'+b'\). Then

\[
 a' F_{a,b}(k)-b F_{a',b'}(k+1)=(aa'-bu)D_k,
 \qquad F_{a,b}(k)=aD_k+bD_{k-1}.
\]

If \(aa'-bu=0\), the two rows expressed at index \(k\) are proportional. Unimodularity of the transfer and primitivity force equality up to sign, which contradicts distinct powers of 3 in the two positive targets. Otherwise the 3-adic unit \(D_k\) gives \(3^{\min(n,m)}\le(4k+4)BB'\). At equal Padé indices the corresponding bound is \(2BB'\). Thus distinct late actual starts with polynomial coordinate heights and with shifts of comparable size cannot have equal or adjacent indices. More generally, a transfer of \(s\) steps to index \(\ell=k+s\) bounds the determinant by \(2BB'(4\ell+3)^s\). The loss for distant indices is substantial. No argument here couples actual digit starts to nearby Padé indices.

An additional fixed-deficit spacing bound uses the exact 3-adic ratio distance. For fixed \(d_0\), choose a row with bounded height at each start with \(d\le d_0\) and group such starts by row and Padé index modulo 3. If shifts \(n<m\) share a group, the two exact valuations of \(aD_k/D_{k-1}+b\) are \(n,m\). The ratio isometry on one index class gives \(v_3(k-\ell)=n\). Since \(k=O(n)\) and \(\ell=O(m)\), this forces \(m\gg3^n\) for large \(n\). In each group the counting function is \(O(1+\log^* X)\) through \(X\) by iterating this growth, so the same holds with a constant depending on \(d_0\) after summing over the finite groups. This count permits infinitely many extremely sparse boundary starts. [Phase 54 ratio isometry](../phase54/w2-ex-e-recip-sol.md#1-what-the-ratio-determines)

**Paper proof, explicit controls.** On any alphabet \(\{u,v\}\), concatenate \(uv\) except at block numbers that are powers of 2, where the block is \(vu\). Every run has length at most two. A period of the digit tail would give an even period by doubling it, and hence a period for the block indicator. The indicator has infinitely many ones and unbounded gaps, which is impossible for an eventually periodic word. The length-two overlap graph for the language avoiding \(uuu,vvv\) has four vertices \(uu,uv,vu,vv\). The directed cycle \(uu\to uv\to vv\to vu\to uu\) visits all four, so the graph has exactly one recurrent component. The periodic path and the exhibited aperiodic path both survive. Each tested constraint on the near-maximal regime is eventually vacuous on this component. Its construction is independent of any assumption about the actual orbit of \(e\).

For a sparse aperiodic control with long runs, choose \(n_j=3^j\) for \(j\ge5\) and place \(u^{n_j-2j}\) at position \(n_j+1\). Fill every gap with alternating digits starting and ending with \(v\). The gap before the first run is odd, and the later gap lengths are \(n_{j+1}-(2n_j-2j)=n_j+2j\), also odd. Thus intervening runs have length one. Both symbols recur and the run lengths are unbounded, which rules out eventual periodicity. For each tail with residual run length \(H\), its distance to the nearest of \(0,1/2,1\) is at least \(3^{-H}/6\). The first differing digit after the run gives a gap \(3^{-H}/3\) at an endpoint and \(3^{-H}/6\) in the middle, while the other centers are at least \(1/6\) away. On a long run \(3^{n-H}\ge n_j^2\) and \(n\le2n_j\); on an alternating gap \(H=1\). Therefore both scaled errors at \(3^n\) and \(2\cdot3^n\) are at least \(n^2/24\) for large \(n\). These examples satisfy the stated caps, successor and interrupted-run conclusions in their applicable ranges, and have no fixed-deficit starts eventually. **Open.** Excluding a two-symbol alphabet for \(e\) requires input covering shorter runs or another invariant of the actual orbit.

## 5. Wave II inputs for the surviving Padé equations

For either surviving odd pair, a positive solution of \(F(k)=2q\) gives the integer \(p=(aE_k+bE_{k-1})/2\). The exact signed identity in §2 applies directly to that representation. As \(k\to\infty\) the signed error \(Y\) stays bounded, so this numerator is eventually the nearest integer to \(qe\).

**Ternary \((1,13)\), Paper proof with a Finite certificate.** Phase 54 leaves \(k\equiv3,435,867,1299\bmod1728\) for \(F_{1,13}(k)=2\cdot3^n\). In particular \(k\equiv3\bmod16\) and \(k\equiv3\bmod27\). The 3-adic ratio isometry and the complete lifts at precisions 243 and 729 give \(k\equiv651\bmod729\) when \(n\ge6\). The seed is \(F_{1,13}(3)=162\). The two moving anchors \(4,-9\) give signed values \(-4\cdot13\cdot37\) and \(-6\cdot13\cdot17\cdot409\cdot255209\). In the Jacobi denominator strip all factors of 2 and 3. At anchor 4 the denominator is \(k-4\equiv7\bmod8\) and \(2\bmod3\). At anchor \(-9\) the denominator is \(w=(k+9)/12\), congruent to \(1\bmod12\) and to either 1 or 5 modulo 8, while \(G=-2\cdot3\cdot13\cdot17\cdot409\cdot255209\) and the target is \(2\cdot3^n\). Thus \((-1/w)=(3/w)=+1\), and the supplementary factor \((2/w)\) appears once on each side and cancels identically across both classes modulo 32. Write \(\chi_p\) for the Legendre character. Jacobi reciprocity reduces the two conditions to

\[
 \chi_{13}(k-4)\chi_{37}(k-4)=-1,\qquad
 \chi_{13}(k+9)\chi_{17}(k+9)\chi_{409}(k+9)\chi_{255209}(k+9)=+1,
\]

on both classes \(k\equiv3,19\bmod32\) (the factor from dividing by 12 has product \(+1\) over the four odd primes in the second expression). For \(n\equiv4\bmod78093648\) and \(n\ge6\), the five prime targets are fixed at their seed values; anchor \(-9\) alone retains only \(k\equiv3,5,7\bmod13\), which anchor 4 removes, leaving **no** surviving residue modulo 13 and excluding \(n\equiv4\bmod78093648\) (\(n\ge6\)) on these classes (the positive seed \(k=3,n=4\) lies outside \(n\ge6\) and \(k>4\)). Other exponent classes remain **Open**. Any unbounded solution sequence for this pair gives \(k(2Y-13)\to42\), zero runs of length \(n-2\) with \(t\to13/18\) from above, and `20` followed by a one run of length \(\log_3 k+O(1)\). In particular such solutions would force all three ternary digits to recur. (Repaired per `R1-E-Grok` M1.)

**Dyadic \((7,-41)\), Paper proof with a Finite certificate.** Write \(N=12+Mi\), \(M=591988320\), in the inherited candidate exponent class for \(F_{7,-41}(k)=2^N\). Let \(p=28189921\) and retain \(k\equiv3076\bmod4096\). At anchor 7, \(G=-2p\) and \(w=k-7\equiv5\bmod8\). Since \(N\) is even and \(p\equiv1\bmod4\), the Jacobi relation requires \(\chi_p(k-7)=-1\). The prime projection is \(\{4,76822\}\) for every such \(N\). Only 76822 has the required character. Write the even indices in that projection as \(k=76822+2pj\). The residue of \((F_{7,-41}(k)-4096)/p\) modulo \(p\) is

\[
 16384j^2+18010534j+18811888\pmod p.
\]

The full \(2p\)-step transfer is the identity modulo \(p\): a \(p\)-step transfer negates the nonzero Padé state by signed interpolation and has determinant \(-1\), hence its two eigenvalues are \(-1,1\). A shift by \(2pj\) changes a block of transfers affinely in \(pj\) modulo \(p^2\). Applying these blocks to the seed state gives a quadratic in \(j\); three samples determine it. Meanwhile \((2^{12+Mi}-4096)/p\equiv10050265i\bmod p\) by expanding \((2^M)^i\) modulo \(p^2\). The square-lift condition is

\[
 \chi_p(2185356+24852796i)\in\{0,1\}.
\]

The slope is nonzero, so this rules out exactly \((p-1)/2=14094960\) exponent lifts modulo \(Mp\). It excludes \(i\equiv0,1\bmod p\), and the arithmetic square test permits \(i\equiv2\bmod p\). No enumeration of the \(p\) exponent lifts is needed. [Phase 54 square-lift derivation](../phase54/w2-ex-e-recip-sol.md#2-the-moving-symbol-and-the-square-projection)

At anchor 9, \(G=-2\cdot3\cdot173\cdot p_9\), \(p_9=59308553\), and \(w=k-9\equiv3\bmod8\). The complete mod-3 column gives \(k\equiv1\bmod3\), hence \(w\equiv7\bmod12\). Reciprocity gives the additional condition \(\chi_{173}(k-9)\chi_{p_9}(k-9)=-1\). At the seed exponent projection modulo 173, only \(k\equiv4\bmod173\) survives, so the required large-prime character there is \(+1\). Since \(172\mid43M\), the mod-173 target is periodic in \(i\) with period 43. Its image excludes \(i\bmod43\) in \(\{1,2,5,7,11,17,20,21,25,26,28,29,30,33,34,35,36,42\}\). The large-prime projection at anchor 9 and the combined cover remain **Open**. Any unbounded positive-index solution sequence gives \(k(2Y-287)\to-408\), binary zero runs of length \(n-8\) at denominator \(2^n=2^{N-1}\), and next nine digits `100011110` from just below the tail boundary \(287/512\).

**External input.** The moving-column arguments use Jacobi multiplicativity, quadratic reciprocity and its supplementary laws together with signed Padé interpolation from Phase 54. [Phase 54 interpolation and symbol](../phase54/w2-ex-e-recip-sol.md#2-the-moving-symbol-and-the-square-projection) · [Jacobi reciprocity](https://crypto.stanford.edu/pbc/notes/numbertheory/quadrecip.html)

## 6. Closing the next signed products

**Finite certificate.** For ternary middle product \(+83\), odd coordinates and primitivity leave only \((1,-83),(83,-1)\) at even indices and \((1,83),(83,1)\) at odd indices. For the two even cases the prime image columns at 7 and 13 already have empty exponent intersection for \(F=4\cdot3^n\). For the two odd cases the respective prime sets are \(\{7,41,73\}\) and \(\{7,11,61,73\}\). Thus \(+83\) cannot yield a late cylinder.

For dyadic products enumerate all primitive ordered signed pairs with \(a>0\), \(b\equiv a\bmod8\) on even indices and \(a+b\equiv0\bmod64\) on odd indices. The complete counts are six parity-rows (eight branches, as the two odd rows split modulo 4) at \(+295\), four even branches at \(-297\), and four even branches at \(+303\). The fixed-prime columns rule out all of \(+303\), two rows of \(+295\) and three rows of \(-297\). The remaining rows are closed at the following moving anchors, valid at large \(k\). For each, the left Jacobi symbol is \(-1\) and the even exponent makes the right side \(+1\).

- \(+295\), \((5,-59)\), even root \(9744\bmod16384\), \(N\equiv6\bmod110880\). Anchor 2 gives \(G=-24\).
- \(+295\), \((59,-5)\), even root \(6640\bmod16384\), the same exponent class. Anchor 1 gives \(G=-54\).
- \(+295\), \((5,59)\), odd roots \(389,1267\bmod4096\), \(N\equiv6\bmod27720\). Anchors \(-1,3\) give \(G=-64,768\) respectively.
- \(+295\), \((59,5)\), odd roots \(2829,3707\bmod4096\), the same exponent class. Anchor \(-1\) gives \(G=-64\) at both roots.
- \(-297\), \((27,11)\), even root \(4508\bmod16384\), \(N\equiv4\bmod110880\). Anchor \(-2\) gives \(G=-104\), with \(k\bmod13\in\{0,6\}\).

The exact 2-adic ratio distances from Phase 54 make the root scans exhaustive at valuation 16. Prime-image scans use the full signed recurrence period at the required parity and the complete exponent period. Small seed examples such as \(F_{5,59}(1)=64\) and \(F_{27,11}(0)=16\) remain compatible with the fixed columns. [Phase 54 dyadic lattice, ratio distances and previous cover](../phase54/w1-e-euler-astra.md#1-the-two-late-branches)

**Paper proof, dyadic consequence.** For odd nearest numerators the signed doubled product is \(-1\bmod8\). With the Phase 54 exclusions and these three new products removed, the next candidates above \(+287\) are \(-305,+311\). Thus the rounding-up floor is \(305/2\). Where the product-287 branch is excluded by any of the exponent restrictions, the unsigned floor is \(305/2\) and the rounding-down floor is \(311/2\). The unrestricted floor remains \(287/2\). If the nearest numerator is even, cancel the common \(2^v\) from numerator and denominator. The resulting positive odd-numerator denominator tends to infinity on every bounded-error subsequence, since a repeated reduced denominator has positive distance to integers and multiplication by \(4^v\) would diverge. The error scales by \(4^v\), giving an unsigned floor of at least \(4(287/2)=574\) on even numerators. These are asymptotic floors. **Open.** No unbounded solution sequence for the surviving product-287 branch is established here.

## 7. Exact replay and evidence scope

**Finite certificate.** [Standalone verifier](../../scripts/phase55_w1_e_sol.py). The verifier's embedded AST audit rejects floating-point and complex literals and constructors, true division, and assertions. It computes the signed cylinder and full rational-expansion projections, checks representative exact Padé and frequency identities, traverses the complete bounded-run graphs, reconstructs both explicit word controls, enumerates the fixed and moving modular covers, and streams the full prime projection with the three square samples. The quantified claims use the paper arguments above. The computations certify the finite domains and exact constants in those arguments.

On Hail, CPython 3.14.4 ran the following two commands on byte-identical copies of the verifier.

```sh
python3 -I -B scripts/phase55_w1_e_sol.py
python3 -I -B -O scripts/phase55_w1_e_sol.py
```

Both processes exited 0 with empty stderr and byte-identical 470-byte stdout. The source and stdout use LF line endings.

- Script SHA-256 `e562dfa2c2476dde6c81ec1f8a5df4c9cd5543a021f6a2cfd20cebef108ca99c`
- Stdout SHA-256 `4eb8b2d9f8061f459894dd86b3b5856e2e059b3944f485d4099f0351397fb2e5`
- Empty stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

No benchmark status is changed. No cross-provider review is claimed for this note. Cross-provider AI review is not independent human peer review.
