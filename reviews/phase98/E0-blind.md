# E0 · Horizon-dependent mixed unit-trace concentration past one half on √2 and φ: circular 3/4 defeat versus one-sided split and height barriers (blind first pass)

**Dated first pass: 29 December 2026.**
**Evidence level: `Paper proof` with inline zero-float `Finite certificate` controls (`C1`–`C6`), independent blind reconstruction.** Not Lean-verified, not cross-model reviewed, and not independently human peer-reviewed (cross-model review is not independent human peer review). Finite controls verify only their explicitly stated finite claims and are never used as asymptotic evidence. No priority claim is made over primary literature, and **zero fixed-base normality verdicts and zero benchmark status changes** follow for `BC-01` ($\sqrt{2}$), `BC-04` ($\varphi$), `BC-02` ($\sqrt{3}$), or any entry of `BC-01`…`BC-50`, `BF`, `EOP`, or `OB`.

- **Base receipt verified before writing:** `git rev-parse HEAD` returned `35f0a26e83e52f8ecee339281fd2070e106a7316` (Phase 97 closeout receipt) on a clean checkout.
- **Allowed inputs used:**
  - [Phase 97 NativeSearch (`GF-708`, `BA-378`)](../../notes/phase97/NativeSearch/README.md) and its Phase 97 review trail ([F-review.md](../phase97/F-review.md), [F-recheck.md](../phase97/F-recheck.md));
  - [Phase 97 Complexity (`GF-705`, `BA-376`)](../../notes/phase97/Complexity/README.md);
  - [Phase 96 BinarySearch (`GF-697`)](../../notes/phase96/BinarySearch/README.md), [Phase 96 NativeSources (`GF-698`)](../../notes/phase96/NativeSources/README.md), [Phase 96 Resources (`GF-696`)](../../notes/phase96/Resources/README.md), and [Phase 96 Description (`GF-694`)](../../notes/phase96/Description/README.md);
  - [Phase 95 Index (`GF-684`)](../../notes/phase95/Index/README.md) and [Phase 95 Order/Effective (`GF-686`)](../../notes/phase95/Order/Effective/README.md);
  - [Phase 93 Applications (`GF-667`)](../../notes/phase93/Applications/README.md);
  - [Standing objectives and evidence rules](../../docs/research-objectives.md) and [classical-constants.toml](../../docs/benchmarks/classical-constants.toml);
  - Standard primary facts: Jensen's formula on the unit disk, Vieta root-product bounds on algebraic curves, Dirichlet's box principle, the Kac–Bernstein characterization of rotationally invariant independent sums (fourth-cumulant identity), and Weierstrass polynomial approximation on $[-1, 1]$.
- **Excluded inputs:** No Phase 98 dispatch, working note, candidate proof, sibling review, nested task, shared edit, or external outreach was consulted or used.

---

## Headline Verdict (Circular vs. One-Sided Separation)

Starting from the mixed norm-$-1$ Laurent symmetry left open in [GF-708 §3.1](../../notes/phase97/NativeSearch/README.md#31-parity-and-cauchy-integral-barrier-on-symmetric-and-antisymmetric-laurent-traces) ($h(-z^{-1}) = h(z)$ evaluated at odd powers $\beta_N = \varepsilon_0^{2k_N+1}$ of the fundamental norm-$-1$ unit $\varepsilon_0 = 1 + \sqrt{2}$ for `BC-01` $\sqrt{2}$ and $\varepsilon_0 = \varphi$ for `BC-04` $\varphi$), the existence or obstruction of a horizon-dependent integer base $b_N \in \mathbb{Z}_{\ge 2}$ concentrating strictly more than $1/2$ of the $N$ orbit observations $\{b_N^i x\}$ ($0 \le i < N$) splits sharply along **two axes**: **(A) circular concentration around $0 \in \mathbb{T}$ (governing extreme discrepancy `E` / `PE`) versus one-sided concentration in $(0, \eta)$ or $(1 - \eta, 1)$ (governing star discrepancy `S` / `PS`)**, and **(B) the bit-length / computational budget on $b_N$**.

| Resource / height regime on $b_N \in \mathbb{Z}_{\ge 2}$ | Circular concentration around $0 \in \mathbb{T}$ (`[0, η) ∪ (1 − η, 1)` · extreme scans `E`, `PE`) | One-sided concentration (`(0, η)` alone or `(1 − η, 1)` alone · star scans `S`, `PS`) |
|---|---|---|
| **M1 · Linear bit-length cap** $\ell(b_N) = O(N)$ (including `GF-705` / `GF-708` §2.3's $2 \le b_N \le 2^N$) | **Two-scale decoupling obstructed (`Theorem 4(b)`):** Dirichlet's box principle forces $\ell(b_N) = \Omega(N^2)$ whenever two mixed frequencies keep all nonzero combinations $|u R_1 + v R_2| = \Omega(N)$ across $0 \le u, v < N$; adjacent coprime traces $H_{r_1} + H_{r_1+1}$ collapse back to density $1/2$ (`Control C5`). Fixed-degree $h \in \mathbb{Z}[z, z^{-1}]^\tau$ has initial zero run $M \le 2^{d+1} - 2$ (`Theorem 4(a)`). Non-trace coincidences in $[2, 2^{cN}]$ remain **Open**. | **Attains $1/2 - O(1/N)$ via `GF-708` norm-$+1$ traces; $> 1/2$ obstructed for two-scale traces and Open in general:** `GF-708` §2.2–2.3 gives $\lfloor N/2 \rfloor / N$; at finite $N = 5$, a single-scale degree-$6$ mixed trace achieves $3/5 = 0.60 > 1/2$ (`Control C2`, $\ell(b_5) \le 115$) before dying out for $i \ge 5$. |
| **M2 · Polynomial bit-length & deterministic $\mathrm{poly}(N)$ time** ($\ell(b_N) = N^{O(1)}$, $T(N) = N^{O(1)}$, compiling via `GF-697` §4 into binary poly-time permutations) | **FOUND (`Theorem 1`, fraction $3/4 > 1/2$):** Closed-form two-scale bases $b_N(\sqrt{2}) = H_{r_N} + H_{2 m_N r_N}$ and $b_N(\varphi) = L_{r_N} + L_{2 m_N r_N}$ ($m_N = \lfloor N/2 \rfloor + 1$, odd $r_N = \Theta(N)$) have $\ell(b_N) = 2 N^2 + O_x(N \log N)$ bits, run in $O_x(N^2 \log N)$ bit ops with **zero** queries to $x$, place **$\lfloor 3N/4 \rfloor$ of $N$ observations** ($i \not\equiv 0 \pmod 4$) inside $(0, \eta) \cup (1 - \eta, 1)$, certify $D_N(x; b_N) \ge \lfloor 3N/4 \rfloor / N - 2\eta$, and yield **one stateless binary polynomial-time permutation** defeating both $\sqrt{2}$ and $\varphi$ on `E` and `PE` for **every fixed $0 < \epsilon < 3/4$**. Crossing $3/4$ in $\mathrm{poly}(N)$ bits is blocked for decoupled real+imaginary sums (`Theorem 4(c)`) and **Open** for coupled polynomial degree. | **SPLITS TO $3/8 + 3/8 < 1/2$ on the two-scale base (`Theorem 2`); asymptotic $> 1/2$ in $\mathrm{poly}(N)$ bits is `Open` (first unsupported step):** The $\lfloor 3N/4 \rfloor$ collapsed points of $b_N$ partition in an exact period-$8$ pattern into $\lfloor \lfloor 3N/4 \rfloor / 2 \rfloor$ points in $(0, \eta)$ ($i \equiv 2, 5, 7 \pmod 8$) and $\lceil \lfloor 3N/4 \rfloor / 2 \rceil$ points in $(1 - \eta, 1)$ ($i \equiv 1, 3, 6 \pmod 8$), realizing certified $D_N > 0.749999 > 1/2$ alongside $D_N^\star < 0.43 < 1/2$ across $N \in \{16, 24, 32\}$ (`Control C3`). Polynomial-time star defeat above $1/2$ remains **Open**. |
| **M3 · Unrestricted height** (no $\mathrm{poly}(N)$ bit-length or printing-time cap on $b_N$) | **FOUND up to $(N - 1)/N \to 1$ (`Theorem 3` & `GF-667`/`GF-698`):** Both general Weyl/van der Corput search and pure norm-$-1$ multi-scale Laurent traces concentrate all $N - 1$ positive-time observations. | **FOUND up to $(N - 1)/N \to 1$ (`Theorem 3`):** Multi-scale cumulant-simplex cancellation around $-e^{2\mathrm{i}\theta}$ produces an explicit $h_N \in \mathbb{Z}[z, z^{-1}]^\tau$ ($c_{d_N} > 0$) placing **all $N - 1$ points $1 \le i < N$ one-sidedly in $(0, \eta)$** ($D_N^\star \ge 1 - 1/N - \eta$), showing norm-$-1$ Laurent algebra alone has no $1/2$ one-sided ceiling—at the cost of $d_N \ge N^N$ and $\ell(b_N) \ge N^N$ bits. |
| **Norm-$+1$-only quadratic control** (`BC-02` $\sqrt{3}$, no norm-$-1$ unit in $\mathcal{O}_K^\times$) | **OBSTRUCTED at $\lfloor N/2 \rfloor / N \le 1/2$ (`Theorem 4(d)`):** Every integer unit-Laurent trace is purely symmetric $h_N(z^{-1}) = h_N(z)$, so `[z^0] h_N^{2s} >= 1` (`GF-708` §3.1) blocks $> 1/2$ at **every** degree and height. | **OBSTRUCTED at $\lfloor N/2 \rfloor / N \le 1/2$ (`Theorem 4(d)`):** Same symmetric Cauchy-integral barrier across all even indices $i = 2s \ge 0$. |

---

## 1. Assumptions, Model, and Norm-$-1$ Algebraic Framework

### 1.1 Standing Discrepancy, Concentration, and Resource Assumptions

To prevent ambiguity between existence theorems and resource-bounded constructions, every statement below explicitly specifies its domain and resource regime:

1. **Orbit and discrepancy conventions (matching `GF-697`, `GF-705`, `GF-708`):** Identify $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with $[0, 1)$ using terminating radix expansions at integer endpoints. For integer base $b \ge 2$ and horizon $N \ge 1$, the $N$ observations are $y_i = \{b^i x\}$ for $0 \le i < N$, **including the unshifted zeroth observation $y_0 = \{x\}$** (which equals $\sqrt{2} - 1 \approx 0.414214$ on `BC-01` and $\varphi - 1 \approx 0.618034$ on `BC-04`, so at most $N - 1$ observations can enter a narrow neighborhood of $0$). Star discrepancy is $D_N^\star(x; b) = \sup_{0 < u \le 1} |\#\{0 \le i < N : y_i \in [0, u)\}/N - u|$; extreme discrepancy is $D_N(x; b) = \sup_{0 \le v < u \le 1} |\#\{0 \le i < N : y_i \in [v, u)\}/N - (u - v)|$ (equivalently positive excess over circular half-open arcs by complementation). Failure at fixed tolerance $0 < \epsilon < 1$ is strict ($> \epsilon$); equality passes. The four scans are instantaneous star (`S`), instantaneous extreme (`E`), persistent star (`PS`, $\exists M \ge N$ at the same $b$), and persistent extreme (`PE`). Write $\ell(n) = 1 + \lfloor \log_2 n \rfloor$ for integers $n \ge 1$.
2. **Circular versus one-sided concentration predicates:** Fix a guard width $0 < \eta < 1/4$:
   - *Circular concentration of fraction $\alpha$ around $0 \in \mathbb{T}$* means $\#\{0 \le i < N : y_i \in [0, \eta) \cup (1 - \eta, 1)\} \ge \alpha N$ (more generally, concentration in any circular arc of length $2\eta$). Omitting $[0, \eta)$ and $(1 - \eta, 1)$ leaves at most $(1 - \alpha)N$ samples inside the single non-wrapping half-open interval $[\eta, 1 - \eta) \subset [0, 1)$ of length $1 - 2\eta$, certifying **$D_N(x; b) \ge \alpha - 2\eta$** (`E`, hence `PE`).
   - *One-sided concentration of fraction $\alpha$ near $0$* means $\max\bigl(\#\{0 \le i < N : y_i \in [0, \eta)\},\ \#\{0 \le i < N : y_i \in (1 - \eta, 1)\}\bigr) \ge \alpha N$ (either excess on $[0, \eta)$ or deficit on $[0, 1 - \eta)$), certifying **$D_N^\star(x; b) \ge \alpha - \eta$** (`S`, hence all four scans `S`, `E`, `PS`, `PE`). Note that concentrating $\alpha N$ points around an interior point $u_0 \in (\eta, 1 - \eta)$ (such as $u_0 = \{x\}$) avoids wrap across $0$ but certifies only $D_N^\star \ge \alpha/2 - \eta$ in general (by averaging excess on $[0, u_0 + \eta)$ and deficit on $[0, u_0 - \eta)$), which cannot force $D_N^\star > 1/2$ since $\alpha \le 1$.
3. **Three separated resource regimes (`M1`, `M2`, `M3`):**
   - **Regime `M1` (Linear output cap):** $\ell(b_N) \le C N$ for fixed $C > 0$, including `GF-705`'s two-gap search cap $2 \le b_N \le 2^N$ ($\ell(b_N) \le N + 1$).
   - **Regime `M2` (Polynomial output cap & unary-horizon polynomial time):** Deterministic algorithm reading $N$ and halting in $N^{O(1)}$ bit operations to emit $b_N \in \mathbb{Z}_{\ge 2}$ (necessarily $\ell(b_N) = N^{O(1)}$). By [GF-697 §4](../../notes/phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists) (audited in [GF-705 §1.3](../../notes/phase97/Complexity/README.md#13-detailed-audit-findings-on-gf-697-17-of-binarysearchreadmemd)), **any** deterministic $N^{O(1)}$-time list generator—including one with $\ell(b_N) = \Theta(N^2)$—compiles unconditionally into a stateless **binary polynomial-time** bijection $\pi : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 2}$ ($\mathrm{poly}(\ell(j))$ forward bit time, $\mathrm{poly}(\ell(b))$ inverse bit time with $\pi^{-1}(b) \le 2(b - 1)$) visiting its horizon-$N$ request by trial $\le 2u \cdot 2^{\lceil\sqrt{N}\rceil}$.
   - **Regime `M3` (Unrestricted height):** Arbitrary horizon-dependent integer base $b_N \in \mathbb{Z}_{\ge 2}$ with no polynomial bound on $\ell(b_N)$ or printing time.

### 1.2 Structure of the Norm-$-1$ Laurent Trace Ring and Galois Error Pairing

Let $K = \mathbb{Q}(\sqrt{\Delta})$ ($\Delta > 0$ non-square) be a real quadratic field whose ring of integers $\mathcal{O}_K$ possesses a unit $\varepsilon_0 > 1$ of **norm $-1$** ($\varepsilon_0 \bar{\varepsilon}_0 = -1$, so $\bar{\varepsilon}_0 = -\varepsilon_0^{-1}$):

- For `BC-01` ($x = \sqrt{2}$, $A = 1, B = 0, C = -2, \Delta = 8$): $\varepsilon_0 = 1 + \sqrt{2}$, $\bar{\varepsilon}_0 = 1 - \sqrt{2} = -\varepsilon_0^{-1}$. Its integer traces $H_r := \varepsilon_0^r + \bar{\varepsilon}_0^r \in \mathbb{Z}$ obey the companion Pell-Lucas recurrence
  ~~~math
  H_0 = 2, \qquad H_1 = 2, \qquad H_{r+1} = 2 H_r + H_{r-1} \qquad (r \ge 1),
  ~~~
  giving $(H_0, H_1, H_2, H_3, H_4, H_5) = (2, 2, 6, 14, 34, 82)$. *(Terminology correction to a passing parenthetical on line 139 of `GF-708` §2.4: for odd $r = 2k + 1$, $\varepsilon_0^r - \varepsilon_0^{-r} = \varepsilon_0^r + \bar{\varepsilon}_0^r = H_{2k+1} = 2 Q_{2k+1}$, twice the companion Pell numerator—e.g. $H_3 = 14$—rather than twice the Pell denominator $2 P_3 = 10$, since $(1 + \sqrt{2})^3 = 7 + 5\sqrt{2}$ has trace $14$. All formulas and verified `BC-04` computations in `GF-708` are unaffected.)*
- For `BC-04` ($x = \varphi = (1 + \sqrt{5})/2$, $A = 1, B = -1, C = -1, \Delta = 5$): $\varepsilon_0 = \varphi$, $\bar{\varepsilon}_0 = (1 - \sqrt{5})/2 = -\varphi^{-1}$, and $L_r := \varphi^r + \bar{\varphi}^r \in \mathbb{Z}$ obeys the Lucas recurrence
  ~~~math
  L_0 = 2, \qquad L_1 = 1, \qquad L_{r+1} = L_r + L_{r-1} \qquad (r \ge 1).
  ~~~

Define the involution $\tau : \mathbb{Z}[z, z^{-1}] \to \mathbb{Z}[z, z^{-1}]$ by $\tau(z) = -z^{-1}$, and its invariant subring

~~~math
\mathbb{Z}[z, z^{-1}]^{\tau} := \bigl\{h(z) \in \mathbb{Z}[z, z^{-1}] : h(-z^{-1}) = h(z)\bigr\}
= \left\{\sum_{j = -d}^{d} c_j z^j : c_j \in \mathbb{Z},\ c_{-j} = (-1)^j c_j\ (\forall j)\right\}.
~~~

**Proposition 1 (`Paper proof` · Ring characterization and exact trace-error decomposition).**

1. *Let $h(z) = \sum_{j=-d}^d c_j z^j \in \mathbb{Z}[z, z^{-1}]$. Evaluating at odd unit powers $\beta_k = \varepsilon_0^{2k+1} > 1$ ($\bar{\beta}_k = -\beta_k^{-1}$) yields $h(\beta_k) \in \mathbb{Z}$ for infinitely many $k \ge 0$ (equivalently for all $k \ge 0$) if and only if $h \in \mathbb{Z}[z, z^{-1}]^{\tau}$, in which case*
   ~~~math
   h(\beta_k) = c_0 + \sum_{m \ge 1} c_{2m}\bigl(\beta_k^{2m} + \beta_k^{-2m}\bigr) + \sum_{m \ge 1} c_{2m-1}\bigl(\beta_k^{2m-1} - \beta_k^{-(2m-1)}\bigr) \in \mathbb{Z}.
   ~~~
   *(Specifically, $h(\varepsilon_0^r) = c_0 + \sum_{j=1}^d c_j H_{j r}$ on `BC-01` and $c_0 + \sum_{j=1}^d c_j L_{j r}$ on `BC-04` for every odd $r = 2k + 1$.)*
2. *Put $v := z - z^{-1} \in \mathbb{Z}[z, z^{-1}]^{\tau}$ and $W_d(z) := z^d + (-z^{-1})^d$ ($d \ge 1$). Then $W_1 = v$, $W_2 = v^2 + 2$, and $W_d = v W_{d-1} + W_{d-2}$ for all $d \ge 3$, so $W_d$ is a monic integer polynomial of degree $d$ in $v$ and*
   ~~~math
   \mathbb{Z}[z, z^{-1}]^{\tau} = \mathbb{Z}[z - z^{-1}] = \mathbb{Z}[v]
   ~~~
   *as rings. Equivalently, every norm-$-1$ Laurent trace base $b = h(\beta_k)$ is an integer polynomial $P(b_0) \in \mathbb{Z}[b_0]$ in the simple norm-$-1$ trace $b_0 = \beta_k - \beta_k^{-1} \in \mathbb{Z}$.*
3. *Let $x \in \mathbb{R} \setminus \mathbb{Q}$ satisfy $A x^2 + B x + C = 0$ ($A \in \mathbb{Z}_{\ge 1}$, $B, C \in \mathbb{Z}$, $\Delta = B^2 - 4AC > 0$ non-square) with a norm-$-1$ unit $\beta > 1$ in $\mathcal{O}_K^\times$ ($\bar{\beta} = -\beta^{-1}$), and let $h(z) = \sum_{j=-d}^d c_j z^j \in \mathbb{Z}[z, z^{-1}]^{\tau}$ be nonconstant ($c_d > 0$, $d \ge 1$) with $\ell^1$ norm $\|h\|_1 := \sum_{j=-d}^d |c_j| \ge 2$. Set $b = A h(\beta) \in \mathbb{Z}$. For every integer $i \ge 1$, write $h(z)^i = \sum_{E = -i d}^{i d} A_{i, E} z^E$ ($A_{i, -E} = (-1)^E A_{i, E} \in \mathbb{Z}$). Then*
   ~~~math
   b^i x = A^i A_{i, 0} x + M_i + \delta_i,
   \qquad
   M_i := A^{i-1} \sum_{E = 1}^{i d} A_{i, E}\,\mathrm{Tr}_{K/\mathbb{Q}}\bigl(\beta^E (A x)\bigr) \in \mathbb{Z},
   ~~~
   *where the conjugate remainder $\delta_i$ involves **only negative powers** of $\beta$:*
   ~~~math
   \delta_i = A^i (x - \bar{x}) \sum_{E = 1}^{i d} (-1)^E A_{i, E} \beta^{-E},
   \qquad
   |\delta_i| \le \frac{1}{2} \bigl(A \|h\|_1\bigr)^i |x - \bar{x}| \beta^{-1}.
   ~~~
   *Moreover, $E_*(i) := \min\{E \ge 1 : A_{i, E} \ne 0\} \in \{1, \dots, i d\}$ always exists (since $A_{i, i d} = c_d^i > 0$), and whenever $\beta \ge \frac{1}{2} \|h\|_1^i$, we have $\delta_i \ne 0$ with exact sign*
   ~~~math
   \mathrm{sgn}(\delta_i) = \mathrm{sgn}(x - \bar{x}) \cdot \mathrm{sgn}\Bigl((-1)^{E_*(i)} A_{i, E_*(i)}\Bigr).
   ~~~

**Proof.**
(1) Since $\beta_k \in \mathcal{O}_K^\times$ and $\beta_k^{-1} = -\bar{\beta}_k \in \mathcal{O}_K$, we have $h(\beta_k) \in \mathcal{O}_K$. Under the nontrivial Galois automorphism $\sigma$ of $K/\mathbb{Q}$, $\sigma(\beta_k^j) = (-\beta_k^{-1})^j = (-1)^j \beta_k^{-j}$, so $h(\beta_k) - \sigma(h(\beta_k)) = \sum_{j=-d}^d (c_j - (-1)^j c_{-j}) \beta_k^j$. If this vanishes along infinitely many $\beta_k \to \infty$, dividing by the highest surviving power of $\beta_k$ forces $c_{-j} = (-1)^j c_j$ for all $j$, and then $h(\beta_k) \in \mathcal{O}_K \cap \mathbb{Q} = \mathbb{Z}$ for all $k \ge 0$.

(2) Direct multiplication gives $(z - z^{-1})(z^{d-1} + (-1)^{d-1} z^{-(d-1)}) = (z^d + (-1)^d z^{-d}) - (z^{d-2} + (-1)^{d-2} z^{-(d-2)})$, i.e., $W_d = v W_{d-1} + W_{d-2}$ for $d \ge 2$ (with $W_0 := 2$, $W_1 = v$, $W_2 = v^2 + 2$). Induction on $d$ shows $\{1, W_1, W_2, \dots\}$ and $\{1, v, v^2, \dots\}$ are related by a unitriangular integer basis change.

(3) Since $\tau$ is a ring endomorphism fixing $h$, $\tau(h^i) = h^i$, giving $A_{i, -E} = (-1)^E A_{i, E}$ for every $E$. Pairing $+E$ with $-E$ for $1 \le E \le i d$ and using $\bar{\beta}^E = (-1)^E \beta^{-E}$ yields
~~~math
\bigl(A_{i, E} \beta^E + A_{i, -E} \beta^{-E}\bigr) x
= A_{i, E}\bigl(\beta^E + \bar{\beta}^E\bigr) x
= A_{i, E}\bigl(\beta^E x + \bar{\beta}^E \bar{x}\bigr) + A_{i, E}(x - \bar{x}) (-1)^E \beta^{-E}.
~~~
Because $A x \in \mathcal{O}_K$ (monic root of $X^2 + B X + AC = 0$) and $\beta^E \in \mathcal{O}_K$, $\mathrm{Tr}_{K/\mathbb{Q}}(\beta^E (Ax)) = A(\beta^E x + \bar{\beta}^E \bar{x}) \in \mathbb{Z}$, multiplying by $A^{i-1}$ gives $M_i \in \mathbb{Z}$ and the stated formula for $\delta_i$. Next, $\sum_{E = -i d}^{i d} |A_{i, E}| \le \|h\|_1^i$ and $|A_{i, -E}| = |A_{i, E}|$ imply $2 \sum_{E = 1}^{i d} |A_{i, E}| \le \|h\|_1^i - |A_{i, 0}| \le \|h\|_1^i$, whence $|\delta_i| \le \frac{1}{2}(A \|h\|_1)^i |x - \bar{x}| \beta^{-1}$. Finally, at $E_* = E_*(i)$, $|A_{i, E_*}| \ge 1$ while $\sum_{E = E_* + 1}^{i d} |A_{i, E}| \le \frac{1}{2}\|h\|_1^i - 1$, so for $\beta \ge \frac{1}{2}\|h\|_1^i > 1$,
~~~math
\left|\sum_{E = E_* + 1}^{i d} (-1)^E A_{i, E} \beta^{-(E - E_*)}\right|
\le \frac{\frac{1}{2}\|h\|_1^i - 1}{\beta} \le 1 - \frac{1}{\beta} < 1 \le |A_{i, E_*}|,
~~~
proving that the $E_*$ term strictly dominates the tail of $\delta_i$. $\square$

---

## 2. Circular Concentration Beyond $1/2$: Two-Scale $3/4$ Construction and Polynomial-Time Extreme Defeat

Why does [GF-708 §3.1](../../notes/phase97/NativeSearch/README.md#31-parity-and-cauchy-integral-barrier-on-symmetric-and-antisymmetric-laurent-traces)'s fixed degree-$4$ example $h_{\mathrm{fixed}}(z) = (z - z^{-1}) + (z^4 + z^{-4})$ collapse $i = 1, 2, 3$ yet fail at larger horizons? At $i = 2$, $(z - z^{-1})^2 = z^2 - 2 + z^{-2}$ and $(z^4 + z^{-4})^2 = z^8 + 2 + z^{-8}$ have opposite constant terms $-2$ and $+2$, cancelling $[z^0] h_{\mathrm{fixed}}^2 = 0$; at $i = 5$, however, cross-resonance $\binom{5}{1}(z - z^{-1})^4(z^4 + z^{-4})$ pairs $z^{-4}$ from $(z - z^{-1})^4$ with $z^4$, producing $[z^0] h_{\mathrm{fixed}}^5 = 10 \ne 0$ (and only $5$ zeros across $0 \le i < 150$; `Control C1`). Moving the symmetric component to a **horizon-dependent even exponent $2 m_N \ge N + 2$** eliminates every cross-resonance across $0 \le i < N$ while keeping $\|h_N\|_1 = 4$ constant!

**Theorem 1 (`Paper proof` · Explicit $3/4$ circular concentration and stateless binary polynomial-time extreme defeat below $3/4$).**

1. **Exact algebraic $3/4$ collapse:** *For each horizon $N \ge 2$, set $m_N := \lfloor N / 2 \rfloor + 1$ (so $2 m_N \in \{N + 1, N + 2\}$ satisfies $2 m_N \ge N + 1 > i$ for all $0 \le i < N$, and $2 m_N \ge N + 2$ for even $N$; setting $m_N := \lceil N / 2 \rceil + 1$ enforces $2 m_N \ge N + 2$ for all $N \ge 2$) and define*
   ~~~math
   h_N(z) := (z - z^{-1}) + \bigl(z^{2 m_N} + z^{-2 m_N}\bigr) \in \mathbb{Z}[z, z^{-1}]^{\tau}, \qquad \|h_N\|_1 = 4.
   ~~~
   *Then for every $0 \le i < N$, the constant term $A_{i, 0} = [z^0]\bigl(h_N(z)^i\bigr)$ satisfies*
   ~~~math
   A_{i, 0} = \begin{cases}
   0 & \text{if } i \not\equiv 0 \pmod 4, \\
   (-1)^q \dbinom{4q}{2q} \dbinom{2q}{q} \ne 0 & \text{if } i = 4q \equiv 0 \pmod 4.
   \end{cases}
   ~~~
   *In particular, **exactly $\lfloor 3N / 4 \rfloor$ observation indices** $i \in \{0, 1, \dots, N - 1\}$ (every $i \equiv 1, 2, 3 \pmod 4$) have $A_{i, 0} = 0$.*
2. **Closed-form integer bases on `BC-01` ($\sqrt{2}$) and `BC-04` ($\varphi$):** *Fix $N \ge 2$ and any effective rational guard $\eta \in \mathbb{Q} \cap (0, 1/4)$, and set $m_N := \lfloor N / 2 \rfloor + 1$ and integer threshold $T_N(\eta) := \lceil \Delta \cdot 4^{N-1} / (2\eta) \rceil$ ($\Delta = 8$ for $\sqrt{2}$, $\Delta = 5$ for $\varphi$). Advance the linear recurrence $H_r$ (resp. $L_r$) to the **first odd index** $r_N = 2 k_N + 1 \ge 1$ satisfying $H_{r_N} \ge T_N(\eta)$ (resp. $L_{r_N} \ge T_N(\eta)$), and emit the single integer base*
   ~~~math
   b_N(\sqrt{2}) := H_{r_N} + H_{2 m_N r_N} \in \mathbb{Z}_{\ge 4},
   \qquad
   b_N(\varphi) := L_{r_N} + L_{2 m_N r_N} \in \mathbb{Z}_{\ge 4}.
   ~~~
   *Because $\beta_N = \varepsilon_0^{r_N} = (\beta_N - \beta_N^{-1}) + \beta_N^{-1} > \beta_N - \beta_N^{-1} \ge T_N(\eta)$ (with **zero** additive loss) and $|x - \bar{x}| = \sqrt{\Delta} < \Delta$, Proposition 1(3) gives $0 < |\delta_i| < \eta$ for all $\lfloor 3N / 4 \rfloor$ indices $1 \le i < N$ with $i \not\equiv 0 \pmod 4$. Every such observation satisfies $\{b_N^i x\} \in (0, \eta) \cup (1 - \eta, 1)$, concentrating a fraction **$\lfloor 3N / 4 \rfloor / N \ge 3/4 - 3/(4N)$** within circular distance $\eta$ of $0 \in \mathbb{T}$ and certifying*
   ~~~math
   D_N(x; b_N) \ge \frac{\lfloor 3N / 4 \rfloor}{N} - 2\eta \ge \frac{3}{4} - \frac{3}{4N} - 2\eta.
   ~~~
3. **Bit-length, runtime, and unconditional binary polynomial-time permutation defeat below $3/4$:** *Choosing $\eta = 1/(8N)$ gives $T_N = 4 N \Delta \cdot 4^{N-1} = N \Delta \cdot 4^N$, $r_N = \Theta_x(N)$, and sharp quadratic output bit length*
   ~~~math
   \ell(b_N) = 2 m_N \bigl(2N + \log_2 N + O_x(1)\bigr) = 2 N^2 + O_x(N \log N).
   ~~~
   *Computations use pure integer Lucas doubling (or linear iteration) with **zero** oracle queries to $x$ and **zero** rejected candidates, taking $O_x(N^2 \log N)$ bit operations via doubling ($O_x(N^2 \log^2 N)$ steps on the `GF-696` plain reference machine; $O_x(N^4)$ bit operations under naive step-by-step recurrence). Compiling the two-element horizon list $N \mapsto [b_N(\sqrt{2}), b_N(\varphi)]$ through [GF-697 §4](../../notes/phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists) constructs **one unconditional stateless binary polynomial-time permutation** $\pi : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 2}$, with binary polynomial-time inverse $\pi^{-1}(b) \le 2(b - 1)$, such that for **both** $x \in \{\sqrt{2}, \varphi\}$, **every** fixed tolerance $0 < \epsilon < 3/4$, and both extreme scans `E` and `PE`:*
   ~~~math
   1 \le J_{\mathrm{PE}, \pi}(x; N, \epsilon) \le J_{\mathrm{E}, \pi}(x; N, \epsilon) \le 4 N \cdot 2^{\lceil\sqrt{N}\rceil} \quad (N \ge N_0(\epsilon)),
   \qquad
   \lim_{N \to \infty} \frac{\ln J_{\mathrm{E}, \pi}(x; N, \epsilon)}{N} = 0 < I(\epsilon).
   ~~~
   *On the `GF-696` plain description machine, for every fixed quadratic-cap coefficient $c > 2$, $C_x^t(N, \epsilon; \lceil c N^2 \rceil) = O_x(1)$ holds across `E` and `PE` for every fixed $0 < \epsilon < 3/4$ under clock $t(N) = O_x(N^2 \log^2 N)$.*
4. **General real quadratic irrationals in norm-$-1$ orders:** *More generally, for any real quadratic irrational $x$ ($A x^2 + B x + C = 0$, $A \in \mathbb{Z}_{\ge 1}$, $\Delta = B^2 - 4AC > 0$ non-square) whose discriminant admits an integer solution $(u_0, v_0) \in \mathbb{Z}_{\ge 1}^2$ to $u_0^2 - \Delta v_0^2 = -4$ (putting $\varepsilon_0 = (u_0 + v_0 \sqrt{\Delta})/2 > 1$ with $\varepsilon_0 \bar{\varepsilon}_0 = -1$), setting $T_N = 4 N \Delta (4A)^{N-1}$, choosing the least odd $r_N$ with $\varepsilon_0^{r_N} - \varepsilon_0^{-r_N} \ge T_N$, and emitting $b_N = A h_N(\varepsilon_0^{r_N}) \in \mathbb{Z}_{\ge 2}$ achieves $\ell(b_N) = N^2 \log_2(4A) + O_x(N \log N)$ and the identical $< 3/4$ binary polynomial-time extreme-discrepancy defeat.*

**Proof.**
For (1), expand $h_N(z)^i = \sum_{a=0}^i \binom{i}{a} (z - z^{-1})^{i-a} (z^{2 m_N} + z^{-2 m_N})^a$. Every term of $(z^{2 m_N} + z^{-2 m_N})^a$ has exponent $2 m_N(a - 2u)$ ($0 \le u \le a$). Whenever $a - 2u \ne 0$, $|2 m_N(a - 2u)| \ge 2 m_N \ge N + 1 > i \ge i - a$, whereas $(z - z^{-1})^{i-a}$ has exponents strictly inside $[-(i - a), i - a]$. Hence only $a = 2u$ (the $z^0$ constant term $\binom{2u}{u}$ of $(z^{2 m_N} + z^{-2 m_N})^{2u}$) can pair with $(z - z^{-1})^{i - 2u}$ to reach $z^0$:
~~~math
A_{i, 0} = \sum_{u = 0}^{\lfloor i/2 \rfloor} \binom{i}{2u} \binom{2u}{u} \bigl([z^0]\,(z - z^{-1})^{i - 2u}\bigr).
~~~
If $i$ is odd, $i - 2u$ is odd for all $u$, so $[z^0]\,(z - z^{-1})^{i - 2u} = 0$ and $A_{i, 0} = 0$. If $i = 2s$ is even, $[z^0]\,(z - z^{-1})^{2(s - u)} = (-1)^{s - u} \binom{2s - 2u}{s - u}$, and the multinomial identity $\binom{2s}{2u}\binom{2u}{u}\binom{2s - 2u}{s - u} = \frac{(2s)!}{(u!)^2((s - u)!)^2} = \binom{2s}{s}\binom{s}{u}^2$ yields
~~~math
A_{2s, 0} = \binom{2s}{s} \sum_{u=0}^s (-1)^{s - u} \binom{s}{u}^2
= \binom{2s}{s} [w^s]\bigl((w - 1)^s (w + 1)^s\bigr)
= \binom{2s}{s} [w^s]\bigl((w^2 - 1)^s\bigr).
~~~
When $s$ is odd ($i \equiv 2 \pmod 4$), $(w^2 - 1)^s$ contains only even powers of $w$, so $[w^s]\,(w^2 - 1)^s = 0$. When $s = 2q$ is even ($i = 4q$), $[w^{2q}]\,(w^2 - 1)^{2q} = (-1)^q \binom{2q}{q}$, giving $A_{4q, 0} = (-1)^q \binom{4q}{2q}\binom{2q}{q} \ne 0$. Among $0 \le i < N$, multiples of $4$ count $\lceil N / 4 \rceil = N - \lfloor 3N / 4 \rfloor$, leaving $\lfloor 3N / 4 \rfloor$ zero constant terms.

For (2), $h_N(\beta_N) = (\beta_N - \beta_N^{-1}) + (\beta_N^{2 m_N} + \beta_N^{-2 m_N})$ matches $H_{r_N} + H_{2 m_N r_N}$ on `BC-01` and $L_{r_N} + L_{2 m_N r_N}$ on `BC-04` because $r_N$ is odd ($\bar{\varepsilon}_0^{r_N} = -\varepsilon_0^{-r_N}$) and $2 m_N r_N$ is even ($\bar{\varepsilon}_0^{2 m_N r_N} = +\varepsilon_0^{-2 m_N r_N}$). Minimality of odd $r_N$ gives $\varepsilon_0^{r_N} > \varepsilon_0^{r_N} - \varepsilon_0^{-r_N} \ge T_N(\eta)$ and (for $r_N \ge 3$) $\varepsilon_0^{r_N - 2} - \varepsilon_0^{-(r_N - 2)} < T_N(\eta) \implies \beta_N < \varepsilon_0^2(T_N(\eta) + 1)$. By Proposition 1(3) with $A = 1, \|h_N\|_1 = 4$, every $1 \le i < N$ with $i \not\equiv 0 \pmod 4$ satisfies $0 < |\delta_i| \le \frac{1}{2} \cdot 4^{N-1} \sqrt{\Delta} / \beta_N < \frac{1}{2} \cdot 4^{N-1} \Delta / T_N(\eta) \le \eta$. All $\lfloor 3N / 4 \rfloor$ such indices therefore avoid $[\eta, 1 - \eta)$, leaving at most $N - \lfloor 3N / 4 \rfloor$ points in $[\eta, 1 - \eta)$ and giving deficit $(1 - 2\eta) - (N - \lfloor 3N/4 \rfloor)/N = \lfloor 3N/4 \rfloor / N - 2\eta \le D_N(x; b_N)$.

For (3) and (4), $b_N = A h_N(\beta_N) = A \beta_N^{2 m_N}(1 + O(\beta_N^{-(2 m_N - 1)}))$ with $\log_2 \beta_N = N \log_2(4A) + \log_2 N + O_x(1)$ and $2 m_N = N + O(1)$, giving $\ell(b_N) = N^2 \log_2(4A) + O_x(N \log N)$ ($2 N^2 + O_x(N \log N)$ when $A = 1$). Computing $H_n$ or $L_n$ at $n = 2 m_N r_N = \Theta_x(N^2)$ via $O(\log N)$ doubling steps $(U_{2q}, U_{2q+1})$ on $O_x(N^2)$-bit integers takes $O_x(N^2 \log N)$ bit operations (even schoolbook multiplication gives $O_x(N^4)$ bit operations). Feeding the $2$-element list at each $N \ge 2$ ($u \le 2(N - 1) < 2N$) into `GF-697` §4 gives $s_u = 2u \cdot 2^{\lceil\sqrt{N}\rceil} \le 4 N \cdot 2^{\lceil\sqrt{N}\rceil}$, binary polynomial-time evaluation via horizons $\le \ell(4j)^2$, and $\pi^{-1}(b) \le 2(b - 1)$. Given fixed $0 < \epsilon < 3/4$, $\frac{3}{4} - \frac{3}{4N} - \frac{1}{4N} = \frac{3}{4} - \frac{1}{N} > \epsilon$ for all $N > (3/4 - \epsilon)^{-1}$, proving eventual instantaneous (hence persistent) extreme failure by deadline $4 N \cdot 2^{\lceil\sqrt{N}\rceil}$. $\square$

---

## 3. Separation of One-Sided Conclusions (`S` / `PS` vs. `E` / `PE`)

### 3.1 Exact Period-$8$ Sign Split of the Two-Scale $3/4$ Construction

Unlike `GF-708` Theorem 1—where norm-$+1$ conjugation $\bar{\varepsilon}_1 = +\varepsilon_1^{-1}$ keeps all $\lfloor N / 2 \rfloor$ odd perturbations on the **same** side of zero—the two-scale norm-$-1$ base of Theorem 1 splits its $\lfloor 3N / 4 \rfloor$ collapsed points symmetrically into **two boundary clusters of asymptotic density $3/8$ each** across the cut $0 \equiv 1$. To prevent the high-scale exponent $2 m_N$ from reaching $E \in \{1, 2\}$ at the top even index $i = N - 2$ when $N$ is even (where $z^{2 m_N} \cdot z^{-(N - 2)} = z^2$ if $2 m_N = N$), we enforce $2 m_N \ge N + 2$ across all $N \ge 2$ (which already holds for $m_N = \lfloor N/2 \rfloor + 1$ at even $N$, and holds for all $N \ge 2$ upon setting $m_N := \lceil N / 2 \rceil + 1$).

**Theorem 2 (`Paper proof` · Exact period-$8$ one-sided partition of the two-scale $3/4$ base).** *Let $N \ge 2$, choose any integer $m_N$ with $2 m_N \ge N + 2$ (e.g. $m_N = \lceil N / 2 \rceil + 1$), and define $h_N(z) = (z - z^{-1}) + (z^{2 m_N} + z^{-2 m_N})$. Assume $x > \bar{x}$ (which holds for both `BC-01` $\sqrt{2} > -\sqrt{2}$ and `BC-04` $\varphi > \bar{\varphi}$) and $\beta_N > 2 \cdot 4^{N-1}|x - \bar{x}|/\eta$ ($0 < \eta < 1/4$).*

1. **Exact leading error coefficients:** *For every $1 \le i < N$ with $i \not\equiv 0 \pmod 4$, the lowest positive surviving frequency $E_*(i) = \min\{E \ge 1 : A_{i, E} \ne 0\}$ and its signed weight $(-1)^{E_*(i)} A_{i, E_*(i)}$ are given in closed form by:*
   - *For odd $i = 2s + 1$ ($0 \le s < \lfloor N / 2 \rfloor$), $E_*(2s + 1) = 1$ and*
     ~~~math
     (-1)^1 A_{2s+1, 1} = -(-1)^{\lfloor s/2 \rfloor} \binom{2s + 1}{s} \binom{s}{\lfloor s / 2 \rfloor} \ne 0.
     ~~~
   - *For singly-even $i = 4q + 2$ ($s = 2q + 1$ odd), $E_*(4q + 2) = 2$ and*
     ~~~math
     (-1)^2 A_{4q+2, 2} = \frac{(-1)^q}{q + 1} \binom{4q + 2}{2q} \binom{2q}{q} \ne 0.
     ~~~
2. **Exact period-$8$ one-sided counts:** *Across $i \in \{0, 1, \dots, N - 1\}$, the $\lfloor 3N / 4 \rfloor$ collapsed observations partition by $i \bmod 8$ into:*
   - **Right-of-zero strip $(0, \eta)$ ($\delta_i > 0$):** *every $i \equiv 2, 5, 7 \pmod 8$, numbering exactly*
     ~~~math
     c_{\mathrm{pos}}(N) := \#\bigl\{0 \le i < N : i \bmod 8 \in \{2, 5, 7\}\bigr\} = \left\lfloor \frac{\lfloor 3N / 4 \rfloor}{2} \right\rfloor;
     ~~~
   - **Left-of-zero strip $(1 - \eta, 1)$ ($\delta_i < 0$):** *every $i \equiv 1, 3, 6 \pmod 8$, numbering exactly*
     ~~~math
     c_{\mathrm{neg}}(N) := \#\bigl\{0 \le i < N : i \bmod 8 \in \{1, 3, 6\}\bigr\} = \left\lceil \frac{\lfloor 3N / 4 \rfloor}{2} \right\rceil.
     ~~~
   *Each one-sided boundary strip therefore receives only **$3/8 + O(1/N) < 1/2$** of the collapsed observations. Unconditionally, deficit on $[0, 1 - \eta)$ certifies the one-sided lower bound*
   ~~~math
   D_N^\star(x; b_N) \ge \frac{c_{\mathrm{neg}}(N)}{N} - \eta \ge \frac{3}{8} - \frac{3}{8N} - \eta
   ~~~
   *(with no upper bound claimed unconditionally without controlling $\{A_{4q, 0} x + \delta_{4q}\}$). Conditionally, **if** along $N \to \infty$ (with $\eta_N \to 0$) the $\lceil N / 4 \rceil$ non-collapsed coordinates $\{A_{4q, 0} x + \delta_{4q}\}$ equidistribute on $[0, 1)$, the empirical orbit measure converges weakly to $\mu_{\mathrm{lim}} = \frac{3}{8}\delta_0 + \frac{3}{8}\delta_1 + \frac{1}{4}\mathrm{Leb}$ on $[0, 1]$ (identifying $0 \equiv 1$ on $\mathbb{T}$ while splitting $0^+$ from $1^-$ on $[0, 1)$), whose cumulative error $F_{\mu_{\mathrm{lim}}}(u) - u = \frac{3}{8} - \frac{3}{4}u$ ($0 < u < 1$) yields*
   ~~~math
   D(\mu_{\mathrm{lim}}) = \frac{3}{4} > \frac{1}{2}
   \qquad \text{versus} \qquad
   D^\star(\mu_{\mathrm{lim}}) = \sup_{0 < u < 1} \left|\frac{3}{8} - \frac{3}{4} u\right| = \frac{3}{8} < \frac{1}{2}.
   ~~~

**Proof.**
Because $2 m_N \ge N + 2 \ge i + 3$ for all $1 \le i \le N - 1$, every term of $(z^{2 m_N} + z^{-2 m_N})^a$ with nonzero exponent has magnitude $\ge 2 m_N$, so multiplying by $(z - z^{-1})^{i - a}$ shifts it to magnitude $\ge 2 m_N - (i - 1) \ge 4 > 2$. Hence for $E \in \{1, 2\}$, $A_{i, E}$ receives contributions exclusively from the $z^0$ constant term $\binom{2u}{u}$ of even powers $a = 2u$:
~~~math
A_{i, E} = \sum_{u = 0}^{\lfloor i/2 \rfloor} \binom{i}{2u} \binom{2u}{u} \bigl([z^E]\,(z - z^{-1})^{i - 2u}\bigr) \qquad (E \in \{1, 2\}).
~~~
- *Odd $i = 2s + 1$:* $(z - z^{-1})^{2(s - u) + 1}$ has $[z^1] = (-1)^{s - u} \binom{2s - 2u + 1}{s - u}$. Using $\binom{2s+1}{2u}\binom{2u}{u}\binom{2s-2u+1}{s-u} = \binom{2s+1}{s}\binom{s}{u}\binom{s+1}{u}$ gives
  ~~~math
  A_{2s+1, 1} = \binom{2s + 1}{s} \sum_{u=0}^s (-1)^{s - u} \binom{s}{u} \binom{s + 1}{u}
  = \binom{2s + 1}{s} [w^s]\bigl((1 - w)^s (1 + w)^{s + 1}\bigr)
  = \binom{2s + 1}{s} [w^s]\bigl((1 - w^2)^s (1 + w)\bigr).
  ~~~
  For even $s = 2q$, $[w^{2q}]\,(1 - w^2)^{2q}(1 + w) = (-1)^q \binom{2q}{q}$; for odd $s = 2q + 1$, $[w^{2q+1}]\,(1 - w^2)^{2q+1}(1 + w) = [w^{2q}]\,(1 - w^2)^{2q+1} = (-1)^q \binom{2q + 1}{q}$. Both cases equal $(-1)^{\lfloor s/2 \rfloor} \binom{s}{\lfloor s/2 \rfloor} \ne 0$, so $E_*(2s + 1) = 1$ and $(-1)^1 A_{2s+1, 1}$ has sign $-(-1)^{\lfloor s/2 \rfloor}$: negative for $s \equiv 0, 1 \pmod 4$ ($i \equiv 1, 3 \pmod 8$) and positive for $s \equiv 2, 3 \pmod 4$ ($i \equiv 5, 7 \pmod 8$).
- *Singly-even $i = 2s$ with $s = 2q + 1$ odd:* $(z - z^{-1})^{2(s - u)}$ has no odd exponents ($A_{2s, 1} = 0$), and for $u \le s - 1$ its $[z^2]$ coefficient is $(-1)^{s - u - 1}\binom{2s - 2u}{s - u - 1}$. Using $\binom{2s}{2u}\binom{2u}{u}\binom{2s - 2u}{s - u - 1} = \binom{2s}{s - 1}\binom{s - 1}{u}\binom{s + 1}{u}$ and $s - 1 = 2q$ gives
  ~~~math
  A_{4q+2, 2} = \binom{4q + 2}{2q} [w^{2q}]\bigl((1 - w)^{2q}(1 + w)^{2q + 2}\bigr)
  = \binom{4q + 2}{2q} [w^{2q}]\bigl((1 - w^2)^{2q}(1 + 2w + w^2)\bigr)
  = \binom{4q + 2}{2q}\left((-1)^q \binom{2q}{q} + (-1)^{q-1} \binom{2q}{q - 1}\right)
  = \frac{(-1)^q}{q + 1} \binom{4q + 2}{2q} \binom{2q}{q} \ne 0,
  ~~~
  which is positive for even $q$ ($i \equiv 2 \pmod 8$) and negative for odd $q$ ($i \equiv 6 \pmod 8$).

Checking the eight residues $r \in \{0, \dots, 7\}$ verifies $c_{\mathrm{pos}}(8m + r) = 3m + (0, 0, 0, 1, 1, 1, 2, 2)_r = \lfloor \lfloor 3(8m+r)/4 \rfloor / 2 \rfloor$ and $c_{\mathrm{neg}}(8m + r) = 3m + (0, 0, 1, 1, 2, 2, 2, 3)_r = \lceil \lfloor 3(8m+r)/4 \rfloor / 2 \rceil$ for every $m \ge 0$ and $0 \le r < 8$. Proposition 1(3) supplies the signs of $\delta_i$ since $\beta_N > 2 \cdot 4^{N-1}|x - \bar{x}|/\eta > \frac{1}{2} \cdot 4^{N-1}$. $\square$

### 3.2 Unrestricted-Height One-Sided Collapse to $(N - 1)/N \to 1$ Inside $\mathbb{Z}[z, z^{-1}]^{\tau}$

Does the algebra of norm-$-1$ Laurent traces itself forbid concentrating strictly more than $1/2$ of observations **one-sidedly**? **No.** Already at $N = 5$, the single-scale degree-$6$ integer polynomial
~~~math
h_{\mathrm{deg6}}(z) := -(z - z^{-1}) - (z^2 + z^{-2}) + (z^3 - z^{-3}) + 2(z^4 + z^{-4}) + 2(z^5 - z^{-5}) + (z^6 + z^{-6}) \in \mathbb{Z}[z, z^{-1}]^{\tau}
~~~
has positive leading coefficient $c_6 = +1$, $[z^0] h_{\mathrm{deg6}}^i = 0$ for all $1 \le i \le 4$ (`4/5 = 80%` circular), and leading signed weights $(-1)^1 A_{i, 1} = (+1, +4, -3, +4)$—placing **`3/5 = 60% > 1/2` one-sidedly into $(0, \eta)$** (`Control C2`). Furthermore, when no polynomial cap is imposed on degree or bit length (Regime `M3`), pure norm-$-1$ multi-scale Laurent traces collapse **all $N - 1$ positive-time observations** one-sidedly into $(0, \eta)$ for **every** $N \ge 2$ (matching the non-algebraic Weyl existence bound of [GF-667](../../notes/phase93/Applications/README.md) / [GF-698](../../notes/phase96/NativeSources/README.md) via pure unit-trace algebra):

**Theorem 3 (`Paper proof` · Unrestricted-height $(N - 1)/N$ one-sided collapse within $\mathbb{Z}[z, z^{-1}]^{\tau}$).** *For every integer $N \ge 2$ and every $0 < \eta < 1/2$, there exists a nonconstant norm-$-1$-invariant integer Laurent polynomial $h_N(z) \in \mathbb{Z}[z, z^{-1}]^{\tau}$ with strictly positive leading coefficient $c_{d_N} > 0$ such that:*

1. $[z^0]\bigl(h_N(z)^i\bigr) = 0$ **and** $(-1)^1 A_{i, 1} = [z^{-1}]\bigl(h_N(z)^i\bigr) > 0$ *for **every** $1 \le i \le N - 1$ (so $E_*(i) = 1$ with uniform positive sign across the entire horizon); and*
2. *Evaluating $b_N = h_N(\varepsilon_0^{r_N}) \in \mathbb{Z}_{\ge 2}$ at sufficiently large odd $r_N$ places **all $N - 1$ observations** $\{b_N^i x\}$ ($1 \le i < N$) **one-sidedly inside $(0, \eta)$** for both `BC-01` ($\sqrt{2}$) and `BC-04` ($\varphi$), achieving one-sided fraction $(N - 1)/N = 1 - 1/N \to 1$ and $D_N^\star(x; b_N) \ge 1 - 1/N - \eta$.*

**Proof.**
Set $M = N - 1 \ge 1$. Under Proposition 1(2) ($v = z - z^{-1}$, $z = e^{\mathrm{i}\theta}$), write $\Lambda(P) := [z^0] P(z - z^{-1}) = \pi^{-1} \int_{-\pi/2}^{\pi/2} P(2\mathrm{i}\sin\theta)\,d\theta$ for $P \in \mathbb{R}[v]$. Comparing $\binom{2s + 1}{s}$ with $\frac{1}{2}\binom{2s + 2}{s + 1}$ on odd powers $v^{2s+1}$ yields the exact linear identity
~~~math
[z^{-1}]\,P(z - z^{-1}) = \frac{1}{2}\Lambda\bigl(v P(v)\bigr) = \frac{\mathrm{i}}{\pi} \int_{-\pi/2}^{\pi/2} P(2\mathrm{i}\sin\theta) \sin\theta\,d\theta \qquad (\forall P \in \mathbb{R}[v]).
~~~
Consider the target continuous loop $F_1(\theta) := -e^{2\mathrm{i}\theta} = (-1 + 2\sin^2\theta) - 2\mathrm{i}\sin\theta\sqrt{1 - \sin^2\theta}$ on $\theta \in [-\pi/2, \pi/2]$ (whose real part is even in $t = \sin\theta$ and imaginary part is odd in $t$). For every $i \ge 1$,
~~~math
\frac{1}{\pi} \int_{-\pi/2}^{\pi/2} F_1(\theta)^i\,d\theta = \frac{(-1)^i}{\pi} \int_{-\pi/2}^{\pi/2} e^{2\mathrm{i} i \theta}\,d\theta = 0,
~~~
while its first negative-frequency functional is **strictly positive for every $i \ge 1$**:
~~~math
\mathcal{Z}_i(F_1) := \frac{\mathrm{i}}{\pi} \int_{-\pi/2}^{\pi/2} F_1(\theta)^i \sin\theta\,d\theta
= -\frac{(-1)^i}{\pi} \int_{-\pi/2}^{\pi/2} \sin(2i\theta)\sin\theta\,d\theta
= -\frac{(-1)^i}{\pi} \cdot (-1)^{i - 1} \frac{4 i}{4 i^2 - 1}
= +\frac{4 i}{\pi(4 i^2 - 1)} > 0.
~~~
Define the cumulant map $\vec{\kappa}(F) = (\kappa_1(F), \dots, \kappa_M(F)) \in \mathbb{R}^M$ from the moments $\mu_i(F) = \pi^{-1}\int_{-\pi/2}^{\pi/2} F(\theta)^i\,d\theta$ via $\kappa_n = \mu_n - \sum_{r=1}^{n-1}\binom{n-1}{r-1}\kappa_r \mu_{n-r}$. Because $\vec{\mu}(F_1) = \vec{0}$, $\vec{\kappa}(F_1) = \vec{0}$ and the Fréchet differential $d\vec{\kappa}|_{F_1}$ equals $d\vec{\mu}|_{F_1}$. Along the $M$ even rational Chebyshev perturbations $\phi_k(\theta) := \cos(2(k - 1)\theta) = (-1)^{k-1} T_{2(k-1)}(\sin\theta) \in \mathbb{Q}[v^2]$ ($1 \le k \le M$), orthogonality on $[-\pi/2, \pi/2]$ gives
~~~math
\left.\frac{\partial \kappa_i}{\partial \alpha_k}\right|_{F_1}
= \frac{i (-1)^{i-1}}{\pi} \int_{-\pi/2}^{\pi/2} e^{2\mathrm{i}(i - 1)\theta} \cos\bigl(2(k - 1)\theta\bigr)\,d\theta
= \begin{cases}
1 & \text{if } i = k = 1, \\
(-1)^{k - 1} \dfrac{k}{2} & \text{if } i = k \ge 2, \\
0 & \text{if } i \ne k.
\end{cases}
~~~
Since this $M \times M$ Jacobian is diagonal and invertible, for sufficiently small $\rho > 0$ the $M + 1$ vertices $F_1 + \rho \vec{w}_j \cdot \vec{\phi}$ ($0 \le j \le M$) of a centered simplex around $F_1$ map to a simplex in $\mathbb{R}^M$ containing $\vec{0}$ strictly in its interior, while keeping $\mathcal{Z}_i > \frac{2i}{\pi(4i^2 - 1)} > 0$ ($1 \le i \le M$). By Weierstrass approximation of $\sqrt{1 - t^2}$ on $[-1, 1]$ by even rational polynomials (plus a tiny positive multiple $\delta \cos(2 K_0 \theta)$ with $K_0 > M$ even, whose top $v^{2K_0}$—hence $z^{2K_0}$—coefficient is $+2^{-1}\delta > 0$), we obtain $M + 1$ rational polynomials $Q_0, \dots, Q_M \in \mathbb{Q}[v]$ with positive top $z$-coefficients whose cumulant simplex still contains $\vec{0}$ strictly in its interior and satisfies $|\mu_r(Q_0)|, |\kappa_r(Q_0)| \le \varepsilon_M$ ($1 \le r \le M$) for $\varepsilon_M > 0$ arbitrarily small.

Let $D \in \mathbb{Z}_{\ge 1}$ be a common denominator of all coefficients of $Q_0, \dots, Q_M$, and set $B_j(z) := D \cdot Q_j(z - z^{-1}) \in \mathbb{Z}[z, z^{-1}]^{\tau}$ ($0 \le j \le M$). Because uniform scaling transforms cumulants by the invertible positive diagonal matrix $\vec{\kappa}(B_j) = \mathrm{diag}(D, D^2, \dots, D^M)\vec{\kappa}(Q_j)$, the integer vectors $\vec{\kappa}(B_0), \dots, \vec{\kappa}(B_M) \in \mathbb{Z}^M$ still span a simplex containing $\vec{0}$ strictly in its interior! By Cramer's rule over $\mathbb{Q}$, there exist **strictly positive integers** $m_0, m_1, \dots, m_M \in \mathbb{Z}_{\ge 1}$ such that $\sum_{j=0}^M m_j \vec{\kappa}(B_j) = \vec{0}$. Place one copy of $B_0(z)$ at odd scale $L_1 = 1$, and place the remaining $K_{\mathrm{tot}} - 1$ copies ($K_{\mathrm{tot}} = \sum_{j=0}^M m_j$) at successively decoupled **odd** scales $L_2 < L_3 < \dots < L_{K_{\mathrm{tot}}}$ with $L_2 > N \deg(B_0) + 1$ and $L_{u+1} > N \deg(B_{(u)}) L_u$, forming $h_N(z) = B_0(z) + R_N(z) \in \mathbb{Z}[z, z^{-1}]^{\tau}$. Because odd powers preserve $\tau$-invariance ($(-z^{-1})^{L_u} = -(z^{L_u})^{-1}$) and the scales do not cross-interact up to power $M$:

1. Additivity of decoupled cumulants gives $\kappa_i(h_N) = \sum_{j=0}^M m_j \kappa_i(B_j) = 0$ for all $1 \le i \le M$, hence $[z^0]\,(h_N^i) = \mu_i(h_N) = 0$ for all $1 \le i \le M$; its highest-scale block has positive top coefficient $c_{d_N} > 0$.
2. Crucially, $\kappa_r(R_N) = \kappa_r(h_N) - \kappa_r(B_0) = -\kappa_r(B_0) = O_M(D^r \varepsilon_M)$ for all $1 \le r \le M$ (**independent of $K_{\mathrm{tot}}$!**), so $\mu_r(R_N) = O_M(D^r \varepsilon_M)$ for $1 \le r \le M$. Because $L_2 > M \deg(B_0) + 1$, only $[z^0]\,(R_N^r) = \mu_r(R_N)$ contributes to $[z^{-1}]\,(h_N^i)$:
   ~~~math
   [z^{-1}]\bigl(h_N(z)^i\bigr) = \sum_{r=0}^{i-1} \binom{i}{r} [z^{-1}]\bigl(B_0(z)^{i - r}\bigr) \mu_r(R_N)
   = D^i \left(\frac{4 i}{\pi(4 i^2 - 1)} + O_M(\varepsilon_M)\right) > 0 \qquad (1 \le i \le M)
   ~~~
   upon fixing $\varepsilon_M$ small enough. Choosing odd $r_N$ with $\varepsilon_0^{r_N} > \frac{1}{2}\|h_N\|_1^N \Delta / \eta$ gives $b_N = h_N(\varepsilon_0^{r_N}) \in \mathbb{Z}_{\ge 2}$ and $0 < \delta_i < \eta$ for all $1 \le i < N$ by Proposition 1(3). $\square$

*(Why Theorem 3 does not yield polynomial time:* Decoupling $K_{\mathrm{tot}} \ge N$ blocks requires $L_{K_{\mathrm{tot}}} > N^{K_{\mathrm{tot}} - 1} \ge N^{N - 1}$, inflating $\ell(b_N)$ past $N^{N-1}$ bits; see `Control C2` for an explicit $N = 6$ execution where $D$ has $77$ bits and each $m_j$ has $774$ bits.)

---

## 4. Proved Structural Obstructions

**Theorem 4 (`Paper proof` · Four structural barriers on horizon-dependent unit-trace bases).**

1. **Jensen / algebraic-branch bound on initial collapse length for bounded degree:** *Let $h(z) = \sum_{j=-d}^d c_j z^j \in \mathbb{C}[z, z^{-1}]$ ($d \ge 1, c_d \ne 0$) satisfy $h(-z^{-1}) = h(z)$, and suppose $[z^0]\bigl(h(z)^1\bigr) = \dots = [z^0]\bigl(h(z)^M\bigr) = 0$. Then*
   ~~~math
   M \le 2^{d + 1} - 2 \qquad (\text{and } M \le 3 \text{ for all } 1 \le d \le 4).
   ~~~
   *In particular, no nonconstant $\tau$-invariant Laurent polynomial has $[z^0]\,(h^i) = 0$ for all $i \ge 1$, and collapsing $1 \le i \le M_N$ with $M_N \to \infty$ forces growing Laurent degree $d_N \ge \log_2(M_N + 2) - 1 \to \infty$.*
2. **Dirichlet box-principle $\Omega(N^2)$ bit-length lower bound (obstructing `GF-705`'s $2^N$ linear cap for two-frequency mixed traces):** *Let $b_N = (\varepsilon_0^{R_1} - \varepsilon_0^{-R_1}) + (\varepsilon_0^{R_2} + \varepsilon_0^{-R_2})$ with positive integers $R_1$ odd and $R_2$ even. If $(R_1, R_2)$ avoids cross-resonance and low-exponent error leakage across differences of width $< N$—specifically, if $|u'' R_1 + v'' R_2| \ge \kappa N$ ($\kappa > 0$) holds for every integer pair $(u'', v'') \ne (0, 0)$ with $|u''|, |v''| < N$—then*
   ~~~math
   \max(R_1, R_2) \ge \frac{\kappa}{2} N(N + 1), \qquad \ell(b_N) \ge \frac{\kappa \log_2 \varepsilon_0}{2} N(N + 1) - O(1) = \Omega_x(\kappa N^2).
   ~~~
3. **Decoupled fourth-cumulant / Kac–Bernstein barrier at $3/4$:** *Let $Z = P(\vec{\theta}) + \mathrm{i} Q(\vec{\phi})$ on $\mathbb{T}^r \times \mathbb{T}^s$ couple an independent single-mode real cosine sum $P(\vec{\theta}) = \sum_{u=1}^r 2 a_u \cos(\alpha_u \theta_u)$ and sine sum $Q(\vec{\phi}) = \sum_{v=1}^s 2 b_v \sin(\beta_v \phi_v)$ ($a_u, b_v \in \mathbb{R}$ not all zero, $\alpha_u, \beta_v \in \mathbb{Z}_{\ge 1}$). Whenever $\mathbb{E}[Z^2] = 0$ (i.e. $S_2(a) := \sum_u a_u^2 = \sum_v b_v^2 =: S_2(b)$), the fourth moment is strictly negative:*
   ~~~math
   \mathbb{E}\bigl[Z^4\bigr] = -6\left(\sum_{u=1}^r a_u^4 + \sum_{v=1}^s b_v^4\right) < 0.
   ~~~
   *More generally, by the Kac–Bernstein theorem, **no** nonzero bounded random variable $Z = P + \mathrm{i} Q$ with independent real part $P$ and imaginary part $Q$ can satisfy $8$-fold rotational invariance $Z \stackrel{d}{=} e^{\mathrm{i}\pi / 4} Z$.*
4. **Norm-$+1$-only quadratic field barrier (e.g. `BC-02` $\sqrt{3}$):** *If $K = \mathbb{Q}(\sqrt{\Delta})$ contains **no** unit of norm $-1$ in $\mathcal{O}_K^\times$ (i.e. $u^2 - \Delta v^2 = -4$ has no integer solution, as for `BC-02` $\sqrt{3}$ where $u^2 - 3 v^2 = -1$ is impossible modulo $3$), then every unit $\eta \in \mathcal{O}_K^\times$ with $\eta > 1$ has $\bar{\eta} = +\eta^{-1}$. Consequently, any horizon-dependent Laurent polynomial $h_N(z) \in \mathbb{Z}[z, z^{-1}]$ satisfying $h_N(\eta_N) \in \mathbb{Z}$ (with Galois-invariant coefficients) satisfies $h_N(z^{-1}) = h_N(z)$ and obeys $[z^0]\bigl(h_N(z)^{2s}\bigr) \ge 1$ for **every** even $2s \ge 0$, capping formal trace collapse at $\lfloor N / 2 \rfloor \le N / 2$ regardless of degree or height.*

**Proof.**
(1) Write $h(z) = z^{-d} Q(z)$ where $Q(z) = \sum_{j=0}^{2d} c_{j-d} z^j$ has $Q(0) = c_{-d} = (-1)^d c_d \ne 0$. For $|T| < (\max_{|z|=1}|h(z)|)^{-1}$, Rouché's theorem and $\tau$-symmetry split the $2d$ roots of $z^d - T Q(z) = 0$ into $d$ roots $\alpha_1(T), \dots, \alpha_d(T)$ inside $|z| < 1$ ($\alpha_r(T)^d \sim c_{-d} T$ as $T \to 0$) and $d$ roots $-\alpha_1(T)^{-1}, \dots, -\alpha_d(T)^{-1}$ outside $|z| > 1$, factoring
~~~math
1 - T h(z) = \left(\frac{-c_d T}{\Pi(T)}\right) \prod_{r=1}^d \bigl(1 - \alpha_r(T) z^{-1}\bigr) \prod_{r=1}^d \bigl(1 + \alpha_r(T) z\bigr),
\qquad \Pi(T) := \prod_{r=1}^d \alpha_r(T).
~~~
Since $\log(1 - \alpha_r z^{-1})$ and $\log(1 + \alpha_r z)$ have zero $[z^0]$ constant term on $|z| = 1$ and $\Pi(T) \sim (-1)^{d+1} c_{-d} T = -c_d T$ as $T \to 0$, taking $[z^0]\log(1 - T h(z))$ yields
~~~math
\Pi(T) = -c_d T \exp\!\left(\sum_{i=1}^{\infty} a_i \frac{T^i}{i}\right), \qquad a_i := [z^0]\bigl(h(z)^i\bigr).
~~~
Every branch of $\Pi(T)$ under analytic continuation selects one member from each $\tau$-pair $\{\alpha_r, -\alpha_r^{-1}\}$, giving at most $D \le 2^d$ distinct branches $\Pi_\varepsilon(T)$. Since $c_d z^{2d} + \dots + c_{-d} - T^{-1} z^d = 0$ has $T$-independent nonzero leading and constant coefficients $c_d, c_{-d}$, all $2d$ roots are finite and nonzero across $T \in (\mathbb{C} \setminus \{0\}) \cup \{\infty\}$, so every elementary symmetric polynomial $e_j(\{\Pi_\varepsilon(T)\})$ ($1 \le j \le D$) is holomorphic on $(\mathbb{C} \cup \{\infty\}) \setminus \{0\}$ with pole order $\le j \le 2^d$ at $T = 0$. Clearing $T^{2^d}$ gives an irreducible polynomial $\mathcal{F}(T, Y) = \sum_{j=0}^D P_j(T) Y^{D - j} \in \mathbb{C}[T, Y]$ ($D \le 2^d$, $\deg_T P_j \le 2^d$) with $\mathcal{F}(T, \Pi(T)) \equiv 0$. As $T \to \infty$, $\Pi(T) = O(1)$ whereas $-c_d T \to \infty$, so $\Pi(T) \not\equiv -c_d T$ (proving that not all $a_i$ vanish) and $\mathcal{F}(T, -c_d T) \not\equiv 0$ is a nonzero polynomial in $T$ of degree $\le 2^d + D \le 2^{d+1}$. If $a_1 = \dots = a_M = 0$ and $a_{M+1} \ne 0$, then $\Pi(T) = -c_d T - \frac{c_d a_{M+1}}{M + 1} T^{M+2} + O(T^{M+3})$, forcing $\mathcal{F}(T, -c_d T) = O(T^{M+2})$ as $T \to 0$, hence $M + 2 \le 2^{d+1}$. For $d \le 4$ ($c_0 = 0$), setting $c_1 = 1$ gives $c_2^2 - c_3^2 + c_4^2 = 1$, $c_2^2 c_4 - 2 c_2 c_3 + c_2 + 2 c_3 c_4 = 0$, and $a_4 = 0$, whose resultant over $\mathbb{C}$ is nonvanishing ($c_1 = 0$ reduces to $d \le 3$ where $c_2^2 - c_3^2 = 0$ and $a_4 = 6 c_2^4 - 24 c_2^2 c_3^2 + 6 c_3^4 = -12 c_2^4 \ne 0$).

(2) The $N^2$ integers $\{u R_1 + v R_2 : 0 \le u, v < N\}$ all lie in $[0, (N - 1)(R_1 + R_2)]$. By Dirichlet's box principle, two distinct pairs $(u, v) \ne (u', v')$ satisfy $|(u - u')R_1 + (v - v')R_2| \le \frac{(N - 1)(R_1 + R_2)}{N^2 - 1} = \frac{R_1 + R_2}{N + 1} \le \frac{2 \max(R_1, R_2)}{N + 1}$. Setting $(u'', v'') = (u - u', v - v') \ne (0, 0)$ gives $|u''|, |v''| \le N - 1 < N$, so the hypothesis forces $\kappa N \le |u'' R_1 + v'' R_2| \le \frac{2 \max(R_1, R_2)}{N + 1}$, hence $\max(R_1, R_2) \ge \frac{\kappa}{2} N(N + 1)$. Since $R_1, R_2 \ge 1$ and $\varepsilon_0 > 1$, $b_N > \varepsilon_0^{\max(R_1, R_2)} - 2 \ge \frac{1}{2}\varepsilon_0^{\max(R_1, R_2)}$ for $\max(R_1, R_2) \ge 3$, yielding the bit-length bound.

(3) Direct integration gives $\mathbb{E}[P^2] = 2 S_2(a)$ and $\mathbb{E}[P^4] = 6 S_4(a) + 12(S_2(a)^2 - S_4(a)) = 12 S_2(a)^2 - 6 S_4(a)$ (similarly for $Q$). When $S_2(a) = S_2(b) = S_2$, $\mathbb{E}[Z^4] = \mathbb{E}[P^4] - 6 \mathbb{E}[P^2]\mathbb{E}[Q^2] + \mathbb{E}[Q^4] = 24 S_2^2 - 24 S_2^2 - 6(S_4(a) + S_4(b)) = -6(S_4(a) + S_4(b)) < 0$. Generally, if $P, Q$ are independent and $P + \mathrm{i} Q \stackrel{d}{=} e^{\mathrm{i}\pi/4}(P + \mathrm{i} Q) = \frac{P - Q}{\sqrt{2}} + \mathrm{i}\frac{P + Q}{\sqrt{2}}$, then $\frac{P - Q}{\sqrt{2}}$ and $\frac{P + Q}{\sqrt{2}}$ are independent, forcing $P$ and $Q$ to be Gaussian by the Kac–Bernstein theorem, impossible for bounded nonzero random variables.

(4) Under $\bar{\eta} = +\eta^{-1}$, Galois invariance $\sigma(h_N(\eta_N)) = h_N(\eta_N)$ forces $h_N(z^{-1}) = h_N(z)$, and [GF-708 §3.1](../../notes/phase97/NativeSearch/README.md#31-parity-and-cauchy-integral-barrier-on-symmetric-and-antisymmetric-laurent-traces) gives $[z^0]\,(h_N(z)^{2s}) = (2\pi)^{-1} \int_0^{2\pi} h_N(e^{\mathrm{i}\theta})^{2s}\,d\theta \ge 1$ for every $s \ge 0$. $\square$

---

## 5. Strongest Objection and Adversarial Checks

**Strongest Objection (False transfer from circular $3/4$ collapse to star discrepancy and `GF-705`'s $2^N$ search relation).**
*Statement of objection:* In `GF-708` Theorem 1, collapsing $\lfloor N / 2 \rfloor$ observations within $\eta$ of $\mathbb{Z}$ immediately yielded simultaneous binary polynomial-time permutation defeat across **all four** scans (`S`, `E`, `PS`, `PE`) below $1/2$ and solved `GF-705`'s $2^N$-capped search relation ($A = 1$). One might object either (i) that Theorem 1's $\lfloor 3N / 4 \rfloor$ collapse should similarly defeat star discrepancy `S`/`PS` below $3/4$, or conversely (ii) that because $b_N$ has quadratic bit length $\ell(b_N) = \Theta(N^2) \gg N + 1$, it cannot feed `GF-697` §4's binary polynomial-time permutation compiler or could contain uncancelled $\beta_N^{+2m_N}$ errors at $i \ge 2$.

*Complete resolution:*
1. **Why star transfer fails at the cut $0 \equiv 1$ while extreme transfer holds (`Theorem 2`):** Star discrepancy tests initial intervals $[0, u) \subseteq [0, 1)$, which cannot wrap across $0$ without taking $u \ge 1 - \eta$ (paying length $\approx 1$). By Theorem 2, the $\lfloor 3N / 4 \rfloor$ collapsed observations split into $c_{\mathrm{pos}}(N) \approx \frac{3}{8}N$ points in $(0, \eta)$ and $c_{\mathrm{neg}}(N) \approx \frac{3}{8}N$ points in $(1 - \eta, 1)$, leaving star discrepancy near $3/8 < 1/2$ (`Control C3`). By contrast, extreme discrepancy tests the single non-wrapping interior interval $[\eta, 1 - \eta) \subset [0, 1)$, whose deficit unites both boundary strips unconditionally (`Theorem 1(2)`).
2. **Why $\ell(b_N) = \Theta(N^2)$ compiles cleanly into a binary polynomial-time permutation while genuinely failing `GF-705`'s $2^N$ cap:**
   - *No positive-power error leakage:* In Proposition 1(3), $h_N(-z^{-1}) = h_N(z)$ pairs **every** positive power $\beta_N^E$ ($1 \le E \le 2 m_N i$), including cross-scale powers $\beta_N^{2 m_N(i - 1) - 1}$, with its exact Galois conjugate $\bar{\beta}_N^E = (-1)^E \beta_N^{-E}$ inside the rational integer $M_i \in \mathbb{Z}$, leaving $|\delta_i| \le \frac{1}{2} \cdot 4^i |x - \bar{x}| \beta_N^{-1}$ independent of $m_N$.
   - *`GF-697` §4 accepts $\mathrm{poly}(N)$-bit bases:* As audited in [GF-705 §1.3](../../notes/phase97/Complexity/README.md#13-detailed-audit-findings-on-gf-697-17-of-binarysearchreadmemd), `GF-697` §4 requires only that the list generator run in deterministic $N^{O(1)}$ bit time (here $O_x(N^2 \log N)$), because slot stretching $s_u = 2u \cdot 2^{\lceil\sqrt{N}\rceil}$ restricts forward evaluation $\pi(j)$ to horizons $N \le \ell(4j)^2$ ($\mathrm{poly}(\ell(j))$ bit time) and inverse evaluation $\pi^{-1}(b)$ to cutoff $2(b - 1)$ ($\mathrm{poly}(\ell(b))$ bit time).
   - *Genuine separation from `GF-705`'s $2^N$ cap:* By Theorem 4(2), $\ell(b_N) = \Omega(N^2)$ is unavoidable for two-frequency decoupled traces, so Theorem 1 does **not** place witnesses inside $[2, 2^N]$. (`GF-705`'s $2^N$ two-gap surrogate $> 3/8$, however, was already solved on $\sqrt{2}$ and $\varphi$ by `GF-708` Theorem 2 using norm-$+1$ traces!)

**Five additional adversarial checks:**
1. *Boundary leak at $2 m_N = N$:* Setting $2 m_N = N$ still preserves $A_{i, 0} = 0$ for $i \not\equiv 0 \pmod 4$ (since $N > i$), so Theorem 1 holds already for $2 m_N \ge N$; however, at $i = N - 2$ ($N$ even), $z^N \cdot z^{-(N - 2)} = z^2$ alters $A_{N-2, 2}$, whereas $2 m_N \ge N + 2$ in Theorem 2 keeps $2 m_N - (i - 1) \ge 4 > 2$ across all $1 \le i < N$ (`Control C4`).
2. *Interior shift $b_N = 1 + \tilde{h}_N(\beta_N)$:* Shifting by $+1$ avoids the $0 \equiv 1$ cut by collapsing $b_N^i x \equiv x + \delta_i \pmod 1$ near $\{x\} \in (0, 1)$, **provided** $[z^0]\tilde{h}_N^r = 0$ for *every* $1 \le r \le i$ (a single nonzero $[z^0] Z_{(4)}^4 = -12$ contaminates all $i \ge 4$ via $\binom{i}{4}(-12)$), and even complete collapse onto $\{x\}$ yields only $D_N^\star \to \max(\{x\}, 1 - \{x\}) = \varphi - 1 \approx 0.618$ on $\varphi$ and $2 - \sqrt{2} \approx 0.586$ on $\sqrt{2}$ at super-exponential degree (`Theorem 3` already reaches $D_N^\star \to 1$ at $0^+$ in that unrestricted regime).
3. *Single-quality rational multiples $b_N = m q_N$:* Because $\|b \sqrt{2}\| > (4b)^{-1}$ and $\|b \varphi\| > (4b)^{-1}$ hold for **every** integer $b \ge 2$ (`GF-698`), linear error amplification $b^{i-1}\|b x\|$ exceeds $1/4$ at $i = 2$ and $1/2$ at $i = 3$ for every $b \ge 2$, regardless of how large $b$ grows.
4. *Duplicate requests in `GF-697` §4:* Here $b_N < b_{N+1}$ strictly increases with $N$ for both constants, and cross-collisions between $b_N(\sqrt{2})$ and $b_{N'}(\varphi)$ (if any) are handled automatically by `GF-697` §4's first-occurrence activation without scanning $1 \dots j$.
5. *Fixed-base neutrality:* $b_N \to \infty$ varies with $N$ and says nothing about $\{b^i x\}$ for any fixed radix $b \ge 2$.

---

## 6. Exact Zero-Float Finite Controls (`C1`–`C6`)

**Finite certificate (exact rational/integer checks only; not asymptotic evidence).** All numbers below were computed using exact integer square-root brackets (`isqrt`) of width $\le 2^{-((N-1)\ell(b_N) + 64)}$ (verifying $\lfloor b_N^i x_- \rfloor = \lfloor b_N^i x_+ \rfloor$ at every $0 \le i < N$ before outward modulo-$1$ reduction, zero floating-point operations, PPM intervals outward-rounded via `floor..ceil`):

- **Control `C1` (Fixed-degree cross-resonance decay):** For `GF-708` §3.1's fixed $h_{\mathrm{fixed}}(z) = (z - z^{-1}) + (z^4 + z^{-4})$, across $0 \le i < 150$, $[z^0]\,(h_{\mathrm{fixed}}^i) = 0$ holds **only** at the five finite indices $i \in \{1, 2, 3, 6, 9\}$ (`5/150` zeros; $[z^0]\,h_{\mathrm{fixed}}^4 = -12$, $[z^0]\,h_{\mathrm{fixed}}^5 = +10$).
- **Control `C2` (Degree-$4$ impossibility vs. degree-$6$ finite one-sided $3/5 > 1/2$ witness & $N = 6$ simplex check):** Symbolic elimination confirms **zero** solutions over $\mathbb{C}$ to $[z^0] h^1 = \dots = [z^0] h^4 = 0$ for $1 \le d \le 4$. At $d = 6$, $h_{\mathrm{deg6}}(z)$ (§3.2) has $[z^0] h_{\mathrm{deg6}}^i = (1, 0, 0, 0, 0, 220)$ for $0 \le i \le 5$ (`4/150` zeros across $0 \le i < 150$) and signed weights $(-1)^1 A_{i, 1} = (+1, +4, -3, +4)$ on $1 \le i \le 4$. At $N = 5$ with guard $\eta = 10^{-3}$:
  - `BC-01` ($\sqrt{2}$, $r = 15$, $b = 28{,}171{,}712{,}979{,}378{,}629{,}049{,}196{,}388{,}349{,}650{,}004$, `115` bits): $(0, \eta)$ holds $i \in \{1, 2, 4\}$ (`3/5 = 60%`), $(1 - \eta, 1)$ holds $i \in \{3\}$ (`1/5`), certifying **$D_5 \in [799{,}964,\ 799{,}965]$ ppm ($> 3/4$)** and **one-sided star $D_5^\star \in [599{,}979,\ 599{,}980]$ ppm ($> 1/2$)**.
  - `BC-04` ($\varphi$, $r = 25$, $b = 22{,}292{,}111{,}931{,}396{,}342{,}894{,}877{,}626{,}781{,}254$, `105` bits): $(0, \eta)$ holds $i \in \{1, 2, 4\}$ (`3/5`), $(1 - \eta, 1)$ holds $i \in \{3\}$ (`1/5`), certifying **$D_5 \in [799{,}906,\ 799{,}907]$ ppm ($> 3/4$)** and **one-sided star $D_5^\star \in [599{,}946,\ 599{,}947]$ ppm ($> 1/2$)**.
  - At $N = 6$ ($M = 5$), exact rational execution of Theorem 3's $6$-vertex Chebyshev simplex around $-e^{2\mathrm{i}\theta}$ ($K_0 = 18$, common denominator $D$ of $77$ bits, strictly positive integer copy counts $m_0, \dots, m_5$ of $774$ bits each) verifies $\sum_{j=0}^5 m_j \kappa_i(B_j) = 0$ and $[z^{-1}]\,(h_6^i) > 0$ simultaneously for all $1 \le i \le 5$.
- **Control `C3` (Two-scale $3/4$ circular $> 1/2$ vs. one-sided $< 1/2$ separation across $N \in \{8, 16, 24, 32\}$):** Using $m_N = \lfloor N / 2 \rfloor + 1$ ($2 m_N = N + 2$), $\eta = 1/(8N)$, and least odd $r_N$ with $H_{r_N}$ (or $L_{r_N}$) $> 8 N \Delta \cdot 4^{N-1}$:

| $N$ | Source | $r_N$ | $2 m_N$ | $\ell(b_N)$ | Indices in $(0, \eta)$ | Indices in $(1 - \eta, 1)$ | Circular count | Certified $D_N$ (PPM) | Certified $D_N^\star$ (PPM) |
|---:|---|---:|---:|---:|---|---|---|---:|---:|
| 8 | `BC-01` $\sqrt{2}$ | 19 | 10 | 242 | `3/8` (`2,5,7`) | `3/8` (`1,3,6`) | **`6/8` (`75%`)** | **`845,562..845,563`** | `470,562..470,563` (`< 1/2`) |
| 8 | `BC-04` $\varphi$ | 33 | 10 | 230 | `3/8` (`2,5,7`) | `3/8` (`1,3,6`) | **`6/8` (`75%`)** | **`749,969..749,970`** | `374,999..375,000` (`< 1/2`) |
| 16 | `BC-01` $\sqrt{2}$ | 33 | 18 | 756 | `6/16` (`i ≡ 2,5,7 mod 8`) | `6/16` (`i ≡ 1,3,6 mod 8`) | **`12/16` (`75%`)** | **`815,258..815,259`** | `408,062..408,063` (`< 1/2`) |
| 16 | `BC-04` $\varphi$ | 57 | 18 | 713 | `6/16` (`i ≡ 2,5,7 mod 8`) | `6/16` (`i ≡ 1,3,6 mod 8`) | **`12/16` (`75%`)** | **`749,999..750,000`** | `374,999..375,000` (`< 1/2`) |
| 24 | `BC-01` $\sqrt{2}$ | 45 | 26 | 1,488 | `9/24` (`i ≡ 2,5,7 mod 8`) | `10/24` (`i ≡ 1,3,6 mod 8` + `16`*) | **`19/24` (`79.2%`)** | **`815,258..815,259`** | `428,029..428,030` (`< 1/2`) |
| 24 | `BC-04` $\varphi$ | 81 | 26 | 1,463 | `9/24` (`i ≡ 2,5,7 mod 8`) | `9/24` (`i ≡ 1,3,6 mod 8`) | **`18/24` (`75%`)** | **`749,999..750,000`** | `374,999..375,000` (`< 1/2`) |
| 32 | `BC-01` $\sqrt{2}$ | 59 | 34 | 2,551 | `12/32` (`i ≡ 2,5,7 mod 8`) | `13/32` (`i ≡ 1,3,6 mod 8` + `16`*) | **`25/32` (`78.1%`)** | **`784,008..784,009`** | `407,196..407,197` (`< 1/2`) |
| 32 | `BC-04` $\varphi$ | 105 | 34 | 2,479 | `12/32` (`i ≡ 2,5,7 mod 8`) | `12/32` (`i ≡ 1,3,6 mod 8`) | **`24/32` (`75%`)** | **`749,999..750,000`** | `374,999..375,000` (`< 1/2`) |

  *(\*Diagnostic note on `i = 16` for `BC-01` at $N = 24, 32$: at $q = 4$, $A_{16, 0} = +900{,}900 \ne 0$ does **not** formally collapse, yet $\{900{,}900 \sqrt{2}\} \approx 0.998342$ happens to exceed $1 - 1/(8N)$ for $N \in \{24, 32\}$, adding one unplanted point to $(1 - \eta, 1)$ while leaving $D_N^\star < 0.43 < 1/2$.)*

- **Control `C4` (Under-decoupled exponent failure):** Lowering $2 m_N$ below $N$ to $2 m = 6$ at $N = 8$ causes cross-resonance at $i = 7$: $([z^0] h^i)_{0 \le i < 8} = (1, 0, 0, 0, -12, 0, 0, +14)$, losing $i = 7$.
- **Control `C5` (Coprime linear-bit-length failure, confirming `Theorem 4(b)`):** Attempting to compress $\ell(b_N)$ to $O(N)$ bits at $N = 16$ via adjacent coprime frequencies $b = H_{33} + H_{34}$ (`44` bits on `BC-01`) and $b = L_{57} + L_{58}$ (`41` bits on `BC-04`) preserves $\gcd(r_1, r_1 + 1) = 1$, **yet** $(-s)r_1 + s(r_1 + 1) = +s$ produces unattenuated $\varepsilon_0^{-s}$ errors at all four singly-even indices $i \in \{2, 6, 10, 14\}$, ejecting all four from $(-\eta, \eta) \bmod 1$ and dropping circular hits back to the $8$ odd indices (`pos = [3, 7, 11, 15]`, `neg = [1, 5, 9, 13]` = `8/16 = 50%`), with $D_{16}(\varphi; L_{57} + L_{58}) \in [499{,}999,\ 500{,}000]$ ppm ($\le 1/2$) and $D_{16}^\star \in [249{,}999,\ 250{,}000]$ ppm ($\le 1/4$).
- **Control `C6` (Cross-source specificity at $N = 16$):** Evaluating $b_{16}(\sqrt{2})$ on `BC-04` ($\varphi$) gives `0` points in $(0, 1/128) \cup (127/128, 1)$, $D_{16} \in [240{,}989,\ 240{,}990]$ ppm, and $D_{16}^\star \in [151{,}203,\ 151{,}204]$ ppm; evaluating $b_{16}(\varphi)$ on `BC-01` ($\sqrt{2}$) likewise gives `0` cluster hits, $D_{16} \in [291{,}274,\ 291{,}275]$ ppm, and $D_{16}^\star \in [241{,}646,\ 241{,}647]$ ppm.

---

## 7. First Unsupported Step and Scope Boundaries

1. **First unsupported step for polynomial-time one-sided (`S` / `PS`) concentration past $1/2$ (`Open`):**
   To push one-sided concentration (and binary polynomial-time star-discrepancy permutation defeat) strictly past $1/2$ as $N \to \infty$ within Regime `M2` ($\ell(b_N) = N^{O(1)}$, $T(N) = N^{O(1)}$), one must exhibit a polynomial-degree sequence $h_N \in \mathbb{Z}[z, z^{-1}]^{\tau}$ ($d_N = N^{O(1)}$, $c_{d_N} > 0$, $\log \|h_N\|_1 = N^{O(1)}$) for which a single sign class $\{1 \le i < N : [z^0]\,(h_N^i) = 0 \text{ and } (-1)^{E_*(i)} A_{i, E_*(i)} > 0\}$ (or $< 0$) has cardinality $\ge (1/2 + \delta) N$ ($\delta > 0$ fixed, $N \ge N_0$). **First unsupported step:** Theorem 3 achieves $(N - 1)/N$ one-sidedly only by decoupling $K_{\mathrm{tot}} \ge N$ simplex blocks at odd scales $L_{K_{\mathrm{tot}}} \ge N^{N - 1}$ ($\ell(b_N) \ge N^{N - 1}$), while fixed-block-count constructions tested in Regime `M2` oscillate in sign across $0 \equiv 1$ at density $\le 1/2$ (`3/8` in Theorem 2). Neither a polynomial-degree rational solution to simultaneous moment vanishing with positive `[z^{-1}]` drift nor an impossibility proof bounding one-sided sign bias for $d_N = N^{O(1)}$ is established here.
2. **First unsupported step for polynomial-time circular (`E` / `PE`) concentration past $3/4$ (`Open`):**
   Theorem 1 reaches $3/4$ using $4$-fold distributional symmetry on $\mathbb{T}^2$, while Theorem 4(3) proves that decoupled real-plus-imaginary sums $P(\vec{\theta}) + \mathrm{i} Q(\vec{\phi})$ cannot cancel $i = 4$ ($8$-fold symmetry is forbidden by Kac–Bernstein). Pushing circular concentration strictly past $3/4$ in $\mathrm{poly}(N)$ bits would require coupled frequencies (such as extending `Control C2`'s degree-$6$ cancellation of $i = 4$) across a positive density of multiples of $4$ without $N$-fold scale inflation.
3. **Asymptotic zero density of a single fixed mixed polynomial $h \in \mathbb{Z}[z, z^{-1}]^{\tau}$ (`Open` in full generality):**
   Theorem 4(1) bounds the initial consecutive zero run by $M \le 2^{d+1} - 2$, and every tested fixed mixed example (`C1`, `C2`) has only finitely many zeros overall, but proving that $\limsup_{N \to \infty} N^{-1}\#\{0 \le i < N : [z^0]\,(h^i) = 0\} \le 1/2$ for *every* fixed $h \in \mathbb{Z}[z, z^{-1}]^{\tau}$ requires controlling multi-saddle phase cancellation of the algebraic generating function $[z^0]\,(1 - T h(z))^{-1}$ and is deliberately not claimed without proof (respecting `F-review.md` M3).
4. **Linear-cap non-trace existence & norm-$+1$-only quadratic fields (`Open`):**
   Theorem 4(2) and 4(4) obstruct two-scale unit-trace bases under $\ell(b_N) = O(N)$ and all unit-Laurent bases on `BC-02` ($\sqrt{3}$); they do **not** rule out non-trace bases $2 \le b_N \le 2^{cN}$ concentrating $> 1/2$ on $\sqrt{2}$, $\varphi$, or $\sqrt{3}$ by generic metric typicality (or cubic/higher-rank unit-group cancellations on `BC-05` $\sqrt[3]{2}$).
5. **Formalization and benchmark neutrality:**
   No statement in this blind note has been formalized in Lean 4 (though Theorem 1(1)'s binomial identity, Theorem 2(1)'s period-$8$ coefficients, and Theorem 4(2)'s pigeonhole bound are finite integer identities directly amenable to Lean formalization). All benchmark statuses across `BC-01`…`BC-50`, `BF`, `EOP`, and `OB` remain strictly unchanged, and all paused classical walls remain paused.
