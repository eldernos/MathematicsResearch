# Phase 95 Package D focused sign-off

**ACCEPT — 0 Blockers, 0 Majors, 0 Minors.** All six remaining findings in the [recheck](D-recheck.md) are closed. Its three original Blocker closures stand. This pass covers the six repairs and their immediate dependencies.

Reviewed base `ed020695162e558ae022dcada6d7e14ae8bfb757` in a clean checkout. I read the full Critical diff from `7de6dac5de0cbe69e75e6627c858143af29c1f18`. Only the [note](../../notes/phase95/Critical/README.md) changed there. D and V below refer to lines of that note and its [verifier](../../notes/phase95/Critical/verify.py) at the reviewed base.

## Paper proof

**R1 passed (D542–552, D581–597).** Fix $0<\varepsilon<1$ and write $I=I(\varepsilon)$. With D590's cut $\delta=\min((\varepsilon-d)/2,\eta/(4I))$, the remaining grid slack is at least $(\varepsilon-d)/2$. Thus the specified uncapped grid has $g\asymp_\varepsilon 1/\eta$. This grid condition matters because $\delta\asymp\eta$ alone would allow near cancellation. Near zero the optimal weight is $O_\varepsilon(g^{1-d})$ against a fixed margin. Elsewhere the weight is bounded and $I(d)-\rho\ge\eta/8$. Consequently $w/\Delta=O_\varepsilon(1/\eta)$ throughout. A sufficiently small multiple of $\eta$ for the extension and a sufficiently large multiple of $\eta^{-2}$ for the degree meet both inequalities in [A1 Lemma 3](../../notes/phase94/Fourier/Lower/README.md#3-one-grid-and-positive-trigonometric-majorants). The capped construction gives bounded weights even on finer grids. In A1 §6, $L\asymp_\varepsilon\eta^{-1/2}$ and $T_0$ is fixed. Substituting the two chosen budgets in $L(2(T_0+1)\log C+5)$ gives

| Budget | Order of the sufficient constant |
| --- | --- |
| Uncapped, $2K+1$ | $\Theta_\varepsilon(\eta^{-1/2}\log(1/\eta))$ |
| Boundary-capped, $C_0\log(e^2/\eta)$ | $\Theta_\varepsilon(\eta^{-1/2}\log\log(1/\eta))$ |

These orders describe specified budgets. They impose no optimality claim on the underlying decay law.

**R2 passed (D531–533, D550–552, D592–597).** At $p=1/g$, the uncapped peak grows at least as a constant times $g^{1-\varepsilon}$. Positivity bounds each coefficient by the mean below one, ruling out bounded degree. Compact interior sets separated from the optimizer have uniform slack and bounded weights. The two fixed boundary tilts extend those bounds to all retained lengths separated from the optimizer, since the extension need only fit the complementary length.

At the rounded optimizer the caps are inactive, $w\asymp_\varepsilon1$ and the mean margin is $O_\varepsilon(\eta)$ by stationarity and $\rho>I-\eta$. Hence $2v+1/(2(k+1)v)=O_\varepsilon(\eta)$ forces $v=O_\varepsilon(\eta)$ and $k=\Omega_\varepsilon(\eta^{-2})$. Here $k$ denotes the Fejér order. Even if the top sine coefficient vanishes, the preceding one cannot also vanish for $0<\ell=p+2v<1$, so the actual degree is at least $k-1$ and has the same lower order. Through $k/2$ the multiplier exceeds one half. Uniformly bounded cosine partial sums give $\sum_{h\le k/2}\sin^2(\pi h\ell)/h=\tfrac12\log k+O_\varepsilon(1)$. Both frequency signs and $|\sin|\ge\sin^2$ yield the claimed worst-arc $\Omega_\varepsilon(\log(1/\eta))$ norm for this construction.

**R3 passed (D617–637).** Each nonzero single-base mode is divisible by $b$ and bounded in modulus by $d_B\sum_{i=1}^{i_{*,j}} b^i<b^{i_{*,j}+1}$. Lowest-digit reduction leaves only the zero tuple at zero. Convex averaging therefore preserves unit mass and the enclosure $[H_j,D_j^{\mathrm{sub}})$ in absolute frequency, with $D_j^{\mathrm{sub}}=(2H_j)^{i_{*,j}+1}$. If $H_k>10(1+\sum_{r<k}D_r^{\mathrm{sub}})$, a largest active stage $k$ leaves modulus above $0.9H_k$. This preserves mass and stabilizes every fixed mode, giving weak convergence by trigonometric approximation. Nonnegative spectra preserve the selected coefficient through convolution. In the old collision example $H_{r+1}=H_r^{N_r-1}<D_r^{\mathrm{sub}}$, so the new test excludes it.

**r1 passed (D237, D401–404).** Both constructions allow every rational $0<\lambda'<I(q)$ for rational $0<q<1$, including $q=15/16$, $\lambda'=3/2$. The short range uses strict slack and the long range retains the positive power $0.47-0.8(0.53)=0.046$ for each fixed pair. After countable intersection, approximate the tolerance from below and choose $\lambda'$ strictly between the target rate and $I(q)$. Monotonicity gives the required direction for all four ranges.

## Finite certificate

**r2 passed (D681, V605–713).** The 16,384-node loop accumulates only total mass $1$ and the matched centered second moment $421/1458$ at 1901, using center $10/27$. The degree guard gives $12018<16384$. The raw moments and results for probes 15 and 1900 come from dictionary convolution.

**r3 passed (D685, D697, V832–880).** Both paths check domination and the floor at 33 integers from 4 through 36 and both monotonicities across 32 adjacent pairs. Only the exact squared path explicitly checks the cap. The simulated value 1000 tests the cutoff precondition. The pole and limiting decay require paper arguments.

I compared working bytes with Git blobs at the recheck's reviewed base `0701352b41998d8308f00a9fdfa83fc69e32eb63`, the diff base and the sign-off base. All matched.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| [Verifier](../../notes/phase95/Critical/verify.py) | 49603 | `b80b62a8c2d202bed3f56034018dc017a7987526c5e18f3a7b4b307df6506e5a` |
| [Transcript](../../notes/phase95/Critical/expected.txt) | 689 | `bf30fb17ac20371b2f771f5d6b374e20981825c578fa657e931d96791a8df6f1` |

In separate temporary directories containing just those files, `python -I -B verify.py --check expected.txt` and `python -I -B -O verify.py --check expected.txt` each exited 0 with empty stderr and byte-identical 689-byte stdout.

**Scope.** Fresh, informed Codex GPT-6.3 Astra review using local sources only. Cross-model review is not independent human peer review. Analytical results remain paper proofs. Finite checks establish no infinite limit, almost-sure law or result about any individual unmodified classical constant. Finite saturation, endpoint attainment and exact intermediate rates remain open. This sign-off does not certify external priority, unseen TeX, final PDFs or Phase 95 integration.
