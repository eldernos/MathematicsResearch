# Phase 94 G1 · Independent Adversarial Review (`notes/phase94/Binary/`)

**Audited commit:** `4598a46668e6d1ddc882fb2714bc1a1768b69658` (package-declared base `08b0ee98d904eb35add3838b6618a78c3519f707`, verified tree `c1a9df61a77a84996270759b5d0000759b7eb261`)  
**Scope:** Independent cross-family mathematical and code review against `AGENTS.md`, `docs/phase94-dispatch.md` (§G / G1), all four files in `notes/phase94/Binary/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`), plus inherited inputs `notes/phase91/Binary/README.md` (`GF-650`), `notes/phase92/Binary/README.md` (`GF-661`), and `notes/phase93/Binary/README.md` (`GF-673`).

| Component | Verdict |
| --- | --- |
| **$p = 0$ / $Q < 4P$ theorem** (§§2–4) | **ACCEPT** |
| **R3 & R5 full elimination** (§§4–5) | **ACCEPT** |
| **R2 & R4 tightening & open boundary** (§§2, 5, 7) | **ACCEPT** |
| **Scan & Verifier** (§6, `verify.py`, `expected.txt`) | **ACCEPT WITH MINOR NOTES** |

**Finding counts:** **Blocker: 0 · Major: 0 · Minor: 2**

**Evidence & standing disclaimers:** The general exclusions ($p = 0$, $Q < 4P$, full elimination of R3 and R5, and tightened conditions on R2 and R4) are **Paper proof** conditional on the cited Phase 90–93 inputs (`GF-645`, `GF-646`, `GF-650`, `GF-661`, `GF-673`); no Lean 4 formalization is claimed and no benchmark status changes. The **Finite certificate** (`verify.py`) and independent finite checks certify **only their stated finite inputs** and supply no universal proof or extrapolation. This is an automated cross-model review; **cross-model review is not independent human peer review**.

---

## 1. Findings

### Blocker (0)

None. Every main mathematical step reconstructs cleanly from first principles, and no edge case (including $p > 0$, $D = 1$, $v_1 = u$, $d_0 = 1$, $5 \mid d$, $\epsilon = \pm 1$, or non-Fermat/Wieferich primes) breaks the proofs.

### Major (0)

None.

### Minor (2)

1. **`notes/phase94/Binary/verify.py:295` — Finite test of Fact (8) skips $r \mid H$.**  
   In `arithmetic()`, the loop checking Fact (8) (`(h*S - P) % (power*r) == 0`) filters `if P % h or h % r or pow(2, h, r) != 1: continue`, skipping divisors $h$ divisible by $r$. Every invocation of Fact (8) inside §3 does satisfy $r \nmid H$ (either $\gcd(H, d) = 1$ for $H \in \{l, Q - 2l\}$, or $H = 4, r = 5$), so all used cases are covered; however, Fact (8) itself (`notes/phase94/Binary/README.md:163-168`) is stated and valid for **all** $H \mid P$ with $r \mid 2^H - 1$, including $r \mid H$.  
   *Resolution test:* Dropping `h % r` from line 295 (or adding a comment scoping the check to $\gcd(h, r) = 1$) still passes every odd modulus $3 \le d \le 799$; independently verified across all $1\,030$ pairs $(d, r, H)$ for odd $3 \le d \le 500$, including all $200$ cases with $r \mid H$.

2. **`notes/phase94/Binary/README.md:75,133` — Two minor expository clarifications in §2.**  
   - At `README.md:75`, the $G$-kink tilts $\xi_j$ are called "breakpoint tilts", which slightly echoes the sweep breakpoints $u_i$ of §1 (though the parenthetical "(the threshold formulas below)" resolves the reference).  
   - At `README.md:133`, the unscaled-integral proof of $\nu E \equiv P(N_{j+D} - N_j) \pmod d$ at all primes of $d$ writes that every localized kink gives a single shifted 5-bit block ($5 \mid N_+ - N_-$ and $5q\xi \in \mathbb{Z}$) without explicitly pointing back to the 5-interval lift table (`README.md:98-107`) to note why the $\beta$-threshold ($m_\beta = 28\,760\,941$) is never hit on the invariant lift in $I$ (row 0 ends at $\alpha + 2t < \beta$, row 2 starts at $\alpha + 4t > \beta$, and rows 1, 3, 4 lie below $\alpha < \beta$).  
   *Resolution test:* Optional editorial polish only; mathematically sound as written since the table and `graph()` already certify avoidance of $\beta$ on all six affine pieces across $I$.

---

## 2. Hostile Mathematical Reconstruction

### 2.1 Setup, three objects, and exact four-power reduction (§§1–2)

The note strictly preserves the three separate objects — the cut $t = a/q$ ($q = 2^p d$, $d > 1$ odd, $\gcd(a, q) = 1$), the active endpoint set $Z(t) = \{z : H(t, z) = \Psi(t)\} \subset J$, and the global minimum $M = \min_t \Psi(t)$ — and the three distinct proof obligations (local piece-score equality, global activity across all pieces at $t$, and global minimization over all cuts).

- **Additive order $Q$ and modular inverse $n$:** Since $\gcd(a, q) = 1$, $\gcd(q + a, 2q) = \gcd(q + a, 2)$, giving $Q = 2q = 2^{p+1}d$ ($\lambda = 1$) whenever $p > 0$ or ($p = 0$, $a$ even), and $Q = d$ ($\lambda = 1/2$) when $p = 0$ and $a$ is odd. In every case $d \mid q \mid Q$, $v = \lambda(q + a) = Qh/2 \in \mathbb{Z}$ with $\gcd(v, Q) = 1$, and $nv \equiv 1 \pmod Q$ reduces modulo odd $d$ to $n\lambda a \equiv 1 \pmod d$.
- **Sweep weights and residues:** With $w_i = 2^{-i}$ ($i < p$) and $w_{p+\ell} = 2^{P-\ell}/(2^p B)$ ($0 \le \ell < P$), total mass is $2$. For any active pair $z_r < z_s$, $Bq L_j \in \mathbb{Z}$ with $Bq L_j \equiv P a \pmod d$, and $Bq(\beta_r - \beta_s) = B \sum_{i \in I_0} c_i + \sum_{\ell \in I_1} 2^{P-\ell} c_{p+\ell} \equiv \nu a \pmod d$, reproducing (1).
- **Five-interval lift and exact period $Q$:** For $t \in (1/5, 1/3)$ (checked at both ends of $I$ in `clearance()`), the six affine subintervals after splitting row 1 at $2 - h$ map inside the prescribed rows and strictly avoid $\beta$. The localized starting tilts lie strictly inside row 0 ($(\alpha, \alpha + 2t)$). At any integral cell boundary $Y \in \mathbb{Z}$ in that range, the unique preimage of phase $0$ is $2 - h \in (2t, 4t)$ (row 1, offset $-2$, action 0), which lands directly on the threshold $\alpha$, yielding two distinct maximizing slopes $N_{Y-1}/E \ne N_Y/E$. By `GF-650`'s local no-tie theorem, active tilts cannot hit a threshold, so $Y_r, Y_s \notin \mathbb{Z}$ and **$0 < b, c < K_0 = 10B$**. Distinct active endpoints $z_r \ne z_s$ cannot share an open cell $(j, j+1)$ where $G'(L) = N_j/E$ is constant, forcing **$D \ge 1$**. From $\Delta L \le 2^{-39}$ (`GF-661`), $Y_s - Y_r = (Q/2)\Delta L \le Q/2^{40}$, so $D < 1 + Q/2^{40}$ and $32(D + 1) < 64 + Q/2^{35} \le Q$ (since $Q \ge d > 2^{66\,068\,480}$).
- **Seam, transport, and four powers (3)–(6):** Across $Y = 0$, the bit jumps at steps $0, 1, 2, 3, 4$ are $+1, -1, -1, 0, +1$, giving $N_0 - N_{-1} = 5 \cdot 2^{Q-5}$ and $32(X - 1) N_j \equiv 5 X^{j+1} \pmod E$ with $X = 2^n$ and $\gcd(32(X - 1), E) = 1$. Hence $\gcd(N_j, E) = \gcd(5, E)$, and for $Q > 4$, $E/5 > 2^{Q/2} - 1$ rules out any proper subperiod. Substituting $K_0 Y_r = 10\lambda(Bq L_r) - 2\lambda B(3q - 7a)$ gives $b, c \in \mathbb{Z}$, $nb \equiv nc \equiv 10 P \pmod d$, and exact four-power congruence (6): $5[X^D(K_0 - c + cX) - (K_0 - b + bX)] \equiv 0 \pmod E$.
- **All-primes cyclic-count condition:** Because the invariant lift avoids $\beta$, every localized kink in $(L_r, L_s)$ is an $\alpha$-kink whose 5-bit change avoids the common $N$-bit prefix and $H_b$-bit suffix (`GF-661` Theorems 2 & 4), giving $N_+ - N_- = 5 \cdot 2^{Q-m-5} \in 5\mathbb{Z}$ and $5q\xi \in \mathbb{Z}$. Multiplying the unscaled integral by $Bq E$ eliminates every kink offset modulo $d$ without dividing by $5$, giving $\nu E \equiv P(N_{j+D} - N_j) \pmod d$ at all primes of $d$.

### 2.2 Gap Theorem, $p = 0$, and $Q < 4P$ (§§3–4)

- **Elementary Facts (7) and (8):**
  - *Fact (7):* For $H \ge 32$, $0 < m < H$, $2^H - 1 \mid 10(2^P - 1)(2^m - 1) \implies H \mid P$. Reconstructed directly: for every prime $r$ and nonnegative reals $A, B, C, D$, $A \le D + B + C \implies A \le D + \min(A, B) + \min(A, C)$. Applying this to $v_r$ with $u = \gcd(H, P)$, $v_0 = \gcd(H, m)$ yields $2^H - 1 \mid 10(2^u - 1)(2^{v_0} - 1)$. If $u, v_0 < H$ are not both $H/2$, $u + v_0 \le 5H/6$ gives $10 \cdot 2^{5H/6} < 2^H - 1$ (already at $H \ge 21$, with wide margin at $H \ge 32$). If $u = v_0 = H/2$, $2^{H/2} + 1$ is coprime to $2^{H/2} - 1 = \gcd(2^H - 1, 2^P - 1) = \gcd(2^H - 1, 2^m - 1)$, forcing $2^{H/2} + 1 \mid 10$, impossible for $H \ge 32$.
  - *Fact (8):* For $H \mid P$ and odd prime $r \mid 2^H - 1$, $S_H = ((1 + u)^j - 1)/u$ ($u = 2^H - 1$, $j = P/H$) has $v_r\bigl(\binom{j}{i} u^{i-1}\bigr) \ge v_r(j) + (i - 1 - v_r(i)) \ge v_r(j) + 1$ for every $i \ge 2$ since $r \ge 3$ implies $3^k - 1 - k \ge 1$ for all $k \ge 1$. Multiplying by $H$ yields $H S_H \equiv P \pmod{r^{v_r(P)+1}}$. At $H = 4$, $5 \mid d \implies 4 \mid P$, $S_4 = (B/5)/3$, so $4(B/5) \equiv 3P \pmod{5^{v_5(P)+1}}$ and $v_5(B) = 1 + v_5(P)$.
- **Cutting at a long gap $\ge P + 6$:** Rotating the first exponent after the gap to $0$ puts all four exponents in $[0, Q - P - 6]$. Each side of (6) is strictly positive and at most $5 K_0 \cdot 2^{Q-P-6} = 50(2^P - 1) 2^{Q-P-6} < \frac{25}{32} 2^Q < 2^Q - 1 = E$, forcing ordinary integer equality and exact cancellation of $5$. Any second gap $\ge P + 6$ forces separate balance of the lower and upper groups because the lower difference has magnitude $< K_0 \cdot 2^{M_1} < 2^{P+4+M_1} < 2^{M_2}$; strict positivity of $b, c, K_0 - b, K_0 - c$ forces exactly one term from each side in each group. With $l \equiv \epsilon n \pmod Q$ ($\epsilon = \pm 1$) and $(b', c') = (b, c)$ or $(K_0 - b, K_0 - c)$, congruence (9) $lb' \equiv lc' \equiv 10P \pmod d$ holds in both orientations (since $d \mid Q$ and $d \mid B \mid K_0$), and when $5^e \parallel d$ the divided congruence $l(b'/5) \equiv l(c'/5) \equiv 2(P + 7B/5) \pmod{5^e}$ also holds for both $\epsilon = +1$ and $\epsilon = -1$ (since $K_0/5 = 2B \equiv 0 \pmod{5^e}$ and $Q \equiv 0 \pmod{5^e}$).
- **Same order:** Lower exponents cannot agree ($nD \not\equiv 0 \pmod Q$ since $1 \le D < Q/32$). Strict overlap of the averages forces $0 < m < l$ (automatically eliminating $D = 1$, where $m = l$). From $lD \equiv \pm m \pmod Q$, $0 < lD \mp m < l(D + 1)$ gives $l(D + 1) > Q \ge 32(D + 1) \implies l > 32$. Fact (7) forces $l \mid P$; reducing $l(b' - 2^m c') = 10 l S_l (2^m - 1)$ modulo $d$ and applying Fact (8) (or $r^e \mid S_l$ when $r \nmid 2^l - 1$) yields $v_r(P + l S_l) = v_r(P)$ whenever $v_r(P) < v_r(d)$, proving (10) $d \mid 10 P(2^m - 1)$.
  - If $d/g \mid 2^m - 1$ ($g = \gcd(d, P)$), the reduction kernel has size $\le g$, so $P \le gm$, contradicting $l \mid P/g$ and $m < l$.
  - Otherwise $5^e \parallel d$ with $e = v_5(P) + 1$, $5 \nmid 2^m - 1$, $d_0 = d/(5g)$ with $5 \nmid d_0$, and $P_0 = \mathrm{ord}_{d_0}(2) \mid m$ (including $d_0 = 1, P_0 = 1$).
    - When $4 \mid l$, $5 \mid 2^l - 1$, so Fact (8) applies at both $H = l$ and $H = 4$, reducing $P + 7B/5 + l S_l \equiv 0 \pmod{5^e}$ to $29P \equiv 0 \pmod{5^e}$, contradicting $v_5(P) = e - 1$.
    - When $4 \nmid l$, surjectivity of $(\mathbb{Z}/d\mathbb{Z})^\times \to (\mathbb{Z}/d_0\mathbb{Z})^\times$ gives $P \mid P_0 F$ with $F = \varphi(d)/\varphi(d_0) = 4g \prod_{r \in U} (r - 1)/r$. If $U \ne \emptyset$, $F_{\mathrm{odd}} < g/2$ and $v_2(l) \le 1$ give $l \le 2 P_{\mathrm{odd}}/g \le 2(P_0)_{\mathrm{odd}} F_{\mathrm{odd}}/g < P_0 \le m$, contradiction. If $U = \emptyset$, $l \mid 4g P_0$, $\gcd(l, g) = 1$, and $4 \nmid l$ force $l \mid 2 P_0 \mid 2m$, hence $2m = l$, contradicting $lD \equiv \pm m \pmod Q$ since $l$ is a unit mod $Q$ and $0 < 2D - 1 < 2D + 1 < Q$.
- **Opposite orders:** With $l < Q/2$ (equality impossible since $\gcd(l, Q) = 1$ and $Q \ge 64$), the reflection $\tau(x) = n(D + 1) - x \pmod Q$ swaps $0 \leftrightarrow n(D + 1)$ and $n \leftrightarrow nD$. If the chosen gap were self-reflected, $\tau$ would reverse $[0, Q - |G|]$ and equate the two linear side lengths, contradicting $l < Q - l$. Thus $\tau(G) \ne G$ is a second gap $\ge P + 6$. It cannot separate a singleton from the other three terms (positive coefficients cannot sum to zero), so even when $D = 1$ (where $n = nD$ has gap 0), $\tau(G)$ is the middle 2-and-2 split. Comparing lower and upper balances shows the longer interval strictly contains the shorter ($u > 0, v_1 > 0$, again eliminating $D = 1$ via the weak-inequality contradiction). With $H = u + v_1 = Q - 2l$, $l + v_1 \equiv \pm nD \pmod Q$ doubles to $HD \equiv \pm(v_1 - u) \pmod Q$. Even if $v_1 = u$, $HD$ is a positive multiple of $Q$ below $H(D + 1)$, so $H(D + 1) > Q \ge 32(D + 1) \implies H > 32$. Solving $(2^H - 1)b' = 10 B \cdot 2^{v_1}(2^u - 1)$ yields $H \mid P$ by (7) and $\gcd(H, d) = 1$. If $d \mid 10 P$, then $P < d$ forces $H \mid P/g < d/g \le 5$, contradicting $H \ge 32$. Otherwise picking $r \mid d$ with $e = v_r(d) > j = v_r(10P)$ (note $r \ne 5$ automatically since $v_5(d) \le v_5(B) = v_5(10P)$, and $r$ odd) gives $2^u \equiv 2^{v_1} \equiv -1 \pmod r$, hence $r \mid 2^H - 1$. Fact (8) gives $H b' \equiv 20P \pmod{r^{j+1}}$, while $H = Q - 2l$ and (9) give $H b' \equiv -20P \pmod{r^{j+1}}$, forcing $r^{j+1} \mid 40P$, impossible for odd $r$.
- **Deduction of $Q < 4P$ and $p = 0$:** If $Q \ge 4P$, all four gaps are $\le Q/4 + 5$. The forward arc $[0, n]$ comprises $k \in \{1, 2, 3\}$ consecutive gaps (even at $D = 1$), so $|4n - kQ| \le 60$. Since $\gcd(n, Q) = 1$ and $Q > 4$, $s = 4n - kQ$ satisfies $1 \le |s| \le 60$ and $sv \equiv 4 \pmod Q$, putting $s(1 + t)/2$ within $4/Q$ of $\mathbb{Z}$. Yet $(1 + T)/2 = 688001/1040384$ in lowest terms has distance $\ge 1/1040384$ from $\mathbb{Z}$ for $1 \le |s| \le 60$ (in fact `clearance()` verifies $> 1/10000$ across all of $I$), while varying $t \in I$ shifts $s(1 + t)/2$ by at most $30 \cdot 13 / 2^{50} < 3.5 \times 10^{-13}$ and $4/Q < 4/2^{66\,068\,480}$. Hence **$Q < 4P$**. Since $P \le \varphi(d) < d$, $p > 0$ would imply $Q = 2^{p+1} d \ge 4d > 4P$, contradiction; hence **$p = 0$**. The residual denominator shapes (even $a$: $P = \varphi(d)$ and $d$ a prime power; odd $a$: prime power with $\varphi(d)/P \in \{1, 2, 3\}$ or two distinct prime factors with $\varphi(d)/P = 2$) follow immediately from $2^{k-1} \mid (\varphi(d)/P)$ for $k$ distinct odd prime factors.

### 2.3 Full elimination of R3 & R5 and tightening of R2 & R4 (§5 & §7)

- **Unconditional across ALL denominators $d$:** The $p = 0$ and $Q < 4P$ proof uses no restriction on $d$ beyond $d > 2^{66\,068\,480}$ (`GF-650`). In particular:
  - **R5 (mixed)** is eliminated unconditionally because $p = 0$ leaves zero preperiodic visits ($I_0 = \emptyset$).
  - **R3 (late singleton)** is eliminated unconditionally across all $d$ (not just $d = 2^P - 1$): at $p = 0$, every active pair encloses a nonempty cyclic set $I_1$ with $\ell_0 = \min I_1$, $k = P - \ell_0$, $2^k \le C_1 < 2^{k+1}$, and $d > 2^{N(\eta) - R} \implies N(\eta) < b_d + R$ (using the variable comparison length $N(\eta)$ of `GF-661`, where $2^{b_d - 1} \le d < 2^{b_d}$).
    - For $D \ge 2$: $\mathcal{L} > 1 \implies 2^P - 1 < \lambda d C_1 < d \cdot 2^{k+1}$. Since $2^P - 1$ is odd and $d \cdot 2^{k+1}$ is even, $2^P \le d \cdot 2^{k+1} \implies 2^{\ell_0} \le 2d < 2^{b_d + 1} \implies \ell_0 \le b_d$, hence $k \ge P - b_d > d/4 - b_d \ge 2^{b_d - 3} - b_d$.
    - For $D = 1$: (6) factors as $5(X - 1)(K_0 - b + cX) \equiv 0 \pmod E$; canceling $\gcd(X - 1, E) = 1$ and orienting via $2^{Q-n}$ if $n > Q/2$ yields $E \le 5(K_0 - b + c) 2^{\lfloor Q/2 \rfloor} = 50\lambda d C_1 \cdot 2^{\lfloor Q/2 \rfloor} < 2^{b_d + k + 7 + \lfloor Q/2 \rfloor}$, giving $k > \lceil Q/2 \rceil - b_d - 8 \ge d/2 - b_d - 8 \ge 2^{b_d - 2} - b_d - 8$.
    - Since $b_d > 66\,068\,480 > R = 1\,040\,384$ and $2^{b-3} > 3b + 8$ holds for all $b \ge 32$ by induction, both cases give $k > 2b_d > b_d + R > N(\eta) > H_b$. Thus **every** distinct active pair encloses an early cyclic visit ($P - \ell_0 > H_b$), ruling out R3 even if all backward $w$-digits match.
- **R2 & R4 tightened conditions:**
  - **R2** survives only at $p = 0$, $Q < 4P$, with $\mathrm{ord}_r(2) \mid Q$ for every $r \mid \gcd(d, P)$. In particular, prime powers $d = r^e$ ($e \ge 2$) are impossible for odd $a$ (since $P > d/4$ forces $r \mid P$ for all $r > 3$—automatically excluding Wieferich primes—and $\mathrm{ord}_{3^e}(2) = 2 \cdot 3^{e-1}$ handles $r = 3$, while $\mathrm{ord}_r(2) > 1$ divides $r - 1$ and cannot divide $Q = r^e$) and leave only $r = 3$ for even $a$ (since $\mathrm{ord}_r(2) \mid 2 r^e \implies \mathrm{ord}_r(2) \mid 2 \implies r = 3$).
  - **R4** survives only at $p = 0$, $Q < 4P$, with at least one early cyclic visit ($P - \ell_0 > H_b$, leaving other visits in $I_1$ unconstrained in index subject to (1)–(6)) and $r^{\min(v_r(d), v_r(P))} \mid |I_1|$ whenever $r \mid \gcd(d, P)$ and $\mathrm{ord}_r(2) \nmid Q$.
- **Open boundary & `Profile 2.0`:** §7 accurately identifies the first unsupported implication (equality with the exact weighted score in (5), comparison across all sweep pieces, and global minimization over all cuts), keeps irrationality of $t^*$, uniqueness among irrational cuts, and irrationality of $M$ explicitly **Open**, and accurately recommends `Profile 2.0` as a later update only with no required correction to inherited statements.

---

## 3. Isolated Verifier Replay & Controls Audit

### 3.1 Isolated Replay Results

On Windows AMD64, CPython `3.13.13`, `notes/phase94/Binary/verify.py` alone was copied into two fresh empty temporary directories and executed under both interpreter modes:

| Run mode | Exit code | `stderr` bytes | `stdout` bytes | Byte-for-byte match to `expected.txt` | Elapsed |
| --- | ---: | ---: | ---: | --- | ---: |
| `python -I -B verify.py` | `0` | `0` | `1079` | **Exact match** | `13.28 s` |
| `python -I -B -O verify.py` | `0` | `0` | `1079` | **Exact match** | `13.84 s` |

### 3.2 File Integrity, Line Endings, and Independent AST Audit

| File (`notes/phase94/Binary/`) | Bytes | CR bytes | SHA-256 (LF) |
| --- | ---: | ---: | --- |
| `.gitattributes` | `19` | `0` | `d60f352d0db1404c70afb4bb8b2ca3fd1c610572aa40720e8a0b7baa7885418c` |
| `README.md` | `28050` | `0` | `59fe0f9cb26d74fa1cafb831d1175e6ea57fed7d54669d6018177947b5d88618` |
| `verify.py` | `16367` | `0` | `08f61ee186e3912333932dbb8182ed40dfaf80e71554c287c5e64b2dceb23e11` |
| `expected.txt` | `1079` | `0` | `5a288abbb3ee19767ed2f6dd89fb9a929e3ef458f56deeb3113120e978a570fb` |

- **Independent AST audit of `verify.py`:** `asserts=[]`, `divs=[]`, `fconsts=[]`, `fnames=[]` (zero `assert`, zero `/` true-division, zero `float`/`complex` literals or names). All checks are unconditional via `check()` and execute identically under `-O`.
- **Deliberate corruptions:** All 13 corruption tests in `negatives()` (`line endings`, `assert`, `/`, float literal, `float` constructor, unreduced fraction, wrong period, perturbed weight mass, corrupted graph lift offset, reversed rotation inverse, perturbed artificial four-power collision, violated integral-length exclusion, perturbed four-power integral) are rejected at their exact expected error labels.

### 3.3 Controls and $P \le 12$ Structural Scan

- **Independent census check:** Re-enumerating proper odd divisors $1 < d < 2^P - 1$ with exact order $P$ for $2 \le P \le 12$ reproduces all 28 denominators (counts `1, 2, 3, 1, 4, 2, 15` at $P = 4, 6, 8, 9, 10, 11, 12$), 2,998 pointed cycles (`lift`), 400 pure cuts in $(1/5, 1/3)$ (`pure`), $382\,284 + 28\,750 = 411\,034$ piece pairs, and the 3 placed opposite-drift pairs (`109/341`, `187/585`, `262/819`), all failing (6). All $2\,998 + 400$ passes of (6) are the trivial complete turns ($D = Q, b = c$).
- **Framing:** §6 explicitly frames the $P \le 12$ scan as structural checks in the enlarged model window $(1/5, 1/3)$ far below the $67\,108\,864$-bit comparison scale, presuming no optimality outside $I$ and treating none as candidate minimizers.
- **Controls:** Verified all five control groups — 7 full denominators ($P = 6 \dots 12$) with size-conditioned factorization tests; same-piece control at $T$ (all visits miss $J$) and mesh/preperiodic controls at $5/12$ ($9/20, 11/20$ and $2/5, 11/20$ crossing $1/2$ with constant cyclic rank 1); real twins at $1/3$ ($2/7, 4/7$ outside $I$ with positive drifts $2/7, 1/14$); and the two exact artificial four-power collisions at $105/428$ ($d = 107, P = 106, n = 53, D = 17$, same order) and $145/556$ ($d = 139, P = 138, n = 533, D = 24, u = 19, v_1 = 27$, opposite order), which pass (6) with gap $\ge P + 6$ while failing the tilt residue (4), proving that (6) alone cannot yield the Gap Theorem without (4)/(9).
