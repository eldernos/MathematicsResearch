# Blind A0: shortest plain programs that output a failing base

**Base commit:** `05d256be909cf3089cf84c827a5b905072cbd24a`

This note is a blind, problem-only reconstruction. The repository sources used are the Phase 95 first-failure record, especially `notes/phase95/Index/README.md`, `notes/phase95/Order/README.md`, `notes/phase95/Order/Effective/README.md` and `notes/phase95/Fluctuations/README.md`, together with the Phase 94 Fourier notes `notes/phase94/Fourier/Lower/README.md` and `notes/phase94/Fourier/Upper/README.md` and the first-location note `notes/phase94/FirstFailure/README.md`. No later dispatch, candidate proof or current review was consulted. Cross-model review is not independent human peer review.

**Evidence label:** `Paper proof`. Nothing here is formalized, kernel-verified or independently human peer-reviewed.

All logarithms written \(\log\) are natural. Binary logarithms are written \(\log_2\). Identify the circle with \([0,1)\). Write \(e(t)=\exp(2\pi i t)\).

---

## 0. Verdict

Fix a circle point \(x\), a length \(N\ge 1\) and a discrepancy test. A **successful program** is a finite binary string which, given only \(N\) as auxiliary input, halts and outputs some integer base \(b\ge 2\) at which \(x\) fails that test. Write \(\kappa_x(N)\) for the least length of a successful plain program, and \(+\infty\) if no base fails.

**First order.** Let \(\mu\) be Lebesgue measure, or any Borel probability on the circle whose Fourier tail \(T(H)=\sup_{|h|\ge H}|\widehat\mu(h)|\) satisfies
\[
\forall A>0\ \exists H_A\ge 1\ \forall H\ge H_A,\qquad T(H)\le\exp\bigl(-A\sqrt{\log H}\bigr).
\]
Fix a real tolerance \(0<\varepsilon<1\). For each of the four discrepancy tests — instantaneous star, instantaneous extreme, persistent star, persistent extreme — there is a Borel set of full \(\mu\)-measure on which a failing base exists for all large \(N\) and
\[
\lim_{N\to\infty}\frac{\kappa_x(N)}{N}=\frac{I(\varepsilon)}{\log 2},
\]
where \(I(\varepsilon)=\inf_{0<p<1-\varepsilon}D(p+\varepsilon\Vert p)\) is the Bernoulli entropy rate of the Phase 94–95 record. The same conclusion holds for the positive-excess test on a fixed half-open interval of length \(p\) with \(0<p<1-\varepsilon\), with \(I(\varepsilon)\) replaced by \(\Phi(p)=D(p+\varepsilon\Vert p)\). One fixed decay constant \(c>0\) in \(T(H)\le\exp(-c\sqrt{\log H})\) is not used: the Phase 94 record needs every constant \(A\), and a single constant yields only a positive lower rate.

**Individual computable points.** If \(x\) is rational, or if \(x\) is a computable irrational, then for every rational tolerance and each of the four discrepancy tests one has \(\kappa_x(N)=O(1)\) at every length where a failing base exists, and a failing base exists for all large \(N\). The same \(O(1)\) bound holds for the fixed positive test whenever a failing base exists and the comparison is decidable. This uses a constant program with a name of \(x\) built in. It is compatible with a large numerical first failure: for a computable irrational whose natural rates equal \(I(\varepsilon)\), the first failing base still satisfies \(\log F/N\to I(\varepsilon)\), but that integer is computed from \(N\) by a fixed search.

**Fluctuation scale, Lebesgue only.** Write \(h_N=e^{NL}N^{-\alpha}\) with the Phase 94–95 parameters
\[
\begin{array}{c|c|c}
\text{test} & L & \alpha\\
\hline
\text{fixed positive on an interval of length }p & \Phi(p) & -1/2\\
\text{star} & I(\varepsilon) & 0\\
\text{extreme} & I(\varepsilon) & 1
\end{array}
\]
and the same centres for the persistent versions. On one Lebesgue set of full measure, for each fixed test and each fixed tolerance,
\[
\kappa_x(N)=\log_2 h_N+O_{\mathrm{Pr}}(1)=\frac{\log F_x(N)}{\log 2}+O_{\mathrm{Pr}}(1),
\]
where \(F_x(N)\) is the numerically least failing base. Equivalently, \(\kappa_x(N)\) is tight about \((NL-\alpha\log N)/\log 2\). The lower and upper tails at distance \(\log_2 t\) are \(O(1/t)\) for \(1\le t\le N^C\). For every fixed \(\zeta>0\), eventually
\[
\bigl|\kappa_x(N)-\log_2 h_N\bigr|\le\frac{(1+\zeta)\log N}{\log 2}+O(1)
\]
almost surely. These refinements use exact annihilation of nonzero frequencies and are not transferred here to the Fourier-tail hypotheses. Phase 95 Package E records the same limitation for the underlying windows.

**Finite sets.** The lower bound uses only finite sets of bases that are predetermined from \(N\) and the universal machine. Those sets may be noncomputable, because membership is a halting question, but their cardinalities are at most \(2^{k+1}\) for plain programs of length at most \(k\). A finite set chosen after seeing \(x\), such as the singleton \(\{F_x(N)\}\), may fail at size one and cannot enter the counting argument. Adaptive search orders from Phase 95 Package A likewise destroy the metric rate.

The shortest successful program need not output \(F_x(N)\). For a typical \(x\) every failing base is at least \(F_x(N)\), and \(F_x(N)\) itself is incompressible given \(N\) up to the fluctuation scale, so outputting any failing base costs the same leading length as printing \(F_x(N)\) in binary.

---

## 1. Machine, encoding, tests and quantifiers

### 1.1 Plain programs with auxiliary input \(N\)

Fix a universal plain machine \(U\). A **plain program** is an arbitrary finite binary string \(p\in\{0,1\}^*\). There is no prefix-free constraint. The empty string is allowed. The auxiliary input is the integer \(N\ge 1\), written in canonical binary. On input \((p,N)\) the machine either diverges or halts with a finite binary output.

The output encoding is ordinary binary for a positive integer. The computation is **successful for** \((x,N)\) and a chosen test when all of the following hold:

* \(U(p,N)\) halts;
* the output is the canonical binary representation of an integer \(b\ge 2\);
* that base fails the chosen test for this \(x\) at this \(N\).

Invalid outputs — non-canonical strings, integers less than \(2\), or any non-integer token — are unsuccessful. Divergence is unsuccessful. The program is not given \(x\), a name of \(x\), an oracle for \(x\), or the tolerance as a separate input. The tolerance and the test are fixed in the problem; a change of test or tolerance is a change of success predicate, absorbed into the \(O(1)\) slack of plain complexity only when the change is itself fixed.

Define
\[
\kappa_x(N)=\min\bigl\{|p|:U(p,N)\text{ is successful for }(x,N)\bigr\},
\]
with \(\min\varnothing=+\infty\). Equivalently, if \(\mathcal F_x(N)\) is the set of failing bases, then
\[
\kappa_x(N)=\min_{b\in\mathcal F_x(N)}C(b\mid N)+O(1),
\]
where \(C(\,\cdot\mid N)\) is plain Kolmogorov complexity relative to the same universal machine, and the minimum over the empty set is \(+\infty\). Changing the universal machine changes \(\kappa\) by a constant independent of \(x\) and \(N\).

**Prefix-free complexity.** If programs were required to form a prefix-free set, the counting bound below would become \(2^k\) rather than \(2^{k+1}-1\). All first-order statements would be unchanged. At the fluctuation scale the same \(O_{\mathrm{Pr}}(1)\) window would remain, because Kraft's inequality still bounds the number of outputs of complexity at most \(k\) by \(2^k\). This note treats plain programs, as requested.

**What is not charged.** Running time, working space, the bit length of the output, and the cost of verifying failure are outside \(\kappa\). A successful program of length \(k\) may output an integer with far more than \(k\) bits. Conversely, writing a large failing base in binary is always an admissible program, of length equal to that binary length plus a constant.

### 1.2 Samples, tests and first failures

At integer base \(b\ge 2\) the samples are \(y_i=\{b^i x\}\) for \(0\le i<N\), with terminating expansions at radix endpoints. In particular \(y_0=\{x\}\) is shared across bases. For a half-open interval \([u,v)\) write \(E_N([u,v))\) for the sample fraction minus \(v-u\). Extreme discrepancy \(D_N\) is the supremum of \(|E_N|\) over ordinary intervals. Star discrepancy \(D_N^\star\) restricts to initial intervals. Both are Borel. Equality to the tolerance **passes**. Failure is strict.

The four discrepancy tests, matching Phase 95 Packages A and B, are:

| Test | Failure at base \(b\) |
|---|---|
| Instantaneous extreme | \(D_N(x;b)>\varepsilon\) |
| Instantaneous star | \(D_N^\star(x;b)>\varepsilon\) |
| Persistent extreme | \(D_n(x;b)>\varepsilon\) for some integer \(n\ge N\) |
| Persistent star | \(D_n^\star(x;b)>\varepsilon\) for some integer \(n\ge N\) |

The fixed-interval tests of Phase 94 Package D and Phase 95 Package E take positive excess strictly above \(\varepsilon\) on a fixed half-open interval \(J=[u,v)\) of length \(p=v-u\), either at length \(N\) or at some length \(n\ge N\). If \(p+\varepsilon\ge 1\), positive failure is impossible. Phase 94 states the comparison model on \([0,p)\); Phase 95 allows rational endpoints. Under Lebesgue measure a translation of the interval does not change the independent-point law. Under a general Fourier-decay law the taper is placed on the given interval.

Write \(F_x(N)\) for the numerically least failing base of the chosen test, and \(+\infty\) if none fails. In natural order the first failing index \(J\) satisfies \(J=F-1\). Every failing base is at least \(F\). Instantaneous failure implies persistent failure at the same length, so a program that outputs an instantaneous failure also succeeds for the corresponding persistent test. Persistent extreme is the weakest discrepancy failure and instantaneous star the strongest, by inclusion.

The entropy quantities are
\[
D(q\Vert p)=q\log\frac{q}{p}+(1-q)\log\frac{1-q}{1-p},
\qquad
I(r)=\inf_{0<p<1-r}D(p+r\Vert p),
\qquad
\Phi(p)=D(p+\varepsilon\Vert p).
\]
The Phase 94 record gives \(I(r)\ge 2r^2>0\), finiteness, and continuity on \((0,1)\).

### 1.3 Quantifiers

* **Measure versus points.** Metric statements are almost sure for Lebesgue measure, and separately almost sure for each probability satisfying the universal square-root Fourier hypothesis. They are not statements about every point, and the exceptional null set may depend on the measure, the test and the fixed tolerance. Individual statements are made for each rational and each computable irrational, using a name of that point.
* **Fixed versus varying tolerances.** Every rate below is for one fixed tolerance in \((0,1)\). Phase 95 Package A records that there is no assertion at a varying tolerance. The same restriction is kept here. Rational squeezing is used only to pass from rational tolerances to a fixed real tolerance on one full-measure set.
* **Instantaneous versus persistent.** Both conventions are treated. First-order rates agree. Fluctuation centres agree, by Phase 94 Package D and Phase 95 Package E.
* **Extreme, star, fixed-interval.** Discrepancy tests share the rate \(I(\varepsilon)\). The fixed positive test has rate \(\Phi(p)\). Absolute fixed-interval failure is the cheaper of the two signs, by a union bound.
* **Onsets.** The length after which the asymptotic comparisons hold may depend on \(x\), the test, the tolerance and the rate slack. No computable onset is claimed for a typical point.
* **Simultaneity.** Countable intersections give one full-measure set for all four discrepancy tests, both time conventions, and all rational tolerances. Uncountably many adaptive choices of output cannot share one onset.

At \(N=1\) the star statistic equals \(\max(\{x\},1-\{x\})\) in every base. If this is at most \(\varepsilon\), then \(\kappa_x(1)=+\infty\) for the star tests. All asymptotic statements are for large \(N\).

---

## 2. Counting outputs, including non-halting programs

For each integer \(k\ge 0\) and each \(N\ge 1\) let \(\mathcal S_k(N)\) be the set of integers \(b\ge 2\) for which some plain program of length at most \(k\) halts on auxiliary input \(N\) and outputs \(b\). This set is finite and depends only on \(k\), \(N\) and \(U\). It does not depend on \(x\).

The number of plain programs of length at most \(k\) is \(2^{k+1}-1\). Therefore
\[
\bigl|\mathcal S_k(N)\bigr|\le 2^{k+1}-1\le 2^{k+1}.
\]
Programs that diverge contribute nothing. Programs that halt with an invalid output contribute nothing. Distinct programs may output the same base. None of these reductions is needed for the cardinality bound, but each can only shrink \(\mathcal S_k(N)\).

**Halting and counting.** Membership of a given integer in \(\mathcal S_k(N)\) is not decidable: it is a finite halting problem. The metric arguments below never decide membership. They use only that \(\mathcal S_k(N)\) is a predetermined finite set of bases, of cardinality at most \(2^{k+1}\). The Phase 95 finite-set theorem applies to any such predetermined set. Computability of the set is not a hypothesis of that theorem.

If a program of length \(k\) succeeds for \(x\) at length \(N\), its output lies in \(\mathcal S_k(N)\cap\mathcal F_x(N)\). Consequently
\[
\kappa_x(N)>k\qquad\text{whenever every base in }\mathcal S_k(N)\text{ passes}.
\]
This is the only lower-bound mechanism used for typical points. It remains valid if some short programs output enormous bases: the counting bound does not care how large the outputs are.

**Upper bound from the first failure.** If \(F_x(N)<\infty\), the program that prints the binary digits of \(F_x(N)\) succeeds, because \(F_x(N)\) itself fails. Hence
\[
\kappa_x(N)\le\bigl\lfloor\log_2 F_x(N)\bigr\rfloor+O(1).
\]
Any other failing base gives a similar upper bound. The least such bound is at most the bound from \(F_x(N)\), and may be smaller if some later failing base is more compressible. The typical-point theorems show that no later failing base is more compressible by more than the fluctuation scale.

---

## 3. First-order laws for typical points

### 3.1 Inputs from the Phase 95 record

The following statements are used as already proved paper theorems.

**Natural-order first failure.** Under Lebesgue measure, and separately under each probability with the universal square-root Fourier tail, for every fixed \(0<\varepsilon<1\) and each of the four discrepancy tests,
\[
\frac{\log F_x(N)}{N}\to I(\varepsilon)
\]
almost surely. This is Phase 95 Package A, Theorem A1, in natural order, where \(J=F-1\). Equivalently it is the contiguous range law of Phase 94, with \(F=R+1\).

**Predetermined finite sets.** Under the same measure hypotheses, fix \(0<\lambda_-<I(\varepsilon)<\lambda_+\). At each length \(N\), prescribe a family of \(R_N\ge 1\) finite sets of distinct bases with \(\log R_N=o(N)\). Almost surely, eventually:

* every set in the family of size at most \(\lceil e^{\lambda_- N}\rceil\) passes persistent extreme, hence passes all four discrepancy tests, both instantaneously and persistently;
* every set in the family of size at least \(\lceil e^{\lambda_+ N}\rceil\) contains an instantaneous star failure, hence contains a failure of each of the four discrepancy tests.

This is Phase 95 Package A, §6. The sets need not be nested and need not be intervals of integers. They must be prescribed before sampling. A family of size one at each length is allowed.

**Fixed positive test, Lebesgue first location.** Under Lebesgue measure, for fixed \(0<p<1-\varepsilon\),
\[
\frac{\log F_x^{(p)}(N)}{N}\to\Phi(p)
\]
almost surely, both instantaneously and persistently. This is Phase 94 Package D, Theorem 3, with \(\theta=1\).

### 3.2 Lower bound for discrepancy tests

Fix \(0<\lambda<I(\varepsilon)\). Set
\[
k_N=\bigl\lfloor\lambda N/\log 2\bigr\rfloor.
\]
Then \(\lvert\mathcal S_{k_N}(N)\rvert\le 2^{k_N+1}\le 2\,e^{\lambda N}\). For large \(N\) this size is at most \(\lceil e^{\lambda' N}\rceil\) for any \(\lambda<\lambda'<I(\varepsilon)\). Apply the finite-set theorem to the one-element family \(\{\mathcal S_{k_N}(N)\}\). Almost surely, for every large \(N\), every base in \(\mathcal S_{k_N}(N)\) passes persistent extreme. Therefore no program of length at most \(k_N\) succeeds, so
\[
\kappa_x(N)>\frac{\lambda N}{\log 2}-O(1).
\]
Letting \(\lambda\) increase to \(I(\varepsilon)\) along rationals, and intersecting the corresponding full-measure sets, gives
\[
\liminf_{N\to\infty}\frac{\kappa_x(N)}{N}\ge\frac{I(\varepsilon)}{\log 2}
\]
almost surely, for each of the four discrepancy tests.

The same argument works with persistent tests directly: persistent extreme passage of \(\mathcal S_{k_N}(N)\) means that no member fails at any length \(n\ge N\).

### 3.3 Upper bound for discrepancy tests

On the full-measure set of §3.1, \(F_x(N)<\infty\) for large \(N\) and \(\log F_x(N)/N\to I(\varepsilon)\). The printing program of §2 therefore gives
\[
\kappa_x(N)\le\frac{\log F_x(N)}{\log 2}+O(1)=\frac{I(\varepsilon)+o(1)}{\log 2}\,N.
\]
Combining with the lower bound,
\[
\lim_{N\to\infty}\frac{\kappa_x(N)}{N}=\frac{I(\varepsilon)}{\log 2}
\]
almost surely. The same printing argument yields the matching upper bound from the finite-set theorem alone: the initial segment \(\{2,\ldots,\lceil e^{\lambda_+ N}\rceil\}\) has size greater than \(e^{\lambda_+ N}\) for \(\lambda_+>I(\varepsilon)\), hence contains a star failure, so \(F_x(N)\le\lceil e^{\lambda_+ N}\rceil\).

### 3.4 Fixed positive test

**Lebesgue measure.** The first-location law \(\log F^{(p)}/N\to\Phi(p)\) supplies the upper bound by printing \(F^{(p)}\). For the lower bound, extreme passage implies fixed-interval passage, because \(D_N>\lvert E_N(J)\rvert\). More sharply, the fixed-test rate is \(\Phi(p)\ge I(\varepsilon)\), so the discrepancy small-set theorem is not numerically sufficient when \(\Phi(p)>I(\varepsilon)\). The needed small-set passage is the fixed-test form of Package A, §2: for \(\lambda<\Phi(p)\), the block majorant on the single arc \(J\), the finitely many small bases, and the union over larger members of a predetermined set of size \(e^{\lambda N}\) are all summable under Lebesgue measure. Thus \(\mathcal S_{k_N}(N)\) with \(k_N=\lfloor\lambda N/\log 2\rfloor\) eventually contains no fixed-test failure, and
\[
\lim_{N\to\infty}\frac{\kappa_x(N)}{N}=\frac{\Phi(p)}{\log 2}
\]
almost surely.

**Universal square-root Fourier decay.** The same first-order conclusion holds under the universal square-root hypothesis, by transferring the Phase 94 lower and upper estimates from discrepancy to a single arc.

*Lower bound.* Fix \(\lambda<\Phi(p)\). Choose \(d<\varepsilon\) with \(D(p+d\Vert p)>\lambda\), then \(\rho\) strictly between \(\lambda\) and \(D(p+d\Vert p)\), and \(\delta>0\) small enough that \((1-\delta)\rho>\lambda\). Discard the first \(s=\lfloor\delta N\rfloor\) samples. A positive trigonometric majorant of \(\exp\bigl(t(\mathbf 1_J-p-d)\bigr)\) with mean less than \(e^{-\rho}\) exists by the Fejér construction of Phase 94 Fourier lower, Lemma 3, applied to the single arc \(J\) rather than to a grid of arcs. For bases larger than the degree, the retained block estimate is \(e^{-\rho(N-s)}+C^{N-s}T(b^s)\). Small bases pass eventually because Fourier lower, Lemma 1, gives \(D_n(\,\cdot\,;b)\to 0\) at each fixed base, hence vanishing excess on \(J\). For a predetermined set of size at most \(e^{\lambda N}\), split into bases at most \(e^{\lambda N}\) and larger members. The natural-order block argument of Fourier lower, Theorem 2, covers the first class after replacing the grid union by the single arc. Larger members are at most \(e^{\lambda N}\) in number, and the whole-block estimate is summable because \(\log(M_N^s)\) grows quadratically. Persistence follows by applying the same estimates at every later length, as in Package A. Therefore every base in \(\mathcal S_{k_N}(N)\) eventually passes the persistent fixed test, and the program-length lower bound follows.

*Upper bound.* Fix \(\lambda>\Phi(p)\). Rebuild the Phase 94 Fourier upper test on the interval \(J\), with entropy budget strictly between \(\Phi(p)\) and \(\lambda\). Passage of the fixed positive test means that the count in \(J\) is at most \(N(p+\varepsilon)\). The leakage estimate of Fourier upper, §2, then gives auxiliary weight at most \(e^{-2\lambda N}\). The constant term is at least \(e^{-\lambda' N}\) for some \(\lambda'<\lambda\). Near pairs among bases at least \(H=\lfloor e^{\lambda N}/2\rfloor\) are counted by Package A, §4, which needs only a lower bound on the bases. The universal square-root hypothesis supplies a large enough constant \(A\) after the test is fixed. The variance argument produces a strict fixed-test failure among bases at most \(e^{\lambda N}\). Hence \(F^{(p)}\le e^{\lambda N}\) eventually almost surely, and printing \(F^{(p)}\) gives the matching upper bound.

A single decay constant does not support this squeeze as \(\lambda\) approaches \(\Phi(p)\) or \(I(\varepsilon)\), for the reason recorded in Fourier lower, Corollary 2.1 and the paragraph following it.

### 3.5 Incompressibility of the first failing base

On the typical set, every failing base \(b\) satisfies \(b\ge F_x(N)\), and \(\kappa_x(N)>(\lambda N)/\log 2\) for every \(\lambda\) below the rate. In particular
\[
C\bigl(F_x(N)\mid N\bigr)\ge\kappa_x(N)-O(1)=\frac{I(\varepsilon)+o(1)}{\log 2}\,N,
\]
while the printing upper bound gives the matching inequality with \(I(\varepsilon)\) from above. Thus \(F_x(N)\) is incompressible given \(N\) at first order. The same holds with \(\Phi(p)\) for the fixed test.

---

## 4. Individual rationals and computable irrationals

The metric lower bound does not apply to a named computable point: the exceptional null set of §3 may contain every computable real. Phase 95 Package B records that the intersection of the natural-order laws over all computable permutations contains no computable point.

### 4.1 Rationals, discrepancy tests

Let \(x=a/q\) in lowest terms, with \(q\ge 1\). The constant program that ignores \(N\) and outputs \(2q\) succeeds for every discrepancy test at every \(N\ge 1\) with \(\varepsilon<1-1/N\). Indeed a base divisible by \(q\) sends every positive-time sample to \(0\), so the initial interval \([0,v)\) with \(v\downarrow 0\) gives \(D_N^\star\ge 1-1/N\), hence also \(D_N\ge 1-1/N\). Persistent failure follows from instantaneous failure. Therefore \(\kappa_x(N)=O(1)\).

If \(1-1/N\le\varepsilon\), a star or extreme failure may be absent. Then \(\kappa_x(N)=+\infty\). For each fixed \(\varepsilon<1\) this exception occupies only finitely many lengths.

### 4.2 Computable irrationals, discrepancy tests

Fix a computable irrational \(x\) and a rational tolerance \(\varepsilon=a/c\in(0,1)\). Phase 95 Package B2 computes the least instantaneous star failure \(f_N\), allowing the value \(+\infty\). For \(N>1/(1-\varepsilon)\) one has \(f_N<\infty\), by the comparison
\[
U_N=\max\bigl(1-1/N,\{x\},1-\{x\}\bigr)
\]
and the open-box search of Package B1. The samples are irrational, so enclosure refinement decides every strict comparison with \(\varepsilon\). The search over bases \(2,3,\ldots\) therefore terminates.

The program that stores a name of \(x\) and the rational \(\varepsilon\), reads \(N\), and returns \(f_N\) is a single plain program of length \(O(1)\). Its output fails instantaneous star, hence fails all four discrepancy tests at that length if one uses an instantaneous star failure. For a persistent query the same instantaneous failure is enough. Consequently, for every computable irrational, every rational tolerance and each of the four tests,
\[
\kappa_x(N)=O(1)\qquad\text{for all }N>1/(1-\varepsilon).
\]
The implied constant depends on the name of \(x\) and on \(\varepsilon\), not on \(N\).

This does not contradict a large first failure. Package B2 assumes, as a separate hypothesis, that the natural rates equal \(I(\varepsilon)\). Under that hypothesis \(\log F/N\to I(\varepsilon)\), so the output of the constant program has bit length \((I(\varepsilon)+o(1))N/\log 2\). Program length and output length separate: the bits of \(F\) are computed from \(N\), not stored.

If the tolerance is irrational, comparison of an irrational discrepancy value with the tolerance need not terminate. The \(O(1)\) claim is therefore made for rational tolerances. For a fixed real tolerance one may search at a nearby smaller rational tolerance; a failure at the smaller tolerance is a failure at the larger one. That produces some failing base, still with an \(O(1)\) program, at lengths where the smaller-tolerance search succeeds.

### 4.3 Fixed positive test on computable points

If \(p+\varepsilon\ge 1\), no base fails and \(\kappa=+\infty\).

If \(1-p>\varepsilon\) and \(x\) is irrational, Package B1 supplies infinitely many bases whose positive-time samples lie in a compact subinterval of \(J\). For large \(N\) the positive excess exceeds \(\varepsilon\). For computable irrational \(x\) and rational endpoints and tolerance, membership of each sample in \(J\) is decidable by refinement, and the count comparison is decidable. Scanning bases from \(2\) upward therefore yields an \(O(1)\) program at all large \(N\).

If \(p+\varepsilon<1\) but \(1-p\le\varepsilon\), concentration in \(J\) need not force failure. For a named computable \(x\) this note does not prove that a failing base exists at every large \(N\). At every length where a failure exists, the same decidable scan is an \(O(1)\) program, and \(\kappa_x(N)=O(1)\). At lengths with no failure, \(\kappa_x(N)=+\infty\).

For rational \(x=a/q\), the orbit at each base is eventually periodic with rational samples, so the fixed-test comparison is decidable by exact arithmetic. The scan is again an \(O(1)\) program whenever a failure exists. The denominator-multiple base used for discrepancy need not fail a positive test on an interval that excludes \(0\).

### 4.4 Oracle access

If programs were given \(x\) as an oracle, a constant-length search would compute a failing base for every \(x\) at which the test is decidable relative to that oracle. The metric lower bound of §3 would then fail for every point. The problem asks for programs with \(N\) as auxiliary input, so the oracle model is excluded. Typical noncomputable points have large \(\kappa\) precisely because the program cannot consult \(x\).

---

## 5. Fluctuation scale under Lebesgue measure

Throughout this section the measure is Lebesgue, the tolerance is fixed, and the test is one of the six tests of Package E: instantaneous or persistent, and fixed positive, star or extreme. Write \(L\) and \(\alpha\) as in the table of §0, and \(h_N=e^{NL}N^{-\alpha}\). Phase 94 Package D, Theorem 3, and Phase 95 Package E give
\[
\log F_x(N)=\log h_N+O_{\mathrm{Pr}}(1),
\]
together with the tail bounds recalled below. The independent-model failure probability \(a_N\) satisfies \(a_N\asymp h_N^{-1}\).

### 5.1 Per-base and small-base inputs

The following Lebesgue estimates are those of Phase 94 Package D, §7, and Phase 95 Package E, §1.

* There exists \(\gamma\in(0,L)\) such that the probability of any failure, instantaneous or persistent, at some base \(2\le b\le e^{\gamma N}\) is \(e^{-\Omega(N)}\).
* For every base \(b>e^{\gamma N}\), the persistent failure probability is \(O(a_N)\), and the instantaneous probability is of the same order.
* For \(1\le t\le N^C\),
  \[
  \Pr\bigl(F_x(N)>t h_N\bigr)=O\bigl(t^{-1}+N^{-5}\bigr),
  \]
  \[
  \Pr\bigl(F_x(N)<h_N/t\bigr)=O\bigl(t^{-1}\bigr)+e^{-\Omega(N)}.
  \]

The second tail uses a union bound over the bases through \(h_N/t\), after discarding the exponentially cheap range \(b\le e^{\gamma N}\).

### 5.2 Tightness of \(\kappa_x(N)\)

**Upper tail.** If \(\kappa_x(N)>\log_2(t h_N)+C_U\), then the printing program for \(F_x(N)\) is longer than that threshold, so \(F_x(N)>t h_N\) after adjusting \(C_U\). Therefore
\[
\Pr\bigl(\kappa_x(N)>\log_2 h_N+\log_2 t+C_U\bigr)=O\bigl(t^{-1}+N^{-5}\bigr).
\]

**Lower tail.** Suppose \(\kappa_x(N)\le\log_2(h_N/t)-C_U'\). Then the successful output \(b\) satisfies \(C(b\mid N)\le\log_2(h_N/t)-C_U''\), hence \(b\in\mathcal S_k(N)\) for some \(k\le\log_2(h_N/t)-C_U''\). That predetermined set has cardinality
\[
\bigl|\mathcal S_k(N)\bigr|\le 2^{k+1}\le C\,h_N/t.
\]
Split its members at \(e^{\gamma N}\). The probability that any member at most \(e^{\gamma N}\) fails is at most the probability that any base in that initial range fails, which is \(e^{-\Omega(N)}\). Each larger member fails with probability \(O(a_N)\). The union bound therefore gives
\[
\Pr\bigl(\mathcal S_k(N)\text{ contains a failure}\bigr)
\le e^{-\Omega(N)}+O\bigl((h_N/t)\,a_N\bigr)
=O(t^{-1})+e^{-\Omega(N)}.
\]
Hence
\[
\Pr\bigl(\kappa_x(N)<\log_2 h_N-\log_2 t-C_U'\bigr)=O(t^{-1})+e^{-\Omega(N)}.
\]
Sending \(t\to\infty\) after \(N\to\infty\) proves tightness:
\[
\kappa_x(N)=\log_2 h_N+O_{\mathrm{Pr}}(1).
\]
Since \(\log F_x(N)=\log h_N+O_{\mathrm{Pr}}(1)\) as well,
\[
\kappa_x(N)=\frac{\log F_x(N)}{\log 2}+O_{\mathrm{Pr}}(1).
\]
In particular a typical first failing base cannot be replaced by a failing base whose conditional complexity is smaller by a divergent amount.

### 5.3 Almost sure windows

Fix \(\zeta>0\) and take \(t_N=N^{1+\zeta}\). The two tail probabilities are \(O(N^{-(1+\zeta)})\), hence summable. Borel–Cantelli yields, almost surely, eventually
\[
\bigl|\kappa_x(N)-\log_2 h_N\bigr|\le\frac{(1+\zeta)\log N}{\log 2}+O(1).
\]
The same window holds with \(\log_2 F_x(N)\) in place of \(\log_2 h_N\), by the almost sure window for \(F\) in Package D and Package E. Countably many fixed tests and rational tolerances may be intersected. There is no bounded almost sure error at every length: the windows of Package D likewise carry a logarithmic half-width.

### 5.4 Centres by test

Dividing the Package E centres by \(\log 2\) gives the program-length centres
\[
\begin{aligned}
\kappa^{\mathrm{fix}}&=\frac{N\Phi(p)+\tfrac12\log N}{\log 2}+O_{\mathrm{Pr}}(1),\\
\kappa^{\mathrm{star}}&=\frac{N I(\varepsilon)}{\log 2}+O_{\mathrm{Pr}}(1),\\
\kappa^{\mathrm{ext}}&=\frac{N I(\varepsilon)-\log N}{\log 2}+O_{\mathrm{Pr}}(1).
\end{aligned}
\]
Persistent centres are the same. Extreme discrepancy is cheaper than star at the logarithmic scale, matching \(D_N^\star\le D_N\).

### 5.5 Why the Fourier-tail laws stop at first order

Package E, §9, states that the deletion lemma, the joint-hit expansions and the arbitrary-order windows require exact Lebesgue annihilation of nonzero frequencies, and that no extension of those refinements to the Fourier-tail hypotheses is claimed. The per-base comparison \(O(a_N)\) used in the lower tail of §5.2 is part of that Lebesgue package. Under a general universal square-root law the first-order finite-set theorem remains available, so §3 still gives \(\kappa_x(N)/N\to I(\varepsilon)/\log 2\). This note does not claim the \(O_{\mathrm{Pr}}(1)\) window, the displayed tails, or the almost sure logarithmic window under that weaker hypothesis.

---

## 6. Audit of finite sets and dependence on the target

### 6.1 Sets that must be predetermined

The sets \(\mathcal S_k(N)\) are functions of \(k\), \(N\) and \(U\) alone. They are the correct finite sets for the lower bound on \(\kappa\). More generally, any lower bound that proceeds by showing that every short description passes must name, before seeing \(x\), a finite collection of candidate outputs large enough to include every short program. Phase 95 Package A, §6, requires exactly this: every collection under discussion is prescribed before sampling, except for the explicit adaptive control.

The first-order argument uses, at each \(N\), the single set \(\mathcal S_{k_N}(N)\). The fluctuation argument uses the same sets at cardinalities comparable to \(h_N/t\). In both cases the family size is \(R_N=1\), so \(\log R_N=o(N)\).

A countable union over lengths is already built into Package A: at length \(n\), the proof forms the union of all qualifying small sets prescribed at any \(N\le n\). Non-halting programs do not enlarge those unions beyond the program-counting bound.

### 6.2 Sets that may depend on the target

The following finite sets may depend on \(x\), and then the metric passage theorems do not apply.

* The singleton \(\{F_x(N)\}\) fails by definition whenever \(F_x(N)<\infty\). Its size is one, far below \(e^{\lambda N}\).
* Any set containing one failing base fails as a set, even if the base was selected by an \(x\)-dependent rule.
* Phase 95 Package A, §6, builds from \(x\) a permutation in which instantaneous star failure occurs within \(2N\) trials at tolerance \(1/2\). The corresponding prefixes are finite sets depending on \(x\), and they fail early.
* A decision rule that looks at \(x\) and then selects one set from a predetermined menu of size \(R_N\) with \(\log R_N=o(N)\) is still covered by the metric theorem, because every set on the menu is controlled. The dependence on \(x\) is then only a choice among predetermined alternatives. A rule whose menu of possible output sets has size \(e^{\Omega(N)}\) is not covered.

Thus: finite sets used to prove that short programs fail must be independent of \(x\). Finite sets used only as upper-bound witnesses — for example \(\{F_x(N)\}\) itself — may depend on \(x\), because the upper bound exhibits one successful output and does not need that output to be typical.

### 6.3 Undecidability of halting

Three layers should be kept separate.

1. **Cardinality.** The inequality \(\lvert\mathcal S_k(N)\rvert\le 2^{k+1}\) is proved by counting programs, including those that never halt. It is effective and does not require deciding the halting problem.
2. **Definition of the set.** Whether a given program of length at most \(k\) contributes an element of \(\mathcal S_k(N)\) is undecidable in general. The set is nevertheless a well-defined finite subset of the integers, fixed once \(U\), \(k\) and \(N\) are fixed.
3. **Metric application.** The finite-set passage theorem is a statement about a predetermined finite set of bases and a random \(x\). It does not ask for an algorithm that lists the set. The exceptional null set may depend on the set. Since there are countably many pairs \((k,N)\), one full-measure set works for every \(\mathcal S_k(N)\) simultaneously.

If one refused to use noncomputable finite sets, the same counting bound could be applied to the larger predetermined set of all integers that are outputs of some length-\(\le k\) string under a time bound \(T\), and then \(T\) could be sent to infinity. That detour is unnecessary for the almost-sure theorem, which is classical rather than effective.

Halting undecidability does interact with **individual** upper bounds. For a typical noncomputable \(x\), the successful program of length \(\kappa_x(N)\) exists as a finite string, but this note supplies no algorithm that finds it. For computable \(x\), §4 replaces that existential string by an explicit constant program.

### 6.4 Adaptive lists versus short programs

Phase 95 Package B1 produces, for each computable irrational, a computable order with first-failure index \(O(\log N)\). That statement is about trial rank along an \(x\)-dependent list. It does not make \(\kappa_x(N)\) large or small by itself. The \(O(1)\) bound of §4 comes from searching numerical bases in increasing order, not from the B1 permutation. For a typical \(x\), even an \(x\)-dependent list can place a failing base at rank one, but a plain program with input \(N\) still cannot name that base unless the name is short. Rank and description length are different charges.

---

## 7. Strongest objection and remaining dependencies

**Strongest objection.** The fluctuation lower tail treats \(\mathcal S_k(N)\) as an arbitrary predetermined set of size \(O(h_N/t)\) and bounds its failure probability by a union of per-base estimates. Those per-base estimates are uniform for every large base, including bases far above \(h_N\), which is necessary because a short program may output a huge integer. The possible gap is at the interface between three regimes:

* bases \(b\le e^{\gamma N}\), handled by the total small-base probability, not by a sparse union of coarse \(O(e^{-cN})\) bounds;
* bases of size comparable to \(h_N\), where Package D and Package E give \(O(a_N)\);
* bases with \(\log b\gg N\), where digit-cell covering errors \(2/b\) become smaller, but the recorded write-up of the \(O(a_N)\) bound is organised around exponential shells with \(\log H\asymp N\).

If the uniform \(O(a_N)\) bound failed for some sparse sequence of enormous bases, a short program could output such a base and the lower tail would break. The first-order theorem would survive, because Package A, §2 and §6, already sums failure probabilities over predetermined sets with no upper bound on the listed bases. The objection is therefore specific to the fluctuation-scale lower tail, not to the leading rate.

A second, weaker objection is the noncomputability of \(\mathcal S_k(N)\). As §6.3 records, this affects algorithms, not the classical cardinality argument.

**Remaining dependencies.**

* Phase 95 Package A, A1 and the finite-set theorem of §6, including the oriented near-pair count.
* Phase 94 Fourier lower and upper theorems, for the universal square-root hypothesis and for the fixed-interval transfer in §3.4.
* Phase 94 Package D and Phase 95 Package E, for Lebesgue first-location windows, per-base bounds and small-base tails.
* Phase 95 Package B1–B2, for decidable search on computable irrationals and for the rational denominator-multiple base.
* The elementary program-counting bound for plain machines, and invariance of plain complexity up to \(O(1)\).

No statement here changes a normality benchmark, identifies a named constant, or supplies a computable onset for a typical point. Finite certificates in the cited notes check only finite identities and bounded searches; they are not evidence for the asymptotic claims of this reconstruction.

---

## 8. Scope

The reconstruction gives first-order program-length laws for typical points under Lebesgue measure and under universal square-root Fourier decay, an \(O(1)\) law for individual computable points, and Lebesgue fluctuation-scale tightness with matching tails. Prefix-free variants, varying tolerances, Fourier-tail fluctuations, and a decision procedure for \(\kappa_x(N)\) at typical \(x\) are outside the proved statements.

**Evidence label:** `Paper proof`. Not formalized. Not independently reviewed. Cross-model review is not independent human peer review.
