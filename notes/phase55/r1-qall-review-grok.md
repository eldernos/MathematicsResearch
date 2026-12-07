# Phase 55 R1-QAll-Grok — Adversarial review of W1-QAll

**Object.** [W1-QAll note](w1-q-allbase-priority-astra.md) and [verifier](../../scripts/phase55_w1_q_allbase_astra.py) on `research/phase-55-classical-recurrence-and-discrepancy`. Script SHA-256 `40503566c60fb7ed72d804a597d4b88f0f6e58f2c256fd520d3e988217234fb2` (23,897 bytes, LF, no CR).

**Status.** Cross-provider AI review (xAI Grok 4.7 auditing OpenAI gpt-6.2-astra). This is not independent human peer review. It does not change an evidence label, a registration, or a benchmark status. No file other than this review was edited. No commit, push, Lean build, or Hail run was performed.

## Verdict

**Accept.**

No Critical, Major, or Minor defect. The \(2(b+1)Q^2\) argument, the Farey caps in (4), the two-cut identity, and the balanced-ternary equivalence all re-derive. The six exact optima, the finite-certificate counts, and both script modes match the note. Two nits are recorded below; neither affects a stated bound.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

**N-1. Stray bar in the run-length display** (note line 120). The displayed bound begins with a literal `|`. The inequality that is proved, and that the next paragraph uses, is
\[
h\le(\eta-1)n+1+(\eta-1)\log_b s+\log_b(1/c).
\]
The comparison coming out of (7) is strict, so the weak inequality is valid. Delete the bar.

**N-2. The constant 126 is not recomputed from the schedule** (`scripts/phase55_w1_q_allbase_astra.py`, lines 479–482). After the genuine reflected count is checked to be 4, the script sets `carry = 2`, doubles it five times, and checks `2*carry-2 == 126`. That is \(2^7-2=126\), not a column sum. The note's wording is that the BA-237 pulse prescribes this column, and the paragraph already cites the Phase 53 controls, where the height 126 is reconstructed. The fiber-size check itself is real.

## 1. Prescribed words

Notation: \(b\ge 2\), \(L\ge 1\), \(Q=b^L\), word code \(0\le a<Q\), \(y_n=\{b^n x\}\) for irrational \(x\). The cylinder is \([a/Q,(a+1)/Q)\). An irrational multiple never lands on a rational endpoint, so the open cylinder is the right target. The point \(0\) lies on the boundary of the first and last cylinders and is not an interior hit.

### The \(2(b+1)Q^2\) lemma

Let \(F\) be the rationals on the circle of denominator at most \(Q\), and \(\varepsilon=1/[2(b+1)Q^2]\). Distinct points of \(F\) are at least \(1/Q^2\) apart. Balls of radius \(\varepsilon\) are disjoint because \(2\varepsilon=1/[(b+1)Q^2]<1/Q^2\). A non-far shift therefore has a unique center.

If \(r_i\in F\) is the center at one step, then \(br_i\bmod 1\) is still in \(F\), and it lies at circular distance at most \((b+1)\varepsilon=1/(2Q^2)\) from the next center. Hence the centers multiply by \(b\). Also \(b\varepsilon\le 1/12<1/2\) for every \(b\ge 2\) and \(Q\ge 2\), so the signed error multiplies by \(b\) with no extra integer. Propagating from the last non-far shift gives (3): if \(s\le Q\) is the first denominator, then \(\|sb^nx\|\le s\varepsilon b^{1-h}\). An infinite non-far run forces the error to vanish, so an irrational has infinitely many far shifts. The constant in (3) is uniform in \(L\) because \(s\varepsilon\le 1/[2(b+1)Q]\).

At a far shift the \(Q+1\) points \(0,y,\ldots,Qy\) give some \(1\le j\le Q\) with \(\delta=\|jy\|\le 1/(Q+1)\). The nearest multiple \(u/j\) lies in \(F\), and farness gives the strict inequality \(\delta>j\varepsilon\). The mesh of step \(\delta\) has every gap at most \(\delta<1/Q\), including the gap through \(0\). Every open arc of length \(1/Q\) therefore contains a mesh point of positive index \(k\le\lfloor 1/\delta\rfloor\), and \(m=kj<1/\varepsilon=2(b+1)Q^2\).

The explicit rounding is correct on both orientations. Forward uses \(a'=a\); backward uses \(a'=Q-1-a\), which is the reflection of the target cylinder. With \(k=\lfloor a'/(Q\delta)\rfloor+1\),
\[
a'/Q<k\delta<(a'+1)/Q,
\]
the upper bound staying strict when \(a'/(Q\delta)\) is an integer because \(\delta<1/Q\). For \(a'>0\), \(m\le j\lceil A/j\rceil\le A+j-1\) with \(A=2(b+1)Q(Q-1)\). For \(a'=0\), which is exactly the words \(0^L\) and \((b-1)^L\), one has \(k=1\) and \(m=j\). In every case \(m\le A+Q-1<2(b+1)Q^2\). Infinitely many far shifts and a finite set of multipliers give one fixed \(m=m(x,b,w)\).

Checked edges. For \((b,L)=(2,1)\), \(Q=2\), \(\varepsilon=1/24\), \((b+1)\varepsilon=1/8<1/4\), and \(b\varepsilon=1/12<1/2\). For \((3,1)\), \(Q=3\), \(\varepsilon=1/72\), and \((b+1)\varepsilon=1/18<1/9\). The same separation holds for every \(b\ge 2\) and \(L\ge 1\).

The quantifiers do not swap. One fixed word of length \(b\), namely \(012\cdots(b-1)\), forces every alphabet symbol in that single multiple. Concatenating all words of one fixed length likewise keeps \(L\) outside the quantifier on \(m\). The factorial series \(x=\sum_{j\ge 3}3^{-j!}\) is the right counterexample to the swapped quantifiers: for each fixed \(m\), the copies of the ternary digits of \(m\) are eventually separated by more than the length of \(m\), the head contributes no carry, the zero frequency tends to \(1\), and every sufficiently long block of ones occurs only finitely often. In the Phase 54 triple the blocks are \(1\), \(11_3\), and \(21_3\). Only \(7x\) uses all three digits, and those blocks are \(21\) surrounded by zeros, so \(012\) occurs only finitely often. This is the sparse construction of Berend–Boshernitzan, Proposition 3.1.

### Farey caps

A shift is useful for cap \(M\) when \(\{my:0\le m\le M\}\) has circular gaps strictly less than \(1/Q\). Set \(K=M+1\). Consecutive Farey fractions of order \(M\) satisfy \(cs-at=1\) and \(s+t\ge K\). From every point \(ky\) there is a clockwise step of length \(u\), \(v\), or \(u+v\) to another point of the list, including the index \(k+s-t\) when neither \(k+s\) nor \(k-t\) lies in \(0,\ldots,M\). That fallback index is available, the two denominators cannot be equal, and \(0<u+v<1\). The largest gap is at most \(u+v\).

If the shift is not useful, then \(u+v\ge 1/Q\). Both denominators cannot be \(\ge Q\), because \(u+v\) would then be strictly less than \(1/Q\) for an irrational interior point. Both cannot be \(<Q\), because \(s+t\ge K\ge 2Q-1\). The small denominator \(s\) satisfies the strict trap (5). Equality in the comparison would make \(y\) rational.

The test (6) is sufficient. Consecutive trapped centers then satisfy \(\mathrm{dist}(br,r')<1/(st)\), so \(r'=br\bmod 1\), and the signed errors multiply by exactly \(b\) because their difference is an integer of absolute value less than \(1\). For \(K\ge 2Q-1\) one has \(E_t\le 1/Q\), and the starting denominator \(s<Q\) yields (7). An infinite non-useful run is impossible.

For \(b\ge 3\) and \(K=bQ\), writing \(u=s/Q\) and \(v=t/Q\),
\[
bv\frac{1-u}{b-2u}+u\frac{1-v}{b-2v}\le v+(1-v)=1.
\]
The first ratio is at most \(1/b\) for \(b\ge 2\), and \(b-2v\ge 1+2/Q>1\). No denominator in (6) vanishes. Thus \(M=bQ-1\).

For \(b=2\) and \(c=16/7\), \(K=\lceil cQ\rceil\), the same substitution is at most \(2v/c+(1-v)/(c-2v)\). The numerator identity
\[
(c-2v)^2-c(1-v)=4\bigl(v-3c/8\bigr)^2
\]
holds exactly, because \(7c/16=1\). The relaxed upper bound is at most \(1\), and \(c-2v\ge 2/7>0\) throughout the range \(v<1\). Thus \(M=\lceil 16Q/7\rceil-1\). A direct Fraction check of (6) at this closed form passed for 110 pairs, including \(b=2\) and \(Q\le 512\), the prime powers \(3,4,5,7,8,9\), and \(Q=b^L\) through length \(5\) where that power is at most \(512\).

These caps improve the published uniform bounds. Mahler gives \(m<b^{2L+1}=bQ^2\). Berend–Boshernitzan, Theorem 1.1, gives \(m<2bQ\). Bugeaud, Theorem 8.11, gives \(m\le b^{L+1}+b^L-1=(b+1)Q-1\). For \(b\ge 3\), \(bQ-1\) is smaller than each of those. For \(b=2\), \(\lceil 16Q/7\rceil-1<3Q-1\).

The backward grid is also correctly stricter than a direct quotation of Bugeaud's constant. With \(J=Q+Q/b-1\) and \(K=bJ\), the perturbed grid of \(q>J\) points has gap at most \((K+q)/(q(K+1))\). The worst case is \(q=J+1\), and
\[
(J+1-Q)(K+1)-QJ=Q/b>0,
\]
so the gap is strictly less than \(1/Q\). The backward lift preserves \(\lvert e\rvert\le 1/[q(K+1)]\) because the new denominator divides \(bq\) and is a multiple of \(q\). The window cap is \(M=(b+1)Q-b-1\).

Berend–Boshernitzan, Theorem 3.2, states that if the base is not a prime power then \(M(b,L)\ge(1-\varepsilon)b^{L+1}\) for all large \(L\). Combined with \(M_{\mathrm{opt}}\le b^{L+1}-1\), one gets \(M_{\mathrm{opt}}(b,L)/b^{L+1}\to 1\) for those bases. The lower bound is external, as labeled. After Example 3.1 the paper asks whether \(M(g,k)<g^{k+1}\) in general. Equation (4) answers that question for every \(b\ge 3\) and every \(L\ge 1\). It does not answer it for \(b=2\): \(16/7>2\), so the closed form sits above \(2^{L+1}\). The note does not claim the base-\(2\) asymptotic. For prime powers \(b\ge 3\) the upper bound \(M_{\mathrm{opt}}<b^{L+1}\) still holds; only the matching lower bound is restricted, which is what Theorem 3.2 requires.

The mesh cap need not equal \(M_{\mathrm{opt}}\). The decision procedure is the right one. Endpoints of all \(m\)-preimages, \(1\le m\le M\), together with the digit boundaries and their forward orbits, form a finite forward-invariant Markov partition. On each open atom the hit/avoid label is constant. An irrational survivor exists if and only if some strongly connected component has a vertex of internal out-degree at least \(2\): otherwise every infinite path is eventually periodic and the affine inverse branches force a rational point; with branching, there are uncountably many itineraries and at most two of them can name the same point. Failure of a uniform cap is exactly the existence of such a survivor.

The sharp values are
\[
(b,L)=(2,1),(2,2),(2,3),(3,1),(3,2),(4,1),\qquad M_{\mathrm{opt}}=1,3,7,2,8,6.
\]
Code \(0\) is a survivor at one less in every pair. An independent Tarjan implementation of the same partition reproduced all six pairs. Two of them are also hand checks, and they agree with Berend–Boshernitzan, who record equality \(M(g,1)=g-1\) for \(g=2\) and \(g=3\). For base \(2\), an eventually constant digit sequence is rational, so every irrational has both symbols infinitely often and \(M_{\mathrm{opt}}(2,1)=1\). For base \(3\), avoiding the digit \(1\) in both \(x\) and \(2x\) confines the orbit to a pair of intervals of length \(3^{-k}/2\), whose only infinite survivor is \(0\); the finite pigeonhole on \(\{1,2\}\) then fixes one multiplier, so \(M_{\mathrm{opt}}(3,1)=2\). The finite test (6) produces the larger caps \(3,8,16,6,23,11\), recomputed here from the Farey inequality alone. The closed forms are \(4,9,19,8,26,15\), which the note does not claim are minimal.

The gap conclusions have the right quantifiers. From \(|x-p/q|\ge c q^{-\eta}\) one gets \(\|sb^nx\|\ge c(sb^n)^{1-\eta}\). With (7) this is \(h<(\eta-1)n+1+(\eta-1)\log_b s+\log_b(1/c)\), hence the displayed weak bound. Useful starts therefore satisfy \(n_{j+1}\le\eta n_j+O_{x,b,L,\eta}(1)\), and \(U(N)\ge\log N/\log\eta-O(1)\). The sum of \(C_m(N)\) is at least \(U(N)\) at every \(N\), the maximum is at least \(U(N)/M\), and finitely many multipliers give one \(m\) with limsup at least \(1/(M\log\eta)\). The note correctly refuses an all-\(N\) bound for that same \(m\). For finite irrationality measure the liminf coefficient may be taken down to \(1/\log\mu(x)\). For \(\sqrt 2\) and \(\varphi\), Ridout on the finite set of primes dividing \(b\) or an integer in \(1,\ldots,Q\) gives \(h=o(n)\) and \(U(N)/\log N\to\infty\), with no positive-density claim. The constants \(\eta=711/100\) for \(\pi\), \(358/100\) for \(\ln 2\), and \(\mu(e)=2\) match Zeilberger–Zudilin (\(\mu(\pi)\le 7.103205334137\ldots\)), Marcovecchio, Theorem 1.1 (\(\mu(\log 2)<3.57455391\)), and the classical measure of \(e\).

The Phase 54 comparison quotes Theorem 2 of the base-\(4\) pair and the base-\(3\) triple exactly: denominators \(4\log\eta\), \(8\log\eta\), \(2\log\eta\), and \(6\log\eta\). The ordered words \(012\) and \(0123\) have caps \(3\cdot 3^3-1=80\) and \(4\cdot 4^4-1=1023\).

## 2. Two-cut identity

The four polynomials are right. The fractional part of \(\sqrt 2\) has \((B,C)=(2,-1)\); of \(\varphi\), \((1,-1)\); the complements \(2-\sqrt 2\) and \(2-\varphi\) have \((-4,2)\) and \((-3,1)\).

Write \(d=2^m\), \(2^my=p+z_m\), and \(dz_m=q+z_{2m}\). Splitting the product at sum \(2m\) gives \(pq/d=X_m+W_m\), with \(X_m\) an integer. New-new pairs have sum greater than \(2m\), so they do not enter \(T_{2m}\). Old-old pairs contribute \(p^2\), and each mixed pair of sum at most \(2m\) contributes twice. Hence \(T_{2m}=-Q_m-Bq-2X_m\). The root equation is \(-Q_m=(2p+Bd)z_m+z_m^2\). Substituting \(dz_m=q+z_{2m}\) cancels the cross terms and leaves
\[
T_{2m}-2W_m=z_m^2+D_mz_{2m},\qquad D_m=B+2p/d.
\]
Since \(2pq/d-2W_m\) is an even integer, \(\|2W_m\|=\|2pq/d\|\le z_m^2+|D_m|z_{2m}\). If \(D_m>0\) and the signed right-hand side lies in \((0,1)\), then \(T_{2m}=\lceil 2W_m\rceil\). For a general binary real the same expansion produces the extra term \(-d^2P(y)\). The overlap identity is support-only; the signed identity is the root condition.

The mass bound (2) follows. On \([B,B+2)\) one has \(|D_m|\le D=\max(|B|,|B+2|)\le 4\). Summing geometric tails gives \(\sum_{j=1}^K z_j\le S(K)+2\), and \(z_m^2\le z_m\), so
\[
\sum_{m=1}^N\|2W_m\|\le(D+1)(S(2N)+2).
\]
Saturation is not used. If \(g\) zeros follow both cuts, the summand is \(<(D+2^{-g})2^{-g}\). Each one in the first \(2N+g\) places spoils at most \(g\) cuts through the left window and at most \(\lceil g/2\rceil\) through the right window. Under the Phase 54 profile \(S(N)\sim\sqrt{8N/\pi}\), any \(g\to\infty\) with \(g=o(\sqrt N)\) leaves \(o(N)\) failures, and \(\|2W_m\|=2\,\mathrm{dist}(W_m,\tfrac12\mathbb Z)\). The note does not turn this into a new defect exponent. That refusal is correct: a pointwise violation by a non-saturated control does not obstruct an \(O\)-statement, and (2) has no matching lower bound.

The finite counts are the verifier's. Across \(4\times 81=324\) cuts, repeated fibers occur at \(305\) and the certified right-hand side of (1) is below \(1/2\) at \(32\). Both numbers were recomputed from an independent floor-and-bit implementation. The printed exclusion witnesses are
\[
(2,2051),\ (2,1812),\ (-4,2051),\ (-4,1812),\ (1,2051),\ (1,1812),\ (-3,1800),\ (-3,1812),
\]
split-bit first and BA-237 second, in the note's orientation order. The predicate uses a strict upper bound on both unknown tails after \(7000\) bits, so every continuation of the tested prefix fails, and the reflected-pair sum is checked directly against \(\|2pq/d\|\). The split-bit set is Phase 53's \((P_0\cup 2P_0)\setminus\{0\}\). The schedule is the same Beatty rule as Phase 53: floors of \(r^2\pi/8\) from the Machin form \(2\arctan(1/5)-\arctan(1/239)/2\), with the same modulus recurrence. The shorter arctangent series is accepted only when the enclosure determines a unique floor.

## 3. Balanced ternary

For every real \(x\), \(\tau_n=3^nx-\lfloor 3^nx+1/2\rfloor\) lies in \([-1/2,1/2)\), and \(t_i=A_i-3A_{i-1}\) lies in \(\{-1,0,1\}\). The half-open interval is essential: the tie \(\tau=-1/2\) produces \(t_i=-1\), not \(-2\). The tail formula \(\tau_n=\sum_{k>n}t_k 3^{n-k}\) follows by induction from \(3\tau_{n}=t_{n+1}+\tau_{n+1}\). The first nonzero term dominates, because the remainder is at most half its size and the resulting sum is nonzero.

Ordinary digits satisfy \(p_n=A_n-\rho_n\) and therefore \(d_i=t_i+3\rho_{i-1}-\rho_i\). If \(t_i=0\), then \(\tau_i=3\tau_{i-1}\), so the two signs agree and \(d_i\in\{0,2\}\). If \(t_i\ne 0\) and \(j\) is the next nonzero place, \(\mathrm{sgn}(\tau_{i-1})=\mathrm{sgn}(t_i)\) and \(\mathrm{sgn}(\tau_i)=\mathrm{sgn}(t_j)\). The four pairs are:

| \((t_i,t_j)\) | \(d_i\) |
|---|---|
| \((+,+)\) | \(1\) |
| \((-,-)\) | \(1\) |
| \((+,-)\) | \(0\) |
| \((-,+)\) | \(2\) |

So \(d_i=1\) if and only if the signs agree, and the ordinary \(1\) stands at the first place of the pair. A terminal string of zeros makes \(x\) rational; every irrational has a next nonzero digit. Thus infinitely many equal-sign successors are equivalent to infinitely many ordinary ternary ones. An independent reconstruction of both floor sequences through \(400\) places reproduced \((260,130)\) for \(\sqrt 2\) and \((280,154)\) for \(\varphi\), with no mismatch of the four rows and no ordinary \(1\) on a zero trit.

The norm identity \(Q_i=-\tau_i(2A_i+B3^i+\tau_i)\) is the monic equation at scale \(3^i\). For \(P(X)=X^2-2\) and \(P(X)=X^2-X-1\) the second factor equals \(3^i(2x+B)-\tau_i>0\), so \(\mathrm{sgn}(Q_i)=-\mathrm{sgn}(\tau_i)\) and \(t_i Q_i<0\) detects equal signs at the earlier cut. At the later cut, \(A_j\equiv t_j+3^g t_i\pmod{3^{g+1}}\) once \(j\ge g+1\). The terms carrying \(B\) and \(C\) vanish at that modulus, and
\[
(Q_j-1)/3^g\equiv 2\pmod 3
\]
for equal signs and \(\equiv 1\pmod 3\) for opposite signs. Trailing zeros contribute an exact factor \(3^{2v}\). The residue depends only on the two signs, so every finite prefix has continuations of both classes. The Thue–Morse gap word, with gaps \(1\) or \(2\) and alternating signs, is aperiodic, has bounded gaps, and stays in the opposite class for both polynomials. The archimedean test uses the root; the congruences do not.

## 4. Literature and priority

Checked against the public texts named in the note.

- Mahler, as quoted by Berend–Boshernitzan: \(M(g,k)<g^{2k+1}\). The note's \(m<b^{2L+1}\) matches, and it is correctly described as stronger than \(2(b+1)Q^2\).
- Berend–Boshernitzan, Theorem 1.1: \(m<2g^{k+1}=2bQ\). Theorem 3.2 and the question after Example 3.1 are stated as used in §1 above. Proposition 3.1 and the equality cases \(M(2,1)=1\), \(M(3,1)=2\) agree with the exact optima.
- Bugeaud, Theorem 8.11: \(1\le m\le b^{n+1}+b^n-1\), which is \((b+1)Q-1\). The note's citation matches the book, including the comparison with the older \(2b^{n+1}\) bound.
- Glasner quantifies an infinite set and a resolution before choosing one integer. Alon–Peres, Corollary 7.2, is the Furstenberg argument for Mahler's finiteness result; Berend–Boshernitzan cite it that way. A uniform \(m\) for every infinite \(X\) is impossible.
- Kelly–Lê, arXiv:1210.2083, Theorem I, is Glasner's theorem. Their Theorems 1–3 are about torus homomorphisms and polynomial matrix dilations. The cardinality bounds constrain the set being dilated. They do not supply one \(m\) for every irrational.
- Vandehey, *Integers* 18 (2018), A30: the preprint states \(n_z(N)\ge\sqrt{2N}(1+o(1))\) and, infinitely often, the coefficient \(2/\sqrt{2\sqrt 2-1}\). Those are a liminf coefficient and a limsup lower bound. Dubickas, Theorem 3, gives the eventual bound \(D(\sqrt d,N)>\sqrt{2N}-2\) and \(\limsup D(\sqrt d,N)/\sqrt N\ge\sqrt{8/\pi}\) for every square-free \(d>1\). The slide file `vandehey_2010518.pdf` has SHA-256 `db99080bf319831d1d4f49b1a440d677198895b6beaa010b60ecf0ac6c39d733`, recomputed in this review (284,793 bytes). The \(\sqrt 2\) page lists \(A(N)\ge\sqrt{2.119N}(1+o(1))\) with a question mark and “(V., unpublished)”, in the same radical notation as the published \(\sqrt{2N}\) line. It is an announced comparison for ones of \(\sqrt 2\), with no proof on the slide and no statement for \(\varphi\) or for zero digits. Candidate P's coefficient \(\sqrt{117/50}=\sqrt{2.34}\) is larger than \(\sqrt{2.119}\) and smaller than \(\sqrt{8/\pi}\); the note separates the talk, the two published theorems, and the internal paper proof.
- Yu (2015) is hedged exactly as far as the audit went: the unrestricted coefficient \(0.4585\) is taken from Kohonen, and the journal derivation was not rechecked. Alzahrani's Theorem 1.1 states \(0.45504\), while the terminal numerical value \(0.4550452314\) is larger. The integral objection agrees with the Phase 52 audit: the printed formula gives \(\int_0^1 H=B/2\), and \(0.6412020796/2=0.3206010398\), against the substituted grid value \(0.0910416766417302\). This review did not reopen the thesis PDF; it checked that the note repeats that primary-source objection and does not promote the thesis figure to a certified bound.
- Candidate Q's \(50/117\approx 0.42735\) lies below both unrestricted figures cited above and above the restricted figure \(0.41983\). Priority is left Open. The note records that MathSciNet and an exhaustive zbMATH search were not done.

Historical priority of the Farey refinement is Open in the note. Nothing checked here contradicts that label, and nothing checked here is a priority claim.

## 5. Replay and AST

Local host: Windows AMD64, CPython 3.13.13. Both of the following exited \(0\), with empty stderr and byte-identical stdout:

```sh
python -I -B scripts/phase55_w1_q_allbase_astra.py
python -I -B -O scripts/phase55_w1_q_allbase_astra.py
```

| artifact | SHA-256 | size |
|---|---|---|
| script | `40503566c60fb7ed72d804a597d4b88f0f6e58f2c256fd520d3e988217234fb2` | 23,897 bytes |
| stdout, both modes | `ad0493575fa3331ed11c5b1fde935895a927f31f0e4ba673f6c15b72ae7572af` | 927 bytes |
| stderr, both modes | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 bytes |

The stdout hash is the empty-stderr constant on the last row and the note's recorded stdout hash on the middle row. The writer emits `\n` only. This review did not repeat the Hail SSH run. The source hash is the hash the note says was sent there.

An independent `ast.walk` found \(0\) `ast.Assert`, \(0\) `ast.Div`, \(0\) `ast.Pow`, and \(0\) float or complex constants. Calls to `float`, `complex`, `eval`, `exec`, `compile`, and `pow` are absent. Imports are `ast`, `sys`, `bisect`, `fractions`, `math`, and `pathlib`. Arithmetic in the executed paths uses integers and `Fraction`. The ten negative controls are the ten strings in the script, and the run reports `syntax negative controls 10`.

The printed certificate lines agree with the note: Farey caps \((3,8,16,6,23,11)\); exact optima \((1,3,7,2,8,6)\) with failing code \(0\); root controls \((305,32)\); balanced pairs \((260,130)\) and \((280,154)\); \(1728\) continuation checks; \(160\) alternating steps; factorial places \(3!,\ldots,7!\) and multipliers \(1,\ldots,81\).

## 6. Labels

Infinite deductions are marked **Paper proof**. Named approximation theorems, including Ridout, Zeilberger–Zudilin, Marcovecchio, and the Berend–Boshernitzan lower bound, are marked **External input**. Code checks are marked **Finite certificate**. The defect exponent, the equal-sign question for the actual constants, and historical priority are marked **Open**. The note says that the finite computations do not change a benchmark status, and that self-review and cross-model review are not independent human peer review. Those separations are observed in the text. This review is another cross-provider AI review, not independent human peer review.
