# Phase 47 Wave 1 · Base-4 zero in ln 2

**Open.** Infinite occurrence of base-4 digit 0 in \(x=\ln 2\), equivalently of binary \(\texttt{00}\) at even zero-based starts, reduces to the rational-orbit test in §2. In OB-10, the logarithmic binary transition count (CC-05) is **Kernel-verified** (and infinite occurrence of each binary digit follows elementarily from irrationality), giving no phase-specific pair count. OB-11 and OB-12 record prescribed digit recurrence in bases 3 and 4 as **Open**. The arguments below are **Paper proof**, except where designated **Finite certificate**, **External input**, **Conditional** or **Open**. Cross-model review is not independent human peer review. [Occurrence benchmarks](../../docs/benchmarks/occurrence-benchmarks.toml) · [GF-403 and GF-404](../../docs/registry/GF.toml)

## 1. The exact gaps

**Paper proof.** Put \(T(u)=\{4u\}\), \(y_n=\{4^n x\}\), \(f_a(u)=(a+u)/4\), and let \(K\) be the compact set of values representable using only digits \(1,2,3\). Its hull is \([1/3,1]\). For a prefix \(w\in\{1,2,3\}^m\) with integer code \(v_w\), its hull is

$$
4^{-m}[v_w+1/3,\ v_w+1].
$$

The nested union of these hulls at depth \(m\) intersects to \(K\). Each hull contains a point of \(K\) and has diameter tending uniformly to zero. On \([0,1)\) the exact complement of \(K\) consists of the initial interval \([0,1/3)\) and the open gaps

$$
f_w((1/2,7/12)),\qquad f_w((3/4,5/6)),
\qquad w\in\{1,2,3\}^{*}.
$$

The empty prefix contributes the two interior gaps at level one. The six new level-two gaps are

$$
(3/8,19/48),\ (7/16,11/24),\
(5/8,31/48),\ (11/16,17/24),\
(7/8,43/48),\ (15/16,23/24).
$$

For example \(f_2([0,1/3))=[1/2,7/12)\). Its left endpoint belongs to \(K\) as \(0.1\overline{3}_4\), and its greedy expansion is \(0.200\ldots_4\). In \([0,1)\) the set whose **greedy** expansion never contains 0 is \(K\setminus\bigcup_{j\ge0}4^{-j}\mathbb Z\). Indeed, the excluded points have an eventually-3 allowed expansion and an eventually-0 greedy expansion. For irrational phases there is no endpoint ambiguity. In the following let

$$
G=[0,1/3)\ \cup\ [1/2,7/12)\ \cup\ [3/4,5/6).
$$

If the next \(m\) digits from \(y_n\) are nonzero, the geometric sum of \(m\) copies of digit 1 gives \(y_n\ge (1-4^{-m})/3\). The first three strict upper thresholds forcing a zero are \(1/4,5/16,21/64\). A single \(y_n<1/3\) forces a zero at a finite later place, since an all-nonzero infinite tail has value at least \(1/3\). A visit to either other component of \(G\) maps into \([0,1/3)\) under \(T\). Thus, for an irrational real, each of the following statements is equivalent to infinitely many zeros.

- For every \(N\) some \(n\ge N\) has \(y_n\notin K\).
- For every \(N\) some \(n\ge N\) has \(y_n\in G\).
- For every \(N\) some \(n\ge N\) has \(y_n<1/3\).
- For every \(N\) some \(n\ge N\) has \(1/16\le y_n<1/4\).

For the last equivalence, every run of zeros is finite by irrationality. At its last zero the next digit is nonzero, so \(1/16\le y_n<1/4\). In particular the third test needs only strict inequality, and its truth implies infinitely many visits with a fixed margin. If \(y_n<1/3\), any \(m\) with \(4^{-m}<1-3y_n\) suffices for the finite lookahead test. [Phase 46 Cantor criterion](../phase46/w1-a-digit-recurrence-sol.md#a3-restricted-digits-and-arithmetic-obstructions)

## 2. Taylor residues and the two-representation test

**Paper proof.** Let

$$
R_k=\sum_{j=1}^k\frac{2^{k-j}}{j},\qquad
S_k=\sum_{j=1}^k\frac{2^{k-j}}{j(j+1)},\qquad
t_k=2^kx-R_k,\qquad v_k=2^k(1-x)-S_k.
$$

Integrating the geometric series gives \(x=\sum_{j\ge1}2^{-j}/j\), and \(\sum_{j\ge1}2^{-j}/(j(j+1))=1-x\) by partial fractions. The positive scaled tails average \(1/(k+h)\) and \(1/((k+h)(k+h+1))\), respectively, with weights \(2^{-h}\), \(h\ge1\). Their strict lower bounds follow from strict convexity and \(\sum h2^{-h}=2\). Their strict upper bounds follow from the maximum at \(h=1\). Exact summation also gives

$$
\frac1{k+2}<t_k<\frac1{k+1},\qquad
\frac1{(k+2)(k+3)}<v_k<\frac1{(k+1)(k+2)},\qquad
t_k+v_k=\delta_k=\frac1{k+1}.
$$

The last identity follows from \(R_k+S_k=2^k-\delta_k\). Subtracting the complementary bound from \(\delta_k\) tightens the upper bound on \(t_k\) by \(1/((k+2)(k+3))\) and leaves the lower endpoint \(1/(k+2)\). On the binary orbit \(u_k=\{2^kx\}\), the positive wrap is \(c_k=[\{R_k\}+t_k\ge1]=[u_k<t_k]\). With \(q_k=\lfloor2\{R_k\}+\delta_k\rfloor\) the one-bit identity is

$$
q_k=\lfloor2u_k\rfloor+2c_k-c_{k+1}.
$$

This follows by differencing integer floors and using \(R_{k+1}=2R_k+\delta_k\). At the aligned radix-4 scale the corresponding exact identity is

$$
\lfloor4R_{2n}+2/(2n+1)+1/(2n+2)\rfloor-4\lfloor R_{2n}\rfloor
=\lfloor4y_n\rfloor+4c_{2n}-c_{2n+2}.
$$

These are conservation identities for the actual heads. The GF-419 mean and GF-420 packet resets do not supply the requisite aligned seam visits. At \(k=2p\) with prime \(p\ge7\), \(pR_{2p}\equiv 5/2\bmod p\) in the local ring, since the two contributing terms are \(j=p,2p\). This certifies the \(p\)-part of the denominator and gives no numerical inequality for the residue modulo one. [Phase 46 wrap and representation calculations](../phase46/w1-de-log-order-sol.md) · [Phase 46 Barriers 7–8](../phase46/w1-a-digit-recurrence-sol.md#a3-restricted-digits-and-arithmetic-obstructions)

**Exact residue criterion (Paper proof).** Put \(r_n=\{R_{2n}\}\). The following are each equivalent to infinite base-4 zero recurrence for \(x\).

1. For every \(N\) some \(n\ge N\) has \(1/32\le r_n<1/4\).
2. For every \(N\) some \(n\ge N\) has \(r_n\le1/4\).
3. \(\liminf_{n\to\infty}r_n<1/3\).

At each sufficiently late last zero of a run, \(y_n\in[1/16,1/4)\) and \(t_{2n}<1/32\). Then \(r_n=y_n-t_{2n}\in[1/32,1/4)\). Conversely, \(r_n\le1/4\) at \(n\ge6\) gives \(0<r_n+t_{2n}<1/3\), without a wrap. If the liminf is strictly below \(1/3\), infinitely many \(r_n\) are below \(1/3\) by a fixed margin, which eventually exceeds \(t_{2n}\). More sharply the liminf is at most \(1/4\) in the recurrent case and at least \(1/3\) under eventual avoidance, where \(r_n=y_n-t_{2n}\) for all sufficiently late \(n\). The recurrent liminf bound is sharp for this general argument. An irrational base-4 tail with zeros at the triangular numbers and 3 everywhere else has growing strings of 3 following each zero, so the phases at the zeros approach \(1/4\) from below.

The exact one-shift test is \(r_n\in G-t_{2n}\) modulo one. With just a strict error interval \((l,u)\), containment in a chosen lifted component \([a+j,b+j)\) of \(G+\mathbb Z\) holds exactly when

$$
a+j-l\le r_n\le b+j-u.
$$

This is sharp for containment over all errors in \((l,u)\). The two unreflected Taylor limits differ by \(1/((2n+1)(2n+2))\), so only that endpoint width remains to be decided after the shift by the lower admissible tail. Infinitely many strict visits \(r_n<1/3\) with no quantitative control need not suffice for this implication. For a model with the same tail sizes, concatenate blocks \(1^{k^2}2\) in base 4. At the start of each block \(y_n-1/3\le 4^{-k^2}\), whereas \(n=O(k^3)\). Subtracting any \(t_{2n}\) in the stated range puts the late residual phases below \(1/3\), although no base-4 digit is zero. The fixed rational numerator recurrence is absent in this model.

**Independent boxes (Paper proof).** For an integer \(a>1\), write \(L_M(a)=2\sum_{j=0}^{M-1}[(2j+1)a^{2j+1}]^{-1}\). Then

$$
h_M(a)<2\,\mathrm{atanh}(1/a)-L_M(a)
<\frac{h_M(a)}{1-a^{-2}},\qquad h_M(a)=\frac{2}{(2M+1)a^{2M+1}}.
$$

The bounds retain the first omitted atom and use the geometric upper bound on later ratios. The native odd ternary expansion is \(2\,\mathrm{atanh}(1/3)=\ln 2\). Addition at \(1/5,1/7\) has argument \(1/3\), and addition at \(1/7,1/17\) has argument \(1/5\). Thus the two faster-argument forms for \(x\) are \(2(\mathrm{atanh}(1/5)+\mathrm{atanh}(1/7))\) and \(2(2\,\mathrm{atanh}(1/7)+\mathrm{atanh}(1/17))\). The binary, complementary, odd ternary, split atanh and Legendre forms give rational enclosures whose widths tend to zero. In scaled coordinates a second box changes the admissible errors by intersecting the bounds. With unlimited accuracy each representation alone eventually decides any fixed finite set of starts by the GF-403 floor test, since the boundaries are rational and \(x\) is irrational. Comparing representations can resolve a finite boundary sooner. An infinite schedule still needs unbounded candidate shifts with a target residue, for example the test above. GF-404 then transports hits in disjoint finite windows into a divergent count.

**Two calibrated lower approximations (Paper proof).** At scale \(4^n\), two lower centers with scaled errors at most \(1/4\) each have floor equal to the true floor or one less. If their floors differ, the smaller one is one less, so \(y_n<1/4\). The Taylor center has this calibration for \(n\ge2\). The Legendre center at order \(n\) from §3 has error at that scale \(< (4/15)^n<1/(2n+2)\) for \(n\ge2\). Its center is therefore larger than Taylor's. A split of the two floors detects a positive Taylor wrap. As the Legendre order at a fixed \(n\) tends to infinity, a split becomes equivalent to such a wrap, by irrationality. The wrap condition \(y_n<t_{2n}\) is a shrinking sufficient target. Infinite recurrence need not give infinitely many such wraps.

For GF-87 itself, the binary Taylor frontier and sufficiently deep Legendre frontier have the same limit, can be taken monotone, and meet the binary half-place bound. Taylor at \(k\ge1\) has scaled error \(<1/(k+1)\), and the order-\(k\) Legendre frontier has scaled error \(<(2/15)^k\). Repeating the stage \(1\) centers at stage \(0\) meets calibration there. The missing premises are a lower frequency \(2/5\) of raw innovation 2 on one frontier and an upper frequency \(1/5\) of the raw triples \(020,021,100,101\) on the other. Neither follows from accuracy or a common limit. If supplied, GF-87 would give binary digit \(1\) frequency \(2/5\). Among the first \(N\) nonoverlapping pairs the \(6N/5+o(N)\) zeros would force at least \(N/5+o(N)\) occurrences of \(\texttt{00}\), since every other pair contributes at most one zero. The raw triple conclusion alone counts an unaligned word. [GF-87 proof and hypotheses](../phase30/convergence-dynamics.md)

## 3. Legendre denominators and guarded depth

**Paper proof.** For the positive-error Legendre approximants \(z_m=V_m/U_m\), let \(U_0=1,U_1=3,V_0=0,V_1=2\), with both columns obeying \((m+1)W_{m+1}=3(2m+1)W_m-mW_{m-1}\). With \(P_m\) the ordinary Legendre polynomial, \(U_m=P_m(3)\), and division of \(P_m(2t-1)\) by \(1+t\) gives the rational quotient integral defining \(V_m\). The shifted Rodrigues identity and \(m\) integrations by parts give

$$
U_m x-V_m=\int_0^1\frac{t^m(1-t)^m}{(1+t)^{m+1}}\,dt.
$$

The boundary terms vanish from the factor \(t^m(t-1)^m\). Since \(5t^2-4t+1>0\) on \([0,1]\), \(t(1-t)/(1+t)<1/5\) there. Also \(\int_0^1(1+t)^{-1}dt<1\). Thus \(0<x-z_m<E_m=1/(5^mU_m)\). The recurrence for \(U_m\) gives \(U_m/U_{m-1}\ge3\) by induction, and the column determinant \(V_m U_{m-1}-V_{m-1}U_m=2/m\) gives increasing \(z_m\). [Legendre derivation](../phase45/w1-de-order-classical-sol.md#41-approximation-schedules-and-their-scope)

In fact,

$$
U_m=\sum_{j=0}^m\binom mj^2 2^j,\qquad
V_m=2\sum_{j=1}^m\frac{U_{j-1}U_{m-j}}{j}.
$$

The first formula follows by evaluating the binomial form of \(P_m\) at 3. For the second, the generating function \(F(z)\) of \(U_m\) is \((1-6z+z^2)^{-1/2}\). If \(H(z)\) generates \(V_m\), the recurrence yields \((1-6z+z^2)H'=(3-z)H+2\), with \(H(0)=0\). Therefore \(H(z)=2F(z)\int_0^z F(w)\,dw\), giving the convolution. In particular \(U_m\) is odd. With \(m\ge1\), only \(j=2^{\lfloor\log_2 m\rfloor}\) attains the largest \(2\)-adic denominator power in the convolution. Its two \(U\) factors are odd. Hence

$$
\nu_2(U_m)=0,\qquad
\nu_2(V_m)=1-\lfloor\log_2 m\rfloor,\qquad
s_m=\nu_2(Q_m)=\max(0,\lfloor\log_2 m\rfloor-1),
$$

where \(Q_m\) is the positive reduced denominator of \(z_m\). The first shift with odd reduced denominator is \(a_m=\lceil s_m/2\rceil\), and the remaining denominator is \(q_m=Q_m/2^{s_m}\). At prime order \(m=p\ge5\) the \(j=p\) term also gives \(\nu_p(V_p)=-1\). Here \(U_p\equiv3\) and \(U_{p-1}\equiv1\bmod p\) follow from the binomial formula. Thus \(p\mid q_p\), with the numerical location of the orbit still to be proved.

After clearing, every gap endpoint lifted from \(G\) is on the \(1/12\) grid, and the positive distance from the scaled rational center to any strictly larger grid point is at least \(1/(12q_m)\). A center exactly on a lower endpoint is admissible by the positive-error sign. The uniform grid test is

$$
a_m\le n,\qquad 12q_m4^n<5^m U_m.
$$

In this window \(y_n\in G\) if and only if \(\{4^n z_m\}\in G\). The same proof uses \(4q_m\) for the next single digit, or \(4^L q_m\) for \(L\) digits. One may instead use the actual right-endpoint distance in each component, which can be much larger than the universal bound. The precision is \(P_m=\log_4(5^m U_m)\), and the upper depth of the displayed grid test is \(n<P_m-\log_4(12q_m)\). For growth, \(Q_m\le U_m\operatorname{lcm}(1,\ldots,m)\) from the convolution. The lcm divides \(\binom{m}{\lfloor m/2\rfloor}\operatorname{lcm}(1,\ldots,\lceil m/2\rceil)\), because any new prime power \(>\lceil m/2\rceil\) contributes one power of its prime to the binomial coefficient. Iteration gives \(\log \operatorname{lcm}(1,\ldots,m)\le m\log 4+O(\log m)\). Consequently a guaranteed upper depth for the grid test grows at least as \(m\log_4(5/4)-O(\log m)\), while \(a_m=O(\log m)\). For the uncancelled odd Legendre column,

$$
\frac{(3+2\sqrt{2})^m}{m+1}\le U_m\le(3+2\sqrt{2})^m.
$$

These are the sum-of-squares inequalities for the \(m+1\) numbers \(\binom mj 2^{j/2}\). They identify the precision slope while allowing cancellations in \(Q_m\).

**Where guard and return differ (Paper proof).** The schedule \(m=n\) already has scaled positive error tending to zero. Infinite recurrence is equivalent to infinitely many \(n\) with \(\{4^nz_n\}\in[1/32,1/4)\): last zeros give the necessary visits once the error is \(<1/32\), and the upper gap boundary \(1/3\) gives the sufficient guard once the error is \(<1/12\). The same statement holds for any positive lower approximation schedule with scaled errors tending to zero, including the positive ternary partial sums at order \(M=n\). This is an explicit fixed-target test on known rational residues.

**External input.** Marcovecchio proves \(\mu(x)<3.57455391<18/5\). It follows that for all sufficiently large \(n\), the schedule \(m=\lceil3n/2\rceil\) gives exact membership in \(G\) from the rational center alone. Indeed, a crossing would put \(x\) within \(E_m\) of some \(p/(12\cdot 4^n)\), but every such distance eventually exceeds \((12\cdot4^n)^{-18/5}\). The sum-of-squares bound gives \(5^m U_m>29^m/(m+1)\), and \(29^{15}>4^{36}\) gives \(E_m<(12\cdot4^n)^{-18/5}\) eventually. This argument applies to rational endpoints of any fixed depth. It settles guard transfer for that schedule. The return inequality is **Open**. [Marcovecchio, Theorem 1.1](https://www.impan.pl/shop/publication/transaction/download/product/82234)

The same exponent bound implies \(q_m\) grows at least exponentially in \(m\), by comparing \(Q_m^{-18/5}\) with \(E_m\) and removing \(2^{s_m}\). The generic distinct-residue argument from Barrier 8 needs more than \(3^L\lceil q_m/4^L\rceil\) distinct residues to reject all length-\(L\) allowed prefixes. The threshold is at least \(q_m^{\log_4 3}\) for every integer \(L\ge0\), by comparing \(4^L\) with \(q_m\) on either side. This exceeds the \(O(m)\) grid window even if every sampled residue is distinct. A successful use of a prime tag, multiplicative order, or the determinant must constrain the *location* of the actual residues.

**Conditional.** If the Krisman exponent-one preprint applies to \(\ln 8=3x\), then \(\|12\cdot4^n x\|=\|2^{2n+2}\ln 8\|\) is eventually greater than \(2^{-\epsilon(2n+2)}\) for every \(\epsilon>0\). With \(m=n\) the Legendre scaled error is exponentially smaller for a fixed sufficiently small \(\epsilon\), so that schedule also decides all first-level gap boundaries eventually. The preprint is an unverified input here. The Yu result referenced there concerns \(\pi\) and supplies no logarithm estimate in this argument. Even exponent one does not give gap returns. [Krisman preprint and cited Yu result](https://hexagonmath.org/2612.00426v1)

## 4. Countermodel and the scope of its constraints

**Paper proof.** Any finite collection of the actual strict rational certificates contains an open neighborhood of \(x\), including the finite digit cylinders. Choose \(J\) such that the entire base-4 depth-\(J\) cylinder of \(x\) lies in that neighborhood, and let \(B=\lfloor 4^Jx\rfloor\). An explicit avoiding model is \(y=(B+\xi)/4^J\), with \(\xi\) specified below in the base-4 Cantor set \(C\) on digits \(1,2\). Then for every \(n\ge J\), \(\{4^ny\}\in C\subset K\). The binary pairs in the tail are \(01,10\), so no constant run exceeds two binary digits there. In particular \(\|2^ky\|\ge1/8\) for \(k\ge2J\), which gives restricted dyadic exponent \(\mu_2(y)=1+\limsup_{k\to\infty}(-\log_2\|2^ky\|)/k=1\). The irrational tail also has infinitely many \(21\) base-4 adjacencies, since a \(1,2\) sequence with only finitely many \(21\) adjacencies is eventually constant. These give odd-shift \(\texttt{00}\) and show why alignment matters.

Here is a compact-set prescription for \(\xi\) with unrestricted irrationality exponent exactly 2. Give \(C\) the fair independent digit measure, under which each depth-\(h\) cylinder has mass \(2^{-h}\). For each \(k\ge1\) and \(j\ge 2k(4k+12)\), put \(d=\lfloor j/(2k)\rfloor\) and delete open intervals of radius \(4^{-(j+d)}\) about every rational with denominator \(2^j\le q<2^{j+1}\). Distinct rationals in this band are spaced by at least \(4^{-j-1}\). A depth-\((j+2)\) hull has length \(4^{-j-2}/3\); even after adding the deletion radius on each side it contains at most one center. Only centers whose deletion interval meets \(C\) matter; each such center lies in an enlarged depth-\((j+2)\) hull, so there are at most \(2^{j+2}\) relevant centers. A deletion interval meets at most one depth-\((j+d-2)\) hull, whose distance to the next such hull is at least \((2/3)4^{-(j+d-2)}\), so each relevant center removes measure at most \(2^{-(j+d-2)}\). Thus the measure deleted in the band is at most \(2^{4-d}\). The sum for one \(k\) is at most \(64k\,2^{-(4k+12)}\le 2^{-k-2}\).

Enumerate the real algebraic numbers as \(a_i\), \(i\ge1\), for example by successive integer polynomial height-plus-degree and then by root order, with repetitions allowed. Delete the open radius \(4^{-(i+4)}\) interval around \(a_i\). Each meets at most one depth-\((i+3)\) hull, so these deletions have total mass at most \(1/8\). Let \(\xi\) be the least point of the surviving compact set. The mass estimates make it nonempty. For every \(k\), all sufficiently large denominators have approximation error at least \(q^{-2-1/k}\), since \(q^{-2-1/k}\le 4^{-(j+d)}\) in the indicated band. Dirichlet's theorem gives exponent at least 2. Rational scaling and translation preserve this exponent because they change reduced denominators by bounded factors. The model is also transcendental by the algebraic deletions. In particular \(\mu(y)=2\) beats the inequality in Marcovecchio's bound. It gives \(\|D2^a y\|>(D2^a)^{-2}\) for all positive integers \(D\) and all sufficiently large \(a\) (uniformly in \(D\): for reduced denominator \(q_0\mid D2^a\) above the exponent-3 threshold, \(|y-p/q_0|>q_0^{-3}\) gives \(D2^a|y-p/q_0|>(D2^a)^{-2}\); for the finitely many smaller reduced denominators \(q_0\le Q_0\), the positive minimum distance from the irrational \(y\) beats \((D2^a)^{-2}\) once \(a\) is large). Hence it also beats the quantitative lower bound from GF-182, whose proof for the actual logarithm uses the prime number theorem as **External input**. [GF-182 proof](../phase36/w1-log2-analytic-sol.md#1-two-opposite-rational-approximants-at-one-prime)

For each \(k\) the model can realize the exact tail-size schedule with a rational head \(R'_k\). Choose the error \(t'_k=2^ky-R'_k\) in the intersection of \((1/(k+2),1/(k+1))\) and \(\delta_k-(v_{\rm lo},v_{\rm hi})\) from §2. This intersection is open and nonempty. Rational density gives \(R'_k\). Set \(S'_k=2^k-\delta_k-R'_k\), so both tails have their required size and sum, and their wraps are determined by the same endpoint tests. For any finite set of indices whose actual boxes were included when selecting \(J\), the original heads work as well. To preserve the exact widths and relative placement at each stage of any two overlapping rational enclosures, write their open intersection as \(I\), choose a rational \(h\in y-I\), and translate both by \(h\). This preserves each width, the intersection width, and the width of the sum interval. At any prescribed finite set of stages the translation may be zero. This realizes even simultaneous width and signed-tail information on an avoiding orbit.

The **full fixed arithmetic identities** uniquely determine \(x\). With the actual \(R_0=0\) and \(R_{k+1}=2R_k+1/(k+1)\) imposed for all \(k\), the requirement \(0<2^ky-R_k<1/(k+1)\) gives \(y=\lim 2^{-k}R_k=x\). Likewise, keeping the actual centers of even one full converging enclosure sequence forces \(y=x\). An avoiding model with all those identities would establish eventual avoidance for \(\ln 2\) itself. The constructed model proves insufficiency of tail sizes, exponent bounds, finite protected hits and simultaneous enclosure widths with free centers. The surviving obligation for the actual logarithm is to prove a location inequality for its *fixed* rational centers, such as the exact residue criterion in §2.

## 5. Finite replay

**Finite certificate.** The [exact Python replay](../../scripts/phase47_b_log2_base4_sol.py) uses integer arithmetic and rational fractions. The six global boxes use 544 Taylor terms, 544 complementary terms, 176 odd ternary terms, 128 terms per distinct split atanh component, and Legendre order 144. Each independently fixes the same first 513 binary digits. The replay checks the level-two gap list and two boundary memberships, scaled tail estimates, complementary tightening, the Legendre convolution for \(m\le64\), the single exponent comparison \(29^{15}>4^{36}\), and the following bounded counts (the §4 measure estimates, lcm growth bound, and asymptotic Marcovecchio transfer are Paper proof / External input, not replayed by the script).

- Among \(n=0,\ldots,255\), the aligned and odd-shift \(\texttt{00}\) counts are both 58. Their indicator values differ at 62 values of \(n\).
- The tail-blind test \(\lfloor4R_{2n+\epsilon}\rfloor\bmod4=0\) gives 59 hits at \(\epsilon=0\) and 58 at \(\epsilon=1\). In the even case it has three false positives and two false negatives. In the odd case it has three of each. The first false positive is at \(n=0\) on each phase, and the first false negatives are at \(n=2\) and \(n=7\), respectively.
- The aligned visits in the three components of \(G\) are \(78,21,20\). The coarse Taylor tail box alone guards every one of these visits. At depth three base-4 digits the same box leaves nine unresolved floors at \(n=0,1,2,3,4,8,9,12,19\). Intersecting with the odd ternary box resolves all nine, and the independent deeper Taylor data certify the same floors. The two-frontier floor splits occur at \(n=2,47\). The fixed Taylor residue interval \([1/32,1/4)\) detects 52 visits among \(6\le n\le255\).
- Over Legendre orders \(1\le m\le64\) and the strict uniform grid window, the three components have \(259,53,135\) guarded \((m,n)\) pairs. Examples in component order are \((64,33),(64,7),(64,32)\). The maximum grid shift is 34. Repeated pairs with the same shift give one digit location.
- The order-\(\lceil3n/2\rceil\) Legendre box fixes the same \(1/12\)-grid cell as the reference at every aligned shift \(2\le n\le255\).

Replay with `python scripts/phase47_b_log2_base4_sol.py` and `python -O scripts/phase47_b_log2_base4_sol.py`. The arithmetic engine catalogue reported a missing data root and no databases. The replay is standalone. [Phase 46 occurrence adapters](../../docs/engine/phase46-occurrence-search.md)

## Milestone Checkpoint Card · Wave 2

- **Proved.** The exact Cantor gaps and the equivalences with unbounded Taylor and Legendre residues in \([1/32,1/4)\). The Legendre clearing depth is logarithmic in order and the denominator-based grid guard reaches linear depth.
- **Certified finite.** Both binary phases, the tail-blind control, all three first-level gap components and the two-frontier splits above. A second representation improved the finite floor resolution at depth three.
- **Open arithmetic milestone.** For every \(N\), produce \(n\ge N\) with \(1/32\le \{R_{2n}\}<1/4\), or prove the corresponding statement with \(\{4^nV_n/U_n\}\). An alternative is a location theorem for the order-\(\lceil3n/2\rceil\) residues in \(G\), where the guard is already proved using the published exponent.
- **Acceptance evidence.** An unbounded family of explicitly guarded returns or a proof rejecting every permitted tail of the actual rational orbit. An isolated congruence, fixed finite count, or improvement in enclosure width does not meet this milestone.
