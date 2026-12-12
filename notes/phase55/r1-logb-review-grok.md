# R1-LogB-Grok · Adversarial review of W1-LogB

**Verdict: Accept.**

Reviewed [notes/phase55/w1-log-remainder-astra.md](C:/Users/chaos/MathematicsResearch/notes/phase55/w1-log-remainder-astra.md) and [scripts/phase55_w1_log_rem_astra.py](C:/Users/chaos/MathematicsResearch/scripts/phase55_w1_log_rem_astra.py) on `research/phase-55-classical-recurrence-and-discrepancy`. No Critical, Major, or Minor findings. One optional Nit is recorded below and does not affect the argument or the certificate. This cross-provider AI review is not independent human peer review.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

The atanh sentence in §5 says each odd summand is rounded down and that the geometric tail costs two scale units. The stored upper endpoint is the floored sum, plus one unit per retained summand, plus two. Both pieces are exact, and the digit prefix is unchanged if the per-term slack is included. The sentence does not say the upper endpoint is only two units above the floor sum.

## 1. Paired discrepancy

`sampleDisc_paired` in [NormalityChecker/SharpTranslation.lean](C:/Users/chaos/MathematicsResearch/NormalityChecker/SharpTranslation.lean) states that if \(q_n\equiv p_n\pm r_n\pmod 1\) and all three samples lie in \([0,1)\), then \(D_N(q)\le D_N(p)+1-D_N(r)\) for every \(N>0\). Extreme discrepancy is the supremum of absolute interval deviations on half-open subintervals of \([0,1]\); wrapping arcs are controlled by `arc_le` and positive excess by `interval_eq_arc_excess`.

Take \(p_n=T^nS\), \(q_n=T^nx\), \(r_n=T^nR\) and sign \(+1\). Then \(x=S+R\) gives \(q_n\equiv p_n+r_n\pmod 1\), so
\[
D_N(x)+D_N(R)\le 1+D_N(S).
\]
That finite inequality is the kernel theorem applied to these three orbits. Labeling it **Kernel-verified**, and labeling the limit consequences **Paper proof**, matches the file. No new Lean declaration is claimed.

If \(D_N(S)\to 0\), pass to a subsequence with \(D_{N_k}(R)\to D^+(R)\). The unrestricted liminf satisfies \(D^-(x)\le 1-D^+(R)\). For the other side, \(D_N(R)>D^-(R)-\varepsilon\) eventually, so \(D^+(x)\le 1-D^-(R)\). Therefore \(D^+(R;4)>0\) forces \(D^-(\ln 2;4)<1\), and \(D^-(R;4)>0\) forces \(D^+(\ln 2;4)<1\). The same comparison with any base-4 normal core in place of \(S\) is the kernel inequality plus \(D_N(S')\to 0\).

A cylinder error \(\eta\) is already a discrepancy lower bound, so the same subtraction gives the gap \(\eta\). For a Fourier coefficient of size \(\eta\) at frequency \(h\neq 0\), rotate the average of the cosine to be at least \(\eta\). The layer-cake identity
\[
\cos\psi=\int_{-1}^{1}\mathbf 1_{\cos\psi>s}\,ds-1
\]
integrates to at least \(\eta\). Each superlevel set is a union of at most \(|h|\) arcs, each with error at most \(D_N\), and the integral runs over an interval of length 2. Hence \(D_N\ge\eta/(2|h|)\), which is the factor in the note. The window transfer \(H\eta/(2M+H)\) is the sharp split of a centered-count difference between the two endpoints: if both prefix errors were smaller, the triangle inequality could not produce a window error of size \(H\eta\).

## 2. The constant \(3/16\) and the three fixed points

The four labels are a permutation of \(\{0,1,2,3\}\) for every irrational value of the core. If \(12s_n\in\mathbb Z\), then \(S\) would be rational. Off those endpoints the unused label is \(b_n\); on them it is \(b_n-1\bmod 4\). Both the algebraic description and the endpoint convention were checked on every multiple of \(1/12\), \(1/24\), \(1/36\), \(1/48\), \(1/60\), and \(1/840\). The verifier's 12 open cells and 12 endpoints are the right finite partition.

For (1), fix \(\delta>1-D_N(x)\). The case \(\delta\ge 3/16\) is trivial because \((16/3)\delta\ge 1\). If \(\delta<3/16\), some arc of length \(\ell<\delta\) has mass \(p>1-\delta+\ell>13/16\). For \(N\ge 2\) that forces two orbit-consecutive samples into the arc. Their lifts determine an integer \(k=4v-w\). The admissible range of \(k\) has length \(5\ell<15/16<1\), so \(k\) is unique, and \(t=k/3\) is one of \(0,1/3,2/3\). The hull of the arc and \(t\) has length at most \(4\ell/3<1/4\). A mismatch with that fixed point puts the core sample in one of four arcs of that length, costing \(16\ell/3+4D_N(S)\). Adding the complementary mass \(1-p<\delta-\ell\) and using \(\ell<\delta\) produces
\[
m_N\le\tfrac{16}{3}(1-D_N(x))+4D_N(S).
\]
The raw-digit enlargement contributes \(K/N+8\sup_{n\ge K}|\xi_n|\), which is \(o(1)\) after \(N\to\infty\) and then \(K\to\infty\). Inverting (1) along a subsequence that realizes upper density \(c\) of the fourth label, and using \(C_N\le m_N\) together with \(D_N(S)\to 0\), gives
\[
D^-(\ln 2;4)\le 1-3c/16.
\]
Positive lower density \(c\) gives the same bound for \(D^+\). Both pass to raw hits because the \(o(1)\) term disappears in the limit. The shift-\(i=2n\) interval (4) is exactly the raw fourth-label hit at that index: \(\lfloor 4V_i/D_i\rfloor=b_n\), with \(b_n\) read from the exact head at cutoff \(i+2\). Upper density in (3) or in (4) is sufficient for the displayed bound. It is not necessary, and the run-length example correctly shows why.

The three-point equivalence (2) has the right quantifiers. Matching \(L\) digits cancels \(s_n\) and pins \(T^nx\) within \(4^{-L}\) of \(t_j\), so \(E_{j,N}\to 0\) along a prefix sequence forces \(D_N(x)\to 1\) along that sequence. Thus \(D^+<1\) if and only if \(\liminf m_N>0\), and \(D^-<1\) if and only if \(\limsup m_N>0\). For the separation into three sequences, the match sets are disjoint. If \(\limsup m_N<1/2\), then eventually one mismatch stays below \(1/2-\varepsilon\) and the other two stay above \(1/2+\varepsilon\). Each \(E_{j,N}\) moves by at most \(1/(N+1)\), so the minimizing label freezes and \(\limsup m_N=\eta_*\). In every case
\[
\min(\tfrac12,\eta_*)\le\limsup m_N\le\eta_*,
\]
so \(\limsup m_N>0\) if and only if every individual \(\limsup E_{j,N}>0\). Different unbounded prefix sequences, one per fixed point, are necessary and sufficient for the weaker target \(D^-<1\). A common positive lower bound on all three, for every large prefix, is necessary and sufficient for \(D^+<1\). The raw-digit form of the converse charges each true mismatch to a raw mismatch within \(L\) steps or to an \(\{0,3\}^L\) block of the uniform predictor. The resulting factor \(L+1\) is immaterial: fix \(L\), let the raw mismatch tend to 0, then let \(L\to\infty\).

The Taylor head at \(k=2n+2\) satisfies \(0<2^kR-(H_k-G_k)<1/(k+1)\). The test \((k+1)(D-[B]_D)\ge D\) includes equality because the tail inequality is strict, and the positive tail crosses at most one digit boundary. The formulas
\[
b_n=[\lfloor 3G_k\rfloor]_4,\qquad a_{j,n}=[\lceil 2^kj/3-G_k\rceil-1]_4
\]
match the greedy digits: the omitted tail is smaller than the lattice step \(1/q\), and \(3/q\) for the mirror, so it decrements a floor only on an integer boundary. On 128 successive even cutoffs these closed forms agreed with an independent digit stream of \(j/3-S\) and of \(3S\). The two-step identity for \(H^R_{i+2}\) is correct because \(i+2\) is even and therefore never a power of 3. A free residue class modulo a proper divisor \(M\mid D_i\) has \(L=D_i/M\) lifts, and each cell of (4) contains \(\lfloor L/4\rfloor\) or \(\lceil L/4\rceil\) of them. For \(L\ge 4\) every label survives. That obstruction is sharp for a single unconstrained index.

## 3. The transcendental control

The construction does what §4 claims, including against every normal core, not merely almost every core.

The blocks of length \(j+2\) ending at \(n_j=F_{2j}\) are disjoint for all large \(j\) because \(F_{2j+2}-F_{2j}=F_{2j+1}\) grows faster than \(j\). Every fixed word sits inside every sufficiently late copy of the Champernowne prefix, so the number is disjunctive, with \(\gg_w\log N\) occurrences. Nonzero positions through \(N\) number \(O((\log N)^2)\). For each fixed \(L\), all but \(O(L(\log N)^2)\) windows of length \(L\) are zero, so \(T^ny\to 0\) in density and \(D_N(y)\to 1\). Any prescribed finite prefix can be written first; a finite zero gap pushes the blocks past it. Finite strict enclosures satisfied by \(\ln 2\) survive that prefix because they are open conditions.

The truncation at \(n_j\) is reduced because its last digit is 1. The following tail is at least \(4^{-n_{j+1}}\) and at most \(4^{j+3-n_{j+1}}\), the latter by replacing every later digit with 3. Since \(n_{j+1}/n_j\to\rho=(3+\sqrt5)/2\) and \(4^{j}=q_j^{o(1)}\),
\[
\bigl|y-p_j/q_j\bigr|=q_j^{-\rho+o(1)}.
\]
That is the lower bound \(\mu(y)\ge\rho\). For the upper bound, take \(\varepsilon>0\) and the least \(j\) with \(q_j^{\rho-1-\varepsilon}\ge 2q\). For large \(q\), \(n_j/n_{j-1}<\rho+\varepsilon\), so \(q_j<(2q)^{(\rho+\varepsilon)/(\rho-1-\varepsilon)}\) and the tail is at most \(1/(2qq_j)\). A different fraction is then at least \(1/(2qq_j)\) away from \(y\). The resulting exponent is
\[
1+\frac{\rho+\varepsilon}{\rho-1-\varepsilon}=\frac{\rho(\rho-1)}{\rho-1-\varepsilon},
\]
which decreases to \(\rho\) as \(\varepsilon\downarrow 0\), using \(\rho(\rho-1)=2\rho-1\). The truncation itself is kept out of the exponent \(\rho+\varepsilon\) by the tail lower bound \(q_j^{-n_{j+1}/n_j}\). Thus \(\mu(y)=\rho\) from both sides. Unbounded zero gaps and infinitely many terminal ones exclude a periodic expansion, so \(y\) is irrational.

Distinct binary choices of \(e_j\) produce distinct reals: the expansion is not eventually 0 or eventually 3, so it is not one of the two expansions of a finite base-4 rational. There are continuum many such \(y\) and only countably many algebraic reals, so all but countably many are transcendental. Every one of those transcendentals keeps the prefix, the disjunctiveness, \(\mu=\rho\), and \(D_N\to 1\). The countability argument is the proof actually written. It is sufficient for the existence claim. Roth's theorem would say more — every irrational with \(\mu>2\) is transcendental, so every choice of \(e_j\) works — but the note does not need that and does not assert it.

Normality of every remainder is not a measure-zero statement and does not fail for a correlated core. For an arbitrary base-4 normal \(S'\),
\[
D_N(y)+D_N(y-S')\le 1+D_N(S').
\]
The right side forces \(D_N(y-S')\to 0\) as soon as \(D_N(y)\to 1\). The inequality is pointwise for the three orbits. Dependence between \(y\) and \(S'\) does not enter. Equidistribution of \(\{4^n(y-S')\}\) is base-4 normality. The zero-density set of nonzero digits is what forces \(D_N(y)\to 1\); the same concentration is what makes every normal-core remainder normal. The metric argument in the other direction is also right: squared \(L^2\) norm \(1/N\), summable Chebyshev bounds on square prefixes, and vanishing relative gaps give, for almost every \(y\), normality of \(y\) and of \(y-S'\) for each core in a fixed countable family. Those two constructions show that the complete list of normal remainder marginals is compatible with both \(D_N\to 0\) and \(D_N\to 1\). The control \(y=0\) is the simple case of the same paired bound: the first label matches everywhere and the discrepancy is identically 1. The comparison \(\rho<3.57455391\) is only an external inequality against the repository's standing citation of Marcovecchio, Theorem 1.1. It is not an input to the discrepancy equivalences.

The off-diagonal Fourier calculation for the shear \((U,V,t_j-U)\) is correct, and the diagonal coefficients \((h,0,h)\) reduce to the ordinary Fourier averages of \(T^ny\) for every finite prefix. Vanishing of the off-diagonal coefficients does not decide between the two endpoints.

## 4. Replay and the finite counts

Both commands were run from the repository root with Python 3.13.13 on Windows AMD64:

```text
python -I -B scripts/phase55_w1_log_rem_astra.py
python -I -B -O scripts/phase55_w1_log_rem_astra.py
```

Each exited 0 with empty stderr. The stdout streams were byte-identical: 1120 bytes, LF endings, SHA-256 `69868c09e7f7c14eaaca0b079a84a5b2737290759fee211b0d447359abeed910`. The script SHA-256 is `351448fd80259e211736d5358ffe01a929e23221010231d59207c72221ac74fa`. Both digests are the digests printed in the note. This review did not open a Hail session; the published stdout digest is the digest of this source.

An independent AST walk of the same bytes found no `ast.Assert`, `ast.Div`, `ast.Pow`, float or complex literal, and no use of the names `float`, `complex`, `eval`, `exec`, `__import__`, or `pow`. Floor division and `math.lcm` are exact and were correctly left allowed.

A separate integer enclosure, using the odd arctanh series for \(\ln 2\) and a direct Stoneham tail rather than the lane recurrence, reproduced the \(R_{\{3\}}\) digit counts \((1037,985,1055,1019)\), the signed digit-1 errors \(1/128\), \(-7/512\), \(-39/4096\), the grid discrepancies \(17/256\), \(33/1024\), \(13/1024\), and the label counts \((993,1074,997,1032)\). Against those digits, an independent numerator recurrence on all 4096 indices reproduced the stable/actual/possible counts \(1031/1032/1033\), the raw counts \((994,1073,997,1032)\) at cutoff \(2n+2\), and \((996,1072,994,1034)\) at index \(2n\). The \(1032/4096\) and \(1031\) figures sit in §5, whose first sentence restricts every figure there to the stated finite samples, and the note says explicitly that no positive asymptotic bias is established. They are **Finite certificate** only.

## 5. Labels

| Claim | Label in the note | Assessment |
| --- | --- | --- |
| Finite paired inequality | Kernel-verified | Matches `sampleDisc_paired` |
| Asymptotic gap, (1), (2), Taylor intervals, clocks, and the control | Paper proof | Appropriate |
| Cylinder or Fourier hypotheses, and positive density in (3) or (4) | Conditional | These are implications, not theorems about \(\ln 2\) |
| Prefix counts, grids, \(1031/1032/1033\) | Finite certificate | No limiting bias is drawn |
| Marcovecchio comparison | External input | Comparison only |
| Single-constant gaps \(D^\pm(\ln 2;4)<1\) | Open | Still open |

The note already states that author self-review and cross-model review are not independent human peer review.
