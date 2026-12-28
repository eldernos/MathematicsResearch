# Phase 94 Package B review

**Overall: REVISE** · **0 Blocker, 1 Major, 3 Minor**

The exceptional span \(E_f=\mathbb Q+\mathbb Q f\), the two inverse-branch examples, the missing base-three box of area \(1/36\), the curvature criterion for eligible tuples, the finite-union limit-law construction, and the isolated finite verifier all survive independent checking. The exact two-sided range laws, including the sharp box rate \(I(\epsilon)\) and the computable onsets, currently rest on an incomplete upper-test integral. Expanding the squared shell sum produces a near-pair remainder that is absent from [Selection (4)](../notes/phase94/Typicality/Selection.md) and from the computable tail [Selection (5)](../notes/phase94/Typicality/Selection.md). The omitted term is summable, so the theorems are repairable, but the written budget used by the selector is not justified as printed.

This is an independent adversarial mathematical and code review of Package B at commit `072c13accb2391f84c9f5c947953b736b709ec1d`, tree `6db814ee522b3ddaef577cfc63ef09ad7eb8c197`. The dispatch brief named the same pin with four hex digits omitted. The files audited are [README.md](../notes/phase94/Typicality/README.md), [Selection.md](../notes/phase94/Typicality/Selection.md), [verify.py](../notes/phase94/Typicality/verify.py) and [expected.txt](../notes/phase94/Typicality/expected.txt), read against [AGENTS.md](../AGENTS.md), [Phase 94 dispatch §B](../docs/phase94-dispatch.md), [GF-665](../notes/phase93/Images/README.md), [Decay.md](../notes/phase93/Images/Decay.md), [Images/Selection.md](../notes/phase93/Images/Selection.md) and [A1](../notes/phase94/Fourier/Lower/README.md). Finite checks certify only the stated finite inputs. Cross-model review is not independent human peer review.

| Claim | Blocker | Major | Minor | Verdict |
| --- | ---: | ---: | ---: | --- |
| B1 metric theorem | 0 | 1 | 0 | REVISE |
| B2 examples and box law | 0 | 1 | 0 | REVISE |
| B3 computable selection | 0 | 1 | 2 | REVISE |
| B4 finite unions, LS-82/LS-85, overlap | 0 | 1 | 1 | REVISE |

The single Major is shared: every exact-rate conclusion that cites the upper test inherits it. The B2 missing-box examples themselves are accepted below.

## Findings

**Blockers:** 0.

**Major 1 — The upper-test integral omits a near-pair remainder (`Selection.md` lines 150–168 and 181–185).** After centering, the shell test is
\[
U_N=\frac4{H^2\mu^2}\Bigl(\sum_{H\le b<2H}(W_b-\mu)\Bigr)^2.
\]
The note bounds a far pair by \(E\), a near pair by \(2\mu+E\), and at most \(QN^2\) near partners per base. Expanding the square over ordered pairs therefore gives
\[
\int U_N\,d\nu
\le\frac{8QN^2}{H\mu}+\frac{4QN^2 E}{H\mu^2}+\frac{4E}{\mu^2}.
\]
Display (4) keeps the first and third summands and drops \(4QN^2 E/(H\mu^2)\). The later comparison \(E\le A(2a^2)^{-N}\) and \(\mu\ge a^{-N}\) yields only
\[
\frac{4QN^2 E}{H\mu^2}\le 4AQ N^2(2R)^{-N},
\]
which is summable, but it is not absorbed by the retained terms when \(R\) is close to \(1\) and \(QN^2\) exceeds \(R^N\). The computable tail \(T(L)\) in (5) inherits the omission, and the grouping \(\int F_{il}\,d\lambda\le 1/l^2\) at lines 228–237 uses that tail as a certified budget. The almost-sure upper rate and the existence of some computable onset survive after the tail is repaired. The printed onset algorithm does not.

**Resolution test.** Replace (4) by the three-term expansion above, insert the corresponding geometric tail into (5), and recompute the grouped budgets \(T_i(L(i,l))\le 2^{-i-5}/l^2\). A coarser repair is also acceptable: add a computable threshold \(H\ge QN^2\) and replace \(4E/\mu^2\) by \(8E/\mu^2\). Either repair must be propagated to the scalar laws, the box laws, the finite-union selection, and the synthetic tail controls in the verifier.

**Minor 1 — The near-pair logarithmic window is compressed (`Selection.md` lines 140–142).** Opposite leading terms satisfy \(|U-V|\le\lambda(U+V)\) with \(\lambda\le 1/2\), hence \(|\log(U/V)|\le\log((1+\lambda)/(1-\lambda))\). The next line uses the bound \(4\lambda\). The comparison is true, since \(\log((1+\lambda)/(1-\lambda))\le 2\lambda/(1-\lambda^2)\le 8\lambda/3\), but the write-up jumps to \(4\lambda\) without the elementary estimate. The subsequent width \(16H\lambda\) and the printed \(Q\) remain valid.

**Resolution test.** Insert the two-line comparison, or replace \(4\lambda\) by any other displayed constant that the same algebra supports.

**Minor 2 — The LS-82 discrepancy-onset deduction is too compressed to replay line by line (`README.md` line 112).** The paragraph correctly refuses the exponential law and a logarithmic-in-base discrepancy onset for the original LS-82 value. It then asserts computable fixed-base discrepancy onsets from LS-82 §2 and LS-44 §6, by surviving formal partials, denominator bounds, a fresh zero column, and the separated-stratum modulus. LS-82 already cites that LS-44 modulus for Fourier averages, and LS-44 §6 converts Fourier control into a discrepancy onset, so the deduction is plausible. The present note does not record the resulting onset as a function of base and tolerance, nor the finite-maximum schedule that checks bases up to \(N\).

**Resolution test.** Write the onset map \((b,\epsilon)\mapsto N_0\) from the cited shell modulus, or weaken the sentence to the qualitative divergence that absolute normality already supplies.

**Minor 3 — The Temur comparison uses an academia.edu date (`README.md` line 132).** The note cites a public text dated 23 September 2026 and correctly leaves publication status and priority unverified. A later Zenodo record of the same title is dated 26 September 2026. The overlap statement itself matches the abstract: a computable absolutely normal number whose reciprocal fails simple normality in a prescribed base, by restricted digits, Fourier decay and a summable selection. No theorem in Package B treats Temur as a premise.

**Resolution test.** Pin the compared text by DOI or version date, and keep the unverified-priority disclaimer.

## Independent mathematical audit

### B1. Metric theorem

Let \(f\in\mathbb Q(t)\) be non-affine. On a pole-free interval where \(f'\) and \(f''\) stay away from zero, the local inverse \(g\) satisfies \(g''=-(f''\circ g)/(f'\circ g)^3\). A rational segment \(a+q[0,1]\) inside the image, including a decreasing branch, produces the law of \(X=g(a+qY)\) for fair ternary Cantor \(Y\). The law is atomless and singular.

For \(t=g(a+qy)\) and \(H_R(y)=R(t)\),
\[
H_R''=q^2\frac{R''f'-R'f''}{(f')^3}.
\]
The numerator vanishes identically if and only if \(R\in E_f\). If \(R\notin E_f\), poles and zeros of \(H_R'\) and \(H_R''\) lie over finitely many algebraic values of \(t\). After discarding those preimages, the algebraic \(X\), and the countable ternary endpoints, every remaining Cantor code lies in a closed cylinder whose whole interval avoids the defects. Conditional on that cylinder the code is \(u+3^{-n}Y'\), and the rescaled composite has curvature bounded above and below. [Decay.md](../notes/phase93/Images/Decay.md) then gives polynomial Fourier decay of exponent \(1/36\). Integer Fourier coefficients survive passage to fractional parts. A countable union of cylinder exceptions, followed by a countable intersection over \(R\), gives one full-measure event. Cylinder-dependent Fourier constants need not be summed.

If \(R=d+cf\), then \(R(X)=d+ca+cqY\). This is rational when \(c=0\) and otherwise a nonzero rational-affine image of \(Y\). Both fail base three by the two-sided rational-affine invariance recorded in GF-665. The note correctly refuses to transfer an omitted digit through a rational scaling: \(Y/2\) can contain ternary \(1\).

The lower half of the exact rate is the polynomial Fourier interface. The upper half is Selection §§4–5. Because Major 1 sits in that upper test, the two-sided law is not accepted as written. The classification of failures, the cylinder cover, and the lower-rate localization are accepted.

### B2. Examples and the box law

For \(f=t^2\), \(a=1\) and \(q=1\), one has \(X=\sqrt{1+Y}\) and \(X^2=1+Y\). Off the endpoints, the base-three orbit of \(1+Y\) coincides with that of \(Y\) and misses \([1/3,2/3)\). Extreme discrepancy in base three is therefore at least \(1/3\) at every length. The identity \(t\notin\mathbb Q+\mathbb Q t^2\) puts \(X\) itself on the exact-rate side of the classification, once that rate is repaired.

For \(f=t^2-t\), \(a=0\) and \(q=1\), one has \(X=(1+\sqrt{1+4Y})/2\) and \(X^2-X=Y\). Every member of \(E_f\) is a polynomial \(ct^2-ct+d\), hence takes the same value at \(0\) and at \(1\). A positive monomial takes different values there. A negative monomial has a pole at \(0\). Thus every nonzero integral power lies outside \(E_f\).

The joint obstruction was recomputed from the definitions. If \(u=\{3^i X\}\in[0,1/6)\) and \(v=\{3^i X^2\}\in[1/2,2/3)\), then \(v-u\in(1/3,2/3)\). Also \(\{v-u\}=\{3^i Y\}\). For a transcendental Cantor code the latter never enters \([1/3,2/3)\). The rectangle is therefore empty at every length. Its area is \((1/6)\cdot(1/6)=1/36\). As a difference of the anchored boxes \([0,1/6)\times[0,2/3)\) and \([0,1/6)\times[0,1/2)\), the same empty rectangle forces star box discrepancy at least \(1/72\). At every tolerance below \(1/72\), base three fails, so all four box ranges are at most \(2\). Independent floating-point samples of the periodic control \(Y=1/4\) likewise missed the rectangle; that computation is a finite control only.

The character paragraph is correctly scoped. Eligible tuples are those whose nonzero integer combinations avoid \(E_f\), equivalently those for which \(1,f,R_1,\ldots,R_D\) are rationally independent. Distinct nonzero integral powers of the second example form an eligible tuple precisely when \(\{1,2\}\) is not a subset of the exponent list, because \(t-t^2=-(t^2-t)\). Scalar character rates do not give a uniform onset over unbounded weights: for any length \(N\), some multiple \(kR_1(X)\) lies within \(2^{-N-4}\) of an integer, and the first \(N\) base-two samples then have extreme discrepancy at least \(7/8\). The half-square control shows that a common scalar tolerance likewise fails to transfer unchanged to boxes.

The separate box theorem uses the same Bernoulli rate \(I(\epsilon)\), not a multidimensional entropy rate. That identification is legitimate. A box indicator is still a \(\{0,1\}\)-observable, so the large-deviation cost of an excess remains the scalar function \(I\). The dimension enters only through the grid loss \(2D/g\). For the upper bound, box discrepancy dominates first-coordinate discrepancy, and eligibility puts the first coordinate outside \(E_f\). No independence of coordinates or of bases is used: the product expansion is integrated against the joint law, and bases are combined by a union bound on integrals.

The Fourier directions were checked. A nonzero row with highest index \(j\) produces frequency \(b^j(h_j+v)\) with \(\|v\|_\infty\le K/(b-1)\). After \(b_0\) is large enough that this error is at most \(\kappa\), hypothesis (1) applies. Each integer direction \(h\in\mathcal H_K\) has nonvanishing curvature off finitely many defects, and a small real perturbation changes first and second derivatives by at most \(\kappa\) times the recorded component bounds. Distinct integer directions remain separated when \(\kappa\le 1/2\). The lower box estimate in Selection §§2–3 therefore matches the scalar argument, with complements covering deficits. The sharp box rate still needs the repaired upper test, so B2 is not accepted as a completed two-sided theorem. The missing-box examples stand independently of that repair.

### B3. Computable selection

The conversion of the range tests into continuous majorants is the right computability move. Discrepancy indicators are discontinuous; \(L_N\), \(U_N\) and \(Z_j\) are trigonometric polynomials, or squares of such polynomials, and the algorithm integrates those tests rather than the indicators. Rational searches for \(I\), logarithms, exponentials and the auxiliary parameters terminate because the required inequalities are strict and the functions are computable. Small bases are handled at square lengths by the second-moment bound, Fejer approximation on the finite grid, and interpolation of size \(2(2j+1)/j^2\). Large bases use the retained block and the leading-direction form of (1).

The safety searches terminate without an oracle. Poles, vanishing first derivatives and vanishing curvature of a non-exceptional composite occur only at algebraic preimages. Interval evaluation converges on small rational hulls, and the enumeration never waits on a prescribed hull. Algebraic avoidance enumerates nonzero nonconstant integer polynomials, isolates real roots, and shrinks tents until the integral is below \(2^{-i-2}\). Atomlessness makes that search terminate. The selected code is transcendental, hence so is \(X\).

The GF-665 selector is correctly reindexed. Grouped tests satisfy \(\int F_{il}\,d\lambda\le 1/l^2\) only if \(T(L)\) is a true tail bound, which is Major 1. Conditional on that repair, the potential has integral at most \(3/4\), nested children can be chosen by dovetailed strict comparisons, and \(\Phi\le 2\) at the selected point. A matched cylinder then forces every unweighted test in a group to be strictly less than one, because a single value at least one would contribute \(2^{i+5}\) to \(F_{il}\). The returned onset \(N_0=L(i,1)^2\) is then legitimate. Matching a queried tuple to a local certificate is effective: the selected ternary prefixes are known, and a transcendental code lies in some safe cylinder for each eligible tuple and rational pair.

Until (4) and (5) are repaired, the claim that the algorithm computes onsets for every eligible expression and tuple is not accepted.

### B4. Finite unions, original fields, and overlap

For a finite list \(f_1,\ldots,f_s\), the failure space is the union of the spans \(E_{f_i}\). The changing densities \(w_j=w_{j-1}p_L(L^8 f)\) force ternary zero blocks in each \(f_i(x)\). Simple normality would make the zero count in places \(8d_j+1\) through \(9d_j\) equal to \(d_j/3+o(d_j)\), by subtracting prefix counts. The construction therefore kills simple normality of each \(f_i(x)\), and rational-affine invariance kills every member of the union. The note correctly refuses a common omitted digit for those affine images.

The Fourier increments were reconstructed harmonic by harmonic. After \(u=f(x)\), the phase \(kL^8 u-tH(u)\) is treated by integration by parts when \(|t|\) is at most half the linear frequency, and by a stationary-phase split otherwise. Summing against the coefficient bound \(O(L^2/k^2)\) gives \(C_j L^{-2}\). A second integration by parts in \(x\) gives \(C_j L^{10}/|t|\). Splitting at \(|t|=L^{16}\) produces the printed increment \(2^{-j-2}\max(1,|t|)^{-1/16}\) once \(L\) is large. The scale is chosen after \(C_j\) is computed from the previous density, so growing stage constants do not enter the limit law. The range tests are applied to that one limit law, with decay exponent \(1/16\) after summing the tail. The construction therefore does not change laws between sample lengths, and it does not ask a single Fourier constant to serve every scale of the density recursion. The same Major 1 repair is required before the exact rates on the limit law are accepted.

The LS-85 paragraph makes no unsupported upgrade: denominator onsets remain approximation data, and neither original selector is claimed to satisfy the new range tests. The LS-82 paragraph likewise refuses the exponential law. Its fixed-base discrepancy claim is the compressed deduction recorded as Minor 2.

The overlap assessment is consistent with the primary texts that were readable in this review. Manai, arXiv:2609.24665v1, Theorems 1.3–1.4 and §4.1, already classify locally \(C^2\) preservers and use a curved inverse of a bad Bernoulli law, including an absolutely normal input. Manai, arXiv:2508.09319v4, Theorems 1.1–1.2, give full-measure and computable simultaneous polynomial images, with a different family and a fixed-base discrepancy scale. Banaji–Yu, arXiv:2606.09743v2, Theorem 1.3, give qualitative polynomial decay for sufficiently nonlinear analytic images, including vector-valued maps. None of those statements supplies the prescribed exceptional span, the two-sided exponential range, or the computable onsets claimed here. The editorial recommendation of a separate treatment for the finite-union theorem with the exact box law and computable onsets is proportionate, and the note correctly holds any release pending proof review and source comparison. Temur’s public text was not retrieved in full; the abstract-level overlap recorded in the note is consistent with the qualitative reciprocal example, and priority remains unverified.

## Isolated verifier replay

The two replay files were copied to an empty temporary directory and run under CPython 3.13.13. Standard output was captured as raw bytes.

| Command | Exit | stdout | stderr | Match to `expected.txt` |
| --- | ---: | ---: | --- | --- |
| `python -I -B verify.py` | 0 | 385 bytes, 0 CR | empty | yes |
| `python -I -B -O verify.py` | 0 | 385 bytes, 0 CR | empty | yes |
| `python -I -B verify.py --check expected.txt` | 0 | 385 bytes, 0 CR | empty | yes |
| `python -I -B -O verify.py --check expected.txt` | 0 | 385 bytes, 0 CR | empty | yes |
| `python -I -B verify.py --check verify.py` | 1 | empty | `rejected: expected transcript mismatch` | n/a |
| `python -I -B verify.py --check bad_expected.txt` | 1 | empty | `rejected: expected transcript mismatch` | n/a |
| `python -I -B -O verify.py --check bad_expected.txt` | 1 | empty | `rejected: expected transcript mismatch` | n/a |

Here `bad_expected.txt` is `expected.txt` with the first byte flipped. The successful transcript is the recorded 385-byte LF file. An AST walk found no `assert` nodes, no true-division nodes, and no float or complex literals. The names `float` and `complex` occur only in the script’s own denylist. The twelve internal corruptions listed in `verify.py` are rejected on the successful path, as the transcript reports. Independent recomputation confirmed the box area \(1/36\), the interpolation threshold comparison at square indices \(512\) and \(513\), and the curvature numerator \(-2h+6ky\) for \(S=ht+kt^3\) on the second branch. Those checks certify only the stated finite identities. They do not certify Fourier decay, an infinite selection, or an asymptotic onset.

## Standing disclaimers

Finite checks certify only finite inputs. Cross-model review is not independent human peer review. No benchmark status, Lean claim, or conclusion about an unchanged classical constant follows from this review.
