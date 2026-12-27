# Phase 92 D · Wave 3 independent recheck

**ACCEPT WITH MINOR NOTES** · **Blocker 0 · Major 0 · Minor 1**

At a hypothetical rational global minimizing cut, every pair of globally active sweep pieces satisfies the two congruences in Theorems 3–4. These give genuine structural exclusions under [dispatch §D](../../docs/phase92-dispatch.md). All six [prior findings](D-review.md) are resolved for that claim. One sentence in the revised budget argument states a wider scope than its localization input supports. The stated theorems need no change.

I reviewed the clean revision `a6be7e63638717b2376be8bf9394b1c8452e3b12` and the [repaired note](../../notes/phase92/Binary/README.md), [verifier](../../notes/phase92/Binary/verify.py) and [fixture](../../notes/phase92/Binary/expected.txt). Line numbers refer to that revision. This is a fresh independent agent recheck. Cross-model review is not independent human peer review. The general arguments are **Paper proof** with the stated Phase 90–91 inputs. **Finite certificate** checks certify only their finite inputs. There is no new Lean claim.

## Minor finding

**README §1.3, lines 116–130.** Restrict item 1's active-tilt and hull conclusions to rational minimizing cuts, or explicitly assume the active endpoints lie in $J$. Line 129 introduces all three properties for every rational cut in $I$ distinct from $T$. The indicator comparison uses $z\in J$. [GF-650, Definitions and input](../../notes/phase91/Binary/README.md) supplies this localization when $\Psi(t)\le U$. The [Phase 90 localization](../../notes/phase90/Extremizers/README.md) retained ten depth-50 cut cells whose hull spans thirteen cells. Membership in that hull alone does not supply the cited premise. The numerical bounds in items 2–3 do hold for every such cut. Theorem 1 already assumes minimization, so the downstream argument has the required hypothesis.

## Prior major findings

1. **Class 4 passed** (lines 16–21, 276–305, 337–343). Clearing the integrated equality by $Bq(2^Q-1)$ leaves $(2^Q-1)ca$ on the left modulo $d$, where $c=|S_{\rm cyc}|$. The baseline vanishes. Each event contributes $Pa\,m_\theta 2^{Q-m-\ell_\theta}$ because $Bqm_\theta\xi_j$ is a multiple of $B$. Cancel the unit $a$. At a shared prime $r$ with $\mathrm{ord}_r(2)\nmid Q$, the factor $2^Q-1$ is a unit, giving the full divisor $r^{\min(v_r(d),v_r(P))}$. This applies at rational minimizing cuts. For $d=r^e$ with $r$ a non-Wieferich prime and $e\ge2$, put $s=\mathrm{ord}_r(2)$. Since $s\mid r-1$, $v_r(2^s-1)=1$ and each raising to the $r$th power increases the valuation by one. Thus $P=sr^{e-1}$. An odd prime factor of $s$ cannot divide $2^{p+1}r^e$. For $p=0$ and odd $a$, $Q=r^e$ is coprime to $r-1$, so every $s>1$ dividing $r-1$ fails to divide $Q$.

   I independently found no divisor of 641 through 25, obtained $2^{32}\equiv-1\bmod641$ and $2^{640}\bmod641^2=257683$, and checked the orders at exponents 2 and 5 by testing $P$ and its prime quotients. The displayed fraction at exponent 5 is reduced and strictly inside $I$. For $p=5$, $Q=64d$ is a multiple of $P$ for every $e$. For $p\le4$, $64\nmid Q$. The blanket non-Fermat inference is gone. The example tests the inference alone and asserts no minimizing tie.

2. **Twin control passed** (lines 32, 329, 355–364). The [GF-645 §5.1 upper certificate](../../notes/phase90/Profile/README.md) makes the two evaluated scores $4/9$ global. Direct periodic summation gives $C=16/21$ at both $2/7$ and $4/7$. Their slope average with weights $5/6,1/6$ gives the secant $1/3$. The orbit $2/5,4/5,3/5,1/5$ gives costs $(8,2,6,4)/15$, hence $G_{1/3}(0)\ge176/225=16/21+32/1575$. This rules out the proposed switch at zero. CHECK 03 uses the intersection only for the algebraic identity. Both drifts are positive. The nonadjacent barycenter is $4/9$.

3. **Residual partition passed** (lines 335–347). GF-650 excludes the empty pair and Theorem 3 forces even preperiodic count. Positive preperiodic count gives R1 or R5 according as $c=0$ or $c>0$. With zero preperiodic count, $c\ge2$ gives R4. For $c=1$ the split at $P-\ell=N_{\rm back}(\delta)$ puts equality in R2 and smaller values in R3. These cases are exhaustive and disjoint. A vanishing early term leaves all other terms to be checked. Coprimality leaves the full merge congruence intact. In R1 the vanishing right side means $P$ times the event sum modulo $d$, with no cancellation of $P$ assumed. No family is certified to occur. Clearance bounds agreement from below. The open step is equality or strict separation of the top global scores across all surviving opposite-drift configurations.

## Prior minors and regression checks

1. **Budget and return passed in the theorem's domain** (§§1.3–3). Write $F=N(\delta)$ and $H_b=F-40$. The strict tail gives $|L-L_0|<(n_0+401)\delta$, hence displacement including boundary motion is strictly below $\rho$ even at $j=F$. The lower estimates give $70\,963\,259$ for the first range and $119\,829\,382$ at $n_0=41$, increasing thereafter. Reduced-fraction separation gives $F<\rho/\delta\le36q/127<Q$. Starting with just the first $Q$ threshold-free steps, compare the shadow at $-(k+40)$ with the state at $Q-k-40$. Equal phases coalesce within 40 steps. Strict shadow clearance keeps them together. Taking $k=0$ proves return before repetition is used. Taking $1\le k\le H_b$ fixes the suffix. GF-650 A1 gives $Q\mid s\mid Q$ for the least word period since a linear tilt contributes only bounded first-order variation. Between kinks the states translate while the actions and maximizing slope stay constant.

   The right-anchored expansions have matching minus signs modulo $2^{H_b}$ without requiring $R\mid Q$. In the integral formula $2^p(L_s-\xi_j)$ is integral at 2, so each slope jump disappears separately. Clearing the odd $dB$ gives Theorem 3. In the pure cases the common strict side of $w$ prevents cancellation in the real estimate. Comparing the nonzero cleared integer with $2^{H_b}$ gives exponent $F+H_b-R-1$. The cyclic bound controls the product with $2^{P-\ell_{\min}}$. A late singleton loses exactly $P-\ell$ bits before the backward recurrence is read. For Theorem 4 the two forced continuations rejoin, with word differences $5$ and $28760941$. Their differing final actions and the common terminal band exclude a merge across the seam. These arguments include nonadjacent pieces through all intervening weights.

2. **Local scope passed** (§§5–7). GF-650 supplies localization at $T,t_5,t_4$ and the fixed-neighborhood expansion. The cyclic counts $4/7,33/58,29/51$ give signs $-,-,+$ on $J$. Inward descent at both ends and compactness yield an interior local minimum on the specified interval. There is no global bracket. The independent rejection of $z_4$ uses A1 and $62t_4-20>0$. The cusp follows by keeping the positive witness on the right and the negative witness on the left. It excludes sufficiently small descent only.

3. **Verifier scope and guards passed** (§6 and CHECKs 02–07). Six cuts receive orbit and weight checks. I independently interpolated the negative kernel sums at successive vertices and checked the barycenters and residues on all $3+10+28+190=231$ pairs for the four small periods. The larger two receive per-residue tests after weight construction. The residual samples are $m=3,4,5$, the wrap tests use 40 and 10 terms, the cusp signs are synthetic, and the four backward samples use $\ell<\min(P,12)$ and $M=\min(40,2P)$.

   I recomputed closure and the 64-bit suffix over all $1\,040\,384$ reference states. The four minimum distances in the note's scale are $181/5$, $49462722036407/2614631$, $454/5$, $181/5$. The largest circular gap is $151203/520192$ before adding $80E$. The lower guard now uses $-0.55-2$, excluding the third lift throughout the arc. At both ends of $I$ and at $T$ I checked all three inverse candidates at every step. The unique actions are $(4,0,0)^7$ followed by no preimage at step 22. Excluded candidates remain on the same side at both ends, so affine interpolation preserves the margins.

## Isolated replay

On Windows AMD64 with CPython 3.13.13 I copied only `verify.py` to a fresh temporary directory. Both commands completed with exit 0, empty stderr and exactly 771 stdout bytes, eight LF characters and no CR. Both streams matched the fixture byte for byte. All four source hashes were unchanged. Independent AST inspection found zero asserts, true divisions, float or complex literals or corresponding builtin references. A separate in-memory check observed all 11 expected exceptions with their exact labels, including rejection of count 7 for $7^3$ and both failing $641^2$ cases.

| Command | Elapsed | Rejections |
| --- | ---: | ---: |
| `python -I -B verify.py` | 808 ms | 11/11 |
| `python -I -B -O verify.py` | 790 ms | 11/11 |

| Artifact | SHA-256 |
| --- | --- |
| verify.py | 03f4f4b547d0da2ff23edc4299120af869ce272346edc145574ac1d26a81c813 |
| expected.txt and both stdout streams | 79ef60df3d8e63e0fcc6e87db0e996ff27932b5b51e48c6d513c5aec432ed551 |
| README.md | ef493048c4e2e0e9a733329e311a5cd08f0917caca87bc7401dc7c71417020a0 |
| .gitattributes | a79691a93b46e49ce460c26ef22afcc03d6eca1e63bf2edbc20e96159510f6c9 |

**Disposition.** Retain the Profile caveat. Uniform exclusion, existence of a rational minimizing tie, irrationality of the minimizing coordinates or value, and uniqueness remain **Open**.
