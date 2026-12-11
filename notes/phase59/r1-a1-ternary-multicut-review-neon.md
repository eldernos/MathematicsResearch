# R1-A1 · Phase 59 Wave I Track A1 Skeptical Review (Neon)

**Reviewer:** `R1-A1-TernaryMultiCut-Neon` (Gemini 4 Neon, cross-provider skeptical review of `W1-A1-TernaryMultiCut`).
**Branch / Baseline:** `research/phase-59-classical-digit-distribution` (verified math baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`, Phase 58 verification receipt `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`).
**Audited files (read-only; neither edited):**
- [w1-a1-ternary-multicut-sol.md](w1-a1-ternary-multicut-sol.md)
- [phase59_w1_a1_ternary_sol.py](../../scripts/phase59_w1_a1_ternary_sol.py)

**Caveat:** This is a cross-provider AI review. It is **not** independent human peer review. No benchmark status is changed and no git commit is made.

## Verdict

**Accept with minor fixes.**

Zero **Critical** and zero **Major** findings. Every unconditional **Paper proof** identity, inequality, valuation, congruence, boundary threshold, Pell-norm descent bound, three-norm gcd theorem, and adverse-control verification in [w1-a1-ternary-multicut-sol.md](w1-a1-ternary-multicut-sol.md) is mathematically sound and independently re-derived below. Both local replay commands (`python -I -B` and `python -I -B -O`) pass with exit code `0`, empty stderr, byte-identical 675-byte CRLF stdout, exact SHA-256 agreement with the note, and a clean independent zero-float / zero-`ast.Div` / zero-`assert` AST audit. [`OB-02`](../../docs/benchmarks/occurrence-benchmarks.toml#L35) remains **Open**, and all evidence labels are respected.

One **Minor** structural observation (no statement is false, so no soundness repair is required) and three **Nit** polish items are recorded below—principally that the $j \ge m$ (including $j > m$) regime highlighted in the preamble, §2, and Wave II `A2` handoff is actually **empty** for $d \in \{5, 2\}$ under the stated hypotheses ($m \ge 1$, $a_m \neq 0$, $a_{m+j} = 2$, $j \ge 3$).

| # | Severity | Location | Finding |
| --- | --- | --- | --- |
| 1 | **Minor** | Note L15, L59, L70–77, L87, L130, L149; Script L132–134 | **Vacuity of $j \ge m$ for $d \in \{5, 2\}$.** Every formula for $H = 3^{\max(m-j,0)}$, $J = 3^{\max(j-m,0)}$, and $g = \gcd(J D_m, 4H)$ is algebraically correct (and valid for general $d \equiv 2 \pmod 3$), but for $d \in \{5, 2\}$ at a nonzero cut $m \ge 1$ with next nonzero `2` at $n = m + j$ and $j \ge 3$, an elementary one-cut bound rules out both $j > m$ and $j = m$ outright (proof in §2 below). Advertising $j > m$ to Wave II `A2` as an active regime is unnecessary for $d \in \{5, 2\}$, and the `j > m` branch of `check_returns` is unreachable on genuine inputs. |
| 2 | **Nit** | Note L49 | *"The second bound also works when the next nonzero is `1`."* Slightly ambiguous: in (3), **both** inequalities ($3^\ell D_n < 6x\,3^n$ and $K < 6x\,3^{m-\ell} + 4/A$) hold whether $a_{n+\ell} = 1$ or $2$ (since $u_n < 3^{1-\ell}$ in both cases), whereas $K$ in (2) requires $a_n = 2$. Phrasing as *"Both bounds in (3) also hold when $a_{n+\ell} = 1$"* removes the ambiguity. |
| 3 | **Nit** | Note L99–101, L117, L121–123 | **Inline label separation.** Conditional remarks under eventual `1`-omission appear inside §2 (L99–101) and §3 (L117, writing *"eventual omission"* without repeating `1`) under section-level `**Paper proof.**` headings, and §4's three control bullets lack explicit per-bullet evidence tags before the `**Open.**` paragraph at L125. Scope is clear from context, but explicit inline `**Conditional.**` / `**Finite certificate.**` tags would make label boundaries completely mechanical. |
| 4 | **Nit** | Script L93–98, L172 | Minor verifier tightening: L172 checks `ell <= m` whereas Note L83 states the sharper true inequality `ell < m` ($3t < 4t$); in `check_lower_prefix` (L93–98), adding `check(digits[s] == 0, ...)` for `d == 2` and `upper % 4 == 2` would also directly check the $P_s \equiv 0 \pmod 3$ conclusion of Note L97. |

---

## 1. Multi-cut elimination, $v_3(D_n + 4)$, and return sieves (§1)

Let $x = \sqrt{d}$ with $d \in \{5, 2\}$, $q_m = 3^m$, $P_m = \lfloor q_m x \rfloor$, $u_m = q_m x - P_m \in (0, 1)$, and $D_m = d q_m^2 - P_m^2$.

- **Block identities and elimination (1).** Appending a block of length $j \ge 1$ and value $w \in [0, A - 1]$ ($A = 3^j$) gives $P_{m+j} = A P_m + w$ and $\Delta_1 = D_{m+j} - A^2 D_m = -2 A w P_m - w^2$. For a second block of length $k \ge 1$ and value $v$ ($B = 3^k$), $\Delta_2 = D_{m+j+k} - B^2 D_{m+j} = -2 B v (A P_m + w) - v^2$. Eliminating $P_m$ yields
  $$w \Delta_2 - B v \Delta_1 = w(-2 B v w - v^2) - B v(-w^2) = -w v (B w + v),$$
  valid identically even when $w = 0$ or $v = 0$. Nested-cell redundancy (L35) holds because $(P_{m+j}/q_{m+j}, (P_{m+j}+1)/q_{m+j}) \subseteq (P_m/q_m, (P_m+1)/q_m)$ for $0 \le w \le A - 1$, so the terminal floor bracket implies every ancestor floor bracket.
- **Return quotient (2) and exact 3-adic valuation.** For $j - 1$ zeros followed by `2` at $n = m + j$ ($w = 2$), $D_n = A^2 D_m - 4 A P_m - 4$, so $K = A D_m - 4 P_m = (D_n + 4)/A \in \mathbb{Z}_{>0}$ and $K \equiv -4 P_m \pmod A$. At any nonzero cut $m \ge 1$ ($a_m \in \{1, 2\}$), $P_m \equiv a_m \not\equiv 0 \pmod 3$ and $D_m = d \cdot 9^m - P_m^2 \equiv -1 \equiv 2 \pmod 3$ (independent of whether $a_m = 1$ or $2$, and independent of all earlier trits). Hence $K \equiv -4 P_m \not\equiv 0 \pmod 3$, giving
  $$v_3(D_n + 4) = v_3(A K) = j, \qquad v_3(4 P_m + K) = v_3(A D_m) = j$$
  exactly.
- **Next-gap budget (3) and three-gap bound (4).** Since $a_{n+1} = \cdots = a_{n+\ell-1} = 0$ and $x$ is irrational, $0 < u_n < 3^{1-\ell}$ (for both $a_{n+\ell} = 1$ and $a_{n+\ell} = 2$). Therefore $D_n = (2 q_n x - u_n) u_n < 2 \cdot 3^n x \cdot 3^{1-\ell} = 6 x \, 3^{n-\ell}$, giving $3^\ell D_n < 6 x \, 3^n$ and $K = D_n/A + 4/A < 6 x \, 3^{m-\ell} + 4/A$. If additionally $a_m = 2$ after a gap $h \ge 1$, then $P_m \equiv 2 \pmod{3^h}$ (including $h = m$), so $K \equiv -8 \pmod{3^t}$ with $t = \min(h, j)$. For $t \ge 3$ ($A \ge 3^t \ge 27$), $K \ge 3^t - 8$, hence
  $$D_n = A K - 4 \ge A(3^t - 8) - 4 = \frac{2}{3} A 3^t + A(3^{t-1} - 8) - 4 \ge \frac{2}{3} A 3^t + (A - 4) > \frac{2}{3} A 3^t.$$
  Combining with (3) gives $3^{\ell + t} < 9 x \, 3^m < 27 \cdot 3^m = 3^{m+3}$ (as $9\sqrt{5} = \sqrt{405} < 27$), so $\ell \le m - t + 2$.
- **Exact mod-$8A$ CRT sieve (L55).** Since $A = 3^j$ is odd, $A^2 \equiv 1 \pmod 8$ and $9^n \equiv 1 \pmod 8$, so $A K = D_n + 4 \equiv d - (A P_m + 2)^2 + 4 \pmod 8 \implies K \equiv A[d - (A P_m + 2)^2 + 4] \pmod 8$. Combining with $K \equiv -4 P_m \pmod A$ via CRT ($\gcd(8, A) = 1$) and requiring $A K_0 > 4$ (which properly excludes $K_0 = 0$ for all $j$ and $K_0 = 1$ when $j = 1$) gives $K \ge K_0$ and $3^\ell (A K_0 - 4) < 6 x \, 3^n$. Verified against `phase59_w1_a1_ternary_sol.py` L116–123.

---

## 2. Upper Pell approximation, exact floor lock, and digit triggers (§2)

### Upper approximation (5)–(7)

For $j \ge 3$, with $H = 3^{\max(m-j, 0)}$, $J = 3^{\max(j-m, 0)}$, $g = \gcd(J D_m, 4H)$, $U = J D_m/g$, and $V = 4H/g$:
- $J/H = A/q_m$, so $U/V = A D_m/(4 q_m) = (P_m + K/4)/q_m$ and $U/V - x = (K - 4 u_m)/(4 q_m)$.
- Because $P_n = A P_m + 2$, we have $u_m = (2 + u_n)/A \in (2/A, 3/A)$. At the boundary $j = 3$ ($A = 27$), $4 u_m < 12/27 = 4/9 < 1 \le K$, guaranteeing $U/V > x$ and $E = U^2 - d V^2 \in \mathbb{Z}_{\ge 1}$. (By contrast, at $j = 2$, $A = 9$ allows $4 u_m = (8 + 4 u_n)/9 > 1$ whenever $u_n > 1/4$ and $K = 1$, so $j \ge 3$ is the exact sharp threshold.)
- $D_m < 2 q_m x (3/A) = 6 q_m x/A \implies U/V < 3x/2 \implies U/V + x < 5x/2$. Together with $V^2 = 16 H^2/g^2$ and $U/V - x < K/(4 q_m)$, this gives $E < 10 x H^2 K / (g^2 q_m)$.
- Since $K \ge 1$ and $A > 4$, $D_n = A K - 4 \ge A - 4 \iff (D_n + 4)(A - 4) \le A D_n \iff K = (D_n + 4)/A \le D_n/(A - 4)$. Substituting (3) ($D_n < 6 x A q_m 3^{-\ell}$) cancels $q_m$ and yields (6):
  $$1 \le E < \frac{60 d}{g^2} \frac{A}{A - 4} \, 3^{2\max(m-j, 0) - \ell}.$$
- At a nonzero cut $m \ge 1$, $3 \nmid D_m$, so $g = \gcd(D_m, 4)$ in both cases $m \ge j$ and $j > m$. Modulo $8$, $9^m \equiv 1$ gives: for $d = 5$, odd $P_m \implies D_m \equiv 4 \pmod 8$ ($g = 4$) and even $P_m \implies D_m \equiv 1 \pmod 4$ ($g = 1$); for $d = 2$, even $P_m \implies D_m \equiv 2 \pmod 4$ ($g = 2$) and odd $P_m \implies D_m \equiv 1 \pmod 8$ ($g = 1$).
- With $A/(A-4) \le 27/23$, exact rational comparisons verify all four constants in (7) are sharp for (6):
  - $(d=5, g=1)$: $3^5 = 243 < \frac{8100}{23} < 729 = 3^6 \implies c = 5$;
  - $(d=5, g=4)$: $3^2 = 9 < \frac{2025}{92} < 27 = 3^3 \implies c = 2$;
  - $(d=2, g=1)$: $3^4 = 81 < \frac{3240}{23} < 243 = 3^5 \implies c = 4$;
  - $(d=2, g=2)$: $3^3 = 27 < \frac{810}{23} < 81 = 3^4 \implies c = 3$.
- The example $m = 4t, j = 3t, \ell = 3t$ ($t \ge 6$) has $j < m$, $\ell < m < n$, and $\ell = 3t > 2t + 5 = 2(m-j) + 5$, violating (7) in both fields independently of $h$.

### Exact floor lock (8) and fixed-root triggers

Note the index carefully: the ceiling identity (8) identifies **$D_m = \lceil 4 \cdot 3^{m-j} x \rceil$** (not $D_{m-j}$). For $s = m - j \ge 0$, the exact algebraic identity $K - 4 u_m = A D_m - 4 P_m - 4(3^m x - P_m) = A(D_m - 4 \cdot 3^s x)$ gives
$$0 < D_m - 4 \cdot 3^s x = \frac{K - 4 u_m}{A} < \frac{K}{A} < 6 x \, 3^{s-\ell} + \frac{4}{A^2}.$$
At the boundary $j = 3$ ($A = 27$, $A^2 = 729$) and tightest gap margins:
- **$d = 5$, $\ell = s + 3$:** $6\sqrt{5}/27 + 4/729 < 1 \iff (162\sqrt{5})^2 = 131220 < 525625 = 725^2$. (Sharp: $\ell = s + 2$ gives $2\sqrt{5}/3 > 1$.)
- **$d = 2$, $\ell = s + 2$:** $6\sqrt{2}/9 + 4/729 < 1 \iff (486\sqrt{2})^2 = 472392 < 525625 = 725^2$. (Sharp: $\ell = s + 1$ gives $2\sqrt{2} > 1$.)

Since $4 \cdot 3^s x$ is irrational and $D_m \in \mathbb{Z}$, $0 < D_m - 4 \cdot 3^s x < 1$ forces $D_m = \lceil 4 \cdot 3^s x \rceil = \lfloor 4 \cdot 3^s x \rfloor + 1$. By the universal floor identity $\lfloor \lfloor 4 y \rfloor / 4 \rfloor = \lfloor y \rfloor$ (applied to $y = 3^s x$), $P_s = \lfloor (D_m - 1)/4 \rfloor$ holds identically for all $s \ge 0$.

Re-checking every digit trigger and boundary case:
1. **$d = 5$, $s \ge 1$ ($m \ge j + 1$):** $D_m \equiv 2 \pmod 3$ and $D_m \equiv 0 \text{ or } 1 \pmod 4$. When $D_m \equiv 0 \pmod 4$, $P_s = (D_m - 4)/4$; when $D_m \equiv 1 \pmod 4$, $P_s = (D_m - 1)/4$. Because $-4 \equiv -1 \pmod 3$ and $4 \equiv 1 \pmod 3$, both cases give $P_s \equiv 4 P_s \equiv 2 - 1 = 1 \pmod 3$, hence $a_s = 1$. Boundary $m = j + 1$ ($s = 1$): $P_1 = 3 P_0 + a_1 \equiv a_1 \pmod 3$, so $a_1 = 1$ cleanly.
2. **$d = 2$, $P_m$ odd, $s \ge 1$:** $D_m \equiv 1 \pmod 8$ and $D_m \equiv 2 \pmod 3 \implies P_s = (D_m - 1)/4 \equiv 1 \pmod 3 \implies a_s = 1$.
3. **$d = 2$, $P_m$ even, $(a_{m-1}, a_m) = (0, 2)$ (or $P_m \equiv \pm 2 \pmod 9$), $s \ge 2$:** $D_m \equiv 2 \pmod 4 \implies P_s = (D_m - 2)/4 \equiv 0 \pmod 3$. Since $m = s + j \ge 5 \ge 2$, $P_m \equiv \pm 2 \pmod 9 \implies D_m = 2 \cdot 9^m - P_m^2 \equiv -4 \equiv 5 \pmod 9 \implies 4 P_s \equiv 3 \pmod 9 \implies P_s \equiv 3 \pmod 9$ (as $4^{-1} \equiv 7 \pmod 9$). For $s \ge 2$, $P_s \equiv 3 a_{s-1} + a_s \pmod 9$, forcing $(a_{s-1}, a_s) = (1, 0)$. Requiring $s \ge 2$ properly excludes $s = 1$, where position $s - 1 = 0$ would be the integer part $P_0$.
4. **$d = 2$, $P_m \equiv 2 \pmod 4$, $s \ge 0$:** $P_m^2 \equiv 4 \pmod 8 \implies D_m = 2 \cdot 9^m - P_m^2 \equiv 6 \pmod 8 \implies P_s = (D_m - 2)/4$ is odd while $P_m$ is even. Telescoping $P_i = 3 P_{i-1} + a_i \equiv P_{i-1} + a_i \pmod 2$ gives $\sum_{i=s+1}^m a_i \equiv P_m - P_s \equiv 1 \pmod 2$, forcing an odd number (hence at least one) of `1`s in $\{s+1, \ldots, m\}$.
5. **No hidden assumptions:** Cut $m$ ending in `1` vs `2` does not affect (2), (3), (5)–(8), the $\sqrt{5}$ trigger, or the $\sqrt{2}$ odd-$P_m$ / $P_m \equiv 2 \pmod 4$ triggers (all require only $a_m \neq 0 \iff 3 \nmid P_m$). Earlier `1`s before cut $m$ never break any unconditional statement. Under conditional `1`-omission after $M \ge 0$ (L17), $s - 1 > M \implies s \ge 2$ and $m - 1 > M$, so $a_m = 2$, $a_{m-1} \in \{0, 2\}$, and eliminating $P_m$ odd, $P_m \equiv 2 \pmod 4$, and $a_{m-1} = 0$ leaves indeed only $P_m \equiv 0 \pmod 4$ and $a_{m-1} = 2$.
6. **Doubling-carry transfer (L101):** Verified against [Phase56ClassicalRecurrence.lean#L213](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L213) (`ternary_outer_recurrence_iff`) and `#L247` (`ternary_full_alphabet_goldenRatio_iff`). Infinitely many locks with $s \to \infty$ (the $s \to \infty$ hypothesis is properly included to force distinct indices) would give cofinal `1`s in $\sqrt{5}$ and hence cofinal `0` and `2` in $\varphi$.

### Proof of Minor Finding #1: $j \ge m$ is empty for $d \in \{5, 2\}$ ($m \ge 1$, $a_m \neq 0$, $a_{m+j} = 2$, $j \ge 3$)

- **Case $j > m$ ($j \ge m + 1$):** From $u_m < 3^{1-j} \le 3^{-m}$, $0 < D_m < 2 \cdot 3^m \sqrt{d} \cdot 3^{-m} = 2\sqrt{d}$. Together with $D_m \equiv 2 \pmod 3$:
  - For $d = 5$, $2\sqrt{5} < 4.48$ forces $D_m = 2$, contradicting $D_m \equiv 0, 1 \pmod 4$.
  - For $d = 2$, $2\sqrt{2} < 2.83$ forces $D_m = 2$, so $2 \cdot 9^m - P_m^2 = 2$. Writing $P_m = 2 Q$ gives $(3^m - 1)(3^m + 1) = 2 Q^2$. Setting $3^m - 1 = 2 A$, $3^m + 1 = 2 B$ gives $B - A = 1$ ($\gcd(A, B) = 1$) and $2 A B = Q^2$:
    - If $A$ is even and $B$ is odd, then $2 A = s^2 \implies 3^m - 1 = s^2 \implies m = 2k$ ($k \ge 1$) $\implies (3^k)^2 - s^2 = 1$, impossible.
    - If $A$ is odd and $B$ is even, then $2 B = s^2 \implies 3^m = s^2 - 1 = (s - 1)(s + 1)$ with $s$ even, so $\gcd(s - 1, s + 1) = 1$, forcing $s - 1 = 1$ and $s + 1 = 3^m$, i.e. $m = 1$ uniquely. At $m = 1$ for $\sqrt{2}$, $(a_1, a_2, a_3) = (1, 0, 2)$, giving $j = 2 < 3$.
- **Case $j = m \ge 3$ ($s = 0$):** From $2/3^m < u_m < 3/3^m$ and $9^m \ge 729$, $4\sqrt{d} - 6/729 < D_m < 6\sqrt{d}$. Exact integer checks ($(8 + 6/729)^2 < 80$ and $(5 + 6/729)^2 < 32$) confine $D_m$ to $[9, 13]$ ($d = 5$) and $[6, 8]$ ($d = 2$). Intersecting with $D_m \equiv 2 \pmod 3$ leaves only $D_m = 11$ ($d = 5$, $\equiv 3 \pmod 4$, impossible) and $D_m = 8$ ($d = 2$, $\equiv 0 \pmod 4$, impossible).

Thus for $d \in \{5, 2\}$ under the stated return hypotheses, $j < m$ ($s \ge 1$) always holds automatically.

---

## 3. Joint divisibility at consecutive returns (§3)

- **Exact odd three-norm gcd (9).** Let $q \ge 1$ be any odd integer (prime powers included).
  - ($\Rightarrow$) If $q \mid D_m, D_n, D_z$, then $D_n = A^2 D_m - 4(A P_m + 1)$ and $D_z = B^2 D_n - 4(B P_n + 1)$ with $\gcd(q, 4) = 1$ give $A P_m \equiv -1 \pmod q$ and $B P_n \equiv -1 \pmod q$. Then $P_n = A P_m + 2 \equiv 1 \pmod q$, so $B + 1 \equiv 0 \pmod q$ and $d 9^n - 1 \equiv d 9^n - P_n^2 = D_n \equiv 0 \pmod q$.
  - ($\Leftarrow$) If $q$ is odd and divides $A P_m + 1$, $B + 1 = 3^k + 1$, and $d 9^n - 1$, then $P_n = A P_m + 2 \equiv 1 \pmod q \implies D_n = d 9^n - P_n^2 \equiv 0 \pmod q$, $B P_n + 1 \equiv -1 + 1 = 0 \pmod q \implies D_z \equiv 0 \pmod q$, and $A^2 D_m = D_n + 4(A P_m + 1) \equiv 0 \pmod q \implies D_m \equiv 0 \pmod q$ since $q \mid (3^k + 1) \implies \gcd(q, 3) = 1$.
  - **Fixed-field cap:** $q \mid (3^k + 1) \implies 9^k \equiv 1 \pmod q$; raising $d 9^n \equiv 1 \pmod q$ to the $k$-th power gives $d^k (9^k)^n \equiv 1 \implies d^k \equiv 1 \pmod q$, retaining prime powers.
- **2-adic order separation (L115):** An odd prime $p \mid (3^k + 1)$ satisfies $\operatorname{ord}_p(3) \mid 2k$ and $\operatorname{ord}_p(3) \nmid k$, forcing $v_2(\operatorname{ord}_p(3)) = 1 + v_2(k)$. Hence distinct $v_2(k)$ values yield odd-coprime $3^k + 1$.
- **Witness $(90, 92, 95)$ in $\sqrt{2}$:** Independently verified: $a_{90..95} = (2, 0, 2, 0, 0, 2)$, $k = 3$, $\operatorname{odd}\gcd(D_{90}, D_{92}, D_{95}) = 7 = \operatorname{odd}\gcd(3^3 + 1, 2^3 - 1)$.
- **Auxiliary valuations and primitivity (L117, L129):** Because $d \equiv 2 \pmod 3$, $v_3(D_m) = 2\min(m, v_3(P_m))$ holds for every $m \ge 0$ (checked in all three cases $v_3(P_m) < m$, $= m$ where $d - c^2 \equiv 2 - 1 \not\equiv 0 \pmod 3$, and $> m$). At nonzero cuts $m \ge 1$, $3 \nmid P_m$, so $\gcd(P_m, D_m) = \gcd(P_m, d \cdot 9^m) = \gcd(P_m, d)$, and because $d \in \{2, 5\}$ is prime, $\gcd(P_m^2, D_m, d \cdot 9^m) = \gcd(P_m, d)$ as stated in the Wave II `C2` handoff. Every odd prime $p \notin \{3, d\}$ dividing $D_m$ satisfies $d \equiv (P_m/3^m)^2 \pmod p$.

---

## 4. Adverse controls and unresolved summation step (§4)

- **Dense genuine windows (L121):** Independently confirmed via `isqrt`: $\sqrt{5}$ after cut 297 is `0220002202000` (even $P_i$, odd $D_i$ throughout); $\sqrt{5}$ after cut 328 is `22222022222002` (odd $P_i$, even $D_i$ throughout); $\sqrt{2}$ after cut 669 is `20022220200202220` (odd $P_i$, odd $D_i$ throughout).
- **Odd $1, 3$ low cycle (L122):** Shifting to cut $M \ge 1$ with $v = u_M = 2 z$ gives $4 z^2 + 4 P_M z = D_M$ and $U_i = 3 U_{i-1} - 4 p_i - 4 P_M b_i > 0$. In the odd-norm branch, $D_M \equiv 1 \pmod 4$ in both fields ($5 - 0 \equiv 1$ for $d = 5$ even $P_M$; $2 - 1 \equiv 1$ for $d = 2$ odd $P_M$), so $U_i \equiv 3^i \pmod 4$. Minimal steps satisfy $3 U_{i-1} - U_i \in \{0, 8\} \implies p_i + P_M b_i \in \{0, 2\}$; since $P_M \ge P_1 \ge 4 > 2$ for $M \ge 1$, every minimal edge forces $b_i = 0$ and $p_i \in \{0, 2\}$. Hence any low run after $n$ stays inside the next zero run and is bounded by $\ell$. The unshifted $\sqrt{5}$ control ($P_0 = 2$) is independently verified: $(P_1, P_2, P_3) = (6, 20, 60)$, $(a_1, a_2, a_3) = (0, 2, 0)$, and $(T_1, T_2, T_3) = (3, 1, 3)$.
- **BA-267 varying quadratics (L123):** For support $\{2, 4, \ldots, 2k, 6k\}$ ($k \ge 2$), $S_{6k} = 1 - 3^{-2k} + 4 \cdot 3^{-6k}$, the exact-floor carry alternates $1, 3$ across $6k, \ldots, 8k$ for the varying polynomial $X^2 + B X - C$, and the script's `(isqrt((B^2 + 4C) h^2) - B h) // 2` equals $\lfloor h \alpha \rfloor$ identically (since $\lfloor (R - M)/2 \rfloor = \lfloor (\lfloor R \rfloor - M)/2 \rfloor$). In either fixed square root $\sqrt{d}$ ($d \in \{5, 2\}$), the gap $4k$ after cut $2k$ forces $0 < D_{2k} < 6\sqrt{d}\,3^{-2k} < 1$ for $k \ge 2$ ($36 \cdot 5 = 180 < 6561 = 3^8$), contradicting integrality at cut $2k$.
- **Open frontier (L19, L125):** Correctly leaves cofinal occurrence of `1`, interval-uniform carry surplus over the $1, 3$ cycle, and `OB-02` **Open**.

---

## 5. Exact verifier replay, AST audit, and benchmark check

Both required commands were executed locally on Windows (CPython 3.13.13, Anaconda, 64-bit; no WSL):

```sh
python -I -B scripts/phase59_w1_a1_ternary_sol.py
python -I -B -O scripts/phase59_w1_a1_ternary_sol.py
```

| Check | Result |
| --- | --- |
| Exit code (`-I -B` / `-I -B -O`) | `0` / `0` |
| Stderr (`-I -B` / `-I -B -O`) | Empty (`b""`, 0 bytes) / Empty (`b""`, 0 bytes) |
| Stdout byte identity | Byte-identical (`675` bytes, `9` CRLF-terminated lines) |
| Script size & SHA-256 (before & after) | `11,769` bytes · `052cd2c601a32516934ad783cd6a902f92932af760e8754f0ae1f84793a7847b` (unchanged; matches Note L144) |
| Raw stdout SHA-256 | `2739249cac00d4d5393bee3686331c5785d047d41d0185996c7fcc8e0acf7c76` (matches Note L145) |
| Independent AST audit | `0` hits for `float`, `complex`, `ast.Div` (incl. `/=`), `ast.Assert`, or forbidden module/identifier names; imports restricted to `ast`, `fractions.Fraction`, `math.gcd`, `math.isqrt`, `pathlib.Path` |
| Independent numerical reproduction | All reported counts reproduced from scratch: $\sqrt{5}$ (`8256` pairs, `331` returns, `46` descents, `0` locks, `160` three-norm gcds, `0` nontrivial; lower-scale `18` classes = `8` mod-4-zero + `10` mod-4-one, `18` triggers) and $\sqrt{2}$ (`8256` pairs, `364` returns, `29` descents, `0` locks, `189` three-norm gcds, `1` nontrivial at `(90, 92, 95)` with odd gcd `7`; lower-scale `14` classes = `8` mod-4-one + `1` `10`-trigger + `5` other even-$P_s$/odd-$P_s$ with `4` mod-8-six and `2` mod-8-two, `9` triggers) |
| Benchmark & evidence audit | [`OB-02`](../../docs/benchmarks/occurrence-benchmarks.toml#L35) remains `Open` (`strength_class = "open"`, `evidence = "Open"`). All relative links verified (`Phase56ClassicalRecurrence.lean#L213`, Phase 58 notes, `occurrence-benchmarks.toml#L35`). Cross-model review disclaimer present at Note L149. |
