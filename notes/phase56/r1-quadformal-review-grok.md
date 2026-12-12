# R1-QuadFormal-Grok · Adversarial review of W1-QuadFormal

**Verdict: Accept.**

Reviewed [notes/phase56/w1-quad-formal-2320-sol.md](C:/Users/chaos/MathematicsResearch/notes/phase56/w1-quad-formal-2320-sol.md), [notes/phase56/w1-quad-discrete-dual-sol.md](C:/Users/chaos/MathematicsResearch/notes/phase56/w1-quad-discrete-dual-sol.md), [scripts/phase56_w1_quad_sol.py](C:/Users/chaos/MathematicsResearch/scripts/phase56_w1_quad_sol.py), and [NormalityChecker/Phase56Quadratic2320.lean](C:/Users/chaos/MathematicsResearch/NormalityChecker/Phase56Quadratic2320.lean). No Critical, Major, or Minor findings. Two Nits are recorded below. This cross-provider AI review is not independent human peer review.

The source hashes match the lane receipts. On Python 3.13.13 both `python -I -B` and `python -I -B -O` exited 0, wrote empty stderr, and produced the same 1,402-byte stdout.

| Object | SHA-256 |
| --- | --- |
| `NormalityChecker/Phase56Quadratic2320.lean` | `21fdbdaa901e83c411df2086d6b52e0815a5addce55ad6f0877db409e414697f` |
| `scripts/phase56_w1_quad_sol.py` | `215d2b0eb4343c48e71808849e305f4852f2880a08b03678c83197a086f8221e` |
| Verifier stdout | `b57c7f1851809fec68e225a724d696fb7a52c2d5cabd2c3057dcaafe379fb4e1` |
| Empty stderr | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The Hail `.olean` hash in the formal note was not recomputed in this review. The Lean source that carries the receipt hash is the file audited here.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

1. **Midpoint comparison inventory at \(N=7\) and \(N=8\).** The formal note correctly isolates the alias projections on row 1: frequency 224 at phase 0 sees the real alias \(-1\) when \(N=7\), and frequency 256 at phase \(\pi/2\) is orthogonal to that real alias when \(N=8\). The stored residual rows also contain frequencies outside all three comparison theorems at those same heights. Row 1 has frequency 244. Row 0 has frequencies 230, 248, 266, and 272. At \(N=7\) every one of these is at least 230, hence outside the open sinc window \(0<F<224\). At \(N=8\) the sinc window reaches 256, so 230, 244, and 248 fall inside it, while 266 and 272 remain above it. For every \(N\ge 9\) the global frequency ceiling 272 lies strictly below \(32N\), and the note's remaining obligation — midpoint sinc factors together with the signs of the non-multiples of 32 — is then the whole comparison gap. The Lean statements themselves leave these cases inside the unproved row inequality.

2. **Evidence label on the backward numerators.** The fiber counts, the synthetic supports, and the moment witness carry bold evidence labels. The reciprocal section states that its centered numerators are an exact finite measurement and that the large-cut correlation remains open. A bold **Finite certificate** label would match the surrounding sections. The prose already keeps the measurement finite.

## 1. The fourteen public theorems

The module declares exactly fourteen public theorems, and the fourteen `#print axioms` commands name those same theorems:

`compact_selector_23_20`, `differenceColumn`, `midpoint_column_alias`, `midpoint_integer_cos_zero`, `midpoint_cosine_reference_compare`, `approximate_column_norm`, `midpoint_column_norm`, `compact_residual_coefficient_error`, `compact_residual_upper_of_reserve`, `signed_interval_residual_carrier`, `signed_midpoint_residual_carrier`, `atomic_approx_dominating_23_20_of_reserved_row`, `compact_midpoint_error_cost_of_reserve`, `atomic_midpoint_dominating_23_20_of_reserved_row`.

The source contains no `sorry`, no `axiom` declaration, no `native_decide`, and no `ofReduceBool`. Finite exhaustion is `decide +kernel`. Kernel replay of that reducer was not repeated here. The Boolean cover below was recomputed independently, and the analytic arguments were read against `Phase55ClassicalRecurrence.lean`.

### Selector, boundaries, and the zero coefficient

A cell \(j\in\{0,\ldots,63\}\) fits a sector \((c,h)\) when one of the three translates \(j+64k\), \(k\in\{-1,0,1\}\), has its closed unit interval inside \([c-h,c+h]\). An axis past the end of a row is accepted, which is the correct reading of a row with fewer than four sectors. The representative lists have sizes 15, 18, 12, and 3. Every one of the 64 cells on each axis matches one of those representatives on all 24 rows simultaneously. All \(15\cdot 18\cdot 12\cdot 3=9720\) representative products are accepted by some row, and the same holds for all \(64^4=16777216\) cells. The multiplicity of accepting rows runs from 1 to 4, so the cover is inhabited and is not a single universal row.

The argument map sends \(u=32\operatorname{arg}(z)/\pi+32\) into a closed cell. At the right endpoint \(u=64\), which is \(\operatorname{arg}=\pi\), the cell index clamps to 63 and the closed bound \(u\le 64\) still holds. Transport by half a turn identifies that cell with an integer \(J\) whose unit interval lies in the sector, and the resulting angular inequality is closed. Every stored half-width satisfies \(1\le h\le 16\), so the private secant lemma's hypothesis \(h\le 32\) is available for every sector. Sector lengths are between 1 and 4.

Mathlib assigns argument 0 to the zero vector, so the selector's quantification over all of \(\mathbb C\) includes a zero Fourier coefficient. Its projection is zero in every direction, and the arc lower bound \(\lVert z\rVert\cos(\pi h/32)\) is then zero as well. No separate zero case is required, and none is omitted.

The private lemmas `projection_arc`, `projection_boundary_nonneg`, and `upper_norm_tangent` prove the closed secant, the nonnegative boundary projection at angular distance \(\pi/2\) from the far edge of the sector, and the squared-norm tangent
\[
\lVert z+r\rVert\le\frac{\lVert z\rVert^2+d^2+u^2}{2u}+\frac{\operatorname{Re}(\overline z\, r)}{u}
\]
for \(u>0\) and \(\lVert r\rVert\le d\). They are not hypotheses of the fourteen public theorems. The formal note places the missing connection from these estimates to the stored coefficients inside the open row arithmetic. That placement is accurate.

### Carrier, reserve, and the two conditional contradictions

`fourierColumn` is the ordered double sum with weights \(w_iw_j\) at locations \(x_i+x_j\). `differenceColumn` identifies its modulus with the cosine test on \(x_i-x_j\), using evenness of cosine to absorb the absolute value. The signed interval and midpoint identities expand the unrounded residual carrier and return the sum of coefficient times real projection of Fourier column minus reference column. Both identities are equalities.

The Phase 55 mesh bound already states that the rounded residual wave is at most `residualUpper - coefficientError` on \([0,2]\). An absolute coefficient error of at most the stored reserve therefore lifts the unrounded carrier only up to `residualUpper`. The reserve values in the twenty-four rows are the positive integers 1, 2, or 3, so the reserve hypothesis is satisfiable, and equality of the real coefficients with the stored weights is one witness. `compact_residual_upper_of_reserve` is the envelope used by both domination theorems.

The interval test \(1-\operatorname{Re}(u e^{i\omega t})\) lies in \([0,2]\) for a unit \(u\), and for frequency at most 272 its Lipschitz constant is at most \(10^9\). Under the A16 domination budget the column norm is at most \(M-1+10^{-6}\). The midpoint norm pays at most twice the positive error mass, hence \(M-1+2E\). Whenever \(M+4E\le 23/20\) this is at most \(3/20\). The approximate slack in the inherited certificate is the larger factor \(150001/10^6\). The exact midpoint slack \(J+A+(3/20)B<0\) follows from that certificate because \(150001/10^6>3/20\) and \(B\ge 0\). The negative residual mesh, sampled at step \(1/32\) on \([0,2]\), bounds the domination test \(B-A-V\) by \(4B\) after the same reserve is restored. The factor 4 is the factor in front of the error mass in the conclusion
\[
\frac{23}{20}<M+4E.
\]
The approximate conclusion is the strict inequality \(23/20<M\). Both antecedents include a signed row inequality centered at the reference actually used: the interval integral in one theorem, and `midpointTest` in the other. Those inequalities are hypotheses. They are not discharged.

`AtomicApproxExclusion23_20` and `AtomicMidpointExclusion23_20` remain open propositions. The Phase 55 transfers for \(\sqrt 2\), \(\varphi\), and the finite two-basis still take those propositions, and the digit transfers still take `RidoutDyadic`. The unconditional comparisons \(10/23<435/1000\) and \(1516575/10^6<\sqrt{23/10}\) stay available from Phase 55 and are independent of the atomic hypothesis. No unconditional declaration at \(23/20\) is present.

The midpoint lemmas that are proved match the note. For \(0<k<N\) every phase-shifted cosine of frequency \(32k\) averages to zero on the midpoint grid, so both the cosine and the sine moment vanish. For \(0<F<32N\) the interval cosine equals a positive sinc factor, at most 1, times the midpoint cosine. At frequency \(32N\) the real part of the midpoint column is \(-1\). Row 1's residual really does contain frequency 224 at phase 0 and frequency 256 at phase 32, which is \(\pi/2\). For \(N>7\) the mode 224 is already covered by the vanishing theorem. The alias statements in the note are the two boundary cases.

## 2. Mixed fibers and the repeated empty column

Under the Phase 55 saturation package, \(\Lambda(N)=o(N)\) and the Abel profile \(S(N)\sim\sqrt{8N/\pi}\), a density-one set of clean positive-orientation cuts has a full column of ordered multiplicity \(r_n\le 1\). The window that carries this conclusion is the tightened window, not the original mixed-fiber window. The original window still allows far and near completions, and the finite \(\sqrt 2-1\) count below exhibits them.

Order endpoints by \(p\le q\) at column \(n=2m+h\), with \(1\le h\le\min(m,2g_m+2,g_{2m}+2)\).

- The mixed range is \(h\le p\le m\), with the partner in \((m,2m]\).
- A far partner, above \(2m\), forces \(1\le p\le h-g_{2m}\le 2\).
- A near pair, with both endpoints above \(m\), forces \(h\ge 2g_m\) and \(0\le q-p\le h-2g_m\le 2\), and also \(q\le 2m-1\).

Moving the cut to \(m+s\) with \(0<2s<h\) keeps the column fixed and expands the mixed interval from \([h,m]\) to \([h-2s,m+s]\). A former far pair stays outside that interval exactly when \(p<h-2s\). A former near pair stays outside exactly when \(p>m+s\): whenever a near pair exists one has \(g_m\le\lfloor h/2\rfloor\), hence \(p\ge m+g_m\ge h-2s\). The three ranges therefore move monotonically and continue to fill the column.

For \(y=\sqrt 2-1\) and \(y=\varphi-1\), the linear coefficients are \(B=2\) and \(B=1\). The first eight bits are `01101010` and `10011110`. In each case exactly one of \(a_1,a_2\) equals 1, and \(D_m=B+2\lfloor 2^my\rfloor/2^m\ge 2\) for every \(m\ge 1\). The signed identity \(2(1-W_m)=z_m^2+D_m z_{2m}\) is then strictly larger than \(2^{1-H_m}\) on a clean cut with \(H_m=\min(K_m,g_{2m})\le m\). Full occupancy of the mixed fibers through \(H_m\) would give the opposite inequality \(2(1-W_m)\le 2^{1-H_m}\). The resulting hole has \(h\le g_{2m}\), so it has no far completion. For \(h\le 2g_m\) the only possible near completion is diagonal, contributing at most 1 to \(r_n\). For the remaining height \(h=2g_m+1\), which is the case \(a_{s+1}=0\), the only candidate off-diagonal near pair is \((s,s+1)\) and that bit is empty. Thus \(r_n\le 1\). Since \(g_m=o(m)\) under the Abel profile, \(H_m\le m\) holds for all large clean cuts, and those cuts have density one.

Let \(D_N\) count distinct missing-mixed columns arising from cuts \(m\le N\). At most \(S(3N)\) of them can use the unique occupied endpoint in \(\{1,2\}\), and at most \(3S(3N)\) can use a completion with \(q-p\in\{0,1,2\}\). Every remaining column in the family has \(r_n=0\) and satisfies \(n\le 3N\), so
\[
\Lambda(3N)\ge 2\max(0,D_N-4S(3N)).
\]
Under \(S(3N)=O(\sqrt N)\) this would beat the Phase 54 subsequential bound of order \(N^{3/5}\) once \(D_N\) exceeded that order by a positive power. Density one controls cuts. A matching lower bound for the number of distinct columns remains open, as the note says.

The obstruction to reading one new column off each cut is the following finite support, for every integer \(t\ge 2\). Occupy \(5t\) and the interval \([11t+1,15t]\). The completed variant also occupies \(1\) and \(20t\); the empty variant occupies \(20t+2\) instead. For every \(m\in[8t,9t]\) the mixed fiber at distance \(j<20t+1-2m\) is exactly the pair \((5t,2m+j-5t)\), and every later mixed fiber is empty. All \(t+1\) cuts therefore have the same first missing mixed column \(20t+1\). That column lies in the original window in both variants and in the tightened window only in the empty variant. Its ordered multiplicity is 2 in the completed variant, from \((1,20t)\) and its reverse, and 0 in the empty variant. The mixed mass on these cuts is exactly \(1-2^{-(20t-2m)}\). The construction was re-derived for general \(t\) and checked again at \(t=7\), outside the verifier's sample \(\{2,8,32\}\). Endpoint geometry alone permits linearly many cuts to share one column, so a packing or multiplicity charge is required before the density-one hole set can raise the defect exponent.

The cuts that can charge one fixed tightened column \(n\) lie in the interval stated in the note. Summing those lengths over \(n\le 3N\) bounds the number of eligible cuts. It does not force the overlaps to be small.

**Finite certificate.** For \(m=1,\ldots,1024\) the verifier's stdout reports, for \(\sqrt 2-1\), 1,022 windows inside the hypothesis \(h\le m\), 3,809 column checks, 3 clean cuts, and 2 eligible clean cuts. Those two cuts contribute 5 holes on 5 distinct columns, with completion counts empty/far/near/both equal to \(2/1/2/0\). The tightened count is 3 empty columns and 0 columns of multiplicity 1. For \(\varphi-1\) the same range has 0 clean cuts, 0 eligible cuts, and 0 tightened defects. These counts match the note and remain finite measurements.

## 3. The reciprocal covariance and the degree-11 dual

For \(y=1/\sqrt 2\) one has \(y^2=1/2\) and \(r_1=0\), so \(L_1=\sum_{j>1}r_j 2^{1-j}=1\). The tail definition gives, for \(n\ge 2\),
\[
L_{n-1}=\frac{r_n}{2}+\frac{L_n}{2}.
\]
Removing the same-column term leaves \(L_{n-1}-r_n/2=L_n/2\). The integer recurrence `carry = 2·old - r_n` therefore stores \(2L_{n-1}\) before the subtraction and \(L_n\) after it. Both are integers. The omitted tail past position \(P=2112\) is at most \((P+1)2^{n-P}\), because \(\sum_{t\ge 1}(P+t-1)2^{-t}=P+1\) and \(r_j\le j-1\). The centered numerator \(k\sum XY-(\sum X)(\sum Y)\) splits bilinearly across \(2L_{n-1}=L_n+r_n\). On \(2\le n\le 2048\) the three numerators are
\[
187596073610,\qquad 93528964124,\qquad 94067109486,
\]
and the first equals the sum of the other two. The even and odd blocks of the corrected numerator are \(23502512992\) and \(23262453764\), both positive. This is the finite measurement described in the note.

The corrected four-copy form is the right exclusion template. If \(F_{\mathrm{sym}}-h(x,y)^T G h(z,w)\ge 0\) on \([0,1]^4\) and \(G\succeq 0\), integration against \(\mu^{\otimes 4}\) yields \(\int F\,d(\mu*\mu)^{\otimes 2}\ge v^TGv\ge 0\). The plus-sign template yields only \(\int F\ge -v^TGv\). For \(F=-1\), \(h=1\), and \(G=[1]\) the plus-sign expression is identically 0, while the integral equals \(-1\) on a probability measure. The same constants make the minus-sign expression \(-2\), so they are a counterexample to the plus-sign shape and are not offered as a minus-sign certificate.

The explicit rank-one witness \(F(s,t)=(s+t-1)^2\), \(h=(x+y,1)\), and
\[
G=2\begin{pmatrix}1\\-1/2\end{pmatrix}\begin{pmatrix}1&-1/2\end{pmatrix}
=\begin{pmatrix}2&-1\\-1&1/2\end{pmatrix}
\]
has exact \(LDL^T\) pivots \(2,0\). Every pairing sees the same sum of the four variables, and
\[
(x+y+z+w-1)^2-2(x+y-1/2)(z+w-1/2)=(x+y-1/2)^2+(z+w-1/2)^2.
\]
The identity is an equality on \(\mathbb R^4\).

**Paper proof with Finite certificate.** The degree-11 residual has mass excess \(103232/10^6\), hence total mass
\[
1+\frac{103232}{10^6}=\frac{17238}{15625}.
\]
Its three weights sum to 1 and its three atoms lie in \((0,2)\). The excess fits under every threshold minus one:
\[
\frac{1118609}{10^6}=1.118609,\qquad \frac{23}{20}=1.15,\qquad \frac{1171122}{10^6}=1.171122.
\]
The normalized moments \(v_k\) determine formal square-root moments through the binomial convolution, and those moments reproduce \(v_k\) exactly. After the map \(x\mapsto 2x-1\), both Hankel shifts \((m_{i+j}\pm m_{i+j+1})_{0\le i,j\le 5}\) have strictly positive \(LDL^T\) pivots. An independent reconstruction produced the same truncated millionths as the verifier, with smallest positive entry 10 millionths on the degree-11 plus shift and 63 millionths on the minus shift. The associated self-adjoint compression therefore has spectrum in \((-1,1)\), and its spectral measure realizes moments \(m_0,\ldots,m_{11}\). Pushing back to \((0,1)\) and scaling the mass by \(\sqrt{1+d}\) produces a positive \(\mu\) whose autoconvolution matches \(\sigma+\rho\) through degree 11, including total mass.

Every polynomial \(F\) of degree at most 11 in each sum variable then satisfies
\[
\int F\,d(\sigma+\rho)^{\otimes 2}=\int F\,d(\mu*\mu)^{\otimes 2}\ge 0
\]
as soon as the corrected pointwise premise holds, regardless of the dimension or degree of \(h\). A uniform negative value of that integral, at any of the three masses, is incompatible with the witness. The degree-9 packet is the same argument through degree 9, at the smaller mass \(1095761/10^6\), and its pivots are likewise strictly positive. It blocks degree at most 9. The degree-11 witness is what blocks a search through degree 11 in each sum variable. A certificate of degree 12 or higher in one variable, or one that uses constraints beyond these moments, remains open.

## 4. Replay

The verifier's own syntax walk rejects `assert`, true division, float and complex literals, and the names `float`, `complex`, `eval`, `exec`, `compile`, and `__import__`. An independent walk of the same tree found zero `ast.Assert` nodes, zero `ast.Div` nodes, zero float constants, and none of those names. The only slash characters are inside strings or comments. Both isolated runs agree with the lane's published stdout hash, and the script hash agrees with the lane's published source hash.
