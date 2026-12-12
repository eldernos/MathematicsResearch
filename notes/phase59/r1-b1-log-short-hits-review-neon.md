# R1-B1-LogShortHits-Neon · Cross-provider review of W1-B1-LogShortHits

**Verdict: Accept.**

Reviewed [notes/phase59/w1-b1-log-short-hits-sol.md](w1-b1-log-short-hits-sol.md) and [scripts/phase59_w1_b1_log_sol.py](../../scripts/phase59_w1_b1_log_sol.py) on branch `research/phase-59-classical-digit-distribution` (working HEAD `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`, mathematical baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`). Zero Critical, zero Major, and zero Minor findings; four non-blocking Nits are recorded below. Every step of the unrestricted all-$q = 3^a \ge 9$ transfer inequality for the original Taylor head $Y_i^0$, the short-block splice and carry criterion, the signed Fourier identity, the fixed `atanh` unwrapped anchor and two-word suffix bound, the per-packet adverse origin proof, and the `BA-268` replay at $q = 243$ re-derive cleanly with zero reliance on $\{5, 7\}$ ray removal. The standalone exact verifier replays byte-for-byte in both normal and `-O` modes.

**Provenance.** This is a cross-provider AI review (Gemini 4 Neon). It is **not** independent human peer review. It changes no evidence label, registry entry, or permanent benchmark status. The unrestricted transfer, block splice, unwrapped anchor, and per-packet adverse origin remain **Paper proof**; the $q = 3^2, \dots, 3^9$ and `BA-268` replays remain **Finite certificate**; the discrepancy transfer remains **Conditional** using base-4 normality of $S = \alpha_{2,3}$ as **External input**; and $M \ge c q^{4/5}$ on unbounded packets, `OB-12`, and $D^-(\ln 2; 4) < 1$ remain **Open**. The only file created or edited for this review is this note.

## Exact replay and independent AST audit

Executed locally from the repository root on Windows 11 AMD64, CPython 3.13.13 (no WSL).

| Command | Exit | Stderr (bytes / SHA-256) | Stdout (bytes / SHA-256) |
| --- | --- | --- | --- |
| `python -I -B scripts/phase59_w1_b1_log_sol.py` | 0 | 0 / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 956 / `cd377d38f2d6013d3adfc489842f43ecf0532ea16cda0c0a6e95a548c9acb916` |
| `python -I -B -O scripts/phase59_w1_b1_log_sol.py` | 0 | 0 / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 956 / `cd377d38f2d6013d3adfc489842f43ecf0532ea16cda0c0a6e95a548c9acb916` |

- Script (`scripts/phase59_w1_b1_log_sol.py`): 14,372 bytes, SHA-256 `550159920384141ba0a08e5c75d0e905e95b549e3fb09876275afd9bff5f1f92`, unchanged before and after both runs.
- Stdout byte-identical across normal and `-O` modes (`r1.stdout == r2.stdout`).
- LF-normalized stdout: 946 bytes, SHA-256 `62d6c295eab25136c8b42b23911d0b9782d696038f971db90ac6d677d8157808`.
- Every byte count and SHA-256 matches Section 5 of `notes/phase59/w1-b1-log-short-hits-sol.md` verbatim (including the Hail LF stdout hash).

An independent AST walk of `scripts/phase59_w1_b1_log_sol.py` (separate from the script's embedded `audit` function) confirmed:
- Zero `ast.Div` and zero `ast.Assert` nodes.
- Zero `float` or `complex` literals (`ast.Constant`), names (`ast.Name`), attributes (`ast.Attribute`), or import aliases (`ast.alias`).
- All four `math` imports (`gcd`, `isqrt`, `lcm`, `prod`) are exact arbitrary-precision integer operations.
- All six `ast.Pow` expressions (`3**exponent`, `4**h`, `3**h`, `3**(2*j+1)`, `3**(2*terms+1)`, `4**(len(block)-r)`) have nonnegative integer exponents, and all four `pow(...)` calls are 3-argument modular powers.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

1. **Adverse origin actually attains $M = 0$ on $W_q$ (strengthening the stated $M \le 1$):** In Section 4 (line 129), the proof that $M \le 1$ is completely rigorous as written. In fact, because $3^a - 3^j = 3^j(3^{a-j} - 1)$ is divisible by $\varphi(3^j) = 2 \cdot 3^{j-1}$ for every $1 \le j < a$, Euler's theorem gives $2^{3^a + 1 - 3^j} \equiv 2 \pmod{3^j}$ and hence
   \[
   q G_{q+1} \equiv \sum_{j=1}^a 2 \cdot 3^{a-j} = q - 1 \equiv -1 \pmod q
   \]
   for every $q = 3^a \ge 9$. Since $u_{n+1} \equiv 4 u_n \pmod q$ has period $q/3$ starting from $u_{\text{step }0} = q - 1$, the unique $d = 1$ residue $u_n = (k q - 1)/4$ (satisfying $4 u_n \equiv -1 \pmod q$) always lands at step $q/3 - 1$, strictly outside $W_q$ (which has length $|W_q| \le q/8 + 1/2 < q/3 - 1$ for all $q \ge 9$). Thus the Section 4 translate achieves $M = 0$ on $W_q$ for all sufficiently large $q$, matching the observed $M = 0$ at $q = 243$. Consequently, in `scripts/phase59_w1_b1_log_sol.py:255-256`, the control has zero crossings on $W_{243}$ (and through shift 336), so `if short_control[-1] != r:` executes 0 times in `replay_ba268` (the forward-zero crossing rule is actively exercised on literal $\ln 2$ at $q = 27$, shift 28, and $q = 6561$, shift 7916).
2. **Closed-form block carry predicate and true-block integer check:** `check_blocks` (`scripts/phase59_w1_b1_log_sol.py:64-83`) verifies monotone one-unit splices and exact digit projection against `short_word`, without separately asserting the closed-form criterion $(r \ge r_*) \land ([A]_{4^{s-1-r}} = 4^{s-1-r} - 1)$ or $\lfloor 4^s 2^i R \rfloor \in \{A, A+1\}$. An independent exact script verified both conditions on every block and row across all eight packets $q = 3^2, \dots, 3^9$ with zero discrepancies.
3. **Negative-exponent power guard in `audit`:** The embedded `audit` function (`scripts/phase59_w1_b1_log_sol.py:14-23`) checks `ast.Div`, `ast.Assert`, and `float`/`complex` constants and names, but does not explicitly guard against `ast.Pow` with negative integer exponents (which produce `float` in Python). As noted above, our independent AST walk confirmed every `ast.Pow` in this script has a nonnegative integer exponent and every `pow` call is 3-argument modular `pow`.
4. **Explicit benchmark codes in Section 5 `Open` paragraph:** Line 157 clearly keeps "$M \ge c q^{4/5}$ target, recurrence, and a strict asymptotic discrepancy ceiling" open. Naming `OB-12` and $D^-(\ln 2; 4) < 1$ explicitly there would tighten benchmark cross-referencing, though no scope ambiguity exists.

## 1. Independent re-derivation of the unrestricted transfer ($q = 3^a \ge 9$)

**Paper proof, re-derived.** Fix any $q = 3^a \ge 9$. On $B_q = \{n : q < i = 2n < 3q\}$ (size $q$, even shifts $q+1, q+3, \dots, 3q-1$) and $W_q = \{n \in B_q : i \le 5q/4\}$:

1. **Positive tail with zero $\{5, 7\}$ ray assumptions:** Defining $Y_i^0 = \sum_{1 \le k \le i,\, k \notin \{3, 9, \dots\}} 2^{i-k}/k$ retains every odd-part 5 and 7 term natively. Subtracting $Y_i^0$ from $2^i R$ yields
   \[
   \tau_i = 2^i R - Y_i^0 = \sum_{\substack{k > i \\ k \notin \{3, 9, \dots\}}} \frac{2^{i-k}}{k},
   \qquad 0 < \tau_i < \frac{1}{i+1} \sum_{k=i+1}^\infty 2^{i-k} = \frac{1}{i+1},
   \]
   with strictness from $k \ge i + 2$. No ray cancellation congruence, ratio strip, insertion gap, or comparison mask enters anywhere.
2. **Crossing sign, forward zeros, and room:** Set $x = 2^i R = Y_i^0 + \tau_i$. Since $i \ge q + 1 \ge 10$, $0 < 4\tau_i < 4/11 < 1$. Writing $4x = N + \{4x\}$ with $N = \lfloor 4x \rfloor$, we have $\lfloor 4x - 4\tau_i \rfloor = N - 1$ iff $\{4x\} < 4\tau_i$ (including $\{4x\} = 0$ and excluding $\{4x\} = 4\tau_i$), in which case $C_n \equiv d(Y_i^0) + 1 \pmod 4$. With $h = \lfloor \log_4 q \rfloor - 1$, we have $4^{h+1} \le q < i + 1$. For every $1 \le j \le h$, $4 \cdot 4^j x = 4^j N + 4^j \{4x\}$ has $4 \mid 4^j N$ (as $j \ge 1$) and $0 \le 4^j \{4x\} < 4^{h+1} \tau_i < q/(i+1) < 1$, forcing $C_{n+j} = 0$. Room inside $B_q$ holds for all $q \ge 9$ because $2h \le 4^{h+1} \le q$ (checking $h = 0$: $0 \le 4$; $h = 1$: $2 \le 16$; induction for $h \ge 1$) and $i + 2h \le 5q/4 + q = 9q/4 \le 3q - 1$ (equivalent to $q \ge 4/3$).
   - **Edge cases:** At $q = 9$, $h = \lfloor \log_4 9 \rfloor - 1 = 0$, the successor range $1 \le j \le 0$ is empty, $|W_9| = 1$, and $M \le H + 18$ holds trivially and structurally. At $q = 27$, $h = \lfloor \log_4 27 \rfloor - 1 = 1$, giving the first positive lookahead; $|W_{27}| = 3$ ($i \in \{28, 30, 32\}$), $i + 2h \le 34 \le 80$, and literal $\ln 2$ exhibits an actual crossing at shift 28 with genuine successor digit $C_{15} = 0$.
3. **Exact label clock:** On $B_q$, $G_i = \sum_{3 \le 3^c \le q} 2^{i - 3^c}/3^c$ has $q G_i \in \mathbb{Z}$, so $12 G_i \in (3/q)\mathbb{Z}$ lies at distance at least $3/q$ below $\lfloor 12 G_i \rfloor + 1$. The first omitted core term contributes $12 \cdot 2^{i - 3q}/(3q) \le 2/q$ (equality at $i = 3q - 1$), and the remaining terms ($3^c \ge 9q \ge 3q+2$) are strictly below $12 \sum_{k \ge 3q+2} 2^{i-k}/(3q+2) = 12 \cdot 2^{i-3q-1}/(3q+2) \le 3/(3q+2) < 1/q$. Hence $0 < 12(2^i S - G_i) < 3/q$, proving $b_n = d(3 G_i)$ across all of $B_q$ (including $q = 9$). With $u_n = [q G_i]_q$, $u_n \equiv 2^{i-q} \equiv 2 \pmod 3$, $u_{n+1} = [4 u_n]_q$, and $\{3 G_i\} = [u_n]_Q / Q$ for $Q = q/3$. Since cubing $1 + 3^k v$ ($3 \nmid v, k \ge 1$) gives $1 + 3^{k+1}(v + 3^k v^2 + 3^{2k-1} v^3)$ with $3$-valuation raised by exactly $1$, $\operatorname{ord}_{3^k}(4) = 3^{k-1}$ for all $k \ge 1$. On $Q = 3^{a-1}$, the clock visits all $Q/3 = q/9$ points $\{(9m+6)/q : 0 \le m < q/9\}$ (spacing $9/q$) with period $q/9$, hence exactly 9 times each across the $q$ starts of $B_q$.
4. **Word cylinders, $+9$ constant, and charging:** Because $b_{n+t} = \lfloor 4 \{4^t \theta_n\} \rfloor$ with $\theta_n = [u_n]_Q/Q$, each $h$-word corresponds to a half-open dyadic interval of length $4^{-h}$, which contains at most $\lfloor (q/9)/4^h \rfloor + 1$ points of spacing $9/q$ (strict $< 4^{-h}$ span forces $r - 1 < (q/9)/4^h$). Multiplying by 9 gives multiplicity at most $9\lfloor (q/9)/4^h \rfloor + 9 \le \lfloor q/4^h \rfloor + 9$ on the cyclic packet (valid also at $h = 0$, where the empty word has multiplicity $q \le q + 9$). Partitioning short hits in $W_q$: at most $H$ are true hits; each false hit whose next $h$ labels contain $0$ charges to its first zero-label successor (a genuine hit in $B_q$, which receives at most $h$ such charges); and each remaining false hit maps injectively via $n \mapsto n + 1 \in B_q$ to a cyclic occurrence of one of the $3^h$ zero-free $h$-words. Combining gives
   \[
   M \le (h+1)H + 3^h\big(\lfloor q/4^h \rfloor + 9\big)
   \]
   for every $q = 3^a \ge 9$.
5. **Exact asymptotic constants and linear lookahead:** Since $h > \log_4 q - 2$, $q/4^h < 16$ strictly, so the integer $\lfloor q/4^h \rfloor \le 15$ and $\lfloor q/4^h \rfloor + 9 \le 24$. Combined with $3^h \le 3^{\log_4 q - 1} = q^\alpha / 3$ ($\alpha = \log_4 3$), the error is at most $(24/3) q^\alpha = 8 q^\alpha$. Since $3^5 = 243 < 256 = 4^4$, $\alpha < 4/5$, so $M \ge c q^{4/5}$ eventually forces $H \ge (c/2) q^{4/5} / \lfloor \log_4 q \rfloor$. For any $0 \le k \le h$ (guaranteed by $q \ge 4^{k+1}$), the same argument gives $M \le (k+1)H + q(3/4)^k + 9 \cdot 3^k$; choosing $(3/4)^k \le \eta/4$ and $q \ge \max(4^{k+1}, 36 \cdot 3^k/\eta)$ yields $H \ge \eta q/(2(k+1))$, and the Phase 57 transfer ($1 - \gamma/8$) yields $D^-(X; 4) \le 1 - \eta/(16(k+1))$.

## 2. Signed Fourier identity, short-block splices, and entropy

**Paper proof, re-derived.**
- **Signed Fourier identity:** For $z_n = [d(Y_i^0) - b_n]_4$, $N_j = \#\{n \in W_q : z_n = j\}$, $N_0 = M$, and $\zeta = i$: $\Re S_1 = N_0 - N_2$, $\Im S_1 = N_1 - N_3$, $S_2 = N_0 + N_2 - N_1 - N_3$, so
  \[
  2\Re S_1 + S_2 = 3 N_0 - N_1 - N_2 - N_3 = 4 M - |W_q| \iff 4 M = |W_q| + 2\Re S_1 + S_2.
  \]
  Averaging over an additive shift $v \in [0, 1)$ at the first row adds $4^r v$ at offset $r$, making each quarter measure $1/4$ and yielding exact mean 0 for $2\Re S_1 + S_2$.
- **Short-block splice and carry rule:** For $1 \le s \le \lfloor \log_4 q \rfloor$ rows starting at $i \in W_q$, every intermediate index lies in $(q, 5q/4] \subset (q, 3q)$, so both new slots are noncore and $Y_{i+2(r+1)}^0 - 4 Y_{i+2r}^0 = \alpha_r = \frac{2}{i+2r+1} + \frac{1}{i+2r+2} < \frac{3}{i+1}$. Iterating gives $Y_{i+2r}^0 = 4^r Y_i^0 + \sum_{k<r} 4^{r-1-k} \alpha_k$ with drift $< (4^r - 1)/(i+1)$, so $P_r = 4^{s-r} Y_{i+2r}^0$ increases with span $P_{s-1} - P_0 < (4^s - 4)/(i+1) < q/(q+2) < 1$ for $s > 1$ (and $0$ for $s = 1$). Hence $\lfloor P_r \rfloor = A = \lfloor P_0 \rfloor$ for $r < r_*$ and $A + 1$ for $r \ge r_*$. Because $\lfloor P / m \rfloor = \lfloor \lfloor P \rfloor / m \rfloor$ for every real $P$ (including negative values and exact integers) and positive integer $m = 4^{s-1-r}$, we have $d(Y_{i+2r}^0) = W_r(\lfloor P_r \rfloor)$, and $W_r(A+1) \ne W_r(A)$ iff $[A]_m = m - 1$. Likewise $4^s 2^i R = P_0 + 4^s \tau_i$ with $0 < 4^s \tau_i < q/(i+1) < 1$, so $\lfloor 4^s 2^i R \rfloor \in \{A, A+1\}$ gives the exact true block via the single block-constant choice.
- **Conditional entropy:** Recording the agreement flag $E = \mathbf{1}_{B=C}$ (probability $p$) gives $H(B \mid C) = H(B, E \mid C) \le H_2(p) + (1-p)\log 3$, forcing $p \ge p_0(\delta) > 0$ from any fixed surplus $\delta > 0$ over $\log 3$.

## 3. Fixed atanh anchor, B2 handoff, and finite edge-case checks

**Paper proof & independent edge-case checks.**
- With $e = 3q - 1$, $E^* = \operatorname{lcm}(1, \dots, e)$, $t = e + \lfloor \log_2 E^* \rfloor + 5$ (matching `3*q - 1 + lcm(*range(1, 3*q)).bit_length() + 4` in the script since `x.bit_length() = floor(log_2 x) + 1`), and $m = \lfloor (t+3)/3 \rfloor$, we have $3m \ge t + 1$ and $0 < X - f < \frac{9}{4(2m+1)3^{2m+1}} = \frac{3}{4(2m+1)9^m} < 2^{-3m} \le 2^{-(t+1)} < 2^{-t}$.
- Since $2^t > 16 \cdot 2^e E^*$ and $E'_i \le E^*$, the error $E'_i(2^i f - G_i - t_{i,t}) - J_i = E'_i \sum_{k>t} 2^{i-k}/k - E'_i 2^i(X-f)$ lies strictly inside $(-1/16, 1/(16(t+1)))$ without needing coprimality of $\operatorname{den}(f)$ and $E'_i$.
- On $W_q$, for **every** $q = 3^a \ge 9$, every maximal prime power $p^b \le i$ with $p \ne 3$ is noncore, while among multiples of $q/3$ in $[1, i]$ only $2q/3$ survives, giving $E'_i = \operatorname{lcm}(1, \dots, i)/3$, $(q/3) Y_i^0 \equiv 2^{i - 2q/3 - 1} \pmod 3$, reduced 3-part exactly $q/3$, and reduced odd mask $m_i = M_i/q$. Independently verified in exact rational arithmetic on all rows of $W_q$ at $q = 9, 27, 81$ (in addition to $q = 243$ in the script): every row passed $E'_i = \operatorname{lcm}(1, \dots, i)/3$, exact 3-part $q/3$, exact mod-3 residue, error strictly in $(-1/16, 1/(16(t+1)))$, and $A_+ = A_-$.
- For $A_\pm$, width times $4 \cdot 2^e = 2^{3q+1}$ is $4/(3q) + 2^{3q+1-t} < 4/27 + 2^{-3} < 1$ for all $q \ge 9$. Disagreement at $i \in W_q$ yields a suffix of $(e - i)/2 \ge 7q/8 - 1/2 \ge 7q/9$ starts (valid for $q \ge 36/7$, hence all $q \ge 9$) containing at least 7 full label periods of length $q/9$, each containing at least $\lfloor q/36 \rfloor$ occurrences of every label, giving $H \ge 7\lfloor q/36 \rfloor$ with no asymptotic error term.
- Exact restoration formulas ($P_i - L_i^D$ and $[\lfloor 4\lambda \rfloor + \mathbf{1}_{\{4y\}+\{4\lambda\} \ge 1}]_4$) and the `q = 243` handoff strings (`short == literal == 220330300231210132223323102001`, `labels == 333031123221320012110202300333`, $M = 6$, $H = 56$) match exact replay.

## 4. Adverse control (`BA-268`) and scope

**Paper proof & finite replay verified.**
- In Section 4, Legendre's formula gives $v_p(\binom{r}{k}) \le \lfloor \log_p r \rfloor$, so $\binom{r}{k} \mid \operatorname{lcm}(1, \dots, r)$ and $G \ge 2^r / ((r+1)r^4)$, making $|\delta_i| < 1/(4q(q+2))$ for large $q$ since $i - i_0 < q/4 < q/3 < r$. All 12 pairs $([v]_4, 3 - \lfloor v/3 \rfloor)$ are off-diagonal, giving zero genuine hits on $W_q$. Since $d = q - [4 u_n]_q \equiv 1 \pmod 3$, $d \ge 4$ clears $1/(q+2) > \tau_i$ (no crossing), while $d = 1$ forces $u_n = (k q - 1)/4$ (which occurs at most once on $W_q$, and in fact zero times as noted in Nit 1).
- At $q = 243$, `replay_ba268` reproduces the exact Phase 58 `BA-268` lift (`g` 94-bit, `fresh = 9 * prod(244 < p < 729)`, `z % g != 0`, identical to `scripts/phase58_w2_ex_logpi_sameorigin_astra.py:319-326`), confirming:
  - 47 starts ($244 \dots 336$), 29 adjacent window pairs, **721** overlapping prime-lag incidences preserved across literal, filtered, and translated heads;
  - Literal $M = 6$ with $(\Re S_1, \Im S_1, S_2) = (-1, 3, -4)$ ($2\Re S_1 + S_2 = -6$) vs control $M = 0$ with $(-13, 7, -4)$ ($2\Re S_1 + S_2 = -30$);
  - Control has 0 restored genuine hits across all 47 starts (vs 2 raw filtered hits), 52 genuine hits on full $B_{243}$, and 0 separated lags on the 29 window pairs (vs 9 negative, 7 positive for literal);
  - Fixed `atanh` anchor rejects all **30/30** translated window rows despite matching dyadic and ternary seeds;
  - 5-ray cut gap at shifts 320, 322, 324, effective insertion at 326, normalized jump $4/5$ on $302 \to 328$ (literal lag $< -1/4$ vs control $|{\rm lag}| < 1/4$), and synthetic carry-suffix ambiguity counts `56, 53 >= 42 = 7 * (243 // 36)`.
- **Scope:** The note explicitly preserves **Open** status for $M \ge c q^{4/5}$ on unbounded packets, genuine hit / base-4 digit recurrence (`OB-12`), and $D^-(\ln 2; 4) < 1$, treats $q = 729, 2187, 6561, 19683$ counts ($M = 26, 68, 189, 644$; $H = 192, 558, 1602, 4970$) strictly as finite measurements, and labels Stoneham base-4 normality as **External input**.
