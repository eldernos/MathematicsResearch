# R1-G Doubling-Window Review (Grok 4.7)

Cross-provider AI review is internal review, not independent human peer review.

**Verdict: Accept.**

No Critical, Major, Minor, or Nit findings. The doubling trichotomy, both finite estimates, the sharper constant \(b(b-1)/(2e\ln b)\), the Euler cofactor placement, the Phase 53 log-star comparison, and the Wave III blueprint survived independent rederivation and the edge-case attempts below. The finite script reproduces the documented receipt.

## Metadata

| Item | Value |
|---|---|
| Review id | `R1-G-DoublingWindow-Grok` |
| Model | Grok 4.7 (xAI), xhigh review pass |
| Role | Cross-provider skeptical audit; read-only on the two targets |
| Audited note | `notes/phase63/w1-g-doubling-window-sol.md` |
| Audited script | `scripts/phase63_w1_g_doubling_window_sol.py` |
| Note SHA-256 | `9f32ae4345c62fb9da8789a387c3a22e0f0172c98c3a0dcedac7b1a6572ddd5b` |
| Note size | 37,645 bytes, 0 CR |
| Script SHA-256 | `17b04524ca8a2a8efc5726379781061aca49c6ccb70dbef1c2dc5e3a9c764cb2` |
| Script size | 15,278 bytes, 0 CR |

The script hash and size match the receipt printed in the note. This review did not re-run the Lean kernel or Hail. Theorem statements were checked against the current Lean sources named below.

## Findings

- **Critical:** none.
- **Major:** none.
- **Minor:** none.
- **Nit:** none.

## 1. Finite estimates and the sharp constant

Write \(z=(b-1)x\), \(\delta_p=\|b^p z\|\), and \(A_p=b^p\delta_p\). For a window of \(N\) fractional iterates, \(W=N(1-D)\) and, on a doubling window, \(B_T=W_T-\frac12\log_b T\).

### Circular discrepancy

The repository discrepancy is the extreme discrepancy of half-open subintervals of \([0,1)\), as in `radixDiscrepancy` (`NormalityChecker/BinaryDiscrepancy.lean`, definition at line 11) and `frequency` (`NormalityChecker/Basic.lean`, line 18). A wrapping arc is the complement of a linear interval, so its signed excess is the negative of the complement's excess. Absolute circular discrepancy therefore equals \(D\), including a cut at \(0\equiv 1\). Complementation also identifies the supremum of signed circular excess with \(D\).

Closed arcs of length \(\ell\) sit in half-open arcs of length \(\ell+\eta\). Sending \(\eta\downarrow 0\) bounds their positive excess by \(D\). In the other direction, the hits of a half-open arc lie in the closed spatial span from the first hit to the last, which keeps the index count and does not increase length. The minimum of \(M+N\ell\) is therefore attained on closed arcs with atom endpoints, repeats counted by index, and equals \(N(1-D)\). Empty arcs contribute nonpositive excess. A singleton at an atom is allowed and is the right minimizer when the sample is constant.

Independent check, separate from `linear_deficit`: for every consecutive block of the ordered sample, compare the positive excess of its span with the negative excess of the longest half-open interval that contains exactly that block, and compare empty gaps \([0,z_{(1)})\), \((z_{(i)},z_{(i+1)})\), and \((z_{(n)},1)\). On 333 rational samples (lengths 1 through 13, negative preimages, forced duplicates, and a point at 0) this \(D\) agreed with both `arc_minimizers` and `linear_deficit`. A further multiplicity sample, four points at 0, three at \(1/1000\), and five at \(999/1000\), gave the common deficit \(3/125\).

The printed wrapping example is exact. For \(b=3\), \(x=11/144\), \(T=2\), the orbit is \(11/16,1/16\). The closed arc from \(11/16\) through 0 to \(1/16\) has length \(3/8\), cost \(3/4\), and \(D=5/8\). The complementary gap \((1/16,11/16)\) has length \(5/8\) and no hits, so the linear discrepancy is the same number. The script's witness list marks every minimizer of this sample as crossing 1.

### Rigidity and both lines of (4)

If \(2M<N-1\), some two hits are consecutive in time. Otherwise each hit except possibly the last index injects into a distinct miss, which forces \(2M\ge N-1\). The resulting gap bound \(g\le M-h-r+1\) is an integer inequality for even and odd \(N\). It uses only the distribution of the \(M-h-r\) interior misses among the time gaps.

An adjacent hit pair produces a residue \(d\in[-b\ell,\ell]\) with \((b-1)a=k+d\). The corrected lifts \(w_j=v_j+d/(b-1)\) satisfy \((b-1)|w_j|\le b\ell\) and \(|w_t-w_s|=|v_t-v_s|\le\ell\). For each time lag \(q\le g\),

\[
\bigl|b^q w_j-w_{j+q}\bigr|\le\frac{b^{q+1}-1}{b-1}\,\ell.
\]

The proposed guard \((b^{M+1}+1)b\ell<1\) implies the gap guard. At the worst gap \(g=M+1\),

\[
\frac{b^{M+2}-1}{(b-1)\,b\,(b^{M+1}+1)}<1
\]

for every integer \(b\ge 2\) and \(M\ge 0\), which was also checked directly for \(2\le b\le 14\) and \(0\le M\le 39\). Each successive difference is then an integer of absolute value less than 1, hence zero, and chaining gives \(w_t=b^{t-s}w_s\) with no division by arc length. Distance to the integer \(k\) gives \(\delta_s\le(b-1)|w_s|\), and the two comparisons \((b-1)|w_t|\le b\ell\) and \(|w_t-w_s|\le\ell\) are exactly (3):

\[
\delta_s\le b^{2-N+h+r}\ell,\qquad
\delta_s\bigl(b^{t-s}-1\bigr)\le(b-1)\ell.
\]

On a minimizing doubling arc, \(u=T\ell\) and \(b^{2B_T}=b^{2(M+u)}/T\). The exponent identity \(2h+r\le M+h\) turns the first estimate into

\[
A_s\le b^2\,b^{2B_T}\,b^{-(M-h)}\,u\,b^{-2u}.
\]

The span estimate, together with \(t-s\ge T-1-M\), turns the second into

\[
A_s\le\frac{b(b-1)}{1-b^{-(t-s)}}\,
b^{2B_T}\,b^{-(M-h)}\,u\,b^{-2u}.
\]

Replacing \(b^{-(M-h)}\) by \(b^{-(M-h)}b^{-(M-h-r)}\) matches the tighter exponent \(2+2h+r\) exactly. Both replacements are valid.

The factor \(b(b-1)/(1-b^{-q})\) is at most \(b^2\), with equality at \(q=1\). The calculus bound \(u\,b^{-2u}\le 1/(2e\ln b)\), with equality at \(u=1/(2\ln b)\), is the substitution \(v=2u\ln b\) in \(v\le\exp(v-1)\), which is \(1+(v-1)\le\exp(v-1)\). Along \(B_T\le H\), one has \(M=O(\log T)\), so \(2M<T-1\) and the proposed guard both hold eventually, and \(t-s\ge T-1-M\to\infty\). Therefore

\[
A_{T+h}\le(C_b+o(1))\,b^{2B_T},
\qquad C_b=\frac{b(b-1)}{2e\ln b}.
\]

The \(o(1)\) is a coefficient tending to 0: \(1/(1-b^{-(t-s)})=1+\delta_T\) with \(\delta_T\to 0\), and \(B_T\le H\) keeps the comparison uniform. The coarser line gives \(C_b^{(0)}=b^2/(2e\ln b)\) with a uniform coefficient and no \(o(1)\). Excluding every \(H\) with \(C_b b^{2H}<L\) yields (1), including the case \(L=+\infty\).

### Unconditional tail

The tail lifts \(k/(b-1)+b^j\varepsilon/(b-1)\) differ by integers of the form \(k(b^j-1)/(b-1)\) and are monotone. Their real span is

\[
S=\frac{b^{N-1-h}-1}{b-1}\,\delta_{m+h}.
\]

If \(S<1\), they lie on a closed circular arc of length \(S\), so \(W\le h+NS\). If \(S\ge 1\), then \(W\le N\le h+NS\). Specializing to a doubling window produces the sharp form in (5), and

\[
\frac{1-b^{-(T-1-h)}}{b(b-1)}\le 1
\]

drops it to the proposed bound \(W_T\le h+TA_{T+h}b^{-2h}\). The endpoint \(h=T-1\) is a singleton of span 0 and gives \(W_T\le T-1\), which is true because a singleton arc has cost \(T-1\). For \(T=1\), \(W_1=0\).

These comparisons were recomputed in exact rationals on minimizing arcs for bases \(2,3,6\), heights \(1\le T\le 8\), and seven origins including \(0\), \(1/(b-1)\), negatives, and \(11/144\). That search produced 68 guarded minimizing witnesses, and every checked instance of (4) and (5) held. A wider call of the script's own checker on bases \(2,3,5,7\) and several offset windows also passed.

### Trichotomy, and attempts to break it

If some \(A_p=0\), then \(b^p z\in\mathbb Z\), so the orbit is constant for every later index, whether or not the constant is 0. Hence \(A_n=0\) for all \(n\ge p\) and \(W_T=0\) for \(T\ge p\). There is no sequence in which \(A_p\) vanishes infinitely often without vanishing eventually. The rational criterion is the stated divisibility of the reduced denominator by \((b-1)b^p\). A rational outside that class has \(\delta_p\) in a finite set of positive values, so \(A_p\to\infty\).

The boundary \(2M=N-1\) is realized by the binary window \([0,3)\) at \(x=1/3\): the singleton \(\{1/3\}\) has hits at the nonadjacent indices \(0\) and \(2\), and \(2M=N-1\). The arc \([1/3,2/3]\) has \(M=0\), \(g=1\), and gap guard equal to 1; the span inequality would require \(1\le 1/3\). Both arcs have cost 1. Strictness of both guards is necessary. The tail bound (5) does not use them. Windows with \(2M\ge T-1\) have \(W_T\ge(T-1)/2\), so they sit at \(B_T\to+\infty\) and do not threaten a finite upper bound on \(B_T\).

The opposite direction uses \(h=\max(0,\lceil\tfrac12\log_b(pA_p)\rceil)\) and \(T=p-h\). The ceiling contributes at most 1. For \(0<L<\infty\), eventually \(pA_p\ge 1\) along the minimizing subsequence, and (5) supplies a finite upper bound on those \(B_T\). If \(A_p\to 0\) while \(pA_p\ge 1\), the same bound still contains \(\tfrac12\log_b A_p\to-\infty\). If \(pA_p<1\), then \(h=0\) and \(B_T\le 1/(b(b-1))-\tfrac12\log_b p\). Both subcases give \(\liminf B_T=-\infty\) when \(L=0\).

The three extended-real regimes are therefore equivalent. No equidistribution hypothesis enters. The direct cutoff (7) is a finite form of the same exclusion: \(W_T<V_T\) forces \(B_T<H\) and \(A_s<c\) once the displayed tests hold. When \(V_T\) is an integer, the true miss count satisfies the stronger \(M\le V_T-1\); the printed test \(M\le\lfloor V_T\rfloor\) remains a correct and slightly conservative sufficient condition.

Repeated atoms, exact \(b\)-adic rationals, and ties of the nearest integer are covered by the same identities. Terminating checks included \(x\in\{0,-7/8,5/8\}\) in base 2 and \(x=1/2\) in bases 3 and 10: after the terminating index, \(A_p=W_T=0\). The distance \(\|-3/2\|=1/2\) is the tie convention used by the script (`floor(y+1/2)`), and either nearest integer is legitimate in (5).

## 2. Euler cofactor: \(d\) stays outside \(s\)

The kernel statement `euler_smooth23_floor_five_halves` (`ComplementaryRadixBounds.lean`, line 2089) is exactly (8): for fixed \(s>0\) and \(\varepsilon>0\) there is a \(Q\) such that \(q=s\,2^{u}3^{v}\ge Q\) implies \(q\|qe\|>5/2-\varepsilon\). The cited axiom triple is the Phase 53 audit of that module; this review did not repeat `#print axioms`.

For \(x=(ae+c)/d\) with \(d>0\) and \(a\neq 0\), set \(v=(b-1)b^p\) and \(q=|a|v\), so the cofactor is \(s=|a|(b-1)\). If \(k\) is a nearest integer to \(vx\) and \(\sigma=\operatorname{sgn}(a)\), then

\[
d\delta_p=|ave+cv-dk|=|qe-\sigma(dk-cv)|.
\]

The integer \(\sigma(dk-cv)\) is one integer, so the left side is at least \(\|qe\|\). Multiplying by \(b^p/d\) gives

\[
A_p\ge\frac{b^p\|qe\|}{d}=\frac{q\|qe\|}{d\,s}.
\]

Thus \(d\) enters once, in the denominator. It is not part of \(q\), and it is not part of the cofactor passed to the kernel theorem. Putting \(d\) into \(s\) would count \(d\) twice and, when \(d\) has a prime factor other than 2 or 3, would make the kernel shape \(s'2^{u}3^{v}\) unavailable. The printed placement avoids both errors.

The identity was checked in exact arithmetic for 1,260 combinations: nine pairs \((a,c,d)\) including \(\gcd(a,d)>1\), negative \(a\), and \(d=10\); bases \(2,3,5,6,10,12,36\); several exponents; and five rational stand-ins for the real variable. Every instance satisfied \(d\delta=|qe-m|\ge\|qe\|\) with \(q=|a|(b-1)b^p\).

An unreduced pair such as \(a=d=2\), \(x=e\), produces a valid but weaker floor, because \(\|2\theta\|/2\le\|\theta\|\). The note claims a lower bound for the submitted denominator, which is the correct reading.

Base 10 is excluded for a valuation reason. For \(q=|a|(10-1)10^p\), the 5-adic valuation grows exactly by \(p\) once \(v_5(|a|(b-1))\) is fixed. Every denominator of the shape \(s'2^{u}3^{v}\) has \(v_5\) independent of the exponents. The same obstruction excludes every radix divisible by a prime other than 2 or 3. Primes dividing the fixed integer \(b-1\) are allowed inside \(s\); base 6 is the example, and it is one of the six bases in the finite Euler grid. The script's congruence `10 % 5 == 0` and `2^8 3^8 % 5 != 0` is only a finite illustration of that exclusion.

Substituting \(L=5/(2ds)\) into (1) produces the printed constant

\[
H_{b,a,d}=\tfrac12\log_b\Bigl(\frac{5e\ln b}{d\,|a|\,b(b-1)^2}\Bigr).
\]

The coarser coefficient \(b^2/(2e\ln b)\) produces the denominator \(d|a|b^2(b-1)\) inside the logarithm, as stated. For bare binary \(e\), `euler_dyadic_floor_nine_halves` (line 1255) is the all-shift bound \(2^n\|2^ne\|>9/2-\varepsilon\), and it gives \(H=\tfrac12\log_2(9e\ln 2/2)\). The \(15/2\) theorem immediately below it assumes a positive signed error \(2^ne-p>0\), so it is a rounding-down bound only.

The explicit cutoff \(Q=\max(7,D_{J+1})\), \(J=\max(s+1,C,G)\), \(C=\lfloor 576/\varepsilon\rfloor+1\), matches the proof at lines 2092–2148, where the constant 576 is \(64\cdot 3^2\) from the loosened height \(U=3\). The ratio \(k^4/2^k\) decreases for integers \(k\ge 6\). A witness \(G\ge 5\) with \(64s(G+1)^4<2^{G+1}\) therefore bounds every later index \(j+1\ge G+1\), which is the only range at which the proof applies `hG`. The signed numerator \(P_a=\sigma(dk-cv)\) satisfies \(qe-P_a=\sigma d\varepsilon\) and \(P_a\equiv-\sigma cv\pmod d\) for both signs of \(a\).

## 3. Phase 53 log-star comparison

`euler_bounded_scaled_exp_gap` (line 1777) states exactly the hypotheses and conclusion quoted in the note: odd coordinates, matching parity class (both even, or the same odd class modulo 4), \(8\le n<m\), positive Padé indices, the two power-of-two identities, the size bounds \(D_k\le 4\cdot 2^n\) and \(D_l\le 4\cdot 2^m\), and the conclusion \(l\ge 2^{n-3}\), \(m\ge 2^{n-3}-3\). The declaration contains neither a discrepancy nor an iteration count. Its \(D_k\) is a Padé denominator.

For \(n\ge 8\), \(2^{n-3}-8\ge 2^{n-5}\), so \(m-5\ge 2^{n-5}\). The shifted variables \(n-5\) therefore grow by at least one application of \(v\mapsto 2^v\) per later hit, and \(r\) late hits in one class force \(\log^* N\ge r-1\).

The public theorem `pade_odd_half_integer` (`ClassicalDigitObstructions.lean`, line 310) exposes the upper bound \(q/D_{k+1}\le 4U\) and the half-integer error. Naming the public index so that the gap theorem's \(k\) is the public \(k+1\) makes the sign \((-1)^{k-1}\) and the error \(64U^2/k\) match the public bound \(64U^2/(k_{\mathrm{public}}+1)\). The lower bound \(q/D\ge 1/4\), which is the size hypothesis \(D\le 4\cdot 2^n\) of the gap theorem, is the private lemma `pade_good_scale` (line 269), applied at the same index the public proof selects. The note says this explicitly. For large \(k\), \(|a_0 b_0|<2U+1\), so the odd integer product is at most \(2U+1\). There are finitely many pairs and three classes. The even-numerator reduction \(C_n=4^v C_{n-v}\) is exact once the nearest integer is unique, which it is for large \(n\) under \(C_n\le U\). The eventual \(9/2\) floor bounds \(v\). The factorial argument given for irrationality of \(e\) is the standard one and is enough for bounded-denominator subsequences.

The \(73/2\) and \(79/2\) floors are correctly left as external input (Jacobi reciprocity in the Phase 53 sieve) and are not used in the count. In bases \(b>2\), \(b^n\|b^ne\|\) and \(A_n=b^n\|(b-1)b^ne\|\) are different sequences; the note keeps them apart.

For binary \(e\), \(A_s=C_s\). A window with \(B_T\le H\) therefore lands on an index \(s\) whose scaled distance is bounded by a constant depending only on \(H\). The positive floor and (4) bound \(M-h\) and \(u\). The map \(T\mapsto T+\tfrac12\log_2 T\) increases by more than 1 at each integer step, so each such \(s\) arises from \(O_H(1)\) windows. Counting \(s\le 2N\) gives the log-star bound on \(\{T\le N:B_T\le H\}\). Eventual divergence \(B_T\to+\infty\) remains open, because it is equivalent, by the trichotomy, to divergence of \(C_n\), which Phase 53 leaves open. This count is separate from the kernel theorem `euler_ternary_transition_count` (line 2251), which is a logarithmic count of ternary digit changes.

## 4. Proportional windows and the three equality examples

The rounding identity \(\Delta_T=\kappa(\lceil\alpha T\rceil-\alpha T)-(\lceil\beta T\rceil-\beta T)\) gives \(-1<\Delta_T<\kappa\). For \(\alpha=1\), the first ceil gap vanishes and \(-1<\Delta_T\le 0\). Both bounds were checked on six rational endpoint pairs through horizon 79, with no violation. The schedule \(T=\lfloor(p-h_0)/\alpha\rfloor\), \(h=p-\lceil\alpha T\rceil\) satisfies \(h_0\le h<h_0+\alpha\) for integer \(p\) and \(h_0\), because \(p-h_0\) is an integer at least \(\alpha T\). The inequality was tested for six values of \(\alpha\), \(1\le p<100\), and \(0\le h_0<10\), with no failure.

The exponent arithmetic of (11) reduces to the doubling identities when \(\kappa=2\) and \(\Delta=0\). The maximum of \(U b^{-\kappa U}\) is \(1/(e\kappa\ln b)\), and the resulting threshold (12) specializes to \(C_b\) at \(\kappa=2\). Because \(\limsup\Delta_T\) controls every sufficiently late window, it may be subtracted on the same subsequence on which \(B_T^{(\rho)}\) is bounded.

The restricted exponent satisfies \(\mu_{b,b-1}(x)=\kappa\) for each of the three sparse series, while \(L_\rho\) distinguishes them. At \(p=n_j\), \(\delta_p\asymp b^{n_j-n_{j+1}}\) and \(n_{j+1}=\lfloor\kappa n_j+\sigma\sqrt{n_j}\rfloor\), so

\[
\frac{-\log_b\delta_p}{p}\to\kappa-1,\qquad\mu=1+(\kappa-1)=\kappa.
\]

The product \(A_p^{(\rho)}\asymp b^{\kappa p-n_{j+1}}\) is then driven by \(b^{-\sigma\sqrt{n_j}}\). The choices \(\sigma=-1,0,1\) give \(L_\rho=+\infty\), a positive finite value, and 0. A finite truncation in base 2 with \(\kappa=2\) and six spikes starting at index 40 produced scaled values ending at \(2^{22}\), \(1\), and \(2^{-27}\) respectively, in that order. Gaps of size at least 2 keep the digits isolated, so there is no carry, and \((b-1)y_p\le b/(b+1)<1\). When that quantity exceeds \(1/2\), which can happen only one step before the next spike, the distance to the integer is still comparable to \(y_p\) by a positive constant depending only on \(b\). The limsup that defines \(\mu\) is realized at the exponentially small spikes, where \((b-1)y_p<1/2\).

If \(\mu<\kappa\), the logarithmic deficit \(W>\log_b N-\log_b\log_b N-3\) follows from (3) by the necessary inequality \(N-\gamma m\le 2+(1+\gamma)M\), and the arc guard is at most \(1/b+b\log_b N/N\). This lower bound on \(W\) still allows \(W/N\to 0\), so it does not bound \(1-D\) away from 0. The note states that limitation explicitly.

For smooth-23 affine images of \(e\), the floor gives \(\mu_{b,b-1}(x)\le 2\). Windows with \(\beta>2\alpha\) are subcritical, and \(\beta=2\alpha\) is the floor transfer (12). Prefixes are the separate case \(m=0\): a bounded-deficit subsequence would force \(\delta_s\to 0\) at a bounded first-hit index, which an irrational forbids.

The external measures are accurately quoted and correctly fenced off. Zeilberger–Zudilin prove that the irrationality measure of \(\pi\) is at most \(7.103205334137\ldots\), which is below \(7.104\) (arXiv:1912.06345). Marcovecchio's Theorem 1.1 proves \(\mu(\log 2)<3.57455391\), which is below \(3.575\) (Acta Arithmetica 139 (2009)). Both exceed 2, so neither supplies a doubling window at threshold \(\kappa=2\) by comparison of exponents. The Euler conclusions (8)–(10) do not use them.

## 5. Wave III blueprint

The proposed names exist and have the types used in the sketch.

- `distInt` and `near_iff_distInt_le` live in `NormalityChecker.SimpleNormalityKernel` (lines 90 and 94). The distance is \(\min(\{y\},1-\{y\})\).
- `shift` is `Int.fract(b^n x)` (`Basic.lean`, line 15).
- `sampleDisc`, `interval_le_sampleDisc`, `sampleDisc_le_of`, and `sampleDisc_le_one` are in `SharpTranslation.lean` (lines 28, 41, 45, and 55). `radixDiscrepancy_eq_sampleDisc` is the bridge.
- `windowDisc b x m N`, defined as `radixDiscrepancy b (b^m x) N`, is the discrepancy of the iterates from \(m\) through \(m+N-1\), by \(b^{m+i}=(b^m)b^i\).
- `sharpCoeff` is \(C_b\). `doublingCenter` subtracts \(\tfrac12\log_b T\) via \(\ln T/(2\ln b)\).
- `floor_to_doubling_log` is (1), written as \(\tfrac12\log_b(c/C_b)-\eta\).
- `euler_affine_doubling_eventually` is (10). The cofactor in the sketch is `a.natAbs * (b-1)`, and the denominator carries one factor of \(d\). Base 10 is not an instance of \(b=2^i 3^j\). The examples \(b=2,3,6\) with \(a=d=1\) are nonvacuous.

The half-open Lean arc predicate `arcCount` uses a strict inequality. The blueprint's enlargement by \(\eta\) and the closed spatial span are the right comparison with that definition, and they include multiplicity and length 0. The final floor theorem takes only the arithmetic floor as a substantive hypothesis. Step 3, the tail, is reserved for the upper half of the trichotomy and is not a hypothesis of the floor transfer. No Zeilberger–Zudilin input, Marcovecchio input, reciprocity sieve, finite search, or `sorry` is hidden in the proposed statements. The note labels the blueprint as a paper deliverable and says that it contains no new kernel-verified declaration. That label matches the text: the proof bodies are sketches.

## 6. Evidence labels

| Claim | Label in the note | Assessment |
|---|---|---|
| Trichotomy, (1)–(7), proportional theory | Paper proof | The arguments rederive as paper proofs. |
| Smooth-23 floor (8) and the \(9/2\) dyadic floor | Kernel-verified | Statements match the current Lean theorems. Axiom citation is inherited from the Phase 53 audit. |
| Affine transfer (9)–(10) and the binary log-star count | Lean-supported paper proof | Each step names the kernel input it uses. |
| Jacobi reciprocity for \(73/2\) and \(79/2\) | External input | Correctly excluded from the count. |
| Measures of \(\pi\) and \(\ln 2\) | External input | Quotations check, and they are not used for Euler. |
| Script grid, brackets, and guard fixtures | Finite certificate | Counts are measurements on the stated finite sets. The 13 denominators below \(5/2\) are not presented as counterexamples to (8). |
| Divergence of \(B_T\) for binary \(e\) | Open | Equivalent to the open divergence of \(C_n\). |
| Blueprint | Paper proof | No new kernel declaration is claimed. |

Finite digit statistics are not promoted to limiting theorems. Cross-provider review is not described as human peer review.

## 7. Script replay and AST audit

Local host: CPython 3.13.13, 64-bit Windows. The note's receipt is from Hail, CPython 3.14.4. Both of the following were run from the repository root:

```text
python -I -B scripts/phase63_w1_g_doubling_window_sol.py
python -I -B -O scripts/phase63_w1_g_doubling_window_sol.py
```

Each exited 0 with empty stderr. The two stdout byte strings were identical. On this host, Python's text stdout uses CRLF, so the raw stdout is 334 bytes, SHA-256 `703d38e6089f1c4b64774b7c70f2f77b4c461352d5073fbf6e43cf279786ffc6`. Deleting the five CR bytes leaves 329 bytes and SHA-256 `cd5e45bdebe9342ad8a21f74b86b859d178ad4aebd1eac2aecdf4aa0c1e0f4b2`, which is the Hail receipt in the note. The five lines are:

```text
AST negatives 11; failure path active
Exact linear, wrapping, repeated, terminating, periodic and guard edges passed
Doubling windows 5000; original witnesses 1154; sharper witnesses 1282
Euler denominator enclosures above floor 563, below 13; affine windows 96
Proportional windows 840; rounding tests 1950; rigid witnesses 435
```

The grid arithmetic behind those counts checks out: the Farey set of order 17 in \([0,1)\) has 96 fractions, four controls are disjoint from it, and \(5\cdot 10\cdot 100=5000\). The Euler grid is \(6\cdot 4\cdot 24=576=563+13\) denominator tests and \(6\cdot 4\cdot 4=96\) windows. The proportional grid is \(5\cdot 14\cdot 12=840\) windows and \(5\cdot 78\cdot 5=1950\) rounding tests.

An independent walk of the source AST found no `ast.Div`, no `ast.Assert`, no `float` or `complex` constant, and no `eval`, `exec`, or `compile` call. The only division operator is one `ast.FloorDiv`, in the integer floor helper. All eleven negative fixtures are rejected, including true division, augmented true division, float and complex literals, assertions, `eval`, `exec`, an attribute `float`, and an import alias of `eval`. The failure-path sentinel is exercised before the numerical checks. The numerical helpers use `Fraction` and integer powers only.

The source file itself contains 0 CR bytes. Its SHA-256 is the value recorded in the note.
