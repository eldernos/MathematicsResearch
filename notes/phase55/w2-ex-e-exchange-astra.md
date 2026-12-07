# Euler's ternary runs, their preceding digits, and signed Padé floors

1. **Desired theorem.** Every ternary digit of \(e=\exp(1)\) occurs infinitely often. Determine which runs would already imply this and which small signed errors are arithmetically possible.
2. **Previous best result.** Wave I obtained a logarithmic deficit for ones if 2 disappears and for one fixed endpoint if 1 disappears. If 0 disappears, its middle-residue test allows \(7/8=0.\overline{21}_3\). The unrestricted ternary endpoint and middle floors were \(13/2,29/2\). The dyadic rounding-up floor was \(305/2\). [Wave I Euler](w1-e-euler-sol.md)
3. **First missing implication.** A two-letter tail need not contain runs close to their maximal length. The occurrence of infinitely many such runs in \(e\) is open.
4. **New arithmetic input.** At the same Padé index, a denominator root modulo \(3^m\) determines the \(m\) digits *before* the run through the numerator determinant. Intersect these digits with the real successor at a cut inside the run. A separate moving modulus \(k-3\) closes the middle product \(-29\).
5. **Strongest counterexample.** Wave I's sparse word on each alphabet has \(H=n-2\log_3 n\) at \(n=3^j\). It passes the new fixed-deficit and growing-window tests. The short-run aperiodic word also passes.
6. **Smallest useful success.** **Paper proof** with a **Finite certificate**. Under *any* eventual two-digit ternary alphabet, every sufficiently late run has \(H\le n-13\). Infinitely many runs with \(H\ge n-12\) would force all three digits to recur and a fixed digit's limsup frequency error to be at least \(2/9\). The ternary middle floor rises to \(35/2\). The dyadic rounding-up floor and the unsigned floor away from \((7,-41)\) rise to \(321/2\).

W2-Ex-E-Astra. Branch `research/phase-55-classical-recurrence-and-discrepancy`. Phase base receipt \(\mathtt{9407400e45ae9e3b33778b608d69cd4a0f5775ef}\). Positions in the fractional expansion are one-based. An actual start at position \(n+1\) follows a different digit at \(n\). The statements about floors mean eventual lower bounds up to any positive \(\varepsilon\). None asserts attainment. [Exact verifier](../../scripts/phase55_w2_ex_e_astra.py)

## 1. A two-sided test for a pure ternary run

**Paper proof.** Write \(A_n=\lfloor3^ne\rfloor\). For run digit \(u=0,1,2\), respectively, use

\[
 (q,p)=(3^n,A_n),\quad(2\cdot3^n,2A_n+1),\quad(3^n,A_n+1).
\]

At an actual start \(3\nmid p\). Let \(d\) be fixed and cut the run after \(n-d>0\) digits, allowing the run to continue. Put \(t=\{3^{2n-d}e\}\), \(S=8\) for \(u=1\) and \(S=2\) otherwise. The constant-word identity gives \(2Y= S3^d(t-u/2)\), where \(Y=q(qe-p)\). In particular \(Y\) is bounded for this fixed cut.

Use \(D_{-1}=-1,D_0=D_1=1\), \(E_0=1,E_1=3\), the recurrence \(V_{k+1}=(4k+2)V_k+V_{k-1}\), and \(\sigma=(-1)^{k-1}\). On any unbounded sequence of such starts the adjacent lattice gives, after passing to a subsequence, fixed nonzero original coordinates \(a_0,b_0\), fixed parity of \(k\), and \(k\to\infty\). We have \(2q=a_0D_k+b_0D_{k-1}\), \(2p=a_0E_k+b_0E_{k-1}\), \(2Y\to P=\sigma a_0b_0\), and \(k=O(n)\). Positivity of \(q\) and \(D_k/D_{k-1}\to\infty\) give \(a_0>0\). The Padé denominators are units at 2 and 3. [Adjacent lattice and error estimate](w1-e-euler-sol.md#2-signed-tails-four-digit-cylinders-and-missing-symbols)

In the endpoint even-even case divide the row by \(g=2\); otherwise use \(g=1\). Write \(a=a_0/g,\ b=b_0/g,\ F(k)=aD_k+bD_{k-1}=c3^n\). Thus \(c=1,2,4\) for normalized endpoint, odd endpoint, and odd middle respectively. A common factor of the original coordinates divides both \(2p\) and \(2q\), hence divides 2. In the \(c=1\) case \(a,b\) have opposite parity since the target is odd. The determinant gives

\[
 b_0=\sigma(qE_k-pD_k),\qquad
 p\equiv-\sigma g b\,D_k^{-1}\pmod {3^m}\quad(m\le n).
\]

In particular \(3\nmid b_0\), and the denominator equation gives \(3\nmid a_0\). For each root of \(F(k)=0\bmod 3^m\) at the given parity, recover \(A_n\) modulo \(3^m\) as \(p,(p-1)/2,p-1\) according to \(u=0,1,2\). Division by 2 here uses its modular inverse. The *least significant* digit must be the other symbol \(v\). The remaining \(m-1\) digits must all belong to \(\{u,v\}\) once \(n\) is far enough beyond the missing digit. Leading zeros in this width-\(m\) suffix are actual digit constraints.

The real constraint uses the *same* \(P,k\). The compact set of ternary expansions on \(\{u,v\}\) contains the limit \(t_*=u/2+P/(S3^d)\). Split such an expansion after \(d\) digits. Its integer word \(J\) has exactly \(d\) allowed digits, including leading zeros. Its remaining tail is \(j/S\) for \(0\le j\le S\). Test its expansion by repeated remainders. Since \(S\) is prime to 3, only 0 and 1 are endpoints here. Include 1 as \(.222\ldots\) and 0 as \(.000\ldots\) whenever allowed. This gives the exhaustive candidates

\[
 P=SJ+j-S3^d u/2.
\]

For the middle retain \(P\equiv3\bmod8\); at an endpoint retain \(P\equiv1\bmod4\) for the odd row or \(8\mid P\) for the even-even row. These follow from the denominator parity and \(D_k/D_{k-1}\equiv\sigma\bmod8\). Factor \(P=\sigma g^2ab\) in all primitive ordered signed ways with \(a>0\). This test does not use any previous exclusion list, a first-*different*-successor assumption, or a small positive lower bound for \(|P|\) beyond the unit condition. [Signed congruences](../phase54/w2-ex-e-recip-sol.md#4-ternary-roster-and-floors)

**Finite certificate.** For \(d=12\) and \(m=36\), the counts of candidate parity-rows, in order \((u,v)=(0,1),(0,2),(1,0),(1,2),(2,0),(2,1)\), are \(19350,18312,0,21512,18312,19052\). Of these 96,538 rows precisely three parity/root combinations survive. Each has \(g=1\).

- \((u,v)=(0,1)\), \(P=1\), \(F=D_k-D_{k-1}\), \(k\) even. The root is \(k\equiv1\bmod 3^{36}\).
- \((u,v)=(0,1)\), \(P=1\), \(F=D_k+D_{k-1}\), \(k\) odd. The root is \(k\equiv0\bmod 3^{36}\).
- \((u,v)=(2,1)\), \(P=-7\), \(F=D_k-7D_{k-1}\), \(k\) odd. The root is \(k\equiv2\bmod 3^{36}\).

The induction starts with both specified parity possibilities in their own rows. From an accepted class \(k_0\bmod 2\cdot3^i\) it visits all three lifts \(k_0+2\cdot3^i h,\ 0\le h<3\). The signed Padé interpolation makes \(D_k,D_{k-1}\) periodic modulo \(3^i\) with period \(2\cdot3^i\). To evaluate a lift at large \(i\), the signed reversed sum for \(D_k\) can stop before the first \(\ell\) with \(3^i\mid\ell!\). Its \(\ell\)th unsigned term is \(\binom{k}{\ell}(k+1)\cdots(k+\ell)\), a multiple of \(\ell!\). The smaller cut \(d=2,m=9\) gives the same three exceptional rows out of 34. A separate scan of all \(2\cdot3^9\) indices per row uses the ordinary numerator and denominator recurrences and reconstructs \(p\) directly. It agrees with every lifted root set, including the empty sets. [Signed interpolation and ratio isometry](../phase54/w2-ex-e-recip-sol.md#1-what-the-ratio-determines)

**Paper proof.** The three rows have actual integral roots \(r=1,0,2\), respectively, since \(D_{-1},D_0,D_1,D_2=-1,1,1,7\). Write \(R_k=D_k/D_{k-1}\). For \(k\equiv r\bmod3,\ k\ne r\), the same-class isometry gives

\[
 v_3(F(k))=v_3\big(aD_{k-1}(R_k-R_r)\big)=v_3(k-r).
\]

The exact target therefore forces \(3^n\mid k-r\). At a late positive index, \(0<k-r=O(n)<3^n\). This eliminates all three survivors. Thus a two-letter tail admits only finitely many actual starts with \(H\ge n-12\). The same cap \(H\le n-13\) holds inside a run: if its actual start is \(m+1\le n+1\), its residual length is at most \(m-13-(n-m)\le n-13\). Every fixed initial run is finite by irrationality.

If infinitely many runs meet the cut, all three digits recur. Fix a run symbol on an infinite subsequence. Write \(h=n-12\), \(f,f'\) for its frequencies before and after these \(h\) copies. Then \((n+h)(f'-1/3)-n(f-1/3)=2h/3\). At least one absolute error is \(\ge 2h/[3(2n+h)]\to2/9\). Wave I's equality calculation gives sharpness for unconstrained prefix counts in the limiting two-prefix problem. This gives simultaneous recurrence and a quantitative failure of simple normality *if the long runs occur*. **Open.** Recurrence of all three digits, and existence of infinitely many such starts for \(e\), are unresolved.

**Local version.** At *every* sufficiently late actual start with \(H\ge n-12\), the third digit occurs either in positions \(n-35,\ldots,n-1\) or in \(2n-11,\ldots,2n+2\). To see this, suppose the left width-36 suffix and right width-\((d+2)\) word both use only \(u,v\). For fixed \(d\), eventually \(|2Y-P|<1/9\). The distance from \(t_*\) to any disjoint closed right cylinder of width \(d+2\) is at least \(1/(S3^{d+2})\), by its rational denominator. Since \(|t-t_*|<1/(S3^{d+2})\), the cylinder of \(t\) contains \(t_*\). After splitting off \(J\), the last two digits test \(j/S\) exactly: all interior residues are purely periodic of period at most two, and both endpoints were included explicitly. The checker independently compares the two-digit closed intervals with the infinite-remainder test. The preceding proof now applies at these starts even when all digits recur elsewhere. Position \(n\) itself is already \(v\). The smaller cut has the same conclusion with left positions \(n-8,\ldots,n-1\) and right positions \(2n-1,\ldots,2n+2\).

## 2. Growing deficits, cofactor changes and displacement

**Paper proof.** Take the actual full run length \(H\), put \(d=n-H\), and write \(x_j=\{3^je\}\). Wave I's variable-height lattice gives \(U=2\cdot3^d,\ |2Y-P|<128 U^2/k\). For a middle run \(2Y\equiv8x_{2n}-4\bmod8\). Thus the circle distance of \(x_{2n}\) to \(7/8\) is \(<64\cdot3^{2d}/k\). If

\[
 1024\,3^{2d+L}\le k,\qquad L\ge1,
\]

the next \(L\) digits starting at \(2n+1\) agree with \(2121\ldots\). Indeed multiplication by \(3^j\) amplifies the initial error by at most \(3^j\); equivalently the length-\(L\) cylinder containing \(7/8\) has both boundaries at distance at least \(3^{-L}/8\). The two cycle points are \(7/8,5/8\), both at lag-one displacement \(1/4\). Hence \(\|2x_{2n+j}\|\ge1/8\) for \(0\le j<L\). This gives a growing interrupted-pattern law specifically for missing 0. If \(B_n\) is the length of agreement with \(2121\ldots\) from \(2n+1\), then

\[
 2(n-H)+B_n\ \ge\ \log_3(n/\log n)-O(1).
\]

For \(d\ge\frac12\log_3 n\) this is immediate. Otherwise \(k\gg n/\log n\) by \(q\le4UD_k,\ D_k\le(4k+3)^k,\ k=O(n)\). For missing 2 this alternating block cannot start, recovering the middle logarithmic deficit. For missing 0 a long one-run with small deficit forces a long *alternating* return. A uniform logarithmic pure-run deficit on that alphabet remains **Open**.

At either endpoint, \(2Y\bmod2\) instead puts \(x_{2n}\) within \(256\cdot3^{2d}/k\) in circle distance of 0 (even row) or \(1/2\) (odd row). The former forces a block of zeros or twos on the appropriate side; the latter forces ones. More precisely, if \(1024\,3^{2d+L}\le k\) the first \(L\) digits are constant. Under missing 1 the odd row is excluded for such a window and the even row forces an endpoint return. The formerly uncovered endpoint gets the constant cap in §1 and this growing return alternative. Under missing 2 both possible return symbols lie in \(\{0,1\}\), and under missing 0 they lie in \(\{1,2\}\). [Variable-height estimates and fixed-parity endpoint](w1-e-euler-sol.md#3-growing-error-and-interrupted-runs)

For the discrepancy consequence, \(D_N\) denotes full interval discrepancy of \(x_0,\ldots,x_{N-1}\) and \(A_{N,1}=N^{-1}\sum_{j=0}^{N-2}\|2x_j\|\). Let \(J\) be the union of all certified alternating-shadow index sets \([2n,2n+L)\), intersected with \([0,N-1)\) in the integers. Counting overlaps once gives \(1-D_N(e;3)\ge A_{N,1}\ge |J|/(8N)\). [Wave I finite displacement inequality](w1-pi-discrepancy-astra.md#1-finite-displacement)

There is also an unconditional finite-rate consequence. Let \(T\) count transitions among the first \(N\) digits. At a transition out of 1 the doubled two-digit cylinder has distance at least \(1/9\) from an integer; out of 0 or 2 it has distance at least \(2/9\). These are minima over the six closed mixed cylinders. At most \(\lceil T/2\rceil\) transitions leave 1. Thus \(N A_{N,1}\ge (3T-1)/18\). The eventual unrestricted run cap \(H\le n\) from Phase 54 makes the following actual-start shift at most \(2n\). Iterating from a fixed late start through the run containing the last digit gives \(T\ge\log_2 N-O(1)\), including an incomplete last run. Consequently

\[
 1-D_N(e;3)\ \ge\ \frac{\log_2 N}{6N}-O(1/N).
\]

**Growing-deficit sparsity.** For \(0<\eta<1\), count all actual starts \(3\le n\le X\) with \(d\le(1-\eta)\log_3\log n\), with natural inner logarithm. Their number is

\[
 O_\eta\big((\log X)^{1-\eta}(1+\log\log X)\big)=o(\log X).
\]

Indeed \(U\ll(\log n)^{1-\eta}\), \(k\gg n/\log n\), so \(|P|\le2U+128U^2/k\ll(\log X)^{1-\eta}\). The number of ordered signed nonzero factor pairs of product magnitude at most \(B\) is \(O(B(1+\log B))\), by summing \(\lfloor B/a\rfloor\). Group by primitive row and \(k\bmod3\), allowing both global signs. Within a group two exponents \(n<m\) have exact row valuations \(n,m\). Subtraction and the isometry give \(v_3(k-\ell)=n\); equal indices cannot have both valuations. Since both indices are \(O(X)\), each group contains at most one start above \(C\log X\) for a sufficiently large constant \(C\). Below that cutoff every sufficiently late counted run has length \(\ge n/2\). The next counted start is at least \(3n/2\); there are \(O(1+\log\log X)\) of these starts. For a fixed deficit the original stronger \(O_d(1+\log^* X)\) count still applies. [Wave I exact row spacing](w1-e-euler-sol.md#4-joining-actual-starts-and-the-surviving-words)

**Cofactors and the translate exchange.** For a pure run the relevant rational center is \(u/2\). Write \(q_0=3^n\) at endpoints and \(q_0=2\cdot3^n\) in the middle. At fixed \(s=4,5,7,8\), or any other fixed positive \(s\), an integral multiple \(q'=h q_0=s3^n\) has the center numerator \(p'=hp\), signed error \(Y'=h^2Y\), and coordinates \(h(a_0,b_0)\) in the *same* Padé basis. This holds exactly before taking limits. At an odd middle cofactor the fractional target tends to \(1/2\) on a growing one-run, so it supplies no bounded-error center approximation. These scaled copies preserve the \(7/8\) residue after reduction. At shift \(2n\) the return to \(7/8\) does use cofactor 8, but its guaranteed precision is only \(O(3^{2d}/k)\); multiplying by \(3^{2n}\) does not yield a bounded Padé error there.

For the ternary translates at shift \(n\), \(q=5\cdot3^n\) gives \(q(e+j/5)-(p+j3^n)=qe-p\) for \(j=0,1,2\). At \(q=9\cdot4^n\) the same identity holds for \(e+j/9,\ j=0,1\), with \(j4^n\) in the numerator. Thus the wildcard theorem forces a recurrent full alphabet in at least one ternary translate, and at least three recurrent digits in one quaternary translate. If \(e\) misses a ternary digit, one of the *other two* translates supplies the recurrence. The exact row alignment supplies no way to select \(e\). [Wave I additive disjunctions](w1-w-wildcard-neon.md)

**Controls.** In the \(uv/vu\) word (blocks reversed at powers of 2) every run has length at most 2. A digit period would give an even period and hence a period for the sparse block flags, which have unbounded gaps. In the sparse construction, insert \(u^{n_j-2j}\) at \(n_j+1,\ n_j=3^j,\ j\ge5\), and fill odd gaps alternately from \(v\) to \(v\). Its unbounded runs and infinitely many copies of both symbols rule out periodicity. At a distinguished start \(3^{n-H}=n_j^2\); elsewhere actual runs have length 1. For \(j\ge7\) even the distinguished starts miss the fixed cut. They also miss the growing-deficit count and the shadow precision regime \(k\le Cn\); the right side of the return-length inequality is already covered by \(2d\). Inside a run the residual deficit only increases. Both words have \(H\le n\) eventually, so both obey the transition/discrepancy deduction. The cofactor and translate identities hold for either word as real numbers. The Padé floor certificates concern \(e\); the controls test their proposed pure-run consequences, without assigning a Padé row of \(e\) to a synthetic word.

## 3. Signed floors at ternary and dyadic denominators

**Finite certificate.** At an odd prime \(p\nmid Bc\) enumerate the entire \(2p\)-index cycle of \((D_k,D_{k-1})\bmod p\), retaining the required parity, and compare \(F(k)\) with every residue \(cB^N\bmod p\) of the exponent cycle. Each cycle check includes the return of the full state; the coefficient \(4k+2\) returns as well. For a common exponent period \(T\) use primes with \(\operatorname{ord}_p(B)\mid T\), intersecting exponent masks but allowing independent local index residues. Emptiness is sufficient for exclusion. For ternary rows use primes \(5\le p<2000,\ T=24480\); for dyadic rows use odd primes \(p<1200,\ T=110880\). The filters may stop at the first empty intersection.

At the ternary endpoint \(c=2\), each of \(+29,+37,+61,+73\) has four primitive oriented parity-rows; all four project to the empty set in every case. For the middle \(c=4\) the same sieve recovers the four-row exclusion of \(+83\). At \(-29\) the odd-index rows \((1,-29),(29,-1)\) and the even-index row \((29,1)\) close. Only even \((1,29)\) remains, with \(n\equiv2,12242\bmod24480\).

**Paper proof, moving anchor 3.** On that row \(F(2)=36=4\cdot3^2\) and \(F(3)=274\). For late \(k>3\), put \(w=k-3\). Both exponent classes have even \(n\) and target 36 modulo 32 and 137. The complete mod-3 column has \(k\not\equiv0\bmod3\); modulo 32 the even indices over 36 have \(k\equiv0,2\bmod8\). Thus \(w\) is positive, coprime to 6, and congruent to 5 or 7 modulo 8. At 137, the full even-index column over 36 has **only \(k\equiv2\bmod137\)**. Interpolation gives \(F(k)\equiv-F(3)=-274\bmod w\). Since the target \(4\cdot3^n\) is a square prime to \(w\), its Jacobi symbol is \(+1\). But

\[
 \left(\frac{-274}{w}\right)=
 \left(\frac{-2}{w}\right)\left(\frac{w}{137}\right)
 =-\,\left(\frac{-1}{137}\right)=-1.
\]

Here reciprocity introduces no sign because \(137\equiv1\bmod4\). The positive seed \(k=2,n=2\) lies outside \(k>3\). **External input** in this step is quadratic reciprocity with the supplementary Jacobi laws. [Jacobi symbol and supplementary laws](https://crypto.stanford.edu/pbc/notes/numbertheory/quadrecip.html)

**Paper proof.** The inherited middle roster through magnitude 37 was \(-29,+35,-37\). Therefore at \(q=2\cdot3^n\) the unsigned and rounding-down floors are \(35/2\), and the rounding-up floor is \(37/2\). For a middle numerator divisible by 3 the cancelled error scales by at least 9. An even numerator scales the endpoint error by 4 and gives at least \(4(13/2)=26\). On any bounded sequence the reduced denominators tend to infinity: any bounded set of denominators has strictly positive distance to the nearest numerator at its multiples of \(e\), and an unbounded cancellation factor squares that error multiplier. These cases therefore cannot lower the stated floors. A middle run at \(H=n-2\) now has just \(+35\), hence \(t\to71/72\) and successor \(\mathtt{222}\). Its previous \(\mathtt{002}\) alternative is excluded. The surviving Phase 54 leaves at \(+35\) have even \((1,-35)\), odd \((1,35)\), or odd \((5,7)\); at \(-37\) they have odd \((37,-1)\). They remain **Open**. [Phase 54 complete small-product cover](../phase54/w2-ex-e-recip-sol.md#4-ternary-roster-and-floors)

At \(q=3^n\) the unrestricted unsigned floor stays \(13/2\), and the negative floor stays \(19/2\). The positive roster includes even-even coordinates at \(+16\) and odd coordinates at \(+13,+17\). The negative roster includes \(-19,-23\). In particular \(F_{1,13}(3)=162\), and the two-anchor join still allows 307,122 late exponent classes out of 9,761,706 in its initial slice. The corrected \(-9\) sign excludes \(n\equiv4\bmod78093648\) for \(n\ge6\); the seed exponent 4 is valid. The new digit sieve restricts the surroundings of a long run and supplies no unrestricted exclusion of \((1,13)\). [Wave I exact survivor manifest](manifests/euler-open-branches-final.json) · [Hail join and domains](w1-hail-engine-sol.md#euler-branches)

**Finite certificate, dyadic.** At \(q=2^n\), write \(F(k)=2^N,\ N=n+1\). With odd numerator, \(\sigma ab\equiv-1\bmod8\); primitive rows satisfy \(b\equiv a\bmod8\) at even \(k\) or \(b\equiv-a\bmod64\) at odd \(k\). The complete row counts at \((-305,+311,-313,+319,-321,+327,+335,+343)\) are \((4,2,2,6,6,4,4,2)\). All masks are empty except the even row \((3,107)\) at \(-321\), with \(N\equiv7\bmod110880\). Indeed \(F_{3,107}(2)=128\). The four \(-305\) rows are \((1,305),(5,61),(61,5),(305,1)\); \(+311\) has \((1,-311),(311,-1)\), all even. Both odd-index classes are included by scanning every odd \(k\) for each eligible odd-index row. [Dyadic orientation and necessary row congruences](../phase54/w1-e-euler-astra.md#1-the-two-late-branches)

**Paper proof.** Combining this cover with Wave I:

- The unrestricted dyadic rounding-up floor is \(321/2\). The global unsigned and rounding-down floors stay \(287/2\).
- On exponent classes excluding \((7,-41)\), the unsigned floor is \(321/2\) and the rounding-down floor is \(351/2\). The positive candidates \(311,319,327,335,343\) have all closed. If \(-321\) is also excluded by \(N\not\equiv7\bmod110880\), the next negative candidate is at least 329 in magnitude.
- An even nearest numerator cancels by \(2^v,\ v\ge1\), with sign preserved and the scaled error multiplied by \(4^v\). The reduced odd-numerator denominator tends to infinity on bounded-error sequences as above. This gives at least 574 unsigned and 642 on rounding up for even numerators, irrespective of the original exponent class.

The \((7,-41)\) square lift excludes \(14{,}094{,}960\) of \(28{,}189{,}921\) lifts of the inherited exponent class. The \(r=9\) join excludes \(N\equiv12\bmod188716089073105440\) for late \(k\), and leaves 968,735 classes in the two visited slices. The seed \(F_{7,-41}(4)=4096\) survives. Neither this row nor \((3,107)\) has a known unbounded solution sequence here. [Wave I signed square lift](w1-e-euler-sol.md#5-wave-ii-inputs-for-the-surviving-padé-equations) · [Hail literal join](w1-hail-engine-sol.md#euler-branches)

## 4. Wave III Lean specification

**Open formalization, single target.** Prove the **local third-digit theorem for the cut \(H=n-2\)**. It needs 34 small signed rows, a depth-nine integer certificate and the existing Padé estimates. It implies recurrence of all three digits and the sharp \(2/9\) frequency consequence on an infinite sequence of boundary starts. Its proof needs no Jacobi theorem, unformalized signed roster, classical digit computation, or new external arithmetic input.

Use the existing zero-based \(W(i)=\mathtt{wordAt}\ 3\ 1\ (\mathtt{Real.exp}\ 1)\ i\); \(W(i)\) denotes fractional position \(i+1\). Proposed final statement, with all quantifiers:

```lean
open Filter NormalityChecker.SimpleNormalityKernel
open scoped Topology

theorem euler_ternary_boundary_third_digit :
    ∀ᶠ n : ℕ in atTop, ∀ u v : Fin 3, u ≠ v →
      wordAt 3 1 (Real.exp 1) (n - 1) = v.val →
      (∀ i < n - 2, wordAt 3 1 (Real.exp 1) (n + i) = u.val) →
      ∃ j : ℕ, ((n - 9 ≤ j ∧ j < n) ∨ (2 * n - 2 ≤ j ∧ j < 2 * n + 2)) ∧
        wordAt 3 1 (Real.exp 1) j ≠ u.val ∧
        wordAt 3 1 (Real.exp 1) j ≠ v.val
```

Take an initial threshold \(n\ge10\) before natural subtractions. The declaration above is the proposed theorem signature.

1. **Digit identities.** Define \(A(n)=\lfloor3^n\exp(1)\rfloor:\mathbb Z\), \(q,p,S\) as in §1. Prove \(A(n+1)=3A(n)+W(n)\), the width-nine suffix formula modulo \(3^9\), and the constant-word identity \(2q(qe-p)=S3^2(\operatorname{shift}(3,e,2n-2)-u/2)\). The transition hypothesis gives \(3\nmid p\). The last identity gives \(|Y|\le18\). Reuse the existing constant-word and floor/shift lemmas. [Word and frequency definitions](../../NormalityChecker/SimpleNormalityKernel.lean#L64) · [Existing ternary run proof](../../NormalityChecker/Phase54ArithmeticCertificates.lean#L1030)
2. **Signed coordinates on the actual numerator.** Specialize the general half-integer lattice with \(U=18\). Keep both column identities, the determinant identity for \(b_0\), the original parity and nonzero coordinates. Set \(k=j+1\) for the existing Lean column pair \(D_{j+1},D_j\). Then \(\sigma=(-1)^j\). Eventually \(k>373248\) ensures \(|2Y-P|<1/9\); \(D_k\le4q\) gives \(k\le2n+4\) from \(2^{k-1}\le D_k\). Obtain \(a_0>0\) by bounded coordinates and \(D_k/D_{k-1}\to\infty\). Normalize by \(g\) and prove the three signed congruences in §1. Strengthen the return of `pade_general_half_integer` at the point where its proof defines both coordinates by determinants; its existing statement exposes only the denominator identity. Export the required specialization. [Existing lattice invocation and sign convention](../../NormalityChecker/Phase54ArithmeticCertificates.lean#L960) · [Padé determinant](../../NormalityChecker/ClassicalDigitObstructions.lean#L36)
3. **Right cylinder, integer formulation.** Let \(w\) be the zero-based four-digit word starting at \(2n-2\). If all four digits lie in \(\{u,v\}\), the shift lies in \([w/81,(w+1)/81]\). With \(t_*=u/2+P/(9S)\), \(|2Y-P|<1/9\) puts \(t_*\) in that same closed interval by denominator separation. Multiply by \(81S\) to obtain integer comparisons. Enumerate the 16 allowed four-symbol words and factor all their admissible signed products, keeping endpoints inclusively.
4. **Finite decision and its soundness.** Define an integer recurrence for the two Padé columns modulo \(M=3^9\), with the virtual previous values \(D_{-1}=-1,E_{-1}=1\). In one pass verify that the state returns after \(2M\). Induction on the recurrence gives this period at all indices. Reduce an actual \(k\) to \(\mathtt{Fin}(2M)\). Filter the finite rows of step 3 by this state's denominator equation and the value of its numerator (divide by 2 modulo \(M\) only for \(g=1\)), and by the nine suffix digits from step 1. The implication to the exact three exceptional rows and \(k\equiv r\bmod M\) is a finite Boolean theorem. Prove it with kernel-reducible reflection over the recurrence table, e.g. chunked \(\mathtt{decide}\) over finite lists. The direct two-column scan in the verifier gives an independent reference for all 34 root sets. This treats a terminating real cylinder on both sides without any convention about its canonical expansion.
5. **Eliminate integral roots.** For each \(r=0,1,2\) and matching row as in §1, prove \(F(r)=0\) by evaluation. Specialize the integral cross-determinant factorization to \(h=k-r>0,\ 3\mid h,\ j=r\). It writes the cross determinant as \(h z\) with \(3\nmid z\). Multiplying \(F(k)\) by the unit \(D_{r-1}\) identifies it with \(a\) times that cross determinant, with the virtual value at \(r=0\). From \(3^n\mid F(k)\) deduce \(3^n\mid k-r\). The inequalities \(0<k-r\le2n+4<3^n\) give the contradiction. The ratio isometry needs only agreement modulo 3, even when \(r\) and \(k\) have different parity. [Existing integral factorization](../../NormalityChecker/ComplementaryRadixBounds.lean#L1435)
6. **Asymptotic corollary.** Infinitely many such starts and finite pigeonhole give fixed \(u,v\) along an unbounded subsequence. Both windows in the conclusion have lower endpoints tending to infinity. For frequencies, specialize \(\mathtt{wordCount}\) to a single digit and split \(\mathtt{Finset.range}(n+h)\) at \(n\); the count increases by \(h=n-2\). For any \(n>0,h\ge0\), the resulting real identity proves \(\max(|f_n-1/3|,|f_{n+h}-1/3|)\ge 2h/[3(2n+h)]\) by the triangle inequality. Both prefix indices tend to infinity and the right side tends to \(2/9\). For the finite sharpness witness at real \(h/n=1\) take \(f_n=1/9\) and \(f_{n+h}=5/9\). This gives the sharp limiting constant without requiring integral prefix counts to realize equality for each \(n\).

## 5. Verification and research status

**Finite certificate.** The [standalone verifier](../../scripts/phase55_w2_ex_e_astra.py) uses Python integers and fractions. Its source audit rejects every true-division and power AST operator (including negative powers), assertions, float/complex literals and constructors, and two-argument built-in exponentiation. Modular powers use three arguments; integral exponentiation checks a nonnegative exponent. The signed-floor search ranges and both root domains are specified above. Full-column recurrences, the depth-nine direct scan, four small positive seeds, three integral zero seeds, and both aperiodic controls test separate parts of the reduction.

The same 14,516-byte source was run in both isolated modes on Hail (CPython 3.14.4) and Windows (CPython 3.13.13). All four invocations exited 0 with empty stderr and identical 420-byte, LF-only ASCII stdout.

~~~sh
python -I -B scripts/phase55_w2_ex_e_astra.py
python -I -B -O scripts/phase55_w2_ex_e_astra.py
~~~

- Script SHA-256 `9c8df05e6dda9f162509fb02844c9c8b3eee5c7260a2e549b2a45c2b23df2339`.
- Stdout SHA-256 `e56d5a772e1bb29d64bcc3561478b32ecf843bce0c33380ec5d3aed0c1199ce4`.
- Empty stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

**Open.** A logarithmic pure-run deficit for the missing-0 alphabet, or for both endpoints under missing 1, would require uniform control of rows as \(d\) grows or a new obstruction to the forced returns. The finite prefix sieve proves the stated fixed cut. The displacement estimate tends to zero and does not establish a positive limiting discrepancy gap. The Wave III target is a specification awaiting Lean implementation. These are self-reviewed paper deductions and finite computations. Cross-model review is not independent human peer review.
