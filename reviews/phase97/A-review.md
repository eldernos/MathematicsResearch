# Independent adversarial review: Phase 97 Package A (ThreeRates)

- **Audited base commit:** `4e7457fa2317b1d01a9e9c23335ffef687289427`
- **Package:** `notes/phase97/ThreeRates/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Cross-checked:** `AGENTS.md`, `docs/phase97-dispatch.md` (§Common mathematical contract, §A1–A2, §I), `reviews/phase97/A0-blind.md`, `notes/phase96/Resources/README.md` (`GF-696`), `notes/phase96/Description/README.md` (`GF-694`), `notes/phase93/Frontier/README.md` (`GF-663`), `notes/phase93/Effective/Selection.md` (`GF-664`)
- **Reviewer scope:** Fresh independent cross-family mathematical and code review (Gemini Neon, independent of Codex GPT-6.3 Astra). Every definition, constant, boundary case, conditioning step, limit, quantifier, and upstream citation in A1 and A2 was audited line by line with falsification attempted first. The finite verifier was audited via AST inspection and replayed in an isolated temporary directory outside the repository under both `-I -B` and `-I -B -O`, with deliberate external corruption tests.

> **Standing disclaimers.** Cross-model review is not independent human peer review. Finite checks certify only the finite inputs actually evaluated and do not establish any asymptotic theorem, measure-theoretic limit, universal search termination, effective selection convergence, or claim about any unmodified classical constant. Evidence labels remain **Paper proof** for §§1–10 and **Finite certificate** for §11. No benchmark status (`BC-01`…`BC-50`, `BF`, `EOP`, `OB`) changes.

## 1. Per-component verdicts and finding counts

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **A1 · Domination (§2)** | `GF-696` §4 independent background + stride-word source, finite-prefix domination $2^{H(P)}$, overlaps/clipping, dyadic block bounds for $2^{\lfloor M^{1/3}\rfloor}$ and rational $\alpha\in(0,1/2)$ | **ACCEPT** | 0 | 0 | 0 |
| **A1 · Fast lower bound (§3)** | Simulation across all $1\le N\le M$ up to $t_0(M)$, length-$M$ charging, exact dyadic decidability, circle stability ($\le 2\delta_M$), `GF-663` grid + small bases paid once, persistence across all four scans | **ACCEPT** | 0 | 0 | 0 |
| **A1 · Literal winner (§4)** | Short literal winner among first $2^{\lfloor sM\rfloor}$ bases, wrap-around-zero exclusion, `GF-664` effective exponential slack, $O_s(N)$ literal time | **ACCEPT** | 0 | 0 | 0 |
| **A1 · Selection & rates (§§5–6)** | Retained `GF-696` §4 exclusions, clopenness on finite source bits, inverse-prefix-mass conditional tail bound, survival of `1/16` at $2^N$, unclocked $O_x(1)$, natural-order $I(1/2)$, computable-onset qualifications | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **A2 · Frontier & entropy (§7)** | Actual-length charging, sharp boundary $\log_2(2+B_M)=o(\sqrt{M/\log_2 M})$, leading-coefficient equivalence of optimal uniform domination and Shannon entropy loss | **ACCEPT** | 0 | 0 | 0 |
| **A2 · Tunable slope & subexponential fast regime (§§8–9)** | Parameterized source ($\beta,\rho$), moderate grid, near-touch collisions, interference lemma (11), affine exponent (12), subexponential fast regime $\log_2 t(N)=o(N)$, $\theta$-capped bound at $e=\beta$, separation from multi-slope staircases on one point | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **Lean 4 interface (§10)** | Prefix count ($Z_W$ fibers), persistent trial union, underpowered clock sandwich for Package I | **ACCEPT** | 0 | 0 | 0 |
| **Finite verifier (§11, `verify.py`, `expected.txt`)** | Exact integer/fraction AST (`0` floats/complex/`/`/`/=`/`assert`), isolated replay (`-I -B`, `-I -B -O`), exact 627-byte LF stdout and SHA-256, deliberate fail-closed `ValueError` rejections | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **Total** | Package A (`notes/phase97/ThreeRates/`) | **ACCEPT WITH MINOR NOTES** | **0** | **0** | **3** |

All four package files in `notes/phase97/ThreeRates/` (`.gitattributes`, `README.md`, `expected.txt`, `verify.py`) are pure LF (`0` CR bytes), and all 9 local links in `notes/phase97/ThreeRates/README.md` resolve.

## 2. Findings ledger

### Blocker findings (0)

None.

### Major findings (0)

None.

### Minor findings (3)

1. **Off-by-one floor detail in the natural-order lower bound** (`notes/phase97/ThreeRates/README.md` §6, line 192).
   - *Observation:* The text states: "For the natural lower bound take $0<r'<r$. Every base of length $\le r'N$ has a literal within the lower trial budget and time eventually. Hence $\log_2 F\ge r'N$ eventually". When $r'N\notin\mathbb{Z}$ (for example $r'N=10.5$), a base $F=2^{10}$ has binary length $1+\lfloor\log_2 F\rfloor=11>r'N$, so excluding bases of binary length $\le r'N$ implies $1+\lfloor\log_2 F\rfloor\ge\lfloor r'N\rfloor+1$ and thus $\log_2 F\ge\lfloor r'N\rfloor>r'N-1$, rather than $\log_2 F\ge r'N$.
   - *Impact:* Non-blocking; the $-1$ offset vanishes upon dividing by $N$ and does not affect the squeezing limit $\ln J/N\to I(e)$.
   - *Resolution note:* Either write "Every base of length $\le\lceil r'N\rceil$" (still costing at most $\lceil r'N\rceil+1\le rN$ bits eventually, which yields $\log_2 F\ge\lceil r'N\rceil\ge r'N$) or change the consequence to $\log_2 F>r'N-1$.

2. **Compressed rational-bracket step in the computable tail for optional $\theta$-capped rows when $\rho$ is irrational** (`notes/phase97/ThreeRates/README.md` §9, lines 323–325).
   - *Observation:* In the concluding remarks on the exponential cap $2^{\lfloor\theta N\rfloor}$ at $e=\beta$ ($0<\theta<\rho$), the text writes $k\le(\theta M+\log_2 M+3)/\rho$ and logarithmic loss $(a(\beta)-\rho)(\log_2 M+3)/\rho$ directly in terms of $\rho$ and $a(\beta)$. For a general computable irrational $\rho$, computing the row onset $L_i$ in §6 replaces $\rho$ and $a(\beta)$ by certified strict rational brackets (choosing rational $\rho_1\in(\theta,\rho)$ and $a_-<a(\beta)<a_+$ with $r<(1-\theta/\rho_1)a_-+\theta$, giving $k\le(\theta M+\log_2 M+3)/\rho_1<M$ eventually and rational loss coefficient $a_+/\rho_1$).
   - *Impact:* Non-blocking; both the mathematical inequality and the computable enumeration/tail follow directly by strict-margin rational bracketing, consistent with the effectivity paragraph on line 319.
   - *Resolution note:* Mention that for irrational computable $\rho$, the effective onset uses a certified rational lower bracket $\rho_1\in(\theta,\rho)$ and certified brackets for $a(\beta)$ in the strict slack.

3. **Edge-clipping loop omits the final window index $j=q_k$ in `domination()`** (`notes/phase97/ThreeRates/verify.py`, line 118).
   - *Observation:* Line 118 builds the windows for indices `256` and `257` using `for j in range(1, (k >> 1) + 1)`, which iterates $1\le j\le\lfloor k/2\rfloor$ rather than $1\le j\le q_k=\lfloor k/2\rfloor+1$ (`range(1, (k >> 1) + 2)`). By contrast, `charge()` on line 47 uses the exact formula `((k >> 1) + 1) * height(k)`.
   - *Impact:* Non-blocking; at `precision = (1 << 16) + 7`, only $j=1$ intersects $[1,P]$ (since $j\ge 2$ starts past $2^{17}$), so `len(clipped) == 7` is unaffected.
   - *Resolution note:* Optionally update line 118 to `range(1, (k >> 1) + 2)` in any future maintenance pass (preserving the exact 627-byte output).

## 3. Line-by-line mathematical audit

### 3.1 Finite-prefix domination (§2, lines 34–63)

- **Source and terminating binary convention:** Independent uniform $\ell_k$-bit words $u_k$ ($\ell_k=\lfloor k/16\rfloor$, $k\ge 256$) with $d_k=2^{\ell_k}+u_k$, $q_k=\lfloor k/2\rfloor+1$, $h_k=\lceil\log_2(4k)\rceil$, and forced zeros at $j d_k+1,\dots,j d_k+h_k$ ($1\le j\le q_k$) over independent fair background bits. Because $d_k\to\infty$ for every realization of the schedule, infinitely many positions are forced to zero, eliminating any tail of ones even on exceptional schedules. Hence the first $P$ bits uniquely determine the half-open dyadic cell $[z,z+2^{-P})$ including its left endpoint.
- **Cutoff and domination (1):** With $m=1+\lfloor\log_2 P\rfloor$ and $K=16m$, any $k>K$ (in fact $k\ge 16m$) has $\ell_k\ge m$ and $d_k\ge 2^m>P$, so no forced position falls in $[1,P]$. Allowing the unused boundary index $k=16m$ preserves exactness of the finite coordinate count $P+\sum_{256\le k\le K}\ell_k$. Conditioned on any realization of $(u_k)_{256\le k\le K}$, let $W\subseteq\{1,\dots,P\}$ be the clipped union of forced positions ($w=|W|$). Every $P$-bit word conflicting with $W$ has conditional probability $0$; every compatible word has conditional probability $2^{w-P}$ ($2^w$ background realizations). Overlaps and clipping only reduce $w$, so $w\le H(P)=\sum_{256\le k\le K}q_k h_k$. Since $q_k\le K$ (for $K\ge 2$) and $h_k=2+\lceil\log_2 k\rceil\le 2+\lceil\log_2(16m)\rceil=6+\lceil\log_2 m\rceil$, summing over at most $K$ terms gives $H(P)\le 256m^2(6+\lceil\log_2 m\rceil)$ (and trivially $0$ when $m<16$). Summing over disjoint level-$P$ cells yields $\Pr(x\in E)\le 2^{H(P)}|E|$ both conditionally on any schedule and unconditionally.
- **Dyadic block bounds (2) and rational $\alpha\in(0,1/2)$:** For $T_M=2^{\lfloor M^{1/3}\rfloor}$ and $P_M=M(T_M+2)+M^2+20$, $P_M\le 24M^2 T_M$ holds for every $M\ge 1$ (since $T_M\ge 2$). On $2^{3j}\le M<2^{3(j+1)}$, $\lfloor M^{1/3}\rfloor\le 2^{j+1}-1$, giving $P_M<12\cdot 2^{2^{j+1}+6(j+1)}<2^{2^{j+1}+6(j+1)+4}$, so $m\le 2^{j+1}+6(j+1)+4<2^{j+1}+6(j+1)+5$. For $j\ge 6$, $6(j+1)+5\le 2^{j+1}$ holds at $j=6$ ($47\le 128$) and persists by induction, yielding $m\le 2^{j+2}$ and $H(P_M)/M\le 256\cdot 2^{2j+4}(j+8)/2^{3j}=4096(j+8)2^{-j}$. For general rational $\alpha=u/v\in(0,1/2)$, the same calculation on $2^{vj}\le M<2^{v(j+1)}$ gives $m\le 2^{u(j+1)+1}$ once $2v(j+1)+5\le 2^{u(j+1)}$, yielding a computable linear polynomial in $j$ times $2^{-(v-2u)j}$ with $v-2u\ge 1$.

### 3.2 A1 lower bound across all four scans (§3, lines 64–98)

- **Trial set (3) and precision:** Simulating all binary programs of length $0\le |p|\le\lfloor rM\rfloor$ (including empty words and leading zeros) on all inputs $1\le N\le M$ through step $T_M$ inclusive (including time 0) yields at most $M(2^{\lfloor rM\rfloor+1}-1)\le M2^{rM+1}$ valid bases, each having at most $T_M$ bits (hence $b<2^{T_M}$). For $0\le i<M$, $b^i 2^{-P_M}<2^{(M-1)T_M-P_M}<2^{-M^2-20}<\delta_M=2^{-M^2}$.
- **Exact dyadic decidability and circle stability:** At $z=2^{-P_M}\lfloor 2^{P_M}x\rfloor$, sorted residues $z_1\le\cdots\le z_M$ give exact rational values $A=\max_i(i/M-z_i)$, $B=\max_i(z_i-(i-1)/M)$, star $=\max(A,B)$, extreme $=A+B$ (`GF-663` §1). For every $x\in[z,z+2^{-P_M})$, each sample shifts forward by $< \delta_M$ on the circle, so $|D_M(x;b)-D_M(z;b)|\le 2\delta_M$ unconditionally (enlarging any witnessing arc by $\delta'>\delta_M$ on both ends, or using the trivial full-circle bound $E_x(J)\le 1-\ell\le 2\delta'$ when $\ell+2\delta'\ge 1$, then letting $\delta'\downarrow\delta_M$ and reversing roles). Once $2\delta_M<\min(e-e_1,e_1-d)$, forbidding $D_M(z;b)>e_1$ catches every true extreme failure at $e$ and embeds every forbidden level-$P_M$ cell into $\{x':D_M(x';b)>d\}$.
- **Measure cost (4) and persistence:** Applying `GF-663` §3 (1) with $g=b_0=\lceil 4/(d-e_0)\rceil\ge 5$ pays each large base ($b\ge b_0$, $k_b=1$) at rate $I(e_0)$ and pays each small base $2\le b<b_0$ **once** at rate $2e_0^2\lfloor M/k_b\rfloor$ (never multiplied by the program count). Multiplying by $2^{H(P_M)}$ via (1) yields (4). For $M\ge 2\max k_b$, $\lfloor M/k_b\rfloor\ge M/(2k_b)$, and absorbing $H(P_M)\ln 2$ and log-polynomial prefactors into half the minimum rate margin produces an effective geometric tail. Because the envelope $T_M$ is nondecreasing, any program of length $\le rN$ halting in $t(N)\le T_N$ steps on input $N$ whose base fails at any $M\ge N$ appears in (3) at length $M$; no monotonicity of $t$ is assumed.

### 3.3 A1 short literal winner (§4, lines 99–135)

- **Shell placement and wrap control:** With $Q=2^{\lfloor sM\rfloor}$ and $I(e_3)<\ln S<s\ln 2$, once $\lfloor sM\rfloor+2\le T_M$ every listed base $b\le Q+1$ satisfies $b<2^{T_M}$ and hence $b^i 2^{-P_M}<\delta_M$. Once $H_M'=\lceil S^M\rceil>2$ and $4S^M<2^{sM-1}$, $2H_M'-1<3S^M<4S^M<2^{sM-1}\le Q$, placing the shell $[H_M',2H_M')$ strictly inside $\{2,\dots,Q+1\}$. Forbidding any sample (including $i=0$) within circular distance $2\delta_M$ of $0$ at $z$ embeds every forbidden cell into $\{x':\mathrm{dist}(\{b^i x'\},\mathbb{Z})\le 3\delta_M\}$, costing at most $6M2^{sM}\delta_M$ in Lebesgue measure. Off this wrap event, $\{b^i x\}=\{b^i z\}+\eta_i$ with $\eta_i\in[0,\delta_M)$ in $[0,1)$ without wrapping, so order statistics and star discrepancy move by at most $\delta_M$. For $\delta_M<\min(e_2-e,e_3-e_2)$, avoiding both finite events certifies an instantaneous star failure at $e$, while the second event off the first embeds into all shell bases passing star at $e_3$.
- **`GF-664` transcription and effective slack (5):** All parameters ($p,\tau,u,v,A,\sigma,\eta,K_0,C,w$) and threshold inequalities ($L\ge\max(3,2+\lceil 1/\sigma\rceil,1+\lceil 2/(1-\tau)\rceil)$, $H_L'\ge 2K_0+2$, $2S^2 L(A/S^2)^L\le w$, $(1+1/L)^3 A/S<1$) match `notes/phase93/Effective/Selection.md` steps 1–4 verbatim ($A>1$ follows automatically from $D(\tau\Vert v)>0$). Combining with $2^{H(P_M)}$ yields (5), whose strict gap $\ln(S/A)>0$ and $sM-M^2\le -M$ ($M\ge s+1$) give computable geometric tails. A winner in $\{2,\dots,Q+1\}$ has length $\le\lfloor sN\rfloor+2$, so its literal uses $\le\lfloor sN\rfloor+3$ bits and $\le\lfloor sN\rfloor+4$ steps.

### 3.4 Original exclusions, selection, rates, and effectivity (§§5–6, lines 136–199)

- **Retained `GF-696` §4 exclusions (§5):** Moderate truncation ($P=M^{17}+10$, sample error $<2^{-10}<1/128$, 6-class deviation $>26/64$ with $2(26/64)^2/6=169/3072>(\ln 2)/16$), normality tests ($2\le b\le M$, $G=\lceil M^{1/8}\rceil$, truncated grid excess $>8/G$ catching true excess $>12/G$ and transferring to base-$b^G$ deviation $>4/G$ with exponent $\ge 2M^{5/8}$), long-output disjoint blocks $(n_i-s_0,n_i+s_0]$ with conditional closed-cell hit bound $p+5\cdot 2^{-s_0}\le p+1/M$ and tilt-$1/4$ bound (6), and collision event (7) paid once at cost $\le 2^{36}M^{-6}$ all verify exactly against `GF-696` §4.
- **Clopenness and conditional-sum selection (§6):** Every excluded event at length $M$ depends only on the first $P$ background bits and schedule words up to $K'=\max(K(P),32M)$ (or $\max(K(P),A_D M)$ in §8), since any $k>K(P)$ satisfies $d_k\ge 2^m>P$ and cannot touch any position $\le P$. Interleaving all source bits, the root sum is $<1/4<1/2$, parent sums equal child averages, and conditional tails are validly upper-bounded by $2^n$ times unconditional tails because $\Pr(v)=2^{-n}$. Dovetailing strict upper comparisons $<1/2$ terminates at every step, avoids every clopen excluded event (entering one would yield conditional term $1$), and computes $x$ via §2.
- **Rates, real tolerances, and effectivity:** The `1/16` intermediate rate at $2^N$ survives selection because $2^{d_N}$ succeeds on **every** schedule (excess $\ge(\lfloor N/2\rfloor+1-1/4)/N>1/2$ on $[0,1/(4N))$ with $q_N<N$ for $N\ge 256$), and its $O(N2^{N/16})$ decoder fits $2^N$ even after $O((T+1)\log_2(T+2))$ simulation overhead. Unclocked $O_x(1)$ follows from `GF-663` §1 / `GF-694` §3 using irrationality of $x$ (forced by absolute normality). Real tolerances squeeze cleanly between rationals while preserving strict clock margins $\liminf t(N)/N>a(e)$. Computable-onset claims are accurately qualified, including the halting-problem counterexample ($N^2$ except $0$ at the halting step) against uniform onsets over arbitrary computable clocks. (Minor 1 records the harmless off-by-one phrasing $\log_2 F\ge r'N$ on line 192.)

### 3.5 A2 frontier and Shannon entropy sharpness (§7, lines 200–227)

- **Actual-length domination frontier (8):** Replacing $T_M$ by the largest actual output bit length $B_M$ across all retained trials at $M$ (discarding overlong outputs whole and taking the maximum across retained earlier inputs $1\le N\le M$ for persistence) gives $m=\Theta(\log_2 M+\log_2(2+B_M))$ and $H(P)\sim 64m^2\log_2 m$ (verified by integral comparison of $\sum_{k\le 16m}(k/2)\log_2 k\sim\frac{1}{4}(16m)^2\log_2(16m)=64m^2\log_2 m$). Both directions of $H(P)=o(M)\iff\log_2(2+B_M)=o(\sqrt{M/\log_2 M})$ check out rigorously, and $B_M=2^{\lfloor\sqrt M\rfloor}$ indeed fails (8).
- **Shannon entropy loss comparison:** For $k\le k_1=16(m-4\lceil\log_2 m\rceil)$, $q_k d_k+h_k\le 16m\cdot 2^{m+1}/m^4+O(\log m)<2^{m-1}\le P$ eventually, so all windows are unclipped, while omitted indices $k_1<k\le 16m$ contribute $O(\log m)\cdot O(m\log m)=O(m\log^2 m)$ positions. Within each $k\ge 256$, $d_k\ge 2^{16}\gg h_k$ ensures disjoint windows. Across $k<k'$, conditioning on $d_k$ allows at most one $u_{k'}$ per position pair (probability $\le 2^{-\ell_{k'}}$), so expected total pair overlap converges to $O(1)$ independently of $P$. Truncated inclusion-exclusion gives $\mathbb{E}w\ge H(P)-O(m\log^2 m)$; combining $\mathcal{H}(X_P\mid S_P)=P-\mathbb{E}w$, $\mathcal{H}(S_P)=O(m^2)$, the chain rule, and the average log-likelihood inequality yields $H(P)-O(m^2)\le P-\mathcal{H}(X_P)\le\log_2\max_v 2^P\Pr(X_P=v)\le H(P)$, proving that optimal uniform domination and Shannon entropy loss share the exact leading term $64m^2\log_2 m$.

### 3.6 A2 tunable slope, interference lemma, and subexponential fast regime (§§8–9, lines 228–326)

- **Parameterized source and upper bound (9):** For rational $0<\beta<1$ and computable $0<\rho<a(\beta)$, taking $|\ell_k-\rho k|\le 2$ (exact floor for rational $\rho$, floor of a $1/4$-approximation for general computable $\rho$), $q_k=\lfloor\beta k\rfloor+2$ (keeping $+1$ for $\beta=1/2$), and $k_0$ large enough that $q_k\le k-1$ and $2^{\ell_k}\ge h_k$ yields $K=\lceil(m+2)/\rho_-\rceil$ (since $k>K\implies\ell_k>\rho_- k-2\ge m\implies d_k\ge 2^m>P$) and $H(P)\le K^2(2+\lceil\log_2 K\rceil)$. For rational $e$, $k=\lceil(eN+c_0)/\beta\rceil$ with $c_0>1+\beta/(4e)$ satisfies $q_k<N$ eventually (since $q_k<eN+c_0+\beta+2<N$ for $e<1$), $q_k\ge eN+c_0$ (verified for both $\beta\ne 1/2$ and $\beta=1/2$), and $N2^{-h_k}\le N/(4k)\le\beta/(4e)<c_0-1$, producing a strict star failure in $(\rho e/\beta)N+O(1)$ bits and $2^{(\rho e/\beta)N+O(\log N)}$ steps (the decoder consumes the remaining suffix as payload without approximating $\rho$).
- **Moderate grid, collisions, and touch price (10):** For $L<M^{16}$, replacing the 6-class bound by the endpoint grid (4) with $P=M(M^{16}+2)+M^2+20$ pays every $r<a(e)$ with $H(P)$ bounded by a computable cubic in $1+\log_2 M$. For $M^{16}\le L\le 2^{DM}$, setting $A_D=\lceil(D+4)/\rho_-\rceil+2$ and $M\ge\max(256,2A_D)$ verifies every constant: $\rho_- k-2\le DM+\log_2 M+1\implies k,j\le A_D M$, $h_k\le s_0+\lceil\log_2 A_D\rceil\implies s_0+h_k+1\le 3s_0-4<R=4s_0$, $(M^{16}-R)/(A_D M)\ge M^{14}$, collision cost $\le(A_D M)^6(4MR+1)\cdot 2/M^{14}\le 34A_D^6 M^{-6}$, single-touch automatic hits $c\le\beta k+3$, and touch probability $M(A_D M)(2R+1)2^{-\ell_k}\le 36A_D M^3 2^{-\rho k}$ (since $2^{-\ell_k}\le 4\cdot 2^{-\rho k}$ and $4(2R+1)\le 36M$).
- **Interference lemma (11) and affine exponent (12):** Verified completely in both regimes:
  - For $p\ge(1-e)/2$, the Bernoulli tilt gives $A=D(p+e\Vert p)\ge I(e)$ and $B=g(p)-g(1-p-e)\ge 0$ since $g'(u)=\ln(1+v)-v/(1+v)>0$ ($v=e/u>0$).
  - For $0<p<(1-e)/2$, $B(\lambda)$ is strictly concave with $B(0)=0$, $B'(0)=pe>0$, $B(+\infty)=-\infty$, hence has a unique root $\lambda>0$. Writing $z=\Lambda=p\lambda/(1-e)$ and $w=\lambda-z>z$ satisfies $E(z+w)/E(z)=1/(1-e)$ for $E(u)=(e^u-1)/u=\int_0^1 e^{tu}\,dt$. Log-convexity of $E$ by Cauchy–Schwarz yields $E(z+w)/E(z)\le E(2w)/E(w)=(e^w+1)/2$, hence $w\ge\ln((1+e)/(1-e))$ and $A=(z+w)(p+e)-z=ew\ge e\ln((1+e)/(1-e))=D(\frac{1+e}{2}\Vert\frac{1-e}{2})\ge I(e)$.
  - Finite rational cover of $[0,1-e+\delta]$ ($0<\delta<e$): checked at both endpoints ($p=0$: finite $\lambda>I(e)/e$; $p=1-e$: limits $-\ln(1-e)>I(e)$ and $-(1-e)\ln(1-e)>0$), certified via interval arithmetic, and for $2/M\le\delta$ no arc with $p\ge 1-e+\delta$ can exceed $M(p+e)-2$ hits.
  - Conditional moment bound: replacing $p$ by $p+1/M$ costs $\le(e^V-1)/M$ per trial via $h'(u)=(e^\lambda-1)/(1+u(e^\lambda-1))\le e^V-1$, rounding hits cost $\le 2V$, the affine identity $(1-\gamma/e)A+(\gamma/e)B=\lambda(p+e-\gamma)-(1-\gamma)\Lambda$ is exact, and both $c\le eM$ and $c>eM$ satisfy $\exp(2V+e^V+\xi M-I(e)(M-c/e)_+)$. Combining with $c\le\beta k+3$ and (10) gives (12) on both sides of $eM/\beta$ (handling earlier and later forced windows equally), and summing over no-touch plus $\le A_D M$ indices yields the exact factor $(M+1)^2(1+36A_D^2 M^4)M2^{rM+1}$.
- **Crossing (8) to $\log_2 t(N)=o(N)$ and $\log_2 B(N)=o(N)$ on the same point:** Adding the extra bit cap $2^{\lfloor\theta M\rfloor}$ on top of time $2^{DM}$ (with rational $\theta>0$ satisfying $I(e)(1-\beta\theta/(e\rho_-))>r\ln 2$) keeps every output within $\min(2^{DM},2^{\lfloor\theta M\rfloor})$, so **both** the $2^{DM}$ collision bound and the touching bound $\rho_- k\le\theta M+\log_2 M+3$ hold simultaneously (even if $\theta>D$). Off (7), $c\le\beta(\theta M+\log_2 M+3)/\rho_-+3$ directly gives exponential slack without needing (10). Persistence holds because $2^{\lfloor\theta N\rfloor}\le 2^{\lfloor\theta M\rfloor}$ is nondecreasing even when $B(N)$ or $t(N)$ is not. Setting $\beta=1/2,\rho=1/16$ uses the identical A1 source and retains all A1 rows on the same point.
- **Limits and separation from multi-slope staircases:** Crossover at the unique $e_*\in(0,\beta)$ with $a(e_*)/e_*=\rho/\beta$, decoder feasibility $\rho e/\beta<1$ at clock $2^N$, the $\theta$-capped lower rate $a(\beta)-(\theta/\rho)(a(\beta)-\rho)$ at $e=\beta$ (Minor 2 notes the rational-bracket detail for irrational $\rho$), impossibility of a strict intermediate rate $\rho\ge a(\beta)$ under $2^N$, and strict separation of separate-point tunability from multi-slope staircases on a single point are all rigorously established and honestly scoped.

### 3.7 Lean 4 finite interface for Package I (§10, lines 327–338)

All three targets are accurately stated, self-contained, and directly reusable in Lean 4 without real measures:
1. **Prefix count:** `Z_W` clearing `W : Finset (Fin P)` has fiber cardinality `0` or `2^|W|`; summing disjoint fibers over `E` and schedules of size `S` with `|W| <= H` gives `<= S * 2^H * |E|`, with `|W| <= H` via finite union subadditivity.
2. **Persistent trial union:** Image of `{1..M} × ⨆_{l=0}^h {0,1}^l` under a monotone bounded evaluator has cardinality `<= M(2^{h+1}-1)`; nondecreasing `h_N, T_N` transfer any persistent failure from `N <= M` with `t(N) <= T_N` into the `M`-level image, giving finite-space cost `<= B + M(2^{h+1}-1)A`.
3. **Underpowered clock:** Clean separation between impossibility for `min(t(N), B(N)) < L` and literal feasibility for `L <= B(N)` and `t(N) >= L + 2` (cost `<= L + 1`), explicitly leaving the two-step gap open.

## 4. Independent verifier audit and isolated replay

### 4.1 Static exactness audit (`notes/phase97/ThreeRates/verify.py`)

AST audit of `notes/phase97/ThreeRates/verify.py` (`8,630` bytes, `0` CR bytes, SHA-256 `338a031a7a6425b23e26fbae673aa8c2e2154f9038dd2dcd546aa8e8059fdf96`):
- Float literals: `0`
- Complex literals: `0`
- `/` (`ast.Div`) operators: `0`
- `/=` (`ast.AugAssign` with `ast.Div`) operators: `0`
- `assert` statements: `0` (all invariants enforced via `require(...)` raising `ValueError`)
- `float` / `complex` identifier references: `0`
- Imports: stdlib only (`collections`, `fractions`, `itertools`, `pathlib`, `sys`).

### 4.2 Isolated replay and deliberate corruption tests

Copied **only** `verify.py` and `expected.txt` to a fresh temporary directory outside the repository and executed under CPython `3.13.13`:

| Check | Command / mutation | Modes tested | Exit code | Result |
| --- | --- | --- | ---: | --- |
| Isolated replay | `python -I -B verify.py`, `python -I -B -O verify.py` | `-I -B`, `-I -B -O` | `0` | Exact `627`-byte LF stdout (`0` CR), empty stderr, byte-for-byte match with `expected.txt`, SHA-256 `bda728ab44ac8c1d7fc4321ba70cbeb5310a365d2148577f8745ebc48a5d2bfc` |
| Transcript self-check | `python -I -B verify.py expected.txt`, `python -I -B -O verify.py expected.txt` | `-I -B`, `-I -B -O` | `0` | Exact `627`-byte LF stdout, empty stderr |
| External corruption 1 | Flip 1 bit in copied `expected.txt` | `-I -B`, `-I -B -O` | `1` | Fail-closed `ValueError: transcript mismatch` |
| External corruption 2 | Pass extra CLI argument | `-I -B`, `-I -B -O` | `1` | Fail-closed `ValueError: arguments` |
| External mutation 1 | `charge_zero(1)` -> `charge_zero(0)` | `-I -B`, `-I -B -O` | `1` | Fail-closed `ValueError: zeroth` |
| External mutation 2 | `persistent(range(1, 6))` -> `persistent((5,))` | `-I -B`, `-I -B -O` | `1` | Fail-closed `ValueError: earlier input` |
| External mutation 3 | `output(d, bits, 1 << m)` -> `output(d, bits[:-1], 1 << m)` | `-I -B`, `-I -B -O` | `1` | Fail-closed `ValueError: truncated output` |
| External mutation 4 | `output(d, bits, 1 << m)` -> `output(d, bits, 1 << root(m, 3))` | `-I -B`, `-I -B -O` | `1` | Fail-closed `ValueError: underpowered clock` |
| External mutation 5 | `long_stride + 2 * m * radius + 1` -> `long_stride + 2 * m * radius` | `-I -B`, `-I -B -O` | `1` | Fail-closed `ValueError: near touch` |
| External mutation 6 | `Fraction(1, 128)` -> `Fraction(1, 129)` | `-I -B`, `-I -B -O` | `1` | Fail-closed `ValueError: tail` |
