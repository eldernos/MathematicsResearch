# Signed hexadecimal heads of π and exceptional arrivals for Euler’s number

Phase 60, Wave I, Track E. Phase 59 receipt <code>28da3c13618aadf70d8c002d9a2c02e8aaaef29e</code>, verified mathematics <code>3d2f23779f8f7aca95a7f16a57007949ee0d33fb</code>. Logarithms are natural unless a base is indicated.

**Paper proof.** The signed increment of a rounded BBP head determines which of two discrepancy questions its count addresses. Positive upper density of **nonzero** increments is equivalent to \(D^-(\pi;2)<1\). Positive upper density of exceptions to the **best constant increment on the prefix** is equivalent to \(D^-(\pi;16)<1\). On a rounding crossing the two independent evaluations have signed increments \(+8\) and \(-8\) on the next row. This gives an exact signed count correction and protects at least half the active rows, up to one endpoint. Section 3 gives a limitation on improving Track A3's rate even with *all* its fixed-prime-support inequalities.

**Paper proof.** On the greedy chains for \(e\), take \(0<\delta\le1/8\). Add every column label in \([8\cdot8^j/7,7\cdot8^j/4]\) to the earlier narrow dyadic windows. The added annuli have lower natural density \(17/224\). The upper share of jumps with a covered arrival and two exceptional endpoints is still at most \(1/3\). With only the incoming or only the outgoing exception required it is at most \(1/2\). With either endpoint allowed it is at most \(2/3\) from the \(r=1\) spacing step alone (and sharpens to asymptotic \(1/2\) under the full \(r\in\{1,2\}\) spacing lemma proved in §5; finite length-\(L\) masks attain at most \(\lfloor L/2\rfloor+1\)). These bounds even hold with flags read from signed rational enclosures computed from the actual Euler columns. The denominator is the number of **all jumps**.

## 1. Same-row signed comparison

**External input.** Write \(c_j=4/(8j+1)-2/(8j+4)-1/(8j+5)-1/(8j+6)\), \(H_n=\sum_{j=0}^n16^{n-j}c_j\) and \(\tau_n=16^n\pi-H_n\). The BBP identity and the Phase 59 elementary tail estimate give \(0<\tau_n<\beta_n=1/[64(n+1)^2]\). In that estimate one bounds \(c_j<15/(64j^2)\) for \(j\ge1\) and sums the geometric weights. [Bailey, equation (1)](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf) · [Phase 59 coefficient and tail bounds](../phase59/w1-e-direct-pie-astra.md#5-the-rounded-bbp-numerator-and-the-sparse-π-control)

Round by \([x]=\lfloor x+1/2\rfloor\). On the **same** row put \(r_n=[H_n]\), \(m_n=[16^n\pi]\), \(\chi_n=m_n-r_n\). For the second integer use \(16\arctan(1/5)-4\arctan(1/239)=\pi\), with the negative coefficient reversing the two enclosure endpoints. The tangent addition rule proves the identity and the alternating remainder bounds give one fixed prefix enclosure. For the first integer, let \(E_n\) be the odd lcm of the denominators of the **reduced whole coefficients** through \(n\). With \(A_n=E_nH_n\) and \(a_n\) its centered representative modulo \(E_n\), the tested BBP residue is \(E_n^{-1}(E_nc_n-a_n)\bmod16\). Indeed \(r_n=(A_n-a_n)/E_n\), and \(E_nH_{n-1}\) is an integer for \(n\ge1\).

Write \(d_n=r_n-16r_{n-1}\), \(g_n=m_n-16m_{n-1}\) for \(n\ge1\). Both lie in \([-8,8]\). For \(d_n\), use \(16(H_{n-1}-r_{n-1})-(H_n-r_n)+c_n\), whose magnitude is strictly below 9. The true centered errors give the analogous bound for \(g_n\). Thus \(d_n\ne0\) is exactly the nonzero BBP residue test. A residue of 8 needs the unwrapped increment to distinguish its two possible signs.

**Paper proof.** The crossing \(\chi_n=1\) occurs precisely when \(16^n\pi=k+1/2+u\) with \(0\le u<\tau_n\), for some integer \(k\). All other \(\chi_n\) vanish. At a crossing \(r_n=k,\ m_n=k+1\). The next true phase is \(16k+8+16u\), where \(16u<1/4\). Subtracting \(\tau_{n+1}\) leaves its rounding unchanged. Consequently

\[
 \chi_n=1\quad\Longrightarrow\quad
 \chi_{n+1}=0,\qquad d_{n+1}=8,\qquad g_{n+1}=-8.
\]

More generally \(\chi_{n+j}=0\) for \(j\ge1\) with \(16^j\beta_n\le1/2\). The true fractional part at that row is \(16^ju<1/2\). Hence crossings on \([M,2M]\) are \(O(M/\log(2M))\). For a contiguous interval \(I=[a,b]\subset\mathbb N_{\ge1}\), the signed surplus is **exactly**

\[
 \sum_{n=a}^b(d_n-g_n)
   =15\sum_{n=a}^b\chi_n+16(\chi_{a-1}-\chi_b).                 \tag{1}
\]

This follows termwise from \(d_n-g_n=16\chi_{n-1}-\chi_n\). No lower bound on the number of crossings of literal π follows from the identity.

For any set \(R\) of residues containing 8, call \(n\) a common witness when \(m_n=r_n\) and their residue belongs to \(R\). Let \(U_R\) count these witnesses in \(I\). Let \(V_R\) count the rows on which **either** residue belongs to \(R\). Every counted row outside the common set is a crossing, and its successor is a distinct common witness, except possibly beyond \(b\). Thus

\[
 U_R\le V_R\le 2U_R+1.                                         \tag{2}
\]

The endpoint is unnecessary when \(b\) is not a crossing. The factor two for this union bound is sharp even for \(R=\{1,\ldots,15\}\) on translated two-row examples. Put a rational translated head just below \(k+1/2\) and the translated true phase just above it, and choose \(k=0\bmod16\). The first row has residues 0 and 1, the next has two copies of 8. This is a local sharpness example for the comparison, not a claim about a specific literal crossing. For \(R=\{2,\ldots,15\}\) the same count removes the entire eventual support \(\{0,1\}\) of both sparse controls. Divergence, or positive density, of this stronger literal count is open here.

## 2. Which radix does the statistic detect?

Use extreme interval discrepancy on shifts \(0,\ldots,N-1\), equivalently \(1-D_N=\inf_I (|I|+\#\mathrm{outside}(I)/N)\) over circular arcs. Put \(D^-=\liminf_N D_N\). All head counts below use rows \(1,\ldots,N\).

**Paper proof, binary.** If \(C_N=\#\{n:d_n\ne0\}\), Phase 59 gives

\[
 C_N\le\sum_{n=1}^N|d_n|\le8C_N,\qquad
 15S_N-3/2<\sum_{n=1}^N|d_n|<17S_N+3/2,
 \quad S_N=\sum_{n=0}^{N-1}\|16^n\pi\|.
\]

On the \(4N\) binary shifts the consecutive displacements at starts \(4n\) are exactly \(\|16^n\pi\|\), including the last such start. A pair inside an arc has distance at most its length and each outside endpoint is charged at most twice at cost at most \(1/2\). Thus \(1-D_{4N}(\pi;2)\ge S_N/(4N)\). Conversely \(\|2^{4n+j}\pi\|\le2^j\|16^n\pi\|\) for \(0\le j<4\). If \(C_N/N\to0\), all but a vanishing proportion of binary phases lie in arbitrarily small arcs about zero, also on intermediate prefixes. Therefore

\[
 \limsup_{N\to\infty} C_N/N>0\quad\Longleftrightarrow\quad D^-(\pi;2)<1 .
\]

Equation (2) allows replacement by **common** nonzero Machin/BBP witnesses. The statement is existential along unbounded prefixes. [Phase 59 proof of the weight inequalities](../phase59/w1-e-direct-pie-astra.md#wave-ii-handoff)

**Paper proof, hexadecimal.** Define \(L_N=\min_{-7\le h\le7}\#\{1\le n\le N:d_n\ne h\}\), with integer \(h\). Then for every integer \(1\le k\le N\),

\[
 \min\!\left(\frac1{64},\frac{L_N-1}{2N}\right)
 \ \le\ 1-D_N(\pi;16)\
 \le\ 2\cdot16^{-k}+\frac{kL_N+k}{N}.                        \tag{3}
\]

For the lower bound consider an arc of length \(\ell<1/64\), midpoint \(v\), with \(M\) outside points. If there is no adjacent pair inside, \(2M+1\ge N\). Otherwise \(16x=x'\) on the circle for such a pair implies \(\|15v\|\le17\ell/2\). Every inside phase lies within \(16\ell/15\) of the *same* fixed point \(h/15\bmod1\), \(h\in[-7,7]\). These centers have distance at least \(1/30\) from the rounding boundary and \(16\ell/15+\beta_n<1/30\). Thus \(e_n=16^n\pi-r_n\) on every inside row is within \(16\ell/15\) of the real representative \(h/15\). For an inside-inside edge the integer \(16e_n-e_{n+1}=d_{n+1}\) is within \(17\cdot16\ell/15<1\) of \(h\). At most \(2M\) internal edges and the terminal edge can fail.

For the upper bound, choose a minimizing \(h\). If the next \(k\) increments all equal \(h\), then \(e_n-h/15=16^{-k}(e_{n+k}-h/15)\). The final factor has magnitude at most \(1/2+1/64+7/15<1\). At most \(k L_N+k\) starts fail this test or exceed the terminal horizon. The remaining phases lie in one arc of length \(2\cdot16^{-k}\). Taking \(N\to\infty\) and then \(k\to\infty\) proves

\[
 \limsup_{N\to\infty} L_N/N>0\quad\Longleftrightarrow\quad D^-(\pi;16)<1 .
\]

The minimizing symbol may depend on the prefix. Its test uses only residues modulo 16 because each \(h=-7,\ldots,7\) has a unique representative among the possible signed increments. The distinction between the two radix criteria already occurs for the irrational model \(1/15+y\), where \(y\) has a density-zero set of hexadecimal ones and all other digits zero. Its hexadecimal phases concentrate at \(1/15\), and its true signed increments equal 1 with density one. The preceding short-arc argument applies with zero tail. Its binary discrepancy has lower limit below one.

**Without Yu.** Fix a positive integer lag \(h\). Let \(P_h(N)\) count \(h<n\le N\) with \(d_n\ne d_{n-h}\). A quiet interval \(s<n\le t\), \(s\ge h\), copies a periodic signed word of period \(h\) after \(s\), seeded by the last \(h\) increments. Continue that word forever to obtain a rational \(\alpha\) with denominator dividing \(Q=(16^h-1)16^s\). Indeed its expansion starts at \(r_s/16^s\) and appends the geometric series of signed digits. Truncating at \(t\) gives the same \(r_t/16^t\) for both values. The periodic continuation has scaled tail at most \(8/15\), and the true remainder is at most \(1/2+\beta_t\). Hence

\[
    |\pi-\alpha| < 2\cdot16^{-t}.                               \tag{4}
\]

**Paper proof using External input.** With \(\nu=7.104\), the published Zeilberger–Zudilin bound gives \(t\le\nu s+O_h(1)\) in (4). For large reduced denominators use \(|\pi-\alpha|>Q^{-\nu}\). Finitely many small reduced denominators cannot approximate π arbitrarily closely. Consecutive mismatch rows therefore grow by at most that factor up to an additive constant. There are infinitely many by (4) and irrationality. Iterating gives \(P_h(N)\ge\log N/\log(7.104)-O_h(1)\). The Phase 59 zero-increment argument gives the same bound for \(C_N\), and (2) gives at least half this bound up to an additive constant for the common active witnesses. This uses the 2020 published estimate and neither smooth-denominator inputs nor their replay. [Zeilberger and Zudilin, final bound on p. 13](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimPDF/pimeas.pdf#page=13)

**Paper proof using External input (Track A3 and Yu).** The fixed prime support of \(Q\) in (4) gives \(t\le(1+\varepsilon)s+O_{h,\varepsilon}(1)\) for each fixed \(\varepsilon>0\). Thus consecutive signed mismatch indices have ratio tending to 1. Their prefix count divided by \(\log N\) tends to infinity (iterate the gap bound with any fixed ratio \(>1\)). Their count in \((N,cN]\) tends to infinity for each fixed \(c>1\) (fit arbitrarily many fixed smaller multiplicative subwindows). This holds for each fixed lag, or uniformly over a fixed finite roster of lags. Each mismatch has a nonzero endpoint. Counting mismatches gives more information than counting active rows alone, since a periodic nonzero sequence can have every row active. A3's active count on its own and (2) give the same orders on common active witnesses. Deleting the spike positions of **both** fixed controls still leaves these orders because their union has \(O(\log N)\) positions on prefixes and \(O_c(1)\) on proportional windows. These are guaranteed rowwise differences of the literal nonzero residue from the controls' zero, at rows of independent agreement. [Track A, §3](w1-a-allradix-logpi-sol.md) · [Yu v3, Theorems 1.1 and 1.2](https://hexagonmath.org/pdf/2612.00356v3#page=2) · [Pinned prime-support statement](https://github.com/YinkaiYu/pi-base-b-irrationality-exponent/blob/96ae451c6e9d88c68289832334c981ebd6b1bf74/lean/Main.lean#L23)

## 3. A sharp obstruction to a faster count from approximation exponents

**Paper proof.** Let \(G(N)\) be *any* positive nondecreasing function tending to infinity. There is a fixed transcendental \(y\) and a BA-269 common-origin splice with the literal coefficient lcm at every row and the literal single-slot prime principal parts, with the following properties.

1. For every fixed finite set \(S\) of primes and every \(\epsilon>0\), eventually \(|y-p/q|>q^{-1-\epsilon}\) for **all** \(S\)-smooth \(q\) and all integers \(p\). Its ordinary irrationality exponent is also exactly 2.
2. For its rounded hexadecimal head count \(C_y\), one has \(C_y(N)/\log N\to\infty\) and \(C_y(N)=o(G(N)\log N)\). For every fixed \(c>1\), the count on \((N,cN]\) tends to infinity and is \(o(G(N))\).
3. In both bases \(b=2,16\), \(D_N(y;b)\to1\), and

\[
 \frac{N(1-D_N(y;b))}{(\log N)^2}\longrightarrow\infty,\qquad
 \frac{N(1-D_N(y;b))}{(\log N)^2}=o(G(N)).
\]

The first condition includes the full approximation conclusion used by Track A for π. The third condition explains how its divergent normalized gain can coexist with discrepancy tending to one. The control changes coefficients only at packet entries, of which there are \(O(\log N)\) through \(N\), and uses an adjusted arctangent companion. The literal unadjusted Machin comparison fixes the origin.

**Construction.** On each integer shell of hexadecimal positions \([2^j,2^{j+1})\), \(j\ge4\), set

\[
 k_j=\max\{1,\min(j,\lfloor\sqrt{G(2^{\lfloor j/2\rfloor})}\rfloor)\}.
\]

Partition the shell into \(k_j\) consecutive cells of lengths differing by at most one. Choose one position uniformly in the middle half of each cell, independently across cells, put a 1 there, and set every other fractional digit to zero. Take integer part 3. Through shell \(j\) there are \(\sum_{i=4}^j k_i\) spikes. Since \(k_i\to\infty\), all resulting prefix counts divided by \(\log N\) diverge. On \((N,cN]\) only \(O_c(1)\) shells occur and their \(k_j\) are \(O_c(\sqrt{G(N)}+1)\) for all large \(N\). The same bound times \(O(\log N)\) applies on prefixes. The interval contains a subinterval of length \(\gg_c N\) inside one shell of size comparable to \(N\), hence contains a number of complete cells tending to infinity. These statements hold for every choice of digits.

**Smooth denominators.** Fix finite \(S\) and \(0<\epsilon<1\). For \(16^n\le q<16^{n+1}\), select all complete cells inside the positions \(n+1,\ldots,M=\lfloor(1+\epsilon/2)n\rfloor\). Their number \(t=t(n)\to\infty\) by the same interval argument, and even the middle half of each has at least \(\sqrt n\) choices eventually because \(k_j\le j\). Condition on every other cell. The possible \(y\)'s lie in an interval of length at most \(16^{-n}/15\), since only positions \(>n\) vary. Distinct selections differ by a nonzero integral multiple of \(16^{-M}\). Multiplying by \(16^M\) gives distinct finite digit words after subtracting the common translate. Each selection has conditional probability at most \(n^{-t/2}\).

For any one \(q\) in the shell only \(O(1)\) numerators can be within \(q^{-1-\epsilon}\) of this interval. For each such numerator the approximation interval has width \(2q^{-1-\epsilon}<16^{-M}\) eventually. Thus the bad probability is \(O(n^{-t/2})\) uniformly in the conditioned cells. There are \(O_S((n+1)^{|S|})\) smooth denominators in the shell, by bounding each prime exponent separately. The sum of the shell probabilities converges. The union bound on tails of this convergent series excludes infinitely many bad shells almost surely.

**Unrestricted denominators.** Use complete cells in \(2n+3,\ldots,\lfloor(2+\epsilon/2)n\rfloor\). The conditional range now has width at most \(16^{-(2n+2)}/15\). Two *distinct* rationals of denominators below \(16^{n+1}\) differ by at least \(16^{-(2n+2)}\), by their integer cross product. Enlarging the range by \(16^{-(2+\epsilon)n}\) at each end still admits at most one distinct rational eventually, over the entire denominator shell. Its enlarged approximation window of width \(2\cdot16^{-(2+\epsilon)n}\) admits at most one cell selection by the same terminal-grid argument. The summable probability bound applies again. Take the countable intersection over finite \(S\) and positive rational \(\epsilon<1\), which implies all positive real exponents by monotonicity. The product distribution has no atoms, so one can also exclude the countable algebraic numbers. Dirichlet approximation gives the opposite ordinary exponent bound 2. This proves item 1 without invoking Yu for the control.

**Passage to the heads.** For any resulting target, the Phase 58 packet construction gives modified coefficients with the required lcms and prime data and \(16^ny-H'_n\to0\). It uses the prime number theorem for the packet grids. Eventually \(\{16^ny\}\le1/15\), so \([H'_n]=\lfloor16^ny\rfloor\) and its residue is exactly its spike digit. This proves item 2. The same conclusion gives \(\log_2 N+O(1)\) for the original BA-269 target and \(\log_2\log_2 N+O(1)\) for the BA-275 target. Both fixed targets violate item 1, already along base-16 truncations. The new targets satisfy it. All three constructions may also start after a prescribed finite prefix, with a rational radix prefix and digit shift. The smooth inequalities and ordinary exponent survive a fixed rational affine change by clearing its fixed denominator and slightly decreasing \(\epsilon\). [Phase 58 splice and proof of its lcm and residue properties](../phase58/w1-d-euler-pi-astra.md#4-a-common-origin-counterexample-with-the-exact-bbp-lcm-at-every-row)

For the stated targets \(y\ne\pi\) by their initial hexadecimal digits. At row \(n\), the unadjusted signed error of the spliced head is \(16^n(\pi-y)+o(1)\). The literal signed error is in \((0,\beta_n)\). This separates both fixed controls on every sufficiently late row without Yu. More generally passing that shrinking **unwrapped** window on even an unbounded subsequence, while \(16^ny-H'_n=o(1)\), forces \(y=\pi\). Arbitrary accuracy with a separately adjusted companion on each packet does not give this inference. In the two original controls, the active count comparison away from their spikes in §2 additionally uses Yu/A3.

Finally the binary spike positions are four times the hexadecimal ones. In either base, take \(K=\lceil\log_b N\rceil\). A shift with no spike in its next \(K\) digits lies in \([0,b^{-K})\). At most \(K\) starts per spike through \(N+K\) can fail, and \(Nb^{-K}\le1\). This yields the upper estimate in item 3 because the number of relevant spikes is \(O((\sqrt{G(N)}+1)\log N)\), using the delayed argument of \(G\) in \(k_j\) also at \(N+K\). The bound \(k_j\le j\) independently gives \(O((\log N)^3/N)\) for \(1-D_N\), even for fast-growing \(G\). For the lower divergence apply Track A's elementary every-start packing to item 1 with \(q=(b-1)b^p\). No theorem about the designated value π enters the construction. In particular no *prescribed* faster multiplicative rate or positive density follows just from those approximation bounds and preserved denominator data.

**Sharpness with crossings on a single fixed origin.** Replace the target by \(y_8=3+8(y-3)\) and apply the splice to \(y_8\) itself. Its ordinary exponent and all its smooth-denominator bounds persist by the fixed affine change. The digit 8 occupies each selected position \(t\). The choice of middle halves makes consecutive gaps \(\gg t/\log(2t)\) because adjacent cells have lengths of at least this order, including across shell boundaries. Before a spike, \(\{16^{t-1}y_8\}=1/2+\eta_t\), with \(0<\eta_t=o(t^{-A})\) for every fixed \(A>0\). At every other sufficiently late row the fractional part is at most \(1/30\), by summing the tail with next digit zero.

The BA-269 entry approximation gives \(\tau'_n=16^ny_8-H'_n=\tau_n+O(\exp(-c n))\) for some \(c>0\), since the packet widths are proportional to their entries and (8) of the splice proof has a positive exponential margin. Moreover \(\tau_n\asymp(n+1)^{-2}\). The first positive difference \(4/(8j+1)-4/(8j+4)\) in \(c_j\) already gives the needed lower bound at \(j=n+1\). Consequently the BBP rounding is the floor of the true phase on every late row. The exact true rounding adds one just before each 8. In the notation of §1 applied at this common origin, each spike gives \(d_t=8\), \(g_{t-1}=1\), \(g_t=-8\). All other late increments vanish. The common active count is precisely the spike count and the union count is twice that, up to endpoint terms. **There are eventually zero rows on which both signed increments agree at a nonzero value.** This attains (2) asymptotically and (1) gives exactly 15 units per complete crossing pair. Thus the sign failure persists even under the full smooth-denominator input and ordinary exponent 2. Evaluating the fixed unadjusted Machin formula restores the distinction from literal π.

## 4. A signed flag for every Euler arrival

Fix \(b\ge2\), \(s=1/(b+1)\), \(a=b-1\), \(0<\delta\le1/8\), \(\alpha=1-\delta/2\). For a shift \(u\), set \(Q=ab^u\), \(T=b^{\alpha u}\), \(\gamma_u=bs\,b^{-(1-\delta)u}\), \(v_u=\|Qe\|\). The actual flag \(E(u)\) is \(v_u<\gamma_u\). Set \(t(u)=\min\{j\ge u:v_j\ge s\}\), \(X=\log N\), \(p_0=\lceil X^2\rceil\), \(K=\lfloor\log_b(sN/X^3)\rfloor-1\) and \(p_{i+1}=t(p_i)+K\). Stop at the first \(p_J\ge N-1\). All share statements use large horizons and count interior arrivals \(1\le i<J\) with denominator \(J\).

**External input.** Use Euler's ordinary continued fraction \([2;1,2,1,1,4,1,1,6,\ldots]\) with convergents \(h_k/q_k\) indexed from \(k=0\), \(q_0=1\). The oriented adjacent determinant is \(h_kq_{k+1}-h_{k+1}q_k=(-1)^{k+1}\). [Davis, *Rational approximations to e*, Lemma 6](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S1446788700021480)

**Paper proof.** Take the largest \(k\) with \(q_k\le T<q_{k+1}\). Form the closed interval \(I_u\) with endpoints \(Q h_{k+4}/q_{k+4}\) and \(Q h_{k+5}/q_{k+5}\), ordered by sign. Define \(F(u)\) by \(\operatorname{dist}(I_u,\mathbb Z)<\gamma_u\). For any trial integer \(m\) the endpoint differences from \(m\) are \(R_i/q_i\), where

\[
 R_i=Qh_i-mq_i,\qquad R_{i+1}=a_{i+1}R_i+R_{i-1},\qquad
 q_{i+1}R_i-q_iR_{i+1}=(-1)^{i+1}Q .
\]

There is no dependence on an incoming carry or an earlier exceptional start. Consecutive convergents bracket \(e\) and the absolute determinant is one. Put \(l=\lfloor(k+2)/3\rfloor\). Among the three partial quotients at \(k+2,k+3,k+4\) one is at least \(2l\), whence \(q_{k+5}\ge q_{k+4}\ge2l q_{k+1}>2lT\) for large \(u\). In particular

\[
 |I_u|=\frac{Q}{q_{k+4}q_{k+5}}
 \ \le\ \frac{a}{4bs\,l^2}\gamma_u,\qquad
 E(u)\ \Longrightarrow\ F(u)\
 \Longrightarrow\ v_u\le\gamma_u(1+O_b(l^{-2})).              \tag{5}
\]

This readout handles a pair of signed residuals on opposite sides of an integer or a rounding boundary by using the whole interval. A possible flag that fails the real strict flag has \(v_u/\gamma_u=1+O_b(l^{-2})\), hence \(t(u)=(2-\delta)u+O_b(1)\). For any \(F(u)\) the lower bound \(t(u)\ge(2-\delta)u-O_b(1)\) suffices below. Indeed the propagated magnitude \(b^{t(u)-u}v_u\) lies in \([s,bs)\), including the immediate hit. Before a hit, wrapping a magnitude larger than \(1/2\) cannot create another nonhit since \(1-bs=s\).

For completeness, the same ordinary columns yield the upper envelope. Choose the first denominator \(q_i\ge2Q\). The partial quotients grow at most linearly with index and \(q_{i-1}\) grows at least geometrically over pairs, so \(q_i=O(Q\log(2Q))\). For every \(m\), \(Qh_i-mq_i\ne0\) by coprimality and \(q_i>Q\). Thus \(|Qe-m|\ge(1-Q/q_{i+1})/q_i\ge1/(2q_i)\). Propagation gives \(t(u)\le2u+O_b(\log(2u))\). We use no smooth-denominator theorem for \(e\).

## 5. Counting marked jumps outside the dyadic tubes

**Paper proof.** Let \(D_0=D_1=1\), \(D_{m+1}=(4m+2)D_m+D_{m-1}\). The three denominators at indices \(3m-1,3m,3m+1\) are \((D_{m+1}-D_m)/2,(D_{m+1}+D_m)/2,D_{m+1}\) for \(m\ge1\), by grouping the three ordinary CF steps. Allow labels \(\lambda=m,m+1,m+2\) for each of the two original balancing columns \(k,k+1\), as in Phase 59. The four-column refinement in (5) evaluates the flag without changing the labeling scale. From \(4m+2<D_{m+1}/D_m\le4m+3\), summing logarithms and comparing \(\sum\log m\) with its integral gives, uniformly over all these labels,

\[
   A u=f(\lambda)+O(\log(2\lambda)),\qquad
   A=\alpha\log b,\qquad f(t)=t\log t+(\log4-1)t.               \tag{6}
\]

Indeed changing an index by \(O(1)\) and bracketing \(T\) between columns costs \(O(\log(2\lambda))\). The lower endpoint \(p_0\) gives \(\lambda\gg X^2/\log X\). For \(r=1,2\) the upper envelope gives \(p_{i+r}\le2^r p_i+O_b(X)\), since every \(p_i=O_b(N)\) including the first overshoot. If every one of these \(r\) departures passes \(F\), (5) gives \(p_{i+r}\ge(2-\delta)^r p_i-O_b(1)\). On this bounded range of shift ratios, (6) gives \(\lambda'/\lambda=(p_{i+r}/p_i)(1+o(1))\), uniformly.

Given fixed \(0\le\kappa<(\log2)/2\), declare an arrival *covered* when at least one balancing label belongs to the union

\[
 |\lambda-2^j|\le\kappa\,2^j/\log(2^j)\quad(j\ge1),
 \qquad\text{or}\qquad
 \frac87\,8^j\le\lambda\le\frac74\,8^j\quad(j\ge1).             \tag{7}
\]

The second family lies away from dyadic powers by a fixed relative distance. Its integer labels have lower density \(17/224\) and upper density \(136/343\). Just before its \(j\)th interval the cumulative length is \(17\cdot8^j/196+O(j)\). At its end it is \(34\cdot8^j/49+O(j)\). Dividing by the respective endpoints gives the extrema. These densities describe the set of labels on the integer line. No sampling distribution of Euler arrivals is assumed.

**Spacing lemma.** Two covered arrivals \(i,i+r\), \(r=1,2\), cannot have every intervening departure \(p_i,\ldots,p_{i+r-1}\) passing \(F\), for all sufficiently large horizons. To prove it when both labels use the first family, replace them in (6) by dyadic centers \(T_0,T_1\), at cost at most \((\kappa+o(1))T_j\) in \(f\), using \(f'(t)=\log(4t)\). If \(T_1\ge2^rT_0\), use monotonicity of \(f(t)-(\kappa+o(1))t\) with a constant uniform error allowance. The upper shift bound then gives

\[
 r\log2\le2\kappa+o(1)+O_b(X/T_0),
\]

by \(f(2^rt)-2^rf(t)=2^r r t\log2\). This is impossible. The remaining dyadic ratios are \(\le2^{r-1}\), in conflict with \((2-\delta)^r-o(1)>2^{r-1}\) for \(r=1,2\). This is the place where the second-order growth of the **actual** denominators is essential. [Phase 59 sharp dyadic width test](../phase59/w1-e-direct-pie-astra.md#2-the-scale-of-the-selected-euler-columns)

In the other cases the limiting label ratios lie in \(2^z[8/7,7/4]\), \(2^z[4/7,7/8]\), or \(8^z[32/49,49/32]\), with integer \(z\), according to the two families involved. The last interval allows independent choices of both labels in annuli. None meets \([(15/8)^r,2^r]\) for \(r=1,2\). In each mixed case the largest upper endpoints below 2 and 4 are \(7/4\) and \(7/2\). In particular \(7/2<225/64\) leaves a strict margin. For the last case the gap \((49/32,256/49)\) contains both test intervals. There is a fixed margin in each bounded ratio range, which absorbs the uniform \(o(1)\) terms. This proves the spacing lemma for the full union.

Count a covered arrival only once. For incoming-only marks require \(F(p_{i-1})\). Consecutive marks would force the intervening departure to pass \(F\). The same reasoning applies separately to outgoing-only marks defined by \(F(p_i)\). Both shares therefore have limsup at most \(1/2\). With both flags required, marks two apart force both intervening departures to pass \(F\), so the share is at most \(1/3\). For the union requiring *either* flag, three consecutive marks would force the middle mark's preceding or following departure to pass \(F\), contradicting the one-step lemma for one neighboring pair; its limsup is at most \(2/3\) from \(r=1\) alone (and under the full \(r\in\{1,2\}\) spacing lemma, the exact finite-length maximum is \(\lfloor L/2\rfloor+1\), tightening the asymptotic limsup to \(1/2\)). Replacing any required \(F\) by the corresponding actual \(E\) preserves each upper bound. Each argument discards at most a constant number of end indices.

The same proof permits a variable annulus \([2/\omega,\omega]8^j\) for every fixed \(\sqrt2<\omega<(2-\delta)^2/2\), with \(0<\delta<2-2^{3/4}\). The largest mixed-ratio upper endpoints below 2 and 4 are now \(\omega,2\omega\), strictly below \(2-\delta,(2-\delta)^2\). For two annuli the within-shell ratio is at most \(\omega^2/2<\omega\), and the next-shell ratio is at least \(16/\omega^2>4\). This includes the numerical choice \(\omega=7/4,\delta=1/8\). The logarithmic fraction covered by the annuli is \(\log(\omega^2/2)/\log8\). It approaches \(1/3\) along admissible choices with \(\delta\downarrow0\) and \(\omega\uparrow2\).

## Wave II Handoff

- **Track A, binary π.** Transfer A3's active count on \((M,cM]\) to Machin/BBP common witnesses with the exact factor two and one endpoint in (2). For a positive upper density, normalize by the full hexadecimal prefix \(N\), or by \(4N\) for the binary displacement sum. An unbounded count on proportional windows alone can have arbitrarily small density. Section 3 realizes this with every fixed smooth support at once, even when the ordinary irrationality exponent equals 2.
- **Track A, hexadecimal π.** Pass the 16-bin BBP row histogram, counting residue 8 as a mismatch to every candidate fixed increment. Use the minimum escape count \(L_N\) in (3). Under Yu each fixed periodic signed-word test in (4) has superlogarithmic prefix mismatch count. For either radix the quantity \(N(1-D_N)/(\log N)^2\) may diverge while \(D^-=1\). The finite discrepancy observations below use the entire corresponding prefixes.
- **Euler share route.** Test the signed intervals (5) also on arrivals with an ordinary predecessor. To use GF-510 it suffices, for example, to bound the limsup number of exceptional departures **outside** (7), divided by \(J\), by some \(\eta<1/2\). The outgoing bound then gives \(\theta\le1/2+\eta<1\). **Conditional.** Under this hypothesis the lower leading coefficient becomes \(1/\{\log b[(1-\theta)\log(2-\delta)+\theta\log2]\}\). An interval straddling the threshold already pays the ordinary log-jump rate by (5).
- **Euler signed-bonus route.** Keep the actual ternary maximal middle-run start \(n\), deficit \(d\), selected Padé index, sign in the rounded Padé cell, first hit, last certified shadow hit, and successor flag. For \(d\le\beta\log_3 n\), fixed \(0<\beta<1/2\), the Phase 57 proof yields at least \((1-\beta)\log_3 n-O(\log\log n)\) disjoint additional predecessor rows per eligible edge. The edge count must have a positive lower share to use its existing leading-gain formula. A second-order gain requires summing actual bonuses on the arc-dependent chains and widths used for the second-order bound. The upper shares in (7) give neither lower bound. [GF-510 signed bonus and packing proof](../phase57/w2-ex-euler-disc-sol.md#1-the-signed-shadow-and-its-exact-charge) · [GF-503 second-order optimization](../phase56/w2-ex-disc-euler-sol.md#2-the-second-order-optimization)

**Open.** Positive upper density of literal active π heads, positive upper density of the hexadecimal modal escapes, and a faster numerical rate for the literal count remain open in this track. For \(e\) the complementary exceptional share and a positive lower share of actual signed bonuses remain open. No improved unconditional leading or second-order discrepancy coefficient for \(e\) follows here. No benchmark status changes. The new arguments have author self-review. Cross-provider review is not independent human peer review.

## Finite certificate and provenance

The [standalone verifier](../../scripts/phase60_w1_e_direct_pie_astra.py) uses integer and rational arithmetic. Its embedded AST audit rejects floating and complex literals and constructors, true division (also augmented division), and removable assertions. Nine rejection fixtures check the audit. Finite measurements use the exact stated ranges.

- On the 512 literal rows, the native ± counts are 246 and 239, with 27 zero increments. There are 467 escapes from the most frequent candidate constant and zero true-rounding crossings. The mismatch counts at lags \(1,2,4,16\) are respectively \(487,483,481,462\), testing each lag only where both increments exist. The 128 translated fixtures give actual crossings (with all 128 attaining \(V_R=2U_R\) for the union bound, and 120 attaining factor two for Machin-only active rows on their designated two rows).
- On the same independent Machin enclosure, the extreme discrepancies satisfy \(55838\le10^6D_{512}(\pi;16)<55839\) and \(28641\le10^6D_{2048}(\pi;2)<28642\). The verifier separates all sorted phase intervals and uses \(1/N+\max_i(i/N-x_i)-\min_i(i/N-x_i)\) on sorted zero-indexed points. This formula follows by taking the range of the empirical distribution function minus the uniform distribution function, including the left and right limits at every point.
- On rows 24–107 each original splice passes 943 protected prime incidences and every prefix lcm through 107. The sparse counts are 2 and 0, respectively. All 84 unadjusted absolute tests reject each splice. The 8-spike variant has two crossings, two common active rows, four union-active rows, and zero equal nonzero signed increments on the internal edges. Its fixed finite spike prefix exercises the sharpness mechanism. For the probabilistic proof the separate finite lattice test enumerates all 48 choices in three cells, including nonempty rational hits and a full unrestricted denominator shell \(16\le q<256\). The probability-one conclusions come from the paper proof.
- For the Euler scale the verifier reconstructs 256 ordinary triples, checks the two-step curvature at exact rounded endpoints, and tests 456 mixed or annulus ratio intervals. Exhausting 8,192 six-arrival masks verifies the packing implication and attains each combinatorial cap. These masks do not assert sharpness on \(e\). On \(N=3^{40},\delta=1/8,\kappa=(\log2)/4\), the first 128 literal jumps run from 1932 to 5466. Of the 127 interior arrivals, 68 have a covered label and none of those 68 has an exceptional endpoint. A separate factorial enclosure agrees with the signed CF decisions. Of the auxiliary literal shifts 1–96, one is exceptional. Each of the six original BA-264 grafts is reconstructed from its Hensel root and its own CF cylinder. Both endpoint flags and both signed boxes pass on each graft at \(\delta=1/2,1/8\). On the literal Euler columns, all 12 corresponding boxes reject every incoming carry already at the first coordinate, and all 12 endpoints fail the \(\delta=1/8\) exception. [Guarded multi-start construction](../phase57/w2-ex-euler-disc-sol.md#3-a-guarded-control-with-a-genuine-middle-run-antecedent)

From the repository root run

~~~sh
python -I -B scripts/phase60_w1_e_direct_pie_astra.py
python -I -B -O scripts/phase60_w1_e_direct_pie_astra.py
~~~

The 2026-12-11 replay used Windows AMD64 CPython 3.13.13 and Hail Linux x86-64 CPython 3.14.4. Hail received the identical source bytes over SSH and executed an anonymous memory file. Each process exited 0. All four stdout streams were compared directly as bytes and all four stderr streams were empty. The source bytes matched before and after each pair of runs. Windows elapsed times were 10.121 s and 10.619 s. Hail elapsed times were 19.420 s and 19.704 s, in the command order above.

- Script, 23,027 bytes, SHA-256 <code>7b90f95a6662f6e35d31bbaf566493650b15c5973cf93cea5130bf6dfcd8d2f6</code>.
- Stdout, 1,153 bytes, SHA-256 <code>5d32027a553f26a4c1472f6edb98c594a9bc8e4311dfe8db6e2e41990a75cd17</code>.
- Stderr, zero bytes, SHA-256 <code>e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855</code>.
