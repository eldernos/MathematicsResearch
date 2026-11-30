# Phase 28 Track A — Intrinsic classifications of Lambert expansions

Write \(E(2^k)=\sum_{m\ge1}\tau(m)2^{-km}\), \(E_{\mathrm{odd}}(2^k)=\sum_{m\ge1}\tau(m/2^{v_2(m)})2^{-km}\), \(E_+(2^k)=\sum_{m\ge1}(1-v_2(m))\tau(m/2^{v_2(m)})2^{-km}\), and \(E^*(2^k)=\sum_{m\ge1}2^{\omega(m)}2^{-km}\). Here \(\omega\) counts distinct prime factors and \(\tau\) counts positive divisors. Logarithms are natural unless a base is displayed. The proportion of ones in the first \(N\) binary digits is \(f_{1,N}\), and \(D^\pm\) are the upper and lower limits of orbit discrepancy.

**Evidence and scope.** The derivations below are **Paper proofs**, with external dependencies named at the point of use. A1 (dyadic-scale simple nonnormality) and A2 use Tao–Teräväinen's quantitative correlation preprint (`arXiv:2512.01739v2`, April 2026, unrefereed) as an **External input**; the all-prefix bound in A1 uses only published textbook sieves via repaired GF-65 E3.1. A3 has a separate **Conditional** statement for \(E_+(8)\). A5 strictly separates zero-external-input moving windows, self-contained algebraic divided-difference bounds with Shiu (1980, Theorem 1), and published large-square external inputs (Huxley–Sargos 1995; Filaseta–Trifonov 1992/1996). A6 separates zero-external-input base-\(b\) simple nonnormality and finite-state \((p,q)\) carry automata from the published sieve/Dirichlet/Halász inputs used for \(D^+<1\) and \(D^-(b^k)\to1\). The companion script [`scripts/phase28_lambert_intrinsic.py`](../../scripts/phase28_lambert_intrinsic.py) provides **Finite certificates** (21,433 zero-float checks: 21,329 `[exact]` + 104 `[encl]`, AST and tokenizer audited). No benchmark status in `BC-01`–`BC-50` changes here. Cross-model review is not independent human peer review. [GF-65](../phase27/lambert-frontier-continuation.md) · [Audit 5](reviews/audit-5-gf65-lambert.md) · [Audit 4](reviews/audit-4-gf64-g31a.md) · [GF-51 and GF-52](../phase26/mesoscopic-carry-correlations.md)

## A1. Simple nonnormality of \(E^*(4)\)

**Paper proof with External input (Tao–Teräväinen, `arXiv:2512.01739v2`, April 2026 unrefereed preprint, Theorem 3.1(ii), plus GF-51 C3.1 3-D Fundamental Lemma).** There is a natural-density-one set of dyadic exponents \(j\) on which, for \(x=2^j\), \(I=(x/2,x]\) and \(L=\log\log x\),

~~~math
\frac{1}{|I|}\sum_{1\le d\le\sqrt L}\#\{n\in I:\omega(n+d)-\omega(n)=2d\}
\longrightarrow c_*=\frac{1}{2\sqrt\pi}\int_0^1 e^{-u^2}\,du .
~~~

Consequently **\(E^*(4)\) is simply nonnormal in base two**, with a fixed deficit below \(1/2\) on the binary prefix scales \(2x\). The cited correlation theorem has no conjectural hypotheses, though this deduction depends on an **External input (unrefereed preprint `arXiv:2512.01739v2`)** and is kept strictly separate from the unconditional all-prefix bound below (which uses only published textbook sieves). [Tao–Teräväinen `arXiv:2512.01739v2`, Theorem 3.1 and §4.1](https://arxiv.org/html/2512.01739v2#S3) · [GF-65 E3.2](../phase27/lambert-frontier-continuation.md#22-weaker-averaged-single-subsequence-sufficient-llb-criterion-and-parity-blind-structural-diagnosis)

### Ordinary correlation at high frequencies

Work with starting endpoints \(y\in[\sqrt X,X]\) and write \(L_0=\log\log X\). On \((y,2y]\), \(\log\log(2y)=L_0+O(1)\). For \(L_0^{-1/3}\le|\theta|\le\pi\), apply Theorem 3.1(ii) of `arXiv:2512.01739v2` with \(g_1(n)=e^{-i\theta\omega(n)}\), \(g_2(n)=e^{i\theta\omega(n)}\), and \(\mathcal L=L_0^A\) for a fixed \(A\) chosen below. The functions are multiplicative and have modulus one.

The pretentious distance in (3.3) is \(\gg L_0^{1/3}\) uniformly in this range. Use the prime-sum estimates in §4.1 of the cited preprint. For a nonprincipal \(\chi\), or for a principal \(\chi\) with \(|t|\ge2L_0\), its estimate on \([\exp((\log X)^{3/4}),X]\) gives a twisted reciprocal-prime sum \(O(1)\) against reciprocal mass \(\asymp L_0\). These estimates cover the conductor and \(t\) ranges of (3.3). For a principal character and \((\log X)^{-1/2}\le |t|<2L_0\), the paper uses \([\exp((\log X)^{1/2}),X^2]\) with the same conclusion. For smaller \(|t|\), use \((\log X)^{1/125}<p\le\exp((\log X)^{1/4})\). The character is principal there and \(|t|\log p\ll(\log X)^{-1/4}=o(L_0^{-1/3})\), so the real-part deficit \(1-\cos(\theta-t\log p)\) per prime is \(\gg\theta^2\). Its reciprocal-prime sum is \(\gg\theta^2L_0\ge L_0^{1/3}\) up to a constant. This verifies the changed frequency cutoff directly. The same reasoning works when the functions are modified at higher prime powers while preserving their prime values.

The exceptional set is common to all shifts \(0<|d|\le100L_0\), since \(100L_0\ll\mathcal L^c\). Use a frequency mesh of spacing at most \(L_0^{-10}\) on the high arcs and take \(Ac>30\). The union of the mesh exceptional sets has logarithmic measure \(O(\log X\,L_0^{10-Ac})\). The normalized correlation is Lipschitz in \(\theta\) with constant \(O(L_0)\) by the first moment of \(\omega\). For bounded summands it changes by \(O(|\log(y'/y)|+1/y)\) when the starting endpoint moves. For each dyadic \(y_0\in[\sqrt X,X]\), take a one-sided log-interval of length \(L_0^{-5}\) abutting it and lying in the scale range. These intervals are disjoint. If the interval contains a scale outside the mesh exceptional union, all the correlations at \(y_0\) are \(O(L_0^{-5})\). The remaining dyadic endpoints number \(O(\log X\,L_0^{15-Ac})=o(\log X)\). Applying the count to exponent bands \([J/2,J]\), \([J/4,J/2]\), and so on yields natural density one. This estimate covers the bulk and both sides of the parity point.

### Low frequencies and Fourier inversion

For \(|\theta|\le L_0^{-1/3}\), set \(z=X^{1/L_0^2}\). Replacing \(\omega(n)\) by \(\sum_{p\le z}1_{p\mid n}\) costs \(O(|\theta|\log L_0)\) in the normalized characteristic function. Mertens gives \(O(\log L_0)\) for the omitted reciprocal-prime mass, and the total counting error from one rounding per omitted prime is \(O(\pi(2y+d))=o(y)\) on the translated intervals. Each retained prime dividing \(d\) cancels. The other primes have two disjoint residue classes with phases \(e^{i\theta}\) and \(e^{-i\theta}\).

The truncated arithmetic product agrees in mean with the independent CRT product up to \(O(L_0^{-B})\) for any fixed \(B\). To see this, write each factor as \(1+u_p\) and expand through degree \(r-1\), where \(r=\lceil10L_0\rceil\). Successive expansion in a fixed prime order bounds the remainder by the degree-\(r\) elementary symmetric sum in \(|u_p|\), since each unexpanded factor has modulus one. For a selection of \(r\) primes the empirical mean differs from the CRT mean by at most \(2^r|\theta|^r/y\). The total counting error, including lower degrees, is \(X^{-1/2+o(1)}\), since \((2z)^r=X^{o(1)}\). The model remainder is at most \((2|\theta|\sum_{p\le z}1/p)^r/r!\), which decays faster than any fixed inverse power of \(L_0\).

The independent characteristic function is

~~~math
\prod_{\substack{p\le z\\p\nmid d}}\left(1-\frac{2(1-\cos\theta)}{p}\right).
~~~

Its logarithm is \(-L_0\theta^2+O(\theta^2\log L_0+L_0\theta^4)\). The prime divisors of \(d\) remove at most \(O(\log L_0)\) of reciprocal mass. A Gaussian envelope \(e^{-cL_0\theta^2}\) bounds both the product and the interpolants to \(e^{-L_0\theta^2}\). Integrating the logarithm error with this envelope costs \(O(L_0^{-3/2}\log L_0)\). The earlier replacement error contributes \(O(L_0^{-2/3}\log L_0)\), and extending the Gaussian integral to the real line costs a superpolynomially small error. Fourier inversion now gives, on the good dyadic scales, uniformly for \(0<|d|\le100L_0\) and integral \(h\),

~~~math
\frac{\#\{y<n\le2y:\omega(n+d)-\omega(n)=h\}}{y}
=\frac{e^{-h^2/(4L_0)}}{2\sqrt{\pi L_0}}+O(L_0^{-2/3}\log L_0).
~~~

Changing the variance parameter from \(L_0\) to \(\log\log(2y)\) changes this Gaussian uniformly by \(O(L_0^{-3/2})\). With \(h=2d\), summing through \(\lfloor\sqrt L\rfloor\) gives the Riemann sum for \(c_*\), with total error \(O(L^{-1/6}\log L)=o(1)\). The intermediate arc \(C/\sqrt L<|\theta|\le L^{-1/3}\) contributes a Gaussian tail plus the vanishing summed replacement error. The Gaussian tail tends to zero with \(C\). The inequality \(e^{-u^2}\ge1-u^2\) and \(\sqrt\pi<2\) certify \(c_*>1/6\), and alternating Taylor series plus `pi_encl` certify \(c_*\in[0.210675,0.210676]\).

### From collisions to digits

Use GF-51 C3.1, which uses a three-dimensional upper sieve, and write \(C_{\mathrm{tri}}\) for its absolute constant. If \(Y(n)\) counts the successful positive shifts through \(\sqrt L\), then \(\mathbb E_I[Y^2]\le\mathbb E_I[Y]+C_{\mathrm{tri}}\). Cauchy–Schwarz gives \(\Pr_I(Y>0)\ge c_*^2/(c_*+C_{\mathrm{tri}})-o(1)\) on the good scales. Trim the top \(\lfloor\sqrt L\rfloor\) sources so the counted partners lie in \(I\). At a column \(q=2n-\omega(n)\), the greatest source index cannot have a greater counted partner. Thus at most \((r_q-1)_+\) sources are charged there for arrival multiplicity \(r_q\). The incoming carry is at least \(\lfloor r_q/2\rfloor\ge(r_q-1)_+/2\). GF-41's prefix identity includes the terminal carry \(O(\log N)\), and gives

~~~math
\limsup_{\substack{x=2^j\to\infty\\j\ {\rm good}}} f_{1,2x}(E^*(4);2)
\le\frac12-\frac{c_*^2}{8(c_*+C_{\mathrm{tri}})} .
~~~

**All-prefix bound (Paper proof + Finite certificate, using ONLY repaired GF-65 E3.1 — NO preprint input).** There exists an explicit \(c>0\) such that for every sufficiently large \(N\),

~~~math
f_{1,N}(E^*(4);2)\le\frac12-\frac{c}{(\log N)^6}.
~~~

Indeed, repaired E3.1 (6-D Selberg upper-bound sieve and Fundamental Lemma at trivial polynomial level \(\theta=1\), Audit 5) supplies \(\gg N/(\log N)^6\) progression parameters \(t\) with pairwise disjoint six-source tuples inside \([1,\lfloor N/2\rfloor]\), each containing at least one collision pair \(q(m+30i)=q(m+30j)\in[1,N]\). Distinct parameters have disjoint source sets. A column containing \(s\) disjoint pairs receives at least \(2s\) arrivals, contributing at least \(\lfloor 2s/2\rfloor=s\) to the carry sum \(K^*(N)\). Summing over \(1\le q\le N\) gives \(K^*(N)\gg N/(\log N)^6\), and GF-41 Theorem 4.1(a) (\(f_{1,N}=1/2-K^*(N)/N+O(\log N/N)\)) absorbs \(O(\log N/N)\) to yield the stated all-prefix deficit. [GF-51 C3.1](../phase26/mesoscopic-carry-correlations.md#21-unconditional-proof-of-pubc-in-gf-41-theorem-43) · [GF-41 4.1](../phase25/e4-carry-correlations.md) · [Audit 5, E3.1–E3.2](reviews/audit-5-gf65-lambert.md)

### Scope of the correlation inputs

**Paper proof of two limitations.** A bounded sequence equal to \((-1)^j\) on \((2^j,2^{j+1}]\) has signed logarithmic mean tending to zero, as the reciprocal mass of each block is \(\log 2+O(2^{-j})\) (certified on dyadic blocks \(1\le j\le8\) in the script). Every ordinary dyadic mean has absolute value one. The proposed nonnegative scale-statistic argument would apply to an average of absolute ordinary correlations or their squares if either bound were supplied. The signed logarithmic estimate alone cannot do this.

MRT Theorem 1.6, (1-11), applies to \(e^{i\theta\omega}\) by the same pretentious estimate. A difference of two endpoint sums gives the dyadic interval. For bounded shift weights its rate on the high frequencies is \(O(H\log\log H/\log H)\) for the unnormalized sum over \(H\) shifts. On a parity arc of width \(O(1/H)\) this integrates to \(o(1)\). The rate on the bulk gives no \(o(1)\) bound on the integral. The Dirichlet kernel cannot be factored away from the shifted phases. Cauchy–Schwarz over the source index followed by full-circle Parseval gives exactly the sum of squared shift weights plus the off-diagonal weights of shifted-source collisions. For unit weights the resulting square-root bound is at least \(\sqrt H\) even when all off-diagonal indicators vanish. This identifies the loss in that norm argument.

**External input audit.** Tao's logarithmic Elliott theorem concerns signed reciprocal-weighted correlations of fixed affine forms. Helfgott–Radziwiłł and Pilatte give stronger quantitative logarithmic estimates in the Liouville setting. Liouville uses \(\Omega\) with multiplicity, whereas the parity point here uses \((-1)^\omega\). Tao–Teräväinen's 2019 structure theorem describes logarithmically averaged correlations. Their 2026 quantitative preprint (`arXiv:2512.01739v2`, unrefereed) supplies ordinary dyadic interval averages directly, with shifts bounded by a power of the saving parameter. Andreevski's stated joint local limit theorem treats consecutive inputs, with a remark about fixed shifts. In that paper the logarithmic weight measures the exceptional scale set for ordinary prefix counts. A fixed-shift law or unquantified cancellation alone gives no control of the growing shift sum. The September 2026 ordinary-correlation preprint's qualitative complex Elliott conclusion is unnecessary here. [Tao](https://arxiv.org/abs/1509.05422) · [MRT](https://msp.org/ant/2015/9-9/ant-v9-n9-p04-p.pdf) · [Helfgott–Radziwiłł](https://arxiv.org/abs/2103.06853) · [Pilatte](https://arxiv.org/abs/2310.19357) · [Tao–Teräväinen, structure theorem](https://arxiv.org/abs/1708.02610) · [Andreevski](https://arxiv.org/html/2610.28328) · [Ordinary two-point correlations preprint](https://github.com/openai/math/tree/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026)

**Open.** A fixed positive simple-normality deficit on every sufficiently large prefix, and an unconditional proof of \(E^*(4)\) simple nonnormality relying solely on peer-reviewed literature.

## A2. Arithmetic marked lattice pair laws for \(E(4)\) and \(E(2)\)

**Paper proof with External input (Tao–Teräväinen, `arXiv:2512.01739v2`, April 2026 unrefereed preprint, Theorem 3.1(ii)).** Write \(\tau(m)=2^{V(m)}U(m)\) with \(U\) odd. Fix a power of two \(Q\) and odd residues \(r,s\bmod Q\). The same ordinary dyadic-scale argument gives

~~~math
\frac{\#\{y<n\le2y:U(n)\equiv r,\ U(n+d)\equiv s,\ V(n+d)-V(n)=h\}}{y}
=\rho_d(r,s)\frac{e^{-h^2/(4L)}}{2\sqrt{\pi L}}+O_Q(L^{-2/3}\log L),
~~~

uniformly in \(0<|d|\le100L-O(1)\) and integers \(h\). The joint density \(\rho_d(r,s)\) uses independent random \(p\)-adic integers across primes and the same integer at \(n\) and its translate at \(n+d\) at each individual prime.

For high frequencies use \(\chi(U(n))e^{i\theta V(n)}\), where \(\chi\) is a character modulo \(Q\). It is multiplicative with prime value \(e^{i\theta}\). Take the mesh exceptional union over the finitely many character pairs. One may restrict to a fixed progression by the \(W,b\) clause in (3.4). For low frequencies the first-moment error for replacing \(V\) by the small prime count stays \(O(|\theta|\log L)\), since \(\sum_{p,e\ge2}e/p^e<\infty\) and \(v_2(e+1)\le e\). This estimate applies with the original bounded character weights.

Write \(\chi(U)=1*h_0\), where \(h_0(p)=0\) and \(|h_0(p^e)|\le2\) for \(e\ge2\). Truncate the divisor expansion at \(D_0=L^{40}\). The discarded divisor sum has squared mean \(O(D_0^{-1/4})\), uniformly also on the shifted intervals. Bound multiples of a least common multiple by \(O(y/\operatorname{lcm}(a,b))\) and use the convergent double Euler product for \(\sum_{a,b}|h_0(a)h_0(b)|a^{1/4}/\operatorname{lcm}(a,b)\). The local series beyond the constant is \(O(p^{-3/2})\) by grouping exponents by their maximum. Cauchy–Schwarz handles replacing both character weights by these truncated expansions.

For a compatible pair \(a\mid n,\ b\mid n+d\), remove the primes dividing \(ab\) from the truncated prime difference, at a cost \(O(\log L)\) in its value. The integrated error is summed with weights \(|h_0(a)h_0(b)|/\operatorname{lcm}(a,b)\), whose sum is bounded uniformly. Use the two respective divisor expansion coefficients for different characters. Counting errors from the polynomially many divisor pairs and the prime expansion are \(X^{-1/2+o(1)}\). CRT for the retained primes gives the same Gaussian, times \(1/\operatorname{lcm}(a,b)\) if \(\gcd(a,b)\mid d\), and zero otherwise. Letting \(D_0\to\infty\) in the absolutely convergent joint density and applying character orthogonality yields \(\rho_d\). A fixed arithmetic restriction on the first or second source can be included by adding its congruence to this CRT calculation.

Let \(N_{j,r}\) count sources \(m\) with \(km-V(m)=j\) and \(U(m)\equiv r\bmod Q\). For each fixed column separation \(h\), the ordered distinct-source second factorial moment along a common sequence of binary prefixes \(N=k\,2^j\) converges to \(\nu(r)\nu(s)/k^2\), where \(\nu(r)=\operatorname{dens}\{m:U(m)\equiv r\bmod Q\}\). The distinct-source restriction removes the self-source contribution when \(h=0\).

Indeed, set the difference equal to \(kd-h\) and sum both signs of \(d\). For \(|d|\le L^{3/5}\) the summed local limit error is \(o(1)\). For \(L^{3/5}<|d|\le100L-O(1)\), the eighth centered moments of \(V\) are \(O(L^4)\), so the union bound is \(O(L^4\sum_{d>L^{3/5}}d^{-8})=o(1)\). To obtain the moment estimate, truncate the prime sum at \(y^{1/20}\), expand the eighth centered moment by CRT, and use the bounded number of larger prime factors. The difference \(V-\omega\) has bounded eighth absolute moment by comparison with the logarithm of the squarefull part, using \(\sum_{u\ {\rm squarefull}}(\log u)^8/u<\infty\). For larger shifts at least one endpoint has \(V>40L\) for large \(y\). All possible partners are within \(O(\log y)\). Since \(2^V\le\tau\) and the mean of \(\tau\) is \(O(\log y)\), these endpoints contribute \(o(y)\) pairs even after accounting for all partners.

For fixed truncations of the mark expansions, \(\rho_d\) is periodic in \(d\). Each residue class gets its uniform share of the Gaussian Riemann sum, whose total mass is \(1/k\). Over the shift period the two marks become independent. The absolute Euler-product bound makes the density errors uniform as the truncation is removed. To pass to whole prefixes, choose dyadic endpoints with an increasing number of consecutive good intervals below them, by density one and a diagonal choice. The earlier source indices contribute \(O(2^{-K}N)\) when only the last \(K\) blocks are retained, by GF-65 E4.3(1). Pairs straddling the prefix boundary cost \(O((\log N)^2)\) because the displacement is \(O(\log N)\). Converting source length to column length gives the second factor \(1/k\).

The certificate verifies the exact mod-27 valuation-two example (\(v_3(n)=2\)): marginal density \(2/27\), shift-one pair density \(0\), and shift-averaged pair density \(4/729=(2/27)^2\) over a complete shift period. A single arithmetic source also cannot occupy both adjacent columns. These identities identify the distinction between conditional arithmetic source classes and independently assigned marks at a fixed source shift.

**Open.** The formula gives all order-two marked factorial terms, including adjacent columns. GF-65's adjacent-column majorant for \(E(4)\) is nonlinear in the residue sums and its established Bonferroni route needs total order six. The corresponding route for \(E(2)\) needs order forty-five. The two-point external input does not give simultaneous local limits at those higher orders. The pair limit establishes neither simple-nonnormality criterion. [GF-51 C1](../phase26/mesoscopic-carry-correlations.md#1-tracks-c1--c2-e4-and-e2-mesoscopic-arrival-correlations-and-exact-momentfourier-thresholds) · [GF-65 E4](../phase27/lambert-frontier-continuation.md)

## A3. Signed carries and the \(k=16\) threshold

**Paper proof and Finite certificate, with External input (the audited two-dimensional Selberg upper sieve).** For every \(k\ge16\),

~~~math
0<D^-(E_+(2^k);2)\le D^+(E_+(2^k);2)<1,\qquad E_+(2^k)\notin K_2,
~~~

slashing GF-65 E5.2's unconditional threshold from \(k_0=17\) down to **\(k_0=16\)**, with certified \(k_{\mathrm{req}}\le 15.954841<16\) and pre-limit discrepancy gap \(1-D^+(E_+(2^{16});2)\ge 0.000011882>0\).

Use the signed displaced columns \(C(n)\), nearest carries \(q_n\), signed digits \(a'_n\), and \(A_N=\sum_{n\le N}|a'_n|\) of GF-65 E5.1. Let \(\Delta_n=|C(n)|+|q_n|-|C(n)+q_n|\ge0\). An odd center followed by \(R\) empty columns contributes the prize \(2^{R+1}-1\) in the signed carry inequality. Give it a bonus of two when its absolute odd coefficient is \(1\bmod 4\) and its predecessor column is even. This extends the original unit bonus. In the case all signed digits on the run and at its predecessor vanish, \(q_{n-1}\) is even. If \(C(n)=s(4a+1)\) with \(s=\pm1\), then \(q_n=2q_{n-1}-C(n)\equiv-s\bmod4\). For \(|q_n|=1\) the opposite sign gives \(2q_{n-1}=C(n)+q_n=4sa\) and hence \(\Delta_n=(4a+1)+1-4a=2\). Otherwise \(|q_n|\ge3\), supplying the two extra points even for \(R=0\). The cases with a nonzero signed digit are covered by the same coefficients as E5.1. The total factor on \(A_N\) stays eight for \(R\le1\). The script exhaustively verifies all \(7{,}200\) local cases across odd arrivals in \([-23,23]\), carries in \([-12,12]\), digits in \(\{-1,0,1\}\), and run lengths \(0\le R\le3\).

The full prize at a solitary center is \(3+2I\), where \(I\) is the bonus-class indicator. Charges of \(2I,3+2I,2\) at lags \(-1,0,+1\) account for other good sources. For later insertions into this good configuration a bad column costs at most **five** (down from GF-65 E5.2's seven), including simultaneous damage to a forward interval and a predecessor bonus: each bad column destroys at most one center unit \(+1\), at most one forward continuation \(+2\) (either its own if it is an occupied center, or its left neighbor's if it is empty), and at most one predecessor bonus \(+2\) (either its own if it is an occupied center, or its right neighbor's if it is empty, since an odd center already prevents an even-predecessor bonus at its successor). Even without invoking the odd-predecessor exclusion, an occupied center with an occupied successor already has \(R=0\) and prize at most \(3\), again capping the total at \(3+2=5\). All forward intervals are disjoint and each predecessor belongs to only one considered center. This bound holds for either sign and for repeated insertions, by charging the losses of the original prize components once. Columns where oppositely signed arrivals cancel are already represented by the smaller absolute mass in the conservation identity. The argument can discard that extra saving without changing the bound.

Let \(s=3/4\) be active source density and \(\delta\) the bonus-class density. Use the E5.2 audited good set (\(u=23/2\), \(\alpha=12/25\), \(B=4\), 64 shells) and its bounds \(b\) for the bad fraction within a fixed small-prime class and \(F=(2B-1)\mathrm{eff}_{\sigma_2}=7\,\mathrm{eff}_{\sigma_2}\) for its pair constant. The all-scale collision loss for the original good sources is at most \(s(5s+4\delta)F/k\) per source index. The good prizes before loss give \((3s+2\delta)(1-b)\), and bad sources cost at most \(5sb\). The pair estimate applies with independent finite small-prime restrictions on both endpoints, taking their density product after averaging shifts as in Audit 5. In particular it applies with each sign separately. The two signs are already reflected in \(s\) and \(\delta\). A further unconditional credit for opposite signs would require a lower bound on the matched opposite-sign pairs on every scale.

For the extra gain, split selected odd parts of absolute value \(U\) into their nonadjacent form of weight \(w_\pm(U)\). Keep the bottom unit \(s_0=\pm1\) in its original column and keep only the original prize and bonus eligibility (noting \(|s_0|=1\equiv1\pmod4\) preserves both parity and the \(1\bmod4\) bonus). Each of the other \(w_\pm(U)-1\) digits moves left by a fixed distance \(\Delta_i\ge2\). It cannot affect the retained prize of its own parent at lags \(-1,0,+1\). For a good parent in a given fixed valuation class, its moved digit can affect other good-parent prizes only through one of the three pair conditions at shifted lags \(-\Delta_i+1,-\Delta_i,-\Delta_i-1\). The same sieve bound applies for each fixed distance. For the weighted lags the target density factor sums to \(9\delta+5(s-\delta)=5s+4\delta\). An extra digit from a bad parent costs at most five. Thus a charge per detached digit of

~~~math
c_{\rm det}(k)=5b+\frac{(5s+4s)F}{k}=5b+\frac{27\cdot 7\,\mathrm{eff}_{\sigma_2}}{4k}
~~~

is sufficient after averaging, using \(\delta\le s=3/4\) in this charge alone. The eligible recoding set is the finite union of valuation patterns at primes \(p\le19\) (capped at \(U\le4096\)) with squarefreeness above \(19\). In the sieve this is approximated by restrictions at primes up to the small-prime cutoff \(p_1\), with the omitted square-error vanishing as \(p_1\to\infty\). For each such pattern a fixed detached digit has the same offsets and the same modulus restriction. The bottom digits preserve the represented real, hence also \(A_N\). The contribution to the absolute column-mass upper bound decreases by at least \(U-w_\pm(U)\) per recoding when calculated against the sum of individual masses. The accepted patterns give total net gain \(S\) at least the certified sum of the positive parts of \(U-w_\pm(U)-c_{\rm det}(16)(w_\pm(U)-1)\). Since \(c_{\rm det}(k)\) decreases with \(k\), the charge remains valid for all \(k\ge16\).

Inserting the four contributions into the conservation inequality gives

~~~math
1-D^+\ge
\frac{(3s+2\delta)(1-b)-5sb-C_{U,+}+S-s(5s+4\delta)F/k}{32k}
~~~

when the displayed margin is positive and below the discrepancy transfer's fixed cap \(1/4\). Here \(C_{U,+}\) is the mean absolute odd part. The margin is strictly increasing in \(\delta\) (verified via \(2(1-b)-21\,\mathrm{eff}_{\sigma_2}/k>0\) at \(k=16\)) and in \(k\) on \(k\ge16\), validating the certified lower enclosure on \(\delta\). Boundary losses are \(o(N)\), since the displacements are \(O(\log N)\) and the individual masses are \(N^{o(1)}\). The same transfer gives positive lower frequency of each transition word (`01` and `10`), which excludes \(K_2\). The independent lower discrepancy comes from GF-40 3.2.

**Certified A3 thresholds (`scripts/phase28_lambert_intrinsic.py`):**

- *Worst-case detachment (charge \(5\) per detached digit, \(6w_\pm-5\)), unit bonus class (\(|U_+|=1\), \(\delta\ge0.593055\)):* \(k_{\mathrm{req}}\le 16.270559\), certifying \(k\ge17\) with gap at \(k=17\) \(\ge 0.000164216\).
- *Worst-case detachment, extended \(|U_+|\equiv1\pmod4\) bonus class (\(\delta\ge0.616408\)):* \(k_{\mathrm{req}}\le 16.165428\), certifying \(k\ge17\) with gap at \(k=17\) \(\ge 0.000191991\).
- *Good-parent detachment with \(|U_+|\equiv1\pmod4\) bonus class at \(k=16\):* \(c_{\mathrm{det}}(16)\le 3.240079\), recoding saving \(S\ge 0.078034\), \(k_{\mathrm{req}}\le 15.954841<16\), and certified gap \(1-D^+(E_+(2^{16});2)\ge 0.000011882>0\) (\(<1/4\)), establishing **\(k_0=16\)** unconditionally for all \(k\ge16\).

[Audit 5, E5.2](reviews/audit-5-gf65-lambert.md#e52--signed-carry-shell-constants-and-k_017) · [GF-51 C4.1](../phase26/mesoscopic-carry-correlations.md#31-exact-signed-carry-conservation-and-exponential-carry-growth-lemma) · [GF-40 3.2](../phase24/classical-constants-and-joint-numerators.md#32-minimized-4-state-naf-automaton-and-unconditional-nonnormality-of-e_2k-k-ge-3)

**Conditional (\(E_+(8)\) at \(k=3\)).** Keep the original unit/nonunit partition to apply the GF-65 E5.2 hypothesis unchanged. Charge at most five to every detached digit and use the full incoming good population, since the hypothesis bounds collisions for all original active sources. Since \(C_{U,+}-S>3/8\), the threshold \(4(\frac94+2\delta-C_{U,+}+S)/(\frac{15}{4}+4\delta)\) is increasing in \(\delta\). The script certifies:

- *Unit partition (original E5.2 hypothesis):* **\(C<1.480198\)** (widened from GF-65's \(1.46042\)) implies \(D^+(E_+(8);2)<1\) and \(E_+(8)\notin K_2\).
- *Extended \(|U_+|\equiv1\pmod4\) partition (under the corresponding pair hypothesis for \(\{|U_+|\equiv1\pmod4\}\) and its active complement):* **\(C<1.488010\)** implies \(D^+(E_+(8);2)<1\) and \(E_+(8)\notin K_2\).

For forward lengths two and three the same local bonus proof applies. A collision at the \(j\)-th forward position for a run cap \(t\) costs at most \(2^{t+1}-2^j\), and the center costs \(2^{t+1}-1+2I\). Including the predecessor, the sum of lag charges is \(t2^{t+1}+1+4I\). With a common unweighted per-lag bound these extra charges consume the larger isolated prizes. The \(k=16\) calculation uses cap one and treats the recoded sources at their actual shifted lags.

**Open.** The source separation arguments here do not give an all-scale lower bound on opposite-sign cancellations at \(k=3\), or a base-128 simple-nonnormality criterion that clears its numerical margin. An exact position-sensitive variant of GF-65 E5.3 would minimize using signed weights \(c_{j,+},c_{j,-}\) at position \(j\bmod7\), with the same two carry states. The normal-floor problem is the finite linear program assigning path probabilities to each of the 128 words, with fixed uniform word marginal and balanced carry flux across the block boundary. The arithmetic upper estimate would require an actual signed representation with the resulting average cost. The constant-in-position subspace is exactly the one-parameter theorem of GF-65 E5.3. That theorem's obstruction remains in force for termwise costs on this subspace.

## A4. Positive lower word frequencies

**Paper proof and Finite certificate, with External input (the audited two-dimensional Selberg upper sieve).** The revised isolation estimate uses wider sets of eligible sources (all finite prime-valuation patterns up to \(p\le19\) realizing the target odd part, rather than a single planted prime power) and a tail bound restricted to separated target columns. Write \(s=1\) for either positive divisor family and \(s=3/4\) for the signed family. Let \(\delta\) be the density of the target source class, \(a\) the number of left columns to clear, \(J\) the forward clearance, \(T_0>0\) the tolerated scaled tail, \(b\) the conditional bad fraction, and \(F=(2B-1)\mathrm{eff}_{\sigma_2}\). Use \(J\ge a\). After removing interactions among good sources, the surviving targets are at distances at least \(J+1\) from each other. Each bad source intersects at most \(1+\lfloor(a+J)/(J+1)\rfloor=2\) of their isolation windows. The collision estimate charges \(\delta s(a+J+1)F/k\) per source index.

For a fixed future arrival column \(v\), the weights of all surviving targets \(n<v-J\) in its scaled tail sum to at most

~~~math
\frac{2^{-J-1}}{1-2^{-J-1}} .
~~~

This follows by ordering the targets behind \(v\), using separation \(J+1\), and summing a geometric progression. Columns above the digit-prefix boundary plus \(J\) give \(o(N)\) by the boundary argument of Audit 5. Taking absolute masses and using Markov's inequality at \(T_0\) yields

~~~math
\liminf_N\frac{\#_w(N)}N
\ge \frac1k\left[
\delta\left(1-b-\frac{s(a+J+1)F}{k}\right)
-2sb-\frac{2^{-J-1}C_U}{(1-2^{-J-1})T_0}
\right].
~~~

For a positive series and a nonzero binary word of length \(\ell\), write its integer value as \(W2^t\), with odd \(W\). Use any source of odd part \(W\). A cleared left side makes its other contributions a multiple of \(2^{\ell-t}\) in units of the center column. A nonnegative tail below \(2^{-t}\) then preserves the \(\ell\) desired bits after scaling by \(2^t\). This gives \(a=\ell-t-1\) and \(T_0=2^{-t}\). For the signed series use a positive odd source with odd part \(W=2\operatorname{val}_2(w)+1\) (density \(\frac12\Pr(U_{\mathrm{odd}}=W)\)). Clearing \(a=\ell\) left columns and requiring \(|\eta|<1\) leaves the word in the block immediately above the bottom guard bit, since \(\lfloor W+\eta\rfloor\in\{W-1,W\}\). This works for words with leading zeroes and for both tail signs. The script verifies \(5{,}580\) signed guard cases and \(336\) positive-series cases.

The target set uses every valuation pattern in the finite certificate (\(p\le19\), odd part \(\le128\)) that yields the specified odd part, together with squarefreeness above \(19\). For \(E_{\mathrm{odd}}\) the two-adic exponent is unrestricted. For \(E\) its contribution to the odd part is included, and for \(E_+\) the positive source is restricted to odd \(m\). The exact density of each selected pattern is its product of geometric prime-valuation probabilities times the large-prime squarefree product. In applying the conditional smooth-product bound, truncate that last condition at the small-prime sieve cutoff, then let the cutoff tend to infinity. The script verifies that the larger-product Rankin error \(2\exp(-(11/4)u+\mathrm{Ein}(3))\) divided by the lower target density fits the \(10^{-8}\) allowance from Audit 5 for each parameter choice, and checks \(1-b-s(a+J+1)F/k_0>0\) so the main term is strictly increasing in \(\delta\). Positivity of the bracket at \(k_0\) guarantees positivity for every \(k\ge k_0\). [Audit 5, E2.2](reviews/audit-5-gf65-lambert.md#e22--positive-lower-word-densities)

**Certified A4 thresholds and lower word frequencies (compared against GF-65 E2.2: `010` slashed \(92\to55\) on \(E_{\mathrm{odd}}\) and \(98\to65\) on \(E\); `0110` slashed \(168\to123\) and \(176\to112\)):**

| Family | Word \(w\) | Parameters \((u,B,J)\) | Certified \(k_{\mathrm{req}}\) | Threshold \(k\ge k_0\) | \(\liminf \#_w(N)/N\) at \(k=k_0\) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| \(E_{\mathrm{odd}}(2^k)\) | `010` | \((11,4,3)\) | \(\le 54.9195\) | \(k\ge 55\) | \(\ge 0.0000155968012908\) |
| \(E_{\mathrm{odd}}(2^k)\) | `0110` | \((13,6,6)\) | \(\le 122.8963\) | \(k\ge 123\) | \(\ge 0.0000007310391944\) |
| \(E_{\mathrm{odd}}(2^k)\) | `101` | \((13,6,10)\) | \(\le 181.9097\) | \(k\ge 182\) | \(\ge 0.0000000199525171\) |
| \(E_{\mathrm{odd}}(2^k)\) | `0101` | \((13,6,10)\) | \(\le 195.9028\) | \(k\ge 196\) | \(\ge 0.0000000185273373\) |
| \(E_{\mathrm{odd}}(2^k)\) | `00101` | \((13,6,10)\) | \(\le 209.8958\) | \(k\ge 210\) | \(\ge 0.0000000172921815\) |
| \(E_{\mathrm{odd}}(2^k)\) | `1001` | \((13,6,11)\) | \(\le 217.4750\) | \(k\ge 218\) | \(\ge 0.0000000554723922\) |
| \(E_{\mathrm{odd}}(2^k)\) | `000101` | \((13,6,10)\) | \(\le 223.8889\) | \(k\ge 224\) | \(\ge 0.0000000162114201\) |
| \(E(2^k)\) | `010` | \((11,4,4)\) | \(\le 64.5841\) | \(k\ge 65\) | \(\ge 0.0000480663692967\) |
| \(E(2^k)\) | `0110` | \((11,4,7)\) | \(\le 111.3234\) | \(k\ge 112\) | \(\ge 0.0000083222336754\) |
| \(E(2^k)\) | `101` | \((13,6,8)\) | \(\le 145.1428\) | \(k\ge 146\) | \(\ge 0.0000011819643838\) |
| \(E(2^k)\) | `0101` | \((13,6,8)\) | \(\le 158.3376\) | \(k\ge 159\) | \(\ge 0.0000007701233140\) |
| \(E(2^k)\) | `1001` | \((13,6,9)\) | \(\le 166.6272\) | \(k\ge 167\) | \(\ge 0.0000002952295199\) |
| \(E(2^k)\) | `00101` | \((13,6,8)\) | \(\le 171.5324\) | \(k\ge 172\) | \(\ge 0.0000004645829569\) |
| \(E(2^k)\) | `000101` | \((13,6,8)\) | \(\le 184.7272\) | \(k\ge 185\) | \(\ge 0.0000002343011510\) |
| \(E_+(2^k)\) | `010` | \((13,6,11)\) | \(\le 168.3484\) | \(k\ge 169\) | \(\ge 0.0000000780486622\) |
| \(E_+(2^k)\) | `101` | \((19,11,21)\) | \(\le 420.4219\) | \(k\ge 421\) | \(\ge 0.0000000000160067\) |
| \(E_+(2^k)\) | `0110` | \((19,11,25)\) | \(\le 525.5851\) | \(k\ge 526\) | \(\ge 0.0000000000007815\) |

**Paper proof, elementary \(k=3\) bounds (zero external inputs).** For each of \(E(8)\), \(E_{\mathrm{odd}}(8)\), and \(E^*(8)\), a pair of positions fails to be `00` only if at least one of the two digits is one. Thus the lower frequency of `00` is at least \(1-2C_{\rm pop}/3\). Using the certified popcount upper enclosures and \(C_{\rm pop}=1\) for \(E^*\) gives:

- \(E_{\mathrm{odd}}(8)\): \(\liminf \#_{\mathtt{00}}(N)/N\ge 0.214973\);
- \(E^*(8)\): \(\liminf \#_{\mathtt{00}}(N)/N\ge 1/3\ge 0.333333\);
- \(E(8)\): \(\liminf \#_{\mathtt{00}}(N)/N\ge 0.064149\).

In the signed family \(E_+(2^{16})\), checking the four quarter-intervals of \(\{2^{n-1}x\}\) shows \(a'_n=+1\iff(d_n,d_{n+1})=(0,1)\), \(a'_n=-1\iff(d_n,d_{n+1})=(1,0)\), and \(a'_n=0\iff d_n=d_{n+1}\); hence \(\#_{\mathtt{01}}(N)+\#_{\mathtt{10}}(N)=A_{N-1}\). Since A3 certifies \(\liminf A_N/N\ge 4\cdot 0.000011882\) (via the factor \(1/4\) in GF-51 C4.1(3)) and binary transitions alternate, \(\liminf \#_{\mathtt{01}}(N)/N=\liminf \#_{\mathtt{10}}(N)/N=\liminf A_N/(2N)\ge 2\cdot 0.000011882=0.000023764>0.000011882\).

**Open.** The small-\(k\) positive lower frequencies for the listed multi-one words remain open here. In this isolation scheme the term for clearing \(a+J+1\) columns alone requires \(k>s(a+J+1)F/(1-b)\) for the displayed survival bound to be positive. For binary words beginning and ending in one with lengths tending to infinity, \(a\) grows with the length, even before the bad and tail charges. This particular bound cannot certify positive lower frequencies of every word at any fixed \(k\). A vanishing-density CRT count for every word is available in A5.

## A5. Sharpening moving-window disjunctivity below \(a=1/3\)

**Theorem A5.1 (Optimal \((1+\varepsilon)/k\) four-regime moving-window disjunctivity down to \(a>1/4\), \(a>6/25\), and \(a>1/5\); Paper proof + Finite certificate; External inputs strictly separated by regime).** Let \(k\ge1\), \(F\in\{E(2^k),E_{\mathrm{odd}}(2^k),E_+(2^k)\}\), \(w\in\{0,1\}^\ell\) (\(\ell\ge1\)), and \(\varepsilon\in(0,1/10)\). Write \(L_N=\log\log N\) and let \(\#_w(N,H;F)\) count occurrences of \(w\) wholly contained inside \([N,N+H)\). Then GF-64 Theorem G3.1A upgrades simultaneously in **both** the exponent constant (\(C'=12\to 1+\varepsilon\), a \(>11\times\) reduction) and the moving-window power exponent (\(a>1/3\to a>1/4\), \(6/25\), \(2/9\), and \(1/5\)):

1. *(Global prefix and every moving window \(H\ge N^{1/2}\exp(\frac{1+\varepsilon}{k}L_N^2\log L_N)\) — **ZERO external inputs**.)* Uniformly for all \(N\ge N_0(k,w,\varepsilon)\) and all \(H\) in this range (and on \([0,N)\)),
   ~~~math
   \#_w(N,H;F)\ge H\exp\!\left(-\frac{1+\varepsilon}{k}L_N^2\log L_N\right).
   ~~~
2. *(Every moving window \(H\ge N^a\) for fixed \(a>1/4\) via elementary \(k=2\), and fixed \(a>6/25=0.24\) via elementary \(k=2,3\) — **External input: Shiu (1980, Theorem 1) ONLY**, zero external squarefree inputs.)* Uniformly for all \(N\ge N_0(k,w,\varepsilon,a)\) and all \(N^a\le H\le N\), the same lower bound \(\ge H\exp(-\frac{1+\varepsilon}{k}L_N^2\log L_N)\) holds.
3. *(Every moving window \(H\ge N^a\) for fixed \(a>1/5\) — **External inputs: Filaseta–Trifonov (1992/1996) + Shiu (1980, Theorem 1)**; intermediate step \(a>2/9\) uses Huxley–Sargos (1995, Theorem 1) + Shiu.)* Uniformly for all \(N\ge N_0(k,w,\varepsilon,a)\) and all \(N^a\le H\le N\), the same lower bound \(\ge H\exp(-\frac{1+\varepsilon}{k}L_N^2\log L_N)\) holds.
4. *(Almost all moving windows down to sub-polynomial \(H\ge\exp(\frac{1+\varepsilon}{k}L_X^2\log L_X)\) — **ZERO external inputs**.)* For every \(X\ge X_0(k,w,\varepsilon)\) and each \(H\in[\exp(\frac{1+\varepsilon}{k}L_X^2\log L_X),X]\), there is an exceptional set \(\mathcal E(X,H)\subset[X,2X]\cap\mathbb Z\) of size \(|\mathcal E(X,H)|=O_{k,w,\varepsilon}(X/\log L_X)=o(X)\) uniformly in \(H\) such that every \(N\in[X,2X]\setminus\mathcal E(X,H)\) satisfies \(\#_w(N,H;F)\ge H\exp(-\frac{1+\varepsilon}{k}L_X^2\log L_X)\).

### Unified CRT setup, guarded placement, and short-window squarefull peeling

Fix \(k,w,\varepsilon\) and a fixed \(a\in(1/5,1]\) in parts (2)–(3) (with \(a=1/2\) in part (1)). Set \(X=(N+H)/k\), \(L=\log\log X=L_N+O_k(1/\log X)\), and fix \(\delta\in(0,\varepsilon/100)\) with \((1+5\delta)^2<1+\varepsilon/2\). Encode \(w\) as the odd integer \(W=2^{\ell+1}+2\operatorname{val}_2(w)+1\) (Odd-Target Guard-Bit Lemma on \((-1,1)\)). Set \(Z_0=\lfloor L^2\rfloor\), \(P_{\mathrm{sm}}=\prod_{5\le p\le Z_0}p\) (\(\log P_{\mathrm{sm}}=O(L^2)=o(L^2\log L)\)), \(r=\lceil 4\delta L\rceil\), \(R=\lfloor(1+5\delta)L\rfloor+\ell+\lceil 8/a\rceil+6\), \(S=\lfloor(R-1)/k\rfloor\), \(P_{\min}=\lceil L^2\log L\rceil\), and \(Y_{\mathrm{pr}}=\lceil 10L^2(\log L)^2\rceil\). By Chebyshev, \(\pi(Y_{\mathrm{pr}})-\pi(P_{\min})>T_{\mathrm{pr}}=r+\sum_{s=1}^S(R-ks)\le\frac{(1+5\delta)^2+o(1)}{2k}L^2\). Pick \(T_{\mathrm{pr}}\) distinct primes in \((P_{\min},Y_{\mathrm{pr}}]\), partitioned into \(\mathcal P_0\) (\(r\) primes, product \(P_0\)) and \(\mathcal Q_1,\dots,\mathcal Q_S\) (\(R-ks\) primes, products \(Q_s\)), and form the **linear** planted-prime modulus with small-prime exclusion:

~~~math
M_0=2\cdot 3^W\cdot P_{\mathrm{sm}}\cdot P_0\prod_{s=1}^S Q_s,\qquad
\log M_0\le \frac{(1+5\delta)^2+o(1)}{k}L^2\log L\le \frac{1+\varepsilon/2}{k}L^2\log L.
~~~

Notice that including \(P_{\mathrm{sm}}\) costs only \(O(L^2)=o(L^2\log L)\) in \(\log M_0\), preserving the optimal GF-65 E2.1 leading constant \((1+\varepsilon)/k\) while keeping small-prime squarefree failures \(O(T/L^2)=o(T)\). Solve the pairwise-coprime CRT for \(m_*\in[1,M_0]\) with \(m_*\equiv1\pmod2\), \(m_*\equiv3^{W-1}\pmod{3^W}\), \(m_*\equiv1\pmod{P_{\mathrm{sm}}}\), \(m_*\equiv0\pmod{P_0}\), and \(m_*\equiv s\pmod{Q_s}\) (\(1\le s\le S\)). Following Audit 4's guarded window placement, take all integers \(t\) with \(N+R\le k m_0(t)<N+H\), where \(m_0(t)=m_*+M_0t\). The candidate count is \(T=\frac{H-R}{kM_0}+O(1)=\frac{H}{kM_0}(1+o(1))\). Put \(D_{\mathrm{plt}}=3^{W-1}P_0=X^{o(1)}\), \(M'=M_0/D_{\mathrm{plt}}=X^{o(1)}\), and \(u(t)=m_0(t)/D_{\mathrm{plt}}=u_*+M't\); then \(\gcd(u_*,M')=1\) and every prime \(p\le Z_0\) divides \(M'\).

Verify all four failure events on the consecutive block of length \(T\):

1. *Planted-prime squaring (E0):* Because \(M_0\) is linear in every planted prime \(p\in\mathcal P_0\cup\bigcup_s\mathcal Q_s\), the condition \(p^2\mid(m_0(t)-s)\) selects one residue class modulo \(p\), contributing at most \(\sum_p(T/p+1)\le T_{\mathrm{pr}}T/P_{\min}+T_{\mathrm{pr}}=O(T/\log L)=o(T)\).
2. *Fourth-moment truncated Turán–Kubilius (E2, Audit 5 repair adapted to short windows):* Put \(J_0=\lceil 2\log_2\log X/k\rceil=\Theta_k(L)\) and \(Y=T^{1/8}\). For each \(0\le j\le J_0\), write \(m_0(t)+j=g_j\tilde v_j(t)\) with \(g_j=\gcd(m_*+j,M_0)\) and \(\tilde v_j(t)=s_j(t)v_j(t)\) (\(s_j\) squarefull, \(v_j\) squarefree). Since \(T=X^{\theta-o(1)}\) with \(\theta=\log H/\log N\ge a>0\), every \(n\le2X\) has at most \(\frac{8\log(2X)}{\log T}\le\frac{8}{a}+1\) prime factors exceeding \(Y\). Expanding the fourth central moment of \(\omega_Y^*\) over tuples of at most four distinct primes \(\le Y\) gives error \(O(Y^4)=O(T^{1/2})=o(T)\) and main fourth moment \(O(L^2)\) centered at the exact primitive-progression model mean \(\mu_{Y,j}=\sum_{p\le Y,\,p\nmid q_j}1/p=L+O_{a,k,w}(\log\log L)\) (the excluded small primes \(p\le Z_0=L^2\) omit \(O(\log\log L)\) reciprocal mass and the planted primes omit \(O(1/\log L)\), both \(o(\delta L)\), absorbed into a slightly smaller fixed deviation allowance). Summing Markov's \(O_{\delta,a}(T/L^2)\) bound over \(u(t)\) and the \(J_0=O_k(L)\) neighbours gives \(O_{k,\delta,a}(T/L)=o(T)\). The buffer \(\lceil 8/a\rceil+6\) in \(R\) guarantees \(V_0(t)=r+\omega(u(t))\le R-\ell-2\) on all surviving \(t\), so every occurrence starts at \(J(t)=km_0(t)-V_0(t)-\ell-1\in[N,N+H-\ell)\) with separation \(J(t_2)-J(t_1)\ge kM_0-R>0\).
3. *Short-window squarefull peeling for Zone 1 (\(1\le j\le J_0\)):* Audit 5's global bound \((T')^{-1}\sum_{s\le X\text{ sqfull}}\tau(s)=O(\sqrt X/T')\) breaks down when \(a<1/2\). We replace it by a three-tier peeling bound valid for every fixed \(a>1/5\) (and elementary for \(H\ge N^{1/2}\exp(\dots)\)): set \(B_1=\lfloor T^{1/5}\rfloor\), \(B=\lfloor X^{\theta-\eta}\rfloor\), and \(W_0=2^{\delta L}=X^{o(1)}\).
   - Primes \(p>B\) with \(p^2\mid\tilde v_j(t)\): dropping the congruence mod \(M_0/g_j\) and applying the large-square bound of the active regime below to the enclosing interval of length \(V_j\le H/g_j\) yields \(O(X^{\theta-\delta_0})\) per \(j\), hence \(O_k(L X^{\theta-\delta_0})=o(T)\) across all \(1\le j\le J_0\).
   - Primes \(p\in(B_1,B]\) with \(p^2\mid\tilde v_j(t)\): the congruence union bound gives at most \(J_0(T/B_1+B)=O_k(L(T^{4/5}+X^{\theta-\eta}))=o(T)\).
   - Remaining squarefull parts with all prime factors \(\le B_1\): every integer \(e\ge2\) writes as \(2a+3b\) (\(a,b\ge0\)), so any squarefull \(s_j(t)>W_0\) supported on primes \(\le B_1\) factors as a product of prime squares and prime cubes \(q_i\in\{p^2,p^3:p\le B_1\}\), each \(\le B_1^3\le T^{3/5}\). Taking the minimal prefix product \(d=q_1\cdots q_m>W_0\) yields a **squarefull** divisor \(d\mid\tilde v_j(t)\) coprime to \(M_0/g_j\) with \(W_0<d\le W_0 T^{3/5}<T^{4/5}\). Using \(\#\{d\le y:d\text{ sqfull}\}\le\zeta(3/2)\sqrt y<3\sqrt y\) and partial summation,
     ~~~math
     \sum_{j=1}^{J_0}\sum_{\substack{W_0<d\le T^{4/5}\\d\text{ sqfull}}}\left(\frac{T}{d}+1\right)
     \le J_0\left(\frac{6T}{\sqrt{W_0}}+3T^{2/5}\right)
     =O_k\!\left(L\bigl(T\cdot 2^{-\delta L/2}+T^{2/5}\bigr)\right)=o(T).
     ~~~
   On all surviving \(t\), \(s_j(t)\le W_0=2^{\delta L}\), hence \(\tau(s_j(t))\le s_j(t)\le 2^{\delta L}\) deterministically for every \(1\le j\le J_0\), making Zone 1 \(O_{w,a}(2^{-\delta L})<1/4\).
4. *Forward tail Zones 2, 3, and far tail (E3):* Set \(J_1=\lceil R^2/k^2\rceil\) and \(j_1=\lceil 4\log X/(k\ln 2)\rceil\). Because \(P_{\min}>S+J_1+10\), no planted prime divides \(m_0(t)+j\) in Zones 1–2, and \(m_*\equiv1\pmod{P_{\mathrm{sm}}}\) forces \(g_j\mid 2\cdot 3^W(j+1)\), so \(\tau(g_j)\le 2(W+1)(j+1)\). In Zone 3 (\(J_1<j\le j_1\)), linearity of the planted primes gives \(\tau(g_j)\le 2(W+1)(j+1)2^{T_{\mathrm{pr}}}\). For part (1) (where \(T\ge\sqrt X L^2\)) and the global block of part (4), Dirichlet's hyperbola bound gives \(\sum_t\tau(\tilde v_j(t))=O(T\log X)\) with zero external inputs. For parts (2)–(3) (every fixed \(a>0\)), Audit 4's exact verification of **Shiu (1980, Theorem 1)** applies uniformly for all \(1\le j\le j_1\) (since \(x_j\asymp_k X/g_j=X^{1-o(1)}\), \(y_j=q_j T\asymp H/(kg_j)\ge X^{a-o(1)}\), \(q_j\le M_0=X^{o(1)}\), and \(q_j>1\) because \(Q_1=\exp(\Theta(L\log L))>j_1+1\)), giving \(\sum_t\tau(\tilde v_j(t))\ll_a T(\log X)\varphi(q_j)/q_j\le T\log X\). Hence Zone 2 has mean \(O_{w,a,k}(L/\log X)=o(1)\), Zone 3 has mean \(O_{w,a,k}((\log X)^2 2^{T_{\mathrm{pr}}-kJ_1})=O_{w,a,k}((\log X)^2 2^{-L^2/(3k)})=o(1)\), and the far tail \(j>j_1\) is \(O_k(X^{-7/2})<1/4\) pointwise by Audit 4.

### Self-contained algebraic divided-difference bounds (\(a>1/4\) and \(a>6/25\)) and Filaseta–Trifonov (\(a>1/5\))

It remains to verify Event (E1): bounding the number of \(t\) with \(p^2\mid u(t)\) for some \(p>Z_0\), \(p\nmid M_0\) by \(o(T)\). Put \(U_1=u(t_{\mathrm{first}})-1\asymp X/D_{\mathrm{plt}}=X^{1-o(1)}\), \(U_2=u(t_{\mathrm{last}})\le X\), and \(V=U_2-U_1\le H/(kD_{\mathrm{plt}})+1\le X^\theta\). For \(\theta>1/3\) (and for part (1)), Audit 4's \(X^{1/3}\) split already gives \(o(T)\). Assume \(a\le\theta\le 7/20\). Fix \(\eta>0\) small, set \(B=\lfloor X^{\theta-\eta}\rfloor\), and note small primes \(Z_0<p\le B\) contribute at most \(T/Z_0+B=O(T/L^2)+X^{\theta-\eta}=o(T)\). Above \(B\), **drop the congruence \(u(t)\equiv u_*\pmod{M'}\)**: every failing \(t\) gives a distinct pair \((d,m)\) with \(d>B\) and \(U_1<d^2m\le U_1+V\). Because \(T=X^{\theta-o(1)}\) and \(M'=X^{o(1)}\), any power-saving upper bound \(S(U_1,V;B)\ll X^{\theta-\delta_0}\) immediately yields \(o(T)\) with **zero modulus loss in the power exponent**.

Put \(S(U_1,V;D)=\#\{(d,m)\in\mathbb Z_{>0}^2:D<d\le2D,\ U_1<d^2m\le U_1+V\}\). Above \(D_{\mathrm{high}}=\lceil X^{(1-\theta)/2+\eta}\rceil\), Audit 4's elementary hyperbola bound gives \(\sum_{D>D_{\mathrm{high}}}S(U_1,V;D)\le \frac{4X}{3D_{\mathrm{high}}^2}+\frac{V(1+\log X)}{D_{\mathrm{high}}}=O(X^{\theta-2\eta}+X^{(3\theta-1)/2}\log X)=o(T)\).

**Lemma A5.2 (Self-contained algebraic \(k=2\) and \(k=3\) divided-difference bounds; Paper proof + Finite certificate, zero external inputs).** For all \(U_1>0\), \(V>0\), and \(D\ge1\),

~~~math
S(U_1,V;D)\le \frac{V}{D}+2\left(1+\sqrt{\frac{16VD^2}{3U_1}}\right)\left(\left(\frac{3U_1}{2D}\right)^{1/3}+\frac{2V}{D}+1\right),
~~~

and

~~~math
S(U_1,V;D)\le \frac{V}{D}+3\left(1+\left(\frac{8VD^3}{U_1}\right)^{1/3}\right)\left(\left(\frac{8DU_1}{27}\right)^{1/6}+\left(\frac{16DV}{27}\right)^{1/3}+1\right).
~~~

*Proof.* For each \(d\in(D,2D]\) having at least one \(m\) with \(U_1<d^2m\le U_1+V\), pick \(m(d)=\lfloor U_1/d^2\rfloor+1\), so \(\varepsilon(d):=m(d)-U_1/d^2\in(0,V/D^2)\). Extra \(m\)'s for the same \(d\) contribute at most \(\sum_{D<d\le2D}V/d^2\le V/D\).

- *Order \(k=2\):* For any \(D<d_1<d_2<d_3\le2D\), the exact rational identity (verified across \(288\) triples in the script)
  ~~~math
  [d_1,d_2,d_3]\!\left(\frac{1}{t^2}\right)=\frac{d_1d_2+d_2d_3+d_3d_1}{d_1^2d_2^2d_3^2}\in\left(\frac{3}{16D^4},\,\frac{3}{D^4}\right)
  ~~~
  expresses the integer \(N_2=(d_2-d_1)(m(d_3)-m(d_2))-(d_3-d_2)(m(d_2)-m(d_1))\) as
  ~~~math
  N_2=(d_2-d_1)(d_3-d_2)(d_3-d_1)U_1[d_1,d_2,d_3](t^{-2})+(d_3-d_2)\varepsilon(d_1)+(d_2-d_1)\varepsilon(d_3)-(d_3-d_1)\varepsilon(d_2).
  ~~~
  Since \(0<\varepsilon(d_i)<V/D^2\), the error \(E_2\) satisfies \(|E_2|<(d_3-d_1)V/D^2\). Set \(K_2=\lfloor\sqrt{16VD^2/(3U_1)}\rfloor+1\) and \(L_2=\min((2D^4/(3U_1))^{1/3},D^2/(2V))\). If a half-open subinterval of length \(L_2\) contained \(2K_2+1\) valid \(d\)'s, selecting \((d_1,d_{K_2+1},d_{2K_2+1})\) forces \((d_{K_2+1}-d_1)(d_{2K_2+1}-d_{K_2+1})\ge K_2^2>16VD^2/(3U_1)\), whence \(N_2>0\) (so \(N_2\ge1\)), while \((d_{K_2+1}-d_1)(d_{2K_2+1}-d_{K_2+1})\le L_2^2/4\) forces \(N_2<\frac{3U_1}{4D^4}L_2^3+\frac{L_2V}{D^2}\le\frac12+\frac12=1\), contradiction. Partitioning \((D,2D]\) into \(\le D/L_2+1\) subintervals of length \(L_2\) gives the first inequality.
- *Order \(k=3\):* For any \(D<d_1<d_2<d_3<d_4\le2D\) with gaps \(u=d_2-d_1,v=d_3-d_2,w=d_4-d_3\), the exact rational identity (verified across \(125\) quadruples in the script)
  ~~~math
  [d_1,d_2,d_3,d_4]\!\left(\frac{1}{t^2}\right)=-\frac{d_1d_2d_3+d_1d_2d_4+d_1d_3d_4+d_2d_3d_4}{d_1^2d_2^2d_3^2d_4^2}\in\left(-\frac{4}{D^5},\,-\frac{1}{8D^5}\right)
  ~~~
  makes \(N_3=-P_3[d_1,d_2,d_3,d_4]m\in\mathbb Z\) where \(P_3=\prod_{i<j}(d_j-d_i)=uvw(u+v)(v+w)(u+v+w)\). The alternating Lagrange weights satisfy \(Q_1+Q_3=Q_2+Q_4=(u+v)(v+w)(u+w)\) identically (verified in the script), so the \(\varepsilon\)-error satisfies \(|E_3|<(u+v)(v+w)(u+w)V/D^2\). Setting \(K_3=\lfloor(8VD^3/U_1)^{1/3}\rfloor+1\) and \(L_3=\min((27D^5/(8U_1))^{1/6},(27D^2/(16V))^{1/3})\), any \(3K_3+1\) valid \(d\)'s in a subinterval of length \(L_3\) yield \((d_1,d_{K_3+1},d_{2K_3+1},d_{3K_3+1})\) with \(u,v,w\ge K_3\); then \(P_3 U_1/(8D^5)>(u+v)(v+w)(u+w)uvw\,U_1/(8D^5)\ge|E_3|\) forces \(N_3\ge1\), while \(P_3\le L_3^6/27\) and \((u+v)(v+w)(u+w)\le 8L_3^3/27\) force \(N_3<\frac{4U_1}{27D^5}L_3^6+\frac{8V}{27D^2}L_3^3\le1\), contradiction. Partitioning \((D,2D]\) into \(\le D/L_3+1\) subintervals gives the second inequality. Both explicit finite inequalities are also verified against brute-force counts \(S(U_1,V;D)\) on five test boxes up to \(U_1=5\times10^7\). \(\square\)

Now evaluate the dyadic sums across the three thresholds (all exact rational exponent inequalities are asserted in the script):

- **Self-contained \(a>1/4\) (Lemma A5.2, \(k=2\) alone):** Take \(\eta=\min((4a-1)/16,1/100)\) and sum the \(k=2\) bound over dyadic \(D\in[B,D_{\mathrm{high}}]\). The six exponents are \((1-\theta+\eta)/3\) (at \(D=B\), strictly \(<\theta\) for \(\theta>(1+\eta)/4\)), \((1+\theta)/6+2\eta/3\) (at \(D=D_{\mathrm{high}}\), strictly \(<\theta\) for \(\theta>1/5+\frac45\eta\)), \(\eta\), \((3\theta-1)/2\), \(\eta\), and \(0\). Thus \(S(U_1,V;B)\ll X^{\theta-\delta_2+o(1)}=o(T)\).
- **Self-contained \(a>6/25=0.24\) (Lemma A5.2, \(k=2\) and \(k=3\)):** Take \(\eta=\min((25a-6)/100,1/200)\) and insert the split \(D_*=\lfloor X^{1-3\theta+4\eta}\rfloor\) (note \(D_*=X^{7/25}\) at \(\theta=6/25\)). On \(D\in[D_*,D_{\mathrm{high}}]\), the \(k=2\) bound gives \(U_1^{1/3}D_*^{-1/3}\le X^{\theta-\frac43\eta}\) and \(V^{1/2}U_1^{-1/6}D_{\mathrm{high}}^{2/3}\le X^{(1+\theta)/6+2\eta/3+o(1)}\), both \(o(T)\) for **every \(\theta>1/5\)**. On \(D\in[B,D_*]\), the \(k=3\) bound has dominant term \(V^{1/3}D_*^{7/6}U_1^{-1/6}\) of exponent \(\frac{\theta}{3}+\frac76(1-3\theta+4\eta)-\frac16=1-\frac{19}{6}\theta+\frac{14}{3}\eta\), which is strictly \(<\theta\) for \(\theta>6/25+O(\eta)\); all other terms (\(D_*^{1/6}U_1^{1/6}\) threshold \(2/9\), \(D_*^{1/3}V^{1/3}\) threshold \(1/5\), \(V^{2/3}D_*^{4/3}U_1^{-1/3}\) threshold \(3/13\), \(V^{1/3}D_*U_1^{-1/3}\) threshold \(2/11\)) are strictly smaller.
- **Published External input — Huxley–Sargos (1995, *Acta Arith.* 69, Thm 1) at \(n=3\) (\(a>2/9\)):** Replacing the multiplicative \(K_3\) factor on \([B,D_*]\) by the additive Huxley–Sargos bound \(S(U_1,V;D)\ll D^{1/6}U_1^{1/6}+D^{1/3}V^{1/3}+V^{1/3}DU_1^{-1/3}+V/D+1\) lowers the handoff threshold at \(D_*\) from \(6/25\) to \(2/9\) (where \((2-3\theta)/6<\theta\)).
- **Published External input — Filaseta–Trifonov (1996, *Proc. London Math. Soc.* (3) 73, 241–278, Theorem 7 & §4; squarefree specialization 1992, *J. London Math. Soc.* (2) 45, 215–221) (\(a>1/5\)):** For \(1/5<a\le\theta\le 1/4+\eta\) and \(\eta=\min((5a-1)/40,1/200)\), our self-contained \(k=2\) + hyperbola proof already clears all \(D\ge D_*=X^{1-3\theta+4\eta}\) with a strict power saving for every \(\theta>1/5\). To satisfy the thin-strip hypothesis \(\delta\le c_3 N^{-(r-1)}\) of Filaseta–Trifonov (1996, Theorem 7, with \(r=s=2\), \(N=D\), \(X=U_1\), \(\delta=2V/D^2\), i.e. \(2V/D\le c_3\)), fix a large constant \(C\ge 2/c_3\) and split the remaining range \(B\le D\le D_*\) at \(D=CV\):
  1. *Low range \(B\le D\le\min(CV,D_*)\):* Apply the already proved elementary cubic bound of Lemma A5.2. Since \(D\ge B=X^{\theta-\eta}\) and \(D\le CV\le X^{\theta+o(1)}\), the seven terms of Lemma A5.2 have exponents bounded (up to \(o(1)\)) by \(\eta\), \((1+\theta)/6\), \(2\theta/3\), \(3\theta/2-1/6\), \(2\theta-1/3\), \(4\theta/3-1/3\), and \(0\) — every one strictly below \(\theta\) across \(1/5<\theta\le 1/4+\eta\) (verified in exact rational arithmetic in the script). Summing over \(O(\log X)\) dyadic blocks gives a strict power saving \(O(X^{\theta-\delta'_1})\).
  2. *Upper range \(\max(B,CV)\le D\le D_*\):* By choice of \(C\), the thin-strip condition \(2V/D\le 2/C\le c_3\) holds on every block, and \(D^2\le D_*^2=X^{2-6\theta+8\eta}\le U_1\) holds eventually since \(2-6\theta+8\eta<1\) for all \(\theta>1/5\). Theorem 7 (with \(r=s=2\)) therefore gives \(S(U_1,V;D)\ll U_1^{1/5}+VU_1^{1/15}D^{-1/3}\). Summing over dyadic blocks using \(D\ge CV\) yields
     ~~~math
     \sum_{\max(B,CV)\le D\le D_*}S(U_1,V;D)
     \ll U_1^{1/5}\log X+V^{2/3}U_1^{1/15}
     \le X^{1/5+o(1)}+X^{2\theta/3+1/15+o(1)}.
     ~~~
     Both exponents \(1/5\) and \(2\theta/3+1/15\) are strictly below \(\theta\) exactly when \(\theta>1/5\), giving a strict power saving \(O(X^{\theta-\delta'_2})=o(T)\) (and the same split applies identically to every primitive neighbor used in the squarefull peeling). (Pandey's unrefereed preprints `arXiv:2401.13981` / `2608.06682` below \(1/5\) are not imported here.)
- **Part (4) (Almost-all windows):** Form the global bad set \(\mathcal B\) on \(X\le km_0(t)<3X\) (using the zero-external-input hyperbola and \(\sqrt X\) squarefree bounds; note \(|\mathcal B|=O_{k,w,\varepsilon}(T_{\mathrm{glob}}/\log L_X)\) due to planted-prime squaring at \(P_{\min}=\lceil L^2\log L\rceil\)). Audit 4's double-counting and Markov inequality yield \(|\mathcal E(X,H)|=O_{k,w,\varepsilon}(X/\log L_X)=o(X)\) uniformly in \(H\). \(\square\)

### Lean-formalization readiness assessment for GF-65's \(((1+\varepsilon)/k)L^2\log L\) rate

GF-57 ([`NormalityChecker/LambertDisjunctivity.lean`](../../NormalityChecker/LambertDisjunctivity.lean), 2,780 lines, 126 theorems, standard axioms only) is **preserved intact** as our kernel-verified \(N\exp(-C(\log\log N)^4)\) foundation. Every structural module of GF-57 (`IsLambertCoeff`, `oddTarget_guardBit`, `wordAt_lambertSeries_of_planted`, `card_filter_dvd_affine_le`, `sum_card_divisors_affine_le`, `card_filter_not_squarefree_affine_le`, `disjunctive_two_pow_iff`, and `wordCount_spacer_le`) is reusable verbatim. Upgrading GF-57 in Lean 4 separates cleanly into three staged milestones:

1. **Milestone L1 (Chebyshev prime packing, Mertens-free — drops \((\log\log N)^4\to\frac{C'}{k}L^2\log L\), ~300–450 lines):** GF-57's \(L^4\) exponent arises solely because `exists_bertrand_primes` doubles primes at each step (\(\log p_i\asymp i\implies\sum_{i\le K}\log p_i\asymp K^2\asymp L^4\)). Replacing Bertrand's postulate by an elementary Chebyshev prime-counting lower bound \(\pi(y)-\pi(x)\ge cy/\log y\) (via central binomial coefficients \(\binom{2n}{n}\)) while retaining GF-57's squared moduli and Mertens-free `sum_badness_le` immediately upgrades the kernel-verified rate to \(N\exp(-\frac{C'}{k}L^2\log L)\) with zero Mertens or Turán–Kubilius prerequisites.
2. **Milestone L2 (Sharp \(((1+\varepsilon)/k)L^2\log L\) rate, ~800–1,200 lines):** Achieving the sharp constant \((1+\varepsilon)/k\) of GF-65 E2.1 / A5 requires five additional self-contained modules: (a) linear planted-prime CRT with \(p\parallel(m_0-s)\) filtering (\(O(T/\log L)\) union bound); (b) elementary Mertens \(\sum_{p\le z}1/p=\log\log z+O(1)\); (c) Audit 5's fourth-moment truncated Turán–Kubilius on \(Y=T^{1/8}\) across \(0\le j\le J_0\); (d) the convergent squarefull divisor bound \(\sum_{s\text{ sqfull}}\tau(s)/s<\infty\) (or our short-window peeling lemma); and (e) the three-zone right-tail split. All five are elementary and require zero external analytic machinery.
3. **Milestone L3 (Moving windows):** Parts (1) and (4) of Theorem A5.1 (every window down to \(N^{1/2}\exp(\frac{1+\varepsilon}{k}L^2\log L)\) and almost-all sub-polynomial windows) require only Audit 4's guarded window placement and finite double-counting on top of L1/L2 (~200–300 lines). Reaching parts (2)–(3) below \(a=1/2\) is blocked in Lean primarily by formalizing Shiu (1980, Theorem 1) for the forward divisor tail; by contrast, Lemma A5.2's pure algebraic divided-difference identities for \(a>1/4\) and \(a>6/25\) are elementary rational identities (~150 lines in Lean).

## A6. Generalizing odd-base quadratic-twisted Lambert families and asymmetric finite-state costs

### Universal quadratic-twisted base-\(b\) families and uniform discriminant bounds

**Theorem A6.1 (Universal base-\(b\) quadratic-twisted families and infinite prime-discriminant classifications; Paper proof + Finite certificate; zero external inputs for base-\(b\) simple nonnormality; External inputs: Dirichlet's theorem, 2-D Fundamental Lemma, and Halász 1968 for \(D^+<1\) and \(D^-(b^k)\to1\)).** Let \(\chi_D\) be a primitive real quadratic Dirichlet character of fundamental discriminant \(D\).

1. *(Universal odd-base and even-base Dirichlet series.)* For every odd integer \(b=2m-1\ge3\) (\(m=(b+1)/2\)), define \(a_{b,D}\) by
   ~~~math
   \sum_{n\ge1}a_{b,D}(n)n^{-s}=\zeta(s)^m L(s,\chi_D)^{m-1}.
   ~~~
   Then \(a_{b,D}\) is multiplicative with strictly positive integer values \(a_{b,D}(n)\ge1\) everywhere (verified up to \(e=10\) for \(b\in\{3,5,7\}\) in the script):
   ~~~math
   a_{b,D}(p^e)=\begin{cases}
   \binom{e+b-1}{b-1}, & \chi_D(p)=+1,\\
   \binom{e+m-1}{m-1}, & \chi_D(p)=0,\\
   \binom{\lfloor e/2\rfloor+m-1}{m-1}, & \chi_D(p)=-1.
   \end{cases}
   ~~~
   In particular, at every unramified prime \(p\nmid D\), \(a_{b,D}(p)\in\{1,b\}\) is an exact power of \(b\) (specializing at \(b=3\) to GF-65's \(\tau_2*\chi_D\)), while for every even integer \(b\ge2\) the series \(\zeta(s)^{(b^2+b)/2}L(s,\chi_D)^{(b^2-b)/2}\) yields positive integer coefficients with \(a(p)\in\{b,b^2\}\) for \(p\nmid D\) (specializing at \(b=2\) to \(\tau_3*\chi_D\)).
2. *(Explicit discriminant-dependent uniform bounds for odd prime bases \(b\ge3\).)* When \(b\ge3\) is an odd prime, write \(a_{b,D}(n)=b^{v_b(a_{b,D}(n))}u_b(n)\) with \(b\nmid u_b(n)\). Then \(u_b\) is multiplicative with \(u_b(p)=1\) for all \(p\nmid D\) (so its mean \(C_{u_b}(D)=\lim_{X\to\infty}\frac1X\sum_{n\le X}u_b(n)=\prod_p L_p^{(u)}(\chi_D(p))\) exists elementarily via \(u_b=1*h\), \(\sum|h(n)|/n<\infty\)), and the base-\(b\) digit sum \(s_b(u_b(n))\) is submultiplicative with \(\limsup_{X\to\infty}\frac1X\sum_{n\le X}s_b(u_b(n))\le \prod_p L_p^{(s)}(\chi_D(p))=:C_{s_b}^{\mathrm{ub}}(D)\). At every unramified prime \(p\), \(u_b(a_{b,D}(p^2))=m=(b+1)/2\) for both \(\chi_D(p)=\pm1\), and the tail majorant \(\binom{n+b+2}{b-1}\le\binom{b+2}{3}\binom{n+b-1}{b-1}\) yields convergent universal unramified products \(U_b^{\mathrm{unram}}=\prod_p\max_{\chi=\pm1}L_p^{(u)}(\chi)\) and \(S_b^{\mathrm{unram}}=\prod_p\max_{\chi=\pm1}L_p^{(s)}(\chi)\). Since \(L_p^{(u)}(\pm1),L_p^{(s)}(\pm1)\ge1\) everywhere and every ramified prime \(p\mid D\) obeys \(L_p^{(s)}(0)\le L_p^{(u)}(0)\le(1-1/p)^{-(b-1)/2}\), **every** fundamental discriminant \(D\) satisfies
   ~~~math
   C_{u_b}(D)\le U_b^{\mathrm{unram}}\left(\frac{|D|}{\varphi(|D|)}\right)^{(b-1)/2},\qquad
   C_{s_b}^{\mathrm{ub}}(D)\le S_b^{\mathrm{unram}}\left(\frac{|D|}{\varphi(|D|)}\right)^{(b-1)/2},
   ~~~
   with sharper constants \(U_b^{\mathrm{unram},-1},S_b^{\mathrm{unram},-1}\) when \(D\equiv5\pmod8\) (\(\chi_D(2)=-1\)).
3. *(Base-\(b\) transfer criteria and infinite prime-discriminant theorems.)* Put \(F_{b^k}(a_{b,D})=\sum_{n\ge1}a_{b,D}(n)b^{-kn}\).
   - **Simple nonnormality (ZERO external inputs):** Whenever \(k>\frac{2C_{s_b}^{\mathrm{ub}}(D)}{b-1}\), \(\limsup_{N\to\infty}\frac1N\sum_{j=1}^N d_j(F_{b^k}(a_{b,D});b)<\frac{b-1}{2}\), proving unconditional base-\(b\) simple nonnormality and \(D^-(F_{b^k}(a_{b,D});b)>0\).
   - **Dead-position \(D^+<1\) and kernel exclusion (External inputs: 2-D Fundamental Lemma, Dirichlet, Halász):** From the base-\(b\) carry conservation identity \(\sum_{j=1}^N(d_j+(b-1)c_{j-1})=\sum_{j=1}^N C_k(j)+c_N-c_0\) and \(\mathbf 1\{d_j\ge1\text{ or }c_{j-1}\ge1\}\le d_j+c_{j-1}=\frac{1}{b-1}(d_j+(b-1)c_{j-1})+\frac{b-2}{b-1}d_j\), the dead-position density satisfies \(|\mathcal D_N|/N\ge1-\frac{C_{u_b}(D)+(b-2)C_{s_b}^{\mathrm{ub}}(D)}{(b-1)k}-o(1)\). Because \(v_b(a_{b,D}(p))=\mathbf 1\{\chi_D(p)=+1\}\) for \(p>|D|\) and \(a_{b,D}(n)\le\tau_b(n)\), GF-65 E6.2(2)'s split-prime 2-D Fundamental Lemma and Halász arguments transfer verbatim to every odd prime base \(b\ge3\): whenever \(k>\max\!\left(\frac{2C_{s_b}^{\mathrm{ub}}(D)}{b-1},\,\frac{C_{u_b}(D)+(b-2)C_{s_b}^{\mathrm{ub}}(D)}{b-1}\right)\), we obtain \(0<D^-(F_{b^k}(a_{b,D});b)\le D^+(F_{b^k}(a_{b,D});b)<1\), \(F_{b^k}(a_{b,D})\notin K_b\), and \(D^-(F_{b^k}(a_{b,D});b^k)\to1\) as \(k\to\infty\).
   - **Certified infinite families (`scripts/phase28_lambert_intrinsic.py`):**
     - *Base \(b=3\):* \(U_3^{\mathrm{unram}}\le 3.66446\), \(S_3^{\mathrm{unram}}\le 1.60795\); for \(D\equiv5\pmod8\), \(U_3^{\mathrm{unram},-1}\le 2.03851\), \(S_3^{\mathrm{unram},-1}\le 1.48956\), and \(\frac{U+S}{2}\le 1.76404\). Combining with individual certificates for \(D\in\{-3,5\}\) proves: **(i)** for **every odd prime fundamental discriminant** \(D=(-1)^{(q-1)/2}q\) (\(q\ge3\), zero exceptions), \(F_{3^k}(\tau_2*\chi_D)\) is unconditionally base-\(3\) simply nonnormal for **every \(k\ge2\)** (zero external inputs; since \(1.60795\cdot\frac76<2\)); and **(ii)** for **every prime fundamental discriminant \(D\equiv5\pmod8\)** (\(D\in\{-3,5,-11,13,-19,29,37,-43,53,61,-67,\dots\}\), zero exceptions; since \(1.76404\cdot\frac{11}{10}<2\)), \(F_{3^k}(\tau_2*\chi_D)\) satisfies \(0<D^-(3)\le D^+(3)<1\) and \(\notin K_3\) for **every \(k\ge2\)**!
     - *Base \(b=5\):* \(U_5^{\mathrm{unram}}\le 13.61554\), \(S_5^{\mathrm{unram}}\le 2.47245\) (\(2S/4\le 1.23623\)); for \(D\equiv5\pmod8\), \(U_5^{\mathrm{unram},-1}\le 3.99579\), \(S_5^{\mathrm{unram},-1}\le 2.17951\), \(\frac{U+3S}{4}\le 2.63358\). Combining with \(D=-3\) proves **every odd prime fundamental discriminant** \(D=\pm q\) (\(q\ge3\), since \(1.23623\cdot(5/4)^2<2\)) gives base-\(5\) simple nonnormality for **every \(k\ge2\)** (zero external inputs), and every prime \(D\equiv5\pmod8\) with \(|D|\ge17\) (starting at \(D=-19\), since \(2.63358\cdot(17/16)^2<3\)) gives \(0<D^-(5)\le D^+(5)<1\) and \(\notin K_5\) for **every \(k\ge3\)**!
     - *Base \(b=7\):* \(U_7^{\mathrm{unram}}\le 66.91082\), \(S_7^{\mathrm{unram}}\le 3.92128\) (\(2S/6\le 1.30710\)); for \(D\equiv5\pmod8\), \(U_7^{\mathrm{unram},-1}\le 9.11873\), \(S_7^{\mathrm{unram},-1}\le 3.42768\), \(\frac{U+5S}{6}\le 4.37619\). Combining with \(D\in\{-3,5,-7\}\) proves **every odd prime fundamental discriminant** \(D=\pm q\) (\(q\ge3\), since \(1.30710\cdot(11/10)^3<2\)) gives base-\(7\) simple nonnormality for **every \(k\ge2\)** (zero external inputs), and every prime \(D\equiv5\pmod8\) with \(|D|\ge29\) (plus \(D=-19\) individually, since \(4.37619\cdot(29/28)^3<5\)) gives \(0<D^-(7)\le D^+(7)<1\) and \(\notin K_7\) for **every \(k\ge5\)**!

**Individual certified discriminants (extending GF-65's five base-3 discriminants to 16 base-3 discriminants including all nine Heegner discriminants, plus 7 base-5 and 8 base-7 discriminants):**

| Base \(b\) | Discriminant \(D\) | Free mean \(C_{u_b}(D)\) enclosure | Digit-sum limsup \(\le\) | Simple nonnormal (zero ext.) | \(0<D^-\le D^+<1,\ \notin K_b\) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| \(3\) | \(-3,-4,5,8,13\) (GF-65) | \([1.71174,2.14564]\) | \(\le 1.71831\) | \(k\ge 2\) | \(k\ge 2\) |
| \(3\) | \(-11,-19,21,-43,-67,-163\) (new) | \([1.49850,2.13386]\) | \(\le 1.85689\) | \(k\ge 2\) | \(k\ge 2\) |
| \(3\) | \(-7,-8,12,17,-23\) (new) | \([2.46722,3.49622]\) | \(\le 1.97608\) | \(k\ge 2\) | \(k\ge 3\) |
| \(5\) | \(5,13,-19\) (new) | \([2.99344,4.23135]\) | \(\le 2.65007\) | \(k\ge 2\) | \(k\ge 3\) |
| \(5\) | \(-3,-4,8,-11\) (new) | \([3.93994,4.86921]\) | \(\le 2.73399\) | \(k\ge 2\) | \(k\ge 4\) |
| \(7\) | \(-19\) (new) | \([5.58188,5.65309]\) | \(\le 3.72372\) | \(k\ge 2\) | \(k\ge 5\) |
| \(7\) | \(-3,5,8,-11,13\) (new) | \([7.07441,11.29859]\) | \(\le 5.02149\) | \(k\ge 2\) | \(k\ge 6\) |
| \(7\) | \(-4\) (new) | \([11.59086,11.73843]\) | \(\le 5.00664\) | \(k\ge 2\) | \(k\ge 7\) |
| \(7\) | \(-7\) (new) | \([45.69570,46.27699]\) | \(\le 4.92741\) | \(k\ge 2\) | \(k\ge 12\) |

*(Exact per-discriminant enclosures for every single row appear verbatim in the reproduction transcript below.)*

### Asymmetric signed-digit costs with finite-state structure and intrinsic-frequency scope

**Theorem A6.2 (Base-\(b\) rational \((p,q)\) finite-state carry automaton and intrinsic-frequency limitation; Paper proof + Finite certificate, zero external inputs).** Let \(b\ge2\) be an integer base and \((p,q)\in\mathbb Z_{>0}^2\) be positive integer costs on positive vs negative nonzero signed base-\(b\) digits \(s_n\in\{-(b-1),\dots,b-1\}\), with normalized ratio \(\lambda=q/p\in\mathbb Q_{>0}\).

1. *(Universal finite-state closure.)* Tracking the normalized carry-state difference \(\Delta=v_1-v_0\) under the exact base-\(b\) Bellman update \(s=d+c_{\mathrm{out}}-bc_{\mathrm{in}}\) (where \(d=0\) maps \((v_0,v_1)\mapsto(v_0,\min(v_0+p,v_1+q))\), \(1\le d\le b-2\) resets both states to \(\min(v_0+p,v_1+q)\) with \(\Delta'=0\), and \(d=b-1\) maps \((v_0,v_1)\mapsto(\min(v_0+p,v_1+q),v_1)\)) closes on a finite subset of \(\{-q,\dots,p\}\) of size at most \(p+q+1\) (attaining \(p+q+1\) states for every coprime pair \((p,q)\)).
2. *(Exact base-\(b\) closed form for \((1,m)\) and exact rational \((p,q)\) rates.)* For every base \(b\ge2\) and integer \(m\ge1\), the \((m+2)\)-state automaton has unique stationary vector \(\pi_{-m}=\frac{b-1}{b^{m+1}-1}\), \(\pi_{-j}=\frac{b^{m-1-j}(b-1)^2}{b^{m+1}-1}\) (\(0\le j\le m-1\)), \(\pi_{+1}=\frac{b^m-1}{b^{m+1}-1}\), and exact stationary rate (tending to the unsigned nonzero-digit density \((b-1)/b\) as \(m\to\infty\))
   ~~~math
   A_\infty^{(b)}(1,m)=\frac{(b-1)(b^m-1)}{b^{m+1}-1}.
   ~~~
   For general coprime \((p,q)\), exact `Fraction` Gauss–Jordan inversion gives rational stationary rates — e.g. in base \(2\): \(A_\infty^{(2)}(1,3/2)=12/31\) (6 states), \(A_\infty^{(2)}(1,4/3)=47/127\) (8 states), \(A_\infty^{(2)}(1,5/3)=307/765\) (9 states); in base \(3\): \(A_\infty^{(3)}(1,1)=1/2\), \(A_\infty^{(3)}(1,2)=8/13\), \(A_\infty^{(3)}(1,3)=13/20\), \(A_\infty^{(3)}(1,3/2)=68/121\), \(A_\infty^{(3)}(1,4/3)=592/1093\); in base \(5\): \(A_\infty^{(5)}(1,1)=2/3\), \(A_\infty^{(5)}(1,2)=24/31\), \(A_\infty^{(5)}(1,4/3)=13744/19531\).
3. *(Subadditivity, submultiplicativity, and canonical-free geometric exclusion.)* In base \(2\), \(w_{1,\lambda}\) is subadditive for all \(\lambda>0\) and submultiplicative for every real \(\lambda\ge1\) (verified across \(2{,}178\) pairs for \(\lambda=3/2,4/3\)). For any \(\lambda>0\) and integers \(\ell_+,\ell_-\ge1\), avoiding \(+1\) for \(\ell_+\) steps and \(-1\) for \(\ell_-\) steps excludes \(\{2^nx\}\) from \((2^{-\ell_+},1-2^{-\ell_-})\), giving \(D^-(x;2)\ge 1-2^{-\ell_+}-2^{-\ell_-}-\max(\ell_+,\ell_-/\lambda)\overline w_{1,\lambda}(x)\).
4. *(Scope — why an optimized asymmetric cost does NOT automatically give an intrinsic digit-frequency bound.)* Strictly distinguish three conclusions: (i) \(\overline w_{1,\lambda}(x)<A_\infty^{(b)}(1,\lambda)\) implies \(D^-(x;b)>0\) and base-\(b^L\) simple nonnormality for sufficiently large \(L\); (ii) base-\(b^L\) simple nonnormality at a **specific** block length \(L\) requires beating the finite-block potential-shifted floor \(m_{1,\lambda}^{(b^L)}\) (e.g. for \(E_+(8)\) at \(\lambda=4/3\), \(A_\infty^{(2)}(1,4/3)=47/127\approx 0.370078\) is beaten by \(E_+(8)\)'s rate \(\approx 0.33216\), yet GF-65 E5.3 proves \(m_{1,4/3}^{(128)}\le 0.331846<0.332159\) so base \(128\) fails); and (iii) **no** upper bound on \(\overline w_{1,\lambda}(x)\) for any \((p,q)\) implies base-\(2\) single-digit bias \(f_1(x;2)\ne1/2\) (as witnessed by Euler's pentagonal constant \(E_2\in K_2\), which has \(\overline w_{1,\lambda}(E_2)=0\) for every \(\lambda>0\) while its limiting binary digit frequency is \(\lim_{N\to\infty}f_{1,N}(E_2;2)=1/2\); GF-42 B3.1).

**Open.** Unconditional base-\(2\) simple nonnormality of \(E_+(8)\) and \(E(4)\); base-\(128\) simple nonnormality of \(E_+(8)\) via multi-column cancellations; and extending Theorem A6.1's \(D^+<1\) classification to composite odd bases \(b\) (where \(u_b\) is submultiplicative rather than multiplicative).

## External inputs audit and reproduction transcript

| Section | Self-contained / Zero external inputs | External inputs (explicitly isolated) |
| :--- | :--- | :--- |
| **A1** | All algebraic/CRT/Fourier-inversion steps, \(c_*>1/6\) enclosure, signed-log vs ordinary counterexample, MRT norm-loss analysis | Dyadic-scale \(E^*(4)\) simple nonnormality: **Tao–Teräväinen (`arXiv:2512.01739v2`, April 2026 unrefereed preprint, Thm 3.1(ii))** + GF-51 C3.1 (3-D Fundamental Lemma). All-prefix \(-c/(\log N)^6\) bound: **6-D Selberg + Fundamental Lemma** (repaired GF-65 E3.1, published textbook sieves only — no preprint) |
| **A2** | Mod-27 valuation-two pair identities, divisor-truncation and moment arguments | **Tao–Teräväinen (`arXiv:2512.01739v2`, unrefereed preprint, Thm 3.1(ii))** + GF-65 E4.3(1) (2-D Selberg) |
| **A3** | Local \(1\bmod4\) bonus identity (7,200 checks), bad-column \(\le5\) bound, NAF recoding, GF-40 \(D^->0\) | Audited **2-D Selberg upper-bound sieve** (Halberstam–Richert / `Opera de Cribro`) |
| **A4** | Guard-bit & positive-encoding checks, geometric tail sum, elementary \(k=3\) `00` lower bounds | Audited **2-D Selberg upper-bound sieve** for positive lower word frequencies at \(k\ge k_0(w)\) |
| **A5** | Parts (1) & (4) (**zero external inputs**); Lemma A5.2 algebraic \(k=2,3\) divided-difference bounds; short-window squarefull peeling | Part (2) (\(a>1/4\), \(a>6/25\)): **Shiu (1980, Thm 1)** only. Part (3): **Huxley–Sargos (1995, Thm 1)** (\(a>2/9\)) or **Filaseta–Trifonov (1996, Thm 7 & §4; 1992)** (\(a>1/5\)) + **Shiu (1980, Thm 1)** |
| **A6** | Universal base-\(b\) Euler factors, uniform unramified bounds, **all base-\(b\) simple nonnormality results**, all \((p,q)\) finite-state carry automata & submultiplicativity | \(D^+<1\), \(\notin K_b\), and \(D^-(b^k)\to1\): **2-D Fundamental Lemma**, **Dirichlet's theorem**, and **Halász (1968)** |

Ran `python -B scripts/phase28_lambert_intrinsic.py` directly on Windows PowerShell (CPython 3.13, standard library only, no WSL). Exit code `0`, runtime `24.29s`, **21,433 zero-float checks** (`21,329 [exact] + 104 [encl]`). Verbatim transcript:

```text
AST + tokenizer zero-float audit passed (Phase 28 and imported Phase 27 source)
A1 Gaussian collision constant: elementary c_* > 1/6; enclosure c_* in [0.210675, 0.210676]
A2 exact valuation-two example: marginal 2/27, shift-one pair 0, shift-averaged pair 4/729
A3 local signed cases: 7200; bad-column charge <= 5
A3 units: bonus >= 0.593055, k_req <= 16.270559, k >= 17, gap at k=17 >= 0.000164216, conditional C < 1.480198
A3 absolute residue 1 modulo 4: bonus >= 0.616408, k_req <= 16.165428, k >= 17, gap at k=17 >= 0.000191991, conditional C < 1.488010
A3 good-parent detachment: k=16, k_req <= 15.954841, cost per detached digit <= 3.240079, saving >= 0.078034, gap >= 0.000011882
A4 guard checks: signed=5580, positive=336
A4 odd 010: k_req <= 54.9195, k >= 55, u=11, B=4, J=3, frequency at k=55 >= 0.0000155968012908
A4 odd 101: k_req <= 181.9097, k >= 182, u=13, B=6, J=10, frequency at k=182 >= 0.0000000199525171
A4 odd 0110: k_req <= 122.8963, k >= 123, u=13, B=6, J=6, frequency at k=123 >= 0.0000007310391944
A4 odd 1001: k_req <= 217.4750, k >= 218, u=13, B=6, J=11, frequency at k=218 >= 0.0000000554723922
A4 odd 0101: k_req <= 195.9028, k >= 196, u=13, B=6, J=10, frequency at k=196 >= 0.0000000185273373
A4 odd 00101: k_req <= 209.8958, k >= 210, u=13, B=6, J=10, frequency at k=210 >= 0.0000000172921815
A4 odd 000101: k_req <= 223.8889, k >= 224, u=13, B=6, J=10, frequency at k=224 >= 0.0000000162114201
A4 full 010: k_req <= 64.5841, k >= 65, u=11, B=4, J=4, frequency at k=65 >= 0.0000480663692967
A4 full 101: k_req <= 145.1428, k >= 146, u=13, B=6, J=8, frequency at k=146 >= 0.0000011819643838
A4 full 0110: k_req <= 111.3234, k >= 112, u=11, B=4, J=7, frequency at k=112 >= 0.0000083222336754
A4 full 1001: k_req <= 166.6272, k >= 167, u=13, B=6, J=9, frequency at k=167 >= 0.0000002952295199
A4 full 0101: k_req <= 158.3376, k >= 159, u=13, B=6, J=8, frequency at k=159 >= 0.0000007701233140
A4 full 00101: k_req <= 171.5324, k >= 172, u=13, B=6, J=8, frequency at k=172 >= 0.0000004645829569
A4 full 000101: k_req <= 184.7272, k >= 185, u=13, B=6, J=8, frequency at k=185 >= 0.0000002343011510
A4 signed 010: k_req <= 168.3484, k >= 169, u=13, B=6, J=11, frequency at k=169 >= 0.0000000780486622
A4 signed 101: k_req <= 420.4219, k >= 421, u=19, B=11, J=21, frequency at k=421 >= 0.0000000000160067
A4 signed 0110: k_req <= 525.5851, k >= 526, u=19, B=11, J=25, frequency at k=526 >= 0.0000000000007815
A4 E_odd(8) 00: frequency >= 0.214973
A4 E*(8) 00: frequency >= 0.333333
A4 E(8) 00: frequency >= 0.064149
A5 divided-difference checks: dd2=288, dd3=125, finite S(U1,V;D) checks=5; thresholds: self-contained k=2 a > 1/4, self-contained k=2+3 a > 6/25, Huxley-Sargos n=3 a > 2/9, Filaseta-Trifonov a > 1/5
A6 local Euler-factor and positivity checks: 105
A6 uniform base 3 (all odd D): U_unram <= 3.66446, S_unram <= 1.60795, 2S/(b-1) <= 1.60795, (U+(b-2)S)/(b-1) <= 2.63620
A6 uniform base 3 (D==5 mod 8): U_unram <= 2.03851, S_unram <= 1.48956, 2S/(b-1) <= 1.48956, (U+(b-2)S)/(b-1) <= 1.76404
A6 uniform base 5 (all odd D): U_unram <= 13.61554, S_unram <= 2.47245, 2S/(b-1) <= 1.23623, (U+(b-2)S)/(b-1) <= 5.25822
A6 uniform base 5 (D==5 mod 8): U_unram <= 3.99579, S_unram <= 2.17951, 2S/(b-1) <= 1.08976, (U+(b-2)S)/(b-1) <= 2.63358
A6 uniform base 7 (all odd D): U_unram <= 66.91082, S_unram <= 3.92128, 2S/(b-1) <= 1.30710, (U+(b-2)S)/(b-1) <= 14.41954
A6 uniform base 7 (D==5 mod 8): U_unram <= 9.11873, S_unram <= 3.42768, 2S/(b-1) <= 1.14256, (U+(b-2)S)/(b-1) <= 4.37619
A6 base 3, D=-3: free mean in [1.85739, 1.86496], digit-sum limsup <= 1.67898, SN for k >= 2, dead/D+<1 for k >= 2
A6 base 3, D=-4: free mean in [2.13692, 2.14564], digit-sum limsup <= 1.71831, SN for k >= 2, dead/D+<1 for k >= 2
A6 base 3, D=5: free mean in [1.71174, 1.71872], digit-sum limsup <= 1.63811, SN for k >= 2, dead/D+<1 for k >= 2
A6 base 3, D=8: free mean in [2.05902, 2.06741], digit-sum limsup <= 1.71451, SN for k >= 2, dead/D+<1 for k >= 2
A6 base 3, D=13: free mean in [1.98278, 1.99087], digit-sum limsup <= 1.58042, SN for k >= 2, dead/D+<1 for k >= 2
A6 base 3, D=-7: free mean in [2.98984, 3.00203], digit-sum limsup <= 1.73314, SN for k >= 2, dead/D+<1 for k >= 3
A6 base 3, D=-8: free mean in [2.52607, 2.53636], digit-sum limsup <= 1.74761, SN for k >= 2, dead/D+<1 for k >= 3
A6 base 3, D=-11: free mean in [2.11218, 2.12080], digit-sum limsup <= 1.59908, SN for k >= 2, dead/D+<1 for k >= 2
A6 base 3, D=12: free mean in [2.46722, 2.47727], digit-sum limsup <= 1.97608, SN for k >= 2, dead/D+<1 for k >= 3
A6 base 3, D=17: free mean in [2.83048, 2.84202], digit-sum limsup <= 1.65184, SN for k >= 2, dead/D+<1 for k >= 3
A6 base 3, D=-19: free mean in [1.69738, 1.70431], digit-sum limsup <= 1.52906, SN for k >= 2, dead/D+<1 for k >= 2
A6 base 3, D=21: free mean in [2.12520, 2.13386], digit-sum limsup <= 1.85689, SN for k >= 2, dead/D+<1 for k >= 2
A6 base 3, D=-23: free mean in [3.48203, 3.49622], digit-sum limsup <= 1.66523, SN for k >= 2, dead/D+<1 for k >= 3
A6 base 3, D=-43: free mean in [1.54032, 1.54661], digit-sum limsup <= 1.48714, SN for k >= 2, dead/D+<1 for k >= 2
A6 base 3, D=-67: free mean in [1.51652, 1.52270], digit-sum limsup <= 1.47567, SN for k >= 2, dead/D+<1 for k >= 2
A6 base 3, D=-163: free mean in [1.49850, 1.50462], digit-sum limsup <= 1.46335, SN for k >= 2, dead/D+<1 for k >= 2
A6 base 5, D=-3: free mean in [3.93994, 3.97260], digit-sum limsup <= 2.73399, SN for k >= 2, dead/D+<1 for k >= 4
A6 base 5, D=-4: free mean in [4.82919, 4.86921], digit-sum limsup <= 2.72075, SN for k >= 2, dead/D+<1 for k >= 4
A6 base 5, D=5: free mean in [3.44015, 3.46867], digit-sum limsup <= 2.65007, SN for k >= 2, dead/D+<1 for k >= 3
A6 base 5, D=8: free mean in [4.61316, 4.65139], digit-sum limsup <= 2.71072, SN for k >= 2, dead/D+<1 for k >= 4
A6 base 5, D=-11: free mean in [4.56975, 4.60762], digit-sum limsup <= 2.51184, SN for k >= 2, dead/D+<1 for k >= 4
A6 base 5, D=13: free mean in [4.19657, 4.23135], digit-sum limsup <= 2.45608, SN for k >= 2, dead/D+<1 for k >= 3
A6 base 5, D=-19: free mean in [2.99344, 3.01826], digit-sum limsup <= 2.31510, SN for k >= 2, dead/D+<1 for k >= 3
A6 base 7, D=-3: free mean in [8.93087, 9.04479], digit-sum limsup <= 5.02149, SN for k >= 2, dead/D+<1 for k >= 6
A6 base 7, D=-4: free mean in [11.59086, 11.73843], digit-sum limsup <= 5.00664, SN for k >= 2, dead/D+<1 for k >= 7
A6 base 7, D=5: free mean in [7.07441, 7.16466], digit-sum limsup <= 4.61327, SN for k >= 2, dead/D+<1 for k >= 6
A6 base 7, D=-7: free mean in [45.69570, 46.27699], digit-sum limsup <= 4.92741, SN for k >= 2, dead/D+<1 for k >= 12
A6 base 7, D=8: free mean in [10.79954, 10.93704], digit-sum limsup <= 4.95916, SN for k >= 2, dead/D+<1 for k >= 6
A6 base 7, D=-11: free mean in [11.15628, 11.29859], digit-sum limsup <= 4.22926, SN for k >= 2, dead/D+<1 for k >= 6
A6 base 7, D=13: free mean in [9.76102, 9.88553], digit-sum limsup <= 4.05820, SN for k >= 2, dead/D+<1 for k >= 6
A6 base 7, D=-19: free mean in [5.58188, 5.65309], digit-sum limsup <= 3.72372, SN for k >= 2, dead/D+<1 for k >= 5
A6 automaton base 2, (p,q)=(1,1): states=3, A_inf(1,1)=1/3 (~0.333333)
A6 automaton base 2, (p,q)=(1,2): states=4, A_inf(1,2)=3/7 (~0.428571)
A6 automaton base 2, (p,q)=(1,3): states=5, A_inf(1,3)=7/15 (~0.466666)
A6 automaton base 2, (p,q)=(2,3): states=6, A_inf(1,3/2)=12/31 (~0.387096)
A6 automaton base 2, (p,q)=(3,4): states=8, A_inf(1,4/3)=47/127 (~0.370078)
A6 automaton base 2, (p,q)=(3,5): states=9, A_inf(1,5/3)=307/765 (~0.401307)
A6 automaton base 3, (p,q)=(1,1): states=3, A_inf(1,1)=1/2 (~0.500000)
A6 automaton base 3, (p,q)=(1,2): states=4, A_inf(1,2)=8/13 (~0.615384)
A6 automaton base 3, (p,q)=(1,3): states=5, A_inf(1,3)=13/20 (~0.650000)
A6 automaton base 3, (p,q)=(2,3): states=6, A_inf(1,3/2)=68/121 (~0.561983)
A6 automaton base 3, (p,q)=(3,4): states=8, A_inf(1,4/3)=592/1093 (~0.541628)
A6 automaton base 3, (p,q)=(3,5): states=9, A_inf(1,5/3)=951/1640 (~0.579878)
A6 automaton base 5, (p,q)=(1,1): states=3, A_inf(1,1)=2/3 (~0.666666)
A6 automaton base 5, (p,q)=(1,2): states=4, A_inf(1,2)=24/31 (~0.774193)
A6 automaton base 5, (p,q)=(1,3): states=5, A_inf(1,3)=31/39 (~0.794871)
A6 automaton base 5, (p,q)=(2,3): states=6, A_inf(1,3/2)=564/781 (~0.722151)
A6 automaton base 5, (p,q)=(3,4): states=8, A_inf(1,4/3)=13744/19531 (~0.703701)
A6 automaton base 5, (p,q)=(3,5): states=9, A_inf(1,5/3)=54163/73242 (~0.739507)
A6 rational-weight subadditivity/submultiplicativity checks: 2178
ALL CHECKS PASSED: 21329 [exact] + 104 [encl] = 21433 zero-float checks
```
