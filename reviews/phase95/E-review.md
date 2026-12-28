# Independent adversarial review: Phase 95 Package E (Fluctuations)

- **Audited base commit:** `5ad94c988eb9fdb787ad1f66dbf2a3b5c8546e0a`
- **Base tree:** `26761c2f3e5c9a70990f46ab5a30098bd3898faf`
- **Package:** `notes/phase95/Fluctuations/` (`README.md`, `calculator.py`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Cross-checked:** `docs/phase95-dispatch.md` (§Common contract, §E), `notes/phase94/FirstFailure/README.md` (`GF-678`), `reviews/phase94/D-review.md`, `notes/phase95/Index/README.md`
- **Reviewer scope:** Fresh independent cross-family adversarial proof and code review of the Codex-authored package. Reconstruction started from the dispatch contract, GF-678 and Package A, then tested the candidate note for falsification. Finite identities were replayed independently of the package transcript.

> **Standing disclaimers.** Finite checks certify only the finite inputs actually evaluated. They do not establish any asymptotic theorem, mixture law, rank window, prime-winner probability, or claim about an individual unmodified classical constant. Cross-model review is not independent human peer review. Evidence levels remain **Paper proof** for §§1–7 and **Finite certificate** for §8. The prime equivalent \(1/(NL)\) uses the classical prime number theorem as **External input**.

## 1. Verdicts and finding counts

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **Lattice and first moment (§2)** | Strict threshold, exact normalized mean, shared zeroth sample, lattice subsequences, two-component mixture | **ACCEPT** | 0 | 0 | 0 |
| **Deletion lemma and joint hits (§§3–4)** | Bounded-coefficient relations for every fixed \(r\), coarse tuple bound, sharp factorial moments off a sparse set | **ACCEPT** | 0 | 0 | 0 |
| **Void and scan transfer (§5)** | Shared-point mixing function, star and extreme including persistence, exclusion of an unmixed Gumbel law | **ACCEPT** | 0 | 0 | 0 |
| **Arbitrary-order windows (§6)** | Tight log-rank windows for every predetermined injective list and all six tests, including shared powers | **ACCEPT** | 0 | 0 | 0 |
| **Prime and residue marks (§7)** | Unrestricted winner prime probability \(\Theta(1/N)\) and \(1/(NL)\), uniform residues | **ACCEPT** | 0 | 0 | 0 |
| **Finite certificate (§8)** | Exact calculator, independent verifier, transcript, Phase 94 rows, corruption controls | **ACCEPT** | 0 | 0 | 0 |
| **Total** | Package E (`notes/phase95/Fluctuations/`) | **ACCEPT** | **0** | **0** | **0** |

No benchmark status, roster identity, or named-constant normality claim is changed by this package. The audited commit adds only the five Fluctuations files, all pure LF with 0 CR bytes.

## 2. Findings ledger

### Blocker findings (0)

None.

### Major findings (0)

None.

### Minor findings (0)

None.

No resolution test is required. Several arguments in §§3–6 are compressed, but each missing expansion is reconstructible from the displayed estimates and does not hide a failed implication.

## 3. Isolated verifier replay

Each scratch directory contained only `calculator.py`, `verify.py` and `expected.txt`. Interpreter: CPython 3.13.13. Transcript: 37,173 bytes, 239 LF, 0 CR, SHA-256 `9443a5b59c49d6318e6fa138319a33afc442641a354b0c6f01566f52dd6c3980`. Package sources are likewise CR-free.

| Command | Exit | stdout | stderr |
| --- | ---: | --- | --- |
| `python -I -B calculator.py` | 0 | byte-identical to `expected.txt` | empty |
| `python -I -B verify.py` | 0 | byte-identical to `expected.txt` | empty |
| `python -I -B -O verify.py` | 0 | byte-identical to `expected.txt` | empty |
| `python -I -B verify.py --check expected.txt` | 0 | byte-identical to `expected.txt` | empty |
| `python -I -B -O verify.py --check expected.txt` | 0 | byte-identical to `expected.txt` | empty |
| `python -I -B verify.py --check calculator.py` | 1 | empty | `transcript mismatch` |
| `python -I -B -O verify.py --check calculator.py` | 1 | empty | `transcript mismatch` |

The four README corruptions were applied to separate copies and rejected in both modes, with empty stdout and `transcript mismatch` on stderr: the strict sign weakened from `>` to `>=`; a prior maximum `65536` changed to `65535`; rank `2` at base `3` changed to `1`; an earlier upper margin `0` changed to `1`.

AST inspection of both scripts found zero `assert` nodes, zero `float`/`complex` literals, and zero `float`/`complex` calls. Runtime margins are `Fraction` values.

Independent checks, separate from `verify.py`:

- All 54 Phase 94 natural-order rows agree with the corresponding Package E rows after converting GF-678's first failing base \(F\) to rank \(J=F-1\). Status, witness, outward margins and earlier upper margins match.
- All 99 point-input rows, including the three ties, were recomputed from the sorted-sample formulae. First-failure rank and base, previous maximum, passed count, outward margins, earlier upper margins and bit lengths match.
- All 120 interval-input rows were checked at both enclosure endpoints: every earlier base passes at both endpoints, every recorded failure fails at both endpoints, and every censored stop still passes at both endpoints.
- Named-constant and cylinder enclosures contain independently recomputed higher-order bounds. Grid numerators were recovered from the stated radical offsets.
- The four lists, hit/censor counts \(27/27\), \(17/37\), \(8/46\), \(17/37\), comparison counts \(3{,}258\), \(964\), \(530\), \(1{,}395\), and the totals 219 searches and 6,154 comparisons match the transcript. The three ties contribute seven comparisons.

These finite checks do not test the asymptotic claims.

## 4. Lattice, first moment and the shared sample (§2)

The strict threshold is \(k_N=\lfloor Nq\rfloor+1\), so the lattice defect is \(d_N=1-\{Nq\}\in(0,1]\). At integral \(Nq\) the defect is one, not zero. Stirling at frequency \(q=p+\epsilon\), the Taylor expansion of \(ND(k_N/N\Vert p)\) and the adjacent mass ratios tending to \(e^{-\tau}\) give \(h_N a_N=C(d_N)+o(1)\) with the local variance taken at \(q\). The same expansion is uniform for success probability \(p+O(1/b)\).

The exact orbit mean (2) keeps the shared sample at time zero. The mesh \(m_b=D_0 b^{N-1}\) records every grid jump, and the left endpoint is included. When \(D_0\mid b\) the summand is exactly the independent tail \(a_N\). Otherwise digit-cell bracketing changes each large-base mass by \(1+O(N/b)\). Bases below \(e^{\gamma N}\) contribute an exponentially small total. Averaging through \(H\asymp h_N\) therefore preserves the normalized constant \(C(d_N)\).

Conditioning on the comparison first point gives the two ratios in (3): \(r_{N,1}/a_N\to q/p\) and \(r_{N,0}/a_N\to(1-q)/(1-p)\). The weights \(p\cdot(q/p)+(1-p)\cdot(1-q)/(1-p)=1\). The same conclusion for actual large-base orbits uses digit unions at time zero under Lebesgue measure. After the real \(x\) is prescribed, every orbit is deterministic. Conditioning on the positive-measure cells \(\{x\in J\}\) and \(\{x\notin J\}\) is ordinary conditioning; it does not restore independent digits.

Along any subsequence with \(\{Nq\}\to f\), the void limit at scale \(z h_N\) is the two-component mixture (4). The rates \(C(d)w_1\) and \(C(d)w_0\) are distinct because \(w_1=1+\epsilon/p>1>1-\epsilon/(1-p)=w_0\). The second derivative of the mixture at zero exceeds the square of its first derivative by \(C(d)^2\epsilon^2/[p(1-p)]\), which excludes every single exponential, including after a scale change. A reflected Gumbel survival \(\exp(-c z^\beta)\) with finite nonzero initial slope forces \(\beta=1\), already excluded. Distinct residue classes of rational \(q\) produce distinct defects, so the unadjusted scale has no full limit.

## 5. Deletion lemma and higher moments (§§3–4)

The lemma was attacked at within-row relations, exact shared powers, consecutive bases and clusters of comparable size.

A single large base admits no nonzero relation with coefficients bounded by a fixed \(K_0\), because the leading coefficient would have to cancel a geometric tail of relative size \(O(K_0/b)\). Exact collisions such as \(4^i=2^{2i}\) place the two bases in different exponential shells, so they never enter one application of the lemma. Inside a polynomial enlargement of one shell, the kept window of logarithmic width \(D\log H\) spans only \(O(D)\) exponents in each row. The longer coefficient strings are necessary: a single leading term per row leaves a relative error of order \(H^{-1}\), which does not beat the Vandermonde lower bound of order \(H^{-m(m-1)/2}\).

The approximate equation (5) has leader coefficient at least \(1/2\). After blocking indices by \(\lceil\sqrt N\rceil\), \(m\) solutions in one block produce a generalized Vandermonde system in the ratios \(z_l=b_l/b_a\). Distinct integers give \(|z_k-z_l|\ge H^{-1}N^{-A}\). The determinant lower bound \(e^{-o(N)}\prod|z_k-z_l|\) follows from the standard positive factorization of a generalized Vandermonde, or from the integral induction sketched in the note: after factoring the least power, consecutive differences become integrals of derivatives, and the remaining exponent budget stays at most \(mM\). Cramer's rule then forces \(|c_a|=o(1)\). Each block and pattern therefore contributes at most \(m-1\) leaders, and the total deletion is \(O(\sqrt N\,(\log N)^{O_r(1)})=o(N)\). Rational ratios, mixed lower powers and clusters of any size at fixed \(r\) are covered because the strings record every kept coefficient, not merely the top term.

The coarse product bound (7) uses those deletions only after a fixed-degree polynomial majorant has been chosen. Dropping \(o(N)\) samples is absorbed by a fixed slack below the entropy rate. Nonvanishing of every nontrivial frequency sum factors the integral. The union over a fixed grid and over the truncated persistent lengths remains \(e^{o(N)}\).

The sharp estimate (8) uses a Fejer kernel whose width and degree scale with the requested power \(N^{-B}\). Frequency one is included once for the shared zeroth point. Exceptional tuples are counted by a leading-power comparison: after the other bases and leading data are fixed, the remaining base occupies an interval of polynomial absolute width. A single row cannot cancel by dominance. The sandwich between enlarged and shrunk failure indicators costs \(O(N^{-B}a)\) after the one-point bound, including the scan window of width \(O(w)\) about \(\epsilon\). Persistence is handled by the same ambiguity at some truncated length. Summing absolute errors over a critical prefix, exceptional tuples contribute \(e^{-NL+o(N)}\) by the coarse bound, which is smaller than any negative power of \(N\).

A second-moment estimate is not used as a substitute for these factorial moments.

## 6. Shared point, star, extreme and persistence (§5)

The comparison predictor satisfies \(r_N/a_N\to W\) in \(L^1\). For the instantaneous fixed test this is (3). Extreme discrepancy is rotation invariant, including persistence, so \(W=1\). For the remaining cases the truncated independent experiment concentrates, under a hit, on the tilted density \(f_A\). For star the witnessing length concentrates near the unique minimizer \(p_*\), with a strict entropy gap outside a neighbourhood of \(p_*\) and a further gap for counts strictly above the tilted level. Exchangeability identifies the conditional law of the zeroth point. The initial-orientation density is nonincreasing, which upgrades interval-mass convergence to \(L^1\) convergence; reflection treats terminal arcs. Simultaneous hits in both orientations cost \(o(a_N)\), so the star mixture is the equal-weight average of the two optimal arcs. Each such \(W\) is bounded, bounded away from zero, and has integral one.

Factorial moments of every fixed order then converge to \(z^k\int g(t)W(t)^k\,dt\). Bonferroni truncations and the absolutely convergent mixed Poisson series give the void law (9). Exact hit counts follow by the same expansion. Small bases and omitted persistent lengths are restored in probability only; the note correctly declines a uniform-integrability claim for their higher moments.

The optional persistent scale (10) is a comparison-model walk. Instantaneous offsets \(l\ge0\) already contribute the geometric factor \(1/(1-e^{-\tau})\), and negative offsets add the later hitting probabilities. The formula is consistent with the instantaneous constant \(C(d)\) and is not used as an input to (9).

## 7. Arbitrary injective orders (§6)

The rank window \(\log R=NL-\alpha\log N+O_{\mathrm{Pr}}(1)\) is uniform in the predetermined list. Injectivity is essential and is used correctly: there are only \(e^{\gamma N}\) integers below the small-base cutoff, so every prefix of length comparable to \(h_N\) retains a comparable number of large bases.

Exceptional pairs are counted by the oriented smaller-partner bound of Package A, with no upper restriction on base size. The two-row shift estimate still applies because Lebesgue measure annihilates every nonzero frequency. For every distinct pair above \(e^{\gamma N}\), the matching argument gives a uniform strict gain \(O(e^{-(L+\eta)N})\). Nearby powers are matched by logarithmic proximity, not collapsed into shared coordinates. If at most \(3N/5\) positions match, the two Cauchy–Schwarz products have separated frequencies, and the per-row exponent \((\lambda/2)f_v(t)+(1-\lambda)f_v(t/2)\) is minimized at the admissible endpoint \(\lambda=3/5\). Inequality (12) follows from concavity of \(f_v\), with a strict gain at an interior optimizer. If more positions match, consecutive matches in the smaller row force \(\log(b/c)\le 2D\), after which a bounded leading-index deletion restores a joint rate strictly above \(L\). Exact power relations \(b^i=c^j\) have at most \((N-1)/2\) solutions, so they fall under the matching case rather than requiring a separate shared-sample model.

The resulting variance about \(m r(x)\) yields a late void of size \(O(1/t+N^{-5})\). The early tail through \(h_N/t\) is \(O(1/t)\) even for persistence. Borel–Cantelli gives the almost-sure half-width \((1+\zeta)\log N\) separately at each fixed list and tolerance. Adaptive choice among all permutations remains excluded, in agreement with Package A.

The rank form of the void law is claimed only for progressions, primes and fixed \(k\)-th powers, where the critical prefix lies in a polynomial enlargement of one shell. For powers of one integer the note correctly stops at the window: the pair gain does not control exceptional tuples of size three and above.

## 8. Prime and residue marks (§7)

The event that the unrestricted natural-order winner is prime is not the same as a search restricted to primes. Formula (14) excludes every earlier integer, prime or composite. The prime-restricted window of §6 permits earlier nonprime hits and is used only as a comparison.

In the retained window \([h_N/N^4,N^2 h_N]\), inclusion-exclusion through a fixed order and the late fourth-moment bound (15) give an additive \(o(1/N)\) formula for the prime-winner probability. Chebyshev's bounds \(\pi(X)\asymp X/\log X\) and \(r_N\asymp 1/h_N\) then give matching upper and lower bounds of order \(1/N\). The same argument with step \(m\) yields \(\Pr(F\equiv d\bmod m)\to 1/m\). With the external prime number theorem, the scaled prime measure converges on compact subintervals of \((0,\infty)\) and the equivalent is \(1/\log h_N\sim 1/(NL)\). No leading residue bias appears, and no almost-sure infinitude of prime winners is claimed.

The earlier GF-678 bound \(O(N^{-1/2})\) is recovered as a coarser cutoff estimate; the present argument identifies the true order.

## 9. Scope retained by the package

Sections 3–7 use exact vanishing of nonzero Fourier coefficients under Lebesgue measure. They are not transferred to the GF-674 decay classes. The windows are statements in probability at each fixed tolerance, with a weaker almost-sure logarithmic enlargement. There is no effective onset, no moving tolerance, and no assertion about an unchanged named constant. The finite searches are instantaneous diagnostics on the GF-678 inputs; they do not test persistence, the mixture law, or the prime-winner probability. Cross-model review is not independent human peer review.
