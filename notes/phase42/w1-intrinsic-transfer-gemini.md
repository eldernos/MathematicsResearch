# Phase 42 Wave I · Transferring Improved Arithmetic Frontiers to Intrinsic Digit Laws

Campaign I, Track B (`W1-B-IntrinsicTransfer-Gemini`, HIGHEST PRIORITY).
Base commit: `eb33c1803a9f890a88fc9037f0f5de27de94f154` (`research/phase-42-arithmetic-optimization`).
**Cross-provider AI review is not independent human peer review.** Every infinite deduction below is a **Paper proof** (with every published analytic ingredient tagged **External input**); every finite computation in [`scripts/phase42_intrinsic_transfer_gemini.py`](../../scripts/phase42_intrinsic_transfer_gemini.py) is a **Finite certificate** proving only its stated finite assertions and never an asymptotic claim. No Lean 4 proof is claimed in this note, and no benchmark status field in `BC-01`–`BC-50` or `BF-01`–`BF-27` changes.

## §6 Wave I Structured Header

1. **Exact mathematical target.** Establish exact transfer laws and sharp structural obstructions governing how improved rational-approximation frontiers (such as Phase 41's 12-node $\ln 2$ identity at odd rate $1/10$ and shifted binary depth $3/5$, `GF-249`/`GF-250`) pass to intrinsic digit distributions of the target real number: (B1) sharp Weyl-sum and interval-discrepancy comparison bounds and the exact usable observation horizon; (B2) complete analysis of the pre-clearing orbit problem for $S_P = A_P/(2^{a_P} q_P)$ when $a_P > P$; (B3) exact scale-compatibility laws, cross-representation interior-visit/transition certifiers, and multi-representation rational-exclusion thresholds; (B4) widening Phase 41's uniform consecutive logarithm-ray cutoff $S \le \gamma \log N$ ($\gamma < 1/16$) and pinpointing the structural ceiling of residue-class Pólya–Vinogradov transfer; and (B5) proving unconditional intrinsic base-$b$ digit laws for a previously unresolved classical benchmark (`BC-24`, $L(1, \chi_{-3}) = \pi/(3\sqrt{3})$) while sharpening the weakest remaining missing theorems for $\ln 2$.
2. **Established inputs.** Rational-orbit coverage and rigidity (`AC-01`–`AC-04`, `AC-10`), transition–discrepancy equivalence (`CC-04`), Taylor/`CC-01` denominator rates and window–denominator barrier (`CC-01`–`CC-05`, `CC-50`), Rukhadze–Hata growing-denominator exclusions (`GF-72`, `GF-171`, `GF-182`), 6-node and 12-node dyadic $\ln 2$ prime-band identities and fixed-$S$ obstruction (`GF-235`, `GF-249`, `GF-250`, `BA-110`, `BA-122`), complete consecutive `CR-07`/native-ternary block normality and uniform discrepancy onset (`GF-236`, `GF-250` §H3–H4), and `BC-24`/`BC-25` prime-band reduction (`GF-251`). [Phase 41 log frontiers](../phase41/w1-log-frontiers-rays-astra.md) · [Phase 41 classical synthesis](../phase41/w1-stoneham-classical-sol.md) · [Phase 36 ln 2 analytic bounds](../phase36/w1-log2-analytic-sol.md)
3. **Current decisive obstruction.** Four distinct walls separate improved rational denominators from intrinsic digit bounds: (i) radix amplification terminates single-approximant phase fidelity sharply at $P_{\mathrm{real}} = -\log_b |x - S|$; (ii) every finite dyadic logarithm identity beating odd rate $1/2$ incurs unshifted 2-adic depth $a_n > P_n$ (`BA-110`, `BA-122`), placing the entire usable horizon strictly pre-clearing where the high $P_n$ bits of the 2-adic principal part $U_n/2^{a_n}$ act as a bijective mask decoupling odd-denominator arithmetic from real digits; (iii) every finite rational-node logarithm series obeys a universal full-denominator floor $\limsup \log_2 Q_n / P_n > 1$, preventing single- or multi-series rational-exclusion certificates; and (iv) in uniform logarithm-ray head transfer, splitting exponential sums modulo $T(S) = \operatorname{ord}_C(b)$ charges $T(S)/\sqrt{N}$ with $\log T(S) \gg S^{0.66}$, blocking cutoffs $S \ge C(\log N)^{1.52}$ far below the $S \sim N$ required for full $\ln 2$.
4. **Proposed method.** Optimize the split-horizon Weyl sum and interval-perturbation inequalities directly (B1); decompose $S = I + U/b^a + V/q$ adelically in $\mathbb{Q}/\mathbb{Z} \cong \bigoplus_p \mathbb{Q}_p/\mathbb{Z}_p$ to separate local 2-adic, real, and odd-orbit components (B2); derive exact scale-compatibility rules, same-sign/straddling floor-disagreement certifiers, and two-approximant exclusion criteria (B3); replace Phase 41's squared degree-2 norm and naive $T/\sqrt{P}$ completion term by a degree-1 integer norm, exact order-$p$ subgroup kernel vanishing, an exact $A(0, S) = 0$ valuation theorem for full heads, and Carmichael-order sieve/large-prime bounds (B4); and construct a self-contained symmetric shifted-Legendre Laplace-integral family for `BC-24` whose two-form irrationality measure transfers directly to base-$b$ run, periodic-block, transition, and short-prefix complexity bounds (B5).
5. **Independent alternative.** For B4, bypassing the $T(S)/\sqrt{N}$ wall requires direct joint exponential-sum cancellation modulo $C p^e$ across residue classes modulo $T(S)$, rather than applying the triangle inequality per residue class. For B2/B5 on $\ln 2$, bypassing pure-series pre-clearing overhang requires direct interior-visit or discrepancy bounds on irrationality-grade Padé/Rukhadze–Hata approximants (which already achieve $\log_2 Q_n < P_n$ and $W_{\mathrm{post}} > \log_2 q_n$) or proving a positive-density visit law on the offset-two Taylor recurrence (`GF-182` §2).
6. **Weakest sufficient new theorem.** (a) For full normality of $\ln 2$ via B4: a uniform cancellation bound saving a factor $T(S)$ across residue classes mod $C$ so that $D_S(F_S; b) \to 0$ at $S = N$ (and for strict $D^+(\ln 2; b) < 1$: merely $D_S(F_S; b) \le 1 - \eta$ at $S = N$, or positive lower proportion of visits $\{b^j F_S\} \in [1/4+\varepsilon, 3/4-\varepsilon]$ for $0 \le j < S$). (b) For $D^+(\ln 2; 2) < 1$ via B3.2: positive lower density of integer-part disagreements $\chi_j = 1$ for any calibrated same-sign compatible pair with $[R_j^{(2)}, R_j^{(1)}] \subseteq [1/4, 3/4)$, or positive lower density of $\psi_j = 0$ for an opposite-sign straddling pair with $\min(R_j^-, R_j^+) \ge \delta > 0$.
7. **Evidence classification.** Theorems B1.1–B1.2, B2.1–B2.4, B3.1–B3.3, B4.1–B4.3, and B5.1–B5.2 are **Paper proof**. Explicit **External input** dependencies are: Erdős–Turán inequality (Montgomery Thm 16.3) and Prime Number Theorem (B2.4, B4.1–B4.2, B5.1); uniform Selberg upper-bound sieve (B4.2 super-logarithmic range only; B4.1's $16\times$ widening to $\gamma < 1$ needs PNT only); and Fouvry (1984) on large prime factors of $q - 1$ (B4.3 lower bound on $\log T(S)$). Every numerical table, rational enclosure, adelic masking witness, reversal duality check, kernel-vanishing check, 4,920-cell $A(0, S) = 0$ scan, slashed $(12, 16]$ onset, and `BC-24` degree-$2n$ replay ($0 \le n \le 16$) is a zero-float **Finite certificate** in [`scripts/phase42_intrinsic_transfer_gemini.py`](../../scripts/phase42_intrinsic_transfer_gemini.py). `D^+ < 1`, simple normality, and full normality for $\ln 2$ and `BC-24` remain **Open**.

---

## Summary of Main Results

| Track | Result | Quantitative Headline | Label |
|---|---|---|---|
| **B1** | Sharp Split-Horizon Weyl & Discrepancy Transfer + Converse | $\Delta_{N,h}(x,S) \le \frac{2}{(b-1)N} b^{-(K_0 - N)}$ for $N \le K_0 = \lfloor P_{\mathrm{real}} - \log_b(\pi|h|)\rfloor$; $\|D_N(x)-D_N(S)\| \le \frac{N-K}{N} + 2 b^{-g}$; sharp converse at $K = \lceil P_{\mathrm{real}}\rceil + 1$ | **Paper proof** + **Finite certificate** |
| **B2** | Exact Adelic Pre-Clearing Decomposition & Masking Barrier | $\{b^j S\} = \{b^j U/b^a + b^j V/q\}$; whenever $a > P$, every $w \in \{0,\dots,b-1\}^P$ is realized at identical $(b^a q, V, U \bmod b^{a-P})$; 12-node exact depth $a_n = 192n + v_2(n) + 1$ for all $n < 6.14 \times 10^{18}$ and density $> 1 - 2^{-64}$; universal pure-series floor $\limsup \log_2 Q_n / P_n > 1$ | **Paper proof** + **Finite certificate** |
| **B3** | Multi-Representation Scale-Compatibility, Disagreement Certifier & Exclusion Dichotomy | Empty overlap $[0, P_n^{(12)}] \cap [a_n^{(12)}, \infty) = \emptyset$; exact equivalence $\chi_j = 1 \iff \{b^j x\} \in [R_j^{(2)}, R_j^{(1)})$ and dual straddling interior certifier $\psi_j = 0 \implies \|b^j x\| \ge \min(R_j^-, R_j^+)$; two-approximant exclusion fires iff $Q_i D \varepsilon_i < 1$ | **Paper proof** + **Finite certificate** |
| **B4** | **16× Widening & Super-Logarithmic Breakthrough** on Logarithm-Ray Cutoffs + Structural Wall | All consecutive blocks $(K,S]$: **$\gamma < 1/16 \to \gamma < 1$** ($D_N \le N^{-(1-\gamma)/2+o(1)}$, PNT only); $(12,16]$ onset slashed **$J = 1024 \to 33$** (bin) and **$21$** (ter); full heads $F_S$: **$A(0,S) = 0$ identically** + Selberg sieve pushes past $O(\log N)$ to **$S \le c_b \frac{\log N \log\log N}{\log\log\log N}$**; Fouvry wall proves $\log T(S) \gg S^{0.66}$, blocking $T(S)/\sqrt{N}$ past $(\log N)^{1.52}$ | **Paper proof** (+ **External input**: PNT; Selberg for super-log; Fouvry for wall) + **Finite certificate** |
| **B5** | **First Unconditional Intrinsic Base-$b$ Digit Laws for `BC-24` ($L(1, \chi_{-3})$)** | Self-contained 5-line Cauchy+Möbius Laplace–Legendre forms (all $A_n$ odd, $Q_n$ even, $W_{\mathrm{post}} \approx 1.137 \log_2 q_n > \log_2 q_n$): $\mu(L(1,\chi_{-3})) < 8.31$, period-$d$ block cap $L < 7.31u + 8.31d$, $\ge 0.4722 \ln N$ transitions, $> 0.1367 L$ distinct $L$-words in first $L + \lfloor L/7.31\rfloor$ base-$b$ digits | **Paper proof** (+ **External input**: PNT) + **Finite certificate** |

---

## 1. Track B1 · Actual Orbit Comparison and the Sharp Usable Observation Horizon

Fix an integer radix $b \ge 2$, a real target $x \in \mathbb{R}$, a rational approximant $S \in \mathbb{Q}$ with exact positive error $\varepsilon := |x - S| > 0$, real precision $P_{\mathrm{real}} := -\log_b \varepsilon$, and a nonzero integer harmonic $h \in \mathbb{Z} \setminus \{0\}$. Set $e(t) := \exp(2\pi i t)$ and write
$$
\Delta_{N, h}(x, S) := \left| \frac{1}{N} \sum_{j=0}^{N-1} e(h b^j x) - \frac{1}{N} \sum_{j=0}^{N-1} e(h b^j S) \right|.
$$

### Theorem B1.1 (Sharp Split-Horizon Weyl-Sum and Interval-Discrepancy Transfer — Paper proof)

Define the harmonic crossover horizon
$$
K_0(S; h) := \begin{cases} \lfloor P_{\mathrm{real}} - \log_b(\pi |h|) \rfloor & \text{if } \pi |h| \varepsilon \le 1, \\ 0 & \text{if } \pi |h| \varepsilon > 1. \end{cases}
$$
Then for every integer $N \ge 1$ and every shifted window $[M, M + L)$ ($M \ge 0, L \ge 1$):

1. **Sub-horizon Weyl bound ($N \le K_0(S; h)$):**
   $$
   \left| \sum_{j=0}^{N-1} e(h b^j x) - \sum_{j=0}^{N-1} e(h b^j S) \right|
   \le \frac{2\pi |h| \varepsilon (b^N - 1)}{b - 1}
   < \frac{2}{b - 1} b^{-(K_0(S; h) - N)},
   $$
   hence $\Delta_{N, h}(x, S) < \frac{2}{(b - 1) N} b^{-(K_0(S; h) - N)} \le \frac{2}{(b - 1) N}$. Similarly, on any sub-horizon window $[M, M + L)$ with $M + L \le K_0(S; h)$,
   $$
   \frac{1}{L} \left| \sum_{j=M}^{M+L-1} \big(e(h b^j x) - e(h b^j S)\big) \right|
   < \frac{2}{(b - 1) L} b^{-(K_0(S; h) - M - L)}.
   $$
2. **Optimal super-horizon Weyl bound ($N > K_0(S; h)$):**
   $$
   \Delta_{N, h}(x, S) \le 2\left(1 - \frac{K_0(S; h)}{N}\right) + \frac{2}{(b - 1) N}.
   $$
3. **Exact interval-discrepancy transfer:** For every integer right guard $g \ge 0$ and $K := \min\big(N,\ \max(0, \lfloor P_{\mathrm{real}} \rfloor - g)\big)$,
   $$
   \big| D_N(x; b) - D_N(S; b) \big| \le \frac{N - K}{N} + 2 b^{-g}.
   $$
   In particular, whenever $N \le \lfloor P_{\mathrm{real}} \rfloor$, choosing $g = \lceil \log_b N \rceil$ yields $|D_N(x; b) - D_N(S; b)| \le \frac{\log_b N + 3}{N}$.

*Proof.* For each $j \ge 0$, $|e(h b^j x) - e(h b^j S)| = 2 |\sin(\pi h b^j (x - S))| \le \min(2,\ 2\pi |h| \varepsilon b^j)$. The linear term $2\pi |h| \varepsilon b^j$ is strictly increasing in $j$ and crosses $2$ precisely between $K_0(S; h)$ and $K_0(S; h) + 1$ (since $\pi |h| \varepsilon b^{K_0} \le 1 < \pi |h| \varepsilon b^{K_0 + 1}$ whenever $\pi |h| \varepsilon \le 1$). Summing the geometric progression over $0 \le j < K$ gives
$$
\sum_{j=0}^{K-1} 2\pi |h| \varepsilon b^j = \frac{2\pi |h| \varepsilon (b^K - 1)}{b - 1}.
$$
For $N \le K_0$, $\pi |h| \varepsilon b^N = (\pi |h| \varepsilon b^{K_0}) b^{-(K_0 - N)} \le b^{-(K_0 - N)}$, giving part (1) (and the window bound by bounding $\sum_{j=M}^{M+L-1} b^j < b^{M+L}/(b-1)$). For $N > K_0$, splitting at $K = K_0$ charges at most $\frac{2}{b-1}$ on $[0, K_0)$ and at most $2(N - K_0)$ on $[K_0, N)$, giving part (2).

For part (3), write $A_I(z) := \#\{0 \le j < N : \{b^j z\} \in I\}$ for any half-open arc $I \subset \mathbb{T} = \mathbb{R}/\mathbb{Z}$ of length $|I|$. For every $0 \le j < K$, $b^j |x - S| \le b^{K - 1} b^{-P_{\mathrm{real}}} < b^{-g}$, so $\{b^j x\} \in I$ implies $\{b^j S\} \in I^{+b^{-g}}$ (the $b^{-g}$-thickening of $I$ on $\mathbb{T}$, of length $\le |I| + 2 b^{-g}$). Note that if $I^{+b^{-g}}$ wraps around $0$ on $\mathbb{T}$ and has length $< 1$, its complement in $[0, 1)$ is a single interval $J$, so $A_{I^{+b^{-g}}}(S) - |I^{+b^{-g}}| N = -(A_J(S) - |J| N) \le N D_N(S; b)$ (and if its length is $1$, the difference is $0$). Hence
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
Dividing by $N$ yields $D_N(x; b) \le D_N(S; b) + \frac{N - K}{N} + 2 b^{-g}$; swapping $x$ and $S$ proves part (3). $\square$

*Remark on raw digit equality vs circle distance.* A real error $|x - S| < b^{-P_{\mathrm{real}}}$ guarantees circle proximity $|b^j x - b^j S| < b^{-(P_{\mathrm{real}} - j)}$, **not** raw digit equality up to position $P_{\mathrm{real}}$, because carries propagate across runs of $(b-1)$s. Concretely, for Phase 41's 12-node identity at $n = 4$, our verifier certifies $P_{\mathrm{real}} = 483$ ($2^{-484} < \ln 2 - S_4 < 2^{-483}$), yet the 480th binary digit (0-indexed 479) already differs (`01111` in $S_4$ vs `10001` in $\ln 2$) via a 4-bit carry across a dyadic boundary. Theorem B1.1(3) avoids this failure entirely by perturbing arcs on $\mathbb{T}$ with guard $g$.

### Theorem B1.2 (Sharp Horizon Optimality / Converse — Paper proof)

Fix $b \ge 2$, any rational $S \in \mathbb{Q}$, any $\varepsilon > 0$, and put $K := \lceil -\log_b \varepsilon \rceil + 1$ (so $b^{-K} \le \varepsilon/b < \varepsilon$). For every $N > K$:

1. There exist irrationals $x_1, x_2 \in (S, S + \varepsilon)$ (having the same prescribed sign $x_i > S$) such that $x_1 \in K_b$ with post-horizon discrepancy $D_{[K, N)}(x_1; b) \ge 1 - b^{-N}$ and prefix discrepancy $D_N(x_1; b) \ge 1 - \frac{K}{N} - b^{-N}$, while $x_2$ is base-$b$ normal ($D_N(x_2; b) \to 0$).
2. For any nonzero harmonic $h$ with $(b + 1) \nmid h$ (in particular $h = 1$ in base $b = 2$), there exists $x_3 \in (S, S + \varepsilon)$ with $\{b^j x_3\}$ cycling through $\frac{1}{b+1}, \frac{b}{b+1}$ on $j \ge K$, so that on $b = 2, h = 1$ the post-horizon Weyl sums of $x_1$ and $x_3$ satisfy
   $$
   \left| \frac{1}{N} \sum_{j=K}^{N-1} e(2^j x_1) - \frac{1}{N} \sum_{j=K}^{N-1} e(2^j x_3) \right| \ge \frac{3}{2}\left(1 - \frac{K}{N}\right) - \frac{3}{N}.
   $$

*Proof.* Set $r_0 := \{b^K S\} \in [0, 1)$. For $x_1$, let $y_1 := 1 - r_0 \in (0, 1]$ if $r_0 > 0$ (and $y_1 := 0$ if $r_0 = 0$), and pick any irrational $\eta \in (0, b^{-2N - 2})$ (so $y_1 + \eta < b$): put $x_1 := S + b^{-K}(y_1 + \eta) \in (S, S + \varepsilon)$ (since $y_1 + \eta \le 1 + b^{-2N-2} < b$, so $b^{-K}(y_1 + \eta) < b^{-(K-1)} \le \varepsilon$). For every $K \le j < N$, $\{b^j x_1\} = b^{j - K} \eta \in (0, b^{-N-2})$, so the arc $[0, b^{-N})$ receives all $N - K$ post-horizon points, giving $D_{[K, N)}(x_1; b) \ge 1 - b^{-N}$ and $D_N(x_1; b) \ge \frac{N - K}{N} - b^{-N}$ (and choosing $\eta \in K_b \cap (0, b^{-2N-2})$, e.g. a Liouville tail, places $x_1 \in K_b$). For $x_2$, pick any base-$b$ normal number $\nu \in (0, 1)$ (e.g. Champernowne or Stoneham $\alpha(b, c)$) and set $x_2 := S + b^{-K} \nu \in (S, S + \varepsilon)$; by rational translation and scaling invariance of normality (`CC-10`), $x_2$ is base-$b$ normal. For $x_3$, pick $y_3 := \{\frac{1}{b+1} - r_0\}$ (replacing $0$ by $1$ if $r_0 = \frac{1}{b+1}$) and set $x_3 := S + b^{-K}(y_3 + \eta')$ with irrational $\eta' \in (0, b^{-2N-2})$; on $b = 2$, $\{2^j x_3\}$ stays within $2^{-N-2}$ of $1/3$ and $2/3$ where $\operatorname{Re} e(1/3) = \operatorname{Re} e(2/3) = -1/2$, against $\operatorname{Re} e(2^j x_1) \ge 1 - 2\pi 2^{-N-2}$, giving difference $\ge \frac{3}{2}(1 - K/N) - \pi 2^{-N} > \frac{3}{2}(1 - K/N) - \frac{3}{N}$. $\square$

**Finite certificate (B1).** On Phase 41's 12-node $S_1$ ($P_{\mathrm{real}} = 121$), [`scripts/phase42_intrinsic_transfer_gemini.py`](../../scripts/phase42_intrinsic_transfer_gemini.py) constructs explicit exact `Fraction` witnesses $x_1, x_2 \in (S_1, S_1 + 2^{-121}]$ matching $\ln 2$ on all 120 bits $[1..120]$ while attaining post-horizon ($[122, 182)$) binary digits `0^60` ($D_{[122,182)} > 999/1000$) and `(01)^30` ($D_{[122,182)} = 2/3$), and verifies $|D_{64}(x_{\mathrm{pert}}) - D_{64}(S_1)| \approx 263/10000 \le 9/32$.

---

## 2. Track B2 · The Pre-Clearing Orbit Problem

Write any reduced base-$b$ rational approximant ($b \ge 2$, specializing to $b = 2$) as
$$
S = \frac{A}{b^a q}, \qquad \gcd(b, q) = 1,\quad \gcd(A, b q) = 1,\quad a \ge 1.
$$
Suppose $S$ approximates $x$ to precision $P$ digits ($|x - S| \le b^{-P}$). The **post-clearing usable window** is $W_{\mathrm{post}}(S) := (P - a)_+$. For Phase 41's 12-node identity (`GF-249`/`GF-250`), $P_n = 120 n + \log_2 n + O(1)$ while the unshifted binary depth has slope $192 n = 1.6 P_n$, leaving $W_{\mathrm{post}} = 0$ and a pre-clearing overhang of $a_n - P_n \approx 72 n$ bits. We now resolve completely what pre-clearing numerator arithmetic CAN and CANNOT force.

### Theorem B2.1 (Exact Adelic Pre-Clearing Decomposition & Real-vs-$b$-Adic Reversal Duality — Paper proof)

Let $S = \frac{A}{b^a q}$ ($\gcd(b, q) = 1$, $\gcd(A, b q) = 1$, $a \ge 1$). Write Euclidean division $A = Q_0 q + R_0$ ($0 \le R_0 < q$), and the unique partial-fraction (adelic) decomposition in $\mathbb{Q}/\mathbb{Z} \cong \bigoplus_p \mathbb{Q}_p/\mathbb{Z}_p$:
$$
S = I + \frac{U}{b^a} + \frac{V}{q}, \qquad I \in \mathbb{Z},\quad U := (A q^{-1}) \bmod b^a \in [0, b^a),\quad V := (A b^{-a}) \bmod q \in [0, q).
$$
Then:
1. **Exact zero-carry pre-clearing identity:**
   $$
   Q_0 = b^a I + U + \left\lfloor \frac{b^a V}{q} \right\rfloor, \qquad R_0 = (b^a V) \bmod q.
   $$
   The first $a$ base-$b$ digits of $\{S\}$ coincide digit-for-digit with those of $(Q_0 \bmod b^a)/b^a$, which equals the mod-$b^a$ integer sum of $U$ and the first $a$ base-$b$ digits $\lfloor b^a V / q \rfloor$ of $V/q$, with **zero carry from positions $> a$**.
2. **Homomorphic pre-clearing orbit and Fourier product:** For every shift $j \ge 0$,
   $$
   \{b^j S\} = \left\{ \frac{b^j U}{b^a} + \frac{b^j V}{q} \right\}, \qquad
   e(h b^j S) = e\!\left(\frac{h b^j U}{b^a}\right) e\!\left(\frac{h b^j V}{q}\right).
   $$
   Here $\pi_b(S) := U/b^a \pmod 1$ is **strictly additive** across rational summands ($S = \sum_r t_r \implies \pi_b(S) \equiv \sum_r \pi_b(t_r) \pmod 1$), independently of $q$.
3. **Real-vs-$b$-adic reversal duality:** Expand $U = \sum_{r=0}^{a-1} u_r b^r$ ($u_r \in \{0, \dots, b - 1\}$).
   - When $b$ is prime, the $b$-adic Laurent expansion of $S \in \mathbb{Q}_b$ is $\sum_{r=0}^{a-1} u_r b^{r - a} + (I + V/q)$, so the **lowest** $a - P$ digits $u_0, \dots, u_{a - P - 1}$ determine the $b$-adic congruence $b^a S \bmod b^{a - P} \mathbb{Z}_b$, while the **highest** $P$ digits $u_{a-1}, \dots, u_{a - P}$ (in reversed order) supply the first $P$ real digits of $U/b^a$. Whenever $a > P$, these two digit sets are **completely disjoint**.
   - On the periodic odd component $V/q = M/(b^T - 1)$ ($T = \operatorname{ord}_q(b)$, $M = V(b^T - 1)/q \in [0, b^T)$), the real base-$b$ expansion of $V/q$ repeats the MSB-to-LSB digits of $M$, while the $b$-adic expansion of $-V/q = M/(1 - b^T) = \sum_{s \ge 0} M b^{s T} \in \mathbb{Z}_b$ repeats the **exact bit-reversal** (LSB-to-MSB) of $M$.

*Proof.* Multiplying $S = I + U/b^a + V/q$ by $b^a$ gives $Q_0 + R_0/q = b^a I + U + b^a V / q = (b^a I + U + \lfloor b^a V/q \rfloor) + \{b^a V/q\}$. Since $0 \le R_0/q < 1$ and $0 \le \{b^a V/q\} < 1$, equating integer and fractional parts gives (1). Since $0 \le R_0/(b^a q) < b^{-a}$, adding $R_0/(b^a q)$ to $Q_0/b^a$ never changes any of the first $a$ base-$b$ digits of $\{S\}$. Part (2) follows immediately from $\{S\} = \{U/b^a + V/q\}$ and the endomorphism $t \mapsto b t \pmod 1$ of $\mathbb{T}$; additivity of $\pi_b$ is the canonical projection $\mathbb{Q}/\mathbb{Z} \to \mathbb{Z}[1/b]/\mathbb{Z}$. For (3), $U/b^a = \sum_{m=1}^{a} u_{a-m} b^{-m}$ reverses the index order $r \mapsto a - m$, so $m \in \{1, \dots, P\}$ corresponds to $r \in \{a - P, \dots, a - 1\}$, disjoint from $\{0, \dots, a - P - 1\}$ whenever $a > P$. Finally, in $\mathbb{Z}_b$, $1 - b^T$ is invertible with $(1 - b^T)^{-1} = \sum_{s \ge 0} b^{sT}$, giving $-V/q = \sum_{s \ge 0} M b^{sT}$. $\square$

### Theorem B2.2 (Pre-Clearing Adelic Masking Barrier — Paper proof)

Let $a > P \ge 1$, $q \ge 1$ with $\gcd(b, q) = 1$, $V \in (\mathbb{Z}/q\mathbb{Z})^\times$, and $u_{\mathrm{low}} \in (\mathbb{Z}/b^{a-P}\mathbb{Z})^\times$. Then for **every** prescribed base-$b$ prefix word $w = (w_1, \dots, w_P) \in \{0, \dots, b - 1\}^P$, there exists a **unique** integer $U_{\mathrm{hi}} \in \{0, \dots, b^P - 1\}$ such that
$$
U := b^{a - P} U_{\mathrm{hi}} + u_{\mathrm{low}}, \qquad \widetilde{S} := \left\{ \frac{U}{b^a} + \frac{V}{q} \right\}
$$
defines a reduced rational $\widetilde{S} = \widetilde{A}/(b^a q)$ satisfying simultaneously:
1. **Identical reduced denominator:** $\gcd(\widetilde{A}, b q) = 1$, so $\operatorname{den}(\widetilde{S}) = b^a q$ (identical odd denominator $q$, identical prime-band cancellations, identical multiplicative order $\operatorname{ord}_q(b)$);
2. **Identical post-clearing orbit and all off-radix local parts:** $\{b^j \widetilde{S}\} = \{b^j S\}$ for every $j \ge a$, and $\pi_p(\widetilde{S}) = \pi_p(S)$ for every prime $p \nmid b$;
3. **Identical low $b$-adic congruences:** $b^a(\widetilde{S} - S) \in b^{a - P} \mathbb{Z}_{(b)}$ (all $a - P$ least significant $b$-adic digits of $b^a S$ are preserved);
4. **Arbitrary real pre-clearing digits:** the first $P$ base-$b$ digits of $\widetilde{S}$ equal $w_1 \dots w_P$ **identically**.

*Proof.* Set $\alpha := \{u_{\mathrm{low}}/b^a + V/q\} \in [0, 1)$, $K_\alpha := \lfloor b^P \alpha \rfloor \in \{0, \dots, b^P - 1\}$, $\theta := \{b^P \alpha\} \in [0, 1)$, and $W := \sum_{m=1}^P w_m b^{P - m} \in \{0, \dots, b^P - 1\}$. Define $U_{\mathrm{hi}} := (W - K_\alpha) \bmod b^P$. Then
$$
\frac{U}{b^a} + \frac{V}{q} = \frac{U_{\mathrm{hi}}}{b^P} + \frac{u_{\mathrm{low}}}{b^a} + \frac{V}{q} \equiv \frac{W - K_\alpha + K_\alpha + \theta}{b^P} = \frac{W + \theta}{b^P} \pmod 1.
$$
Since $0 \le \theta < 1$, we have $\frac{W}{b^P} \le \widetilde{S} < \frac{W + 1}{b^P}$, so the first $P$ base-$b$ digits of $\widetilde{S}$ equal $w_1 \dots w_P$ with zero carry ambiguity, and uniqueness of $U_{\mathrm{hi}}$ follows from bijectivity of translation on $\mathbb{Z}/b^P\mathbb{Z}$. For coprimality, $\widetilde{A} \equiv q U + b^a V \pmod{b^a q}$ satisfies $\widetilde{A} \equiv q u_{\mathrm{low}} \pmod{b^{a-P}}$ (hence $\gcd(\widetilde{A}, b) = 1$ since $a - P \ge 1$) and $\widetilde{A} \equiv b^a V \pmod q$ (hence $\gcd(\widetilde{A}, q) = \gcd(V, q) = 1$). Parts (2) and (3) are immediate from $\widetilde{S} - S \equiv (U_{\mathrm{hi}} - U_{\mathrm{hi}}^{(0)})/b^P \pmod 1$. $\square$

*Barrier interpretation.* Whenever $a > P$, **no theorem whose inputs consist solely of (a) odd-denominator size/order/equidistribution of $V/q$, (b) odd prime-band congruences, and (c) $b$-adic congruences modulo $b^{a-P}$ can exclude any length-$P$ digit prefix $w$** (including $0^P$, $1^P$, or any maximal-discrepancy prefix).

### Theorem B2.3 (Exact All-Finite and Density-$(1 - 2^{-64})$ Overhang of the 12-Node Identity — Paper proof)

For Phase 41's 12-node dyadic $\ln 2$ identity $S_n = A_n / (2^{a_n} q_n)$ (`GF-249`/`GF-250`):

1. For every integer $1 \le n < \frac{2^{64} + 1}{3} \approx 6.14 \times 10^{18}$, we have **exact equality**
   $$
   a_n = 192 n + v_2(n) + 1.
   $$
2. More generally, on an explicit set of integers $n \in \mathbb{N}$ of asymptotic density $> 1 - 2^{-64}$ (every $n$ for which $\max_{1 \le r \le 24 n} (8 r + v_2(r) - v_2(N(r)))$ has no exact tie), we have $a_n \ge 192 n + v_2(n) + 1$ (with equality on density $> 1 - 2^{-63}$). Thus the pre-clearing overhang $a_n - P_n \ge 72 n - \log_2 n - O(1) > 0$ holds throughout all $1 \le n < 6.14 \times 10^{18}$ and on density $> 1 - 2^{-64}$ of $\mathbb{N}$ (upgrading `GF-250` §G4's subsequence limsup).
3. **Phantom-depth cancellation:** The deep $k_i = 8$ terms ($16 n \le r \le 24 n$) have total real magnitude $< 2^{-80 n}$, yet inject matching $\Theta(1)$ pieces into $\pi_2(S_n)$ and $\pi_{\mathrm{odd}}(S_n)$ that cancel modulo $1$ to within $2^{-80 n}$, driving the erratic step-to-step jumps of $U_n/2^{a_n}$ while $\{U_n/2^{a_n} + V_n/q_n\}$ freezes to $\ln 2$.

*Proof.* Among the 12 nodes, the nine nodes with $k_i h_i < 192$ have $\max k_i h_i = 180$ (attained at $(15, 31, 12, 180)$), so every term from those nine nodes has 2-adic denominator valuation at most $180 n + \lfloor \log_2(24 n) \rfloor < 192 n + 1$ for all $n \ge 1$. For the three tied $k_i = 8, h_i = 24$ nodes $(8, -3, 24, -18)$, $(8, -1, 24, 174)$, $(8, 5, 24, -360)$, the combined term at index $r \in [1, 24 n]$ is $N(r) / (r \cdot 2^{8 r})$ with $N(r) := (-1)^{r-1}(-18(-3)^r + 174(-1)^r - 360 \cdot 5^r)$. Since $3^8 \equiv 5^8 \equiv 1 \pmod{32}$, whenever $8 \mid r$ we have
$$
N(r) \equiv -(-18 + 174 - 360) = 204 \equiv 12 \pmod{32} \implies v_2(N(r)) = 2.
$$
At $r = 24 n$, $8 \mid r$, so the exact 2-adic denominator valuation is $8(24 n) + v_2(24 n) - 2 = 192 n + v_2(n) + 1$. For any $r = 24 n - v$ ($v \ge 1$), $N(r)$ is always even ($v_2(N(r)) \ge 1$), so $8 r + v_2(r) - v_2(N(r)) \ge 192 n + v_2(n) + 1$ forces $v_2(r) \ge 8 v + v_2(n) + 2 > v_2(24 n) = v_2(n) + 3$. By ultrametricity, $v_2(v) = v_2(24 n) = v_2(n) + 3$, so $8 \mid v$ (write $v = 8 m \ge 2^{v_2(n) + 3} \ge 8$) and $8 \mid r$, whence $v_2(N(r)) = 2$ and $v_2(r) \ge 64 m + v_2(n) + 3 \ge 67$. In particular $r \ge 2^{67}$, so $24 n = r + 8 m \ge 2^{67} + 8 \implies n \ge (2^{64} + 1)/3$, proving (1). For general $n$, an earlier $r$ reaches $\ge 192 n + v_2(n) + 1$ only if $2^{64 m} \mid (3 n - m)$ (total density $\le \sum_{m \ge 1} 2^{-64 m} < 2^{-63}$), and a strict tie reducing $a_n$ below $192 n + v_2(n) + 1$ requires exact equality $v_2(24 n - 8 m) = 64 m + v_2(24 n)$ (density $\le \sum_{m \ge 1} 2^{-64 m - 1} < 2^{-64}$), proving (2). $\square$

### Theorem B2.4 (Positive Pre-Clearing Parity Exclusion & Universal Node-Depth Conservation — Paper proof)

1. **What pre-clearing structure CAN force:** Let $S = A/(2^a q)$ ($\gcd(A, 2q) = 1$, $q$ odd) satisfy $|x - S| \le 2^{-P}$ and the **full irrationality-grade condition** $2^a q < 2^P / (2 D)$ for an odd integer $D \ge 1$ (e.g. $D = 2^d - 1$). Then for **every** pre-clearing shift $0 \le u < a$ and every $M \in \mathbb{Z}$, the integer $\Delta = D A - M \cdot 2^{a - u} q$ is **odd** (hence nonzero with zero odd-prime divisibility checks needed), forcing
   $$
   \|D \cdot 2^u x\| \ge \frac{2^u}{2^a q} - D \cdot 2^{u - P} > \frac{2^u}{2^{a+1} q}.
   $$
2. **Universal Node-Depth Conservation Barrier (why no pure logarithm series can reach $2^a q < 2^P$):** Let $\ln 2 = \sum_{i=1}^s a_i \ln(1 + j_i/d_i)$ ($d_i \ge 2$, $0 < |j_i| < d_i$, reduced, cutoffs $h_i n$, vanishing tied-base clusters deleted as in `GF-250` §G5) have precision slope $\kappa = \min_i h_i \log_2(d_i / |j_i|)$ and surviving good-prime band length $\rho_{\mathrm{good}} > 0$ (measured in nats per precision bit).
   - If all nodes are dyadic ($d_i = 2^{k_i}$), then unconditionally (**External input:** PNT),
     $$
     \limsup_{n \to \infty} \frac{\log_2 Q_n}{P_n} = \limsup_{n \to \infty} \frac{a_n + \log_2 q_n}{P_n} = \frac{\max_i k_i h_i}{\kappa} + \frac{\rho_{\mathrm{good}}}{\ln 2} \ge 1 + \frac{\rho_{\mathrm{good}}}{\ln 2} > 1.
     $$
   - For general multi-prime node denominators $d_i$, under the `GF-250` §G4 endpoint condition $C_\ell \ne 0$ at each node prime $\ell \mid \prod d_i$, the simultaneous local slopes $K_\ell = \max_i h_i v_\ell(d_i)$ satisfy $\sum_\ell K_\ell \log_2 \ell \ge h_{i^*} \log_2 d_{i^*} \ge \kappa$ (at the precision-limiting node $i^*$), so again $\limsup_{n \to \infty} \frac{\log_2 Q_n}{P_n} \ge 1 + \frac{\rho_{\mathrm{good}}}{\ln 2} > 1$.

*Proof.* Part (1) is immediate: $D A$ is odd while $2^{a - u} q$ is even for $u < a$, so $\|D 2^u S\| \ge 1/(2^{a-u} q) = 2^u/(2^a q)$, and subtracting $D 2^u |x - S| \le D 2^{u - P} < 2^u/(2^{a+1} q)$ yields the lower bound. For part (2), in the dyadic case `GF-250` §G5 establishes that deleting vanishing base-collected clusters preserves $S_n$, gives exact precision slope $\kappa = \min_i h_i(k_i - \log_2 |j_i|) \le \min_i k_i h_i \le \max_i k_i h_i$, and gives reduced 2-adic depth limsup $\max_i k_i h_i$; meanwhile PNT gives the full limit $\log_2 q_n / P_n \to \rho_{\mathrm{good}} / \ln 2 > 0$ (since the band function $R(t) \to \ln 2 > 0$ as $t \downarrow 0$). In the multi-prime case, `GF-250` §G4 realizes all local valuations $K_\ell n + O(\log n)$ on a single subsequence $n_j$, where $\sum_\ell K_\ell \log_2 \ell \ge \sum_\ell h_{i^*} v_\ell(d_{i^*}) \log_2 \ell = h_{i^*} \log_2 d_{i^*} \ge \kappa$, and adding the full-limit good-prime cost $\rho_{\mathrm{good}}/\ln 2$ completes the proof. $\square$

*Dichotomy.* Pure logarithm identities conserve at least $P_n$ bits of node-denominator mass: dyadic nodes absorb it into $2^{a_n}$ (forcing pre-clearing overhang $a_n \ge P_n$ and $W_{\mathrm{post}} = 0$), whereas odd-denominator nodes like $\operatorname{atanh}(1/3)$ eliminate pre-clearing completely ($a_n = 0$, $W_{\mathrm{post}} = P_n$) at the cost of forcing $\log_2 q_n \ge (1 + \rho_{\mathrm{good}}/\ln 2) P_n > P_n$.

**Finite certificate (B2).** [`scripts/phase42_intrinsic_transfer_gemini.py`](../../scripts/phase42_intrinsic_transfer_gemini.py) verifies $a_n = 192 n + v_2(n) + 1$, the adelic split, zero-carry identity, and all-$a_n$ bit equality of $S_n$ and $Q_{0,n}/2^{a_n}$ for $n = 1, \dots, 6$; per-term additivity of $\pi_2(S_n)$ for $n = 1, 2$; $N(24 n) \equiv 12 \pmod{32}$ for $1 \le n \le 200$ and unique-max of $8 r + v_2(r)$ for $1 \le n \le 300$; **8** exact adelic masking witnesses ($w \in \{0^P, 1^P, (01)\dots, \ln 2|_{[1..P]}\}$ at $n = 1, 2$); exact 60-bit real-vs-2-adic reversal duality at $q_1 = 1155$; phantom-depth cancellation ($|T_{\mathrm{deep}}| < 2^{-80}$ with $\pi_2, \pi_{\mathrm{odd}} \in (1/10, 9/10)$); and positive parity exclusion across test parameters.

---

## 3. Track B3 · Simultaneous Multi-Representation Constraints on the Same Target Orbit

### Theorem B3.1 (Scale-Compatibility Law & Single-Scale Joint-Interval Barrier — Paper proof)

Let $(S_n^{(1)}), \dots, (S_m^{(r)})$ approximate the same target $x$ with certified enclosures $x \in [S_i - \varepsilon_i, S_i + \varepsilon_i]$ ($\varepsilon_i = b^{-P_i}$).

1. **Scale-compatibility criterion:** Simultaneous Weyl/orbit fidelity of $S^{(1)}$ and $S^{(2)}$ on a window $[M, M + L)$ holds iff $M + L \le \min(K_0(S^{(1)}; h), K_0(S^{(2)}; h))$, in which case
   $$
   \left| \frac{1}{L} \sum_{j=M}^{M+L-1} e(h b^j S^{(1)}) - \frac{1}{L} \sum_{j=M}^{M+L-1} e(h b^j S^{(2)}) \right| < \frac{4}{(b - 1) L}.
   $$
   In particular, for any representation with positive shifted radix overhang $a_n^{(1)} > P_n^{(1)}$ (such as 4-node `GF-235`, 6-node, or 12-node `GF-249`/`GF-250`), the overlap $[0, P_n^{(1)}] \cap [a_n^{(1)}, \infty)$ is **empty**, so pairing it with any second representation (`CC-01`, Taylor, $\operatorname{atanh}(1/3)$) never transfers its post-clearing odd orbit onto the target orbit.
2. **Single-scale joint-interval barrier:** At any single precision scale, the joint certified locus $I := \bigcap_{i=1}^r [S_i - \varepsilon_i, S_i + \varepsilon_i]$ is an interval of width $W \le 2 \min_i \varepsilon_i$. By Theorem B1.2, $I$ contains both base-$b$ normal numbers and members of $K_b$, so no single-scale multi-representation enclosure can constrain digits beyond $\lceil -\log_b W \rceil$.

### Theorem B3.2 (Cross-Representation Exact Interior-Visit & Transition Certifiers — Paper proof)

Fix $b \ge 2$, shift $j \ge 0$, and two rational approximants $S^{(1)}, S^{(2)}$ to $x$ at compatible scale.

1. **Same-sign pair ($S^{(1)} < S^{(2)} < x$ with $0 < R_j^{(2)} < R_j^{(1)} < 1$, where $R_j^{(i)} = b^j(x - S^{(i)})$):** Define the purely rational integer-part disagreement indicator $\chi_j := \lfloor b^j S^{(2)} \rfloor - \lfloor b^j S^{(1)} \rfloor \in \{0, 1\}$. Then
   $$
   \chi_j = 1 \iff \{b^j x\} \in \big[R_j^{(2)},\ R_j^{(1)}\big).
   $$
   In particular, in base $b = 2$, whenever known remainder enclosures certify $1/4 \le R_j^{(2)} < R_j^{(1)} \le 3/4$, every $\chi_j = 1$ unconditionally certifies a binary digit transition (`01` or `10`) of $x$ at shift $j$ without knowing the digits of $x$.
2. **Opposite-sign straddling pair ($S^{(1)} < x < S^{(2)}$ with $d_j := b^j(S^{(2)} - S^{(1)}) = R_j^- + R_j^+ < 1$):** Define $\psi_j := \lfloor b^j S^{(2)} \rfloor - \lfloor b^j S^{(1)} \rfloor \in \{0, 1\}$. Then
   $$
   \psi_j = 0 \implies \lfloor b^j x \rfloor = \lfloor b^j S^{(1)} \rfloor = \lfloor b^j S^{(2)} \rfloor \quad \text{and} \quad \|b^j x\| \ge \min(R_j^-, R_j^+),
   $$
   whereas $\psi_j = 1$ forces $\{b^j x\} \in [0, R_j^-) \cup [1 - R_j^+, 1)$.

*Proof.* Write $b^j S^{(1)} = M + \theta_1$ ($M \in \mathbb{Z}$, $\theta_1 \in [0, 1)$). For (1), $b^j S^{(2)} = M + \theta_1 + \Delta_j$ with $\Delta_j := R_j^{(1)} - R_j^{(2)} \in (0, 1)$, so $\chi_j = 1 \iff 1 - \Delta_j \le \theta_1 < 1$. Meanwhile $b^j x = M + \theta_1 + R_j^{(1)}$. If $\chi_j = 1$, then $1 + R_j^{(2)} \le \theta_1 + R_j^{(1)} < 1 + R_j^{(1)} < 2$, so $\{b^j x\} = \theta_1 + R_j^{(1)} - 1 \in [R_j^{(2)}, R_j^{(1)})$. Conversely, if $\chi_j = 0$, then $0 \le \theta_1 < 1 - \Delta_j$, so either $\theta_1 + R_j^{(1)} < 1$ (giving $\{b^j x\} \ge R_j^{(1)}$) or $1 \le \theta_1 + R_j^{(1)} < 1 + R_j^{(2)}$ (giving $\{b^j x\} < R_j^{(2)}$); in neither case does $\{b^j x\}$ lie in $[R_j^{(2)}, R_j^{(1)})$. For (2), $\psi_j = 0 \iff \theta_1 + d_j < 1$, which implies $b^j x = M + \theta_1 + R_j^- \in [M + R_j^-, M + 1 - R_j^+)$, so $\lfloor b^j x \rfloor = M$ and $\|b^j x\| \ge \min(R_j^-, R_j^+)$; if $\psi_j = 1$, then $1 - d_j \le \theta_1 < 1$, placing $\theta_1 + R_j^-$ in $[1 - R_j^+, 1 + R_j^-)$. $\square$

### Theorem B3.3 (Two-Approximant Rational Exclusion & Full-Rate Dichotomy — Paper proof)

Let $S_1 = A_1/Q_1 \ne S_2 = A_2/Q_2$ be two distinct rational approximants to the same real $x$ with $|x - S_i| \le \varepsilon_i$ ($i = 1, 2$). Then for **every** rational $r = p/D \in \mathbb{Q}$ (with **no** divisibility hypothesis on $D$),
$$
|x - r| \ge \min_{i \in \{1, 2\}} \left( \frac{1}{\operatorname{lcm}(Q_i, D)} - \varepsilon_i \right) \ge \min_{i \in \{1, 2\}} \left( \frac{1}{Q_i D} - \varepsilon_i \right).
$$
This lower bound is strictly positive if and only if both approximants are **irrationality-grade relative to $D$**: $Q_i D \varepsilon_i < 1$ ($i = 1, 2$).

*Proof.* Since $S_1 \ne S_2$, we have $r \ne S_i$ for at least one $i \in \{1, 2\}$, for which $|S_i - r| \ge 1/\operatorname{lcm}(Q_i, D)$ and the triangle inequality gives $|x - r| \ge |S_i - r| - \varepsilon_i$. $\square$

**Compatible-scale comparison table ($P \approx 121$–$127$ bits; Finite certificate + Theorem B2.4/B3.3):**

| Representation | Target | Precision $P$ (bits) | 2-adic depth $a$ | Odd den bits $\lceil \log_2 q \rceil$ | Full den bits | Post-clearing $W_{\mathrm{post}} = (P-a)_+$ | Asymptotic $\limsup \frac{\log_2 Q}{P}$ | Irrationality-grade? |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Taylor ($N=120$) | $\ln 2$ | 126 | 123 | 164 | 287 | 3 | $1 + 1/\ln 2 \approx 2.4427$ | No |
| `CC-01` ($N=120$) | $\ln 2$ | 126 | 123 | 79 | 202 | 3 | $1 + 1/(2\ln 2) \approx 1.7213$ | No |
| 6-node (`GF-250`, $n=1$) | $\ln 2$ | 123 | 192 | 15 | 207 | 0 ($-69$) | $\approx 1.84$ | No |
| 12-node (`GF-250`, $n=1$) | $\ln 2$ | 121 | 193 | 11 | 204 | 0 ($-72$) | $1.6 + 1/(10\ln 2) \approx 1.7443$ | No |
| $\operatorname{atanh}(1/3)$ ($M=38$) | $\ln 2$ | 127 | **0** | 219 | 219 | **127** | $1 + 1/\ln 3 \approx 1.9102$ | No |
| Laplace–Legendre ($n=16$, §5) | `BC-24` | 121 | **4** | **92** | **96** | **117** ($> 92$!) | $\frac{\ln(2+\sqrt{3})+1}{2\ln(2+\sqrt{3})} \approx 0.8797$ | **Yes** |

*Cross-representation Fourier lock.* By Theorem B3.1(1) and Theorem B2.1(2), on $N = 120 n - O_h(1)$ the twisted pre-clearing 12-node Weyl sum $\frac{1}{N} \sum_{j<N} e(h 2^j U_n^{(12)}/2^{a_n^{(12)}}) e(h 2^j V_n^{(12)}/q_n^{(12)})$ agrees to within $O(1/N)$ with the pure post-clearing odd-denominator $\operatorname{atanh}(1/3)$ Weyl sum $\frac{1}{N} \sum_{j<N} e(h 2^j A_M^{(\mathrm{atanh})}/Q_M^{(\mathrm{atanh})})$ ($a = 0$). Switching to an odd base removes the pre-clearing obstruction completely, yet Theorem B2.4(2) forces $\log_2 Q_M / N \to 1 + 1/\ln 3 > 1$, trapping both representations on the non-irrationality-grade side of Theorem B3.3.

**Finite certificate (B3).** [`scripts/phase42_intrinsic_transfer_gemini.py`](../../scripts/phase42_intrinsic_transfer_gemini.py) certifies all six rows of the table above; verifies that at 12-node post-clearing $j = 193$, $\{2^{193} S_1^{(12)}\}$ has already decoupled from $\{2^{193} \ln 2\}$ by $> 123/1000$ on $\mathbb{T}$; certifies **12** same-sign interior-visit hits and **2** calibrated transition hits on Taylor vs `CC-01` across $16 \le j \le 128$; and certifies **98** opposite-sign straddling interior visits using $S_N^- < \ln 2 < S_N^- + \frac{1}{(N+1) 2^N}$.

---

## 4. Track B4 · Breaking the Logarithm-Ray Cutoff Gap

Retain the notation of Phase 41 (`GF-250` §H3–H4): fix $(b, p, c) = (2, 3, 1)$ (binary `CR-07`) or $(3, 5, 2)$ (native ternary), a nonempty consecutive block $(K, S]$ ($K \ge 0$, $S = K + L \ge 1$), and $M = \{K < m \le S : p \nmid m\}$ (retaining only odd $m$ in the ternary case). Set
$$
F = \sum_{m \in M} \frac{c}{m} \sum_{i \ge 0} \frac{b^{-m p^i}}{p^i}, \qquad
D = \operatorname{lcm}_{m \in M} m, \qquad C = \frac{D}{b^{v_b(D)}}, \qquad T = \operatorname{ord}_C(b).
$$
For $w \in \{S, \dots, p S - 1\}$, put $e_m = \lfloor \log_p(w/m) \rfloor$, $U = \max_{m \in M} e_m$, $Z_w = \sum_{m \in M} c(D/m) \omega^m p^{U - e_m}$ (where $\omega \in \mathbb{Z}_p^\times$ is the Teichmüller lift of $b^{-1}$), $A = \max(0, \max_w(v_p(Z_w) - U))$, and $B = \max_w U$.

Phase 41 (`GF-250` §H3–H4) obtained uniform consecutive-block normality only for $S \le \gamma \log N$ with $\gamma < 1/16$ (and $D_N \le N^{\gamma - 1/16 + o(1)}$, requiring $N \ge 16 p^{1024}$ for $D_N < 1/100$ on $(12, 16]$). We diagnose and remove four separate losses simultaneously.

### Theorem B4.1 (Degree-1 Norm, Exact Kernel Vanishing, and 16× Cutoff Widening — Paper proof)

1. **Degree-1 integer norm (both bases):** In binary ($p = 3$), $\omega = -1 \in \mathbb{Z}$, so $Z_w \in \mathbb{Z} \setminus \{0\}$. In native ternary ($p = 5$), $\omega^2 = -1$ and every $m \in M$ is odd, so $\omega^m = (-1)^{(m-1)/2} \omega$ and $\widetilde{Z}_w := Z_w / \omega \in \mathbb{Z} \setminus \{0\}$ with $v_5(Z_w) = v_5(\widetilde{Z}_w)$. In both cases,
   $$
   1 \le |Z_w / \omega| \le c D p^U \sum_{m \in M} \frac{1}{m} \le c D (1 + \log S) p^U,
   $$
   cutting Phase 41's squared norm bound in half to
   $$
   p^A \le c D (1 + \log S), \qquad A \le \log_p D + \log_p\big(c(1 + \log S)\big).
   $$
2. **Exact complete-period kernel vanishing:** On any $X$ consecutive shifts of a rational $y \equiv a/C + r/p^e \pmod 1$ ($\gcd(b, C p) = 1$, $p \nmid r$) and any harmonic $h \ge 1$ with $f := e - v_p(h) \ge v_p(T) + 2$, set $P := p^f$. Then **every complete period of $b^T$ modulo $P$ sums identically to zero**, and unconditionally
   $$
   \left| \sum_{n=n_0}^{n_0 + X - 1} e(h b^n y) \right| \le T \sqrt{P} (1 + \log P) \qquad (\text{zero } X\text{-dependent term!}).
   $$
   Moreover, since $p \nmid C$, $v_p(T) \le \lfloor \log_p(S - 1) \rfloor$ (for $S \ge 2$).
3. **Elementary Carmichael order bound:** Every prime $r > \sqrt{S}$ dividing $T = \operatorname{ord}_C(b)$ has $v_r(T) = 1$ and divides $q - 1$ for an odd prime $q \le S$, forcing $2 r + 1 \le q \le S$ and $r \le (S - 1)/2$. By PNT (**External input**),
   $$
   \log T \le \vartheta\!\left(\frac{S - 1}{2}\right) + O(\sqrt{S} \log S) \le \left(\frac{1}{2} + o(1)\right) S.
   $$
4. **Explicit sharpened discrepancy bound and 16× cutoff widening:** Put $J = \lfloor \log_p(N/S) \rfloor$, choose any integer $u \ge 1$ with $k_0 := A + u + v_p(T) + 2 \le J$, and set $g_{\mathrm{left}} = v_b(D)$, $g_{\mathrm{right}} = J + 2$, $V = (p - 1) S (J - k_0 + 1)$, and $C_p = 5$ ($p = 3$) or $8$ ($p = 5$). Using Erdős–Turán (**External input:** Montgomery Thm 16.3),
   $$
   D_N(F; b) \le \frac{S p^{k_0} + (g_{\mathrm{left}} + g_{\mathrm{right}}) V}{N} + 8 b^{-g_{\mathrm{right}}} + \frac{1}{p^u + 1} + \frac{3(1 + 2 u) C_p S T p^{\lceil (J + B)/2 \rceil} (1 + 2(J + B))}{N}.
   $$
   Choosing $u = \lfloor (J - A - v_p(T) - 2)/2 \rfloor$ widens uniform consecutive-block normality from $S \le \gamma \log N$ ($\gamma < 1/16$) to **every $0 < \gamma < 1$** ($16\times$ wider, using PNT only — zero sieve!), with power-saving discrepancy
   $$
   D_N(F; b) \le N^{-\frac{1 - \gamma}{2} + o(1)} \qquad (\text{at fixed } S:\ N^{-1/2 + o(1)} \text{ vs Phase 41's } N^{-1/16 + o(1)}).
   $$

*Proof.* Part (1) follows because $\omega = -1$ at $p = 3$ and $\omega^2 = -1$ ($\omega \equiv 2 \pmod 5$) at $p = 5$, so for odd $m = 2 r + 1$, $\omega^m = (-1)^r \omega$, and `GF-236`'s witness prime $q \notin \{p\}$ (and $q \ne 2$ in ternary) ensures $Z_w/\omega \ne 0$.

For part (2), both $(b, p) \in \{(2, 3), (3, 5)\}$ are primitive roots modulo $p^2$ (hence modulo every $p^f$), so $(\mathbb{Z}/P\mathbb{Z})^\times = \langle b \rangle$ has order $\varphi(P) = (p - 1) p^{f - 1}$. Split $n = n_0 + s + m T$ ($0 \le s < T$, $0 \le m < M_s$). On each class $s$, $e(h a b^{n_0+s}/C)$ is constant, and the inner sum runs along $H := \langle b^T \rangle \le (\mathbb{Z}/P\mathbb{Z})^\times$ of order $t = \varphi(P)/g$ with $g = \gcd(T, \varphi(P))$. Since $f \ge v_p(T) + 2$, $v_p(t) = (f - 1) - v_p(T) \ge 1$, so $p \mid t$. Hence $H$ contains the unique order-$p$ subgroup $K = \{1 + w p^{f-1} \bmod p^f : 0 \le w < p\}$ of the $p$-Sylow subgroup of $(\mathbb{Z}/P\mathbb{Z})^\times$. Partitioning $H$ into cosets $u K$ and summing $e(c_s u (1 + w p^{f-1})/p^f)$ over $0 \le w < p$ (with $p \nmid c_s u$) yields $\sum_{w=0}^{p-1} e(c_s u w / p) = 0$, so every complete period vanishes identically. For the remaining incomplete block of length $\rho_s < t$, expanding in characters $\psi \in \widehat{H}$ eliminates $\psi = \psi_0$ (complete period $= 0$) and lifts each nontrivial $\psi$ to $g$ characters $\chi \bmod P$ whose Gauss sums satisfy $|\tau(\chi)| \in \{0, \sqrt{P}\}$; averaging over the $g$ lifts gives bound $\sqrt{P}$ per frequency. Using $|\sum_{m=0}^{\rho_s - 1} e(-j m/t)| \le |\sin(\pi j/t)|^{-1} \le t / (2 \min(j, t - j))$, summing over $1 \le j \le t - 1$ gives $|\Sigma_s| \le \sqrt{P} \sum_{j=1}^{\lfloor t/2 \rfloor} 1/j \le \sqrt{P}(1 + \log P)$. Summing over $0 \le s < T$ gives $T \sqrt{P}(1 + \log P)$. Since $p \nmid C$, $T \mid \lambda(C) = \operatorname{lcm}_{q^a \parallel C} \lambda(q^a)$, so $p^{v_p(T)} \le \max_{q \le S} p^{v_p(q - 1)} \le S - 1$.

For part (3), any prime $r \mid T$ with $r > \sqrt{S}$ cannot divide $q^{a-1}$ (which forces $r^2 \le q^a \le S$) or satisfy $r^2 \mid (q - 1)$ ($q - 1 < S < r^2$), so $v_r(T) = 1$ and $2 r \mid (q - 1)$ for an odd prime $q \le S$, whence $r \le (S - 1)/2$; primes $r \le \sqrt{S}$ contribute at most $\sum_{r \le \sqrt{S}} \log S = O(\sqrt{S})$.

For part (4), discard the set $E$ of shifts $< S p^{k_0}$ together with the guards $g_{\mathrm{left}} + g_{\mathrm{right}}$ on each of the at most $V$ cell pieces in $[S p^{k_0}, N)$ (so $|E| \le S p^{k_0} + (g_{\mathrm{left}} + g_{\mathrm{right}}) V$). On the remaining guarded set $G = [0, N) \setminus E$, every cell $(k, w)$ has $k \ge k_0 \ge A + 3 > A$ (validating the exact $p$-adic exponent $e = k + U - v_p(Z_w) \ge k - A$), $f = e - v_p(h) \ge k_0 - A - u = v_p(T) + 2$ for every $1 \le h \le p^u$, left clearing $n - m p^i \ge g_{\mathrm{left}} = v_b(D) \ge v_b(m)$, and tail error $\le \frac{c b}{b-1} b^{-g_{\mathrm{right}}} \le 4 b^{-g_{\mathrm{right}}}$. By `AC-02` partial coverage plus Montgomery's 1D Erdős–Turán inequality on $G$,
$$
D_N(F; b) \le \frac{|E|}{N} + 8 b^{-g_{\mathrm{right}}} + \frac{1}{p^u + 1} + \frac{3}{N} \sum_{h=1}^{p^u} \frac{1}{h} \sum_{k=k_0}^{J} (p - 1) S \cdot T p^{(k + B)/2} (1 + 2(J + B)).
$$
Using $\sum_{h=1}^{p^u} 1/h \le 1 + u \log p \le 1 + 2 u$ ($\log 5 < 2$) and the geometric sum $\sum_{k=k_0}^J (p - 1) p^{(k - J)/2} < \frac{(p - 1)\sqrt{p}}{\sqrt{p} - 1} = p + \sqrt{p} < C_p$ ($3 + \sqrt{3} < 5$, $5 + \sqrt{5} < 8$) yields the displayed bound. Substituting $p^A \le c D (1 + \log S) \le N^{\gamma + o(1)}$, $T \le N^{\gamma/2 + o(1)}$, $p^B < p S$, $p^J \asymp N/S$, and $u = \lfloor (J - A - v_p(T) - 2)/2 \rfloor$ balances $S p^{k_0}/N + p^{-u} \ll N^{-(1 - \gamma)/2 + o(1)}$ against the last term $S^{3/2} J^2 T / \sqrt{N} \ll N^{-(1 - \gamma)/2 + o(1)}$. $\square$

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
2. **Sublinear Carmichael order bound (External input: Selberg upper-bound sieve):** Writing $L_S = \operatorname{lcm}(1, \dots, S)$, we have $T(S) \mid \lambda(L_S)$ and
   $$
   \log T(S) \le \log \lambda(L_S) \ll \frac{S \log\log S}{\log S} = o(S).
   $$
3. **Super-logarithmic full-head uniformity:** Combining (1), (2), and Theorem B4.1(4) (choosing $H = p^u \asymp \sqrt{N}/S$), there exists a constant $c_b > 0$ such that uniformly over all cutoffs
   $$
   1 \le S \le c_b \frac{\log N \cdot \log\log N}{\log\log\log N},
   $$
   the full head $F_S$ satisfies $D_N(F_S; b) \to 0$ as $N \to \infty$. In particular, for **every** fixed $\gamma > 0$, $D_N(F_{\lfloor \gamma \log N \rfloor}; b) \le N^{-1/2 + o(1)} \to 0$.

*Proof.* For (1), since $1 \in M$ is the minimum element, $U = \max_{m \in M} \lfloor \log_p(w/m) \rfloor = \lfloor \log_p w \rfloor$, so $r := \lfloor w / p^U \rfloor \in \{1, \dots, p - 1\}$. Modulo $p$, only indices $m \in M$ with $e_m = U$, i.e. $m \le r$, survive in $Z_w$:
- At $p = 3$: $r \in \{1, 2\}$. If $r = 1$, $Z_w \equiv -D \pmod 3$; if $r = 2$, $Z_w \equiv -D + D/2 = -D/2 \equiv D \pmod 3$. Since $3 \nmid D$, $v_3(Z_w) = 0$.
- At $p = 5$: $r \in \{1, 2, 3, 4\}$ and $m$ is odd. If $r \in \{1, 2\}$, $\widetilde{Z}_w \equiv 2 D \pmod 5$; if $r \in \{3, 4\}$, $\widetilde{Z}_w \equiv 2 D (1 - 1/3) = (4/3) D \equiv 3 D \pmod 5$. Since $5 \nmid D$, $v_5(\widetilde{Z}_w) = 0$.
Since $U \ge 0$, $v_p(Z_w) - U = -U \le 0$ for every $w$, giving $A(0, S) = 0$.

For (2), split primes $r \mid \lambda(L_S)$ at $S / Y$ where $Y := \frac{\log S}{\log\log S}$. Primes $r \le \sqrt{S}$ (with powers $\le S$) contribute $O(\sqrt{S})$, and primes $r \le S/Y$ contribute $\le \vartheta(S/Y) \ll S/Y = \frac{S \log\log S}{\log S}$. Any prime $r \in (S/Y, S/2]$ dividing $\lambda(L_S)$ divides $q - 1$ for some prime $q \le S$, so $q = 2 j r + 1$ for some integer $1 \le j < Y/2$. By the uniform Selberg upper-bound sieve (e.g. Halberstam–Richert, *Sieve Methods*, Thm 5.7, **External input**), for each $1 \le j < Y/2$ the number of primes $r \le S/(2 j)$ with $2 j r + 1$ also prime is at most $C \big(\prod_{p \mid j,\, p > 2} \frac{p-1}{p-2}\big) \frac{S/(2 j)}{(\log(S/Y))^2}$ with an absolute constant $C$. Summing over $1 \le j < Y/2$ (using $\sum_{j \le Y} j^{-1} \prod_{p \mid j,\, p > 2} \frac{p-1}{p-2} \ll \log Y$) and multiplying by $\log r \le \log S$ yields $\ll \frac{S \log S \log Y}{(\log S)^2} \ll \frac{S \log\log S}{\log S}$.

For (3), inserting $A = 0$ and $p^u \asymp \sqrt{N}/S$ into Theorem B4.1(4) gives $D_N(F_S; b) \ll \frac{S}{\sqrt{N}} + (\log N)^2 \frac{S \cdot T(S)}{\sqrt{N}}$, which tends to $0$ whenever $\log T(S) \le (\frac{1}{2} - \varepsilon) \log N$, i.e. $S \le c_b \frac{\log N \log\log N}{\log\log\log N}$. $\square$

### Theorem B4.3 (Sharp Structural Ceiling of the Residue-Class Pólya–Vinogradov Method — Paper proof)

**External input:** Fouvry (1984, *Invent. Math.* 77, Thm 1; sharpened by Baker–Harman 1996 to $0.677$): there exists $c > 0$ such that $\#\{q \le S \text{ prime} : P^+(q - 1) > q^{0.6687}\} \ge c S / \log S$ for all large $S$.

For $b \in \{2, 3\}$ and $T(S) = \operatorname{ord}_C(b)$ on the full head $F_S$, there exists $c_1 > 0$ such that
$$
\log T(S) \ge c_1 S^{0.66} \qquad \text{for all sufficiently large } S.
$$
Consequently, the Pólya–Vinogradov residue-splitting term $T(S)/\sqrt{N}$ **provably diverges** whenever $S \ge C (\log N)^{1/0.66} \approx C (\log N)^{1.52}$.

*Proof.* Discard the $O(S^{0.99})$ primes $q \le S^{0.99}$ (and $q \mid b p$), leaving at least $\frac{3 c}{4} \frac{S}{\log S}$ primes $q \in (S^{0.99}, S]$ with $r := P^+(q - 1) > q^{0.6687} > S^{0.66}$. Write $q - 1 = k r$, so $1 \le k < S^{0.34}$. If $r \nmid \operatorname{ord}_q(b)$, then $\operatorname{ord}_q(b) \mid k$, so $q \mid (b^k - 1)$. Each $b^k - 1 < b^k$ has at most $\frac{k \log b}{0.99 \log S}$ prime divisors $> S^{0.99}$, so summing over $1 \le k < S^{0.34}$ excludes at most $O(S^{0.68}/\log S) = o(S/\log S)$ primes $q$. Thus at least $\frac{c}{2} \frac{S}{\log S}$ primes $q \le S$ have a prime $r > S^{0.66}$ dividing $\operatorname{ord}_q(b) \mid T(S)$. Each fixed $r > S^{0.66}$ divides $q - 1$ for at most $\lfloor S / r \rfloor < S^{0.34}$ integers $q \le S$, so at least $\frac{c}{2} \frac{S^{0.66}}{\log S}$ **distinct** primes $r > S^{0.66}$ divide $T(S)$, giving $\log T(S) \ge \frac{c}{2} \frac{S^{0.66}}{\log S} \cdot 0.66 \log S = 0.33 c \cdot S^{0.66}$. $\square$

*Gap verdict.* Theorems B4.2 and B4.3 trap the reach of the residue-class completion method inside $\big[\frac{\log N \log\log N}{\log\log\log N},\ (\log N)^{1.52}\big]$, whereas reaching full $\ln 2$ (even for $D^+(\ln 2; b) < 1$ via $F_S$ on $[0, S)$) requires $S = N$ (by scale compatibility in B1/B3). Closing this gap requires **joint cancellation across residue classes modulo $T(S)$**, not further improvements to $A(K, S)$ (already $0$ on full heads) or single-class Gauss sums.

**Finite certificate (B4).** [`scripts/phase42_intrinsic_transfer_gemini.py`](../../scripts/phase42_intrinsic_transfer_gemini.py) certifies $A(0, S) = 0$ across all **4,920** cells for $1 \le S \le 40$ ($b = 2, 3$); certifies the sharp counterexamples $A(1, 4) = 1$ (binary) and $A(1, 7) = 1$ (ternary); verifies the degree-1 integer norm across all **106** Phase 41 blocks ($0 \le K < 12, 1 \le L \le 5$); verifies **24** exact subgroup kernel-vanishing instances; verifies $T(S) \mid \lambda(L_S)$ and $\lambda(L_S)^{10} < L_S^3$ for $S \in \{50, 100, 200\}$; and certifies the slashed $(12, 16]$ $D_N < 1/100$ onsets at **$J = 33$** ($u = 7$, bound $< 48/10000$, binary) and **$J = 21$** ($u = 5$, bound $< 40/10000$, ternary), against Phase 41's $J = 1024$.

---

## 5. Track B5 · Unconditional Intrinsic Digit Laws for `BC-24` and Sharpened Missing Theorems

### Theorem B5.1 (Self-Contained Laplace–Legendre Linear Forms & Unconditional Intrinsic Base-$b$ Digit Laws for `BC-24` — Paper proof)

Let $x := L(1, \chi_{-3}) = \frac{\pi}{3\sqrt{3}} = \frac{1}{2} \int_0^1 \frac{ds}{1 - s + s^2}$ (`BC-24`, which previously had zero intrinsic digit, run, transition, or complexity results recorded in the repository). For every integer $n \ge 0$, let $R_{2n}(s) := P_{2n}(2 s - 1) = \sum_{k=0}^{2n} (-1)^{2n-k} \binom{2n}{k} \binom{2n+k}{k} s^k \in \mathbb{Z}[s]$ be the shifted Legendre polynomial, and write Euclidean polynomial division by the monic symmetric quadratic $1 - s + s^2$:
$$
R_{2n}(s) = (1 - s + s^2) Q_n(s) + A_n, \qquad B_n := -\int_0^1 Q_n(s) \, ds, \qquad I_n := \int_0^1 \frac{R_{2n}(s)}{1 - s + s^2} \, ds = 2 A_n x - B_n.
$$
Then:

1. **Exact algebraic parity & post-clearing structure (zero external inputs):** For every $n \ge 0$, $R_{2n}(s) \equiv 1 \pmod 2$ in $\mathbb{F}_2[s]$, so **$Q_n(s) \in 2 \mathbb{Z}[s]$**, **$A_n \in \mathbb{Z}$ is odd**, $L_{2n-1} B_n \in \mathbb{Z}$ ($n \ge 1$), and the rational approximant $S_n := \frac{B_n}{2 A_n}$ has unshifted binary depth $a_n = v_2(\operatorname{den}(S_n)) \le \lfloor \log_2(2 n - 1) \rfloor = O(\log n)$.
2. **Exact self-contained Laplace integrals, strict monotonicity & nonvanishing determinants (zero external inputs):** For every $n \ge 0$,
   $$
   A_n = \frac{(-1)^n}{\pi} \int_0^{\pi} \big(\sqrt{3} + 2\cos\theta\big)^{2n} \, d\theta, \qquad
   I_n = \frac{(-1)^n 4}{\sqrt{3}} \int_0^{\infty} \frac{dt}{\big(\sqrt{3} + 2\cosh t\big)^{2n + 1}}.
   $$
   Consequently, $(-1)^n A_n > 0$, $(-1)^n I_n > 0$, $5^n \le |A_n| \le (2 + \sqrt{3})^{2n}$, $|A_{n+1}| \ge 5 |A_n|$, $0 < |I_n| \le 2 x (2 - \sqrt{3})^{2n}$, $|I_{n+1}| \le (2 - \sqrt{3})^2 |I_n|$, the sequence $S_n = B_n/(2 A_n)$ is **strictly increasing** to $x$, and $A_n B_{n+1} - A_{n+1} B_n \ne 0$ for every $n \ge 0$.
3. **Irrationality-grade post-clearing window & self-contained irrationality exponent (External input: PNT only):** Writing $S_n = \widetilde{A}_n / (2^{a_n} q_n)$ ($q_n$ odd), $S_n$ satisfies $P_n = \frac{4 \ln(2 + \sqrt{3})}{\ln 2} n + O(\log n)$, $\log_2 q_n \le \frac{2 \ln(2 + \sqrt{3}) + 2}{\ln 2} n + o(n)$, and **post-clearing window ratio** $W_{\mathrm{post}}(S_n) / \log_2 q_n > 1.136 > 1$. Applying Theorem B3.3 to the consecutive pair $(S_n, S_{n+1})$ yields
   $$
   \mu\big(L(1, \chi_{-3})\big) \le 1 + \frac{\ln(2 + \sqrt{3}) + 1}{\ln(2 + \sqrt{3}) - 1} = 8.309986\dots < 8.31.
   $$
   *(Priority note: Hata 1993 proved the sharper published exponent $\mu(\pi/\sqrt{3}) \le 4.602$ via specialized Legendre-type integrals; our proof is completely self-contained, elementary, and requires zero published irrationality-measure inputs.)*
4. **Unconditional intrinsic base-$b$ digit laws for `BC-24` (every integer radix $b \ge 2$):** Putting $c_* = 7.31$ and $\mu_* = 8.31$, for every integer radix $b \ge 2$ and all sufficiently large $u, L, N$:
   - **Growing-period block exclusion:** Every length-$L$ base-$b$ digit block of $L(1, \chi_{-3})$ starting at position $u$ with period $d \ge 1$ satisfies $L < 7.31\, u + 8.31\, d$.
   - **Constant-run cap:** Every constant digit run starting at position $u$ has length $< 7.31\, u + O_b(1)$.
   - **Digit-transition lower bound & finite discrepancy gap:** Among the first $N$ base-$b$ digits of $L(1, \chi_{-3})$, there are at least $T(N) \ge \frac{\log N}{\log 8.31} - O_b(1) > 0.4722 \ln N - O_b(1) = 0.3273 \log_2 N - O_b(1)$ digit transitions, forcing $1 - D_N(L(1, \chi_{-3}); b) \ge \min\!\big(b^{-2},\ \frac{T(N)}{2 N}\big) \ge \frac{0.236 \ln N - O_b(1)}{N}$ for all large $N$.
   - **Short-prefix subword complexity:** All length-$L$ base-$b$ words starting at shifts $u_0 \le u \le \lfloor L / 7.31 \rfloor - 1$ are pairwise distinct, supplying $> 0.1367\, L$ pairwise distinct length-$L$ words inside the first $L + \lfloor L / 7.31 \rfloor$ base-$b$ digits.
   *(If Hata 1993's published $\mu(\pi/\sqrt{3}) \le 4.602$ is accepted as an External input, these bounds sharpen immediately to $L < 3.603\, u + 4.603\, d$, $\ge 0.6549 \ln N$ transitions, and $> 0.2775\, L$ distinct $L$-words in $L + \lfloor L / 3.603 \rfloor$ digits. None of these $O(\log N)$ transition bounds establishes $D^+ < 1$ or normality, so `BC-24`'s benchmark status remains **Open**.)*

*Proof.*
- *(1)* Since $R_{2n}(s) = R_{2n}(1 - s)$ and $1 - s + s^2$ is monic and symmetric under $s \leftrightarrow 1 - s$, the remainder $c_1 s + c_0 \in \mathbb{Z}[s]$ is also symmetric, forcing $c_1 = 0$ and $A_n = c_0 = R_{2n}(\zeta_6) = P_{2n}(i\sqrt{3}) \in \mathbb{Z}$ (where $\zeta_6 = (1 + i\sqrt{3})/2$). By Lucas's theorem modulo $2$, $\binom{2n}{k} \binom{2n+k}{k}$ is odd iff every 1-bit of $k$ lies in $2n$ and $k$ shares no 1-bit with $2n$, which holds solely at $k = 0$. Hence $R_{2n}(s) \equiv 1 \pmod 2$ in $\mathbb{F}_2[s]$; uniqueness of division by $1 + s + s^2$ in $\mathbb{F}_2[s]$ gives $Q_n(s) \equiv 0 \pmod 2$ and $A_n \equiv 1 \pmod 2$. Since $\deg Q_n = 2n - 2$ and $Q_n \in 2\mathbb{Z}[s]$, $L_{2n-1} B_n \in \mathbb{Z}$ and the factor $2$ in $Q_n$ cancels the factor $2$ in $2 A_n$, leaving $v_2(\operatorname{den}(B_n/(2 A_n))) \le v_2(L_{2n-1}) = \lfloor \log_2(2n - 1) \rfloor$.
- *(2)* By Cauchy's integral formula applied to Rodrigues' formula $P_m(z) = \frac{1}{2^m m!} \frac{d^m}{dz^m}(z^2 - 1)^m$ on the circle $w = z + \sqrt{z^2 - 1}\, e^{i\theta}$ (where $\frac{w^2 - 1}{2(w - z)} = z + \sqrt{z^2 - 1}\cos\theta$ and $\frac{dw}{w-z} = i\,d\theta$), $P_m(z) = \frac{1}{\pi} \int_0^\pi (z + \sqrt{z^2 - 1}\cos\theta)^m \, d\theta$. Evaluating at $m = 2n$, $z = i\sqrt{3}$, $\sqrt{z^2 - 1} = 2 i$ gives $A_n = \frac{(-1)^n}{\pi} \int_0^\pi (\sqrt{3} + 2\cos\theta)^{2n} \, d\theta$. Writing $g(\theta) = (\sqrt{3} + 2\cos\theta)^2 \ge 0$ on the probability space $([0, \pi], d\theta/\pi)$, Lyapunov's inequality gives $|A_n|^{1/n} = \|g\|_{L^n} \le \|g\|_{L^{n+1}} = |A_{n+1}|^{1/(n+1)}$; since $|A_1| = \frac{1}{\pi}\int_0^\pi (3 + 4\cos^2\theta)\,d\theta = 5$, we obtain $5^n \le |A_n| \le (2 + \sqrt{3})^{2n}$ and $|A_{n+1}| \ge 5 |A_n|$ for all $n \ge 1$ (and $|A_1| = 5 = 5 |A_0|$).

  For $I_n$, substituting $u = 2 s - 1$ gives $I_n = 2 \int_{-1}^1 \frac{P_{2n}(u)}{3 + u^2}\,du$. For real $a > 1$, integrating by parts $m$ times via Rodrigues' formula and substituting $u = \frac{r e^t - q}{r e^t + q}$ ($r = \sqrt{a+1}$, $q = \sqrt{a-1}$, $t \in \mathbb{R}$, where $\frac{1 - u^2}{2(a - u)} = (a + \sqrt{a^2 - 1}\cosh t)^{-1}$ and $\frac{du}{a - u} = (a + \sqrt{a^2 - 1}\cosh t)^{-1}\,dt$) yields the exact identity
  $$
  \frac{1}{2} \int_{-1}^{1} \frac{P_m(u)}{a - u}\,du = \int_0^{\infty} \frac{dt}{(a + \sqrt{a^2 - 1}\cosh t)^{m+1}}.
  $$
  In Joukowsky coordinates $a = \cosh w$ ($w = \xi + i\eta$, $\xi > 0$, $\eta \in [0, \pi/2]$), $|\cosh w + \sinh w \cosh t| \ge \sinh\xi(1 + \cosh t) > 0$, so both sides extend holomorphically to $w = \ln(2 + \sqrt{3}) + i\pi/2$ ($a = i\sqrt{3}$, $\sqrt{a^2 - 1} = 2 i$). Since $\frac{2}{3 + u^2} = -\frac{2}{\sqrt{3}}\operatorname{Im}(\frac{1}{i\sqrt{3} - u})$ and $i^{-(2n+1)} = -i(-1)^n$, taking imaginary parts gives $I_n = (-1)^n \frac{4}{\sqrt{3}} \int_0^\infty \frac{dt}{(\sqrt{3} + 2\cosh t)^{2n+1}}$. Since $\sqrt{3} + 2\cosh t \ge 2 + \sqrt{3}$ pointwise and $I_0 = 2 x$, we get $|I_n| \le 2 x (2 - \sqrt{3})^{2n}$ and $|I_{n+1}| \le (2 - \sqrt{3})^2 |I_n|$. Since $A_n$ and $I_n$ both have sign $(-1)^n$, $0 < \frac{I_{n+1}}{2 A_{n+1}} \le \frac{(2-\sqrt{3})^2}{5} \frac{I_n}{2 A_n} < \frac{I_n}{2 A_n}$, proving strict monotonicity $S_n < S_{n+1} < x$ and $A_n B_{n+1} - A_{n+1} B_n \ne 0$ for all $n \ge 0$.
- *(3)* Put $p_n = L_{2n-1} B_n \in \mathbb{Z}$, $q_n^{\mathrm{form}} = 2 L_{2n-1} A_n \in \mathbb{Z}$, $r_n = L_{2n-1} I_n$. By PNT, $\log |q_n^{\mathrm{form}}| \le (2\ln(2+\sqrt{3}) + 2 + o(1)) n$ and $\log |r_n| \le -(2\ln(2+\sqrt{3}) - 2 - o(1)) n$ (note $2\ln(2+\sqrt{3}) - 2 > 0.6339 > 0$). Given any $P/Q$ ($Q$ large), choose $n = \lceil \ln(2 Q) / (\alpha - \eta) \rceil$ ($\alpha = 2\ln(2+\sqrt{3}) - 2$) so $\max(|r_n|, |r_{n+1}|) < \frac{1}{2 Q}$. Since $p_n q_{n+1}^{\mathrm{form}} - p_{n+1} q_n^{\mathrm{form}} \ne 0$, at least one $m \in \{n, n+1\}$ gives $|q_m^{\mathrm{form}} P - p_m Q| \ge 1$, hence $|Q x - P| > \frac{1}{2 |q_m^{\mathrm{form}}|} > Q^{-\gamma/\alpha - \varepsilon} = Q^{-7.31}$ (since $\gamma/\alpha = \frac{\ln(2+\sqrt{3})+1}{\ln(2+\sqrt{3})-1} = 7.309986\dots < 7.31$).
- *(4)* If a base-$b$ digit block of length $L$ starting at $u$ has period $d \ge 1$, repeating its $d$-digit period produces a rational $P/Q$ with $Q = b^u(b^d - 1) < b^{u+d}$ and $|x - P/Q| \le b^{-(u + L)}$; applying $|x - P/Q| > Q^{-8.31} > b^{-8.31(u + d)}$ gives $u + L < 8.31(u + d)$, i.e. $L < 7.31\, u + 8.31\, d$. Setting $d = 1$ caps constant runs at $7.31\, u + O_b(1)$, so successive transitions satisfy $u_{k+1} < 8.31\, u_k + O_b(1)$, forcing at least $T(N) \ge \frac{\log N}{\log 8.31} - O_b(1) > 0.4722 \ln N - O_b(1)$ transitions $d_j \ne d_{j+1}$ with $0 \le j \le N - 2$. To pass to $D_N(x; b)$ in any radix $b \ge 2$, write $y_j = \{b^j x\} = (d_j + y_{j+1})/b$, so $y_{j+1} - y_j = \frac{(b - 1) y_{j+1} - d_j}{b}$. Always $|y_{j+1} - y_j| \le 1 - b^{-1}$; moreover, at every transition $d_j \ne d_{j+1}$, if $d_{j+1} \ge d_j + 1$ then $y_{j+1} \ge (d_j + 1)/b$ and $d_j \le b - 2$ give $y_{j+1} - y_j \ge (b - 1 - d_j)/b^2 \ge b^{-2}$, while if $d_{j+1} \le d_j - 1$ then $y_{j+1} < d_j / b$ and $d_j \ge 1$ give $y_j - y_{j+1} > d_j / b^2 \ge b^{-2}$. Select $\lceil T(N)/2 \rceil$ disjoint pairs $\{j, j+1\} \subset \{0, \dots, N-1\}$ with $b^{-2} \le |y_{j+1} - y_j| \le 1 - b^{-1}$. For any interval $I = [\alpha, \beta) \subseteq [0, 1)$: if $|I| < b^{-2}$, $I$ misses at least one point of every pair ($A_I \le N - \lceil T(N)/2 \rceil$); if $b^{-2} \le |I| \le 1 - b^{-2}$, then $|A_I/N - |I|| \le 1 - b^{-2}$; and if $|I| > 1 - b^{-2}$, then $[0, \alpha)$ and $[\beta, 1)$ each have length $< b^{-2}$ while $\beta - \alpha > 1 - b^{-2} > 1 - b^{-1} \ge |y_{j+1} - y_j|$, so $I$ captures at least one point of every pair ($A_I \ge \lceil T(N)/2 \rceil$). Hence $D_N(x; b) \le \max(1 - b^{-2},\ 1 - \lceil T(N)/2 \rceil / N)$, proving $1 - D_N(x; b) \ge \min(b^{-2},\ T(N)/(2N))$. Finally, if two length-$L$ words starting at $u_0 \le u_1 < u_2 \le \lfloor L/7.31 \rfloor - 1$ coincide, put $d = u_2 - u_1 < L$; their overlap forces a period-$d$ block of length $L + d$ starting at $u_1$, hence a rational with denominator $Q = b^{u_1}(b^d - 1) < b^{u_2}$ at distance $\le b^{-(u_1 + L + d)} = b^{-(u_2 + L)}$, contradicting $u_2 + L < 8.31\, u_2 \iff L < 7.31\, u_2$. $\square$

### Sharpened Weakest Missing Theorems (B5.2 — Open)

| Classical Target | What Phase 42 Track B Establishes | Exact Weakest Missing Theorem for $D^+ < 1$ (or Normality) |
|---|---|---|
| **$\ln 2$ (`BC-09`) — Ray-head route** | $A(0, S) = 0$ identically; $D_N(F_S; b) \to 0$ up to $S \le c_b \frac{\log N \log\log N}{\log\log\log N}$; $T(S)/\sqrt{N}$ stops by $(\log N)^{1.52}$ | Save $T(S)$ across residue classes mod $C$ to obtain $D_S(F_S; b) \le 1 - \eta$ (for $D^+ < 1$) or $\to 0$ (for normality) at $S = N$ |
| **$\ln 2$ (`BC-09`) — Multi-node / Pre-clearing route** | Adelic masking barrier ($a > P$); universal pure-series floor $\limsup \log_2 Q_n / P_n > 1$; exact $\chi_j = 1$ transition certifier | Positive lower density of $\chi_j = 1$ on a calibrated pair with $[R_j^{(2)}, R_j^{(1)}] \subseteq [1/4, 3/4)$, or controlling coupled pre-clearing $(U_n, V_n)$ / post-clearing irrationality-grade Padé orbits (`GF-182` §2) |
| **`BC-24` ($L(1, \chi_{-3})$)** | Self-contained $\mu < 8.31$, $W_{\mathrm{post}}(S_n) > 1.136 \log_2 q_n$, unconditional base-$b$ run/periodic/transition/complexity laws | Short-orbit equidistribution or positive-density interior visits on the post-clearing odd orbit $\{b^j B_n/(2 A_n)\}$ across $0 \le j < W_{\mathrm{post}}$ (currently blocked by `CC-50` from reaching $W_{\mathrm{post}} \ge q_n^\delta$) |

---

## 6. Exact Zero-Float Replay

Run `python -B scripts/phase42_intrinsic_transfer_gemini.py` (do not pass `-O`). Its embedded AST zero-float auditor verifies zero `float`/`complex` literals, zero `/` or `**` operators, zero `math`/`float`/`complex` imports or calls (only `ast`, `fractions.Fraction`, `pathlib.Path`, and 3-argument modular `pow`), and rejects 11/11 negative controls before replaying all B1–B5 finite certificates (`12-node` $n = 1..6$, 8 adelic masking witnesses, 60-bit reversal duality, phantom-depth cancellation, 5-representation compatible table at $P \ge 120$, 4,920-cell $A(0, S) = 0$ check, 106-block degree-1 norm check, 24 kernel-vanishing checks, slashed $(12, 16]$ onsets $J = 33, 21$, and `BC-24` Laplace–Legendre $n = 0..16$ + exact rational $\mu_0 < 831/100$ certification). [Verifier](../../scripts/phase42_intrinsic_transfer_gemini.py)
