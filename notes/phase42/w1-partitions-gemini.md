# Phase 42 · Campaign II · Track C (`W1-C-Partitions-Gemini`) — Completed Packet Information, Selective $\mathbb{Z}[1/S]$ Prime Retention, Partition Trade-Off Limitations, and a Stretched-Exponential Uniform Bank Deadline

**Agent:** `W1-C-Partitions-Gemini` (independent dual approach, Campaign II, Tracks C4–C6 + independent C1 angle).
**Base commit:** `eb33c1803a9f890a88fc9037f0f5de27de94f154` on `research/phase-42-arithmetic-optimization` (worktree branch `t3/partitions-gemini-packet-info`).
**Companion verifier:** [`scripts/phase42_partitions_gemini.py`](../../scripts/phase42_partitions_gemini.py) — pure standard-library `int` / `fractions.Fraction` arithmetic with embedded AST audit (`python -B scripts/phase42_partitions_gemini.py`: **20,055 exact checks passed**, 0 float/complex literals, 0 `/` true divisions, 0 `**` operators, 0 `math` imports/calls, exit 0).
**Scope notice.** This note modifies no registry entries, no benchmark statuses in `BC-01`…`BC-50`, and no manuscripts. Every finite computation is a **Finite certificate** for the stated finite sample only and never establishes an asymptotic property or a digit law of $\ln 2$ or any classical constant. **Cross-provider AI review is not independent human peer review.**

---

## Campaign §6 structured header

| §6 Field | Content |
|---|---|
| **Exact mathematical target** | (C1 angle) Sharpen the Phase 41 subpower closing deadline $M_N \le N \exp((2\ln 2 + o(1))\ln N / \ln\ln N)$ (`GF-245`) for positive dyadic partitions of $\ln 2 = \sum_{n \ge 1} 1/(n 2^n)$ and its companion series. (C4) Determine the exact relationship between reduced dyadic exponent $R_G$, nominal envelope $E_G = \max_{n \in G}(n + v_2(n))$, and max index $M_G = \max G$ (settling Phase 41 Open Problem 6: whether $R_G \ge M_G$ always holds); determine global bounds on actual reduced-support overlap multiplicity $\mu_{\mathcal{G}}(t)$, open-group count $\Omega_{\mathcal{G}}(N)$, carries $C_t$, and simple packet structures; and establish exact arithmetic conditions yielding zero or controlled finite-state dimension $\operatorname{Dim}_{FS}$ for overlapping positive $b$-adic packet sums. (C5) Construct selective $\mathbb{Z}[1/S]$-partitions ($S = \{2, p\}$), quantify their finite/constant/polylog accelerations and fixed-$S$ limits, and test which transfer routes from a protected off-radix prime $p$ into `CR-01` / `OP-09` / `GF-177` / `AC-01` meet exact obstructions. (C6) Establish quantitative trade-off theorems linking $M_N$, $|G|$, $R_G$, numerator width $w_G$, $\mu_{\mathcal{G}}(t)$, $\Omega_{\mathcal{G}}(N)$, observation accuracy $L(N)$, and conserved unfinished odd-denominator bit length (`GF-248`, `BA-121`), strictly separating denominator bit length from intrinsic digit entropy. |
| **Established inputs** | Repository results: `GF-245` ($M_N \le N\exp((2\ln 2+o(1))\ln N/\ln\ln N)$ via Fourier + recurrence + divisor bound), `GF-246` ($M_N \ge N(\log_2 N - 2\log_2\log_2 N - O(1))$ and general-radix / $\operatorname{Li}_s$ obstructions), `GF-248` / `BA-121` (kernel-verified odd-denominator conservation of unfinished aggregate $U_N$, strictly distinguished from intrinsic digit entropy), `GF-259` (binomial $\sqrt{2}$ overflow and sparse Lambert zero dimension), `CR-01` / `GF-177` (cyclotomic normality & dimension classification), `OP-08` / `OP-09` / `OP-11` (prime-power grids, full-support normal Liouville series, superpolynomial Taylor periods), `AC-01` / `AC-03` (rational-orbit certificates & overlap rigidity), `CC-50` (irrationality-exponent approximation window bound), and Phase 38 §D5–D7 (`notes/phase38/w1-partitions-sol.md`: CRT selective retention, carry control from overlap, BBP slot rays). **External inputs:** Prime number theorem with classical de la Vallée Poussin error term; Chebyshev's elementary prime count $\pi(Q) \le 2Q/\ln Q$; Rosser–Schoenfeld $\psi(k) < 1.04 k$; Marcovecchio's irrationality exponent $\mu(\ln 2) < 3.57455391$ (Acta Arith. 139, 2009); Stoneham / `CR-01` normality of $T_1^{(p)}$; Kronecker / Dirichlet approximation for irrational $\log_2 p$; Bourke–Hitchcock–Vinodchandran aligned block-entropy characterization of $\operatorname{Dim}_{FS}$ (Theor. Comput. Sci. 349, 2005) and Doty–Lutz–Nandakumar rational-translation invariance of $\operatorname{Dim}_{FS}$ (Inform. and Comput. 205, 2007). |
| **Current decisive obstruction** | (C1) Astra's Phase 41 bank lemma (`GF-245`) bounded surviving indices $k \mid v$ by the unrestricted divisor count $\tau(|v|) \le \exp((\ln 2+o(1))L/l)$ and factor heights by $d$-point interpolation ($O(d\ln d)$), stalling at $\ln H \asymp L/l$. (C4) Reduced exponents $R_G < E_G$ arise from cascading 2-adic ties in $f(n) = n + v_2(n)$ while clean binary cuts fail under $R_G \ge (1+\varepsilon) M_G / \log_2 M_G$ because every covered prefix $[1, N]$ forces $M_N \ge (1-o(1))N\log_2 N$. (C5) Even after clearing every odd prime $\ell \ne p$ into $\mathbb{Z}[1/\{2,p\}]$, under a whole-union lower bound $R_{\mathcal{F}} \ge (1+\varepsilon)M_{\mathcal{F}}/\log_2 M_{\mathcal{F}}$ the forced closing delay $M_{\mathcal{F}} \ge (1-o(1))N_0\log_2 N_0$ pushes the dyadic preperiod $R_{\mathcal{F}}$ strictly past the absolute-shifted-real-error ceiling $t_{\max} = N_0 + \lceil \log_2(N_0+1)\rceil$; independently, for single-model real-error approximations $|\ln 2 - W_{\mathcal{F}}| < 2^{-(t+T)}$ with $R_{\mathcal{F}} \le t$ and $p^{e_{\mathcal{F}}} = t^{O(1)}$, $\mu(\ln 2) < 3.57455391$ excludes diverging gap ratios and $p \ge 5$ full cells (while general mean-error circle models, short overlaps, and unrestricted transfer remain **Open**). (C6) Top-band primes $(N/2, N]$ and subset-sum counting simultaneously couple $M_N$, $|G|$, $\Omega_{\mathcal{G}}(N)$, $\mu_{\mathcal{G}}(t)$, and $w_G$. |
| **Proposed method** | (C1) Combine a self-contained 3-line Blaschke-product proof of Landau–Mignotte factor heights (re-applied after Bézout gives $\deg f < r$) with Rankin's short-divisor trick on $D(|v|; H) = \#\{k \mid |v| : k \le H\}$, simultaneously breaking both the $O(d\ln d)$ and $\tau(|v|)$ barriers down to $\ln H = C L^{2/3} l^{1/3}$. (C4) Analyze the recursive congruence tower of $f(n) = n + v_2(n)$, prove an exact stepwise positive-integer depth-drop bound on $G_{\text{deep}}$, construct explicit cubic unbounded-drop groups $E = x^3$ and concrete finite refutations of $R_G \ge M_G$, and introduce recursive stage cutoffs $X_{k+1} = R_{G_k} + 1$ with power-of-two markers to attain $\mu \le 2$, $\Omega \le 2$, and $C_t \le 1$ globally. (C5) Exploit logarithmic density of $\{2^a p^b\}$ for constructive $\mathbb{Z}[1/\{2,p\}]$ acceleration, prove polynomial $\mathbb{Z}[1/S]$ polylog rescue via squarefree $(s+1)$-prime-product banks, and combine closing-index lower bounds, absolute-error/preperiod disjointness, retention period overflow, scoped `CC-50` ($\mu(\ln 2)$), and scoped `AC-03` rigidity for four exact obstructions. (C6) Restrict the prime-counting argument to size-bounded subsets $\sum_{j < r} \binom{k-1}{j}$ and pair pigeonhole on $(N/2, N]$ with exact support endpoints. |
| **Independent alternative** | (C1) Short-window exponential-sum estimates for $\sum_{m \in W} e_p(a B^m / m)$ over windows of length $L \ll \exp(L^{2/3})$ (remains **Open**). (C4) Adaptive greedy stage construction with $X_{k+1} = R_{G_k} + 1$ (proved to terminate and verified to achieve $\mu \le 2, \Omega \le 2, C_t \le 1$ on Stages $0..4$, asymptotic deadline **Open**). (C5) Direct CRT single-ray grouping $d = d_0 p^{2j}$ (Phase 38 §D5/D7, exponential deadline $N b^{N^s - 1}$ without Fourier analysis). |
| **Weakest sufficient new theorem** | (C1) Theorem 1.3: uniform subset-sum coverage of $\mathbb{F}_p$ by $\{B^m/m : H \le m < 2H\}$ at $H = \lceil \exp(C L^{2/3} l^{1/3})\rceil$. (C4) Theorem 2.2 (exact depth-drop bound + disproof of $R_G \ge M_G$) and Theorem 2.3 (universal $\min\limsup \Omega = 2$, $\min\limsup \mu = 2$ under $R_G \ge (1+\varepsilon)M_G/\log_2 M_G$, and simultaneous attainment). (C5) Theorem 3.2 (four scoped template-match obstructions for $\mathbb{Z}[1/\{2,p\}]$). (C6) Theorems 4.1–4.4 (quantitative multi-parameter trade-offs). |
| **Evidence classification** | **Paper proof:** Lemma 1.1, Lemma 1.2, Theorem 1.3, Corollary 1.4, Theorem 2.1, Theorem 2.2(a,c), Theorem 2.3(a–d), Theorem 2.4(a,b), Theorem 3.1(a–d), Theorem 3.2(I–IV), Theorems 4.1–4.4, Proposition 4.5 (explicitly noting every **External input** where invoked). **Finite certificate:** All 20,055 exact integer/`Fraction` checks in `scripts/phase42_partitions_gemini.py` (including Theorem 2.2(b) refutations $G_{91}, G_{171}, G_{715}$, greedy-variant Stage 0–4 $\mu \le 2$ partition + first nontrivial marker stage, $\mathbb{Z}[1/S]$ comparative runs, `Li_3(2/3)` rescue $\{5, 10, 30, 90\}$ with den $3^{96}$, and scoped template-obstruction replays). **Conditional:** None of the main theorems are conditional; conditional items (e.g., optimal $M_N \le C N \log_2 N$ hypotheses inside Theorem 4.1(3)) are explicitly tagged. **External input:** Named per theorem above and in-text. **Open:** Polylogarithmic bank width $H(p) = O((\log p)^\kappa)$, closing deadline $M_N = O(N \log N)$, packet-alphabet entropy $\gamma < 1/2$ for $\ln 2$, unrestricted $R_G = o(M_G / \log M_G)$ existence and unrestricted $\limsup \mu \ge 2$, unrestricted $\mathbb{Z}[1/\{2,p\}]$-partition transfer to `CR-01`/`OP-09`/`GF-177`/`AC-01`, and all digit/normality laws for $\ln 2$. **Kernel-verified / Lean-supported:** none new. |

---

## Summary of headline results

| ID (local) | Result | Evidence label | Objective |
|---|---|---|---|
| **C1-1** | **Stretched-exponential uniform bank lemma & deadline:** $H(p) \le \lceil \exp(C L^{2/3} l^{1/3})\rceil$ (any $C > C_*^{\mathrm{Cheb}} \in (4.440018, 4.440019)$ with elementary Chebyshev, e.g. $C = 5$; any $C > C_*^{\mathrm{PNT}} \in (3.613559, 3.613560)$ with PNT, e.g. $C = 4$, using parameter-dependent margin $-\eta(C)$), strictly improving `GF-245`'s $\exp((2\ln 2 + o(1)) L / l)$, yielding $M_N \le N \exp((C + o(1))(\ln N)^{2/3}(\ln\ln N)^{1/3})$ for $\ln 2$ and all `GF-245` companions. | Paper proof + External input (Chebyshev or PNT) + Finite certificate (S1) | 3 |
| **C4-1** | **Exact preimage tower & density of $f(n) = n + v_2(n)$:** recursive tie compatibility $v_2(v_2 - v_1) = v_1$, sharp tower $|f^{-1}(E)| \le \log^*(E) + O(1)$ (records $1, 3, 11, 2059$), exact disjoint-union decomposition $\operatorname{im}(f) = \bigsqcup_{v \notin \operatorname{im}(f)} (v + 2^v + 2^{v+1}\mathbb{Z}_{\ge 0})$ of density $\delta = 0.65882305\ldots$ | Paper proof + Finite certificate (S2) | 3 |
| **C4-2** | **Disproof of Phase 41 Open Problem 6 ($R_G \ge M_G$ is FALSE), unbounded drop, and exact deep-tail bound:** $E_G - R_G \le \sum (1 + \lfloor \log_2(D_i/\operatorname{odd}(m_i))\rfloor) \le \binom{k}{2}\log_2 M_G + k - 1$ ($k = |G_{\text{deep}}|$, holding with any odd reduced denominator $Q_G$); sharp $k=2$ equality at $G_{171}$ ($M=171, R=163$, drop $8 = \lfloor\log_2 171\rfloor+1$); explicit witness $G_{91}$ ($|G|=9, M=91, R=88$); $k=3$ cascade $G_{715}$ ($|G|=17, M=715, R=702$, drop $13 > 10$); infinite cubic family with $M_G - R_G \ge (\frac{1}{3}-\delta)\log_2 M_G \to \infty$. | Paper proof + Finite certificate (S2) | 3, 4 |
| **C4-3** | **Overlap & open-group dichotomy ($\min \limsup \Omega = 2$ universally; $\min \limsup \mu = 2$ under $R_G$ lower bound):** Universally $\limsup \Omega_{\mathcal{G}}(N) \ge 2$ for every fixed finite $S$; under $R_G \ge \frac{(1+\varepsilon)M_G}{\log_2 M_G}$, no infinitely many clean cuts and $\limsup \mu_{\mathcal{G}}(t) \ge 2$. Simultaneously attained in this class by the marker partition $\mathcal{G}^*$ with $\max_t \mu = 2$, $\max_N \Omega = 2$, carries **$C_t \in \{0, 1\}$** everywhere, and $M_N \le N\exp((2C+o(1))(\ln N)^{2/3}(\ln\ln N)^{1/3})$. | Paper proof + External input (PNT) + Finite certificate (S3) | 3, 4 |
| **C4-4** | **Simple packet classification & overlapping packet $\operatorname{Dim}_{FS}$ criteria:** Complete classification of 2-term dyadic groups ($d_1=d_2=d$, $d \mid 2^E + 1$, excluding all $p \equiv 7 \pmod 8$ and $15$; in $[1, 200]$: $21$ nontrivial + $28$ power-of-$2$ pairs $= 49$ total); 1-bit non-singleton obstructions; three exact aligned-block criteria (raw popcount, empty-gap carry buffer, bounded-overlap packet-alphabet transfer $\operatorname{Dim}_{FS} \le \min(1, K\gamma)$) lifting Phase 41 Sonnet Thm 4.2 to overlapping packets. | Paper proof + External input (Bourke–Hitchcock–Vinodchandran) + Finite certificate (S3) | 3, 4 |
| **C5-1** | **Constructive selective $\mathbb{Z}[1/S]$ partitions:** Logarithmic-density $\{2,p\}$-smooth lifts cut bank prefactors from $64 N H(8N)$ to $(4+\varepsilon) N H((2+\varepsilon)N)$ for the same monotone $H$; full smooth-singleton & Stoneham-isolating $\mathbb{Z}[1/\{2,p\}]$ partitions (plus separate released-marker prescribed-depth variant at strictly dominant depth); unconditional $\mathbb{Z}[1/S]$-rescue of $\mathbb{Z}[1/b]$-impossible polylogs $\operatorname{Li}_3(2/3)$ and $\operatorname{Li}_4(3/4)$ with $M_N = O(N^{s+2})$ via $(s+1)$-prime-product banks (witness $\{5,10,30,90\}$ with den $3^{96}$); honest fixed-$S$ invariance of $M_N \ge N(\log_2 N - 2\log_2\log_2 N - O_S(1))$. | Paper proof + External input (Kronecker/Dirichlet, PNT) + Finite certificate (S4) | 3 |
| **C5-2** | **Crucial C5 test — Four scoped template-match obstructions for $\mathbb{Z}[1/\{2, p\}]$:** (I) Absolute-shifted-real-error ceiling $t_{\max} < R_{\mathcal{F}}$ whenever the *whole union* obeys $R_{\mathcal{F}} \ge \frac{(1+\varepsilon)M_{\mathcal{F}}}{\log_2 M_{\mathcal{F}}}$ (else superlinear collapse $R_{\mathcal{F}}/M_{\mathcal{F}} \le (1+o(1))/\log_2 M_{\mathcal{F}}$); (II) Complete-period overflow $P_{\mathcal{F}} \gg_p N_0 \log_2 N_0 \gg t_{\max}$ within the absolute-error window under near-maximal retention $e_{\mathcal{F}} \ge \lfloor \log_p M_{\mathcal{F}}\rfloor - c$ ($P_{\mathcal{F}} = 1$ if $e_{\mathcal{F}} = 0$); (III) Irrationality-exponent bound (`CC-50` + Marcovecchio $\mu(\ln 2) < 3.57455391$) excluding diverging gap ratios and $p \ge 5$ full single-model cells for single-model real-error approximations with $|\ln 2 - W_{\mathcal{F}}| < 2^{-(t+T)}$, $R_{\mathcal{F}} \le t$, $p^{e_{\mathcal{F}}} = t^{O(1)}$ (no exclusion for general mean-error circle models); (IV) Unprotected-prime conservation (`GF-248`/`OP-11`), `AC-03` constant-denominator rigidity for periodic aligned chains with *both* denominators polynomial in the *actual overlap length* and vanishing combined mean error on that overlap (leaving disjoint blocks and short overlaps open), and sufficiency (not necessity) of $\ln 2 - T_1^{(p)} \in \mathcal{D}_2$ for Stoneham transfer. Unrestricted transfer remains **Open**. | Paper proof + External input (PNT, Marcovecchio 2009) + Finite certificate (S5) | 4 |
| **C6-1** | **Quantitative partition trade-off limitations:** (a) Bounded group size $|G| \le r$ forces $M_N \gg_r N^{1+1/r}(\ln N)^{-1/r}$; $M_N = N^{1+o(1)}$ forces $K_N \to \infty$; $M_N \le C N \log_2 N$ forces $H_2(\min(1/2, (K_N - 1)/(k_N - 1))) \ge (1-o(1))/C$ (at $C=1$, $K_N \ge (\frac{1}{2}-o(1))\log_2 N$). (b) $\Omega_{\mathcal{G}}(N) \max_{\text{open}} |G| \ge (\frac{1}{2}-o(1))N/\ln N$ and $\mu_{\mathcal{G}}(t_N) K_N \ge (\frac{1}{2}-o(1))N/\ln N$ (under $R_G \ge 3M_G/\log_2 M_G$). (c) $E_G - R_G \ge \Delta \implies |G_{\text{deep}}| \ge \sqrt{2\Delta/\log_2 M_G} - O(1)$. (d) Efficiency $L(N)/R(D_N) = O(1/\log N)$ (under $R(D_N) \ge cN$) and $L(W_N)/R(W_N) = O(1/\log N)$ (under $R(W_N) \ge cM_N$), odd-denominator-to-accuracy ratio $\ge (\frac{1}{\ln 2}-o(1))\log_2 N \approx 1.44\log_2 N$, and strict decoupling of rational denominator bit length from $\operatorname{Dim}_{FS}$ via $z_{\text{sq}} = \sum (2^{k^2}-1)^{-1}$ (top-band $\Phi_{k^2}(2)$ mass $\gg N^3$, carry $C_M = O(\sqrt{M})$) vs $T_1^{(3)}$. | Paper proof + External input (PNT, Rosser–Schoenfeld, Stoneham, Doty–Lutz–Nandakumar) + Finite certificate (S6) | 4 |

---

## Conventions and notation

Throughout, $a_n = 1/(n 2^n)$ for $n \ge 1$, so $\ln 2 = \sum_{n=1}^{\infty} a_n$. Logs are natural ($\ln$) unless base $2$ ($\log_2$) or base $p$ ($\log_p$) is displayed. For a positive integer $n$, write $v_p(n)$ for its $p$-adic valuation, $\operatorname{odd}(n) = n / 2^{v_2(n)}$ for its odd part, and $f(n) := n + v_2(n)$ for the binary depth of $a_n$ (so $v_2(a_n) = -f(n)$). For a finite set of primes $S \ni 2$, write $\mathbb{Z}[1/S]$ for the subring of rationals whose reduced denominator has all prime factors in $S$.

A **positive $\mathbb{Z}[1/S]$-partition** $\mathcal{G}$ of $\ln 2$ is a partition of $\mathbb{N}_{\ge 1}$ into finite nonempty sets $G$ (each original index used once with coefficient $1$) such that $v_G := \sum_{n \in G} a_n \in \mathbb{Z}[1/S]$. When $S = \{2\}$, we call $\mathcal{G}$ a **positive dyadic partition**. For each group $G$:
- $u_G := \min G$, $M_G := \max G$, and $E_G := \max_{n \in G} f(n)$ (nominal binary depth envelope);
- writing $v_G = A_G / (2^{R_G} Q_G)$ in lowest terms with $Q_G$ odd supported in $S$ and $\gcd(A_G, 2^{R_G} Q_G) = 1$ (where $R_G := \max(0, -v_2(v_G))$), $2^{R_G}$ is the **exact reduced dyadic denominator** (the preperiod length in base $2$);
- when $v_G \in \mathbb{Z}[1/2]$ ($Q_G = 1$, $A_G$ odd, $R_G \ge 1$), the **numerator bit length** is $w_G := \operatorname{bitlen}(A_G) = \lfloor \log_2 A_G \rfloor + 1$, the **first occupied binary position** is $\alpha_G := R_G - w_G + 1 = \lceil -\log_2 v_G \rceil$ (satisfying $2^{-\alpha_G} \le v_G < 2^{1-\alpha_G}$, counting positions after the binary point from $1$), and the **actual digit-support interval** is $[\alpha_G, R_G]$ (both endpoints carry binary digit $1$).

For a partition $\mathcal{G}$ and integers $N, t \ge 1$:
- $M_N(\mathcal{G}) := \max\{M_G : G \in \mathcal{G},\, G \cap [1, N] \ne \emptyset\}$ is the **chronological closing deadline**;
- $K_N(\mathcal{G}) := \max\{|G| : G \in \mathcal{G},\, G \cap [1, N] \ne \emptyset\}$ is the **maximum group size** meeting $[1, N]$;
- $\Omega_{\mathcal{G}}(N) := \#\{G \in \mathcal{G} : u_G \le N < M_G\}$ is the number of **open groups** at cutoff $N$;
- $\mu_{\mathcal{G}}(t) := \#\{G \in \mathcal{G} : \alpha_G \le t \le R_G\}$ is the **actual reduced-support overlap multiplicity** at binary column $t$;
- $D_N := \sum_{M_G \le N} v_G$ is the completed prefix sum at cutoff $N$, $U_N := \sum_{n \le N} a_n - D_N$ is the unfinished chronological aggregate, and $L(N) := -\log_2(\ln 2 - D_N)$ is the **observation accuracy**. Whenever $U_N > 0$ — in particular for every $N > \max(2, 2\max S)$, where Bertrand's postulate supplies an unprotected unfinished prime $p \in (N/2, N] \setminus S$, forcing $U_N \ge a_p \ge a_N > 2^{-N}/(N+1) > \sum_{n > N} a_n$ — we have $U_N < \ln 2 - D_N < 2 U_N$, so $L(N)$ agrees with $-\log_2 U_N$ within $1$ bit ($-\log_2 U_N - 1 < L(N) < -\log_2 U_N$).

---

## 1. Independent C1 angle: stretched-exponential uniform bank lemma and sharpened deadline

In Phase 41 (`GF-245`, [`notes/phase41/w3-cross-track-exploitation-astra.md`](../phase41/w3-cross-track-exploitation-astra.md) §3), Astra proved uniform subset-sum coverage of $\mathbb{F}_p$ by $\{B^m/m : H \le m < 2H\}$ at $H = \lceil \exp(C L / l) \rceil$ for every $C > 2 \ln 2$, where $L = \ln p$ and $l = \ln L$. That proof meets two ceilings at $\ln H \asymp L/l$:
1. bounding the height of an irreducible factor $f \mid P$ via integer interpolation at $d + 1$ points costs $O(d \ln d)$ in the log height; and
2. bounding surviving indices $k \mid |v|$ by the unrestricted divisor count $\tau(|v|) \le \exp((\ln 2 + o(1)) L / l)$ counts divisors of $|v|$ up to $p$, ignoring that $k \le 2 H \ll p$.

We break **both** ceilings simultaneously with two elementary tools: a self-contained 3-line Blaschke-product proof of Landau–Mignotte's factor-height bound (re-applied after Bézout restricts $\deg f < r$), and Rankin's short-divisor bound for $D(|v|; H) := \#\{k \mid |v| : 1 \le k \le H\}$. Remarkably, both refined bottlenecks meet at the exact same stretched-exponential scale $\ln H \asymp L^{2/3} l^{1/3}$.

### Lemma 1.1 (Self-contained Landau–Mignotte factor height; Paper proof)

Let $P \in \mathbb{Z}[x]$ be nonzero of degree at most $d$, and let $f \in \mathbb{Z}[x]$ divide $P$ in $\mathbb{Z}[x]$ with $m = \deg f$. Writing $\|F\|_\infty := \max_j |F_j|$ and $\|F\|_2 := (\sum_j |F_j|^2)^{1/2}$, we have
$$
\|f\|_\infty \;\le\; 2^m \, \|P\|_2 \;\le\; 2^m \sqrt{d + 1}\, \|P\|_\infty .
$$

*Proof.* For any nonzero $F(z) = a \prod_{i=1}^{s}(z - \gamma_i) \in \mathbb{C}[z]$, define the Mahler measure $M(F) := |a| \prod_{i=1}^{s} \max(1, |\gamma_i|)$ and the reflected polynomial
$$
G(z) := a \prod_{|\gamma_i| \le 1}(z - \gamma_i) \prod_{|\gamma_i| > 1}(1 - \overline{\gamma_i}\, z) .
$$
For every $z$ on the unit circle $|z| = 1$, $\overline{z} = z^{-1}$ gives $|1 - \overline{\gamma_i} z| = |z| \cdot |z^{-1} - \overline{\gamma_i}| = |\overline{z - \gamma_i}| = |z - \gamma_i|$, so $|G(z)| = |F(z)|$ everywhere on $|z| = 1$. By finite Parseval orthogonality of $\{e^{2\pi i j \theta}\}$, $\|G\|_2^2 = \int_0^1 |G(e^{2\pi i \theta})|^2\, d\theta = \int_0^1 |F(e^{2\pi i \theta})|^2\, d\theta = \|F\|_2^2$. Meanwhile the leading coefficient of $G$ has modulus $|a| \prod_{|\gamma_i| > 1} |\overline{\gamma_i}| = M(F)$, so $M(F) \le \|G\|_2 = \|F\|_2$.

Writing $P = f g$ in $\mathbb{Z}[x]$, the leading coefficient of $g$ is a nonzero integer, hence $M(g) \ge 1$ and $M(f) \le M(f) M(g) = M(P) \le \|P\|_2 \le \sqrt{d + 1}\,\|P\|_\infty$. Expanding $f(z) = b \prod_{i=1}^m (z - \beta_i)$, each coefficient has modulus at most $\binom{m}{j} |b| \prod_{i=1}^m \max(1, |\beta_i|) \le 2^m M(f)$, proving the lemma. $\square$

### Lemma 1.2 (Rankin short-divisor bound; Paper proof + External input: Chebyshev or PNT)

For every positive integer $v \ge 2$, real $H \ge 1$, real $\sigma > 0$, and real cutoff $Q \ge 2$, the number of divisors $D(v; H) := \#\{k \mid v : 1 \le k \le H\}$ satisfies
$$
\ln D(v; H) \;\le\; \sigma \ln H \;+\; \pi(Q)\,\ln\bigl(1 + \log_2 v\bigr) \;+\; \frac{\ln v}{\ln Q}\, Q^{-\sigma} .
$$

*Proof.* By Rankin's trick,
$$
D(v; H) \;\le\; \sum_{k \mid v} \left(\frac{H}{k}\right)^{\sigma} \;=\; H^{\sigma} \prod_{q^a \parallel v} \left(1 + q^{-\sigma} + \dots + q^{-a\sigma}\right) .
$$
Split the prime-power factors $q^a \parallel v$ at $Q$. For each $q \le Q$, $a \le \log_2 v$, so the factor is at most $a + 1 \le 1 + \log_2 v$, contributing at most $\pi(Q)\ln(1 + \log_2 v)$ to $\ln D(v; H)$. For each $q > Q$, since $\binom{a}{j} \ge 1$ for $0 \le j \le a$, we have $1 + q^{-\sigma} + \dots + q^{-a\sigma} \le (1 + q^{-\sigma})^a \le (1 + Q^{-\sigma})^a \le \exp(a Q^{-\sigma})$. Summing $a$ over $q > Q$ uses $(\ln Q)\sum_{q^a \parallel v,\, q > Q} a \le \sum_{q^a \parallel v} a \ln q = \ln v$, giving the third term. $\square$

### Theorem 1.3 (Stretched-exponential uniform bank lemma; Paper proof + External input: Chebyshev or PNT)

Write $L = \ln p$ and $l = \ln L$. Let $C > C_*^{\mathrm{Cheb}}$ where $C_*^{\mathrm{Cheb}} \in (4.440018, 4.440019)$ is the unique positive root of
$$
\frac{8 \ln 2}{C^3} \;+\; \frac{3\cdot (27/16)^{1/3} e}{C} \;=\; \frac{9}{4}
$$
(for example $C = 5$, using only elementary Chebyshev $\pi(Q) \le 2Q/\ln Q$ as **External input**; using the prime number theorem $\pi(Q) \sim Q/\ln Q$ as **External input**, every $C > C_*^{\mathrm{PNT}} \in (3.613559, 3.613560)$, for example $C = 4$, suffices). Set
$$
H \;=\; \left\lceil \exp\bigl(C\, L^{2/3} l^{1/3}\bigr) \right\rceil .
$$
Then for all sufficiently large primes $p$ and **every** $B \in \mathbb{F}_p^\times$, each of the two indexed banks
$$
\bigl\{B^m / m : H \le m < 2H\bigr\}, \qquad
\bigl\{B^{(m-1)/2} / m : H \le m < 2H,\; m \text{ odd}\bigr\}
$$
separately has subset sums filling $\mathbb{F}_p$.

*Proof.* Put $\Psi := \ln H = C L^{2/3} l^{1/3} + O(H^{-1})$. Fix small $\delta > 0$ (chosen after $C$ so the strict margin below stays negative) and set
$$
\alpha := \frac{1}{2} - \frac{\delta}{l}, \qquad
\sigma := \frac{1}{2} - \frac{b}{l}, \qquad
r := \left\lceil \frac{(1 + \delta) L}{\alpha \Psi} \right\rceil, \qquad
d := \left\lfloor \frac{(1 - \delta) \alpha \Psi}{\ln 2} \right\rfloor,
$$
with $b = 9/4$ and an odd integer $J \in [8(d + r + 1), 8(d + r + 1) + 2]$. Note that $r \asymp L^{1/3} l^{-1/3}$ and $d \asymp J \asymp \Psi \asymp L^{2/3} l^{1/3}$, so $r \ll d \asymp \Psi \ll L$.

**Step 1 (Fourier inversion and good indices).** Suppose some target in $\mathbb{F}_p$ is not a subset sum of the chosen bank. Giving each element an independent fair $\{0,1\}$ inclusion bit, Fourier inversion yields $t \in \mathbb{F}_p^\times$ such that $\prod_m |\cos(\pi y_m / p)| \ge 1/(p - 1)$, where $y_m \in (-p/2, p/2)$ is the centered integer representative of the dilated bank element at index $m$. Since $|\cos(\pi x)| \le \exp(-2 x^2)$ for $|x| \le 1/2$ (from $\sin(\pi |x|) \ge 2|x|$), we get $\sum_m (y_m / p)^2 \le \frac{1}{2}\ln(p - 1) < L/2$. Call $m$ *good* if $|y_m| \le p H^{-\alpha}$; at most $\frac{1}{2} L H^{2\alpha}$ bank indices fail to be good.

**Step 2 (Short odd progressions).** For odd $k \in [H/J, 5H/(4J)]$, every index $(J + 2i)k$ ($0 \le i \le d + r$) is odd and lies in $[H, \frac{25}{16} H) \subset [H, 2H)$. For each fixed $i$, $k \mapsto (J + 2i)k$ is injective, so at most $(d + r + 1)\frac{L}{2} H^{2\alpha}$ choices of $k$ fail a good-index test. Since $J(d + r + 1) L H^{2\alpha - 1} \le O(L^3) \exp(-2\delta \Psi / l) = o(1)$, at least $\frac{H}{10 J}$ odd integers $k \in [H/J, 5H/(4J)]$ survive with all $(J + 2i)k$ good.

**Step 3 (Exact integer recurrence of degree $< r$).** Fix a surviving $k$. Set $z_i := (J + 2i) y_{(J + 2i)k}$ for $0 \le i \le d + r$. Then $z_i \not\equiv 0 \pmod p$ (since $p > 2H > (J + 2i)k$ and $t, B \not\equiv 0 \pmod p$), $z_i \equiv z_0 R^i \pmod p$ with $R = B^{2k}$ in the first bank and $R = B^k$ in the second, and $|z_i| \le 2 J p H^{-\alpha}$. Every $r \times r$ minor of $(z_{i+j})_{0 \le i \le d,\, 0 \le j < r}$ is divisible by $p^{r-1}$ (subtract $R^j$ times column $0$ from column $j$). Its absolute value is at most $r!(2 J p H^{-\alpha})^r \le p^{r-1} \exp(L + r \ln(2 r J) - \alpha r \Psi)$. Since $\alpha r \Psi \ge (1 + \delta) L$ and $r \ln(2 r J) = O(L^{1/3} l^{2/3}) = o(L)$, every $r \times r$ minor is strictly smaller than $p^{r-1}$, hence vanishes over $\mathbb{Z}$. Thus there is a nonzero $Q \in \mathbb{Q}[x]$ of degree $< r$ annihilating $(z_i)$ at every start $0 \le i \le d$.

**Step 4 (Low-height irreducible factor via Lemma 1.1 and Bézout).** Pigeonholing polynomials of degree $\le d$ with coefficients in $\{0, 1, \dots, \lfloor p^{1/(d+1)}\rfloor\}$ under evaluation at $R \bmod p$ gives a nonzero difference $P \in \mathbb{Z}[x]$ with $\deg P \le d$, $\|P\|_\infty \le p^{1/(d+1)}$, and $P(R) \equiv 0 \pmod p$. Since $\|P\|_\infty < p$, its primitive part $P^*$ still vanishes at $R \bmod p$, so some irreducible factor $f \mid P^*$ in $\mathbb{Z}[x]$ satisfies $f(R) \equiv 0 \pmod p$.

First, applying Lemma 1.1 with $\deg f \le d$ yields $\|f\|_\infty \le 2^d \sqrt{d + 1}\, p^{1/(d+1)}$. For every start $0 \le i \le d + r - \deg f$, $\sum_{j=0}^{\deg f} f_j z_{i+j}$ is divisible by $p$ and has modulus at most
$$
(d + 1)\|f\|_\infty \cdot 2 J p H^{-\alpha} \;\le\; p \exp\left(\frac{L}{d + 1} + d \ln 2 + O(l) - \alpha \Psi\right) .
$$
By our choice of $d$, $d \ln 2 \le (1 - \delta)\alpha \Psi$ while $L/(d+1) = O(L^{1/3} l^{-1/3}) = o(\Psi)$, so the exponent is $\le -\delta \alpha \Psi + o(\Psi) < 0$. Hence $f$ annihilates $(z_i)$ over $\mathbb{Z}$ for all $0 \le i \le d + r - \deg f$.

Next, $f \mid Q$ in $\mathbb{Q}[x]$: otherwise $U f + V Q = 1$ with $\deg U < \deg Q < r$ and $\deg V < \deg f \le d$ (note $\deg Q \ge 1$ as $z_0 \ne 0$). Evaluating the shift operator $U(S) f(S) + V(S) Q(S)$ at index $0$ uses shifts of $f$ at most $r - 1 \le d + r - \deg f$ and shifts of $Q$ at most $d - 1 < d$, forcing $z_0 = 0$, a contradiction. Therefore $\deg f \le \deg Q \le r - 1$.

Now **re-apply Lemma 1.1** with the newly proved bound $\deg f \le r - 1$:
$$
\|f\|_\infty \;\le\; B_f \;:=\; 2^{r - 1} \sqrt{d + 1}\, p^{1/(d+1)} .
$$
Since $B_f = \exp(O(L^{1/3})) < p$, no nonzero such $f$ vanishes identically modulo $p$, so each has at most $r - 1$ roots in $\mathbb{F}_p$. Counting $(2 B_f + 1)^r$ polynomials and $\le r$ roots each gives
$$
\ln(\#\{R\}) \;\le\; r \left(\frac{L}{d+1} + r \ln 2 + O(l)\right) \;\le\; \left(\frac{(1+\delta)^2}{1-\delta} + (1+\delta)^2 + o(1)\right) \frac{\ln 2}{\alpha^2}\, \frac{L^2}{\Psi^2} .
$$
As $\alpha = \frac{1}{2} - O(1/l)$ and $L^2 / \Psi^2 = C^{-3} (\Psi / l)$, taking $\delta$ small yields $\ln(\#\{R\}) \le \left(\frac{8 \ln 2}{C^3} + O(\delta)\right) \frac{\Psi}{l}$.

**Step 5 (Short-divisor counting via Lemma 1.2).** For each surviving $k$ with ratio $R$, the nonzero integer $v := J k y_{Jk}$ satisfies $|v| \le \frac{5}{4} p H^{1-\alpha}$ (so $\ln |v| \le L + \Psi + \ln 2 = (1 + o(1)) L$) and $(v/t)^2 \equiv R^J \pmod p$ (first bank) or $B(v/t)^2 \equiv R^J \pmod p$ (second bank). Thus each ratio $R$ yields at most $2$ residue classes modulo $p$, hence at most $6 H^{1-\alpha}$ nonzero integers $v$. Every surviving $k$ yielding $v$ satisfies $k \mid |v|$ and $k \le 5 H / (4 J) < H$.

Apply Lemma 1.2 to $D(|v|; H)$ with $\sigma = \frac{1}{2} - \frac{b}{l}$ and $Q = \lambda \Psi / l$ ($\lambda > 0$ fixed). Then $\ln Q = (\frac{2}{3} - o(1)) l$, so $\ln(Q^{b/l}) = \frac{2b}{3} + o(1)$ and $Q^{-\sigma} = (e^{2b/3} + o(1)) \lambda^{-1/2} l^{1/2} \Psi^{-1/2}$. Writing $c_\pi = 3$ under elementary Chebyshev ($\pi(Q) \le 2 Q / \ln Q$, giving $\pi(Q)\ln(1+\log_2|v|) \le (3 + o(1)) Q = (3\lambda + o(1))\Psi/l$) or $c_\pi = 3/2$ under PNT ($\pi(Q) \sim Q/\ln Q$, giving $(\frac{3}{2}\lambda + o(1))\Psi/l$), Lemma 1.2 gives
$$
\ln D(|v|; H) \;\le\; \left(\frac{1}{2} - \frac{b}{l}\right)\Psi \;+\; \left(c_\pi \lambda + \frac{3}{2} e^{2b/3} \lambda^{-1/2} C^{-3/2} + o(1)\right) \frac{\Psi}{l} .
$$
Adding $\ln(6 H^{1-\alpha}) = (\frac{1}{2} + \frac{\delta}{l})\Psi + O(1)$ and $\ln(\#\{R\})$ bounds the log count of all surviving $k$ by
$$
\Psi \;+\; \left(-b + \delta + \frac{8 \ln 2}{C^3} + O(\delta) + c_\pi \lambda + \frac{3}{2} e^{2b/3} \lambda^{-1/2} C^{-3/2} + o(1)\right) \frac{\Psi}{l} .
$$
Setting $b = 9/4$ and optimizing $\lambda = (3/(4 c_\pi))^{2/3} e C^{-1}$, as $\delta \downarrow 0$ the bracket in the preceding display tends to
$$
m(C) \;=\; -\frac{9}{4} \;+\; \frac{8 \ln 2}{C^3} \;+\; \frac{3 (9 c_\pi / 16)^{1/3} e}{C} ,
$$
whose unique positive zero defines the thresholds $C_*^{\mathrm{Cheb}} \in (4.440018, 4.440019)$ ($c_\pi = 3$) and $C_*^{\mathrm{PNT}} \in (3.613559, 3.613560)$ ($c_\pi = 3/2$). For any fixed $C > C_*$ we have $m(C) < 0$: choose a parameter-dependent final margin $0 < \eta(C) < -m(C)$ (for instance $\eta(C) = -m(C)/2$), take $\delta > 0$ small enough that the $\delta + O(\delta)$ perturbation is strictly below $(-m(C) - \eta(C))/2$, and then take $p$ large enough that the $o(1)$ error is also below $(-m(C) - \eta(C))/2$. Then the bracket is bounded above by $-\eta(C)$, so the total surviving count is at most $\exp(\Psi - \eta(C)\Psi / l)$, strictly contradicting the lower bound $\frac{H}{10 J} = \exp(\Psi - O(l))$ since $\eta(C)\Psi / l \asymp_C L^{2/3} l^{-2/3} \gg l$.

In particular, **Finite certificate S1** verifies in exact rational arithmetic at $b = 9/4$ that:
- for $C = 5, \lambda = 4/25$ (Chebyshev, $c_\pi = 3$), the bracket limit is strictly below $-1/5$ (permitting the fixed margin $\eta = 1/6$);
- for $C = 4, \lambda = 4/9$ (PNT, $c_\pi = 3/2$), the bracket limit is strictly below $-1/5$ (likewise permitting $\eta = 1/6$). $\square$

### Corollary 1.4 (Sharpened subpower deadlines; Paper proof + External input as in Theorem 1.3)

For each odd prime $p$, let $h(p)$ denote the least admissible width $1 \le h \le (p - 1)/2$ such that the full bank $\{B^m/m : h \le m < 2h\}$ (respectively, for odd-index streams, the odd bank $\{B^{(m-1)/2}/m : h \le m < 2h,\, m \text{ odd}\}$) covers $\mathbb{F}_p$ by subset sums for every $B \in \mathbb{F}_p^\times$, or the prime sentinel $h(p) = p$ if no such $h$ exists; define the monotone width function
$$
H(X) \;:=\; \max\bigl(\{1\} \cup \{h(p) : 3 \le p \le X,\; p \text{ prime}\}\bigr)
$$
(adding $h(2) = 2$ as an exceptional sentinel in odd-radix companions where $p = 2$ is active). Theorem 1.3 bounds $h(p) \le \lceil \exp(C (\ln p)^{2/3} (\ln\ln p)^{1/3}) \rceil$ for all sufficiently large $p$, so only finitely many primes fall back to the sentinel $h(p) = p$, where the inherited finite-prime unit-lift banks of Astra's stage construction (`GF-245`, [`notes/phase41/w1-partitions-astra.md`](../phase41/w1-partitions-astra.md) §2 and [`notes/phase41/w3-cross-track-exploitation-astra.md`](../phase41/w3-cross-track-exploitation-astra.md) §3) handle every exception within a fixed window factor. Descent by decreasing prime $p$ and decreasing depth $e$ works because every other off-radix primary factor of a helper $n = L_0 m$ divides $m < p$, hence is strictly smaller than the active prime $p$ and lies within the seed cap. This immediately yields a single global positive dyadic partition of $\ln 2$ with
$$
M_N \;\le\; N \exp\left((C + o(1))\, (\ln N)^{2/3} (\ln\ln N)^{1/3}\right)
$$
for $C = 5$ (elementary Chebyshev only) and $C = 4$ (with PNT; any $C > C_*^{\mathrm{PNT}} \in (3.613559, 3.613560)$). Using the odd bank and odd radix lifts for the odd-stream companions, and retaining the original fixed window factors, cutoff multiples $Y = O(X)$, and native-index rescalings from Phase 41 (all absorbed into the $o(1)$ term of the asymptotic deadline), the exact same sharpened deadline transfers verbatim to the native positive radix-6 partitions of `BC-10` ($\ln 3$) and `BC-25` ($L(1, \chi_8)$), the positive dyadic dissection of `BC-25`, the positive ternary dissection of `BC-24` ($L(1, \chi_{-3})$), the positive dyadic Taylor representations of $\ln 3$ and $\ln 10$, the mixed BBP + $\ln 2$ and harmonic-difference + $\ln 2$ partitions, and every general-radix series $\sum u^n/(n b^n)$ ($1 \le u < b$).

*Remark on the exponent $2/3$ balance.* Within this specific pair of estimates — Landau–Mignotte factor heights on degree-$d$ pigeonhole polynomials (ratio count $\asymp L^2 / \Psi^2$ in Step 4) paired with Rankin's short-divisor bound (large-prime tail $\asymp L / (l^{1/2}\Psi^{1/2})$ in Step 5) — both error terms meet the gain $\Psi / l$ simultaneously at $\Psi \asymp L^{2/3} l^{1/3}$. This observation describes the balance of these two estimates; it does not establish a lower bound for all variants of the Fourier-to-recurrence method. Crossing below exponent $2/3$ (whether via a refined algebraic height mechanism or via direct short-window exponential-sum cancellation) remains **Open**.

---

## 2. Track C4: completed packets, reduced denominators, overlaps, and controlled finite-state dimension

### 2.1 Exact preimage tower and natural density of $f(n) = n + v_2(n)$

For any positive dyadic group $G$, $v_2(a_n) = -f(n)$ where $f(n) := n + v_2(n)$. Any strict drop $R_G < E_G$ requires a tie $|f^{-1}(E_G) \cap G| \ge 2$. The exact structure of $f$ is governed by a recursive binary tower.

**Theorem 2.1 (Preimage tower and disjoint-union density of $f$; Paper proof + Finite certificate S2).**
1. *(Exact congruence characterization.)* For integers $E \ge 1$ and $v \ge 0$, there exists $n \ge 1$ with $v_2(n) = v$ and $f(n) = E$ if and only if $E \ge v + 2^v$ and
$$
E \;\equiv\; v + 2^v \pmod{2^{v+1}} .
$$
2. *(Recursive tie compatibility.)* Two valuations $0 \le v_1 < v_2$ simultaneously belong to $\{v_2(n) : n \in f^{-1}(E)\}$ if and only if $v_2$ occurs for $E$ and $v_1$ occurs for $E' = v_2$, equivalently $v_2(v_2 - v_1) = v_1$. Consequently the least $E$ attaining $|f^{-1}(E)| = r$ satisfies the tower recursion $E^{(1)} = 1$, $E^{(r+1)} = E^{(r)} + 2^{E^{(r)}}$ ($E^{(1)} = 1$, $E^{(2)} = 3$, $E^{(3)} = 11$, $E^{(4)} = 2059$, $E^{(5)} = 2059 + 2^{2059}$), and $|f^{-1}(E)| \le \log^*(E) + O(1)$.
3. *(Exact disjoint-union decomposition and image density.)* Writing $\operatorname{im}(f) := \{f(n) : n \ge 1\} \subset \mathbb{Z}_{\ge 1}$ and $\mathcal{M} := \mathbb{Z}_{\ge 0} \setminus \operatorname{im}(f) = \{0, 2, 4, 8, 10, 12, 16, 18, 24, 26, \dots\}$, the image decomposes as a **pairwise disjoint** union of arithmetic progressions:
$$
\operatorname{im}(f) \;=\; \bigsqcup_{v \in \mathcal{M}} \bigl\{v + 2^v + 2^{v+1} k : k \in \mathbb{Z}_{\ge 0}\bigr\} .
$$
Hence $\operatorname{im}(f)$ has exact natural density $\delta(\operatorname{im}(f)) = \sum_{v \in \mathcal{M}} 2^{-(v+1)} \in (65882/100000,\; 65883/100000)$ ($\approx 0.6588230526$). Every dyadic group $G$ whose reduced exponent $R_G$ lies in the positive-density complement $\mathcal{M} \setminus \{0\}$ (density $\approx 0.341177$, e.g. $R_G = 10$ for $\{5, 8, 10\}$) **must** exhibit genuine 2-adic cancellation $R_G < E_G$.

*Proof.* (1) $n = E - v$ is positive and satisfies $v_2(n) = v$ iff $E - v = 2^v(2k + 1)$ for some $k \ge 0$, i.e., $E \ge v + 2^v$ and $E \equiv v + 2^v \pmod{2^{v+1}}$. (2) If $v_1 < v_2$ both occur for $E$, then $2^{v_2} \equiv 0 \pmod{2^{v_1+1}}$ turns $E \equiv v_2 + 2^{v_2} \pmod{2^{v_2+1}}$ into $E \equiv v_2 \pmod{2^{v_1+1}}$. Comparing with $E \equiv v_1 + 2^{v_1} \pmod{2^{v_1+1}}$ gives $v_2 - v_1 \equiv 2^{v_1} \pmod{2^{v_1+1}}$, i.e., $v_2(v_2 - v_1) = v_1$, which (since $v_2 > v_1$) is equivalent to $v_2 - v_1 \in f^{-1}(v_2)$ having valuation $v_1$. Conversely, if $v_2$ occurs for $E$ and $v_1$ occurs for $v_2$, then $E \ge v_2 + 2^{v_2} > v_1 + 2^{v_1}$ and $E \equiv v_2 \equiv v_1 + 2^{v_1} \pmod{2^{v_1+1}}$. Minimizing $E$ for size $r + 1$ minimizes the largest valuation $v_{\max}$ having $|f^{-1}(v_{\max})| = r$, i.e., $v_{\max} = E^{(r)}$, giving $E^{(r+1)} = E^{(r)} + 2^{E^{(r)}}$. (3) Let $C_v := \{v + 2^v + 2^{v+1} k : k \ge 0\}$. By (2), $C_{v_2}$ intersects $C_{v_1}$ (for $v_1 < v_2$) iff $v_1$ occurs for $v_2$, in which case **every** element of $C_{v_2}$ belongs to $C_{v_1}$ (so $C_{v_2} \subseteq C_{v_1}$). Thus $C_v$ is redundant iff $v \in \operatorname{im}(f)$, and the classes $C_v$ with $v \notin \operatorname{im}(f)$ are pairwise disjoint and cover $\operatorname{im}(f)$. To compute the natural density, note that $C_v$ meets $[1, X]$ only if $v + 2^v \le X$, which restricts $v \le \log_2 X$, so at most $\log_2 X + 1 = O(\log X)$ classes meet $[1, X]$, and each contributes $|C_v \cap [1, X]| = X 2^{-(v+1)} + O(1)$. Hence for any fixed cutoff $V \ge 1$, the contribution to $|\operatorname{im}(f) \cap [1, X]|$ from all classes $v \in \mathcal{M}$ with $v \ge V$ is at most
$$
\sum_{\substack{v \in \mathcal{M} \\ V \le v \le \log_2 X}} \left(\frac{X}{2^{v+1}} + 1\right) \;\le\; X 2^{-V} + O(\log X) ,
$$
while the finitely many classes with $v \in \mathcal{M}$, $v < V$ contribute $X \sum_{v \in \mathcal{M},\, v < V} 2^{-(v+1)} + O_V(1)$. Dividing by $X$, letting $X \to \infty$ and then $V \to \infty$, proves that the natural density exists and equals $\sum_{v \in \mathcal{M}} 2^{-(v+1)}$. $\square$

*Finite certificate (S2).* Verified exhaustively on $1 \le E \le 4096$ (4,096 congruence/compatibility checks, exact disjoint-union set equality on $[1, 4096]$ with $|\operatorname{im}(f) \cap [1, 4096]| = 2698$, exact records $f^{-1}(1) = \{1\}$, $f^{-1}(3) = \{2, 3\}$, $f^{-1}(11) = \{8, 10, 11\}$, $f^{-1}(2059) = \{2048, 2056, 2058, 2059\}$, and certified density enclosure $65882/100000 < \delta < 65883/100000$).

### 2.2 Disproof of $R_G \ge M_G$, exact deep-tail depth-drop bound, and unbounded drop

Phase 41 (`notes/phase41/w1-partitions-sonnet.md` §6–7, Open Problem 6) recorded that every previously computed dyadic group satisfied $R_G = E_G \ge M_G$ (except the tie $\{5, 8, 10\}$ with $E_G = 11$ and $R_G = M_G = 10$), leaving $R_G \ge M_G$ in general **Open**. We now settle this completely in the negative, prove the exact quantitative bound governing how large $E_G - R_G$ can be as a function of the deep tail, and prove that $M_G - R_G$ is unbounded.

**Theorem 2.2 (Exact deep-tail depth-drop bound, refutation of $R_G \ge M_G$, and unbounded drop; Paper proof + Finite certificate S2).**
Let $G \subset \mathbb{N}_{\ge 1}$ be any finite nonempty set with sum $v_G = \sum_{n \in G} a_n = A_G / (2^{R_G} Q_G)$ in lowest terms ($Q_G$ odd, $\gcd(A_G, 2^{R_G} Q_G) = 1$, $R_G = \max(0, -v_2(v_G))$ — in particular, any positive dyadic group $Q_G = 1$, or any positive $\mathbb{Z}[1/S]$-group or finite union as used in Section 3). Define its **deep tail** $G_{\mathrm{deep}} := \{n \in G : f(n) > R_G\}$ and put $k := |G_{\mathrm{deep}}|$.

**(a) Exact deep-tail depth-drop bound (Paper proof).**
If $k = 0$, then $R_G = E_G \ge M_G$. The case $k = 1$ is impossible. If $k \ge 2$, order $G_{\mathrm{deep}} = \{n_1, \dots, n_k\}$ so that $f(n_1) \le f(n_2) \le \dots \le f(n_k) = E_G$, and introduce the formal cutoff sequence $h_0 := R_G$ and $h_i := f(n_i)$ for $1 \le i \le k$ (note $h_0 = R_G$ need not lie in $\operatorname{im}(f)$, e.g. $R_{G_{10}} = 10 \notin \operatorname{im}(f)$). Then $h_{k-1} = h_k = E_G$, and for every $0 \le i \le k - 2$ with $h_i < h_{i+1}$, letting $V_i := \{n_{i+1}, \dots, n_k\}$, $m_i := \min V_i$, and $D_i := \operatorname{lcm}(\operatorname{odd}(n) : n \in V_i)$, we have
$$
h_{i+1} - h_i \;\le\; 1 + \left\lfloor \log_2\left(\frac{D_i}{\operatorname{odd}(m_i)}\right) \right\rfloor \;\le\; (k - i - 1)\log_2 M_G + 1 .
$$
Summing over $0 \le i \le k - 2$ yields
$$
M_G - R_G \;\le\; E_G - R_G \;\le\; \sum_{\substack{0 \le i \le k - 2 \\ h_i < h_{i+1}}} \left(1 + \left\lfloor \log_2\left(\frac{D_i}{\operatorname{odd}(m_i)}\right) \right\rfloor\right) \;\le\; \binom{k}{2} \log_2 M_G + k - 1 \;\le\; \binom{|G|}{2} \log_2 M_G + |G| - 1 .
$$
In particular, for $k = 2$, $E_G - R_G \le \lfloor \log_2 M_G \rfloor + 1$, which is **exact to the last bit**.

**(b) Concrete refutations of $R_G \ge M_G$ and sharpness of $k = 2$ vs $k = 3$ (Finite certificate S2).**
All four groups below are verified by exact `Fraction` summation to have odd denominator $1$:

| Group | Elements $G$ | $|G|$ | $M_G$ | $E_G$ | $R_G$ | Drop $M_G - R_G$ | $k = |G_{\mathrm{deep}}|$ | Exact bound (a) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| $G_{10}$ | $\{5, 8, 10\}$ | 3 | 10 | 11 | 10 | $0$ ($E-R=1$) | 2 | 3 |
| $G_{91}$ | $\{3, 6, 7, 9, 10, 52, 78, 90, 91\}$ | 9 | 91 | 91 | **88** | **3** | 2 | 7 |
| $G_{171}$ | $\{3, 6, 9, 15, 17, 18, 38, 51, 114, 170, 171\}$ | 11 | 171 | 171 | **163** | **8** $= \lfloor\log_2 171\rfloor + 1$ | 2 | **8** |
| $G_{715}$ | $\{7, 11, 14, 17, 22, 26, 33, 39, 55, 71, 213, 284, 355, 426, 710, 714, 715\}$ | 17 | 715 | 715 | **702** | **13** $> 10 = \lfloor\log_2 715\rfloor + 1$ | 3 | 26 |

Thus $R_G \ge M_G$ is **false** (already at the explicit 9-element witness $G_{91}$); the $k = 2$ ceiling $\lfloor \log_2 M_G \rfloor + 1$ is attained with equality by $G_{171}$; and the 3-term deep-tail cascade $\{710, 714, 715\}$ inside $G_{715}$ proves that $k \ge 3$ genuinely exceeds the $k = 2$ logarithmic ceiling. Each witness embeds into a global positive dyadic partition of $\ln 2$ by reserving it as a completed group at an initial cutoff $X_0 \ge M_G$ and completing all remaining unused indices by universal bank descent (Corollary 1.4).

**(c) Infinite unbounded-drop theorem (Paper proof using Theorem 1.3 or `GF-245`).**
For every fixed $\delta > 0$, there exist infinitely many positive dyadic groups $G$ of $\ln 2$ with $E_G = M_G$ and
$$
M_G - R_G \;\ge\; \left(\frac{1}{3} - \delta\right) \log_2 M_G \;\longrightarrow\; +\infty .
$$

*Proof of (a).* If $k = 1$, $E_G$ is uniquely attained, so $v_2(v_G) = -E_G$ and $R_G = E_G$, contradicting $k = 1$. For $k \ge 2$, similarly $h_{k-1} = h_k = E_G$. Fix $0 \le i \le k - 2$ with $h_i < h_{i+1}$. Every $n \in G \setminus V_i$ satisfies $f(n) \le h_i$, so $v_2(\sum_{n \in G \setminus V_i} a_n) \ge -h_i$. Since $v_2(v_G) \ge -R_G = -h_0 \ge -h_i$ (regardless of any odd part $Q_G$ in the reduced denominator of $v_G$), we obtain $v_2(\sum_{n \in V_i} a_n) \ge -h_i$. On the other hand, the odd denominator of $\sum_{n \in V_i} a_n$ divides $D_i = \operatorname{lcm}(\operatorname{odd}(n) : n \in V_i)$, so $\sum_{n \in V_i} a_n$ has reduced denominator dividing $D_i 2^{h_i}$. Because $\sum_{n \in V_i} a_n$ is strictly positive, its numerator over $D_i 2^{h_i}$ is a positive integer, giving
$$
\frac{1}{D_i \, 2^{h_i}} \;\le\; \sum_{n \in V_i} \frac{1}{n 2^n} \;<\; \frac{1}{m_i} \sum_{n \ge m_i} 2^{-n} \;=\; \frac{2^{1 - m_i}}{m_i} .
$$
Rearranging gives $2^{m_i - h_i - 1} < D_i / m_i$. Multiplying both sides by $2^{v_2(m_i)}$ and using $m_i = \operatorname{odd}(m_i) 2^{v_2(m_i)}$ together with $h_{i+1} = \min_{n \in V_i} f(n) \le f(m_i) = m_i + v_2(m_i)$ gives
$$
2^{h_{i+1} - h_i - 1} \;\le\; 2^{m_i + v_2(m_i) - h_i - 1} \;<\; \frac{D_i}{\operatorname{odd}(m_i)} .
$$
Since $\operatorname{odd}(m_i) \mid D_i$, $D_i / \operatorname{odd}(m_i)$ is a positive integer at most $\prod_{n \in V_i \setminus \{m_i\}} \operatorname{odd}(n) \le M_G^{|V_i| - 1} = M_G^{k - i - 1}$, yielding both inequalities in (a). For $k = 2$ ($i = 0$ only), $D_0 / \operatorname{odd}(m_0) \le M_G$ gives $E_G - R_G \le \lfloor \log_2 M_G \rfloor + 1$. $\square$

*Proof of (c).* Fix $\varepsilon \in (0, 1/4)$ and let $L \ge 4$ be sufficiently large. Since $\gcd(3, 2^L) = \gcd(3, \varphi(2^L)) = 1$, the cube map is bijective on $(\mathbb{Z}/2^L\mathbb{Z})^\times$, yielding a unique odd residue $x_0 \in [1, 2^L)$ with $3 x_0^3 \equiv 1 \pmod{2^L}$; reducing modulo $4$ forces $x_0 \equiv 3 \pmod 4$. Choose $r \ge 1$ so that $5^r \in [2^{\varepsilon L}, 5\cdot 2^{\varepsilon L})$. By CRT, take the unique integer $x \in [5^{r+1} 2^L,\; 2\cdot 5^{r+1} 2^L)$ satisfying $x \equiv 5^r \pmod{5^{r+1}}$ and $x \equiv x_0 \pmod{2^L}$. Write $x = 5^r v$ ($5 \nmid v$, $5\cdot 2^L \le v < 10\cdot 2^L$) and set $E := x^3$.

Then $E \equiv x_0^3 \equiv 3 \pmod 4$ (so $f(E - 1) = f(E) = E$) and $3 E - 1 \equiv 0 \pmod{2^L}$, giving the exact identity
$$
a_{E-1} + a_E \;=\; \frac{1}{(E-1)2^{E-1}} + \frac{1}{E 2^E} \;=\; \frac{3E - 1}{E(E-1) 2^E}, \qquad
v_2(a_{E-1} + a_E) = v_2(3E - 1) - 1 - E \ge -(E - L + 1) .
$$
From $5^r \ge 2^{\varepsilon L}$ and $v \ge 5 \cdot 2^L$, we have $E = 5^{3r} v^3 \ge 125 \cdot 2^{3(1+\varepsilon) L}$, hence $2^{3L} \le (E/125)^{1/(1+\varepsilon)}$ and $2^{3\varepsilon L} \le (E/125)^{\varepsilon/(1+\varepsilon)}$. Using this, we bound every odd prime power $q = p^e$ dividing $E(E - 1) = 5^{3r} v^3 (x - 1)(x^2 + x + 1)$:
- $5^{3r} < 125 \cdot 2^{3\varepsilon L} \le 125 \cdot (E/125)^{\varepsilon/(1+\varepsilon)} < 125 \cdot E^{\varepsilon/(1+\varepsilon)} \ll E^{\varepsilon/(1+\varepsilon)}$ (and since $\varepsilon < 1/4$, $\varepsilon/(1+\varepsilon) < 1/5 < 2/3$);
- $v^3 < 1000 \cdot 2^{3L} \le 1000 \cdot (E/125)^{1/(1+\varepsilon)} < 1000 \cdot E^{1/(1+\varepsilon)} \ll E^{1/(1+\varepsilon)}$;
- for $E - 1 = (x - 1)(x^2 + x + 1)$, since $x^2 + x + 1 = (x - 1)(x + 2) + 3$, any shared prime divisor of $x - 1$ and $x^2 + x + 1$ must be $3$; whenever $3 \mid (x - 1)$, writing $x = 3k + 1$ gives $x^2 + x + 1 = 3(3k^2 + 3k + 1)$, so $v_3(x^2 + x + 1) = 1$, contributing at most one extra factor of $3$ to the $3$-adic depth of $x - 1$ (and if $3 \nmid (x - 1)$, then $3 \nmid (x^2 + x + 1)$ as well). Hence every odd prime power dividing $E - 1$ is at most $\max(3(x - 1), x^2 + x + 1) \le 3(x^2 + x + 1) < 4 E^{2/3} = O(E^{2/3})$.

Setting $Y := \max(1000 \lceil E^{1/(1+\varepsilon)}\rceil, 4\lceil E^{2/3}\rceil) \ll E^{\max(2/3,\, 1/(1+\varepsilon))}$, every odd prime power dividing $E(E - 1)$ is at most $Y$. Because universal bank descent (Theorem 1.3 / Corollary 1.4 or `GF-245`) depends only on the odd primary cap $Y$ of the seed's denominators and on the freshness of the helper banks $(T_Y, 4 T_Y]$ — not on the seed indices lying below $Y$ — it applies directly to the seed $\{E - 1, E\}$ even though $E - 1, E > Y$, with $T_Y = Y H(Y) = Y^{1 + o(1)} = E^{\max(2/3, 1/(1+\varepsilon)) + o(1)}$. For all sufficiently large $L$, $4 T_Y + \log_2(4 T_Y) < E - L + 1$, so the bank is strictly below $E - 1$ (completely disjoint from $\{E - 1, E\}$) and every selected helper $n \in B \subset (T_Y, 4 T_Y]$ has binary depth $f(n) < E - L + 1$, which cannot undo the $2$-adic drop of $a_{E-1} + a_E$. Hence $G := \{E - 1, E\} \cup B$ is a positive dyadic group with $M_G = E_G = E$ and $R_G \le E - L + 1$. Since $E = x^3 < 1000 \cdot 125 \cdot 2^{3(1+\varepsilon) L}$, we have $L \ge \frac{1}{3(1+\varepsilon)} \log_2 M_G - O(1)$. For any $0 < \delta < 1/3$, choosing $\varepsilon > 0$ small enough yields $M_G - R_G \ge \left(\frac{1}{3} - \delta\right) \log_2 M_G$ for all sufficiently large $L$ (and for $\delta \ge 1/3$ the same sequence immediately satisfies the weaker inequality). $\square$

*(Finite certificate S2 tests finite cubic seed arithmetic — unique cube roots, CRT lifts, pair drops $v_2(3E-1)-1 \ge L-1$, and the algebraic prime-power bounds — at $\varepsilon = 1/2$ for $L \in \{4, \dots, 10\}$ only; it does not execute full bank completion on those seeds.)*

### 2.3 Actual support intervals $[\alpha_G, R_G]$ and the sharp overlap & open-group dichotomy ($\min = 2$)

Phase 41 left open the actual reduced-support overlap multiplicity $\mu_{\mathcal{G}}(t)$ and the open-group count $\Omega_{\mathcal{G}}(N)$ of arbitrary positive dyadic partitions (`notes/phase41/w1-partitions-sonnet.md` §7, Open Problem 9; `notes/phase41/w1-partitions-astra.md` §5 had $\mu(t) = o(\log t)$ and $C_t = o(\log t)$). We now resolve $\Omega_{\mathcal{G}}$ universally across every fixed finite $S$ ($\limsup \Omega_{\mathcal{G}} \ge 2$), prove $\limsup \mu_{\mathcal{G}} \ge 2$ for every positive dyadic partition satisfying the reduced-depth lower bound $R_G \ge \frac{(1 + \varepsilon) M_G}{\log_2 M_G}$ for large $G$ (which rules out infinitely many clean cuts), and prove that **2** is simultaneously attained for both quantities in this class (while unrestricted $\limsup \mu_{\mathcal{G}} \ge 2$ without a lower bound on $R_G/M_G$ remains **Open**).

**Theorem 2.3 (Exact supports, clean-cut obstruction, and sharp attainment $\max \mu = \max \Omega = 2$; Paper proof + External input: PNT + Finite certificate S3).**

**(a) Exact left endpoint and numerator width (Paper proof).**
For any positive dyadic group $G$ with $u_G = \min G$, $a_{u_G} \le v_G < 2 a_{u_G}$. Hence:
- if $u_G = 2^a$ is a power of $2$, then $\alpha_G = u_G + a$ uniquely and $w_G = R_G - u_G - a + 1$;
- otherwise $\alpha_G \in \{u_G + \lfloor \log_2 u_G \rfloor,\; u_G + \lceil \log_2 u_G \rceil\}$ and $w_G = R_G - u_G - \lfloor \log_2 u_G \rfloor + \delta_G$ with $\delta_G \in \{0, 1\}$.
In all cases, $u_G \le \alpha_G \le u_G + \lfloor \log_2 u_G \rfloor + 1$.

**(b) No infinitely many clean cuts and $\limsup \mu_{\mathcal{G}}(t) \ge 2$ under the $R_G$ lower bound (Paper proof + External input: PNT, Rosser–Schoenfeld).**
Call a binary column $R \ge 1$ a *clean cut* of $\mathcal{G}$ if no group $G \in \mathcal{G}$ satisfies $\alpha_G \le R < R_G$. Let $\mathcal{G}$ be any positive dyadic partition of $\ln 2$ for which there exist $\varepsilon > 0$ and $M_0$ such that $R_G \ge \frac{(1 + \varepsilon) M_G}{\log_2 M_G}$ for every $G \in \mathcal{G}$ with $M_G \ge M_0$ (in particular, every partition with $R_G \ge c M_G$, including all unique-binary-depth constructions). Then:
1. $\mathcal{G}$ has only **finitely many** clean cuts;
2. for every group $G \in \mathcal{G}$ with sufficiently large $R_G$, $R_G$ is strictly overlapped by another group ($\alpha_{G'} \le R_G < R_{G'}$), so $\mu_{\mathcal{G}}(R_G) \ge 2$ and $\limsup_{t \to \infty} \mu_{\mathcal{G}}(t) \ge 2$.

**(c) Universal open-group lower bound $\limsup \Omega_{\mathcal{G}}(N) \ge 2$ (Paper proof).**
For **every** fixed finite prime set $S \ni 2$ and **every** positive $\mathbb{Z}[1/S]$-partition $\mathcal{G}$ of $\ln 2$ (with **no** hypothesis on $R_G$!), $\Omega_{\mathcal{G}}(N) \ge 1$ for every $N > \max(2, 2\max S)$ and $\limsup_{N \to \infty} \Omega_{\mathcal{G}}(N) \ge 2$.

**(d) Simultaneous sharp attainment with stretched-exponential deadline (Paper proof + External input as in Theorem 1.3).**
Define recursive stage cutoffs $X_0 := 1$ ($G_0 = \{1\}$, $R_{G_0} = 1$), $X_1 := 2$ ($G_1 = \{2\}$, $R_{G_1} = 3$), and for $k \ge 2$:
$$
X_k := R_{G_{k-1}} + 1 .
$$
At stage $k \ge 2$, let $A_k$ be all unused indices in $[1, X_k]$; complete $A_k$ using the Theorem 1.3 / Corollary 1.4 universal banks in $(T_{X_k}, 4 T_{X_k}]$ ($T_{X_k} = X_k H(X_k)$) together with the unique power-of-two marker $m_{X_k} \in (4 T_{X_k}, 8 T_{X_k}]$, giving $G_k$ with unique maximal depth $R_{G_k} = E_{G_k} = m_{X_k} + \log_2 m_{X_k}$. This yields a single global positive dyadic partition $\mathcal{G}^*$ of $\ln 2$ (satisfying $R_{G_k} > M_{G_k}$, hence lying in the class of (b)) simultaneously attaining:
1. $\max_{t \ge 1} \mu_{\mathcal{G}^*}(t) = 2$ (every binary column lies in at most two reduced supports $[\alpha_G, R_G]$);
2. $\max_{N \ge 1} \Omega_{\mathcal{G}^*}(N) = 2$ (every chronological cutoff has at most two open groups);
3. binary incoming carries **$C_t \in \{0, 1\}$ at every column $t \ge 1$**;
4. closing deadline $M_N(\mathcal{G}^*) \le 128 N H(N) H(16 N H(N)) \le N \exp\bigl((2 C + o(1))(\ln N)^{2/3}(\ln\ln N)^{1/3}\bigr)$ ($C = 5$ Chebyshev, $C = 4$ PNT).

*Proof of (a).* Since $\sum_{n \ge u} a_n < \frac{1}{u} \sum_{n \ge u} 2^{-n} = 2 a_u$, $a_{u_G} \le v_G < 2 a_{u_G}$. If $u_G = 2^a$, $a_{u_G} = 2^{-(u_G + a)}$, so $2^{-(u_G + a)} \le v_G < 2^{-(u_G + a - 1)}$ forces $\alpha_G = \lceil -\log_2 v_G \rceil = u_G + a$. If $2^k < u_G < 2^{k+1}$ ($k = \lfloor \log_2 u_G \rfloor$), $2^{-(u_G + k + 1)} < a_{u_G} \le v_G < 2 a_{u_G} < 2^{-(u_G + k - 1)}$, so $\alpha_G \in \{u_G + k, u_G + k + 1\}$. $\square$

*Proof of (b).* Suppose $R \ge 4$ is a clean cut, and set $U_R := \bigcup_{G : R_G \le R} G$. Every $G \not\subseteq U_R$ has $R_G > R$, hence $\alpha_G \ge R + 1$ by cleanliness. By (a), $u_G + \lfloor \log_2 u_G \rfloor + 1 \ge R + 1$, so $u_G + \lfloor \log_2 u_G \rfloor \ge R$. For every $n \le N(R) := R - \lfloor \log_2 R \rfloor - 1$, $n + \lfloor \log_2 n \rfloor \le R - 1 < R$, so $[1, N(R)] \subseteq U_R$. Since $U_R$ is a union of dyadic groups covering $[1, N(R)]$, the universal lower bound (`GF-246`, Sonnet Thm 3.1; External inputs PNT and Rosser–Schoenfeld) gives $\max U_R \ge M_{N(R)}(\mathcal{G}) \ge (1 - o(1)) R \log_2 R$ as $R \to \infty$. On the other hand, every $G \subseteq U_R$ has $R_G \le R$, so by hypothesis either $M_G < M_0$ or $M_G / \log_2 M_G \le R / (1 + \varepsilon)$, forcing $\max U_R \le \frac{1 + o(1)}{1 + \varepsilon} R \log_2 R$, a contradiction for all sufficiently large $R$. Finally, if $\mu_{\mathcal{G}}(R_G) = 1$ for some $G$, then no other $G' \ne G$ has $\alpha_{G'} \le R_G \le R_{G'}$, making $R_G$ a clean cut — impossible for large $R_G$. $\square$

*Proof of (c).* For $N > \max(2, 2\max S)$, Bertrand's postulate gives an odd prime $q \in (N/2, N]$ with $q \notin S$. Its only multiple in $[1, N]$ is $q$ itself, so its group $G(q)$ has $u_{G(q)} \le q \le N < 2q \le M_{G(q)}$; thus $\Omega_{\mathcal{G}}(N) \ge 1$. Now let $G \in \mathcal{G}$ be any non-singleton group with $M := M_G > \max(2, 2\max S)$ (unboundedly many exist since singletons are $S$-smooth). Since $\Omega_{\mathcal{G}}(M) \ge 1$, some group $G' \in \mathcal{G}$ satisfies $u_{G'} \le M < M_{G'}$. Then $G' \ne G$, so $M \notin G'$ and therefore $u_{G'} \le M - 1$. Since $G$ is non-singleton, $u_G \le M - 1 < M = M_G$. Hence **both** $G$ and $G'$ are open at cutoff $N = M - 1$, proving $\Omega_{\mathcal{G}}(M - 1) \ge 2$. $\square$

*Proof of (d).* At stage $k \ge 2$, every index used in stages $0, \dots, k - 1$ is at most $m_{X_{k-1}} < R_{G_{k-1}} < X_k \le T_{X_k}$, so the bank $(T_{X_k}, 4 T_{X_k}]$ and marker $m_{X_k} = 2^a \in (4 T_{X_k}, 8 T_{X_k}]$ are completely fresh. Since every other $n \in G_k$ satisfies $n < 2^a$, we have $v_2(n) \le a - 1$ and $f(n) < 2^a + a = f(m_{X_k})$, so $m_{X_k}$ is the unique maximizer of $f$ on $G_k$, forcing $R_{G_k} = E_{G_k} = m_{X_k} + \log_2 m_{X_k} > R_{G_{k-1}}$. Also $A_k$ is nonempty because $X_k = R_{G_{k-1}} + 1 > m_{X_{k-1}}$ is unused. Because all indices $\le X_{k-1}$ were already covered by stages $0, \dots, k - 1$, we have $u_{G_k} \ge X_{k-1} + 1$. For every $k \ge 2$, $X_{k-1} = R_{G_{k-2}} + 1$, hence
$$
\alpha_{G_k} \;\ge\; u_{G_k} \;\ge\; R_{G_{k-2}} + 2 \;>\; R_{G_{k-2}} \;\ge\; M_{G_{k-2}} .
$$
Thus $[\alpha_{G_{k-2}}, R_{G_{k-2}}]$ and $[\alpha_{G_k}, R_{G_k}]$ are strictly disjoint, and $[u_{G_{k-2}}, M_{G_{k-2}}]$ and $[u_{G_k}, M_{G_k}]$ are strictly disjoint, proving $\mu_{\mathcal{G}^*}(t) \le 2$ for every $t \ge 1$ and $\Omega_{\mathcal{G}^*}(N) \le 2$ for every $N \ge 1$; equality $2$ follows from (b)–(c). For the carry $C_t = \lfloor \sum_{i \ge 1} B_{t+i} 2^{-i} \rfloor$ (where $B_s \in \{0, 1, 2\}$ is the raw binary digit sum across groups at column $s$), we have $B_s \le \mu_{\mathcal{G}^*}(s) \le 2$ everywhere, giving $C_t \le 2$ immediately. Moreover, at every column $s = R_{G_j} + 1$ ($j \ge 0$), all groups $G_m$ with $m \le j$ have already terminated ($R_{G_m} \le R_{G_j} < s$) while all groups $G_m$ with $m \ge j + 2$ satisfy $\alpha_{G_m} \ge u_{G_m} \ge X_{j+1} + 1 = R_{G_j} + 2 = s + 1 > s$; hence at most $G_{j+1}$ covers column $s$, forcing $B_s \le \mu_{\mathcal{G}^*}(s) \le 1$. Because such columns $s = R_{G_j} + 1$ occur arbitrarily far to the right of any $t \ge 1$, the weighted future sum satisfies $\sum_{i \ge 1} B_{t+i} 2^{-i} < \sum_{i \ge 1} 2 \cdot 2^{-i} = 2$ strictly, proving **$C_t \in \{0, 1\}$ for every $t \ge 1$**. For the deadline, given $N \ge 2$, let $X_{k-1} < N \le X_k$. Then $M_N \le m_{X_k} \le 8 X_k H(X_k)$, while $X_k = m_{X_{k-1}} + \log_2 m_{X_{k-1}} + 1 \le 2 m_{X_{k-1}} + 1 \le 16 X_{k-1} H(X_{k-1}) + 1 \le 16 N H(N)$ (using $X_{k-1} \le N - 1$). Substituting Theorem 1.3 gives $M_N \le 128 N H(N) H(16 N H(N)) \le N \exp((2C + o(1))(\ln N)^{2/3}(\ln\ln N)^{1/3})$. $\square$

*Finite certificate (S3).* Exact `Fraction` replay of Stages $0..4$ of the **adaptive greedy variant** of the recursive cutoff rule $X_{k+1} = R_{G_k} + 1$ (without power-of-two markers, covering $[1, 60]$ completely), accompanied by a separate exact check of the first nontrivial universal-bank-with-marker stage ($G_{\mathrm{bank},2} = \{3, 4, 48, 64\}$, $R = 70$, $[\alpha, R] = [5, 70]$ strictly disjoint from Stage $1$'s $[3, 3]$):

| Stage $k$ | Cutoff $X_k$ | $|G_k|$ | $u_{G_k}$ | $M_{G_k}$ | $E_{G_k}$ | Support $[\alpha_{G_k}, R_{G_k}]$ | Width $w_{G_k}$ | Popcount $s_2(A_{G_k})$ |
|---:|---:|---:|---:|---:|---:|---|---:|---:|
| 0 | 1 | 1 | 1 | 1 | 1 | $[1, 1]$ | 1 | 1 |
| 1 | 2 | 1 | 2 | 2 | 3 | $[3, 3]$ | 1 | 1 |
| 2 | 4 | 3 | 3 | 12 | 14 | $[5, 14]$ | 10 | 7 |
| 3 | 15 | 17 | 5 | 56 | 59 | $[7, 59]$ | 53 | 30 |
| 4 | 60 | 81 | 16 | 472 | 475 | $[20, 475]$ | 456 | 231 |

Verified across all $1 \le t \le 475$: $\max \mu(t) = 2$ and $\max \Omega(N) = 2$. Using the exact tail bound $\sum_{n \ge 61} a_n < 1/(61 \cdot 2^{60})$, every incoming prefix carry on columns $1..60$ is certified identically: $\max_{1 \le t \le 60} C_t = 1$ (matching $C_t \le 1$ above), with $24/60$ nonzero carry columns.

### 2.4 Simple packet classification and exact conditions for zero or controlled $\operatorname{Dim}_{FS}$

**Theorem 2.4 (Simple packet structures and overlapping packet finite-state dimension transfer; Paper proof + External input: Bourke–Hitchcock–Vinodchandran aligned block-entropy characterization of $\operatorname{Dim}_{FS}$ + Finite certificate S3).**

**(a) Exact classification of 1-term, 2-term, and 1-bit positive dyadic groups of $\ln 2$ (Paper proof).**
1. *1-term groups:* $G = \{n\}$ is dyadic iff $n = 2^a$ ($a \ge 0$), count $\lfloor \log_2 N \rfloor + 1$ through $N$.
2. *2-term groups:* $G = \{n_1, n_2\}$ ($n_1 < n_2$, write $n_i = d_i 2^{a_i}$ with $d_i$ odd) with $d_1, d_2$ not both $1$ is dyadic if and only if $d_1 = d_2 =: d > 1$ and
$$
d \;\Big|\; \bigl(2^{E} + 1\bigr), \qquad E := d(2^{a_2} - 2^{a_1}) + (a_2 - a_1) .
$$
In particular, all prime powers $p^e \parallel d$ must share a single common 2-adic order valuation $v_2(\operatorname{ord}_{p^e}(2)) = v_2(E) + 1 \ge 1$. Consequently, **no integer divisible by any prime $p \equiv 7 \pmod 8$** (where $(p-1)/2$ is odd, forcing $\operatorname{ord}_p(2)$ odd by the supplementary law of quadratic reciprocity) **and no multiple of $15$** ($v_2(\operatorname{ord}_3 2) = 1 \ne 2 = v_2(\operatorname{ord}_5 2)$) **belongs to any 2-term positive dyadic group of $\ln 2$**. Moreover, writing $P := \operatorname{ord}_d(2)$ (necessarily even), every $p^e \parallel d$ satisfies $2^{P/2} \equiv -1 \pmod{p^e}$, hence $2^{P/2} \equiv -1 \pmod d$ by CRT and $E = (2m + 1) P / 2$ ($m = \lfloor E / P \rfloor$). Thus the two halves of the period of $1/d$ are bitwise complements (total popcount $P/2$), $w_0 := \lfloor 2^{P/2} / d \rfloor < 2^{P/2} - 1$ does not overflow upon adding $1$, and the reduced numerator $A_G = (2^E + 1)/d = \lfloor 2^E / d \rfloor + 1$ satisfies the **exact popcount identity**
$$
s_2(A_G) \;=\; \left\lfloor \frac{E}{P} \right\rfloor \frac{P}{2} + s_2(w_0 + 1) \;=\; \frac{E}{2} + O(P) .
$$
*(Finite certificate S3 verifies exhaustively on $1 \le n_1 < n_2 \le 200$ that there are exactly $49$ two-term positive dyadic groups in $[1, 200]$: $28 = \binom{8}{2}$ trivial pairs of powers of $2$ and $21$ nontrivial pairs with $d > 1$, every one obeying the divisibility criterion and exact popcount identity.)*
3. *1-bit non-singleton obstruction:* No group $G$ with $|G| \ge 2$ and $u_G = 2^a$ can satisfy $A_G = 1$ (since $2^{-(u_G+a)} < v_G < 2^{-(u_G+a-1)}$ contains no power of $2$). Exhaustive branch bounds (Finite certificate S3) also rule out $A_G = 1$ for every group with $u_G \in \{3, 5\}$.

**(b) Three exact arithmetic criteria for zero or controlled $\operatorname{Dim}_{FS}(x; b)$ of overlapping positive $b$-adic packet sums (Paper proof + External input: C. Bourke, J. M. Hitchcock, and N. V. Vinodchandran, *Entropy rates and finite-state dimension*, Theor. Comput. Sci. 349 (2005), 392–406).**
Recall that by the Bourke–Hitchcock–Vinodchandran aligned block-entropy characterization, $\operatorname{Dim}_{FS}(x; b) = \lim_{L \to \infty} \limsup_{m \to \infty} \frac{H_2(\nu_{L, m})}{L \log_2 b}$, where $\nu_{L, m}$ is the empirical law of the $m$ aligned (non-overlapping) $L$-digit blocks $x[jL + 1 \dots (j+1)L]$ ($0 \le j < m$). Let $x = \sum_{k=1}^{\infty} v_k$ where each $v_k = A_k / b^{R_k} \in \mathbb{Z}[1/b]$ is positive with base-$b$ expansion $v_k = \sum_{t = \alpha_k}^{R_k} d_{k,t} b^{-t}$ ($d_{k,t} \in \{0, \dots, b-1\}$). Put $B_t := \sum_k d_{k,t}$ (raw digit sum in column $t$), $\mu(t) := \#\{k : \alpha_k \le t \le R_k\}$, and $C_t := \lfloor \sum_{j \ge 1} B_{t+j} b^{-j} \rfloor$ (incoming carry across column $t$, so the normalized base-$b$ digits $x_t$ obey $x_t = B_t + C_t - b C_{t-1}$).

1. *(Raw Popcount Criterion, $b = 2$.)* Suppose $C_N = o(N)$ and $\rho := \limsup_{N \to \infty} \frac{1}{N} \sum_{t=1}^N B_t < \frac{1}{2}$. By carry conservation ($\sum_{t=1}^N x_t = \sum_{t=1}^N B_t - \sum_{t=1}^N C_{t-1} + C_N - C_0 \le \sum_{t=1}^N B_t + C_N$), the upper 1-digit frequency obeys $f_1^+(x; 2) \le \rho$. For any block length $L \ge 1$ and $m$ aligned $L$-blocks, entropy subadditivity across the $L$ bit offsets and concavity of $H_2$ give $\frac{1}{L} H_2(\nu_{L, m}) \le \frac{1}{L}\sum_{r=1}^L H_2(p_{r, m}) \le H_2\bigl(\frac{1}{mL}\sum_{t=1}^{mL} x_t\bigr)$, where $p_{r, m}$ is the empirical $1$-frequency at offset $r$; taking $\limsup_{m \to \infty}$ and then $L \to \infty$ yields
$$
\operatorname{Dim}_{FS}(x; 2) \;\le\; H_2(\rho) \;:=\; -\rho \log_2 \rho - (1 - \rho)\log_2(1 - \rho) \;<\; 1 .
$$
In particular, $\rho = 0$ implies $f_1(x; 2) = 0$, $\operatorname{Dim}_{FS}(x; 2) = 0$, and $x \in K_2$.
2. *(Empty-Gap Carry-Buffer Criterion, any $b \ge 2$.)* Let $I_j = (r_j, \ell_j)$ be disjoint empty gaps on which $B_t = 0$ for all $t \in I_j$, with incoming right-edge carry $C_{\ell_j - 1} \le K_j$. On $I_j$, $C_{t-1} = \lfloor C_t / b \rfloor$, so $C_t$ vanishes strictly within $B_j := \lfloor \log_b(K_j + 1) \rfloor + 1$ steps to the left of $\ell_j$, forcing exact digit $x_t = 0$ on $(r_j,\, \ell_j - B_j)$ (which contains $W_j := \max(0, \ell_j - r_j - B_j - 1)$ consecutive integers, hence at least $\max(0, \lfloor (W_j - L + 1)/L \rfloor) \ge \max(0, W_j - 2L + 2)/L$ complete aligned $L$-blocks $[sL + 1, (s+1)L]$). Setting $G_L(N) := \sum_{j : \ell_j \le N} \max(0,\, \ell_j - r_j - B_j - 2L + 1)$, the number of guaranteed aligned $0^L$-blocks among the first $m = \lfloor N/L \rfloor$ aligned blocks is at least $G_L(N)/L$ (fraction $\theta_{L, m} \ge \frac{G_L(N)}{mL} \ge \frac{G_L(N)}{N}$). Splitting $\nu_{L, m}$ into these zero blocks and the remaining blocks (with the binary mixture label costing at most $1$ bit per block) gives $H_2(\nu_{L, m}) \le (1 - \theta_{L, m}) L \log_2 b + 1$; dividing by $L \log_2 b$ and taking $\limsup_{m \to \infty}$ and then $L \to \infty$ gives
$$
\operatorname{Dim}_{FS}(x; b) \;\le\; 1 - \lim_{L \to \infty} \liminf_{N \to \infty} \frac{G_L(N)}{N} .
$$
3. *(Bounded-Overlap Packet-Alphabet Transfer, any $b \ge 2$ — lifting Phase 41 Sonnet Thm 4.2 to overlapping packets.)* Suppose:
   - (i) bounded overlap multiplicity $\max_{t \ge 1} \mu(t) \le K < \infty$;
   - (ii) sublinear packet count $\#\{k : \alpha_k \le N\} = o(N)$; and
   - (iii) the set $W_{\mathrm{pkt}}(L)$ of all $L$-digit windows appearing inside any single packet $v_k$ (padded with $0$ outside $[\alpha_k, R_k]$) satisfies $\gamma := \limsup_{L \to \infty} \frac{\log_b |W_{\mathrm{pkt}}(L)|}{L}$.
   Then
$$
\operatorname{Dim}_{FS}(x; b) \;\le\; \min\bigl(1,\, K \gamma\bigr) .
$$
   In particular, $\gamma = 0$ (e.g., periodic packets of bounded period, or polynomial window complexity $|W_{\mathrm{pkt}}(L)| = b^{o(L)}$) implies $\operatorname{Dim}_{FS}(x; b) = 0$.

*Proof of (b.3).* Fix block length $L \ge 1$ and consider the first $m$ aligned $L$-blocks $J_s := [sL + 1, (s + 1)L]$ ($0 \le s < m$, total prefix length $N = mL$). Call block $s$ *interior* if no packet endpoint $\alpha_k$ or $R_k$ lies in $J_s$. Every packet $k$ having an endpoint in $[1, N]$ satisfies $\alpha_k \le N$ (since $\alpha_k \le R_k$) and contributes at most $2$ endpoints, each blocking at most $1$ aligned block. Hence the number of non-interior aligned blocks $s < m$ is at most $2 \cdot \#\{k : \alpha_k \le N\} = o(N) = o(m)$ (for fixed $L$) by (ii), so their fraction $\lambda_{L, m} \to 0$ as $m \to \infty$.

At every interior aligned block $J_s$, at most $K$ packets are active throughout $J_s$ by (i). Their $L$-blocks form an ordered tuple of at most $K$ words from $W_{\mathrm{pkt}}(L) \cup \{0^L\}$, producing at most $(|W_{\mathrm{pkt}}(L)| + 1)^K$ distinct raw column $L$-blocks $(B_{sL+1}, \dots, B_{(s+1)L})$. Moreover, by (i) every column satisfies $B_{t} \le (b - 1)\mu(t) \le (b - 1) K$, so the incoming right-edge carry automatically satisfies
$$
0 \;\le\; C_{(s+1)L} \;=\; \left\lfloor \sum_{j \ge 1} B_{(s+1)L+j} b^{-j} \right\rfloor \;\le\; \left\lfloor \sum_{j \ge 1} (b - 1) K b^{-j} \right\rfloor \;=\; K .
$$
Because the raw block $(B_{sL+1}, \dots, B_{(s+1)L})$ and the right carry $C_{(s+1)L} \in \{0, 1, \dots, K\}$ uniquely determine the output block $(x_{sL+1}, \dots, x_{(s+1)L})$ modulo $b^L$, at most $(K + 1)(|W_{\mathrm{pkt}}(L)| + 1)^K$ distinct output $L$-blocks occur at interior aligned positions. Splitting the aligned empirical $L$-block law $\nu_{L, m}$ into interior blocks (weight $1 - \lambda_{L, m}$) and non-interior blocks (weight $\lambda_{L, m}$) gives
$$
H_2(\nu_{L, m}) \;\le\; \log_2\bigl((K + 1)(|W_{\mathrm{pkt}}(L)| + 1)^K\bigr) + \lambda_{L, m} L \log_2 b + h_2(\lambda_{L, m}) .
$$
Dividing by $L \log_2 b$, taking the aligned upper entropy limit first as $m \to \infty$ (where $\lambda_{L, m} \to 0$) and then letting $L \to \infty$, yields $\operatorname{Dim}_{FS}(x; b) \le \min(1, K \gamma)$. $\square$

*Diagnostic for $\ln 2$.* Our bounded-overlap partition $\mathcal{G}^*$ of Theorem 2.3(d) **already satisfies** hypotheses (i) ($K = 2$) and (ii) ($\#\{k : \alpha_{G_k} \le N\} = O(\log N) = o(N)$). Thus within the bounded-overlap packet framework, **only hypothesis (iii)** ($\gamma < 1/2$, i.e. low internal window complexity of the completed-group numerators $A_{G_k}$) separates $\mathcal{G}^*$ from a nontrivial $\operatorname{Dim}_{FS}(\ln 2; 2) < 1$ bound; the internal complexity $\gamma$ of $A_{G_k}$ remains **Open** (and on Stage 4 of Finite certificate S3, $s_2(A_{G_4})/w_{G_4} = 231/456 \approx 0.5066$, a finite measurement only).

---

## 3. Track C5: selective prime retention $\mathbb{Z}[1/S]$ and the crucial template-match test

### 3.1 Constructive selective $\mathbb{Z}[1/S]$ partitions: acceleration, Stoneham isolation, and polylog rescue

Retaining a finite set $S \ni 2$ of primes in group denominators ($\sum_{n \in G} a_n \in \mathbb{Z}[1/S]$) changes the partition problem in four sharply distinct ways — three genuine gains and one exact asymptotic invariance.

**Theorem 3.1 (Constructive selective $\mathbb{Z}[1/S]$ partitions; Paper proof + External input: Kronecker/Dirichlet, PNT + Finite certificate S4).**

**(a) Logarithmic-density acceleration of universal-bank deadlines ($S = \{2, p\}$, $p$ odd prime).**
Because $\log_2 p$ is irrational, for every $\varepsilon_0 > 0$ there exists $M = M(p, \varepsilon_0)$ such that the finite mesh $\{j \log_2 p \bmod 1 : 0 \le j \le M\}$ has gap $< \frac{1}{2}\log_2(1 + \varepsilon_0)$, whence every interval $(x, (1 + \varepsilon_0) x]$ with $x \ge S_0(p, \varepsilon_0) := p^M$ contains a $\{2, p\}$-smooth integer $2^a p^b$. Consequently, in the Theorem 1.3 / Corollary 1.4 universal-bank construction for $\mathbb{Z}[1/\{2, p\}]$ (using the same monotone bank width function $H(X)$ of Corollary 1.4):
- for each unprotected prime power $q = \ell^e \le X$ ($\ell \notin \{2, p\}$) with $h(\ell) < \ell$, lifting $q h(\ell)$ by $\{2, p\}$-smooth multipliers to its first lift above $T_X = X H(X)$ lands the entire bank inside $(T_X, 2(1 + \varepsilon_0) T_X]$ for large $X$;
- for each of the finitely many sentinel primes $\ell \notin \{2, p\}$ with $h(\ell) = \ell$, taking $\varepsilon_0$ small enough that $(1 + \varepsilon_0)^{\ell - 1} < 2$ lets $\ell - 1$ disjoint multiplicative subintervals inside $(T_X, (2 + \varepsilon_1) T_X]$ supply $\ell - 1$ distinct unit residues modulo $\ell$ for all large cutoffs $X$;
- choosing geometric stage cutoffs $X_k = \lceil r_0^k \rceil$ with window ratio $2 + \varepsilon_1$ and stage ratio $r_0 = 2 + \varepsilon_2$ ($\varepsilon_2 > \varepsilon_1 > 0$, absorbing integer rounding slack) keeps successive bank windows pairwise disjoint and gives $M_N \le (4 + \varepsilon) N H((2 + \varepsilon) N)$ for any prescribed $\varepsilon > 0$ and large $N$.

Thus, relative to the **same** monotone bank width $H(\cdot)$, replacing dyadic lifts by $\{2, p\}$-smooth lifts slashes the global multiplicative prefactor from $64 N H(8N)$ (with markers; $32 N H(8N)$ without markers) down to $(4 + \varepsilon) N H((2 + \varepsilon) N)$, while preserving the stretched-exponential factor $\exp((C + o(1))(\ln N)^{2/3}(\ln\ln N)^{1/3})$. Simultaneously, the count of zero-delay $\{2, p\}$-smooth singletons $2^a p^b \le N$ is the right-triangle lattice count $\{(a, b) \in \mathbb{Z}_{\ge 0}^2 : a \ln 2 + b \ln p \le \ln N\}$, which rises from $\lfloor \log_2 N \rfloor + 1$ to $\frac{(\ln N)^2}{2 \ln 2 \ln p} + O(\ln N)$.

**(b) Stoneham-isolating $\mathbb{Z}[1/\{2, p\}]$ partition vs. prescribed-depth marker variant.**
1. *(Full smooth-singleton & Stoneham isolation.)* For every odd prime $p$, there exists a global positive $\mathbb{Z}[1/\{2, p\}]$-partition $\mathcal{G}^{(p)}$ of $\ln 2$ with $M_N \le N \exp((C + o(1))(\ln N)^{2/3}(\ln\ln N)^{1/3})$ in which **every** $\{2, p\}$-smooth integer $2^a p^b$ ($a, b \ge 0$) is an isolated singleton group — in particular, the $p$-powers $\{p^j\}$ ($j \ge 0$) are isolated singletons summing to the binary-normal Stoneham constant $T_1^{(p)} = \sum_{j \ge 0} 1/(p^j 2^{p^j})$ — and every remaining group $G$ cancels all unprotected primes $\ell \notin \{2, p\}$ and satisfies $v_G \in \mathbb{Z}[1/\{2, p\}]$ (or even $v_G \in \mathbb{Z}[1/2]$ if $p$ is also cancelled within non-singleton groups). Reserving all $\{2, p\}$-smooth singletons is compatible with bank descent at unprotected primes $\ell \notin \{2, p\}$ because every helper in the $(\ell, e)$ bank is divisible by $\ell$ and therefore is not $\{2, p\}$-smooth.
2. *(Separate prescribed-depth variant via released smooth markers.)* If instead one keeps the $p$-powers $\{p^j\}$ isolated (or releases a designated pool of unused $\{2, p\}$-smooth integers) and adjoins a single fresh released smooth marker $2^a p^{e_G}$ ($a \ge 1$) to a non-singleton group $G$ built by unprotected-prime descent, then $G$ acquires exact $p$-adic denominator $p^{e_G}$ whenever $e_G$ **strictly exceeds** all incumbent $p$-valuations $\max_{n \in G} v_p(n)$. Because any group with exact $p$-depth $e_G$ necessarily satisfies $M_G \ge p^{e_G}$, arbitrary target depths $e_G$ cannot fit inside a fixed deadline $M_N$; keeping $p^{e_G}$ within the stage window preserves the stretched-exponential deadline.

**(c) Unconditional $\mathbb{Z}[1/S]$-rescue of $\mathbb{Z}[1/b]$-impossible polylogarithms (Paper proof + External input: PNT).**
Consider $x_n = u^n / (n^s b^n)$ with integers $b \ge 2$, $1 \le u < b$, $\gcd(u, b) = 1$ (reducing $u/b$ to lowest terms if needed, which leaves $x_n$ unchanged and keeps all denominator primes in $P_b := \{p : p \mid b\}$), and $s \ge 2$. For any finite set of primes $S \supseteq P_b$ and each prime $p \mid u$ with $p \notin S$, the pole support $I_p := \{n \ge 1 : s v_p(n) > n v_p(u)\}$ is finite. As in Phase 41 (`GF-245`, Astra §3; Sonnet Thm 4.2), a positive $\mathbb{Z}[1/S]$-partition exists only if $\sum_{n \in I_p} x_n \in \mathbb{Z}_p$ for every $p \mid u$ with $p \notin S$; this fails in $\mathbb{Z}[1/b]$ whenever some $p \mid u$ has $\sum_{I_p} x_n \notin \mathbb{Z}_p$, for instance:
- $\operatorname{Li}_3(2/3)$ in $\mathbb{Z}[1/3]$: $v_2(x_n) = n - 3 v_2(n)$ has unique minimum $-2$ at $n = 4$ (writing $n = 2^a m$ with $m$ odd, $2^a \ge 3a$ for all $a \ge 4$, while $a \in \{0,1,2,3\}$ gives $I_2 = \{2, 4, 8\}$ with valuations $-1, -2, -1$);
- $\operatorname{Li}_4(3/4)$ in $\mathbb{Z}[1/2]$: $v_3(x_n) = n - 4 v_3(n)$ is negative solely at $n = 3$ (since $3^a \ge 4a$ for all $a \ge 2$, so $I_3 = \{3\}$ with $v_3(x_3) = -1$).

Conversely, whenever $\sum_{n \in I_p} x_n \in \mathbb{Z}_p$ for all $p \mid u$ with $p \notin S$ — and unconditionally upon enlarging the ring to $S := P_b \cup \{p \mid u : \sum_{I_p} x_n \notin \mathbb{Z}_p\}$ (in particular $S = \{2, 3\}$ for both $\operatorname{Li}_3(2/3)$ and $\operatorname{Li}_4(3/4)$) — there exists a global positive $\mathbb{Z}[1/S]$-partition of $\sum_{n \ge 1} x_n$ with polynomial deadline $M_N = O_{b, u, s, S}(N^{s+2})$. (For $\operatorname{Li}_s(1/2)$, this same prime-product bank proof works unconditionally both in $\mathbb{Z}[1/2]$ and in $\mathbb{Z}[1/6]$ without needing Hypothesis $S(\sigma)$ of Phase 41 Sonnet Thm 4.2.)

*Proof of (c).* Fix a radix prime $\ell \mid b$ (so $\ell \in P_b \subseteq S$ and $\ell \nmid u$). By PNT (**External input**), there exists a threshold $Q_0 = Q_0(b, u, s, S)$ such that for every prime $q > Q_0$ we have $q \notin S \cup \{p \mid u b\}$ and the prime set $\mathcal{P}_q := \{p \text{ prime} : q/2 < p < q,\; p \notin S \cup \{p' \mid u b\}\}$ satisfies $\binom{|\mathcal{P}_q|}{s+1} \gg_s (q / \ln q)^{s+1} \ge q^s - 1$. Fix $X_0 > \max\bigl(\{Q_0\} \cup \bigcup_{p \mid u,\, p \notin S} I_p\bigr)$ and $C_1 := \ell^{Q_0^s - 1}$. At any cutoff $X \ge X_0$, put $T_X := X^{s+2}$ and construct pairwise disjoint helper banks for all active prime powers $q^e \le X$ with $q \notin S$, $q \nmid u$:
1. *Large active primes $q > Q_0$:* Select $q^s - 1$ distinct squarefree products $k = p_1 \cdots p_{s+1}$ of $s + 1$ distinct primes from $\mathcal{P}_q$. Then $q^e k < X q^{s+1} \le X^{s+2} = T_X$; lift each $q^e k$ by powers of $\ell$ to its first lift $n = q^e k \ell^a \in (T_X, \ell T_X]$. Since $\ell \notin \mathcal{P}_q \cup \{q\}$, the $\ell$-free part $q^e k$ distinguishes all $q^s - 1$ indices within bank $(q, e)$, while the largest prime outside $S$ is $q$ with exact exponent $e$, separating distinct banks $(q, e)$. Every other off-$S$ prime power dividing $n$ is a single prime $p_i < q \le X$ with $p_i \nmid u$ (depth $s$ in $x_n$). Because $q \nmid u b k \ell$, each scaled residue $q^{se} x_n \bmod q^s$ is a unit in $\mathbb{Z}/q^s\mathbb{Z}$. Since every unit generates the additive cyclic group $\mathbb{Z}/q^s\mathbb{Z}$, adjoining a unit strictly enlarges any proper nonempty subset-sum set; hence the $q^s - 1$ helpers fill $\mathbb{Z}/q^s\mathbb{Z}$.
2. *Small active primes $q \le Q_0$ ($q \notin S$, $q \nmid u$):* Take the first $\ell$-lift $n_0 = q^e \ell^{a_0} \in (T_X, \ell T_X]$ and offer the $q^s - 1$ successive $\ell$-lifts $n_j = q^e \ell^{a_0 + j} \in (T_X, C_1 T_X]$ ($0 \le j < q^s - 1$). The sole off-$S$ prime factor of $n_j$ is $q$ with exact valuation $e$, keeping all banks disjoint from each other and from Case 1, and the $q^s - 1$ unit residues modulo $q^s$ again fill $\mathbb{Z}/q^s\mathbb{Z}$.

For the initial stage at cutoff $X_0$, collect the entire seed $[1, X_0]$ (which contains every finite pole support $I_p$ for unprotected $p \mid u$); by hypothesis $\sum_{n \in I_p} x_n \in \mathbb{Z}_p$, while every atom outside $I_p$ (including all bank helpers and all subsequent seeds) is $p$-integral at every unprotected $p \mid u$. Descending by decreasing active prime $q \le X$ and decreasing depth $e$ cancels $q^{se} \cdot (\text{partial sum}) \bmod q^s$ at each step, lifting the $q$-adic valuation from $\ge -se$ to $\ge -s(e-1)$ without introducing primes $\ge q$, prime powers $> X$, or unprotected poles dividing $u$, and completes the seed in $\mathbb{Z}[1/S]$. Choosing geometric stage cutoffs $X_k = X_0 R_0^k$ with integer stage ratio $R_0 > C_1$ gives $T_{X_{k+1}} = R_0^{s+2} T_{X_k} > C_1 T_{X_k}$, so successive bank intervals $(T_{X_k}, C_1 T_{X_k}]$ are strictly disjoint and yield $M_N \le C_1 R_0^{s+2} N^{s+2} = O_{b, u, s, S}(N^{s+2})$. $\square$

**(d) Exact asymptotic invariance under fixed finite $S$.**
For **every** fixed finite prime set $S \ni 2$, every positive $\mathbb{Z}[1/S]$-partition of $\ln 2$ still satisfies the identical universal lower bound
$$
M_N(\mathcal{G}) \;\ge\; N \bigl(\log_2 N - 2 \log_2\log_2 N - O_S(1)\bigr) .
$$
Indeed, for $Y = \lceil N - N/\ln N \rceil > \max S$, **zero** primes of $(Y, N]$ lie in $S$, so the Sonnet Thm 3.1 / OP-19 counting proof applies verbatim without losing a single prime.

*Finite certificate (S4).*
1. Every consecutive $\{2, 3\}$-smooth pair in $[48, 4096]$ satisfies $b_s / a_s \le 32/27 < 5/4$ (and $\le 9/8$ for $a_s \ge 2048$), vs dyadic ratio $2$.
2. Side-by-side exact adaptive greedy comparison across five rings up to $X = 256$ (exact `Fraction` verification of every group through $X = 64$, modular verification through $X = 256$):

| Ring | Singletons $\le 256$ | Helpers $> 256$ | $M_4$ | $M_8$ | $M_{16}$ | $M_{64}$ | $M_{256}$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $\mathbb{Z}[1/2]$ | 9 | 215 | 12 | 42 | 63 | 488 | 2519 |
| $\mathbb{Z}[1/6]$ | 28 | 207 | **4** | 42 | 63 | 488 | 2519 |
| $\mathbb{Z}[1/10]$ | 21 | 212 | 12 | 42 | 63 | 488 | 2519 |
| $\mathbb{Z}[1/14]$ | 18 | 208 | 12 | **24** | **48** | 488 | 2519 |
| $\mathbb{Z}[1/30]$ | 52 | 206 | **4** | 42 | 63 | 488 | 2519 |

Also at $N = 6$: optimal cover of $[1, 6]$ drops from $M_6 = 24$ in $\mathbb{Z}[1/2]$ (Phase 38) to $M_6 = 10$ in $\mathbb{Z}[1/6]$ via $\{1\},\{2\},\{3\},\{4\},\{6\},\{5,10\}$. Once the stage bottleneck moves to primes outside $S$ ($p = 7$ at $X = 8$ unless $7 \in S$; $p = 31, 61, 229$ at larger $X$), all fixed-$S$ adaptive greedy deadlines reconverge identically — vividly matching Theorem 3.1(d).
3. Stoneham isolation and separate released-marker check verified: in the full smooth-singleton-isolating $\mathbb{Z}[1/6]$ partition, $\{1\}, \{3\}, \{9\}, \{27\}$ are exact singletons; separately, releasing the smooth integer $9$ into the group $\{5, 10, 14, 21, 28\}$ (incumbent $3$-depth $1$, odd denominator $3$) produces $\{5, 9, 10, 14, 21, 28\}$ with exact strictly dominant $3$-depth $2$ (odd denominator $9$).
4. Polylog rescue verified: $\operatorname{Li}_3(2/3)$ has unique deepest $2$-pole at $n = 4$ (depth $2$; checked $1 \le n \le 255$), yet in $\mathbb{Z}[1/6]$ all of $\{1, 2, 3, 4\}$ are singletons and the first odd pole $n = 5$ closes in just **4 terms** $\{5, 10, 30, 90\}$ (exact `Fraction` sum has reduced denominator $3^{96}$); $\operatorname{Li}_4(3/4)$ has unique $3$-pole at $n = 3$ (checked $1 \le n \le 255$), while the four-term prefix $\{1, 2, 3, 4\}$ sums in $\mathbb{Z}[1/6]$ with exact reduced denominator $2^{16} \cdot 3$.

### 3.2 Crucial test: scoped template-match obstructions against `CR-01`, `OP-09`, `GF-177`, and `AC-01`

We now analyze the crucial C5 transfer question and establish **four exact, hypothesis-scoped arithmetic obstructions** blocking the natural single-approximant real-error and aligned-overlap routes from $\mathbb{Z}[1/\{2, p\}]$-partitions into `CR-01`, `OP-09`, `GF-177`, and `AC-01`, while explicitly demarcating the hypotheses each obstruction requires (leaving circle-distance approximations, general mean-error `AC-01` models, disjoint blocks, short overlaps, and unrestricted transfer **Open**).

Let $\mathcal{G}$ be **any** positive $\mathbb{Z}[1/\{2, p\}]$-partition of $\ln 2$ (for a fixed odd prime $p$). Let $\mathcal{F} \subset \mathcal{G}$ be **any** finite subcollection of completed groups, put $U_{\mathcal{F}} := \bigcup_{G \in \mathcal{F}} G$, $M_{\mathcal{F}} := \max U_{\mathcal{F}}$, and write the rational approximant in lowest terms as
$$
W_{\mathcal{F}} \;:=\; \sum_{G \in \mathcal{F}} v_G \;=\; \frac{B_{\mathcal{F}}}{2^{R_{\mathcal{F}}} \, p^{e_{\mathcal{F}}}} \in \mathbb{Z}[1/\{2, p\}], \qquad \gcd(B_{\mathcal{F}}, 2^{R_{\mathcal{F}}} p^{e_{\mathcal{F}}}) = 1 .
$$
Let $N_0 := \min(\mathbb{N}_{\ge 1} \setminus U_{\mathcal{F}}) - 1$ be the length of the maximal contiguous prefix $[1, N_0] \subseteq U_{\mathcal{F}}$.

**Theorem 3.2 (Four scoped template-match obstructions for $\mathbb{Z}[1/\{2, p\}]$-partitions; Paper proof + External inputs: PNT, Rosser–Schoenfeld, Marcovecchio 2009 + Finite certificate S5).**

**(I) Release-Position / Dyadic-Preperiod Inversion Obstruction (absolute shifted real error).**
1. *Absolute-error ceiling:* Since $N_0 + 1 \notin U_{\mathcal{F}}$ and all $a_n > 0$,
$$
\ln 2 - W_{\mathcal{F}} \;\ge\; a_{N_0 + 1} \;=\; \frac{1}{(N_0 + 1) 2^{N_0 + 1}} ,
$$
so $2^n (\ln 2 - W_{\mathcal{F}}) \ge 1/2$ on $\mathbb{R}$ for every shift $n \ge t_{\max} := N_0 + \lceil \log_2(N_0 + 1) \rceil$. Thus $W_{\mathcal{F}}$ can approximate $\ln 2$ in **absolute shifted real error** ($2^n |\ln 2 - W_{\mathcal{F}}| < 1/2$) only on shifts $n < t_{\max}$. *(This real-lift bound does not exclude small circle distance $\|2^n(\ln 2 - W_{\mathcal{F}})\|$ when integer wrap-around occurs: for the admissible union $U_{\mathcal{F}} = \{1\}$ we have $N_0 = 1$, $t_{\max} = 2$, yet at shift $n = 4$, $16(\ln 2 - 1/2) \in (3, 31/10)$ has circle distance $< 1/10$.)*
2. *Preperiod floor:* Because the reduced $2$-adic denominator of $W_{\mathcal{F}}$ is $2^{R_{\mathcal{F}}}$, the shifted orbit $\{2^n W_{\mathcal{F}}\}$ enters its purely periodic $p^{e_{\mathcal{F}}}$-orbit (of denominator $p^{e_{\mathcal{F}}}$) **only at shifts $n \ge R_{\mathcal{F}}$**; for every $0 \le n < R_{\mathcal{F}}$, $2^n W_{\mathcal{F}}$ remains strictly inside its dyadic transient.
3. *Forced superlinear 2-adic collapse:* Since $U_{\mathcal{F}}$ is a $\mathbb{Z}[1/\{2, p\}]$-valued set covering $[1, N_0]$, Theorem 3.1(d) forces
$$
M_{\mathcal{F}} \;\ge\; N_0 \bigl(\log_2 N_0 - 2 \log_2\log_2 N_0 - O_p(1)\bigr) .
$$
By monotonicity of $x / \log_2 x$ on $(e, \infty)$, $M_{\mathcal{F}} / \log_2 M_{\mathcal{F}} \ge (1 - o(1)) N_0 = (1 - o(1)) t_{\max}$. Therefore, for the periodic $p^{e_{\mathcal{F}}}$-orbit of $W_{\mathcal{F}}$ to intersect the absolute-error window $[0, t_{\max})$ at **even a single shift** ($R_{\mathcal{F}} < t_{\max}$), the **whole union** $U_{\mathcal{F}}$ must undergo superlinear 2-adic cancellation:
$$
\frac{R_{\mathcal{F}}}{M_{\mathcal{F}}} \;\le\; \frac{1 + o(1)}{\log_2 M_{\mathcal{F}}} \;\to\; 0, \qquad
M_{\mathcal{F}} - R_{\mathcal{F}} \;\ge\; (1 - o(1)) R_{\mathcal{F}} \log_2 R_{\mathcal{F}}, \qquad
|(U_{\mathcal{F}})_{\mathrm{deep}}| \;\ge\; (\sqrt{2} - o(1)) \sqrt{N_0} \;\ge\; (\sqrt{2} - o(1)) \sqrt{R_{\mathcal{F}}}
$$
(the last inequality by Theorem 2.2(a), which applies verbatim in the presence of the odd denominator $p^{e_{\mathcal{F}}}$). Consequently, for **every** family of finite unions $U_{\mathcal{F}}$ whose **whole-union** reduced exponent satisfies $R_{\mathcal{F}} \ge \frac{(1 + \varepsilon) M_{\mathcal{F}}}{\log_2 M_{\mathcal{F}}}$ for large $M_{\mathcal{F}}$ (for instance, whenever $U_{\mathcal{F}}$ has a unique maximal binary depth at its closing marker, as in power-of-two-marker bank constructions where $R_{\mathcal{F}} = E_{\mathcal{F}} \ge M_{\mathcal{F}}$), **the periodic $p$-orbit of $W_{\mathcal{F}}$ and its absolute-shifted-real-error window $[0, t_{\max})$ are completely disjoint for all sufficiently large $N_0$**.

**(II) Complete-Period Overflow Obstruction within the Absolute-Error Window (under near-maximal $p$-depth retention).**
Writing $w_p := v_p(2^{\operatorname{ord}_p(2)} - 1) \ge 1$, the exact binary period of $W_{\mathcal{F}}$ after shift $R_{\mathcal{F}}$ is
$$
P_{\mathcal{F}} \;=\; \begin{cases} 1, & e_{\mathcal{F}} = 0, \\ \operatorname{ord}_p(2)\, p^{\max(0,\, e_{\mathcal{F}} - w_p)}, & e_{\mathcal{F}} \ge 1 \end{cases}
$$
(by Lifting the Exponent for odd primes $p$, including Wieferich primes where $w_p \ge 2$). **Under the near-maximal retention hypothesis** $e_{\mathcal{F}} \ge \lfloor \log_p M_{\mathcal{F}} \rfloor - c$ for fixed $c \ge 0$ (noting that without this hypothesis an uncancelled deepest $p$-pole of the actual union $U_{\mathcal{F}}$ can be strictly shallower, or even cancel to $e_{\mathcal{F}} = 0$), we have for all large $N_0$:
$$
P_{\mathcal{F}} \;\ge\; \frac{\operatorname{ord}_p(2)}{p^{w_p + c + 1}}\, M_{\mathcal{F}} \;\ge\; \left(\frac{\operatorname{ord}_p(2)}{p^{w_p + c + 1}} - o(1)\right) N_0 \log_2 N_0 \;\gg\; t_{\max} .
$$
Thus, under near-$\lfloor \log_p M_{\mathcal{F}} \rfloor$ retention, a single complete period of the $p^{e_{\mathcal{F}}}$-orbit strictly exceeds the entire absolute-error window $[0, t_{\max})$ by a logarithmic factor, blocking complete-period traversal (`OP-08` / `OP-09`) inside this absolute-error window (even if Obstruction I were waived).

**(III) Irrationality-Exponent Exclusion for Single-Model Real-Error Approximations (waiving Obstruction I completely).**
Without assuming any relation between $R_{\mathcal{F}}$ and $M_{\mathcal{F}}$, suppose a single rational model $W_{\mathcal{F}} = B_{\mathcal{F}} / (2^{R_{\mathcal{F}}} p^{e_{\mathcal{F}}})$ satisfies the **real-error approximation bound** $|\ln 2 - W_{\mathcal{F}}| < 2^{-(t + T)}$ with $R_{\mathcal{F}} \le t$ and polynomial $p$-denominator $p^{e_{\mathcal{F}}} = t^{O(1)}$ (so $e_{\mathcal{F}} \log_2 p = O(\log t) = o(t)$). Its rational denominator is $q_{\mathcal{F}} = 2^{R_{\mathcal{F}}} p^{e_{\mathcal{F}}}$. By Marcovecchio's irrationality-exponent bound $\mu(\ln 2) < 3.57455391$ (**External input:** R. Marcovecchio, *The Rhin–Viola method for $\log 2$*, Acta Arith. 139 (2009), 147–184, Theorem 1.1; see `CC-50`), for $\mu' = 3.58 > \mu(\ln 2)$ and all sufficiently large $t$:
$$
t + T \;\le\; \mu' \log_2 q_{\mathcal{F}} + O(1) \;=\; \mu' R_{\mathcal{F}} + \mu' e_{\mathcal{F}} \log_2 p + O(1) \;\le\; (\mu' + o(1)) t .
$$
Under these single-model real-error hypotheses ($|\ln 2 - W_{\mathcal{F}}| < 2^{-(t + T)}$, $R_{\mathcal{F}} \le t$, $p^{e_{\mathcal{F}}} = t^{O(1)}$):
- diverging gap ratios $(t + T)/t \to \infty$ (as in `OP-09` / `OP-10` single-model schedules) are impossible at every odd prime $p$;
- full single-model cells of ratio $(t + T)/t = p$ (as in `CR-01` / `GF-177` at base $2$, prime $p$) are impossible at every odd prime $p \ge 5$ (since $p \ge 5 > 3.58 > \mu(\ln 2)$).

*Scope limitation:* This argument relies on the real-error inequality $|\ln 2 - W_{\mathcal{F}}| < 2^{-(t+T)}$ for a single rational model $W_{\mathcal{F}}$; it supplies **no** such exclusion for general mean-error models on the circle (such as `AC-01`, where $\frac{1}{T}\sum_{i=0}^{T-1}\|2^{t+i}\ln 2 - 2^i y\| \le \eta$ allows integer wrap-around and does not force $|\ln 2 - W| < 2^{-(t+T)}$).

**(IV) Unprotected-Prime Conservation, `OP-11`, Scoped `AC-03` Overlap Rigidity, and Stoneham Sufficiency.**
1. *Chronological conservation outside $S$:* At every cutoff $N$, writing $P_N = C_N^{(S)} + U_N^{(S)}$ with $C_N^{(S)} \in \mathbb{Z}[1/S]$, subtracting an $\ell$-integral rational preserves every negative valuation at $\ell \notin S$ and preserves $\ell$-integrality elsewhere; hence $v_\ell(\operatorname{den} U_N^{(S)}) = v_\ell(\operatorname{den} P_N)$ for every odd prime $\ell \notin S$. By Phase 38 §D6 (`GF-248`), $\ln \operatorname{den}_{\notin S}(U_N^{(S)}) = N + o(N)$, and the top-band primes in $(N/2, N] \setminus S$ yield the `OP-11` superpolynomial order bound $\operatorname{ord}_{\operatorname{den}_{\notin S}(U_N^{(S)})}(2) \ge \exp((\frac{1}{2\ln 2} - o(1))\ln N \ln\ln N)$, blocking complete-period traversals of the unfinished chronological model in polynomial windows.
2. *Scoped `AC-03` overlap rigidity:* Suppose a chain of **already periodic** ($R_{\mathcal{F}_j} \le t_j$) aligned smooth models $y_j = 2^{t_j} W_{\mathcal{F}_j} \in \mathbb{Z}[1/p]$ on overlapping intervals $I_j = [t_j, t_j + T_j)$ satisfies **both** of the `AC-03` overlap hypotheses on each overlap $O_j = I_j \cap I_{j+1}$ of length $L_j = |O_j|$: (i) **both** reduced denominators $p^{e_j}, p^{e_{j+1}}$ are bounded polynomially in the **actual overlap length** $L_j$ (i.e., $\max(p^{e_j}, p^{e_{j+1}}) \le L_j^d$ for a fixed $d \ge 0$, which is not implied by $p^{e_j} \le T_j^d$ on a short overlap $L_j \ll T_j$); and (ii) the combined mean circle error on $O_j$ vanishes ($\frac{1}{L_j}\sum_{i \in O_j}(\|2^i \ln 2 - 2^{i-t_j} y_j\| + \|2^i \ln 2 - 2^{i-t_{j+1}} y_{j+1}\|) \to 0$). Then `AC-03` forces $2^{t_{j+1}-t_j} y_j - y_{j+1} \in \mathbb{Z}$ for all large $j$, so the reduced denominators $p^{e_j}$ are eventually constant along the chain and cannot grow. Disjoint blocks and short overlaps (failing $\max(p^{e_j}, p^{e_{j+1}}) \le L_j^d$) are **not** excluded by `AC-03` and require separate arguments.
3. *Stoneham-isolation sufficiency vs. open transfer:* Although Theorem 3.1(b1) isolates $T_1^{(p)}$ inside $\mathcal{G}^{(p)}$, membership $\ln 2 - T_1^{(p)} \in \mathcal{D}_2$ (zero-entropy translation) is **sufficient** to transfer binary normality from $T_1^{(p)}$ to $\ln 2 = T_1^{(p)} + (\ln 2 - T_1^{(p)})$ via `GF-177` (and by Rauzy's characterization of $\mathcal{D}_2$, $\ln 2 - T_1^{(p)} \in \mathcal{D}_2$ would immediately imply binary normality of $\ln 2$). Necessity of $\ln 2 - T_1^{(p)} \in \mathcal{D}_2$ is not shown for this particular pair, and the unrestricted transfer question remains **Open**.

*Proof of (I)–(IV).* Every deduction is complete in the statements above: (I) combines positivity ($a_{N_0+1} \le \ln 2 - W_{\mathcal{F}}$), exact reduced $2$-adic preperiod $R_{\mathcal{F}}$, Theorem 3.1(d), monotonicity of $x / \log_2 x$, and the extended Theorem 2.2(a); (II) uses $P_{\mathcal{F}} = 1$ for $e_{\mathcal{F}} = 0$, LTE for odd primes $p$ when $e_{\mathcal{F}} \ge 1$, the stated retention hypothesis, and Theorem 3.1(d); (III) applies `CC-50` to $q_{\mathcal{F}} = 2^{R_{\mathcal{F}}} p^{e_{\mathcal{F}}}$ under $|\ln 2 - W_{\mathcal{F}}| < 2^{-(t+T)}$ with Marcovecchio's bound $\mu(\ln 2) < 3.57455391$; (IV) combines `GF-248` / Phase 38 §D6 at primes $\ell \notin S$, `OP-11`, and `AC-03` under its exact overlap-length and mean-error hypotheses. $\square$

*Finite certificate (S5).* Exact `Fraction` replay on actual finite unions $U_{\mathcal{F}}$ of the $\mathbb{Z}[1/6]$ and $\mathbb{Z}[1/10]$ greedy partitions confirms Obstruction I ($R_{\mathcal{F}} > t_{\max}$ by $3.0\times$–$6.7\times$) at every cutoff, a **hypothetical full-retention period check** for Obstruction II (setting $e = \lfloor \log_3 2519 \rfloor = 7$ to verify $\operatorname{ord}_{3^7}(2) = 1458 > t_{\max}(256) = 265$ — this checks the formula under hypothetical full retention at $M = 2519$ and does not compute $e_{\mathcal{F}} = 7$ for the greedy union), finite arithmetic comparisons against the external Marcovecchio bound for Obstruction III ($p > p - 1 > 35746/10000$ for all primes $5 \le p < 100$, whose underlying $\mu(\ln 2)$ proof is external), and Obstruction IV (exact conservation $\operatorname{den}_{\notin S}(U_N^{(S)}) = \operatorname{den}_{\notin S}(P_N)$ at $N \in \{16, 32, 64, 128\}$):

| Ring | Target $N_0$ | Contiguous $N_{0,\mathrm{eff}}$ | Abs.-error ceiling $t_{\max}$ | $M_{\mathcal{F}}$ | Preperiod $R_{\mathcal{F}}$ | $p$-depth $e_p$ | Period $\operatorname{ord}_{p^{e_p}}(2)$ | Disjoint ($R_{\mathcal{F}} > t_{\max}$)? |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| $\mathbb{Z}[1/6]$ | 8 | 8 | 12 | 42 | **43** | 0 | 1 | Yes ($3.6\times$) |
| $\mathbb{Z}[1/6]$ | 16 | 16 | 21 | 63 | **63** | 2 | 6 | Yes ($3.0\times$) |
| $\mathbb{Z}[1/6]$ | 32 | 35 | 41 | 217 | **217** | 3 | 18 | Yes ($5.3\times$) |
| $\mathbb{Z}[1/6]$ | 64 | 66 | 73 | 488 | **491** | 3 | 18 | Yes ($6.7\times$) |
| $\mathbb{Z}[1/10]$ | 8 | 8 | 12 | 42 | **43** | 1 | 4 | Yes ($3.6\times$) |
| $\mathbb{Z}[1/10]$ | 16 | 16 | 21 | 63 | **63** | 0 | 1 | Yes ($3.0\times$) |
| $\mathbb{Z}[1/10]$ | 32 | 36 | 42 | 217 | **217** | 2 | 20 | Yes ($5.2\times$) |
| $\mathbb{Z}[1/10]$ | 64 | 66 | 73 | 488 | **491** | 2 | 20 | Yes ($6.7\times$) |

Notice also a secondary phenomenon revealed at $N_0 = 8$ ($\mathbb{Z}[1/6]$) and $N_0 = 16$ ($\mathbb{Z}[1/10]$): without active retention programming, the protected prime can accidentally cancel ($e_p = 0$), collapsing the $p$-orbit to period $1$ (illustrating why Obstruction II requires an explicit retention hypothesis).

---

## 4. Track C6: quantitative partition trade-off limitations

We now establish four quantitative trade-off theorems uniting all six partition resources: completion deadline $M_N$, group size $|G|$, reduced denominator $2^{R_G}$, numerator complexity $w_G$, packet overlap $\mu_{\mathcal{G}}(t)$ / open groups $\Omega_{\mathcal{G}}(N)$, and observation accuracy $L(N)$, while strictly respecting the `GF-248`/`BA-121` distinction between rational denominator bit length and intrinsic digit entropy. (Where no matching upper/lower construction is proved, these bounds are stated as quantitative lower limitations rather than sharp constants.)

### Theorem 4.1 (Deadline $M_N$ vs. Group Size $|G|$ trade-off; Paper proof + External input: PNT, Rosser–Schoenfeld)

Let $S \ni 2$ be any fixed finite prime set and $\mathcal{G}$ any positive $\mathbb{Z}[1/S]$-partition of $\ln 2$. Set $Y_N := \lceil N - N/\ln N \rceil$, $k_N := \lfloor M_N / Y_N \rfloor$, and $K_N := \max\{|G| : G \in \mathcal{G},\, G \cap [1, N] \ne \emptyset\}$ (in fact $K_N$ may be replaced by the smaller local multiplicity $\max_{p \in (Y_N, N]} |G(p) \cap p\mathbb{Z}|$). Whenever $M_N < Y_N^2$ and $N \ge N_0(S)$,
$$
\frac{N}{2 \ln^2 N} \;\le\; \left(\sum_{j=0}^{K_N - 1} \binom{k_N - 1}{j}\right) \cdot \frac{\min\bigl(1.74 k_N,\; k_N \ln 2 + K_N \ln k_N\bigr)}{\ln Y_N} .
$$
Consequently:
1. *(Bounded group size forces polynomial deadline exponent $> 1$.)* If $K_N \le r$ (fixed integer $r \ge 2$), then $k_N^r \gg_r N / \ln N$, so
$$
M_N \;\ge\; c_r \, N^{1 + 1/r} (\ln N)^{-1/r}
$$
(and by Theorem 2.4(a), $r = 2$ is impossible already for $N \ge 7$ in $\mathbb{Z}[1/2]$).
2. *(Subpower deadline forces unbounded group size.)* If $M_N = N^{1 + o(1)}$, then $K_N \ge (1 - o(1)) \frac{\ln N}{\ln(M_N / N)} \to +\infty$.
3. *(Hypothetical optimal logarithmic deadline forces logarithmic group size — **Conditional** on $M_N \le C N \log_2 N$.)* If $M_N \le C N \log_2 N$ ($C \ge 1$), then
$$
H_2\!\left(\min\!\left(\frac{1}{2},\; \frac{K_N - 1}{k_N - 1}\right)\right) \;\ge\; \frac{1 - o(1)}{C} .
$$
In particular, for $C = 1$ ($M_N \sim N \log_2 N$), $K_N \ge (\frac{1}{2} - o(1)) \log_2 N$, and in fact a density-$(1 - o(1))$ proportion of primes $p \in (Y_N, N]$ must satisfy $|G(p) \cap p\mathbb{Z}| \ge (\frac{1}{2} - o(1)) \log_2 N$.

*Proof.* By PNT with de la Vallée Poussin error (**External input**), $(Y_N, N]$ contains at least $N / (2 \ln^2 N)$ primes (all outside $S$ for large $N$). Because $M_N < Y_N^2$, for each $p \in (Y_N, N]$ the multiplier set $S_p := \{m : p m \in G(p)\} \subseteq [1, k_N]$ satisfies $1 \in S_p$, $|S_p| \le K_N$, and $p \mid \operatorname{num}(c_{S_p})$ where $c_S := \sum_{m \in S} 1/(m 2^m) \in (0, \ln 2)$. Clearing $2^{k_N} \operatorname{lcm}(S)$ shows $\operatorname{num}(c_S) < \min\bigl(2^{k_N}\operatorname{lcm}(1, \dots, k_N),\; 2^{k_N} k_N^{|S|}\bigr)$, whose log is at most $\min(1.74 k_N, k_N \ln 2 + K_N \ln k_N)$ by Rosser–Schoenfeld $\psi(k) < 1.04 k$ (**External input**). Hence each of the $\sum_{j=0}^{K_N - 1} \binom{k_N - 1}{j}$ eligible sets covers at most $\min(1.74 k_N, k_N \ln 2 + K_N \ln k_N) / \ln Y_N$ primes in $(Y_N, N]$, yielding the main inequality. Assertions (1) and (2) follow from $\sum_{j < r} \binom{k-1}{j} \le k^{r-1}$ and $\sum_{j < K} \binom{k-1}{j} \le k^K$. For (3), for all integers $k \ge 2$ and $K \ge 1$ we have the unconditional binary-entropy upper bound
$$
\sum_{j=0}^{K-1} \binom{k-1}{j} \;\le\; 2^{(k-1) H_2\bigl(\min(1/2,\, (K-1)/(k-1))\bigr)}
$$
(using the standard lower-tail bound when $K - 1 \le (k - 1)/2$ and the full sum $2^{k-1} = 2^{(k-1)H_2(1/2)}$ when $K - 1 > (k - 1)/2$). Since $k_N \le (C + o(1))\log_2 N$, taking $\log_2$ in the main inequality yields $H_2(\min(1/2, (K_N - 1)/(k_N - 1))) \ge (1 - o(1))/C$. At $C = 1$, strict monotonicity of $H_2$ on $[0, 1/2]$ forces $(K_N - 1)/(k_N - 1) \ge 1/2 - o(1)$ and hence $K_N \ge (\frac{1}{2} - o(1)) \log_2 N$ (since $k_N \ge (1 - o(1))\log_2 N$ by Theorem 3.1(d)). For the density refinement at $C = 1$, fix $\eta \in (0, 1/2)$: subsets of $[1, k_N]$ containing $1$ of size $< (\frac{1}{2} - \eta)\log_2 N$ number at most $2^{(k_N - 1) H_2(1/2 - \eta + o(1))} = N^{1 - c(\eta) + o(1)}$ (where $c(\eta) = 1 - H_2(1/2 - \eta) > 0$), and each covers at most $1.74 k_N / \ln Y_N = O(1)$ primes in $(Y_N, N]$, hence $o(N / \ln^2 N)$ primes in total; letting $\eta = \eta(N) \downarrow 0$ by a diagonal choice yields the density-$(1 - o(1))$ claim. $\square$

### Theorem 4.2 (Group Size $|G|$ vs. Open Groups $\Omega_{\mathcal{G}}(N)$, Overlap Multiplicity $\mu_{\mathcal{G}}(t)$, and Cumulative Numerator Width; Paper proof + External input: PNT)

Let $\mathcal{G}$ be any positive dyadic partition of $\ln 2$ (for (1), any fixed finite $S$).
1. *(Open groups $\times$ group size.)* For every $N \ge 3$ (for $S = \{2\}$; resp. $N > 2 \max S$ for general fixed finite $S \ni 2$),
$$
\Omega_{\mathcal{G}}(N) \cdot \max_{G \text{ open at } N} |G| \;\ge\; \pi(N) - \pi(N/2) \;=\; \left(\frac{1}{2} - o(1)\right) \frac{N}{\ln N} .
$$
2. *(Overlap multiplicity $\times$ group size.)* Suppose $R_G \ge \frac{3 M_G}{\log_2 M_G}$ for all sufficiently large $G \in \mathcal{G}$ (in particular, any partition with $R_G \ge c M_G$). Put $t_N := N + \lfloor \log_2 N \rfloor + 1$. Then for all sufficiently large $N$,
$$
\mu_{\mathcal{G}}(t_N) \cdot K_N \;\ge\; \left(\frac{1}{2} - o(1)\right) \frac{N}{\ln N} .
$$
In particular, bounded overlap $\mu_{\mathcal{G}}(t) \le C$ (as in Theorem 2.3(d)) **forces** macro-groups of size $K_N \ge (\frac{1}{2C} - o(1)) N / \ln N$, whereas logarithmic groups $K_N = O(\log N)$ **force** massive overlap $\mu_{\mathcal{G}}(t_N) \gg N / (\ln N)^2$.
3. *(Cumulative numerator width overflow for small groups.)* Under $R_G \ge c M_G$ ($c > 0$), the total numerator bit length of groups meeting $[1, N]$ satisfies
$$
\sum_{G \cap [1, N] \ne \emptyset} w_G \;\ge\; \left(\frac{c}{4 \ln 2} - o(1)\right) \frac{N^2}{K_N} .
$$

*Proof.* (1) For $S = \{2\}$ and $N = 3$, the band $(3/2, 3]$ contains both $2$ and $3$ ($\pi(3) - \pi(3/2) = 2$); here $3 \notin S$ cannot be a singleton, so its group $G(3)$ is open at $N = 3$ with $|G(3)| \ge 2$, giving $\Omega_{\mathcal{G}}(3) \cdot \max_{\text{open at } 3} |G| \ge 1 \cdot 2 = \pi(3) - \pi(3/2)$. For $N \ge 4$ (when $S = \{2\}$) or $N > 2 \max S$ (general finite $S \ni 2$), every prime $p \in (N/2, N]$ is odd and outside $S$, hence lies in a group open at $N$; pigeonhole over the $\Omega_{\mathcal{G}}(N)$ open groups gives (1).
(2) Fix any $\eta \in (0, 1/2)$ and put $k_\eta := \lfloor (1 - \eta) \log_2 N \rfloor$. For large $N$, every prime $p \in (N/2, N]$ with $M_{G(p)} \le \frac{1}{2}(1 - \eta) N \log_2 N$ satisfies $M_{G(p)} \le p k_\eta < p^2$, so its multiplier subset $S_p = \{m : p m \in G(p)\} \subseteq [1, k_\eta]$ contains $1$ and satisfies $p \mid \operatorname{num}(c_{S_p})$. There are $2^{k_\eta - 1} \le N^{1 - \eta}$ such subsets, and each $\operatorname{num}(c_S) < e^{1.74 k_\eta}$ has at most $1.74 k_\eta / \ln(N/2) = O(1)$ prime divisors in $(N/2, N]$. Hence at most $O(N^{1-\eta}) = o(N/\ln N)$ band primes have $M_{G(p)} \le \frac{1}{2}(1 - \eta) N \log_2 N$. Taking $\eta = \eta(N) \downarrow 0$ by a diagonal choice, all but $o(N / \ln N)$ primes $p \in (N/2, N]$ satisfy $M_{G(p)} \ge (\frac{1}{2} - o(1)) N \log_2 N$. For every such $p$, Theorem 2.3(a) gives $\alpha_{G(p)} \le p + \lfloor \log_2 p \rfloor + 1 \le t_N$, while the depth hypothesis and monotonicity of $x / \log_2 x$ on $(e, \infty)$ give
$$
R_{G(p)} \;\ge\; \frac{3 M_{G(p)}}{\log_2 M_{G(p)}} \;\ge\; \frac{3 (\frac{1}{2} - o(1)) N \log_2 N}{\log_2 N + \log_2\log_2 N + O(1)} \;=\; \left(\frac{3}{2} - o(1)\right) N \;>\; t_N .
$$
Hence $t_N \in [\alpha_{G(p)}, R_{G(p)}]$ for all $(\frac{1}{2} - o(1)) N / \ln N$ surviving band primes. By pigeonhole over groups of size $\le K_N$, these primes occupy at least $(\frac{1}{2} - o(1)) \frac{N}{K_N \ln N}$ distinct groups, each contributing $1$ to $\mu_{\mathcal{G}}(t_N)$.
(3) Under $R_G \ge c M_G$, each such distinct group has $w_G = R_G - \alpha_G + 1 \ge (\frac{c}{2} - o(1)) N \log_2 N$; summing over these $\ge (\frac{1}{2} - o(1)) \frac{N}{K_N \ln N}$ distinct groups gives $\left(\frac{c}{4 \ln 2} - o(1)\right) N^2 / K_N$. $\square$

### Theorem 4.3 (Reduced Denominator $2^{R_G}$ vs. Deep-Tail Size $|G_{\mathrm{deep}}|$; Paper proof)

Restating Theorem 2.2(a) as a partition resource limitation: any positive dyadic group $G$ achieving 2-adic reduction $E_G - R_G \ge \Delta$ (in particular $M_G - R_G \ge \Delta$) must have
$$
|G| \;\ge\; |G_{\mathrm{deep}}| \;\ge\; \sqrt{\frac{2 \Delta}{\log_2 M_G}} - O(1)
$$
(indeed, for $\Delta > 0$ we have $M_G \ge 4$, so $\binom{k}{2}\log_2 M_G + k - 1 < \frac{k^2}{2}\log_2 M_G$ even gives $|G_{\mathrm{deep}}| > \sqrt{2 \Delta / \log_2 M_G}$). In particular, breaking the linear scale $R_G \ge c M_G$ (e.g. to evade Theorem 2.3(b) or Theorem 3.2(I)) requires deep-tail cardinality $\Omega(\sqrt{M_G / \log_2 M_G})$ inside a single group.

### Theorem 4.4 (Observation Accuracy $L(N)$, Efficiency Ratio, and Growing-$S(N)$ Threshold; Paper proof + External input: PNT)

Let $S \ni 2$ be fixed and finite, and let $\mathcal{G}$ be any positive $\mathbb{Z}[1/S]$-partition of $\ln 2$.
1. *(Accuracy ceiling vs. achieved rate.)* Universally $L(N) = -\log_2(\ln 2 - D_N) \le (1 + o(1)) N / \log_2 N$ (Phase 38 §D6, `GF-248`), while Corollary 1.4 achieves $L(N) \ge N \exp(-(C + o(1))(\ln N)^{2/3}(\ln\ln N)^{1/3}) = N^{1 - o(1)}$ (and Theorem 2.3(d) achieves the same with $2C$ while keeping $\mu \le 2$ and $\Omega \le 2$).
2. *(Sharpened denominator-bit-length to accuracy ratio — reconciling `GF-248`/`BA-121`.)* By `GF-248` and Phase 38 §D6, the odd denominator outside $S$ of the unfinished rational aggregate $U_N^{(S)}$ satisfies $\log_2 \operatorname{den}_{\notin S}(U_N^{(S)}) = \left(\frac{1}{\ln 2} + o(1)\right) N$ bits ($\approx 1.4427 N$ bits, strictly reconciling with the top-band lower bound $\frac{1}{2\ln 2} N \approx 0.7213 N$ of `GF-248`/`BA-121`), giving
$$
\frac{\log_2 \operatorname{den}_{\notin S}(U_N^{(S)})}{L(N)} \;\ge\; \left(\frac{1}{\ln 2} - o(1)\right) \log_2 N \;\approx\; 1.4427 \log_2 N .
$$
3. *(Vanishing dyadic approximation efficiency under explicit denominator assumptions.)* For any positive dyadic partition $\mathcal{G}$:
   - if $R(D_N) \ge c N$ ($c > 0$), then the chronological accuracy-to-denominator-bit efficiency satisfies
$$
\frac{L(N)}{R(D_N)} \;\le\; \frac{1 + o(1)}{c \log_2 N} \;\to\; 0 ;
$$
   - for the completion-wait prefix $W_N := \sum_{u_G \le N} v_G$ with accuracy $L(W_N) := -\log_2(\ln 2 - W_N)$, if $R(W_N) \ge c M_N$ ($c > 0$), then
$$
\frac{L(W_N)}{R(W_N)} \;\le\; \frac{1 + o(1)}{c \log_2 N} \;\to\; 0 .
$$
4. *(Growing selective set $S(N)$ threshold.)* If a growing prime set $S(N)$ allows the chronological prefix $[1, N]$ itself to close inside $[1, N]$ (i.e. $M_N(S(N)) = N$), then $S(N)$ must contain all but $o(\pi(N))$ primes up to $N$, i.e., $|S(N)| \ge (1 - o(1)) \pi(N)$.

*Proof.* (1) The chronological ceiling is Phase 38 §D6 (`GF-248`; also Sonnet Cor. 6.4). For the achievable rate, inverting Corollary 1.4's deadline gives $n_N := \max\{n : M_n \le N\} \ge N \exp(-(C + o(1))(\ln N)^{2/3}(\ln\ln N)^{1/3})$; every group meeting $[1, n_N]$ is closed by $N$, so $\ln 2 - D_N \le \sum_{n > n_N} a_n < 2^{-n_N}$ and $L(N) > n_N$.
(2) Immediate from (1) and Phase 38 §D6.
(3) The chronological bound follows directly from (1) and the explicit assumption $R(D_N) \ge c N$. For $W_N$, let $N_* \ge N$ be the length of the maximal contiguous prefix $[1, N_*]$ covered by the union $U(W_N) := \bigcup_{u_G \le N} G$. Because the groups of $\mathcal{G}$ partition $\mathbb{N}_{\ge 1}$, every group meeting $[1, N_*]$ must already belong to $\{G : u_G \le N\}$, and conversely every group with $u_G \le N$ meets $[1, N_*]$; hence the two collections coincide and $M_N = M_{N_*} \ge (1 - o(1)) N_* \log_2 N_*$ by Theorem 3.1(d) (`GF-246`). Since $N_* + 1 \notin U(W_N)$, the first missing atom gives $\ln 2 - W_N \ge a_{N_* + 1}$, whence $L(W_N) \le N_* + \log_2(N_* + 1) + 1 = (1 + o(1)) N_*$. Under the explicit assumption $R(W_N) \ge c M_N$, we obtain $L(W_N) / R(W_N) \le (1 + o(1)) / (c \log_2 N_*) \le (1 + o(1)) / (c \log_2 N) \to 0$.
(4) Fix any $\varepsilon > 0$ and put $k_\varepsilon := \lfloor \log_2 N / (1 + \varepsilon) \rfloor$. For large $N$, every prime $p \in (N / k_\varepsilon, N]$ satisfies $p^2 > N$; if $p \notin S(N)$, its multiples in $[1, N]$ form a nonempty subset $S_p \subseteq [1, k_\varepsilon]$ containing $1$ with $p \mid \operatorname{num}(c_{S_p})$. Counting all $2^{k_\varepsilon - 1} \le N^{1/(1 + \varepsilon)}$ such subsets, each covering at most $1.74 k_\varepsilon / \ln(N / k_\varepsilon) = O(1)$ primes in $(N / k_\varepsilon, N]$, leaves at most $O(N^{1/(1+\varepsilon)}) = o(\pi(N))$ closable primes in $(N / k_\varepsilon, N]$; since also $\pi(N / k_\varepsilon) = O(N / \ln^2 N) = o(\pi(N))$, all but $o(\pi(N))$ primes $\le N$ must belong to $S(N)$. $\square$

### Proposition 4.5 (Strict decoupling of rational denominator bit length from intrinsic finite-state dimension; Paper proof + External inputs: Stoneham / `CR-01`, Bourke–Hitchcock–Vinodchandran, Doty–Lutz–Nandakumar + Finite certificate S3)

In strict accordance with `BA-121`, the conserved denominator bit length of Theorem 4.4(2) bounds **rational denominator complexity of the chronological unfinished aggregate**, **NOT** intrinsic digit entropy or finite-state dimension. The two quantities are completely decoupled in both directions among positive binary rational series:
1. *(Superlinear odd denominator bit length with $\operatorname{Dim}_{FS} = 0$.)* For $z_{\mathrm{sq}} := \sum_{k=1}^{\infty} \frac{1}{2^{k^2} - 1}$ (`GF-259`, Phase 40 §7), at binary scale $M = N^2$ the prefix $P_N = \sum_{j=1}^N (2^{j^2} - 1)^{-1}$ satisfies $\log_2 \operatorname{den}_{\mathrm{odd}}(P_N) \gg N^3 = M^{3/2} \gg M$, yet **$\operatorname{Dim}_{FS}(z_{\mathrm{sq}}; 2) = 0$**.
2. *(Logarithmic odd denominator bit length with $\operatorname{dim}_{FS} = \operatorname{Dim}_{FS} = 1$.)* For the Stoneham constant $T_1^{(3)} = \sum_{j=0}^{\infty} \frac{1}{3^j 2^{3^j}}$, at binary scale $M$ the prefix $\sum_{j=0}^{\lfloor \log_3 M \rfloor} 1/(3^j 2^{3^j})$ has a unique deepest $3$-pole at $j = \lfloor \log_3 M \rfloor$, so its exact prefix odd denominator is $3^{\lfloor \log_3 M \rfloor}$ of binary bit length $O(\log M)$, yet **$\operatorname{dim}_{FS}(T_1^{(3)}; 2) = \operatorname{Dim}_{FS}(T_1^{(3)}; 2) = 1$** (by binary normality of $T_1^{(3)}$; **External input:** Stoneham / `CR-01`).

*Proof of (1).* Restrict to the top band $N/2 < k \le N$. For each $m \ge 1$, Möbius inversion $\Phi_m(2) = \prod_{d \mid m}(2^d - 1)^{\mu(m/d)} = 2^{\varphi(m)} \prod_{d \mid m}(1 - 2^{-d})^{\mu(m/d)}$ and summability of $\sum_{d \ge 1} |\log_2(1 - 2^{-d})| < \infty$ give $\log_2 \Phi_m(2) = \varphi(m) + O(1)$. For any odd prime $q \mid \Phi_m(2)$ of order $a := \operatorname{ord}_q(2) < m$ (a nonprimitive divisor of $2^m - 1$), LTE in the Möbius inversion $v_q(\Phi_m(2)) = \sum_{r \mid (m/a)} \mu((m/a)/r)(v_q(2^a - 1) + v_q(r))$ gives $v_q(\Phi_m(2)) = 1$ if $m/a$ is a positive power of $q$ and $0$ otherwise; hence the nonprimitive part of $\Phi_m(2)$ divides $\operatorname{rad}(m)$, contributing at most $\log_2 \operatorname{rad}(m) \le \log_2 m$ bits. For $m = k^2$ with $N/2 < k \le N$, every remaining prime $q \mid \Phi_{k^2}(2)$ has exact order $\operatorname{ord}_q(2) = k^2$, so for $1 \le j \le N$ we have $q \mid (2^{j^2} - 1) \iff k^2 \mid j^2 \iff k \mid j \iff j = k$. Thus the entire prime-power valuation $q^{v_q(\Phi_{k^2}(2))}$ survives uncancelled in $\operatorname{den}_{\mathrm{odd}}(P_N)$, with distinct $k \in (N/2, N]$ using pairwise disjoint sets of primitive primes. Writing $\varphi(k^2) = k^2 \cdot \varphi(k)/k > \frac{N^2}{4}\varphi(k)/k$ and using $\sum_{N/2 < k \le N} \frac{\varphi(k)}{k} = \sum_{d \le N} \frac{\mu(d)}{d}\bigl(\lfloor \frac{N}{d}\rfloor - \lfloor \frac{N}{2d}\rfloor\bigr) = \frac{3}{\pi^2} N + O(\ln N)$, we obtain
$$
\log_2 \operatorname{den}_{\mathrm{odd}}(P_N) \;\ge\; \sum_{N/2 < k \le N} \bigl(\varphi(k^2) - \log_2 k - O(1)\bigr) \;\ge\; \frac{3}{4\pi^2} N^3 - O(N^2 \ln N) \;\gg\; N^3 \;=\; M^{3/2} .
$$
(Certified in S3: exact denominator bit lengths for $N = 3, \dots, 10$ are $13, 23, 48, 74, 123, 168, 237, 311$, exceeding $N^2$ for all $N \ge 4$.)

For $\operatorname{Dim}_{FS}(z_{\mathrm{sq}}; 2) = 0$, fix any integer $J > 2$ and split $z_{\mathrm{sq}} = P_J + R_J$ where $P_J \in \mathbb{Q}$ and $R_J = \sum_{k > J} \sum_{r \ge 1} 2^{-r k^2}$. At binary column $m \ge 1$, the raw column count of $R_J$ satisfies $B_{J, m} = \#\{k > J : k^2 \mid m\} \le \sqrt{m}$, so its incoming carry satisfies
$$
C_{J, M} \;=\; \left\lfloor \sum_{j \ge 1} B_{J, M+j} 2^{-j} \right\rfloor \;\le\; \sum_{j \ge 1} (\sqrt{M} + \sqrt{j}) 2^{-j} \;=\; O(\sqrt{M}) \;=\; o(M) .
$$
Meanwhile $\sum_{m=1}^M B_{J, m} = \sum_{k > J} \lfloor M / k^2 \rfloor < M / J$ (verified in S3 for $J \in \{4, 8, 16\}$), so for every $J > 2$ Theorem 2.4(b.1) (Raw Popcount Criterion) gives $\operatorname{Dim}_{FS}(R_J; 2) \le H_2(1/J)$. By rational-translation invariance of $\operatorname{Dim}_{FS}$ (**External input:** D. Doty, J. H. Lutz, and S. Nandakumar, *Finite-state dimension and real arithmetic*, Inform. and Comput. 205 (2007), 1640–1651), $\operatorname{Dim}_{FS}(z_{\mathrm{sq}}; 2) = \operatorname{Dim}_{FS}(R_J; 2) \le H_2(1/J)$; letting $J \to \infty$ gives $\operatorname{Dim}_{FS}(z_{\mathrm{sq}}; 2) = 0$. $\square$

*Finite certificate (S6).* Exact integer replay verifies:
- Deadline $\times$ group-size lower bounds (Theorem 4.1) for $N \in \{256, 1024, 4096\}$ and $r \in \{2, 3, 4\}$ (e.g. at $N = 4096, Y = 3755, |\mathcal{P}| = 42$: cap $r = 2 \implies k \ge 21, M_{4096} \ge 78855$; $r = 3 \implies k \ge 10, M_{4096} \ge 37550$; $r = 4 \implies k \ge 7, M_{4096} \ge 26285$);
- $\Omega(N) \cdot \max_{\text{open}} |G| \ge \pi(N) - \pi(N/2)$ for $N \in \{16, 32, 64, 128, 256\}$ and $\mu(t_N) \cdot K_N \ge \pi(N) - \pi(N/2)$ for $N \in \{16, 32, 64\}$ on the greedy $\mathbb{Z}[1/2]$ partition;
- Exact unfinished odd-denominator / integer-floor accuracy $L_N^{\mathrm{fl}} := \lfloor -\log_2 U_N \rfloor$ (with $U_N > 0$ at every row, agreeing with $L(N) = -\log_2(\ln 2 - D_N)$ within $2$ bits) / efficiency census on the greedy $\mathbb{Z}[1/2]$ partition:

| $N$ | $\operatorname{bitlen}(\operatorname{den}_{\mathrm{odd}} U_N)$ | Top-band bits | $\lfloor -\log_2 U_N \rfloor$ | $R(D_N)$ | Ratio $\operatorname{bitlen}(\operatorname{den}_{\mathrm{odd}} U_N) / \lfloor -\log_2 U_N \rfloor$ | Efficiency $\lfloor -\log_2 U_N \rfloor / R(D_N)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 16 | 8 | 6 | 20 | $16/6 \approx 2.67$ | $6/20 = 0.300$ |
| 32 | 43 | 23 | 6 | 37 | $43/6 \approx 7.17$ | $6/37 \approx 0.162$ |
| 64 | 82 | 40 | 20 | 70 | $82/20 = 4.10$ | $20/70 \approx 0.286$ |
| 128 | 177 | 85 | 20 | 135 | $177/20 = 8.85$ | $20/135 \approx 0.148$ |
| 256 | 353 | 174 | 41 | 264 | $353/41 \approx 8.61$ | $41/264 \approx 0.155$ |

*(These finite rows measure the exact integer floor $\lfloor -\log_2 U_N \rfloor$ and its ratios as finite measurements illustrating Theorem 4.4 and certify no asymptotic limit on their own.)*

---

## 5. Open problems (explicitly separated)

The following problems remain **Open**:
1. **Polylogarithmic universal bank and logarithmic deadline (C1):** Improving Theorem 1.3's $\exp(C L^{2/3} l^{1/3})$ bank width below exponent $2/3$ (toward $H(p) = O((\log p)^\kappa)$) and closing the gap between $N \log_2 N$ and $N \exp(C (\ln N)^{2/3}(\ln\ln N)^{1/3})$.
2. **Superlogarithmic 2-adic reduction $M_G - R_G$ and unrestricted $\limsup \mu \ge 2$ (C4):** Theorem 2.2 proves $M_G - R_G$ is unbounded ($\ge (\frac{1}{3} - \delta)\log_2 M_G$) and $k = 3$ beats $\lfloor \log_2 M_G \rfloor + 1$ at $G_{715}$, while $E_G - R_G \le \binom{k}{2}\log_2 M_G + k - 1$. Whether positive dyadic groups of $\ln 2$ can achieve $M_G - R_G \gg (\log_2 M_G)^2$, linear reduction $R_G \le (1 - c) M_G$, or superlinear collapse $R_G = o(M_G / \log M_G)$ — and whether $\limsup \mu_{\mathcal{G}}(t) \ge 2$ holds without assuming a lower bound on $R_G / M_G$ — is **Open**.
3. **Packet-alphabet window complexity for $\ln 2$ (C4):** Whether any bounded-overlap positive dyadic partition of $\ln 2$ has completed-group numerator window complexity $\gamma < 1/2$ in Theorem 2.4(b.3), and every digit-frequency, finite-state dimension, or normality claim for $\ln 2$, remains **Open**.
4. **Unrestricted $\mathbb{Z}[1/\{2, p\}]$-partition transfer to `CR-01` / `OP-09` / `GF-177` / `AC-01` (C5):** Theorem 3.2 establishes scoped obstructions for absolute shifted real error (I–II, with whole-union $R_{\mathcal{F}}$ and near-maximal $e_{\mathcal{F}}$ hypotheses), single-model real-error approximations with $R_{\mathcal{F}} \le t$ and $p^{e_{\mathcal{F}}} = t^{O(1)}$ (III), and periodic aligned overlap chains with both denominators polynomial in the actual overlap length and vanishing combined mean error on that overlap (IV). Circle-distance approximations, general mean-error `AC-01` models, disjoint blocks or short overlaps, single-model cells at $p = 3$ under superlinear 2-adic collapse, and unrestricted transfer from selective $\mathbb{Z}[1/\{2, p\}]$-partitions to digit laws of $\ln 2$ all remain **Open**.
5. **1-bit non-singleton groups for general $u_G$ (C4):** Whether any non-singleton positive dyadic group $G$ of $\ln 2$ has $A_G = 1$ (excluded here for all $u_G = 2^a$ and for $u_G \in \{3, 5\}$) is **Open**.

---

## 6. Exact reproduction

Run the standalone exact verifier with assertions enabled:
```bash
python -B scripts/phase42_partitions_gemini.py
```
Expected final line:
```text
ALL CHECKS PASSED: 20055 exact checks (0 floats, exit 0)
```
All source-level AST checks (10,744 AST nodes, zero float/complex literals, zero `/`, zero `**`, zero `math` imports/calls) execute automatically at startup before any mathematical check. Every printed table in this note matches the exact output of that script.
