# R2-Ex-EulerDisc-Grok review of signed Padé hits and ordinary cofactor multiplicity

**Reviewer:** R2-Ex-EulerDisc-Grok (Grok 4.7), cross-provider audit of W2-Ex-EulerDisc (Sol xhigh).
**Targets:** [w2-ex-euler-disc-sol.md](w2-ex-euler-disc-sol.md), [phase57_w2_ex_euler_disc_sol.py](../../scripts/phase57_w2_ex_euler_disc_sol.py).
**Scope:** The signed Padé hit law on the certified alternating window, the disjoint predecessor rows it adds on consecutive exceptional departures, the at-most-three multiplicity of a fixed primitive ordinary row, the six guarded controls, and the evidence labels. This is a cross-provider AI review. It is not independent human peer review, and it changes no evidence label, registry entry, or benchmark status.

## Verdict

**Accept.**

No Critical, Major, or Minor findings. Two Nits are recorded below; neither affects a stated bound. The signed shadow (2)–(3), the conditional packing gain (6), and the multiplicity bound of three are correct, including the parity and divisibility edges. All six controls pass the doubled-prefix congruence, the alternating hit law, two strict \(\delta=1/2\) exceptions, and exact two-column reconstruction on their own continued fractions, and they contribute 6, 7, 7, 8, 7, 7 extra packing rows. Euler's exceptional share, any unconditional improvement of the two leading discrepancy coefficients, and `OB-16` remain **Open**.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

**N-1. Two unmatched backticks in the prose.** The summary sentence opens an inline code span at ``1–2``, and the last sentence of §4 opens one at ``3``. The labels in the section headings and in §5 still say which statements are unconditional.

**N-2. The mod-six comparison uses a slack of one.** With the first hit \(h\in\{2n-d-1,2n-d\}\) and the single pivot at \(2n-1\), the number of new rows is at most \(d\). The note's "at most \(d+1\)" remains a true upper bound and is not an input to (4) or (6).

## What was re-derived

**The signed cell.** From the Wave I identity \(8A_{2n}=4m3^n+P-7\), valid whenever \(|2Y-P|<1\),
\[
2Y-P=8\cdot3^{2n}e-(8A_{2n}+7)=8x_{2n}-7.
\]
Thus \(x_{2n}=(7+\varepsilon)/8\) with \(\varepsilon=2Y-P\neq0\). The inherited estimate is \(|\varepsilon|<2048\cdot3^{2d}/k\), since \(128U^2=2048\cdot3^{2d}\) for \(U=4\cdot3^d\). The orbit of \(7/8\) under multiplication by 3 alternates between \(7/8\) and \(5/8\). For \(0\le j\le L\), where \(L\) is maximal with \(4096\cdot3^{2d+L}\le k\), the perturbation \(\delta=3^j\varepsilon/8\) satisfies \(|\delta|<1/16\). That disk stays inside the basin where
\[
\|2x_{2n+j}\|=\tfrac14-(-1)^j\,3^j\varepsilon/4,
\]
because the displacement has slope \(-2\) at \(7/8\) and \(+2\) at \(5/8\), and \(|\delta|<1/16\) does not reach the midpoint \(1/2\) of either doubled phase. The hit threshold \(1/4\) is therefore crossed exactly when \((-1)^j\varepsilon<0\). An exact `Fraction` check for both signs of \(\varepsilon\) and \(0\le j\le5\) reproduces the formula and the hit bit. If \(L\ge1\), the last hit in the window is \(2n+L\) or \(2n+L-1\).

**Where the first hit sits.** Two or more ones still ahead put \(2x\) in \([8/9,10/9)\), so the displacement is at most \(1/9\). At the last one, shift \(v-1=2n-d-1\), the displacement equals \(|2x_v-1|/3\). Maximality keeps the next digit off 1, so this value lies in \((1/9,1/3)\). If it is still below \(1/4\), the uncentered magnitude at \(v\) lies in \((1/3,3/4)\) and the centered displacement is strictly above \(1/4\). Hence \(h=t(p)\in\{v-1,v\}\), including a start that already has only one one left. Combined with the location of \(r\),
\[
d+L-1\le r-h\le d+L+1.
\]

**Disjoint extra rows.** Exceptionality and the propagation \(1/4\le3^{t(p)-p}d_p<3/4\) give \(t(p)>(2-\delta)p-1\). If \(r\ge u=h+K\), then \(t(u)-u\le d+L+1=O(\log n)\), which cannot meet that lower bound for large \(u\) and fixed \(\delta<1\). Thus a late exceptional successor has \(r<u\). The \(K\)-block of \(r\) then adds exactly the indices \(h+1,\ldots,r\). The successor gap \(t(u)-u>(1-\delta)u-1>K\) places the next block after \(r\). Distinct selected edges contribute disjoint added sets. The quadratic sum (5) follows: successive selected departures satisfy \(p_{i+1}>(2-\delta)p_i\), the run hypothesis gives \(n\ge p_i/2\), and \(L\ge\log_3 n-2d-\log_3\log n-O(1)\) once \(d\le\beta\log_3 n\) with \(\beta<1/2\), because then \(3^d=o(\sqrt n)\) and the inherited scale is \(k\gg n/\log n\). The hypothesis \(\beta<1/2\) is necessary for \(L\to\infty\).

Formula (6) is a valid sufficient condition. On a short arc the outside count is at least the ordinary union of \(K\)-blocks plus these extra rows. The ordinary union is already at least the Phase 56 main term, and \(M\ge\rho J\) with \(J\ge X/\log2-O(\log X)\) produces the displayed multiple of \(\rho^2\). Both lower bounds apply at once; the \(O(M\log X)\) error is \(o(X^2)\). If along a sequence of \(N\) the normalized gap tends to \(1/(\log3\,\log2)\), then the exceptional share tends to 1 and \(M/J\to0\) for every fixed \(\delta\in(0,1)\) and \(\beta\in(0,1/2)\). No positive lower bound on \(M/J\) for the orbit of \(e\) is proved.

**Multiplicity, including the edges.** For \(k\ge1\) and \(l=\lfloor(k+5)/3\rfloor\), the three maps
\[
(r,-r-2s),\qquad(r-s,r+s),\qquad(2r-s,-s)
\]
are the change-of-basis matrices from \((q_k,q_{k+1})\) to \((D_l,D_{l-1})\), with determinants \(-2,2,-2\). They were checked against the ordinary recurrence for eight primitive rows and all \(1\le k\le77\). If \(\gcd(r,s)=1\), then \(\gcd(A,B)\in\{1,2\}\): any common divisor divides \(2r\) and \(2s\). This was checked on all primitive pairs with coordinates in \([-40,40]\) (11,760 images, no exception).

A high-valuation occurrence forces both primitive coefficients to be \(\ell\)-adic units. For \(\ell=3\), \(\gcd(A,B)\in\{1,2\}\) forbids a factor 3. For \(\ell=2\), one factor of 2 is removed when it is present, and the remaining pair is odd: a mixed-parity pair would make \(aD_l+cD_{l-1}\) odd, hence the original form would have 2-valuation 1. On one odd pair the even condition \(c\equiv a\pmod8\) and the odd condition \(c\equiv-a\pmod{64}\) cannot hold together, because \(a\equiv-a\pmod8\) forces \(a\) even. The two odd classes modulo 4 are a single congruence and contribute two slots when it holds.

The parity split is exhaustive and matches the note:

- If \(r\) is odd and \(s\) is even, type 3 always has mixed parity after removing 2. Type 1 contributes both odd classes exactly when \(32\mid s\), and type 2 contributes the even class exactly when \(4\mid s\). Both can occur together, and the total is then 3.
- If \(r\) is even and \(s\) is odd, type 1 has mixed parity. Type 3 contributes the even class exactly when \(4\mid r\), and type 2 contributes both odd classes exactly when \(32\mid r\). The case \(r=0\), which is divisible by 32, is included and attains 3, for instance on \((0,1)\).
- If both are odd, type 2 normalizes to opposite parities and drops out. Type 1 contributes only the even class, and only when \(4\mid(r+s)\). Type 3 contributes the odd classes only when \(32\mid(r-s)\). These two congruences are incompatible: \(r\equiv s\pmod{32}\) implies \(r+s\equiv2s\equiv2\pmod4\).

The same split, tested on every primitive pair with coordinates in \([-96,96]\), produced no extra combination and no missing one. Across all 12,288 residues modulo 128 that are not both even, the script's counter and this unit-coefficient counter agree exactly, with histogram \((5888,5632,256,512)\). The maximum 3 is attained, so the constant in the theorem is sharp at the level of congruences.

Inside one pair type and one index class, the ratio gap has valuation \(v_3(l-l')\) on each class modulo 3, \(2+v_2(l-l')\) on even indices, and \(4+v_2(l-l')\) on each odd class modulo 4. These identities were rechecked for all \(1\le j<i\le95\). The class residues of \(D_l/D_{l-1}\) are \(-1\pmod3\) for \(l\equiv0\) and \(+1\pmod3\) otherwise, also through index 95. Two such indices at most \(T_0\) would then differ by more than \(T_0\) once the ratio is pinned to precision greater than \(\log_\ell T_0+5\). The margin 5 covers the even dyadic formula, which is the tightest: there \(2+v_2(l-l')<2+\log_2 T_0\le\log_2 T_0+5\). Equal index and equal type determine \(Q_u/g\) and \(m_u/g\) by the adjacent determinant \(\pm1\). Each allowed slot therefore contributes at most one pair (reduced fraction, column index), and there are at most three slots.

On a greedy chain the reduced arrival fractions are distinct. A repeated nearest rational at starts \(p<v\) with \(v\ge t(p)+K\) would give displacement at most \(\tfrac12 b^{-K}<1/(b+1)\) at the intervening hit. For \(\ell\in\{2,3\}\) dividing \(b\), the carry bound \(0<|C|<b^K\) holds for every \(K\ge2\) and \(b\ge2\), since \(2b^K>b+1\). If \(b=\ell^\alpha\), then \(v_\ell(C)\le\alpha K-1\) even on a hit departure \(u-p=K\), so every arrival meets the valuation hypothesis. For a general multiple of \(\ell\), an exceptional departure supplies the extra digits \((1-\delta)p\). With \(T_0=N^A\) and \(A\) large enough to contain the Wave I indices \(O_b(N)\), every sufficiently late eligible row on the chain of \(e\) is counted. The resulting bound of three does not force a subunit share: the allowed heights at scale \(b^{(1-\delta/2)u}\) are exponential in \(u\). Bases coprime to 6 are outside this valuation argument.

**The six controls.** For \(h=8\), \(n\) runs through \(6561,6568,6576,6583,6591,6598\), one full set of residues of \(k\pmod6\), with \(d=2\) and odd shadow length 9. The rational enclosure of \(\log(3^{40})\) gives the same floors from both ends, \(p_0=1932\) and \(K=27\). Each root is the odd Hensel lift of the displayed square, and the prefix identity
\[
8A_{2n}=4m3^n+P-7,\qquad P=-4\cdot3^d+8v+7,
\]
holds by expanding \(A=(m-1)/2\) and the block of \(n-d\) ones. The suffix congruence is the same lift against \(F=-\sigma D_{k-1}D_k\). The odd-length initial segment of \(7/8\) leaves phase \(5/8\), whose next pure digit is 1. Digit 1 makes \(\varepsilon<0\) and digit 2 makes \(\varepsilon>0\), agreeing with spike digit \(1+(k\bmod2)\) on all six classes. The last certified hit is then \(2n+4\) or \(2n+5\). Classes \(0,1,5\) have suffix 2 and first hit \(2n-d\); classes \(2,3,4\) have suffix 0 and first hit \(2n-d-1\). The six extra-row counts are therefore forced to be \(6,7,7,8,7,7\), which is the replay order. Each restart satisfies \(r<u=\mathrm{first\ hit}+K\), the added block is disjoint from the next spike block, and both endpoints are strict \(\delta=1/2\) exceptions on the whole cylinder. The centered residuals of the control's own columns reconstruct \(Q_u\) and \(m_u\). Column bit lengths near \(15{,}600\) match the scale \(3^{(3/4)u}\). The literal Euler denominator form has no match on these six carries.

The asymptotic reading is the same. For large \(h\) the chain enters at \(n+O(h)\), both waiting ratios tend to 2, and every fixed \(\delta\in(0,1)\) makes the two departures exceptional. The truncation at the first spike is reduced because that digit is 1 or 2. Its distance to any earlier convergent is at least \(1/(H_0 q)\), and the tail \(O(3^{80}/H_0^2)\) leaves a lower bound \(1/(2H_0 q)\), so \(q_{k+1}<2H_0\). Both residuals then fall below half the carry modulus once \(\delta<1\). Zhang's exponent is not required for this reconstruction.

**Denominator-only matching.** Given only \(\sigma(q_{k+1}z_k-q_kz_{k+1})=2\cdot3^u\) and a carry in \([1/4+\eta,3/4-\eta]\), unimodularity builds an integer \(m\equiv C\pmod{3^{u-p}}\). The convergent estimate gives
\[
|2\cdot3^ue-m|\le3^{-((1-\delta)/2+o(1))u},
\]
so \(m\) is the nearest Euler numerator, the proposed hit is the true first hit, and the departure is exceptional for every fixed positive departure parameter. The arrival is exceptional for every fixed \(\delta'\) with \((1+\delta)/2<\delta'<1\). If the same equality held at unbounded arrivals of one fixed control, the reconstructed rationals would converge to both that control and to \(e\). A fixed graft, including each of the six, is therefore incompatible with literal Euler matching at unbounded shifts. The six zeros are a finite comparison.

## Evidence labels

The signed hit law, the disjoint packing rows, the multiplicity bound of three, the guarded family, and the denominator-only implication are **Paper proof**. The ratio isometries and the mod-six pivot are the inherited proofs cited in §§2 and 5. Formula (6), and the Wave I coefficient under a subunit exceptional share, are **Conditional** on those share hypotheses along the chain. Davis's Theorem 1, used for the envelope \(t(p)\le2p+O_b(\log(2p))\), and Euler's continued fraction are **External input**. Zhang's Theorem 1 is **External input** and is optional for the centered reconstruction proved in §3. The verifier is a **Finite certificate**. The exceptional share for \(e\), an unconditional leading coefficient larger than \(1/(\log b\cdot\log2)\), and prescribed ternary digit occurrence (`OB-16`) are **Open**. No benchmark status changes.

## Replay

The audited script is 12,841 bytes, LF endings, SHA-256 `6871b9cbd1011c1aa8ed62b21eb161c27912918b4ed7fb655d659cc8ee9a9c30`. An independent `ast` walk counted 4,039 nodes: no `ast.Div`, no `ast.Assert`, no float or complex constant, and no `float` or `complex` name, attribute, or alias.

Windows x86-64, CPython 3.13.13, from those working-tree bytes:

```text
python -I -B   scripts/phase57_w2_ex_euler_disc_sol.py    exit 0   stdout 910 bytes   stderr 0
python -I -B -O scripts/phase57_w2_ex_euler_disc_sol.py   exit 0   stdout 910 bytes   stderr 0
```

The two stdout buffers are byte-identical. Stdout is 910 LF-only ASCII bytes, SHA-256 `e41e6af1cb6bc063c8ee7f196d4141496c725b49c39c65d8a7da22ff44fd9835`. Empty stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The transcript reports ternary counts `3 3 2 1`, dyadic histogram `5888 5632 256 512`, 549 ordinary column checks, and 1,387 isometry checks. The six controls are the cuts and extra-row counts stated in §5, with chain parameters `40 1932 27` and Euler projection 0 on every carry. These hashes are the hashes stated in the note.

Cross-provider AI review is not independent human peer review.
