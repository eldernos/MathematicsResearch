# Phase 51 Wave I — Lane W1-F: Toolkit Synthesis (S0.3), Common-Target Proof-Obligation Graphs (F1), Simultaneous Affine & Nonlinear Digit Exclusions (F2), Countermodel Elimination (F3), and External Tools (F4)

- **Lane:** `W1-F` (`Neon`, native `self`), branch `research/phase-51-global-arithmetic-constraints`. Revised after cross-provider adversarial review [`R1-F-Sol`](r1-f-synthesis-review-sol.md) (all 13 findings addressed).
- **Verifier:** [`scripts/phase51_f_synthesis_obligations_neon.py`](../../scripts/phase51_f_synthesis_obligations_neon.py) (exact `int`/`Fraction` arithmetic only; zero floats, zero true-division `/`, zero `assert`; passes `research_tools.audit_zero_float` with standard-library allowlist `ast, fractions.Fraction, hashlib, math, pathlib.Path, sys, tomllib`; byte-identical stdout under `python -B` and `python -B -O`).
- **Evidence Discipline & Scope:** Every claim below carries an explicit evidence label (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`). **No single-constant benchmark status changes:** all classical normality, discrepancy, and single-constant occurrence questions (`BC-01`–`BC-50`, `OB-01`–`OB-19`) remain `Open`. The new unconditional theorems in §3 (Theorems F2.1–F2.4) concern **simultaneous named tuples** of classical constants and **exact pointwise digit-partition / transition inequalities**, not isolated single-constant digit recurrence. Cross-provider / AI review is not independent human peer review.

---

## 0. Executive Summary of New Contributions

| Track | Main Output | Evidence Label |
| --- | --- | --- |
| **S0.3** | Exact metadata audit of all **69** requested `GF-*` registry entries (`10` `lean`, `21` `lean+paper`, `37` `paper`, `1` `computation`; `213` listed Lean declaration references), organized into a 6-family interface matrix, plus honest local availability audit of the Arithmetic Research Engine (`44` registered adapters; `0` local SQLite databases configured). | `Finite certificate` (registry metadata audit) |
| **F1** | Hypothesis-verified proof-obligation graphs for all 5 principal classical targets ($\sqrt{2}$, $\varphi$, $\ln 2$, $\pi$, $e$) and **4 concrete multi-theorem combinations** with compatible observation scales and explicit first missing estimates. | `Paper proof` (synthesis of verified statements) |
| **F2.1** | **Universal Exact Additive–Multiplicative Digit-Partition Identity:** for every base $b \ge 2$, digit $d \in \{0,\dots,b-1\}$, real $x$, and $N \ge 1$, $\sum_{k=0}^{b-2} C_d(N; x + \frac{k}{b-1}) + C_{b-1-d}(N; (b-1)x) = N$ identically (with the signed form $+C_d(N; -(b-1)x)=N$ whenever $b^n(b-1)x \notin \mathbb{Z}$ for $1\le n\le N$). Forces upper frequency $\ge 1/b$ in every $b$-tuple (e.g., $(\varphi, \varphi+\frac{1}{2}, \sqrt{5})$ and $(\ln 2, \ln 2+\frac{1}{2}, \ln 4)$ for ternary `1`; $(\varphi, \varphi+\frac{1}{3}, \varphi+\frac{2}{3}, \varphi^{-4})$ for base-4 `0`) and $\Omega(N^{1/D})$ pure-translation counts at outer digits $d \in \{0, b-1\}$ for algebraic irrationals. | `Paper proof` + `Finite certificate` (+ `External input` Bugeaud 2012 Thm. 8.5 / Bugeaud–Evertse 2008 for algebraic counts) |
| **F2.2** | **Linear-State Geometric Interval-Refinement Carry Automaton & Quantitative Transition Bounds:** compresses multi-multiplier carry graphs from $\prod |m_i|$ to $\le 1 + \sum |m_i|$ states per phase, upgrades zero-entropy exclusions (`max_cyc <= 1`) to exact pointwise inequalities $T_b(N; x) \le (T_{\max}+2) K(N) + T_{\max}$ (giving $T_3(N; x) \le 2C_1(N;x) + C_1(N;2x)$ by direct hand proof, and $T_4(N;x) \le 3(C_d(N;x)+C_d(N;-x)+C_d(N;2x))+1$ for $d \in \{0,3\}$ from $T_{\max}=1$), handles periodic cycles (`max_cyc >= 2`) by SCC-exit segmentation ($T_b(N; (b^Q-1)x) = O_G(K(N)+1)$), and breaks `GF-410`'s walls across **base 4 ($d=0,3$)**, **base 5 (all digits)**, and **base 10 (all 10 digits**, including signed 9-tuple and pure-positive 14-tuple with $T_{\max}=4$, $T_{10}\le 6K+4$ for decimal `7`). | `Paper proof` + exact `Finite certificate` (+ `External input` Bugeaud–Evertse / $\mu(x)$ for named asymptotic counts) |
| **F2.3** | **Two-Variable Additive–Subtractive Ternary Exclusion (Zero Single-Variable Multiples):** for ANY real $x, y$, $(x, y, x+y, y-x)$ locks $x$ or $y$ constant on every ternary-`1` avoiding block (4 states, zero transitions between states) and locks $x$ unconditionally with $T_3(N; x) \le 3K(N) + 1$ for ternary `0, 2`; 12-state 6-tuples dual-lock both $x$ and $y$ on all cyclic SCCs (whole-block constant for $d=1$; at most $1$ or $2$ transient label-pair changes for $d \in \{0,2\}$). Unconditionally yields $\Omega(\log N)$ ternary `1`s on $(\ln 2, \ln 3, \ln 6, \ln(3/2))$, $(\ln 2, \ln 5, \ln 10, \ln(5/2))$, $(e, \pi, \pi+e, \pi-e)$, and $\omega(\log N)$ on $(\sqrt{2}, \sqrt{3}, \sqrt{3}+\sqrt{2}, \sqrt{3}-\sqrt{2})$. | `Paper proof` + exact `Finite certificate` (+ `External input` Ridout / $\mu(x)$) |
| **F2.4** | **Nonlinear Algebraic–Reciprocal & Unit-Power Digit Exclusions:** links `GF-410`/F2.2 directly to $\sqrt{n} = n(\sqrt{n})^{-1}$, $\alpha^2 = p\alpha + q$, Pell units $(\delta, \delta^2, \delta^{-2})$, and golden-ratio units $(\varphi, \varphi^{-2}, \varphi^3) = (\varphi, \varphi^{-2}, \sqrt{5})$, covering all 4 base-4 digits and all 3 base-3 digits with aggregate $\Omega((\log N)^{3/2}/\sqrt{\log\log N})$ counts. | `Paper proof` + exact `Finite certificate` (+ `External input` Bugeaud–Evertse) |
| **F3** | **Target-Specific Countermodel Elimination:** identifies for each of `BA-219`, `BA-221`, `BA-227` ($\ln 2$), `BA-228` ($\pi$), `BA-229` ($e$), and `BA-230` ($\sqrt{2}$) a genuine arithmetic property of the actual constant (or explicitly marks separation unresolved for `BA-227`'s positive-ray class), and explains rigorously why that single property does not yet close single-constant digit recurrence. | `Paper proof` + `Finite certificate` |
| **F4** | **External Mathematical Tools Blueprint:** maps 5 external research frameworks (autoconvolution, Ostrowski automata, Furstenberg joinings, short modular exponential sums, Cantor Diophantine approximation) directly onto Wave II track interfaces, with explicit scope caveats. | `External input` (literature synthesis) |

---

## 1. S0.3 Audit of the Accumulated Toolkit and Engine Catalogue

### 1.1 Exact Audit of the 69 Requested `GF-*` Registry Entries

All **69** requested identifiers in `docs/registry/GF.toml` (out of `465` total `GF-*` entries) were verified verbatim by [`scripts/phase51_f_synthesis_obligations_neon.py`](../../scripts/phase51_f_synthesis_obligations_neon.py). Their exact registry status distribution is:
- **`lean` (`Kernel-verified`):** `10` entries (`GF-300`, `GF-301`, `GF-302`, `GF-313`, `GF-349`, `GF-358`, `GF-404`, `GF-405`, `GF-455`, `GF-456`).
- **`lean+paper` (`Lean-supported paper proof`):** `21` entries (`GF-304`, `GF-305`, `GF-306`, `GF-307`, `GF-308`, `GF-309`, `GF-310`, `GF-311`, `GF-312`, `GF-314`, `GF-316`, `GF-322`, `GF-347`, `GF-348`, `GF-351`, `GF-353`, `GF-357`, `GF-364`, `GF-365`, `GF-461`, `GF-462`).
- **`paper` (`Paper proof`):** `37` entries (`GF-197`, `GF-245`, `GF-258`, `GF-275`, `GF-283`, `GF-284`, `GF-285`, `GF-286`, `GF-303`, `GF-315`, `GF-317`, `GF-350`, `GF-352`, `GF-354`, `GF-355`, `GF-356`, `GF-359`, `GF-406`, `GF-407`, `GF-408`, `GF-409`, `GF-410`, `GF-412`, `GF-413`, `GF-414`, `GF-415`, `GF-416`, `GF-417`, `GF-418`, `GF-419`, `GF-420`, `GF-421`, `GF-447`, `GF-454`, `GF-463`, `GF-464`, `GF-465`).
- **`computation` (`Finite certificate`):** `1` entry (`GF-411`).
- **Total named public Lean declarations referenced across these 69 entries:** `213`.

Rather than a flat list, the table below organizes all 69 entries by their **exact mathematical interface** (input hypothesis $\longrightarrow$ output observable $\longrightarrow$ sharp obstruction).

| Capability Family | Registry IDs (All 69 Covered) | Exact Input Hypothesis | Exact Output Observable | Verified Evidence & Sharp Obstruction |
| --- | --- | --- | --- | --- |
| **1. Exact Digit-Mass, Wrap, Carry & Collective Seam Identities** | `GF-300`, `GF-301`, `GF-302`, `GF-304`, `GF-307`, `GF-310`, `GF-311`, `GF-347`, `GF-348`, `GF-349`, `GF-350`, `GF-353`, `GF-412`, `GF-419` | Scaled rational head $r_n = \{s_n\}$, tail $t_n$, forcing $g_n$, or sum $x = A + R$ with carry absorbers / wrap episodes | Exact digit-sum telescopes (`GF-300`, `GF-349`), wrap-exit run recovery (`GF-301`, `GF-347`), $\Omega((\ln N)^2)$ unwrapped mass for $\ln 2$ (`GF-348`), two-sided complement budgets (`GF-304`), NAF charging (`GF-310`), collective carry transfer (`GF-307`, `GF-353`), Wiener–Fejér `(Z)` test (`GF-350`), $\Delta$-stability & kill costs $1/b$, $1/6$ (`GF-412`), binary/ternary box readout (`GF-419`) | Mix of `Kernel-verified` (`GF-300..302`, `GF-349`) and `Lean-supported paper proof` / `Paper proof`. **Sharp barrier:** `GF-311` (balanced model means still permit wrap bias $\kappa$ without boundary occupancy control). |
| **2. Logarithm Numerators, Growing Normal Heads, Ray Partitions & Local Guards** | `GF-245`, `GF-258`, `GF-275`, `GF-283`, `GF-284`, `GF-285`, `GF-286`, `GF-303`, `GF-306`, `GF-308`, `GF-351`, `GF-352`, `GF-354`, `GF-355`, `GF-356`, `GF-420`, `GF-447`, `GF-454`, `GF-463` | Prime-ray partitions of $\ln 2$, Taylor/Legendre rational heads $A_k/D_k$ and $V_m/U_m$, smooth sub-heads $F_{S,y}$, weighted reset packets | Subpower positive dyadic partition $M_N = N^{1+o(1)}$ (`GF-245`), joint cell-2 ray laws & dimensions (`GF-258`, `GF-275`), exact pre-clearing numerator recurrences (`GF-283`, `GF-351`), Legendre post-clearing slack $1.27\log_2 q_n$ (`GF-284`), growing normal heads (power saving for full heads at $S \ll (\log N)(\log\log N)/\log\log\log N$; logarithmic saving at $S \ll (\log N)(\log\log N)^2/\log\log\log N$, `GF-285`), 4-ray $19^a$ vs Mersenne dichotomy (`GF-286`), 4-family native partitions & weighted packets (`GF-306`, `GF-354`, `GF-356`, `GF-420`), base-4 zero equivalences & anchored cross-numerator / rational-phase Fourier transfer (`GF-447`, `GF-463`) | `Paper proof` / `Lean-supported paper proof` (+ PNT, Selberg sieve, Marcovecchio). **Sharp barriers:** `BA-136`/`GF-283` (common translation), `BA-137`/`GF-285` (stride ceiling), `GF-303`/`GF-352` (protected primes), `GF-308`/`GF-355` (large-prime reset ceiling), `BA-219` (`GF-447`), `BA-221` (`GF-454`), `BA-227` (`GF-463`). |
| **3. Guarded Window Transfer, Stationary LP Duals, Moment-Farkas & Fourier Thresholds** | `GF-197`, `GF-305`, `GF-309`, `GF-322`, `GF-404`, `GF-405`, `GF-406`, `GF-409`, `GF-421`, `GF-462` | Disjoint guarded windows, empirical moment prefixes, stationary LP rows, orbit-collapsed low-frequency Fourier bounds $\limsup_N \max_{h \in H} |F_h(N;x)| < \tau$, or decomposition $x = y + z$ | Entropy triangle & Pinsker discrepancy floor (`GF-197`), guarded local-model frequency transfer (`GF-305`, `GF-404`, `GF-421`), odd-period bias & cyclotomic balance (`GF-309`), $D^+(x;2) < 1 \iff$ positive lower transition density (`CC-04` Lean / `GF-322` Lean+Paper), rational stationary LP & sharp moment-Farkas duals (`GF-405`, `GF-406`, `GF-409`), sharp Fourier digit thresholds $\tau^*(4,0)=\sqrt{5}-2$ & simultaneous $5/48$ (Lean) and stronger $2472/15445$, $\tau^*(3,1)=1/4$, $\tau_{\mathrm{all}}^*(10) \ge 22/1113$ (paper + finite certificate, `GF-462`) | `Kernel-verified` (`GF-404`, `GF-405`) and `Lean-supported paper proof` (`GF-305`, `GF-309`, `GF-322`, `GF-462`). **Sharp barrier:** `BA-226` (`GF-462`: omitting frequency $b-1$ drops threshold to $0$; exact outer ceilings attained by avoiding orbits on paper). |
| **4. Stationary Order Extensions & Exact-Order Lifts** | `GF-312`, `GF-313`, `GF-314`, `GF-315`, `GF-316`, `GF-317`, `GF-357`, `GF-358`, `GF-359` | Fixed compatible $(k-1)$-marginals, anchored Walsh / zero-mean endpoint contrasts, cyclic templates with sparse zero-orbit perturbations | Affine extension dimension $b^{k-2}(b-1)^2$ & minimal endpoint tests (`GF-312`, `GF-314`, `GF-357`), binary anchored Walsh duality (`GF-313`), power/affine finite-order transfer (`GF-315`), irrational exact-order lifts $1 \to 2$ via $\times 13$ (`GF-316`), $2 \to 3$ via $\times 5$ (`GF-358`, Lean), $1 \to K$ and polynomial lifts (`GF-317`, `GF-359`) | `Kernel-verified` (`GF-313`, `GF-358`) and `Lean-supported paper proof` (`GF-312`, `GF-314`, `GF-316`, `GF-357`). **Scope:** proves finite-order separation & lifts; does not lift order for unresolved classical constants without target marginals. |
| **5. Affine Missing-Digit Carry Transducers & Exact Classical-Lab Models (Stoneham, Euler, Lambert)** | `GF-364`, `GF-365`, `GF-407`, `GF-408`, `GF-410`, `GF-411`, `GF-413`, `GF-414`, `GF-415`, `GF-416`, `GF-417`, `GF-418`, `GF-455`, `GF-456` | Single affine pair $(x, mx+r)$ carry graph (`GF-410`, `GF-411`); Stoneham cross-radix windows (`GF-364`, `GF-365`, `GF-413..418`); Euler products (`GF-407`, `GF-408`); divisibility-chain Lambert sums (`GF-455`, `GF-456`) | Classification of single-pair affine Cantor/missing-digit intersections (`GF-410`, `GF-411`); ternary $\alpha_{2,3}$ stitch, super-log pair recurrence, synchronous multi-radix joint laws & power-saving $D^+ < 1$ (`GF-364`, `GF-365`, `GF-413..418`); exact Euler cube/product word counts (`GF-407`, `GF-408`); kernel-verified actual-digit Lambert spectrum & `11`-frequency separation at `1`-freq $10/17$ (`GF-455`, `GF-456`) | `Kernel-verified` (`GF-455`, `GF-456`) and `Lean-supported paper proof` (`GF-364`, `GF-365`). **Wall broken in §3 below:** `GF-410`/`GF-411` had zero single-multiplier exclusions for base-4 digits `0, 3`, base 5, and base 10, and no 2-variable logarithmic exclusions. |
| **6. Classical Target Theorems & Barriers ($\sqrt{2}$, $\varphi$, $\pi$, $e$)** | `GF-461`, `GF-464`, `GF-465` | Quadratic carry-parity convolution + Ridout (`GF-461`); dyadic `GF-183` + diagonal Padé denominators (`GF-464`); BBP/Machin/Chudnovsky chains (`GF-465`) | $\liminf C_e(N;\alpha)/\sqrt{N} \ge \sqrt{2H}$, $\limsup \ge \sqrt{8/\pi}$ for all quadratic integers & $\sqrt{\kappa(q)H}$ in general (`GF-461`); all-$N$ $T_e(N) \ge \lfloor\log_2 N\rfloor$ & $\lambda(e) = 1 - \liminf(\log_2 |\rho_N|)/N$ (`GF-464`); sharp iff BBP window $L(n) \approx 2.164n$, BBP+Machin gauge persistence, Lindemann Chudnovsky rigidity (`GF-465`) | `Lean-supported paper proof` (`GF-461`) and `Paper proof` (`GF-464`, `GF-465`). **Sharp barriers:** `BA-230` (`GF-461`), `BA-229` (`GF-464`), `BA-228` (`GF-465`). |

### 1.2 Arithmetic Research Engine & `research_tools.py` Availability Audit

Following `.agents/skills/arithmetic-research-engine/SKILL.md` strictly in read-only mode:
1. **Engine Catalogue Status (`python -B scripts/arithmetic_research_engine.py catalog`):**
   - Returned `{"data_root_status": "missing", "databases": []}`.
   - Both `ARITHMETIC_ENGINE_DATA_DIR` and `ARITHMETIC_ENGINE_API_URL` are unset in the local Windows environment. Consequently, **no permanent SQLite run database or live query API is mounted locally**, and coverage of external/Hail production databases is **unknown** (reported honestly; no writer or migration commands were invoked).
2. **Registered Engine Adapters (`python -B scripts/arithmetic_research_engine.py adapters`):**
   - `44` adapters registered (`43` active `finite_arithmetic: true` verifiers + `1` planned `approximation-family`). Key synthesis-relevant adapters include `rational-log`, `log-identity`, `log-pareto`, `log-dual`, `log-chamber`, `log-system-exclusion`, `legendre-window`, `ln2-transition-menu`, `ln2-twelve-node-endpoint`, `taylor-transition-recurrence`, `bbp-polylog`, `gaussian-arctangent`, `gaussian-log`, `quadratic-l-value`, `quadratic-digit-law`, `quadratic-word-law`, `phase45-stoneham`, `phase46-coverage-transfer`, `phase46-digit-word-hit`, `phase46-missing-digit-model`, `phase46-order-lift`, `phase46-stationary-lp`.
3. **Standalone Exact Verifier CLI ([`scripts/research_tools.py`](../../scripts/research_tools.py)):**
   - Provides exact zero-float utilities for `digits`, `stationary` (LP primal/dual verification via `phase29_constraint_synthesis`), `frontier` (monotone rational enclosures), `arrivals` (exact column carry conservation), `closure` (`carry`, `signed-borrow`, `naf-floor`), `synthesis` (24+ exact certificate subcommands including `entropy_rank`, `carry_dual`, `reset_check`, `log-identity`, `log-pareto`, `log-dual`, `quadratic-word-law`, `coupled-recoding`, `stern-residues`, `kempner-mahler`), plus `audit_zero_float` (used directly to audit our own Phase 51 verifier).

---

## 2. Track F1: Common-Target Proof-Obligation Graphs

Every arrow below is verified against the exact theorem hypotheses in `docs/registry/GF.toml` and `docs/registry/CC.toml`. Solid arrows (`==>`) are proved implications; dashed arrows (`-.->`) mark the **exact single missing mathematical estimate** standing between current knowledge and the next benchmark tier.

### 2.1 Target 1: $\sqrt{2}$ (`BC-01`; `OB-01`–`OB-04` Open)

```text
[Exact Arithmetic]  x^2 + 2x - 1 = 0 (x = sqrt(2)-1),  Pell norm P_n^2 - 2 Q_n^2 = (-1)^n
       |
       +---> [Binary Carry-Parity Convolution + Ridout (Ext.)] (GF-461, Lean+Paper)
       |        ==> liminf C_e(N)/sqrt(N) >= sqrt(2H) > sqrt(2) (paper component),  limsup >= sqrt(8/pi)  (e in {0,1})
       |        --- BLOCKED past sqrt(N) by BA-230 (local carry-2 ceiling)
       |
       +---> [Pell-Ostrowski Doubling Automaton & 7-Carry Transducer] (GF-68 Lean, GF-73 Lean+Paper)
       |        ==> D^+(sqrt(2); 2) < 1  <==>  lower density of {n : k_Pell(2^n) = 1} > 0
       |                                  <==>  positive lower density of binary transitions (CC-04 Lean / GF-322 Lean+Paper)
       |                                  <==>  limsup unweighted geom. mean J_n/2^n < sqrt(c) (GF-184)
       |        -.-> MISSING #1 (Binary D^+ < 1): lower density {n : k_Pell(2^n) = 1} > 0
       |
       +---> [Ternary Norm Recurrence & Affine/Pell Unit Links] (GF-461, GF-410, NEW F2.1-F2.4)
       |        ==> All-modulus 02-cycle obstruction (BA-230); periodic match cap 3^t < 4*3^n*(3^p-1)^2
       |        ==> Exact tuple identity: C_1(N; sqrt(2)) + C_1(N; sqrt(2)+1/2) + C_1(N; sqrt(8)) = N (NEW F2.1)
       |        ==> Simultaneous counts: 2*C_1(N; sqrt(2)) + C_1(N; sqrt(8)) >= T_3(N; sqrt(2)) = Omega((log N)^{3/2}/sqrt(log log N)) (NEW F2.2 + BE08)
       |        ==> Base-4 all-digit Pell triple (delta, delta^2, delta^-2) >= Omega((log N)^{3/2}/sqrt(log log N)) (NEW F2.4)
       |        -.-> MISSING #2 (OB-02 / EOP-13): exclude aperiodic {0,2}-Cantor tails for single x^2=2, OR limsup_N max_{h=1,2}|F_h(N;sqrt(2))| < 1/4 (GF-462)
       |
       +---> [Normality Order Ladder] (GF-58 Lean, GF-312..314/GF-357 Lean+Paper, GF-405/GF-409)
                ==> Normality equivalent across all irrationals in Q(sqrt(2)) (GF-58 Lean)
                -.-> MISSING #3: first-order binary phase mean -> 1/2 (GF-300 Lean) + anchored Walsh contrasts -> 0 (GF-313 Lean)
```

### 2.2 Target 2: $\varphi = (1+\sqrt{5})/2$ (`BC-04`; Linked to `BC-03` $\sqrt{5}$ via $\{2\varphi\} = \{\sqrt{5}\}$)

```text
[Exact Arithmetic]  x^2 + x - 1 = 0 (x = phi-1),  {phi^2}={phi}, {phi^-2}={-phi}, {phi^3}={2*phi}={sqrt(5)}, {phi^4}={3*phi}, {phi^-4}={-3*phi}
       |
       +---> [Binary Carry-Parity Convolution + Ridout (Ext.)] (GF-461, Lean+Paper)
       |        ==> liminf C_e(N; phi)/sqrt(N) >= sqrt(2H) (paper component),  limsup >= sqrt(8/pi)  (e in {0,1})
       |
       +---> [Zeckendorf Ground-Index Criterion] (CC-07 Lean, GF-62 Paper)
       |        ==> D^+(phi; 2) < 1  <==>  exists K, eta>0: lower density of {n : k_Zeck(2^n) <= K} >= eta
       |        -.-> MISSING #1 (Binary D^+ < 1): bounded-Zeckendorf-index positive lower density
       |
       +---> [Algebraic Unit-Power & Benchmark-Pair Coupling] (GF-410, NEW F2.1, F2.2, F2.4)
       |        ==> Base 3 (d=1): C_1(N; phi) + C_1(N; phi+1/2) + C_1(N; sqrt(5)) = N  (NEW F2.1)
       |        ==> Base 3 (d=1): 2*C_1(N; phi) + C_1(N; sqrt(5)) >= T_3(N; phi) = Omega((log N)^{3/2}/sqrt(log log N))  (NEW F2.2 + BE08)
       |        ==> Base 4 (d in {0,3}): (phi, phi^-2, sqrt(5)) obeys T_4(N; phi) <= 3(C_d(phi)+C_d(phi^-2)+C_d(sqrt(5))) + 1  (NEW F2.2/F2.4);
       |            Base 4 (d in {1,2}): subpair (phi, sqrt(5)) obeys T_4(N; phi) <= 4(C_d(phi)+C_d(sqrt(5))) + 2
       |        ==> Base 4 (ALL d): C_d(N; phi) + C_d(N; phi+1/3) + C_d(N; phi+2/3) + C_d(N; phi^-4) = N  (NEW F2.1)
       |        -.-> MISSING #2: single-constant ternary 1 (limsup_N max_{h=1,2}|F_h(N;phi)| < 1/4) or base-4 digit 0 (limsup_N max_{h=1,2,3}|F_h| < sqrt(5)-2, GF-462)
```

### 2.3 Target 3: $\ln 2$ (`BC-09`; `OB-10`–`OB-14` Open)

```text
[Exact Arithmetic]  ln 2 = sum_{n>=1} 1/(n 2^n)  =  alpha_{2,3} + R  =  lim V_m/U_m (Legendre)  =  24-node dyadic (GF-264 Lean; rates GF-265)
       |
       +---> [Taylor Numerator / Wrap / Unwrapped-Mass Chain] (CC-05, GF-182, GF-283, GF-301..302, GF-347..352)
       |        ==> T_2(N; ln 2) >= floor(log_34 N) - K (CC-05 Lean); unwrapped shifts >= 0.5928 (ln N)^2 (GF-348)
       |        ==> Exact wrap/carry recovery (GF-301, GF-347 Lean); odd-cutoff recurrence (GF-351)
       |        --- BLOCKED by BA-219 (free-center enclosures), BA-221 (ln 2 + Q gauge invariance, GF-454), GF-303/GF-352 (protected primes)
       |
       +---> [Anchored Taylor-Legendre + Rational-Phase Fourier Chain] (GF-284, GF-447, GF-462, GF-463)
       |        ==> Base-4 digit 0 inf. often <==> {R_{2n}} in [1/32, 1/4) i.o. <==> {4^n V_n/U_n} in [1/32, 1/4) i.o. (GF-447)
       |        ==> |F_h(N; ln 2) - F_h^{rat}(N)| <= (2*pi*|h|/N)(1 + (1/2)log(2N-1))  (GF-463)
       |        ==> limsup_N max_{h=1,2,3} |F_h^{rat}(N)| < sqrt(5)-2 ==> pos. lower freq. of base-4 digit 0 (GF-462 Lean + GF-463)
       |        ==> limsup_N max_{h=1,2,3} |F_h^{rat}(N)| < 2472/15445 ==> ALL base-4 digits pos. lower freq. (GF-462 paper+cert; Lean verifies 5/48) ==> D^+(ln 2; 2) < 1 (CC-04 Lean)
       |        -.-> MISSING #1 (OB-12): limsup_N max_{h=1,2,3} |F_h^{rat}(N)| < sqrt(5)-2  OR  D_{2n}/32 <= A_{2n} mod D_{2n} < D_{2n}/4 i.o.
       |
       +---> [Normal-Core + Growing-Head + Entropy Chain] (ST-08, GF-197, GF-245, GF-285..286, GF-306, GF-353, GF-463)
       |        ==> Full heads F_S normal (power saving up to (log N)(log log N)/log log log N; log saving up to (log N)(log log N)^2/log log log N, GF-285); smooth F_{S,y} at S=(log N)^A
       |        ==> Entropy triangle (GF-197) + sharp ln 2 = alpha_{2,3} + R budget: h(rho) + h(kappa) >= log 4 (GF-463)
       |        --- BLOCKED by BA-128/BA-137 (Fouvry/stride ceiling), BA-227 (h(rho) >= log(4/3) permits zero-avoiders), GF-286 (4-ray dichotomy)
       |        -.-> MISSING #2: Dim_FS^{(4)}(ln 2 - alpha_{2,3}) < log_4(4/3), OR joint law of ({4^n alpha_{2,3}}, {4^n R})
       |
       +---> [Logarithmic Multi-Constant Constraints (aggregate tuple hits)] (NEW F2.1, F2.2, F2.3)
                ==> Base 3 (d=1): C_1(N; ln 2) + C_1(N; ln 2+1/2) + C_1(N; ln 4) = N (NEW F2.1)
                ==> Base 3 (d=1): (ln 2, ln 3, ln 6, ln(3/2)) >= (1/log(5.116201)-o(1)) log N hits (NEW F2.3)
                ==> Base 4 (d=0): (ln 2, ln 32, ln 128) >= (1/(5*log(3.574554))-o(1)) log N hits;
                                  (ln 2, ln 4, ln 8, ln 64) >= (1/(4*log(3.574554))-o(1)) log N hits (NEW F2.2)
```

### 2.4 Target 4: $\pi$ (`BC-08`; `OB-05`–`OB-09` Open)

```text
[Exact Arithmetic]  BBP sum_k r_k/16^k (CC-08 Lean),  Machin 2*atan(1/3)+atan(1/7)=pi/4 (CC-12),  Chudnovsky 426880*sqrt(10005)/S
       |
       +---> [BBP Hex Window & Gauge Analysis] (CC-08 Lean, GF-50, GF-60, GF-174, GF-207, GF-269, GF-465)
       |        ==> Exact BBP lattice window exists for ALL reals iff 16^L < E_n(u_{n+L} - l_{n+L}), L(n) ~ 2.164 n (GF-465)
       |        ==> Unbounded BBP + even-Machin chains invariant on pi + Z_{(2)} (BA-228)
       |        ==> Reciprocal Chudnovsky pairing rigid ((q,tau)=(0,0) via Lindemann, GF-465), but sqrt(10005) breaks rational lattice
       |        -.-> MISSING #1 (Hex digits): non-gauge-invariant location of H_n mod E_n breaking Z_{(2)} translation
       |
       +---> [Decimal-7 & Base-10 Fourier / Band Chain] (GF-104, GF-405, GF-409, GF-462, GF-465, NEW F2.1-F2.2)
       |        ==> BBP vs Machin decimal floor disagreement <==> {10^n pi} in [r_B, r_A) on GF-104 positive-density band (GF-465)
       |        ==> limsup_N max_{1<=h<=9} |F_h(N; pi)| < 22/1113 ==> pos. lower freq. of ALL decimal digits incl. 7 (GF-462 paper+cert)
       |        ==> Moment-Farkas: uniform first 8 power moments force decimal 7 >= 1/14 (GF-409)
       |        ==> Exact base-10 tuple laws (aggregate hits across the tuple; does not solve single-constant OB-08):
       |            sum_{k=0}^8 C_7(N; pi+k/9) + C_7(N; -9*pi) = N (NEW F2.1);
       |            signed 9-tuple & positive 14-tuple (T_max=4 => T_10 <= 6K+4) force >= (1/(6*log(7.103206))-o(1)) log N decimal 7s (NEW F2.2)
       |        -.-> MISSING #2 (OB-08): infinitely many GF-104 band disagreements, OR limsup_N max_{1<=h<=9} |F_h(N; pi)| < 22/1113
```

### 2.5 Target 5: $e$ (`BC-16`; `OB-15`–`OB-19` Open)

```text
[Exact Arithmetic]  e = sum_{k>=0} 1/k! (CC-09 Lean),  CF = [2; 1, 2, 1, 1, 4, 1, ...],  Diagonal Pade D_k (GF-276, GF-464)
       |
       +---> [Restricted-Denominator & All-N Binary Transitions] (GF-173, GF-183, GF-194, GF-464)
       |        ==> |e - a/(m*b^n)| > 1/(3*m^2*b^{2n}) for all b with gcd(b,30)>1, up to m <= exp(exp(gamma*n)) (GF-183, GF-194)
       |        ==> T_e(N) >= floor(log_2 N) for EVERY N >= 1 (GF-464; sharp within bounded-type/pure-dyadic class by BA-229!)
       |        ==> Exact Pade reduction: lambda(e) = 1 - liminf (log_2 |rho_N|)/N,  D_{k-1}*rho_N = (-1)^{k-1} 2^{N+1} (mod D_k) (GF-464)
       |        -.-> MISSING #1 (Beyond OB-15): liminf_{N->infty} (log_2 |rho_N|)/N > 0  (breaks BA-229, forces lambda(e) < 1; super-log T_e needs stronger growth)
       |
       +---> [Base-3 / Base-4 / Base-10 Occurrence & Tuple Chains (aggregate tuple hits)] (GF-405, GF-406, GF-462, NEW F2.1-F2.3)
       |        ==> Even lambda = 0 permits avoiding any prescribed base-4 digit (BA-229 via 2R and Kempner shifts)
       |        ==> Base 3: 2*C_1(N; e) + C_1(N; 2e) >= T_3(N; e) >= (1/log 2 - o(1)) log N (GF-183 + NEW F2.2, zero external input beyond GF-183)
       |        ==> Base 4 (d=0,3): T_4(N; e) <= 3(C_d(N; e)+C_d(N; -e)+C_d(N; 2e)) + 1 (NEW F2.2); positive (e, 5e, 7e) (5K+3) & (e, 2e, 3e, 6e) (4K+2)
       |        ==> Base 10 (d=7): signed 9-tuple & positive 14-tuple (6K+4) >= (1/(6*log 2) - o(1)) log N decimal 7s (NEW F2.2 + mu(e)=2)
       |        -.-> MISSING #2 (OB-17): limsup_N max_{h=1,2,3} |F_h(N; e)| < sqrt(5)-2 (outer digits 0,3, GF-462 Lean) or < 2472/15445 (all 4 digits, GF-462 paper+cert; Lean 5/48)
```

### 2.6 Four Concrete Multi-Theorem Combinations (Compatible Hypotheses & Observation Scales)

| # | Target(s) | Theorems Combined | (i) Already-Established Hypotheses | (ii) Exact Combined Conclusion | (iii) Single Sharpest First Missing Estimate |
| --- | --- | --- | --- | --- | --- |
| **C1** | $\ln 2$ (`BC-09`) | `GF-463` + `GF-462` (`Lean+Paper`) + `CC-04` (`Lean`) / `GF-322` (`Lean+Paper`) + `GF-447` | Exact rational-phase Fourier transfer $\|F_h(N;\ln 2) - F_h^{\mathrm{rat}}(N)\| \le \frac{2\pi\|h\|}{N}(1+\frac{1}{2}\log(2N-1)) \to 0$ on aligned base-4 shifts (`GF-463`); kernel-verified strict base-4 outer threshold $\sqrt{5}-2$ and simultaneous $5/48$, plus paper+certificate simultaneous bound $\tau_{\mathrm{all}}^*(4;\{1,2,3\}) \ge 2472/15445$ (`GF-462`); $D^+(\ln 2; 2) < 1 \iff$ positive lower transition density (`CC-04` Lean / `GF-322`). | Proving $\limsup_N \max_{h\in\{1,2,3\}} \|F_h^{\mathrm{rat}}(N)\| < \sqrt{5}-2$ unconditionally establishes **positive lower frequency of base-4 outer digits `0` and `3` in $\ln 2$** (solving `OB-12` and breaking `BA-219`, `BA-221`, `BA-226`); strengthening the same strict limsup bound to $< 2472/15445$ (or $< 5/48$ purely in Lean) forces positive lower frequency of all four base-4 digits (`01` and `10` aligned binary transitions included), hence **$D^+(\ln 2; 2) < 1$** via `CC-04`. | $\limsup_{N\to\infty} \max_{h\in\{1,2,3\}} \left\|\frac{1}{N}\sum_{n<N} e\!\left(\frac{h A_{2n}}{D_{2n}}\right)\right\| < \sqrt{5}-2$ (purely finite-denominator rational exponential sum over Taylor numerators $A_{2n} \bmod \mathrm{lcm}(1,\dots,2n)$). |
| **C2** | $\ln 2$ (`BC-09`) | `ST-08` + `GF-285` + `GF-197` + `GF-463` + `GF-306`/`GF-353` | Binary Stoneham normality of $\alpha_{2,3}$ (`ST-08`, lifting to base 4 by the base-power theorem); growing-head normality of full heads $F_S$ (power saving up to $S \ll (\log N)(\log\log N)/\log\log\log N$; logarithmic saving up to $S \ll (\log N)(\log\log N)^2/\log\log\log N$, `GF-285`); finite-window entropy triangle & quantitative Pinsker floor (`GF-197`); sharp base-4 entropy budget $h(\rho) + h(\kappa) \ge \log 4$ (`GF-463`). | Any strict upper bound $\mathrm{Dim}_{\mathrm{FS}}^{(4)}(\ln 2 - \alpha_{2,3}) < \log_4(4/3) \approx 0.2075$ forces every base-4 empirical limit measure $\kappa$ of $\ln 2$ (including along subsequences minimizing each digit's frequency) to have entropy $h(\kappa) > \log 3$, strictly exceeding the maximum entropy $\log 3$ of any 3-digit base-4 subshift, yielding **positive lower frequency of every base-4 digit** (solving `OB-12`, breaking `BA-227`) and, for sufficiently small $\mathrm{Dim}_{\mathrm{FS}}$, explicit $D^+(\ln 2; 4) < 1$ via `GF-197`'s Pinsker bound. (Note: a growing normal head $F_S$ alone does **not** imply an upper-dimension bound on the fixed remainder $R = \ln 2 - \alpha_{2,3}$.) | $\mathrm{Dim}_{\mathrm{FS}}^{(4)}(\ln 2 - \alpha_{2,3}) < \log_4(4/3)$ (or joint orbit-law control of $(\{4^n \alpha_{2,3}\}, \{4^n R\})$). |
| **C3** | $\sqrt{2}$, $\varphi$, $\sqrt{5}$ (`BC-01`, `BC-03`, `BC-04`) | `GF-68` (`Lean`) / `CC-07` (`Lean`) + `CC-04` (`Lean`) / `GF-322` + `GF-461` (`Lean+Paper`) + **NEW F2.2 / F2.4** | Kernel-verified **binary** ($2^n$) Pell/Zeckendorf ground-index $\iff D^+(\alpha;2) < 1$ equivalences (`GF-68`, `CC-07`); $\sqrt{N}$-scale binary digit counts (`GF-461`, with $\sqrt{2H}$ in its paper component); exact pointwise transition-to-digit inequalities $2C_1(N;\alpha)+C_1(N;2\alpha) \ge T_3(N;\alpha)$, $3(C_d(\alpha)+C_d(-\alpha)+C_d(2\alpha))+1 \ge T_4(N;\alpha)$ ($d\in\{0,3\}$), and $4(C_d(\alpha)+C_d(2\alpha))+2 \ge T_4(N;\alpha)$ ($d\in\{1,2\}$) (F2.2/F2.4). | At $b = 2$, positive lower density of $2^n$-Ostrowski ground returns gives $D^+(\alpha; 2) < 1$ (`GF-68`/`CC-07`). At $b \in \{3, 4\}$, any asymptotic upgrade to $T_b(N; \alpha)$ transfers **at the same base $b$ and with zero loss of exponent** to the **sum** of digit counts across $(\varphi, \sqrt{5})$, $(\sqrt{2}, \sqrt{8})$ ($b=3, d=1$) and $(\varphi, \varphi^{-2}, \sqrt{5})$, $(\delta, \delta^2, \delta^{-2})$ ($b=4$, all $d$). In particular, a linear lower bound $T_3(N;\varphi) \ge cN$ forces **positive upper frequency** of ternary `1` in at least one of $\varphi, \sqrt{5}$ (positive lower frequency in a fixed stream requires separate control). | Positive lower density of $\{n : k_{\mathrm{Pell}}(2^n) = 1\}$ (for $D^+(\sqrt{2};2) < 1$), or a super-$(\log N)^{3/2}$ lower bound on $T_3(N; \varphi)$ / $T_3(N; \sqrt{2})$ (upgrading simultaneous ternary `1` counts past Bugeaud–Evertse). |
| **C4** | $e$, $\pi$ (`BC-16`, `BC-08`) | `GF-464` + `GF-183`/`GF-194` + `GF-465` + `GF-104` + `GF-404`/`GF-405` (`Lean`) + `GF-462` + **NEW F2.2** | Exact binary Padé residue identity $\lambda(e) = 1 - \liminf (\log_2 \|\rho_N\|)/N$ (`GF-464`); multi-base dyadic/ternary/quinary bound (`GF-183`/`GF-194`); BBP-vs-Machin decimal disagreement $\iff \{10^n\pi\} \in [r_B, r_A)$ (`GF-465`/`GF-104`); guarded-window transfer (`GF-404` Lean); base-10 Fourier bound $\tau_{\mathrm{all}}^*(10) \ge 22/1113$ (`GF-462` paper+cert); base-10 signed 9-tuple & positive 14-tuple transition inequalities $T_{10} \le 6K+4$ (F2.2). | For $e$: $\liminf (\log_2 \|\rho_N\|)/N > 0$ is equivalent by `GF-464` to $\lambda(e) < 1$ (breaking `BA-229` on binary runs; note that stronger binary logarithmic constants or superlogarithmic growth of $T_e(N)$ are distinct, stronger statements, and binary Padé bounds do not transfer automatically to $T_3, T_4, T_{10}$). For $\pi$: $\limsup_N \max_{1\le h\le 9}\|F_h(N;\pi)\| < 22/1113$ forces positive lower frequency of all 10 decimal digits (`OB-08`), while infinitely many ordered-band BBP/Machin floor disagreements provide the recorded `GF-104` decimal-7 occurrence route (without by themselves proving hex numerator localization or breaking every BBP/Machin gauge). | For $e$: $\liminf_{N\to\infty} (\log_2 \|\rho_N\|)/N > 0$ on diagonal Padé residues $\rho_N \bmod D_k$. For $\pi$: $\limsup_N \max_{1\le h\le 9}\|F_h(N;\pi)\| < 22/1113$ or non-gauge-invariant BBP numerator location mod $E_n$. |

---

## 3. Track F2: Simultaneous Affine, Additive–Multiplicative, and Nonlinear Digit Exclusions (NEW THEOREMS)

In `GF-410` and `GF-411`, single-pair carry transducers $(x, mx+r)$ achieved zero entropy for ternary digits ($m=2,5,6,\dots$) and quaternary interior digits `1, 2` ($m=2,8$), but hit **complete walls** for:
- base-4 outer digits `0, 3` (no single multiplier $2 \le m \le 30$ excludes irrationals),
- base 5 (no single multiplier $2 \le m \le 15$ excludes irrationals for any digit),
- base 10 (every single multiplier $2 \le m \le 8$ has $\dim_H > 0.89$),
- two-variable logarithmic tuples such as $(\ln 2, \ln 3, \ln 6, \ln(3/2))$,
- quantitative digit-count lower bounds beyond qualitative "infinitely often".

The four theorems below **break every one of those walls unconditionally**, with complete elementary proofs and exact zero-float finite certificates in [`scripts/phase51_f_synthesis_obligations_neon.py`](../../scripts/phase51_f_synthesis_obligations_neon.py).

### 3.1 Theorem F2.1 — Universal Exact Additive–Multiplicative Digit-Partition Identity

**Theorem F2.1 (`Paper proof` + `Finite certificate`).** *Fix an integer base $b \ge 2$, a digit $d \in \{0, \dots, b-1\}$, and a real number $x \in \mathbb{R}$. Let $d_n(y) = \lfloor b \{b^{n-1} y\} \rfloor \in \{0, \dots, b-1\}$ denote the $n$-th canonical fractional base-$b$ digit of $y$, and $C_d(N; y) = \#\{1 \le n \le N : d_n(y) = d\}$.*

1. *(Pointwise Bijection)* *For every real $x$ (including canonical rational boundaries) and every position $n \ge 1$, the $b - 1$ base-$b$ digits*
   $$\left\{ d_n\!\left(x + \frac{k}{b-1}\right) : 0 \le k \le b - 2 \right\}$$
   *are pairwise distinct and omit precisely one digit in $\{0, \dots, b-1\}$, namely $b - 1 - d_n\big((b-1)x\big)$.*
2. *(Exact Prefix Conservation Law)* *For every real $x$ and every $N \ge 1$,*
   $$\sum_{k=0}^{b-2} C_d\!\left(N;\, x + \frac{k}{b-1}\right) + C_{b-1-d}\big(N;\, (b-1)x\big) \;=\; N.$$
   *Moreover, whenever $b^n(b-1)x \notin \mathbb{Z}$ for all $1 \le n \le N$ (in particular for every irrational $x$), reflection $d_n(-(b-1)x) = b - 1 - d_n((b-1)x)$ gives equivalently*
   $$\sum_{k=0}^{b-2} C_d\!\left(N;\, x + \frac{k}{b-1}\right) + C_d\big(N;\, -(b-1)x\big) \;=\; N.$$
   *(At a rational boundary where $b^n(b-1)x \in \mathbb{Z}$, the unsigned identity still holds while the signed reflection form can fail; e.g., at $b=3, x=1/6, N=1, d=1$, the shifted digits are $0, 2$, $d_1(2x)=1$, and $d_1(-2x)=2$.)*

*Proof.* Fix $n \ge 1$ and put $u = \{b^{n-1} x\} \in [0, 1)$. Because $b^{n-1} \equiv 1 \pmod{b-1}$, we have $\{b^{n-1}(x + \frac{k}{b-1})\} = \{u + \frac{k}{b-1}\}$ for every $k$. Write $(b-1)u = m + w$ with $m \in \{0, \dots, b-2\}$ and $w = \{(b-1)u\} = \{b^{n-1}(b-1)x\} \in [0, 1)$. Then $u = \frac{m+w}{b-1}$, so as $k$ ranges over $\{0, \dots, b-2\}$, the shifted phases $\{u + \frac{k}{b-1}\}$ are precisely the $b - 1$ numbers $\frac{j+w}{b-1}$ for $j = 0, \dots, b-2$. Set $e = d_n((b-1)x) = \lfloor bw \rfloor \in \{0, \dots, b-1\}$ and $\theta = \{bw\} \in [0, 1)$. Then
$$b \cdot \frac{j + w}{b-1} = j + \frac{j + e + \theta}{b-1}.$$
- For $0 \le j \le b - 2 - e$, we have $0 \le j + e + \theta < b - 1$, so the floor is $j$, covering $\{0, 1, \dots, b - 2 - e\}$.
- For $b - 1 - e \le j \le b - 2$, we have $b - 1 \le j + e + \theta < (b-2) + (b-1) + 1 = 2(b-1)$, so the floor is $j + 1$, covering $\{b - e, b - e + 1, \dots, b - 1\}$.

The union of these two disjoint sets is $\{0, \dots, b-1\} \setminus \{b - 1 - e\}$, proving (1) for every real $x$ (including $b = 2$ and canonical rational boundaries). Consequently, at each position $n$, $\sum_{k=0}^{b-2} \mathbf{1}_{d_n(x + k/(b-1)) = d}$ equals $0$ when $d_n((b-1)x) = b - 1 - d$ and equals $1$ otherwise. Summing over $1 \le n \le N$ gives the unsigned identity in (2); when $b^n(b-1)x \notin \mathbb{Z}$, $d_n(-(b-1)x) = b - 1 - d_n((b-1)x)$ gives the signed form. $\square$

**Corollary F2.1 (Unconditional Named-Constant Consequences).**
1. *(Universal Positive Upper Frequency $\ge 1/b$, Zero External Inputs)* For every irrational $x$, base $b \ge 2$, and digit $d$, at least one of the $b$ numbers $\{x + \frac{k}{b-1} : 0 \le k \le b-2\} \cup \{-(b-1)x\}$ has $\limsup_{N\to\infty} C_d(N; \cdot)/N \ge \frac{1}{b}$. In odd base $b$ at the middle digit $d = \frac{b-1}{2}$, $b - 1 - d = d$, so **no negative sign is needed**:
   - **Base 3, digit `1` (`BC-04` + `BC-03`):** since $\{2\varphi\} = \{\sqrt{5}\}$, $C_1(N; \varphi) + C_1(N; \varphi + \frac{1}{2}) + C_1(N; \sqrt{5}) = N$ for all $N \ge 1$; at least one has upper ternary `1`-frequency $\ge \frac{1}{3}$.
   - **Base 3, digit `1` (`BC-09`):** $C_1(N; \ln 2) + C_1(N; \ln 2 + \frac{1}{2}) + C_1(N; \ln 4) = N$; at least one has upper ternary `1`-frequency $\ge \frac{1}{3}$.
   - **Base 3, digit `1` (`BC-01`):** $C_1(N; \sqrt{2}) + C_1(N; \sqrt{2} + \frac{1}{2}) + C_1(N; \sqrt{8}) = N$.
   - **Base 4, every digit $d \in \{0, 1, 2, 3\}$ (`BC-04`):** since $\{-3\varphi\} = \{\varphi^{-4}\}$, $C_d(N; \varphi) + C_d(N; \varphi + \frac{1}{3}) + C_d(N; \varphi + \frac{2}{3}) + C_d(N; \varphi^{-4}) = N$; at least one has upper base-4 digit-$d$ frequency $\ge \frac{1}{4}$.
   - **Base 10, digit `7` (`BC-08`, `BC-09`, `BC-16`):** $\sum_{k=0}^8 C_7(N; \pi + \frac{k}{9}) + C_7(N; -9\pi) = N$ (equivalently $+ C_2(N; 9\pi) = N$); at least one has upper decimal `7`-frequency $\ge \frac{1}{10}$.
2. *(Pure-Translation $\Omega(N^{1/D})$ Count at Outer Digits $d \in \{0, b-1\}$ — `External input`: Bugeaud 2012, Theorem 8.5, generalizing BBCP 2004, Theorem 7.1 to all bases $b \ge 2$)* For every algebraic irrational $\alpha$ of degree $D \ge 2$ and $d \in \{0, b-1\}$, the sum $\sum_{k=0}^{b-2} C_d(N; \alpha + \frac{k}{b-1}) = C_{\ne (b-1-d)}(N; (b-1)\alpha)$ equals the number of **nonzero** base-$b$ digits of $\pm (b-1)\alpha$, hence is $\ge c(\alpha, b) N^{1/D}$. In particular, for $\alpha \in \{\sqrt{2}, \varphi\}$:
   $$C_0(N; \alpha) + C_0(N; \alpha + \tfrac{1}{3}) + C_0(N; \alpha + \tfrac{2}{3}) \ge c\sqrt{N} \quad (\text{base 4}), \qquad \sum_{k=0}^8 C_0(N; \alpha + \tfrac{k}{9}) \ge c\sqrt{N} \quad (\text{base 10}).$$
3. *(Pure-Translation Counts at All Interior Digits)* For every $d \in \{0,\dots,b-1\}$, $\sum_{k=0}^{b-2} C_d(N; x + \frac{k}{b-1}) = C_{\ne (b-1-d)}(N; (b-1)x)$ counts every position where $(b-1)x$ avoids digit $b-1-d$. Bounding runs of the single digit $b-1-d$ directly gives $\big(\frac{1}{\log \mu(x)} - o(1)\big)\log N$ whenever $\mu(x) < \infty$, while $C_{\ne (b-1-d)}(N; (b-1)x) \ge \frac{1}{2} T_b(N; (b-1)x)$ gives $\Omega((\log N)^{3/2}/\sqrt{\log\log N})$ for algebraic $\alpha$ (`External input`: Bugeaud–Evertse 2008).

*Finite certificate:* Verified on `1,393` rational grid points across $b \in \{2,3,4,5,6,7,10\}$ and `1,850` certified digit positions (`85` exact prefix count identities) across $\sqrt{2}, \varphi, \ln 2, \pi, e$ in bases $3, 4, 10$.

---

### 3.2 Theorem F2.2 — Geometric Interval-Refinement Carry Automaton & Quantitative Transition Bounds

**Theorem F2.2 (`Paper proof` + exact `Finite certificate`).** *Fix an integer base $b \ge 2$ and a finite collection of affine maps $y_i = m_i x + r_i$ ($i = 1, \dots, s$; $m_i \in \mathbb{Z} \setminus \{0\}$, $r_i \in \mathbb{Q} \cap [0, 1)$) with forbidden single-digit sets $F_i \subset \{0, \dots, b-1\}$. Normalize every negative multiplier $m_i = -k_i < 0$ via irrational reflection $\{-k_i x + r_i\} = 1 - \{k_i x + (-r_i \bmod 1)\}$ to $(k_i, (-r_i)\bmod 1, \{b-1-f : f \in F_i\})$.*

1. *(Linear-State Farey Interval Automaton)* *Let $\rho = (\rho_1, \dots, \rho_s)$ trace the finite forward orbit under $t \mapsto \{bt\}$. At each phase $\rho$, the realizable carry tuples $c_i = \lfloor m_i u + \rho_i \rfloor$ for irrational $u \in (0, 1)$ correspond bijectively to the elementary open intervals $I = (\ell, r)$ of the cut partition $\{ (a - \rho_i)/m_i \in (0, 1) \}$, of cardinality at most $1 + \sum_{i=1}^s |m_i|$ per phase (linear rather than $\prod |m_i|$). For irrational $x$, any contiguous avoiding block of digits $d_a \dots d_c$ of $x$ forms a directed walk in the graph $G$ whose edges $(\rho, I) \xrightarrow{d} (\rho', I')$ satisfy both the exact geometric overlap $I \cap (\frac{d+\ell'}{b}, \frac{d+r'}{b}) \ne \varnothing$ and $e_i = m_i d + \lfloor b \rho_i \rfloor + c'_i - b c_i \notin F_i$ for all $i$.*
2. *(Pointwise Transition-Count Theorem, `max_cycle <= 1`)* *Suppose $G$ has zero entropy (no branching cyclic SCC) and every cyclic SCC has length $1$ (a self-loop emitting a single fixed digit). Let $T_{\max} < \infty$ be the maximum number of digit transitions ($d_t \ne d_{t+1}$) along any finite directed walk in $G$ (computed exactly by DAG dynamic programming over the condensation of $G$). Then for **every** irrational $x$ and **every** $N \ge 2$, writing $K(N) = \sum_{i=1}^s C_{F_i}(N; m_i x + r_i)$ and $T_b(N; x) = \#\{1 \le n < N : d_n(x) \ne d_{n+1}(x)\}$:*
   $$T_b(N; x) \;\le\; (T_{\max} + 2)\, K(N) + T_{\max}.$$
3. *(Periodic-Cycle Reduction via SCC-Exit Segmentation, `max_cycle = P >= 2`)* *If $G$ has zero entropy with cyclic SCCs of lengths dividing $Q = \mathrm{lcm}\{\text{cycle lengths}\}$, let $M_G$ be the maximum number of cyclic SCCs visited by any walk in the DAG condensation of $G$. Splitting each maximal avoiding block at all SCC exits decomposes it into at most $M_G$ periodic segments (each of period dividing $Q$) plus at most a graph-dependent constant number of inter-SCC / transient edges. Multiplying by $b^Q - 1$ turns the interior of every long periodic segment constant ($0$ or $b - 1$) after discarding boundedly many seam digits per segment. Hence $T_b(N; (b^Q - 1)x) = O_G(K(N) + 1)$, which gives:*
   - *for every algebraic irrational $\alpha$: $K(N) = \Omega_G((\log N)^{3/2}/\sqrt{\log\log N})$ (`External input`: Bugeaud–Evertse 2008 applied to $(b^Q-1)\alpha$);*
   - *for every irrational $x$ with $\mu(x) < \infty$: $K(N) = \Omega_G(\log N)$ (specifically $K(N) \ge \big(\frac{1}{M_G \log \mu(x)} - o(1)\big)\log N$ by iterating the start-to-end ratio $\mu(x) + \varepsilon$ across the $\le M_G$ periodic segments per block; as shown in [`R1-F-Sol`](r1-f-synthesis-review-sol.md) via $b=5, M=\{1,2,3,4\}, d=0$, an avoiding block $4^a 1^c$ can traverse two cyclic SCCs, giving an explicit irrational with $\mu(x)=3$ and $K(N) = \frac{\log N}{2\log 3} + O(1)$, so the unsegmented coefficient $1/\log\mu(x)$ requires a one-segment-per-hit bound).*
4. *(Direct Hand Inequality for Ternary Doubling; Tight Base-4 Bound)* *For $(b=3, d=1, M=\{1, 2\})$:*
   $$T_3(N; x) \;\le\; 2\,C_1(N; x) + C_1(N; 2x).$$
   *For $(b=4, d \in \{0, 3\}, M=\{1, -1, 2\})$, part (2) with $T_{\max} = 1$ gives*
   $$T_4(N; x) \;\le\; 3\big(C_d(N; x) + C_d(N; -x) + C_d(N; 2x)\big) + 1.$$
   *(The earlier sharper claim $2K+1$ fails on prefixes, e.g. $x = (1755 + \sqrt{2}/16)/4096$ at $N=5$ has base-4 prefix `12312`, $T_4(5;x)=4$, and $K_0(5)=1$, certified in the verifier.)*

*Proof.* (1) For any irrational $u \in (0, 1)$, $m_i u + \rho_i \notin \mathbb{Z}$, so $\lfloor m_i u + \rho_i \rfloor$ is constant on each elementary open interval $I = (\ell, r)$. Writing $u = (d + u')/b$ with $u' \in I'$ requires $u \in I \cap ((d+I')/b)$; on that nonempty open intersection, $b\{m_i u + \rho_i\} = (m_i d + \lfloor b\rho_i \rfloor + c'_i - b c_i) + \{m_i u' + \rho'_i\}$ has floor $e_i$ identically.
(2) Let $1 \le h_1 < \dots < h_r \le N$ ($r \le K(N)$) be the positions where at least one stream $m_i x + r_i$ hits $F_i$. Deleting $\{h_1, \dots, h_r\}$ partitions $\{1, \dots, N\}$ into at most $r + 1$ maximal avoiding blocks. Inside each block, the digits of $x$ trace a finite walk in $G$ and therefore undergo at most $T_{\max}$ digit transitions. Each deleted index $h_j$ touches at most $2$ adjacent pairs $(h_j-1, h_j)$ and $(h_j, h_j+1)$. Summing gives $T_b(N; x) \le (r+1)T_{\max} + 2r \le (T_{\max}+2)K(N) + T_{\max}$. When $\mu(x) < \infty$, any constant run starting after position $n$ has length $\le (\mu(x)-1+o(1))n$, giving $T_b(N; x) \ge (\frac{1}{\log \mu(x)} - o(1))\log N$ and hence $K(N) \ge \big(\frac{1}{(T_{\max}+2)\log\mu(x)} - o(1)\big)\log N$.
(3) Split each maximal avoiding block at every exit from a cyclic SCC of $G$. Since $G$ has zero entropy, its condensation is a finite DAG in which every path visits at most $M_G$ cyclic SCCs and takes at most $E_G$ inter-SCC / transient edges. On each length-$\ell$ cyclic segment starting after position $n$, comparing $x$ to its periodic continuation $z$ with denominator dividing $b^n(b^Q - 1)$ gives $\|(b^Q - 1) b^n x\| \le (b^Q - 1) b^{-\ell}$. Therefore multiplication by $b^Q - 1$ makes the interior digits of $(b^Q - 1)x$ constant (`0` or `b-1`) after discarding a bounded number $C_Q$ of seam digits at each segment boundary. Counting boundary transitions across all $\le (K(N)+1) M_G$ segments and $\le (K(N)+1) E_G$ discarded edges gives $T_b(N; (b^Q - 1)x) = O_G(K(N) + 1)$, preserving the Bugeaud–Evertse order $\Omega_G((\log N)^{3/2}/\sqrt{\log\log N})$ for algebraic $\alpha$, while iterating the segment-end bound $n' \le (\mu(x) + \varepsilon) n + O(1)$ across the $\le M_G$ segments of each block gives $K(N) \ge \big(\frac{1}{M_G \log\mu(x)} - o(1)\big)\log N$ when $\mu(x) < \infty$.
(4) In base $3$, if $d_j(x), d_{j+1}(x) \in \{0, 2\}$ and $d_j(x) \ne d_{j+1}(x)$, then $c_j = \lfloor 2\{3^j x\}\rfloor$ equals $0$ when $d_{j+1}=0$ and $1$ when $d_{j+1}=2$, so $2 d_j + c_j \in \{0+1, 4+0\} = \{1, 4\}$, forcing $d_j(2x) = 1$ in both cases. Thus every `02`/`20` transition produces a `1` in $2x$, while every `1` in $x$ touches at most $2$ transitions, proving $T_3(N; x) \le 2 C_1(N; x) + C_1(N; 2x)$. For base $4$, $d \in \{0, 3\}$, and $M = \{1, -1, 2\}$, the certified 2-state automaton has $T_{\max} = 1$, so part (2) immediately gives $T_4(N; x) \le 3 K(N) + 1$. $\square$

**Certified Census Breaking `GF-410`'s Walls in Bases 3, 4, 5, and 10 (`Finite certificate`, 28 automata + 6,299 inequality checks):**

| Base $b$ | Forbidden $d$ | Affine / Multiplier Tuple $M$ | States | `max_cyc` | Exact $T_{\max}$ | Pointwise / Asymptotic Lower Bound & Named Classical Tuples |
| --- | --- | --- | --- | --- | --- | --- |
| **3** | `1` | $\{1, 2\}$ | 2 | 1 | `0` | $T_3(N;x) \le 2C_1(x)+C_1(2x)$: $(\varphi, \sqrt{5})$, $(\sqrt{2}, \sqrt{8})$, $(\ln 2, \ln 4)$, $(\pi/2, \pi)$, $(e, 2e)$ |
| **3** | `0`, `2` | $\{1, 2\}$ | 2 | 1 | `1` | $T_3(N;x) \le 3(C_d(x)+C_d(2x))+1$ on all pairs above |
| **3** | `1` | $\{1, 5\}$ | 5 | 2 | — | $Q=2$: $(\sqrt{5}, 1/\sqrt{5})$, $(\varphi, \varphi^5)$, $(\delta, \delta^3)$ (`max_cyc = 2`, cycles `0`, `2`, `20`) |
| **4** | `1`, `2` | $\{1, 2\}$ | 2 | 1 | `2` | $T_4(N;x) \le 4(C_d(x)+C_d(2x))+2$: $(\varphi, \sqrt{5})$, $(\sqrt{2}, \sqrt{8})$, $(\ln 2, \ln 4)$ |
| **4** | **`0`, `3`** | **$\{1, -1, 2\}$** (signed triple) | **2** | **1** | **`1`** | $T_4(N;x) \le 3(C_d(x)+C_d(-x)+C_d(2x))+1$: **$(\varphi, \varphi^{-2}, \sqrt{5}) = (\varphi, \varphi^{-2}, \varphi^3)$** |
| **4** | **`0`, `3`** | **$\{1, 2, -2\}$** (signed triple) | **2** | **1** | **`2`** | $T_4(N;x) \le 4K+2$: **Pell unit triple $(\delta, \delta^2, \delta^{-2})$** ($\delta = 1+\sqrt{2}$) |
| **4** | **`0`, `3`** | **$\{1, -1, 3\}$** (signed triple) | **3** | **1** | **`1`** | $T_4(N;x) \le 3K+1$: **$(\varphi, \varphi^{-2}, \varphi^4)$** |
| **4** | **`0`, `3`** | **$\{1, 5, 7\}$** (**pure positive triple!**) | **11** | **1** | **`3`** | $T_4(N;x) \le 5K+3$: **$(\ln 2, \ln 32, \ln 128)$, $(\pi, 5\pi, 7\pi)$, $(e, 5e, 7e)$** |
| **4** | **`0`, `3`** | **$\{1, 2, 3, 6\}$** (**pure positive quad!**) | **6** | **1** | **`2`** | $T_4(N;x) \le 4K+2$: **$(\ln 2, \ln 4, \ln 8, \ln 64)$, $(\pi/6, \pi/3, \pi/2, \pi)$** |
| **4** | **`0`, `3`** | $(x, 2x, x+\frac{1}{3})$ (mixed affine) | 3 | 1 | `1` | $T_4(N;x) \le 3K+1$: $(\ln 2, \ln 4, \ln 2 + \frac{1}{3})$ |
| **5** | `0`, `2`, `4` | $\{1, 2, 3, 4\}$ | 6 | 2 | — | $Q=2$: breaks `GF-410` base-5 wall (cycles include `31`; segmented F2.2(3)) |
| **5** | `1`, `3` | $\{1, 2, 4, 8\}$ (powers of 2!) | 8 | 1 | `2` | $T_5(N;x) \le 4K+2$: $(\ln 2, \ln 4, \ln 16, \ln 256)$ |
| **10** | **`7`, `2`, `4`, `5`** | **$\{1, -1, 2, -2, 3, 4, -4, 5, -5\}$** (signed 9-tuple) | **10** | **1** | **`4`** | **$T_{10}(N;x) \le 6K + 4$**: breaks `GF-410` base-10 wall for decimal `7` on tuples of $\pi, e, \ln 2, \sqrt{2}, \varphi$ |
| **10** | **`7`, `2`** | **$\{1,2,3,4,5,6,7,9,11,12,18,24,33,35\}$** (**pure positive 14-tuple!**) | **100** | **1** | **`4`** | **$T_{10}(N;x) \le 6K + 4$** with **strictly positive multiples only**! |
| **10** | `1`, `8` | $\{1, -1, 2, -2, 3, 4, -4, 5, -5\}$ | 10 | 4 | — | $Q=4$ (cycle `5247`; segmented F2.2(3)); the positive 32-tuple $\{1,\dots,32\}$ (`324` states, $T_{\max}=5$, verified in `R1-F-Sol`) also excludes |
| **10** | `0`, `9` | $\{1, -2, 3, -3, 4, 5, -5, 7, -7\}$ | 16 | 2 | — | $Q=2$ (cycle `73`) |
| **10** | `3`, `6` | $\{1,2,3,4,5,6,8,11,12,15,16,24\}$ (pure positive 12-tuple) | 54 | 6 | — | $Q=6$ (cycle `714285`); signed 15-tuple (42 states) also excludes |

*(Negative control verified simultaneously: `b=4, d=0, M={1, 2}` returns `branching=True`, matching `GF-410`.)*

---

### 3.3 Theorem F2.3 — Two-Variable Additive–Subtractive Ternary Exclusions (Zero Single-Variable Multiples)

**Theorem F2.3 (`Paper proof` + exact `Finite certificate`).** *Let $x, y \in \mathbb{R}$ be arbitrary real numbers (no algebraic or multiplicative dependence assumed) and consider the base-$3$ canonical digits of the 4-tuple $(x, y, x+y, y-x)$.*

1. *(Ternary Digit `1` — Exact 4-State Constant-Digit Lock)* *Write $c_+(j) = \lfloor \{3^j x\} + \{3^j y\} \rfloor \in \{0, 1\}$ and $c_-(j) = \lfloor \{3^j y\} - \{3^j x\} \rfloor \in \{-1, 0\}$. On every contiguous block $[a, c]$ where none of $x, y, \{x+y\}, \{y-x\}$ has ternary digit `1`, the carry state $(c_+, c_-)$ is **constant across the entire block** and locks one coordinate constant:*
   - $(c_+, c_-) = (0, 0) \implies d_j(x) = 0$ *for all $j \in [a, c]$;*
   - $(c_+, c_-) = (0, -1) \implies d_j(y) = 0$ *for all $j \in [a, c]$;*
   - $(c_+, c_-) = (1, -1) \implies d_j(x) = 2$ *for all $j \in [a, c]$;*
   - $(c_+, c_-) = (1, 0) \implies d_j(y) = 2$ *for all $j \in [a, c]$.*

   *Consequently, whenever **both** $x$ and $y$ are irrational, $(x, y, x+y, y-x)$ cannot all tail-avoid ternary digit `1`. Quantitatively, setting $K_1(N) = C_1(N; x) + C_1(N; y) + C_1(N; x+y) + C_1(N; y-x)$:*
   - *if $\mu(x), \mu(y) < \infty$, then $K_1(N) \ge \left(\frac{1}{\log \max(\mu(x), \mu(y))} - o(1)\right) \log N$;*
   - *if $x, y$ are algebraic irrationals, then $K_1(N) / \log N \to +\infty$ (`External input`: Ridout's theorem).*
2. *(Ternary Digits `0` and `2` — Stronger One-Sided Lock)* *For $d \in \{0, 2\}$, every avoiding block of $(x, y, x+y, y-x)$ allows at most $T_{\max}(x) = 1$ digit transition in $x$ (only `2...21...1` for $d=0$, and `0...01...1` for $d=2$), regardless of whether $y$ is rational or irrational! Thus for every irrational $x$, every real $y$, and every $N \ge 2$:*
   $$T_3(N; x) \;\le\; 3\big(C_d(N; x) + C_d(N; y) + C_d(N; x+y) + C_d(N; y-x)\big) + 1 \qquad (d \in \{0, 2\}).$$
3. *(Full Dual-Lock 6-Tuples)* *For every $d \in \{0, 1, 2\}$, the 6-tuples $(x, y, x+y, y-x, 2x+y, x+2y)$ and $(x, y, x+y, y-x, 2x-y, 2y-x)$ — neither containing any single-variable multiple $2x$ or $2y$ — have exact 12-state geometric carry automata whose cyclic SCCs ($4, 12, 4$ for $d=0, 1, 2$) are all length-$1$ self-loops locking **both** $x$ and $y$ constant simultaneously (whole-block constant for $d = 1$; at most $1$ and $2$ transient label-pair changes for tuples A and B respectively when $d \in \{0, 2\}$).*

*Proof of (1).* At every position $j$, $u_j = \{3^j x\}$, $v_j = \{3^j y\}$, $f_j = d_j + e_j + c_+(j) - 3 c_+(j-1) \in \{0, 1, 2\}$, and $g_j = e_j - d_j + c_-(j) - 3 c_-(j-1) \in \{0, 1, 2\}$. Assume $d_j, e_j, f_j, g_j \in \{0, 2\}$.
- If $(c_+(j-1), c_-(j-1)) = (0, 0)$: $d_j + e_j + c_+(j) \in \{0, 2\}$ forces $c_+(j) = 0$ and $(d_j, e_j) \ne (2, 2)$; meanwhile $e_j - d_j + c_-(j) \in \{0, 2\}$ forbids $(d_j, e_j) = (2, 0)$ (which gives $-2 + c_-(j) \in \{-3, -2\}$), forcing $d_j = 0$ and $c_-(j) = 0$.
- The other three states follow identically by symmetry ($x \leftrightarrow y$ and $d \mapsto 2-d$): $(0, -1)$ forces $(c_+', c_-')=(0, -1)$ and $e_j = 0$; $(1, -1)$ forces $(1, -1)$ and $d_j = 2$; $(1, 0)$ forces $(1, 0)$ and $e_j = 2$.
Thus no edge exits any of the 4 states (and boundary equality lines are resolved without changing any canonical floor on a finite block by perturbing $(x, y) \mapsto (x+2\varepsilon, y+3\varepsilon)$ for small $\varepsilon > 0$), so on any avoiding block $[a, c]$ either $x$ is constant (`0` or `2`) or $y$ is constant (`0` or `2`). Since every constant run starting at $n$ has length $\le (\max(\mu(x), \mu(y)) - 1 + o(1)) n$ (resp. $o(n)$ by Ridout for algebraic $x, y$), the logarithmic and superlogarithmic lower bounds follow immediately. Parts (2) and (3) are exact finite-graph verifications of the 4-state and 12-state 2D line-arrangement carry automata (with the $d \in \{0, 2\}$ transition maxima verified directly on the directed graphs). $\square$

**Named Classical Applications of Theorem F2.3:**
- **Logarithmic 4-tuple $(\ln 2, \ln 3, \ln 6, \ln(3/2))$** (links `BC-09` and `BC-10`): unconditionally hits ternary `1` at least $\left(\frac{1}{\log(5.116201)} - o(1)\right)\log N$ times (`External input`: Marcovecchio 2009 $\mu(\ln 2) < 3.57455391$, Bondareva–Luchin–Salikhov 2018 $\mu(\ln 3) \le 5.116201$, sharpening Wu–Wang 2014's $5.1163051$), and hits ternary `0` (and `2`) at least $\frac{1}{3} T_3(N; \ln 2) - \frac{1}{3}$ times. The 6-tuples $(\ln 2, \ln 3, \ln 6, \ln(3/2), \ln 12, \ln 18)$ and $(\ln 2, \ln 3, \ln 6, \ln(3/2), \ln(4/3), \ln(9/2))$ dual-lock both $\ln 2$ and $\ln 3$ for all three ternary digits.
- **Base-3 logarithmic 4-tuple containing $\ln 10$: $(\ln 2, \ln 5, \ln 10, \ln(5/2))$** (links `BC-09` and `BC-11` in base 3).
- **Biquadratic unit 4-tuple $(\sqrt{2}, \sqrt{3}, \sqrt{3}+\sqrt{2}, \sqrt{3}-\sqrt{2})$** (links `BC-01`, `BC-02`, and the biquadratic unit $\sqrt{3}+\sqrt{2}$ with its reciprocal $(\sqrt{3}+\sqrt{2})^{-1} = \sqrt{3}-\sqrt{2}$): hits ternary `1` $\omega(\log N)$ times (Ridout), and ternary `0, 2` $\Omega((\log N)^{3/2}/\sqrt{\log\log N})$ times (Bugeaud–Evertse)!
- **Transcendental 4-tuple $(e, \pi, \pi+e, \pi-e)$** (taking $x = e, y = \pi$, linking `BC-16` and `BC-08`): hits ternary `1` at least $\left(\frac{1}{\log(7.103206)} - o(1)\right)\log N$ times (`External input`: Zeilberger–Zudilin 2020 $\mu(\pi) \le 7.103205334137$, $\mu(e)=2$).

*Finite certificate:* Exact 2D line-arrangement automata certified for all 9 systems (`4-tuple`, `6-tuple A`, `6-tuple B` $\times$ $d \in \{0,1,2\}$), `2,048` avoiding blocks extracted from `1,024` sampled Cantor-pair truncations, and `87` classical pair checks on $(\ln 2, \ln 3)$, $(\sqrt{2}, \sqrt{3})$, and $(e, \pi)$.

---

### 3.4 Theorem F2.4 — Nonlinear Algebraic–Reciprocal & Quadratic-Square Digit Exclusions

**Theorem F2.4 (`Paper proof` + `Finite certificate` + `External input` Bugeaud–Evertse 2008).** *Combining Theorem F2.2 (using the segmented proof F2.2(3) for periodic cases) with exact algebraic relations yields aggregate nonlinear pair/triple digit lower bounds $\Omega((\log N)^{3/2}/\sqrt{\log\log N})$ for:*

1. *(Square-Root Reciprocals)* *For every nonsquare integer $n \ge 2$, $\sqrt{n} = n \cdot (\sqrt{n})^{-1}$. Whenever $m = n$ is a zero-entropy multiplier in base $b$ for digit $d$ (in particular $n \in \{2, 5, 6, 8, 11, 14, 15, 18, 24, 26\}$ for base-3 digit `1`, plus $n \in \{17, 23\}$ for base-3 digits `0, 2`; $n \in \{2, 8\}$ for base-4 digits `1, 2`), the reciprocal pair $(\sqrt{n}, 1/\sqrt{n})$ obeys $C_d(N; \sqrt{n}) + C_d(N; 1/\sqrt{n}) = \Omega((\log N)^{3/2}/\sqrt{\log\log N})$.*
2. *(Quadratic Squares)* *For every real quadratic irrational $\alpha$ satisfying $\alpha^2 = p\alpha + q$ ($p \in \mathbb{Z}_{\ge 1}, q \in \mathbb{Z}$), we have $\{\alpha^2\} = \{p\alpha\}$. Whenever $(b, d, p)$ has the required zero-entropy graph property (for instance $p = 2$ in base $3$ for $d \in \{0, 1, 2\}$ and in base $4$ for $d \in \{1, 2\}$, covering $\alpha = 1 + \sqrt{D}$ for every nonsquare $D \ge 2$, including the silver ratio $\delta = 1 + \sqrt{2}$), the nonlinear pair $(\alpha, \alpha^2)$ obeys $C_d(N; \alpha) + C_d(N; \alpha^2) = \Omega((\log N)^{3/2}/\sqrt{\log\log N})$.*
3. *(Complete Base-4 All-Digit Unit Triples)* *Because $\{\varphi^{-2}\} = \{-\varphi\}$, $\{\varphi^3\} = \{2\varphi\} = \{\sqrt{5}\}$, and $\{\delta\} = \{\sqrt{2}\}$, $\{\delta^2\} = \{2\sqrt{2}\}$, $\{\delta^{-2}\} = \{-2\sqrt{2}\}$, the golden-ratio triple $(\varphi, \varphi^{-2}, \varphi^3) \equiv (\varphi, \varphi^{-2}, \sqrt{5})$ (obeying $T_4 \le 3K+1$ for outer $d \in \{0,3\}$ and $T_4 \le 4K+2$ on the subpair $(\varphi, \sqrt{5})$ for interior $d \in \{1,2\}$) and the Pell-unit triple $(\delta, \delta^2, \delta^{-2})$ (obeying $T_4 \le 4K+2$ for outer $d \in \{0,3\}$ and $T_4 \le 4K+2$ on $(\delta, \delta^2)$ for interior $d \in \{1,2\}$) both satisfy aggregate counts $C_d(N; \cdot) + C_d(N; \cdot) + C_d(N; \cdot) = \Omega((\log N)^{3/2}/\sqrt{\log\log N})$ for **every** base-4 digit $d \in \{0, 1, 2, 3\}$.*

*Proof.* Immediate substitution of the exact algebraic identities modulo $\mathbb{Z}$ into Theorem F2.2(2)–(4) and Bugeaud–Evertse (2008, Theorem 3.1, whose transition index differs by at most $1$ from $T_b(N;\cdot)$). $\square$

---

## 4. Track F3: Target-Specific Countermodel Elimination & Residual Gap Audit

For each principal target, we test whether a **genuine arithmetic property** of the actual constant separates it from the strongest avoiding countermodel (or mark separation unresolved where not proved), and test rigorously whether that single property suffices to force single-constant digit recurrence.

| Target & Barrier | Strongest Avoiding Countermodel | Genuine Arithmetic Property of Actual Constant vs. Countermodel | Does This Single Property Force Digit Recurrence? (Rigorous Gap Test) |
| --- | --- | --- | --- |
| **$\ln 2$ — `BA-219`** (`OB-12`, base-4 `0`) | Measure-deletion transcendental $y$ in the base-4 $\{1,2\}$-Cantor set with $\mu(y)=2$, $\mu_2(y)=1$, matching finite enclosures and tail sizes. | **(1) Unbounded Taylor chain** (including lattice $R_k \in D_k^{-1}\mathbb{Z}$ and tail-window conditions), which by `GF-454` restricts candidates to the countable coset $\ln 2 + \mathbb{Q}$ — eliminating any `BA-219` witness chosen outside that countable coset (local windows still hold for every real by `GF-454`). *(Note: doubling forces base-4 `0` in $2y$ at every `21` transition on the eventual $\{1,2\}$ tail — verified on `254` 8-digit masks — but this holds for the countermodel too and does not separate $y$ from $\ln 2$.)* | **NO.** Ruling out `BA-219` via the unbounded Taylor chain reduces the candidate space to the countable coset $\ln 2 + \mathbb{Q}$, landing squarely inside `BA-221`. Single-stream zero recurrence remains open. |
| **$\ln 2$ — `BA-221`** (`OB-12`, base-4 `0`) | Nonzero rational translate $y = \ln 2 + q$ ($q \in \mathbb{Q}^\times$), which preserves the exact Taylor recurrence, denominator lattice $D_k^{-1}\mathbb{Z}$, and all tail windows $W_k$ for $k \ge n$. | **(1) Anchored Legendre signed defect (`GF-463`):** $U_m(\ln 2 - z_m) \to 0$ vs. $U_m(\ln 2 + q - z_m) = q U_m + o(1)$ (whose magnitude $\to \infty$ and sign follows $\operatorname{sgn}(q)$, verified for $m=1\dots 15$ at $q = 1/3$); **(2) Exponential identity $e^{\ln 2} = 2 \in \mathbb{Q}$**, eliminating every $q \in \mathbb{Q}^\times$ via Hermite–Lindemann (`External input`: $e^q$ is transcendental). | **NO.** Both properties uniquely pin $q = 0$ within the coset (point selection), leaving the **distributional residue-location** obligation completely independent: proving either $D_{2n}/32 \le (A_{2n} \bmod D_{2n}) < D_{2n}/4$ infinitely often (`GF-447`) or $\limsup_N \max_{h\in\{1,2,3\}} \|F_h^{\mathrm{rat}}(N)\| < \sqrt{5}-2$ (`GF-462`+`GF-463`). |
| **$\ln 2$ — `BA-227`** (`OB-12`, base-4 `0`) | Adversarial remainder $R' = y_L - \alpha_{2,3}$ with base-4 entropy $\le \log(4/3)+\varepsilon$ (or binary-normal $R' = y - \alpha_{2,3}$) such that $\alpha_{2,3} + R'$ omits base-4 `0`. | **Status of positive normal-ray separation: `Open` / Unresolved.** While $R = \sum_{n \notin \{3^k\}} \frac{1}{n 2^n}$ has an exact complete Taylor expansion and decomposes into positive shifted Stoneham rays (`GF-306`, `GF-285`), we have **no proved criterion** showing that `BA-227`'s avoidance class is disjoint from positive normal-ray sums. | **NO.** Moreover, by `GF-286` (countable 4-ray dichotomy: $19^a$ yields normality while synchronized Mersenne scalings yield simple nonnormality) and `GF-353` (absolutely convergent sums of positive normal heads can sum to a terminating rational), positive normal-ray structure does not rule out joint phase alignment with $\alpha_{2,3}$. The residual gap is proving $h(\rho) < \log(4/3)$ or a joint-orbit law for $(\{4^n \alpha_{2,3}\}, \{4^n R\})$. |
| **$\pi$ — `BA-228`** (`OB-08` decimal `7`, hex digits) | Odd-denominator rational translate $\pi + q$ ($q \in \mathbb{Z}_{(2)} \setminus \mathbb{Z}$), sharing unbounded BBP hex lattice chains and even-Machin chains on the additive gauge class $\pi + \mathbb{Z}_{(2)}$. | **(1) Reciprocal Chudnovsky pairing rigidity (`GF-465`):** with fixed algebraic numerator $426880\sqrt{10005}$ and rational denominator shift $\tau$, Lindemann forces $(q, \tau) = (0, 0)$ uniquely; **(2) Analytic/algebraic identities** $e^{i(\pi+q)} = -1$ ($e^{iq}=1$) and $(\pi+q)^2 = 6\zeta(2)$ ($q(2\pi+q)=0$) each force $q = 0$ for rational $q$. | **NO.** None of these point-selection identities yields a proved translation into a second usable digit lattice or a linear bound on $\{16^n \pi\} = \{H_n + T_n\}$ or $\{10^n \pi\} \in [r_B, r_A)$ (`GF-104`). The residual gap is a non-gauge-invariant numerator location bound mod $E_n$ or base-10 Fourier cancellation $\limsup_N \max_{1\le h\le 9}\|F_h(N;\pi)\| < 22/1113$ (`GF-462`). |
| **$e$ — `BA-229`** (`OB-15` binary transitions, `OB-17` base-4 digits) | van der Poorten–Shallit folding constant $R = 2\sum_{j\ge 0}(-1)^{j+1}2^{-2^j}$ (bounded CF quotients in $\{1,2\}$, exact $T_R(N) = \lfloor\log_2 N\rfloor$, $2R$ avoiding base-4 `{1,2}`) and Kempner shifts $K$. | **(1) Unbounded regular arithmetic-progression CF** $e = [2; \overline{1, 2k, 1}]$ genuinely distinguishes $e$ from the bounded-type folding constant $R$; **(2) Multi-base restricted-denominator bounds & diagonal Padé congruence** (`CC-09`, `GF-183`/`GF-194` for $\gcd(b,30)>1$, and $D_{k-1}\rho_N \equiv (-1)^{k-1}2^{N+1}\pmod{D_k}$ in `GF-464`). *(Separately, the verifier records the finite observation that $T_R(N) = \lfloor\log_2 N\rfloor$ for $N \le 128$, $2R$ stays in $\{0,3\}_4$, and $e$ hits all four base-4 digits through 64 digits — note this compares $2R$ with $e$ rather than the same image of both inputs.)* | **NO.** Eliminating $R$ via the exact Padé recurrence pins $\rho_N \bmod D_k$, but by `GF-464` proving $\lambda(e) < 1$ is **equivalent** to $\liminf (\log_2 \|\rho_N\|)/N > 0$ (still open). Even proving $\lambda(e) = 0$ leaves `OB-17` open because `BA-229` constructs $\lambda=0$ models avoiding any prescribed base-4 digit without aligned base-4 phase control. |
| **$\sqrt{2}$ — `BA-230`** (`OB-01` binary density, `OB-02` ternary `1`) | (a) Local carry-2 sparse binary supports matching $\sqrt{N}$; (b) Formal all-modulus `02`-cycle modular paths $(Q, H) \mapsto (3Q, 3H+j)$ ($j \in \{0,2\}$) avoiding ternary `1` modulo every $m \ge 1$. | **(a) Global Pell–Ostrowski doubling dynamics** (`GF-68`, `GF-73`) & integer norm $P_n^2 - 2Q_n^2 = (-1)^n$ (properties of the target, with no demonstrated incompatibility with local carry-2 binary witness constraints); **(b) Exact archimedean cell signs** $K_n = 3^{2n} - H_n^2 - 2\cdot 3^n H_n > 0$ and $U_n > 0$ characterize the unique actual floor cell $H_n = \lfloor 3^n(\sqrt{2}-1)\rfloor$ at each depth (verified through depth `64`; at depth `1` this rules out the two digits `0, 2`, while at later depths the actual prefix obeys $K_n, U_n > 0$ regardless of future digits). | **NO.** The periodic-window cap (`GF-461`: $3^t < 4\cdot 3^n(3^p-1)^2$) limits any fixed-period `{0,2}` match, and depth-by-depth cell positivity $K_n, U_n > 0$ does not exclude eventual aperiodic `{0,2}` tails. Almost every point of the middle-thirds Cantor set $C$ ($\dim_H C = \log_3 2 \approx 0.6309 > 1/2$) has irrationality exponent $2$ (by Weiss 2001 / Kleinbock–Lindenstrauss–Weiss 2004, though sparse aperiodic Cantor points can be Liouville), and $C$ contains points of maximal word complexity $2^n$. Ruling out $\sqrt{2}-1 \in C^{\mathrm{tail}}$ requires a global archimedean–Diophantine obstruction (`EOP-13`). |

---

## 5. Track F4: External Mathematical Tools Survey for Wave II Cross-Track Exchange

To feed directly into Wave II cross-track synthesis (avoiding generic bibliography lists), each external framework below is matched to the **exact Phase 51 Wave I/II track** and **exact missing estimate** it targets. All external theorems are labeled `External input`.

1. **Extremal Autoconvolution & Additive Combinatorics on Digit Supports ($\longrightarrow$ Wave II Tracks A1, A2: $\sqrt{2}, \varphi$ binary counts past $\sqrt{2H}$):**
   - *External tools:* Cloninger–Steinerberger / Barnard–Steinerberger extremal autoconvolution lower bounds $\inf_{f \ge 0,\,\mathrm{supp}(f)\subset [-1/4,1/4],\,\int f = 1} \|f * f\|_\infty$ (currently $> 1.28$), Plünnecke–Ruzsa / Freiman structure on sumsets $A + A$ of binary 1-bit supports, and Dubickas (2019) / Bugeaud (2012, §8.3) / Kaneko (2010, 2012) carry-convolution inequalities.
   - *Exact Phase 51 hook:* `GF-461` reached $\liminf C_e(N)/\sqrt{N} \ge \sqrt{2H}$ via Fourier differentiation on $V(N) = \#\{(i,j) \in A^2 : i+j \le N\} \ge (2-o(1))N$ plus Ridout's $o(N)$ gap control. `BA-230` limits the specified local carry-2 counting argument to the $\sqrt{N}$ scale (without ruling out every conceivable global quadratic-convolution route); extremal self-convolution sharpens the **leading constant** on $\sqrt{N}$ (Track A1), while breaking the $\sqrt{N}$ exponent itself requires new global structure beyond local carry-2 bounds (Track A2 / Track B).
2. **Ostrowski / Zeckendorf / Dumont–Thomas Numeration Automata & Spectral Transfer Operators ($\longrightarrow$ Wave II Track B: $\sqrt{2}, \varphi$ binary $D^+ < 1$):**
   - *External tools:* Dumont–Thomas (1989) numeration systems, Grabner–Liardet–Tichy / Barat–Grabner carry-transducer transfer operators, Adamczewski–Bugeaud–Evertse quantitative complexity on Ostrowski expansions, and ergodic theory of non-uniformly expanding interval maps (Young towers / Lasota–Yorke inequalities).
   - *Exact Phase 51 hook:* `GF-68` (`Lean`) and `CC-07` (`Lean`) reduce binary $D^+(\sqrt{2}; 2) < 1$ and $D^+(\varphi; 2) < 1$ **equivalently** to positive lower density of ground-index returns $\{n : k_{\mathrm{Pell}}(2^n) = 1\}$ (resp. $\{n : k_{\mathrm{Zeck}}(2^n) \le K\}$). Applying transfer-operator / renewal analysis to the `GF-73` 7-carry Ostrowski doubling transducer is a concrete binary research direction (with no current higher-base transition bridge).
3. **Furstenberg Joinings, Disjointness & Ergodic Orbit-Entropy Theory ($\longrightarrow$ Wave II Tracks C2, E: $\ln 2 = \alpha_{2,3} + R$ & cross-radix Stoneham):**
   - *External tools:* Bergelson–Downarowicz (2025, Prop. 4.9, orbit-entropy sums underlying `GF-197`), Furstenberg disjointness & Host (1995) / Rudolph (1990) / Lindenstrauss–Meiri–Peres $\times p, \times q$ measure-rigidity and convolution-of-measures theorems, and Hochman's (2014) inverse theorem for entropy of convolutions on $\mathbb{R}$.
   - *Exact Phase 51 hook:* `BA-227` shows that marginal normality of $\alpha_{2,3}$ cannot beat $h(\rho) = \log(4/3)$ without **joint** control of $(\{4^n \alpha_{2,3}\}, \{4^n R\})$. Along any subsequence where the empirical joining $\mu$ of $(\{4^n \alpha_{2,3}\}, \{4^n R\})$ is a product measure $\mathrm{Leb} \times \rho$, the sum push-forward is $\mathrm{Leb} * \rho = \mathrm{Leb}$ along that subsequence; normality of $\ln 2$ follows if **every** empirical limit joining has Haar sum push-forward (in particular if every limit joining is a product). Equivalently, failure of base-4 normality of $\ln 2$ implies the existence of **at least one** non-product empirical limit joining $\mu$ with positive mutual information $I_\mu(\{4^n \alpha_{2,3}\}; \{4^n R\}) > 0$.
4. **Short Exponential Sums Modulo Highly Composite / LCM Moduli & Padé-Residue Separation ($\longrightarrow$ Wave II Tracks C1, D: $\ln 2$ rational-phase Fourier, $\pi$ BBP, $e$ Padé):**
   - *External tools:* Korobov / Bourgain–Glibichuk–Konyagin / Bourgain–Chang (2006) short exponential sums over multiplicative subgroups modulo composite $q$, Shparlinski's bounds on modular linear recurrences, and Baker / Mahler / Padé linear-forms-in-logarithms bounds for modular non-degeneracy of $\rho_N \bmod D_k$.
   - *Exact Phase 51 hook:* Combination **C1** reduces `OB-12` (and $D^+(\ln 2; 2) < 1$ at the tighter threshold) cleanly to the purely finite-arithmetic rational exponential sum $\limsup_N \max_{h\in\{1,2,3\}} \left|\frac{1}{N} \sum_{n<N} e(h A_{2n}/D_{2n})\right| < \sqrt{5}-2$ (`GF-462`+`GF-463`). Crucially, because $D_{2n} = \mathrm{lcm}(1, \dots, 2n)$ grows as $e^{(2+o(1))n}$ and the phase depends on the full numerator $A_{2n}$ (not just $2^n$ or $16^n$ modulo a fixed modulus), Bourgain–Chang subgroup bounds do **not** apply off the shelf; isolating coprime prime-power CRT factors via `GF-283`/`GF-351`'s exact pre-clearing odd-residue update and building a genuine bridge to moving-modulus sums is the open analytic hurdle needed to bypass `BA-221` and `BA-228`.
5. **Diophantine Approximation on Fractals / Missing-Digit Cantor Sets & Simultaneous Affine Exclusions ($\longrightarrow$ Wave II Tracks A2, F: `EOP-13` / Mahler's question & F2 extensions):**
   - *External tools:* Weiss (2001), Kleinbock–Lindenstrauss–Weiss (2004, friendly measures and extremality on fractals), Fishman–Simmons (2014, intrinsic Diophantine approximation on Cantor sets), Bugeaud–Durand (2016), and Maynard (2019, primes with restricted digits — Fourier $L^1$/$L^2$ norms of finite missing-digit integer sets).
   - *Exact Phase 51 hook:* Maynard's Fourier estimates apply to finite missing-digit integer sets and primes rather than individual real orbits, so any transfer to simultaneous affine images remains a research proposal. Within our own toolkit, coupling `GF-462`'s low-frequency Fourier thresholds directly with F2.2's carry automata (e.g., bounding $\max_h |F_h(N; x)|$ jointly with $|F_h(N; 2x)|$ to raise simultaneous thresholds above single-orbit ceilings) is an explicit Wave II direction.

---

## 6. Exact Replay Receipt & Reproduction

Run [`scripts/phase51_f_synthesis_obligations_neon.py`](../../scripts/phase51_f_synthesis_obligations_neon.py) from the repository root under both standard and optimized modes:

```sh
python -B scripts/phase51_f_synthesis_obligations_neon.py
python -B -O scripts/phase51_f_synthesis_obligations_neon.py
```

- **Verified Environment:** Windows local Python 3.13, zero-float AST audit via `scripts/research_tools.py:audit_zero_float(..., checked_powers=True)` with explicit stdlib allowlist (`ast, fractions.Fraction, hashlib, math, pathlib.Path, sys, tomllib`) = **`PASS`**, script internal AST self-audit (`zero_float=True`, `zero_div=True`, `zero_assert=True`) = **`PASS`**.
- **Byte-Identical Execution:** Both `-B` and `-B -O` exited with code `0`, empty stderr, and identical `2,995`-byte raw (`2,951`-byte LF-normalized) stdout:
  - Script SHA-256: `0836bab5da93ef8e8d7e1a4a41d0519b9c5c6b2c88c81fa8547612f013f2c041`
  - Stdout SHA-256 (LF): `29021a96b404c90e3aebcddc73af3752bc10eae71dbc18c55ff21f679c908669`
  - Stdout SHA-256 (CRLF raw): `4ff1bb22d42db85134f744b86b6c95be3b5e4197088e7ad14e765dc1494dde75`
- **Summary of Verified Counts:**
  - `S0.3`: `69/69` requested `GF-*` metadata entries verified (`10` `lean`, `21` `lean+paper`, `37` `paper`, `1` `computation`; `213` listed Lean declaration references), `7/7` target barrier IDs verified (`BA-219, 221, 226, 227, 228, 229, 230`), `50` permanent classical benchmarks intact.
  - `F2.1`: `1,393` rational grid bijection checks + `1,850` classical position checks + `85` exact prefix count identities across $\sqrt{2}, \varphi, \ln 2, \pi, e$ in bases $3, 4, 10$.
  - `F2.2`: `28` exact interval-refinement carry automata certified (bases $3, 4, 5, 10$, including explicit `t_max=4` check for `b10_d7_pos14` and `b10_d7_signed9`) + `6,299` pointwise transition-inequality checks (including all prefixes $N=2\dots 6$ of $4^6$ interior points for $T_4 \le 3K+1$ and the explicit counterexample $x=(1755+\sqrt{2}/16)/4096$ at $N=5$ showing $T_4 = 4 > 2K_0+1 = 3$ while $4 \le 3K_0+1$).
  - `F2.3`: `9` exact 2D line-arrangement ternary carry automata certified (`4-tuple`, `6-tuple A`, `6-tuple B` across $d \in \{0, 1, 2\}$) + `2,048` avoiding blocks from `1,024` sampled Cantor-pair truncations + `87` classical pair checks on $(\ln 2, \ln 3)$, $(\sqrt{2}, \sqrt{3})$, and $(e, \pi)$.
  - `F3`: `254` `BA-219` Cantor `2y`-zero count checks ($C_0(2y)\ge \#\text{`21`}$) + `15` `BA-221` Legendre cross-defect checks + `130` `BA-229` folding-constant vs. $e$ checks + `64` `BA-230` archimedean cell-sign checks for $\sqrt{2}$ (`first_ternary_1 = 1`).
