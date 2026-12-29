# Independent adversarial review: Phase 96 Package E (Fluctuations)

- **Audited base commit:** `e012886d5c19185fff1f12a80607eb79680182f0`
- **Package:** `notes/phase96/Fluctuations/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Cross-checked:** `docs/phase96-dispatch.md` (§E1–E3), `reviews/phase96/E0-blind.md`, `notes/phase95/Fluctuations/README.md` (`GF-690`), `notes/phase94/FirstFailure/README.md` (`GF-678`), `notes/phase94/Fourier/Lower/README.md` and `notes/phase94/Fourier/Upper/README.md` (`GF-674`), `notes/phase93/Images/Decay.md` (`GF-665`), `notes/phase95/Index/README.md` (`GF-684`)
- **Reviewer scope:** Fresh independent cross-family adversarial review of a Gemini Carbon build that itself challenged the Codex blind derivation `E0-blind.md`. Reconstruction started from the dispatch contract and the frozen E0 note, then tested the candidate for falsification. The single-shift Lebesgue-density argument at small decay exponent was treated as the highest-priority target. Finite identities were replayed independently of the package transcript.

> **Standing disclaimers.** Finite checks certify only the finite inputs actually evaluated. They do not establish any asymptotic theorem, mixed-Poisson limit, Fourier-decay hypothesis, prime-number asymptotic, or claim about an individual unmodified classical constant. Cross-model review is not independent human peer review. Evidence levels remain **Paper proof** for `README.md` §§1–9 and **Finite certificate** for §10. The prime-winner equivalents \(1/(NL)\) and \(1/(\varphi(m)NL)\) remain **External input**. No benchmark status (`BC-01`…`BC-50`, `BF`, `EOP`, `OB`) changes.

## 1. Verdicts and finding counts

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **E1** | Shared first observation, lattice defect, predictor \(W(t)\), mixture degeneracy, four measure controls | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **E2** | Single-shift transfer for every \(\sigma>0\), Hölder arcs, near-relation deletion, pair windows, marked fourth moment | **ACCEPT** | 0 | 0 | 0 |
| **E3** | Minimal \(k\le 2\) interface for `A2`; editorial **SPLIT** of *Fluctuations 1.0* from *OrderCost 2.0* | **ACCEPT** | 0 | 0 | 0 |
| **UniversalBarriers** | Polynomial-bandwidth obstruction, \(\mu_*\) small-base witness, intermediate \(\beta\) threshold | **REVISE** | 0 | 2 | 0 |
| **Verifier** | Static exactness, isolated dual-mode replay, hash match, deliberate corruptions | **ACCEPT** | 0 | 0 | 0 |
| **Total** | Package E (`notes/phase96/Fluctuations/`) | **REVISE** | **0** | **2** | **1** |

The audited commit is `e012886d5c19185fff1f12a80607eb79680182f0`. Package files are pure LF (0 CR bytes). All 42 README links resolve. Theorem 1 for polynomial Fourier decay survived the attempted falsifications below. The two Major findings sit in the universal-class barrier discussion and do not reopen the \(\sigma>0\) transfer.

## 2. Findings ledger

### Blocker findings (0)

None.

### Major findings (2)

1. **Displayed bandwidth witness uses the wrong decay exponent at top time \(d=N\)** (`notes/phase96/Fluctuations/README.md` §8, item 1).
   - *Observation:* The paragraph takes a measure with \(T(H)=\exp\bigl(-\sqrt{\log H}\,\log\log H\bigr)\) and asserts \(T(P^\eta)=\exp\bigl(-\Theta(N\log\log N)\bigr)\) at \(P\asymp H^N=e^{LN^2(1+o(1))}\). Direct substitution gives \(\log(P^\eta)\asymp N^2\), hence \(\sqrt{\log(P^\eta)}\asymp N\) and \(\log\log(P^\eta)\asymp\log N\), so \(T(P^\eta)=\exp\bigl(-\Theta(N\log N)\bigr)\). The same comparison at \(N=256\), \(L=1\) yields \(\sqrt{\log P}\,\log\log P\approx 2839\), while \(N\log\log N\approx 439\) and \(N\log N\approx 1420\). The written exponent is therefore not the one belonging to the displayed \(T\).
   - *Impact:* The qualitative method obstruction for the class \(\mathcal{U}_{\sqrt{\log}}\) remains: the class supplies, for each fixed \(A>0\), only \(T(P)\le\exp(-A\,\Theta(N))\), while a kernel with \(w=o(1/N)\) produces \(\exp(\Omega(N\log N))\) rows at time \(N\). The displayed witness calculation does not prove that obstruction, and at exponent \(\Theta(N\log N)\) the comparison with the row count is constant-against-constant rather than an automatic win.
   - *Resolution test:* Replace the displayed evaluation by \(T(P^\eta)=\exp(-\Theta(N\log N))\), or keep a slower class witness such as \(T(H)=\exp\bigl(-\omega(H)\sqrt{\log H}\bigr)\) with \(\omega(H)=\log\log\log H\), which does give \(\exp(-\Theta(N\log\log N))\). Separately record the class argument that no fixed \(A\) beats \(\exp(\Omega(N\log N))\) rows.

2. **The intermediate threshold \(\beta>1/2\) is not enough for Theorem 1** (`README.md` §8 item 1, parenthetical; §10 first unresolved implication).
   - *Observation:* Bandwidth at top time does close for \(T(H)\le\exp(-c(\log H)^\beta)\) once \(\beta>1/2\), because \((\log P)^\beta\asymp N^{2\beta}\) then dominates \(N\log N\). The same range does not close the small-base step. After the residue split, the Fourier error is \(C_0^\ell\,T(2^s)\) with \(\ell\asymp n/D_0\) and \(s\asymp\delta n\). For \(\beta<1\) one has \(n^\beta=o(n/D_0)\), so the coefficient sum is not beaten. Even a hypothetical uniform tail \(e^{-\Omega(N^\beta)}\) would still be summed over \(e^{\gamma N}\) bases, and \(e^{\gamma N-\Omega(N^\beta)}\) fails to tend to 0 for \(\beta\le 1\). The binding constraint for the full Theorem 1 package, including Lemma 2 and the \(o(1/N)\) prime-winner scale, is \(\beta>1\), with \(\beta=1\) the polynomial case already treated. The phrase “super-polynomial” is likewise inaccurate for \(\beta\le 1\).
   - *Impact:* Theorem 1 itself assumes polynomial decay and is unaffected. The claimed intermediate closure, and the statement that this closure is the first unresolved threshold against \(\mathcal{U}_{\sqrt{\log}}\), are not supported.
   - *Resolution test:* Split the intermediate discussion into bandwidth (\(\beta>1/2\)) and small bases (\(\beta>1\)). Withdraw the assertion that \(\beta>1/2\) suffices for Theorem 1, or supply a uniform small-base union of size \(o(1/N)\) on \(2\le b<e^{\gamma N}\) under \(T(H)\le\exp(-c(\log H)^\beta)\) for some \(\beta\in(1/2,1]\).

### Minor findings (1)

1. **Theorem 1(2) post-zero sentence does not define the event being measured** (`README.md` §1, Theorem 1(2)).
   - *Observation:* The clause “on the post-zero coordinates \((y_1,\dots,y_{N-1})\) alone, the \(\mu\)-probability of failure is \(a_{N,\mathrm{pos}}(1+O(N^{-B}))\) independently of \(\mu\)” never defines \(a_{N,\mathrm{pos}}\) or a failure event that ignores \(y_0=\{x\}\). Every discrepancy test in §1 includes the shared zeroth sample. The next clause correctly restores \(y_0\) and the prefactor \(\int W\,d\mu\).
   - *Impact:* Non-blocking for Theorem 1(1) or (5). A reader can mistake the sentence for a claim that the actual orbit failure probability is independent of \(\mu\).
   - *Resolution test:* Define the post-zero comparison probability on the independent model with time 0 omitted, or delete the sentence and keep only the retained-\(y_0\) prefactor.

## 3. Adversarial mathematical audit

### 3.1 E1. First observation, predictor, and measure controls

- **Model.** Circle \([0,1)\), samples \(y_i=\{b^i x\}\) with terminating expansions, half-open arcs, strict failure, equality passing, instantaneous versus persistent at the same tolerance, and natural-log rates all match the dispatch and `GF-690` §1. The quantities \(a_N\) and \(r_N(t)\) are independent-model probabilities and do not depend on \(\mu\). The comparison \(c a_N\le r_N(t)\le C_1 a_N\) is the `GF-678` §4 bound, including one prescribed point.
- **Lattice and mixture.** For the instantaneous fixed test, \(k_N=\lfloor Nq\rfloor+1\) and \(d_N=1-\{Nq\}\in(0,1]\) match `GF-678`/`GF-690`. An integral \(Nq\) has defect one. With \(\beta=\mu(J)\), the void limit is the two-cell combination of Theorem 1(3). The curvature identity \(\mathrm{Var}_\mu(W)=\beta(1-\beta)(w_1-w_0)^2\) vanishes if and only if \(\beta\in\{0,1\}\). Independent recomputation recovered \(16/9\) at \(\beta=1/2\) and \(0\) at the endpoints. When a cell has \(\mu\)-mass zero the corresponding exponential is correctly omitted, including both `GF-665` degeneracies.
- **Predictor upgrade.** Extreme discrepancy is rotation-invariant, so \(r_N(t)/a_N=1\) identically. The fixed test is constant on \(J\) and on \(J^c\), so \(L^1(\mathrm{Leb})\) convergence upgrades to uniform convergence. Star uses persistence truncated at \(N+\lceil(\log N)^2\rceil\), monotonicity of the two orientations, and a uniform overlap bound on \(J_0=[0,\min(p_*,1-p_*))\). On that interval the two limiting empirical masses differ by a positive gap, so a double hit forces a fixed deviation for at least one orientation. Atomlessness from (1) and the three possible jumps then give \(r_N/a_N\to W\) in every finite \(L^s(\mu)\). The absolutely continuous weighting of `GF-690` is correctly isolated as a consistency check that does not touch singular laws.
- **Four controls.** Lebesgue mass \(\mu(J)=1/4\) and spline mass \(181/1024\) were recomputed from the antiderivative of \(\tfrac12+15x^2(1-x)^2\). For \(\mu_1\), \(\sqrt{1+Y}-1<1/4\) if and only if \(Y<9/16\), and \(1/3<9/16<2/3\), so the first Cantor bit decides membership and \(\mu_1([0,1/4))=1/2\), \(\int W\,d\mu_1=5/3\). Support of \(\mu_1\) lies in \([0,\sqrt2-1]\subset[0,1/2)\). For \(\mu_2\), \(1/(1+Y)\in[1/2,1]\), so \(\mu_2([0,1/4))=0\) and the fixed-\([0,1/4)\) void limit is the single exponential \(e^{-z/3}\). `GF-665` constants \(A_H=32814\) and \(A_G=87792\) match the curvature formulae.

Attempted falsifications that failed: claiming a two-component mixture at \(\mu(J)=0\); transferring \(L^1(\mathrm{Leb})\) convergence of \(r_N/a_N\) to a singular Cantor support without a pointwise argument; treating extreme discrepancy as a non-constant predictor.

### 3.2 Highest priority: single-shift density, kernel norms, and exponent tradeoffs

The joint characteristic function of \(\tilde Y_0=\{x+S_0\}\) and \(\tilde Y_{\ell,i}=\{b_\ell^i x+S_{\ell,i}\}\) is
\[
\widehat\psi(h_0)\Bigl(\prod_{\ell,i}\widehat\psi(h_{\ell,i})\Bigr)
\widehat\mu\Bigl(h_0+\sum_{\ell,i}h_{\ell,i}b_\ell^i\Bigr).
\]
The shifts are independent, \(\psi\) is a probability density, and \(\lvert\widehat\psi\rvert\le 1\). There is no hidden blow-up in a kernel norm when \(w=N^{-D_1}\) is taken small. The \(L^\infty\) size of \(\psi\) is never used. Pure zeroth-coordinate rows sum to \((\mu*\psi)(t_0)\). Every remaining row has last occupied time \(d\ge 1\) and, on a \(\xi\)-good tuple, frequency at least \(e^{\xi Nd}\), hence Fourier size at most \(C e^{-\sigma\xi Nd}\).

The coefficient count at level \(d\) is at most \((2K+1)^{kd+1}\). With \(K=N^{O_{B,\theta}(1)}\) the degree cost is \(O(d\log N)\), which is \(o(\sigma\xi Nd)\) for every fixed \(\sigma,\xi>0\) and every \(d\ge 1\), including \(d=1\) and \(\sigma=1/36\). Last-occupied-time grouping is essential: the full box at the weakest frequency loses \(e^{O(N\log N)}\). The resulting remainder satisfies \(\lVert\mathcal R\rVert_{L^\infty}\le 2C e^{-\frac12\sigma\xi N}\).

A global total-variation estimate of size \(e^{-c_1 N}\) cannot beat \(a_N^{k+j}\asymp e^{-(k+j)LN}\) at small \(\sigma\). The proof instead integrates \(\mathcal R\) against Lebesgue measure on the rare-event support. For each fixed first coordinate the enlarged independent-model volume is \(O(a_N)\) by `GF-678` §4, because \(2w=o(1/N)\). Fubini therefore gives support volume \(O(a_N^{k+j})\), and
\[
e^{-c_1 N}(C_* a_N)^{k+j}\ll N^{-B}a_N^{k+j}
\]
for every \(\sigma>0\). No early sample is discarded in this sharp comparison, so the shared point and the lattice defect survive.

The remaining exponent constraints close as follows. The lower mass of \(\psi\) on \(\lvert u\rvert\le 1/(6M)\) is at least \(2^{-2N}/(3M)\). On \(w\le\lvert u\rvert\le 1/2\) one has \(\lvert\sin(\pi u)\rvert\ge 2w\), so the un-normalized tail is at most \((2Mw)^{-2N}\). With \(M=\lceil N^{D_1+2}\rceil\) one gets \(Mw\asymp N^2\) and a bad-shift probability \(e^{-\Omega(N\log N)}\). Boundary strips of width \(2w\) cost \(O(w^\theta)\) against \(\mu\) and \(O(w)\) against a free uniform coordinate. The choice \(D_1\theta>B+12\) and \(D_1>2\) makes both \(N w^\theta\) and \(N^2 w\) smaller than \(N^{-B}\). For the certificate parameters \(B=4\), \(\theta=1/72\), this forces \(D_1=1153\).

A single row \(b\ge e^{\gamma N}\) is \(\xi\)-good for large \(N\) by dominance of the highest power, using \(\xi<\gamma/2\). Good tuples of every size, with no upper cap on the bases, therefore inherit Proposition 3.

Attempted falsifications that failed: inserting an \(L^\infty(\psi)\) factor into the Fourier remainder; using \(\lVert\mathcal R\rVert_{L^1}\) without the \(a_N^{k+j}\) volume; taking \(w\asymp 1/N\) and smearing \(k_N\); dropping a growing initial segment to manufacture frequency; shifting \(y_0\) independently in each row.

### 3.3 Boundary jumps, Hölder arcs, and singular mass

The Fejér argument in §2 is the correct Hölder statement. For \(0<\theta<\min(1,\sigma)\) and \(M=\lfloor 1/(4w)\rfloor\), the kernel is at least \(4M/\pi^2\) on \(B(t,w)\). The Fourier side is at most \(1+2C\sum_{h=1}^{M-1}h^{-\theta}\ll M^{1-\theta}\), because \(\theta<\sigma\) upgrades \(\lvert h\rvert^{-\sigma}\) to \(\lvert h\rvert^{-\theta}\) and \(\theta<1\) makes the sum comparable to \(M^{1-\theta}\). Hence \(\mu(B(t,w))\ll w^\theta\) uniformly, and \(\mu\) is atomless.

The dispatch hint is consistent with this, after the same truncation of the exponent. If \(\sigma<1\), \(\sum_{h\le 1/w}h^{-\sigma}\asymp w^{\sigma-1}\), and the Fejér average of order \(1/w\) yields \(\mu(B)\ll w^\sigma\). If \(\sigma>1\) the Fourier sum converges and the ball mass is \(\ll w\). If \(\sigma=1\) a logarithm remains, which is why the note correctly takes \(\theta<\min(1,\sigma)\) rather than claiming \(w^{\min(1,\sigma)}\) at \(\sigma=1\). Arc indicators, continuous functions, and bounded-variation functions therefore lie in \(\mathcal G_\mu\). The Darboux squeeze upgrades Theorem 1 from half-open arcs to every \(g\in\mathcal G_\mu\).

The same Hölder bound pays the singular endpoints of \(g=\mathbf 1_I\) and the prescribed-label contribution to scan ambiguity. Free labels and extreme spans with two distinct endpoints pay ordinary length \(O(w)\).

### 3.4 Small bases, residue splitting, and persistence truncation

Lemma 2 reaches every base \(b\ge 2\). After dropping \(s=\lfloor\delta n\rfloor\) samples, a residue class modulo \(D_0\) carries excess above the reduced threshold. The combined frequency factors as \(\xi/b^{i_0}\equiv h_{i_0}\pmod{b^{D_0}}\). The two numerical conditions \(2^{D_0}>K_0\) and \(\log C_0/D_0<\frac12\sigma\delta\log 2\) make that residue a nonzero integer for every \(b\ge 2\), and make \(C_0^\ell b^{-\sigma s}\) smaller than \(\exp\bigl(-\frac12\sigma\delta(\log 2)\,n+O(1)\bigr)\). The negative control \(b=2\), \(K_0=2\), \(D_0=1\) produces the zero frequency \(2\cdot 2^1-2^2=0\). At the certificate parameters \(\sigma=1/36\), \(K_0=2\), \(C_0=4\), \(\delta=1/32\), the exact threshold is \(D_0>4608\), matching the recorded \(D_0=4609\).

The comparison \(c_0<\sigma\log 2\) is consistent with the `GF-674` dyadic mixture lower bound \(2^{-\sigma(N+k-1)}\). Persistence beyond \(N+\lceil C_B\log N\rceil\) is truncated before moments and restored by a union bound. For \(b\ge e^{\gamma N}\) the omitted tail is \(O(N^{-B}h_N^{-1})\) per base.

### 3.5 Near-relations, wide shells, deletion, and factorial moments

On \([HN^{-A},HN^A]\) the largest occupied power \(P=b_a^{i_a}\) need not occur at the highest occupied time \(d\), because \((HN^A)^{d-1}\) can exceed \((HN^{-A})^d\). Some row is occupied at time \(d\), so \(B_0^d\le P\le(B_0 N^{2A})^d\) and \(\log P=d\log H\,(1+O((\log N)/N))\). A threshold \(P^\eta\) is therefore equivalent to \(e^{\xi Nd}\) with \(\xi=\eta L\) when \(\log H\sim LN\). Lemma 4 counts exceptional distinct tuples by freezing all bases except the leader. First powers give an additive window of length \(O(e^{\xi N})\). Higher times give a relative window of polynomial absolute width. Repeated bases cancel identically, hence are exceptional, and \(X_b^2=X_b\) collapses their contribution to a lower distinct-tuple moment. The expansion \(Z^k=\sum_m S(k,m)(Z)_m\) is mandatory: at \(M_0\asymp a_N^{-1}\) the diagonal \(\binom k2 M_0^{k-1}a_N^{k-1}\) is \(\Theta(1)\).

Lemma 5 deletes \(O\bigl(\sqrt N(\log N)^{k-1}\bigr)\) leader positions. The leader offset is \(d_a=0\), so the remaining rows contribute the \(k-1\) logarithmic factors. Determinant losses \(H^{-m(m-1)/2}\) are beaten by \(D_3=k^2+2\). The signed leader coefficient satisfies \(\lvert c_a\rvert\ge 1/2\) independently of the other rows. After deletion, \(T^{-\sigma}\) beats \(C_0^{2kN}\) for every \(\sigma>0\).

Section 6 counts smaller partners at a fixed larger base. For \(d\ge 2\) the partner width is polynomial and carries no \(e^{\xi N}\) loss. Unequal witnessing arcs and tilts \((A_1,t_1)\ne(A_2,t_2)\) are allowed; each Cauchy–Schwarz bracket is minimized at match fraction \(3/5\) and still exceeds \(L/2+\eta_0\). The pair gain \(\eta>0\) is independent of \(\xi\).

Section 7 reconstructs the marked fourth moment. A second moment would cost \(O(1/N)\) on every dyadic block and diverge as \(O((\log N)/N)\). On the late window \(b>T_0 h\) one has \(m_b a_N\ge c_0>0\), so the exceptional weight is \(O(a_N^{-j})\) rather than \(O(a_N^{-4})\). The model fourth central moment is at most \(u+3u^2\). After the prime-number theorem, \(\int_0^\infty u(t)e^{-u(t)s}\,ds=1\) for every \(t\), so the equivalent \(1/(NL)\) does not depend on \(\mu\) or on \(\int W\,d\mu\). The \(\Theta(1/N)\) order is natural-order specific.

Attempted falsifications that failed: treating raw powers \(Z^k\) as falling factorials; using a second central moment on the late prime tail; ignoring \(P\) versus \(d\) on a wide shell; reversing the smaller-partner count; applying the single-shell Vandermonde lemma to an unbounded order.

### 3.6 Universal-class barriers and the \(\mu_*\) witness

The mixture \(\mu_*=\sum_{m\ge 1}(S_{m-1}-S_m)U_m\) with \(S_m=\exp\bigl(-\sqrt m\log(m+2)\bigr)\) is an absolutely continuous circle probability. The dyadic Fourier split at \(m_0=\lfloor j/2\rfloor\) puts \(\mu_*\) in \(\mathcal{U}_{\sqrt{\log}}\). If \(2^{-k_0}<\min(1-\epsilon,p)\), every \(x\in[0,2^{-(N-1+k_0)})\) keeps the base-2 orbit inside \([0,2^{-k_0})\), so
\[
\Pr_{\mu_*}(F=2)\ge S_{N-2+k_0}=\exp\bigl(-\sqrt{N-2+k_0}\,\log(N+k_0)\bigr).
\]
For every fixed \(c>0\) this lower bound eventually exceeds \(e^{-cN}\), which refutes Lemma 2(1). The same lower bound is \(o(1/N)\), because \(\sqrt N\log N/\log N\to\infty\). It therefore refutes uniform exponential small-base decay without, by itself, destroying a \(\Theta(1/N)\) prime-winner scale. The note’s wording stays at that strength: it refutes Lemma 2(1) and says that prefactor transfer fails to close.

The two Major findings above are confined to the bandwidth exponent and the intermediate \(\beta\) threshold. After those corrections, the class-level conclusion that the polynomial-decay proof does not automatically extend to \(\mathcal{U}_{\sqrt{\log}}\) remains available from the fixed-\(A\) row-count comparison together with the \(\mu_*\) witness.

### 3.7 E3. Description-cost interface and editorial split

Proposition 7 uses only three inputs: the small-base exponential union, the uniform single-base bound \(\Pr_\mu(X_b=1)\le C_2/h_N\) for \(b\ge e^{\gamma N}\), and the natural-order void bound \(\Pr_\mu(F>t h_N)\le C_3 t^{-1}+C_3 N^{-5}\). The lower tail counts a predetermined set of at most \(2^{1-u}h_N\) outputs of programs of length at most \(\lfloor\log_2 h_N-u\rfloor\). The upper tail copies the literal winner. No \(k\ge 3\) moment, Vandermonde deletion, mixed-Poisson law, or prime-winner estimate enters. Changing the plain machine shifts \(C_x\) by \(O(1)\) bits, so an \(O_{\Pr_\mu}(1)\) window is the machine-invariant fluctuation statement.

The **SPLIT** recommendation is accepted. The distribution theory, including the shared-point predictor, singular transfer, marked prime winners, and the universal-class discussion, is a different article from unrestricted and clocked description cost. *OrderCost* needs only the \(k\le 2\) interface. The claim ledger in §9 keeps leading-rate and description-cost results on the *OrderCost* side and exact scales, transfer, and barriers on the *Fluctuations 1.0* side.

## 4. Verifier audit

Static inspection of `verify.py` found standard-library imports only (`bisect`, `fractions`, `itertools`, `math.comb`, `math.lcm`, `pathlib`, `sys`), zero floating-point constants, zero complex constants, and zero `assert` statements. Every `/` in the AST is a `Fraction` division. The source and `expected.txt` contain 0 CR bytes.

Isolated copies of `verify.py` and `expected.txt` were replayed from an empty scratch directory:

| Command | Exit | stdout | stderr |
| --- | ---: | --- | --- |
| `python -I -B verify.py` | 0 | 3,952 B, SHA-256 `1aa4daba107b2dabc2d6b1ae261a013366c94b06a479b8f43141b055bcd3e4a5` | empty |
| `python -I -B -O verify.py` | 0 | identical bytes and hash | empty |
| `python -I -B verify.py --check expected.txt` | 0 | identical bytes and hash | empty |
| `python -I -B -O verify.py --check expected.txt` | 0 | identical bytes and hash | empty |
| `--check` after one mutated transcript byte | 1 | empty | `transcript mismatch` |
| `--check` of a missing file | 1 | empty | `transcript mismatch: …` |

The seven built-in corruptions all raise `ValueError`: double-shifted \(y_0\), two-component curvature at \(\mu(J)=0\), global total variation without rare-event volume, weakened tie inequality, reversed larger-partner count (\(81>10\)), omitted Stirling diagonals, and \(2^{D_0}>K_0\) violated at \(b=2\). Independent recomputation recovered the Lebesgue cell values \(\mathbb E[Z]=6493/7200\), \(\Pr(F>6)=3797/7200\), \(\Pr(F\text{ prime})=5383/14400\), the Cantor cylinder split \(128/128\), the mixed cancellation \(7^2+7-56=0\), and the curvature table.

The finite certificate checks only those finite inputs. It does not prove Theorem 1, polynomial Fourier decay, or the prime-number equivalents.

## 5. What was accepted after attempted falsification

The following claims survived reconstruction and attack:

- Theorem 1(1)–(5) under \(\lvert\widehat\mu(h)\rvert\le C\lvert h\rvert^{-\sigma}\) for every fixed \(\sigma>0\), including both `GF-665` laws at \(\sigma=1/36\).
- The single-shift comparison (3), with \(\lvert\widehat\psi\rvert\le 1\), last-occupied-time grouping, and rare-event volume \(O(a_N^{k+j})\).
- The Hölder bound \(\mu(B(t,w))\ll w^\theta\) for \(\theta<\min(1,\sigma)\).
- Lemma 2 down to \(b=2\), including the two \(D_0\) inequalities and persistence truncation \(N+\lceil C_B\log N\rceil\).
- Wide-shell comparison of \(P\) with \(d\), near-relation deletion, Stirling diagonals, unequal §6 tilts, and \(m_b a_N\ge c_0>0\).
- The two `GF-665` mass evaluations \(\int W\,d\mu_1=5/3\) and the \(\mu_2\) collapse to \(e^{-z/3}\).
- The \(\mu_*\) refutation of Lemma 2(1).
- The minimal \(k\le 2\) interface for `A2`, and the editorial **SPLIT**.

The E0 architecture is the same architecture. The five tightenings listed in §8 are genuine additions relative to the blind note: the \(\mathcal G_\mu\) upgrade, the four explicit controls, the wide-shell and fourth-moment bookkeeping, the barrier section, and E3.

Repair of Major findings 1 and 2 is confined to §8 and the first unresolved implication in §10. After those edits, a fresh check should re-read only the barrier paragraphs and confirm that Theorem 1, Proposition 3, Lemma 2, and Proposition 7 are unchanged.
