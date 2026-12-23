# Phase 87 A2 · Full referee review of the fixed-visit count

**Verified for revision.** For \(x=\ln 2\) and \(y_n=\|2^n x\|\) the pinned note proves, for every sufficiently large integer \(N\),

~~~math
V(N)=\#\{0\le n<N:y_n\ge 106/257\}
\gg\frac{(\log N)^{5/4}}{(\log\log N)^{3/4}}.
~~~

In particular \(V(N)/\log N\to\infty\), and every exponent \(1+\eta\) with \(0<\eta<1/4\) is admissible. Each such visit is one interval test and forces \(\|3\cdot 2^n x\|\ge 61/257\). The same order holds on \([\lceil\sqrt N\rceil,N)\). Positive density, a positive power of \(N\), and a specified recurrent ternary digit remain open. The argument is a **paper proof**. It uses classical algebraic geometry and complex analysis. It does not assume Liu–Jiang–Zhang Theorem 1 or Krisman Theorem 1.2. Those two sources enter only as a dependency boundary and as a separate conditional comparison. Cross-model review is not independent human peer review.

Review base `2b308f095e7949a5dc0570e58d09eab41dcfa628`. Candidate `44b4727df41ecee2ff5b1748b2daaaff4daee764`. I read `AGENTS.md` and [dispatch A2](../../docs/phase87-dispatch.md) at the review base, then the three blobs of `44b4727d:notes/phase87/Visits` by `git show`. I compared [Literal](../../notes/phase86/Logarithm/Literal.md), [CC-76](../../notes/phase86/Logarithm/Moving.md), [CC-77](../../docs/registry/CC.toml), the [A1 challenge](A1-check.md), and the primary texts of [Liu–Jiang–Zhang, arXiv:2610.10192v3](https://arxiv.org/pdf/2610.10192v3), [Krisman, Hexagon 2612.00426v1](https://hexagonmath.org/pdf/2612.00426v1), [Yu, Hexagon 2612.00356v3](https://hexagonmath.org/pdf/2612.00356v3), [Shallit](https://cs.uwaterloo.ca/~shallit/Papers/scf.pdf) and [Marcovecchio, Theorem 1.1(1)](https://www.impan.pl/shop/publication/transaction/download/product/82234). I tried to break the one-direction exchange, the determinant bounds, the parameter scales and the logarithmic packing. None of those attempts produced a counter-argument.

## Exact recommended scope

Register, if the phase admits the note, the following unconditional statement and no stronger count.

- Object: the unchanged binary shifts of \(\ln 2\).
- Event: \(y_n\ge 106/257\), equivalently fractional part in \([106/257,151/257]\).
- Count: the displayed lower bound (1), for all large \(N\).
- Window form: the same order on \([\lceil\sqrt N\rceil,N)\).
- Moving form, still a lower threshold: for each fixed \(A'>0\), order \((\log N)^{5/4}/(\log\log N)^{7/4}\) hits from below at \(\theta-N^{-A'}\).
- Gap form: \(g_j/n_j\to 0\) for consecutive hits after a late start, with no effective last exception.
- Large-gap count: \(B_J(e)\ll e^{-5}\log^3(2/e)\) for \(0<e\le 1\).

Keep three exclusions visible. The proof gives no bound on the largest exceptional exponent at a fixed accuracy. It gives no positive lower density. Binary transitions forced by a hit are not a specified ternary digit.

The nearest prior registered counts are CC-76, order \(\log N\) from an ordinary measure, and CC-77, \(V(N)/\log N\to\infty\) from Krisman’s unrefereed smooth-denominator theorem. The mathematical difference is an unconditional packing of geometrically separated dyadic approximants of quality \(1+1/d\), with \(d\) growing slowly with \(N\). An ordinary irrationality exponent, even exponent two, does not give that packing: the Kempner control in §1 has only logarithmically many fixed-level visits.

## 1. Sharpness control

Write \(\kappa=\sum_{j\ge 0}2^{-2^j}\). After a late shift the next one-bit sits at the following power of two. At \(n=D-1\) the distance tends to \(1/2\); otherwise it is at most \(1/4+o(1)\). Thus each fixed level in \((1/3,1/2)\) is met \(\log_2 N+O(1)\) times.

The elementary truncation argument is correct. For the least power of two \(D\) with \(2^D>4Q\), the truncation through \(D\) has odd numerator over \(2^D\), so it differs from \(P/Q\) by at least \(1/(Q 2^D)\). The tail is less than \(2\cdot 2^{-2D}<1/(2Q 2^D)\). Since \(2^{D/2}\le 4Q\), one gets \(|\kappa-P/Q|>1/(32 Q^3)\).

I checked [Shallit, Theorem 11 and the following \(u=2\) example](https://cs.uwaterloo.ca/~shallit/Papers/scf.pdf#page=8). The continued fraction of \(2\kappa\) consists of \(1\)s and \(2\)s. The standard convergent bound then gives \(\|2Q\kappa\|\ge 1/(4Q)\). Independently, the first eighty partial quotients of a 400-digit expansion stayed in \(\{1,2\}\), and the two inequalities \(\|Q\kappa\|\ge 1/(8Q)\) and \(\|2Q\kappa\|\ge 1/(4Q)\) held for every \(1\le Q\le 500\). These are finite checks of a published continued-fraction description. GF-28 records the stronger repository form \(\|Q\kappa\|\ge 1/(8Q)\). Either form shows that exponent two, and therefore Marcovecchio’s published \(\mu(\ln 2)<3.57455391\), cannot by itself improve the logarithmic order of a fixed-level count. I re-read Marcovecchio, Acta Arith. 139, Theorem 1.1(1): the printed inequality is strictly \(\mu(\log 2)<3.57455391\).

The gap identities in §2 are exact. Superlogarithmic growth of \(V(N)\) is equivalent to vanishing mean of \(\log(1+g_j/n_j)\), and to \(B_J(e)=o(J)\) for every fixed \(e>0\). Bounded ratios alone allow every gap to be large, as the Kempner shifts show after a late start.

## 2. Orbit reduction and the approximation (2)

The height recurrence is Literal’s recurrence. At depth three, \(c_3=106/257\). The descent consumes a left run and then a right run. The return threshold \(\ell=b(1-h_b(k))\) lies in \((1/(b+1),1/2)\). The subsampled coordinate evolves by \(F_{b^2}\). The note allows an initial left run at every depth and therefore at most \(2(r+1)\) nonempty runs. A1’s one-run saving is unused and unnecessary: packing charges logarithmic length, and (13) does not multiply by the number of runs.

A run of \(a\) samples at spacing \(u=2^i\) expands by \(2^{u(a-1)}\). Inverting the previous affine maps, each contributing a denominator factor \(2^{2^j}+1\), and undoing the factor two, gives Literal’s bound

~~~math
\bigl|x-P/(D 2^v)\bigr|\le 2^{-v-ua+u},\qquad
D=2\prod_{i=0}^r(2^{2^i}+1)=2(2^{2^{r+1}}-1).
~~~

For \(r=3\) one has \(D=131070\). Clearing the same approximation at a later index \(z\ge v\) costs \(\log_2 D\) and yields (2a). The checker’s first identity \(D=2(2^{16}-1)\) matches this product. No coprimality is used.

The conditional comparison is correctly separated. Krisman Theorem 1.2, page 2, asserts that if \(x=u'\log s+v'\) with \(s\in\mathbb Q_{>0}\setminus\{1\}\), \(u'\in\mathbb Q\setminus\{0\}\) and \(v'\in\mathbb Q\), then \(|x-p/q|>q^{-1-\epsilon}\) for every integer numerator and every sufficiently large denominator supported on a fixed finite prime set. The note takes \((u',s,v')=(1,2,0)\), the primes of \(2D\), and \(\epsilon=1/(2d)\). For fixed \(r\) and \(d\) this excludes long runs eventually, hence \(g_j/n_j\to 0\). That deduction is CC-77’s mechanism. It supplies no polynomial bound for \(B_J(e)\). The products \(2^{2u}-1\) at varying depths are not a fixed prime set; the note’s uniform extension therefore uses its own exception theorem with a \(D\)-dependent cutoff.

## 3. Interpolation and the one-direction exchange

Liu–Jiang–Zhang Theorem 2 and Corollary 4 give moving-centre interpolation after successive weight thresholds independent of the centres. Those successive thresholds compare every pair of distinct normal bases. The logarithm of the resulting weight ratio is not controlled in the source. The candidate re-proves the needed interpolation and replaces that comparison by a single exchange. That is the quantitative change that makes the later packing possible.

The volume hypothesis already includes the factor \((1+3\sigma)^{m+1}\). The weights need only

~~~math
w_1>L_*\max(w_0,v_0),\qquad w_{i+1}>L_* w_i,
~~~

with \(L_*=2C_*\theta^{-m}\) and \(C_*=\max_{1\le k\le m}2k!((m+2)/\sigma)^k\).

The transverse estimate (5) is the standard isolated-length comparison. The lower bound counts monomials of cost below \(\delta=\sigma T/(m+2)\). The upper bound clears rational weights, substitutes powers, and applies Bézout with multiplicity. The cited UIC talk records the classical isolated-zero form of Bézout; the local length statement used here is the same classical bound. The factor \(2\) in \(C_*\) is slack relative to (5).

The exchange itself holds. If \(Y\) is non-constant on a persistent component \(Z\), the positive coordinate directions span the normal quotient: otherwise a nonzero conormal form would be a multiple of \(dY\), so \(Y\) would be constant. If the image of \(D_0=Y\partial_Y+\sum_i\partial_{X_i}\) is nonzero, one replaces a basis coordinate by \(D_0\). The product ratio is \(\theta^{k-1}w_i/v_0\). From \(w_i\ge w_1>L_* v_0\) and \(k\le m\) this ratio exceeds \(2C_*\theta^{k-1-m}\ge 2C_*\). If \(D_0\) is tangent, its flow is \((Ye^s,X+s\mathbf 1)\). Independence of distinct exponential polynomials over polynomials forces every \(Y\)-coefficient to vanish after the translation \(X\mapsto X+s\mathbf 1\), so \(\sum_i\partial_{X_i}\) is tangent and the positive images sum to zero. A non-basis positive image is then nonzero, and exchanging two positive directions produces ratio \(\theta^k w_{\mathrm{larger}}/w_{\mathrm{smaller}}>2C_*\). Both contradictions use only (3). The argument never compares products over arbitrary disjoint index sets.

On a curve the nested derivative components have dimensions in \(\{1,\ldots,m\}\), so two adjacent components agree. Constancy of \(Y\) reduces (6) to the zero-pole count for a non-constant coordinate, using \((1+\sigma)\theta<1\) and distinct centres \(y_j=2^j\). The passage from curves to jets is the usual blow-up: \(A-(1+\sigma)E\) is nef by (6), \(A-E\) is ample by Kleiman, and Serre vanishing produces the required jets for admissible degrees \(H=nR\). The note’s appeal to Stacks 01OF, 01YR and Lazarsfeld §1.4 matches that classical route. Only the eventual degree threshold depends on the centres.

I found no surviving configuration in which two separated bases differ in more than one exchanged direction. The one-exchange lemma is the part of the proof that had to be new relative to Liu–Jiang–Zhang (6), and it holds under the written geometric separation.

## 4. Determinant bounds, scales and the exception theorem

The parameters are explicit. For \(t_0=1/(100d)\),

~~~math
A=1-t_0,\quad B=A+t_0^2,\quad C=(A+2t_0^2)^{-1},\quad
\theta=C^{-2}+t_0^2,\quad\eta=t_0^2,\quad F=t_0^{-3},
~~~

~~~math
m=\lceil 100 t_0^{-2}\log(1/t_0)\rceil,\quad
K=\lfloor C^m\rfloor,\quad w_0=B^{-m},\quad
v_0=2K\theta^m w_0,\quad\sigma=\frac1{20(m+1)}.
~~~

Then \(K(w_0/v_0)\theta^m=1/2\), so the interpolation volume is at most \(e^{3/20}/2<1\). The four contractions \(CB\), \(B/(C\theta)\), \(CA\) and \(A/B\) are each at most \(1-t_0^2/2\) for large \(d\). The margin in (8) expands as \(92 t_0^2+O(t_0^3)\). I checked the displayed expansions at 80 digits for \(d=20,50,100,200,1000\). At \(d=20\) the volume is \(0.580917\ldots\), \((1+\sigma)\theta<1\), the margin is \(2.2913\cdot 10^{-5}\) against \(92 t_0^2=2.3\cdot 10^{-5}\), and \(K/w_0+1/v_0+(CA)^m+(A/B)^m\) is already far smaller than \(t_0^{40}\). The same signs persist at the larger values. Thus the note’s “sufficiently large \(d\)” is effective in principle, with enormous but finite \(m=O(d^2\log d)\).

The matrix (9) is Liu–Jiang–Zhang’s moving-centre matrix with \(y_j=2^j\) and \(c_{ji}=j p_i/q_i\). Truncating \(\log(1+t)\) to \(G_i\) is an invertible filtered substitution. For arbitrarily large admissible \(H\) a nonzero maximal minor exists.

The arithmetic lower bound uses Yu’s common-base decomposition, as rewritten for logarithms by Krisman, with common base \(2\). After scaling columns by \(q^\alpha\) and rows by \(D_H q^{-\beta}\), each row is an integer combination of vectors labelled by \((j,a,l)\). Distinct labels are forced in a nonzero determinant term. At least \((1-\eta)M\) labels have large weight, and each contributes a power of two of size about \(AH/\log 2\). Undoing the scaling costs one unit from the cleared powers of two and at most \((1+\log D)/w_*\) from the cofactor \(D\) and the ceiling \(w_i=\lceil v_i\log 2\rceil\). The least-common-multiple cost is at most \(4HFm/v_0\). This is (11):

~~~math
\frac{\log|\Delta|}{MH}\ge -1+A(1-\eta)-\frac{1+\log D}{w_*}-\frac{4Fm}{v_0}.
~~~

The gain is \(+A(1-\eta)\). Krisman’s printed proof has the same sign: the scaled determinant is large because it is divisible by a high power of the common base, and the column cost is \(1\). A PDF text extraction that displays \(-A(1-\eta)\) is incompatible with that proof and with the sentence “the gain \(A(1-\eta)\)”.

The analytic upper bound translates rows by \(e^{jx}=2^j\). This identity is special to the initialized logarithm. Approximation errors of size \(2^{-\nu v_i}/D\) produce scalars of size \(\exp(-\nu w\cdot(a-\beta)+O(H/w_*))\). If most labels are heavy, the exponent is \(-\nu(A(1-\eta)-\theta)\). If at least \(\eta M\) labels are light, they collide among at most \(N_A\) multi-indices and the Taylor degrees are distinct, giving decay \(2^{-\sum\binom{r_a}{2}}\). The choice (10) makes that collision branch at most \(e^{-2MH}\). The remaining geometric series and the \(M!\) cost are \(o(MH)\). This is (12).

Comparing (11) and (12) after \(H\to\infty\), the collision branch sits near \(-2\), while the lower bound sits near \(-t_0\). The heavy branch differs from the lower bound by the margin \(92 t_0^2+O(t_0^3)\). The error terms in (8) are \(o(t_0^2)\). The two bounds therefore contradict for large \(d\), uniformly in the cofactor \(D\) once \(w_*\) is large. Only a finite tuple of approximants is assumed. The onset in \(H\) may depend on those centres; the weight thresholds and the cutoff \(U_d(1+\log D)\) do not. This proves the exception theorem: no \(m\) members of \(\mathcal E_d(D)\) can satisfy (7). Greedy extraction then covers every late exception by fewer than \(m\) intervals \([a,R_d a)\).

The determinant argument does not bound the last exception. That limitation is stated, and it is the correct one: interpolation supplies existence of some large admissible degree, with no estimate of the centre-dependent threshold.

## 5. Packing and the passage to (1)

Miss intervals in \([P,N)\) are partitioned into run pieces, including unsampled indices. Logarithmic length is \(\log(b/v)\). The cutoff \(P\ge d(2^r+\log_2 D)\) makes every short run of logarithmic length at most \(2/d\), because \(ua/v<2/d\) and \(\log(1+x)\le x\).

A long run produces exceptional integers at every index from its start \(v\) through

~~~math
h=\bigl\lfloor(v+ua-u-\log_2 D)/(1+1/d)\bigr\rfloor\ge v.
~~~

The inequality \(v+ua<4h\) holds for \(d\ge 2\). Dilating the exceptional cover from \([a,R_d a)\) to \([a,4R_d a)\) therefore covers every long piece, including a piece that crosses several original intervals. All long pieces together occupy logarithmic length at most \(m\log(4R_d)\). Here \(\log R_d=O(m\log m)\), so the cost is \(O(d^4(\log d)^3)\). The same \(m\) intervals serve every wait. Multiplying by the number of runs would have destroyed the rate; the covering avoids that product.

For \(r=3\) there are at most eight short runs in a gap, each of cost \(2/d\), and the hit unit costs at most \(1/d\). Clipping a gap that crosses \(P\) charges \(\log P=O(m\log m)\). This gives (14). An infinite hit-free tail is impossible. Taking \(d=\lfloor\lambda(\log N)^{1/4}/(\log\log N)^{3/4}\rfloor\) makes the packing cost at most half of \(\log N\), and (1) follows.

The interval form on \([\lceil\sqrt N\rceil,N)\) is the same partition. The uniform extension to \(2^r\le(\log N)^a\) is legitimate: \(\log D=O(2^r)\), \(\log U_d=o(\log N)\), and \(U_d(1+\log D)=N^{o(1)}\) for the chosen \(d\), so \(P=\lceil\sqrt N\rceil\) eventually dominates both cutoffs. The extra factor \(r+1\) in the moving-threshold count is the short-run cost at variable depth. Moving’s estimate \(0<\theta-c_r<2^{-2s}\) supplies the tolerance \(N^{-A'}\) once \(2^r\ge 1+A'\log_2 N\).

The conversion from (14) to \(B_J(e)\ll e^{-5}\log^3(2/e)\) is the elementary comparison \(\log(1+e)\sim e\) against \(17/d\) with \(d=\lceil 100/e\rceil\).

## 6. Dependency boundary

**Liu–Jiang–Zhang v3.** I read Theorem 1, Theorem 2, Lemma 3, the successive thresholds (6), Corollary 4, and the determinant scheme of §§3–6. Theorem 1 states that for every rational \(r>0\), \(r\ne 1\), and every real \(\nu>2\), one has \(|\log r-p/q|>q^{-\nu}\) for all large denominators. The threshold is ineffective. The fractions need not be reduced. The paper remains an unrefereed arXiv preprint, latest version v3 of 5 November 2026. The abstract states that GPT-6 Astra supplied the detailed proof and that the results were formally verified in Lean; I did not replay that Lean development.

Theorem 1 does not imply (1). Exponent two is compatible with only logarithmically many fixed-level visits, by §1. The candidate uses the interpolation method of Part I and the determinant scheme of Part II, and it proves the versions it needs. It does not cite Theorem 1 as an input to (1). Dispatch D’s remark that \(\mu=2\) would permit \(\nu>2\) belongs to the waiting-time problem, not to this count.

**Krisman v1.** I read Theorem 1.1, Theorem 1.2 and the surrounding quantifiers on page 2. Theorem 1.2 is the smooth-denominator statement quoted above. It is an unrefereed Hexagon preprint. The repository register still lists it as a preprint, last checked 22 December 2026. The candidate treats it as External input S only in the separate comparison. The unconditional theorem (1) re-proves a finite-tuple packing statement for denominators \(D 2^v\) and does not invoke S.

**Yu v3.** Section 3 is the common-base divisibility argument for \(\pi\). The candidate’s row decomposition is the logarithmic form of that argument, with the growing power of two extracted from \(D 2^{v_i}\). Yu’s theorems on \(\pi\) are not inputs.

**What remains classical.** The Bézout length bound, blow-ups, Kleiman’s criterion and Serre vanishing are cited from standard sources. The prime number theorem is not required for (1). Literal’s elementary measure is not required for the count, though the note’s introduction correctly records the older logarithmic order.

## 7. Controls that do not improve the count

The linked Taylor identity (15) is exact. I re-expanded it: the initialized heads cancel against the true errors and leave the integer determinant \(P_w-2^h P_v\). A later start typically has \(h\) at least as large as the preceding run length, so the first saving is lost. Subtracting the two histories at one start cancels the sought error. The sparse Kempner truncations give \(P_w-2^v P_v=D\) at every doubled start, the smallest nonzero increment. A half-shift is invisible in (15). The finite shift \(\lambda_T\) preserves the updates on a bounded range and moves the errors by less than \(D 2^{v-T}\). These controls correctly exclude a fresh numerator at each cut, in the sense of LS-57–59.

The integral forms cancel the approximation error in the same way. Different orders leave the integral difference plus the same integer determinant. I did not find a sublinear length bound in that comparison. The note correctly leaves other forms open.

The signed estimate (16) distinguishes a Taylor head from the negative defect for a short post-prefix range. It spends the visit count and gives no normalized saving. The demodulated post-prefix sum recovers the initialized character and is a consequence of the interval form of (1). The ternary test remains a separate recurrence question. The example \(1/13\) shows that binary transitions do not decide a ternary digit.

## 8. Finite certificate

LF SHA-256 of the pinned blobs, in order `Frequency.md`, `frequency.py`, `frequency_expected.txt`, is

~~~text
7f54244b98924aefc597b9536eae837bd41dc6522b238bb70bb61278591edad6
63fb4904d10ee9c74add4d51c9cbecf7802f8bf341454fc2da8f5a87064050e5
46a5d396675331af59bfc134ab61621c3a2f7c17d1b0e52aa2cd135214b4df92
~~~

The last two hashes match the note. The checker raises on failure even under optimization. It tests depth-three and depth-four heights, two Taylor enclosures, five sparse pairs, thirty linked head pairs, integral orders 1 through 13, a rectangular 12-by-12 identity for (9), and integer rounding of the exceptional segment. The 12-by-12 matrix uses rectangular index ranges, so it tests arithmetic identities only. No finite test proves interpolation, the asymptotic count, or a digit law.

~~~sh
pin=44b4727df41ecee2ff5b1748b2daaaff4daee764
d=$(mktemp -d)
for f in frequency.py frequency_expected.txt; do git show "$pin:notes/phase87/Visits/$f" > "$d/$f"; done
cd "$d" && sha256sum frequency.py frequency_expected.txt
python3 -I -B frequency.py > natural && cmp natural frequency_expected.txt
python3 -I -B -O frequency.py > optimized && cmp optimized frequency_expected.txt
~~~

**Hail replay passed.** I transferred the exact Git bytes over SSH and verified both hashes on Hail with Python 3.14.4. Both isolated commands exited zero, and both outputs matched `frequency_expected.txt` byte for byte by `cmp` and SHA-256. The Hail comparisons used no normalization.

## 9. Remarks that do not change the verdict

The interpolation and blow-up paragraphs are shorter than Liu–Jiang–Zhang Part I. Each omitted sentence is a classical step that I could restore from the cited sources and from the written inequalities. A later manuscript should expand the nested-dimension bound, the ramified Bézout substitution and the comparison \(I^n\subset\{\text{\(V\)-weight at least \(nR\)}\}\). That expansion is editorial. It is not a missing hypothesis.

The note should name CC-77 as the prior conditional count. The present introduction already records the same provisional divergence.

The implied constant in (1) is ineffective and large: already at \(d=20\) one has \(m>3\cdot 10^9\). The statement claims only a lower bound of the displayed order for large \(N\).

No correction is required for the stated theorem. The recommended scope is the exact statement in the opening of this review.
