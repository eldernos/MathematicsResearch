# Phase 59 R2-Ex · Placed Logarithm Test and Log-Free Transfer Review (Neon)

**Reviewer:** `R2-Ex-LogB1B2-Neon` (Gemini 4 Neon, cross-provider skeptical review of `W2-Ex-LogB1B2`).  
**Branch / Baseline:** `research/phase-59-classical-digit-distribution` (mathematical baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`, working checkout `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`).  
**Audited files (read-only; neither edited, no commit made):**
- [w2-ex-log-b1b2-astra.md](w2-ex-log-b1b2-astra.md) (SHA-256 `6e75319d7d755c78147420807ffef5a63acb57ac4fa1b4a52d340254af238607`)
- [phase59_w2_ex_log_b1b2_astra.py](../../scripts/phase59_w2_ex_log_b1b2_astra.py) (20,753 bytes, SHA-256 `56aade7ceb0d55a9a8ec53da9d051c8352d283cd72dcf2b8d92fcaa56972410f`)

**Cross-checked references (read-only):** [w1-b1-log-short-hits-sol.md](w1-b1-log-short-hits-sol.md) (SHA-256 `9fffe012294379f18327225d339a816ce667991cf2056b35af3466a2b0baf256`), [w1-b2-log-placed-hit-astra.md](w1-b2-log-placed-hit-astra.md) (SHA-256 `c0a6a73cfb387d2ad826f96547bd942d96297285bcd2231036ab435b7aa32e15`), [Phase 58 W2 exchange](../phase58/w2-ex-log-b1b2-astra.md), [`OB-12`](../../docs/benchmarks/occurrence-benchmarks.toml#L244-L263), and [`BC-09`](../../docs/benchmarks/classical-constants.toml#L223-L245).  
**Replay host:** Windows x86-64, CPython 3.13.13 (Anaconda; local execution, no WSL).

> **Review caveat.** This is a cross-provider AI skeptical review. Cross-model AI review is **not** independent human peer review, and it does not modify any benchmark status or registry entry.

---

## Verdict

**Accept.**

**Finding summary:** `0 Critical`, `0 Major`, `0 Minor`, `6 Nit`.

Every mathematical proof, exact constant, boundary convention, and finite certificate in [w2-ex-log-b1b2-astra.md](w2-ex-log-b1b2-astra.md) and [phase59_w2_ex_log_b1b2_astra.py](../../scripts/phase59_w2_ex_log_b1b2_astra.py) holds up under independent re-derivation and independent rational replay:

1. **Placement classification (§1):** Exact iff characterization of $3^h 0$ ($q > 12 \cdot 4^h$ for $a \ge 3$), Beatty-difference gaps of $4$ or $5$, guarded full-placement natural density $1 - \log_4 3$ (properly labeled with 1D irrational rotation as `External input`), and uniform existence of $3^{h-3} 00$ inside $W_q$ for every $a \ge 7$ all verify without gaps.
2. **Splice, exceptional sets, absolute recovery, and signed count (§§2–3):** Both exceptional sets $E(D)$ and $E(D+\eta)$, their intersection (3), the residue bands (4), the fixed unadjusted `atanh(1/3)` recovery, the nested carry test (5) with suffix lower bound $7\lfloor q/36\rfloor$ for $q \ge 9$, and the exact bit-corrected Fourier identity (6) all verify with exact endpoint conventions.
3. **Log-free quantitative transfer (§4):** The weighted incidence bound (7), the prefactor ceiling $2(\lfloor p/4^h\rfloor + 1) \le 4$, the boundary-exact Chernoff/binomial tilt at $k = \lceil h/1000\rceil$ and $z = 1/256$ (using $r < \lceil h/1000\rceil \iff r < h/1000$ for integer $r$), the exact integer inequality $256 \cdot 769^{1000} < 256^{1000} \cdot 4^{800}$ ($\log_4\rho \approx 0.797420 < 4/5$), and the resulting asymptotic constant $1 / (2 \cdot 1001) = 1/2002$ in $M \ge c q^{4/5} \implies H \ge (c/2002) q^{4/5}$ eventually are completely sound.
4. **BA-268 zero-short and zero-genuine proof (§5):** The binomial lcm lower bound $G \ge 2^r / ((r+1)r^4)$, off-diagonal identity $([v]_4, 3 - \lfloor v/3\rfloor)$, lower quarter-clearance $[4^{j+1}]_q / (4q) \ge 1/q$ on all $j < q/3 - 1$ (ruling out B1's lone possible hit $j \equiv q/3 - 1 \bmod q/3$ throughout $W_q$ and its $h$-row guard), vanishing of both carry corrections in (6), failure of (5), and membership of every controlled placed block in (3) all hold rigorously.
5. **Finite certificates & benchmark status (§§5–6):** Both isolated replay modes (`python -I -B` and `python -I -B -O`) exited `0` with empty stderr, byte-identical 1,558-byte LF stdout, exact SHA-256 agreement with the note's receipt, and a clean independent AST audit (`0` violations). Independent rational recomputation (using $2^{100}$ scaling, direct noncore summation, and direct $2\operatorname{atanh}(1/3)$ cross-checks) reproduces all 11 same-row witnesses for $a = 5, \dots, 15$, the full-block hits at $q = 3^{10}, 3^{15}$, both literal missed guarded blocks at $a = 10, 11$, and all $q = 243$ literal/BA-268 counts. Both `OB-12` and $D^-(\ln 2; 4) < 1$ remain strictly **Open** in the prose and in the untouched benchmark files.

---

## Classified Findings

### Critical
None.

### Major
None.

### Minor
None.

### Nit

1. **N1 · Same-row check in `main()` checks nonemptiness of `raw` and `true` separately rather than intersection ([phase59_w2_ex_log_b1b2_astra.py](../../scripts/phase59_w2_ex_log_b1b2_astra.py#L460-L467)).**  
   Lines 460–467 trigger the alternate-block search on `if not true:` and assert `check(raw and true, ...)`, which would neither search alternates if a preferred block ever landed in the genuine-only strip $[1-D-\eta, 1-D)$ (`raw == []`, `true != []`) nor programmatically enforce `set(raw) & set(true)` (same-row agreement) if the two lists were nonempty and disjoint. On all 11 audited packets $a = 5, \dots, 15$, the printed stdout lists confirm `raw == true` identically (and independent recomputation verifies same-row agreement for every claimed shift in line 171), so all reported certificates are exact. Hardening to `if not (set(raw) & set(true)):` and `check(set(raw) & set(true), ...)` would enforce the same-row claim programmatically.
2. **N2 · Uniform $3^{h-3} 00$ check in `clock_checks()` does not explicitly assert window containment ([phase59_w2_ex_log_b1b2_astra.py](../../scripts/phase59_w2_ex_log_b1b2_astra.py#L104-L110)).**  
   Lines 109–110 verify (2) and `clock(q, j, s + 2) == [3] * s + [0, 0]` for all $7 \le a \le 96$, without checking `4 * (q + 1 + 2 * (j + s + 1)) <= 5 * q` inside that branch (though `preferred(q)` checks existence of a guarded in-window block). Our independent check confirms `j + s + 1 <= L - 1` holds for every $7 \le a \le 96$, matching the paper proof.
3. **N3 · "Exactly two rows later" phrasing for the $m = 0$ strip ([w2-ex-log-b1b2-astra.md](w2-ex-log-b1b2-astra.md#L25-L29)).**  
   Line 25 writes *"If the guard must be **exactly two rows later**, as in B2, then $16\theta \in [m, m + 1/4)$ for some $0 \le m \le 3$."* The condition $16\theta \in [m, m + 1/4)$ characterizes $b_{j+h+2} = 0$ (matching B2's $b_{t+h+2} = 0$); for $m = 0$, $4\theta \in [0, 1/16) \subset [0, 1/4)$ so $b_{j+h+1} = 0$ also holds (making the *first* forward zero occur one row later rather than two). The four strips and the containment of B2's strip inside $m = 3$ are exact.
4. **N4 · "Unique first-period entry" phrasing for $3^{h-3} 00$ ([w2-ex-log-b1b2-astra.md](w2-ex-log-b1b2-astra.md#L43)).**  
   Line 43 refers to *"The unique first-period entry"* for the chosen maximal residue $r \equiv 1 \bmod 3$ in (2). That entry $j \in [0, p-1]$ is indeed unique for the chosen $r$, though (2) has width $4q/(3K) \in (16/3, 64/3)$ and therefore admits between $2$ and $7$ distinct $3^{h-3} 00$ entries per period. Writing *"Its unique first-period entry"* would prevent misreading uniqueness as applying to the word $3^{h-3} 00$ itself.
5. **N5 · Closing Open paragraph could name `OB-12` and $D^-(\ln 2; 4) < 1$ explicitly ([w2-ex-log-b1b2-astra.md](w2-ex-log-b1b2-astra.md#L196)).**  
   Line 196 accurately states *"No argument here establishes any of these alternatives infinitely often. No classical-constant benchmark status changes."* Naming `OB-12` and $D^-(\ln 2; 4) < 1$ directly (as in B2, line 5) would make the invariant benchmark statuses immediately searchable.
6. **N6 · Embedded AST audit coverage of negative-exponent `ast.Pow` ([phase59_w2_ex_log_b1b2_astra.py](../../scripts/phase59_w2_ex_log_b1b2_astra.py#L16-L25)).**  
   `audit()` rejects `ast.Assert`, `ast.Div`, `float`/`complex` constants, and `id`/`attr`/`name` equal to `"float"` or `"complex"`, but does not statically inspect `ast.Pow` for negative exponents (which evaluate to `float` in Python). Manual and independent inspection confirms every `**` in the script uses nonnegative integer exponents and the sole negative-exponent `pow(fresh, -1, grid)` (L349) is 3-argument modular inversion returning `int`.

---

## Independent Mathematical Re-Derivation

### 1(a). Full Blocks $3^h 0$, Guarded Density, and Consecutive-Power Blocks $3^{h-3} 00$

- **Clock and window geometry.** For $q = 3^a \ge 9$, $Q = q/3$, $p = q/9$, $h = \lfloor \log_4 q \rfloor - 1$, $K = 4^h$, and $i_j = q + 1 + 2j$ ($0 \le j < q$):
  - For $1 \le b \le a$, $\varphi(3^b) = 2 \cdot 3^{b-1} \mid (q - 3^b)$, so $2^{q - 3^b} \equiv 1 \pmod{3^b}$ and $q 2^q s_q \equiv \sum_{b=1}^a q/3^b = (q-1)/2 \pmod q$, giving $2^{i_j} s_q \equiv -4^j / q \pmod 1$ and $3 \cdot 2^{i_j} s_q \equiv -4^j / Q \pmod 1$.
  - On $B_q$ ($i_j \le 3q - 1$), $0 < 12 \cdot 2^{i_j}(S - s_q) < 2/q + 1/q = 3/q = 1/Q$, while $\{-4 \cdot 4^j / Q\}$ has numerator $\equiv 2 \pmod 3$, hence upward clearance $\ge 1/Q$. Thus $b_j = d(3 \cdot 2^{i_j} S) = d(-4^j / Q)$ across all of $B_q$. By LTE, $v_3(4^k - 1) = 1 + v_3(k)$, so $4$ has order $p = q/9$ modulo $Q$ and $r = [4^j]_Q$ traverses every $r \equiv 1 \pmod 3$ in $[1, Q)$ once per period.
  - Window $W_q$ ($i_j \le 5q/4$) has $j_{\max} = \lfloor 5q/8 \rfloor - (q+1)/2$, hence length $L = \lfloor 5q/8 \rfloor - (q-1)/2$, equal to $(q-1)/8$ (even $a$) or $(q-3)/8$ (odd $a$).
- **Exact iff condition for $3^s 0$ and $3^h 0$.** Writing $x = 1 - r/Q \in (0, 1)$, the base-4 prefix of $x$ is $3^s 0$ iff $1 - 1/T \le x < 1 - 3/(4T)$ ($T = 4^s$), i.e., $3Q/(4T) < r \le Q/T$ (eq. (1)), with exact endpoint conventions. For $a \ge 3$ ($h \ge 1$, $Q \ge 9$), setting $s = h$ and $u = q/K \in (4, 16)$ yields $u/4 < r \le u/3$ with $r \equiv 1 \pmod 3$. Since $u/4 > 1$ rules out $r = 1$ and $u/3 < 16/3 < 7$ rules out $r \ge 7$, **only** $r = 4 < Q$ can qualify. The left inequality $u/4 < 4$ always holds, and the right inequality $4 \le u/3$ holds iff $q \ge 12 \cdot 4^h$, strictly $q > 12 \cdot 4^h$ since $q = 3^a$ is odd. Thus $3^h 0$ occurs iff $q > 12 \cdot 4^h$, uniquely at $j \equiv 1 \pmod p$.
- **Room for two copies plus guards.** For $a \ge 6$ ($q \ge 729$), induction gives $q/72 \ge 2h + 3$ (base $729/72 = 10.125 \ge 9$; step $q'/72 = 3q/72 \ge 6h + 9 \ge 2(h+1) + 3$). Since $L - 1 - p \ge q/72 - 11/8 > q/72 - 2$, this implies $1 + p + 2h \le L - 1$, fitting both $j = 1$ and $j = 1 + p$ with $h$ rows past their terminal zero inside $W_q$.
- **Gaps of 4 or 5.** With $\alpha = \log_4 3$ (irrational by unique factorization) and $\delta = 1 - \alpha$, $q > 12 \cdot 4^h \iff \{a\alpha\} > \alpha \iff \{a\delta\} < \delta$ for $a \ge 2$, whose indicator is $\lfloor a\delta \rfloor - \lfloor (a-1)\delta \rfloor$. Hence the qualifying exponents are $\lceil n/\delta \rceil$ for $n \ge 1$ (checked directly for $3 \le a \le 200$: $5, 10, 15, 20, 25, 29, \dots$). Since $3^4 = 81 > 64 = 4^3$ and $3^5 = 243 < 256 = 4^4$, we have $3/4 < \alpha < 4/5$, so $4 < 1/\delta < 5$; consecutive ceilings therefore differ by $4$ or $5$ only.
- **Guarded density $1 - \log_4 3$.** At the terminal zero row $j + h$ of a full placement, the phase is $\theta = \{-12/u\} = 1 - 12/u \in (0, 1/4)$, and the next $h$ labels are the first $h$ base-4 digits of $v = 4\theta = 4 - 12 \cdot 4^{-x}$ for $x = \{a\alpha\} \in (\alpha, 1)$. On $[\alpha, 1]$, $v'(x) = 12(\ln 4) 4^{-x} \ge 3\ln 4$, so $(v^{-1})'(v) \le 1/(3\ln 4)$. For fixed $k \ge 1$, the set $B_k \subset [0, 1)$ of phases whose first $k$ base-4 digits omit $0$ is a finite union of $3^k$ intervals of total length $(3/4)^k$, so $v^{-1}(B_k)$ is a finite union of intervals of measure $\le (3/4)^k / (3\ln 4)$. By Weyl equidistribution of $\{a\alpha\}$ (`External input`), the upper density of unguarded full placements is at most $(3/4)^k / (3\ln 4)$ for every $k$ (since $h \ge k$ eventually), hence $0$. Subtracting from the full-placement density $\delta = 1 - \log_4 3$ gives guarded density $1 - \log_4 3$.
- **Shorter block $3^{h-3} 00$ for every $a \ge 7$.** We have $s = h - 3 \ge 1 \iff h \ge 4 \iff 3^a \ge 4^5 = 1024 \iff a \ge 7$. The word $3^s 00$ begins at $j$ iff $15Q/(16T) < r \le Q/T$ ($T = 4^{h-3} = K/64$), an interval of width $Q/(16T) = 4q/(3K) > 16/3 > 3$ with right endpoint $Q/T > 256/3$. Taking the largest $r \equiv 1 \pmod 3$ with $r \le Q/T$ guarantees $r > Q/T - 3 > 15Q/(16T)$ and $1 \le r < Q$. Its unique first-period start $j \in [0, p-1]$ satisfies $j + s + 1 \le (p-1) + (h-3) + 1 = p + h - 3 < p + 2h + 1 \le L - 1$ for all $a \ge 7$, so the entire word $3^{h-3} 00$ fits inside $W_q$.

### 1(b). Log-Free Quantitative Transfer and Exact Constant `2002`

- **Incidence bound (7).** Fix $h \ge 1$ ($a \ge 3$) and $1 \le k \le h$. Every window row $j \in [0, L-1]$ has room for $h$ successors in $B_q$ ($L - 1 + h < q/8 + \log_4 q < q$). Partition the $M$ short hits on $W_q$ into true short hits ($\le H$), false short hits with $< k$ zeros in their next $h$ labels ($\le V_k$), and the remaining good false short hits $F_{\text{good}}$. For each $j \in F_{\text{good}}$, crossing the quarter boundary via $0 < 4\tau_{i_j} < 4/(i_j+1) \le 4/(q+2)$ forces $4^t \{4 \cdot 2^{i_j} R\} < 4^{h+1} \tau_{i_j} \le q/(q+2) < 1$ for $1 \le t \le h$, so all next $h$ genuine digits are $0$; hence at least $k$ of the next $h$ rows are genuine hits. Each genuine hit in $B_q$ lies in the $h$-step lookahead of at most $h$ indices $j \in F_{\text{good}}$, so $k |F_{\text{good}}| \le h H$, giving
  $$M \le H + \frac{h}{k} H + V_k = \left(1 + \frac{h}{k}\right) H + V_k.$$
- **Grid bound and prefactor $\le 4$.** Each of the $\sum_{r=0}^{k-1} \binom{h}{r} 3^{h-r}$ words in $\{0,1,2,3\}^h$ with $< k$ zeros occupies a half-open cylinder of length $4^{-h}$. One period of the clock grid has $p$ equally spaced points of spacing $1/p$, placing at most $\lfloor p/4^h \rfloor + 1$ points in any half-open interval of length $4^{-h}$. Because $L < q/8 < 2q/9 = 2p$, each period point is visited at most twice on $W_q$, giving $V_k \le 2(\lfloor p/4^h \rfloor + 1) \sum_{r=0}^{k-1} \binom{h}{r} 3^{h-r}$. Since $q < 4^{h+2} = 16 \cdot 4^h$, we have $p/4^h = q/(9 \cdot 4^h) < 16/9 < 2$, so $\lfloor p/4^h \rfloor \le 1$ and the prefactor is **at most $2(1 + 1) = 4$** unconditionally.
- **Boundary-exact tilt and constant `2002`.** Set $k = \lceil h/1000 \rceil$ and $z = 1/256$. For every $h \ge 1$:
  - $1 \le k \le h$ (trivially for $h=1$, and $1 + h/1000 \le h$ for $h \ge 2$).
  - $k \ge h/1000 \implies 1 + h/k \le 1001$ (attained whenever $1000 \mid h$).
  - **Boundary check on $r < k$:** For any integer $r$ and real $x > 0$, $r < \lceil x \rceil \iff r < x$. Hence every summand $0 \le r \le k - 1$ satisfies $r < h/1000$ strictly, so $z^r > z^{h/1000}$ and
    $$\sum_{r=0}^{k-1} \binom{h}{r} 3^{h-r} \le z^{-h/1000} \sum_{r=0}^h \binom{h}{r} 3^{h-r} z^r = \left(256^{1/1000} (3 + 1/256)\right)^h = \rho^h.$$
  - Raising $\rho < 4^{4/5}$ to the $1000$-th power gives the exact integer inequality $256 \cdot 769^{1000} < 256^{1000} \cdot 4^{800}$, independently verified (`True`, $\log_4 \rho \approx 0.79741989 < 0.8$).
  - Therefore $H \ge (M - 4\rho^h) / 1001$, with $4\rho^h \le 4^{1 - \log_4\rho} q^{\log_4\rho} = o(q^{4/5})$. Under $M \ge c q^{4/5}$ ($c > 0$ fixed) on unbounded packets, once $4\rho^h \le (c/2) q^{4/5}$, we obtain
    $$H \ge \frac{c q^{4/5} - (c/2) q^{4/5}}{1001} = \frac{c}{2002} q^{4/5}.$$
  - The general $\gamma > \log_4 3$ transfer with $k = \lceil \varepsilon h \rceil$ ($0 < \varepsilon \le 1$) likewise satisfies $1 \le k \le h$ and $r < k \iff r < \varepsilon h$ for all $h \ge 1$.

### 1(c). BA-268 Translate Has Zero Short and Zero Genuine Hits on $W_q$

- **Grid size and CRT coprimality.** With $i_0 = q + 1$, $r = \lceil i_0/3 \rceil = q/3 + 1$, and $G$ the part of $\mathrm{lcm}(1, \dots, r)$ coprime to $210$:
  - For every prime $p$ and $0 \le k \le r$, $v_p\binom{r}{k} \le \lfloor \log_p r \rfloor = v_p(\mathrm{lcm}(1, \dots, r))$, so $\max_k \binom{r}{k} \mid \mathrm{lcm}(1, \dots, r)$, yielding $\mathrm{lcm}(1, \dots, r) \ge 2^r / (r+1)$. Removing the $\{2, 3, 5, 7\}$-part (each prime power $\le r$) gives $G \ge 2^r / ((r+1) r^4)$.
  - Every prime factor of $G$ is $\le r < i_0$ and coprime to $210$, so $G$ is coprime to $9$ and to all fresh primes $p > i_0$. CRT therefore yields $z_0$ congruent to $-\lfloor G 2^{i_0} X + 1/2 \rfloor$ (or a $\pm 1$ neighbour mod $G$ if that residue is $0$, ensuring $z_0 \not\equiv 0 \pmod G$ for all $r \ge 11$) and divisible by $9$ and all fresh primes. With $\Delta = z_0 / (2^{i_0} G)$, the distance of $2^i(X + \Delta)$ to an integer on $i \le w + 2h$ is at most $3 \cdot 2^{i - i_0} / (2G) \le 3 \cdot 2^{q/4 + 2h - 1 - q/3 - 1} (r+1) r^4 = O(q^6 2^{-q/12})$, exponentially small.
- **Zero genuine hits and endpoint agreement.** The omitted core tail $2^i(S - s_q)$ and endpoint widths $2^i(v_S + 2^{-t})$ are $O(2^{-7q/4 + 2h})$, also exponentially small. Since $\{-2^{i_j} s_q\} = [4^j]_q / q$ has denominator $q$ with numerator coprime to $q$ (and $q$ odd), its quarter clearance is $\ge 1/(4q)$. For large $q$, $2^i R^\Delta$ and both translated endpoints $2^i x_\pm^\Delta$ remain strictly inside the quarter of $-2^{i_j} s_q$, so all three have digit $d(-2^{i_j} s_q)$ and (5) fails on $W_q$. Setting $v = \lfloor 12 \{2^{i_j} s_q\} \rfloor \in \{0, \dots, 11\}$ yields $(b_j, d(-2^{i_j} s_q)) = ([v]_4, 3 - \lfloor v/3 \rfloor)$, which takes all $12$ off-diagonal pairs and never lies on the diagonal.
- **Zero short hits throughout $W_q$ (resolving B1's $M \le 1$).** The distance from $\phi_j = [4^j]_q / q$ **down** to its lower quarter boundary is $\{4\phi_j\}/4 = [4^{j+1}]_q / (4q)$. Since $[4^{j+1}]_q \equiv 1 \pmod 3$, it equals $1$ iff $4^{j+1} \equiv 1 \pmod q$. By LTE, $4$ has order $q/3$ modulo $q$, so $[4^{j+1}]_q = 1 \iff j \equiv q/3 - 1 \pmod{q/3}$. Every index $j$ through $W_q$ and its $h$-row guard satisfies $j \le L - 1 + h < q/8 + \log_4 q < q/3 - 1$ (checked for all $q = 3^a \ge 9$), so $[4^{j+1}]_q \ge 4$ and the lower quarter clearance is $\ge 4/(4q) = 1/q$. Meanwhile $Y_i^\Delta = 2^i R^\Delta - \tau_i$ shifts downward by $\tau_i - \delta_i$: since $\tau_i < 1/(i+1) \le 1/(q+2)$ and the exponentially small phase error satisfies $|\delta_i| < 1/q - 1/(q+2) = 2/(q(q+2))$ (and $\delta_i - \tau_i < 0$ because $\tau_i > 1/(2(i+1)) > 1/(4q) > |\delta_i|$), $Y_i^\Delta$ stays strictly inside the same quarter as $\phi_j$. Hence $d(Y_i^\Delta) = d(-2^{i_j} s_q) \ne b_j$ at every row of $W_q$ and its guard: $M = 0$, $2\Re S_1 + S_2 = -L$, every carry bit $c_\pm(i) = 0$ in (6), and every placed block in the controlled span lies in (3).
- **Seed preservation vs fixed anchor.** Because $G \mid m_i$ ($\gcd(G, 6) = 1$, prime powers $\le r < i$), $E_i 2^i \Delta = L_i (m_i / G) 2^{i - i_0} z_0$ is a nonzero multiple of $L_i$ (with $(m_i/G) 2^{i-i_0} z_0 \not\equiv 0 \pmod{m_i}$), preserving $w_0 = [E_i Y_i]_{L_i}$ while changing $E_i Y_i$ and $[k]_{m_i}$.

---

## Replay Verification, AST Audit, and Independent Finite Checks

### Isolated Execution Replay & SHA-256 Receipts

Executed locally on Windows x86-64 (CPython 3.13.13, no WSL) from `C:\Users\chaos\MathematicsResearch`:

| Check / Artifact | Command / File | Exit | Time | Bytes | SHA-256 | Matches Note Receipt |
|---|---|---:|---:|---:|---|---|
| Script (before & after) | `scripts/phase59_w2_ex_log_b1b2_astra.py` | — | — | `20,753` | `56aade7ceb0d55a9a8ec53da9d051c8352d283cd72dcf2b8d92fcaa56972410f` | Exact (L191); source unchanged |
| Normal run stdout | `python -I -B scripts/phase59_w2_ex_log_b1b2_astra.py` | `0` | `89.96s` | `1,558` | `e5c43e59fbb91311314cfbb42c861bf068f0ad5813e9d0904f3aeb4e8a5173ab` | Exact (L192) |
| Optimized run stdout | `python -I -B -O scripts/phase59_w2_ex_log_b1b2_astra.py` | `0` | `87.59s` | `1,558` | `e5c43e59fbb91311314cfbb42c861bf068f0ad5813e9d0904f3aeb4e8a5173ab` | Exact (L192); byte-identical to normal |
| Both runs stderr | (normal and `-O`) | `0` | — | `0` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Exact (L193) |
| B1 input note | `notes/phase59/w1-b1-log-short-hits-sol.md` | — | — | — | `9fffe012294379f18327225d339a816ce667991cf2056b35af3466a2b0baf256` | Exact (L194) |
| B2 input note | `notes/phase59/w1-b2-log-placed-hit-astra.md` | — | — | — | `c0a6a73cfb387d2ad826f96547bd942d96297285bcd2231036ab435b7aa32e15` | Exact (L194) |

### Independent AST Audit

An independent `ast.walk(ast.parse(...))` over `scripts/phase59_w2_ex_log_b1b2_astra.py` rejected `ast.Assert`, `ast.Div`, `float`/`complex` `ast.Constant` values, identifiers/attributes/names in `{"float", "complex", "truediv", "__truediv__", "eval", "exec", "compile"}`, and imports from `decimal`, `numpy`, `scipy`, `mpmath`, `cmath`, `operator`. Result: **`0` violations** (`hits = []`). Separate inspection of all `**` and `pow` nodes confirmed exclusively nonnegative integer exponents except 3-argument modular inversion `pow(fresh, -1, grid)`.

### Independent Verification of All 11 Consecutive Packets ($3^5 \dots 3^{15}$) & Controls

Using an independent exact rational script ($2^{100}$ scaling, direct noncore summation without the core-subtraction shortcut, direct modular evaluation of $2^i s_q$, and direct $2\operatorname{atanh}(1/3)$ cross-checks at $a = 5, 6, 7$ and throughout $q = 243$):

- **All 11 consecutive packets ($a = 5, \dots, 15$):** Every claimed same-row witness in line 171 (`294`, `740`, `2450`, `6960`, `20224`, `64596`, `196416`, `612638`, `1609298`, `5303794`, `14348910`) is independently confirmed to satisfy $d(Y_i) = d(2^i R) = b_j$ inside its guarded window block (digits `0, 3, 0, 3, 0, 3, 3, 3, 3, 3, 3` respectively; `atanh` cross-checked at $a = 5, 6, 7$).
- **Full blocks at $q = 59{,}049$ and $q = 14{,}348{,}907$:** Independently confirmed all five $a = 10$ hits (`59056`, `59060`, `59062`, `72174`, `72184`, all digit `3`, unguarded `guard=0`) and all three $a = 15$ hits (`14348910`, `14348920` digit `3`; `17537576` terminal digit `0`; `guard=5`).
- **Literal missed guarded blocks:** Independently confirmed both short and genuine misses at every row of $a = 10$ (`entry=68116`, `s=5`, 6 rows) and $a = 11$ (`entry=184284`, `s=6`, 7 rows).
- **$q = 243$ shared literal / BA-268 control:** Independently reproduced via 700-term $2\operatorname{atanh}(1/3)$ enclosure: literal `M=6, H=56, S=(-1, 3, -4), raw47/rest47=11/10` and BA-268 (94-bit `G`, CRT lift divisible by $9 \prod_{244<p<729} p$) `M=0, H=52, S=(-13, 7, -4), raw47/rest47=2/0`.
- **Large-packet symbolic BA-268 bounds ($q = 3^{10}, 3^{15}$):** Re-derived every exponent bound in `large_control(q)` (lines 234–238): scaled total error $< 2^{-b-2}$ and core/endpoint error $< 2^{-b-2}$ sum to $< \frac{1}{2} \cdot 2^{-b} < 2^{-b}$, certifying $W = 7{,}381$ and $W = 1{,}793{,}613$ window rows with zero short hits, zero genuine hits, and zero window disagreements.

### Benchmark & Evidence Status Confirmation

- `git diff --stat` and `git status -s docs/` confirm zero modifications to any benchmark or registry file.
- [`OB-12`](../../docs/benchmarks/occurrence-benchmarks.toml#L244-L263) (`known_infinite_occurrence = "Open"`, `evidence = "Open"`) and [`BC-09`](../../docs/benchmarks/classical-constants.toml#L223-L245) ($\ln 2$, `discrepancy_status = "open"`, `evidence = "open"`) remain strictly **Open**; $D^-(\ln 2; 4) < 1$ remains **Open**, and the audited note properly separates `Paper proof`, `Conditional`, `External input`, `Finite certificate`, and `Open` scopes throughout.
