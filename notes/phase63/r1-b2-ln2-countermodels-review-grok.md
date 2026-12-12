# Phase 63 Wave I B2 · Review of the ln 2 countermodels

**Verdict: Accept.**

Cross-provider AI review is internal review, not independent human peer review.

Reviewer: Grok 4.7, xhigh, xAI, acting as `R1-B2-Ln2Countermodels-Grok`. Date: 12 December 2026. Scope: `notes/phase63/w1-b2-ln2-countermodels-astra.md` and `scripts/phase63_w1_b2_ln2_countermodels_astra.py` only. Neither audited file was modified.

The paper proofs of origin rigidity, of the weaker projected-head countermodels, of the sharp overlap threshold \(3/4\), and of the stabilization criterion were rederived from the stated raw inputs. The finite receipt was replayed and, where it certifies a count or an identity, recomputed by a second route. No Critical, Major, or Minor defect remains. Three Nits are recorded below; none changes a stated constant, a quantifier, or an evidence label.

## Hashes

Both audited files are LF-only: each contains `0` CR bytes.

| File | Bytes | SHA-256 |
|---|---:|---|
| `scripts/phase63_w1_b2_ln2_countermodels_astra.py` | 13833 | `0c7d0cd90d72cd85afc016fb495fbac4dc931d6e759bfa1e9ed5c06ba4d79e18` |
| `notes/phase63/w1-b2-ln2-countermodels-astra.md` | 34425 | `3cac0f449aee31b8d2b67825b3f7d5fffe29ae9e2b550a2e3e875e7996f243f0` |

The script hash and length are the values printed in the note. The note's own hash is not claimed there; it is recorded here from the bytes read for this review.

## Replay and AST audit

Windows CPython 3.13.13 (Anaconda, MSC v.1942, 64-bit) ran both of the following, from the repository root:

```sh
python -I -B scripts/phase63_w1_b2_ln2_countermodels_astra.py
python -I -B -O scripts/phase63_w1_b2_ln2_countermodels_astra.py
```

Each exited `0`, with empty stderr and byte-identical stdout.

| Stream | Bytes | SHA-256 |
|---|---:|---|
| Stdout, each mode | 892 | `999f52a19a80b05f566c41091d2c11ded8f3471f17b4760382f153d8a4582d24` |
| Stderr, each mode | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

These are the hashes in the note. This review did not open a new Hail session. The stdout just reproduced is the byte string the note attributes to both Windows CPython 3.13.13 and Hail Linux CPython 3.14.4.

An independent walk of the source AST found no `ast.Assert`, no `ast.Div`, no `ast.Pow`, no `float` or `complex` constant, and no reference to `float`, `complex`, `eval`, `exec`, `compile`, or `__import__`. The script's own audit reports 12 negative fixtures and 5 live guards, and that line is present in the matching stdout. The live guards include a rejected reduced-denominator comparison, `compare_head(22, 1, 5, 11, 11)`.

The stdout reproduces every integer in the finite table: packet lengths \(224, 599, 1779, 5334\) and odd ends \(149, 399, 1187, 3557\); full-head rejections \(0, 21, 243, 729\); literal triples \((82, 84, 73)\), \((245, 242, 231)\), \((747, 701, 732)\), \((2230, 2106, 2197)\); projected triples \((82, 84, 73)\), \((128, 280, 272)\), \((79, 932, 946)\), \((38, 2876, 2914)\). It also reports \(516\) nonzero prime partial sums, \(1682\) and \(1238\) changed coefficients, \(10668\) and \(3557\) scaled heads, the fourteen squares \(20^2,\ldots,33^2\) on \(B_{729}\), \(4096\) words, and \(369\) continuations of \(2/5\).

## 1. Literal rigidity

The geometric setup checks. For \(q=3^a\), the blocks \(B_q=[(q+1)/2,(3q+1)/2)\) and \(B_{3q}=[(3q+1)/2,(9q+1)/2)\) meet at an untested seam and exhaust \(I_q\). Internal edges number \((q-1)+(3q-1)=4q-2\). The outgoing edge of row \(N-1\) is outside the prefix of length \(N\).

Both series sum to \(\ln 2\): the Taylor series is \(-\ln(1-1/2)\), and twice atanh\((1/3)\) equals \(\ln 2\). The displayed tail bounds are strict. The Taylor remainder is smaller than the geometric majorant \(2^{-t}/(t+1)\) because later denominators are larger, and it is larger than its first omitted term. The odd atanh remainder is likewise strictly below \(V_r\). A cofinal sequence of closed enclosures \([T_t,T_t+U_t]\), or the opposite pair of one-sided constraints \(x\ge T_t\) and \(x\le F_r+V_r\) on independent unbounded lengths, squeezes to \(x=\ln 2\). Either constraint alone leaves a side.

A Taylor coefficient that is an integer multiple \(m_j/j\) with \(m_j\ge 2\) makes the remainder before slot \(j\) strictly larger than \(U_{j-1}\). An atanh coefficient that is an integer multiple \(m\cdot 2/j\) with \(m\ge 2\) already exceeds \(9/8\) times the first literal omitted term. Imposing this only eventually fixes only the tail. Those statements hold.

The precision identity \(t+1\le 3l\) is the definition of \(l=\lfloor(t+3)/3\rfloor\). For every packet \(q\in\{27,81,243,729\}\) the resulting \(t\) and odd end \(r\) match the receipt, and the integer comparison \(V_r<2^{-t-1}/(t+1)\) holds. Thus \(0<F_r-T_t<U_t\). The gap \(t\ge e+\ell(L_e)+4\) gives \(2^{t-i}\ge 16\cdot 2^{\ell(L_e)}>16 E_i\), so
\[
0<E_i 2^i(F_r-T_t)<1/(16(t+1)).
\]
An alternative integer head in that residual interval equals \(Y_i\). If the tested head is the literal head of \(x=X+\Delta\), then \(H=Y_i+2^i\Delta\), and one passing row forces the displayed bound on \(|\Delta|\). Unbounded packets force \(\Delta=0\). The same squeeze applies when the bridge is the candidate's own Taylor series. Labeling an unrelated head as a witness does not. This is rigidity of one fixed origin under the full literal test. It leaves the existence of sparse literal exceptions open, which is how the note uses it.

The two-sign test was expanded directly. With \(H_i=2^i(T'_i-s_q)\) and \(0<\alpha_i<1/(i+1)\), the residual divided by \(E_i\) is \(2^i(F_r-x)+\alpha_i-2^i(T_t-T_i)\), and the forward expression is \(3\cdot 2^i(x-F_r)+\alpha_i-\alpha_{i+2}\). The core prefix cancels. Any passing row gives
\[
-2^{-i}/(3(i+1))<x-F_r<2^{-i}/(i+1).
\]
One sign permits every fixed \(x<X\) eventually; the other permits every fixed \(x>X\). On one fixed total, cofinal use of both signs forces \(x=X\). At the last internal edge of \(B_{3q}\), the index is \(i=9q-3=2N-4\). The comparison \(2^{-i}/(i+1)+V_r<4^{-N}\) holds for \(q\ge 27\): the Taylor piece is \(16/(9q-2)\le 16/241\) of \(4^{-N}\), and even the weaker precision branch \(t\ge 12q+96\) makes \(V_r\) smaller than the remaining room. The case \(q=27\), whose packet precision is the next size \(t=599\), was checked as an integer inequality, as was that weaker branch. The half-grid theorem of §4 then moves at most two tested differences. Replacing the forward \(F_r\) by a modified \(F'_r\) drops the comparison with the literal origin. The argument uses no lattice hypothesis and no denominator inequality (K).

## 2. Projected heads and the square countermodel

The six-prime lemma was recomputed by an independent loop: trial division, then all \(2\sum_p(p-1)=516\) partial sums, with no zero residue. The static comparison \(31\cdot 73\cdot 113=255719>253253=77\cdot 11\cdot 13\cdot 23\) holds. For \(m\ge 113\), the maximal power \(p^k\le m\) satisfies \(p^k>m/p\), so the product of the powers of \(11,13,23\) exceeds \(m^3/(11\cdot 13\cdot 23)\). Multiplying by the three larger primes yields \(G_m>77m^3\). At \(m=201\), \(G_{201}=120271550113\).

The update gap was checked for every odd non-power-of-three slot from \(201\) up through \(5000\) (\(1598\) steps). Each satisfies \(h<m'-m\le h+4\) and \(m'\le 11m/10\), and the power of every prime in \(\mathcal P\) stays constant across the gap. While that power is fixed, \(\lfloor i/w\rfloor<p\), so the partial-sum table applies. When the power increases, multiplication by the new power kills the update modulo \(p\). At most two residues per prime are forbidden, and a run of \(32\) consecutive integers meets a single residue class in at most \(\lceil 32/p\rceil\) points. The union bound is \(24\), so at least eight candidates survive. The concrete sieve in the replay demands at least eight and passes.

The scaled tracking error is at most \(16\, b^{i-m}/G_m\). The worst base and the maximal gap give the factor \(27m/200\), and \(G_m>77m^3\) turns that into a quantity strictly below \(1/(28(i+1)^2)\), including at the loose comparison \((i+1)\le 11m/10\). Differencing consecutive scaled errors gives a coefficient change strictly below \((b+1)/(28i^2)\). For \(i\ge 201\) this is smaller than the literal coefficient \(1/i\) or \(2/i\), so both modified series stay positive. Before the first update, the hypothesis \(|\Delta|<3^{-(m_0-1)}/(28m_0^2)\) dominates the atanh slack; the Taylor slack is larger because \(2^{-i}\gg 3^{-(m_0-1)}\). The paired-precision comparison \(2^t V_r<1/(4(t+1))\) holds at all four packet precisions, so both new sums keep \(0<F'_r-T'_t<U_t\) and the same residual budget. The numerator step is divisible by \(D/G_i\). Outside \(\mathcal P\) the valuations truncated at the lcm agree, and on \(\mathcal P\) both numerators stay units, so the reduced scaled denominators agree. The lost factor is at most \(i^6\).

The four distinctions in "Which projections survive" match this arithmetic. The modular test against literal \(F_r\) preserves the original residual class. Literal tails at every tested row force the denominator of \(\Delta\) onto \(\{2\}\cup\mathcal P\) or \(\{3\}\cup\mathcal P\), and both together leave \(\mathcal P\). The stronger modulus \(b^i D/G_i\) makes a nonzero successive change at least \(1/G_{i+1}\ge(i+1)^{-6}\), which the tail envelopes cannot sustain, so there is no arbitrary nearby-origin construction for that stronger test. Two totals differing by a rational \(\Delta\) can share one sparse sequence only when \(3\cdot 4^n\Delta\) is integral along that concentration: §3 puts both phases on thirds, and a nonzero rational distance to the lattice is bounded below. A shift by a fixed third rotates the three modes and preserves sparseness. Denominators supported on \(\mathcal P\) therefore allow only integer shifts. The note does not assert that any particular rational translate of \(\ln 2\) is sparse.

The explicit square series was rebuilt from \(\lfloor 4^{200}\ln 2\rfloor\), computed at \(520\) bits with an independent floor enclosure. Subtracting one changes only the base-4 digit in place \(199\). The distance is positive and strictly less than \(2\cdot 4^{-200}\), and \(2\cdot 28\cdot 201^2\cdot 3^{200}<4^{200}\), so the series lies inside the \(\Delta\)-neighborhood required at \(m_0=201\). Squares from \(15^2\) onward are isolated. Equation (1) on that explicit word reproduces the whole projected column:

| First \(q\) | Edges | Projected exceptions to \(0,1,-1\) |
|---:|---:|---|
| 27 | 106 | \(82, 84, 73\) |
| 81 | 322 | \(128, 280, 272\) |
| 243 | 970 | \(79, 932, 946\) |
| 729 | 2914 | \(38, 2876, 2914\) |

On \(B_{729}=[365,1094)\) the fourteen nonzero internal differences are exactly the edges \(20^2,\ldots,33^2\), and every tested difference on the pair lies in \(\{0,1\}\). Thus \(C_{729}=38\), and in general \(C_q=O(\sqrt q)\). Seam omission is visible: moving the digit at \(1089\) onto the seam \(1093\) drops the mode-\(0\) count of the pair by one, while moving it to the last internal index \(1092\) does not. An adjacent extra \(1\) raises the mode-\(0\) count by one. Replacing the isolated \(1\) at \(1089\) by \(2\) does the same and leaves every tested difference outside \(\{-1\}\); replacing it by \(3\) raises the mode-\(0\) count and produces one difference equal to \(-1\). The published squares avoid those boundaries.

Literal counts for \(q=27\) and \(q=81\) were recomputed from a separate Taylor floor enclosure and half-up rounding, not from the verifier's saved heads: \((82,84,73)\) and \((245,242,231)\). The value for \(q=81\) matches the Phase 62 table. The note's triples for \(243\) and \(729\) are the same triples as that table, and the verifier recomputes them. The Phase 62 anchors cited for the absolute head, the fixed-origin construction, the direct discrepancy transfer, and the unadjusted atanh prefix are present, as are `GF-538` at `docs/registry/GF.toml` line 8237 and `BA-288` at `docs/atlas/barriers.toml` line 4631.

The rational-translate paragraph preserves (K) for a fixed denominator \(b\): a too-close approximation of the translate at denominator \(Q\) is an approximation of the original total at denominator \(bQ\), and \(Q^{\epsilon/2}\) absorbs the fixed power of \(b\). The metric existence of the Phase 62 control is not treated as a proof of (K) for the square series. The note says this.

## 3. The threshold \(3/4\) and what a sparse subsequence forces

Equation (1) is an identity. Half-up rounding adds the indicator \(a_n\ge 2\), and clearing \(P_{n+1}-4P_n\) leaves \(a_n+\mathbf 1_{a_{n+1}\ge 2}-4\mathbf 1_{a_n\ge 2}\). It was checked on \(x=1/2\), where the terminating expansion gives \(z=(-2,0,0,0,0)\) by both the digit formula and the half-up values, and the verifier checks all \(4096\) words of length \(6\), including terminating endpoints. A run of \(L\) equal differences \(d\) contracts to the fixed point \(d/3\) with factor \(4^{-L}\). The constant \(5/6\) is sharp: the centered interval \([-1/2,1/2)\) reaches distance \(5/6\) from \(\pm 1/3\).

If the minimizers on \(q\) and \(3q\) differ, every one of the \(3q-1\) internal edges of \(B_{3q}\) is exceptional for at least one of them, so \(C_q+C_{3q}\ge 3q-1\) and the normalized maximum is at least \((3q-1)/(4q)\). The integer refinement is exact. With \(m=3q-1\), \(j=\lfloor m/4\rfloor\) and \(R=\lceil 3m/4\rceil\), one has \(j+R=m\) and \(3j\le R\) for every \(a=1,\ldots,8\), hence for the packet range. The pure-zero, split, pure-one word attains counts \(j\) and \(R\), so the minimum possible maximum is \(R/(3q)\). Repeating the pattern on one expansion attains limsup \(3/4\). Same-mode counts do not cancel: the excess of \(C_q\) over \(\min A_d(q)+\min A_d(3q)\) is between \(0\) and \(q-1\), and pure \(0\) followed by pure \(1\) attains \(q-1\). The signed word \(1^q\) followed by \(2^{q-2}3\,0^{2q+1}\) has internal sum \(0\) and \(C_q=2q-2\); the seam \(1\to 2\) is omitted and is not part of that sum.

The constants in (4) are witnessed. One common mode gives \(L_*\le 4\lambda\). If \(L_*<3/4\), then (3) freezes the minimizer and \(C_{q/3}\ge A_d(q)\), so \(L_*\ge 3\lambda\). Alternating pure and split packets give \(\lambda=1\) and \(L_*=3/4\). Density \(\rho\in(0,1/4)\) of the digit \(1\) in every packet gives \(L_*=4\rho\) and \(\lambda=\rho\). The same density in alternate packets gives \(L_*=3\rho\).

Along a sparse subsequence the two packets of each pair share the minimizing mode, and an overlapping pair cannot change mode. Equation (1) forces the ordinary digits: two consecutive \(+1\) differences force the digit \(1\), two consecutive \(-1\) differences force the digit \(2\), and mode \(0\) leaves \(\{0,3\}\) with \(o(q)\) switches. The richer of \(0\) and \(3\), or the single digit in the other modes, occupies at least \(2q-o(q)\) places of the prefix. Its frequency is at least \(2q/N-o(1)\to 4/9\), so the prefix is not simply normal in base \(4\). All three modes concentrate at one circular point, so a short arc contains \(4q-o(q)\) of the \(N\) phases and \(D_N\ge 8/9-o(1)\). The blocks of zeros on \(I_{q_j}\) for \(q_j=3^{j^2}\), with ones elsewhere, have \(C_{q_j}=0\) and the same winner, and \(\theta_N\to 8/9\), so \(8/9\) is sharp. Alternating runs \(0^k 3^k\) split the mode-\(0\) mass and show that \(4/9\) is the right single-digit bound.

The three criteria for \(D_N\to 1\) along that subsequence are equivalent, with the quantifiers in the stated order. Fix the depth \(J\) first. For each fixed \(j\le J\), \(C_{q/3^j}=o(q)\) is \(o(1)\) after division by the packet length, so (3) aligns the modes. The untreated initial segment has length \(O(q/3^J)\). Let \(J\) tend to infinity after the limit in \(q\). The converse direction, from discrepancy to the early prefix and then to every fixed depth, uses the same contraction. If every late packet is sparse, (3) freezes the mode forever, seams cost \(O(\log M)\), and \(D_M\to 1\). Since \(D^-\le D^+\le 1\), the condition \(D^-=1\) is the full limit. Combined with (4), \(D^-=1\) if and only if \(\lambda=0\).

The quantitative bound (5) holds. The orbit of \(2/5\) alternates fractional parts \(2/5,3/5\) and differences \(+2,-2\). Every edge is exceptional for every mode, so \(\lambda=1\), while the extreme discrepancy is \(4/5\). Thus \(1-\min(1/5,\lambda/3)=4/5\) is attained. For the inequality itself: if \(D^-\le 4/5\), then \(D^-\le 1-\min(1/5,\lambda/3)\) because the minimum is at most \(1/5\). If \(D^->4/5\), an arc with \(\ell+v<1/5\) exists. Any two consecutive good lifts determine the same \(d\in\{0,1,-1\}\), the first point lies within \(\ell/3<1/15\) of \(d/3\), and distinct thirds are \(1/3\) apart, so neighboring prefixes share a mode. For \(\ell<1/8\) there are at most \(2Mv\) exceptions. For \(\ell\ge 1/8\) the same constraint forces \(v<2\ell\), and a good triple gives at most \(3Mv+1\le 2M(\ell+v)+1\) exceptions. At \(M=(3q+1)/2\) this is \(A_d(q)\le 2M(1-D_M)+1\), hence \(\lambda\le 3(1-D^-)\). In particular \(D^->4/5\) forces \(\lambda<3/5\), so the binding term is \(\lambda/3\) rather than \(1/5\).

\(D^+=1\) if and only if some sparse subsequence satisfies the fixed-depth condition. A prefix with discrepancy near \(1\) contains a pair endpoint \(N\ge M/3\), the same arc misses \(o(N)\) points there, and the equivalence applies. The disjoint alternating pairs \(I_{9^j}\) are a sparse subsequence with \(C_{q_j}=0\) whose discrepancy does not tend to \(1\). Their block-end zero counts and extreme discrepancies were recomputed from the digit word:

| \(j\) | \(n\) | Zero proportion | Decimal value of exact \(D_n\) |
|---:|---:|---:|---:|
| 2 | 365 | \(329/365\) | \(0.8918486015981735\) |
| 3 | 3281 | \(329/3281\) | \(0.8969618915409429\) |

Both lie in \((89/100,91/100)\), which is the verifier's finite band, and both move toward \(9/10\). The verifier's range formula
\[
D_n=\max_i(i/n-x_i)-\min_i(i/n-x_i)+1/n
\]
was compared with an \(O(n^2)\) interval audit on the orbit of \(2/5\) and on these words through \(n=365\). The two values agree, including the exact value \(4/5\) for the orbit. Between the alternating blocks the zero proportion passes through \(1/2\), so the same formula gives liminf \(2/3\) and limsup \(9/10\). Infinitely many perfect tests do not force \(D^+=1\).

For words of long \(0\)s and \(1\)s, phases sit near \(0\) or \(1/3\). An arc meeting both neighborhoods has length at least \(1/3\) up to the approximation, and an arc meeting one collects at most that symbol's mass. Hence \(D_M=\max(\theta_M,1-\theta_M,2/3)+o(1)\).

## 4. Moving totals, native columns, and ordinary digits

Half-up boundaries \((k+1/2)4^{-n}\) at levels \(n<h\) are distinct: equating two levels makes an odd integer equal to an even integer after clearing the common power of \(4\). They all lie on the lattice \(2^{-(2h-1)}\), so the separation is at least \(1/(2\cdot 4^{h-1})=2\cdot 4^{-h}\). For \(h=6\) the minimum gap among those boundaries in \([0,1)\) is exactly \(1/2048\), and every real interval of length \(4^{-h}\) contains at most one of them. A closed enclosure of diameter \(4^{-h}\) about \(X\) therefore crosses at most one boundary. At most one \(P_n\) changes, and at most two visible edges move. That is the lower bound in (6), including at equality of the diameter. The upper bound keeps the first \(h\) digits of \(X\) and continues with the constant digit \(0\), \(1\), or \(2\) of the minimizing mode. Visible edges are unchanged by (1); only the single crossing edge can add an exception. The \(369=3\cdot 123\) continuations of the length-\(122\) orbit of \(2/5\), for \(q=27\), are exactly this comparison on the tested edges with the seam \(40\) removed, and the replay accepts them. The orbit's differences are \(\pm 2\), so every visible edge is an exception and the linear dependence on the visible length is genuine. No constant continuation in this construction is claimed to pass infinitely many shrinking literal tests.

The native comparison in the note is \(\lfloor 4\{4^n(3S)\}\rfloor\) against \(\lfloor 4\{4^n(x-S)\}\rfloor\). The ordinary digit is \(\lfloor 4\{4^n x\}\rfloor\). The discrepancy, overlap, and countermodel arguments use \(z_n\) and (1), which are statements about ordinary digits and half-up differences. The note draws no ordinary digit from a native hit, and the verifier never substitutes one for the other. The distinction survives the prefix replacement because that replacement changes a finite initial word and leaves the later ordinary digits where they are.

## 5. Evidence labels

The global rule in the note is the right one: unlabeled arguments are Paper proof, and every departure is marked. The rigidity, projection, overlap, discrepancy, and precision arguments are Paper proof. The \(516\) residues, the packet table, the word audit, the alternating endpoints, and the \(2/5\) horizons are Finite certificate. They are not used to infer (K), a positive lower margin for literal \(\ln 2\), or \(D^-(\ln 2;4)<1\). `GF-538`, `BA-288`, and Krisman's denominator theorem are marked External input, and the note states that none of them is an hypothesis of the rigidity, projection, or discrepancy proofs. The B1 handoff is Conditional. The literal sparse sequence, the positive triple of margins, and the separation between native recurrence and ordinary digit laws are Open. No benchmark or registry change is proposed, and no Kernel-verified or Lean-supported result is claimed.

The Phase 62 direct transfer \(1-D_N\ge\min(1/5,(C_q-1)/(2N))\) is cited for the converse that \(D_M\to 1\) forces \(C_q=o(q)\). Read in that direction, the inequality does force the count. The local argument in §3 already contains the same implication for a subsequence of endpoints. The new bound (5), in the single-packet scale \(A_d(q)\), is proved in the note rather than quoted.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

1. In the proof of (5), \(3Mv+1\le 2M(\ell+v)+1\) is introduced with the clause "since \(v<2\ell\)". The hypotheses already in that paragraph give it: \(\ell\ge 1/8\) and \(\ell+v<1/5\) imply \(v<1/5-\ell\le 3/40<1/4\le 2\ell\). The inequality is true.
2. Both literal signs are said to hold because the scaled Taylor tail decreases strictly. The forward sign uses \(\alpha_i>\alpha_{i+2}\). The residual sign reduces to \(F_r>T_t\), which is the comparison of \(V_r\) with the first omitted Taylor term already proved in §1. Both signs hold.
3. The source audit rejects the syntax `**`, including `x ** -1`, and does not reject the call `pow(x, -1)`, which returns a float. Every `pow` in the shipped source is a nonnegative integer power or a modular inverse. The twelve fixtures still reject the constructions they name.

## Conclusion

The full literal Taylor bridge and the unadjusted atanh enclosure are rigid at a fixed origin. The weaker projection keeps every reduced scaled head denominator on a density-zero set of coefficient changes and still allows an explicit fixed \(x\) with \(C_q=O(\sqrt q)\). The overlap threshold \(3/4\) is sharp, a sparse subsequence forces simple base-4 nonnormality and \(D_N\ge 8/9-o(1)\) without forcing \(D^+=1\), and native column matches stay separate from ordinary base-4 digits. The finite certificate agrees with the note and with the independent recomputations above.

Cross-provider AI review is internal review, not independent human peer review.
