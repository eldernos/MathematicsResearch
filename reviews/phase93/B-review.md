# Phase 93 Package B review

**ACCEPT WITH MINOR NOTES** · **0 Blocker, 0 Major, 2 Minor**

The oracle-free selection of a computable real with the sharp exponential base-range law, the rational-function and multivariate stretches, the slow-growth witness with prescribed-prefix separation, and the exact finite range calculator all survive independent adversarial checking. Every B1 parameter used for \(I(e)\), logarithms, exponentials, mesh, smoothing degree, A1 tails, A2 tails, error budgets and onsets is produced by rational search. Finite bad sets are represented by exact rational interval unions, padded to open sets, and retained with a positive remaining closed-mass lower bound at every bisection. The slow construction intersects the forced power-of-two prefixes with the protected residual even though \(2,4,8,\ldots\) are multiplicatively dependent, and the finite calculator labels horizon minima as upper bounds only.

I reviewed all committed Package B files under [notes/phase93/Effective](../../notes/phase93/Effective/) at base commit `e85d0925a3fc3da11e3938113a3d58ccc7fa83cb`, tree `e7ad142148ae2ff31556ae3bb02999ec1f9e6c05`, against [AGENTS.md](../../AGENTS.md) and [Phase 93 dispatch §B](../../docs/phase93-dispatch.md). The files are [README.md](../../notes/phase93/Effective/README.md), [Selection.md](../../notes/phase93/Effective/Selection.md), [Slow.md](../../notes/phase93/Effective/Slow.md), [calculator.py](../../notes/phase93/Effective/calculator.py), [oracle.py](../../notes/phase93/Effective/oracle.py), [verify.py](../../notes/phase93/Effective/verify.py), [expected.txt](../../notes/phase93/Effective/expected.txt), [figure.json](../../notes/phase93/Effective/figure.json) and [.gitattributes](../../notes/phase93/Effective/.gitattributes). B1 cites [A1](../../notes/phase93/Frontier/README.md) §§1–3 and [A2](../../notes/phase93/Resonance/README.md) §§2–4; B2 cites the A1 grid test. Those inputs were read for the effectivity interface. Finite checks certify only the stated finite inputs. This is an independent mathematical and code review by an agent. Cross-model review is not independent human peer review.

| Sub-claim | Blocker | Major | Minor | Verdict |
| --- | ---: | ---: | ---: | --- |
| B1 core: oracle-free exponential witness | 0 | 0 | 0 | Accept |
| B1 stretch: rational-function preimages | 0 | 0 | 0 | Accept |
| B1 stretch: multivariate finite-support field | 0 | 0 | 1 | Accept with minor notes |
| B2 slow growth and prefix separation | 0 | 0 | 0 | Accept |
| B3 calculator, oracle, verifier, figure | 0 | 0 | 1 | Accept with minor notes |

## Findings

**Blockers:** 0.

**Majors:** 0.

**Minor 1 — The multivariate stretch is written more thinly than the univariate mass ledger (`Selection.md` lines 100–106).** The extra claims needed for countably many generators are all present: a first nonzero partial, null zero sets by slicing, unsafe volume tending to zero, derivative separation by one-coordinate slicing, dyadic approximation of preimages, and denominator avoidance for algebraic independence. The univariate section writes the budgets \(q_i\), \(D\), \(t\) and the tail formula explicitly. The multivariate section says that the same \(D\) and the same tail rules survive, which is true after integrating the one-dimensional preimage bound against transverse volume at most one, but a reader currently has to restore that integration. The gap is expositional.

**Minor 2 — The finite verifier does not AST-scan its own sources (`verify.py`).** Independent AST walks of `calculator.py`, `oracle.py` and `verify.py` found zero floating-point constants, zero `float(...)` calls and zero `assert` statements. The committed replay checks exact rational comparisons, threshold equality, censoring and mutated transcripts, but it does not record the zero-float audit that the isolated review performed.

## Independent mathematical audit

### B1. Rational searches and both finite tests

The logarithm series in \(w=(u-1)/(u+1)\) and the exponential Taylor remainder are the standard rational tails, inverted for negative arguments. For \(F(p)=D_{\mathrm{KL}}(p+e\parallel p)\), a certified bracket \(F'(l)<0<F'(r)\) places the unique minimizer in \((l,r)\). Convexity gives the lower bound \(F(l)+(r-l)F'(l)\) and the upper bound \(F(l)\). Dovetailing code size against precision \(2^{-h}\) accepts only strict inequalities, so equality of logarithms is never an oracle call.

Given rational \((e,\delta)\), continuity and monotonicity of \(I\) produce rational \(d,c,r\) with
\[
I(e)-\delta/2<\log r<I(d)-c.
\]
The mesh \(g=b_0=\lceil 4/(e-d)\rceil\) is the A1 choice. Formula (2) of A1 §3, with \(\lambda=\log r\), is then a rational tail \(A(L)\). The small-base sum uses the weaker exponent \(2d^2\) and the block length \(k_b\), both computable.

For the matching upper test, rational search produces \(p,\tau,u,v,a\) in the A2 order, with \(v=p-3u/2\). The leakage \(\eta=2^{-h}\) is the first dyadic value below both \(\sigma/2\) and a positive rational lower bound for \(\sigma\exp(-(2\lambda+1)/\sigma)\). Then \(K=\lceil 1/(u\eta)\rceil\) is an integer, and \(C=K^2(31+30K)\) dominates A2's \(C_K^*=K^2(31+30\log K)\). The explicit onset
\[
N\ge\max\bigl(3,\,2+\lceil 1/\sigma\rceil,\,1+\lceil 2/(1-\tau)\rceil\bigr)
\]
matches A2 Lemmas 2.2 and 2.4. The passing weight is at most \(s^{-2(N-1)}\), and \(\mu_N\ge w a^{-N}/N\) with \(w=(1-\tau)v/((1+\tau)(1-v))\). The two rational tests
\[
2s^2 L(a/s^2)^L\le w,\qquad \rho=(1+1/L)^3 a/s<1
\]
make the weight at most \(\mu_N/2\) and the Chebyshev sum at most
\[
U(L)=\frac{4C}{w}\frac{L^3(a/s)^L}{1-\rho}.
\]
The comparison \(L>4/\delta\) absorbs the rounding errors \(\log 2/N\) and \(\log 4/N\). The first \(L\) with \(A(L)+U(L)<\beta\) is therefore a computable onset. Off the forbidden events, every range at that length lies between \(\lfloor r^N\rfloor\) and \(2\lceil s^N\rceil\). Rational squeezing transfers the limit to every real tolerance. No unknown asymptotic threshold is used.

### B1. Finite bad sets, padding and digit extraction

Wrap cuts \(j/b^i\) and order cuts \(j/(b^i-b^h)\) freeze floors and ordering. On each open piece the one-sided errors are maxima of affine forms, so threshold cuts against \(e\) are isolated equalities. Evaluation at midpoints and at every cut, with the last tied index for \(\sup F\) and the first for \(-\inf F\), records strict failures, closed passes and zero wraps. Closing a finite union adds only endpoints.

The starting set is a closed dyadic interval \(J\). Row \(i\) receives budget \(q_i=|J|2^{-i-1}\). Unsafe cells for a nonconstant \(R=P/Q\) are those on which interval evaluation of \(Q\) or \(H=P'Q-PQ'\) cannot exclude zero. After subdivision their length is \(<q_i/8\), and the open cover has length \(<q_i/4\). On each remaining cell, \(|R'|\ge m_C>0\) and \(|R|\le T_C\). Pullback of a target set of measure \(\beta\) costs at most \(D\beta\) with
\[
D=1+\sum_C(2T_C+2)/m_C.
\]
The onset uses \(\beta=q_i/(4D)\). Endpoint brackets of width \(<t/(8(n+1))\) and a second outward extension add length \(<t=q_i 2^{-j-3}\) at length \(L_i+j\). The three contributions \(q_i/4+q_i/4+q_i/4\) fit in the row budget. Later tails remain effectively summable.

The compact residual \(F\) then has measure at least \(|J|/2\). For a candidate closed interval the algorithm subtracts the exact merged length of the processed open exclusions, the displayed tails capped by the row budgets, and the later-row budget \(|J|2^{-h-1}\). Capping is sound because both the tail formula and the unused row budget are upper bounds on remaining bad mass. These rational lower bounds converge to \(|F\cap J'|\). Bisection keeps the first half with a strictly positive lower bound. Nested closed intervals shrink to a computable point of \(F\). Denominator avoidance makes that point transcendental, so every finite radix prefix is extracted by refining until the scaled value lies strictly between consecutive integers. There is no endpoint decision and no ambiguous digit trap.

The miniature check at \(N=b=2\), \(e=3/4\) is consistent: extreme discrepancy equals \(\max(y,1-y)\), the left quarter is rejected after padding by \(1/64\), and the next quarter retains length \(15/64\), hence at least \(11/64\) after a future budget \(1/16\).

### B1 stretches. Rational functions and the multivariate field

A rational constant is detected by the coefficient test \(H\equiv 0\) and excluded. Poles and critical points are the finitely many roots of \(Q\) and \(H\), removed by the unsafe-cell search with no real-zero oracle. On a safe cell \(R\) is strictly monotone, so preimages of clipped rational endpoints are computed by bisection, reversing order on decreasing cells. Integer translates from \(-T_C-1\) through \(T_C\) cover every fractional-part representative, including both endpoint copies at a wrap. The mean-value bound converts target measure into source measure with multiplier \(D\). The selected \(x\) therefore makes \(\{R(x)\}\) obey the same four-range law for every nonconstant \(R\in\mathbb Q(t)\), with the same style of computable onset.

The same scheme on \(J\times[0,1]^{\mathbb N}\) enumerates finite-support rational expressions. A nonzero partial \(\partial_k R\) exists for a nonconstant expression and is found by the univariate zero test over the remaining function field. After unsafe boxes are removed, slicing in coordinate \(k\) and integrating transverse volume at most one preserves the multiplier \(D\). Dyadic boxes whose interval image meets the closed target union cover the preimage; uncertain boxes have volume tending to zero because the boundary level sets \(P-cQ=0\) are null. Common dyadic padding keeps the forbidden set open. Nested bisection in order \(1,1,2,1,2,3,\ldots\) produces a uniformly computable sequence. Avoiding zeros of every nonconstant polynomial denominator gives algebraic independence, hence the rate for every nonconstant finite-support rational expression. The construction asserts nothing about joint rectangle discrepancy.

Attempts to break the stretches failed at the same three points: a pole or critical point is excluded by a rational interval test; a vanishing derivative cannot hide on a safe cell; and a rational value of a nonconstant image would satisfy a nonzero polynomial equation, which denominator avoidance forbids.

### B2. Slow growth, multiplicative dependence and separation

Each protection \((a,e,L)\) forbids the open interiors of depth-\(M+k-1\) cylinders on which an A1 grid class exceeds \(p+d\). The charged mass is at most \(C v^{-M}\) with \(C=g^2 k(1+2d^2)\) and \(v^k<1+2d^2\). The remaining-mass lower bound subtracts the exact finite union and the geometric tails, so positive residual measure is semidecidable.

At stage \(j\), \(s=j+2\) and base \(b=2^r\) with \(r>s\). The first base-\(b\) digit is free; digits \(2\) through \(N\) are restricted to \(\{0,\ldots,b/2^s-1\}\). The conditioned measure \(\nu\) has total mass \(2^{-s(N-1)}\) and agrees with Lebesgue measure on depth-\(r\) cells. A depth-\(t\) binary cylinder then has \(\nu\)-mass at most \(2^{-t}2^{st/r}\). A base-\(a\) cylinder of length \(w=a^{-u}\) is covered by dyadic cells of total length at most \(3w\), and \(t\le Au\) for the least \(A\) with \(2^A\ge a\). The comparison \(z^r\ge 2^{sA}\) with \(z=(1+v)/2\) therefore charges that cylinder at most \(3wz^u\) under \(\nu\). Summing marked cylinders gives
\[
3Cz^{k-1}(z/v)^M,
\]
uniformly in the forced length and valid for \(a=2\) and for every earlier power of two. Multiplicative dependence never enters: the estimate is a union bound on cylinders of one protected base, not an independence claim across \(2,4,8,\ldots\).

The finite union \(G\) of still-allowed closed intervals has mass at least \(m\). Whole depth-\(r\) cells inside \(G\) lose at most two cells per component, and \(r\) is large enough that this loss is \(<m/4\). The uniform tail bound then yields \(\nu(F)>m/2\) for every finite forced length. The constrained cylinders therefore meet \(F\) in Lebesgue mass greater than \(2^{-s(N-1)}m/2\). A closed dyadic subinterval of positive certified residual mass is found by dovetailing mesh and cutoff. New protections for bases \(2\le a\le j+1\) at tolerance \(1/(j+1)\) start after \(N\), so the finite bad prefix is already frozen.

The star discrepancy of the forced prefix on \([0,2^{-s})\) is greater than \(1-2^{-j}\). The same stage also enforces \(N>jr\) and \(f(N)>b\), hence \(\log b/N<1/j\) and \(b<f(N)\). For every fixed real \(\epsilon\in(0,1)\), eventually \(1-2^{-j}>\epsilon\), so every range at \(N_j\) is less than \(b_j\). Combined with absolute normality from the recorded protections, this gives \(B_x(N,\epsilon)<f(N)\) infinitely often and \(\liminf N^{-1}\log B_x(N,\epsilon)=0\). Persistent ranges inherit the same upper bounds at every earlier start. Base \(2\) itself remains protected at all intermediate cutoffs after its onset.

A prescribed binary word is imposed as the common open cylinder for this algorithm and for B1. Both outputs are computable and absolutely normal, and their lower exponential rates differ at every fixed tolerance because \(I(\epsilon)>0\). The witness is chosen after the schedule \(f\); it does not diagonalize against every computable divergent schedule.

### B3. Exact calculator and finite labels

`calculator.py` reduces an enclosure only after a common floor, sorts lower and upper endpoints separately, and bounds extreme discrepancy by \(P+Q\) and star discrepancy by \(\max(P,Q)\). `oracle.py` computes modular powers on a common integer scale and maximises directed closed-arc excesses, with star jumps counted strictly before and through each anchor. A singleton closed span has length zero and excess equal to the multiplicity over \(N\), which cannot exceed the true extreme discrepancy. Threshold equality is a pass: a lower bound strictly above \(\epsilon\) certifies failure, and an upper bound at most \(\epsilon\) certifies passage.

Independent reconstruction of \(1/21\) in base two recovered extreme errors \(7/15\), \(5/14\) and \(3/7\) at lengths \(5,6,7\), and star errors \(44/105\), \(13/42\) and \(8/21\). The two engines agreed on wrapping and tied samples including \(1/5\) in base two, \(0\) in base three, \(1/3\) in base three and the repeated de Bruijn word. The certified enclosures of \(\pi\), \(\ln 2\), \(e\) and \(\sqrt{2}\) all have positive width below \(2^{-190}\). The rate bracket for \(I(1/4)\) is the committed pair of width \(10^{-15}\).

The transcript states that \(H_B\) and \(H_S\) are exact finite minima and upper bounds on the infinite persistent ranges. A censored value is written \(\ge 48\) and is never treated as a persistent upper bound. No line of `expected.txt` claims asymptotic normality of any gallery input. The `B1prefix` series uses only the prescribed \(192\) bits. Finite agreement of `LS85-W0` with \(\ln 2\) is labelled as a finite test.

## Isolated replay and audit

`calculator.py`, `oracle.py`, `verify.py`, `figure.json` and `expected.txt` were copied into two fresh temporary directories. In the first directory, `python -I -B verify.py` exited \(0\) with empty stderr and \(2097\) bytes of stdout, SHA-256 `aabc9f2f380c4071bac4e2696a976fe1b797dbcde74d8a9cdfa7adbf252c483f`, matching [expected.txt](../../notes/phase93/Effective/expected.txt) byte for byte. In the second directory, `python -I -B -O verify.py` produced the same status, empty stderr and identical stdout. Both committed files are pure LF. A one-byte mutation of the transcript was rejected with status \(1\). AST walks of the three Python sources found zero floating-point constants, zero `float` calls and zero `assert` nodes. Source SHA-256 values are `a3383d8c17f98ff7d4a9bc8a26f9f1e2a810727a0476d219d5d09fcf2e5f93bd` (`calculator.py`), `5574c9c9c52889e1248c552e1e80723afbe8ba39cebd5af98b8929196b25ea6d` (`oracle.py`), `503e9f27de4536be8d85fa75d86ae5b5b6d31797057170b18fa1acc067491895` (`verify.py`) and `017605e1bc0b58e2cb65cb31715d225f07ce65fe5a0275e77450dafa24933c04` (`figure.json`). These runs certify the finite gallery, the \(4368\) exact comparisons, the equality and censoring controls, and the rejection checks only.

## Scope

The accepted statements are paper proofs about constructed computable witnesses, together with a finite certificate for the range calculator. They do not identify \(\pi\), \(e\), \(\ln 2\) or \(\sqrt{2}\), do not execute the asymptotic B1 search, and do not change any benchmark status. Finite digit statistics remain finite measurements. Cross-model review is not independent human peer review.
