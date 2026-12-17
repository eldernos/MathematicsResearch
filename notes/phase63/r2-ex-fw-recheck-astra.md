# Phase 63 Wave II exchange re-check of FW-1 through FW-3

**Verdict — Accept with minor fixes.** All four original major defects are repaired in the arguments and the verifier. The remaining corrections concern scope, endpoints, distance notation and the check counter. None changes a rate constant, the shifted terminal count, or the Diophantine conclusion.

Cross-provider AI review is internal review, not independent human peer review.

**R2-Ex-FW-Recheck-Astra** · Astra high · 2026-12-12 · W2-Ex-MultiBaseWildcard-FW (Neon xhigh). Scope was limited to the [original review](r2-ex-multibase-fw-review-astra.md), [repaired note](w2-ex-multibase-fw-neon.md) and [repaired verifier](../../scripts/phase63_w2_ex_multibase_fw_neon.py). Line numbers below refer to the repaired inputs. I did not reopen Wave I, check external sources afresh or assess priority.

## Closure of the original findings

| Finding | Disposition | Evidence |
|---|---|---|
| Major 1 | Closed in FW-1, minor summary and endpoint fixes below | Note 53–66, 85–90. The global harmonic example uses the unrestricted maximum. Inside a fixed-ratio window the first gap forces the factor-$D$ cap. Only the restricted maximum survives translation unchanged. The new budget controls both the exponential cap and rounding. The per-base formula retains sparse occupancy. |
| Major 2 | Closed | Note 148–151, 202–205 and verifier 951–1056. Exactly $R$ spikes start at $N-L+2$. The positive and negative fixtures use the same eight spikes apart from translation. |
| Major 3 | Closed | Note 255–257 and verifier 1167–1229. The odd numerator forces reduced denominator $2^{h_{j+1}}>4q$, excluding equality even for unreduced $u/q$. The genuine second branch is now exhaustive for the toy pair. |
| Major 4 | Closed for the stated slowness result | Note 139, 186, 274. Divergence suffices to choose $h_{j+1}$ with $f(N_j)\ge jh_j$ without monotonicity or an inverse. The exact winning depth eventually equals $h_j$, giving $0<\tilde n_j/f(N_j)\le1/j$. See the finite-index qualification below. |
| Minor 1 | Closed | Note 117–119, 127, 171, 176, 180, 184. Increasing $C_3$ by more than $c_\delta\log 2$ moves the endpoints past $L/2$ and $2R$, absorbing the one-index shift. The empty interval starts strictly after $G_d$. The ladder stops at $tS\le\sigma n-1$, so $H+1\le\sigma n$. |
| Minor 2 | Closed in the theorem statements | Note 68–73, 125–127, 145–146, 158. The ceiling uses the specified exception budget and mark credit. The deep example obstructs extensions at two linear scales while the guarantee retains $c_4<1$. The buffered implication and the unbuffered counterexample are distinguished. Some shorthand in §4 still needs care. |
| Minor 3 | Closed | Note 76–81, 94–104, 136–147, 219, 248–250, 325–329. Reverse admissibility requires $Dw^*\ge5/2$. At $N^\alpha$ the forward width is only polynomial in $\ell$ for fixed $A$ and $J=O(\log\ell)$. The deep EF peak and named-constant applications identify their external inputs. |
| Minor 4 | Closed | Note 272, 280–285 and verifier 932–948. In units of $6^{-5}$ the two arcs meet the origin component at $-0.997$ and $0.997$ with admissible displacement $2.004$. This tests the abstract interval argument. The note labels the finite surrogates. |
| Nit group 1 | Closed | Note 53–55, 85. The $K-1$ example requires $K\ge2$. Already separated sets may be retained unchanged. Alternation on the indicated pair halves the volume at scale $K$. |
| Nit group 2 | Closed with a distance notation fix below | Note 142, 148–150, 189, 196–202. Empty initial stages, floored counts and minimum gap $(7776-1)/5-1=1554$ in cylinder units are correct. |
| Nit group 3 | Closed | Note 235–236, 244, 250, 254. Lower bounds on depth give at least the indicated number of hits. The construction makes no matching-order claim and the boundary remains open. |

## Minor fixes to the repaired note

1. **Keep the aggregate hypothesis in the summaries.** Lines 21 and 269 omit $J\to\infty$ from lines 64 and 88. One base with $J=2$ in every window satisfies $J=o(\ell)$ but has $L_d/M_d=1/2$, so its aggregate ratio is $(1+\alpha)/2$. In general the leading ratio is $\alpha+(1-\alpha)\sum_d L_d/(LJ)$. The first-mark term vanishes for $J\to\infty$. The small-spacing condition is $s=O(\ell/J)$, specializing to $O(\ell/\log\ell)$ for the quoted Wave I choice.
2. **Respect the open left endpoint.** In lines 58 and 87, start the one-based marks at $\lfloor T_i/\log d\rfloor+1$. The ceiling puts a mark outside the window when $T_i/\log d$ is integral. The existing fitting slack covers this correction, and the clipped-volume identity is unchanged.
3. **Distinguish termination from the cutoff defining the edge.** Lines 139, 147, 186 and 194 identify the last change through $\lfloor R_j\rfloor$ of line 130 for every $j\ge2$. The digit argument determines the termination depths. Their inclusion below that cutoff follows for all sufficiently large $j$ since $R_j=N_j^{1-o(1)}$ and the depths are $O(\log N_j)$. The allowed $C_3$ can be increased arbitrarily, shrinking $R_j$ at a fixed early stage. Use “for all sufficiently large $j$” for the edge identities. The depth and ratio estimates survive.
4. **Tighten the short descriptions.** Line 267 should limit attainment of the mark-count bound to suitable separated sets. With $H=\{0\}$ the capacity is at most 1 even as $\log_d N$ diverges. On line 271 the fixed-$\varepsilon$ condition is sufficient for the buffered test for large $N$. Replace “i.e.” and “only” to avoid implying an equivalence or necessity. On line 204 write $1554\varepsilon_5\le\operatorname{dist}_{\mathbb T}(J_a,J_{a'})$ for distinct components. Equality holds for adjacent components.
5. **Describe the net counter precisely.** Line 280 says every invocation counts. I independently counted 6,899 calls to `check`. Verifier 522–533 restores both counters after one intentional failure, leaving 6,898 counted checks. Successful iterations of 1190–1197 use direct conditional tests. Their 16,319 cases have a separate counter. The printed receipt is correct.

## Independent mathematical and finite checks

**FW-1.** For global $M=120,360$, I obtained clipped volumes 602 and 2,186 with unrestricted maxima 120 and 360. Translating the first list by 10,000 gives first and last marks 10,120 and 10,602. At $K=120$ its volume stays 602 and the restricted maximum stays 120, while the unrestricted maximum becomes 10,120. Generally $V\le k_{\rm last}\le Dk_1\le D\max_{r\ge1}rE_r$ for nonempty localized sets.

With $L=O_B(\ell)$ and $2\le J=o(\ell)$, $M_d K_d=o_B(\ell^3)$ while the cap at $K_d$ is at least $\ell^3$. Bounding the other useful scales by $\ell/\log d$ gives the coefficient $\alpha+(1-\alpha)L_d/M_d$ for an occupied base. Rounding adds at most $LJ$ to the small-spacing estimate. I recovered the six surrogate capacities 232, 344, 488, 624, 768, 768. The sparse case stays at 208 and the companion rises from 296 to 576 between spacings 6 and 24.

**FW-2.** Put $p=N-L$. The one-based changes from the shifted spikes run from $p+1$ to $p+2R$ inclusive. Zero-based changes run from $p$ to $p+2R-1$. Both lists fit. I rebuilt the rational surrogate independently at $(N,R,L)=(480,8,48)$ using the driver bracket and digit floors. Only the first driver was selected. The eight base-6 block counts were 2, 4, 3, 2, 3, 1, 3, 3, totaling 21 of the 36 one-based changes in $[432,480)$. Base 12 had 12 macroscopic changes and exactly 16 terminal changes in each convention. Moving the train back two digits gave 15 **one-based** terminal changes, with the missing incoming change at 431. Minimizing the supporting-arc cost over cyclically sorted orbit points gave $G_6=53.3180891\ldots$ and $G_{12}=20.3566433\ldots$.

**FW-3.** For $(h_1,h_2,h_3)=(4,16,256)$, the inequalities $2^{16}<16q^2$ and $4q<2^{16}$ select precisely $65\le q\le16383$. I independently minimized $32q^2\lVert qS_3\rVert$ using exact fractions and nearest-integer rounding over these 16,319 denominators. The minimum occurs at $q=80$ and exceeds 250, hence exceeds 1 for every denominator. I separately checked all 36 neighboring fractions at the 12 listed denominators for $u/q\ne S_2$ and $|S_3-u/q|>1/(32q^3)$. At $q=16384$ the index changes to $j=2$. In the general proof the separation from $S_{j+1}$ exceeds $1/(16q^3)$ and the remaining tail is below $1/(32q^3)$.

## Byte and execution receipt

Both raw input hashes matched the supplied values before and after the numerical checks. Both files are BOM-free UTF-8 with a final LF.

| Input | Bytes | LF | CR | SHA-256 |
|---|---:|---:|---:|---|
| Note | 95,001 | 334 | 0 | `94b61e4c554137f40da1329552faec443a2a608eb36ba79b44418618f8839d43` |
| Verifier | 60,667 | 1,262 | 0 | `1eec29494579a753b6e6eceecb90abfe51779902ee52e5d2d9cd9d7301f5f43f` |

I ran the verifier as a subprocess with Windows CPython 3.13.13 and captured both streams as raw bytes.

| Command | Exit | Stdout bytes | Stderr bytes |
|---|---:|---:|---:|
| `python -I -B scripts/phase63_w2_ex_multibase_fw_neon.py` | 0 | 435 | 0 |
| `python -I -B -O scripts/phase63_w2_ex_multibase_fw_neon.py` | 0 | 435 | 0 |
| `python -I -B scripts/phase63_w2_ex_multibase_fw_neon.py --fail` | 1 | 0 | 604 |
| `python -I -B -O scripts/phase63_w2_ex_multibase_fw_neon.py --fail` | 1 | 0 | 604 |

The success streams were byte-identical to each other and note lines 312–317, with six ASCII LF lines, zero CR bytes, SHA-256 `6161706a2f6ec97ad9b14aae2ffb66229396ee48d373b97e925f8f60f9d38432` and final line `TOTAL_EXACT_CHECKS=6898 FAILURES=0`. Both negative runs ended in `RuntimeError: CHECK FAILED: requested CLI negative control`.

My independent AST walk found 11,987 nodes, zero float or complex literals, zero `ast.Div`, `ast.Pow` or `ast.Assert`, and no float, complex, built-in power or dynamic execution calls. I inspected call targets and imports from `ast`, `fractions`, `pathlib` and `sys`. The 16 negative fixtures are parsed as data. Both optimized failure paths remain active.

This replay is a `Finite certificate` for the tested inputs. The analytic conclusions retain their `Paper proof`, `Conditional` and `External input` qualifications. No new kernel verification or benchmark change follows. Priority on Y1 and Y2 overlaps remains withheld.
