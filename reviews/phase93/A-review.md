# Phase 93 · Independent adversarial review of Packages A1 and A2

Reviewed at base commit `eae4c4b7d33afe429986a3058938a4b71b6d93da`. Reviewer model: `claude-sonnet-5-6`. **Cross-model review is not independent human peer review.** Finite checks, in the packages and in this review, certify only the finite calculations listed. No Lean statement is in scope and nothing here is kernel-verified.

## Verdicts

| Component | Files | Verdict | Blocker | Major | Minor |
| --- | --- | --- | --- | --- | --- |
| A1, passing ranges | `Frontier/README.md`, `verify.py` | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 2 |
| A2, matching upper bound | `Resonance/README.md` §§0–4, §6, `verify.py` | **REVISE** | 0 | 2 | 6 |
| A3, stronger regimes | `Frontier/Shrinking.md`, `Resonance/README.md` §5 | **REVISE** | 1 | 3 | 3 |

**Blocker**: a stated result is false. **Major**: a displayed identity or inequality, a proof step, a certificate claim or an evidence label is false or unsupported and must be corrected before integration, while the headline theorem survives. **Minor**: a local domain, constant or missing detail with an immediate repair.

**What can be relied on.** For Lebesgue-almost every $x$, simultaneously for all real $\epsilon\in(0,1)$, all four ranges satisfy $N^{-1}\log R(N,\epsilon)\to I(\epsilon)$: the lower bound is A1 §3 and the upper bound is A2 Theorem 4.1. I found no flaw in either proof. `Shrinking.md` and Theorems 5.1(1) and 5.3 also stand. The Blocker is an illustrative example in Proposition 5.2(3).

## 1. The rate function

| Check | Result |
| --- | --- |
| $f'$, $f''$, endpoint limits $+\infty$ and $-\log(1-\epsilon)$, unique minimizer | Confirmed in both packages. |
| Midpoint refutation: $f'((1-\epsilon)/2)<0$, so $p_*>(1-\epsilon)/2$ | Confirmed. A2 adds $p_*<\min(1/2,1-\epsilon)$, also correct. |
| Parametric formula | A1 states it and it is correct in both directions. A2 states no parametric formula, only $I'=\epsilon/(p_*(1-p_*))$, which is the same parameter. |
| Strict convexity of $f$ in $p$ and of $I$ | Confirmed. The Hessian identity in A1 is exact. |
| Series | Recomputed by a separate exact inversion: $I=2\epsilon^2+\tfrac49\epsilon^4+\tfrac{32}{135}\epsilon^6+\tfrac{7072}{42525}\epsilon^8+\tfrac{153088}{1148175}\epsilon^{10}+\dots$ and $p_*=\tfrac12-\tfrac13\epsilon-\tfrac{8}{135}\epsilon^3-\dots$. |
| Consistency with the blind reviews | A-blind-2's $t\coth t$ form is A1's formula with A1's parameter equal to twice A-blind-2's. A-blind-1 has the same definition and leading term. |

One slip outside the reviewed packages: A-blind-1 line 65 says $B_x(N,\epsilon)$ is *nonincreasing* in $\epsilon$. It is nondecreasing. Neither package repeats the error.

## 2. A1

The following were challenged and hold.

- **Half-open circle.** $[s,s+\ell)$ and $[s+\ell,s+1)$ partition the circle for every $s$, including at sample points, so the two excesses cancel. Hence $D_N$ is the supremum of positive excess over arcs, with no factor two.
- **Witness.** At $x=1/21$, $\epsilon=5/14$, exact recomputation gives star errors $44/105$ and $8/21$ in base 2 at lengths 5 and 7, and at length 6 the triples $(5/14,13/42,4/7)$ and $(13/42,11/42,10/21)$. Both ranges read $1,3,1$.
- **Suprema over bases.** $\sup_bD_N=1$ and $\sup_bD_N^*=\max(t,1-t,1-1/N)$, $t=\{x\}$: all four upper cases and both clustering lower bounds check, for rational and irrational $x$, including $N=1$ and $t=0$. This agrees with the upper bound in A-blind-1 Proposition 2.4.
- **Lower rate.** The grid cover, the probability bound $p\le\ell+\epsilon-d<1$, the residue classes, inequality (1), the passage to every $M\ge N$, and the squeezing from below over real $\epsilon$ and $\lambda$ are correct. No cross-base independence is used.
- **Block tail for Package B.** Formula (2) follows from $e^{-u}\le(1+u)^{-1}$ and the count of at most $k_b$ lengths per floor value. All quantities are computable from rationals, and the forbidden-block tests depend on finitely many digits.

**`Shrinking.md`** (counted under A3). The large-base union, the two maximal inequalities (4) and (5), the dyadic chaining in digit level, the summability over bases and epochs, the frozen and moving passage, the non-monotone example $n_{j+1}=n_j^2$ and the base-two obstruction are all correct. Estimate (3) keeps the leading coefficient of $\log b$ that the sharp rate needs. The hypothesis $s_N/\log\log N\to\infty$ is used where stated. No finding.

**A1 findings.**

- **m1.** `verify.py:192` checks `Q(2, 8*10**9)*2 == tiny/2`, an arithmetic tautology. It does not exercise the grid at a small tolerance. Remove it or replace it by a cover check with a small $\epsilon-d$.
- **m2.** `rejects` accepts any `ValueError`. I confirmed that all six mutations currently fail for the intended reason; pinning the labels, as A2 does, would keep it so.

## 3. A2

The following were challenged and hold.

- **Lemma 2.1.** The trapezoid integrates to $p-\tfrac32\delta$, convolution preserves the mean for every $K$, and for $t\in\{0\}\cup[p,1)$ only $|u|\ge\delta/2$ contributes, giving $f(t)\le(1/\delta-1)/(K+1)<1/((K+1)\delta)$.
- **Parameter order.** $(\epsilon,\lambda)\to p\to(\tau,\delta)\to\sigma\to\eta\to K$ is acyclic and independent of $N$.
- **Lemmas 2.2–2.4.** Multilinearity keeps each frequency in $[-K,K]$; the passing-base bound $W_b\le e^{2\lambda}e^{-2\lambda N}$, including the slack for omitting $n=0$, is correct; $\mathbb E W_b=\alpha_0$ for $b\ge K+1$; frequencies are orthonormal for $b\ge2K+1$; both binomial lower bounds are correct.
- **Theorem 3.1.** Zero rows are excluded; the top coefficients have opposite signs; the empty tails at $i=1$, $j=1$ and $i=j=1$ cause no problem; non-primitive pairs imply the primitive inequality; the log-interval has length $16\theta/(3j)$; and the sum gives $K^2(N-1)^2+30K^2(1+\log K)(N-1)(1+\log(N-1))\le C_K^*N^2$.
- **Theorem 4.1.** Exact zero covariance off the resonant set, $0\le W_bW_c\le W_b$ on it (cost $\mu_N$, not 1), Chebyshev ratio $C_K^*N^2/(H_N\mu_N)$, $H_N\mu_N\ge e^{\Delta N/3}$, the factor two of the shell, and the squeezing **from above** over rationals are all correct. The bound is for the largest of the four ranges, so it holds for all of them.

### A2 findings

**Major 1. The $n=0$ covariance identity is false** (lines 296–298, repeated in §6 item 5 and rejected route 3). It is claimed for *every* non-resonant pair with $b,c\ge K+1$. Take $K=1$, $f=(1+\cos2\pi t)/2$, $N=2$, $m_N=1$, $(b,c)=(7,8)$. The pair is non-resonant in the sense of §3, but $1+7-8=0$. Here $\mathrm{Cov}(\widetilde W_7,\widetilde W_8)=0$, while the formula predicts $1/32$. The pair $(5,7)$ at $N=2$ gives $5/128$, and $(7,9)$ at $N=4$, $m_N=2$, gives $37/2048$ against $9/512$. The identity needs the stronger condition that $\sum h_ib^i+\sum k_jc^j\notin[-2K,2K]$ for all $(h,k)\ne(0,0)$.

The stated asymptotic constant is also wrong. $\Pr(\mathrm{Bin}(N-1,\tilde p)=m_N-1)/\mathbb E[\widetilde W_b]$ tends to $(\tau-\tilde p)/(\tilde p(1-\tilde p))$, not $(\tau-\tilde p)/(\tau(1-\tilde p))$. At $\tau=0.7$, $\tilde p=0.3$ the exact ratio at $N=1601$ is $1.903$; the two expressions are $1.905$ and $0.816$.

The qualitative point, that keeping $n=0$ defeats the second moment, is plausible: pairs with a relation with a small nonzero constant should be sparse. That needs a sentence of proof or a weaker statement. Theorem 4.1 does not use this box.

**Major 2. The verifier certifies less than §6 says.**

- `verify.py:169–176`: the untapered values are assigned the literal `Fraction(1, 2)` and then compared with `1/2`. No kernel or indicator is evaluated. The corresponding "rejected corruption" compares the literal $1/2\le1/4$. The mathematical statement is true; it is not checked.
- `verify.py:593`: the "CLI guard" corruption calls `check(False, …)` directly and never touches the guard. Two of the nine rejections are therefore empty.
- `verify.py:445–446`: the second disjunct of the asymmetric-witness test is the constant `True`. Replacing `(3, 2)` by `(99, 99)` still exits 0.
- §6 item 4 lists $H=4..10$, $6..12$, $8..12$, $10..14$. The configurations are $H\in\{4,6,9\}$, $\{6,8,11\}$, $\{8,10\}$, $\{10\}$: nine shells.
- `verify.py:426` tests against $K^2(31+30(K-1))N^2$, which is weaker than $C_K^*N^2$. No shell has more than 11 bases, so no partner bound of this size can be tested at all.
- `verify.py:349–357` stops at the first relation of each pair and keeps one vector per frequency, so opposite leading signs are sampled, not verified for every relation.
- §6 item 5 claims the positive covariance "across all non-resonant pairs". One pair, $(5,7)$ at $N=3$, is computed, and the general claim is false (Major 1).

**Minor.**

- **m1.** Lemma 2.3(3), lines 305–307: the proof does not work for $K\ge2$, since lower harmonics can cancel the top one. With $f=\tfrac12+\tfrac{200}{999}\cos2\pi t-\tfrac{20}{999}\cos4\pi t$ one has $\mathbb E[f(2x)^2f(4x)]=\mathbb E[f(2x)^2]\,\mathbb E[f(4x)]$ exactly. The statement is still true: for large $m$ the weight $f^m/\int f^m$ concentrates on the finitely many maxima of $f$, so independence would force the atomless law of $f(U)$ to be finitely supported.
- **m2.** Lemma 2.3(2) "if and only if" needs $N\ge3$: at $N=2$ the map $h_1\mapsto h_1b$ is injective for every $b$. The parenthesis in 2.3(1) likewise needs $N\ge3$ and should say the identity *can* fail.
- **m3.** Proposition 1.1(4): $p_*=\tfrac12-\tfrac13\epsilon+O(\epsilon^3)$ is true but the proof gives no regularity of $p_*$ at $\epsilon=0$, where $f\equiv0$ is degenerate. Compactness of $(p_*-\tfrac12)/\epsilon$ justifies the expansion of $I$, not this error term. A1's analytic parametric formula supplies it.
- **m4.** Theorem 3.1(4), refinement: the statement has width $1+2\log2/\lambda+2(\log K+1)/(\lambda N)$, the proof $2\log2/\lambda+2(\log K+3)/(\lambda N)$. Neither is used later.
- **m5.** There is no finite control of the binomial thresholds of Lemma 2.4, which dispatch §A2 item 5 asks for.
- **m6.** Line 209: for $p>1/2$ the untapered endpoint value is $1/2+O(1/K)$, not $1/2-O(1/K)$.

## 4. A3, Resonance §5

Theorem 5.1(1) holds for each fixed sequence: I checked $\tau_N,\delta_N,\sigma_N,\eta_N$, the divergence bound $(1+\tfrac35\kappa_N)I(\epsilon_N)$ (also numerically), $K_N\ll N/\log N$, and summability. Theorem 5.3 holds: discarding $\lfloor\log N\rfloor$ iterates, the frequency bound $\tfrac12b^{N_0}$, the cutoff $\Lambda_N$, the reduction of near-resonances to Theorem 3.1 with $2K$ in the tail, and the variance are correct. Proposition 5.2(2) and the first two bullets of 5.2(3) are correct, the lower halves by `Shrinking.md`.

### Blocker. The sparse example in Proposition 5.2(3) is false (line 532)

The text takes $\epsilon_M=\sqrt{(\log\log M)/(4M)}$ along $M_k=2^{2^k}$ and concludes that $B_x(M_k,\epsilon_{M_k})=1$ for infinitely many $k$ a.e., hence $\widetilde B^*_x\equiv1$. The law of the iterated logarithm is a statement about **all** lengths. It does not survive restriction to so sparse a sequence, and base 2 in fact passes at every large $M_k$.

*Proof.* Put $\epsilon=\epsilon_M$, $\ell=\log\log M$, $R=\lceil\log_2(64/\epsilon)\rceil$. Every $[0,v)$ is at most one dyadic cell of each level $r\le R$ plus a remainder inside a level-$R$ cell. If $\Delta_r$ is the largest absolute excess over level-$r$ cells, then
$$D_M(x;2)\le 2D_M^*(x;2)\le 2\Big(\sum_{r\le R}\Delta_r+\Delta_R+2^{-R}\Big).$$
With $t_r=\epsilon/(8r^2)$, the events $\Delta_r\le t_r$ for all $r\le R$ give $D_M\le\epsilon$. A level-$r$ cell indicator along the orbit is independent within each residue class modulo $r$, and each class has at least $M/(2r)$ terms. Bernstein's inequality gives
$$\Pr(\Delta_r>t_r)\le 2r\,2^r\exp\Big(-\frac{Mt_r^2}{4r(2^{-r}+t_r/3)}\Big).$$
If $2^{-r}\ge t_r/3$ the exponent is at least $\ell\,2^r/(2048r^5)$, which is bounded below by $c\,\ell\,(1+r)$ for an absolute $c>0$. Otherwise it is at least $3M\epsilon/(64r^3)$, of size $\sqrt{M\ell}/(\log M)^3$ or more. Summing over $r\le R$, the failure probability is at most $C(\log M)^{-c'}$ for some $c'>0$ and all large $M$. Since $\log M_k=2^k\log2$, this is summable. ∎

The same holds in every fixed base, so $B_x(M_k,\epsilon_{M_k})\to\infty$ and $\widetilde B^*_x(N)\to\infty$, the opposite of the claim.

**Repair.** Take $\epsilon_{M_k}=1/(4\sqrt{M_k})$. The independent increments of the base-two digit count over $(M_{k-1},M_k]$ exceed $\sqrt{M_k}/2$ infinitely often by the second Borel–Cantelli lemma, and the earlier part is $o(\sqrt{M_k})$. Then base 2 does fail infinitely often and $\widetilde B^*_x\equiv1$. This example has $\omega_{M_k}\to0$. It cannot be made with $N\epsilon_N^2/\log\log N\to\infty$, by `Shrinking.md`.

### A3 findings

**Major 1. Proposition 5.4(2), the inequality $D_N^*\ge1-1/N$ on $[0,2^{-N})$ is false** (line 624). At $x=0.99\cdot2^{-N}$ the exact star error is $0.676$ for $N=10$, $0.788$ for $N=20$ and $0.889$ for $N=50$. The obstruction survives: for $x<2^{-(N+k)}$ with $2^{-k}<1-\epsilon$ all $N$ points lie below $2^{-k}$, so $D_N^*\ge1-2^{-k}>\epsilon$, on a set of $\mu_\gamma$-measure $\gg_{\epsilon,\gamma}2^{-\gamma N}$. Also say that $\mu_\gamma$ is absolutely continuous, so A1's almost-everywhere lower bound does hold for it. It obstructs the single-base tail method only, not the conclusion.

**Major 2. Theorem 5.1(2), the small-base argument does not close as written** (line 524).

1. The bound $N\epsilon_N^2/2150$ is false. The denominator contains $128r^52^{-r}$, which exceeds 2150 for $3\le r\le15$ and reaches $16807$ at $r=7$.
2. The remainder $[v^{(R_N)},v)$ is listed in the decomposition and never bounded.
3. The decomposition controls $D^*_N$, while $B_x$ and $B_x^*$ use $D_N$. The step $D_N\le2D_N^*$ and the required total $D_N^*\le\epsilon_N/2$ are not stated.

The conclusion is true. The shortest repair deletes the argument and cites (3) of `Shrinking.md`, whose range $s_N/\log\log N\to\infty$ contains $\omega_N\to\infty$.

**Major 3. Proposition 5.2(1) is not proved** (line 527). It asserts that $\log B_x(N,\epsilon_N)\sim2N\epsilon_N^2$ "breaks down" at $\epsilon_N=c\sqrt{\log N/N}$. The only support is that polynomial prefactors spoil this method's estimates. That is a limitation of the proof, not a statement about $B_x$. Relabel it `Open` or a heuristic, or prove a failure.

**Minor.**

- **m1.** Line 515: $N\sigma_N\ge\tfrac12\sqrt{\omega_NN\log N}$ is false by a factor $\sqrt{\omega_N}$ when $\kappa_N=8\omega_N^{-1/2}$. The correct bound $N\sigma_N\ge\tfrac12\sqrt{N\log N}$ still gives what is needed.
- **m2.** Proposition 5.4(1) is a one-sentence sketch (no majorizing test, choice of $K$ or meaning of the $o(1)$ is given) but sits under `Paper proof`.
- **m3.** Line 553: Mosquera–Shmerkin Theorem 3.1 requires $F\in C^2(\mathbb R)$ with $F''>0$ (checked in the published PDF). $\sqrt{1+y}$ is concave and $1/(1+y)$ is not $C^2$ on $\mathbb R$. State the reflection and extension, or cite the paragraph in [`Sources/README.md`](../../notes/phase93/Sources/README.md) that does it.

## 5. Replays and code audit

Both verifiers were run from clean temporary directories under `python -I -B` and `python -I -B -O`, on Windows (Python 3.13.13) and on Hail (Python 3.14.4). All eight runs exited 0 with empty stderr and stdout byte-identical to `expected.txt`.

| Package | `expected.txt` | SHA-256 | `verify.py` SHA-256 |
| --- | --- | --- | --- |
| Frontier | 647 B | `e479760ef1237990fd0c7564ed5958019e1b69c0ca4781fe78c91b73db08d2ea` | `91d05adc36b7fe0a2bc553bb1a2b5b7a85edaa060b36dd12f367e94cb66e5f70` |
| Resonance | 609 B | `fd18522efc1d6a663ca198f5ee716123bfc827d72ff2e3481ad47b8fae0cd1cc` | `e0e8054a9d8130bf95c7e3bbd988b87ac77167072156e2e62e2e0e40e262fb8a` |

- **AST and runtime audit (both).** No `float` or `complex` constants or names and no `assert`. Every `BinOp`, `UnaryOp` and call result was additionally wrapped in a guard and the programs rerun: no float was produced (about $3.96\times10^6$ and $3.46\times10^5$ guarded values) and the output was unchanged. Frontier has no self-audit of its own.
- **Corrupted input.** Frontier rejects a transcript with one flipped bit and a CRLF copy. Resonance takes no transcript and rejects an extra argument. Single-constant mutations of the series, bracket, witness, grid, midpoint, Parseval, covariance and resonance checks each fail with the matching label. The exception is the vacuous disjunct in A2 Major 2.
- All nine package files are LF in the index and the working tree.

## 6. Integration notes (not counted)

- The two packages name the star ranges differently ($S$, $S^*$ and $B^{\mathrm{star}}$, $B^{\mathrm{star},*}$). Neither states the combined two-sided theorem; integration should state it once with one notation.
- Neither route proves or needs A-blind-1's Lemma J.
- The limits are metric. They give no rate for a named constant, a selected computable number or a singular image; the lower bound for the Cantor images stays `Open`.
