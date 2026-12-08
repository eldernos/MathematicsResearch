# R1-Disc review of W1-Disc (all-base discrepancy) — Grok

**Reviewer:** R1-Disc-Grok (xAI Grok 4.7), cross-provider adversarial review of the OpenAI Astra lane.
**Audited:** [w1-allbase-discrepancy-astra.md](w1-allbase-discrepancy-astra.md) and [scripts/phase56_w1_disc_astra.py](../../scripts/phase56_w1_disc_astra.py), cross-checked against [Phase55ClassicalRecurrence.lean](../../NormalityChecker/Phase55ClassicalRecurrence.lean) and [w2-ex-pi-bbp-exchange-astra.md](../phase55/w2-ex-pi-bbp-exchange-astra.md).
**Provenance disclaimer:** This is a cross-provider AI review. It is not independent human peer review, and it does not change any evidence label or benchmark status.

## Verdict

**Accept.**

The finite-exponent coefficient with \(C_b=1\), the Ridout divergence, and the new bound

\[
 \liminf_{N\to\infty}\frac{NG_N(x;b)\sqrt{\log\log N}}{(\log N)^{5/2}}
 \ \ge\ \frac{1}{16\sqrt{C_d}\,\log b},
 \qquad C_d=2^{35}\log(6d),
\]

all survive re-derivation. Bugeaud–Evertse Corollary 5.2 contributes the line count \(2^{32}(1+u^{-1})^3\log(6d)\log((1+u^{-1})\log(6d))\) with no factor \(\omega(b)\). The \(K\)-step restarts produce disjoint blocks and distinct rational lines. The liminf is along every large \(N\). The three Wave III signatures match (1), (2), and the divergence argument. The local replay matches the printed hashes.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nits

None.

## 1. Finite exponent, with \(C_b=1\)

For \(u_n=\{b^nx\}\) and \(a=b-1\), \(z=ax\), \(s=1/(b+1)\),

\[
 \|b^n z\|=\|(b-1)\{b^nx\}\|=\|\{b^{n+1}x\}-\{b^nx\}\|.
\]

The integer part of \(b^nx\) drops out of the norm, and \(\|\{bu\}-u\|=\|(b-1)u\|\) because subtracting \(\lfloor bu\rfloor\) does not change the distance to \(\mathbb Z\). The identity is an equality on the orbit of \(x\), including negative \(x\) and pairs that straddle an integer. It is not the orbit of \((b-1)x\).

`radixDiscrepancy_le_one_sub_natMul_displacement` would import a displacement bound from the orbit of \(cx\) at the price of a factor \(c\). `discDist_natMul_le` gives the matching Lipschitz bound \(G_N(cx;b)\le c\,G_N(x;b)\). Either transfer at \(c=b-1\) would replace \(C_b=1\) by \(1/(b-1)\). The direct identity avoids that factor. `sampleDisc_add_laggedDisplacementAvg_le` is the sum of \(N-h\) terms divided by \(N\), so at lag one

\[
 NG_N(x;b)\ge\sum_{n=0}^{N-2}\|u_{n+1}-u_n\|.
\]

The hit threshold is sharp. If \(p,\ldots,q\) are strict nonhits, then \(|m_{j+1}-bm_j|<(b+1)s=1\), so the integer vanishes. At distance exactly \(s\), the same difference may be \(\pm1\). The two-cycle \(s\) and \(bs=1-s\) is a hit at both ends and is the right failure control for a non-strict lock. Half-open arcs do not put two sample points at circular distance \(\ell\), and the comparison \(s\,b^{-(K-1)}>bL_K\) is strict, so the \(K\) predecessors of a hit stay outside \(I\) for every arc of length at most \(L_K=s\,b^{-(K+1)}\).

The waiting recurrence \(t_1\le\eta K+C\) and \(t_{j+1}\le\eta(t_j+K)+C\) closes by induction:

\[
 t_j\le(\eta K+C)\frac{\eta^j-1}{\eta-1}<B_K\eta^j.
\]

Thus \(B_K\eta^J<N-1\) puts \(J\) disjoint blocks in the prefix, and (1) follows. With \(L=X^3/N\) one has \(K/X\to1/\log b\) and \(J/X\to1/\log\eta\), while \(NL_K/X^2\) and \((N-1)/(2X^2)\) diverge. That is (2).

For \(\eta>\mu(x)\), finitely many reduced exceptions and the value \(1\) produce \(c_x>0\). Reducing \(m/(ab^p)\) only decreases the denominator, and \(v\le ab^p\) makes \(v^{-\eta}\) larger, so the weaker bound

\[
 |z-m/b^p|\ge c_x a^{1-\eta}b^{-\eta p}
\]

is valid for every unreduced presentation. Every \(\eta>\mu(x)\) gives \(\liminf R_N\ge1/(\log b\,\log\eta)\). The liminf is one number, so it is at least the supremum of those lower bounds, which is \(1/(\log b\,\log\mu(x))\). This includes \(\mu=2\), because the estimate is never applied at the endpoint \(\eta=2\). At a fixed lag \(h\), replacing \(b\) by \(b^h\) inside \(s/(bL)\) changes \(K\) by \(h-1\) only. The coefficient is unchanged. This matches Phase 55, §1, including the passage \(\eta\downarrow\mu(x)\).

The exponent-three example is the same series as in Phase 55. Truncations at \(Q=b^{3^k}\) are reduced and have error between \(Q^{-3}\) and \(2Q^{-3}\), so \(\mu\ge3\). For a large denominator the first \(Q\ge\sqrt{4v}\) satisfies \(Q\le(4v)^{3/2}\), and a non-truncation has error at least \(1/(2vQ)\gg v^{-5/2}\). Thus \(\mu=3\). The arc of length \(2b^{-k}\) at zero, with \(k=\lceil\log N/\log b\rceil\), charges \(O(1)\) to the length and at most \(k(\log(N+k)/\log3+O(1))\) to the complement. Combined with (2) this is the limit \(1/(\log b\,\log3)\), attained in the defining base.

## 2. Ridout, then the named constants

Ridout, in the denominator-only form, supplies finitely many reduced exceptions with prime support in the primes dividing \(b\). The constant \(c_\varepsilon\) is the minimum of \(1\), \(|z|\), and the positive quantities \(v^{1+\varepsilon}|z-u/v|\) at those exceptions. For an arbitrary integer pair, \(v=b^p/\gcd(|m|,b^p)\) still has support in that set and \(v\le b^p\), so

\[
 |z-m/b^p|\ge c_\varepsilon v^{-1-\varepsilon}\ge c_\varepsilon b^{-(1+\varepsilon)p}.
\]

The same \(c_\varepsilon\) covers small \(p\) and later unreduced copies of an exceptional reduced fraction. No separate cutoff \(p_0(\varepsilon)\) is required. For that fixed \(\varepsilon\), (2) at \(\eta=1+\varepsilon\) gives

\[
 \liminf_{N\to\infty}R_N\ge\frac1{\log b\,\log(1+\varepsilon)}.
\]

The \(N\to\infty\) limit is taken first. Only then is \(\varepsilon\) sent to \(0\), by choosing \(\varepsilon\) so that the lower bound exceeds a prescribed \(A\) and then taking \(N\) large for that frozen \(\varepsilon\). This is \(R_N\to+\infty\), with leading coefficient \(1\) in front of \(1/(\log b\,\log(1+\varepsilon))\), and with no effective \(N(A)\).

The specializations match their sources.

- Euler’s continued fraction has partial quotients of size \(O(n)\) and denominators that grow at least geometrically, so \(\mu(e)=2\) and the coefficient is \(1/(\log b\,\log2)\).
- Marcovecchio’s Theorem 1.1 states the strict inequality \(\mu(\log2)<3.57455391\). With \(M=357455391/10^8\) one has \(\mu(\log2)<M<358/100\). The generic coefficient at the unknown \(\mu(\log2)\) is therefore strictly larger than \(1/(\log b\,\log M)\), and that quantity is strictly larger than \(1/(\log b\,\log(358/100))\).
- The last display of Zeilberger–Zudilin, Part II, is

\[
 1+\frac{11.613890045331\ldots}{1.90291648559998\ldots}
 =7.10320533413700172750577342281\ldots.
\]

The truncated numeral \(7.103205334137\) is strictly smaller than this upper bound. The outward value \(7.103205334138\) lies strictly above it, and \(711/100\) lies above that. The note’s refusal of the truncated numeral as an upper bound is the correct reading of the display. The inequality \(\mu(\pi)\le M_\pi\) still yields \(\liminf R_N(\pi;b)\ge1/(\log b\,\log M_\pi)\).

## 3. The \((\log N)^{5/2}/\sqrt{\log\log N}\) bound

### What Corollary 5.2 actually counts

Bugeaud–Evertse, Acta Arithmetica 133 (2008), Corollary 5.2, bounds solutions \((x,y)\in\mathbb Z^2\), \(y>0\), of

\[
 \Bigl|\xi-\frac xy\Bigr|\le y^{-f_\infty},
 \qquad
 |x|_p\le y^{-f_p}\ (p\in S_1),
 \qquad
 |y|_p\le y^{-f_p}\ (p\in S_2),
\]

with \(f_p\ge0\) and \(\sum f_p=2+\varepsilon\), once \(y>\max(2H(\xi),2^{4/\varepsilon})\). Those solutions lie on at most

\[
 2^{32}(1+\varepsilon^{-1})^3\log(6d)\log\bigl((1+\varepsilon^{-1})\log(6d)\bigr)
\]

lines in \(\mathbb Q^2\). The deduction from Theorem 5.1 uses three linear forms, \(X_1-\xi X_2\), \(X_2\), and \(X_1\), so \(R=3\) and \(D=d\). Then \(\log(2RD)=\log(6d)\). The cardinality of \(S\) does not enter (5.13). The paper’s own discussion of Theorem 3.1 records that the exponent of \(\varepsilon^{-1}\) in (5.9) is independent of \(|S|\), which is why the older \(\omega(b)\)-loss disappears. There is nothing to insert for a composite base.

The system (5.11) does not require \(\gcd(x,y)=1\). Coprimality is added only later, in (9.1) for Theorem 9.1. Unreduced pairs are allowed, and they occupy the line of their reduced slope. The specialization in the note is the one Bugeaud–Evertse use in (8.4)–(8.5): \(S_1=\varnothing\), \(S_2=\{\ell:\ell\mid b\}\), \(f_\infty=1+u\), and \(f_\ell=-\log|b|_\ell/\log b\). Those finite weights are nonnegative and sum to \(1\), because \(\sum_{\ell\mid b}a_\ell\log\ell=\log b\). For \(y=b^p\) one has \(|y|_\ell=y^{-f_\ell}\) exactly. With \(\varepsilon=u\) the archimedean weight is \(f_\infty=1+u\), and the line count is exactly the note’s \(F_d(u)\). The field \(\mathbb Q((b-1)x)\) has degree \(d\).

### Distinct lines after a \(K\)-step restart

On a positive gap, (3) at \(q=t_i-1\) gives \(|z-r_i|<sb\,b^{-t_i}\). Since \(sb=b/(b+1)<1\), this is strictly smaller than \(b^{-t_i}\). If \(\rho_i\ge u\), then \(t_i\ge p_i(1+u)\), so

\[
 |z-r_i|<b^{-t_i}\le(b^{p_i})^{-(1+u)}.
\]

The factor \(b/(b+1)\) absorbs the endpoint. There is no need for the factor \(2\) that appears in Bugeaud–Evertse’s passage from \(n_{j+1}/n_j\ge1+2\varepsilon\) to exponent \(\varepsilon\). Every selected \(y=b^{p_i}\) with \(p_i\ge\lceil\sqrt N\rceil\) eventually exceeds \(\max(2H(z),2^{4/u})\) for all \(u\in[v,1]\), because \(2^{4/v}=\exp(O(\sqrt{\log N}))\) while \(b^{\sqrt N}\) is much larger. For \(u>1\) the same pairs satisfy the system at threshold \(1\), so they are charged to \(F_d(1)\).

The lines are distinct. From the hit, \(|b^{t_i}(z-r_i)|\ge\|b^{t_i}z\|\ge s\), and \(b^{t_i}r_i\) is an integer. At a later start \(p_j\ge t_i+K\) with \(K\ge1\),

\[
 |b^{p_j}(z-r_i)|\ge s\,b^{p_j-t_i}\ge\frac{b}{b+1}>\frac12.
\]

A later positive gap has nearest-integer error strictly less than \(s<1/2\). If the two rationals agreed, \(b^{p_j}r_i\) would be that nearest integer and the absolute error would equal the norm, which is impossible. Distinct slopes are distinct lines even when \(b\) divides the numerator. Blocks of length \(K\) behind hits separated by at least \(K\) are pairwise disjoint: the next block starts at or after \(t_i+1\). A cluster of raw hits is not multiplied by \(K\). The base-two orbit of \(1/5\) really does alternate displacements \(1/5,2/5\), and its hits are exactly the odd places, with union \(K+2(H-1)\) for \(K\ge2\).

The polynomial bound \(\rho_i\le d\) for large \(N\) is the Liouville estimate on a primitive irreducible polynomial of degree \(d\): \(|P(r)|\ge y^{-d}\) and \(|P(r)|\le M|r-z|\) once the error is at most \(1\). Positive gaps from \(\lceil\sqrt N\rceil\) are much smaller than \(1\).

### The integral and the constant \(16\)

For the \(J\) gaps from \(p_0\) to \(p_J\),

\[
 \sum_i\rho_i=\int_0^\infty\#\{i:\rho_i\ge u\}\,du
 \le Jv+\int_v^1 F_d(u)\,du+d\,F_d(1).
\]

On \(u\in[v,1]\), \((1+u^{-1})^3\le8u^{-3}\) and the logarithm in \(F_d\) is at most its value at \(v\), which is at most \(\log(2\log(6d)/v)\). Then

\[
 \int_v^1 u^{-3}\,du\le\frac1{2v^2},
\]

and \(2^{32}\cdot8=2^{35}\), so the integral is at most \((C_d/(2v^2))\log(2\log(6d)/v)\). The choice

\[
 v=2\sqrt{C_d}\sqrt{\frac{\log X}{X}}
\]

makes \(C_d/(2v^2)=X/(8\log X)\). Since \(\log(1/v)=\tfrac12\log X-\tfrac12\log\log X+O_d(1)\), the displayed upper bound divided by \(X\) tends to \(1/16\). In particular the tail \(E\) satisfies \(E\le X/8\) for all large \(N\). The constant term \(d\,F_d(1)\) is negligible.

Also \(K/p_i\le K/\sqrt N\le v\) eventually, and \(\log(1+y)\le y\), so

\[
 \log\frac{p_J}{p_0}=\sum_{i<J}\log\Bigl(1+\rho_i+\frac K{p_i}\Bigr)\le2Jv+E.
\]

The stopping rule gives \(p_J\ge N-1\) and \(p_0=\lceil\sqrt N\rceil\), hence \(\log(p_J/p_0)\ge X/2-o(1)\). Therefore \(2Jv\ge3X/8-o(1)\), and the weaker bound \(J\ge X/(8v)\) holds for every large \(N\). The first \(J-1\) hits lie before \(N-1\) and contribute \(K(J-1)\) excluded rows. Long arcs cost at least \(X^3\) and unanchored arcs cost at least \((N-1)/2\). Both are larger than the block contribution, which has order \(X^{5/2}/\sqrt{\log X}\).

The identity

\[
 \frac{X}{8v}\cdot\frac{\sqrt{\log X}}{X^{3/2}}=\frac1{16\sqrt{C_d}}
\]

is exact for this \(v\). Multiplying by \(K/X\to1/\log b\), and replacing \(J\) by \(J-1\), does not change the limit. The resulting lower bound holds for the full sequence of large \(N\), so the liminf in (4) is not restricted to a subsequence. The factor \(16\) is loose: the same estimates give \(J\ge3X/(16v)\) rather than \(X/(8v)\), the comparison \(K/p_i\le v\) is far from sharp, and \((1+u^{-1})^3\le8u^{-3}\) loses a factor about \(8\) at the endpoint \(u=v\) that dominates the integral. The note calls the coefficient a convenient explicit choice. It is a correct lower bound.

## 4. Lean signatures and literature

`RadixHitWait` is the waiting hypothesis on the original orbit: for every start \(p\) there is a hit \(t\ge p\) with \(t\le\eta p+C\) and \(\|b^t(b-1)x\|\ge1/(b+1)\). The finite signature is (1), including the strict fit \(B_K\eta^J<N-1\) and the three-term minimum \(NL_K\), \((N-1)/2\), \(KJ\). The eventual signature is the filter form of (2): every \(A\) strictly below \(1/(\log b\,\log\eta)\) is a lower bound for all large \(N\). The divergence signature is the Ridout arrangement, a wait at every \(\eta=1+\varepsilon\), and it does not claim an effective rate. None of the three is a formalization of (4); the note correctly leaves the line count in the paper argument. The private arc lemma `distInt_sub_le_of_arc` is not required as a public dependency. The signatures are implications with a real waiting hypothesis, not vacuous.

Section 5 separates the ingredients correctly. Restricted approximation and sublinear constant runs are Ridout. Theorem 3.1 of Bugeaud–Evertse is the digit-change bound of order \((\log n)^{3/2}/(\log\log n)^{1/2}\), and §8 applies Corollary 5.2 to ratios of successive digit-change positions. Formula (4) counts \(K\)-separated hits of the threshold \(s\), after a separate distinctness argument, and converts them by the Phase 55 packing. That prefix discrepancy statement is not Theorem 3.1. Adamczewski–Bugeaud, Bailey–Crandall, Bailey–Borwein–Crandall–Pomerance, and Kaneko’s one-sided excursion count do not supply disjoint shrinking-arc exclusions. The priority sentence is limited to the search that was performed.

Kaneko’s 2010 Theorem 1.1 applies to \(1/\sqrt3\), whose minimal polynomial is \(3T^2-1\), with \(p=3\) and \(r=2\). It gives \(\gamma(1/\sqrt3,N)\ge(1-\varepsilon)\sqrt N/\sqrt2\). The count \(\gamma\) differs from the number of changes among the first \(N\) fractional bits by \(O(1)\), and \(NG_N\ge DC/4\), so \(\liminf NG_N/\sqrt N\ge1/(4\sqrt2)\). The 2012 Theorem 2.1 hypotheses are the three divisibility conditions stated in the note. A monic polynomial forces \(u\mid1\), and \(u=1\) divides \(A_0(b-1)^d\), so the second hypothesis fails. No universal power of \(N\) follows.

## 5. Replay

Independent local replay on Windows AMD64, CPython 3.13.13, both `python -I -B` and `python -I -B -O`. Both processes exited 0, wrote no stderr, and produced byte-identical LF-only ASCII stdout. A separate `ast` walk, not the script’s own auditor, found no `ast.Assert`, no `ast.Div`, no `ast.Pow`, and no float or complex constant. Calls to `float`, `complex`, `truediv`, `sqrt`, `log`, and `exp` are absent. Integer floor division occurs three times. The script’s negative controls reject the ten forbidden snippets.

The printed counts match the prose: \(38{,}170\) nonhit intervals, \(16{,}732\) digit changes, \(2{,}400\) quadratic waits of which \(771\) are positive, \(283\) distinct positive-gap slopes, \(144\) anchored blocks of length at least \(3\) of which \(72\) wrap, \(273\) arcs with no adjacent pair, \(120\) multiplier transfers, \(18\) logarithm comparisons, \(552+18=570\) packing checks, and \(6\), \(9\), \(60\) orbit controls.

- Script, \(13{,}872\) bytes, SHA-256 `eb788bda7ce787493a3570a242b57f6916a11854860057337dff01fe331322e2`.
- Standard output, \(436\) bytes, SHA-256 `4642a3f67a48199e91d84e46858f83013b8519ff0de6ef7e80313422f618536b`.
- Standard error, \(0\) bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

These hashes are the ones printed in the lane note. The Hail leg of that receipt was not re-executed in this review. The checks are finite. They do not promote the asymptotic statements, and they do not change a benchmark status.
