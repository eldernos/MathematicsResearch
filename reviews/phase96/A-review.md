# Independent adversarial review: Phase 96 Package A (Description)

- **Audited base commit:** `603298fd286cf6c009799297f75388bef3fb963d`
- **Package:** `notes/phase96/Description/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Cross-checked:** `docs/phase96-dispatch.md` (§Common contract, §A1–A3), `reviews/phase96/A0-blind.md`, `notes/phase95/Index/README.md` (`GF-684`), `notes/phase95/Order/README.md` (`GF-685`), `notes/phase95/Fluctuations/README.md` (`GF-690`), `notes/phase94/FirstFailure/README.md` (`GF-678`), `notes/phase94/Fourier/Lower/README.md` and `notes/phase94/Fourier/Upper/README.md` (`GF-674`)
- **Reviewer scope:** Fresh independent cross-family adversarial proof and code review of the Codex-authored Package A. Reconstruction started from the dispatch contract and the frozen A0 note, then tested the candidate for falsification. The A0 huge-base objection was treated as the highest-priority target. Finite identities were replayed independently of the package transcript.

> **Standing disclaimers.** Finite checks certify only the finite inputs actually evaluated. They do not establish any asymptotic theorem, measure-theoretic limit, Fourier-decay hypothesis, unrestricted Kolmogorov complexity computation, or claim about an individual unmodified classical constant. Cross-model review is not independent human peer review. Evidence levels remain **Paper proof** for §§1–8 and **Finite certificate** for §9. No benchmark status (`BC-01`…`BC-50`, `BF`, `EOP`, `OB`) changes.

## 1. Verdicts and finding counts

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **A1** | Predetermined counting, persistence, literal star code, Fourier/Lebesgue quantifiers, computable \(O_x(1)\) search, prefix precision, noncomputable bounded-cost points | **ACCEPT** | 0 | 0 | 0 |
| **A2** | Six Lebesgue windows, uniform single-base bound with no upper cutoff, tails, almost-sure slack, machine/lattice obstruction, prefix-free correction \(K(\lfloor\log_2 h_N\rfloor\mid N)\) | **ACCEPT** | 0 | 0 | 0 |
| **A3** | Certification cost, advice/trial parsing, sharp \(k\)-output savings, adaptive-access counting, finite interface for H | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **Verifier** | Static exactness, isolated replay in both modes, independent recomputation, deliberate corruptions | **ACCEPT** | 0 | 0 | 0 |
| **Total** | Package A (`notes/phase96/Description/`) | **ACCEPT WITH MINOR NOTES** | **0** | **0** | **1** |

The audited commit is `603298fd286cf6c009799297f75388bef3fb963d`. Package files are pure LF (0 CR bytes). All 19 README links resolve.

## 2. Findings ledger

### Blocker findings (0)

None.

### Major findings (0)

None.

### Minor findings (1)

1. **Universal star lower bound written as \(1/N\) rather than \(1/(2N)\)** (`notes/phase96/Description/README.md` §7, changing-tolerance paragraph).
   - *Observation:* The paragraph states that \(\varepsilon_N=1/(4N)\) makes every base fail star “by a jump of size at least \(1/N\)”. Every \(N\)-point set does satisfy \(D_N^\star\ge 1/(2N)\), and the midpoint grid \(z_k=(2k-1)/(2N)\) attains equality. In particular \(N=2\) with points \(1/4,3/4\) has \(D_2^\star=1/4<1/2\). The jump of the empirical distribution function has size \(1/N\), but that jump need not force star discrepancy \(1/N\).
   - *Impact:* Non-blocking. The intended example still works: \(1/(2N)>1/(4N)\), so every base still fails star at tolerance \(1/(4N)\), the unrestricted naming cost of any fixed base is \(O(1)\), and the independent estimate \(NI(\varepsilon_N)=O(1/N)\) already prevents a uniform additive window with the extreme \(-\log_2 N\) correction.
   - *Resolution test:* Replace the lower bound by \(D_N^\star\ge 1/(2N)\), or by the weaker comparison \(D_N^\star\ge 1/(2N)>1/(4N)\). Check the midpoint grid at \(N=2\) and the inequality \(1/(2N)>1/(4N)\).

## 3. Adversarial mathematical audit

### 3.1 A1. Metric costs, counting, and clocks

- **Model.** Circle \([0,1)\), samples \(y_i=\{b^i x\}\) with terminating expansions, half-open intervals, strict failure, equality passing, instantaneous versus persistent at the same tolerance, natural-log rates and binary program lengths all match the dispatch. Rank is \(F-1\). Borel measurability by rational approximation from below, keeping zero fixed, is the same argument as GF-684 §1.
- **Predetermined sets.** Programs of length through \(\ell\) number \(2^{\ell+1}-1\), so \(\lvert S_\ell(N)\rvert\le 2^{\ell+1}-1\). The sets depend only on \(U\), \(N\) and \(\ell\). Halting membership is undecidable; GF-684 §6 has no effectiveness hypothesis. Choosing a shortest successful program after seeing \(x\) still selects from this fixed set. A singleton \(\{F_x(N)\}\) remains excluded from the counting lower bound, matching A0 §6.
- **Natural-log slack.** For rational \(r<a(\varepsilon)\), the choice \(r\ln 2<\lambda<I(\varepsilon)\) converts the binary count \(2e^{rN\ln 2}\) into a GF-684 budget. The factor \(2\) is absorbed by \(\lambda>r\ln 2\).
- **Persistence.** At observation length \(M\) the union of the horizon sets for all \(N\le M\) has size \(O_r(e^{rM\ln 2})\). Testing only programs run on input \(M\) would miss earlier outputs. GF-684 §2 covers numerical bases through \(\lceil e^{\lambda M}\rceil\); the whole-block bound (3) covers the remaining union with no upper cutoff. Almost surely the same \(S_{\lfloor rN\rfloor}(N)\) therefore passes persistent extreme, hence all four scans, at every later length.
- **Literal upper code.** Natural-order rank satisfies \(\ln J_*/N\to I(\varepsilon)\), so \(F_*=J_*+1\) obeys \(0<\ln F_*-\ln J_*\le\ln 2\). The literal branch costs \(c_U+1+\lfloor\log_2 F_*\rfloor\), including the new leading bit at \(J_*=2^j-1\). Each scan’s own winner gives the same shape of upper bound. Runtime \(O(\ell_2(N)+\ell_2(F_*))\) is eventually below any clock with \(t(N)/N\to\infty\). The sandwich \(C_x\le C_x^t\le\) literal length is pointwise on the metric event, so adequate clocks need no extra measure intersection. A polynomial in the binary length of \(N\) cannot write a typical least base, whose bit length is comparable to \(N\).
- **Squeezing and measures.** Rational tolerances and rational rates, continuity of \(I\), and weak increase of cost in the tolerance give one full-measure event for every real \(\varepsilon\in(0,1)\). The same event works under Lebesgue measure and separately under every law with universal \(\sqrt{\ln H}\) Fourier decay. Polynomial decay is included. A single decay constant is correctly left outside the argument. Countably many machines may be intersected at first order.
- **Fixed positive interval.** The A0 §3.4 substitutions are feasible: below \(L=D(p+\varepsilon\Vert p)\) the dropped-sample slack \((1-\delta)\rho>\lambda\) feeds the single-arc majorant; above \(L\) the translated taper keeps mean, degree and coefficient bounds, and passage on \(J\) is exactly the count hypothesis of GF-684 (4). These substitutions affect only the leading exponent.

Attempted falsifications that failed: treating \(S_\ell(N)\) as computable; using only programs native to horizon \(M\) for persistence; dropping the leading bit at powers of two; intersecting over clocks; transferring A2 windows to Fourier-tail laws.

### 3.2 A1. Individual points, prefixes, and cheap noncomputable witnesses

- **Computable irrationals.** The box \(0<\{b^i x\}<1/N\) for \(1\le i<N\) is independent of \(\varepsilon\). Polynomial Weyl equidistribution, as proved in GF-685 B1, gives positive density \(N^{1-N}\). Closed rational enclosures of width \(2^{-s}\), bases through \(s+2\), and strict inequalities against the floor of the lower endpoint terminate at any true hit. The zeroth sample is unrestricted: even if it misses, \(D_N^\star\ge 1-2/N\). Thus \(N>2/(1-\varepsilon)\) forces all four scans at every fixed real tolerance, with one program and no clock claim.
- **Rationals and short horizons.** The base \(2q\) is divisible by \(q\); the converse divisibility is correctly rejected by \(x=1/6\), \(b=2\). At \(N=1\), star equals \(\max(x,1-x)\) in every base. At \(N=2\) the concentration bound is zero, while the star supremum over bases remains \(\max(x,1-x)\). Instantaneous star can therefore be impossible, including at equality. Persistent tests still admit a later witness. Least-winner computation for rational tolerance is the GF-685 B2 procedure; the box search need not minimise the base.
- **Fixed-interval signs.** Positive excess needs an open subinterval of \(J\) and \(p+\varepsilon<1\). Concentration near zero can give the wrong sign: \(x=0\) never has positive excess on \([1/2,3/4)\). Negative excess needs \(\varepsilon<p\).
- **Prefix precision.** For \(\delta_i=\min(y_i,1/N-y_i)\), the integer \(m=1+\lfloor\max_i\log_2(b^i/\delta_i)\rfloor\) is the least integer with \(2^{-m}b^i<\delta_i\). The extra \(+1\) preserves strictness at powers of two. Decoding a plain prefix of that length and searching bases gives \(C_x\le C_{\mathrm{str}}(x{\upharpoonright}m\mid N)+O(1)\le m+O(1)\). Output accuracy \(2^{-s}\) alone needs \(s+\lceil(N-1)\log_2 b\rceil\) bits by this propagation rule. A typical lower bound therefore constrains certificate prefixes, whose lengths need not equal \(N\).
- **Noncomputable bounded cost.** The windows at scales \(d_N=2^{N^2}\) are disjoint, computable and of density zero. The program outputting \(2^{d_N}\) forces \(0<\{b^i x\}<1/N\) on nonterminating expansions. Fair filling of the free bits, counting, and Borel–Cantelli give plain and prefix complexity of rate one. Such points are noncomputable, and a single cheap-answer algorithm does not recover the digits.
- **Machine invariance.** Unrestricted costs change by an additive constant independent of target, horizon and success predicate. Timed costs have no such fixed-clock comparison from optimality alone.

### 3.3 A2. Huge-base objection, windows, and coding

A0 §7 asked whether \(\Pr(G_b)=O(a_N)\) remains uniform for bases far above \(h_N\), including bases with \(\log b\gg N\), because a short program may output a huge integer. Package A answers with a single-base estimate that has no upper cutoff.

**Small bases.** First digits at times \(0,\ldots,n-1\) are independent under Lebesgue measure. Digit-cell covering costs at most \(2/b\). A fixed fine mesh, gap \(\varepsilon/2\), and Chernoff give \(O(e^{-c_0 n})\) for large bases. The residue split modulo a fixed \(l\) with \(2^l\) above that threshold upgrades the bound to every base, including \(b=2\). Persistence sums over \(n\ge N\). For \(\gamma<\min(c,L)\) the union through \(e^{\gamma N}\) is \(O(e^{-\eta N})\).

**Range \(N\le n\le 3N\), \(b\ge e^{\gamma N}\).** Then \(2n/b\le 6Ne^{-\gamma N}=o(1)\) uniformly in \(b\), including \(b>\exp(\exp N)\). Larger \(b\) only shrinks the cell error. For the fixed interval the exact threshold \(\lfloor n(p+\varepsilon)\rfloor+1\) is retained at integer ties; the success probability is \(p+O(1/b)\); each binomial mass changes by \(e^{O(n/b)}\); Stirling and decreasing successive ratios give \(O(n^{-1/2}e^{-nL})\). For scans, mesh \(1/n\) rounding produces covering count \(>n(v+\varepsilon)-2\). The binomial parameter differs from \(v\) by \(o(1/n)\). The Gaussian sum on the mesh costs \(O(\sqrt n)\). Star has two orientations and extreme has \(n\) starts, giving \(O(n^\alpha e^{-nL})\) with \(\alpha=0\) and \(\alpha=1\). Endpoint gaps survive: impossible counts are discarded, the gap at \(1-\varepsilon\) is strict, and near zero \(D(q\Vert v')\ge q\ln(1/v')-\ln 2\).

**Later lengths \(n>3N\).** Here \(n/b\) need not be small. A fixed mesh and a rate \(\rho\in(L/2,L)\) do not use that smallness. For scans, \(I(d)>\rho\) and mesh loss \(<\varepsilon-d\) make count \(>n(v+d)\) necessary; \(v+d\ge 1\) is discarded; continuity on the finite grid gives \(D(v+d\Vert v')>\rho\) for all large \(b\). For the fixed interval the original threshold retains \(D(p+\varepsilon\Vert p')>\rho\). The long tail sums to \(O(e^{-3\rho N})\). The short range sums to \(O(N^\alpha e^{-NL})\) by geometric decay. Persistence, hence the instantaneous bound, follows. No independence across bases is used. The GF-678 shell argument remains a late-location estimate; it is not the input to the early-description union.

Attempted falsifications that failed: a sparse sequence of enormous bases with cell error larger than \(O(1/b)\); a later length at which \(n/b\) large restores an upper cutoff; a mesh-1/\(n\) argument at \(n>3N\); an extreme union over starts that depends on \(b\); a persistence sum that loses the factor \(N^\alpha\).

**Tails and signs.** For a predetermined set, (2) is the small-base exception plus \(B\lvert S\rvert/h_N\). The cutoff \(\ell=\lceil\log_2 h_N-u\rceil-1\) is exactly the strict lower tail for integer costs. Then \(2^{\ell+1}\le 2 h_N 2^{-u}\), giving (3). A negative cutoff is empty. The upper tail copies the test’s own winner and uses the GF-690 §6 rank tail \(O(t^{-1}+N^{-5})\). Copying only the star winner would lose \(\log_2 N\) on the extreme centre. The centres are \(NL/\ln 2+\frac12\log_2 N\), \(Na(\varepsilon)\) and \(Na(\varepsilon)-\log_2 N\), matching \(\alpha=-1/2,0,1\). Tightness is not a limiting law. Summable \(2^{-u_N}\) and Borel–Cantelli give almost-sure slack \(u_N+c_U+2\); the auxiliary choice \(t=\min(2^{u_N},N^2)\) keeps the rank tail inside \(t\le N^A\) and summable. In particular \((1+\zeta)\log_2 N\) works. These probability estimates are Lebesgue only.

**Machine and lattice.** A \(d\)-bit header translates every finite cost by \(d\). Optimal machines give bounded, not necessarily constant, differences. Integer costs force the phase \(e^{-2\pi i\log_2 h_N}\) to converge if a centred law converges: the characteristic function of an integer-valued cost is \(1\), so the limiting characteristic function at frequency one cannot vanish. Successive phases then force \(L/\ln 2\) integral. If that rate is integral and \(\alpha\neq 0\), the displayed dyadic subsequences separate phases. Integer-rate star and subsequential laws remain correctly undecided by this obstruction.

**Prefix-free codes.** Kraft bounds prefix programs through length \(\ell\) by \(2^\ell\). First-order rates survive an extra \(O(\log N)\). At the fluctuation scale the plain centre is not automatically preserved. The claimed identity \(K_x=m+K(m\mid N)+O_{\mathrm{Pr}}(1)\) with \(m=\lfloor\log_2 h_N\rfloor\) was reconstructed as follows. The upper code sends a prefix description of \(m\) and \(m+d\) raw bits. For the lower bound, \(A_l\ge 2^j\) yields \(K(j\mid N)\le l-j+O(1)\) by requesting length \(l-j+2\); each program contributes twice its Kraft weight, and the factor \(1/2\) restores a total request weight at most \(1\). The parameters \(l=m+K(m\mid N)-u\) and \(j=m-\lfloor u/2\rfloor\) make \(A_l\ge 2^j\) force \(K(m\mid N)\le K(m\mid N)-u/2+O(\log u)\), which is impossible for large fixed \(u\). A computable rate gives \(K(m\mid N)=O(1)\) by approximating the centre to within one. Uncountably many feasible slopes and at most \(2^d\) integers of conditional prefix cost \(\le d\) produce tolerances at which the prefix window about the plain centre fails. Supplying the centre restores a constant-width payload window. Unconditional prefix cost pays \(K(m)\), which is unbounded.

A0 §1.1 had proposed that Kraft alone preserves an \(O_{\mathrm{Pr}}(1)\) window about the plain centre. Package A correctly replaces that claim by the displayed correction.

### 3.4 A3. Certificates, advice, lists, and the finite interface

- **Certification.** A tuple \((b,M,u,v,s,\delta)\) with \(s E_M([u,v))>\varepsilon+\delta\) is eventually accepted from trusted names. Projection gives \(C_x\le C_x^{\mathrm{cert}}+O(1)\). Computable irrationals return the box interval \([0,1/N)\) with margin \(1/N\). On the metric event, a rational \(r>\varepsilon\) and a GF-684 star test at trial length \(p\) force positive excess above \(r\); the literal base, fixed interval and a margin below \(r-\varepsilon\) give the matching upper rate. No constant-width certification window is claimed. The sample \(x=1/3\), \(b=3\), \(M=6\) has excess \(2/3\), certifies margin \(1/12\) at tolerance \(1/2\), and fails the strict check at margin \(1/6\).
- **Advice and trials.** Known advice length concatenates. Unknown length pays the gamma code of \(d+1\), exactly \(2\lfloor\log_2(d+1)\rfloor+1\) bits. A capped trial index uses \(\lceil\log_2 k(N)\rceil\) bits and rejects unused slots. Unrestricted indices need a variable-length encoding.
- **Lists.** Through length \(\ell\) a \(k\)-list machine has at most \(k(2^{\ell+1}-1)\) candidates, so savings over single-output cost are at most \(\lceil\log_2 k\rceil+O(1)\). The block construction with \(k=2^{d(N)}\) matches this saving in the Lebesgue windows: list cost \(\log_2 h_N-d+O_{\mathrm{Pr}}(1)\), two-part recovery \(\log_2 h_N+O_{\mathrm{Pr}}(1)\).
- **What remains predetermined.** Horizon-dependent descriptions, subexponential menus, prescribed computable families, and tolerances with a fixed limit remain inside the counting proof. The example \(\varepsilon_N=1/(4N)\) correctly destroys a uniform additive window; the only defect is the \(1/N\) versus \(1/(2N)\) wording recorded above. At most \(d\) adaptive binary replies give \(2^d\) leaves and remain countable. Unbounded free reads, a free target-dependent machine, or an uncharged table destroy the cardinality guarantee.
- **Interface for H.** The three finite clauses match word counting, successful-code versus literal-winner comparison, and the union estimate \(s+2B2^{-u}\). Growth, measurability, machine semantics and literal runtime remain paper premises. No halting decision or unrestricted complexity computation is claimed.

## 4. Verifier audit

Static check of `verify.py`: AST constants include `0` floats and `0` complex values; there are `0` `assert` statements; imports are only `fractions`, `itertools` and `sys`. Division is used on `Fraction` values. The four package files contain 0 CR bytes.

Isolated replay copied only `verify.py` into a fresh scratch directory.

| Command | Exit | stdout | stderr | SHA-256 |
| --- | ---: | --- | --- | --- |
| `python -I -B verify.py` | 0 | 230 B, match | empty | `32800753c27269cd5f2de5ce19a3d02dfbac12574dd6cfba4bc94beb9bac123e` |
| `python -I -B -O verify.py` | 0 | 230 B, match | empty | same |

Independent recomputation recovered `words=8191`, `leading-bit-carries=13`, `advice-pairs=16129`, `trial-slots=19431`, `list-caps=63`, `membership-cases=23`, `rational-controls=1872`, witness points \(\{1/243,1/81,1/27,1/9\}\), ratio \(243\), precision \(8\), prefix `00000001`, five hits of \([0,1/6)\) at \(x=1/3\), \(b=3\), \(M=6\), excess \(2/3\), and the short excluded-endpoint value \(3/4\).

Deliberate corruptions, each run in both modes, rejected with empty stdout:

- word-count bound changed: `ValueError: word count`
- leading-bit inequality made strict: `ValueError: leading bit`
- precision \(8\) replaced by \(7\): `ValueError: precision`
- divisibility direction reversed: `ValueError: divisibility direction`
- five-hit excess changed: `ValueError: five hits`
- strict margin weakened to \(\ge\): the invalid margin \(1/6\) was accepted by the checker and then rejected by `corruption accepted`
- strict box inequalities weakened to \(\le\): the endpoint witness was accepted by the checker and then rejected by `corruption accepted`
- `literal` allowed base \(1\): `corruption accepted`
- printed token `lengths=0..12` changed to `lengths=0..11`: exit 0, but stdout no longer matches `expected.txt`
- transcript byte `rejected=12` changed to `rejected=11`: mismatch detected

The internal corruption counters `rejected=12` and `rejected=13` are load-bearing. Finite replay does not test an infinite limit or compute a shortest unrestricted program.

## 5. A0 comparison

A0’s first-order laws, predetermined-set counting, and computable \(O(1)\) costs are retained. Two A0 statements are correctly revised rather than copied: prefix-free programs do not automatically inherit the plain constant-width window, and the fluctuation lower tail needs a single-base bound with no upper numerical cutoff. Package A supplies that bound by writing the GF-678 §7 / GF-690 §1 argument without an exponential-shell restriction. The remaining A0 dependencies (GF-684, GF-674, GF-678, GF-685, GF-690) are used inside their stated quantifiers.

## 6. Scope

The accepted claims are paper proofs of description-cost laws for discrepancy and fixed-interval failures, together with a finite exact certificate of bounded identities. They do not decide unrestricted Kolmogorov complexity, give a computable onset for a typical point, transfer Lebesgue windows to Fourier-tail measures, or change any named-constant normality status. Cross-model review is not independent human peer review.
