# Phase 52 W1-L1 · The Taylor numerator at twist 1 on overlapping prime blocks

1. **Desired conclusion (Open).** Prove \(\limsup_{p\to\infty}\mathcal J_{I_p}(1)>0\) for the anchored Taylor heads of \(\ln 2\), or force a protected base-4 zero at unbounded shifts (OB-12).
2. **Strongest established input (Paper proof).** Phase 51 gives the exact pole and first regular \(p\)-adic digit, a uniform \(O(1/p)\) transfer from the head moments to the orbit moments, and vanishing mean square over the auxiliary twists. A positive signed margin at the designated twist is sufficient for positive upper frequency.
3. **First missing implication (Open).** On a sequence of blocks of length comparable to their endpoints, obtain a positive signed margin for the specific real residues of the anchored numerator, or place a residue in the protected zero interval at one common index per block.
4. **Proposed arithmetic input.** Retain both pole tags on the same indices, impose the first regular digit at each selected prime and propagate those congruences through the same exact Taylor recurrence. The resulting modulus on the initial head measures how much freedom these inputs leave.
5. **Smaller result (Paper proof).** There is an exact compatibility criterion for a lattice recurrence window with prescribed fresh-prime lifts. For \(p<q\le 11p/10\), all lifts at primes in the band \([p,q]\) alone are compatible with a single strictly avoiding model across both full prime blocks by allowing an unanchored initial offset \(\delta\) (\(|\delta|\approx 2^s|y-x|\)); this barrier is specific to the band \([p,q]\). Imposing every fresh-prime lift at every common even order (including primes in \(((p-1)/2,p)\)) forces \(\delta=0\) and therefore the exact anchored heads at sufficiently large \(p\) when the comparison real lies in \([0,1]\).
6. **Closest previous attempt and exact countermodel (Paper proof).** Phase 51 §4 admits the free alignment \(e(hU_n^{(p)})=e(-ht_0a_n/p)\) and a short BA-221 recurrence window following a \(\{1,2\}\)-digit avoiding orbit. BA-221 supplies the common recurrence and both tail windows for such local models. BA-233 records the resulting exceptional twist and the fixed-lag collapse. The construction below follows \(2/3\) for asymptotically exact alignment at twist \(1\), and \(2/5\) for a strictly negative signed margin at that twist. [Phase 51, §§1 and 4](../phase51/w1-c1-log2-numerator-fourier-sol.md) · [BA-221 and BA-233](../../docs/atlas/barriers.toml)

## 1. Two tags and one error on the same indices

**Paper proof.** Let \(x=\ln 2\), \(D_k=\operatorname{lcm}(1,\ldots,k)\), \(R_k=\sum_{j=1}^k 2^{k-j}/j\), \(A_k=D_kR_k\), \(t_k=2^kx-R_k\) and \(e(z)=\exp(2\pi iz)\). Let \(p<q<2p-1\) be odd primes greater than 3. With integer endpoints, \(I_r=[(r+1)/2,r-1]\cap\mathbb Z\) and
\[
J=I_p\cap I_q=[(q+1)/2,p-1]\cap\mathbb Z,\qquad
B=|J|=(2p-q-1)/2.
\]
In particular \(B\ge 9p/20-1/2\) for \(q\le 11p/10\). For each \(n\in J\) and \(k=2n\), one has \(p<q<k<2p<2q\). Thus \(j=p\) and \(j=q\) are the only denominators divisible by their respective primes in the head sum. With \(a_n^{(r)}=2^{k-r}\bmod r\) represented in \([1,r-1]\), put
\[
V_n=R_{2n}-a_n^{(p)}/p-a_n^{(q)}/q
    \ \in\ (D_{2n}/pq)^{-1}\mathbb Z.
\]
Subtracting each displayed tag removes that prime from the reduced denominator. The single-prime cofactors satisfy \(U_n^{(p)}=V_n+a_n^{(q)}/q\) and \(U_n^{(q)}=V_n+a_n^{(p)}/p\). At the same \(n\) the phase of the actual orbit is
\[
\{4^n x\}
=\{U_n^{(p)}+a_n^{(p)}/p+t_{2n}\}
=\{U_n^{(q)}+a_n^{(q)}/q+t_{2n}\}
=\{V_n+a_n^{(p)}/p+a_n^{(q)}/q+t_{2n}\}.
\]
Here \(0<t_{2n}<1/(2n+1)\le 1/(q+2)\). Both forms also have the same sharper error window \(W_{2n}\) proved below. The circle chord bound gives at most \(2\pi|h|/(q+2)\) in the difference between the true-phase and head averages at frequency \(h\). Consequently the error is at most \(2\pi\sum_{h=1}^3 h|\alpha_h|/(q+2)\) for the signed expression with coefficients \(\alpha_h\) from Phase 51 §4. The true-phase fourth moment differs from the first by an endpoint term of modulus at most \(2/B\). This distinction matters at finite primes, where the head and true-phase signs can differ. [R1-DEC1, finding M1](../phase51/r1-dec1-labs-log2-review-sonnet.md#major)

**Paper proof.** Define the joint average
\[
Z_h^{p,q}(u,v)=B^{-1}\sum_{n\in J} e(hV_n)\,
 e(hu a_n^{(p)}/p)\,e(hv a_n^{(q)}/q).
\]
The single-prime averages on \(J\) are the lines \((u,1)\) and \((1,v)\) of this array. Their designated values agree at \((1,1)\). Write \(\mathcal J_J(u,v)=g_0+\Re\sum_{h=1}^3\alpha_h Z_h^{p,q}(u,v)\) with the same coefficients as in Phase 51. For \(pq\) coprime to \(h\), let \(d=\operatorname{lcm}(\operatorname{ord}_p(4),\operatorname{ord}_q(4))\). Double additive-character orthogonality retains precisely the pairs \(n\equiv m\bmod d\), since \(a_{n+1}^{(r)}\equiv 4a_n^{(r)}\pmod r\) and all tags are nonzero. Thus
\[
\frac{1}{pq}\sum_{u\bmod p,\ v\bmod q}|Z_h^{p,q}(u,v)|^2
=\frac1{B^2}\sum_{j\bmod d}\left|\sum_{\substack{n\in J\\ n\equiv j\bmod d}}e(hV_n)\right|^2
\le\frac{\lceil B/d\rceil}{B}.
\]
Equality holds for \(B\le d\), and the bound tends to zero on the indicated linear overlaps since \(4^d\ge p+1\). At \((1,1)\), free coefficients of the form \(e(hV_n)=e(hc_0-ha_n^{(p)}/p-ha_n^{(q)}/q)\) give \(Z_h^{p,q}(1,1)=e(hc_0)\) while satisfying the same orthogonality estimate. The following construction tests this alignment with the exact recurrence and local congruences in force.

## 2. Exact lattice criterion for a recurrence window

**Paper proof.** Fix \(1\le s\le K\) and a set \(S\) of odd primes, each fresh at one or more monitored orders in \([s,K]\). Fresh at \(k\) means \(k/2<r\le k\). At those orders require \(D_k\widetilde R_k\equiv A_k\pmod{r^2}\) for the specified primes. Put
\[
Q_S=\prod_{r\in S}r^{1+v_r(D_s)},\qquad \gamma=Q_S/D_s .
\]
For a head sequence with the Taylor recurrence \(\widetilde R_{k+1}=2\widetilde R_k+1/(k+1)\), its difference from the anchored heads is \(2^{k-s}\delta\), where \(\delta=\widetilde R_s-R_s\). The initial denominator lattice requires \(D_s\delta\in\mathbb Z\) and then gives the lattice at every later order. At a fresh order \(k/2<r\le k\) (with \(r\ge 3\) so \(r^2>k\) whenever \(k\ge 2\)) one has \(v_r(D_k)=1\), so the lifted congruence is equivalent to \(v_r(\delta)\ge 1\), with \(v_r(0)=+\infty\). Since \(2\) is a unit at \(r\), this holds at every fresh order for that prime as soon as it holds at one. Hence the recurrence, denominator lattice and all specified lifts are equivalent to the single condition \(\delta\in\gamma\mathbb Z\) in this parametrization.

Write \(W_k=(\ell_k,u_k)\), where
\[
\ell_k=\frac1{k+2},\qquad u_k=\frac1{k+1}-\frac1{(k+2)(k+3)} .
\]
The anchored tail \(t_k=\sum_{j\ge1}2^{-j}/(k+j)\) is above \(\ell_k\) by strict convexity and \(\sum_{j\ge1}j2^{-j}=2\). For the upper margin put \(g(z)=1/(z(z+1))\). Then \(1/(k+1)-t_k=t_k-t_{k+1}=\sum_{j\ge1}2^{-j}g(k+j)\). Subtract the tangent of \(g\) at \(k+2\) within this weighted sum. Every residual is nonnegative, and the term \(j=1\) alone gives \(u_k-t_k\ge 3/(2(k+3)^4)\), since \(g''(z)\ge 6/(z+1)^4\). These are the BA-221 margins. [Phase 48, §3](../phase48/w1-d-log2-location-sonnet.md#3-what-the-exact-recurrence-cannot-see)

For a comparison real \(y\) set \(b=2^s(y-x)\), so the proposed tail at order \(k\) is exactly \(t_k+2^{k-s}(b-\delta)\). Define
\[
m_-=\min_{s\le k\le K}2^{s-k}(t_k-\ell_k),\qquad
m_+=\min_{s\le k\le K}2^{s-k}(u_k-t_k).
\]
The additional requirement that all tails lie in \(W_k\) is equivalent to \(b\in\gamma\mathbb Z+(-m_-,m_+)\). Thus the exact criterion for compatibility for **every real \(y\)** is \(\gamma<m_-+m_+\). Equality leaves the endpoints between the open intervals uncovered. In particular,
\[
2^{K-s+1}Q_S(K+3)^4\le 3D_s
\tag{1}
\]
is sufficient. Under (1), take \(\delta=\gamma\lfloor b/\gamma\rfloor\), so \(0\le b-\delta<\gamma\). The lower margin persists and the upper perturbation is strictly less than \(2^{K-s}\gamma\le 3/(2(K+3)^4)\). This constructs one sequence with both tail bounds and all the prescribed lifts on the same window.

## 3. Full-block alignment with a band of fresh primes

**External input.** Use the prime number theorem in the form \(\psi(z)=z+o(z)\) as \(z\to\infty\), where \(\psi(z)=\sum_{r^j\le z}\log r\) over primes \(r\) and positive integers \(j\). Thus \(\log D_m=\psi(m)\). If \(\theta(z)=\sum_{r\le z}\log r\), then \(\psi(z)-\theta(z)=O(\sqrt z(\log z)^2)\) by counting at most \(\sqrt z\) bases for each of \(O(\log z)\) higher powers. Hence \(\theta(z)=z+o(z)\) as well. The DLMF states the exact form used in equations 25.16.1 and 25.16.3, checked 2026-12-05. [NIST DLMF, §25.16(i)](https://dlmf.nist.gov/25.16.i)

**Paper proof.** Take \(p<q\le 11p/10\), \(s=p-1\), \(K=2q-2\) and \(S\) the set of every prime in \([p,q]\) (primes in \(((p-1)/2,p)\) are not imposed here; as §4 shows, adding them forces \(\delta=0\), so the avoiding proxies below carry an unanchored initial offset \(|\delta|\approx 2^s|y-x|\) and the barrier is specific to the band \([p,q]\)). The window contains all of \(I_p\) and \(I_q\) in even-order coordinates. Each \(r\in S\) exceeds \(s\), so \(Q_S=\prod_{p\le r\le q}r\). Uniformly for these pairs,
\[
\log Q_S=q-p+o(p),\qquad \log D_s=p+o(p),\qquad K-s\le 6p/5-1.
\]
The logarithm of the left side of (1) is at most \((6\log 2/5+1/10)p+o(p)\), whose coefficient is less than 1. For example \(\log 2<7/10\) follows from the first four terms of \(\exp(7/10)\). Also \(\theta(11p/10)-\theta(p)=p/10+o(p)>0\), so such pairs exist for every sufficiently large prime \(p\). The same construction permits the number of preserved primes to grow without bound by taking \(q\) to be the largest prime in this interval. The sum of the logarithms in \((p,11p/10]\) then requires a number of primes tending to infinity.

Choose \(y=2/3\) first. Its base-4 orbit is the fixed point \(2/3\), and throughout the two blocks the head phases are \(2/3-\widetilde t_{2n}\), with \(\widetilde t_{2n}=4^ny-\widetilde R_{2n}\in W_{2n}\). The lifted congruences preserve the actual two tags and the actual first regular digits whenever both primes are fresh. Removing the two tags from \(\widetilde R_{2n}\) gives a proxy cofactor with the required denominator. At \((1,1)\) its moments on \(J\) satisfy
\[
\left|\widetilde Z_h^{p,q}(1,1)-e(2h/3)\right|\le 2\pi|h|/(q+2).
\]
The single-prime versions on each full block have the same bound with that block's prime in place of \(q\). This is asymptotically exact alignment with the lifted congruences and BA-221 recurrence in force.

For a strict signed test, choose \(y=2/5=0.\overline{12}_4\), whose orbit consists of \(2/5,3/5\). Use the Phase 50 polynomial \(G(w)=(w+1)(w-1/2)(w+v_0)^2\), with \(v_0=(\sqrt5-1)/4\in(0,1/2)\) and \(w=\cos(2\pi(z-1/6))\) for a phase \(z\). At \(z=2/5\) one has \(0<w<1/2\), and at \(z=3/5\) one has \(-1<w<-1/2\); at both orbit points \(w+1>0\), \(w-1/2<0\) and \(w\ne -v_0\), so \(G(w)<0\) strictly. Let \(\eta>0\) be the smaller absolute value of these two evaluations. On \(J\), and on each full block, the true-phase mean of this polynomial for \(y\) is at most \(-\eta\). The chord bound for the model heads and the true-orbit endpoint bound give
\[
\widetilde{\mathcal J}_{J}(1,1)\le -\eta+O(p^{-1})
\]
and the same upper bound for \(\widetilde{\mathcal J}_{I_p}(1)\) and \(\widetilde{\mathcal J}_{I_q}(1)\). The orbit avoids digit \(0\), and the head phases lie above \(1/4\) on both blocks for large \(p\). Thus a positive designated-twist margin or a protected zero cannot follow solely from the exact recurrence, both tail windows and the lifts for this entire band. The model retains these identities for joint lags inside the window, including lags depending on \(p\). Its offset \(\delta\) can vary between windows. An anchored chain reaching back to \(R_0=0\) requires \(\delta=0\). [Phase 50, §3](../phase50/w1-a1-log2-numerator-sol.md#3-sharp-orbit-criterion-for-digit-zero)

An explicit irrational choice also gives a strict negative margin. In base 4 concatenate the pairs \(21\) at square-numbered pair positions and \(12\) at the other positions. The growing gaps between occurrences of the pair \(21\) at those aligned positions exclude eventual periodicity. Every tail lies in the compact set of reals with digits in \(\{1,2\}\) and no run of three equal digits. This set excludes the endpoints \(1/3,2/3\) and the only interior zero \(7/15=0.\overline{13}_4\) of the test on \([1/3,2/3]\). Continuity gives a uniformly negative maximum on the compact set, so the same transfer applies. [Phase 50, §3, the zero at \(7/15\)](../phase50/w1-a1-log2-numerator-sol.md#avoiding-orbit-at-equality)

## 4. The full set of fresh lifts on the overlap

**Paper proof.** Start at \(s=q+1\) and stop at \(K=2p-2\). Impose the lifted congruence at every common even order for every prime fresh at that order. The union of these primes is \(S=\{r:s/2<r\le K,\ r\text{ prime}\}\). For \(r\le s\), freshness already holds at \(s\). For \(r>s\) it holds at \(r+1\le K\), since \(r\) is odd and \(K\) even. The necessary spacing from §2 therefore satisfies
\[
\log\gamma
=2\big(\theta(s)-\theta(s/2)\big)+\theta(K)-\theta(s)-\psi(s)
=K-s+o(p).
\]
For \(q\le 11p/10\), it follows that \(\log(\gamma/2^s)=K-(1+\log 2)s+o(p)\) exceeds \(cp\) for some fixed \(c>0\) at sufficiently large \(p\). Indeed \(2-(1+\log 2)(11/10)>0\). For \(0\le y\le1\) the initial window gives \(|\delta|=|2^s y-\widetilde t_s-R_s|<2^s+1\), using \(0<R_s<2^s\) and \(0<\widetilde t_s<1\). Hence \(\delta=0\) and every head equals its anchored value. At the initial order, \(|y-x|<2^{-s}(u_s-\ell_s)\) then follows from the two tails lying in the same window. This rules out each fixed \(y\ne x\) on an unbounded sequence of these fully constrained overlaps. The use of the same recurrence across indices is essential to this lattice calculation. It supplies an anchoring criterion, with the location of the anchored residue still to be estimated.

**Conditional.** A positive lower bound on the anchored signed statistic on an unbounded sequence of the linear overlaps in §1 suffices for positive upper frequency. The true-phase error tends to zero, and the Phase 50 lookahead gives a fixed length \(L\) and a positive proportion of starts in \(J\) with a zero within \(L\) digits. Each zero accounts for at most \(L\) starts, and the prefix containing them has length at most \(p+L\), comparable to \(B\). For a single protected visit at \(k=2n\), it suffices that \(A_k\bmod D_k\), divided by \(D_k\), lie in \([1/32,1/4-u_k)\) whenever that interval is nonempty. The strict upper tail bound keeps the orbit phase below \(1/4\). The digit counted is at position \(n+1\).

**Open.** The anchored signed lower bound and unbounded protected visits remain open. A phase-location argument still needs a quantitative real estimate on the particular residue \(A_{2n}\bmod D_{2n}\), or on its signed block average. The proxies in §3 test estimates using the band of lifts and the window constraints.

## 5. Exact replay

**Finite certificate.** The companion script reconstructs the rational Taylor heads by recurrence and direct summation, encloses the true Taylor tails by a deeper rational head with a geometric remainder, and checks the joint denominator, tags and collision counts on every nonempty overlap among \(5\le p<q\le257\). For all pairs in that range with \(10q\le11p\), it checks the all-fresh modulus by independently imposing each even-order congruence on the initial numerator. When (1) holds it constructs both avoiding proxies and verifies the recurrence, denominator, tail window and prescribed lifted congruences. The Fourier consequences and the asymptotic existence statements are paper deductions. [Standalone verifier](../../scripts/phase52_l1_log2_taylor_sol.py)

Base commit `8b257de4eaae2111205008410a41394956066071`. Windows with Python 3.13.13, using the standard library and an embedded AST audit. Cross-model review is not independent human peer review. The checks here are a self-review.

```powershell
python -I -B scripts/phase52_l1_log2_taylor_sol.py
python -I -B -O scripts/phase52_l1_log2_taylor_sol.py
```

Both runs exited 0 with empty stderr and byte-identical stdout (516 bytes). They checked 599 nonempty overlaps with 23,217 common indices counted per pair. Of 88 nearby pairs, 32 satisfied (1) and produced both proxies, covering 13,788 head orders and 31,548 lifted numerator checks. The all-fresh spacing exceeded \(2^s+1\) in 79 of those 88 nearby pairs.

- Script SHA-256 `9c81acf0a9ecefa5b7d469be9fb9f6a4b31164fb3afc8fc039a304573f6be88d`
- Stdout SHA-256 `64854b067ed596a1991bc64e9030d63d94ab05ef53fd414a60bb99fe464494bb`
