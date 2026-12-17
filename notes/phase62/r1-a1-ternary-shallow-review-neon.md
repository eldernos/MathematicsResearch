# Phase 62 Cross-Provider Skeptical Referee Audit · R1-A1-TernaryShallow-Neon

- **Audit ID:** `R1-A1-TernaryShallow-Neon` (cross-provider referee audit of `W1-A1-TernaryShallow`, authored by Sol xhigh)
- **Branch:** `research/phase-62-classical-digit-distribution`
- **Audited Targets (read-only):**
  - `notes/phase62/w1-a1-ternary-shallow-sol.md` (`17,865` bytes, `0` CR bytes)
  - `scripts/phase62_w1_a1_ternary_shallow_sol.py` (`16,399` bytes, `0` CR bytes)
- **Verdict:** **Accept**
- **Finding Counts:** `Critical: 0` · `Major: 0` · `Minor: 1` · `Nit: 4` (all non-blocking clarity/audit-depth remarks)
- **Independence Notice:** Cross-provider AI review is not independent human peer review.

---

## 1. Executive Summary

Every theorem, identity, inequality, modular valuation, finite-prefix counting bound, $S$-unit finiteness deduction, triadic rigidity argument (both bounded-gap and variable-lookahead), finite survival-count bound, adversarial graft certificate, and evidence label in `notes/phase62/w1-a1-ternary-shallow-sol.md` has been independently re-derived and stress-tested. All proofs are mathematically sound, self-contained (with the single external $S$-unit citation cleanly isolated under `External input`), and free of hidden circularity or overclaiming.

Independent replay of `scripts/phase62_w1_a1_ternary_shallow_sol.py` under both `python -I -B` and `python -I -B -O` on Windows CPython 3.13.13 exited `0` with empty stderr, byte-identical LF-only stdout (`692` bytes), and exact SHA-256 parity with every digest recorded in the note. A full independent AST audit (`5,336` AST nodes) confirmed purely exact integer / `Fraction` / real-quadratic arithmetic with zero floating-point operations, zero implicit division, zero dynamic evaluation, zero assertions, and zero silent skips.

---

## 2. Independent Mathematical Re-Derivation

### 2.1 Arbitrary-shift discriminants, primitive signed norms, and prime exclusions (`w1-a1-ternary-shallow-sol.md:9-40`)

1. **Base polynomials and bounds (`L9-L16`):**
   For $f(X)=X^2+bX+c$ with discriminant $D=b^2-4c$, larger root $x=(-b+\sqrt D)/2$, and $\lambda=\sqrt D=2x+b$:
   - $\varphi$: $(b,c,D)=(-1,-1,5)$, $4 < 5 < (9/4)^2 = 81/16$, $\operatorname{supp}(6D)=\{2,3,5\}$.
   - $\sqrt5$: $(b,c,D)=(0,-5,20)$, $4 < 20 < (9/2)^2 = 81/4$, $\operatorname{supp}(6D)=\{2,3,5\}$.
   - $\sqrt2$: $(b,c,D)=(0,-2,8)$, $4 < 8 < 3^2 = 9$, $\operatorname{supp}(6D)=\{2,3\}$.
   - $\sqrt8$: $(b,c,D)=(0,-8,32)$, $4 < 32 < 6^2 = 36$, $\operatorname{supp}(6D)=\{2,3\}$.
   In all four cases $2 < \lambda < L \le 6$ and $D \equiv 2 \pmod 3$ (nonsquare, with $3$ inert in $\mathbb Q(\sqrt D)$).

2. **Arbitrary-cut normalization and primitive signed norms (`L18-L31`):**
   At cut $M \ge 0$ with $Q=3^M$, $P=\lfloor Qx\rfloor$, $u_M=Qx-P$:
   $$g_M(T) = Q^2 f((T+P)/Q) = T^2 + (2P+bQ)T + (P^2+bPQ+cQ^2) \in \mathbb Z[T]$$
   is monic (hence primitive over $\mathbb Z$), vanishes at $u_M$, and has discriminant $(2P+bQ)^2 - 4(P^2+bPQ+cQ^2) = (b^2-4c)Q^2 = DQ^2$ (nonsquare, hence irreducible over $\mathbb Q$).
   For a right-third visit at cut $i \ge M$, trit $e=i+1 \ge M+1 \ge 1$ is `2`, so $p=P_e=3P_i+2 \equiv 2\pmod 3$. With $h=3^{e-M}$ (divisible by $3$) and $v=P_e-hP$, we get $v \equiv p \equiv 2\pmod 3$, hence $\gcd(v,h)=\gcd(p,3^e)=1$.
   Using $f(X)=(X-x)(X-(x-\lambda))$ at $P_i/Q_i = x - u_i/Q_i$ and $(P_i+1)/Q_i = x + (1-u_i)/Q_i$:
   $$F_i = -Q_i^2 f(P_i/Q_i) = u_i(\lambda Q_i - u_i) > 0,\qquad G_i = Q_i^2 f((P_i+1)/Q_i) = (1-u_i)(\lambda Q_i + 1 - u_i) > 0.$$
   Since $v+hP=P_e$ and $hQ=Q_e=3^e$, we have $h^2 g_M(v/h) = Q_e^2 f(P_e/Q_e) = -F_e$, $2v+(2P+bQ)h = 2p+b3^e$, and the completed square
   $$(2p+b3^e)^2 - D3^{2e} = 4(p^2+bp3^e+c3^{2e}) = -4F_e$$
   recovers the exact absolute exponent $e=M+(e-M)$ without shift loss.

3. **Exact valuations at $3, 2, 5$ and general odd-prime exclusion (`L31-L40`):**
   - At $3$: since $e \ge 1$ and $p \equiv 2\pmod 3$, $F_e \equiv -p^2 \equiv -1 \equiv 2\pmod 3$, so $v_3(F_e)=0$.
   - At $2$ (using $3^{2e}=9^e\equiv 1\pmod 8$ and $3^e\equiv 1\pmod 2$):
     - $\varphi$: $F_e \equiv 1+p-p^2 \equiv 1\pmod 2 \implies v_2(F_e)=0$.
     - $\sqrt5$: $F_e = 5\cdot 3^{2e}-p^2 \equiv 5-p^2 \pmod 8$, giving $v_2(F_e)=0$ for $2\mid p$ and $v_2(F_e)=2$ for $2\nmid p$.
     - $\sqrt2$: $F_e = 2\cdot 3^{2e}-p^2 \equiv 2-p^2 \pmod 4$, giving $v_2(F_e)=0$ for $2\nmid p$ and $v_2(F_e)=1$ for $2\mid p$.
     - $\sqrt8$: $F_e = 8\cdot 3^{2e}-p^2 \equiv 8-p^2 \pmod{16}$, giving $v_2(F_e)=0$ for $2\nmid p$, $v_2(F_e)=2$ for $p\equiv 2\pmod 4$, and $v_2(F_e)=3$ for $4\mid p$.
   - At $5$:
     - $\varphi$: $-4F_e = (2p-3^e)^2 - 5\cdot 3^{2e}$ gives $v_5(F_e)=1$ if $5\mid 2p-3^e$ (since $25\mid (2p-3^e)^2$ while $5\parallel 5\cdot 3^{2e}$) and $0$ otherwise.
     - $\sqrt5$: $F_e = 5\cdot 3^{2e}-p^2$ gives $v_5(F_e)=1$ if $5\mid p$ and $0$ otherwise.
     - $\sqrt2, \sqrt8$: $F_e = (-c)3^{2e}-p^2$ with $-c \in \{2, 8\equiv 3\pmod 5\}$; neither $2$ nor $3$ is a square modulo $5$, while $5\nmid 3^e$, so $v_5(F_e)=0$ unconditionally.
   - General odd prime $\ell \nmid 3D$: $\ell\mid F_e \implies (2p+b3^e)^2 \equiv D 3^{2e}\pmod\ell \implies (D/\ell)=+1$.
   All entries in both Section 1 tables are independently verified.

### 2.2 Finite outer-only prefix bounds (`w1-a1-ternary-shallow-sol.md:42-53`)

1. **Piece bounds and right-visit count (`L42-L47`):**
   On a middle-free prefix after cut $M$ ending at position $N \ge M$, decompose into an initial zero run of length $k_0 \ge 0$ and $s \ge 0$ pieces $20^{k_j}$ ($k_j \ge 0$) with `2` at position $e_j$, marking the last piece terminal even if $k_s=0$.
   - Since $x$ is irrational, $0 < u_e < 3^{-k}$, and on a completed piece (followed by `2`) $2/3^{k+1} < u_e < 3^{-k}$.
   - For $g_q(t)=\lambda t - t^2/q$ with $q \ge 1$, $g_q'(t)=\lambda - 2t/q \ge \lambda - 2 > 0$ on $[0,1]$, so $g_q$ is strictly increasing and $F_e/Q_e = g_{Q_e}(u_e)$ satisfies the stated two-sided/one-sided bounds.
   - Across $k$ zeros, $P_{e+k}=3^k P_e$ and $Q_{e+k}=3^k Q_e$, so $F_{e+k}=3^{2k}F_e < \lambda 3^{e+k} \implies 3^k F_e < \lambda 3^e$.
   - Since $F_e \ge 1$ and $\lambda < 6 < 9$, $3^k < 3^{e+2} \implies k \le e+1$ (uniformly including the initial zero run at cut $M$, where $k_0 \le M+1$ is actually attained at $M=0$ for $\sqrt5$).
   - Edge cases checked:
     - $s=0$ (including empty prefix $N=M$): $N = M+k_0 \le 2M+1 \implies N+3 \le 2(M+2) = 2^{0+1}(M+2)$.
     - $s \ge 1$: $e_1 = M+k_0+1 \le 2M+2$, $e_{j+1} = e_j+k_j+1 \le 2e_j+2$, and $N = e_s+k_s \le 2e_s+1$. Inductively $e_j+2 \le 2^j(M+2)$, so $N+3 \le 2(e_s+2) \le 2^{s+1}(M+2)$.

2. **Maximal runs and `20` transition count (`L49-L53`):**
   - Across $k$ consecutive `2`s from cut $i \ge 0$, $P_{i+k}+1 = 3^k(P_i+1)$, so $G_{i+k}=3^{2k}G_i$. With $G_i \ge 1$, $G_{i+k} < \lambda 3^{i+k}+1$, and $\lambda < 6$, assuming $k \ge i+2$ yields $3^{2k} \ge 9\cdot 3^{i+k} > 6\cdot 3^{i+k}+1 > \lambda 3^{i+k}+1$, contradiction. Thus $k \le i+1$ for both `0`-runs and `2`-runs (including truncated runs), so each maximal run maps $i+1 \mapsto i'+1 \le 2(i+1)$.
   - Decomposing any word over $\{0,2\}$ into $R \ge 0$ alternating maximal runs, every `2`-run followed by a `0`-run supplies a `20` transition (also in 1-to-1 correspondence with positive-length pieces $20^k$, $k \ge 1$). Checking all four start/end parities (and $R=0,1$) gives $R \le 2J+2$ (attained by `0^+ 2^+ ... 0^+ 2^+`), hence $N+1 \le 2^R(M+1) \le 2^{2J+2}(M+1)$.
   - Note accurately distinguishes positive-length pieces (`20` transitions) from Phase 61 positive exits ($1\to 3\mathrm H^+$), leaving few-positive-exit prefixes genuinely open.

### 2.3 Evertse $S$-unit application (`w1-a1-ternary-shallow-sol.md:55`, `External input`)

Verified every hypothesis for $K=\mathbb Q(\sqrt D) \in \{\mathbb Q(\sqrt5), \mathbb Q(\sqrt2)\}$:
1. $z = 2p+b3^e+\lambda 3^e$ and $z' = 2p+b3^e-\lambda 3^e$ lie in $\mathcal O_K$ and satisfy $zz' = -4F_e \ne 0$, $z-z' = 2\lambda 3^e \ne 0$, hence $(z'/z) + (2\lambda 3^e / z) = 1$.
2. Let $S$ be all archimedean places of $K$ together with all finite primes of $\mathcal O_K$ lying over rational primes dividing $6D \prod_{1\le j\le U} j$. For any finite prime $\mathfrak p \notin S$ (lying over $\ell \nmid 6D U!$), $v_{\mathfrak p}(zz') = v_{\mathfrak p}(-4F_e) = 0 \implies v_{\mathfrak p}(z) = v_{\mathfrak p}(z') = 0$, and $N_{K/\mathbb Q}(2\lambda 3^e) = -4D 3^{2e} \implies v_{\mathfrak p}(2\lambda 3^e) = 0$. Thus $u_1 = z'/z$ and $u_2 = 2\lambda 3^e/z$ lie in $\mathcal O_{K,S}^\times$.
3. By Evertse's $S$-unit theorem, $u_1 + u_2 = 1$ has only finitely many solutions in $(\mathcal O_{K,S}^\times)^2$.
4. **Absolute cut-exponent recovery (no projective scaling loss):** Because $3 \nmid \Delta_K \in \{5,8\}$ (in fact $3$ is inert in both fields), the prime $\mathfrak p = (3)$ over $3$ is unramified ($v_{\mathfrak p}(3)=1$). Since $3 \nmid 4D$, $v_{\mathfrak p}(2\lambda)=0$. For every primitive right-visit cut $e = i+1 \ge 1$, $3 \mid 3^e$ and $p \equiv 2\pmod 3$, so $z \equiv 2p \equiv 1 \not\equiv 0 \pmod{\mathfrak p}$, giving $v_{\mathfrak p}(z)=0$. Therefore $v_{\mathfrak p}(u_2) = v_{\mathfrak p}(2\lambda 3^e/z) = e$, uniquely recovering the absolute exponent $e$ (and $z=2\lambda 3^e/u_2$, hence $p$) from the projective $S$-unit quotient $u_2$. Thus bounded primitive norm $1 \le F_e \le U$ yields finitely many absolute positions $e$ (including the deep regime $k \ge e-C \implies F_e < \lambda 3^C$).

### 2.4 Near-doubling tests `(T)`, identity `(1)`, and shared-endpoint cancellation `(2)` (`w1-a1-ternary-shallow-sol.md:59-88`)

1. **Two-cut identities and Phase 61 recovery (`L59-L69`):**
   With $A=3^{2m-n}$, $B=3^{n-m}$, $w=P_n-BP_m$, $r=P_m^2\bmod A$, $Q_m=AB$, $Q_n=AB^2$, $Bu_m=w+u_n$:
   - Substituting $P_n=BP_m+w$, $Q_n=BQ_m$ into $-F_n=P_n^2+bP_nQ_n+cQ_n^2$ reproduces $F_n = B^2 F_m - B(2P_m+bQ_m)w - w^2$.
   - From $F_m = \lambda AB u_m - u_m^2$, dividing by $A$ gives $F_m/A - \lambda w = \lambda u_n - u_m^2/A = F_n/Q_n + u_n^2/Q_n - u_m^2/A$.
   - Since $A \mid Q_m$, $F_m \equiv -P_m^2 \equiv -r \pmod A$, yielding the stated phase arc. For $\varphi$ at $m \ge 4$ with $F_i/Q_i \in (1/6, 5/24)$, $g_{81}(1/10) = \sqrt5/10 - 1/8100 > 5/24$ forces $u_m < 1/10$ (hence initial `00`), and $u_n/B \le u_m$ yields $F_m/A - \lambda w \in (1/6 - 1/(100A), 5/24)$, recovering $(19/24, 5/6+1/(100A))$ and $F_m=\lfloor\lambda w\rfloor+1$ at $n=2m$.

2. **Exact residual identity `(1)` and rounding error (`L71-L79`):**
   For any real $y$ with floors $P_i(y)$ and phases $u_i(y)=3^i y - P_i(y) \in [0,1)$, setting $e_y = y-x$ and $R_{m,n} = \lambda(w+u_n(y)) + (r - u_m(y)^2)/A$:
   - Using $w+u_n(y)=Bu_m(y)$ and $r \equiv P_m(y)^2 \pmod A$ (valid for all $m \le n \le 2m$, including the equal-cut pair $(2,2)$ at $m=1$ with $A=9, B=1, w=0$):
     $$R_{m,n} \equiv \lambda B u_m(y) + \frac{P_m(y)^2 - u_m(y)^2}{A} = Q_n(\lambda y - y^2) + B(2y-\lambda)P_m(y) \pmod 1.$$
   - Substituting $y=x+e_y$ with $\lambda x - x^2 = -c$ and $2x-\lambda = -b$ yields
     $$R_{m,n} \equiv Q_n(b e_y - e_y^2) + 2 e_y B P_m(y) \pmod 1,$$
     with exact integer discrepancy $-c Q_n - b B P_m(y) - \lfloor P_m(y)^2/A\rfloor$.
   - Setting $\delta_i = u_i(y)-a_i \in [0, 3^{-K})$ and $0 \le a_i \le u_i(y) < 1$:
     $$\widetilde R_{m,n} - R_{m,n} = -\lambda \delta_n + \frac{(u_m(y)+a_m)\delta_m}{A} \in \left(-\lambda 3^{-K},\; \frac{2\cdot 3^{-K}}{A}\right)$$
     strictly at both endpoints. Since $2/A \le 2 < \lambda < L$, $|\widetilde R_{m,n} - R_{m,n}| < L 3^{-K}$ for every real $y$, proving `(T)` for $y=x$ and $\|R_{m,n}\| < 2L 3^{-K}$ whenever $y$ passes `(T)`.

3. **Shared-endpoint cancellation `(2)` (`L81-L84`):**
   For any $m \ge 1$ (including $m=1$, pair $(2,2)$):
   - Subtracting `(1)` for $(m, 2m)$ ($A=1, B=3^m$) from $(m+1, 2m)$ ($A=9, B=3^{m-1}$) cancels $Q_{2m}(be_y-e_y^2)$ identically:
     $$R_{m+1,2m} - R_{m,2m} \equiv 2 e_y 3^{m-1} (P_{m+1}(y) - 3P_m(y)) = 2 e_y 3^{m-1} d_{m+1}(y) \pmod 1.$$
     At trit $d_{m+1}(y)=2$, this equals $4\cdot 3^{m-1} e_y \pmod 1$.
   - Subtracting the rounded expressions cancels $-\lambda \delta_{2m}$ identically, leaving
     $$\frac{u_{m+1}(y)^2 - a_{m+1}^2}{9} - (u_m(y)^2 - a_m^2) \in \left(-2\cdot 3^{-K},\; \frac{2}{9}\cdot 3^{-K}\right) \subset (-2\cdot 3^{-K}, 2\cdot 3^{-K}).$$
   - Passing both tests `(T)` therefore forces $\|4\cdot 3^{m-1} e_y\| < (2L+2)3^{-K} = \eta$.

4. **Non-circularity verification:**
   Test `(T)` depends solely on the discriminant constant $\lambda = +\sqrt D$, the threshold $L$, and the candidate $y$'s own floors $P_i(y)$ — zero trits of $x$ enter `(T)`. Independent algebraic and computational checks confirm:
   - The Galois conjugate $\bar x = x - \lambda$ fails `(T)` because $+\lambda$ breaks sign symmetry ($R_{m,n}(\bar x) \equiv -\lambda B(bQ_m + 2P_m(\bar x)) \pmod 1$, irrational).
   - Half-integer translates such as $x - 1/2$ fail `(T)` because $\lambda y - y^2 = (D - (b')^2)/4 \notin \mathbb Z$ when $b' \not\equiv b \pmod 2$; thus `(T)` implicitly encodes the parity of $b$ through $D \bmod 4$ even though $b, c$ do not appear explicitly in `(T)`.

### 2.5 Rigidity, finite survival count, and adversarial graft certificate (`w1-a1-ternary-shallow-sol.md:91-112`)

1. **Bounded-gap triadic rigidity (`L91-L93`):**
   - From $(2L+2)(3^H+1) < 3^K$ and $H \ge 1$, $\eta < 1/(3^H+1) \le 1/4 < 1/2$, so $s_j \in (-\eta, \eta)$ is uniquely defined.
   - For $g = m_{j+1}-m_j \in [1, H]$, $3^g s_j - s_{j+1} \in \mathbb Z$ has modulus $< (3^H+1)\eta < 1$, forcing $s_{j+1} = 3^g s_j$. Infinitely many checkpoints ($m_j \to \infty$) with $|s_j| < \eta$ force $s_0 = 0$, so $e_y = a/(4\cdot 3^{m_0-1})$.
   - Quarter-/half-triadic elimination: at any checkpoint $m \ge m_0$ (even $m=m_0$ itself), $3^m$ clears $3^{m_0-1}$ in all three terms of `(1)` for $(m, 2m)$, leaving reduced denominator dividing $16$. Setting $r=v_2(a)$:
     - $v_2(-Q_{2m} e_y^2) = 2r-4$, while $v_2(Q_{2m} b e_y) \ge r-2$ and $v_2(2 e_y 3^m P_m(y)) \ge r-1$.
     - For $r=0$, the unique smallest $2$-adic valuation is $-4$ (denominator $16$); for $r=1$, it is $-2$ (denominator $4$).
     - Passing `(T)` gives $\|R_{m,2m}\| < 2L 3^{-K} < 2L/(32L) = 1/16$, forcing integrality and hence $r \ge 2$ ($4\mid a$). Thus $y - x = c/3^{m_0-1} \in \mathbb Z[1/3]$ and $y$ agrees with $x$ in all trits after cut $m_0 - 1$.
   - Converse: if $y = x + c/3^r$, then for all $m \ge r+1$ both $R_{m,2m}$ and $R_{m+1,2m}$ are integers, so `(T)` passes by the universal rounding bound $|\widetilde R - R| < L 3^{-K}$.

2. **Variable-lookahead unbounded-gap rigidity (`L95`):**
   With $K_j = \max(5, 3+\max(g_{j-1}, g_j))$ ($g_{-1}=0$) and $2L+2 \le 14$, $g_j \ge 1$:
   - $3^{g_j}\eta_j + \eta_{j+1} \le 14(3^{-3} + 3^{-4}) = 56/81 < 1$,
   - $2L 3^{-K_j} \le 12/243 = 4/81 < 1/16$,
   - and $m_{j+1}+1 = m_j+g_j+1 < 2m_j + g_j + 3 \le 2m_j + K_j$, so locating $g_j$ never exceeds the test horizon $2m_j+K_j$.
   Every step of the bounded-gap proof carries over verbatim. Extending a genuine prefix through $m_0+1$ forces $|c| = 3^{m_0-1}|y-x| < 1/9 \implies c=0$, so $x$ is the unique surviving coset extension from $m_0$ onward (deeper triadic translates $x + c/3^r$ with $r \ge m_0$ fail no-wrap before checkpoints pass $r$).

3. **Finite-prefix survival count (`L97-L101`):**
   - Finite no-wrap yields `(3)`: $|y - x - a/(4\cdot 3^{m_0-1})| < \eta/(4\cdot 3^{m_j-1})$ (valid including $j=0$).
   - Fixing the prefix cylinder $P_{m_0+1}(y)$ restricts $4\cdot 3^{m_0-1}(y-x)$ to an interval of length $4/9$, while $\eta$-neighborhoods of distinct integers are separated by $\ge 1-2\eta > 1/2 > 4/9$; hence at most one integer $a$ occurs (and $a=0$ on a genuine prefix).
   - Every finite $N$-trit word has a real representative $y=(P_N+1/2)/3^N$ with identical floors $P_0,\dots,P_N$ and identical rounded test values through $J = \lfloor (N-K)/2\rfloor$ (since $2J+K \le N$).
   - Zero runs $\le H-1$ through trit $J+1$ (including the terminal run of length $J-m_j$) force $m_j \ge J-H+1 = j_*$. For $J \ge m_0+H-1$, $j_* \ge m_0 \ge 1$ and $N > j_*$. All survivors fall inside one interval of length $(3\eta/2)3^{-j_*} < (3/8)3^{-j_*} < 3^{-j_*}$, intersecting at most $2$ depth-$j_*$ cells, giving at most $2\cdot 2^{N-j_*}$ surviving transcripts (verified also at the boundary $j_*=m_0$, where position $m_0+1$ is already fixed).

4. **Adversarial graft certificate (`L103-L112`):**
   - Independently computed the ternary expansions of all four roots: in each row, $M \in \{1, 8, 7, 10\}$ is the first cut $\ge 1$ with genuine `21` at positions $(M+1, M+2)$.
   - Concatenating `{02, 22}` starting at position $M+2$ (with infinitely many `02` blocks for greedy validity) guarantees gaps $\le H=2$, a forced `2` checkpoint at $M+4$ (trit $M+5$ is `2`), and zero occurrences of `00` from cut $M$ onward (hence zero Phase 61 positive exits from cut $M$ onward in the $\varphi$ phase model).
   - Parameters $(K, N, \text{graft prefixes})$ independently re-derived as $(4, 14, 64)$, $(5, 29, 1024)$, $(5, 27, 1024)$, and $(5, 33, 2048)$, matching the table identically.
   - Exact distance checks from $u_{M+1}(x)$ to $1/3$ and $2/3$ strictly exceed $\eta/36$ in all four rows, independently certifying rejection by checkpoint $M+4$. Interestingly, for $\sqrt8$, $16$ of the $2,048$ graft prefixes survive checkpoint $m=M=10$ and are caught by $m=12$, demonstrating that multi-checkpoint propagation is actively exercised.

### 2.6 Evidence labels and cross-references (`w1-a1-ternary-shallow-sol.md:3-134`)

All repository evidence labels (`Open`, `Paper proof`, `Kernel-verified (prior)`, `Conditional (prior)`, `External input`, `Finite certificate`) are applied with strict discipline:
- `NormalityChecker/Phase56ClassicalRecurrence.lean#L247` (`ternary_full_alphabet_goldenRatio_iff`, `L255` for $\sqrt2$) matches `Kernel-verified (prior)`.
- `GF-535` in `docs/registry/GF.toml#L8169` (`status = "paper"`) and `notes/phase61/w1-w-wildcard-neon.md` match `Paper proof`.
- Phase 61 forcing length `> 583816/10^6` and `0022` odd-wide cycle match `notes/phase61/w2-ex-phiquad-bdh-astra.md#L39-L44` and `notes/phase61/w1-b-phi-ternary-astra.md#L13`.
- Evertse's $S$-unit theorem is explicitly labeled `External input`.
- Permanent benchmarks and open recurrence questions (`φ`, `√5`, `√2`, `√8`) remain explicitly `Open`, and the Wave II handoff accurately identifies the exact missing implication. Zero overclaiming detected.

---

## 3. Independent Verifier Replay & AST Audit

### 3.1 Replay parity (Windows CPython 3.13.13)

| Artifact / Run | Exit | Bytes | CR bytes | Observed SHA-256 | Note SHA-256 | Parity |
| --- | ---: | ---: | ---: | --- | --- | --- |
| `w1-a1-ternary-shallow-sol.md` (canonical) | — | 17,865 | 0 | `bb65567c0f8901adb1f76a688553c37149886ab74396f36124e57117981f3b09` | `bb65567c0f8901adb1f76a688553c37149886ab74396f36124e57117981f3b09` | **Exact** |
| `phase62_w1_a1_ternary_shallow_sol.py` | — | 16,399 | 0 | `926e30c508fa0d7b4bcf233d389ec67f3bc97583faae3556d7f1d6a113e4fb57` | `926e30c508fa0d7b4bcf233d389ec67f3bc97583faae3556d7f1d6a113e4fb57` | **Exact** |
| `python -I -B` stdout | 0 | 692 | 0 | `715891ce4ec246e690a112f6544387e16f5d69af42c758508b4bce063b460d84` | `715891ce4ec246e690a112f6544387e16f5d69af42c758508b4bce063b460d84` | **Exact** |
| `python -I -B` stderr | 0 | 0 | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | **Exact** |
| `python -I -B -O` stdout | 0 | 692 | 0 | `715891ce4ec246e690a112f6544387e16f5d69af42c758508b4bce063b460d84` | `715891ce4ec246e690a112f6544387e16f5d69af42c758508b4bce063b460d84` | **Exact** |
| `python -I -B -O` stderr | 0 | 0 | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | **Exact** |

Observed stdout (byte-identical across both modes):
```text
phi cuts=513 primitive=156 windows/closed/terminal/positive=1426/497/667/384 pairs=2023 phase61=3 translations=294/1078 witness=1:14 K=4 rejected=64 first=64
sqrt5 cuts=513 primitive=172 windows/closed/terminal/positive=1580/867/778/463 pairs=2020 phase61=0 translations=294/1078 witness=8:29 K=5 rejected=1024 first=1024
sqrt2 cuts=513 primitive=180 windows/closed/terminal/positive=1503/534/733/435 pairs=2020 phase61=0 translations=294/1078 witness=7:27 K=5 rejected=1024 first=1024
sqrt8 cuts=513 primitive=162 windows/closed/terminal/positive=1453/523/683/488 pairs=2020 phase61=0 translations=294/1078 witness=10:33 K=5 rejected=2048 first=2032
marked-cut controls=25700 propagated=100
```

### 3.2 Independent AST and semantic audit of `scripts/phase62_w1_a1_ternary_shallow_sol.py`

- **AST inventory (`5,336` nodes):**
  - Imports: `ast`, `dataclasses.dataclass`, `fractions.Fraction`, `itertools.product`, `math.gcd`, `math.isqrt`, `math.lcm`, `pathlib.Path`, `sys`.
  - Binary operators: `Add`, `FloorDiv`, `Mod`, `Mult`, `Pow`, `Sub` (zero `Div`). Every `Pow` node has integer base `2` or `3` and a provably nonnegative integer exponent.
  - Constant types: `bool`, `bytes`, `int`, `str` (zero `float`, zero `complex`).
  - Zero `ast.Assert`, zero `ast.Try` / `ast.ExceptHandler` (no optimization-sensitive checks, no exception swallowing), zero `eval`/`exec`/`compile`/`__import__`/`float`/`complex`.
- **Exact arithmetic verification:**
  - `Q.floor()` (`L53-L60`): verified exact for $b=0$, $b>0$, and $b<0$ since $d \equiv 2\pmod 3$ guarantees $d$ is nonsquare (so $b\sqrt d$ is irrational whenever $b \ne 0$, and $\lfloor b\sqrt d\rfloor = -\mathrm{isqrt}(db^2)-1$ when $b<0$).
  - `Q.__lt__`, `Q.__gt__`, `Q.signed_remainder()`, and `bounded()` (`L62-L69`, `L101-L103`): exact; half-integers map to $-1/2$ and properly fail strict `bounded(value, threshold)` for `threshold <= 1/2`.
  - `rounded_residual()` (`L128-L133`): `p[m + K] % scale` equals $P_{m+K} - 3^K P_m$ even for negative $y$ because $0 \le P_{m+K} - 3^K P_m < 3^K$.
  - `shifted_controls()` (`L312-L329`) and `stamp_controls()` (`L332-L358`): checked combinatorially (`294/1078` and `25700` / `100`); confirmed nonzero `a/257` inputs enter the no-wrap check on `L349`.
  - `main()` sparse witness check (`L419-L426`): confirmed `check_pair` and callees only read indices `m, m+K, 2m, 2m+K`, all populated exactly.

---

## 4. Classified Findings

### Critical (`0`)
None.

### Major (`0`)
None.

### Minor (`1`, non-blocking)

1. **[Minor · `notes/phase62/w1-a1-ternary-shallow-sol.md:101`] Standalone clarity of hypotheses in the finite-count sentence:**
   The sentence *"In any fixed prefix cylinder through $m_0+1$, consider $N$-trit words with only outer trits after that prefix"* carries two hypotheses from the preceding context (`L71`, `L91`, `L97`): (i) $m_0 \ge 1$ is a `2` checkpoint (trit $m_0+1$ of the fixed prefix is `2`), and (ii) the fixed prefix cylinder fixes the full integer floor $P_{m_0+1}(y)$ (including $P_0(y)$). Both are fully consistent with the paragraph and the preceding $4/9$-length calculation, so the proof is valid as written; explicitly mentioning *"ending in `2` at position $m_0+1$"* in that sentence would prevent misreading if quoted standalone.

### Nit (`4`, non-blocking)

1. **[Nit · `notes/phase62/w1-a1-ternary-shallow-sol.md:103`] Modifier scope in *"Every graft is middle-free, has bounded zero gaps and no `00` after the graft"*:**
   The genuine prefix through $M+1$ contains `1` in all four rows (e.g., $d_1=1$ for $\varphi$ at $M=1$). Phrasing this as *"Every grafted tail is middle-free, has bounded zero gaps and no `00`"* makes the scope immediately unambiguous.
2. **[Nit · `notes/phase62/w1-a1-ternary-shallow-sol.md:55`] Explicit $e \ge 1$ reminder in the $S$-unit residue check:**
   The congruence $z = 2p + (b+\lambda)3^e \equiv 2p \pmod{\mathfrak p}$ relies on $e = i+1 \ge 1$ from `L22` (not $e=0$). Mentioning $e \ge 1$ inline makes the valuation recovery completely self-contained.
3. **[Nit · `scripts/phase62_w1_a1_ternary_shallow_sol.py:152-154` vs `notes/phase62/w1-a1-ternary-shallow-sol.md:79`] Symmetric vs sharper asymmetric rounding assertion:**
   `check_pair` checks the symmetric bound `-L * 3^{-K} < approximate - R < L * 3^{-K}` (labeled `"one-sided rounding error"`), rather than the sharper asymmetric bound `-\lambda * 3^{-K} < approximate - R < 2 * 3^{-K} / A` stated on `L79`. Both are sound (independent testing confirmed the sharper asymmetric bound also holds across all four roots, including at `(2, 2)`).
4. **[Nit · `scripts/phase62_w1_a1_ternary_shallow_sol.py:392-400`] Scope of embedded `audit_source()`:**
   The embedded AST check excludes `ast.Assert`, `ast.Div`, `float`/`complex` literals, and direct `Name` calls to `float`/`complex`/`eval`/`exec`, without explicitly whitelisting imports/attribute calls or checking `ast.Pow` exponents. Independent full-AST auditing verified that the script satisfies the stricter policy with zero violations.

---

## 5. Final Verdict

**Verdict: Accept.**

No required fixes block acceptance. Every mathematical theorem, proof, evidence label, and finite certificate in `notes/phase62/w1-a1-ternary-shallow-sol.md` and `scripts/phase62_w1_a1_ternary_shallow_sol.py` is independently verified, with exact SHA-256 and LF-only replay parity across `-I -B` and `-I -B -O`. Cross-provider AI review is not independent human peer review.
