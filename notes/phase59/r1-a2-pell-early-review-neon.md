# R1-A2 · Phase 59 Wave I Moving-Cut Pell Review (Neon)

**Reviewer:** `R1-A2-PellEarly-Neon` (Gemini 4 Neon, xhigh), cross-provider skeptical review of `W1-A2-PellEarlyVisit`.
**Audited files:** [w1-a2-pell-early-astra.md](w1-a2-pell-early-astra.md), [phase59_w1_a2_pell_astra.py](../../scripts/phase59_w1_a2_pell_astra.py). Neither audited file was edited and no commits were made.
**Cross-checked references:** [Phase 58 A2 note](../phase58/w1-a2-pell-convergents-astra.md), [Phase 58 Hail note](../phase58/w1-hail-engine-sol.md), [Phase 58 Wave II AC note](../phase58/w2-ex-ternary-ac-sol.md), [Phase 58 Hail manifest](../phase58/manifests/p58-ternary-pell-results.json), and occurrence row [OB-02](../../docs/benchmarks/occurrence-benchmarks.toml#L35) (read-only; unchanged).
**Replay host:** Windows x86-64, CPython 3.13.13 (local; no WSL).

> Cross-provider AI review is not independent human peer review.

## Verdict

**Accept.**

No `Critical`, `Major`, or `Minor` defects were found. All paper-proof derivations—CRT sign lifting, exact 3-adic valuation $v_3(Q_{2k})$, the moving-cut lifts (1), the irrationality bound (2), boundary-free common-cell and trit agreement, the infinite family via lower convergents of $\log_3\alpha$, the restriction inside the Phase 58 avoiding cover $\le 2R(79/81)^j$, and the Wave II handoff to A1—re-derive cleanly from scratch. Every floor and carry boundary is rigorously guarded by strict interior containment inside open grid cells. Both isolated Python execution modes match the printed 1,016-byte stdout and SHA-256 digests byte for byte, the independent AST audit passes cleanly, and exact integer square roots confirm cut 710 (`201` in $\sqrt2$, `102` in $\sqrt8$) as well as all 18 family members through $k=16000$, the two high-depth four-trit rows, and both adverse controls (`1` and `2889/1292`). Evidence labels are strictly separated and `OB-02` remains `Open`.

### Classified Findings

| # | Severity | Location | Finding |
| --- | --- | --- | --- |
| 1 | Nit | [w1-a2-pell-early-astra.md](w1-a2-pell-early-astra.md#L82), Wave II Handoff | At simultaneous equality $z=19/27+1/2187$ and $E=1/2187$, the compact-core endpoints yield $z-E=19/27$ rather than the strict finite-certificate test $19/27<z-E$ in the preceding sentence. The actual irrational tail $u$ still lies strictly in $(19/27,13/18)$ because $E$ strictly bounds the true error $h/(Q\alpha^{2k})$ (line 80) and $u$ is irrational; the verifier tests strict `row.error < F(1, 2187)` on line 206. |
| 2 | Nit | [w1-a2-pell-early-astra.md](w1-a2-pell-early-astra.md#L69-L73), Phase 58 cover block | Line 69 establishes $3^{m+H-1}\le hR/3<Q^{3/2}$ throughout $m,\ldots,m+H-1$. Converting a rational hit in $[11/81,13/81)\subset J_5$ via the Phase 58 error margin $E\le 1/128$ uses $3^{m+H-1}/(Q\alpha^{2k})<1/(4\sqrt Q)\le 1/128$, i.e. $Q\ge 1024$. This holds automatically for every $k\ge 3$ in field 5 (hence all selected family members, since $20T\le q\implies k\ge 4,\ Q\ge 23184$), and for the first $f$ blocks the common-cell theorem directly places $u\in(11/81,13/81)\subset J_5$ without $E\le 1/128$; mentioning $Q\ge 1024$ would make the transfer self-contained. |
| 3 | Nit | [w1-a2-pell-early-astra.md](w1-a2-pell-early-astra.md#L19), [line 74](w1-a2-pell-early-astra.md#L74) | When $4\mid 2k$, $k$ is even and $3^{v_3(2k)}=3^{v_3(k)}$ is an odd divisor of $k$, so $3^{v_3(2k)}\le k/2$ and $3^v\le \tfrac92 k$ ($d=5$) or $\tfrac32 k$ ($d=2$), giving $R/T\ge 4q/27$. The printed bounds $3^v\le 18k$ and $R/T\ge q/27$ are valid as stated and only looser by a harmless factor of 4. |
| 4 | Nit | [phase59_w1_a2_pell_astra.py](../../scripts/phase59_w1_a2_pell_astra.py#L16-L24), `audit_source` | The embedded AST audit rejects `ast.Div`, `ast.Assert`, and `float`/`complex` names, attributes, and constants, but does not explicitly inspect `ast.Pow` for negative exponents or 2-argument `pow(a, -b)` (which evaluate to `float` in Python without naming `float`). An independent check of all 33 `ast.Pow` expressions and all `pow(...)` calls confirms every `**` exponent is a nonnegative integer and every `pow` call is 3-argument modular `pow(a, e, mod)` returning `int`. |

---

## 1. Independent Exact Verifier Replay & AST Audit

### Dual-Mode Local Execution

Both required commands were executed locally on Windows x86-64 (CPython 3.13.13):

```sh
python -I -B scripts/phase59_w1_a2_pell_astra.py
python -I -B -O scripts/phase59_w1_a2_pell_astra.py
```

| Check | Result | Expected (Note) | Status |
| --- | --- | --- | --- |
| Exit code (`-I -B` / `-I -B -O`) | `0` / `0` | `0` / `0` | Match |
| Stderr length (`-I -B` / `-I -B -O`) | `0` B / `0` B | empty | Match |
| Stdout length & line endings | `1016` B / `1016` B, ASCII LF (no CRLF) | `1,016` B, ASCII LF | Match |
| Byte-identical stdout across modes | `True` | identical | Match |
| Script SHA-256 (`12,426` B, LF) | `adca0f7860039926ea46fe408e3f4480db4a76c4ce20ca74cbb275fb0fea8db3` | `adca0f7860039926ea46fe408e3f4480db4a76c4ce20ca74cbb275fb0fea8db3` | Exact match |
| Stdout SHA-256 (`-I -B`) | `d00cb94a4bb44c094bd9331d1be111223304933b5b31a4803421de6d14a13032` | `d00cb94a4bb44c094bd9331d1be111223304933b5b31a4803421de6d14a13032` | Exact match |
| Stdout SHA-256 (`-I -B -O`) | `d00cb94a4bb44c094bd9331d1be111223304933b5b31a4803421de6d14a13032` | `d00cb94a4bb44c094bd9331d1be111223304933b5b31a4803421de6d14a13032` | Exact match |

### Independent AST Walk

An independent `ast.walk` over the raw bytes of `scripts/phase59_w1_a2_pell_astra.py` verified:
- **Zero** `ast.Div` nodes (including augmented `/=`), **zero** `ast.Assert` nodes.
- **Zero** `float`, `complex`, `eval`, or `exec` identifiers, attributes, or constant literals.
- Imports restricted solely to `ast`, `fractions.Fraction`, `functools.lru_cache`, `math.isqrt`, `pathlib.Path`, `sys`.
- All 33 `ast.Pow` expressions use provably nonnegative integer exponents (including `4*j - 1 >= 3` guarded by `j > 0` on line 185), and every `pow(...)` call uses the 3-argument modular form.
- `ilog(n, base)` (lines 47–55) maintains `base**lo <= n < base**hi` for all `n >= 1`, `base >= 2`, and `ilog(10*t - 1, 81) + 1` equals $\lceil\log_{81}(10T)\rceil$ for every $T \ge 1$.
- `radical_floor(d, multiplier)` (lines 58–60) returns `isqrt(d*m^2)` for $m \ge 0$ and `-isqrt(d*m^2) - 1` for $m < 0$, which is exact for irrational $m\sqrt d$ ($d \in \{2,5\}, m \ne 0$).

### Independent Exact Check of Cut 710 and Key Witness Rows

Without importing or reusing any function from the audited script (using independent $2\times 2$ matrix exponentiation and `math.isqrt`):

- **Cut $m=710$ ($d=2,\ k=885,\ s=1770$):**
  - $\lfloor 3^{713}\sqrt2\rfloor - 27\lfloor 3^{710}\sqrt2\rfloor = 19 = \mathtt{201}_3$.
  - $\lfloor 3^{713}\sqrt8\rfloor - 27\lfloor 3^{710}\sqrt8\rfloor = 11 = \mathtt{102}_3$.
  - Exact squared-integer checks confirm $(27\lfloor 3^{710}\sqrt2\rfloor + 19)^2 < 2(27\cdot 3^{710})^2$ and $2(18\cdot 3^{710})^2 < (18\lfloor 3^{710}\sqrt2\rfloor + 13)^2$, so $u=\{3^{710}\sqrt2\}\in(19/27,13/18)=J_2$.
  - At this anchor $v_3(Q)=0$, $B=\lfloor\sqrt{q/(20T)}\rfloor=4$, $D_{\max}=\lfloor\sqrt{q/(10T)}\rfloor=6$, $z-19/27\approx 5.89\times 10^{-4} > 1/2187 > E$, $13/18-z\approx 1.79\times 10^{-2}$, and $\lfloor 54w\rfloor=\lfloor 54z\rfloor=\lfloor 54u\rfloor=38$.
- **Exhaustive $1\le k\le 16000$ census:** Independently reproduced all 9 qualifying pairs $(k,m,B)$ for $d=2$ (`5, 91, 177, 354, 531, 708, 885, 1062, 6281`) and all 9 for $d=5$ (`86, 121, 242, 363, 484, 2092, 6155, 10218, 14281`).
- **Field-5 aligned escape ($k=363,\ s=726,\ m=477+8=485$):** $v_3(Q_{726})=0$, $h_0<2P<3h_0$ at $m=477$, and at offset $8=4\cdot 2$ ($m=485$) both $\lfloor 81z\rfloor=\lfloor 81u\rfloor=12\in\{11,12\}$, $E_8\le 1/128$, and the exact square residue lies in $[4/81,1/2]$ ($\approx 0.32205$).
- **Cover-parameter check ($d=5,\ k=14281,\ m=18766$):** $v=0$, $j=9382$, $\ell=4690$, $D_{\max}=43$ (certified ternary grid $27$), with $\lfloor 27z\rfloor=\lfloor 27u\rfloor=\lfloor 27w\rfloor=3$ (`010`) versus unit seed $\lfloor 27h/Q\rfloor=0$ (`000`).
- **High-depth four-trit rows:**
  - $d=5,\ k=373277,\ s=746554,\ m=490506$: $h<2P<3h$, $kT\le 3P$ is `True`, $D_{\max}=88$, $B=62$, $\lfloor 81z\rfloor=\lfloor 81u\rfloor=\lfloor 81w\rfloor=24=\mathtt{0220}_3$, unit seed gives `0` (`0000`).
  - $d=2,\ k=439665,\ s=879330,\ m=352726$: $h<2P<3h$, $kT\le 3P$ is `False`, $D_{\max}=91$, $B=64$, $\lfloor 81z\rfloor=\lfloor 81u\rfloor=\lfloor 81w\rfloor=55=\mathtt{2001}_3$, unit seed gives `0` (`0000`).

---

## 2. Mathematical Audit & Re-Derivation

### 2.1 Opposite CRT Signs, Multiplier Displacements, and $v_3(Q_{2k})$

For $d\in\{2,5\}$, $\alpha=\lfloor\sqrt d\rfloor+\sqrt d$ has norm $-1$, so $\alpha^k=P+qx$ obeys $P^2-dq^2=\sigma=(-1)^k$. Squaring gives $Q=2Pq$ and $p=P^2+dq^2=2P^2-\sigma=2dq^2+\sigma$, hence $p\equiv-\sigma\pmod{2P}$ and $p\equiv\sigma\pmod{2q}$. Since $\gcd(P,q)=1$, $\gcd(2P,2q)=2$, $\mathrm{lcm}(2P,2q)=Q$, and $-\sigma\equiv\sigma\pmod 2$, the two classes determine $p\bmod Q$ uniquely. For $P>1$, setting $r=[-\sigma q^{-1}]_P\in\{1,\ldots,P-1\}$ gives $L=\sigma+2qr\in[1,Q-1]$ satisfying $L\equiv\sigma\pmod{2q}$ and $L\equiv\sigma-2\sigma=-\sigma\pmod{2P}$ (exact canonical residue). Adding $2P$ to the multiplier shifts $hp/Q$ by $2Pp/Q=p/q=2dq+\sigma/q\equiv\sigma/q\pmod 1$; adding $2q$ shifts it by $2qp/Q=p/P=2P-\sigma/P\equiv-\sigma/P\pmod 1$. Reversing both CRT signs replaces $p$ by $p'$ with $p+p'\equiv 0\pmod{2P,2q}$, hence $p'\equiv -p\pmod Q$, reflecting $z\mapsto 1-z$ (used in line 89 and script line 206).

For $v=v_3(Q_s)$: $x^2-d\equiv x^2+1\pmod 3$ is irreducible over $\mathbb F_3$ for both $d=2,5$, and the image of $\alpha$ in $\mathbb F_9^\times/\mathbb F_3^\times$ has order 4, so $3\mid Q_s\iff 4\mid s$. Since $Q_4=72$ ($v_3=2$) for $d=5$, $Q_4=12$ ($v_3=1$) for $d=2$, and $3\nmid p_4$, binomial expansion of $(p_4+Q_4 x)^t$ has $r$-th term ($r\ge 1$) of 3-adic valuation $\ge v_3(t)-v_3(2r+1)+(2r+1)v_3(Q_4)>v_3(t)+v_3(Q_4)$ because $2r\ge 3^{v_3(2r+1)}-1>v_3(2r+1)$ whenever $v_3(2r+1)\ge 1$. Hence $v_3(Q_{4t})=v_3(t)+v_3(Q_4)=v_3(4t)+(2\text{ or }1)$, matching line 19 and Phase 58 §1. With $g=\min(m,v)$, $\gcd(3^m p,Q)=3^g$ and $\{3^m p/Q\}=[3^{m-g}p]_{Q/3^g}/(Q/3^g)$, saturating for $m\ge v$ at seed $p\bmod R$ with $R=Q/3^v$.

### 2.2 Moving-Cut Lifts (1), Sign Tracking, and One-Sided Error Bounds

Writing $h=2P-T$ with $0<T\le q$:
1. $hx-2dq = -Tx + 2x(P-xq) = -Tx + \frac{2x\sigma}{P+xq}$. Since $P\ge 1>0$, $\frac{2x}{P+xq}<\frac{2x}{xq}=\frac{2}{q}$, with sign $\sigma$.
2. Since $p^2-dQ^2=+1$ (even index $2k$), $p/Q-x=1/(Q\alpha^{2k})$ and $2Pp/Q=2dq+\sigma/q$, giving $hp/Q-2dq = -Tx+\frac{\sigma}{q}-\frac{T}{Q\alpha^{2k}}$. Because $P\ge q$ (true for every $k\ge 1$ in both fields) and $0<T\le q$, we have $0<\frac{T}{Q\alpha^{2k}}=\frac{T}{2Pq\alpha^{2k}}<\frac{1}{2q}<\frac{1}{q}$. Thus the shift has magnitude strictly less than $2/q$ and sign $\sigma$ in both cases ($\sigma=+1$: in $(0,1/q)$; $\sigma=-1$: in $(-2/q,-1/q)$).
3. Subtracting gives $hx-hp/Q = -\frac{h}{Q\alpha^{2k}}<0$ always (rational lift strictly above actual lift), with magnitude strictly bounded by $E=h/[Q(p+\lfloor x\rfloor Q)]$ since $x>\lfloor x\rfloor$.

Note also that `verify_exclusion` handles $T<0$ cleanly whenever $20|T|\le q$: identities (1) hold algebraically for all $T\in\mathbb Z$, and $|T/(Q\alpha^{2k})|<1/(40q)$, preserving the $<2/q$ displacement bound.

### 2.3 Floor & Carry Boundary Audit (Consequences 1 & 2)

For any integer $n\ge 1$, letting $a$ be the nearest integer to $nx$ gives $|dn^2-a^2|\ge 1$ and $nx+a\le 2nx+1/2<5n$ (since $2\sqrt 5+1/2<5\iff 20<81/4$), proving (2): $\|nx\|>1/(5n)$.

- **Consequence 1 ($20b^2T\le q$):** By 1-periodicity and the triangle inequality for $\|\cdot\|$, both $\|bu\|=\|b(hx-2dq)\|$ and $\|bz\|=\|b(hp/Q-2dq)\|$ are strictly greater than $\|bTx\|-2b/q > 1/(5bT)-1/(10bT) = 1/(10bT)$.
- **Consequence 2 ($10D^2T\le q$) — boundary-crossing check:** Let $y_0=-Tx$, $y_1=hx-2dq$, $y_2=hp/Q-2dq$, and $M=\lfloor Dy_0\rfloor$. Because $DTx$ is irrational, $M<Dy_0<M+1$ and $\min(Dy_0-M,\,M+1-Dy_0)=\|DTx\|>1/(5DT)$. Both scaled displacements satisfy $|Dy_r-Dy_0|<2D/q\le 1/(5DT)<\|DTx\|$ ($r=1,2$), forcing
  $$M < Dy_0,\, Dy_1,\, Dy_2 < M+1.$$
  No lift can touch or cross any integer at scale $D$. Writing $M=KD+i$ with $K=\lfloor M/D\rfloor\in\mathbb Z$ and $i\in\{0,\ldots,D-1\}$ gives
  $$K \le K+\frac{i}{D} < y_0,\, y_1,\, y_2 < K+\frac{i+1}{D} \le K+1.$$
  Therefore:
  1. **No wrap-around across integers:** $\lfloor y_0\rfloor=\lfloor y_1\rfloor=\lfloor y_2\rfloor=K$, so reducing modulo 1 subtracts the same integer $K$ from all three lifts.
  2. **Strict interior cell containment:** $w,u,z\in(i/D,(i+1)/D)$ strictly, with $i=\lfloor -DTx\rfloor-D\lfloor -Tx\rfloor$.
  3. **No ternary carry flip:** At $D=3^L$ (with $L=\lfloor\log_3\sqrt{q/(10T)}\rfloor$), $w,u,z$ all lie strictly inside $(i/3^L,(i+1)/3^L)$, so none equals a boundary $c/3^L$ and all three share the exact same first $L$ trits without any carry-flip ambiguity.
  4. **Separate endpoint grids:** Testing a rational interval $(a_1/D_1,a_2/D_2)$ or $[a_1/D_1,a_2/D_2]$ requires only $10\max(D_1,D_2)^2 T\le q$, because applying Consequence 2 separately at $D=D_1$ and $D=D_2$ guarantees that $z,u,w$ lie strictly on the same side of $a_1/D_1$ and strictly on the same side of $a_2/D_2$ (never hitting either endpoint). At offset $r\ge 0$, the pullbacks of $a/D$ and integer wraps under $y\mapsto\{3^r y\}$ are all $(3^r D)$-grid points, so $10(3^r D)^2 T\le q$ transfers endpoint comparisons at offset $r$ with zero carry ambiguity.

The note guards every single floor and carry boundary rigorously.

### 2.4 Infinite Family and $\tfrac12\log_3 k-O(1)$ Agreement

- **Irrationality of $\theta=\log_3\alpha$:** $\alpha^a=3^b$ ($a,b>0$) contradicts $|N(\alpha^a)|=1\ne 3^{2b}=N(3^b)$.
- **Lower convergents:** Even-index convergents $n/k$ to $\theta$ satisfy $0<k\theta-n<1/k$ by alternation and $p_{2r+1}q_{2r}-p_{2r}q_{2r+1}=1$, with $k\to\infty$ and $n\to\infty$.
- **Parity and size of $T$:** With $h'=3^n$, $h'<\alpha^k=2P-\sigma\alpha^{-k}<2P+1$; parity forces $h'<2P$. Putting $t=(k\theta-n)\log 3\in(0,(\log 3)/k)$ and using $1-e^{-t}\le t$ yields
  $$k(2P-h')=k\sigma\alpha^{-k}+k\alpha^k(1-e^{-t}) < k\alpha^{-k}+(2P+1)\log 3 < 3P$$
  for all sufficiently large $k$ since $2\log 3\approx 2.1972<3$. Then $h'>2P(1-3/(2k))>2P/3$ for $k\ge 3$, so $h'=h$.
- **Agreement depth:** $P^2/q^2=d+\sigma/q^2\le 6$, so $P/q\le\sqrt 6<3$ and $T\le 3P/k<9q/k$. Thus $20T\le q$ for $k\ge 180$, every $b^2\le k/180$ satisfies $20b^2T\le q$ and (3) $\min(\|bz\|,\|bu\|)>k/(90bq)$, and $L=\lfloor\log_3\sqrt{q/(10T)}\rfloor \ge \tfrac12\log_3 k - \tfrac12\log_3 90 - 1 = \tfrac12\log_3 k - O(1)$.

### 2.5 Restriction Inside the Phase 58 Cover & Adverse Controls

- **Horizon:** For $d=5$, $j=\lfloor\log_{81}R\rfloor$, $H=4j$, $i=m-v\ge 0$: every cut in $m,\ldots,m+H-1$ has $3^{m+H-1}=h\cdot 3^{4j-1}\le hR/3$, and $(hR/3)^2\le (2P)^2 Q^2/9 = (2P/q)(Q^3/9) < Q^3$ since $2P/q<6<9$, so $3^{m+H-1}<Q^{3/2}$. Because $\gcd(R,3)=1$ and $R>1$, $z=\{3^i p/R\}$ is never a terminating base-81 rational.
- **Cover restriction (Bullet 1):** With $f=\min(j,\lfloor\log_{81}\sqrt{q/(10T)}\rfloor)$, since $R=2Pq/3^v>q>\sqrt{q/(10T)}$ for all $k\ge 4$, $f=\lfloor\log_{81}\sqrt{q/(10T)}\rfloor\ge \tfrac12\log_{81}k-O(1)\to\infty$. By Consequence 2 at $D=81^f$, $z,u,w$ share their first $f$ base-81 blocks. If any of those blocks is `11` or `12`, then both $z$ and $u$ lie in $(11/81,13/81)\subset[1/8,1/6]=J_5$ at that aligned cut $m+4t$, certifying an early wide-band hit. Otherwise, fixing the first $f$ blocks leaves at most $79^{j-f}$ of the $79^j$ avoiding prefix cylinders—a fraction $79^{-f}=O(k^{-\log(79)/(2\log 81)})$. No distribution law on the surviving string is claimed.
- **Periodic-prefix exclusion (Bullet 2):** If $a/b\in\mathbb Q$ satisfies $20b^2T\le q$ and $3^L\ge 10b^2T$, any $y\in\{z,u\}$ inside a closed $L$-trit cylinder $[c/3^L,(c+1)/3^L]$ containing $a/b$ obeys $\|by\|\le |by-a|\le b/3^L\le 1/(10bT)$, contradicting the strict bound $\|by\|>1/(10bT)$ of Consequence 1. Closed cylinders cover both ternary boundary representations (including $0.\overline 0=0$ and $0.\overline 2=1$). For $b=1$ and $\ell=\lceil\log_{81}(10T)\rceil\ge 1$, the all-zero and all-two $\ell$-block prefixes are disjoint and avoid `{11,12}`, ruling out exactly $2\cdot 79^{j-\ell}$ cover cylinders whenever $\ell\le j$. Since $R/T=(2q/3^v)(P/T)\ge (2q/(18k))(k/3)=q/27\to\infty$, $81^\ell<810T\le R$ holds eventually.
- **Adverse control `1`:** At post-saturation cut $m\ge v$, unit seed $1\bmod R$ has phase $\{3^{m-v}/R\}=h/Q<2P/(2Pq)=1/q\le 1/(20T)<1/(10T)$, violating even the $b=1$ bound. For every $k\ge 2$ ($P\ge 3, q\ge 2$), seed $1$ violates $-\sigma\bmod 2P$ when $\sigma=+1$ and $+\sigma\bmod 2q$ when $\sigma=-1$.
- **Adverse control `2889/1292` ($d=5, s=6, k=3$):** Independently verified $P_3=38, q_3=17, p_6=2889, Q_6=1292$; multiplicative order of $3\bmod 1292$ is $144$; full-period $J_5$ visits are exactly `[16, 113, 115, 122]`; $3^{13}\le 1292^2<3^{14}$; anchor $m=3$ ($h=27, T=49$) fails $kT\le 3P$ ($147>114$), $20T\le q$ ($980>17$), and even $T\le q$.
- **Phase 58 wide/narrow controls & manifest indexing:** `old_wide_census` rigorously encloses $w_m(u)=\sqrt{20}u-u^2/h$ on the outward-rounded $2^{28}$-grid and reproduces all 11,045 pairs, 4,346 wide certificates, 282 brackets in $J_5$, and 2,200 even-index opposite-CRT reconstructions. Inspection of `notes/phase58/manifests/p58-ternary-pell-results.json` confirms 0-based convergent indexing (`[0, 2, 1, ...]`, `[1, 9, 4, ...]`), matching the note's remark on line 95.

### 2.6 Wave II Handoff & Strict Evidence Labels

- **Field-2 joint window $J_2=(19/27,13/18)$:** For $u\in J_2$, $19<27u<19.5$ gives `201` in $\sqrt2$ and $1<38/27<2u<39/27<2$ gives $11<27\{2u\}<12$, i.e. `102` in $\sqrt8$. At even $s=2k$, $19/27<z-E$ and $z<13/18$ prevent integer wrap-around ($0<19/27<z-E<u<z<13/18<1$) and certify both words simultaneously. For $10\cdot 27^2 T\le q$, Consequence 2 at $D=27$ and $D=18$ plus reflection $\{-T\sqrt2\}=1-\{T\sqrt2\}$ proves $u\in J_2\iff z\in J_2\iff \{T\sqrt2\}\in(5/18,8/27)$. Unbounded such visits would force all three trits infinitely often in both $\sqrt2$ (`OB-02`) and $\sqrt8$.
- **Field-5 window $J_5=[1/8,1/6]$:** Error $\le 1/128$ yields `01` and $r_m(\sqrt5)\in(4/81,1/2)$ at every $m\ge 0$ (matching Phase 58 §3). For $10\cdot 8^2 T\le q$, Consequence 2 at $D=8,6$ gives equivalence with $\{T\sqrt5\}\in[5/6,7/8]$.
- **Evidence hygiene:** `Paper proof`, `Finite certificate`, `External input`, `Conditional`, and `Open` are cleanly separated throughout. Corvaja–Zannier Proposition 2 and Ridout/Bilu are clearly marked as external background and are not used in the elementary moving-cut proofs. `OB-02` is explicitly left `Open` (lines 7 and 85), and `docs/benchmarks/occurrence-benchmarks.toml` was not altered.
