# Exceptional Euler convergents and signed hexadecimal displacements of π

Phase 58, Wave I, Track D. Base receipt <code>cfe6a7ed4c0e967e710e0cd3be28db5c11006695</code>.

**Paper proof.** In base three, the exceptional arrivals at which an Euler denominator gets its 3-part from an exact power-of-three index occupy at most half the greedy indices. More generally, bounding the prime-to-three part of that index gives an explicit bound on the number of distinct accessible primitive rows. Along a sequence attaining the prior leading discrepancy coefficient, every such fixed class has share tending to zero. The same results hold at 5 in bases divisible by 5. For arbitrary bases there is an exact test of the signed denominator equation that eliminates *all* proposed carries at once.

**Finite certificate.** At each of the six BA-264 guarded pairs, even the first coordinate on Euler's literal columns excludes every carry. For π, one common arctangent enclosure and the BBP prime residues certify 65 genuine lag-one displacements of size at least \(1/4\) on the length-128 hexadecimal prefix. **Paper proof.** A fixed sparse irrational can preserve the entire sequence of BBP coefficient lcms, all the single-slot prime residues, and all but \(O(\log N)\) literal coefficients through \(N\). Its real lag means tend uniformly to zero. The construction specifies exactly how its arctangent origin differs from the one for π.

**Best prior bound.** GF-510 gives at most three occurrences of *one fixed* primitive row in bases divisible by 2 or 3. In every base the discrepancy bound for Euler's number has numerator \((\log N)^2-2\log N\log\log N\), divided by \(\log b\log2\), up to \(O_b(\log N)\). GF-509 determines the single-slot BBP residues and recovers a literal numerator by an independent real floor. Earlier finite displacement bounds include \(D_{96}(\pi;16)\le7828/10000\) using lag five. [Euler packing and multiplicity](../phase57/w2-ex-euler-disc-sol.md) · [π prime rows and complementary integer](../phase57/w2-ex-log-pi-astra.md) · [Earlier finite π bounds](../phase55/w2-ex-pi-bbp-exchange-astra.md)

## 1. A signed test with the carry eliminated

**Paper proof.** Fix \(b\ge2\), \(0<\delta<2-\sqrt2\), \(a=b-1\), \(s=1/(b+1)\), \(\alpha=1-\delta/2\). Write \(D_N(x;b)\) for the extreme interval discrepancy of the first \(N\) phases \(\{b^nx\}\), starting at \(n=0\), and \(D^-(x;b)=\liminf_ND_N(x;b)\). Set \(d_p=\|ab^pe\|\), where the norm is distance to the nearest integer, and call \(p\) exceptional if \(d_p<bs\,b^{-(1-\delta)p}\). Write \(t(p)=\min\{j\ge p:d_j\ge s\}\). At horizon \(N\) take \(X=\log N\), \(p_0=\lceil X^2\rceil\), \(K=\lfloor\log_b(sN/X^3)\rfloor-1\), and \(p_{i+1}=t(p_i)+K\). Let \(J\) be the first index with \(p_J\ge N-1\). The share denominator is \(J\), weighting each jump once. Interior exceptional pairs have both departure and arrival exceptional. Dropping either endpoint of the chain costs at most one index.

At \(p\to u\) write \(Q=ab^u,\ B=b^{u-p}\). Use the two consecutive Euler convergents \(h/q,j/v\) with \(q\le b^{\alpha u}<v\), using the largest admissible index. Write \(\sigma=hv-jq\). For large \(N\), \(B<q\) uniformly on these chains. Indeed \(u\le2p+O_b(\log p)+K\), \(p\ge p_0\gg K\), and \(q=b^{(\alpha+o(1))u}\) by the ordinary partial quotients. For a centered representative use the half-open interval \([-d/2,d/2)\) modulo \(d\).

Compute two integers using only the oriented denominators and the arrival exponent,
\[
 z=[\sigma Qv^{-1}]_q,\qquad w=(vz-\sigma Q)/q.
 \tag{1}
\]
The prescribed equation \(\sigma(vz'-qw')=Q\) admits a centered pair for *some* incoming carry if and only if \(z,w\in[-B/2,B/2)\). The pair is then unique, the numerator is \(m=(Qh-z)/q\), and the permitted carry class is exactly \(m\bmod B\). To see this, reduction modulo \(q\) forces the first residue in (1). The box has width \(B<q\), so any solution has that very first coordinate. Unimodularity gives \(hv\equiv\sigma\bmod q\), hence \(m\) is integral and \(w=Qj-mv\). Since \(B\mid Q\), any \(C\equiv m\bmod B\) produces the two centered lifts of \(-Cq,-Cv\). Conversely the two lift congruences imply \(C\equiv m\bmod B\) by \(\gcd(q,v)=1\). Eligibility on a real chain additionally requires the incoming carry range, the nearest numerators, the first hit, and the strict flags. For an actual adjacent exceptional pair both residuals lie in the box by the Phase 57 balance estimate. [Centered reconstruction and its \(\delta\)-range](../phase57/w1-d1-euler-starts-astra.md#3-a-two-column-test-at-consecutive-greedy-starts)

For each fixed column pair, (1) is an orbit of multiplication by \(b\) on a **specified** residue, over exactly the integers \(\log_b q/\alpha\le u<\log_b v/\alpha\). If \(g_q=\gcd(Q,q)\), its first coordinate is on a grid of spacing \(g_q\), and the reduced modulus is \(q/g_q\). The sign in the second coordinate tests the prescribed denominator on that same orbit. This is a one-residue counting problem even when exponentially many candidate carries are allowed.

## 2. Counting distinct rows with a large local factor

**External input.** Euler's regular continued fraction is \([2;1,2,1,1,4,1,1,6,1,\ldots]\). Number its columns from \(q_0=1\) and set \(D_0=D_1=1,\ D_{m+1}=(4m+2)D_m+D_{m-1}\). Grouping the three steps gives, in order, for \(m\ge1\),
\[
 q_{3m-1}=(D_{m+1}-D_m)/2,\qquad
 q_{3m}=(D_{m+1}+D_m)/2,\qquad q_{3m+1}=D_{m+1}.
\]
In particular the first triple is \(3,4,7\). Throughout this triple \(\log q_i=m\log m+O(m)\). Indeed the ratio \(D_{m+1}/D_m\) lies between \(4m+2\) and \(4m+3\). Changing the triple index by a bounded amount changes \(\log q_i\) by \(O(\log(2m))\). [Euler, E71](https://scholarlycommons.pacific.edu/euler-works/71/) · [Phase 57 column conventions](../phase57/w2-ex-euler-disc-sol.md#2-multiplicity-across-all-ordinary-euler-column-pairs)

**Paper proof using the inherited ratio isometries.** For each \(\ell=3,5\) the valuations of the three denominators in order are
\[
 \big(v_\ell(m)+v_\ell(m+2),\ v_\ell(m+1),\ 0\big).
 \tag{2}
\]
For 3 this is the Phase 57 formula. For 5, \(R_t=D_t/D_{t-1}\) is a unit with residues \(4,1,2,3,1\) at \(t=0,1,2,3,4\bmod5\). Within each such class \(v_5(R_t-R_{t'})=v_5(t-t')\). The exact reflected anchors are \(R_0=-1,\ R_1=R_{-1}=1\), using the backward recurrence. Applying the distance law at those three anchors with \(t=m+1\) proves (2), including the unit cases. At 2 the valuation triple is \((2+v_2(m(m+2)),0,0)\) for even \(m\) and \((0,1+v_2(m+1),0)\) for odd \(m\). In the even case one of \(m,m+2\) has valuation exactly one, so this 2-part is at most \(8(m+2)\). These formulas concern the full sequence of ordinary denominators. [Five-adic law and anchors](../phase54/w2-ex-e-recip-sol.md#6-base-5-and-other-radix-inputs) · [Dyadic valuation proof](../phase51/w1-de-classical-labs-astra.md#3-exact-dyadic-valuations-for-eulers-convergents-paper-proof)

The GF-510 multiplicity bound extends to **every base divisible by 5**, including bases coprime to 6. At any eligible arrival let \(g=\gcd(Q,m_u)\), with \(m_u\) the nearest numerator. The primitive signed row \((r,s')=((Qh-m_uq)/g,(Qj-m_uv)/g)\) is identified up to simultaneous sign. After an exceptional departure, \(v_5(Q/g)\ge u v_5(b)-K\log_5 b\) by the nonzero carry bound \(0<|C|<b^K\). For polynomial cutoff \(D\)-index \(T_0=N^A\), this exceeds \(\log_5 T_0+5\) eventually. For a finite version, impose this valuation bound directly on distinct reduced nearest fractions and take *all* ordinary adjacent pairs with \(k\ge1\) and associated \(D\)-index \(l=\lfloor(k+5)/3\rfloor\le T_0\).

The three linear forms giving \(\pm2Q/g\) in the basis \(D_l,D_{l-1}\) have coefficient pairs \((r,-r-2s'),(r-s',r+s'),(2r-s',-s')\). Their determinants as changes of coordinates have magnitude 2. Thus a compatible form has unit coefficients at 5. For a fixed projective row \((1,0),(1,1),(1,2),(1,3),(1,4),(0,1)\bmod5\), substitution of the five residues of \(R_l\) gives respectively \(3,3,1,3,2,3\) compatible combinations of pair type and index class. In a given combination, two different indices would have \(v_5(l-l')>\log_5 T_0\) by the ratio isometry. At a single index and pair type inversion fixes the reduced fraction. This proves the bound three. On one chain distinct arrivals give distinct reduced fractions by the intervening first hit. [Unimodular inversion, carry valuation and distinctness](../phase57/w2-ex-euler-disc-sol.md#2-multiplicity-across-all-ordinary-euler-column-pairs)

**Theorem (Paper proof).** Fix \(\ell=3\) or 5 dividing \(b\), and a positive integer \(H\). Count an interior arrival \(u=p_i\) only when both \(p_{i-1}\) and \(u\) are exceptional. Inspect its one selected pair \(q_k,q_{k+1}\). For a column \(q_{3m-1}\) take the index \(\lambda\) among \(m,m+2\) divisible by \(\ell\), if present. For \(q_{3m}\) take \(\lambda=m+1\) if divisible by \(\ell\). The last column in the triple supplies no index. Mark the arrival if some such index has
\[
 \lambda=d\ell^j,\qquad j\ge1,\quad (d,\ell)=1,\quad d\le H.
 \tag{3}
\]
This is the part of the population where a primitive coordinate has \(\ell\)-part \(\lambda/d\), within a fixed factor of the triple index. In fact \(v_\ell(Q/g)\gg\log N\) and \(m_u/g\) is an \(\ell\)-unit. Reducing the two primitive coordinates modulo this power shows that their respective valuations equal \(v_\ell(q_k),v_\ell(q_{k+1})\), by (2) and \(u=O_b(N)\). This identifies which rows the bound counts, including cases where only the second column qualifies.

Let \(s_\ell(H)=\#\{1\le d\le H:\ell\nmid d\}\). The number of **distinct marked primitive rows** at arrivals through \(Y\) on any such chain is at most
\[
 \frac{s_\ell(H)}{\log\ell}\big(\log Y-\log\log Y\big)+O_{b,\delta,H}(1).
 \tag{4}
\]
The same bound holds counting marked indices with multiplicity. An arrival associated to \(\lambda\) has
\[
 \alpha u\log b=\log D_\lambda+O(\log(2\lambda)),\qquad
 u=\frac{\lambda\log\lambda+O(\lambda)}{\alpha\log b}.
 \tag{5}
\]
Indeed its two ordinary indices are within bounded distance of the triple for \(\lambda\), and bracket the scale. Two marked arrivals at the same \(\lambda\) would differ by \(O(\log\lambda)\). The first is exceptional, so the next greedy start is at least \((2-\delta)u+K-1\). This separates the entire cluster. Assign one witnessing label to each marked arrival. Equation (5) gives \(\lambda\le C_{b,\delta}Y/\log Y\). Counting the geometric sequences in (3) proves (4). The unrestricted candidate *index* count has this order even with \(d=1\). For example \(q_{3\lambda-1}\) has the indicated valuation and the balancing interval immediately preceding it has radix-logarithmic width tending to infinity. The number that passes (1) and the real exception tests can be smaller.

There is a separate bound in **jump-index weight**. At \(H=1\), successive marked arrivals have distinct labels that increase by a factor at least \(\ell\). Equation (5) gives a ratio at least \(\ell-o(1)\), uniformly as the initial shift tends to infinity (the \(O(\lambda)\) errors give relative error \(O(1/\log\lambda)\)). Every greedy step has ratio at most \(2+o(1)\). A pair of marked indices is therefore separated by at least \(\lceil\log_2\ell\rceil\) steps. The upper share is at most \(1/2\) at 3 and \(1/3\) at 5.

For **every** fixed \(H\) there is also a fixed \(\delta>0\) giving an upper marked share \(L/(L+1)\), \(L=1+\lfloor\log_2 H\rfloor\). Form the finite set of ratios \(d'\ell^a/d\in[1,3]\), with \(d,d'\le H\) prime to \(\ell\) and \(a\in\mathbb Z\). Choose \(\delta<2-\sqrt2\) small enough that the largest member below 2 is strictly below \(2-\delta\). Consecutive marked indices give an actual ratio in \([2-\delta-o(1),2+o(1)]\). Their label ratio is bounded, and differs from the actual ratio by \(o(1)\) by (5). Hence it must equal 2. Unique factorization gives \(d'=2d\) and \(j'=j\). A run of marked indices has length at most \(L\), proving the bound. A chain of labels \(1,2,4,\ldots\) times the same \(\ell^j\) explains the length bound for the combinatorial test. This construction asserts no Euler exceptions.

**Conditional discrepancy consequence.** If a subsequence attains the prior leading coefficient \(1/(\log b\log2)\) for \(N(1-D_N(e;b))/X^2\), the marked share tends to **zero** for every fixed \(H\) and admissible \(\delta\). To prove this, the Phase 57 packing bound gives \(J\sim X/\log2\) along this subsequence. In detail the short-arc outside count is at least \(K(J-1)\) when the arc contains a lag-one pair, and the other cases cost at least \(\min(X^3,(N-1)/2)\). Combine with the waiting-envelope lower bound on \(J\). Write \(y_i=\log_\ell(p_i/\log p_i)\). Since \(p_J=O_b(N)\), \(\log p_J=X+O_b(1)\) and \(\log p_0=O(\log X)\). The increments of \(\log p_i\) are at most \(\log2+o(1)\) uniformly and their average tends to \(\log2\). Thus their mean absolute deviation from \(\log2\) tends to zero. The increments of \(\log\log p_i\) are nonnegative with total \(O(\log X)\). It follows that \(y_{i+1}-y_i\) tends to \(\omega=\log_\ell2\) in mean absolute deviation.

For each integer \(t\ne0\), telescope the exponentials \(e^{2\pi it y_i}\). The difference of their mean and \(e^{2\pi it\omega}\) times that mean is \(o(1)\), by the Lipschitz bound and the two endpoint terms. Since \(\omega\) is irrational, each nonconstant Fourier mean tends to zero. Trigonometric approximation yields uniform distribution modulo one in this array of \(J\) jump indices. At a marked index (5) confines \(y_i\bmod1\) within \(o(1)\) of the finite set \(\{\log_\ell(d/(\alpha\log b)):1\le d\le H,\ \ell\nmid d\}\). Covering it by intervals of arbitrarily small total length gives the assertion. In particular a positive lower marked share on all large horizons would force a strict leading discrepancy gain. At 2 the doubling rotation is resonant and this proof does not give that consequence.

**First missing implication for \(e\).** The complements of (3) contain ordinary and exceptional rows. The valuations allow small prime parts at arbitrarily large indices. No upper share below one for *all* exceptions, or lower share for Phase 57's signed predecessor bonuses, follows here. One proposed input is a subunit count on consecutive exceptional matches of (1) with both index cofactors unrestricted, at the literal \(b^u\) and the signed \(w\). Another is a positive lower share for (3) on a putatively extremal sequence. The explicit restricted count (4) and the three-occurrence extension at 5 are the unconditional intermediate results.

## 3. A real signed hexadecimal displacement from overlapping poles

**External input.** Write \(c_k=4/(8k+1)-2/(8k+4)-1/(8k+5)-1/(8k+6)\), \(H_n=\sum_{k=0}^n16^{n-k}c_k\), \(E_n=\operatorname{lcm}_{k\le n}\operatorname{den}(c_k)\), \(\tau_n=16^n\pi-H_n\). The denominators use whole reduced coefficients. The BBP identity gives \(0<\tau_n<1/(15(n+1)^2)\) using \(0<c_k<1/k^2\) for \(k\ge1\). [Bailey, formula (1)](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf) · [Coefficient bound and single-slot theorem](../phase57/w2-ex-log-pi-astra.md#4-an-exponentially-large-block-of-single-bbp-terms)

**Paper proof.** At \(n\ge6\), \(h\ge1\), set \(a_h=16^h-1,\ L=16^na_h,\ E=E_{n+h}\). Take the product \(R\) of primes \(3(n+h)<p\le4n\) with \(p\nmid a_h\), and \(M=E/R\). For each such \(p\), GF-509 gives a unique coefficient \(k_p\) with weight \(w_p\), namely \(((p-1)/8,4)\) for \(p\equiv1\bmod8\), \(((p-5)/8,-1)\) for \(p\equiv5\bmod8\), and \(((p-3)/4,-1/2)\) otherwise. Compute \(W\bmod R\) by CRT from
\[
 W\equiv (E/p)a_hw_p16^{n-k_p}\pmod p .
\]
Then \(\Delta H=H_{n+h}-H_n=W/E+J/M\) for some integer \(J\). This uses the common row \(E\) and retains the absolute sign of the difference.

Use one independent head \(F(P,t)\) across the prefix, with \(R\mid P\) on every tested pair and \(0<\pi-F(P,t)<2^{-t}\). Here \(q=2^{t+3}P,\ m=2\lceil(t+4)/4\rceil\), \(A_m(x)=\sum_{k<m}(-1)^kx^{2k+1}/(2k+1)\) with \(k\ge0\), and \(F=4(A_m(q/(2q+1))+A_m(q^2/(3q^2+3q+1)))\). All its summands have denominator coprime to \(P\). Write \(T_i=\sum_{k=1}^s16^{-k}c_{i+k}\), \(e_s=4/(15\cdot16^s)\). The two omitted tails both lie in \((0,e_s)\). Intersect the integer lattice with the interval obtained from
\[
 \left|J-\left(M(L\pi+T_n-T_{n+h})-W/R\right)\right|< M e_s .
 \tag{6}
\]
Substituting the arctangent enclosure for \(\pi\) determines \(J\) whenever the interval has length below 1, since existence is known. The genuine signed lag on the circle then lies within \(e_s\) of \(W/E+J/M-T_n+T_{n+h}\). The real rounding identifies the high part of the signed numerator. A nonzero \(W\bmod R\) alone permits distances of grid size. [Coprime arctangent head and remainder proof](../phase57/w1-d2-pi-cofactors-astra.md#1-a-denominator-profile-chosen-before-evaluating-the-angles)

**Finite certificate.** At \(N=128,h=1\) there are 120 starts \(6\le n<127\) with a nonempty overlap, and 1,314 prime incidences. Signed distance is the representative in \([-1/2,1/2)\). Of these starts, 33 have displacement at most \(-1/4\), 32 at least \(1/4\). The sum of certified lower distances divided by **128** is at least \(24092/100000\), giving \(D_{128}(\pi;16)\le75908/100000\). This uses just the prime-bearing pairs. For any arc of length \(l\), each pair inside contributes at most \(l\), and each outside endpoint can be charged at most twice at cost at most \(1/2\) per charge. Taking the interval infimum gives the discrepancy assertion. The replay verifies the recovered unwrapped differences against the direct BBP heads. It encloses the arctangent polynomials by fixed-point outward integer rounding and checks signed clearance from both the antipode and the threshold.

**Binary alternative (Paper proof).** A less demanding real statistic suffices in base 2. For any \(x\), \(D^-(x;2)<1\) is equivalent to positive limsup of \(N^{-1}\sum_{n<N}\|16^n x\|\). A positive mean contributes one quarter as much to the binary lag-one mean on \(4N\) points by taking starts \(4n\). Conversely, if the mean tends to zero, \(\|2^{4n+r}x\|\le2^r\|16^nx\|\) for \(0\le r<4\). Hence the binary phases concentrate on arbitrarily short arcs about zero, also for prefixes between multiples of four, giving discrepancy tending to one. GF-509's absolute complementary integer plus its tail provides exactly the input on the right for \(x=\pi\). Its positive limsup remains **Open**.

## 4. A common-origin counterexample with the exact BBP lcm at every row

**Paper proof using the prime number theorem.** Write \(R_n=\prod_{3n<p\le4n}p\) over primes at \(n\ge6\), and \(Q_n\) for the part of \(\operatorname{lcm}(1,\ldots,n)\) coprime to 210. Start at a sufficiently large integer \(a\) and use consecutive packets \([a,b)\) with \(b=\lfloor3a/2\rfloor\), starting the next packet at \(b\). Here \(b\) is a packet endpoint. At entry take
\[
 M_a=\prod_{b<p\le3a}p,\qquad
 A_a=\frac{\lfloor M_a16^a(y-\pi)+1/2\rfloor}{M_a}.
 \tag{7}
\]
Fix the same real target \(y\) once for every packet. Each \(p\mid M_a\) already divides \(E_{a-1}\) because at \(r=\lfloor p/3\rfloor<a\) it satisfies \(3r<p\le4r\) for large \(a\). Also \(M_a\) is coprime to \(Q_b\) and every \(R_n\) for \(a\le n<b\). The prime number theorem gives \(\log M_a=(3/2+o(1))a\). In particular there is room for the factor \(16^{b-a}\), since \(\tfrac12\log16<\tfrac32\). [Prime number theorem, §2, fixed modulus 1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2) · [Earlier dyadic correction and its denominator limitation](../phase55/w2-ex-pi-bbp-exchange-astra.md#3-cofactors-and-poles-in-aligned-bbp-heads)

Set \(V_n=16^{n-a}A_a\) in the packet and zero before the initial entry. Replace the native heads by \(H'_n=H_n+V_n\) and the coefficients by \(c'_n=c_n+V_n-16V_{n-1}\), with \(V_{-1}=0\). These choices give four properties.

1. Every nonentry coefficient is exactly the literal \(c_n\). There are \(O(\log N)\) entries through \(N\). At every row the coefficient lcm is exactly \(E_n\). At an entry the correction has denominator dividing \(E_{n-1}\) because both the new and the previous entry moduli divide it. Thus replacing \(c_n\) by \(c'_n\) in the lcm with \(E_{n-1}\) is reversible. This proves the assertion by induction.
2. Every original single-slot principal part survives, including its exact signed residue and its unique slot among the coefficients through the given row. At \(3n<p\le4n\) every correction through \(n\) is \(p\)-integral because its prime divisors are at most three times its own entry index. Consequently the overlapping lag residues, including their precise cancellation at \(p\mid16^h-1\), survive as well.
3. In a packet use the original arctangent head with support mask \(P=Q_b\prod_{a\le n<b}R_n\) and the rationally adjusted companion \(F'=F(P,t)+16^{-a}A_a\). Its denominator is coprime to \(P\). The two heads have **exactly the old signed difference** at every row of the packet. The same holds for differences of these differences, even across packets using the designated companion on each row. The true error at either head changes by at most
\[
 |16^n(y-\pi)-V_n|\le\frac{16^{n-a}}{2M_a}
 \le \exp\big(-[\,3/2-(\log16)/2+o(1)\,]a\big).
 \tag{8}
\]
   The original arctangent error can be made smaller still by taking \(t\ge5b\). The factor \(1/(2M_a)\) is the exact uniform real covering radius for a single lift on the specified entry grid, attained at its midpoints. Across one packet the same lift propagates by 16 at every step.
4. The new coefficients sum with BBP weights to \(y\). This follows by telescoping the finite heads, dividing by \(16^n\), and using (8). Beyond the initial entry, each correction is exponentially small by applying (8) at two consecutive rows. Thus the series converges absolutely and \(c'_n>0\) eventually since \(c_n\asymp n^{-2}\). To have positivity even at the first correction, prescribe an arbitrarily long initial hexadecimal prefix of \(\pi\) for \(y\), through at least twice the first entry, and append a sparse tail. The same estimates make the initial correction smaller than \(c_a\) for sufficiently large \(a\).

For a concrete falsifying target take \(y=3+\sum_{j\ge0}16^{-2^j}\), or attach its fractional digits to the finite prefix just described. It is irrational by its unbounded zero runs and infinitely many ones. Each spike through \(N\) contributes at most \(\sum_{r\ge1}16^{-r}=1/15\) to \(\sum_{n<N}\|16^ny\|\), and all future spikes together contribute \(O(1)\). The triangle inequality gives
\[
 \max_{1\le h<N}\frac1N\sum_{n<N-h}\|16^{n+h}y-16^ny\|
 =O\big(\log(2N)/N\big).
\]
The phases concentrate at zero, so \(D_N(y;16)\to1\), also \(D_N(y;2)\to1\). All comparisons use the very same \(y\) on every prefix. The constructed companion includes the rational adjustment in (7), and the sparse entry increments are changed. Its approximation error includes (8). GF-509's arbitrarily precise **unadjusted** arctangent head singles out \(\pi\). The correction uses primes strictly above the BA-260 mask and does not restore a forbidden nonzero BA-260 class. Nor does the construction prescribe the entry coefficient's original *individual* denominator or the original termwise numerator divisibility of the arctangent polynomial.

**Sharp packet width (Paper proof).** More generally let \(b=a+w,\ w=\lfloor ca\rfloor,\ 0<c<2\). Allow one packet entry shift in the old grid \(E_{a-1}^{-1}\mathbb Z\), with unwrapped propagation by 16. Require coprimality of the companion denominator with \(Q_b\) and preservation of every future BBP single-slot residue at its original coefficient. For large \(a\) the largest permissible entry denominator is exactly
\[
 G_a=\left(\prod_{p\in\{3,5,7\}}p^{v_p(E_{a-1})}\right)
      \prod_{b<p\le3a}p ,
 \qquad \log G_a=(2-c)a+o(a).
 \tag{9}
\]
Indeed for each prime \(p>3a\), take \(r=\max(a,\lceil p/4\rceil)\). Then \(3r<p\le4r\), and at row \(r\) preserving the principal part of *each individual slot* forces the correction at slot \(a\) to be \(p\)-integral. All earlier entry shifts are integral there by the same argument, starting at the first entry. Thus the shift itself is \(p\)-integral. At \(p\le b\) the mask removes every prime except \(2,3,5,7\), and \(E_{a-1}\) is odd. The three permitted small prime powers are \(O(a)\) individually, by the four linear denominators. For \(b<p\le3a\) the preceding single-slot argument at \(\lfloor p/3\rfloor\) puts \(p\) in \(E_{a-1}\), and \(p^2>8a+6\) makes its exponent one. Every denominator dividing (9) passes the coprimality and slot tests. Choosing the nearest point on that grid supplies the real approximation.

Consequently the exact worst-case minimum unwrapped error at the final offset \(w-1\), over all real entry phases, is \(16^{w-1}/(2G_a)\). Its logarithm divided by \(a\) tends to \(c(1+\log16)-2\). The construction shadows every target with exponentially small error for \(c<2/(1+\log16)\). Above that threshold a uniform bound tending to zero is impossible in this one-lift model. The argument gives no endpoint decision at equality and no lower bound for a specified target. The packet choice \(c=1/2\) in (7) lies strictly below the threshold. This calculation uses future single-slot tests even for primes beyond the packet's right edge. An endpoint-head congruence alone only constrains the sum over slots.

**First missing implication for \(\pi\).** The positive fixed-threshold count from (6) is needed on unbounded prefixes. The exponentially large pole product controls only one residue before real rounding. Even the exact coefficient lcm, a density-one set of literal increments, equality of signed interformula differences and exponentially accurate common-origin companions admit the preceding collapse. **Conditional.** A uniform positive fraction \(\rho\) of genuine pairs at distance at least \(\eta\) for a single lag per prefix on unbounded prefixes gives \(D^-(\pi;16)\le1-\rho\eta\). A lower bound for the frequency with which the rounded integer in (6), after restoring \(W/E\) and both signed tails, gives a phase outside an arc of fixed radius about zero would supply such input. A positive fraction in the absolute binary alternative would suffice for base 2. The finite signed count and the fixed-origin obstruction are the smallest achieved outcomes on this route.

**Wave II exchange with Track B.** For a literal packet pass the common origin, radix, mask, precision and prefix length. For each signed pair pass its start, lag, CRT residue, complementary modulus, both signed tail bounds, and the certified integer or interval from (6). Count starts at one lag with the full prefix length as denominator. For a proposed logarithm control with radix \(B\), identify the exact entry denominator \(G\) left by **all future protected slots** and the independent companion mask. If one adjustment propagates unchanged through \(w\) rows, its exact uniform final-offset radius is \(B^{w-1}/(2G)\) in unwrapped phase. This follows by nearest-grid rounding at entry. The evaluation (9) uses the BBP denominators specifically. Applying that evaluation to the logarithm would require a new denominator calculation.

## 5. Exact replay

**Finite certificate.** The verifier checks 512 full Euler triples at each of 2, 3 and 5, 378 five-adic distance identities, the six five-adic projective multiplicities, and both directions of (1) on 12,700 small boxes (1,857 nonempty). At the six BA-264 starts it rebuilds the inherited control cylinders, flags, shadow hits and signed reconstruction on each control's own true columns. At the *same* \((p,u)\), the literal Euler lower coordinate in (1) has \(2|z|/B\) at least \(2^j\) for \(j=5199,5220,5227,5202,5225,5228\), respectively in increasing cut order \(6561,6568,6576,6583,6591,6598\). Distinguishing these controls from Euler at six prescribed pairs gives no asymptotic share estimate.

A separate factorial-series enclosure certifies all shifts \(0\le p\le65536\) at \(\delta=1/2\), weighted once per integer shift. Their complete exceptional sets are \(\{0,1,2,5,6\}\) in base 2, \(\{0,1,2\}\) in base 3 and \(\{0,1\}\) in base 5. Thus there are exactly zero accessible adjacent exceptional rows with exceptional arrival \(64\le u\le65536\) in any of these bases, for any chain in range. For \(p\ge64\), an exception would force the next 31 digits of \((b-1)e\) to be all zero or all \(b-1\). The maximum such run lengths on the specified starts are 18, 11, 8. The prefix includes 32 guard places beyond the final shift. The small shifts use both ends of the enclosure directly.

For the hexadecimal calculation the code takes one \(P\) containing every odd prime through 512, \(t=512+\operatorname{bitlength}(E_{127})+12\), and enough explicit BBP tail terms for (6) at every tested start. The control replay separately follows four splice entries \(24,36,54,81\) through row 107. It verifies equality of every prefix lcm and each single-slot normalized residue, packet coprimality, (8), and the signed head difference using an exact small-order arctangent polynomial. All 84 sparse-target lag-one distances on starts \(24,\ldots,107\) are below \(1/4\). The small-order head checks the algebraic identity. The high-precision enclosure is used for the literal displacement counts and the entry lift.

Run from the repository root with the [Track D verifier](../../scripts/phase58_w1_d_euler_pi_astra.py) and the [pinned BA-264 verifier](../../scripts/phase57_w2_ex_euler_disc_sol.py) present.

~~~sh
python -I -B scripts/phase58_w1_d_euler_pi_astra.py
python -I -B -O scripts/phase58_w1_d_euler_pi_astra.py
~~~

The verifier independently filters \(E_{a-1}\) at all \(24\le a<128\) for each of \(w=\lfloor a/2\rfloor,\lfloor2a/3\rfloor\), checking all 208 maximal grids against (9). The exact radius is below one at 104 and 5 entries, respectively. The asymptotic threshold follows from the proof of (9).

Windows 11 AMD64, CPython 3.13.13. Both local runs exited 0, with empty stderr and byte-identical 1,564-byte LF stdout. Input hashes agreed before and after. Wall times in the paired run were 13.63 and 12.82 seconds respectively. All finite comparisons use integer or rational arithmetic. The embedded AST check also audits the pinned control source.

- Script (15,178 bytes) SHA-256 <code>732049a4ecc64f7fac0bc651198efdd54f61b81810e7960f37b19c7caaddf9b8</code>.
- BA-264 input SHA-256 <code>6871b9cbd1011c1aa8ed62b21eb161c27912918b4ed7fb655d659cc8ee9a9c30</code>.
- Stdout SHA-256 <code>af8a294d96658f4d82aa0bb6e57839438a069ef417f58c414e3e7df72a2148b0</code>.
- Empty stderr SHA-256 <code>e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855</code>.

The unrestricted Euler shares, a strict leading gain for \(e\), and positive asymptotic genuine-hit density for \(\pi\) remain **Open**. These arguments received author self-review. Cross-model review is not independent human peer review.
