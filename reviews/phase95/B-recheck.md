# Independent recheck: Phase 95 Package B3 (Effective)

- **Audited repair base commit:** `15a7601de3d8b985c43c06a62e31ee4bc341f135` (*"Correct B3 sample precision and exercise rejection controls"*)
- **Prior review reference:** `reviews/phase95/B-review.md` (audited base `761a4d58ac469d7d67e1a9e6769f039f551c4d99`, verdict `REVISE` on B3 only: 0 Blocker, 1 Major, 2 Minor)
- **Original brief:** `docs/phase95-dispatch.md` (§Common contract, §B3)
- **Files rechecked:** `notes/phase95/Order/Effective/README.md`, `notes/phase95/Order/Effective/verify.py`, `notes/phase95/Order/Effective/expected.txt`, `notes/phase95/Order/Effective/.gitattributes`
- **Untouched-scope check:** `notes/phase95/Order/README.md`, `notes/phase95/Order/verify.py`, `notes/phase95/Order/expected.txt`, `notes/phase95/Order/.gitattributes` (B1–B2)

> **Standing disclaimers.** Finite checks certify only the finite inputs actually evaluated; they do not execute the infinite selection or certify any asymptotic rate, measure-theoretic limit, or normality/digit property of any named constant. Cross-model review is not independent human peer review. Evidence classes remain **Paper proof** for the mathematical results in B3 and **Finite certificate** for the verifier transcript. No benchmark status (`BC-01`…`BC-50`, `BF`, `EOP`, `OB`) changes.

## 1. Verdict and finding counts

| Component | Prior verdict (`B-review.md`) | Recheck verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **B1–B2** (`notes/phase95/Order/`) | ACCEPT (0 / 0 / 0) | **ACCEPT (untouched)** | 0 | 0 | 0 |
| **B3** (`notes/phase95/Order/Effective/`) | REVISE (0 / 1 / 2) | **ACCEPT** | 0 | 0 | 0 |
| **Package B Total** | REVISE (B3 only) | **ACCEPT** | **0** | **0** | **0** |

All prior findings (1 Major, 2 Minor) are cleanly closed with zero regressions. All files in `notes/phase95/Order/Effective/` and `notes/phase95/Order/` are pure LF (0 CR bytes), and all relative links in `notes/phase95/Order/Effective/README.md` resolve to existing files in the repository.

## 2. Independent closure verification of prior findings

### 2.1 Major 1 — Sample precision in §7 unary / value-polynomial-time defeat (**CLOSED**)

- **Locator:** `notes/phase95/Order/Effective/README.md` §7, lines 260–272.
- **Change verified:** Precision updated from `2N+5` bits to `p = 2N(N-1)+5` bits of $x$, with the explicit displayed bound
  `b^i |\hat x - x| <= 2^{2N(N-1)} * 2^{-(2N(N-1)+5)} = 2^{-5} = 1/32`
  for all $2 \le b \le 4^N = 2^{2N}$ and $0 \le i \le N-1$, followed by circular stability giving discrepancy error $\le 1/16$, and updated complexity accounting `N = O(\log(2j))`, `p = O((\log(2j))^2)`, bit length of $b^i$ at most `2N(N-1)+1`, $\mathrm{poly}(\log(2j))$ per candidate, and $\mathrm{poly}(j)$ overall prefix time and space.
- **Independent mathematical verification:**
  1. **Worst-case amplification:** For $2 \le b \le 4^N = 2^{2N}$ and $0 \le i \le N-1$, $b^i \le (2^{2N})^{N-1} = 2^{2N(N-1)}$ (exact equality at $b = 4^N, i = N-1$). Under the §7 precision model ($|\hat x - x| \le 2^{-p}$), $b^i |\hat x - x| \le 2^{2N(N-1) - (2N(N-1)+5)} = 2^{-5} = 1/32$ for every $0 \le i < N$, so circular distance on $\mathbb R/\mathbb Z$ is at most $1/32$ on every sample.
  2. **Threshold soundness:** By §6 circular stability ($|D_N(\hat x; b) - D_N(x; b)| \le 2 \cdot (1/32) = 1/16$), true $D_N(x; b) > 1/2 \implies D_N(\hat x; b) > 7/16 > 3/8$ (no false negatives for $>1/2$ failures), and $D_N(\hat x; b) > 3/8 \implies D_N(x; b) > 5/16 > 1/4$ (no false positives). Both concrete $N=16, b=2^{32}$ counterexamples from `B-review.md` (which relied on $2^{-37}$ permitting $|\hat x - x| > 2^{-481}$) are ruled out at $p = 485$.
  3. **Complexity preservation:** At stage $h \ge 1$, $N = 16\,\mathrm{bitlength}(h)$ satisfies $4^N = 2^{32\,\mathrm{bitlength}(h)} \le (2h)^{32}$. Through output position $j$, stages $h \le j$ satisfy $N = O(\log(2j))$ and $p = 2N(N-1)+5 = O((\log(2j))^2)$ (equivalently $O((\log j)^2)$ for $j \ge 2$). Each $b^i \le 2^{2N(N-1)}$ has binary length at most $2N(N-1)+1$. For a polynomial-time real, obtaining $\hat x$ to $p$ bits, computing $N$ rational samples $\{b^i \hat x\}$, and sorting/evaluating exact extreme discrepancy take $\mathrm{poly}(p, N) = \mathrm{poly}(\log(2j))$ time per candidate. Summing over at most $j (2j)^{32}$ candidates preserves $\mathrm{poly}(j)$ time and space, polynomial output magnitude $b_j \le (2j)^{32}$, and polynomial inverse time in the value of $b$ via the two-slot filler bound $\pi(b) \le 2(b-1)$.
  4. **Zero regressions:** Checked §6 (already uses $(N-1)\lceil\log_2 B\rceil$), §7 finite test costs (already specifies $p + i l_j$), the Decision Table ("Cheaper targets" row and all other rows), and the subsequence rate bound $J_{\rm E}(16m, 1/4) \le 2^m \implies \liminf \le (\log 2)/16 < 1/8 \le I(1/4)$. No contradictions or regressions.

### 2.2 Minor 1 — Explicit transcendence exclusion of rational endpoints of $J_0$ (**CLOSED**)

- **Locator:** `notes/phase95/Order/Effective/README.md` §5, line 206.
- **Change verified:** Added explicit sentence: *"Transcendence excludes the rational endpoints of $J_0$, so $x\in\operatorname{int}(J_0)$ and the plateau cover guarantees termination."*
- **Independent verification:** $J_0$ is a rational compact interval (§4 line 146), $\Phi(x) \le 1$ excludes every real algebraic number (§5 line 204), hence both rational endpoints of $J_0$ are excluded, forcing $x \in \operatorname{int}(J_0)$, which directly triggers the §4 plateau cover (*"Every transcendental interior point lies in some plateau"*) and guarantees finite termination of the $\chi(x) > 1/2$ onset query.

### 2.3 Minor 2 — Exception-based rejection controls and $N=16, b=2^{32}$ precision regression (**CLOSED**)

- **Locator:** `notes/phase95/Order/Effective/verify.py` (lines 13–20, 50–51, 71, 83–96, 177–181, 186–207), `notes/phase95/Order/Effective/expected.txt` (line 5), `notes/phase95/Order/Effective/README.md` §8 (lines 296, 307).
- **Change verified:**
  - Added `reject(reason, action)` helper matching `Order/verify.py`, raising `RuntimeError` if `action()` fails to raise `ValueError(reason)`.
  - Converted all four existing negative controls (`duplicate` via `check_output((2, 2))`, `constant-budget` via `check_rows([q[0]]*rows)`, `repeated-shared-cost` via `check_charge(rows*shared)`, `hard-coded-transfer` via `check_failure(other, 39)`) to exercise the same validator functions via `reject(...)`.
  - Added `audit_precision()` testing $N = 16$, $b = 2^{32} = 4294967296$: confirms $2^{37} < 2 b^{15} = 2^{481}$ (so input error $1/(2 b^{15})$ is admissible at `old = 2*N + 5 = 37` bits), computes exact circular residue distance $1/2$ at $i = 15$, rejects it via `reject("circular error", ...)`, verifies `32 * b**i <= 2**485` for every $0 \le i < 16$ at `bits = 2*N*(N-1) + 5 = 485`, and confirms exact boundary tightness `32 * b**15 == 2**485`.
  - Updated `expected.txt` (502 B) and `README.md` §8 description, byte count, and SHA-256 consistently.

## 3. Confirmation that B1–B2 files are untouched

`git diff 761a4d58ac469d7d67e1a9e6769f039f551c4d99..15a7601de3d8b985c43c06a62e31ee4bc341f135` across `notes/phase95/Order/{README.md,verify.py,expected.txt,.gitattributes}` is completely empty (0 diffs). File inventories and SHA-256 digests match `reviews/phase95/B-review.md` identically:

| File | Bytes | CR | SHA-256 |
| --- | ---: | ---: | --- |
| `notes/phase95/Order/README.md` | 32467 | 0 | `67b4a388b43d68b0cb0eb9d5b1ce6774197da286b52f8b737c4176405817da95` |
| `notes/phase95/Order/verify.py` | 9245 | 0 | `804606271141a61341d9f528031b05e0612296a1e8431536d7348cb1bf846cdf` |
| `notes/phase95/Order/expected.txt` | 473 | 0 | `94a861a004b4bae7438758301748cce670f234e6d30125d102edef2af42eba81` |
| `notes/phase95/Order/.gitattributes` | 19 | 0 | `d60f352d0db1404c70afb4bb8b2ca3fd1c610572aa40720e8a0b7baa7885418c` |

## 4. Independent B3 verifier replay, AST audit, and corruption/mutation tests

Executed on Windows CPython `3.13.13` in fresh isolated scratch directories outside the repository checkout.

- **Audited B3 file digests:**
  - `notes/phase95/Order/Effective/README.md`: `45723` B, 0 CR, SHA-256 `1e9b00410a120df523d77074e90db74df9c4b4c8699621077f39e12d7651ddb3`
  - `notes/phase95/Order/Effective/verify.py`: `7995` B, 0 CR, SHA-256 `8297817cbe042cefbe3216877d20491b74f34a1735fdb90e512f22b64f1a02d4`
  - `notes/phase95/Order/Effective/expected.txt`: `502` B, 0 CR, SHA-256 `f280f65fbc13efc6fd9d7cc3af7003024caddb608320a0776c9c259cf05d2a5a`
  - `notes/phase95/Order/Effective/.gitattributes`: `19` B, 0 CR, SHA-256 `d60f352d0db1404c70afb4bb8b2ca3fd1c610572aa40720e8a0b7baa7885418c`
- **AST audit (`notes/phase95/Order/Effective/verify.py`):** 0 `Assert` nodes, 0 `float`/`complex` constants, 0 `float`/`complex` names, 0 `TrueDiv` (`/`) operators; stdlib-only imports (`itertools.product`, `pathlib.Path`, `sys`).
- **Isolated scratch replays:**
  - `python -I -B verify.py` (alone): exit `0`, empty stderr, `502` B stdout, SHA-256 `f280f65fbc13efc6fd9d7cc3af7003024caddb608320a0776c9c259cf05d2a5a` (byte-identical to `expected.txt`).
  - `python -I -B -O verify.py` (alone): exit `0`, empty stderr, `502` B stdout, identical SHA-256.
  - `python -I -B verify.py --check expected.txt`: exit `0`, empty stderr, `502` B stdout, identical SHA-256.
  - `python -I -B -O verify.py --check expected.txt`: exit `0`, empty stderr, `502` B stdout, identical SHA-256.
- **Deliberate transcript corruptions (both `-I -B` and `-I -B -O`):** flipping the final byte to `!`, flipping a middle bit (byte 200), truncating the final byte, appending a trailing space, and converting LF to CRLF all exited `1` with empty stdout and `transcript mismatch` on stderr.
- **Code-mutation checks in isolated scratch (both `-I -B` and `-I -B -O`):** reverting `bits` to `2*n + 5` (`ValueError: circular error`), passing a valid `(1, 32)` ratio to the precision `reject(...)` (`RuntimeError: accepted mutation: circular error`), dropping duplicate check in `repair` (`ValueError: invalid result`), double-charging `shared` (`ValueError: shared budget`), breaking bit-0 swap in `transduce` (`ValueError: arithmetic control`), and passing a failing score to the trap `reject(...)` (`RuntimeError: accepted mutation: no extreme failure`) all failed immediately with exit `1`.
