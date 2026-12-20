# Phase 79 · Package C: Symmetric transfer between the prime sum and its discarded tails

*Research and proof note for Phase 79, Package C ([dispatch](../../../docs/phase79-dispatch.md#c--transfer-between-the-prime-sum-and-its-discarded-tails), [design](../../../docs/prime-representations.md#restore-the-tails)). Cross-model review is internal and is not independent human peer review. Finite digit and rational-enclosure computations below are strictly finite certificates or diagnostic measurements and never serve as asymptotic evidence ([evidence rules](../../../docs/research-objectives.md#evidence-labels)).*

**Companion verification files in this folder:**
- [`check_tails_transfer.py`](check_tails_transfer.py) — pure Python standard-library exact integer and `fractions.Fraction` checker (zero floating-point operations; executes byte-identically under `python3 -I -B` and `python3 -I -B -O`).
- [`expected_output.txt`](expected_output.txt) — byte-for-byte reference output (`4204` bytes, LF endings) verified on Hail.

---

## Summary of claims, exact quantifiers, prior art, and evidence labels

Throughout, $b \in \mathbb{Z}_{\ge 2}$ is an integer radix, $p$ runs over rational primes $2, 3, 5, \dots$, $\log$ denotes the natural logarithm, $\{t\} := t - \lfloor t \rfloor \in [0, 1)$, and $\Sigma_b := \{0, 1, \dots, b - 1\}$. Following [`GF-590`](../../../docs/results.md#gf-590) and [`GF-591`](../../../docs/results.md#gf-591) ([Phase 78 Package D](../../phase78/Primes/README.md), [`NormalityChecker/Phase78PrimeBlocks.lean`](../../../NormalityChecker/Phase78PrimeBlocks.lean)), for each integer $n \ge 1$ define
$$
k_b(n) := 1 + \lfloor \log_b n \rfloor \quad \bigl(b^{k_b(n)-1} \le n < b^{k_b(n)}\bigr), \qquad
B_b(n) := \left\lfloor \frac{b^{2 k_b(n) - 1}}{n} \right\rfloor \bmod b^{k_b(n)} \in \bigl\{0, 1, \dots, b^{k_b(n)} - 1\bigr\},
$$
the shifted reciprocal-prime block sum $T_b$, the prime logarithm subseries $P_b$, the discarded-tail remainder $R_b$, and the uncovered-density lower constant $\delta_b$:
$$
T_b := \sum_{p} B_b(p) \, b^{-(p + 2 k_b(p) - 1)}, \qquad
P_b := \sum_{p} \frac{1}{p \, b^p}, \qquad
R_b := P_b - T_b, \qquad
\delta_b := \max\!\left(0,\, 1 - \frac{1}{\log b}\right).
$$

**Strongest prior results entering Phase 79:**
1. **Consecutive vs. logarithm placement ([`GF-590`](../../../docs/results.md#gf-590), [`GF-591`](../../../docs/results.md#gf-591)):** Concatenating the $k_b(p)$-digit blocks $\overline{B}_b(p)$ back-to-back yields a base-$b$ normal number $C_b^{\mathrm{rec}}$ for every $b \ge 2$, whereas placing the identical blocks on $I_b(p) := [a_b(p), e_b(p)] := [p + k_b(p),\, p + 2 k_b(p) - 1]$ leaves canonical zeros outside the one-place left-extended union $\widetilde{U}(b) := \bigcup_p [a_b(p) - 1, e_b(p)]$, forcing $\liminf_{N \to \infty} f_N(T_b; 0^L) \ge \delta_b$ ($\forall L \ge 1$) and $D^-(T_b; b) \ge \delta_b$ (settling nonnormality of $T_b$ for all $b \ge 3$ and simple nonnormality for all $b \ge 4$). Eight finite core lemmas (`finite_shifted_carry_lt_inv_base`, `discarded_tail_partial_sum_eq`, `uncovered_zero_run_card_ge`, etc.) are `Kernel-verified` in [`Phase78PrimeBlocks.lean`](../../../NormalityChecker/Phase78PrimeBlocks.lean).
2. **Exact discrepancy addition spectrum and sharp translation ([`OP-01`](../../../docs/results.md#op-01), [`GF-05`](../../../docs/results.md#gf-05), [`NormalityChecker/SharpTranslation.lean`](../../../NormalityChecker/SharpTranslation.lean)):** The `Kernel-verified` theorem `SharpTranslation.sharp_translation` gives $|D_N(P_b; b) - D_N(R_b; b)| \le 1 - D_N(T_b; b)$ at every cutoff $N \ge 1$. Thus conditional normality ($D_N \to 0$) of one member of $(P_b, R_b)$ **already** implies the extreme-discrepancy upper bound $D^+(\text{other}; b) \le 1 - D^-(T_b; b) \le 1 - \delta_b$. However, **discrepancy translation alone gives zero positive word-frequency information**: because $b \ge 2$ and $\log b < b$ for every $b \ge 2$, we have $b^{-L} \le b^{-1} < \min(1, 1/\log b) = 1 - \delta_b$ for **every** $b \ge 2$ and **every** $L \ge 1$, so in $\liminf_{N \to \infty} f_N(\text{other}; w) \ge b^{-L} - D^+(\text{other}; b) \ge b^{-L} - (1 - \delta_b)$ the **guaranteed** discrepancy lower bound $b^{-L} - (1 - \delta_b)$ is strictly negative ($< 0$) and completely vacuous (whereas $b^{-L} - D^+(\text{other}; b)$ itself can be positive, e.g., when the other member is normal); moreover, Proposition 3.4 below exhibits a normal $x$ and carry-free $z$ with $D^-(z; b) \ge \frac{b-2}{b-1}$ ($= 8/9 > \delta_{10}$ at $b = 10$) for which $x + z$ never contains digit $0$ at all.

**Proposed advance established in this note:**
We prove an abstract ergodic restriction lemma for positive-lower-density start sets with $o(N)$ boundaries (Theorem 2.1), combine it with two-sided margin trimming on uncovered intervals of $\widetilde{U}(b)$ and cut-at-zero cylinder-interior coupling on **every** prefix $N \ge 1$ (Lemma 3.1, Theorem 3.2), and establish the **symmetric conditional transfer law** (Corollary 3.3): if one member of $(P_b, R_b)$ is normal in base $b$, then every weak-* limit measure $\nu$ of the other on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ satisfies $\nu \ge \delta_b \lambda_{\mathbb{T}}$, every fixed length-$L$ word $w \in \Sigma_b^L$ occurs in the other with lower frequency $\liminf_{N \to \infty} f_N(w) \ge \delta_b b^{-L}$ (and upper frequency $\le 1 - \delta_b + \delta_b b^{-L}$), and $D^+(\text{other}; b) \le 1 - \delta_b$. For binary ($b = 2$), where $\delta_2 = 0$ is vacuous on $(P_2, R_2)$, we recompute from scratch the shortened-block decomposition $P_2 = T_{2, \alpha} + R_{2, \alpha}$ with retained length $\ell_\alpha(p) = \lfloor \alpha \log_2 p \rfloor$ for $0 < \alpha < \log 2$ (Theorem 4.2), proving symmetric conditional transfer between $P_2$ and $R_{2, \alpha}$ with constant $\delta_{2, \alpha} = 1 - \alpha/\log 2 > 0$, while proving uniformly via $p = 5$ that $R_{2, \alpha} - R_2 = T_2 - T_{2, \alpha} \ge 1/512 > 0$ with positive linear discarded bit-multiplicity density $\frac{1 - \alpha}{\log 2} > 0.442695$ so **$R_{2, \alpha}$ is strictly distinct from $R_2$**.

| ID | Claim | Evidence label | Exact domain & quantifier order | Internal Lean / external inputs |
| --- | --- | --- | --- | --- |
| **C-1** | Exact finite-to-infinite remainder decomposition $R_b = P_b - T_b = \mathbf{1}_{b\text{ prime}} b^{-(b+1)} + \sum_{p \nmid b} r_b(p)$, orbit-shift invariance $\{b^n R_b\} = \{b^n R_b^{\mathrm{sub}}\}$ for all $n \ge b + 1$, and unconditional canonical-digit equivalence $\{b^n x\} \in I_w \iff d_{n+1}(x)\cdots d_{n+L}(x) = w$ (Lemma 1.1 & Proposition 1.2). | `Lean-supported paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall X \in \mathbb{N}$ (finite identity over $\mathbb{Q}$); `Paper proof` passage $X \to \infty$ in $\mathbb{R}$ and $\forall n \in \mathbb{Z}_{\ge b+1}$ | `Phase78PrimeBlocks.discarded_tail_partial_sum_eq`, `blockVal_dichotomy` (`Kernel-verified`); no external analytic input |
| **C-2** | Abstract Ergodic Restriction Lemma on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ under $T_b(z) = b z \bmod 1$ for start sets $A \subseteq \mathbb{N}$ with $\underline{d}(A) > 0$ and $B_N(A) = o(N)$, handling both $1 - w > 0$ and complementary mass $1 - w = 0$, paired with digit-selected ($A_{\mathrm{dig}}$) and strictly isolated ($A_{\mathrm{iso}}$) negative controls (Theorem 2.1 & Proposition 2.2). | `Paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall x \in \mathbb{R}$ ($b$-normal), $\forall A \subseteq \mathbb{N}$ ($\underline{d}(A) > 0,\ B_N(A) = o(N)$), $\forall 0 \le u < v \le 1$ | None (Fourier ergodicity of $T_b$ and $L^2$ extremality proved inline; classical context Walters 1982, Billingsley 1999, Kamae 1973) |
| **C-3** | Two-sided $m$-margin trimming $G^{(m)}(b)$ with final incomplete interval accounting ($0 \le \lvert G_N^{(m)}(b)\rvert - \lvert H_{N, 2m+1}\rvert \le m$), $B_N(A_m(b)) \le 2(\pi(N)+1)$, cut-at-zero two-way all-prefix cylinder coupling, unconditional implication theorem, and carry-free adversarial counterexample refuting discrepancy-only (`OP-01`) word-frequency transfer (Lemma 3.1, Theorem 3.2, Proposition 3.4, Remark 3.5). | `Lean-supported paper proof` (implication theorem); consequent frequency/discrepancy bounds on $P_b$ or $R_b$ alone are `Conditional` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall m \in \mathbb{Z}_{\ge 1},\ \forall N \in \mathbb{Z}_{\ge 1}$; implication: $\forall (x, y) \in \{(P_b, R_b), (R_b, P_b)\},\ (D_N(x; b) \to 0) \Rightarrow \forall L \ge 1,\ \forall w \in \Sigma_b^L,\ \liminf_{N \to \infty} f_N(y; w) \ge \delta_b b^{-L} \land D^+(y; b) \le 1 - \delta_b$ | `Phase78PrimeBlocks.uncovered_zero_run_card_ge`, `finite_shifted_carry_lt_inv_base`, `SharpTranslation.sharp_translation` (`Kernel-verified`); Prime Number Theorem ($\vartheta(N) \sim N,\ \pi(N) = o(N)$) |
| **C-4** | Specializations to decimal ($b = 10$, $\delta_{10} > 0.565705518$), ternary ($b = 3$, $\delta_3 > 0.089760773$, non-vacuous at all $L \ge 1$), vacuous full-length binary ($b = 2, \delta_2 = 0$), and scratch recomputation of shortened binary $(T_{2, \alpha}, R_{2, \alpha})$ for $0 < \alpha < \log 2$ with all-ones buffer-carry witness $d_{77}(T_{2, 1/2}) = 1$ and uniform strict separation $R_{2, \alpha} - R_2 \ge 1/512 > 0$ (Corollary 4.1 & Theorem 4.2). | `Lean-supported paper proof` (implications; $R_{2, \alpha} - R_2 \ge 1/512$ is `Paper proof`); standalone bounds on $P_b, R_b, R_{2, \alpha}$ are `Conditional` | $\forall \alpha \in (0, \log 2) \subset \mathbb{R}$: $R_{2, \alpha} - R_2 \ge 1/512 > 0$; forward: $P_2$ $2$-normal $\Rightarrow \forall \alpha \in (0, \log 2),\ \forall L \in \mathbb{Z}_{\ge 1},\ \forall w \in \{0, 1\}^L,\ \liminf_{N \to \infty} f_N(R_{2, \alpha}; w) \ge (1 - \alpha/\log 2) 2^{-L} \land D^+(R_{2, \alpha}; 2) \le \alpha/\log 2$; converse: $\forall \alpha \in (0, \log 2),\ \bigl(R_{2, \alpha}\text{ $2$-normal} \Rightarrow \forall L \in \mathbb{Z}_{\ge 1},\ \forall w \in \{0, 1\}^L,\ \liminf_{N \to \infty} f_N(P_2; w) \ge (1 - \alpha/\log 2) 2^{-L} \land D^+(P_2; 2) \le \alpha/\log 2\bigr)$ | `Phase78PrimeBlocks.finite_shifted_carry_lt_inv_base`, `uncovered_zero_run_card_ge` (`Kernel-verified`); Prime Number Theorem |
| **C-5** | Four-axis comparison with Package B (`B3` sparse square support vs. positive-multiplicity prime blocks and `B2` potential-support gap collapse) and structural separation of $L_b = \log(\frac{b}{b-1}) = \frac{1}{b} + P_b + K_b^{\mathrm{comp}}$ (specifically $\ln 2$ at $b = 2$), $P_b$, and $C_b^{\mathrm{rec}}$, isolating the missing joint $(\{b^n P_b\}, \{b^n K_b^{\mathrm{comp}}\})$ non-cancellation input (§5). | `Paper proof` | $\forall b \in \mathbb{Z}_{\ge 2}$, exact decomposition in $\mathbb{R}$; composite nominal extended-block full coverage on $[6, \infty) \cap \mathbb{Z}$ at $b = 2$ | None (`OP-01` and `GF-248` cited for comparison) |
| **C-6** | Exact Python integer and `Fraction` verification suite ([`check_tails_transfer.py`](check_tails_transfer.py), [`expected_output.txt`](expected_output.txt)) covering Checks 1–6 in bounded finite ranges and replayed byte-identically on Hail (`python3 -I -B` and `python3 -I -B -O`). | `Finite certificate` | Check 1: $2 \le X \le 100$ ($b \in \{2,3,4,5,6,7,10\}$, shifts $0 \le n \le b + 11$ at $X = 100$); Check 2: $2564$ triples ($N \le 1000$, $m \in \{1,2,3,5\}$); Check 3: $1 \le N \le 300$, $m \in \{1,2,3,4\}$, $b \in \{3,4,10\}$ (primes $\le 360$, width $> 2\varepsilon_m$); Check 4: $\alpha \in \{1/3,1/2,2/3\}$ (identities $X \le 120$, enclosures $N \le 300$ with primes $\le 379$, transfer at $m = 3$); Check 5: periodic de Bruijn controls ($N \in \{64, 108, 100\}$); Check 6: $40$-term log brackets & $\ln 2$ split ($n \le 120$) | None |

**Explicit non-implications and unresolved premises (`Open`):**
1. **Neither normality premise is supplied:** Base-$b$ normality (and simple normality, disjunctivity, and $D^+ < 1$) of $P_b$ and of $R_b$ remain **`Open`** in every integer base $b \ge 2$, as does base-$2$ normality of $R_{2, \alpha}$ for every $\alpha \in (0, \log 2)$. Consequently, zero unconditional word-frequency lower bounds are claimed for $P_b$, $R_b$, or $\log(\frac{b}{b-1})$, and **no benchmark status changes** (in particular [`BC-09`](../../../docs/constants/bc-09.md) for $\ln 2$ and [`BC-48`](../../../docs/constants/bc-48.md) for the Copeland–Erdős constant are untouched).
2. **Simultaneous normality of $P_b$ and $R_b$ is NOT excluded:** Although $P_b - R_b = T_b$ satisfies $D^-(T_b; b) \ge \delta_b > 0$ for every $b \ge 3$ (`GF-591`), [`OP-01`](../../../docs/results.md#op-01) admits every triple $(0, \beta, 0)$ with $\beta \in [0, 1]$ ($\max(0, \beta - 1) = 0 \le 0 \le 1 - \beta$). Thus $T_b$ being nonnormal is completely compatible with $P_b$ and $R_b$ *both* being normal (or *neither* being normal).
3. **Shortened binary remainders never substitute for $R_2$:** For $0 < \alpha < \log 2$, $R_{2, \alpha} = P_2 - T_{2, \alpha}$ retains the newly discarded middle bits of every odd prime block $B_2(p)$ (and the entire term $\frac{1}{p 2^p}$ for $3 \le p < 2^{1/\alpha}$). Conditional transfer on $(P_2, R_{2, \alpha})$ yields **no** conclusion for the original full-length remainder $R_2 = P_2 - T_2$.
4. **Prime permutations are deferred to Phase 80:** Only the natural prime sum $P_b = \sum_p \frac{1}{p b^p}$ and its fixed-position block decompositions are treated here; consecutive continuing-reciprocal sums $U_b$ under intra-class permutations belong to Phase 80 ([design](../../../docs/prime-representations.md#change-only-the-order)).

---

## 1. Exact remainder decomposition, series passage, and indexing conventions

### 1.1 Canonical expansions, $0$-based orbit indices, and $1$-based fractional places

Fix an integer radix $b \ge 2$. Every real number $x \in \mathbb{R}$ admits a unique **canonical base-$b$ expansion**
$$
x = \lfloor x \rfloor + \sum_{i = 1}^{\infty} d_i(x) \, b^{-i}, \qquad d_i(x) \in \Sigma_b = \{0, 1, \dots, b - 1\},
$$
not terminating in an infinite run $(b - 1)^\infty$ ([research objectives](../../../docs/research-objectives.md#definitions)). For a word $w = w_1 \cdots w_L \in \Sigma_b^L$ ($L \ge 1$), write $\mathrm{val}_b(w) := \sum_{r=1}^L w_r b^{L - r} \in \{0, \dots, b^L - 1\}$ and define the half-open $b$-adic cylinder
$$
I_w := \bigl[\mathrm{val}_b(w) \, b^{-L},\; \bigl(\mathrm{val}_b(w) + 1\bigr) \, b^{-L}\bigr) \subseteq [0, 1), \qquad |I_w| = b^{-L}.
$$

#### Lemma 1.1 (Unconditional alignment of $0$-based orbit hits and $1$-based canonical digits)
*Evidence label: `Paper proof`.*

For **every** real number $x \in \mathbb{R}$ (including $b$-adic rationals), every $0$-based orbit index $n \in \mathbb{N}$, and every word $w = w_1 \cdots w_L \in \Sigma_b^L$ ($L \ge 1$):
1. Putting $i := n + 1 \in \mathbb{Z}_{\ge 1}$, scaling $x$ by $b^n = b^{i - 1}$ gives $\{b^n x\} = \sum_{r = 1}^{\infty} d_{n + r}(x) \, b^{-r}$.
2. We have $\{b^n x\} \in I_w$ if and only if $\bigl(d_{n+1}(x), \dots, d_{n+L}(x)\bigr) = (w_1, \dots, w_L)$. Consequently, the prefix word frequency
   $$
   f_N(x; w) := \frac{1}{N} \#\bigl\{0 \le n < N : d_{n+1}(x) \cdots d_{n+L}(x) = w\bigr\}
   $$
   coincides identically at every cutoff $N \ge 1$ with the half-open cylinder frequency $f_N(x; I_w) := \frac{1}{N} \#\{0 \le n < N : \{b^n x\} \in I_w\}$.

*Proof.* Because $(d_m(x))_{m \ge 1}$ does not end in $(b - 1)^\infty$, for every $M \ge 0$ there exists $m > M$ with $d_m(x) \le b - 2$, whence
$$
0 \le y_M := \sum_{r = 1}^{\infty} d_{M + r}(x) \, b^{-r} \le \sum_{r = 1}^{\infty} (b - 1) b^{-r} - b^{-(m - M)} = 1 - b^{-(m - M)} < 1.
$$
At $M = n$, $b^n x = b^n \lfloor x \rfloor + \sum_{s = 1}^{n} d_s(x) b^{n - s} + y_n$ has integer first two parts and $y_n \in [0, 1)$, so $\{b^n x\} = y_n$. Decomposition at $M = n + L$ gives $\{b^n x\} = b^{-L} \bigl(\mathrm{val}_b(d_{n+1}(x)\cdots d_{n+L}(x)) + y_{n+L}\bigr)$ with $y_{n+L} \in [0, 1)$, so $\lfloor b^L \{b^n x\} \rfloor = \mathrm{val}_b(d_{n+1}(x)\cdots d_{n+L}(x))$, which is equivalent to (2). $\square$

---

### 1.2 Finite partial-sum remainder identity vs. passage to the infinite series

For each prime $p$, recall the $1$-based fractional-place intervals of $B_b(p) \, b^{-e_b(p)}$ in $T_b$:
$$
a_b(p) := p + k_b(p), \qquad e_b(p) := p + 2 k_b(p) - 1, \qquad
I_b(p) := [a_b(p),\, e_b(p)] \cap \mathbb{Z}, \qquad
\widetilde{I}_b(p) := [a_b(p) - 1,\, e_b(p)] \cap \mathbb{Z}.
$$
As proved in [`GF-591`](../../phase78/Primes/README.md#lemma-31-carry-bound-outside-left-extended-blocks-with-strictness-at-b--2), the one-place left carry buffer $a_b(p) - 1$ in $\widetilde{I}_b(p)$ is **sharp**: overlapping twin primes carry into unplaced sites $i = a_b(p) - 1 \notin \bigcup_q I_b(q)$, forcing $d_{21}(T_2) = 1$ ($21 = a_2(17) - 1$), $d_{32}(T_3) = 1$ ($32 = a_3(29) - 1$), and $d_{10011}(T_{10}) = 1$ ($10011 = a_{10}(10007) - 1$).

#### Proposition 1.2 (Exact remainder decomposition: finite rational core, infinite-series passage, and prime-base exceptional shift)
*Evidence label: `Lean-supported paper proof` (finite identity (1) is `Kernel-verified` as `NormalityChecker.Phase78PrimeBlocks.discarded_tail_partial_sum_eq`; infinite-series convergence and orbit-shift invariance (2)–(3) are `Paper proof`; partial sums across $b \in \{2,3,4,5,6,7,10\}$ and $2 \le X \le 100$ checked in Check 1 of [`check_tails_transfer.py`](check_tails_transfer.py)).*

Fix an integer base $b \ge 2$. For each prime $p \nmid b$, define the rational single-prime tail term
$$
r_b(p) := \frac{b^{2 k_b(p) - 1} \bmod p}{p \, b^{p + 2 k_b(p) - 1}}.
$$
1. **Finite partial-sum identity over $\mathbb{Q}$ (`discarded_tail_partial_sum_eq`):** For every finite set $P \subset \mathbb{N}$ of primes,
   $$
   \sum_{p \in P} \frac{1}{p \, b^p} - \sum_{p \in P} \frac{B_b(p)}{b^{p + 2 k_b(p) - 1}}
   = \mathbf{1}_{b\text{ prime} \land b \in P} \cdot b^{-(b + 1)} + \sum_{\substack{p \in P \\ p \nmid b}} r_b(p). \tag{1.1}
   $$
   Termwise:
   - If $b$ is prime and $p = b$, then $k_b(b) = 2$, $e_b(b) = b + 3$, $B_b(b) = b^2 \bmod b^2 = 0$, and $\frac{1}{b \cdot b^b} - 0 = b^{-(b+1)}$ sits at fractional place $b + 1 = a_b(b) - 1 \in \widetilde{I}_b(b)$.
   - If $b$ is composite and $p \mid b$, then $2 \le p \le b/2 < b$, so $k_b(p) = 1$, $B_b(p) = b/p$, and $\frac{1}{p b^p} - \frac{b/p}{b^{p+1}} = 0$.
   - If $p \nmid b$, then $p$ is not a power of $b$, so $b^{k_b(p)-1} < p < b^{k_b(p)}$, $B_b(p) = \lfloor b^{2 k_b(p) - 1} / p \rfloor \in [b^{k_b(p)-1}, b^{k_b(p)} - 1]$, $1 \le (b^{2 k_b(p) - 1} \bmod p) \le p - 1$, and
     $$
     \frac{1}{p} b^{-e_b(p)} \le r_b(p) \le \left(1 - \frac{1}{p}\right) b^{-e_b(p)} < b^{-e_b(p)} \le b^{-(p + 1)}.
     $$
2. **Passage to the infinite series in $\mathbb{R}$:** Each of $P_b = \sum_p \frac{1}{p b^p}$, $T_b = \sum_p B_b(p) b^{-e_b(p)}$, and $R_b^{\mathrm{sub}} := \sum_{p \nmid b} r_b(p)$ is a series of nonnegative terms bounded termwise by $b^{-p}$ (since $\frac{1}{p b^p} \le \frac{1}{2} b^{-p}$, $\frac{B_b(p)}{b^{e_b(p)}} = \frac{B_b(p)}{b^{k_b(p)}} b^{-(p + k_b(p) - 1)} < b^{-p}$, and $r_b(p) < b^{-(p+1)}$). For every integer cutoff $X \ge b$, the omitted tails over primes $p > X$ satisfy the explicit geometric bounds
   $$
   0 < \sum_{p > X} \frac{1}{p \, b^p} < \frac{b^{-X}}{(X + 1)(b - 1)}, \qquad
   0 < \sum_{p > X} \frac{B_b(p)}{b^{e_b(p)}} < \frac{b^{-X}}{b - 1}, \qquad
   0 < \sum_{\substack{p > X \\ p \nmid b}} r_b(p) < \frac{b^{-(X + 1)}}{b - 1}.
   $$
   Applying (1.1) to $P_X := \{p \le X : p\text{ prime}\}$ and letting $X \to \infty$ in $\mathbb{R}$ yields
   $$
   R_b = P_b - T_b = \mathbf{1}_{b\text{ prime}} \cdot b^{-(b + 1)} + R_b^{\mathrm{sub}}
   = \mathbf{1}_{b\text{ prime}} \cdot b^{-(b + 1)} + \sum_{p \nmid b} \frac{b^{2 k_b(p) - 1} \bmod p}{p \, b^{p + 2 k_b(p) - 1}}. \tag{1.2}
   $$
3. **Exact status of the prime-base exceptional term under orbit shifts:**
   - Because $\mathbf{1}_{b\text{ prime}} b^{-(b+1)}$ is part of $R_b$ while $B_b(b) = 0$ in $T_b$, the difference $P_b - R_b = T_b = \sum_p B_b(p) b^{-e_b(p)}$ holds **identically at every orbit step $n \ge 0$** (even for $0 \le n \le b$).
   - Comparing $R_b$ against the purely sub-block series $R_b^{\mathrm{sub}}$ when $b$ is prime: for $0 \le n \le b$, $b^n(R_b - R_b^{\mathrm{sub}}) = b^{-(b + 1 - n)} \in [b^{-(b+1)}, b^{-1}] \subset (0, 1)$, so $\{b^n R_b\} \ne \{b^n R_b^{\mathrm{sub}}\}$; whereas for **every $n \ge b + 1$**, $b^n b^{-(b+1)} = b^{n - b - 1} \in \mathbb{Z}$, so $\{b^n R_b\} = \{b^n R_b^{\mathrm{sub}}\}$ identically. Thus $R_b$ and $R_b^{\mathrm{sub}}$ have identical canonical digits after place $b + 1$, identical limiting/lower/upper word frequencies, identical limit measures, and identical base-$b$ normality status.

*Proof.* Statement (1) is the exported `Kernel-verified` theorem `NormalityChecker.Phase78PrimeBlocks.discarded_tail_partial_sum_eq` together with `blockVal_dichotomy` in [`Phase78PrimeBlocks.lean`](../../../NormalityChecker/Phase78PrimeBlocks.lean) (noting that a prime $p \nmid b$ cannot equal a power $b^j$, formalized there as the file-private helper `prime_ne_pow`). For the `Paper proof` deductions (2) and (3): in (2), $\sum_{p > X} b^{-p} \le \sum_{m = X + 1}^{\infty} b^{-m} = \frac{b^{-X}}{b - 1}$ gives all three tail majorants (with infinitely many primes $p > X$ not dividing $b$ supplying strict positivity), so $P_{b, P_X} \to P_b$, $T_{b, P_X} \to T_b$, and $\sum_{p \le X, p \nmid b} r_b(p) \to R_b^{\mathrm{sub}}$ in $\mathbb{R}$, and linearity of limits yields (1.2); statement (3) follows immediately from $\{t + m\} = \{t\}$ for $m \in \mathbb{Z}$ and $\{t + \delta\} \ne \{t\}$ for $\delta \in (0, 1)$. $\square$

---

## 2. Abstract ergodic restriction lemma and digit-selected negative controls

We work on the compact metrizable circle $\mathbb{T} := \mathbb{R}/\mathbb{Z}$ equipped with normalized Haar/Lebesgue measure $\lambda_{\mathbb{T}}$, circle metric $d_{\mathbb{T}}(z_1, z_2) := \min_{k \in \mathbb{Z}} |z_1 - z_2 - k|$, canonical bijection $\pi : [0, 1) \to \mathbb{T}$, $\pi(t) := t \bmod 1$, and **continuous** endomorphism
$$
T_b : \mathbb{T} \to \mathbb{T}, \qquad T_b(z) := b z \bmod 1.
$$
Working on $\mathbb{T}$ avoids the $b - 1$ Euclidean jump discontinuities of $t \mapsto \{b t\}$ on $[0, 1)$ when pushing weak-* limits through $T_b$, after which the Portmanteau theorem returns uniform interval convergence on $[0, 1)$.

For any subset $A \subseteq \mathbb{N}$ and integer $N \ge 1$, put
$$
A_N := A \cap \{0, 1, \dots, N - 1\}, \qquad
\underline{d}(A) := \liminf_{N \to \infty} \frac{|A_N|}{N}, \qquad
B_N(A) := \#\bigl\{0 \le n < N : \mathbf{1}_A(n) \ne \mathbf{1}_A(n + 1)\bigr\}.
$$

### Theorem 2.1 (Abstract ergodic restriction lemma under $o(N)$ boundary counts)
*Evidence label: `Paper proof` (elementary ergodic-theoretic restriction lemma; see §5.3 for exact comparison with Walters 1982, Billingsley 1999, Kamae 1973, and Furstenberg 1967).*

Fix an integer base $b \ge 2$. Let $x \in \mathbb{R}$ be normal in base $b$ (equivalently, setting $x_0 := \pi(\{x\}) \in \mathbb{T}$ so $T_b^n(x_0) = \pi(\{b^n x\})$, the full empirical orbit measures $\nu_N := \frac{1}{N} \sum_{n=0}^{N-1} \delta_{T_b^n(x_0)} \in \mathcal{P}(\mathbb{T})$ converge weakly-* to $\lambda_{\mathbb{T}}$ as $N \to \infty$). Let $A \subseteq \mathbb{N}$ be **any** set of starts (possibly even depending on $x$) satisfying:
1. **Positive lower density:** $\underline{d}(A) > 0$ (so there exists $N_0 \ge 1$ with $|A_N| > 0$ for all $N \ge N_0$); and
2. **Negligible boundaries:** $B_N(A) = o(N)$ as $N \to \infty$.

For each $N \ge N_0$, define the normalized restricted orbit measures on $\mathbb{T}$ and $[0, 1)$ by
$$
\tilde{\mu}_{N, A} := \frac{1}{|A_N|} \sum_{n \in A_N} \delta_{T_b^n(x_0)} \in \mathcal{P}(\mathbb{T}), \qquad
\mu_{N, A} := \frac{1}{|A_N|} \sum_{n \in A_N} \delta_{\{b^n x\}} \in \mathcal{P}\bigl([0, 1)\bigr).
$$
Then as $N \to \infty$ along the **entire** sequence of integers:
1. $\tilde{\mu}_{N, A} \Rightarrow \lambda_{\mathbb{T}}$ weakly-* in $\mathcal{P}(\mathbb{T})$;
2. For every half-open interval $[u, v) \subseteq [0, 1)$ ($0 \le u < v \le 1$), $\lim_{N \to \infty} \mu_{N, A}([u, v)) = v - u$, and in fact convergence is **uniform** over all subintervals of $[0, 1)$:
   $$
   \lim_{N \to \infty} \sup_{0 \le u < v \le 1} \bigl|\mu_{N, A}\bigl([u, v)\bigr) - (v - u)\bigr| = 0. \tag{2.1}
   $$

*Proof.*
**Step 1 (Subsequence criterion and extraction of both pieces).** Because $\mathbb{T}$ is a compact metric space, $\mathcal{P}(\mathbb{T})$ is sequentially compact and metrizable in the weak-* topology (Prohorov's theorem; Billingsley 1999, Theorem 5.1, p. 59). To establish $\tilde{\mu}_{N, A} \Rightarrow \lambda_{\mathbb{T}}$ as $N \to \infty$, it suffices to show that every strictly increasing subsequence of integers $\ge N_0$ admits a further subsequence $(M_j)_{j \ge 1}$ along which $\tilde{\mu}_{M_j, A} \Rightarrow \lambda_{\mathbb{T}}$.

Given any subsequence, put $w_N := |A_N|/N \in (0, 1]$ and $A_N^c := \{0, \dots, N - 1\} \setminus A_N$. Passing to a further subsequence $(M_j)_{j \ge 1}$, we may assume simultaneously that:
$$
w_{M_j} = \frac{|A_{M_j}|}{M_j} \to w \in \bigl[\underline{d}(A),\, 1\bigr] \quad (\text{so } w > 0), \qquad
\tilde{\mu}_{M_j, A} \Rightarrow \mu_A \in \mathcal{P}(\mathbb{T}).
$$

**Step 2 (Handling complementary mass $1 - w = 0$ vs. $1 - w > 0$).**
- *Case 2a (Complementary mass tends to zero: $w = 1$, i.e., $|A_{M_j}^c| / M_j = 1 - w_{M_j} \to 0$).* Here $|A_{M_j}^c|$ may be $o(M_j)$ or even $0$, so we do **not** normalize by $|A_{M_j}^c|$. Instead, for every continuous test function $f \in C(\mathbb{T})$,
  $$
  \int_{\mathbb{T}} f \, d\nu_{M_j}
  = w_{M_j} \int_{\mathbb{T}} f \, d\tilde{\mu}_{M_j, A} + \frac{1}{M_j} \sum_{n \in A_{M_j}^c} f\bigl(T_b^n(x_0)\bigr),
  $$
  where the second term is bounded in absolute value by $\frac{|A_{M_j}^c|}{M_j} \|f\|_\infty = (1 - w_{M_j}) \|f\|_\infty \to 0$. Letting $j \to \infty$ gives $\int_{\mathbb{T}} f \, d\lambda_{\mathbb{T}} = 1 \cdot \int_{\mathbb{T}} f \, d\mu_A + 0$ for all $f \in C(\mathbb{T})$, whence $\mu_A = \lambda_{\mathbb{T}}$ directly.
- *Case 2b (Positive complementary mass: $0 < w < 1$, so $1 - w > 0$).* For all sufficiently large $j$, $|A_{M_j}^c| = (1 - w_{M_j}) M_j \ge \frac{1 - w}{2} M_j > 0$, so the normalized complementary measure
  $$
  \tilde{\mu}_{M_j, A^c} := \frac{1}{|A_{M_j}^c|} \sum_{n \in A_{M_j}^c} \delta_{T_b^n(x_0)} \in \mathcal{P}(\mathbb{T})
  $$
  is well-defined. Passing to a further subsequence (still denoted $M_j$), $\tilde{\mu}_{M_j, A^c} \Rightarrow \mu_{A^c} \in \mathcal{P}(\mathbb{T})$. Passing to the weak-* limit in $\nu_{M_j} = w_{M_j} \tilde{\mu}_{M_j, A} + (1 - w_{M_j}) \tilde{\mu}_{M_j, A^c}$ yields the convex decomposition
  $$
  \lambda_{\mathbb{T}} = w \, \mu_A + (1 - w) \, \mu_{A^c}, \qquad w \in (0, 1). \tag{2.2}
  $$

**Step 3 ($T_b$-invariance via $o(N)$ endpoints).** Let $S \subseteq \mathbb{N}$ be any subset with $B_N(S) = o(N)$ along $(M_j)$ such that $|S_{M_j}|/M_j \to \sigma > 0$ and $\tilde{\mu}_{M_j, S} \Rightarrow \mu_S \in \mathcal{P}(\mathbb{T})$. (Since $\mathbf{1}_{A^c}(n) \ne \mathbf{1}_{A^c}(n+1) \iff \mathbf{1}_A(n) \ne \mathbf{1}_A(n+1)$, we have $B_N(A^c) = B_N(A) = o(N)$; thus in Case 2b this applies to **both** $S = A$ with $\sigma = w > 0$ and $S = A^c$ with $\sigma = 1 - w > 0$.) For any $f \in C(\mathbb{T})$, re-indexing $m = n + 1$ in the first sum gives the exact telescoping identity
$$
\begin{aligned}
\sum_{n \in S_{M_j}} f\bigl(T_b^{n+1}(x_0)\bigr) - \sum_{n \in S_{M_j}} f\bigl(T_b^n(x_0)\bigr)
&= \sum_{n = 0}^{M_j - 1} \mathbf{1}_S(n) \, f\bigl(T_b^{n+1}(x_0)\bigr) - \sum_{m = 0}^{M_j - 1} \mathbf{1}_S(m) \, f\bigl(T_b^m(x_0)\bigr) \\
&= \sum_{m = 1}^{M_j - 1} \bigl(\mathbf{1}_S(m - 1) - \mathbf{1}_S(m)\bigr) f\bigl(T_b^m(x_0)\bigr)
   + \mathbf{1}_S(M_j - 1) f\bigl(T_b^{M_j}(x_0)\bigr) - \mathbf{1}_S(0) f(x_0).
\end{aligned}
$$
In the interior sum, $|\mathbf{1}_S(m - 1) - \mathbf{1}_S(m)| = 1$ holds for at most $B_{M_j - 1}(S) \le B_{M_j}(S)$ indices $m \in \{1, \dots, M_j - 1\}$ (and is $0$ otherwise), while the two outer endpoint terms contribute at most $2 \|f\|_\infty$. Dividing by $|S_{M_j}|$ yields
$$
\left| \int_{\mathbb{T}} (f \circ T_b) \, d\tilde{\mu}_{M_j, S} - \int_{\mathbb{T}} f \, d\tilde{\mu}_{M_j, S} \right|
\le \frac{B_{M_j}(S) + 2}{|S_{M_j}|} \, \|f\|_\infty
= \frac{B_{M_j}(S)/M_j + 2/M_j}{|S_{M_j}|/M_j} \, \|f\|_\infty \;\xrightarrow{j \to \infty}\; 0.
$$
Because $T_b : \mathbb{T} \to \mathbb{T}$ is continuous, $f \circ T_b \in C(\mathbb{T})$. Passing to the weak-* limit gives $\int_{\mathbb{T}} (f \circ T_b) \, d\mu_S = \int_{\mathbb{T}} f \, d\mu_S$ for all $f \in C(\mathbb{T})$, so $(T_b)_* \mu_S = \mu_S$ by Riesz–Markov–Kakutani uniqueness. Hence in Case 2b, both $\mu_A$ and $\mu_{A^c}$ are $T_b$-invariant Borel probability measures on $\mathbb{T}$.

**Step 4 (Ergodicity and extremality of $\lambda_{\mathbb{T}}$ under non-invertible $T_b$).** In Case 2b, (2.2) implies $0 \le \mu_A(E) \le \frac{1}{w} \lambda_{\mathbb{T}}(E)$ for every Borel set $E \subseteq \mathbb{T}$, so $\mu_A \ll \lambda_{\mathbb{T}}$ with bounded Radon–Nikodym derivative $h := \frac{d\mu_A}{d\lambda_{\mathbb{T}}} \in L^\infty(\mathbb{T}, \lambda_{\mathbb{T}}) \subseteq L^2(\mathbb{T}, \lambda_{\mathbb{T}})$ ($0 \le h \le 1/w$). To handle the $b$-to-$1$ non-invertibility of $T_b$ cleanly without gaps:
- For every Borel set $E \subseteq \mathbb{T}$, $T_b$-invariance of $\mu_A$ and $\lambda_{\mathbb{T}}$ gives
  $$
  \int_{T_b^{-1}(E)} h \, d\lambda_{\mathbb{T}} = \mu_A\bigl(T_b^{-1}(E)\bigr) = \mu_A(E) = \int_E h \, d\lambda_{\mathbb{T}} = \int_{T_b^{-1}(E)} (h \circ T_b) \, d\lambda_{\mathbb{T}}.
  $$
  Thus $h \circ T_b = \mathbb{E}_{\lambda_{\mathbb{T}}}\bigl[h \mid T_b^{-1}(\mathcal{B}(\mathbb{T}))\bigr]$ is the $L^2(\lambda_{\mathbb{T}})$-orthogonal projection of $h$ onto $L^2\bigl(\mathbb{T}, T_b^{-1}(\mathcal{B}(\mathbb{T})), \lambda_{\mathbb{T}}\bigr)$, so $\|h\|_2^2 = \|h \circ T_b\|_2^2 + \|h - h \circ T_b\|_2^2$.
- Simultaneously, $(T_b)_* \lambda_{\mathbb{T}} = \lambda_{\mathbb{T}}$ makes composition with $T_b$ an $L^2(\lambda_{\mathbb{T}})$-isometry: $\|h \circ T_b\|_2^2 = \int_{\mathbb{T}} (h^2 \circ T_b) \, d\lambda_{\mathbb{T}} = \int_{\mathbb{T}} h^2 \, d\lambda_{\mathbb{T}} = \|h\|_2^2$. Subtracting $\|h\|_2^2$ gives $\|h - h \circ T_b\|_2 = 0$, so **$h \circ T_b = h$ $\lambda_{\mathbb{T}}$-almost everywhere**.
- Expanding $h(z) = \sum_{k \in \mathbb{Z}} \hat{h}(k) e^{2\pi i k z}$ in $L^2(\mathbb{T}, \lambda_{\mathbb{T}})$, we have $(h \circ T_b)(z) = \sum_{k \in \mathbb{Z}} \hat{h}(k) e^{2\pi i (b k) z}$, so $h \circ T_b = h$ forces $\hat{h}(b^r k) = \hat{h}(k)$ for every $k \in \mathbb{Z}$ and every $r \ge 1$. For $k \ne 0$, $|b^r k| \to \infty$ as $r \to \infty$ (since $b \ge 2$), while $\sum_{m \in \mathbb{Z}} |\hat{h}(m)|^2 = \|h\|_2^2 < \infty$ forces $\hat{h}(b^r k) \to 0$; hence $\hat{h}(k) = 0$ for all $k \ne 0$. (Equivalently, $\lambda_{\mathbb{T}}$ is $T_b$-ergodic — Walters 1982, Theorem 1.10, pp. 30–31 — and therefore an extreme point of $\mathcal{M}(\mathbb{T}, T_b)$ — Walters 1982, Theorem 6.10(iii), pp. 152–153.)

Thus $h = \hat{h}(0) = \int_{\mathbb{T}} h \, d\lambda_{\mathbb{T}} = \mu_A(\mathbb{T}) = 1$ $\lambda_{\mathbb{T}}$-a.e., proving $\mu_A = \lambda_{\mathbb{T}}$ in Case 2b as well. This proves (1).

**Step 5 (Uniform interval convergence on $[0, 1)$, including endpoints $0$ and $1$).** For any $0 \le u < v \le 1$, $\mu_{N, A}([u, v)) = \tilde{\mu}_{N, A}(\pi([u, v)))$ because $\pi : [0, 1) \to \mathbb{T}$ is a bijection. If $v - u = 1$, $\pi([0, 1)) = \mathbb{T}$ gives $\mu_{N, A}([0, 1)) = 1$. If $v - u < 1$, the topological boundary $\partial_{\mathbb{T}} \pi([u, v))$ in $\mathbb{T}$ consists of the two points $\{\pi(u), \pi(v \bmod 1)\}$ (even when $u = 0$ or $v = 1$, where $\pi(0) = \pi(1 \bmod 1) = 0 \in \mathbb{T}$), so $\lambda_{\mathbb{T}}(\partial_{\mathbb{T}} \pi([u, v))) = 0$. By the Portmanteau theorem on $\mathbb{T}$ (Billingsley 1999, Theorem 2.1, p. 16), $\mu_{N, A}([u, v)) \to \lambda_{\mathbb{T}}(\pi([u, v))) = v - u$ pointwise for all $0 \le u < v \le 1$.

To upgrade pointwise convergence to uniform convergence (2.1), fix $\varepsilon > 0$ and choose an integer $K > 2/\varepsilon$. There are only $\binom{K + 1}{2} < \infty$ grid intervals $I_{a, c} := [a/K, c/K)$ ($0 \le a < c \le K$), so there exists $N_1 \ge N_0$ such that $|\mu_{N, A}(I_{a, c}) - \frac{c - a}{K}| < \varepsilon / 2$ simultaneously for all $0 \le a < c \le K$ and all $N \ge N_1$ (with $\mu_{N, A}(\emptyset) = 0$ for $a = c$). For any $0 \le u < v \le 1$, setting $a_+ := \lfloor K u \rfloor$, $c_+ := \lceil K v \rceil$, $a_- := \lceil K u \rceil$, $c_- := \lfloor K v \rfloor$ gives $I_{a_-, c_-} \subseteq [u, v) \subseteq I_{a_+, c_+}$ (taking $I_{a_-, c_-} := \emptyset$ when $a_- \ge c_-$) with $\frac{c_+ - a_+}{K} - (v - u) < \frac{2}{K} < \varepsilon$ and $(v - u) - \frac{\max(0, c_- - a_-)}{K} < \frac{2}{K} < \varepsilon$. Monotonicity of $\mu_{N, A}$ gives $|\mu_{N, A}([u, v)) - (v - u)| < \frac{3}{2} \varepsilon$ for all $0 \le u < v \le 1$ and all $N \ge N_1$. $\square$

---

### Proposition 2.2 (Negative controls: digit-selected and strictly isolated starts violate $B_N(A) = o(N)$ and fail convergence to Lebesgue)
*Evidence label: `Paper proof` (finite periodic de Bruijn counterparts certified exactly in Check 5a of [`check_tails_transfer.py`](check_tails_transfer.py)).*

Fix an integer base $b \ge 2$ and any base-$b$ normal number $x \in \mathbb{R}$.
1. **Single-digit selection:** Let $A_{\mathrm{dig}} := \{n \in \mathbb{N} : d_{n+1}(x) = 0\}$. Then:
   - $\lim_{N \to \infty} \frac{|(A_{\mathrm{dig}})_N|}{N} = \frac{1}{b} > 0$;
   - $\lim_{N \to \infty} \frac{B_N(A_{\mathrm{dig}})}{N} = \frac{2(b - 1)}{b^2} > 0$, violating $B_N(A) = o(N)$;
   - $\mu_{N, A_{\mathrm{dig}}} \Rightarrow b \, \lambda|_{[0, 1/b)} \ne \lambda$ (putting mass $1$ on $[0, 1/b)$ and mass $0$ on $[1/b, 1)$), while its $T_b$-pushforward satisfies $(T_b)_* \tilde{\mu}_{N, A_{\mathrm{dig}}} \Rightarrow \lambda_{\mathbb{T}} \ne \pi_*(b \, \lambda|_{[0, 1/b)})$, so the limit measure is **not $T_b$-invariant** and does **not** equal Lebesgue measure.
2. **Strictly isolated two-digit selection:** Let $A_{\mathrm{iso}} := \{n \in \mathbb{N} : d_{n+1}(x) = 0 \text{ and } d_{n+2}(x) = 1\}$. Then $A_{\mathrm{iso}} \cap (A_{\mathrm{iso}} + 1) = \emptyset$ (every selected start is an isolated singleton), $\lim_{N \to \infty} \frac{|(A_{\mathrm{iso}})_N|}{N} = \frac{1}{b^2} > 0$, $\lim_{N \to \infty} \frac{B_N(A_{\mathrm{iso}})}{N} = \frac{2}{b^2} > 0$, and $\mu_{N, A_{\mathrm{iso}}} \Rightarrow b^2 \, \lambda|_{[1/b^2, 2/b^2)} \ne \lambda$ (supported exclusively on $I_{01}$).

*Proof.*
(1) By $1$-normality of $x$, $|(A_{\mathrm{dig}})_N|/N = f_N(x; 0) \to 1/b$. A boundary transition $\mathbf{1}_{A_{\mathrm{dig}}}(n) \ne \mathbf{1}_{A_{\mathrm{dig}}}(n + 1)$ occurs if and only if $(d_{n+1}(x), d_{n+2}(x))$ belongs to $\{0\} \times \{1, \dots, b - 1\}$ or $\{1, \dots, b - 1\} \times \{0\}$, a set of $2(b - 1)$ two-digit words; by $2$-normality of $x$, $B_N(A_{\mathrm{dig}})/N \to 2(b - 1) b^{-2} > 0$. For every word $w = w_1 \cdots w_L \in \Sigma_b^L$, Lemma 1.1 gives $\mu_{N, A_{\mathrm{dig}}}(I_w) = 0$ if $w_1 \ne 0$, and $\mu_{N, A_{\mathrm{dig}}}(I_{0 w_2 \cdots w_L}) = \frac{f_N(x; 0 w_2 \cdots w_L)}{f_N(x; 0)} \to \frac{b^{-L}}{b^{-1}} = b^{-(L - 1)} = (b \, \lambda|_{[0, 1/b)})(I_w)$. Under $T_b$, $\{b^{n+1} x\} \in I_w$ with $n \in A_{\mathrm{dig}}$ means $d_{n+1}(x)\cdots d_{n+L+1}(x) = 0 w_1 \cdots w_L$, which has normalized frequency $\frac{b^{-(L+1)}}{b^{-1}} = b^{-L} = \lambda(I_w)$.

(2) Since $0 \ne 1$, $n \in A_{\mathrm{iso}} \implies d_{n+2}(x) = 1 \ne 0 \implies n + 1 \notin A_{\mathrm{iso}}$. Hence every element $n \in A_{\mathrm{iso}}$ with $1 \le n < N$ contributes exactly two transitions ($(n-1, n)$ and $(n, n+1)$), so $B_N(A_{\mathrm{iso}}) = 2 |(A_{\mathrm{iso}})_N| + O(1)$ and $B_N(A_{\mathrm{iso}})/N \to 2/b^2$. For $w = w_1 w_2 \cdots w_L$ ($L \ge 2$), $\mu_{N, A_{\mathrm{iso}}}(I_w) \to b^{-(L-2)}$ if $(w_1, w_2) = (0, 1)$ and $0$ otherwise. $\square$

---

## 3. Margin trimming, cut-at-zero circular coupling, and uniform discrepancy

### 3.1 Uncovered intervals, two-sided margin trimming, and the final incomplete interval

Recall from §1.2 that $\widetilde{U}(b) := \bigcup_{p} \widetilde{I}_b(p) \subset \mathbb{Z}_{\ge 1}$, where $\widetilde{I}_b(p) = [a_b(p) - 1, e_b(p)] = [p + k_b(p) - 1, p + 2 k_b(p) - 1]$ retains the sharp $1$-place left carry buffer. Set
$$
G(b) := \mathbb{Z}_{\ge 1} \setminus \widetilde{U}(b), \qquad
\widetilde{U}_N(b) := \widetilde{U}(b) \cap \{1, \dots, N\}, \qquad
G_N(b) := G(b) \cap \{1, \dots, N\} = \{1, \dots, N\} \setminus \widetilde{U}_N(b),
$$
and define the true uncovered lower density
$$
\underline{\delta}_b^{\mathrm{uncov}} := \liminf_{N \to \infty} \frac{|G_N(b)|}{N} = \liminf_{N \to \infty} \frac{N - |\widetilde{U}_N(b)|}{N}.
$$
Because infinitely many primes exist and $a_b(p) - 1 \in \widetilde{U}(b)$ for each prime $p$, $G(b) = \bigsqcup_{t \ge 1} [u_t, v_t]$ decomposes uniquely into maximal **finite** contiguous integer intervals $[u_t, v_t]$ ($1 \le u_1 \le v_1 < u_2 - 1 \le \cdots$). For each fixed integer margin $m \ge 1$, define the **$m$-trimmed uncovered place set** (removing $m$ sites from **both** ends of every maximal uncovered interval $[u_t, v_t]$, discarding intervals of length $< 2m + 1$) and the corresponding **fixed ($N$-independent) $0$-based orbit-start set**:
$$
G^{(m)}(b) := \bigsqcup_{t \,:\, v_t - u_t \ge 2m} [u_t + m,\, v_t - m]
= \bigl\{i \in \mathbb{Z}_{\ge m + 1} : [i - m,\, i + m] \cap \widetilde{U}(b) = \emptyset\bigr\},
$$
$$
A_m(b) := \bigl\{n \in \mathbb{N} : n + 1 \in G^{(m)}(b)\bigr\}
= \bigl\{n \in \mathbb{Z}_{\ge m} : [n + 1 - m,\, n + 1 + m] \cap \widetilde{U}(b) = \emptyset\bigr\}.
$$

#### Lemma 3.1 (Margin trimming via `uncovered_zero_run_card_ge`, final incomplete interval accounting, boundary bound, and circular proximity)
*Evidence label: `Lean-supported paper proof` (reusing `Phase78PrimeBlocks.uncovered_zero_run_card_ge` and `finite_shifted_carry_lt_inv_base` from [`Phase78PrimeBlocks.lean`](../../../NormalityChecker/Phase78PrimeBlocks.lean), with PNT for $\underline{\delta}_b^{\mathrm{uncov}} \ge \delta_b$; verified across $2564$ triples $(b, N, m)$ in Check 2 and Check 3 of [`check_tails_transfer.py`](check_tails_transfer.py)).*

Fix an integer base $b \ge 2$ and an integer margin $m \ge 1$, and put $G_N^{(m)}(b) := G^{(m)}(b) \cap \{1, \dots, N\}$ (so $|(A_m(b))_N| = |G_N^{(m)}(b)|$). Then for **every** integer prefix $N \ge 1$:
1. **Exact reuse of `uncovered_zero_run_card_ge` and final incomplete interval bound:** No prime $p > N$ intersects $\{1, \dots, N\}$ ($\min \widetilde{I}_b(p) = p + k_b(p) - 1 \ge p > N$), so $\widetilde{U}_N(b) = \bigcup_{p \le N} (\widetilde{I}_b(p) \cap [1, N])$ is a union of at most $\pi(N)$ closed intervals. Define the interior window set of `uncovered_zero_run_card_ge` at window length $L_{\mathrm{win}} := 2m + 1$:
   $$
   H_{N, 2m + 1} := \bigl\{i \in [1, N] : [i,\, i + 2m] \subseteq [1, N] \setminus \widetilde{U}_N(b)\bigr\}.
   $$
   The shift $i \mapsto j := i + m$ injects $H_{N, 2m + 1}$ into $G_N^{(m)}(b)$, with image $G_N^{(m)}(b) \cap [1, N - m]$, so the **final incomplete interval** near $N$ accounts for the exact difference $0 \le |G_N^{(m)}(b)| - |H_{N, 2m + 1}| \le m$ (attained if and only if an uncovered run $[u_t, v_t]$ satisfies $u_t \le N - 2m + 1$ and $v_t \ge N + m$; continuation $v_t \ge N + m$ alone is not sufficient when $u_t > N - 2m + 1$, as at $(b, N, m) = (2, 1, 1)$ where $[u_1, v_1] = [1, 2]$ gives $|G_1^{(1)}(2)| = |H_{1, 3}| = 0$), and `uncovered_zero_run_card_ge` gives
   $$
   N - |\widetilde{U}_N(b)| - 2m\bigl(\pi(N) + 1\bigr) \;\le\; |H_{N, 2m + 1}| \;\le\; \bigl|(A_m(b))_N\bigr| \;\le\; |G_N(b)| = N - |\widetilde{U}_N(b)|. \tag{3.1}
   $$
2. **Vanishing deleted fraction and uniform lower density across margins:** For every $N \ge 1$,
   $$
   0 \;\le\; \frac{|G_N(b)| - |(A_m(b))_N|}{N} \;\le\; \frac{2m\bigl(\pi(N) + 1\bigr)}{N} \;\xrightarrow{N \to \infty}\; 0, \qquad
   \underline{d}\bigl(A_m(b)\bigr) = \underline{\delta}_b^{\mathrm{uncov}} \ge \delta_b = \max\!\left(0,\, 1 - \frac{1}{\log b}\right). \tag{3.2}
   $$
3. **All-prefix $o(N)$ boundary count:** For every $N \ge 1$ and every $m \ge 1$,
   $$
   B_N\bigl(A_m(b)\bigr) \;\le\; 2\bigl(\pi(N) + 1\bigr) = o(N) \qquad (N \to \infty). \tag{3.3}
   $$
4. **Circular proximity on $A_m(b)$:** Put $\varepsilon_m := \frac{b^{-(m + 1)}}{b - 1} \le \frac{1}{4}$ ($\forall b \ge 2,\ \forall m \ge 1$). For every $n \in A_m(b)$, there exists an integer $M_n \in \mathbb{Z}$ and a real $\eta_{n+1} = \{b^n T_b\}$ such that
   $$
   b^n P_b - b^n R_b = b^n T_b = M_n + \eta_{n + 1}, \qquad
   0 \le \eta_{n + 1} < \varepsilon_m = \frac{b^{-(m + 1)}}{b - 1}, \qquad
   d_{\mathbb{T}}\bigl(\{b^n P_b\},\, \{b^n R_b\}\bigr) = \eta_{n + 1} < \varepsilon_m. \tag{3.4}
   $$

*Proof.*
(1) If $i \in H_{N, 2m+1}$, then $[i, i + 2m] \subseteq [1, N]$, so $j = i + m \in [m + 1, N - m] \subseteq [1, N]$, and because $\widetilde{U}_N(b) = \widetilde{U}(b) \cap [1, N]$, $[j - m, j + m] = [i, i + 2m]$ is disjoint from $\widetilde{U}_N(b)$ if and only if it is disjoint from the infinite union $\widetilde{U}(b)$. Hence $j \in G_N^{(m)}(b) \cap [1, N - m]$; conversely, any $j \in G_N^{(m)}(b) \cap [1, N - m]$ has $i = j - m \in H_{N, 2m+1}$. Thus $G_N^{(m)}(b) \setminus (H_{N, 2m+1} + m) = G_N^{(m)}(b) \cap [N - m + 1, N]$ has cardinality in $[0, m]$ (equal to $m$ when $u_t \le N - 2m + 1$ and $v_t \ge N + m$, as witnessed at $b = 10, N = 122, m = 2$ in Check 2 of [`check_tails_transfer.py`](check_tails_transfer.py)). Applying `Phase78PrimeBlocks.uncovered_zero_run_card_ge` with $L_{\mathrm{win}} = 2m + 1 \ge 1$ and the $r \le \pi(N)$ nonempty intervals $\widetilde{I}_b(p) \cap [1, N]$ ($p \le N$, together with dummy empty intervals if fewer than $\pi(N)$ are nonempty, or monotonicity in $r \le \pi(N)$) gives $N \le |H_{N, 2m+1}| + |\widetilde{U}_N(b)| + 2m(\pi(N) + 1)$, establishing (3.1).

(2) Dividing (3.1) by $N$ gives $0 \le \frac{|G_N(b)| - |(A_m(b))_N|}{N} \le \frac{2m(\pi(N) + 1)}{N}$. By [`GF-591`](../../phase78/Primes/README.md#lemma-32-exact-finite-union-versus-multiplicity-end-effect-and-uncovered-run-inequalities) Lemma 3.2(3), $|\widetilde{U}_N(b)| \le \frac{\vartheta(N)}{\log b} + 2\pi(N)$. By the Prime Number Theorem ($\vartheta(N) \sim N$ and $\pi(N) = o(N)$; Montgomery & Vaughan 2007, Theorem 6.9, p. 179), $\frac{2m(\pi(N)+1)}{N} \to 0$ and $\underline{d}(A_m(b)) = \underline{\delta}_b^{\mathrm{uncov}} \ge \max(0, 1 - 1/\log b) = \delta_b$.

(3) Write $A_m(b) = \bigsqcup_{t : v_t - u_t \ge 2m} [\tilde{u}_t, \tilde{v}_t]$ with $\tilde{u}_t := u_t + m - 1$ and $\tilde{v}_t := v_t - m - 1$ ($\tilde{u}_{t+1} - \tilde{v}_t \ge 2 + 2m \ge 4$). An index $0 \le n < N$ satisfies $\mathbf{1}_{A_m(b)}(n) \ne \mathbf{1}_{A_m(b)}(n + 1)$ only if either $n + 1 = \tilde{u}_t$ (so $u_t = \tilde{u}_t - m + 1 \le N$) or $n = \tilde{v}_t$ (so $u_t \le \tilde{u}_t \le \tilde{v}_t = n < N$). How many maximal intervals $[u_t, v_t]$ of $G(b)$ satisfy $u_t \le N$? At most one has $u_t = 1$; every other such interval has $2 \le u_t \le N$, so $u_t - 1 \in \widetilde{U}(b) \cap [1, N - 1]$ while $u_t \notin \widetilde{U}(b)$, forcing $u_t - 1 = \max \widetilde{I}_b(p_t) = e_b(p_t)$ for some prime $p_t \le e_b(p_t) \le N - 1 < N$. Because $p \mapsto e_b(p) = p + 2 k_b(p) - 1$ is strictly increasing, these primes $p_t < N$ are pairwise distinct, numbering at most $\pi(N - 1) \le \pi(N)$. Thus at most $\pi(N) + 1$ intervals $[u_t, v_t]$ have $u_t \le N$, and each contributes at most $2$ boundary indices (one left entry $n + 1 = \tilde{u}_t$ and one right exit $n = \tilde{v}_t$, or at most $1$ if the interval crosses $N - 1 \to N$), proving $B_N(A_m(b)) \le 2(\pi(N) + 1)$.

(4) Fix $n \in A_m(b)$ and set $i := n + 1 \in G^{(m)}(b)$. Since $[i - m, i + m] \cap \widetilde{U}(b) = \emptyset$, in particular $[i, i + m] \cap [a_b(p) - 1, e_b(p)] = \emptyset$ for every prime $p$. Because both intervals are nonempty, every prime $p$ satisfies either $e_b(p) \le i - 1 = n$ (only finitely many such primes) or $a_b(p) - 1 \ge i + m + 1$, i.e., $a_b(p) \ge i + m + 2$. Using $P_b - R_b = T_b$ (Proposition 1.2(3)),
$$
b^n P_b - b^n R_b = b^{i - 1} T_b = M_n + \eta_{n + 1}, \qquad
M_n := \sum_{p \,:\, e_b(p) \le i - 1} B_b(p) \, b^{i - 1 - e_b(p)} \in \mathbb{Z}, \qquad
\eta_{n + 1} := \sum_{p \,:\, a_b(p) \ge i + m + 2} \frac{B_b(p)}{b^{k_b(p)}} \, b^{i - a_b(p)}.
$$
Because the start positions $a_b(p) = p + k_b(p)$ are strictly increasing integers and infinitely many primes satisfy $a_b(p) \ge i + m + 2$, let $p_1$ be the least such prime; since $B_b(p_1)/b^{k_b(p_1)} \le 1 - b^{-k_b(p_1)} < 1$ strictly on $a_1 = a_b(p_1) \ge i + m + 2$ while $0 \le B_b(p)/b^{k_b(p)} < 1$ on all subsequent distinct starts $a_b(p) \ge a_1 + 1$,
$$
0 \le \eta_{n + 1} \le \bigl(1 - b^{-k_b(p_1)}\bigr) b^{i - a_1} + \sum_{a = a_1 + 1}^{\infty} b^{i - a} < \sum_{a = i + m + 2}^{\infty} b^{i - a} = \frac{b^{-(m + 1)}}{b - 1} = \varepsilon_m \le \frac{2^{-2}}{2 - 1} = \frac{1}{4} < \frac{1}{2}.
$$
(On each finite partial sum $P_X$, `Phase78PrimeBlocks.finite_shifted_carry_lt_inv_base` supplies the finite rational remainder bound $< 1/b$ at $m = 0$; the sharper strict infinite-series estimate $< \frac{b^{-(m+1)}}{b - 1}$ from the extra gap $a_b(p) \ge i + m + 2$ is the `Paper proof` above.) Since $\varepsilon_m \le 1/4 < 1/2$, $\{b^n T_b\} = \eta_{n+1}$ and $d_{\mathbb{T}}(\{b^n P_b\}, \{b^n R_b\}) = \eta_{n+1} < \varepsilon_m$. $\square$

---

### 3.2 Both cylinder endpoints (including the cut at zero), all-prefix two-way transfer, and uniform discrepancy

#### Theorem 3.2 (General two-way all-prefix orbit coupling and uniform interval/discrepancy transfer)
*Evidence label: `Lean-supported paper proof` (general coupling theorem; `SharpTranslation.sharp_translation` supplies an independent `Kernel-verified` check of the extreme-discrepancy clause (3)).*

Fix an integer base $b \ge 2$, two real numbers $P, R \in \mathbb{R}$, a real constant $\delta \in [0, 1]$, a sequence of start sets $(A_m)_{m \ge 1}$ with $A_m \subseteq \mathbb{N}$, and tolerances $\varepsilon_m \in (0, 1/2)$ with $\varepsilon_m \to 0$ as $m \to \infty$ such that for every fixed $m \ge 1$:
- **(H1)** $\underline{d}(A_m) := \liminf_{N \to \infty} |(A_m)_N|/N \ge \delta$;
- **(H2)** $B_N(A_m) = o_m(N)$ as $N \to \infty$; and
- **(H3)** for every $n \in A_m$, $b^n P - b^n R = M_n + \eta_{n+1}$ with $M_n \in \mathbb{Z}$ and $0 \le \eta_{n+1} < \varepsilon_m$.

Then:
1. **Every-prefix two-way interior-shrinking inequalities (including across the cut at zero):** For every $m \ge 1$, every half-open interval $I = [u, v) \subseteq [0, 1)$ ($0 \le u < v \le 1$) satisfying $v - u > 2 \varepsilon_m$, and the doubly shrunk interior interval $I^{(-\varepsilon_m)} := [u + \varepsilon_m,\, v - \varepsilon_m) \subset (0, 1)$, we have on **every** integer prefix $N \ge 1$ in **both** directions:
   $$
   \#\bigl\{0 \le n < N : \{b^n R\} \in [u, v)\bigr\} \;\ge\; \#\bigl\{n \in (A_m)_N : \{b^n P\} \in [u + \varepsilon_m,\, v - \varepsilon_m)\bigr\}, \tag{3.5a}
   $$
   $$
   \#\bigl\{0 \le n < N : \{b^n P\} \in [u, v)\bigr\} \;\ge\; \#\bigl\{n \in (A_m)_N : \{b^n R\} \in [u + \varepsilon_m,\, v - \varepsilon_m)\bigr\}. \tag{3.5b}
   $$
   *(Why **both** endpoints must be shrunk at the cut $0 \equiv 1 \pmod 1$: if the left margin $\varepsilon_m$ at $u = 0$ is omitted in (3.5a), points with $0 \le \{b^n P\} < \eta_{n+1}$ wrap across $0$ to $\{b^n R\} = \{b^n P\} - \eta_{n+1} + 1 \in (1 - \varepsilon_m, 1)$, which **can fall outside** $[0, v)$ — and always falls outside $[0, v)$ whenever $v \le 1 - \varepsilon_m$, as witnessed on the first decimal cylinder $I_0 = [0, 1/10)$ where $p = 1/4000$ and $\eta = 1/2000 < \varepsilon_1 = 1/900$ wrap to $r = 3999/4000 \in I_9$; symmetrically, if the right margin $\varepsilon_m$ at $v = 1$ is omitted in (3.5b), points with $1 - \eta_{n+1} \le \{b^n R\} < 1$ wrap across $1$ to $\{b^n P\} = \{b^n R\} + \eta_{n+1} - 1 \in [0, \varepsilon_m)$, which **can fall outside** $[u, 1)$ — and always does whenever $u \ge \varepsilon_m$, as witnessed on the last decimal cylinder $I_9 = [9/10, 1)$ wrapping $r = 3999/4000$ into $I_0$.)*
2. **Symmetric interval, limit-measure, and word-frequency transfer:** Suppose **one** member $x \in \{P, R\}$ is normal in base $b$, and let $y \in \{P, R\} \setminus \{x\}$ (or $y = x$ if $P = R$) denote the **other** member. Then for **every** half-open interval $[u, v) \subseteq [0, 1)$ ($0 \le u < v \le 1$),
   $$
   \delta (v - u) \;\le\; \liminf_{N \to \infty} f_N\bigl(y; [u, v)\bigr) \;\le\; \limsup_{N \to \infty} f_N\bigl(y; [u, v)\bigr) \;\le\; 1 - \delta + \delta (v - u). \tag{3.6}
   $$
   Equivalently, every weak-* limit measure $\nu \in \mathcal{P}(\mathbb{T})$ of the base-$b$ orbit of $y$ satisfies $\nu \ge \delta \, \lambda_{\mathbb{T}}$. In particular, by Lemma 1.1, for **every** word length $L \ge 1$ and **every** word $w \in \Sigma_b^L$,
   $$
   \delta \, b^{-L} \;\le\; \liminf_{N \to \infty} f_N(y; w) \;\le\; \limsup_{N \to \infty} f_N(y; w) \;\le\; 1 - \delta + \delta \, b^{-L}, \tag{3.7}
   $$
   so whenever $\delta > 0$, $y$ is **disjunctive** in base $b$.
3. **Uniform upper extreme-discrepancy bound:** Under the hypothesis of (2), the upper extreme interval discrepancy $D^+(y; b) := \limsup_{N \to \infty} D_N(y; b)$ with $D_N(y; b) = \sup_{0 \le u < v \le 1} |f_N(y; [u, v)) - (v - u)|$ satisfies
   $$
   D^+(y; b) \;\le\; 1 - \delta \qquad (\text{so } y \notin K_b \text{ whenever } \delta > 0). \tag{3.8}
   $$

*Proof.*
(1) Since $0 \le u$, $v \le 1$, and $2 \varepsilon_m < v - u$, the endpoints of $I^{(-\varepsilon_m)}$ satisfy $0 < \varepsilon_m \le u + \varepsilon_m < v - \varepsilon_m \le 1 - \varepsilon_m < 1$. Fix $n \in (A_m)_N$:
- *For (3.5a):* If $\{b^n P\} \in [u + \varepsilon_m, v - \varepsilon_m)$, then $t := \{b^n P\} - \eta_{n+1}$ satisfies $0 \le u < t \le \{b^n P\} < v - \varepsilon_m < v \le 1$ (staying strictly inside $[0, 1)$ without crossing $0$). Because $t \equiv b^n P - \eta_{n+1} = b^n R + M_n \equiv b^n R \pmod 1$ and $t \in [0, 1)$, we have $\{b^n R\} = t \in [u, v)$.
- *For (3.5b):* If $\{b^n R\} \in [u + \varepsilon_m, v - \varepsilon_m)$, then $s := \{b^n R\} + \eta_{n+1}$ satisfies $0 < u + \varepsilon_m \le s < (v - \varepsilon_m) + \varepsilon_m = v \le 1$ (staying strictly inside $[0, 1)$ without crossing $1$). Because $s \equiv b^n R + \eta_{n+1} = b^n P - M_n \equiv b^n P \pmod 1$ and $s \in [0, 1)$, we have $\{b^n P\} = s \in [u, v)$.

Summing over $n \in (A_m)_N \subseteq \{0, \dots, N - 1\}$ gives (3.5a)–(3.5b) at every $N \ge 1$.

(2) If $\delta = 0$, all inequalities in (3.6)–(3.8) hold trivially since $0 \le f_N \le 1$ and $D_N \le 1$. Assume $\delta > 0$, and suppose $x \in \{P, R\}$ is normal in base $b$. Fix any $0 \le u < v \le 1$. For every $m \ge 1$ large enough that $2 \varepsilon_m < v - u$, (H1) yields $N_0(m)$ such that $|(A_m)_N| > 0$ for all $N \ge N_0(m)$, and dividing (3.5a) or (3.5b) by $N$ gives for every $N \ge N_0(m)$:
$$
f_N\bigl(y; [u, v)\bigr) \;\ge\; \frac{|(A_m)_N|}{N} \cdot \mu_{N, A_m}(x)\bigl([u + \varepsilon_m,\, v - \varepsilon_m)\bigr),
$$
where $\mu_{N, A_m}(x)$ is the normalized restricted orbit measure of $x$ on $A_m$. Because $\underline{d}(A_m) \ge \delta > 0$ by (H1) and $B_N(A_m) = o_m(N)$ by (H2), Theorem 2.1(2) applied to $A = A_m$ gives $\lim_{N \to \infty} \mu_{N, A_m}(x)([u + \varepsilon_m, v - \varepsilon_m)) = (v - u) - 2 \varepsilon_m$. Taking $\liminf_{N \to \infty}$ (with $m$ still fixed) yields
$$
\liminf_{N \to \infty} f_N\bigl(y; [u, v)\bigr) \;\ge\; \underline{d}(A_m) \cdot \bigl((v - u) - 2 \varepsilon_m\bigr) \;\ge\; \delta \bigl((v - u) - 2 \varepsilon_m\bigr).
$$
Now let the margin $m \to \infty$: since $\varepsilon_m \to 0$ and the left-hand side is independent of $m$, we obtain $\liminf_{N \to \infty} f_N(y; [u, v)) \ge \delta (v - u)$ for every $0 \le u < v \le 1$ (and trivially $f_N(y; \emptyset) = 0 = \delta \cdot 0$). Next, partitioning $[0, 1) = [0, u) \sqcup [u, v) \sqcup [v, 1)$ gives $f_N(y; [u, v)) = 1 - f_N(y; [0, u)) - f_N(y; [v, 1))$; taking $\limsup_{N \to \infty}$ and applying the lower bound just proved to $[0, u)$ and $[v, 1)$ yields
$$
\limsup_{N \to \infty} f_N\bigl(y; [u, v)\bigr)
\;\le\; 1 - \liminf_{N \to \infty} f_N\bigl(y; [0, u)\bigr) - \liminf_{N \to \infty} f_N\bigl(y; [v, 1)\bigr)
\;\le\; 1 - \delta u - \delta(1 - v) = 1 - \delta + \delta(v - u),
$$
proving (3.6). For the equivalence in (2) with weak-* limit measures on $\mathbb{T}$: if (3.6) holds and $\nu_{N_k}(y) \Rightarrow \nu \in \mathcal{P}(\mathbb{T})$ along any subsequence, then for every nonnegative continuous function $0 \le f \in C(\mathbb{T})$ and every grid size $K \ge 1$, taking the minimum $m_{K, r} := \min_{\overline{\pi([r/K, (r+1)/K))}} f \ge 0$ on the compact closure in $\mathbb{T}$ of each projected half-open cell (keeping $\pi$ strictly on its domain $[0, 1)$) gives $\int_{\mathbb{T}} f \, d\nu_{N_k}(y) \ge \sum_{r=0}^{K-1} m_{K, r} \, f_{N_k}(y; [r/K, (r+1)/K))$; letting $k \to \infty$ and applying (3.6) to each of the $K$ terms yields $\int_{\mathbb{T}} f \, d\nu \ge \delta \sum_{r=0}^{K-1} m_{K, r} \frac{1}{K} \xrightarrow{K \to \infty} \delta \int_{\mathbb{T}} f \, d\lambda_{\mathbb{T}}$, whence $\nu \ge \delta \, \lambda_{\mathbb{T}}$ on all Borel subsets of $\mathbb{T}$ by Riesz–Markov–Kakutani. Conversely, suppose every weak-* limit measure $\nu \in \mathcal{P}(\mathbb{T})$ of $\nu_N(y)$ satisfies $\nu \ge \delta \, \lambda_{\mathbb{T}}$, and fix $0 \le u < v \le 1$. If $v - u = 1$, $f_N(y; [0, 1)) = 1$ satisfies (3.6) identically; if $0 < v - u < 1$, extract a subsequence $(N_k)$ realizing $\lim_{k \to \infty} f_{N_k}(y; [u, v)) = \liminf_{N \to \infty} f_N(y; [u, v))$ and pass to a further subsequence along which $\nu_{N_k}(y) \Rightarrow \nu \in \mathcal{P}(\mathbb{T})$. The arc interior $U := \pi((u, v)) \subseteq \pi([u, v))$ is open in $\mathbb{T}$ with $\lambda_{\mathbb{T}}(U) = v - u$, so the Portmanteau open-set inequality gives $\liminf_{N \to \infty} f_N(y; [u, v)) \ge \liminf_{k \to \infty} \nu_{N_k}(y)(U) \ge \nu(U) \ge \delta \, \lambda_{\mathbb{T}}(U) = \delta(v - u)$, and passing to the complement $[0, 1) \setminus [u, v) = [0, u) \sqcup [v, 1)$ yields the upper bound $1 - \delta + \delta(v - u)$ of (3.6). Taking $[u, v) = I_w$ via Lemma 1.1 gives (3.7).

(3) *Uniformity over all intervals $[u, v) \subseteq [0, 1)$:* Note that $D_N(y; b)$ takes $\sup_{0 \le u < v \le 1}$ **before** $\limsup_{N \to \infty}$, so pointwise (3.6) must be uniformized. Fix $\eta > 0$ and choose an integer $K > 2/\eta$. Applying (3.6) simultaneously to the **finitely many** ($\binom{K+1}{2}$) grid intervals $I_{a, c} := [a/K, c/K)$ ($0 \le a < c \le K$) provides a single threshold $N_1(\eta, K)$ such that for all $N \ge N_1(\eta, K)$ and all $0 \le a < c \le K$,
$$
\delta \, \frac{c - a}{K} - \frac{\eta}{2} \;\le\; f_N(y; I_{a, c}) \;\le\; 1 - \delta + \delta \, \frac{c - a}{K} + \frac{\eta}{2}.
$$
For **any** interval $[u, v) \subseteq [0, 1)$ and any $N \ge N_1(\eta, K)$, set $a_+ := \lfloor K u \rfloor$, $c_+ := \lceil K v \rceil$, $a_- := \lceil K u \rceil$, $c_- := \lfloor K v \rfloor$:
- Since $[u, v) \subseteq I_{a_+, c_+}$ and $0 \le \frac{c_+ - a_+}{K} - (v - u) < \frac{2}{K} < \eta$,
  $$
  f_N\bigl(y; [u, v)\bigr) - (v - u) \;\le\; f_N(y; I_{a_+, c_+}) - \frac{c_+ - a_+}{K} + \frac{2}{K}
  \;\le\; (1 - \delta)\!\left(1 - \frac{c_+ - a_+}{K}\right) + \frac{\eta}{2} + \frac{2}{K} \;\le\; 1 - \delta + \frac{3\eta}{2}.
  $$
- If $a_- < c_-$, then $I_{a_-, c_-} \subseteq [u, v)$ and $0 \le (v - u) - \frac{c_- - a_-}{K} < \frac{2}{K} < \eta$, so
  $$
  f_N\bigl(y; [u, v)\bigr) - (v - u) \;\ge\; f_N(y; I_{a_-, c_-}) - \frac{c_- - a_-}{K} - \frac{2}{K}
  \;\ge\; -(1 - \delta)\frac{c_- - a_-}{K} - \frac{\eta}{2} - \frac{2}{K} \;\ge\; -(1 - \delta) - \frac{3\eta}{2};
  $$
  if instead $a_- \ge c_-$, then $v - u < \frac{2}{K} < \eta$, so $f_N(y; [u, v)) - (v - u) \ge -(v - u) > -\eta \ge -(1 - \delta) - \frac{3\eta}{2}$.

Taking $\sup_{0 \le u < v \le 1}$ gives $D_N(y; b) \le 1 - \delta + \frac{3\eta}{2}$ for all $N \ge N_1(\eta, K)$, whence $D^+(y; b) \le 1 - \delta$. *(Independent verification of (3.8) via `SharpTranslation.sharp_translation`: setting $T := P - R$, testing $[0, \varepsilon_m)$ on $n \in (A_m)_N$ gives $D_N(T; b) \ge |(A_m)_N|/N - \varepsilon_m$, so $D^-(T; b) \ge \delta - \varepsilon_m \to \delta$, and $|D_N(P; b) - D_N(R; b)| \le 1 - D_N(T; b)$ with $D_N(x; b) \to 0$ yields $D^+(y; b) \le 1 - D^-(T; b) \le 1 - \delta$.)* $\square$

Combining Lemma 3.1 with Theorem 3.2 immediately yields the headline prime-tail transfer theorem:

#### Corollary 3.3 (Conditional symmetric transfer law for $(P_b, R_b)$)
*Evidence label: `Lean-supported paper proof` for the two-way implication; standalone conclusions on $P_b$ or $R_b$ are `Conditional` on the named `Open` normality premise (resting on the Prime Number Theorem as classical external input).*

For every integer base $b \ge 2$, if **one** member of the pair $(P_b, R_b)$ is normal in base $b$, then the **other** member $y$ satisfies for every $0 \le u < v \le 1$, every $L \ge 1$, and every $w \in \Sigma_b^L$:
$$
\liminf_{N \to \infty} f_N\bigl(y; [u, v)\bigr) \;\ge\; \underline{\delta}_b^{\mathrm{uncov}} (v - u) \;\ge\; \delta_b (v - u), \qquad
\delta_b \, b^{-L} \;\le\; \liminf_{N \to \infty} f_N(y; w) \;\le\; \limsup_{N \to \infty} f_N(y; w) \;\le\; 1 - \delta_b + \delta_b \, b^{-L},
$$
and $D^+(y; b) \le 1 - \underline{\delta}_b^{\mathrm{uncov}} \le 1 - \delta_b$ (with $y$ disjunctive in base $b$ and $y \notin K_b$ for every $b \ge 3$).

---

### 3.3 Why discrepancy translation (`OP-01` / `GF-05`) alone cannot prove word lower frequencies

#### Proposition 3.4 (Carry-free adversarial perturbation refuting discrepancy-only (`OP-01`) word-frequency transfer)
*Evidence label: `Paper proof` (finite periodic decimal counterpart at $N = 100$ certified in Check 5b of [`check_tails_transfer.py`](check_tails_transfer.py)).*

1. **Universal vacuity of naive discrepancy subtraction:** For **every** integer base $b \ge 2$ and **every** word length $L \ge 1$, we have $1 - \delta_b = \min\!\bigl(1,\, \frac{1}{\log b}\bigr)$, while $b \ge 2$ and $e^{\log b} = b > \log b$ give $b^{-L} \le \frac{1}{b} < \min\!\bigl(1,\, \frac{1}{\log b}\bigr) = 1 - \delta_b$ (including at $b = 2$, where $1 - \delta_2 = 1 < \frac{1}{\log 2}$ and $2^{-L} \le \frac{1}{2} < 1 = 1 - \delta_2$). Thus in the naive deduction $\liminf_{N \to \infty} f_N(y; w) \ge b^{-L} - D^+(y; b) \ge b^{-L} - (1 - \delta_b)$, the **guaranteed** lower bound $b^{-L} - (1 - \delta_b)$ obtained from $D^+(y; b) \le 1 - \delta_b$ alone is strictly negative ($< 0$) for every $(b, L)$ and never certifies even a single occurrence of any word (even though the unreduced quantity $b^{-L} - D^+(y; b)$ itself can of course be positive, e.g., when $y$ is normal so $D^+(y; b) = 0$).
2. **Adversarial sum $y = x + z$ with $x$ normal and $D^-(z; b) \ge \frac{b - 2}{b - 1}$, yet $f_N(y; 0) = 0$ identically:** Fix any integer base $b \ge 3$ and any base-$b$ normal number $x = \sum_{m \ge 1} d_m(x) b^{-m} \in [0, 1)$. Define
   $$
   z := \sum_{m = 1}^{\infty} \mathbf{1}_{d_m(x) = 0} \, b^{-m}, \qquad y := x + z.
   $$
   Then:
   - $D_N(x; b) \to 0$ ($x$ is $b$-normal);
   - On the set $S := \{n \in \mathbb{N} : d_{n+1}(x) \ne 0\}$ of asymptotic density $1 - \frac{1}{b}$, the first fractional digit of $\{b^n z\}$ is $0$ and all subsequent digits of $z$ lie in $\{0, 1\}$, so $\{b^n z\} \in \bigl[0,\, \frac{1}{b(b - 1)}\bigr]$; testing $\bigl[0,\, \frac{1}{b(b - 1)} + \eta\bigr)$ as $\eta \downarrow 0$ gives
     $$
     D^-(z; b) \;\ge\; \left(1 - \frac{1}{b}\right) - \frac{1}{b(b - 1)} = \frac{b - 2}{b - 1}
     \qquad \Bigl(\text{at } b = 10:\; D^-(z; 10) \ge \frac{8}{9} > 0.8888 > 0.56571 > \delta_{10}\Bigr);
     $$
   - Yet digitwise addition $d_m(x) + \mathbf{1}_{d_m(x) = 0} \in \{1, \dots, b - 1\}$ produces **zero carries at every place $m \ge 1$** (and equals $1 \le b - 2$ infinitely often whenever $d_m(x) = 0$, preventing $(b - 1)^\infty$), so $d_m(y) \in \{1, \dots, b - 1\}$ for all $m \ge 1$ and **$f_N(y; 0) = 0$ at every prefix $N \ge 1$** (digit $0$ and every word containing $0$ never occur in $y$).

*Proof.* Every step is verified directly in the statement: for $n \in S$, $\{b^n z\} = \sum_{r \ge 2} \mathbf{1}_{d_{n+r}(x) = 0} b^{-r} \le \sum_{r \ge 2} b^{-r} = \frac{1}{b(b-1)}$, giving $D_N(z; b) \ge \frac{|S_N|}{N} - (\frac{1}{b(b-1)} + \eta)$ for all $\eta > 0$, whence $D^-(z; b) \ge (1 - \frac{1}{b}) - \frac{1}{b(b-1)} = \frac{b - 2}{b - 1} > 1 - \frac{1}{\log b} = \delta_b$ (since $\log b < b - 1$ for $b \ge 3$). Because $b \ge 3$, $d_m(x) = 0 \implies d_m(x) + 1 = 1 \le b - 2$, while $d_m(x) \in \{1, \dots, b - 1\} \implies d_m(x) + 0 = d_m(x) \in \{1, \dots, b - 1\}$; since $x$ is $b$-normal, $d_m(x) = 0$ infinitely often, so $(d_m(x) + \mathbf{1}_{d_m(x) = 0})_{m \ge 1}$ is the canonical base-$b$ expansion of $y = x + z$ and contains no $0$. Note why this construction violates the hypotheses of Theorem 3.2: since all digits of $z$ lie in $\{0, 1\}$ with $b \ge 3$, $\{b^n z\} \le \frac{1}{b - 1} \le \frac{1}{2}$, so at fine tolerance $\varepsilon \le b^{-r}$ ($r \ge 1$) proximity $d_{\mathbb{T}}(\{b^n y\}, \{b^n x\}) = \{b^n z\} < b^{-r}$ requires the next $r$ digits $d_{n+1}(x), \dots, d_{n+r}(x)$ to be **all nonzero**, which has asymptotic density $(1 - 1/b)^r \to 0$ as $r \to \infty$; hence **(H1) and (H3) cannot hold together for any $\delta > 0$**. $\square$

#### Remark 3.5 (Scope of Proposition 3.4: (H1) and (H3) alone already imply transfer via joint orbit measures on $\mathbb{T}^2$, whereas (H2) is essential for selected-measure equidistribution in Theorem 2.1)
*Evidence label: `Paper proof`.*

Proposition 3.4 refutes word-frequency transfer from a single-scale **discrepancy bound** $D^-(P - R; b) \ge \delta$ (`OP-01`) alone — **not** transfer under (H1) and (H3) with the boundary hypothesis (H2) omitted. In fact, **(H1) and (H3) alone already force Theorem 3.2(2)–(3)**:
- Suppose $x \in \{P, R\}$ is $b$-normal, $y$ is the other member, and $(A_m, \varepsilon_m)_{m \ge 1}$ satisfy (H1) and (H3) with $\delta > 0$ and $\varepsilon_m \to 0$. Along any subsequence on which $\nu_{N_k}(y) \Rightarrow \nu \in \mathcal{P}(\mathbb{T})$, pass to a further subsequence along which the full empirical **joint** orbit measures $\Gamma_{N_k} := \frac{1}{N_k} \sum_{n=0}^{N_k - 1} \delta_{(\pi(\{b^n x\}),\, \pi(\{b^n y\}))} \in \mathcal{P}(\mathbb{T}^2)$ converge weakly-* to $\Gamma \in \mathcal{P}(\mathbb{T}^2)$ (with first marginal $\lambda_{\mathbb{T}}$ and second marginal $\nu$).
- Full-orbit telescoping shifts at most two endpoints, so $\Gamma$ is $(T_b \times T_b)$-invariant. For each $m \ge 1$, the closed tube $K_m := \{(z_1, z_2) \in \mathbb{T}^2 : d_{\mathbb{T}}(z_1, z_2) \le \varepsilon_m\}$ contains $(\pi(\{b^n x\}), \pi(\{b^n y\}))$ for all $n \in (A_m)_{N_k}$ by (H3), so Portmanteau's closed-set inequality and (H1) give $\Gamma(K_m) \ge \limsup_{k \to \infty} \Gamma_{N_k}(K_m) \ge \underline{d}(A_m) \ge \delta$. Intersecting as $m \to \infty$ gives diagonal mass $q := \Gamma(\Delta) = \lim_{m \to \infty} \Gamma(K_m) \ge \delta > 0$ on $\Delta := \{(z, z) : z \in \mathbb{T}\}$.
- Although $T_b \times T_b$ is non-invertible, $\Delta \subseteq (T_b \times T_b)^{-1}(\Delta)$ and $(T_b \times T_b)$-invariance of $\Gamma$ give $\Gamma\bigl((T_b \times T_b)^{-1}(\Delta) \setminus \Delta\bigr) = \Gamma(\Delta) - \Gamma(\Delta) = 0$, so the restriction $\Gamma|_\Delta$ is $(T_b \times T_b)$-invariant. Projecting $q^{-1} \Gamma|_\Delta$ onto the normal ($x$) coordinate yields a $T_b$-invariant probability measure dominated by $q^{-1} \lambda_{\mathbb{T}}$, which must equal $\lambda_{\mathbb{T}}$ by Step 4 of Theorem 2.1. Since both projections agree on $\Delta$, $\nu(B) = \Gamma(\mathbb{T} \times B) \ge \Gamma((\mathbb{T} \times B) \cap \Delta) = q \, \lambda_{\mathbb{T}}(B) \ge \delta \, \lambda_{\mathbb{T}}(B)$ for every Borel $B \subseteq \mathbb{T}$.
- **Exact role of (H2):** The boundary condition $B_N(A) = o(N)$ remains **essential for the selected-measure convergence theorem itself (Theorem 2.1 / Claim C-2)** — as Proposition 2.2's controls $A_{\mathrm{dig}}$ and $A_{\mathrm{iso}}$ prove — and permits the direct one-dimensional proof of Theorem 3.2 via the actual selected measures $\mu_{N, A_m}$, since $B_N(A_m(b)) \le 2(\pi(N)+1) = o(N)$ holds unconditionally.

---

## 4. Decimal, ternary, and shortened binary specializations

### 4.1 Decimal ($b = 10$), ternary ($b = 3$), and vacuous full-length binary ($b = 2$)

#### Corollary 4.1 (Base-specific specializations of $(P_b, R_b)$)
*Evidence label: `Lean-supported paper proof` for the implications; standalone conclusions are `Conditional` (nine-digit rational brackets certified in Check 6 of [`check_tails_transfer.py`](check_tails_transfer.py)).*

1. **Decimal ($b = 10$, composite base, no exceptional term):** Here $R_{10} = \sum_{p \notin \{2, 5\}} \frac{10^{2 k_{10}(p) - 1} \bmod p}{p \, 10^{p + 2 k_{10}(p) - 1}}$ and
   $$
   \frac{565705518}{10^9} < \delta_{10} = 1 - \frac{1}{\log 10} < \frac{565705519}{10^9}, \qquad
   \frac{434294481}{10^9} < 1 - \delta_{10} = \frac{1}{\log 10} < \frac{434294482}{10^9}.
   $$
   If one of $(P_{10}, R_{10})$ is normal in base $10$, every length-$L$ decimal word $w \in \{0, \dots, 9\}^L$ occurs in the other with lower frequency $\ge (1 - \frac{1}{\log 10}) 10^{-L} > 0.565705518 \cdot 10^{-L}$ (upper frequency $< 0.434294482 + 0.565705519 \cdot 10^{-L}$), the other member is disjunctive in base $10$, and $D^+(\text{other}; 10) \le \frac{1}{\log 10} < 0.434294482 < 1$ ($\text{other} \notin K_{10}$).
2. **Ternary ($b = 3$, prime base with exceptional term $3^{-4} = 1/81$):** Here $R_3 = \frac{1}{81} + \sum_{p \ne 3} \frac{3^{2 k_3(p) - 1} \bmod p}{p \, 3^{p + 2 k_3(p) - 1}}$ and
   $$
   \frac{1}{27} < \frac{89760773}{10^9} < \delta_3 = 1 - \frac{1}{\log 3} < \frac{89760774}{10^9} < \frac{1}{9} < \frac{1}{3}, \qquad
   \frac{910239226}{10^9} < 1 - \delta_3 = \frac{1}{\log 3} < \frac{910239227}{10^9}.
   $$
   Even though simple normality of $T_3$ itself remains `Open` ($\delta_3 < 1/3$), $\delta_3 > 0$ makes Corollary 3.3 **non-vacuous at every word length $L \ge 1$** (including $L = 1$ single ternary digits): if one of $(P_3, R_3)$ is normal in base $3$, every length-$L$ ternary word $w \in \{0, 1, 2\}^L$ occurs in the other with lower frequency $\ge (1 - \frac{1}{\log 3}) 3^{-L} > \frac{89760773}{10^9} \cdot 3^{-L}$ (at $L = 1$, each digit $0, 1, 2$ has lower frequency $> 0.029920257$), the other member is disjunctive in base $3$, and $D^+(\text{other}; 3) \le \frac{1}{\log 3} < 0.910239227 < 1$ ($\text{other} \notin K_3$).
3. **Binary ($b = 2$, full block lengths $k_2(p)$ — vacuous bound):** Since $\frac{693147180}{10^9} < \log 2 < \frac{693147181}{10^9} < 1$, we have $\delta_2 = \max(0, 1 - 1/\log 2) = 0$. Corollary 3.3 reduces on the original pair $(P_2, R_2)$ to the trivial inequalities $\liminf f_N(w) \ge 0$ and $D^+ \le 1$; whether $\underline{\delta}_2^{\mathrm{uncov}} > 0$ holds for full lengths $k_2(p)$ remains `Open`.

---

### 4.2 Shortened binary block pair $(T_{2, \alpha}, R_{2, \alpha})$ for $0 < \alpha < \log 2$ (recomputed from scratch)

To obtain a non-vacuous conditional transfer involving $P_2 = \sum_p \frac{1}{p 2^p}$ itself in binary, fix a real parameter $0 < \alpha < \log 2$ ($< 1$) and retain $\ell_\alpha(p) := \lfloor \alpha \log_2 p \rfloor \in \mathbb{N}$ bits per prime. Because shortening alters the block values, right endpoints, carry witnesses, and remainder, we recompute every ingredient from scratch before applying Theorem 3.2:

1. **Active vs. inactive primes and absence of modulo wrap-around:** We have $\ell_\alpha(p) = 0 \iff \alpha \log_2 p < 1 \iff p < 2^{1/\alpha}$. Because $0 < \alpha < \log 2$, $2^{1/\alpha} > 2^{1/\log 2} = e > 2$, so **$p = 2$ always satisfies $\ell_\alpha(2) = 0$** (and is omitted from $T_{2, \alpha}$). Every active prime ($\ell_\alpha(p) \ge 1$, i.e., $p \ge 2^{1/\alpha}$) is therefore an **odd prime $p \ge 3$**, satisfying $2^{k_2(p) - 1} < p < 2^{k_2(p)}$ and $\ell_\alpha(p) \le \alpha \log_2 p < (\log 2) k_2(p) \implies 1 \le \ell_\alpha(p) \le k_2(p) - 1$. Writing $\frac{1}{p 2^p} = 2^{-(p + k_2(p) - 1)} \frac{2^{k_2(p) - 1}}{p}$ with $\frac{1}{2} < \frac{2^{k_2(p) - 1}}{p} < 1$, the first $\ell_\alpha(p)$ binary fractional bits of $\frac{2^{k_2(p) - 1}}{p}$ form the integer
   $$
   B_{2, \alpha}(p) := \left\lfloor \frac{2^{k_2(p) - 1 + \ell_\alpha(p)}}{p} \right\rfloor \in \bigl\{2^{\ell_\alpha(p) - 1},\, \dots,\, 2^{\ell_\alpha(p)} - 1\bigr\} \qquad \bigl(p \ge 2^{1/\alpha}\bigr). \tag{4.1}
   $$
   *(Crucial difference from full-length blocks: whereas `blockVal_le_pow_sub_two` guarantees $B_2(p) \le 2^{k_2(p)} - 2$ for $k_2(p) \ge 2$, **all-ones blocks $B_{2, \alpha}(p) = 2^{\ell_\alpha(p)} - 1$ DO occur** for shortened lengths $\ell_\alpha(p) \le k_2(p) - 1$! For example, at $\alpha = 1/2$, both twin primes $p = 71$ and $p = 73$ have $k_2 = 7$, $\ell_{1/2} = 3$, and $B_{2, 1/2}(71) = \lfloor 512/71 \rfloor = 7 = 111_2 = 2^3 - 1$, $B_{2, 1/2}(73) = \lfloor 512/73 \rfloor = 7 = 111_2$.)*

2. **Placement and sharpness of the $1$-place left buffer:** Define
   $$
   T_{2, \alpha} := \sum_{p \ge 2^{1/\alpha}} B_{2, \alpha}(p) \, 2^{-e_{2, \alpha}(p)}, \qquad
   a_2(p) := p + k_2(p), \qquad
   e_{2, \alpha}(p) := p + k_2(p) + \ell_\alpha(p) - 1,
   $$
   with raw interval $I_{2, \alpha}(p) := [a_2(p), e_{2, \alpha}(p)]$ ($|I_{2, \alpha}(p)| = \ell_\alpha(p)$), one-place left-extended interval $\widetilde{I}_{2, \alpha}(p) := [a_2(p) - 1, e_{2, \alpha}(p)]$ ($|\widetilde{I}_{2, \alpha}(p)| = \ell_\alpha(p) + 1$), and extended union $\widetilde{U}(2, \alpha) := \bigcup_{p \ge 2^{1/\alpha}} \widetilde{I}_{2, \alpha}(p)$.
   - **Buffer sharpness persists under shortening:** At $\alpha = 1/2$, place $i = 77 = a_2(71) - 1$ lies outside all raw blocks $\bigcup_{p \ge 5} I_{2, 1/2}(p)$ ($e_{2, 1/2}(67) = 67 + 7 + 3 - 1 = 76 < 77 < 78 = a_2(71)$), yet twin primes $71$ (`111` on $[78, 80]$) and $73$ (`111` on $[80, 82]$) contribute $2^{76}(7 \cdot 2^{-80} + 7 \cdot 2^{-82}) = \frac{35}{64} > \frac{1}{2}$, setting $d_{77}(T_{2, 1/2}) = 1$ (certified in Check 4 of [`check_tails_transfer.py`](check_tails_transfer.py)). Thus the $1$-place left buffer $a_2(p) - 1$ remains indispensable.

3. **Carry isolation and circular proximity:** On finite partial sums, `finite_shifted_carry_lt_inv_base` requires only $B_j < 2^{\ell_j}$ (allowing $B_{2, \alpha}(p) = 2^{\ell_\alpha(p)} - 1$) and gives fractional carry $< 1/2$. On the full infinite series (`Paper proof`), because consecutive active odd primes satisfy $a_2(p') - a_2(p) \ge 2$ with $a_2(p) \ge 5$, at every site $i \notin \widetilde{U}(2, \alpha)$ scaling $T_{2, \alpha}$ by $2^{i - 1}$ splits into an integer $M_{i, \alpha} \in \mathbb{Z}$ from $e_{2, \alpha}(p) \le i - 1$ plus
   $$
   0 \le \eta_{i, \alpha} := \sum_{\substack{p \ge 2^{1/\alpha} \\ a_2(p) \ge i + 2}} \frac{B_{2, \alpha}(p)}{2^{\ell_\alpha(p)}} \, 2^{i - a_2(p)}
   < \sum_{s = 0}^{\infty} 2^{-(2 + 2s)} = \frac{1}{3} < \frac{1}{2},
   $$
   forcing canonical binary digit $d_i(T_{2, \alpha}) = 0$ (and since $1 - \alpha/\log 2 > 0$ supplies infinitely many such zeros, the canonical binary expansion of $T_{2, \alpha}$ never ends in $1^\infty$). On the $m$-trimmed uncovered start set $A_m(2, \alpha) := \{n \ge m : [n + 1 - m, n + 1 + m] \cap \widetilde{U}(2, \alpha) = \emptyset\}$, every active prime not in $M_{n+1, \alpha}$ has $a_2(p) \ge (n + 1) + m + 2$, giving
   $$
   2^n P_2 - 2^n R_{2, \alpha} = 2^n T_{2, \alpha} = M_{n + 1, \alpha} + \eta_{n + 1, \alpha}, \qquad
   0 \le \eta_{n + 1, \alpha} < \frac{1}{3} \cdot 2^{-m} < 2^{-(m + 1)}. \tag{4.2}
   $$

4. **Exact shortened remainder $R_{2, \alpha} := P_2 - T_{2, \alpha}$ and uniform proof (`Paper proof`) that $R_{2, \alpha} - R_2 \ge 1/512 > 0$:** Euclidean division $2^{k_2(p) - 1 + \ell_\alpha(p)} = p B_{2, \alpha}(p) + (2^{k_2(p) - 1 + \ell_\alpha(p)} \bmod p)$ on active odd primes $p \ge 2^{1/\alpha}$ (where $1 \le (2^{k_2(p) - 1 + \ell_\alpha(p)} \bmod p) \le p - 1$ since $p$ is odd) and retention of the full term $\frac{1}{p 2^p}$ on inactive primes $p < 2^{1/\alpha}$ (always including $p = 2 \mapsto \frac{1}{8} = 2^{-3}$) give the absolutely convergent decomposition
   $$
   R_{2, \alpha} := P_2 - T_{2, \alpha}
   = \sum_{p < 2^{1/\alpha}} \frac{1}{p \, 2^p} + \sum_{p \ge 2^{1/\alpha}} \frac{2^{k_2(p) - 1 + \ell_\alpha(p)} \bmod p}{p \, 2^{p + k_2(p) + \ell_\alpha(p) - 1}}. \tag{4.3}
   $$
   Comparing $R_{2, \alpha}$ with the original full-length binary remainder $R_2 = P_2 - T_2 = 2^{-3} + \sum_{p \ge 3} \frac{2^{2 k_2(p) - 1} \bmod p}{p \, 2^{p + 2 k_2(p) - 1}}$: since $B_{2, \alpha}(p) = \lfloor B_2(p) / 2^{k_2(p) - \ell_\alpha(p)} \rfloor$ for $p \ge 2^{1/\alpha}$ and $B_2(2) = 0$, nested flooring yields the nonnegative-series identity
   $$
   R_{2, \alpha} - R_2 = T_2 - T_{2, \alpha}
   = \sum_{3 \le p < 2^{1/\alpha}} B_2(p) \, 2^{-e_2(p)} + \sum_{p \ge 2^{1/\alpha}} \bigl(B_2(p) \bmod 2^{k_2(p) - \ell_\alpha(p)}\bigr) \, 2^{-e_2(p)} \;\ge\; \frac{1}{512} > 0. \tag{4.4}
   $$
   *Uniform strictness proof across all $\alpha \in (0, \log 2)$ (`Paper proof`):* Positive discarded bit multiplicity $k_2(p) - \ell_\alpha(p) \ge 1$ alone does not guarantee a nonzero dropped value at a given prime (for instance, at $p = 3$, $B_2(3) = \lfloor 8/3 \rfloor = 2 = 10_2$ drops a $0$-bit whenever $\ell_\alpha(3) = 1$). Instead, inspect the single prime $p = 5$: here $k_2(5) = 3$, $e_2(5) = 5 + 6 - 1 = 10$, and $B_2(5) = \lfloor 32 / 5 \rfloor = 6 = 110_2$. Because $e^2 > 7 > 5$ gives $\log 5 < 2$, every real $\alpha \in (0, \log 2)$ satisfies $\alpha \log_2 5 = \frac{\alpha}{\log 2} \log 5 < \log 5 < 2$, forcing $\ell_\alpha(5) = \lfloor \alpha \log_2 5 \rfloor \in \{0, 1\}$. Thus the $p = 5$ omitted value in (4.4) is $B_2(5) = 6$ if $p = 5$ is inactive ($\ell_\alpha(5) = 0$) and $6 \bmod 2^{3 - 1} = 2$ if $p = 5$ is active ($\ell_\alpha(5) = 1$); since all other summands in (4.4) are nonnegative, $R_{2, \alpha} - R_2 \ge 2 \cdot 2^{-10} = \frac{1}{512} > 0$ uniformly on $(0, \log 2)$. Moreover, summing $k_2(p) - \ell_\alpha(p) = (1 - \alpha)\log_2 p + O(1)$ via PNT shows that $T_2 - T_{2, \alpha}$ spans cumulative available discarded bit positions (counted with repetition across odd primes, without asserting that every discarded bit is $1$)
   $$
   \sum_{3 \le p \le N} \bigl(k_2(p) - \ell_\alpha(p)\bigr)
   \sim \frac{1 - \alpha}{\log 2} \, N \;>\; \frac{1 - \log 2}{\log 2} \, N \;>\; 0.442695 \, N \qquad (N \to \infty).
   $$
   Thus $R_{2, \alpha}$ differs from $R_2$ by at least $1/512$ and by an infinite shifted-block series of positive linear bit-multiplicity density, and **must never be substituted for $R_2$**.

#### Theorem 4.2 (Conditional symmetric binary transfer on $(P_2, R_{2, \alpha})$ for $0 < \alpha < \log 2$)
*Evidence label: `Lean-supported paper proof` for the implications (`Paper proof` for $R_{2, \alpha} - R_2 \ge 1/512 > 0$); standalone bounds on $P_2$ or $R_{2, \alpha}$ are `Conditional` (resting on PNT; verified for $\alpha \in \{1/3, 1/2, 2/3\}$ in Check 4 of [`check_tails_transfer.py`](check_tails_transfer.py)).*

For every $\alpha \in (0, \log 2)$, put $\delta_{2, \alpha} := 1 - \frac{\alpha}{\log 2} \in (0, 1)$. Then $\underline{d}(A_m(2, \alpha)) \ge \delta_{2, \alpha} > 0$ and $B_N(A_m(2, \alpha)) \le 2(\pi(N) + 1) = o(N)$ for every $m \ge 1$, and Theorem 3.2 yields both directions (note the distinct $\alpha$-quantifiers):
1. **Forward ($P_2 \Rightarrow R_{2, \alpha}$ across all $\alpha$):** If $P_2$ is normal in base $2$, then for **every** $\alpha \in (0, \log 2)$, every $L \ge 1$, and every $w \in \{0, 1\}^L$, the shortened remainder $R_{2, \alpha}$ (and **not** $R_2$) satisfies $\liminf_{N \to \infty} f_N(R_{2, \alpha}; w) \ge \bigl(1 - \frac{\alpha}{\log 2}\bigr) 2^{-L} > 0$ (so $R_{2, \alpha}$ is disjunctive in base $2$) and $D^+(R_{2, \alpha}; 2) \le \frac{\alpha}{\log 2} < 1$.
2. **Converse ($R_{2, \alpha} \Rightarrow P_2$ for each individual $\alpha$):** For **every** $\alpha \in (0, \log 2)$, if the shortened remainder $R_{2, \alpha}$ is normal in base $2$, then **$P_2$ itself** satisfies $\liminf_{N \to \infty} f_N(P_2; w) \ge \bigl(1 - \frac{\alpha}{\log 2}\bigr) 2^{-L} > 0$ for every $L \ge 1$ and $w \in \{0, 1\}^L$ (so normality of $R_{2, \alpha}$ at a single $\alpha$ suffices to make $P_2$ disjunctive in base $2$ with that parameter's constant) and $D^+(P_2; 2) \le \frac{\alpha}{\log 2} < 1$ ($P_2 \notin K_2$).

*Proof.* For $p > N$, $\min \widetilde{I}_{2, \alpha}(p) = p + k_2(p) - 1 \ge p > N$, so $|\widetilde{U}_N(2, \alpha)| \le \sum_{p \le N, \ell_\alpha(p) \ge 1} (\ell_\alpha(p) + 1) \le \frac{\alpha}{\log 2} \vartheta(N) + \pi(N)$. Applying `uncovered_zero_run_card_ge` with $L_{\mathrm{win}} = 2m + 1$ as in Lemma 3.1(1) gives $|(A_m(2, \alpha))_N| \ge N - |\widetilde{U}_N(2, \alpha)| - 2m(\pi(N) + 1)$, while the separate endpoint-counting argument of Lemma 3.1(3) gives $B_N(A_m(2, \alpha)) \le 2(\pi(N) + 1)$; PNT then yields $\underline{d}(A_m(2, \alpha)) \ge 1 - \alpha/\log 2 = \delta_{2, \alpha} > 0$. Combining this with (4.2) in Theorem 3.2 proves (1) and (2). *(Boundary remark at $\alpha = \log 2$: adding Goldston–Pintz–Yıldırım 2011, Theorem 1 via [`GF-591`](../../phase78/Primes/README.md#proposition-42-overlap-deflation-and-full-nonnormality-at-and-past-nominal-coverage-1) Proposition 4.2 extends Theorem 4.2 to $\alpha \in [\log 2, (1 + c_*/2)\log 2)$ with constant $c_*/2 > 0$, which still remains strictly below $\alpha = 1$ — where $\ell_1(p) = k_2(p) - 1$ — and full length $k_2(p)$.)* $\square$

---

## 5. Comparison with Package B (`B3`), separation of $\ln 2$, $P_b$, and $C_b^{\mathrm{rec}}$, and literature audit

### 5.1 Comparison with Package B's `B3` (uniform perturbation on sparse support) and `B2`

Package B's positive control [`B3`](../../../docs/phase79-q79.md#b3--same-leading-scale-positive-answer) studies $y - U(D)$ in base $3$ as $y = \sum_{k \ge 1} s_k 3^{-k^2}$ ranges over the compact binary set $C_\gamma$ ($\gamma_k = 3^{-k^2}$) and $-U(D)$ is an unconditional base-$3$ normal anchor supplied by `LS-12`. Both `B3` and Theorem 3.2 trim a fixed margin $h$ or $m$ to the left of active digit blocks, bound circular orbit proximity by $O(b^{-m})$ on the trimmed gaps before letting $N \to \infty$ and then $m \to \infty$, and control cylinder endpoints without assuming carry-free digit addition. They diverge sharply along four structural axes:

| Structural axis | Package B · `B3` ($\gamma_k = 3^{-k^2}$) | Package C · Prime-tail transfer ($P_b = R_b + T_b$) |
| --- | --- | --- |
| **1. Active support vs. uncovered density** | Active ternary support sits on squares $\{k^2\}$ of density $O(\sqrt{N}/N) \to 0$; trimming $h$ places before each square leaves $\underline{d}(A_h) = 1$ (**complementary mass $0$**, Case 2a of Theorem 2.1). | Extended prime blocks have cumulative multiplicity $\sim N/\log b$ and union upper density $\limsup_{N \to \infty} |\widetilde{U}_N(b)|/N \le 1/\log b$; uncovered intervals have lower density $\underline{d}(A_m(b)) \ge \delta_b = 1 - 1/\log b \in (0, 1)$ ($b \ge 3$), so subsequence weights lie in $[\delta_b, 1]$ and **must allow Case 2b** of Theorem 2.1 ($0 < w < 1$, handled via $B_N \le 2(\pi(N)+1) = o(N)$ and $T_b$-ergodicity of $\lambda_{\mathbb{T}}$), without needing existence or positivity of a union-density limit. |
| **2. Strength of transferred conclusion** | Full density $\delta = 1$ transfers **full base-$3$ normality** ($D_N(y - U(D); 3) \to 0$). | Partial density $\delta_b \in (0, 1)$ transfers **partial Lebesgue domination** $\nu \ge \delta_b \lambda_{\mathbb{T}}$: $\liminf f_N(w) \ge \delta_b b^{-L}$ and $D^+ \le 1 - \delta_b$. |
| **3. Quantifier & anchor status** | **Unconditional** normal anchor $-U(D)$ (`LS-12`), uniform simultaneously over all $2^{\mathbb{N}}$ perturbations $y \in C_\gamma$. | **Conditional and symmetric** across one deterministic pair $(P_b, R_b)$ (or $(P_2, R_{2, \alpha})$); neither anchor is unconditionally known normal. |
| **4. Block overlap & left carry buffer** | Single-digit separated terms $s_k 3^{-k^2}$ ($s_k \in \{0, 1\}$) never overlap or carry into $k^2 - 1$. | Multi-digit blocks $B_b(p) b^{-e_b(p)}$ overlap at short prime gaps and carry into $a_b(p) - 1$, requiring the sharp $1$-place left buffer and `finite_shifted_carry_lt_inv_base`. |

*(Comparison with `B2` ([Selection §§3.4–3.5](../Selection/README.md#34-cancellation-at-an-empty-scale)): in `B2`, modifying $\gamma_k = 3^{-k^2} + \delta_{N_j, m}$ permits correction digits across the whole interval $(A_j, B_j] = (5 N_j^2, N_j^3]$, so counting $(A_j, B_j]$ as potentially occupied bounds the guaranteed uncovered fraction at scale $B_j = N_j^3$ by at most $A_j / B_j = 5 / N_j \to 0$ — this bounds potential support rather than the realized support of every $y_D \in C_\gamma$ (for instance $D = \emptyset$ gives $y_\emptyset = 0$), and only the failure of this counting method to supply a positive lower bound is analogous to full-length binary $\delta_2 = 0$. On empty scales $D \cap (N_j, B_j] = \emptyset$, `B2` places $y_D - U(D)$ within distance $\le (\frac{1}{2} N_j + 1) 3^{-B_j} \le (N_j + 2) 3^{-B_j} < 3^{h_j - B_j}$ of the $3^{-A_j}$-grid — rather than exact grid membership — forcing constant ternary digits ($0$ or $2$) on $(A_j, B_j - h_j]$ and destroying simple normality along $B_j - h_j$.)*

---

### 5.2 Explicit separation of $\log\!\bigl(\frac{b}{b - 1}\bigr)$ (including $\ln 2$), $P_b$, and $C_b^{\mathrm{rec}}$

Keep the four distinct constants associated with base $b \ge 2$ strictly separated:
$$
C_b^{\mathrm{rec}} = \sum_{j = 1}^{\infty} B_b(p_j) \, b^{-S_j}, \qquad
T_b = \sum_{p} B_b(p) \, b^{-e_b(p)}, \qquad
P_b = T_b + R_b = \sum_{p} \frac{1}{p \, b^p}, \qquad
L_b := \log\!\left(\frac{b}{b - 1}\right) = \sum_{n = 1}^{\infty} \frac{1}{n \, b^n} = \frac{1}{b} + P_b + K_b^{\mathrm{comp}},
$$
where $K_b^{\mathrm{comp}} := \sum_{n \ge 4,\, n\text{ composite}} \frac{1}{n b^n}$ (at $b = 2$, $L_2 = \ln 2 = \frac{1}{2} + P_2 + K_2^{\mathrm{comp}}$ is benchmark [`BC-09`](../../../docs/constants/bc-09.md)).
1. **$C_b^{\mathrm{rec}}$ vs. $P_b$ and $L_b$:** $C_b^{\mathrm{rec}}$ omits all infinite tails and packs the finite blocks $\overline{B}_b(p_j)$ consecutively without gaps; its unconditional base-$b$ normality ([`GF-590`](../../../docs/results.md#gf-590)) implies nothing about $T_b$, $R_b$, $P_b$, or $L_b$.
2. **Effect of restoring $n = 1$ ($\frac{1}{b}$) vs. restoring the composites ($K_b^{\mathrm{comp}}$) in $L_b$ and $\ln 2$:**
   - **The $n = 1$ term $\frac{1}{b}$ is dynamically trivial:** For every $n \ge 1$, $b^n \cdot \frac{1}{b} = b^{n-1} \in \mathbb{Z}$, so $\{b^n(x + 1/b)\} = \{b^n x\}$ for all $n \ge 1$. Adding $\frac{1}{2}$ to $P_2 + K_2^{\mathrm{comp}}$ alters only $n = 0$ and changes no limiting word frequency or discrepancy.
   - **The composite subseries $K_b^{\mathrm{comp}}$ destroys carry-free uncovered intervals:** Composite integers $n \ge 4$ have asymptotic density $1$ in $\mathbb{N}$ ($\#\{4 \le n \le N : n\text{ composite}\} = N - \pi(N) - 1 = N - o(N)$). Even their leading extended blocks $\widetilde{I}_b(n) := [n + k_b(n) - 1, n + 2 k_b(n) - 1]$ leave **zero** uncovered gaps past an initial transient: at $b = 2$, even composites $2m$ ($m \ge 2$) alone cover $[6, \infty) \cap \mathbb{Z}$, since $\widetilde{I}_2(4) = [6, 9]$ and for every $m \ge 2$, $k := k_2(2m) \ge 3$ satisfies $k_2(2m + 2) \le k + 1 \le 2k - 2$, giving $\min \widetilde{I}_2(2m + 2) = 2m + 1 + k_2(2m + 2) \le 2m + 2k = \max \widetilde{I}_2(2m) + 1$ (verified on $[6, 120]$ in Check 6 of [`check_tails_transfer.py`](check_tails_transfer.py)). In addition, every composite $n$ divisible by an off-radix prime $q \nmid b$ carries an infinite periodic tail.
   - **Exact additional estimate needed to reach $\ln 2$ (`BC-09`):** Because $\ln 2 - \frac{1}{2} - (R_{2, \alpha} + K_2^{\mathrm{comp}}) = T_{2, \alpha}$, Theorem 3.2 **does** apply directly to the composite-inclusive pair $\bigl(\ln 2,\, R_{2, \alpha} + K_2^{\mathrm{comp}}\bigr)$ for every $0 < \alpha < \log 2$ (and similarly to $\bigl(L_b,\, R_b + K_b^{\mathrm{comp}}\bigr)$ for $b \ge 3$). However, passing between $P_2$ (or $R_{2, \alpha}$) and $\ln 2$ requires controlling addition of $K_2^{\mathrm{comp}}$. By [`OP-01`](../../../docs/results.md#op-01), $(\alpha, \beta, \gamma) = (0, 0, 1)$ satisfies $\max(0, 0 + 0 - 1) = 0 \le 1 \le 1 - |0 - 0| = 1$ (realized trivially by $x + (1 - x) = 1 \in K_2$ for any $2$-normal $x$), so even marginal normality of $P_2$ and marginal normality of $K_2^{\mathrm{comp}}$ together cannot rule out destructive cancellation. Thus connecting $P_2$ to $\ln 2$ requires an explicit **joint orbit distribution / non-cancellation estimate** on $\bigl(\{2^n P_2\},\, \{2^n K_2^{\mathrm{comp}}\}\bigr) \in \mathbb{T}^2$ (controlling shared odd-prime denominator interactions between $\frac{1}{p 2^p}$ and $\frac{1}{m p \, 2^{m p}}$, cf. [`GF-248`](../../../docs/results.md#gf-248) and [`OP-19`](../../../docs/results.md#op-19)).

---

### 5.3 Literature comparison by version, theorem, page, and applicability

| Source (edition / version, theorem & pages) | Exact statement in source | Applicability & relation to Package C |
| --- | --- | --- |
| **P. Walters**, *An Introduction to Ergodic Theory*, Graduate Texts in Mathematics **79**, Springer-Verlag, New York, 1982: **Theorem 1.10** (pp. 30–31) and **Theorem 6.10(iii)** (pp. 152–153). | *Thm. 1.10:* Surjective continuous endomorphism $A$ of compact abelian group $G$ is Haar-ergodic iff dual $A^*$ has no finite nontrivial orbits. *Thm. 6.10(iii):* For continuous $T : X \to X$ on compact metric $X$, $\mu \in \mathcal{M}(X, T)$ is an extreme point of $\mathcal{M}(X, T)$ iff $\mu$ is $T$-ergodic. | **Directly applicable to Step 4 of Theorem 2.1** ($X = \mathbb{T}$, $T_b(z) = b z \bmod 1$, dual $k \mapsto b k$ has no finite nonzero orbits). Theorem 2.1 also supplies a self-contained $10$-line inline $L^2(\lambda_{\mathbb{T}})$ projection + Fourier proof so no external black box is required. |
| **P. Billingsley**, *Convergence of Probability Measures*, 2nd ed., John Wiley & Sons, New York, 1999: **Theorem 2.1** (Portmanteau, p. 16) and **Theorem 5.1** (Prohorov, p. 59). | *Thm. 5.1:* Tightness on separable complete metric space (automatic on compact $\mathbb{T}$) implies relative weak-* sequential compactness. *Thm. 2.1:* $\tilde{\mu}_N \Rightarrow \mu$ iff $\tilde{\mu}_N(J) \to \mu(J)$ for all Borel $J$ with $\mu(\partial J) = 0$. | **Directly applicable to Steps 1 & 5 of Theorem 2.1**, transferring weak-* convergence on $\mathbb{T}$ to every half-open interval $[u, v) \subseteq [0, 1)$, including intervals touching the cut $0 \equiv 1 \pmod 1$. |
| **T. Kamae**, *Subsequences of normal numbers*, Israel J. Math. **16** (1973), 121–149 (DOI `10.1007/BF02756652`), **Theorems 2 & 4**; see also **B. Weiss** (1971) and **H. Furstenberg**, *Disjointness in ergodic theory, minimal sets, and a problem in Diophantine approximation*, Math. Systems Theory **1** (1967), 1–49. | *Kamae (1973):* A **fixed** ($x$-independent) index sequence $n_1 < n_2 < \cdots$ of positive lower density has the property that the **re-concatenated digit subsequence** $(d_{n_k+1}(x))_{k \ge 1}$ is $b$-normal for every $b$-normal $x$ iff $\mathbf{1}_{\{n_k\}}$ is deterministic (zero Kamae–Weiss entropy). | **Related classical framework; no novelty claimed for Theorem 2.1:** Kamae tests *non-contiguous* extracted digits $d_{n_{k+1}+1}\cdots d_{n_{k+L}+1}$, whereas Corollary 3.3 requires the *restricted orbit* $\{b^n x\}$ ($n \in A_m(b)$), testing *contiguous* words $d_{n+1}\cdots d_{n+L}$. While Furstenberg disjointness of $0$-entropy systems from Bernoulli shifts implies restricted-orbit equidistribution for fixed $0$-entropy $A$, our elementary $B_N(A) = o(N)$ proof avoids entropy/joining machinery entirely and holds even for $x$-dependent $A$. |
| **H. L. Montgomery & R. C. Vaughan**, *Multiplicative Number Theory I. Classical Theory*, Cambridge Studies in Advanced Mathematics **97**, Cambridge Univ. Press, 2007: **Theorem 6.9** (p. 179, eqs. (6.13)–(6.14)). | For $x \ge 2$, $\vartheta(x) = x + O(x e^{-c\sqrt{\log x}})$ and $\pi(x) = \mathrm{li}(x) + O(x e^{-c\sqrt{\log x}})$. | **Sole external analytic input** used in Lemma 3.1, Corollary 3.3, Corollary 4.1, and Theorem 4.2 (only $\vartheta(N)/N \to 1$ and $\pi(N)/N \to 0$ are needed). |
| **D. A. Goldston, J. Pintz, & C. Y. Yıldırım**, *Positive proportion of small gaps between consecutive primes*, `arXiv:1103.3986v1` (2011), Publ. Math. Debrecen **79** (2011), 433–444, **Theorem 1** (pp. 433–434). | For every fixed $\eta > 0$, $\#\{p_r \le x : p_{r+1} - p_r \le \eta \log p_r\} \gg_\eta \pi(x)$ for large $x$. | **Not needed for $(P_b, R_b)$ ($b \ge 3$) or $(P_2, R_{2, \alpha})$ ($0 < \alpha < \log 2$);** cited solely in the boundary remark of Theorem 4.2 to note that `GF-591` Proposition 4.2 extends binary shortened transfer to $\alpha \in [\log 2, (1 + c_*/2)\log 2)$, which still does not reach $\alpha = 1$ (where $\ell_1(p) = k_2(p) - 1$) or full length $k_2(p)$. |

---

## 6. Unresolved steps, strongest objection, next discriminating test, and Hail replay

### 6.1 Unresolved steps, strongest objection, and next discriminating test

1. **Missing unconditional inputs (`Open`):**
   - Base-$b$ normality (or even simple normality, disjunctivity, or $D^+ < 1$) of $P_b = \sum_p \frac{1}{p b^p}$ and of $R_b = P_b - T_b$ in any base $b \ge 2$, and of $R_{2, \alpha} = P_2 - T_{2, \alpha}$ for any $\alpha \in (0, \log 2)$.
   - Whether the full-length binary extended union $\widetilde{U}_N(2)$ leaves positive lower uncovered density $\underline{\delta}_2^{\mathrm{uncov}} = \liminf_{N \to \infty} \frac{N - |\widetilde{U}_N(2)|}{N} > 0$.
   - Any joint orbit non-cancellation estimate on $\bigl(\{b^n P_b\},\, \{b^n K_b^{\mathrm{comp}}\}\bigr) \in \mathbb{T}^2$ bridging $P_b$ to $\log\!\bigl(\frac{b}{b-1}\bigr)$ (and $P_2$ to $\ln 2$).
2. **Strongest objection to Package C:**
   Because **neither** member of $(P_b, R_b)$ (nor of $(P_2, R_{2, \alpha})$) has an unconditional normality proof — and because in binary ($b = 2$) the full-length constant $\delta_2 = 0$ is vacuous while shortening to $0 < \alpha < \log 2$ replaces $R_2$ by a genuinely different constant $R_{2, \alpha} = R_2 + (T_2 - T_{2, \alpha}) > R_2$ — Corollary 3.3 and Theorem 4.2 remain strictly **conditional coupling laws**: they bind the asymptotic digit distributions of $(P_b, R_b)$ (and $(P_2, R_{2, \alpha})$) together across uncovered intervals of $T_b$ without unconditionally settling a single word frequency of $P_b$, $R_b$, or $\ln 2$.
3. **Next discriminating tests (for Wave 3 and Phase 80):**
   - **Full-length binary overlap test (analytic prime-gap question):** Determine whether bounded-gap or Maynard–Tao $m$-tuple prime clusters force $\limsup_{N \to \infty} |\widetilde{U}_N(2)| / N < 1$ (equivalently $\underline{\delta}_2^{\mathrm{uncov}} > 0$) at full binary block length $k_2(p) = 1 + \lfloor \log_2 p \rfloor$ — which would upgrade full-length $(P_2, R_2)$ from vacuous $\delta_2 = 0$ to non-vacuous conditional transfer **without** altering $R_2$ to $R_{2, \alpha}$. (Note that at $\alpha = 1$, $\ell_1(p) = \lfloor \log_2 p \rfloor = k_2(p) - 1$, not $k_2(p)$: cumulative bit multiplicities through $p \le N$ differ from full length by only $\pi(N) = o(N)$ places so both share nominal density $1/\log 2 \approx 1.4427 > 1$, though the series definitions $(T_{2, 1}, R_{2, 1})$ and $(T_2, R_2)$ still differ. Even arbitrarily dense local $m$-tuples occupy only a small proportion of all primes unless typical gaps compress enough to deflate nominal coverage $1/\log 2$ below $1$; proving $\lim_{N \to \infty} |\widetilde{U}_N(2)|/N = 1$ via upper-bound sieve moments on prime-count concentration in $O(\log N)$-windows would instead establish an **unconditional barrier** showing uncovered-gap transfer fails at full length $k_2(p)$ and at $\alpha = 1$!)
   - **Phase 80 continuing-reciprocal permutation test ([design](../../../docs/prime-representations.md#change-only-the-order)):** Return to consecutive block placement $S_{j-1}$ while retaining the **infinite reciprocal tails** in $U_b = \sum_{j \ge 1} b^{-S_{j-1}} \frac{b^{k_j - 1}}{p_j}$ under independent uniform permutations within each length class $\mathcal{P}_k$, testing whether accumulated earlier tails can be treated as a known deterministic incoming offset modulo $1$ while branching over the remaining prime pool yields almost-sure absolute normality.
   - **Wave 3 Lean formalization targets:** The finite telescoping boundary inequality of Theorem 2.1 Step 3 (`abs (∑ n ∈ A_N, f (T (x n)) - ∑ n ∈ A_N, f (x n)) ≤ (B_N A + 2) * M`), the $i \mapsto i + m$ trimmed-run injection from `Phase78PrimeBlocks.uncovered_zero_run_card_ge` (Lemma 3.1(1)), the two-way cut-at-zero fractional-part inclusion (Theorem 3.2(1)), and the finite partial-sum shortened binary remainder identity (4.3)–(4.4) are purely algebraic/combinatorial over `ℕ`, `ℚ`, and `ℝ` and ready for formalization in an exclusive Wave 3 module (`NormalityChecker/Phase79TailsTransfer.lean`).

---

### 6.2 Exact Python verification and Hail replay record

From the repository root, run:

```sh
python3 -I -B notes/phase79/Tails/check_tails_transfer.py
python3 -I -B -O notes/phase79/Tails/check_tails_transfer.py
```

Replayed on **Hail** (`Linux 7.0.0-43-generic x86_64`, `Python 3.14.4`) over SSH (`ssh -o BatchMode=yes hail ...`). Both normal (`python3 -I -B`) and optimized (`python3 -I -B -O`) runs exited with code `0`, empty `stderr`, and byte-identical `stdout` matching [`expected_output.txt`](expected_output.txt):

| Artifact | Size (bytes, LF) | SHA-256 |
| --- | --- | --- |
| [`check_tails_transfer.py`](check_tails_transfer.py) | `40425` | `7ba2625830aa3b2a82ef560fc55e2d542c113d0636754c1af4a3cf7cbf9b314a` |
| [`expected_output.txt`](expected_output.txt) (and Hail normal & `-O` stdout) | `4204` | `2c657727afbf8b08f3929bbb6c476ba0847b9701c7b9c5a42ff16b4a348d60ea` |

**Bounded finite scope of Checks 1–6 in [`check_tails_transfer.py`](check_tails_transfer.py) (`Finite certificate`, separating exact assertions from diagnostic lines):**
- **Check 1:** Exact `Fraction` assertions of the finite identity (1.1) across prime bases $b \in \{2, 3, 5, 7\}$ and composite bases $b \in \{4, 6, 10\}$ for cutoffs $2 \le X \le 100$ ($693$ partial sums), prime-base exceptional terms $1/8, 1/81, 1/15625, 1/5764801$, zero remainders at proper prime divisors, and finite partial-sum ($X = 100$) orbit-shift checks $\{b^n R_{b, \le 100}\} \ne \{b^n R_{b, \le 100}^{\mathrm{sub}}\}$ for $0 \le n \le b$ vs. equality across $b + 1 \le n \le b + 11$ (the all-$n \ge b + 1$ infinite-series statement is Proposition 1.2(3)).
- **Check 2:** Assertions across $2564$ triples $(b, N, m)$ ($b \in \{2,3,10\}$ on $N \in \{1,\dots,200,250,500,1000\}$ and $b \in \{4,5,6,7\}$ on $N \in \{1,2,10,50,100,250,500,1000\}$, for $m \in \{1,2,3,5\}$) of the infinite-union slice through site $1050$, `uncovered_zero_run_card_ge` window injection, final incomplete interval bound $0 \le |G_N^{(m)}(b)| - |H_{N, 2m+1}| \le m$ (both the attained witness $(10, 122, 2)$ with $u_t \le N - 2m + 1$ and $v_t \ge N + m$, and the non-attainment control $(2, 1, 1)$ where $[u_1, v_1] = [1, 2]$ satisfies $v_1 \ge N + m$ but $u_1 > N - 2m + 1$), deleted-fraction cap $\le 2m(\pi(N)+1)/N$, and boundary bound $B_N(A_m(b)) \le 2(\pi(N)+1)$, plus two printed diagnostic summaries at $N = 1000, m = 2$ for $b \in \{3, 10\}$.
- **Check 3:** Certified rational-interval orbit enclosures ($0 \le n < 300$, primes through $360$ with next prime $367$, $b \in \{3, 4, 10\}$, $m \in \{1, 2, 3, 4\}$) asserting $0 \le \{b^n T_b\} < \frac{b^{-(m+1)}}{b-1}$ on $A_m(b)$ and **both** prefix inequalities (3.5a)–(3.5b) across $1 \le N \le 300$ on all $b$ single-digit cylinders and respectively $9, 3, 5$ two-digit cylinders **whenever width $> 2\varepsilon_m$** (so ternary two-digit cylinders of width $1/9$ are skipped at $m = 1$, where $2\varepsilon_1 = 1/9$), together with a synthetic decimal wrap-around witness ($r = 3999/4000$, $p = 1/4000$, $\eta = 1/2000 < \varepsilon_1 = 1/900$).
- **Check 4:** Pure-integer-power shortened binary assertions for $\alpha \in \{1/3, 1/2, 2/3\}$: finite partial-sum identities (4.3) and (4.4) through prime cutoff $X \le 120$, uniform $p = 5$ witness contribution $\in \{3/512, 1/512\} \ge 1/512$ and $R_{2, \alpha, \le 120} - R_{2, \le 120} \ge 1/512$, orbit enclosures on $0 \le n < 300$ summing the first $75$ primes through $379$ (next prime $383$, support union through $560$), carry margin $< 1/3$ on uncovered sites $1 \le i \le 300$, exact twin-prime $(71, 73)$ buffer-carry assertion at $i = 77$ for $\alpha = 1/2$ (plus diagnostic lower-endpoint counts `t_lo >= 1/2` on left-buffer sites in $1..300$), circular proximity $< \frac{1}{3} 2^{-m}$ for $m \in \{1, 2, 3\}$, and both all-prefix transfer directions ($1 \le N \le 300$, all $1$- and $2$-bit words) at margin $m = 3$.
- **Check 5:** Finite periodic de Bruijn rational counterparts (four periods at $b = 2$ order $4$, $N = 64$, and $b = 3$ order $3$, $N = 108$; one period at $b = 10$ order $2$, $N = 100$) illustrating $A_{\mathrm{dig}}$, $A_{\mathrm{iso}}$, and carry-free addition $y_{10} = x_{10} + z_{10}$ with $f_{100}(y_{10}; 0) = 0$ and supremum discrepancy lower bound $\sup_{\eta \downarrow 0} \bigl(f_{100}(z_{10}; [0, 1/90 + \eta)) - (1/90 + \eta)\bigr) = 8/9 > \delta_{10}$ (periodicity supplies no normal anchor; the infinite normal-anchor proofs are Propositions 2.2 and 3.4).
- **Check 6:** Certified $40$-term odd-power rational brackets for $\log 2, \log 3, \log 10$ and $\delta_3, 1 - \delta_3, \delta_{10}, 1 - \delta_{10}$, verification of $1/b < \min(1, 1/\log b) = 1 - \delta_b$ for $b \in \{2, 3, 10\}$, finite partial-sum split $\sum_{n \le 120} \frac{1}{n 2^n} = \frac{1}{2} + P_{2, \le 120} + K_{2, \le 120}^{\mathrm{comp}}$, and verification that nominal composite extended blocks $[n + k_2(n) - 1, n + 2 k_2(n) - 1]$ ($4 \le n \le 120$ composite) cover $[6, 120]$ ($0$ uncovered gaps; $C_2^{\mathrm{rec}}$ is not computed here).

---

## References

- P. Billingsley, *Convergence of Probability Measures*, 2nd ed., John Wiley & Sons, New York, 1999 (Theorem 2.1, p. 16; Theorem 5.1, p. 59).
- H. Furstenberg, *Disjointness in ergodic theory, minimal sets, and a problem in Diophantine approximation*, Math. Systems Theory **1** (1967), 1–49.
- D. A. Goldston, J. Pintz, and C. Y. Yıldırım, *Positive proportion of small gaps between consecutive primes*, Publ. Math. Debrecen **79** (2011), 433–444, `arXiv:1103.3986v1`, <https://arxiv.org/abs/1103.3986> (Theorem 1, pp. 433–434).
- T. Kamae, *Subsequences of normal numbers*, Israel J. Math. **16** (1973), 121–149, <https://doi.org/10.1007/BF02756652>.
- H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory*, Cambridge Studies in Advanced Mathematics **97**, Cambridge University Press, 2007 (Theorem 6.9, p. 179).
- P. Walters, *An Introduction to Ergodic Theory*, Graduate Texts in Mathematics **79**, Springer-Verlag, New York, 1982 (Theorem 1.10, pp. 30–31; Theorem 6.10(iii), pp. 152–153).
- B. Weiss, *Normal sequences as collectives*, in *Proc. Symp. on Topological Dynamics and Ergodic Theory*, University of Kentucky, 1971.
