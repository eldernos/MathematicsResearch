# Phase 56 W1-LogPi · Paired rational representations at their literal origins

**Paper proof.** The Lambert control cancels the whole Fermat cofactor, including composite instances. For \(\ln 2\), an absolute prime-to-three residue gives a two-step test that rejects both adjusted Phase 55 controls on the same Taylor trajectory. For \(\pi\), exact interformula differences and the lags 5 and 11 can leave simultaneous common lifts with separation smaller than any fixed inverse power of the index. The latter statement concerns projected congruences in the head lattices. The full rational numerators select the literal lift.

**Open.** A positive asymptotic density of fourth-label hits or lag separation for \(\ln 2\), and a positive asymptotic lag mean or successful bounded multiplier menu for \(\pi\), remain open. The finite counts below apply only at their stated cutoffs.

## I. Lambert known-answer control

**Paper proof.** For \(r=1,3\), write \(S_r=\sum_{d\ge1}d^r/(2^d-1)\) and \(H_r(N)=\sum_{d\le N}d^r2^{N\bmod d}/(2^d-1)\). For each \(d\le N\), \(2^N\equiv 2^{N\bmod d}\pmod{2^d-1}\), so the difference of those terms in \(2^NS_r\) and \(H_r(N)\) is integral. For \(d=N+k>N\), split the geometric expansion after the first power of \(2^{-d}\). The sum of the omitted first powers is the integer

\[
\sum_{k\ge1}\frac{(N+k)^r}{2^k}
=
\begin{cases}
N+2,&r=1,\\
N^3+6N^2+18N+26,&r=3 .
\end{cases}
\]

These identities follow by differentiating the geometric series and evaluating at \(1/2\). After subtracting that integer the exact positive error is

\[
T_r(N)=\sum_{k\ge1}\frac{(N+k)^r}{2^k(2^{N+k}-1)}
< C_r(N+1)^r 2^{-N},\qquad C_1=8/9,\quad C_3=88/27.
\]

Use \(N+k\le (N+1)k\), \(1-2^{-N-k}\ge1/2\), and \(\sum_{k\ge1}k^r4^{-k}=4/9,44/27\), respectively. The first term of \(T_r(N)\) is already of order \(N^r2^{-N}\).

Let \(N\ge2\), \(D=2^{\lfloor\log_2N\rfloor}\), \(J=2^{D/2}+1\). For every \(p\mid J\), \(p\) is odd and \(2^{D/2}\equiv-1\pmod p\). The order of 2 divides \(D\) and fails to divide \(D/2\), so it equals \(D\). Therefore \(p\mid 2^d-1\) with \(1\le d\le N<2D\) exactly at \(d=D\). At that index \(2^D-1=J(J-2)\) with \(J-2\) a unit modulo \(J\). For rationals with denominator coprime to \(J\), reduce by multiplying the numerator by the inverse of the denominator. This gives

\[
JH_r(N)\equiv -D^r2^{N\bmod D}/2\pmod J.
\]

For any integers \(a,b\), the reduced denominator of \(aH_3+bH_1\) is coprime to \(J\) exactly when \(J\mid aD^2+b\). To see this, write the sum over \(JM\), where \(M\) is a multiple of the other denominator factors and \(\gcd(J,M)=1\). Removing all of \(J\) is equivalent to its dividing the integer numerator. The factor \(D\,2^{N\bmod D}/2\) in the residue is a unit. This proves cancellation for \(W_D=H_3-D^2H_1\) without a primality assumption. Taking \(D^2+1\) instead retains the full \(J\) in the reduced denominator. For fixed \((a,b)\ne(0,0)\), eventually \(0<|aD^2+b|<J\). This is the obstruction to transferring the moving cancellation to a fixed-multiplier claim.

The same argument at binary origin \(s\ge0\) keeps the cut at \(N\) and uses \(2^{(N+s)\bmod d}\) in the head. It gives the residue with \(N+s\) in the exponent and the positive error \(2^sT_r(N)\) after subtracting an integer. The signed error for the combination is \(2^s(T_3-D^2T_1)>0\), since each omitted \(d>N\) has \(d^2>D^2\).

**Finite certificate.** All 510 indices \(2\le N\le511\) use both literal sums, the reverse-order single sum with an unreduced common factor 7, origins \(s=0,5\), and the wrong multiplier \(D^2+1\). The Fermat modulus at \(D=64\) is explicitly composite, with divisor 641. Restoring the cofactor \(M\) gives a nonintegral phase at 508 indices at each origin, despite complete \(J\)-cancellation. For each origin the first 16 omitted residual terms and the positive tail bound with cutoff \(N+16\) certify the next binary floor. The small positive residual crosses that binary floor at 10 starts for origin 0 and 16 starts for origin 5. Exact removal of a cofactor leaves a real carry comparison even in this known-answer case.

## II. Literal Taylor and Legendre heads for \(\ln 2\)

### The signed intervals and their coverage

**Paper proof.** Write \(x=\ln 2\), \(S=\sum_{a\ge1}2^{-3^a}/3^a\), \(R=x-S\), and use \(i=2n\). Let \(H_i=\sum_{\ell\le i}2^{i-\ell}/\ell\), let \(G_i\) contain just the terms with \(\ell=3^a\), \(a\ge1\), and put \(Y_i=H_i-G_i\). With \(E_i=\operatorname{lcm}(1,\ldots,i)\) and \(E_0=1\), define \(V_i=[E_iY_i]_{E_i}\) using least nonnegative residues. Then

\[
Y_0=0,\qquad
Y_{i+2}=4Y_i+\frac{2\,{\bf1}_{i+1\notin\{3,9,\ldots\}}}{i+1}+\frac1{i+2},
\qquad 0<4^nR-Y_i<\frac1{i+1}.
\]

The last inequality follows from the positive retained tail of the logarithm series. Set \(b_n=\lfloor 3G_{i+2}\rfloor\bmod4\). The positive omitted Stoneham tail at \(i+2\) is smaller than the reciprocal of the latest power of three in its head, so \(3G_{i+2}\) and \(3\cdot 4^{n+1}S\) have the same floor. The empty-head case \(i=0\) follows from the same positive tail bound \(<1/3\) at cutoff 2. The raw fourth-label test is \(b_nE_i\le4V_i<(b_n+1)E_i\). [Phase 55 remainder and label proof](../phase55/w1-log-remainder-astra.md#3-absolute-numerators-for-the-whole-remainder)

Use \(q=3^m\) and \(B_q=[(q+1)/2,(3q+1)/2)\) in integral starts. These disjoint windows cover \(n\ge2\) and each has size \(q\). Use \(F(t)=3-t-2/t\) and \(c_{r,j}=[t^j]F(t)^r\). In the original Legendre normalization \(D_r=c_{r,0}\), \(N_r=-\sum_{j\ne0}c_{r,j}(2^j-1)/j\), \(S_r=N_r/D_r\) in this section. The integral gives \(D_rx-N_r=\int_1^2 F(t)^r\,dt/t\). Since \(F(t)<1/5\), \(0<x-S_r<15^{-r}\) using \(D_r\ge3^r\). The latter follows by induction from \((r+1)D_{r+1}=3(2r+1)D_r-rD_{r-1}\). The recurrence also holds for \(N_r\), with literal seeds \((D_0,N_0)=(1,0)\), \((D_1,N_1)=(3,2)\), and determinant \(D_rN_{r+1}-D_{r+1}N_r=2/(r+1)\). Phase 55 proves \(D_{q-1},D_{2q}\equiv1\pmod3\) and \(N_{q-1},N_{2q}\equiv0\pmod9\) in \(\mathbb Z_{(3)}\). [Absolute Legendre congruences](../phase55/w1-log-numerators-sol.md#1-the-absolute-legendre-numerators-vanish-modulo-9-at-two-infinite-families-of-orders)

On \(B_q\), \(G_i\) has cut \(q\) and the omitted Stoneham contribution is \(0<4^nS-G_i<\kappa_n=2^{i-3q+1}/(3q)\). Let \(P_q\) be the intersection of the two open Legendre brackets \((S_r,S_r+15^{-r})\) at \(r=q-1,2q\). With signed, unwrapped endpoints put

\[
K_n=4^nP_q\cap (H_i,H_i+1/(i+1)),\qquad
J_n=\bigl(K_n-G_i-(0,\kappa_n)\bigr)\cap (Y_i,Y_i+1/(i+1)).
\]

Thus \(4^nx\in K_n\) and \(4^nR\in J_n\), on the original common scale. For \(J_n=(a,b)\), the feasible digits are \(\lfloor4a\rfloor,\ldots,\lceil4b\rceil-1\bmod4\). A singleton equal to \(b_n\) certifies the hit. Its margin is the smaller distance from the endpoints to the two bounding multiples of \(1/4\). For a lag \(h\), the real displacement lies in \(K_{n+h}-K_n\). Take the lower bound for the distance to the nearest integer on the closure of that interval. If it contains an integer take zero, otherwise take the smaller endpoint distance. Sum over actual pairs and normalize by the *prefix* length, even when the pairs come from one window. The signed tail and both floors are taken before reducing modulo one. [Lag inequality and the prefix convention](../phase55/w1-pi-discrepancy-astra.md#1-finite-displacement)

### A common-seed prime anchor across successive starts

**Paper proof.** Suppose \(p>3\) is prime, \(p\le r<2p\) and \(p\nmid D_{r-p}\). Frobenius gives \(F^r\equiv F(t^p)F^{r-p}\pmod p\). The exponent span of \(F^{r-p}\) is strictly within \((-p,p)\), so \(c_{r,p}\equiv-D_{r-p}\) and \(D_r\equiv3D_{r-p}\pmod p\). Only the \(j=\pm p\) terms of the Laurent formula can contribute to \(pN_r\pmod p\). The two terms agree by \(c_{r,-j}=2^jc_{r,j}\), and \(2^p-1\equiv1\pmod p\). Hence

\[
pN_r\equiv 2D_{r-p}\equiv 2D_r/3\pmod p,\qquad pS_r\equiv2/3\pmod p .
\]

On the Taylor side, whenever \(i<p^2\) the original scale gives

\[
p\,2^{-i}Y_i\equiv\sum_{1\le k\le i/p}\frac1{k2^k}\pmod p .
\]

Only \(\ell=kp\) contributes and \(2^{kp}\equiv2^k\pmod p\). Since \(p\ne3\), no such term is removed. At \(i<p\) the sum is zero. The formula works with \(p^2 2^{-i}Y_i\pmod{p^2}\) by multiplying the displayed relation by \(p\).

More generally take a trial shift \(\eta=z/E_i\) in the scaled state \(Y_i\). The exact links force the trial shift at \(i+2j\) to be \(4^j\eta\). If at each visited row the numerator modulo \(M_j\mid E_{i+2j}\) is prescribed to equal the literal class, the allowed \(z\bmod E_i\) are the multiples of

\[
\operatorname{lcm}_{j}\frac{M_j}{\gcd(M_j,4^j E_{i+2j}/E_i)} .
\]

Indeed the inhomogeneous increments cancel, and each modulus divides the resulting shift \(4^j(E_{i+2j}/E_i)z\). The same proof works in a common enlarged lattice, using its multiples at all visited rows. This compares a single origin over the entire packet.

**Finite certificate.** The adjusted \(j=6\) control uses \((n,n+1)=(126,127)\), \(p=127\), and Legendre orders \(242,243\). The adjusted \(\mathtt{ab002c1f}\) control uses \((8,9)\), \(p=17\), and orders \(18,19\). Each preserves the published reduced Legendre denominator and the mod-9 condition at the first order. The replay verifies the prime-to-three absolute Legendre residue at both orders. On the same Taylor trajectory the shifted proxy passes the coarse \(p^2 4^{-n}Y_{2n}\pmod p\) on the first row and fails \(p^2 4^{-(n+1)}Y_{2n+2}\pmod {p^2}\) on the next. In each case the same nonzero translate has valuation \(-1\) at \(p\) and shifts the two scaled Taylor heads by \(\eta,4\eta\). The two consecutive prime counts on the Taylor side are \(1,2\) for \(j=6\) and \(0,1\) for the card.

For this diagnostic let \(U=\operatorname{lcm}(E_{2n},\operatorname{den}(\eta),p)\) at the first row and \(L=U/3^{v_3(U)}\). The ambient lattice accommodates the published control even when its denominator already violates the literal Taylor lattice. This distinction matters at \(n=8\), where \(E_{16}\) has no 17. In the ambient model, imposing the mod-9 Legendre anchor requires the real unscaled translate to lie in \(9\mathbb Z_{(3)}\). Therefore its scaled version belongs to \((9/L)\mathbb Z\). The first test leaves \(L\) physical origins modulo one. The second requires the numerator of that progression to be divisible by \(p\) and leaves \(L/p\). Exact \(L\) and \(L/p\) are printed by the replay. For the card they are \(354801905480662640\) and \(20870700322391920\).

Intersect the two signed total tubes at the first row's scale by dividing the second by 4. If their intersection has width \(w\), two candidate phases inside it can differ by at most \(w\). At the replay's outward grid \(2^{-40}\), the intersection has width \(1/(4\cdot2^{40})\) in both cases. The closed difference interval \([-w,w]\) contains \(2\lfloor wL/9\rfloor+1\) origins before refinement and \(2\lfloor wL/(9p)\rfloor+1\) after refinement. The card counts are \(17927,1055\). At \(j=6\) even the refined outward count exceeds \(10^{90}\). These counts describe the particular outward interval and projected ambient lattice. The replay computes actual hits from the literal \(Y_0,N_0,N_1\) and full original normalizations. The common grid leaves the other denominator factors free until that restoration.

The original control windows have counts \((0,46,58,22)\) and \((0,54,49,23)\) at the two clocks for \(j=6\), and \((0,37,8,0)\) and \((29,5,6,5)\) for the card. The checks exercise these digit predicates independently of the congruence rejection. [Adjusted Phase 55 witnesses](../phase55/w2-ex-log-exchange-sol.md#3-controls-and-finite-benchmark)

### Window results and the missing lower count

**Finite certificate.** The replay visits every start \(2\le n<9842\), including full \(B_q\) for \(q=3^m\), \(1\le m\le8\). It checks the literal links, the mod-9 Legendre rows and the 3-primary Taylor switch from Phase 55 in its original normalization. An independent atanh sum for \(x\) and an independently truncated Stoneham sum validate the signed tubes and target labels. On \(B_{2187}\) there are 559 raw and 558 certified fourth-label hits. On \(B_{6561}\) there are 1,602 of each. For \(B_{6561}\) the maximum signed remainder tube width and minimum fourth-label carry margin are \(55858142/2^{40}\) and \(207901468/2^{40}\), respectively. At lags \(1,5,11\) the counts at threshold \(1/8\) on the same window are \(4904,4896,4922\). Pairs wholly in that window give lower means \(166/1000,164/1000,165/1000\) after division by the entire prefix length 9,842. Including all certified starts \(n\ge2\) in that prefix gives lower means \(2505/10000,2467/10000,2481/10000\) and the bound \(D_{9842}(\ln 2;4)\le1499/2000\).

**Conditional.** If unbounded \(B_q\) have a proportion at least \(\gamma>0\) of certified fourth labels, the upper prefix density is at least \(2\gamma/3\) because \(q/((3q+1)/2)\to2/3\). The Phase 55 bound then gives \(D^-(x;4)\le1-\gamma/8\). Alternatively, \(\rho q\) signed separations of size at least \(\delta>0\) on these windows at a common lag within each prefix give \(D^-(x;4)\le1-2\rho\delta/3\). The lag may depend on the prefix. [Fourth-label density transfer](../phase55/w1-log-remainder-astra.md#2-three-fixed-points-and-a-fourth-digit)

**External input.** Marcovecchio's Theorem 1.1 gives \(\mu(\ln 2)<3.57455391<179/50\). [The Rhin–Viola method for log 2](https://www.impan.pl/shop/en/publication/transaction/download/product/82234)

**Paper proof using that input.** Every sufficiently late disjoint pair \(B_{3^{2k+1}}\cup B_{3^{2k+2}}\) has a certified lag-one separation of at least \(31/160\) with both endpoints in the pair. If \(\|(4-1)4^n x\|<1/5\) throughout a stretch \([a,b]\), the signed nearest-integer errors obey \(u_{n+1}=4u_n\), since \(|4u_n-u_{n+1}|<1\) and the difference is integral. Thus \(|3x-M/4^a|<4^{-b}/5\). The irrationality-measure bound with \(\beta=179/50\) forces \(b\le\beta a+O(1)\). The window pair has right-to-left index ratio tending to 9, even after dropping the last start. The diameters of the literal displacement tubes tend to zero, so they eventually lose less than \(1/160\) at a true separation of size \(1/5\). A repeated base-4 digit \(dd\) would put the phase within \(1/16\) of \(d/3\), giving displacement norm at most \(3/16\). Each such certificate therefore yields a switch and

\[
1-D_N(x;4)\ \ge\ \frac{31}{160N}
\left(\frac{\log N}{2\log3}-O(1)\right).
\]

This count concerns switches, and its guaranteed mass tends to zero.

**Open.** The prime-band anchors leave a real location problem on a large projected origin grid. Even after the two finite vetoes, a lower count of order \(q\) for the actual fourth labels or signed separations is missing. One further arithmetic target is a bound on the distribution of the restored \(V_i\) in the moving fourth-label cells for a sequence of complete \(B_q\). The finite replay measures that target directly.

## III. Signed hexadecimal tests for \(\pi\)

### Restoring the whole displacement

**External input.** The BBP, Euler and Bellard identities are Bailey's formulas (1)–(2) and Bellard's formula (1). [Bailey compendium](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf) · [Bellard](https://www.bellard.org/pi/pi_bin/pi_bin.html)

**Paper proof.** Use \(a_h=16^h-1\). For each \(n\), let \(H_n\) be the BBP partial sum through index \(n\) scaled by \(16^n\). Let \(J_n\) be the Euler partial sum through the even index \(2n\) on the same scale, and \(B_n\) the Bellard sum through \(k=\lfloor4n/10\rfloor\) with the factors \(2^{4n-10j}\) in all head terms. Put \(r=4n-10k\) and \(L=16^n a_h\). The positive decreasing BBP tail and negative ascending Euler tail imply

\[
0<\Delta H-L\pi<\min\{(8n+9)^{-2},16h(8n+9)^{-3}\},\qquad
0<L\pi-\Delta J<\frac{e_{2n+1}-e_{2n+2h+1}}4 ,
\]

where \(e_j=2/(4j+1)+1/(2j+1)+1/(4j+3)\). The BBP estimate follows by writing its coefficient as \(\sum_{(u,v)=(6,3),(4,4),(5,5)}u/((8j+1)(8j+1+v))\) and subtracting the two positive tails termwise. The Euler estimate follows by the alternating first-term bound on the difference. [Phase 55 signed proof](../phase55/w1-pi-discrepancy-astra.md#2-the-true-signed-displacement-in-two-bbp-expansions)

For Bellard write \(64\beta_j=\sum w/(aj+b)\) using the seven signed weights in Bellard's formula. Put \(Z_n=16^n\pi-B_n\); then

\[
Z_n=(-1)^{k+1}\frac{41\,2^r}{256\cdot1025(k+1)}+O\bigl(2^r(k+1)^{-2}\bigr).
\]

In fact \(\sum w/a=41/4\). Replace each \(1/(a(k+s)+b)\) by \(1/(a(k+1))\), bounding the absolute error termwise by \((a(s-1)+b)/(a^2(k+1)^2)\). The signed geometric sum in \(s\ge1\) is \(-1/1025\). This expansion identifies the leading signed error at lag 11. The new \(r\) is \(r+4\bmod10\) and the new index parity changes exactly for \(r\ge6\). Thus the leading \(1/(k+1)\) term in the difference of tails has a nonzero coefficient in each of the five residue classes. At lag 5 the two \(r\)'s and parities agree, and the index changes by two. The difference of their coefficients is bounded termwise by \(2\sum |w|/a\) divided by \(64(k+1)^2\), with \(\sum|w|/a=823/20\). Summing the geometric weights gives

\[
|\Delta B-L\pi|<\frac{823\,2^{r+1}}{1280\cdot1023(k+1)^2}\quad(h=5).
\]

For either lag the sum of the individual tail radii \(362\,2^r/(64\cdot1023(4k+5))\) at the two endpoints is also valid, by bounding the seven absolute weights and summing the geometric tail. Thus the signed formula comparisons already give a short interval for the full rational displacement. The remaining problem is its location relative to integers.

### A common unresolved cofactor at both lags

**Paper proof.** In each head lattice use the least common multiple of all reduced coefficient denominators up to its cut. For Bellard include the coefficient denominator before scaling, so the lattice also permits any cancelled dyadic factors. At fixed \(n\) let \(Q\) divide the three head lattices. Allow a common shift \(j/Q\) at \(n\), continued by \(16^s j/Q\) at \(n+s\). This keeps the head lattices, exact interformula differences, and all signed approximation errors for the correspondingly shifted target. In a head lattice with denominator \(E\), its numerator changes by a multiple of \(E/Q\). Thus it preserves the quotient congruence modulo \(E/Q\), including all prime blocks of \(E\) coprime to \(Q\). The actual initial head values fix the shift.

A single lag eliminates the label precisely when \(Q\mid a_h\). Otherwise the \(d=Q/\gcd(Q,a_h)\) possible phases are spaced \(1/d\) apart. The best guaranteed distance to an integer over all lifts of a phase \(v\) is exactly \(\|dv\|/d\). At \(h=5,11\), the orders of 16 modulo 11 and 23 respectively give the two known cancellations. The gcd of the two slopes is 15. For \(\gcd(Q,15)=1\), the pair of phases is injective in the label and still admits simultaneous small distances. If \(u\) is the real phase at \(n\), choose an integer \(m\) nearest to \(15Qu\) and then \(j\) with \(15j\equiv-m\pmod Q\). The translated phase is within \(1/(30Q)\) of a multiple of \(1/15\), and both native lag norms are at most \(a_h/(30Q)\). The argument also applies with vanishing signed perturbations by widening the final distance bound by the perturbation radius.

There are arbitrarily many distinct primes \(p\equiv1\pmod8\) coprime to \(15a_5a_{11}\). Indeed, an odd prime divisor of \(A^4+1\) for even \(A\) has the order of \(A\) equal to eight. Taking \(A\) divisible by any finite set excludes that set. For any such fixed \(p\), let \(p^v\le4n-10\) be its largest power at this cut. All three head lattices contain \(p^v\). In BBP the coefficient at \(j=(p^v-1)/8\) has its sole \(p^v\)-pole at \(8j+1\). In Euler use \(j=(p^v-1)/4\). In Bellard take \(j=\lfloor p^v/10\rfloor\) and the term from \(10j+s=p^v\), with \(s\in\{1,3,7,9\}\). The other \(10j+s'\) differ by less than \(p\). The two \(4j+b\) terms are below \(p^v\) and cannot cancel the leading \(p^v\)-pole. The weight at that pole is a \(p\)-unit, and \(10j\le4n\). None of these powers is eliminated at either lag.

Take the full common \(p\)-primary block for each of \(m\) such primes and multiply them. Then \(Q\gg_m n^m\). Thus the common-lift model with those blocks unresolved allows both true signed norms \(O_m(n^{-m})\) at the same row, for every fixed \(m\). This conclusion uses the head lattices and quotient data without a promise that every translated head preserves its *reduced* denominator. If only some blocks are left unresolved, the estimate applies with that smaller \(Q\). Restoring every full block recovers the unique numerator class, and the remaining estimate concerns the actual reconstructed distance rather than the projection.

### Signed controls and finite results

**Paper proof.** The sparse exponent-three control \(x_0=\sum_{k\ge k_0}16^{-3^k}\) has \(\mu(x_0)=3\) and \(D_N(x_0;16)\to1\) as in BA-253 and the Phase 55 exchange. For fixed \(\epsilon>0\), only \(O_\epsilon(\log N)\) starts have a spike within a fixed distance of either endpoint of a lag pair, uniformly in \(h\). All other pairs can be made arbitrarily close to zero by choosing that fixed distance large enough. This rules out positive signed-separation density from sparsity-compatible data. A common dyadic translation can make every finite set of native displacements arbitrarily small by approximating \(-\pi\). It leaves the odd-prime parts and all interformula differences fixed. This translation is chosen for the finite set of starts.

For the reflection \(x\mapsto-x-2/9\), write \(z=16^na_h x\bmod1\) and \(\tau=16^na_h/9\bmod1\). At both requested lags \(\tau=1/3\) for all \(n\). Reflection sends \(z+\tau\) and \(9z\) to their negatives modulo one, so those two unsigned companion records are identical. The native signed value changes to \(-z-2\tau\). The rational pair \(0,-2/9\) has discrepancies \(1,1/3\) at prefix lengths divisible by three, since the latter orbit has three equally spaced phases. An additive companion with a signed branch recovers \(z\) by subtracting \(\tau\). [Phase 55 companion proof and sparse exponent-three example](../phase55/w2-ex-pi-bbp-exchange-astra.md#2-what-the-two-companions-tell-us-at-the-same-row)

**Finite certificate.** The 192-shift prefix uses exact CRT on every fully restored BBP, Euler and Bellard displacement and an independent Machin bracket. The circle norm threshold is \(1/8\). At lag 5 the head/tube hit counts in that order are \(132,132,132,132\) among 187 starts. At lag 11 they are \(128,129,126,128\) among 181 starts. The certified counts with separate positive and negative centered signs are \((61,71)\) and \((62,66)\) on the native tubes, and \((79,69)\) and \((74,62)\) on reflection. Residual CRT blocks outside the explicitly split primes reach 1,588, 2,147 and 1,057 bits across the three series. The certified lower means of the native norms are \(2310/10000\) and \(2243/10000\) after division by 192. Lag 5 gives \(D_{192}(\pi;16)\le769/1000\). A single dyadic translation makes all 368 native displacements smaller than \(2^{-24}\) in this replay. The sparse exponent-three replay on those rows has zero signed hits at \(1/8\) and signs \((5,6)\) at \(1/32\).

**Open.** The short whole-head tubes and the complete CRT specify every tested signed separation. They leave the positive-density estimate at unbounded \(N\) open. The absolute estimate needed is a bound away from zero, in positive prefix mean, on the restored native phases at one of the designated lags or on a lag selected within each prefix. The rapidly growing shared cofactor is an obstruction to deriving such a bound from the projected common head lattice alone.

## IV. Cross-radix return and growing thin rectangles

**Paper proof.** Set \(G_N=1-D_N\) for the first \(N\) binary shifts. On the circle \(G_N(x)\) is the infimum over arcs of their length plus the fraction of missed points, using complements to turn absolute excess into positive excess. If an arc has length \(\ell<1/c\), multiplication by the positive integer \(c\) maps it to an arc of length \(c\ell\) containing the images of its sampled points. If \(\ell\ge1/c\), the bound \(G_N(cx)\le c(\ell+\text{missed fraction})\) is automatic. Taking the infimum gives \(G_N(cx)\le cG_N(x)\) at the same \(N\). Consequently

\[
(\exists\,0\le j\le J:\ D_N(3^jx;2)\le1-\delta)
\quad\Longrightarrow\quad D_N(x;2)\le1-\delta/3^J .
\]

The scale loss is attained at \(N=2\) by \(x=1/(4\cdot3^J)\), since the binary two-point gap is \(\min(1/2,\|x\|)\) and \(3^Jx=1/4\). For unbounded \(N\), a uniform positive \(\delta\) and fixed \(J\) give the corresponding subsequential native gap. If \(J\) grows, the displayed guarantee can tend to zero.

**Paper proof using a repository input.** Consider the actual mixed Stoneham product \(X=\alpha(2,3)\alpha(2,5)\). Take \(P=3^K,Q=5^L\) with \(3P/4<Q<P\) and \(K\not\equiv0\pmod4\). Such pairs exist at arbitrarily large scales by irrational rotation on any fixed class \(K\bmod4\), using unique factorization for \(\log3/\log5\). Use the rectangle with \(M=\lfloor\sqrt P\rfloor\) consecutive starts \(n\) from \(P+Q+\lfloor P/8\rfloor\) and \(M\) consecutive multipliers \(j\) from \(K\). For each \(n\), the shifted product head contains exactly the pairs with exponents at most \(P,Q\), and has quinary denominator \(Q\). Indeed the top-column sum modulo 5 is a partial sum of the repeating pattern \(4,2,1,3\), nonzero when \(4\nmid K\). The tail of the shifted \(X\) is at most \(2^{-(3P-n)}/8\), because the sum of the positive coefficient weights is \(1/8\) and all future exponents exceed \(3P\). Multiplication by \(3^j\) clears the ternary denominator and preserves the quinary unit. The largest scaled tail on the rectangle tends to zero exponentially in \(P\). For each \(j\), the \(M\) rational \(n\)-phases form a binary orbit modulo \(Q\). Since \(Q\le M^3\) eventually and \(Q\to\infty\), the repository's fixed-support orbit estimate gives equidistribution on arcs uniformly in the initial unit, by applying it to each nonzero Fourier mode and approximating arcs. Averaging across the rectangle preserves the estimate. The \(n\)-window has length \(o(P)\) and the \(j\)-interval starts at the unbounded value \(K\). This product also has a separate native all-prefix discrepancy bound. The mixed rectangle alone gives neither a bounded-menu row nor positive coverage of a native prefix. [Fixed-support estimate](../../NormalityChecker/SmoothOrbit.lean) · [Quinary column and native product bound](../phase13/independent-axes.md)

**Paper proof.** An explicit sparse control shows the quantifier failure even if the mixed rectangles tend to Haar measure. Take \(y=\sum_{k\ge2}2^{-3^k}\) and \(s=3^k\). Put \(H=\lfloor\log_2s\rfloor-4\), use \(n=s-g\) for \(\lfloor H/2\rfloor<g\le H\), and \(0\le j<2^H\). The unscaled phase on each row is \(2^{-g}\) plus a positive tail from exponents at least \(3s\). After multiplying by \(3^j\) the tail is bounded by \(2^{1-2s+2\cdot2^H}\). Modulo \(2^g\) the powers of 3 give precisely the classes \(1,3\bmod8\) for \(g\ge3\), of period \(2^{g-2}\). This follows from \(v_2(3^{2^a}-1)=a+2\) for \(a\ge1\), by squaring and induction. Every row takes an integer number of complete periods and its discrepancy is at most \(6/2^g\), by repeating the two-point pattern in the equal cells of width \(8/2^g\). Averaging over \(n\) preserves convergence to Haar on the growing rectangle. The native phases in the same \(n\)-window tend uniformly to zero. On all native prefixes \(D_N(y;2)\to1\), since the number of nonzero bits in the first \(N+O(1)\) places is \(O(\log N)\). For each fixed \(J\) all rows \(3^j y\), \(0\le j\le J\), share that concentration. Thus mixed-orbit density can coexist with maximal native discrepancy and with failure of every fixed menu.

**Finite certificate.** The verifier checks the return for all \(x=v/m\), \(0\le v<m\le23\), lengths \(2\le N\le12\), and multipliers \(3^j\) for \(0\le j\le4\), totaling 15,180 comparisons. It checks the sharp examples through \(J=8\). The product rectangles use \((K,L)=(3,2),(6,4),(9,6)\) with side lengths 5, 27 and 140. Their mixed rational discrepancy ceilings in thousandths are 200, 56 and 8. The corresponding native rational window ceilings are 525, 162 and 71. All three scaled real tail bounds are \(<1/Q\). The sparse rectangles use \(s=243,2187,19683\), with exact complete period checks for every represented row.

## Replay receipt

**Finite certificate.** Base receipt \(\mathtt{12f22054afed354b832fb07b5944111a8ea523c9}\), verified math commit \(\mathtt{6feb54b15bc84bd15a0b4faca36d0ae255abe6eb}\). The standalone verifier uses integer and Fraction arithmetic. Its AST audit rejects inexact literals and constructors, true division, unchecked exponentiation and assertions, with nine negative controls. The script uses no network or project inputs. The replay commands are below, using \(\mathtt{python3}\) on Hail. [Standalone verifier](../../scripts/phase56_w1_log_pi_sol.py)

~~~sh
python -I -B scripts/phase56_w1_log_pi_sol.py
python -I -B -O scripts/phase56_w1_log_pi_sol.py
~~~

Windows CPython 3.13.13 and Hail Linux x86_64 CPython 3.14.4 each ran both modes. All four processes exited zero with empty stderr and byte-identical ASCII stdout with LF line endings. Source bytes matched before and after the runs.

- Verifier SHA-256 (28,126 bytes) is 2ac4f92e03439162f9515cd7e7dd65a617380a6327aaa258bdae46cfabc73e75.
- Complete stdout SHA-256 (4,084 bytes) is 0536b78b01c9eddf5c20a3640500c40ff899c468c65ef9ccb8b7a7e86efde4ca.
- Each stderr SHA-256 (0 bytes) is e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.

The paper arguments received author self-review of the geometric integer subtraction, composite modulus, original numerator normalizations, common-shift model and same-prefix quantifiers. Cross-model review is not independent human peer review.
