# Independent adversarial review: Phase 95 Package G (Periods)

- **Audited base commit:** `f677afb83d76ea789662b3412e7da1f9186562d3` (recorded package base `76e855a872779cce7d218b7ae7ef26040db4c1df`, tree `1e7e79a9929dcde472dc61fa970326c7f6023dc4`, both verified in Git)
- **Package:** `notes/phase95/Periods/` (`.gitattributes`, `README.md`, `expected.txt`, `verify.py`)
- **Cross-checked:** `AGENTS.md`, `docs/phase95-dispatch.md` (§Common contract, §G1–G2), `notes/phase94/Periods/README.md`, `notes/phase94/Periods/Sources.md`, `notes/phase94/Structure/README.md` (`GF-677`), `notes/phase95/Order/README.md` (B1–B2), `notes/phase95/Index/README.md`, `notes/phase64/add2-curve-periods-astra.md`, `reviews/phase94/E-review.md`, `reviews/phase94/ExternalInputs.md`, `docs/data/external-inputs.toml`, `docs/registry/GF.toml`, `docs/registry/CC.toml`, `docs/benchmarks/classical-constants.toml`, `NormalityChecker/Phase94FourierRange.lean`, `NormalityChecker/LogTwoLinearForms.lean`
- **Reviewer scope:** Fresh independent cross-family adversarial proof and code review of Codex-authored Package G. Every derivation, algebraic identity, error bound, quantifier, evidence tier, and finite check was reconstructed and stress-tested for falsification independently of the package transcript. No external network calls were made and no third-party Lean project was replayed.

> **Standing disclaimers.** Finite checks and independent numerical stress tests certify only the finite inputs actually evaluated; they establish no irrationality claim, asymptotic rate, complexity lower bound, or ordinary fixed-base normality claim for any classical constant. Cross-model review is not independent human peer review.

## 1. Verdicts and finding counts

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **G1 (Elliptic period-regulator audit)** | Source boundary (382/386/387), Bruin/Silverman/Scholl/Kontsevich–Zagier normalization and bordered determinant, self-contained rank-1 descent & index-1 proofs (`37a1`, `43a1`), `37a1` finite exclusion ($q \le 8,000$), elementary transcendence alternative, three-tier digit separation (`GF-680` / `GF-679` / 382), no-publication verdict | **ACCEPT** | 0 | 0 | 0 |
| **G2 (Original numbers & order cost)** | B1 least-hit order on $(\sqrt{2}, \ln 2)$, explicit isolating intervals and all-denominator measures (`(2,1)` and Alladi–Robinson `(45,21)`), explicit primitive-recursive polynomial-Weyl ceiling & boundary precision, natural-order double-exponential bound, target-/family-/source-independent separation, `GF-677` controls, zero benchmark/paused-track changes | **ACCEPT** | 0 | 0 | 0 |
| **Total** | Package G (`notes/phase95/Periods/`) | **ACCEPT** | **0** | **0** | **0** |

Commit `f677afb83d76ea789662b3412e7da1f9186562d3` adds only the four files under `notes/phase95/Periods/` (`.gitattributes` 19 B, `README.md` 39,820 B, `expected.txt` 579 B, `verify.py` 10,228 B; all pure LF, 0 CR bytes). Zero benchmark files (`BC-01`–`BC-50`), registry files, or paused tracks are modified. All 35 local relative links in `notes/phase95/Periods/README.md` resolve on disk to the cited files, headings, and exact line numbers (verified `GF.toml:12663` = `GF-679`, `external-inputs.toml:442` = `openai-math-2026`, `external-inputs.toml:596` = `openai-strong-bsd-2026`, `Phase94FourierRange.lean:2664` = `adjDigitChanges_diff_le_two_mul_hamming_sub_endpoints`, `CC.toml:1273` = Marcovecchio `Theorem 1.1`, `LogTwoLinearForms.lean:15` = `kernel`).

## 2. Findings ledger

### Blocker findings (0)

None.

### Major findings (0)

None.

### Minor findings (0)

None.

## 3. Detailed adversarial audit of G1

### 3.1 Source boundary and external-input discipline (`README.md:11-18`)

- Offline scope is stated transparently: no primary external texts were re-fetched and no third-party Lean closure was replayed.
- External input `382` (`openai-math-2026`, `docs/data/external-inputs.toml:442`, `unrefereed-claim`, commit `0a7d702ba75db81ba09de7600adeefcd637588c1`, blob `39015677d52b776faaa865abecef822794b4f269`) cleanly separates field definition (`lines 15–32`), `irrationality_exponent` (`line 60`), and `integer_subspace` (`line 186`), notes that file-blob agreement leaves transitive imports unchecked, and accurately records the December 14 verification report and unlogged `lean4lean` pass.
- External input `387` (`openai-strong-bsd-2026`, `docs/data/external-inputs.toml:596`, `unrefereed-claim`, commit `0364b3e06d1c3b91010358658966a9ae79491f15`, `MinimalEquation.lean:72` blob `49828b1e9871925bbe6e785fe4a1fbf4de720889`) accurately distinguishes the placeholder challenge `StrongBSD.lean` (`lines 11–146, 153–174`), the separate Formal Conjectures wrapper, and the timestamped 27 December 17:27 UTC snapshot (70/88 checks passed, six passes for `StrongBSD` with comparator and Lean paranoid still running, memory-guard stop treated as non-verdict).
- Family `386` (`25d68c071b4859f800ddbe07a3d51f37830104d2`) and the December 25 correction to Proposition 18.3 (p. 479) are accurately bounded as supplying no leading-coefficient formula and no verification of `387`.

### 3.2 Normalization, real paths, finite places, and bordered determinant (`README.md:20-77`)

- **Real period & height normalization:** Verified $\omega = dx/(2y+a_1x+a_3) = dz$, $\Omega = cw$ with $c = 2$ ($\Delta > 0$) and $c = 1$ ($\Delta < 0$), with no extra real Tamagawa factor. Verified $H(P) = \lim_{n\to\infty} 4^{-n} h_x(2^n P) = 2\hat{h}_{\mathrm{Sil}}(P) = 2\sum_v \lambda_v(P)$, $B(P,Q) = (H(P+Q)-H(P)-H(Q))/2$, $B(P,P) = H(P)$, and the $2^{-r}$ regulator change under half-polarization on $\hat{h}_{\mathrm{Sil}}$.
- **Finite-place cancellation and quadraticity:** Taking $Q = mP$ with $m = 2\prod_p c_p$ places $Q, 2Q \in E(\mathbb{R})^0 \cap \bigcap_p E_0(\mathbb{Q}_p)$. On $E_0(\mathbb{Q}_p)\setminus\{O\}$, $\lambda_p(R) = \max(0, -v_p(x(R))/2)\log p + C_p$; the formal parameter $-x/y$ gives a double pole for $x$, so reduced denominators are squares $d_R^2$, local constants cancel, and $H(2Q)-H(Q) = 3m^2 H(P) = 2(\lambda_\infty(2Q)-\lambda_\infty(Q)+\log(d_{2Q}/d_Q))$ (whereas $H(2Q)-4H(Q)=0$ kills the height).
- **Half-period double integral & bordered determinant:** Verified $af + bf' = 1 \implies \omega = aY\,dX + 2b\,dY$ regular at $Y=0$, $\int_\Gamma \omega = w$, $\int_\Gamma X\omega = -\eta \in \mathbb{R}$, $\lambda_\infty''(t) = \wp(t) + \eta/w$ on $(0,w)$, $\lambda_\infty'(w/2) = 0$, and separate lift reduction $u_R \in (0,w)$. For the ordinary-integral bordered determinant with $Q_i = m_i P_i$ ($0 < u_i < w/8$), $T = Q_1$, $\gamma_j = [t, t+u_j]$, and $\alpha_i = -\frac{Y-Y(Q_i)}{2(X-X(Q_i))}\omega$: verified pole removal at $Q_i$ ($Y(Q_i)\ne 0$), avoidance of $O$ and $-Q_i$ on $\Gamma, \overline{\Gamma}, \gamma_j$ (since $t+u_i+u_j < 3w/8$ and $w-u_i > 7w/8$), horizontal derivative $\partial_x(\lambda_\infty(z+u_i)-\lambda_\infty(z)) = \Re(\alpha_i/dz) - \zeta(u_i) + (\eta/w)u_i$ even off the real axis, loop periodicity forcing $-\zeta(u_i)+(\eta/w)u_i = -\ell_i/w$, mixed second difference of $H/2$ yielding $D_{ij} - \ell_i u_j/w = B(Q_i, Q_j) = m_i m_j B(P_i, P_j)$, and row reduction yielding $\Omega\,\mathrm{Reg} = c(\det M)/(\prod_i m_i)^2$ (including $r = 0$ with $M = (w)$, nonsymmetric $D$, and the essential $(\prod_i m_i)^2$ factor).
- **One affine curve & registry qualification:** Deleting $\{O, -Q_1, \dots, -Q_r\} \cup X^{-1}(a)$ with purely imaginary algebraic $a$ beyond all branch values, deletions, and compact path moduli yields one smooth affine curve over $\overline{\mathbb{Q}}$ on which $dX/(X-a)$ integrates to $\log p$ along lifted $X = a+s$ ($1\le s\le p$). G1 accurately catches the subtle qualification needed for `GF-680`'s registry phrasing (`docs/registry/GF.toml:12702`): $\Omega\,\mathrm{Reg}$ is an explicit bordered determinant (times $c/(\prod m_i)^2$) in $A_1$, while $\mathrm{Reg}$ requires dividing by $w$ using field closure of $F$. Classical precedents (Kontsevich–Zagier §3.5, Scholl §V, Bruin, Silverman) are properly credited with no priority claim.

### 3.3 Self-contained rank-one basis proofs for `37a1` and `43a1` (`README.md:79-125`)

Independently checked every algebraic step without invoking any database rank table:

- **Invariants, minimality, Tamagawa, torsion:**
  - `37a1` ($y^2+y=x^3-x$): $b_2=0, b_4=-2, b_6=1, b_8=-1, c_4=48, c_6=-216, \Delta=37$ (prime $\implies$ globally minimal, $37\nmid 48 \implies I_1 \implies c_{37}=1$, $\Delta>0 \implies c=2$). Point counts $|E(\mathbb{F}_2)|=5$, $|E(\mathbb{F}_3)|=7$ rule out all odd torsion via prime-to-$p$ injection; $f(T)=T^3-4T+2$ is Eisenstein at $2$, ruling out rational 2-torsion.
  - `43a1` ($y^2+y=x^3+x^2$): $b_2=4, b_4=0, b_6=1, b_8=1, c_4=16, c_6=-280, \Delta=-43$ (prime $|\Delta| \implies$ minimal, $I_1 \implies c_{43}=1$, $\Delta<0 \implies c=1$). $|E(\mathbb{F}_2)|=5$, $|E(\mathbb{F}_3)|=6$ rule out odd torsion; $f(T)=T^3+2T^2+2$ is Eisenstein at $2$, ruling out 2-torsion.
  - Hence $E(\mathbb{Q})_{\mathrm{tors}}=\{O\}$ and $P=(0,0)$ has infinite order on both curves.
- **2-Descent:** Verified the homomorphism property of $R \mapsto x(R)-e \bmod (K^\times)^2$ and the explicit kernel inversion: for $r_i^2 = x - e_i$ with $r_1 r_2 r_3 = N_{K/\mathbb{Q}}(\alpha) = -(y+1/2)$, $s = \sum r_i \in \mathbb{Q}$, $v = \sum_{i<j} r_i r_j \in \mathbb{Q}$, substituting $u = X - x$ gives $g(X) - (-(y+1/2) - s(X-x))^2 = u^3 - 2vu^2 + v^2 u = (X-x)(X-x-v)^2$ identically (including tangencies $v=0$), proving $Q_0 = (x+v, -(y+1/2)-sv)$ doubles to $R$.
- **Maximal order, even ideal valuations, class number 1, and unit signs:** $\mathrm{disc}(f) = 148 = 4\cdot 37$ and $-172 = -4\cdot 43$; squarefree odd parts and Eisenstein valuation separation mod 3 at $2$ give $\mathcal{O}_K = \mathbb{Z}[\theta]$. At odd $p$ with $v_p(x)\ge 0$, $\mathfrak{q}=(p,\theta-2x)$ is the unique prime above $p$ dividing $2x-\theta$ (residue degree 1 even at ramification), so $v_{\mathfrak{q}}(x-e) = v_p((y+1/2)^2)$ is even; negative $x$-valuations are even by square denominators; at $2$, $(2)=\mathfrak{p}_2^3$ ($f=1$) gives even valuation from the norm. Minkowski bounds satisfy $\frac{2}{9}\sqrt{148} < 3$ ($4\cdot 148 = 592 < 729$) and $\frac{8}{9\pi}\sqrt{172} < \frac{8}{27}\sqrt{172} < 4$ ($8^2\cdot 172 = 11008 < 11664$); principal generators $(\theta)$ (norm $2$) and $(\theta+1)$ for `43a1` ($f(-1)=3$, unique root $-1\bmod 3$, norm $3$) prove $h_K=1$. Positive-norm units mod squares have order $2$ for `43a1` ($r_1=r_2=1$) and $4$ for `37a1` ($r_1=3, r_2=0$). For `37a1`, roots lie in $(-3,-2),(0,1),(1,2)$, so admissible signs of $x-e_i$ are $(+,+,+)$ and $(+,-,-)$; the norm-$+1$ unit $\theta-1$ ($-f(1)=+1$) has signs $(-,-,+)$, pairing every admissible class with an inadmissible one and leaving $\le 2$ classes. Mordell–Weil yields rank $r=1$ on both curves.
- **Index = 1:** Verified $F(x) = (3x^2+2ax+c')^2 - (a+2x)G(x)$. Homogenized coprime inputs have no cancellation at denominator primes, at $2$ ($G\equiv 1\bmod 2$), or at odd primes (multiple root of $G$ occurs only at $x\equiv 5\bmod 37$ or $x\equiv 28\bmod 43$, where $v_p(G)=1$ throughout the residue class, contradicting $G=(2y+1)^2$). Verified $M^4/2 \le \max(|F|, |G|) \le 9M^4$ across all real $x$ for both curves ($F = x^4+2(x-1/2)^2+1/2$ for `37a1`; four-piece check on $[-1,1], [1,2], [2,\infty), (-\infty,-1]$ for `43a1`), telescoping to $h_x - \frac{\log 2}{3} \le H \le h_x + \frac{\log 9}{3}$. If $P=kR$ ($|k|\ge 2$), then $h_x(R) \le \frac{\log 9}{12} + \frac{\log 2}{3} = \frac{\log 144}{12} < \log 2$, forcing $x(R)\in\{-1,0,1\}$, which are exhausted by $P, 2P, 3P$ (checked independently: `37a1` gives $(0,0),(1,0),(-1,-1)$; `43a1` gives $(0,0),(-1,-1),(1,-2)$) up to negation, contradicting infinite order. Thus index $= 1$.
- **Real lifts and finite terms:** For `37a1` ($m=10$, even) and `43a1` ($m=14$, even), $Q=mP \in E(\mathbb{R})^0$. Independently verified $x(Q), x(2Q), x(4Q) > e_{\max}$ and $2y+1 < 0$ at $Q, 2Q, 4Q$ for both curves, certifying $0 < u_Q < w/8$. Verified exact denominator triples $(d_Q, d_{2Q}, d_{3Q})$ and prefactors $c/m^2 \in \{1/50, 1/196\}$.

### 3.4 Finite exclusion for `37a1`, rationality barrier, elementary alternative, and verdict (`README.md:127-168`)

- **Period & height interval audit:** Verified the exact substitution $x = e + 1/t^2$ and inversion on $[1,\infty)$ giving $\Omega_{37\mathrm{a}1} = 4\int_0^1 \left((1+At^2+Bt^4)^{-1/2} + (B+At^2+t^4)^{-1/2}\right)dt$ with $A=3e\in(0,3)$, $B=3e^2-1\in(1,2)$, radicands $\ge 1$, $|q'|\le 14$, $|q''|\le 30$, $|h''|\le \frac{3\cdot 14^2}{4}+\frac{30}{2} = 162 < 170$, midpoint error $\le 2\cdot 170/(24\cdot 65536^2)$, decreasing monotonicity in $e$, and exact floor identity `isqrt(N // D) == floor(sqrt(N / D))`. Verified outward interval rounding in `height_37()`, nonnegativity of both homogeneous coordinates ($\tilde{F}>0$ from line 116, $\tilde{G}=(2y+1)^2 Z^4\ge 0$, and `0 <= min(f,g)` checked at every step), coprimality giving $H(P)=\sum_{i\ge 1} 4^{-i}\log M_i$ with 24-step tail $\le (\log 9)/(3\cdot 4^{24}) < 4^{-24}$, and `log_bounds()` error $\le (\frac{9}{4} + 2/(41\cdot 3^{41}\cdot\frac{8}{9})) 2^{-52} < 4\cdot 2^{-52}$.
- **Independent 50-digit AGM & doubling cross-check (outside `verify.py`):**
  - Largest root $e_3 = 0.83756543528332303544481\dots$ ($2^{40} e_3 = 920912935117.280494\dots \in (920912935117, 920912935118)$).
  - Via AGM: $w_{37\mathrm{a}1} = 2.993458646231959629832\dots$, $\Omega_{37\mathrm{a}1} = 5.986917292463919259664\dots$.
  - Via 39 normalized doublings: $H(P)_{37\mathrm{a}1} = 0.051111408239968840235\dots$.
  - Product $\Omega_{37\mathrm{a}1} H(P) = 0.305999773834052301820\dots$, strictly inside $(0.3059997731, 0.3059997746)$.
  - Independent exact search over $q\ge 1$ confirms zero rationals with $q \le 8,000$ in the closed interval $[0.3059997731, 0.3059997746]$ (the smallest denominator entering the interval is $q = 8,817$, via $2698/8817 \approx 0.305999773165$; $153/500 = 0.306$ lies above by $2.26\times 10^{-7}$).
  - Crucially, G1 strictly labels this a **Finite certificate** with **Irrationality Open** and makes no unbounded-denominator claim.
- **Elementary alternative & three-tier digit separation:** Verified that when $R = \mathrm{Reg}_E \ne 0$, at least one of $\{R, \Omega_E R\}$ is transcendental (by Schneider's Satz I at the nonpole $w/2$), without identifying which one; the formal monomial controls $R \in \{1, 1/\Omega, \Omega\}$ illustrate all three logical possibilities. Verified strict separation of (1) unconditional `Lean-supported paper proof` (`GF-680`, kernel-verified `Phase94FourierRange.lean:2664` + `CC-90`), (2) `Conditional` BSD (`GF-679`, noting $q_E = |\mathrm{Sha}|$ for `37a1`/`43a1` and no nonunit factor assumed), and (3) `External input` `382` (`GF-555`, correctly splitting unbounded vs fixed lags before applying `integer_subspace`, needing irrationality of $\Omega_E R$ to reach $L^*$, and giving no normality).
- **Publication verdict:** Sound and well-justified; no stand-alone periods paper is warranted on this evidence.

## 4. Detailed adversarial audit of G2

### 4.1 Orders, isolating intervals, and effective irrationality measures (`README.md:172-215`)

- **Definitions & B1 least-hit permutation:** Matches `notes/phase95/Index/README.md` and `notes/phase95/Order/README.md` (B1–B2). For $(\sqrt{2}, \ln 2)$ (`BC-01`, `BC-09`), appending the least unused hits for $\sqrt{2}$ and $\ln 2$ at stage $j$ ($d=2^j-1$) followed by the least unused filler gives $3(j-1)$ outputs through stage $j$, inverse position $\pi(b) \le 3(b-1)$, and $J \le 3(j-1)$ (in fact $\le 3j-4$) for both members across all four tests once $1 - 1/N - 1/j > \epsilon$ ($j = \lceil \log_2 N \rceil$). Single-target version satisfies $J \le 2j-3$.
- **$\sqrt{2}$, $(C, \nu) = (2, 1)$:** For nearest integer $a$ to $q\sqrt{2}$, $|2q^2-a^2|\ge 1$ and $q\sqrt{2}+a \le (2\sqrt{2}+\frac{1}{2})q < 4q$ for all $q\ge 1$, giving $\|q\sqrt{2}\| > 2^{-2}q^{-1}$. Integer-square-root bisection gives strict bracket $k/2^p < \sqrt{2} < (k+1)/2^p$ of width $2^{-p}$.
- **$\ln 2$, $(C, \nu) = (45, 21)$:**
  - Taylor enclosure $a_p = \sum_{k=1}^p 1/(k 2^k) < \ln 2 < a_p + 1/((p+1)2^p)$ has width $\le 2^{-p}$.
  - Elementary proof of $L_n = \mathrm{lcm}(1,\dots,n) \le 4^n$: independently checked even ($n=2k$, $L_{2k}/L_k \mid \binom{2k}{k} \le 4^k$) and odd ($n=2k+1$, $L_{2k+1}/L_{k+1} \mid \binom{2k+1}{k} \le 4^k$) cases via Legendre's formula; at most one new prime power enters $( \lceil n/2 \rceil, n]$ for each prime $p$.
  - Alladi–Robinson integral $I_n = \int_1^2 (3-t-2/t)^n \frac{dt}{t} = A_n \log 2 + B_n/L_n$: verified $A_n \in \mathbb{Z}_{>0}$, $A_n \le (3+1+2)^n = 6^n$, integral $B_n$ (factor $2^c$ with $c \ge k$ cancels $2^k$ in negative-power integrals), upper bound $I_n \le (3-2\sqrt{2})^n \log 2 < (3/16)^n$ (via $45^2 = 2025 < 2048 = 2\cdot 32^2$), and lower bound $I_n \ge \frac{1}{6} 18^{-n}$ on $[4/3, 5/3]$.
  - With $n = 3(\lfloor \log_2 q \rfloor + 2) \le 3\log_2 q + 6$: verified $q L_n I_n < q(3/4)^n < \frac{729}{2048} < \frac{1}{2}$, hence $\|q\log 2\| \ge \frac{q I_n}{A_n} \ge \frac{1}{6\cdot 108^n} > 2^{-3-7(3\log_2 q+6)} = 2^{-45}q^{-21}$ for **every** $q \ge 1$ (no implicit threshold from Marcovecchio's asymptotic bound).

### 4.2 Explicit polynomial-Weyl ceiling, boundary precision, and primitive recursiveness (`README.md:217-269`)

- **Tent & Fourier tail:** Periodic triangular tent of height 1 and radius $a = 1/(4j)$ centered at $2a = 1/(2j)$ has support $(1/(4j), 3/(4j)) \subset (0, 1/j)$, mean $a$, nonnegative Fourier coefficients summing to $1$ with $|\widehat{\psi}(n)| \le 1/(a\pi^2 n^2) < 1/(a n^2)$ for $n\ne 0$. Product tent on $\mathbb{T}^d$ has mean $1/V$ ($V=(4j)^d$), $\ell^1$ Fourier sum $1$, and tail beyond $\|m\|_\infty \le 2^k$ bounded by $d \cdot \frac{2}{a}\sum_{n>2^k} n^{-2} < \frac{2d}{a 2^k} \le \frac{1}{4V}$ since $2^k \ge 8d\cdot 4j V$.
- **Weyl differencing induction:** Verified every power of 2 in the recursion $t_0 = 2 + L(V)$, $t_{r+1} = 2 + 2t_r$ ($0\le r < d-1$), $t = t_{d-1}$, $h = t$ ($d\ge 2$) or $0$ ($d=1$):
  - End-effect cost at depth $r \le d-2$: $2H/B = 2\cdot 2^{t_{r+1}}/2^s \le 1/(4\cdot 2^{t_r}) \iff 3 + t_{r+1} + t_r \le s$, guaranteed by $s \ge 3 + h + t$.
  - Cauchy–Schwarz + diagonal $1/H = 1/(4T^2)$ + off-diagonal $\le 1/(4T^2)$ gives shifted modulus $\le 1/(\sqrt{2} T)$, hence total average $\le (1/4 + 1/\sqrt{2})/T \approx 0.9571/T < 1/T = 2^{-t_r}$.
  - Linear leaf (at depth $r \le d-1$, handling both $d=1$ and lower-degree rows): nonzero slope $qx$ has $1 \le |q| \le 2^{k+(d-1)(h+L(d))} = 2^Q$, giving geometric-sum bound $\frac{1}{2B\|qx\|} \le 2^{C+\nu Q - s - 1} \le 2^{-t-1} < 2^{-t} \le 2^{-t_r}$.
  - Combining gives block average $\ge \frac{1}{V} - \frac{1}{4V} - \frac{1}{4V} = \frac{1}{2V}$, yielding $\ge B/(2V) \ge 3j+1$ hits in any block of $B=2^s$ consecutive integers, defeating up to $3j$ exclusions.
- **Boundary precision & bit complexity:** With $p = C + 1 + (\nu+1)(L(j) + dl)$ ($b \le 2^l$, $1\le i\le d$), scaled enclosure width $j b^i 2^{-p} \le 2^{L(j)+dl-p} = \frac{1}{2}\cdot 2^{-C-\nu(L(j)+dl)} \le \frac{1}{2}\|j b^i x\| < \|j b^i x\|$, placing both endpoints strictly inside the same open unit cell $(m, m+1)$ and deciding $0 < \{b^i x\} < 1/j \iff j \mid m$ unambiguously. Verified all four $(s, p)$ budget pairs and all four finite hits/counts independently in 50-digit `Decimal` arithmetic:
  - Stage 2: $\sqrt{2}$ (`s=173, p=1049, hit=10, tested=9, coords=16, local p=29`), $\ln 2$ (`s=2636, p=174110, hit=9, tested=8, coords=16, local p=332`), filler `2`.
  - Stage 3: $\sqrt{2}$ (`s=13481, p=188755, hit=4764, tested=4760, coords=7135, local p=189`), $\ln 2$ (`s=244744, p=37690820, hit=1075, tested=1071, coords=1624, local p=1784`), filler `3`.
  - Verified bit-operation bound $O((p + 2^s(d+j))W^2)$ with $W = O(p\log(2p) + dl + \log j)$ (common denominator $2^p(p+1)!$ for $\ln 2$ has $< (p+1)+(p+1)L(p+1)$ bits, and stage ceilings strictly increase across stages). Verified primitive recursiveness for both the least-hit rule and the B1 dovetail (round $\max(2^s, p)$ already covers all candidates $\le 2^s+1$ and separates every coordinate from integer multiples of $1/j$).

### 4.3 Predetermined natural order, lower rates, `GF-677` controls, and scope boundaries (`README.md:270-287`)

- **Predetermined natural order ($b_k = k+1$):** For fixed $\epsilon \in (0,1)$, fixing $j > 2/(1-\epsilon)$ (hence $j\ge 3$) and $N > 2/(1-\epsilon)$ (hence $d = N-1 \ge 2$) yields $1 - 1/N - 1/j > \epsilon$. Closed form $t_r = 2^r(t_0+2)-2$ gives $t = h = \Theta_j(N 2^N)$, $Q = \Theta_j(N^2 2^N)$, $s = O_{j,C,\nu}(N^2 2^N)$, and $J \le 2^s$, proving $\limsup_{N\to\infty} (\log\log\max(3,J))/N \le \log 2$ for all four tests without using the target name to generate the order.
- **Order-class separation & `GF-677` controls:** Cleanly separates target-aware, family-aware, and source-independent orders; distinguishes trial-index counts from uncharged search computation and output bit lengths; keeps natural-order rates for $\sqrt{2}$ and $\ln 2$ explicitly `Open`; cites `A1` with its full $\forall A>0$ Fourier-decay quantifier and `B1`'s converse; accurately cites `GF-677`'s depth-0 split deficit, C1.2 equivalence, Weyl-criterion circularity, `GF-633` ($M+r-1$ bit match), `GF-634`, `Slow.md`, and the cylinder-continuation control.
- **Governance:** Zero benchmark status changes (`BC-01`–`BC-50` untouched) and zero paused tracks reopened (all eight paused tracks enumerated in `docs/phase95-dispatch.md` §G2 remain closed).

## 5. Code audit, isolated replay, and corruption tests (`notes/phase95/Periods/verify.py`)

- **Static & runtime exactness audit:** `verify.py` is 10,228 bytes, pure LF (0 CR bytes, 313 LF), stdlib-only (`fractions.Fraction`, `math.gcd`, `math.isqrt`, `math.lcm`, `sys.stdout`), with **0 `assert` statements**, **0 `float`/`complex` literals or calls**, and **0 network or file I/O calls**. AST-instrumented runtime type checking across all **2,085** `/` operations executed during `main()` confirmed every operand and result is an exact `Fraction` or `int` (zero floats/complex ever created).
- **Isolated replay (CPython 3.13.13 on Windows AMD64):** Copied only `verify.py` and `expected.txt` into fresh empty temporary directories and executed both modes with raw binary capture:
  - `python -I -B verify.py`: exit `0`, empty stderr (`0` B), stdout `579` B, byte-identical to `expected.txt`, SHA-256 `c31f144f0aa19d4c5916220d7d8573a1a11110916a7bf7281e25c70f5eb4966f`.
  - `python -I -B -O verify.py`: exit `0`, empty stderr (`0` B), stdout `579` B, byte-identical to `expected.txt`, same SHA-256.
- **Deliberate corruption tests (all 9 rejected in both `-I -B` and `-I -B -O`, exit `1`, empty stdout):**
  1. Halving the `37a1` period lower endpoint (`4*(mid(hi)-error)` $\to$ `2*(mid(hi)-error)`): `ValueError: small denominator`.
  2. Dropping the index square in `bordered()` (`factor**2` $\to$ `factor`): `ValueError: border`.
  3. Stopping the stage-3 $\sqrt{2}$ scan at `4,763`: `ValueError: missing hit`.
  4. Stopping the stage-3 $\ln 2$ scan at `1,074`: `ValueError: missing hit`.
  5. Extending the stage-3 $\sqrt{2}$ target to `4,765`: `ValueError: earlier hit`.
  6. Changing the quadraticity factor from `3` to `4` in `bordered()`: `ValueError: height scaling`.
  7. Removing `reject(...)` around `alternatives(False)`: `ValueError: zero regulator`.
  8. Perturbing `37a1`'s third denominator (`7911171596` $\to$ `7911171597`): `ValueError: finite correction`.
  9. Dropping the exponent charge (`budget(j, C, tau, 0)`): `ValueError: missing exponent`.
