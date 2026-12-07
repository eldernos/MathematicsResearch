# R2-Ex-E-Neon review of W2-Ex-E-Recip (Euler reciprocity across dyadic, ternary, and other radices)

Reviewer **R2-Ex-E-Neon**, an independent cross-provider AI adversarial review (`gemini-4-neon` auditing `gpt-6.2-sol`). Audited files (base revision `7e0812e972c416fdc47b9e98d7b6292c8d66d113`, all untracked in the shared workspace):

- [notes/phase54/w2-ex-e-recip-sol.md](w2-ex-e-recip-sol.md) (SHA-256 `0463da438a65e6f9b36d135d34755fb35b25a3035f13a568a1a395d2c7fe58f1`)
- [scripts/phase54_w2_ex_e_sol.py](../../scripts/phase54_w2_ex_e_sol.py) (SHA-256 `c2e58fb83424f97bb212a37d26d97c03a3b701b8c680de534ddf91822130be6f`)
- [notes/phase54/manifests/euler-w2-hail-batch.json](manifests/euler-w2-hail-batch.json) (SHA-256 `c7f2d0e909b61838264649ae0b23e2b55a4c14619b7d23aac588bb802ed251ff`)

I edited only this review file (`notes/phase54/r2-ex-e-review-neon.md`). Per review boundaries, I ran no `git commit`, `git push`, `lake build`, or SSH/Hail jobs.

**Cross-provider AI review is NOT independent human peer review.** Nothing in this review upgrades any evidence label or benchmark status. Finite computations are finite measurements only.

## Verdict

**Accept with minor fixes.**

I found **no Critical and no Major defect**. Every mathematical claim in `w2-ex-e-recip-sol.md` was re-derived from first principles and cross-checked against an independent scratch re-implementation (which extracts only the literal witness data via `ast.literal_eval` and shares zero verification code with `phase54_w2_ex_e_sol.py`). All prime-square refinements in `(31,-9)` ($p = 1069$, full $2p^2 = 2{,}285{,}522$-step brute-force cycle) and across all 386 ternary leaves ($p \in \{5, 7, 11, 19\}$, full $2p^2$-step brute-force cycles) were verified without quadratic acceleration; the large $(7,-41)$ prime $p = 28{,}189{,}921$ was checked with an independent 1-step 4-block recurrence confirming the exact quadratic interpolation identity on block 4 and reproducing prime projection $\{4, 76822\}$ and square projection $\{4\}$. Both normal and `-O` verifier runs reproduce all recorded SHA-256 digests byte-for-byte. Two minor wording/labeling fixes and two nits are listed below.

## Findings

### Critical

None.

### Major

None.

### Minor

- **M1 (§6, line 100 — scope and omitted exponent bound in base-6 / base-10 cancellation argument).** The text writes: *"This lower bound makes the cancellation factor $g$ bounded on any bounded original subsequence. Hence $u=n-O(1)$, so the same 2-adic root at $k=0,\pm1,\pm2$ excludes products one and seven... Divisibility by $\ell^v$ forces both primitive coefficients to be $\ell$-adic units. It follows already that the floor on the reduced $2^u3^v$ sequence is at least $17/2$ and that on the reduced $2^u5^v$ sequence is at least $9/2$."* Two small tightenings are needed:
  1. Explicitly state **$u = n - O(1)$ and $v = n - O(1)$** (boundedness of $g = 2^{n-u}\ell^{n-v}$ yields both; $u \ge 1$ forces even $Q$ and hence odd Padé coordinates against odd reduced numerator $P$, while $v \ge 1$ is needed for divisibility by $\ell^v$).
  2. Qualify *"the reduced $2^u 3^v$ sequence"* / *"the reduced $2^u 5^v$ sequence"* as **the reduced subsequence $Q = 2^u \ell^v$ arising from $q = (2\ell)^n$** (with $u, v = n - O(1)$). Read out of context as an unrestricted $2^u 3^v \to \infty$ statement, a $17/2$ floor is not established (e.g., $u = 0$ is $3^n$, whose established floor is $13/2$). The deduction for $q = 6^n$ and $q = 10^n$ itself is completely sound.
- **M2 (§5, line 90 — evidence label omits §4 finite-certificate dependency).** Section 5 opens with bare **`**Paper proof.**`**, whereas the run caps ($H \le n-2, n-3, n-2$) and all three 3-digit successor laws depend directly on the **Finite certificate** of §4 (the 304/386 ternary leaf cover establishing floors $13/2$, $-19/2$, $29/2$ and the surviving doubled limit rosters). Although line 3 and line 121 state the combined scope accurately, labeling §5 **`**Paper proof** (using the §4 finite certificate)`** (or **`**Paper proof with finite certificate.**`**) keeps section-level evidence labels strictly self-contained.

### Nit

- **N1 (`scripts/phase54_w2_ex_e_sol.py`, lines 896 & 1037 — local name shadowing and odd-`bound` assumption).** At line 896, `for p, power in refinements:` shadows the module-level helper `def power(base, exponent):` inside `replay_stage` (harmless because `power()` is not called in `replay_stage`). At line 1037, `for b in range(2 - bound, bound, 2):` produces odd `b` values only because `bound` is odd (`41`, `31`); asserting `bound % 2 == 1` (or starting at `-(bound - 1) | 1`) would guard against future even bounds.
- **N2 (§3, lines 58 & 64 — threshold connecting late exclusion to full positive-index exclusion for $(31,-9)$).** Section 3 conservatively claims late exclusion plus an empty scan on $1 \le k \le 25$, which is strictly valid. Note that $F_{31,-9}(k) > 31 D_6 - 9 D_5 > 2^{14}$ for all $k \ge 6$ (and odd $k$ have $v_2(F_{31,-9}(k)) = 1$ with $F_{31,-9}(k) \ge 22 > 2$), so the late exclusion ($k > 3$, $N \ge 14$) plus the finite scan actually excludes *every* positive index $k \ge 1$ unconditionally. Mentioning $F_{31,-9}(6) > 2^{14}$ would record this stronger fact explicitly.

## Independent Re-derivations

### 1. Reversed Padé interpolation and 3-adic ratio isometry (§1)

- **Interpolation modulo $|h|$ for all nonzero $h \in \mathbb{Z}$.** Writing the $\ell$-th term of $(-1)^k D_k$ as $(-1)^\ell A(k) B(k) / \ell!$ with $A(k) = \prod_{i=-\ell+1}^0 (k+i)$ and $B(k) = \prod_{i=1}^\ell (k+i)$, both $A(k)/\ell!$ and $B(k+h)/\ell!$ are integers for every $k, h \in \mathbb{Z}$. The telescoping identity
  $$A(k+h)B(k+h) - A(k)B(k) = (A(k+h) - A(k)) B(k+h) + A(k)(B(k+h) - B(k))$$
  divided by $\ell!$ is therefore an integer multiple of $h$ termwise, yielding $D_{k+h} \equiv (-1)^h D_k \pmod{|h|}$ for all $k \in \mathbb{Z}$ and $h \neq 0$, including composite $h$, prime powers $p^e$, and negative/reflected indices. Independently verified on all $2{,}700$ pairs with $-15 \le k \le 34$, $1 \le h \le 54$.
- **3-adic ratio distance.** With $X_j = D_{j+h} D_{j-1} - D_j D_{j+h-1}$, the recurrence gives $X_{j+1} = 4h D_{j+h} D_j - X_j$, and termwise subtraction of $(-1)^{h-1} D_{h-1} - (-1)^h D_h$ gives $X_0 = -D_h - D_{h-1} = 2h\eta S_h$ with $\eta = (-1)^h$. When $3 \mid h$, every $\ell \ge 3$ term of $S_h$ contains $h+3$ and vanishes mod 3, while $\ell = 0,1,2$ give $0! + 1! + 2! = 4 \equiv 1 \pmod 3$. Since $D_j \bmod 3 = (1,1,1,-1,-1,-1)$ has period 6, $D_{j+h} D_j \equiv \eta \pmod 3$, so $X_j/h \equiv 2\eta \pmod 3$ propagates in both directions and $v_3(R_k - R_j) = v_3(k - j)$ whenever $k \equiv j \pmod 3$. Independently checked on $870$ pairs ($-15 \le j < k \le 59$). Confirmed Lean references in [NormalityChecker/ComplementaryRadixBounds.lean](../../NormalityChecker/ComplementaryRadixBounds.lean#L1396-L1532) (`private def padeCrossThree` at L1396, `private theorem pade_three_factor` at L1435, `pade_valuation_three_add`/`sub` at L1473–1531, `euler_smooth23_floor_five_halves` at L2089) and [docs/atlas/barriers.toml](../../docs/atlas/barriers.toml#L3895) (`BA-242`).

### 2. Moving Jacobi symbol and exact square acceleration (§2)

- **Moving symbol soundness.** For $F(k) = c B^N$ ($B \in \{2,3\}$, $c \in \{1,2,4\}$) and $k > r$, stripping $2^{v_2(k-r)}$ (and $3^{v_3(k-r)}$ when $B = 3$) produces $w > 0$ coprime to $2$ (resp. $6$) with $F(k) \equiv (-1)^{k-r} F(r) = G \pmod w$, hence $\gcd(G, w) = 1$ (including at primes dividing $G$ to even multiplicity, which the verifier explicitly checks via `(x - r) % p != 0` over all non-support prime factors of $G$). Requiring `stripped * (24 if 3 in support else 8) | index_period` ensures $w$ is fixed modulo $8$ (dyadic) or $24$ (ternary), making every Jacobi symbol in $(G/w)_J = (c/w)_J (B/w)_J^N$ invariant across the CRT residue class. My independent verifier explicitly checked shift invariance under $k_{\mathrm{rep}} \mapsto k_{\mathrm{rep}} + m$ on every evaluated tuple.
- **Exact square acceleration.** For odd prime $p$, the length-$p$ transfer matrix $L_p(k)$ has $\det L_p(k) = (-1)^p = -1$ and sends the nonzero vector $V(k) = (D_k, D_{k-1})^T \pmod p$ (nonzero since $\gcd(D_k, D_{k-1}) = 1$) to $-V(k) \pmod p$. Its eigenvalues over $\mathbb{F}_p$ are therefore $-1$ and $+1$ (distinct for odd $p$), so $M_0 = L_p(k+p) L_p(k) \equiv L_p(k)^2 \equiv I \pmod p$. Because $T(k+2pj+i) = T(k+i) + 8pj E_{11}$, expanding modulo $p^2$ gives $M_j \equiv M_0 + jpA \pmod{p^2}$, and since $V_j \equiv V_0 \pmod p$, telescoping $V_{j+1} - V_j = (M_j - I)V_j \equiv (M_0 - I + jpA)V_0 \pmod{p^2}$ yields
  $$V_j \equiv V_0 + j(M_0 - I)V_0 + \binom{j}{2} p A V_0 \pmod{p^2}.$$
  Setting $j = p$ confirms period dividing $2p^2$ (since $p \mid \binom{p}{2}$ for odd $p$). In `square_column`, $f_0, f_1, f_2$ share the same residue mod $p$, so all integer divisions `// p` are exact, and checking quadratic solvability over $\mathbb{F}_p$ (discriminant `jacobi >= 0` when $Q \neq 0$; `L != 0 or C == 0` when $Q = 0$) is exact.

### 3. Dyadic elimination of $(31,-9)$, $(7,-41)$ lifts, and global floor $287/2$ (§3)

- **Completeness below $287$.** Wave I (audited by `R1-E-Opus`) closed all admissible odd-numerator branches through product $289$ except $(31,-9)$ ($k \equiv 1382 \bmod 4096$, $N \equiv 5 \bmod 110880$, limit $+279/2$) and $(7,-41)$ ($k \equiv 3076 \bmod 4096$, $N \equiv 12 \bmod 110880$, limit $+287/2$). Even-numerator cancellation scales the reduced floor by $4^v \ge 4$ to $\ge 558$ (and $\ge 574$ after closing $(31,-9)$). No admissible branch with $|ab| < 287$ can be missed.
- **Closure of $(31,-9)$.** Independently replayed all 4 stages from $N \equiv 5 \bmod 110880$:
  1. Factor-89 lift ($9{,}868{,}320$) leaves $\{5\}$.
  2. Factor-1069 lift ($10{,}549{,}234{,}080$, divisible by $\phi(1069^2) = 1068 \cdot 1069$) leaves $\{5, 4{,}539{,}427{,}205\}$.
  3. Fixed modulus $538{,}777$ eliminates $4{,}539{,}427{,}205$, leaving $\{5\}$.
  4. At $r = 3$: $F_{31,-9}(3) = 31 \cdot 71 - 9 \cdot 7 = 2138 = 2 \cdot 1069$, so $G = -2 \cdot 1069$ and $w = k - 3 \equiv 1379 \equiv 3 \pmod 8$. Full brute-force enumeration of $2 \cdot 1069^2 = 2{,}285{,}522$ steps mod $1069^2$ (no quadratic acceleration) gives prime projection $\{612, 1067\}$ and square projection $\{1067\}$. At $k \equiv 1067 \equiv -2 \pmod{1069}$, $w \equiv -5 \pmod{1069}$, and $(-5/1069) = (+1)(1069/5) = (4/5) = +1$. Thus $(G/w)_J = (-1)(-1)(+1) = +1 \neq -1 = (2/w)_J^N$ for odd $N$, excluding all $k > 3$ with $N \ge 14$. Reflected seed $F_{31,-9}(-2) = 32$ is preserved (since $-2 < 3$), and no positive-index hit occurs on $1 \le k \le 29$.
- **Narrowed $(7,-41)$ and floors.** Fixed lifts by $19$ and $281$ leave $N \equiv 12 \bmod 591{,}988{,}320$. At $r = 7$, $F_{7,-41}(7) = 2 \cdot 28{,}189{,}921$, $p = 28{,}189{,}921 \equiv 1 \pmod{12}$ is prime, $\operatorname{ord}_p(2) = 3{,}523{,}740 \mid 591{,}988{,}320$, and $591{,}988{,}320 \cdot p = 16{,}688{,}103{,}973{,}722{,}720$. An independent 1-step 4-block check at $p = 28{,}189{,}921$ confirms prime projection $\{4, 76822\}$, square projection $\{4\}$, and exact vanishing of the 4th-block third finite difference $f_3 - 3f_2 + 3f_1 - f_0 \equiv 0 \pmod{p^2}$. On $\{4\}$, $w = k - 7 \equiv 5 \pmod 8$ and $w \equiv -3 \pmod p$, giving $(-3/p) = +1$, $(G/w)_J = (+1)(-1)(+1) = -1 \neq +1 = (2/w)_J^N$ for even $N$, excluding $N \equiv 12 \bmod 16{,}688{,}103{,}973{,}722{,}720$ (i.e. $n \equiv 11$). Hence the global and rounding-down floors are $287/2$, the rounding-up floor remains $297/2$, and the global floor off $n \equiv 11 \bmod 591{,}988{,}320$ (and on the excluded subclass) is $295/2$.

### 4. Ternary floors $13/2$ at $q = 3^n$ and $29/2$ at $q = 2\cdot 3^n$ (§4)

I checked every branch admissibility condition and every possible cancellation:

- **Numerator cancellation by $3$.** If $p = 3^v P$, $q = 3^v Q$ ($v \ge 1$, $3 \nmid P$), then $Y(q) = 9^v Y(Q)$ with $Q \to \infty$ on bounded subsequences. By kernel-verified `euler_smooth23_floor_five_halves` ($s = 1$), $|Y(q)| \ge 9(5/2) = 45/2 > 37/2$, excluding cancellation by $3$ from all tested ranges (and once the negative endpoint floor $19/2$ is proved, from $[-27, 0]$ as well since $9(19/2) = 171/2 > 27$).
- **Numerator cancellation by $2$ at $q = 2\cdot 3^n$.** If $2 \mid p$, writing $p = 2P$, $Q = 3^n$ gives $Y(2\cdot 3^n) = 4 Y(3^n)$, scaling the endpoint floor $13/2$ to $26 = 52/2 > 37/2 > 29/2$. Thus $29/2$ holds globally for all nearest integers to $2\cdot 3^n e$, not only odd numerators.
- **Relative primality & even-even vs. odd-odd split.** For uncancelled $q = 3^n$ ($3 \nmid p$), $g = \gcd(a, b)$ divides $\gcd(2 \cdot 3^n, 2p) = 2$, so $g \in \{1, 2\}$.
  - Even $p$ gives odd-odd $(a, b)$ with $\gcd(a,b) = 1$, $3 \nmid ab$, $a > 0$, $|ab| \ge 5$, target $2\cdot 3^n$ (`c = 2`), and $\sigma ab \equiv 1 \pmod 4$.
  - Odd $p$ gives even-even $(a, b) = (2A, 2B)$ with $\gcd(A, B) = 1$, $A + B \equiv 1 \pmod 2$ (opposite parity since $A D_k + B D_{k-1} = 3^n$ is odd), $3 \nmid AB$, $A > 0$, target $3^n$ (`c = 1`), and original doubled signed limit $4\sigma AB$ (always a multiple of $8$ not divisible by $3$). The tested bound $16$ covers $|AB| \in \{2, 4\}$ (doubled magnitudes $8, 16$); the next possible even-even magnitude is $4 \cdot 8 = 32 > 25$.
  - For uncancelled $q = 2\cdot 3^n$ ($\gcd(p, 6) = 1$), $p + q$ is odd, so $a, b$ are always odd (even-even cannot occur!), $\gcd(a, b) = 1$, $3 \nmid ab$, $a > 0$, $|ab| \ge 5$, target $4\cdot 3^n$ (`c = 4`), and $\sigma ab \equiv 3 \pmod 8$.
- **Complete independent replay of all 386 leaves.** My independent enumerator generated $8 + 32 + 52 = 92$ primitive pairs for `c = 1, 2, 4` through bounds $16, 25, 37$, yielding $1{,}856$ admissible classes mod $1728 = 27 \cdot 64$ (using exact periodicity $F_{a,b}(k + 64) \equiv F_{a,b}(k) \pmod{64}$ and $F_{a,b}(k + 27) \equiv -F_{a,b}(k) \pmod{27}$ from §1). Every one of the $1{,}856$ classes is covered by a unique leaf in `TERNARY`, with zero overlaps and zero unused leaves. Replaying all 304 closed leaves in both forward and reverse stage orders with full brute-force $2p^2$ cycles passes identically, leaving 82 open leaves whose doubled signed limits are exactly:
  - `c = 1` ($\le 16$): $\{+16\}$ (10 leaves: `(1,-4)` and `(4,-1)`).
  - `c = 2` ($\le 25$): $\{+13, +17, -19, -23\}$ (36 leaves: `(1,13)`, `(1,-17)`, `(19,-1)`, `(23,1)`).
  - `c = 4` ($\le 37$): $\{-29, +35, -37\}$ (36 leaves: `(1,29)`, `(1,-35)`, `(1,35)`, `(5,7)`, `(37,-1)`).
  No smaller branch is missed below $13/2$ (endpoint global), $19/2$ (endpoint negative), or $29/2$ (middle global).

### 5. Ternary run caps and 3-digit successors (§5)

With $t = \{3^{n+H} e\} \in (0, 1)$:

- **Zeros:** $x_n = 3^{-H} t < 1/2$, so $Y(3^n) = 3^{n-H} t \in (0, 3^{n-H})$. Floor $13/2 > 3$ forces $H \le n - 2$ eventually. At $H = n - 2$, $2 Y = 18 t \in (0, 18)$. Positive doubled limits in $[0, 18]$ are $\{13, 16, 17\}$ ($18$ is excluded since $3 \mid 18$ and cancelled floor is $\ge 45/2$), so $t$ approaches $\{13/18, 8/9, 17/18\}$. Multiplying by $27$ gives $19.5 \in (19, 20)$ (`201`, interior), $24$ (exact boundary between `212` and `220`), and $25.5 \in (25, 26)$ (`221`, interior) $\implies$ **`{201, 212, 220, 221}`**.
- **Ones:** $x_n = \frac{1}{2} + 3^{-H}(t - \frac{1}{2})$, so with odd $p = 2\lfloor 3^n e \rfloor + 1$ (unique nearest integer to $2\cdot 3^n e$ for $H \ge 1$), $Y(2\cdot 3^n) = 4 \cdot 3^{n-H}(t - \frac{1}{2})$ with $|Y| < 2 \cdot 3^{n-H}$. Floor $29/2 > 6$ forces $H \le n - 2$ eventually. At $H = n - 2$, $2 Y = 72(t - \frac{1}{2}) \in (-36, 36)$. Cancellation by $2$ is impossible ($p$ odd); cancellation by $3$ has doubled floor $\ge 45 > 36$; uncancelled doubled limits through magnitude $37$ are $\{-37, -29, +35\}$, of which only $-29$ and $+35$ lie in $[-36, 36]$ ($\pm 36$ are impossible since $2, 3 \mid 36$). Solving gives $t \in \{7/72, 71/72\}$. Multiplying by $27$ gives $21/8 = 2.625 \in (2, 3)$ (**`002`**, strictly interior) and $213/8 = 26.625 \in (26, 27)$ (**`222`**, strictly interior).
- **Twos:** $x_n = 1 - 3^{-H}(1 - t) > 1/2$, so $Y(3^n) = -3^{n-H}(1 - t) \in (-3^{n-H}, 0)$. Negative endpoint floor $19/2 > 9$ forces $H \le n - 3$ eventually. At $H = n - 3$, $P = -2Y = 54(1 - t) \in (0, 54)$. Cancelled floor is $\ge 9(19/2) > 27$ (doubled $> 54$). Odd negative limits $\le 25$ are $19, 23$; odd limits $25 < P < 54$ with $P \equiv 3 \bmod 4$, $3 \nmid P$ are $31, 35, 43, 47$; even-even limits ($8 \mid P$, $3 \nmid P$, $> 16$ since $-8, -16$ were closed) are $32, 40$. Computing $27 t = 27 - P/2$ for $P \in \{19, 23, 31, 32, 35, 40, 43, 47\}$ yields $17.5$ (`122`), $15.5$ (`120`), $11.5$ (`102`), $11$ (boundary `101`/`102`), $9.5$ (`100`), $7$ (boundary `020`/`021`), $5.5$ (`012`), $3.5$ (`010`) $\implies$ **`{010, 012, 020, 021, 100, 101, 102, 120, 122}`**. All 9 cylinders match exactly.

### 6. Base-5 ($3/2$), Base-6 ($41/2$), and Base-10 ($31/2$) floors (§6)

- **Base 5:** $D_j \bmod 5 = (1, 1, 2, 1, 1)$ negating on $j \mapsto j + 5$, so $5 \nmid D_j$ for all $j$. For $5 \mid h$, $S_h \equiv 0!+1!+2!+3!+4! = 34 \equiv 4 \pmod 5$, and $Z_j = X_j / (h\eta) \bmod 5$ cycles $(3, 1, 3, 3, 1)$ (never $0$), proving $v_5(R_k - R_j) = v_5(k - j)$ on each class mod 5 (checked on $510$ pairs). Since $R_k \bmod 5 = (4, 1, 2, 3, 1)$ and $R_0 = -1, R_{\pm 1} = 1$, product-one forms have $v_5(D_k \pm D_{k-1}) \le \log_5(k + 1) = O(\log n)$, while $D_k / 4 \le 5^n$ forces $k = O(n)$. Since $5 \nmid D_j$, both lattice coordinates are nonzero for large $q = 5^n$ (regardless of numerator parity or 5-divisibility) and share parity, so $|ab| \neq 2$ and $|ab| \ge 3$, proving $\liminf 5^n \|5^n e\| \ge 3/2$.
- **Base 6 and Base 10:** Let $\ell \in \{3, 5\}$, $q = (2\ell)^n$, $g = \gcd(p_n, q) = 2^{n-u}\ell^{n-v}$, $Q = 2^u \ell^v$, $P = p_n / g$ ($\gcd(P, 2\ell) = 1$). Because $\gcd(D_j, 30) = 1$ for all $j$, $Q \to \infty$ gives nonzero coordinates and reduced floor $\ge 1/2$, forcing $g \le 2\sqrt{U}$ on bounded subsequences, hence $u = n - O_U(1)$ and $v = n - O_U(1)$. Thus eventually $u \ge 2$ (even $Q$, odd $P$, so odd primitive coordinates with $\sigma ab \equiv -1 \pmod 8$), $v \ge 1$ (so $\ell \nmid ab$), and $u + 1 = n - O_U(1) \gg \log_2(k + 2)$ excludes products $1$ and $7$. Along this reduced subsequence, the minimum admissible $|ab|$ is $17$ for $\ell = 3$ and $9$ for $\ell = 5$; any cancellation ($g \ge 2$, $g^2 \ge 4$) therefore gives scaled error $\ge 34$ (base 6) and $\ge 18$ (base 10), strictly above $41/2$ and $31/2$. On uncancelled $q = 6^n$ below $41$, only products $17, 23, 25, 31$ survive ($8$ ordered primitive even-branch pairs; odd branch needs $64 \mid a + b$, impossible for $9 \le |ab| < 41$). On uncancelled $q = 10^n$ below $31$, only $9, 17, 23$ survive ($6$ pairs). All 14 pairs were independently enumerated and excluded at period $110{,}880$.

### 7. Manifest audit (`notes/phase54/manifests/euler-w2-hail-batch.json`)

All numerical claims in the prepared Hail manifest were independently verified:

- `verifier_sha256` matches `scripts/phase54_w2_ex_e_sol.py`.
- Anchor $r = 9$ for $(7,-41)$: $F_{7,-41}(9) = 61{,}562{,}278{,}014 = 2 \cdot 3 \cdot 173 \cdot 59{,}308{,}553$, with $59{,}308{,}553$ prime, $\operatorname{ord}_{59308553}(2) = 14{,}827{,}138$, and $\operatorname{lcm}(591{,}988{,}320, 14{,}827{,}138) / 591{,}988{,}320 = 7{,}413{,}569 = 173 \cdot 42{,}853$.
- Anchor $r = 7$ for $(7,-41)$: all 7 `candidate_auxiliary_primes` (`620178263`, `845697631`, `1014837157`, `1353116209`, `1691395261`, `2029674313`, `3157271153`) are prime, satisfy $28{,}189{,}921 \mid (q - 1)$, and have $\operatorname{ord}_q(2) \mid 16{,}688{,}103{,}973{,}722{,}720$.
- Ternary followup for $(1, 13)$: $F_{1,13}(3) = 162 = 2 \cdot 3^4$; $|F_{1,13}(4)| = 1924 = 2^2 \cdot 13 \cdot 37$ (support `[2, 13, 37]`); $|F_{1,13}(-9)| = 138{,}408{,}517{,}806 = 2 \cdot 3 \cdot 13 \cdot 17 \cdot 409 \cdot 255{,}209$ (support `[2, 3, 13, 17, 409, 255209]`).
- Status is honestly marked `"prepared"` with `"This file records no Hail execution."`

## Independent Script Audit (AST & Witness-Independence)

- **AST audit.** Independent AST walk of `scripts/phase54_w2_ex_e_sol.py` confirmed: zero `ast.Assert`, zero `ast.Div`, zero `float`/`complex` literals or names, zero `**` operators (`[]`), all 8 `pow(...)` calls are 3-argument modular powers/inverses, and the single `Fraction(x, y)` call (line 1113) takes exact integer arguments. Only standard-library exact modules are imported (`ast`, `functools.cache`, `fractions.Fraction`, `itertools.product`, `math.{gcd,isqrt,lcm,prod}`, `pathlib.Path`, `sys`). All verification checks raise `ValueError` via `require()`, so `-O` cannot strip them.
- **Witness-independence & search-order independence.** Every stage in `DYADIC`, `SECOND_DYADIC`, `TERNARY`, and `OTHER_RADICES` stores explicit `(old_period, seeds, new_period, fixed, anchors, refinements, expected)` tuples; candidates are rebuilt unconditionally from `(old_period, seeds, new_period)`, fixed-column intersections and existential anchor joins are order-independent, and `compose` checks dependency closure in both forward and reverse record orders. My independent re-implementation verified every stage from literal witness tuples alone without sharing code or relying on search order.

## Verification Replay Receipt

Windows 11 AMD64, CPython 3.13.13, repository root `C:\Users\chaos\MathematicsResearch`, 2026-12-07.

| Check | Result |
|---|---|
| `python -I -B scripts/phase54_w2_ex_e_sol.py` | exit 0 |
| `python -I -B -O scripts/phase54_w2_ex_e_sol.py` | exit 0 |
| Combined runtime (both runs sequentially) | 2m 18s |
| Stdout (normal & `-O`) | 486 bytes, LF only (`CR` absent), byte-identical |
| Stdout SHA-256 (normal & `-O`) | `eac65e3ec2bce4cba901e96b514e666ef964a3d73159ab0aee03538784940919` (matches note) |
| Stderr SHA-256 (normal & `-O`) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty, matches note) |
| Script SHA-256 before & after both runs | `c2e58fb83424f97bb212a37d26d97c03a3b701b8c680de534ddf91822130be6f` (matches note & manifest) |
| Independent scratch audit script (`audit_w2_ex_e.py`) | exit 0 (1m 50s): AST audit 0 issues; 2,700 interpolation pairs, 870 3-adic & 510 5-adic ratio pairs; 386/386 ternary leaves (304 closed, 82 open, 1,856 mod-1728 classes, full brute-force $2p^2$ cycles); 14/14 base-6/base-10 branches; `(31,-9)` full brute-force $2\cdot 1069^2$ closure; `(7,-41)` independent 1-step 4-block check at $p = 28{,}189{,}921$; full manifest audit |

## Evidence Labels Audit

| Result / Section | Claimed Label | Audit Assessment |
|---|---|---|
| §1 2-adic distances, 3-adic adjacent valuations, $5/2$ smooth floor | `Kernel-verified` | Accurate (verified statements in `ComplementaryRadixBounds.lean`). |
| §1 3-adic ratio isometry; §4 smooth lattice reduction | `Lean-supported paper proof` | Accurate (`pade_three_factor` is `private` in Lean, explicitly noted in §7). |
| §2 Jacobi reciprocity & supplementary laws | `External input` | Accurate. |
| §2 moving symbol & exact square acceleration | `Paper proof` | Accurate. |
| §3 `(31,-9)` closure, `(7,-41)` lifts & seed-class square exclusion; §4 304/386 ternary cover; §6 14 base-6/10 exclusions | `Finite certificate` | Accurate. |
| §3 dyadic floors ($287/2$, $297/2$, $295/2$); §4 ternary floors ($13/2$, $-19/2$, $29/2$); §6 base-5 ($3/2$), base-6 ($41/2$), base-10 ($31/2$) | `Paper proof` (+ finite certificates) | Accurate, modulo M1 (base-6/10 reduced-sequence wording). |
| §5 ternary run caps and 3-digit successors | `Paper proof` | Should note §4 finite-certificate dependency (M2). |
| Infinitude / attainment of $(7,-41)$, $(1,13)$, and maximal run boundaries | `Open` | Accurate. |
| Manifest `euler-w2-hail-batch.json` | Prepared (no Hail run) | Accurate. |

No benchmark status change is warranted by this review. **Cross-provider AI review is not independent human peer review.**
