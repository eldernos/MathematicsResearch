# Phase 53 W1-L1 · The three-node logarithm numerator on the Taylor–Stoneham windows

1. **(a) Quantified target.** For infinitely many levels \(m\), find a prime \(q<p<4q/3\) (with \(q=3^m\)) and a shift \(n\in J_m\cap I_p\) where the actual two-digit Stoneham and remainder words have sum in \(\{0,1,2,3\}\) modulo 16. Each such shift forces a base-4 zero of \(\ln 2\) at position \(n+1\) or \(n+2\).
2. **(b) Closest existing theorem.** Phase 52 proves a collision saving for a proportion tending to one of the prime twists on long common blocks and computes protected shifts for the designated twist. [Phase 52 same-shift theorem and models](../phase52/w2-ex-log-same-shifts-astra.md#almost-all-prime-twists-pass-the-digit-test)
3. **(c) First missing implication.** The prescribed fresh-prime residue and denominator support leave the location of the anchored numerator modulo its full denominator undetermined. The missing bound is on that location at the actual common times, for the designated twist.
4. **(d) Proposed arithmetic input.** Use the exact reduced numerator of the three-node prefix, its signed real error and the scale-matched grouped dyadic prefix. The latter cancels the entire Taylor \(p\)-pole, while the three-node prefix yields a compensator with the opposite pole and deep 3-adic denominator.
5. **(e) Strongest counterexample.** A single translated real on each of arbitrarily late two-prime bands matches the words of either Phase 52 avoider. Its heads retain the exact actual Taylor and logarithmic tails, all numerical differences between those heads, the first regular digits at the band primes, and the complete reduced denominator of each of several approximants. Only a specified band of non-3 numerator residues is released.
6. **(f) Smallest useful success.** Prove a common-shift rational restriction on an unbounded set, exhibit a protected shift by exact replay, and specify which numerator data a surviving avoiding model must change. The paper result below gives the rational restriction and the countermodel. The exact replay supplies finite protected shifts. The infinite target remains **Open**.

## 1. The three-node head

**Paper proof.** Write \(x=\ln 2\), \(q=3^m\) for \(m\ge1\), and \(\ell_N(z)=\sum_{j=1}^{N}(-1)^{j-1}z^j/j\). The product \((8/9)^{-1}(25/27)^{-2}(10/9)^4=2\) gives \(L_q=-\ell_q(-1/9)-2\ell_q(-2/27)+4\ell_q(1/9)\). Its term of order \(j\) is

\[
\frac{C_j}{j3^{3j}},\qquad C_j=(1-4(-1)^j)3^j+2^{j+1}.
\]

Each \(C_j\) is a unit at both 2 and 3. At 3, the unique deepest term is \(j=q\), since earlier indices have smaller \(3j\) and \(v_3(j)\le m\). At 2 the unique term of maximal depth has index \(2^{\lfloor\log_2 q\rfloor}\). Write \(S_m=\sum_{i=1}^m(3^i2^{3^i})^{-1}\). Its deepest 3-denominator is \(3^m\). Thus

\[
v_3(L_q)=v_3(L_q-S_m)=-3q-m,\qquad
v_2(L_q)=-\lfloor\log_2q\rfloor.
\]

Put \(Z_q=3^{3q+m}L_q\). For \(0<h<q\) the normalized term at \(j=q-h\) has valuation \(3h+m-v_3(h)\), because \(v_3(q-h)=v_3(h)\). At \(h=1\) this is \(m+3\), and at \(h\ge2\) it is at least \(m+6\). The endpoint is \(2^{q+1}+5\cdot3^q\), with \(q\ge m+6\) for \(m\ge2\). In \(\mathbb Z_{(3)}\) this gives

\[
Z_q\equiv 2^{q+1}+3^{m+3}\frac{C_{q-1}}{q-1}\pmod{3^{m+6}},
\qquad v_3(Z_q-2^{q+1})=m+3 \quad (m\ge2).
\]

In particular \(Z_q\equiv 2^{q+1}\pmod{3^{m+3}}\) holds for all \(m\ge2\). Cubing a number \(a\equiv-1\bmod3\) increases \(v_3(a+1)\) by one, since \(a^2-a+1=3(1-3b+3b^2)\) for \(a=-1+3b\). Hence \(v_3(2^{q+1}+2)=m+1\), and \(v_3(Z_q+2)=m+1\). At \(m=1\), \(Z_3-2^4\equiv54\bmod81\), so the restriction on the congruence matters.

### Signed error and the sharp uniform constant

**Paper proof.** Let \(d=q+1\), \(r=1/9\), and \(g(t)=(3-5rt)/(1-r^2t^2)\). Summing the even and odd terms from order \(d\) and integrating \(1/j=\int_0^1t^{j-1}\,dt\) gives

\[
9^d(L_q-x)=\int_0^1 t^{d-1}
\left(g(t)-\frac{2(2/3)^d}{1-(2/27)t}\right)\,dt .
\]

Here \(g(1)=99/40\) and \(13/27\le -g'(t)\le5/9\) for \(0\le t\le1\). For the lower derivative bound use \(5r-6r^2t+5r^3t^2\ge5r-6r^2\) and \((1-r^2t^2)^2\le1\). The upper bound follows from \(6r^2t-15r^3t^2+5r^5t^4\ge0\). Since \(d\ge4\), the integrand in parentheses is positive. Defining \(K_d=d\,9^d(L_q-x)\), we obtain

\[
\frac{99}{40}+\frac{13}{27(d+1)}-\frac{54}{25}(2/3)^d
\ \le K_d\le\
\frac{99}{40}+\frac{5}{9(d+1)}-2(2/3)^d.
\]

On \(J_m=[(q+1)/2,(3q-5)/2]\) the largest shifted error is at the upper endpoint. Dividing that error by \((8/9)^q/(q+1)\) gives \(K_{q+1}/288\). The upper bounds for \(d=4,10\), and \(d\ge82\) (using \(99/40+5/(9\cdot83)\) in the last range) are strictly below the lower bound at \(d=28\). Therefore the sharp uniform constant is \(K_{28}/288\), attained at \(q=27,n=38\). It lies strictly between \(11/1280\) and \(1/115\), and \(K_{q+1}/288\to11/1280\). The proposed \(7/8\) bound holds with substantial slack. A convenient uniform unshifted error bound for replay is \(E_L(q)=32/(115(q+1)9^q)\).

## 2. Comparison at the same shifts

**Paper proof.** Use \(k=2n\) and keep the same \(q,p,k\) for all the heads. For atanh write \(A_c=2\sum_{1\le j\le c,\ j\ \mathrm{odd}}1/(j3^j)\). The odd cutoff \(c=q\) matches the maximum index of \(L_q\). The cutoff \(c=2q-1\) instead matches its exponential precision. Both are exact prefixes of \(\log(1+1/3)-\log(1-1/3)\). For the grouped prefix let \(G_q=-2\ell_{\lfloor3q/2\rfloor}(-1/4)+\ell_q(1/8)\), from \((3/4)^{-2}(9/8)=2\). Its native precision parameter is \(3q\). For the Phase 41 twelve-node prefix \(T_t\) take \(t=\lceil3q/120\rceil\), with cutoffs \(h_i t\). This matches the grouped precision budget up to an overshoot of at most 119 bits. The exact schedules and coefficients are in the linked proof and verifier. [Grouped dyadic control and twelve-node schedule](../phase41/w1-log-frontiers-rays-astra.md#g1g3-two-explicit-identities) · [Phase 42 common-shift comparison](../phase42/w1-rep-search-sol.md#a4a5-certified-frontier-points)

- **Three-node.** The error is negative and of order \(2^k9^{-q}/q\) after shifting. Clearing 2 costs exactly \(\lfloor\log_2q\rfloor\) binary shifts, so it is already complete throughout \(J_m\). The off-radix factor \(3^{3q+m}\) survives, as do all sufficiently large primes in any fixed proportional subband of \((0,q]\), other than 3. In particular for \(q/2<\ell\le q,\ \ell>3\), the residue \([\ell L_q]_\ell\) is \(19/27\bmod\ell\), so only \(\ell=19\) can cancel in that band.
- **Atanh.** The shifted error is positive and lies between \(2^{k+1}/((c+2)3^{c+2})\) and \(2^k\cdot9/(4(c+2)3^{c+2})\). At the right endpoint of \(J_m\), \(A_q\)'s shifted error grows like \((8/3)^q/q\). With \(c=2q-1\) it decays like \((8/9)^q/q\). Both denominators are odd. The exact 3-depths are \(q+m\) and \(2q-1\). For the latter endpoint compare \(j=2q-h\) with \(j=2q-1\), using \(h-1>v_3(h)\) for \(3\le h<q\) and \(q-1>m\) for \(h\ge q\). All sufficiently large primes in fixed proportional subbands up to \(c\) survive, away from 3. The residue of \(\ell A_c\) is \(A_{\lfloor c/\ell\rfloor}\bmod\ell\) for odd \(\ell\ne3,\ \ell^2>c\).
- **Grouped dyadic.** The shifted error is positive and of order \(2^{k-3q}/q\). The first node has positive tail with leading term \(2(1/4)^{\lfloor3q/2\rfloor+1}/(\lfloor3q/2\rfloor+1)\), which exceeds the entire alternating second tail in absolute value. Its binary cost is at most \(3q+\lfloor\log_2\lfloor3q/2\rfloor\rfloor\) shifts. Use the reduced numerator for the exact cost. For both active nodes each weighted prefix is positive. Above the shorter cutoff the negative node with weight \(-2\) has a positive prefix by itself. Thus all sufficiently large primes in fixed proportional subbands up to \(\lfloor3q/2\rfloor\) survive.
- **Twelve nodes.** The shifted error is eventually positive, of order \(2^{k-120t}/t\), by the nonzero positive leading constant of the three tied tails. The binary cost is at most \(192t+O(\log t)\) and attains that slope along powers of 2 in the native parameter \(t\). The cutoff restriction \(t=\lceil3q/120\rceil\) uses only specified native indices. The exact Phase 41 band function vanishes on \((12,24]\), is \(18573/32768\) on \((11,12]\), and is positive on \((0,11]\). This removes sufficiently large primes between \(12t\) and \(24t\) and preserves sufficiently large primes in any fixed proportional subband up to \(12t\). The three-node and atanh prefixes pay no linear binary clearing delay, while the dyadic constructions have far smaller odd denominator growth in this comparison. [Phase 41 signed tails, band proof and binary endpoint](../phase41/w1-log-frontiers-rays-astra.md#g1g3-two-explicit-identities)

The band rule for integer weights is \([\ell R]_\ell=\sum_i a_i\ell_{\lfloor h_i/\ell\rfloor}(z_i)\bmod\ell\), where \(h_i\) here is the actual integer cutoff. It holds for good odd primes \(\ell\) with \(\ell^2>\max h_i\), by isolating \(j=\ell i\) and using Fermat. For \(L\), every real \(L_j\) is positive since pairing an odd term with the next even term gives a positive sum and a terminal odd term is positive. Each fixed proportional band yields finitely many rational values and each nonzero numerator has finitely many prime divisors. With the prime number theorem as **External input**, the logarithms of the non-\(\{2,3\}\) denominator parts are \(q+o(q)\), \(q+o(q)\), \(2q+o(q)\), \(3q/2+o(q)\), and \(12t+o(t)\) for \(L_q,A_q,A_{2q-1},G_q,T_t\), respectively. For small primes use the index lcm and then send the proportional lower cutoff to zero. For the first three rows the previously displayed 3-depth is additional. For the dyadic rows the index lcm bounds the 3-depth by \(O(\log q)\). [Prime number theorem in Chebyshev form](https://dlmf.nist.gov/25.16.E3)

### The actual numerator and boundary margin

**Paper proof.** Let \(D_b=\operatorname{lcm}(1,\ldots,b)\) and \(M_L=3^{3q}D_q\). The actual numerator before reduction is

\[
N_L=\sum_{j\le q}(D_q/j)3^{3(q-j)}C_j .
\]

For \(A_c\), one can use \(M_A=3^c D_c\) and \(N_A=\sum_{j\le c,\ j\ {\rm odd}}2(D_c/j)3^{c-j}\). For a dyadic row with nodes \(u_i/2^{d_i}\), weights \(a_i\), cutoffs \(h_i\), put \(b=\max h_i\), \(K=\max d_i h_i\), \(M=2^K D_b\) and

\[
N=\sum_i\sum_{j\le h_i} a_i(-1)^{j-1}u_i^j(D_b/j)2^{K-d_i j}.
\]

For each row reduce \((N,M)\) by their gcd to \((a,d_R)\). The exact shifted phase is \([2^k a]_{d_R}/d_R\), including all surviving primes. Its residual 2-depth is \(\max(0,v_2(d_R)-k)\). If \(E_R\) is an unshifted error bound, the symmetric two-digit boundary margin is

\[
\operatorname{dist}(2^k R,\tfrac1{16}\mathbb Z)-2^k E_R.
\]

A positive margin certifies agreement of the next two base-4 digits with \(x\). A signed error interval also permits the sharper one-sided test by enclosing the floor. The denominator gives a worst-case distance bound of \(1/(16\operatorname{den}(2^kR))\) when the phase is off the boundary. Even the 3-power alone can make this bound much smaller than the actual shifted error for \(L_q\) and both atanh cutoffs. It gives no protected-zero count. In contrast the core head's denominator \(q\) gives a uniform two-digit margin because the Stoneham tail is \(<1/(48q)\) on \(J_m\). The finite replay evaluates the full margin on every sampled common shift.

## 3. Actual common-shift arithmetic

**Paper proof.** With \(I_p=[(p+1)/2,p-1]\), set \(H_k=\sum_{j\le k}2^{k-j}/j\), \(t_k=2^kx-H_k\), and \(a_n=[2^{k-p}]_p\). On \(J_m\cap I_p\), \(p<k<2p\). Consequently \([pH_k]_p=a_n\) and \(0<t_k<1/(k+1)\). Here and below a rational residue uses the denominator inverse. All primes in \(L_q\)'s denominator are \(\le q\), so \([p 2^k L_q]_p=0\). Combining the signed error and both local valuations gives the following simultaneous restriction on the actual heads:

\[
B_n=2^kL_q-H_k,\qquad
0<B_n<\frac{1}{k+1}+2^k E_L(q),\qquad
[p B_n]_p=-a_n,\qquad v_3(B_n)=-3q-m .
\]

The last identity uses \(v_3(H_k)\ge-m\), since \(k<3q\). This applies on unbounded levels, with full \(I_p\) for large \(m\) and \(q<p<4q/3\) by the prime number theorem. The sign, full denominator and numerator of \(B_n\) concern a rational difference at actual shifts.

The other heads give a second exact contrast at the prime \(p\). The equal-cap \(A_q\) has no pole. The precision-matched \(A_{2q-1}\) has \([p A_{2q-1}]_p=2/3\), by the single odd index \(j=p\), so \([p(2^k A_{2q-1}-H_k)]_p=a_n/3\). In \(G_q\) the only \(p\)-term comes from the first node and gives \([p G_q]_p=1/2\). Since \(2^{-p}\equiv1/2\bmod p\), the entire \(p\)-pole cancels in \(2^kG_q-H_k\). The twelve-node \(T_t\) has no \(p\)-pole once \(p>12t,\ p^2>24t\), as on the late windows. Its small \(q=9\) sample can meet the surviving band. None of these residue computations alone evaluates a real phase modulo 1.

The 3-adic coordinates have exact dependence. Write \(U=q S_m\) and \(Z=Z_q\), both 3-adic units. At a fixed \(m\),

\[
4^nZ=(Z/U)\,4^nU\quad\text{in }\mathbb Z_{(3)} .
\]

Modulo each \(3^b\) this is a single unit multiple of the Stoneham coordinate at every time, including along the prime band. At the real phase level the core is \(c_n/q+\epsilon_n\), with \(c_n=[q4^nS_m]_q\) and \(0<\epsilon_n<1/(48q)\). Its word is \(\lfloor16c_n/q\rfloor\). For the remainder the exact real phase is \(\{2^k(L_q-S_m)-2^k(L_q-x)-\epsilon_n\}\) and both errors have negative sign in this expression. [Phase 52 clock, tail, collision and carry formulas](../phase52/w2-ex-log-same-shifts-astra.md#1-simultaneous-identities)

## 4. A common-translation obstruction with the full denominators

**Paper proof.** On every sufficiently late level, by the prime number theorem choose primes \(q<p<21q/20\) and \(p<r<21p/20\). The entire \(I_p\) and \(I_r\) are in \(J_m\). Set \(s=p-1,\ K=2r-2\) and \(P=\prod_{p\le b\le r,\ b\ {\rm prime}}b\). Take the approximant packet

\[
\mathcal F=\{L_q,L_{3q}, A_q,A_{2q-1},G_q\}.
\]

Let \(M\) be the product of primes \(\ell\in(q/10,q]\) which occur to depth exactly one in every packet denominator. For all large \(q\) every prime in this band qualifies, by the band rule and positivity in §2. The contribution from \(L_{3q}\) uses \(3q\) as cutoff and the same positivity. Thus \(\ln M=(9/10)q+o(q)\), and \(M\mid D_s\). For any real \(y\) use a single rational offset \(\Delta=Pj/M\) and set

\[
y^\sharp=x+\Delta,\qquad H'_k=H_k+2^k\Delta,\qquad R'=R+\Delta\quad(R\in\mathcal F).
\]

This preserves all exact unwrapped tail values and all pairwise rational head differences, including \(2^kL_q-H_k\) and the adjacent-cutoff variation \(2^k(L_{3q}-L_q)\). The modified Taylor head retains its recurrence and its \(D_k\) lattice on \(s\le k\le K\). For a band prime \(b\in[p,r]\) fresh at \(k\), \(v_b(2^k\Delta)\ge1\) and \(v_b(D_k)=1\), so \(D_k H'_k\equiv D_k H_k\bmod b^2\). The actual core \(S\) remains the same. Since \(3\nmid M\), the first \(3q+m\) ternary digits of the normalized \(Z_q\) also agree in the 3-adic sense.

Each \(\ell\mid M\) forbids at most \(|\mathcal F|\) classes of \(j\bmod\ell\) to keep all those denominators exactly. Indeed the pole of each head is simple and the pole of the translation can cancel it in at most one class. Outside \(M\) the offset is integral at every prime, so the reduced denominator exponents agree there. At an \(\ell\)-pole of depth \(e\) outside \(M\), even the full principal part \([\ell^e R]_{\ell^e}\) agrees. The same applies to the fresh-prime part of the wide atanh and grouped dyadic heads, with the first regular digit preserved there by \(P\).

Because \(2^sP\) is invertible modulo \(M\), the initial shifted phase of the offset is \(c/M\bmod1\), where \(j=[c(2^sP)^{-1}]_M\). The forbidden classes translate one-for-one to \(c\). In any \(V\) consecutive integers at most

\[
|\mathcal F|\left(V\sum_{\ell\mid M}\frac1\ell+\omega(M)\right)
\]

are forbidden. Here \(\omega(M)\) counts the distinct prime factors, and the reciprocal sum is \(o(1)\) since \(\omega(M)=O(q/\ln q)\) and \(\ell>q/10\). We can also discard \(c\equiv0\bmod M\) to require a nonzero translation. For \(V=2|\mathcal F|\omega(M)+2<M\), this discards at most one additional integer and still leaves an allowed class at late levels. Start at \(\lfloor M2^s(y-x)\rfloor\) and take the first allowed \(c\). For every \(s\le k\le K\), the circular distance between the shifted \(y^\sharp\) and \(y\) is at most \(2^{K-s}V/M=o(1)\). Indeed \(K-s<(231/200)q\) and \((231/200)\ln 2<9/10\). This uses the phase modulo 1 at the first shift. The same unwrapped translation is carried through every subsequent shift.

Use \(y=2/5\), or the irrational \(y\) with pair \(21\) at square-numbered base-4 pair positions and \(12\) elsewhere. The square pairs have unbounded gaps and occur infinitely often, which excludes eventual periodicity even when a digit period is odd, by doubling such a period. In either case the tail after any two digits lies in \([1/3,2/3]\), so every shifted phase is at least \(1/48\) from a two-digit boundary. For large \(q\), \(y^\sharp\) has exactly the same total words on both full blocks. Set the model remainder to \(y^\sharp-S\). With a carry of 0 or 1, the allowed sums of the core and remainder words modulo 16 are \(\{5,6,8,9\}\) for the rational target and \(\{4,5,6,8,9,10\}\) for the irrational target. Neither admits a protected shift. This also gives \(Q\ge1/4\) and \(Q\ge1/6\), respectively, on any nonempty subinterval, by the same support and Cauchy–Schwarz argument as Phase 52. [Phase 52 band proxies](../phase52/w2-ex-log-same-shifts-astra.md#3-which-countermodels-survive)

One may include \(T_t\) on a common interval of linear length by taking the packet with \(T_t\) added, using primes \(\ell\in(q/20,q/4]\), and stopping at \(\min(K,s+2\lfloor q/10\rfloor)\). Here \(q/4<11t\), so the twelve-node band's positivity gives \(\ln M=q/5+o(q)\). The same estimate works since \((1/5)\ln2<1/5\), and the interval contains a linearly long initial part of \(I_p\). Both versions are **Paper proof** with the prime number theorem as **External input**. This is a block-dependent \(y^\sharp\), and works with the exact model tails by translation. The fixed \(y\)'s supply the words.

**Scope.** The literal \(L_q\) with its actual error, or the anchored Taylor \(H_k\) with its actual tail, pins the phase. Even an unshifted error bound tending to zero rules out either fixed avoider as an approximated real with those literal heads on arbitrarily late levels, since both are at most \(2/3<\ln 2\). The construction tests the information remaining when those anchors are released, even when all rational head differences and all reduced denominators are specified. The translation changes numerator residues at the primes in \(M\) where \(j\not\equiv0\bmod\ell\), including some residues fixed by the exact Fermat-band law for \(L_q\). Prescribing those residues as well, together with the other prime-power residues of the reduced numerator, gives its full class by CRT. In this construction that would force \(j=0\) and eliminate the translated phase.

**Conditional (reformulation).** Equivalently to locating the anchored phase, a sufficient anchored condition is

\[
\{2^kL_q\}\in[1/16+2^kE_L(q),1/4)
\]

at one common shift per level on infinitely many levels. The signed tail then forces the total word into \(\{1,2,3\}\), so either carry gives a protected shift. This is a reformulation of anchored phase location rather than a reduction; that distributional location, and the infinite zero problem OB-12, remain **Open**. The support, exact head differences and band lifts alone cannot supply it.

## 5. Shared-engine catalogue and replay on Hail

**Finite certificate.** In `~/phase38-full-gate` on Hail, checkout `e885d655c45d31c4917d8de5321843e909064471`, CPython 3.14.4, the following were run against the owner catalogue.

~~~sh
python3 -B scripts/arithmetic_research_engine.py catalog --local
python3 -B scripts/arithmetic_research_engine.py query --local --target-constant BC-09 --min-margin 1 --sort=-margin --limit 10
python3 -B scripts/arithmetic_research_engine.py card 2b81e9e1ddea046dab5dc61c557bbd38f61a098b8ee815f23f2415a44e07e571 --local --format markdown
python3 -B scripts/arithmetic_research_engine.py card 0006725d52cd --local --format markdown
~~~

Five schema-2 databases were available, all with zero incomplete and unreadable rows in this snapshot. Counts were 14,931 for `ln2-grind.sqlite`, 43,264 for `log-multi.sqlite`, 800 for `mixed-clocks.sqlite`, 24 for `smoke.sqlite` and 2,046 for `theta-order3.sqlite`. The top ten positive-margin BC-09 results had catalogue margins 88, 39, 27, 27, 23, 20, 19, 17, 15 and 15. The first was Legendre, and the three-node card was the highest-margin rational-log row. The six rows with margins 23 and below were screened as query leads. An input-shape scan of all 34,190 BC-09 rational-log rows through the engine's read-only source reader found one symmetric atanh row, six CC-01 rows, and precisely one twelve-node row. It found these controls even where the catalogue margin filter or theorem-family labels excluded them. The catalogue margins are those cards' finite metrics at their recorded parameters. The common-window boundary margins in §2 are a different quantity.

Each below was inspected, exported with `export ID --local --output "$scratch/ID.json"` and independently replayed with `verify "$scratch/ID.json"` via `python3 -B scripts/arithmetic_research_engine.py`. The scratch files and directories under `/tmp` were removed. All eight share this source and replay provenance:

- Source revision `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`, `dirty_scripts=false`.
- Recorded checker SHA-256 `a83fc68f288ec3c44918269649a9623f5503f95102d765c0973a44b14071ef2d`.
- Replay checker SHA-256 `32dc53f435aef3f0723dc4c69f9edc0c20a11bd3b1fc9d3510939a64e03194c5`.
- Compatibility `true`, replay status `verified`. The checker package under `scripts/arithmetic_engine/` changed substantially between `9a22456f` and `e885d655`, which accounts for the differing recorded and replay checker hashes; the engine's compatibility gate (not hash equality) accepts the earlier certificates. The cards initially displayed `unverified` because the catalogue held no recorded replay flag. These fresh receipts were read-only.

The digit-distribution theorem for the complete logarithm is missing from every rational-log card. The individual scope and additional missing hypotheses are as follows.

- `2b81e9e1ddea046dab5dc61c557bbd38f61a098b8ee815f23f2415a44e07e571`. Three-node identity and finite prefix at \(N=16\), binary shift 16, margin 39. The card lists noncancelling leading real remainder, matching reduced binary depth lower bound and local rates at off-radix node primes as additional missing hypotheses. §1 supplies those specific deductions for \(q=3^m\).
- `0006725d52cd363921ae9b1493bab0995ec11c1a07750cd7f20d356b64c41537`. Four-node mixed identity with nodes \((-3/4,-2/3,-1/4,1/3)\) and weights \((4,-9/2,-13/2,-2)\), \(N=16\), shift 16, margin \(-30\). Additional missing hypothesis is local rates at off-radix node primes. At cutoff \(q\) the unique slowest node gives error of order \((3/4)^q/q\), so its shifted error grows near the end of \(J_m\).
- `113394e0a41d5acb408aa4deedf05a9a41c86a8db6cd64dc6d3a736670aef294`. Mixed three-node identity from \((-1/6,-1/9,-2/27)\) with weights \((-4,-1,2)\), \(N=16\), shift 16, margin 27. Additional missing hypothesis is local rates at off-radix node primes. Its unique slowest node at \(-1/6\) gives shifted error of order \((4/3)^q/q\) at the upper endpoint with cutoff \(q\).
- `1f3ab6de3374e8e6b6645fb58df41cf178bea458a9ba4e661c8778c81bbcc12a`. Mixed three-node identity from \((-1/6,-1/9,1/9)\) with weights \((-2,-1,2)\), \(N=16\), shift 16, margin 27. Additional missing hypothesis is local rates at off-radix node primes. The \(-1/6\) node has the same unmatched precision slope as in the preceding card.
- `b3a1591f97aec1b077bce095330f5a632e1c2ff5a13287a9f448b7efb1431851`. Symmetric atanh identity, \(N=16\), shift 16, margin 13. Additional missing hypotheses are noncancelling leading real remainder, matching reduced binary depth lower bound and local rates at off-radix node primes. §2 gives the explicit odd-prefix error and valuations.
- `34499405134d4ed1e6010a17fc703cf9205d261c68198e46065b8440081d9b19`. CC-01 grouped dyadic identity and finite \(N=12\), shift 12, margin 0, with slopes \(1/2,1/3\). The distributional theorem is its only listed missing hypothesis.
- `c957c2f526dc632744d1bea79a423d6ee245ab5facbb67ba0a2c9d034cee3565`. Twelve-node identity at native step 1 and shift 120, catalogue margin \(-73\), matching the negative of its residual binary depth at that step. The distributional theorem is its only listed missing hypothesis. Its paper band cancellation is used in §2.
- `ab002c1ff828ab8dde82308836ee186616c604c14383e77578f032f492837c7e`. Legendre window at \(n=18\), margin 88, verified local separation of 28 distinct binary words of width 61 following the clearing shift 3. Its missing hypothesis is global digit distribution for the target. It is a local digit-window certificate and supplies no Taylor cutoff schedule for §2.

The rational-log replays returned `exact_identity_verified`, including the finite parameters and bounds. The Legendre replay returned `exact_finite_arithmetic_result`. No card carried a normality order. [Catalogue skill and replay scope](../../.agents/skills/arithmetic-research-engine/SKILL.md) · [Legendre window proof](../phase43/w1-intrinsic-transfer-sol.md#41-linear-legendre-approximants-for-ln-2-ln-3-and-ln-10)

## 6. Standalone exact replay

**Finite certificate.** The verifier uses only the standard library, exact integers and fractions. Its source audit rejects true division, infix powers, floating and complex literals, unsafe imports or names, and assertions. The verifier checks the rational identities and reduced numerators with independent cleared sums, evaluates the prime-band congruences on the sampled ranges, independently brackets \(x\) and \(S\), and tests the actual numerator distance to word boundaries. It constructs both avoiding proxies and checks head relations, exact denominator retention, prime lifts and zero protected shifts. [Standalone verifier](../../scripts/phase53_l1_log2_engine_sol.py)

The \(m=1\) level checks the three-node arithmetic and has no sampled overlap. The six tested \((q,p)\) windows are \((9,11),(27,29),(81,83),(243,251),(729,733),(2187,2731)\), with 1,916 total common shifts. The protected counts are \(2,2,12,29,92,383\). At \(q=9,p=11,n=6\), the core and remainder words are 8 and 9. Their sum is 1 modulo 16 and the actual word is 2, or \(02_4\), giving a base-4 zero at position 7. The largest sample reproduces the Phase 52 first protected shift \(n=1366\) with word \(10_4\). Both proxies retain five approximant denominators and avoid all 131 shifts in the union for \((q,p,r)=(243,251,257)\). Both also retain the twelve-node denominator and avoid all 72 checked shifts of the shorter interval for \((729,733,739)\).

The symmetric boundary test succeeds at all 1,916 shifts for \(L_q,A_{2q-1},G_q,T_t\) and at 681 shifts for \(A_q\). At \((q,p)=(2187,2731)\), the following diagnostics use the same last shift \(k=5460\). Error bits are \(\lfloor-\log_2|2^k(x-R)|\rfloor\), computed with integer comparisons. The minimum margin is over the full common window.

~~~text
head          error bits   residual v2   v3     other primes   odd bits
L_q                 1485             0   6568            325      13533
A_q                -1981             0   2194            324       6592
A_(2q-1)            1485             0   4373            595      13231
G_q                 1112          1103      7            459       4682
T_t                 1147          5101      5            116        935
~~~

The four precision-matched rows each have minimum margin at least \(50550/2^{32}\) there. The equal-cap atanh row has negative minimum margin. The diagnostics elsewhere in the replay give the minimum margin rounded down in units of \(2^{-32}\), or report that it is below \(-1\).

~~~sh
python -I -B scripts/phase53_l1_log2_engine_sol.py
python -I -B -O scripts/phase53_l1_log2_engine_sol.py
~~~

Replay base revision `fb72071421ae0f843a0f461b8b4a63b7a3ffc7c8`, with the verifier supplied as an untracked file. Windows 11 AMD64, Ryzen 7 6800H, CPython 3.13.13. The two modes ran concurrently in 51.30 and 51.21 seconds and both exited 0 with empty stderr and byte-identical 4,085-byte ASCII stdout with 41 CRLF line endings. The script hash was unchanged across both runs.

- Script SHA-256 `6b9c9b09b2a9934bcdf4c7b7be000f58332a08d119c8f160f91258edcaf60b15`
- Stdout SHA-256 (Windows CRLF, 4,085 bytes) `0a5b5183be87da1e1045909bef1da2509d12a652865280a1ad82ef2f40156cca` (Linux/Hail LF replay produces 4,044 bytes with its corresponding LF digest recorded in `notes/phase53/verification.md`).

The infinite deductions are paper arguments. The replay establishes the finite checks in its stated domains. This work received self-review. Self-review and cross-model review are not independent human peer review.
