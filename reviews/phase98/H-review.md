# Phase 98 Wave 2/3 · Independent Cross-Family Adversarial Review of Package H

- **Target package:** `notes/phase98/ComplexityClass/{README.md,verify.py,expected.txt,.gitattributes}`
- **Worktree base SHA:** `c2d973429dc1f45dde1a60b2b52b1406c8fc5eb6`
- **Audit references:** `docs/phase98-dispatch.md` (§ H), `notes/phase97/Complexity/README.md` (`GF-705`), `notes/phase97/Complexity/PlainExplainer.md`, `notes/phase96/BinarySearch/README.md` (`GF-697`), `notes/phase97/NativeSearch/README.md` (`GF-708`), and `NormalityChecker/Phase97Complexity.lean`.
- **Evidence and review disclaimers:** Cross-model review is **not** independent human peer review. Finite checks in `notes/phase98/ComplexityClass/verify.py` and the isolated scratch mutation tests below certify **only their explicitly tested finite inputs**; they establish neither asymptotic complexity separations nor any fixed-base normality verdict or classical-constant benchmark change.

## Verdict Summary

| Component | Verdict | Blocker | Major | Minor |
| --- | --- | ---: | ---: | ---: |
| `ModelTable` | `ACCEPT` | 0 | 0 | 0 |
| `TwoGapAndMahaney` | `ACCEPT` | 0 | 0 | 1 |
| `BoundedAttempt` | `ACCEPT` | 0 | 0 | 1 |
| `Verifier` | `REVISE` | 0 | 1 | 2 |
| **Overall** | **`REVISE`** | **0** | **1** | **4** |

All three mathematical components (`ModelTable`, `TwoGapAndMahaney`, and `BoundedAttempt`) pass adversarial verification with zero Blocker or Major mathematical errors. The overall `REVISE` verdict is driven strictly by `H-M1` in `Verifier`: `notes/phase98/ComplexityClass/verify.py` uses text-mode `print(...)` instead of explicit LF binary output (`sys.stdout.buffer.write(...)`), causing raw byte-for-byte comparison against LF `expected.txt` to fail on Windows hosts under both `python -I -B` and `python -I -B -O`. Fixing `H-M1` (and tightening the masked repeated-vertex negative control `H-m1`) is a small, localized patch.

---

## Findings

### Major

#### `H-M1` (`Verifier`) · Text-mode `print(...)` emits CRLF on Windows and fails raw byte-for-byte match against LF `expected.txt`
- **Locators:** `notes/phase98/ComplexityClass/verify.py:199,232,261,303`; `notes/phase98/ComplexityClass/README.md:86`; `notes/phase98/ComplexityClass/expected.txt:1-4`; `notes/phase98/ComplexityClass/.gitattributes:1`.
- **Issue:** `verify.py` writes its four summary lines via plain `print(...)` without configuring LF output or writing UTF-8/ASCII bytes to `sys.stdout.buffer`. By contrast, prior repository verifiers (`notes/phase96/BinarySearch/verify.py:285` and `notes/phase97/Complexity/verify.py:601`) write `("\n".join(...) + "\n").encode("ascii")` directly to `sys.stdout.buffer` so raw stdout matches LF `expected.txt` byte-for-byte across platforms.
- **Observed evidence:** Running isolated scratch copies of `verify.py` under both `python -I -B` and `python -I -B -O` on Windows exited `0` with empty `stderr`, but produced `323` bytes containing `4` CR bytes (`SHA-256: 808c95b2c7a7ac48bd2188bad0ee027a905bc7594bdc357359c1397ebf1fb226`), failing raw byte-for-byte comparison against `expected.txt` (`319` bytes, `0` CR bytes, `SHA-256: d254115347e5744c84190c43ff38e6fb688ecd0cbc796809bf7130b1a32872d3`). Normalizing `\r\n` to `\n` recovers `expected.txt` byte-for-byte (`319` bytes).
- **Resolution test:** Return the four summary strings from `check_*` and emit `("\n".join(lines) + "\n").encode("ascii")` via `sys.stdout.buffer.write(...)` (matching Phases 96–97). Re-run isolated scratch copies under both `python -I -B` and `python -I -B -O` on Windows and Linux and confirm exact `319`-byte, `0`-CR match (`d254115347e5744c84190c43ff38e6fb688ecd0cbc796809bf7130b1a32872d3`) with empty `stderr`.

### Minor

#### `H-m1` (`Verifier`) · Graph-control `"repeated graph vertex"` check is masked by missing edges
- **Locators:** `notes/phase98/ComplexityClass/verify.py:142-145,236-242`.
- **Issue:** Line 242 asserts `require(not graph_verifier(3, edges, "1000101"), "repeated graph vertex")` on `cycle = {(0, 1), (1, 2), (2, 0)}` and `path = {(0, 1), (1, 2)}`. The word `"1000101"` decodes to `vertices = (0, 1, 1)`, whose consecutive edge pairs are `(1, 0)`, `(0, 1)`, and `(1, 1)`. Neither `(1, 1)` nor `(1, 0)` belongs to `cycle` or `path`. Consequently, mutating `graph_verifier` (`verify.py:143`) to replace `set(vertices) == set(range(n))` with range membership `all(0 <= vx < n for vx in vertices)` still passes all checks in both `-I -B` and `-I -B -O` (scratch mutation `M9`).
- **Resolution test:** Add a negative check where every consecutive edge of the decoded walk is present in `edges` while a vertex repeats (for example, `cycle | {(0, 0)}` with `"1000000"` at `n = 3`, or `{(0, 1), (1, 0)}` with `(0, 1, 0, 1)` at `n = 4`), and verify that dropping `set(vertices) == set(range(n))` fails closed.

#### `H-m2` (`BoundedAttempt`) · Ambiguous bare word `"completions"` on dyadic shell size
- **Locators:** `notes/phase98/ComplexityClass/README.md:3,41,59,69`.
- **Issue:** Line 69 writes `Its clipped interval is the full dyadic shell $[2^m,2^{m+1}-1]$ with $2^m$ completions.` Elsewhere in the document, bare `completion` refers to an *accepting* witness completion (lines 41, 59), whereas line 3 accurately writes `admissible completions` for candidate bases in `[2, 2^N]` matching the prefix.
- **Resolution test:** Change line 69 to `with $2^m$ admissible completions` (or `with $2^m$ candidate bases`) so it cannot be misread as asserting that all $2^m$ bases in the shell pass the surrogate.

#### `H-m3` (`TwoGapAndMahaney`) · Implicit $N_0 \ge 1$ bound and `"After $N_0$"` phrasing for the `TFNP` cutoff
- **Locators:** `notes/phase98/ComplexityClass/README.md:9,24,47`; `notes/phase98/ComplexityClass/verify.py:108-111`.
- **Issue:** Row 6 (`README.md:24`) requires the $m$-bit witness `At $1^N$ for $N\ge N_0$`, while line 47 writes `After $N_0$ a dummy may not be used` (slightly loose wording for `For $N \ge N_0$`). Neither line 24 nor line 47 explicitly states $N_0 \ge 1$ (implied by $N \ge 1$ at line 9 and the empty input being on the fallback branch at line 47); in `verify.py:109`, calling `total_relation("", "", 0, ...)` would dispatch `""` to `accepts_word(0, ...)` and break totality.
- **Resolution test:** Write `finite $N_0 \ge 1$` and `For $N \ge N_0$ a dummy may not be used` at `README.md:24,47`, and add `require(cutoff >= 1, "cutoff")` in `verify.py:total_relation`.

#### `H-m4` (`Verifier`) · Malformed-graph fallback branch in `README.md:57` is not exercised in `verify.py`
- **Locators:** `notes/phase98/ComplexityClass/README.md:57`; `notes/phase98/ComplexityClass/verify.py:137-145,235-242`.
- **Issue:** `README.md:57` specifies that the total graph control uses a one-bit zero witness `"0"` on malformed graph inputs, whereas `graph_verifier(n, edges, word)` accepts parsed `(n, edges)` directly and does not test malformed graph encodings. This does not invalidate the mathematical control, since `README.md:57` explicitly states that `verify.py` checks only the directed triangle and its open path, and `README.md:86` accurately discloses the scope of `verify.py`.

---

## Component-by-Component Audit

### 1. `ModelTable` (`notes/phase98/ComplexityClass/README.md:7-27`) — `ACCEPT`

- **Seven separated formulations:** All seven formulations requested by `docs/phase98-dispatch.md` § H are explicitly separated and correctly classified:
  1. *Checking a proposed base* (`P`, $O(T_x(p) + N^4)$ bit operations; $N-1$ modular multiplications of $p = O(N^2)$-bit residues by $(N+1)$-bit base cost $O(N^4)$, dominating $O(N^3 \log N)$ sorting and arithmetic; initial reduction $A_p \bmod 2^p$ fits in $O(T_x(p))$).
  2. *Existence at unary $1^N$* (tally language in `NP`; correctly identified as regular under eventual surrogate availability because the omitted unary lengths form a finite set, while remaining a sparse tally language in `NP` otherwise).
  3. *Bounded prefix completion* (`1^N 0 u`, $|u| = r \le m = N + 1$, $L_x^{\mathrm{gap}} \in \mathrm{NP}$ unconditionally in physical input length $N + 1 + r \in [N+1, 2N+2]$).
  4. *Find any witness* (polynomially balanced `FNP` relation on unary $1^N$; a polynomial-time prefix decider yields an `FP` solver).
  5. *Find the least witness* (zero-first prefix search in $\mathrm{FP}^{\mathrm{NP}}$; checking minimality adds a universal exclusion over all earlier candidates).
  6. *Total search with finite fallback* (`TFNP` under eventual surrogate availability; empty word valid only off $\{1^N : N \ge N_0\}$ with zero precision request).
  7. *Infinite fixed-base normality* ($D_N(x; b) \to 0$ for fixed $b \ge 2$; verified precision bound $(N-1)\ell(b) + r + 1$ satisfies $b^{N-1} \cdot 2^{-((N-1)\ell(b)+r+1)} < 2^{-(r+1)}$, giving discrepancy error $\le 2^{-r}$ by circular stability; properly classified as an infinite limit assertion not decided by finite polynomial-time checks).
- **Exact vs. surrogate and input-model discipline:** Fixed $x$ and $M_x$ are kept strictly as parameters of the language rather than variable instance data; surrogate $M_x$-dependence and exact-vs.-surrogate divergence are explicitly stated; binary-$N$ input is handled accurately (`The argument for membership in NP then gives no classification`, avoiding a false non-membership claim).

### 2. `TwoGapAndMahaney` (`notes/phase98/ComplexityClass/README.md:29-61`) — `ACCEPT`

- **Two-threshold audit (`README.md:31-49`):**
  - Precision $p = N(N-1)+5$ bounds $b^i \cdot 2^{-p} \le 2^{N(N-1)-p} = 1/32$ for $2 \le b \le 2^N$ and $0 \le i < N$; circular arc enlargement by $\delta = 1/32$ at both ends (including full-circle saturation $\ell + 2\delta \ge 1 \implies \text{excess} \le 1 - \ell \le 2\delta$) proves $|D_N(x; b) - \widetilde{D}_N(b)| \le 1/16$, yielding completeness ($> 1/2 \implies > 7/16 > 3/8$) and soundness ($> 3/8 \implies > 5/16 > 1/4$). Matches `NormalityChecker/Phase97Complexity.lean`.
  - Integer oscillation formula $S = Q + \max_k a_k - \min_k a_k$ with $a_k = kQ - N r_k$ ($1 \le k \le N$) is algebraically identical to $\max_k(kQ - N r_k) + \max_k(N r_k - (k-1)Q)$ because $N r_k - (k-1)Q = Q - a_k$, and on any tie block $a_k$ increases strictly with $k$ so $\max$ selects the last rank and $\min$ selects the first. Independently verified against `sum(jumps)` across all $N = 1 \dots 6$ and $2 \le b \le 2^N$.
  - Concrete boundary example $N = 3, b = 8, x = 21/64, p = 11$ verified directly: exact orbit $\{21/64, 5/8, 0\}$ has $D_3 = 3/8$ (rejected), $A_{11} - 1$ gives $2293/6144 < 3/8$ (rejected), and $A_{11} + 1$ satisfies $|x - \hat{x}| = 2^{-11}$ and gives $103/256 > 3/8$ (accepted).
  - Prefix decision, malformed-input rejection, $1$-query no-hit returning `[]`, $N + 2$-query hit returning the numerically least witness (max query length $2N + 2$), and `GF-697` §4 compilation ($s_j = 2j \cdot 2^{\lceil\sqrt{N}\rceil} \ge 4j$, activation on first occurrence with $s_j < 2t$, $\ge k$ free slots through $2k$, $\ge k$ free targets through $2k-1$, $\rho^{-1}(b) \le 2(b-1)$, forward cutoff $4a$, inverse cutoff $2(b-1)$, horizon bound $\ell(V)^2$, unary poly($N$) generator to binary poly-time permutation/inverse) all verify cleanly.
  - Quantifier separation between infinitely-often $> 1/2$ availability (giving partial `FNP` hardness and $L_x^{\mathrm{gap}} \in \mathrm{NP} \setminus \mathrm{P}$ under $\liminf > 0$ resistance) and eventual surrogate availability (required for `TFNP`, where positive $\limsup > 0$ suffices) is accurate, as are the natural-order slack bound $I(1/2) \le \frac{1}{6}\log(5^5/2^7) < \frac{1}{2}\log 3 < \log 2$ and all non-implication boundaries.
- **Mahaney, Megiddo–Papadimitriou, and controls (`README.md:51-59`):**
  - Tally projection has $\le n + 1$ strings of length $\le n$, so Mahaney (1982) (`doi:10.1016/0022-0000(82)90002-2`, verified) rules out $\mathrm{NP}$-hardness under $\le_m^p$ unless $\mathrm{P} = \mathrm{NP}$ (both $\mathrm{NP}$-hard and original $\mathrm{NP}$-complete forms noted); $x = 0$ exhibits $2^N - 1$ full-width YES prefixes, while exponentially many possible prefixes do not imply high YES density.
  - Megiddo–Papadimitriou (1991) Theorem 2.1 search reduction to a `TFNP` relation gives an `NP` verifier for `UNSAT` (guessing a valid target witness whose pullback fails to satisfy $F$), implying $\mathrm{NP} = \mathrm{coNP}$, properly separated from Mahaney's $\le_m^p$ decision obstruction.
  - Graph control gives a trivial-solver `TFNP` relation whose prefix-`1` completion is Directed Hamiltonian Circuit (`NP`-complete by Karp 1972).
  - Arithmetic control $x = 1/7$: base $2$ orbits $\{1/7, 2/7, 4/7\}$ giving $D_N \ge 1 - 3/7 = 4/7 > 1/2$ for every $N \ge 1$, while base $3$ at $N = 6m$ hits $\{1/7, \dots, 6/7\}$ equally giving $D_{6m} = 2/7$, and $2/7 + 1/16 = 39/112 < 42/112 = 3/8$, so the full-width prefix of $3$ has no surrogate completion at any $N = 6m$.

### 3. `BoundedAttempt` (`notes/phase98/ComplexityClass/README.md:63-82`) — `ACCEPT`

- **Interval arithmetic and Branch 1:** Clipping $[v 2^h, (v+1) 2^h - 1]$ to $[2, 2^N]$ ($h = N + 1 - |u|$) is exact; empty intervals ($U < L$) have $0 \le N$ elements and return `None` without digit queries. The `isqrt` name $\lfloor (2^p + \lfloor \sqrt{5 \cdot 2^{2p}} \rfloor) / 2 \rfloor$ equals $\lfloor 2^p \varphi \rfloor$ identically (verified for both parities of $2^p + \lfloor 2^p \sqrt{5} \rfloor$), so Branch 1 decides every prefix with $\le N$ admissible completions in time polynomial in unary $N$.
- **Branch 2 Lucas-trace proof (verified line by line):**
  - $L_0 = 2, L_1 = 1, L_{k+1} = L_k + L_{k-1}$ gives $L_k = \varphi^k + (-1/\varphi)^k$, strictly increasing with $L_{k+1} < 2 L_k$ for $k \ge 2$ (so every dyadic shell $[2^m, 2^{m+1}-1]$, $m \ge 1$, contains a Lucas number) and $2 L_{k+1} - 3 L_k = L_{k-1} - L_{k-2} > 0$ for all $k \ge 3$ (so $L_{k+1} > \frac{3}{2} L_k$, bounding the recurrence to $O(N)$ steps and $O(N^2)$ bit operations).
  - For $B = L_k$ ($k \ge 2$), $\alpha = \varphi^k$, $\alpha' = (-1)^k/\alpha$, $\alpha \alpha' = (-1)^k$, pairing $r$ with $i - r$ at odd $i$ yields $(-1)^{kr} (\alpha^t + (\alpha')^t)\varphi$ ($t = i - 2r \ge 1$); subtracting $(-1)^{kr} \mathrm{Tr}(\alpha^t \varphi) = (-1)^{kr} L_{kt+1} \in \mathbb{Z}$ leaves $(-1)^{kr} (\varphi - \varphi')(\alpha')^t$, valid for **both** even $k$ (norm $+1$) and odd $k$ (norm $-1$).
  - Summing absolute values gives $\|B^i \varphi\| \le \sqrt{5} \cdot 2^{i-1} / \alpha$. Since $\alpha = B - (-1)^k/\alpha > B - 1 \ge 2^{m_B} - 1 \ge 2^{m_B - 1}$ ($m_B \ge 1$), odd indices $1 \le i \le m_B - 8$ satisfy $\|B^i \varphi\| < 3 \cdot 2^{i - m_B} \le 3/256 < 1/64$.
  - Because $B \le 2^N$, $m_B \le N$, so every such odd index satisfies $1 \le i \le N - 8 < N$. There are $\lceil (m_B - 8)/2 \rceil \ge (m_B - 8)/2$ such odd indices, all falling in the circular arc $[1 - 1/64, 1) \cup [0, 1/64)$ of length $1/32$, yielding
    $$D_N(\varphi; B) \ge \frac{m_B - 8}{2N} - \frac{1}{32} > \frac{15}{32} - \frac{1}{32} = \frac{7}{16}$$
    whenever $16(m_B - 8) > 15 N$, and hence $\widetilde{D}_N(B) > 3/8$ under **every** admissible $p$-bit approximation (justifying zero digit queries in Branch 2).
  - For $N \ge 145$, Branch 2 covers all $\lceil N/16 \rceil - 9 = \Theta(N)$ disjoint dyadic shells $0^{N-m} 1$ with $\lfloor 15N/16 \rfloor + 9 \le m \le N - 1$ (white-box inspection confirms the `13` tested shells in `verify.py` exercise `8` even-$k$ and `5` odd-$k$ Lucas numbers, and `(144, "01")` sits on the exact equality boundary $16(143 - 8) = 2160 = 15 \cdot 144$).
- **Anti-smuggling and scope checks:** Zero per-horizon advice, zero Boolean payload, zero promised answers. Explicitly stops outside its range, documents the non-Lucas accepted singleton $b = 6$ at $N = 8$, explicitly separates disjoint shells from `GF-708`'s single unrestricted witness, and explicitly disclaims general prefix completion, wide-branch least-witness recovery, and any solver for fixed $\pi$.

### 4. `Verifier` (`notes/phase98/ComplexityClass/{verify.py,expected.txt,.gitattributes}`) — `REVISE`

- **Static zero-float and hygiene audit:** AST inspection of `verify.py` confirms `0` float/complex literals, `0` `/` or `/=` operators, `0` `assert` statements, `0` `float`/`complex`/`eval`/`exec` references, standard-library-only imports (`fractions.Fraction`, `itertools.permutations`, `math.isqrt`), and pure LF (`0` CR bytes) in all four tracked files of `notes/phase98/ComplexityClass/`.
- **Isolated scratch execution (Windows host):**
  - `python -I -B verify.py`: exit `0`, `stderr` `0` bytes, `stdout` `323` bytes (`4` CR bytes, SHA-256 `808c95b2c7a7ac48bd2188bad0ee027a905bc7594bdc357359c1397ebf1fb226`) — **raw byte mismatch** vs. `expected.txt` (`319` bytes, `0` CR bytes, SHA-256 `d254115347e5744c84190c43ff38e6fb688ecd0cbc796809bf7130b1a32872d3`; see `H-M1`). LF-normalized stdout matches `expected.txt` byte-for-byte.
  - `python -I -B -O verify.py`: identical `323`-byte output, exit `0`, empty `stderr`, same `H-M1` raw byte mismatch.
- **Deliberate fail-closed scratch mutations** (run in isolated temporary directories under both `python -I -B` and `python -I -B -O`):

| ID | Mutation injected into scratch copy of `verify.py` | `-I -B` exit / error | `-I -B -O` exit / error | Result |
| --- | --- | --- | --- | --- |
| `M1` | Drop 1 precision bit (`n*(n-1)+4`) | `1` · `ValueError: sample movement` | `1` · `ValueError: sample movement` | Fail-closed |
| `M2` | Relax strict threshold (`>=` in `accepts_base`) | `1` · `ValueError: integer predicate` | `1` · `ValueError: integer predicate` | Fail-closed |
| `M3` | Omit top base `2^N` (`base >= (1 << n)`) | `1` · `ValueError: integer predicate` | `1` · `ValueError: integer predicate` | Fail-closed |
| `M4` | Relax Lucas guard (`>=` in `16*(exponent-8)`) | `1` · `ValueError: failed to stop outside the proved range` | `1` · `ValueError: failed to stop outside the proved range` | Fail-closed |
| `M5` | Skip root query in `least_from_prefix` | `1` · `ValueError: hit or no-hit query count` | `1` · `ValueError: hit or no-hit query count` | Fail-closed |
| `M6` | Allow empty dummy `""` on active `total_relation` branch | `1` · `ValueError: no dummy on active branch` | `1` · `ValueError: no dummy on active branch` | Fail-closed |
| `M7` | Call `name(precision(n))` in wide Lucas branch | `1` · `ValueError: wide branch requested digits` | `1` · `ValueError: wide branch requested digits` | Fail-closed |
| `M8` | Shift `fall` tie rank (`enumerate(ordered, 1)`) | `1` · `ValueError: true score formula` | `1` · `ValueError: true score formula` | Fail-closed |
| `M9` | Drop distinct-vertex check in `graph_verifier` | `0` · *(passed)* | `0` · *(passed)* | **Escaped (`H-m1`)** |
| `M10` | Strict inequality `<` in `arc_extreme` | `1` · `ValueError: true score formula` | `1` · `ValueError: true score formula` | Fail-closed |
| `M12` | Disable narrow branch (`upper - lower + 1 < 1`) | `1` · `ValueError: prefix outside the restricted range` | `1` · `ValueError: prefix outside the restricted range` | Fail-closed |
| `M13` | Prefer `"1"` over `"0"` in `least_from_prefix` | `1` · `ValueError: least numeric witness` | `1` · `ValueError: least numeric witness` | Fail-closed |

(Note: an additional mutation `M11` removing `not unary` from `enumerated_query` still passed because `set("") != {"1"}` already rejects empty `unary`, confirming harmless defensive redundancy in `verify.py:90`.)
