# Phase 93 Package C review

**ACCEPT WITH MINOR NOTES** · **0 Blocker, 0 Major, 3 Minor**

The classification of rational images, the exact exceptional span \(\mathbb Q+\mathbb Q f\), the finite-union construction, the self-contained Cantor-image decay of exponent \(1/36\), and the oracle-free digit selection all survive independent adversarial checking. In particular: rational-affine invariance holds in both directions, including negative scales; \(h(y)=R(g(y))\) is affine on a subinterval if and only if \(R\in\mathbb Q+\mathbb Q f\); the coupled density for a finite list can force simultaneous base-three failures such as \(X^2\) and \(X^3\) while every rational image outside the union, including \(X^2+X^3\), retains polynomial Fourier decay; the printed constants \(K\), \(A=2(K+108D)\) and exponent \(1/36\) close for the middle-thirds law; and the selection potential yields a transcendental computable witness with no oracle and no undecidable real zero-test.

I reviewed all committed Package C files under [notes/phase93/Images](../../notes/phase93/Images/) at base commit `9fa6f20bd722b22c09bb5baccfcc13d2ba0cad5a`, tree `d174c03c480477c1c5c2b9dd1f563fd46b92287d`, against [AGENTS.md](../../AGENTS.md) and [Phase 93 dispatch §C](../../docs/phase93-dispatch.md). The files are [README.md](../../notes/phase93/Images/README.md), [Decay.md](../../notes/phase93/Images/Decay.md), [Selection.md](../../notes/phase93/Images/Selection.md), [Several.md](../../notes/phase93/Images/Several.md), [Sources.md](../../notes/phase93/Images/Sources.md), [Replay.md](../../notes/phase93/Images/Replay.md), [verify.py](../../notes/phase93/Images/verify.py) and [expected.txt](../../notes/phase93/Images/expected.txt). Finite checks certify only the stated finite inputs. This is an independent mathematical and code review by an agent. Cross-model review is not independent human peer review.

| Sub-claim | Blocker | Major | Minor | Verdict |
| --- | ---: | ---: | ---: | --- |
| C1 universal rational preservers | 0 | 0 | 1 | Accept with minor notes |
| C2 exact span \(\mathbb Q+\mathbb Q f\) | 0 | 0 | 0 | Accept |
| Several finite unions | 0 | 0 | 1 | Accept with minor notes |
| Decay exponent \(1/36\) | 0 | 0 | 1 | Accept with minor notes |
| Selection oracle-free digits | 0 | 0 | 0 | Accept |
| Isolated replay and AST audit | 0 | 0 | 0 | Accept |

## Findings

**Blockers:** 0.

**Majors:** 0.

**Minor 1 — Designated-base decay is sketched (`README.md` lines 98–108).** The base-three counterexample is fully supplied by [Decay.md](../../notes/phase93/Images/Decay.md). The later paragraph that targets an arbitrary fixed base \(b\), using radix \(p=b^2\) and digits \(0,\ldots,p-2\), correctly records that a run of four digits \(b-1\) contains a forbidden aligned pair, and it correctly replaces \(L=3^m\) by \(p^m\), prefix masses \(2^{-m}\) by \((p-1)^{-m}\), and the window \(27L^3\) by \(p^3 L^3\). The squared Fourier mass then contracts by the geometric factor \(p/(p-1)^2<1\). The paragraph does not write the resulting positive exponent, nor the analogue of \((9/10)^{12}<1/3\). Those missing lines are recoverable from the same scale comparison, so the designated-base existence claim stands, but the write-up is thinner than the ternary proof on which C2 and C3 rest.

**Minor 2 — The derivative \(L^2\) constant is not expanded (`Decay.md` lines 28–32).** Orthogonality gives \(\int_0^L |P_m|^2\,ds=L\,2^{-m}\). The derivative has coefficients \(-2\pi i u_w\) with \(0\le u_w<1\), so \(\int_0^L |P_m'|^2\,ds\le 4\pi^2 L\,2^{-m}\). The printed envelope \(65 L\,2^{-m}\) is valid, since \(1+4\pi^2<65\), and the subsequent factor \(130=2\cdot 65\) is the correct unit-interval supremum sum. A reader currently has to reconstruct the \(4\pi^2\) bound from the phrase that orthogonality is “also applied to the derivative”.

**Minor 3 — The several-failure interval \(J\) is chosen rather than searched (`Several.md` lines 30–32).** Existence of a closed rational interval on which every \(f_i'\) and \(f_i''\) stay bounded away from zero is immediate for a finite list of rational functions. The later computable selection needs that interval effectively. The same rational interval-arithmetic search already written for one map in [Selection.md](../../notes/phase93/Images/Selection.md) applies verbatim, but [Several.md](../../notes/phase93/Images/Several.md) does not repeat it.

## Independent mathematical audit

### C1. Rational affine invariance and universal rational preservers

Normality of \(x\) implies normality of \(dx\) for a nonzero integer \(d\), because the character of frequency \(l\) for \(dx\) is the character of frequency \(dl\) for \(x\). For the converse, a subsequential weak limit \(\rho\) of the empirical circle measures of \(x\) is invariant under multiplication by \(b\). If \(dx\) is normal, the pushforward of \(\rho\) under multiplication by \(d\) is Lebesgue measure. An arc of length \(s\) therefore has \(\rho\)-mass at most \(|d|s\): the pushforward mass of its image is at most \(|d|s\), and that pushforward mass already dominates the \(\rho\)-mass of the original arc. Interval coverings give a bounded density. Fourier coefficients of an \(L^1\) density tend to zero, and invariance yields \(\widehat\rho(l)=\widehat\rho(b^n l)\), hence \(\widehat\rho(l)=0\) for \(l\ne 0\). Compactness upgrades subsequential convergence to ordinary equidistribution. Negative \(d\) is absorbed by the absolute value. For rational \(r\ne 0\) and \(s\), clearing denominators reduces \(rx+s\) to the integer case; integer translations do not change fractional orbits. The same argument is valid in every base separately.

The fair middle-thirds law \(\mu\) makes \(1+Y\) omit ternary digit \(1\) off a countable set of rational endpoints, so \(Y\) fails base three. The maps \(H(y)=\sqrt{1+y}\) and \(G(y)=1/(1+y)\) have second derivatives \(-1/(4(1+y)^{3/2})\) and \(2/(1+y)^3\), both bounded away from zero on \([0,1]\). The decay and second-moment lemmas therefore make \(H(Y)\) and \(G(Y)\) absolutely normal for \(\mu\)-almost every \(Y\). Squaring or inverting recovers a rational-affine image of \(Y\).

For a non-affine real-analytic \(f\) on an open interval, analytic uniqueness produces a subinterval on which \(f''\) has strict sign. Then \(f'\) is strictly monotone and has at most one zero, which can be avoided. The local inverse \(g\) satisfies \(g''=-(f''\circ g)/(f'\circ g)^3\), so a rational segment \(a+q[0,1]\) in the image, including a decreasing branch with \(q<0\), produces curvature \(q^2 g''(a+qy)\) bounded away from zero. The image \(X=g(a+qY)\) is almost surely absolutely normal, while \(f(X)=a+qY\) fails base three by affine invariance. The construction is per map; no common draw over uncountably many maps is claimed.

A constant rational value fails absolute normality. A non-affine rational function admits the local inverse construction on its natural pole-free domain. Consequently the universal preservers in \(\mathbb Q(t)\) are exactly the nonconstant rational affine maps. Almost-everywhere preservation for nonconstant analytic maps is a separate Lebesgue statement and is correctly distinguished from universal preservation.

The published Mosquera–Shmerkin statements were inspected for scope only. Theorem 3.1 assumes \(F\in C^2(\mathbb R)\) with \(F''>0\), and Corollary 3.3 records decay exponent \(0.016\) for the Cantor–Lebesgue law. [Sources.md](../../notes/phase93/Images/Sources.md) correctly leaves that quotation as an unused external route. C1–C3 rest on the internal \(C^2\) argument on \([0,1]\), which allows either sign of curvature.

### C2. Exact exceptional span and joint characters

With \(t=g(a+qy)\) and \(h(y)=R(t)\),

\[
h''=q^2\frac{R''f'-R'f''}{(f')^3}.
\]

If \(h\) is affine on a nonempty open subinterval, then \(h''\) vanishes there, so the rational function \(R''f'-R'f''\) vanishes identically after clearing denominators. Then \(R'/f'\) is a rational constant \(c\), necessarily rational by evaluation at a rational point, and \(R-cf\) is a rational constant. Conversely \(R=d+cf\) makes \(h\) affine. Isolated poles, critical points and curvature zeros of a non-exceptional composite are finitely many algebraic preimages. Every remaining Cantor point lies in a closed cylinder whose whole interval avoids those defects. Countable covers and a countable intersection over \(R\in\mathbb Q(t)\) give one almost-sure event. The same classification is insensitive to other real branches of a fixed algebraic presentation, because the affine-on-an-interval test is local and then global for rational functions.

For an exception \(R=d+cf\), the value is rational if \(c=0\) and otherwise a nonzero rational-affine image of \(Y\). Affine invariance transfers the base-three failure. No claim is made that a scaled Cantor image still omits the literal digit \(1\); the half-scale control in the finite checker is consistent with that caution.

The joint criterion is the usual character test: a finite tuple is jointly absolutely normal if and only if every nonzero integer combination lies outside \(E_f\). Distinct monomial degrees give the passing tuples \(X,X^3,X^4,\ldots\) for the square-root law, while \(X\) and \(X+X^2\) pass separately and fail jointly. For \(f=t^2+t\), every positive power can pass separately while the first two fail jointly, because \(t+(t^2+t)=t^2+2t\) is affine in \(f\). The identity test treats \(E_f\) as a linear span: \(f^2\) remains outside \(E_f\), since a nonconstant rational function cannot satisfy a quadratic equation over \(\mathbb Q\).

Independent re-evaluation of the finite algebraic grid reproduced the exceptional counts `[126, 118, 110, 78, 90, 78, 78]` and the bad-character ranks `[0, 1, 1, 0, 3, 1, 1, 1]`. Those counts check presentations on a bounded degree box. They do not prove the infinite classification.

### Several. Finite unions, including \(X^2\), \(X^3\) and \(X^2+X^3\)

The construction starts from Lebesgue density on a compact interval where every listed \(f_i\) is regular, and multiplies by periodized bumps \(p_L(L^8 f_i(x))\). The support condition forces \(\{3^{8d}f_i(x)\}\in[1/(4L),3/(4L)]\) with \(L=3^d\), hence \(d\) consecutive ternary zeros. Nested closed supports survive in the weak limit, so each \(f_i(x)\) has infinitely many such blocks. Simple normality would make the zero count in a block of length \(d\) equal to \(d/3+o(d)\), by subtracting prefix counts at lengths \(8d\) and \(9d\). The same fractional-part constraint applies for negative values of \(f_i\).

The Fourier step was reconstructed harmonic by harmonic. After the change of variables \(u=f(x)\), the phase is \(\phi=k L^8 u-\xi H(u)\) with \(H=R\circ f^{-1}\). If \(|\xi|\) is at most half the linear frequency over \(\sup|H'|\), integration by parts applies. Otherwise \(|H''|\ge c>0\) makes \(\phi''\) bounded away from zero, the near-stationary set has length \(O(T^{-1/2})\), and the complementary pieces again integrate by parts. Summing against \(|c_k|\ll L^2/k^2\) gives a uniform bound \(C_j L^{-2}\), including resonant frequencies. A second integration by parts in the original variable gives \(C_j L^{10}/|\xi|\). Splitting at \(|\xi|=L^{16}\) produces the printed increment \(2^{-j-2}\max(1,|\xi|)^{-1/16}\) once \(L\) is large. Widely separated scales therefore leave no uncontrolled frequency range. The first pair keeps total mass in \([3/4,5/4]\). Fourier coefficients of the finite densities form a Cauchy sequence, the limit is unique and atomless, and localized decay of exponent \(1/16\) feeds the same second-moment lemma.

The challenge example survives. For \(f\in\{t^2,t^3\}\) and \(R=t^2+t^3\), the cleared curvature numerators are nonzero: independent evaluation produced \(6t^2\) against \(t^2\) and a nonzero numerator against \(t^3\). Thus \(t^2+t^3\) lies in neither \(\mathbb Q+\mathbb Q t^2\) nor \(\mathbb Q+\mathbb Q t^3\). The identity \(t\) likewise lies outside both spans, so the selected number itself is absolutely normal. When the density is modified along \(t^2\), the composite of \(t^2+t^3\) with the local inverse of \(t^2\) remains curved on each certified cutoff, so the increment bound applies. The same holds along \(t^3\). Affine invariance then converts failure of \(X^2\) and of \(X^3\) into failure of every member of the union, while every rational image outside the union, and every finite tuple whose nonzero integer characters avoid the union, is absolutely normal. The construction is finite; no countable union is claimed.

Repeated distance tests in the selection potential force the closed support conditions at the selected point, because a single continuous test repeated in every column of a row tends to zero only if it vanishes. Division by a positive cutoff value recovers ordinary character averages.

### Decay \(1/36\)

The proof uses \(C^2\) control \(0<c\le |H''|\le D\). It does not need a \(C^3\) remainder. Curvature bounded away from zero makes \(H'\) strictly monotone, which is the only input used to spread frequencies across periods of \(P_m\).

The scale decomposition \(L^3\le|\xi|<27L^3\) is exhaustive for \(|\xi|\ge 1\). Writing \(Y=U+L^{-2}V\) with a prefix of length \(2m\), the Taylor remainder before exponentiation is at most \(|\xi|D/(2L^4)\). The bound \(2\pi<8\) converts this into the printed error \(108D/L\), using \(|\xi|<27L^3\). The inner frequency \(s(U)=\xi L^{-2}H'(U)\) has speed at least \(cL\) and range length at most \(27DL\). A unit bin therefore has preimage length at most \(1/(cL)\) and meets at most \(2+\lceil 1/c\rceil\) level-\(m\) intervals. Left endpoints of those intervals are separated by at least \(2/L\), so the printed separation \(1/L\) is conservative. Weighting the unit-bin suprema by prefix mass yields \(\mathbf E|P_m(s(U))|^2\le K(3/4)^m\) with the printed \(K\). Cauchy–Schwarz, \(\sqrt{3/4}<9/10\) and \(\sqrt K\le K\) give the first-moment bound \(K(9/10)^m\).

The exponent arithmetic closes exactly. One has \(L^{-1}=3^{-m}\le(9/10)^m\), and \((9/10)^{12}=282429536481/10^{12}<1/3\), so \((9/10)^m\le 3^{1/12}|\xi|^{-1/36}\) throughout the window \(|\xi|<27^{m+1}\). Then \(3^{1/12}<2\) produces \(A=2(K+108D)\). The comparison remains valid at \(m=0\). Cylinder restriction multiplies curvature bounds by \(3^{-2n}\) and unnormalized mass by \(2^{-n}\). Signs of \(h'\) and \(h''\) drop out because only absolute values enter.

The middle-thirds law itself has Fourier transform that does not tend to zero, so a uniform power saving can hold only after a curved pushforward. The argument never asserts decay of \(\widehat\mu\). It asserts decay of \(\widehat{H_*\mu}\).

The all-base second-moment argument is complete. For \(0\le j<n\), \(|l(b^n-b^j)|\ge 2^{n-1}\). Bernoulli’s inequality gives \((99/100)^{36}>1/2\), hence \(2^{-1/36}<99/100\). The squared average is at most \(B/N\). Summability along \(N=j^2\), followed by the interpolation error \(2(2j+1)/j^2\), yields convergence at every \(N\). A countable intersection over bases and nonzero frequencies, plus the Fejer-kernel approximation and half-open box sandwich, gives absolute normality, including the joint torus criterion. Positive finite measures of mass at most \(M\) only replace the diagonal term \(1\) by \(M\).

### Selection

The potential \(P\) has integral at most \(3/4\). Algebraic tents of height \(4\) can be chosen with small integrals by atomlessness. Truncation tails are explicit: omitted algebraic mass is at most \(3\cdot 2^{-I-2}\), and \(\sum_{j>J}j^{-2}\le 1/J\). At step \(n\) the threshold increases by \(2^{-n}\). If both children violated the new strict average bound, the parent average would already violate the previous bound. Endpoint masses vanish, so closed bisection, or ternary children on the Cantor code, preserves the comparison. Strict rational enclosures terminate because the successful child satisfies a strict inequality. The nested intersection is a single point at which every continuous partial sum of \(P\) is at most \(2\); otherwise a small selected interval would have conditional average greater than \(2\). Thus the selected point is transcendental and every row satisfies \(\sum_j F_{ij}<\infty\).

All constants come from the explicit cylinder form of the decay bound. Rational interval arithmetic certifies pole-free subintervals with \(f'\) and \(f''\) bounded away from zero, and the same arithmetic certifies cylinders on which a non-exceptional composite has \(|h'|\) and \(|h''|\) bounded away from zero. Membership of \(R\) in \(E_f\) is a zero-polynomial test. Sines and cosines are evaluated by remainder-controlled series. The tests use sample size \(j^4\) and weight \(j^2\), so the second-moment bound \(B_i/j^4\) becomes \(B_i/j^2\). The printed onset interpolation constant \(30\) is sharp at \(j=1\) and remains valid thereafter. No ineffective big-O constant, random oracle or generic-point oracle is used. Digit extraction of the transcendental image terminates because radix boundaries are rational.

The symbolic rank test matches the joint criterion: after adjoining \(1\) and \(f\), joint success is equivalent to full rank \(m+2\). For a finite union the bad lattices are computed separately; their union need not be a group.

## Isolated replay and audit

`verify.py` and `expected.txt` were copied into two fresh temporary directories. In each directory, `python -I -B verify.py` and `python -I -B -O verify.py` exited `0` with empty stderr and \(244\) bytes of stdout, SHA-256 `e9f86b0e775d3f6876cac919ab0b8abef339be20b22da27ce9365cc2d7cf95f1`, matching [expected.txt](../../notes/phase93/Images/expected.txt) byte for byte. The four external CLI controls from [Replay.md](../../notes/phase93/Images/Replay.md) were then run in both modes: the good claim was accepted, and the false Boolean, zero denominator, truncated JSON and floating token `1.0` were rejected with status \(1\), empty stdout and a `rejected:` stderr line. An AST walk of [verify.py](../../notes/phase93/Images/verify.py) found zero floating-point constants and zero `assert` statements. The source SHA-256 is `5374d1b71dc11f93f9e33abaab21273507f6b2c69bcc15d1225f998f7e6ecd23`. These runs certify the finite algebraic, rank, prefix and rejection checks only.

## Scope

The accepted statements are paper proofs about constructed singular laws and computable witnesses. They do not identify any classical constant, do not supply a growing-base discrepancy schedule, and do not settle priority. Finite digit prefixes remain finite measurements. Cross-model review is not independent human peer review.
