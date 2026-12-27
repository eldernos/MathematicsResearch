# Phase 92 · Package F Independent Adversarial Review (`notes/phase92/Continuing/`)

- **Reviewed target:** Phase 92 Package F (`notes/phase92/Continuing/README.md`, `notes/phase92/Continuing/verify.py`, `notes/phase92/Continuing/expected.txt`, `notes/phase92/Continuing/.gitattributes`)
- **Base commit:** `d6e63475945b58d79451e064fbbcfc0cd9955980`
- **Scope note:** Finite checks certify only their stated finite inputs and never establish asymptotic normality or infinite prime laws. Cross-model review is internal audit and is **not** independent human peer review.

---

## Executive Verdict

**`ACCEPT WITH MINOR NOTES`**

- **Blocker:** 0
- **Major:** 0
- **Minor:** 3

Both the **F1** conditional-entropy obstruction ($H(w_p \mid S_p) \le \log_2 6$ for large $k$ and the exact covariance missing-premise decomposition) and the **F2** deterministic continuing-state pool-permuted greedy construction (simultaneous ordinary + retained reciprocal binary blocks, arbitrary odd affine multipliers $|a| \ge 3$ from `GF-655`, adaptive-past bad-set cap, all-prefix passage, bit-complexity bounds, and Phase 31 D5 comparison) withstand adversarial audit. The finite certificate replays byte-for-byte identically from an isolated scratch directory under both `python -I -B` and `python -I -B -O`, and independent from-scratch re-implementations match every F1 row ($k = 2 \dots 12$) and every F2 greedy selection trace ($k = 2 \dots 10$). Three strictly minor expositional/defensive notes are recorded below.

---

## Findings Summary

### Blocker
- *None.*

### Major
- *None.*

### Minor

1. **Minor-1 (F1 parenthetical proof of $\operatorname{ord}_{2^k}(3) = 2^{k-2}$ omits the base valuation $v_2(3^2 - 1) = 3$).**
   - *Location:* `notes/phase92/Continuing/README.md`, §F1 ("An arithmetic conditional entropy test on consecutive primes").
   - *Details:* The parenthetical justification states that the unit group has power-of-two size, $3$ has order two modulo $8$, and each further squaring adds one to the valuation of the difference from $1$ since odd squares are $1 \pmod 8$. Those three premises alone are also satisfied by $a = 7$ ($7 \not\equiv 1 \pmod 8$, $7^2 = 49 \equiv 1 \pmod 8$), yet $v_2(7^2 - 1) = v_2(48) = 4$ yields $\operatorname{ord}_{2^k}(7) = 2^{k-3}$ for $k \ge 4$ rather than $2^{k-2}$. The exact equality $\operatorname{ord}_{2^k}(3) = 2^{k-2}$ ($k \ge 3$) requires the base check $v_2(3^2 - 1) = v_2(8) = 3$ (i.e., $3^2 \not\equiv 1 \pmod{16}$), after which $x \equiv 1 \pmod 4 \implies v_2(x+1) = 1$ gives $v_2(x^2 - 1) = v_2(x - 1) + 1$ at each squaring. The claimed order itself is true and already proved with the exact base step in `GF-651` Lemma 2.4(2) and `GF-655`.

2. **Minor-2 (F1 entropy-splitting inequality implicit positivity convention for $\log_2(C_* 2^k e^{-ck})$).**
   - *Location:* `notes/phase92/Continuing/README.md`, §F1 ("An arithmetic conditional entropy test on consecutive primes").
   - *Details:* Splitting by the bad indicator $B = A(S_p, p)$ with $\delta = \Pr(B = 1)$ gives
     $$H(w_p \mid S_p) \le H(B \mid S_p) + (1 - \delta) H(w_p \mid S_p, B = 0) + \delta H(w_p \mid S_p, B = 1) \le 1 + k + \delta\bigl(\log_2 C_* - c k / \log 2\bigr).$$
     When $\delta > 0$, at least one state admits at least one bad prime, forcing $C_* 2^k e^{-ck} \ge 1$ so $\log_2(C_* 2^k e^{-ck}) \ge 0$ is valid; when $\delta = 0$, the product $\delta(\log_2 C_* - c k / \log 2)$ vanishes and leaves $H(w_p \mid S_p) \le 1 + k$, which still holds. Making the $\delta > 0 \implies C_* 2^k e^{-ck} \ge 1$ case split explicit would prevent a reader from questioning $\log_2$ of a cap below $1$.

3. **Minor-3 (`verify.py` minor defensive edge cases not exercised in the committed run).**
   - *Location:* `notes/phase92/Continuing/verify.py` (`primes`, `controls`, `score`).
   - *Details:*
     - `primes(k)` checks `range(1 << (k - 1), 1 << k)` with `range(2, isqrt(p) + 1)`, which would return `[1]` if invoked at `k = 1`; all actual invocations run for $k \ge 2$ (the smallest prime bit-length).
     - `controls()` explicitly checks invalid-parameter rejection for `(1, -1, 0, 1)`, `(3, 2, 0, 1)`, and `(3, 1, 0, 2)` ($a = 1$, even $d$, even $m$), omitting explicit control calls for $a = -1$ and even $a$ (both are nonetheless rejected by `a % 2 and abs(a) >= 3` inside `cut`).
     - During candidate scoring, `score()` passes full `(a, d)` to `cut(data, low(state, len(w)), w)` without reducing `a, d` modulo $2^k$ per width (unlike the README's asymptotic bit-machine accounting); parity outputs are mathematically identical by 2-adic precision survival, and the finite script makes no asymptotic timing claim.

---

## Detailed Audit

### 1. F1 Obstruction ($H(w_p \mid S_p) \le \log_2 6$) and Missing Premise

- **Orientation and affine cut mechanics:** High-first printed binary prime words (`10 11 101 111 1011 ...`) are read chronologically as successive low-order bits of one auxiliary 2-adic integer, with $X(w) = \sum_{i < k} 2^i w_i$ (independently checked: $w_{11} = \texttt{1011}$ gives $X(\texttt{1011}) = 1 + 4 + 8 = 13$). The lifting identity $T^t(D + 2^t z) = C + M z$ with $C = T^t(D)$, $M = 3^J$, parity $e = (C + M b) \bmod 2$, and update $(C', M') = ((3^e(C + Mb) + e)/2, 3^e M)$ holds by induction on $t$. Losing at most $1$ bit of offset precision per division guarantees that $S_p = (C, M) \bmod 2^k$ determines the next $k$ parities $E_{S_p}(w_p)$. Small-prime examples at $p = 3$ and $p = 5$ (including history swap $(2,3)$ vs $(3,2)$ giving $(8,9) \mapsto \texttt{100}$ vs $(13,27) \mapsto \texttt{001}$, and $(1,3) \mapsto \texttt{01}$ at $3$ differing from both resets `11`) were verified by hand and match.
- **State-fibre bound `6` (adversarial counterexample check):**
  - Across any width-$k$ ordering $(p_1, \dots, p_{n_k})$ of $P_k$ ($k \ge 3$, so $2 \notin P_k$ and every $p \in P_k$ has an actual predecessor $p^-$), incoming odd-step counts satisfy $J_1 \le J_2 \le \dots \le J_{n_k}$ and $J_{n_k} - J_1 \le k(n_k - 1)$ (unconditionally, without assuming anything about prime gaps, incoming offsets, or output frequencies).
  - Since $\operatorname{ord}_{2^k}(3) = 2^{k-2}$ for $k \ge 3$ (see Minor-1 on the parenthetical justification), any fixed slope residue $m \equiv 3^J \pmod{2^k}$ corresponds to at most $1 + \lfloor k(n_k - 1)/2^{k-2} \rfloor$ distinct exact exponents $J$ in $[J_1, J_1 + k(n_k - 1)]$. By PNT (declared `External input`), $k(n_k - 1)/2^{k-2} = 4 k(n_k - 1)/2^k \to 2/\ln 2 \approx 2.88539 < 3$, so eventually at most $1 + 2 = 3$ exact exponents occur per slope residue. (Independently checked across $3 \le k \le 21$: the ratio peaks at $2.977051$ at $k = 14$ and never reaches $3$ in that range.)
  - For each exact exponent $J_*$, the indices $\{i : J_i = J_*\}$ form a single contiguous run. Every index $i$ strictly before the last index of that run satisfies $J_{i+1} = J_i$, hence outputs $0^k$, forcing $C_i + M_i X(w_{p_i}) \equiv 0 \pmod{2^k}$. At a fixed residue $s = (c, m) \bmod 2^k$, oddness of $m$ uniquely determines $X(w_{p_i}) \equiv -m^{-1} c \pmod{2^k}$, and injectivity of $p \mapsto w_p$ allows at most one such prime. Allowing at most one additional slot for the final index of the run yields at most $2$ primes per exact exponent, hence at most $3 \times 2 = 6$ primes per incoming residue $s$ for all sufficiently large $k$, and $H(w_p \mid S_p) \le \log_2 6$.
  - No counterexample is possible for $a = 3$ and any within-width permutation once $k(n_k - 1) < 3 \cdot 2^{k-2}$. (Note: at $k = 2$ where $\operatorname{ord}_4(3) = 2 \ne 2^{2-2}$, reversing $P_2$ to $(3, 2)$ produces a genuine residue collision at $(0, 1) \bmod 4$, confirming the necessity of $k \ge 3$; `verify.py` properly guards the fibre inequality by `if k >= 3:`.)
- **Post-selected control, covariance identity, and missing premise:**
  - Replacing offsets post-hoc by $C_{\text{forced}} = -M_p X(w_p) \bmod 2^k$ while preserving slopes $M_p$ determines $X(w_p) \equiv -M_p^{-1} C_{\text{forced}} \pmod{2^k}$ uniquely (hence $H(w_p \mid S_p^{\text{forced}}) = 0$ and all $n_k$ forced states are distinct) and forces $E = 0^k$ everywhere (failing the output-one test at $\epsilon = 1/4$ on every prime).
  - Under the uniform adjacent-pair law on $P_k$, summing $\mathrm{Cov}(\mathbf{1}_{S_p = s}, A(s, p))$ over all $s$ yields $\Pr(A(S_p, p) = 1) - \sum_s \Pr(S_p = s) \frac{1}{n_k}\sum_{r \in P_k} A(s, r)$ identically. Since the uniform fixed-state bad-word cap bounds the second term by $O(k e^{-ck})$ even for the post-selected control, an $o(1)$ bound on this covariance sum for every fixed test is accurately identified as the first missing premise for the diagonal estimate $\sum_{p \in P_k} A(S_p, p) = o(n_k)$ (which, combined with the all-prefix accounting of §F2, suffices for normality).
  - Clean separation from `BA-352` (paused natural reciprocal-prime sum carry-chain barrier) and `BC-48` (decimal Copeland–Erdős constant) is maintained throughout, with zero benchmark modifications.

### 2. F2 Constructive Continuing Permutation

- **State-uniform bad-word cap $B_{k, j} = C_j 2^k e^{-c_j k}$:**
  - Input marginal test at $\eta = 1/(2(j+2))$: splitting the $h = k - \ell + 1 \ge 1$ window starts into residue classes modulo $\ell$ gives disjoint independent windows per class, each nonempty class of size $\ge \lfloor h/\ell \rfloor$. Deviation of the weighted mean forces some nonempty class to deviate by $> \eta$; Hoeffding plus a union bound gives failure probability $\le 2\ell\,2^\ell \exp(-2\eta^2 \lfloor h/\ell \rfloor)$ (vacuously $\ge 1$ even when $h < \ell$).
  - Output marginal and aligned product tests: `GF-651` Theorem 2.2 (shortcut) and `GF-655` D1 (all odd $|a| \ge 3$, odd $d, M_0$, arbitrary integer $C_0$, including negative parameters) apply at fair input $\alpha = 1/2$, bounding $|f(E; v) - 2^{-\ell}| \le \eta$ and $|f(w, E; u, v) - 2^{-\ell} f(w; u)| \le \eta$ outside an exponentially small fraction uniformly in the incoming state. Combining with the input bound yields $|f(w, E; u, v) - 4^{-\ell}| \le (1 + 2^{-\ell})\eta \le \frac{3}{4(j+2)} < \frac{1}{j+2}$. Enlarging prefactors absorbs $j \le k < n_0$.
- **Nested levels, adaptive-past availability, and pool sum:**
  - Level $j+1$ tests a superset of tuples ($\min(j+1, L_k) \ge \min(j, L_k)$), a superset of lengths ($1 \dots j+1$), and a strictly tighter tolerance ($1/(j+3) < 1/(j+2)$), so passing sets are nested.
  - At every step inside pool $i$ (initial size $m_i$) where $r > \lfloor B_{k, j} \rfloor$ candidates remain, at most $\lfloor B_{k, j} \rfloor$ primes in $P_k$ fail level $j$ at the *actual* current state vector (regardless of adaptive history), so at least one remaining candidate passes level $j$, forcing the greedy winner to attain level $\ge j$.
  - Hence at most $\min(m_i, \lfloor B_{k, j} \rfloor)$ slots in pool $i$ fall below level $j$ (covering empty pools with $0$, singleton pools with $1$ when $B_{k, j} \ge 1$ and $0$ when $B_{k, j} < 1$). Summing over at most $2^{s_k}$ pools gives $\le 2^{s_k} B_{k, j} = C_j 2^k \exp(s_k \log 2 - c_j k) = o(2^k / k)$ since $s_k = o(k)$ and $c_j > 0$ is fixed for fixed $j$. No prime-distribution hypothesis inside individual pools is used.
- **Non-circularity and all-prefix passage:**
  - The greedy selector evaluates only the exact cleared-denominator integer inequality $(j+2)|q^\ell u - h| \le h q^\ell$ on finite remaining pools; it never computes $C_j$, $c_j$, or a convergence modulus for $s_k / k$.
  - For any prefix $N$ ending inside width $K$, completed width $K - 1$ gives $N \gg 2^K$ and PNT gives $N = O(2^K)$. Early widths ($k < \max(j, 2^{r-1})$ for list entry $r$) contribute $O_{j,r}(1)$ bits; bad blocks through $K$ contribute $\sum_{k \le K} o(2^k) = o(2^K) = o(N)$ bits; the incomplete final block contributes $\le K = o(N)$ starts; seam crossings contribute $\le (\ell - 1)\sum_{k \le K} n_k = O_\ell(2^K / K) = o(N)$ starts; and complete good blocks contribute total count error $\le (N - \ell + 1)/(j+2)$. Sending $N \to \infty$ and then $j \to \infty$ gives all-prefix base-$4$ joint normality (and base-$2$ marginal normality) for every fixed tuple on both streams.
- **Simultaneous ordinary + retained reciprocal blocks on separate continuing states:**
  - Reciprocal injectivity holds at $k = 2$ ($r_2 = \texttt{00}, r_3 = \texttt{10}$) and for $k \ge 3$ ($\frac{2^{2k-1}(p' - p)}{pp'} > 1$ with no wraparound, matching `GF-590` Lemma 2.1), so pullback multiplicity is $1$ on both rows.
  - Because level $j$ tests only the fixed menus plus at most the first $\min(j, L_k) \le j$ enumerated entries on each input, the bad-set union at fixed $j$ is finite and uses no uniformity across unbounded $v_2(a^2 - 1)$ (the note rightly observes that testing all $L_k$ admitted entries already at level $1$ would break the argument).
  - The note explicitly confines the theorem to separate pair laws, explains why pair normality cannot imply $4$-row independence (duplication and odd-scalar orbit scaling $(d, C_0, M_0) \mapsto (\lambda d, \lambda C_0, \lambda M_0)$), and explicitly withholds any inference for infinite reciprocal tails or `BA-352`.
- **Multi-partner admission, bit complexity, lookahead, and D5 comparison:**
  - Admission schedule $L_k = 1 + \lfloor \log_2 k \rfloor$ with full-history replay ensures every admitted record is defined from site $0$ without resets.
  - Bit-cost accounting checks out: state magnitudes grow by at most $2^{b+2}$ per site ($O((t+1)b)$ bits), exact carries and admission replays cost $O(A b^2 N^2)$, per-visit scoring with $O(k)$-bit reduced residues and pairwise window grouping costs $O(A k^5)$, summing over all $k \le K$ with $n_k = O(2^k/k)$ and $4^K = O(N^2)$ gives $O(A N^2 K^3)$, and trial division through width $K$ costs $O(2^{3K/2} K^2)$. With $A = O(1 + \log K)$ and $b = O(K)$ (including the $k$-step enumerator simulation for arbitrary total computable lists), prefix generation is polynomial in $N$ for polynomial-time schedules $s_k$.
  - Pool lookahead of at most $2^{k - s_k}$ integers ($k m_i$ prime-word bits), relative value displacement $\le 2^{1 - s_k}$, and PNT relative rank displacement $O(k 2^{-s_k})$ (with no claim of bounded-delay online reordering) are accurate.
  - Random-permutation bound $\mathbb{E} Z_{k,j} \le \frac{2^{s_k} B_{k,j}(1 + \log n_k)}{n_k} \le D_j e^{-\gamma_j k}$ and Phase 31 D5 computable-existence deduction (with total truncation guess $m = G(s+G)$ yielding $G 2^{-m/G} = G 2^{-G} 2^{-s} \le 2^{-s}$ and zero product mass on any fixed order) are verified.

### 3. Code Audit and Independent Replay

- **Isolated scratch replay (`python -I -B` and `python -I -B -O`):**
  - Copied `notes/phase92/Continuing/verify.py` to an isolated temporary scratch directory outside the repository and ran under Python 3.13.13 in both normal (`-I -B`) and optimized (`-I -B -O`) modes.
  - Both runs exited with status `0` and `0` bytes on stderr.
  - Both stdout streams matched `notes/phase92/Continuing/expected.txt` byte-for-byte: length `5,628` bytes, SHA-256 `bada8c1c1ad5ccf8779d0a2be22ae9be353c3bdbc03f11d910fe09d918984b79`.
- **Static AST and line-ending audit:**
  - AST inspection of `notes/phase92/Continuing/verify.py` confirmed: `0` `assert` statements (all checks raise `ValueError` via `check()`), `0` floating-point literals, `0` true-division (`/`) operators, and `0` references to `float`.
  - All four files under `notes/phase92/Continuing/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`) have pure LF line endings (`0` CR bytes).
- **Independent from-scratch verification:**
  - Wrote a standalone scratch verifier (using an independent sieve, raw integer `T^t` verification against the affine lift for $k \le 6$, direct `fractions.Fraction` discrepancy tests, and direct integer orbit iteration) and verified:
    - Exact agreement with every F1 table row (`k`, `n`, `states`, `max-fibre`, `bad`, `product-numerator`, `covariance-numerator`) for $k = 2 \dots 12$.
    - Exponent-span bound $k(n_k - 1)/2^{k-2} < 3$ across $3 \le k \le 21$, plus $\operatorname{ord}_{2^k}(3) = 2^{k-2}$ vs $\operatorname{ord}_{2^k}(7) = 2^{k-3}$ ($k \ge 4$), and reversed-order prime fibre checks ($k = 2 \dots 12$, confirming the $k = 2$ collision at $(0, 1) \bmod 4$ and max fibre $1$ for $k = 3 \dots 12$).
    - Exact agreement with every F2 greedy pool selection trace (`ordinary`, `dual`, `many`, and `singleton`) across all widths $k = 2 \dots 10$ (including every winning prime, winning level, and visit count).
