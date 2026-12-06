# Phase 52 W2-Ex-Log · The Taylor pole and the Stoneham clock at the same shifts

**Paper proof.** Add \((\tau-1)/(p2^p)\) to \(\ln 2\), for \(0\le\tau<p\). On common Taylor and Stoneham windows of length \(N\) with \(N/(\sqrt{3^m}\log 3^m)\to\infty\), the proportion of these translates passing the two-digit collision test \(Q<1/12\) tends to one. The logarithm selects \(\tau=1\). The first unsupported implication is selecting that twist from the density-one set. A joint countermodel has \(Q(1)\ge1/4\) on arbitrarily large linear overlaps while retaining the actual core, the Taylor recurrence on a whole prime band, both tail bounds and the prescribed prime lifts.

**Finite certificate.** At \(m=7,\ p=2731\), the actual logarithm has 383 protected shifts on \([1366,2730]\). At the first shift the core and remainder words are \(2,1\). Their sum is 3 and the logarithm word is \(4=10_4\), giving a zero at position 1368. **Open.** Infinitely many base-4 zeros of \(\ln 2\) (OB-12) and a designated-twist saving on infinitely many common windows remain open.

The starting points are the [W1-L1 Taylor head and lattice](w1-l1-log2-taylor-sol.md), the [W1-L2 carry test and subsum](w1-l2-log2-carry2-opus.md), the [W1-DE incomplete-period argument, §1](w1-de-e-pi-stoneham-astra.md), and the [Phase 51 remainder and cleared-word conventions, §§3.2–3.4](../phase51/w1-c2-log2-remainder-heads-opus.md).

## 1. Simultaneous identities

**Paper proof.** Use integer endpoints and greedy digits. Write \(x=\ln 2=\sum_{j\ge1}1/(j2^j)\), \(S=\sum_{i\ge1}1/(3^i2^{3^i})\), \(R=x-S\), and \(q=3^m,\ m\ge1\). For a prime \(q<p<3q\), intersect
\[
 J_m=[(q+1)/2,(3q-5)/2],\qquad I_p=[(p+1)/2,p-1].
\]
The common interval \(B\) starts at \((p+1)/2\) and ends at \(\min(p-1,(3q-5)/2)\). Thus \(I_p\subseteq J_m\) when \(p\le(3q-3)/2\), and
\[
 N=|B|=\max\{0,\min((p-1)/2,\,(3q-p-4)/2)\}.
\]
Primes near \(3q\) can give short or empty intersections. Every \(q<p<4q/3\) gives a full prime block for large \(q\). Such primes exist at every sufficiently large level by the prime number theorem (**External input**). [NIST DLMF, §25.16(i)](https://dlmf.nist.gov/25.16.i)

Fix \(n\in B\), \(k=2n\), and let \(S_m\) be the first \(m\) terms of \(S\). Define \(C_n=4^n S_m\), \(c_n=[q C_n]_q\), \(\epsilon_n=4^n(S-S_m)\), and \(\sigma_n=\{4^nS\}\). Brackets denote least nonnegative residues. The integer \(q C_n=\sum_{i=1}^m3^{m-i}2^{k-3^i}\) is 2 modulo 3 and \(c_{n+1}=[4c_n]_q\). Since \(k\le3q-5\), summing a geometric majorant from index \(3q\) gives
\[
 0<\epsilon_n<2^{k-3q+1}/(3q)\le1/(48q),\qquad
 \sigma_n=c_n/q+\epsilon_n,\qquad
 u_n=\lfloor16\sigma_n\rfloor=\lfloor16c_n/q\rfloor.              \tag{1}
\]
The rational clock is at least \(1/(16q)\) below the next two-digit boundary since \(c_n\) is a unit modulo the odd \(q\). This also prevents wrapping at 1. The proposed phase congruence \(\{4^nS\}=c_n/q\) fails by the strictly positive \(\epsilon_n\). Clearing gives the exact **word**.

Let \(H_k=\sum_{j=1}^k2^{k-j}/j\), \(D_k=\operatorname{lcm}(1,\ldots,k)\), and \(t_k=2^kx-H_k=\sum_{i\ge1}2^{-i}/(k+i)\). Since \(p<k<2p\), only \(j=p\) contributes a \(p\)-pole. Write
\[
 a_n=[2^{k-p}]_p,\qquad U_n=H_k-a_n/p,\qquad V_n=U_n-C_n .
\]
Both cofactors \(U_n,V_n\) have denominator dividing \(D_k/p\), as \(q\mid D_k\) and \(p\nmid q\). At the same shift the two orbits satisfy
\[
 \{4^n x\}=\{U_n+a_n/p+t_k\},\qquad
 \rho_n:=\{4^nR\}=\{V_n+a_n/p+t_k-\epsilon_n\}
                 =\{U_n+a_n/p+t_k-\sigma_n\}.                   \tag{2}
\]
Here \(0<t_k<1/(k+1)\) and \(0<t_k-\epsilon_n<t_k\), since subtraction deletes precisely the subsequent powers-of-three indices from the Taylor tail. In \(\mathbb Z_{(p)}\), the rationals with denominator prime to \(p\), this gives
\[
 [p(H_k-C_n)]_p=a_n\ne0,\qquad [p C_n]_p=0.
\]
Reducing a rational uses its denominator inverse. The pole belongs to the rational remainder **head**. The complete real phases retain their tails in (2).

## 2. The 225 mixed sums at these shifts

**Paper proof.** Put \(e(z)=\exp(2\pi iz)\), \(b_h(z)=e(h\lfloor16\{z\}\rfloor/16)\), \(v_n=\lfloor16\rho_n\rfloor\). The exact substitution in W1-L2 Path 3 is
\[
 F(h,g)=\sum_{n\in B} b_h(c_n/q)\,b_g(V_n+a_n/p+t_k-\epsilon_n),
 \qquad 1\le h\le15,\quad 0\le g\le15.                           \tag{3}
\]
There are 225 mixed sums and 15 pure-core sums. The corresponding smooth character is \(e((h-g)\sigma_n+g(U_n+a_n/p+t_k))\). To get the actual summand in (3), multiply by \(e(-(h\{16\sigma_n\}+g\{16\rho_n\})/16)\). In particular a small Taylor tail can change a digit at a boundary.

For \(N>0\) let \(n_{uv}\) count the word pairs and set \(n_v=\sum_u n_{uv}\). The collision statistic is \(Q=N^{-1}\sum_{v:n_v>0}(\sum_u n_{uv}^2)/n_v\). A shift is protected when \([u_n+v_n]_{16}\in\{0,1,2,3\}\). Adding the two fractional parts after the words gives a carry of 0 or 1. The resulting logarithm word is then one of \(00,01,02,03,10\) in base 4. If a window contains no protected shift, each \(v\) permits at most 12 values of \(u\), so Cauchy–Schwarz gives \(Q\ge1/12\). This proves the implication from a strict collision saving to a zero on these very shifts or their following digit.

Parseval gives
\[
 E=\sum_{h=1}^{15}\sum_{g=0}^{15}|F(h,g)|^2
    =256\sum_{u,v}n_{uv}^2-16\sum_v n_v^2 .
\]
Since \(Q-1/16=N^{-1}\sum_{v:n_v>0}(\sum_u n_{uv}^2-n_v^2/16)/n_v\) has nonnegative numerators, \(E<(16/3)N\min_v n_v\) suffices for \(Q<1/12\) when all classes are occupied. On a clipped interval the 15 pure-core terms also need an estimate. W1-L2's full-window \(O(1)\) bound used almost three complete clock periods.

### Incomplete-period transfer on the core

**Paper proof.** For every fixed nonzero integer \(h\), uniformly on intervals \(B\subseteq J_m\),
\[
 \left|\sum_{n\in B}e(hc_n/q)\right|\ll_h\sqrt q\log q .          \tag{4}
\]
Put \(j=\lceil m/2\rceil,\ L=3^{j-1},\ d=3^{m-j}\). Cubing \(1+3^ib\) for \(3\nmid b,\ i\ge1\) raises the valuation of its difference from 1 by exactly one. Thus \(4^L=1+3^j b\) with \(3\nmid b\), and \(4\) has order \(3^{r-1}\) modulo \(3^r\) for \(r\ge1\). Extend \(c_z=[4^zqS_m]_q\) to every integer \(z\) by inversion of dyadic denominators. Write \(n=z+Ly,\ 0\le z<L\). The multiplicative Taylor expansion stops at degree one modulo \(q\) because \(2j\ge m\):
\[
 c_{z+Ly}\equiv c_z(1+3^jb y)\pmod q .
\]
For large \(m\), \(d'=d/\gcd(h,d)>1\). On each class the geometric-series bound on its incomplete \(y\)-interval is \(1/(2\|a/d'\|)\), where \(a=(h/\gcd(h,d))bc_z\bmod d'\) is a unit. As \(z\) ranges over its \(L\) values, the clock modulo \(d'\) has period \(d'/3\), visits a coset once per period, and \(d'/3\mid L\). Hence each occurring slope has multiplicity \(3L/d'=3\gcd(h,d)\,3^{2j-1-m}\) (equal to \(\gcd(h,d)\) for even \(m\) and \(3\gcd(h,d)\) for odd \(m\), so at most \(3\gcd(h,d)=O_h(1)\) in all cases, including \(d'=3\)). Summing the reciprocal distances over all nonzero residues gives \(O(d'\log(2d'))\), and multiplying by the multiplicity \(3L/d'\) gives \(O_h(L\log q)=O_h(\sqrt q\log q)\) (since \(L=3^{\lceil m/2\rceil-1}\asymp\sqrt q\)), which proves (4). Replacing \(c_n/q\) by \(\sigma_n\) costs \(O_h(N/q)\) by (1).

### Almost all prime twists pass the digit test

**Theorem (Paper proof).** Suppose \(m\to\infty,\ q<p<3q\) and \(N/(\sqrt q\log q)\to\infty\) on the common windows \(B\). Set
\[
 x_\tau=x+\frac{\tau-1}{p2^p},\qquad
 \rho_n(\tau)=\{4^n(x_\tau-S)\}=\{\rho_n+(\tau-1)a_n/p\}.
\]
For every \(\delta>0\), the fraction of twists \(0\le\tau<p\) for which any of the 256 word-pair frequencies differs from \(1/256\) by more than \(\delta\) tends to zero. Consequently \(Q_B(\tau)\to1/16\) in probability over twists, its mean tends to \(1/16\), and the fraction with \(Q_B(\tau)<1/12\) tends to one. Each twist is the orbit of a single translated real throughout \(B\).

For \(g\ne0\) fixed and \(p\nmid g\), the normalized smooth character at \((h,g)\) is \(N^{-1}\sum_{n\in B}\beta_n e(g\tau a_n/p)\), where \(\beta_n=e(h\sigma_n+g(\rho_n-a_n/p))\). Put \(D=\operatorname{ord}_p4\). Averaging its squared magnitude over \(\tau\) gives by orthogonality
\[
 \frac{1}{N^2}\sum_{i\bmod D}
 \left|\sum_{\substack{n\in B\\n\equiv i\pmod D}}\beta_n\right|^2
 \ \le\ \frac{\lceil N/D\rceil}{N}.
\]
Indeed \(a_n=a_{n'}\) iff \(n\equiv n'\pmod D\). Each class has size at most \(\lceil N/D\rceil\). Since \(4^D\ge p+1\), the bound tends to zero. For \(g=0,\ h\ne0\), apply (4). Each fixed nonconstant character tends to zero in probability. Sandwich the indicator of each digit box between continuous functions with integral difference arbitrarily small, using thin strips around its boundaries. Uniform trigonometric polynomial approximation reduces the two functions to finitely many characters. A finite union bound handles all 256 boxes. At the limiting uniform table every column has mass \(1/16\), so \(Q\) is continuous there with value \(1/16\). Boundedness \(Q\le1\) gives the mean statement. The discrete digit Fourier transform also gives \(E/N^2\to0\) in probability, so the sufficient energy inequality holds for a fraction tending to one.

**First failed line.** Inferring \(Q_B(1)<1/12\) on a cofinal sequence from this twist average is unsupported. At the designated twist the coefficient \(\beta_n\) still depends on \(U_n\) at that shift. Coprimality of \(p\) and \(q\) permits independent residue coordinates in a CRT parametrization. It supplies no independence for the cofactor evaluated at their common time \(n\). Section 3 gives an example with a coherent diagonal Fourier sum at twist 1.

**Obstruction to direct fixed-prime-power W1-DE transfer (Paper proof for the step identity; methodological scope).** The first input in W1-DE §1.1 is a representation of the *entire character* as a fixed prime-power character of a controlled analytic function. This precedes Taylor expansion and differencing. At the fresh prime \(e(a_n/p)\) has conductor \(p\). Splitting \(n=z+D y\) makes the tag constant modulo \(p\), giving zero slope. A first regular digit of \(A_k=D_k H_k\) supplies a congruence modulo \(p^2\), while the real phase \(A_k/D_k\) retains other denominator factors. In fact
\[
 H_{2n+2}-4H_{2n}=2/(2n+1)+1/(2n+2).
\]
At \(m=3,p=37\), both \(n=20,21\) are common shifts. The difference \(H_{42}-4H_{40}=2/41+1/42\) has a pole at 41. Removing the core head (which scales by 4) and the 37-tag (whose difference is integral) leaves that pole. Two phases with denominators supported on \(\{3,37\}\) cannot have this difference modulo 1. In general every new prime \(2n+1\) internal to a block enters that step with residue 2. This obstructs the proposed direct fixed-prime-power route (not every conceivable representation). Cancellation for the changing cofactor by a different representation remains **Open**.

## 3. Which countermodels survive?

**The W1-L2 finite Taylor subsum (Paper proof and Finite certificate).** Let \(E_G\) consist of the remainder indices through 40 and the published 3,362 indices \(G\subset(40,6620]\). In its natural rational head through \(k=2n\), the same prime test reads
\[
 \left[p\sum_{\substack{i\in E_G\\i\le k}}2^{k-i}/i\right]_p
     =\mathbf1_{p\in E_G}\,a_n .
\]
Thus prescribing the pole excludes this natural head exactly when the selected prime was omitted. At level 3 the \(p=47\) overlap is \([24,38]\), with the pole absent. The \(p=53\) overlap is \([27,38]\), with the full pole present and every shift unprotected. For every \(p>6620\) the finite model misses the pole. The canonical anchored Taylor head and its positive error are stronger requirements. The model omitted index 41, so its unwrapped error against \(H_k\) is at most \(t_k-2^{k-41}/41<0\) for every \(k\ge48\). This excludes it as an anchored model on both overlaps. The pole test by itself allows the local avoiding example at 53 and excludes the finite subsum cofinally.

**The W1-L1 band proxies (Paper proof).** For large \(q=3^m\), choose primes \(q<p<4q/3\) and \(p<r\le11p/10\). Both full prime blocks lie in \(J_m\) for large \(m\), since \(r<22q/15<3q/2\). Let \(s=p-1,\ K=2r-2\), let \(P\) be the product of all primes in \([p,r]\), and set \(\gamma=P/D_s\). By W1-L1 §3, for sufficiently large \(p\),
\[
 2^{K-s+1}(K+3)^4\gamma\le3 .
\]
This spacing estimate and the existence of the primes use the prime number theorem (**External input**). [W1-L1, §§2–3](w1-l1-log2-taylor-sol.md) · [NIST DLMF, §25.16(i)](https://dlmf.nist.gov/25.16.i)

Take either \(y=2/5\) or the irrational \(y\) obtained by concatenating the base-4 pair \(21\) at square-numbered pair positions and \(12\) elsewhere. At every shift use the **same real** \(R'=y-S\). For all \(s\le k\le K\) use one offset
\[
 \delta=\gamma\left\lfloor2^s(y-x)/\gamma\right\rfloor,\qquad
 \widetilde H_k=H_k+2^{k-s}\delta,\qquad
 \widetilde t_k=2^k y-\widetilde H_k .
\]
The heads have the exact Taylor recurrence, the \(D_k\) numerator lattice, and \(D_k\widetilde H_k\equiv A_k\bmod b^2\) whenever a prime \(b\in[p,r]\) is fresh at \(k\). Indeed \(D_s\mid D_k\), and \(\delta\) has positive \(b\)-valuation. W1-L1's upper margin \(3/(2(k+3)^4)\) absorbs the perturbation \(0\le\widetilde t_k-t_k<2^{k-s}\gamma\). Both tails therefore lie in \((1/(k+2),\,1/(k+1)-1/((k+2)(k+3)))\). Subtract the very same \(C_n\) and \(\epsilon_n\) from the model head and tail at each even order. Equations (1)–(3) hold with its own cofactor, tail and remainder. This is one construction over both full blocks, including the first regular prime digits and positive remainder tails.

For \(2/5\), the sum word \(w_n=\lfloor16\{4^ny\}\rfloor\) is 6 or 9. The carry takes values 0 and 1, so \(u_n+v_n\equiv w_n\) or \(w_n-1\bmod16\). The possible sums are \(5,6,8,9\). Each \(v\) permits at most four cores, hence \(Q_B(1)\ge1/4\) on **every** nonempty subinterval, with zero protected shifts. Each summand of \(F(1,1)\) is within angle \(\pi/4\) of \(e(7/16)\). Consequently \(|F(1,1)|^2\ge N^2/2\), already greater than \((16/3)N\min_v n_v\le N^2/3\). For the smooth diagonal at \((5,5)\), the sum is exactly \(N\). For the irrational avoider the sum words belong to \(\{5,6,9,10\}\), so the possible carry-reduced sums belong to \(\{4,5,6,8,9,10\}\). It has \(Q_B(1)\ge1/6\) and zero protected shifts. The averaged proof applies to these model remainders too, since its second-moment estimate allowed arbitrary unit coefficients.

Even the **exact actual tail values** can be retained locally if the comparison real may vary with the block. Set \(y^\sharp=x+2^{-s}\delta\), giving \(2^ky^\sharp-\widetilde H_k=t_k\). Throughout the window \(2^k|y-y^\sharp|<2^{K-s}\gamma\). After the first two digits of every tail of either target \(y\), the remaining base-4 fraction lies in \([1/3,2/3]\). Thus its orbit stays at least \(1/48\) from a two-digit boundary. The spacing bound gives the same zero-free words for \(y^\sharp\) when \(p\) is large. Taking \(R^\sharp=y^\sharp-S\) gives the same support obstructions.

**Scope.** The actual core does not exclude either fixed band proxy. Anchoring the recurrence back to \(H_0=0\) forces \(\delta=0\). W1-L1 §4 also proves rigidity in its stated range when *all* fresh lifts are imposed at *every* common order. Neither fixed proxy equals \(\ln 2\) or realizes the positive Taylor-subsum head through 40, since both are at most \(2/3\), below the sum of the first four logarithm terms. A model retaining the literal numerical \(U_n\) **and** the literal \(t_k\) in (2) reproduces the actual logarithm phase. The cofinal countermodels test the recurrence, bounds, band congruences and actual clock. The following finite example also imposes the positive subsum shape on the natural heads.

**A joint example with natural Taylor heads (Paper proof and Finite certificate).** Omit precisely \(T=\{42,43,48,56,59,60\}\) from the logarithm series. These six indices all belong to the remainder. Put
\[
 \Delta=\sum_{j\in T}1/(j2^j)=
 \frac{9989841839}{1228483980018779726807040},\qquad
 y=x-\Delta,\qquad R'=R-\Delta .
\]
The numerator factors completely as \(41\cdot61\cdot67\cdot59617\) (\(61\cdot67\cdot2444297\)) and the denominator is \(2^{62}\cdot3\cdot5\cdot7\cdot43\cdot59\), coprime to 61 and 67. The remainder is a positive cofinite Taylor subsum with the exact head through 40. For every \(k\ge60\), the sum \(S+R'\) has natural head \(H'_k=H_k-2^k\Delta\), the full local recurrence, and **exactly** the anchored tail \(t_k\). Its denominator lattice follows from the defining subsum, and its lifted numerators agree modulo \(b^2\) at every fresh order for \(b=61,67\), all the primes in their band. At \(m=3\), the intersections are \([31,38]\) and \([34,38]\). The exact digits of \(y\) at positions 32 through 40 are \(123132112\), so neither intersection has a protected shift. This example satisfies the two tracks using the natural heads of one positive subsum. Its avoidance claim is confined to the displayed windows.

**Conditional.** An anchored \(Q_B(1)<1/12\) on unbounded levels would give OB-12. Another sufficient condition is \(\{H_{2n}\}\in[1/16,1/4-1/(2n+1))\) at one common shift on each of infinitely many levels. Then \(w_n\in\{1,2,3\}\), and subtracting either carry gives a protected class. Obtaining either condition for the anchored numerator remains **Open**.

## 4. Exact replay

**Finite certificate.** The [standalone verifier](../../scripts/phase52_w2_ex_log_astra.py) uses only the Python standard library, integers and exact fractions. Its AST audit rejects true division, assertions, floating or complex literals and casts. All inputs are embedded. The bit mask for \(G\) was extracted from the original deterministic W1-L2 construction, which returned 3,362 indices, zero backtracks and first omission 41. Bit \(j-41\) encodes index \(j\). The new verifier sums those terms independently and recovers digit counts \(1425,498,1343\) on positions 25–3290 for digits 1, 2, 3, and zero protected shifts on \([24,3287]\). [Original construction](../../scripts/phase52_l2_log2_carry2_opus.py)

The verifier checks every prime between \(3^m\) and \(3^{m+1}\) for \(1\le m\le4\), plus \((m,p)=(5,271),(6,907),(7,2731)\). Of 54 windows, six are empty. At 3,132 common shift incidences it compares the rational clock with independently enclosed core digits, checks the rational remainder pole and reconstructs the remainder word from the tagged head and 20 more remainder terms with a rigorous tail bound. An independent 7,000-bit outward enclosure supplies the digit comparisons. Both interval endpoints certify every floor decision for the orbit data.

At the three larger windows, the protected-shift counts for the logarithm are 33, 115 and 383. The numbers of twists passing \(Q<1/12\) are \(0/271,\ 0/907,\ 2731/2731\). At \(p=2731\), \(\lfloor10^6Q_B(1)\rfloor=74077\) for the logarithm and \(261231\) for \(2/5\). For the latter, \(686/2731\) twists pass, and twist 1 has zero protected shifts. Each sweep resolves the bin for every twist by enclosing \(\lfloor16p\rho_n\rfloor\) once per index (equivalently its residue modulo \(16p\)). At twist 1 all 225 mixed squared magnitudes and 15 pure-core squared magnitudes are evaluated in \(\mathbb Z[\zeta_{16}]\) and their sum checked against Parseval in each of the four comparisons. As finite illustrations of the §2–§3 proofs, the verifier also checks 54 nontrivial core slope distributions at levels 2–13 (using representative unit 2) and 547 lifted congruences for each band proxy at the single finite instance \((p,r)=(271,277)\) (the cofinal existence claim for sufficiently large \(p\) rests on W1-L1 §3 and the prime number theorem).

From the repository root run either command.

~~~sh
python -I -B scripts/phase52_w2_ex_log_astra.py
python -I -B -O scripts/phase52_w2_ex_log_astra.py
~~~

Base revision `8b257de4eaae2111205008410a41394956066071`. Windows AMD64, CPython 3.13.13. Both modes exited 0 with empty stderr, an unchanged script hash, and byte-identical 853-byte ASCII stdout with LF endings.

- Script SHA-256 `d381f61a489abc8cf1d598acba7f61e52c6e42174679914e92f0cb809f8c7c59`
- Stdout SHA-256 `67e12d002badd52ab789a5b3eb96e9d2c79cf1984611f2a5e8259ea9ef6714f5`

The asymptotic theorem and the designated-twist limitation are paper deductions. The counts concern their displayed finite domains. This proof and computation received self-review. Cross-model review is not independent human peer review.
