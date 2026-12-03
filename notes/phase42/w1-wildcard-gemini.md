# Exact Extremal Discrepancies of Automatic and Morphic Constants and the Fermat-Order Rational-Scaling Dichotomy

**Phase 42, Campaign VII — Mandatory Protected Wildcard Track `W1-W-Wildcard-Gemini` (Independent Gemini Exploratory Discovery)**

**Companion exact zero-float verifier:** [`scripts/phase42_wildcard_gemini.py`](../../scripts/phase42_wildcard_gemini.py) (1,864 reported exact `int`/`Fraction` checks; embedded zero-float AST audit `PASS`).

> **Epistemic caveat.** **Cross-provider AI review is not independent human peer review.** Every theorem below carries an explicit evidence classification (`Paper proof`, `Finite certificate`, `External input`, `Conditional`, `Open`). Finite certificates verify only the stated finite inequalities and finite-automaton tables; all asymptotic and universal statements rest on the written proofs in §§1–6. All literature and priority assessments are provisional pending independent human peer review and comprehensive bibliographic search.

---

## §6 Research Header

1. **Exact target theorem.** Establish a general **Finite-Depth Extremal-Endpoint Principle** (Theorem 1) reducing the exact limiting extreme discrepancy $D_\infty(x; b) = \lim_{N \to \infty} D_N(x; b)$ of any uniquely ergodic subshift constant satisfying an explicit cylinder mass floor (in particular any linearly recurrent subshift constant) to a finite cylinder-endpoint optimization, and use it to derive:
   - the exact closed-form base-$b$ discrepancy and three-regime phase transition for the Prouhet–Thue–Morse constant $\tau_b$, Mahler's binary-partition reciprocal $Y_b = 1/X_b$ (`EA-25` / `GF-32`), and all two-digit Thue–Morse constants (Theorem 2);
   - the complete **Fermat-order rational-scaling dichotomy** for $Y_b / d$ and $\tau_b / d$ across all positive coprime denominators $d$ — including atomless limit existence for every coprime $d$, the exact mixed-denominator factorization $D_\infty(Y_b / (d_{\mathrm{F}} d_{\mathrm{nf}}); b) = D_\infty(Y_b / d_{\mathrm{F}}; b) / d_{\mathrm{nf}}$, and the extremal range $\inf_{\gcd(d,b)=1} D_\infty(Y_b/d; b) = 0$ and $\sup_{\gcd(d,b)=1} D_\infty(Y_b/d; b) = 1$ at finite-state strong dimension $0$ and outside $K_b$ (Theorem 3);
   - the exact finite normality orders and exact base-$b$ discrepancies of the Rudin–Shapiro constant $\rho_b$ and the regular paperfolding constant $P_b$ for all $b \ge 2$ (Theorem 4);
   - the exact rational base-$b$ discrepancy $D_\infty(\Phi_b; b) = 1 - 1/b$ for the Fibonacci word constant $\Phi_b$ for all $b \ge 2$ (Theorem 5).
2. **Established inputs.** `GF-29` (universal discrepancy upper bound $D^+(x; b) \le 2/b^L$ for $L$-normal numbers), `GF-32` / `EA-25` (Mahler reciprocal identity $Y_b = 1/X_b = \prod_{j \ge 0}(1 - b^{-2^j}) = \sum_{m \ge 0} (-1)^{s_2(m)} b^{-m}$, simple normality of $Y_2, Y_3$, nonnormality and discrepancy brackets for $Y_b$), `GF-30` / Phase 41 Track Q (rational-scaling digit laws on quadratic theta series, motivating the contrasting dense automatic scaling problem), and `notes/phase19/geometry.md` (subgroup characterization of the asymptotic discrepancy kernel $K_b$). Classical external inputs used only for transcendence commentary, finite-state strong dimension, and exact sharpness of the paperfolding floor at $L \ge 7$: Mahler (1929) (transcendence of the signed series $Y_b$, yielding $\tau_b$ via the affine relation (2.1)), Dekking (1977) (separate direct transcendence proof for $\tau_b$), Ferenczi–Mauduit (1997) (transcendence of Sturmian numbers, as credited in Adamczewski–Bugeaud 2007), Adamczewski–Bugeaud (2007, Theorems 1.1 & 1.3) (general subword-complexity obstruction and transcendence of irrational $k$-automatic real numbers, combined with the Büchi–Bruyère logical characterization in Bruyère–Hansel–Michaux–Villemaire 1994 / Allouche–Shallit 2003, §14.4 for $D_\infty(P_b; b)$), Bourke–Hitchcock–Vinodchandran (2005, Theorem 5.10) (upper aligned block-entropy characterization of finite-state strong dimension $\operatorname{Dim}_{FS}$), and Allouche (1992, Theorem 1) (exact factor complexity $4L$ for regular paperfolding at $L \ge 7$, used only for sharpness of the cylinder floor, not for the lower bound needed by Theorem 1.2). All five main discrepancy and scaling theorems are self-contained without external inputs.
3. **Decisive obstruction.** For dense automatic and morphic constants (linear subword complexity $p(n) = O(n)$, zero topological entropy), the limiting orbit measure $\nu = \pi_* \mu$ is a continuous singular (Cantor-type) measure supported on a totally disconnected fractal set, not a finite atomic measure as in lacunary Euler/theta series. Computing $D_\infty(x; b) = \max_{t \in [0, 1]}(F(t) - t) - \min_{t \in [0, 1]}(F(t) - t)$ therefore appears to require optimizing a continuous excess function $g(t) = F(t) - t$ (which has derivative $-1$ on every open support gap and Cantor-type growth on the support) over a continuum of points; simultaneously, dividing a dense automatic constant $Y_b$ or $\tau_b$ by an integer $d$ introduces unbounded long-range carry propagation modulo $d$ across every scale. (The endpoint reduction of Theorem 1.2 itself requires only the cylinder mass floor $(\star)$ together with unique ergodicity, injectivity of $\pi$, and atomlessness of $\nu$, not singularity or a particular subword complexity.)
4. **Proposed approach.**
   - *Extremal-endpoint collapse (Theorem 1):* Whenever every legal word $u$ of length $L > L_0$ has cylinder measure $\mu([u]) \ge b^{-(L-1)}$, the excess function $g(t) = F(t) - t$ satisfies the **endpoint bounds** $g(a_w) \le g(t) \le g(b_w)$ on every $L_0$-cylinder hull $[a_w, b_w]$ (allowing equality and asserting no monotonicity inside a hull). Thus the continuum optimization collapses to the finite set of extremal words $\{a_w, b_w : w \in \mathcal{L}_{L_0}(X)\}$, whose exact values are computed by order-preserving morphisms (Thue–Morse, Rudin–Shapiro, Fibonacci) or $2$-adic greedy recursion (Paperfolding).
   - *Rational-scaling dichotomy (Theorem 3):* Encode the signed partial sums $T_n(x) = \sum_{j=0}^{n-1} (-1)^{t_j} x^{n-1-j}$ on the pure squaring cycle $c_0, \dots, c_{m-1}$ of $b \bmod d$. When $d > 1$ has no prime $p \mid d$ of dyadic multiplicative order $\mathrm{ord}_p(b) = 2^r$, the induced digit-append maps $F_0, F_1$ are bijections whose explicit group commutator $C = [F_1 F_0^{-1}, F_0 F_1 F_0^{-2}]$ translates $\vec{y} \mapsto \vec{y} - 2(-1)^t \mathbf{1}$, forcing exact uniform $d$-fold tiling of the limit measure. Conversely, when every prime $p \mid d$ has dyadic order, $d \mid D_k(b) = \prod_{j=0}^{k-1}(b^{2^j} - 1)$ for large $k$ triggers an exact product cancellation $b^{2^k-1} Y_b / d = m Y_{b^{2^k}}$ that drives $D_\infty(Y_b / D_k(b); b) \to 1$. Combining both mechanisms in radix $B = b^{2^k}$ resolves every mixed denominator $d = d_{\mathrm{F}} d_{\mathrm{nf}}$ on $Y_b / d$ via $D_\infty(Y_b / d; b) = D_\infty(Y_b / d_{\mathrm{F}}; b) / d_{\mathrm{nf}}$, while an enlarged-modulus CRT state space establishes atomless limit existence for $\tau_b / d$ across all coprime $d$.
5. **Independent alternative approach.** Exact finite-precision symbolic cylinder-tree branch-and-bound at depths $L = 16, 20$ using outward-rounded `fractions.Fraction` intervals for every legal cylinder endpoint; sampled commutator checks across 12 non-dyadic-order pairs $(b, d)$ and exhaustive enumeration of the complete finite Schreier graphs of $(F_0, F_1)$ on 4 non-dyadic-order components; direct $2^{k+1}$-residue counting for paperfolding word frequencies; enlarged-modulus CRT verification against direct long division on mixed denominators; and Faddeev–LeVerrier exact characteristic polynomials in $\mathbb{Z}[\omega]$ for transfer matrices modulo $3$ (used to falsify our initial Paperfolding $P_2/3$ conjecture).
6. **Weakest sufficient new result.** Establishing the exact closed-form binary discrepancy $D_\infty(\tau_2; 2) = D_\infty(Y_2; 2) = Y_2$ (a transcendental fixed point replacing `GF-32`'s bracket $[1/4, 14/15]$) together with the finite-depth endpoint criterion (Theorem 1). The full package goes substantially further, delivering exact closed-form discrepancies across all bases $b \ge 2$ for five classical families plus the Fermat-order scaling dichotomy, mixed-denominator factorization, and extremal $[0, 1]$-range zero-dimension spectrum.
7. **Evidence classification.**
   - **Paper proof:** Theorem 1 (Lemma 1.1, Theorem 1.2, Corollary 1.3), Theorem 2 (analytic proofs for all $b \ge 3$ and algebraic endpoint identities for all $b \ge 2$), Theorem 3 (Theorems 3.1, 3.2, and 3.3, including mixed-denominator factorization for $Y_b / d$ and universal limit existence for $\tau_b / d$), Theorem 4 (analytic frequency floors, order-preserving / $2$-adic extremizer proofs, quartic Mahler equation, decreasing upper envelopes for $b \ge 3$, and irrationality/$2$-automaticity of $D_\infty(P_b; b)$), Theorem 5 (universal Sturmian bound $1 - 1/b$ and exact $\mathbb{Q}(\sqrt{5})$ Fibonacci theorem), universal Christoffel spike density in §6.1, and the spectral-radius proof resolving $P_2 / 3$ in §6.2.
   - **Finite certificate:** [`scripts/phase42_wildcard_gemini.py`](../../scripts/phase42_wildcard_gemini.py) (1,864 reported exact zero-float checks certifying all finite cylinder-separation audits at $b = 2$ and $b = 3$ in Theorems 2, 4, 5, the sampled commutator checks on 12 pairs and exhaustive SCC uniformity on 4 components, the eight Fermat-order one-frequencies, mixed-denominator CRT reconstruction, reciprocal-prefix counterexamples, paperfolding two-parity length-$4$ counterexamples and $2^{k+1}$-residue tables, Christoffel rational-limit spikes and span formula ($q \le 18$) in §6.1, the Faddeev–LeVerrier $\mathbb{Z}[\omega]$ factorization in §6.2, and the bit-31 refutation of $-10/3$ in §6.3).
   - **External input:** Transcendence of $Y_b$ (Mahler 1929, giving $\tau_b$ via (2.1)), direct transcendence of $\tau_b$ (Dekking 1977), transcendence of Sturmian numbers (Ferenczi–Mauduit 1997), transcendence of irrational $k$-automatic real numbers (Adamczewski–Bugeaud 2007, Theorems 1.1 & 1.3; Büchi–Bruyère logical characterization in Allouche–Shallit 2003, §14.4), upper aligned block-entropy characterization of $\operatorname{Dim}_{FS}$ (Bourke–Hitchcock–Vinodchandran 2005, Theorem 5.10), and exact paperfolding factor count $4L$ at $L \ge 7$ (Allouche 1992, Theorem 1, used only for sharpness of the floor).
   - **Conditional:** None.
   - **Open:** Exact measure, Hausdorff dimension, and characterization of the Sturmian plateau set $\mathcal{P}_2 = \{\alpha \in (0, 1) \setminus \mathbb{Q} : D_\infty(x_{\alpha, 2}; 2) = 1/2\}$ (shown to have empty relative interior in §6.1); complete rational-scaling dichotomy for $\rho_b / d$ and $P_b / d$ across all $d$; whether $\sup_{\gcd(d, b)=1} D_\infty(\tau_b / d; b) = 1$ and exact values for general dyadic-order $d_{\mathrm{F}}$ on $Y_b / d_{\mathrm{F}}$ and $\tau_b / d$; normality and $D^+ < 1$ of Mahler's binary partition constant $X_b = 1/Y_b$ (`EA-26`).

---

## §W3 Opportunity-Selection Record

1. **What mathematical structure was noticed?**
   In a uniquely ergodic subshift $(X, S, \mu)$ embedded in $[0, 1)$ by an injective radix expansion $\pi(\omega) = \sum_{n \ge 1} \omega_n b^{-n}$ with atomless pushforward $\nu = \pi_* \mu$, whenever cylinder measures satisfy a polynomial lower bound $\mu([u]) \ge c_1 |u|^{-c_2}$ (as in linearly recurrent subshifts), they decay far more slowly than base-$b$ cylinder diameters $b^{-L}$. Once $L > L_0$, every cylinder measure is at least the diameter of its parent cylinder ($\mu([u]) \ge b^{-(L-1)}$), which yields the **endpoint bounds** $g(a_w) \le g(t) \le g(b_w)$ on every depth-$L_0$ cylinder hull $[a_w, b_w]$ and forces the continuous excess function $g(t) = F(t) - t$ to achieve its global extrema at the finite set of minimal and maximal cylinder endpoints of depth $L_0$ (without requiring singularity, a particular subword complexity, or strict comparison at the extremal endpoints). Simultaneously, on the Mahler–Thue–Morse product $Y_b = \prod_{j \ge 0} (1 - b^{-2^j}) = 1/X_b$, the finite polynomial truncations $T_n(x)$ obey $T_{2^k}(x) = \prod_{j=0}^{k-1}(x^{2^j} - 1)$, coupling division by $d$ directly to the $2$-adic structure of $\mathrm{ord}_p(b)$ (Fermat-number primes in base $2$).
2. **Which existing project theorem may apply?**
   `GF-32` / `EA-25` established $Y_b = 1/X_b \notin K_b$, base-$2$/base-$3$ simple normality, and discrepancy brackets $[1/4, 14/15]$ ($b = 2$) and $[2/9, 23/27]$ ($b = 3$, via Theorem A5.7); `GF-29` established the sharp bound $D^+(x; b) \le 2/b^L$ for $L$-normal numbers; `notes/phase19/geometry.md` established the subgroup structure of $K_b$; and `GF-30` / Phase 41 Track Q studied rational scalings $a/d$ of lacunary quadratic theta series. None of these determined exact closed-form discrepancies for continuous singular automatic/morphic measures or the rational-scaling phase transition of dense automatic constants.
3. **Why is the question mathematically interesting?**
   Exact closed-form evaluations of limiting extreme discrepancy $D_\infty(x; b)$ for explicit transcendental constants with **continuous singular (non-atomic)** orbit measures are remarkably rare: prior exact discrepancies in the project (lacunary Euler/theta series, rational orbits, `GF-20`, `GF-30`, Phase 41 Track Q) all arise from finitely supported atomic measures, while dense automatic constants (`GF-32`) had only wide two-sided brackets. Here we discover:
   - a **self-referential transcendental fixed point**: $D_\infty(Y_2; 2) = Y_2$ (the binary discrepancy of Mahler's reciprocal equals itself!);
   - an arithmetic **Fermat-order phase transition** under rational division $Y_2 / d$ and $\tau_2 / d$: non-Fermat-order denominators shrink discrepancy by $1/d$ and preserve binary simple normality, whereas Fermat-order denominators collapse the infinite product on $Y_2 / d$, drive $D_\infty(Y_2 / D_k(2); 2) \to 1$ (with limit $1/2$ along $d = 2^{2^k} - 1$), factor cleanly on mixed denominators $d = d_{\mathrm{F}} d_{\mathrm{nf}}$ via $D_\infty(Y_b / d; b) = D_\infty(Y_b / d_{\mathrm{F}}; b) / d_{\mathrm{nf}}$, and break binary simple normality of $\tau_2 / d$ at the eight certified Fermat-order denominators $\{3, 5, 15, 17, 51, 85, 255, 257\}$;
   - sharp **finite normality orders** at $\operatorname{Dim}_{FS} = 0$ with exact transcendental discrepancies for Rudin–Shapiro (order $3$, $(797 + \rho_2)/8192$) and Paperfolding (order $2$, $15/16 + P_2 - P_2^{(-1/3)}$), contrasting with the exact **rational** discrepancy $1 - 1/b$ of the Fibonacci word constant $\Phi_b$.
4. **What is known in the literature?**
   Allouche–Cosnard (1983) studied $\mathbf{t}$ and $S(\mathbf{t})$ as distinguished sequences in the **kneading order** of unimodal maps $x \mapsto 1 - \mu x^2$, which is distinct from extremality in the lexicographic subshift order; in the lexicographic order on infinite overlap-free binary words, Berstel (1994) already showed that the greatest overlap-free word starting with $0$ is $\mathbf{t}$ (see Allouche–Currie–Shallit 1998, who also show that the least infinite overlap-free binary word differs from $S(\overline{\mathbf{t}})$). Mahler (1929) proved transcendence of the signed series $Y_b$ (which gives $\tau_b$ via the affine identity (2.1)), and Dekking (1977) gave a separate direct proof of the transcendence of $\tau_b$. Ferenczi–Mauduit (1997) proved transcendence of Sturmian numbers; Adamczewski–Bugeaud (2007, Theorems 1.1 & 1.3) established the general low-complexity obstruction for algebraic numbers and proved transcendence of all irrational $k$-automatic real numbers. Word-frequency theory for primitive substitutions, Thue–Morse, Fibonacci, paperfolding, and Sturmian words is classical (Dekking 1992 for Thue–Morse and Fibonacci frequencies; Allouche 1992, Theorem 1 for paperfolding factor counts; Alessandri–Berthé 1998, §§1–2 for three-distance Sturmian frequencies; Lothaire 2002, Ch. 2; Allouche–Shallit 2003, Ch. 5–6 & §10.9; Queffélec 2010, Ch. 5). Bugeaud (2011, 2012) studies rational approximation of Thue–Morse–Mahler values and general distribution modulo one, and Coons (2013) studies asymptotics of degree-one Mahler functions; these are distinct from the exact orbit-discrepancy formulas proved here. Subject to independent human peer review and comprehensive bibliographic search, the Finite-Depth Extremal-Endpoint Principle for exact base-$b$ extreme discrepancy $D_\infty$, the explicit closed forms $D_\infty(\tau_b; b) = Y_b$, $D_\infty(Y_b; b)$ across all $b \ge 2$, $D_\infty(\rho_2; 2) = (797 + \rho_2)/8192$, $D_\infty(P_2; 2) = 15/16 + P_2 - P_2^{(-1/3)}$, $D_\infty(\Phi_b; b) = 1 - 1/b$, and the Fermat-order commutator/cancellation/mixed-denominator dichotomy for $Y_b / d$ appear to be new (priority provisional).
5. **What is the strongest plausible new theorem?**
   The unified five-theorem package proved below: Theorem 1 (general finite-depth reduction), Theorem 2 (universal $(b, \Delta)$ Thue–Morse law and three-regime $Y_b$ law), Theorem 3 (complete Fermat-order rational-scaling dichotomy, mixed-denominator factorization, universal limit existence, and infimum-$0$/supremum-$1$ zero-dimension spectrum), Theorem 4 (exact orders and exact discrepancies for Rudin–Shapiro $\rho_b$ and Paperfolding $P_b$ in all bases $b \ge 2$), and Theorem 5 (exact rational discrepancy $1 - 1/b$ for Fibonacci $\Phi_b$ in all bases $b \ge 2$).
6. **What is the weakest useful intermediate result?**
   Proving Theorem 1 and applying it to base-$2$ Thue–Morse to establish $D_\infty(\tau_2; 2) = D_\infty(Y_2; 2) = Y_2 \in [0.350183865439, 0.350183865440]$, sharpening `GF-32`'s $[1/4, 14/15]$ to an exact identity.
7. **What mathematical obstacle remains?**
   Three natural frontiers remain open after this note: (i) exact characterization (and Lebesgue measure / Hausdorff dimension) of the nowhere-dense Sturmian discrepancy plateau $\mathcal{P}_2 = \{\alpha \in (0, 1) \setminus \mathbb{Q} : D_\infty(x_{\alpha, 2}; 2) = 1/2\}$; (ii) extending Theorem 3's commutator equidistribution from Thue–Morse to arbitrary $k$-automatic sequences (such as $\rho_b / d$ and $P_b / d$, where §6.2 already resolves $P_2 / 3$ via an algebraic transfer matrix in $\mathbb{Z}[\omega]$); and (iii) determining $\sup_{\gcd(d, b)=1} D_\infty(\tau_b / d; b)$ and explicit closed forms for general dyadic-order $d_{\mathrm{F}}$ on $Y_b / d_{\mathrm{F}}$ and $\tau_b / d$.
8. **Can the proposed route be tested or falsified quickly?**
   Yes — and it **was** immediately stress-tested and three tempting sub-hypotheses were swiftly falsified (§6): (1) a conjectured interval plateau $D_\infty(x_{\alpha, 2}; 2) = 1/2$ for Sturmian numbers was falsified by proving that every reduced rational $p/q \in (0, 1)$ is a strict Christoffel spike $D \ge 2^{q-1}/(2^q - 1) > 1/2$ (illustrated by $2/3, 4/7, 16/31$); (2) an apparent empirical non-convergence of $f_1(P_2/3; N)$ was falsified and resolved by the exact $\mathbb{Z}[\omega]$ spectral radius $\rho(M) = \sqrt{3} < 2$; (3) a putative $2$-adic shift $a_{((-10/3)\bmod 2^K + n)\bmod 2^K}$ for the Rudin–Shapiro maximizer (matching the first 30 bits for $K = 100, 102, 104$) was falsified at bit 31 ($n = 30$), leading directly to the exact symbolic extremizer $\mathtt{ACABDBDCDBABDB} \cdot M_D$.

---

## 1. The Finite-Depth Extremal-Endpoint Principle

For $x \in \mathbb{R}$ and an integer radix $b \ge 2$, the base-$b$ extreme (unanchored) interval discrepancy of the first $N$ shifts $\{b^n x\} \in [0, 1)$ ($0 \le n < N$) is
$$
D_N(x; b) := \sup_{0 \le u < v \le 1} \left| \frac{1}{N} \#\bigl\{0 \le n < N : \{b^n x\} \in [u, v)\bigr\} - (v - u) \right|,
$$
with $D^+(x; b) := \limsup_{N \to \infty} D_N(x; b)$, $D^-(x; b) := \liminf_{N \to \infty} D_N(x; b)$, and $D_\infty(x; b) := \lim_{N \to \infty} D_N(x; b)$ whenever the limit exists.

### Lemma 1.1 (Limit discrepancy of atomless orbit measures — `Paper proof`)

Suppose the empirical orbit measures $\mu_N := \frac{1}{N} \sum_{n=0}^{N-1} \delta_{\{b^n x\}}$ converge weakly on $[0, 1]$ to a Borel probability measure $\nu$ on $[0, 1)$ with **no atoms** (i.e. $\nu(\{t\}) = 0$ for every $t \in [0, 1)$). Define the continuous cumulative distribution function $F(t) := \nu([0, t))$ and the signed excess function $g(t) := F(t) - t$ on $[0, 1]$ (with $F(0) = 0$, $F(1) = 1$). Then:

1. $D_\infty(x; b)$ exists and equals
   $$
   D_\infty(x; b) = D(\nu) := \sup_{0 \le u < v \le 1} \bigl|\nu([u, v)) - (v - u)\bigr| = \max_{t \in [0, 1]} g(t) - \min_{t \in [0, 1]} g(t).
   $$
2. $D(\nu)$ equals the circle-arc discrepancy $\sup_{I \subset \mathbb{T}} |\nu(I) - |I||$ over all arcs $I$ of $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, and is therefore identically invariant under circle rotations $t \mapsto \{t + c\}$ ($c \in \mathbb{R}$) and reflection $t \mapsto \{1 - t\}$.

**Proof.** Let $F_N(t) := \mu_N([0, t))$. Because $\nu$ has no atoms, every $t \in [0, 1]$ is a continuity point of $F$, so $F_N(t) \to F(t)$ pointwise on $[0, 1]$. Given $\varepsilon > 0$, uniform continuity of $F$ on $[0, 1]$ yields a finite mesh $0 = t_0 < t_1 < \dots < t_m = 1$ with $F(t_j) - F(t_{j-1}) < \varepsilon/2$ for all $1 \le j \le m$; since $F_N$ and $F$ are nondecreasing, whenever $\max_{0 \le j \le m} |F_N(t_j) - F(t_j)| < \varepsilon/2$ every $t \in [t_{j-1}, t_j]$ satisfies $|F_N(t) - F(t)| < \varepsilon$, giving uniform convergence $\varepsilon_N := \sup_{t \in [0, 1]} |F_N(t) - F(t)| \to 0$. For all $0 \le u < v \le 1$,
$$
\bigl|(\mu_N([u, v)) - (v - u)) - (g(v) - g(u))\bigr| = \bigl|(F_N(v) - F(v)) - (F_N(u) - F(u))\bigr| \le 2 \varepsilon_N,
$$
so $|D_N(x; b) - \sup_{0 \le u < v \le 1} |g(v) - g(u)|| \le 2\varepsilon_N \to 0$. Since $g$ is continuous on $[0, 1]$, $\sup_{0 \le u < v \le 1} |g(v) - g(u)| = \max_{t \in [0, 1]} g(t) - \min_{t \in [0, 1]} g(t)$, proving (1).

For (2), if $I \subset \mathbb{T}$ is a wrap-around half-open arc $[v, 1) \cup [0, u)$ with $0 < u \le v < 1$, its complement in $[0, 1)$ is the half-open interval $J = [u, v)$, and $|\nu(I) - |I|| = |(1 - \nu(J)) - (1 - |J|)| = |\nu(J) - |J||$. Under circle rotation $t \mapsto \{t + c\}$, the preimage of any half-open arc is again a half-open arc of the same length (either a single interval $[u, v)$ or a wrap-around arc $[v, 1) \cup [0, u)$). Under reflection $R(t) := \{1 - t\}$, the preimage of $[u, v)$ is $(1 - v, 1 - u]$ for $u > 0$ (or $\{0\} \cup (1 - v, 1)$ for $u = 0$), whose $\nu$-measure equals $\nu([1 - v, 1 - u))$ (resp. $\nu([1 - v, 1))$) because $\nu$ is atomless at all endpoints. Thus the supremum over all half-open circle arcs coincides with $D(\nu)$ and is invariant under all rotations and reflections of $\mathbb{T}$. $\square$

### Theorem 1.2 (Finite-Depth Extremal-Endpoint Principle — `Paper proof`)

Let $b \ge 2$ be an integer, and let $(X, S, \mu)$ be a uniquely ergodic subshift over $\mathcal{A} = \{0, 1, \dots, b - 1\}$ with language $\mathcal{L}_L(X)$ of legal words of length $L$. Assume that the radix map $\pi(\omega) := \sum_{n=1}^\infty \omega_n b^{-n}$ is injective on $X$ and that the pushforward probability measure $\nu := \pi_* \mu$ has no atoms. (Note that unique ergodicity together with atomlessness of $\nu = \pi_* \mu$ automatically precludes eventually constant sequences in $X$: an eventually constant tail would put a constant fixed point $c^\infty$ in the closed shift-invariant space $X$, whose shift-invariant Dirac measure $\delta_{c^\infty}$ would contradict unique ergodicity with atomless pushforward.)

Suppose there exists an integer $L_0 \ge 1$ such that for every integer $L > L_0$ and every legal word $u \in \mathcal{L}_L(X)$,
$$
\mu([u]) \ge b^{-(L - 1)}. \tag{$\star$}
$$
For each $w \in \mathcal{L}_{L_0}(X)$, define the exact closed cylinder endpoints
$$
a_w := \min \pi([w]), \qquad b_w := \max \pi([w]).
$$
Then for every $w \in \mathcal{L}_{L_0}(X)$ and every $t \in [a_w, b_w]$, the **endpoint bounds**
$$
g(a_w) \le g(t) \le g(b_w)
$$
hold (allowing equality and asserting no monotonicity inside the hull $[a_w, b_w]$). Consequently, for **every** point $x \in \pi(X)$,
$$
D_\infty(x; b) = \max_{w \in \mathcal{L}_{L_0}(X)} g(b_w) - \min_{w \in \mathcal{L}_{L_0}(X)} g(a_w),
$$
where $F(a_w) = \sum_{v \in \mathcal{L}_{L_0}(X),\, v <_{\mathrm{lex}} w} \mu([v])$ and $F(b_w) = \sum_{v \in \mathcal{L}_{L_0}(X),\, v \le_{\mathrm{lex}} w} \mu([v])$.

**Proof.** On $\{0, \dots, b - 1\}^{\mathbb{Z}_{\ge 1}}$, radix evaluation $\pi$ is lexicographically nondecreasing (if $\omega <_{\mathrm{lex}} \omega'$ first differ at index $k$, then $\pi(\omega') - \pi(\omega) \ge b^{-k} - \sum_{j > k}(b - 1)b^{-j} = 0$). Because $\pi$ is injective on $X$, it is **strictly** lexicographically increasing on $X$ ($\omega <_{\mathrm{lex}} \omega' \implies \pi(\omega) < \pi(\omega')$). Since each cylinder $[w]$ ($w \in \mathcal{L}_{L_0}(X)$) is compact, its image $\pi([w])$ is compact, and the closed convex hulls $[a_w, b_w]$ are pairwise disjoint and ordered identically to the lexicographic order on $\mathcal{L}_{L_0}(X)$. Hence $F(a_w) = \sum_{v <_{\mathrm{lex}} w} \mu([v])$ and $F(b_w) = \sum_{v \le_{\mathrm{lex}} w} \mu([v])$ follow immediately (using $\nu(\{b_w\}) = 0$).

Fix $w \in \mathcal{L}_{L_0}(X)$ and $t \in (a_w, b_w]$. Choose $\alpha \in [w] \subset X$ with $\pi(\alpha) = a_w$. For every $k \ge L_0$, let $M_k := \max \pi([\alpha_1 \cdots \alpha_k])$. Then $M_{L_0} = b_w \ge t$, $M_k \ge M_{k+1} \ge a_w$, and
$$
0 \le M_k - a_w \le \mathrm{diam}\bigl(\pi([\alpha_1 \cdots \alpha_k])\bigr) \le b^{-k} \xrightarrow{k \to \infty} 0.
$$
Since $t > a_w$, there exists a largest integer $m \ge L_0$ such that $t \le M_m$ (including $m = L_0$ and the tie $t = M_m$). By maximality of $m$, we have $t > M_{m+1} = \max \pi([\alpha_1 \cdots \alpha_{m+1}])$, so the entire cylinder image $\pi([\alpha_1 \cdots \alpha_{m+1}])$ lies inside $[a_w, t)$. Therefore,
$$
F(t) - F(a_w) = \nu([a_w, t)) \ge \mu([\alpha_1 \cdots \alpha_{m+1}]).
$$
On the other hand, since $t \le M_m$,
$$
t - a_w \le M_m - a_w \le b^{-m}.
$$
Because $L := m + 1 > L_0$, hypothesis $(\star)$ gives $\mu([\alpha_1 \cdots \alpha_{m+1}]) \ge b^{-m} \ge t - a_w$, hence
$$
g(t) - g(a_w) = \bigl(F(t) - F(a_w)\bigr) - (t - a_w) \ge 0.
$$

Symmetrically, fix $t \in [a_w, b_w)$ and choose $\beta \in [w] \subset X$ with $\pi(\beta) = b_w$. Set $m_k := \min \pi([\beta_1 \cdots \beta_k]) \uparrow b_w$ as $k \to \infty$, and let $m \ge L_0$ be maximal with $t \ge m_m$. Then $t < m_{m+1}$, so $\pi([\beta_1 \cdots \beta_{m+1}]) \subset (t, b_w]$. Since $\nu(\{t\}) = \nu(\{b_w\}) = 0$, we have $\nu([t, b_w)) = \nu((t, b_w])$, giving
$$
F(b_w) - F(t) = \nu([t, b_w)) = \nu((t, b_w]) \ge \mu([\beta_1 \cdots \beta_{m+1}]) \ge b^{-m} \ge b_w - m_m \ge b_w - t,
$$
so $g(b_w) - g(t) \ge 0$.

Finally, on every open gap $(b_w, a_{w'})$ between consecutive hulls of $\mathcal{L}_{L_0}(X)$, as well as on $[0, a_{\min})$ and $(b_{\max}, 1]$, the CDF $F$ is constant and $g(t) = F(t) - t$ decreases strictly between its bounding endpoints. Thus $g$ achieves no new interior extrema on gaps; at the endpoints $0$ and $1$, $g(0) = 0 \ge -a_{\min} = g(a_{\min})$ (since $F(a_{\min}) = 0$) and $g(1) = 0 \le 1 - b_{\max} = g(b_{\max})$ (since $F(b_{\max}) = 1$), so $0$ and $1$ cannot improve the global extrema either. Because $(X, S, \mu)$ is uniquely ergodic and $\pi$ is continuous with $\pi \circ S = T_b \circ \pi$ (where $T_b(y) = \{b y\}$), the orbit measures of every $x \in \pi(X)$ converge weakly to $\nu = \pi_* \mu$. Applying Lemma 1.1 completes the proof. $\square$

### Corollary 1.3 (Frequency criterion for linearly recurrent and primitive-substitution subshifts — `Paper proof`)

Let $(X, S, \mu)$ satisfy the standing hypotheses of Theorem 1.2 (unique ergodicity, injective radix map $\pi$, and atomless pushforward $\nu = \pi_* \mu$). If cylinder measures obey a polynomial lower bound $\mu([u]) \ge c_1 |u|^{-c_2}$ for constants $c_1, c_2 > 0$ (which holds for every aperiodic linearly recurrent subshift, in particular every aperiodic primitive substitution subshift and every Sturmian subshift with bounded partial quotients), then hypothesis $(\star)$ holds for an explicit finite $L_0 = L_0(X, b)$, because $c_1 L^{-c_2} \ge b^{-(L - 1)}$ for all sufficiently large $L$, and hence Theorem 1.2 applies. Moreover, if $L_0(X, b_0)$ works at base $b_0$, the same depth $L_0$ works for all $b \ge b_0$, and typically drops rapidly as $b$ grows. $\square$

---

## 2. Exact Self-Discrepancy and Three-Regime Phase Transition of Thue–Morse $\tau_b$ and Mahler's Reciprocal $Y_b = 1/X_b$

Let $t_n := s_2(n) \bmod 2 \in \{0, 1\}$ ($n \ge 0$) be the Thue–Morse sequence generated by the primitive substitution $\sigma(0) = 01$, $\sigma(1) = 10$ with fixed point $\mathbf{t} = \sigma^\infty(0) = \mathtt{0110100110010110\dots}$ and complement $\overline{\mathbf{t}} = \sigma^\infty(1)$. For every integer $b \ge 2$, define the Prouhet–Thue–Morse constant and Mahler's signed Thue–Morse product (`EA-25` / `GF-32`):
$$
\tau_b := \sum_{n=0}^\infty t_n b^{-(n+1)}, \qquad Y_b := \prod_{j=0}^\infty \bigl(1 - b^{-2^j}\bigr) = \sum_{n=0}^\infty (-1)^{t_n} b^{-n} = \frac{1}{X_b}.
$$
Since $(-1)^{t_n} = 1 - 2 t_n$, they satisfy the exact affine identity
$$
Y_b = \frac{b}{b - 1} - 2 b \tau_b, \qquad \tau_b = \frac{1}{2(b - 1)} - \frac{Y_b}{2 b}. \tag{2.1}
$$

### Lemma 2.1 (Exact Thue–Morse cylinder frequency floor — `Paper proof` + `Finite certificate`)

Let $(X_{\mathrm{TM}}, S, \mu_{\mathrm{TM}})$ be the uniquely ergodic Thue–Morse subshift (recall that $\sigma$ is primitive and aperiodic, and forbids $\mathtt{000}, \mathtt{111}$, which excludes radix-ambiguous tails after any two-digit recoding and ensures atomlessness and injectivity of the radix map). Then $\min_{u \in \mathcal{L}_2(\mathrm{TM})} \mu_{\mathrm{TM}}([u]) = \frac{1}{6}$, and for every integer $k \ge 1$ and every $L$ in the dyadic band $2^{k-1} + 1 < L \le 2^k + 1$ (cf. Dekking 1992),
$$
\min_{u \in \mathcal{L}_L(\mathrm{TM})} \mu_{\mathrm{TM}}([u]) = \frac{1}{3 \cdot 2^k}.
$$
Consequently, hypothesis $(\star)$ holds with **$L_0 = 5$ at $b = 2$** and **$L_0 = 2$ for every $b \ge 3$**.

**Proof.** Put $m(L) := \min_{u \in \mathcal{L}_L(\mathrm{TM})} \mu_{\mathrm{TM}}([u])$. First note that $m(L)$ is nonincreasing in $L$: every legal word $u \in \mathcal{L}_L(\mathrm{TM})$ extends to at least one legal word $ua \in \mathcal{L}_{L+1}(\mathrm{TM})$ with $\mu_{\mathrm{TM}}([ua]) \le \mu_{\mathrm{TM}}([u])$.

*Base cases ($L = 2$ outside the band, and $k = 1$, $L = 3$):* For $L = 2$, $\mathcal{L}_2(\mathrm{TM}) = \{\mathtt{00}, \mathtt{01}, \mathtt{10}, \mathtt{11}\}$ has exact frequencies $(\frac{1}{6}, \frac{1}{3}, \frac{1}{3}, \frac{1}{6})$, so $m(2) = \frac{1}{6}$. For $L = 3$ ($k = 1$), since $\mathtt{000}$ and $\mathtt{111}$ are forbidden, each of $\mathtt{001}, \mathtt{100}, \mathtt{011}, \mathtt{110}$ has frequency $\mu([\mathtt{00}]) = \mu([\mathtt{11}]) = \frac{1}{6}$. The remaining two words $\mathtt{010}$ and $\mathtt{101}$ each admit **two** alignments under $\sigma$: for $\mathtt{010}$, even alignment $(\mathtt{01})(\mathtt{0}\cdot)$ forces preimage $\mathtt{00}$ while odd alignment $(\cdot\mathtt{0})(\mathtt{10})$ forces preimage $\mathtt{11}$, giving $\mu_{\mathrm{TM}}([\mathtt{010}]) = \frac{1}{2}(\mu_{\mathrm{TM}}([\mathtt{00}]) + \mu_{\mathrm{TM}}([\mathtt{11}])) = \frac{1}{6}$ (and symmetrically $\mu_{\mathrm{TM}}([\mathtt{101}]) = \frac{1}{6}$). Thus $m(3) = \frac{1}{6} = \frac{1}{3 \cdot 2^1}$.

*Inductive step ($k \ge 2$, $2^{k-1} + 1 < L \le 2^k + 1$, so $L \ge 4$):* Every legal word $u \in \mathcal{L}_L(\mathrm{TM})$ of length $L \ge 4$ has a **unique** parity of alignment under $\sigma$: if $u$ contains $\mathtt{00}$ or $\mathtt{11}$, the boundary between the repeated digits must be a $\sigma$-block boundary (as $\sigma(0) = \mathtt{01}, \sigma(1) = \mathtt{10}$), fixing parity uniquely; otherwise its length-$4$ prefix must alternate as $\mathtt{0101}$ or $\mathtt{1010}$, where odd alignment $(\cdot\mathtt{0})(\mathtt{10})(\mathtt{1}\cdot)$ or $(\cdot\mathtt{1})(\mathtt{01})(\mathtt{0}\cdot)$ would force the forbidden preimage $\mathtt{111}$ or $\mathtt{000}$, so alternating prefixes force even alignment. Once alignment parity is fixed, every full $2$-block and every partial boundary symbol uniquely determines its preimage letter ($\mathtt{0}$ as a second block letter forces $\mathtt{10} = \sigma(1)$, as a first block letter forces $\mathtt{01} = \sigma(0)$, and symmetrically for $\mathtt{1}$). Hence $u$ has a **unique** preimage word $v \in \mathcal{L}_r(\mathrm{TM})$ of length $r \le \lfloor L/2 \rfloor + 1 \le 2^{k-1} + 1$, with $\mu_{\mathrm{TM}}([u]) = \frac{1}{2}\mu_{\mathrm{TM}}([v])$. By monotonicity of $m(\cdot)$ and the induction hypothesis (using $m(2) = m(3) = \frac{1}{6}$ at $k = 2$),
$$
\mu_{\mathrm{TM}}([u]) = \frac{1}{2}\mu_{\mathrm{TM}}([v]) \ge \frac{1}{2} m(r) \ge \frac{1}{2} m(2^{k-1} + 1) = \frac{1}{2} \cdot \frac{1}{3 \cdot 2^{k-1}} = \frac{1}{3 \cdot 2^k},
$$
establishing the lower bound $m(L) \ge \frac{1}{3 \cdot 2^k}$ across the entire band $2^{k-1} + 1 < L \le 2^k + 1$.

For sharpness in band $k \ge 2$, choose a minimum-frequency word $v \in \mathcal{L}_{2^{k-2} + 2}(\mathrm{TM})$ (which lies in band $k - 1$, so $\mu_{\mathrm{TM}}([v]) = \frac{1}{3 \cdot 2^{k-1}}$; at $k = 2$, take $v = \mathtt{001}$ of length $3$) and let $u$ be obtained by trimming the first and last symbols of $\sigma(v)$. Then $|u| = 2(2^{k-2} + 2) - 2 = 2^{k-1} + 2 \ge 4$; because $u$ occurs in $\sigma(v)$ at odd alignment, its unique parity alignment is odd and its unique preimage (including both partial boundary blocks) is precisely $v$. Therefore $\mu_{\mathrm{TM}}([u]) = \frac{1}{2}\mu_{\mathrm{TM}}([v]) = \frac{1}{3 \cdot 2^k}$, so $m(2^{k-1} + 2) \le \frac{1}{3 \cdot 2^k}$. Combining monotonicity $m(L) \le m(2^{k-1} + 2)$ with the lower bound $m(L) \ge \frac{1}{3 \cdot 2^k}$ yields $m(L) = \frac{1}{3 \cdot 2^k}$ throughout the band $2^{k-1} + 1 < L \le 2^k + 1$.

Checking $(\star)$:
- At $b = 2$: for $L = 6$ ($k = 3$), $\frac{1}{3 \cdot 2^3} = \frac{1}{24} > \frac{1}{32} = 2^{-5}$; for $L = 7, 8, 9$ ($k = 3$), $\frac{1}{24} > 2^{-6} \ge 2^{-(L-1)}$; for every $k \ge 4$ and $L \ge 2^{k-1} + 2$, we have $L - 1 \ge 2^{k-1} + 1 \ge k + 2$ (since $2^{k-1} \ge k + 1$ for $k \ge 4$), so $2^{L-1} \ge 4 \cdot 2^k > 3 \cdot 2^k$. Thus $L_0 = 5$ works at $b = 2$.
- At $b \ge 3$: for $L = 3$ ($k = 1$), $\frac{1}{6} > \frac{1}{9} = 3^{-2} \ge b^{-2}$; for $L = 4, 5$ ($k = 2$), $\frac{1}{12} > \frac{1}{27} = 3^{-3} \ge b^{-(L-1)}$; for every $k \ge 3$ and $L \ge 2^{k-1} + 2$, $3^{L-1} \ge 3^{k+1} > 3 \cdot 2^k$. Thus $L_0 = 2$ works for ALL $b \ge 3$. (Base case $L = 2$, bands $3 \le L \le 15$, and the trimming sharpness construction are also directly verified in `scripts/phase42_wildcard_gemini.py`, part 2a.) $\square$

### Lemma 2.2 (Exact lexicographic extrema of $X_{\mathrm{TM}}$ — `Paper proof`)

In the lexicographic order on $\{0, 1\}^{\mathbb{Z}_{\ge 0}}$:
1. $\max X_{\mathrm{TM}} = S(\mathbf{t}) = \mathtt{110100110010110\dots}$ and $\min X_{\mathrm{TM}} = S(\overline{\mathbf{t}}) = \mathtt{001011001101001\dots}$;
2. $\max(X_{\mathrm{TM}} \cap [\mathtt{0}]) = \mathbf{t} = \mathtt{01101001\dots}$ and $\min(X_{\mathrm{TM}} \cap [\mathtt{1}]) = \overline{\mathbf{t}} = \mathtt{10010110\dots}$;
3. $\max(X_{\mathrm{TM}} \cap [\mathtt{00}]) = 0 \cdot \mathbf{t}$ and $\min(X_{\mathrm{TM}} \cap [\mathtt{11}]) = 1 \cdot \overline{\mathbf{t}}$.

**Proof.** Note first that $\sigma$ is strictly order-preserving on $\{0, 1\}^{\mathbb{Z}_{\ge 0}}$ ($\sigma(0) = \mathtt{01} <_{\mathrm{lex}} \mathtt{10} = \sigma(1)$). Let $M := \max X_{\mathrm{TM}}$ and $M_0 := \max(X_{\mathrm{TM}} \cap [\mathtt{0}])$.
- Since $\mathtt{11}$ is legal and $\mathtt{111}$ is forbidden, $M$ starts with $\mathtt{110}$, and the boundary between the two leading $\mathtt{1}$'s must be a $\sigma$-block boundary (as $\sigma(0), \sigma(1) \in \{\mathtt{01}, \mathtt{10}\}$ never equal $\mathtt{11}$). Hence $M = 1 \cdot \sigma(\omega)$ for some $\omega \in X_{\mathrm{TM}}$ with $\omega_0 = 1$ (since $\sigma(\omega)$ starts $\mathtt{10}$). Because the only $\sigma$-block ending in $1$ is $\sigma(0) = \mathtt{01}$, we have $1 \cdot \sigma(\omega) \in X_{\mathrm{TM}}$ if and only if $0\omega \in X_{\mathrm{TM}} \cap [\mathtt{0}]$. By strict order-preservation of $1 \cdot \sigma(\cdot)$, maximizing $M$ is equivalent to maximizing $0\omega \in X_{\mathrm{TM}} \cap [\mathtt{0}]$, so $0\omega = M_0$ and therefore $M = S(\sigma(M_0))$.
- Conversely, $M_0$ starts with $\mathtt{011}$ (as $\mathtt{011}$ is legal and $\mathtt{0111}$ is forbidden), so the boundary between the two $\mathtt{1}$'s is again a $\sigma$-block boundary, forcing $M_0 = \sigma(\eta)$ for some $\eta \in X_{\mathrm{TM}} \cap [\mathtt{0}]$. By strict order-preservation of $\sigma$, maximizing $M_0 = \sigma(\eta)$ over $\eta \in X_{\mathrm{TM}} \cap [\mathtt{0}]$ forces $\eta = M_0$, so $\sigma(M_0) = M_0$. The unique fixed point of $\sigma$ starting with $0$ is $\mathbf{t}$, hence $M_0 = \mathbf{t}$ and $M = S(\sigma(\mathbf{t})) = S(\mathbf{t})$.
- By bit-complement symmetry $\omega \mapsto \overline{\omega}$ of $X_{\mathrm{TM}}$, $\min X_{\mathrm{TM}} = S(\overline{\mathbf{t}})$ and $\min(X_{\mathrm{TM}} \cap [\mathtt{1}]) = \overline{\mathbf{t}}$.
- Finally, any $\omega \in X_{\mathrm{TM}} \cap [\mathtt{00}]$ satisfies $S(\omega) \in X_{\mathrm{TM}} \cap [\mathtt{0}]$, hence $S(\omega) \le_{\mathrm{lex}} M_0 = \mathbf{t}$. Moreover, $0 \cdot \mathbf{t} \in X_{\mathrm{TM}}$ because $\mathtt{10}$ is a legal factor of $\mathbf{t}$ and for every $k \ge 0$ the word $\sigma^{2k+1}(1)$ ends in $0$ (by induction: $\sigma(1) = \mathtt{10}$ ends in $0$, and $\sigma^2(0) = \mathtt{0110}$ also ends in $0$), so $0 \cdot \sigma^{2k+1}(0)$ is a legal factor of $\mathbf{t}$; letting $k \to \infty$ gives $0 \cdot \mathbf{t} \in X_{\mathrm{TM}}$. Thus $\max(X_{\mathrm{TM}} \cap [\mathtt{00}]) = 0 \cdot \mathbf{t}$, and symmetrically $\min(X_{\mathrm{TM}} \cap [\mathtt{11}]) = 1 \cdot \overline{\mathbf{t}}$. $\square$

### Theorem 2.3 (Universal two-digit Thue–Morse discrepancy law — `Paper proof` + `Finite certificate`)

For every integer base $b \ge 2$ and every pair of digits $0 \le c_0 < c_1 \le b - 1$ with gap $\Delta := c_1 - c_0 \in \{1, \dots, b - 1\}$, put $x_{b, c_0, c_1} := \sum_{n=0}^\infty c_{t_n} b^{-(n+1)}$. Then its exact limiting base-$b$ extreme discrepancy is
$$
D_\infty\bigl(x_{b, c_0, c_1};\; b\bigr) = \max\!\left(1 - \Delta(1 - Y_b),\;\; \frac{\Delta}{b} Y_b\right). \tag{2.2}
$$

**Proof.** Adding the constant $\frac{c_0}{b-1} = \sum_{n=1}^\infty c_0 b^{-n}$ rotates the orbit $\{b^n x_{b, c_0, c_1}\}$ by a fixed circle translation. By Lemma 1.1(2), $D_\infty(x_{b, c_0, c_1}; b) = D_\infty(\Delta \tau_b; b)$, where $\Delta \tau_b = \sum_{n=0}^\infty (\Delta t_n) b^{-(n+1)}$ lies in the image $\pi_\Delta(X_{\mathrm{TM}})$ under the scaled radix map $\pi_\Delta(\omega) := \Delta \sum_{n=1}^\infty \omega_n b^{-n}$.

By Lemma 2.2 and (2.1), the four primary extremal values of $\pi_\Delta(X_{\mathrm{TM}})$ are:
- $x_{\min} := \pi_\Delta(S(\overline{\mathbf{t}})) = \Delta b\left(\frac{1}{b-1} - \tau_b - \frac{1}{b}\right) = \frac{\Delta}{2(b-1)} - \frac{\Delta}{2}(1 - Y_b)$,
- $x_{\max} := \pi_\Delta(S(\mathbf{t})) = \Delta b \tau_b = \frac{\Delta}{2(b-1)} + \frac{\Delta}{2}(1 - Y_b)$,
- $x_{0, \max} := \pi_\Delta(\mathbf{t}) = \Delta \tau_b = \frac{\Delta}{2(b-1)} - \frac{\Delta}{2 b} Y_b$,
- $x_{1, \min} := \pi_\Delta(\overline{\mathbf{t}}) = \Delta\left(\frac{1}{b-1} - \tau_b\right) = \frac{\Delta}{2(b-1)} + \frac{\Delta}{2 b} Y_b$.

Here $x_{\max} = \Delta b \tau_b$ follows directly from $t_0 = 0$, since $\pi_\Delta(S(\mathbf{t})) = \Delta \sum_{n=1}^\infty t_n b^{-n} = \Delta b \tau_b = \frac{\Delta b}{2(b-1)} - \frac{\Delta}{2} Y_b = \frac{\Delta}{2(b-1)} + \frac{\Delta}{2}(1 - Y_b)$.

Notice the exact symmetry center $c := \frac{\Delta}{2(b-1)}$ (with $2c = \frac{\Delta}{b-1} \le 1$). Because $\mu_{\mathrm{TM}}$ is invariant under bit complement $\omega \mapsto \overline{\omega}$ and $\mathrm{supp}(\nu_\Delta) \subset [x_{\min}, x_{\max}] \subset (0, 2c)$, the pushforward $\nu_\Delta$ is symmetric under $t \mapsto 2c - t$, so $F(2c - t) = 1 - F(t)$ holds on $[0, 2c]$ (and in fact on all of $\mathbb{R}$ when $F$ is extended by $0$ on $(-\infty, 0]$ and $1$ on $[1, \infty)$). On the exterior gaps $[0, x_{\min})$ and $(x_{\max}, 1]$, $g$ decreases strictly with $g(0) = g(1) = 0$ lying between $g(x_{\min}) < 0$ and $g(x_{\max}) > 0$, so the exterior gaps cannot improve the range of $g$. On $[0, 2c]$ (in particular on $[x_{\min}, x_{\max}]$), the shifted excess function
$$
h(t) := g(t) - \left(\frac{1}{2} - c\right) = F(t) - t - \frac{1}{2} + c
$$
is **strictly odd** around $c$: $h(2c - t) = -h(t)$. Therefore $\max_{[0,1]} g - \min_{[0,1]} g = \max_{[x_{\min}, x_{\max}]} h - \min_{[x_{\min}, x_{\max}]} h = 2 \max_{t \in [x_{\min}, x_{0, \max}]} |h(t)|$ (since the middle open gap $(x_{0, \max}, x_{1, \min})$ contains $c$ and has $F \equiv \frac{1}{2}$, on which $h$ decreases strictly from $h(x_{0, \max})$ to $h(x_{1, \min}) = -h(x_{0, \max})$).

Evaluating $h$ at the two natural boundary candidates on $[x_{\min}, x_{0, \max}]$:
- At $x_{\min}$ ($F(x_{\min}) = 0$):
  $$
  h(x_{\min}) = -x_{\min} - \frac{1}{2} + c = -\frac{1}{2}\bigl(1 - \Delta(1 - Y_b)\bigr) < 0,
  $$
  where $1 - \Delta(1 - Y_b) > 0$ because $\Delta(1 - Y_b) = x_{\max} - x_{\min}$ and $\mathrm{supp}(\nu_\Delta)$ lies strictly inside the interval $(0, \Delta/(b-1))$ of length $\frac{\Delta}{b-1} \le 1$.
- At $x_{0, \max}$ ($F(x_{0, \max}) = \frac{1}{2}$):
  $$
  h(x_{0, \max}) = \frac{1}{2} - x_{0, \max} - \frac{1}{2} + c = +\frac{\Delta}{2 b} Y_b > 0.
  $$
Notice that $2 \max(-h(x_{\min}),\, h(x_{0, \max})) = \max(1 - \Delta(1 - Y_b),\, \frac{\Delta}{b} Y_b)$, which is the exact right-hand side of (2.2)! It remains only to check by Theorem 1.2 that no other cylinder endpoint in $\mathcal{L}_{L_0}(\mathrm{TM})$ beats $h(x_{\min})$ below or $h(x_{0, \max})$ above.

**Case 1: $b \ge 3$ (purely analytic `Paper proof` at $L_0 = 2$).**
By Lemma 2.1, $L_0 = 2$ suffices for every $b \ge 3$. By antisymmetry of $h$, it suffices to check the two cylinders in $[x_{\min}, x_{0, \max}]$, namely $\mathtt{00}$ ($\mu = \frac{1}{6}$, endpoints $a_{\mathtt{00}} = x_{\min}$ and $b_{\mathtt{00}} = \frac{\Delta}{b}\tau_b$ by Lemma 2.2(3)) and $\mathtt{01}$ ($\mu = \frac{1}{3}$, endpoints $a_{\mathtt{01}}$ and $b_{\mathtt{01}} = x_{0, \max}$). There are only **two** interior endpoints to test:
1. *Comparing $g(b_{\mathtt{00}})$ to $g(x_{0, \max})$:* We have $F(x_{0, \max}) - F(b_{\mathtt{00}}) = \mu([\mathtt{01}]) = \frac{1}{3}$. Since $\mathbf{t}$ begins with $\mathtt{0110\dots}$,
   $$
   \tau_b < \frac{1}{b^2} + \frac{1}{b^3} + \frac{1}{b^4(b - 1)} = \frac{b^3 - b + 1}{b^4(b - 1)} < \frac{1}{b(b - 1)}.
   $$
   Therefore, for every $b \ge 3$ and every $1 \le \Delta \le b - 1$,
   $$
   x_{0, \max} - b_{\mathtt{00}} = \Delta \tau_b \frac{b - 1}{b} < \frac{b - 1}{b^2} \le \frac{2}{9} < \frac{1}{3},
   $$
   so $g(x_{0, \max}) - g(b_{\mathtt{00}}) = \frac{1}{3} - (x_{0, \max} - b_{\mathtt{00}}) > \frac{1}{9} > 0$, proving $g(b_{\mathtt{00}}) < g(x_{0, \max})$.
2. *Comparing $g(a_{\mathtt{01}})$ to $g(x_{\min})$:* We have $F(a_{\mathtt{01}}) - F(x_{\min}) = \mu([\mathtt{00}]) = \frac{1}{6}$. Every word in $[\mathtt{01}]$ has third digit $0$ or $1$; the minimal word $a_{\mathtt{01}}$ starts with $\mathtt{01001}$ (since $\mathtt{01001}$ is legal, occurring in $\sigma^2(01) = \mathtt{01101001}$, while $\mathtt{01000}$ is forbidden). Thus $a_{\mathtt{01}} < \Delta \bigl(\frac{1}{b^2} + \frac{1}{b^4(b-1)}\bigr)$, whereas $x_{\min} = \pi_\Delta(S(\overline{\mathbf{t}}))$ starts $\mathtt{001011\dots}$, so $x_{\min} > \Delta \bigl(\frac{1}{b^3} + \frac{1}{b^5}\bigr)$. Hence for ALL $b \ge 3$ and ALL $1 \le \Delta \le b - 1$:
   $$
   a_{\mathtt{01}} - x_{\min} < \Delta \left(\frac{1}{b^2} - \frac{1}{b^3} + \frac{1}{b^4(b-1)} - \frac{1}{b^5}\right) < \frac{b - 1}{b^2}\left(1 - \frac{1}{b} + \frac{1}{b^2(b-1)}\right) = \frac{(b-1)^2}{b^3} + \frac{1}{b^4}.
   $$
   Evaluating directly at $b = 3, 4, 5$ gives $\frac{13}{81}$, $\frac{37}{256}$, and $\frac{81}{625}$, all strictly less than $\frac{1}{6}$. For every $b \ge 6$, $(b - 1)^2 b + 1 = b^3 - 2b^2 + b + 1 < b^3$ (as $2b^2 > b + 1$), so $\frac{(b-1)^2}{b^3} + \frac{1}{b^4} < \frac{1}{b} \le \frac{1}{6}$ strictly. Thus $g(a_{\mathtt{01}}) - g(x_{\min}) = \frac{1}{6} - (a_{\mathtt{01}} - x_{\min}) > 0$ for every $b \ge 3$ and every $1 \le \Delta \le b - 1$.

**Case 2: $b = 2$ (`Paper proof` + `Finite certificate` at $L_0 = 5$).**
Here $\Delta = 1$ is the only choice, $1 - (1 - Y_2) = Y_2 > \frac{1}{2} Y_2$, and $L_0 = 5$ by Lemma 2.1. The 12 legal words of $\mathcal{L}_5(\mathrm{TM})$ are audited in [`scripts/phase42_wildcard_gemini.py`](../../scripts/phase42_wildcard_gemini.py) (`verify_theorem_2`, part 2b) using exact depth-$20$ outward-rounded `Fraction` enclosures: every cylinder $w \in \mathcal{L}_5(\mathrm{TM}) \setminus \{\mathtt{00101}\}$ satisfies $g(a_w) > -\frac{1}{2} Y_2 = g(x_{\min})$ strictly, and every $w \in \mathcal{L}_5(\mathrm{TM}) \setminus \{\mathtt{11010}\}$ satisfies $g(b_w) < +\frac{1}{2} Y_2 = g(x_{\max})$ strictly. Hence $D_\infty(\tau_2; 2) = Y_2$. $\square$

### Corollary 2.4 (Exact self-discrepancy of $\tau_b$ and three-regime phase transition of Mahler's reciprocal $Y_b = 1/X_b$ — `Paper proof` + `Finite certificate` + `External input`)

1. **Prouhet–Thue–Morse constant $\tau_b$:** Taking $(c_0, c_1) = (0, 1)$ ($\Delta = 1$) in Theorem 2.3 gives, for **every** integer $b \ge 2$,
   $$
   D_\infty(\tau_b;\; b) = Y_b = \prod_{j=0}^\infty \bigl(1 - b^{-2^j}\bigr).
   $$
   (Indeed $1 - (1 - Y_b) = Y_b > \frac{1}{b} Y_b$.) By Mahler (1929) (`External input`, proving transcendence of the signed series $Y_b$, from which transcendence of $\tau_b$ follows by the affine relation (2.1); Dekking 1977 gives a separate direct transcendence proof for $\tau_b$), $D_\infty(\tau_b; b) = Y_b$ is **transcendental** for every $b \ge 2$.
2. **Mahler's signed Thue–Morse reciprocal $Y_b = 1/X_b$ (`EA-25`, `GF-32`):**
   - At $b = 2$: by (2.1), $Y_2 = 2 - 4 \tau_2$, so $\{2^n Y_2\} = \{1 - \{2^{n+2} \tau_2\}\}$ for every $n \ge 0$ — the reflection $t \mapsto \{1 - t\}$ of the orbit of $\tau_2$ after dropping two initial shifts. Since dropping finitely many terms preserves weak limits and Lemma 1.1(2) gives reflection invariance, we obtain the **exact transcendental fixed point**
     $$
     D_\infty(Y_2;\; 2) = Y_2 \in [0.350183865439,\; 0.350183865440].
     $$
   - At $b \ge 3$: by (2.1), $Y_b = \frac{b}{b - 1} - b(2\tau_b)$, and since $b^n \cdot \frac{b}{b - 1} \equiv \frac{1}{b - 1} \pmod 1$ for every $n \ge 0$, we have
     $$
     \{b^n Y_b\} = \left\{\frac{1}{b - 1} - \bigl\{b^{n+1}(2\tau_b)\bigr\}\right\} \qquad (n \ge 0),
     $$
     a fixed circle rotation of the reflected orbit of $2\tau_b$ after dropping one shift. By Lemma 1.1(2) and Theorem 2.3 with $\Delta = 2$, $D_\infty(Y_b; b) = D_\infty(2\tau_b; b) = \max(2 Y_b - 1,\, \frac{2}{b} Y_b)$. (Note also that consecutive integer parts in (3.3) below directly yield the ordinary base-$b$ digits $d_n(Y_b) = 1 - 2t_n + bt_n - t_{n+1}$ for $n \ge 1$, recovering `GF-32`'s four-case table for $b \ge 3$ and $d_n(Y_2) = 1 - t_{n+1}$ at $b = 2$.) Comparing $2 Y_b - 1$ against $\frac{2}{b} Y_b$:
     - At $b = 3$: $\frac{2}{3} Y_3 > 2 Y_3 - 1$ (equivalently $Y_3 < \frac{3}{4}$, certified since $Y_3 < (1 - \frac{1}{3})(1 - \frac{1}{9}) = \frac{16}{27} < \frac{3}{4}$), so the **middle Cantor gap wins** (matching the fact proved in `GF-32` that $Y_3$ is base-$3$ simply normal, hence $D_\infty(Y_3; 3) \le 2/3$):
       $$
       D_\infty(Y_3;\; 3) = \frac{2}{3} Y_3 \in [0.390124943776,\; 0.390124943777].
       $$
     - At $b \ge 4$: the signed series $Y_b = \sum_{n=0}^\infty (-1)^{t_n} b^{-n}$ begins $1 - b^{-1} - b^{-2} + b^{-3}$, and the remaining tail has absolute value strictly less than $\sum_{n=4}^\infty b^{-n} = \frac{1}{b^3(b - 1)} < b^{-3}$. Hence $Y_b > 1 - \frac{1}{b} - \frac{1}{b^2} \ge \frac{11}{16} > \frac{2}{3} \ge \frac{b}{2(b - 1)}$, which is equivalent to $2 Y_b - 1 > \frac{2}{b} Y_b$, so the **outer gap wins** (matching simple nonnormality of $Y_b$ for $b \ge 4$):
       $$
       D_\infty(Y_b;\; b) = 2 Y_b - 1 \qquad (b \ge 4), \qquad D_\infty(Y_4;\; 4) \in [0.400735461758,\; 0.400735461759].
       $$

> **Comparison with `GF-32` / `EA-25` and minor documentation observation.** Corollary 2.4 collapses `GF-32`'s brackets $[1/4, 14/15]$ ($b = 2$), $[2/9, 23/27]$ ($b = 3$, via Theorem A5.7), and $[2/b^2, 1 - 4/(15b^2)]$ ($b \ge 4$) to exact transcendental closed forms across every radix $b \ge 2$. Note also a minor documentation omission spotted during verification: in [`docs/atlas/expansions.toml`](../../docs/atlas/expansions.toml) (`EA-25`), the summary line writes `2/b² ≤ D⁻` without reproducing `GF-32`'s explicit $b = 2$ exception (`D⁻(Y_2; 2) ≥ 1/4`); at $b = 2$, $2/b^2 = 1/2 > Y_2 \approx 0.35018 = D_\infty(Y_2; 2)$. (We report this here for Stage 2 cleanup without modifying `docs/atlas/expansions.toml`.)

---

## 3. The Fermat-Order Rational-Scaling Dichotomy, Mixed Denominators, and Zero-Dimension Extremal Range

What happens when we divide the single fixed Mahler–Thue–Morse constant $Y_b = 1/X_b$ (or $\tau_b$) by an integer $d \ge 1$ with $\gcd(b, d) = 1$? Unlike lacunary theta series (where rational scaling always produces a finite atomic measure on $\frac{1}{d}\mathbb{Z}/\mathbb{Z}$), dividing the dense automatic constant $Y_b$ by $d$ undergoes a razor-sharp **arithmetic phase transition** controlled by the multiplicative orders $\mathrm{ord}_p(b)$ of prime factors $p \mid d$.

Define for $n \ge 0$ and $k \ge 0$ the signed Thue–Morse polynomials and Fermat-type products:
$$
T_n(x) := \sum_{j=0}^{n-1} (-1)^{t_j} x^{n - 1 - j}, \qquad D_k(x) := \prod_{j=0}^{k-1} \bigl(x^{2^j} - 1\bigr) \quad (D_0(x) = 1).
$$
Grouping consecutive pairs $j = 2i, 2i + 1$ (using $t_{2i} = t_i$, $t_{2i+1} = 1 - t_i$, so $(-1)^{t_{2i}} x + (-1)^{t_{2i+1}} = (x - 1)(-1)^{t_i}$) yields the first two identities in (3.1), and iterating on $n = 2^k$ gives the third; grouping into dyadic $2^K$-blocks $2^K i + r$ (using $t_{2^K i + r} = t_i \oplus t_r$ for $0 \le r < 2^K$) yields (3.2) (verified in `scripts/phase42_wildcard_gemini.py`, part 3a):
$$
T_{2n}(x) = (x - 1) T_n(x^2), \qquad T_{2n+1}(x) = x(x - 1) T_n(x^2) + (-1)^{t_n}, \qquad T_{2^k}(x) = D_k(x), \tag{3.1}
$$
and for every $K \ge 0$, $q \ge 0$, and $0 \le j < 2^K$:
$$
T_{2^K q + j}(x) = x^j D_K(x) T_q(x^{2^K}) + (-1)^{t_q} T_j(x). \tag{3.2}
$$
Furthermore, for every $n \ge 1$, write $b^{n-1} Y_b = T_n(b) + Z_n(b)$ with $Z_n(b) := \sum_{k=0}^\infty (-1)^{t_{n+k}} b^{-(k+1)}$. Its leading term $(-1)^{t_n} b^{-1}$ strictly dominates the remaining tail $\bigl|\sum_{k=1}^\infty (-1)^{t_{n+k}} b^{-(k+1)}\bigr| < \sum_{k=1}^\infty b^{-(k+1)} = \frac{1}{b(b - 1)} \le b^{-1}$, where the inequality is strict even at $b = 2$ because $\mathbf{t}$ has no eventually constant tail. Hence $Z_n(b) \in (0, 1)$ when $t_n = 0$ and $Z_n(b) \in (-1, 0)$ when $t_n = 1$, giving $\lfloor b^{n-1} Y_b \rfloor = T_n(b) - t_n$ for every $n \ge 1$. (Differencing consecutive integer parts gives the ordinary base-$b$ digits $d_n(Y_b) = (T_{n+1}(b) - t_{n+1}) - b(T_n(b) - t_n) = 1 - 2t_n + bt_n - t_{n+1}$ for $n \ge 1$, recovering `GF-32`'s four-case table for $b \ge 3$ and $d_n(Y_2) = 1 - t_{n+1}$ at $b = 2$.) Setting $r_n := (T_n(b) - t_n) \bmod d \in \{0, 1, \dots, d - 1\}$ for all $n \ge 0$ (so $r_0 = 0$ by the modular formula), we obtain for every $n \ge 1$ the **exact zero-error decomposition**:
$$
\left\{b^{n-1} \frac{Y_b}{d}\right\} = \frac{r_n + \{b^{n-1} Y_b\}}{d}, \qquad r_n := \bigl(T_n(b) - t_n\bigr) \bmod d \in \{0, 1, \dots, d - 1\}. \tag{3.3}
$$
Similarly, setting $S_n(b) := \sum_{i=0}^{n-1} t_i b^{n-1-i} = \lfloor b^n \tau_b \rfloor$, adding $T_n(b) + 2 S_n(b) = \sum_{j=0}^{n-1} b^{n-1-j} = \frac{b^n - 1}{b - 1}$ gives
$$
\left\{b^n \frac{\tau_b}{d}\right\} = \frac{\bigl(S_n(b) \bmod d\bigr) + \{b^n \tau_b\}}{d}, \qquad 2(b - 1) S_n(b) = (b^n - 1) - (b - 1) T_n(b). \tag{3.4}
$$

**Definition (Dyadic-order primes).** Fix an integer radix $b \ge 2$. A prime $p \nmid b$ is called a **dyadic-order prime for $b$** if $\mathrm{ord}_p(b)$ is a power of $2$ (equivalently, $p \mid b^{2^r} - 1$ for some $r \ge 0$). For $b = 2$, the dyadic-order primes are precisely the odd prime factors of the Fermat numbers $F_r = 2^{2^r} + 1$ ($r \ge 0$): $3, 5, 17, 257, 641, 65537, \dots$. Note that whenever $p \mid 2(b - 1)$ with $p \nmid b$, $p$ is automatically a dyadic-order prime for $b$ (since $b \equiv 1 \pmod p$ has order $1 = 2^0$); in particular, when $b$ is odd, $p = 2$ is a dyadic-order prime for $b$.

### Theorem 3.1 (Part A: Non-dyadic-order Universal Commutator Equidistribution — `Paper proof` + `Finite certificate`)

Let $b \ge 2$ and $d \ge 1$ satisfy $\gcd(b, d) = 1$, and assume **no** prime factor $p \mid d$ is a dyadic-order prime for $b$. (In particular, $d$ is odd and $\gcd(b^{2^j} - 1, d) = 1$ for every $j \ge 0$.) Then:

1. The empirical orbit measures of $\{b^n (Y_b / d)\}$ and $\{b^n (\tau_b / d)\}$ converge weakly to the **exact $d$-fold uniform tilings**
   $$
   \nu_{Y_b}^{(d)} := \frac{1}{d} \sum_{u=0}^{d-1} (T_{u, d})_* \nu_{Y_b}, \qquad \nu_{\tau_b}^{(d)} := \frac{1}{d} \sum_{u=0}^{d-1} (T_{u, d})_* \nu_{\tau_b}, \qquad T_{u, d}(z) := \frac{u + z}{d}.
   $$
2. Their exact limiting base-$b$ extreme discrepancies are
   $$
   D_\infty\!\left(\frac{Y_b}{d};\; b\right) = \frac{D_\infty(Y_b; b)}{d}, \qquad D_\infty\!\left(\frac{\tau_b}{d};\; b\right) = \frac{Y_b}{d},
   $$
   and more generally, for every $1 \le a \le b - 1$ with $\gcd(a, d) = 1$,
   $$
   D_\infty\!\left(\frac{a}{d}\tau_b;\; b\right) = \frac{1}{d} \max\!\left(1 - a(1 - Y_b),\;\; \frac{a}{b} Y_b\right).
   $$
3. At $b = 2$, BOTH $Y_2 / d$ and $\tau_2 / d$ are **unconditionally binary simply normal** ($f_0 = f_1 = \frac{1}{2}$) for every odd $d$ divisible by no Fermat-number prime (e.g., $d = 7, 11, 13, 19, 23, 29, 31, 49, 77, \dots$).

**Proof.** If $d = 1$, all three claims reduce immediately to Theorem 2.3 and Corollary 2.4 (together with binary simple normality of $\tau_2$ and $Y_2$). Assume henceforth that $d > 1$.

Consider the squaring orbit $b, b^2, b^4, \dots \pmod d$ in the finite group $(\mathbb{Z}/d\mathbb{Z})^\times$. It is eventually periodic: there exist a minimal preperiod $r \ge 0$ and a pure cycle $c_0, c_1, \dots, c_{m-1} \in (\mathbb{Z}/d\mathbb{Z})^\times$ ($m \ge 1$) with $c_0 \equiv b^{2^r} \pmod d$ and $c_{j+1} \equiv c_j^2 \pmod d$ (indices modulo $m$). Let $s := \mathrm{ord}_d(c_0)$. Because $c_0^{2^m} \equiv c_0 \pmod d$, we have $c_0^{2^m - 1} \equiv 1 \pmod d$, so $s \mid 2^m - 1$ is **odd**. Furthermore, the hypothesis that no prime $p \mid d$ is a dyadic-order prime for $b$ holds **if and only if** $\gcd(c_j - 1, d) = 1$ for every $0 \le j < m$ (if $p \mid c_j - 1$ then $b^{2^{r+j}} \equiv 1 \pmod p$, so $\mathrm{ord}_p(b) \mid 2^{r+j}$); since $d > 1$, this also excludes $c_0 \equiv 1 \pmod d$, forcing $s \ge 3$ and $d$ odd. (By contrast, an even coprime denominator $d$ forces odd $b$ and includes the dyadic-order prime $2$; e.g. for $(b, d) = (3, 2)$ the squaring cycle is $(1)$, so $c_0 - 1 = 0$ collapses the residue under $F_0$, and mixed denominators likewise fall outside the full residue-ring group argument and are treated in Theorem 3.3.)

Define the finite state space $V := (\mathbb{Z}/d\mathbb{Z})^m \times \{0, 1\} \times (\mathbb{Z}/s\mathbb{Z})$, and for $n \ge 0$ put
$$
v(n) := \bigl(\vec{y}(n),\; t_n,\; n \bmod s\bigr) \in V, \qquad \vec{y}(n) := \bigl(T_n(c_0), \dots, T_n(c_{m-1})\bigr) \bmod d.
$$
By (3.1), $v(2n) = F_0(v(n))$ and $v(2n + 1) = F_1(v(n))$, where $F_0, F_1 : V \to V$ are given by
$$
F_0(\vec{y}, t, \kappa) = \bigl(A_0 \vec{y},\; t,\; 2\kappa \bmod s\bigr), \qquad F_1(\vec{y}, t, \kappa) = \bigl(D_c A_0 \vec{y} + (-1)^t \mathbf{1},\; 1 - t,\; 2\kappa + 1 \bmod s\bigr),
$$
with $(A_0 \vec{y})_j := (c_j - 1) y_{j+1 \bmod m}$, $D_c := \mathrm{diag}(c_0, \dots, c_{m-1})$, and $\mathbf{1} := (1, \dots, 1)^\top$.

**Step 1 (Bijectivity, irreducibility, aperiodicity, and power-saving convergence).** Because each $c_j$ and $c_j - 1$ is a unit modulo $d$ and $2$ is a unit modulo odd $s$, both $F_0$ and $F_1$ are **bijections** on the finite set $V$. Let $G := \langle F_0, F_1 \rangle \le \mathrm{Sym}(V)$ and let $O := G \cdot v_0$ be the reachable orbit of $v_0 := v(0) = (\mathbf{0}, 0, 0)$. Since $G$ is a finite group of bijections, $O$ is closed under $F_0^{\pm 1}$ and $F_1^{\pm 1}$, so the directed Schreier graph of $(F_0, F_1)$ on $O$ is strongly connected and $2$-regular (in-degree and out-degree $2$ at every vertex). Hence the Markov operator $P := \frac{1}{2}(M_{F_0} + M_{F_1})$ on $\mathbb{C}^O$ is irreducible and doubly stochastic (unique stationary measure $\mathrm{Unif}(O)$). Moreover, $F_0(v_0) = v_0$ is a **self-loop**, so $P$ is aperiodic.

By Perron–Frobenius, the nontrivial spectral radius $\rho_{\mathrm{nt}}$ of $P$ on the mean-zero subspace $\{f : O \to \mathbb{R} : \sum_{v \in O} f(v) = 0\}$ satisfies $\rho_{\mathrm{nt}} < 1$. Choose $\rho \in (\max(\frac{1}{2}, \rho_{\mathrm{nt}}), 1)$; since $\rho > \rho_{\mathrm{nt}}$ absorbs any polynomial Jordan-block factors, there exists $C > 0$ such that $\|(P^k f)\|_\infty \le C \|f\|_\infty \rho^k$ for every $k \ge 0$ and every mean-zero $f : O \to \mathbb{R}$. Because $F_0(v_0) = v_0$, any $n \ge 0$ with binary expansion $\sum_{i=0}^\ell b_i 2^i$ satisfies $v(n) = F_{b_0} \cdots F_{b_\ell}(v_0)$, so on any dyadic interval $I = [m_0 2^k, (m_0 + 1) 2^k)$, $\sum_{q \in I} f(v(q)) = 2^k (P^k f)(v(m_0))$. Partitioning $[0, Q)$ into at most $\lfloor \log_2 Q \rfloor + 1$ dyadic intervals of distinct lengths $2^{k_j}$ and using $2\rho > 1$ (avoiding any logarithmic case) gives
$$
\left|\frac{1}{Q} \sum_{q=0}^{Q-1} f(v(q))\right| \le \frac{C \|f\|_\infty}{Q} \sum_{k=0}^{\lfloor \log_2 Q \rfloor} (2\rho)^k = O_{b, d}\!\left(Q^{-\eta} \|f\|_\infty\right) \qquad (\eta := -\log_2 \rho > 0).
$$
Thus the empirical measure of $v(q)$ ($0 \le q < Q$) converges to $\mathrm{Unif}(O)$ at power-saving rate $O(Q^{-\eta})$ along all $Q \to \infty$.

**Step 2 (The Universal Commutator Identity).** Define $H := F_1 F_0^{-1} \in G$ and $H_1 := F_0 H F_0^{-1} \in G$. Directly:
- $H(\vec{y}, t, \kappa) = \bigl(D_c \vec{y} + (-1)^t \mathbf{1},\; 1 - t,\; \kappa + 1\bigr)$ and $H^{-1}(\vec{y}, t, \kappa) = \bigl(D_c^{-1}(\vec{y} + (-1)^t \mathbf{1}),\; 1 - t,\; \kappa - 1\bigr)$.
- Since $(A_0 D_c A_0^{-1} \vec{y})_j = c_{j+1} y_j = c_j^2 y_j$ and $(A_0 \mathbf{1})_j = c_j - 1$, we have $A_0 D_c A_0^{-1} = D_c^2$ and $A_0 \mathbf{1} = (D_c - I)\mathbf{1}$. Hence
  $$
  H_1(\vec{y}, t, \kappa) = \bigl(D_c^2 \vec{y} + (-1)^t (D_c - I)\mathbf{1},\; 1 - t,\; \kappa + 2\bigr),
  $$
  $$
  H_1^{-1}(\vec{y}, t, \kappa) = \bigl(D_c^{-2}(\vec{y} + (-1)^t (D_c - I)\mathbf{1}),\; 1 - t,\; \kappa - 2\bigr).
  $$
Now evaluate the group commutator $C := H H_1 H^{-1} H_1^{-1} \in G$ on $(\vec{y}, t, \kappa)$, writing $\varepsilon := (-1)^t$:
1. $H_1^{-1}(\vec{y}, t, \kappa) = \bigl(D_c^{-2}\vec{y} + \varepsilon(D_c^{-1} - D_c^{-2})\mathbf{1},\; 1 - t,\; \kappa - 2\bigr)$;
2. $H^{-1} H_1^{-1}(\vec{y}, t, \kappa) = \bigl(D_c^{-3}\vec{y} + \varepsilon(-D_c^{-1} + D_c^{-2} - D_c^{-3})\mathbf{1},\; t,\; \kappa - 3\bigr)$;
3. $H_1 H^{-1} H_1^{-1}(\vec{y}, t, \kappa) = \bigl(D_c^{-1}\vec{y} + \varepsilon(-D_c + I - D_c^{-1} + D_c - I)\mathbf{1},\; 1 - t,\; \kappa - 1\bigr) = \bigl(D_c^{-1}\vec{y} - \varepsilon D_c^{-1}\mathbf{1},\; 1 - t,\; \kappa - 1\bigr)$;
4. $C(\vec{y}, t, \kappa) = H H_1 H^{-1} H_1^{-1}(\vec{y}, t, \kappa) = \bigl(\vec{y} - 2\varepsilon \mathbf{1},\; t,\; \kappa\bigr)$.

Because $C \in G$ preserves $O$ and fixes $(t, \kappa)$, and because $d$ is **odd** ($\gcd(2, d) = 1$), the cyclic subgroup $\langle C \rangle$ partitions every nonempty fiber of $O$ over fixed $(t, \kappa)$ into orbits of size $d$ on which every individual coordinate $y_j$ ($0 \le j < m$) takes each value in $\mathbb{Z}/d\mathbb{Z}$ **equally often**. Moreover, $F_1$ is a bijection on $O$ exchanging $\{t = 0\} \cap O$ and $\{t = 1\} \cap O$, so $\mathbb{P}_{\mathrm{Unif}(O)}(t = 0) = \mathbb{P}_{\mathrm{Unif}(O)}(t = 1) = \frac{1}{2}$. Therefore, under $\mathrm{Unif}(O)$, the conditional distribution of $y_0 = T_q(c_0) \bmod d$ given $(t_q, \kappa(q))$ is **identically $\mathrm{Unif}(\mathbb{Z}/d\mathbb{Z})$**.

**Step 3 ($2^K$-block isolation and exact $d$-fold uniform tiling).** Fix any word length $L \ge 1$, any legal word $w \in \mathcal{L}_L(\mathrm{TM})$, and any residue $u \in \mathbb{Z}/d\mathbb{Z}$. Choose any integer $K \ge r$ with $K \equiv r \pmod m$ and $2^K > L$, so $b^{2^K} \equiv c_0 \pmod d$. Write $n = 2^K q + j$ ($0 \le j < 2^K$). By (3.2),
$$
T_{2^K q + j}(b) \equiv b^j D_K(b)\, T_q(c_0) + (-1)^{t_q} T_j(b) \pmod d,
$$
and by (3.4) (using $\gcd(2(b-1), d) = 1$ since no prime $p \mid d$ has dyadic order),
$$
S_{2^K q + j}(b) \equiv \bigl(2(b - 1)\bigr)^{-1}\Bigl(b^j c_0^{\kappa(q)} - 1 - (b - 1)\bigl(b^j D_K(b)\, T_q(c_0) + (-1)^{t_q} T_j(b)\bigr)\Bigr) \pmod d.
$$
For every fixed $j \in \{0, \dots, 2^K - L\}$, $t_q \in \{0, 1\}$, and $\kappa(q) \in \mathbb{Z}/s\mathbb{Z}$:
- both $r_{2^K q + j} = (T_{2^K q + j}(b) - t_{2^K q + j}) \bmod d$ and $S_{2^K q + j}(b) \bmod d$ are **invertible affine functions** of $T_q(c_0) \bmod d$ (their leading coefficients $b^j D_K(b)$ and $-2^{-1} b^j D_K(b)$ are units modulo $d$);
- the $L$-word $(t_{2^K q + j + i})_{0 \le i < L} = (t_q \oplus t_{j+i})_{0 \le i < L}$ depends **only** on $j$ and $t_q$ (no block boundary is crossed since $j + L - 1 < 2^K$).

By Steps 1 and 2, for every $0 \le j \le 2^K - L$,
$$
\lim_{Q \to \infty} \frac{1}{Q} \sum_{q=0}^{Q-1} \mathbf{1}\bigl\{r_{2^K q + j} = u,\; t_{2^K q + j .. 2^K q + j + L - 1} = w\bigr\} = \frac{1}{d} \cdot \frac{1}{2}\Bigl(\mathbf{1}\{t_{j..j+L-1} = w\} + \mathbf{1}\{\overline{t}_{j..j+L-1} = w\}\Bigr).
$$
For a fixed $K$, write any $N \ge 1$ as $N = 2^K Q + R$ ($0 \le R < 2^K$). Discarding the final incomplete block of length $R < 2^K$ perturbs the empirical average by at most $2^K / N \to 0$ as $N \to \infty$, while the $L - 1$ boundary phases $j > 2^K - L$ contribute at most $\frac{L - 1}{2^K}$. Letting $N \to \infty$ first (for fixed $K$), then letting $K \to \infty$ along $K \equiv r \pmod m$ and invoking unique ergodicity of $(X_{\mathrm{TM}}, S, \mu_{\mathrm{TM}})$ proves
$$
\lim_{N \to \infty} \frac{1}{N} \sum_{n=1}^{N} \mathbf{1}\bigl\{r_n = u,\; t_{n..n+L-1} = w\bigr\} = \frac{1}{d} \mu_{\mathrm{TM}}([w]),
$$
and the identical limit holds with $S_n(b) \bmod d$ (and with $a S_n(b) \bmod d$ for any $1 \le a \le b - 1$ with $\gcd(a, d) = 1$, where $\{b^n (a\tau_b / d)\} = ((a S_n(b) \bmod d) + a \pi(S^n \mathbf{t})) / d$ with local variable $a \pi(S^n \mathbf{t}) \in (0, 1)$). On $X_{\mathrm{TM}}$, $\{b^n \tau_b\} = \pi(S^n \mathbf{t})$ is continuous everywhere, and the signed tail $\{b^{n-1} Y_b\}$ in (3.3) is continuous on each first-bit cylinder $[\mathtt{0}]$ and $[\mathtt{1}]$ (since the sign of $Z_n(b)$ is fixed on each cylinder, giving $\{b^{n-1} Y_b\} = Z_n(b)$ on $[\mathtt{0}]$ and $1 + Z_n(b)$ on $[\mathtt{1}]$). Pushing forward the joint weak limit on $(\mathbb{Z}/d\mathbb{Z}) \times X_{\mathrm{TM}}$ via (3.3)–(3.4) proves claim (1).

**Step 4 (Exact tiled discrepancy and binary simple normality).** For any atomless probability measure $\nu$ on $[0, 1)$ with CDF $F$ and excess $g(z) = F(z) - z$, the $d$-fold uniform tiling $\nu^{(d)}$ has CDF $F^{(d)}((u + z)/d) = (u + F(z))/d$ for $u \in \{0, \dots, d-1\}$, $z \in [0, 1)$, so
$$
g^{(d)}\!\left(\frac{u + z}{d}\right) = \frac{F(z) - z}{d} = \frac{g(z)}{d}.
$$
Hence $D(\nu^{(d)}) = \frac{1}{d} D(\nu)$, proving (2) by Theorem 2.3 and Corollary 2.4. Finally, at $b = 2$, $d = 2k + 1$ is odd, so $\frac{1}{2} = \frac{k + 1/2}{d}$. Both $\nu_{Y_2}$ and $\nu_{\tau_2}$ are invariant under $z \mapsto 1 - z$ and atomless, so $F(1/2) = \frac{1}{2}$, giving
$$
f_0\!\left(\frac{Y_2}{d};\; 2\right) = F_{Y_2}^{(d)}\!\left(\frac{1}{2}\right) = \frac{k + 1/2}{2k + 1} = \frac{1}{2},
$$
and identically for $\tau_2 / d$, proving (3). $\square$

### Theorem 3.2 (Part B: Dyadic-Order Exact Product Cancellation — `Paper proof` + `Finite certificate`)

Let $b \ge 2$ and $d \ge 1$ with $\gcd(b, d) = 1$. Then $d \mid D_k(b) = \prod_{j=0}^{k-1} (b^{2^j} - 1)$ for some $k \ge 1$ **if and only if** every prime factor $p \mid d$ is a dyadic-order prime for $b$. Whenever $d \mid D_k(b)$, write $B := b^{2^k}$ and $m := D_k(b) / d \in \mathbb{Z}_{\ge 1}$ (note $1 \le m < b^{2^k - 1} = B / b \le B / 2 < B - 1$); then:

1. **Exact zero-carry $2^k$-block cancellation and atomless limit existence:**
   $$
   b^{2^k - 1} \frac{Y_b}{d} = m \cdot Y_B = \sum_{n=0}^\infty (-1)^{t_n} m \cdot B^{-n}. \tag{3.5}
   $$
   For every $n \ge 1$, the ordinary base-$B$ digits of $m Y_B$ are $d_n(m Y_B) = m(1 - 2t_n) + B t_n - t_{n+1} \in \{0, \dots, B - 1\}$, so the base-$b$ digits of $Y_b / d$ (after $2^k - 1$ shifts) form a zero-padded $2^k$-block coding of $(t_n, t_{n+1})$. Moreover, the base-$b$ empirical orbit measures of $Y_b / d$ converge weakly to the atomless probability measure $\nu_{Y_b / d} := \frac{1}{2^k} \sum_{r=0}^{2^k - 1} (M_{m b^r})_* \nu_{Y_B}$ (where $M_c(z) := \{c z\}$), so $D_\infty(Y_b / d; b)$ exists.
2. **Convergence of discrepancy to $1$ along $d = D_k(b)$:** Setting $d = D_k(b)$ ($m = 1$) yields $D_\infty(Y_b / D_k(b); b) = D_\infty(Y_{b^{2^k}}; b)$, and for every $1 \le s < 2^k$,
   $$
   D_\infty\!\left(\frac{Y_b}{D_k(b)};\; b\right) \ge 1 - \frac{s}{2^k} - \frac{2 b^{-(s+1)}}{1 - b^{-2^k}}.
   $$
   In particular, taking $s = k$ at $b = 2$ gives $D_\infty(Y_2 / D_k(2); 2) > 1 - \frac{k + 2}{2^k} \to 1$ as $k \to \infty$ (and similarly $D_\infty(Y_b / D_k(b); b) \to 1$ for every $b \ge 2$).
3. **Exact half-discrepancy limit along $d = 2^{2^k} - 1$ at $b = 2$:**
   $$
   \lim_{k \to \infty} D_\infty\!\left(\frac{Y_2}{2^{2^k} - 1};\; 2\right) = \frac{1}{2}.
   $$
4. **Certified binary simple nonnormality of $\tau_2 / d$ at eight Fermat-order denominators (`Finite certificate`):** For each listed Fermat-order denominator $d \mid D_k(2)$, the carry remainder of $\tau_2 / d$ depends only on $j = n \bmod 2^k$ and the block bit $t_{\lfloor n/2^k \rfloor}$ and returns to $0$ over the first two $2^k$-blocks ($t_q = 0$ and $t_q = 1$, each occurring with exact limiting frequency $\frac{1}{2}$). Exact long division on those two block types certifies the non-uniform limiting binary $1$-frequencies:
   | $d$ | $3$ | $5$ | $15$ | $17$ | $51$ | $85$ | $255$ | $257$ |
   |---|---|---|---|---|---|---|---|---|
   | $f_1(\tau_2 / d;\; 2)$ | $3/8$ | $7/16$ | $5/16$ | $3/8$ | $5/16$ | $11/32$ | $9/32$ | $25/64$ |

   In particular, $\tau_2 / d$ fails binary simple normality at every one of these eight certified Fermat-order denominators, in stark contrast to Theorem 3.1(3). (The resulting digit sequence follows the aperiodic Thue–Morse block types $t_q$ and need not have period $2^{k+1}$.)

**Proof.** *Equivalence:* Note that doubling the exponent need not lift odd-prime valuations in a single factor $b^{2^j} - 1$ (for instance, at $b = 4, p = 3$, $v_3(4^{2^j} - 1) = 1$ for every $j \ge 0$). Instead, if $p \mid d$ is a dyadic-order prime for $b$, pick $r_p \ge 0$ with $p \mid b^{2^{r_p}} - 1$. Because $b^{2^{r_p}} - 1 \mid b^{2^j} - 1$ for every $j \ge r_p$, the prime $p$ divides every subsequent factor of $D_k(b) = \prod_{j=0}^{k-1}(b^{2^j} - 1)$, giving
$$
v_p\bigl(D_k(b)\bigr) = \sum_{j=0}^{k-1} v_p\bigl(b^{2^j} - 1\bigr) \ge k - r_p \qquad (k \ge r_p).
$$
This bound holds uniformly for all dyadic-order primes $p$ (including $p = 2$ when $b$ is odd, where $r_2 = 0$). Taking $k := \max(\{1\} \cup \{r_p + v_p(d) : p \mid d\})$ therefore gives $v_p(D_k(b)) \ge v_p(d)$ for every $p \mid d$, hence $d \mid D_k(b)$. Conversely, if $p \mid D_k(b)$, then $p \mid b^{2^j} - 1$ for some $j < k$, so $\mathrm{ord}_p(b) \mid 2^j$.

*(1)* Factoring out the first $k$ terms of $Y_b = \prod_{j=0}^\infty (1 - b^{-2^j})$:
$$
Y_b = \left(\prod_{j=0}^{k-1} \frac{b^{2^j} - 1}{b^{2^j}}\right) \prod_{j=k}^\infty \bigl(1 - b^{-2^j}\bigr) = \frac{D_k(b)}{b^{2^k - 1}} \, Y_B.
$$
Multiplying by $b^{2^k - 1} / d$ gives (3.5). Put $B := b^{2^k} \ge 4$. Since $1 \le m \le D_k(b) < b^{2^k - 1} = B / b \le B / 2 < B - 1$, for every $n \ge 1$ the signed tail $m Z_n(B) = \sum_{i=0}^\infty (-1)^{t_{n+i}} m B^{-(i+1)}$ has magnitude strictly less than $\frac{m}{B - 1} < 1$ and sign $(-1)^{t_n}$ (its leading term $m/B$ strictly dominates the remainder $< \frac{m}{B(B-1)}$). Hence $\lfloor B^{n-1}(m Y_B) \rfloor = m T_n(B) - t_n$, and differencing consecutive integer parts gives the ordinary base-$B$ digits
$$
d_n(m Y_B) = \bigl(m T_{n+1}(B) - t_{n+1}\bigr) - B\bigl(m T_n(B) - t_n\bigr) = m(1 - 2t_n) + B t_n - t_{n+1} \in \{0, \dots, B - 1\} \qquad (n \ge 1).
$$
Expanding each base-$B$ digit into its zero-padded $2^k$-digit base-$b$ block realizes the digits of $b^{2^k - 1} Y_b / d$ as a $2^k$-block coding of $(t_n, t_{n+1})$ (verified on concrete tuples in `verify_theorem_3`, part 3c). Moreover, after discarding $2^k - 1$ initial shifts, the base-$b$ orbit $\{b^{2^k n + r}(m Y_B)\}$ splits into the $2^k$ phase subsequences $M_{m b^r}(\{B^n Y_B\})$ ($0 \le r < 2^k$). Since $\{B^n Y_B\}$ converges weakly to the atomless measure $\nu_{Y_B}$ (Theorem 1.2 / Corollary 2.4 in radix $B$) and each $M_{m b^r} : \mathbb{T} \to \mathbb{T}$ is continuous with finite-to-one preimages, each pushforward $(M_{m b^r})_* \nu_{Y_B}$ is atomless; averaging over $0 \le r < 2^k$ proves weak convergence of $\{b^n (Y_b / d)\}$ to the atomless probability measure $\nu_{Y_b / d}$, and hence existence of $D_\infty(Y_b / d; b)$ by Lemma 1.1.

*(2)* At $d = D_k(b)$ ($m = 1$), $b^{2^k - 1} Y_b / D_k(b) = Y_{b^{2^k}} = \sum_{n=0}^\infty (-1)^{t_n} b^{-2^k n}$. Put $M := 2^k$. Within each $M$-digit block $n$, for shifts $r = 0, 1, \dots, M - 1 - s$ ($M - s$ shifts out of $M$), the signs $(-1)^{t_{n+i}}$ are mixed, so the geometric tail inequality is strict:
$$
\left\|\{b^{Mn + r} Y_{b^M}\}\right\|_{\mathbb{R}/\mathbb{Z}} < \sum_{i=1}^\infty b^{-(iM - r)} = \frac{b^{-(M - r)}}{1 - b^{-M}} \le \frac{b^{-(s+1)}}{1 - b^{-M}} =: \varepsilon.
$$
Because $s \ge 1$, $k \ge 1$, and $b \ge 2$, we have $2\varepsilon \le \frac{2 \cdot 2^{-2}}{1 - 2^{-2}} = \frac{2}{3} < 1$, so $(-\varepsilon, \varepsilon) \subset \mathbb{T}$ is a proper open circle arc of length $2\varepsilon$ receiving limiting mass at least $\frac{M - s}{M} = 1 - \frac{s}{2^k}$. By Lemma 1.1(2), $D_\infty(Y_b / D_k(b); b) \ge 1 - \frac{s}{2^k} - 2\varepsilon$. Taking $s = k$ at $b = 2$ gives $1 - \frac{k}{2^k} - \frac{2^{-k}}{1 - 2^{-2^k}} > 1 - \frac{k + 2}{2^k}$ (checked explicitly for $2 \le k \le 8$ in part 3d, and immediate for $k \ge 3$ since $1 - 2^{-2^k} > \frac{1}{2}$).

*(3)* Fix $k \ge 2$, put $M := 2^k \ge 4$ and $d := 2^M - 1$. Since $D_{k+1}(2) = D_k(2)(2^M - 1)$, equation (3.5) at level $k + 1$ gives
$$
2^{2M - 1} \frac{Y_2}{2^M - 1} = D_k(2)\, Y_{2^{2M}} = \sum_{n=0}^\infty (-1)^{t_n} D_k(2)\, 2^{-2Mn}.
$$
By part (1) at level $k + 1$, the base-$2$ empirical orbit measures of $Y_2 / (2^M - 1)$ converge weakly to the atomless probability measure $\nu_k := \frac{1}{2M} \sum_{r=0}^{2M - 1} (M_{2^r D_k(2)})_* \nu_{Y_{2^{2M}}}$ on $[0, 1)$, so $D_\infty(Y_2 / (2^M - 1); 2) = D(\nu_k)$ exists by Lemma 1.1. Let $F_k(t) := \nu_k([0, t))$ and $g_k(t) := F_k(t) - t$.

Notice from part (1) at level $k$ that $D_k(2) = 2^{M - 1} Y_2 / Y_{2^M}$, where $1 - 2 \cdot 2^{-M} < Y_{2^M} < 1$ (so $Y_{2^M} > \frac{7}{8}$ and $0 < Y_{2^M}^{-1} - 1 < 4 \cdot 2^{-M}$ for $k \ge 2$), and $D_k(2) \le 2^{M - 2}$ for all $k \ge 1$. Within each $2M$-bit block $n$, write $j := 2M - r \in \{1, 2, \dots, 2M\}$; then the fractional part at shift $2Mn + r$ is $x_{n, j} := \{S_{n, j}\}$, where
$$
S_{n, j} := \sum_{i=1}^\infty (-1)^{t_{n+i}} D_k(2)\, 2^{-((i-1)2M + j)}.
$$
The tail ($i \ge 2$) of $S_{n, j}$ has magnitude strictly bounded by $D_k(2) \frac{2^{-(2M+j)}}{1 - 2^{-2M}} < 2^{M - 2} \cdot 2 \cdot 2^{-(2M+j)} = 2^{-(M + j + 1)} < 2^{-j} \le D_k(2) 2^{-j}$, so the leading term $(-1)^{t_{n+1}} D_k(2) 2^{-j}$ strictly determines the sign of $S_{n, j}$. Split the $2M$ phases into two halves (each of total mass $\frac{1}{2}$), writing $\nu_k = \frac{1}{2} \nu_k^{\mathrm{bdry}} + \frac{1}{2} \nu_k^{\mathrm{TM}}$ with CDFs $F_k^{\mathrm{bdry}}$ and $F_k^{\mathrm{TM}}$:

- *Boundary half ($j \in \{M + 1, \dots, 2M\}$):* For every $j \ge M + 1$ and $k \ge 2$,
  $$
  0 < |S_{n, j}| < D_k(2) 2^{-(M + 1)} + 2^{-(2M + 2)} = \frac{Y_2}{4 Y_{2^M}} + 2^{-(2M + 2)} < \frac{1}{2} Y_2 = x_{\min},
  $$
  since $Y_{2^M} > \frac{7}{8}$ gives $\frac{Y_2}{4 Y_{2^M}} < \frac{2}{7} Y_2$ and $2^{-(2M+2)} \le 2^{-10} < \frac{3}{14} Y_2$ (as $Y_2 > \frac{1}{3}$; certified in part 3e). Because $S_{n, j}$ has sign $(-1)^{t_{n+1}}$, every phase $j > M$ with $t_{n+1} = 0$ (exact frequency $\frac{1}{2}$) lands in $(0, x_{\min})$, and every phase $j > M$ with $t_{n+1} = 1$ (exact frequency $\frac{1}{2}$) lands in $(1 - x_{\min}, 1) = (x_{\max}, 1)$. In particular, $F_k^{\mathrm{bdry}}(t) = \frac{1}{2}$ identically on $[x_{\min}, x_{\max}]$. Moreover, for all $M - k + 1$ phases $j \in \{M + k, \dots, 2M\}$, using $D_k(2) \le 2^{M - 2}$,
  $$
  |S_{n, j}| < 2^{M - 2} 2^{-(M + k)} + 2^{-(2M + k + 1)} = 2^{-(k + 2)} + 2^{-(2M + k + 1)} < 2^{-k},
  $$
  so those phases land in $(0, 2^{-k})$ when $t_{n+1} = 0$ and in $(1 - 2^{-k}, 1)$ when $t_{n+1} = 1$. Hence
  $$
  g_k(2^{-k}) \ge \frac{M - k + 1}{4M} - 2^{-k} = \frac{1}{4} - O\!\left(\frac{k}{M}\right), \qquad g_k(1 - 2^{-k}) \le -\frac{1}{4} + O\!\left(\frac{k}{M}\right),
  $$
  proving $\liminf_{k \to \infty} D(\nu_k) \ge \frac{1}{4} - (-\frac{1}{4}) = \frac{1}{2}$.
- *Thue–Morse half ($j \in \{1, \dots, M\}$):* Discard the $k$ phases $j \in \{1, \dots, k\}$ (total mass $\frac{k}{2M} \to 0$). For the remaining $M - k$ phases $j \in \{k + 1, \dots, M\}$, set $u := M - 1 - j \in \{-1, 0, \dots, M - k - 2\}$ and compare $x_{n, j}$ on the circle $\mathbb{T}$ with $y_{n, j} := \{(-1)^{t_{n+1}} 2^u Y_2\}$. By the product tail bound $0 < Y_{2^M}^{-1} - 1 < 4 \cdot 2^{-M}$ (and $Y_2 < \frac{1}{2}$) together with the geometric tail bound $< 2^{-(M + k + 1)}$,
  $$
  0 < D_k(2) 2^{-j} - 2^u Y_2 = 2^u Y_2 \left(\frac{1}{Y_{2^M}} - 1\right) < 2^{M - k - 2} \cdot \frac{1}{2} \cdot 4 \cdot 2^{-M} = 2^{-(k + 1)},
  $$
  so $\|x_{n, j} - y_{n, j}\|_{\mathbb{R}/\mathbb{Z}} < 2^{-(k + 1)} + 2^{-(M + k + 1)} < 2^{-k}$ uniformly in $n$ and $j \in \{k + 1, \dots, M\}$. Averaging over $n \ge 0$ (where $t_{n+1} = 0$ and $1$ each have exact limiting frequency $\frac{1}{2}$), the normalized comparison law over $j \in \{k + 1, \dots, M\}$ is simply $\mu_k^{\mathrm{cmp}} := \frac{1}{2(M - k)} \sum_{u=-1}^{M - k - 2} (\delta_{\{2^u Y_2\}} + \delta_{\{-2^u Y_2\}})$. Discarding the single index $u = -1$ (mass $\frac{1}{M - k} \to 0$), the remaining sum traverses the consecutive prefix $0 \le u \le M - k - 2$ of the $2$-shift orbit of $Y_2$ and its reflection, so by unique ergodicity and reflection symmetry of $\nu_{Y_2} = \nu_{\tau_2}$, we have $\mu_k^{\mathrm{cmp}} \Rightarrow \nu_{\tau_2}$ weakly on $\mathbb{T}$. Since the circle displacement is $< 2^{-k} \to 0$ and the discarded $k$ phases have mass $k / M \to 0$, we obtain $\nu_k^{\mathrm{TM}} \Rightarrow \nu_{\tau_2}$ weakly on $\mathbb{T}$. Because $\nu_{\tau_2}$ is atomless (in particular $\nu_{\tau_2}(\{0\}) = 0$ at the circle cut), weak convergence on $\mathbb{T}$ lifts to weak convergence on $[0, 1]$, and by the finite-mesh argument of Lemma 1.1 gives uniform CDF convergence $\sup_{t \in [0, 1]} |F_k^{\mathrm{TM}}(t) - F_{\tau_2}(t)| \to 0$.

Now bound $g_k(t) = \frac{1}{2} F_k^{\mathrm{bdry}}(t) + \frac{1}{2} F_k^{\mathrm{TM}}(t) - t$ uniformly across ALL $t \in [0, 1]$:
- On $[x_{\min}, x_{\max}]$: $F_k^{\mathrm{bdry}}(t) = \frac{1}{2}$ identically, so $g_k(t) = \frac{1}{4} + \frac{1}{2} F_{\tau_2}(t) - t + o_k(1)$ uniformly. By Theorem 2.3 and Corollary 2.4, $F_{\tau_2}(t) - t \in [-\frac{1}{2} Y_2,\, +\frac{1}{2} Y_2] = [-x_{\min},\, +x_{\min}]$ for every $t \in [0, 1]$. Therefore, for every $t \in [x_{\min}, x_{\max}]$:
  1. $F_{\tau_2}(t) - 2t = (F_{\tau_2}(t) - t) - t \le x_{\min} - x_{\min} = 0 \implies \frac{1}{4} + \frac{1}{2} F_{\tau_2}(t) - t \le +\frac{1}{4}$;
  2. $(1 - t) + (F_{\tau_2}(t) - t) \ge (1 - x_{\max}) - x_{\min} = x_{\min} - x_{\min} = 0 \implies \frac{1}{4} + \frac{1}{2} F_{\tau_2}(t) - t \ge -\frac{1}{4}$.
- On $[0, x_{\min})$: $F_k^{\mathrm{bdry}}(t) \le \frac{1}{2}$ and $F_k^{\mathrm{TM}}(t) = o_k(1)$ (as $\mathrm{supp}(\nu_{\tau_2}) \subset [x_{\min}, x_{\max}]$), so $F_k(t) \le \frac{1}{4} + o_k(1)$ and hence $g_k(t) \le \frac{1}{4} + o_k(1)$; meanwhile, since $x_{\min} = \frac{1}{2} Y_2 < \frac{1}{4}$, $g_k(t) \ge -t > -x_{\min} > -\frac{1}{4}$.
- On $(x_{\max}, 1]$: symmetrically $F_k^{\mathrm{bdry}}(t) \ge \frac{1}{2}$ and $F_k^{\mathrm{TM}}(t) = 1 + o_k(1)$ give $F_k(t) \ge \frac{3}{4} - o_k(1)$, hence $g_k(t) \ge -\frac{1}{4} - o_k(1)$; meanwhile $g_k(t) \le 1 - t < 1 - x_{\max} = x_{\min} < +\frac{1}{4}$.

Hence $\limsup_{k \to \infty} \sup_t g_k(t) \le +\frac{1}{4}$ and $\liminf_{k \to \infty} \inf_t g_k(t) \ge -\frac{1}{4}$, so $\limsup_{k \to \infty} D(\nu_k) \le \frac{1}{2}$, proving $\lim_{k \to \infty} D_\infty(Y_2 / (2^{2^k} - 1); 2) = \frac{1}{2}$.

*(4)* For each of the eight listed squarefree Fermat-product divisors $d \mid D_k(2)$ ($k = 2$ for $d = 3$; $k = 3$ for $d \in \{5, 15\}$; $k = 4$ for $d \in \{17, 51, 85, 255\}$; $k = 5$ for $d = 257$), we have both $2^{2^k} \equiv 1 \pmod d$ and $D_k(2) \equiv 0 \pmod d$. Writing $n = 2^k q + j$ ($0 \le j < 2^k$) in (3.2) and (3.4) yields
$$
2 S_{2^k q + j}(2) = \bigl(2^{2^k q + j} - 1\bigr) - T_{2^k q + j}(2) \equiv (2^j - 1) - (-1)^{t_q} T_j(2) \pmod d.
$$
Because $d$ is odd, the carry remainder $r_n := S_n(2) \bmod d$ depends solely on $j \in \{0, \dots, 2^k - 1\}$ and the single block bit $t_q \in \{0, 1\}$, and returns to $r_{2^k} = r_{2^{k+1}} = 0$ after each block. Thus every $2^k$-block of long division belongs to one of two block types ($t_q = 0$, realized on $0 \le n < 2^k$, and $t_q = 1$, realized on $2^k \le n < 2^{k+1}$). Since $t_q$ takes the values $0$ and $1$ with exact limiting frequency $\frac{1}{2}$ each, the limiting $1$-frequency of $\tau_2 / d$ equals the exact average over those two block types (which coincides with the $1$-frequency over the first $2^{k+1}$ shifts, although the digit sequence itself follows $(t_q)$ and need not be periodic of period $2^{k+1}$). By (3.4), the $n$-th binary digit $\lfloor 2 \cdot \frac{r_n + \{2^n \tau_2\}}{d} \rfloor$ equals $1$ if and only if $2 r_n \ge d$, or $2 r_n = d - 1$ and $t_n = 1$ (since $\{2^n \tau_2\} \in (0, \frac{1}{2})$ when $t_n = 0$ and $(\frac{1}{2}, 1)$ when $t_n = 1$). Evaluating this exact sum over $0 \le n < 2^{k+1}$ in [`scripts/phase42_wildcard_gemini.py`](../../scripts/phase42_wildcard_gemini.py) (`verify_theorem_3`, part 3c) certifies every entry in the table with zero error. $\square$

### Theorem 3.3 (Part C: Mixed-Denominator Factorization, Universal Limit Existence, and Extremal Zero-Dimension Range — `Paper proof` + `Finite certificate` + `External input`)

Fix any integer radix $b \ge 2$. For every integer $d \ge 1$ with $\gcd(b, d) = 1$, factor $d = d_{\mathrm{F}} d_{\mathrm{nf}}$ uniquely so that every prime factor of $d_{\mathrm{F}}$ is a dyadic-order prime for $b$ and no prime factor of $d_{\mathrm{nf}}$ is a dyadic-order prime for $b$. Then:

1. **Exact mixed-denominator factorization for $Y_b / d$ (`Paper proof`):** The empirical orbit measures of $\{b^n (Y_b / d)\}$ converge weakly to the atomless $d_{\mathrm{nf}}$-fold uniform tiling $(\nu_{Y_b / d_{\mathrm{F}}})^{(d_{\mathrm{nf}})}$. Consequently $D_\infty(Y_b / d; b)$ exists for every $d \ge 1$ with $\gcd(b, d) = 1$ and obeys the exact product formula
   $$
   D_\infty\!\left(\frac{Y_b}{d_{\mathrm{F}} d_{\mathrm{nf}}};\; b\right) = \frac{D_\infty(Y_b / d_{\mathrm{F}};\; b)}{d_{\mathrm{nf}}}. \tag{3.6}
   $$
2. **Universal atomless limit existence for $\tau_b / d$ (`Paper proof` + `Finite certificate`):** For every $d \ge 1$ with $\gcd(b, d) = 1$, the empirical orbit measures of $\{b^n (\tau_b / d)\}$ converge weakly to an atomless Borel probability measure $\nu_{\tau_b / d}$ on $[0, 1)$, and hence $D_\infty(\tau_b / d; b)$ exists.
3. **Zero finite-state strong dimension and exclusion from $K_b$ (`Paper proof` + `External input`):** For every $x \in \{Y_b, \tau_b\}$ and every $d \ge 1$ with $\gcd(b, d) = 1$, we have $x / d \notin K_b$ and zero base-$b$ finite-state strong dimension: $\operatorname{Dim}_{FS}(x / d;\; b) = 0$.
4. **Infimum $0$ and supremum $1$ (`Paper proof`):** Across all positive integers $d$ coprime to $b$,
   $$
   \inf_{\gcd(d, b) = 1} D_\infty\!\left(\frac{Y_b}{d};\; b\right) = 0, \qquad \sup_{\gcd(d, b) = 1} D_\infty\!\left(\frac{Y_b}{d};\; b\right) = 1,
   $$
   while for $\tau_b$ we have $\inf_{\gcd(d, b) = 1} D_\infty(\tau_b / d; b) = 0$ (and $\sup_{\gcd(d, b) = 1} D_\infty(\tau_b / d; b) \ge Y_b$; whether this supremum equals $1$ remains `Open`). Note that countably many denominators $d$ cannot attain the entire interval $[0, 1]$; the theorem establishes the sharp infimum $0$ and supremum $1$.
5. **Structural limitation (new methodological insight complementing `BA-01`–`BA-125`):** Neither vanishing finite-state strong dimension ($\operatorname{Dim}_{FS} = 0$, zero topological entropy) nor exclusion from $K_b$ provides any nontrivial uniform lower or upper bound on $D_\infty(x/d; b)$ across rational multiples of a single automatic constant, and simple normality in base $2$ is **not** preserved under division by odd integers $d$ (holding at every non-Fermat-order $d$ by Theorem 3.1(3), yet failing for $\tau_2 / d$ at the eight certified Fermat-order denominators of Theorem 3.2(4)).

**Proof.** *(1)* Choose $k \ge 1$ with $d_{\mathrm{F}} \mid D_k(b)$ (Theorem 3.2), and set $B := b^{2^k}$ and $m := D_k(b) / d_{\mathrm{F}}$. By (3.5),
$$
b^{2^k - 1} \frac{Y_b}{d_{\mathrm{F}}} = m Y_B, \qquad b^{2^k - 1} \frac{Y_b}{d} = m \frac{Y_B}{d_{\mathrm{nf}}}.
$$
For every prime $p \mid d_{\mathrm{nf}}$, passing from radix $b$ to radix $B = b^{2^k}$ divides $\mathrm{ord}_p(b)$ by $\gcd(\mathrm{ord}_p(b), 2^k)$, preserving the odd part of the multiplicative order; hence no prime factor of $d_{\mathrm{nf}}$ is a dyadic-order prime for $B$. Theorem 3.1 applied in radix $B$ therefore shows that $\{B^n (Y_B / d_{\mathrm{nf}})\}$ converges weakly to the $d_{\mathrm{nf}}$-fold uniform tiling $\nu_{Y_B}^{(d_{\mathrm{nf}})}$. Now observe that every prime dividing $m \mid D_k(b)$ is a dyadic-order prime for $b$, so $\gcd(m, d_{\mathrm{nf}}) = 1$ and hence $\gcd(m b^r, d_{\mathrm{nf}}) = 1$ for every $0 \le r < 2^k$. For any integer $c \ge 1$ with $\gcd(c, d_{\mathrm{nf}}) = 1$, circle multiplication $M_c(z) := \{c z\}$ **commutes** with $d_{\mathrm{nf}}$-fold uniform tiling: for each fixed $z \in [0, 1)$,
$$
M_c\bigl(T_{u, d_{\mathrm{nf}}}(z)\bigr) = \left\{\frac{c u + \lfloor c z \rfloor + \{c z\}}{d_{\mathrm{nf}}}\right\} = T_{(c u + \lfloor c z \rfloor) \bmod d_{\mathrm{nf}},\; d_{\mathrm{nf}}}\bigl(M_c(z)\bigr),
$$
and as $u$ runs uniformly over $\mathbb{Z}/d_{\mathrm{nf}}\mathbb{Z}$, the residue $(c u + \lfloor c z \rfloor) \bmod d_{\mathrm{nf}}$ permutes $\mathbb{Z}/d_{\mathrm{nf}}\mathbb{Z}$ bijectively (for every local coordinate $z$, including its integer carry $\lfloor c z \rfloor$). Therefore $(M_c)_* (\nu^{(d_{\mathrm{nf}})}) = ((M_c)_* \nu)^{(d_{\mathrm{nf}})}$. Applying this with $c = m b^r$ and averaging over the $2^k$ base-$b$ phases $0 \le r < 2^k$ yields weak convergence of $\{b^n (Y_b / d)\}$ to
$$
\nu_{Y_b / d} = \frac{1}{2^k} \sum_{r=0}^{2^k - 1} (M_{m b^r})_* \bigl(\nu_{Y_B}^{(d_{\mathrm{nf}})}\bigr) = \left(\frac{1}{2^k} \sum_{r=0}^{2^k - 1} (M_{m b^r})_* \nu_{Y_B}\right)^{(d_{\mathrm{nf}})} = \bigl(\nu_{Y_b / d_{\mathrm{F}}}\bigr)^{(d_{\mathrm{nf}})}.
$$
Since $\nu_{Y_b / d_{\mathrm{F}}}$ is atomless by Theorem 3.2(1), so is its $d_{\mathrm{nf}}$-fold tiling $\nu_{Y_b / d}$, and Lemma 1.1 together with Step 4 of Theorem 3.1 gives $D_\infty(Y_b / d; b) = D_\infty(Y_b / d_{\mathrm{F}}; b) / d_{\mathrm{nf}}$.

*(2)* Set $E := 2(b - 1)d$ and recall from (3.4) that $2(b - 1) S_n(b) = (b^n - 1) - (b - 1) T_n(b)$, so $2(b - 1) S_n(b) \bmod E$ determines $S_n(b) \bmod d$ uniquely. Factor $E = E_b \cdot E_{\mathrm{cop}}$ with $\gcd(E_{\mathrm{cop}}, b) = 1$ and every prime of $E_b$ dividing $b$. Since $\gcd((b - 1)d, b) = 1$, we have $E_b = 1$ when $b$ is odd, and $E_b = 2$ (with $E_{\mathrm{cop}} = (b - 1)d$ odd) when $b$ is even; in the even-$b$ case, $b^n \equiv 0 \pmod 2$ and $T_n(b) \equiv (-1)^{t_{n-1}} \equiv 1 \pmod 2$ for every $n \ge 1$, giving $(b^n - 1) - (b - 1) T_n(b) \equiv 0 \pmod 2$ automatically (supplying the remaining Chinese Remainder Theorem congruence).

Factor $E_{\mathrm{cop}} = E_{\mathrm{F}} \cdot d_{\mathrm{nf}}$ into its dyadic-order part $E_{\mathrm{F}}$ and non-dyadic-order part $d_{\mathrm{nf}}$ (every prime of $E_{\mathrm{cop}}$ dividing $2(b - 1)$ has order $1 = 2^0$, so the non-dyadic-order part of $E_{\mathrm{cop}}$ is precisely $d_{\mathrm{nf}}$). In $(\mathbb{Z}/E_{\mathrm{cop}}\mathbb{Z})^\times$, let the squaring orbit $b, b^2, b^4, \dots \bmod E_{\mathrm{cop}}$ have preperiod $r_E \ge 0$, cycle length $m_E \ge 1$, cycle entry $c_0^* := b^{2^{r_E}} \bmod E_{\mathrm{cop}}$, and odd order $s_E := \mathrm{ord}_{E_{\mathrm{cop}}}(c_0^*) \mid 2^{m_E} - 1$. By the repaired valuation bound of Theorem 3.2 applied to $E_{\mathrm{F}}$, choose $K_0 \ge r_E$ so that $E_{\mathrm{F}} \mid D_K(b)$ for every $K \ge K_0$. Define the enlarged state space $V_E := (\mathbb{Z}/d_{\mathrm{nf}}\mathbb{Z})^m \times \{0, 1\} \times (\mathbb{Z}/s_E\mathbb{Z})$ using the pure squaring cycle $c_0, \dots, c_{m-1}$ of $b \bmod d_{\mathrm{nf}}$ starting at $c_0 := c_0^* \bmod d_{\mathrm{nf}}$ (if $d_{\mathrm{nf}} = 1$, simply omit the $\vec{y}$-coordinates so $V_E := \{0, 1\} \times (\mathbb{Z}/s_E\mathbb{Z})$), with $v_E(q) := (\vec{y}(q), t_q, q \bmod s_E)$. Because $c_j$ and $c_j - 1$ are units modulo $d_{\mathrm{nf}}$ and $2$ is a unit modulo odd $s_E$, the induced maps $F_0, F_1 : V_E \to V_E$ are bijections with self-loop $F_0(v_0) = v_0$. Hence Step 1 of Theorem 3.1 applies verbatim: the empirical distribution of $v_E(q)$ ($0 \le q < Q$) converges to $\mathrm{Unif}(O_E)$ at power-saving rate.

Now fix any $L \ge 1$, $w \in \mathcal{L}_L(\mathrm{TM})$, and $u \in \mathbb{Z}/d\mathbb{Z}$, and pick any $K \ge K_0$ with $K \equiv r_E \pmod{m_E}$ and $2^K > L$. For $n = 2^K q + j$ ($0 \le j < 2^K$), we have $b^n \equiv b^j (c_0^*)^{q \bmod s_E} \pmod{E_{\mathrm{cop}}}$; by (3.2), $T_n(b) \equiv (-1)^{t_q} T_j(b) \pmod{E_{\mathrm{F}}}$ (since $E_{\mathrm{F}} \mid D_K(b)$), while modulo $d_{\mathrm{nf}}$ (if $d_{\mathrm{nf}} > 1$) $T_n(b) \equiv b^j D_K(b) T_q(c_0) + (-1)^{t_q} T_j(b) \pmod{d_{\mathrm{nf}}}$. By CRT across $E_{\mathrm{F}}$, $d_{\mathrm{nf}}$, and $E_b$, dividing by $2(b - 1)$ makes $S_{2^K q + j}(b) \bmod d$ a deterministic function of $(v_E(q), j)$ (certified against direct long division on mixed denominators in `verify_theorem_3`, part 3f). For every $0 \le j \le 2^K - L$, the $L$-word $(t_{2^K q + j + i})_{0 \le i < L}$ also depends only on $(t_q, j)$, so the indicator average over $q < Q$ converges to a limit $\alpha_K(u, w; j)$. Setting $A_K(u, w) := 2^{-K} \sum_{j=0}^{2^K - L} \alpha_K(u, w; j)$ and discarding the final incomplete block (error $\le 2^K/N \to 0$) and the $L - 1$ boundary phases $j > 2^K - L$ (mass $\le (L - 1)/2^K$), the empirical frequency $f_N(u, w) := \frac{1}{N} \sum_{n=0}^{N-1} \mathbf{1}\{S_n(b) \equiv u \pmod d,\, t_{n..n+L-1} = w\}$ obeys
$$
A_K(u, w) \le \liminf_{N \to \infty} f_N(u, w) \le \limsup_{N \to \infty} f_N(u, w) \le A_K(u, w) + \frac{L - 1}{2^K}.
$$
Letting $K \to \infty$ along $K \equiv r_E \pmod{m_E}$ forces $\limsup f_N(u, w) = \liminf f_N(u, w)$ by this Cauchy bound, proving joint weak convergence of $(S_n(b) \bmod d, S^n \mathbf{t})$ to a Borel probability measure $\lambda$ on $(\mathbb{Z}/d\mathbb{Z}) \times X_{\mathrm{TM}}$ whose $X_{\mathrm{TM}}$-marginal is $\mu_{\mathrm{TM}}$. Pushing $\lambda$ forward under $(u, \omega) \mapsto (u + \pi(\omega))/d$ (via (3.4)) gives a weak limit $\nu_{\tau_b / d}$ for $\{b^n (\tau_b / d)\}$. For any $z = (u_0 + y)/d \in [0, 1)$, $\nu_{\tau_b / d}(\{z\}) \le \lambda((\mathbb{Z}/d\mathbb{Z}) \times \pi^{-1}(\{y\})) = \nu_{\tau_b}(\{y\}) = 0$ because the projected local tail law $\nu_{\tau_b}$ is atomless; hence $\nu_{\tau_b / d}$ is atomless, and $D_\infty(\tau_b / d; b)$ exists by Lemma 1.1.

*(3)* In base-$b$ long division of $x \in \{\tau_b, Y_b\}$ by $d$, every length-$L$ block of quotient digits is uniquely determined by the corresponding length-$L$ input block of $x$ together with one of the $d$ initial carry remainders entering the block, so $p_{x/d}(L) \le d\, p_x(L)$. For $\tau_b$, the base-$b$ digits are $(t_n)$ itself with linear subword complexity $p_{\tau_b}(L) = O(L)$; for $Y_b$, the ordinary base-$b$ digits are a $2$-bit sliding-block coding of $(t_n)$ (`GF-32` Theorem 3.3 / equation (3.3)), so $p_{Y_b}(L) \le p_{\mathrm{TM}}(L + 1) = O(L)$. Hence $p_{x/d}(L) \le d\, p_x(L) = O_{b, d}(L)$. Every aligned empirical $L$-block entropy of $x / d$ is bounded above by $\log_b p_{x/d}(L)$, so $\limsup_{N \to \infty} \frac{1}{L} H(\hat{p}_{N, L}) \le \frac{\log_b p_{x/d}(L)}{L} \to 0$ as $L \to \infty$. By the upper aligned entropy characterization of finite-state **strong** dimension in Bourke–Hitchcock–Vinodchandran (2005, Theorem 5.10, `External input`), $\operatorname{Dim}_{FS}(x/d; b) = 0$. Finally, for each unscaled constant $x \in \{\tau_b, Y_b\}$, its atomless limit law satisfies $D_\infty(x; b) < 1$ (Corollary 2.4; and for $Y_b$ also proved in `GF-32`), so $x \notin K_b$; since $K_b$ is a subgroup of $\mathbb{R}$ closed under integer multiplication (`notes/phase19/geometry.md`), $d \cdot (x/d) = x \notin K_b$ yields $x/d \notin K_b$.

*(4)* Fix any odd prime $q$ and set $N_q := (b^q - 1)/(b - 1) = 1 + b + \dots + b^{q-1}$. Since $b \ge 2$, we have $N_q \ge 2^q - 1 > q$. If $q \mid N_q$, then $b^q \equiv 1 \pmod q$, hence $b \equiv 1 \pmod q$ by Fermat's little theorem; writing $b = 1 + qt$ ($t \ge 1$) yields $N_q = \sum_{j=1}^q \binom{q}{j} (qt)^{j-1} \equiv q \pmod{q^2}$ (since $q \mid \binom{q}{j}$ for $2 \le j \le q - 1$ and $q - 1 \ge 2$), so $v_q(N_q) \le 1$. Because $N_q > q$ and $v_q(N_q) \le 1$, $N_q$ possesses a prime divisor $p \ne q$. Then $p \mid b^q - 1$, so $\mathrm{ord}_p(b) \in \{1, q\}$; if $\mathrm{ord}_p(b) = 1$, then $b \equiv 1 \pmod p$ would force $N_q \equiv q \pmod p$ and hence $p \mid q$, contradiction. Thus $\mathrm{ord}_p(b) = q$ is odd and $> 1$, so $p \nmid b$ is a non-dyadic-order prime (and varying $q$ proves there are infinitely many such primes). Taking prime powers $d = p^r$ ($r \ge 1$) of even a single such prime, Theorem 3.1 gives $D_\infty(x / p^r; b) = D_\infty(x; b) / p^r \to 0$ for both $x = Y_b$ and $x = \tau_b$, establishing $\inf_{\gcd(d, b)=1} D_\infty(x/d; b) = 0$. Along $d = D_k(b)$, Theorem 3.2(2) gives $D_\infty(Y_b / D_k(b); b) \to 1$, establishing $\sup_{\gcd(d, b)=1} D_\infty(Y_b/d; b) = 1$. Claim (5) combines (3), (4), Theorem 3.1(3), and Theorem 3.2(4). $\square$

> **Remark (Affine relation between $\tau_2 / D_k(2)$ and Mahler's binary partition constant $X_2 = 1/Y_2$, `EA-26`).** For $\tau_2$, equation (2.1) and Theorem 3.2(1) yield the exact affine identity $2^{2^k} \frac{\tau_2}{D_k(2)} = \frac{2^{2^k - 1}}{D_k(2)} - \frac{1}{2} Y_{2^{2^k}}$. Because $D_k(2) = 2^{2^k - 1} Y_2 / Y_{2^{2^k}}$ with $Y_{2^{2^k}} = 1 - O(2^{-2^k})$, the rational term satisfies $\frac{2^{2^k - 1}}{D_k(2)} = X_2 Y_{2^{2^k}} = X_2 - O(2^{-2^k})$ in $\mathbb{R}$. Caution: this real-number proximity does **not** imply that $2^{2^k - 1} / D_k(2)$ has binary period dividing $2^k$ or agrees with $X_2$ on its first $2^k$ fractional bits; indeed (`verify_theorem_3`, part 3f), at $k = 3$ we have $D_3(2) = 45$ and $2^8 \equiv 31 \not\equiv 1 \pmod{45}$ (so no binary period divides $8$), and at $k = 2$ ($D_2(2) = 3$) the rational $8/3$ starts $\mathtt{1010}$ after the binary point whereas $X_2 = 1/Y_2$ starts $\mathtt{1101}$ (certified by inverting the product enclosure of $Y_2$). Nevertheless, the presence of the varying rational offset $2^{2^k - 1}/D_k(2) \to X_2$ explains why $\sup_d D_\infty(\tau_2 / d; 2)$ remains open whereas $Y_2 / D_k(2)$ cancels the rational offset cleanly and escapes to $D_\infty \to 1$.

---

## 4. Exact Discrepancies and Finite Normality Orders of Rudin–Shapiro $\rho_b$ and Regular Paperfolding $P_b$

Theorem 1.2 is not specific to Thue–Morse. We apply it to the two other iconic automatic sequences of combinatorics on words — Rudin–Shapiro and regular paperfolding — revealing a striking hierarchy of **exact finite binary normality orders** ($1$ for Thue–Morse, $2$ for Paperfolding, $3$ for Rudin–Shapiro, all at $\operatorname{Dim}_{FS} = 0$) and **exact closed-form transcendental discrepancies** in every radix $b \ge 2$.

### Theorem 4.1 (Rudin–Shapiro constant $\rho_b$: exact order $3$ and two-regime discrepancy — `Paper proof` + `Finite certificate`)

Let $a_n := e_{11}(n) \bmod 2 \in \{0, 1\}$ ($n \ge 0$) be the Rudin–Shapiro sequence (counting overlapping occurrences of `11` in the binary expansion of $n$), and put $\rho_b := \sum_{n=0}^\infty a_n b^{-(n+1)}$ for integer $b \ge 2$. Then:

1. In base $2$, $\rho_2$ has **exact normality order $3$** (every binary word of length $1, 2, 3$ occurs with exact frequency $2^{-1}, 2^{-2}, 2^{-3}$, while length-$4$ binary words take frequencies in $\{\frac{1}{32}, \frac{3}{32}\}$), with $\operatorname{Dim}_{FS}(\rho_2; 2) = 0$ (`External input` for $\operatorname{Dim}_{FS}$).
2. Its exact limiting base-$b$ extreme discrepancy obeys the two-regime closed form:
   $$
   D_\infty(\rho_b;\; b) = \begin{cases} \dfrac{797 + \rho_2}{8192} \in [0.097298676285,\; 0.097298676286] & (b = 2), \\[8pt] \dfrac{b - 2}{b - 1} + \dfrac{2}{b}\rho_b & (b \ge 3). \end{cases} \tag{4.1}
   $$

**Proof.** The Rudin–Shapiro sequence is the letter-to-letter coding $\phi(A) = \phi(B) = 0$, $\phi(C) = \phi(D) = 1$ of the fixed point $\mathbf{u} = \sigma_{\mathrm{RS}}^\infty(A)$ of the $2$-uniform morphism
$$
\sigma_{\mathrm{RS}} : \quad A \mapsto AB, \quad B \mapsto AC, \quad C \mapsto DB, \quad D \mapsto DC.
$$
Since $\sigma_{\mathrm{RS}}^3(X)$ contains all four letters for every $X \in \{A, B, C, D\}$, $\sigma_{\mathrm{RS}}$ is primitive, so $(X_{\mathrm{RS}}^{\mathrm{sym}}, S, \mu)$ and its letter-to-letter factor $(X_{\mathrm{RS}}, S, \mu_{\mathrm{RS}})$ are minimal and uniquely ergodic (Queffélec 2010, Ch. 5), with letter frequencies $\frac{1}{4}$ each and the $8$ legal symbolic pairs $\{AB, AC, BA, BD, CA, CD, DB, DC\}$ having frequency $\frac{1}{8}$ each. Moreover, $\mathbf{a}$ is aperiodic: since $a_{2n} = a_n$ for all $n \ge 0$, halving an even eventual period removes all powers of $2$ and reduces any eventual period to an odd eventual period $P \ge 1$; but $a_{2n + 1} \equiv a_n + (n \bmod 2) \pmod 2$ gives $a_{2(n+P)+1} \equiv a_{2n+1} + 1 \pmod 2$ for odd $P$, contradiction. By minimality of $X_{\mathrm{RS}}$, aperiodicity excludes all periodic (in particular eventually constant) sequences, so $\mu_{\mathrm{RS}}$ and $\nu_{\mathrm{RS}} = \pi_* \mu_{\mathrm{RS}}$ are atomless and the radix map $\pi$ is injective on $X_{\mathrm{RS}}$, verifying all standing hypotheses of Theorem 1.2. Also $p_{\mathrm{RS}}(L) = O(L)$ bounds every aligned empirical $L$-block entropy by $\log_2 p_{\mathrm{RS}}(L) = o(L)$, giving $\operatorname{Dim}_{FS}(\rho_2; 2) = 0$ by Bourke–Hitchcock–Vinodchandran (2005, Theorem 5.10, `External input`).

**Step 1 (Order-3 normality and frequency floor).** Direct exact desubstitution in `scripts/phase42_wildcard_gemini.py` (`verify_theorem_4`, part 4a) verifies that all $2, 4, 8$ binary words of lengths $1, 2, 3$ have uniform frequencies $\frac{1}{2}, \frac{1}{4}, \frac{1}{8}$, while the $16$ binary words of length $4$ take frequencies in $\{\frac{1}{32}, \frac{3}{32}\}$, proving (1). Under $\sigma_{\mathrm{RS}}$, the alignment parity of every symbolic word $w$ is already determined by its **first symbolic letter**, because $A, D$ occur only at even positions of $\sigma_{\mathrm{RS}}$-blocks while $B, C$ occur only at odd positions. For any legal symbolic word $w \in \mathcal{L}_L(X_{\mathrm{RS}}^{\mathrm{sym}})$ with $L \ge 3$, choose one admissible border completion of $w$ into full $\sigma_{\mathrm{RS}}$-blocks; its preimage $v \in \mathcal{L}_m(X_{\mathrm{RS}}^{\mathrm{sym}})$ has length $m \le \lfloor L/2 \rfloor + 1$ and contributes $\frac{1}{2}\mu([v])$ to $\mu([w])$. Other admissible border completions may contribute additional nonnegative mass, so
$$
\mu([w]) \ge \frac{1}{2}\mu([v]) \ge \frac{1}{2} \min_{v' \in \mathcal{L}_m(X_{\mathrm{RS}}^{\mathrm{sym}})} \mu([v']).
$$
Since $\min_{v' \in \mathcal{L}_m} \mu([v'])$ is nonincreasing in $m$, induction on $k \ge 1$ starting from $\min_{L=2} = \frac{1}{8}$ shows that every legal symbolic (and hence every legal binary) word $u$ of length $2^{k-1} + 1 < L \le 2^k + 1$ satisfies
$$
\mu_{\mathrm{RS}}([u]) \ge \frac{1}{8 \cdot 2^k}.
$$
Checking $(\star)$:
- At $b = 2$: for $L = 7, 8, 9$ ($k = 3$), $\frac{1}{64} = 2^{-6} \ge 2^{-(L-1)}$; for every $k \ge 4$ and $L \ge 2^{k-1} + 2$, we have $L - 1 \ge 2^{k-1} + 1 \ge k + 3$ (since $2^{k-1} \ge k + 2$ for $k \ge 4$), so $2^{L-1} \ge 8 \cdot 2^k$. Thus **$L_0 = 6$** satisfies $(\star)$ at $b = 2$.
- At $b \ge 3$: for $L = 5$ ($k = 2$), $\frac{1}{32} > \frac{1}{81} = 3^{-4} \ge b^{-4}$; for $k \ge 3$ and $L \ge 2^{k-1} + 2$, $3^{L-1} \ge 3^{k+2} > 8 \cdot 2^k$. Thus **$L_0 = 4$** satisfies $(\star)$ for all $b \ge 3$.

**Step 2 (Exact extremal words via strict order-preservation).** Under the order $A < B < C < D$, both $\sigma_{\mathrm{RS}}$ and the composite map $\phi \circ \sigma_{\mathrm{RS}}$ are strictly order-preserving ($\sigma_{\mathrm{RS}}(A) = AB < AC < DB < DC = \sigma_{\mathrm{RS}}(D)$), and $\phi \circ \sigma_{\mathrm{RS}}$ maps $\{A, B, C, D\}$ bijectively onto $\{00, 01, 10, 11\}$:
$$
\phi(\sigma_{\mathrm{RS}}(A)) = \mathtt{00} < \phi(\sigma_{\mathrm{RS}}(B)) = \mathtt{01} < \phi(\sigma_{\mathrm{RS}}(C)) = \mathtt{10} < \phi(\sigma_{\mathrm{RS}}(D)) = \mathtt{11}.
$$
Therefore, for any two symbolic sequences $\omega, \eta \in X_{\mathrm{RS}}^{\mathrm{sym}}$ starting at an even $\sigma_{\mathrm{RS}}$-boundary,
$$
\phi(\sigma_{\mathrm{RS}}(\omega)) <_{\mathrm{lex}} \phi(\sigma_{\mathrm{RS}}(\eta)) \iff \omega <_{\mathrm{lex}} \eta \quad \text{in } \{A < B < C < D\}^{\mathbb{Z}_{\ge 0}}. \tag{4.2}
$$
This determines all three required extremizers explicitly:
1. *Global maximum $x_{\max} = \max \pi(X_{\mathrm{RS}})$ and minimum $x_{\min} = \min \pi(X_{\mathrm{RS}})$:*
   The global symbolic maximum $M := \max X_{\mathrm{RS}}^{\mathrm{sym}}$ starts with $D$ (which exceeds $A, B, C$), hence sits at an even $\sigma_{\mathrm{RS}}$-boundary: $M = \sigma_{\mathrm{RS}}(\eta)$ for some $\eta \in X_{\mathrm{RS}}^{\mathrm{sym}}$. Because $\sigma_{\mathrm{RS}}$ is strictly order-preserving on $\{A < B < C < D\}^{\mathbb{Z}_{\ge 0}}$, maximizing $M = \sigma_{\mathrm{RS}}(\eta)$ forces $\eta = M$, so $M$ is fixed by $\sigma_{\mathrm{RS}}$ and equals $M_D := \sigma_{\mathrm{RS}}^\infty(D)$, whose coding is $\phi(M_D) = \overline{\mathbf{a}} = (1 - a_n)_{n \ge 0}$ (as the involution $A \leftrightarrow D, B \leftrightarrow C$ commutes with $\sigma_{\mathrm{RS}}$ and flips $\phi$). By (4.2), $M_D$ maximizes all even-boundary sequences under $\phi$ and begins $\phi(M_D) = \mathtt{1110\dots}$. At an odd boundary (which must begin with $B$ or $C$), the unique odd-position letter coding to $1$ is $C$, followed by an even-boundary sequence bounded above by $M_D$. Moreover, $C \cdot M_D \in X_{\mathrm{RS}}^{\mathrm{sym}}$ because $CD$ is a legal pair and $\sigma_{\mathrm{RS}}^{2r}(C)$ ends in $C$ for every $r \ge 1$ (since $\sigma_{\mathrm{RS}}(C) = DB$ ends in $B$ and $\sigma_{\mathrm{RS}}(B) = AC$ ends in $C$), so $C \cdot \sigma_{\mathrm{RS}}^{2r}(D)$ is legal for all $r \ge 1$. Since $\phi(C \cdot M_D) = 1 \cdot \overline{\mathbf{a}} = \mathtt{11110110\dots}$ beats $\mathtt{1110\dots}$, we obtain $\max \pi(X_{\mathrm{RS}}) = \pi(1 \cdot \overline{\mathbf{a}}) = \frac{1}{b-1} - \frac{\rho_b}{b}$, and by complement symmetry $\min \pi(X_{\mathrm{RS}}) = \pi(0 \cdot \mathbf{a}) = \frac{\rho_b}{b}$.
2. *Binary extremizer $b_{\mathtt{010010}} = \max \pi(X_{\mathrm{RS}} \cap [\mathtt{010010}])$:*
   Let $\omega \in X_{\mathrm{RS}}^{\mathrm{sym}}$ satisfy $\phi(\omega) \in [\mathtt{010010}]$. Because $A, D$ sit only at even $\sigma_{\mathrm{RS}}$-positions and $B, C$ only at odd positions, an odd-aligned preimage would be forced to start $\mathtt{BDBACA} = B \cdot DB \cdot AC \cdot A$, whose desubstitution begins with $\{A, C\} \cdot C \cdot B \cdot \{A, B\}$; this is impossible because both $CC$ and $CB$ are forbidden pairs (the only legal pairs starting with $C$ are $CA$ and $CD$). Hence $\omega$ must be **even-aligned**: the blocks $(\mathtt{01})(\mathtt{00})(\mathtt{10})$ uniquely force $\omega = \sigma_{\mathrm{RS}}(\eta)$ with $\eta \in X_{\mathrm{RS}}^{\mathrm{sym}} \cap [\mathtt{BAC}]$.
   By (4.2), maximizing $\phi(\omega)$ maximizes $\eta \in X_{\mathrm{RS}}^{\mathrm{sym}} \cap [\mathtt{BAC}]$. Since $B$ is odd and $AC = \sigma_{\mathrm{RS}}(B)$, we have $\eta = B \cdot \sigma_{\mathrm{RS}}(\zeta)$ where $\zeta$ starts with $B$ and is preceded by $A$ or $C$ (the two letters whose $\sigma_{\mathrm{RS}}$-image ends in $B$). Because $CB$ is forbidden and $AB$ is legal, the preceding letter must be $A$, so $\eta = S(\sigma_{\mathrm{RS}}(A \cdot \zeta))$. Writing $\zeta = B \cdot \sigma_{\mathrm{RS}}(\xi)$ (as $B$ is odd) gives $A \cdot \zeta = AB \cdot \sigma_{\mathrm{RS}}(\xi) = \sigma_{\mathrm{RS}}(A \cdot \xi)$, where $A \cdot \xi \in X_{\mathrm{RS}}^{\mathrm{sym}}$. To maximize $\xi$ subject to $A \cdot \xi$ being legal (so $\xi$ is odd-aligned and starts with $B$ or $C$), the optimal start is $C$ followed by the maximal even-boundary tail $M_D$, namely $\xi = C \cdot M_D$: indeed $A \cdot C \cdot M_D = \sigma_{\mathrm{RS}}(B \cdot M_D)$, and $B \cdot M_D \in X_{\mathrm{RS}}^{\mathrm{sym}}$ because $BD$ is legal and $\sigma_{\mathrm{RS}}^{2r}(B)$ ends in $B$ for all $r \ge 1$. Tracing back the chain gives
   $$
   \eta = S\bigl(\sigma_{\mathrm{RS}}(A \cdot \zeta)\bigr) = S\bigl(\sigma_{\mathrm{RS}}^2(A \cdot \xi)\bigr) = S\bigl(\sigma_{\mathrm{RS}}^3(B \cdot M_D)\bigr),
   $$
   and hence
   $$
   \max\bigl(X_{\mathrm{RS}}^{\mathrm{sym}} \cap \phi^{-1}[\mathtt{010010}]\bigr) = \sigma_{\mathrm{RS}}(\eta) = S^2\bigl(\sigma_{\mathrm{RS}}^4(B \cdot M_D)\bigr).
   $$
   Expanding $\sigma_{\mathrm{RS}}^4(B) = \mathtt{AB\,ACABDBDCDBABDB}$ explicitly and applying $S^2$ yields $\mathtt{ACABDBDCDBABDB} \cdot M_D$, whose binary coding is $\mathtt{01001011100010} \cdot \overline{\mathbf{a}}$. Since $(\mathtt{01001011100010})_2 = 4834$ and $\pi(\overline{\mathbf{a}}) = 1 - \rho_2$, its exact binary value is
   $$
   b_{\mathtt{010010}} = \frac{4834 + (1 - \rho_2)}{2^{14}} = \frac{4835 - \rho_2}{16384}.
   $$

**Step 3 (Exact finite-depth audits).**
- *At $b = 2$ ($L_0 = 6$, 36 cylinders):* Since $F(b_{\mathtt{010010}}) = \frac{11}{32}$, we get $g(b_{\mathtt{010010}}) = \frac{11}{32} - \frac{4835 - \rho_2}{16384} = \frac{797 + \rho_2}{16384}$, and by bit-complement symmetry $g(a_{\mathtt{101101}}) = -\frac{797 + \rho_2}{16384}$. In [`scripts/phase42_wildcard_gemini.py`](../../scripts/phase42_wildcard_gemini.py) (`verify_theorem_4`, part 4c), all 36 cylinders of $\mathcal{L}_6(\mathrm{RS})$ are audited with exact depth-$16$ enclosures, certifying that every other endpoint is strictly separated from $\pm \frac{797 + \rho_2}{16384}$. Hence $D_\infty(\rho_2; 2) = 2 \cdot \frac{797 + \rho_2}{16384} = \frac{797 + \rho_2}{8192}$.
- *At $b \ge 3$ ($L_0 = 4$, 16 cylinders):* Here the global extrema are $a_{\mathtt{0000}} = x_{\min} = \frac{\rho_b}{b}$ ($g = -\frac{\rho_b}{b}$) and $b_{\mathtt{1111}} = x_{\max} = \frac{1}{b-1} - \frac{\rho_b}{b}$ ($g = 1 - \frac{1}{b-1} + \frac{\rho_b}{b} = \frac{b-2}{b-1} + \frac{\rho_b}{b}$), whose difference is $\frac{b-2}{b-1} + \frac{2}{b}\rho_b$. For every $w \in \mathcal{L}_4(\mathrm{RS}) \setminus \{\mathtt{0000}\}$, the ordinary prefix upper bound
  $$
  a_w \le \sum_{i=1}^4 w_i b^{-i} + \frac{1}{b^4(b - 1)}
  $$
  has nonnegative terms and is therefore strictly decreasing in $b \ge 3$. Verifying $\sum_{i=1}^4 w_i 3^{-i} + \frac{1}{162} < F(a_w)$ for all $w \in \mathcal{L}_4(\mathrm{RS}) \setminus \{\mathtt{0000}\}$ at $b = 3$ (`verify_theorem_4`, part 4d) proves $a_w < F(a_w) \implies g(a_w) > 0 > g(x_{\min})$ for **every** $b \ge 3$. By bit-complement symmetry of $X_{\mathrm{RS}}$, every $w \in \mathcal{L}_4(\mathrm{RS}) \setminus \{\mathtt{1111}\}$ has complement $\bar{w} \ne \mathtt{0000}$ satisfying $x_{\max} - b_w = a_{\bar{w}} - x_{\min} < a_{\bar{w}}$ and $1 - F(b_w) = F(a_{\bar{w}})$, so the same decreasing $a_{\bar{w}}$ upper bound immediately proves $x_{\max} - b_w < 1 - F(b_w) \implies g(b_w) < g(x_{\max})$ for **every** $b \ge 3$ (with no monotonicity assumption on any signed difference). Finally, since $\rho_b$ is irrational (aperiodic) and $2$-automatic, $D_\infty(\rho_b; b)$ is transcendental for every $b \ge 2$ by Adamczewski–Bugeaud (2007, Theorem 1.1, `External input`). $\square$

### Theorem 4.2 (Regular Paperfolding constant $P_b$: exact order $2$, $2$-adic maximizer $P_b^{(-1/3)}$, and two-regime discrepancy — `Paper proof` + `Finite certificate`)

Let $\mathbf{p} = (p_n)_{n \ge 1} = \mathtt{0010011000110110\dots}$ be the regular paperfolding sequence defined by $p_{2n} = p_n$, $p_{4m+1} = 0$, $p_{4m+3} = 1$, and put $P_b := \sum_{n=1}^\infty p_n b^{-n}$ for integer $b \ge 2$. Define the $2$-adic shift constant
$$
P_b^{(-1/3)} := \sum_{n=1}^\infty \bigl(1 - p_{3n - 1}\bigr) b^{-n} = \sum_{j=0}^\infty b^{(4^j - 1)/3} \left(\frac{b^{-2 \cdot 4^j}}{1 - b^{-4^{j+1}}} + \frac{b^{-4^j}}{1 - b^{-2 \cdot 4^{j+1}}}\right). \tag{4.3}
$$
Then:
1. In base $2$, $P_2$ has **exact normality order $2$** (all $2, 4$ words of lengths $1, 2$ occur uniformly with frequencies $\frac{1}{2}, \frac{1}{4}$, while length-$3$ words take frequencies in $\{\frac{1}{16}, \frac{3}{16}\}$), with $\operatorname{Dim}_{FS}(P_2; 2) = 0$ (`External input` for $\operatorname{Dim}_{FS}$).
2. Its exact limiting base-$b$ extreme discrepancy obeys the two-regime closed form:
   $$
   D_\infty(P_b;\; b) = \begin{cases} \dfrac{15}{16} + P_2 - P_2^{(-1/3)} \in [0.184835452876,\; 0.184835452877] & (b = 2), \\[8pt] 1 + \dfrac{1}{b} P_b - P_b^{(-1/3)} & (b \ge 3), \end{cases} \tag{4.4}
   $$
   and $D_\infty(P_b; b)$ is **transcendental** for every $b \ge 2$ (`External input` for transcendence via Adamczewski–Bugeaud 2007).

**Proof.** Grouping $\mathbf{p}$ into $2$-blocks $A = \mathtt{00}$, $B = \mathtt{10}$, $C = \mathtt{01}$, $D = \mathtt{11}$ realizes $\mathbf{p}$ via the $2$-uniform morphism $\sigma_{\mathrm{PF}}(A) = AB$, $\sigma_{\mathrm{PF}}(B) = CB$, $\sigma_{\mathrm{PF}}(C) = AD$, $\sigma_{\mathrm{PF}}(D) = CD$ (fixed point $\sigma_{\mathrm{PF}}^\infty(A)$), which is primitive ($\sigma_{\mathrm{PF}}^3(X)$ contains all four letters for every $X$). Hence the $2$-block symbolic shift $(X_{\mathrm{PF}}^{\mathrm{blk}}, S, \mu^{\mathrm{blk}})$ is minimal and uniquely ergodic (Queffélec 2010, Ch. 5), with legal symbolic pairs $\{AB, AD, BA, BC, CB, CD, DA, DC\}$ each having frequency $\frac{1}{8}$. Under the $2$-block decoding map $\psi$ (which satisfies $\psi \circ S = S^2 \circ \psi$), the binary shift $(X_{\mathrm{PF}}, S, \mu_{\mathrm{PF}})$ is minimal and uniquely ergodic, with $\mu_{\mathrm{PF}} = \frac{1}{2}(\psi_* \mu^{\mathrm{blk}} + S_* \psi_* \mu^{\mathrm{blk}})$ averaging the two block alignments. Moreover, $\mathbf{p}$ is aperiodic: since $p_{2n} = p_n$ ($n \ge 1$), even-index decimation reduces any eventual period to an odd eventual period $P \ge 1$; since $\gcd(4, P) = 1$, the progressions $4m + 1$ and $4m + 3$ run through the same residue classes modulo $P$ arbitrarily far out, contradicting $p_{4m+1} = 0 \ne 1 = p_{4m+3}$. Minimality plus aperiodicity excludes eventually constant tails in $X_{\mathrm{PF}}$, ensuring that $\mu_{\mathrm{PF}}$ and $\nu_{\mathrm{PF}} = \pi_* \mu_{\mathrm{PF}}$ are atomless and $\pi$ is injective on $X_{\mathrm{PF}}$, verifying all standing hypotheses of Theorem 1.2. Linear complexity $p_{\mathrm{PF}}(L) = O(L)$ gives $\operatorname{Dim}_{FS}(P_2; 2) = 0$ by Bourke–Hitchcock–Vinodchandran (2005, Theorem 5.10, `External input`).

**Step 1 (Order-2 normality and exact frequency floor via $2^{k+1}$-residue counting).** Direct desubstitution (`verify_theorem_4`, part 4e) proves exact frequencies $\frac{1}{2}$ (length $1$), $\frac{1}{4}$ (length $2$), and $\{\frac{1}{16}, \frac{3}{16}\}$ (length $3$), establishing (1). (Caution: unlike Thue–Morse, length-$4$ paperfolding factors need not have unique alignment parity — exact enumeration in part 4e confirms that $\mathtt{0011}, \mathtt{0110}, \mathtt{1001}, \mathtt{1100}$ all occur in both parities.) Instead, obtain the all-length frequency floor directly from the valuation law $p(2^v u) = \frac{(u \bmod 4) - 1}{2}$ ($u$ odd) by counting starting-index residues modulo $2^{k+1}$ (equivalently Haar mass on $\mathbb{Z}_2$ in the parametrization of Step 2 below):

Fix any integer $k \ge 2$ and any length $1 \le L \le 2^k$. Consider the $L$-word $(p(s + 1), \dots, p(s + L))$ as the starting index $s \ge 0$ varies, conditioned on its residue class $s \equiv r \pmod{2^{k+1}}$ ($0 \le r < 2^{k+1}$, each of exact density $2^{-(k+1)}$):
- For every position $n \in \{1, \dots, L\}$ with $v := v_2(n + r) \le k - 1$, we have $2^{v + 2} \le 2^{k + 1}$, so $n + s \equiv n + r \pmod{2^{v+2}}$ fixes $p(n + s)$ uniquely on this residue class.
- Because $L \le 2^k$, the $L$ consecutive integers $r + 1, \dots, r + L$ contain **at most one** multiple of $2^k$.
  - If no $n \in \{1, \dots, L\}$ satisfies $2^k \mid n + r$, the entire $L$-word is fixed on this class, contributing $2^{-(k+1)} = 2 \cdot 2^{-(k+2)}$ to its frequency.
  - If a unique $n_* \in \{1, \dots, L\}$ satisfies $2^k \mid n_* + r$, then at $n_*$ the bit $p(n_* + s)$ takes $0$ and $1$ with conditional probability $\frac{1}{2}$ each: when $v_2(n_* + r) = k$, the next binary digit of $s$ splits the class modulo $2^{k+2}$ evenly between $2^k$ (bit $0$) and $3 \cdot 2^k$ (bit $1$); when $v_2(n_* + r) \ge k + 1$, writing $n_* + s = 2^{k+1} m$ ($m \ge 1$) gives $p(n_* + s) = p(m)$, which takes $0$ and $1$ with exact limiting frequency $\frac{1}{2}$ each by odd-part symmetry. Hence this class contributes $2^{-(k+2)}$ to each of the two completions at $n_*$.

Consequently, for every $k \ge 2$ and every $1 \le L \le 2^k$, every nonzero word mass $\mu_{\mathrm{PF}}([u])$ is a **positive integer multiple of $2^{-(k+2)}$**, giving the all-length floor
$$
\min_{u \in \mathcal{L}_L(\mathrm{PF})} \mu_{\mathrm{PF}}([u]) \ge \frac{1}{2^{k + 2}} \qquad (1 \le L \le 2^k).
$$
This lower bound already suffices completely for Theorem 1.2! Moreover, exact equality $\min_{u \in \mathcal{L}_L(\mathrm{PF})} \mu_{\mathrm{PF}}([u]) = 2^{-(k+2)}$ holds throughout $2^{k-1} < L \le 2^k$ ($k \ge 2$): for $L \ge 7$, Allouche (1992, Theorem 1, `External input`) gives the exact factor count $|\mathcal{L}_L(\mathrm{PF})| = 4 L$, so whenever $L > 2^{k-1}$ we have $|\mathcal{L}_L(\mathrm{PF})| = 4L > 2^{k+1}$ and not every legal word can use at least two units of $2^{-(k+2)}$ (their total mass would exceed $1$); for $L \in \{3, 4, 5, 6\}$ (and indeed $3 \le L \le 10$), equality is certified directly by the $2^{k+1}$-residue enumeration in `verify_theorem_4`, part 4e. Checking $(\star)$:
- At $b = 2$: for $L = 6, 7, 8$ ($k = 3$), $\frac{1}{32} = 2^{-5} \ge 2^{-(L-1)}$; for every $k \ge 4$ and $L \ge 2^{k-1} + 1$, $L - 1 \ge 2^{k-1} \ge k + 2$ (by induction from $2^3 = 8 > 6$ at $k = 4$). Thus **$L_0 = 5$** satisfies $(\star)$ at $b = 2$.
- At $b \ge 3$: for $L = 4$ ($k = 2$), $\frac{1}{16} > \frac{1}{27} = 3^{-3} \ge b^{-3}$; for $k \ge 3$ and $L \ge 2^{k-1} + 1$, $3^{L-1} \ge 3^{2^{k-1}} \ge 2^{k+2}$. Thus **$L_0 = 3$** satisfies $(\star)$ for all $b \ge 3$.

**Step 2 (Exact $2$-adic parameterization and greedy proofs of the three extremizers).** Extend $p$ continuously to $\mathbb{Z}_2 \setminus \{0\}$ by setting $p(2^v u) := \frac{(u \bmod 4) - 1}{2}$ for $u \in \mathbb{Z}_2^\times$. Because $p(n + k)$ depends only on $k \bmod 2^{v_2(n + k) + 2}$, compactness of $\mathbb{Z}_2$ implies that the paperfolding subshift $X_{\mathrm{PF}} = \overline{\{S^k(\mathbf{p}) : k \ge 0\}}$ consists precisely of all sequences $\omega_n = p(n + \alpha)$ ($\alpha \in \mathbb{Z}_2$), with a single free bit $\omega_m \in \{0, 1\}$ whenever $-\alpha = m \in \mathbb{Z}_{\ge 1}$ (realized by $k_r = -m + 2^r \to \alpha$ giving $0$ and $k_r' = -m + 3 \cdot 2^r \to \alpha$ giving $1$).

1. **Global minimum $\min X_{\mathrm{PF}} = 0 \cdot \mathbf{p}$ ($\alpha = -1$, free bit $\omega_1 = 0$, value $P_b / b$):**
   Let $\omega \in X_{\mathrm{PF}}$ satisfy $\omega \le_{\mathrm{lex}} 0 \cdot \mathbf{p} = \mathtt{0001\dots}$. Since $\omega_1 = \omega_3 = 0$, $\alpha$ must be odd (otherwise $1 + \alpha$ and $3 + \alpha$ are consecutive odd numbers, forcing $\{\omega_1, \omega_3\} = \{0, 1\}$). Then $2 + \alpha$ is odd and $\omega_2 = 0$ forces $2 + \alpha \equiv 1 \pmod 4$, i.e. $\alpha \equiv -1 \pmod 4$. Inductively suppose $\alpha \equiv -1 \pmod{2^k}$ ($k \ge 2$) and write $\alpha = -1 + c \cdot 2^k$ ($c \in \mathbb{Z}_2$). For every $2 \le n \le 2^{k-1}$, $v_2(n - 1) \le k - 2$, so $n + \alpha \equiv n - 1 \pmod{4 \cdot 2^{v_2(n-1)}}$, forcing $\omega_n = p_{n-1} = (0 \cdot \mathbf{p})_n$. At $n = 2^{k-1} + 1$, $n + \alpha = 2^{k-1}(1 + 2c) \ne 0$: if $c$ is odd, then $1 + 2c \equiv 3 \pmod 4$, giving $\omega_{2^{k-1}+1} = 1 > 0 = p_{2^{k-1}}$, contradiction. Thus $c$ is even, so $\alpha \equiv -1 \pmod{2^{k+1}}$. By induction, $\alpha = -1$ and $\omega = 0 \cdot \mathbf{p}$.
2. **Minimum of $X_{\mathrm{PF}} \cap [\mathtt{001}]$ is $\mathbf{p}$ ($\alpha = 0$, value $P_b$):**
   Let $\omega \in X_{\mathrm{PF}} \cap [\mathtt{001}]$ satisfy $\omega \le_{\mathrm{lex}} \mathbf{p} = \mathtt{0010\dots}$. If $\alpha$ were odd, $\omega_2 = 0$ would force $2 + \alpha \equiv 1 \pmod 4$, hence $4 + \alpha \equiv 3 \pmod 4$ (odd, nonzero), giving $\omega_4 = 1 > 0 = p_4$, contradiction. Thus $\alpha$ is even, and $\omega_1 = 0$ forces $1 + \alpha \equiv 1 \pmod 4$, i.e. $\alpha \equiv 0 \pmod 4$. Inductively assume $\alpha = c \cdot 2^k$ ($k \ge 2$): for $1 \le n < 2^{k-1}$, $v_2(n) \le k - 2$ forces $\omega_n = p_n$; at $n = 2^{k-1}$, $n + \alpha = 2^{k-1}(1 + 2c) \ne 0$ gives $\omega_{2^{k-1}} = 1 > 0 = p_{2^{k-1}}$ whenever $c$ is odd. Thus $c$ is even, $\alpha \equiv 0 \pmod{2^{k+1}}$, so $\alpha = 0$ and $\omega = \mathbf{p}$.
3. **Global maximum $\max X_{\mathrm{PF}} = (p(n - \frac{1}{3}))_{n \ge 1} = (1 - p_{3n - 1})_{n \ge 1}$ ($\alpha = -\frac{1}{3}$, value $P_b^{(-1/3)}$):**
   First note that $3(n - \frac{1}{3}) = 3n - 1$ has the same $2$-adic valuation as $n - \frac{1}{3}$, and multiplying the odd part by $3 \equiv -1 \pmod 4$ exchanges residue classes $1 \leftrightarrow 3 \pmod 4$, so $b_n := p(n - \frac{1}{3}) = 1 - p_{3n - 1}$ for every $n \ge 1$. Write $s_k := \frac{4^k - 1}{3}$ ($s_1 = 1, s_2 = 5, \dots$, so $s_k \to -\frac{1}{3}$ in $\mathbb{Z}_2$). Let $\omega \in X_{\mathrm{PF}}$ satisfy $\omega \ge_{\mathrm{lex}} \mathbf{b}$. Since $\mathbf{b}$ starts `111...`, $\omega_1 = \omega_3 = 1$ forces $\alpha$ odd, and $\omega_2 = 1$ forces $2 + \alpha \equiv 3 \pmod 4$, i.e. $\alpha \equiv 1 = s_1 \pmod 4$.

   Inductively assume $\alpha \equiv s_k \pmod{4^k}$ ($k \ge 1$) and write $\alpha \equiv s_k + c_0 4^k + c_1 2 \cdot 4^k \pmod{4^{k+1}}$ with $c_0, c_1 \in \{0, 1\}$.
   - Set $n_1 := 2^{2k-1} - s_k = \frac{2^{2k-1} + 1}{3}$. For every $1 \le n < n_1$, we have $s_k < n + s_k < 2^{2k-1}$, so $v_2(n + s_k) \le 2k - 2$, forcing $\omega_n = b_n$. At $n = n_1$, $n_1 + \alpha \equiv 2^{2k-1}(1 + 2 c_0) \pmod{2^{2k+1}}$ gives $\omega_{n_1} = c_0$, whereas $b_{n_1} = p(\frac{2^{2k-1}}{3}) = 1$ (since $3^{-1} \equiv 3 \pmod 4$). Thus $\omega \ge_{\mathrm{lex}} \mathbf{b}$ forces **$c_0 = 1$**, i.e. $\alpha \equiv s_{k+1} + c_1 2^{2k+1} \pmod{4^{k+1}}$.
   - Set $n_2' := 3 \cdot 4^k - s_{k+1} = \frac{5 \cdot 4^k + 1}{3}$. For every $1 \le n < n_2'$ with $v_2(n + s_{k+1}) \le 2k - 1$, $4 \cdot 2^{v_2(n+s_{k+1})} \le 2^{2k+1}$, forcing $\omega_n = b_n$. Since $4^k < s_{k+1} < 2 \cdot 4^k$, the ONLY $n \in [1, n_2')$ with $v_2(n + s_{k+1}) \ge 2k$ is $n_2 := 2 \cdot 4^k - s_{k+1}$, where $b_{n_2} = p(\frac{2 \cdot 4^k}{3}) = 1$ (so $\omega_{n_2}$ cannot strictly exceed $b_{n_2}$). At $n = n_2'$, $n_2' + \alpha \equiv 4^k(3 + 2 c_1) \pmod{4^{k+1}}$ gives $\omega_{n_2'} = 1 - c_1$, whereas $b_{n_2'} = p(\frac{5 \cdot 4^k}{3}) = 1$ (since $5 \cdot 3^{-1} \equiv 3 \pmod 4$). Thus $\omega \ge_{\mathrm{lex}} \mathbf{b}$ forces **$c_1 = 0$**, i.e. $\alpha \equiv s_{k+1} \pmod{4^{k+1}}$.

   By induction, $\alpha = -\frac{1}{3}$ uniquely, proving $\max X_{\mathrm{PF}} = \mathbf{b}$.

**Step 3 (Quartic Mahler functional equation for $P_b^{(-1/3)}$).** Splitting $b_n = 1 - p_{3n - 1}$ modulo $4$ and $8$:
- $n = 4m + 2$: $3n - 1 = 12m + 5 \equiv 1 \pmod 4 \implies b_{4m+2} = 1$;
- $n = 4m + 4$: $3n - 1 = 12m + 11 \equiv 3 \pmod 4 \implies b_{4m+4} = 0$;
- $n = 8r + 1$: $3n - 1 = 2(12r + 1) \implies b_{8r+1} = 1$; $n = 8r + 5$: $3n - 1 = 2(12r + 7) \implies b_{8r+5} = 0$;
- $n = 4m + 3$: $3n - 1 = 4(3(m + 1) - 1) \implies b_{4m+3} = b_{m+1}$.

Hence $f(q) := \sum_{n=1}^\infty b_n q^n$ obeys the exact quartic Mahler functional equation for $|q| < 1$ (interpreted at $q = 0$ by continuity)
$$
f(q) = \frac{q^2}{1 - q^4} + \frac{q}{1 - q^8} + q^{-1} f(q^4),
$$
and iterating yields (4.3) (certified to $2^{-160}$ at $b = 2$ in `verify_theorem_4`, part 4f, where the omitted terms start at exponent $171$ and have sum $\le 2^{-170}$).

**Step 4 (Exact finite-depth audits).**
- *At $b = 2$ ($L_0 = 5$, 18 cylinders):* Here $b_{\mathtt{11100}} = P_2^{(-1/3)}$ ($F = 1$, $g = 1 - P_2^{(-1/3)}$) and $a_{\mathtt{00100}} = P_2$ ($F = \mu_{\mathrm{PF}}([\mathtt{000}]) = \frac{1}{16}$, $g = \frac{1}{16} - P_2$ — note that $a_{\mathtt{00100}}$ beats $x_{\min} = P_2 / 2$ because $\frac{1}{16} - P_2 \approx -0.09568 < -0.07909 \approx -P_2 / 2$). Auditing all 18 cylinders of $\mathcal{L}_5(\mathrm{PF})$ at depth $16$ (`verify_theorem_4`, part 4g) certifies strict separation for all other endpoints, yielding $D_\infty(P_2; 2) = (1 - P_2^{(-1/3)}) - (\frac{1}{16} - P_2) = \frac{15}{16} + P_2 - P_2^{(-1/3)}$.
- *At $b \ge 3$ ($L_0 = 3$, 8 cylinders):* Here the global extrema revert to $a_{\mathtt{000}} = x_{\min} = P_b / b$ ($g = -P_b / b$) and $b_{\mathtt{111}} = x_{\max} = P_b^{(-1/3)}$ ($g = 1 - P_b^{(-1/3)}$). For $w \ne \mathtt{000}$, the prefix upper bound $a_w \le \sum_{i=1}^3 w_i b^{-i} + \frac{1}{b^3(b - 1)}$ decreases strictly with $b \ge 3$. For $w \ne \mathtt{111}$, because $x_{\max} = P_b^{(-1/3)}$ begins $\mathtt{11100\dots}$ ($b_1, \dots, b_5 = 1, 1, 1, 0, 0$), we have $x_{\max} \le \sum_{i=1}^3 b^{-i} + \sum_{i=6}^\infty b^{-i}$ and $b_w \ge \sum_{i=1}^3 w_i b^{-i}$, giving the nonnegative-term upper envelope
  $$
  x_{\max} - b_w \le \sum_{i=1}^3 (1 - w_i) b^{-i} + \sum_{i=6}^\infty b^{-i} = \sum_{i=1}^3 (1 - w_i) b^{-i} + \frac{1}{b^5(b - 1)},
  $$
  which decreases strictly with $b \ge 3$. Certifying both envelopes against $F(a_w)$ and $1 - F(b_w)$ at $b = 3$ (`verify_theorem_4`, part 4h) proves $g(a_w) > g(x_{\min})$ and $g(b_w) < g(x_{\max})$ for all $b \ge 3$, establishing $D_\infty(P_b; b) = 1 + \frac{1}{b} P_b - P_b^{(-1/3)}$.

**Step 5 (Transcendence of $D_\infty(P_b; b)$ — `Paper proof` + `External input`).** Individual transcendence of $P_b$ and $P_b^{(-1/3)}$ does not by itself imply transcendence (or even irrationality) of their difference. Let $\delta_b := P_2 - P_2^{(-1/3)}$ at $b = 2$ and $\delta_b := \frac{1}{b} P_b - P_b^{(-1/3)}$ at $b \ge 3$, so $\delta_b = \sum_{n=1}^\infty c_n b^{-n}$ with $c_n := u_n - v_n \in \{-1, 0, 1\}$, where $\mathbf{u}$ has $2$-adic parameter $\alpha_1 = 0$ (at $b = 2$) or $\alpha_1 = -1$ with initial free bit $u_1 = 0$ (at $b \ge 3$) and $\mathbf{v}$ has parameter $\alpha_2 = -\frac{1}{3}$.
- *Irrationality of $\delta_b$:* Fix any integer $m \ge 1$ and consider the two sequences of simultaneous shifts $N_r^{(0)} := -m - \alpha_1 + 2^r$ and $N_r^{(1)} := -m - \alpha_1 + 3 \cdot 2^r$ ($r$ sufficiently large). On $\mathbf{u}$, position $m$ experiences the singular hole $m + \alpha_1 + N_r^{(\epsilon)} = (1 + 2\epsilon) 2^r$, giving bit $0$ for $\epsilon = 0$ and bit $1$ for $\epsilon = 1$, while every other position $n \ne m$ stabilizes to the same value $p(n - m)$ for large $r$. On $\mathbf{v}$, because $\alpha_2 - \alpha_1 \in \{-\frac{1}{3}, \frac{2}{3}\}$ is **nonintegral**, $n - m + \alpha_2 - \alpha_1 \ne 0$ for every $n \ge 1$, so $\mathbf{v}$ has no hole and $S^{N_r^{(0)}} \mathbf{v}$ and $S^{N_r^{(1)}} \mathbf{v}$ converge to the exact same ray $\mathbf{v}^*$. Therefore the circle orbit closure $\overline{\{\{b^N \delta_b\} : N \ge 0\}} \subset \mathbb{T}$ contains two distinct accumulation points differing by $b^{-m} \pmod 1$. Since $m \ge 1$ is arbitrary, the base-$b$ orbit of $\delta_b$ is infinite, whereas every rational number has a finite orbit; hence $\delta_b \notin \mathbb{Q}$.
- *$2$-automaticity of canonical base-$b$ digits and transcendence:* The sequence $(p_n)$ is $2$-automatic by its valuation formula, and $2$-automatic sequences are closed under index shifts ($n \mapsto n - 1$) and linear-index subsequences ($n \mapsto 3n - 1$), so $(c_n)_{n \ge 1} = (u_n - v_n)_{n \ge 1}$ is $2$-automatic. For every $n \ge 1$, the signed tail $\tau_{n+1} := \sum_{k > n} c_k b^{n-k}$ satisfies $|\tau_{n+1}| < 1$ and $\tau_{n+1} \ne 0$ (strictly even at $b = 2$, since $|\tau_{n+1}| = 1$ or $\tau_{n+1} = 0$ would force $(c_k)_{k > n}$ constant $\pm 1$ or $0$, making $\delta_b$ rational), and its sign equals that of the first nonzero following coefficient $c_k$ ($k > n$). Setting the borrow bit $\beta_n := \mathbf{1}\{\tau_{n+1} < 0\} \in \{0, 1\}$, we obtain canonical base-$b$ digits $d_n(\delta_b) = c_n + b \beta_{n-1} - \beta_n \in \{0, \dots, b - 1\}$. Because $\beta_n = 1 \iff \exists k > n\,(c_k = -1 \wedge \forall j\,(n < j < k \implies c_j = 0))$ is first-order definable over $2$-automatic predicates, addition, and order in $\mathrm{FO}(\mathbb{N}, +, V_2)$, the borrow sequence $(\beta_n)$ — and hence $(d_n(\delta_b))$, and after adding the rational constant $\frac{15}{16}$ or $1$ (affecting at most finitely many digits) the canonical base-$b$ expansion of $D_\infty(P_b; b)$ — is $2$-automatic (Büchi–Bruyère theorem; Allouche–Shallit 2003, §14.4). By Adamczewski–Bugeaud (2007, Theorem 1.1, `External input`), every irrational $k$-automatic real number is transcendental, so $D_\infty(P_b; b)$ is transcendental for every $b \ge 2$. $\square$

---

## 5. Exact Rational Discrepancy of the Fibonacci Word Constant $\Phi_b$

In sharp contrast to the transcendental discrepancies of the automatic constants $\tau_b, Y_b, \rho_b, P_b$, Theorem 1.2 reveals that the Fibonacci Sturmian constant has an **exact rational** discrepancy across every radix $b \ge 2$.

### Theorem 5.1 (Universal Sturmian lower bound and exact Fibonacci rational discrepancy — `Paper proof` + `Finite certificate`)

For any irrational $\alpha \in (0, 1)$ and integer $b \ge 2$, let $x_{\alpha, b} := \sum_{n=1}^\infty s_n(\alpha) b^{-n}$ be the Sturmian constant with characteristic word $s_n(\alpha) := \lfloor (n+1)\alpha \rfloor - \lfloor n\alpha \rfloor \in \{0, 1\}$.

1. **Universal Sturmian lower bound:** For every irrational $\alpha \in (0, 1)$ and every integer $b \ge 2$,
   $$
   D_\infty(x_{\alpha, b};\; b) \ge 1 - \frac{1}{b}. \tag{5.1}
   $$
2. **Exact Fibonacci word discrepancy:** For $\alpha = \phi^{-1} = \frac{\sqrt{5} - 1}{2}$, letting $\Phi_b := x_{\phi^{-1}, b}$ be the Fibonacci word constant (fixed point of $1 \mapsto 10, 0 \mapsto 1$), we have the **exact rational identity** for **every** integer $b \ge 2$:
   $$
   D_\infty(\Phi_b;\; b) = 1 - \frac{1}{b}. \tag{5.2}
   $$

**Proof.** *(1)* For any intercept $\rho \in [0, 1)$, let $s_n(\alpha, \rho) := \lfloor (n+1)\alpha + \rho \rfloor - \lfloor n\alpha + \rho \rfloor$ ($n \ge 0$). Its cumulative digit sums are $\sum_{j=0}^{m-1} s_j(\alpha, \rho) = \lfloor m\alpha + \rho \rfloor$ ($m \ge 1$), which are nondecreasing in $\rho \in [0, 1)$; hence for $\rho_1 < \rho_2$, the first index $m$ where $\lfloor m\alpha + \rho_1 \rfloor < \lfloor m\alpha + \rho_2 \rfloor$ gives the first differing bit $s_{m-1}(\alpha, \rho_1) = 0 < 1 = s_{m-1}(\alpha, \rho_2)$, proving that the intercept coding is lexicographically monotone (Lothaire 2002, Ch. 2, §§2.1–2.2). Taking the endpoint limits $\rho \downarrow 0$ and $\rho \uparrow 1$ yields $\min X_\alpha = 0 \cdot \mathbf{c}_\alpha$ and $\max X_\alpha = 1 \cdot \mathbf{c}_\alpha$, where $\mathbf{c}_\alpha = (s_n(\alpha))_{n \ge 1}$ is the characteristic Sturmian word. Cylinder masses $\mu_\alpha([u])$ are the lengths of the partition intervals of $\mathbb{T}$ cut by $\{-j\alpha \bmod 1 : 0 \le j \le |u|\}$; because $\alpha$ is irrational, the rotation by $\alpha$ is minimal and uniquely ergodic with atomless invariant measure (excluding eventually constant tails in $X_\alpha$), so $\pi$ is injective and $\nu_{\alpha, b} = \pi_* \mu_\alpha$ is atomless. Therefore $x_{\max} - x_{\min} = \pi(1\mathbf{c}_\alpha) - \pi(0\mathbf{c}_\alpha) = \frac{1}{b}$, so the outer open gap $(x_{\max}, 1) \cup [0, x_{\min})$ of total length $1 - \frac{1}{b}$ has $\nu_{\alpha, b}$-measure $0$, immediately giving $D_\infty(x_{\alpha, b}; b) \ge g(x_{\max}) - g(x_{\min}) = (1 - x_{\max}) - (-x_{\min}) = 1 - \frac{1}{b}$.

*(2)* Let $F_1 = 1, F_2 = 1, F_3 = 2, F_4 = 3, F_5 = 5, \dots$ be the Fibonacci numbers. In the Fibonacci Sturmian subshift $X_{\phi^{-1}}$ (where $\mathtt{00}$ is forbidden), the cylinder masses of length $L$ are the gap lengths of the circle partition $\{0, -\phi^{-1}, \dots, -L\phi^{-1}\} \bmod 1$, whose minimum gap is $\min_{1 \le j \le L} \|j\phi^{-1}\|$. Because the continued-fraction convergents of $\phi^{-1} = [0; 1, 1, 1, \dots]$ have denominators $F_2 = 1, F_3 = 2, F_4 = 3, F_5 = 5, \dots$ with $\|F_k \phi^{-1}\| = \phi^{-k}$, best approximation of the second kind (cf. Alessandri–Berthé 1998, §§1–2; Dekking 1992) gives the exact minimal cylinder measure
$$
\min_{u \in \mathcal{L}_L(\mathrm{Fib})} \mu([u]) = \min_{1 \le j \le L} \|j\phi^{-1}\| = \phi^{-k} \qquad \text{for } F_k \le L < F_{k+1} \quad (k \ge 2).
$$
Verify $(\star)$ with **$L_0 = 3$ for all $b \ge 2$**:
- $L = 4$ ($F_4 = 3 \le 4 < 5 = F_5$, $k = 4$): $\phi^{-4} = \frac{7 - 3\sqrt{5}}{2} > \frac{1}{8} = 2^{-3} \ge b^{-3}$ (equivalently $27 > 12\sqrt{5} \iff 729 > 720$).
- $L = 5, 6, 7$ ($k = 5$): $\phi^{-5} = \frac{-11 + 5\sqrt{5}}{2} > \frac{1}{16} = 2^{-4} \ge b^{-(L-1)}$ (equivalently $40\sqrt{5} > 89 \iff 8000 > 7921$).
- For every $k \ge 6$ and $L \ge F_k$: by induction $F_k - 1 \ge k$ (base $k = 6$: $F_6 - 1 = 7 > 6$), and $\phi < 2 \le b$, so $b^{L-1} \ge 2^{F_k - 1} \ge 2^k > \phi^k$. Thus $L_0 = 3$ satisfies $(\star)$ for every $b \ge 2$.

Now apply Theorem 1.2 at $L_0 = 3$. The $4$ legal words of $\mathcal{L}_3(\mathrm{Fib})$ in lexicographic order with their exact frequencies in $\mathbb{Q}(\sqrt{5})$ are:
$$
\mathtt{010}\;(\phi^{-4}), \qquad \mathtt{011}\;(\phi^{-3}), \qquad \mathtt{101}\;(\phi^{-2}), \qquad \mathtt{110}\;(\phi^{-3}),
$$
summing to $\phi^{-4} + 2\phi^{-3} + \phi^{-2} = (\phi^{-4} + \phi^{-3}) + (\phi^{-3} + \phi^{-2}) = \phi^{-2} + \phi^{-1} = 1$. To prove $g(a_w) \ge g(x_{\min})$ and $g(b_w) \le g(x_{\max})$ for all $4$ words (where $x_{\min} = a_{\mathtt{010}}$ and $x_{\max} = b_{\mathtt{110}}$), six inequalities suffice:
1. $a_{\mathtt{011}} - x_{\min} < \frac{1}{b^3} \le \frac{1}{8} < \phi^{-4} = F(a_{\mathtt{011}})$: since $\mathtt{0111}$ is forbidden, $a_{\mathtt{011}}$ begins $\mathtt{011010\dots} < \frac{1}{b^2} + \frac{1}{b^3} + \frac{1}{b^5} + \frac{1}{b^6(b-1)}$ while $x_{\min} = 0\mathbf{c}_{\phi^{-1}}$ begins $\mathtt{010110\dots} > \frac{1}{b^2} + \frac{1}{b^4} + \frac{1}{b^5}$, so $a_{\mathtt{011}} - x_{\min} < \frac{1}{b^3} - \frac{1}{b^4} + \frac{1}{b^6(b-1)} < \frac{1}{b^3} \le \frac{1}{8} < \phi^{-4}$ for all $b \ge 2$.
2. $a_{\mathtt{101}} - x_{\min} < \phi^{-2} = F(a_{\mathtt{101}})$: since $1 \cdot x_{\min} = \mathtt{1010110\dots}$ is minimal in $[\mathtt{101}]$, $a_{\mathtt{101}} = \frac{1}{b} + \frac{1}{b} x_{\min}$ and $a_{\mathtt{101}} - x_{\min} = \frac{1}{b} - \frac{b-1}{b} x_{\min}$, which is $< \frac{1}{2}(1 - \frac{1}{4} - \frac{1}{16}) = \frac{11}{32} < \phi^{-2}$ at $b = 2$ and $< \frac{1}{3} < \phi^{-2}$ for all $b \ge 3$.
3. $a_{\mathtt{110}} - x_{\min} < x_{\max} - x_{\min} = \frac{1}{b} \le \frac{1}{2} < 1 - \phi^{-3} = F(a_{\mathtt{110}})$.
4. $x_{\max} - b_{\mathtt{010}} < x_{\max} - x_{\min} = \frac{1}{b} \le \frac{1}{2} < 1 - \phi^{-4} = 1 - F(b_{\mathtt{010}})$.
5. $x_{\max} - b_{\mathtt{011}} < x_{\max} - x_{\min} = \frac{1}{b} \le \frac{1}{2} < \phi^{-1} = 1 - F(b_{\mathtt{011}})$.
6. $x_{\max} - b_{\mathtt{101}} < \phi^{-3} = 1 - F(b_{\mathtt{101}})$: using the first six symbols $x_{\max} = 1\mathbf{c}_{\phi^{-1}} = \mathtt{110110\dots} < b^{-1} + b^{-2} + b^{-4} + b^{-5} + \frac{1}{b^6(b-1)}$ and $b_{\mathtt{101}} \ge \pi(\mathbf{c}_{\phi^{-1}}) = \pi(\mathtt{101101\dots}) > b^{-1} + b^{-3} + b^{-4} + b^{-6}$, we obtain
   $$
   x_{\max} - b_{\mathtt{101}} < b^{-2} - b^{-3} + b^{-5} - b^{-6} + \frac{1}{b^6(b - 1)}.
   $$
   This upper bound equals $\frac{5}{32} < \phi^{-3}$ at $b = 2$, and for every $b \ge 3$ it equals $b^{-2} - b^{-3}(1 - b^{-2} + \frac{b - 2}{b^3(b - 1)}) < b^{-2} \le \frac{1}{9} < \phi^{-3}$.

All 6 strict inequalities are certified in exact $\mathbb{Q}(\sqrt{5})$ arithmetic in [`scripts/phase42_wildcard_gemini.py`](../../scripts/phase42_wildcard_gemini.py) (`verify_theorem_5_and_falsifications`, part 5a). Therefore $D_\infty(\Phi_b; b) = g(x_{\max}) - g(x_{\min}) = 1 - \frac{1}{b}$ for every $b \ge 2$. $\square$

---

## 6. Honest Reporting of Three Falsified Hypotheses (§W6)

Wildcard exploration succeeds only when tempting generalizations are subjected to immediate exact refutation tests. Three natural hypotheses arose during this investigation and were rigorously **falsified** (each falsification producing a sharper exact theorem):

### 6.1 Falsified Hypothesis 1: Sturmian Discrepancy Plateau Conjecture

- **Initial hypothesis:** Exploratory finite measurements suggested $D_\infty(x_{\alpha, 2}; 2) = \frac{1}{2}$ not only for $\alpha = \phi^{-1}$ (proved in Theorem 5.1), but also for the four exploratory irrational slopes $\phi^{-2}$, $\sqrt{2} - 1$, $2 - \sqrt{2}$, and $\frac{\sqrt{5}-1}{4}$, prompting the question whether $D_\infty(x_{\alpha, 2}; 2) = \frac{1}{2}$ holds across an entire interval of irrational slopes $\alpha \in (0, 1)$.
- **Refutation (`Paper proof` + `Finite certificate`):** **FALSE — every rational slope $p/q \in (0, 1)$ is a strict Christoffel spike $> \frac{1}{2}$, so the plateau set $\mathcal{P}_2 := \{\alpha \in (0, 1) \setminus \mathbb{Q} : D_\infty(x_{\alpha, 2}; 2) = \frac{1}{2}\}$ has empty relative interior among irrationals.**
  - *Weak convergence to the Christoffel cycle:* Fix any reduced rational $p/q \in (0, 1)$ ($q \ge 2$, $\gcd(p, q) = 1$). For any finite word length $L$, the intercept partition of $[0, 1)$ for slope $\alpha$ has boundary points $\{-j\alpha \bmod 1 : 0 \le j \le L\}$, which converge as $\alpha \to p/q$ to the finite set $\{0, 1/q, \dots, (q-1)/q\}$. Away from this finite boundary set, the length-$L$ word $(s_0(\alpha, \rho), \dots, s_{L-1}(\alpha, \rho))$ is locally constant in $\alpha$ and agrees on each open subinterval $(m/q, (m+1)/q)$ ($0 \le m < q$) with the $m$-th cyclic shift of the Christoffel word of slope $p/q$. Thus all cylinder frequencies converge to those of the uniform atomic probability measure $\nu_{p/q, 2}$ supported on the periodic $q$-cycle of the base-$2$ Christoffel word, proving weak convergence $\nu_{\alpha, 2} \Rightarrow \nu_{p/q, 2}$ as $\alpha \to p/q$.
  - *Lower semicontinuity:* Given $\varepsilon > 0$, choose an arc $I = [u, v)$ whose endpoints avoid the $q$ atoms of $\nu_{p/q, 2}$ and satisfy $|\nu_{p/q, 2}(I) - |I|| > D(\nu_{p/q, 2}) - \varepsilon$. Since $u, v$ are continuity points of $\nu_{p/q, 2}$, weak convergence gives $\nu_{\alpha, 2}(I) \to \nu_{p/q, 2}(I)$, hence $\liminf_{\alpha \to p/q} D_\infty(x_{\alpha, 2}; 2) \ge D(\nu_{p/q, 2})$. In particular, every rational $p/q$ with $D(\nu_{p/q, 2}) > \frac{1}{2}$ has an open neighborhood of irrational slopes $\alpha$ with $D_\infty(x_{\alpha, 2}; 2) > \frac{1}{2}$.
  - *Universal strict-spike theorem for all reduced rationals $p/q \in (0, 1)$:* Computing the exact discrepancy of the smallest cycles in `scripts/phase42_wildcard_gemini.py` (part 5b) gives strict spikes above $\frac{1}{2}$:
    - $\alpha \to \frac{1}{2}$: periodic word $(\mathtt{01})^\infty$, orbit $\{\frac{1}{3}, \frac{2}{3}\}$, exact discrepancy $D = \mathbf{\frac{2}{3}} > \frac{1}{2}$;
    - $\alpha \to \frac{1}{3}$: periodic word $(\mathtt{001})^\infty$, orbit $\{\frac{1}{7}, \frac{2}{7}, \frac{4}{7}\}$, exact discrepancy $D = \mathbf{\frac{4}{7}} > \frac{1}{2}$;
    - $\alpha \to \frac{2}{5}$: periodic word $(\mathtt{00101})^\infty$, orbit $\{\frac{5}{31}, \frac{9}{31}, \frac{10}{31}, \frac{18}{31}, \frac{20}{31}\}$, exact discrepancy $D = \mathbf{\frac{16}{31}} > \frac{1}{2}$.
    More generally, for **every** reduced rational $p/q \in (0, 1)$ ($q \ge 2$), the minimum and maximum intercept words $w^{\min}, w^{\max}$ correspond to $m = 0$ ($\rho \in (0, 1/q)$) and $m = q - 1$ ($\rho \in ((q-1)/q, 1)$). Evaluating their cumulative digit sums $C_n(m) = \lfloor (np + m + \frac{1}{2})/q \rfloor$ ($0 \le n \le q$) gives $C_0(0) = C_0(q-1) = 0$, $C_n(q - 1) = C_n(0) + 1$ for every $1 \le n \le q - 1$ (since $q \nmid np$), and $C_q(0) = C_q(q - 1) = p$. Taking first differences shows that $w^{\max}$ and $w^{\min}$ differ **only** in positions $1$ (difference $+1$) and $q$ (difference $-1$) of each period! Hence their binary span is
    $$
    x_{\max}(p/q) - x_{\min}(p/q) = \frac{2^{-1} - 2^{-q}}{1 - 2^{-q}} = \frac{2^{q-1} - 1}{2^q - 1},
    $$
    so the outer open gap has $\nu_{p/q, 2}$-mass $0$ and length $\frac{2^{q-1}}{2^q - 1} > \frac{1}{2}$, proving $D(\nu_{p/q, 2}) \ge \frac{2^{q-1}}{2^q - 1} > \frac{1}{2}$ for every reduced $p/q \in (0, 1)$ (also verified for all $2 \le q \le 18$ in part 5b). Because reduced rationals are dense in $(0, 1)$, the plateau $\mathcal{P}_2$ has **empty relative interior** among irrationals; its exact Lebesgue measure and Hausdorff dimension remain `Open`.

### 6.2 Falsified Hypothesis 2: Non-Convergence of Regular Paperfolding $P_2 / 3$

- **Initial hypothesis:** Empirical binary digit frequencies of $P_2 / 3$ across prefixes $N = 2^{12}, \dots, 2^{18}$ oscillated visibly ($0.440, 0.455, 0.500, 0.525$), suggesting that the Fermat-order denominator $d = 3$ might destroy simple normality or even cause non-convergent frequencies for $P_2 / 3$ just as it did for $\tau_2 / 3$ ($f_1 = \frac{3}{8}$).
- **Refutation & Exact Resolution (`Paper proof` + `Finite certificate`):** **FALSE — $P_2 / 3$ IS binary simply normal with exact discrepancy $D_\infty(P_2 / 3; 2) = \frac{1}{3} D_\infty(P_2; 2)$, and the residue-class character sums decay at power-saving rate $O(Q^{\log_2 \sqrt{3} - 1}) \approx O(Q^{-0.2075})$!**
  *Complete proof:* Let $R_n := \sum_{j=1}^n p_j 2^{n-j} \bmod 3 = \lfloor 2^n P_2 \rfloor \bmod 3$ be the mod-$3$ carry remainder of $P_2 / 3$, and let $S_m := \sum_{j=1}^m p_j$ be the prefix sum of $\mathbf{p}$. Since $2^{2m - j} \equiv (-1)^j \pmod 3$, grouping even and odd indices in $R_{2m}$ gives
  $$
  R_{2m} \equiv \sum_{k=1}^m p_{2k} \cdot 1 - \sum_{k=1}^m p_{2k - 1} \pmod 3.
  $$
  Using $p_{2k} = p_k$ and the alternating odd-position law $p_{4r+1} = 0, p_{4r+3} = 1$ (so $\sum_{k=1}^m p_{2k-1} = \lfloor m / 2 \rfloor$), we obtain the exact identity (certified for $1 \le m \le 500$ in `verify_theorem_5_and_falsifications`, part 5c):
  $$
  R_{2m} \equiv S_m + 2\lfloor m/2 \rfloor \pmod 3. \tag{6.1}
  $$
  Crucially, $S_{2m} = S_m + \lfloor m/2 \rfloor$ and $S_{2m+1} = S_m + \lfloor (m+1)/2 \rfloor$. Letting $\omega := e^{2\pi i / 3}$, for any $u \ge 0$ and $j \ge 0$ define the dyadic-interval sum vector $\vec{w}_{u, j} \in \mathbb{C}^6$ by $(\vec{w}_{u, j})_r := \sum_{2^j u \le m < 2^j(u + 1),\; m \equiv r \pmod 6} \omega^{S_m}$ ($r \in \mathbb{Z}/6\mathbb{Z}$). At $j = 0$, $\vec{w}_{u, 0} = \omega^{S_u} \mathbf{e}_{u \bmod 6}$, and binary splitting $m \mapsto 2m, 2m + 1$ yields the exact linear recursion $\vec{w}_{u, j+1} = M \vec{w}_{u, j}$, where $M \in M_6(\mathbb{Z}[\omega])$ has entries $M_{2r \bmod 6,\, r} += \omega^{\lfloor r/2 \rfloor}$ and $M_{(2r+1) \bmod 6,\, r} += \omega^{\lfloor (r+1)/2 \rfloor}$.
  Computing the exact characteristic polynomial of $M$ over $\mathbb{Z}[\omega]$ via Faddeev–LeVerrier in `scripts/phase42_wildcard_gemini.py` (part 5c) yields the exact factorization:
  $$
  \det(x I - M) = \bigl(x - (1 - \omega)\bigr)\bigl(x - (1 + \omega)\bigr)\bigl(x^4 - (3 + \omega) x^2 + 3(1 + \omega)\bigr). \tag{6.2}
  $$
  The first two roots are $\lambda_1 = 1 - \omega = \sqrt{3}\, e^{-i\pi/6}$ ($|\lambda_1| = \sqrt{3}$) and $\lambda_2 = 1 + \omega = e^{i\pi/3}$ ($|\lambda_2| = 1$). For the quartic factor $y^2 - (3 + \omega) y + 3(1 + \omega) = 0$ ($y = x^2$), we have $|3 + \omega|^2 = 9 - 3 + 1 = 7$ and discriminant $\Delta = (3 + \omega)^2 - 12(1 + \omega) = -4 - 7\omega$ with $|\Delta|^2 = 16 - 28 + 49 = 37$. By two exact integer inequalities certified in part 5c:
  $$
  144 \cdot 7 = 1008 < 1024 = 32^2 \implies 12\sqrt{7} < 32 \implies (6 - \sqrt{7})^2 = 43 - 12\sqrt{7} > 11,
  $$
  and $11^2 = 121 > 37 > \sqrt{37} = |\Delta|$, hence $\sqrt{|\Delta|} < 6 - \sqrt{7}$, so every root $y$ satisfies $|y| \le \frac{|3+\omega| + \sqrt{|\Delta|}}{2} < 3$, i.e. $|x| < \sqrt{3} < 2$.
  Therefore the spectral radius of $M$ is $\rho(M) = \sqrt{3} < 2$, attained at the **simple** dominant eigenvalue $\lambda_1 = \sqrt{3}\, e^{-i\pi/6}$, so $\|M^j\| = O((\sqrt{3})^j)$ with no polynomial factor. Since $\vec{w}_{u, j} = M^j(\omega^{S_u} \mathbf{e}_{u \bmod 6})$ has uniformly bounded initial norm, $\|\vec{w}_{u, j}\|_\infty = O((\sqrt{3})^j)$ uniformly over all $u \ge 0$ and $j \ge 0$. Decomposing any prefix $[0, Q)$ into at most $\lfloor \log_2 Q \rfloor + 1$ dyadic intervals $[2^{j_i} u_i, 2^{j_i}(u_i + 1))$ of distinct lengths $2^{j_i} \le Q$ gives
  $$
  \sum_{\substack{0 \le m < Q \\ m \equiv r \pmod 6}} \omega^{S_m} = O\bigl(Q^{\log_2 \sqrt{3}}\bigr) \qquad (r \in \mathbb{Z}/6\mathbb{Z}).
  $$
  (This power-saving upper bound $O(Q^{\frac{1}{2}\log_2 3 - 1}) \approx O(Q^{-0.2075})$ on normalized character sums is consistent with the slow finite-sample swings observed at $N = 2^{12}, \dots, 2^{18}$; note, however, that the eigenvalue argument $-\pi/6$ and this Fourier upper bound alone do not establish a nonzero leading digit-count oscillation or an exact period $12$ in $\log_2 N$, which would require additionally computing the eigenprojection onto $\lambda_1$ and summing the contributions of all phases.)

  To pass to the full limit measure of $\{2^n (P_2 / 3)\} = (R_n + \{2^n P_2\})/3$, first iterate $S_{2m} = S_m + \lfloor m/2 \rfloor$ by induction on $t \ge 1$ to obtain $S_{2^t q} = S_q + \lfloor q/2 \rfloor + (2^{t-1} - 1) q$. Substituting $m = 2^{K - 1} q$ ($t = K - 1 \ge 1$) into (6.1) yields
  $$
  R_{2^K q} \equiv S_{2^{K-1} q} - 2^{K-2} q = S_q + \lfloor q/2 \rfloor + (2^{K-2} - 1) q - 2^{K-2} q = S_q + \lfloor q/2 \rfloor - q \pmod 3 \qquad (K \ge 2,\; q \ge 0),
  $$
  also checked directly for $K \in \{2, 3, 4\}$ in part 5c. Recall that the binary tail $\{2^n P_2\} = \sum_{i=1}^\infty p_{n+i} 2^{-i}$ paired with $R_n$ begins at $p_{n+1}$. Fix any word length $L \ge 1$ and any $K \ge 2$ with $2^K > L$, and restrict to the $2^K - L$ phases $0 \le j \le 2^K - L - 1$ (discarding the $L$ boundary phases $j \in \{2^K - L, \dots, 2^K - 1\}$). For every $m \in \{1, \dots, 2^K - 1\}$, we have $v_2(m) \le K - 2$ (so $p_{2^K q + m} = p_m$) except at $m = 2^{K - 1}$ (where $p_{2^K q + 2^{K-1}} = q \bmod 2$). Since $j + i \in \{1, \dots, 2^K - 1\}$ for all $1 \le i \le L$, the $L$-word $(p_{2^K q + j + i})_{1 \le i \le L}$ depends solely on $j$ and $q \bmod 6$, while $R_{2^K q + j} \equiv 2^j R_{2^K q} + \sum_{s=1}^j 2^{j - s} p_{2^K q + s} \equiv 2^j S_q + C_{K, j}(q \bmod 6) \pmod 3$. Since $2^j \equiv \pm 1 \pmod 3$, for both nontrivial characters $a \in \{1, 2\}$ mod $3$ the exponential sum $\sum_{q < Q,\, q \equiv r \pmod 6} \omega^{a R_{2^K q + j}} = O(Q^{\log_2 \sqrt{3}}) = o(Q)$, so $R_{2^K q + j} \bmod 3$ equidistributes uniformly on $\mathbb{Z}/3\mathbb{Z}$ independently of the $L$-word. Averaging over $0 \le j \le 2^K - L - 1$ (discarding at most $L$ phases, error $\le L / 2^K$) and letting $K \to \infty$ proves that $\{2^n (P_2 / 3)\}$ converges weakly to the $3$-fold uniform tiling $\nu_{\mathrm{PF}}^{(3)}$, yielding $D_\infty(P_2 / 3; 2) = \frac{1}{3} D_\infty(P_2; 2)$ and binary simple normality $f_0(P_2 / 3; 2) = F_{\mathrm{PF}}^{(3)}(1/2) = \frac{1 + F_{\mathrm{PF}}(1/2)}{3} = \frac{1 + 1/2}{3} = \frac{1}{2}$. $\square$

### 6.3 Falsified Hypothesis 3: Putative $2$-adic Index $-10/3$ for Rudin–Shapiro $x_+^{\mathrm{RS}}$

- **Initial hypothesis:** Analogous to Paperfolding's exact $2$-adic maximizer $\alpha = -1/3$, matching initial digits of the Rudin–Shapiro maximizer $b_{\mathtt{010010}}$ against $2$-adic shifts of $\mathbf{a}$ suggested a putative $2$-adic index $n_+ = -10/3 \in \mathbb{Z}_2$, tested under zero-based indexing via $a_{((-10/3) \bmod 2^K + n) \bmod 2^K}$ for large even $K$ (with $a_{(-10/3) \bmod 2^K} = 0$, so subtracting the offset-$0$ parity gives the same sequence).
- **Refutation (`Finite certificate`):** Direct exact evaluation at $K = 100, 102, 104$ (`verify_theorem_5_and_falsifications`, part 5d) shows that $a_{((-10/3)\bmod 2^K + n)\bmod 2^K}$ matches the true binary maximizer $\mathtt{01001011100010} \cdot \overline{\mathbf{a}}$ on the first **30** bits ($0 \le n \le 29$) and **first disagrees at bit 31** (zero-based index $n = 30$). Inspecting the symbolic preimages under $\sigma_{\mathrm{RS}}$ instead produced the independent, completely rigorous symbolic proof in Theorem 4.1: $\max(X_{\mathrm{RS}}^{\mathrm{sym}} \cap \phi^{-1}[\mathtt{010010}]) = S^2(\sigma_{\mathrm{RS}}^4(B \cdot M_D)) = \mathtt{ACABDBDCDBABDB} \cdot M_D$, yielding $D_\infty(\rho_2; 2) = (797 + \rho_2)/8192$.

---

## 7. Evidence Ledger, Provisional Literature Positioning, and Follow-Up Recommendations (§W5)

### 7.1 Complete Evidence & Verification Ledger

All finite certificates are verified by running `python -B scripts/phase42_wildcard_gemini.py` (0 float/complex literals, 0 `/` true division, 0 `**` power operator, 0 `math`/`float` imports or calls, 1,864 reported checks, with directed floor/ceiling decimal formatting on all printed enclosures).

| Result | Main Statement | Evidence Label | Verifier Section & Reported Checks |
|---|---|---|---|
| Theorem 1 (Lemma 1.1, Thm 1.2, Cor 1.3) | Finite-Depth Extremal-Endpoint Principle under $\mu([u]) \ge b^{-(L-1)}$ ($L > L_0$) | `Paper proof` | General analytic theorem |
| Theorem 2.3 & Cor 2.4 | Exact $D_\infty(x_{b,c_0,c_1}; b) = \max(1 - \Delta(1 - Y_b), \frac{\Delta}{b} Y_b)$, $D_\infty(\tau_b; b) = Y_b$, three-regime $D_\infty(Y_b; b) \in \{Y_2, \frac{2}{3}Y_3, 2Y_b - 1\}$ | `Paper proof` + `Finite certificate` (`External input` for transcendence) | `verify_theorem_2` (182 reported checks) |
| Theorem 3.1 (Part A) | Non-dyadic-order commutator $C = -2(-1)^t\mathbf{1}$, exact $d$-fold tiling, $D_\infty(Y_b/d; b) = D_\infty(Y_b; b)/d$, binary simple normality of $Y_2/d, \tau_2/d$ | `Paper proof` + `Finite certificate` | `verify_theorem_3` parts 3a–3b (905 reported checks; commutator sampled on 12 pairs, SCCs exhaustive on 4 components) |
| Theorem 3.2 (Part B) & Theorem 3.3 (Part C) | Dyadic-order cancellation $b^{2^k-1} Y_b/d = m Y_{b^{2^k}}$, $D_\infty(Y_2/D_k(2); 2) \to 1$, $\lim D_\infty(Y_2/(2^{2^k}-1); 2) = \frac{1}{2}$, eight certified Fermat-order $f_1(\tau_2/d) \ne \frac{1}{2}$, mixed-denominator formula $D_\infty(Y_b/(d_{\mathrm{F}} d_{\mathrm{nf}}); b) = D_\infty(Y_b/d_{\mathrm{F}}; b)/d_{\mathrm{nf}}$, universal limit existence for $\tau_b/d$, infimum $0$ / supremum $1$ at $\operatorname{Dim}_{FS} = 0$ and outside $K_b$ | `Paper proof` + `Finite certificate` (`External input` for $\operatorname{Dim}_{FS}$) | `verify_theorem_3` parts 3c–3f (39 reported checks, incl. mixed-denominator CRT & $X_2$ counterexamples) |
| Theorem 4.1 | Rudin–Shapiro $\rho_b$: exact binary order $3$, $D_\infty(\rho_2; 2) = (797 + \rho_2)/8192$, $D_\infty(\rho_b; b) = \frac{b-2}{b-1} + \frac{2}{b}\rho_b$ ($b \ge 3$) | `Paper proof` + `Finite certificate` (`External input` for $\operatorname{Dim}_{FS}$ & transcendence) | `verify_theorem_4` parts 4a–4d (121 reported checks) |
| Theorem 4.2 | Regular paperfolding $P_b$: exact binary order $2$, $D_\infty(P_2; 2) = \frac{15}{16} + P_2 - P_2^{(-1/3)}$, $D_\infty(P_b; b) = 1 + \frac{1}{b}P_b - P_b^{(-1/3)}$ ($b \ge 3$), quartic Mahler equation, transcendence of $D_\infty(P_b; b)$ | `Paper proof` + `Finite certificate` (`External input` for $\operatorname{Dim}_{FS}$, transcendence, & $4L$ sharpness) | `verify_theorem_4` parts 4e–4h (67 reported checks) |
| Theorem 5.1 | Universal Sturmian lower bound $1 - 1/b$; exact Fibonacci rational discrepancy $D_\infty(\Phi_b; b) = 1 - 1/b$ for all $b \ge 2$ | `Paper proof` + `Finite certificate` | `verify_theorem_5_and_falsifications` part 5a (19 reported checks) |
| §6.1–§6.3 Falsifications | Christoffel rational-limit spikes $\{\frac{2}{3}, \frac{4}{7}, \frac{16}{31}\}$ & universal span ($q \le 18$); exact $P_2/3$ $\mathbb{Z}[\omega]$ characteristic polynomial and $\rho(M) = \sqrt{3} < 2$; bit-31 refutation of $-10/3$ for Rudin–Shapiro | `Paper proof` + `Finite certificate` | `verify_theorem_5_and_falsifications` parts 5b–5d (531 reported checks) |

### 7.2 Provisional Literature Context

- **Extremal Thue–Morse words:** Allouche–Cosnard (1983) studied $\mathbf{t}$ and $S(\mathbf{t})$ as distinguished sequences in the **kneading order** of unimodal maps, which is distinct from extremality in the lexicographic subshift order. In the lexicographic order on infinite overlap-free binary words, Berstel (1994) already showed that the greatest infinite overlap-free word starting with $0$ is $\mathbf{t}$, as recorded in Allouche–Currie–Shallit (1998) (who also note that the least infinite overlap-free binary word differs from $\min X_{\mathrm{TM}} = S(\overline{\mathbf{t}})$).
- **Transcendence:** Mahler (1929) proved transcendence of the signed series $Y_b = \sum_{n \ge 0} (-1)^{t_n} b^{-n}$ (from which transcendence of $\tau_b$ follows via the affine identity (2.1)), and Dekking (1977) gave a separate direct proof of transcendence of $\tau_b$. Ferenczi–Mauduit (1997) proved transcendence of Sturmian numbers (as credited in the introduction of Adamczewski–Bugeaud 2007). Adamczewski–Bugeaud (2007, Theorems 1.1 & 1.3) established the general low-complexity obstruction for algebraic numbers and proved transcendence of every irrational $k$-automatic real number (used here for $\rho_b$ and, together with the Büchi–Bruyère logical characterization in Allouche–Shallit 2003, §14.4, for $D_\infty(P_b; b)$).
- **Word frequencies, dynamics, and finite-state strong dimension:** Dekking (1992) established exact cylinder frequencies for both the Thue–Morse and Fibonacci Sturmian measures; Allouche (1992, Theorem 1) proved the exact factor count $4L$ ($L \ge 7$) for paperfolding sequences; Alessandri–Berthé (1998, §§1–2) treat three-distance Sturmian word frequencies; general primitive-substitution unique ergodicity, automatic sequences, and Sturmian words are covered in Queffélec (2010, Ch. 5), Allouche–Shallit (2003, Ch. 5–6, §10.9, §14.4), and Lothaire (2002, Ch. 2). Finite-state **strong** dimension via upper aligned block entropy is Bourke–Hitchcock–Vinodchandran (2005, Theorem 5.10). Bugeaud (2011, 2012) studies rational approximation of Thue–Morse–Mahler values and distribution modulo one, and Coons (2013) studies asymptotics of degree-one Mahler functions; these are distinct from the exact orbit-discrepancy formulas derived here.
- **Repository context:** Within this repository, `GF-32` / `EA-25` established the Mahler reciprocal identity $Y_b = 1/X_b$, simple normality of $Y_2, Y_3$, and discrepancy brackets for $Y_b$; `GF-29` established the $2/b^L$ ceiling for $L$-normal numbers; `notes/phase19/geometry.md` established the subgroup structure of $K_b$; and `GF-30` / Phase 41 Track Q developed rational-scaling digit laws on lacunary theta series.
- **Provisional novelty:** Targeted literature checks leave absolute priority for the discrepancy formulas provisional pending independent human peer review and comprehensive bibliographic search. Subject to that caveat, Theorems 1–5 (the general Finite-Depth Extremal-Endpoint Principle, the exact transcendental discrepancies of $\tau_b, Y_b, \rho_b, P_b$, the exact rational discrepancy $1 - 1/b$ of $\Phi_b$, the Fermat-order commutator / product-cancellation / mixed-denominator dichotomy for $Y_b / d$, universal limit existence for $\tau_b / d$, and the $\mathbb{Z}[\omega]$ spectral resolution of $P_2 / 3$) appear to be genuinely new contributions suitable for a standalone manuscript.

### 7.3 Recommended Wave II–III Follow-Up & Formalization Targets (§W5)

1. **Lean 4 formalization candidates (high yield, compact proofs):**
   - *Theorem 1.2 (Finite-Depth Extremal-Endpoint Principle):* the core 10-line endpoint-bounds lemma $g(a_w) \le g(t) \le g(b_w)$ under $\mu([u]) \ge b^{-(L-1)}$ is completely elementary and ideal for Lean 4 / Mathlib.
   - *Theorem 3.1 Universal Commutator Identity:* the exact finite-ring identity $H H_1 H^{-1} H_1^{-1}(\vec{y}, t, \kappa) = (\vec{y} - 2(-1)^t \mathbf{1}, t, \kappa)$ and the polynomial recurrences (3.1)–(3.2) are pure finite algebra over `ZMod d`.
   - *Theorem 3.2 Exact Product Cancellation:* $b^{2^k-1} Y_b / d = m Y_{b^{2^k}}$ directly extends `Phase23Cores.prod_one_sub_pow_two_pow` (`GF-32`).
2. **Atlas cleanup flag (for Stage 2):** Clarify the omitted $b \ge 3$ qualifier on `2/b² ≤ D⁻` in `EA-25` ([`docs/atlas/expansions.toml`](../../docs/atlas/expansions.toml)) and optionally update `EA-25` / register the new `GF` result once cross-provider review completes.
3. **Open mathematical problems spawned by Track W:**
   - *Problem W1:* Characterize the exact Sturmian binary plateau set $\mathcal{P}_2 := \{\alpha \in (0, 1) \setminus \mathbb{Q} : D_\infty(x_{\alpha, 2}; 2) = \frac{1}{2}\}$ (proved to have empty relative interior among irrationals in §6.1). What are its exact Lebesgue measure and Hausdorff dimension?
   - *Problem W2:* Having proved the mixed-denominator factorization $D_\infty(Y_b / (d_{\mathrm{F}} d_{\mathrm{nf}}); b) = D_\infty(Y_b / d_{\mathrm{F}}; b) / d_{\mathrm{nf}}$ in Theorem 3.3(1), determine explicit closed forms for $D_\infty(Y_b / d_{\mathrm{F}}; b)$ across general dyadic-order $d_{\mathrm{F}}$ (beyond $D_k(b)$ and $2^{2^k} - 1$) and determine the corresponding mixed-denominator scaling law for $\tau_b / d$.
   - *Problem W3:* Determine whether $\sup_{\gcd(d, 2) = 1} D_\infty(\tau_2 / d; 2) = 1$, and analyze the exact connection between $\tau_2 / D_k(2)$ and the rational approximants $2^{2^k - 1}/D_k(2) = X_2 Y_{2^{2^k}}$ to Mahler's binary partition constant $X_2 = 1 / Y_2$ (`EA-26`).
   - *Problem W4:* Classify the rational-scaling discrepancy dichotomy for $\rho_b / d$ and $P_b / d$ across all coprime denominators $d$ (generalizing the $\mathbb{Z}[\omega]$ transfer-matrix spectral method of §6.2).
