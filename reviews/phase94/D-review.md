# Independent adversarial review: Phase 94 Package D (FirstFailure)

- **Audited commit:** `01115667f02d6293650435db8eab7ed6db79c12a`
- **Package:** `notes/phase94/FirstFailure/` (`README.md`, `calculator.py`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Cross-checked:** `AGENTS.md`, `docs/phase94-dispatch.md` (§D, §D1–D3), `notes/phase94/Fourier/Lower/README.md`, `notes/phase94/Fourier/Upper/README.md`, and the cited Phase 93 range conventions
- **Reviewer scope:** informed cross-family adversarial mathematical and code review. Reconstruction was from the definitions, the dispatch contract, and the cited A1/A2 arguments. Finite calculator identities were replayed independently of the package transcript.

> **Standing disclaimers.** Finite checks certify only the finite inputs actually evaluated. They do not establish any asymptotic theorem, measure-theoretic limit, or claim about an individual unmodified classical constant. Cross-model review is not independent human peer review. Evidence levels remain **Paper proof** for §§1–7 and **Finite certificate** for §8.

## 1. Verdicts and finding counts

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **D1** | Restricted deterministic sets, Fourier transfer, primes / progressions / perfect powers / powers of one integer | **ACCEPT** | 0 | 0 | 0 |
| **D2** | Logarithmic corrections, shared zeroth sample, scan prefactors, primality and perfect-power corollaries | **ACCEPT** | 0 | 0 | 0 |
| **D3** | Exact bounded calculator, verifier, transcript, corruption controls | **ACCEPT** | 0 | 0 | 0 |
| **Total** | Package D | **0 Blocker / 0 Major / 0 Minor** | **0** | **0** | **0** |

No benchmark status, roster identity, or named-constant normality claim is changed by this package. The commit adds only the five FirstFailure files.

## 2. Findings ledger

### Blocker findings (0)

None.

### Major findings (0)

None.

### Minor findings (0)

None.

No resolution test is required. The compressed sentences noted in the audit below are reconstructible from the displayed estimates and do not hide a missing implication.

## 3. Isolated verifier replay

Scratch directory contained only `calculator.py`, `verify.py` and `expected.txt`. Interpreter: CPython 3.13.13. Transcript: 9184 bytes, 67 LF, 0 CR, SHA-256 `337d9cc887b03f7da57f8f531fdaf3c374a529a1d7cd71d2fc1c887830de90df`. Package sources are likewise CR-free.

| Command | Exit | stdout | stderr |
| --- | ---: | --- | --- |
| `python -I -B calculator.py` | 0 | byte-identical to `expected.txt` | empty |
| `python -I -B verify.py` | 0 | byte-identical to `expected.txt` | empty |
| `python -I -B -O verify.py` | 0 | byte-identical to `expected.txt` | empty |
| `python -I -B verify.py --check expected.txt` | 0 | byte-identical to `expected.txt` | empty |
| `python -I -B -O verify.py --check expected.txt` | 0 | byte-identical to `expected.txt` | empty |
| `python -I -B verify.py --check calculator.py` | 1 | empty | `transcript mismatch` |
| `python -I -B -O verify.py --check calculator.py` | 1 | empty | `transcript mismatch` |

External mutations of the transcript were rejected in both modes, with empty stdout: `F=12` rewritten to `F=13`; the strict sign `>` rewritten to `>=`; the upper square-root endpoint rewritten to the lower endpoint. AST inspection of both scripts found zero `assert` nodes, zero `float`/`complex` literals, and zero `float` calls. Runtime margins are `Fraction` values. The 54 protocol rows contain 27 hits, 27 censored searches, 3258 base comparisons, and zero `UNRESOLVED` tokens.

Independent checks, separate from `verify.py`:

- Every point-input first failure in the transcript was recomputed from the sorted-sample formulae.
- Every interval-input comparison was re-evaluated at both endpoints and at three interior rationals; first-failure identities were unchanged.
- Named-constant enclosures for \(\sqrt{2}\), \(e\), \(\ln 2\), \(\pi\) and the curved cylinder contain independently recomputed higher-order bounds.
- The four joint masses \(1/16\), \(25/648\), \(1/32\), \(271/7744\) were recovered by breakpoint integration.
- The summary tables in `README.md` match the transcript, including prime and convergent-denominator counts.

These finite checks do not test the asymptotic claims.

## 4. D1 audit

### 4.1 Restricted exponential rate

The hypothesis \(M_H=H^{\theta+o(1)}\) on dyadic shells yields \(\#\{b\in\mathcal B:b\le X\}\le X^{\theta+o(1)}\). For the lower location rate, \(\theta\lambda<I\) is matched by \(\theta\lambda<\rho<I(d)\). Digit-cell binomial tails of size \(e^{-\rho N}\), summed over \(e^{(\theta\lambda+o(1))N}\) restricted bases, remain summable. Fixed bases are absorbed by A1 Lemma 1. This gives eventual passage through \(e^{\lambda N}\) even for the persistent range \(P\).

For the matching upper rate, \(\theta\lambda>I\) is matched by \(I<\lambda'<\theta\lambda\). The A2 auxiliary mass satisfies \(a\ge e^{-\lambda'N}\), so
\[
M_H a\ge\exp\bigl((\theta\lambda-\lambda'+o(1))N\bigr).
\]
Near partners remain \(O_K(N^2)\) after restriction. The normalized variance is therefore \(O_K\bigl(N^2/(M_H a)\bigr)\), which is summable. The same comparison survives as \(\theta\to0^+\) with \(\theta\) fixed: one chooses \(\lambda>I/\theta\) and \(\lambda'\) strictly between \(I\) and \(\theta\lambda\), so \(H^\theta a\) still grows exponentially and dominates \(N^2\). The leakage exponent \(2\lambda\) is available for every fixed \(\lambda\), because \(D(\sigma\Vert\eta)\to\infty\) as \(\eta\to0\). Since \(\theta\le1\), one has \(\lambda'<\theta\lambda\le\lambda<2\lambda\), so passing-base leakage is smaller than \(a\).

The shell count law \(N^{-1}\log Z_H\to\theta\lambda-I(\epsilon)\) for \(\theta\lambda>I\) follows from the star-hit lower bound and the persistent-count Markov upper bound. The first-location rate \(I(\epsilon)/\theta\) is the threshold between those two regimes. Adding one to convert \(R\) into \(F\) does not affect the logarithmic rate.

### 4.2 Fourier transfer

The lower-rate cut is adapted from A1 by replacing \(\lambda\) with \(\theta\lambda\): \((1-\delta)\rho>\theta\lambda\). Polynomial decay uses one retained block above a fixed \(b_*\). The weaker decay uses the A1 block lengths \(m_0=\lceil T_0 u\rceil\). The bound on \(u/\sqrt{s\log b}\) still uses the actual location exponent \(\lambda\), including \(\lambda>I\). The summed error is
\[
O\bigl(e^{(\theta\lambda+o(1))N-\rho(N-s)}+N\sum_b(bN)^{-5}\bigr),
\]
which is summable under the restricted count.

For the upper rate, \(\log(H^{s-1})=\delta\lambda N^2+O(N)\). Polynomial decay beats \((6K)^{2N}\) at that frequency. For the weaker hypothesis one fixed \(A\) with \(A\sqrt{\delta\lambda}>2\log(6K)+4\lambda\) is enough, and the hypothesis supplies every \(A\). As \(\lambda\downarrow I/\theta\), a smaller \(\theta\) only enlarges \(\lambda\) and the frequency \(H^{s-1}\). The normalized variance \(O_K\bigl(N^2/(M_H a)+E_N/a^2\bigr)\) remains summable. The count upper bound uses the block estimate at every later length and the comparison \(5\lambda>I\), which holds because \(\lambda>I/\theta\ge I\).

### 4.3 Arithmetic examples

- **Primes.** The Chebyshev bounds \(M_H\asymp H/\log H\) give \(\theta=1\). The sentence that larger primes divide \(\binom{2n}{n}\) at most once and that primes in \((2n/3,n]\) do not divide it is the standard valuation check: for \(2n/3<p\le n\), the valuation is \(2-2\cdot1=0\). The location rate is \(I(\epsilon)\).
- **Fixed progressions.** \(M_H=H/q+O(1)\) for any fixed residue, so the rate is \(I(\epsilon)\).
- **Perfect \(k\)-th powers.** \(M_H\asymp H^{1/k}\), so the rate is \(kI(\epsilon)\). Distinct bases in one half-open shell cannot satisfy \(b^u=c^v\). The pair \(8,16\) lies in adjacent shells, so the half-open convention is necessary. Weighted near relations remain inside the \(O_K(N^2)\) count.
- **Powers of one integer.** Empty shells force an exponent search. For \(\lambda<I\), the count of admissible exponents up to \(e^{\lambda N}\) is beaten by any positive block exponent, and \(s\log(b_0^m)\) is order \(N^2\). For \(\lambda>I\), the exponent shell of size \(e^{\lambda N}\) has near partners controlled by \(|mi-nj|\le\log_{b_0}(8K)\). The resulting rate is \(\log L/N\to I(\epsilon)\) and \(\log\log F/N\to I(\epsilon)\).

Infinitely many prime failures would not by themselves locate the unrestricted first failure. The package keeps that distinction.

**D1 verdict: ACCEPT.**

## 5. D2 audit

The three logarithmic corrections were attacked at the prefactor, the shared sample, the second moment, and the transfer from independent points to orbits.

### 5.1 Single-trial orders

The strict threshold is \(k=\lfloor Nq\rfloor+1\), with lattice defect \(d_N\in(0,1]\). Stirling at frequency \(q=p+\epsilon\), not at \(p\), produces the local factor \(N^{-1/2}\). The geometric tail ratio tends to \(e^{-t_q}\). Omitting the zeroth sample, or fixing it at an arbitrary \(t\), changes the required count by at most one and preserves the order of \(a_N\). The comparison function \(r_N(t)\) is not a claim that the orbit coordinates become independent after conditioning on \(x\).

The entropy \(\Phi(p)\) has a unique interior minimum \(p_*\), with \(\Phi(p)=I+\frac12\kappa(p-p_*)^2+O(|p-p_*|^3)\). A union bound over all \(N\) star thresholds at the worst rate \(I\) would produce an extra factor \(\sqrt{N}\). The written upper bound does not do that. After a \(1/N\) grid, lengths outside a fixed neighbourhood of \(p_*\) have a uniform entropy gap. Inside the neighbourhood each tail is \(O\bigl(N^{-1/2}\exp(-NI-cN(p-p_*)^2)\bigr)\). Summing the Gaussian costs \(O(\sqrt{N})\), and \(\sqrt{N}\cdot N^{-1/2}=O(1)\). For star this yields \(a_N=O(e^{-NI})\). For extreme discrepancy there are at most \(N\) starts per length, which yields \(a_N=O(N e^{-NI})\).

The matching lower bounds use candidate lengths within \(N^{-1/2}\) of \(p_*\): \(\asymp\sqrt{N}\) star arcs and \(\asymp N^{3/2}\) extreme arcs. Each has probability \(\asymp N^{-1/2}e^{-NI}\), so \(\mathbb E V\asymp e^{-NI}\) for star and \(\mathbb E V\asymp N e^{-NI}\) for extreme. The pairwise estimate
\[
\Pr(G_A\cap G_B)\le C N^{-1/2}e^{-NI-cN|A\triangle B|}
\]
is the Hellinger/likelihood-ratio bound under the geometric-mean tilt. The identity \(h=1-\frac12\int(\sqrt{f_A}-\sqrt{f_B})^2\) is exact. On the intersection, the inverse likelihood ratio is bounded by the displayed product after the lattice and threshold adjustments are absorbed into \(C\). The local mass \(O(N^{-1/2})\) is recovered by summing the tilted count. Grid sums of the distance factors are geometric, so \(\mathbb E V^2\le C\mathbb E V\) and \(\Pr(V>0)\ge\mathbb E V/C\). Nearby thresholds may succeed together, but they do not cost an extra power of \(N\).

Thus, for independent uniform samples,
\[
a_N\asymp N^{-1/2}e^{-N\Phi(p)},\qquad
a_N\asymp e^{-NI(\epsilon)},\qquad
a_N\asymp N e^{-NI(\epsilon)}
\]
for the fixed positive test, the star scan, and the extreme scan. The star prefactor is \(\Theta(1)\), not \(N^{-1/2}\). The extreme factor \(N\) is the Kuiper/circular-start count, present in both directions.

A Monte Carlo check with independent uniforms at \(\epsilon=1/5\) and \(N\in\{20,30,40\}\) is consistent with those three orders: \(a_N e^{NI}\) stayed near \(1.77\) for star, \(a_N e^{NI}/N\) stayed near \(0.22\)–\(0.23\) for extreme, and \(a_N e^{N\Phi(1/4)}\sqrt{N}\) remained bounded for the fixed test. This is a finite control only.

### 5.2 Shared zeroth sample and orbit pairs

Across bases the sample at time \(0\) is always \(\{x\}\). Conditioning on that point replaces \(N\) by \(N-1\) and the required count by a neighbouring integer. Both changes are absorbed in \(r_N(t)\asymp a_N\), uniformly in \(t\). They do not move the \(\frac12\log N\) correction, the star \(O_{\Pr}(1)\) window, or the extreme \(-\log N\) correction. What the shared point does change is the second moment: for the fixed test,
\[
\frac{\overline{r}^2}{a_N^2}\to 1+\frac{\epsilon^2}{p(1-p)}.
\]
The identity \(q^2/p+(1-q)^2/(1-p)=1+\epsilon^2/(p(1-p))\) was checked algebraically. For extreme discrepancy, rotation makes \(r_N\) constant. The Paley–Zygmund lower bound uses \(r_N(t)\ge c a_N\), so the inflated second moment changes only the implicit constant in \(O_{\Pr}(1)\).

On an exponential shell the orbit samples are transferred to the independent model by the Fejer-type smoother of degree \(K=N(L-1)\) with \(L=N^{12}\) and width \(w=N^{-10}\). If the frequencies \(\{1\}\cup\{b^i\}\cup\{c^j\}\) have no nontrivial relation with coefficients bounded by \(K\), the shifted points are exactly independent uniforms, with the zeroth point still shared. Lebesgue measure annihilates every nonzero frequency, so the polynomial degree is legitimate here and is not claimed for a general Fourier-decay law. The sandwich between the enlarged and shrunk failure indicators costs \(O(N^{-5}a_N)\). For star and extreme, ambiguity forces the statistic into a \(O(w)\) window about \(\epsilon\); the resulting union over labels is \(O(N^3 w e^{-NI})\), which is \(o(N^{-5}a_N)\) at the stated orders.

Separated pairs therefore satisfy \(\mathbb E X_b X_c=\int r_N(t)^2\,dt+O(N^{-5}a_N^2)\). Exceptional partners are polynomially many. After deleting \(O(1)\) resonant times at fixed degree, every remaining pair has joint cost \(\exp(-2NJ+o(N))\). That coarse bound is enough for the second moment at the critical shell, because \(M_H\exp(-2NJ+o(N))\to0\) while \(M_H a_N\) remains of order \(1\).

Exact shared powers occur in the exponent search. Distinct exponents in \([M,2M)\) share at most a \(1/3+O(1/N)\) fraction of samples. The half-tilt comparison \(\frac12 f_p(t)+f_p(t/2)>J\) follows from concavity of \(f_p\) and \(f_p(0)=0\), with strict concavity at a minimizing length. Cauchy–Schwarz on a shared coordinate produces the exponent \((r/2)f_p(t)+(1-r)f_p(t/2)\), which is smallest at the largest admissible \(r\le1/2\). The resulting joint cost \(O(e^{-(J+\eta)N})\) is enough for the index-shell second moment.

### 5.3 First-location windows

The factorial-moment expansion and the variance about \(M_H r_N(\{x\})\) give the void bound \(\Pr(Z=0)\le C/(M_H a_N)+C N^{-5}\) by Chebyshev, using \(r_N\ge c a_N\). The upper tail of \(F\) is a one-shell void estimate. The lower tail sums per-base probabilities over all earlier bases: a uniform exponential bound through \(e^{\gamma N}\), the refined order \(O(n^\alpha e^{-nJ})\) on \(N\le n\le3N\) by digit cells and the \(1/n\) mesh, and a coarser block rate thereafter. Persistence is handled by the comparisons \(F_{\mathrm{persistent}}\le F_{\mathrm{instantaneous}}\) and by the persistent per-base upper bound.

With \(M_H\asymp H^\theta(\log H)^\beta\),
\[
h_N=\exp(NJ/\theta)\,N^{-(\alpha+\beta)/\theta}
\]
and \(\log F=\log h_N+O_{\Pr}(1)\). For all bases this is exactly the opening table:
\[
NJ+\tfrac12\log N,\qquad NI,\qquad NI-\log N.
\]
Primes contribute \(\beta=-1\) and add \(\log N\). Perfect \(k\)-th powers multiply the centres by \(k\). The almost-sure windows of half-width \((1+\zeta)\log N/\theta\) follow by Borel–Cantelli; the note correctly refuses a bounded almost-sure error at every length. Tightness is a statement about the laws as \(N\to\infty\), not a Gumbel or Poisson limit.

### 5.4 Primality, perfect powers, and multiple hits

The prime centre exceeds the unrestricted centre by \(\log N\), so \(\log(F_{\mathrm{primes}}/F_{\mathrm{all}})=\log N+O_{\Pr}(1)\) and the unrestricted first failure is prime with probability tending to zero. The quantitative bound uses the cutoff \(\sqrt{N}\,h_N\): the void cost is \(O(N^{-1/2})\), and \(\pi(\sqrt{N}\,h_N)\,O(a_N)=O(N^{-1/2})\) because \(h_N a_N\asymp1\) and \(\log(\sqrt{N}\,h_N)\asymp N\). The factor \(N^{-1/2}\) is the cost of that cutoff, not a claimed sharp equivalent. Density zero of prime-first lengths follows by summing \(O(2^{-j/2})\) on dyadic lengths and comparing intermediate lengths with the next dyadic count.

Proper perfect powers through \(X=N^2 h_N\) number \(O(\sqrt{X}\log X)\). The resulting early-hit probability is exponentially small, and the void probability at that cutoff is \(O(N^{-2})\). Both are summable, so almost surely the first failure is eventually never a proper perfect power.

Exact unweighted collisions \(b^u=c^v\) occur only on the diagonal inside one half-open shell. Weighted examples such as \(3\cdot6=2\cdot9\) are covered by the deletion argument. The finite joint masses at \(N=3\) are correctly labelled as carrying no estimate in \(N\).

**D2 verdict: ACCEPT.**

## 6. D3 audit

The protocol is predeclared: \(N\in\{8,12\}\), \(\epsilon=1/2\), bases \(2\) through \(96\), three instantaneous tests, and \(p=1/4\) for the positive test. Failure is strict. Equality passes. The search stops at the first failure, the first unresolved comparison, or the cap. Printed margins are outward bounds in units of \(10^{-12}\); decisions use unrounded rationals.

Enclosure soundness was checked independently of the verifier. After a common integer part is certified, each orbit coordinate is increasing and affine on the input box, so the stored endpoint pair is the exact range of that coordinate. Sorting by the left endpoint therefore records the order at the left endpoint, and the consecutive test \(a_{\mathrm{hi}}>b_{\mathrm{hi}}\) detects a disagreement with the right-endpoint order. Because two affine graphs cross at most once, agreement of endpoint orders implies constant order on the box. A common maximizing candidate at both endpoints then remains a lower envelope for the convex discrepancy, so the endpoint minimum and maximum enclose the true margin. On the protocol inputs, every interval comparison had disjoint sample ranges and identical endpoint orders. A separate search over thousands of wider rational boxes found no certified comparison whose margin failed to enclose the true statistic on a 17-point mesh.

The verifier recomputes every protocol statistic by exhaustive spans at both endpoints, reconstructs convergents from the continued-fraction expansion, and checks the four joint masses by two independent partitions. Zero unresolved protocol comparisons is genuine for these inputs: every tested prefix is decided, and no earlier unresolved base is skipped.

No finite identity in §8 is used as evidence for a limiting law, a prime frequency, or a benchmark change. The named constants are diagnostic inputs only.

**D3 verdict: ACCEPT.**

## 7. Scope retained by the package

The refined windows are Lebesgue theorems at each fixed tolerance. Sections 5–7 use exact vanishing of nonzero Fourier coefficients and do not transfer the logarithmic corrections to the A1/A2 decay classes. The exponential-scale restricted rates do transfer. No onset, no moving tolerance, and no statement about an unchanged named constant is claimed. Cross-model review is not independent human peer review.
