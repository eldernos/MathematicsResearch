# Specialist reviewer packet: Exact Binary Word Coverage of the Cube of Euler's Product (Candidate O, v1.0)

**Author:** Christopher Anderson (Independent Researcher) · **Status:** Unreleased candidate, release license pending, **HELD PENDING HUMAN GATES**. AI assistance is disclosed in full in the manuscript (§9.3, AI disclosure paragraph). The written proofs have been checked only by cross-provider AI reviews (R-E and publication-pass `review-1.md`); **independent human specialist review and a systematic MathSciNet/zbMATH search are outstanding.**

---

## 1. Exact statements and section anchors (`paper.tex`)

Notation (§1): $T_n = n(n+1)/2$, $X = E^3 = \bigl(\prod_{n \ge 1}(1 - 2^{-n})\bigr)^3 = 0.0240845\dots = \sum_{j \ge 1} d_j 2^{-j}$ ($d_j \in \{0,1\}$), $\operatorname{c}_L(J) = \lfloor 2^J X \rfloor \bmod 2^L$ for end position $J \ge L$. Let $N_{\min}(L)$ be the least $N$ such that every $w \in [0, 2^L)$ equals $\operatorname{c}_L(J)$ for some $L \le J \le N$, and let $U(N)$ be the largest $L$ covered in the first $N$ digits. Call $L \ge 6$ *exceptional* (`typeA L 2`) if there is an odd integer $n \ge L - 1$ with $\lfloor 2n / 2^{n-(L-1)} \rfloor = 4$ (eq. (1), §1).

- **Theorem A (§1, `thm:A`; proof in §7):** For every $L \ge 5$ and $N \ge 1$, every length-$L$ binary word occurs in the first $N$ binary digits of $X$ iff $N \ge N_{\min}(L)$, where
  $$N_{\min}(L) = \begin{cases} T_{2^L - 18} - 2 = \tfrac{1}{2}(4^L - 35 \cdot 2^L + 302), & L \text{ exceptional}, \\ T_{2^L - 10} - 2 = \tfrac{1}{2}(4^L - 19 \cdot 2^L + 86), & L \text{ not exceptional}. \end{cases}$$
  Moreover, $W(L) = 2^{L-1} - 9$ (exceptional) or $2^{L-1} - 5$ (not exceptional) is absent from the first $N_{\min}(L) - 1$ digits, and is the *unique* word with this property (first ending at $N_{\min}(L)$).
  - *Evidence:* Coverage equivalence for $X = E^3$: **Kernel-verified** (`JacobiTripleProduct.eulerCube2_product_coverage_exact` L2544). Absence of $W(L)$: **Kernel-verified** for series (`EulerCubeCoverage.eulerCube2_exact_missing_word` L1338) and **Lean-supported paper proof** for $X$ (one rewrite via `eulerProduct_cube_eq_eulerCubeSum` L2521). Uniqueness of $W(L)$: **Lean-supported paper proof** (§7, all $L \ge 5$), corroborated by Proposition 5.1 ($L \ge 8$) and `independent_check.py` ($L \le 12$). Separate hand proof in §§2–7 (**Paper proof**).

- **Corollary B (§1, `cor:B`; proof in §7):**
  - (i) (**Paper proof**) For $L \ge 5$, $N_{\min}(L) < 2^{2L-1}$ and $N_{\min}(L) = 2^{2L-1}(1 - O(2^{-L}))$, so $U(N) = \frac{1}{2}\log_2 N + O(1)$.
  - (ii) (**Kernel-verified** for series, `eulerCube2_coverage_sharp_bounds` L1476 & `eulerCube2_coverage_rate` L1582; transfers to $X$ via L2521) For $N \ge 251$, $\frac{1}{2}\log_2 N - \frac{1}{2} < U(N) \le \frac{1}{2}\log_2 N + \frac{1}{2} + 18/\sqrt{N}$, hence $U(N)/\log_2 N \to \frac{1}{2}$.
  - (iii) (**Paper proof** for limits and $+\frac{1}{2}$ attainment; **Lean-supported paper proof** for $-\frac{1}{2}$ non-attainment via (ii)) $\limsup_N(U(N) - \frac{1}{2}\log_2 N) = \frac{1}{2}$ (attained infinitely often at $N = 2^{2L-1}$, $L \ge 5$; e.g. $U(512) = 5$) and $\liminf_N(U(N) - \frac{1}{2}\log_2 N) = -\frac{1}{2}$ (never attained for $N \ge 251$; attained at $N = 2$ with $U(2) = 0$).
  - (iv) (**Kernel-verified** for word occurrence via `eulerCube2_coverage_exact_small` L1250 & `eulerCube2_coverage_exact` L1369 + L2521; **Paper proof** for infinite occurrence, disjunctivity, irrationality) Every finite binary word occurs infinitely often in $X$, so $X$ is disjunctive and irrational.

- **Section map of `paper.tex`:**
  - `§1` (`sec:results`): Notation, exceptional-length parametrization and densities ($1/8, 1/5$), Theorem A, Table 1 ($L = 5 \dots 18$), $L = 8$ worked example ($N_{\min}(8) = 28{,}439$, $W(8) = \texttt{01110111}$), Corollary B, Scope.
  - `§2` (`sec:jacobi`): Theorem 2.1 (Jacobi triple product, **External input** to hand proof; **Kernel-verified** in Lean), Theorem 2.2 (Jacobi cube identity by differentiation at $z = -Q$), Corollary 2.3 ($q = 1/2$).
  - `§3` (`sec:digits`): Theorem 3.1 (Block theorem, $0 B_2 B_3 B_4 \cdots$), Lemma 3.2 (Block boundaries for $n \ge 7$).
  - `§4` (`sec:windows`): Lemma 4.1 (Interior windows), Lemma 4.2 (Straddling windows for odd $n \ge 3$).
  - `§5` (`sec:upper`): Proposition 5.1 (10-row hit table for $L \ge 8$, cuts $c \in \{5, 9\}$, strictness $J < D_c$ for $v \ne H - c$), plus $L = 5, 6, 7$ finite/kernel verification.
  - `§6` (`sec:lower`): Proposition 6.1 (Interior, early $J \le 28$, and straddling occurrences of $w_{L,r} = 0 1^{L-2-r} 0 1^r$ for $r \in \{2, 3\}$), Proposition 6.2 (Exceptional-length parametrization $L = n - j + 2$, witness bound $n \le 2L - 2$, and mutual exclusion of $(L,2)$ and $(L,3)$).
  - `§7` (`sec:proofA`): Assembly of Theorem A (including uniform one-window proof of uniqueness for all $L \ge 5$) and Corollary B.
  - `§8` (`sec:prior`): Prior work (Jacobi, Andrews, Erdős, Bugeaud, Adamczewski–Bugeaud, BBCP, Nesterenko, repository results GF-04, GF-16, GF-20, GF-443) and Credits.
  - `§9` (`sec:evidence`): Pinned Lean declarations, single-label evidence table, `independent_check.py` summary, priority/readiness and AI disclosure.
  - `§10` (`sec:open`): Open questions (exact thresholds for $b \ge 3$ and restricted phases, Euler's square $E_2^2$, uniform-in-$r$ remainders).

---

## 2. Concise self-contained proof excerpt (for direct specialist hand-check)

1. **Cube identity (§2, Thm 2.2):** From Jacobi's triple product $\Phi(z) = \prod_{n \ge 1}(1-Q^{2n})(1+zQ^{2n-1})(1+z^{-1}Q^{2n-1}) = \sum_{k \in \mathbb{Z}} Q^{k^2} z^k = \Theta(z)$ ($0 < Q < 1$, $q = Q^2$), factor $\Phi(z) = (1 + Q/z)\Psi(z)$. Then $\Phi(-Q) = 0$ and $\Phi'(-Q) = -\Psi(-Q)/Q = -E(q)^3/Q$. Termwise differentiation of $\Theta$ at $z = -Q$ pairs $k = m \ge 0$ with $k = -m - 1$ (both having exponent $m^2 + m - 1 = 2T_m - 1$ and coefficients summing to $(-1)^{m+1}(2m+1)$), giving $\Theta'(-Q) = -Q^{-1}\sum_{m \ge 0}(-1)^m(2m+1)q^{T_m}$. At $q = 1/2$, $X = \sum_{m \ge 0}(-1)^m(2m+1)2^{-T_m}$.

2. **Block theorem and boundaries (§3, Thm 3.1, Lem 3.2):** For $n \ge 2$, write $2^{T_n}X = I_n + (-1)^n(2n+1) + \tau_n$ with $2^n \mid I_n$. The alternating tail $\tau_n$ has strictly decreasing term magnitudes and first term $(-1)^{n+1}(2n+3)2^{-(n+1)}$, so $0 < |\tau_n| < 1$ for $n \ge 2$ (at $n=2$: $7/8$) with sign $(-1)^{n+1}$. Thus $\lfloor 2^{T_n}X \rfloor = I_n + A_n$ where $A_n = 2n$ ($n$ even, borrow of $1$ from $\tau_n < 0$) and $A_n = -(2n+1)$ ($n$ odd, $\tau_n > 0$). Hence the digits in $(T_{n-1}, T_n]$ form the $n$-bit string $B_n = A_n \bmod 2^n$, with $X \in (0, 1/8)$ and $d_1 = 0$. For $n \ge 7$: even $B_n$ starts $00$ ($2n < 2^{n-2}$) and is preceded by $B_{n-1}$ ending $01$ ($-(2n-1) \equiv 1 \bmod 4$); odd $B_n$ starts $11$ ($2n+1 \le 2^{n-2}$) and is preceded by $B_{n-1}$ ending $00$ ($2(n-1) \equiv 0 \bmod 4$).

3. **Window formulas (§4, Lem 4.1, Lem 4.2):**
   - *Interior* ($h + L \le n$, ending at $J = T_n - h$, $q = \lfloor 2n/2^h \rfloor$): $\operatorname{c}_L(J) = q \bmod M$ ($n$ even) or $M - 1 - (q \bmod M)$ ($n$ odd), where $M = 2^L$.
   - *Straddling* ($n \ge 3$ odd, $1 \le s \le L-1$, $s \le n$, $L-s \le n-1$, ending at $J = T_{n-1} + s$): $\operatorname{c}_L(J) = (A_{n-1} \bmod 2^{L-s})2^s + (2^s - 1 - \lfloor 2n/2^{n-s} \rfloor)$.

4. **Upper bound / hit table (§5, Prop. 5.1):** Fix $L \ge 8$, $M = 2^L$, $H = M/2$, $\tau = \lceil(L+2)/2\rceil$, $\sigma = \lceil(L+1)/2\rceil$, least $g$ with $2^g \ge L+4$, cut $c \in \{5, 9\}$ (assuming $L$ exceptional with witness $n_A \le 2L-2$ if $c=9$), deadline $D_c = T_{M-2c} - 2$:
   - R0 ($0 \le v < \tau$): interior $n = 2((v+1)2^g - 1)$, $h = g+2$ ($n < 2(L+3)(L+4) \le M - 19$ for $L \ge 9$; at $L=8$, $n \le 158 \le 237$).
   - R1 ($\tau \le v \le H - c$): interior $n = 2v$, $h = 2$, ending at $T_{2v} - 2 \le D_c$ with equality iff $v = H - c$.
   - R3 ($H + c \le v \le M - 1 - \sigma$, $t = M - 1 - v$): interior $n = 2t + 1 \le M - 2c - 1$, $h = 2$.
   - R4 ($M - 1 - \sigma < v < M$): interior $n = 2((t+1)2^g - 1) + 1$, $h = g+2$.
   - Central $|d| = |v - H| \le c - 1$: C1 ($d$ even): interior $n = v$, $h = 1$; C2 ($d \equiv 1 \bmod 4$, $d \in \{-7, -3, 1, 5\}$): interior odd $n = H/2 - (d+1)/2 \in [H/2 - 3, H/2 + 3]$, $h = 0$; C3 ($d = -1$): seam $n = 2L+1$, $s = L-1$; C4 ($d = 3$): seam $n = 2^{L-4}+1$, $s = 2$; C5 ($d = 7$, $c = 9$): seam $n = 2^{L-5}+1$, $s = 3$ (valid from $L = 8$: $19 \le 64$; fails at $L = 7$: $11 > 4$); C6 ($d = -5$, $c = 9$): seam $n = n_A \le 2L - 2$, $s = L-1$.
   - Every row satisfies $L \le J$, and every row except R1 at $v = H - c$ has $n \le M - 2c - 1$, so $J \le T_{M-2c-1} = T_{M-2c} - (M-2c) < D_c$.

5. **Lower bound and seam classification (§6, Prop. 6.1):** For $L \ge 6$ and $r \in \{2, 3\}$, let $w_{L,r} = 0 1^{L-2-r} 0 1^r$ (value $v = H - 2^r - 1 \equiv 3 \bmod 4$, $n_r = 2v = M - 2^{r+1} - 2$). It has no $00$, starts with $0$, ends with $11$.
   - *Interior:* $n$ even forces $h \ge 2$ ($q$ odd); $h=2$ gives $n = 2q \ge 2v = n_r$ (equality iff $(n_r, 2)$); $h \ge 3$ gives $n \ge 4v > M > n_r$. $n$ odd excludes $h=1$ ($q$ even) and $h=0$ ($n = q/2$ even), while $h \ge 2$ gives $n > M$.
   - *Early ($J \le 28$):* In the first 28 digits `0000011000101010011001110001`, the only $00$-free windows of length $\ge 6$ are `010101`, `101010`, `0101010`; none contains `11`.
   - *Straddling ($J > 28 = T_7$, block $n \ge 8$):* Even $n$ gives $00$ (if $s \ge 2$) or suffix $10$ (if $s = 1$), both impossible. Odd $n \ge 9$ is preceded by $00$ (Lem 3.2(b)), forcing $L - s = 1$, $s = L - 1 \le n$; Lem 4.2 then equates the code to $v$ iff $\lfloor 2n/2^{n-L+1} \rfloor = 2^r$.

6. **Exceptional lengths and exclusion (§6, Prop. 6.2):** Writing $e = n - L + 1$ and $j = e + 1$, $\lfloor 2n/2^e \rfloor = 4 \iff 2^j \le n < 5 \cdot 2^{j-2}$ with $L = n - j + 2$. Oddness forces $j \ge 3$, $n \ge 9$, $L \ge 8$, and $n \le 2L - 2$ ($2L - 2 - n = n - 2j + 2 \ge 2^j - 2j + 2 > 0$). Counting the $2^{j-3}$ lengths per block $j$ yields lower density $1/8$ and upper density $1/5$. Moreover, $q(n) = \lfloor 2n/2^{n-L+1} \rfloor$ is non-increasing, and if odd $n_3$ has $q(n_3) = 8$ then $2(n_3+2) < 9 \cdot 2^e + 4 < 4 \cdot 2^{e+2}$, so $q(n_3 + 2) < 4$; hence $(L,2)$ and $(L,3)$ cannot both be seamed.

7. **Uniqueness and oscillation (§7):** Extending a prefix from $N_{\min}(L) - 1$ to $N_{\min}(L)$ adds a single length-$L$ window (ending at $N_{\min}(L)$). Since $W(L)$ is absent at $N_{\min}(L) - 1$ and full coverage holds at $N_{\min}(L)$, $W(L)$ must be that unique new window and the unique missing word for every $L \ge 5$. For Corollary B(iii), comparing plateau endpoints gives $\limsup = \frac{1}{2}$ and $\liminf = -\frac{1}{2}$; for every $L \ge 5$, $N_{\min}(L) < 2^{2L-1} < N_{\min}(L+1)$ gives $U(2^{2L-1}) - \frac{1}{2}\log_2(2^{2L-1}) = \frac{1}{2}$ exactly, whereas Corollary B(ii) precludes $-\frac{1}{2}$ for $N \ge 251$.

---

## 3. Formal verification and finite-certificate reproduction

- **Lean 4 pins (commit `3a5340bcc04018353848c9b7a4bef005eb28b91f`, byte-identical to Phase 48 Hail gate `fe205b578969a0dc7b1fb1749f0754317263a1cc`, standard axioms only):**
  - Headline product theorem: [`JacobiTripleProduct.lean#L2544`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/JacobiTripleProduct.lean#L2544) (`eulerCube2_product_coverage_exact`)
  - Jacobi triple product & cube identity: [`JacobiTripleProduct.lean#L2441`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/JacobiTripleProduct.lean#L2441), [`#L2452`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/JacobiTripleProduct.lean#L2452), [`#L2521`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/JacobiTripleProduct.lean#L2521)
  - Series exact coverage, missing word, type-A upper bound, exclusion, controls, sharp bounds: [`EulerCubeCoverage.lean#L1030`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1030), [`#L1057`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1057), [`#L1243`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1243), [`#L1250`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1250), [`#L1338`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1338), [`#L1369`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1369), [`#L1395`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1395), [`#L1476`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1476), [`#L1582`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1582)
- **Standalone exact checker (`independent_check.py`, SHA-256 `505d61b3...beeb`):**
  ```sh
  python3 -I -B papers/candidate-o-euler-cube-coverage-v1/independent_check.py
  python3 -I -B -O papers/candidate-o-euler-cube-coverage-v1/independent_check.py
  ```
  Standard library only, exact integers/`Fraction`, zero floats, zero `assert`, 933,320 checks, byte-identical output across normal and `-O` runs (including brute-force $N_{\min}(L)$ for $1 \le L \le 12$ from $8{,}822{,}099$ bracket-derived digits).

---

## 4. Specific items on which specialist review is requested

1. **Hit table and margins (§5, Prop. 5.1):** Check the partition of $[0, 2^L)$ for $c = 5$ and $c = 9$, the $L = 8$ boundary for R0/R4 and for the $d = 7$ seam C5 ($n = 2^{L-5} + 1$, $s = 3$), and the strict deadline check $J < D_c$ for $v \ne H - c$.
2. **Multi-boundary seam analysis (§6, Prop. 6.1(c)):** Verify that even when a non-interior window crosses multiple block boundaries (with $J > 28$), examining the single final boundary $T_{n-1}$ using Lemma 3.2 forces $n \ge 9$ odd and $L - s = 1$, leaving Lemma 4.2 applicable without any hidden multi-block case.
3. **Exceptional-length parametrization and densities (§1, §6 Prop. 6.2):** Verify $L = n - j + 2$ ($j \ge 3$, odd $2^j < n < 5 \cdot 2^{j-2}$), the witness bound $n \le 2L - 2$, mutual exclusion of $(L,2)$ and $(L,3)$, and the lower/upper densities $1/8$ and $1/5$.
4. **Deductions not in Lean (§7):** Verify the one-window uniqueness deduction for $W(L)$ ($L \ge 5$), attainment of $+\frac{1}{2}$ at $N = 2^{2L-1}$ and non-attainment of $-\frac{1}{2}$ for $N \ge 251$ in Corollary B(iii), and the disjunctivity/irrationality deduction in Corollary B(iv).
5. **Priority and bibliography (§8, `LEDGER.md`, `references.bib`):** Whether any prior literature already studies exact word-coverage prefixes for $E_2^3$, and spot-check the flagged section/page numbers in Jacobi (1829), Andrews (1976), Chan (2011), and BBCP (2004).
