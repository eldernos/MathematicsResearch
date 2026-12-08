# R2-Ex-DiscEuler review of the hitting-time discrepancy gap

**Reviewer.** R2-Ex-DiscEuler-Grok (`grok-4.7`), cross-provider adversarial review of Wave II exchange lane `W2-Ex-DiscEuler` (`gpt-6.2-sol`).

**Audited files.** [Lane note](w2-ex-disc-euler-sol.md) and [verifier](../../scripts/phase56_w2_ex_disc_euler_sol.py). Cross-read against [Wave I all-base discrepancy](w1-allbase-discrepancy-astra.md), [Wave I Euler blocks](w1-euler-shortruns-astra.md), [Phase 55 displacement](../../NormalityChecker/Phase55ClassicalRecurrence.lean), [half-open arcs](../../NormalityChecker/SharpTranslation.lean), and the signed floors in [Phase 55 Euler exchange](../phase55/w2-ex-e-exchange-astra.md).

**Status.** Cross-provider AI review is not independent human peer review. It does not change an evidence label, a registration, or a benchmark status. No file other than this review was edited.

## Verdict

**Accept with minor fixes.**

No Critical or Major defect. Formula (1) has the stated sign and the factor \(2\) in \(-2X\log X\). Davis’s secondary term and every fixed lag menu change the packing by \(O_b(X)\) only. The guarded spikes \(\nu_j=2^j+8j+24\) attain both coefficients in base \(3\) and meet the Wave I mixed-block and interrupted period-\(2\) caps. The alternating-gap word keeps a linear gap and satisfies \(2\le\mu\le8/3\). The sublogarithmic count in (10) is a sufficient condition for the improved leading coefficient, and that count for \(e\) stays **Open**. The finite certificate replays. One Minor repair belongs in the second, shifted lacunary control.

## Findings

### Critical

None.

### Major

None.

### Minor

**M-1. The shifted series does not inherit the listed numerical floors.** In §3 the series \(3^{-A}\sum_{j\ge0}3^{-2^j}\), \(A\ge16\), is said to attain (8), to satisfy Davis’s all-denominator lower bound, and, by the fixed shift, to give every listed cofactor floor.

Shallit’s theorem supplies bounded partial quotients for \(\sum_{k\ge0}3^{-2^k}\). Rational scaling preserves a uniform bound \(q\|qx\|\ge c\) for some \(c>0\). Since \((\log\log q)/\log q\to0\), that bound implies Davis’s inequality for every large denominator. The spike at position \(A+2^j\) leaves a zero run of length \(2^j-1\), so the deficit at that start is \(A+1\). Formula (8) follows from the spacing, as for any isolated spikes with ratio \(2\).

Those facts do not produce the restricted floors \(35/2\), \(7/2\), \(16\), \(53/2\), \(353/2\), and \(359/2\). Hurwitz’s theorem caps the unrestricted liminf by \(1/\sqrt5\), which lies below \(7/2\). Along the truncation denominators of the unshifted series the scaled error tends to \(1\). The note gives no separate argument that every sequence \(q=a_h b^n\) stays above the listed floors after the shift by \(A\).

Narrow the sentence to the positive constant, Davis’s inequality, the deficit \(A+1\), and (8). The guarded series \(x_*\) already carries both discrepancy coefficients, and its exponent \(\mu(x_*)=2\) is Zhang’s Theorem 1, checked below as **External input**.

### Nit

None.

## 1. The factor \(2\), Davis’s term, and fixed lags

**Paper proof, re-derived.** Let \(X=\log N\), \(C=1/(\log b\,\log\lambda)\), and \(t_1(p)\le\lambda p+A\log(2p)\) for fixed \(\lambda>1\) and \(A\ge0\). The blocks \(p_0=K\), \(t_i=t_1(p_i)\), \(p_{i+1}=t_i+K\) are disjoint of length \(K\). The crude bound \(p_{i+1}\le Dp_i\) gives \(\log(2p_i)\le\log(2K)+i\log D\). Unrolling the sharper recurrence produces

\[
p_i\le\lambda^i\Bigl(\frac{\lambda K}{\lambda-1}+O(\log(2K))\Bigr),
\]

uniformly in \(i\) and in \(K\ge1\). At least \((X-\log K)/\log\lambda-O(1)\) blocks fit. For \(K=\lfloor\log_b(sN)\rfloor-1\) the outside count alone is \(C(X^2-X\log X)-O(X)\).

On the band \(1\le y=N\ell\le A_0X^2\), the same count with \(K=(X-\log y)/\log b+O(1)\) gives

\[
y+JK\ge C(X^2-X\log X)+y-CX\log y-O(X).
\]

The function \(y-CX\log y\) has minimum \(-CX\log X+O(X)\) at \(y=CX\). Adding the two copies of \(-CX\log X\) is (5), hence (1) at \(\lambda=2\), with \(C_b=1/(\log b\,\log2)\). The sign in front of \(2X\log X\) is minus.

**External input, checked against the statement.** Davis’s Theorem 1 says that for every \(\varepsilon>0\) and all sufficiently large \(q\),

\[
\Bigl|e-\frac pq\Bigr|>\Bigl(\frac12-\varepsilon\Bigr)\frac{\log\log q}{q^2\log q},
\]

and that \(1/2\) is sharp along a subsequence. Equivalently \(q\|qe\|\ge(\tfrac12-o(1))(\log\log q)/\log q\). The ratio of logarithms is asymptotically independent of the base. Substituting \(q=a_h b^p\) and (2) produces (7), including the constant factor \(2\) inside \(\log_b(2a_hs\log b)\), which is \(1/(\tfrac12)\). The added \(\log_b p-\log_b\log p\) enlarges the prefactor in (6) by \(O(\log K)\). The block count moves by \(O(\log K/K)\) and the packing by \(O(\log K)\), which is inside \(O_b(X)\). Relative to a pure bound \(t_1(p)\le2p+O(1)\), the coefficient of \(X\log X\) is unchanged.

**Finite lag.** A lag-\(h\) hit at \(j\) forces a lag-one hit in \([j,j+h]\). Otherwise \(d_1(j)<sb^{-h}\) and

\[
d_h(j)\le(1+b+\cdots+b^{h-1})d_1(j)<s,
\]

using \((b+1)s=1\) and \(s=1/(b+1)<1/2\). For a menu of maximum lag \(H\),

\[
t_1(p)-H\le t_{\mathcal H}(p)\le t_1(p).
\]

The menu can advance the first hit by at most \(H\). An additive \(H\) is absorbed by the \(O(\log K)\) term in (6) and does not change either coefficient in (5).

The propagation identity \(d(j+1)=bd(j)\) on a strict nonhit segment is exact, and \(d\le1/2<bs\) keeps (2) from returning a negative waiting time. Wrapping cannot create an earlier hit: the first time \(b^rd\ge s\), one still has \(d(t)\ge s\), because \(bd_{\mathrm{prev}}<bs\) forces the wrapped distance above \(s\).

The cofactor arithmetic is consistent with the inherited floors. For base \(3\), \(s=1/4\), the thresholds \(a_hs\,b^c\) sit strictly below \(35/2\), \(7/2\), and \(16\) exactly for \(c=3,0,0\) at \(a_h=2,8,26\), and below \(53/2\) exactly through \(c=1\). For base \(2\), \(s=1/3\) and \(a_1=1\), both \(353/2\) and \(359/2\) clear \(c=9\) and miss \(c=10\). The unrolling \(p_0=K\), \(p_{i+1}\le2p_i+K-c\) gives \(t_{J-1}\le(2K-c)(2^J-1)\), so the displayed fit condition is sufficient and does not change (5).

## 2. Guarded spikes and the alternating-gap word

**Paper proof, re-derived.** The recurrence \(\nu_{j+1}=2\nu_j-(8j+16)\) holds for \(\nu_j=2^j+8j+24\). From a shift \(p\in[\nu_j,\nu_{j+1})\) the residual zero run has length at most \(\nu_{j+1}-p-1\), and the deficit against \(p\) is at least \(8j+17\). Thus \(t_1(p)\le2p\). Formula (5) supplies the lower bound in (8) at \(b=3\), \(\lambda=2\).

For the matching upper bound take \(K=\lfloor(X-\log X)/\log b\rfloor\) and the arc \([0,2b^{-K})\). Its length costs \(O(X)\). Rows whose next \(K\) digits are zero lie in the arc, and the rows spoiled by spikes number at most

\[
K\cdot\frac{X-\log K}{\log2}+O(K)=C_3(X^2-2X\log X)+O(X).
\]

The choice \(\alpha=1\) in \(K=(X-\alpha\log X)/\log b\) is what makes the second coefficient \(-2\) on the upper side as well. Both coefficients are attained. For every fixed menu containing lag one, (2) and (3) give \(t_{\mathcal H}(\nu_j)=\nu_{j+1}+O_{\mathcal H}(1)\), so the upper limit of the waiting ratios is \(2\).

**Wave I caps.** Successive spikes are eventually more than \(2r\) apart for each fixed period \(r\in\{2,3,4\}\). A nonconstant word on the alphabet \(\{0,1\}\) has a digit \(1\) in every period, so a match of length \(2r\) is impossible for large starts. The Wave I bounds are \(H\le n-\tfrac12\log_3(n/\log n)+O(1)\) for periods \(2\) and \(4\), and \(H\le n-7\) for period \(3\). An \(O(1)\) match obeys both. An interrupted period-\(2\) test whose first block tends to infinity would require an almost periodic stretch with only a fixed number of substitutions. Isolated ones, with gaps tending to infinity, make that antecedent impossible, so the resumption caps of three digits on \(\{0,2\}\) and four digits on \(\{0,1\}\) are not violated. The long zero runs have deficit \(8j+17\), outside the Phase 55 near-maximal window \(H\ge n-12\).

**External input.** Zhang’s Theorem 1 applies with \(N=3\) and \(\lambda_j=3^{-8j-24}\): the logarithmic height is \((8j+24)\log3=O(j)=o(2^j)\), and \(x_*=\sum_j\lambda_j3^{-2^j}\). The theorem returns \(\mu(x_*)=2\). This review checked the hypothesis against the stated theorem and did not re-prove the Padé argument.

**Alternating-gap control.** With runs of length \(n_j-2j\) after \(n_j=3^j\) and gaps of length \(n_j+2j\), the gap fraction \(\alpha_N\) has liminf \(1/4\) and limsup \(1/2\). The orbit collapses to three atoms of weights \(1-\alpha_N\), \(\alpha_N/2\), \(\alpha_N/2\). On \([1/4,1/2]\) the circular minimum is \(1/8+\alpha_N/2\) for the centered alphabets \(01\) and \(12\), and \(\alpha_N\) for \(02\). Thus \(NG_N\) is linear in \(N\). That gap is compatible with an \(O(X^2)\) lower bound and belongs to a different word from the spike series.

For the exponent, the three approximants at scale \(t=3^{n_j}\) have denominator/quality pairs \((a,v)=(1,1)\), \((5/3,4/3)\), \((2,2)\), up to \(o(n_j)\). Ordering by \(v n_j\) gives consecutive ratios \(5/3\), \(3/2\), and \(3/2\). The determinant step therefore yields \(|x_{\rm fill}-p/q|\ge q^{-8/3-o(1)}\) off the selected row, while equality with a selected row has exponent at most \(2\). Dirichlet supplies the matching lower bound \(2\). The exact value remains **Open**, as stated. The \(2\)-adic contribution is \(O(1)\) in \(\log_3 Q\): for the displayed \(d=n_j-2j-1\), which is even, \(v_2(3^d+1)=1\).

## 3. The sufficient count and the Lean signature

**Paper proof, re-derived.** Off the set (10), formula (2) gives \(t_1(p)\le(2-\delta)p\). Along the greedy starts with \(K=\lfloor\log_b(sN/X^3)\rfloor-1\) and \(p_0=\lceil X^2\rceil\), a good step contributes at most \(\log(2-\delta)+o(1)\) to the telescoping logarithm, and (7) caps every other step by \(\log2+o(1)\). If the bad starts up to \(Y\) number \(o(\log Y)\), then \(o(X)\) bad jumps leave

\[
J\ge(1-o(1))\frac{X}{\log(2-\delta)}.
\]

Packing those blocks for arcs of length at most \(X^3/N\), and charging \(N\ell\) above that length, raises the leading coefficient to \(1/(\log b\,\log(2-\delta))\). The same argument at every ratio \(1+\varepsilon\) would send \(NG_N/X^2\) to infinity. Both the count for \(e\) and that stronger vanishing remain **Open**.

The spike starts \(p=\nu_j\) have scaled error of order \(3^{8j+16}\), which lies under the threshold in (10) for every fixed \(\delta>0\). There are \(\Theta(\log Y)\) such starts up to \(Y\). This is why the hypothesis is stated with \(o(\log Y)\).

**Lean specification.** The displayed statement is the one-arc form of (4). In `NormalityChecker.Phase55ClassicalRecurrence`, `shift` is the parent radix orbit, `distInt` is the kernel distance, and `arcCount` counts the half-open arc `Int.fract(u n - α) < ℓ`, the same predicate as `laggedDisplacementAvg_le_arc`. Natural division \((N-H+1)/2\) equals \(\lceil(N-H)/2\rceil\). The strict power inequality matches the strict outside test, and `Finset` deduplicates the union \(B\).

The case split is sound. If some used lag has no pair in the arc, every one of its \(N-h\) edges meets the complement and each outside index meets at most two edges, so the miss count is at least \(\lceil(N-H)/2\rceil\). If every used lag has a pair in the arc, the anchor estimate \(d_h(j)\le b^h\ell\) excludes every marked predecessor. The unconditional minimum covers both branches. The lower bound \(d_h(j)\ge s\,b^{-(t-j)}\) is the general inequality \(\|b^{t-j}\theta\|\le b^{t-j}\|\theta\|\) and does not need a clear nonhit segment.

This review did not re-elaborate the signature. Hail has the `v4.36.0` toolchain and no default `elan` toolchain; the build tree `math-research-build` does not contain `Phase55ClassicalRecurrence.lean`. The local declarations and the half-open convention match the snippet, and the bare `classical` tactic is the idiom already used in `SharpTranslation.lean`. The proof remains a Wave III specification, as the note says.

## 4. Finite replay

**Finite certificate.** An independent AST walk of the verifier found zero `ast.Div` nodes, zero `ast.Assert` nodes, and zero `float` or `complex` literals, constructors, or aliases. Both enclosures contain a longer factorial partial sum on a modest target, and at the verifier’s target they agree on every hit mask and every distance bucket in bases \(2\) and \(3\).

The printed gains are the disjoint-pair bounds. At the three strict improvements the predecessor-union bounds agree across the two menus:

| base | \(N\) | lag-1 blocks | lags 1–3 blocks | lag-1 matching | lags 1–3 matching |
| --- | --- | --- | --- | --- | --- |
| 2 | 32 | \(4/3\) | \(4/3\) | \(15\) | \(31/2\) |
| 3 | 64 | \(16/27\) | \(16/27\) | \(30\) | \(31\) |
| 3 | 256 | \(64/27\) | \(64/27\) | \(123\) | \(124\) |

Hit counts are \((1354,1367,1370)\) in base \(2\) and \((2048,2095,2053)\) in base \(3\). The guarded-window count \(2118\) is the exact size of the scanned range: spikes through \(j=9\), extent \(608+128\), periods \(2,3,4\), starts at index \(25\). The first gap is \(9>8\), so the unchecked prefix of zeros cannot hide a mixed period at most \(4\). The four gap identities are \((3^{L+1}-1)/8\) for the odd alternating blocks, and the \(34\) atom costs are the two alphabets at \(17\) weights \(n/64\), \(n=16,\ldots,32\).

Local replay, CPython 3.13.13 on Windows amd64, from the working tree:

~~~text
python -I -B   scripts/phase56_w2_ex_disc_euler_sol.py   exit 0   stderr 0 bytes
python -I -B -O scripts/phase56_w2_ex_disc_euler_sol.py   exit 0   stderr 0 bytes
~~~

The two stdout buffers were byte-identical. Windows text mode expands each of the \(25\) newlines, giving a \(952\)-byte buffer. After replacing `\r\n` by `\n` the buffer is \(927\) bytes and matches the Hail hash printed in the note.

- Verifier SHA-256 `ce65ee9de61114f124d8293d4961e9e012e29f96f9bce3709b1f8085dccc64c6`
- Stdout SHA-256 `e4bb02b40cdf204db64d60d41d8c6f3eb7e1b36c019de8e1e68e79826c5070bd`
- Stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

## Evidence labels

Formulas (1)–(6) and (8)–(9), the lag comparison (3), the cofactor shifts \(c\), the alternating-gap exponent bound, and the sufficient count in §4 are **Paper proof**. Davis’s Theorem 1, Zhang’s Theorem 1, and Shallit’s bounded partial quotients are **External input**. The hit masks, pair gains, \(2118\) mixed windows, four gap sums, and \(34\) atom costs are a **Finite certificate**. The Lean declaration is a Wave III specification, with no kernel proof in this lane. The exact value of \(\mu(x_{\rm fill})\), the upper limit of the waiting ratio for \(e\), and a strict asymptotic improvement of the leading coefficient for \(e\) remain **Open**. No benchmark status changes.
