# Phase 37 Stage 0 — Independent audit of GF-176, GF-179 and GF-180 (Sonnet 5.5)

**Auditor:** Claude Sonnet 5.5 (cross-provider reviewer; the builders were Gemini 4 Neon, GPT-6.2 Sol and earlier Sonnet sessions).
**Base commit:** `2a17ac2`. **Companion script:** [`scripts/phase37_s0_audit_sonnet.py`](../../../scripts/phase37_s0_audit_sonnet.py) (standard library only, AST-audited: zero float literals, zero `float()` calls, zero `/` operators, no `math`/`decimal` import).
**Environment:** every Python script below was run with Python 3.13.13 on **Windows 11** (not Hail). The two Lean files were compiled on **Hail** (`lake env lean`, scratch directory removed afterwards).

> **Epistemic status.** This is a cross-provider AI review. It is **not** independent human peer review (`AGENTS.md`, `docs/research-objectives.md`). Nothing here changes a registry status, a benchmark status or the README.

## 1. Verdicts

| Result | Verdict | Critical | Moderate | Minor |
|---|---|---|---|---|
| **GF-176** (signed Lambert asymmetry, $k\ge78$ / $k\ge76$, limit $1/3$) | **Stands as stated** (*Paper proof* + *Finite certificate*). Every numerical endpoint, threshold and bracket was independently re-derived and reproduced; the signed isolation lemma was re-proved and tested on real digits. | 0 | 0 | 5 |
| **GF-179** (all-length moving windows) | **Stands, conditional on its stated inherited inputs** (Li 2022 via GF-126; GF-101/150/152). The all-length assembly, shell bookkeeping and reverse-martingale constants were independently verified. The long-block chaining layer and the fair selection were *not* re-derived. The Haar obstruction is never proved as a lower bound on the selected field, but two summary lines overstate the matching. | 0 | 1 (scope language) | 3 |
| **GF-180** (cap-with-overflow closure) | **Conclusions 1–5 and all Lean/LP certificates stand.** The theorem *as written* carries an unnecessary and, for limit laws, false hypothesis (canonical-floor carry representation). I proved the generalized floor-free theorem (§5.3). | 0 | 1 (hypothesis gap) | 3 |

No Critical finding. Moderate findings: **M-179-1** (scope wording of the Haar obstruction) and **M-180-1** (canonical-floor hypothesis). Both come with concrete repairs below.

## 2. What was run

| Item | Command / method | Result |
|---|---|---|
| `scripts/phase36_eplus_asymmetry.py` | `python -B` (Windows) | exit 0, **34,972** checks (28,707 `[exact]`, 6,258 `[encl]`, 7 `[finite]`), identical to the note's ledger (`w1-eplus-simple-nonnormality-gemini.md:467-471`) |
| `scripts/phase36_constraint_closure.py` | `python -B` (Windows) | exit 0, **5,415** exact assertions, as claimed |
| `scripts/phase36_cap2_reciprocal_sol.py` | `python -B` (Windows) | exit 0; 4,082 shell checks, 288 grid checks, 933 reverse conditional-mean checks |
| `NormalityChecker/CarryClosure.lean` | `lake env lean` on Hail | compiles with no errors or warnings; `#print axioms` for `split_cap`, `split_cap_weighted`, `carry_window_overflow`, `carry_window_mono`, `immediate_carry_even_cap_le` shows only `propext`, `Classical.choice`, `Quot.sound` (no `sorry`) |
| `NormalityChecker/SignedLambertAsymmetry.lean` | same | compiles; `coefficient_valuation`, `Q3_integral`, `p3_minorant` use only the three standard axioms |
| `scripts/phase37_s0_audit_sonnet.py` | `python -B` (Windows), ≈2–3 minutes | exit 0, **1,815,610** checks (1,426,507 `[exact]`, 199,697 `[encl]`, 189,406 `[finite]`) |

The audit script re-derives, rather than imports, every enclosure and certificate formula (own Taylor/artanh enclosures, own Euler products with cutoff $30{,}000$, own Bonferroni/Selberg/Chernoff bookkeeping, own exact simplex).

## 3. GF-176 — signed Lambert asymmetry

Primary route audited: the self-contained Gemini route (`w1-eplus-simple-nonnormality-gemini.md`, abbreviated **N1**). The Sol route (`w1-squarefree-signed-sol.md:220-235`, abbreviated **N1′**) was read for consistency only; it rests on inherited Phase 34/35 inputs.

### 3.1 Signed isolation (N1:116-145) — reconstructed

Let $x=\sum_m c_+(m)2^{-km}$, $c_+(m)=(1-v_2(m))\tau(\operatorname{odd}(m))$ (sign pattern $+,0,-$ on odd, $2\bmod4$, $4\mid m$ with densities $\tfrac12,\tfrac14,\tfrac14$; Lean `coefficient_valuation`, `coefficient_pos_of_odd`, `coefficient_zero_of_mod_four`, `coefficient_neg_of_four_dvd`; my script re-verifies $m\le3000$ and the squarefree variant $m\le1500$).

For a good source $m$ ($m\in\mathcal A$, squarefree above $P$) one has $c_+(m)2^{-km}=U_+(m_{\le P})2^{-(q_0(m)-w)}$ with $w=\omega_{>z}(m)$. Multiply $x$ by $2^{j-1}$, $j=q_0(m)-h$:

1. every source with approximate column $q_0(m')\le j-1$ (good) or true column $q(m')\le j-1$ (bad) contributes an **integer** (for good sources $j-1-q_0(m')+w'\ge0$ because $w'\ge0$; the stray $2^{w'}$ is kept in the magnitude bound $E_{\rm far}$, never in the column);
2. by $X(m,h)=0$ the only good source with $q_0\in[j,q_0(m)+\Delta]$ is $m$; by condition (3) there is no bad source with $q\in[j,q_0(m)]$;
3. the rest is $2^{-h-1}\delta$ with $|\delta|\le E_{\rm far}(q_0(m))+E_{\rm bad}(q_0(m))<\tfrac12$.

Hence $\{2^{j-1}x\}=2^{-h-1}(U_+2^w+\delta)$ for $U_+>0$ and $1-2^{-h-1}(|U_+|2^w-\delta)$ for $U_+<0$. With $h\ge\lfloor\log_2|U_+|\rfloor+w+L$ one gets $|U_+|2^w\le2^{h+1-L}-1$ (checked: $2^w(2^{\lfloor\log_2U\rfloor+1}-1)\le2^{h+1-L}-1$), so the fractional part lies strictly inside $(2^{-h-2},2^{-L})$ resp. $(1-2^{-L},1-2^{-h-2})$. Because the intervals are open and strictly inside $[0,2^{-L})$ / $[1-2^{-L},1)$, the **canonical digit step is unambiguous** (no appeal to irrationality or to a choice of expansion). Injectivity of $(m,h)\mapsto q_0(m)-h$ on pairs satisfying only (1) follows exactly as in N1:145 (two isolated pairs with the same $j$ would place the lower-column source inside the other's window; equal $q_0$ contradicts $X(m_1,h)=0$ for every $h\ge1$).

**Real-data test (script §A7).** In the model $P=\infty$ (so $w=0$, every nonzero source good) I computed the exact binary digits of $E_+(2^k)$, $k\in\{6,9,14,24,40,64\}$, to $N=3000$ bits (integer enclosure with asserted tightness) and enumerated **every** pair $(m,h)$ satisfying the hypotheses of Proposition 1.2 for $\Delta\in\{0,2,5\}$, $L\in\{1,2,3\}$, $\tau_{\rm far}=0.49$: **139,440 forced-word verifications, zero failures**, and the injectivity claim held for every isolated pair (any $h$, $\Delta\in\{0,2,5\}$). The 6,000-bit one-counts of §6.2 ($2954,2396,1993,1850,1679,1589,1542$) were reproduced exactly (`[finite]`, never used in a proof).

### 3.2 Multivariate local Gaussian factorial moments (N1:186-281) — reconstructed

* **Covariance.** For $p$ larger than all differences $d_b-d_a$, $p\,\operatorname{Cov}(\mathbf Z_p)=I_j+\mathbf 1\mathbf 1^{T}$ exactly (enumerated for $J=2,\dots,6$, $p\in\{11,13,17\}$); $\det=j+1$ ($j\le6$ exactly; closed form by the matrix-determinant lemma). Hence $\int_{\mathbb R^j}g_1(k\mathbf x)\,d\mathbf x=k^{-j}$ **independently of $\det\Sigma_0$**, which is why each factorial moment is $\alpha_{\mathcal C}\alpha_+^j((h+\Delta+1)/k)^j$, i.e. Poisson with intensity $\alpha_+/k=\tfrac34/k$ per column.
* **Truncation (Lemma 2.1, N1:207-212).** Re-derived: $|d_i|>D_0\Rightarrow W:=\max\omega>10L_{\log}$ (using $k|d_i|\le W+V_{\max}+H+\Delta$), tuples number $\ll(W+1)^j\ll2^W$, $2^{\omega}\mathbf 1_{\omega>10L}\le2^{-10L}4^{\omega}\le2^{-10L}\tau_4$, $\sum_{m\le M}\tau_4\ll M(\log M)^3$, exponent $3-10\ln2\le-3.9314<-3.93$ (script, enclosed; the margin is thin but real). ✓
* **Cramér tail (Prop. 2.2(4))**: contour shift $\lambda_\ell=\operatorname{sign}(u_\ell)/(2j\sqrt{L_{\log}})$ gives $|\boldsymbol\lambda\cdot\mathbf Z_p|\le(2\sqrt{L})^{-1}$, $M_p(\boldsymbol\lambda)\le1+J/(4pL)$, product $\le e^{J/4+o(1)}\le e^{J/2}$. ✓ Fourier bounds $|\phi_p|^2\le1-p^{-1}\sum(1-\cos\theta_\ell)$ (pair $\mathbf 0$ with $\mathbf e_\ell$, $p_{\mathbf 0}>\tfrac12$). ✓
* **Chernoff sums.** $\sum_{P<p\le z}(p^{u/\log z}-1)/p\to\operatorname{Ein}(u)$ holds uniformly: $\sum_{p\in(z^{2^{-i-1}},z^{2^{-i}}]}1/p=O(1)$ and $(\log p/\log z)^n\le2^{-in}$ give a uniform bound, so dominated convergence in $n$ is legitimate (N1:149-153 only cites fixed-$n$ Mertens; I regard this as adequate but unstated, see F176-4).

### 3.3 Two-sided sieve comparisons (N1:253-265) — reconstructed

* *Upper (Selberg $\Lambda^2$).* $g(p)=s_p/p\le J/p<1$ needs $p>P\ge20J$ ✓; optimal $z_v=\mu(v)h(v)/H_Y$ gives main term $M/H_Y=M\prod(1-g)\cdot H_\infty/H_Y$ and $H_Y/H_\infty=\Pr(T\le Y)\ge1-T_{\rm ch}(y_J/\beta,J;u)$ with $\Pr(T>Y)\le Y^{-\alpha}\prod(1+g(p)(p^\alpha-1))$ ✓; upper factor $1/(1-t_J)$ ✓; total remainder $O(M^{J\gamma+2y_J+o(1)})=o(M)$ needs $J\gamma+2y_J<1$ ✓ (asserted for every $J\le12$ in the certificate).
* *Lower (band-Bonferroni).* With $E_t$ the number of forbidden (prime, class) hits in band $t$, $I_t=\mathbf 1_{E_t=0}$ and $U_t\ge I_t\ge B_t$ (even/odd truncation), $\prod I_t\ge\prod U_t-\sum_t(U_t-B_t)\prod_{s\ne t}U_s$ pointwise ✓. Taking model expectations (independent across primes) with $\mathbb E U_t\in[v_t,v_t(1+\delta_t)]$, $\delta_t\le e^{(1+\varepsilon_P)\mu}\mu^{m_t}/m_t!$, one gets the lower factor $\ge1-S\,e^{S}$, $S=\sum_t\delta_t$ — exactly the note's $\eta_{\rm bonf}=e^{S_{\rm bonf}}S_{\rm bonf}$. Modulus exponent $\log e\le E_{\rm band}\log z$, $E_{\rm band}=m_0/(1-r^{-1})+2r^{-1}/(1-r^{-1})^2$ ✓; remainder $M^{J\gamma+(E_{\rm band}+1)\beta+o(1)}$ with the "+1" from the $p^2$-exclusion test ✓. For the deg-11 parameters the binding case is $J=11$: $J\gamma+(E_{\rm band}+1)\beta=0.504+81/170\approx0.981<1$ ✓ (assert in script).
* The $p^2$-removal on $(P,z]$ costs $\le2e^{S}J/P$ relative (refining one class mod $p$ to mod $p^2$ multiplies the main term by $1/p$; Prop. 2.2(2) gives $\Pr(Y_{p,i}=1\mid\mathbf S=\mathbf u)=(1+o(1))/p$) ✓.

### 3.4 Theorem 1 and the iterated limit (N1:289-336)

* **Order of choices** (N1:303-311) is non-circular: $T,r,\eta_{\rm mom},\gamma,y_J,r_{\rm band},m_0,u_0,\beta,P,\mathbf e,\Delta$ are fixed before $k_0$; none depends on $N$, $M$ or $k$; $P,\mathbf e$ need not depend on $k$ either. ✓ (The sizes are consistent: $\beta$ is chosen after $m_0$ and $\gamma$; $\Delta$ after $\beta$; $k_0$ last.)
* **Truncations.** (i) Bonferroni degree: $\sum_{j\le2r-1}(-t)^j/j!\ge e^{-t}-t^{2r}/(2r)!$ (odd partial sum of the alternating series lies **below** $e^{-t}$ with remainder $t^{2r}/(2r)!$) ✓; (ii) Poisson horizon: $\tfrac23\int_0^{3T/4}e^{-t}\,dt=\tfrac23(1-e^{-3T/4})$ ✓; (iii) Gaussian box $A\to\infty$ after $M\to\infty$ ✓; (iv) shifts $|d_i|\le D_0$ ✓.
* **Boundary atoms.** The interior range $I_{\rm int}$ removes $O(\log M)$ sources; pairs $(m_0,h)$ with $q_0(m_0)-h<1$ are excluded; sources $m'>M$ with $q(m')\le N+O(k)$ are $O_k(\log M)$ many and are charged to $E_{\rm bad}$ (N1:176); equal-column collisions are competitors ($t=0\in[-h,\Delta]$). ✓
* **Limit interchange.** For each fixed $k\ge k_0(L,\varepsilon)$ the $\liminf_N$ and $\limsup_N$ are bracketed within $2\varepsilon$ of $\tfrac23$, $\tfrac13$, $0$ via $\sum_wf_w=1$ and the two lower bounds (N1:331-334; the three displayed consequences are algebraically correct: $\limsup f_{0^L}\le1-(\tfrac13-\varepsilon)$, $\limsup f_{1^L}\le1-(\tfrac23-\varepsilon)$, others $\le1-(\tfrac23-\varepsilon)-(\tfrac13-\varepsilon)=2\varepsilon$). The symbolic weak-limit statement follows because cylinder frequencies determine weak convergence. ✓
* **Consistency with N1′** (`w1-squarefree-signed-sol.md:231-235`): that route gets the same $1/3$ from the competing-marks first-point law ($P(\text{negative})=\tfrac{1/4}{1/2+1/4}$, $(1-e^{-3R/4})/3$) and the same tail window $(2^{-h-1},5\cdot2^{-h-1})\subset(-\tfrac12,\tfrac12)$ for $h\ge4$ ($5/32<\tfrac12$). Both routes agree on constants.

### 3.5 Theorem 2: independent recomputation of the numbers

All enclosures are mine (Taylor with Lagrange-sign remainder for $e^{\mp x}$, artanh series for $\log$, series with tail for $\operatorname{Ein}$, Euler products to $p\le30{,}000$ with exact closed-form geometric tails). I re-derived the certificate formula from Proposition 1.2/Lemmas 1.1–1.3/Proposition 2.3:

$$\liminf_N f_0\;\ge\;\sum_{j=0}^{11}c_j\bigl(1\mp\varepsilon_j\bigr)M_j(k)-\frac{\beta_{\rm odd}+\log(1/\beta)+\varepsilon_P}{2k}-\frac{H}{k}\frac{2^{-\Delta}C_{U,+}}{\tau_{\rm far}\beta}-\frac{H+1}{k}\Bigl(T_{\rm ch}+\varepsilon_P+\frac{H_0T_{\rm ch}+\varepsilon_P}{\tau_{\rm bad}}\Bigr).$$

(The note uses $(H+1)/k$ also for the $E_{\rm bad}$ term where the proof gives $H/k$: conservative, harmless.)

**Constants (independent, cutoff $30{,}000$ vs. the note's $10{,}000$):** $C_{U,\rm odd}\le1.402498$, $C_{U,+}\le1.220346$, $\beta_{\rm odd}\le0.201249$, $H_0\le3.463253$ — all strictly inside the published ceilings ($1.4026,1.2205,0.2013,3.5$) and the note's own values ($1.402570,1.220408,0.201285,3.463604$).

**Polynomials.** $q_{2r-1}$ ($r\le6$ ladder up to degree 11): falling-factorial coefficients re-derived by Newton differences, $q(0)=1$, $(-1)^jc_j\ge0$, $q(n)\le0$ for $1\le n\le400$ (and for **all** $n\ge1$ because the roots come in consecutive-integer pairs), and — a check not in the note — the Poisson inequality $\sum_jc_j\lambda^j\le e^{-\lambda}$ on a rational grid ($\lambda=i/25$) with rigorous lower bounds for $e^{-\lambda}$. The $k\to\infty$ main terms $\tfrac23\int_0^{t_{\max}}\sum c_j\lambda^j\,d\lambda$ are $0.518518,0.593320,0.637315,0.653177,0.660376$ for degrees $3,5,7,9,11$ (degree 3 equals $14/27$ exactly). The Lean value $3526006879/6936000000=0.508363\ldots$ is the integral to $t=1.91$; the note's "$0.508367$" (N1:357) is the maximum over $t$ (attained at $t\approx1.916$) — consistent, not a discrepancy.

**Degree-11 certificate, my recomputation.** Parameters $\Delta=19$, $t_{\max}=5.1$, $\gamma=11/240$, $1/\beta=170$, $u,r,m_0$ as published, $\varepsilon_P=10^{-7}$, $\tau_{\rm bad}=1/100$, $\tau_{\rm far}=489/1000$. All $\varepsilon_j\le5\times10^{-6}$; single-source Chernoff tail $T_{\rm ch}\le2.8\times10^{-7}$.

* $k=78$: $H=510$; main term (with $\varepsilon_j$) $\ge0.540991$; short-gap loss $0.034212$; far-tail loss $0.005291$; bad-source loss $0.000686$; **certified $\liminf f_0\ge0.500803$** (published $0.500802$).
* every integer $78\le k<1500$ certified exactly; for all $k\ge1500$ the closed-form monotone bound gives $\ge0.596106$ (published $0.596105$). The monotone-in-$K_{\rm tail}$ formulas are correct: right-endpoint Riemann comparison for even $j$ ($s_1-\delta=3(\Delta+1)/4k$, $s_H\ge t_{\max}-3/4k$) and left-endpoint-plus-top-term for odd $j$ ($\Sigma f(s_h)\delta\le\int_0^tf+t^j\delta$, $\delta=3/4k$).
* **Sharpness for these parameters:** the same certificate gives $0.498961$ at $k=77$ (not certified). So $k_0=78$ is the first integer certified by *this* parameter set, not a barrier (cf. N1:439-440).
* $E_+^*$ (coefficients $2^{\omega(r)},0,-2^{\omega(r)+1}$; $C_{U,+}=1,\beta_{\rm odd}=0,H_0=1$, $\Delta=18$): all $k\ge76$ certified, minimum $0.500845$ at $k=76$, tail $\ge0.593447$; value at $k=75$: $0.498990$.

**Endpoints requested** (mine vs. published; all published endpoints are implied by mine since mine are at least as sharp):

| $k$ | published $\liminf f_1\ge$ / $\limsup f_1\le$ | recomputed |
|---|---|---|
| 78 | $0.243439$ / $0.499198$ | $0.243440$ / $0.499197$ |
| 100 | $0.260153$ / $0.467461$ | $0.260154$ / $0.467460$ |
| 200 | $0.291122$ / $0.408532$ | $0.291122$ / $0.408532$ |
| 500 | $0.310569$ / $0.371441$ | $0.310570$ / $0.371441$ |
| 2000 | $0.320549$ / $0.352384$ | $0.320550$ / $0.352384$ |
| 76 ($E_+^*$) | — / $0.499155$ | $\liminf f_0\ge0.500845\Rightarrow\limsup f_1\le0.499155$ |

so $0.499198$ ($k=78$), $0.467461$ and $0.260153$ ($k=100$), and $0.499155$ ($k=76$) are all confirmed (`limsup f_1 = 1 - liminf f_0` as $f_0+f_1=1$).

**Lower rungs of the ladder (also recomputed independently).** Each rung's whole range was certified exactly for $k_0\le k<K_{\rm tail}$ plus the closed-form tail:

| Rung | $k_0$ | min on $[k_0,K_{\rm tail})$ (mine) | tail bound (mine) | value at $k_0-1$ |
|---|---|---|---|---|
| $E_+$, deg 3 | 713 | $0.500440$ | $0.505321$ ($k\ge1200$) | $0.500417$ |
| $E_+$, deg 5 | 127 | $0.500829$ | $0.543601$ ($k\ge400$) | $0.500175$ |
| $E_+$, deg 7 | 87 | $0.500033$ | $0.546397$ ($k\ge350$) | $0.498668$ |
| $E_+$, deg 9 | 80 | $0.500626$ | $0.506492$ ($k\ge350$) | $0.498939$ |
| $E_+^*$, deg 3 | 698 | $0.500442$ | $0.505339$ ($k\ge1200$) | $0.500418$ |

All match the note's table (differences $\le10^{-6}$ in my favour). For degrees 3 and 5 and $E_+^*$ degree 3, the same certificate also clears $1/2$ at $k_0-1$ (the stated $k_0$ is a parameter-set artefact, not a minimum); this is harmless but means those $k_0$ should not be read as thresholds.

**Sensitivity (informational, not an error).** The $k=78$ margin is $8\times10^{-4}$ and the moment combination amplifies relative errors: $\sum_j|c_j|M_j(78)\approx103$. With $\varepsilon_P=10^{-6}$ the certificate fails ($0.499844$); with $\varepsilon_P\to0$ it only improves to $0.500909$. The proof does allow $\varepsilon_P\to0$ (see F176-1), so the margin is genuine, but it is that thin. Splitting $\tau_{\rm bad}/\tau_{\rm far}$ differently changes the value only in the fourth decimal ($0.500878$ for $1/20,\,449/1000$; $0.500173$ for $1/200,\,247/500$).

### 3.6 Theorem 3 (N1:403-431)

Coefficient identities re-derived by hand (the Phase 36 script verifies them numerically): coprime-to-$M$ ($M$ odd), odd-index, $\tau_{2^s-1}$ (hockey-stick: $\binom{a+r-2}{r-2}-\binom{a+r-2}{r-1}=\binom{a+r-2}{r-2}(1-\tfrac a{r-1})$; $\lambda_+=1-2^{-(r-1)}$, $\lambda_-=2^{-r}$, ratio $1/(2^r-1)$), weighted squarefree radix $b$ ($b^{\omega},(b-2)b^{\omega},-b^{\omega+1}$), and the second-difference identity for $F_S$. The claimed limits are the competing-risks ratios $\lambda_-/(\lambda_++\lambda_-)$. The "transfer verbatim" step (N1:410) is plausible but is a sketch (F176-5).

### 3.7 GF-176 findings

| ID | Sev. | Location | Finding | Repair |
|---|---|---|---|---|
| F176-1 | Minor | N1:359 | The single symbol $\varepsilon_P=10^{-7}$ stands for four different slacks: Mertens band slack ($\sum_{p\in I_t}1/p\le\log r+\varepsilon_P$, needs $1/\log P\lesssim\varepsilon_P$, i.e. $\log P\gtrsim10^{7}$), $-\log(1-s_p/p)\le(1+\varepsilon_P)s_p/p$ ($P\gtrsim10^{8}J$), residue-density deficits ($\alpha$'s, via $e_p$) and $2e^{S}J/P$. Because the combination amplifies by $\approx103$, $\varepsilon_P\le2\times10^{-7}$ is *necessary* for the $k=78$ certificate. This is legitimate (all four slacks tend to $0$ with $P,\mathbf e$ at fixed other parameters; no other parameter depends on $P$), but the note never says so. | Add one sentence: "$P$ is an unspecified constant of size $\exp(\Omega(10^{7}))$; every term tagged $\varepsilon_P$ tends to $0$ as $P,\mathbf e\to\infty$ with all other parameters fixed; the certificate is an existence statement." |
| F176-2 | Minor | N1:423-431 | Notation clash: Theorem 1 uses $f_w(x;N)$ ($N$ = prefix length) but Theorem 3 writes $f_1(E_+^{(M)}(2^k);2)$ with "2" meaning the base. | Write $f_1^{(2)}$ or "binary" in Theorem 3. |
| F176-3 | Minor | N1:393-399 | Published bracket decimals are valid but $\le10^{-6}$ weaker than a recomputation with a larger Euler cutoff. No action needed. | — |
| F176-4 | Minor | N1:149-153, 169-175 | Uniformity in $n$ of $\sum_{P<p\le z}(p^{u/\log z}-1)/p=\operatorname{Ein}(u)+o(1)$ is asserted from fixed-$n$ Mertens; the needed uniform majorant (dyadic scales) is easy but unwritten. | Add the dyadic-scale bound $\sum_{p\in(z^{2^{-i-1}},z^{2^{-i}}]}1/p=O(1)$. |
| F176-5 | Minor | N1:410-412, 427 | Theorem 3 (b)-(e) rest on "transfer verbatim". Points that deserve one written line each: primes $p\mid M$ contribute valuation $0$ (so $P\ge\max p\mid M$); for $\alpha=s\ge2$ the congruence $kd_i-t_i-c_i\equiv0\pmod s$ makes the allowed-$t$ pattern depend on $a_i$ (handled only asymptotically in $k$, as the note says). | Add the short proof; claims are correct as far as I checked. |

**Dependencies not independently machine-checked:** Selberg $\Lambda^2$ weights $|\lambda_v|\le1$ and the tilted-characteristic-function bounds in Prop. 2.2(3)(4) were checked for internal consistency, not re-derived line by line; the CRT exponent bookkeeping (number of hit patterns $\ll M^{J\gamma}(\log M)^J$, monomials $\ll M^{E_{\rm band}\beta+o(1)}$) was re-derived at the level of exponents only.

## 4. GF-179 — all-length moving windows

Source: `w1-cap2-reciprocal-sol.md` §J (**N2**, lines 93-173).

### 4.1 Reconstruction of the assembly

1. **Window to blocks (N2:157).** With $k=\lceil\log_2M\rceil$ one has $2^k<2M$ ($M>1$), the window meets at most two aligned blocks of length $2^k$, each portion is a difference of two block prefixes: at most four prefix terms. Verified exhaustively for all $2\le T<70$, all $u$, all $M$, plus adversarial samples (powers of two $\pm1$, extremes $u=0$, $u=T-M$) up to $T\sim2^{40}$: **129,744 windows in total**.
2. **Shells (N2:106).** For positive start $w$ divisible by $2^k$: shell $j=\text{bitlength}(w)$ has $k<j$, $w+2^k\le2^j$ and $j\le\lceil\log_2T\rceil$ (start $<T$). ✓ (same exhaustive run). Roots (start $0$) sit at their own scale with $P_{k,k}=s_k$.
3. **$P_{j,k}$ bound (N2:157).** $s_j=1+\lceil\log_2(j+1)\rceil=1+\text{bitlength}(j)$ and $P_{j,k}=s_j+j-k\le8\bigl(1+\log(T/M)+\log\log(4T)\bigr)$ for all $T\ge2$: verified on all windows above with a rigorous lower bound of the right side (`ln x >= ln2*floor(log2 x)`). ✓
4. **Regime split (N2:133, 137).** $k\le P_{j,k}\Rightarrow j\le P+k\le2P$; $k>P\Rightarrow2k>j+s_j>j$ (so $k>j/2$). ✓ The union-bound factor $\bigl(2^{(7d+2)j}\bigr)^{1/(2q)}\le2^{4E(7d+2)}$ follows from $j\le2P$, $q\ge P/(4E)$: $(7d+2)j/(2q)\le(7d+2)\cdot2P\cdot4E/(2P)$. ✓
5. **Reverse-martingale constants (N2:127-131).** Differences $d_i$ of $\mathbb E(S\mid\mathcal F_i)$: in-block $|d_i|\le(1+C_0/b)+C_0(1+1/b)/(b-1)\le1+2C_0\le3C_0$ ($C_0\ge1$); post-block $|d_i|\le C_0\tfrac{b+1}{b-1}b^{-(i-\text{end})}\le3C_0b^{-(i-\text{end})}$; $\sum c_i^2\le9C_0^2L_B+3C_0^2\le12C_0^2L_B$ for $b=2$, and the same bound for $b\le16$ (exact check). Azuma–Hoeffding gives $\|S\|_{2p}\le(2\,p!)^{1/(2p)}\sqrt{2\cdot12C_0^2L_B}$, and $2\,p!\,24^p\le(64p)^p$ (exact for $p\le400$, analytic beyond) gives the stated $8C_0\sqrt{pL_B}$. The coupling bound $\|\mathbb E(Y_n\mid\mathcal F_i)\|_\infty\le C_0b^{-(i-n)}$ (same leading digit vector, independent Haar suffix; displacement $\le\|Q_i\|_1b^{-m}$; two endpoints give $4\|Q_i\|_1b^{-m}$ per product factor, $8\sum\|Q_i\|_1$ for an ordered difference) is correct.
6. **Projection and dependent tuples (N2:153-159).** Uniform marginals on $\widehat{L_0(y)}^{\perp}$ hold iff no nonzero multiple of $e_i$ lies in $L_0(y)$, i.e. iff $y_i$ is transcendental ✓; strips cost $\le d\cdot4/H$ per block prefix, i.e. $O_d(1)$ in total ✓. The example pair $(y,cy+a)$ lives on the moving coset $x_2-cx_1=b^na \pmod1$ ✓.
7. **Corollaries (N2:99-102, 167).** If $M\ge(\log4T)^{1+\eta}$: $1+\log(T/M)+\log\log4T\le1+L+\log L\le3L$ with $L=\log4T\ge\log 8$, so the normalized error is $\le\sqrt3\,C(\log4T)^{-\eta/2}$ and $\log4T\ge(3C^2/\delta^2)^{1/\eta}$ suffices. $M/\log T\to\infty$ implies $(\log(T/M)+\log\log4T+1)/M\to0$. ✓

### 4.2 The Haar obstruction (N2:169-173) — check requested

* The only lower bounds proved are **for the Haar reference model**: windows $M=\lfloor c\log_bT\rfloor$ ($0<c<1$) all-zero with probability $b^{-M}\ge T^{-c}$ among $\lfloor T/M\rfloor$ disjoint windows, $\le\exp(-\lfloor T/M\rfloor T^{-c})$ summable on dyadic $T$; moderate-deviation binomial lower tails $c_b\sqrt{M\log B}$ with $B=\lfloor T/M\rfloor$, $\log B=o(M)$ (polynomial and $(\log T)^A$ windows); the LIL $\sqrt{T\log\log T}$ at $M=T$ (External input). I re-derived the bookkeeping ($b^{-M}\ge T^{-c}$ checked exactly). N2:173 ends "Matching lower bounds on the selected cap-two field remain **Open**." ✓ **N2 never misstates it.**
* The Haar lower-bound order in the proved regimes is $\sqrt{M\log(T/M)}$ (and $\sqrt{T\log\log T}$ at $M=T$), **not** $\sqrt{M\log T}$.

### 4.3 GF-179 findings

| ID | Sev. | Location | Finding | Repair |
|---|---|---|---|---|
| **M-179-1** | **Moderate** (scope language) | `notes/phase36/README.md:69`, `:77`; also `:10` | Line 77 says GF-179 "matching the Haar $\sqrt{M\log T}$ barrier" and line 69 "(GF-179, matching the Haar barrier)" with **no** qualifier that the lower bound on the selected field is open. Line 10 correctly adds the qualifier but calls the Haar obstruction "$\sqrt{M\log T}$ ... up to logarithmic factors". The Haar order is $\sqrt{M\log(T/M)}$ (plus $\sqrt{M\log\log T}$), which equals $\sqrt{M\log T}$ only for $M\le T^{1-\delta}$; "up to logarithmic factors" understates the (proved-in-Haar) sharpness of the theorem's *form*. AGENTS.md requires the scope of each result to be identified. | Replace by: "an upper bound of the same order $\sqrt{M(1+\log(T/M)+\log\log 4T)}$ as the Haar reference-model discrepancy (a lower bound proved only in the Haar model; a lower bound for the selected field remains open)". |
| F179-2 | Minor | `README.md:43`; `docs/results.md:1627`; `docs/registry/GF.toml:2695` | "matching the general Haar $\log T$ obstruction" refers to the *window-length threshold* ($M\asymp\log T$), is immediately qualified by "a matching lower bound ... remains open", and is correct. The wording could still be read as a lower bound on the selected field. | Say "same window-length threshold $M\asymp\log T$ as the Haar reference model". |
| F179-3 | Minor | N2:133-149, 163-167 | The long-block chaining layer (GF-152 §3 brackets, digit-layer variance $L_B\min(2\rho_*,2C_0b^{1-m})$, $20(\sqrt{pV}+p)$ moment bound, "computable polynomial of degree six", "computable onset") and the fair-selection step (GF-101/150) are summarized, not proved, in this note. I checked their *internal arithmetic* (regime split, $q_{j,k}$, factors $2^{4E(d+2)},2^{2E}$) but **did not re-derive** them. | Cite the exact GF-152 statements used and give the chaining sum once explicitly. |
| F179-4 | Minor | N2:177 | "On Hail it checks ..." — the script is platform independent; I reproduced identical output on Windows. | None. |

**External dependencies (not audited here):** Li (2022) direction-uniform oscillatory estimate (GF-126), GF-101 fair selection, GF-102/150/152 chart and calibration machinery. The final constant $C_{y,b}$ is existence-only ("astronomically large", N2:167), correctly labelled **Conditional** for numerics.

## 5. GF-180 — cap-with-overflow closure and the GF-186 seam

Sources: `constraint-closure.md` (**N3**), `CarryClosure.lean`, `scripts/phase36_constraint_closure.py`, seam in `w1-squarefree-signed-sol.md:50-72` (**N4**, "GF-186").

### 5.1 Audit of Theorem A4.1 as written

* **Notation.** In the slack $e(\bar c_j,\bar R_j,\bar c_{j-1},d_j)=d_j+b\bar c_{j-1}-\bar R_j-\bar c_j$ the indices are time indices, while $S_1,\dots,S_4$ and item 1 use "in/out" in the *addition direction*: $c_{\rm in}=c_j$ (added to $R_j$) and $c_{\rm out}=c_{j-1}$. With that reading everything is consistent, and it matches Lean (`R + cIn = d + b*cOut`, so `cIn` $=c_j$). Under this reading:
  * the pointwise identity $(R_j-M_R)_++(c_j-M_c)_+-b(c_{j-1}-M_c)_+=e$ holds (exhaustive check, $b\le5$, 108,640 states) and equals Lean `split_cap`;
  * $S_1,S_2,S_3,S_4$ and the forced class partition all transitions ($2^3$ cases of "at cap or not"); $S_2$ is "new carry overflows, old carry below cap" so $(c_j-M_c)_+=e$ there ✓; identity 3 (third display) is exact because $(c_{j-1}-M_c)_+\ne0$ only on $S_4$ and has mean $\Delta_c$ by stationarity;
  * admissibility (item 1) and stationarity (item 2) ✓; item 4 uses $\mathbb E c<\infty$ only to split $\mathbb E c=\mathbb E\bar c+\Delta_c$.
* **Lean.** `split_cap_weighted`, `carry_window_overflow` (finite-window bound **with the right-boundary term retained**) and `carry_window_mono` are the *only* analytic ingredients used; both are floor-free (hypothesis `h : ∀ i, R (i+1) + c (i+1) = d (i+1) + b * c i`).

### 5.2 The hypothesis gap (M-180-1)

Theorem A4.1 (N3:20) assumes $c_j=\lfloor\sum_{i\ge1}b^{-i}R_{j+i}\rfloor$, and its proof of item 5 (N3:52) takes expectations of the **infinite-sum** pointwise bound $(c_j-M_c)_+\le\sum_{i\ge1}b^{-i}(R_{j+i}-(b-1)M_c)_+$ (stated for actual streams in the preamble, N3:17). The registry (`docs/registry/GF.toml:2709`) already says the transfer to symbolic limits must **not** assume canonical-floor representations at critical seams — so note and registry disagree.

*Is the hypothesis valid for limit laws?* No. Let $T_j=\sum_{i\ge1}b^{-i}R_{j+i}$, $V_j=\sum_{i\ge1}b^{-i}d_{j+i}\in[0,1]$. For any stationary law obeying the recurrence (proved in §5.3(b)) $c_j+V_j=T_j$ a.s. Hence

* $c_j=\lfloor T_j\rfloor$ on $\{V_j<1\}$, but on $\{V_j=1\}=\{d_{j+i}=b-1\ \forall i\ge1\}$ one has $T_j=c_j+1$ and $c_j=\lceil T_j\rceil-1\ne\lfloor T_j\rfloor$. At the GF-186 seam $A\equiv1$, $b=2$: the **all-one component** ($R\equiv1,d\equiv1,c\equiv0$) is a legitimate stationary limit law (limit of empirical windows whose real tail sits just below an integer) that violates the hypothesis ($\lfloor\sum2^{-i}\rfloor=1\ne0$). The all-zero component ($R\equiv1,d\equiv0,c\equiv1$) satisfies it.
* The *windowed* floors $c^{[W]}_j=\lfloor\sum_{i\le W}b^{-i}R_{j+i}\rfloor$ used in N4:52-70 converge to $c_j$ on $\{V_j>0\}$ and to $c_j-1$ on $\{V_j=0\}$ (when infinitely many future raw columns are positive): they fail exactly on the **all-zero** component $A\equiv1,d\equiv0$. Both failure modes (all-one for the infinite-sum floor; all-zero for the windowed floor) are the two constant components of the seam; I verified $c+V=T$ on both (script §C3).

Consequently, as stated, item 6 ("rules out **every** countable-state stationary limit ... with zero carry-cap assumption") is applied to a class that includes laws outside the stated hypothesis. The *conclusions* still hold, because none of items 1–5 needs the floor representation. This is a scope/hypothesis defect in the statement, not a defect in the certificates (the LP in the script never uses it; the polytope contains both seam components as admissible transitions $(c_j,R,c_{j-1},d)=(1,1,1,0)$ and $(0,1,0,1)$).

### 5.3 Generalized theorem and proof

**Theorem A4.1′ (floor-free expectation-level closure).** Let $b\ge2$ and let $\mu$ be a shift-invariant probability law on sequences $(R_j,c_j,d_j,\mathsf m_j)_{j\in\mathbb Z}$ with $R_j,c_j\in\mathbb Z_{\ge0}$, $d_j\in\{0,\dots,b-1\}$, $\mathsf m_j$ in a finite set, such that
$$R_j+c_j=d_j+b\,c_{j-1}\quad\text{a.s. for all }j,\qquad \rho:=\mathbb E_\mu R_0<\infty .$$
(No floor representation, no hypothesis on $\mathbb E c$.) Then:

* **(a)** $d_j=(R_j+c_j)\bmod b$ and $c_{j-1}=\lfloor(R_j+c_j)/b\rfloor$ a.s.
* **(b)** $T_j<\infty$ and $c_j+V_j=T_j$ a.s.; hence $c_j\le T_j$, $\ \mathbb E c_0\le\rho/(b-1)<\infty$ and $\ \mathbb E d_0+(b-1)\mathbb E c_0=\rho$.
* **(c)** $c_j=\lfloor T_j\rfloor$ on $\{V_j<1\}$ and $c_j=\lceil T_j\rceil-1$ on $\{V_j=1\}$; $\mu(V_j=1)=\mu(d\equiv b-1\text{ on }\mathbb Z)$ for every $j$.
* **(d)** For caps $M_c\ge1$, $M_R=(b-1)M_c$, items 1–4 of Theorem A4.1 hold verbatim, and item 5, $\Delta_c\le\Delta_R/(b-1)$, holds.

*Proof.* (a) $d_j\in[0,b-1]$ and $d_j\equiv R_j+c_j\pmod b$.

(b) Iterating $c_j=b^{-1}(R_{j+1}-d_{j+1}+c_{j+1})$ gives, for every $W\ge1$ (exact, no limit taken),
$$c_j=\sum_{i=1}^{W}b^{-i}(R_{j+i}-d_{j+i})+b^{-W}c_{j+W}.\tag{$*$}$$
Since $\mathbb E T_j=\rho/(b-1)<\infty$, $T_j<\infty$ a.s. and $\sum_{i\le W}b^{-i}(R_{j+i}-d_{j+i})\to T_j-V_j$ a.s. By stationarity $c_{j+W}$ has the law of $c_0$, a.s. finite ($\mathbb Z_{\ge0}$-valued), so $P(b^{-W}c_{j+W}>\epsilon)=P(c_0>\epsilon b^{W})\to0$. Thus $b^{-W}c_{j+W}\to0$ in probability, and $(*)$ gives $c_j=T_j-V_j$ a.s. Because $V_j\ge0$, $c_j\le T_j$ and $\mathbb Ec_0\le\sum_{i\ge1}b^{-i}\rho=\rho/(b-1)$. Taking expectations in the recurrence (all terms integrable) gives $\rho+\mathbb Ec=\mathbb Ed+b\,\mathbb Ec$.

(c) $c_j$ is an integer and $T_j-c_j=V_j\in[0,1]$. If $V_j<1$ then $\lfloor T_j\rfloor=c_j$. $V_j=1$ iff every future $d$ equals $b-1$, and then $T_j=c_j+1$. The events $E_n=\{d_i=b-1\ \forall i\ge n\}$ are increasing in $n$ with constant probability (stationarity), hence equal almost surely to the two-sided event.

(d) Items 1–2: pointwise forced transitions follow from (a); stationarity of $(\bar c_j)$ from shift invariance. Items 3–4 are consequences of the **pointwise** identity
$$(R_j-M_R)_++(c_j-M_c)_+-b(c_{j-1}-M_c)_+=e,$$
(Lean `split_cap`) after expectation and the partition into $S_1,\dots,S_4$ (§5.1); finiteness of $\Delta_R,\Delta_c$ is (b). For item 5 use the **one-step** inequality (the induction step inside Lean `carry_window_overflow`): since $b c_{j-1}=R_j+c_j-d_j\le R_j+c_j$ and $bM_c=(b-1)M_c+M_c$,
$$b\,(c_{j-1}-M_c)_+\le(R_j-(b-1)M_c)_++(c_j-M_c)_+ .$$
Taking expectations under shift invariance: $b\Delta_c\le\Delta_R+\Delta_c$, and since $\Delta_c\le\mathbb Ec<\infty$ by (b), $\Delta_c\le\Delta_R/(b-1)$. $\square$

*Remarks.* (i) The three ingredients named in the registry — stationary carry conservation, finite first moments, geometric overflow domination — are exactly what the proof uses, and $\mathbb Ec<\infty$ need not be assumed. (ii) Item 6 (Farkas separation) is then valid for every weak limit of empirical measures **provided** the extra inequalities are valid for it and $\mathbb E_\mu R=\rho$; the latter (uniform integrability of raw arrivals along windows) is the inherited Phase 35/GF-165 input and was not re-verified. (iii) Exhaustive checks backing the proof (script §C1, §C2): the pointwise identity, $S_1/S_2$ classification and forced transitions on 108,640 states ($b\le5$, caps $\le5$); the finite-window inequality with boundary term on 250,008 histories ($b\in\{2,3\}$, $M\le3$, $w\le3$).

### 5.4 Interaction with the critical seam $A\equiv1,d\equiv0$

* The seam structure of N4:59-68 is correct and now follows from (b): on $\{A\equiv1\}$, $T=1=c+V$, so either $(c,V)=(1,0)$ (all-zero) or $(0,1)$ (all-one).
* The mixture $\tfrac12\,\delta_{\text{all-zero}}+\tfrac12\,\delta_{\text{all-one}}$ is a stationary law satisfying the recurrence, mean conservation ($\rho=1=\mathbb Ed+\mathbb Ec=\tfrac12+\tfrac12$), items 1–5 at every cap, and has **digit mean exactly $\tfrac12$** while every digit stream is constant. It lies in the bare polytope (verified for $M_c=4$, $\rho=1$: $f_1$ ranges over $[0,1]$ and the seam mixture sits at $f_1=\tfrac12$). It is excluded only by arithmetic hypotheses such as $\mathbb P(R\in\{1,3,4\},\bar c\ge1)\le\tfrac15$ (the mixture has probability $\tfrac12$). So **no expectation-level closure argument can exclude the seam**; the implication "$E^*(2)$ simply normal $\Leftrightarrow\mathbb Ec=\tfrac12$" (N4:72) concerns the digit *mean* only.
* N4:61 ("the invariant conditional mean of $A$ in every joint limit equals $1$", Phase 35) is what upgrades "mean $1$" to "$A\equiv1$ on the all-zero component". It cannot be derived from stationarity plus $\mathbb ER=1$: $\tfrac12[R\equiv0]+\tfrac12[R\equiv2]$ ($d\equiv0$, $c\equiv0$ resp. $2$) is stationary with $\mathbb ER=1$. It is therefore a genuine inherited input and should stay labelled as such.

### 5.5 Independent LP reconstruction

I rebuilt the binary cap polytope from the *statement* of Theorem A4.1 (own transitions, own $S_i$, own equalities, own exact two-phase simplex with Bland's rule) and obtained:

| Case | Mine | Note/script |
|---|---|---|
| $E(4)$, $M=3$: 35 transitions, unconstrained $\max f_1$ | $334779/500000$ | same |
| plus $\mathbb P(R\ge2)\ge17/100$: $\max f_1$ | $249779/500000<\tfrac12$ | same |
| plus $\mathbb E\lfloor R/2\rfloor\ge0.11$, $\mathbb P(R\text{ odd},c\ge1)\ge0.06$: $\max f_1$ | $249779/500000$ | infeasible for $f_1\ge\tfrac12$ |
| $E^*(2)$, $M=4$, capped upper-bound hypotheses: $\min f_1$ | $3/10$ | $3/10$ |

Both $E(4)$ numbers are one-line consequences of $f_1=\rho-\mathbb Ec$ and $c_{j-1}=\lfloor(R_j+c_j)/2\rfloor\ge\lfloor R_j/2\rfloor+\mathbf 1_{R_j\text{ odd},c_j\ge1}$ (checked); I did not re-derive the $E_+(8)$ transducer LP ($13407/250000$, $0.496372$) — those rely on the script's own `verify_lp_optimal` certificates and the Phase 24 constants.

### 5.6 GF-180 findings

| ID | Sev. | Location | Finding | Repair |
|---|---|---|---|---|
| **M-180-1** | **Moderate** | N3:17, 20, 52 vs `docs/registry/GF.toml:2709` | Theorem A4.1 assumes the canonical-floor representation; it fails on the all-$(b-1)$ component (and the windowed-floor version fails on the all-zero seam component). Items 1–5 do not need it; item 6 is applied to limit laws outside the stated hypotheses; note and registry disagree. | Replace the hypothesis list by those of Theorem A4.1′ (§5.3), cite Lean `carry_window_overflow`'s one-step inequality for item 5, and add the identity $c_j+V_j=T_j$ with the two failure sets. |
| F180-2 | Minor | N3:19-52 | Time-index notation in $e(\cdot)$ versus addition-direction ("in/out") notation in $S_i$ is never reconciled (Lean's `cIn` is $c_j$). | Add: "$c_{\rm in}:=c_j$, $c_{\rm out}:=c_{j-1}$". |
| F180-3 | Minor | N3:67 | For *true* observables $\mathbb E\lfloor R/2\rfloor\le\tfrac14$, $\mathbb P(R\text{ odd},c\ge1)\le\tfrac15$ the note says the elementary recurrence gives $f_1\ge\tfrac1{10}$. The sharper elementary bound $\lfloor(R+c)/2\rfloor\le\lfloor R/2\rfloor+c/2+\tfrac12\mathbf 1_{R\text{ odd},c\ge1}$ (checked for $R,c<40$) gives $\mathbb Ec\le\tfrac7{10}$, i.e. $f_1\ge\tfrac3{10}$. The "direction-correct capped LP gives $\min f_1=0$" shows the cap relaxation at $M=4$ is strictly weaker than this one-line bound. Not an error. | State $\tfrac3{10}$, or note that the LP is not tight here. |
| F180-4 | Minor | N3:70 | The §4 replay builds carries with boundary $c_N=0$ on finite truncations; it audits algebra only (correctly stated), so it provides no evidence about limit laws. | None. |

Registry `status = "lean"` for GF-180 is consistent with its *statement* (all content is in Lean); the expectation-level items live in the note as **Paper proof**, as the note's own header says.

## 6. Consolidated finding list

| ID | Sev. | Result | One-line summary |
|---|---|---|---|
| M-179-1 | Moderate | GF-179 | `notes/phase36/README.md:69,77` say "matching the Haar barrier" without the open-lower-bound qualifier; `:10,77` give the Haar order as $\sqrt{M\log T}$ instead of $\sqrt{M\log(T/M)}$. |
| M-180-1 | Moderate | GF-180 | Canonical-floor hypothesis in Theorem A4.1 is unnecessary and false for limit laws; floor-free theorem proved in §5.3. |
| F176-1 | Minor | GF-176 | $\varepsilon_P$ conflates four slacks; $P=\exp(\Omega(10^7))$ is required and legitimate. |
| F176-2 | Minor | GF-176 | Notation clash $f_1(\cdot;N)$ vs $f_1(\cdot;2)$. |
| F176-3 | Minor | GF-176 | Published bracket decimals are valid, $\le10^{-6}$ looser than a recomputation. |
| F176-4 | Minor | GF-176 | Uniform Mertens majorant for Ein unstated. |
| F176-5 | Minor | GF-176 | Theorem 3 "transfer verbatim" needs written lines for $p\mid M$ and $\alpha\ge2$. |
| F179-2 | Minor | GF-179 | "matching the Haar $\log T$ obstruction" in README/results/registry is ambiguous (qualified, correct). |
| F179-3 | Minor | GF-179 | Long-block chaining and fair selection are summarized, not proved. |
| F179-4 | Minor | GF-179 | Reproduction line says "on Hail"; platform-independent. |
| F180-2 | Minor | GF-180 | in/out vs time-index notation. |
| F180-3 | Minor | GF-180 | $f_1\ge\tfrac1{10}$ is weaker than the elementary $\tfrac3{10}$. |
| F180-4 | Minor | GF-180 | §4 replay audits algebra only. |

## 7. Not independently verified

* The $E_+(8)$ coupled subtraction/NAF transducer LP (script §2) and the constants $C\in[1339103,1339116]/10^6$, $\mathbb E[\text{naf}]\le908184/3000000$ (Phase 24).
* Phase 35/GF-165 uniform integrability and the "invariant conditional mean equals 1" statement; Li (2022); GF-101/102/126/150/152.
* The Selberg weight bound and the tilted-Fourier bounds line by line; the long-block chaining of GF-179.
* Theorem 3(b)–(e) beyond coefficient identities and the competing-risks ratios.

## 8. Reproduction

```
python -B scripts/phase36_eplus_asymmetry.py        # 34,972 checks
python -B scripts/phase36_constraint_closure.py     # 5,415 assertions
python -B scripts/phase36_cap2_reciprocal_sol.py
python -B scripts/phase37_s0_audit_sonnet.py        # this audit
# Lean (Hail): lake env lean NormalityChecker/CarryClosure.lean ; lake env lean NormalityChecker/SignedLambertAsymmetry.lean
```

Cross-provider AI review is not independent human peer review.
