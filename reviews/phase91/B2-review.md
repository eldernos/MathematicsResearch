# Phase 91 Package B2 · Independent Adversarial Mathematical and Code Review

*Independent adversarial referee report on Phase 91 Package B2 (`notes/phase91/Collatz/Edits/`). **Cross-model review is not independent human peer review.** Finite computations establish only the finite facts they check; asymptotic normality, product-frequency, and $N + o(N)$ recovery conclusions rest on the mathematical proof together with the explicitly isolated B1 state-uniform probability lemma for independent binary letters. Nothing here alters any benchmark status.*

| Item | Value |
| --- | --- |
| Executive verdict | **ACCEPT WITH MINOR NOTES** |
| Findings tally | **0 Blockers · 0 Majors · 3 Minors** |
| Reviewed commit | `80920d820275416869180ba952e719bea7c1884f` (tree `88f989fe0dbe11cd8a36d1700b72268777cf1abf`) |
| Parent commit | `9ef42be62143a77929881658b37caf911b374bc2` |
| Phase 91 dispatch ancestor | `fc901ae5f1647d6aa633f4f55260f3a5a332d71b` (tree `16f9ffd045fb4cf3efe49bd1d91f6b00ae8a9f2c`) |
| Reviewed files (Git LF blobs) | [`notes/phase91/Collatz/Edits/README.md`](../../notes/phase91/Collatz/Edits/README.md) (`25,699` bytes, SHA-256 `557c4762036803491dbec3537e946fab7f0ee8148675f4dc7517cb9321fecc90`)<br>[`notes/phase91/Collatz/Edits/lossless_codec.py`](../../notes/phase91/Collatz/Edits/lossless_codec.py) (`8,447` bytes, SHA-256 `07d30bcaae6b6e0cd239364418681fc264d2ea503ad975372db579ad28727615`)<br>[`notes/phase91/Collatz/Edits/verify.py`](../../notes/phase91/Collatz/Edits/verify.py) (`10,727` bytes, SHA-256 `51aecd1911804200cd561350208a7ebe0d93661911d4bcbc32063730a34e7b4e`)<br>[`notes/phase91/Collatz/Edits/expected.txt`](../../notes/phase91/Collatz/Edits/expected.txt) (`1,671` bytes, SHA-256 `6266d7938b09c1abecbee2e706ebdb0d23d1d40128bb212b7af068859dcafb19`) |
| Baseline references audited | [`AGENTS.md`](../../AGENTS.md) · [`docs/phase91-dispatch.md` (§B2–B3)](../../docs/phase91-dispatch.md) · [`notes/phase89/Sparse/README.md`](../../notes/phase89/Sparse/README.md) · [`notes/phase89/Sparse/Backgrounds.md`](../../notes/phase89/Sparse/Backgrounds.md) · [`notes/phase89/Sparse/background.py`](../../notes/phase89/Sparse/background.py) |
| Write scope | `reviews/phase91/B2-review.md` only |

---

## 0. Executive Summary and Sub-Claim Verdicts

Package B2 resolves the principal lossless-encoding target of Phase 91 (§B3): given **any** binary source stream $A \in \{0,1\}^{\mathbb N}$ (without assuming $A$ possesses limiting word frequencies) and public integer parameters $(P, c, m)$ with $P \ge 0$ and $m$ odd, it constructs a zero-density edited binary stream $B$ agreeing with $A$ on $[0, P)$ whose single continuing shortcut-Collatz parity stream $E_i = T^i(c + m X_n) \bmod 2$ ($X_n = \sum_{t<n} 2^t B_t$, $n > i$) is normal in base $2$, satisfies asymptotic empirical independence $f_N(D, E; u, v) - 2^{-\ell} f_N(D; u) \to 0$ simultaneously for $D = A$ and $D = B$ at **every** prefix cutoff $N$, and allows deterministic **exact recovery of the unedited source $A$ from $E$ and $(P, c, m)$ alone**—both via sparse public reservations (Tier 1, exact consumption $P + g(N) + 1$ for $N > P$, covering $g(j) = j^2$ and $g(j) = \lceil j \log_2(j+2) \rceil$) and via near-synchronous forced parity headers (Tier 2, consumption $N + o(N)$ uniformly in $A$ and $(c, m)$ for fixed $P$, with logarithmic encoder lookahead and $O(n^3 + n^2 \log^6 n + n a)$ bit complexity).

Every finite recurrence, enumerative coding invariant, non-circular asymptotic inequality, intermediate-cutoff edge case, effective slack constant, bit-complexity bound, and line of Python code was audited adversarially. **No mathematical gap, circularity, hidden encoder state, or codec bug was found.** Three minor non-blocking items (missing `.gitattributes` LF pin for Windows checkouts, custom zero/non-increasing schedule checks on direct helper calls, and Wave 2 cross-linking to the integrated B1 proof note) are recorded in [§8](#8-classified-findings).

| Sub-claim | Verdict | Evidence class | Summary of audit result |
| --- | --- | --- | --- |
| Collision | **ACCEPT** | Paper proof + Finite certificate | Exact 9-bit C2 collision (`000000000` and `000000001` $\to$ $B = E = 000000001$, next state $(2,3)$ at $(P,c,m)=(0,0,1)$) and reverse-direction non-invertibility verified step by step; affine bijection $B_{<n} \leftrightarrow E_{<n}$ remains intact while information is lost inside $A \mapsto B$ prior to parity extraction. |
| Sparse Reservations | **ACCEPT** | Paper proof (relative to B1 lemma) + Finite certificate | Exact decoding deadline $N$ ($N \le P$) and $P + g(N) + 1$ ($N > P$) verified; `jlog(j) = ((j+2)**j - 1).bit_length()` equals $\lceil j\log_2(j+2)\rceil$ including at powers of two and increases by $\ge 2$ per step; short-gap fragment bound $U = P + 2^D + D + (D+1)(R(N)+1) + L(N)$ holds at all cutoffs without requiring gaps to exceed $\log t$. |
| Forced-Header Decoding | **ACCEPT** | Paper proof + Finite certificate | Exact finite induction verified using only $E$ and public $(P, c, m)$; covers $h = 0$, $h = M$, leading zeros, negative $c$, negative/non-unit odd $m$, protected prefixes $P > 0$, mid-data and mid-header cutoffs, and immediate rejection of $h > M$ or $\text{rank} \ge \binom{M}{h}$ upon field completion. |
| Non-Circular Asymptotic Proof | **ACCEPT** | Paper proof (relative to B1 lemma) | Completely non-circular: unconditional bounds $0 \le r \le s-1$, $\sqrt{s} \le M \le s$, $s' \le 5s$ establish $h/M \le 1/j$ for $s \ge 2^{F(j)}$ (since the copied tail fragment contributes $0$ mismatches) **before** estimating $r$; telescoping $r_k = \sum_{j<k} \Delta_j$ against $\sum_{j<k} M_j \le s_k$ forces $r = o(s)$, whence $M/s \to 0$, $r/M \le \sqrt{r/s} \to 0$, $r'/M \to 0$, and $o(N)$ header/boundary cost at **every** cutoff $N$. |
| Effective Moduli & Complexity | **ACCEPT** | Paper proof (relative to B1 lemma) | `C2.4` slack repetition ($q = 4j$, $b \ge 16j^2$, $F(j) = 4jb$) satisfies $\frac{d}{4j} + \frac{d(j-1)}{b} + b \le \frac{9d}{16j} < \frac{3d}{4j}$ over denominator $d - a + 1 > \frac{3d}{4}$; every quantitative constant in the computable uniform modulus ($k \ge \max(4,\ell)$) verified; bit work $O(n^3 + n^2 \log^6 n + na)$ and space $O(n + a + \log^3 n)$ accurately account for linear bit growth of $(C_i, M_i)$ and $2^d$-masked trial cuts. |
| Lower Control | **ACCEPT** | Paper proof | Universal $N$-from-$N$ recovery on all infinite inputs forces disjoint nonempty output-prefix sets $S_u \subseteq \{0,1\}^N$ ($u \in \{0,1\}^N$), hence prefix bijections $\pi_N$ commuting with truncation **without assuming encoder causality**, yielding an infinite preimage for $0^\infty$. |
| Code & Replay | **ACCEPT WITH MINOR NOTES** | Finite certificate | Zero `assert` statements, zero floats, zero non-stdlib imports; `python -I -B verify.py` and `python -I -B -O verify.py` both exit `0` with empty `stderr` and emit `1,671` LF bytes matching Git blob `expected.txt` (`6266d793...`); 2,325 adversarial corruption tests and synthetic $h = M$ batches passed. Minor Windows `.gitattributes` LF note in §8. |

---

## 1. Affine Cut Identity, Trial Precision Modulo $2^d$, and the 9-Bit C2 Collision

### 1.1 Exact cut induction across arbitrary signed parameters
For integers $c$ and odd $m$, $(C_0, M_0) = (c, m)$, $X_i = \sum_{t<i} 2^t B_t$, and $J_i = \sum_{t<i} E_t$, substituting $z = b + 2w$ ($b = B_i \in \{0,1\}$, $w \in \mathbb Z$) into $C_i + M_i z$ gives $(C_i + M_i b) + 2 M_i w$. Because $2 M_i w$ is even, its parity $e = (C_i + M_i b) \bmod 2$ is independent of the future tail $w$ (establishing consistency across all $n > i$), and applying $T$ yields $C_{i+1} + M_{i+1} w$ with

$$
2 C_{i+1} = 3^e(C_i + M_i b) + e, \qquad M_{i+1} = 3^e M_i = m 3^{J_{i+1}}.
$$

Because $m$ is odd (positive or negative), $M_i \equiv 1 \pmod 2$ at every step, so $(C_i + M_i b) \bmod 2 = (C_i \bmod 2) \oplus b$. Thus $b = e \oplus (C_i \bmod 2)$ is the unique input bit producing parity $e$, establishing the prefix bijection $B_{<n} \leftrightarrow E_{<n}$ and exact preservation of protected parities when $B_{<P} = A_{<P}$. In `lossless_codec.py`, Python's arbitrary-precision two's-complement `y & 1`, `(c & 1)`, and exact even floor division `y // 2` (after $3y + 1$ when $y$ is odd) are exact for all negative and positive integers $c, m, C_i, M_i$.

Furthermore, if $(C_0, M_0) \equiv (C'_0, M'_0) \pmod{2^d}$ ($d \ge 1$), then $e_0 = e'_0$, $3^{e_0}(C_0 + M_0 b) + e_0 \equiv 3^{e_0}(C'_0 + M'_0 b) + e_0 \pmod{2^d}$ with both sides even, so dividing by $2$ preserves congruence modulo $2^{d-1}$ while $M_1 \equiv M'_1 \pmod{2^d}$ (and a fortiori modulo $2^{d-1}$). By induction, both forward (`emit`) and reverse (`force`) trial evaluations of length $d$ depend only on $(C_t \bmod 2^d, M_t \bmod 2^d)$, matching `c, m = cut.c & mask, cut.m & mask` in `choose()`.

### 1.2 Verification of `passes`, `_ball`, and the 9-bit C2 collision
- **Unobserved-word completeness in `passes`:** At block length $d$, level $2 \le j \le d$, and width $1 \le a \le j$ ($n = d - a + 1 \ge 1$, $q = 2^a$), `passes` reduces all $q$ marginal inequalities and $q^2$ joint inequalities to $O(n)$ observed counters:
  1. Missing right word $v$ (`right[v] = 0`, occurring iff `len(right) < q`): $j |0 - n| \le q n \iff j \le q$, failing iff `len(right) < q and level > q`.
  2. Missing pair $(u, v)$ (`pairs[u, v] = 0`): automatically $0 \le q n$ when `left[u] == 0`; for observed $u$ (`left[u] = k > 0`), an unobserved partner $v$ exists iff `degree[u] < q`, failing iff `degree[u] < q and level * k > q * n`.
- **Chronological tuple pruning in `_ball`:** Trying `b = 0` before `b = 1` and decrementing `radius` by `source[start] ^ b` (terminating immediately with `source[start:]` when `radius == 0`) enumerates $\{W \in \{0,1\}^d : d_H(x, W) \le \lfloor d/j \rfloor\}$ in exact lexicographical order with index $0$ most significant.
- **Exact 9-bit collision at $(P, c, m) = (0, 0, 1)$:** Block sizes at $t = 0, 1, 2, 4, 6$ are $1, 1, 2, 2, 3$. On both `000000000` and `000000001`:
  - $t = 0, 1$ ($d = 1$): no level $j \ge 2$ exists; both copy `0`, `0`, keeping state $(0, 1)$.
  - $t = 2, 4$ ($d = 2$): only $j = 2$ is tested; at width $a = 2$ ($n = 1$ window), the unique parity window has frequency $1$ and deviation $|1 - 1/4| = 3/4 > 1/2$, so every 2-bit block falls back to level $0$ and copies `00`, `00`, keeping state $(0, 1)$.
  - $t = 6$ ($d = 3$, tails `000` and `001`): $j = 3$ fails at width $a = 3$ ($|1 - 1/8| = 7/8 > 1/3$). At $j = 2$ (radius $\lfloor 3/2 \rfloor = 1$), both radius-1 balls begin `000, 001, ...`. Candidate `000` gives parity `000`, failing width $a = 2$ ($|1 - 1/4| = 3/4 > 1/2$). Candidate `001` lies within Hamming distance $1$ of both `000` and `001`, emits parity `001`, advances state $(0,1) \to (0,1) \to (0,1) \to (2,3)$, and passes width $1$ (worst marginal error $|2/3 - 1/2| = 1/6 \le 1/2$, worst joint error $|2/3 - 1/3| = 1/3 \le 1/2$) and width $2$ (windows `00` and `01` once each on both rows; worst marginal error $1/4 \le 1/2$, worst joint error $|1/2 - 1/8| = 3/8 \le 1/2$).
  - Hence both inputs produce $B = E = 000000001$ and identical state $(2,3)$ at $t = 9$, colliding permanently on every common continuation. Reverse editing (`reverse=True`) analogously edits supplied parities via a non-injective map before inverting to ordinary bits.

---

## 2. Tier 1 · Sparse Public Reservations

For any strictly increasing integer schedule $g(j) \ge 1$ ($j \ge 1$) with $g(j)/j \to \infty$ and reservation sites $r_j = P + g(j)$:

1. **Causal availability and zero hidden state:** Because $g(1) \ge 1$ and $g(j+1) \ge g(j) + 1$, $g(j) \ge j$ for all $j \ge 1$. At emitted index $r_j = P + g(j) \ge j$, the encoder has already read $P + g(j) + 1 > j - 1$ source bits, so $A_{j-1}$ is causal (lookahead is zero at reservations; only gap C2 blocks read ahead by $\le L(t)$ bits). At $r_j$ the encoder forces $E_{r_j} = A_{j-1}$ directly via `cut.force(saved[j - 1])`.
2. **Exact decoding deadline and lazy prefix evaluation:** `decode_reservations` inverts $E_0, \dots, E_{P-1}$ via `Cut(c, m).force` to yield $A_0, \dots, A_{P-1}$ immediately (consuming $N$ bits for $N \le P$ without calling `schedule(P + 1)`, thanks to lazy `stop = None` initialization inside `enumerate(row, p)`), and thereafter reads $E_{P + g(j)} = A_{j-1}$ directly for $j = P + 1, \dots, N$ without even needing to advance `Cut` past $P - 1$. Because indexing is zero-based, the $N$-th bit $A_{N-1}$ ($N > P$) sits at index $P + g(N)$, giving exact consumption $P + g(N) + 1$.
3. **Exact integer logarithmic schedule:** For $j \ge 1$, $M_j = (j+2)^j \ge 3$ is an integer, so $2^{b-1} < (j+2)^j \le 2^b \iff 2^{b-1} \le (j+2)^j - 1 < 2^b \iff b = \text{\texttt{((j + 2)**j - 1).bit\_length()}} = \lceil j \log_2(j+2) \rceil$, exact even when $j + 2$ is a power of two (e.g., $j = 2 \implies (4^2 - 1).\text{bit\_length}() = 4 = 2 \log_2 4$). Moreover, $(j+1)\log_2(j+3) - j\log_2(j+2) > \log_2(j+3) \ge 2$, so `jlog(j)` increases by at least $2$ at every step.
4. **Short-gap fragment bound and all-cutoff convergence:** Fixing $j \ge \max(2, \ell)$ and $D = F(j)$, every C2 block starting at $t \ge \max(P, 2^D)$ has $L(t) = \lfloor \log_2(t+2) \rfloor \ge D$; hence any completed block shorter than $D$ beyond $2^D$ must be the single shortened block $d = r_m - t < D$ immediately preceding a reservation $r_m$. At any cutoff $N$:
   - $[0, P)$ contributes $\le P$ sites; $[P, 2^D)$ plus at most one block starting at $t < 2^D$ (which has $L(t) \le D$ and thus extends at most $D - 1 < D$ sites past $2^D$) contributes $\le 2^D + D$ sites (combined $\le P + 2^D + D$).
   - Each of the $R(N)$ reservations $r_m < N$ plus its preceding $< D$-bit terminal fragment contributes $\le D < D + 1$ sites; the first reservation $r_{m^*} \ge N$ can also truncate the last block starting before $N$ to length $r_{m^*} - t < D$, accounted for by the $+1$ in $(D+1)(R(N)+1)$.
   - An incomplete block crossing $N$ contributes $\le L(N)$ sites.
   Hence at most $U = P + 2^D + D + (D+1)(R(N)+1) + L(N) = o(N)$ sites lie outside completed level-$\ge j$ blocks of length $\ge D$, without needing every inter-reservation gap to exceed $\log t$. The edit bound $U + N/j$, seam count $(\ell - 1)N/D$, left-indicator replacement cost $\ell(U + N/j)$, and effective sparsity thresholds ($I(K) = K$ for $j^2$ and $I(K) = 2^K$ for $\lceil j\log_2(j+2)\rceil$, yielding $R(N) \le I(K) + N/K$) are all exact.

---

## 3. Tier 2 · Forced-Header Finite Induction and Edge Cases

1. **Exact clock synchronization and state invariant:** Startup copies $s_0 = \max(1, P)$ bits with initial backlog $r_0 = 0$. At batch start $s$ with backlog $r$:
   - $M = \lceil \sqrt{s(r+1)} \rceil$ is computed in integer arithmetic as `1 + isqrt(s * (r + 1) - 1)` (valid for all integers $X = s(r+1) \ge 1$ since $(m-1)^2 < X \le m^2 \iff (m-1)^2 \le X - 1 < m^2 \iff \lfloor \sqrt{X-1} \rfloor = m - 1$).
   - On $[s, s+M)$, full C2 blocks of length $L(t)$ run while $t + L(t) \le s + M$, and the remaining tail of length $< L(t)$ is copied ($B_i = A_i$).
   - Let $h = \sum_{i=s}^{s+M-1} (A_i \oplus B_i) \in \{0, \dots, M\}$. With $w = \lceil \log_2(M+1) \rceil = \text{\texttt{M.bit\_length()}}$ (exact for all $M \ge 1$) and $d = \lceil \log_2 \binom{M}{h} \rceil = \text{\texttt{(comb(M, h) - 1).bit\_length()}}$, the header forces $w + d + r = r'$ parity bits: MSB-first zero-padded $h$, MSB-first zero-padded enumerative rank, and the $r$ deferred originals $A_{[s-r, s)}$.
   - Simultaneously, **all** $r'$ true source bits $A_{[s+M, s+M+r')} = A_{[s'-r', s')}$ arriving during header emission are saved into `deferred` (even when $A_i = B_i$), keeping source and output clocks 1:1 with $r' = r + w + d$ and $s' = s + M + r'$.
2. **Enumerative subset coding and extreme weights ($h = 0$, $h = M$, leading zeros, invalid codes):**
   - For $k$ remaining positions and $a$ remaining ones ($0 \le a \le k$, $C = \binom{k}{a}$), the zero-first split has $Z = C(k-a)/k = \binom{k-1}{a}$ zero-leading completions (exact integer division for all $k \ge 1$, yielding $Z = 0$ when $a = k$ and $Z = C = 1$ when $a = 0$) and $C - Z = \binom{k-1}{a-1}$ one-leading completions. Contiguous interval partitioning $[0, Z) \sqcup [Z, C)$ makes `rank_mask` and `unrank` exact mutual inverses in lexicographical tuple order.
   - At $h = 0$ and $h = M$, $\binom{M}{h} = 1 \implies d = (1 - 1).\text{bit\_length}() = 0$, producing an empty rank field (`b""`); `number(b"") == 0` unranks deterministically to $0^M$ ($h = 0$) or $1^M$ ($h = M$). Leading zeros in both $h$ and `rank` are preserved by fixed field widths $(w, d)$ determined prior to reading each field.
   - If $h > M$ (possible whenever $M + 1 < 2^w$, e.g., $M = 2, h = 3$), `decode_headers` raises `ValueError("invalid weight")` immediately after reading the $w$ weight bits; if $\text{rank} \ge \binom{M}{h}$ (possible whenever $\binom{M}{h} < 2^d$), `unrank` raises `ValueError("invalid rank")` immediately after reading the $d$ rank bits.
3. **Public-only decoding and mid-batch / mid-header cutoffs:**
   - `decode_headers(parity, p, c, m)` takes **only** $E$ and $(P, c, m)$, running `Cut(c, m).force(e)` on every consumed parity bit (both data and header) to track the exact state $(C_i, M_i)$ and recover $B_{[s, s+M)}$ without executing any C2 search.
   - If a finite parity prefix ends anywhere inside $[s, s')$ (mid-data, mid-weight, mid-rank, or mid-previous), `decode_headers` stops cleanly and returns the last committed prefix $A_{<s-r}$ (or $A_{<\min(k, s_0)}$ during startup $k \le s_0$).
   - Exact finite deadlines: for $s < N \le s + M$, $s'$ parity bits recover $A_{<s+M}$ (covering $A_{<N}$); for $s + M < N \le s'$ (positions overwritten by batch $s$'s header), $s''$ parity bits recover $A_{<s'+M'}$ (covering $A_{<s'}$ and hence $A_{<N}$).

---

## 4. Non-Circular Asymptotic Proof of $N + o(N)$ Recovery

We audit every link of the induction in `README.md` ("Why the headers are sparse" and "A computable uniform bound at every cutoff") to verify that no step assumes header sparsity in order to prove header sparsity:

1. **Unconditional finite envelope (prior to any C2 density estimate):**
   At batch $0$, $s_0 = \max(1, P) \ge 1$ and $r_0 = 0 \le s_0 - 1$. Assuming $s_m \ge 1$ and $0 \le r_m \le s_m - 1$:
   - $s_m \le s_m(r_m + 1) \le s_m^2$, and since $s_m \in \mathbb Z_{\ge 1}$, $\sqrt{s_m} \le \lceil \sqrt{s_m(r_m + 1)} \rceil = M_m \le s_m$.
   - For all $M_m \ge 1$, $M_m + 1 \le 2^{M_m} \implies w_m \le M_m$, and $\binom{M_m}{h_m} \le 2^{M_m} \implies d_m \le M_m$.
   - Therefore $r_{m+1} = r_m + w_m + d_m \le (s_m - 1) + 2 M_m \le 3 s_m - 1 < 3 s_m$, $s_{m+1} - r_{m+1} = s_m + M_m \ge 2 \implies 0 \le r_{m+1} \le s_{m+1} - 2 \le s_{m+1} - 1$, and $s_{m+1} = s_m + M_m + r_{m+1} \le 5 s_m - 1 < 5 s_m$.
   Thus $r$ can **never** reach $s$, $M$ is unconditionally sandwiched in $[\sqrt{s}, s]$, and successive batch starts grow by less than a factor of $5$.

2. **Uniform $h/M \to 0$ and $\Delta/M \to 0$ before knowing $r = o(s)$:**
   In any batch starting at $s \ge 2^{F(j)}$, every data block starts at $t \in [s, s + M) \subseteq [s, 2s)$, so its target full block length satisfies $L(t) = \lfloor \log_2(t+2) \rfloor \ge \lfloor \log_2(2^{F(j)} + 2) \rfloor = F(j)$. Every full block therefore attains C2 level $\ge j$ regardless of $(C_t, M_t)$ and incurs at most $\lfloor L(t)/j \rfloor \le L(t)/j$ mismatches. Crucially, the final incomplete fragment of length $< L(t_{\text{end}})$ is **copied** ($B_i = A_i$), contributing **$0$ mismatches** (even in any hypothetical regime where $M < L(s)$, though for $s \ge 2^{F(j)} \ge 2^{512}$ one already has $L(2s) \ll \sqrt{s} \le M$). Hence

   $$
   h \le \sum_{\text{full blocks } t_q} \frac{L(t_q)}{j} + 0 \le \frac{M}{j}
   \implies \frac{h}{M} \le \frac{1}{j}
   $$

   uniformly over all sources $A$, all initial states $(c, m)$, and all reachable backlogs $0 \le r \le s - 1$. By Bernoulli trials at $p = h/M \le 1/j \le 1/2$, $\log_2 \binom{M}{h} \le M H_2(p) \le M H_2(1/j)$, and since $M \ge \sqrt{s}$,

   $$
   \frac{\Delta}{M} = \frac{w + d}{M} \le H_2(1/j) + \frac{\log_2(\sqrt{s} + 1) + 2}{\sqrt{s}} \longrightarrow 0 \quad (s \to \infty)
   $$

   uniformly, with **zero dependence on $r$**.

3. **Telescoping increments to force $r = o(s)$, then $M = o(s)$ and $r' = o(M)$:**
   Because $r_{j+1} - r_j = \Delta_j$ with $r_0 = 0$, the backlog $r_k$ at batch start $s_k$ is the sum of earlier **increments** $r_k = \sum_{j=0}^{k-1} \Delta_j$ (whereas total earlier header sites equal $\sum_{j=0}^{k-1} r_{j+1}$). Meanwhile $s_{j+1} - s_j = M_j + r_{j+1} \ge M_j$ gives $\sum_{j=0}^{k-1} M_j \le s_k - s_0 < s_k$ unconditionally. Given $\eta > 0$, choose $S_\eta$ so $\Delta_j \le \eta M_j$ for all $s_j \ge S_\eta$. If $j_*$ is the last batch index $< k$ with $s_{j_*} < S_\eta$, then $\sum_{j=0}^{j_*} \Delta_j = r_{j_*+1} < s_{j_*+1} \le 5 s_{j_*} < 5 S_\eta$, while $\sum_{j=j_*+1}^{k-1} \Delta_j \le \eta \sum_{j=0}^{k-1} M_j < \eta s_k$. Thus $r_k < 5 S_\eta + \eta s_k$, proving **$r/s \to 0$ uniformly without circularity**.

   Because $M = \lceil \sqrt{s(r+1)} \rceil$ is the geometric mean scale between $s$ and $r + 1$, $r/s \to 0$ simultaneously forces **both** ratios $M/s$ and $r/M$ to vanish:

   $$
   \frac{M}{s} < \frac{\sqrt{s(r+1)} + 1}{s} = \sqrt{\frac{r+1}{s}} + \frac{1}{s} \longrightarrow 0, \qquad
   \frac{r}{M} \le \frac{r}{\sqrt{s(r+1)}} \le \sqrt{\frac{r}{s}} \longrightarrow 0,
   $$

   and hence $\frac{r'}{M} = \frac{r}{M} + \frac{\Delta}{M} \to 0$, $\frac{s'}{s} = 1 + \frac{M}{s}(1 + \frac{r'}{M}) \to 1$, and $\frac{s''}{s} = \frac{s''}{s'}\frac{s'}{s} \to 1$. For any $N > s_0$, picking the unique batch $s_m < N \le s_{m+1}$ gives $s_m \ge s_{m+1}/5 \ge N/5 \to \infty$ and recovery deadline $\le s_{m+2} = (1 + o(1)) s_m \le N + o(N)$.

4. **All intermediate cutoffs $N$ (mid-data and mid-header):**
   Every header intersecting $[0, N)$—including a **partial** header when $s_m + M_m < N < s_{m+1}$—has $s_j + M_j < N$, so its entire preceding data interval $[s_j, s_j + M_j)$ of length $M_j$ lies wholly inside $[0, N)$! Charging header $j$ (length $\le r_{j+1} = o(M_j)$) and batch $j$'s single copied end fragment (length $< L(2s_j) \le \frac{L(2s_j)}{\sqrt{s_j}} M_j = o(M_j)$) against its disjoint completed data interval $M_j \subseteq [0, N)$, and charging the at most one C2 block or end fragment interrupted by cutoff $N$ by $\le L(N) = o(N)$, proves total excluded sites $= o(N)$, $d_H(A_{<N}, B_{<N}) = o(N)$, $f_N(E; v) \to 2^{-\ell}$, and $f_N(D, E; u, v) - 2^{-\ell} f_N(D; u) \to 0$ ($D \in \{A, B\}$) at **every** integer cutoff $N$.

---

## 5. Effective Moduli (`C2.4`) and Exact Bit Complexity

### 5.1 Universal tiles with slack and quantitative uniform modulus
- **Probabilistic termination:** Flipping bits of any $x \in \{0,1\}^d$ independently with probability $1/(2j)$ yields $H \sim \mathrm{Bin}(d, 1/(2j))$; since $H$ is an integer, $H > \lfloor d/j \rfloor \implies H \ge \lfloor d/j \rfloor + 1 > d/j \implies H - d/(2j) > d/(2j)$, so Chebyshev's inequality gives $\mathbb P(H > \lfloor d/j \rfloor) \le \frac{d/(2j)}{(d/(2j))^2} = \frac{2j}{d} \to 0$, while the B1 lemma gives uniform vanishing failure probability for the finitely many width-$\le j$ word tests.
- **Slack repetition (`C2.4`):** Certifying an exact length $b \ge q^2 = 16 j^2$ at level $q = 4j$ and repeating $\lfloor d/b \rfloor$ exact length-$b$ tiles plus a copied remainder $< b$ for any $d \ge F(j) = 4 j b \ge 64 j^3 \ge 512$ uses $\le d/(4j) \le \lfloor d/j \rfloor$ edits, and at any width $1 \le a \le j$ produces signed-observable numerator magnitude at most

  $$
  \frac{d}{4j} + \frac{d(j-1)}{b} + b < \frac{d}{4j} + \frac{d}{16j} + \frac{d}{4j} = \frac{9 d}{16 j} < \frac{3 d}{4 j}
  $$

  over denominator $d - a + 1 > d - j > \frac{3d}{4}$, proving tolerance $\le 1/j$ for every $d \ge F(j)$ without assuming certificate monotonicity at fixed tolerance.
- **Quantitative modulus check ($k \ge \max(4, \ell)$, $j = k^{12}$):** Every explicit inequality in `README.md` holds strictly:
  - Even $b \ge 4$ with $k^{12}(b + 5) \le 2^{b/2}$ persists under $b \mapsto b + 2$ ($\frac{b+7}{b+5} \le \frac{11}{9} < 2$) and covers all $2^b \le s < 2^{b+2}$ since $2s + 2 \le 2^{b+3} \implies L(2s) + 2 \le b + 5 \le 2^{b/2}/k^{12} \le \sqrt{s}/k^{12}$.
  - Bernoulli trials at $q = k^{-6} \le 4^{-6}$ give $M^{-1}\log_2\binom{M}{h} \le 6 k^{-12}\log_2 k - \log_2(1 - k^{-6}) \le k^{-6} + 3 k^{-6} = 4 k^{-6}$ (using $6\log_2 k \le k^6$ for $k \ge 4$ and convexity of $-\log_2(1-x) \le 2x < 3x$ on $[0, 1/2]$).
  - Since $M \le s \implies M + 1 \le \frac{2s+2}{2} \implies w = \lceil \log_2(M+1) \rceil \le \lceil \log_2(2s+2) \rceil - 1 \le \lfloor \log_2(2s+2) \rfloor = L(2s)$ and $d < \log_2\binom{M}{h} + 1$, we have $\Delta = w + d < (L(2s) + 2) + 4 M k^{-6} \le M k^{-12} + 4 M k^{-6} \le 5 M k^{-6}$.
  - Summing increments gives $r < 5S + 5s/k^6$; at $s \ge U = 5 S k^6$ (note $s > k^6$), $r/s \le 6/k^6$, $M/s < (\sqrt{7} + k^{-3})/k^3 < 3/k^3$, $r'/M \le (\sqrt{6} + 5 k^{-3})/k^3 < 3/k^3$, $s'/s \le 1 + \frac{3}{k^3}(1 + \frac{3}{k^3}) < 1 + 4/k^3$, and for $N > 5U$ ($s_m > U$) deadline $\le (1 + 4/k^3)^2 N \le (1 + 9/k^3) N$ (with $25N$ covering $N \le 5U$).
  - For $N \ge 5 U k^3$ ($N - \ell + 1 > N/2$), startup and pre-$U$ batches lie in $[0, 5U)$ ($\le N/k^3$), post-$U$ headers cost $\le 3N/k^3$, completed end fragments cost $\le N/k^{12}$, and the cutoff block costs $\le L(N) < \sqrt{N}/k^{12} < N/k^{12}$, totaling $\le (\frac{4}{k^3} + \frac{2}{k^{12}})N$ excluded sites, $< \frac{5}{k^3}N$ edits, $< \frac{5}{k^3}N$ signed sums for $E$ and $(B, E)$, $< \frac{5(1+\ell)}{k^3}N$ signed sums for $(A, E)$, and frequency errors $\le \frac{10(1+\ell)}{k^3}$.

### 5.2 Bit complexity with linearly growing $(C_i, M_i)$
- **Linear state bit growth:** Induction on $2 C_{i+1} = 3^e(C_i + M_i b) + e$ and $M_{i+1} = 3^e M_i$ gives $|M_i| \le |m| 3^i$ and $|C_i| \le (|c| + 2|m|) 3^i$ for all $i \ge 0$ (at $e = 1$: $3(|c| + 2|m|)3^i - \frac{3(|c| + 3|m|)3^i + 1}{2} = \frac{3|c|3^i + 3|m|3^i - 1}{2} \ge 1 > 0$ since $|m| \ge 1$). Thus $(C_i, M_i)$ has $O(n + a)$ bits for $i \le n$ ($a = \text{bit\_length}(2 + |c| + |m| + P)$).
- **Why linearly growing states do not inflate C2 candidate cost:** Advancing the true `Cut` via `emit` or `force` occurs **once per emitted site**, costing $n \cdot O(n + a) = O(n(n + a))$ bit operations overall. Inside `choose(source, cut)` on a block of length $d \le L(n) < l = \Theta(\log n)$, `c, m = cut.c & mask, cut.m & mask` reduces the state modulo $2^d$ **once per block** (at most $O(n(n + a))$ total across $\le n$ blocks) before iterating over levels and words. Every candidate trial `Cut(c, m)` therefore operates only on $O(d) = O(\log n)$-bit integers ($< 6^d$), costing $O(l^5)$ bit work per `(level, word)` pair across $\le l(n + 2)$ pairs per block, or $O(n(n + 2) l^6) = O(n^2 \log^6 n)$ bit work total.
- **Disjoint batch ranking/unranking:** Each completed header (or decoded rank field) through position $n$ satisfies $[s_i, s_i + M_i) \subseteq [0, n]$, and even an unfinished batch starting at $s_m < n$ has $M_m \le s_m < n$. Since the data intervals are disjoint, $\sum_i M_i^3 \le O(n^3)$, bounding binomial, ranking/unranking, and bit-field conversions by $O(n^3)$ bit work and $O(n)$ bits. Total Tier 2 prefix bit complexity is therefore $O(n^3 + n^2 \log^6 n + n a) = O(n^3 + n a)$ (i.e., $O(N^3)$ in $N$ for fixed $(P, c, m)$) with $O(n + a + \log^3 n)$ working bits, and Tier 2 decoding takes $O(n^3 + n a)$ bit work with zero C2 searches.

---

## 6. Lower Control · Impossibility of Universal $N$-from-$N$ Normal Recovery

The impossibility proof (`README.md`, "Why exact equal-length recovery fails") requires **no a priori causality or continuity assumption** on the encoding rule $A \mapsto E(A)$:
- If for every $N \ge 1$ there exists a recovery map $D_N$ such that $D_N(E(A)_{<N}) = A_{<N}$ for **all** $A \in \{0,1\}^{\mathbb N}$, then the sets $S_u = \{E(A)_{<N} : A_{<N} = u\} \subseteq \{0,1\}^N$ ($u \in \{0,1\}^N$) are $2^N$ pairwise disjoint nonempty subsets of a $2^N$-element set.
- By pigeonhole, $|S_u| = 1$ for every $u \in \{0,1\}^N$ and $\bigsqcup_u S_u = \{0,1\}^N$. Thus causality $E(A)_{<N} = \pi_N(A_{<N})$ is **forced**, with each $\pi_N : \{0,1\}^N \to \{0,1\}^N$ a bijection.
- Evaluating on $u b 0^\infty$ gives $\pi_{N+1}(u b)_{<N} = \pi_N(u)$, so $\pi_N^{-1}(w_{<N}) = (\pi_{N+1}^{-1}(w))_{<N}$ for all $w \in \{0,1\}^{N+1}$.
- Taking $W = 0^\infty$, the nested prefixes $u^{(N)} = \pi_N^{-1}(0^N)$ define a single infinite stream $A^* \in \{0,1\}^{\mathbb N}$ with $E(A^*)_{<N} = \pi_N(u^{(N)}) = 0^N$ for all $N$, so $E(A^*) = 0^\infty$, contradicting normality of all outputs.
- The note properly restricts this counting obstruction to exact $0$-bit overhead ($|\{0,1\}^N| = 2^N$), avoiding any false extrapolation to positive additive overhead.

---

## 7. Independent Replay, Static AST Audit, and Adversarial Stress Testing

1. **Static AST & dependency audit:** Python `ast` inspection of `lossless_codec.py` (298 lines) and `verify.py` (292 lines) confirmed **zero `assert` statements**, **zero `float` literals or `float()` calls**, **zero true-division `/` operators** (all divisions use integer `//` or `fractions.Fraction`), and standard-library-only imports. Cross-checking `universal(i)` in `verify.py` against `notes/phase89/Sparse/README.md` and `notes/phase89/Sparse/background.py` confirmed exact bit-for-bit agreement with the one-based GF-634 universal orbit (zero prefix through $2^{16} = 65536$, first lattice flip at one-based $131072$, epochs $a_s = 16 + s^2$ with period stripped from $\mathrm{bin}(2 + \nu_2(s))$).
2. **Deterministic certificate replay:** From `notes/phase91/Collatz/Edits/`, both `python -I -B verify.py` and `python -I -B -O verify.py` exited with code `0`, `0` stderr bytes, and `1,671` LF stdout bytes with SHA-256 `6266d7938b09c1abecbee2e706ebdb0d23d1d40128bb212b7af068859dcafb19`, identical byte-for-byte to the Git LF blob `HEAD:notes/phase91/Collatz/Edits/expected.txt`.
3. **Independent adversarial stress suite (executed in isolated scratch memory):**
   - *Extreme streams and parameters:* All-ones (`1^{1600}`) across $(P, c, m) \in \{(0,0,1), (1,-7,5), (2,0,-1), (50,-10^{12},333333333), (600,10^{12},-999999999)\}$ for `forced_headers`, `reservations(square)`, and `reservations(jlog)` — verified exact whole-integer Collatz orbits, prefix bijection, lookahead $N \le \text{read} \le N + L(N)$, and round-trip recovery at every prefix cutoff $0 \le k \le 120$ and full length $700$.
   - *Lazy protected-prefix decoding:* Passed an exploding `schedule` raising `RuntimeError` on any evaluation to `reservations` and `decode_reservations` with $P = 25$; verified zero schedule evaluations for all $0 \le k \le 25$.
   - *Synthetic $h = M$ and $h = 0$ multi-batch streams:* Because `choose` edits at most $\lfloor d/2 \rfloor$ bits per block, `forced_headers` naturally satisfies $h \le \lfloor M/2 \rfloor$; we therefore synthesized valid multi-batch parity streams alternating $h = M$ (flipping all $M$ bits, $d = 0$ empty rank field) and $h = 0$ across 5 batches for $(P,c,m) \in \{(0,0,1), (4,-7,5)\}$, confirming 100% faithful recovery by `decode_headers` at every prefix cutoff $0 \le k \le |E|$.
   - *Randomized round-trip and bit-flip corruption sweep:* Tested 60 pseudorandom streams across varied $(P, c, m)$ (including negative $c$ and negative odd $m \in \{-11, -7, -3, -1, 1, 3, 5, 13\}$) at all $221$ prefix cutoffs per stream, plus exhaustive out-of-range weight injections $h \in [M+1, 2^w - 1]$ (truncated immediately after the $w$-bit weight field), out-of-range rank injections $\text{rank} \in \{\binom{M}{h}, 2^d - 1\}$ whenever $\binom{M}{h} < 2^d$ (truncated immediately after the $d$-bit rank field), and 600 random single-bit parity flips (`2,325` malformed headers cleanly rejected with exact `ValueError("invalid weight")` or `ValueError("invalid rank")`, and `2,419` syntactically valid flips decoded without crash).

---

## 8. Classified Findings

### Blockers
None (`0`).

### Majors
None (`0`).

### Minors

1. **Missing `.gitattributes` LF rule for `expected.txt` on Windows checkouts (`Minor`, repository hygiene):**
   `verify.py` (line 291) forces `sys.stdout.reconfigure(newline="\n")`, emitting `1,671` LF bytes (`6266d793...`) that match the Git blob `HEAD:notes/phase91/Collatz/Edits/expected.txt` and Linux/Hail checkouts byte-for-byte. However, unlike `notes/phase90/Field/.gitattributes` (`expected.txt text eol=lf`), `notes/phase91/Collatz/Edits/` contains no `.gitattributes` file (and the root `.gitattributes` does not cover `*.txt`), so on Windows checkouts with `core.autocrlf=true` the working-tree `expected.txt` has CRLF endings (`1,693` bytes, SHA-256 `44c31a63fadc8fcde05ae17d7733260d6c3f0705c2622fbc6c3590266b19e863`). Adding `expected.txt text eol=lf` during Wave 2/H integration ensures raw byte comparison succeeds identically on both Windows and Linux checkouts.
2. **Custom schedule boundary validation on direct helper calls (`Minor`, defensive API polish):**
   `README.md` specifies a strictly increasing positive integer schedule $g(j) \ge 1$ ($j \ge 1$). In `lossless_codec.py`, `reservations()` checks `if stop < t: raise ValueError("reservations must increase")`, which enforces $g(j) > g(j-1)$ for all $j \ge 2$ and $g(1) \ge 0$ at $j = 1$ (permitting zero-based strictly increasing schedules $g(1) = 0$, which still round-trip losslessly with `decode_reservations`), whereas `decode_reservations()` does not validate monotonicity of `schedule` if invoked standalone with a non-increasing custom function. No valid positive strictly increasing schedule (including `square` and `jlog`) is affected.
3. **Wave 2 integration cross-link from B2 to B1 (`Minor`, documentation integration):**
   `README.md` (line 21) accurately isolates its single imported analytic premise (the state-uniform failure-vanishing lemma for independent binary letters) and currently links to `docs/phase91-dispatch.md#b1-verify-the-actual-probability-lemma`, because `notes/phase91/Collatz/Core/` is absent on this isolated Wave 1 B2 branch. During Wave 2 B1+B2 integration, update that reference to link directly to the integrated B1 proof note and mirror B1's exact verified evidence label.

---

*Verdict: **ACCEPT WITH MINOR NOTES** (`0` Blockers, `0` Majors, `3` Minors). Reminder: this report is an automated cross-model adversarial audit and is **not** independent human peer review.*
