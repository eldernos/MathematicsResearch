# D0 blind reconstruction: prefix information for discrepancy failure

**Independent blind analysis. Paper proof / analysis only.** This note is not Lean-verified, not cross-model reviewed, and not human peer-reviewed. Cross-model review, if later attached, would still not be independent human peer review.

Base receipt: `3b7889feed0bd25e56f1c399d6e5b43615994bb8`. The reconstruction uses only the Phase 96 and earlier repository record named in the allowed list, together with primary probability and metric number theory. No later dispatch, candidate note, or current review was used.

## 1. Problem, sources, and verdict

A Lebesgue point \(x\in[0,1)\) is drawn. At each horizon \(N\) the player is shown the first \(m(N)\) binary digits of \(x\) and must name one integer base \(b\ge 2\). The play succeeds at \(N\) when that base fails a discrepancy test at tolerance \(\varepsilon\). There is no computation-time bound. The question is the prefix length needed for eventual success and for infinitely many successes.

Write \(I(\varepsilon)\) for the entropy rate of Phase 93 Frontier §2 and Phase 95 Index §1, and

~~~math
a(\varepsilon)=I(\varepsilon)/\ln 2.
~~~

**Headline verdict.** For each of the four tests below, the sharp leading threshold is the quadratic scale \(a(\varepsilon)N^2\).

* If \(\liminf_{N\to\infty} m(N)/N^2>a(\varepsilon)\), one explicit strategy succeeds eventually for almost every \(x\).
* If \(\limsup_{N\to\infty} m(N)/N^2<a(\varepsilon)\), every strategy, including randomized and noncomputable strategies, succeeds for only finitely many \(N\), for almost every \(x\).
* If \(\limsup_{N\to\infty} m(N)/N^2>a(\varepsilon)\), the same explicit strategy succeeds infinitely often for almost every \(x\).
* If \(\liminf_{N\to\infty} m(N)/N^2<a(\varepsilon)\), eventual success fails for almost every \(x\).

The leading constant is the same for star and extreme discrepancy, and for instantaneous and persistent failure. Extreme versus star, and the distinction between naming a failing base and reading the orbit, appear only in lower-order terms. Those lower-order terms, and the critical line \(m(N)=a(\varepsilon)N^2+o(N^2)\), are not settled here.

The scale is quadratic because a typical first failing base satisfies \(\log_2 F\sim a(\varepsilon)N\), while certifying the \(N\) orbit samples at that base costs about \(N\log_2 F\) bits of \(x\). Phase 96 Description §3 already records the linear cost \((N-1)\log_2 b\) of resolving one named base, and warns that a prefix sufficient for a certificate need not have length comparable to \(N\).

## 2. Allowed inputs

| Input | Use in this reconstruction |
|---|---|
| Phase 93 Frontier §§1–3 | Definitions of \(D_N\) and \(D_N^\star\), equality passing, entropy rate \(I\), continuity of \(I\), Lebesgue passing ranges |
| Phase 94 Fourier/Lower §§1, 4–6 | Persistent passage through \(\lfloor e^{\lambda N}\rfloor\) for \(\lambda<I(\varepsilon)\), all four ranges |
| Phase 95 Index §§1–6 | Rank law \(\log J/N\to I(\varepsilon)\) for every distinct list, all four tests, simultaneous tolerances |
| Phase 96 Description §§1–4 | Binary prefix precision \((N-1)\log_2 b\), uniform single-base failure bounds with no upper cutoff, star versus extreme naming centres |

Primary facts used freely: Lebesgue measure on dyadic cylinders, Borel–Cantelli, and the elementary expansion \(x\mapsto\{b^ix\}\).

## 3. Game, tests, and quantifiers

Identify the circle with \([0,1)\). The binary prefix of length \(m\) is the integer \(\lfloor 2^m x\rfloor\). A null set of dyadic endpoints is ignored.

At base \(b\ge 2\) and length \(M\ge 1\), the samples are \(y_i=\{b^ix\}\) for \(0\le i<M\). Extreme discrepancy \(D_M\) is the supremum of absolute interval errors; star discrepancy \(D_M^\star\) is the same supremum over initial intervals. Failure is strict: the test fails only when the discrepancy is \(>\varepsilon\). Equality passes. Fix \(0<\varepsilon<1\).

The four tests at horizon \(N\) are:

* instantaneous star: \(D_N^\star>\varepsilon\);
* instantaneous extreme: \(D_N>\varepsilon\);
* persistent star: \(D_M^\star>\varepsilon\) for some integer \(M\ge N\);
* persistent extreme: \(D_M>\varepsilon\) for some integer \(M\ge N\).

Since \(D_M^\star\le D_M\), star failure implies extreme failure, and instantaneous failure implies persistent failure. Instantaneous star is the hardest success. Persistent extreme is the easiest success.

**Prefix schedule.** The only reading of the problem that makes a finite threshold meaningful as \(N\to\infty\) is: at each horizon \(N\) the player receives \(m(N)\) bits and then names one base. A single finite prefix, independent of \(N\), cannot support eventual or infinitely often success, because the bit cost derived below tends to infinity.

**Rule fixed before \(x\).** A deterministic strategy is a family of maps \(\sigma_N\) from \(m(N)\)-bit strings to integers \(\ge 2\), chosen before \(x\) is drawn. The output at horizon \(N\) may depend on \(N\) and on the revealed prefix, and on nothing else. In particular the player does not see later digits, and does not see discrepancy outcomes.

**Randomized strategies.** After seeing the prefix, the player may randomize. Almost-sure success is then required for almost every pair \((x,\omega)\). The lower bound below applies to every base, so it applies to a random choice as well.

**Finite-list strategies.** If the player may output \(k(N)\) bases and succeed when any one fails, the threshold can collapse. An exhaustive list of every base through \(\exp\bigl((I(\varepsilon)+\delta)N\bigr)\) succeeds with zero prefix bits, by the rank law. That list has size \(\exp(O(N))\). The one-base game is the problem as stated.

**Full information.** If the rule may depend on all of \(x\), prefix length \(0\) suffices: Phase 95 Index supplies a finite first failing base for almost every \(x\), and Phase 96 Description §3 supplies an explicit search for every irrational \(x\).

**No feedback.** Observing pass or fail after each named base would turn the game into an adaptive search. That model is excluded. Phase 95 Index §6 already shows that an \(x\)-dependent search order can destroy the rank law.

**Computation.** The upper-bound strategy is computable from the prefix when \(\varepsilon\) is a computable real, with unbounded time. The lower bound applies to arbitrary functions of the prefix.

**Tolerance.** The fixed tolerance is part of the game data and is known to the player.

## 4. Entropy scaling

The comparison that locks the leading constant is elementary from the parametric formulae in Phase 93 Frontier §2.

**Lemma 1.** The function \(I(r)/r^2\) is strictly increasing on \((0,1)\). Consequently, for \(0<s<1\) and \(s<\theta\le 1\),

~~~math
\theta^2 I(s/\theta)\ge I(s),
~~~

with equality only at \(\theta=1\).

**Proof.** Phase 93 Frontier §2 gives \(I(0)=0\), convexity of \(I\), and \(I'(r)=t\) when \(r=E(t)\), where

~~~math
P(t)=\frac1t-\frac1{e^t-1},\qquad E(t)=tP(t)\bigl(1-P(t)\bigr).
~~~

As \(t\downarrow 0\), \(P(t)\to 1/2\). The derivative test \(P'(t)<0\) is equivalent to \(2\sinh(t/2)>t\), which holds for \(t>0\). Thus \(P(t)\) decreases from \(1/2\) to \(0\). On \((0,1/2]\) the map \(p\mapsto p(1-p)\) is increasing, so \(E(t)/t=P(t)\bigl(1-P(t)\bigr)\) is strictly decreasing. Therefore \(t/E(t)\) is strictly increasing. But \(I'(r)/r=t/E(t)\) along \(r=E(t)\), so \(I'(r)/r\) is strictly increasing.

Hence for \(0<s\le r\),

~~~math
I'(s)\le\frac s r I'(r).
~~~

Integrating from \(0\) to \(r\) and using \(I(0)=0\),

~~~math
I(r)=\int_0^r I'(s)\,ds\le\frac{I'(r)}{r}\int_0^r s\,ds=\frac r2 I'(r).
~~~

The inequality is strict for \(r>0\). Thus \(\bigl(I(r)/r^2\bigr)'>0\).

Now set \(r=s/\theta\ge s\). Then \(\theta=s/r\) and

~~~math
\theta^2 I(s/\theta)=\frac{s^2}{r^2}I(r)=s^2\cdot\frac{I(r)}{r^2}\ge s^2\cdot\frac{I(s)}{s^2}=I(s).
~~~

The inequality is strict for \(\theta<1\). \(\square\)

The same comparison says that forcing a shorter initial block to carry the full-horizon excess is more expensive, in bits, than reading the whole orbit at the ordinary first-failure scale.

## 5. Sample movement on a dyadic cylinder

Let \(\Delta=2^{-m}\) and let \(C\) be a dyadic cylinder of length \(\Delta\). If \(x,x'\in C\), then \(|x-x'|<\Delta\), so the circular distance between \(\{b^ix\}\) and \(\{b^ix'\}\) is at most \(\min\bigl(1,b^i\Delta\bigr)\).

Call the first \(k\) samples *determined to accuracy \(N^{-4}\)* when \(b^{k-1}\Delta\le N^{-4}\). Call the sample at time \(k\) *fully wound* when \(b^k\Delta\ge N^5\). Because each step multiplies the winding number by \(b\ge 2\), there is at most a bounded transition window between the determined range and the fully wound range. In that window the corresponding samples contribute \(O(1/N)\) to any discrepancy after normalisation, which is absorbed into the slack below.

If \(x\) is uniform on \(C\) and \(\beta=b^k\Delta\ge 1\), the law of \(\{b^k x\}\) has density, relative to Lebesgue measure on the circle, between \(\lfloor\beta\rfloor/\beta\) and \(\lceil\beta\rceil/\beta\). The total-variation distance from uniformity is \(O(1/\beta)\).

The late samples of length \(r\) starting at time \(k\) are exactly the ordinary length-\(r\) orbit of the start \(\{b^k x\}\):

~~~math
\{b^{k+j}x\}=\{b^j\{b^k x\}\},\qquad 0\le j<r.
~~~

## 6. Discrepancy of a split sample

Split a length-\(M\) sample into an initial block of length \(k\) and a late block of length \(r=M-k\). For every interval \(J\),

~~~math
\biggl|\frac{\mathrm{count}_M(J)}{M}-|J|\biggr|
\le\frac kM D_k+\frac rM D_r,
~~~

and likewise for star discrepancy. Therefore

~~~math
D_M\le\frac kM D_k+\frac rM D_r\le\frac kM D_k+D_r,
~~~

and the same bound holds for \(D_M^\star\). If the late block has discrepancy at most \(\delta\) and \(D_k\le\tau\), then \(D_M\le (k/M)\tau+\delta\).

A crude but useful special case is \(D_k\le 1\): if \(k/M\le\varepsilon-\delta\) and \(D_r\le\delta\), then \(D_M\le\varepsilon\), so the length-\(M\) test passes.

If each sample is moved by circular distance at most \(\rho\le N^{-4}\), star and extreme discrepancy change by \(O(\rho+N^{-1})\). One standard sandwich is enough: membership of a sample in a fixed interval can change only when the unmoved sample lies within \(\rho\) of an endpoint, and the empirical distribution function therefore changes by at most \(\rho+O(N^{-1})\) after the usual grid comparison. For a fixed gap \(\gamma>0\), this error is smaller than \(\gamma/4\) for large \(N\).

## 7. Upper bound

**Theorem 2.** Fix one of the four tests. Suppose there exists \(\eta>0\) such that \(m(N)\ge\bigl(a(\varepsilon)+\eta\bigr)N^2\) for every sufficiently large \(N\). Then there is a strategy, depending only on \(N\), \(\varepsilon\), and the revealed prefix, such that for almost every \(x\) the play succeeds at every sufficiently large \(N\).

**Proof.** Continuity of \(I\) gives \(\gamma\in(0,1-\varepsilon)\) with \(a(\varepsilon+\gamma)<a(\varepsilon)+\eta/2\). Choose \(\lambda\) with \(I(\varepsilon+\gamma)<\lambda<\bigl(a(\varepsilon)+\eta/2\bigr)\ln 2\).

On the full-measure set of Phase 95 Index A1, the first instantaneous star failure at tolerance \(\varepsilon+\gamma\) satisfies \(\log J/N\to I(\varepsilon+\gamma)\). In particular, for every large \(N\) there is a base \(b\le\exp(\lambda N)\) with \(D_N^\star>\varepsilon+\gamma\).

For every such base,

~~~math
(N-1)\log_2 b\le(N-1)\frac{\lambda N}{\ln 2}<\bigl(a(\varepsilon)+\eta/2\bigr)N^2
~~~

for large \(N\). The assumed prefix therefore satisfies

~~~math
b^{N-1}2^{-m(N)}\le N^{-4}
~~~

after enlarging \(N\) if needed. Every sample through time \(N-1\) is determined to accuracy \(N^{-4}\). The player computes star discrepancy to error \(<\gamma/4\), using the sandwich of §6, and outputs the least base in the search range whose certified lower bound exceeds \(\varepsilon+\gamma/2\). The true star discrepancy is then \(>\varepsilon\), so instantaneous star fails. The same base therefore fails all four tests.

The search range is finite and the computation is unbounded, as permitted. The strategy never inspects unseen digits. \(\square\)

The same argument works along any infinite set of horizons on which \(m(N)\ge\bigl(a(\varepsilon)+\eta\bigr)N^2\), because the rank law holds for all large \(N\) simultaneously.

Copying a star winner is enough for extreme tests as well. The Phase 96 Description star/extreme naming gap of \(\log_2 N\) bits is a lower-order effect at the present \(N^2\) scale: it changes the required prefix by \(O(N\log N)\).

## 8. Lower bound

The lower bound is proved against persistent extreme failure, hence against all four tests.

**Theorem 3.** Fix persistent extreme failure at tolerance \(\varepsilon\). Suppose there exists \(\eta>0\) such that \(m(N)\le\bigl(a(\varepsilon)-\eta\bigr)N^2\) for every sufficiently large \(N\). Then for every strategy, including randomized strategies, almost every \(x\) has only finitely many successful horizons.

**Proof.** Write \(\Delta_N=2^{-m(N)}\). Intersect the following full-measure events.

* Phase 94 Fourier/Lower: for every rational \(\lambda<I(\varepsilon)\), every large \(N\), and every \(M\ge N\), every base through \(\lfloor e^{\lambda N}\rfloor\) has \(D_M\le\varepsilon\).
* Phase 95 Index A1 at every rational tolerance in \((0,1)\), for natural order.
* The corresponding horizon-\(k\) statements for every integer \(k\ge 1\), which is a countable intersection.

Fix a deterministic strategy. The randomized case is identical after conditioning on the player's random seed, or by replacing the success probability with a maximum over bases.

### 8.1. Small bases

Choose \(\lambda=I(\varepsilon)-(\eta/4)\ln 2\). If the named base satisfies \(\log b\le\lambda N\), then for large \(N\) the base passes persistent extreme, so the play fails. Success therefore requires

~~~math
\log_2 b>\bigl(a(\varepsilon)-\eta/4\bigr)N.
~~~

### 8.2. Fully determined samples

Let \(k=k(b,N)\) be the largest integer such that the first \(k\) samples are determined to accuracy \(N^{-4}\) by the \(m(N)\)-bit prefix. If \(k\ge N\), then \(b^{N-1}\Delta_N\le N^{-4}\), so

~~~math
\log_2 b\le\frac{m(N)+4\log_2 N}{N-1}\le\bigl(a(\varepsilon)-\eta/2\bigr)N
~~~

for large \(N\). Section 8.1 then shows that the play fails. Thus every successful play has a nonempty late block.

### 8.3. Determined fraction

If \(\log_2 b>\bigl(a(\varepsilon)-\eta/4\bigr)N\), then

~~~math
k\le\frac{m(N)}{\log_2 b}+O(1)\le N\cdot\frac{a(\varepsilon)-\eta}{a(\varepsilon)-\eta/4}+O(1).
~~~

The late length at horizon \(N\) is therefore at least \(cN\) for a constant \(c=c(\varepsilon,\eta)>0\). The same lower bound on late length holds at every witnessing length \(M\ge N\), because the determined index \(k(b,N)\) does not grow with \(M\), while the sample length does.

### 8.4. Uniform late-orbit bound

Phase 96 Description §4 gives a uniform single-base estimate with no upper cutoff: for each fixed tolerance \(\delta\in(0,1)\),

~~~math
\sup_{b\ge 2}\Pr\bigl(D_r(x;b)>\delta\bigr)
\le C_\delta\, r^{\alpha}\exp\bigl(-r I(\delta)\bigr)+O\bigl(e^{-\eta_\delta r}\bigr)
~~~

for large \(r\). The same bound holds for star discrepancy and for persistent failure.

Condition on the prefix. If the late start is fully wound with winding number at least \(N^5\), the conditional law of that start is \(O(N^{-5})\)-close to uniform. Hence the conditional probability that the late block of length \(r\ge cN\) has discrepancy \(>\delta\) is \(O\bigl(e^{-c' N}\bigr)\), uniformly in the named base.

The unconditional success probability at horizon \(N\) therefore splits into a late-orbit exceptional probability \(O(e^{-c' N})\) and the probability of success on the complementary event.

### 8.5. Good late orbits

Work on the event that every late block under consideration has discrepancy at most \(\delta\), with \(\delta>0\) small enough to be chosen in a moment. If \(k/N\le\varepsilon-\delta\), then \(D_N\le\varepsilon\), so instantaneous extreme already passes. Persistent extreme at later lengths is treated in §8.7.

Now suppose \(k/N>\varepsilon-\delta\). On a good late orbit, \(D_N>\varepsilon\) forces

~~~math
D_k>\tau,\qquad\tau:=(\varepsilon-\delta)N/k.
~~~

If \(\tau\ge 1\), this is impossible. If \(\tau<1\), the passing-range laws of Phase 93 Frontier §3 and Phase 94 Fourier/Lower, at tolerance \(\tau\) and horizon \(k\), say that every base through \(\exp(\lambda k)\) has \(D_k\le\tau\), for any fixed \(\lambda<I(\tau)\), once \(k\) is large. Large \(k\) is automatic here, because \(k>(\varepsilon-\delta)N\).

Thus success with a good late orbit requires \(\log b>\lambda k\). Combined with the determination cost \(m(N)\ge(k-1)\log_2 b-O(\log N)\),

~~~math
m(N)\ge\frac{\lambda}{\ln 2}\,k^2\bigl(1-o(1)\bigr).
~~~

Set \(\theta=k/N\). Then \(\tau=(\varepsilon-\delta)/\theta\) and

~~~math
m(N)\ge\theta^2 a_\lambda\bigl((\varepsilon-\delta)/\theta\bigr)N^2\bigl(1-o(1)\bigr),
~~~

where \(a_\lambda(u)=\lambda/\ln 2\) may be taken arbitrarily close to \(a(u)\). Lemma 1 yields

~~~math
\theta^2 I\bigl((\varepsilon-\delta)/\theta\bigr)\ge I(\varepsilon-\delta).
~~~

Sending \(\lambda\uparrow I(\tau)\) and then \(\delta\downarrow 0\), success requires \(m(N)\ge\bigl(a(\varepsilon)-o(1)\bigr)N^2\). This contradicts \(m(N)\le\bigl(a(\varepsilon)-\eta\bigr)N^2\).

The same comparison blocks a shorter-horizon clumping strategy: to force \(D_N>\varepsilon\) from \(k=\theta N\) determined samples one needs excess of order \((\varepsilon-\delta)/\theta\) on that shorter block, and the bit cost \(\theta^2 a\bigl((\varepsilon-\delta)/\theta\bigr)N^2\) is minimised at \(\theta=1\).

### 8.6. Summable probabilities

The exceptional events in §§8.1 and 8.4 have probabilities \(O(e^{-cN})\) or the summable exceptional measures already used to prove the passing and rank laws. Borel–Cantelli therefore gives only finitely many successful horizons, almost surely.

### 8.7. Persistence

Persistent success at horizon \(N\) means extreme failure at some \(M\ge N\). The prefix available at that play is still only \(m(N)\) bits. For every \(M\ge N\),

~~~math
m(N)\le\bigl(a(\varepsilon)-\eta\bigr)N^2\le\bigl(a(\varepsilon)-\eta\bigr)M^2.
~~~

The argument of §§8.1–8.5, run at length \(M\) with the same named base, shows that the probability of extreme failure at that \(M\) is \(O(e^{-cM})+O(e^{-cN})\), after the determined index is recomputed from the same prefix. Summing over \(M\ge N\) remains \(O(e^{-c'' N})\). A large witnessing length does not help the player: it adds samples that the same short prefix does not determine, and the quadratic bit cost only increases.

### 8.8. Almost-sure conclusion

On a single full-measure set, every strategy fails at all sufficiently large \(N\). In particular the play does not succeed infinitely often, and does not succeed eventually. \(\square\)

If the upper hypothesis \(m(N)\le\bigl(a(\varepsilon)-\eta\bigr)N^2\) holds only for infinitely many \(N\), the same estimates show that those horizons fail almost surely, so eventual success is impossible.

## 9. Eventual success versus infinitely many successes

The two success notions have the same leading constant and different liminf/limsup tests.

| Prefix hypothesis | Eventual success | Infinitely many successes |
|---|---|---|
| \(\liminf m(N)/N^2>a(\varepsilon)\) | yes, almost surely | yes, almost surely |
| \(\limsup m(N)/N^2>a(\varepsilon)\) | not decided by the leading term alone | yes, almost surely |
| \(\liminf m(N)/N^2<a(\varepsilon)\) | no, almost surely | not decided by the leading term alone |
| \(\limsup m(N)/N^2<a(\varepsilon)\) | no, almost surely | no, almost surely |

The reason is the usual one: eventual success is an all-large-\(N\) requirement, while infinitely often success only needs a subsequence of thick prefixes. On the thick subsequence the upper-bound strategy of Theorem 2 applies, because the rank law is simultaneous in \(N\).

## 10. Extreme versus star, instantaneous versus persistent

At first order the four tests share the threshold \(a(\varepsilon)N^2\).

* **Upper bound.** Instantaneous star failure at tolerance \(\varepsilon+\gamma\) implies the other three failures. The rank law for instantaneous star is therefore enough.
* **Lower bound.** Persistent extreme passage is the strongest passing statement. Ruling out persistent extreme success rules out the other three successes.
* **Star versus extreme.** Phase 96 Description §4 places the extreme naming centre \(\log_2 N\) bits below the star centre. Reading \(N\) samples multiplies that gap by \(N\), producing an \(N\log N\) discrepancy in prefix length. That is \(o(N^2)\).
* **Instantaneous versus persistent.** Persistence cannot reduce the leading constant. A later witness length \(M>N\) needs at least as many bits, and the persistent first-failure rank has the same rate \(I(\varepsilon)\).

Short horizons remain exceptional in the sense of Phase 96 Description §3: at \(N=1\), instantaneous star discrepancy is \(\max(x,1-x)\) in every base, so failure can be impossible. The theorems above are asymptotic.

## 11. Strategy classes

| Model | Leading prefix threshold |
|---|---|
| Deterministic rule fixed before \(x\), one base, prefix only | \(a(\varepsilon)N^2\) |
| Randomized after the prefix, one base | \(a(\varepsilon)N^2\) |
| Noncomputable function of the prefix | \(a(\varepsilon)N^2\) |
| Rule allowed to read all of \(x\) | \(0\) |
| Exhaustive list of \(\exp\bigl((I(\varepsilon)+\delta)N\bigr)\) bases | \(0\) |
| Adaptive search that sees pass/fail | not this game; rank can collapse |
| Finite list of size \(\exp(o(N))\), one success among the list | not settled here; the exhaustive collapse is unavailable, but a matching lower bound is not written out |

The lower bound never uses computability of the strategy. The information in \(m(N)\) bits is already insufficient.

## 12. Objections

1. **Shorter clumped horizons.** A player who sees only a proper initial segment of the orbit might try to force \(D_N>\varepsilon\) by clumping those determined samples. The necessary excess on a block of relative length \(\theta\) is about \(\varepsilon/\theta\), and Lemma 1 shows that the resulting bit cost is at least \(a(\varepsilon)N^2\). The cheapest leading cost remains the full-horizon reading cost.

2. **Guessing an unresolved large base.** If the prefix does not determine the orbit, the named base might still fail by luck. After the determined initial block, the late start is nearly uniform and independent of the prefix. A uniform single-base bound then makes a lucky late failure exponentially rare, uniformly in the named base.

3. **Powers of two.** If \(b=2^\ell\), binary prefixes align with base-\(b\) digits. The same determination count applies: \(m\) bits reveal about \(m/\ell\) leading samples. Below the threshold, a typical first failing power of two still has \(\ell\sim a(\varepsilon)N\), so fewer than \(N\) samples are known.

4. **Near-threshold excess.** The first failure only guarantees discrepancy \(>\varepsilon\), possibly by a tiny excess. The upper bound avoids this by aiming at tolerance \(\varepsilon+\gamma\) and using continuity of \(I\). The leading constant is unchanged.

5. **Naming cost versus reading cost.** Phase 96 Description proves that naming a failing base costs \(a(\varepsilon)N+o(N)\) bits. That is a different resource. The present game charges bits of \(x\), not bits of a program. Description §3 already separates the two: a certificate prefix has length about \((N-1)\log_2 b\), and bounded naming cost can coexist with binary complexity rate one.

6. **Discarded-sample Fourier bounds.** The block estimates of Phase 94 Fourier/Lower discard a positive fraction of the sample. On a cylinder, that method sees only prefixes of length \(O(\delta N^2)\) and cannot reach the sharp constant. The split into a determined block and a free orbit is the sharp argument.

7. **Feedback and adaptivity.** If the player sees whether a named base failed, or may reorder an \(x\)-dependent search, Phase 95 Index §6 shows that first-failure ranks can become linear. Those models are outside D0.

8. **Equality.** Failure is strict. The lower bound produces passage by proving discrepancy \(\le\varepsilon\). The upper bound produces failure by certifying discrepancy \(>\varepsilon+\gamma/2\).

9. **Critical schedule.** If \(m(N)/N^2\to a(\varepsilon)\), Theorems 2 and 3 do not apply. Lower-order terms of size \(N\log N\) or \(N\) may decide the outcome.

10. **Non-Lebesgue laws.** The uniform single-base window in Phase 96 Description §4 is stated for Lebesgue measure. The rank and passing laws also hold under the Fourier hypotheses of Phase 95 Index, but the sharp cylinder argument above uses dyadic conditional uniformity of Lebesgue measure.

## 13. Missing steps before comparison

The following points are not claimed.

* A matching lower-order window about \(a(\varepsilon)N^2\), including the extreme/star shift of order \(N\log N\) and the \(O(\log N)\) bits needed for discrepancy sandwiching.
* A decision on the critical schedule \(m(N)=a(\varepsilon)N^2+O(N\log N)\).
* A finite certificate or Lean formalisation of Theorems 2 and 3.
* An analysis of finite-list sizes between polynomial and \(\exp(O(N))\).
* Feedback models, online models in which the prefix grows after each named base, and schedules in which one prefix must serve every later horizon.
* Transfer of the sharp constant to the Fourier-decay measures of Phase 94 and Phase 95.
* Any statement about a named classical constant, a benchmark status, or a computable onset.

The derivation is a metric paper argument. It does not compute a shortest program, does not verify an infinite limit by machine, and does not treat finite digit counts as evidence.

## 14. Summary

The blind prefix-information game has leading threshold \(a(\varepsilon)N^2\) binary digits, with \(a(\varepsilon)=I(\varepsilon)/\ln 2\). Above that scale the player can read a slightly supercritical star failure and succeed eventually. Below that scale every prefix strategy fails at all large horizons, almost surely, even for persistent extreme discrepancy. Eventual success is controlled by \(\liminf m(N)/N^2\); infinitely many successes are controlled by \(\limsup m(N)/N^2\). The four discrepancy tests share the leading constant. The result is an independent paper analysis, not a kernel-verified theorem.
