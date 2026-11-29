# Phase 29 Track C2 — End-to-end adversarial reconstruction and primary-source audit of Paper XVI v2.0

**Date:** 29 November 2026. **Worktree:** `research/phase-29-constraint-synthesis`. **Scope of this file:** one adversarial reconstruction of the unified theorem stack that the publication ledger calls Paper XVI v2.0, together with a primary-source pass on the historical claims. No other file was modified.

**Verdict.** No Critical mathematical defect was found in the v2.0 stack as written in the Phase 27–28 notes and in `GF-70`. The computable caps, the algebraic-branch decay, the countable-product field theorem, the effective-presentation restriction, and the three-state Diophantine sharpening all survive the checks below. Findings: **0 Critical**, **1 Major** (the committed manuscript is still the v1.0 polynomial paper), **4 Minor**.

**Cross-model review is not independent human peer review.** This note is another model audit. It is not a substitute for a human specialist reading the proofs, and it is not a MathSciNet or zbMATH search.

Reading labels: **[R]** primary text read in this pass; **[A]** abstract, bibliographic record, or landing page only; **[S]** a secondary source that was read and that states the result; **[M]** a deduction made here; **[B]** blocked (paywall, HTTP 403, or no database subscription).

## 1. What “Paper XVI v2.0” is in this worktree

The ledger entry in `notes/phase28/publication-ledger.md` describes a candidate synthesis, not a rewritten article. The files that a reader would take for the paper are still the v1.0 draft:

| File | What it actually contains |
| --- | --- |
| `papers/16-computable-badly-approx-normality/paper.tex` | Polynomial absolute normality at caps \(M\in\{100,14,8\}\), rectangle barriers \(M\le 7/12/4\), and an open question asking whether the elementary cap \(M=13\) can be reached. No algebraic-function theorem, no countable transcendence degree, no three-state subshift. |
| `VERIFICATION.md`, `LEDGER.md` | Statement map and novelty ledger for that same v1.0 draft. `VERIFICATION.md` records a 25-page PDF built on `hail` on 28 November 2026. |
| `notes/phase28/effective-algebraic-normality.md` (`GF-70`) | The v2.0 mathematical text: algebraic branches at \(M=11\) and \(M=7\), the product field, and \(F_{M,\neg(1,M,1)}\). |
| `notes/phase27/reciprocal-stoneham-and-algebras.md` §5 (`GF-61` C5.B) | Algebraic-function normality at the older rectangle caps \(M=100/14/8\). |
| `notes/phase27/constructive-modular-boundaries.md` §F1 (`GF-63`) | Elementary rectangle cap \(M=13\); tangent-strip polynomial/rational caps \(M=11\) and \(M=7\); degree-one cap \(M=4\). |
| `docs/registry/GF.toml` entries `GF-46`, `GF-54`, `GF-61`, `GF-63`, `GF-70` | Registry statements. `GF-70` is the one that states the v2.0 theorem, including the effective-presentation restriction. |

`GF-61` at caps \(14/8\) is not contradicted by `GF-70` at caps \(11/7\). The later argument uses a stricter counting geometry and a stronger conclusion at smaller alphabets. Both are upper bounds on a cap, and \(F_{11}\subset F_{14}\), \(F_7\subset F_8\).

No statement in this stack is kernel-verified in Lean 4. Evidence labels that are actually earned are **Paper proof**, **Paper proof + Finite certificate**, and, at \(M=7\) only, **External input** (Weil 1948 and Estermann 1961). The finite-horizon prefix in B4 is a finite measurement and proves no normality statement.

## 2. End-to-end reconstruction

The dependency order is `GF-46` (block measures, two-block large sieve, cylinder selection) → `GF-54` (transfer-operator certificates and the rectangle barriers) → `GF-63` F1 (slanted strips, the bijection count in degree one, pole-free localization for rational functions) → `GF-61` C5.B (every real transcendental over \(\mathbb Q(x)\), at the rectangle caps) → `GF-70` B1–B3 (third-derivative tangent strips at \(M=11\) and \(M=7\), the countable product, and the three-state subshifts). Audits `notes/phase28/reviews/audit-1-gf61-c5b.md` and `audit-2-gf63-f1.md`, and the post-repair acceptance in `notes/phase28/reviews/track-b-review.md`, were read as prior model reports and then checked against the current text rather than adopted.

### 2.1. Caps, exponents, and what each one is allowed to claim

| Object | Frostman exponent used | Counting geometry | External input | What is proved |
| --- | --- | --- | --- | --- |
| \(x\in F_{11}\), \(L=220\), \(s=93/100\) | \(s>13/14\) | Elementary tangent strip, \(\rho=3/4\) | None | Every real transcendental over \(\mathbb Q(x)\) is absolutely normal; \(q\|qx\|>1/13\) |
| \(x\in F_7\), \(L=84\), \(s=22/25\) | \(s>7/8\) | Weil–Estermann tangent strip, \(\rho=1/2\) | Weil–Estermann | Same algebraic conclusion; \(q\|qx\|>1/9\) |
| \(x\in F_4\), and \(x\in F_{4,\neg 44}\), \(x\in F_{4,\neg(1,4,1)}\) | \(s>3/4\) (the subshifts use \(s=19/25\)) | Horizontal strip, bijection \(p\mapsto -\bar p\), \(\rho=0\) | None | Absolute normality of \(x\) only. Not an algebraic-function theorem |
| Sequence in \(F_M^{\mathbb N}\) for \(M\in\{11,7\}\), and the same inside the three-state subshifts at those two caps | Same \(s\) as the corresponding row | Same geometry, applied in one active coordinate | Same as that row | Real-closed-field statement of §2.5 |

The degree-one threshold \(s>3/4\) sits strictly below both tangent-strip thresholds. That is why \(M=4\) cannot be promoted to algebraic-function normality inside this architecture, and why \(F_{4,\neg(1,4,1)}\) is stated only as absolute normality. The note and `GF-70` keep that distinction. It is load-bearing: \(s=19/25=0.76\) clears \(3/4\) and misses \(7/8=0.875\) and \(13/14\approx 0.9286\).

The full-shift bounds \(q\|qx\|>1/(M+2)\) are the convergent estimate \(\alpha_{n+1}<M+1\), hence \(q\|qx\|>(\xi)^{-1}\) with \(\xi<M+2\). They are strict and they are not sharp. On \(F_4\) the sharp uniform infimum is \(1/(3+2\sqrt 2)>6/35\), attained at \(q=1\) by \([0;1,\overline{4,1}]\), and the sharp limiting infimum is \(1/(4\sqrt 2)\). The constructed points are transcendental, so they do not attain the periodic extremizer; the notes correctly use a strict inequality.

### 2.2. Block measures and selection

The block measure is the standard one. For even \(L\), \(\Sigma=\sum(q(u)+p(u))^{-2s}>1\) on the alphabet in use, \(B_*=2(M+1)^L\) majorizes \(q+p\), and an integer \(D\) with \(D^Q\ge B_*^P\) forces every block weight to be positive. Self-similarity, the stopping partition \(\mathcal W(R)\), and the Frostman bound \(\mu(J)\le C_F|J|^s\) with \(C_F=2B_*^2+2\) are unchanged from `GF-46`. On a subshift the same \(B_*\) is only a looser majorant, so it remains safe.

The transfer identity \((\mathcal L_s^L 1)(1)=\Sigma\) is the matrix-reversal identity: reversing a word swaps \(p\) with \(q'\) and preserves \(q\), so the weight at \(t=1\) is \((q+p)^{-2s}\). Even length keeps \(T_a'>0\) and \(pq'\equiv -1\pmod q\), which is what the hyperbola count uses.

Selection is a computable dovetail, not a closed form. Enumerate certified tests \((F,a,k,b,h)\) or, in B2, certified product boxes. The potential \(\Psi=\sum_i\sum_{j\ge J_i}\varphi_{i,j^2}\) satisfies \(\int\Psi<1/4\) because \(J_i=\lfloor 2^{i+3}K_i\rfloor+1\) and \(\sum_{j\ge J_i}j^{-2}\le 2/J_i\). At stage \(m\) the invariant is \(\mathbb E[\Psi\mid\text{current cylinder}]<B_m=1-2^{-m-1}\). Child expectations are computed to error \(\varepsilon_m=(B_{m+1}-B_m)/4\). The weighted-average identity then forces at least one child whose estimate lies below \(B_{m+1}-\varepsilon_m\), and that child preserves the invariant. The limit is taken first on each finite subsum, which is continuous at the selected irrational, and only afterwards through the tail of \(\Psi\). That order avoids interchanging an infinite sum with a pointwise limit. Square-subsequence interpolation uses \(|S_N-S_{j^2}|\le 2(N-j^2)/N\), and on \(j^2\le N<(j+1)^2\) the right-hand side is at most \(4/(j+2)\). The printed bound \(4/j\) is correct; the comparison has to use denominator \(N\), not \(j^2\).

The \(L^2\) constant \(K_i=1+2C_g(1+3/(2\eta_g))^2\) uses \(1-2^{-\eta}\ge (\eta\log 2)/(1+\eta\log 2)\) and \(\log 2>2/3\). Both inequalities are elementary and are sketched in B1.5. They do not depend on the branch.

Quadrature splits the conditional error into a one-sided tail \(\varepsilon/2\) and three two-sided pieces of size \(\varepsilon/6\): Lipschitz refinement of active cylinders, algebraic root isolation, and Machin/Taylor enclosures of sine and cosine. Inactive tests are evaluated as zero off their open cylinder, including at a shared rational endpoint. This is the repair of the localization gap from Audit 1, and the current text does it.

### 2.3. Branches, resultants, and \(|g'''|\)

Irreducibility of a primitive \(F\in\mathbb Z[X_1,\ldots,X_n,Y]\) of positive degree in \(Y\) and in at least one \(X_a\) is decidable by Kronecker substitution: a mixed radix larger than each preceding degree sends factors to univariate factors without collisions, and Gauss’s lemma returns the test to \(\mathbb Q[X_1,\ldots,X_n]\). Over \(\mathbb Q(X_1,\ldots,X_n)\) the same polynomial is irreducible in \(Y\).

Transport \(G(t,v,Y)=H^{D}F(T_a(t),v,Y)\) multiplies by a power of the denominator \(H=q+q't\). In the function field this is multiplication by a unit, so irreducibility in \(Y\) is preserved. The leading coefficient of \(t^{D}\) is a nonzero polynomial because \(F\) has positive degree in the active variable and no vertical factor; otherwise a linear polynomial in that variable alone would divide \(F\). Thus \(\deg_t G\ge 1\) and \(\deg_t G_t<\deg_t G\). If \(G\) divided \(G_t\) in the polynomial ring over the coefficient field, the degree in \(t\) would not drop. Hence \(E=\operatorname{Res}_Y(G,G_t)\ne 0\). The same degree drop is what makes the one-variable resultant in C5.A′ nonzero; the appeal there to a splitting \(G=a(X)G_0(Y)\) is a special case, not a different theorem.

On a closed cylinder or product box whose leading coefficient and \(Y\)-discriminant stay away from zero, the number of real roots is constant: a collision or a passage of a complex pair onto the real axis would kill the discriminant, and a root escaping to infinity would kill the leading coefficient. Sturm isolation at rational points, with rational non-roots in the middle half, separates the ordered branches. Endpoint values are tested directly, so an open-interval convention for Sturm does not silently drop a root on the boundary.

The lower bound
\[
|G_Y(t,g)|\ge |a|^{2-d}\sqrt{|\operatorname{Disc}|}\big/(2B_{\mathrm{root}})^{\binom{d-1}{2}}
\]
is the usual comparison of \(G_Y/a=\prod_{i\ne k}(g-y_i)\) with the discriminant product, after replacing the other gaps by the Cauchy bound. For \(d\ge 3\) the factor \(|a|^{2-d}\) is estimated from above by \(u_a^{2-d}\). The script’s `branch_data` implements this, and it uses the standard identity \(\operatorname{Res}(G,G_Y)=\pm a_d\operatorname{Disc}\) in the safe direction: a lower bound for \(|\operatorname{Res}|\) divided by an upper bound for \(|a_d|\) is still a lower bound for \(|\operatorname{Disc}|\).

Differentiating \(G(t,g(t))=0\) three times produces exactly the formula printed in B1.2. The resulting \(M_g\), \(L_g\), and \(L_g^{(3)}\) are rational upper bounds. They are allowed to be enormous. They are not required to be sharp. The sample cubic at the word \((2,3)\) has a third-derivative majorant whose numerator has 32 digits; that is a majorant, and the decay proof only needs some finite rational upper bound.

The sublevel set \(\{|g'|<\delta\}\) is cut out by \(E\). If \(\deg E=j\ge 1\), the set where \(|E|<D_0\delta\) is covered by \(j\) intervals of radius \(D_1\delta^{1/j}\) with \(D_1=\max(1,D_0/|c_E|)\), because outside every such interval \(|E|\ge |c_E|R^j\). The constant-resultant case \(j=0\) is included: \(g'\) is then bounded below by a positive constant, and the sublevel set is empty for small \(\delta\). Sign components of \(\{g'\ge\delta\}\) and \(\{g'\le-\delta\}\) are bounded by one plus the \(t\)-degree of \(\operatorname{Res}_Y(G,G_t\pm\delta G_Y)\), which the Sylvester matrix bounds by \((d+e_*)\deg_t G\). Vanishing curvature and affine branches are allowed. The horizontal bijection is an optional improvement when the slope is a known nonzero constant; the tangent argument does not need to know that a branch is affine.

### 2.4. One parameter triple for every branch

The triples
\[
(M=11):\quad(\alpha,\beta,\theta)=(17/40,\ 31/800,\ 1/5000),
\]
\[
(M=7):\quad(\alpha,\beta,\theta)=(37/100,\ 27/400,\ 1/1000)
\]
are independent of the polynomial. The open inequalities \(m_{\mathrm{lin}}\), \(m_A\), \(m_B\), \(\gamma_1,\gamma_2,\gamma_3>0\) do not contain \(\kappa_g\). The branch enters the achieved exponent only through
\[
\eta_g=\min\{m_{\mathrm{lin}},\,2\alpha s,\,s\theta\kappa_g,\,m_A/2,\,m_B/4\},
\]
with \(\kappa_g=1/\max(1,\deg E)\). High degree makes \(\eta_g\) smaller and \(C_g\) larger. It does not make the parameter triple illegal. That is the precise sense in which the constants are uniform across branches: the shape parameters are uniform, and the decay rate is not.

On a single certified box the stronger uniformity holds. Conditions 2 and 3 of B2.2 freeze the \(t\)-degree of \(E\) and the coefficient that produces \(\delta_g\), so \(C_g\) and \(\eta_g\) may be chosen once for the whole box. Fiberwise excision is then dominated by one rational multiple of \(X^{-\eta_g}\). Integrating the inactive coordinates multiplies by a mass at most 1 and does not change the exponent. Unused coordinates of the infinite product integrate to 1. This is why a test in any fixed finite set of coordinates has an \(L^2\) bound of the same quality as a one-variable test.

There is no Frostman or Fourier constant that stays bounded as the degree tends to infinity, and the notes do not claim one. Absolute normality of each individual element needs only some positive \(\eta\) depending on that element. A uniform discrepancy rate in the degree is open, and B4 says so.

### 2.5. The product, algebraic independence, and which subfamilies are effective

Let \(\mu^{\mathbb N}\) be the product of one block measure. It is defined by finite-dimensional cylinder masses. The selection schedule \(1;\ 1,2;\ 1,2,3;\ldots\) extends every coordinate by infinitely many blocks, one coordinate at a time. The parent-child partition identity still holds, because the next block of the coordinate being extended is an independent copy of the block alphabet. The output is a sequence whose \(i\)-th coordinate and \(j\)-th partial quotient are computable from \((i,j)\).

Algebraic independence is an induction on the largest index appearing in a nonzero polynomial \(P\). The test polynomial is \(F=Y-P\), with the active variable equal to that index and with empty active word, so the branch is \(P\) itself. The resultant in the active variable is essentially \(\partial P/\partial X_n\). By the inductive hypothesis its nonzero coefficients, which lie in the earlier variables, do not vanish at the selected point. A small parameter box around that point is therefore certified, the empty-word tests on that box were in the original dovetail, and \(P(x_1,\ldots,x_n)\) is absolutely normal, hence not zero. No genericity assumption on an untested coordinate is required. The same argument, read in one variable, is why the first polynomial tests prove transcendence of a single \(x\) before any minimal polynomial over \(\mathbb Q(x)\) is localized.

A real number algebraic over \(\mathbb Q(x_i:i\in S)\) satisfies a polynomial relation. Every coefficient of that relation uses only finitely many generators. So the normality statement for a countably infinite transcendence degree reduces to the finite one. It does not require a function of infinitely many variables.

The field \(K_S\), the real algebraic closure of \(\mathbb Q(x_i:i\in S)\), is real closed for every nonempty \(S\subseteq\mathbb N\), computable or not: the ordering is the ordering of \(\mathbb R\), positive elements have square roots, and odd-degree polynomials have roots. Algebraic reals inside \(K_S\) are not claimed to be normal. A code whose polynomial does not use the active variables is exactly an algebraic real, and the proof excludes it.

Effective presentations are a different assertion.

- If \(S\) is finite, or \(S=\mathbb N\), or more generally \(S\) is computably enumerable, the operations of B2.1 can be run uniformly. Equality of codes is decidable because distinct primitive irreducibles stay coprime after evaluation at an algebraically independent tuple, and equal polynomials are compared by the ordered branch index on a common safe cylinder. Addition, subtraction, and multiplication use the characteristic polynomial of the sum, difference, or product on the tensor product of the two quotient algebras; the characteristic polynomial may be reducible, and interval isolation selects the factor that contains the actual value. Inversion uses the reciprocal polynomial, which is legitimate once the code has been shown not to be zero. Real roots of a polynomial over the field are then enumerated either by elimination in one primitive extension whose real embedding has already been fixed by isolation, or by Sturm’s theorem over the ordered field once sign tests exist. There is no circularity: the field operations and the order are available before root enumeration begins.
- If \(S\) is an arbitrary subset of \(\mathbb N\), the mathematical normality statement survives, because it only looks at finite sub-tuples of the already chosen sequence. The enumeration algorithm does not. A non-computable list of indices does not yield a computable presentation by this method.

`GF-70` states both halves in one sentence: the field property holds for every nonempty subfamily, and effective presentations are claimed for the full sequence and for effective selections of generators. B2.3’s last sentence says the same thing. The opening paragraph of the Phase 28 note claims the normality property for every subfamily and then says that real closed fields of every positive finite or countably infinite transcendence degree arise. That is an existence statement about transcendence degree, not a claim that every subset is a computable presentation. Read that way, it matches the proof.

### 2.6. Three-state subshifts

Forbidding the single word \((1,M,1)\) removes both full-shift extremizers \([0;\overline{M,1}]\) and \([0;1,\overline{M,1}]\), since both contain the block \(1,M,1\). The three-state automaton (no prefix; last digit \(1\); last two digits \((1,M)\)) matches the transfer operator written in B3.2, including the missing transition out of state 2 on the digit \(1\). Concatenation of the certified blocks keeps the forbidden word from reappearing across a boundary: the checks of length 3 that meet a boundary are exactly the two overlaps of one symbol and of two symbols, and the endpoint restrictions \(u_1\ge 2\), \(u_L\ne 1\), \((u_{L-1},u_L)\ne(1,M)\) kill both.

The eigenfunction inequality \(\mathcal L h\ge\lambda h\) on the scaled triple \((h,c_1 h,c_2 h)\), together with the crude bound \((\mathcal L(1,0,0))_j>1/6\ge h_j/(6\max h)\), yields
\[
\Sigma(\mathcal B_L)\ge\lambda^{L-1}c_2 h(1)/(6\max h).
\]
The script chooses the least even \(L\) for which the right-hand side exceeds 1: \(L=394,638,1598\) at \(M=4,7,11\). Even length is required for the same parity reason as on the full shift. A hyperbola upper bound that counts every residue, rather than only the allowed words, remains an upper bound on the subshift. The decay proof therefore carries over with the same or worse constants, at the same \((\alpha,\beta,\theta)\), because the Frostman exponent on these subshifts is the same \(s\) already checked for the full shift.

The uniform Diophantine bound was re-derived case by case. Every allowed tail that starts with \(M\) is strictly less than \(M+(2M+1)/(2M+3)\), and every reversed prefix is at most \((2M+1)/(2M+3)\). The worst combination that the case list produces is
\[
D_n<M+\tfrac12+\frac{2M+1}{2M+3}=\frac{4M^2+12M+5}{2(2M+3)},
\]
and every inequality used to reach it is strict for an infinite continued fraction. Hence
\[
q\|qx\|>\frac{2(2M+3)}{4M^2+12M+5}
\]
for every \(q\ge 1\), which is \(22/117\), \(34/285\), and \(50/621\) at \(M=4,7,11\). The comparison with \(1/\sqrt{M^2+4M}\) is the integer inequality \(16M^3+44M^2+24M-25>0\), checked in the script for these three values.

The limiting constant was checked independently of the note’s arithmetic. The monodromy matrices of the periods \((1,M,2,M)\) and \((2,M,1,M)\), in the form \([a;x]=(ax+1)/x\), reproduce the two quadratics printed in B3.2. For \(M=4\) the match is exact, with no hidden denominator: \((11,40,-40)\) and \((11,48,-24)\). For a general \(M\ge 1\) those same quadratics have discriminants \(4M(M+1)(M+2)(M+3)\) and positive roots whose sum with \(M\) is
\[
M+u_1+u_2=\frac{2\sqrt{M(M+1)(M+2)(M+3)}}{2M+3}.
\]
So
\[
\liminf_{q\to\infty}q\|qx\|\ge\frac{2M+3}{2\sqrt{M(M+1)(M+2)(M+3)}},
\]
attained along the convergents of \([0;\overline{1,M,2,M}]\), which does lie in the subshift. The uniform rational bound is strictly weaker than this limiting constant. Both statements are true: every individual \(q\) clears \(22/117\), while the liminf of the extremal sequence equals the larger constant. The script’s two integer comparisons encode exactly those two strict orderings.

Forbidding the length-2 word `44` does not improve either full-shift constant, because both extremizers already avoid `44`. The note says this, and it is right. The `no-44` construction is a dimension certificate and a degree-one normality theorem, not a Lagrange improvement.

### 2.7. Barriers, and what is deliberately open

The upper certificates \(\mathcal H^{3/4}(F_3)=\mathcal H^{4/5}(F_4)=\mathcal H^{7/8}(F_6)=\mathcal H^{13/14}(F_{10})=0\) are grid inequalities for \(\mathcal L_s h\le\lambda h\) with \(\lambda<1\). Mass distribution then excludes every probability measure of Frostman exponent \(s\) on that set, and therefore on every subset. In particular a hypothetical tangent-strip count with \(\rho=0\), whose threshold is \(s>4/5\), cannot reach \(F_4\) or any subshift of \(F_4\). That closes the certificate gap left by Audit 2’s Minor-2. Multi-block and higher-moment large sieves without a Cantor-aware frequency count leave the thresholds unchanged, by the invariance proved as `GF-63` Theorem F1.7.

The Cantor-aware threshold derived in B3.3,
\[
s>\frac{3-\kappa}{2(2-\kappa)},
\]
specializes to the whole hierarchy used above, including \(\kappa=-1\Rightarrow s>2/3\) (Kaufman’s threshold) and, after the main term is also thinned to Cantor density, to every \(s>1/2\). The script shows that Frostman measures exist on \(F_3\) at \(s=7/10\) and on \(F_6\) at \(s=43/50\). Turning those measures into normality still requires an effective bin-count saving \(\sigma>1/2\) at \(M=3\), or \(\kappa<11/18\) at \(M=6\). Neither saving is proved here. Computable normality at \(M=3\) (linear), \(M=6\) (nonlinear), and \(M=2\) is open. The note’s formulation of paths (a) and (b) as extraction tasks, rather than as proofs that effectivization is impossible, matches what Baker–Banaji actually write; see §4.

### 2.8. Independent rerun of the certificate script

On this Windows host, with no WSL:

```text
python -B scripts/phase28_algebraic_normality.py
```

Exit code `0`, wall time about 12.7 seconds. The AST audit passed. Every deterministic line agrees with the transcript in `notes/phase28/effective-algebraic-normality.md`, including all five branch majorants, all three subshift lengths, and the finite-horizon prefix `4,4,…,4` with scores `3039/65536`, `12185/65536`, total `1903/2048`, and initial mean `2585855892585994361/724943807015142400`. The host line was `elapsed_ms=1486` and `peak_traced_bytes=1440393`, against the note’s earlier `1418` and `1440187`. The note already marks that line as a host-dependent finite measurement. It does not enter a proof.

The finite prototype compresses \(16^8\) formal leaves to \(256\) local leaves because the four windows are independent Gauss shifts. The selected prefix is the narrow cylinder of all fours. Its infinite continuation is a quadratic irrational, and the calculation says so. It is not evidence for or against normality.

## 3. Findings

### Critical

None. The steps that would collapse a main theorem were checked and held: positivity of block weights, one-sided transfer grids, resultant nonvanishing, separability of minimal polynomials in characteristic zero, uniformity of \((\alpha,\beta,\theta)\) across branches, the reduction of infinite transcendence degree to finite support, the split between arbitrary subsets and computable presentations, the three-state overlap rules, and the two Diophantine constants.

### Major

**M1. There is no Paper XVI v2.0 manuscript.** `paper.tex` is the v1.0 polynomial article. Its Theorem A stops at \(M\in\{100,14,8\}\). Its open question on \(M=13\) was answered later by `GF-63` and is still printed as open. `VERIFICATION.md` maps only the v1.0 statements. The v2.0 theorem lives in `GF-70` and the two Phase 27 notes, and the ledger correctly calls the article a candidate synthesis that has not been drafted. Releasing or submitting `paper.tex` as the v2.0 theorem would misstate the result. This is an integration gap, not a false proof in the notes. It blocks any claim that “the paper” already contains the algebraic-function theorem.

### Minor

**m1. The Markov transfer identity is machine-checked only for the \(M=4\) automata, at \(L\in\{2,3\}\) and \(2s=1\).** The identities for \(M=7\) and \(M=11\), and for general even \(L\), are a paper induction from the same automaton. The induction was re-read and no indexing error was found. A certificate that replayed the \(2s=1\) identity at \(M=7\) and \(M=11\) for \(L=2,3\) would still be cheap, and it is not in the script.

**m2. `references.bib` still has no Figueira–Nies entry.** The author manuscript was read in this pass (see §4). B5 of the Phase 28 note already asks for the citation. The v1.0 paper therefore under-cites the polynomial-time computable literature. This does not touch the v2.0 proof.

**m3. Two external analytic inputs were not re-read.** The \(M=7\) decay uses \(|S(v,w;q)|\le\tau(q)\gcd(v,w,q)^{1/2}q^{1/2}\). Weil’s 1948 PNAS note and Estermann’s 1961 *Mathematika* note were not opened in this pass. The dependency is labelled External input everywhere it is used. The elementary fourth-moment bound used at \(M=11\) is proved in B1.4 and does not depend on them.

**m4. The v1.0 historical sentence bundles three citations.** `paper.tex` §6 says that existence down to \(M=2\) is classical and cites Kaufman, Montgomery, and Queffélec–Ramaré together. The table in the same section is accurate: Kaufman at \(M\ge 3\), Queffélec–Ramaré at \(M=2\). The sentence is easy to misread as “Kaufman reached \(M=2\)”. The v2.0 notes and `GF-54`, `GF-63`, and `GF-70` do not make that mistake. When a v2.0 draft is written, the sentence should not be copied verbatim.

Nothing in the reconstruction depends on the host-dependent timing line, on the descriptive Chebyshev eigenvalue floats of the v1.0 paper, or on the all-fours prefix.

## 4. Primary-source historical audit

A search that fails is recorded as a failed search. Absence from the texts below is not a proof of novelty.

### 4.1. Fourier decay and non-constructive existence on \(F_M\)

**Kaufman 1980.** R. Kaufman, *Continued fractions and Fourier transforms*, *Mathematika* **27** (1980), no. 2, 262–267, DOI `10.1112/S0025579300010147`. **[A]** for the Cambridge/Wiley record. The extract introduces \(F_N\) for \(N\ge 2\) and does not display the theorem’s range. The article is paywalled. **[B]** for the full text.

What secondary sources that were read actually say:

- Queffélec 2006 **[R]**, `arXiv:math/0608249`, Theorem 4.3: for \(N\ge 3\), \(F(N)\) carries a probability measure with \(|\hat\mu(t)|\le c|t|^{-\eta}\) for some \(\eta>0\). The same page records Baker’s observation, via Montgomery, that Davenport–Erdős–LeVeque then yields normal numbers in the badly approximable set, and states: “Note that no explicit normal numbers in BAD have been constructed yet.”
- Hochman–Shmerkin **[R]** (arXiv:1302.5792, §1.3.3): Kaufman constructed measures with polynomial Fourier decay on \(C_\Lambda\) under the hypothesis \(\dim_H C_\Lambda>2/3\).
- Jordan–Sahlsten **[R]** (author manuscript of *Math. Ann.* **364** (2016), 983–1023): Kaufman proved the Rajchman measure for \(N\ge 3\), and Queffélec–Ramaré extended it to \(N\ge 2\).

These three agree. \(\dim_H F_2\approx 0.531<2/3\), so Kaufman’s hypothesis does not apply to \(M=2\). The repository phrase “\(\dim_H(F_M)>2/3\), that is \(M\ge 3\), not \(M=2\)” is the right reading. It is **[S]** relative to Kaufman’s own article, because that article was not opened.

**Queffélec–Ramaré 2003.** M. Queffélec and O. Ramaré, *Analyse de Fourier des fractions continues à quotients restreints*, *Enseign. Math. (2)* **49** (2003), 335–356, DOI `10.5169/seals-66692`. **[A]** for the E-Periodica landing page, which lists the article at pages 335–356 and shows a chapter “Une question de Montgomery” at page 352. A direct request for the article file returned HTTP 403. **[B]** for the PDF in this session. Ramaré’s own publication list confirms the citation and did not, in the pages searched, serve this PDF.

The theorem, as stated by sources that were read: if \(\dim_H F(A)>1/2\), then \(F(A)\) supports a Kaufman measure and contains infinitely many normal numbers; in particular there are infinitely many normal numbers with partial quotients in \(\{1,2\}\). That statement is Queffélec 2006, Theorem 4.4 **[R]** of her survey, hence **[S]** for the 2003 paper, and it is repeated by Hochman–Shmerkin §1.3.3 **[S]** and by Jordan–Sahlsten **[S]**. A MaRDI review **[S]** says the same thing and explicitly contrasts \(N\ge 3\) (Kaufman, via Baker) with the improvement. No effective rational selection constants were visible in those secondary statements. Whether the 2003 paper itself writes an explicit formula for \(\eta\) in terms of a dimension parameter was not checked against the journal text. Lee’s 2024 preprint quotes such a formula; that quotation was not promoted to a primary reading.

**Montgomery 1994 and Baker.** H. L. Montgomery, *Ten Lectures on the Interface Between Analytic Number Theory and Harmonic Analysis*, CBMS 84, AMS, 1994. **[B]** for the printed book. **[S]** from Queffélec 2006 and from Hochman–Shmerkin §1.3.3: Problem 45 asks for a normal number with bounded partial quotients, and Baker’s observation already answered existence for alphabets with dimension above \(2/3\). Nothing in v2.0 claims to answer or strengthen that existence question.

**Jordan–Sahlsten 2016.** **[R]** author manuscript. Theorem 1.3: a Gibbs measure for the Gauss map, of dimension greater than \(1/2\) and satisfying their large-deviation hypothesis, has polynomial Fourier decay. Corollary 1.4 includes Hausdorff measure on \(B_N\) for every \(N\ge 2\). The argument is non-constructive. No computable rational triple \((C,\eta,\xi_0)\) is extracted, and no Turing selection inside \(F_N\) is claimed.

**Hochman–Shmerkin 2015.** **[R]** arXiv:1302.5792. This pass read the statements, not a line-by-line check of the scenery-flow proofs, and it did not re-compare the arXiv text with the published *Invent. Math.* **202** (2015), 427–479 pagination. Theorems 1.4 and 1.5 give pointwise \(\beta\)-normality for quasi-product measures of regular \(C^{1+\varepsilon}\) or totally nonlinear analytic IFS, and for their \(C^1\) images. Theorem 1.7 treats non-affine analytic images of linear IFS. Theorem 1.12, in §1.3.3: every quasi-product measure on \(C_\Lambda\), including Hausdorff measure, is pointwise \(\beta\)-normal for every Pisot \(\beta>1\), with no dimension restriction. Integer bases are Pisot, so this is non-constructive absolute normality on every finite-alphabet continued-fraction set, including alphabets such as \(\{5,6\}\) whose dimension is at most \(1/2\). The same section says that the Kaufman and Queffélec–Ramaré methods stop at dimension \(1/2\). Hochman–Shmerkin therefore supersedes those papers for existence of normal numbers in \(F_M\), and it does not supersede them for Fourier decay. It produces almost every point of a measure, not a computable point, and not a point whose algebraic functions are all normal.

**Sahlsten–Stevens 2024.** **[R]** for the JHU-hosted preprint PDF of the *Amer. J. Math.* article (volume 146, number 4, pages 945–982; arXiv:2009.01703). Theorem 1.1: non-atomic Gibbs measures for a totally nonlinear, uniformly expanding Markov map of bounded distortion have polynomial Fourier decay, under \(C^2\) hypotheses when the intervals fill \([0,1]\) and under analytic hypotheses when the intervals are disjoint. The proof is a Dolgopyat contraction for a complex transfer operator. The constants are existential. The paper does not give a Turing machine that outputs a point of \(F_M\).

**Baker–Banaji 2025.** **[R]** arXiv:2401.01241v2. Polynomial Fourier decay for stationary measures of fibre-product CIFSs and for \(C^2\) pushforwards. The pushforward corollary used in comparisons requires \(F''\ne 0\) on the support, or a quantitative nonvanishing of \(F''\) in the constant. Critical points are therefore not free; the cylinder excision in C5.B and B1 is doing work that this corollary does not do by itself. On effectivity the paper says, in the discussion after Corollary 1.5: given a particular CIFS one could follow the proof and make \(\eta\) explicit, but the argument does not yield a general formula, and the authors do not pursue it. That sentence is exactly why v2.0 must not claim that effectivization of Baker–Banaji is impossible, and also why an uncomputed “in principle explicit” exponent is not a computable selection constant for every algebraic branch. The Phase 28 note now says this. The repair of the earlier overstatement is still in place.

**Algom–Rodriguez Hertz–Wang.** **[R]** arXiv:2306.01275. Theorem 1.1: self-conformal measures of a \(C^2\) IFS have polynomial Fourier decay under explicit non-linearity conditions; a real-analytic IFS containing one non-affine map is included. Gauss-map branches are mentioned as motivation. No separation assumption is imposed. No computable rational constants for all algebraic branches, and no bounded-partial-quotient selection algorithm, appear in the theorem statements read here. The published *Cambridge J. Math.* (2026) version was not compared page by page. **[A]** for that journal issue.

### 4.2. Computable normal numbers, and why they miss \(F_M\)

**Becher–Heiber–Slaman 2013.** **[R]** author manuscript `poly.pdf` (29 May 2013 version of the *Inform. and Comput.* **232** (2013) paper). The algorithm outputs binary digits of an absolutely normal number in polynomial time. The construction is a digit-expansion construction. It does not constrain partial quotients. Bounded partial quotients are a measure-zero condition for Lebesgue measure, and this algorithm is not trying to meet it.

**Figueira–Nies 2015.** **[R]** author PDF of *Theory Comput. Syst.* **56** (2015), 439–464, DOI `10.1007/s00224-013-9507-7`. Polynomial-time randomness is base-invariant. From Schnorr’s theorem, \(n\log^2 n\)-randomness in base \(r\) implies normality in base \(r\), and \(n^4\)-randomness implies absolute normality. The methods yield a polynomial-time computable absolutely normal real. A text search of that PDF found no continued-fraction or partial-quotient argument. The construction lives on base expansions and Lebesgue martingales. It is absent from `references.bib` (Minor m2).

**Lutz–Mayordomo 2021.** **[R]** arXiv:1611.05911, the *Inform. and Comput.* **281** (2021), 104746 paper. The \(n\)th binary digit of an absolutely normal number is produced in \(n\operatorname{polylog}(n)\) steps, by diagonalizing against a martingale that runs Lempel–Ziv parsing in every base. No partial-quotient bound.

**Becher–Heiber–Slaman 2015** and the Liouville regime. Not re-read in full in this pass. **[A]/[S]** from the v1.0 ledger and from Becher’s later survey slides: computable absolutely normal Liouville numbers. Liouville numbers have infinite irrationality exponent, so they are the opposite of badly approximable numbers.

**Becher–Bugeaud–Slaman 2016.** **[R]** for the portion of *Proc. Amer. Math. Soc.* **144** (2016), 1509–1521 returned by the DOI page, including Theorem 1. A real \(a\ge 2\) is the irrationality exponent of some computable real if and only if \(a\) is the limsup of a computable sequence of rationals. The continued-fraction construction printed there for \(a>2\) takes \(a_{n+1}=\lfloor q_n^{a-2}\rfloor\), which tends to infinity. For \(a=2\) the example they name is \(\sqrt 2\), which is badly approximable and not known to be normal. Irrationality exponent \(2\) is strictly weaker than membership in some \(F_M\): the exponent forbids \(1/q^{2+\varepsilon}\) infinitely often, while badly approximable numbers require \(q\|qx\|>c>0\) for every \(q\). This paper is not a construction of a normal number in \(F_M\). A Becher slide deck **[S]** mentions an unpublished 2015 claim that absolute normality can be combined with a prescribed exponent. Even if that claim is correct, exponent \(2\) still does not give bounded partial quotients.

**Scheerer 2017.** **[R]** arXiv:1701.07979, *On the continued fraction expansion of absolutely normal numbers*. Theorem 6.1 produces a computable number that is absolutely normal and continued-fraction normal. Continued-fraction normality is equidistribution for the Gauss–Kuzmin measure, which gives every partial quotient positive frequency, so the partial quotients are unbounded. The ambient set in §4 makes this quantitative: \(a_i(x)\le f(i)\) with \(f(i)=A2^i-2\). The bound grows exponentially. The number is not in any \(F_M\). This is the Diophantine/continued-fraction theorem that has to be compared with v2.0, and it lands on the other side of the badly approximable line. The complexity is doubly exponential in the continued-fraction length, later improved by Becher–Yuhjtman, still for continued-fraction normality rather than for bounded digits.

**Becher–Yuhjtman 2019.** **[R]** arXiv:1704.03622, *Int. Math. Res. Not.* **2019**, no. 19, 6136–6161. Computable numbers that are absolutely normal and continued-fraction normal, with a complexity improvement over Scheerer. Continued-fraction normality again forces unbounded partial quotients. **[M]** from the definition they use, which is Gauss–Kuzmin equidistribution.

**Becher–Madritsch 2021/2022.** **[R]** arXiv:2108.06804. A computable \(x\) such that both \(x\) and \(1/x\) are absolutely normal and continued-fraction normal, by running two Becher–Yuhjtman constructions on the same partial quotients. Again unbounded partial quotients. The reciprocal relation for continued fractions shifts the sequence by one place; it does not bound it.

**Mayordomo.** The polynomial-time announcement is cited inside Becher–Heiber–Slaman and inside Lutz–Mayordomo, both read here. No separate Mayordomo paper constructing a point of \(F_M\) was found in this pass. **[S]** for the announcement, **[B]** for a claim that every Mayordomo paper was examined.

**Bugeaud 2012.** Not re-read. **[A]** as the bibliographic pointer already used by Scheerer and by the v1.0 paper for the open status of explicit examples. Queffélec 2006 **[R]** is the explicit “no example yet” sentence actually verified in this pass; it is from 2006, so it cannot police the later computable constructions. Those later constructions were checked individually above.

### 4.3. Database blockers

**[B] MathSciNet** was not queried. **[B] zbMATH** was not queried. This session has no subscription path to either database. E-Periodica’s landing page for Queffélec–Ramaré was readable; the article file was not. Kaufman’s *Mathematika* article, Montgomery’s CBMS volume, Weil’s 1948 note, and Estermann’s 1961 note were not opened. Web and arXiv search does not see every conference proceedings or monograph. A failed search is not a priority certificate.

## 5. The novelty claim that the texts support

The following is the claim that survives the reconstruction and the readings above. It is provisional exactly where §4.3 says the record is incomplete.

Existence of absolutely normal numbers in \(F_M\) is classical and is not claimed. Kaufman, under a dimension hypothesis strictly stronger than \(1/2\), gives it for \(M\ge 3\). Queffélec–Ramaré lower the Fourier-decay threshold to \(1/2\) and reach \(M=2\). Jordan–Sahlsten reach Gibbs measures, including Hausdorff measure, on \(F_2\). Hochman–Shmerkin remove the dimension restriction entirely for almost-every normality, on every finite alphabet, without producing a computable point. Sahlsten–Stevens, Baker–Banaji, and Algom–Rodriguez Hertz–Wang give polynomial Fourier decay for nonlinear and self-conformal measures. Baker–Banaji note that a single CIFS has an exponent one could in principle unwind, and they give no general formula and no algebraic-branch selection constants.

Computable absolute normality is also classical and is not claimed. Becher–Heiber–Slaman, Figueira–Nies, and Lutz–Mayordomo produce polynomial-time or nearly linear-time examples by manipulating base digits. Scheerer, Becher–Yuhjtman, and Becher–Madritsch produce computable examples that are simultaneously absolutely normal and continued-fraction normal. Those examples have unbounded partial quotients; Scheerer’s explicit envelope is exponential. Becher–Bugeaud–Slaman control irrationality exponents of computable reals and, for exponents above 2, do so with unbounded partial quotients. Exponent 2 is not membership in \(F_M\).

Within the texts marked **[R]** or **[S]** above, no construction was found of a Turing-computable real in a fixed \(F_M\), or in a forbidden-word subshift of a fixed \(F_M\), that is absolutely normal. Nothing in those texts was found that produces, inside \(F_{11}\) with no external analytic input or inside \(F_7\) with only the Weil–Estermann bound:

1. explicit rational Fourier-decay constants \((\eta_g,\xi_0,C_g)\) for every real branch of every primitive polynomial over \(\mathbb Q(X)\), poles and critical points included by cylinder excision;
2. one Turing-computable transcendental \(x\) such that every real number algebraic over \(\mathbb Q(x)\) and transcendental over \(\mathbb Q\) is absolutely normal;
3. one uniformly computable algebraically independent sequence in \(F_M^{\mathbb N}\) such that every nonempty subfamily has that normality property for its real algebraic closure, with a computable presentation of the real closed field when the index set is computably enumerable, of every positive finite transcendence degree and of countably infinite transcendence degree;
4. the three-state subshifts \(F_{M,\neg(1,M,1)}\) at \(M=4,7,11\), with the strict uniform bounds \(22/117\), \(34/285\), and \(50/621\), which beat the limiting Lagrange constants of the full shifts \(F_M\).

The degree-one cap \(M=4\), with \(q\|qx\|>1/6\), is part of the same architecture and is not an algebraic-function theorem. The rectangle barriers and the tangent-strip barriers are limitations of this counting scheme. They are not limitations on every future proof. Computable \(M=2\), computable linear \(M=3\), and computable nonlinear \(M=6\) stay open. The algorithm is computable in principle. It is not practical: the block alphabets have \(11^{220}\), \(7^{84}\), and, on the subshifts, \(4^{394}\), \(7^{638}\), \(11^{1598}\) symbols, and a single sample constant \(C_g\) already has tens of thousands of bits. No discrepancy rate is proved.

That is the whole claim. It does not say that Kaufman treated \(M=2\). It does not say that Scheerer’s continued-fraction theorem is badly approximable. It does not say that Baker–Banaji’s exponent cannot be made explicit for one fixed IFS. It does not say that an arbitrary non-computable set of generators has a computable field presentation.

## 6. Human specialist checks still required before submission

These cannot be closed by another model pass.

1. A human specialist search of MathSciNet and zbMATH for 2006–2026, under computable or explicit normal numbers, badly approximable numbers, bounded partial quotients, and computable real closed fields. Names that have to be in the query, not as an exhaustive list of all mathematics: Becher, Slaman, Bugeaud, Scheerer, Madritsch, Yuhjtman, Levin, Kristensen, Figueira, Nies, Lutz, Mayordomo, Hochman, Shmerkin, Sahlsten, Stevens, Baker, Banaji, Algom, Rodriguez Hertz, Wang.
2. A reading of Kaufman’s 1980 article itself, not only of Queffélec, Hochman–Shmerkin, and Jordan–Sahlsten. The claim that must be checked on the page is the hypothesis \(\dim_H>2/3\) or \(N\ge 3\), and whether any constant is effective.
3. A reading of Queffélec–Ramaré 2003 itself. The E-Periodica file was refused with HTTP 403 in this session. The claim that must be checked on the page is the hypothesis \(\dim_H>1/2\), the passage from Fourier decay to infinitely many normal numbers in \(F_2\), and whether any constant is effective enough to run a Turing selection.
4. Montgomery 1994, p. 204, in the printed book, for the wording of Problem 45 and of Baker’s remark.
5. Weil 1948 and Estermann 1961, if the \(M=7\) theorem is submitted with that external input. The elementary \(M=11\) theorem does not need them.
6. A human reading of the v2.0 proofs, after they have been written into a manuscript. The present `paper.tex` is the wrong document for that reading.
7. The bibliography of that manuscript should add Figueira–Nies 2015, keep Scheerer and Becher–Yuhjtman on the unbounded side of the comparison, and keep the Kaufman / Queffélec–Ramaré split as in §5.

## 7. Evidence label for this audit

Paper proofs were re-read. One finite-certificate script was re-run on Windows and matched its deterministic transcript. Primary PDFs and arXiv texts listed as **[R]** were read at the theorem statements cited in §4; scenery-flow and Dolgopyat proofs were not re-derived line by line. Paywalled items and both specialist databases are **[B]**.

**Cross-model review is not independent human peer review.**
