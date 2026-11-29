# Phase 29 Track A — Adversarial review

**Verdict: REVISE.** Critical: 0. Major: 2. Minor: 5.

Cross-model review is not independent human peer review. This note does not change any status in `BC-01`–`BC-50` or `BF-01`–`BF-27`. No reviewed file was edited.

Reviewed files, SHA-256 of the bytes on disk at review time:

| File | SHA-256 |
| --- | --- |
| `notes/phase29/distributional-constraint-synthesis.md` | `fdcb07819da70e13afeca19c5784032fe88653bbef64f23abdc1ffa23b9820df` |
| `docs/atlas/BARRIERS_SCHEMA.md` | `78e01ed61abde153cb30a1e490118549867b76ca9b9c3bc6cfa90deead8fb0df` |
| `docs/atlas/barriers.toml` | `09c785a0f80b495edc32a5151b7e863dc02be7af0937bd3ec2f4bf9712b5cb38` |
| `scripts/phase29_constraint_synthesis.py` | `6a17e0818be8f18d377ca72f55b262d54affcdf02965b0075bc74335b544350b` |

## Script reproduction

`python -B scripts/phase29_constraint_synthesis.py` on Windows (no WSL) exited **0** in 882 ms. The run reported 14,109 AST nodes and 7,980 `[exact]` assertions, in the section counts printed by the script and repeated in the note’s ledger (1 + 2,199 + 342 + 196 + 1,887 + 3,341 + 14). The AST walk rejected float and complex literals, `float()` / `complex()` calls, stray `/` outside `fdiv` and the allowed path joins, negative literal exponents, and non-integer `math` / `time` use. Typed comparators accept only `int` and `Fraction`. No assertion compared a value with itself. `barriers.toml` parsed, and all 49 records passed the schema, registry, expansion, benchmark, and on-disk path checks.

The A6.1 block (finding M4) checks an arithmetic model of square insertions rather than a constructed bit string. That does not create a hidden float or a failing assertion.

## Major

### M-A. `BA-48` names the wrong Lean hypotheses

`docs/atlas/barriers.toml` lines 785–798, and the same sentence in the note at lines 148–155.

The record is right on the points that carry the evidence label. Stephan’s preprint is unrefereed, dated 15 October 2026, absent from this repository’s kernel, and correctly marked `External input` with empty `registry_ids`. It gives two proofs that Condition (TU) already fails for the full sequence, the first elementary, and it leaves base-2 simple normality of \(\sqrt{2}\) (`BC-01`) open. The category `transfer_counterexample` matches a failed tail-invariance reduction. The validator’s Stephan checks (external label, the words `Lean 4`, and `NOT in this repository`) all pass.

The hypothesis sentence does not match Appendix A of `arXiv:2610.21899`. That appendix records two axioms and no others:

- Theorem 4.1, Mosquera–Shmerkin Fourier decay, declared as `MS.fourierDecay_smoothImage` in `CITED/MosqueraShmerkin.lean`;
- Theorem 4.2, Davenport–Erdős–LeVeque, declared as `DEL.ae_simplyNormal_of_fourierDecay` in `CITED/DavenportErdosLeVeque.lean`.

The first proof uses only Lean’s standard axioms. Kaufman is the source, in Remark 4.5, of the decay estimate for this particular ratio-\(1/8\) measure. There is no Kaufman axiom. The `lean_scope` string and note §2.2 should name Mosquera–Shmerkin and Davenport–Erdős–LeVeque as the two formal hypotheses.

### M-B. Theorem A5.3’s named sharpness model misses the constraint

Note lines 335–336.

The pointwise identity was recomputed for all 16 words of \(\Sigma_2^4\). With the stated potential \(\Phi\), the residual
\[
2\cdot 1_{1111}(w)-2\cdot 1_{w_0=1}(w)+3\cdot 1_{[3/16,13/16)}(w)-\bigl(\Phi(w_1w_2w_3)-\Phi(w_0w_1w_2)\bigr)
\]
takes values in \(\{0,1,2,3,4\}\), and the ten zero-slack words are exactly `0000`, `0010`, `0111`, `1000`, `1010`, `1011`, `1100`, `1101`, `1110`, `1111`. Summation gives the finite-sample bound with error \(2/N\), because \(\Phi\) ranges over an interval of length 4. The asymptotic bound \(\liminf f_{1111}\ge\alpha-3\rho\) follows. The script’s simplex run attains that value under the two constraints, with dual weights \(3/2\) and \(1\), and Hierholzer reconstructs that rational minimizer.

The two-point mixture \((1-t)\delta_{1^\infty}+t\,\mu_{(0111)^\infty}\) is a different measure. Its coordinates are \(f_{1111}=1-t\), \(f_1=1-t/4\), and
\[
\mu([3/16,13/16))=t/2,
\]
since the cycle `0111` meets the half-open interval in two of its four windows (`0111` and `1011`; `1101` starts at \(13/16\) and is excluded). Setting \(f_{1111}=\alpha-3\rho\) forces NAF mass \(2/5\) when \((\rho,\alpha)=(1/10,1/2)\), against the constraint \(2\rho=1/5\), and mass \(1937/4000\) when \(\rho=937/6000\) and \(\alpha=1/2\), against \(2\rho=937/3000\). The mixture meets the linear relation \(f_{1111}=f_1-(3/2)\mu\) along the curve \(\alpha=1-\rho\). It is not a feasible equality case for the constrained theorem as stated.

## Minor

### m1. Category-minimum prose disagrees with the validator

`docs/atlas/BARRIERS_SCHEMA.md` line 71 requires at least four records in each category. `scripts/phase29_constraint_synthesis.py` line 302 requires at least five, and the note’s A2 table is built on the five-way split \(19+10+6+9+5\). The file as written satisfies the stricter check. The schema sentence is the one that is behind the validator.

### m2. Markov induction indices

Note lines 188–189. For \(v=v_0\cdots v_{m-2}\), the symbol \(v_{m-1}\) is not a letter of \(v\). The extension implemented and tested in `verify_markov_extension` uses the length-\((L-1)\) block immediately before the last letter, `w[m-L:m-1]`. The base step at length \(L+1\), including the branch \(q_u=0\), is correctly written: both sides vanish because \(0\le p_{uv_{L-1}}\le q_u\). The \(E_2\) marginal, with several \(q_u=0\), passes the length \(L\to L+1\to L+2\) check.

### m3. Portmanteau set in the Dirac argument

Note line 88. Mass escaping to \(0\in\mathbb{T}\) is read off \(\limsup\nu_{N_k}([\varepsilon,1-\varepsilon))=0\). The closed interval \([\varepsilon,1-\varepsilon]\) is the set whose Portmanteau inequality supplies that limsup. The open interval \((\varepsilon,1-\varepsilon)\) supplies a liminf. The equivalence \(D^+=1\iff C_b(x)\cap B_{D^+=1}^{(b)}=\emptyset\) is unaffected: the same conclusion follows from the closed set, and the interior-atom direction (open ball about \(t\in(0,1)\)) is applied in the valid direction.

### m4. Square-insertion count includes the endpoint

`scripts/phase29_constraint_synthesis.py` lines 1213–1219. For perfect squares \(N\in\{10^2,10^4,10^6\}\) the model sets the number of inserted ones equal to \(\sqrt{N}-1\), which counts the square at position \(N\). Positions in \(\{0,\ldots,N-1\}\) contain \(\sqrt{N}-2\) such squares. Direct transition counts on the zero string with ones at those squares are 16, 196, and 1996, while the script’s expressions are 18, 198, and 1998. Each true count is still at least \(\sqrt{N}\), and each true frequency is still at most \(2/\sqrt{N}\). The block never builds the string; the two inequalities are comparisons of the inflated formula.

### m5. Convenient majorants written as equalities

Note line 274 sets \(c_*=114825293/10^9\). Registry `GF-74` certifies the interval \([0.114825295084,0.114825295086]\), which lies strictly above that decimal. The script’s infeasibility certificate uses the smaller floor. Since \(114825293/10^9>1/16\), emptiness of \(G_4\) against the weaker floor still empties \(G_4\) against the registry interval, and the resulting discrepancy gap is a valid lower bound of slightly smaller size.

Note lines 278 and 335 set the NAF density of \(E_+(8)\) and \(E_+(64)\) equal to \(937/3000\) and \(937/6000\). `NafGeometricTransfer.ePlusMean_le` gives \(W_+^{\mathrm{maj}}\le 93694/100000\), hence density at most \(93694/(100000\,k)\), and \(937/1000\) is the strict majorant used in `erdosBorweinPlus_two_pow_radixDiscrepancy_eventually_ge`. `NafDensityLE` persists at the larger threshold, and \(\limsup\mu_N([3/16,13/16))\le 2\rho\) is the \(r=2\), \(s=1\) case of `eventually_frequency_le_of_nafDensity` together with the inclusion \([3/16,13/16)\subset(1/6,5/6)\) used in `not_orderNormal_two_four_of_nafDensity`. The conditional bound for a simply normal \(E_+(64)\) remains a true, slightly weaker consequence. The kernel constant is the smaller rational.

## Checklist

**A1.** Theorem A1.1 is the standard slowly-moving-sequence argument. The cylinder estimate \(|\mu_{N+1}([w])-\mu_N([w])|\le 2/(N+1)\) is valid; the sharp difference is at most \(1/(N+1)\), and \(d_{\mathrm{cyl}}\) still tends to 0. Shift-invariance is the usual \(O(1/N)\) coboundary. The finite-intersection principle in A1.2 is the compact finite-intersection property on \(\mathcal{M}_\sigma(\Sigma_b)\).

The bad set in A1.3 is exactly the set of shift-invariant measures whose circle pushforward is a Dirac mass at a fixed point of \(T_b\). For \(1\le a\le b-2\), \(a/(b-1)\) is not a \(b\)-adic rational, so the preimage is the singleton \(\{a^\infty\}\). The preimage of \(0\) is \(\{0^\infty,(b-1)^\infty\}\), and every measure on those two fixed points is shift-invariant. For \(b\ge 3\), \(\tfrac12\delta_{0^\infty}+\tfrac12\delta_{1^\infty}\) lies in \(B_{\mathrm{trans}}^{(b)}\) and outside \(B_{D^+=1}^{(b)}\). Its pushforward \(\tfrac12\delta_0+\tfrac12\delta_{1/2}\) has discrepancy \(1/2\). The script’s `exact_orbit_discrepancy` returns \(1/2\) on that pair.

An interval of length \(b^{-L}\) on \([0,1)\) meets at most two atoms of the partition into cylinders of length \(L\). The cyclic identification \(w_{b^L}=w_0\) is required for the complementary arc in the case \(v-u\ge 1-b^{-L}\), which is allowed to cross \(0\). The three-case estimate gives \(D_N\le\max(1-b^{-L},\max_k(f_{w_k}+f_{w_{k+1}}))\). The grid half \(2b^{-L}+\sum|f_w-b^{-L}|\) matches `HigherOrderTower.radixDiscrepancy_le_grid_add`. Connectedness of \(C_b(x)\) splits \(K_b\) across the \(b-1\) components of \(B_{D^+=1}^{(b)}\) as stated in A1.4(7). Proposition A1.5 follows from \(\max_w|f_w-b^{-|w|}|\le D_N\).

**A2.** All 49 evidence strings lie in the repository vocabulary (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`). The only `Kernel-verified` records are `BA-08` (`CR-03`, registry status `lean`) and `BA-09` (`DS-10`, registry status `lean`). Counts are 19, 10, 6, 9, and 5. The script’s cross-check reported 49 distinct registry identifiers and 37 distinct `EA-*` identifiers, matching the note.

The nine `actual_restriction` records (`BA-03`, `BA-04`, `BA-05`, `BA-10`, `BA-11`, `BA-33`, `BA-36`, `BA-43`, `BA-45`) each state a proved constraint on a rate, a period, a coefficient valuation, a differential algebra, a cyclotomic multiplier, an insertion ratio, or a quiet-band denominator. `BA-05` and `BA-45` also explain why a local-isolation argument stops. Their statements are the arithmetic restrictions, so the category is the right one. Senge–Straus sits in `BA-18` as a `proof_mechanism_limitation`, which matches a method whose digit-sum hypothesis fails for radices that are not powers of 2. No reviewed `proof_mechanism_limitation` is filed as an `actual_restriction`.

**A3.** The dimension \(\dim\mathcal{P}_b(L)=(b-1)b^{L-1}\) is the circulation rank of the de Bruijn graph cut by normalization. The zero-marginal kernel \(P(u,\cdot)=b^{-1}\) is never applied to a positive length-\(L\) cylinder. Kolmogorov extension from one-step right consistency produces a Borel probability, and the left-marginal induction is the standard Markov one once the index in m2 is read as the block before the last letter. Hierholzer reconstruction was re-checked by the script on a mixed length-3 vector (\(M=18\)), on the disconnected measure \(E_2\) (two cycles), and on the A5 minimizers.

Theorem A3.2’s frequency limit is the right order: round \(r\) has length \(rM+O(kL)\), bridges of at most \(L-1\) symbols exist because the de Bruijn graph of order \(L-1\) has diameter \(L-1\), and that budget is what the note allows. A marker that writes a letter other than \(b-1\) at the end of infinitely many rounds, with round lengths tending to infinity, makes the sequence non-eventually-periodic and free of a \((b-1)^\infty\) tail, so the canonical expansion of \(x=\pi_b(\omega)\) is \(\omega\) itself and \(x\) is irrational. The script certifies the Eulerian decomposition and does not build \(\omega\). The \(LDL^\top\) checker reproduces the two sample Gram matrices, including the singular boundary pivot \(D_1=0\).

**A4.** The carry law \(bc_n+d_{n+1}(x)=q\,d_{n+1}(y)+c_{n+1}\) follows by substituting \(q\{b^{m}y\}=c_m+\{b^{m}x\}\) at \(m=n\) and \(m=n+1\) into the base-\(b\) digit splitting. It holds for the canonical digits, including at \(b\)-adic rationals, because those digits are defined by the same floors. The value \(bc+d_x\) is at most \(bq-1\), so the output digit lies in \(\{0,\ldots,b-1\}\). The complement map preserves the edge relation.

On \(G_{2,3}\) the six edges match the note. Exhaustive compatible length-3 paths with \(y\)-word `001` are \((e_0,e_1,e_3)\), \((e_1,e_2,e_4)\), and \((e_1,e_2,e_5)\), with \(x\)-prefixes `011`, `100`, and `101`. All three change the first \(x\)-bit. The only compatible starting carry is \(c_n=0\): a first digit \(0\) of \(y\) cannot be emitted from carry \(2\), and carry \(1\) with first digit \(0\) moves to carry \(2\), which cannot emit a second \(0\). For `110` the same enumeration forces \(c_n=2\) and a change in the first \(x\)-bit. The interval proof agrees and stays inside the canonical cylinders: `001` is \([1/8,1/4)\), and \(3\) times that interval is \([3/8,3/4)\subset[0,1)\), so the carry really is \(0\) and \(\{2^nx\}\in[3/8,3/4)\subset[1/4,3/4)\). The endpoint \(1/4\) has canonical word `010…`, so it is not an `001` input. The word `110` is \([3/4,7/8)\), and \(3\) times that interval is \(2+[1/4,5/8)\). Every binary string of length \(3\) through \(17\) has \(|\#001-\#100|\le 1\) and \(|\#110-\#011|\le 1\) on its \(N=L-2\) windows, which is the \(2/N\) bridge. The stationary gap LP returning minimum \(0\) is consistent with the sharp orbit \(y=1/5=(0011)^\infty\), \(x=3/5=(1001)^\infty\).

**A5.** The A5.1 counting argument was rederived. The cylinders \(\{0^L\}\), \(\{w_0=1\}\), and \([0^{j+1}1]\) for \(0\le j\le L-2\) partition \(\Sigma_2^L\), each hit of \([0^{j+1}1]\) shifts to a `01` at distance \(j\) with at most \(j\) boundary losses, and \(f_{01}-f_{10}=(d_{N+1}-d_1)/N\). The resulting finite-sample bound and the limit \(2(\beta-\alpha)/(L-1)\) are correct. The periodic word \((0^81^4)^\infty\) has \(f_1=1/3\), \(f_{000}=1/2\), and \(\tau=1/6\). Separate witnesses \(\delta_{0^\infty}\) and \(\delta_{1^\infty}\) (and \(E_2\) when \(\beta\le 1/2\)) each obey one constraint and lie in \(K_2\). The factor \(\max(7/8,1-\liminf\tau_N)\) is `BinaryDiscrepancy.asymptoticDiscrepancy_le_transitions`.

A5.2’s inequality is A4.2(3) plus that same kernel bound. The separate insufficiency examples are the GF-73 torsion construction \(y=1/3+u\) for a lacunary \(u\in M_2\), and \(y\in M_2\). Both are valid witnesses. The sentence “any irrational \(u\in M_2\)” is broader than the argument written there; the block family \(0^{2^e}1^{2^e}\) and the truncated series \(\sum 2^{-k!}\) are compatible with \(\tau(1/3+u)\to 1\) and \(\tau(3u)\to 0\), so this review does not treat the quantifier as a false statement.

A5.4’s redundant rows are implied by \([1/4,3/4)\subset[3/16,13/16)\) and by the length-3 NAF window, and the script’s dual weight on each added row is \(0\) at optimum \(1/5\). The displayed Lean blueprint matches those finite-sample inequalities and the integer potential `![0,-3,-3,-3,-1,-4,-2,0]`.

Solved-control constants that were checked against the registry: \(E(8)\) uses \(29/(20\cdot 3)=29/60\) and gap \(1/60\) from `GF-36`; \(\bar g_3=1/4\) is the \(L=3\) case of the GF-44 floor; \(1-4\cdot(937/6000)=563/1500\).

**A6.** Sublinear \(o(N)\) modifications of density zero do not move \(C_b(x)\). Disjunctivity and \(o(N)\) collision counts are not weak-\(*\) closed conditions; a positive-density padding of all finite words by long zero blocks is disjunctive with limit \(\delta_{0^\infty}\), and the script’s length-\(\le 4\) prefix contains all 16 words of length 4 with \(f_1<1/50\). Proposition A1.5 bars any weak-\(*\) closed constraint that excludes \(\lambda_b\) from certifying a nonnormality with \(D^-=0\). The non-uniform-integrability escape (mass \(1/M\) at height \(M\), mean \(1\), weak limit \(\delta_0\)) is the identity checked in §6. The r.e. incompleteness claim is the standard consequence of `AC-11`: a sound r.e. certificate schema would c.e.-enumerate the digit-oracle codes it certifies. The note keeps \(\ln 2\), \(\pi\), \(e\), \(\sqrt{2}\), \(\varphi\), and \(E(2)\) open, and it changes no benchmark status.

## Disposition

Revise the `BA-48` hypothesis sentence so that it matches Appendix A, and replace the A5.3 sharpness sentence with the simplex minimizer (or with a mixture that meets both constraints at \(f_{1111}=\alpha-3\rho\)). The five minor items are local. With those two corrections, the framework theorems that were rechecked — the bad-set description, the adjacent-pair bound, the carry transducer, the A5.1 and A5.2 inequalities, the 16-word potential, and the barrier category split — stand.

Cross-model review is not independent human peer review.
