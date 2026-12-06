# Phase 52 · Binary transitions of e, decimal 7 in π, and incomplete Stoneham periods

**(a) Desired conclusion.** Improve the logarithmic transition count for \(e\), force infinitely many decimal 7s in \(\pi\), or extend the base-six Stoneham word law to terminal depth \(M_k/\log k\to\infty\). The third conclusion holds for both constants below.

**(b) Strongest established input.** GF-468 gives the actual endpoint dictionaries, six possible carries, and a word law at logarithmic depth. GF-469 classifies the dyadic convergent denominators of \(e\) and couples additive BBP heads to positive rational enclosures of \(\pi^2\). GF-464 identifies the matched signed Padé residue at every binary shift. [Phase 51 proofs](../phase51/w1-de-classical-labs-astra.md) · [Phase 50 Padé reduction](../phase50/w1-d-e-factorial-pade-opus.md)

**(c) First missing implication.** An epoch of levels can sample a vanishing fraction of a forcing period. Complete-period cancellation gives no estimate on this sample. For \(e\), the spacing proved here applies when the run length is within \(O(\log n)\) of its maximal length \(n\). A gain in the logarithmic count requires control on the relative scale. For \(\pi\), uniquely locating a joint pair of heads at one precision leaves the decimal quotient at varying positions uncontrolled.

**(d) Proposed new arithmetic input.** On each parity class of Stoneham levels, multiplicative Taylor expansion and iterated finite differences give incomplete character cancellation with degree growing as \(O(\log\log k)\). For \(e\), both coordinates in the basis of adjacent Padé columns are odd at a transition start. For \(\pi\), the defect of a translated square is a linear form in \(1,\pi\) whose coefficients have controlled height.

**(e) Smaller results worth keeping.** **Paper proof.** The Stoneham depth is explicitly \(M_k=\lfloor J\lfloor\log_2 J\rfloor/4\rfloor\), \(J=\lfloor\log_p k\rfloor\), with \(p=3,2\) respectively. Also \(\liminf_{n\to\infty}2^n\|2^ne\|\ge3/2\). A run of length \(n-d\) at an actual transition, with \(0\le d\le(1/2-\epsilon)\log_2 n\), is followed by at most \(d+1\) identical bits for all sufficiently large \(n\). At simultaneous BBP and square truncation depth \(s\), every nonzero pair of moving rational translations of separate denominator height at most \(2^{s/13}\) is eventually excluded on the bounded range specified in §3.

**(f) Closest previous attempts and their countermodels.** BA-229 admits the folding real with fractional bits \(\lfloor\log_2 n\rfloor\bmod2\) and exactly \(\lfloor\log_2 N\rfloor\) transitions. BA-228 admits an unbounded BBP chain for \(\pi+u\), \(u\in\mathbb Q\) when the starting stage may vary, and the BBP–Machin pair still admits odd-denominator shifts. GF-469 eliminates fixed translates by adjoining the square. BA-224 admits at least \(2^m\) digit-pair-omitting two-row solutions to the difference congruence alone, and its fixed-depth extension can cap the count at the frozen depth. Our Stoneham argument uses arbitrarily many consecutive rows at growing depths. [Barrier statements and witnesses](../../docs/atlas/barriers.toml) · [BBP numerator and gauge proof](../phase50/w1-c-pi-numerators-sonnet.md)

Base revision 8b257de4eaae2111205008410a41394956066071. The new universal deductions have evidence label **Paper proof**. The irrationality measure used in §3 is **External input**. The replay in §4 is a **Finite certificate**. The proportional-spacing hypothesis in §2 is **Conditional**. OB-15 at a better leading coefficient, superlogarithmic transitions, OB-08, and full-gap Stoneham frequency control remain **Open**.

## 1. An explicit incomplete-period word law

Let \(\alpha_{a,b}=\sum_{i\ge1}(b^i a^{b^i})^{-1}\). Use \((a,b,p)=(3,5,3)\) or \((2,3,2)\). At level \(k\) put \(q=b^k\), let \(s_k\) be the least \(s\) with \(6^s\ge q a^q\), and read the positions at shifts \(s_k,\ldots,q-1\). Shift \(n\) gives digit \(\lfloor6\{6^n\alpha_{a,b}\}\rfloor\). The last \(m\) such digits form the padded residue \(X_{k,m}=[\lfloor6^q\alpha_{a,b}\rfloor]_{6^m}\), where brackets denote least nonnegative residues.

**Theorem (Paper proof).** For each fixed nonempty base-six word \(w\) of length \(\ell\), the overlapping count wholly inside the last \(M_k\) gap digits, divided by \(M_k\), tends to \(6^{-\ell}\) in natural density of levels. Here \(M_k\) is given in (e), for sufficiently large \(k\). The same holds simultaneously for each member of a finite list. In particular, on a density-one set of levels each of the six digits occurs more than \(M_k/12\) times in its actual gap. The new depth has order \(\log k\,\log\log k\); the gap itself has order \(b^k\).

### 1.1 The phases on the observed interval

Use the GF-468 endpoint identities. For \(p=3\) its forcing is
\[
C_{m,k}=[(2^{5q}-2^q)q^{-1}]_{6^m}.
\]
When \(q\ge m\) this vanishes modulo \(2^m\). Its real coordinate is \([2^{-m}F_0(q)]_{3^m}/3^m\), where, with \(U=-2\),
\[
F_i(x)=\frac{U^{5^i x}-U^{5^{i+1}x}}{5^i x}.
\]
The same \(x=q\) gives coordinate \(i\) of the consecutive forcing vector using \(F_i(x)\). For \(p=2\) the actual row coordinate is \(X_{k,m}/6^m=[3^{-m}F(3^k)]_{2^m}/2^m\), with \(F(x)=-(-3)^x/x\) on odd \(x\). Indeed \(F(3^k)=3^{3^k-k}\). In both cases the positive omitted Stoneham tail, after multiplication by \(6^q\), is respectively \(<1/q\) and \(<1\); the former preserves the floor on the denominator-\(q\) grid, and the latter preserves the integer endpoint. These are precisely the scales and tails used by the endpoint dictionaries. [GF-468, §§1–2](../phase51/w1-de-classical-labs-astra.md)

Fix a nonzero integer vector \(h=(h_0,\ldots,h_{L-1})\) for \(p=3\) and use \(F=\sum h_iF_i\). For \(p=2\) multiply the scalar \(F\) above by a fixed nonzero integer \(h\). The desired character is \(e_{p^m}(u_m F(b^k))\), where \(e_{p^m}(v)=\exp(2\pi i[v]_{p^m}/p^m)\) and \(u_m=(6/p)^{-m}\) is a unit. We prove its average tends to zero on every interval of length \(\asymp p^J\), uniformly in its start, when
\[
 2J\le m\le \left\lfloor J\lfloor\log_2 J\rfloor/4\right\rfloor,\qquad J\to\infty .
\]
For the assertion about real digits restrict starts to levels where the dictionary holds. Discarding the first \(2J\) depths costs a vanishing proportion of the claimed suffix.

### 1.2 Nondegeneracy for a growing differentiation order

Write \(\mathcal D=x\,d/dx\) and \(B_d=\mathcal D^dF\). For \(p=3\), put \(\lambda=\log(-2)\) in \(\mathbb Q_3\). The coefficient of \(x^n\) in \(F\), for \(n\ge0\), is
\[
 c_n=\frac{\lambda^{n+1}(1-5^{n+1})}{(n+1)!}\sum_{i=0}^{L-1}h_i5^{in}.
\]
The coefficients are integral and tend to zero 3-adically since \(v_3(\lambda)=1\) and \(v_3(j!)\le j/2\). At least one \(c_n\) with \(3\nmid n\) is nonzero. Indeed the nonzero polynomial \(\sum h_iY^i\) has only finitely many roots among the distinct \(5^n\). For \(p=2\), write \(\lambda=\log(-3)\). The Laurent coefficients of \(F=-h\exp(\lambda x)/x\) are \(-h\lambda^j/j!\) at \(n=j-1\), \(j\ge0\); the coefficient at \(n=-1\) is \(-h\ne0\). Here \(v_2(\lambda)=2\). These logarithms and exponentials are the convergent power series on \(1+3\mathbb Z_3\) and \(1+4\mathbb Z_2\).

For either prime the coefficients of \(B_d\) are \(c_n n^d\) for \(d\ge1\). Their tails tend uniformly to zero over all \(d\). Every sequence of orders has a subsequence converging coefficientwise, hence uniformly in coefficient sup norm, by successive extraction in the compact ring \(\mathbb Z_p\). Its limit is nonzero: the chosen coefficient with \(p\nmid n\) has the same finite valuation throughout. For \(p=2\) multiply by \(x\) before applying power-series statements.

On either parity of levels put \(k=i+2t\), \(i=0,1\), \(x=b^i(b^2)^t\), \(t\in\mathbb Z_p\). Because \((b^2)^t=\exp(\gamma t)\) with \(\gamma=\log b^2\ne0\) (\(v_3(\log25)=1\), \(v_2(\log9)=3\)), the map \(t\mapsto b^i\exp(\gamma t)\) is an injective \(p\)-adic analytic map from \(\mathbb Z_p\) onto an open coset in \(\mathbb Z_p^\times\). The coefficientwise limit \(B_\infty\) is a nonzero restricted power series in \(x\) (with \(|x|_p=1\)), so sup-norm convergence of its coefficients transfers to uniform convergence of \(t\mapsto B_d(b^i\exp(\gamma t))\) on \(\mathbb Z_p\), and composing the nonzero limit with \(t\mapsto b^i\exp(\gamma t)\) yields a nonzero restricted power series in \(t\), which has only finitely many zeros on \(\mathbb Z_p\) by Strassmann's theorem.

Consequently, for \(s\to\infty,\ v\to\infty\), the fraction of \(0\le z<p^s\) with \(v_p(B_d(b^i(b^2)^z))>v\) tends to zero **uniformly in \(d\ge1\)**. Otherwise take a violating sequence and the uniformly convergent subsequence above. In the parameter \(t\), cover the finite zero set of its limit by residue balls of arbitrarily small total Haar measure. On the compact complement the limit is bounded away from zero, eventually also for the approximating functions. The grid modulo \(p^s\) samples these fixed balls in exactly their Haar proportions once \(s\) is large enough. This step prevents loss of uniformity when the degree increases.

### 1.3 Polynomial reduction and cancellation before a full period

Take integers \(d=\lceil2m/J\rceil\), \(s=\lfloor(m-J/4)/d\rfloor\). Uniformly in the indicated depth range, for large \(J\),
\[
 J/3<s\le J/2,\qquad J/4\le m-ds<J/4+d,\qquad
 (d+1)s\ge m,\qquad 2^d\le 2\sqrt J .
\]
For the lower bound on \(s\) use \(m\ge2J\) and \(d\le2m/J+1\). In the parity interval split \(t=z+p^s y\) by \(0\le z<p^s\). Each \(y\)-interval has length \(N\asymp p^{J-s}\) uniformly in its start and residue. Set \(x=b^i(b^2)^z\). The phase is congruent modulo \(p^m\) to the polynomial
\[
 P(y)=u_m\sum_{j=0}^d p^{sj}\frac{\gamma^j}{j!} B_j(x)y^j .
\]
Expand each monomial \(x^n\exp(n\gamma p^s y)\), including \(n=-1\) for \(p=2\). The coefficients \(\gamma^j/j!\) are integral, the series converge uniformly, and every term above degree \(d\) vanishes modulo \(p^m\). All lower coefficients may depend on the class and on \(m\).

Outside a fraction \(o(1)\) of the classes, §1.2 gives \(0\le v_p(B_d(x))\le\sqrt J\). The leading coefficient of \(P/p^m\) then has reduced denominator \(p^a\), with
\[
 a=m-ds-v_p(\gamma^d/d!)-v_p(B_d(x)),\qquad J/5\le a\le J/3 .
\]
Here \(d=O(\log J)\) and multiplication by \(u_m\) preserves the valuation. Put \(B=p^{\lfloor J/(32d)\rfloor}\). After \(d-1\) ordinary forward differences of steps \(1\le h_j\le B\), the phase is linear with slope equal to the old leading coefficient times \(d!\prod h_j\) (using the phase divided by \(p^m\)). Its denominator is still at least \(p^{J/8}\), since \(v_p(d!)=O(d)\) and \(\sum v_p(h_j)\le J/32\); it is at most \(p^{J/3}\). In particular its additive character is nontrivial. The geometric-series bound on any remaining interval of length \(N'\ge N-dB\) is \(O(p^{J/3}/N')\) after normalization.

For clarity, let \(U_j\) be the largest normalized mean in absolute value over the intervals and phases reached after \(j\) such differences. Shifting a sequence of modulus one at most \(B-1\) steps, extending by zero, and applying Cauchy–Schwarz to the sum of these \(B\) shifts gives \(U_j^2\le2/B+2U_{j+1}\le4/B+4U_{j+1}\) for \(B\le N-dB\). Indeed the diagonal contributes \(BN'\) to the squared sum, and lag \(h\) contributes at most \(2(B-h)(N'-h)U_{j+1}\), with prefactor \((N'+B)/(N'B)^2\). With \(\delta=\max(B^{-1},C p^{J/3}/(N-dB))<1\), backwards induction gives \(U_0\le8\delta^{1/2^{d-1}}\). This tends to zero uniformly since \(N\gg p^{J/2}\) and \(J/(d2^d)\to\infty\). The discarded classes have lengths differing by at most one within each parity. Their total contribution is \(o(1)\). This proves §1.1 on the incomplete interval. For general background on short prime-power sums see [Milićević, Compositio Mathematica](https://www.cambridge.org/core/journals/compositio-mathematica/article/subweyl-subconvexity-for-dirichlet-lfunctions-to-prime-power-moduli/AAA5672A5A84BE9693EE7A3F39D25552). No estimate from that article is needed here.

### 1.4 Returning to the actual digits

Fix a width \(W\), a word \(w\), and an error tolerance \(\xi>0\). Under the uniform distribution on all width-\(W\) strings let \(p_W\) be the probability that the internal count divided by \(W\) differs from \(6^{-\ell}\) by more than \(\xi\). Then \(p_W\to0\): occurrence indicators at starts at least \(\ell\) apart are independent, the variance of the count is at most \(2\ell W\), and its expectation is \((W-\ell+1)6^{-\ell}\). For fixed \(W,L\) the character estimate implies convergence on every box of leading \(W\)-digit slices of the \(L\)-vector; continuous upper and lower approximations at the box boundaries and trigonometric polynomial approximation give the claim. Convergence is uniform in the depths of §1.1. For \(p=2\) this applies to the actual row directly with \(L=1\).

For \(p=3\) the GF-468 slice identity at \(r=m-W\) is \(5v_{k+1}\equiv v_k+c_k+\kappa_k\bmod 6^W\), where \(c_k\) is the leading forcing slice and the carry can be any of \(-4,-3,-2,-1,0,1\). For uniform forcing the chance that *some* admissible path has at least \(a\) bad rows among \(L+1\) is at most
\[
 6^W6^L\binom{L+1}{a}p_W^a .
\]
Indeed choose the marked rows and carries, count their row tuples, and note that each specifies a unique forcing tuple. Divide by \((6^W)^L\). For \(0<\eta<1\) choose \(W\) arbitrarily large with \(12p_W^\eta<1\), then fix \(L\) large enough that the displayed bound is \(<\eta\) for \(a=\lceil\eta(L+1)\rceil\). The event is a fixed finite union of boxes. Its epoch frequency is eventually \(<2\eta\) by §1.3, so the mean fraction of actual bad rows is at most \(3\eta\). Averaging \(L+1\) neighboring rows in place of the start row changes the epoch mean by \(O(L/p^J)\). All depths, including those of the next \(L\) levels, fit in the actual gaps for large \(J\).

In the epoch \(p^J\le k<p^{J+1}\), partition its terminal \(M_k\) digits into disjoint \(W\)-digit slices from the right. The untested shallow depths and the leftover end cost \(O((J+W)/M_k)=o(1)\) for fixed \(W\). Starts crossing slice boundaries contribute at most \((\ell-1)/W\) to the normalized error. Thus the epoch mean absolute error has limsup at most \(\xi+6\eta+(\ell-1)/W\), with the direct one-row bound for \(p=2\) at least as strong after increasing \(W\). Choose \(\xi,\eta\) small and then \(W\) large. Markov's inequality gives a vanishing exceptional fraction. A partial final epoch has at most the exceptional count of its full epoch, whose length is at most \((p-1)\) times the prefix endpoint. Summing the preceding geometric epochs proves natural density. Finite intersections follow by a union bound. At the maximal displayed depth the full forcing period on the ternary side has order \(3^{M_k}\), whereas the epoch has only \(2\cdot3^J\) levels.

## 2. Half-integer limits and successive binary runs of e

Number the fractional bits starting at one. A transition start \(n\) means that bits \(n\) and \(n+1\) differ. Write \(H_n\) for the length of the constant run starting at bit \(n+1\). Put \(q=2^n\), let \(p\) be the nearest integer to \(qe\), and set \(C_n=q\|qe\|\). At a transition start \(p\) is odd. If the run is zero the last bit of the truncated prefix is one; if the run is one the truncated prefix ends in zero and rounding adds one.

### 2.1 A lattice estimate (Paper proof)

Let \(E_0=D_0=D_1=1,\ E_1=3\), and generate both sequences by \(D_{k+1}=(4k+2)D_k+D_{k-1}\) and the identical recurrence for \(E_k\). We use two prior Padé identities. The determinant of columns \((E_k,D_k),(E_{k-1},D_{k-1})\) is \(2\sigma\), \(\sigma=(-1)^{k-1}\). Also \(\varepsilon_k=D_ke-E_k\) satisfies \(|\varepsilon_k|<2/D_{k+1}\) because consecutive diagonal fractions bracket \(e\). [GF-464, §1](../phase50/w1-d-e-factorial-pade-opus.md)

Let \(q\) be even, \(p\) odd, \(U\ge1\) and \(q|qe-p|\le U\). For \(D_j\le q<D_{j+1}\) with \(j\ge2\), one of \(k=j,j+1\) has
\[
 1/4\le r=q/D_k\le4U .
\]
Indeed use \(k=j\) when \(q\le4U D_j\). Otherwise \(E_jq-D_jp\) is odd and
\[
 1\le |E_jq-D_jp|\le D_j U/q+q|\varepsilon_j|<1/4+2q/D_{j+1},
\]
so \(q/D_{j+1}>3/8\). For the selected \(k\), define the odd integers \(a=\sigma(D_{k-1}p-E_{k-1}q)\), \(b=\sigma(E_kq-D_kp)\). Inverting the two-column matrix gives
\[
 2(p,q)=a(E_k,D_k)+b(E_{k-1},D_{k-1}),\quad
 q(qe-p)=\sigma b r+r^2D_k\varepsilon_k .
\]
With \(x=D_{k-1}/D_k\), \(2r=a+bx\). We have \(x\le1/(4k-2)\), \(D_k|\varepsilon_k|<2/(4k+2)\), and \(|b|\le U/r+rD_k|\varepsilon_k|\le8U\). Therefore
\[
 \left|q(qe-p)-\sigma ab/2\right|
 \le b^2 x/2+r^2D_k|\varepsilon_k|<32U^2\!\left(\frac{1}{4k-2}+\frac{1}{4k+2}\right)<64 U^2/k . \tag{1}
\]
The approximating half-integer always has odd numerator. If \(U\) is bounded while \(q\to\infty\), then \(k\to\infty\). Consequently every finite accumulation point of \(q|qe-p|\) along these pairs lies among the positive odd half-integers.

For dyadic \(q\), the limit \(1/2\) is also impossible. Along a subsequence tending to \(1/2\), (1) forces \(|ab|=1\) eventually. Thus \(q\) is a positive half-sum or half-difference of \(D_k,D_{k-1}\). Its even member has index \(j=k-1\) in GF-469 and valuation \(1+v_2(j+1)\) for odd \(j\), \(2+v_2(j(j+2))\) for even \(j\). GF-469 proves the only dyadic possibilities for these even members are 4 and 32. This contradicts \(q\to\infty\). At arbitrary shifts with even nearest \(p\), reduce \(p/2^n=P/Q\) by a factor \(2^v\). Then \(C_n=4^v Q|Qe-P|\). Along any sequence with \(C_n\) bounded, \(Q\) must tend to infinity (so \(Q\ge2\) eventually; bounded reduced denominators give a positive error floor), and \(v\) is bounded by the positive all-shift lower bound of GF-469 (for exponents \(N\ge1\)) applied to \(Q\) and any integer \(P\). The odd-numerator result gives
\[
 \liminf_{n\to\infty}2^n\|2^ne\|\ \ge\ 3/2 .
\]
This lower bound concerns the limit inferior. GF-469's all-position minimum at \(n=5\) is smaller. In particular \(H_n\le n-1\) for every sufficiently large \(n\), since \(H_n\ge n\) implies \(C_n<1\). Attainment of the asymptotic constant \(3/2\) remains **Open** here.

### 2.2 Near-maximal runs force short successors (Paper proof)

At an actual start \(n\), let \(t=n+H_n\) be the next start and \(L=H_t\). Complementing the bits if necessary, the first run is zeros and the second ones. Hence
\[
 2^{H_n}\|2^ne\|=1-\|2^te\|,\qquad
 2^{-L-1}<\|2^te\|<2^{-L}.
\]
Put \(d=n-H_n\ge0\), \(U=2^d\). Then \(0<U-C_n<U2^{-L}\). Whenever the selected index in §2.1 satisfies \(k\ge256\cdot4^d\), (1) puts \(C_n\) within \(1/4\) of a positive odd half-integer. Its distance to the integer \(U\) is then at least \(1/4\). This proves \(2^{d-L}>1/4\), or **\(L\le d+1\)**. Fix \(0<\epsilon<1/2\) and suppose \(d\le(1/2-\epsilon)\log_2 n\). The selected index satisfies \(k\gg n/\log n\) because \(2^n\le4U D_k\) and \(D_k\le(4k+3)^k\) by the recurrence (if \(k>n\) the bound already holds). Thus \(64U^2/k=O(n^{-2\epsilon}\log n)=o(1)\). The bound on \(L\) holds uniformly over all sufficiently late starts in that range. In particular, two consecutive runs with fixed additive defects from extremality cannot persist at arbitrarily late starts.

### 2.3 Exact dyadic-block count and the remaining scale (Paper proof and Conditional)

Let \(n_i\) be the successive starts and \(T_e(N)=\#\{i:n_i<N\}\). For large \(a\) put \(u_a=\min\{n_i:n_i\ge2^a\}\), \(J_a=\#\{i:2^a\le n_i<2^{a+1}\}\), and \(\delta_i=\log_2(2n_i/n_{i+1})\). Then \(2^a\le u_a<2^{a+1}\) since eventually \(n_{i+1}\le2n_i\). Multiplication of the ratios over the block gives the exact identity
\[
 J_a=1+\sum_{2^a\le n_i<2^{a+1}}\delta_i+
 \log_2\frac{u_{a+1}/2^{a+1}}{u_a/2^a}. \tag{2}
\]
On summation the last term is bounded in magnitude by one. Consequently \(\liminf_N T_e(N)/\log_2 N\) equals \(1+\liminf_A A^{-1}\sum_{2^{a_0}\le n_i<2^A}\delta_i\), for any sufficiently late fixed \(a_0\). Superlogarithmic growth is equivalent to the latter average tending to \(+\infty\). Monotonicity of \(T_e\) between consecutive powers of two justifies both statements, including the infinite case.

**Conditional.** If in every \(h\) consecutive late starts at least one satisfies \(n_{i+1}\le(2-\theta)n_i\), \(0<\theta<1\), their multiplicative gains give
\[
 \liminf_N\frac{T_e(N)}{\log_2 N}\ \ge\
 \frac{1}{1-h^{-1}\log_2(2/(2-\theta))}>1 .
\]
This gives a better finite coefficient. Superlogarithmic growth requires the mean of \(\log_2(n_{i+1}/n_i)\) through the starts to tend to zero, by telescoping. A sufficient arithmetic input for the displayed hypothesis would be \(\log_2|\rho_{n_i}|\ge\eta n_i\) at least once in every \(h\) late starts, for fixed \(\eta>0\). Indeed the GF-464 matched residue gives \(H_n=\log_2(D_{k(n)}/|\rho_n|)+O(1)\) and \(\log_2D_{k(n)}=n+O(\log n)\). One may then take any \(0<\theta<\min(\eta,1)\). This demands exponential size only on a specified proportion of actual starts. Inequality (1) at \(U=2^{\theta n}\) gives an error larger than the half-integer spacing, so §2.2 does not establish it.

BA-229's \(R\) has starts \(2^j-1\) and \(H_n=n+1\) there. GF-469 already excludes it. Its right shift \(R/2\) has starts \(2^j\) (up to the initial bits) and \(H_n=n\) there. It satisfies the late inequality \(H_n\le n\) and fails our stronger conclusions. More generally any fixed right shift has bounded additive defect at those starts and unbounded successor lengths. Conversely let an alternating-run word have starts \(n_1=16,\ n_{i+1}=2n_i-\lceil\log_2 n_i\rceil\), with any compatible constant initial block. Its defects exceed the tested range of §2.2 and it satisfies the eventual \(H_n\le n-1\) also inside its runs. Since \(n_{i+1}\ge3n_i/2\), the sum of the deficits \(\delta_i=O(\log n_i/n_i)\) converges and (2) gives \(T(N)=\log_2 N+O(1)\). This last word tests the **count deduction from the spacing conclusions**; no Euler recurrence is asserted for it. A proportional gain in (2) for \(e\) remains **Open**.

## 3. Joint moving countermodels for π

Let \(A_s\) be the BBP sum through term \(s-1\), and \(S_s=\sum_{j=1}^s18/(j^2\binom{2j}j)\). Put \(E_s=5\cdot16^{-s}\), \(G_s=12\cdot4^{-s}\). We have \(A_s<\pi<A_s+E_s\): each positive BBP coefficient is at most 4 and the geometric factor sums to \(16/15\). We also have \(S_s<\pi^2<S_s+G_s\) since the first summand is 9 and successive ratios are less than \(1/4\). A rational shift \(u\) translates the whole BBP interval, and \(v\) translates the square interval. For each \(s\), allow **new** \(u=a/b\), \(v=c/d\) in lowest terms with \(b,d>0,\ |u|\le1\). A joint realization is a real \(y\) such that
\[
 y\in[A_s+u,A_s+u+E_s],\qquad y^2\in[S_s+v,S_s+v+G_s].
\]

**Theorem (Paper proof with External input).** There is \(\kappa>0\), independent of the shifts, such that any such realization at \(s\ge1\) with \(u\ne0\) must satisfy
\[
 10 E_s+G_s\ \ge\ |2u\pi+u^2-v|\ \ge\ \kappa b^{-16}d^{-8}. \tag{3}
\]
For \(u=0,\ v\ne0\) the lower bound is \(1/d\). If \(b,d\le2^{s/13}\), every sufficiently late realization has \(u=v=0\). Thus the exclusion applies to finite simultaneous rows with independent origins reselected at every stage. It also applies to any cofinal sequence satisfying \(4^{-s}b^{16}d^8\to0\), with the zero-\(u\) case covered if \(4^{-s}d\to0\).

For the upper bound, \(|y-(\pi+u)|\le E_s\), \(|y^2-(\pi^2+v)|\le G_s\), and \(|y+\pi+u|<10\) for \(s\ge1\) (use \(\pi<22/7\) or the first BBP upper interval). For the lower bound put \(r=(b^2c-a^2d)/(2abd)\). Then \(2u\pi+u^2-v=2u(\pi-r)\). The published inequality \(\mu(\pi)<8\) implies \(|\pi-P/Q|\ge c_0 Q^{-8}\) for every reduced rational \(P/Q\), after decreasing \(c_0>0\) to handle the finitely many exceptions. This is the only external estimate in (3). [Zeilberger and Zudilin, Moscow Journal of Combinatorics and Number Theory 9 (2020), 407–419](https://arxiv.org/abs/1912.06345)

The reduced denominator of \(r\) divides \(2|a|bd\). Multiplication by \(2|a|/b\) therefore gives a lower bound \(2^{-7}c_0|a|^{-7}b^{-9}d^{-8}\). Since \(1\le|a|\le b\), (3) follows. The upper bound is \(O(4^{-s})\) and \(24/13<2\), giving the stated height regime. The constant is not evaluated. If the two translates share a prescribed denominator \(Q\), write \(u=A/Q,v=C/Q\) before reducing. Now \(r=(CQ-A^2)/(2AQ)\); the same proof gives \(\gg Q^{-16}\) and allows \(Q\le2^{s/9}\) eventually. This is stronger where the common denominator is small.

Even on \(|u|,|v|\le1\), each separate constraint has a real solution, respectively \(\pi+u\) and \(\sqrt{\pi^2+v}\). The obstruction in (3) uses their common real \(y\). Fixed-translate rigidity in GF-469 passes to a limit with constant \(u,v\); that argument alone supplies no uniform bound for varying denominators or varying \(y\). There are actual joint countermodels if the height is allowed to grow fast enough. Fix \(u=1/3\), \(y=\pi+1/3\), take \(d_s=\lceil1/G_s\rceil\), and set \(v_s=\lfloor d_s(y^2-S_s)\rfloor/d_s\). The square error is in \([0,1/d_s)\subset[0,G_s]\) and the BBP row holds at every \(s\). Equation (3) forces the reduced denominators of these \(v_s\) to grow. The choice \(u=v=0\) and \(y=\pi\) also survives all depths, so (3) yields no residue class for \(\lfloor10^n\pi\rfloor\bmod10\). The remaining arithmetic requirement for OB-08 is an infinite set of \(n\) at which an independently controlled quotient lands at 7 inside the square interval.

## 4. Exact replay and scope

**Finite certificate.** The [standalone verifier](../../scripts/phase52_de_e_pi_stoneham_astra.py) uses the Python standard library. Run from the repository root with either command.

~~~sh
python -I -B scripts/phase52_de_e_pi_stoneham_astra.py
python -I -B -O scripts/phase52_de_e_pi_stoneham_astra.py
~~~

On Windows with CPython 3.13.13, both invocations exited zero with empty stderr and identical 323-byte ASCII stdout (explicit LF line endings). SHA-256 of the script was 06df8bc0f2baea6a9774426e078ba1a112b0cb9b1119525e357d86a130102c20 before and after replay. SHA-256 of complete stdout was 0fd8b1b126a8c0984d144e79ac62d9d36acd733334fc359ec66b1c59cf0c1527.

- Stoneham checks compare direct modular powers with the independently expanded \(p\)-adic Taylor polynomial. They use \(p=3,\ h=(1,-2,3),(1,-1)\) and \(p=2,\ h=1\), degrees 2–4, both parities, nine class representatives, and five arguments including a negative argument translated by a full period in the direct formula. All 810 values agree. All 486 mixed differences agree with the leading-coefficient formula, including 324 nonzero and 162 zero differences.
- Euler checks cover all 4,200 positive-even-denominator, odd-numerator pairs selected by \(3\le k\le170\), odd \(-9\le a,b\le9\). They check the signed columns and the half-integer error against both endpoints of a factorial enclosure. All 168 half-unit candidates pass the dyadic exclusion or its small exceptions. The certified 2,048-bit prefix gives 1,004 consecutive-run triples and seven complete dyadic shell identities.
- The joint \(\pi\) check takes \(s=32\) and all 192 nonzero reduced \(|u|\le1\) with \(b\le17\). For each \(1\le d\le17\) it excludes *all* integer \(c\) by testing the endpoints of the one possible interval for \(c\); 3,264 tests. The zero pair admits an intersection. This finite result does not use the unknown constant in (3).
- The script audits its own AST for true division, assertions and float or complex literals (and independent external AST review in `r1-q1l1de-review-opus.md` confirmed zero `float`/`complex` calls or float-returning `math` functions). Its mathematical operations use integers and exact fractions.

**Proof review.** Self-review checked the parity and sign of both Padé coordinates, reduction of even nearest numerators, the unit-coefficient compactness argument for varying derivative orders, losses from the factorial and differencing shifts, the clipping of rows and words at both kinds of boundary, and cancellation of factors when estimating the moving rational height. The exact checks exercise the corresponding finite identities. The universal estimates rely on the proofs in §§1–3. Cross-model review is not independent human peer review. No classical benchmark status changes follow.
