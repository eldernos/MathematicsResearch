# Phase 60 Track C Cross-Provider Audit Report (`R1-C-PhiTernary-Neon`)

- **Verdict:** **`Accept with minor fixes`** (`0` Critical, `0` Major, `2` Minor, `3` Nit).
- **Audited Artifacts (read-only):**
  1. [`notes/phase60/w1-c-phi-ternary-astra.md`](w1-c-phi-ternary-astra.md) (182 lines)
  2. [`scripts/phase60_w1_c_phi_astra.py`](../../scripts/phase60_w1_c_phi_astra.py) (605 lines, 22,789 bytes)
- **Supporting References Checked (read-only):** [`NormalityChecker/Phase56ClassicalRecurrence.lean`](../../NormalityChecker/Phase56ClassicalRecurrence.lean), [`notes/phase59/w1-w-wildcard-neon.md`](../phase59/w1-w-wildcard-neon.md), [`notes/phase58/w2-ex-ternary-ac-sol.md`](../phase58/w2-ex-ternary-ac-sol.md), [`notes/phase59/w2-ex-ternary-a1c2-astra.md`](../phase59/w2-ex-ternary-a1c2-astra.md), [`notes/phase59/w2-ex-ternary-a1a2-sol.md`](../phase59/w2-ex-ternary-a1a2-sol.md).
- **Peer-Review Caveat:** This is a cross-provider AI audit (`R1-C-PhiTernary-Neon`). **Cross-provider AI review is not independent human peer review.**

---

## Executive Summary

Every mathematical theorem, algebraic identity, parity/carry branch, endpoint check, phase-measure bound, Fibonacci/Pell signed-margin criterion, finite transition graph characterization, Track D coprimality handoff, and base-4 band enlargement in `w1-c-phi-ternary-astra.md` and `scripts/phase60_w1_c_phi_astra.py` was independently re-derived and numerically cross-checked from scratch (using independent 30-digit rational slope enclosures and pure integer arithmetic). **No mathematical errors (`0` Critical, `0` Major) were found.**

Both local replays (`python -I -B` and `python -I -B -O`) exited `0` with empty stderr and byte-identical 3,006-byte stdout matching the reported script and stdout SHA-256 digests bit-for-bit, and an independent AST audit confirmed zero `float`/`complex` literals or constructors, zero `ast.Div` (including augmented `/=`), and zero `assert`. Two small `Minor` items (a missing `WIDE_outer` check in the symbolic `period = 2` avoidance control in `controls()`, and strict evidence-label tightening where external-input / finite-certificate statements appear inside `Paper proof` or `Conditional` blocks) and three `Nit` items are logged below.

---

## 1. Independent Mathematical Re-Derivation

### 1.1 Paired-Floor Identities and Raw-Band Enclosures (`w1-c-phi-ternary-astra.md:9-48`)
- **Identities (`L9-33`):** Verified from scratch for $Q = 3^n$, $P = \lfloor Q\varphi \rfloor$, $u = Q\varphi - P \in (0, 1)$, $S = \lfloor Q\sqrt{5} \rfloor$, $v = Q\sqrt{5} - S \in (0, 1)$, $c = \lfloor 2u \rfloor \in \{0, 1\}$, $R = P^2 \bmod Q$, $T = S^2 \bmod Q$:
  - $Q\sqrt{5} = Q(2\varphi - 1) = (2P - Q + c) + (2u - c) \implies S = 2P - Q + c$, $v = 2u - c$, and $c = (S + Q) \bmod 2$ (least nonnegative remainder).
  - $F = Q^2 + PQ - P^2 = \sqrt{5} Q u - u^2 > 0$, $D = 5Q^2 - S^2 = 4F - c(4P - 2Q + c) > 0$, $R/Q = \{-\sqrt{5} u + u^2/Q\}$, $T/Q = \{-2\sqrt{5} v + v^2/Q\}$, $T = (4R + 4cP + c^2) \bmod Q$ (giving $T/Q = \{4R/Q\}$ when $c = 0$).
  - Block transport for $B = 3^h$: $P' = BP + a$, $S' = BS + b$, $b = 2a + c' - Bc$, $R' = (B^2 R + 2BaP + a^2) \bmod BQ$, $T' = (B^2 T + 2BbS + b^2) \bmod BQ$, $F' = B^2 F + Ba(Q - 2P) - a^2$, $u' = \{Bu\}$, $v' = \{Bv\}$. All exact.
  - Floor bracket $0 < F < 2P - Q + 1$: verified by evaluating $g(X) = Q^2 + QX - X^2$ at $P$ and $P + 1$; strictly decreasing for $X \ge Q$, uniquely specifying $P = \lfloor Q\varphi \rfloor$ on $P \ge Q$.
- **Branch enclosures (`L35-48`, `phase60_w1_c_phi_astra.py:84-122`):**
  - For $f_Q(t) = \lambda t - t^2/Q$ with $\lambda \in \{\sqrt{5}, \sqrt{20}\}$, $t \in (0, 1)$, $Q \ge Q_0 \ge 1$: $0 < f_Q(t) < \lambda < \lceil \lambda \rceil$, and $\{-f_Q(t)\} = j - f_Q(t)$ with $j = \lceil f_Q(t) \rceil \in \{1, \dots, \lceil \lambda \rceil\}$ holds identically even when $f_Q(t) \in \mathbb{Z}$ (covering the closed narrow endpoint $0 \in N = [0, 1/20000]$).
  - Using $\lambda_- t - 1/Q_0 < f_Q(t) < \lambda_+ t$ on $t \in (0, 1)$, $I_j^{\rm in} \cap (0, 1)$ satisfies $j - 1 \le j - h < f_Q(t) < j - l \le j$ (automatically locking $\lceil f_Q(t) \rceil = j$ and $\{-f_Q(t)\} \in (l, h)$), and $I_j^{\rm out} \cap [0, 1]$ contains the closed preimage on branch $j$.
  - Independent 30-digit recomputation confirmed: $A$ has combined raw length $77/500$, `306` depth-7 cells at $Q_0 = 3^{10}$ (all containing `{0, 1, 2}`); $N$ at $Q_0 = 3^{12}$ has `4` depth-6 cells in $\sqrt{5}$ and `82` lifted depth-13 cells in $\varphi$ (all containing `{0, 1, 2}`).

### 1.2 Main Theorem: Wide-Band Parity Equivalence & Odd-Wide Cycle (`w1-c-phi-ternary-astra.md:3, 49-63`)
- **All branches, carries, parities, and endpoints (`L51-56`):**
  - Let $Q = 3^n$ ($n \ge 4$, so $Q \ge 81$) and $T/Q \in [4/81, 1/2]$. Since $T/Q \in (0, 1)$, $j = (D + T)/Q = \lceil D/Q \rceil \in \mathbb{Z}$. Branch $j = 5$ is impossible since $5 - 1/2 = 4.5 > \sqrt{20}$ ($20.25 > 20$), leaving $j \in \{1, 2, 3, 4\}$.
  - From $j - 1/2 \le \sqrt{20} v - v^2/Q \le j - 4/81$ and $0 < v^2/Q < 1/81$, every branch obeys $\frac{j - 1/2}{\sqrt{20}} < v < \frac{j - 1/27}{\sqrt{20}}$. Exact integer squaring verifies all eight inequalities strictly:
    - Lower bounds ($j = 1, 2, 3, 4$): $(2j - 1)/(2\sqrt{20}) > (2j - 1)/9 \iff 81 > 80$.
    - Upper bounds: $26^2 = 676 < 720 = 6^2 \cdot 20$ ($j = 1$), $53^2 = 2809 < 2880 = 12^2 \cdot 20$ ($j = 2$), $80^2 = 6400 < 6480 = 18^2 \cdot 20$ ($j = 3$), $107^2 = 11449 < 11520 = 24^2 \cdot 20$ ($j = 4$).
    - Thus $v$ lies strictly inside $(1/9, 2/9)$, $(1/3, 4/9)$, $(5/9, 2/3)$, $(7/9, 8/9)$ for $j = 1, 2, 3, 4$ respectively (including both closed endpoints $4/81$ and $1/2$).
  - **Sharpness of $n \ge 4$:** At $n = 3$ ($Q = 27$), exact evaluation gives $4 - f_{27}(8/9) \approx 0.054032 > 4/81 \approx 0.049383$, so $n = 4$ is the sharp threshold for the $W$ branch geometry.
  - Lifting to $u = (c + v)/2$ across all 8 $(j, c)$ pairs gives:
    - $c \equiv j \pmod 2$: $(1, 1) \implies u \in (5/9, 11/18)$ (`12`, first trit `1`); $(2, 0) \implies u \in (1/6, 2/9)$ (`01`); $(3, 1) \implies u \in (7/9, 5/6)$ (`21`); $(4, 0) \implies u \in (7/18, 4/9)$ (`10`, first trit `1`). Every branch displays `1` in positions $n + 1, n + 2$.
    - $c \not\equiv j \pmod 2$: $(1, 0) \implies u \in (1/18, 1/9)$ (`00`); $(2, 1) \implies u \in (2/3, 13/18)$ (`20`); $(3, 0) \implies u \in (5/18, 1/3)$ (`02`); $(4, 1) \implies u \in (8/9, 17/18)$ (`22`). No branch displays `1`.
  - Parity check: since $Q = 3^n$ is odd, $S = 2P - Q + c \equiv 1 + c \pmod 2$, $D = 5Q^2 - S^2 \equiv 1 - S \equiv c \pmod 2$, and $T = jQ - D \equiv j - c \pmod 2$. Hence $T$ is even $\iff c \equiv j \pmod 2$. **Main theorem is 100% sound.**
- **Odd-wide surviving cycle `0022` & length bounds (`L58-62`):**
  - Independent verification confirmed $J_1, J_2, J_3, J_4$ at $Q_0 = 81$ lie strictly inside $(55, 109)$, $(667, 721)$, $(279, 333)$, $(891, 945)$ over $1000$, whose tripled images mod 1 are $(165, 327)$, $(1, 163)$, $(837, 999)$, $(673, 835)$ over $1000$ (no wrapping across $1/3, 2/3$), leaving only $1 \to 3 \to 4 \to 2 \to 1$ with $\ge 0.056$ clearance from every non-edge. The phases $1/10, 3/10, 9/10, 7/10$ lie strictly in the $Q_0 = 81$ inner lifted intervals and realize `0022` rotations.
  - Elementary Liouville bound (`L60`): $L \ge 1$ consecutive odd-wide hits lock $L + 1$ trits to $t/10 \in \{1, 3, 9, 7\}/10$, giving $|\varphi - (10P + t)/(10Q)| < 1/(Q 3^{L+1})$. Evaluating $X^2 - X - 1$ at $r = (10P + t)/(10Q)$ gives $|r^2 - r - 1| \ge 1/(100 Q^2)$, and $|r - \bar{\varphi}| = |\sqrt{5} + (r - \varphi)| < \sqrt{5} + 1$, yielding $3^{L+1} < 100(\sqrt{5} + 1)Q$. Exact.
  - External input (`L62`): Reduction of Evertse's prime-power restricted-denominator theorem from primitive $p/3^m$ to arbitrary $p/3^n$ (cancelling $3^r$ and handling bounded reduced denominators by irrationality) is rigorous; applying to $10\varphi$ gives $L = o(n)$, and applying to $\sqrt{5}$ gives $3^{-\epsilon m} < \{3^m \sqrt{5}\} < 3^{1-j} \implies j = o(m), \ell = o(m+j) = o(m)$, retiring the backward trigger $j + \ell \ge m + 3$ (matching Phase 59's $\ell \ge m - j + 3$).

### 1.3 Cofinality, Companion Recurrence, and Phase-Length Bounds (`w1-c-phi-ternary-astra.md:5, 64-78`)
- **Phase 56 theorems (`L68`):** Checked directly against [`NormalityChecker/Phase56ClassicalRecurrence.lean`](../../NormalityChecker/Phase56ClassicalRecurrence.lean): `ternary_min_outer_count` (`L162`), `ternary_full_alphabet_iff` (`L231`), and `ternary_full_alphabet_goldenRatio_iff` (`L247`) match the cited statements verbatim. Cofinal visits to $A \cup W$ (or $A \cup W \cup N$) force recurrence of `0` and `2` in $\varphi$; cofinal visits to $A \cup W_{\rm even} \cup N$ force all three trits `{0, 1, 2}` of $\varphi$.
- **Run-length conditional (`L66`):** Sound (if even-remainder wide hits ended at $N_0$, all late runs of length $\ge \delta n$ would be purely odd-wide, contradicting $L = o(n)$ from `L62`; see `Minor 2` on labeling).
- **One/two/three-cut phase lengths (`L5, 70-77`):** Independently recomputed with 30-digit rational slope brackets at $Q_0 = 3^{12}$, merging all rational overlaps before summing lengths (zero double-counting; e.g., $A \cap W \approx 60237\text{ ppm}$, $A \cap W_{\rm even} \approx 35779\text{ ppm}$, $A \cap N \approx 5.8\text{ ppm}$, $W \cap N = 0$):
  - $A$: `[137736.738, 137746.836]`, `[260855.768, 260873.721]`, `[361437.307, 361458.999]` ppm $\implies$ `[137736, 137747]`, `[260855, 260874]`, `[361437, 361459]`.
  - $A \cup W$: `[480547.698, 480555.693]`, `[667816.893, 667826.781]`, `[774771.838, 774782.077]` ppm $\implies$ `[480547, 480556]`, `[667816, 667827]`, `[774771, 774783]`.
  - $A \cup W \cup N$: `[480585.357, 480596.297]`, `[667870.691, 667884.787]`, `[774836.994, 774852.328]` ppm $\implies$ `[480585, 480597]`, `[667870, 667885]`, `[774836, 774853]`.
  - $A \cup W_{\rm even} \cup N$: `[303520.327, 303531.687]`, `[461246.444, 461264.817]`, `[579024.585, 579045.856]` ppm $\implies$ `[303520, 303532]`, `[461246, 461265]`, `[579024, 579046]`.
  - Strict inequalities `> 303520/10^6` and `< 137747/10^6` hold uniformly for all $n \ge 12$.
  - Symbolic `1/13, 3/13, 9/13` cycle (`L77`): omits `1` (`002` repeating), avoids $A$ and $N$, and hits `WIDE` (branches $j = 1$ and $j = 2$, both odd-wide) at offsets $0$ and $2$. Verified.

### 1.4 Section 2: Fibonacci/Pell Signed Margins and Witnesses (`w1-c-phi-ternary-astra.md:79-116`)
- **Identities & signed margin (`L81-108`):** Independently verified $H = L_k = 2F_{k+1} - F_k$, $\gcd(H, B) = \gcd(2, B)$, $2 \mid F_k \iff 3 \mid k$, $3 \mid F_k \iff 4 \mid k$, $H^2 - 5B^2 = 4(-1)^k$, signed error $e = \frac{2(-1)^{k+1} Q}{B(H + B\sqrt{5})}$, bound $|e| < E = \frac{2Q}{B(H + 2B)}$, and sufficiency of $\gamma = \min(z - E_-, 1 - z - E_+, v_0 - 2E_-, 1 - v_0 - 2E_+) > 0$ for simultaneous floor agreement (including carry agreement $S - 2P + Q = \lfloor 2z \rfloor$, since $v_0 = \{2z\}$ prevents $2(z + e)$ from crossing $1$, and edge cases $z = 0$ or $v_0 = 0$). Also verified Pell relations $(2+\sqrt{5})^s = U + V\sqrt{5}$, $F_{6s} = 2q$, $L_{6s} = 2p$, $F_{6s+1} = p + q$, $2E = Q/[q(p+2q)]$, CRT signs modulo $2U, 2V$ (compatible mod 2 with $\operatorname{lcm}(2U, 2V) = 2UV = q$), and exact moving-cut phase formulas (`L103-106`).
- **Independent witness recomputation (`L110-114`):**
  - Fibonacci $1 \le k \le 240$, offsets $0 \dots 4$: exact counts `[188, 498, 0]`; at $n = 18$, $k = 34$ ($e < 0$, $\gamma \approx 0.1401$, $A$-margin $\approx 0.0177$) and $k = 35$ ($e > 0$, $\gamma \approx 0.1401$, $A$-margin $\approx 0.0177$) certify the same $A$ hit from opposite sides.
  - Adverse seed `2889/1292` ($s = 3$, $k = 18$, $4181/2584$ for $\varphi$): misses $[1/8, 1/6]$ on cuts `0..13`, fails selected-index tests ($3 \cdot 49 > 3 \cdot 38$ and $20 \cdot 49 > 17$), satisfies $3^{13} \le 1292^2 < 3^{14}$, hits $W$ at `4, 5, 8, 10, 12, 13` and $A$ at `10, 13`. Exact cut-10 margins: $\gamma = 3161/10946$, $A$-margin $= 103619/11809800$, odd remainder, $\varphi$ prefix `02`; cut 13: even remainder, $\varphi$ prefix `21`.
  - Moving Pell anchors: `s=363` ($m=477$, cut `486`, `2011220`, $\gamma \approx 0.2726$, $A$-margin $\approx 0.0285$); `s=6155` ($m=8088$, cut `8091`, `2010120, 1021011`, $\gamma \approx 0.2890$, $A$-margin $\approx 0.0088$, $W$-margin $\approx 0.0634$); `s=14281` ($m=18766$, cut `18774`, `0211212, 1200201`, $\gamma \approx 0.2822$, $A$-margin $\approx 0.0241$, $W$-margin $\approx 0.0237$).
  - Narrow cut `32415` ($k = 60000$): $\gamma \approx 276397.14/10^6 > 276397/10^6$, narrow margin $\approx 14782.51/10^9 > 14782/10^9$; independently verified true trits at cut `32415`: `110002` ($\sqrt{5}$, 6 places) and `2011121112000` ($\varphi$, 13 places), both containing `{0, 1, 2}`.

### 1.5 Section 3: Omission, Polynomial GCDs, Finite Transition Graphs & Track D Handoff (`w1-c-phi-ternary-astra.md:118-153`)
- **Polynomial gcd & Track D coprimality law (`L120-140, 148-152`):**
  - $16F + (M - 1)^2 = 20Q^2$ with $M = 4P - 2Q + 1$ odd gives $16F \equiv 20Q^2 - 1 \pmod M$, hence $g_n = \gcd(F, M) = \gcd(M, 20Q^2 - 1)$ (always odd and positive). When $c = 1$, $D = 4F - M \implies \gcd(F, D) = g_n$; when $c = 0$, $D = 4F$ identically. Coprimality of $F, M$ in $\mathbb{Q}[P, Q]$ holds since $M = 0 \implies F = (20Q^2 - 1)/16 \not\equiv 0$.
  - Cross-cut transport $M' = BM + 4a + 1 - B$ and $(20 B^2 Q^2 - 1) - B^2(20 Q^2 - 1) = B^2 - 1$ give $\gcd(g_n, g_{n+h}) \mid \gcd(4a + 1 - B, B^2 - 1)$ (which also holds cleanly if $4a + 1 - B = 0$, since $B^2 - 1 > 0$).
  - Under `1`-omission (or at any individual return `2 0^{h-1}` ending just before another `2`, including $h = 1$), $d_{n+1} = 2 \implies u_n > 2/3 > 1/2 \implies c_n = 1$, so $g_n = \gcd(F_n, D_n)$ at both endpoints; with $b = 3^{h-1}$, $B = 3b$, $a = 2b$, $4a + 1 - B = 5b + 1 > 0$, $B^2 - 1 = 9b^2 - 1$, and $25(9b^2 - 1) = 9(5b + 1)(5b - 1) - 16$. Since $g_n, g_{n+h}$ are odd, $\gcd(g_n, g_{n+h}) = 1$ at **every** return length $h \ge 1$. Independently reproduced `35` such links on cuts `0..256` (along with counts `[34, 89, 0]`, wide parities `[49, 40]`, max odd-wide run `4`).
- **Perpetual-avoidance transition graphs (`L142-145`):**
  - Prime-11 mark: $\operatorname{ord}_{11}(3) = 5$, $11 \mid (20 \cdot 3^{2n} - 1) \iff n \equiv 4 \pmod 5$, where $Q \equiv 4 \pmod{11}$ and $4P - 7 \equiv 0 \pmod{11} \iff P \equiv 10 \pmod{11}$. Exact.
  - Trajectory containment: for irrational tails, perpetual `0`-omission forces $u > 1/2 \implies c = 1$ identically; perpetual `2`-omission forces $u < 1/2 \implies c = 0$ identically; perpetual `1`-omission has $0 \le 2a + c' - 3c \le 2 \iff a = 2c$ with $c' \in \{0, 1\}$ free. Hence every genuine perpetually avoiding suffix projects to a path in `graph(d)`.
  - Vertex/edge counts `(110, 220)`, `(220, 440)`, `(110, 220)`, SCCs (`[110]`, `[110, 110]` split by invariant $p \bmod 2$ since $a \in \{0, 2\}$ is even, `[110]`), and exact closed-walk characterization ($t' = t \iff 5 \mid h$, which forces $3^h \equiv 1 \pmod{22}$ uniformly for all $p$, hence $p' = 3^h p + a \equiv p \pmod{22} \iff a \equiv 0 \pmod{22}$, with carry closing automatically or by setting $c_h = w_0/2$) are all 100% sound. All six witness periods (`10, 15` for `omit=1`; `20, 15` for `omit=0`; `20, 30` for `omit=2`) verified.
- **Varying-quadratic and symbolic controls (`L146`):** Independently verified all four $(s, d)$ seeds at $q_0 = 3^{18}$ (non-square $Z$, $Z \equiv 5q_0^2 \pmod{280 q_0}$, exact $\beta$-trits `0202`/`002002`, exact paired floors $(Q+S)//2$, zero hits in $A, W, N$, failure of the fixed $\varphi$ bracket, disagreement with genuine Fibonacci/Pell floors at $k = 6n$). Also confirmed symbolic `02` ($1/4, 3/4$) avoids `WIDE_outer` (see `Minor 1`).

### 1.6 Section 4: Base-Four Bands (`w1-c-phi-ternary-astra.md:154-167`)
- **Monotonicity & cell enclosure (`L156-164`):** Since $g(t) = \lambda_- t - t^2/4^8$ has $g'(t) = \lambda_- - 2t/4^8 > 2.23 > 0$ on $[0, 1]$, for every $t \in [a, b]$ and $Q \ge 4^8$, $\lambda_- a - a^2/4^8 \le f_Q(t) \le \lambda_+ b$, giving $j - \lambda_+ b \le j - f_Q(t) \le j - \lambda_- a + a^2/4^8$. Completely sound.
- **Independent forward check & sharpness:** Direct forward pullback verification confirmed zero bad depth-5 cells for all four enlarged open bands at $Q_0 = 4^8$ (`64` active cells each for $\sqrt{2}$, `129` each for $\varphi$), and widening ANY of the 8 endpoints by `1 ppm` hits a bad cell (exact sharpness at millionths).
- **Two-cut phase measures & genuine witnesses (`L166`):** Independently reproduced old upper / new lower phase measures (`9637.03` vs `9800.45` ppm $\to$ `9638, 9800` for $\sqrt{2}$; `31084.76` vs `31244.97` ppm $\to$ `31085, 31244` for $\varphi$) and all genuine witnesses on $8 \le n \le 512$ (`11` hits for $\sqrt{2}$, first `142`; `10` hits for $\varphi$, first `14`).

---

## 2. Independent Script Replay & AST Audit

### 2.1 Dual Replay Results
Executed locally on Windows x86-64, CPython `3.13.13`:
- `python -I -B scripts/phase60_w1_c_phi_astra.py`: exit `0`, stderr `0` bytes, stdout `3,006` bytes.
- `python -I -B -O scripts/phase60_w1_c_phi_astra.py`: exit `0`, stderr `0` bytes, stdout `3,006` bytes.
- Byte-identical stdout across both runs: **`True`**.
- Script SHA-256 (`22,789` bytes): `de7a4ac70d7e08d284c47ef5116f3f73bf6ffe6038111e390d9f56b96372b9de` (matches `w1-c-phi-ternary-astra.md:179`).
- Stdout SHA-256 (`3,006` bytes): `784086dc63a68886a9be82befc0f196c3672d55097afa696d0c9ea219eb38f6b` (matches `w1-c-phi-ternary-astra.md:180`).
- Referenced git commits (`w1-c-phi-ternary-astra.md:172`): both `28da3c13618aadf70d8c002d9a2c02e8aaaef29e` and `3d2f23779f8f7aca95a7f16a57007949ee0d33fb` verified as genuine commits in the repository history.

### 2.2 Independent AST Audit
An independent `ast.walk` inspection of `scripts/phase60_w1_c_phi_astra.py` confirmed:
- `ast.Assert`: `0` occurrences.
- `ast.Div` (including `AugAssign` `/=`): `0` occurrences.
- `float` / `complex` constants (`ast.Constant`): `0` occurrences.
- `float` / `complex` identifiers, attributes, imports, or constructors: `0` occurrences (only referenced as strings inside the embedded `audit` helper and negative fixtures).
- Imports strictly limited to `{ast, contextlib.redirect_stdout, fractions.Fraction, io, math.gcd, math.isqrt, pathlib.Path, sys}`; all `ast.Pow` (`**`) operations have integer bases and nonnegative integer exponents; zero `pow(...)` calls.

---

## 3. Classified Findings

### Critical
*None.*

### Major
*None.*

### Minor

1. **[Minor] Symbolic `period = 2` (`02`) control checks `WIDE` avoidance only against `WIDE_inner`, not `WIDE_outer` (`scripts/phase60_w1_c_phi_astra.py:572-576`, `notes/phase60/w1-c-phi-ternary-astra.md:146`).**
   - In `controls()`, line 572 tests `if inside(comp, arcs(20, 3**12, WIDE, True)): ct.append(j)` and line 576 checks `ct == ([] if period == 2 else [0, 2])`. While `inner=True` is the right conservative direction to certify *membership* in $W$ at offsets `0, 2` of `period = 3`, certifying *avoidance* of $W$ (for `period = 2`, and offset `1` of `period = 3`) requires checking `not inside(comp, arcs(20, 3**12, WIDE, False))` (as lines 574–575 already do for `PHI` and `NARROW`).
   - Independent check confirms the mathematical claim holds comfortably (`1/4, 3/4` give $v = 1/2$ and `3/13` gives $v = 6/13$, all well outside `WIDE_outer`), so this is a small verifier-tightness fix.

2. **[Minor] Evidence-label separation where external inputs or finite observations appear under `Paper proof` / `Conditional` lead-ins (`notes/phase60/w1-c-phi-ternary-astra.md:3, 66, 140`).**
   - At `L66` (`**Conditional.**`), the run-length implication for arbitrary fixed $\delta > 0$ depends on **both** the run hypothesis **and** the Evertse `External input` ($L = o(n)$ from `L62`; without Evertse, the self-contained Liouville bound of `L60` only covers $\delta > 1$). Labeling `L66` `**Conditional (with external input).**` makes the dependency explicit in the label itself.
   - At `L3` (`**Paper proof.**`), the final $o(n)$ sentence transparently cites "the restricted-denominator theorem cited below", though noting the self-contained vs. external-input split in the label would keep paragraph-level boundaries strict.
   - At `L140`, `**Fixed avoidance implication.**` is a descriptive lead-in rather than a standard repository evidence label, and its final sentence ("The verifier found 35 such links among cuts $0, \dots, 256$") appends a `Finite certificate` count to a `Paper proof` block.

### Nit

1. **[Nit] Even-parity exact 2-trit words asserted in prose but only `{1}`-checked in script (`scripts/phase60_w1_c_phi_astra.py:137-148`, `notes/phase60/w1-c-phi-ternary-astra.md:51-54`).**
   - `L51-53` states the exact $v$-intervals $(1/9, 2/9), (1/3, 4/9), (5/9, 2/3), (7/9, 8/9)$ and exact even-parity words `01, 21` for $(2, 0), (3, 1)$ (all mathematically true by exact squaring). `band_audit()` explicitly asserts the exact depth-2 cells `bad_words` for odd parity (`L146`), while for even parity it checks `check_digits(lift, 3, 2, {1})` and `immediate == [(1, 1), (4, 0)]`. Adding exact cell assertions (`12, 01, 21, 10`) for the four even-parity branches would bring script coverage into 1-to-1 correspondence with `L51-54`.

2. **[Nit] Strict inequalities in prose vs. floor/ceil formatting in script (`notes/phase60/w1-c-phi-ternary-astra.md:5, 114`, `scripts/phase60_w1_c_phi_astra.py:179, 464-465`).**
   - Prose states strict bounds (`> 303520/10^6`, `< 137747/10^6`, `> 276397/10^6`, `> 14782/10^9`), whereas `ppm(...)` and `ceil(...)` alone certify non-strict $\ge / \le$. All four strict inequalities are independently confirmed true (`303520.326...`, `137746.836...`, `276397.139...`, `14782.507...`); adding explicit strict `check(...)` inequalities in the verifier would make strictness machine-checked directly.

3. **[Nit] Forward reference in abstract (`notes/phase60/w1-c-phi-ternary-astra.md:3`).**
   - `L3` writes "follow the unique cycle $1 \to 3 \to 4 \to 2 \to 1$" before the branch index $j = (D + T)/Q = \lceil D/Q \rceil$ is defined at `L51`; adding "branch cycle" clarifies the labels on first read. (Also verified as a non-issue: at `L137`, $4a + 1 - B$ can vanish for even $h$ on $a = (B - 1)/4$, where $\gcd(0, B^2 - 1) = B^2 - 1 > 0$ preserves the divisibility, and $4a + 1 - B = 5 \cdot 3^{h-1} + 1 > 0$ never vanishes on successive `2` returns.)

---

## 4. Verdict

**`Accept with minor fixes`.** All theorems, proofs, algebraic identities, phase-measure bounds, signed rational certificates, finite transition graphs, Track D handoff claims, base-4 enlargements, AST checks, and dual script replays are mathematically sound and independently verified. Addressing the two `Minor` items (`WIDE_outer` check in `controls()` and evidence-label tightening at `L3, 66, 140`) is straightforward and leaves every mathematical claim intact. Cross-provider AI review is not independent human peer review.
