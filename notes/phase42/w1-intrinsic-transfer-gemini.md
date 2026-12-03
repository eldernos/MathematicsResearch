# Phase 42 Wave I · Transferring Improved Arithmetic Frontiers to Intrinsic Digit Laws

Campaign I, Track B (`W1-B-IntrinsicTransfer-Gemini`, HIGHEST PRIORITY).
Base commit: `eb33c1803a9f890a88fc9037f0f5de27de94f154` (`research/phase-42-arithmetic-optimization`).
**Cross-provider AI review is not independent human peer review.** Every infinite deduction below is a **Paper proof** (with every published analytic ingredient tagged **External input**); every finite computation in [`scripts/phase42_intrinsic_transfer_gemini.py`](../../scripts/phase42_intrinsic_transfer_gemini.py) is a **Finite certificate** proving only its stated finite assertions and never an asymptotic claim. No Lean 4 proof is claimed in this note, and no benchmark status field in `BC-01`–`BC-50` or `BF-01`–`BF-27` changes.

## §6 Wave I Structured Header

1. **Exact mathematical target.** Establish transfer laws and obstructions governing how improved rational-approximation frontiers (such as Phase 41's 12-node $\ln 2$ identity at odd rate $1/10$ and shifted binary depth $3/5$, `GF-249`/`GF-250`) pass to intrinsic digit distributions of the target real number: (B1) split-horizon Weyl-sum and interval-discrepancy comparison bounds and a converse sharp up to a bounded shift; (B2) complete analysis of the pre-clearing orbit problem for $S_P = A_P/(2^{a_P} q_P)$ when $a_P > P$; (B3) sufficient scale-compatibility laws, cross-representation interior-visit/transition certifiers, and multi-representation rational-exclusion thresholds; (B4) widening Phase 41's uniform consecutive logarithm-ray cutoff $S \le \gamma \log N$ ($\gamma < 1/16$) and pinpointing where the global-modulus residue-class completion term $T(S)/\sqrt{N}$ diverges; and (B5) proving unconditional intrinsic base-$b$ digit laws for the repository benchmark `BC-24` ($L(1, \chi_{-3}) = \pi/(3\sqrt{3})$) while sharpening sufficient next theorems for $\ln 2$ and `BC-24`.
2. **Established inputs.** Rational-orbit coverage and rigidity (`AC-01`–`AC-04`, `AC-10`), transition–discrepancy equivalence (`CC-04`), Taylor/`CC-01` denominator rates and window–denominator barrier (`CC-01`–`CC-05`, `CC-50`), Rukhadze–Hata growing-denominator exclusions (`GF-72`, `GF-171`, `GF-182`), 6-node and 12-node dyadic $\ln 2$ prime-band identities and fixed-$S$ obstruction (`GF-235`, `GF-249`, `GF-250`, `BA-110`, `BA-122`), complete consecutive `CR-07`/native-ternary block normality and uniform discrepancy onset (`GF-236`, `GF-250` §H3–H4), and `BC-24`/`BC-25` prime-band reduction (`GF-251`). [Phase 41 log frontiers](../phase41/w1-log-frontiers-rays-astra.md) · [Phase 41 classical synthesis](../phase41/w1-stoneham-classical-sol.md) · [Phase 36 ln 2 analytic bounds](../phase36/w1-log2-analytic-sol.md)
3. **Current decisive obstruction.** Four distinct walls separate improved rational denominators from intrinsic digit bounds: (i) radix amplification limits single-approximant transfer up to a bounded shift near $P_{\mathrm{real}} = -\log_b |x - S|$; (ii) every finite dyadic logarithm identity beating odd rate $1/2$ incurs unshifted 2-adic depth limsup $\limsup a_n / P_n > 1$ (`BA-110`, `BA-122`; for Phase 41's 12-node identity, $a_n > P_n$ holds uniformly across $1 \le n \le 6{,}148{,}914{,}691{,}236{,}517{,}205$ and on exact density $> 1 - 2^{-64}$), placing the usable B1 horizon strictly pre-clearing on those indices where the high $P_n$ bits of $U_n/2^{a_n}$ act as a bijective mask decoupling odd-denominator rational data from real digits; (iii) every finite dyadic logarithm series unconditionally — and every multi-prime rational-node logarithm series under the `GF-250` §G4 condition $C_\ell \ne 0$ — obeys a full-denominator limsup floor $\limsup \log_2 Q_n / P_n > 1$, ruling out an all-large-index irrationality-grade bound for each fixed family (while leaving exceptional subsequences and pairs chosen on unrelated indices undecided by the limsup alone); and (iv) in uniform logarithm-ray head transfer, splitting exponential sums modulo the global $T(S) = \operatorname{ord}_C(b)$ charges $T(S)/\sqrt{N}$ with $\log T(S) \gg S^{0.66}$, forcing that global-modulus upper-bound term to diverge for $S \ge C_0 (\log N)^{1/0.66}$ ($C_0$ large), far below the sufficient diagonal $S = N$ (or $S = N - o(N)$) for full-window transfer to $\ln 2$.
4. **Proposed method.** Optimize the split-horizon Weyl sum and interval-perturbation inequalities directly (B1); decompose $S = I + U/b^a + V/q$ adelically in $\mathbb{Q}/\mathbb{Z} \cong \bigoplus_p \mathbb{Q}_p/\mathbb{Z}_p$ to separate local radix, real, and off-radix orbit components (B2); derive sufficient scale-compatibility rules, same-sign/straddling floor-disagreement certifiers, and two-approximant lcm/product exclusion criteria (B3); replace Phase 41's squared degree-2 norm and naive $T/\sqrt{P}$ completion term by a degree-1 integer norm, exact order-$p$ subgroup kernel vanishing, an exact $v_p(Z_w) = 0$ / $A(0, S) = 0$ valuation theorem for full heads, and Carmichael-order sieve/large-prime bounds (B4); and give a self-contained symmetric shifted-Legendre Laplace-integral derivation of the Alladi–Robinson exponent for `BC-24` whose two-form irrationality measure transfers directly to base-$b$ run, periodic-block, transition, and short-prefix complexity bounds (B5).
5. **Independent alternative.** For B4, bypassing the global-modulus $T(S)/\sqrt{N}$ bound requires per-cell reduced moduli, occupied-class counts/lengths, or direct joint exponential-sum cancellation modulo $C p^e$ across residue classes modulo $T(S)$, rather than applying the triangle inequality per residue class. For B2/B5 on $\ln 2$, bypassing pure-series pre-clearing overhang requires direct interior-visit or discrepancy bounds on irrationality-grade Padé/Rukhadze–Hata approximants (which already achieve $\log_2 Q_n < P_n$ and $W_{\mathrm{post}} > \log_2 q_n$) or proving a positive-density visit law on the offset-two Taylor recurrence (`GF-182` §2).
6. **Weakest sufficient new theorem (sufficient conditions, not shown necessary).** (a) For full normality of $\ln 2$ via the sufficient full-head diagonal $F_S$: a uniform cancellation bound saving $T(S)$ across residue classes mod $C$ so that $D_N(F_S; b) \to 0$ at $S = N$ (or $S = N - o(N)$); for strict $D^+(\ln 2; b) < 1$, merely $D_N(F_S; b) \le 1 - \eta$ on a fixed positive fraction of the window, or a positive lower proportion of visits $\{b^j F_S\} \in [1/4+\varepsilon, 3/4-\varepsilon]$. (b) For $D^+(\ln 2; 2) < 1$ via B3.2: positive lower density of integer-part disagreements $\chi_j = 1$ for any calibrated same-sign pair with $[R_j^{(2)}, R_j^{(1)}] \subseteq [1/4, 3/4)$, or positive lower density of $\psi_j = 0$ for an opposite-sign straddling pair with $\min(R_j^-, R_j^+) \ge \delta > 0$.
7. **Evidence classification.** Theorems B1.1–B1.2, B2.1–B2.4, B3.1–B3.3, B4.1–B4.3, and B5.1–B5.2 are **Paper proof**. Explicit **External input** dependencies are: Erdős–Turán inequality (Montgomery Thm 16.3) and Prime Number Theorem (B2.4, B4.1–B4.2, B5.1); uniform Selberg upper-bound sieve (B4.2 super-logarithmic range only; B4.1's $16\times$ widening to $\gamma < 1$ needs PNT only); and Fouvry (1985) on large prime factors of $q - 1$ (B4.3 lower bound on $\log T(S)$). Every numerical table, rational enclosure, adelic masking witness, reversal duality check, kernel-subgroup membership check, 4,920-cell $v_p(Z_w) = 0$ unit scan, slashed $(12, 16]$ all-$N$ onset, and `BC-24` degree-$2n$ replay ($0 \le n \le 16$) is a zero-float **Finite certificate** in [`scripts/phase42_intrinsic_transfer_gemini.py`](../../scripts/phase42_intrinsic_transfer_gemini.py). `D^+ < 1`, simple normality, and full normality for $\ln 2$ and `BC-24` remain **Open**.

---

## Summary of Main Results

| Track | Result | Quantitative Headline | Label |
|---|---|---|---|
| **B1** | Split-Horizon Weyl & Discrepancy Transfer + Converse | Conservative bound $\Delta_{N,h}(x,S) \le \frac{2}{(b-1)N} b^{-(K_0 - N)}$ for $N \le K_0 = \lfloor P_{\mathrm{real}} - \log_b(\pi\lvert h\rvert)\rfloor$ (exact minimizing split at $L_* = \min(N, \max(0, \lfloor \log_b(1/c)\rfloor + 1))$); $\lvert D_N(x)-D_N(S)\rvert \le \frac{N-K}{N} + 2 b^{-g}$; converse sharp up to a bounded shift at $K = \max(0, \lceil P_{\mathrm{real}}\rceil + 1)$ | **Paper proof** + **Finite certificate** |
| **B2** | Exact Adelic Pre-Clearing Decomposition & Masking Barrier | $\{b^j S\} = \{b^j U/b^a + b^j V/q\}$; whenever $a > P$, every $w \in \{0,\dots,b-1\}^P$ is realized at identical $(b^a q, V, U \bmod b^{a-P})$; 12-node exact depth $a_n = 192n + v_2(n) + 1$ for all $1 \le n \le 6{,}148{,}914{,}691{,}236{,}517{,}205$ and uniform overhang $a_n > P_n$ on exact density $> 1 - 2^{-64}$; pure-series limsup floor $\limsup \log_2 Q_n / P_n > 1$ (dyadic unconditional; multi-prime under $C_\ell \ne 0$) | **Paper proof** + **Finite certificate** |
| **B3** | Multi-Representation Scale-Compatibility, Disagreement Certifier & Exclusion Dichotomy | Sufficient Weyl compatibility criterion; empty B1 overlap $[0, P_n^{(12)}] \cap [a_n^{(12)}, \infty) = \emptyset$ whenever $a_n^{(12)} > P_n^{(12)}$; exact equivalence $\chi_j = 1 \iff \{b^j x\} \in [R_j^{(2)}, R_j^{(1)})$ and straddling certifier $\psi_j = 0 \iff \{b^j x\} \in [R_j^-, 1 - R_j^+)$; two-approximant lcm/product bounds positive iff $\operatorname{lcm}(Q_i, D)\varepsilon_i < 1$ (resp. $Q_i D \varepsilon_i < 1$) | **Paper proof** + **Finite certificate** |
| **B4** | **16× Widening & Super-Logarithmic Breakthrough** on Logarithm-Ray Cutoffs + Global-Modulus Bound Limit | All nonempty-$M$ consecutive blocks $(K,S]$: **$\gamma < 1/16 \to \gamma < 1$** ($D_N \le N^{-(1-\gamma)/2+o(1)}$, PNT only); $(12,16]$ all-$N$ onset slashed **$J = 1024 \to 33$** (bin) and **$21$** (ter); full heads $F_S$: **$v_p(Z_w) = 0$, $A(0,S) = 0$ identically** + uniform Selberg sieve pushes past $O(\log N)$ to **$S \le c_b \frac{\log N \log\log N}{\log\log\log N}$**; Fouvry (1985) lower bound $\log T(S) \gg S^{0.66}$ forces global-modulus $T(S)/\sqrt{N}$ term to diverge for $S \ge C_0(\log N)^{1/0.66}$ ($C_0$ large) | **Paper proof** (+ **External input**: PNT; Selberg for super-log; Fouvry 1985 for order lower bound) + **Finite certificate** |
| **B5** | **Unconditional Intrinsic Base-$b$ Digit Laws for Repository Benchmark `BC-24` ($L(1, \chi_{-3})$)** | Self-contained Cauchy+Möbius Laplace–Legendre derivation of the Alladi–Robinson exponent (all $A_n$ odd, $Q_n$ even, binary $W_{\mathrm{post}}(S_n) > 1.136 \log_2 q_n$ eventually): $\mu(L(1,\chi_{-3})) < 8.31$, period-$d$ block cap $L < 7.31u + 8.31d$, $\ge 0.4722 \ln N$ (and $\ge 0.3273 \log_2 N$) transitions, $> 0.1367 L$ distinct $L$-words in first $L + \lfloor L/7.31\rfloor$ base-$b$ digits | **Paper proof** (+ **External input**: PNT) + **Finite certificate** |

---

## 1. Track B1 · Actual Orbit Comparison and the Usable Observation Horizon

Fix an integer radix $b \ge 2$, a real target $x \in \mathbb{R}$, a rational approximant $S \in \mathbb{Q}$ with exact positive error $\varepsilon := |x - S| > 0$, real precision $P_{\mathrm{real}} := -\log_b \varepsilon$, and a nonzero integer harmonic $h \in \mathbb{Z} \setminus \{0\}$. Set $e(t) := \exp(2\pi i t)$ and write
$$
\Delta_{N, h}(x, S) := \left| \frac{1}{N} \sum_{j=0}^{N-1} e(h b^j x) - \frac{1}{N} \sum_{j=0}^{N-1} e(h b^j S) \right|.
$$

### Theorem B1.1 (Split-Horizon Weyl-Sum and Interval-Discrepancy Transfer — Paper proof)

Set $c := \pi |h| \varepsilon$. Define the convenient conservative horizon
$$
K_0(S; h) := \begin{cases} \lfloor P_{\mathrm{real}} - \log_b(\pi |h|) \rfloor = \lfloor \log_b(1/c) \rfloor & \text{if } c \le 1, \\ 0 & \text{if } c > 1, \end{cases}
$$
and the minimizing split index $L_*(N; S, h) := \min\big(N,\ \max(0, \lfloor \log_b(1/c) \rfloor + 1)\big)$ (so $L_* = 0$ if $c > 1$, and $L_* = \min(N, K_0(S; h) + 1)$ if $c \le 1$). Then for every integer $N \ge 1$ and every shifted window $[M, M + L)$ ($M \ge 0, L \ge 1$):

1. **Sub-horizon Weyl bound ($N \le K_0(S; h)$):**
   $$
   \left| \sum_{j=0}^{N-1} e(h b^j x) - \sum_{j=0}^{N-1} e(h b^j S) \right|
   \le \frac{2 c (b^N - 1)}{b - 1}
   < \frac{2}{b - 1} b^{-(K_0(S; h) - N)},
   $$
   hence $\Delta_{N, h}(x, S) < \frac{2}{(b - 1) N} b^{-(K_0(S; h) - N)} \le \frac{2}{(b - 1) N}$. Similarly, on any sub-horizon window $[M, M + L)$ with $M + L \le K_0(S; h)$,
   $$
   \frac{1}{L} \left| \sum_{j=M}^{M+L-1} \big(e(h b^j x) - e(h b^j S)\big) \right|
   < \frac{2}{(b - 1) L} b^{-(K_0(S; h) - M - L)}.
   $$
2. **Split-horizon Weyl bound ($N > K_0(S; h)$):** Over integer splits $0 \le L \le N$, the split upper bound $B(L) := \frac{2 c (b^L - 1)}{b - 1} + 2(N - L)$ is minimized at $L = L_*$ (with $L = K_0$ tying whenever $c b^{K_0} = 1$). Explicitly, for $N > K_0(S; h)$:
   $$
   \left| \sum_{j=0}^{N-1} \big(e(h b^j x) - e(h b^j S)\big) \right|
   \le \begin{cases}
   \dfrac{2 c (b^{K_0 + 1} - 1)}{b - 1} + 2(N - K_0 - 1) & \text{if } c \le 1, \\[8pt]
   2 N & \text{if } c > 1.
   \end{cases}
   $$
   Splitting conservatively at $K_0(S; h)$ gives the convenient looser bound
   $$
   \Delta_{N, h}(x, S) \le 2\left(1 - \frac{K_0(S; h)}{N}\right) + \frac{2}{(b - 1) N}.
   $$
3. **Exact interval-discrepancy transfer:** For every integer right guard $g \ge 0$ and $K := \min\big(N,\ \max(0, \lfloor P_{\mathrm{real}} \rfloor - g)\big)$,
   $$
   \big| D_N(x; b) - D_N(S; b) \big| \le \frac{N - K}{N} + 2 b^{-g}.
   $$
   In particular, whenever $N \le \lfloor P_{\mathrm{real}} \rfloor$, choosing $g = \lceil \log_b N \rceil$ yields $|D_N(x; b) - D_N(S; b)| \le \frac{\log_b N + 3}{N}$.

*Proof.* For each $j \ge 0$, $|e(h b^j x) - e(h b^j S)| = 2 |\sin(\pi h b^j (x - S))| \le \min(2,\ 2 c b^j)$. Summing the linear bound over $0 \le j < L$ and the trivial bound $2$ over $L \le j < N$ gives $B(L) = \frac{2 c (b^L - 1)}{b - 1} + 2(N - L)$. Upon incrementing $L \to L + 1$, the change is $B(L + 1) - B(L) = 2(c b^L - 1)$. If $c > 1$, then $c b^L > 1$ for all $L \ge 0$, so $L_* = 0$ uniquely minimizes $B(L)$ at $B(0) = 2 N$. If $c \le 1$, then $c b^L \le 1$ for $0 \le L \le K_0$ (with equality possible only at $L = K_0$ when $c b^{K_0} = 1$) and $c b^L > 1$ for $L \ge K_0 + 1$, so $L_* = \min(N, K_0 + 1)$ minimizes $B(L)$ (with $K_0$ also attaining the minimum at equality $c b^{K_0} = 1$). For $N \le K_0$, $c b^N = (c b^{K_0}) b^{-(K_0 - N)} \le b^{-(K_0 - N)}$, giving part (1) (and the window bound via $\sum_{j=M}^{M+L-1} b^j < b^{M+L}/(b-1)$). For $N > K_0$ and $c \le 1$, $L_* = K_0 + 1$ uses the geometric sum through index $K_0$ followed by $2(N - K_0 - 1)$, whereas the conservative split $L = K_0$ bounds the first $K_0$ terms by $\frac{2}{b-1}$ and the remaining $N - K_0$ terms by $2(N - K_0)$, giving part (2). Note that $K_0$ is a sufficient horizon for the geometric estimate, not a necessary cutoff for individual shifts: individual phases can return to agreement after the split whenever $h b^j (x - S)$ passes near an integer.

For part (3), write $A_I(z) := \#\{0 \le j < N : \{b^j z\} \in I\}$ for any half-open arc $I \subset \mathbb{T} = \mathbb{R}/\mathbb{Z}$ of length $|I|$. For every $0 \le j < K$, $b^j |x - S| \le b^{K - 1} b^{-P_{\mathrm{real}}} \le b^{-g-1} < b^{-g}$ strictly, so $\{b^j x\} \in I$ implies $\{b^j S\} \in I^{+b^{-g}}$ (the $b^{-g}$-thickening of $I$ on $\mathbb{T}$, of length $\le |I| + 2 b^{-g}$; the strict circle distance makes either boundary convention for the thickened/shrunk arcs safe). If $I^{+b^{-g}}$ wraps around $0$ on $\mathbb{T}$ and has length $< 1$, its complement in $[0, 1)$ is a single interval $J$, so $A_{I^{+b^{-g}}}(S) - |I^{+b^{-g}}| N = -(A_J(S) - |J| N) \le N D_N(S; b)$ (and if it fills $\mathbb{T}$, the difference is $0$). Hence
$$
\begin{aligned}
A_I(x) - |I| N
&\le \#\{j < K : \{b^j S\} \in I^{+b^{-g}}\} + (N - K) - |I| N \\
&\le \big(A_{I^{+b^{-g}}}(S) - |I^{+b^{-g}}| N\big) + (|I^{+b^{-g}}| - |I|) N + (N - K) \\
&\le N D_N(S; b) + 2 b^{-g} N + (N - K).
\end{aligned}
$$
For the lower bound, if $|I| \le 2 b^{-g}$ then $A_I(x) - |I| N \ge -2 b^{-g} N$ trivially; if $|I| > 2 b^{-g}$, shrinking $I$ by $b^{-g}$ on both sides to $I^{-b^{-g}}$ of length $|I| - 2 b^{-g}$ gives $\{b^j S\} \in I^{-b^{-g}} \implies \{b^j x\} \in I$ for all $j < K$, so
$$
\begin{aligned}
A_I(x) - |I| N
&\ge \#\{j < K : \{b^j S\} \in I^{-b^{-g}}\} - |I| N \\
&= \big(A_{I^{-b^{-g}}}(S) - |I^{-b^{-g}}| N\big) - \#\{K \le j < N : \{b^j S\} \in I^{-b^{-g}}\} - 2 b^{-g} N \\
&\ge -N D_N(S; b) - (N - K) - 2 b^{-g} N.
\end{aligned}
$$
Dividing by $N$ yields $D_N(x; b) \le D_N(S; b) + \frac{N - K}{N} + 2 b^{-g}$; swapping $x$ and $S$ proves part (3). Finally, when $N \le \lfloor P_{\mathrm{real}} \rfloor$, $g = \lceil \log_b N \rceil \le N$ gives $K \ge N - g$, so $N - K \le g < \log_b N + 1$ and $2 b^{-g} \le 2/N$, giving $(\log_b N + 3)/N$. $\square$

*Remark on raw digit equality vs circle distance.* A real error $\varepsilon = b^{-P_{\mathrm{real}}}$ guarantees circle proximity $|b^j x - b^j S| = b^{-(P_{\mathrm{real}} - j)}$, **not** raw digit equality up to position $\lfloor P_{\mathrm{real}} \rfloor$, because carries propagate across runs of $(b-1)$s. Concretely, for Phase 41's 12-node identity at $n = 4$, our verifier certifies $\lfloor P_{\mathrm{real}} \rfloor = 483$ ($2^{-484} < \ln 2 - S_4 < 2^{-483}$), yet while binary digits 1–479 match, digits 480–484 (0-indexed 479–483) are `01111` in $S_4$ vs `10001` in $\ln 2$ via a 4-bit carry across a dyadic boundary. Theorem B1.1(3) avoids this failure entirely by perturbing arcs on $\mathbb{T}$ with guard $g$.

### Theorem B1.2 (Horizon Converse — Sharpness up to a Bounded Shift — Paper proof)

Fix $b \ge 2$, any rational $S \in \mathbb{Q}$, any $\varepsilon > 0$, and put $K := \max\big(0,\ \lceil -\log_b \varepsilon \rceil + 1\big)$ (so $K \ge 0$ and the scaled open interval $(b^K S, b^K(S + \varepsilon))$ has length $b^K \varepsilon \ge b > 1$). For every $N > K$:

1. There exist irrationals $x_1, x_2 \in (S, S + \varepsilon)$ (with the prescribed sign $x_i > S$) such that $x_1 \in K_b$ is nondisjunctive (omits a finite base-$b$ word) with post-horizon discrepancy $D_{[K, N)}(x_1; b) \ge 1 - b^{-N}$ and prefix discrepancy $D_N(x_1; b) \ge 1 - \frac{K}{N} - b^{-N}$, while $x_2$ is base-$b$ normal ($D_N(x_2; b) \to 0$).
2. Independently of any harmonic, there exists a rational $x_3 \in (S, S + \varepsilon)$ whose orbit $\{b^j x_3\}$ is the **exact** two-cycle $\frac{1}{b+1}, \frac{b}{b+1}$ for every $j \ge K$. For every nonzero harmonic $h$ with $(b + 1) \nmid h$, the observed character $e(h b^j x_3)$ is nontrivial on this cycle; in particular, on $b = 2, h = 1$ the post-horizon Weyl sums of $x_1$ and $x_3$ satisfy
   $$
   \left| \frac{1}{N} \sum_{j=K}^{N-1} e(2^j x_1) - \frac{1}{N} \sum_{j=K}^{N-1} e(2^j x_3) \right| \ge \frac{3}{2}\left(1 - \frac{K}{N}\right) - \frac{3}{N}.
   $$

*Proof.* Set $r_0 := \{b^K S\} \in [0, 1)$ and note $b^{-K} \le \varepsilon / b$. For $x_1$, let $y_1 := 1 - r_0 \in (0, 1)$ if $r_0 > 0$ (and $y_1 := 0$ if $r_0 = 0$), so $b^K S + y_1 \in \mathbb{Z}$. Choose the sparse irrational tail $\eta := \sum_{m \ge 2} b^{-(2 N + 2 + m!)} \in (0, b^{-2N - 2})$, and set $x_1 := S + b^{-K}(y_1 + \eta)$. Since $0 < y_1 + \eta < 1 + b^{-2N-2} < b$, we have $x_1 \in (S, S + \varepsilon)$, and $b^K x_1 = (b^K S + y_1) + \eta$ has fractional part $\eta$. Because the gaps $m! - (m-1)!$ grow without bound, $x_1$ is irrational, its expansion after position $K$ never contains the word `11` (so the word `1^{K+1}` never occurs anywhere in $x_1$, making $x_1$ nondisjunctive), and the proportion of shifts $j < M$ with $\{b^j x_1\} \in [0, b^{-L})$ tends to $1$ for every fixed $L$, placing $x_1 \in K_b$. Moreover, for every $K \le j < N$, $\{b^j x_1\} = b^{j - K} \eta \in (0, b^{-N-2}) \subset [0, b^{-N})$, so all $N - K$ post-horizon orbit points lie in $[0, b^{-N})$, yielding $D_{[K, N)}(x_1; b) \ge 1 - b^{-N}$ and $D_N(x_1; b) \ge 1 - \frac{K}{N} - b^{-N}$.

For $x_2$, pick any base-$b$ normal number $\nu \in (0, 1)$ (e.g. Champernowne or Stoneham $\alpha(b, c)$) and set $x_2 := S + b^{-K} \nu \in (S, S + \varepsilon)$; by rational translation and scaling invariance of normality (`CC-10`), $x_2$ is base-$b$ normal.

For $x_3$, let $y_3 \in (0, 1]$ be the representative of $\frac{1}{b+1} - r_0 \pmod 1$ (i.e. $y_3 := \{\frac{1}{b+1} - r_0\}$ when $r_0 \ne \frac{1}{b+1}$ and $y_3 := 1$ when $r_0 = \frac{1}{b+1}$), and set $x_3 := S + b^{-K} y_3$. Since $0 < y_3 \le 1 < b$, $x_3 \in (S, S + \varepsilon)$, and $\{b^K x_3\} = \{r_0 + y_3\} = \frac{1}{b+1}$, so $\{b^j x_3\}$ alternates **exactly** between $\frac{1}{b+1}$ and $\frac{b}{b+1}$ for all $j \ge K$. Whenever $(b + 1) \nmid h$, $\operatorname{Re} e(h b^j x_3) = \cos\big(\frac{2\pi h}{b+1}\big) < 1$ for all $j \ge K$. On $b = 2, h = 1$, $\operatorname{Re} e(2^j x_3) = -1/2$ for every $j \ge K$, against $\operatorname{Re} e(2^j x_1) \ge 1 - 2\pi \cdot 2^{-N-2}$ for $K \le j < N$, giving difference $\ge \frac{3}{2}(1 - K/N) - \pi 2^{-N-1} > \frac{3}{2}(1 - K/N) - \frac{3}{N}$. $\square$

*Sharpness scope.* The horizon obstruction is sharp **up to a bounded shift**: whenever $b^j \varepsilon < 1$, the scaled open interval $(b^j S, b^j(S + \varepsilon))$ has length $< 1$ and cannot realize every residue in $[0, 1)$, whereas once $b^j \varepsilon > 1$ it realizes every residue in $[0, 1)$. Theorem B1.2 proves sufficiency at $K = \max(0, \lceil -\log_b \varepsilon \rceil + 1)$ (where $b^K \varepsilon \ge b > 1$), with no minimality claim for that exact integer.

**Finite certificate (B1).** On Phase 41's 12-node $S_1$ ($\lfloor P_{\mathrm{real}} \rfloor = 121$), [`scripts/phase42_intrinsic_transfer_gemini.py`](../../scripts/phase42_intrinsic_transfer_gemini.py) constructs explicit **finite rational (`Fraction`) witnesses** $x_1, x_2 \in (S_1, S_1 + 2^{-121})$ matching $\ln 2$ on all 120 bits $[1..120]$ while attaining post-horizon ($[122, 182)$) binary digits `0^60` ($D_{[122,182)} > 999/1000$) and the exact two-cycle `(01)^30` ($D_{[122,182)} = 2/3$, corresponding to $x_3$ above), and verifies $|D_{64}(x_{\mathrm{pert}}) - D_{64}(S_1)| \approx 263/10000 \le 9/32$.

---

## 2. Track B2 · The Pre-Clearing Orbit Problem

Write any reduced base-$b$ rational approximant ($b \ge 2$, specializing to $b = 2$) of the displayed denominator form as
$$
S = \frac{A}{b^a q}, \qquad \gcd(b, q) = 1,\quad \gcd(A, b q) = 1,\quad a \ge 1,
$$
and take base-$b$ digits to be the canonical floor digits $d_m(t) = \lfloor b^m t \rfloor - b \lfloor b^{m-1} t \rfloor \in \{0, \dots, b - 1\}$ (non-terminating in $(b-1)^\infty$). Note that for a composite radix $b$, an arbitrary radix-supported denominator need not be a pure power of $b$; our setup treats reduced denominators of the form $b^a q$ with $\gcd(b, q) = 1$, where the radix principal projection $\pi_b(S)$ maps into $\mathbb{Z}[1/b]/\mathbb{Z} \cong \bigoplus_{p \mid b} \mathbb{Q}_p / \mathbb{Z}_p$.

Suppose $S$ approximates $x$ to precision $P$ digits ($|x - S| \le b^{-P}$). The **post-clearing usable window** is $W_{\mathrm{post}}(S) := (P - a)_+$. For Phase 41's 12-node identity (`GF-249`/`GF-250`), $P_{\mathrm{real}}(S_n) = 120 n + \log_2 n + O(1)$ (and uniformly $P_{\mathrm{real}}(S_n) < 120 n + 3 + \log_2 n$ for every $n \ge 1$, proved in Theorem B2.3 below), while the unshifted binary depth satisfies $a_n = 192 n + v_2(n) + 1$ throughout $1 \le n \le 6{,}148{,}914{,}691{,}236{,}517{,}205$ and on exact density $> 1 - 2^{-63}$, leaving $W_{\mathrm{post}} = 0$ and a uniform pre-clearing overhang $a_n - P_{\mathrm{real}}(S_n) > 72 n - \log_2 n - 2 \ge 70$ throughout the Theorem B2.3 range. We now resolve what pre-clearing numerator arithmetic CAN and CANNOT force.

### Theorem B2.1 (Exact Adelic Pre-Clearing Decomposition & Real-vs-$b$-Adic Reversal Duality — Paper proof)

Let $S = \frac{A}{b^a q}$ ($\gcd(b, q) = 1$, $\gcd(A, b q) = 1$, $a \ge 1$). Write Euclidean division $A = Q_0 q + R_0$ ($0 \le R_0 < q$), and the unique partial-fraction (adelic) decomposition in $\mathbb{Q}/\mathbb{Z} \cong \bigoplus_p \mathbb{Q}_p/\mathbb{Z}_p$:
$$
S = I + \frac{U}{b^a} + \frac{V}{q}, \qquad I \in \mathbb{Z},\quad U := (A q^{-1}) \bmod b^a \in \{0, \dots, b^a - 1\},\quad V := (A b^{-a}) \bmod q \in \{0, \dots, q - 1\},
$$
with ordinary integer representatives $U, V$ (at $q = 1$, $V = 0$ and $\operatorname{ord}_1(b) = 1$). Then:
1. **Exact zero-carry pre-clearing identity:**
   $$
   Q_0 = b^a I + U + \left\lfloor \frac{b^a V}{q} \right\rfloor, \qquad R_0 = (b^a V) \bmod q.
   $$
   The first $a$ canonical base-$b$ digits of $\{S\}$ coincide digit-for-digit with those of $(Q_0 \bmod b^a)/b^a$, which equals the mod-$b^a$ integer sum of $U$ and the first $a$ base-$b$ digits $\lfloor b^a V / q \rfloor$ of $V/q$, with **zero carry from positions $> a$**.
2. **Homomorphic pre-clearing orbit and Fourier product:** For every shift $j \ge 0$,
   $$
   \{b^j S\} = \left\{ \frac{b^j U}{b^a} + \frac{b^j V}{q} \right\}, \qquad
   e(h b^j S) = e\!\left(\frac{h b^j U}{b^a}\right) e\!\left(\frac{h b^j V}{q}\right).
   $$
   Here $\pi_b(S) := U/b^a \pmod 1$ (the projection onto $\mathbb{Z}[1/b]/\mathbb{Z} \cong \bigoplus_{p \mid b} \mathbb{Q}_p / \mathbb{Z}_p$) is **strictly additive** across rational summands ($S = \sum_r t_r \implies \pi_b(S) \equiv \sum_r \pi_b(t_r) \pmod 1$), independently of $q$.
3. **Real-vs-$b$-adic reversal duality:** Expand $U = \sum_{r=0}^{a-1} u_r b^r$ ($u_r \in \{0, \dots, b - 1\}$).
   - When $b$ is prime, the $b$-adic Laurent expansion of $S \in \mathbb{Q}_b$ is $\sum_{r=0}^{a-1} u_r b^{r - a} + (I + V/q)$, whose nonnegative-power part $I + V/q \in \mathbb{Z}_b$ and negative-power block $\sum_{r=0}^{a-1} u_r b^{r-a}$ are independent. Thus the **lowest** $a - P$ digits $u_0, \dots, u_{a - P - 1}$ determine the $b$-adic congruence $b^a S \bmod b^{a - P} \mathbb{Z}_b$, while the **highest** $P$ digits $u_{a-1}, \dots, u_{a - P}$ (in reversed order) supply the first $P$ real digits of $U/b^a$. Whenever $a > P$, these two digit sets are **completely disjoint**.
   - On the periodic odd component $V/q = M/(b^T - 1)$ ($T = \operatorname{ord}_q(b)$, with $\operatorname{ord}_1(b) = 1$, and $M = V(b^T - 1)/q \in \{0, \dots, b^T - 1\}$), the real base-$b$ expansion of $V/q$ repeats the $T$-digit MSB-to-LSB block of $M$ (including any leading zeros), while the $b$-adic expansion of $-V/q = M/(1 - b^T) = \sum_{s \ge 0} M b^{s T}$ (in $\mathbb{Z}_b$ for prime $b$, or $\varprojlim \mathbb{Z}/b^k\mathbb{Z}$ in general) repeats the **exact digit-reversal** (LSB-to-MSB) of that same $T$-digit block.

*Proof.* By CRT, $A = b^a q I + q U + b^a V$. Dividing by $q$ gives $Q_0 + R_0/q = b^a I + U + b^a V / q = (b^a I + U + \lfloor b^a V/q \rfloor) + \{b^a V/q\}$. Since $R_0/q \in [0, 1)$ and $\{b^a V/q\} \in [0, 1)$, equating integer and fractional parts yields (1), and $0 \le R_0/(b^a q) < b^{-a}$ cannot carry into the integer $Q_0$, so the first $a$ canonical floor digits of $\{S\}$ coincide with those of $(Q_0 \bmod b^a)/b^a$. Part (2) follows from $\{S\} = \{U/b^a + V/q\}$ and the endomorphism $t \mapsto b t \pmod 1$ of $\mathbb{T}$, with additivity of $\pi_b$ given by the canonical projection $\mathbb{Q}/\mathbb{Z} \to \mathbb{Z}[1/b]/\mathbb{Z} \cong \bigoplus_{p \mid b} \mathbb{Q}_p/\mathbb{Z}_p$. For (3), $U/b^a = \sum_{m=1}^{a} u_{a-m} b^{-m}$ reverses the index order $r \mapsto a - m$, separating $\{a - P, \dots, a - 1\}$ from $\{0, \dots, a - P - 1\}$ whenever $a > P$. Finally, $(1 - b^T)^{-1} = \sum_{s \ge 0} b^{sT}$ in $\varprojlim \mathbb{Z}/b^k\mathbb{Z}$ gives $-V/q = \sum_{s \ge 0} M b^{sT}$, repeating the $T$-digit representation of $M$ (including leading zeros in the real block) in reverse order. $\square$

### Theorem B2.2 (Pre-Clearing Adelic Masking Barrier — Paper proof)

Let $a > P \ge 1$ and $q \ge 1$ with $\gcd(b, q) = 1$, and fix a reference reduced rational $S = A/(b^a q) = I + U^{(0)}/b^a + V/q$ ($\gcd(A, b q) = 1$) with ordinary integer representatives $V \in \{0, \dots, q - 1\}$ ($\gcd(V, q) = 1$) and $u_{\mathrm{low}} := U^{(0)} \bmod b^{a - P} \in \{0, \dots, b^{a - P} - 1\}$ ($\gcd(u_{\mathrm{low}}, b) = 1$). Then for **every** prescribed base-$b$ prefix word $w = (w_1, \dots, w_P) \in \{0, \dots, b - 1\}^P$, there exists a **unique** integer $U_{\mathrm{hi}} \in \{0, \dots, b^P - 1\}$ such that
$$
U := b^{a - P} U_{\mathrm{hi}} + u_{\mathrm{low}}, \qquad \widetilde{S} := \left\{ \frac{U}{b^a} + \frac{V}{q} \right\}
$$
defines a reduced rational $\widetilde{S} = \widetilde{A}/(b^a q)$ satisfying simultaneously:
1. **Identical reduced denominator:** $\gcd(\widetilde{A}, b q) = 1$, so $\operatorname{den}(\widetilde{S}) = b^a q$ (identical off-radix denominator $q$, identical prime-band cancellations, identical multiplicative order $\operatorname{ord}_q(b)$);
2. **Identical post-clearing orbit and all off-radix local parts:** $\{b^j \widetilde{S}\} = \{b^j S\}$ for every $j \ge P$ (and in particular every $j \ge a$), and $\pi_p(\widetilde{S}) = \pi_p(S)$ for every prime $p \nmid b$;
3. **Identical low $b$-adic congruences:** $U \equiv u_{\mathrm{low}} \pmod{b^{a - P}}$, equivalently $b^a(\widetilde{S} - S) \in b^{a - P} \mathbb{Z}_{(b)}$ (all $a - P$ least significant base-$b$ digits of $U$ are preserved);
4. **Arbitrary real pre-clearing digits:** the first $P$ canonical base-$b$ digits of $\widetilde{S}$ equal $w_1 \dots w_P$ **identically**.

*Proof.* Set $\alpha := \{u_{\mathrm{low}}/b^a + V/q\} \in [0, 1)$, $K_\alpha := \lfloor b^P \alpha \rfloor \in \{0, \dots, b^P - 1\}$, $\theta := \{b^P \alpha\} \in [0, 1)$, and $W := \sum_{m=1}^P w_m b^{P - m} \in \{0, \dots, b^P - 1\}$. Because $U/b^a + V/q \equiv U_{\mathrm{hi}}/b^P + \alpha \pmod 1$ and the remainder $\theta = \{b^P \alpha\} \in [0, 1)$ is unaffected by adding the integer $U_{\mathrm{hi}}$ after multiplying by $b^P$, we have the exact identity (handling wrap-around and exact endpoints alike)
$$
\left\lfloor b^P \left\{ \frac{U_{\mathrm{hi}}}{b^P} + \alpha \right\} \right\rfloor = \big(U_{\mathrm{hi}} + K_\alpha\big) \bmod b^P.
$$
Thus the first $P$ canonical base-$b$ digits of $\widetilde{S}$ equal $w_1 \dots w_P$ if and only if $U_{\mathrm{hi}} \equiv W - K_\alpha \pmod{b^P}$, giving a unique $U_{\mathrm{hi}} \in \{0, \dots, b^P - 1\}$. For coprimality, $\widetilde{A} \equiv q U + b^a V \pmod{b^a q}$ satisfies $\widetilde{A} \equiv q u_{\mathrm{low}} \pmod{b^{a-P}}$ (hence $\gcd(\widetilde{A}, b) = 1$ since $a - P \ge 1$) and $\widetilde{A} \equiv b^a V \pmod q$ (hence $\gcd(\widetilde{A}, q) = \gcd(V, q) = 1$). Parts (2) and (3) follow immediately from $\widetilde{S} - S \equiv (U_{\mathrm{hi}} - U_{\mathrm{hi}}^{(0)})/b^P \pmod 1 \in b^{-P}\mathbb{Z}$, which vanishes upon multiplication by $b^j$ for every $j \ge P$ and leaves $U \bmod b^{a - P}$ and all off-radix projections unchanged. $\square$

*Barrier interpretation.* Whenever $a > P$, **no argument whose inputs consist solely of these rational data — namely (a) off-radix denominator size/order/equidistribution of $V/q$, (b) off-radix prime-band congruences, and (c) low $b$-adic congruences modulo $b^{a - P}$ — can exclude any length-$P$ digit prefix $w$** (including $0^P$, $(b-1)^P$, or any maximal-discrepancy prefix). Adding a fixed real enclosure $|x - \widetilde{S}| \le b^{-P}$ or requiring $\widetilde{S}$ to arise from a particular Taylor/logarithm identity supplies extra constraints outside these rational data alone.

### Theorem B2.3 (Exact All-Finite and Density-$(1 - 2^{-64})$ Overhang of the 12-Node Identity — Paper proof)

For Phase 41's 12-node dyadic $\ln 2$ identity $S_n = A_n / (2^{a_n} q_n)$ (`GF-249`/`GF-250`):

1. For every integer $1 \le n < \frac{2^{64} + 1}{3}$ (largest integer $n = 6{,}148{,}914{,}691{,}236{,}517{,}205$), we have **exact equality**
   $$
   a_n = 192 n + v_2(n) + 1.
   $$
2. On the complement of all maximal ties — an explicit subset of $\mathbb{N}$ whose **exact asymptotic density exists and exceeds $1 - 2^{-64}$** — we have $a_n \ge 192 n + v_2(n) + 1$; on the complement of all earlier contenders — whose **exact asymptotic density exists and exceeds $1 - 2^{-63}$** — we have exact equality $a_n = 192 n + v_2(n) + 1$. Moreover, unconditionally for **every** integer $n \ge 1$,
   $$
   \ln 2 - S_n > \frac{2^{-120 n}}{8 n}, \qquad P_{\mathrm{real}}(S_n) < 120 n + 3 + \log_2 n.
   $$
   Consequently, on every index $n \ge 1$ where $a_n \ge 192 n + v_2(n) + 1$ (in particular all $1 \le n \le 6{,}148{,}914{,}691{,}236{,}517{,}205$ and the exact-density $> 1 - 2^{-64}$ set), the pre-clearing overhang is uniformly positive:
   $$
   a_n - P_{\mathrm{real}}(S_n) > 72 n + v_2(n) - \log_2 n - 2 \ge 70 > 0,
   $$
   certifying empty overlap $[0, P_{\mathrm{real}}(S_n)] \cap [a_n, \infty) = \emptyset$ (upgrading `GF-250` §G4's subsequence limsup).
3. **Deep-band cancellation:** For **every** $n \ge 1$, the deep $k_i = 8$ terms ($16 n \le r \le 24 n$) have total real magnitude $< 2^{-80 n}$, so their 2-adic and odd adelic projections sum to within $2^{-80 n}$ of $0$ on $\mathbb{T}$ (while supplying the maximal 2-adic depth $a_n = 192 n + v_2(n) + 1$ on the equality set). Quantitative lower bounds on the individual projections ($\pi_2, \pi_{\mathrm{odd}} \in (1/10, 9/10)$) are established only at $n = 1$ in the finite certificate below.

*Proof.* Write $x_i = j_i / 2^{k_i}$. Among the 12 nodes, the nine nodes with $k_i h_i < 192$ have integer coefficients and $\max k_i h_i = 180$ (attained at $(15, 31, 12, 180)$), so every term from those nine nodes has 2-adic denominator valuation at most $180 n + \lfloor \log_2(24 n) \rfloor < 192 n + 1$ for every $n \ge 1$. For the three tied $k_i = 8, h_i = 24$ nodes $(8, -3, 24, -18)$, $(8, -1, 24, 174)$, $(8, 5, 24, -360)$, the combined term at index $r \in [1, 24 n]$ is $N(r) / (r \cdot 2^{8 r})$ with $N(r) := (-1)^{r-1}(-18(-3)^r + 174(-1)^r - 360 \cdot 5^r)$. Since $3^8 \equiv 5^8 \equiv 1 \pmod{32}$, whenever $8 \mid r$ we have
$$
N(r) \equiv -(-18 + 174 - 360) = 204 \equiv 12 \pmod{32} \implies v_2(N(r)) = 2.
$$
At the endpoint $r = 24 n$, $8 \mid r$, so the endpoint score is $E := 8(24 n) + v_2(24 n) - 2 = 192 n + v_2(n) + 1$.

Since $N(r)$ is even at every $r \ge 1$ ($v_2(N(r)) \ge 1$), any earlier contender $r = 24 n - v$ ($1 \le v < 24 n$) reaching score $8 r + v_2(r) - v_2(N(r)) \ge E$ must satisfy $v_2(r) \ge 8 v + v_2(n) + 2 > v_2(n) + 3 = v_2(24 n)$. By ultrametricity, $v_2(v) = v_2(24 n) = v_2(n) + 3$, so $v = 8 m$ with $m \ge 1$, $v_2(m) = v_2(n)$, and $8 \mid r$, whence $v_2(N(r)) = 2$ and $r = 8(3 n - m)$ has exact score
$$
8(24 n - 8 m) + v_2(8(3 n - m)) - 2 = E + v_2(3 n - m) - 64 m - v_2(n).
$$
Thus $r = 24 n - 8 m$ is a contender (score $\ge E$) if and only if $3 n > m$ and $v_2(3 n - m) \ge 64 m + v_2(n)$ (which automatically forces $v_2(3 n) = v_2(m)$, i.e. $v_2(n) = v_2(m)$), equivalently $3 n > m$ and the single congruence
$$
3 n \equiv m \pmod{2^{64 m + v_2(m)}}.
$$
Since $m < 2^{64 m + v_2(m)}$, any contender has $3 n - m \ge 2^{64 m + v_2(m)} \ge 2^{64}$, hence $r = 8(3 n - m) \ge 2^{67}$ and $24 n = r + 8 m \ge 2^{67} + 8$, i.e. $n \ge (2^{64} + 1)/3$. Therefore the endpoint maximum is unique for every $1 \le n < (2^{64} + 1)/3$ (largest integer $6{,}148{,}914{,}691{,}236{,}517{,}205$), proving (1).

For the density bounds and existence of asymptotic densities in (2), let $C_m := \{n \ge 1 : 3 n > m,\ 3 n \equiv m \pmod{2^{64 m + v_2(m)}}\}$ be the set of $n$ for which $m$ is a contender; its density is $2^{-64 m - v_2(m)} \le 2^{-64 m}$. A maximal tie is one of two types:
- an **endpoint tie** (maximum score $= E$, attained at $r = 24 n$ and some $m \ge 1$), which lies in $E_m := \{n \in C_m : v_2(3 n - m) = 64 m + v_2(m)\}$ (the extra exact-valuation bit fixes a single congruence class modulo $2^{64 m + v_2(m) + 1}$, of density $2^{-64 m - v_2(m) - 1}$); or
- a **tie strictly above the endpoint** (maximum score $> E$, attained by at least two distinct contenders $1 \le m_1 < m_2$), which therefore requires $n \in C_{m_2}$ for some $m_2 \ge 2$.

Hence the set of all maximal ties is contained in $E_1 \cup \bigcup_{m \ge 2} (E_m \cup C_m)$ (with $E_m \subseteq C_m$), with upper density at most $2^{-65} + 2 \sum_{m \ge 2} 2^{-64 m} < 2^{-64}$, while the union of all contenders $\bigcup_{m \ge 1} C_m$ has upper density at most $\sum_{m \ge 1} 2^{-64 m} < 2^{-63}$. To justify countable unions and prove **existence** of the asymptotic densities, fix $M \ge 1$. For $n \le X$, any contender $m$ satisfies $2^{64 m} \le 3 n - m < 3 X$, so $m \le \log_2(3 X)/64$; thus the discarded congruences $m > M$ contain at most $X \sum_{m > M} 2^{-64 m} + O(\log X)$ integers in $[1, X]$. For $m \le M$, $\bigcup_{m=1}^M C_m$ is periodic apart from finitely many initial indices ($n \le M/3$), so sending $M \to \infty$ proves that the exact asymptotic density of $\bigcup_{m \ge 1} C_m$ (and hence of its complement, on which $a_n = E$) exists and is $< 2^{-63}$ (complement $> 1 - 2^{-63}$). For maximal ties, also truncate the valuations $v_2(3 n - m)$ ($1 \le m \le M$) at $J > 64 M + \max_{1 \le m \le M} v_2(m)$: below this cap, the scores of all contenders $1 \le m \le M$ are determined modulo $2^{J + 1}$ (periodic apart from finitely many initial indices), while the exceptional set where $v_2(3 n - m) \ge J$ for some $1 \le m \le M$ lies in at most $M$ residue classes modulo $2^J$, of density at most $M 2^{-J}$. Sending first $J \to \infty$ and then $M \to \infty$ proves existence of the exact asymptotic density of maximal ties ($< 2^{-64}$) and of its complement (density $> 1 - 2^{-64}$, where $a_n \ge E$).

For the all-$n$ overhang in (2), the three slow nodes $(5, -1, 24, -183)$, $(5, 1, 24, 18)$, and $(10, 1, 12, 174)$ have $|x_i|^{h_i} = 2^{-120}$ and even cutoffs $h_i n$, so all three have strictly positive signed remainders for every $n \ge 1$; the $-183$ term at $x = -1/32$ alone contributes at least $\frac{183 \cdot 2^{-120 n}}{32(24 n + 1)} \ge \frac{183}{32 \cdot 25} \cdot \frac{2^{-120 n}}{n}$. Each of the nine remaining (fast) nodes has $2^{120}|x_i|^{h_i} < 1$, so its absolute remainder at step $n \ge 1$ is bounded by $\frac{|a_i|}{h_i n} \frac{|x_i|}{1 - |x_i|} |x_i|^{h_i n} \le \frac{|a_i|}{h_i} \frac{|x_i|}{1 - |x_i|} (2^{120}|x_i|^{h_i}) \frac{2^{-120 n}}{n}$. Exact rational arithmetic (checked in the B2 verifier) gives
$$
\sum_{\mathrm{fast}} \frac{|a_i|}{h_i} \frac{|x_i|}{1 - |x_i|} \big(2^{120} |x_i|^{h_i}\big) < \frac{183}{32 \cdot 25} - \frac{1}{8}.
$$
Subtracting gives $\ln 2 - S_n > \frac{2^{-120 n}}{8 n}$ and hence $P_{\mathrm{real}}(S_n) < 120 n + 3 + \log_2 n$ for every $n \ge 1$, whence $a_n - P_{\mathrm{real}}(S_n) > 72 n + v_2(n) - \log_2 n - 2 \ge 70 > 0$ whenever $a_n \ge E$.

For (3), the three $k_i = 8$ nodes satisfy $|x_i|^{16} \le (5/256)^{16} < 2^{-80}$ separately and $\sum_{k_i = 8} \frac{|a_i| |x_i|^{16}}{16(1 - |x_i|)} < 2^{-80}$ (exact rational check in the B2 verifier). Bounding the sum over $16 n \le r \le 24 n$ by the geometric tail from $r = 16 n$ yields $|\sum_{k_i = 8} a_i \sum_{r = 16 n}^{24 n} (-1)^{r-1} x_i^r/r| \le (\sum_{k_i=8} \frac{|a_i||x_i|^{16}}{16(1 - |x_i|)}) \max_{k_i=8} |x_i|^{16(n-1)} < 2^{-80 n}$ for every $n \ge 1$, so the 2-adic and odd projections of the deep band cancel modulo $1$ to within $2^{-80 n}$. $\square$

*Exact giant-index stress tests (verified modularly in the B2 script).* At $n = (2^{65} + 1)/3$, $v_2(3 n - 1) = 65$ while $3 n - m < 2^{128}$ for all $m \ge 2$, so the $m = 1$ contender uniquely wins and $a_n = E + 1$. At $n = (5 \cdot 2^{64} + 1)/3$, $v_2(3 n - 1) = 64$ and $v_2(n) = 0$, so the endpoint $r = 24 n$ and $m = 1$ ($r = 24 n - 8$) tie at score $E$. Their normalized units modulo $4$ are each $(N(r)/4)/(r / 2^{v_2(r)}) \equiv 3 / 1 = 3 \pmod 4$, so their sum drops valuation by $1$ ($3 + 3 \equiv 2 \pmod 4$); meanwhile every other term has score at most $E - 2$ (for $m \ge 2$, even reaching $E - 1$ would require $3 n - m \ge 2^{127}$, and indices with $8 \nmid v$ have $v_2(r) \le 2$), proving $a_n = E - 1$ at this explicit tie.

### Theorem B2.4 (Positive Pre-Clearing Parity Exclusion & Universal Node-Depth Conservation — Paper proof)

1. **What pre-clearing structure CAN force:** Let $S = A/(2^a q)$ ($\gcd(A, 2q) = 1$, $q$ odd) satisfy $|x - S| \le 2^{-P}$ and the **full irrationality-grade condition** $2^a q < 2^P / (2 D)$ for an odd integer $D \ge 1$ (e.g. $D = 2^d - 1$). Then for **every** pre-clearing shift $0 \le u < a$ and every $M \in \mathbb{Z}$, the integer $\Delta = D A - M \cdot 2^{a - u} q$ is **odd** (hence nonzero with zero odd-prime divisibility checks needed), forcing
   $$
   \|D \cdot 2^u x\| \ge \frac{2^u}{2^a q} - D \cdot 2^{u - P} > \frac{2^u}{2^{a+1} q}.
   $$
2. **Universal Node-Depth Conservation Barrier (why no fixed pure logarithm series satisfies an all-large-index irrationality-grade bound $2^a q < 2^P$):** Let $\ln 2 = \sum_{i=1}^s a_i \ln(1 + j_i/d_i)$ ($d_i \ge 2$, $0 < |j_i| < d_i$, reduced, $a_i \in \mathbb{Z} \setminus \{0\}$, fixed integer schedule cutoffs $h_i n$ with $h_i \in \mathbb{Z}_{\ge 1}$, and identically vanishing $\beta$-groups deleted as below, where $\beta_i := (-x_i)^{h_i}$ and $x_i := j_i/d_i$). Then the actual precision satisfies the synchronized all-$n$ asymptotic
   $$
   P_n := -\log_2 |\ln 2 - S_n| = \kappa n + O(\log n), \qquad \kappa := \min_i h_i \log_2(d_i / |j_i|),
   $$
   and by the good-prime band law (`GF-250`, **External input:** PNT), the good-prime log mass satisfies $\ln q_{\mathrm{good}}(n) = \alpha n + o(n)$ with $\alpha > 0$; put $\rho_{\mathrm{good}} := \alpha / \kappa > 0$. Writing $S_n = A_n / Q_n$ in reduced form ($Q_n = 2^{a_n} q_n$):
   - If all nodes are dyadic ($d_i = 2^{k_i}$), then unconditionally (**External input:** PNT),
     $$
     \limsup_{n \to \infty} \frac{\log_2 Q_n}{P_n} = \limsup_{n \to \infty} \frac{a_n + \log_2 q_n}{P_n} = \frac{\max_i k_i h_i}{\kappa} + \frac{\rho_{\mathrm{good}}}{\ln 2} \ge 1 + \frac{\rho_{\mathrm{good}}}{\ln 2} > 1.
     $$
   - For general multi-prime node denominators $d_i$, under the `GF-250` §G4 endpoint condition $C_\ell \ne 0$ at each node prime $\ell \mid \prod d_i$, the simultaneous local slopes $K_\ell = \max_i h_i v_\ell(d_i)$ satisfy $\sum_\ell K_\ell \log_2 \ell \ge h_{i^*} \log_2 d_{i^*} \ge \kappa$ (at a precision-limiting node $i^*$), so again
     $$
     \limsup_{n \to \infty} \frac{\log_2 Q_n}{P_n} \ge 1 + \frac{\rho_{\mathrm{good}}}{\ln 2} > 1.
     $$

*Proof.* Part (1) is immediate: $D A$ is odd while $2^{a - u} q$ is even for $u < a$, so $\|D 2^u S\| \ge 1/(2^{a-u} q) = 2^u/(2^a q)$, and subtracting $D 2^u |x - S| \le D 2^{u - P} < 2^u/(2^{a+1} q)$ yields the lower bound (using 1-Lipschitzness of $\|\cdot\|$).

For part (2), we first prove the synchronized precision asymptotic $P_n = \kappa n + O(\log n)$ on **both** parities of $n$ (note that `GF-250` §G5 alone gives only a $\liminf$ of actual precision per step, so dividing a depth $\limsup$ by that $\liminf$ would not suffice). Set $\beta_i := (-x_i)^{h_i} \in (-1, 1) \setminus \{0\}$ and $H := \operatorname{lcm}(h_1, \dots, h_s)$. Integrating the exact Taylor remainder $\ln(1 + x_i) - \sum_{r=1}^{h_i n} (-1)^{r-1} x_i^r/r = (-x_i)^{h_i n} \int_0^1 \frac{x_i t^{h_i n}}{1 + x_i t}\,dt$, substituting $t = z^{H/h_i}$, and grouping by $\beta$ writes
$$
\ln 2 - S_n = \sum_\beta \beta^n \int_0^1 z^{H n} G_\beta(z)\,dz, \qquad
G_\beta(z) := \sum_{\beta_i = \beta} \frac{a_i (H / h_i) x_i z^{H / h_i - 1}}{1 + x_i z^{H / h_i}}.
$$
Each $G_\beta$ is a proper rational function whose poles satisfy $(-x_i) z^{H / h_i} = 1$, hence $z^H = 1/\beta$, strictly outside the closed unit disk (since $|\beta| < 1$). If $G_\beta \equiv 0$, the group has zero tail at every $n \ge 0$ (including $n = 0$), hence zero partial sums and identically vanishing increments. Conversely, if a group's collected increments vanish identically, telescoping from $S_0^{(\beta)} = 0$ gives zero prefix and zero infinite contribution, hence $\int_0^1 z^{H n} G_\beta(z)\,dz = 0$ for all $n \ge 0$. Any nonzero $G_\beta$ is analytic at $z = 1$ with a finite order of vanishing $m \ge 0$, so writing $G_\beta(z) = c(1 - z)^m + O((1 - z)^{m+1})$ ($c \ne 0$) and evaluating the beta integral $\int_0^1 z^{H n}(1 - z)^m\,dz = \frac{m!}{(H n + 1)\cdots(H n + m + 1)}$ gives $\int_0^1 z^{H n} G_\beta(z)\,dz = \frac{c \cdot m!}{(H n)^{m+1}} + O(n^{-(m+2)}) \ne 0$ for all large $n$. Thus deleting identically vanishing collected-increment groups is equivalent to deleting groups with $G_\beta \equiv 0$.

After deletion, put $R := \max |\beta| \in (0, 1)$ among surviving groups (at least one survives since $\ln 2 \ne 0$). Neither $G_R + G_{-R}$ nor $G_R - G_{-R}$ can vanish identically: the pole sets $\{z : z^H = 1/R\}$ and $\{z : z^H = -1/R\}$ are disjoint, so $G_R = \mp G_{-R}$ would force $G_R$ to be a proper rational function with no poles, hence identically zero, contradicting the definition of $R$. Applying the same beta-integral asymptotic to $G_R + G_{-R}$ (even $n$) and $G_R - G_{-R}$ (odd $n$) — while all remaining groups with $|\beta| < R$ decay exponentially faster — establishes $|\ln 2 - S_n| = R^n \cdot \Theta(n^{-(m_\pm + 1)})$ on both parities, i.e. $P_n = -\log_2 |\ln 2 - S_n| = \kappa n + O(\log n)$ for **all** sufficiently large $n$, with $\kappa = -\log_2 R = \min_i h_i \log_2(d_i / |j_i|)$.

Finally, by the good-prime band law (`GF-250`; Phase 40 `w1-joint-log-rays-astra.md`), the rational band function $R(t)$ tends to $\ln 2 > 0$ as $t \downarrow 0$, so PNT (**External input**) gives $\ln q_{\mathrm{good}}(n) = \alpha n + o(n)$ with $\alpha > 0$, hence $\log_2 q_{\mathrm{good}}(n) / P_n \to \rho_{\mathrm{good}} / \ln 2$ with $\rho_{\mathrm{good}} = \alpha / \kappa > 0$. In the dyadic case, excluded off-radix primes dividing the fixed coefficients $a_i$ contribute at most $O(\log n)$ to $\log_2 q_n$, while the local-depth formula (`GF-250` §G5) gives $\limsup_{n\to\infty} a_n / n = \max_i k_i h_i$; dividing by $P_n / n \to \kappa$ yields the stated dyadic equality since $\max_i k_i h_i \ge \min_i k_i h_i \ge \kappa$. In the multi-prime case, `GF-250` §G4 realizes all node-prime depths $v_\ell(Q_{n_j}) = K_\ell n_j + O(\log n_j)$ simultaneously on one subsequence $n_j$, where $\sum_\ell K_\ell \log_2 \ell \ge \sum_\ell h_{i^*} v_\ell(d_{i^*}) \log_2 \ell = h_{i^*} \log_2 d_{i^*} \ge \kappa$; dividing by $P_{n_j} = \kappa n_j + O(\log n_j)$ and adding the full-limit good-prime mass $\rho_{\mathrm{good}} / \ln 2$ gives the multi-prime inequality. $\square$

*Dichotomy & scope.* Theorem B2.4(2) proves a **$\limsup$ exceeding $1$**, which rules out an **all-large-index** irrationality-grade bound $\log_2 Q_n < (1 - \delta) P_n$ for each fixed family; this limsup alone leaves exceptional subsequences and pairs chosen on unrelated indices undecided. Likewise, in the dyadic case $\limsup a_n / P_n = (\max_i k_i h_i)/\kappa \ge 1$ is a **depth limsup** and does **not** imply $a_n \ge P_n$ for every $n$ (indeed, the Taylor($N = 120$) and `CC-01`($N = 120$) rows in §3 have $a = 123 < P = 126$). Meanwhile, odd-denominator nodes such as $\operatorname{atanh}(1/3)$ eliminate binary pre-clearing ($a_M = 0$, $W_{\mathrm{post}} = P_M$) while still obeying $\limsup_{M \to \infty} \log_2 Q_M / P_M = 1 + 1/\ln 3 > 1$.

**Finite certificate (B2).** [`scripts/phase42_intrinsic_transfer_gemini.py`](../../scripts/phase42_intrinsic_transfer_gemini.py) verifies $a_n = 192 n + v_2(n) + 1$, the adelic split, zero-carry identity, and all-$a_n$ bit equality of $S_n$ and $Q_{0,n}/2^{a_n}$ for $n = 1, \dots, 6$; per-term additivity of $\pi_2(S_n)$ for $n = 1, 2$; $N(24 n) \equiv 12 \pmod{32}$ for $1 \le n \le 200$ and the full-interval unique-maximum check on $[1, 24 n)$ for $1 \le n \le 300$; the exact all-$n$ fast-tail and deep-band rational inequalities and the two giant-index modular stress tests ($n = (2^{65}+1)/3 \implies a_n = E + 1$; $n = (5 \cdot 2^{64} + 1)/3 \implies a_n = E - 1$); **8** exact adelic masking witnesses ($w \in \{0^P, 1^P, (01)\dots, \ln 2|_{[1..P]}\}$ at $n = 1, 2$); exact 60-bit real-vs-2-adic reversal duality at $q_1 = 1155$; $n = 1$ deep-band cancellation ($|T_{\mathrm{deep}}| < 2^{-80}$ with $\pi_2, \pi_{\mathrm{odd}} \in (1/10, 9/10)$); and positive parity exclusion across test parameters.

---

## 3. Track B3 · Simultaneous Multi-Representation Constraints on the Same Target Orbit

### Theorem B3.1 (Sufficient Scale-Compatibility Law & Single-Scale Joint-Interval Barrier — Paper proof)

Let $(S_n^{(1)}), \dots, (S_m^{(r)})$ approximate the same target $x$ with certified enclosures $x \in [S_i - \varepsilon_i, S_i + \varepsilon_i]$ ($\varepsilon_i = b^{-P_i}$).

1. **Sufficient scale-compatibility criterion:** Whenever $M + L \le \min(K_0(S^{(1)}; h), K_0(S^{(2)}; h))$, the triangle inequality applied to Theorem B1.1(1) yields simultaneous Weyl fidelity of $S^{(1)}$ and $S^{(2)}$ on $[M, M + L)$:
   $$
   \left| \frac{1}{L} \sum_{j=M}^{M+L-1} e(h b^j S^{(1)}) - \frac{1}{L} \sum_{j=M}^{M+L-1} e(h b^j S^{(2)}) \right| < \frac{4}{(b - 1) L}.
   $$
   *(Sufficiency only: this condition is not necessary for phase fidelity. For example, in base $b = 2$, taking $x = 1/3$, $S^{(1)} = x + 1/2$, and $S^{(2)} = x + 1$ gives exact orbit agreement $\{2^j S^{(i)}\} = \{2^j x\}$ for every $j \ge 1$, even though $K_0(S^{(1)}; 1) = K_0(S^{(2)}; 1) = 0$.)*
   In particular, at any index where a representation has positive unshifted radix overhang $a_n^{(1)} > P_n^{(1)}$ — for example, Phase 41's 12-node identity across the exact finite range $1 \le n \le 6{,}148{,}914{,}691{,}236{,}517{,}205$ and the exact-density $> 1 - 2^{-64}$ set of Theorem B2.3, or any specific checked index with $a > P$ — the overlap $[0, P_n^{(1)}] \cap [a_n^{(1)}, \infty)$ is **empty**, so the B1 transfer guarantee covers no post-clearing shift of $S_n^{(1)}$ (and actual decoupling of the 12-node orbit at $j = 193$ for $n = 1$ is verified directly below).
2. **Single-scale joint-interval barrier:** At any single precision scale, the joint certified locus $I := \bigcap_{i=1}^r [S_i - \varepsilon_i, S_i + \varepsilon_i]$ is a closed interval of width $W \le 2 \min_i \varepsilon_i$ (which may degenerate to a singleton $W = 0$, e.g. centers $0$ and $1$ with both radii $1/2$). Whenever $W > 0$, applying Theorem B1.2 to the open interior $I^\circ$ shows that $I^\circ$ contains both base-$b$ normal numbers and nondisjunctive elements of $K_b$. Moreover, at every shift $j \ge 0$ satisfying the scaled-length condition $b^j W > 1$ (in particular $j \ge \max(0, \lceil -\log_b W \rceil + 1)$), the scaled open interval $b^j I^\circ$ has length $> 1$ and covers every residue in $[0, 1)$, so any prescribed one-sided base-$b$ digit tail starting after position $j$ is realized inside $I^\circ$.

### Theorem B3.2 (Cross-Representation Exact Interior-Visit & Transition Certifiers — Paper proof)

Fix $b \ge 2$, shift $j \ge 0$, and two rational approximants $S^{(1)}, S^{(2)}$ to $x$. *(Note: parts (1) and (2) require only the stated remainder inequalities at the given shift $j$; they do not require the separate sufficient Weyl horizon of Theorem B3.1.)*

1. **Same-sign pair ($S^{(1)} < S^{(2)} < x$ with $0 < R_j^{(2)} < R_j^{(1)} < 1$, where $R_j^{(i)} = b^j(x - S^{(i)})$):** Define the purely rational integer-part disagreement indicator $\chi_j := \lfloor b^j S^{(2)} \rfloor - \lfloor b^j S^{(1)} \rfloor \in \{0, 1\}$. Then
   $$
   \chi_j = 1 \iff \{b^j x\} \in \big[R_j^{(2)},\ R_j^{(1)}\big).
   $$
   In particular, in base $b = 2$, whenever known remainder enclosures certify $1/4 \le R_j^{(2)} < R_j^{(1)} \le 3/4$, every $\chi_j = 1$ unconditionally certifies a binary digit transition (`01` or `10`) of $x$ at shift $j$ without knowing the digits of $x$.
2. **Opposite-sign straddling pair ($S^{(1)} < x < S^{(2)}$ with $d_j := b^j(S^{(2)} - S^{(1)}) = R_j^- + R_j^+ < 1$, where $R_j^- = b^j(x - S^{(1)}) > 0$ and $R_j^+ = b^j(S^{(2)} - x) > 0$):** Define $\psi_j := \lfloor b^j S^{(2)} \rfloor - \lfloor b^j S^{(1)} \rfloor \in \{0, 1\}$. Then
   $$
   \psi_j = 0 \iff \{b^j x\} \in \big[R_j^-,\ 1 - R_j^+\big),
   $$
   which implies $\lfloor b^j x \rfloor = \lfloor b^j S^{(1)} \rfloor = \lfloor b^j S^{(2)} \rfloor$ and $\|b^j x\| \ge \min(R_j^-, R_j^+)$, whereas $\psi_j = 1 \iff \{b^j x\} \in [0, R_j^-) \cup [1 - R_j^+, 1)$.

*Proof.* Put $y := \{b^j x\} \in [0, 1)$. For any $R \in (0, 1)$, subtracting $R$ from $b^j x = \lfloor b^j x \rfloor + y$ lowers the floor by $[y < R]$, while adding $R$ raises the floor by $[y \ge 1 - R]$. For (1), $\lfloor b^j S^{(i)} \rfloor = \lfloor b^j x \rfloor - [y < R_j^{(i)}]$, so
$$
\chi_j = [y < R_j^{(1)}] - [y < R_j^{(2)}] = [R_j^{(2)} \le y < R_j^{(1)}],
$$
which includes equality at $R_j^{(2)}$ and excludes equality at $R_j^{(1)}$, giving the binary transition whenever $[R_j^{(2)}, R_j^{(1)}) \subseteq [1/4, 3/4)$. For (2), $\lfloor b^j S^{(1)} \rfloor = \lfloor b^j x \rfloor - [y < R_j^-]$ and $\lfloor b^j S^{(2)} \rfloor = \lfloor b^j x \rfloor + [y \ge 1 - R_j^+]$, so
$$
\psi_j = [y < R_j^-] + [y \ge 1 - R_j^+].
$$
Since $R_j^- + R_j^+ < 1$, the intervals $[0, R_j^-)$ and $[1 - R_j^+, 1)$ are disjoint, so $\psi_j \in \{0, 1\}$ and $\psi_j = 0 \iff R_j^- \le y < 1 - R_j^+$, giving $\lfloor b^j x \rfloor = \lfloor b^j S^{(1)} \rfloor = \lfloor b^j S^{(2)} \rfloor$ and $\|b^j x\| = \min(y, 1 - y) \ge \min(R_j^-, R_j^+)$. $\square$

### Theorem B3.3 (Two-Approximant Rational Exclusion & Full-Rate Dichotomy — Paper proof)

Let $S_1 = A_1/Q_1 \ne S_2 = A_2/Q_2$ be two distinct rational approximants to the same real $x$ with $|x - S_i| \le \varepsilon_i$ ($i = 1, 2$). Then for **every** rational $r = p/D \in \mathbb{Q}$ (with **no** divisibility hypothesis on $D$),
$$
|x - r| \ge \min_{i \in \{1, 2\}} \left( \frac{1}{\operatorname{lcm}(Q_i, D)} - \varepsilon_i \right) \ge \min_{i \in \{1, 2\}} \left( \frac{1}{Q_i D} - \varepsilon_i \right).
$$
The first (lcm) lower bound is strictly positive if and only if $\operatorname{lcm}(Q_i, D) \varepsilon_i < 1$ for both $i = 1, 2$, whereas the coarser last (product) lower bound is strictly positive if and only if both approximants satisfy the stronger product condition $Q_i D \varepsilon_i < 1$ ($i = 1, 2$). For a fixed known test rational $r$, one may also replace the minimum by $\max_{i : S_i \ne r}\big(1/\operatorname{lcm}(Q_i, D) - \varepsilon_i\big)$.

*Proof.* Since $S_1 \ne S_2$, we have $r \ne S_i$ for at least one $i \in \{1, 2\}$, for which $|S_i - r| \ge 1/\operatorname{lcm}(Q_i, D) \ge 1/(Q_i D)$, and the triangle inequality gives $|x - r| \ge |S_i - r| - \varepsilon_i$. To see that the lcm criterion is strictly weaker than the product criterion, take $x = 5/8$, $S_1 = 1/2$, $S_2 = 3/4$, $D = 4$, and $\varepsilon_1 = \varepsilon_2 = 1/6$: then $\operatorname{lcm}(Q_i, D) = 4$ gives lcm bound $1/4 - 1/6 = 1/12 > 0$, whereas the product bound is $\min(1/8, 1/16) - 1/6 = -5/48 < 0$. $\square$

**Compatible-scale comparison table ($\lfloor P_{\mathrm{real}} \rfloor \approx 121$–$127$ bits; Finite certificate + Theorems B2.4/B3.3/B5.1):**

| Representation | Target | $\lfloor P_{\mathrm{real}} \rfloor$ (bits) | 2-adic depth $a$ | Odd den bit length | Full den bit length | Post-clearing $W_{\mathrm{post}} = (\lfloor P_{\mathrm{real}} \rfloor - a)_+$ | Asymptotic $\limsup \frac{\log_2 Q}{P}$ | All-large-index irrationality-grade? |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Taylor ($N=120$) | $\ln 2$ | 126 | 123 | 164 | 287 | 3 | $1 + 1/\ln 2 \approx 2.4427$ | No |
| `CC-01` ($N=120$) | $\ln 2$ | 126 | 123 | 79 | 202 | 3 | $1 + 1/(2\ln 2) \approx 1.7213$ | No |
| 6-node (`GF-250`, $n=1$) | $\ln 2$ | 123 | 192 | 15 | 207 | 0 ($-69$) | $\approx 1.84$ | No |
| 12-node (`GF-250`, $n=1$) | $\ln 2$ | 121 | 193 | 11 | 204 | 0 ($-72$) | $1.6 + 1/(10\ln 2) \approx 1.7443$ | No |
| $\operatorname{atanh}(1/3)$ ($M=38$) | $\ln 2$ | 127 | **0** | 219 | 219 | **127** | $1 + 1/\ln 3 \approx 1.9102$ | No |
| Laplace–Legendre ($n=16$, §5) | `BC-24` | 121 | **4** | **92** | **96** | **117** ($> 92$!) | $\le \frac{\ln(2+\sqrt{3})+1}{2\ln(2+\sqrt{3})} \approx 0.8797$ | **Yes** |

*(Column note: bit lengths are $\lfloor \log_2 m \rfloor + 1$ for $m \ge 1$. For `BC-24`, $\frac{\ln(2+\sqrt{3})+1}{2\ln(2+\sqrt{3})} \approx 0.8797$ is an upper bound on $\limsup \frac{\log_2 Q_n}{P_n}$ per Theorem B5.1(3); for the five $\ln 2$ families, the limsup exceeds $1$ per Theorem B2.4(2), ruling out an all-large-index irrationality-grade bound.)*

*Cross-representation Fourier lock.* Given $n \ge 1$ and $h \ne 0$, set $N := K_0(S_n^{(12)}; h) = 120 n - O_h(1)$ and choose the binary $\operatorname{atanh}(1/3)$ cutoff $M = M(n)$ explicitly with certified binary precision $P_M^{(\mathrm{atanh})} \ge N + \lceil \log_2(\pi |h|) \rceil + 1$ (so $N \le \min(K_0(S_n^{(12)}; h), K_0(S_M^{(\mathrm{atanh})}; h))$). By Theorem B3.1(1) and Theorem B2.1(2), the twisted pre-clearing 12-node Weyl sum $\frac{1}{N} \sum_{j<N} e(h 2^j U_n^{(12)}/2^{a_n^{(12)}}) e(h 2^j V_n^{(12)}/q_n^{(12)})$ agrees to within $\frac{4}{N}$ with the post-clearing odd-denominator $\operatorname{atanh}(1/3)$ Weyl sum $\frac{1}{N} \sum_{j<N} e(h 2^j A_M^{(\mathrm{atanh})}/Q_M^{(\mathrm{atanh})})$. In base $2$, $\operatorname{atanh}(1/3)$ clears immediately ($a = 0$), though changing the observation radix can reintroduce clearing (for example, radix $3$ on this very approximant incurs 3-adic depth $\sim 2 M$). Moreover, Theorem B2.4(2) gives $\limsup_{M \to \infty} \log_2 Q_M / P_M = 1 + 1/\ln 3 > 1$, so neither fixed family admits an all-large-index irrationality-grade bound under Theorem B3.3.

**Finite certificate (B3).** [`scripts/phase42_intrinsic_transfer_gemini.py`](../../scripts/phase42_intrinsic_transfer_gemini.py) certifies all five $\ln 2$ rows of the table above (and `BC-24` at $n = 16$ in §5); verifies that at 12-node post-clearing $j = 193$, $\{2^{193} S_1^{(12)}\}$ has decoupled from $\{2^{193} \ln 2\}$ across the entire certified enclosure by $\operatorname{dist}(\mathrm{post}_{S_1^{(12)}} - \mathrm{post}_{\mathrm{lo}}, \mathbb{Z}) - 2^{193}(\mathrm{hi} - \mathrm{lo}) > 123/1000$; verifies the B3.3 lcm-vs-product separating witness ($x = 5/8, S_1 = 1/2, S_2 = 3/4, D = 4, \varepsilon_1 = \varepsilon_2 = 1/6$); certifies exact counts of **12** same-sign interior-visit hits and **2** calibrated transition hits on Taylor vs `CC-01` across $16 \le j \le 128$ across the full enclosure with validated $R_1 < 1$; and certifies **98** opposite-sign straddling interior visits across the full enclosure using $S_N^- < \ln 2 < S_N^- + \frac{1}{(N+1) 2^N}$.

---

## 4. Track B4 · Breaking the Logarithm-Ray Cutoff Gap

Retain the notation of Phase 41 (`GF-250` §H3–H4): fix $(b, p, c) = (2, 3, 1)$ (binary `CR-07`) or $(3, 5, 2)$ (native ternary), a consecutive block $(K, S]$ ($K \ge 0$, $S = K + L \ge 1$) such that the retained ray set $M := \{K < m \le S : p \nmid m\}$ (retaining only odd $m$ in the ternary case) is **nonempty** ($M \ne \varnothing$). Set
$$
F = \sum_{m \in M} \frac{c}{m} \sum_{i \ge 0} \frac{b^{-m p^i}}{p^i}, \qquad
D = \operatorname{lcm}_{m \in M} m, \qquad C = \frac{D}{b^{v_b(D)}}, \qquad T = \operatorname{ord}_C(b) \quad (T = 1 \text{ when } C = 1).
$$
For $w \in \{S, \dots, p S - 1\}$, put $e_m = \lfloor \log_p(w/m) \rfloor$, $U = \max_{m \in M} e_m$, $Z_w = \sum_{m \in M} c(D/m) \omega^m p^{U - e_m}$ (where $\omega \in \mathbb{Z}_p^\times$ is the Teichmüller lift of $b^{-1}$), $A = \max(0, \max_w(v_p(Z_w) - U))$, and $B = \max_w U$.

Phase 41 (`GF-250` §H3–H4) obtained uniform consecutive-block normality only for $S \le \gamma \log N$ with $\gamma < 1/16$ (and $D_N \le N^{\gamma - 1/16 + o(1)}$, requiring $N \ge 16 p^{1024}$ for $D_N < 1/100$ on $(12, 16]$). We diagnose and remove four separate losses simultaneously.

### Theorem B4.1 (Degree-1 Norm, Exact Kernel Vanishing, and 16× Cutoff Widening — Paper proof)

1. **Degree-1 integer norm (both bases, $M \ne \varnothing$):** In binary ($p = 3$), $\omega = -1 \in \mathbb{Z}$, so $Z_w \in \mathbb{Z} \setminus \{0\}$. In native ternary ($p = 5$), $\omega^2 = -1$ and every $m \in M$ is odd, so $\omega^m = (-1)^{(m-1)/2} \omega$ and $\widetilde{Z}_w := Z_w / \omega \in \mathbb{Z} \setminus \{0\}$ with $v_5(Z_w) = v_5(\widetilde{Z}_w)$. In both cases,
   $$
   1 \le |Z_w / \omega| \le c D p^U \sum_{m \in M} \frac{1}{m} \le c D (1 + \log S) p^U,
   $$
   cutting Phase 41's squared norm bound in half to
   $$
   p^A \le c D (1 + \log S), \qquad A \le \log_p D + \log_p\big(c(1 + \log S)\big).
   $$
2. **Exact complete-period kernel vanishing:** On any $X$ consecutive shifts of a rational $y \equiv a/C + r/p^e \pmod 1$ ($\gcd(b, C p) = 1$, $p \nmid r$, using $T = 1$ at $C = 1$) and any harmonic $h \ge 1$ with $f := e - v_p(h) \ge v_p(T) + 2$, set $P := p^f$. Then **every complete period of $b^T$ modulo $P$ sums identically to zero**, and unconditionally
   $$
   \left| \sum_{n=n_0}^{n_0 + X - 1} e(h b^n y) \right| \le T \sqrt{P} (1 + \log P) \qquad (\text{zero } X\text{-dependent term!}).
   $$
   Moreover, $v_p(T) = 0$ when $C = 1$, and for every $S \ge 2$, $v_p(T) \le \lfloor \log_p(S - 1) \rfloor$.
3. **Elementary Carmichael order bound:** Every prime $r > \sqrt{S}$ dividing $T = \operatorname{ord}_C(b)$ has $v_r(T) = 1$ and divides $q - 1$ for an odd prime $q \le S$, forcing $2 r + 1 \le q \le S$ and $r \le (S - 1)/2$. By PNT (**External input**),
   $$
   \log T \le \vartheta\!\left(\frac{S - 1}{2}\right) + O(\sqrt{S}) \le \left(\frac{1}{2} + o(1)\right) S.
   $$
4. **Explicit sharpened discrepancy bound and 16× cutoff widening:** Put $J = \lfloor \log_p(N/S) \rfloor$, choose any integer $u \ge 1$ with $k_0 := A + u + v_p(T) + 2 \le J$, and set $g_{\mathrm{left}} = v_b(D)$, $g_{\mathrm{right}} = J + 2$, $V = (p - 1) S (J - k_0 + 1)$, and $C_p = 5$ ($p = 3$) or $8$ ($p = 5$). Using Erdős–Turán (**External input:** Montgomery Thm 16.3),
   $$
   D_N(F; b) \le \frac{S p^{k_0} + (g_{\mathrm{left}} + g_{\mathrm{right}}) V}{N} + 8 b^{-g_{\mathrm{right}}} + \frac{1}{p^u + 1} + \frac{3(1 + 2 u) C_p S T p^{\lceil (J + B)/2 \rceil} (1 + 2(J + B))}{N}.
   $$
   Choosing $u = \lfloor (J - A - v_p(T) - 2)/2 \rfloor$ widens uniform consecutive-block normality from $S \le \gamma \log N$ ($\gamma < 1/16$) to **every $0 < \gamma < 1$** ($16\times$ wider, using PNT only — zero sieve!), with power-saving discrepancy
   $$
   D_N(F; b) \le N^{-\frac{1 - \gamma}{2} + o(1)} \qquad (\text{at fixed } S:\ N^{-1/2 + o(1)} \text{ vs Phase 41's } N^{-1/16 + o(1)}).
   $$

*Proof.* Part (1) follows because $\omega = -1$ at $p = 3$ and $\omega^2 = -1$ ($\omega \equiv 2 \pmod 5$) at $p = 5$, so for odd $m = 2 r + 1$, $\omega^m = (-1)^r \omega$ leaves a common unit factor $\omega$, and after dividing by $\omega$ every summand is an integer. By `GF-236`'s witness prime $q \ne p$ (and $q \ne 2$ in ternary, so $q \nmid c p$), the unique maximizing $v_q(m)$ yields a single summand that is a $q$-adic unit after multiplying by $D$, proving $Z_w/\omega \in \mathbb{Z} \setminus \{0\}$. If $v_p(Z_w) \le U$ the cell contributes $0$ to $A$; if $v_p(Z_w) > U$, then $p^{v_p(Z_w)} \le |Z_w/\omega| \le c D p^U \sum_{m \in M} 1/m$, giving $p^{v_p(Z_w) - U} \le c D (1 + \log S)$ and hence the bound on $p^A$.

For part (2), direct computation gives $\operatorname{ord}_9(2) = 6$ and $\operatorname{ord}_{25}(3) = 20$, so $b$ is a primitive root modulo $p^2$ and hence modulo every $P = p^f$ ($\langle b \rangle = (\mathbb{Z}/P\mathbb{Z})^\times$ has order $\varphi(P) = (p - 1) p^{f - 1}$). Split $n = n_0 + s + m T$ ($0 \le s < T$, $0 \le m < M_s$). On each class $s$, $e(h a b^{n_0 + s}/C)$ is constant (even if the true coprime denominator is a proper divisor of $C$), and the inner sum runs along $H := \langle b^T \rangle \le (\mathbb{Z}/P\mathbb{Z})^\times$ of order $t = \varphi(P)/g$ with $g = \gcd(T, \varphi(P))$. Since $f \ge v_p(T) + 2$, $v_p(t) = (f - 1) - v_p(T) \ge 1$, so $p \mid t$. Hence $H$ contains the unique order-$p$ kernel subgroup $K = \{1 + w p^{f-1} \bmod p^f : 0 \le w < p\}$. Partitioning $H$ into cosets $u K$ and summing $e(c_s u (1 + w p^{f-1})/p^f)$ over $0 \le w < p$ (with $p \nmid c_s u$) yields $\sum_{w=0}^{p-1} e(c_s u w / p) = 0$, so every complete period vanishes identically. For the remaining incomplete block of length $\rho_s < t$, Fourier inversion on $\mathbb{Z}/t\mathbb{Z}$ writes the sum as $\frac{1}{t} \sum_{j=1}^{t-1} \widehat{f}(j) \sum_{m=0}^{\rho_s - 1} e(-j m/t)$ (the trivial $j = 0$ coefficient vanishes by complete-period cancellation). Lifting each nontrivial character on $H$ to its $g$ extensions $\chi \bmod P$ whose Gauss sums at a unit additive frequency satisfy $|\tau(\chi)| \in \{0, \sqrt{P}\}$ ($f \ge 2$; `GF-250` §H3) yields $|\widehat{f}(j)| \le \sqrt{P}$. After Fourier normalization by $1/t$, each frequency $1 \le j \le t - 1$ contributes at most $\frac{1}{t |\sin(\pi j/t)|} \le \frac{1}{2 \min(j, t - j)}$; pairing $j$ with $t - j$ (and bounding the unpaired middle frequency $j = t/2$ when $t$ is even by $\frac{1}{t} < \frac{1}{t/2}$) gives $|\Sigma_s| \le \sqrt{P} \sum_{j=1}^{\lfloor t/2 \rfloor} \frac{1}{j} \le \sqrt{P}(1 + \log P)$. Summing over $0 \le s < T$ gives $T \sqrt{P}(1 + \log P)$ with a single factor $T$ and no $\log T$ term. Finally, $T = 1$ when $C = 1$; otherwise $p \nmid C$ and $T \mid \lambda(C) = \operatorname{lcm}_{q^a \parallel C} \lambda(q^a)$, where every $p$-power factor of $\lambda(C)$ comes from $q - 1$ with $q \le S$, giving $p^{v_p(T)} \le S - 1$ for $S \ge 2$.

For part (3), any prime $r \mid T$ with $r > \sqrt{S}$ cannot divide $q^{a-1}$ (which forces $r^2 \le q^a \le S$) or satisfy $r^2 \mid (q - 1)$ ($q - 1 < S < r^2$), so $v_r(T) = 1$ and $2 r \mid (q - 1)$ for an odd prime $q \le S$, whence $r \le (S - 1)/2$; primes $r \le \sqrt{S}$ contribute at most $\pi(\sqrt{S}) \log S = O(\sqrt{S})$ (and $O(\sqrt{S} \log S)$ by direct counting).

For part (4), discard the set $E$ of shifts $< S p^{k_0}$ together with the guards $g_{\mathrm{left}} + g_{\mathrm{right}}$ on each of the at most $V$ cell pieces in $[S p^{k_0}, N)$ (so $|E| \le S p^{k_0} + (g_{\mathrm{left}} + g_{\mathrm{right}}) V$). On the remaining guarded set $G = [0, N) \setminus E$, every cell $(k, w)$ has $k \ge k_0 \ge A + 3 > A$; replacing $b^{-m p^i}$ by $\omega^m$ incurs an integral $p$-adic error whose geometric sum in $p^{-i}$ yields exact $p$-depth $e = k + U - v_p(Z_w) \ge k - A$, so $f = e - v_p(h) \ge k_0 - A - u = v_p(T) + 2$ for every $1 \le h \le p^u$. The left guard $g_{\mathrm{left}} = v_b(D) \ge v_b(m)$ clears the radix denominator, and the right guard $g_{\mathrm{right}} = J + 2$ bounds the omitted tail by $\frac{c b}{b - 1} b^{-g_{\mathrm{right}}} \le 4 b^{-g_{\mathrm{right}}}$ (since each omitted exponent has at most one native representative). Charging discarded shifts by $|E|/N$, perturbing arcs by twice the circle error ($8 b^{-g_{\mathrm{right}}}$), and applying Montgomery's 1D Erdős–Turán inequality (**External input:** Montgomery, *Ten Lectures* / Ch. 16 Thm 16.3, with coefficients $1$ on $1/(H + 1)$ and $3$ on weighted harmonics, and half-open arcs via endpoint limits) at $H = p^u$ on $G$ gives
$$
D_N(F; b) \le \frac{|E|}{N} + 8 b^{-g_{\mathrm{right}}} + \frac{1}{p^u + 1} + \frac{3}{N} \sum_{h=1}^{p^u} \frac{1}{h} \sum_{k=k_0}^{J} (p - 1) S \cdot T p^{(k + B)/2} (1 + 2(J + B)).
$$
Using $\sum_{h=1}^{p^u} 1/h \le 1 + u \log p \le 1 + 2 u$ ($\log 5 < 2$) and the geometric sum $\sum_{k=k_0}^J (p - 1) p^{(k - J)/2} < \frac{(p - 1)\sqrt{p}}{\sqrt{p} - 1} = p + \sqrt{p} < C_p$ ($3 + \sqrt{3} < 5$, $5 + \sqrt{5} < 8$) yields the displayed bound. Since $p^{J + B} \le p N$, the completion term is $O(S T (1 + \log N)^2 / \sqrt{N})$. Substituting $p^A \le c D (1 + \log S) \le N^{\gamma + o(1)}$, $T \le N^{\gamma/2 + o(1)}$ (by PNT), $p^J \asymp N/S$, and $u = \lfloor (J - A - v_p(T) - 2)/2 \rfloor$ balances $S p^{k_0}/N + p^{-u} \ll N^{-(1 - \gamma)/2 + o(1)}$ against the completion term $O(S T (1 + \log N)^2/\sqrt{N}) \ll N^{-(1 - \gamma)/2 + o(1)}$, while the guards cost $N^{-1 + o(1)}$ and $b^{-g_{\mathrm{right}}} \asymp b^{-J} = N^{-\log_p b + o(1)}$ with $\log_p b > 1/2$ in both bases ($\log_3 2 > 0.63$, $\log_5 3 > 0.68$). $\square$

*All-$N$ certification of the $(12, 16]$ onsets.* For $(12, 16]$, the exact block tuples $(D, C, T, v_p(T), A, B)$ are $(1456, 91, 12, 1, 0, 1)$ (binary) and $(13, 13, 3, 0, 0, 1)$ (ternary). Because of the ceiling $\lceil (J + B)/2 \rceil$ in Theorem B4.1(4), stepping $J \to J + 1$ from an even $J + B$ can slightly raise the bound at fixed $u$: bounding $1/N \le 1/(16 p^J)$ with fixed $u = 7, 5$ gives bounds floored in units of $10^{-6}$ of $4784, 4910$ at $J = 33, 34$ (binary) and $3969, 4131$ at $J = 21, 22$ (ternary). Stepping $J \mapsto J + 2$, however, divides the guard polynomial by $p^2$ and the exponential completion factor by $p$, strictly decreasing every $J$-dependent term on each parity subsequence toward the constant truncation term $1/(p^u + 1)$. Checking both $J_0$ and $J_0 + 1$ together with these two-step monotonicity inequalities (verified in the B4 script) therefore certifies $D_N(F; b) < 1/100$ for **every** $N \ge 16 p^{J_0}$ ($J_0 = 33$ binary, $J_0 = 21$ ternary), with the sharper $< 48/10000$ and $< 40/10000$ figures holding at the exact onsets $N = 16 p^{J_0}$.

### Theorem B4.2 (Exact Zero-Valuation Theorem for Full Heads & Super-Logarithmic Cutoff Breakthrough — Paper proof)

Specialize to the full logarithm-ray heads $F_S$ ($K = 0$, $M = \{1 \le m \le S : p \nmid m\}$ in binary $p = 3$; odd $m$ in native ternary $p = 5$):

1. **Exact Zero-Valuation Lemma (elementary, zero external inputs):** For **every** integer $S \ge 1$ and **every** cell $w \in \{S, \dots, p S - 1\}$:
   - Binary ($b = 2, p = 3$): $Z_w \equiv -D$ or $+D \pmod 3$, hence $v_3(Z_w) = 0$;
   - Native ternary ($b = 3, p = 5$): $\widetilde{Z}_w \equiv 2 D$ or $3 D \pmod 5$, hence $v_5(Z_w) = 0$.
   Consequently,
   $$
   A(0, S) = 0 \qquad \text{identically for every } S \ge 1.
   $$
   *(Sharpness: $K = 0$ is necessary; already at $K = 1$, $(1, 4]$ in binary and $(1, 7]$ in ternary have $A = 1$.)*
2. **Sublinear Carmichael order upper bound (External input: uniform Selberg upper-bound sieve):** Writing $L_S = \operatorname{lcm}(1, \dots, S)$, we have $T(S) \mid \lambda(L_S)$ and the upper bound
   $$
   \log T(S) \le \log \lambda(L_S) \ll \frac{S \log\log S}{\log S} = o(S).
   $$
   *(This is an upper bound on $\log \lambda(L_S)$ — and on the log of the product of distinct qualifying primes — and does not prescribe its exact order.)*
3. **Super-logarithmic full-head uniformity:** Combining (1), (2), and Theorem B4.1(4) (choosing $p^u \asymp \sqrt{N}/S$), there exists a fixed constant $c_b > 0$ such that uniformly over all cutoffs
   $$
   1 \le S \le c_b \frac{\log N \cdot \log\log N}{\log\log\log N},
   $$
   the full head $F_S$ satisfies $D_N(F_S; b) \to 0$ as $N \to \infty$. In particular, for **every** fixed $\gamma > 0$, $D_N(F_{\lfloor \gamma \log N \rfloor}; b) \le N^{-1/2 + o(1)} \to 0$.

*Proof.* For (1), since $1 \in M$ is the minimum element, $U = \max_{m \in M} \lfloor \log_p(w/m) \rfloor = \lfloor \log_p w \rfloor$, so $r := \lfloor w / p^U \rfloor \in \{1, \dots, p - 1\}$. Modulo $p$, only indices $m \in M$ with $e_m = U$, i.e. $m \le \min(S, r)$, survive in $Z_w$:
- At $p = 3$: the $m = 2$ term appears if and only if $r \ge 2$ and $S \ge 2$. When $\min(S, r) = 1$, $Z_w \equiv -D \pmod 3$; when $\min(S, r) = 2$, $Z_w \equiv -D + D/2 = -D/2 \equiv D \pmod 3$. Since $3 \nmid D$, $v_3(Z_w) = 0$.
- At $p = 5$: $m$ is odd, so the $m = 3$ term appears if and only if $r \ge 3$ and $S \ge 3$. When $\min(S, r) \in \{1, 2\}$, $\widetilde{Z}_w \equiv 2 D \pmod 5$; when $\min(S, r) \in \{3, 4\}$, $\widetilde{Z}_w \equiv 2 D (1 - 1/3) = (4/3) D \equiv 3 D \pmod 5$. Since $5 \nmid D$, $v_5(\widetilde{Z}_w) = 0$.
Since $U \ge 0$, $v_p(Z_w) - U = -U \le 0$ for every $w$, giving $A(0, S) = 0$ for every $S \ge 1$.

For (2), because $C \mid L_S$, divisibility of Carmichael exponents gives $T(S) = \operatorname{ord}_C(b) \mid \lambda(C) \mid \lambda(L_S)$. Write $\lambda(L_S) = \operatorname{lcm}_{q^e \parallel L_S} \lambda(q^e)$. Any extra prime-power factor from $q^{e - 1}$ has $q \le \sqrt{S}$, and all higher prime powers $r^a \mid \lambda(L_S)$ ($a \ge 2$) also have $r \le \sqrt{S}$. Small primes $r \le \sqrt{S}$ each occur to local exponent at most $S$ and contribute $O(\sqrt{S} \log S)$ (or $O(\sqrt{S})$ via $\pi(\sqrt{S}) \ll \sqrt{S}/\log S$). Put $Y := \frac{\log S}{\log\log S}$. Primes $\sqrt{S} < r \le S/Y$ contribute at most $\vartheta(S/Y) \ll S/Y$. Any prime $r > S/Y$ dividing $\lambda(L_S)$ has $v_r(\lambda(L_S)) = 1$ and satisfies $q - 1 = 2 j r$ for a prime $q \le S$ and an integer $1 \le j \le Y/2$.

To bound the count uniformly in $j$, set $X := S/(2 j)$ and apply the Selberg upper-bound sieve (Halberstam–Richert form, as in Ford–Luca–Pomerance §5, **External input**) to $n(2 j n + 1)$ over $1 \le n \le X$ with sifting limit $z := X^{1/10}$. The congruence root count $\nu(\ell)$ modulo a prime $\ell$ is $1$ at $\ell = 2$ and at odd primes $\ell \mid j$, and $2$ at all other primes; for squarefree $d$, the remainder is at most $\nu(d) \le 2^{\omega(d)}$. The Selberg upper bound gives
$$
O\!\left(X \prod_{\ell \le z} \left(1 - \frac{\nu(\ell)}{\ell}\right)\right) + O\!\left(\sum_{d \le z^2} 6^{\omega(d)}\right)
= O\!\left(X \prod_{\ell \le z} \left(1 - \frac{\nu(\ell)}{\ell}\right)\right) + O(z^6),
$$
using $6^{\omega(d)} \le \frac{3}{2} d^2$ for squarefree $d$. Prime pairs lost at the sifting boundary ($r \le z$) contribute $O(z)$, and in the required band $r > S/Y$ there are none for large $S$ (since $z \le S^{1/10} < S/Y$). By Mertens' product theorem and the root counts $\nu(\ell)$, the product is $O(g(j)/(\log X)^2)$ uniformly in $j$, where $g(j) := \prod_{\ell \mid j,\, \ell > 2} (1 + 1/(\ell - 2))$. Expanding $g(j) = \sum_{d \mid j} a(d)$ on odd squarefree $d$ with $a(\ell) = 1/(\ell - 2)$, we have $\sum_{d \ge 1} a(d)/d = \prod_{\ell > 2}(1 + 1/(\ell(\ell - 2))) < \infty$, whence $\sum_{j \le Y} g(j)/j \ll 1 + \log Y$. Since $\log X \ge \log(S/Y) \asymp \log S$ and $z^6 = X^{3/5} = o(X/(\log X)^2)$ uniformly for $j \le Y/2$, summing over $1 \le j \le Y/2$ and multiplying by $\log r \le \log S$ bounds the large-prime contribution by $O(S \log Y / \log S)$. Combining with $\vartheta(S/Y) \ll S/Y$ at $Y = \log S/\log\log S$ yields $\log \lambda(L_S) \ll \frac{S \log\log S}{\log S}$.

For (3), insert $A = 0$, $p^{v_p(T)} \le S$, $p^J \asymp N/S$, $V = O(S \log N)$, and $p^u \asymp \sqrt{N}/S$ into Theorem B4.1(4). The initial discard plus harmonic truncation is $O(S/\sqrt{N})$; since $b^2 > p$ ($\log_p b > 1/2$), the guard and perturbation terms also fit within $O(S/\sqrt{N})$; and the completion term is $O(S T(S) (\log N)^2 / \sqrt{N})$. For sufficiently small fixed $c_b > 0$, part (2) gives $\log T(S) \le (1/2 - \delta)\log N$ uniformly over $1 \le S \le c_b \frac{\log N \log\log N}{\log\log\log N}$ for some fixed $\delta > 0$, proving $D_N(F_S; b) \to 0$. For fixed $\gamma > 0$ at $S = \lfloor \gamma \log N \rfloor$, part (2) gives $T(S) = N^{o(1)}$ and hence $D_N(F_S; b) \le N^{-1/2 + o(1)}$. $\square$

### Theorem B4.3 (Order Lower Bound and Divergence of the Global-Modulus Completion Term — Paper proof)

**External input:** Fouvry (*Invent. Math.* **79** (1985), 383–407; see also Fouvry's 1987 *Astérisque* survey §3, (3.3)): for any fixed threshold exponent strictly below $0.6687$ — in particular $\theta_0 = 0.668$ — there exists $c > 0$ such that $\#\{q \le S \text{ prime} : P^+(q - 1) > q^{0.668}\} \ge c S / \log S$ for all sufficiently large $S$. *(The Baker–Harman 1998 refinement to $0.677$ is dispensable here.)*

For $b \in \{2, 3\}$ and $T(S) = \operatorname{ord}_C(b)$ on the full head $F_S$, there exists $c_1 > 0$ such that
$$
\log T(S) \ge c_1 S^{0.66} \qquad \text{for all sufficiently large } S
$$
(compatible with Theorem B4.2(2) since $S^{0.66} = o(S \log\log S / \log S)$). Consequently, **for sufficiently large $C_0 > 0$**, the global-modulus completion upper-bound term $T(S)/\sqrt{N}$ in Theorem B4.1(4) diverges whenever $S \ge C_0 (\log N)^{1/0.66}$ ($1/0.66 = 50/33 \approx 1.5152$).

*Proof.* Discard the $O(S^{0.99})$ primes $q \le S^{0.99}$ (and $q \mid b p$), leaving at least $\frac{3 c}{4} \frac{S}{\log S}$ primes $q \in (S^{0.99}, S]$ with $r := P^+(q - 1) > q^{0.668} > S^{0.66}$ (since $0.99 \cdot 0.668 = 0.66132 > 0.66$). Every such retained prime $q \nmid b p$ belongs to the full head $M$ and divides $C$, so $\operatorname{ord}_q(b) \mid T(S)$. Write $q - 1 = k r$, so $1 \le k < S^{0.34}$ and $r^2 > q - 1$. If $r \nmid \operatorname{ord}_q(b)$, then $\operatorname{ord}_q(b) \mid k$, so $q \mid (b^k - 1)$. Each $b^k - 1 < b^k$ has at most $\frac{k \log b}{0.99 \log S}$ prime divisors $> S^{0.99}$, so summing over $1 \le k < S^{0.34}$ excludes at most $O(S^{0.68}/\log S) = o(S/\log S)$ primes $q$. Thus at least $\frac{c}{2} \frac{S}{\log S}$ primes $q \le S$ have a prime $r > S^{0.66}$ dividing $\operatorname{ord}_q(b) \mid T(S)$. Each fixed $r > S^{0.66}$ divides $q - 1$ for at most $\lfloor S / r \rfloor < S^{0.34}$ eligible primes $q \le S$, so at least $\frac{c}{2} \frac{S^{0.66}}{\log S}$ **distinct** primes $r > S^{0.66}$ divide $T(S)$, giving $\log T(S) \ge \frac{c}{2} \frac{S^{0.66}}{\log S} \cdot 0.66 \log S = 0.33 c \cdot S^{0.66}$. For $C_0 > (2 c_1)^{-1/0.66}$, $S \ge C_0 (\log N)^{1/0.66}$ yields $\log T(S) - \frac{1}{2} \log N \to +\infty$, forcing $T(S)/\sqrt{N} \to \infty$. $\square$

*Scope of the global-modulus estimate.* Theorems B4.2 and B4.3 bound the reach of this specific global-modulus completion upper bound inside $\big[c_b \frac{\log N \log\log N}{\log\log\log N},\ C_0 (\log N)^{1/0.66}\big]$. Theorem B4.3 proves divergence **only** of this upper-bound term using the global splitting modulus $C$: it gives no lower bound on the true Weyl sums and leaves open per-cell reduced moduli, estimates using the number or lengths of occupied residue classes, and joint cancellation across residue classes modulo $T(S)$. Similarly, while $S = N$ is a **sufficient** diagonal for full-window transfer to $\ln 2$, $S = N - o(N)$ already suffices for near-full-window transfer (by Theorem B1.1(3)), and for a strict discrepancy gap $D^+(\ln 2; b) < 1$ it can suffice to control a fixed positive fraction of the orbit.

**Finite certificate (B4).** [`scripts/phase42_intrinsic_transfer_gemini.py`](../../scripts/phase42_intrinsic_transfer_gemini.py) certifies directly that $Z_w/\omega$ is a **$p$-adic unit** ($v_p(Z_w) = 0$ with the exact Theorem B4.2(1) mod-$p$ residue, hence $A(0, S) = 0$) across all **4,920** cells for $1 \le S \le 40$ ($b = 2, 3$); certifies the sharp counterexamples $A(1, 4) = 1$ (binary) and $A(1, 7) = 1$ (ternary); verifies the degree-1 integer norm across all **106** Phase 41 blocks ($0 \le K < 12, 1 \le L \le 5$); verifies **24** exact order-$p$ kernel-subgroup membership checks; verifies $T(S) \mid \lambda(L_S)$ and $\lambda(L_S)^{10} < L_S^3$ for $S \in \{50, 100, 200\}$; and certifies the slashed $(12, 16]$ all-$N$ $D_N < 1/100$ onsets at **$J_0 = 33$** ($u = 7$, binary: $< 48/10000$ at $J = 33$ and $< 50/10000$ at $J = 34$, plus two-step monotonicity for all $N \ge 16 \cdot 3^{33}$) and **$J_0 = 21$** ($u = 5$, ternary: $< 40/10000$ at $J = 21$ and $< 42/10000$ at $J = 22$, plus two-step monotonicity for all $N \ge 16 \cdot 5^{21}$), against Phase 41's $J = 1024$.

---

## 5. Track B5 · Unconditional Intrinsic Digit Laws for `BC-24` and Sharpened Sufficient Next Theorems

### Theorem B5.1 (Self-Contained Laplace–Legendre Linear Forms & Unconditional Intrinsic Base-$b$ Digit Laws for `BC-24` — Paper proof)

Let $x := L(1, \chi_{-3}) = \frac{\pi}{3\sqrt{3}} = \frac{1}{2} \int_0^1 \frac{ds}{1 - s + s^2}$ (`BC-24`, which previously had zero intrinsic digit, run, transition, or complexity results recorded in the repository; note $\sum_{k \ge 0} (\frac{1}{3k+1} - \frac{1}{3k+2}) = \int_0^1 \frac{1 - s}{1 - s^3}\,ds = \int_0^1 \frac{ds}{1 + s + s^2} = \frac{\pi}{3\sqrt{3}}$ while $\int_0^1 \frac{ds}{1 - s + s^2} = \frac{2\pi}{3\sqrt{3}}$). For every integer $n \ge 0$, let $R_{2n}(s) := P_{2n}(2 s - 1) = \sum_{k=0}^{2n} (-1)^{2n-k} \binom{2n}{k} \binom{2n+k}{k} s^k \in \mathbb{Z}[s]$ be the shifted Legendre polynomial, and write Euclidean polynomial division by the monic symmetric quadratic $1 - s + s^2$:
$$
R_{2n}(s) = (1 - s + s^2) Q_n(s) + A_n, \qquad B_n := -\int_0^1 Q_n(s) \, ds, \qquad I_n := \int_0^1 \frac{R_{2n}(s)}{1 - s + s^2} \, ds = 2 A_n x - B_n.
$$
Then:

1. **Exact algebraic parity & post-clearing structure (zero external inputs):** For every $n \ge 0$, $R_{2n}(s) \equiv 1 \pmod 2$ in $\mathbb{F}_2[s]$, so **$Q_n(s) \in 2 \mathbb{Z}[s]$**, **$A_n \in \mathbb{Z}$ is odd**, $L_{2n-1} B_n / 2 \in \mathbb{Z}$ ($n \ge 1$), and the rational approximant $S_n := \frac{B_n}{2 A_n}$ has unshifted binary depth $a_n = v_2(\operatorname{den}(S_n)) \le \lfloor \log_2(2 n - 1) \rfloor = O(\log n)$.
2. **Exact self-contained Laplace integrals, strict monotonicity & nonvanishing determinants (zero external inputs):** For every $n \ge 0$,
   $$
   A_n = \frac{(-1)^n}{\pi} \int_0^{\pi} \big(\sqrt{3} + 2\cos\theta\big)^{2n} \, d\theta, \qquad
   I_n = \frac{(-1)^n 4}{\sqrt{3}} \int_0^{\infty} \frac{dt}{\big(\sqrt{3} + 2\cosh t\big)^{2n + 1}}.
   $$
   Consequently, $(-1)^n A_n > 0$, $(-1)^n I_n > 0$, $5^n \le |A_n| \le (2 + \sqrt{3})^{2n}$, $|A_{n+1}| \ge 5 |A_n|$, $0 < |I_n| \le 2 x (2 - \sqrt{3})^{2n}$, $|I_{n+1}| \le (2 - \sqrt{3})^2 |I_n|$, the sequence $S_n = B_n/(2 A_n)$ is **strictly increasing** to $x$, and $A_n B_{n+1} - A_{n+1} B_n \ne 0$ for every $n \ge 0$.
3. **Irrationality-grade binary post-clearing window & self-contained derivation of the Alladi–Robinson exponent (External input: PNT only):** Writing $R := 2 + \sqrt{3}$ and $S_n = \widetilde{A}_n / (2^{a_n} q_n)$ in reduced form ($q_n$ odd), two-sided Laplace estimates give $|A_n| = R^{2n} \exp(O(\log n))$ and $|I_n| = R^{-2n} \exp(O(\log n))$, proving the exact binary precision slope $P_n = -\log_2 |x - S_n| = \frac{4 \ln R}{\ln 2} n + O(\log n)$, while $q_n \le L_{2n-1} |A_n|$ gives the upper bound $\log_2 q_n \le \frac{2 \ln R + 2}{\ln 2} n + o(n)$ (with no exact asymptotic equality asserted for the reduced denominator $q_n$). Hence, in base $2$,
   $$
   W_{\mathrm{post}}(S_n) = (P_n - a_n)_+ > 1.136 \log_2 q_n \qquad \text{for all sufficiently large } n.
   $$
   Applying consecutive-form rational exclusion to $(S_n, S_{n+1})$ yields the Alladi–Robinson irrationality exponent
   $$
   \mu\big(L(1, \chi_{-3})\big) \le 1 + \frac{\ln(2 + \sqrt{3}) + 1}{\ln(2 + \sqrt{3}) - 1} = 8.309986\dots < 8.31,
   $$
   and hence $|x - P/Q| > Q^{-8.31}$ for all sufficiently large $Q$.
   *(Attribution & scope note: this is a self-contained derivation from PNT and classical analysis of the known Alladi–Robinson exponent, already attributed to them by Hata (*Acta Arith.* **63** (1993), 335–349), whose Theorem 1.2 sharpens the bound to $\mu(\pi/\sqrt{3}) \le 4.601579\dots < 4.602$, preserved under nonzero rational scaling $L(1, \chi_{-3}) = \frac{1}{3}(\pi/\sqrt{3})$. Part (4) records the resulting unconditional base-$b$ digit laws for the repository benchmark `BC-24`; historical priority for these digit inequalities is unestablished here.)*
4. **Unconditional intrinsic base-$b$ digit laws for repository benchmark `BC-24` (every integer radix $b \ge 2$):** Putting $c_* = 7.31$ and $\mu_* = 8.31$, for every integer radix $b \ge 2$ and all sufficiently large zero-based start positions $u \ge 0$ and lengths $L, N$:
   - **Growing-period block exclusion:** Every length-$L$ base-$b$ digit block of $L(1, \chi_{-3})$ starting at zero-based position $u$ with period $d \ge 1$ satisfies $L < 7.31\, u + 8.31\, d$.
   - **Constant-run cap:** Every constant digit run starting at zero-based position $u$ has length $< 7.31\, u + O_b(1)$.
   - **Digit-transition lower bound & finite discrepancy gap:** Among the first $N$ base-$b$ digits of $L(1, \chi_{-3})$, the number of digit transitions $T(N) := \#\{0 \le j \le N - 2 : d_{j+1} \ne d_{j+2}\}$ satisfies $T(N) \ge \frac{\ln N}{\ln 8.31} - O_b(1)$, and in particular both
     $$
     T(N) \ge 0.4722 \ln N - O_b(1) \qquad \text{and} \qquad T(N) \ge 0.3273 \log_2 N - O_b(1),
     $$
     forcing $1 - D_N(L(1, \chi_{-3}); b) \ge \min\!\big(b^{-2},\ \frac{T(N)}{2 N}\big) \ge \frac{0.236 \ln N - O_b(1)}{N}$ for all large $N$.
   - **Short-prefix subword complexity:** All length-$L$ base-$b$ words starting at zero-based shifts $u_0 \le u \le \lfloor L / 7.31 \rfloor - 1$ are pairwise distinct, supplying at least $\lfloor L / 7.31 \rfloor - u_0 > 0.1367\, L$ pairwise distinct length-$L$ words inside the first $L + \lfloor L / 7.31 \rfloor$ base-$b$ digits.
   *(If Hata 1993's Theorem 1.2 bound $\mu(\pi/\sqrt{3}) \le 4.602 < 4.603$ is accepted as an External input, the same argument with $4.603$ and $3.603$ sharpens these bounds immediately to $L < 3.603\, u + 4.603\, d$, $T(N) \ge 0.6549 \ln N - O_b(1)$, and $> 0.2775\, L$ distinct $L$-words in $L + \lfloor L / 3.603 \rfloor$ digits. None of these $O(\log N)$ transition bounds establishes $D^+ < 1$ or normality, so `BC-24`'s benchmark status remains **Open**.)*

*Proof.*
- *(1)* Since $R_{2n}(s) = R_{2n}(1 - s)$ and $1 - s + s^2$ is monic and symmetric under $s \leftrightarrow 1 - s$, the remainder $c_1 s + c_0 \in \mathbb{Z}[s]$ is also symmetric, forcing $c_1 = 0$ and $A_n = c_0 = R_{2n}(\zeta_6) = P_{2n}(i\sqrt{3}) \in \mathbb{Z}$ (where $\zeta_6 = (1 + i\sqrt{3})/2$). By Lucas's theorem modulo $2$, $\binom{2n}{k} \binom{2n+k}{k}$ is odd iff every 1-bit of $k$ lies in $2n$ and $k$ shares no 1-bit with $2n$, which holds solely at $k = 0$. Hence $R_{2n}(s) \equiv 1 \pmod 2$ in $\mathbb{F}_2[s]$; uniqueness of division by $1 + s + s^2$ in $\mathbb{F}_2[s]$ gives $Q_n(s) \equiv 0 \pmod 2$ and $A_n \equiv 1 \pmod 2$. Since $\deg Q_n = 2n - 2$ and $Q_n \in 2\mathbb{Z}[s]$, we have $L_{2n-1} B_n / 2 \in \mathbb{Z}$ for $n \ge 1$, so the factor $2$ in $Q_n$ cancels the factor $2$ in $2 A_n$, leaving $S_n = (L_{2n-1} B_n / 2)/(L_{2n-1} A_n)$ and $v_2(\operatorname{den}(S_n)) \le v_2(L_{2n-1}) = \lfloor \log_2(2n - 1) \rfloor$.
- *(2)* By Cauchy's integral formula applied to Rodrigues' formula $P_m(z) = \frac{1}{2^m m!} \frac{d^m}{dz^m}(z^2 - 1)^m$ on the circle $w = z + \sqrt{z^2 - 1}\, e^{i\theta}$ (where $\frac{w^2 - 1}{2(w - z)} = z + \sqrt{z^2 - 1}\cos\theta$ and $\frac{dw}{w-z} = i\,d\theta$), symmetry gives $P_m(z) = \frac{1}{\pi} \int_0^\pi (z + \sqrt{z^2 - 1}\cos\theta)^m \, d\theta$. Evaluating at $m = 2n$, $z = i\sqrt{3}$, $\sqrt{z^2 - 1} = 2 i$ gives $A_n = \frac{(-1)^n}{\pi} \int_0^\pi (\sqrt{3} + 2\cos\theta)^{2n} \, d\theta$. Writing $g(\theta) = (\sqrt{3} + 2\cos\theta)^2 \ge 0$ on the probability space $([0, \pi], d\theta/\pi)$, Lyapunov's inequality gives $|A_n|^{1/n} = \|g\|_{L^n} \le \|g\|_{L^{n+1}} = |A_{n+1}|^{1/(n+1)}$; since $|A_1| = \frac{1}{\pi}\int_0^\pi (3 + 4\cos^2\theta)\,d\theta = 5$, we obtain $5^n \le |A_n| \le (2 + \sqrt{3})^{2n}$ and $|A_{n+1}| \ge 5 |A_n|$ for all $n \ge 1$ (and $|A_1| = 5 = 5 |A_0|$).

  For $I_n$, substituting $u = 2 s - 1$ gives $I_n = 2 \int_{-1}^1 \frac{P_{2n}(u)}{3 + u^2}\,du$. For real $a > 1$, integrating by parts $m$ times via Rodrigues' formula gives $\frac{1}{2} \int_{-1}^1 \frac{P_m(u)}{a - u}\,du = \frac{1}{2} \int_{-1}^1 \big(\frac{1 - u^2}{2(a - u)}\big)^m \frac{du}{a - u}$ (all boundary terms vanish). Substituting $u = \frac{r e^t - q}{r e^t + q}$ ($r = \sqrt{a+1}$, $q = \sqrt{a-1}$, $t \in \mathbb{R}$, where $\frac{1 - u^2}{2(a - u)} = (a + \sqrt{a^2 - 1}\cosh t)^{-1}$ and $\frac{du}{a - u} = (a + \sqrt{a^2 - 1}\cosh t)^{-1}\,dt$) and restricting the even integral to $t \ge 0$ cancels the $1/2$ factor and yields
  $$
  \frac{1}{2} \int_{-1}^{1} \frac{P_m(u)}{a - u}\,du = \int_0^{\infty} \frac{dt}{(a + \sqrt{a^2 - 1}\cosh t)^{m+1}}.
  $$
  Continue both sides analytically to the half-strip $\Re w > 0,\ |\Im w| < \pi$ via $a = \cosh w$ (where $\cosh w$ avoids $[-1, 1]$). Writing $w = \xi + i\eta$ with $\xi > 0$, we have $\cosh w + \sinh w \cosh t = (\cosh \xi + \sinh \xi \cosh t)\cos\eta + i(\sinh \xi + \cosh \xi \cosh t)\sin\eta$; since $\cosh \xi > \sinh \xi > 0$ and $\cosh t \ge 1$, both coefficients of $\cos\eta$ and $\sin\eta$ exceed $\sinh\xi(1 + \cosh t)$, giving $|\cosh w + \sinh w \cosh t| \ge \sinh\xi(1 + \cosh t)$. This supplies an integrable dominating bound locally uniformly in $w$, so by the identity theorem the formula holds at $w = \ln(2 + \sqrt{3}) + i\pi/2$ ($a = i\sqrt{3}$, $\sqrt{a^2 - 1} = 2 i$). Since $\frac{2}{3 + u^2} = -\frac{2}{\sqrt{3}}\operatorname{Im}(\frac{1}{i\sqrt{3} - u})$ and $i^{-(2n+1)} = -i(-1)^n$, taking imaginary parts gives $I_n = (-1)^n \frac{4}{\sqrt{3}} \int_0^\infty \frac{dt}{(\sqrt{3} + 2\cosh t)^{2n+1}}$. Since $\sqrt{3} + 2\cosh t \ge 2 + \sqrt{3}$ pointwise and $I_0 = 2 x$, we get $|I_n| \le 2 x (2 - \sqrt{3})^{2n}$ and $|I_{n+1}| \le (2 - \sqrt{3})^2 |I_n|$. Since $A_n$ and $I_n$ both have sign $(-1)^n$, $0 < \frac{I_{n+1}}{2 A_{n+1}} \le \frac{(2-\sqrt{3})^2}{5} \frac{I_n}{2 A_n} < \frac{I_n}{2 A_n}$, proving strict monotonicity $S_n < S_{n+1} < x$ and $A_n B_{n+1} - A_{n+1} B_n \ne 0$ for all $n \ge 0$.
- *(3)* Put $R := 2 + \sqrt{3}$. For the two-sided Laplace estimates at $n \ge 1$: on $0 \le \theta \le n^{-1/2}$, $\sqrt{3} + 2\cos\theta \ge R - \theta^2 \ge R - 1/n$, so the nonnegative integrand yields $|A_n| \ge \frac{1}{\pi \sqrt{n}}(R - 1/n)^{2n} \gg n^{-1/2} R^{2n}$; combined with $|A_n| \le R^{2n}$ this gives $|A_n| = R^{2n} \exp(O(\log n))$. Similarly, on $0 \le t \le n^{-1/2}$, $\cosh t \le 1 + t^2$, so $\sqrt{3} + 2\cosh t \le R + 2/n$ and $|I_n| \ge \frac{4}{\sqrt{3}\sqrt{n}}(R + 2/n)^{-(2n+1)} \gg n^{-1/2} R^{-2n}$; combined with $|I_n| \le 2 x R^{-2n}$ this gives $|I_n| = R^{-2n} \exp(O(\log n))$. Hence $|x - S_n| = \frac{|I_n|}{2 |A_n|} = R^{-4n} \exp(O(\log n))$, proving $P_n = \frac{4 \ln R}{\ln 2} n + O(\log n)$. By PNT (**External input**), $\ln L_{2n-1} = (2 + o(1)) n$. Since $q_n \le L_{2n-1}|A_n| \le 2 L_{2n-1} |A_n|$, we have $\log_2 q_n \le \frac{2 \ln R + 2}{\ln 2} n + o(n)$; together with $a_n = O(\log n)$ and $\frac{4 \ln R}{2 \ln R + 2} = 1.13672\dots > 1.136$, this yields $W_{\mathrm{post}}(S_n) = P_n - a_n > 1.136 \log_2 q_n$ for all sufficiently large $n$ in base $2$ (valid even if $q_n = 1$).

  For the irrationality exponent, put $p_n = L_{2n-1} B_n \in \mathbb{Z}$, $q_n^{\mathrm{form}} = 2 L_{2n-1} A_n \in \mathbb{Z}$, $r_n = L_{2n-1} I_n = q_n^{\mathrm{form}} x - p_n$, $\alpha := 2 \ln R - 2 > 0.6339$, and $\gamma := 2 \ln R + 2$. By PNT and the Laplace bounds, $|q_m^{\mathrm{form}}| \le \exp((\gamma + o(1)) m)$ and $|r_m| \le \exp(-(\alpha - o(1)) m)$. Fix any small slack $\eta \in (0, \alpha)$; for all sufficiently large $Q$, setting $n := \lceil \ln(2 Q) / (\alpha - \eta) \rceil$ gives $\max(|r_n|, |r_{n+1}|) < \frac{1}{2 Q}$ (using $|r_m| \le \exp(-(\alpha - \eta/2) m)$ for large $m$). Since $p_n q_{n+1}^{\mathrm{form}} - p_{n+1} q_n^{\mathrm{form}} \ne 0$, at least one $m \in \{n, n+1\}$ has $|q_m^{\mathrm{form}} P - p_m Q| \ge 1$, whence $Q |r_m| < 1/2$ forces
  $$
  |Q x - P| \ge \frac{1 - Q |r_m|}{|q_m^{\mathrm{form}}|} > \frac{1}{2 |q_m^{\mathrm{form}}|} \ge \frac{1}{2} \exp\!\big(-(\gamma + o(1)) m\big).
  $$
  Letting $\eta \downarrow 0$ gives $\mu(x) \le 1 + \gamma/\alpha = 1 + \frac{\ln R + 1}{\ln R - 1} = 8.309986\dots < 8.31$; choosing a fixed slack $\eta$ small enough that $(\gamma + \eta)/(\alpha - \eta) < 7.31$ yields $|Q x - P| > Q^{-7.31}$ (i.e. $|x - P/Q| > Q^{-8.31}$) for all sufficiently large $Q$.
- *(4)* If a base-$b$ digit block of length $L$ starting at zero-based position $u \ge 0$ has period $d \ge 1$, repeating its $d$-digit period after the initial $u$ digits produces a rational $P/Q$ with denominator $Q = b^u(b^d - 1) < b^{u+d}$ and $|x - P/Q| \le b^{-(u + L)}$ (including when the repeated block is the noncanonical extremal digit $(b - 1)^\infty$). Applying $|x - P/Q| > Q^{-8.31} > b^{-8.31(u + d)}$ gives $u + L < 8.31(u + d)$, i.e. $L < 7.31\, u + 8.31\, d$. Setting $d = 1$ caps constant runs at $7.31\, u + O_b(1)$, so successive run endpoints satisfy $u_{k+1} < 8.31\, u_k + O_b(1)$ (also when the final run is incomplete), forcing at least $T(N) \ge \frac{\ln N}{\ln 8.31} - O_b(1)$ transitions ($d_{j+1} \ne d_{j+2}$ with $0 \le j \le N - 2$). Since $1/\ln(8.31) > 0.4722$ and $\ln 2 / \ln(8.31) > 0.3273$, both $T(N) \ge 0.4722 \ln N - O_b(1)$ and $T(N) \ge 0.3273 \log_2 N - O_b(1)$ hold. To pass to $D_N(x; b)$ in any radix $b \ge 2$, write $y_j = \{b^j x\} = (d_{j+1} + y_{j+1})/b$, so $y_{j+1} - y_j = \frac{(b - 1) y_{j+1} - d_{j+1}}{b}$. Always $|y_{j+1} - y_j| \le 1 - b^{-1}$; moreover, at every transition $d_{j+1} \ne d_{j+2}$, if $d_{j+2} \ge d_{j+1} + 1$ then $y_{j+1} \ge (d_{j+1} + 1)/b$ and $d_{j+1} \le b - 2$ give $y_{j+1} - y_j \ge (b - 1 - d_{j+1})/b^2 \ge b^{-2}$, while if $d_{j+2} \le d_{j+1} - 1$ then $y_{j+1} < d_{j+1} / b$ and $d_{j+1} \ge 1$ give $y_j - y_{j+1} > d_{j+1} / b^2 \ge b^{-2}$. Select $\lceil T(N)/2 \rceil$ disjoint transition edges $\{j, j+1\} \subset \{0, \dots, N-1\}$ with $b^{-2} \le |y_{j+1} - y_j| \le 1 - b^{-1}$. For any interval $I = [\alpha, \beta) \subseteq [0, 1)$: if $|I| < b^{-2}$, $I$ misses at least one point of every pair ($A_I \le N - \lceil T(N)/2 \rceil$); if $b^{-2} \le |I| \le 1 - b^{-2}$, then $|A_I/N - |I|| \le 1 - b^{-2}$; and if $|I| > 1 - b^{-2}$, then $[0, \alpha)$ and $[\beta, 1)$ each have length $< b^{-2}$ while $\beta - \alpha > 1 - b^{-2} > 1 - b^{-1} \ge |y_{j+1} - y_j|$, so $I$ captures at least one point of every pair ($A_I \ge \lceil T(N)/2 \rceil$). Hence $D_N(x; b) \le \max(1 - b^{-2},\ 1 - \lceil T(N)/2 \rceil / N)$, proving $1 - D_N(x; b) \ge \min(b^{-2},\ T(N)/(2N))$. Finally, if two length-$L$ words starting at $u_0 \le u_1 < u_2 \le \lfloor L/7.31 \rfloor - 1$ coincide, put $d = u_2 - u_1 < L$; their overlap forces a period-$d$ block of length $L + d$ starting at $u_1$, hence a rational with denominator $Q = b^{u_1}(b^d - 1) < b^{u_2}$ at distance $\le b^{-(u_1 + L + d)} = b^{-(u_2 + L)}$, contradicting $u_2 + L < 8.31\, u_2 \iff L < 7.31\, u_2$. Thus at least $\lfloor L/7.31 \rfloor - u_0 > 0.1367\, L$ shifts yield pairwise distinct length-$L$ words eventually. The Hata 1993 variants replace $8.31, 7.31$ by $4.603, 3.603$ with $1/\ln(4.603) > 0.6549$ and $1/3.603 > 0.2775$. $\square$

### Sharpened Sufficient Next Theorems (B5.2 — Open)

*(Each entry below states a **sufficient** condition on long prefixes for $D^+ < 1$ or normality; none has been shown to be necessary.)*

| Classical Target | What Phase 42 Track B Establishes | Sufficient Next Estimate for $D^+ < 1$ (or Normality) |
|---|---|---|
| **$\ln 2$ (`BC-09`) — Ray-head route** | $v_p(Z_w) = 0$ and $A(0, S) = 0$ identically; $D_N(F_S; b) \to 0$ up to $S \le c_b \frac{\log N \log\log N}{\log\log\log N}$; global-modulus $T(S)/\sqrt{N}$ upper bound diverges for $S \ge C_0(\log N)^{1/0.66}$ ($C_0$ large) | Bypass the global-modulus triangle inequality (e.g. saving $T(S)$ across residue classes mod $C$, or via per-cell/occupied-class bounds) to obtain $D_N(F_S; b) \le 1 - \eta$ on a fixed positive fraction (for $D^+ < 1$) or $D_N(F_S; b) \to 0$ at $S = N$ or $S = N - o(N)$ (for normality) |
| **$\ln 2$ (`BC-09`) — Multi-node / Pre-clearing route** | Adelic masking barrier ($a > P$); pure-series limsup floor $\limsup \log_2 Q_n / P_n > 1$ (ruling out all-large-index irrationality-grade bounds for fixed families); exact $\chi_j = 1$ / $\psi_j = 0$ certifiers | Positive lower density of $\chi_j = 1$ on a calibrated pair with $[R_j^{(2)}, R_j^{(1)}] \subseteq [1/4, 3/4)$ (or $\psi_j = 0$ on a straddling pair with $\min(R_j^-, R_j^+) \ge \delta$), or controlling coupled pre-clearing $(U_n, V_n)$ / post-clearing irrationality-grade Padé orbits (`GF-182` §2) |
| **`BC-24` ($L(1, \chi_{-3})$)** | Self-contained derivation of $\mu < 8.31$, binary $W_{\mathrm{post}}(S_n) > 1.136 \log_2 q_n$ eventually, unconditional base-$b$ run/periodic/transition/complexity laws | Short-orbit equidistribution or positive-density interior visits on the **binary** post-clearing odd orbit $\{2^j S_n\}$ across actual shifts $a_n \le j < a_n + W_{\mathrm{post}}$ (equivalently $\{2^j \{2^{a_n} S_n\}\}$ for $0 \le j < W_{\mathrm{post}}$, transferred via B1 guards; for general radix $b$, recompute clearing at primes dividing $b$). Because $\mu(L(1,\chi_{-3})) < 8.31$ forces $P_n \le 8.31(a_n + \log_2 q_n)$ eventually, combining with $a_n = O(\log n)$ and the precision slope gives $W_{\mathrm{post}}(S_n) = O(\log q_n)$ (analogous to `CC-50` for $\ln 2$), too short for a hypothesis $W_{\mathrm{post}} \ge q_n^\delta$ at fixed $\delta > 0$ |

---

## 6. Exact Zero-Float Replay

Run `python -B scripts/phase42_intrinsic_transfer_gemini.py` (do not pass `-O`). Its embedded AST zero-float auditor provides a source-level policy check for this script — enforcing zero `float`/`complex` literals, zero `/` or `**` operators, and zero `math`/`float`/`complex` imports or calls (only `ast`, `fractions.Fraction`, `pathlib.Path`, and 3-argument modular `pow`) and rejecting 11/11 negative controls — while the exact integer and `Fraction` calculations and their assertions carry the finite mathematical evidence across all B1–B5 certificates (B1 finite rational witnesses and exact discrepancy transfer; B2 `12-node` $n = 1..6$, full-interval unique-max scan on $[1, 24n)$ for $n = 1..300$, exact fast-tail and deep-band rational bounds, giant-index modular stress tests at $(2^{65}+1)/3$ and $(5\cdot 2^{64}+1)/3$, 8 adelic masking witnesses, 60-bit reversal duality, $n = 1$ deep-band cancellation, and parity exclusion; B3 5-representation compatible table at $P \ge 120$, full-enclosure $j = 193$ decoupling $> 123/1000$, lcm-vs-product witness, and exact full-enclosure counts `12, 2, 98`; B4 4,920-cell direct unit $v_p(Z_w) = 0$ scan, 106-block degree-1 norm check, 24 kernel-subgroup membership checks, and two-parity + monotonic $(12, 16]$ all-$N$ onsets at $J_0 = 33, 21$; and B5 `BC-24` Laplace–Legendre $n = 0..16$, B3.3 threshold replay on $(S_{15}, S_{16})$, exact rational $\mu_0 < 831/100$ and Hata derived constant checks, and `(5n, 2n)` Lucas content). [Verifier](../../scripts/phase42_intrinsic_transfer_gemini.py)
