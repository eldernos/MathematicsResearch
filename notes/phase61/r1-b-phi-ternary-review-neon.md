# Phase 61 Cross-Provider Review — `R1-B-PhiTernary-Neon`

- **Reviewer:** `R1-B-PhiTernary-Neon` (`gemini-4-neon`, `xhigh`), cross-provider skeptical review of Phase 61 `W1-B-PhiTernary-Astra`.
- **Audited files (read-only; untouched):**
  - [`notes/phase61/w1-b-phi-ternary-astra.md`](w1-b-phi-ternary-astra.md) (`28,813` bytes, pure LF)
  - [`scripts/phase61_w1_b_phi_astra.py`](../../scripts/phase61_w1_b_phi_astra.py) (`20,077` bytes, pure LF, SHA-256 `618edd416b4fa4d42495f9e580817cc75ef64793c0098d2095575369e38034f6`)
- **Repository base checked:** `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43` (Phase 60 receipt).
- **Verdict:** **`Accept with minor fixes`** (`0` Critical, `0` Major, `2` Minor, `2` Nit).
- **Disclosure:** Cross-provider AI review is not independent human peer review.

---

## Executive Summary

All core mathematical arguments in [`w1-b-phi-ternary-astra.md`](w1-b-phi-ternary-astra.md) and exact finite checks in [`phase61_w1_b_phi_astra.py`](../../scripts/phase61_w1_b_phi_astra.py) withstand adversarial verification:

1. **Baseline attribution** accurately cites Phase 46 `GF-410`, Phase 51 Theorem `F2.2`, Phase 56 `ternary_full_alphabet_goldenRatio_iff`, and Phase 60 (`goldenRatio_wide_band_parity`, odd-wide `0022` cycle, proportional $3^{o(n)}$ paired-norm gcds, three-variable surface exclusion, and `BA-280`), with all 12 local links resolving cleanly.
2. **Odd-wide signed exits and enlarged 3-cut target:** The exhaustiveness proof of the 20 signed cells (12 exits, 8 continuations), the 20 full-turn genuine orbit witnesses, the 6 exits forcing `1` after an odd-wide predecessor, the strict pairwise disjointness of the 4 marked exit words (`201`, `0221`, `2201`, `0221`), the extendibility of the 6 surviving exits in the phase model, and the uniform $s \ge 12$ phase-length lift above `579633/10^6` (`> 57.9633%`) are all mathematically sound.
3. **Irrational `{02, 002}` gcd-and-surface-escaping family:** The echo surface and nested square-doubling `BA-280` words are exact. The probabilistic `{02002, 00202}` proof simultaneously establishing all four uniform proportional $3^{o(n)}$ paired-norm gcd bounds and finite vanishing on every fixed nonzero polynomial surface $H \in \mathbb{Q}[X,Y,W]$ in both floor lifts $P_i$ and $S_i$ is completely rigorous, with every valuation bound, root bound, block-conditioning independence step, carry-fixing identity, and Borel–Cantelli union bound verified.
4. **Fibonacci/Pell placement and smooth grid-displacement exclusion:** The certified even-wide hit at cut `388` (Pell index `76`, $k = 456 = 6 \cdot 76$, five cuts before `top = 393`) and the Corvaja–Zannier (arXiv:math/0311030v2, Proposition 2, (2.8)) exclusion of $\mathcal{P}$-smooth / bounded-grid-spacing returns to any fixed rational $a/b \in [0, 1]$ (including the $V = \pm 1$ subgroup exclusions via $F_{2l} = F_l L_l$) are sound.
5. **Independent replay & AST audit:** Both `python -I -B` and `python -I -B -O` exit `0` with empty stderr and byte-identical `884`-byte pure-LF stdout matching the note's SHA-256 digest; independent AST inspection finds zero floats, zero complex numbers, zero `ast.Div`, zero `ast.Assert`, zero negative-exponent powers, and only standard-library exact-arithmetic imports.
6. **Evidence-label discipline:** `OB-02` and individual trit recurrence for $\varphi$ and $\sqrt{5}$ remain explicitly `Open`. Two minor items (an unqualified `Paper proof.` header on the top summary paragraph covering a Corvaja–Zannier external-input theorem, and an unreduced `% r` modulus in the script's grid-defect congruence check) and two small nits are logged below.

---

## Findings Ledger

### Critical
*None.*

### Major
*None.*

### Minor

1. **[Minor] Top summary paragraph omits `External input` qualifier (`notes/phase61/w1-b-phi-ternary-astra.md`, line 5).**
   - **Location:** Line 5 starts with `**Paper proof.**` and ends with *"For the actual Fibonacci numerators, the third route rules out early returns at a fixed rational phase with displacement supported on a fixed finite set of primes."*
   - **Issue:** That final sentence depends on Corvaja–Zannier (`arXiv:math/0311030v2`, Proposition 2, (2.8)), which Section 3 (line 118) properly labels `**Paper proof with External input.**`. In addition, the first sentence (*"All twelve exits of the odd-wide cycle occur in the genuine orbit after a complete rotation"*) uses the finite exact-arithmetic witness verifications in `full_turn_witnesses()`.
   - **Recommended fix:** Qualify the opening paragraph header in line 5 (e.g., `**Paper proof (with External input for the final Fibonacci displacement sentence, and Finite certificate witnesses for the genuine orbit realizations).**`), matching the body labels and Phase 60 conventions.

2. **[Minor] Grid-defect congruence check in `fib_checks()` tests modulo $D_0$ rather than the reduced modulus $D_0/g$ (`scripts/phase61_w1_b_phi_astra.py`, line 440).**
   - **Location:** `fib_checks()`, line 440: `require(gcd(d, r) == g and (d * d - sign * t * t) % r == 0, "grid-defect congruence")`.
   - **Issue:** In Section 3 (line 131), the proof uses the reduced congruence $(D/g)^2 \equiv (-1)^k (b_0/g)^2 3^{2j} \pmod{D_0/g}$, which is equivalent to $D^2 \equiv (-1)^k b_0^2 3^{2j} \pmod{g D_0}$ (strictly stronger than $\bmod D_0$ whenever $\gcd(g, D_0/g) > 1$). In an independent replay across all `5,598` tested `(k, n, coord)` cases, `812` cases satisfy $\gcd(g, D_0/g) > 1$ (e.g., even $D_0$ with $4 \mid D_0$ and $g$ even), where $g^2$ automatically divides `d * d - sign * t * t` and masks part of the prime-power modulus in `% r`.
   - **Verification:** Independent replay verified that the stronger reduced check `d % g == 0 and t % g == 0 and ((d // g) ** 2 - sign * (t // g) ** 2) % (r // g) == 0` holds on all `5,598/5,598` cases, so the mathematics is unaffected.
   - **Recommended fix:** Replace `(d * d - sign * t * t) % r == 0` with the reduced check `((d // g) ** 2 - sign * (t // g) ** 2) % (r // g) == 0` (and update the script/stdout hashes if regenerated).

### Nit

1. **[Nit] Missing subject in prose sentence (`notes/phase61/w1-b-phi-ternary-astra.md`, line 112).**
   - Line 112 reads: *"In the first case has $7/50\le v\le53/300$"*. Change to *"The first case has $7/50\le v\le53/300$"* (or *"In the first case we have..."*).
2. **[Nit] Minor boundary/parameter notation precision (`notes/phase61/w1-b-phi-ternary-astra.md`, lines 65 and 133).**
   - On line 65, $M(J)$ counts marked sources in $4 \le n \le J$ *"requiring an odd-wide predecessor for the `5H−` exit."* Noting *"an odd-wide predecessor at $n-1 \ge 4$"* keeps the boundary self-contained with line 50 (harmless for $\varphi$ itself, since $n=4$ is branch 1 `2E+`, not `5H−`).
   - On line 133, writing $O_{b,C}(k)$ instead of $O_C(k)$ makes the dependence on the fixed rational denominator $b$ consistent with $O_b(D_0)$ and $O_b(k)$ in lines 133 and 140.

---

## Detailed Checklist Verification

### 1. Baseline Attribution
- **Phase 46 `GF-410`:** Checked against `docs/registry/GF.toml` (lines 6015–6023) and [`notes/phase46/w1-a-alternative-sonnet.md`](../phase46/w1-a-alternative-sonnet.md) (Theorem 2.4(2)). `GF-410` proves joint eventual omission is impossible in $(x, 2x)$ for every ternary digit $d \in \{0, 1, 2\}$ and every irrational $x$. Accurately attributed on line 9.
- **Phase 51 paired counts (`F2.2`):** Checked against [`notes/phase51/w1-f-synthesis-obligations-neon.md`](../phase51/w1-f-synthesis-obligations-neon.md) (Theorem F2.2(4), lines 248–249 & 257). The exact inequality $T_3(N; x) \le 2C_1(N; x) + C_1(N; 2x)$ holds for every irrational $x$ and $N \ge 2$. Accurately cited on line 9.
- **Phase 56 equivalence & Phase 60 parity:** Checked against [`NormalityChecker/Phase56ClassicalRecurrence.lean`](../../NormalityChecker/Phase56ClassicalRecurrence.lean) (`ternary_full_alphabet_goldenRatio_iff`, line 247) and [`NormalityChecker/Phase60Bridges.lean`](../../NormalityChecker/Phase60Bridges.lean#L247) (`goldenRatio_wide_band_parity`, exact line 247).
- **Phase 60 receipts & links:** All 12 local links in the note exist; the three Phase 60 file SHA-256 digests reported on line 152 (`5373264b...`, `0a8ed666...`, `f0d93363...`) and git base `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43` match the checked-out repository byte-for-byte.

### 2. Odd-Wide Exits, Disjointness of Marked Words, and Enlarged 3-Cut Target
- **Algebraic transport & signed integer $K$ (lines 17–30):**
  - On $P \ge Q$, $f(X) = Q^2 + QX - X^2$ decreases strictly with $f(P) - f(P+1) = 2P - Q + 1$, so $0 < F < 2P - Q + 1$ uniquely selects $P = \lfloor Q\varphi \rfloor$; similarly $0 < E < 2S + 1$ on $S \ge 0$ selects $S = \lfloor Q\sqrt{5} \rfloor$.
  - $S = 2P - Q + c$, $v = 2u - c$, $E = 4F - c(4P - 2Q + c)$, $b = 2a + c' - 3c$, $F' = 9F + 3a(Q-2P) - a^2$, $E' = 9E - 6bS - b^2$ all verified symbolically.
  - On odd-wide cuts ($n \ge 4$), `goldenRatio_wide_band_odd` forces the next two trits `(0,0)`, `(2,0)`, `(0,2)`, `(2,2)` for $j = 1, 2, 3, 4$, yielding exact triples $(a, b, c') = (0,0,0), (2,1,0), (0,1,1), (2,2,1)$.
  - $X = 10P + t_j$ ($t_j = 1, 7, 3, 9$) gives $K = X^2 - 10QX - 100Q^2 = (t_j - 10u)(10\sqrt{5}\,Q + t_j - 10u)$, with $K' = 9K$ on continuations, $K \equiv 3 \bmod 4$, $K \equiv t_j^2 \bmod 5$, and $K$ a square mod $81$ for $n \ge 4$, yielding exact local minima $(31, 29)$ for $j \in \{1, 4\}$ and $(19, 41)$ for $j \in \{2, 3\}$.
- **Exhaustiveness of the 12 exits & 20 signed cells (lines 32–44):**
  - $d = E'/Q' = 3(j - r) - 2b\sqrt{5} + (2bv - b^2/3)/Q$, $j' = \lceil d \rceil$, $T'/Q' = j' - d$ holds identically (including the integer endpoint $T' = 0$). Since $b < 3v < b+1$ and $b \in \{0, 1, 2\}$, the correction lies in $[0, (b^2+2b)/(3Q)]$ (identically $0$ for $j = 1$).
  - Boundary intersection logic in `exit_bounds()` (`L`: half-open `(dest - 4/81, dest]`; `wide`: closed `[dest - 1/2, dest - 4/81]`; `H`: open `(dest - 1, dest - 1/2)`) is exact. Parity $T' \equiv j' - c' \pmod 2$ and strict monotonicity of $d = 2\sqrt{5}\,v' - (v')^2/Q'$ in $u$ for $Q' \ge 243$ confirm the sign ordering around $u = t_j/10$.
  - All 20 full-turn source witnesses in lines 34–37 match `full_turn_witnesses()`, which verifies destination (`step=0`), source branch/sign (`step=1`), and four preceding odd-wide cuts (`step=2..5`, minimum $n-4 = 1376 \ge 4$) under both strict floor brackets.
- **Six forcing exits & the incoming-edge `5H−` lemma (lines 48–54):**
  - `2E+` and `3E-` force a `1` in the next two trits of $y$ by `goldenRatio_wide_band_parity`.
  - `2H-` ($1 < d < 3/2, c'=0 \implies 1/9 < y < 2/9$, word `01`), `4L-` ($4 - 4/81 < d \le 4, c'=1 \implies 25/27 < y < 26/27$, word `221`), and `2L-` ($2 - 4/81 < d \le 2, c'=1 \implies 19/27 < y < 20/27$, word `201`) are all verified by exact rational inequalities in `avoiding_exits()` (lines 104–110) with conservative $\sqrt{5}$ enclosures `LO`, `HI`.
  - For `5H-` from $j = 3$ preceded by odd-wide $j = 1$ at $n - 1 \ge 4$: $y = 9z$, $v_{n-1} = 2z < 2/9$, so $2\sqrt{5}(2z) \le 1 - 4/81 + (2/9)^2/81 = 1 - 4/81 + 4/81^2$, giving $y < \frac{9}{4\sqrt{5}}(1 - 4/81 + 4/81^2) < 26/27$; meanwhile $d > 4, c' = 1$ gives $y > (1 + 2/\sqrt{5})/2 > 25/27$, forcing `221`. Independent verification confirmed isolated cut `358` is preceded by `357` in `4E` (not odd-wide) and exits at `359` with `2220`, whereas `4657` is preceded by `4656` in `1O` and exits at `4658` with `2211`.
- **Pairwise disjointness of the 4 marked words (line 65):**
  - Including source trit $a$, the 4 marked non-wide exits produce `201` (length 3, positions $[n+1, n+3]$), `0221` (length 4, $[n+1, n+4]$), `2201` (length 4, $[n+1, n+4]$), and `0221` (length 4, $[n+1, n+4]$). Each contains all three trits `{0, 1, 2}`.
  - Two marked sources $n_1 < n_2$ cannot have $n_2 = n_1 + 1$ because $n_1 + 1$ is non-wide (`H` or `L`) while $n_2$ is odd-wide (`O`).
  - For $n_2 - n_1 \ge 2$, any overlapping suffix of length $\ge 1$ of the earlier word must be `1` (at gap 2 for `201`, or gap 3 for `0221`/`2201`) or `21` / `01` (at gap 2 for `0221`/`2201`). None of `1`, `21`, `01` is a prefix of `201`, `0221`, or `2201` (indeed, every marked word starts with two trits in `{0, 2}`). Thus the trit-position intervals are strictly pairwise disjoint, and $M(J)$ lower-bounds each of $C_0, C_1, C_2$ in the first $J + 4$ fractional trits of $\varphi$. Independent scan over $4 \le n \le 1600$ found 19 marked exits, all pairwise disjoint and matching their forced words.
- **Six surviving exits & phase-model extendibility (lines 56–63):**
  - All 7 single-source avoiding cylinders (`020000`, `0202`, `0002`, `00222`, `220000`, `2220`, `202`) and their genuine $\varphi$ cuts (`469, 88, 319, 414, 228, 358, 8`) check out. For the 6 surviving exits (excluding `3/5H-`), inverse-rotation displacement $3^{-r}(u - t_j/10)$ passes `odd_interval` at $Q_{\min} = 3^8$ for $r = 1..4$, and $|3^{-r}(u - t_j/10)| < 1/243$ passes at $Q_{\min} = 81$ for all $r \ge 5$.
- **Enlarged 3-cut target `> 57.9633%` (lines 67–71):**
  - $[229, 230]/2187 = [687, 690]/6561$ and $[691, 692]/6561$ are strictly disjoint with total length $4/6561$.
  - `extended_target()` checks that uniformly for every $s \ge 12$ (`err = 1/3**(12+i)` at offset $i \in \{0, 1, 2\}$), both intervals stay strictly inside non-wrapping $(0, 1)$ branches for $R/Q$ and $T/Q$, miss all three $A$ intervals and $N = [0, 1/20000]$ at all three offsets, hit odd-wide branches $(1, 3)$ at offsets $0, 1$ (missing $W_{\rm even}$), and exit at offset 2 strictly inside `4L-` (`6364/10^6 < T/Q < 43173/10^6 < 4/81`) and `5H-` (`1/2 < 981825/10^6 < T/Q < 994096/10^6`), both yielding `0221` at $s+1$ (realized at $s+1 = 7443, 4657$).
  - Adding $4/6561$ to the Phase 60 uniform $s \ge 12$ lower bound $579024/10^6$ gives $579024/10^6 + 4/6561 = 0.57963366\ldots > 579633/10^6$.

### 3. Irrational `{02, 002}` GCD-and-Surface-Escaping Family (Section 2)
- **Echo surface & `BA-280` square-doubling family (lines 77–81):**
  - Algebraic identity $(q_0(X - W) - P_b Y)^2 = q_0 Y (W - e)^2$ for $P_n = B^2 P_b + B(w-e) + w$, $Y = q_0 B^2$, $W = w$ is exact and nonzero ($X^2$ coefficient $q_0^2 \ge 1$).
  - The recursive construction $U_i = U_{i-1} U_{i-1} (02)^i (002)$ lies inside `BA-280`, has infinitely many `00` occurrences separated by unbounded runs of `02` (hence is irrational/aperiodic), has odd-wide runs of length $\le 2$ (for $Q \ge 3^{12}$), and generates arbitrarily long $e = 0$ squares at $b = 0$ with $(n-m)/n = 1/2$, which Phase 60's surface exclusion and Phase 59's variable-period repetition theorem rule out for $\varphi$.
- **Probability-one `{02002, 00202}` family — Audit of ALL FOUR $3^{o(n)}$ GCD bounds (lines 83–94):**
  - *Well-definedness & norm positivity:* Every concatenation of `02002` and `00202` is a `BA-280` word containing no `1`, no `22`, and no `000`. Thus the ternary expansion is canonical, $1 < x < 4/3$, and $F_i > \frac{5}{9} 9^i > 0$, $E_i > \frac{20}{9} 9^i > 0$ deterministically for all $i \ge 0$ (never zero; size $\Theta(9^i)$). The carry rule $c_i = \lfloor 2\{3^i x\}\rfloor = \mathbf{1}_{d_{i+1} = 2}$ holds identically.
  - *Small-prime valuations (divisor `1620`):* Because `000` never occurs and $P_0 = 1$, $v_3(P_i) \le 2$ for all $i \ge 0$. For $i \ge 3$, $v_3(F_i) = 2v_3(P_i) \le 4$; if $c_i = 0$, $v_3(S_i) = v_3(P_i) \le 2 \implies v_3(E_i) \le 4$; if $c_i = 1$, then $d_{i+1} = 2$, and since both blocks start with `0` and contain no `22`, necessarily $i \ge 1$ and $d_i = 0$, so $P_i \equiv 0 \bmod 3$ and $S_i = 2P_i - 3^i + 1 \equiv 1 \bmod 3$, giving $v_3(E_i) = 0$. Furthermore $F_i \equiv 1 \bmod 2$ and $E_i = 5Q^2 - S_i^2 \equiv 1, 5, 4 \bmod 8$, so $v_2 \le 2$; and $25 \mid 4F_i$ or $25 \mid E_i$ would force $5 \mid Q = 3^i$, impossible, so $v_5 \le 1$. Thus the $\{2, 3, 5\}$-part of every norm divides $4 \cdot 81 \cdot 5 = 1620$.
  - *Root count mod $d$ ($\gcd(d, 30) = 1$):* Modulo each prime power $p^e \parallel d$ ($p \ge 7$), the linear maps $P_n \mapsto 2P_n - Q$ (for $4F_n$) and $P_n \mapsto 2P_n - Q + c_n$ (for $E_n$ with fixed $c_n$) are bijections mod $p^e$, and $5Q^2$ is a unit mod $p^e$, so $Y^2 \equiv 5Q^2 \pmod{p^e}$ has at most $2$ solutions. By CRT there are at most $2^{\omega(d)}$ roots in $P_n \bmod d$.
  - *Deterministic divisor bound:* For $N \le 5 \cdot 9^n$, splitting primes at $K$ gives $\tau(N) \le (1 + \log_2 N)^K \cdot N^{\log_K 2}$ (using $a+1 \le 2^a \le (p^a)^{\log_K 2}$ for $p \ge K$). Letting $n \to \infty$ then $K \to \infty$ yields $\max_{m \le n} \tau(|U_m|) = \exp(o(n))$ uniformly and deterministically, bounding both the number of divisors $d \mid |U_m|$ and $\max 2^{\omega(d)}$.
  - *Block conditioning & injectivity mod $d$:* Fix rational $\varepsilon \in (0, 1/2)$ and $\delta > 0$, and $m \in [\varepsilon n, (1-\varepsilon)n]$. Conditioning on blocks $B_1, \dots, B_{k_0}$ ($k_0 = \lfloor m/5 \rfloor + 1$) completely fixes $P_m$, $c_m$, $S_m$, hence $|U_m|$ and its set of divisors $d \ge 3^{\delta n}/1620$ with $\gcd(d, 30) = 1$. Let $k_1 = \lfloor n/5 \rfloor$; conditioning on $B_{k_1 + 1}$ fixes the partial suffix of $P_n$ and $c_n$ (when $5 \mid n$, the next trit is deterministically the fixed leading `0` of $B_{k_1+1}$, so $c_n = 0$). Choosing $r = \min(k_1 - k_0, \lfloor \log_3(d)/5 \rfloor)$ gives $r \ge \min(\varepsilon, \delta)n/5 - 3$ whole free blocks $B_{k_1 - r + 1}, \dots, B_{k_1}$ independent of $B_1, \dots, B_{k_1 - r}$ and $B_{k_1 + 1}$, with $3^{5r} \le d$. Since $\gcd(3, d) = 1$, differences of $P_n$ over the $2^r$ free choices equal $3^{n - 5k_1}(T_1 - T_2)$ with $0 \le T_1, T_2 < 3^{5r} \le d$, so all $2^r$ residues mod $d$ are distinct. Hence $\mathbb{P}(d \mid V_n \mid B_1, \dots, B_{k_0}) \le 2^{\omega(d) - r}$. Summing over $d \mid |U_m|$, the 4 pairs $(U, V) \in \{F, E\}^2$, and $\le n$ values of $m$ gives $\le 4n \cdot \exp(o(n)) \cdot 2^{-\min(\varepsilon,\delta)n/5 + 3}$, summable in $n$. Borel–Cantelli plus countable intersection over rational $(\varepsilon, \delta)$ proves Assertion 1 for all real $0 < \varepsilon < 1/2$ and all four norm pairs.
- **Probability-one `{02002, 00202}` family — Audit of polynomial-surface escape (line 96):**
  - For nonzero $H(X, Y, W) \in \mathbb{Q}[X, Y, W]$ of total degree $d_0$, $\widetilde{H}(Z, Y, W) = H(Z + W, Y, W)$ is nonzero, so $G_n(Z, W) = \widetilde{H}(Z, 3^n, W)$ is nonzero for all but at most $d_0$ values of $n$.
  - For such $n$, at most $d_0$ values of $Z = 3^{n-m} X_m$ annihilate $G_n(Z, \cdot)$ identically. Conditioning on $B_{\lfloor m/5 \rfloor + 1}$ fixes $c_m$ and the partial suffix of $P_m$ while leaving $k_m = \lfloor m/5 \rfloor \ge \varepsilon n/5 - 1$ whole blocks free; since $S_m = 2P_m - 3^m + c_m$ is injective in $P_m$ for fixed $c_m$, both $P_m$ and $S_m$ take $2^{k_m}$ equally likely distinct values, bounding the exceptional-$Z$ probability by $d_0 2^{-\varepsilon n/5 + 1}$.
  - Outside exceptional $Z$, conditioning on $B_1, \dots, B_{k_0}$ and $B_{k_1 + 1}$ fixes $Z$, $c_m$, $c_n$, and boundary trits while leaving $k_1 - k_0 \ge (n-m)/5 - 2 \ge \varepsilon n/5 - 2$ whole blocks free. Both $W_P$ and $W_S = 2W_P + c_n - 3^{n-m} c_m$ take $2^{k_1 - k_0}$ equally likely distinct values, and $G_n(Z, W) = 0$ has at most $d_0$ roots in $W$, giving probability $\le d_0 2^{-\varepsilon n/5 + 2}$.
  - Summing over $m \in [\varepsilon n, (1-\varepsilon)n]$ is summable in $n$; countable intersection over $\mathbb{Q}[X, Y, W] \setminus \{0\}$, $\{P, S\}$, and rational $\varepsilon \in (0, 1/2)$ proves Assertion 2 simultaneously with Assertion 1.
  - *Fixed-prefix extension (line 98):* Verified that choosing a ternary cylinder strictly inside the open intersection of the genuine $(P_{N_0}, S_{N_0})$ floor cells and strictly below $\varphi$ preserves $F_i > 0, E_i > 0$ for all $i \ge 0$, shifts block counts by $O(1)$, and eventually violates the upper floor bracket $F_i < 2P_i - Q + 1$.

### 4. Fibonacci/Pell Placement & Smooth Grid-Displacement Exclusion (Section 3)
- **Early placement cores & Pell index `76` (cut `388`) (lines 102–114):**
  - Cassini identity $H_k^2 - 5B^2 = 4(-1)^k$ gives $e = Q(\varphi - A_k/B) = \frac{2(-1)^{k+1}Q}{B(H_k + B\sqrt{5})}$ and companion error $2e$. For $k \ge 3$, $H_k - 2B = F_{k-3} \ge 0$, so $Q \le B^2/100 \implies |e| < 1/200$.
  - Both core intervals ($z \in [23/40, 7/12] \implies T$ even in $W$ with margin $> 1/10$; $z \in [27/100, 28/100] \implies R/Q \in (345, 419)/1000$ with margin $> 1/200$) keep $z$ and $\{2z\}$ more than $1/10$ away from floor boundaries, certifying genuine floor agreement.
  - Independent verification of **cut `388` at Pell index `76`** ($k = 456 = 6 \cdot 76$): $(2 + \sqrt{5})^{152} = p + q\sqrt{5}$ matches $B = 2q, H_{456} = 2p, A_{456} = p + q$; cutoff is `top = 393`, so `n = 388` has `offset = 5` (five cuts before the cutoff); rational floors agree identically with genuine `floors(3^388)`; $z \approx 0.580122 \in [23/40, 7/12]$; $T_{388}$ is even with $T_{388}/3^{388} \approx 0.283435$ (margin $> 0.216 > 1/10$); and the next two trits of $\varphi$ are `12` (containing `1`). Likewise `k = 464, n = 400` (`offset = 0`, even-wide, next two trits `12`) and `k = 444 = 6*74, n = 382` (`offset = 1`, $A$-hit, $R/Q \approx 0.378624$, next seven trits `0211111` containing `{0, 1, 2}`) all pass independently.
- **Smooth grid-displacement exclusion (lines 116–140):**
  - *3-adic valuation:* $M^4 = 2I + 3M$ gives $F_{4l} = (M^{4l})_{2,1}$ with $i = 1$ term $3l 2^{l-1}$ of valuation $1 + v_3(l)$ and every $i \ge 2$ term having valuation $\ge i + v_3(l) - v_3(i) \ge 2 + v_3(l) > 1 + v_3(l)$. Hence $3^v \le 3k$ and $\log D_0 = k\log\varphi + O(\log k)$.
  - *Congruences & $S$-units:* For $n \ge v$ and $j = n - v$, $h = [t 3^j A_k]_{D_0}$ gives the exact rational phase numerator ($t = 1$ for $\varphi$, $t = 2$ for $\sqrt{5}$ since $H_k = 2A_k - B$). With $b_0 = bt$, $g = \gcd(b_0, D_0)$, and $\gcd(3A_k, D_0) = 1$, we get $\gcd(D, D_0) = g$ (so $D = 0 \implies D_0 \le b_0$) and $V = (-1)^k b_0^2 3^{2j}/D^2 \equiv 1 \pmod{D_0/g}$ with denominator $(D/g)^2$ coprime to $D_0/g$. For $U = \varphi^{4k}$, $\varphi^{2k} - (-1)^k = \sqrt{5}\,B\varphi^k$ gives $U - 1 \in B\mathcal{O}_K \subseteq (D_0/g)\mathcal{O}_K$.
  - *Application of Corvaja–Zannier (arXiv:math/0311030v2, Proposition 2, (2.8)):* If $D$ is $\mathcal{P}$-smooth, $(U, V)$ are $S$-units for the fixed place set $S$ above $\infty, 3b_0, \mathcal{P}$, with $\max(h(U), h(V)) = O_{b,C}(k)$ on $v \le n \le Ck$. For $V \neq \pm 1$, $N_{K/\mathbb{Q}}(U) = 1$ vs $N_{K/\mathbb{Q}}(V) = V^2 \neq 1$ proves multiplicative independence. Under absolute Weil-height normalization, the places $\nu$ above primes dividing $D_0/g$ contribute $\ge \log(D_0/g) \sim k\log\varphi$ to $-\sum_\nu \min(0, \log\max(|U-1|_\nu, |V-1|_\nu))$ (valid even for primes of $D_0/g$ lying in $S$, since Corvaja–Zannier Prop. 2 (2.8) sums over all places of $K$). Distinct $k$ give distinct $U$, contradicting (2.8) for small $\eta > 0$.
  - *Subgroup exceptions $V = \pm 1$:* $V = -1$ forces $(D_0/g) \mid 2$. $V = 1$ forces $k = 2l$ and $D = \sigma b_0 3^j$ ($\sigma = \pm 1$), hence $A_{2l} \equiv \sigma \pmod{D_0/g}$ and $B = F_l L_l \mid g 3^v (A_{2l} - \sigma)$. From $F_{2l+1} = F_{l+1}^2 + F_l^2 \equiv (-1)^l \pmod{F_l}$ and $2A_{2l} = L_{2l} + F_{2l} \equiv L_l^2 - 2(-1)^l \equiv -2(-1)^l \pmod{L_l}$, the two choices of $\sigma$ yield $F_l \mid 2g3^v$ or $L_l \mid 4g3^v$, both impossible for large $l$ since $g 3^v = O_b(k)$.
  - *Uniform divergence:* Taking $\mathcal{P} = \{p \le bM\}$ rules out $0 < |D| \le bM$ (including $|D| = 1$) for all large $k$ and all $v \le n \le Ck$, yielding $D_0 |h/D_0 - a/b| = |D|/b \to \infty$ uniformly.

### 5. Independent Replay & AST Audit
- **Host:** Windows x86-64, CPython 3.13.13 (local independent replay; read-only).
- **Script digest:** `20,077` bytes, pure LF (zero `\r`), SHA-256 `618edd416b4fa4d42495f9e580817cc75ef64793c0098d2095575369e38034f6` — exact match with line 159.
- **Mode 1 (`python -I -B scripts/phase61_w1_b_phi_astra.py`):** exit `0`, stderr empty (`0` bytes), stdout `884` bytes, pure LF, SHA-256 `f9d2635d9c0ab55af681702d974ac950ed31a05b81ffda0fcaa63e6636d008d3` — exact match with line 159.
- **Mode 2 (`python -I -B -O scripts/phase61_w1_b_phi_astra.py`):** exit `0`, stderr empty (`0` bytes), stdout `884` bytes, byte-identical to Mode 1 (`f9d2635d9c0ab55af681702d974ac950ed31a05b81ffda0fcaa63e6636d008d3`).
- **Independent AST walk:**
  - `ast.Constant` of type `float` or `complex`: `0`.
  - `ast.Div` (binary or augmented): `0`.
  - `ast.Assert`: `0`.
  - Forbidden names/attributes (`float`, `complex`, `eval`, `exec`, `compile`, `__import__`, `pow`, `round`, `Decimal`, `__truediv__`): `0`.
  - `ast.Pow`: all 35 occurrences inspected; every exponent is a provably nonnegative integer (`0` negative-exponent powers).
  - Imports: `ast`, `sys`, `collections.Counter`, `fractions.Fraction as Rat`, `itertools.product`, `math.gcd`, `math.isqrt`, `pathlib.Path` — `0` unapproved imports.

### 6. Evidence-Label Discipline
- `OB-02` and individual ternary digit recurrence for $\varphi$ and $\sqrt{5}$ remain explicitly `Open` (lines 3, 71, 98, 142); no benchmark status changes are claimed.
- Finite computations (`full_turn_witnesses`, `genuine_exits`, `local_controls`, `fib_checks`) are explicitly labeled `Finite certificate`, conditional 3-cut targets are labeled `Conditional`, external inputs (Evertse/Schlickewei and Corvaja–Zannier) are cited and labeled in the body sections (with Minor 1 flagging the unqualified `Paper proof.` lead on line 5), and line 159 states that cross-model review is not independent human peer review.
