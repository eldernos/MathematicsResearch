# R2-Ex-TernaryAC · Phase 58 Wave II review (Grok)

**Reviewer:** R2-Ex-TernaryAC-Grok (Grok 4.7, xhigh), cross-provider adversarial review of `W2-Ex-TernaryAC`.
**Audited files:** [w2-ex-ternary-ac-sol.md](C:/Users/chaos/MathematicsResearch/notes/phase58/w2-ex-ternary-ac-sol.md), [phase58_w2_ex_ternary_ac_sol.py](C:/Users/chaos/MathematicsResearch/scripts/phase58_w2_ex_ternary_ac_sol.py). This review edits neither file.
**Scope:** eventual single-trit omission coefficients, the odd-norm \(1,3\) cycle, disjoint \(\sqrt5\) bands and the exact Pell budget, the convergent witnesses, `BA-258` and `BA-262`, the `OB-02` visit statement, and the exact replay. No benchmark status is changed. No commit.

This is a cross-provider AI review. It is not independent human peer review.

## Verdict

**Accept.**

No Critical, Major, or Minor finding. The mod-\(4\) law includes every early–late cross term. The uniform coefficient is \(1\) for omission of \(1\), and the even-norm branch raises it to \(2\). The odd-norm value \(1\) is realized by arbitrarily long genuine \(1,3\) runs. The wide and narrow \(\sqrt5\) tests are disjoint at one cut, including the sharpened endpoints. The convergent hits, the two controls, and the evidence labels check. [OB-02](C:/Users/chaos/MathematicsResearch/docs/benchmarks/occurrence-benchmarks.toml) stays **Open**.

| # | Severity | Where | Finding |
| --- | --- | --- | --- |
| 1 | Nit | §2, omission of \(1\), \(\varphi\) | Even \(C_M\) does force coefficient \(2\), and the genuine golden ratio never meets that hypothesis: \(D_M\) is odd at every \(M\). |
| 2 | Nit | §4, doubling link | The prose states the full-alphabet criterion for middle trits of both \(\sqrt2\) and \(\sqrt8\). The link opens at `ternary_outer_recurrence_iff`. |

## 1. Eventual omission and the mod-\(4\) law

Let omission of \(1\) begin after position \(M\), and take \(m>2M\). A pair of late trits contributes \(0\) or \(4\) on the diagonal and \(0\) or \(8\) off it. An early–late pair has distinct indices, so both orders appear, and the contribution is \(2a_ia_j\) with \(a_j\in\{0,2\}\). That product is a multiple of \(4\) when the early trit is \(1\): the ordered contribution is \(4\). Both indices cannot be \(\le M\), because their sum would be at most \(2M\). Thus \(4\mid R_m\) at every such column. The same count applies to every column \(k>m\) retained in \(hS_m\), so \(4\mid hS_m\) for \(m\ge 2M\), and \(hT_m\equiv D_m\pmod4\). Since \(h\) is odd, \(T_m\equiv T_{m-1}\pmod2\) for every \(m>2M\).

For even \(B_0\) the linear term \(B_0a_m\) is divisible by \(4\), so \(T_m\equiv3T_{m-1}\pmod4\). Even classes stay even, and a positive even carry is at least \(2\). Classes \(1\) and \(3\) alternate, so consecutive carries cannot both lie in class \(1\), and class \(3\) occupies \(\lfloor L/2\rfloor\) or \(\lceil L/2\rceil\) places in every run of length \(L\). For \(\varphi\), where \(B_0=1\), trit \(0\) preserves the class and trit \(2\) adds \(2\pmod4\): an odd carry repeats its class, and an even carry swaps \(0\) with \(2\). An empty column with \(a_m=0\) and preceding class \(3\) gives \(T_m=3T_{m-1}\ge9\).

The shift \(v=\{3^My\}\) has \(B_M=B_03^M+2p_M\) and \(C_M=D_M\). The three alphabet substitutions produce the stated integral triples \((4,2B_M,C_M)\), \((1,B_M,C_M)\), and \((4,4(B_M+1),4C_M-2B_M-1)\). The tail formula

\[
U_n=\sum_{k\ge1}(wp_{n+k}+Lb_{n+k})3^{-k}
\]

is positive for an irrational tail. The column bound \(p_{j+k}\le A_E(j)+k\) gives \(U_j\le w(A_E(j)/2+3/4)+L/2\). On a fixed phase, \(3^2\equiv1\pmod{2w}\) for the weights \(w=1\) and \(w=4\) used here, so the least positive residues alternate. The endpoint identity is exact. Run losses are at most \(2+4A_E(N)\), and the right-endpoint and linear costs are at most \(3A_E(N)/2+9/4+(L/w)(3/2+A_E(N))\). Their sum is strictly inside \((6+2L/w)(A_E(N)+1)\), which is (2), including singletons and empty intervals.

The phase values are \(4,1,2,1,2,3,2,3\) modulo \(8\), and \(4,2\) modulo \(2\). Each is the mean column count of its legal nonnegative two-cycle. Even \(B_M\) freezes \(g_j\pmod4\). Even \(C_M\) freezes the parity for every \(B_M\), including odd \(B_M\), so the surviving phases are \(0,2,4,6\), all of coefficient at least \(2\). Phase \(0\) has coefficient \(4\). Odd \(C_M\) has uniform coefficient \(1\), with an extra \(2\) on phases \(5\) and \(7\). Direct expansion gives the mod-\(8\) toggle by \(4\) at a diagonal, and also at a \(2\) when \(B_M\equiv2\pmod4\); the two toggles cancel on the same cut. Nothing in that transport forces a positive density of the premium phase.

The even-norm translation matches the full prefix: \(D_M\) is even exactly for an odd \(\lfloor3^M\sqrt5\rfloor\), an even \(\lfloor3^M\sqrt2\rfloor\), and an even \(\lfloor3^M\sqrt8\rfloor\). Under omission of \(2\), the uniform coefficient is the odd-phase value \(2\). Under omission of \(0\), \(J=4C_M-2B_M-1\) is odd, the phase stays odd, and the uniform coefficient on trit \(2\) is \(1\). Every position after \(M\) is nonzero, so the nonzero support is cofinite, and a late column \(m>2M\) has at least \(\max(0,m-1-2M)\) ordered late pairs. An eventually constant tail in any of the three alphabets is rational, so both surviving trits occur infinitely often.

The passage from (2) to \(\liminf C_e(N)/\sqrt N\ge\sqrt K\) and \(\limsup C_e(N)/\sqrt N\ge2\sqrt{K/\pi}\) is the Track C comparison of \(P\le A^2\) with the quarter-circle layer bound. The stronger liminf uses the cited factor \(\beta_2>585561/500000\). This review checked that the citation matches Track C; it did not re-expand the \(435\)-leaf certificate. For omission of \(1\), the count is \(C_2\), with \(K=1\) in general and \(K=2\) when \(C_M\) is even.

The pointwise bound \(T_m\ge2\) on an even carry is weaker than this \(K=2\). The coefficient \(2\) comes from the mod-\(8\) alternation: phase \(2\) alternates residues \(2\) and \(6\), whose mean is \(4\), and \(2\cdot4/4=2\).

## 2. Sharpness of the odd-norm coefficient

The low cycle \(1,3,1,3,\ldots\) has ordered columns \(0,2,0,2,\ldots\) and mean \(1\). For every integer \(k\ge2\), the prefix with trit \(2\) on \(\{2,4,\ldots,2k\}\cup\{6k\}\) and zeros through \(8k\) has square tail

\[
S_{6k}=8\sum_{j=1}^k3^{-2j}+4/3^{6k}=1-3^{-2k}+4/3^{6k}<1.
\]

The congruence for \(B\) is solvable because the prefix ends in trit \(2\). The positive root of \(X^2+BX-C\) lies strictly between the prefix and the same prefix plus \(3^{-8k}\), so the next \(2k\) trits are zero and every intermediate floor is exact. The root lies in \((0,1)\) and is irrational by the rational-root theorem. The only pairs in \((6k,8k]\) join \(6k\) to \(2,4,\ldots,2k\). Identity (1) gives carry \(1\) at the cut, and those pairs then produce \(1,3,1,3,\ldots,1\). The mean ordered count on that interval is \(1\).

This is local sharpness for varying monic quadratics. The linear coefficient grows with \(3^{6k}\), so the additive error in (2) stays larger than the deficit against any fixed coefficient above \(1\). The note leaves a fixed-root improvement **Open**. That division is accurate. The same floor and cycle were recomputed here for \(k=2,3,4,5,7,9\), beyond the verifier’s four lengths \(2,8,32,100\).

The conditional high band is compatible with carry \(1\). At the genuine cut \(m=6\), \(T_6=1\), \(\rho_6=424/729\), the next word is `002`, and \(0<D_6<4h+2p+1\). Each later cut with \(a_{m+3}=2\) charges a distinct index, so a bounded bonus on those cuts is absorbed by the existing \(O(A_E(N))\) error. Cofinal visits to either forcing band remain open.

## 3. Bands, budgets, and witnesses

The raw intervals \([4/81,1/2]\) and \([0,1/20000]\) are disjoint. Squaring \(77^2\cdot3^{18}<20\cdot356482^2\) gives \(\Delta_5<4/81\), and \(20\cdot356482^2\cdot20000^2<19999^2\cdot3^{26}\) gives \(\Delta_5>1/20000\). The same comparison puts \(1/20000\) inside the sharp predicate and \(4/81\) outside it. With \(\sqrt{20}<4473/1000\),

\[
e_h(8/9)>(9/2-4473/1000)\cdot8/9=3/125>1/50.
\]

With \(\sqrt{20}>4472/1000\) and \(h\ge3^{12}\), the six-trit right endpoint is strictly less than \(1/1000\). Thus the sharpened cylinder bands are separated by \((1/1000,1/50)\). The conditional interval \((1/2,521/750)\) lies above both narrow tests. The same squaring gives \(\Delta_2>1/350\).

The signed Pell identity \(e_s<b/(Q_sh)\) is equivalent to \(h^2<2hp_sb+\sigma b^2\), by squaring the rational endpoint and using \(p_s^2-dQ_s^2=-\sigma\). Cancelling \(3^g\) leaves one integer comparison, before and after saturation. The conventional window \(3^{k_0m}\le Q_s^{2k_0-j}\) is optional for that test. The grid denominators \(3^{m+13}\) and \(2\cdot3^{m+6}\) match the relations \(2\varphi=\sqrt5+1\) and \(\sqrt8=2\sqrt2\).

An independent Pell recurrence reproduced every listed witness. Norm, reduced lock, and direct integer square root agree. Each \(\sqrt5\) residue lies in its named band and outside the other one, and each \(\sqrt2\) narrow residue lies in \([0,1/350]\). Every listed cut is past saturation and satisfies \(3^{2m}\le Q_s^3\). In particular \(s=16500\) locks \(32414\) and \(32416\) into \([4/81,1/2]\) and \(32415\) into \([0,1/20000]\), with full alphabets on the narrow horizons. The pairs \((s,m)=(128,128)\) and \((1286,1286)\) are \(\sqrt5\)-wide and \(\sqrt2\)-narrow simultaneously. The denominator valuations at these indices agree with the Track A2 rule, including \(v_3(Q_{16500})=3\). The \(\sqrt2\) cut \(m=6\) has residue \(205/729\) and next trits `22`, as cited. The seven-trit test returns exactly the cells \(772\) on branch \(1\) and \(1545\) on branch \(2\). The lock loop for \(1\le s\le96\) has \(19746\) comparisons.

## 4. `OB-02`, controls, and labels

The visit criterion is sufficient and is left **Open**, including membership of the signed CRT seed in the cylinder cover. The cover bound \(2R_s(2185/2187)^b\) counts \(2187-2\) strings and at most \(2R_s/2187^b\) grid points once \(2187^b\le R_s\). Unit seed \(1\) at even \(s\) has early phases \(O(R_s^{-\rho})\) and misses both cylinders \(772/2187\) and \(1545/2187\). The Corvaja–Zannier input is labeled **External input** and is used to exclude a complete period from the early window. The doubling statement in the prose is the right sufficient condition for every trit of \(\sqrt2\). The anchor `L213` is `ternary_outer_recurrence_iff`; the specialization `ternary_full_alphabet_sqrt_two_iff` is at line \(255\). A single middle trit of \(\sqrt2\) would leave the other two trits open, in line with the benchmark text.

`BA-258` places \(2\)s at \(28\cdot2^j\). Through \(1792\) the pair count is \(O((\log N)^2)\), the late columns are divisible by \(4\), and the same digit string meets \((0,1/20000)\) while missing the floor bracket and the Track C carry bound for each of the four roots. `BA-262` was regenerated from the Phase 57 generator at anchor \(20\) with \(32\) rounds. The graft integers are \(1,1,0,0\) and the first \(160\) trits match the four fixtures exactly. Bounded gaps give a quadratic pair lower bound on every interval, which dominates every fixed linear coefficient after a bounded loss. The replayed \(\sqrt5\) graft has \(46\) wide-band cuts whose following trits lie in \(\{0,2\}\). The Hail census figure \(4346\) is the sealed wide-band `certified_hits` value.

Omission theorems are **Conditional**. The band separation, the rational budget, and the control constructions are **Paper proof**. Convergent hits, the replay counts, and the Hail census citation are **Finite certificate**. The period estimate is **External input**. The fixed-root odd-norm improvement and the specified-seed visit are **Open**. No finite hit is used as a benchmark status.

## 5. Replay and AST audit

The source was walked independently for `ast.Div`, `ast.Assert`, `float`, and `complex`, including constants, names, attributes, arguments, and aliases. The source is clean. All nine fixtures in the verifier are rejected, and `Fraction(1, 2)` together with `1 // 2` are accepted. The early–late count \(3^3\cdot2^5\cdot4\cdot2=6912\), the tile intervals \(356652\), the twelve omission prefixes’ \(3900\) intervals, and the total \(360552\) match the note. So do \(450\) refined-grid comparisons and the witness string printed by the verifier.

Windows AMD64, CPython 3.13.13. Both commands were run in-process with isolated flags, captured without a shell redirect:

```sh
python -I -B scripts/phase58_w2_ex_ternary_ac_sol.py
python -I -B -O scripts/phase58_w2_ex_ternary_ac_sol.py
```

Each exited \(0\) with empty stderr. The stdout files are byte-identical, \(696\) bytes, LF line endings, SHA-256 `519b9cfaadf856f7ef59f855d7b54590aff11a695c1afad53265ca6e7750e784`. The script is \(19832\) bytes, SHA-256 `7c3abc66f29ee5a63fa5ceadac88edddf449e898304410acc0a6cfa0cc506b59`. Both digests match the note, and the script digest was unchanged after the replay.
