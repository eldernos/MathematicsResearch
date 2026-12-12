# R1-B2-LogSurviving-Grok · Cross-provider review of W1-B2-LogSurviving

**Verdict: Accept.**

Reviewed [notes/phase58/w1-b2-log-surviving-astra.md](w1-b2-log-surviving-astra.md) and [scripts/phase58_w1_b2_log_astra.py](../../scripts/phase58_w1_b2_log_astra.py). No Critical, Major, Minor, or Nit finding. The rational match-count bounds (8) and (8a), the conditional entropy inequality (10), the paired 5-insertion control, and the conditional transfer toward \(D^-(\ln 2;4)<1\) re-derive as stated. The finite certificate replays exactly. `OB-12` stays Open. \(D^-(\ln 2;4)<1\) stays Open. No benchmark status changes.

**Provenance.** This is a cross-provider AI review. It is not independent human peer review. It changes no evidence label, registry entry, or benchmark status. The only file written for this review is this note.

## Exact replay

Local Windows AMD64, CPython 3.13.13, the interpreter named in the lane note. Both processes were started from the repository root. Stdout was captured as the script's raw ASCII bytes.

| Command | Exit | Stderr | Stdout bytes | Stdout SHA-256 |
| --- | --- | --- | --- | --- |
| `python -I -B scripts/phase58_w1_b2_log_astra.py` | 0 | empty | 529 | `5d04afdb0fb34f50508b2cb555feb739636503059e09922085f70ca71eb5e57b` |
| `python -I -B -O scripts/phase58_w1_b2_log_astra.py` | 0 | empty | 529 | `5d04afdb0fb34f50508b2cb555feb739636503059e09922085f70ca71eb5e57b` |

The two stdouts are byte-identical, LF-terminated ASCII. Stderr is 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. The script file SHA-256 is `5118eb16b5c3871a0c2c22ad754907ce160e219260366367e9c2e991637f6227`. All three hashes match the lane receipt.

An independent walk of the source AST, separate from `audit_source`, finds no `ast.Div`, no `ast.Assert`, no `float` or `complex` name or attribute, and no float or complex constant. The same walker rejects the probes `float(1)`, `complex(0)`, `1.5`, `3j`, `2/3`, `assert 1`, `x.float`, and `x.complex`. Floor division is accepted. The `-O` run has nothing to strip, and the bytes match.

The replay prints, in packet order \(q=9,27,81,243\),

| \(q\) | true | unrestored \(Z\) | phase restored | boundary changes | rational (8b) | \(H(B\mid C)>\log(16/5)\) |
| --- | --- | --- | --- | --- | --- | --- |
| 9 | 2 | 1 | 2 | 2 | 3 | no |
| 27 | 12 | 7 | 12 | 3 | 12 | no |
| 81 | 24 | 23 | 24 | 0 | 24 | yes |
| 243 | 56 | 67 | 56 | 0 | 56 | yes |

These are the lane's finite counts. The same run reports the first ratio witness \((a,J)=(2670,4229)\), 12 unwrapped odd recoveries, 5,460 carry words, 12 off-diagonal cells, 40 raw hits and 96 crossings out of 120 post-insertion cells, paired-grid raw hits \((0,2)\) on both the 327-bit and 94-bit grids, and the crowded-tail rows \((11,1238,199)\) and \((23,1737,96)\).

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

None.

## 1. Rays, packets, and the uniform tail \(\eta\)

**Paper proof, re-derived.** The term of index \(m=d2^j\) in \(\ln 2\) is \((1/d)2^{-s_{d,j}}\). Thus \(F_5\) and \(F_7\) are exactly the odd parts 5 and 7, and \(Z\) keeps every other positive index, including 1 and the composite rays 15, 21, 25, 35. On \(B_q\), \(q=3^a\ge 9\), the even indices from \(q+1\) through \(3q-1\) number exactly \(q\).

The core subsum through \(3^a=q\) has \(qG_i\) integral and prime to 3, so \(\{3G_i\}\) has denominator \(q/3\) and \(12G_i\) lies on the lattice of step \(3/q\). The omitted core tail at \(i\le 3q-1\) is strictly less than \(1/(5q)\): the term at \(3q\) is at most \(1/(6q)\), and the terms from \(9q\) onward are negligible beside \(1/(30q)\). The distance from \(12G_i\) up to the next integer is at least \(3/q\), while \(12/(5q)<3/q\), so \(\lfloor 12\cdot 2^i S\rfloor=\lfloor 12G_i\rfloor\). The label \(b_n\) is that residue modulo 4, which is the Phase 55 unused fourth label.

The first omitted effective exponent on each removed ray is at least \(i+1\), and later exponents on the same ray differ by at least \(d2^j+1\ge 6\). Hence
\[
0<\eta_i\le\frac{1/5+1/7}{2(1-2^{-6})}=\frac{384}{2205}<\frac14.
\]
Adding \(\eta_i\) therefore raises the unwrapped base-4 floor by at most 1, including at equality. A long string of threes may still change every digit in a block. The bound allows linearly many boundary crossings.

## 2. The ratio window, the reset, and the composite ray

**Paper proof, re-derived.** The conditions \(J\equiv 1\pmod 4\) and \(J\equiv 5\pmod 6\) are simultaneous exactly when \(J\equiv 5\pmod{12}\). From \(j=2\) the 5-ray multiplier is \(2\bmod 5\), and the residues cycle \(1,3,2,0\), so \(a_{5,J}=0\). The 7-ray multipliers alternate \(4,1\) according to the parity of \(j\), and the residues from \(j=0\) cycle \(1,5,6,4,5,0\), so \(a_{7,J}=0\). The 15-ray multiplier is \(2\bmod 15\) for \(j\ge 2\), and the residues from \(j=2\) cycle \(2,5,11,8\). Thus \(a_{15,J-1}=11\).

Because \(\log_2 3/12\) is irrational, the sequence \(a\log_2 3\bmod 12\) is dense, and the target interval for \(a\log_2 3-J\) has positive length \(\log_2(37/36)\). Infinitely many pairs \((q,J)\) satisfy \(36u/5<q<37u/5\) with \(u=2^J\). On \(q<i\le 5q/4\) both the Taylor cut and the effective cut of each removed ray stop at \(j=J\), since the next Taylor indices are \(10u\) and \(14u\), both larger than \(37u/4\ge 5q/4\). The vanished residues make \(P_i=L_i\) an integer, and the next effective exponent leaves \(\eta_i=O(2^{-q/12})\). Reducing \(Y_i\) modulo 1 recovers \(\{H_i-G_i\}\).

The windows \(I_-=[35u/4,9u]\) and \(I_+=[41u/4,21u/2]\) sit inside \(B_q\), the first inside the simultaneous-removal range and the second after \(s_{5,J+1}=10u+J+1\). Throughout both, the 15-ray stops at \(s_{15,J-1}\). The head is therefore
\[
2^i F_{15}\equiv\frac{[11\cdot 2^{i-s_{15,J-1}}]_{15}}{15}+e_i\pmod 1,
\]
with \(0<e_i\le 2^{i-15u-J+1}/15\). Even rows alternate the numerators 11 and 14. This pins one composite subsum of \(Z\). It supplies no law for the complementary odd parts.

An independent integer recurrence through \(J=4229\) confirms the three reset statements, and a separate ascending search confirms that \((a,J)=(2670,4229)\) is the first witness with \(J\equiv 5\pmod{12}\). The displayed sample \(J=5\), \(q=243\) lies above \(37u/5\), as the lane says.

## 3. Odd coordinates and the absolute floor

**Paper proof, re-derived.** Write \(E_i=TM\) with \(T=2^{\lfloor\log_2 i\rfloor}\) and \(M\) odd. A retained summand of age \(i-m\) has 2-valuation \(\log_2 T+i-m-v_2(m)\), so only ages below \(\log_2 T\) can affect \(w=[E_i Y_i]_T\). With \(\theta=w/T\) and \(M Y_i=q'+\theta\), the odd coordinate is \(J_i=[q']_M\) and \(\{Y_i\}=(J_i+\theta)/M\). Since \(T\) is a unit modulo \(M\), either odd coordinate determines the other.

On (3) every removed Taylor index is farther from \(i\) than \(\log_2 T\), so \(w\) agrees with the unfiltered remainder, including the single-term value \(T/2\). On \(I_-\) the removed head is integral, and \(J_i\) agrees as well. On \(I_+\) the new 5-ray term contributes \([2^{i-s}]_5/5\in\{1/5,4/5\}\), and \(J_i\) shifts by \(-M[2^{i-s}]_5/5\) modulo \(M\). An index lying between its Taylor cut and its effective cut is outside this identity and is left to (1).

The companion parameters satisfy \((a'+v')/(1+a'v')=1/3\), so
\[
\ln 2=2\operatorname{atanh}(1/3)=f+2\operatorname{atanh}(v')+2\sum_{j\ge m_0}\frac{(a')^{2j+1}}{2j+1}.
\]
The code's truncation length \(2\lfloor(t+7)/4\rfloor\) equals the note's \(m_0=2\lceil(t+4)/4\rceil\). The first omitted odd power is at least \(t+5\), and \(a'<1/3\), \(v'<1/(8U)\). Both the geometric series tail and \(2\operatorname{atanh}(v')\) are strictly smaller than \(2^{-t}\) in sum, so the scaled error obeys \(e<2^{i-t}\). Every prime divisor of \(M\) is a unit in the denominator \(3U+1\), and \(U^{2j+1}\) clears the valuation of the odd index \(2j+1\). The reduced denominator of \(f\) is therefore coprime to \(M\).

Relative to \(2^if-G_i-P_i\), the signed error of \(2^i Z\) is \(e-t_S-t_F\). The Taylor error is \(\tau_i=t_X-t_S-t_F\). The two heads differ by \(e-t_X\). They are two reconstructions of one orbit.

The centering error of (6) is \(M(t_X-V_D-e)\). The tail \(t_X-V_D\) is strictly less than \(2^{-D}/(i+D+1)\), and \(M\le 2^\ell\) with \(D=\ell+2\), so the error lies strictly between \(-1/4\) and \(1/(4(i+D+1))\). Adding \(1/2-\theta\) and taking the floor recovers \(E_i Y_i=TK_i+w\) with no hypothesis on the odd residue. Restoring \(L_i+\eta_i\) puts a genuine fourth-label hit in the half-open interval (7). On a free odd residue the passing set has size \(\lfloor M/4\rfloor\) or \(\lceil M/4\rceil\). The literal orbit selects one residue. The frequency of (7) is the missing count.

The verifier recomputes (6) on every even row from 10 through 32 and checks the unwrapped numerator and the odd lift exactly. All 12 rows pass.

## 4. Boundary crossings and the two count transfers

**Paper proof, re-derived.** On a run where \(h=2^{-i}L_i\) is constant, the starts read consecutive base-4 digits of one real. The effective exponents grow by a factor greater than \(3/2\), and the packet spans only a factor 3, so each of the two rays contributes \(O(1)\) jumps. At the right end, \(4\eta<1\), so the two unwrapped words differ by 0 or 1. A difference of 1 flips a suffix of threes to zeros and increments at most one preceding digit. On that suffix the hit-count difference is \(\#_V(b=0)-\#_V(b=3)\), and the true digit is 0, so \(H_V(C)=\#_V(b=0)\).

Phase 57 C1 proves that one dyadic progression of length \(N\le q\), at any dyadic stride and any endpoints, meets an arc in measure plus \(O(\sqrt q\log^2(2q)+N/q)\). Stride 1 and stride 2 are both dyadic. Each fourth label is three twelfths, hence measure \(1/4\). On every interval of starts,
\[
\#_V(b)=\frac{|V|}{4}+O(\sqrt q\log^2(2q)).
\]
The \(N/q\) term is absorbed in the \(O\). Summing \(O(1)\) pieces gives the first bound of (8). The same identity yields \(|V|\le 4H_V(C)+O(\sqrt q\log^2(2q))\), and the \(O(1)\) preceding digits per piece give the second bound. The selected-row theorem of C1 pays an extra logarithm because it removes \(O(\log q)\) rays; the lane keeps that \(O(\sqrt q\log^3(2q))\) cost for those thinner intersections and does not apply it to arbitrary subsets. A positive filtered count on a subset still lower-bounds the packet count of \(C^*\), which (8) moves to \(C\).

Inside the simultaneous window \(L_i\) is integral, so \(d(2^i Z+L_i)=d(2^i Z)\) and (8) applies to the unshifted filtered digit. Translating \(Z\) and \(R\) by the same real preserves \(\eta\) and the uniform arc estimate, so the count bound is uniform in that translate.

**The short-tail lemma.** At least one of the odd indices \(i+1,i+3\) is retained: both exceed 7, an odd integer above 7 is excluded only when it is a power of three, and two powers of three differ by 2 only for the pair \(1,3\). The worst single term is \(1/(8(i+3))\), and \(i\le 3q-1\) forces
\[
\frac1{32q}<\frac1{8(i+3)}\le\tau_i<\frac1q.
\]
The positive tail of \(H_i-G_i\) as an approximation of \(2^i R\) is \(\tau_i+t_F\), with the same two bounds. The digit of \(4^nx\) changes on subtraction of \(t_n\) precisely when \(\{4^{n+1}x\}<4t_n\); equality does not cross.

For large \(q\), visits to \([0,4/q)\) form runs separated by at least \(h=\lfloor(\log_4 q)/2\rfloor\) steps, because the exit lands in \([4/q,16/q)\) and \(4^h\cdot(4/q)<1\) keeps the next \(h\) images unwrapped and outside the interval. There are \(O(1+q/h)\) runs. Inside a run the orbit multiplies by 4 without wrapping, so at most \(\lceil\log_4 32\rceil\) terminal points lie in the uncertain band \([1/(8q),4/q)\). Every earlier point crosses, and every non-initial point of the run has true digit 0. The hit difference on an interval is therefore \(\sum_{n\in V}g(b_n)+O(q/h)\), for \(g=\mathbf 1_{b=0}-\mathbf 1_{b=3}\), even when \(t_n\) depends on the label.

The label phase \(\{3G_i\}\) has exact denominator \(q/3\) and multiplies by 4 throughout \(B_q\). The order of 4 modulo \(3^k\) is \(3^{k-1}\), by the binomial lift of \(1+3^jv\). The orbit is the coset of step \(9/q\), and the packet traverses it nine times. Each length-\(h\) word occupies one arc of length \(4^{-h}\) and therefore occurs at most \(q/4^h+9\) times. For uniform letters, the maximal partial sum \(M_h\) satisfies \(t^2\Pr(M_h\ge t)\le h\) by optional stopping of a mean-zero martingale, and integrating the resulting tail gives \(\mathbb E M_h\le 2\sqrt h\). Weighting every alphabet word by the occurrence bound produces \(O(q\sqrt h)\) over the packet once \(4^h\le\sqrt q\). Runs are at least \(h\) apart, so each cyclic \(h\)-window meets \(V\) in at most two intervals, each of absolute \(g\)-sum at most \(2M_h\). Every site of \(V\) lies in \(h\) windows, and
\[
\Bigl|\sum_{n\in V}g(b_n)\Bigr|=O\bigl(q/\sqrt h\bigr)=O\bigl(q/\sqrt{\log(2q)}\bigr).
\]
The run-boundary error \(O(q/h)\) is of lower order. Applied to \(x=Z+2^{-i}L_i\) on each piece of (8), and then combined with (8), this is (8a). The same lemma with \(x=R\) covers \(d(H_i-G_i)\). A positive upper proportion for (8b) therefore has the same limsup, along any specified packet sequence, as the genuine hit proportion in (7). The test does not make the odd residue independent of the label, and it does not exclude the old grid.

The \(q=2187\) stress test uses the literal label clock and two periodic base-4 orbits, with the tail switched inside the legal band according to the target label. It records 1,238 crossings in 199 runs and 1,737 crossings in 96 runs, and it checks the crossing predicate, the word grid, the transition allowance, the cyclic-window intersection bound, and the sliding-sum domination. Those checks pass.

## 5. One origin on both sides of the insertion

**Paper proof, re-derived.** On \(I_-\) the removed head is integral. On \(I_+\) the exponent \(s_{5,J+1}\) is even, the old partial sums are integral, and the next 7-insertion lies beyond \(21u/2\), so \(\{L_i\}\) alternates between \(1/5\) and \(4/5\). The truncated-head lag across \(s\) is \(2^{i_+-s}/5\). The omitted-tail lag cancels it, and the fully corrected lag is 0.

The binomial bound \(E_r\ge 2^r/(r+1)\), divided by at most \(r^4\) after removing the prime powers in \(210\), gives \(E_r^{>7}\ge 2^r/((r+1)r^4)\). With \(r=\lceil i_0/3\rceil>12u/5\) and \(i_U-i_L\le 7u/4\), the propagated translate stays within \(2^{i_U-i_L}/(2A_*)<1/(200q)\) of an integer throughout the span for large \(q\). On these two windows the core tail and \(\eta_i\) are exponentially small, because both windows are a positive fraction of \(u\) away from \(3q\) and from the next 5- or 7-insertion. The core point \(N/q\), with \(N\) prime to 3, stays at least \(1/(4q)\) from every quarter. Adding \(1/5\) or \(4/5\) keeps a distance of at least \(1/(20q)\), since a hit on a quarter would force \(3\) to divide \(N\). The translate error is smaller than both clearances, so the restored digit is \(d(-z_i)\) on the whole span and the raw filtered digit is \(d(-z_i-\alpha_i)\) on the two windows.

For \(r=\lfloor 12z_i\rfloor\) the pair \(([r]_4,\ 3-\lfloor r/3\rfloor)\) runs through all twelve off-diagonal pairs. Genuine matches are exactly zero on both windows, not merely \(o(|I|)\). The twelve cells of length \(1/12\) each have asymptotic proportion \(1/12\) by the interval estimate of §4. An independent count on the sixty open cells of length \(1/60\), weighted equally and doubled over the two fifths, reproduces (9): each row is \((10,8,4,8)/120\) in the order \(c\equiv b,b+1,b+2,b+3\pmod 4\). The diagonal total is \(40/120=1/3\). The same count gives 96 crossings out of 120, which is the length \(4/5\) on which a shift by \(\pm 1/5\) crosses a quarter boundary. The note's explicit double loop over \(0\le j<60\) and \(k\in\{1,4\}\) matches this table exactly.

Each column is a permutation of \((1/3,4/15,2/15,4/15)\). For a probability vector, \(H\ge\log(1/\lVert p\rVert_\infty)\), with equality only for the uniform distribution on \(1/\lVert p\rVert_\infty\) atoms. Here the largest atom is \(1/3\) and it is attained once, with the other three atoms positive, so the conditional entropy is strictly above \(\log 3\). The integer comparison \(30^{30}5^{30}>10^{10}\,8^{16}\,4^{4}\,16^{30}\) gives the stronger bound \(>\log(16/5)\). After restoring \(\alpha_i\), the table is uniformly off-diagonal and the conditional entropy tends to \(\log 3\). On \(I_-\) the raw and restored digits agree, so the uncorrected match fraction is 0 there and \(1/3+o(1)\) on \(I_+\). The surplus above \(\log 3\) is produced by the uncorrected head.

The core denominator \(q\) never lands on an endpoint \(j/60\) for \(q\ge 9\): a reduced core point has denominator \(q\), while \(j/60\) has denominator dividing 60. The calibrated rational head can disagree with \(d(-G_i)\) only in an \(O(1/q)\) neighborhood of a quarter, which contains \(O(1)\) clock points and therefore \(O(1)\) hits on the two windows together.

The construction uses one rational \(\Delta\) on both windows, on the Taylor side and the companion side, with \(S,F_5,F_7,F_{15}\) left literal. Fresh primes above \(i_0\) are units modulo \(A_*\), so the same class can be lifted onto the fresh-anchor grid. The number of such classes inside the clearance arc tends to infinity. An exact coprime comparison of the signed head difference forces a common shift onto two coprime denominator grids, whose only circle class is 0, and (6) fixes the lift. The control therefore tests projected and corrected statistics of a packet-dependent origin. It is not a literal absolute companion test, and it is not a zero-hit theorem for \(\ln 2\).

At \(q=243\) the verifier recovers the BA-260 entry class on \(E_{244}^{>7}\) for the 62 starts \(122,\ldots,183\), and the four-companion BA-263 class on \(E_{82}^{>7}\) for the 31 starts \(122,\ldots,152\). Both classes have zero corrected hits. A second lift on each grid, divisible by nine times the fresh primes, has zero genuine hits on the even span \(280,\ldots,336\), zero raw hits on \(280,\ldots,288\), and two raw hits on \(328,\ldots,336\). The output bit lengths are 327 and 94. The 94-bit grid is the simultaneous companion grid of Phase 57. This sample is the arithmetic type of the insertion at \(s_{5,6}=326\), outside the narrow ratio interval.

## 6. Conditional entropy and the discrepancy factor

**Paper proof, re-derived.** With \(E=\mathbf 1_{B=C}\) and natural logarithms,
\[
H(B\mid C)=H(E\mid C)+H(B\mid E,C)\le H_2(p)+(1-p)\log 3.
\]
Conditioning cannot raise \(H(E)\). Given a match, \(B\) is fixed. Given a mismatch, \(B\) has at most three values. The conventions \(0\log 0=0\) cover \(p=0\) and \(p=1\). Equality holds when \(C\) is uniform and each column has match probability \(p\) and the other three letters equal: the uniform off-diagonal table attains \(\log 3\) at \(p=0\). The derivative \(f'(p)=\log((1-p)/(3p))\) is positive on \((0,1/4)\) and zero at \(1/4\), where \(f(1/4)=\log 4\). For \(0<\epsilon<\log(4/3)\) there is a unique root \(p_0(\epsilon)\) in \((0,1/4)\). A strict surplus forces \(p>p_0(\epsilon)\). A surplus of size \(\log(4/3)\) or more exceeds the maximum \(\log 4\) and is impossible.

For a surrogate on the same sample, the chain rule gives
\[
H(B\mid C)\ge H(B\mid\widetilde C)-H(C\mid\widetilde C)\ge H(B\mid\widetilde C)-H_2(e')-e'\log 3.
\]
Under (2) every changed digit, including each digit in a long carry, is the cyclic successor of the uncorrected digit. Conditioning on the change then costs no extra \(\log 3\), and the loss is at most \(H_2(e')\). A small numerical phase error does not by itself bound \(e'\). Formula (8) is the count statement that remains when a continuity estimate for entropy is ineffective. Formula (9) is a positive uncorrected match rate with zero genuine matches, so the uncalibrated surplus does not survive restoration. Duplicating \(C\) is compatible with the twelve off-diagonal pairs and does not force \(H(B\mid C)\) above \(\log 3\).

A genuine fourth-label hit proportion \(\gamma\) on infinitely many packets sits in a prefix of length \((3q+1)/2\). The resulting upper density is at least \(2\gamma/3\). Phase 55's fourth-label inequality contributes a gap of \(3/16\) times that density, and
\[
\frac3{16}\cdot\frac{2\gamma}3=\frac\gamma8.
\]
Thus a strict surplus on sets of size at least \(\kappa q\) gives \(D^-(\ln 2;4)\le 1-\gamma/8\) with \(\gamma=\kappa p_0(\epsilon)\). The same closure with any smaller \(\gamma\), and then the limit \(\gamma\uparrow\kappa p_0(\epsilon)\), covers a surplus measured by \(C^*\), because (8) moves only \(O(\sqrt q\log^2(2q))\) hits on the enclosing packet. This implication uses normality of the Stoneham core, carried by the cited Phase 56 transfer and labeled there as the Bailey–Borwein external input. The hypothesis is not proved. The lane marks the implication Conditional and marks the missing count Open.

The joining argument is separate. A Lebesgue marginal for \(S=X-R\) and subadditivity give \(h(X)+h(R)\ge\log 4\). If one digit of \(X\) has frequency tending to zero along a prefix sequence, the symbolic greedy limit has entropy at most \(\log 3\) and maps onto the circle limit, so that circle entropy is at most \(\log 3\). One residual limit with \(h(R)<\log 4-\log 3\) therefore forces every prescribed digit of \(X\) to have positive liminf frequency along that subsequence. Each fixed odd ray \(dF_d\) has \(O_d(\log(N+K))\) ones up to place \(2N+K\), so its circle marginals are supported on a finite torsion grid and have entropy zero. A finite joining of entropy-zero marginals has entropy zero by subadditivity. Deleting \(F_5\), \(F_7\), or \(F_5+F_7+F_{15}\) preserves the entropy spectrum of the limit points. The Phase 50 threshold is unchanged, and it remains an open question whether the literal entropy lies below it. The packet-dependent off-diagonal translates are not a fixed real with a prefix entropy rate.

A positive rational count on an arbitrary subset of size at least \(\kappa q\) lower-bounds the packet count of (8b), and (8a) moves that count to the genuine hits. One literal hit on each of infinitely many disjoint packets would give infinitely many genuine starts. It would not by itself give a growing packet maximum. The \(o(q)\) error does not carry a single uncorrected hit. A fixed multiple \(\gamma q\) is what enters the discrepancy inequality. None of these asymptotic statements follows from the finite packets below.

## 7. Evidence labels

The count transfer, the entropy inequality, the paired-origin theorem, and the entropy-spectrum identity are Paper proof. The discrepancy statement is Conditional. The missing lower bound for (7), and with it any unbounded sequence of genuine starts for \(\ln 2\), is Open. The four literal packets are a Finite certificate: the counts \(2,12,24,56\) are measurements at \(q=9,27,81,243\), recomputed from the Taylor head and from the positive three-node head \(\log(9/8)+2\log(27/25)+4\log(10/9)=\log 2\), with open-interval floors. `OB-12` is untouched and stays Open. \(D^-(\ln 2;4)<1\) stays Open. No benchmark status changes.

Cross-provider AI review is not independent human peer review.
