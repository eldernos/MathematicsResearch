# Phase 60 Wave II — Paired ternary floors and proportional returns

**Paper proof with External input.** Let \(Q_n=3^n\), \(P_n=\lfloor Q_n\varphi\rfloor\), \(S_n=\lfloor Q_n\sqrt5\rfloor\), where \(\varphi=(1+\sqrt5)/2\). Set \(F_n=Q_n^2+P_nQ_n-P_n^2\) and \(D_n=5Q_n^2-S_n^2\). For every fixed \(0<\varepsilon<1/2\), uniformly over \(\varepsilon n\le n-m\le(1-\varepsilon)n\), the gcd of either norm at cut \(m\) with either norm at cut \(n\) is \(3^{o(n)}\). All exceptional surfaces in the three-variable lift can be eliminated in this range. At the same cut the carry-one gcd is also \(3^{o(n)}\), while the carry-zero gcd is exactly \(F_n\).

**Paper proof (with External input for the final $o(n)$ bound).** For every irrational \(x\) and each trit \(d\), at least one of \(x,2x\) has cofinally many occurrences of \(d\). Phase 56 already ruled out simultaneous eventual omission of \(1\). The same carry calculation gives a two-run description for \(d=0,2\), and with restricted-denominator approximation (**External input**, §4) implies that simultaneous \(d\)-free windows have length \(o(n)\) at cut \(n\) for an algebraic irrational \(x\). **Open.** Full-alphabet recurrence of \(\varphi\) (`OB-02`) remains open. [Track C](w1-c-phi-ternary-astra.md) · [Track D](w1-d-gcd-lit-neon.md) · [Hail](w1-hail-engine-sol.md)

## 1. The fixed paired-norm gcd

**External input.** Use Schlickewei's \(p\)-adic Subspace Theorem in Evertse's May 2011 notes, Theorem 1.1, (1.1) with as many forms as coordinates. For a fixed finite place set and independent algebraic linear forms at each place, primitive integer vectors whose absolute-value product is \(O(\|\mathbf z\|_\infty^{-\delta})\) for fixed \(\delta>0\) lie in finitely many proper rational subspaces. Here the places are \(\infty,3\), the finite-place forms have rational coefficients, and \(|3|_3=1/3\). The source statement and its prime-power approximation example were checked on 2026-12-11. The floor-gcd theorem and the lift are independent of rational \(\mathit{abc}\). [Evertse, *The \(p\)-adic Subspace Theorem*, §1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

**Paper proof with External input.** Phase 59, §3, gives \(\gcd(|f(\lfloor 3^n\alpha\rfloor,3^n)|,|g(\lfloor 3^n\alpha\rfloor,3^n)|)=3^{o(n)}\) for fixed coprime nonzero \(f,g\in\mathbb Z[X,Y]\) and fixed positive algebraic irrational \(\alpha\). Its §2 also gives \(3^{v_3(f(\lfloor 3^n\alpha\rfloor,3^n))}=3^{o(n)}\) if \(Y\nmid f\). Track D checked inhomogeneous inputs, primitive normalization, and the elimination of every exceptional curve for these two-variable statements. [Phase 59, §§2–3](../phase59/w2-ex-ternary-a1c2-astra.md) · [Track D, §1](w1-d-gcd-lit-neon.md)

Put \(M=4X-2Y+1\) and \(F=Y^2+XY-X^2\). On \(M=0\) the restriction of \(F\) is \((20Y^2-1)/16\). Since \(M\) is linear and irreducible, both \((F,M)\) and \((M,20Y^2-1)\) are fixed coprime pairs in \(\mathbb Q[X,Y]\). With \(M_n=M(P_n,Q_n)\), the identity \(16F_n+(M_n-1)^2=20Q_n^2\) and oddness of \(M_n\) give

$$
g_n=\gcd(F_n,M_n)=\gcd(M_n,20Q_n^2-1)=3^{o(n)} .
$$

Here \(3^{o(n)}\) specifies the scale of the logarithm. The equality between gcds is exact at every cut, including \(n=0\). Both inputs are positive, \(g_n\) is prime to 30, and the asymptotic applies regardless of carry. With \(u_n=\{Q_n\varphi\}\), \(c_n=\lfloor2u_n\rfloor\), the identity \(S_n=2P_n-Q_n+c_n\) gives \(D_n=4F_n-c_nM_n\). Thus

$$
\gcd(F_n,D_n)=
\begin{cases}
F_n & c_n=0,\\
g_n & c_n=1.
\end{cases}
$$

In the zero-carry formula the value \(F_n=\sqrt5 Q_nu_n-u_n^2=3^{n+o(n)}\) follows from \(0<u_n<1\) and the restricted-denominator bound \(u_n>Q_n^{-\delta}\) eventually for every \(\delta>0\). This is the branch with polynomial dependence \(D_n=4F_n\).

**Paper proof.** For a block of length \(h\) in \(\varphi\) with value \(a\), set \(B=3^h\). Transport of \(M\) and \(20Q^2-1\) gives \(\gcd(g_n,g_{n+h})\mid\gcd(4a+1-B,B^2-1)\). Under \(1\)-omission the carry-one cuts precede a \(2\). Between adjacent such cuts \(a=2b\) and \(B=3b\) for \(b=3^{h-1}\). A common divisor divides \(5b+1\) and \(9b^2-1\), hence divides \(25(9b^2-1)\equiv-16\) modulo that divisor. Oddness forces coprimality. This restricts repeated primes, and the theorem above supplies the subpower upper bound at each cut.

## 2. Nonvanishing on the three-variable lifts

**Paper proof with External input.** Fix \(\alpha=\varphi\) or \(\sqrt5\) and write \(X_j=\lfloor 3^j\alpha\rfloor\). For \(m<n\) put \(Q=3^n,\ A=3^{n-m},\ w=X_n-A X_m,\ \theta_n=(n-m)/n\). If \(\theta_n\) ranges over a compact subinterval of \((0,1)\), each nonzero \(H\in\mathbb Q[X,Y,W]\) has only finitely many zeros at \((X_n,Q,w)\). This applies to every avoiding subsequence of genuine cuts.

Start with infinitely many zero pairs, take \(\theta_n\to\theta\in(0,1)\), and fix \(k\ge\deg H\). In the space \(R_k\) of rational polynomials of total degree at most \(k\), choose an infinite subsequence with the dimension of the rational evaluation span minimal among its infinite subsequences. Let \(K\subset R_k\) be the common vanishing space on that subsequence. It contains \(H\), and \(R_k/K\) has dimension at least two since the evaluations of \(1,Y\) remain independent at unbounded \(n\).

At infinity use monomials in \(E=X-\alpha Y,Y,W\), with upper growth weights \(0,1,\theta\). At \(3\) use monomials in \(U=X-W,Y,W\), with lower valuation weights \(\theta,1,0\). Indeed \(|E|_\infty<1,\ 0\le w<A,\ U=A X_m,\ |Y|_3=Q^{-1}\). The bounds on individual evaluations use \(\theta_n\) in place of \(\theta\). Use the common algebraic coordinates

$$
E=X-\alpha Y,\qquad Y=Y,\qquad V=X-W-\alpha Y=E-W=U-\alpha Y .
$$

Give \(E^aY^bV^c\) weight \(b+\theta c\). At infinity its highest-weight term in the adapted variables is \((-1)^c E^aY^bW^c\). At \(3\) its lowest-weight term is \(U^cY^bW^a\), using \(E=U+W-\alpha Y\). These initial monomials are distinct. This compares polynomial filtrations over \(\mathbb Q(\sqrt5)\) with coefficients of weight zero. The \(3\)-adic bounds on evaluations still use the rational \(U,Y,W\) basis.

Extend \(K\) to \(\mathbb Q(\sqrt5)\). Let \(\Delta\) be the sum of its descending pivot weights at infinity minus the sum of its ascending pivot weights at \(3\). Both sums can equivalently be computed in the common monomials. For a cut between any consecutive weight grades the difference of counts of pivots above that cut is

$$
\dim K-\dim(K\cap R_{\le\lambda})-\dim(K\cap R_{>\lambda})\ \ge\ 0,
$$

where \(R_{\le\lambda},R_{>\lambda}\) are spanned by the indicated monomials within degree \(k\). The descending pivots count the rank of projection on the grades above the cut. The ascending pivots above the cut count the subspace supported there. Summing these differences with the positive grade gaps shows \(\Delta\ge0\), with equality exactly when \(K\) splits into its weight grades. This comparison includes rational \(\theta\) and all ties.

In fact \(\Delta>0\). Let \(\alpha'\) be the conjugate of \(\alpha\), and write \(\gamma=\alpha'-\alpha\). In the common coordinates coefficient conjugation sends \(K\) to its translate under \((E,V)\mapsto(E+\gamma Y,V+\gamma Y)\), by rationality in \(X,Y,W\). If \(K\) were graded, its conjugate would be graded as well. The translation adds only strictly higher weights and induces the identity on each associated grade. Two graded spaces with the same associated grades are equal. Thus \(K\) would be invariant under the translation. Iterating it and interpolating the translation parameter gives invariance under \(Y(\partial_E+\partial_V)\). On a homogeneous weight vector its two terms raise weights by \(1\) and \(1-\theta\), respectively. Gradedness gives invariance under \(Y\partial_E\) and \(Y\partial_V\) separately. In a nonzero element of \(K\), select a nonzero coefficient of \(E^aV^c\) with maximal \(a+c\), viewing coefficients as polynomials in \(Y\). Applying \((Y\partial_E)^a(Y\partial_V)^c\) produces a nonzero polynomial in \(Y\) in \(K\). It cannot vanish at unbounded \(Q=3^n\). This proves strictness.

At each place choose the complementary monomials after deleting the relation pivots. They form bases of the corresponding scalar extensions of \(R_k/K\). Evaluate a fixed rational basis of this quotient, represented by integer polynomials, including \(1\), to obtain a primitive vector \(\mathbf z\) of height \(O(Q^k)\). Each complementary basis gives independent linear forms on \(\mathbf z\), algebraic at \(\infty\) and rational at \(3\). The whole-space weight sums at the two places agree by permutation of the monomials. Deleting pivots leaves a product bounded by \(O(Q^{-\Delta+O_k(|\theta_n-\theta|)})\), power-small in the height for all sufficiently large pairs. The Subspace Theorem gives an additional rational relation on an infinite subsequence, independent of \(K\), contradicting the minimal evaluation rank.

The proportional-gap hypothesis matters for this nonvanishing statement. For fixed \(m\), the genuine points satisfy \(3^m(X-W)-X_mY=0\) and \(\theta_n\to1\). For fixed \(n-m\), some block value \(w_0\) occurs at infinitely many cuts, giving \(W-w_0=0\) and \(\theta_n\to0\). The rational model \(\alpha=14/13\) with \(n=6r,\ m=3r\) gives \(13w+1=A\), hence \((13W+1)^2-Y=0\) at \(\theta_n=1/2\). It has the purely periodic \(1\)-free fractional word \(\overline{002}\). The nontrivial conjugate supplies the strict weight loss for the genuine roots.

## 3. The two-cut gcd after eliminating the surfaces

**Paper proof with External input.** In the \(\sqrt5\) lift write \(N=5Y^2-X^2\), \(G=W(2X-W)\). In the \(\varphi\) lift use \(N=Y^2+XY-X^2\), \(G=W(2X-Y-W)\). At every pair of cuts \(N(X_n,Q,w)+G(X_n,Q,w)=A^2N(X_m,3^m,0)\). In each lift \(N,G\) are coprime, since every linear factor of \(G\) depends on \(W\) and \(N\) is independent of \(W\). Their homogeneous ideal in three variables has Krull height two. In degree at most \(k\ge2\) its vector-space codimension is exactly

$$
\binom{k+3}{3}-2\binom{k+1}{3}+\binom{k-1}{3}=4k .
$$

Indeed the syzygies of the two generators are multiples of \((-G,N)\) by coprimality. Binomial terms with top less than three are zero.

This construction also handles cross norms. In the \(\varphi\) lift take \(J=4N-c(4X-2Y+c)\) and \(a=4\), so \(J(X_n,Q,w)=D_n\). In the \(\sqrt5\) lift take \(J=5Y^2-(X-c)^2\) and \(a=1\), so \(J(X_n,Q,w)=4F_n\). Fix the branch \(c=c_n\in\{0,1\}\) separately. The gcd of the earlier norm and the actual terminal norm divides both evaluations of \(J,\ a(N+G)-J\). Their highest homogeneous forms are \(aN,aG\). The span of their monomial multiples of degree at most \(k-2\) has codimension at most \(4k\) in \(R_k\). Lift an independent homogeneous family of the dimension just computed, grade by grade, using identical linear combinations of monomial multiples of the two full polynomials. The lifts are independent by descending degree.

For any of these pairs choose a rational basis of the indicated span, clear all fixed denominators in its two-generator representations, and evaluate it. Its dimension is \(L_k\ge\binom{k+3}{3}-4k\), and each coordinate is divisible by the gcd under study. The vector is nonzero for sufficiently large proportional cuts by §2. At infinity and \(3\), use respectively descending and ascending pivots for this span. The full ambient sums are both \((1+\theta)\binom{k+3}{4}\). The combined absolute-value product is \(O(Q^{4k^2+2kL_k|\theta_n-\theta|})\). At most \(4k\) finite-place pivots are missing, each of weight at most \(k\), and the error accounts for using forms fixed at the limit slope. Fixed denominators of the finite-place rows can be cleared. If the prime-to-3 gcd is at least \(Q^\eta\) along an infinite sequence, dividing the evaluation vector by its integer content saves at least \(Q^{\eta L_k}\) in the combined product. Take \(k\) fixed with \(\eta L_k>4k^2\) and pass to a subsequence with \(\theta_n\to\theta\). The Subspace Theorem gives a nonzero polynomial vanishing at infinitely many lifted points, excluded by §2. The \(3\)-part is subpower by the fixed-prime theorem of §1 applied to the terminal norm, whose polynomial is not divisible by \(Y\). This makes the two-cut gcd bound uniform on the proportional range and removes the former exceptional-surface proviso.

## 4. Digit omissions, parity and the remaining implication

**Paper proof.** For an irrational \(x\), let \(a,b\) be the next ternary digits of \(x,2x\), and let \(c,c'\) be the doubling carries before and after those digits. The carry rule \(b=2a+c'-3c\) gives six transitions with labels \((a,b)\).

- \(0\to0\) has \((0,0),(1,2)\), and \(0\to1\) has \((0,1)\).
- \(1\to1\) has \((1,0),(2,2)\), and \(1\to0\) has \((2,1)\).

Deleting every label containing the common omitted digit \(1\) leaves the loops \((0,0),(2,2)\). For \(0\) it leaves the loops \((1,2),(2,2)\) and the bridge \((2,1)\) from carry 1 to carry 0. For \(2\) it leaves the loops \((0,0),(1,0)\) and the bridge \((0,1)\) in the reverse direction. In each case a path has at most one bridge. A perpetual path therefore forces a constant \(x\)-tail, making \(x\) rational. The loop phases in the closed cells are exactly the endpoints \(0,1\) for \(1\), \(1/2,1\) for \(0\), and \(0,1/2\) for \(2\). The affine branches at phase \(1\) (and at phase \(1/2\) in the \(d=0\) case, coming from the open carry-\(0\) cell \((1,2,0)\) just below \(1/2\), whereas exact \(u=1/2\) has \(c=1\) and \((a,b)=(1,0)\) for the \(d=2\) right-limit loop) use the left limit. This proves the Hail boundary-cycle conclusion independently of any bands.

**Paper proof with External input.** Every finite joint-omission window reads at most two constant runs in \(x\), because the bridge trit equals the loop trit at its initial carry. For an algebraic irrational \(x\), a constant run of length \(L\) beginning just after cut \(n\) approximates its phase by \(0,1/2\) or \(1\) to within \(3^{-L}\). The prime-power approximation bound applied to \(2x\) forces \(L=o(n)\). If there are two runs, the second starts at \(n+o(n)\), and their total length is \(o(n)\). In particular, for each \(\delta>0\) all sufficiently late windows of length \(\lceil\delta n\rceil\) contain each digit somewhere across the two expansions. If one expansion eventually omits \(d\), the other supplies \(d\) in those windows.

For \(x=\varphi\), the fractional digits of \(2x\) are those of \(\sqrt5\). Phase 56's **ternary_full_alphabet_goldenRatio_iff** makes full recurrence of \(\varphi\) equivalent to recurrence of \(1\) in both constants. The prior Phase 56 exchange already proves joint \(1\)-omission impossible and bounds the remaining middle-digit gaps under that avoidance hypothesis. The common-\(0\) and common-\(2\) statements and their explicit carry classification add the outer-digit cases to that repository result. This comparison concerns the named repository statements. [Phase 56 Lean theorems](../../NormalityChecker/Phase56ClassicalRecurrence.lean) · [Phase 56 exchange, §3](../phase56/w2-ex-ternary-norm-carry-sol.md)

**Finite certificate.** Rebuilding Hail's 2,334-cell phase partition gives 2, 7, 11 cells reaching cycles for joint omission of \(1,0,2\), respectively. All cycles are endpoint loops. With only \(\varphi\) omitting \(1\), the period-11 rational phase \(22144/88573\) stays interior even when Hail's \(\varphi\) and wide companion phase bands are forbidden. It reads \(02020202022\) in the first coordinate and \(11111111121\) in the companion. These Hail bands are tested on the fractional phases \(u,\{2u\}\). Track C's forcing bands test the raw square residues \(R_n/Q_n,T_n/Q_n\). [Hail worker](../../scripts/phase60_hail_phi.py) · [Paired floor packet](manifests/p60-phi-paired-floors-results.json)

**Paper proof with finite rational comparisons.** For the raw thresholds, allow any concatenation of \(02\) and \(002\) as \(\varphi\)-phase trits. At positions starting with \(2\) the phase is bounded by the extrema from repeating the longest and shortest gaps. The \(2\)-starting phases are contained in \(I=[9/13,3/4]\), where \(I\) denotes a real interval. The four refined phase intervals are \(I/3,\ I/9,\ (2+I/3)/3,\ (2+I/9)/3\). For each \(Q\ge3^{12}\), evaluate the raw phase formulas

$$
r_Q(u)=\{-\sqrt5\,u+u^2/Q\},\qquad
t_Q(u)=\{-2\sqrt5\,v+v^2/Q\},\qquad v=\{2u\}.
$$

On these intervals \(r_Q\) misses all three \(A\) bands and \(t_Q\) misses \(N\). In interval order the wide-hit flags are false, true, false, true. Both wide-hit intervals have \(j-c\) odd, where \(j=\lceil2\sqrt5\,v-v^2/Q\rceil\) and \(c=\lfloor2u\rfloor\), so they miss \(W_{\rm even}\). The rational comparisons allow the full \(1/Q\) error and keep endpoints strict. Each pair of wide hits from a double-zero gap is separated from the next pair by an \(I/3\) position. Non-eventually-periodic gap choices give irrational symbolic phases, with at most two consecutive wide hits and no hits in the forcing union. These phases obey the phase dynamics and parity branch as a relaxation of the fixed-root floor orbit.

**Open.** There is no derivation of \(Q^\delta\)-size gcds on unbounded cuts for a fixed coprime polynomial pair from \(1\)-omission alone. Omission constrains the carries and successive block words. These yield the divisibility and adjacent coprimality in §1, and the growing-block polynomial controlled in §3, all upper restrictions on gcds. An elementary control for the fixed-pair step is the rational phase \(14/13\). Its prefixes \(P=\lfloor(14/13)Q\rfloor\) obey \(13P=14Q-r\), where \(r\in\{1,3,9\}\). Evaluating the same \(F,M\) gives a gcd dividing the nonzero constant \(20(4r-13)^2-900\), since \(13M=30Q+13-4r\). This shows the insufficiency of the digit and transport identities alone. For the genuine fixed root, the established upper bounds would contradict such a lower bound under hypothetical avoidance.

**Conditional.** For genuine cuts \(n\ge12\), the one-cut target of phase length strictly greater than \(30.352\%\) is

$$
\mathcal H_n=
\{R_n/Q_n\in A\}\ \cup\ \{T_n/Q_n\in N\}\
\cup\ \{T_n/Q_n\in W,\ T_n\equiv0\bmod2\}.
$$

Here \(R_n=P_n^2\bmod Q_n,\ T_n=S_n^2\bmod Q_n\), \(A=(345,419)/1000\cup(669,709)/1000\cup(172,212)/1000\), \(W=[4/81,1/2]\) and \(N=[0,1/20000]\). Cofinal membership in this union suffices for cofinal full-alphabet recurrence. In the \(A,N\) cases bounded forward windows directly give all digits of \(\varphi\). In the even-wide case a \(1\) occurs in each expansion within two places, using the parity criterion. The Phase 56 equivalence then supplies both outer trits of \(\varphi\) when those visits are cofinal. [Track C, §1](w1-c-phi-ternary-astra.md)

**Open.** The missing implication for this target is from the fixed-root arithmetic to **cofinal entry of the genuine paired orbit in \(\mathcal H_n\)**, equivalently exclusion of an eventual \(\mathcal H_n\)-avoiding tail. For recurrence itself the exact remaining obstruction is eventual omission of \(1\) in either one of the two expansions, since simultaneous omission is impossible. Track C's \(\overline{0022}\) argument excludes proportional consecutive runs of odd-wide visits. The four-interval control shows why these short-run bounds, same-digit coupled exclusion, and phase length still permit symbolic avoidance. The new gcd upper bounds hold on genuine avoiding returns as well. A gcd contradiction would still require an arithmetic lower-bound implication from single-expansion avoidance.

## Verification receipt

**Finite certificate.** The standalone verifier uses standard-library integer and rational arithmetic. Its embedded AST audit rejects floating-point and complex literals and names, true division, and assertions, and checks nine negative fixtures. It verifies same-cut identities and wide parity on cuts 0–2,048, 349 adjacent \(2\,0^*\,2\) links, and all 32,640 two-cut pairs \(1\le m<n\le256\), including 16,512 in the range \(1/4\le(n-m)/n\le3/4\). The ideal calculation checks both degree filtrations for \(2\le k\le8\) by exact rational rank. The 1,045 weighted monomial checks include ties and verify initial terms and the triangular formal conjugation shift. It also checks the joint-omission graph, the exact interior witness, the four raw control intervals, the strict phase lower bound and the rational surface examples. The genuine raw-square scan counts 387 even and 421 odd wide hits, a longest odd-wide run of eight, and zero narrow hits within the tested ranges. The asymptotic claims use the paper arguments above.

The checked-out receipt was 28da3c13618aadf70d8c002d9a2c02e8aaaef29e, descending from verified Phase 59 mathematics at 3d2f23779f8f7aca95a7f16a57007949ee0d33fb. Relevant Wave I inputs were present in the working tree. The same script bytes ran in both modes on Windows CPython 3.13.13 and Hail Linux x86-64 CPython 3.14.4, on Hail via a memory-backed file descriptor. All four executions exited zero with empty stderr and byte-identical LF stdout. The script bytes matched before and after replay.

    python -I -B scripts/phase60_w2_ex_ternary_cd_sol.py
    python -I -B -O scripts/phase60_w2_ex_ternary_cd_sol.py

- Script SHA-256, 15,143 bytes — e88e2a5d1bab9e16c6a78e5511b7517d0743b6d895ed3dc55795ff226844d020.
- Stdout SHA-256, 590 bytes — 8ef6e645fef493dba0ccd753ff2bfcde2b293105c73a00ca7bbc94c6c2e2f2c5.

The new proofs received a self-review. Cross-provider review is not independent human peer review. [Standalone verifier](../../scripts/phase60_w2_ex_ternary_cd_sol.py)
