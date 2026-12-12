# Phase 59 R2-Ex · Moving Pell Cuts and Ternary Return Gaps Review (Neon)

**Reviewer:** `R2-Ex-TernaryA1A2-Neon` (Gemini 4 Neon, cross-provider skeptical review of `W2-Ex-TernaryA1A2`).  
**Branch / Baseline:** `research/phase-59-classical-digit-distribution` (verified math baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`, Phase 58 verification receipt `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`).  
**Audited files (read-only; neither edited, no commit made):**
- [w2-ex-ternary-a1a2-sol.md](w2-ex-ternary-a1a2-sol.md)
- [phase59_w2_ex_ternary_a1a2_sol.py](../../scripts/phase59_w2_ex_ternary_a1a2_sol.py)

**Cross-checked references (read-only):** [w1-a1-ternary-multicut-sol.md](w1-a1-ternary-multicut-sol.md), [w1-a2-pell-early-astra.md](w1-a2-pell-early-astra.md), [Phase 58 AC note](../phase58/w2-ex-ternary-ac-sol.md), [Phase 58 A1 note](../phase58/w1-a1-ternary-union-sol.md), [Phase 58 A2 note](../phase58/w1-a2-pell-convergents-astra.md), and occurrence benchmark [`OB-02`](../../docs/benchmarks/occurrence-benchmarks.toml#L35-L53).  
**Replay host:** Windows x86-64, CPython 3.13.13 (Anaconda; local execution, no WSL).

> **Review caveat.** This is a cross-provider AI skeptical review. Cross-model AI review is **not** independent human peer review, and it does not modify any benchmark status or registry entry.

---

## Verdict

**Accept with minor fixes.**

**Finding summary:** `0 Critical`, `0 Major`, `3 Minor`, `4 Nit`.

Every core mathematical deduction in [w2-ex-ternary-a1a2-sol.md](w2-ex-ternary-a1a2-sol.md) is sound and re-derived from scratch below: the single-numerator signed floor correction across three cuts (§1), the grid-shortness theorem showing that any `2` return ending inside A2's certified Pell grid $10 B^2 T \le q$ forces $\ell \le b$ ($d=2$) and $\ell \le b - 1$ ($d=5$)—strictly below A1's backward trigger thresholds $b + 2$ and $b + 3$ (§2), the infinite balanced subfamily $P/4 \le kT \le 3P$ and both disjoint beyond-grid excluding cylinder classes surviving A2's rational-endpoint exclusions (§3), and all signed target transfers and adverse controls (§4). Both isolated Python execution modes (`python -I -B` and `python -I -B -O`) exit `0` with empty stderr, byte-identical 915-byte LF stdout, exact SHA-256 agreement with the note, and a clean independent AST audit (`0` violations). Every finite certificate and adverse control is independently reproduced from scratch, and [`OB-02`](../../docs/benchmarks/occurrence-benchmarks.toml#L35-L53) remains **Open**.

Three **Minor** items require small repairs before final sealing or reuse (none invalidates any proved theorem or any reported finite certificate):
1. A latent **`UnboundLocalError`** on local variable `mesh` in the unexecuted `G_0 = 1` branch of `check_guard` (`scripts/phase59_w2_ex_ternary_a1a2_sol.py`, lines 273–277).
2. An omitted transfer step in §3 justifying why a potential downward floor wrap ($\delta_{m+4L_i} = 1$) between the rational Phase 58 cover cylinder for $z_m = A_m/Q$ and the true irrational tail $u_m = z_m - e_m$ still preserves the hypotheses of (1) and (2) (because $e_{m+4L_i} < 1$ and the template ends in `2 0^p`, which stops the base-3 borrow at position $n + \ell$).
3. An omitted standing hypothesis in §1 (line 35) that cut $a = m + r$ itself ends in a nonzero trit ($a_a \neq 0$, i.e. $3 \nmid P_a$), which is required for $v_3(D_n + 4) = j$, $D_a \equiv 2 \pmod 3$, and $P_b \equiv 1 \pmod 3$ (and is already enforced in §3 and in the verifier).

---

## Classified Findings

### Critical
None.

### Major
None.

### Minor

1. **M1 · Latent `UnboundLocalError` on `mesh` in the `G_0 = 1` branch of `check_guard` ([phase59_w2_ex_ternary_a1a2_sol.py](../../scripts/phase59_w2_ex_ternary_a1a2_sol.py#L273-L277)).**  
   Lines 273–274 read `mesh` (`candidate % (81*mesh)` and `candidate // (81*mesh)`) **before** line 277 defines `mesh = 81**(f+g)`. Bytecode disassembly confirms `LOAD_DEREF mesh` at L273 and L274 precedes `STORE_DEREF mesh` at L277. On the three tested rows (`k = 363, 14281, 373277`), independent `isqrt` confirms `square = 5*(h*3**r)**2 - lower` is genuinely not a perfect square (`lower % 4 = 3` for `k = 363, 373277`, ruling out a square mod 4; `is_sq = False` with `lower % 3 = 0` for `k = 14281`), so line 273 short-circuits to `-1` and line 274 short-circuits on `ceiling_tail >= 0`. Consequently the three reported certificates (`G = 76, 5953, 6227`, `G_0 = 0`) are mathematically accurate, but **any** input where `square` is a perfect square (the only path capable of testing `G_0 = 1`) crashes with `UnboundLocalError`.  
   *Fix:* Move `mesh = 81**(f+g)` above line 273 (e.g., right after `r0 = 4*(f+g)` on line 258) and re-seal the script SHA-256.

2. **M2 · Omitted rational-to-true-root floor-wrap step in §3 ([w2-ex-ternary-a1a2-sol.md](w2-ex-ternary-a1a2-sol.md#L101-L110)).**  
   The Phase 58 avoiding cover of $79^{J-f}$ cylinders partitions the **rational** Pell phase $z_m = A_m/Q$, whereas (1) and (2) constrain the **true** irrational tail $u_m = z_m - e_m$. At template depths $4L_1 \approx \frac{3}{2}m$ and $4L_2 \approx m$, $e_{m+4L_i} = 3^{4L_i} e_m$ exceeds $1/Q$ for Template 1 ($e_{m+4L_1} \asymp 3^{-3m/2} \gg 3^{-2m} \asymp 1/Q$), so $z_m \in [c/3^{4L_i}, (c+1)/3^{4L_i})$ does not force $\lfloor 3^{4L_i} u_m \rfloor = c$: a downward wrap $\delta_{m+4L_i} = 1$ ($\lfloor 3^{4L_i} u_m \rfloor = c - 1$) is possible.  
   *Why the theorem and (5) remain sound:* By §1 (L17), $e_{m+4L_i} < \varepsilon_{m+4L_i} < 1$ across the entire cover ($W \le hR$), so $\lfloor 3^{4L_i} u_m \rfloor \in \{c - 1, c\}$. Because every template word $c$ ends in `2 0^p` ($p \in \{0, 1, 2, 3\}$), subtracting 1 in base 3 borrows only into the terminal `2` at $n + \ell$, turning `2 0^p` into `1 2^p`. This leaves the kept cell, `0002`, $P_a$, $D_a$, the return `2` at $n = a + j$, $P_n$, $D_n$, and all $\ell - 1$ zeros after $n$ identical, while leaving position $n + \ell$ nonzero (`1`), so $u_n < 3^{1-\ell}$ and both (1) and (2) still apply verbatim.  
   *Fix:* Add two sentences in §3 recording this borrow-stopping property under $e_{m+4L_i} < 1$.

3. **M3 · Omitted nonzero-cut hypothesis at $a = m + r$ in §1 ([w2-ex-ternary-a1a2-sol.md](w2-ex-ternary-a1a2-sol.md#L35-L51)).**  
   Line 35 reads *"Suppose the nonzero return after cut $a = m + r$ is a `2` at $n = a + j$, ... and $v_3(D_n + 4) = j$, since $P_a$ is a unit modulo 3,"* omitting A1's standing assumption (`w1-a1-ternary-multicut-sol.md`, L5) that **cut $a$ itself ends in a nonzero trit** ($a_a \neq 0$, i.e. $3 \nmid P_a$). Without $a_a \neq 0$, $3 \mid P_a$ yields $D_a \equiv 0 \pmod 9$, $3 \mid K$, $v_3(D_n + 4) > j$, non-coprime $(U, V)$ with $g = \gcd(D_a, 4)$ for $b \ge 1$, and $P_b \equiv 2 \not\equiv 1 \pmod 3$ on L51. Both §3 (which appends `0002` at L101) and the verifier (`positions` at L208) enforce $a_a \neq 0$, and §2 does not use it.  
   *Fix:* State explicitly on L35: *"Suppose cut $a = m + r$ ends in a nonzero trit, the next nonzero trit is a `2` at $n = a + j$, ..."*

### Nit

1. **N1 · Preamble evidence-label separation ([w2-ex-ternary-a1a2-sol.md](w2-ex-ternary-a1a2-sol.md#L3)).**  
   The final sentence of the opening `**Paper proof.**` paragraph (*"A bounded search also gives genuine target hits and a shared outer-digit prefix that avoids the raw target at its anchor."*) summarizes **Finite certificate** results. Although §4 labels them properly, splitting that sentence under its own `**Finite certificate.**` lead-in makes top-of-file evidence separation strict.
2. **N2 · Explicit small-$a$ thresholds for Template 1 and disjointness ([w2-ex-ternary-a1a2-sol.md](w2-ex-ternary-a1a2-sol.md#L103-L106)).**  
   In Template 1, $\ell_1 > 2(a - j_1) + 5$ holds for all $a \ge 33$ (and all $4 \mid a$ with $a \ge 24$), and disjointness $j_1 = \lfloor 3a/4 \rfloor > \lceil a/2 \rceil = j_2$ holds for all $a \ge 6$ (at $a = 5$, $j_1 = j_2 = 3$). Both hold trivially for large $a$ and are explicitly checked in `check_guard` (L265 enforces $\ell_1 > 2(a - j_1) + 5$ and $3 \le b \le m$, forcing $a \ge 6$).
3. **N3 · Embedded AST audit coverage of `ast.Pow` and `pow` ([phase59_w2_ex_ternary_a1a2_sol.py](../../scripts/phase59_w2_ex_ternary_a1a2_sol.py#L16-L26)).**  
   `audit()` rejects `ast.Div` (including `/=`), `ast.Assert`, and `float`/`complex` constants and identifiers, but does not explicitly guard against negative exponents in `ast.Pow` or 2-argument `pow(a, -b)`. An independent AST inspection of all 56 `ast.Pow` nodes and all 4 `pow(...)` calls confirms every `**` exponent is a provably nonnegative integer and every `pow` call is 3-argument modular `pow(a, e, mod)` returning `int`.
4. **N4 · Slightly conservative gap bound `r + 1` on the symbolic `2222` continuation ([w2-ex-ternary-a1a2-sol.md](w2-ex-ternary-a1a2-sol.md#L112)).**  
   Because $0/1$ ($b_0 = 1, i = 0$) is excluded from every kept cell, each kept cell contains at least one nonzero trit in positions $m+1, \ldots, m+r_0$, and position $m+r$ is `2` followed solely by `2`s. Hence every gap starting at or after $m$ is in fact at most $r - 1$ (or at most $r$ even without excluding all-zero cells), so `r + 1` is valid and harmlessly conservative.

---

## 1. Independent Re-Derivation of §1–§2 (Single Numerator & Grid-Shortness Proof)

### 1.1 Exact Signed Floor Correction and Linked Norms (§1)

For $d \in \{2, 5\}$, $x = \sqrt d$, $\alpha = \lfloor x \rfloor + x$, $\alpha^k = P + qx$ ($P^2 - dq^2 = \sigma = (-1)^k$), and $\alpha^{2k} = p + Qx$:
- $Q = 2Pq$, $p = 2P^2 - \sigma = 2dq^2 + \sigma$, $p^2 - dQ^2 = 1$, $p \equiv -\sigma \pmod{2P}$, $p \equiv \sigma \pmod{2q}$ (unique lift mod $Q$ since $\gcd(P, q) = 1$ and $-\sigma \equiv \sigma \pmod 2$).
- At cut $t$ with $W = 3^t$, $N_t = \lfloor Wp/Q \rfloor$, $A_t = Wp - Q N_t$, the exact error is $Wx - Wp/Q = -e_t$ with $0 < e_t = W/(Q \alpha^{2k}) < W/[Q(p + \lfloor x \rfloor Q)] = \varepsilon_t$. Across the entire cover including its terminal cut $m + H$, $W \le hR \le hQ$ gives $\varepsilon_t \le h/(p + \lfloor x \rfloor Q) < 1$ (since $h \le 2P \le Q \le \lfloor x \rfloor Q$ and $p > 0$).
- Because $dQ^2 = p^2 - 1$ and $QN_t = Wp - A_t$,
  $$F_t := 2pW A_t - A_t^2 - W^2 = (p^2 - 1)W^2 - (Wp - A_t)^2 = Q^2(dW^2 - N_t^2) \ne 0.$$
  Since $0 < e_t < 1$, $Wx \in (Wp/Q - 1, Wp/Q) \subset (N_t - 1, N_t + 1)$, so $P_t = \lfloor Wx \rfloor = N_t - \mathbf{1}_{F_t < 0} = N_t - \delta_t$. With $C_t = A_t + Q\delta_t = Wp - Q P_t$, the same identity yields $D_t = dW^2 - P_t^2 = (2pWC_t - C_t^2 - W^2)/Q^2$ and $u_t = \{Wx\} = C_t/Q - e_t$. Block updates $P_{t+j} = 3^j P_t + w$, $C_{t+j} = 3^j C_t - Qw$, $D_{t+j} = 3^{2j} D_t - 2 \cdot 3^j w P_t - w^2$ hold identically.
- Assuming $a \ge 1$ and $3 \nmid P_a$ (see **M3**), a return `2` at $n = a + j$ and next nonzero trit $w' \in \{1, 2\}$ at $n + \ell$ give $A = 3^j$, $K = AD_a - 4P_a = (D_n + 4)/A > 0$, $v_3(D_n + 4) = j$, $u_n < 3^{1-\ell}$, $D_n < 6x\,3^{n-\ell}$, $K < 6x\,3^{a-\ell} + 4/A$, and $2\Delta_2 - A' w' \Delta_1 = -2w'(2A' + w')$.
- For $j \ge 3$, $b = a - j$, $H_0 = 3^{\max(b, 0)}$, $g = \gcd(D_a, 4)$, $U = 3^{\max(-b, 0)} D_a/g$, $V = 4H_0/g$: $D_a \equiv 2 \pmod 3$ gives $\gcd(U, V) = 1$; $u_a = (2 + u_n)/A < 3/27 \implies 4u_a < 4/9 < 1 \le K \implies U/V - x = (K - 4u_a)/(4 \cdot 3^a) > 0$; $U/V < 3x/2 \implies U/V + x < 5x/2$; $K \le D_n/(A - 4)$ yields equation (1):
  $$0 < (U^2 - dV^2) g^2 (A - 4) 3^\ell < 60 d A H_0^2.$$
  In field 5, $g \in \{1, 4\}$ and $A/(A - 4) \le 27/23$ give $3^\ell < (8100/23)\,3^{2\max(b,0)} < 3^{2\max(b,0)+6}$, hence $\ell \le 2\max(b, 0) + 5$. For $b \ge 0$ and $\ell \ge b + c_d$ ($c_5 = 3, c_2 = 2$), $6\sqrt 5/27 + 4/729 < 1$ and $6\sqrt 2/9 + 4/729 < 1$ give $0 < D_a - 4 \cdot 3^b x < 1$, forcing (2): $D_a = \lceil 4 \cdot 3^b x \rceil$ and $P_b = \lfloor (D_a - 1)/4 \rfloor$.
- **Exact reading from $p/Q$ (L51):** When $b \le m$ and $4h < p + \lfloor x \rfloor Q$, the downward shift $4 \cdot 3^b (p/Q - x) < 4h/[Q(p + \lfloor x \rfloor Q)] < 1/Q$. Because $4 \cdot 3^b p/Q$ has denominator dividing $Q$, subtracting a positive number $< 1/Q$ preserves the ceiling whether or not $4 \cdot 3^b p/Q \in \mathbb{Z}$, giving $\lceil 4 \cdot 3^b x \rceil = \lceil 4 \cdot 3^b p/Q \rceil$. For the floor $P_b = \lfloor 3^b p/Q \rfloor$, $2 \mid Q$ and $\gcd(p, Q) = 1$ ensure $3^b p/Q \notin \mathbb{Z}$, so the fractional part is at least $1/Q$ while the downward shift is $< 1/(4Q) < 1/Q$, preventing wrap. All digit-trigger congruences ($P_b \equiv 1 \pmod 3$, $P_b \equiv 3 \pmod 9$ for $b \ge 2$, and odd $P_b$ vs. even $P_a$ forcing an intervening `1`) check out cleanly.

### 1.2 Grid-Shortness Proof (§2)

Let $B = 3^{r+j}$ at the return ending in `2` ($n = m + r + j$, $3^n = hB = (2P - T)B$), $L_B = \lceil BTx \rceil$, and $J_B = L_B^2 - d B^2 T^2 \ge 1$.
1. **Exact signed lifts over $-BTx$:**
   - Using $P - qx = \sigma \alpha^{-k}$ and $2qx = \alpha^k - \sigma \alpha^{-k}$:
     $$3^n x - 2dBq = -BTx + 2Bx(P - qx) = -BTx + \frac{\sigma B}{q} - \frac{B}{q\alpha^{2k}}.$$
   - Using $2Pp/Q = p/q = 2dq + \sigma/q$ and $p/Q - x = 1/(Q\alpha^{2k})$:
     $$3^n \frac{p}{Q} - 2dBq = -BTx + \frac{\sigma B}{q} - \frac{BT}{Q\alpha^{2k}}.$$
   - Since $\alpha^{2k} \ge \alpha^2 > 5$ in both fields, $T \le q/20$, and $T/Q = T/(2Pq) < 1/q$, both displacements have magnitude strictly less than $\frac{B}{q}(1 + \frac{1}{5}) = \frac{6B}{5q}$ for both $\sigma = \pm 1$.
2. **No-crossing and exact tail lower bound (3):**  
   For the closest integer $a_0$ to $BTx$, $|a_0^2 - d B^2 T^2| \ge 1$ and $BTx + a_0 \le (2\sqrt 5 + 1/2)BT < 5BT$ give $\|BTx\| > 1/(5BT)$. Under the certified grid condition $10 B^2 T \le q$,
   $$\frac{6B}{5q} \le \frac{3}{25 BT} < \frac{5}{25 BT} = \frac{1}{5 BT} < \|BTx\| \le \min(L_B - BTx,\, BTx - (L_B - 1)).$$
   Neither real lift crosses $-L_B$ or $1 - L_B$, so $P_n = N_n = 2dBq - L_B$, and subtracting the displacement bound from $L_B - BTx = J_B/(L_B + BTx) > 5/(25BT)$ gives (3):
   $$u_n = \frac{J_B}{L_B + BTx} + \frac{\sigma B}{q} - \frac{B}{q\alpha^{2k}} > \frac{2}{25 BT}.$$
3. **Strict gap ceiling below A1's backward trigger:**  
   Since $u_n < 3^{1-\ell}$ and $BT \le q/(10B)$,
   $$3^{\ell - 1} < \frac{25 BT}{2} \le \frac{5q}{4B}.$$
   Meanwhile $3^b = 3^{m + r - j} = h \cdot 3^{2r}/B \ge h/B$ and $h = 2P - T \ge 2P - q/20$:
   - **Field 2 ($P \ge q$):** $h \ge \frac{39}{20} q > \frac{5}{4} q \implies 3^{\ell - 1} < \frac{5q}{4B} < \frac{h}{B} \le 3^b \implies \ell \le b < b + 2 = b + c_2$.
   - **Field 5 ($P \ge 2q$):** $h/3 \ge \frac{79}{60} q > \frac{75}{60} q = \frac{5}{4} q \implies 3^{\ell - 1} < \frac{5q}{4B} < \frac{h}{3B} \le 3^{b - 1} \implies \ell \le b - 1 < b + 3 = b + c_5$.

   Thus no `2` return whose endpoint lies in the certified grid can trigger A1's backward `1`, `10`, or parity triggers (in fact $\ell \ge 1$ also forces $b \ge 1$ in field 2 and $b \ge 2$ in field 5 automatically).
4. **Rational-endpoint exclusion and outside-grid requirement (4):**  
   Replacing $B$ by $D \ge 1$ with $20 D^2 T \le q$ gives $\frac{6D}{5q} \le \frac{3}{50 DT} < \frac{1}{10 DT}$, so $\min(\|D u_m\|, \|D A_m/Q\|) > \frac{1}{5DT} - \frac{1}{10DT} = \frac{1}{10DT}$; a closed length-$L$ cylinder containing $i/D$ gives distance $\le D/3^L \le 1/(10DT)$ whenever $3^L \ge 10 D^2 T$, contradiction. Without assuming $10 B^2 T \le q$, $\|BTx\| \le \|3^n x\| + |\delta_1| < u_n + 6B/(5q)$ and $u_n < 3^{1-b-c_d} = 3^{1-c_d} B/(h 3^{2r})$ yield (4):
   $$B^2 T > \frac{q}{6 + 5q\,3^{1-c_d}/(h 3^{2r})}, \qquad r + j + \ell \ge m + 2r + c_d.$$
   In both fields the denominator of the first bound is $< 7 < 10$ (since $5q/(3h) < 1$ in field 2 and $5q/(9h) < 1/7$ in field 5), forcing $10 B^2 T > q$ (outside the certified grid). Since $T \ge 1$ and $h \ge \frac{39}{20} q > q$, $\lfloor \log_3 \sqrt{q/(10T)} \rfloor \le m/2$, and on the balanced subfamily $q/(10T) = O(k)$ gives depth $O(\log k)$.

---

## 2. Independent Re-Derivation of §3 (Infinite Subfamily & Both Beyond-Grid Cylinder Exclusions)

1. **Infinite balanced subfamily $P/4 \le kT \le 3P$:**  
   $\theta = \log_3 \alpha \notin \mathbb{Q}$ since $|N(\alpha^a)| = 1 \ne 3^{2b} = N(3^b)$ for $a, b \ge 1$. Along lower continued-fraction convergents $0 < e = k\theta - n < 1/k$ (with $k \to \infty$), $ke \in (0, 1) \implies l = \lfloor (ke)^{-1/2} \rfloor \ge 1$. Then $(N, K) = (ln, lk)$ has $K \ge k \to \infty$ and
   $$l \le (ke)^{-1/2} < l + 1 \le 2l \implies \frac{1}{4} < l^2 ke \le 1 \implies \frac{1}{4K} < K\theta - N \le \frac{1}{K}.$$
   Relabeling $(N, K)$ as $(n, k)$ and setting $\delta = k\theta - n$, $2P = \alpha^k + \sigma \alpha^{-k}$ and $3^n = \alpha^k 3^{-\delta}$ give $k(2P - 3^n)/P = (\alpha^k/P) k(1 - 3^{-\delta}) + k\sigma \alpha^{-k}/P = 2(k\delta)(\log 3)(1 + o(1)) + o(1)$, whose $\liminf \ge (\log 3)/2 > 1/4$ and $\limsup \le 2\log 3 < 3$. Hence for all sufficiently large $k$ on this unbounded subfamily, $h = 3^n$ is the moving power, $P/4 \le kT \le 3P$, and $20T \le 60P/k < 180q/k \le q$.
2. **Valuation bound and guard cells (field 5):**  
   In both fields, $\alpha^2 \bmod 3$ is a nonzero multiple of $x$, so $v_3(Q_{2k}) = 0$ for odd $k$; for even $k = 2s$, $v_3(Q_4)$ is $2$ ($d = 5$, $Q_4 = 72$) or $1$ ($d = 2$, $Q_4 = 12$), prime-to-3 powering preserves $v_3$, and cubing increases $v_3$ by 1 via $B_0(3A_0^2 + dB_0^2)$, giving $3^v \le \frac{9}{2} k < 18k$. Thus $m \ge v$, $H = 4J = 2m - O(\log k)$, $T \ge P/(4k) > h/(8k)$, $f = O(\log k)$, $B_* = \lfloor \sqrt{q/(20T)} \rfloor \le \sqrt{k/10}$, $M = \sum_{b_0=1}^{B_*}(b_0 + 1) = B_*(B_* + 3)/2 = O(k)$, and the least $g \ge 1$ with $79^g > 2M + 1$ has $g = \log_{79} k + O(1)$. Hence $r_0 = 4(f + g) = O(\log k)$ and $3^{r_0} = 81^{f+g} = O(k^{1.51}) \ll \frac{5}{4} h/k \le 10T$ for large $k$. Each of the $M$ listed fractions $i/b_0$ meets at most two closed depth-$r_0$ cells, leaving $G \ge 79^g - 2M \ge 2$ kept cells. Because any A2 rational-endpoint exclusion for $i/b_0$ ($1 \le b_0 \le B_*$) requires $3^L \ge 10 b_0^2 T \ge 10T \ge 3^{r_0}$ (so $L \ge r_0$), its closed length-$L$ cylinder lies inside its parent depth-$r_0$ closed cell and therefore cannot lie inside any kept cell.
3. **Both beyond-grid excluding cylinder classes and count (5):**  
   Appending `0002`, then `0^{j-1} 2`, then `0^{\ell-1} 2`, then zero-padding `0^p` ($p \in \{0, 1, 2, 3\}$) to length $4L_i = 4\lceil (r + j + \ell)/4 \rceil$ uses only digits `{0, 2}`, avoiding blocks `11` (`0102`) and `12` (`0110`), and sets $a_a = 2$ at $a = m + r$. As noted in **M2**, even if a downward wrap $\delta_{m+4L_i} = 1$ occurs between $z_m$ and $u_m$, $e_{m+4L_i} < 1$ converts only `2 0^p` to `1 2^p`, preserving $P_a$, $P_n$, and $u_n < 3^{1-\ell}$.
   - *Template 1 ($j = \ell = \lfloor 3a/4 \rfloor$):* For $a \ge 33$, $\ell > 2(a - j) + 5$, contradicting (1) for all $G$ kept cells, while $j < a$ and $\ell < n$ sit below individual one-cut ceilings. Depth $4L_1 \le \frac{3}{2} m + O(\log k) \le H$.
   - *Template 2 ($b = \lfloor a/2 \rfloor$, $j = a - b$, $\ell = b + 3$):* Lies within the coarse bound $\ell \le 2b + 5$ (even $\le 2b + 2$ for $b \ge 1$) and forces (2). Since $b \le m$ for large $k$ and $4h < p + 2Q$ holds for all $k \ge 1$, $\lceil 4 \cdot 3^b x \rceil = \lceil 4 \cdot 3^b p/Q \rceil$ and $P_b = \lfloor 3^b p/Q \rfloor$. At cut $m$, $10T \le q$ prevents wrap so $P_m = \lfloor hp/Q \rfloor$ is fixed; the $G$ kept cells yield $G$ distinct positive integers $P_a$, hence strictly decreasing norms $5 \cdot 3^{2a} - P_a^2$, so at most $G_0 \in \{0, 1\}$ cell matches $\lceil 4 \cdot 3^b p/Q \rceil$ (and $G_0 = 0$ automatically whenever $P_b \bmod 3 \ne 1$). Depth $4L_2 = m + O(\log k) \le H$.
   - *Disjointness and count:* For $a \ge 6$, $j_1 = \lfloor 3a/4 \rfloor > \lceil a/2 \rceil = j_2$, so Template 1 has `0` where Template 2 has `2`. Subtracting the $G \cdot 79^{J - L_1}$ and $(G - G_0) \cdot 79^{J - L_2}$ avoiding completions yields (5) cleanly, with $G - G_0 \ge 1$ because $G \ge 2$.

---

## 3. Adverse Controls, Finite Certificates, and `OB-02` Status

All controls and finite certificates were independently reproduced from scratch via $2 \times 2$ matrix Pell exponentiation and `math.isqrt` (without importing the audited script):

- **Adverse control `1`:** Post-saturation ($m \ge v$), unit seed $1 \bmod R$ has anchor phase $h/Q \le 1/q \le 1/(20T) < 1/(10T)$, violating $\|z\| > 1/(10T)$, and fails $1 \equiv -\sigma \pmod{2P}$ (when $\sigma = 1$) or $1 \equiv \sigma \pmod{2q}$ (when $\sigma = -1$) for all $k \ge 2$. Confirmed on all 18 selected rows through $k = 16000$ and at $k = 373277$ (where unit gives `0000` vs. genuine/shorter `0220`).
- **Adverse control `2889/1292` ($d = 5, k = 3$):** Independently verified $P = 38, q = 17, p = 2889, Q = 1292, m = 3, h = 27, T = 49$, failing $20T \le q$ ($980 > 17$) and $kT \le 3P$ ($147 > 114$). Period of $3 \bmod 1292$ is `144`, $[1/8, 1/6]$ visits are `[16, 113, 115, 122]`, and $\lfloor \log_3(Q^2) \rfloor = 13$.
- **Adverse control `BA-267`:** Independently verified for $k \in \{2, 4, 12, 32\}$ via exact discriminant floors $\lfloor (\sqrt{B_0^2 + 4 C_0} - B_0) 3^{\text{cut}} / 2 \rfloor = p \cdot 3^{\text{cut} - 6k}$ across all cuts $6k, \ldots, 8k$ for the varying polynomial $X^2 + B_0 X - C_0$, while for either fixed root $\sqrt d$ ($d \in \{2, 5\}$) the gap $4k$ after cut $2k$ yields $0 < D_{2k} < 6\sqrt d\,3^{-2k} < 1$ ($180 < 3^{4k}$ for $k \ge 2$), contradicting integrality.
- **Finite certificates (moving cuts & guards):**
  - *Exhaustive $1 \le k \le 16000$ census:* Confirmed 9 selected indices per field:
    - $d = 2$ (7 balanced): `k = 5 (m=4, unbal), 91 (73), 177 (142, unbal), 354 (284), 531 (426), 708 (568), 885 (710), 1062 (852), 6281 (5039)`; `links = 255`, `grid-terminal = 1` (`k = 6281`, offsets `(1, 2, 3)`), `triggers = 0`.
    - $d = 5$ (8 balanced): `k = 86 (m=113), 121 (159, unbal), 242 (318), 363 (477), 484 (636), 2092 (2749), 6155 (8088), 10218 (13427), 14281 (18766)`; `links = 274`, `grid-terminal = 2` (`k = 363`, offsets `(0, 1, 3)`; `k = 10218`, offsets `(0, 2, 3)`), `triggers = 0`.
  - *$\sqrt 5$ moving anchors `8088` and `18766`:*
    - $(k, m) = (6155, 8088)$: $r_{8088} \approx 0.2737 \in [4/81, 1/2]$ (inverse branch $j = 2$), exact next two trits `10`.
    - $(k, m) = (14281, 18766)$: $r_{18766} \approx 0.4822 \in [4/81, 1/2]$ (inverse branch $j = 1$, explaining why it misses $J_5 = [1/8, 1/6]$ yet hits $[4/81, 1/2]$), exact next two trits `01`.
  - *$\sqrt 5$ aligned cut `485` ($k = 363, m = 477$, offset `8`):* block value `12` $\in \{11, 12\}$, $r_{485} \in [4/81, 1/2]$, next two trits `01`.
  - *$\sqrt 2$ / $\sqrt 8$ moving cut `710` ($k = 885$):* $z - \varepsilon_{710} > 19/27$, $z < 13/18$, exact next three trits `201` in $\sqrt 2$ and `102` in $\sqrt 8$.
  - *$\sqrt 5$ dense row $k = 373277, m = 490506$:* exact 10-trit word `0220121112`, shared shorter-multiplier block `0220` (`24`), unit phase `0000`, raw-union membership across offsets `0..4` is `(False, False, False, True, True)` (avoiding at `(0, 1, 2)`).
  - *$\sqrt 5$ guard rows (`k = 363, 14281, 373277`):* independently reproduced $(f, g, B, G, G_0, J, L_1, L_2) = (0, 1, 2, 76, 0, 238, 184, 124)$, $(0, 2, 30, 5953, 0, 9382, 7045, 4699)$, and $(1, 2, 62, 6227, 0, 245252, 183950, 122636)$ via direct rational-endpoint marking, confirming $G_0 = 0$ on all three.
  - *Downward floor wrap ($d = 5, k = 2, t = 8$):* $p = 161, Q = 72$, $\lfloor 3^8 p/Q \rfloor = 14671$ vs. $\lfloor 3^8 \sqrt 5 \rfloor = 14670$ ($\delta_8 = 1$).
- **Link & `OB-02` check:** All 8 relative Markdown links and all 4 section anchors in [w2-ex-ternary-a1a2-sol.md](w2-ex-ternary-a1a2-sol.md) resolve to existing targets; baseline commits `530d2a864d` and `2a5b64e050` exist in git history; [`OB-02`](../../docs/benchmarks/occurrence-benchmarks.toml#L35-L53) remains **Open** (`known_infinite_occurrence = "Open"`, `strength_class = "open"`, `evidence = "Open"`), matching §4 (`**Open.**`, L143).

---

## 4. Dual-Mode Local Replay & Independent AST Audit

Both required commands were executed locally on Windows x86-64 (CPython 3.13.13, Anaconda; no WSL):

```sh
python -I -B scripts/phase59_w2_ex_ternary_a1a2_sol.py
python -I -B -O scripts/phase59_w2_ex_ternary_a1a2_sol.py
```

| Check | Result | Note Value | Status |
| --- | --- | --- | --- |
| Exit code (`-I -B` / `-I -B -O`) | `0` / `0` | `0` / `0` | Exact match |
| Stderr (`-I -B` / `-I -B -O`) | `0` B (`b""`) / `0` B (`b""`) | empty | Exact match |
| Stdout length & line endings | `915` B / `915` B, ASCII LF (no CRLF) | `915` B, LF | Exact match |
| Byte-identical stdout across modes | `True` | identical | Exact match |
| Script size & SHA-256 | `16,818` B · `bc511446e4d0f87c1e7d1b7eb911d546021a19bee4c3bd02d1d85c3faac895a2` | `bc511446e4d0f87c1e7d1b7eb911d546021a19bee4c3bd02d1d85c3faac895a2` | Exact match |
| Raw stdout SHA-256 (`-I -B`) | `6a9d0c60281ac418ceba31ad02d9c758411905b98593004e332002916878da1b` | `6a9d0c60281ac418ceba31ad02d9c758411905b98593004e332002916878da1b` | Exact match |
| Raw stdout SHA-256 (`-I -B -O`) | `6a9d0c60281ac418ceba31ad02d9c758411905b98593004e332002916878da1b` | `6a9d0c60281ac418ceba31ad02d9c758411905b98593004e332002916878da1b` | Exact match |
| Independent AST audit | `0` hits for `float`, `complex`, `ast.Div` (incl. `/=`), or `ast.Assert`; imports strictly `{ast, fractions.Fraction, itertools.product, math.gcd, math.isqrt, pathlib.Path, sys}`; all 56 `ast.Pow` exponents provably nonnegative integers; all 4 `pow()` calls 3-argument modular | `9` negative fixtures | Pass (see **M1**, **N3**) |
