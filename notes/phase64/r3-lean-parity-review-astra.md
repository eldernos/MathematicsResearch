# R3-Parity · Lean referee report

**Verdict — proved as written.** For every even base $b=2m\ge2$, the [Lean module](../../NormalityChecker/Phase64ParityThreshold.lean) proves the discrepancy lower bound and the two-sided D1 implication for finite invariant measures. It also proves the finite positive-direction bound of Theorem 4.2 for unit mass and the stated pointwise algebra for D2 and Theorem 4.3. All four obligations passed independent source review and kernel replay within that scope.

| Severity | Finding |
| --- | --- |
| Critical | None. |
| Major | None. |
| Minor | None requiring a source change. |
| Note | Theorem 4.2 uses signed $\Pi=P+\delta$. The negative-direction excess bound and passage to the infinite series remain paper deductions. |
| Note | The D2 and frontier results concern real functions and inequalities. Attainment and the existence of an invariant law remain **Paper proof**. |

## Part A · Measures and endpoints

**Passed** (lines 35–555, [Team W §§0–1](w1-w-parity-opus.md), [R1, D1](r1-w-parity-review-astra.md)). Write $I=[0,1)$ and $P=(b-2)/(2(b-1))$. Every invariant Borel probability $\nu$ on $I$ gives the Lean input $\mu=i_*\nu$ by inclusion $i:I\to\mathbb R$. Indeed, `measurable_Tb` supplies measurability and $T_b\circ i=i\circ (T_b|_I)$ gives $(T_b)_*\mu=\mu$. Conversely $T_b$ takes all real inputs into $I$, so invariance forces $\mu(\mathbb R\setminus I)=0$. Finiteness makes every mass conversion by `toReal` exact. This identification of the two domains is a paper argument. Lean works directly on $\mathbb R$.

* `Tb`, `cell` and `parityContrast` use $\{by\}$, $[k/b,(k+1)/b)$ and the alternating sum starting with plus at zero. On the cell, $\lfloor by\rfloor=k$ even at the left endpoint. Thus $k/b$ maps to zero. In fact an invariant finite law cannot charge $k/b$ for $0<k<b$, since the preimage of zero already contains zero with its full mass. The interval arguments never assume this vanishing.
* `real_Ico_split` assigns the split point to the right piece. The tail includes $1-u$ and its cell segment includes $(k+1-u)/b$. The head excludes $u$ and its segment excludes $(k+u)/b$, retaining zero in the first head for $u>0$. At $u=0$ both pieces used as preimages are empty, and at $u=1$ each fills its cell. The floor lemma makes distinct cells disjoint. `tail_sum_le` and `head_sum_le` use inclusion into the full real preimage in the correct direction, avoiding an incorrect set equality outside $I$.
* `HasDiscrepancyBound` bounds every half-open interval with $0\le s\le t\le1$. Allowing $s=t$ adds only $0\le D$, automatic for the paper supremum. The implication to `HasCellDiscrepancyBound` includes each whole cell and every internal prefix and suffix. The latter is weaker. Lean needs no maximizer of the discrepancy.

**D1 dependency check.** Pairing adjacent cells bounds each difference in absolute value by $2D$. Summation gives `parity_discrepancy_lower_cell` and `parity_discrepancy_lower`, $|\Pi|/b\le D$, even without invariance. Under the matching upper bound, `extremal_pairs` forces the heavy and light masses $(1\pm |\Pi|)/b$ without assuming total mass one. The signed discrepancy bounds themselves force the appropriate signs, allowing zero. For positive contrast use even suffixes and the last odd suffix. For negative contrast the substitution $x_k\mapsto2/b-x_k$ reverses cell deviations, then the proof uses odd heads and the first even head. No measure reflection occurs.

In both cases $F(u)\ge mu/b+F(u/b)$ for the respective tail or head. Nonnegativity and the geometric limit in `tail_chain_lower` give $F(1/b)\ge m/[b(b-1)]$. The light cell gives $F(1/b)=(1-|\Pi|)/b$. Thus `parity_threshold_upper_pos`, `parity_threshold_upper_neg` and the combined `parity_threshold_upper` have the correct signs and threshold, as do their cell versions. The specializations for bases 2, 4, 6 and 10 give respectively $|\Pi|=0$ and upper bounds $1/3,2/5,4/9$.

Normalized Lebesgue measure on $I$ satisfies both signed implications at zero contrast. The invariant point mass at zero has $\Pi=1$ and $D=1$ by arbitrarily short heads. It fails the D1 equality hypothesis as it should, and satisfies the excess hypotheses with $\delta=1-P$, $\eta=1-1/b$. This tests the distinction between allowing atoms and requiring a sharp discrepancy bound.

## Part A · Theorem 4.2

**Passed** (lines 558–715). Both `beyond_threshold_excess_lower_cell` and `beyond_threshold_excess_lower` require `μ (Ico 0 1) = 1` and invariance. With $p=\Pi=P+\delta$ and discrepancy bounded by $p/b+\eta$, the lower bound already forces $\eta\ge(|p|-p)/b\ge0$. Neither $\delta>0$ nor optimality of $\eta$ is necessary. The result includes $m=1$.

`sum_cells_eq` and pairing give even and odd totals $(1+p)/2$ and $(1-p)/2$. Removing the other $m-1$ odd cells bounds the last mass above by $(1-p)/b+(m-1)\eta$. Summing even suffix lower bounds and using nonnegativity gives $M(u)\ge m\max(u/b-\eta,0)+M(u/b)$. Starting at $1/b$, `tail_chain_finite` retains $M(b^{-N-1})\ge0$. Applying `max_sub_zero_eq`, `geom_Icc` and $1-P=m/(b-1)$ yields exactly

$$
\delta\le b(m-1)\eta+bm\left(\sum_{n=1}^{N}\min(b^{-n-1},\eta)+\frac{1}{b^{N+1}(b-1)}\right).
$$

The remainder equals the **uncapped** sum starting at $n=N+1$. At $N=0$ it is $1/[b(b-1)]$, and the first included term at $N=1$ uses $b^{-2}$. The right side decreases weakly to $\Phi(\eta)$ by geometric domination. This limit, inversion, the infimum over measures and R1 W2's corrected logarithmic asymptotics are outside the module. Substituting negative $p$ gives $\delta=p-P$, so it does not prove the excess bound with $\delta=|p|-P$ for negative contrast. That requires the companion head argument.

## Part B · Algebraic obligations

**D2 passed** (lines 719–1078, Team W §§2.1–2.3). The four `_crit` definitions give $P=(m-1)/(2m-1)$, $c=1-P$, $d=P/b$, $L=P-d=(m-1)/b$. With $A=\min(z,c)$, $O=\min(c,\max(z-L,0))$, the residual branch $E=(bz-A-(m-1)O)/m$ has the correct multiplicities. Right-to-left indexing sends $j=0$ to $A$, positive even $j$ to $O$ and odd $j$ to $E$. The digit is $b-1-j$, so the offset $B_j=j-P(j\bmod2)$ starts with the light cell.

| Obligation | Checked conclusion |
| --- | --- |
| `d2_knot_order` | For $m\ge2$, $0<c/b<L<c<1-d<1$ and $L+c=1-d$. At $m=2$ the interior knots are $1/6,1/4,2/3,11/12$. |
| `d2_sum_identity`, `d2_branchE_lipschitz` | For $m\ge1$, $A+(m-1)O+mE=bz$. On ordered inputs the increments of $A,O$ lie between zero and the input increment, and those of $E$ between one and twice that increment. Thus $E-\mathrm{id}$ is nondecreasing. |
| `d2_window_A`, `d2_window_O`, `d2_window_E` | For $m\ge2$, $0\le u\le1$ and $\max(cu,u-d)\le z\le u$, the ranges are $[cu,u]$, $[u-P,u]$, $[u,u+P]$. The lower bound on $E$ uses $E=z/c$ up to $L$ and the increment bound from $c/b$ thereafter. |
| `d2_gluing`, `d2_endpoints` | $S_j(0)=0$, $S_j(1)=B_{j+1}-B_j$, and the two outer numerators are $0,b$. Division by $b$ gives the normalized endpoints. |
| `d2_branch_window`, `d2_cone_preserve` | For $v=(j+u)/b$, the output minus $v$ lies in $[-d,0]$. Branch zero gives the cone directly. Later branches use $v\ge1/b$ and $cv\le v-d$. The algebra holds for all natural $j$, covering every actual branch. |

**Theorem 4.3 passed** (lines 1080–1268, Team W §4 and R1's frontier check). The hypotheses $m\ge2$, $0<\delta<P$ give exactly $P<p<2P$. The definitions `frontP`, `frontX`, `frontAlpha`, `frontC`, `frontG`, `frontL` give $p=P+\delta$, $x=\delta/(bc-1)$, $\alpha=x/b$, $c'=1-p-x$, $g_1=p/b+\alpha$ and $L'=(p-(b-1)x)/(2(m-1))$. The cap for `frontA`, `frontO`, `frontE` is $1-p$. The smaller $c'$ controls the cone.

* `frontier_structure` proves $0<bx<1$, $c'=c(1-bx)$, $L'=c'/b$, $g_1=(1-c')/b$. The denominator $bc-1=(2m^2-2m+1)/(2m-1)$ is positive.
* `frontier_constraints` gives $\alpha=(2m-1)\delta/[2m(2m^2-2m+1)]$, $x=b\alpha$, $c'>0$, $0<L'<1-p$, $L'\le p$, $L'\le(b-1)g_1$, $L'P/c=g_1-x$ and $L'(1/c'-1/c)=x$. Constraint (c) and the later cone at $1/b$ hold with equality.
* `frontier_windows` covers the full closed region $0\le u\le1$, $\max(c'u,u-g_1)\le z\le u$. It gives $A\ge c'u$, $u-p-x\le A,O\le u$ and $u-x\le E\le u+p$. The identity choice $z=u$ is admissible throughout. At $u=1/b$, $z=L'=c'/b$ both state lower bounds coincide and $E=z/c=u-x$, testing the sign and factor of the correction.

**Scope note.** R1 W1's repaired domain in the current note explicitly imposes continuity, monotonicity and $M(0)=0$, $M(1)=1$. The gluing equalities evaluate branches at 0 and 1. A window alone permits $M(1)<1$, so normalization is essential when applying them. There is no formal operator on this space, separate frontier gluing theorem, Banach fixed point, Stieltjes measure construction or proof of invariance of a constructed law here. Those steps and attainment remain **Paper proof**. The smallest next check toward formal existence is to define the normalized function space and prove that the branch formula gives a well-defined self-map at every junction.

## Independent verification and provenance

R3-Parity (Astra 6.3) reviewed the Claude Opus 5.5 source on `research/phase-64-classical-digit-laws`, HEAD `eb07a77d9d351fa429bb405b2683a735d290884e`. The three inputs were untracked. Their SHA-256 digests identify the audited versions.

| Input | SHA-256 |
| --- | --- |
| [Lean source](../../NormalityChecker/Phase64ParityThreshold.lean) | `81baca23e659bf884a142064d81bf49cfaca7ed4448806e7c0a68926fdcdcb10` |
| [Team W note](w1-w-parity-opus.md) | `b2554bc04b13c4c29b7bd71c98749f7012a51a58d7ddd2ac8252304e78c68370` |
| [R1 review](r1-w-parity-review-astra.md) | `523208372abd46ad257c18604ba28db5e9d8e0ce384185243315f72ee646cea3` |

A whole-word scan of the complete source, including comments, found zero occurrences of `sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `partial`, `admit` or `set_option`.

On Hail, Lean 4.36.0 (commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) compiled the byte-identical source in a fresh `/tmp/r3-parity-audit`. The working directory came first on `LEAN_PATH`, followed by the read-only package and project build paths from `~/phase38-full-gate` and the toolchain library. The temporary audit imported the new module and issued a fully qualified `#print axioms` for every public theorem.

```sh
lean -DwarningAsError=true -o NormalityChecker/Phase64ParityThreshold.olean NormalityChecker/Phase64ParityThreshold.lean
lean -DwarningAsError=true Audit.lean
leanchecker NormalityChecker.Phase64ParityThreshold
leanchecker -v NormalityChecker.Phase64ParityThreshold
```

All four commands exited 0. The 70 distinct theorem names matched the 70 axiom reports in order. Every report listed exactly `propext`, `Classical.choice` and `Quot.sound`. A preliminary `leanchecker --help` invocation crashed before compilation. Both named module replays succeeded, with verbose output `replaying NormalityChecker.Phase64ParityThreshold`. The temporary directory was removed and its absence verified. The gate checkout was left untouched.

**Cross-model review is not independent human peer review.**
