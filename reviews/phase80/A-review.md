# Phase 80 · Wave 2 · Independent adversarial review of Package A

*Review of [notes/phase80/Selector/README.md](../../notes/phase80/Selector/README.md), [checker.py](../../notes/phase80/Selector/checker.py), [inputs.json](../../notes/phase80/Selector/inputs.json) and [expected_output.txt](../../notes/phase80/Selector/expected_output.txt) at reviewed commit `b306310b5a0c75c64a9c4f97035c5b5047d48d33`, against [docs/phase80-selector.md](../../docs/phase80-selector.md), [docs/phase80-dispatch.md](../../docs/phase80-dispatch.md) (§A and Review) and the blind Wave 1 reconstruction [A-independent.md](A-independent.md). This review is a cross-model review. It is not independent human peer review. Every step below was rederived by hand from the README text. The Hail replay is a **Finite certificate** of the finite identities it checks. The numerical probe in §7 is a finite measurement and certifies nothing about any limit.*

## 0. Verdict

**Overall: ACCEPT WITH MINOR REVISIONS.** I found no mathematical gap, no false constant and no quantifier error in A0–A5, in the powers-of-three extension, in the all-bases moving-window extension, in Return to B or in Effectivity. The requested revisions are all presentational: one unstated logarithm base, unstated early-shell thresholds, and a loose endpoint count in the moving-window discrete sum. Each has a one-line fix and none changes a conclusion.

**Earliest gap (presentational, not mathematical).** README line 80 writes $p_m=q_s=\log K_s/K_s$ without fixing the base of the logarithm. The proof needs the natural logarithm. With $\log_2$, $K_s=3$ gives $q_s=\log_2 3/3\approx0.528>1/2$, which breaks $q_s\le1/2$ (line 85) and the A2 step $2p_m(1-p_m)\ge p_m$. Line 55 states the natural logarithm only for $H_r$. The surrounding text ("$\log u/u$ decreases for $u\ge3$") shows that the natural logarithm is intended.

| Claim | Scope | Verdict | Evidence label (unchanged from A) |
|---|---|---|---|
| A1 · law, schedule, crossings, all-prefix count | ternary law, any compact $C$ with $\overline{\dim}_B C=0$ | **ACCEPT** (state $\ln$ explicitly) | Paper proof |
| A2 · window, tail, Bernoulli factor | ternary | **ACCEPT** | Paper proof |
| A3 · both parity meshes, exceptional starts, bias | ternary | **ACCEPT** | Paper proof |
| A4 · filtration, Azuma, net, all prefixes | ternary | **ACCEPT** | Paper proof |
| Uniform ternary Weyl limit | base 3 | **ACCEPT** | Paper proof |
| Ternary normality of every $y-U(D)$ | base 3 | **ACCEPT** | Lean-supported paper proof (`normal_of_fourier`) |
| Uniform word frequencies | each fixed base and word | **ACCEPT** | Paper proof |
| Powers of three $3^t$ | every fixed $t\ge1$, uniform in $y$ | **ACCEPT** | Paper proof |
| **All integer bases $b\ge2$** (same $D$) | every fixed $b\ge2$, $h\ne0$, uniform in $y$ | **ACCEPT WITH MINOR REVISIONS** | Paper proof |
| Return to B · sufficient relation | general schedules | **ACCEPT** | Paper proof |
| B2 image cost $O(X\log\log X/\log X)$ | LS-23 B2 set | **ACCEPT** | Paper proof |
| LS-22 image cost $O(X(\log L)^2/L)$ | fixed grouped image $\Psi$ | **ACCEPT** (sharper than A-independent, and valid) | Paper proof |
| Effectivity obstruction (no computable selector for some $C$) | existence of a hostile $C$ | **ACCEPT** | Paper proof |
| Effective variant under computable small covers | computable $D$ | **ACCEPT WITH MINOR REVISIONS** | Paper proof |
| A5 controls | as stated | **ACCEPT** | Paper proof |
| Finite replay | stated inputs | **ACCEPT** (byte-identical on Hail, see §8) | Finite certificate |

## 1. A1: law, schedule and counts

* **Net convention.** The minimal internal $3^{-4N}$-net is well defined. Choosing the lexicographic minimum on the compact set of covering tuples is deterministic. A radius-$\delta/2$ cover with arbitrary centers yields an internal radius-$\delta$ net. So upper box dimension zero gives $H_r=o(N)$. A singleton has $H_r=0$. ✔
* **Schedule.** $a_s\to\infty$, the tail infima are nondecreasing for any $H_s\ge0$, and $K_r=\lfloor\inf_{s\ge r}a_s\rfloor\le a_r\le r/4$ once the infimum is at least 3. Because $a_r\le\sqrt{3^r/(H_r+r+1)}$, we get $K_r(H_r+r\ln3+1)/N\le\ln3\sqrt{(H_r+r+1)/N}\to0$ directly. This is cleaner than A-independent's two-case argument, and it is correct. ✔
* **Means.** With $\ln$, every $q_s\le\ln3/3<1/2$, and $q_s$ decreases weakly because $\ln u/u$ decreases on $[3,\infty)$ and $K_s\ge3$ is nondecreasing. Retained indices lie in $[N/2,3N)$, hence in shell $r-1$ or $r$, so $p_m\ge p$. ✔ (Trap 2. See the earliest gap above for the logarithm base.)
* **All-prefix count.** $\mu(X)\ge Np/3$ with $p\ge\ln(r/4)/(r/4)\ge1/r$. Azuma with $\sum c_i^2\le X$ gives exponent $\ge\epsilon^2\mu^2/(2X)\gtrsim\epsilon^2X/(\log X)^2$, which is summable over all integers. Borel–Cantelli and rational tolerances give $d_D(X)\sim\mu(X)$ at every real cutoff, so $D$ is infinite and $\mu(X)=o(X)$ by Cesàro averaging. ✔ (Trap 9, first half.)

## 2. A2–A4: the ternary core

* **A2.** For large $r$: $l_n\ge N/2$ and $u_n<3N$. The tail is $3^n\sum_{m>u_n}2/(m3^m)\le(2\cdot3^n/(u_n+1))\cdot\tfrac32\,3^{-u_n-1}=3^{n-u_n}/(u_n+1)=N3^{-K}/(u_n+1)\le2\cdot3^{-K}$. The factor $1/(u_n+1)$ is kept, so Trap 4 is avoided. The factorization and $|1-p+pe(-z)|^2=1-4p(1-p)\sin^2\pi z$ are correct. The condition $j\equiv n-r-1\pmod 2$ is the same parity as A-independent's $j\equiv n-r+1$. It gives exactly $K$ odd indices in $[l_n+1,n-r]$, and the endpoint cases $n=N$ and $n=3N-1$ are right (Traps 3 and 5). ✔
* **A3.** The replacement error is $\le\sum_{j<2K}4\pi|h|(r+2K)3^j/N\le2\pi|h|(r+2K)3^{2K}/N$, with $3^{2K}\le\sqrt N$. Both meshes are covered: odd $n$ give left endpoints and even $n$ give midpoints of the $N$ cells of width $2/N$, because $N$ is odd. Within one parity class of $n$ the parity $\eta$ is fixed, because $r$ is fixed. The per-cell error is $(2/N)^2\sup|G'|$, the mesh sum is $\le9NK/2+2\sup|G'|$, and $\sup|G'|\le3\pi|h|K9^K=O(|h|K\sqrt N)$. Exceptional starts number $O_h(N/K)$. Off them $S_n\ge K/8$, so $|A_n|\le K^{-1/8}$. The README writes the bias as $O_h(N/K)+2N\exp(-pK/8)=o(N)$ and claims **no** summability, so Trap 6 is avoided. ✔
* **A4.** $u_{n-3K}=l_n$ holds identically. The first field is $\mathcal F_{l_{n_0}}$, and no independence is claimed along a progression or across progressions (Trap 8). Each signed component has tail $\exp(-a^2/(8j))$ with $j\le\lceil2N/(3K)\rceil\le N/K$ and $a=\epsilon N/(3\sqrt2K)$, which gives exponent $\epsilon^2N/(144K)$. There are $2N$ prefixes in total and 4 signed components, so the factor is $8N$. This matches A-independent's second bound exactly. Prefixes are handled by a direct union, so no maximal inequality is needed (Trap 7). The net union, the summability $\exp(-\epsilon^2 3^r/(72r))$, the net comparison $4\pi|h|3^{-N}$, and the passage to all shells and partial shells ($\le3\delta M/2$) are all correct. ✔
* **Citation (Trap 7).** I fetched the cited PDF. Theorem 9.2.8 (Azuma's inequality) appears on printed p. 132, which is PDF page 4, so the link anchor `#page=4` is right. It states: for a martingale with $|X_i-X_{i-1}|\le c_i$, $\Pr(X_n-X_0\ge\lambda)\le\exp(-\lambda^2/(2\sum c_i^2))$. This matches the README's use. The README also gives a self-contained $\cosh$ proof, which covers a general filtration. ✔
* **Lean bridge.** [`normal_of_fourier`](../../NormalityChecker/Correlations.lean#L113) takes `2 ≤ b` and, for every `h ≠ 0`, `Tendsto (mean (fun n => phase (h*((b:ℝ)^n*x)))) atTop (𝓝 0)`, where `mean f N = (∑ n < N, f n)/N`. It is pointwise in $x$. [`Phase75Normal.all_words`](../../NormalityChecker/Phase75Normal.lean#L27) applies it in the same way. The README correctly limits the Lean support to this implication. Uniformity in $y$, from the squeeze between continuous ramps and trigonometric approximation, is a paper argument and is correct. ✔

## 3. Powers of three

The deterministic weight $\mathbf 1_{t\mid n}$ leaves every absolute bound (A2, A3, net) unchanged or smaller. The weighted increments are still martingale differences with $c_i\le2$. Summing to $tM$ and dividing by $M$ gives the uniform $3^t$ statement. This avoids the trap of inferring equidistribution along a subsequence from an unrestricted mean. **ACCEPT.**

## 4. High-priority audit: all integer bases $b\ge2$

I attacked every step the coordinator listed. **The extension survives.** A-independent's objections apply to the *unmodified* ternary route. Package A uses a different argument that answers each of them:

1. **Net precision against $b^n$ for $b>3$ (the "$b=10$" worry).** A does **not** use observation indices $n\in[N,3N)$. It rescales: with $\alpha=\log_3b$ and $x=\alpha n$, shell $r$ is $\{n:N\le\alpha n<3N\}$, so $b^n=3^x<3^{3N}$ throughout. For $b=10$ ($\alpha\approx2.096$) shell $r$ is $n\in[N/2.096,\,3N/2.096)$, so $10^n<3^{3N}$, and the radius $3^{-4N}$ costs $2\pi|h|3^{-N}$ per term. The shells in $n$ partition the large indices, and there are at most $2N/\alpha+1\le4N+1$ observations per shell because $\alpha>1/2$. ✔ A-independent's item (ii), "refine to $b^{-4N}$", is unnecessary under this rescaling.
2. **Window, tail and cuts.** $B=2\lfloor(x-r)/2\rfloor$ is even, and $\theta=x-r-B\in[0,2)$. With cuts $B-2K$ and $B+K$, the scaled tail is $3^{x-B-K}/(B+K+1)=3^{r+\theta-K}/(B+K+1)\le9N3^{-K}/(N/2)=18\cdot3^{-K}$. The cuts satisfy $B-2K\ge N-r-2-2K\ge N/2$ and $B+K\le x-r+K<3N$, so every $m$ in the window lies in shell $r-1$ or $r$, and $p_m\ge p$ on retained indices. The retained indices $m=B-j$ for odd $j<2K$ are exactly the $K$ odd integers in $(B-2K,B]$. The parity is always $\eta=1$, so no parity-mesh issue arises. ✔
3. **Phase.** $2hb^n/(m3^m)=2h3^{r+\theta+j}/(B-j)$. Replacing $B-j$ by $x$ (with $|x-(B-j)|\le r+2K+2$ and both values $\ge N/2$) costs $O(|h|(r+2K+2)9^K/N)\to0$, because $3^\theta<9$. The model sum is $K/2-\Re F_1(3^\theta/v)/2$ with $v=x/N$. ✔
4. **Oscillation of $\{n\log_3b\}$ ($b=2,6$).** This is A-independent's "fatal" item (iii), and A resolves it exactly. Dirichlet's theorem with $Q=\lfloor\sqrt N\rfloor$ gives $1\le q\le Q$ with $|q\alpha-2a|\le2/Q$. I verified the key identity algebraically. For $n=d+qk$,
   $c+Av=\tfrac{2ad}{q}-r+x-\tfrac{2an}{q}=x-r-2ak\equiv x-r\pmod 2$.
   So on each residue class $\theta$ is *exactly* $(c+Av)\bmod2$, a sawtooth that is linear in $v$, and $A\Delta=q\alpha-2a$. Hence $\Delta(1+|A|)\le\alpha/\sqrt N+2/\lfloor\sqrt N\rfloor=O_b(N^{-1/2})$. For $b$ a power of three (rational $\alpha$) one gets $A=0$ and constant $\theta$. ✔
5. **Integral.** On smooth pieces $T=3^\theta/v\in[1/3,9]$, $T'=Tg$, $g=A\ln3-1/v$ and $g'=1/v^2\ge1/9$. If $|A|\ge2$, then $|g|\ge|A|\ln3-1\ge|A|/2$. There are at most $|A|+2$ pieces, each contributing $\le9K\cdot6/|A|$, so the total is $O(K)$. If $|A|<2$: $\{|g|<K^{-1/2}\}$ is an interval of length $\le18K^{-1/2}$ and contributes $\le18K^{3/2}$. The rest is $O(1)$ monotone pieces with $|T'|\ge K^{-1/2}/3$, each contributing $\le27K^{3/2}$. The bound holds uniformly in $c$, and it absorbs a stationary point (hostile case: $A=1/(2\ln3)$ puts $g(2)=0$). ✔
6. **Discrete sum.** $|G'|\le2K\cdot12\pi|h|\tfrac{9^K}8\cdot9(1.1|A|+1)=O_h((1+|A|)K9^K)$ on smooth pieces, and each of the $O(1+|A|)$ resets contributes $\le K^2$ to the variation. So $\Delta\cdot\mathrm{Var}=O_{b,h}(N^{-1/2}K9^K)=O_{b,h}(K)$, because $9^K\le\sqrt N$. Summing over the $q$ residue classes with $q/\Delta=N/\alpha$ gives $\sum|F_1|^2=O_{b,h}(NK^{3/2})$, hence $O(N/\sqrt K)$ exceptional starts. ✔
7. **Concentration.** With spacing $8K$, $B$ increases by more than $8K\alpha-2\ge3K$ once $K\ge2$, uniformly for $\alpha>1/2$. So each upper field is contained in the next lower field, and centering follows by the tower property. The progression length is $\le(2N/\alpha+1)/(8K)+1\le N/K$. The threshold $\epsilon N/(8\sqrt2K)$ gives the exponent $\epsilon^2N/(1024K)$ and the factor $4(4N+1)$. ✔ The final shell summation is $\le\tfrac32\delta\alpha M$ plus a fixed initial segment. ✔
8. **The $K_r$/$H_r$ condition for $b>3$.** The schedule, the law and the net are unchanged. Only the observation shells are rescaled, so $K_r(H_r+\log N+1)/N\to0$ is still exactly the condition the union bound needs. ✔

**Verdicts.** Powers of three (via §3, and also via this section with $A=0$): **ACCEPT**. General $b\ge2$, including $b=2,5,6,10,100$: **ACCEPT WITH MINOR REVISIONS**. The revisions are R3–R5 below. This is a mathematical conclusion beyond the dispatch target ("No … all-base … conclusion is built into the target", [selector packet A0](../../docs/phase80-selector.md)). The coordinator should register it as a separately identified claim and, given its novelty, give it its own Wave 3 recheck.

## 5. Return to B and cost

* **Sufficient relation.** If $K_rq_r\to\infty$ and $K_r\le r/4$, then $q_r\ge4K_rq_r/r\ge1/r$ eventually, which is what A1 uses. The windows only need $q\le1/2$ and monotone $q_s$ at crossings. The formula $d_D(X)\sim\sum_{s<r}3^sq_s+Jq_r$ counts each complete shell's $3^s$ odds exactly and handles jumps (Trap 9, second half: the A-independent spike $K_{39}=3\to K_{40}=10$ is covered). The split bound $O(\sqrt X+Xq_{\lfloor r/2\rfloor})$ holds. ✔
* **B2.** [Phase 79 §3.1](../../notes/phase79/Selection/README.md#31-the-fixed-sequence) gives $3^{k^2}\gamma_k<2$ and the tail $\le3^{1-(J_0+1)^2}\le3^{-4N}$. Truncated subsums lie in $C_\gamma$ (internal net), so $H_r\le J_0\ln2$. With $K_r=\max(3,\lfloor r/4\rfloor)$ the relation holds and $d_D=O(X\log\log X/\log X)$. The lower bound $\log_3(\log_2X/4)-O_D(1)$ is quoted correctly from [Phase 79 Theorem 3.4](../../notes/phase79/Selection/README.md#36-the-cost-of-any-selector-that-works). This result settles the existence question that Phase 79 left **Open** ("whether any $D$, of any density, serves $C_\gamma$"). ✔
* **LS-22 image.** The group count $(Y+1)/(2(L-1))+\log_2Y+L+2$ is the births bound of [Phase 78 Theorem 6.1(3)](../../notes/phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out) with the $L^2$ marks removed. That removal is correct, because $\Psi$ varies only group bits. Also $T_{L-2}<\log_2Y$. So $H_r=O(N/L(N))$. With $K_r=\max(3,\lfloor L/\log L\rfloor)$ we get $K_rH_r/N=O(1/\log L)\to0$, $K_r$ nondecreasing ($u/\ln u$ increases for $u>e$), $K_r=o(r)$ and $K_rq_r=\log K_r\to\infty$. Also $L(\log_2X)=L(X)-1$ and $3^{\lfloor r/2\rfloor}\ge\log_2X$, so $q_{\lfloor r/2\rfloor}=O((\log L)^2/L)$. **The sharper bound is valid.** A-independent's $O(X\log\log^*X/\sqrt{\log^*X})$ arose from routing through the A1 square-root envelope. A's direct schedule does not break $K_r(H_r+\log N+1)/N\to0$. ✔
* **No log-star.** Both reports agree that $K_r\le r/4$ forces cost $\gg X\log\log X/\log X$ even for a singleton. ✔

## 6. Effectivity

* **Obstruction.** Take $y_i=U(D_i)-U_i(D_i)\in[0,3^{-i}]$ and $C=\{0\}\cup\{y_i\}$. At radius $3^{-j}$ the set $\{0,y_1,\dots,y_{j-1}\}$ is a net, so the upper box dimension is $0$. Each $y_i-U(D_i)=-U_i(D_i)$ is rational, so **no** computable selector works for this $C$. This is stronger than A-independent's observation that the *schedule* is noneffective, and it is correct. ✔
* **Effective variant.** The proof is valid. The constants of the moving-window concentration bound (progression length, $8K\alpha-2\ge3K$, cut bounds, $4N+1$ observations, the number of dropped starts $\le2(r+2K+2)+1$) are uniform over $2\le b\le r$ because $\alpha>1/2$. The union over $\le2r^2$ pairs $(b,h)$ and $2^{H'_r}$ centers still has probability tending to zero. Chebyshev handles the count test. Approximating to $1/(4r)$ with a deterministic tie rule avoids real equality tests. **Revision R6:** state explicitly that the "eventually" thresholds in the moving-window proof are uniform in $b$ (the README asserts this only for "its constants in the centered estimate").

## 7. Hostile examples tried

| Attack | Outcome |
|---|---|
| Shell $r=1$: $l_3=-4$, retained odds $\{-3,-1,1\}$ (A-independent Trap 1) | Not reached: A works only for "sufficiently large $r$" and absorbs the initial segment. The checker enforces $3\le K$, $4K\le r$. |
| $\log_2$ in $q_s$ ($q=0.528$) | Would break A2. The text intends $\ln$ (R1). |
| $b=10$, unscaled $n\in[N,3N)$: $10^N\gg3^{4N}$ | A rescales the shells, so $b^n<3^{3N}$. ✔ |
| $b=6$, $b=2$: $\theta_n$ oscillates | On residue classes mod $q$, $\theta$ is exactly a linear sawtooth (identity verified in §4.4). ✔ |
| Stationary point $A\ln3=1/v$ inside $[1,3]$ | Costs $K^{3/2}$ instead of $K$, which is still $o(K^2)$. ✔ |
| Huge $|A|\sim\sqrt N$ (when $q=1$) | $O(1+|A|)$ resets, but $\Delta(1+|A|)=O(N^{-1/2})$. ✔ |
| Spike schedule $K_{39}=3\to K_{40}=10$ | Absorbed by the shell-sum cost formula. ✔ |
| Spacing $3K-1$, $r=12,K=3,n=N+9$ | Reveals odd $m=N-8$, coprime to 3, with nonintegral phase. This is A's own control and I confirmed it by hand. |
| float64 absorption (Trap 10) | Not applicable: the checker uses only `int`/`Fraction`, and `Decimal` only for outward-rounded printing with an exact check. The schedule is never computed from $H_s$. |

**Numerical probe (finite measurement only).** For $b\in\{2,5,6,9,10,100\}$, $r\in\{9,11\}$, $K\in\{3,5\}$ and $h\in\{1,-2\}$, I computed $\sum_{n\in\text{shell}}|F_1(3^{\theta_n}/v_n)|^2/(NK)$ in float64 on Windows. In every case it equals the observation count divided by $N$ (that is, $2/\alpha$) to within $\pm0.02$. Equivalently, the mean of $|F_1|^2$ per observation is $\approx K$, which is consistent with, and smaller than, the proved $O(NK^{3/2})$. No anomaly appeared for any base. This measures finite sums and proves nothing.

## 8. Hail replay receipt (Finite certificate)

On `Linux 7.0.0-43-generic x86_64`, Python 3.14.4, I ran in a private `mktemp -d /tmp/p80-areview.XXXXXX` directory with `trap 'rm -rf "$d"' EXIT`. The three files were streamed from `git -c core.autocrlf=false archive b306310b…:notes/phase80/Selector`. WSL, `~/wave3b-timing` and `~/phase79-hail` were not used.

~~~sh
python3 -I -B checker.py > plain      # exit 0
python3 -I -B -O checker.py > opt     # exit 0
cmp plain expected_output.txt         # identical
cmp opt expected_output.txt           # identical
cmp plain opt                         # identical
~~~

Output: 16 lines and 1088 bytes, LF, ending in `ALL FINITE CHECKS PASSED`. SHA-256 values: `checker.py` 272c05a3…5eba7, `inputs.json` 2117b7b0…2946e, `expected_output.txt` = `plain` = `opt` 8e4b833b9eca417665fc9bc432f30b21f08e5f1d92e1f2bb00987633366cab1f. All three equal the committed blobs. Afterwards `/tmp/p80-areview.*` count = 0.

**Replay caveat.** A first attempt copied this Windows checkout's working tree. With `core.autocrlf=true` that copy of `expected_output.txt` has CRLF line endings (1104 bytes), and `cmp` then fails at byte 56. The committed blob is LF and matches. Replays from Windows must export with `core.autocrlf=false`. This is the CRLF trap in the project memory, not a defect of Package A.

I audited the checker's assertions by hand. They match the README: cuts, tail $3^r\le2(u_n+1)$, retained odds, replacement $\le44(r+2K)9^K/(7N)$, both mesh ends, progression length, two-step exact conditional laws on 36+36 histories, controls, and the other-base cut, tail and nesting checks at 82654 starts (with $K=r/4\in\{1,2\}$, for algebra only, as the README states).

## 9. Comparison with A-independent

| Point | A-independent (blind) | Package A | Resolution |
|---|---|---|---|
| Ternary A1–A4 | Survives for $r\ge12$ | Same, "for sufficiently large $r$" | Agree |
| Concentration bound | $8N\exp(-\epsilon^2N/(144K))$ (and $12K\exp(-\epsilon^2N/(36K))$ via Ville) | $8N\exp(-\epsilon^2N/(144K))$ | Identical |
| Bias exponent | $K^{-1/4}$, not summable | $K^{-1/8}$, $o(N)$, no summability claim | Agree; both deterministic |
| Base $3^q$ | Holds | Holds (weights $\mathbf 1_{t\mid n}$) | Agree |
| Base $6$, general $b$ | "Fails in A3" for the unmodified route | Separate moving-window and Dirichlet residue argument | **A supersedes.** A-independent's obstruction is real for the old route only; A's repair passes §4. |
| LS-22 image cost | $O(X\log\log^*X/\sqrt{\log^*X})$ | $O(X(\log L)^2/L)$ | A sharper and valid (§5) |
| Effectivity | The schedule is noneffective | No computable selector for some $C$; computable under effective covers | A strictly stronger, correct |
| Sharpness in dimension | Positive-dimension $C$ defeating every zero-density $D$ (§6.2) | Only the $[0,1]$ control; no classification claimed | Compatible; A could cite A-independent §6.2 as a remark (optional) |

## 10. Repair obligations (all minor)

* **R1.** Line 80: write $\ln K_s$ (or state that $\log$ is natural throughout). Note that $\log_2$ would violate $q_s\le1/2$.
* **R2.** Give explicit shell thresholds once, for example $r\ge\max(12,r_1)$ with $\lfloor\inf_{s\ge r}a_s\rfloor\ge3$ for $r\ge r_1$. Say that the earlier shells form the fixed initial segment.
* **R3.** In the moving-window section, state that rescaling $N\le\alpha n<3N$ is what makes the $3^{-4N}$ net suffice for every $b$ (the point of the $b=10$ objection).
* **R4.** In the discrete sum, account for the last sample cell, which may extend past $v=3$. A bound of $3\Delta K^2$ instead of $2\Delta K^2$ is enough. Also record that the integral bound is uniform in $c$.
* **R5.** Record the identity $c+Av\equiv x-r\pmod2$ in one displayed line. It is the crux, and a reader should not have to rederive it.
* **R6.** Effective variant: state that every "eventually" in the moving-window proof is uniform in $2\le b\le r$.
* **Registry.** Register the all-bases conclusion and the effectivity obstruction as separately identified claims. Neither was part of the dispatch target.

## 11. Next tests

Wave 3 formalization of the finite window bijection, the geometric tail, the Bernoulli square and the cut equality $u_{n-3K}=l_n$ (A's list), and the progression-prefix union estimate. For the all-bases extension, an independent second recheck of §4 items 4–6, preferably by a different provider. Cross-model review is not independent human peer review.
