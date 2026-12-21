# Phase 82 Wave 3 · Fresh recheck of F1

**Verdict: REVISE.** The cubic exponent proof and the transition recurrences survive recheck. C8’s internal interval misses $e^\pi$, so the checker does not establish the certificate it reports. The transition-count proof also needs a rounding correction at its explicit inversion step, and the Phase 81 witness is still misidentified.

Reviewed commit `1c20736f44262d23d42d63776c15e12a62929ee8`, tree `5bea3b6f241ad9a6b751632e3919fc7a146b073a`. Both matched before any edit and the checkout was clean. This review compares [the repaired package](../../notes/phase82/Bases/README.md) with [the Wave 2 findings](F1-review.md). Cross-model review is not independent human peer review. Finite checks prove finite facts only.

| Item | Disposition | Evidence |
|---|---|---|
| F1a-1 | PASS | Clearing the recurrence across $d+1$ terms bounds the integer defect strictly below one. The trace pairing and dominance give the field-membership contradiction. |
| F1a-2 | Minor wording remains | Either adjacent point at a nonzero digit can be the good one, and the stated theorem uses the correct quantifiers. In the explanatory sentence, “within δ of rationals” needs the scale $\lvert z-a/q\rvert<\delta/q$. |
| F1a-3 | PASS | The vertex bound and the simplification for conjugates in the left half-plane give the tabulated constants. |
| F1a-4 | PASS | The trace error uses the conjugates of $u=Dx$. For each fixed $Q\ge D$, the trace error tends below the threshold at $Q$. P5 reports its tested terminal subwindows through 160. |
| F1a-5 | PASS | P8 and the note use the maximum over cycle states of the minimum over denominators. P9 restricts negative search results to the input boxes and eleven denominator bounds. An eventually zero digit tail forces the orbit state to be zero. |
| F1b-1 | Minor attribution remains | The square gcd qualification, denominator scale $b^{s+2n}$, and eventual $4b^{-s}$ tail estimate are correct. §2.1 still attributes GF-603 to base 2. The registered antecedent is the [Phase 81 base-10 witness](../../notes/phase81/Bases/README.md#1-the-liouville-witness-the-nonsquare-exponent-is-exactly-3). |
| F1b-2 | PASS | The reduced Padé landmark has the required upper denominator $D^*=2b^{s+3n}$. The Legendre step, the successor estimates, all three ranges, and the uniform factorial onset hold. Details below. |
| F1b-3 | Minor proof detail remains | The geometric Padé lower bound is correctly limited to squares with integer $\theta\ge3$. The two upper error estimates alone imply a lower bound on the exponent, while the sentence that the landmark exponents *tend* to the specified value needs a two-sided error estimate, including at $\theta=3$. The displayed finite value for $j=6$ agrees with the limit to four truncated places. |
| F1c-1 | PASS | Bruiltet’s Corollary is threshold-only and B′ uses coefficient height. The specialization divides by $q$. Philippon’s Corollary 2 is a product bound and the Euclidean height convention is identified. [Bruiltet, p. 244](https://www.impan.pl/shop/publication/transaction/download/product/82616#page=2) · [Philippon, pp. 113–114](https://matwbn.icm.edu.pl/ksiazki/aa/aa88/aa8822.pdf#page=1) |
| F1c-2 | Source correction passes, C8 certificate fails | §4.1, p. 456 supplies the $q\ge3$ measure after the continued-fraction extension. Theorem 4.6 at degree one uses the measure parameter $M\ge16$, and the small-height extension is stated separately. The $e^\pi$ cutoff in §3.2 is correct as $q>(e^\pi+1)^2\approx582.773$. Its shorthand $q>582$ there and in C8 is equivalent for integral $q$. [Waldschmidt, pp. 456 and 458–459](https://doi.org/10.1017/S1446788700021431) |
| F1c-3 | Recurrences pass, explicit inversion needs repair | Both maps include the starting position. BC-15 starts at $n=1$ and its upper-height clamp applies at $n=1,2$. The base-10 transfer survives cancellation. The asymptotic order holds, with a floor error in the written derivation of the explicit constant-term bound. |
| F1c-4 | Minor wording remains | The recurrence is multiplicative in the digit position and the height-parameter dependence is identified. Qualify “never linear” in §4 and C15 as a limit of the guarantee obtained from these estimates. The calculations give no upper bound on the true number of switches. The benchmark and registry diffs are empty from the package base. [Waldschmidt, Conjecture 4.15 and following remark](https://arxiv.org/pdf/math/0312440v2) |
| Checker coverage | REVISE | P2/P3 are labelled sampled algebra. B4 tests configured spacing and tail bounds through $j=39$. B5 applies $a\ge2^{40}$ and counts partial quotients after $a_0$ on the proxy. C0 is exact. C4’s downward margin gives a conservative starting integer, and the recurrence logarithms and footer are labelled appropriately. C8’s claimed internal enclosure fails. C12’s rational enumeration and C13’s clamp are separate finite checks. |

## Cube upper bound

The cube truncation $S$ has reduced denominator $b^{3n}$, with $0<y-S<24b^{-s}$. The Padé landmark is a noncube since $(w+2)(w-1)^2$ lies strictly between consecutive cubes. Under $s-n\ge2$ the gcd divides 6. The weaker bound $b^{s+3n}/12\le D\le2b^{s+3n}$ suffices, with $b^{-3s}<\lvert y-r'\rvert<3b^{-3s}$ by the Padé error and the tail at $v\ge3s+6$. Irrationality follows by comparing the positive error at $S$ with the spacing from any fixed rational.

- **Range I.** At $b^{3n/2}\le q\le V=b^{s-3n}/48$, distinctness from $S$ and the size of its error give $1/(2qb^{3n})\ge1/(2q^3)$.
- **Range II.** The endpoint order follows from (I) and (III). In particular $2D^2\lvert y-r'\rvert<24b^{6n-s}<1$, so the reduced landmark is a convergent. For a convergent with $V<q<D$, its successor has denominator at most $D$. This gives error $>1/(2qD^*)>q^{-3}$, using $q^2>V^2\ge2D^*$ by (II). For a nonconvergent, Legendre gives error at least $1/(2q^2)$.
- **Range III.** The landmark’s error forces the successor denominator above $b^{3s}/(3D)-D\ge b^{2s-3n}/12>b^{3s/2}$. The only convergent in this range is the landmark, whose error is $>b^{-3s}>D^{-3}$ by $b^{9n}>12^3$. The half-open endpoint passes to Range I at the next index.

For $n_j=cj!$, the three integer left sides are $(2j-7)n_j,(j-8)n_j,(j-5)n_j$. At $j=9$ these dominate the worst right sides $12,14,18$ at base 2 and grow thereafter. Also $s-n=jn_j$ and $v-3s=(j-1)s$, giving the required extra conditions throughout. General superexponential spacing gives the same conditions eventually. The tiled windows prove the upper exponent 3, and the noncube landmarks give the lower exponent 3 along unbounded denominators.

## Transition transfer and remaining numerical issues

The run lemma bounds the next switch position $n+L$. It therefore also gives the run-length inequalities used in the repaired, conservative maps $F(n)=n+Cn\ln(n\ln2)$ and $F(n)=n+C_{22}\lambda(n)\ln\lambda(n)/\ln2$. The maps are increasing on their stated domains. For BC-15, $3.67\cdot 2^n<16$ at $n=1,2$ and is greater than 16 at $n=3$ and above. For Gamma, at a binary switch the run approximant has odd numerator over $2^t$. In base 10 it can cancel, but B′ and the run lemma imply $(1+c)\ln H+c\ln 2>t\ln 10$. This forces the height threshold after the stated delay, and the bound $q\le9\cdot10^t$ yields the stated affine recurrence.

The comparison $\ln T_k\le B(k+1)\ln(k+2)$ is valid. The displayed choice $k+1=\lfloor R\rfloor$, with $R=\ln N/(2B\ln\ln N)$, yields $k=\lfloor R\rfloor-1\ge R-2$, whereas the text and C10 claim $R-1$. The stronger bound follows with $k=\lfloor R\rfloor$ for large $N$, since $k+1\le 2R$ and $\ln(k+2)\le\ln\ln N$. Thus the requested $\Omega(\log N/\log\log N)$ conclusion and the printed explicit bound survive with the corrected choice of $k$.

**C8 enclosure failure.** The `epi * Decimal(10) ** 80` multiplication happens at precision 80, although the product has 82 digits before the decimal point. The resulting integer `num` ends in `5300`. An independent rational check using 72 alternating terms for each arctangent in Machin’s formula, followed by an exponential Taylor sum through degree 110 with a geometric remainder bound, places $10^{80}e^\pi$ strictly in `(num - 22, num - 21)`. C8 tests `(num - 1, num + 2)` after scaling, which misses the constant. The 20-place endpoints **printed** by C8 do enclose the constant. I checked both printed endpoints by the Euclidean algorithm and obtained the reported seven quotients. They also imply the $0.14$ gap for denominators 1 and 2. Certify those endpoints directly or construct and test a valid finer enclosure. The published continued fraction independently corroborates the prefix. [Waldschmidt, p. 456](https://doi.org/10.1017/S1446788700021431)

## Hail replay receipt

Streamed `git archive 1c20736f44262d23d42d63776c15e12a62929ee8 notes/phase82/Bases` over `ssh -o BatchMode=yes hail` into `/tmp/p82-f1-recheck.R2pRFm`. Hail reported Linux `7.0.0-43-generic` and Python `3.14.4`. The cleanup trap removed the private directory and verified its absence. No WSL was used and `~/wave3b-timing` was untouched.

| Check | Result |
|---|---|
| `python3 -I -B check_bases82.py` | Exit 0, 6.128 s |
| `python3 -I -B -O check_bases82.py` | Exit 0, 6.206 s |
| `cmp` between outputs and against the pinned fixture | All three comparisons identical. Each file has 23,978 bytes, 112 LF bytes and zero CR bytes. |
| Fixture and both outputs, SHA-256 | `a4912789d701efd1120f247688ba2d99aa661bf7b4be7fc7dad2311aca1feb34` |
| Checker, SHA-256 | `1eafe5f5e2406d8a8ce5695b912c88eaeb7d451b3bef225320ef6ea6cf2d586b` |
| Inputs, SHA-256 | `d7651158b5798f96dc4a6470e5cda40e178ad24f9dff621673fb767fff709e21` |
| AST and footer | Zero `Assert` nodes. `=== done: 7930 require checks passed (exact and display-level; zero assertion statements) ===` |
