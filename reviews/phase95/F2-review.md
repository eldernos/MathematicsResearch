# Independent adversarial review: Phase 95 Package F2 (`notes/phase95/Binary/`)

- **Audited base commit:** `f5737512543ea790d7fa1ffe3b15f33199198af9` (package-declared builder base `76e855a872779cce7d218b7ae7ef26040db4c1df`, verified ancestor of audited commit)
- **Package:** `notes/phase95/Binary/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Cross-checked:** `AGENTS.md`, `docs/phase95-dispatch.md` (§Common contract & §F2), `notes/phase94/Binary/README.md` (`GF-682`), `notes/phase94/Binary/verify.py`, `reviews/phase94/G1-review.md`, `notes/phase93/Binary/README.md` (`GF-673`), and `notes/phase92/Binary/README.md` (`GF-661`)
- **Review type:** Fresh independent cross-family adversarial proof and code review (authoring family: Codex; reviewing family: Gemini)
- **Verdict:** **ACCEPT**
- **Finding counts:** **Blocker: 0 · Major: 0 · Minor: 0**

> **Standing disclaimers.** The general exclusions ($d = 3^e$ for both R2 and R4, squarefree and $\gcd(P, d) = 1$ for R2, $r > 2^{N-1}$ for R4 prime powers) and the exact two-residue sign recovery formula are **Paper proof** conditional on the cited Phase 90–94 inputs (`GF-645`, `GF-646`, `GF-650`, `GF-661`, `GF-673`, `GF-682`). No Lean 4 formalization is claimed and no benchmark status changes. The **Finite certificate** (`verify.py`) and all independent finite computations below certify **only their stated finite inputs** and supply no universal proof or asymptotic extrapolation. This is an automated cross-model review; **cross-model review is not independent human peer review**. The Profile v2 assessment is an offline mathematical impact check; no external network calls were made and no public PDF was fetched.

---

## 1. Component verdicts and finding ledger

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **Unconditional $d = 3^e$ exclusion** (§3) | Half-period folding $T \equiv d R(z) \pmod{G_0}$, rotation identity (5), nesting contradiction and $2H/3$-shift $1/3$-spacing contradiction for both R2 and R4 | **ACCEPT** | 0 | 0 | 0 |
| **R2 & R4 denominator restrictions** (§3) | R2 squarefree & $\gcd(P, d) = 1$ (prime or two-prime $P = \varphi(d)/2$, $r \nmid s-1$); R4 prime power $d = r^e \implies r > 2^{N-1}$ | **ACCEPT** | 0 | 0 | 0 |
| **Two-residue score difference & sign recovery** (§§2, 4) | Five-interval lift, carry/tilt congruences on the same cut, (1)–(4), lift multiplicity $\ell \mid Q/h$, bounded rotation tail $m_*$, exact recovery (6), short-range divisibility criterion | **ACCEPT** | 0 | 0 | 0 |
| **Stop rule, obligation separation & Profile v2** (§6) | Six-level obligation separation, honest stop rule, offline confirmation that Profile v2 needs no correction | **ACCEPT** | 0 | 0 | 0 |
| **Finite certificate & replay** (§5, `verify.py`, `expected.txt`) | Isolated `-I -B` and `-I -B -O` replays, zero floats/complex/`assert`/`/`, full Fact (8) coverage (`1,828` / `364`), `20` built-in + `5` extra adversarial corruptions | **ACCEPT** | 0 | 0 | 0 |
| **Total** | Phase 95 Package F2 (`notes/phase95/Binary/`) | **ACCEPT** | **0** | **0** | **0** |

### Blocker (0) · Major (0) · Minor (0)

None. Every mathematical step, edge case, sign, congruence, inequality, stop-rule boundary, markdown link, and finite check survived independent adversarial reconstruction and falsification attempts. In particular, the Phase 94 `G1-review.md` Minor #1 omission (Fact (8) skipping $r \mid H$) is cleanly fixed and explicitly counted (`1,828` triples, including all `364` with $r \mid H$).

---

## 2. Adversarial mathematical reconstruction

### 2.1 Setup, same-candidate congruences, and five-interval lift (§§1–2)

At a hypothetical rational global minimizer $t = a/d$, `GF-682` unconditionally establishes $p = 0$, $d > 2^{N - 1040384}$ ($N \ge 67\,108\,864$, $H_b = N - 40$), $P = \mathrm{ord}_d(2)$, $Q = 2d/\gcd(a+d, 2d) < 4P$ ($Q = d$ for odd $a$, $Q = 2d$ for even $a$), $t \in I$, $Z(t) \subset J$, active hull width $\le 2^{-N}$, R1/R3/R5 excluded, and every distinct active pair $z_r < z_s$ enclosing $\nu = |I| \ge 1$ cyclic visits including an early visit $P - i \ge H_b$.

- **Integer sweep coordinates:** With unnormalized cyclic weights $w_i = 2^{P - i}$ ($0 \le i < P$, summing to $2B = 2(2^P - 1)$), $T_j = Bd L_j = \sum_{i=0}^{P-1} w_i(x_i - d\mathbf{1}_{u_i > z_j})$ and $U_j = -Bd\beta_j = \sum_{u_i < z_j} w_i x_i$ are integers satisfying $T_s - T_r = d\sum_I w_i$, $U_s - U_r = \sum_I w_i x_i$, $T_j \equiv Pa \pmod d$, and $U_s - U_r \equiv \nu a \pmod d$.
- **Five-interval lift thresholds and non-wrapping seam:** Independent exact-rational evaluation at the endpoints of both $I$ and the wider model window $[1/5, 1/3]$ confirms strict ordering $0 < 2t < 1 - t < 4t < 1 + t < 1 + 3t < 2$ and $\alpha + 2t < \beta < \alpha + 4t$. Rows $1, 3, 4$ lift strictly below $\alpha$, row $0$ lifts to $(\alpha, \alpha + 2t) \subset (\alpha, \beta)$ (action $4$, bit `1`), and row $2$ lifts to $(\alpha + 4t, \alpha + 1 + t) \subset (\beta, \alpha + h)$ (action $2$, bit `1`). Only the $\alpha$-threshold contributes kinks. Moreover, every interior cell boundary $i \in (j, j+D]$ of row zero satisfies $0 < 2i/Q < 2t$, avoiding all five seam phases $\{0, 1+t, 2t, 1+3t, 4t\} \pmod 2$; hence $1 \le m_i = (-ni \bmod Q) \le Q - 5$ and $e_i = Q - 5 - m_i \ge 0$ hold unconditionally on row zero (even without invoking the localized $N$-bit prefix and $H_b$-bit suffix, which force $N \le m_i \le Q - H_b - 5$). Across each kink, `01100` shifts to `10001`, giving $N_i - N_{i-1} = 5 \cdot 2^{e_i}$ with $e_i \equiv ni - 5 \pmod Q$.
- **Active-tilt congruences on the same candidate:** With $v = Q(1+t)/2$ ($\gcd(v, Q) = 1$) and $n = v^{-1} \bmod Q$, both parities satisfy $n(Q/d)a \equiv 2 \pmod d$. In $K_0 Y = fT - (Q/d)B(3d - 7a)$ ($K_0 = 10B$, $f = 5Q/d \in \{5, 10\}$), reducing modulo $d \mid B$ gives $nb \equiv nc \equiv 10P \pmod d$ on the same candidate cut. Because $p = 0$ and $d$ is odd, $4 \nmid Q$, so $5 \nmid E = 2^Q - 1$; hence $32$, $f$, $X - 1 = 2^n - 1$ ($\gcd(n, Q) = 1$), and $N_j$ (via $32(X-1)N_j \equiv 5 X^{j+1} \pmod E$) are all units modulo $E$.
- **Exact sign and both period residues (1)–(4):** For $F = BdE(\mathcal{S}_r - \mathcal{S}_s)$ (left minus right):
  - Direct cell integration gives $fF = fE(U_s - U_r) - K_0\sum_{i=0}^{D-1} N_{j+i} + b N_j - c N_{j+D}$, and multiplying by $32(X-1)^2$ modulo $E$ yields (1): $32f(X-1)^2 F \equiv -5 X^{j+1} A \pmod E$ with the exact minus sign and unit retained.
  - Summing by parts yields (2) with strictly positive kink weights $5T_s - B(3d - 7a + 10di/Q) = 5Bd(L_s - \xi_i) > 0$ (and $10d/Q \in \{5, 10\} \subset \mathbb{Z}$), proving $F \in \mathbb{Z}$.
  - Telescoping $-5T_s \sum 2^{e_i} = -T_s(N_{j+D} - N_j)$ yields (3): $F = E(U_s - U_r) - T_s N_{j+D} + T_r N_j + B\bigl[(3d - 7a)(N_{j+D} - N_j)/5 + (10d/Q)J_1\bigr]$. Reducing modulo $B$ equates $EU - TN \pmod B$ at a tie; reducing modulo $d \mid B$ recovers $\nu E \equiv P(N_{j+D} - N_j) \pmod d$; reducing $J_1$ modulo $g = 2^h - 1 = \gcd(B, E)$ ($h = \gcd(P, Q)$) via $2^h \equiv 1 \pmod g$ yields the $h$-class arithmetic-progression formula (4) for $F \bmod Bg$.

### 2.2 Unconditional exclusion of $d = 3^e$ for both R2 and R4 (§3)

Attempting falsification on $d = 3^e$ ($e \ge 3$ by localization) confirms every step for both numerator parities and every $\nu \ge 1$:

- **Order and common divisor:** $v_3(2^2 - 1) = 1$ and cubing raises the $3$-adic valuation by $1$, giving $P = \mathrm{ord}_{3^e}(2) = 2H$ ($H = 3^{e-1}$), $2^H \equiv -1 \pmod d$, and $H \mid Q \in \{3H, 6H\}$. Setting $G_0 = 2^H - 1$ gives $G_0 \mid \gcd(B, E)$ and $G_0 \equiv -2 \equiv 1 \pmod 3$, so $\gcd(G_0, d) = 1$.
- **Exact half-period folding:** Pairing $i \in \{0, \dots, H-1\}$ with $i + H$ uses $x_i + x_{i+H} = d$ and $w_i \equiv w_{i+H} \equiv 2^{(P-i) \bmod H} \pmod{G_0}$. Since $z \in J$ satisfies $1/2 < z < 2/3$ and $z \notin \{u_k\}$ (hence $u_i \notin \{z, 1 - z\}$), $1 - \mathbf{1}_{u_i > z} - \mathbf{1}_{1 - u_i > z} = \mathbf{1}_{1-z < u_i < z} = b_i(z)$, yielding $T \equiv d R(z) \pmod{G_0}$ with $R(z) = \sum_{i=0}^{H-1} 2^{(P-i) \bmod H} b_i(z)$. Because $P = \varphi(d)$, all units modulo $d$ appear in the orbit; for $e \ge 3$, $(d-1)/(2d) \in (1-z, z)$ and $1/d \notin (1-z, z)$ (both coprime to $3$), forcing $0 < R(z) < G_0$.
- **Two independent contradictions from (5):** Reducing (3) modulo $G_0 \mid \gcd(B, E)$ at a tie and canceling the units $d$ and $N_j$ gives $2^{nD} R(z_s) \equiv R(z_r) \pmod{G_0}$. Because $0 < R(z_r), R(z_s) < 2^H - 1$, this is an exact circular rotation of $H$-bit words, preserving Hamming weight.
  1. *Nesting + intervening visit:* Since $z_r < z_s$ and $z_r > 1/2$, $(1 - z_r, z_r) \subset (1 - z_s, z_s)$, so $b_i(z_r) \le b_i(z_s)$ pointwise; equal Hamming weight forces $b_i(z_r) = b_i(z_s)$ for all $i$. Any intervening visit $u_{i_0} \in (z_r, z_s)$ yields $b_{i_0 \bmod H}(z_s) = 1 > 0 = b_{i_0 \bmod H}(z_r)$, an immediate contradiction for every $\nu \ge 1$.
  2. *Self-rotation + $1/3$-spaced triples:* Equality $R(z_r) = R(z_s)$ also forces $b_i(z_r)$ to be invariant under shift $nD$. Since $\gcd(n, Q) = 1$ and $0 < D < Q/32 \le 3H/16 < H$, $H \nmid nD$; as $H = 3^{e-1}$, the generated subgroup contains $H/3$ and hence $2H/3$. Passing to $2H/3$ (rather than $H/3$, where $2^{H/3} \equiv -1 \pmod{d/3}$) is exact: $2^{2H/3}$ has order $3$ modulo $d$ and satisfies $2^{2H/3} \equiv 1 \pmod{d/3}$, so each orbit triple is $\{x_0/d, x_0/d + 1/3, x_0/d + 2/3\}$, which cannot fit inside $(1 - z_r, z_r)$ of length $2z_r - 1 < 1/3$.

### 2.3 Surviving R2 denominator restriction: squarefree & $\gcd(P, d) = 1$ (§3)

- **Prime powers $d = r^e$ ($e \ge 2$):** `GF-682` §5 already excluded every repeated prime power in R2 except $d = 3^e$ with even numerator; the §3 theorem removes that lone exception.
- **Two distinct odd primes $d = r^u s^v$ ($3 \le r < s$, $u, v \ge 1$):** `GF-682` §4 forces odd $a$, $Q = d$, and $P = \varphi(d)/2 = r^{u-1} s^{v-1} (r-1)(s-1)/2$. Every prime factor of $\mathrm{ord}_r(2) \mid (r-1)$ is $< r < s$, so $\gcd(\mathrm{ord}_r(2), d) = 1$ and $\mathrm{ord}_r(2) \nmid Q$; the R2 singleton cyclic-count condition forces $r \nmid P$, hence $u = 1$ and $r \nmid (s - 1)$. With $r \nmid (s - 1)$ established first, $\gcd(s - 1, d) = \gcd(s - 1, r s^v) = 1$, forcing $\gcd(\mathrm{ord}_s(2), d) = 1$, hence $s \nmid P$ and $v = 1$.
- **Conclusion:** Every surviving R2 denominator is squarefree and satisfies $\gcd(P, d) = 1$ (either a prime $r > 3$, or a product $rs$ with odd $a$, $P = \varphi(d)/2$, and $r \nmid s - 1$). Independently verified exhaustively for all odd $3 \le d \le 5000$ (with zero exceptions).

### 2.4 Surviving R4 prime-power restriction: $d = r^e \implies r > 2^{N-1}$ (§3)

For $d = r^e$ ($e \ge 2$) in R4, the §3 theorem forces $r > 3$ ($r \ge 5$). `GF-682` §4 gives $\varphi(d)/P \le 3 < r$ (which automatically excludes Wieferich prime powers, where $\varphi(r^e)/P \ge r \ge 5$), so $r^{e-1} \mid P$. Because $r > 3$, $\mathrm{ord}_r(2) \nmid 2$ and $\gcd(\mathrm{ord}_r(2), r) = 1$, so $\mathrm{ord}_r(2) \nmid Q \in \{r^e, 2r^e\}$; hence the cyclic-count condition forces $r^{e-1} \mid \nu$. Since the $\nu$ intervening cyclic visits are distinct integer multiples of $1/d$ strictly inside $(z_r, z_s)$ of width $\le 2^{-N}$,
$$r^{e-1} - 1 \le \nu - 1 < d \cdot 2^{-N} = r^e \cdot 2^{-N}.$$
Dividing by $r^{e-1}$ gives $r > 2^N(1 - r^{1-e}) \ge \frac{4}{5} 2^N > 2^{N-1}$ (for all $r \ge 5, e \ge 2$, where $N \ge 67\,108\,864$ is the variable forward agreement length of `GF-682` §1).

### 2.5 Combined modulus, bounded rotation tail, and exact sign recovery (§4)

- **Lift multiplicity $\ell = \gcd(B, E/g)$:** Factoring $g = \gcd(B, E) = 2^h - 1$ gives $\gcd(E, Bg) = g\ell$ and $L_* = \mathrm{lcm}(E, Bg) = BE/\ell$, with CRT equation $(E/(g\ell)) k \equiv (R_B - R_E)/(g\ell) \pmod{B/\ell}$ invertible modulo $B/\ell$. Any prime $r \mid \ell$ divides both $B$ and $E$, hence divides odd $g = 2^h - 1$; by the elementary binomial lifting argument on $2^h = 1 + g$, $v_r(E/g) = v_r(Q/h)$, proving $\ell \mid Q/h$ (and since $\ell$ is odd and $Q \in \{d, 2d\}$, $\ell \mid d$, so $m_* = \mathrm{bits}(d) + \mathrm{bits}(\ell) + 2 \le 2\,\mathrm{bits}(d) + 2 \le 2\,\mathrm{bits}(d) + 3$). Independently verified for all $1 \le P, Q < 40$.
- **Tail window and recovery (6):** On row zero $(j, j+D] \subset \{1, \dots, Q - 1\}$, $m \mapsto (-mv \bmod Q)$ visits each $i \in (j, j+D]$ with $m_i < m_*$ exactly once, and never hits $m \ge Q - 4$ inside $(j, j+D]$. Since $0 < L_s - \xi_i < L_s - L_r \le 2$ (even in the unlocalized model sweep),
  $$0 \le F_0 - F \le 10 Bd \sum_{m \ge m_*} 2^{Q - 5 - m} = \frac{5}{8} Bd\, 2^{Q - m_*} < \frac{BE}{4\ell} = \frac{L_*}{4},$$
  because $2^{m_*} > 4d\ell$ gives $\frac{5}{2} d\ell / 2^{m_*} < 5/8 < 63/64 \le 1 - 2^{-Q}$ for all $Q > 5$. Thus $F = F_0 - ((F_0 - R_*) \bmod L_*)$ recovers the exact signed integer $F$ (and when $R_* \equiv 0 \pmod{L_*}$, $F = 0 \iff 0 \le F_0 < L_*/4$).
- **Short-range divisibility criterion:** For placed endpoints enclosing all visits in $I$, both the visit barycenter $b_{r,s}$ and the average slope $\frac{1}{L_s - L_r}\int_{L_r}^{L_s} G'(L)\,dL$ lie in $[z_r, z_s]$, so $|F| \le BE\, d(L_s - L_r)(z_s - z_r)$. When $\ell d(L_s - L_r)(z_s - z_r) < 1$, $|F| < L_*$, so $R_E = R_B = 0 \iff F = 0$.
  - For R2: $\gcd(P, d) = 1$ gives $h = 1$ (odd $a$, $g = 1 \implies \ell = 1$) or $h = 2$ (even $a$, $d > 3$ prime, $P = d - 1$, $g = 3$, $3 \nmid Q/h = d \implies \ell = 1$).
  - For any full orbit of units ($P = \varphi(d)$): $d = r^e$ with $r > 3$, so $r \nmid E$ and $\ell \mid Q/h$ odd forces $\ell = 1$. Consecutive units mod $r^e$ ($r \ge 5$) are at distance $\le 2/d$, so bracketing $z_r < u_{(1)} < \dots < u_{(\nu)} < z_s$ by the neighboring units gives $d(z_s - z_r) < 2(\nu + 1)$. With $L_s - L_r \le 2^{-39}$, $\ell d(L_s - L_r)(z_s - z_r) < 2^{-38}(\nu + 1) < 1$ whenever $\nu + 1 < 2^{38}$ (including R2 with a full orbit of units, cleanly scoped without overclaiming for two-prime R2 cuts).

### 2.6 Obligation separation, stop rule, and Profile v2 (§6)

Section 6 explicitly separates all six obligations—(1) congruence solution, (2) local tie, (3) two globally active peaks, (4) global minimization, (5) uniqueness among irrational cuts, and (6) irrationality of $M$—and honestly observes the Phase 95 F2 stop rule by stating that neither the sign algorithm on given data nor a longer census supplies the missing uniform global step for the remaining R2/R4 configurations. Published Profile v2 (`2612.signed-discrepancy-binary-champernowne` v2) needs no correction: every new result strengthens necessary conditions under the same rational-minimizer hypothesis while preserving the cross-piece caveat and open-problem boundaries.

---

## 3. Isolated verifier replay, code audit, and independent checks

### 3.1 File integrity and independent AST audit

| File (`notes/phase95/Binary/`) | Bytes | CR bytes | SHA-256 (LF) |
| --- | ---: | ---: | --- |
| `.gitattributes` | `19` | `0` | `d60f352d0db1404c70afb4bb8b2ca3fd1c610572aa40720e8a0b7baa7885418c` |
| `README.md` | `17827` | `0` | `b9a8d29dea5b1940916ba95ca6c69f4541ee090cc527cec41e28d0f1985ca594` |
| `verify.py` | `23854` | `0` | `b5c7599de75daae62edc5a0f70f1e469c99dc2ef3ef7489df00cc079814fd061` |
| `expected.txt` | `1441` | `0` | `c67a5ade0ecd861ddddf67083ebf411d02ca9cc3fefe71ea156bdf6506f17db0` |

- **Independent AST audit of `verify.py`:** `asserts=[]`, `divs=[]`, `fconsts=[]`, `fnames=[]` (zero `assert` statements, zero `/` true-division operators, zero `float` or `complex` literals or names). All verification checks are unconditional via `check()` and execute identically under `-O`.
- **Markdown link audit of `README.md`:** All 14 relative file links and section anchors resolve to existing files and exact headings.

### 3.2 Isolated replay in both interpreter modes

On Windows AMD64, CPython `3.13.13`, `notes/phase95/Binary/verify.py` alone was copied into two fresh empty scratch directories and executed independently:

| Command | Exit code | `stderr` bytes | `stdout` bytes | SHA-256 | Match to `expected.txt` | Elapsed |
| --- | ---: | ---: | ---: | --- | --- | ---: |
| `python -I -B verify.py` | `0` | `0` | `1441` | `c67a5ade0ecd861ddddf67083ebf411d02ca9cc3fefe71ea156bdf6506f17db0` | **Byte-identical** | `14.21 s` |
| `python -I -B -O verify.py` | `0` | `0` | `1441` | `c67a5ade0ecd861ddddf67083ebf411d02ca9cc3fefe71ea156bdf6506f17db0` | **Byte-identical** | `18.45 s` |

### 3.3 Independent recomputations and adversarial corruption checks

1. **First-principles score recomputation on the three placed opposite-drift cuts:** Computing $C(t, z) - W(t, z)$ and the optimal action recursion directly from the raw definitions of $c_t(y)$ and $K(u, z)$ (sharing zero code with `verify.py` and bypassing the five-interval lift) independently reproduced all three table entries with exact integer $F = BdE(\mathcal{S}_r - \mathcal{S}_s)$:
   - `109/341` ($P = 10, Q = 341$, pieces 5, 6): $F < 0$ (Right higher), $F \bmod B = 841$.
   - `187/585` ($P = 12, Q = 585$, pieces 6, 7): $F < 0$ (Right higher), $F \bmod B = 2077$.
   - `262/819` ($P = 12, Q = 1638$, pieces 6, 7): $F < 0$ (Right higher), $F \bmod B = 2325$.
2. **Fact (8) coverage (`G1-review.md` Minor #1 closure):** Independent enumeration over all odd moduli $3 \le d \le 799$ reproduced all `1,828` triples $(d, r, H)$ with $H \mid P$ and $r \mid 2^H - 1$, including all `364` cases with $r \mid H$, confirming $H S_H \equiv P \pmod{r^{v_r(P)+1}}$ in every case.
3. **Pure row-zero coverage:** Instrumented inspection confirmed that the `short range` divisibility equivalence check actively executes on `4` of the `14` placed pure pairs; the `2` pairs passing modulo $B$ are `25/93` ($P = 10, Q = 93, h = 1, \ell = 1, D = 2$, which also passes modulo $Bg = B$ while failing modulo $E$) and `334/1365` ($P = 12, Q = 2730, h = 6, \ell = 7, D = 156$, which passes modulo $B$ and is eliminated modulo $Bg$).
4. **Deliberate corruptions:** All `20` built-in corruptions in `negatives()` (including the `7` new Phase 95 F2 corruptions covering `mask period`, `weighted score`, `incompatible residues` at $\ell = 3$, `tail window`, and `complex` literal/constructor) are rejected with their exact expected error labels. Five additional adversarial mutations tested on isolated scratch copies (`ell = 1`, flipping the sign of `re`, adding `+1` to `moment()`, shrinking `M = 1`, and widening the ternary mask interval to `2*d < 7*x < 4*d`) all exited nonzero with immediate diagnostic errors (`ValueError` on modular inverse, `E residue`, `folded moment`, `tail window`, `folded sweep`).
