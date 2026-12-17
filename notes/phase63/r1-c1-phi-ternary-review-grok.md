# Phase 63 Wave I C1 review · ternary digit 1 in the golden ratio

**Verdict: Accept with minor fixes.**

Cross-provider AI review is internal review, not independent human peer review.

The open question is unchanged: it is still open whether some tail of the greedy ternary expansion of \(\varphi=(1+\sqrt5)/2\) contains a digit 1. The note proves the initialized-square calculus, an ineffective equal-scale separation, a multiplicity-three obstruction under avoidance, and an explicit countermodel once the genuine floor bracket is dropped. It does not promote any of that to a kernel-verified recurrence theorem.

## Review metadata

| Item | Value |
| --- | --- |
| Audit | `R1-C1-PhiTernary-Grok` |
| Model | Grok 4.7, reasoning effort xhigh |
| Harness | T3 Code on the Cursor host |
| Date | 12 December 2026 |
| Branch | `research/phase-63-classical-digit-distribution` |
| Working base | `03e83e6d96c58511c3ecadd76b2fac546b3adad3` (current `HEAD`; both audited files are untracked) |
| Replay | Windows CPython 3.13.13. The note’s Hail Linux CPython 3.14.4 run was not repeated in this review. |

Audited sources, and nothing else under `notes/phase63/`:

| Artifact | Bytes | CR | SHA-256 |
| --- | ---: | ---: | --- |
| `notes/phase63/w1-c1-phi-ternary-sol.md` | 28,376 | 0 | `a213f628dcda95588252ef8b6913a9343bc162cb5bc47590de863e41e51e8514` |
| `scripts/phase63_w1_c1_phi_ternary_sol.py` | 15,396 | 0 | `1e4c0112b8cbef1eff278125a8471adcd4d637a9e6f3b639adf743e3dd5a3205` |

The checker hash and byte count match the note. Both files are LF-only and end with a newline.

## Dual-mode replay

Both of the following exited 0, wrote nothing to stderr, and produced byte-identical stdout:

```sh
python -I -B scripts/phase63_w1_c1_phi_ternary_sol.py
python -I -B -O scripts/phase63_w1_c1_phi_ternary_sol.py
```

| Stream | Bytes | CR | SHA-256 |
| --- | ---: | ---: | --- |
| Each stdout | 590 | 0 | `6bb419c4e795af4f07525b889918f7d150ff07c56df9cd381460955ebc94ce31` |
| Each stderr | 0 | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Those are the hashes printed in the note. The stdout records 13,041 affine pairs, 6,400 near-doubling pairs, 66 outer companion pairs, 23 genuine double passes, 7,381 pair sums, 703 post-2 products, the zero-edge witness at cuts 43 and 54, graft depth 726 with 710 late columns, 7,381 formal sums, 1,891 formal products, 18,445 equal-exponent comparisons, and safe-word counts 31, 743, 415880, 232544134.

An independent `ast` walk of the checker found 0 `Assert` nodes, 0 `Div` nodes, 20 `FloorDiv` nodes, no non-integral constants, and no `float`, `complex`, `eval`, `exec`, `compile`, or `__import__` identifiers. The run’s report of 10 rejected fixtures is the checker’s own negative suite (`float`, `complex`, `1.0`, `2j`, true division, `assert`, `eval`, `exec`, a dotted `float` call, and an aliased `eval` import), followed by one accepted exact-arithmetic line. `-O` does not strip those checks, because they raise `ValueError` rather than using `assert`.

## Rederivation

Throughout, \(Q_i=3^i\), \(P_i=\lfloor Q_i\varphi\rfloor\), \(u_i=Q_i\varphi-P_i\in(0,1)\), \(B_i=2P_i-Q_i\), \(F_i=Q_i^2+P_i Q_i-P_i^2\), and \(\lambda=2\varphi-1=\sqrt5\). The floor was recomputed with an independent integer square root. Every identity below was expanded from these definitions, then checked on the genuine orbit through cut 160.

**Bracket signs.** The completed square \(B_i^2+4F_i=5Q_i^2\) is an integer identity for every pair \((P_i,Q_i)\). The positive root of \(t^2+B_i t-F_i\) is \(u_i\). Because that root lies in \((0,1)\) and the other root is negative, the endpoint values \(-F_i\) and \(B_i+1-F_i\) are respectively negative and positive. Equivalently,

\[
0<F_i<B_i+1=2P_i-Q_i+1.
\]

Both inequalities are strict. The same bracket, for an arbitrary integer in place of \(P_i\), forces that integer to be \(\lfloor Q_i\varphi\rfloor\). On the genuine orbit through 160 the independent scan found no bracket failure, no discriminant failure, and \(B_i>0\).

**Middle trit.** Substituting \(t=1/3\) and \(t=2/3\) into the same quadratic gives

\[
d_{i+1}=1\Longleftrightarrow 3B_i+1<9F_i<6B_i+4,
\]

with \(d_{i+1}=P_{i+1}-3P_i=\lfloor 3u_i\rfloor\). Irrationality keeps \(u_i\) off the ternary endpoints, so this is the same event as \(\{3^i\varphi\}\in[1/3,2/3)\). The scan matched the inequality with the next trit at every \(i<160\). Transport to anchor \(M\), with \(H=3^k\) and \(v=P_{M+k}-HP_M\), is

\[
B_{M+k}=HB_M+2v,\qquad F_{M+k}=H^2F_M-HB_Mv-v^2.
\]

It is purely integral and keeps the anchor pair \((F_M,B_M)\). With \(F_{M+k}=H(T_k^{(M)}-S_k^{(M)})\), the middle test becomes

\[
\frac{3B_{M+k}+1}{9H}<T_k^{(M)}-S_k^{(M)}<\frac{6B_{M+k}+4}{9H}.
\]

The direction agrees with the absolute test. For any integer carry \(T\), positive integer denominator, and real old-square mass \(S\),

\[
\left\lfloor\frac{DT-DS}{Q_M}\right\rfloor=\left\lfloor\frac{DT-\lceil DS\rceil}{Q_M}\right\rfloor,
\]

so formula (3) is the bin \(\lfloor D F_i/Q_i\rfloor\). On the absolute anchor the range \(0\le I_i<\lambda D\) makes the mod-\(8D\) congruence (5) equivalent to equality of pair sums, because a nonzero multiple of \(8D\) cannot fit in \((-8D,8D)\).

**Post-2 local arithmetic.** After a final trit 2 one has \(P_i\equiv v\equiv2\pmod3\), hence \(F_i\equiv2\pmod3\). Also \(F_i\) is odd, so \(F_i\equiv5\pmod6\). From \(B_i^2+4F_i=5Q_i^2\) and \(5\nmid Q_i\), the 5-adic valuation is 1 when \(5\mid B_i\) and 0 otherwise. That is the input to the later stripping step. The cofactor after removing the primes 2, 3, and 5 is unbounded because \(F_i\asymp 3^i\).

**Near doubling.** For \(m\le n\le2m\), \(A=3^{2m-n}\), and \(h=3^{n-m}\), the three identities in (6) expand directly. On post-2 cuts, \(P+P'\) is a 3-adic unit, so \(P^2\equiv P'^2\pmod{3^a}\) if and only if the last \(a\) trits agree. Under avoidance past the anchor there are \(2^{a-1}\) such suffixes. The discrepancy (7) equals \(Q_n\kappa+2(y-x)hu_m(y)\) with \(\kappa=1+y-y^2\). A uniform bound on \(E_{m,n}\) and \(m\to\infty\) forces \(\kappa=0\), hence \(y=\varphi\) inside the integer cell \([1,2)\). The shared-endpoint difference (8) follows by substituting \(F_{m+1}=9F_m-3B_md-d^2\); the endpoint word cancels.

For exact doubling with next trit 2, the two rounded arguments differ from \(4\cdot3^{m-1}(y-x)\) by an error whose terminal truncation cancels. The relation \(u_{m+1}=3u_m-2\) keeps the earlier-square corrections strictly inside \(2\cdot3^{-K}\). Two passes at tolerance \((9/4)3^{-K}\) therefore give

\[
\bigl\|4\cdot3^{m-1}(y-x)\bigr\|<(13/2)\,3^{-K}.
\]

The code’s \(\varepsilon=1/36\) is that tolerance at \(K=4\). Across a gap \(g\), a bound \(3^g(13/2)3^{-K}+(13/2)3^{-K'}\le1\) forces the signed errors to match by the exact factor \(3^g\), because the norm inequalities are strict.

**Separation.** Evertse’s notes state Schlickewei’s theorem as (1.1): the same number \(r\) of forms at every place of \(S\), with product at most \(C\|\mathbf x\|^{r-n-\delta}\). The page-3 application with \(r=2\) in \(\mathbb Q^2\) shows that \(r=n\ge2\) is included. In that equal-number case the exponent is \(-\delta\). The note’s formulation, \(N\) forms at \(\infty\) and \(N\) forms at 3, product of the \(2N\) absolute values at most \(\|\mathbf v\|_\infty^{-\varepsilon}\), is that case; a fixed constant \(C\) is absorbed for large height. The hypotheses \(S=\{\infty,3\}\) and \(|3|_3=1/3\) match the normalization used in the 3-adic estimates. The label **External input** is the right one, and the note records that the onset is ineffective.

The internal steps close. Grouping equal limiting ratios leaves offsets \(o(\ell)\). The approximation \(|3^{-\ell}I_i-\lambda u_i|<2\cdot3^{-\ell}\) has the constant 2 claimed. After cancellation, a nonpermutation pair-sum coefficient lies in \(\{\pm1,\pm2\}\) and the lowest remaining power of 3 has coefficient a unit mod 3, including diagonals and after clearing a fixed pattern of divisors in \(\{1,5\}\). Post-2 product factors have distinct zeros, and the first zero in a group is 0. Seven zero edges force two with the same defect at distance at least 2, because each of the three defects can contribute at most one adjacent pair. That produces the multiplicity-three identity (9). The identity is compatible with the subspace theorem, so it blocks this route to a new middle trit. The genuine witness is the first such pair in \([40,160]\): cuts 43 and 54, common defect 1, and (9) holds.

**Countermodel and the bracket.** Dropping the genuine bracket, the note keeps a real \(y\) in the same integer cell and the same integral transport. The periodic tail after the genuine anchor \(3^8\), six zeros, and repeating `02` is the number with fractional part \(1/4\) at scale \(3^{14}\). Independently, \(1<y<\varphi\) and \(\kappa=1+y-y^2>0\). Then \(Z_i(y)\sim\kappa Q_i\), so the upper bracket eventually fails; it already fails at cut 40. For nonpermutation pair sums the leading term is \(\kappa\sum c_i3^i\), of size at least \(\kappa3^\ell\). For equal exponent sums the cross term is at least a positive multiple of \(Q_d3^{-r-1}\), which dominates the \(O(Q_d3^{-\ell})\) error when the longest zero run is \(o(\ell)\). The periodic word does collide with itself on aligned windows; the fair random tail in a cylinder below \(\varphi\) avoids the columnwise target by the union bound \(O(\ell^4)2^{-\lceil\eta\ell\rceil}\) and inherits the sum and product separation. Equation (5) uses the genuine range and is not claimed for this model.

The safe-word automaton on the seven proper marker prefixes was rebuilt from the markers. It matches brute force through length 12, and the counts at lengths 5, 10, 20, and 30 are 31, 743, 415880, and 232544134. Length 5 is also \(2^5-1\), the strings on \(\{0,2\}\) except `00202`. The displayed vector is a positive right eigenvector for the unique root of the displayed scalar equation in \((15/8,19/10)\); that root is about \(1.88258045\). The sign checks at the rational endpoints agree with the checker. The factor lower bound \(\gg\ell\rho^\ell\) remains the cited Phase 62 construction, with this spectral count as the local recheck.

**No coordinate swap.** The norm in the positive arguments is \(Q^2+PQ-P^2\) at \(P=\lfloor Q\varphi\rfloor\), which is \((q+\lfloor q\sqrt5\rfloor)//2\). The companion section is a negative control. For outer trits, \(\lfloor2u_{i-1}\rfloor=d_i/2\) and \(\lfloor2u_i\rfloor=d_{i+1}/2\), and the companion trit equals \((d_i+d_{i+1})/2\). Every outer switch is therefore a companion 1, including on a tail with no original 1. The normalized companion norm at \(2\varphi=1+\sqrt5\) depends on the carry. The Lean declaration at `NormalityChecker/Phase56ClassicalRecurrence.lean` line 230 is `ternary_full_alphabet_iff`: full ternary recurrence of \(x\) is equivalent to middle-digit recurrence of both \(x\) and \(2x\). The note is right that this equivalence does not yield individual ternary 1 recurrence for \(\varphi\). The graft keeps the genuine prefix `112120011`, then six zeros and `22`, and the transport identity from anchor 8. Initialization is still present in (2), in the carry \(T_0^{(M)}=F_M\), and in the countermodel.

The finite graft has depth 726, alphabet \(\{0,2\}\) after the anchor, passes at 42, 148, and 360, failures at the six listed checkpoints, and upper-bracket failures at all nine cuts \(m,m+1,2m\). Those counts were recomputed from the masks without using the checker’s pass routine.

## Evidence labels

The note keeps the question and the Wave II handoff under **Open**. The algebraic calculus, the separation after the external input, the multiplicity obstruction, the random and periodic controls, and the coordinate warning are **Paper proof**. The scan through 160, the depth-726 graft, and the automaton samples are **Finite certificate**, and the note says that this sample gives no effective onset. Schlickewei, as quoted from Evertse, and Adamczewski–Bugeaud, Theorem 1, are **External input**. Adamczewski–Bugeaud’s Theorem 1 is \(\liminf p(n)/n=\infty\), which is the same statement as \(p(\ell)/\ell\to\infty\). The reduction that would turn an \(O(\ell)\) bin bound on an unbounded subsequence into a contradiction under avoidance is **Conditional** on the Phase 62 comparison. The only **Kernel-verified** pointer is the existing Phase 56 equivalence, and the note states that no new kernel-verified claim is made. Finite counts are reported as finite counts.

`GF-537` and `BA-287` are the Phase 62 separation and the exponential / sparse-pass barrier. This note re-derives the separation for the present lane and uses the barrier as the cofinal obstruction; it does not treat either as a proof of infinitely many ternary ones.

## Findings

### Critical

None.

### Major

None.

### Minor

1. **Section 2 overstates the graft scan of (4).** The sentence “The checker also tests (4) at all 710 late columns” covers only part of (4). For every late column \(i=17,\ldots,726\) the checker does test \(R_i\equiv4g_i\pmod8\), and 710 is the right count. The carry identification \((F_i/3^i+S_i)\equiv t_i\pmod8\) is asserted only at the four cuts 42, 148, 360, and 720. The running residue \(t_i\) is otherwise defined by the recurrence rather than compared with the norm. The paper proof of (4) is unaffected. The stdout line “710 late columns modulo 8” matches the column check. Replace the section 2 sentence with that narrower statement, and name the four carry checks.

### Nit

1. **Section 1, varying cofactor primes.** After the proved statement that \(v_5(F_i)\in\{0,1\}\), the note says the factor left after removing the primes dividing 30 can have unbounded size and varying prime divisors. Unbounded size follows from \(F_i\asymp3^i\). The varying-divisor clause is not proved in the text. It is true on the post-2 cuts below 40, which already use 21 distinct primes outside \(\{2,3,5\}\), and the separation uses only the 5-part in \(\{1,5\}\).
2. **Wording before (3).** The sentence says that flooring the numerator preserves the floor. The identity that is proved, and that the checker uses, subtracts a ceiling and then floor-divides. The identity itself is correct for every positive integer denominator.
3. **Registry anchor.** `docs/registry/GF.toml#L8225` lands on the `topic` line of `GF-537`; the `id` line is 8223. The record is the right one. `docs/atlas/barriers.toml#L4615` is the `id` line of `BA-287`.

## Conclusion

The bracket \(0<F_i<2P_i-Q_i+1\), the middle-trit inequality, the anchored transport, the equal-number subspace input, and the bracket-free countermodel were re-derived and agree with the checker. The dual-mode replay matches the published stdout and stderr hashes. The fix in the minor finding is a sentence in the finite-certificate paragraph.
