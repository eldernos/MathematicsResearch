# Phase 98 Package E · Independent cross-family adversarial review

**ACCEPT WITH MINOR NOTES · 0 Blocker · 0 Major · 3 Minor**

Reviewed commit `f8f13c897307a635ae063373fa57ddd6f5af8ca0`. This is an informed, cross-family adversarial review of Package E after comparison with the frozen E0 first pass, Package D, Phase 88 SharedFibre, and dispatch § E. Cross-model review is not independent human peer review. Finite checks cover only the tested inputs. All line numbers below refer to `notes/phase98/MixedTraces/` unless a dependency is named.

The norm-minus-one trace pairing, the no-aliasing Laurent identity, the unsteered bound \(D_N>3/4-13/(16N)\), the steered bound \(D_N>3/4+1/(8N)\) for every \(N\ge 5\), the four residue-class counts, the stated bit lengths, the GF-697 composition, the paired-family \(3/4\) ceiling, and the fixed-base bridge all survive. Three minor repairs remain in one signed-coefficient display and in the finite-certificate replay protocol.

| Component | Verdict | Reason |
|---|---|---|
| E1-E2 | ACCEPT WITH MINOR NOTES | Pairing, involution, error bound, constant-term identity, \(c_0=-12\) at time 4, and all four negative controls check. One signed coefficient at exponent \(-2\) is printed with an unmatched absolute-value bar. |
| E3 | ACCEPT | All four residues \(N\equiv 0,1,2,3\pmod 4\) check, including \(H=(3N+1)/4\) at residue 1. Steering uses \(\alpha=-12A^4 x\), odd \(k\), and the advertised bit lengths. Scope stays extreme discrepancy, with a norm-\(-1\) unit and no \(2^N\) cap. |
| E4-Stretch | ACCEPT | The paired-family ceiling, the coupled fourth-moment cancellation at time 4, the later moment \(p_2=-604800\), the cubic residual, and the open status of a fixed gain above \(3/4\) are correctly scoped. |
| Bridge-Chart | ACCEPT | The D/E chart matches the cited sources. The SharedFibre comparison records a necessary prefix constraint, the missing multiplier relation, and the upper-range direction of a changing-base witness. Zero fixed-base normality verdicts and zero benchmark changes follow. |
| Verifier | ACCEPT WITH MINOR NOTES | Isolated replay matches `expected.txt` under both modes. Independent AST and orbit checks pass. Matching the transcript does not prove that the negative controls ran, and it does not police unused floating-point literals. |

## Claimed theorems, restated

Fix a real quadratic irrational \(x\) with conjugate \(\bar x\), a positive integer \(A\) such that \(Ax\) is an algebraic integer, and a unit \(u>1\) of norm \(-1\). Write \(z=u^k\) with \(k\) odd, \(m\) even and \(m\ge N\), and
\[
f(Z)=Z-Z^{-1}+Z^m+Z^{-m},\qquad b=Aq\,f(z).
\]
The sample is \(y_i=\{b^i x\}\) for \(0\le i<N\), including \(y_0\). Extreme discrepancy \(D_N\) uses every half-open subinterval of \([0,1)\). Star discrepancy \(D_N^\star\) keeps the left endpoint at zero.

**E1.** Both traces \(z-z^{-1}\) and \(z^m+z^{-m}\) are positive integers, the second larger than 2, so \(b\) is an integer base. The identity \(f(-Z^{-1})=f(Z)\) gives \(c_{-t}=(-1)^t c_t\) for \(f^i=\sum_t c_t Z^t\). After subtracting an explicit integer, the circular distance from \(\{b^i x\}\) to \(\{(Aq)^i c_0 x\}\) is at most \(|x-\bar x|(4Aq)^N/z\). The sign of the error may change.

**E2.** For \(i<m\), a zero exponent forces the small steps and the large steps to balance separately. Odd powers have vanishing constant term. For even \(i=2s\),
\[
[Z^0]f(Z)^{2s}=\binom{2s}{s}[v^s](1-v^2)^s.
\]
Through the safe range the constant term vanishes if and only if \(4\nmid i\), with value \(1\) at time 0 and \(-12\) at time 4 when \(4<m\).

**E3.** With \(q=1\), least even \(m\ge N\), and error below \(1/(32N)\), one has \(D_N>3/4-13/(16N)\) and \(\ell(b_N)=O_x(N^2)\). For \(N\ge 5\), Lemma D1 applied to \(\alpha=-12A^4 x\) at degree 4 and width \(1/(32N)\) produces one further hit at time 4 and
\[
D_N>\frac{N-\lceil N/4\rceil+1}{N}-\frac1{8N}\ge\frac34+\frac1{8N},
\]
with \(\ell(b_N)=O_x(N^2\log N)\). The conclusion is extreme discrepancy. The base depends on \(N\).

**E4.** For the specified paired family \(P=\sum_j W_j X_j\), exactly \(\lfloor 3N/4\rfloor\) powers through the horizon have vanishing constant term. The coupled test \(P=X_1 X_2+X_3+\cdots+X_{14}\) cancels the fourth moment and fails to vanish at time 12. A fixed positive improvement above \(3/4\) remains open for polynomial bit length.

## E1–E2 audit

**Traces and involution, README 18–24.** Norm \(-1\) gives \(\bar u=-u^{-1}\). For odd \(k\), \(\bar z=-z^{-1}\), so \(z-z^{-1}=\mathrm{Tr}(u^k)\). For even \(m\), \(\overline{z^m}=z^{-m}\), so \(z^m+z^{-m}=\mathrm{Tr}(u^{km})\). Direct substitution gives \(f(-Z^{-1})=f(Z)\). Raising to the \(i\)-th power yields \(c_{-t}=(-1)^t c_t\). Independent sparse expansion checked this involution for every even \(m=N+(N\bmod 2)\) and every \(2\le N\le 24\).

**Integer subtraction and error, README 26–44.** Pairing \(+t\) with \(-t\) and subtracting \(A^{i-1}q^i c_t\,\mathrm{Tr}((Ax)z^t)\) leaves
\[
\delta_i=(Aq)^i(x-\bar x)\sum_{t>0}(-1)^t c_t z^{-t}.
\]
The \(\ell^1\) mass of \(f\) is 4, so convolution gives \(\sum_t|c_t|\le 4^i\). For \(i<N\) one therefore has \(\|b^i x-(Aq)^i c_0 x\|\le|\delta_i|\le|x-\bar x|(4Aq)^N/z\). The displayed nearest-integer bound holds for every real \(\delta_i\), and the later choice of \(k\) makes the right-hand side smaller than \(1/(32N)\). Sign changes are allowed, so circular control does not place every forced sample on one side of zero.

**No aliasing and the constant term, README 48–61.** Write an exponent as \(a+mh\). If \(h\ne 0\), then \(|a|\le i-1<m\) for \(i<m\), so a zero exponent forces \(a=h=0\). An odd power cannot balance both pairs. For \(i=2s\), if \(j\) is the number of each small step, the signed count is
\[
\sum_{j=0}^s(-1)^j\frac{(2s)!}{(j!)^2((s-j)!)^2}=\binom{2s}{s}\sum_{j=0}^s(-1)^j\binom{s}{j}^2=\binom{2s}{s}[v^s](1-v^2)^s.
\]
The extracted coefficient vanishes for odd \(s\) and equals \((-1)^{s/2}\binom{s}{s/2}\) for even \(s\). Independent expansion recovered \([Z^0]f^i=0\) for every \(i<N\) with \(4\nmid i\), and recovered \([Z^0]f^4=-12\) whenever \(4<m\). The binomial identity \(\sum_j(-1)^j\binom{s}{j}^2=[v^s](1-v^2)^s\) held for every \(s\le 12\).

**Four failure controls, README 63–68.** At \(N=8\), \(m=6\), \(i=7\), the two unbalanced placements of one large step against six equal small steps contribute \(7+7=14\). For odd \(m=7\), the actual large pair is antisymmetric and \([Z^0]f^2=-4\). For even \(k\), both traces are symmetric and \([Z^0]f^2=4\) at \(m=6\); the independent orbit at \(x=\sqrt2\), \(k=20\), \(N=6\) misses radius \(1/96\) at time 2. In \(\mathbb Q(\sqrt3)\) one has \(\mathcal O_K=\mathbb Z[\sqrt3]\), because \(a^2-3b^2\equiv 0\pmod 4\) forces both coordinates even, and \(a^2\equiv -1\pmod 3\) is impossible. The true trace sum at \(u=2+\sqrt3\), \(k=21\), \(m=N=6\) likewise misses at time 2 for \(x=\sqrt3\). A nonzero real symmetric Laurent polynomial has positive even moments, so formal cancellation on a norm-\(+1\) field stops at the odd times. The polynomial \(Z^2-4Z+3\) takes the integer value 2 at \(2+\sqrt3\), which shows that integrality at one unit value does not force the involution. A fixed polynomial that is integral at infinitely many distinct powers does satisfy the coefficient identity after clearing denominators, as in E0 Proposition 1.

**Period-eight leading coefficients, README 110–124.** At the least even \(m\ge N\), an unbalanced large step has absolute exponent at least \(m-(i-1)\), hence at least 2 for odd \(i\) and at least 3 for even \(i\le m-2\). Independent expansion for \(5\le N\le 20\) recovered the printed coefficient at \(-1\) for odd \(i=2s+1\), recovered a vanishing coefficient at \(-1\) for \(i=4j+2\), and recovered the signed coefficient
\[
\frac{(-1)^j}{j+1}\binom{4j+2}{2j}\binom{2j}{j}
\]
at \(-2\). The first nonzero coefficient dominates the remaining tail once \(4^i/z<1\), which the size choice \(z>4^N\) supplies. For \(x>\bar x\) the forced residues \(2,5,7\pmod 8\) lie near \(0^+\) and \(1,3,6\pmod 8\) lie near \(1^-\). Each side therefore receives \(3N/8+O(1)\) designated points. The split alone gives no star upper bound below \(1/2\).

## E3 audit

**Unsteered count, README 72–75.** Exactly \(\lceil N/4\rceil\) indices in \(\{0,\ldots,N-1\}\) are multiples of 4, including zero, so \(H_0=N-\lceil N/4\rceil=\lfloor 3N/4\rfloor\). With radius \(w=1/(32N)\), the interval \([w,1-w)\) contains at most \(N-H_0\) samples. Finite shrinking of the guard makes the inequality strict:
\[
D_N>\frac{H_0}{N}-\frac1{16N}\ge\frac34-\frac{13}{16N}.
\]
The last comparison holds because \(\lfloor 3N/4\rfloor\ge 3N/4-3/4\). Independent arithmetic checked the inequality for every \(5\le N\le 400\), and the same count starts at \(N=2\).

**Steering and the four residues, README 77–94.** Time 4 has central term \((Aq)^4(-12)x=-12A^4 q^4 x\). Lemma D1 with degree 4 and \(c=32\) finds \(0<\{\alpha q^4\}<w\) for \(\alpha=-12A^4 x\). The triangle inequality then places time 4 at circular distance less than \(2w\), independently of the error sign. The other \(H_0\) samples remain inside radius \(w\). Charging the common radius \(2w\) costs length \(4w=1/(8N)\), and
\[
H=N-\lceil N/4\rceil+1.
\]
Writing \(N=4a+r\), the printed table is exact:

| \(r\) | First \(N\) | \(H\) | \(4H-3N\) | Margin units of the middle expression above \(3/4\) |
|---:|---:|---:|---:|---:|
| 0 | 8 | \(3a+1\) | 4 | 7 |
| 1 | 5 | \(3a+1\) | 1 | 1 |
| 2 | 6 | \(3a+2\) | 2 | 3 |
| 3 | 7 | \(3a+3\) | 3 | 5 |

The same four rows held for every \(5\le N\le 400\). At residue 1 one has \(H=(3N+1)/4\), so the middle expression equals \(3/4+1/(8N)\). The open guard and finite shrinking make \(D_N\) strictly larger. At \(N=5\) the forced indices are \(1,2,3,4\). No positive constant improvement independent of \(N\) follows.

**Sizes, D1 constants, and cost, README 96–106.** The choice \(B>\max(1,|x-\bar x|)\) and \(u^L>2\), followed by an odd \(k\) at least \(L\,\ell(32NB(4Aq)^N)\), gives both the error guard and \(z>4^N\). The norm-\(-1\) recurrence is \(T_{j+2}=T_1 T_{j+1}+T_j\), because the unit equation is \(X^2-T_1 X-1=0\). The enclosure \(z^m<f(z)<4z^m\) gives \(\ell(b_N)=km\log_2 u+\log_2(Aq)+O(1)\). For \(q=1\) one has \(k=O_x(N)\) and \(O_x(N^4)\) bit operations. For the steered construction, the D1 parameters at \(c=32\) rebuild
\[
M=24CKH_4 H_3 H_2/v_1=3\cdot 2^{245}CN^{24}.
\]
Then \(q=O_x(N^{24})\), \(k=O_x(N\log N)\), the trace loop costs \(O_x(N^4\log^2 N)\), and the total cost is \(O_x(N^{24}\log^2 N)\). The worst-case scan is impractically large, as the note states. Each comparison uses exact quadratic floors of \(O_x(\log N)\) bits.

**Star separation, README 126.** Independent reconstruction of the unsteered \(\varphi\) orbit at \(N=2\) found both samples above \(1/2\), hence \(D_2^\star\ge\{\varphi\}>1/2\). Independent reconstruction of the steered \(\sqrt2\) orbit at \(N=8\), \(q=46\) recovered \(D_8\in[0.873454,0.873455]\) and \(D_8^\star\in[0.498454,0.498455]\). The eight E0 C3 rows remain finite measurements with \(D_N^\star<1/2\). None of these observations is an asymptotic star theorem.

**GF-697 composition, README 128–140.** Empty lists for \(N<5\) make the first request \(j'=N-4=1\). The slot \(s=2j'\,2^{\lceil\sqrt N\rceil}\) matches GF-697 §4. Promotion occurs at the first request of \(t=b-1\) precisely when \(s<2t\). Forward evaluation needs slots through \(4j\), inverse evaluation needs slots through \(2(b-1)\), and slots through \(V\) need horizons through \(\ell(V)^2\). Every target appears by \(2t\), so the inverse is at most \(2(b-1)\) and an ordinary output is at most \(2j\). Promoted outputs have \(O_x(\ell(4j)^4\log(2\ell(4j)))\) bits. Instantaneous extreme failure at length \(N\) witnesses persistent extreme failure at the same base. Therefore
\[
1\le J_{\mathrm{PE}}\le J_{\mathrm{E}}\le 2(N-4)2^{\lceil\sqrt N\rceil},
\]
and both logarithmic rates tend to 0. The unsteered list eventually defeats every fixed tolerance below \(3/4\). Interleaving with Package D replaces \(N-4\) by a cumulative request count \(O(N)\).

**Scope, README 10 and 216–229.** The proved statements are extreme-discrepancy lower bounds for real quadratic fields that contain a norm-\(-1\) unit. The bases satisfy \(\ell(b_N)=\Theta_x(N^2)\) or \(\Theta_x(N^2\log N)\), so they leave the range \(b\le 2^N\). The margin \(1/(8N)\) shrinks with \(N\). Fields such as \(\mathbb Q(\sqrt3)\) remain outside the construction.

## E4, chart, and bridge audit

**Substitution criterion, README 146–150.** Scales growing by factors larger than \(2ND\) separate every exponent vector of coordinate size at most \(ND\). For \(N\ge 2\) this also separates distinct original monomials, whose differences have coordinate size at most \(2D\). After substitution the resulting one-variable polynomial satisfies E1's involution. Polynomial degree, polynomial logarithmic height, and polynomial-time coefficient generation keep the output and the evaluation cost polynomial in \(N\). A vanishing multivariate constant term through \(i<N\) forces one hit. More than \((3/4+\delta)N\) such zeros for all large \(N\) would give a fixed improvement. Growing \(d\) is left without a polynomial bound.

**Fourth-moment and paired-family ceiling, README 152–168.** A real mode \(2a\cos\theta\) has second and fourth moments \(2a^2\) and \(6a^4\). Under \(\sum a_j^2=\sum b_j^2\), the fourth moment of a decoupled real-plus-imaginary sum is \(-6(\sum a_j^4+\sum b_j^4)<0\). Independent bounded real and imaginary parts have a rectangular joint support, and no nontrivial such rectangle is invariant under rotation by \(\pi/4\). For \(P=\sum_j W_j X_j\), conditioning on the weights and using the E2 moments produces
\[
(-1)^r\mathbb E(P^{4r}\mid W)=(4r)!\sum_{h_1+\cdots+h_p=r}\prod_j\frac{B_{h_j}W_j^{4h_j}}{(4h_j)!},
\]
with \(B_h=\binom{4h}{2h}\binom{2h}{h}\). Every summand is nonnegative, and a nonzero Laurent weight is nonzero on a set of positive measure. Exactly \(\lfloor 3N/4\rfloor\) powers therefore vanish for every nontrivial member of this paired family. The conclusion uses pairwise matching of the amplitudes.

**Coupled test, README 170–184.** The polynomial \(X_1 X_2+X_3+\cdots+X_{14}\) has \(d=28\), \(D=1\), and \(H=64\). The product has fourth moment \(144\). The twelve added copies contribute fourth moment \(-144\) after the cross terms vanish because \(\mathbb E[X_j^2]=0\). Independent evaluation of the printed recurrence, starting from \(p_r=B_r^2\) and adding twelve copies, recovered \(p_1=0\), \(p_2=-604800\), and \(p_3=22046048640\). Through degree 32 the nonzero constant terms sit exactly at \(0,8,12,16,20,24,28,32\). The guaranteed count for \(N\ge 5\) is therefore at least \(\lfloor 3N/4\rfloor+1\), at degree \(O(N^{27})\), \(O_x(N^{28})\) bits, and \(O_x(N^{56})\) bit operations. This is an isolated extra zero. The finite support check supplies no upper bound on later zero density. The E0 simplex still requires \(\Omega_x(N^{N-1})\) output bits in the stated implementation and does not fit the polynomial-list compiler.

**Actual residuals and the cubic control, README 188–212.** A nonzero central multiplier \(l\) gives \(\|b^i x\|\ge\|lx\|-|\delta_i|\). For \(\sqrt2\) at time 4 and \(q=1\), one has \(17-12\sqrt2>1/40\), because \(679^2>288\cdot 1600\). Formal nonvanishing can still produce a terminal hit, as the coefficient \(900900\) at time 16 does for the E0 \(\sqrt2\) rows at \(N=24,32\). For the plastic unit \(\theta^3-\theta-1=0\), both turning values are negative, the other roots have modulus \(\theta^{-1/2}\), and the trace recurrence starts at \(3,0,2\). Independent integer bisection recovered \(S_{60}=21252274\) and the millionths floors \(85\) and \(781304\). Time 1 therefore lies inside radius \(1/256\), while time 2 has distance larger than \(1/5\). The example rejects automatic propagation from time 1 to time 2. It is a single cubic control, and it leaves cubic impossibility open. No polynomial-bit construction of density \(7/8\), density tending to 1, or a fixed gain above \(3/4\) is claimed.

**Classification chart, README 214–229.** The GF-708 rows match §§2.2–2.3: one-sided odd times, eventual defeat of every fixed tolerance below \(1/2\), and the height-capped surrogate above \(3/8\) with true discrepancy above \(7/16\). The D0 and D1–D2 rows match the one-sided theorems above \(1/2\), including widths \(1/(4N)\) and \(1/(8N)\). The two E rows record circular times, extreme discrepancy, and the two bit regimes. The E0 simplex row records unrestricted height. The SharedFibre row records a lower bound on \(1-D_N\) for fixed or slowly growing bases. The footnote correctly limits surrogate acceptance above \(3/8\) to true extreme discrepancy above \(5/16\).

**Fixed-base bridge, README 231–249.** SharedFibre assumes a nonzero real \(x\) with \(\exp(\gamma x)\) Gaussian rational, and it treats rational-affine images. Its bound is a gap from 1 for \(2\le b\le N/G(N)\). The E bases eventually leave that range. Approximating \(x\) by \(p/B^L\) transfers a mixed hit to a modular constraint on a long radix-\(B\) prefix, with loss at most \(1/(32N)\) at the displayed \(L\). Reading those products as visits of the radix-\(B\) orbit still requires a relation such as \(b_N^i=B^{j_i}\), or a small bound on \(\|(b_N^i-B^{j_i})x\|\) at enough distinct times. A changing-base witness gives only an upper bound on the least failing base and on the first failing rank. Divergence of the lower passing ranges would be new information. Substituting \(b_N\) for one fixed base exchanges the quantifiers. The live roster still lists BC-01, BC-02, and BC-04 as open for full normality, simple normality, and discrepancy. This review changes none of those statuses.

## Findings

**m1 · The signed coefficient at exponent \(-2\) is printed with an unmatched absolute-value bar.** README 118–121. The surrounding sentence asks for the coefficient at \(-2\). The display opens with `|` and never closes it, then equates the left-hand side to the signed quantity \(\frac{(-1)^j}{j+1}\binom{4j+2}{2j}\binom{2j}{j}\). That signed value is negative for every odd \(j\), for example \(-15\) at \(j=1\). Independent expansion confirmed the signed formula for \(5\le N\le 20\). The later identity with factor \((-1)^e\) is the correct signed statement.

Resolution test: print the signed coefficient without absolute-value bars, or close the bars and replace the right-hand side by \(\frac1{j+1}\binom{4j+2}{2j}\binom{2j}{j}\).

**m2 · Matching `expected.txt` does not prove that the negative controls ran.** verify.py 306–329, 349; README 267. The function `controls()` returns a fixed success line. A scratch mutation that replaced the call `controls()` by that same string still exited 0 with empty stderr and reproduced `expected.txt` under both `python -I -B` and `python -I -B -O`. Dropping only the first `reject(...)` likewise left the transcript unchanged. The controls currently raise when they are invoked: mutating the constant-term formula, the steering factor, the residue count, the coupled moments, the cubic residual, or the extreme-margin test all failed closed in both modes. The advertised comparison of raw stdout therefore checks the canned line, and it checks the positive certificates, while remaining silent if the deliberate failures are omitted.

Resolution test: make the success line depend on the labels actually raised, or print one line per rejection, and confirm that skipping `controls()` changes the transcript.

**m3 · Runtime replay does not enforce the no-float claim.** verify.py 1; README 253. An independent AST walk of the committed source found no floating or complex literals, no `float` or `complex` constructors, and no true division. A scratch mutation that inserted an unused literal `1.25` still reproduced `expected.txt` in both modes. The README asks only for standard-library execution and a byte match. The docstring asserts that the program performs no floating-point operations. Runtime replay alone does not check that assertion.

Resolution test: add an AST scan to the verifier, or record the AST check as an external hygiene step beside the replay commands.

## Independent finite replay

The four package files match their Git blobs, with zero CR bytes and no private, host, or local paths. Byte counts and SHA-256 digests are \(28{,}819\) / `96fde376…7283a2` for README, \(12{,}711\) / `8d638204…ab358c` for verify.py, \(4{,}112\) / `e8b1ff65…6354c4` for expected.txt, and \(19\) / `d60f352d…85418c` for `.gitattributes`.

In an isolated scratch directory, `python -I -B verify.py` and `python -I -B -O verify.py` both exited 0 with empty stderr and stdout identical to `expected.txt` (\(4{,}112\) bytes, SHA-256 `e8b1ff6549bcfca32fbbff95b1af88cbf4fa4207eb6b084615082f6c296354c4`). The same byte match was obtained with a second local interpreter running `python3 -I -B` and `python3 -I -B -O`.

Independent of `verify.py`, exact arithmetic recovered the sixteen mixed ppm rows at \(N=5\) for \(\sqrt2\), the steered \(N=8\) star and extreme enclosures, the \(\varphi\) star counterexample at \(N=2\), both time-two misses in the even-\(k\) and norm-\(+1\) controls, the coupled moments, and the cubic residual. Those reconstructions cover only the listed inputs.

Scratch mutations that altered the time-4 constant term, the steering factor \(-12A^4\), the residue identity, a negative-control guard, the coupled moments, the cubic residual, the designated index set, or the extreme-margin test all failed closed in both modes. Loosening the time-4 window from \(1/(16N)\) to \(1/(32N)\) still matched the transcript, because the padded finite exponents make those particular time-4 samples lie inside the smaller radius. Strengthening the finite trace guard by a factor \(10^9\) likewise still matched, because the same padding overshoots the asymptotic threshold. Those two looseness observations concern the finite certificate only.

## Evidence labels

E1, E2, E3, the paired-family ceiling, and the bridge comparison are paper proofs. They are not Lean kernel-verified. Lemma D1 is used as a paper step from Package D. The numerical tables, orbit hashes, and verifier output are finite certificates for the listed inputs only. No statement here changes a fixed-base normality verdict or a benchmark status in BC-01…BC-50, BF, EOP, or OB.

Cross-model review is not independent human peer review. Finite checks cover only tested inputs.
