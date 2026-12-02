# Phase 41 Stage 0 §4.7 and Track N · Cap-two Fourier-decay audit

## 0. Research scope (§8 structured header)

- **Exact mathematical target.** Verify the published Fourier-decay input for the aligned-pair cap-two field and for the full two-digit Bernoulli law. Trace all uses of the input. Construct a computable field giving simultaneous lower bounds at prescribed window lengths closer to the full horizon.
- **Established inputs.** Li's projective oscillatory estimate, GF-101's effective charts and fair selection, and GF-126's directional application. GF-179 supplies the existing window upper bound. GF-191, GF-212, GF-226 and GF-242 supply earlier lower bounds. [Li, Theorem 1.5, arXiv v2](https://arxiv.org/abs/1811.06484v2) · [GF-101](../phase31/cap-two-fields.md) · [GF-126](../phase33/cap-two.md)
- **Current decisive obstruction.** The single-digit walk reverses orientation. Direction-uniform estimates also require quantitative control near stationary points and a separate lower bound on the size of nonconstant integer linear forms. For windows of length $M$ within horizon $T$, only $T-M$ positions are available to place the two ends of a comparison.
- **Proposed method.** Check the two determinant-one walks, use a Frostman estimate and analytic derivative sublevels in Li's theorem, then transfer a product of smoothed digit-pair failure tests from Haar using scalar Fourier decay.
- **Independent alternative.** Baker–Banaji supplies the regular scalar chart estimates, and Sahlsten–Stevens supplies power decay on both original coding measures. The inherited GF-242 eighth-moment argument also gives a range bounded away from $T$.
- **Weakest sufficient new theorem.** For the Track N selection it suffices to bound the sum, over the prescribed lengths at each horizon, of the expectations of continuous failure majorants by a computable summable tail for at least one candidate. A full square-root-scale lower bound would require tests for fluctuations inside long windows.
- **Evidence classification.** The hypothesis bridge and Track N theorems are **Paper proof** using published **External input**. The matrix and bounded-horizon computations are **Finite certificate**. The previously formalized Weyl transfer and fair-selection arithmetic have their existing Lean scope. Onsets from numerical Li calibration are **Conditional**. Full-horizon fluctuation lower bounds and numerical calibration remain **Open**.

Base `00f764897eaef5185b944621fa8a4efed9649efa`. Assignment `S0-CapTwo-Sol`. **Cross-provider AI review is not independent human peer review.**

**Verdict.** Li's Theorem 1.5 applies to the actual GF-126 walk. Phase 33 already checks the determinant-one lift and Zariski density for that law. A distinct four-branch lift gives the full two-digit Bernoulli law. No downgrade follows from the §4.7 flag. Track N gives a fresh computable field with logarithmic raw discrepancy lower bounds for prescribed lengths reaching $T-O_b((\log T)^3)$, with the size of the lower bound measured in terms of the slack. It also raises the leading coefficient of the guaranteed all-word depth to one.

## 1. The two cap-two measures and their ambient groups

Use the affine coordinate $x\mapsto[x:1]$ on $\mathbb P(\mathbb R^2)$. The single digit map $s_i(x)=1/(i+x)$ is induced by $g_i=\left(\begin{smallmatrix}0&1\\1&i\end{smallmatrix}\right)$ for $i=1,2$. Composition in digit order is matrix multiplication in the same order. Set $I=[1/3,3/4]$. The single branches carry $I$ into $I$ with disjoint images $[4/7,3/4]$ and $[4/11,3/7]$ and are contractions since $|s_i'(x)|\le9/16$. Infinite compositions give the usual continued fraction, as follows either by applying the convergent recurrence or by taking the limit of the nested intervals. Separation identifies each support point with its unique code.

There are two probabilities in the audit. The full Bernoulli law $\nu_{\rm full}$ is the pushforward of independent digits of probabilities $p_1,p_2>0$, with $p_1+p_2=1$. Its support is $E_2$. The repository uses $\nu_{\rm pair}$, the pushforward of independent aligned blocks $11,22$ of probabilities $1/2,1/2$. Its support is the smaller Cantor set of equal aligned pairs. In particular, the two measures differ even for $p_1=p_2=1/2$.

The determinant-one matrices of all two-digit words are

$$
A=g_1^2=\begin{pmatrix}1&1\\1&2\end{pmatrix},\quad
C=g_1g_2=\begin{pmatrix}1&2\\1&3\end{pmatrix},\quad
D=g_2g_1=\begin{pmatrix}1&1\\2&3\end{pmatrix},\quad
B=g_2^2=\begin{pmatrix}1&2\\2&5\end{pmatrix}.
$$

Each pair branch is increasing, analytic beyond $I$ and has derivative $(cx+d)^{-2}$ for lower row $(c,d)$. On $I$ these derivatives lie in $[4/169,1/4]$. Pair images are compactly inside $I$ and are disjoint, by first-digit separation and injectivity. In the paired system the images are $A I=[4/7,7/11]$ and $B I=[7/17,11/26]$. Grouping two consecutive independent single digits gives an independent pair process with weights $p_i p_j$ on the four matrices. Splitting off the first block gives the measure identities, on the projective line,

$$
\nu_{\rm full}=\sum_{i,j}p_i p_j (g_i g_j)_*\nu_{\rm full},\qquad
\nu_{\rm pair}=\tfrac12(A_*\nu_{\rm pair}+B_*\nu_{\rm pair}).
$$

The negative-determinant matrices act in $\mathrm{PGL}_2(\mathbb R)$ and supply a one-digit stationarity identity there for $\nu_{\rm full}$. No real scalar multiple of either has determinant $+1$. The two-step law lives in $\mathrm{SL}_2(\mathbb R)$, where Li's exact rank-one theorem is stated. Passing to the projective action factors through $\mathrm{PSL}_2(\mathbb R)$ and preserves both identities. The two-branch law for $\nu_{\rm pair}$ is a separate walk.

**Zariski density.** Both walks contain $A,B$ in their support. They have determinant one and traces $3,6$, respectively. Their distinct positive eigenvalues are $\lambda,\lambda^{-1}$ with $\lambda>1$. For either matrix, its positive powers are Zariski dense in its split diagonal torus in its eigenbasis. Restricting a polynomial to diagonal entries $(u,u^{-1})$ gives a Laurent polynomial, and a nonzero Laurent polynomial cannot vanish at infinitely many different powers $u=\lambda^n$. The Zariski closure of a semigroup is closed under multiplication by applying the continuity of left and right multiplication successively. It therefore contains the group generated by those two tori, since the tori themselves contain inverses.

The Lie algebra of the Zariski closure of that group contains the traceless torus tangents and their commutator,

$$
X=A-\tfrac32\,1_2,\qquad Y=B-3\,1_2,\qquad
[X,Y]=\begin{pmatrix}0&2\\-2&0\end{pmatrix}.
$$

The $(11,12)$ coordinate determinant of $X,Y$ equals $1$. They span the symmetric traceless matrices, and the bracket supplies the antisymmetric direction. The closure thus has the full Lie algebra $\mathfrak{sl}_2(\mathbb R)$. It contains an open neighborhood of the identity and equals the connected group $\mathrm{SL}_2(\mathbb R)$. This proves density for even the smaller positive semigroup. The four-generator closure also contains the two elementary unipotents $A^{-1}C=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ and $DA^{-1}=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)$. The single-digit semigroup in $\mathrm{GL}_2$ has closure precisely $\{\det=1\}\cup\{\det=-1\}$ by the determinant constraint and left translation of the even closure by $g_1$. Its image is Zariski dense in $\mathrm{PGL}_2$ (it contains the image of this dense even semigroup, whose positive-determinant component is Zariski dense in the real projective group).

The fixed points for each $g_i$ and its square satisfy $x^2+ix-1=0$. For $C,D$ they satisfy $x^2+2x-2=0$ and $2x^2+2x-1=0$, respectively. In each case the positive root lies in $I$, the other in $(-4,-1)$, and the eigenvalue at the positive root $(x,1)$ is $cx+d>1$. For a determinant-one matrix the other eigenvalue is its reciprocal. These are exact hyperbolicity and attracting/repelling witnesses.

The exponential moment in Li's convention is $\int \|g\|^\varepsilon\,d\lambda(g)<\infty$ for some $\varepsilon>0$. Both matrix laws have finite support, so every such positive moment is finite. The hypotheses for uniqueness on the projective line are now met for the two $\mathrm{SL}_2$ laws. The displayed stationary measures are literally their Furstenberg probabilities. [Li, introduction and Theorem 1.5](https://arxiv.org/pdf/1811.06484v2#page=1) · [Existing paired-walk proof](../phase33/cap-two.md#1-the-cap-two-measure-and-uniform-directions)

## 2. Real-frequency and direction-uniform estimates

**External input (Li, Theorem 1.5).** Fix a Borel probability $\lambda$ on $\mathrm{SL}_2(\mathbb R)$ whose support generates a Zariski-dense semigroup and which satisfies $\int\|g\|^\varepsilon\,d\lambda(g)<\infty$ for some $\varepsilon>0$. Let $\nu$ be its stationary probability on $\mathbb P^1=\mathbb P(\mathbb R^2)$. For each fixed Hölder exponent $\gamma>0$, the theorem gives $\epsilon_0,\epsilon_1>0$ and a large-frequency threshold $\xi_0$, all uniform in the admissible phase and amplitude for the fixed law and exponent. Its hypotheses at frequency $\xi$ are

$$
\begin{gathered}
\xi\ge\xi_0,\qquad
\phi\in C^2(\mathbb P^1;\mathbb R),\qquad r\in C^\gamma(\mathbb P^1;\mathbb R),\\
\|r\|_\infty\le1,\qquad
\|\phi\|_{C^2}+c_\gamma(r)\le\xi^{\epsilon_0},\qquad
|\phi'|\ge\xi^{-\epsilon_0}\quad\text{on }\operatorname{supp}r.
\end{gathered}
$$

Here $c_\gamma$ is the Hölder seminorm and the derivative uses the smooth angular coordinate. Under these bounds $|\int e^{i\xi\phi}r\,d\nu|\le\xi^{-\epsilon_1}$. We take $\gamma=1$. The frequency-dependent norm and derivative bounds carry the phase dependence, so the same exponents apply to a varying direction. The theorem's measure hypotheses are the Zariski-density and moment conditions checked in §1. For the cutoff near critical points the application also uses the Frostman non-concentration estimate proved below. Remark 1.6 gives the circle Fourier coefficient corollary. [Li, Theorem 1.5 and Remark 1.6, arXiv:1811.06484v2](https://arxiv.org/html/1811.06484v2) · [Journal record](https://smf.emath.fr/node/3613002)

**Regular scalar phase.** Let $g$ be real $C^2$ near $I$, with $g'$ bounded away from zero on $I$. Extend it to a $C^2$ function on the circle by multiplying by a fixed smooth cutoff supported in the affine chart and equal to one near $I$. For the amplitude use a second smooth cutoff $r$, equal to one on $I$, supported where the extension agrees with $g$ and its angular derivative has a positive lower bound. In this chart $x=\tan\theta$, so the angular derivative is $(1+x^2)g'(x)$ up to orientation. The supports can be chosen by compactness. Therefore all the $C^2$, Lipschitz, sup norm and nonstationarity bounds in the theorem hold at large enough $\xi$. Substituting $\xi=2\pi |t|$ and changing the sign of $\phi$ for $t<0$ proves

$$
\left|\int e(tg(x))\,d\nu(x)\right|\le C_g |t|^{-\sigma_g}
\quad(t\ne0),\qquad e(v)=\exp(2\pi i v),
$$

for either $\nu$ in §1. A larger constant covers bounded $\xi$. With $g(x)=x$ this is the ordinary real-line Fourier transform of the coded measure. In a scalar field chart, $g=f\circ T_w$ for a regular algebraic branch $f$ and a matched prefix map $T_w$, with $\min_I |g'|>0$. The conditional law of the point in that cylinder is $(T_w)_*\nu_{\rm pair}$ because the suffix is independent. Hence the Li application acts on the original stationary suffix measure and absorbs the prefix and the branch into the phase.

**Analytic phases with critical points.** For both laws there is an upper Frostman bound $\nu(J)\ll |J|^s$ for some $s>0$. For the relevant pair IFS let $\Delta>0$ be the minimum first-level gap, let $a=4/169$, and let $p_*<1$ be the largest branch weight. Distinct depth-$k$ cylinders have separation at least $\Delta a^{k-1}$. An interval shorter than this gap meets at most one cylinder and has mass at most $p_*^k$. With $\Delta a^k\le |J|<\Delta a^{k-1}$ this proves the bound with $s=\log p_*/\log a$, adjusting the constant for long intervals.

For a finite-dimensional space $V$ of real analytic functions on a connected neighborhood of $I$, its unit sphere for $\|v\|_I$ is compact. For each pair of a unit vector $v$ and a point $x\in I$, some derivative of $v$ at $x$ is nonzero. By continuity and a finite subcover, there are finitely many product neighborhoods on which a prescribed derivative of order $m$ is bounded away from zero. An order-zero neighborhood has empty small sublevel for sufficiently small $\delta$. In an order-$m$ interval ($m\ge1$), Rolle's theorem gives at most $m$ solutions each of $v=\delta$ and $v=-\delta$. Each nontrivial sublevel component has length $O(\delta^{1/m})$, by the mean-value formula for divided differences on $m+1$ equispaced points inside it. Point components have zero mass by the Frostman bound. Summing over the finite cover gives $\nu\{|v|\le\delta\}\ll \delta^\kappa$ for a common $\kappa>0$.

For a fixed analytic tuple $f$, define $L_h=\|(h\cdot f)'\|_I$. For any real direction $h$ with $L_h>0$, normalize $h\cdot f$ by subtracting its value at one base point and dividing by $L_h$. These phases are uniformly bounded in $C^2$ on a larger compact interval by finite-dimensional norm equivalence on the space modulo constants. The normalized affine derivatives on $I$ are unit vectors of the analytic derivative space. Use a fixed smooth extension and an amplitude equal to the product of a fixed projective chart cutoff and a smooth function of the angular derivative divided by $\delta$. The latter vanishes for modulus at most $1$ and equals one for modulus at least $2$. The amplitude is real, bounded by one, and has Lipschitz seminorm $O_f(\delta^{-1})$. The phase derivative has modulus at least $\delta$ on its support. The discarded mass is $O_f(\delta^\kappa)$ since the angular factor is bounded away from zero on $I$. For $\xi=2\pi |t|L_h$ choose $\delta=\xi^{-u}$ with $0<u<\epsilon_0$. This satisfies both frequency-dependent bounds uniformly for large enough $\xi$. Restoring the discarded part and treating small $\xi$ trivially gives

$$
\left|\int e(t\,h\cdot f)\,d\nu\right|
\le C_f (|t|L_h)^{-\eta_f},\qquad t\ne0,\quad L_h>0,
\qquad \eta_f=\min(\epsilon_1,u\kappa).
$$

This applies to any fixed finite list of analytic products, polynomial images, and rational or algebraic chart functions whose denominators or vertical derivatives stay nonzero on the localized domain. Constants are common to the directions for that tuple and law. If $1,f_1,\ldots,f_d$ are independent over $\mathbb R$, norm equivalence gives $L_h\gg_f \|h\|$. For example, this gives an ordinary direction-uniform Fourier bound on a polynomial moment curve. With real dependencies, the estimate retains $L_h$ and constant directions have integral of modulus one. For instance $(x,2x+1)$ has no decay along $(-2,1)$, and rational scaling can make a nonconstant derivative arbitrarily small. The GF-126 field-type induction gives the separate lower bound $L_h\gg_f(1+\|h\|)^{-A}$ on nonconstant integer directions: choose finitely many rational evaluation points detecting the derivative span and use the old field's lower bounds on its nonzero linear forms at those points. GF-150 makes the derivative type computable from field names. GF-152/169/179 use grouping of mixed frequencies and exact agreement on constant directions before using power decay. Scalar estimates for separately fixed $h$ would not justify these uniform comparisons. [GF-126, §§1–2](../phase33/cap-two.md) · [GF-150 calibration](../phase34/constructive-normality.md#3-effective-type-and-the-one-missing-calibration) · [GF-152 chart comparison](../phase34/rectangle-followup.md)

Li's stated hypotheses and bounds give existence of constants for each walk and tuple. They supply no numerical calibration in this audit. Computability of the field construction is preserved because GF-101 enumerates all integer guesses with total candidate cutoffs and needs a valid guess to exist. A certified numerical onset by the inherited recipe still needs an explicit valid $Q_{\rm Li}$ for the fixed paired law. The input is Theorem 1.5 of [arXiv:1811.06484](https://arxiv.org/abs/1811.06484). [arXiv:1810.02985](https://arxiv.org/abs/1810.02985) is *Polynomial Index in Dedekind Rings*. Li's earlier [*Decrease of Fourier coefficients of stationary measures*](https://arxiv.org/abs/1706.07184) gives qualitative decay of the projective-circle Fourier coefficients.

## 3. Other published routes

- **Baker–Banaji (2025), Theorem 1.2.** A nontrivial finite analytic contraction IFS on an interval with a non-affine map has power decay for each self-conformal law. The pair branches satisfy these conditions after an affine normalization. They have nonzero derivatives and distinct attracting fixed points. The full system can use the four two-digit branches. For the regular scalar charts of GF-94/101, take the conjugates by $g$ of *all* words of a fixed length $\ell$ on the paired alphabet, then normalize $g(I)$ affinely. The derivative bound on conjugates is at most $(\max |g'|/\min |g'|)4^{-\ell}<1$ for large $\ell$. These are analytic diffeomorphisms onto their images, with positive weights $2^{-\ell}$ and pushforward stationary law. At least one of the two constant-word conjugates is non-affine. Indeed, for symmetric positive $A,B$ their top eigenspaces differ, so
  $$
  \rho(A^\ell B^\ell)\le\|A^\ell B^\ell\|_2
    <\rho(A)^\ell\rho(B)^\ell.
  $$
  Equality in the operator norm bound would require a common top eigenline. Attracting projective multipliers are the inverse squares of the expanding eigenvalues, and are preserved by regular conjugacy. Two affine conjugates would have a product multiplier equal to the product of their multipliers, contradicting this strict inequality. Affine rescaling preserves power decay. This checks the original independent scalar route, including for decreasing charts. The theorem's phase-by-phase decay has no joint direction parameter of the form used in §2. [Baker–Banaji, Theorem 1.2 and §3.2](https://d-nb.info/1368821251/34#page=4) · [GF-101, D1](../phase31/cap-two-fields.md#d1-relative-charts-and-simultaneous-selection)
- **Sahlsten–Stevens (2024), Theorem 1.1(2).** The paired system and the full four-branch system both give a finite full-shift expanding Markov map by inverting the branches, after rescaling $I$ to $[0,1]$. All branch intervals are disjoint, every branch maps onto the entire ambient interval, contraction gives uniform expansion for each defined iterate, and the analytic branches have bounded distortion (for a word, $|(\log |T_w'|)'|=2c/(cx+d)\le6$ on $I$). A Bernoulli law on the block alphabet is the nonatomic equilibrium state for the branchwise log-weight potential, whose variations vanish on cylinders. Total nonlinearity follows from the multiplier inequality above with $\ell=1$. If $\log|T'|$ were cohomologous to a branchwise constant function, summing over the two fixed orbits and the period-two orbit coded by $AB$ would make the inverse multipliers multiply exactly. Thus the theorem gives power decay for these exact probabilities. Its scalar conclusion does not supply §2's normalized all-directions estimate. [Sahlsten–Stevens, assumptions and Theorem 1.1](https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-sahlsten-stevens-FINAL.pdf#page=3)
- **Jordan–Sahlsten (2016), Theorem 1.3(2) and Corollary 1.4.** For the Gauss map on a finite digit alphabet they require a Gibbs measure of dimension greater than $1/2$. The finite alphabet removes the countable-alphabet tail condition. The aligned-pair law even fails single-digit Gauss invariance: after shifting once a pair may straddle different original blocks. The paired support has dimension below $1/2$, since the sum of square roots of the two contraction bounds is at most $3/7+3/17<1$ and the same strict inequality holds at an exponent slightly below $1/2$. For the **fair full Bernoulli law**, Theorem 1.3(2) does apply. It is the Gibbs law for the constant potential on the two-digit shift, with entropy $\log 2$. Its Lyapunov exponent is $\lambda=\mathbb E\log(1+X)+\mathbb E\log(2+X)$ by independence of the first digit and tail $X$. The two-digit endpoint bounds give $\mathbb EX\le \frac14\sum_{i,j}(g_i g_j)(3/4)=14039/25740=m$. Jensen gives $\lambda\le\log((1+m)(2+m))<\log4$, so the Gibbs dimension $h/\lambda$ exceeds $1/2$. The theorem gives no such conclusion for arbitrary biased weights without a dimension check. Corollary 1.4 also applies to Hausdorff measure on $E_2$ using its published dimension bound. [Jordan–Sahlsten, theorem and corollary](https://arxiv.org/pdf/1312.3619#page=4) · [Jenkinson–Pollicott, rigorous dimension bounds](https://arxiv.org/abs/1611.09276)
- **Kaufman (1980) and Queffélec–Ramaré (2003).** Kaufman's older Fourier construction requires a dimension parameter above $2/3$, outside the $E_2$ case. Queffélec–Ramaré's Theorem 1.4 applies to a finite alphabet with at least two symbols and set dimension above $1/2$, hence to the full set $E_2$. It constructs a probability on that set with a Frostman bound at a parameter $1/2<\delta<\dim_H E_2$ and power decay after choosing the theorem's loss sufficiently small. These are existence results for specially constructed measures. They do not identify either Bernoulli law of §1. Kaufman's scope here is also corroborated in the introduction of Queffélec–Ramaré. [Kaufman, journal record](https://doi.org/10.1112/S0025579300010147) · [Queffélec–Ramaré, Theorem 1.4 and introduction](https://doi.org/10.5169/seals-66692)
- **Bourgain–Dyatlov (2017).** Their Theorem 2 gives an oscillatory bound for the Patterson–Sullivan measure of the convex co-compact Fuchsian surface in Theorem 1. An IFS semigroup limit set does not identify its Bernoulli probability with that measure. In this case even the obvious group generated by the paired branches contains a nontrivial parabolic: $ABA^{-1}B^{-1}=\left(\begin{smallmatrix}-13&6\\-24&11\end{smallmatrix}\right)$ has trace $-2$ and is not $-1_2$. In $\mathrm{PSL}_2$ this excludes convex co-compactness of that group. The Bourgain–Dyatlov theorem is background for Li and supplies no direct replacement here. [Bourgain–Dyatlov, Theorems 1 and 2](https://arxiv.org/pdf/1704.02909#page=3)

## 4. Repository dependency trace and disposition

The search at the base used both theorem IDs and citation vocabulary. The direct registry hits were checked against the actual argument sections, since a mixed-result record can mention a cap-two theorem for a different component. The following commands rerun the search, including narrative references and public projections.

```sh
git grep -inE 'GF-(94|101|102|126|150|152|169|179|191|212|226|242)\b'
git grep -inE '181[01]\.(02985|06484)|asens\.2525|Li2022|Furstenberg|Baker.Banaji|cap.two'
```

- **GF-94, GF-101 and GF-102.** The first two use Baker–Banaji on localized regular scalar charts. GF-102 reduces joint uniformity to absolute normality of scalar field elements via Weyl, for rational-linear independence modulo the real algebraic numbers. Its continued-fraction bounds are separate. GF-101 uses the fair capital selection on the paired code. [Phase 30, F5](../phase30/arithmetic-applications.md#f5-computable-selection-at-continued-fraction-cap-two) · [Phase 31, D1–D3 and D5](../phase31/cap-two-fields.md) · [Lean Weyl and selection scope](../../NormalityChecker/CapTwoJointWeyl.lean)
- **GF-126.** Phase 33 §1 uses the paired stationary law and Li for all normalized analytic directions, §2 supplies integer-direction type, and later sections use chart localization and fair selection. The manuscript repeats the bridge in its Zariski density and stationarity lemma and its direction-uniform proposition for Theorem D. [Phase 33 proof](../phase33/cap-two.md) · [Manuscript source](../../papers/16-computable-badly-approx-normality-v2/paper.tex#L181) · [Manuscript verification map](../../papers/16-computable-badly-approx-normality-v2/VERIFICATION.md)
- **GF-150 and GF-152.** Phase 34 uses GF-126 for higher-moment estimates and computable derivative type. GF-152 uses reference-torus comparison for rectangle moments and the constant-direction lattice. The Li calibration is a numerical qualification, with the countable pool of guesses supplying the qualitative existence. [Phase 34 constructive normality](../phase34/constructive-normality.md) · [Rectangle follow-up](../phase34/rectangle-followup.md)
- **GF-169 and GF-179.** Phase 35 J extends the method to moving windows in its stated length range. Phase 36 J supersedes that range restriction with all lengths, using shell and block moments and the inherited GF-152 transfer. Where rational-linear relations occur, the reference means are moving Haar means on cosets determined by the relation lattice. An algebraic dependency such as $y\cdot(1/y)=1$ imposes no nontrivial rational-linear relation modulo algebraic constants, so $(y,1/y)$ still qualifies for joint uniformity. GF-179's Haar fluctuation comparison has Haar scope. [Phase 35 J](../phase35/constructions-and-reciprocals.md#j-rectangle-discrepancy-in-moving-windows) · [Phase 36 J](../phase36/w1-cap2-reciprocal-sol.md#j-moving-windows-of-every-length) · [Phase 37 all-length audit](../phase37/audits/s0-audit-gf176-179-180-sonnet.md#4-gf-179--all-length-moving-windows)
- **GF-191, GF-212 and GF-226.** GF-191's cap-two component (Theorem 6) uses the scalar GF-179 middle-window count to get all words at depth $\tfrac12\log_b T-O_{y,b}(\log_b(2+\log\log(4T)))$. GF-212 I4.1 uses a zero run and differences of centered counts at two nearby lengths. GF-226 L3 uses the same zero-run input with a shorter radix cylinder to get a lower bound at each prescribed length in its power range below $T^{1/2}$. Their other components have separate proofs. [Phase 37, Theorem 6](../phase37/w1-pointprocess-reciprocal-sol.md#L156) · [Phase 38 I4.1](../phase38/w1-cyclotomic-pointprocess-sol.md#i41-a-logarithmic-lower-bound-at-two-nearby-window-lengths) · [Phase 39 L3](../phase39/w1-classical-general-sol.md#l3-individual-prescribed-cap-two-windows)
- **GF-242.** Phase 40 L1 adds tests in a fresh GF-101 selection alongside GF-179's tests. Its scalar eighth-moment transfer uses Li directly on a localized regular chart. Integrals of nonzero frequencies are small because all times are at least the initial shell offset, and every nonzero combined integer frequency is divisible by the corresponding power of the radix. Thus the GF-242 lower estimate itself needs only regular scalar decay. Its assertion that the field also satisfies GF-179 uses the directional bridge. GF-240 and GF-241 share the Phase 40 proof file and refer to GF-226, but their arguments use its cyclotomic or other background components and do not use the cap-two bound. Phase 39 J2 also uses GF-179 as the example $(y,1/y)$, independently of the mixed-order BBP proof. [Phase 40 L1](../phase40/w1-cyclotomic-classical-sol.md#l1-a-logarithmic-raw-lower-bound-up-to-the-quarter-horizon) · [Phase 39 J2](../phase39/w1-classical-general-sol.md#j2-mixed-order-joint-uniformity) · [Registry](../../docs/registry/GF.toml)

For integration, the hypothesis-check flag in GF-242, the corresponding arithmetic-family benchmark note, and the Phase 40 literature disposition can point to §§1–2 as a completed check. Keep **External input** for the analytic theorem, **Paper proof** for the applications, and the explicit **Conditional** qualification for numerical onsets. This audit verifies the inherited external bridge and checks which downstream arguments use it. It leaves the classical benchmark statuses and the open full-horizon fluctuation question as they stand. [Phase 40 flag](../phase40/w2-synthesis-literature-sonnet.md#33-candidate-c--cap-two-fields-and-moving-window-rectangle-discrepancy-gf-179-gf-212-gf-226-new-gf-242) · [Arithmetic-family benchmark](../../docs/benchmarks/arithmetic-families.toml)

## 5. Track N · Prescribed lengths with polylogarithmic slack

**Theorem (Paper proof using External input).** There exists a uniformly computable sequence of aligned-pair cap-two numbers whose real closure inside $\mathbb R$ is computably presented and satisfies GF-179, with the following additional properties. For every transcendental $y$ in that field and each integer $b\ge2$, the properties hold simultaneously for all sufficiently large integer $T$.

Write $k=1+\lfloor\log_2 T\rfloor$ and $S=T-M$. For $1\le M\le T-b^2k^3$ put

$$
L_*=\left\lfloor\tfrac12\log_b(S/k^3)\right\rfloor,\qquad L=\min(M,L_*).
$$

Among the first $T$ digit positions of $y$ there is a $0^L$ run followed at offset exactly $M$ by a $1^L$ run. Define $\mathcal D_T(M)$ to be the maximum extreme interval discrepancy of the orbit on windows of $M$ shifts in $0,\ldots,T-1$. Then

$$
M\mathcal D_T(M)\ \ge\
\begin{cases}
(1-1/b)M, & M\le L_*,\\
L_*/2, & M>L_*.
\end{cases}
$$

The field also realizes each word of length $J=\lfloor\log_b(T/k^3)\rfloor$ within the first $T$ digits. In particular, for each fixed $0<c<1$ one has $\inf_{1\le M\le c\log_b T}\mathcal D_T(M)\to1$. The all-word depth has the optimal leading coefficient since there are at most $T$ possible starts. The window bound has raw lower bound $\tfrac14\log_b S-\tfrac34\log_b k-O(1)$ for $M>L_*$. For any fixed positive fraction of slack this is $\tfrac14\log_b T-O_b(\log\log T)$. The thresholds apply to the freshly selected field.

**Packing and finite implication.** Use zero-based indices for digit positions (position $i$ is the first radix digit of $\{b^iy\}$). Consider starts $i$ with $\lfloor S/4\rfloor\le i<\lfloor S/2\rfloor$. Since $L\le k$ and $S\ge b^2k^3$, both intervals of a candidate pair lie within the horizon, and each pair has disjoint intervals because $M\ge L$. Choose starts greedily for which the two intervals avoid all previously chosen intervals. A chosen pair excludes at most $8L$ candidate starts, by counting possible overlaps of each of its two intervals with each interval of a candidate. For $S\ge20$ there are at least $S/5$ candidates, giving at least $S/(40L)$ pairs. For an integer $A\ge 1024$ use the first $N=\lfloor S/(Ak)\rfloor$ pairs. If a selected pair succeeds, counts of $[0,1/b)$ for the two windows $[i,i+M)$ and $[i+L,i+L+M)$ differ by $L$. Their expected counts are equal, so at least one raw discrepancy is at least $L/2$. When $L=M$ the all-zero window itself gives $(1-1/b)M$.

**Haar expectation for a continuous test.** For a radix cylinder arc $I_w$ of length $b^{-L}$, let $P_w$ be its indicator shrunk at both ends by $\tau=T^{-8}$ and convolved on the circle with the Fejér kernel of degree $D=T^{20}$. For the horizons under consideration the intervals can be shrunk by $\tau$ at both ends. The normalized kernel has tail $O((D\tau)^{-1})$ beyond distance $\tau$, by the sine formula and $|\sin(\pi v)|\ge 2|v|$ for $|v|\le1/2$. Hence $0\le P_w\le1$, $P_w=O(T^{-12})$ outside $I_w$, and $\|P_w-1_{I_w}\|_1=O(T^{-8})$ under Haar measure. The latter bound follows from the tail away from a $2\tau$ neighborhood of the endpoints. Convolution handles intervals at the circle seam and the leakage bound holds at the excluded endpoint. Its Fourier coefficient absolute sum is at most $2D+1$.

Take the nonnegative trigonometric polynomial

$$
F_{T,M}(u)=
\prod_{i\ {\rm selected}}\bigl(1-P_{0^L}(b^iu)P_{1^L}(b^{i+M}u)\bigr).
$$

If all pairs fail at $u$, every product inside the parentheses is $O(T^{-12})$. Thus $F_{T,M}(u)\ge 1-O(T^{-11})\ge1/2$ for all sufficiently large $T$, uniformly in $M$. Under Haar measure, replacing the polynomials in the product by indicators changes the integral by $O(NT^{-8})$. This follows by telescoping products of factors in $[0,1]$ and using Haar invariance under each radix shift. In the indicator product all pair trials are independent by disjoint digit positions, and each has probability $p=b^{-2L}\ge k^3/S$. For all sufficiently large $T$ with the required slack, $N\ge S/(2Ak)$, so the Haar expectation is at most

$$
\exp(-k^2/(2A))+O(T^{-7}).
$$

**Transfer to a regular scalar chart.** Take the stationary suffix with scalar chart $g$ as in §2 and use an integer guess $G\ge1$ for $\left|\int e(n g)\,d\nu_{\rm pair}\right|\le G|n|^{-1/G}$ for all integers $n\ne0$. With $A=1024G$, any nonzero Fourier frequency of the full product is divisible by $b^{\lfloor S/4\rfloor}$, including after arbitrary cancellations between times. Its coefficient absolute sum is bounded by $(1+(2D+1)^2)^N\le 2^{44kN}$. Since $\lfloor S/4\rfloor\ge S/5$ for $S\ge20$, the difference between its two expectations is at most

$$
G\,2^{-S/(5G)+44kN}\le G\,2^{-S/(10G)}.
$$

Summing over at most $T$ lengths, the resulting expectation on the chart is at most $T^{-2}$ for all sufficiently large $T$. Indeed $k$ is of order $\log T$, the slack is uniformly at least $b^2k^3$, and the smoothing error contributes only $O(T^{-6})$.

**All words.** Apply the same product test to a single target cylinder of depth $J$, with starts from $\lfloor T/4\rfloor$ through $\lfloor T/2\rfloor-1$. Select $N=\lfloor T/(Ak)\rfloor$ disjoint length-$J$ trials, which the same packing bound permits since $J\le k$. Now use factors $1-P_w(b^i u)$ and slack $T$ in the transfer estimate. The success probability under Haar is $b^{-J}\ge k^3/T$. There are at most $T$ words, so their summed test expectation is at most $T^{-2}$ eventually. The run $0^J$ places $M\le c\log_b T$ consecutive orbit points in $[0,b^{-(J-M+1)})$, giving the asserted limit, since $J-c\log_b T\to\infty$.

**Selection and effectivity.** Use the GF-101 regular charts on each field extension, localizing the tests to each matched clopen prefix and evaluating $g$ on its fresh suffix. For each base and each pair of guesses $G,T_0$ use the two nonnegative series of horizon sums for $T\ge T_0$. Choose $T_0$ large enough on a valid guess that each expected horizon sum is bounded by $T^{-2}$. The series of test functions are uniformly computable term by term, since the polynomial factors have computable trigonometric coefficients and their finite compositions with $g$ have computable moduli. Cylinder quadrature is the one in GF-101 D1. Integer comparisons $b^{2L_*}k^3\le S$ and $b^Jk^3\le T$ compute the floors without logarithmic equality tests. Empty early horizons or nonpositive all-word depths give a zero test. The tail after horizon $R\ge T_0$ is bounded in expectation by $1/R$ for a valid guess. For target $2^{-s}$ and a prescribed initial prefix of length $v$, the cutoff $R=\max(T_0,2^{s+v})$ is total for every guess and sufficient for each valid guess. Hence the GF-101 pool includes all candidates, along with the inherited tower, type, recurrence and GF-179 tests. Finiteness of both matching potentials forces eventual success for every horizon and every tested length or word, since a failing task costs at least $1/2$. Each transcendental element enters at a finite stage and has a regular chart over the old field at its first entry. This proves the field-wide claim. An explicit numerical onset for the selected element is not estimated here.

## 6. Exact finite checks

The verifier uses integer and rational arithmetic. The AST audit scans this script for float and complex literals, true division, unrestricted exponent syntax, unexpected imports, and forbidden name and attribute references such as `getattr`. It catches these references even when assigned to aliases. The variable-exponent helper checks nonnegative integers before exponentiation.

The matrix section replays the determinants, trace and bracket witnesses, both unipotents, the parabolic commutator, the fixed-point brackets, contraction and separation bounds, and the rational bound on the full fair law's mean. The packing section checks 25,275 discrete cases, including overlapping candidate pairs and long prescribed offsets. Three explicit rational continued-fraction cylinders certify 127 prescribed window lengths in bases 2, 3 and 5. The horizons are 64, 50 and 42 and the largest lengths are 53, 40 and 34, respectively. In each case the whole cap-two cylinder lies strictly inside a single specified radix prefix cell, and the run and count comparisons use the common digits. The horizon-bounded replay checks the packing and digit arithmetic on these cases only. The guarantees for $T-M\ge b^2(1+\lfloor\log_2 T\rfloor)^3$ and for all-word depth follow from the paper proof in §5. [Zero-float verifier](../../scripts/phase41_captwo_audit_sol.py)
